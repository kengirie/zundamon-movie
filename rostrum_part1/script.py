"""rostrum 解説の前編（60 秒以下）：SSR とは何か〜どこで HTML を作る？ 元の原稿は rostrum/script.py。"""
from rostrum.script import READINGS, SCENES as FULL, TACHIE_CREDIT  # noqa: F401
from zmovie.items import T, Card

OUTPUT_NAME = "rostrum_part1"
_S = {s["name"]: s for s in FULL}

_hook = _S["hook"]
_goal = _S["goal"]

SCENES = [
    dict(_hook, parts=_hook["parts"][:-1] + [
        ("スライド共有サイト、rostrumの仕組みを紹介するのだ。", [
            Card(["スライド共有サイト rostrum", "[m]前編[/]"], y=850, h=200, size=52),
        ]),
    ]),
    _S["ssr"],
    _S["card"],
    dict(_goal, parts=_goal["parts"] + [
        ("答えは、後編で紹介するのだ！", [
            T("答えは後編で", y=990, size=56, se="pon", jump=False),
        ]),
    ]),
]
