from fastapi import APIRouter

from app.core.config import settings
from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.services.rabbitmq_consumer import rabbitmq_consumer
from app.services.redis_store import redis_store
from app.services.valuation_service import valuation_service

router = APIRouter(prefix="/predict", tags=["predictions"])


@router.post("", response_model=PredictionResponse)
def predict(request: PredictionRequest) -> PredictionResponse:
    return valuation_service.predict(request)


@router.post("/queue/next")
def predict_next_queued_listing() -> dict[str, object]:
    event, delivery = rabbitmq_consumer.get_next_json()
    if event is None:
        return {"status": "empty", "queue": settings.rabbitmq_queue}

    try:
        listing_id = str(event["listing_id"])
        redis_key = str(event["locations"]["redis_key"])
        listing = redis_store.get_json(redis_key)
        if listing is None:
            raise ValueError(f"Listing was not found in Redis at {redis_key}.")

        listing_data = listing["data"]
        request = PredictionRequest(
            address=listing_data["address"],
            city=listing_data["city"],
            country=listing_data["country"],
            area_sqm=listing_data["area_sqm"],
            rooms=listing_data["rooms"],
            year_built=listing_data.get("year_built"),
            image_urls=listing_data.get("image_urls", []),
        )
        prediction = valuation_service.predict(request)
        prediction_payload = {
            "listing_id": listing_id,
            "source_event_id": event["id"],
            "prediction": prediction.model_dump(mode="json"),
        }
        prediction_key = redis_store.save_prediction(listing_id, prediction_payload)
        rabbitmq_consumer.ack(delivery)

        return {
            "status": "processed",
            "queue": settings.rabbitmq_queue,
            "listing_id": listing_id,
            "redis_key": redis_key,
            "prediction_key": prediction_key,
            "prediction": prediction,
        }
    except Exception:
        rabbitmq_consumer.reject_requeue(delivery)
        raise
