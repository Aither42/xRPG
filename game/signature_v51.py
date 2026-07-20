
from __future__ import annotations

import hashlib
from typing import Any, Dict


EFFECT_NAMES = {
    "evidence_reveal": ["墨脈", "帳海", "真憑", "紙痕", "版本"],
    "system_intrusion": ["暗門", "雲關", "隱權", "網脈", "無線"],
    "meeting_distort": ["百席", "議辰", "空會", "時程", "眾議"],
    "public_exposure": ["萬聲", "公屏", "炎帖", "群響", "照世"],
    "escape_pressure": ["無影", "末班", "離席", "捷徑", "門縫"],
    "social_counter": ["靜言", "回音", "斷訊", "人情", "默契"],
    "policy_rewrite": ["條文", "公章", "工時", "規矩", "契據"],
    "office_mutation": ["碳粉", "桌脈", "茶水", "器靈", "加班"],
    "investigate": ["側聽", "暗察", "分神", "餘光", "旁證"],
}

ROUTE_NAMES = {
    "reform": ["定章", "正律", "改制", "重規", "立約"],
    "expose": ["破妄", "照真", "顯證", "開霧", "問罪"],
    "escape": ["歸時", "脫身", "離塵", "退場", "還家"],
    "takeover": ["掌局", "御司", "統門", "攝位", "領印"],
    "absurd": ["亂象", "反常", "奇門", "倒果", "荒天"],
    "join": ["立派", "入宗", "內門", "開山", "承脈"],
}

SUFFIXES = ["玄功", "秘式", "真經", "心法", "神通", "奇訣"]

FUNCTIONS = {
    "evidence_reveal": "把散落在帳目、文件、版本與對話裡的微小差異疊成一條可驗證的因果鏈",
    "system_intrusion": "借任何看似正常的辦公設備摸出隱藏權限與不該存在的入口",
    "meeting_distort": "重新分配一場會議的注意力與時間，讓最想避答的人被迫留下可追溯的決議",
    "public_exposure": "把局部異常擴成所有相關人都無法假裝沒看見的公開事件",
    "escape_pressure": "在門禁、人流與時間差之間抓出只有施術者看得見的離場窗口",
    "social_counter": "改變訊息與沉默的節奏，逼對方先暴露真正優先事項與底牌",
    "policy_rewrite": "把所有『大家一直都這樣』的模糊慣例逼成必須具名回答的明文規則",
    "office_mutation": "短暫讓辦公設備按照事件真相，而不是原本用途運作",
    "investigate": "讓注意力分成兩路，一路留在表面應付現場，一路追查旁線與殘留痕跡",
}

SUPPORTS = {
    "evidence_reveal": "讓每次改動都留下能回頭驗證的版本痕跡",
    "system_intrusion": "沿著權限與裝置反應追出藏在表面流程後面的入口",
    "meeting_distort": "把混亂壓成一個必須回答、不能再拖到下次的問題",
    "public_exposure": "在有人試圖壓消息時，自動把關鍵矛盾送到第三方視線裡",
    "escape_pressure": "一旦局勢失控，立即替自己與可信任的人留下撤離餘地",
    "social_counter": "從別人的回覆速度、沉默與改口裡讀出真正態度",
    "policy_rewrite": "把任何臨時口頭要求轉成可追責的規則與責任人",
    "office_mutation": "借現場設備留下異常時間戳或不可能被補寫的物證",
    "investigate": "在不驚動目標的前提下驗證其中一條最重要的線索",
}

COSTS = {
    "evidence_reveal": "代價是它也會把施術者自己的錯字、舊版本與曾經改口的地方一起翻出來。",
    "system_intrusion": "代價是每次開門都會留下異常訊號；用得越多，越容易被真正的系統管理者反向定位。",
    "meeting_distort": "代價是施術者之後很難再假裝『只是旁聽』，所有人都會等你把事情講到有結論。",
    "public_exposure": "代價是真相與誤解會一起變快；施術者必須先準備一條足以被陌生人核對的證據線。",
    "escape_pressure": "代價是每次脫身都會讓你更不像普通上班族，而且留下來的人會開始預判你的下一條路。",
    "social_counter": "代價是沉默也會變成訊號；熟悉你的人久了以後，甚至能從你沒回什麼猜到你在意什麼。",
    "policy_rewrite": "代價是一旦把規則逼到明文，你自己也得遵守，不能只在對自己方便時拿出來。",
    "office_mutation": "代價是設備會記仇；同一招在同一台機器上用太多次，異常可能先找上你。",
    "investigate": "代價是注意力被切得太細；若同時追太多線，最重要的人可能就在你眼前改變立場。",
}

