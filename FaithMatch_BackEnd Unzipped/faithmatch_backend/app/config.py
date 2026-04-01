from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "FaithMatch Metrics API"
    environment: str = "development"
    database_url: str = "sqlite:///./faithmatch.db"
    admin_api_key: str = "change-this-admin-key"
    public_metrics_cache_seconds: int = 300

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
