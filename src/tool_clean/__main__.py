"""
tool-clean — Entry point (Versione Base)

IT:
Punto di avvio esplicito del tool.
Non prende decisioni sul contesto di esecuzione.
Utilizza un contesto dichiarato fornito da un modulo dedicato.

EN:
Explicit entry point of the tool.
It makes no decisions about runtime context.
It uses a declared context provided by a dedicated module.
"""

from tool_clean.runtime.factory import create_runtime_context


def main() -> None:
    """
    IT:
    Avvio controllato del tool.
    Usa un contesto dichiarato senza interpretarlo.

    EN:
    Controlled tool startup.
    Uses a declared context without interpreting it.
    """

    context = create_runtime_context()

    print(f"tool-clean attivo (modalità: {context.mode.value})")


if __name__ == "__main__":
    main()
