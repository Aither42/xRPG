
from game.engine import new_game, ensure_scene, options_for_scene, choose

BANNED = (
    "承認自己最近確實把怪功用進日常生活",
    "找人研究如何破解",
    "叫人研究破解",
    "趁大家怕",
    "逼真相",
)

scene_count = option_count = dialogue_count = 0

for seed in range(60):
    state = new_game("阿衡", seed)
    safety = 0
    while not state.get("ending"):
        scene = ensure_scene(state)
        assert scene.get("family") != "technique_backlash"
        stext = " ".join([
            str(scene.get("title", "")),
            str(scene.get("body", "")),
            str(scene.get("extra_line", "")),
        ])
        assert not any(x in stext for x in BANNED), stext
        scene_count += 1

        options = options_for_scene(state)
        assert options
        for opt in options:
            otext = " ".join([
                str(opt.get("label", "")),
                str(opt.get("option_label", "")),
                str(opt.get("outcome_text", "")),
            ])
            assert not any(x in otext for x in BANNED), otext
            option_count += 1

        pick = next(
            (x for x in options if x.get("is_technique") or x.get("is_combo")),
            options[seed % len(options)],
        )
        choose(state, pick)

        for line in state.get("dialogue_queue", []):
            text = str(line.get("text", ""))
            assert not any(x in text for x in BANNED), text
            dialogue_count += 1

        state["dialogue_pending"] = False
        safety += 1
        assert safety <= 60

print("runtime ok:", scene_count, option_count, dialogue_count)
