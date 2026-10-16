#!/usr/bin/env python3
"""
Re-run ONLY the failed Phase B (data-processing) items from a phase2_data_*.json.

- Reuses the existing AI setup (rule associations + field mappings) — NO AI calls.
- Does NOT reset/clean the whole pipeline.
- For each failed (supplier-combo, batch-year): clears that batch's partial rows
  (idempotent, leaves other years' successful data intact), then re-runs
  process + publish via phase2_run.process_one.

Usage:
  python3 scripts/rerun_failed.py                 # latest phase2_data_*.json, 2 workers
  python3 scripts/rerun_failed.py --data-json <f> --workers 2
  python3 scripts/rerun_failed.py --dry-run
"""
import argparse
import concurrent.futures
import glob
import json
import logging
import os
import sys
from datetime import datetime
from pathlib import Path

import pymysql

sys.path.insert(0, str(Path(__file__).parent))
from phase2_run import (  # noqa: E402
    process_one, combo_supplier_code, BASE_SUPPLIERS,
    DP_URL, get_or_create_supplier, get_or_create_batch,
)

DB = dict(host="127.0.0.1", port=3307, user="root", password="esu_root_pass",
          database="esu_data_processor_db")

log = logging.getLogger("rerun")


def clear_batch_rows(supplier_code: str, dp_batch_id: int) -> None:
    """Delete only this batch's rows from the supplier's data tables (idempotent)."""
    conn = pymysql.connect(**DB)
    try:
        with conn.cursor() as cur:
            for suf in ("raw_data", "clean_data", "quarantine_data"):
                tbl = f"{supplier_code}_{suf}"
                try:
                    cur.execute(f"DELETE FROM `{tbl}` WHERE supplier_batch_id=%s", (dp_batch_id,))
                except Exception:
                    pass  # table may not exist yet (fully-failed supplier)
        conn.commit()
    finally:
        conn.close()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-json", default=None, help="phase2_data_*.json (default: latest)")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--profile", default="phase2")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s", datefmt="%H:%M:%S")

    dj = args.data_json or sorted(
        glob.glob(str(Path(__file__).parent / "phase2_data_*.json")), key=os.path.getmtime
    )[-1]
    rows = json.load(open(dj))
    failed = [r for r in rows if r.get("status") != "DONE"]
    log.info(f"Source: {dj}")
    log.info(f"Failed items to re-run: {len(failed)} (of {len(rows)}) | workers={args.workers} | dry_run={args.dry_run}")

    def do_one(r: dict) -> dict:
        base = r["base_supplier"]
        combo = r["combo"]
        year = str(r["batch"])
        supplier_code = combo_supplier_code(base, combo)
        country = BASE_SUPPLIERS[base]["country"]
        batch_name = f"{supplier_code}_{year}_data"
        try:
            dp_sid = get_or_create_supplier(DP_URL, supplier_code, base)
            dp_bid = get_or_create_batch(DP_URL, dp_sid, batch_name, country)
            if not args.dry_run:
                clear_batch_rows(supplier_code, dp_bid)
        except Exception as e:
            log.error(f"prep failed {supplier_code}/{year}: {e}")
        return process_one(base, year, combo, args.profile, args.dry_run)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(do_one, r): r for r in failed}
        for f in concurrent.futures.as_completed(futs):
            try:
                results.append(f.result())
            except Exception as exc:
                r = futs[f]
                log.error(f"unhandled {r.get('combo')}/{r.get('batch')}: {exc}")
                results.append({**r, "status": "ERROR", "error": str(exc)})

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = Path(__file__).parent / f"rerun_failed_{ts}.json"
    json.dump(results, open(out, "w"), indent=2, default=str)

    done = sum(1 for r in results if r.get("status") == "DONE")
    err = len(results) - done
    print(f"\n{'='*70}\n  RE-RUN COMPLETE — {done} done, {err} still failing (of {len(results)})\n{'='*70}")
    print(f"  Results: {out}")
    if err:
        from collections import defaultdict
        em = defaultdict(int)
        for r in results:
            if r.get("status") != "DONE":
                em[str(r.get("error", ""))[:90]] += 1
        print("  Remaining errors:")
        for m, c in sorted(em.items(), key=lambda x: -x[1]):
            print(f"    [{c}] {m}")


if __name__ == "__main__":
    main()