ROUTE_FINISH = {
    "reform": "最後把這條因果變成一項所有人都必須遵守的新規則",
    "expose": "最後讓最怕見光的那一段留下第三方可驗證的證據",
    "escape": "最後替自己保留一條不傷及無辜、也不必硬碰硬的退出路線",
    "takeover": "最後把原本只屬於少數人的決策權重新分配到自己手上",
    "absurd": "最後用一個完全不合武林常識、卻意外符合辦公流程的方式收尾",
    "join": "最後把這套方法變成自己的門規，不再照抄任何舊宗派",
}

INCIDENTS = {
    "evidence_reveal": [
        "半年後，公司年度稽核翻出一筆十九年前的祭壇維護費。所有人以為又要吵一週，{player}只施展一次{sig}，十三份互相矛盾的帳目就在投影幕上排成時間線。最後被抓到的不是花錢的人，而是那個每年都負責『修正上一版』的人。",
        "某天法務收到一份沒有作者的舊合約。{player}用{sig}把頁碼、掃描時間與版本痕跡疊在一起，證明其中一頁比整份文件晚出生七年。從那天起，公司看到『最終版_final_真的最終』都會先叫{player}來。",
        "後來有人試圖用三百頁附件淹沒一個關鍵數字。{player}施展{sig}後，整份文件只剩七個真正有差異的地方亮著。董事會沉默很久，最後取消了下午那場原本要假裝沒看到的會議。",
    ],
    "system_intrusion": [
        "三個月後，B3 門禁在凌晨自己開了一次。{player}沒有闖門，只用{sig}沿權限反應摸回去，最後找到一個掛在影印機名下、卻能進董事會的舊帳號。沈墨把權限圖印出來貼牆，當驅邪符。",
        "公司某晚整層 Wi-Fi 正常，只有一個不存在的 SSID 在地下室滿格。{player}施展{sig}後沒有連上去，而是讓入口反過來暴露自己的驗證路徑。第二天 IT 多了一條新規：遇到會主動找人的網路，先不要按連線。",
        "後來一台報修三年的舊電腦忽然要求{player}登入。{sig}讓它顯出真正想要的不是密碼，而是一個早已被刪除的職位權限。公司因此第一次正式討論：死人離職後，權限到底要不要一起離職。",
    ],
    "meeting_distort": [
        "某次董事會準備用『下次再議』拖掉一件大事，{player}施展{sig}，所有人的行事曆同時只剩一個不能略過的問題。三小時後，段總第一次在會議紀錄上看到完整責任人欄位，感動得差點以為公司轉正派了。",
        "後來公司辦了一場號稱十五分鐘的晨會。第十四分鐘有人想塞進一份百年門規，{player}用{sig}讓所有臨時議題自動變成具名待辦。那天會議準時結束，卻有三名董事第一次發現自己其實有工作。",
        "一年後，新人訓練還流傳一個故事：某主管連開七場會議逃避同一個問題，直到{player}施展{sig}，第八場會議只剩那個問題和一扇鎖上的門。從此那名主管改用 Email 逃避。",
    ],
    "public_exposure": [
        "後來公司又想用一則更荒謬的新聞蓋過真正醜聞。{player}施展{sig}，沒有跟熱搜跑，只讓原始證據每隔一小時自動更新一個可驗證節點。三天後，所有假話都換過版本，只有那條時間線沒動。",
        "某次匿名論壇突然出現一篇指控{player}的爆文。{sig}沒有把文章刪掉，反而讓每個引用它的人都看見原始來源缺失的同一段。半天後，最先刪文的是發文者自己。",
        "後來行銷部私下把{sig}列為『禁止在新品發表週使用』。原因是{player}曾在直播中只問三個可核對的問題，結果新品沒上熱搜，董事會舊帳先上了。",
    ],
    "escape_pressure": [
        "某天下班前，三個部門同時派人在不同出口等{player}『聊一下』。{player}施展{sig}，沒有翻牆也沒有瞬移，只順著外送員、清潔車與真正下班的人流準時離開。隔天所有埋伏者都說自己只是剛好站在門口。",
        "後來公司真的為了防{player}改過一次門禁動線。結果{sig}找到的不是秘密通道，而是一條最普通、最合法、沒人想到會有人準時走的員工出口。那天六點整，整個門派第一次理解守時也是一種輕功。",
        "有一次{player}帶著一名嚇壞的新人離開危險樓層。{sig}沒有讓兩人跑更快，而是讓每一道追蹤都晚五分鐘看見他們。新人一直以為那是絕世身法，{player}堅稱只是行程安排。",
    ],
    "social_counter": [
        "半年後，公司群組出現一句『大家應該都沒意見吧』。{player}施展{sig}後，所有人的沉默突然各自顯出不同重量：有人真的沒意見，有人根本沒看，有人正在等別人先背鍋。那項決議第一次沒能靠已讀數通過。",
        "某主管後來學會故意不回{player}。沒想到{sig}真正厲害的不是逼人回覆，而是從誰先改用電話、誰派人親自來、誰突然裝忙，反推出誰最怕事情留下文字。",
        "公司一度流行用貼圖代替正式回答。直到{player}施展{sig}，一隻看似無辜的大拇指被迫回答自己到底代表『收到』還是『同意』。法務後來把那天稱為表情符號立憲日。",
    ],
    "policy_rewrite": [
        "後來公司又發明一個新詞，想把加班叫成『自願夜間修行』。{player}施展{sig}，那四個字立刻被拆成誰要求、幾點開始、能不能拒絕、拒絕有沒有代價。新詞活了不到一個下午。",
        "某份百年門規寫著『歷來如此』。{player}用{sig}追問『從哪一年開始』，結果翻出第一版其實只是某任掌門寫在便利貼上的臨時決定。第二天，那張便利貼被裱框保存，規則本身正式廢止。",
        "後來 HR 最怕{player}說『麻煩寫清楚』。因為{sig}每次一出，所有口頭默契都會被逼出責任人、期限與退出方式。公司沒有因此變正派，只是邪得比以前更有文件。",
    ],
    "office_mutation": [
        "某天影印機凌晨自己吐出一張不存在的會議紀錄。{player}施展{sig}後，沒有拜機器，而是讓所有辦公設備按時間戳互相作證。最後證明那場『不存在的會議』至少用了三台設備和兩包咖啡。",
        "後來茶水間咖啡機只要某位董事靠近就跳錯誤碼。大家以為機器有靈，{player}用{sig}一查，發現真正異常的是那位董事每次都在同一分鐘刷進一個不存在的樓層。咖啡機因此被頒年度吹哨者獎。",
        "公司曾想把一台怪影印機直接報廢。{player}施展{sig}後，機器在拔電前最後印出完整維修歷史，證明它十二年來每次『卡紙』都剛好發生在某類文件被刪除的同一天。",
    ],
    "investigate": [
        "後來有人問{player}怎麼總能注意到最不對勁的小地方。{player}沒回答。那天午休，{sig}讓他一邊聽同事抱怨便當，一邊發現背景廣播裡有一段只對內門弟子播放的集合通知。",
        "某次所有線索都指向同一名員工，{player}卻用{sig}先查最不起眼的一條旁線。結果主線是假的，真正問題藏在一張沒人記得誰放上桌的訪客證裡。",
        "後來新人之間流傳：跟{player}說秘密時最好不要同時讓印表機、行事曆和咖啡機在旁邊。因為{sig}最可怕的不是偷聽，而是能把三個小異常拼成一句完整的『你剛才在說謊』。",
    ],
}

