import logging
from dataclasses import dataclass
from typing import Any

from app.core.config import settings

logger = logging.getLogger(__name__)


@dataclass
class ClipBundle:
    model: Any | None
    preprocess: Any | None
    tokenizer: Any | None
    device: str
    loaded: bool


def detect_device() -> str:
    try:
        import torch

        if torch.cuda.is_available():
            return "cuda"
        if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            return "mps"
        return "cpu"
    except Exception:
        logger.exception("Torch device detection failed")
        return "cpu"


def load_clip_model() -> ClipBundle:
    device = detect_device()
    try:
        import open_clip

        model, _, preprocess = open_clip.create_model_and_transforms(
            settings.model_name,
            pretrained=settings.pretrained_name,
            device=device,
        )
        tokenizer = open_clip.get_tokenizer(settings.model_name)
        model.eval()
        logger.info("Loaded OpenCLIP model %s on %s", settings.model_name, device)
        return ClipBundle(model=model, preprocess=preprocess, tokenizer=tokenizer, device=device, loaded=True)
    except Exception:
        # Local development should remain runnable even when model weights cannot be downloaded.
        logger.exception("OpenCLIP model loading failed; continuing with deterministic scaffold")
        return ClipBundle(model=None, preprocess=None, tokenizer=None, device=device, loaded=False)
