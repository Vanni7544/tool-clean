"""
tool-clean — Runtime Context (Versione Base)

IT:
Questo modulo definisce il contesto di esecuzione dichiarato del tool.
Non deduce nulla dall'ambiente.
Non prende decisioni autonome.
Rappresenta esclusivamente un'intenzione esplicita.

EN:
This module defines the declared runtime context of the tool.
It does not infer anything from the environment.
It makes no autonomous decisions.
It represents only an explicit intention.
"""

from dataclasses import dataclass
from enum import Enum


class RuntimeMode(Enum):
    """
    IT:
    Modalità di esecuzione dichiarata.
    Non rappresenta un'identità del sistema,
    ma l'intenzione con cui il tool è stato avviato.

    EN:
    Declared runtime mode.
    It does not represent a system identity,
    but the intention with which the tool was started.
    """

    CLIENT = "client"
    SERVER = "server"


@dataclass(frozen=True)
class RuntimeContext:
    """
    IT:
    Contesto di esecuzione dichiarato.
    È una struttura dati immutabile.
    Non applica comportamenti.
    Non modifica il sistema.

    EN:
    Declared execution context.
    It is an immutable data structure.
    It applies no behavior.
    It does not modify the system.
    """

    mode: RuntimeMode
