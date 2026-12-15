# DREAM THEATER Vojta予想・対数一般型・強Bombieri–Lang予想 計画

構成確定日: 2026-12-15 JST
状態: 設計確定・未着手
系列予約ID: VJT（着手時に実在章IDと再照合）
講数: **全44講（VJT1–VJT44）**

## 中心問い・直接依存・停止線

高さの不等式が一般の滑らかな固有多様体と正規交叉境界に拡張される仕組みと、例外集合を除いた有限性を学ぶ。目標形は h_(K_X+D)(P) ≤ N^(1)(D,P)+d(P)+ε h_A(P)+O(1)（原文の規格化・big線束・点の次数・S・例外集合を必ず照合）。標準基盤はDIOG17–28、AG・CYC・ANF、ATG7–16/27–40、ABC9–24の有限障害まで。ABCの有効版やVJT自身の結論を前提にしない。原論文の一般型と対数一般型、Langの幾何的例外集合と高さ依存例外集合、有限生成体・環の有限性を区別する。Faltingsの既知定理を新証明の帰結と混同しない。曲線の種数と数体のみから一律の点数上界が得られるとはしない。

章別の最小直接前提は着手時に確定する。未実装系列を既習の定理と扱わない。全系列の関係は[依存マップ](COURSE_DEPENDENCY_MAP.md)を参照。

## 確定講義構成

### I 標準予想とモデル（§1–2）（VJT1–VJT6）

| ID | 中心問い・証明責務 |
|---|---|
| VJT1 | 有界次数の代数点・滑らか固有対・正規交叉境界：定義と曲線例 |
| VJT2 | 対数標準線束・big/ampleと高さ機械：DIOGの結果を適用、規格化 |
| VJT3 | N^(1)とdifferent：絶対・相対根判別式、拡大に伴う分岐項 |
| VJT4 | Vojtaの切断高さ不等式：例外集合・ε・定数の量化、非切断版との比較 |
| VJT5 | 有限符号化・証明探索：停止する探索のための証明責務と実行可能性 |
| VJT6 | 固有モデルと還元：積の射影直線・三標点の局所高さ計算 |

### II 一標的障害・輸送・アデール比較（§3–5）（VJT7–VJT14）

| ID | 中心問い・証明責務 |
|---|---|
| VJT7 | Witt jetと二種類の素数：標的・simulation primeの役割 |
| VJT8 | 障害の入力条件と結論：ABCの有限障害との同一部分・追加条件 |
| VJT9 | simulation primeの輸送定理とpacket復号 |
| VJT10 | elementary lineの輸送とmask box拡張 |
| VJT11 | 標的・buffer・helperでの修復：誤差と整合 |
| VJT12 | 輸送の合成・誤差評価：項数、分母、精度の予算 |
| VJT13 | 局所近似と幾何費用：ATGの比較定理の仮定・probe符号化 |
| VJT14 | 区別位置・剰余体の因子テストと位置回復、計算可能な閾値 |

### III 接触補助多項式と非消滅（§6–7）（VJT15–VJT20）

| ID | 中心問い・証明責務 |
|---|---|
| VJT15 | 接触の記録：切断と重複度・Witt次数とエネルギー |
| VJT16 | 共通因子のWitt変数と正のslot消去：可除性と次数台帳 |
| VJT17 | base方程式の短い行・整数ラベルと桁 |
| VJT18 | 全ラベルjetでの可除性と標的補正 |
| VJT19 | 整数probe・局所simulation：普通TaylorとWitt条件を分離 |
| VJT20 | 二block証明書・共通素点選択：有限障害に接続 |

### IV 対数Jacobianと接束の算術（§8–11）（VJT21–VJT28）

| ID | 中心問い・証明責務 |
|---|---|
| VJT21 | 三標点直線と局所最大値：変数変換で増える素点 |
| VJT22 | 素点別chart・代数chartと有理点・有理数上のgenericity |
| VJT23 | 余接束の傾き・点の数値類：行列式の評価 |
| VJT24 | 短い対数接ベクトル：局所方向・ノルム・基底定理 |
| VJT25 | 有理点での双対格子・変動する有理直線の高さ |
| VJT26 | 共役を通じたlift・接ベクトル上界の計算 |
| VJT27 | 余接平面のEuler pairing：行列式と符号を具体計算 |
| VJT28 | Euler長からdifferentへ：分岐係数1、固有対への降下と定理A |

