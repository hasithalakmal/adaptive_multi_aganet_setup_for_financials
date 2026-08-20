from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import uvicorn

from config import settings
from routers import health, suppliers, batches, upload, outputs

app = FastAPI(
    title="File Manager API",
    description="Bronze Zone — file ingestion, conversion, and storage service",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api/v1")
app.include_router(suppliers.router, prefix="/api/v1")
app.include_router(batches.router, prefix="/api/v1")
app.include_router(upload.router, prefix="/api/v1")
app.include_router(outputs.router, prefix="/api/v1")


@app.on_event("startup")
def startup_event():
    for sub in ["inputs", "outputs"]:
        Path(settings.FILE_STORE_PATH, sub).mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=settings.PORT, reload=True)
