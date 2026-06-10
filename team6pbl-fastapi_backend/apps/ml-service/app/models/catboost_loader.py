import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.core.config import settings

logger = logging.getLogger(__name__)


@dataclass
class CatBoostBundle:
    model: Any | None
    model_path: str
    package_available: bool
    artifact_loaded: bool
    feature_names: list[str]


FEATURE_NAMES = [
    "area_sqm",
    "rooms",
    "year_built",
    "property_age",
    "city_length",
    "country_code",
    "image_count",
]


def load_catboost_model() -> CatBoostBundle:
    model_path = settings.catboost_model_path
    try:
        from catboost import CatBoostRegressor
    except Exception:
        logger.exception("CatBoost import failed; raw-data model path disabled")
        return CatBoostBundle(
            model=None,
            model_path=model_path,
            package_available=False,
            artifact_loaded=False,
            feature_names=FEATURE_NAMES,
        )

    path = Path(model_path)
    if not path.exists():
        logger.info("CatBoost artifact %s not found; using deterministic raw-data scaffold", model_path)
        return CatBoostBundle(
            model=None,
            model_path=model_path,
            package_available=True,
            artifact_loaded=False,
            feature_names=FEATURE_NAMES,
        )

    model = CatBoostRegressor()
    model.load_model(str(path))
    logger.info("Loaded CatBoost valuation model from %s", model_path)
    return CatBoostBundle(
        model=model,
        model_path=model_path,
        package_available=True,
        artifact_loaded=True,
        feature_names=FEATURE_NAMES,
    )
