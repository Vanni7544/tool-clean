# src/commands/monitor_scan.py
# Scopo: comando CLI "monitor scan" (read-only + persistenza osservativa)
# Purpose: CLI command "monitor scan" (read-only + observational persistence)

from datetime import datetime, timezone

from tool_clean.db import get_connection
from tool_clean.observed.monitor_mac import get_monitors_observed_state
from tool_clean.observed.monitor_normalizer import build_system_identifier
from tool_clean.audit import log_audit
from tool_clean.audit_context import build_context




def scan_monitors():
    """
    Esegue la scansione dei monitor e persiste quelli osservati.
    Scans monitors and persists observed ones.

    Nessuna decisione.
    No decisions.

    Nessuna applicazione.
    No application.
    """
    observed_monitors = get_monitors_observed_state()
    now = datetime.now(timezone.utc).isoformat()

    conn = get_connection()
    cursor = conn.cursor()

    for monitor in observed_monitors:
        system_identifier = build_system_identifier(monitor)

        # Verifica se il monitor esiste già
        # Check if monitor already exists
        cursor.execute(
            # language=SQLite
            "SELECT id FROM monitors WHERE system_identifier = ?",
            (system_identifier,)
        )
        existing = cursor.fetchone()

        if existing is None:
            # Inserimento nuovo monitor osservato
            # Insert newly observed monitor
            cursor.execute(
                """
                INSERT INTO monitors (system_identifier, label, created_at)
                VALUES (?, ?, ?)
                """,
                (system_identifier, None, now)
            )

            # Audit INFO
            log_audit(
                level="INFO",
                event="monitor_observed",
                context_json=build_context({
                    "system_identifier": system_identifier
                })
            )

    conn.commit()
    conn.close()
