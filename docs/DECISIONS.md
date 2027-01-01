# 決定事項

7400SeriesStructure の `docs/DECISIONS.md`（D1〜D16）、4000SeriesStructure（S1〜S9）、K155SeriesStructure（K1〜K8）を土台にし、このリポジトリで決めたことを書く。変更するときはここを更新する。

| # | 決定 |
|---|---|
| V1 | 74 系・4000 系に入らない DIP IC の内部回路構造は、別リポジトリ `VariousDIPSeriesStructure` にする（2026-12-24 所有者の決定。GitHub のリポジトリは所有者が作成、public） |
| V2 | 構成・規則・ライセンス・図の作り方は 7400・4000SeriesStructure と同じにする（所有者の指示）。`families/`（トランジスタレベル）＋ `patterns/`（ブロック・ゲートレベル）＋ `parts/`（型番別の補足）。本体は MIT、`SOUL.md` は CC BY-NC 4.0 |
| V3 | `families/` は製造元やシリーズではなく **回路の種類** で分ける。Collection の型番は 1 つのシリーズに属さないため |
| V4 | VariousDIPSeriesCollection がこのリポジトリを `structures/` のサブモジュールとして持つ（2026-12-24 所有者の指示）。片方向で、このリポジトリは Collection を持たない |
| V5 | 会話のペルソナは Collection と同じ「62(ロジ)」（NTS-62） |
| V6 | `patterns/` の番号は Collection の分類番号（12 メモリ、14 タイマー・システム制御など）を使う。論理 IC と同じ一般論は 7400SeriesStructure を参照する |
| V7 | 図は、メーカーの資料に回路図かブロック図があるものだけ描く。図の番号・値は資料に合わせ、独自に展開した部分と省いた部分は明記する |
| V8 | 資料で確かめていない型番（同じ機能の別型番、4 回路品、CMOS 版など）は、索引で「入口」として案内し「未照合」と書く |
| V9 | アナログ信号用と記憶器の構造資料 [MCPAndAnalogDIPSeriesStructure](https://github.com/radiann-kswg/MCPAndAnalogDIPSeriesStructure)・[MemoryDIPSeriesStructure](https://github.com/radiann-kswg/MemoryDIPSeriesStructure) を、`seriesMCPAndAnalog/`・`seriesMemory/` のサブモジュールとして持つ（2027-01-01 所有者の決定。名前は Claude が Collection 側に合わせた）。7400SeriesStructure も同じ 2 件を持ち、参照先のコミットは両方でそろえる。既存の図と頁は移さず、サブモジュールの中では編集しない。V4（Collection を持たない）は変わらない |

V3・V6〜V8 は 2026-12-24 に Claude が決めた作業上の規則で、変更できる。

## 最初の版に入れたもの（2026-12-24）

収録 70 型番のうち、メーカーの資料に回路図があり、組み方の違いを見比べやすいものから 7 図を選んだ。

- `families/darlington_array/`: ULN2003A（ULN2002A・2004A・2803A は違いを文章で）
- `families/bipolar_comparator/`: LM393・LM2903
- `families/bipolar_opamp/`: LM358B・LM2904B
- `families/rs232_bipolar/`: MC1488・SN75188、MC1489・SN75189（A 付きは抵抗 1 本の違い）
- `patterns/14_system_controllers_timing/`: 555 タイマー
- `patterns/12_memory_storage/`: SRAM の行と列（62256 のブロック図をもとに縮小）
- `parts/`: 上の代表 7 型番と、Collection の全収録型番からの索引

## 残りの範囲

| 範囲 | いまの状態 |
|---|---|
| 555 の全トランジスタ回路 | ST の NE555 の資料（2 頁 Figure 2）に 24 トランジスタの回路図がある。未作成 |
| MAX232 のチャージポンプ | 5 V から正負の電圧を作る部分。スイッチとコンデンサの図にする予定。未着手 |
| LM358（B の付かない品） | 図は B 版の資料による。無印の回路が同じかは未照合 |
| LM741・LM386・LM13700・LM311・LM318・TL071・NE5532 | メーカーの資料の回路図の確認から |
| LM3914・LB1405 | 基準電圧の分圧とコンパレータの列。ブロック図の確認から |
| フォトカプラ（4N35 系・LTV-851） | 発光側と受光側の構造。資料の確認から |
| GPIB・BTL の送受信器、TMS9914A・UPD7210 | 出力段と終端の回路図、ブロック図の確認から |
| EPROM（27C 系）・SRAM のセル | メーカーの資料にトランジスタの図が無い。教材などの出典を探すところから |
| Z80 周辺（Z8441・Z84C20・Z84C30）・ENC28J60 | ブロック図の範囲で扱うかを決めるところから |
| CMOS のタイマー（TLC555・556） | バイポーラ品との違い。未照合 |
| Collection に機能の記載が無い 9 型番 | Collection 側の資料の確認が先 |

## 進み具合

- 2026-12-24: 新設。K155SeriesStructure の生成器と照合を写し、PNP・ショットキークランプ付き NPN・電流源・コンパレータ・3 ステート・ラッチの記号と、コンパレータの模擬、バスの衝突判定を足した。7 図すべてが `scripts/verify_logic.py` で 0 failure。
- 2026-12-24: README の概要の図 3 枚を Claude Design で作り、`docs/design/images/` に入れた。編集元と図の約束は [`docs/design/images/README.md`](design/images/README.md)。
- 2026-12-25: README を 7400SeriesStructure・4000SeriesStructure と同じ章立てにそろえた（図の例、入口の表、索引の読み分け、現在の内容、出典について、KiCad ライブラリの扱い）。概要の図 `index_marks.png` と `figure_pipeline.png` を足した。
