"""rostrum 解説の 60 秒以下まとめ版。元の原稿と色分けは rostrum/script.py を参照。"""
from rostrum.script import READINGS, SCENES as FULL, TACHIE_CREDIT  # noqa: F401
from zmovie.items import T, Card, Fig

OUTPUT_NAME = "rostrum_60s"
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
            ("サーバーサイドのない、", [
                T("サーバーサイドのない", y=290, size=72, bold=True),
            ]),
            ("サーバーサイドレンダリング。", [
                T("[y]サーバーサイド[/]\n[y]レンダリング[/]", y=410, size=96, bold=True, anim="pop", se="pon"),
            ]),
            ("スライド共有サイト、rostrumの仕組みなのだ。", [
                Card(["スライド共有サイト rostrum"], y=740, h=130, size=52),
            ]),
        ],
    ),
    dict(
        name="need", chip=1, title="カードを出したい",
        parts=[
            ("SNSにリンクを貼ると出る、", [Fig("preview", stage=1, y=280, h=400)]),
            ("プレビューカード。", [Fig("preview", stage=2, y=280, h=400, se="pon")]),
            ("これを出すには、完成したHTMLが必要。", [
                Card(["[y]完成したHTML[/]が必要"], y=720, h=130, size=54),
            ]),
            ("でも、HTMLを作るサーバーは用意したくない。", [
                T("でも、HTMLを作るサーバーは\n用意したくない", y=890, size=54),
            ]),
        ],
    ),
    dict(_S["answer"], chip=2),
    dict(WHERE, chip=3),
    dict(
        name="weak", chip=4, title="弱点はURL",
        parts=[
            ("弱点は、URLが長くて読みにくいこと。", [
                T("[m]例：rostrum自身のURL[/]", y=275, size=38, se=None),
                Card(["[m]https://[/][r]39ohbfiu1ziyvxhwqdkl[/]", "[r]upc0yrc4mcgmjpfe3w6vvz1gp6[/]",
                      "[r]wg7h[/]slides[m].nwb.tf[/]"], y=340, h=270, size=50, se="boo"),
            ]),
            ("先頭に、50文字の公開鍵が入るのだ。", [
                Card(["[r]先頭の50文字[/]＝公開した人の公開鍵", "[m]公開鍵＝分散型SNS「Nostr」でのID[/]"],
                     y=660, h=200, size=44),
            ]),
        ],
    ),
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
