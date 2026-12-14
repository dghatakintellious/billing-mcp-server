"""Tools that read the billing database."""

from __future__ import annotations

from typing import Any

from mcp.server.mcpserver import MCPServer

from billing_mcp_server.clients.db import QUERIES, BillingDatabase


def register(server: MCPServer, db: BillingDatabase) -> None:
    @server.tool()
    async def get_account_summary(account_no: str) -> list[dict[str, Any]]:
        """Look up a billing account's name, status and currency by account number."""
        return await db.run_named_query("account_summary", {"account_no": account_no})

    @server.tool()
    async def get_recent_bills(account_no: str, limit: int = 5) -> list[dict[str, Any]]:
        """List an account's most recent bills (newest first), with amounts and due dates."""
        limit = max(1, min(limit, 50))
        return await db.run_named_query("recent_bills", {"account_no": account_no, "limit": limit})

    @server.tool()
    def list_billing_queries() -> list[str]:
        """List the names of the read-only billing database queries this server can run."""
        return sorted(QUERIES)
