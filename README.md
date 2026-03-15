# polymarketbot

A bot for interacting with the [Polymarket](https://polymarket.com) prediction market platform.

## Quick Start

```bash
# Install dependencies (requires Python 3.12+)
uv sync

# Run the bot
uv run polymarketbot --help
uv run polymarketbot list -n 5
uv run polymarketbot ping
```

## Development

```bash
# Install with dev dependencies
uv sync

# Run linter
uv run ruff check src/ tests/

# Format code
uv run ruff format src/ tests/

# Run tests
uv run pytest
```

## Project Structure

```
src/polymarketbot/
├── __init__.py    # Package metadata
├── __main__.py    # python -m entrypoint
├── bot.py         # Core bot logic
├── cli.py         # CLI interface
├── client.py      # Polymarket API client
└── models.py      # Pydantic data models
tests/
├── test_bot.py
├── test_cli.py
└── test_models.py
```
