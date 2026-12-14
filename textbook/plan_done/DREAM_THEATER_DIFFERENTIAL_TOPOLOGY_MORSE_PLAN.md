# DREAM THEATER — MORS — 微分トポロジー・Morse理論・ハンドル（14講）

2026-11-29 分冊・詳細設計。全14講の実装・追跡監査と系列完了処理を実施。元の[一般化Poincaré横断ルート](../plans/DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)のID・講数を維持する。

## 1. 入口・到達点

入口候補: GEO1–9、ATOP1–3,10–22,26（必要箇所）、VAR11–12（変分法の既習部分）。

GEOの直接前提が揃えばMORS1から先行可。交叉・Morse複体はATOPの対応章を待つ。[CBO](../plan_done/DREAM_THEATER_COBORDISM_THEORY_PLAN.md)、[SURG](../plans/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md)、[TOP4D](../plan_done/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md)へ接続。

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
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。設計時点の文献調査は公開目次・概要を中心とする。各実装章の引用境界と適用条件は各章の本文・査読記録を参照する。外部引用定理そのものの独立再証明は本系列の完了条件には含めない。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装に伴い plans_progress へ移動し、全講の完了処理に伴い plan_done へ移動。進捗は [MORS 系列 manifest](../dream-theater-series/MORS.yaml) を正本とする。未実装章は公開目次へ登録しない。

## 系列完了記録（2026-11-30）

- MORS1–14 の実章・chapter metadata・公開科目目次と系列 manifest の14件を照合。全講 completed、後続 planned なし。実本文の演習は A56 / B52 / C14 の計122題、解答開始・終了 marker 各122。各講 A4/B3/C1 以上。章内・MORS系列内 anchor 参照372件を機械照合し欠落・先行章からの逆参照なし。
- MORS1–13 の個別追跡監査は [MORS1 #5090](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5090)、[MORS2 #5100](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5100)、[MORS3 #5106](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5106)、[MORS4 #5117](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5117)、[MORS5 #5125](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5125)、[MORS6 #5137](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5137)、[MORS7 #5140](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5140)、[MORS8 #5147](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5147)、[MORS9 #5158](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5158)、[MORS10 #5163](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5163)、[MORS11 #5174](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5174)、[MORS12 #5180](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5180)、[MORS13 #5196](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5196) の merged PR を再利用。今回のブランチ上の13本文 blob が各監査最終headの本文 blob と一致することを確認。再監査したと称さず、これらの証拠を系列横断照合に使用する。MORS14 の全件追跡監査と局所修正は本移動のPR本文を参照。
- 系列内の証明接続：MORS1→2 の正則値・横断逆像、2→3→4→5 の埋め込み・法束・イソトピー、6→7→8 の Morse 局所形と正則帯、8→9→10→11 のハンドル付着・双対・交叉・相殺、12→13 の境界・ホモロジー比較、14→11 の幾何的一点条件の適用を区別。MORS14 は MORS11 の証明を逆向きに使うのではなく、相殺定理の仮定を作る方法を後から与える。
- CBOへの接続は中間境界次元 d=n−1、p=k、q=n−k−1、p,q≥3 の十分条件（n≥7 かつ 3≤k≤n−4）。余次元2を含む h-cobordism の境界事例は CBO6 の責務とし、MORS14 から一般の n≥6 の結論を誤推論しない。TOP4Dでは d=4 の一般位置の障害を使用する。
- manifest の plan と横断ルート・依存マップ・CBO・TOP4D の直接参照を同じPRで更新。共通 routing と公開目次の章順は維持。CIは本移動のPR統合結果で確認する。
- 査読主体は各PRの記録に従う。今回の系列横断確認とMORS14監査は同一ChatGPT担当者であり、第三者独立査読ではない。実ブラウザでの目視は今回未実施（新規図・SVG変更なし）。外部引用の一般位置・適合化の原証明全件の再証明は範囲外。
