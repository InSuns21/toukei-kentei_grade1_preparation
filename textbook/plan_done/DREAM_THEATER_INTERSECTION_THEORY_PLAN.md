# DREAM THEATER — CYC — 交叉理論と代数的サイクル（12講）

2026-11-29 分冊。2026-11-30 CYC1 実装に着手。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: AG2–3、CAG、ATOP28–37,41–42、GBG20–24。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| CYC1 | サイクル群・次元／余次元・有理同値・Chow群 | AG2–3 | cycle、関数のdivisor（非正規なら長さ）、有理同値、Chow群、次元添字と余次元。 | P¹の二点差、A¹/P¹のCH0、重複度。 |
| CYC2 | 主因子とCH^1・Picの同一視・滑らかさの必要性 | CYC1、AG3、CAG | Cartier/Weil因子、線束対応、滑らかな整多様体のCH¹≅Picを証明。 | P¹のO(d)、特異曲面、局所方程式の遷移。 |
| CYC3 | 固有pushforward・平坦pullback・次数と射影公式 | CYC1–2 | 固有pushforwardの体拡大次数と次元落ち、平坦pullbackの相対次元・長さ、有理同値との両立。因子版射影公式。 | P¹の有限写像、非支配成分、ファイバー多重度。 |
| CYC4 | 局所化完全列とホモトピー不変性の主張・計算 | CYC3 | 局所化完全列をcycleの閉包で証明、ベクトル束のホモトピー不変性の証明入力を特定。 | A^n/P^nの開閉分解、CHの帰納計算。 |
| CYC5 | Cartier因子との交叉・AG3-13の局所長から一般構成 | CYC2–4、AG3-13 | Cartier因子の交叉を線束で定義、包含される成分も扱い有理同値・射影公式を証明。 | 接線と横断の局所長、自己交叉。 |
| CYC6 | ベクトル束・射影束公式・ChowのChern類 | CYC5、GBG20–24 | 射影束公式の生成元・関係式、線/商の符号規約、Chern類と分裂原理からWhitney和。 | O(a)⊕O(b)のChern多項式、P¹束のpushforward。 |
| CYC7 | 正則埋込み・法束・正規錐 | CYC3/6、AGの正則列 | 正則埋込み・I/I²、associated gradedから法錐、正則列なら法束との同型。 | 座標部分空間、非正則例、錐と束の図。 |
| CYC8 | 変形による法錐とGysin写像の構成 | CYC4/7 | blow-upで変形空間を構成、一般ファイバーX・特殊ファイバー法錐、specializationと逆ベクトル束pullbackでrefined Gysin。 | A²の原点、零切断の自己交叉、変形図。 |
| CYC9 | 対角埋込みによる滑らかな多様体の交叉積・余次元 | CYC6/8 | 対角正則埋込み・外積とGysinで交叉積、結合・可換・単位は整合補題を明示して証明。 | P²の直線²、P¹×P¹、非横断の補正。 |
| CYC10 | 複素サイクルの基本類・Gysin・cycle class写像と積の整合性 | CYC9、ATOP34–37/41–42、CAG | 複素向き・基本類・双対、特異部分の基本類、有理同値の消失とGysin/積の整合。 | P²の曲線次数、積、余次元2p。 |
| CYC11 | 代数的／ホモロジー的／数値的同値と対応の合成 | CYC9–10 | 有理→ホモロジー→数値同値、対応の積とpushforwardで合成、対角の恒等性。逆含意は主張しない。 | 曲線の次数0因子、P¹の対応合成。 |
| CYC12 | 射影空間・積・曲面・blow-upのChowとコホモロジー比較 | CYC4/6/9–11 | 射影空間・積の環、滑らかな中心のblow-up公式の仮定と証明入力、例外因子の自己交叉。 | Bl_p P²のH,E交叉行列とP¹×P¹。 |

## 2. 証明契約・依存

Chowの基本演算、滑らかな交叉積、cycle classの型を構成する。Fultonの全一般性は引用境界。

AG3-13の局所長を再利用し、ATOPの積・双対の必要章を確認。HCPへのcycle classを担当。

