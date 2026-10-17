#!/usr/bin/env python3
"""
Phase 3 — Smart Ingestion execution script.

For each configured dataset:
  1. Creates supplier + batch in File Manager (if not already present)
  2. Uploads the CSV file
  3. Calls /recommend to auto-select AI model + communication pattern
  4. Runs AI ingestion (rule discovery) with auto-selected config
  5. Runs data processing (bronze → silver)
  6. Publishes clean records to the gold zone

Profile name: phase3  (separates Phase 3 runs in the Ingestion Dashboard)

Usage:
    python3 scripts/phase3_smart_run.py
"""

import json
import sys
import time
from pathlib import Path

import requests

BASE_DIR = Path(__file__).parent.parent

# ── Service URLs ──────────────────────────────────────────────────────────────
FM_URL  = "http://localhost:8001"
DP_URL  = "http://localhost:8004"
MAM_URL = "http://localhost:8005"

# ── Datasets ──────────────────────────────────────────────────────────────────
DATASETS = [
    {
        "supplier_code": "balancesheet_smart_ingestion",
        "csv_path": BASE_DIR / "raw_data/sampled/balancesheet_smart_ingestion/balancesheet_2024.csv",
        "batch_name": "balancesheet_smart_ingestion_2024_data",
        "country": "AUS",
    },
    {
        "supplier_code": "pnl_smart_ingestion",
        "csv_path": BASE_DIR / "raw_data/sampled/pnl_smart_ingestion/pnl_2024.csv",
        "batch_name": "pnl_smart_ingestion_2024_data",
        "country": "AUS",
    },
]

PROFILE_NAME = "phase3"

MODEL_MAP = {
    "gptoss":    "openai/gpt-oss-20b",
    "gptoss120": "openai/gpt-oss-120b",
    "qwen":      "qwen/qwen3.8-27b",
}


def log(msg: str):
    print(f"[phase3] {msg}", flush=True)


# ── File Manager helpers ──────────────────────────────────────────────────────

def get_or_create_supplier(code: str) -> int:
    """supplier_name drives supplier_code (FM lowercases + underscores the name)."""
    r = requests.get(f"{FM_URL}/api/v1/suppliers")
    r.raise_for_status()
    for s in r.json():
        if s["supplier_code"] == code:
            log(f"  supplier exists: id={s['id']}")
            return s["id"]
    # supplier_name → FM normalises to supplier_code (lowercase + underscores)
    r = requests.post(f"{FM_URL}/api/v1/suppliers", json={"supplier_name": code.replace("_", " ")})
    r.raise_for_status()
    sid = r.json()["id"]
    log(f"  created supplier: id={sid}")
    return sid


def get_or_create_batch(supplier_id: int, batch_name: str, country: str) -> int:
    r = requests.get(f"{FM_URL}/api/v1/supplier-batches", params={"supplier_id": supplier_id})
    r.raise_for_status()
    for b in r.json():
        if b["supplier_batch_id"] == batch_name:
            log(f"  batch exists: id={b['id']}")
            return b["id"]
    r = requests.post(f"{FM_URL}/api/v1/supplier-batches",
                      json={"supplier_id": supplier_id, "supplier_batch_id": batch_name,
                            "country": country})
    r.raise_for_status()
    bid = r.json()["id"]
    log(f"  created batch: id={bid}")
    return bid


def upload_file(batch_id: int, version_id: int, csv_path: Path) -> bool:
    """FM upload uses the integer batch DB id as supplier_batch_id."""
    with open(csv_path, "rb") as f:
        r = requests.post(
            f"{FM_URL}/api/v1/upload",
            data={"supplier_batch_id": batch_id, "version_id": version_id, "file_type": "csv"},
            files={"file": (csv_path.name, f, "text/csv")},
        )
    if r.status_code in (200, 201):
        log(f"  file uploaded: version_id={version_id}")
        return True
    log(f"  upload failed ({r.status_code}): {r.text[:300]}")
    return False


