# Nostr の成り立ち：事実確認表

調査日：2026-12-15。ページを実際に取得して読めたものだけを「確認済み」とする。
区分：**確認済み**＝一次情報または報道を直接読んだ／**要注意**＝出典間で食い違いあり／**未確認**＝裏が取れていない（台本には入れない。入れる場合は「〜とされる」）。

## A. Nostr の誕生

| # | 主張 | 日付 | 区分 | 出典 |
|---|------|------|------|------|
| A1 | 公式リポジトリ nostr-protocol/nostr の最古のコミットは「basic server relay code.」（リレーの基本コード） | 2020-11-07 | 確認済み | https://github.com/nostr-protocol/nostr/commits/master （ページ送りで最古まで確認） |
| A2 | 2020-11-09 に「a readme explaining the idea.」（考え方を説明する README） | 2020-11-09 | 確認済み | 同上 |
| A3 | 2020-11-16 に NIP-01 として基本プロトコルの説明を追加、同日「rename to nostr」で名前を nostr にした | 2020-11-16 | 確認済み | 同上 |
| A4 | README の見出しは "Nostr - Notes and Other Stuff Transmitted by Relays"。ライセンスは Public domain（著作権を主張しない） | 現行版 | 確認済み | https://github.com/nostr-protocol/nostr |
| A5 | README は、最初のアイデアの説明が fiatjaf.com/nostr.html にあると書いている | 現行版 | 確認済み | 同上 |
| A6 | 作者は fiatjaf（ブラジルの開発者とされる仮名） | - | 要注意：Wikipedia の記述。本名は台本で扱わない | https://en.wikipedia.org/wiki/Nostr |
| A7 | Wikipedia の infobox は「2020年3月」、別サイトは 2019 年開発開始説。最古コミット（A1）と合わない | - | 要注意：台本は A1 の「2020年11月」を使う | https://en.wikipedia.org/wiki/Nostr |
| A8 | fiatjaf 本人が「なぜ作ったか」を書いた文章 | - | **未確認（追加調査でも取れず）**。nostr.html は引用文のみ、2020-11-14 のチャット記録は魚拓ラッパーも元URLも本文が読めなかった。README から確認できた動機は次の3点：中央サーバーに頼らない／検閲に強い（"censorship-resistant"）／暗号鍵と署名で改ざんできない。README に Mastodon・SSB への言及はない | https://github.com/nostr-protocol/nostr |
| A9 | 「Twitter のモデレーション（投稿の管理）への不満への応答として書かれた」 | - | 要注意：Wikipedia のみ。当事者の発言では未確認。台本では「とされる」 | https://en.wikipedia.org/wiki/Nostr |
| A10 | NIP は "Nostr Implementation Possibilities"（Nostr 実装の可能性）の略 | 現行版 | 確認済み | https://github.com/nostr-protocol/nips |
| A11 | nips リポジトリの NIP は現在 約97件（筆者の数え。欠番あり）。NIP-04 など一部は非推奨扱い | 2026-12 | 確認済み（件数は概数） | 同上 |
| A12 | NIP を専用リポジトリへ分離したのは 2022-05-01 のコミット | 2022-05-01 | 確認済み | https://github.com/nostr-protocol/nostr/commits/master |
| A13 | nips リポジトリ自体の最初のコミット日 | - | **未確認** | - |

## B. 仕組み（NIP-01 現行版）

| # | 主張 | 区分 | 出典 |
|---|------|------|------|
| B1 | 各ユーザーは鍵ペア（公開鍵と秘密鍵）を持つ。署名は secp256k1 曲線上の Schnorr 署名（BIP-340）。※ビットコインと同じ種類の署名方式 | 確認済み | https://github.com/nostr-protocol/nips/blob/master/01.md |
| B2 | イベントは id, pubkey, created_at, kind, tags, content, sig の7項目。id は内容の sha256（ハッシュ値＝内容から作る指紋）、sig は id への署名 | 確認済み | 同上 |
| B3 | kind（イベントの種類を表す番号）は 0〜65535。kind 0 はプロフィール、kind 1 はテキストノート | 確認済み | 同上 |
| B4 | クライアントは WebSocket（常時つなぎっぱなしにする通信方式）でリレーにつなぐ。送信は EVENT / REQ / CLOSE、受信は EVENT / OK / EOSE / CLOSED / NOTICE | 確認済み | 同上 |
| B5 | 読んだのは 2026 年現在の版で、2020 年当時の原文ではない。「最初の仕様はこうだった」と言う場合は A3 の日付までに留める | 注意 | 同上 |

## C. 先行する試み

