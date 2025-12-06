# utils/id_utils.py
"""
Simple ID generation helpers.

For v0.9, IDs can be:
- Auto-increment integers (SQLite), or
- Simple incremental counters if using CSV.
"""

import uuid

def generate_id() -> str:
    # Placeholder; replace with DB autoincrement if using SQLite.
    return str(uuid.uuid4())
