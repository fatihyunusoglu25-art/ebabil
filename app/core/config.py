from functools import lru_cache
from pydantic import BaseSettings, AnyUrl


class Settings(BaseSettings):
    app_name: str = "Ebabil API"
    debug: bool = False
    database_url: AnyUrl
    allowed_origins: list[str] = ["*"]
    iyzico_api_key: str = "changeme"
    iyzico_api_secret: str = "changeme"
    jwt_secret: str = "changeme"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24
    admin_seed_email: str | None = None
    admin_seed_password: str | None = None
    log_level: str = "INFO"
    redis_url: str | None = None
    csrf_secret: str = "changeme"
    webhook_allowed_ips: list[str] = []

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache
def get_settings() -> Settings:
    return Settings()
