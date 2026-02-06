# src/tool_clean/cli/profile.py
# Scopo: definizione dei comandi CLI relativi ai profili
# Purpose: define CLI commands related to profiles

import argparse

from tool_clean.commands.profile_list import list_profiles
from tool_clean.commands.profile_create import create_profile
from tool_clean.commands.profile_assign import assign_profile_to_monitor



def build_profile_parser(subparsers: argparse._SubParsersAction) -> None:
    """
    Costruisce il parser per il namespace 'profile'.
    Builds the parser for the 'profile' namespace.
    """
    profile_parser = subparsers.add_parser(
        "profile",
        help="Profile related commands"
    )

    profile_subparsers = profile_parser.add_subparsers(
        dest="profile_command",
        required=True
    )

    # profile list
    list_parser = profile_subparsers.add_parser(
        "list",
        help="List declarative profiles"
    )
    list_parser.set_defaults(func=lambda args: list_profiles())

    # profile create
    create_parser = profile_subparsers.add_parser(
        "create",
        help="Create a declarative profile"
    )
    create_parser.add_argument(
        "name",
        type=str,
        help="Profile name"
    )
    create_parser.add_argument(
        "--description",
        type=str,
        default=None,
        help="Optional profile description"
    )
    create_parser.add_argument(
        "--settings",
        type=str,
        required=True,
        help="Declarative settings as JSON string"
    )
    create_parser.set_defaults(
        func=lambda args: create_profile(
            name=args.name,
            description=args.description,
            settings_json=args.settings
        )
    )

    # profile assign
    assign_parser = profile_subparsers.add_parser(
        "assign",
        help="Assign a profile to a monitor"
    )
    assign_parser.add_argument(
        "profile_id",
        type=int,
        help="ID of the profile"
    )
    assign_parser.add_argument(
        "monitor_id",
        type=int,
        help="ID of the monitor"
    )
    assign_parser.set_defaults(
        func=lambda args: assign_profile_to_monitor(
            profile_id=args.profile_id,
            monitor_id=args.monitor_id
        )
    )


