"""Entry point: ``python -m billing_mcp_server`` or ``billing-mcp-server``."""

from __future__ import annotations

from billing_mcp_server.config import Settings
from billing_mcp_server.server import create_server


def main() -> None:
    settings = Settings.from_env()
    server = create_server(settings)
    if settings.transport == "stdio":
        server.run("stdio")
    else:
        server.run(
            "streamable-http",
            host=settings.host,
            port=settings.port,
            streamable_http_path=settings.path,
        )


if __name__ == "__main__":
    main()
