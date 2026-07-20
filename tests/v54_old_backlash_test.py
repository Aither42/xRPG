
import sqlite3
from game.db import DB_PATH

with sqlite3.connect(DB_PATH) as con:
    assert con.execute(
        "SELECT COUNT(*) FROM events WHERE family='technique_backlash'"
    ).fetchone()[0] == 0

print("old generic technique_backlash family remains removed")
