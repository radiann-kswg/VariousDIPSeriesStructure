# parts — 型番別の補足

[VariousDIPSeriesCollection](https://github.com/radiann-kswg/VariousDIPSeriesCollection) の 61 型番と、そこから [MemoryDIPSeriesCollection](https://github.com/radiann-kswg/MemoryDIPSeriesCollection) へ移した記憶器の 9 型番の、合わせて 70 型番から、読む頁を引く表。

- **型番** は Collection の頁（メーカー資料と外形の照合状況）へのリンク。
- **この資料** は、メーカーの資料で回路図かブロック図を確かめた型番だけにある。
- **入口** は、機能が近い型番の図。仕組みを読む手がかりで、その型番の中の回路が同じことは確かめていない（未照合）。

機能名は Collection のマスター（2026-12-24、`c7a3bd6`）から写した。27C128 と 27C512 は MemoryDIPSeriesCollection（2027-01-01）から写した。

## 12 メモリ

| 型番 | 機能 | この資料 | 入口（未照合） |
|---|---|---|---|
| [6116](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/6116/6116.md) | 2K語 × 8ビットの非同期SRAM | — | [SRAM の行と列](../patterns/12_memory_storage/README.md) |
| [6264](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/6264/6264.md) | 8K語 × 8ビットのスタティックRAM（64 Kbit） | — | [SRAM の行と列](../patterns/12_memory_storage/README.md) |
| [62256](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/62256/62256.md) | 32K語 × 8ビットのスタティックRAM（256 Kbit） | [62256](62256.md) | — |
| [27C010](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/27C010/27C010.md) | 128K語 × 8ビットのOTP EPROM | — | — |
| [27C020](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/27C020/27C020.md) | 256K語 × 8ビットのOTP EPROM | — | — |
| [27C040](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/27C040/27C040.md) | 512K語 × 8ビットのOTP EPROM | — | — |
| [27C080](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/27C080/27C080.md) | 1M語 × 8ビットのOTP EPROM | — | — |
| [27C128](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/27C128/27C128.md) | 16K語 × 8ビットのEPROM（128 Kbit） | — | — |
| [27C256](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/27C256/27C256.md) | 32K語 × 8ビットのOTP EPROM | — | — |
| [27C512](https://github.com/radiann-kswg/MemoryDIPSeriesCollection/blob/main/usage/parts/27C512/27C512.md) | 64K語 × 8ビットのOTP EPROM（512 Kbit） | — | — |
| [HM65728B](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/HM65728B/HM65728B.md) | 2K語 × 8ビットのスタティックRAM | — | [SRAM の行と列](../patterns/12_memory_storage/README.md) |

## 14 タイマー・システム制御

| 型番 | 機能 | この資料 | 入口（未照合） |
|---|---|---|---|
| [LM555](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM555/LM555.md) | 単回路タイマー | — | [555 タイマー](../patterns/14_system_controllers_timing/README.md) |
| [NE555](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/NE555/NE555.md) | 時間遅延や発振に使う単回路バイポーラタイマー | [NE555](NE555.md) | — |
| [NE556](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/NE556/NE556.md) | 2回路バイポーラタイマー | — | [555 タイマー](../patterns/14_system_controllers_timing/README.md) |
| [TLC555](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TLC555/TLC555.md) | 単回路CMOSタイマー | — | [555 タイマー](../patterns/14_system_controllers_timing/README.md) |
| [TLC556](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TLC556/TLC556.md) | 2回路CMOSタイマー | — | [555 タイマー](../patterns/14_system_controllers_timing/README.md) |
| [Z84C30](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/Z84C30/Z84C30.md) | Z80用4チャネルカウンター／タイマー（CTC） | — | — |

## 15 インターフェース

| 型番 | 機能 | この資料 | 入口（未照合） |
|---|---|---|---|
| [4N35](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/4N35/4N35.md) | フォトトランジスター出力フォトカプラー | — | — |
| [4N36](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/4N36/4N36.md) | ベース端子付きフォトトランジスター出力フォトカプラー | — | — |
| [4N37](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/4N37/4N37.md) | ベース端子付きフォトトランジスター出力フォトカプラー | — | — |
| [ENC28J60](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/ENC28J60/ENC28J60.md) | SPIで接続する10BASE-T Ethernetコントローラ（MAC・PHY内蔵） | — | — |
| [LTV-851](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LTV-851/LTV-851.md) | 高耐圧フォトトランジスター出力フォトカプラー | — | — |
| [MAX232](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/MAX232/MAX232.md) | チャージポンプ内蔵RS-232送受信器（送信2・受信2） | — | [RS-232 の送信と受信](../families/rs232_bipolar/README.md) |
| [MC1488](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/MC1488/MC1488.md) | 4回路RS-232ラインドライバー | [MC1488](MC1488.md) | — |
| [MC1489](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/MC1489/MC1489.md) | 4回路RS-232ラインレシーバー | [MC1489](MC1489.md) | — |
| [MC75108](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/MC75108/MC75108.md) | 2回路差動ラインレシーバー | — | — |
| [SN75160B](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75160B/SN75160B.md) | IEEE 488（GPIB）のデータ線 DIO1～DIO8 用8チャネル送受信器 | — | — |
| [SN75161B](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75161B/SN75161B.md) | 単一コントローラ構成のGPIB管理・ハンドシェイク線用8チャネル送受信器 | — | — |
| [SN75162B](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75162B/SN75162B.md) | 複数コントローラ構成のGPIB管理・ハンドシェイク線用8チャネル送受信器 | — | — |
| [SN75188](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75188/SN75188.md) | 4回路RS-232ラインドライバー | [MC1488](MC1488.md) | — |
| [SN75189A](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75189A/SN75189A.md) | 4回路RS-232ラインレシーバー | [MC1489](MC1489.md) | — |
| [SN75ALS056](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75ALS056/SN75ALS056.md) | IEEE 896系の用途に対応する8チャネルBTLバス送受信器 | — | — |
| [SN75ALS057](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75ALS057/SN75ALS057.md) | IEEE 896系の用途に対応する4チャネルBTLバス送受信器 | — | — |
| [SN75ALS160](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75ALS160/SN75ALS160.md) | GPIBデータ線用8チャネル送受信器（ALS） | — | — |
| [SN75ALS161](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/SN75ALS161/SN75ALS161.md) | 単一コントローラ構成のGPIB管理・ハンドシェイク線用8チャネル送受信器（ALS） | — | — |
| [TMS9914A](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TMS9914A/TMS9914A.md) | トーカ・リスナ・コントローラ機能を持つGPIB制御IC | — | — |
| [UPD7210](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/UPD7210/UPD7210.md) | 外付けバス送受信器を使うGPIB制御IC | — | — |
| [Z8441](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/Z8441/Z8441.md) | Z80用2チャネルシリアルI/O（SIO/1） | — | — |
| [Z84C20](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/Z84C20/Z84C20.md) | Z80用2ポートパラレルI/O（PIO） | — | — |

## 16 アナログ

| 型番 | 機能 | この資料 | 入口（未照合） |
|---|---|---|---|
| [LB1405](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LB1405/LB1405.md) | 5灯LEDレベルメーター用ドライバー | — | — |
| [LM13700](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM13700/LM13700.md) | バッファー付き2回路トランスコンダクタンスアンプ | — | — |
| [LM2901](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM2901/LM2901.md) | 4回路差動コンパレーター | — | [コンパレータ](../families/bipolar_comparator/README.md) |
| [LM2903](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM2903/LM2903.md) | 2回路差動コンパレーター | [LM393](LM393.md) | — |
| [LM2904](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM2904/LM2904.md) | 2回路オペアンプ | [LM358](LM358.md) | — |
| [LM311](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM311/LM311.md) | ストローブ付き差動コンパレーター | — | — |
| [LM318](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM318/LM318.md) | 高速オペアンプ | — | — |
| [LM324](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM324/LM324.md) | 4回路オペアンプ | — | [オペアンプ](../families/bipolar_opamp/README.md) |
| [LM339](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM339/LM339.md) | 4回路差動コンパレーター | — | [コンパレータ](../families/bipolar_comparator/README.md) |
| [LM348](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM348/LM348.md) | 4回路オペアンプ | — | — |
| [LM358](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM358/LM358.md) | 2回路オペアンプ | [LM358](LM358.md) | — |
| [LM386](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM386/LM386.md) | 低電圧オーディオパワーアンプ | — | — |
| [LM3914](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM3914/LM3914.md) | 10段ドット／バー表示LEDドライバー | — | — |
| [LM393](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM393/LM393.md) | 2回路差動コンパレーター | [LM393](LM393.md) | — |
| [LM741](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM741/LM741.md) | 汎用オペアンプ | — | — |
| [NE5532](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/NE5532/NE5532.md) | 低雑音オーディオ用2回路オペアンプ | — | — |
| [TDA2582](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TDA2582/TDA2582.md) | 水平偏向回路と連携する電源制御IC | — | — |
| [TL071](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TL071/TL071.md) | 低雑音FET入力オペアンプ | — | — |
| [TL072](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TL072/TL072.md) | 低雑音FET入力2回路オペアンプ | — | — |
| [TL510](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TL510/TL510.md) | ストローブ付き差動コンパレーター | — | — |
| [ULN2002A](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/ULN2002A/ULN2002A.md) | PMOS駆動用7回路ダーリントントランジスターアレイ | [ULN2003A](ULN2003A.md) | — |
| [ULN2003A](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/ULN2003A/ULN2003A.md) | クランプダイオード付き7回路ダーリントントランジスターアレイ | [ULN2003A](ULN2003A.md) | — |
| [ULN2004A](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/ULN2004A/ULN2004A.md) | 7回路ダーリントントランジスターアレイ | [ULN2003A](ULN2003A.md) | — |
| [ULN2803A](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/ULN2803A/ULN2803A.md) | クランプダイオード付き8回路ダーリントントランジスターアレイ | [ULN2003A](ULN2003A.md) | — |

## 機能が未記載の型番

Collection のマスターに分類と機能の記載がまだ無い。

[LB1060AB](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LB1060AB/LB1060AB.md)・[LM1207](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/LM1207/LM1207.md)・[M50442](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/M50442/M50442.md)・[M51387](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/M51387/M51387.md)・[TA13935A](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TA13935A/TA13935A.md)・[TMP47C634](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TMP47C634/TMP47C634.md)・[TMS3477](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/usage/parts/TMS3477/TMS3477.md)
