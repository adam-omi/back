import os

from fastapi.testclient import TestClient

os.environ["LOAD_MODELS_ON_STARTUP"] = "false"

from app.main import app


def test_health_reports_clip_and_catboost_status() -> None:
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "UP"
    assert "clip_loaded" in payload
    assert "catboost_available" in payload
    assert "catboost_artifact_loaded" in payload


def test_prediction_uses_raw_data_and_image_inputs() -> None:
    request = {
        "address": "10 Market Street",
        "city": "Warsaw",
        "country": "PL",
        "area_sqm": 70,
        "rooms": 3,
        "year_built": 2015,
        "image_urls": [],
    }

    with TestClient(app) as client:
        response = client.post("/api/v1/predict", json=request)

    assert response.status_code == 200
    payload = response.json()
    assert float(payload["estimated_value"]) > 0
    assert payload["currency"] == "EUR"
    assert payload["model_version"] == "scaffold-catboost-clip-v0.2"
    assert any("CatBoost raw-data path" in item for item in payload["explanation"])


def test_clip_form_is_available() -> None:
    with TestClient(app) as client:
        response = client.get("/api/v1/clip/form")

    assert response.status_code == 200
    assert 'enctype="multipart/form-data"' in response.text


def test_clip_describe_returns_clear_status_when_model_is_not_loaded() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/clip/describe",
            files={"file": ("room.jpg", b"not-an-image", "image/jpeg")},
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["clip_loaded"] is False
    assert payload["description"] == "CLIP model is not loaded."


def test_mock_real_estate_form_is_available() -> None:
    with TestClient(app) as client:
        response = client.get("/api/v1/mock/real-estate/form")

    assert response.status_code == 200
    assert 'enctype="multipart/form-data"' in response.text
    assert 'name="title"' in response.text


def test_mock_real_estate_message_is_published(monkeypatch) -> None:
    from app.routes import mock_real_estate

    published_payloads = []

    def fake_publish_json(payload):
        published_payloads.append(payload)
        return "real-estate.new"

    def fake_save_listing(listing_id, payload):
        return f"real-estate:{listing_id}"

    def fake_save_listing_json(listing_id, payload):
        return f"real-estate/{listing_id}/listing.json"

    monkeypatch.setattr(mock_real_estate.rabbitmq_publisher, "publish_json", fake_publish_json)
    monkeypatch.setattr(mock_real_estate.redis_store, "save_listing", fake_save_listing)
    monkeypatch.setattr(mock_real_estate.minio_store, "save_listing_json", fake_save_listing_json)

    request = {
        "title": "Sunny apartment near metro",
        "address": "10 Market Street",
        "city": "Warsaw",
        "country": "PL",
        "area_sqm": 70,
        "rooms": 3,
        "year_built": 2015,
        "image_urls": [],
    }

    with TestClient(app) as client:
        response = client.post("/api/v1/mock/real-estate/messages", json=request)

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "queued"
    assert payload["queue"] == "real-estate.new"
    assert payload["redis_key"].startswith("real-estate:")
    assert payload["minio_listing_object"].endswith("/listing.json")
    assert published_payloads[0]["event_type"] == "real_estate.created"
    assert published_payloads[0]["source"] == "fastapi-mock-frontend"
    assert published_payloads[0]["locations"]["redis_key"] == payload["redis_key"]
    assert published_payloads[0]["locations"]["minio_listing_object"] == payload["minio_listing_object"]


def test_predict_next_queued_listing_consumes_and_saves_prediction(monkeypatch) -> None:
    from app.routes import predictions

    delivery = {"delivery_tag": 1}
    event = {
        "id": "event-1",
        "listing_id": "listing-1",
        "locations": {"redis_key": "real-estate:listing-1"},
    }
    listing = {
        "id": "listing-1",
        "data": {
            "address": "10 Market Street",
            "city": "Warsaw",
            "country": "PL",
            "area_sqm": 70,
            "rooms": 3,
            "year_built": 2015,
            "image_urls": [],
        },
    }
    acked = []
    saved_predictions = []

    monkeypatch.setattr(
        predictions.rabbitmq_consumer,
        "get_next_json",
        lambda: (event, delivery),
    )
    monkeypatch.setattr(predictions.rabbitmq_consumer, "ack", lambda item: acked.append(item))
    monkeypatch.setattr(predictions.redis_store, "get_json", lambda key: listing)

    def fake_save_prediction(listing_id, payload):
        saved_predictions.append(payload)
        return f"real-estate:{listing_id}:prediction"

    monkeypatch.setattr(predictions.redis_store, "save_prediction", fake_save_prediction)

    with TestClient(app) as client:
        response = client.post("/api/v1/predict/queue/next")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "processed"
    assert payload["listing_id"] == "listing-1"
    assert payload["prediction_key"] == "real-estate:listing-1:prediction"
    assert acked == [delivery]
    assert saved_predictions[0]["source_event_id"] == "event-1"
