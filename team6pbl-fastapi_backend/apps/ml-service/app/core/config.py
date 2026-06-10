from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "local"
    log_level: str = "INFO"
    model_name: str = "ViT-B-32"
    pretrained_name: str = "laion2b_s34b_b79k"
    catboost_model_path: str = "app/artifacts/catboost_valuation.cbm"
    load_models_on_startup: bool = True
    redis_host: str = "localhost"
    redis_port: int = 6379
    rabbitmq_host: str = "localhost"
    rabbitmq_port: int = 5672
    rabbitmq_user: str = "estate_ai"
    rabbitmq_password: str = "estate_ai_password"
    rabbitmq_queue: str = "real-estate.new"
    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "estate_ai"
    minio_secret_key: str = "estate_ai_password"
    minio_bucket: str = "property-images"
    minio_secure: bool = False

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
