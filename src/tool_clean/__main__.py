"""
tool-clean — Entry point (Versione Base)

IT:
Punto di avvio esplicito del tool.
Assembla lo stato osservato senza applicare alcuna logica.
Mostra solo un messaggio informativo.

EN:
Explicit entry point of the tool.
Assembles the observed state without applying any logic.
Shows only an informational message.
"""

from tool_clean.runtime.factory import create_runtime_context
from tool_clean.profile.factory import create_user_profile
from tool_clean.monitor.factory import create_monitor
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

    runtime_context = create_runtime_context()
    user_profile = create_user_profile()
    monitor = create_monitor()

    observed_state = ObservedState(
        runtime=runtime_context,
        profile=user_profile,
        monitor=monitor,
    )

    print(f"tool-clean attivo (modalità: {observed_state.runtime.mode.value})")


if __name__ == "__main__":
    main()
