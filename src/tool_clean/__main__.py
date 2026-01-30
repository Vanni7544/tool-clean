"""
tool-clean — Entry point (Versione Base)

IT:
Punto di avvio esplicito del tool.
Costruisce lo stato osservato senza applicare alcuna logica.
Mostra solo un messaggio informativo.

EN:
Explicit entry point of the tool.
Builds the observed state without applying any logic.
Shows only an informational message.
"""

from tool_clean.runtime.factory import create_runtime_context
from tool_clean.state.observed_state import ObservedState


def main() -> None:
    """
    IT:
    Avvio controllato del tool.
    Costruisce una fotografia dichiarativa dello stato corrente.
    Nessuna decisione viene presa.

    EN:
    Controlled tool startup.
    Builds a declarative snapshot of the current state.
    No decisions are made.
    """

    # IT: Creazione del contesto di esecuzione dichiarato.
    # EN: Creation of the declared runtime context.
    runtime_context = create_runtime_context()

    # IT: Costruzione dello stato osservato (profilo e monitor assenti).
    # EN: Construction of the observed state (profile and monitor absent).
    observed_state = ObservedState(
        runtime=runtime_context,
        profile=None,
        monitor=None,
    )

    # IT: Messaggio informativo minimale.
    # EN: Minimal informational message.
    print(f"tool-clean attivo (modalità: {observed_state.runtime.mode.value})")


if __name__ == "__main__":
    main()
