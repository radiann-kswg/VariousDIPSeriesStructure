<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# VariousDIPSeriesStructure — 汎用 DIP IC の回路構造

**555 タイマー、SRAM、ダーリントンアレイ、コンパレータ、オペアンプ、RS-232 など、74 系・4000 系に入らない DIP IC が、中でどう組まれているかを読むための資料です。型番から入って、トランジスタの組み方（`families/`）とブロックの組み方（`patterns/`）へたどれます。**

回路図は、メーカーのデータシートの図を目視して KiCad で描き直し、接続をスクリプトで照合しています。論理 IC と同じ構造の説明は写さず、[7400SeriesStructure](https://github.com/radiann-kswg/7400SeriesStructure) を参照します。

![型番から parts/ に入り、トランジスタレベルの families/ とブロックレベルの patterns/ へ分かれる。論理 IC と同じ構造は 7400SeriesStructure、ピン配置と定格は VariousDIPSeriesCollection で読む](docs/design/images/repo_map.png)

*図 1　資料の歩き方。型番から入って、2 つの深さへ進む*

## 何がわかるか

| 知りたいこと | 見る頁 |
| --- | --- |
| ULN2003A が論理信号でリレーを動かせる理由と、兄弟の型番の違い | [ダーリントンアレイ](families/darlington_array/README.md) |
| LM393 の出力にプルアップ抵抗が要る理由 | [コンパレータ](families/bipolar_comparator/README.md) |
| LM358 の出力が接地の近くまで下がり、電源までは上がらない理由 | [オペアンプ](families/bipolar_opamp/README.md) |
| MC1488 に正負の電源が要る理由と、MC1489 が雑音に強い理由 | [RS-232 の送信と受信](families/rs232_bipolar/README.md) |
| 555 が時間を作る仕組み | [555 タイマー](patterns/14_system_controllers_timing/README.md) |
| 62256 が 26 万個のセルから 8 個を選ぶ仕組み | [SRAM の行と列](patterns/12_memory_storage/README.md) |
| 手元の型番から（70 型番） | [`parts/`](parts/README.md) |

ピン配置・真理値表・定格は、[VariousDIPSeriesCollection](https://github.com/radiann-kswg/VariousDIPSeriesCollection) の各型番の頁と、そこにある資料で確かめてください。

## 図の例: 2 つの深さ

トランジスタレベルの例は ULN2003A（ダーリントンアレイ）です。NPN を 2 段重ね、小さな入力電流で大きな電流を引きます（[`families/darlington_array/`](families/darlington_array/README.md)）。

![ULN2003A の 1 回路。入力 IN が R1 を通って Q1 を、Q1 が Q2 を駆動し、2 個のコレクタが OUT につながる。D2 が OUT から COM へ向く](families/darlington_array/svg/uln2003a.svg)

ブロックレベルの例は NE555（タイマー）です。電源を 3 等分した 2 つの電圧とコンデンサの電圧を比べ、結果を 1 ビットのラッチに覚えます（[`patterns/14_system_controllers_timing/`](patterns/14_system_controllers_timing/README.md)）。

![555 タイマーのブロックレベルの図。5 kΩ 3 本の分圧、コンパレータ U1・U2、ゲートで組んだラッチ、放電用の Q1、出力の U4 が左から右へ並ぶ](patterns/14_system_controllers_timing/svg/timer_555.svg)

三角のコンパレータの中は略しています。トランジスタで組んだコンパレータの例は [LM393 の頁](families/bipolar_comparator/README.md)にありますが、555 の中のコンパレータが同じ回路とは限りません。

## 出力の形で、つなぎ方が変わる

![出力の形 3 つ。ULN2003A と LM393 は電流を引くだけなので、負荷やプルアップ抵抗を電源側につなぐ。LM358 は電流を出す側と引く側を持つ。MC1488 は正と負の電源の間で振れる](docs/design/images/output_forms.png)

*図 2　最後の段の形と、出力の電圧が動く範囲*

端子の名前が同じ「OUT」でも、中の出力段が違えば外に付ける部品が変わります。詳しい回路は上の表の各頁にあります。

## まず読む

| 読み始めるところ | 入口 |
| --- | --- |
| 型番から | [`parts/README.md`](parts/README.md) |
| 回路の種類（トランジスタの組み方）から | [`families/README.md`](families/README.md) |
| 機能（ブロックの組み方）から | [`patterns/README.md`](patterns/README.md) |
| 決定事項と残りの範囲を確かめる | [`docs/DECISIONS.md`](docs/DECISIONS.md) |

![回路図の記号と約束 9 つ。記号の名前、読み方、読む順番を 1 枚にまとめた図](docs/design/images/reading_guide.png)

*図 3　回路図の記号と約束*

はじめてなら、次の順に読むと追いやすくなります。

1. 図 3 で記号の読み方を押さえます。ラベルの名前が同じ線は、離れていてもつながっています。
2. [ダーリントンアレイ](families/darlington_array/README.md) で、トランジスタ 2 個の回路を追います。
3. [コンパレータ](families/bipolar_comparator/README.md) と [オペアンプ](families/bipolar_opamp/README.md) を続けて読みます。入力段は同じ形で、出力段が違います。
4. [555 タイマー](patterns/14_system_controllers_timing/README.md) で、コンパレータを部品として使う側を見ます。

### 型番から引く

[型番の索引](parts/README.md)には、VariousDIPSeriesCollection の 61 型番と、そこから MemoryDIPSeriesCollection へ移した記憶器の 9 型番があります。資料で確かめた型番と、機能が近い図を入口として案内するだけの型番は、別の欄に分けています。

![索引の 3 つの行の読み方。「この資料」が埋まっている NE555 は資料で確かめた型番、「入口（未照合）」だけの 6116 は機能が近い図を入口にする、どちらも空の 27C256 は型番のリンク先の資料を読む](docs/design/images/index_marks.png)

*図 4　索引の欄の読み分け*

| 索引の欄 | 型番の数 | 読めること |
| --- | --- | --- |
| 「この資料」がある | 14 | 回路図かブロック図をメーカーの資料で確かめた型番（LM358・LM2904 は下の注を参照）。補足は [62256](parts/62256.md)・[NE555](parts/NE555.md)・[MC1488](parts/MC1488.md)・[MC1489](parts/MC1489.md)・[LM358](parts/LM358.md)・[LM393](parts/LM393.md)・[ULN2003A](parts/ULN2003A.md) の 7 頁に、兄弟の型番をまとめてある |
| 「入口（未照合）」だけがある | 11 | 機能が近い型番の図。仕組みを読む手がかりで、中の回路が同じことは **未照合** |
| どちらも空 | 45 | 型番のリンク先の Collection の頁から資料をたどる。うち 7 型番は、Collection にも機能の記載がない |

LM358・LM2904 の図は、B の付く型番（LM358B・LM2904B）の資料によるものです。B の付かない型番の回路が同じかどうかは未照合です。

## いまの状態

最初の版です。`families/` に 5 図、`patterns/` に 2 図があり、すべて `scripts/verify_logic.py` の照合を通っています。

- アナログの図は接続だけを照合していて、増幅度や速さなどの特性は模擬していません。
- 555 のラッチは、資料のブロック図の箱を、動作表に合うよう独自にゲートへ展開したものです。SRAM は、2 行 2 列に縮めた図です。
- 残りの範囲は [`docs/DECISIONS.md`](docs/DECISIONS.md#残りの範囲) にあります。

## 詳しく

見出しを開くと、その項目の説明が出ます。

<details>
<summary><b>構成</b>　ディレクトリごとの内容</summary>

| ディレクトリ | 中身 |
| --- | --- |
| [`families/`](families/README.md) | 回路の種類別の物理構造（トランジスタレベル）。`README.md`・`*.kicad_sch`・`svg/` |
| [`patterns/`](patterns/README.md) | 構造の型（ブロック・ゲートレベル）。番号は Collection の分類番号と共通 |
| [`parts/`](parts/README.md) | 型番別の補足と索引 |
| [`lib/`](lib/) | KiCad 標準に無いシンボル（トランジスタ、電流源、コンパレータ、ゲート、ラッチなど） |
| [`scripts/`](scripts/) | `gen_lib.py`（シンボルを生成）、`figures_bjt.py`・`figures_gates.py`（図の定義）、`gen_sch.py`（`.kicad_sch` を生成）、`export_svg.py`（`svg/` を書き出し）、`verify_logic.py`（照合） |
| [`docs/DECISIONS.md`](docs/DECISIONS.md) | 決定事項、残りの範囲、進み具合 |
| [`docs/design/images/`](docs/design/images/README.md) | この README の図 1〜図 5。Claude Design で作図した概要の図で、回路の図ではない |

</details>

<details>
<summary><b>現在の内容</b>　図と、そこで見られること</summary>

物理構造（`families/`）:

| 図 | 種類 | 見どころ |
| --- | --- | --- |
| [ULN2003A](families/darlington_array/README.md) | ダーリントンアレイ | 兄弟の型番は、入力の部分だけが違う |
| [LM393](families/bipolar_comparator/README.md) | コンパレータ | 接地付近の電圧を比べ、オープンコレクタで出す |
| [LM358B](families/bipolar_opamp/README.md) | オペアンプ | LM393 と同じ形の入力段に、位相補償と出力段を足す |
| [MC1488](families/rs232_bipolar/README.md#mc1488送信4-回路のうち-1-回路) | RS-232 の送信 | 接地基準の信号を、正負に振れる電圧に変える |
| [MC1489](families/rs232_bipolar/README.md#mc1489受信4-回路のうち-1-回路) | RS-232 の受信 | ヒステリシスで、線の雑音による出力のばたつきを防ぐ |

構造の型（`patterns/`）:

| 図 | 分類 | 見どころ |
| --- | --- | --- |
| [SRAM の行と列](patterns/12_memory_storage/README.md) | 12 メモリ | 番地を行と列の 2 段で選び、同じ端子で読み書きする |
| [555 タイマー](patterns/14_system_controllers_timing/README.md) | 14 タイマー | 電源の 1/3 と 2/3 を境に、出力を切り替える |

ラッチ・デコーダなど、論理 IC と共通の型は [7400SeriesStructure の `patterns/`](https://github.com/radiann-kswg/7400SeriesStructure/blob/main/patterns/README.md) にあります。

</details>

<details>
<summary><b>図の再生成と照合</b>　図の定義から回路図と SVG を作り、機械で確かめる</summary>

![図の作り方。scripts/ の図の定義と lib/ のシンボルから gen_sch.py が .kicad_sch を作り、export_svg.py が SVG に書き出す。verify_logic.py は、KiCad が読み取った接続を照合表と比べ、ブロックの図を模擬し、ERC をかける](docs/design/images/figure_pipeline.png)

*図 5　図の作り方と照合の流れ*

リポジトリ直下で次の順に実行し、`verify_logic.py` が 0 failure になることを確かめます。

```
python scripts/gen_lib.py               # lib/structures.kicad_sym（シンボルを足したときだけ）
python scripts/gen_sch.py               # 図の定義 → .kicad_sch（全部）
python scripts/export_svg.py            # .kicad_sch → svg/（全部）
python scripts/verify_logic.py          # 接続・動作の照合と ERC（全部）
```

- `families/` の図は、素子の接続を、原図から書いた照合表と比べます。特性は模擬しません。
- `patterns/` の図は、動作を模擬し、期待値と比べます。
- どの図も、最後に ERC をかけます。

KiCad 10 の `kicad-cli` と、KiCad 同梱の `Device`・`power` シンボルライブラリを使います（場所は `$KICAD_CLI`・`$KICAD_SYMBOL_DIR` で指定可）。詳しい規則は [`AGENTS.md`](AGENTS.md) にあります。

</details>

<details>
<summary><b>出典について</b>　図は描き直したもので、転載ではない</summary>

回路図は、メーカーのデータシートを目視して **描き直した** もので、転載ではありません。

- 各頁の「出典」に、メーカー・資料番号・版・頁・確かめた日・PDF の SHA-256 を書いています。
- 抵抗値などの値は、原図に書かれているものだけを入れています。部品の番号を独自に振った図は、そのことを書いています。
- データシートの回路図は説明用の簡略図で、実際のチップの全回路とは限りません。
- 図から読み取った推定と、確かめていない「未照合」は、本文で分けて書いています。

</details>

<details>
<summary><b>ほかの資料との関係</b>　型番の資料と、ほかのシリーズの構造</summary>

- [VariousDIPSeriesCollection](https://github.com/radiann-kswg/VariousDIPSeriesCollection) … 型番の資料。このリポジトリを `structures/` のサブモジュールとして持ちます。
- [MCPAndAnalogDIPSeriesStructure](https://github.com/radiann-kswg/MCPAndAnalogDIPSeriesStructure) … アナログ信号用 DIP IC の構造。`seriesMCPAndAnalog/` のサブモジュールです。
- [MemoryDIPSeriesStructure](https://github.com/radiann-kswg/MemoryDIPSeriesStructure) … 記憶器 DIP IC の構造。`seriesMemory/` のサブモジュールです。
- [7400SeriesStructure](https://github.com/radiann-kswg/7400SeriesStructure) … 74 系の構造。ラッチやデコーダなどの一般論はこちらです。
- [4000SeriesStructure](https://github.com/radiann-kswg/4000SeriesStructure) … CMOS 4000 シリーズの構造。
- [K155SeriesStructure](https://github.com/radiann-kswg/K155SeriesStructure) … キリル型番 TTL の構造。

</details>

## ライセンス

- 本体（文書・KiCad ファイル・SVG・スクリプト）: [MIT License](LICENSE)
- `SOUL.md`（会話用のキャラクター設定）: MIT License の対象に含まず、CC BY-NC 4.0。条件は [`ROLEPLAY-LICENSE.md`](ROLEPLAY-LICENSE.md)
- `lib/structures.kicad_sym` のシンボル: 自作で、KiCad 標準ライブラリから派生していません
- 図に埋め込まれる KiCad 標準ライブラリ（`Device`・`power`）のシンボル: ライブラリは CC BY-SA 4.0 ですが、設計物と生成ファイルに同ライセンスの第 3 条を適用しない例外が付いているので、図は MIT License のまま配布できます（[KiCad ライブラリのライセンス](https://www.kicad.org/libraries/license/)）
- 概要の図の書体（マルミーニャ・でんきチップ・ヘッドアップデイジー）: SIL OFL 1.1。画像に描いただけで、フォントのファイルは含みません

ラストラステクニカ・インストゥルメントのロゴ（[`docs/brand/`](docs/brand/README.md)）はこのリポジトリの MIT License の対象に含まず、[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) で提供します。