## 3. 文献と割付け

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| 交叉 | [Fulton, Intersection Theory](https://link.springer.com/book/10.1007/978-1-4612-1700-8) | Chow群・proper/flat/Gysin・対角交叉。全21章の翻案をしない |

| 担当 | 参照する箇所（実装時に版・節を固定） |
|---|---|
| CYC1–12 | Fulton, Intersection Theory：rational equivalence、divisors、vector bundles、normal cones、deformation、refined intersection、cycle map |

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録する。章・manifest・公開目次・DAGの先行登録はしない。

## 完了記録（2026-12-08）

**状態：done。** CYC1–12の全12講が実装済み。予定講義は終了した。系列manifestを進捗の正本とする。

- 系列manifest、各講の本文・chapter.yaml・knowledge.yaml（計36ファイル）、科目別公開目次12項目を照合。全97題（A48/B37/C12）に詳細解答があり、各講で最低数A4/B3/C1を満たす。本文のformal statement 94件、proof block 55件、solution block 97件を確認した。CYC内および同一章への明示的な参照リンク534箇所の対象アンカーが実在し、系列内の他章への参照はすべて先行講である。
- CYC1–12の追跡監査（CYC12は区分C新規執筆時の全件査読も実施）を下記のマージ済みPRで確認。各PRのマージコミット時の本文blobと完了処理時点の現行本文blobが全12講で一致し、各PR最終headの5系統のCI（textbook、concepts、exercises、terminology、Pages assembly）も成功を確認した。既存査読を再利用し、完了処理で全証明を改めて独立再証明したとはしない。

| 講 | 査読記録 |
|---|---|
| CYC1 | [#5204](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5204)（追跡監査） |
| CYC2 | [#5208](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5208)（追跡監査） |
| CYC3 | [#5220](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5220)（追跡監査） |
| CYC4 | [#5224](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5224)（追跡監査） |
| CYC5 | [#5234](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5234)（追跡監査） |
| CYC6 | [#5240](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5240)（追跡監査） |
| CYC7 | [#5247](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5247)（追跡監査） |
| CYC8 | [#5255](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5255)（追跡監査） |
| CYC9 | [#5263](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5263)（追跡監査） |
| CYC10 | [#5272](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5272)（追跡監査） |
| CYC11 | [#5280](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5280)（追跡監査） |
| CYC12 | [#5293](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5293)（追跡監査）、[#5286](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5286)（新規執筆・区分C） |

### 系列内の証明・依存と接続の監査

- CYC1–3：局所長による位数、有理同値、余次元1の因子、固有押し出しと平坦引き戻しの降下を接続。AG3-13の局所長をCYC1・5で再利用し、体次数・次元落ち・平坦逆像の重複度を区別する。
- CYC4–6：局所化、ベクトル束のホモトピー不変性、線束との交叉のChow群への降下を射影束公式の入力として接続。階数rの束のpullbackは次元をr上げ、商直線の射影束の相対次元はr−1、交叉演算は次元を1下げる。CYC4の一般ホモトピー不変性は外部定理として導入し、CYC6の内部証明を先取りして仮定する循環を作らない。CYC6のChern演算とWhitney和は商直線規約を維持する。
- CYC7–9：正則列の随伴次数環と法束、法錐への変形と特殊化、束pullbackの逆によるrefined Gysinの構成を接続。長さrの正則埋込みでCH_dからCH_{d-r}へ移り、滑らかなn次元の対角に適用すると余次元が加算される。一般のGysin整合性はFultonの定理として引用し、Chow環の公理をその入力から導出する。
- CYC10–12：複素向き・局所有限基本類・Poincaré双対性によるcl_X: CH^p(X)→H^{2p}(X^{an};Z) と積の整合性を確認。CYC11は有理→代数的→ホモロジー的→数値的同値の一方向の含意と対応合成を扱う。CYC12はCYC6の射影束公式・CYC7の法束・CYC9の交叉環・CYC10の比較を用い、余次元rの滑らかな中心に対しE=P(N^∨)、法束O_E(−1)、Chow分解の追加項CH^{p-l}(Z)（1≤l≤r−1）を導く。一点ブローアップの交叉行列diag(1,−1)と整数係数比較を確認する。
- HCPへの接続：現行HCP PLANのHCP1・4はCYC10のサイクル類写像とCYC9の積、HCP5はCYC12の射影空間・積・曲面の具体計算、HCP7・8はCYC10–11のホモロジー的同値・代数的同値を前提とする。CYCは整数係数特異コホモロジーへの写像・環準同型性と同値関係を担当し、(p,p)型の証明、Hodge予想、Abel–Jacobi写像、Griffiths群、曲線積のJacobian間Homの追加理論はHCP側の責務とする。HCPの未実装をCYCの完了条件とはしない。
- 外部入力（一般のホモトピー不変性、局所代数の相互律、一般のGysin整合性・比較、超過交叉公式等）は該当講に出典・適用箇所と引用境界を明示する。原典の全一般性の独立再証明は本PLANの対象外。第三者独立査読・実ブラウザ全ページの再目視は本完了処理では実施していない。新規図・SVGおよび講義本文の変更なし。公開確認は目次とマージ済みPages assembly検証に基づく。
- 本PLANをplan_doneへ移動し、CYC manifestのplanとFOUR FRONTIERSの参照を同期する。共通ルーター、他系列status、公開目次、章本文、knowledge DAGは変更しない。

- 完了処理中に並行マージされたCYC12追跡監査 #5293 を取り込んで査読証拠を更新した。現行本文と同PRマージ時blobは一致し、最終head 95d90405aa5f89e75092e4ae38b70e4a5a707931 の5 CIが成功。一般曲面の次数評価の参照・法束の導入・整数基底の中間式を補強したことを確認し、CYC12の現行47件の系列内・同章参照を再照合した。講義数、演習数、formal statement・proof block数は不変。
