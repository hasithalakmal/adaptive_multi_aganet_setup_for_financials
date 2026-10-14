#!/usr/bin/env python3
from __future__ import annotations
"""
Feed Pipeline Script — ESU Adaptive Multi-Agent Financial Data Pipeline.

Processes all (or selected) test data files through the full pipeline:
  upload → process → publish

Usage:
    python scripts/feed_pipeline.py --profile phase1
    python scripts/feed_pipeline.py --profile phase1 --supplier quantfeed
    python scripts/feed_pipeline.py --profile phase1 --dry-run
    python scripts/feed_pipeline.py --profile phase1 --workers 5

Requirements: requests
"""

# requirements: requests

import argparse
import concurrent.futures
import json
import logging
import time
from datetime import datetime
from pathlib import Path

import requests

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "raw_data" / "generated"   # overridden by --sampled flag at runtime

FM_URL = "http://localhost:8001/api/v1"
DP_URL = "http://localhost:8004/api/v1"

VERSION_ID = 1  # Always version 1 for initial load

SUPPLIERS = {
    "quantfeed":            {"country": "US", "batches": ["2018", "2019", "2020", "2021", "2022", "2023", "2024"]},
    "northstar":            {"country": "US", "batches": ["2019", "2020", "2021", "2022", "2023", "2024"]},
    "eurometrics":          {"country": "EU", "batches": ["2020", "2021", "2022", "2023", "2024"]},
    "asialink":             {"country": "AS", "batches": ["2019", "2020", "2021", "2022", "2023", "2024"]},
    "premium_fundamentals": {"country": "US", "batches": ["2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024"]},
    "emerging_edge":        {"country": "EM", "batches": ["2020", "2021", "2022", "2023", "2024"]},
    "alpha_reports":        {"country": "US", "batches": ["2020", "2021", "2022", "2023", "2024"]},
    "snapshotdb":           {"country": "US", "batches": ["2020", "2021", "2022", "2023", "2024"]},
}

FILE_EXT_MAP = {
    "quantfeed":            "csv",
    "northstar":            "csv",
    "eurometrics":          "csv",
    "asialink":             "xml",
    "premium_fundamentals": "xlsx",
    "emerging_edge":        "xlsx",
    "alpha_reports":        "pdf",
    "snapshotdb":           "jpg",
}

# MIME types for multipart upload
MIME_TYPE_MAP = {
    "csv":  "text/csv",
    "xml":  "application/xml",
    "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "pdf":  "application/pdf",
    "jpg":  "image/jpeg",
    "jpeg": "image/jpeg",
}

log = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Filename resolver
# ---------------------------------------------------------------------------

def resolve_filename(supplier_code: str, batch_year: str) -> str:
    ext = FILE_EXT_MAP[supplier_code]
    if supplier_code == "snapshotdb":
        return f"snapshot_{batch_year}.{ext}"
    elif supplier_code == "alpha_reports":
        return f"alpha_{batch_year}.{ext}"
    elif supplier_code == "emerging_edge":
        return f"emerging_{batch_year}.{ext}"
    elif supplier_code == "premium_fundamentals":
        return f"premium_{batch_year}.{ext}"
    else:
        return f"{supplier_code}_{batch_year}.{ext}"


# ---------------------------------------------------------------------------
# File Manager helpers
# ---------------------------------------------------------------------------

def get_or_create_fm_supplier(code: str) -> int:
    """Return FM supplier.id for supplier_code, creating if needed."""
    resp = requests.get(f"{FM_URL}/suppliers", timeout=15)
    resp.raise_for_status()
    for s in resp.json():
        if s["supplier_code"] == code.lower():
            return s["id"]
    resp2 = requests.post(f"{FM_URL}/suppliers", json={"supplier_name": code}, timeout=15)
    if resp2.status_code in (200, 201):
        return resp2.json()["id"]
    if resp2.status_code in (409, 500):
        # 409 = explicit conflict; 500 = FM duplicate-key race condition — fetch again
        resp3 = requests.get(f"{FM_URL}/suppliers", timeout=15)
        resp3.raise_for_status()
        for s in resp3.json():
            if s["supplier_code"] == code.lower():
                return s["id"]
    resp2.raise_for_status()


