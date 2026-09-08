"""
upgrade_db.py — GreenPlate database migration helper.

Run this script once against an existing greenplate.db to apply schema changes
without dropping or recreating any tables.

Usage:
    python upgrade_db.py
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'instance', 'greenplate.db')


def _add_column_if_missing(cursor, table, column, definition):
    """Attempt to add a column; silently skip if it already exists."""
    try:
        cursor.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition};")
        print(f"  [OK]    Added column '{column}' to '{table}'.")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e).lower():
            print(f"  [SKIP]  Column '{column}' already exists in '{table}', skipping.")
        else:
            raise


def upgrade_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        # --- Previous migration: ngo_id on food_donation ---
        _add_column_if_missing(
            cursor, 'food_donation', 'ngo_id', 'INTEGER REFERENCES user(id)'
        )

        # --- Sprint 21.1: Location fields on user ---
        _add_column_if_missing(cursor, 'user', 'city',    'VARCHAR(100)')
        _add_column_if_missing(cursor, 'user', 'state',   'VARCHAR(100)')
        _add_column_if_missing(cursor, 'user', 'country', 'VARCHAR(100)')

        # --- Sprint 21.2: Location Foundation ---
        _add_column_if_missing(cursor, 'user', 'latitude',  'REAL')
        _add_column_if_missing(cursor, 'user', 'longitude', 'REAL')

        conn.commit()
        print("\nDatabase upgrade complete.")
    except Exception as e:
        conn.rollback()
        print(f"\nUpgrade failed: {e}")
        raise
    finally:
        conn.close()


if __name__ == '__main__':
    upgrade_db()
