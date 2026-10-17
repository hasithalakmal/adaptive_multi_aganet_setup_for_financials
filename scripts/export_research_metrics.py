#!/usr/bin/env python3
"""
Extract accuracy + AI-cost metrics for the Phase 2 study (3 Groq models x 3 patterns)
into CSVs for a research report. Pulls from the data-processor API (clean/quarantine,
ground truth), the ai_execution_log table (tokens/cost/rules), and the financial_db
(published records). Writes per-combo detail + aggregates + a README summary.

Confusion-matrix convention (quarantine = "flagged as error"):
  expected_errors = round(expected_error_rate% * total)
  TP = min(quarantine, expected_errors)        # errors correctly quarantined
  FP = max(0, quarantine - expected_errors)    # clean rows wrongly quarantined
  FN = max(0, expected_errors - quarantine)    # errors wrongly let through (cleaned)
  TN = max(0, expected_clean - FP)             # clean rows correctly kept
"""
import csv
import json
import os
import urllib.request
from collections import defaultdict
from pathlib import Path

import pymysql

DP_API = "http://localhost:8004/api/v1"
DB = dict(host="127.0.0.1", port=3307, user="root", password="esu_root_pass")
OUT = Path(__file__).parent.parent / "research_export"
OUT.mkdir(exist_ok=True)

MODEL_CODES = ["gptoss120", "gptoss", "qwen", "ollama", "claude"]
PATTERN_CODES = ["pipeline", "planner", "p2p"]


def base_of(code):
    p = code.split("_")
    if p[-1] in PATTERN_CODES and p[-2] in MODEL_CODES:
        return "_".join(p[:-2]), p[-2], p[-1]
    return code, "?", "?"


def api(path):
    with urllib.request.urlopen(f"{DP_API}{path}", timeout=30) as r:
        return json.load(r)


def safe_div(a, b):
    return a / b if b else 0.0


# ── Pull sources ────────────────────────────────────────────────────────────────
stats = api("/dashboard/supplier-stats")                       # per-combo clean/quar
gt_rows = api("/dashboard/ground-truth")                       # per base supplier
gt = {g["supplier_code"]: g for g in gt_rows}

conn = pymysql.connect(**DB)
cur = conn.cursor(pymysql.cursors.DictCursor)
# AI metrics aggregated per combo
cur.execute("""
    SELECT supplier_code, ai_model, communication_pattern,
           COUNT(*) AS ai_runs,
           SUM(tokens_in) AS tok_in, SUM(tokens_out) AS tok_out,
           SUM(estimated_cost_usd) AS cost, AVG(duration_ms) AS avg_ms,
           AVG(rules_mapped) AS avg_rules, SUM(rules_created) AS rules_created,
           AVG(field_mappings_created) AS avg_fields
    FROM esu_data_processor_db.ai_execution_log
    GROUP BY supplier_code, ai_model, communication_pattern
""")
ai = {r["supplier_code"]: r for r in cur.fetchall()}
# published records per combo (gold zone)
cur.execute("""
    SELECT supplier_code, COALESCE(SUM(published_records),0) AS published
    FROM esu_financial_db.ingestion_batches GROUP BY supplier_code
""")
pub = {r["supplier_code"]: int(r["published"]) for r in cur.fetchall()}
conn.close()

