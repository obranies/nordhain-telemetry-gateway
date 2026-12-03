import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS devices (
    serial TEXT PRIMARY KEY,
    product_line TEXT NOT NULL,
    firmware TEXT NOT NULL
);
"""

SEED = [
    ("NH-INV-0001", "Traction inverter", "4.2.1"),
    ("NH-INV-0002", "Traction inverter", "4.2.0"),
    ("NH-PLC-0100", "Industrial controller", "2.9.7"),
]


def connect(path=":memory:"):
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    conn.executemany("INSERT OR IGNORE INTO devices VALUES (?, ?, ?)", SEED)
    conn.commit()
    return conn
