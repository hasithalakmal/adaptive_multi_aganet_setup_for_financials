#!/usr/bin/env python3
"""
Phase 1 — Build the ML training table.

One row per (dataset x year x model x pattern) ~ per-batch granularity.

Features (X) are SAMPLE-DERIVABLE only (no leakage): file_type, volume, n_columns,
pct_empty, pct_type_inconsistent, pct_ocr_noise, header_cleanliness, estimated_error_rate.
Decision vars: ai_model, pattern. Targets (y): weighted_accuracy + cost-aware utility.
Audit columns (clean/quar/cost/tokens) are kept for analysis but flagged non-feature.

Sources: data-processor raw_data tables (profiling), supplier-stats API (outcomes),
ai_execution_log (cost/time/tokens), supplier_ground_truth (labels).
"""
import json
import re
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import pymysql

DB = dict(host="127.0.0.1", port=3307, user="root", password="esu_root_pass")
DP_API = "http://localhost:8004/api/v1"
OUT = Path(__file__).parent.parent / "data"
OUT.mkdir(exist_ok=True)

MODELS = ["gptoss120", "gptoss", "qwen"]
PATTERNS = ["pipeline", "planner", "p2p"]
FILE_TYPE = {  # base supplier -> source file type
    "quantfeed": "CSV", "northstar": "CSV", "eurometrics": "CSV", "asialink": "XML",
    "premium_fundamentals": "XLSX", "emerging_edge": "XLSX", "alpha_reports": "PDF",
    "snapshotdb": "JPG",
}
RESERVED = {"id", "supplier_batch_id", "version_id", "status",
            "raw_data_refferance", "clean_data_refferance", "new_quarantine_refferance"}


def base_of(code):
    p = code.split("_")
    if p[-1] in PATTERNS and p[-2] in MODELS:
        return "_".join(p[:-2]), p[-2], p[-1]
    return code, "?", "?"


def api(path):
    with urllib.request.urlopen(f"{DP_API}{path}", timeout=60) as r:
        return json.load(r)


_NUM_RE = re.compile(r"^-?[\d,]*\.?\d+$")
_CLEAN_HDR = re.compile(r"^[a-z][a-z0-9_]*$")


def profile_batch(df_cols: pd.DataFrame, colnames: list) -> dict:
    """Compute sample-derivable data-quality features for one batch's rows."""
    n_rows = len(df_cols)
    n_cols = len(colnames)
    if n_rows == 0 or n_cols == 0:
        return dict(n_columns=n_cols, pct_empty=0, pct_type_inconsistent=0,
                    pct_ocr_noise=0, header_cleanliness=0, estimated_error_rate=0)

    total_cells = n_rows * n_cols
    empty = 0
    type_incon = 0
    ocr_noise = 0
    for c in colnames:
        s = df_cols[c].astype(str).fillna("")
        blank = s.str.strip().isin(["", "None", "nan", "NaN"])
        empty += int(blank.sum())
        nonblank = s[~blank]
        if len(nonblank) == 0:
            continue
        # dominant type: numeric vs text
        is_num = nonblank.str.strip().str.match(_NUM_RE)
        num_frac = is_num.mean()
        # minority type = inconsistency
        type_incon += int((is_num != (num_frac >= 0.5)).sum())
        # ocr noise: tokens with mixed-in non-alnum junk or stray brackets/odd caps
        noise = nonblank.str.contains(r"[\[\]{}|~^`]|[a-z][A-Z]|[A-Z]{2}[a-z]", regex=True)
        ocr_noise += int(noise.sum())

    header_clean = np.mean([1.0 if _CLEAN_HDR.match(c) else 0.0 for c in colnames])
    pct_empty = empty / total_cells
    pct_type_incon = type_incon / total_cells
    pct_ocr = ocr_noise / total_cells
    # composite proxy for "how error-prone this data looks" (0..1)
    est_err = min(1.0, 0.5 * pct_type_incon + 0.3 * pct_ocr + 0.2 * pct_empty)
    return dict(n_columns=n_cols, pct_empty=round(pct_empty, 4),
                pct_type_inconsistent=round(pct_type_incon, 4),
                pct_ocr_noise=round(pct_ocr, 4), header_cleanliness=round(header_clean, 4),
                estimated_error_rate=round(est_err, 4))


