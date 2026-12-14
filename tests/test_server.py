import json

import httpx
import pytest
from mcp.client import Client
from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool

from billing_mcp_server.clients.brm_rest import BrmRestClient
from billing_mcp_server.clients.db import BillingDatabase
from billing_mcp_server.config import Settings
from billing_mcp_server.server import create_server

pytestmark = pytest.mark.anyio


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
def server():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    with engine.begin() as conn:
        conn.execute(text("CREATE TABLE accounts (account_no TEXT, name TEXT, status TEXT, currency TEXT)"))
        conn.execute(text("INSERT INTO accounts VALUES ('0.0.0.1-100', 'Acme Ltd', 'ACTIVE', 'USD')"))
        conn.execute(text(
            "CREATE TABLE bills (bill_no TEXT, account_no TEXT, bill_date TEXT, "
            "due_date TEXT, total_due REAL, status TEXT)"
        ))
        conn.execute(text(
            "INSERT INTO bills VALUES ('B1', '0.0.0.1-100', '2026-11-01', '2026-11-30', 42.5, 'OPEN')"
        ))

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/accounts/123/balances"):
            return httpx.Response(200, json={"accountId": "123", "balance": 99.0})
        return httpx.Response(404, json={"error": "not found"})

    brm = BrmRestClient("https://brm.test/v1", transport=httpx.MockTransport(handler))
    return create_server(Settings(), db=BillingDatabase(engine=engine), brm=brm)


def _payload(result):
    return json.loads(result.content[0].text)


async def test_lists_tools(server):
    async with Client(server) as client:
        names = {tool.name for tool in (await client.list_tools()).tools}
    assert {"get_account_summary", "get_recent_bills", "get_account_balance",
            "get_bill_details", "list_billing_queries"} <= names


async def test_db_tool(server):
    async with Client(server) as client:
        result = await client.call_tool("get_account_summary", {"account_no": "0.0.0.1-100"})
    assert not result.is_error
    assert "Acme Ltd" in result.content[0].text


async def test_rest_tool(server):
    async with Client(server) as client:
        result = await client.call_tool("get_account_balance", {"account_id": "123"})
    assert not result.is_error
    assert _payload(result)["balance"] == 99.0
