
from game.engine import choose, ensure_scene, new_game, options_for_scene

def play(seed, previous=None, previous_secret=None, previous_spotlight=None):
    state = new_game(
        "阿衡",
        seed=seed,
        avoid_families=previous or [],
        avoid_secret_keys=[previous_secret] if previous_secret else [],
        avoid_spotlight_roles=[previous_spotlight] if previous_spotlight else [],
    )
    guard = 0
    while not state.get("ending"):
        ensure_scene(state)
        options = options_for_scene(state)
        choose(state, options[0])
        state["dialogue_pending"] = False
        guard += 1
        assert guard < 80
    return state

ratios = []
for n in range(60):
    a = play(10000 + n)
    b = play(
        50000 + n,
        a["main_event_families"],
        a["secret_key"],
        a["spotlight_npc_role"],
    )
    fa = set(a["main_event_families"])
    fb = set(b["main_event_families"])
    ratio = len(fa & fb) / max(1, min(len(fa), len(fb)))
    ratios.append(ratio)
    assert ratio <= 0.30, (ratio, sorted(fa & fb))

print(
    "consecutive-run overlap ok:",
    "pairs=", len(ratios),
    "average=", round(sum(ratios)/len(ratios), 4),
    "max=", round(max(ratios), 4),
)
