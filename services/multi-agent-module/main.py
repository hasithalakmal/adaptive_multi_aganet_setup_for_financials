from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from config import settings
from routers import health, agent_config, ingest, recommend

app = FastAPI(
    title="Multi-Agent Module API",
    description="Silver Zone — AI-powered ingestion automation using configurable LLM agents",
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
app.include_router(agent_config.router, prefix="/api/v1")
app.include_router(ingest.router, prefix="/api/v1")
app.include_router(recommend.router, prefix="/api/v1")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=settings.PORT, reload=True)
