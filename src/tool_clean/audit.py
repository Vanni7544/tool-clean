# src/audit.py
# Scopo: scrittura centralizzata dell'audit osservativo
# Purpose: centralized observational audit logging

from datetime import datetime, timezone
from typing import Optional

from tool_clean.db import get_connection


def log_audit(
    level: str,
    event: str,
    context_json: Optional[str] = None,
) -> None:
    """
    Registra un evento di audit (append-only).
    Records an audit event (append-only).

    Nessuna decisione.
    No decisions.

    Nessun side-effect sul flusso applicativo.
    No side-effects on application flow.
    """
    now = datetime.now(timezone.utc).isoformat()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        # language=SQLite
        """
        INSERT INTO audit_log (level, event, context_json, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (level, event, context_json, now)
    )

    conn.commit()
    conn.close()
