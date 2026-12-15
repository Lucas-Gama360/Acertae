
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Acertaê API"
    APP_VERSION: str = "0.1.0"
    APP_DESCRIPTION: str = "API para gerenciamento de viagens e acertos."
    ENVIRONMENT: str = "development"
    DATABASE_URL: str
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
