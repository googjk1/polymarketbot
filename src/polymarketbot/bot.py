"""Core bot logic for monitoring and interacting with Polymarket."""

from __future__ import annotations

import logging

from polymarketbot.client import PolymarketClient
from polymarketbot.models import MarketList

logger = logging.getLogger(__name__)


class PolymarketBot:
    """Bot that monitors Polymarket prediction markets."""

    def __init__(self, client: PolymarketClient | None = None) -> None:
        self.client = client or PolymarketClient()
        self._watched_market_ids: set[str] = set()

    def watch(self, market_id: str) -> None:
        """Add a market to the watch list."""
        self._watched_market_ids.add(market_id)
        logger.info("Watching market %s", market_id)

    def unwatch(self, market_id: str) -> None:
        """Remove a market from the watch list."""
        self._watched_market_ids.discard(market_id)
        logger.info("Unwatched market %s", market_id)

    @property
    def watched_ids(self) -> frozenset[str]:
        return frozenset(self._watched_market_ids)

    async def fetch_markets(self, limit: int = 10) -> MarketList:
        """Fetch active markets from Polymarket."""
        logger.info("Fetching up to %d active markets", limit)
        market_list = await self.client.get_markets(limit=limit, active=True)
        logger.info("Retrieved %d markets", market_list.count)
        return market_list

    async def show_watched(self) -> list[str]:
        """Return summaries of all watched markets that can be fetched."""
        summaries: list[str] = []
        for mid in self._watched_market_ids:
            market = await self.client.get_market(mid)
            if market:
                summaries.append(market.summary)
            else:
                summaries.append(f"[Not Found] Market {mid}")
        return summaries

    async def close(self) -> None:
        await self.client.close()