def get_or_create_fm_batch(supplier_id: int, batch_name: str, country: str) -> int:
    """Return FM SupplierBatch.id, creating the batch record if needed.

    Note: SupplierBatch.supplier_batch_id is a string identifier;
    SupplierBatch.id is the integer PK used when uploading files.
    """
    resp = requests.get(f"{FM_URL}/supplier-batches", params={"supplier_id": supplier_id}, timeout=15)
    resp.raise_for_status()
    for b in resp.json():
        if b["supplier_batch_id"] == batch_name:
            return b["id"]
    resp2 = requests.post(
        f"{FM_URL}/supplier-batches",
        json={"supplier_batch_id": batch_name, "supplier_id": supplier_id, "country": country},
        timeout=15,
    )
    if resp2.status_code in (200, 201):
        return resp2.json()["id"]
    if resp2.status_code in (409, 500):
        # Race condition — fetch again
        resp3 = requests.get(f"{FM_URL}/supplier-batches", params={"supplier_id": supplier_id}, timeout=15)
        resp3.raise_for_status()
        for b in resp3.json():
            if b["supplier_batch_id"] == batch_name:
                return b["id"]
    resp2.raise_for_status()


def upload_file(fm_batch_pk: int, file_path: Path, ext: str) -> tuple[int, int]:
    """Upload file to FM. Returns (input_record_id, version_id).

    The upload endpoint expects multipart/form-data:
      - supplier_batch_id: int  (FM SupplierBatch.id — the PK)
      - version_id: int
      - file_type: str
      - file: binary
    """
    # Check if already uploaded (idempotent)
    check_resp = requests.get(
        f"{FM_URL}/supplier-batch-inputs",
        params={"supplier_batch_id": fm_batch_pk, "version_id": VERSION_ID},
        timeout=15,
    )
    if check_resp.status_code == 200 and check_resp.json():
        records = check_resp.json()
        if records:
            log.info(f"[FM] File already uploaded for batch_pk={fm_batch_pk} v{VERSION_ID}")
            return records[0]["id"], VERSION_ID

    mime = MIME_TYPE_MAP.get(ext, "application/octet-stream")
    with open(file_path, "rb") as fh:
        resp = requests.post(
            f"{FM_URL}/upload",
            data={
                "supplier_batch_id": fm_batch_pk,
                "version_id": VERSION_ID,
                "file_type": ext,
            },
            files={"file": (file_path.name, fh, mime)},
            timeout=1800,  # Large files may take a while to read/convert
        )
    if resp.status_code == 409:
        # Already exists — fetch it
        check_resp2 = requests.get(
            f"{FM_URL}/supplier-batch-inputs",
            params={"supplier_batch_id": fm_batch_pk, "version_id": VERSION_ID},
            timeout=15,
        )
        check_resp2.raise_for_status()
        records = check_resp2.json()
        if records:
            return records[0]["id"], VERSION_ID
    resp.raise_for_status()
    data = resp.json()
    return data["id"], data["version_id"]


# ---------------------------------------------------------------------------
# Data Processor helpers
# ---------------------------------------------------------------------------

def get_or_create_dp_supplier(code: str) -> int:
    """Return DP supplier.id, creating if needed."""
    resp = requests.get(f"{DP_URL}/suppliers", timeout=15)
    resp.raise_for_status()
    for s in resp.json():
        if s["supplier_code"] == code.lower():
            return s["id"]
    resp2 = requests.post(f"{DP_URL}/suppliers", json={"supplier_name": code}, timeout=15)
    if resp2.status_code in (200, 201):
        return resp2.json()["id"]
    if resp2.status_code in (409, 500):
        resp3 = requests.get(f"{DP_URL}/suppliers", timeout=15)
        resp3.raise_for_status()
        for s in resp3.json():
            if s["supplier_code"] == code.lower():
                return s["id"]
    resp2.raise_for_status()


def get_or_create_dp_batch(supplier_id: int, batch_name: str, country: str) -> int:
    """Return DP SupplierBatch.id, creating if needed."""
    resp = requests.get(f"{DP_URL}/supplier-batches", params={"supplier_id": supplier_id}, timeout=15)
    resp.raise_for_status()
    for b in resp.json():
        if b["supplier_batch_id"] == batch_name:
            return b["id"]
    resp2 = requests.post(
        f"{DP_URL}/supplier-batches",
        json={"supplier_batch_id": batch_name, "supplier_id": supplier_id, "country": country},
        timeout=15,
    )
    if resp2.status_code in (200, 201):
        return resp2.json()["id"]
    if resp2.status_code in (409, 500):
        resp3 = requests.get(f"{DP_URL}/supplier-batches", params={"supplier_id": supplier_id}, timeout=15)
        resp3.raise_for_status()
        for b in resp3.json():
            if b["supplier_batch_id"] == batch_name:
                return b["id"]
    resp2.raise_for_status()


