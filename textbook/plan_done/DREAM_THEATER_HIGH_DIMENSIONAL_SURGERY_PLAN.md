# DREAM THEATER — SURG — 高次元手術理論・エキゾチック球面（16講）

2026-11-29 分冊・詳細設計。実装着手済（2026-12-19）。元の[一般化Poincaré横断ルート](../plans/DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)のID・講数を維持する。

2026-12-13 改訂: 4次元滑らかなPoincaré予想の反例主張と二系統のLean検証を反映。高次元手術の16講と既存IDは維持し、4次元の専門的証明は別系列に委ねる。

## 1. 入口・到達点

入口候補: CBO、HTOP7–14、GBG20–24（特性類）。

[CBO](../plan_done/DREAM_THEATER_COBORDISM_THEORY_PLAN.md)・[HTOP](../plan_done/DREAM_THEATER_HIGHER_HOMOTOPY_THEORY_PLAN.md)の必要箇所を利用。SURG1–4は全CBOを待たずframing等から先行可。n=5、TOP/PL/DIFFを区別。

## 2. 各講の中心問い・証明責務・演習設計

以下の直接前提は候補。前講全体を機械的に必修にせず実装時に必要結果を確認する。

| 講義ID | 中心問い | 直接前提候補 | 導入順・核心証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| SURG1 | 埋め込まれたframed球面に沿う手術・trace cobordism | MORS4,8–9 | framing付き埋込みと除去/貼付、traceのハンドルを定義し境界を計算 | S¹手術の断面 |
| SURG2 | 手術による基本群と低次ホモトピー群の変更 | SURG1,HTOP1,6 | 手術traceの相対セルと双対ハンドルでπ₁・低次πの変化を条件付き導出 | ループを殺す手術 |
| SURG3 | 一般位置・法束自明化・手術可能性の条件 | SURG1–2,MORS2–4,14 | 一般位置の次元不等式と法束自明性の障害、埋込みと浸入の差を確認 | 法束非自明の反例 |
| SURG4 | 中間次元の交叉形式・手術核と双対性 | SURG2–3,ATOP42 | 中間次元形式の対称/交代符号と手術核、双対性の関係を計算 | hyperbolic pairの消去 |
| SURG5 | Pontryagin–Thom構成・framed cobordism | SURG3,HTOP7–9 | framed部分多様体のcollapse mapと正則値逆像、安定化とcobordismの対応を示す | 円周とframingの図 |
| SURG6 | 安定法束・法写像・normal invariant | SURG5,HTOP13,GBG特性類 | 安定法束、法写像と次数を定義し束写像の条件を確認 | 球面の安定法束 |
| SURG7 | 次数1法写像から手術問題を構成する | SURG4,6 | 次数1法写像の低次手術と中間次元核の構成を追う。法データ保持の条件 | 核をもつ鎖模型 |
| SURG8 | 中間次元のquadratic refinement・偶奇・Arf不変量 | SURG4,7 | quadratic refinementと双線形化、mod 2 Arfの基底不変性を示す | 二次元F₂形式の分類 |
| SURG9 | 群環上のL群・単連結L群の主張と具体例 | SURG7–8,CBO8–9 | L群の同値関係と単連結周期表の適用条件を明示、一般群環の分類は引用 | signature/Arfの例 |
| SURG10 | 手術障害・零障害とホモトピー同値への手術 | SURG7–9 | 障害零から許される手術で同値を得る定理を引用し核・次元・π条件を追う | hyperbolic核の模型 |
| SURG11 | 構造集合・normal invariant・手術完全列 | SURG6,10,CBO10,HTOP12 | 構造集合とnormal invariantの写像、完全性の意味を定式化（一般には群の完全列でない） | 基点の逆像の計算 |
| SURG12 | n=5の別処理：Smaleの結果と境界次元を区別、Theta_5=0への文献ルート | CBO12,SURG1–11 | n=5のSmale定理とTheta₅計算の外部入力を個別に固定。W=5にh-cobordismを使わない | 次元別仮定の照合 |
| SURG13 | PL／TOP／DIFFの区別・TOP/PL・PL/Oの役割、位相多様体への一般化 | SURG11–12,HTOP12 | TOP/PL/DIFFの構造と比較写像、Stallings/Zeeman等のカテゴリー別定理を引用 | 同相と微分同相の含意図 |
| SURG14 | MilnorのS^3束から7次元球面を作る・ホモトピー球面判定・微分同相障害 | SURG4–6,HTOP13,CBO12 | MilnorのS³束のclutching・Gysin/ホモロジー計算と滑らかな障害の入力を分離 | Euler数1の束、交叉形式 |
| SURG15 | Kervaire–MilnorのTheta_n・bP群・J準同型・Theta_7の位数28 | SURG5,9,14,HTOP14 | 連結和とTheta群、bP、J余核の正確な関係とTheta₇=Z/28の引用範囲 | 群の位数と標準球面 |
| SURG16 | 次元別総合：高次元Poincaréの証明・滑らかな版の反例と4次元への境界 | SURG12–15,CBO12 | n≥6の自力証明、n=5の引用、TOP一般とDIFFの反例を別々に結論。4次元ではWhitney trickの次元条件を点検し、2026年反例主張の論理と検証範囲を紹介する（4次元の核心証明は別系列） | 次元・カテゴリー別証明台帳、同相と微分同相の論理、形式証明の対象の比較 |