ROUTE_ENDINGS = {
    "reform": "這件事之後，公司把相關流程正式改版。沒人承認是被一門武功逼的，但新版文件頁尾一直留著{player}的名字。",
    "expose": "這段軼聞最後沒有被內部壓掉，因為至少三個互不相干的人手上都留著能驗證的版本。",
    "escape": "至於{player}本人，事情處理完時剛好六點。據說他沒有多留一分鐘。",
    "takeover": "隔月，董事會發現那套臨時處置竟被寫進正式治理流程，而簽核欄第一個名字就是{player}。",
    "absurd": "最荒謬的是，三個月後別家公司開始模仿這套做法，卻沒人知道它原本其實是一門邪派辦公武功。",
    "join": "後來{player}把這件事寫進自己的門規第一條：功法可以怪，後果一定要有人講得清楚。",
}


def _seed(state: Dict[str, Any], ending_bias: str) -> int:
    raw = "|".join(
        sorted(state.get("techniques", []))
        + sorted(state.get("used_combos", []))
        + [ending_bias, state.get("player_name", "")]
    )
    return int(hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16], 16)


def _effect_ranking(state: Dict[str, Any], tech_profile) -> list[str]:
    counts: Dict[str, int] = {}
    for tech_key in state.get("techniques", []):
        profile = tech_profile(tech_key)
        effect = profile["effect_type"] if profile else "investigate"
        weight = 1 + state.get("technique_use_count", {}).get(tech_key, 0)
        counts[effect] = counts.get(effect, 0) + weight

    if not counts:
        return ["investigate", "escape_pressure"]

    ranked = [
        effect for effect, _ in sorted(
            counts.items(),
            key=lambda x: (-x[1], x[0]),
        )
    ]
    if len(ranked) == 1:
        ranked.append(
            "investigate" if ranked[0] != "investigate"
            else "social_counter"
        )
    return ranked


