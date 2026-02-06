# src/tool_clean/cli/profile.py
# Scopo: definizione dei comandi CLI relativi ai profili
# Purpose: define CLI commands related to profiles

import argparse

from tool_clean.commands.profile_list import list_profiles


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
