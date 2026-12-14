"""Settings read from environment variables (see .env.example)."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    host: str = "0.0.0.0"
    port: int = 8000
    path: str = "/bcws/webresources/v1.0/mcp"
    transport: str = "streamable-http"
    db_url: str = "sqlite:///./billing.db"
    brm_api_base_url: str = "https://brm.example.com/bcws/webresources/v1.0"
    brm_api_token: str | None = None
    brm_api_timeout_seconds: float = 30.0

    @classmethod
    def from_env(cls) -> Settings:
        env = os.environ.get
        return cls(
            host=env("MCP_HOST", cls.host),
            port=int(env("MCP_PORT", cls.port)),
            path=env("MCP_PATH", cls.path),
            transport=env("MCP_TRANSPORT", cls.transport),
            db_url=env("BILLING_DB_URL", cls.db_url),
            brm_api_base_url=env("BRM_API_BASE_URL", cls.brm_api_base_url),
            brm_api_token=env("BRM_API_TOKEN") or None,
            brm_api_timeout_seconds=float(
                env("BRM_API_TIMEOUT_SECONDS", cls.brm_api_timeout_seconds)
            ),
        )
