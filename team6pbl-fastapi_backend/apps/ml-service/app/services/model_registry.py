from app.models.catboost_loader import CatBoostBundle, load_catboost_model
from app.models.clip_loader import ClipBundle, load_clip_model


class ModelRegistry:
    def __init__(self) -> None:
        self.clip: ClipBundle | None = None
        self.catboost: CatBoostBundle | None = None

    def load(self) -> None:
        self.clip = load_clip_model()
        self.catboost = load_catboost_model()

    @property
    def device(self) -> str:
        return self.clip.device if self.clip else "unknown"

    @property
    def clip_loaded(self) -> bool:
        return bool(self.clip and self.clip.loaded)

    @property
    def catboost_available(self) -> bool:
        return bool(self.catboost and self.catboost.package_available)

    @property
    def catboost_artifact_loaded(self) -> bool:
        return bool(self.catboost and self.catboost.artifact_loaded)

    @property
    def catboost_model_path(self) -> str:
        return self.catboost.model_path if self.catboost else "unknown"


model_registry = ModelRegistry()