# ---------------------------------------------------------------------------
# Core pipeline for one file
# ---------------------------------------------------------------------------

def process_one(supplier_code: str, batch_year: str, country: str, profile_name: str, dry_run: bool) -> dict:
    """Full pipeline for one file: FM upload → DP process → DP publish."""
    ext = FILE_EXT_MAP[supplier_code]
    filename = resolve_filename(supplier_code, batch_year)
    file_path = DATA_DIR / supplier_code / filename

    result: dict = {"supplier": supplier_code, "batch": batch_year, "file": str(file_path)}

    if not file_path.exists():
        log.warning(f"File not found: {file_path}")
        return {**result, "status": "FILE_NOT_FOUND"}

    if dry_run:
        log.info(f"[DRY RUN] Would process: {file_path}")
        return {**result, "status": "DRY_RUN"}

    # Use longer timeouts for large suppliers
    is_large = supplier_code in ("quantfeed", "northstar")
    process_timeout = 3600 if is_large else 600

    try:
        t0 = time.time()

        # --- Step 1: FM supplier ---
        fm_supplier_id = get_or_create_fm_supplier(supplier_code)

        # --- Step 2: FM batch (string identifier = "{supplier}_{year}_data") ---
        batch_name = f"{supplier_code}_{batch_year}_data"
        fm_batch_pk = get_or_create_fm_batch(fm_supplier_id, batch_name, country)
        result["fm_batch_id"] = fm_batch_pk

        # --- Step 3: Upload file ---
        t_upload = time.time()
        file_type = "jpeg" if ext == "jpg" else ext
        _, version_id = upload_file(fm_batch_pk, file_path, file_type)
        result["upload_ms"] = int((time.time() - t_upload) * 1000)
        result["version_id"] = version_id

        # --- Step 4: DP supplier + batch ---
        dp_supplier_id = get_or_create_dp_supplier(supplier_code)
        dp_batch_id = get_or_create_dp_batch(dp_supplier_id, batch_name, country)
        result["dp_batch_id"] = dp_batch_id

        # --- Step 5: Process ---
        t_proc = time.time()
        proc_resp = requests.post(
            f"{DP_URL}/process",
            json={
                "supplier_batch_id": dp_batch_id,
                "version_id": version_id,
                "profile_name": profile_name,
                "fm_batch_id": fm_batch_pk,  # FM and DP may have different batch ID sequences
            },
            timeout=process_timeout,
        )
        proc_resp.raise_for_status()
        proc_result = proc_resp.json()
        result["process_ms"] = int((time.time() - t_proc) * 1000)
        result["total_records"] = proc_result.get("total_records", 0)
        result["cleaned"] = proc_result.get("cleaned_count", 0)
        result["quarantine"] = proc_result.get("quarantine_count", 0)

        # --- Step 6: Publish ---
        t_pub = time.time()
        pub_resp = requests.put(
            f"{DP_URL}/publish/{dp_batch_id}",
            json={"supplier_batch_id": dp_batch_id, "profile_name": profile_name},
            timeout=300,
        )
        pub_resp.raise_for_status()
        pub_result = pub_resp.json()
        result["publish_ms"] = int((time.time() - t_pub) * 1000)
        result["published"] = pub_result.get("records_published", 0)
        result["total_ms"] = int((time.time() - t0) * 1000)
        result["status"] = "DONE"

    except requests.HTTPError as e:
        result["status"] = "ERROR"
        result["error"] = f"HTTP {e.response.status_code}: {e.response.text[:500]}"
        log.error(f"HTTP error for {supplier_code}/{batch_year}: {result['error']}")
    except Exception as e:
        result["status"] = "ERROR"
        result["error"] = str(e)
        log.error(f"Failed {supplier_code}/{batch_year}: {e}")

    log.info(
        f"[{supplier_code}/{batch_year}] {result.get('status')} | "
        f"records={result.get('total_records', '-')} "
        f"clean={result.get('cleaned', '-')} "
        f"quarantine={result.get('quarantine', '-')} "
        f"published={result.get('published', '-')} "
        f"total_ms={result.get('total_ms', '-')}"
    )
    return result


