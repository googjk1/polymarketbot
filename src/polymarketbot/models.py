"""Data models for Polymarket entities."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Market(BaseModel):
    """Represents a Polymarket prediction market."""

    id: str
    question: str
    description: str = ""
    outcomes: list[str] = Field(default_factory=list)
    active: bool = True

    @property
    def summary(self) -> str:
        outcomes_str = ", ".join(self.outcomes) if self.outcomes else "N/A"
        status = "Active" if self.active else "Closed"
        return f"[{status}] {self.question} (Outcomes: {outcomes_str})"


class MarketList(BaseModel):
    """A collection of markets."""

    markets: list[Market] = Field(default_factory=list)

    @property
    def active_markets(self) -> list[Market]:
        return [m for m in self.markets if m.active]

    @property
    def count(self) -> int:
        return len(self.markets)
