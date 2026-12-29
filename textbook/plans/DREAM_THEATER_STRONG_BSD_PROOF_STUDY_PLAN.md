# DREAM THEATER — 強BSD予想・同変BSDの証明研究（SBSD）

構成確定日: 2026-12-29 JST  
状態: 設計済み・未着手  
系列予約ID: SBSD（初回着手時に衝突を再確認）  
講数: **全72講（SBSD1–72）**

## 1. 中心問いと所有範囲

[既存BSD1–20](../plan_done/DREAM_THEATER_BSD_CONJECTURE_PLAN.md)は完了済みで、rank 0/1・古典的精密式のp部分・高rankの停止線を扱う。本系列は後続であり既存20講を変更しない。family386（12月19日）の弱BSD・Sha有限性・対称冪評価の必要入力を整理し、family387（12月25日付、12月27日公開）のQ上強BSD、一般数体上アーベル多様体の中心係数、Artin捻り・同変rankと先頭係数を研究する。family386の長大な原稿全体・全対称冪の独立再証明・有限体上Tate予想の全証明は本72講には含めない。必要な定理の数学的意味・核心構造・適用を検証し、未再構成の長大な外部証明は固定版の外部入力として明示する。family387の主線は[SAC120講](../plans_progress/DREAM_THEATER_SYNTHETIC_ARITHMETIC_COHOMOLOGY_PLAN.md)と共同で再構成する。SAC側の新コホモロジー定理は重複証明しない。

Q上の楕円曲線では非完備L関数の中心Taylor係数は、原稿の規格化で周期×regulator×Sha位数×Tamagawa積 / torsion位数²。一般A/Kでは双対のtorsionも分母に現れ、判別式・局所測度・高さの規格化を明示する。一般版はRe s>1と中心円板上の単価接続を主張するが、全平面の有理型接続・関数等式は一般には範囲外。同変版の一般複素指標の先頭係数の位相・積分的ETNCも範囲外。Sato–Tate、l独立性、処方Sha等の付随形式命題は証拠台帳に記載し、本系列で証明済みと扱わない。

依存: BSD/EC/ANF/GCO/ETO/AG/CATB/IWA/AFR/DIOGの必要章→SBSD1–32。SBSD12–17はATG/ATX/ERHの必要な既存不等式を検査し、SBSD18–25はfamily386のSha原稿（12月25日訂正を含む）とERH入力を確認。SAC1–16と標準基盤は並行可。SBSD1–32の外部入力→SAC II/III、SAC1–100→SBSD33–48。SAC101–120→SBSD49–58→59–70→71–72。IVへの実際の楕円曲線版入力があればSBSD33–48からのみ参照。SBSD1–32はSAC II–IVや強BSDを前提としない。初回着手で直接前提を確認し、未完成の必要定理で停止する。

## 2. 文献

