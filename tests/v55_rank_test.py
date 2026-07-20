
from game.engine import choose, ensure_scene, new_game, options_for_scene

ranks = []
for seed in range(40):
    state = new_game("阿衡", seed=9000 + seed)
    guard = 0
    while not state.get("ending"):
        ensure_scene(state)
        options = options_for_scene(state)
        # Vary choices to vary learned/use/combo/secret outcomes.
        pick = options[(seed + guard) % len(options)]
        choose(state, pick)
        state["dialogue_pending"] = False
        guard += 1
        assert guard < 80

    ranking = state["ending"].get("signature_ranking")
    assert ranking
    assert ranking["total"] == 121
    assert 1 <= ranking["rank"] <= 121
    assert ranking["tier"]
    assert ranking["board_name"] == "天下辦公奇功總榜"
    ranks.append(ranking["rank"])

assert len(set(ranks)) >= 2, ranks
print(
    "V5.5 signature ranking ok:",
    "runs=", len(ranks),
    "best=", min(ranks),
    "worst=", max(ranks),
    "distinct_ranks=", len(set(ranks)),
)
