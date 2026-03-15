"""Tests for polymarketbot.cli."""

from polymarketbot.cli import _build_parser


class TestCLI:
    def test_parser_defaults(self) -> None:
        parser = _build_parser()
        args = parser.parse_args(["list"])
        assert args.command == "list"
        assert args.limit == 5

    def test_parser_limit(self) -> None:
        parser = _build_parser()
        args = parser.parse_args(["list", "-n", "20"])
        assert args.limit == 20

    def test_parser_ping(self) -> None:
        parser = _build_parser()
        args = parser.parse_args(["ping"])
        assert args.command == "ping"

    def test_parser_log_level(self) -> None:
        parser = _build_parser()
        args = parser.parse_args(["--log-level", "DEBUG", "list"])
        assert args.log_level == "DEBUG"