| # | 主張 | 日付 | 区分 | 出典 |
|---|------|------|------|------|
| C1 | Secure Scuttlebutt（SSB）は Dominic Tarr が作成。初回リリースは 2014-05-11 | 2014 | 確認済み（Wikipedia） | https://en.wikipedia.org/wiki/Secure_Scuttlebutt |
| C2 | Tarr は不安定なネット環境のヨットで暮らしており、オフラインでも使える暗号化 SNS に関心を持った | - | 確認済み（Wikipedia 本文） | 同上 |
| C3 | SSB は、フォローした相手からだけメッセージを受け取る。そのためネットワークは招待制に近い | - | 確認済み | 同上 |
| C4 | SSB の利用者は推定約3万人（Forbes を引用） | - | 要注意：時点不明。数字は使わないか「約3万人とされる」 | 同上 |
| C5 | Mastodon は Eugen Rochko が作り、初回リリースは 2016-03-16、同年10月に Hacker News で公開 | 2016 | 確認済み（Wikipedia） | https://en.wikipedia.org/wiki/Mastodon_(social_network) |
| C6 | Mastodon は独立運営のサーバーが ActivityPub（サーバー同士の通信規格）でつながる連合型。各サーバーが独自のルールを決められ、管理者は登録ユーザーの非公開情報にアクセスできる | - | 確認済み | 同上 |
| C7 | Twitter 買収完了後の 2022-10-28 に新規ユーザー約7万人、11月3日時点で活動ユーザー約66.5万人 | 2022 | 要注意：要約由来。台本では使わないか「大きく増えた」に留める | 同上 |
| C8 | Bluesky：Jack Dorsey が 2019-12-11 に Twitter が小さな独立チームに資金を出すと発表 | 2019-12-11 | 確認済み（Wikipedia の埋め込み投稿の日付） | https://en.wikipedia.org/wiki/Bluesky |
| C9 | Bluesky は 2021年に独立会社化。AT Protocol を参照実装として開発。2023-02-17 に iOS で招待制ベータ、2024-02-06 に一般公開 | 2021〜2024 | 確認済み（Wikipedia） | 同上 |
| C10 | Bluesky 登録者：2024-09 に1,000万人、2024-11-19 に2,000万人超、2025-01 末に3,000万人 | 2024〜2025 | 確認済み（Wikipedia） | 同上 |
| C11 | Matrix など他のプロトコルとの比較 | - | **未確認**（調べていない。台本に入れない） | - |

## D. 転機：資金とクライアント

| # | 主張 | 日付 | 区分 | 出典 |
|---|------|------|------|------|
| D1 | Jack Dorsey が fiatjaf に約14 BTC（約24.5万ドル）を送ったと報じられた。14.17171699 BTC・約25万ドルとする記事もある | 報道 2022-12-15 | 確認済み（金額は「約」） | https://www.coindesk.com/tech/2022/12/15/jack-dorsey-gives-decentralized-social-network-nostr-14-btc-in-funding / https://www.nobsbitcoin.com/jack-dorsey-provides-14-bitcoin-grant/ |
| D2 | 送金の正確な日。CoinDesk は「Dorsey が返信してから約24時間後」とだけ書く | - | **未確認**（「2022年12月中旬」と言う） | 同上 |
| D3 | fiatjaf と jb55 は、助成金を報奨金やマイルストーン（達成目標）で配る計画。fiatjaf は「最初に資金の半分を DFND（Damus Foundation for Nostr Development）へ送った」と投稿（2022-12-17） | 2022-12 | 確認済み（記事に埋め込まれた投稿） | https://www.nobsbitcoin.com/jack-dorsey-provides-14-bitcoin-grant/ |
| D4 | OpenSats（オープンソース開発を支援する非営利団体）が、Dorsey の #startsmall から1,000万ドルの寄付を受領。うち500万ドルは Nostr のエコシステム向け | 2023-05-04 | 確認済み | https://opensats.org/blog/opensats-receives-additional-funding-of-dollar10m-from-startsmall / https://bitcoinmagazine.com/business/opensats-receives-10-million-from-jack-dorseys-startsmall-initiative |
| D5 | Wikipedia は「2025年に1,000万ドルの現金寄付」（TechCrunch 2025-07-17）と書く。D4 の2023年とは別件の可能性があるが、原文は未読 | 2025 | **未確認** | https://en.wikipedia.org/wiki/Nostr |
| D6 | Damus（iOS 用クライアント）の開発者は William Casarin（jb55） | - | 確認済み | https://techcrunch.com/2023/02/01/damus-another-decentralized-social-networking-app-arrives-to-take-on-twitter/ |
| D7 | Damus が App Store の審査を通過：Dorsey が 2023-01-31 に「オープンプロトコルの節目」と投稿。TechCrunch は 2023-02-01 付で「昨日承認された」と報じる | 2023-01-31〜02-01 | 確認済み | 同上 / https://9to5mac.com/2023/02/01/nostr-iphone-app-damus/ |
| D8 | 日本の報道は「2023年1月に App Store に登場」と書く（D7 と1日前後ずれる） | - | 要注意：台本は「2023年の1月末から2月初め」 | https://internet.watch.impress.co.jp/docs/yajiuma/1508857.html |
| D9 | 承認の約2日後に、中国の最高インターネット監督当局の要請で中国の App Store から削除。審査通知の理由は「中国で違法なコンテンツを含む」 | 2023-02-02 付報道 | 確認済み（正確な削除日は**未確認**） | https://techcrunch.com/2023/02/02/damus-pulled-from-apples-app-store-in-china-after-two-days/ |
| D10 | Damus の TestFlight（Apple のベータ配布）での初公開日 | - | **未確認**。App Store 公開前から TestFlight で使えたとは書かれている（9to5Mac） | https://9to5mac.com/2023/02/01/nostr-iphone-app-damus/ |
| D11 | 2023年6月、Apple は個別の投稿への Zap（ビットコインの投げ銭）を「デジタルコンテンツの販売」とみなし、アプリ内課金を求めた。Damus は投稿の Zap ボタンを外し、プロフィールへの Zap だけ残す形で対応 | 2023-06-13〜15 | 確認済み | https://9to5mac.com/2023/06/14/apple-damus-app-store-bitcoin/ / https://internet.watch.impress.co.jp/docs/yajiuma/1508857.html |
| D12 | Decrypt の記事は同件を「削除される見込み」と伝え、9to5Mac の「合意」と食い違う。時系列は未整理 | 2023-06 | **要注意**：台本は「修正して残った」とする場合、9to5Mac と Impress の2件を根拠にする。最終結末を断言しない | https://decrypt.co/146278/damus-to-be-booted-from-apples-app-store-jack-dorsey-responds |
| D13 | Zap の仕様は NIP-57。kind 9734＝Zap の請求リクエスト（リレーには出さない）、kind 9735＝支払い済みの受領証（リレーに公開）。受領証は支払いの証明ではないと仕様に明記 | 現行版 | 確認済み | https://github.com/nostr-protocol/nips/blob/master/57.md |
| D14 | 利用者数「2023年5月時点でネットワーク全体で1,800万人超」（Forbes を引用） | 2023-05 | 要注意：数え方が不明（鍵の数と思われる）。「1,800万の鍵が作られたと報じられた」程度に留める | https://en.wikipedia.org/wiki/Nostr |
| D15 | 主なクライアント：Damus（iOS）、Primal（iOS）、Amethyst（Android）、Coracle（Web） | - | 確認済み（Wikipedia）。Snort は未確認 | https://en.wikipedia.org/wiki/Nostr |

