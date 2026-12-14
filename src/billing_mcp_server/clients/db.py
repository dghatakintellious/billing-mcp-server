"""Read-only access to the billing database.

Tools never send free-form SQL: they run one of the named, parameterised
queries in ``QUERIES``. Add a query here to expose it to agents.
"""

from __future__ import annotations

from typing import Any

import anyio
from sqlalchemy import Engine, create_engine, text

# Named queries the agents may run. Adjust table/column names to your BRM schema.
QUERIES: dict[str, str] = {
    "account_summary": (
        "SELECT account_no, name, status, currency "
        "FROM accounts WHERE account_no = :account_no"
    ),
    "recent_bills": (
        "SELECT bill_no, account_no, bill_date, due_date, total_due, status "
        "FROM bills WHERE account_no = :account_no "
        "ORDER BY bill_date DESC LIMIT :limit"
    ),
}


class BillingDatabase:
    def __init__(self, url: str | None = None, engine: Engine | None = None) -> None:
        if engine is None and url is None:
            raise ValueError("Give a database URL or an engine")
        self.engine = engine or create_engine(url, pool_pre_ping=True)

    def _run(self, sql: str, params: dict[str, Any]) -> list[dict[str, Any]]:
        with self.engine.connect() as conn:
            result = conn.execute(text(sql), params)
            return [dict(row._mapping) for row in result]

    async def run_named_query(self, name: str, params: dict[str, Any]) -> list[dict[str, Any]]:
        if name not in QUERIES:
            raise ValueError(f"Unknown query {name!r}. Available: {sorted(QUERIES)}")
        # SQLAlchemy is synchronous here; keep the event loop free.
        return await anyio.to_thread.run_sync(self._run, QUERIES[name], params)
