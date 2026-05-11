from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str

    SECRET_KEY: str

    ALGORITHM: str

    ACCESS_TOKEN_EXPIRE_MINUTES: int

    GEMINI_API_KEY: str

    REDIS_URL: str

    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=True
    )


settings = Settings()