"""HTTP client for the Polymarket API."""

from __future__ import annotations

import json

import httpx

from polymarketbot.models import Market, MarketList

DEFAULT_BASE_URL = "https://gamma-api.polymarket.com"


class PolymarketClient:
    """Client for interacting with the Polymarket API."""

    def __init__(self, base_url: str = DEFAULT_BASE_URL, timeout: float = 30.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._http: httpx.AsyncClient | None = None

    async def _get_http(self) -> httpx.AsyncClient:
        if self._http is None or self._http.is_closed:
            self._http = httpx.AsyncClient(base_url=self.base_url, timeout=self.timeout)
        return self._http

    async def close(self) -> None:
        if self._http is not None and not self._http.is_closed:
            await self._http.aclose()

    async def get_markets(self, limit: int = 10, active: bool = True) -> MarketList:
        """Fetch markets from Polymarket."""
        http = await self._get_http()
        params: dict[str, str | int] = {"limit": limit}
        if active:
            params["active"] = "true"

        resp = await http.get("/markets", params=params)
        resp.raise_for_status()
        data = resp.json()

        markets = []
        for item in data if isinstance(data, list) else data.get("data", []):
            raw_outcomes = item.get("outcomes", [])
            if isinstance(raw_outcomes, str):
                raw_outcomes = json.loads(raw_outcomes)
            markets.append(
                Market(
                    id=str(item.get("id", "")),
                    question=item.get("question", "Unknown"),
                    description=item.get("description", ""),
                    outcomes=raw_outcomes,
                    active=item.get("active", True),
                )
            )

        return MarketList(markets=markets)

    async def get_market(self, market_id: str) -> Market | None:
        """Fetch a single market by ID."""
        http = await self._get_http()
        resp = await http.get(f"/markets/{market_id}")
        if resp.status_code == 404:
            return None
        resp.raise_for_status()
        item = resp.json()
        raw_outcomes = item.get("outcomes", [])
        if isinstance(raw_outcomes, str):
            raw_outcomes = json.loads(raw_outcomes)
        return Market(
            id=str(item.get("id", "")),
            question=item.get("question", "Unknown"),
            description=item.get("description", ""),
            outcomes=raw_outcomes,
            active=item.get("active", True),
        )
