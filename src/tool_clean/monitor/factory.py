"""
tool-clean — Monitor Factory (Versione Base)

IT:
Questo modulo è responsabile della creazione del monitor dichiarato.
Non rileva hardware.
Non applica configurazioni.
Restituisce un monitor dichiarato o None.

EN:
This module is responsible for creating the declared monitor.
It does not detect hardware.
It applies no configurations.
It returns a declared monitor or None.
"""

from typing import Optional
from tool_clean.monitor.monitor import Monitor


def create_monitor() -> Optional[Monitor]:
    """
    IT:
    Crea il monitor dichiarato.
    Nella Versione Base non avviene alcun rilevamento automatico.
    Se non dichiarato, restituisce None.

    EN:
    Creates the declared monitor.
    In the Base Version no automatic detection occurs.
    If not declared, returns None.
    """

    # IT: Nessun monitor dichiarato nella Base.
    # EN: No declared monitor in the Base.
    return None
