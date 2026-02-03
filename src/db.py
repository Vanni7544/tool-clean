# src/db.py
# Scopo: accesso centralizzato al database SQLite
# Purpose: centralized access to SQLite database

import sqlite3
from pathlib import Path

# Percorso canonico del database
# Canonical database path
DB_PATH = Path("data") / "tool_clean.db"


def get_connection() -> sqlite3.Connection:
    """
    Restituisce una connessione SQLite configurata per il runtime.
    Returns a SQLite connection configured for runtime use.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
