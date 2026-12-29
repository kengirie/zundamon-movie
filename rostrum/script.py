"""rostrum（サーバーサイドのないサーバーサイドレンダリング）解説ショート。

元資料: LT スライド「サーバーサイドのないサーバーサイドレンダリング」（rostrum.pdf、kengirie）
補足  : https://github.com/kengirie/rostrum の README.md と Abstract.md
弱点  : スライドは「弱点あり」とだけ書かれている。中身は作者本人から「NIP-5A の URL」。URL の形式は仕様書
        https://github.com/nostr-protocol/nips/blob/master/5A.md の Named Sites / Address Formats による。
        画面の URL は README.md に載っている rostrum 自身の nsite の実物

色分け（色数をしぼる）:
  w = 白  : 基本
  y = 黄  : いちばん伝えたいところ
  m = グレー: 補足
  r = 赤  : 弱点のシーンだけで使う
"""
from zmovie.items import T, Card, Fig

OUTPUT_NAME = "rostrum_shorts"
TACHIE_CREDIT = "立ち絵：坂本アヒル様"

READINGS = {
    "rostrum": "ロストラム",
    "NIP-5A": "ニップごエー",
    "Nostr": "のすたー",
    "metaタグ": "メタタグ",
    "GitHub": "ぎっとはぶ",
}