def make_signature(
    state: Dict[str, Any],
    ending_bias: str,
    tech_profile,
) -> Dict[str, Any]:
    seed = _seed(state, ending_bias)
    effects = _effect_ranking(state, tech_profile)
    primary, secondary = effects[0], effects[1]

    prefix_pool = EFFECT_NAMES.get(primary, EFFECT_NAMES["investigate"])
    route_pool = ROUTE_NAMES.get(ending_bias, ROUTE_NAMES["absurd"])

    prefix = prefix_pool[seed % len(prefix_pool)]
    core = route_pool[(seed // 7) % len(route_pool)]
    suffix = SUFFIXES[(seed // 31) % len(SUFFIXES)]
    name = f"《{prefix}{core}{suffix}》"

    function = (
        f"施展時會先{FUNCTIONS[primary]}；"
        f"接著{SUPPORTS[secondary]}；"
        f"{ROUTE_FINISH.get(ending_bias, ROUTE_FINISH['absurd'])}。"
    )

    learned = len(state.get("techniques", []))
    uses = sum(state.get("technique_use_count", {}).values())

    return {
        "name": name,
        "description": (
            f"創始人：{state['player_name']}。"
            f"這不是把舊功法名字拼起來，而是從本局學會的 {learned} 門功法"
            f"與 {uses} 次實際施展中，抽出兩種主導原理後重新創成。"
        ),
        "function": function,
        "cost": COSTS[primary],
        "primary_effect": primary,
        "secondary_effect": secondary,
        "legend_seed": seed,
    }


def make_unique_epilogue(
    state: Dict[str, Any],
    signature: Dict[str, Any],
    ending_bias: str,
) -> str:
    player = state["player_name"]
    primary = signature.get("primary_effect", "investigate")
    incidents = INCIDENTS.get(primary, INCIDENTS["investigate"])
    incident = incidents[
        int(signature.get("legend_seed", 0)) % len(incidents)
    ].format(player=player, sig=signature["name"])

    route_end = ROUTE_ENDINGS.get(
        ending_bias,
        ROUTE_ENDINGS["absurd"],
    ).format(player=player)

    relation_note = ""
    candidates = []
    for role, emotion_map in state.get("character_emotions", {}).items():
        if not emotion_map:
            continue
        emotion, value = max(emotion_map.items(), key=lambda x: x[1])
        if value >= 7:
            candidates.append((value, role, emotion))

    if candidates:
        _, role, emotion = sorted(candidates, reverse=True)[0]
        npc = state["active_characters"][role]["short_name"]
        notes = {
            "warmth": f" {npc}後來成了少數知道這門功法真正起手式的人，每次都先替{player}把最容易出事的那一步按住。",
            "anger": f" {npc}至今只要看到{player}準備起手，就會先問一句：『這次會壞幾個部門？』",
            "anxiety": f" {npc}後來養成習慣，{player}每次施展前他都先確認最近的出口和備份。",
            "curiosity": f" {npc}後來一直想把這門功法寫成研究報告，但每次整理到最後都會多出新的例外。",
            "amusement": f" {npc}後來只要聽見{signature['name']}就會笑，因為這名字通常代表某個主管今天不能再裝沒事。",
            "suspicion": f" {npc}到最後還是會查{player}每次施展留下的痕跡，只是查完通常會默默把證據收好。",
        }
        relation_note = notes.get(emotion, "")

    return incident + " " + route_end + relation_note