# ── ML Recommendation ─────────────────────────────────────────────────────────

def get_recommendation(csv_path: Path) -> dict:
    with open(csv_path, "rb") as f:
        r = requests.post(f"{MAM_URL}/api/v1/recommend",
                          files={"file": (csv_path.name, f, "text/csv")})
    r.raise_for_status()
    rec = r.json()
    log(f"  recommendation: model={rec['recommended_model']}  pattern={rec['recommended_pattern']}  score={rec['predicted_score']:.4f}")
    return rec


# ── AI Ingestion ──────────────────────────────────────────────────────────────

def run_ai_ingest(supplier_id: int, batch_id: int, version_id: int,
                  supplier_code: str, country: str, rec: dict) -> bool:
    model_label = rec["recommended_model"]
    model_id    = MODEL_MAP.get(model_label, "openai/gpt-oss-20b")
    pattern     = rec["recommended_pattern"]

    # derive combo supplier_code used by MAM
    pattern_short = {"pipeline": "pipeline", "centralized_planner": "planner", "peer_to_peer": "p2p"}.get(pattern, pattern)
    combo_code = f"{supplier_code}_{model_label}_{pattern_short}"
    log(f"  AI ingest → combo_code={combo_code}")

    payload = {
        "supplier_batch_id": batch_id,
        "version_id": version_id,
        "supplier_id": supplier_id,
        "country": country,
        "agent_type": "groq",
        "model": model_id,
        "model_label": model_label,
        "communication_method": pattern,
        "supplier_code": combo_code,
    }
    r = requests.post(f"{MAM_URL}/api/v1/ingest", json=payload)
    r.raise_for_status()
    job = r.json()
    job_id = job["job_id"]
    log(f"  ingest job started: {job_id}")

    # poll until done
    for attempt in range(120):
        time.sleep(5)
        s = requests.get(f"{MAM_URL}/api/v1/ingest/status/{job_id}").json()
        log(f"    poll {attempt+1}: status={s['status']}")
        if s["status"] == "COMPLETED":
            log(f"  AI ingest DONE — combo_code={combo_code}")
            return combo_code
        if s["status"] == "FAILED":
            log(f"  AI ingest FAILED: {s.get('error','')}")
            return None
    log("  AI ingest TIMEOUT")
    return None


# ── Data Processing ───────────────────────────────────────────────────────────

def _get_combo_batch_id(combo_code: str, batch_name: str) -> tuple:
    """Look up the combo supplier + batch in the data-processor DB."""
    r = requests.get(f"{DP_URL}/api/v1/dashboard/supplier-stats")
    if not r.ok:
        return None, None
    for stat in r.json():
        if stat["supplier_code"] == combo_code:
            for b in stat["batches"]:
                if b["batch_name"] == batch_name:
                    return stat, b["batch_id"]
            # take any batch if name not matched
            if stat["batches"]:
                return stat, stat["batches"][-1]["batch_id"]
    return None, None


def run_process(combo_batch_id: int, version_id: int, profile_name: str) -> bool:
    payload = {
        "supplier_batch_id": combo_batch_id,
        "version_id": version_id,
        "profile_name": profile_name,
    }
    r = requests.post(f"{DP_URL}/api/v1/process", json=payload, timeout=3600)
    if r.ok:
        log(f"  processing DONE: {r.json()}")
        return True
    log(f"  processing FAILED ({r.status_code}): {r.text[:300]}")
    return False