SCENES = [
    # 0. つかみ
    dict(
        name="hook", chip=None, title=None, enter=True,
        parts=[
            ("サーバーサイドのない、", [
                T("サーバーサイドのない", y=290, size=72, bold=True),
            ]),
            ("サーバーサイドレンダリング。", [
                T("[y]サーバーサイド[/]\n[y]レンダリング[/]", y=410, size=96, bold=True, anim="pop", se="pon"),
            ]),
            ("矛盾しているけど、ちゃんと動くのだ。", [
                T("矛盾しているけど、ちゃんと動く", y=710, size=54),
            ]),
            ("スライド共有サイト、rostrumの仕組みを紹介するのだ。", [
                Card(["スライド共有サイト rostrum"], y=850, h=130, size=52),
            ]),
        ],
    ),
    # 1. ふつうの SSR
    dict(
        name="ssr", chip=1, title="[y]SSR[/]とは？",
        parts=[
            ("まず、サーバーサイドレンダリングの仕組み。", [
                T("[m]SSR＝サーバーサイドレンダリング[/]", y=280, size=44),
            ]),
            ("ページを開くと、サーバーにリクエストが届く。", [Fig("ssr", stage=1, y=370, h=510)]),
            ("サーバーはHTMLを作って、", [Fig("ssr", stage=2, y=370, h=510)]),
            ("ブラウザに返す。", [Fig("ssr", stage=3, y=370, h=510, se="pon")]),
            ("HTMLを作るのは、サーバーなのだ。", [
                Card(["HTMLを作るのは[y]サーバー[/]"], y=920, h=130, size=54),
            ]),
        ],
    ),
    # 2. プレビューカード
    dict(
        name="card", chip=2, title="SSRが役立つ場面",
        parts=[
            ("SNSにリンクを貼ると、", [Fig("preview", stage=1, y=280, h=400)]),
            ("プレビューカードが出ることがある。", [Fig("preview", stage=2, y=280, h=400, se="pon")]),
            ("カードを作るのは、クローラ。", [
                T("クローラ[m]＝カードを作るロボット[/]", y=700, size=44),
            ]),
            ("ジャバスクリプトは動かさず、", [
                T("・JavaScriptは動かさない", y=780, size=50, align="left", x=100),
            ]),
            ("HTMLに書かれた情報を読むだけ。", [
                T("・HTMLの情報を読むだけ", y=855, size=50, align="left", x=100),
            ]),
            ("だから、最初から完成したHTMLが必要なのだ。", [
                Card(["[y]完成したHTML[/]が必要"], y=950, h=120, size=54),
            ]),
        ],
    ),
    # 3. 目標
    dict(
        name="goal", chip=3, title="作りたいもの",
        parts=[
            ("作りたいのは、スライド共有サイト。", [
                Card(["Speaker Deckのような", "スライド共有サイト"], y=290, h=210, size=56),
            ]),
            ("リンクを貼ったら、カードも出したい。", [
                T("プレビューカードを出したい", y=560, size=54),
            ]),
            ("でも、HTMLを作るサーバーは用意したくない。", [
                T("でも、SSR用サーバーは\n用意したくない", y=660, size=54),
            ]),
            ("じゃあ、どこでHTMLを作る？", [
                T("[y]どこでHTMLを作る？[/]", y=860, size=76, bold=True, anim="pop", se="pon"),
            ]),
        ],
    ),
    # 4. 答え
    dict(
        name="answer", chip=4, title="[y]投稿者のブラウザ[/]で作る",
        parts=[
            ("答えは、スライドを投稿する人のブラウザ。", [
                Fig("nossr", stage=1, y=300, h=730, se="pon"),
            ]),
            ("投稿するときに、ブラウザがHTMLを作る。", [Fig("nossr", stage=2, y=300, h=730)]),
            ("それを、ファイルを配るだけの静的ホストに置く。", [Fig("nossr", stage=3, y=300, h=730)]),
            ("リンクを開くと完成したHTMLが届くから、カードも出るのだ！", [
                Fig("nossr", stage=4, y=300, h=730, se="kiran", jump=True),
            ]),
        ],
    ),
    # 5. どこで・いつ作るかの比較
    dict(
        name="where", chip=5, title="HTMLを作る場所の違い",
        parts=[
            ("普通のSSRでは、サーバーがHTMLを作る。", [
                T("普通のSSR", y=280, size=50, align="left", x=80),
                Card(["作る場所：サーバー", "[m]ページが開かれるたびに作る[/]"], y=360, h=220, size=54, se=None),
            ]),
            ("rostrumでは、投稿者のブラウザがHTMLを作る。", [
                T("rostrum", y=630, size=50, align="left", x=80),
                Card(["作る場所：[y]投稿者のブラウザ[/]", "[m]投稿するときに1回だけ作る[/]"], y=710, h=220, size=54,
                     border="y", anim="pop", se="pon"),
            ]),
            ("だから、サーバーは配るだけでいいのだ。", [
                T("サーバーはHTMLを配るだけ", y=980, size=54),
            ]),
        ],
    ),
    # 6. rostrum
    dict(
        name="rostrum", chip=6, title="rostrumとは？",
        parts=[
            ("この仕組みを使ったのが、rostrum。", [
                T("[y]rostrum[/]", y=280, size=140, bold=True, anim="pop", se="pon"),
            ]),
            ("分散型SNSのNostrで、スライドを共有できる。", [
                Card(["Nostrでスライドを共有できる", "[m]Nostr＝運営会社のいない分散型SNS[/]"],
                     y=500, h=210, size=44),
            ]),
            ("PDFを投稿すると、スライドのページが公開されるのだ。", [
                Card(["PDFを投稿するだけで", "スライドのページを公開"], y=760, h=210, size=50),
            ]),
        ],
    ),
    # 7. 弱点（NIP-5A の named site の URL 形式: <pubkeyB36 50文字><dTag 1〜13文字>.<ホスト>）
    dict(
        name="weak", chip=7, title="弱点はURL",
        parts=[
            ("弱点は、URLが長くて読みにくいこと。", [
                T("[m]例：rostrum自身のURL[/]", y=265, size=38, se=None),
                Card(["[m]https://[/][r]39ohbfiu1ziyvxhwqdkl[/]", "[r]upc0yrc4mcgmjpfe3w6vvz1gp6[/]",
                      "[r]wg7h[/]slides[m].nwb.tf[/]"], y=325, h=235, size=50, se="boo"),
            ]),
            ("NIP-5Aの形式では、先頭の50文字が、公開した人の公開鍵。", [
                T("NIP-5A[m]＝Nostrでサイトを公開する仕様[/]", y=570, size=38, se=None),
                Card(["[r]先頭の50文字[/]＝公開した人の公開鍵", "[m]公開鍵＝NostrでのID[/]"], y=635, h=165, size=46),
            ]),
            ("そのうしろに付ける名前は、13文字まで。", [
                Card(["うしろの名前は13文字まで", "[m]英小文字・数字・ハイフンだけ[/]"], y=820, h=165, size=46),
            ]),
            ("しかも、日本語は使えないのだ。", [
                T("日本語の名前は付けられない", y=1015, size=50),
            ]),
        ],
    ),
    # 8. まとめ
    dict(
        name="summary", chip=None, title="まとめ",
        parts=[
            ("まとめ。", []),
            ("HTMLは、投稿者のブラウザで作る。", [
                T("・HTMLは[y]投稿者のブラウザ[/]で作る", y=290, size=50, align="left", x=90),
            ]),
            ("サーバーは、それを配るだけ。", [
                T("・サーバーは配るだけ", y=390, size=50, align="left", x=90),
            ]),
            ("だから、専用サーバーなしでカードが出る。", [
                T("・SSR用サーバーなしでカードが出る", y=490, size=50, align="left", x=90),
            ]),
            ("ソースコードは、GitHubで公開中なのだ！", [
                Card(["GitHub：kengirie/rostrum"], y=620, h=130, size=52,
                     anim="pop", se="pon", jump=True),
                T("[m]元資料：LT「サーバーサイドのない[/]\n[m]サーバーサイドレンダリング」（kengirie）[/]", y=790, size=36, se=None),
            ]),
        ],
    ),
]
