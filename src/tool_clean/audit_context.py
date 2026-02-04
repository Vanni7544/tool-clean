# src/audit_context.py
# Scopo: costruzione del contesto JSON per eventi di audit
# Purpose: build JSON context for audit events

import json
from typing import Dict


def build_context(data: Dict) -> str:
    """
    Costruisce una stringa JSON per il campo context_json dell'audit.
    Builds a JSON string for the audit context_json field.

    Nessuna validazione.
    No validation.

    Nessuna interpretazione.
    No interpretation.
    """
    return json.dumps(data)
