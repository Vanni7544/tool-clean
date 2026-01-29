"""
tool-clean — Observed State (Versione Base)

IT:
Questo modulo definisce lo stato osservato del sistema.
Raccoglie dati dichiarativi già noti:
- contesto di esecuzione
- profilo utente (se presente)
- monitor (se presente)

Non prende decisioni.
Non applica logica.
Non modifica il sistema.

EN:
This module defines the observed state of the system.
It gathers already known declarative data:
- runtime context
- user profile (if present)
- monitor (if present)

It makes no decisions.
It applies no logic.
It does not modify the system.
"""

from dataclasses import dataclass
from typing import Optional

from tool_clean.runtime.context import RuntimeContext
from tool_clean.profile.profile import UserProfile
from tool_clean.monitor.monitor import Monitor


@dataclass(frozen=True)
class ObservedState:
    """
    IT:
    Rappresentazione immutabile dello stato osservato.
    È una fotografia del contesto al momento dell'avvio.
    Non contiene intenzioni né comportamenti.

    EN:
    Immutable representation of the observed state.
    It is a snapshot of the context at startup time.
    It contains no intentions or behaviors.
    """

    runtime: RuntimeContext
    """
    IT:
    Contesto di esecuzione dichiarato.
    È sempre presente.

    EN:
    Declared runtime context.
    Always present.
    """

    profile: Optional[UserProfile] = None
    """
    IT:
    Profilo utente operativo, se disponibile.
    Non è obbligatorio nella Versione Base.

    EN:
    Operational user profile, if available.
    Not mandatory in the Base Version.
    """

    monitor: Optional[Monitor] = None
    """
    IT:
    Monitor associato, se noto.
    Può essere assente o dichiarato manualmente.

    EN:
    Associated monitor, if known.
    May be absent or manually declared.
    """
