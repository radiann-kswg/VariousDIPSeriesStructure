# patterns — 構造の型（ブロック・ゲートレベル）

番号は [VariousDIPSeriesCollection](https://github.com/radiann-kswg/VariousDIPSeriesCollection) の分類番号と同じ。ラッチ・デコーダ・セレクタなど論理 IC と共通の一般論は [7400SeriesStructure の patterns](https://github.com/radiann-kswg/7400SeriesStructure/tree/main/patterns) にあり、ここには DIP の専用 IC に固有のものだけを置く。

| 分類 | 図 | 何を見るか |
|---|---|---|
| 12 | [SRAM の行と列](12_memory_storage/README.md) | 番地を行と列の 2 段で選び、同じ端子で読み書きする |
| 14 | [555 タイマー](14_system_controllers_timing/README.md) | 電源を 3 等分した 2 つの電圧で、出力を入れたり切ったりする |

15（インターフェース）と 16（アナログ）は、トランジスタの組み方で読むほうがわかりやすいので [`families/`](../families/README.md) に置いた。