### V 標準因子と幾何的例外集合（§12–15）（VJT29–VJT36）

| ID | 中心問い・証明責務 |
|---|---|
| VJT29 | twisted Witt切断：移送定理、置換・Taylor展開とsymbol |
| VJT30 | 標準線束の高さ：行重みの集中・canonical twist |
| VJT31 | 特異点解消と標点：正規交叉モデル・birational変換の寄与 |
| VJT32 | 対数Witt jetの負twistと平行移動の極：次数・極の上界 |
| VJT33 | 低重み微分の非消滅・symbolから対数標準類 |
| VJT34 | 包含超曲面の変動・開集合・幾何的例外集合の構成 |
| VJT35 | 一般型と対数一般型の高さ上界：幾何的開集合上の一様性 |
| VJT36 | Langの幾何的予想：一般型でない正次元部分多様体の閉包が真であるとの主張の照合 |

### VI 有限性・有効化・形式監査（§16–19・付録）（VJT37–VJT44）

| ID | 中心問い・証明責務 |
|---|---|
| VJT37 | 有限生成体と環：曲線上のモデルと境界・一閉点への特殊化 |
| VJT38 | 超越次数の帰納：有限生成体の有理点・有限生成環の整数切断、強Bombieri–Lang |
| VJT39 | 整数abcへの数値特殊化：塔型上界の選択、ABC29–31へのインターフェース |
| VJT40 | ambient Witt jetの一致：二組の同次座標、multiconeからのlift |
| VJT41 | 座標対の多項式・切断から高さへ：高さ不足と桁入力、積公式・標的行列 |
| VJT42 | 有限符号化の被覆・例外集合と定数の計算、定数指定版の量化 |
| VJT43 | 基礎数体可変の相対Vojta不等式：次数と相対分岐項、固定体版との差 |
| VJT44 | TruncatedVojta/EffectiveVojta/UnboundedVojtaのstatement bridge、補助証明項の比較器不一致、再検証・残責務 |

## 文献と証明資料

出版社の概要・目次、公開講義資料、原論文のTeX章節および外部検証報告を設計根拠とする。未閲覧の有料本文を全文検証済みとはしない。

- [Bombieri–Gubler, The Vojta conjectures](https://www.cambridge.org/core/books/abs/heights-in-diophantine-geometry/vojta-conjectures/FC5B6F45D285BBE68F4DDAEADEAF4192) 第14章。
- [Vojta, Diophantine Approximations and Value Distribution Theory](https://link.springer.com/book/10.1007/BFb0072989)、Hindry–Silverman Part E/F：高さ辞書・Mordell・一般化。
- [Vojta’s conjecture and strong Bombieri–Lang, OpenAI, 2026-12-11](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026) TeX §1–19。
- [family 383](https://github.com/openai/math/blob/main/lean/docs/383.md)、[SutherlandのVojta検査](https://math.mit.edu/~drew/vojta/)：12月12日21:39 UTC、3課題とも8個の比較/カーネル検査に合格、lake comparatorは補助定理の証明項差で不合格。定理の数学的誤りと即断せず、全検査合格とも称しない。Alpöge版は[個別検査](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/)を別管理。

## 完成ゲート

- 初回着手時にこのPLANをplans_progressへ移動し、確定講義IDの系列manifestを作成。未実装の章を公開目次へ載せない。
- 各講の直接前提を実在する本文・chapter.yaml・knowledge.yaml・stable anchorから照合。主要定義は使用前に動機・定義・直接例を置き、全非自明条件を検証。主要証明は適用条件・量化・中間式まで再構成する。既存結果は使う箇所から参照。
- 原則A4/B3/C1以上の演習と全詳細解答。区分Cの全件再計算・別観点再読を分離して記録する。数値実験は証明と区別。
- 研究資料は固定commit・原文版・定理番号・Lean statement・依存公理・比較器・各kernel・自然言語査読を区別して台帳化。証明欠落を仮定として明記し、未確認の結果を後続の無条件定理にしない。形式化の全再ビルド・全証明再計算は設計段階では未実施。
- 章別検証・DAG・公開索引・系列横断監査を完了してからplan_doneへ移す。講数は確定設計で、実装中に証明責務が増えれば根拠付きで改訂する。
