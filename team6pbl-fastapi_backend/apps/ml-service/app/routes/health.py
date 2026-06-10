from datetime import datetime, timezone

from fastapi import APIRouter

from app.services.model_registry import model_registry

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, object]:
    return {
        "status": "UP",
        "service": "estate-ai-ml-service",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device": model_registry.device,
        "clip_loaded": model_registry.clip_loaded,
        "catboost_available": model_registry.catboost_available,
        "catboost_artifact_loaded": model_registry.catboost_artifact_loaded,
        "catboost_model_path": model_registry.catboost_model_path,
    }
