<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# VariousDIPSeriesStructure — 汎用 DIP IC の回路構造

**555 タイマー、SRAM、ダーリントンアレイ、コンパレータ、オペアンプ、RS-232 など、74 系・4000 系に入らない DIP IC が、中でどう組まれているかを読むための資料です。型番から入って、トランジスタの組み方（`families/`）とブロックの組み方（`patterns/`）へたどれます。**

回路図は、メーカーのデータシートの図を目視して KiCad で描き直し、接続をスクリプトで照合しています。

![ULN2003A の 1 回路。入力 IN が R1 を通って Q1 を、Q1 が Q2 を駆動し、2 個のコレクタが OUT につながる。D2 が OUT から COM へ向く](families/darlington_array/svg/uln2003a.svg)

*ULN2003A の 1 回路。NPN を 2 段重ね、小さな入力電流で大きな電流を引く*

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

## まず読む

1. [ダーリントンアレイ](families/darlington_array/README.md) で、トランジスタ 2 個の回路を追います。
2. [コンパレータ](families/bipolar_comparator/README.md) と [オペアンプ](families/bipolar_opamp/README.md) を続けて読みます。入力段は同じ形で、出力段が違います。
3. [555 タイマー](patterns/14_system_controllers_timing/README.md) で、コンパレータを部品として使う側を見ます。

ラベルの名前が同じ線は、離れていてもつながっています。

## いまの状態

最初の版です。`families/` に 5 図、`patterns/` に 2 図があり、すべて `scripts/verify_logic.py` の照合を通っています。70 型番のうち 14 型番は、この図の元になった資料で確かめました。機能が近いだけの型番は、索引で「入口（未照合）」と分けています。残りの範囲は [`docs/DECISIONS.md`](docs/DECISIONS.md#残りの範囲) にあります。

<details>
<summary>構成</summary>

| ディレクトリ | 中身 |
| --- | --- |
| `families/` | 回路の種類別の物理構造（トランジスタレベル）。`README.md`・`*.kicad_sch`・`svg/` |
| `patterns/` | 構造の型（ブロック・ゲートレベル）。番号は Collection の分類番号と共通 |
| `parts/` | 型番別の補足と索引 |
| `scripts/`・`lib/` | 図の生成と照合 |

</details>

<details>
<summary>図の再生成と照合</summary>

KiCAD 10 の `kicad-cli` が要ります。リポジトリ直下で次の順に実行し、`verify_logic.py` が 0 failure になることを確かめます。

```
python scripts/gen_sch.py
python scripts/export_svg.py
python scripts/verify_logic.py
```

`verify_logic.py` は、図のネットの分かれ方を原図から書いた照合表と比べ、`patterns/` の図は動作を模擬し、ERC も通します。アナログの図は接続だけを照合し、特性は模擬しません。詳しい規則は [`AGENTS.md`](AGENTS.md) にあります。

</details>

<details>
<summary>ほかの資料との関係</summary>

- [VariousDIPSeriesCollection](https://github.com/radiann-kswg/VariousDIPSeriesCollection) … 型番の資料。このリポジトリを `structures/` のサブモジュールとして持ちます。
- [7400SeriesStructure](https://github.com/radiann-kswg/7400SeriesStructure) … 74 系の構造。ラッチやデコーダなどの一般論はこちらです。
- [4000SeriesStructure](https://github.com/radiann-kswg/4000SeriesStructure) … CMOS 4000 シリーズの構造。
- [K155SeriesStructure](https://github.com/radiann-kswg/K155SeriesStructure) … キリル型番 TTL の構造。

</details>

## ライセンス

- 本体: [MIT License](LICENSE)
- `SOUL.md`（会話用のキャラクター設定）: CC BY-NC 4.0。条件は [`ROLEPLAY-LICENSE.md`](ROLEPLAY-LICENSE.md)

ラストラステクニカ・インストゥルメントのロゴ（[`docs/brand/`](docs/brand/README.md)）はこのリポジトリの MIT License の対象に含まず、[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) で提供します。