## E. 現在地と課題

| # | 主張 | 区分 | 出典 |
|---|------|------|------|
| E1 | スパム：Wikipedia は「放置するとスパムが広まりやすい」と記す。ただし Nostr 自体のスパム騒動の報道は取得できていない | **未確認**（個別の事件は台本に入れない） | https://en.wikipedia.org/wiki/Nostr |
| E2 | スパム対策の NIP：NIP-13（Proof of Work＝投稿に計算作業を課す）、NIP-42（リレーへの認証。有料化や許可制に使う）。どちらも draft（草案）・optional（任意） | 確認済み | https://github.com/nostr-protocol/nips/blob/master/13.md / https://github.com/nostr-protocol/nips/blob/master/42.md |
| E3 | 有料リレーの例：nostr.wine は一回払いの入会費 18,888 sats（サトシ＝ビットコインの最小単位）。支払いはライトニングなど | 確認済み（運営者の自己申告） | https://nostr.wine/ |
| E4 | リレー運営コストの実態（費用額、赤字など） | **未確認** | - |
| E5 | 秘密鍵の保護：NIP-49（パスワードで暗号化）、NIP-46（別の場所で署名する）、NIP-07（ブラウザ拡張で署名） | 確認済み（仕様の存在） | https://github.com/nostr-protocol/nips/blob/master/49.md / 46.md / 07.md |
| E6 | 「秘密鍵を失うとアカウントを復旧できない」という公式の記述 | **未確認**（仕組み上そうなるという説明はできるが、出典なし。「仕組み上、鍵が唯一の証明」という説明に留める） | - |
| E7 | 現在の利用者数の客観統計（nostr.band） | **未確認**（サイトが503で取得不能） | - |
| E8 | 日本での広がり | **未確認**（Impress は審査問題と「リレー型BBSが相次ぎ登場」の見出しのみ確認、本文未読：https://internet.watch.impress.co.jp/docs/yajiuma/1477461.html） | - |

## F. プロローグ用（プラットフォームの停止）

| # | 主張 | 区分 | 出典 |
|---|------|------|------|
| F1 | 2021年1月の Twitter によるトランプ氏のアカウント恒久停止 | **未確認**（Reuters の取得に失敗。BBC・AP も未取得） | - |
| F2 | 2022年10月27日の Musk 氏による Twitter 買収完了 | 要注意：Wikipedia 要約のみ。報道で裏付け未了 | https://en.wikipedia.org/wiki/Mastodon_(social_network) |

## 「未確認」の埋め方（案）

- 第1章は特定の人物・事件を出さず、「サービスの運営会社がアカウントを止めたり消したりできる」という一般的な説明にすれば、F1 なしで成立する。
- A8（fiatjaf 本人の動機）は、nostr-origins ページか fiatjaf の投稿を追加で読んで埋めたい。取れなければ「README が示す設計の考え方」として語る。
- D2・D9 は日付を断言せず「2022年12月中旬」「承認の2日後」と書く。
- E1・E4・E6・E7 は、追加調査で埋まらなければ第6章を「仕組み上の課題」（鍵・リレー・使いやすさ）として説明し、数字や事件を出さない。
