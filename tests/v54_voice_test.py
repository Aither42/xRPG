
from game.npc_cast_v54 import CAST
from game.npc_voice_v54 import personality_memory_reply, personality_reply

actions = ["probe", "direct", "confide", "absurd", "technique"]
all_lines = set()

for action in actions:
    lines = []
    for role in CAST:
        text = personality_reply(
            role=role,
            player="阿衡",
            action=action,
            scene_title="會議室多出一張有人坐過的椅子",
            emotion="suspicion",
            intensity=2,
            variant=0,
        )
        assert text
        lines.append(text)
        all_lines.add(text)

    # Same situation/action, all 40 NPCs must answer differently.
    assert len(set(lines)) == 40, (action, len(set(lines)))

assert len(all_lines) == 200

memories = {
    personality_memory_reply(role, "影印機要求輸入內力")
    for role in CAST
}
assert len(memories) == 40

banned = (
    "你還真會挑地方問",
    "你手也太快了吧",
    "你看得倒是很仔細",
    "你非得讓整間公司一起知道是不是",
    "你真打算硬來",
    "你還笑得出來",
)
combined = "\n".join(all_lines | memories)
assert not any(x in combined for x in banned)

print("voice diversity ok: 200/200 unique immediate replies + 40/40 unique memory callbacks")
