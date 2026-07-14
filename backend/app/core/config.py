# SHARED FILE — coordinate changes with all workstreams before modifying.
#
# Placeholder application settings. Values are sourced from environment
# variables only (see .env.example) — never hardcode secrets here.

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = "development"
    database_url: str = ""
    jwt_secret_key: str = ""
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    llm_provider: str = ""
    llm_api_key: str = ""

    class Config:
        env_file = ".env"


settings = Settings()
