"""Builds the MCP server and registers its tools."""

from __future__ import annotations

from mcp.server.mcpserver import MCPServer

from billing_mcp_server import __version__
from billing_mcp_server.clients.brm_rest import BrmRestClient
from billing_mcp_server.clients.db import BillingDatabase
from billing_mcp_server.config import Settings
from billing_mcp_server.tools import brm_tools, db_tools

INSTRUCTIONS = (
    "Billing tools backed by BRM. Use the database tools for account and bill "
    "history, and the BRM tools for live balances and bill details."
)


def create_server(
    settings: Settings,
    db: BillingDatabase | None = None,
    brm: BrmRestClient | None = None,
) -> MCPServer:
    db = db or BillingDatabase(settings.db_url)
    brm = brm or BrmRestClient(
        settings.brm_api_base_url,
        token=settings.brm_api_token,
        timeout=settings.brm_api_timeout_seconds,
    )
    server = MCPServer(
        name="billing-mcp-server",
        version=__version__,
        instructions=INSTRUCTIONS,
    )
    db_tools.register(server, db)
    brm_tools.register(server, brm)
    return server
