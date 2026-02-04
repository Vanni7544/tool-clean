# src/observed/monitor_normalizer.py
# Scopo: normalizzare i dati osservati dei monitor
# Purpose: normalize observed monitor data

from typing import Dict


def build_system_identifier(monitor: Dict) -> str:
    """
    Costruisce un identificatore di sistema best-effort per un monitor.
    Builds a best-effort system identifier for a monitor.

    L'identificatore NON è una verità hardware.
    The identifier is NOT a hardware truth.

    È solo una rappresentazione stabile dello stato osservato.
    It is only a stable representation of observed state.
    """
    name = monitor.get("name") or "unknown"
    resolution = monitor.get("resolution") or "unknown"
    is_builtin = monitor.get("is_builtin")

    monitor_type = "builtin" if is_builtin else "external"

    identifier = f"mac:{monitor_type}:{name}:{resolution}"

    return identifier