def run_publish(combo_batch_id: int, version_id: int) -> bool:
    r = requests.put(f"{DP_URL}/api/v1/publish/{combo_batch_id}",
                     json={"supplier_batch_id": combo_batch_id, "version_id": version_id,
                           "profile_name": PROFILE_NAME},
                     timeout=600)
    if r.ok:
        log(f"  publish DONE: {r.json()}")
        return True
    log(f"  publish FAILED ({r.status_code}): {r.text[:300]}")
    return False


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    results = []
    for ds in DATASETS:
        code    = ds["supplier_code"]
        csv     = Path(ds["csv_path"])
        batch_n = ds["batch_name"]
        country = ds["country"]
        version = 1

        log(f"\n{'='*60}")
        log(f"Processing: {code}")
        log(f"{'='*60}")

        if not csv.exists():
            log(f"  CSV not found: {csv}")
            results.append({"supplier": code, "status": "FAILED", "reason": "csv not found"})
            continue

        # 1. Supplier + batch
        log("Step 1: Create supplier + batch in File Manager")
        try:
            sup_id = get_or_create_supplier(code)
            batch_id = get_or_create_batch(sup_id, batch_n, country)
        except Exception as e:
            log(f"  FAILED: {e}")
            results.append({"supplier": code, "status": "FAILED", "reason": str(e)})
            continue

        # 2. Upload file
        log("Step 2: Upload CSV file")
        if not upload_file(batch_id, version, csv):
            results.append({"supplier": code, "status": "FAILED", "reason": "upload failed"})
            continue

        # 3. ML recommendation
        log("Step 3: Get ML recommendation")
        try:
            rec = get_recommendation(csv)
        except Exception as e:
            log(f"  FAILED: {e}")
            results.append({"supplier": code, "status": "FAILED", "reason": f"recommend: {e}"})
            continue

        # 4. AI ingestion
        log("Step 4: Run AI ingestion (rule discovery)")
        try:
            combo_code = run_ai_ingest(sup_id, batch_id, version, code, country, rec)
        except Exception as e:
            log(f"  FAILED: {e}")
            results.append({"supplier": code, "status": "FAILED", "reason": f"ai ingest: {e}"})
            continue

        if not combo_code:
            results.append({"supplier": code, "status": "FAILED", "reason": "ai ingest failed/timeout"})
            continue

        # 5. Find combo batch in DP
        log("Step 5: Locate combo batch in Data Processor")
        time.sleep(3)
        _, dp_batch_id = _get_combo_batch_id(combo_code, batch_n)
        if not dp_batch_id:
            # try the FM batch id directly
            dp_batch_id = batch_id
            log(f"  combo batch not found in DP stats; using FM batch_id={dp_batch_id}")

        # 6. Process data
        log(f"Step 6: Process data (profile={PROFILE_NAME})")
        try:
            if not run_process(dp_batch_id, version, PROFILE_NAME):
                results.append({"supplier": code, "combo": combo_code, "status": "FAILED", "reason": "processing failed"})
                continue
        except Exception as e:
            log(f"  FAILED: {e}")
            results.append({"supplier": code, "combo": combo_code, "status": "FAILED", "reason": f"process: {e}"})
            continue

        # 7. Publish
        log("Step 7: Publish clean records to gold zone")
        try:
            run_publish(dp_batch_id, version)
        except Exception as e:
            log(f"  publish error (non-fatal): {e}")

        results.append({
            "supplier": code,
            "combo": combo_code,
            "ai_model": rec["recommended_model"],
            "pattern": rec["recommended_pattern"],
            "score": rec["predicted_score"],
            "status": "SUCCESS",
        })
        log(f"  ✓ {code} DONE")

    log(f"\n{'='*60}")
    log("PHASE 3 SUMMARY")
    log(f"{'='*60}")
    for r in results:
        log(json.dumps(r))

    out = BASE_DIR / "scripts" / f"phase3_run_{time.strftime('%Y%m%d_%H%M%S')}.json"
    out.write_text(json.dumps(results, indent=2))
    log(f"\nResults saved: {out}")

    failed = [r for r in results if r["status"] != "SUCCESS"]
    if failed:
        log(f"FAILURES: {len(failed)}/{len(results)}")
        sys.exit(1)
    log(f"All {len(results)} suppliers completed successfully.")


if __name__ == "__main__":
    main()
