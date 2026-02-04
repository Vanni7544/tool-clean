# src/cli/monitor.py
# Scopo: definizione dei comandi CLI relativi ai monitor
# Purpose: define CLI commands related to monitors

import argparse

from tool_clean.commands.monitor_scan import scan_monitors
from tool_clean.commands.monitor_label import label_monitor
from tool_clean.commands.monitor_list import list_monitors



def build_monitor_parser(subparsers: argparse._SubParsersAction) -> None:
    """
    Costruisce il parser per il namespace 'monitor'.
    Builds the parser for the 'monitor' namespace.
    """
    monitor_parser = subparsers.add_parser(
        "monitor",
        help="Monitor related commands"
    )

    monitor_subparsers = monitor_parser.add_subparsers(
        dest="monitor_command",
        required=True
    )

    # monitor scan
    scan_parser = monitor_subparsers.add_parser(
        "scan",
        help="Scan and observe connected monitors"
    )
    scan_parser.set_defaults(func=lambda args: scan_monitors())

    # monitor list
    list_parser = monitor_subparsers.add_parser(
        "list",
        help="List observed monitors"
    )
    list_parser.set_defaults(func=lambda args: list_monitors())

    # monitor label
    label_parser = monitor_subparsers.add_parser(
        "label",
        help="Assign a human-readable label to a monitor"
    )
    label_parser.add_argument(
        "monitor_id",
        type=int,
        help="ID of the monitor"
    )
    label_parser.add_argument(
        "label",
        type=str,
        help="Human-readable label"
    )
    label_parser.set_defaults(
        func=lambda args: label_monitor(args.monitor_id, args.label)
    )
