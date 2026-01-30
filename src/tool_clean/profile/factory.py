"""
tool-clean — User Profile Factory (Versione Base)

IT:
Questo modulo è responsabile della creazione del profilo utente operativo.
Non deduce informazioni.
Non applica policy.
Restituisce un profilo dichiarato o None.

EN:
This module is responsible for creating the operational user profile.
It does not infer information.
It applies no policy.
It returns a declared profile or None.
"""

from typing import Optional
from tool_clean.profile.profile import UserProfile


def create_user_profile() -> Optional[UserProfile]:
    """
    IT:
    Crea il profilo utente dichiarato.
    Nella Versione Base non esiste onboarding automatico.
    Se non dichiarato, restituisce None.

    EN:
    Creates the declared user profile.
    In the Base Version there is no automatic onboarding.
    If not declared, returns None.
    """

    # IT: Nessun profilo dichiarato nella Base.
    # EN: No declared profile in the Base.
    return None
