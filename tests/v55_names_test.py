
from game.npc_cast_v54 import CAST

EXPECTED = {
    "guard": "包全安",
    "rookie": "蔡新仁",
    "manager": "管大業",
    "finance": "錢有數",
    "marketing": "花大餅",
    "it": "程可重",
    "general": "修不停",
    "procurement": "買得到",
    "courier": "宋必達",
    "cafe": "江拿鐵",
    "reporter": "方爆料",
    "consultant": "簡大報",
    "director": "顧全局",
    "d_fin_song_yitang": "宋平帳",
    "d_sales_jiang_yuanchuan": "江成交",
    "d_sp_huo_yian": "霍沒事",
}

assert len(CAST) == 40
assert len({npc["name"] for npc in CAST.values()}) == 40
assert len({npc["short_name"] for npc in CAST.values()}) == 40

for role, name in EXPECTED.items():
    assert CAST[role]["name"] == name

OLD_NAMES = {
    "范德武", "葉小滿", "馬尚峰", "柳真真", "周一鳴",
    "段天河", "何立夏", "唐予樂", "秦望舒", "沈墨",
    "趙明燈", "羅以誠", "謝春風", "江晚亭", "陶之遠",
    "喬安然", "方雨聲", "魏長青", "簡聞道", "顧平生",
    "林霽", "柯以澄", "蘇未央", "邵其安", "賀知微",
    "許書寧", "袁知夏", "宋以棠", "鄭守真", "陸星遙",
    "莫小北", "裴行簡", "顏如意", "陳拾光", "王小雨",
    "江遠川", "鍾雲開", "孫百合", "周不疑", "霍以安",
}
assert not ({npc["name"] for npc in CAST.values()} & OLD_NAMES)

print("V5.5 names ok: 40/40 unique comedic memorable names")
