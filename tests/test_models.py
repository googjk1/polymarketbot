"""Tests for polymarketbot.models."""

from polymarketbot.models import Market, MarketList


class TestMarket:
    def test_create_market(self) -> None:
        m = Market(id="1", question="Will it rain?", outcomes=["Yes", "No"])
        assert m.id == "1"
        assert m.question == "Will it rain?"
        assert m.active is True

    def test_summary_active(self) -> None:
        m = Market(id="1", question="Will it rain?", outcomes=["Yes", "No"], active=True)
        assert "[Active]" in m.summary
        assert "Will it rain?" in m.summary
        assert "Yes, No" in m.summary

    def test_summary_closed(self) -> None:
        m = Market(id="1", question="Done?", outcomes=["Yes", "No"], active=False)
        assert "[Closed]" in m.summary

    def test_summary_no_outcomes(self) -> None:
        m = Market(id="1", question="Test?")
        assert "N/A" in m.summary


class TestMarketList:
    def test_empty(self) -> None:
        ml = MarketList()
        assert ml.count == 0
        assert ml.active_markets == []

    def test_active_filter(self) -> None:
        m1 = Market(id="1", question="A?", active=True)
        m2 = Market(id="2", question="B?", active=False)
        m3 = Market(id="3", question="C?", active=True)
        ml = MarketList(markets=[m1, m2, m3])
        assert ml.count == 3
        assert len(ml.active_markets) == 2
        assert all(m.active for m in ml.active_markets)
