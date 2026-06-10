from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import configure_logging
from app.routes.clip import router as clip_router
from app.routes.health import router as health_router
from app.routes.mock_real_estate import router as mock_real_estate_router
from app.routes.predictions import router as predictions_router
from app.services.model_registry import model_registry


@asynccontextmanager
async def lifespan(_: FastAPI):
    configure_logging(settings.log_level)
    if settings.load_models_on_startup:
        model_registry.load()
    yield


app = FastAPI(
    title="Estate AI ML Service",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(clip_router, prefix="/api/v1")
app.include_router(mock_real_estate_router, prefix="/api/v1")
app.include_router(predictions_router, prefix="/api/v1")
