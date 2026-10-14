#!/usr/bin/env python3
"""
Republish all READY clean records to the Financial API via the data-processor.
Run after resetting clean_data status from PUBLISHED → READY.
"""
import time
import logging
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

DP_URL = "http://localhost:8004/api/v1"

# All batch IDs that have clean data (batch_id → supplier_batch_id label)
# quantfeed: 1-7, northstar: 8,12,13, eurometrics: 14-18,
# asialink: 19-24, premium_fundamentals: 25-32, emerging_edge: 33-37
BATCH_IDS = list(range(1, 38))   # 1..37 inclusive


def publish_batch(batch_id: int) -> dict:
    t0 = time.time()
    try:
        resp = requests.put(
            f"{DP_URL}/publish/{batch_id}",
            timeout=900,
        )
        elapsed = int((time.time() - t0) * 1000)
        if resp.status_code == 200:
            data = resp.json()
            status = data.get("status", "?")
            count = data.get("records_published", 0)
            log.info(f"[batch {batch_id}] {status} | published={count} | {elapsed}ms")
            return {"batch_id": batch_id, "status": status, "published": count, "ms": elapsed}
        else:
            log.error(f"[batch {batch_id}] HTTP {resp.status_code}: {resp.text[:200]} | {elapsed}ms")
            return {"batch_id": batch_id, "status": "ERROR", "published": 0, "ms": elapsed}
    except Exception as e:
        elapsed = int((time.time() - time.time()) * 1000)
        log.error(f"[batch {batch_id}] EXCEPTION: {e}")
        return {"batch_id": batch_id, "status": "EXCEPTION", "published": 0, "ms": 0}


def main():
    log.info(f"Republishing {len(BATCH_IDS)} batches with max 4 workers...")

    results = []
    # Use 4 parallel workers — enough to keep throughput without overwhelming the DB
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(publish_batch, bid): bid for bid in BATCH_IDS}
        for fut in as_completed(futures):
            results.append(fut.result())

    results.sort(key=lambda r: r["batch_id"])

    print("\n--- Results ---")
    total_published = 0
    for r in results:
        print(f"  batch {r['batch_id']:3d}: {r['status']:15s} published={r['published']:6d}  {r['ms']}ms")
        total_published += r["published"]

    done = sum(1 for r in results if r["status"] in ("PUBLISHED", "NO_RECORDS"))
    errors = sum(1 for r in results if r["status"] not in ("PUBLISHED", "NO_RECORDS"))
    print(f"\nTotal published: {total_published}")
    print(f"Done: {done}  Errors: {errors}")


if __name__ == "__main__":
    main()
