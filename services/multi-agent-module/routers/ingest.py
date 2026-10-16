"""
AI ingestion router.
POST /ingest  — triggers the multi-agent pipeline asynchronously, returns a job_id.
GET  /ingest/status/{job_id} — polls job status.

Jobs are stored in-memory (POC). In production, use Redis or a task queue.
"""
import os
import tempfile
import time
import uuid
from fastapi import APIRouter, HTTPException, BackgroundTasks
import httpx

from config import settings
from schemas import IngestRequest, IngestJobStatus
from llm_clients.factory import get_llm_client
from orchestrators.factory import get_orchestrator

router = APIRouter()

# In-memory job store
_jobs: dict[str, IngestJobStatus] = {}


def _download_csv(fm_batch_id: int, version_id: int) -> str:
    """Download the converted CSV from File Manager and save to a temp file.
    Returns the local temp file path."""
    with httpx.Client(timeout=120) as client:
        resp = client.get(
            f"{settings.FILE_MANAGER_URL}/api/v1/download/converted/{fm_batch_id}/{version_id}"
        )
        resp.raise_for_status()
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".csv", prefix="mam_")
    tmp.write(resp.content)
    tmp.flush()
    tmp.close()
    return tmp.name


def _run_ingest(job_id: str, req: IngestRequest):
    _jobs[job_id].status = "RUNNING"
    t_start = time.time()
    csv_path = None
    try:
        # 1. Resolve FM batch ID (req.supplier_batch_id is the DP batch ID;
        #    FM may have a different sequence). We look up by supplier + batch name.
        #    Simplest: try supplier_batch_id directly as FM batch id first, then fall back.
        fm_batch_id = req.supplier_batch_id
        try:
            csv_path = _download_csv(fm_batch_id, req.version_id)
        except Exception:
            # Fall back: look up FM batch ID by supplier_code + batch name
            with httpx.Client(timeout=30) as client:
                sup_resp = client.get(f"{settings.FILE_MANAGER_URL}/api/v1/suppliers")
                sup_resp.raise_for_status()
                supplier_code_lower = req.supplier_code.lower()
                fm_supplier_id = next(
                    (s["id"] for s in sup_resp.json() if s["supplier_code"] == supplier_code_lower),
                    None
                )
                if fm_supplier_id:
                    batch_resp = client.get(
                        f"{settings.FILE_MANAGER_URL}/api/v1/supplier-batches",
                        params={"supplier_id": fm_supplier_id}
                    )
                    batch_resp.raise_for_status()
                    fm_batch_id = next(
                        (b["id"] for b in batch_resp.json()),
                        req.supplier_batch_id
                    )
            csv_path = _download_csv(fm_batch_id, req.version_id)

        # 2. Build LLM client with per-request overrides
        llm = get_llm_client(
            agent_type=req.agent_type or None,
            claude_api_key=None,
            groq_api_key=None,
            model=req.model or None,
            model_label=req.model_label or None,
        )

        # 3. Build orchestrator with per-request override
        orchestrator = get_orchestrator(llm, communication_method=req.communication_method or None)

        # 4. Run — pass supplier_code and supplier_batch_id for DB writes
        result = orchestrator.run(
            csv_path,
            req.supplier_id,
            req.country,
            supplier_code=req.supplier_code,
            supplier_batch_id=req.supplier_batch_id,
        )

        ai_exec = result.get("ai_execution", {})
        _jobs[job_id].status = "COMPLETED"
        _jobs[job_id].result = result
        _jobs[job_id].total_tokens_in = ai_exec.get("total_tokens_in")
        _jobs[job_id].total_tokens_out = ai_exec.get("total_tokens_out")
        _jobs[job_id].estimated_cost_usd = ai_exec.get("estimated_cost_usd")
        _jobs[job_id].duration_ms = int((time.time() - t_start) * 1000)

    except Exception as e:
        _jobs[job_id].status = "FAILED"
        _jobs[job_id].error = str(e)
        _jobs[job_id].duration_ms = int((time.time() - t_start) * 1000)
    finally:
        if csv_path and os.path.exists(csv_path):
            try:
                os.unlink(csv_path)
            except Exception:
                pass


@router.post("/ingest", response_model=IngestJobStatus, status_code=202, tags=["ingest"])
def start_ingest(req: IngestRequest, background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())
    job = IngestJobStatus(job_id=job_id, status="PENDING")
    _jobs[job_id] = job
    background_tasks.add_task(_run_ingest, job_id, req)
    return job


@router.get("/ingest/status/{job_id}", response_model=IngestJobStatus, tags=["ingest"])
def get_ingest_status(job_id: str):
    job = _jobs.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail=f"Job '{job_id}' not found")
    return job
