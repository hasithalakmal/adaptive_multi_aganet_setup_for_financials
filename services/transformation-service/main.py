from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import uvicorn

from config import settings
from routers import health, transformations

app = FastAPI(
    title="Transformation Service API",
    description="Silver Zone — generic transformation rule management and execution",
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
app.include_router(transformations.router, prefix="/api/v1")


@app.on_event("startup")
def startup_event():
    Path(settings.TRANSFORM_SCRIPTS_PATH).mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=settings.PORT, reload=True)