# ---------------------------------------------------------------------------
# Summary table
# ---------------------------------------------------------------------------

def print_summary(results: list) -> None:
    header = (
        f"{'Supplier':<22} {'Batch':<6} {'Status':<14} "
        f"{'Records':>8} {'Cleaned%':>9} {'Published':>10} "
        f"{'Upload_ms':>10} {'Process_ms':>11} {'Publish_ms':>11} {'Total_ms':>9}"
    )
    sep = "-" * len(header)
    print()
    print(sep)
    print(header)
    print(sep)
    for r in sorted(results, key=lambda x: (x["supplier"], x["batch"])):
        total = r.get("total_records", 0) or 0
        cleaned = r.get("cleaned", 0) or 0
        cleaned_pct = f"{cleaned / total * 100:.1f}%" if total > 0 else "N/A"
        print(
            f"{r['supplier']:<22} {r['batch']:<6} {r.get('status', 'UNKNOWN'):<14} "
            f"{total:>8} {cleaned_pct:>9} {r.get('published', '-'):>10} "
            f"{r.get('upload_ms', '-'):>10} {r.get('process_ms', '-'):>11} "
            f"{r.get('publish_ms', '-'):>11} {r.get('total_ms', '-'):>9}"
        )
    print(sep)

    # Counts
    done = sum(1 for r in results if r.get("status") == "DONE")
    errors = sum(1 for r in results if r.get("status") == "ERROR")
    not_found = sum(1 for r in results if r.get("status") == "FILE_NOT_FOUND")
    dry = sum(1 for r in results if r.get("status") == "DRY_RUN")
    print(f"\nSummary: {done} done, {errors} errors, {not_found} file_not_found, {dry} dry_run")
    print(f"Total files attempted: {len(results)}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="ESU Feed Pipeline — bulk upload and process data files")
    parser.add_argument("--profile", default="phase1", help="Profile name passed to the process endpoint (default: phase1)")
    parser.add_argument("--supplier", default=None, help="Process only this supplier (e.g. quantfeed)")
    parser.add_argument("--dry-run", action="store_true", help="Resolve files but do not call any API")
    parser.add_argument("--workers", type=int, default=3, help="Max concurrent workers (default: 3; quantfeed always uses 1)")
    parser.add_argument("--sampled", action="store_true", help="Use raw_data/sampled/ instead of raw_data/generated/ (10K-row samples)")
    args = parser.parse_args()

    if args.sampled:
        global DATA_DIR
        DATA_DIR = BASE_DIR / "raw_data" / "sampled"
        log.info(f"Using sampled data from: {DATA_DIR}")

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%H:%M:%S",
    )

    # Build work queue
    work_items: list[tuple[str, str, str]] = []
    for supplier_code, cfg in SUPPLIERS.items():
        if args.supplier and supplier_code != args.supplier:
            continue
        for batch_year in cfg["batches"]:
            work_items.append((supplier_code, batch_year, cfg["country"]))

    log.info(f"Work queue: {len(work_items)} file(s) | profile={args.profile} | dry_run={args.dry_run}")

    results: list[dict] = []

    # Separate quantfeed (serial) from everything else (parallel)
    quantfeed_items = [(s, y, c) for s, y, c in work_items if s == "quantfeed"]
    other_items = [(s, y, c) for s, y, c in work_items if s != "quantfeed"]

    # Process quantfeed serially (1M rows/file — avoid DB overload)
    for supplier_code, batch_year, country in quantfeed_items:
        results.append(process_one(supplier_code, batch_year, country, args.profile, args.dry_run))

    # Process others in parallel
    if other_items:
        max_workers = min(args.workers, len(other_items))
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(process_one, s, y, c, args.profile, args.dry_run): (s, y)
                for s, y, c in other_items
            }
            for future in concurrent.futures.as_completed(futures):
                try:
                    results.append(future.result())
                except Exception as exc:
                    s, y = futures[future]
                    log.error(f"Unhandled exception for {s}/{y}: {exc}")
                    results.append({"supplier": s, "batch": y, "status": "ERROR", "error": str(exc)})

    # Print summary table
    print_summary(results)

    # Save results to JSON
    scripts_dir = Path(__file__).parent
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = scripts_dir / f"pipeline_run_{args.profile}_{timestamp}.json"
    with open(output_path, "w") as fh:
        json.dump(results, fh, indent=2, default=str)
    log.info(f"Results saved to: {output_path}")


if __name__ == "__main__":
    main()
