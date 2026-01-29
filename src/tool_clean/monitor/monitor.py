"""
tool-clean — Monitor abstraction (Versione Base)

IT:
Questo modulo definisce un modello concettuale di monitor.
Non contiene logica di rilevamento hardware.
Non contiene API di sistema.
Serve come contratto semantico stabile.

EN:
This module defines a conceptual monitor model.
It contains no hardware detection logic.
It contains no system APIs.
It serves as a stable semantic contract.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Monitor:
    """
    IT:
    Rappresentazione immutabile di un monitor.
    I valori sono dichiarativi, non dedotti.

    EN:
    Immutable representation of a monitor.
    Values are declarative, not inferred.
    """

    brand: str
    """
    IT:
    Marca del monitor (es. Dell, LG, Eizo).
    Valore dichiarato o noto a priori.

    EN:
    Monitor brand (e.g. Dell, LG, Eizo).
    Declared or previously known value.
    """

    model: str
    """
    IT:
    Modello del monitor.
    Non viene rilevato automaticamente.

    EN:
    Monitor model.
    Not automatically detected.
    """

    diagonal_inches: Optional[float] = None
    """
    IT:
    Dimensione diagonale in pollici, se nota.
    Informazione opzionale.

    EN:
    Diagonal size in inches, if known.
    Optional information.
    """

    native_resolution: Optional[str] = None
    """
    IT:
    Risoluzione nativa (es. '1920x1080'), se nota.
    Non validata automaticamente.

    EN:
    Native resolution (e.g. '1920x1080'), if known.
    Not automatically validated.
    """
