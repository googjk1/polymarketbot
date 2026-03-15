"""Tests for polymarketbot.bot."""

import pytest

from polymarketbot.bot import PolymarketBot
from polymarketbot.client import PolymarketClient
from polymarketbot.models import Market, MarketList


class FakeClient(PolymarketClient):
    """Fake client that returns canned data without network calls."""

    def __init__(self) -> None:
        super().__init__()
        self._markets = MarketList(
            markets=[
                Market(id="100", question="Will BTC hit 100k?", outcomes=["Yes", "No"]),
                Market(id="200", question="US election winner?", outcomes=["A", "B"], active=False),
            ]
        )

    async def get_markets(self, limit: int = 10, active: bool = True) -> MarketList:
        markets = self._markets.active_markets if active else self._markets.markets
        return MarketList(markets=markets[:limit])

    async def get_market(self, market_id: str) -> Market | None:
        for m in self._markets.markets:
            if m.id == market_id:
                return m
        return None

    async def close(self) -> None:
        pass


@pytest.fixture
def bot() -> PolymarketBot:
    return PolymarketBot(client=FakeClient())


class TestBot:
    def test_watch_unwatch(self, bot: PolymarketBot) -> None:
        bot.watch("100")
        assert "100" in bot.watched_ids

        bot.unwatch("100")
        assert "100" not in bot.watched_ids

    def test_watch_idempotent(self, bot: PolymarketBot) -> None:
        bot.watch("100")
        bot.watch("100")
        assert len(bot.watched_ids) == 1

    @pytest.mark.asyncio
    async def test_fetch_markets(self, bot: PolymarketBot) -> None:
        result = await bot.fetch_markets(limit=10)
        assert result.count == 1  # only active

    @pytest.mark.asyncio
    async def test_show_watched(self, bot: PolymarketBot) -> None:
        bot.watch("100")
        bot.watch("999")
        summaries = await bot.show_watched()
        assert len(summaries) == 2
        assert any("BTC" in s for s in summaries)
        assert any("Not Found" in s for s in summaries)