# ── Per-combo rows ──────────────────────────────────────────────────────────────
combo_rows = []
for s in stats:
    code = s["supplier_code"]
    base, model, pattern = base_of(code)
    g = gt.get(base, {})
    clean = int(s.get("total_clean", 0))
    quar = int(s.get("total_quarantine", 0))
    total = clean + quar
    exp_rate = float(g.get("expected_error_rate_pct", 0) or 0)
    exp_err = round(exp_rate / 100 * total)
    exp_clean = total - exp_err

    tp = min(quar, exp_err)
    fp = max(0, quar - exp_err)
    fn = max(0, exp_err - quar)
    tn = max(0, exp_clean - fp)

    precision = safe_div(tp, tp + fp)
    recall = safe_div(tp, tp + fn)
    f1 = safe_div(2 * precision * recall, precision + recall)
    specificity = safe_div(tn, tn + fp)
    simple_acc = safe_div(tp + tn, total)
    weighted_acc = safe_div(tp + tn, tp + tn + 2 * fn + fp)  # penalises missed errors 2x
    quar_rate = safe_div(quar, total)

    a = ai.get(code, {})
    combo_rows.append({
        "supplier_combo": code, "base_supplier": base, "ai_model": model, "pattern": pattern,
        "file_format": g.get("file_format", ""),
        "total_records": total, "actual_clean": clean, "actual_quarantine": quar,
        "quarantine_rate_pct": round(quar_rate * 100, 2),
        "expected_error_rate_pct": exp_rate, "expected_errors": exp_err, "expected_clean": exp_clean,
        "TP": tp, "TN": tn, "FP": fp, "FN": fn,
        "precision": round(precision, 4), "recall": round(recall, 4), "f1": round(f1, 4),
        "specificity": round(specificity, 4),
        "simple_accuracy_pct": round(simple_acc * 100, 2),
        "weighted_accuracy_pct": round(weighted_acc * 100, 2),
        "published_records": pub.get(code, 0),
        "ai_runs": int(a.get("ai_runs", 0) or 0),
        "ai_tokens_in": int(a.get("tok_in", 0) or 0),
        "ai_tokens_out": int(a.get("tok_out", 0) or 0),
        "ai_cost_usd": round(float(a.get("cost", 0) or 0), 6),
        "ai_avg_duration_ms": int(a.get("avg_ms", 0) or 0),
        "ai_avg_rules_mapped": round(float(a.get("avg_rules", 0) or 0), 2),
        "ai_rules_created": int(a.get("rules_created", 0) or 0),
        "ai_avg_field_mappings": round(float(a.get("avg_fields", 0) or 0), 2),
    })

combo_rows.sort(key=lambda r: (r["ai_model"], r["pattern"], r["base_supplier"]))

# ── Aggregation helper (micro-average: sum TP/TN/FP/FN then compute) ─────────────
def aggregate(rows, keyfn, keyname):
    groups = defaultdict(list)
    for r in rows:
        groups[keyfn(r)].append(r)
    out = []
    for k, rs in groups.items():
        tp = sum(r["TP"] for r in rs); tn = sum(r["TN"] for r in rs)
        fp = sum(r["FP"] for r in rs); fn = sum(r["FN"] for r in rs)
        total = sum(r["total_records"] for r in rs)
        clean = sum(r["actual_clean"] for r in rs); quar = sum(r["actual_quarantine"] for r in rs)
        prec = safe_div(tp, tp + fp); rec = safe_div(tp, tp + fn)
        f1 = safe_div(2 * prec * rec, prec + rec)
        out.append({
            keyname: k, "combos": len(rs), "total_records": total,
            "actual_clean": clean, "actual_quarantine": quar,
            "clean_rate_pct": round(safe_div(clean, total) * 100, 2),
            "TP": tp, "TN": tn, "FP": fp, "FN": fn,
            "precision": round(prec, 4), "recall": round(rec, 4), "f1": round(f1, 4),
            "simple_accuracy_pct": round(safe_div(tp + tn, total) * 100, 2),
            "weighted_accuracy_pct": round(safe_div(tp + tn, tp + tn + 2 * fn + fp) * 100, 2),
            "ai_cost_usd": round(sum(r["ai_cost_usd"] for r in rs), 4),
            "ai_tokens_in": sum(r["ai_tokens_in"] for r in rs),
            "ai_tokens_out": sum(r["ai_tokens_out"] for r in rs),
            "avg_rules_mapped": round(safe_div(sum(r["ai_avg_rules_mapped"] for r in rs), len(rs)), 2),
            "published_records": sum(r["published_records"] for r in rs),
        })
    return out


def write_csv(name, rows):
    if not rows:
        return
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"  wrote {name} ({len(rows)} rows)")


by_model = aggregate(combo_rows, lambda r: r["ai_model"], "ai_model")
by_pattern = aggregate(combo_rows, lambda r: r["pattern"], "pattern")
by_mp = aggregate(combo_rows, lambda r: f'{r["ai_model"]}_{r["pattern"]}', "model_pattern")
by_model.sort(key=lambda r: -r["weighted_accuracy_pct"])
by_pattern.sort(key=lambda r: -r["weighted_accuracy_pct"])
by_mp.sort(key=lambda r: -r["weighted_accuracy_pct"])

print("Writing CSVs to", OUT)
write_csv("accuracy_by_combo.csv", combo_rows)
write_csv("accuracy_by_model.csv", by_model)
write_csv("accuracy_by_pattern.csv", by_pattern)
write_csv("accuracy_by_model_pattern.csv", by_mp)

# stash aggregates for the README generator
json.dump({"by_model": by_model, "by_pattern": by_pattern, "by_mp": by_mp,
           "n_combos": len(combo_rows)},
          open(OUT / "_aggregates.json", "w"), indent=2, default=str)
print("Done.")
