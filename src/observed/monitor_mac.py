# src/observed/monitor_mac.py
# Scopo: osservare i monitor su macOS (read-only)
# Purpose: observe monitors on macOS (read-only)

import json
import subprocess
from typing import List, Dict



def get_monitors_observed_state() -> List[Dict]:
    """
    Rileva lo stato osservato dei monitor tramite system_profiler.
    Detects observed state of monitors via system_profiler.

    Returns:
        List[Dict]: elenco di monitor osservati (dizionari grezzi)
    """
    command = [
        "system_profiler",
        "SPDisplaysDataType",
        "-json"
    ]

    # Esecuzione comando di sistema (read-only)
    # Execute system command (read-only)
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )

    data = json.loads(result.stdout)

    displays = data.get("SPDisplaysDataType", [])

    observed_monitors: List[Dict] = []

    for gpu in displays:
        for display in gpu.get("spdisplays_ndrvs", []):
            observed_monitors.append({
                "name": display.get("_name"),
                "vendor_id": display.get("spdisplays_vendor-id"),
                "product_id": display.get("spdisplays_product-id"),
                "serial_number": display.get("spdisplays_serial-number"),
                "is_builtin": display.get("spdisplays_builtin"),
                "resolution": display.get("spdisplays_resolution"),
                "connection_type": display.get("spdisplays_connection-type"),
            })

    return observed_monitors
