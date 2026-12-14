"""Tools that call the BRM REST API."""

from __future__ import annotations

from typing import Any

from mcp.server.mcpserver import MCPServer

from billing_mcp_server.clients.brm_rest import BrmRestClient


def register(server: MCPServer, brm: BrmRestClient) -> None:
    @server.tool()
    async def get_account_balance(account_id: str) -> Any:
        """Get the current balances of a billing account from BRM."""
        return await brm.get_account_balance(account_id)

    @server.tool()
    async def get_bill_details(bill_id: str) -> Any:
        """Get a bill's details (items, amounts, status) from BRM."""
        return await brm.get_bill(bill_id)