- E: OpenAI, [The strong Birch and Swinnerton-Dyer conjecture for elliptic curves over Q](https://github.com/openai/math/tree/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026). 原稿日付2026-12-25。
- B: OpenAI, [The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields](https://github.com/openai/math/tree/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026). 原稿日付2026-12-25。
- T: OpenAI, [Artin twists and the equivariant Birch and Swinnerton-Dyer conjecture](https://github.com/openai/math/tree/main/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026). 原稿日付2026-12-25。
- family386: [rank予想](https://github.com/openai/math/tree/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026)、[Sha有限性](https://github.com/openai/math/tree/main/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026)（Proposition 18.3の12/25訂正を含む）、[対称冪RHと算術交点理論](https://github.com/openai/math/tree/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026)。SBSD10–32の直接入力。有限体のTate予想等は証拠境界のみ。
- [Silverman, The Arithmetic of Elliptic Curves](https://www.math.brown.edu/johsilve/AECHome.html) と Advanced Topics、[Elkies, Math 223](https://people.math.harvard.edu/~elkies/M223.24/index.html)（BSD規格化、降下・高さ）、[Darmon–Rotgerの大学院講義](https://www.math.mcgill.ca/darmon/courses/14-15/moscow/moscow.html)（古典rank0/1と岩澤理論の比較）。既存BSD章の再執筆はしない。
- [Milne, Abelian Varieties](https://www.jmilne.org/math/CourseNotes/av.html) と Arithmetic Duality Theorems、[Néron Models](https://link.springer.com/book/10.1007/978-3-642-51438-8)、[Nekovář, Selmer complexes](https://www.numdam.org/item/AST_2006__310__R1_0/)（SBSD2–9/49–58）。
- Serre, Linear Representations of Finite Groups、[Dokchitser–Dokchitser, Regulator constants and the parity conjecture](https://arxiv.org/abs/0709.2852)、Washington, Introduction to Cyclotomic Fields、Rubin, Euler Systems（SBSD59–70、既存IWAを再利用）。同変公式・新証明の直接原典はfamily387。書籍本文・各原稿の全証明査読は未実施。

## 3. 講義構成（72講）

### 既存BSDからfamily 386の必要入力へ（SBSD1–32、32講）

原典: 386、標準書

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SBSD1 | 弱BSDと強BSDの厳密な差 | 既存BSD1–20の再利用、r!とrank0 |
| SBSD2 | 高次元アーベル多様体の定義と積 | Milneの基本例、次元・双対 |
| SBSD3 | 偏極・双対・isogeny | 有理点・torsionの写像、幾何的isogenyとの区別 |
| SBSD4 | 有限体上のアーベル多様体 | Frobenius固有値、点数とTate module |
| SBSD5 | 数体の局所還元とNéronモデル | 成分群とTamagawaを一般化 |
| SBSD6 | 大域周期・判別式・測度 | 数体の積公式、実・複素規約 |
| SBSD7 | 双対高さとregulator | 自由部分の行列式と基底 |
| SBSD8 | 有限降下とSha | Kummer列、p^mの有限性と全有限性の差 |
| SBSD9 | Selmerの階数と局所大域障害 | 有限rank証明書の前提 |
| SBSD10 | 対称冪Galois表現 | Frobenius固有値の対称冪と局所因子 |
| SBSD11 | 対称冪L関数と正規化 | 臨界線(m+1)/2、保型性入力を区別 |
| SBSD12 | 有限体のFrobeniusグラフ交点 | 古典Hodge指数との類比 |
| SBSD13 | 総合的算術交点理論への入口 | family386の形式的対象、SACの先行理論との差 |
| SBSD14 | 算術次数の大域下界 | ATG/ATX等の必要入力を追跡 |
| SBSD15 | 局所交点の上界 | 有限素点の評価・和 |
| SBSD16 | Frobenius traceの相殺 | 上下界の比較から解析的評価 |
| SBSD17 | 対称冪RHの結論と境界 | 零点排除の論理・原稿の外部定理契約 |
| SBSD18 | Shaの有界位数部分 | 有限降下で示せる範囲 |
| SBSD19 | 単一のSha類の倍数列 | 位数の上界に必要なfiltration |
| SBSD20 | 算術格子と高さの評価 | 指数・生成元数・定数 |
| SBSD21 | Dedekind ERHの使用 | ERHの該当命題と適用条件 |
| SBSD22 | 局所条件の一様化 | 有限集合と実素点を落とさない |
| SBSD23 | Shaの位数上界の証明構造 | 有界性から全有限性への論理 |
| SBSD24 | Proposition 18.3訂正の点検 | stationとgeneratorの区別、Mid/High予算 |
| SBSD25 | 一般数体のSha有限性 | family386定理型・証明責務・引用境界 |
| SBSD26 | rank等式の一方向 | 算術rankから解析rankへの原稿の経路 |
| SBSD27 | rank等式の逆方向 | Sha有限性と対称冪評価の実際の使用 |
| SBSD28 | 高rank弱BSDの結合 | 二不等式と解析接続 |
| SBSD29 | 既知rank0/1手法との対照 | Gross–Zagier/Kolyvaginと新経路 |
| SBSD30 | family386 Lean命題・定義の監査 | 弱BSD・Sha等のchallengeを固定版で照合 |
| SBSD31 | 外部検証の範囲 | Sutherlandのチェック、意味監査とkernelの差 |
| SBSD32 | 入力契約の確定 | SACと強BSDが使用するrank/Sha/相殺の定理台帳 |

### Q上の強BSD（SBSD33–48、16講）

原典: E

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SBSD33 | 精密式の全因子と規格化 | 最小式・2[0]高さ・全有限Euler因子 |
| SBSD34 | 二次捻りと中心次数 | L関数積の微分と零点次数の差 |
| SBSD35 | 389A1のrank二例 | SAC IIIの体積比を使用、導関数のr! |
| SBSD36 | 幾何的isogenyを持つ曲面の商 | Q上isogeny不変性だけでは足りない理由 |
| SBSD37 | 高い整数点でのL値 | 絶対収束・切断誤差と厳密値 |
| SBSD38 | サンプルから解析量を復元する原理 | 一意性の仮定・一般解析関数の反例 |
| SBSD39 | 整数サンプルの算術的比較 | 原稿の具体的補間条件を再構成 |
| SBSD40 | 中心での商の極限 | rankの一致・零点相殺 |
| SBSD41 | 対数行列式との同定 | SAC IIIの定理と解析側の写像 |
| SBSD42 | 算術体積比と中心L商 | 等rankの仮定・全因子 |
| SBSD43 | CM基準曲線 | 既知精密係数の引用条件 |
| SBSD44 | rank0/1の基準係数比較 | CMへの比較経路と定数 |
| SBSD45 | 一般rankへの係数比較 | 原稿の比較対象の存在と適用条件 |
| SBSD46 | 強BSD定理の結合 | 弱BSD・有限Sha・比・基準の依存を明示 |
| SBSD47 | 389A1の先頭係数再現 | 周期・regulator・Tamagawa・torsion・Sha、厳密/数値の区別 |
| SBSD48 | 楕円曲線版の証明監査 | 原稿とLean global minimal/Formal Conjecturesの対応 |

### 一般数体上のアーベル多様体（SBSD49–58、10講）

原典: B、IV

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SBSD49 | 一般BSDの定式化 | 双対torsion分母、判別式・複素測度 |
| SBSD50 | 周期の微分独立性 | 局所Néron線と積公式 |
| SBSD51 | 絶対値と符号の違い | SAC IV到達枝の結論と不足 |
| SBSD52 | Euler対数の高次項 | 絶対収束域の評価 |
| SBSD53 | Frobenius一次項の相殺 | 滑らかな局所和と指数評価 |
| SBSD54 | dyadic分割から正則なEuler対数へ | 一様収束・微分交換 |
| SBSD55 | 実軸の正値性 | 反射と実対数、個々の正Euler因子だけでは不足 |
| SBSD56 | 中心円板と半平面の貼合せ | 単価正則・零点の排除 |
| SBSD57 | 一般強BSD定理の証明 | rank・絶対値・符号、全因子 |
| SBSD58 | 一般版の比較と境界 | 全複素平面の接続・関数等式を主張しない |

### Artin捻り・同変BSD（SBSD59–70、12講）

原典: T

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SBSD59 | 有限Galois拡大とArtin捻り | 惰性不変量はテンソル後、左右作用 |
| SBSD60 | 自己準同型代数の冪等元 | cohomologyと点の成分 |
| SBSD61 | Mordell–Weil表現の重複度 | Hom_Gと次元、置換表現例 |
| SBSD62 | 捻りL関数の解析的構成 | 半平面・中心近傍と対数微分の範囲 |
| SBSD63 | 同変rank公式 | 原稿の核心と一般BSDからの差 |
| SBSD64 | Artin誘導と有理指標 | 中間体のBSD先頭係数、正実数の有理冪 |
| SBSD65 | 非有理指標の絶対値 | 相対体積・複素共役と位相の不足 |
| SBSD66 | regulator constantsとBrauer関係 | 有限群の関係と局所因子の比較 |
| SBSD67 | 五次拡大のtrace方程式 | Q(zeta_11)^+と局所可解性・大域障害 |
| SBSD68 | Gauss和と例の位相 | 四つの非自明指標、一般位相公式とは区別 |
| SBSD69 | 高分岐指標とKatoの長さ公式 | T §17、height-one・2の例外、IWA接続 |
| SBSD70 | 同変版の到達点 | 積分的ETNC・一般位相は対象外、他の付随定理は別研究 |

### 最終監査（SBSD71–72、2講）

原典: 387

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SBSD71 | 形式化・自然言語・数学的意味の三層照合 | 11 challengeの実際の型・公理・外部検証状態を台帳化 |
| SBSD72 | 全系列の依存・証明・演習の監査 | 循環排除、未検証命題の明示、完了条件 |

## 証拠と完了条件

- [family 387](https://github.com/openai/math/blob/main/CONTENTS.md#family-387) は原稿日付12月25日、公開12月27日。原典のREADME・序論（TeX）を確認した設計であり、全本文の独立再証明・全節照合は未実施。初回着手時に原典commit・原稿版・定理番号・主要依存の対応表を固定する。訂正があれば旧版と分離する。
- [family386外部検証（Sutherland）](https://math.mit.edu/~drew/openai-bsd/) と [family387外部検証（Rubinstein）](https://www.math.uwaterloo.ca/~mrubinst/openai_bsd/) を分離。2026-12-29 08:27 UTCの後者は18,108モジュールのcompileと11/11のLean --compare、con-ron/con-leche比較を報告するが、公式Comparator・全kernel replay等は進行中。形式命題の数学的意味の同定と自然言語証明の全件再計算は別ゲート。公理は実際のchallengeごとに調べ、集計を別の定理に流用しない。
- 既存章の主要結果は使用箇所から実在stable anchorへ参照。直接前提をchapter.yaml/knowledge.yamlに必要最小限で確定。未実装研究結果を既習と扱わない。新概念は動機・定義・直接例・使用順を査読し、核心証明は原典の論証を自力再現できるまで分割して記述する。外部定理は版・仮定・結論・適用箇所を明示する。未解決の核心ギャップを単なる引用で隠さない。
- 各講A4/B3/C1以上・全詳細解答、区分C全主要証明・全演習の再計算と別観点再読。原典の主張、既知定理、引用、条件付き帰結、独立検算を区別する。定義や主要計算は例で直接確認。数値一致と厳密証明を分離する。
- 初回実装時にPLANをplans_progressへ移動し系列manifestを初期化。未実装章の公開目次やknowledgeを先行登録しない。全講・系列内証明接続・横断依存・参照・公開・CIの確認後のみplan_doneへ移す。講数は設計確定値であり、証明が閉じない場合は根拠を記録して正式に計画改訂する。
