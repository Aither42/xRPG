
import sqlite3
from game.db import DB_PATH
from game.engine import tech_profile
from game.technique_aftermath_v51 import build_technique_aftermath

BANNED = (
    "承認自己最近確實把怪功用進日常生活",
    "找人研究如何破解",
    "叫人研究破解",
    "趁大家怕",
    "逼真相",
)

with sqlite3.connect(DB_PATH) as con:
    techniques = con.execute("SELECT tech_key,name FROM techniques").fetchall()

assert len(techniques) == 120

for tech_key, name in techniques:
    profile = tech_profile(tech_key)
    for use_count in (1, 2, 3):
        a = build_technique_aftermath(
            tech_key, name, profile["effect_type"], use_count
        )
        text = " ".join([
            a["title"], a["body"],
            *[c["label"] + " " + c["outcome_text"] for c in a["choices"]]
        ])
        assert not any(x in text for x in BANNED), text

print("360 aftermath variants ok")
