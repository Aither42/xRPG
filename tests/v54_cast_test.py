
from game.npc_cast_v54 import CAST
from game.npc_voice_v54 import VOICE_PATTERNS

assert len(CAST) == 40
assert len(set(CAST)) == 40
assert len({x["name"] for x in CAST.values()}) == 40
assert set(CAST) == set(VOICE_PATTERNS)

for role, npc in CAST.items():
    assert npc["personality"].strip()
    assert npc["speaking_style"].strip()
    assert npc["hidden_secret"].strip()
    assert len(npc["beats"]) == 4
    assert all(len(beat) == 3 for beat in npc["beats"])

print("cast ok: 40 NPCs / 40 personalities / 40 secrets / 160 arc beats")
