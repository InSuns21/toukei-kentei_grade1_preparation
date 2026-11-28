# DREAM THEATER — SURG — 高次元手術理論・エキゾチック球面（16講）

2026-11-29 分冊・詳細設計。設計済・未着手。元の[一般化Poincaré横断ルート](DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)のID・講数を維持する。

## 1. 入口・到達点

入口候補: CBO、HTOP7–14、GBG20–24（特性類）。

[CBO](DREAM_THEATER_COBORDISM_THEORY_PLAN.md)・[HTOP](DREAM_THEATER_HIGHER_HOMOTOPY_THEORY_PLAN.md)の必要箇所を利用。SURG1–4は全CBOを待たずframing等から先行可。n=5、TOP/PL/DIFFを区別。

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
| SURG11 | 構造集合・normal invariant・手術完全列 | SURG6,10,CBO10 | 構造集合とnormal invariantの写像、完全性の意味を定式化（一般には群の完全列でない） | 基点の逆像の計算 |
| SURG12 | n=5の別処理：Smaleの結果と境界次元を区別、Theta_5=0への文献ルート | CBO12,SURG1–11 | n=5のSmale定理とTheta₅計算の外部入力を個別に固定。W=5にh-cobordismを使わない | 次元別仮定の照合 |
| SURG13 | PL／TOP／DIFFの区別・TOP/PL・PL/Oの役割、位相多様体への一般化 | SURG11–12 | TOP/PL/DIFFの構造と比較写像、Stallings/Zeeman等のカテゴリー別定理を引用 | 同相と微分同相の含意図 |
| SURG14 | MilnorのS^7束の例・ホモトピー球面判定・微分同相障害 | SURG4–6,HTOP13,CBO12 | MilnorのS³束のclutching・Gysin/ホモロジー計算と滑らかな障害の入力を分離 | Euler数1の束、交叉形式 |
| SURG15 | Kervaire–MilnorのTheta_n・bP群・J準同型・Theta_7の位数28 | SURG5,9,14,HTOP14 | 連結和とTheta群、bP、J余核の正確な関係とTheta₇=Z/28の引用範囲 | 群の位数と標準球面 |
| SURG16 | 次元別総合：高次元Poincareの証明・滑らかな版が一般に偽である理由 | SURG12–15,CBO12 | n≥6の自力証明、n=5の引用、TOP一般とDIFFの反例を別々に結論 | 次元・カテゴリー別証明台帳 |

## 3. 証明契約

| 系列 | 本文・canonical dependencyで閉じる核心 | 外部定理として許容する明確な停止線 |
|---|---|---|
| SURG | 手術trace、ホモトピー変更、単連結模型、Pontryagin–Thomの対応、構造集合と障害の適用、exotic sphereとAlexander trickの差 | 一般群環L理論・手術完全列の全証明、PL/O等の全理論、Kervaire–Milnorの全安定計算、n=5の深い原典入力を引用。n=5を未解説のままn>=6の証明に含めない |

## 4. 標準文献と設計校正

| 系列 | 文献 | 設計判断 |
|---|---|---|
| SURG | [Ranicki, Algebraic and Geometric Surgery](https://academic.oup.com/book/9774)、Wall, Surgery on Compact Manifolds; Kervaire–Milnor, Groups of Homotopy Spheres I | 幾何的手術、normal maps、L理論、構造集合を分離。5次元・Theta_nは個別責務 |
| SURG | 高次元手術理論・エキゾチック球面 | 16 | CBO、HTOP7–14、GBG20–24（特性類） |
| SURG | 手術trace、ホモトピー変更、単連結模型、Pontryagin–Thomの対応、構造集合と障害の適用、exotic sphereとAlexander trickの差 | 一般群環L理論・手術完全列の全証明、PL/O等の全理論、Kervaire–Milnorの全安定計算、n=5の深い原典入力を引用。n=5を未解説のままn>=6の証明に含めない |

標準書の構成・公開講義の範囲を踏まえ、上表の担当を固定する。

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録する。章・manifest・公開目次・DAGの先行登録はしない。
