"""rostrum（サーバーサイドのないサーバーサイドレンダリング）解説ショート。

元資料: LT スライド「サーバーサイドのないサーバーサイドレンダリング」（rostrum.pdf、kengirie）
補足  : https://github.com/kengirie/rostrum の README.md と Abstract.md
弱点  : スライドは「弱点あり」とだけ書かれている。中身は作者本人から「NIP-5A の URL がわけのわからない
        文字列になること」。画面の URL は README.md に載っている rostrum 自身の nsite の実物

色分け:
  y = 黄  : 用語・名前（サーバーサイドレンダリング、静的ホスト、rostrum、Nostr）
  c = 水色: リンク・リクエスト・HTML の中身
  p = ピンク: 強調（投稿する人が作る、という工夫）
  g = 緑  : うれしいこと・成功
  r = 赤  : 困ること・弱点
  m = グレー: 補足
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
                T("サーバーサイドの[r]ない[/]", y=290, size=72, bold=True),
            ]),
            ("サーバーサイドレンダリング。", [
                T("[y]サーバーサイド[/]\n[y]レンダリング[/]", y=410, size=96, bold=True, anim="pop", se="pon"),
            ]),
            ("矛盾してるのに、本当に動くのだ。", [
                T("矛盾してる？ でも[g]動く[/]！", y=710, size=60),
            ]),
            ("スライド共有サイト、rostrumの工夫を紹介。", [
                Card(["スライド共有サイト [y]rostrum[/]"], y=850, h=130, size=52),
            ]),
        ],
    ),
    # 1. ふつうの SSR
    dict(
        name="ssr", chip=1, title="ふつうの[y]SSR[/]とは",
        parts=[
            ("まず、普通のサーバーサイドレンダリング。", [
                T("[m]SSR＝サーバーサイドレンダリング[/]", y=280, size=44),
            ]),
            ("見る人がページを頼むと、", [Fig("ssr", stage=1, y=370, h=510)]),
            ("サーバーがHTMLを作って、", [Fig("ssr", stage=2, y=370, h=510)]),
            ("完成品を返す。", [Fig("ssr", stage=3, y=370, h=510, se="pon")]),
            ("見る側は、読むだけでいいのだ。", [
                Card(["見る側は完成品を[g]読むだけ[/]"], y=920, h=130, size=54),
            ]),
        ],
    ),
    # 2. プレビューカード
    dict(
        name="card", chip=2, title="出番は[y]プレビューカード[/]",
        parts=[
            ("活躍するのが、リンクを貼ると出る、", [Fig("preview", stage=1, y=280, h=400)]),
            ("プレビューカード。", [Fig("preview", stage=2, y=280, h=400, se="pon")]),
            ("カードを作るロボット、クローラは、", [
                T("[y]クローラ[/][m]（カード用に読みに来るロボット）[/]", y=700, size=36),
            ]),
            ("ジャバスクリプトを動かさない。", [
                T("・JavaScriptは[r]動かさない[/]", y=770, size=52, align="left", x=100, se="boo"),
            ]),
            ("HTMLのmetaタグを読むだけ。", [
                T("・HTMLの[c]<meta>[/]を読むだけ", y=850, size=52, align="left", x=100),
            ]),
            ("だから、開いた瞬間に完成品が必要なのだ。", [
                Card(["開いた瞬間に[p]完成品[/]が必要"], y=950, h=120, size=54),
            ]),
        ],
    ),
    # 3. 目標
    dict(
        name="goal", chip=3, title="今回の目標",
        parts=[
            ("作りたいのは、スライド共有サイト。", [
                Card(["[y]Speaker Deck[/]みたいな", "スライド共有サイト"], y=290, h=210, size=56),
            ]),
            ("でも、専用サーバーは建てたくない。", [
                T("SSR用サーバーは[r]建てたくない[/]", y=560, size=54),
            ]),
            ("それでも、カードは出したい。", [
                T("でもカードは[g]出したい[/]", y=670, size=54),
            ]),
            ("じゃあ、HTMLはどこで作る？", [
                T("[p]どこで作る？[/]", y=810, size=110, bold=True, anim="pop", se="pon"),
            ]),
        ],
    ),
    # 4. 答え
    dict(
        name="answer", chip=4, title="答え：[p]投稿する人[/]が作る",
        parts=[
            ("答えは、投稿する人のパソコン。", [
                Fig("nossr", stage=1, y=300, h=730, se="pon"),
            ]),
            ("投稿するときに、ブラウザがHTMLを作る。", [Fig("nossr", stage=2, y=300, h=730)]),
            ("それを、置いて配るだけの静的ホストに預ける。", [Fig("nossr", stage=3, y=300, h=730)]),
            ("誰が開いても完成品だから、カードも出るのだ！", [
                Fig("nossr", stage=4, y=300, h=730, se="kiran", jump=True),
            ]),
        ],
    ),
    # 5. 発想の転換
    dict(
        name="shift", chip=5, title="ずらしたのは[p]タイミング[/]",
        parts=[
            ("つまり、作るタイミングを、", [
                T("HTMLを作るのは…", y=300, size=56),
            ]),
            ("見るときから、", [
                Card(["[m]これまで：見るとき（毎回）[/]"], y=410, h=130, size=54),
            ]),
            ("投稿するときに、ずらしたのだ。", [
                T("▼", y=555, size=60, color="p", se=None),
                Card(["[p]rostrum：投稿するとき（1回）[/]"], y=650, h=130, size=54, border="p",
                     anim="pop", se="pon"),
            ]),
            ("スライドは公開後ほぼ変わらないから、相性がいい。", [
                T("スライドは公開後ほぼ変わらない\n→ [g]相性がいい[/]", y=840, size=52),
            ]),
        ],
    ),
    # 6. rostrum
    dict(
        name="rostrum", chip=6, title="できたのが[y]rostrum[/]",
        parts=[
            ("それがrostrum。", [
                T("[y]rostrum[/]", y=280, size=140, bold=True, anim="pop", se="pon"),
            ]),
            ("分散型SNS、Nostrでスライドを共有できる。", [
                Card(["[y]Nostr[/]でスライド共有", "[m]分散型SNSの通信の約束ごと[/]"],
                     y=500, h=210, size=46),
            ]),
            ("PDFを入れると、NIP-5Aという仕様で静的サイトになるのだ。", [
                Card(["PDF → [g]静的サイト[/]として公開", "[m]NIP-5A：Nostrでサイトを公開する仕様[/]"],
                     y=760, h=210, size=42),
            ]),
        ],
    ),
    # 7. 弱点
    dict(
        name="weak", chip=7, title="[r]弱点[/]は URL",
        parts=[
            ("ただし、弱点もある。", []),
            ("URLが、わけのわからない文字列になるのだ。", [
                Card(["[m]https://[/][r]39ohbfiu1ziyvxhwqdkl[/]", "[r]upc0yrc4mcgmjpfe3w6vvz1gp6[/]",
                      "[r]wg7h[/][g]slides[/][m].nwb.tf[/]"], y=290, h=290, size=50, border="r", se="boo"),
            ]),
            ("NIP-5Aの決まりで、投稿者の公開鍵が、", [
                T("[y]NIP-5A[/]のルールでは…", y=630, size=52),
                Card(["[r]長い文字列[/]＝投稿者の[c]公開鍵[/]"], y=730, h=130, size=52),
            ]),
            ("アドレスに入るから。", [
                T("[m]公開鍵＝Nostrでの「自分のID」[/]", y=885, size=44, se=None),
            ]),
            ("人が読める名前は、最後だけなのだ。", [
                T("読める名前は[g]最後だけ[/]", y=980, size=56),
            ]),
        ],
    ),
    # 8. まとめ
    dict(
        name="summary", chip=None, title="まとめ",
        parts=[
            ("まとめ。", []),
            ("HTMLは、投稿する人が先に作る。", [
                T("・HTMLは[p]投稿する人[/]が先に作る", y=290, size=52, align="left", x=100),
            ]),
            ("サーバーは、置いて配るだけ。", [
                T("・サーバーは[y]置いて配るだけ[/]", y=390, size=52, align="left", x=100),
            ]),
            ("それでも、カードは出る。", [
                T("・それでも[g]カードが出る[/]", y=490, size=52, align="left", x=100),
            ]),
            ("コードはGitHubで公開中なのだ！", [
                Card(["[y]GitHub[/] kengirie/rostrum"], y=620, h=130, size=52,
                     anim="pop", se="pon", jump=True),
                T("[m]元資料：LT「サーバーサイドのない[/]\n[m]サーバーサイドレンダリング」（kengirie）[/]", y=790, size=36, se=None),
            ]),
        ],
    ),
]
