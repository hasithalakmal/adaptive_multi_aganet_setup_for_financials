from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from config import settings
from routers import health, suppliers, batches, rules, process, results, publish, audit

app = FastAPI(
    title="Data Processor API",
    description="Silver Zone — orchestration service for data processing pipeline",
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
app.include_router(rules.router, prefix="/api/v1")
app.include_router(process.router, prefix="/api/v1")
app.include_router(results.router, prefix="/api/v1")
app.include_router(publish.router, prefix="/api/v1")
app.include_router(audit.router, prefix="/api/v1")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=settings.PORT, reload=True)