## 3. 証明契約

| 系列 | 本文・canonical dependencyで閉じる核心 | 外部定理として許容する明確な停止線 |
|---|---|---|
| SURG | 手術trace、ホモトピー変更、単連結模型、Pontryagin–Thomの対応、構造集合と障害の適用、exotic sphereとAlexander trickの差 | 一般群環L理論・手術完全列の全証明、PL/O等の全理論、Kervaire–Milnorの全安定計算、n=5の深い原典入力を引用。n=5を未解説のままn>=6の証明に含めない |

## 4. 標準文献と設計校正

| 系列 | 文献 | 設計判断 |
|---|---|---|
| SURG | [Ranicki, Algebraic and Geometric Surgery](https://academic.oup.com/book/9774)、Wall, Surgery on Compact Manifolds; Kervaire–Milnor, Groups of Homotopy Spheres I | 幾何的手術、normal maps、L理論、構造集合を分離。5次元・Theta_nは個別責務 |

標準書の構成・公開講義の範囲を踏まえ、上表の担当を固定する。

## 5. 4次元への境界と2026年12月の研究更新

SURG16では、古典的に確立した高次元の議論と4次元の新しい研究結果を次の順で分離する。

- 高次元の手術障害・構造集合・h-cobordismの適用範囲を、対象多様体とtraceの次元、カテゴリー、基本群の仮定ごとに整理する。4次元のWhitney円板では内部の一般位置交叉の期待次元が2+2−4=0となるため、代数的交叉の消滅から滑らかな幾何的消去を自動的に得られない。高次元用の完全列・h-cobordismを4次元へそのまま適用しない。
- Freedman (1982) による位相的4次元Poincaré予想は確立済み。閉滑らかなホモトピー4球面が標準球面と同相であっても微分同相とは限らない、という論理上の区別を説明する。実際の4次元TOP分類の証明責務はTOP4D19に属する。新しい反例の検証はFreedmanの結果を変更しない。
- 高次元のホモトピー球面群Theta_n、bP、J準同型の結果を4次元へ外挿しない。4次元では連結和による可換モノイドと逆元の存在を区別し、群構造・位数を新たに仮定しない。

### 5.1 研究状況（2026-12-13時点、実装時に再確認）

| 資料 | 状況と教材上の扱い |
|---|---|
| [OpenAI 12月4日版・6論文と形式化の範囲](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/381.md) | Khovanovホモロジー／skein lasagna moduleによる反例主張と、トーラス充填・非可換モノポール計数による別のLean存在証明を区別する。後者はYamabe不変量の値を求めない。無限個の反例、2次元結び目、連結和モノイド等の随伴主張を一括して形式検証済みとしない |
| [Anthropic系の12月7日公開版](https://github.com/manolesc/ExoticFourSphere/tree/5845c7a2c1838138f1b73a862cb7225736977f77) | 別系統のLeanによる存在主張。数学的証明の人間による理解・査読と区別する |
| [Andrew Sutherland (MIT) の検証資料](https://math.mit.edu/~drew/exotic4sphere/) | 両開発のビルド・証明チェック、標準3公理への依存、形式命題の比較を報告。ホモトピー同値型と同相型、コンパクト性・Hausdorff性・第二可算性、微分同相の否定を照合する。チェックの成功は随伴論文の全証明を認証しない |
| [Hamburg大学 12月8日発表](https://www.min.uni-hamburg.de/en/ueber-die-fakultaet/aktuelles/2026/1208-poincare-openai.html) | 量子トポロジー側の方法の検証への参加を報告。形式証明とは別の論証として追跡する |

現段階の表記は「反例の存在について二系統の形式証明と第三者の検証報告がある。数学的解釈と随伴論文の検証は区別する」とする。採用する定理は執筆時に一次資料の版・正確な命題・検証済み依存を再確認する。

### 5.2 系列の分担と演習

SURG16は上記の比較と論理の再構成までを担当する。[TOP4D](../plan_done/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md)は位相分類、[DIFF4D](../plans_progress/DREAM_THEATER_FOUR_MANIFOLD_GAUGE_THEORY_PLAN.md)は滑らかな障害・ゲージ理論と新しい研究への入口を担当する。SURG1–4からTOP4Dへの既存の依存を逆転させず、SURG16の研究紹介で未完成のDIFF4Dを必修前提にしない。4次元の非可換モノポール論・skein lasagna module・原論文全証明の再構成は、必要な前提と独立した論証単位を調査した上で独立した研究講読 [E4S](../plans/DREAM_THEATER_EXOTIC_FOUR_SPHERE_PROOF_STUDY_PLAN.md)（34講設計案）で担当する。

演習には、(i) Whitney円板の一般位置の次元計算、(ii) ホモトピー同値・同相・微分同相の含意と逆の可否、(iii) 反例を仮定したとき位相予想と両立すること、(iv) 連結和のモノイドと群の違い、(v) 存在命題の形式検証が随伴主張を含まないこと、を含める。形式証明の読解は定理文と仮定の対応を評価し、未導入のLeanやモノポール理論の実装を必修演習にしない。

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装で本PLANをplans_progressへ移し、[系列manifest](../dream-theater-series/SURG.yaml) と実装章の索引を登録した。SURG1–16を実装した。

### 2026-12-20 系列完了監査

- SURG1–14 の追跡監査は #5801、#5817、#5825、#5834、#5852、#5864、#5877 で実施・マージ済み。各監査時の本文 blob と完了作業時の本文が同一であることを照合した。SURG15–16 は完了PRで全主要結果・全17演習の再計算と局所修正を行った。
- 全16講の manifest は completed、章・knowledge の prerequisite は一致し、全131演習・詳細解答および公開目次16項目を確認した。系列内の参照を実在 anchor と照合した。
- 高次元の位相・滑らかカテゴリーの結論と4次元研究報告を区別した。原論文の引用結果そのものの完全再証明、Lean の独立再実行は本計画の証明責務に含めない。第三者独立査読と称さない。
- 完了PRの必須CI合格を条件として、本計画を plan_done に移し、manifest と直接参照を同時に更新する。公開目次ソースを照合済み。実ブラウザ目視は未実施。
