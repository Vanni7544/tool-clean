# src/commands/profile_create.py
# Scopo: creare un profilo dichiarativo per la parametrizzazione di un monitor
# Purpose: create a declarative profile to parameterize a monitor

from datetime import datetime, timezone

from tool_clean.db import get_connection
from tool_clean.audit import log_audit
from tool_clean.audit_context import build_context


def create_profile(
    name: str,
    description: str | None,
    settings_json: str
) -> None:
    """
    Crea un profilo dichiarativo.
    Creates a declarative profile.

    Il profilo NON viene applicato.
    The profile is NOT applied.

    Nessuna interpretazione dei settings.
    No interpretation of settings.
    """
    if not name or not name.strip():
        raise ValueError("Nome profilo non valido / Invalid profile name")

    if not settings_json or not settings_json.strip():
        raise ValueError("settings_json obbligatorio / settings_json required")

    now = datetime.now(timezone.utc).isoformat()

    conn = get_connection()
    cursor = conn.cursor()

    # Inserimento profilo
    # Insert profile
    cursor.execute(
        # language=SQLite
        """
        INSERT INTO profiles (name, description, settings_json, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, description, settings_json, now, now)
    )

    profile_id = cursor.lastrowid

    conn.commit()
    conn.close()

    # Audit INFO
    log_audit(
        level="INFO",
        event="profile_created",
        context_json=build_context({
            "profile_id": profile_id,
            "name": name
        })
    )
