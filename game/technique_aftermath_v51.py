
from __future__ import annotations

import hashlib
from typing import Any, Dict, List


GROUP_BY_KEY = {
    # 訊息 / 社交
    "seen_silence": "message",
    "left_on_read": "message",
    "mute_bell": "message",
    "mute_mic": "message",
    "airplane_mode": "message",
    "block_wall": "message",
    "spam_banish": "message",
    "group_read_fist": "broadcast",
    "reply_all": "broadcast",
    "all_ping_roar": "broadcast",
    "voice_note_roar": "broadcast",
    "typing_pressure": "broadcast",
    "auto_reply_clone": "language",
    "autocorrect_blade": "language",
    "sticker_fist": "language",
    "emoji_cipher": "language",
    "email_spear": "email",
    "forward_mirror": "email",
    "bcc_shadow": "email",

    # 表格 / 財務 / 文件
    "excel_sword": "spreadsheet",
    "pivot_domain": "spreadsheet",
    "vlookup_tracking": "spreadsheet",
    "conditional_format": "spreadsheet",
    "frozen_pane": "spreadsheet",
    "kpi_reverse": "spreadsheet",
    "okr_array": "spreadsheet",
    "weekly_mantra": "spreadsheet",
    "receipt_sword": "finance",
    "expense_palm": "finance",
    "coupon_escape": "finance",
    "lottery_eye": "finance",
    "bonus_finger": "finance",
    "freeze_budget": "finance",
    "invoice_summon": "finance",
    "audit_eye": "finance",
    "minutes_soul": "document",
    "fridge_guard": "document",
    "lunch_smuggle": "document",
    "mouse_acupoint": "document",
    "undo_revival": "document",
    "copy_clone": "document",
    "find_person": "document",
    "cloud_armor": "document",
    "version_cycle": "document",
    "screen_share": "document",
    "pdf_lock": "document",
    "track_changes": "document",
    "shredder_void": "document",
    "laminate_armor": "document",
    "airdrop_secret": "document",
    "usb_sword": "document",
    "zip_seal": "document",
    "password_excel": "document",
    "sticky_note_seal": "document",
    "clipboard_swap": "document",
    "stapler_dart": "document",
    "red_pen_sword": "document",

    # 制度 / 會議
    "labor_shield": "policy",
    "queue_domain": "policy",
    "service_taichi": "policy",
    "rookie_fool": "policy",
    "meeting_soul": "meeting",
    "ppt_dragon": "meeting",
    "calendar_seal": "meeting",
    "nod_zen": "meeting",
    "change_formless": "meeting",
    "blame_palm": "meeting",
    "outlook_fog": "meeting",

    # 系統 / 潛行
    "coffee_yinyang": "system",
    "wifi_star": "system",
    "password_spell": "system",
    "twofactor_array": "system",
    "qr_shift": "system",
    "badge_break": "system",
    "repair_summon": "system",
    "bug_gu": "system",
    "access_denied": "system",
    "vpn_tunnel": "system",
    "captcha_trial": "system",
    "charger_chain": "system",
    "powerbank_core": "system",
    "bluetooth_pair": "system",
    "hotspot_array": "system",
    "pantry_listen": "stealth",
    "incognito_hide": "stealth",
    "cache_memory": "stealth",
    "cookie_trace": "stealth",
    "dark_mode": "stealth",

    # 移動 / 公開 / 辦公設備
    "commute_qinggong": "mobility",
    "delivery_step": "mobility",
    "elevator_step": "mobility",
    "chair_qinggong": "mobility",
    "meeting_escape": "mobility",
    "sick_leave_scroll": "mobility",
    "resign_blade": "mobility",
    "badge_lanyard": "mobility",
    "toner_smoke": "mobility",
    "robot_beast": "mobility",
    "viral_palm": "public",
    "influencer_borrow": "public",
    "meme_illusion": "public",
    "hashtag_array": "public",
    "press_release": "public",
    "brand_refresh": "public",
    "influencer_live": "public",
    "comment_war": "public",
    "like_absorb": "public",
    "unfollow_cut": "public",
    "overtime_sutra": "office",
    "printer_tame": "office",
    "coffee_refill": "office",
    "printer_queue": "office",
    "battery_low": "resource",
    "banquet_luck": "chance",
    "nap_turtle": "absence",
    "coat_clone": "absence",
}

FALLBACK_BY_EFFECT = {
    "evidence_reveal": "document",
    "meeting_distort": "meeting",
    "system_intrusion": "system",
    "public_exposure": "public",
    "escape_pressure": "mobility",
    "social_counter": "message",
    "policy_rewrite": "policy",
    "office_mutation": "office",
    "investigate": "stealth",
}


