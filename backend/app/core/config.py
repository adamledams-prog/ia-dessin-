from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    APP_NAME: str = "DrawGuess AI"
    APP_ENV: str = "development"
    DEBUG: bool = True

    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000
    API_V1_PREFIX: str = "/api/v1"
    SECRET_KEY: str = "change-me"

    DATABASE_URL: str = "postgresql+asyncpg://drawguess:drawguess@localhost:5432/drawguess"

    REDIS_URL: str = "redis://localhost:6379/0"
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"

    ML_MODEL_PATH: str = "ml/checkpoints/latest.pt"
    ML_CONFIDENCE_THRESHOLD: float = 0.6
    ML_RETRAIN_MIN_SAMPLES: int = 50
    ML_CANVAS_SIZE: int = 256

    CORS_ORIGINS: list[str] = ["http://localhost:3000"]


settings = Settings()
