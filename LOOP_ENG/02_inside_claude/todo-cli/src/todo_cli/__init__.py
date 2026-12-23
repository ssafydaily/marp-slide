import sys


def main() -> None:
    from todo_cli.cli import main as cli_main

    sys.exit(cli_main())
