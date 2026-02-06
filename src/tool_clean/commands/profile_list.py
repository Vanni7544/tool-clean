# src/tool_clean/commands/profile_list.py
# Scopo: elencare i profili dichiarativi
# Purpose: list declarative profiles

from tool_clean.db import get_connection


def list_profiles() -> None:
    """
    Elenca tutti i profili dichiarativi.
    Lists all declarative profiles.

    Read-only.
    Nessun audit.
    No audit.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        # language=SQLite
        """
        SELECT id, name, description
        FROM profiles
        ORDER BY id
        """
    )
    profiles = cursor.fetchall()

    if not profiles:
        print("Nessun profilo trovato / No profiles found")
        conn.close()
        return

    # Recupero assegnazioni (solo visibilità)
    cursor.execute(
        # language=SQLite
        """
        SELECT pa.profile_id, m.id AS monitor_id, m.label, m.system_identifier
        FROM profile_assignments pa
        JOIN monitors m ON m.id = pa.monitor_id
        ORDER BY pa.profile_id, m.id
        """
    )
    assignments = cursor.fetchall()
    conn.close()

    # Indicizza assegnazioni per profilo
    assignments_by_profile = {}
    for a in assignments:
        assignments_by_profile.setdefault(a["profile_id"], []).append(a)

    # Stampa
    for p in profiles:
        print(f"[{p['id']}] {p['name']}")
        if p["description"]:
            print(f"  description: {p['description']}")
        else:
            print("  description: -")

        linked = assignments_by_profile.get(p["id"], [])
        if not linked:
            print("  monitors: -")
        else:
            print("  monitors:")
            for m in linked:
                label = m["label"] if m["label"] else "-"
                print(
                    f"    - [{m['monitor_id']}] {label} | {m['system_identifier']}"
                )

        print()
