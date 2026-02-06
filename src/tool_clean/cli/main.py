# src/cli/main.py
# Scopo: entrypoint principale CLI di tool-clean
# Purpose: main CLI entrypoint for tool-clean

import argparse
import sys

from tool_clean.cli.monitor import build_monitor_parser
from tool_clean.cli.profile import build_profile_parser



def main() -> None:
    """
    Punto di ingresso principale della CLI.
    Main entrypoint for the CLI.
    """
    parser = argparse.ArgumentParser(
        prog="tool-clean",
        description="tool-clean — declarative and observable monitor tooling"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Namespace: monitor
    build_monitor_parser(subparsers)

    # Namespace: profile
    build_profile_parser(subparsers)


    args = parser.parse_args()

    # Dispatch al comando selezionato
    # Dispatch to selected command
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
