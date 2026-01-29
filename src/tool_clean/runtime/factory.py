"""
tool-clean — Runtime Context Factory (Versione Base)

IT:
Questo modulo è responsabile della creazione del RuntimeContext.
Non deduce il contesto.
Non applica policy.
Fornisce un punto unico e sostituibile per l'inizializzazione.

EN:
This module is responsible for creating the RuntimeContext.
It does not infer context.
It applies no policy.
It provides a single, replaceable initialization point.
"""

from tool_clean.runtime.context import RuntimeContext, RuntimeMode


def create_runtime_context() -> RuntimeContext:
    """
    IT:
    Crea il contesto di esecuzione dichiarato.
    Nella Versione Base utilizza un valore esplicito e statico.
    In futuro potrà leggere input esterni senza modificare main.

    EN:
    Creates the declared runtime context.
    In the Base Version it uses an explicit static value.
    In the future it may read external input without changing main.
    """

    # IT: Valore dichiarato di default (nessuna deduzione).
    # EN: Declared default value (no inference).
    return RuntimeContext(mode=RuntimeMode.CLIENT)
