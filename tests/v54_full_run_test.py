
from game.engine import choose, ensure_scene, new_game, options_for_scene

runs = 0
for seed in range(80):
    state = new_game("阿衡", seed=seed)
    spotlight = state["spotlight_npc_role"]
    guard = 0

    while not state.get("ending"):
        scene = ensure_scene(state)
        options = options_for_scene(state)
        assert options
        # Use first option; for NPC arcs this is the trust route.
        choose(state, options[0])
        state["dialogue_pending"] = False
        guard += 1
        assert guard < 80

    assert state["turn"] == 15
    assert state["total_npc_roster"] == 40
    assert len(state["active_roles"]) == 20
    assert len(state["main_event_families"]) == 15
    assert state["npc_arc_progress"][spotlight] == 4
    assert spotlight in state["npc_secrets_revealed"]
    assert state["ending"].get("npc_arc_epilogues")
    runs += 1

print("full runs ok:", runs, "runs; spotlight arc always completed 4/4")
