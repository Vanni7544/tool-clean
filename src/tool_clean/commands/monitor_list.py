# src/commands/monitor_list.py
# Scopo: elencare i monitor osservati
# Purpose: list observed monitors

from tool_clean.db import get_connection


def list_monitors() -> None:
    """
    Elenca tutti i monitor osservati.
    Lists all observed monitors.

    Read-only.
    Nessun audit.
    No audit.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        # language=SQLite
        """
        SELECT id, system_identifier, label
        FROM monitors
        ORDER BY id
        """
    )

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("Nessun monitor trovato / No monitors found")
        return

    for row in rows:
        label = row["label"] if row["label"] else "-"
        print(f"[{row['id']}] {row['system_identifier']} | label: {label}")
