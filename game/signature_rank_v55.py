from __future__ import annotations

import hashlib
import json


def _stable_baseline_score(tech_key, tags_json, description, core_effect):
    try:
        tag_count = len(json.loads(tags_json or "[]"))
    except Exception:
        tag_count = 0

    digest = hashlib.sha256(tech_key.encode("utf-8")).hexdigest()
    hash_part = int(digest[:8], 16) % 23
    texture = min(5, tag_count)
    text_bonus = 2 if len(description or "") + len(core_effect or "") > 35 else 0
    return 47 + hash_part + texture + text_bonus


def signature_power_score(state, signature):
    learned = len(set(state.get("techniques", [])))
    total_uses = sum(state.get("technique_use_count", {}).values())
    used_variety = sum(
        1 for value in state.get("technique_use_count", {}).values()
        if value > 0
    )
    combos = len(set(state.get("used_combos", [])))
    secret_progress = int(state.get("secret_progress", 0))
    npc_secrets = len(set(state.get("npc_secrets_revealed", [])))
    chains = len(set(state.get("completed_story_chains", [])))

    score = 53
    score += min(14, learned * 2)
    score += min(8, used_variety * 2)
    score += min(7, total_uses)
    score += min(6, combos * 3)
    score += min(5, secret_progress)
    score += min(4, npc_secrets)
    score += min(3, chains)

    if signature.get("function") and signature.get("cost"):
        score += 2

    return min(99, score)


def rank_signature(state, signature, rows_func):
    established = rows_func(
        "SELECT tech_key,trigger_tags_json,description,core_effect "
        "FROM techniques"
    )
    baseline_scores = [
        _stable_baseline_score(
            row["tech_key"],
            row["trigger_tags_json"],
            row["description"],
            row["core_effect"],
        )
        for row in established
    ]

    score = signature_power_score(state, signature)
    rank = 1 + sum(1 for base in baseline_scores if base >= score)
    total = len(baseline_scores) + 1

    if rank == 1:
        tier = "天下第一辦公邪功"
    elif rank <= 10:
        tier = "十大離譜奇功"
    elif rank <= 30:
        tier = "江湖一流怪功"
    elif rank <= 60:
        tier = "公司級禁術"
    elif rank <= 90:
        tier = "實用偏門"
    else:
        tier = "新人自創，江湖觀望中"

    learned = len(set(state.get("techniques", [])))
    total_uses = sum(state.get("technique_use_count", {}).values())
    combos = len(set(state.get("used_combos", [])))
    npc_secrets = len(set(state.get("npc_secrets_revealed", [])))

    reason = (
        f"依本局融合 {learned} 門功法、累計施展 {total_uses} 次、"
        f"觸發 {combos} 組功法組合，並揭開 {npc_secrets} 名同事的隱藏秘密評定。"
    )

    return {
        "rank": rank,
        "total": total,
        "score": score,
        "tier": tier,
        "reason": reason,
        "board_name": "天下辦公奇功總榜",
    }
