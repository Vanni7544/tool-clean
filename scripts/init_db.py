# db_init.py
# Scopo: inizializzare lo schema SQLite Base v2
# Purpose: initialize SQLite Base v2 schema

import sqlite3
from pathlib import Path

DB_PATH = Path("data") / "tool_clean.db"

SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

-- ======================================================
-- META
-- ======================================================
CREATE TABLE IF NOT EXISTS meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

INSERT OR IGNORE INTO meta (key, value)
VALUES ('schema_version', 'base_v2_1');


-- ======================================================
-- PROFILES
-- ======================================================
CREATE TABLE IF NOT EXISTS profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    settings_json TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_profiles_name
ON profiles(name);


-- ======================================================
-- MONITORS
-- ======================================================
CREATE TABLE IF NOT EXISTS monitors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    system_identifier TEXT NOT NULL,
    label TEXT,
    created_at TEXT NOT NULL
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_monitors_identifier
ON monitors(system_identifier);


-- ======================================================
-- PROFILE ASSIGNMENTS
-- ======================================================
CREATE TABLE IF NOT EXISTS profile_assignments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    profile_id INTEGER NOT NULL,
    monitor_id INTEGER NOT NULL,
    note TEXT,
    created_at TEXT NOT NULL,

    FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE,
    FOREIGN KEY (monitor_id) REFERENCES monitors(id) ON DELETE CASCADE
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_assignments_unique
ON profile_assignments(profile_id, monitor_id);


-- ======================================================
-- AUDIT LOG
-- ======================================================
CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    level TEXT NOT NULL CHECK (level IN ('INFO', 'WARN', 'SECURITY')),
    event TEXT NOT NULL,
    context_json TEXT,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_audit_log_level
ON audit_log(level);

CREATE INDEX IF NOT EXISTS idx_audit_log_created
ON audit_log(created_at);
"""

def main():
    print(f"[INFO] Inizializzazione DB: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("[INFO] Creazione schema Base v2...")
    cursor.executescript(SCHEMA_SQL)

    conn.commit()
    conn.close()

    print("[INFO] Schema Base v2 inizializzato correttamente")

if __name__ == "__main__":
    main()
