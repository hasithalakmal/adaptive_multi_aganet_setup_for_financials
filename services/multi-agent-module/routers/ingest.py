"""
AI ingestion router.
POST /ingest  — triggers the multi-agent pipeline asynchronously, returns a job_id.
GET  /ingest/status/{job_id} — polls job status.

Jobs are stored in-memory (POC). In production, use Redis or a task queue.
"""
import uuid
import asyncio
from fastapi import APIRouter, HTTPException, BackgroundTasks
import httpx

from config import settings
from schemas import IngestRequest, IngestJobStatus
from llm_clients.factory import get_llm_client
from orchestrators.factory import get_orchestrator

router = APIRouter()

# In-memory job store
_jobs: dict[str, IngestJobStatus] = {}


def _run_ingest(job_id: str, req: IngestRequest):
    _jobs[job_id].status = "RUNNING"
    try:
        # 1. Get CSV path from File Manager
        with httpx.Client(timeout=30) as client:
            resp = client.get(
                f"{settings.FILE_MANAGER_URL}/api/v1/supplier-batch-inputs/{req.supplier_batch_id}/{req.version_id}"
            )
            resp.raise_for_status()
            input_record = resp.json()

        csv_path = input_record["output_file_path"]

        # 2. Run orchestrator
        llm = get_llm_client()
        orchestrator = get_orchestrator(llm)
        result = orchestrator.run(csv_path, req.supplier_id, req.country)

        _jobs[job_id].status = "COMPLETED"
        _jobs[job_id].result = result

    except Exception as e:
        _jobs[job_id].status = "FAILED"
        _jobs[job_id].error = str(e)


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
