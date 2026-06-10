from decimal import Decimal

from pydantic import BaseModel, Field, HttpUrl


class PredictionRequest(BaseModel):
    address: str = Field(min_length=2)
    city: str = Field(min_length=2)
    country: str = Field(min_length=2)
    area_sqm: float = Field(gt=0)
    rooms: int = Field(ge=1)
    year_built: int | None = Field(default=None, ge=1800)
    image_urls: list[HttpUrl] = Field(default_factory=list)


class PredictionResponse(BaseModel):
    estimated_value: Decimal
    currency: str
    confidence: float = Field(ge=0, le=1)
    model_version: str
    explanation: list[str]
