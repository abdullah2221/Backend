from __future__ import annotations

import json
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    app_name: str = "FastAPI Backend"
    app_env: str = "development"
    debug: bool = True
    host: str = "0.0.0.0"
    port: int = 8000
    secret_key: str = "dev-secret-key"
    allowed_origins: List[str] = ["http://localhost:3000", "http://localhost:8080"]

    @classmethod
    def parse_allowed_origins(cls, v: str) -> List[str]:
        try:
            return json.loads(v)
        except Exception:
            return [o.strip() for o in v.split(",")]


settings = Settings()
