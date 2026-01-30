"""
tool-clean — Runtime Context Factory (Versione Base)

IT:
Questo modulo crea il RuntimeContext leggendo un input dichiarativo esterno.
L'input è opzionale e mai dedotto.
In assenza di input valido, usa un default sicuro.

EN:
This module creates the RuntimeContext by reading a declarative external input.
The input is optional and never inferred.
If no valid input is provided, a safe default is used.
"""

import os

from tool_clean.runtime.context import RuntimeContext, RuntimeMode


_ENV_VAR_NAME = "TOOL_CLEAN_MODE"


def create_runtime_context() -> RuntimeContext:
    """
    IT:
    Crea il contesto di esecuzione dichiarato.
    Legge la variabile d'ambiente TOOL_CLEAN_MODE se presente.
    Valori ammessi: 'client', 'server'.
    Default sicuro: CLIENT.

    EN:
    Creates the declared runtime context.
    Reads the TOOL_CLEAN_MODE environment variable if present.
    Allowed values: 'client', 'server'.
    Safe default: CLIENT.
    """

    raw_value = os.getenv(_ENV_VAR_NAME)

    if raw_value is None:
        # IT: Nessuna dichiarazione → default sicuro.
        # EN: No declaration → safe default.
        return RuntimeContext(mode=RuntimeMode.CLIENT)

    value = raw_value.strip().lower()

    if value == RuntimeMode.SERVER.value:
        return RuntimeContext(mode=RuntimeMode.SERVER)

    # IT: Qualsiasi valore non valido viene ignorato.
    # EN: Any invalid value is ignored.
    return RuntimeContext(mode=RuntimeMode.CLIENT)
