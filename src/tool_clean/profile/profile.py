"""
tool-clean — User Profile (Versione Base)

IT:
Questo modulo definisce il profilo utente operativo.
Il profilo NON è una cartella clinica.
Contiene solo preferenze visive e metadati tecnici.

EN:
This module defines the operational user profile.
The profile is NOT a medical record.
It contains only visual preferences and technical metadata.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class UserProfile:
    """
    IT:
    Rappresentazione immutabile del profilo utente.
    Nella Versione Base è solo una struttura dati.
    Non prende decisioni.
    Non modifica il sistema.

    EN:
    Immutable representation of the user profile.
    In the Base Version it is only a data structure.
    It makes no decisions.
    It does not modify the system.
    """

    user_id: str
    """
    IT:
    Identificatore logico del profilo (non personale).
    Non contiene dati identificativi reali.

    EN:
    Logical profile identifier (non-personal).
    Contains no real identifying data.
    """

    monitor_model: Optional[str] = None
    """
    IT:
    Modello del monitor associato, se noto.
    Può essere aggiornato manualmente.

    EN:
    Associated monitor model, if known.
    Can be manually updated.
    """

    notes: Optional[str] = None
    """
    IT:
    Annotazioni libere inserite dall'utente.
    Non interpretate dal sistema.

    EN:
    Free-form notes entered by the user.
    Not interpreted by the system.
    """