def _choice(label: str, action: str, outcome: str, tech_key: str, variant: int, idx: int) -> Dict[str, Any]:
    return {
        "id": f"tc51_{tech_key}_{variant}_{idx}",
        "label": label,
        "action_kind": action,
        "outcome_text": outcome,
        "relationship_delta": 1 if action in {"reform", "confide"} else 0,
        "clue_gain": 1 if action == "probe" and variant == 3 else 0,
        "learn_tag": "",
        "learn_chance": 0.0,
        "flag": f"tech_aftermath_{tech_key}_{variant}_{action}",
        "ending_bias": (
            "expose" if action == "probe"
            else "reform" if action == "reform"
            else "escape" if action == "direct"
            else ""
        ),
        "is_technique_aftermath_choice": True,
    }


def _pack(title: str, body: str, specs: List[tuple], tech_key: str, variant: int) -> Dict[str, Any]:
    return {
        "title": title,
        "body": body,
        "choices": [
            _choice(label, action, outcome, tech_key, variant, idx)
            for idx, (label, action, outcome) in enumerate(specs)
        ],
    }


def build_technique_aftermath(
    tech_key: str,
    tech_name: str,
    effect_type: str,
    use_count: int,
) -> Dict[str, Any]:
    """
    Create a concrete problem caused by the technique itself.
    No generic 'admit it / find someone to counter it / exploit the chaos' choices.
    """
    variant = ((max(1, int(use_count)) - 1) % 3) + 1
    group = GROUP_BY_KEY.get(tech_key, FALLBACK_BY_EFFECT.get(effect_type, "document"))
    n = f"《{tech_name}》"

    if group == "message":
        variants = [
            _pack(
                f"{n}讓真正的急件也被一起消音",
                f"你靠{n}切斷干擾後，一封真正緊急的訊息也被擋住。現在的問題不是誰要破解你，而是沒人分得清『不值得回』和『非回不可』。",
                [
                    ("只保留一條真正的緊急聯絡通道，其他訊息照樣不理", "reform", "你替沉默劃出真正的緊急例外。"),
                    ("回查漏掉訊息的時間點，看誰一直濫用『急件』標記", "probe", "你找出一個反覆把普通要求包裝成急件的人。"),
                    ("只恢復必要聯絡人的通知，其餘封鎖維持", "observe", "你補上漏洞，沒有讓所有干擾重新灌進來。"),
                ], tech_key, 1,
            ),
            _pack(
                f"大家繞過{n}改用面對面堵人",
                f"{n}太有效，文字訊息開始失效。今天你座位旁排了三個人，分別拿著報表、咖啡和一份像遺囑的文件。",
                [
                    ("貼出『只處理有截止時間的事』，讓三個人自己排序", "reform", "真正急的人留下，另外兩個發現自己的事其實可以寄信。"),
                    ("先問三個人是誰叫他們一定要親自來", "probe", "同一個名字在背後把所有人往你這裡推。"),
                    ("換到公共區域處理，避免堵人時順手翻你桌面", "observe", "你保住節奏，也避開螢幕被偷看的機會。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}造成的沉默被人拿來偽造你的同意",
                "有人在群組裡寫『沒有反對，視同同意』，而且已經照那句話執行。你的沉默第一次被拿去代簽決策。",
                [
                    ("補一條明確規則：未回覆不等於同意，撤回這次執行", "reform", "沉默的邊界被寫清楚。"),
                    ("查第一個寫出『視同同意』的人過去還替誰做過決定", "probe", "你翻出一串被沉默代簽的舊紀錄。"),
                    ("只否認這次授權，保留原本的低回覆習慣", "direct", "你切斷誤用，沒有把功法本身廢掉。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "broadcast":
        variants = [
            _pack(
                f"{n}把重要內容沖上熱門，也一起沖不見了",
                "訊息量暴增後所有人都看見了，卻沒人能指出最後到底要做什麼。最關鍵的一句被二十七則回覆淹掉。",
                [
                    ("把唯一需要決策的那一句獨立置頂", "reform", "討論終於從熱鬧變成可執行決議。"),
                    ("沿回覆時間找出誰最早刻意岔開主題", "probe", "你找到第一個帶走焦點的人。"),
                    ("封存所有回覆，只保留原始訊息與附件作基準", "observe", "證據原貌被保住。"),
                ], tech_key, 1,
            ),
            _pack(
                f"{n}讓三種互相矛盾的說法同時公開",
                "主管版、HR 版、法務版同時流通。公司第一次被迫承認內部根本沒有共識。",
                [
                    ("把三版並排，要求各自標出依據", "probe", "誰改過說法一目了然。"),
                    ("先凍結新回覆，只准三方修正自己的原文", "reform", "責任回到各版本作者身上。"),
                    ("保留三版截圖，再問焦點角色哪版最接近實情", "observe", "你得到一個不公開但有用的判斷。"),
                ], tech_key, 2,
            ),
            _pack(
                f"有人利用{n}的聲量製造假共識",
                "大量『收到』『同意』『+1』同時出現，看起來像全員支持，但一半帳號根本沒打開附件。",
                [
                    ("要求真正決策者逐一具名，不再算表情符號數量", "reform", "假共識被拆掉。"),
                    ("抽查最早的同意帳號，看是否被同步操作", "probe", "你抓到一組異常一致的操作時間。"),
                    ("把附件關鍵問題改成必答題，再看誰還只按 +1", "direct", "表面支持變少，真正看懂的人留下。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "language":
        variants = [
            _pack(
                f"{n}替你說了一句你根本沒說過的話",
                "自動回覆、貼圖或文字替換把你的意思改掉，對方現在拿那句話當承諾。",
                [
                    ("把原始輸入和自動轉換後內容一起攤開", "observe", "你證明差異發生在哪一步。"),
                    ("停用會改變語意的自動規則，只留安全部分", "reform", "功法從亂說話的分身變回工具。"),
                    ("查這條規則最近還改過哪些敏感訊息", "probe", "你翻出幾則被悄悄改意義的舊紀錄。"),
                ], tech_key, 1,
            ),
            _pack(
                f"大家開始猜測{n}到底代表什麼",
                "同一個符號或自動句被不同部門解讀成命令、玩笑和批准，甚至有人已經照它報帳。",
                [
                    ("規定有決策效力的訊息必須有明文動詞", "reform", "一個 👍 不能再單獨批准邪門流程。"),
                    ("追查第一個把錯誤解讀當正式命令的人", "probe", "你找到一個熟練利用模糊話術的人。"),
                    ("保留暗語，但限制只在熟悉的小圈子使用", "observe", "整間公司不再靠猜。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}留下了一句可以被法務引用的文字",
                "原本只是方便或玩笑的文字被截進正式附件，現在它已經從聊天紀錄長成『你的正式意見』。",
                [
                    ("要求文件附完整上下文，不准只截一句", "reform", "那句話恢復原本語境。"),
                    ("比對誰把聊天內容搬進文件以及搬了哪一版", "probe", "你找到真正做出引用決定的人。"),
                    ("補正式說明，只修正法律意義，不改原聊天紀錄", "direct", "證據原貌保留，錯誤解讀被阻止。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "email":
        variants = [
            _pack(
                f"{n}讓一條不該公開的郵件鏈浮出來",
                "轉寄、密件或回信路徑暴露一名原本藏在收件名單外的人。真正值得查的是他為什麼一直在看。",
                [
                    ("保存完整郵件標頭，確認實際投遞路徑", "probe", "你證明那個人不是偶然收到。"),
                    ("重新寄一封最小收件人的澄清信", "reform", "必要的人拿到正確資訊，外洩沒有擴大。"),
                    ("用無害測試信確認隱藏轉寄規則是否仍在", "observe", "測試信果然走到不該出現的地方。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人拿{n}留下的郵件順序改寫責任",
                "對方只截最後一封信，讓整件事看起來像你先同意；完整郵件鏈的順序卻完全相反。",
                [
                    ("把同主旨郵件按時間完整匯出", "probe", "責任回到真正先提出要求的人。"),
                    ("重大決議只引用不可編輯的郵件快照", "reform", "沒人能再只挑最後一封。"),
                    ("找焦點角色確認口頭決定和郵件是否一致", "observe", "你補上文字紀錄之外的缺口。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}留下了一封已刪郵件的影子",
                "原信消失了，但轉寄引用、通知摘要或 BCC 紀錄還留著半句，剛好指向一個不該存在的決策。",
                [
                    ("從所有引用片段拼回原信時間線", "probe", "你不足以還原全文，卻足以證明原信存在。"),
                    ("先封存所有殘存副本", "observe", "證據不會再被第二次刪除。"),
                    ("讓關鍵決議自動保留不可刪摘要", "reform", "這次漏洞變成之後的制度。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "spreadsheet":
        variants = [
            _pack(
                f"有人動過{n}留下的關鍵欄位",
                "昨天整理出的資料今天出現三個版本：藏欄、硬編數字、缺來源。問題是找出哪一版先被動手。",
                [
                    ("從原始資料重新計算，不採信任何現成總表", "observe", "異常數字只存在於被修改的版本。"),
                    ("比對版本時間與編輯者，鎖定第一個改欄位的人", "probe", "你找到改動發生的分鐘與當時在線者。"),
                    ("把原始資料和公式分開唯讀鎖定", "reform", "之後改結論必須同時留下兩邊痕跡。"),
                ], tech_key, 1,
            ),
            _pack(
                f"{n}算出一個誰都不想承認的異常",
                "數字本身沒錯，但指向某項資源長期流向不存在的人、部門或專案。",
                [
                    ("沿異常值追到最早一筆來源", "probe", "這條異常比現任負責人還早存在。"),
                    ("讓財務與法務各自獨立驗算原始資料", "observe", "兩邊得到相同答案。"),
                    ("先凍結新的異常支出，不急著公開指控", "reform", "資源流動被截住，真正受益者還沒被驚動。"),
                ], tech_key, 2,
            ),
            _pack(
                f"有人用大量正常資料淹沒{n}抓到的異常",
                "資料突然暴增十倍，每一筆都合理，目的卻像讓真正奇怪的紀錄消失在人海裡。",
                [
                    ("只比較新增資料與原異常欄位的交集", "probe", "新增資料都刻意避開同一成本中心。"),
                    ("建立固定基準版本，之後只看增量差異", "reform", "資料再多也藏不住變化本身。"),
                    ("按來源系統拆開資料，看哪邊突然暴增", "observe", "異常集中在平常很少出聲的系統。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "finance":
        variants = [
            _pack(
                f"{n}追到一筆沒有合理受款人的錢",
                "憑證和核准都是真的，只有受款人在最後一步被替換。錢已經走了，留下的是不完整的核准鏈。",
                [
                    ("先暫停同類型款項，避免下一筆繼續出去", "reform", "資金流先被截住。"),
                    ("反查最後一個改過受款人的帳號", "probe", "你鎖定一個只在月底出現的異常帳號。"),
                    ("讓財務重對紙面受款人與真正入帳帳戶", "observe", "兩邊果然不同。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人拿{n}造成的結果重新分類做帳",
                "對方沒有否認異常，只把它改成一個看似合法的新費用科目。數字沒消失，只換了名字。",
                [
                    ("比較改名前後的科目定義與核准權限", "probe", "新科目剛好繞過第二層簽核。"),
                    ("所有重新分類都必須附原始憑證", "reform", "換名字不能洗掉來源。"),
                    ("抽查同科目其他三筆款項", "observe", "這不是第一次，只是第一次被撞見。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}逼得某部門突然交出過度完整的憑證",
                "平常最會拖延的部門今天一次送來整疊資料，整齊得反常。太完整，反而像後補的。",
                [
                    ("驗證憑證建立時間是否真的符合日期", "probe", "幾張文件的建立時間晚了兩週。"),
                    ("挑一筆小額支出向供應商交叉確認", "observe", "供應商品項存在，但金額不一樣。"),
                    ("之後憑證直接由來源系統匯入，不收手工補件", "reform", "未來造假成本變高。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "policy":
        variants = [
            _pack(
                f"公司用換名字的方式繞過{n}",
                "原本有問題的流程沒有消失，只改成更好聽的新名詞；實際時間、責任與風險完全沒變。",
                [
                    ("把新舊名稱對照到實際工時與責任", "probe", "名稱換了三次，行為完全一樣。"),
                    ("要求寫清楚誰能拒絕、拒絕後有沒有代價", "reform", "模糊的『自願』被迫回答真正成本。"),
                    ("抽查普通員工實際怎麼經歷這個流程", "observe", "紙上制度和現場做法差很遠。"),
                ], tech_key, 1,
            ),
            _pack(
                f"{n}讓兩條正式規則互相打架",
                "一條新規保護你，另一條舊規卻要求相反的事；兩邊都蓋了章。",
                [
                    ("找出兩條規則的發布時間與授權來源", "probe", "其中一條從未被正式廢止。"),
                    ("暫停衝突部分，只執行兩邊一致的最低要求", "reform", "大家先停止互相拿規章攻擊。"),
                    ("請實際執行者列出最常遇到的三個衝突場景", "observe", "問題變得具體，也更好修。"),
                ], tech_key, 2,
            ),
            _pack(
                f"有人只在沒有紀錄的地方規避{n}",
                "正式流程看起來乾淨，問題卻轉移到口頭、私訊和下班後。",
                [
                    ("比對門禁、訊息與正式工時的時間差", "probe", "你抓到固定發生在紀錄外的工作時間。"),
                    ("建立匿名回報入口確認是否普遍", "observe", "回報量遠超預期。"),
                    ("口頭要求也必須事後留下確認", "reform", "不能留紀錄的要求開始難以執行。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "meeting":
        variants = [
            _pack(
                f"{n}改了會議形式，卻沒解決真正問題",
                "會議變短、變怪或更難抓人，但原本需要回答的問題還是沒人負責。",
                [
                    ("把唯一未回答的問題寫成具名 action item", "reform", "下一場不能再假裝這題沒出現。"),
                    ("比對誰每次都在同一題前改議程", "probe", "你找到穩定的迴避模式。"),
                    ("取消下一場重複會議，改成書面回答", "direct", "沒有會議可以躲，只能留下文字。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人利用{n}製造『大家都在場』的假象",
                "行事曆顯示全員出席，決議也完整，但三個關鍵人根本沒參與。",
                [
                    ("把出席紀錄和實際發言、門禁或連線紀錄對起來", "probe", "三名『出席者』沒有任何可驗證活動。"),
                    ("重大決議必須由責任人單獨確認", "reform", "打勾出席不再等於同意。"),
                    ("先問一名被算出席的人是否知道決議內容", "observe", "他連會議主題都不知道。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}留下的會議規則被人反過來利用",
                "有人熟悉你的做法，開始把敏感問題塞進你最不會注意的時間點或頁面。",
                [
                    ("把決議與風險固定放在同一個可搜尋區塊", "reform", "敏感內容不能再藏位置。"),
                    ("追查最近誰總在截止前幾分鐘新增項目", "probe", "同一名字反覆出現。"),
                    ("讓焦點角色從參與者角度重看一次議程", "observe", "他指出你從自己視角沒看到的陷阱。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "system":
        variants = [
            _pack(
                f"{n}碰到的隱藏入口開始留下異常登入",
                "你打開了不該存在的入口，但系統裡多出幾次來源不明登入；其中一些發生在你不在時。",
                [
                    ("先把入口隔離成唯讀，不再繼續改動", "reform", "你保留查看能力，停止新的改動。"),
                    ("比對異常登入裝置、時間與你的實際操作", "probe", "其中一次發生在你完全不在公司時。"),
                    ("只備份日誌，不直接封鎖入口", "observe", "你沒有驚動另一個仍在使用這條路的人。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人順著{n}留下的連線痕跡反查你",
                "你原本在找隱藏系統，現在隱藏系統也開始找你。某些驗證只在你上線時出現。",
                [
                    ("換隔離裝置重現一次，看追蹤跟帳號還是硬體", "probe", "你確認對方追的是裝置指紋。"),
                    ("撤掉不必要的權限與自動連線", "reform", "能被反查的入口大幅減少。"),
                    ("保留一個無害測試連線當誘餌", "observe", "對方果然只盯那條假入口。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}打開的權限和你的職位對不上",
                "系統允許你做一件新人理論上不該能做的事，像某個舊權限被錯誤繼承到你身上。",
                [
                    ("查這項權限最早屬於哪個帳號或職位", "probe", "你追到一個早已不存在的角色。"),
                    ("暫時降回新人標準權限，再看哪個功能消失", "observe", "真正異常的那一項立刻浮出來。"),
                    ("改成臨時且會到期的授權，不沿用來源不明權限", "reform", "權限幽靈被切斷。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "stealth":
        variants = [
            _pack(
                f"{n}讓你看到一堆不完整但方向一致的殘留痕跡",
                "快取、足跡、半句話和被遺忘的紀錄都不完整，卻指向同一個人。",
                [
                    ("按時間排序所有痕跡，不急著補故事", "observe", "順序排除了兩個看似合理的猜測。"),
                    ("只驗證最容易被外部資料證實的一條", "probe", "一條小線索被證實後，其他痕跡有了方向。"),
                    ("放一個無害假資訊，看誰再次留下同樣痕跡", "direct", "同一個人果然又出現在資訊流後面。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人知道你會用{n}看殘留資料",
                "新的痕跡乾淨得太刻意，像有人專門留下給你看的。這可能不是證據，而是餌。",
                [
                    ("比較新痕跡和過去自然痕跡的格式差異", "probe", "偽造者忘了模仿固定時間格式。"),
                    ("先不碰，觀察誰在等你反應", "observe", "有人比你更急著確認你是否上鉤。"),
                    ("把可疑痕跡隔離，避免污染正式時間線", "reform", "誘餌還在，但不能混進證據。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}把你自己的查詢痕跡也翻了出來",
                "你追別人的同時，也暴露自己查過什麼、停留多久、在哪裡失敗。",
                [
                    ("先列出自己已暴露的範圍", "observe", "你重新知道對方能推測到哪一步。"),
                    ("利用已暴露紀錄放一個可驗證的假方向", "direct", "對方開始追錯的線。"),
                    ("把敏感查詢拆成不同時間與入口", "reform", "你的調查不再有固定指紋。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "mobility":
        variants = [
            _pack(
                f"有人根據{n}推算出你最常走的路",
                "重複幾次後，對方開始從門禁、電梯和人流紀錄預測你的習慣。最順的路上已經有人等著。",
                [
                    ("先找出對方怎麼預測你，不急著換路", "probe", "真正洩漏行蹤的是固定時間點。"),
                    ("把離場路線分成三條，現場再決定", "reform", "你的移動重新難以預測。"),
                    ("保留一條舊路線當假動線，自己走公共區域", "observe", "埋伏的人等到了錯的出口。"),
                ], tech_key, 1,
            ),
            _pack(
                f"{n}讓你離開太快，重要東西還留在原地",
                "人走掉了，但文件、識別證、裝置或證人沒有一起走。問題是先補哪個缺口。",
                [
                    ("先判斷哪一項最可能暴露身分", "observe", "你鎖定真正不能留在現場的那一件。"),
                    ("請可信任角色只帶走那一項", "confide", "你不必折返，也沒把整件事丟給別人。"),
                    ("遠端停用留下的權限或設備", "reform", "物品暫時拿不回來，也先失去被利用的價值。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}意外把另一個人也帶進你的動線",
                "你本來只想自己脫身，回頭卻發現有人跟著一起離開。對方可能求救，也可能跟蹤。",
                [
                    ("在下一個公開地點停下確認原因", "observe", "你把追蹤和求救分開。"),
                    ("改走一段無價值假路線，看對方是否緊跟", "probe", "對方反應暴露真正目的。"),
                    ("若確實在逃，分開路線並約安全集合點", "reform", "兩個人不再一起變成明顯目標。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "public":
        variants = [
            _pack(
                f"{n}把真相送出去，也把錯誤版本一起送出去了",
                "最先爆紅的不是最準確版本，而是最好懂、也最容易誤解的那一個。現在刪掉只會更可疑。",
                [
                    ("固定一條可驗證時間線，逐項附原始來源", "reform", "至少有一條誰都能回頭核對的基準。"),
                    ("追查錯誤版本最早從哪個帳號開始擴散", "probe", "它不是自然誤傳。"),
                    ("只更正最關鍵的一個錯誤事實", "observe", "你沒被拖進無限戰場。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人用另一個更大的話題蓋過{n}",
                "證據開始被看見時，一個更荒謬的新話題突然爆開，流量全被吸走。",
                [
                    ("保存轉移話題前後發文時間，找同步帳號", "probe", "幾個帳號在同一分鐘開始帶風向。"),
                    ("讓原證據改由可信第三方持續更新", "reform", "熱度會消失，證據不只靠你維持。"),
                    ("暫時不追新話題，觀察誰最急著要你轉過去", "observe", "害怕原證據的人自己露出反應。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}讓一個本來中立的人被迫留下正式立場",
                "事情公開後，有人再也不能對兩邊說不同的話，而他剛好掌握一段你缺的資訊。",
                [
                    ("只讓他確認親眼見過的部分", "observe", "你得到範圍有限但可靠的證詞。"),
                    ("把他過去兩邊的說法並排", "probe", "他承認其中一邊只是在拖時間。"),
                    ("提供不必公開站隊的證據提交方式", "reform", "你拿到資料，也沒逼證人先當政治人物。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "office":
        variants = [
            _pack(
                f"{n}讓辦公設備開始按照自己的規則運作",
                "設備沒有壞，卻只在特定時間、特定人靠近或特定文件出現時異常。",
                [
                    ("先記錄異常共同條件，不急著重開機", "observe", "每次異常前都有同一條件。"),
                    ("隔離設備但保留日誌與產出物", "reform", "現場恢復正常，證據沒被洗掉。"),
                    ("用無害測試文件重現一次", "probe", "設備再次反應，觸發條件與內容有關。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人開始依賴{n}造成的異常工作",
                "最麻煩的不是大家怕，而是有人覺得這樣比較方便，甚至把怪事寫進日常流程。",
                [
                    ("找出哪些工作已依賴異常，先準備正常替代", "reform", "停功法時不會整個部門癱瘓。"),
                    ("問第一個把異常當流程的人為什麼這樣做", "probe", "正常流程早就壞了，只是沒人修。"),
                    ("只保留最安全的一項便利", "observe", "有用部分留下，荒謬沒有繼續擴散。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}的異常產物留下關鍵時間戳",
                "多印的紙、多出的咖啡、奇怪加班或卡住佇列，剛好證明某個人當時其實在場。",
                [
                    ("保存產物與設備日誌，不急著告訴當事人", "observe", "你保住一條對方不知道的時間證據。"),
                    ("把時間戳和門禁、會議紀錄交叉比對", "probe", "三份紀錄指向不可能同時成立的行程。"),
                    ("讓設備之後自動保留異常摘要", "reform", "怪事第一次變成可系統追蹤的紀錄。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "resource":
        variants = [
            _pack(
                f"{n}真的保住你，但關鍵裝置先沒電",
                "真正需要出示紀錄時手機只剩 1%，充電孔旁還站著你不太想靠近的人。",
                [
                    ("開飛航模式保住最後電量，只顯示已下載證據", "observe", "你延長使用時間，沒暴露新連線。"),
                    ("借行動電源但不解鎖裝置", "direct", "你拿到電力，沒交出資料權限。"),
                    ("把必要證據轉存到可信裝置", "reform", "裝置可以沒電，證據不必一起消失。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人利用{n}假裝自己也失聯",
                "對方聲稱手機沒電所以沒收到通知，但系統顯示裝置那段時間仍有活動。",
                [
                    ("只查必要的連線時間，不碰私人內容", "probe", "你證明裝置當時在線。"),
                    ("重要通知改用可確認送達的管道", "reform", "『沒電』不再抹掉所有責任。"),
                    ("問焦點角色那段時間是否見過本人", "observe", "你得到獨立於系統的時間點。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}讓大家把『快沒電』當逃生暗號",
                "整個部門都學會說『我剩 2%』來躲麻煩，真正需要幫忙的人反而被淹沒。",
                [
                    ("把真正求救改成另一個不會誤用的暗號", "reform", "低電量重新只是低電量。"),
                    ("查誰最早把你的用法傳出去", "probe", "有人故意教大家逃避某類要求。"),
                    ("保留玩笑，但讓緊急求救有單獨確認", "observe", "真正危險不會被當笑話。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "chance":
        variants = [
            _pack(
                f"{n}讓抽獎結果準得太不自然",
                "連續幾次隨機結果都落在同一群人身上，看起來更像一張看不見的名單。",
                [
                    ("比對抽獎順序與名單建立時間", "probe", "幾個得獎者在截止後才被加進名單。"),
                    ("用公開固定種子重抽一次", "observe", "結果完全不同。"),
                    ("抽獎規則與名單在開始前封存", "reform", "沒人能看完結果再回頭改人。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人想借{n}把人事決定包裝成運氣",
                "本來應該具名負責的安排被丟進抽籤盒，公平只是逃避責任的外觀。",
                [
                    ("把需要資格判斷的部分先拿出抽籤", "reform", "隨機只處理真正可以隨機的部分。"),
                    ("查誰最早提議用抽籤逃避決策", "probe", "你找到最想把責任交給運氣的人。"),
                    ("先公開候選條件，再決定是否要抽", "observe", "其中兩個人根本不符合原條件。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}抽中了一個理論上不存在的人",
                "名單跳出一個已離職、停用或根本沒報名的名字，系統卻堅持他符合資格。",
                [
                    ("追查這個名字從哪個資料源進抽獎池", "probe", "它來自多年沒清理的舊名冊。"),
                    ("隔離無效帳號，保留原結果作證據", "reform", "抽獎能繼續，異常名字也沒被抹掉。"),
                    ("問 HR 這個人最後一次正式狀態", "observe", "答案比『已離職』複雜。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    if group == "absence":
        variants = [
            _pack(
                f"{n}讓系統以為你在場，人卻不在",
                "座位或狀態替你維持存在感，結果有人在你不在時做了一個『你已知情』的決定。",
                [
                    ("比對門禁與在席狀態，切開兩種紀錄", "probe", "看起來在場不等於真的參與。"),
                    ("重要決議必須主動確認，不採被動在席", "reform", "分身不能再替你同意事情。"),
                    ("找出誰最常利用你的假在場推事情", "observe", "同一個人反覆在你離席時行動。"),
                ], tech_key, 1,
            ),
            _pack(
                f"有人開始測試{n}到底是不是真人",
                "同事故意問只有本人知道的問題，甚至在座位旁放會移動的小東西。",
                [
                    ("讓替身只負責佔位，不再模仿互動", "reform", "真假界線變清楚。"),
                    ("記錄誰最積極測試你是否在場", "probe", "那個人對你的行蹤關心得過頭。"),
                    ("故意讓一次測試得到無關緊要的錯答案", "observe", "對方帶著錯誤判斷離開。"),
                ], tech_key, 2,
            ),
            _pack(
                f"{n}意外替你保留了不在場證明",
                "有人指控你在某時做了某件事，但你的替身或座位痕跡剛好證明你不可能同時在另一處。",
                [
                    ("先封存那段在場紀錄", "observe", "不在場證明不會因系統更新消失。"),
                    ("要求對方提出認定你在另一處的原始依據", "probe", "那份依據來自冒用身分的紀錄。"),
                    ("不同系統不再只靠同一個名字驗證身分", "reform", "未來冒充你得騙過更多證據。"),
                ], tech_key, 3,
            ),
        ]
        return variants[variant - 1]

    # document fallback and the explicitly assigned document group
    variants = [
        _pack(
            f"{n}保住的資料出現兩個都像真的版本",
            "你手上的文件沒消失，麻煩反而是多出另一份同樣完整的版本；只有一個細節互相矛盾。",
            [
                ("回到最早來源建立可信基線", "observe", "你找到兩個版本都引用、卻沒被修改的源頭。"),
                ("比對 metadata、版本時間或實體痕跡", "probe", "其中一份建立順序與聲稱日期對不上。"),
                ("後續只流通可信基線，不直接刪掉可疑版本", "reform", "假版本被保留成證據，不能再繼續流通。"),
            ], tech_key, 1,
        ),
        _pack(
            f"有人試圖讓{n}留下的證據失去上下文",
            "單頁、單張、單段都是真的，但前後關係被拆散，每一塊都能被拼成不同結論。",
            [
                ("按原始時間與檔案關係重建序列", "probe", "被拆散的上下文重新接回來。"),
                ("只請在場者確認順序，不要求他替你下結論", "observe", "你補上排列方式，沒把猜測混進證據。"),
                ("建立不可任意拆頁的封存版本", "reform", "引用片段必須能回到完整原件。"),
            ], tech_key, 2,
        ),
        _pack(
            f"{n}留下的備份開始比原件更可信",
            "原件後來被改過，反而是你早先留下的副本、掃描或快取保留舊狀態。",
            [
                ("證明副本產生時間早於原件修改時間", "probe", "副本成了修改前的時間證人。"),
                ("讓第三方各自核對副本與原件差異", "observe", "差異被不同立場的人同時確認。"),
                ("重要資料建立自動雜湊或唯讀封存", "reform", "副本可信度不再只靠你保證。"),
            ], tech_key, 3,
        ),
    ]
    return variants[variant - 1]


COMBO_CHOICES = {
    "ghost_meeting": [
        ("重大決議改成責任人逐項確認，不再用『看起來有出席』算同意", "reform", "鏡頭可以驗人，不能再替人自動同意。"),
        ("比對最近會議的點名與決策，看誰最常利用假出席推事情", "probe", "你找到一名總在缺席者名下塞決議的人。"),
        ("外套替身只保留座位，不再參與本人確認環節", "observe", "替身繼續有用，但不替你背決策責任。"),
    ],
    "quarterly_immortal": [
        ("把原始資料與簡報分開封存，兩者都回到同一來源", "reform", "頁數可以限制，證據本身不能。"),
        ("查誰最先主張資料與簡報不得同一人掌握", "probe", "你找到那條新規真正想遮住的指標。"),
        ("完整分析留在可查附件，會議只展示三個待決異常", "observe", "你保留殺傷力，也不讓大家靠頁數逃避。"),
    ],
    "human_vanish": [
        ("重新定義真正的緊急聯絡條件", "reform", "HR 不再因半小時沒回訊息就派三個人找你。"),
        ("查誰最常濫用『聯絡不上』要求查看員工位置", "probe", "有人把關懷程序當追蹤工具。"),
        ("只保留一名可信任的緊急聯絡人", "observe", "你仍能消失，真正危險時有人找得到。"),
    ],
    "peak_invincible": [
        ("標出被監看的出口，每次隨機改最後一段路", "reform", "對方再也猜不到你的最後五分鐘。"),
        ("讓舊路線保持可見，反查埋伏者從哪拿到動線", "probe", "你找出真正洩漏位置的來源。"),
        ("借真正通勤人流掩護，走公共出口", "observe", "最大掩護仍是普通下班族。"),
    ],
    "evidence_heaven": [
        ("建立不可回寫的可信版本基線", "reform", "假版本再多也改不掉最初那份。"),
        ("比較偽造版本產生時間與帳號", "probe", "造假本身變成新的證據。"),
        ("法務與 IT 各自保存一份摘要雜湊", "observe", "刪掉一處也無法讓歷史消失。"),
    ],
    "legal_fortress": [
        ("逐條標示新版門規改了什麼", "reform", "新增文字必須對舊規則負責。"),
        ("抽查新版條款和實際工時是否一致", "probe", "紙上文明和現場做法差很遠。"),
        ("保留真正改善權利的條款，爭議部分暫緩", "observe", "有用改動沒有一起被丟掉。"),
    ],
    "printer_revelation": [
        ("把每天多印頁面逐張編號掃描", "observe", "零散舊紀錄形成時間線。"),
        ("比對舊版和現行版，看每次被刪的是哪類內容", "probe", "刪除都指向同一個名字。"),
        ("只在手動確認後保存神秘輸出", "reform", "祖師爺能吐真言，但不再滿地亂印。"),
    ],
    "social_nuclear": [
        ("固定最原始證據與時間線，不追每個留言", "reform", "熱搜會換題，原始資料不漂移。"),
        ("比較公司三版公關聲明的刪改差異", "probe", "真正敏感核心從刪除處浮出來。"),
        ("讓法務、HR、行銷分開回答各自部分", "observe", "不能再靠一份模糊聲明互相掩護。"),
    ],
    "door_hell": [
        ("權限改成最小必要範圍，臨時開門自動到期", "reform", "門禁不再靠祖傳權限繼承。"),
        ("比對你開門和追兵被擋的兩次授權來源", "probe", "同一系統承認兩套衝突身分規則。"),
        ("先建緊急撤離白名單", "observe", "資安重構沒有變成消防事故。"),
    ],
    "budget_execution": [
        ("先解凍維持基本運作的必要支出", "reform", "談判壓力保留，無辜的人不用連茶包都自備。"),
        ("逐筆核對突然送來的完整憑證", "probe", "一張建立時間過新的文件露出破綻。"),
        ("把預算恢復條件寫成三項可驗證要求", "observe", "求和不再靠態度。"),
    ],
    "remote_ghost": [
        ("只對真正機密會議要求實體，其餘用工作產出驗證", "reform", "公司沒因怕你一人就把遠端政策倒退十年。"),
        ("查誰最積極要求『展示雙手』", "probe", "他關心的不是人在不在，而是你手上有沒有某件東西。"),
        ("重大決議改成事後具名確認", "observe", "你可以不露臉，不能被冒名做決定。"),
    ],
    "paper_immortal": [
        ("新紙本全部掃描並附原件編號", "reform", "紙張也逃不出版本歷史。"),
        ("比對紙本簽名與舊電子版修訂者", "probe", "你抓到同時碰過兩種版本的人。"),
        ("原件留法務，日常只流通可驗證掃描副本", "observe", "原件安全，工作也不必抱證物跑。"),
    ],
}


def combo_aftermath_choices(combo_key: str) -> List[Dict[str, Any]]:
    specs = COMBO_CHOICES.get(combo_key, [])
    return [
        _choice(label, action, outcome, f"combo_{combo_key}", 1, idx)
        for idx, (label, action, outcome) in enumerate(specs)
    ]
