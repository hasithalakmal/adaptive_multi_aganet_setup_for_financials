#!/usr/bin/env python3
"""
Phase 2 Execution Script — ESU Adaptive Multi-Agent Financial Data Pipeline.

Runs all 72 supplier × AI-model × communication-pattern combinations through
two sequential phases:

  Phase A (AI Ingestion):
    For each combination — upload file, trigger AI ingestion to set up rule
    associations and field mappings. Runs parallel per AI model type (claude /
    groq / ollama each have their own concurrency), but serial within the same
    model (to avoid API rate limits).

  Phase B (Data Processing):
    For each combination — process data through Validation + Transformation
    rules, then publish to Financial API. Parallel across all combinations.

Usage:
    python scripts/phase2_run.py --phase ai                  # AI ingestion only
    python scripts/phase2_run.py --phase data                # data processing only
    python scripts/phase2_run.py --phase all                 # both phases
    python scripts/phase2_run.py --phase all --test          # use sampled data (fast)
    python scripts/phase2_run.py --phase ai --combo claude_pipeline   # one combo only
    python scripts/phase2_run.py --phase all --base-supplier quantfeed  # one dataset
    python scripts/phase2_run.py --phase ai --dry-run        # show plan without calling APIs

Model/pattern shortcodes (used in supplier names and the --combo filter):
    claude_pipeline, claude_planner, claude_p2p
    groq_pipeline,   groq_planner,   groq_p2p
    ollama_pipeline, ollama_planner, ollama_p2p

Supplier name format: <base_supplier>_<model>_<pattern>
  e.g. alpha_reports_claude_pipeline, premium_fundamentals_groq_p2p

Requirements: requests
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import logging
import time
from datetime import datetime
from pathlib import Path

import requests

# ─── Constants ────────────────────────────────────────────────────────────────

BASE_DIR = Path(__file__).parent.parent
GENERATED_DIR = BASE_DIR / "raw_data" / "generated"
SAMPLED_DIR   = BASE_DIR / "raw_data" / "sampled"

FM_URL  = "http://localhost:8001/api/v1"
DP_URL  = "http://localhost:8004/api/v1"
MAM_URL = "http://localhost:8005/api/v1"

VERSION_ID = 1

# ── AI model → agent_type + model + communication_method mapping ─────────────
# Model shortcodes used in supplier names:
#   gptoss    = Groq openai/gpt-oss-20b   (cheap + fast)
#   gptoss120 = Groq openai/gpt-oss-120b  (larger OpenAI-OSS, best reasoning)
#   qwen      = Groq qwen/qwen3.8-27b     (different model family)
#   ollama    = Ollama llama3.1:8b        (local, free — kept but not run initially)
#   claude    = Anthropic Claude Sonnet 4.6 (kept for completeness; not run by default)
# Pattern shortcodes:
#   pipeline = pipeline (sequential, no planner)
#   planner  = centralized_planner (LLM decides execution order)
#   p2p      = peer_to_peer (shared-state message board)
#
# `model`       = provider model id passed to the LLM client (None = provider default)
# `model_label` = stable label used for cost lookup + dashboard reporting

COMBOS = {
    # Claude — retained but NOT run unless explicitly selected (--models claude)
    "claude_pipeline": {"agent_type": "claude", "model": None, "model_label": "claude", "communication_method": "pipeline"},
    "claude_planner":  {"agent_type": "claude", "model": None, "model_label": "claude", "communication_method": "centralized_planner"},
    "claude_p2p":      {"agent_type": "claude", "model": None, "model_label": "claude", "communication_method": "peer_to_peer"},
    # gpt-oss-20b (Groq) — cheap + fast
    "gptoss_pipeline": {"agent_type": "groq", "model": "openai/gpt-oss-20b", "model_label": "gpt-oss-20b", "communication_method": "pipeline"},
    "gptoss_planner":  {"agent_type": "groq", "model": "openai/gpt-oss-20b", "model_label": "gpt-oss-20b", "communication_method": "centralized_planner"},
    "gptoss_p2p":      {"agent_type": "groq", "model": "openai/gpt-oss-20b", "model_label": "gpt-oss-20b", "communication_method": "peer_to_peer"},
    # gpt-oss-120b (Groq) — larger OpenAI-OSS, best reasoning, still cheap
    "gptoss120_pipeline": {"agent_type": "groq", "model": "openai/gpt-oss-120b", "model_label": "gpt-oss-120b", "communication_method": "pipeline"},
    "gptoss120_planner":  {"agent_type": "groq", "model": "openai/gpt-oss-120b", "model_label": "gpt-oss-120b", "communication_method": "centralized_planner"},
    "gptoss120_p2p":      {"agent_type": "groq", "model": "openai/gpt-oss-120b", "model_label": "gpt-oss-120b", "communication_method": "peer_to_peer"},
    # qwen3.8-27b (Groq) — different model family
    "qwen_pipeline":   {"agent_type": "groq", "model": "qwen/qwen3.8-27b", "model_label": "qwen3.8-27b", "communication_method": "pipeline"},
    "qwen_planner":    {"agent_type": "groq", "model": "qwen/qwen3.8-27b", "model_label": "qwen3.8-27b", "communication_method": "centralized_planner"},
    "qwen_p2p":        {"agent_type": "groq", "model": "qwen/qwen3.8-27b", "model_label": "qwen3.8-27b", "communication_method": "peer_to_peer"},
    # ollama local llama — KEPT, but excluded from initial run (run later with --models ollama)
    "ollama_pipeline": {"agent_type": "ollama", "model": "llama3.1:8b", "model_label": "llama3.1-8b", "communication_method": "pipeline"},
    "ollama_planner":  {"agent_type": "ollama", "model": "llama3.1:8b", "model_label": "llama3.1-8b", "communication_method": "centralized_planner"},
    "ollama_p2p":      {"agent_type": "ollama", "model": "llama3.1:8b", "model_label": "llama3.1-8b", "communication_method": "peer_to_peer"},
}

# Group combos by model for rate-limit-aware parallelism.
# Groups run in parallel; combos within a group run serially.
# Each Groq model is its own group so they parallelize (Groq paid-tier
# limits are per-model, so different models don't contend).
MODEL_GROUPS = {
    "claude":    ["claude_pipeline", "claude_planner", "claude_p2p"],
    "gptoss":    ["gptoss_pipeline", "gptoss_planner", "gptoss_p2p"],
    "gptoss120": ["gptoss120_pipeline", "gptoss120_planner", "gptoss120_p2p"],
    "qwen":      ["qwen_pipeline",   "qwen_planner",   "qwen_p2p"],
    "ollama":    ["ollama_pipeline", "ollama_planner", "ollama_p2p"],
}

BASE_SUPPLIERS = {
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

MIME_TYPE_MAP = {
    "csv":  "text/csv",
    "xml":  "application/xml",
    "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "pdf":  "application/pdf",
    "jpg":  "image/jpeg",
    "jpeg": "image/jpeg",
}

AI_INGEST_POLL_INTERVAL = 10   # seconds between status polls
AI_INGEST_TIMEOUT       = 600  # max seconds to wait for one AI ingestion job

log = logging.getLogger(__name__)


# ─── Helpers ──────────────────────────────────────────────────────────────────

def combo_supplier_code(base: str, combo_key: str) -> str:
    return f"{base}_{combo_key}"


def resolve_filename(base_supplier: str, batch_year: str) -> str:
    ext = FILE_EXT_MAP[base_supplier]
    if base_supplier == "snapshotdb":
        return f"snapshot_{batch_year}.{ext}"
    elif base_supplier == "alpha_reports":
        return f"alpha_{batch_year}.{ext}"
    elif base_supplier == "emerging_edge":
        return f"emerging_{batch_year}.{ext}"
    elif base_supplier == "premium_fundamentals":
        return f"premium_{batch_year}.{ext}"
    else:
        return f"{base_supplier}_{batch_year}.{ext}"


def get_or_create_supplier(api_url: str, supplier_code: str, base_supplier_code: str = None) -> int:
    resp = requests.get(f"{api_url}/suppliers", timeout=15)
    resp.raise_for_status()
    code_lower = supplier_code.lower()
    for s in resp.json():
        if s["supplier_code"] == code_lower:
            return s["id"]
    body = {"supplier_name": supplier_code}
    if base_supplier_code:
        body["base_supplier_code"] = base_supplier_code
    resp2 = requests.post(f"{api_url}/suppliers", json=body, timeout=15)
    if resp2.status_code in (200, 201):
        return resp2.json()["id"]
    if resp2.status_code in (409, 500):
        resp3 = requests.get(f"{api_url}/suppliers", timeout=15)
        resp3.raise_for_status()
        for s in resp3.json():
            if s["supplier_code"] == code_lower:
                return s["id"]
    resp2.raise_for_status()


def get_or_create_batch(api_url: str, supplier_id: int, batch_name: str, country: str) -> int:
    resp = requests.get(f"{api_url}/supplier-batches", params={"supplier_id": supplier_id}, timeout=15)
    resp.raise_for_status()
    for b in resp.json():
        if b["supplier_batch_id"] == batch_name:
            return b["id"]
    resp2 = requests.post(
        f"{api_url}/supplier-batches",
        json={"supplier_batch_id": batch_name, "supplier_id": supplier_id, "country": country},
        timeout=15,
    )
    if resp2.status_code in (200, 201):
        return resp2.json()["id"]
    if resp2.status_code in (409, 500):
        resp3 = requests.get(f"{api_url}/supplier-batches", params={"supplier_id": supplier_id}, timeout=15)
        resp3.raise_for_status()
        for b in resp3.json():
            if b["supplier_batch_id"] == batch_name:
                return b["id"]
    resp2.raise_for_status()


def upload_file(fm_batch_pk: int, file_path: Path, ext: str) -> tuple:
    check = requests.get(
        f"{FM_URL}/supplier-batch-inputs",
        params={"supplier_batch_id": fm_batch_pk, "version_id": VERSION_ID},
        timeout=15,
    )
    if check.status_code == 200 and check.json():
        records = check.json()
        if records:
            return records[0]["id"], VERSION_ID

    mime = MIME_TYPE_MAP.get(ext, "application/octet-stream")
    file_type = "jpeg" if ext == "jpg" else ext
    with open(file_path, "rb") as fh:
        resp = requests.post(
            f"{FM_URL}/upload",
            data={"supplier_batch_id": fm_batch_pk, "version_id": VERSION_ID, "file_type": file_type},
            files={"file": (file_path.name, fh, mime)},
            timeout=1800,
        )
    if resp.status_code == 409:
        check2 = requests.get(
            f"{FM_URL}/supplier-batch-inputs",
            params={"supplier_batch_id": fm_batch_pk, "version_id": VERSION_ID},
            timeout=15,
        )
        check2.raise_for_status()
        records = check2.json()
        if records:
            return records[0]["id"], VERSION_ID
    resp.raise_for_status()
    data = resp.json()
    return data["id"], data["version_id"]


def run_ai_ingestion(supplier_code: str, dp_supplier_id: int, dp_batch_id: int,
                     version_id: int, country: str, combo_key: str) -> dict:
    """Trigger multi-agent ingestion and poll until complete. Returns result dict."""
    combo = COMBOS[combo_key]
    payload = {
        "supplier_batch_id": dp_batch_id,
        "version_id": version_id,
        "supplier_id": dp_supplier_id,
        "country": country,
        "agent_type": combo["agent_type"],
        "model": combo.get("model"),
        "model_label": combo.get("model_label"),
        "communication_method": combo["communication_method"],
        "supplier_code": supplier_code,
    }
    resp = requests.post(f"{MAM_URL}/ingest", json=payload, timeout=30)
    resp.raise_for_status()
    job = resp.json()
    job_id = job["job_id"]

    deadline = time.time() + AI_INGEST_TIMEOUT
    while time.time() < deadline:
        time.sleep(AI_INGEST_POLL_INTERVAL)
        status_resp = requests.get(f"{MAM_URL}/ingest/status/{job_id}", timeout=15)
        status_resp.raise_for_status()
        status = status_resp.json()
        if status["status"] in ("COMPLETED", "FAILED"):
            return status
    return {"status": "TIMEOUT", "job_id": job_id}


# ─── Phase A: AI Ingestion ────────────────────────────────────────────────────

def ai_ingest_one(base_supplier: str, batch_year: str, combo_key: str,
                  data_dir: Path, dry_run: bool) -> dict:
    """Upload file and run AI ingestion for one base_supplier × batch_year × combo."""
    supplier_code = combo_supplier_code(base_supplier, combo_key)
    country = BASE_SUPPLIERS[base_supplier]["country"]
    ext = FILE_EXT_MAP[base_supplier]
    filename = resolve_filename(base_supplier, batch_year)
    file_path = data_dir / base_supplier / filename
    batch_name = f"{supplier_code}_{batch_year}_data"

    result = {
        "phase": "ai",
        "supplier": supplier_code,
        "base_supplier": base_supplier,
        "combo": combo_key,
        "batch": batch_year,
        "file": str(file_path),
    }

    if not file_path.exists():
        return {**result, "status": "FILE_NOT_FOUND"}

    if dry_run:
        return {**result, "status": "DRY_RUN"}

    try:
        t0 = time.time()

        fm_supplier_id = get_or_create_supplier(FM_URL, supplier_code, base_supplier)
        fm_batch_pk = get_or_create_batch(FM_URL, fm_supplier_id, batch_name, country)

        _, version_id = upload_file(fm_batch_pk, file_path, ext)
        result["version_id"] = version_id

        dp_supplier_id = get_or_create_supplier(DP_URL, supplier_code, base_supplier)
        dp_batch_id = get_or_create_batch(DP_URL, dp_supplier_id, batch_name, country)
        result["dp_batch_id"] = dp_batch_id

        ai_result = run_ai_ingestion(
            supplier_code=supplier_code,
            dp_supplier_id=dp_supplier_id,
            dp_batch_id=dp_batch_id,
            version_id=version_id,
            country=country,
            combo_key=combo_key,
        )

        result["ai_status"] = ai_result.get("status")
        result["total_ms"] = int((time.time() - t0) * 1000)

        if ai_result.get("status") == "COMPLETED":
            ai_exec = (ai_result.get("result") or {}).get("ai_execution", {})
            result["tokens_in"] = ai_exec.get("total_tokens_in", 0)
            result["tokens_out"] = ai_exec.get("total_tokens_out", 0)
            result["cost_usd"] = ai_exec.get("estimated_cost_usd", 0)
            result["rules_mapped"] = ai_exec.get("rules_mapped", 0)
            result["rules_created"] = ai_exec.get("rules_created", 0)
            result["field_mappings"] = ai_exec.get("field_mappings_created", 0)
            result["status"] = "DONE"
        else:
            result["status"] = ai_result.get("status", "FAILED")
            result["error"] = ai_result.get("error", "")

    except requests.HTTPError as e:
        result["status"] = "ERROR"
        result["error"] = f"HTTP {e.response.status_code}: {e.response.text[:300]}"
        log.error(f"[AI] HTTP error {supplier_code}/{batch_year}: {result['error']}")
    except Exception as e:
        result["status"] = "ERROR"
        result["error"] = str(e)
        log.error(f"[AI] Failed {supplier_code}/{batch_year}: {e}")

    log.info(
        f"[AI] {supplier_code}/{batch_year} | {result.get('status')} | "
        f"tokens_in={result.get('tokens_in', '-')} tokens_out={result.get('tokens_out', '-')} "
        f"cost=${result.get('cost_usd', 0):.4f} rules={result.get('rules_mapped', '-')} "
        f"total_ms={result.get('total_ms', '-')}"
    )
    return result


# ─── Phase B: Data Processing ─────────────────────────────────────────────────

def process_one(base_supplier: str, batch_year: str, combo_key: str,
                profile_name: str, dry_run: bool) -> dict:
    """Run data processing + publish for one supplier × batch × combo."""
    supplier_code = combo_supplier_code(base_supplier, combo_key)
    country = BASE_SUPPLIERS[base_supplier]["country"]
    batch_name = f"{supplier_code}_{batch_year}_data"

    result = {
        "phase": "data",
        "supplier": supplier_code,
        "base_supplier": base_supplier,
        "combo": combo_key,
        "batch": batch_year,
    }

    if dry_run:
        return {**result, "status": "DRY_RUN"}

    # Large / slow-processing suppliers get a generous timeout. 10K-row batches
    # (emerging_edge, premium_fundamentals) and the heavy PDF/OCR suppliers can
    # exceed 600s with per-row inserts, so give everything a comfortable ceiling.
    is_large = base_supplier in ("quantfeed", "northstar", "premium_fundamentals",
                                 "emerging_edge", "alpha_reports", "snapshotdb", "asialink")
    process_timeout = 3600 if is_large else 1800

    try:
        t0 = time.time()

        dp_supplier_id = get_or_create_supplier(DP_URL, supplier_code, base_supplier)
        dp_batch_id = get_or_create_batch(DP_URL, dp_supplier_id, batch_name, country)

        fm_supplier_id = get_or_create_supplier(FM_URL, supplier_code, base_supplier)
        fm_batch_id = get_or_create_batch(FM_URL, fm_supplier_id, batch_name, country)

        # Process
        t_proc = time.time()
        proc_resp = requests.post(
            f"{DP_URL}/process",
            json={
                "supplier_batch_id": dp_batch_id,
                "version_id": VERSION_ID,
                "profile_name": profile_name,
                "fm_batch_id": fm_batch_id,
            },
            timeout=process_timeout,
        )
        proc_resp.raise_for_status()
        proc = proc_resp.json()
        result["process_ms"] = int((time.time() - t_proc) * 1000)
        result["total_records"] = proc.get("total_records", 0)
        result["cleaned"] = proc.get("cleaned_count", 0)
        result["quarantine"] = proc.get("quarantine_count", 0)

        # Publish
        t_pub = time.time()
        pub_resp = requests.put(
            f"{DP_URL}/publish/{dp_batch_id}",
            json={"supplier_batch_id": dp_batch_id, "profile_name": profile_name},
            timeout=300,
        )
        pub_resp.raise_for_status()
        pub = pub_resp.json()
        result["publish_ms"] = int((time.time() - t_pub) * 1000)
        result["published"] = pub.get("records_published", 0)
        result["total_ms"] = int((time.time() - t0) * 1000)
        result["status"] = "DONE"

    except requests.HTTPError as e:
        result["status"] = "ERROR"
        result["error"] = f"HTTP {e.response.status_code}: {e.response.text[:300]}"
        log.error(f"[DATA] HTTP error {supplier_code}/{batch_year}: {result['error']}")
    except Exception as e:
        result["status"] = "ERROR"
        result["error"] = str(e)
        log.error(f"[DATA] Failed {supplier_code}/{batch_year}: {e}")

    log.info(
        f"[DATA] {supplier_code}/{batch_year} | {result.get('status')} | "
        f"records={result.get('total_records', '-')} clean={result.get('cleaned', '-')} "
        f"published={result.get('published', '-')} total_ms={result.get('total_ms', '-')}"
    )
    return result


# ─── Work queue builders ───────────────────────────────────────────────────────

def build_work_items(combo_filter: str = None, base_supplier_filter: str = None,
                     only_models: list = None) -> list:
    items = []
    for base, cfg in BASE_SUPPLIERS.items():
        if base_supplier_filter and base != base_supplier_filter:
            continue
        for combo_key in COMBOS:
            if combo_filter and combo_key != combo_filter:
                continue
            if only_models:
                model_part = combo_key.split("_")[0]
                if model_part not in only_models:
                    continue
            for year in cfg["batches"]:
                items.append((base, year, combo_key, cfg["country"]))
    return items


# ─── Summary ──────────────────────────────────────────────────────────────────

def print_summary(results: list, phase: str) -> None:
    done = sum(1 for r in results if r.get("status") == "DONE")
    errors = sum(1 for r in results if r.get("status") == "ERROR")
    skipped = len(results) - done - errors

    print(f"\n{'='*80}")
    print(f"  Phase {phase.upper()} complete — {done} done, {errors} errors, {skipped} skipped")
    print(f"{'='*80}")

    if phase in ("ai", "all"):
        total_cost = sum(r.get("cost_usd", 0) or 0 for r in results if r.get("phase") == "ai")
        total_tin  = sum(r.get("tokens_in", 0) or 0 for r in results if r.get("phase") == "ai")
        total_tout = sum(r.get("tokens_out", 0) or 0 for r in results if r.get("phase") == "ai")
        print(f"  AI tokens:  in={total_tin:,}  out={total_tout:,}  est. cost=${total_cost:.4f}")

    if errors:
        print("\n  Errors:")
        for r in results:
            if r.get("status") == "ERROR":
                print(f"    {r.get('supplier', '?')}/{r.get('batch', '?')}: {r.get('error', '')[:120]}")


# ─── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 2 two-phase AI + data pipeline runner")
    parser.add_argument("--phase", choices=["ai", "data", "all"], default="all",
                        help="Which phase to run (default: all)")
    parser.add_argument("--test", action="store_true",
                        help="Use raw_data/sampled/ (10K-row files) instead of raw_data/generated/")
    parser.add_argument("--combo", default=None,
                        help="Run only this combo (e.g. groq_pipeline)")
    parser.add_argument("--models", default=None,
                        help="Comma-separated model filter (e.g. groq,ollama — skips claude)")
    parser.add_argument("--base-supplier", default=None,
                        help="Run only this base supplier (e.g. quantfeed)")
    parser.add_argument("--profile", default="phase2",
                        help="Profile name for processing runs (default: phase2)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show work plan without making any API calls")
    parser.add_argument("--data-workers", type=int, default=4,
                        help="Parallel workers for data processing phase (default: 4)")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%H:%M:%S",
    )

    data_dir = SAMPLED_DIR if args.test else GENERATED_DIR
    log.info(f"Data directory: {data_dir}")

    only_models = [m.strip() for m in args.models.split(",")] if args.models else None
    if only_models:
        log.info(f"Model filter: {only_models}")

    work_items = build_work_items(
        combo_filter=args.combo,
        base_supplier_filter=args.base_supplier,
        only_models=only_models,
    )
    log.info(f"Total work items: {len(work_items)} | phase={args.phase} | dry_run={args.dry_run}")

    all_results = []
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    scripts_dir = Path(__file__).parent

    # ── Phase A: AI Ingestion ─────────────────────────────────────────────────
    if args.phase in ("ai", "all"):
        log.info("\n=== Phase A: AI Ingestion ===")
        log.info("Strategy: providers run in parallel; models of the SAME provider run "
                 "serially (Groq models share one org rate limit, so parallelising them "
                 "causes 429s/failures — esp. gpt-oss-120b).")

        from concurrent.futures import ThreadPoolExecutor, as_completed
        from collections import defaultdict

        def run_model_group(model_name: str, combos_in_group: list) -> list:
            group_results = []
            for combo_key in combos_in_group:
                combo_items = [(b, y, c, co) for b, y, c, co in work_items if c == combo_key]
                for base, year, _, country in combo_items:
                    r = ai_ingest_one(base, year, combo_key, data_dir, args.dry_run)
                    group_results.append(r)
            return group_results

        # Only launch groups that have work after combo/model filtering
        active_groups = {
            model: combos for model, combos in MODEL_GROUPS.items()
            if any((b, y, c, co) for b, y, c, co in work_items if c in combos)
        }

        # Bucket model-groups by provider (agent_type). Providers run in parallel;
        # model-groups within a provider run serially to avoid shared-limit contention.
        provider_of = {model: COMBOS[combos[0]]["agent_type"]
                       for model, combos in active_groups.items()}
        by_provider = defaultdict(list)
        for model, combos in active_groups.items():
            by_provider[provider_of[model]].append((model, combos))

        def run_provider(provider: str, groups: list) -> list:
            results = []
            for model, combos in groups:      # serial within a provider
                log.info(f"[AI] provider={provider} starting model group '{model}'")
                results.extend(run_model_group(model, combos))
            return results

        ai_results = []
        with ThreadPoolExecutor(max_workers=max(1, len(by_provider))) as executor:
            futures = {
                executor.submit(run_provider, provider, groups): provider
                for provider, groups in by_provider.items()
            }
            for future in as_completed(futures):
                provider = futures[future]
                try:
                    ai_results.extend(future.result())
                except Exception as exc:
                    log.error(f"Provider {provider} failed: {exc}")

        all_results.extend(ai_results)
        print_summary(ai_results, "ai")

        ai_out = scripts_dir / f"phase2_ai_{timestamp}.json"
        with open(ai_out, "w") as fh:
            json.dump(ai_results, fh, indent=2, default=str)
        log.info(f"AI results saved: {ai_out}")

    # ── Phase B: Data Processing ───────────────────────────────────────────────
    if args.phase in ("data", "all"):
        log.info("\n=== Phase B: Data Processing + Publish ===")

        # quantfeed runs serially (large files)
        qf_items   = [(b, y, c, co) for b, y, c, co in work_items if b == "quantfeed"]
        other_items = [(b, y, c, co) for b, y, c, co in work_items if b != "quantfeed"]

        data_results = []

        for base, year, combo_key, _ in qf_items:
            data_results.append(process_one(base, year, combo_key, args.profile, args.dry_run))

        if other_items:
            workers = min(args.data_workers, len(other_items))
            with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
                futures = {
                    executor.submit(process_one, b, y, c, args.profile, args.dry_run): (b, y, c)
                    for b, y, c, _ in other_items
                }
                for future in concurrent.futures.as_completed(futures):
                    b, y, c = futures[future]
                    try:
                        data_results.append(future.result())
                    except Exception as exc:
                        log.error(f"Unhandled exception {b}/{y}/{c}: {exc}")
                        data_results.append({"supplier": combo_supplier_code(b, c), "batch": y,
                                             "status": "ERROR", "error": str(exc)})

        all_results.extend(data_results)
        print_summary(data_results, "data")

        data_out = scripts_dir / f"phase2_data_{timestamp}.json"
        with open(data_out, "w") as fh:
            json.dump(data_results, fh, indent=2, default=str)
        log.info(f"Data results saved: {data_out}")

    # ── Combined output ────────────────────────────────────────────────────────
    combined_out = scripts_dir / f"phase2_run_{args.phase}_{timestamp}.json"
    with open(combined_out, "w") as fh:
        json.dump(all_results, fh, indent=2, default=str)
    log.info(f"Combined results saved: {combined_out}")


if __name__ == "__main__":
    main()
