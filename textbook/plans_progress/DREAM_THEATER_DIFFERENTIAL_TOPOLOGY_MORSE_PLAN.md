# DREAM THEATER — MORS — 微分トポロジー・Morse理論・ハンドル（14講）

2026-11-29 分冊・詳細設計。実装進行中。元の[一般化Poincaré横断ルート](../plans/DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)のID・講数を維持する。

## 1. 入口・到達点

入口候補: GEO1–9、ATOP1–3,10–22,26（必要箇所）、VAR11–12（変分法の既習部分）。

GEOの直接前提が揃えばMORS1から先行可。交叉・Morse複体はATOPの対応章を待つ。[CBO](../plans/DREAM_THEATER_COBORDISM_THEORY_PLAN.md)、[SURG](../plans/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md)、[TOP4D](../plans/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md)へ接続。

## 2. 各講の中心問い・証明責務・演習設計

以下の直接前提は候補。前講全体を機械的に必修にせず実装時に必要結果を確認する。

| 講義ID | 中心問い | 直接前提候補 | 導入順・核心証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| MORS1 | 正則値・Sard定理・一般位置の仮定 | GEO3, GEO8, F0-00D2 | 正則値定理を座標で確認しSardの測度零・滑らかさ条件を引用。境界版を区別 | 球面の高さ、臨界値 |
| MORS2 | 横断性・相対横断性と交叉次元の公式 | MORS1,GEO接空間 | 横断性を接空間の和で定義し逆像の余次元を証明、相対横断性の引用条件を固定 | 平面内の交差と接触、交叉次元図 |
| MORS3 | 埋込み・浸入・Whitney埋込み定理の役割 | MORS2 | 浸入・埋込み・単射浸入の違いを例で確認、Whitney定理の次元とコンパクト性条件を引用 | 8の字、非固有浸入 |
| MORS4 | 管状近傍・法束・framing・collar | MORS3,GEO/GBG束 | 法束と指数写像の管状近傍、framingの意味、collarの境界条件を示す | 円周の法束、円筒の襟 |
| MORS5 | isotopy extension・境界と角の平滑化 | MORS4 | isotopyとambient isotopyの違い、拡張定理の仮定、角の局所丸めを説明 | 円板内弧の変形、角の前後 |
| MORS6 | Morse関数・非退化臨界点・Morse補題の証明 | MORS1,VAR11–12 | Hessianの非退化と指数、局所座標変換によるMorse補題を証明 | 二変数の鞍点と固有値、等高線 |
| MORS7 | gradient-likeベクトル場・正則レベル間の積構造 | MORS5–6 | 臨界点のない帯で勾配を正規化し流れの存在時間と逆写像から積を構成 | 球面高さの帯、流線 |
| MORS8 | 臨界値を跨ぐハンドル付着の局所証明 | MORS6–7 | Morse局所模型の部分レベル集合を比較し指数kのハンドルと付着領域を同定 | 指数0,1,2の断面図 |
| MORS9 | ハンドルの双対性・belt sphere・境界の手術 | MORS8 | 逆向きMorse関数で指数n−k、付着球とbelt球を定義し境界手術を導出 | 3次元1-handleの境界変化 |
| MORS10 | 臨界値の並べ替え・handle slide・交叉行列 | MORS9,ATOP42等 | 臨界値の交換条件とslideを区別し交叉行列の行・列操作を符号付きで導く | 2×2整数行列、slide前後 |
| MORS11 | ハンドルの生成・相殺定理と幾何的交叉条件 | MORS8–10 | 相隣る指数の付着球とbelt球が一点横断で交わる条件から局所相殺を示す。代数交叉±1だけでは不足 | 相殺対の図、失敗例 |
| MORS12 | Morse複体・Morse–Smale横断性・境界の二乗零 | MORS7–11,ATOP16 | Morse–Smale、向き、流線の0/1次元モジュライを導入。コンパクト化の境界から∂²=0、正則化/gluingは明記引用 | 円周・トーラスの複体 |
| MORS13 | Morseホモロジーと胞体／特異ホモロジーの比較・Morse不等式 | MORS12,ATOP22 | ハンドル鎖との比較、Morse不等式を鎖群のrankから導出 | トーラスの臨界点数とBetti数 |
| MORS14 | Whitney disk・framing・Whitney trickと次元制約 | MORS2,4,9–11 | 逆符号交点対・Whitney円・円板・framingを順に導入。高次元で内部交叉を避ける条件と4次元での失敗 | Whitney move前後、次元計算 |

## 3. 証明契約

| 系列 | 本文・canonical dependencyで閉じる核心 | 外部定理として許容する明確な停止線 |
|---|---|---|
| MORS | Morse補題、正則レベル間積、handle attachment/cancellationの局所機構、Morse複体の境界、Whitney trickの高次元模型と4次元の破綻 | 一般Sard、横断性、埋込み・isotopy extension、Morse–Smale正則化・gluingは適用条件と原典を明記。既存GEOにない定理を既証明扱いしない |

## 4. 標準文献と設計校正

| 系列 | 文献 | 設計判断 |
|---|---|---|
| MORS/CBO | Milnor, Morse Theory; [Lectures on the h-Cobordism Theorem](https://press.princeton.edu/books/paperback/9780691273723/lectures-on-the-h-cobordism-theorem)（Morse関数による完全な証明）、Hirsch, Differential Topology; Smale, Generalized Poincaré's Conjecture in Dimensions Greater Than Four | 横断性からハンドル相殺までを閉じる。Wの次元と境界の次元を分ける |

標準書の構成・公開講義の範囲を踏まえ、上表の担当を固定する。

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装に伴い plans_progress へ移動。進捗は [MORS 系列 manifest](../dream-theater-series/MORS.yaml) を正本とする。未実装章は公開目次へ登録しない。
