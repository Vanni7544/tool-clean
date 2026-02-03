# src/commands/monitor_label.py
# Scopo: comando per assegnare una label umana a un monitor
# Purpose: command to assign a human-readable label to a monitor

from datetime import datetime

from src.db import get_connection
from src.audit import log_audit
from src.audit_context import build_context


def label_monitor(monitor_id: int, label: str) -> None:
    """
    Assegna una label descrittiva a un monitor esistente.
    Assigns a descriptive label to an existing monitor.

    Nessuna deduzione.
    No inference.

    Nessuna applicazione.
    No application.
    """
    if not label or not label.strip():
        raise ValueError("Label non valida / Invalid label")

    conn = get_connection()
    cursor = conn.cursor()

    # Recupero monitor
    # Fetch monitor
    cursor.execute(
        # language=SQLite
        """
        SELECT id, label, system_identifier
        FROM monitors
        WHERE id = ?
        """,
        (monitor_id,)
    )
    row = cursor.fetchone()

    if row is None:
        conn.close()
        raise ValueError(f"Monitor {monitor_id} non trovato / not found")

    current_label = row["label"]
    system_identifier = row["system_identifier"]

    # Nessuna modifica → nessun audit
    # No change → no audit
    if current_label == label:
        conn.close()
        return

    # Aggiornamento label
    # Update label
    cursor.execute(
        # language=SQLite
        """
        UPDATE monitors
        SET label = ?
        WHERE id = ?
        """,
        (label, monitor_id)
    )

    conn.commit()
    conn.close()

    # Audit INFO (dichiarativo)
    log_audit(
        level="INFO",
        event="monitor_labeled",
        context_json=build_context({
            "monitor_id": monitor_id,
            "system_identifier": system_identifier,
            "label": label
        })
    )
