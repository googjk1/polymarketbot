"""Command-line interface for PolymarketBot."""

from __future__ import annotations

import argparse
import asyncio
import logging
import sys

from polymarketbot import __version__
from polymarketbot.bot import PolymarketBot
from polymarketbot.client import PolymarketClient


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="polymarketbot",
        description="Polymarket prediction market bot",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Set logging level",
    )

    sub = parser.add_subparsers(dest="command")

    list_cmd = sub.add_parser("list", help="List active markets")
    list_cmd.add_argument("-n", "--limit", type=int, default=5, help="Number of markets to fetch")

    sub.add_parser("ping", help="Check connectivity to Polymarket API")

    return parser


async def _run_list(limit: int) -> int:
    client = PolymarketClient()
    bot = PolymarketBot(client=client)
    try:
        market_list = await bot.fetch_markets(limit=limit)
        if market_list.count == 0:
            print("No active markets found.")
        else:
            print(f"Found {market_list.count} active market(s):\n")
            for m in market_list.markets:
                print(f"  • {m.summary}")
    finally:
        await bot.close()
    return 0


async def _run_ping() -> int:
    import httpx

    try:
        async with httpx.AsyncClient(timeout=10.0) as http:
            resp = await http.get("https://gamma-api.polymarket.com/markets?limit=1")
            resp.raise_for_status()
            print(f"Polymarket API is reachable (status {resp.status_code})")
            return 0
    except httpx.HTTPError as exc:
        print(f"Could not reach Polymarket API: {exc}", file=sys.stderr)
        return 1


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=getattr(logging, args.log_level),
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    if args.command == "list":
        return asyncio.run(_run_list(limit=args.limit))
    elif args.command == "ping":
        return asyncio.run(_run_ping())
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
