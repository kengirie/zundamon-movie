"""rostrum 解説の後編（60 秒以下）：答え〜弱点〜まとめ。元の原稿は rostrum/script.py。"""
from rostrum.script import READINGS, SCENES as FULL, TACHIE_CREDIT  # noqa: F401
from zmovie.items import T, Card

OUTPUT_NAME = "rostrum_part2"
_S = {s["name"]: s for s in FULL}

# この動画では SSR の説明シーンが無いので、比較のシーンで正式名を添える
_w = _S["where"]
_first, _items = _w["parts"][0]
WHERE = dict(_w, parts=[(_first, [
    T("普通のSSR[m]（サーバーサイドレンダリング）[/]", y=290, size=38, align="left", x=80), *_items[1:],
])] + _w["parts"][1:])

SCENES = [
    dict(
        name="hook", chip=None, title=None, enter=True,
        parts=[
            ("サーバーサイドのない、サーバーサイドレンダリング、後編。", [
                T("サーバーサイドのない", y=290, size=72, bold=True),
                T("[y]サーバーサイド[/]\n[y]レンダリング[/]", y=410, size=96, bold=True, anim="pop", se="pon"),
                T("[m]後編[/]", y=680, size=60, se=None),
            ]),
            ("HTMLを、どこで作る？", [
                Card(["[y]どこでHTMLを作る？[/]"], y=820, h=150, size=64, anim="pop", se="pon"),
            ]),
        ],
    ),
    dict(_S["answer"], chip=1),
    dict(WHERE, chip=2),
    dict(
        name="rostrum", chip=3, title="rostrumとは？",
        parts=[
            ("これを使ったのが、rostrum。", [
                T("[y]rostrum[/]", y=280, size=140, bold=True, anim="pop", se="pon"),
            ]),
            ("分散型SNSのNostrで、スライドを共有できるのだ。", [
                Card(["Nostrでスライドを共有できる", "[m]Nostr＝運営会社のいない分散型SNS[/]"],
                     y=500, h=210, size=44),
            ]),
        ],
    ),
    dict(_S["weak"], chip=4),
    dict(
        name="summary", chip=None, title="まとめ",
        parts=[
            ("HTMLは、投稿者のブラウザで作る。", [
                T("・HTMLは[y]投稿者のブラウザ[/]で作る", y=290, size=50, align="left", x=90),
            ]),
            ("サーバーは、配るだけなのだ！", [
                T("・サーバーは配るだけ", y=390, size=50, align="left", x=90),
                Card(["GitHub：kengirie/rostrum"], y=520, h=130, size=52, anim="pop", se="pon", jump=True),
            ]),
        ],
    ),
]
