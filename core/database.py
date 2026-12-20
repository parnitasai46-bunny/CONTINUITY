import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "continuity.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS operational_records (
                record_id TEXT PRIMARY KEY,
                record_type TEXT NOT NULL,
                description TEXT NOT NULL,
                source TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                status TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS interventions (
                intervention_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                reason TEXT NOT NULL,
                priority TEXT NOT NULL,
                owner TEXT NOT NULL,
                dependency TEXT,
                status TEXT DEFAULT 'Pending',
                created_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS intervention_outcomes (
                outcome_id TEXT PRIMARY KEY,
                intervention_id TEXT NOT NULL,
                outcome TEXT NOT NULL,
                description TEXT NOT NULL,
                observed_at TEXT NOT NULL,
                FOREIGN KEY (intervention_id)
                    REFERENCES interventions(intervention_id)
            )
        """)


def add_record(record):
    with get_connection() as conn:
        conn.execute("""
            INSERT OR REPLACE INTO operational_records
            (record_id, record_type, description, source, timestamp, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            record.record_id,
            record.record_type,
            record.description,
            record.source,
            record.timestamp.isoformat(),
            record.status
        ))


def get_all_records():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT record_id, record_type, description,
                   source, timestamp, status
            FROM operational_records
            ORDER BY timestamp
        """).fetchall()

    return rows

def save_intervention(intervention_id, intervention):

    from datetime import datetime

    with get_connection() as conn:
        conn.execute("""
            INSERT OR REPLACE INTO interventions
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            intervention_id,
            intervention["title"],
            intervention["reason"],
            intervention["priority"],
            intervention["owner"],
            intervention["dependency"],
            intervention["status"],
            datetime.now().isoformat()
        ))


def get_all_interventions():

    with get_connection() as conn:
        return conn.execute("""
            SELECT * FROM interventions
            ORDER BY created_at DESC
        """).fetchall()


def update_intervention_status(intervention_id, status):

    with get_connection() as conn:
        conn.execute("""
            UPDATE interventions
            SET status = ?
            WHERE intervention_id = ?
        """, (status, intervention_id))

def save_intervention_outcome(
    outcome_id,
    intervention_id,
    outcome,
    description
):
    from datetime import datetime

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO intervention_outcomes
            VALUES (?, ?, ?, ?, ?)
        """, (
            outcome_id,
            intervention_id,
            outcome,
            description,
            datetime.now().isoformat()
        ))


def get_intervention_outcomes(intervention_id=None):

    with get_connection() as conn:

        if intervention_id:
            return conn.execute("""
                SELECT * FROM intervention_outcomes
                WHERE intervention_id = ?
                ORDER BY observed_at DESC
            """, (intervention_id,)).fetchall()

        return conn.execute("""
            SELECT * FROM intervention_outcomes
            ORDER BY observed_at DESC
        """).fetchall()