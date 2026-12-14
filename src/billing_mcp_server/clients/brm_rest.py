"""Async client for the BRM REST API.

The endpoint paths below are placeholders: replace them with the paths of
your BRM REST Services Manager deployment.
"""

from __future__ import annotations

from typing import Any

import httpx


class BrmRestClient:
    def __init__(
        self,
        base_url: str,
        token: str | None = None,
        timeout: float = 30.0,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        headers = {"Accept": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        self._client = httpx.AsyncClient(
            base_url=base_url, headers=headers, timeout=timeout, transport=transport
        )

    async def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        response = await self._client.get(path, params=params)
        response.raise_for_status()
        return response.json()

    async def get_account_balance(self, account_id: str) -> Any:
        return await self._get(f"/accounts/{account_id}/balances")

    async def get_bill(self, bill_id: str) -> Any:
        return await self._get(f"/bills/{bill_id}")

    async def aclose(self) -> None:
        await self._client.aclose()
