from decimal import Decimal

import pandas as pd

from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.services.model_registry import model_registry


class ValuationService:
    def predict(self, request: PredictionRequest) -> PredictionResponse:
        raw_estimate = self._predict_from_raw_data(request)
        image_factor = 1 + min(len(request.image_urls), 5) * 0.015
        estimated_value = raw_estimate * Decimal(str(image_factor))

        confidence = 0.72
        if model_registry.catboost_available:
            confidence += 0.04
        if model_registry.catboost_artifact_loaded:
            confidence += 0.10
        if request.year_built:
            confidence += 0.04
        if request.image_urls:
            confidence += 0.06
        if model_registry.clip_loaded:
            confidence += 0.08

        return PredictionResponse(
            estimated_value=estimated_value.quantize(Decimal("1")),
            currency="EUR",
            confidence=min(confidence, 0.92),
            model_version="scaffold-catboost-clip-v0.2",
            explanation=[
                f"CatBoost raw-data path used: {model_registry.catboost_available}; artifact loaded: {model_registry.catboost_artifact_loaded}.",
                f"{request.area_sqm:.0f} sqm, {request.rooms} rooms, location, age, and image count drive structured features.",
                f"CLIP device: {model_registry.device}; model loaded: {model_registry.clip_loaded}.",
            ],
        )

    def _predict_from_raw_data(self, request: PredictionRequest) -> Decimal:
        features = self._raw_features(request)
        catboost = model_registry.catboost
        if catboost and catboost.artifact_loaded and catboost.model:
            frame = pd.DataFrame([features], columns=catboost.feature_names)
            return Decimal(str(float(catboost.model.predict(frame)[0])))

        city_factor = 1 + (len(request.city.strip()) % 7) / 20
        age_factor = 1.0
        if request.year_built:
            age_factor = max(0.72, min(1.18, 1 - features["property_age"] * 0.004))

        base_price_per_sqm = Decimal("4800")
        estimate = Decimal(str(request.area_sqm)) * base_price_per_sqm
        return estimate * Decimal(str(city_factor * age_factor))

    def _raw_features(self, request: PredictionRequest) -> dict[str, float | int]:
        current_year = 2026
        year_built = request.year_built or current_year - 25
        return {
            "area_sqm": float(request.area_sqm),
            "rooms": int(request.rooms),
            "year_built": int(year_built),
            "property_age": max(0, current_year - int(year_built)),
            "city_length": len(request.city.strip()),
            "country_code": sum(ord(char) for char in request.country.upper()[:2]),
            "image_count": len(request.image_urls),
        }


valuation_service = ValuationService()
