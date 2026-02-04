# src/commands/profile_assign.py
# Scopo: assegnare un profilo dichiarativo a un monitor
# Purpose: assign a declarative profile to a monitor

from datetime import datetime, timezone

from tool_clean.db import get_connection
from tool_clean.audit import log_audit
from tool_clean.audit_context import build_context


def assign_profile_to_monitor(profile_id: int, monitor_id: int) -> None:
    """
    Assegna un profilo a un monitor.
    Assigns a profile to a monitor.

    Dichiarazione di intenzione, non applicazione.
    Declaration of intent, not application.
    """
    now = datetime.now(timezone.utc).isoformat()

    conn = get_connection()
    cursor = conn.cursor()

    # Verifica profilo
    # Check profile
    cursor.execute(
        # language=SQLite
        "SELECT id FROM profiles WHERE id = ?",
        (profile_id,)
    )
    if cursor.fetchone() is None:
        conn.close()
        raise ValueError(f"Profile {profile_id} non trovato / not found")

    # Verifica monitor
    # Check monitor
    cursor.execute(
        # language=SQLite
        "SELECT id FROM monitors WHERE id = ?",
        (monitor_id,)
    )
    if cursor.fetchone() is None:
        conn.close()
        raise ValueError(f"Monitor {monitor_id} non trovato / not found")

    # Verifica assegnazione esistente
    # Check existing assignment
    cursor.execute(
        # language=SQLite
        """
        SELECT id, profile_id
        FROM profile_assignments
        WHERE monitor_id = ?
        """,
        (monitor_id,)
    )
    existing = cursor.fetchone()

    # Nessuna modifica → nessun audit
    # No change → no audit
    if existing and existing["profile_id"] == profile_id:
        conn.close()
        return

    if existing:
        # Update assegnazione esistente
        # Update existing assignment
        cursor.execute(
            # language=SQLite
            """
            UPDATE profile_assignments
            SET profile_id = ?, created_at = ?
            WHERE id = ?
            """,
            (profile_id, now, existing["id"])
        )
    else:
        # Nuova assegnazione
        # New assignment
        cursor.execute(
            # language=SQLite
            """
            INSERT INTO profile_assignments (profile_id, monitor_id, created_at)
            VALUES (?, ?, ?)
            """,
            (profile_id, monitor_id, now)
        )

    conn.commit()
    conn.close()

    # Audit INFO
    log_audit(
        level="INFO",
        event="profile_assigned",
        context_json=build_context({
            "profile_id": profile_id,
            "monitor_id": monitor_id
        })
    )