def main():
    conn = pymysql.connect(**DB, database="esu_data_processor_db")

    # ground truth (labels)
    gt = {g["supplier_code"]: g for g in api("/dashboard/ground-truth")}
    # outcomes per combo/batch
    stats = api("/dashboard/supplier-stats")
    # AI metrics per (supplier_code, supplier_batch_id)
    ai_df = pd.read_sql(
        "SELECT supplier_code, supplier_batch_id, "
        "SUM(tokens_in) tok_in, SUM(tokens_out) tok_out, SUM(estimated_cost_usd) cost, "
        "AVG(duration_ms) dur_ms, AVG(rules_mapped) rules_mapped, "
        "AVG(field_mappings_created) field_maps "
        "FROM ai_execution_log GROUP BY supplier_code, supplier_batch_id", conn)
    ai_map = {(r.supplier_code, int(r.supplier_batch_id)): r for r in ai_df.itertuples()}

    # Profile features per (base_supplier, year) from one representative combo's raw_data
    feat_cache = {}  # (base, year) -> features

    def get_features(base, year):
        key = (base, year)
        if key in feat_cache:
            return feat_cache[key]
        rep = f"{base}_gptoss_pipeline_raw_data"
        try:
            cols = pd.read_sql(
                f"SELECT column_name AS cn FROM information_schema.columns "
                f"WHERE table_schema=DATABASE() AND table_name='{rep}'", conn
            )["cn"].tolist()
            data_cols = [c for c in cols if c.lower() not in RESERVED]
            # find the batch_id for this year
            bdf = pd.read_sql(
                f"SELECT DISTINCT supplier_batch_id FROM `{rep}`", conn)
            # map via supplier-stats (year->batch_id)
            batch_id = year_to_batch.get((f"{base}_gptoss_pipeline", year))
            if batch_id is None:
                feat_cache[key] = None
                return None
            sel = ", ".join(f"`{c}`" for c in data_cols) or "id"
            dfb = pd.read_sql(
                f"SELECT {sel} FROM `{rep}` WHERE supplier_batch_id={batch_id}", conn)
            f = profile_batch(dfb, data_cols)
        except Exception as e:
            print(f"  profile failed {base}/{year}: {e}")
            f = None
        feat_cache[key] = f
        return f

    # build year->batch_id map from stats
    year_to_batch = {}
    for s in stats:
        for b in s["batches"]:
            year_to_batch[(s["supplier_code"], b["batch_year"])] = b["batch_id"]

    rows = []
    for s in stats:
        code = s["supplier_code"]
        base, model, pattern = base_of(code)
        g = gt.get(base, {})
        ft = FILE_TYPE.get(base, "CSV")
        exp_rate = float(g.get("expected_error_rate_pct", 0) or 0)
        for b in s["batches"]:
            year = b["batch_year"]
            clean = int(b["clean_count"]); quar = int(b["quarantine_count"])
            total = clean + quar
            if total == 0:
                continue
            feats = get_features(base, year) or dict(
                n_columns=0, pct_empty=0, pct_type_inconsistent=0, pct_ocr_noise=0,
                header_cleanliness=0, estimated_error_rate=0)
            exp_err = round(exp_rate / 100 * total)
            tp = min(quar, exp_err); fp = max(0, quar - exp_err)
            fn = max(0, exp_err - quar); tn = max(0, (total - exp_err) - fp)
            wacc = (tp + tn) / (tp + tn + 2 * fn + fp) if (tp + tn + 2 * fn + fp) else 0
            ai = ai_map.get((code, b["batch_id"]))
            rows.append({
                # ids
                "supplier_combo": code, "base_supplier": base, "year": year,
                # --- FEATURES (sample-derivable, no leakage) ---
                "file_type": ft, "volume": total, "n_columns": feats["n_columns"],
                "pct_empty": feats["pct_empty"], "pct_type_inconsistent": feats["pct_type_inconsistent"],
                "pct_ocr_noise": feats["pct_ocr_noise"], "header_cleanliness": feats["header_cleanliness"],
                "estimated_error_rate": feats["estimated_error_rate"],
                # --- DECISION VARIABLES ---
                "ai_model": model, "pattern": pattern,
                # --- TARGETS ---
                "weighted_accuracy": round(wacc, 4),
                "ai_cost_usd": round(float(ai.cost) if ai is not None else 0.0, 6),
                "ai_duration_ms": int(ai.dur_ms) if ai is not None else 0,
                # --- AUDIT (not features) ---
                "clean": clean, "quarantine": quar, "TP": tp, "TN": tn, "FP": fp, "FN": fn,
                "expected_error_rate_pct": exp_rate,
                "ai_tokens_in": int(ai.tok_in) if ai is not None else 0,
                "ai_tokens_out": int(ai.tok_out) if ai is not None else 0,
                "ai_rules_mapped": round(float(ai.rules_mapped), 2) if ai is not None else 0,
            })
    conn.close()

    df = pd.DataFrame(rows)
    # cost-aware utility (normalise cost & time 0..1 across the table)
    def norm(x):
        x = x.astype(float)
        return (x - x.min()) / (x.max() - x.min()) if x.max() > x.min() else x * 0
    df["utility"] = (1.0 * df["weighted_accuracy"]
                     - 0.2 * norm(df["ai_cost_usd"])
                     - 0.1 * norm(df["ai_duration_ms"])).round(4)
    df.to_csv(OUT / "training_table.csv", index=False)
    print(f"Wrote {OUT/'training_table.csv'}: {len(df)} rows, {df.shape[1]} cols")
    print("\nPer-model mean weighted_accuracy:")
    print(df.groupby("ai_model")["weighted_accuracy"].mean().round(3).to_string())
    print("\nFeature ranges:")
    for c in ["volume", "n_columns", "pct_empty", "pct_type_inconsistent", "estimated_error_rate"]:
        print(f"  {c:22s} min={df[c].min():.3f} max={df[c].max():.3f} mean={df[c].mean():.3f}")
    print("\nestimated_error_rate vs ground-truth expected_error_rate correlation:")
    print(f"  Pearson r = {df['estimated_error_rate'].corr(df['expected_error_rate_pct']/100):.3f}")


if __name__ == "__main__":
    main()
