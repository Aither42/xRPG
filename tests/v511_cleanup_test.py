
import sqlite3
from game.db import DB_PATH

with sqlite3.connect(DB_PATH) as con:
    assert con.execute(
        "SELECT COUNT(*) FROM events WHERE family='technique_backlash'"
    ).fetchone()[0] == 0
    assert con.execute(
        "SELECT COUNT(*) FROM choices WHERE label LIKE '%承認自己最近確實把怪功用進日常生活%'"
    ).fetchone()[0] == 0
    assert con.execute(
        "SELECT COUNT(*) FROM technique_role_reactions_v3 WHERE reaction_text LIKE '%叫人研究破解%'"
    ).fetchone()[0] == 0

print("cleanup ok")
