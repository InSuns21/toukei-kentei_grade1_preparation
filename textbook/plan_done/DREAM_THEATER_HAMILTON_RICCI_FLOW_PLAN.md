# DREAM THEATER — RFL — HamiltonのRicciフロー（16講）

2026-11-29 分冊。実装着手（2026-12-09）、系列完了（2026-12-11）。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: RCG、GA、EVOL、GPDE、NPDE4–7。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| RFL1 | Ricciフロー・定曲率空間・積計量・スケール | RCG1/8、GAの計量 | ∂tg=−2Ric、Einstein計量のODE、定曲率・積計量・放物スケール。 | 丸いS^nの消滅時刻、円柱の半径と曲率。 |
| RFL2 | 逆計量・体積要素・接続の変分 | RFL1、GEOの接続 | 一般変分hから逆計量・体積要素・Christoffelの変分を導きRicciフローへ代入。 | det微分、∂t dV=−R dV、定曲率で照合。 |
| RFL3 | 曲率テンソル・Ricci・スカラー曲率の発展 | RFL2、RCG1 | 曲率変分・Bianchi・共変微分交換からRicciとスカラー発展、動く枠で曲率作用素の二次項。 | ∂tR=ΔR+2‖Ric‖²、球・円柱のODE。 |
| RFL4 | 微分同相不変性と弱放物性 | RFL2–3 | Ricci線形化の主記号、Lie微分のgauge方向と退化、微分同相共変性。 | 平坦背景Fourier記号、純gaugeの核。 |
| RFL5 | DeTurck trick・strict parabolicity | RFL4 | 背景接続差からDeTurckベクトル場、Lie微分を加えた主部g^{ab}∂ab g、符号とpullback ODE。 | 平坦背景線形化、微分同相復元図。 |
| RFL6 | 短時間存在と一意性：準線形放物系の入力と復元 | RFL5、EVOL/GPDE/NPDE | 閉多様体の正定値初期計量、準線形強放物系の局所存在・一意性を正確引用。DeTurck復元とRicci側一意性に必要なgauge/調和写像熱流。 | 一様楕円性と半線形定理の不足。 |
| RFL7 | スカラー最大値原理・曲率下限 | RFL3/6、GPDEの最大値原理 | スカラー最大値原理とODE比較、‖Ric‖²≥R²/nから下限。非コンパクトは別仮定。 | 負の下限の積分、定曲率で等号。 |
| RFL8 | テンソル最大値原理・不変凸錐 | RFL3/7 | ベクトル束上の不変凸集合・平行移動・反応ODEの接錐条件からテンソル最大値原理。 | PSD錐の支持超平面、成分別適用の誤り。 |
| RFL9 | 3次元曲率作用素とHamilton–Ivey pinching I | RFL8、RCG1 | 3次元曲率作用素の固有値ODE、動く枠の規約、負の最小固有値とスカラー、Hamilton–Ivey領域。 | 定曲率・円柱・混合符号の反応項。 |
| RFL10 | Hamilton–Ivey pinching II：ODE barrier・例外領域 | RFL9 | 時間依存barrierの微分と場合分け、初期下限・対数の定義域・不変領域、高曲率極限の非負性。 | 負固有値と尺度変換後の評価。 |
| RFL11 | Shi導関数評価 I：局所化とBernstein法 | RFL3/7、RCG4/6 | Bochner型不等式とt‖∇Rm‖²+A‖Rm‖²、cutoffを用いる最大値原理。 | 時間・曲率スケールとcutoff交差項。 |
| RFL12 | Shi導関数評価 II：高階帰納・完全性 | RFL11 | 高階∇^m Rmの発展・積項・帰納重み、完全非コンパクトでの局所化条件。 | m=2の交差項、t^{-m/2}の指数。 |
| RFL13 | 延長条件と有限時間特異点・point picking | RFL6/11–12 | 曲率有界→高階評価→計量極限→延長。特異時刻列・point pickingの選択。 | Type I/II、球・円柱、曲率発散だけで型を決めない。 |
| RFL14 | Hamiltonコンパクト性定理：時空間極限と単射半径 | RFL12–13、RCG7–8 | Hamilton compactnessの共通時間区間・基点単射半径・曲率上界、空間収束・Shi・時空間抽出。 | 球のblow-up、崩壊の反例。 |
| RFL15 | Ricci soliton・自己相似解・丸い球と円柱 | RFL1/5/14 | gradient soliton方程式と自己相似解のpullback・スケール、shrinking/steady/expanding。 | Gaussian、丸い球、円柱への代入。 |
| RFL16 | Hamilton Harnack評価の主張・非負曲率・ancient解への接続 | RFL8/12/15 | Hamilton微分Harnackの非負曲率作用素・完備性等の仮定を引用、ancient解への時間始点の極限。 | Rの時間単調性、非負条件の役割。 |

## 2. 証明契約・依存

DeTurck、曲率発展、最大値、pinching、Shi、Hamilton compactnessの核心を閉じる。一般準線形放物系の定理は条件を確認した引用可。

RCGを前提とする。RFL6の準線形放物系は半線形EVOL6と区別し、局所存在の仮定を記録。PCPの解析へ接続。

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

初回実装で本PLANをplans_progressへ移動し、系列manifestと実装章の公開目次を登録した。進捗は[系列manifest](../dream-theater-series/RFL.yaml)を参照する。未実装章の本文・公開目次・DAGの先行登録はしない。

## 系列完了記録（2026-12-11）

- RFL1–16 の全講が実装済み。全136題（A64・B56・C16）の問題と詳細解答の対応を確認した。
- RFL1–15 の追跡監査記録（マージ済み）: [RFL1 #5312](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5312)、[RFL2 #5320](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5320)、[RFL3 #5331](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5331)、[RFL4 #5338](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5338)、[RFL5 #5345](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5345)、[RFL6 #5355](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5355)、[RFL7 #5361](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5361)、[RFL8 #5370](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5370)、[RFL9 #5385](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5385)、[RFL10 #5392](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5392)、[RFL11 #5405](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5405)、[RFL12 #5414](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5414)、[RFL13 #5422](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5422)、[RFL14 #5437](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5437)、[RFL15 #5446](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5446)。RFL16 は本移動と同一PRで追跡監査・局所修正を行う。既存の個別監査を再利用し、系列全16講の実ファイル・prerequisites・章間anchor・科目別公開目次を照合した。
- Hamilton の微分Harnack評価自体は原計画どおり外部定理として引用する。RFL16 は有限始点からの古代解への極限・経路比較・全演習を再計算した。原論文の全証明の再構成や、他系列の完了を本系列の完了条件にはしない。
- 移動に伴い系列manifestおよびFOUR FRONTIERS横断ルートの直接参照を更新する。
