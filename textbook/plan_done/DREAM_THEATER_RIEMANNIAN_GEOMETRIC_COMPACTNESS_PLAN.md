# DREAM THEATER — RCG — Riemann幾何・幾何解析のコンパクト性（8講）

2026-11-29 分冊。2026-11-30 全8講実装・系列完了処理。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: GEO12–19、GA1–7、VAR4–8、GPDE、NPCGは必要箇所のみ。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| RCG1 | 曲率テンソル・Ricci・断面曲率の規約と次元3の恒等式 | GEO12–19の曲率章 | 曲率作用素と符号、Ricci縮約、次元3の曲率恒等式を直交基底の対称性から証明。 | 定曲率・S²×Rの断面曲率、Ricci、R。 |
| RCG2 | 測地線・距離関数・cut locusの障害とHessian比較 | RCG1、GEOの測地線 | 指数写像・cut locus・距離の滑らかさ、第二変分のindex formからHessian比較。必要なJacobi方程式を先に導入しRCG3で再利用。 | 球面対蹠点、双曲空間の距離Hessian、cut locus図。 |
| RCG3 | Jacobi場とRiccati方程式・Laplace比較 | RCG2 | JacobiテンソルJとS=J'J^{-1}、Riccati式とtrace、Cauchy–SchwarzでLaplace比較。共役点前の可逆性。 | 平坦・球・双曲でJ,Sを解く。 |
| RCG4 | Bishop–Gromov体積比較・スケールと下限 | RCG3 | 極座標JacobianとLaplace比較、cut timeを含む積分からBishop–Gromov単調性。Ricci下界・完備性・等号条件。 | 球体積比とスケール。 |
| RCG5 | 単射半径・共役半径・Cheeger型下界の証明責務 | RCG2–4 | 単射半径と共役半径、Klingenberg型補題・Cheeger–Gromov–Taylor評価の仮定。短測地ループと体積・曲率の関係。 | 薄い平坦トーラス、体積下界の役割。 |
| RCG6 | 局所Sobolev・等周・調和座標と正則性 | RCG4–5、GA/GPDEのSobolev・楕円評価 | 局所Sobolevのスケール、調和座標でRicciの主部、調和半径の仮定と楕円正則性。 | 平坦座標と非調和座標、一様楕円性。 |
| RCG7 | pointed Cheeger–Gromov収束・幾何的コンパクト性 | RCG5–6 | pointed収束の埋込みとpullback、曲率導関数・基点単射半径から局所被覆・Arzelà–Ascoli・対角抽出。調和半径等の入力を明記。 | 拡大球の平坦極限、崩壊トーラス、GHとの違い。 |
| RCG8 | スケール変換・曲率導関数・pointed極限の例 | RCG7、RCG1/4 | 計量λgの距離・体積・曲率・導関数のスケールを導出、基点正規化・極限条件。 | 球・円柱の拡大列、単射半径不足例。 |

## 2. 証明契約・依存

比較・単射半径評価・幾何コンパクト性の核心を閉じる。一般CAT(0)比較と混同しない。

GEO/GA/GPDE/VARから先行可。RFLの比較・非崩壊・コンパクト性への入力。

## 3. 文献と割付け

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| Ricci | [Topping, Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/)、[Chow–Knopf](https://doi.org/10.1090/surv/110)、[Chow–Lu–Ni](https://doi.org/10.1090/gsm/077) | DeTurck、最大値原理、pinching、Shi、Hamilton compactnessを先に整備 |

| 担当 | 参照する箇所（実装時に版・節を固定） |
|---|---|
| RCG1–8 / RFL1–16 | Topping、Chow–Knopf、Chow–Lu–Ni：comparison、injectivity、convergence、evolution equations、maximum principles、derivative estimates |

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

2026-11-29：初回実装に伴い本PLANをplans_progressへ移動し、[RCG系列manifest](../dream-theater-series/RCG.yaml)とRCG1の公開索引を登録。RCG1の直接prerequisiteはGEO16とし、RCG2以降の章・公開目次は実装時に追加する。

## 系列完了記録（2026-11-30）

- RCG1–8 の章本文・chapter.yaml・knowledge.yaml と系列 manifest を確認。全8講 completed、knowledge coverage complete、公開目次に全8講の実在リンク、全67演習（A32/B27/C8）と詳細解答を確認した。
- RCG1–7 の追跡査読記録: [RCG1 #5132](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5132)、[RCG2 #5144](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5144)、[RCG3 #5151](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5151)、[RCG4 #5157](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5157)、[RCG5 #5166](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5166)、[RCG6 #5176](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5176)、[RCG7 #5183](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5183)。現行本文と査読headのblobを比較し、RCG3・7の後続差分は記法・表示・説明の補足で主要主張・演習IDを保持していることを確認した。
- [RCG8 の追跡監査・系列完了PR #5197](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5197) で曲率の定数倍変換、単射半径、基点正規化、比較写像と崩壊例および全8解答を検算し、初出記号、成分計算、偏微分、積接続、参照の説明を補強した（同一担当者の査読）。
- RCG4 の体積比較・倍率、RCG5 の非崩壊と単射半径、RCG7 の滑らかなコンパクト性と RCG8 の正規化を接続する。RFL1/14 への入力はこれらの仮定付き結果であり、Ricciフローの発展方程式・Shi評価・時空間コンパクト性はRFL側の責務とする。
- PLANの移動と系列manifest、横断ルート、依存マップの直接参照の更新は同じPRとし、必須CI通過をマージ条件とする。外部入力の原典全証明の第三者再査読は実施していない。
