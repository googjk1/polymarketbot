# AGENTS.md

## Cursor Cloud specific instructions

### Project overview

`polymarketbot` is a Python 3.12 CLI bot for the Polymarket prediction market API. It uses `httpx` for async HTTP, `pydantic` for data models, and exposes a CLI via `polymarketbot.cli:main`.

### Dependencies

Managed with [uv](https://docs.astral.sh/uv/). Run `python3 -m uv sync` to install all runtime and dev dependencies into `.venv/`.

### Common commands

| Task | Command |
|------|---------|
| Install deps | `python3 -m uv sync` |
| Lint | `.venv/bin/ruff check src/ tests/` |
| Format check | `.venv/bin/ruff format --check src/ tests/` |
| Tests | `.venv/bin/pytest -v` |
| Run CLI | `.venv/bin/polymarketbot --help` |
| Fetch markets | `.venv/bin/polymarketbot list -n 5` |
| Ping API | `.venv/bin/polymarketbot ping` |

### Gotchas

- The Polymarket API returns `outcomes` as a JSON-encoded string (e.g. `'["Yes", "No"]'`), not a native list. The client layer handles this with `json.loads`.
- `uv` is installed via pip (`pip install uv`) and must be invoked as `python3 -m uv` since the binary may not be on `$PATH` in all environments.
- The project uses a `src/` layout with `hatchling` as the build backend. `pythonpath = ["src"]` is set in `[tool.pytest.ini_options]` so pytest can discover the package.
