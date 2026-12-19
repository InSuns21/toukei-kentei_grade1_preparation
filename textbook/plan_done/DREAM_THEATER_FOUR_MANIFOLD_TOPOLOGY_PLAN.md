# DREAM THEATER — TOP4D — 4次元位相トポロジーとFreedman理論（20講）

2026-11-29 分冊・詳細設計。2026-12-15 全20講の実装・系列完了監査。元の[一般化Poincaré横断ルート](../plans/DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)のID・講数を維持する。

## 1. 入口・到達点

入口候補: MORS、ATOP、M3T（Dehn surgery等）、CBOの定理境界、SURG1–4（高次元との比較）。

[MORS](../plan_done/DREAM_THEATER_DIFFERENTIAL_TOPOLOGY_MORSE_PLAN.md)・[M3T](../plan_done/DREAM_THEATER_THREE_MANIFOLD_TOPOLOGY_PLAN.md)の必要章からTOP4D1–6を先行可。[CBO](../plan_done/DREAM_THEATER_COBORDISM_THEORY_PLAN.md)と[SURG](../plans_progress/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md)の高次元理論は比較として利用。TOP4D13–18はgood groupと幾何的双対の条件を保持。Kirby図は向き・framing・線種・before/afterを明示し、絵だけで相殺を主張しない。

## 2. 各講の中心問い・証明責務・演習設計

以下の直接前提は候補。前講全体を機械的に必修にせず実装時に必要結果を確認する。

| 講義ID | 中心問い | 直接前提候補 | 導入順・核心証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| TOP4D1 | 閉向き付き4多様体・Euler標数・signature・交叉形式 | ATOP34–42 | 基本類とcup積から整数自由部分の交叉形式を定義、Poincaré双対でunimodularを証明 | CP²,S²×S²のχとsignature |
| TOP4D2 | unimodular形式・偶奇・hyperbolic form・E8の具体計算 | TOP4D1,整数格子 | 偶奇・符号数・unimodular性を区別、HとE₈の行列・行列式を計算 | 対角形式との比較 |
| TOP4D3 | spinと交叉形式・w2・Kirby–Siebenmann不変量の区別 | TOP4D1–2,GBG特性類 | w₂とWu公式の仮定からspin/偶形式の関係（単連結）を導く。KSは別の位相障害 | CP²とK3の判定 |
| TOP4D4 | 4次元ハンドル図・framed link・linking matrix | MORS8–9,M3Tの結び目基礎 | 0/1/2-handle図、framingとlinkingを導入し2-handlebodyの交叉行列を計算 | framed unknot、Hopf link |
| TOP4D5 | Kirby move・handle slide・cancelの図式と代数 | TOP4D4,MORS10–11 | Kirby slideで基底変更と合同変換、相殺の幾何条件を図で示す | 2×2行列と向き付きslide |
| TOP4D6 | 境界3多様体・Dehn surgery・homology sphere・Rokhlin不変量 | TOP4D4–5,M3TのDehn手術 | 境界のH₁をlinking行列の余核で計算。spin境界のRokhlin不変量とmod 16条件を引用 | ±1手術、lens space |
| TOP4D7 | 局所平坦埋込み・TOPとDIFF・wild embeddingの反例 | TOP4D1,MORS3–4 | 局所平坦な対の座標模型、wild embeddingとの違い、TOP/DIFFでのframingを区別 | 局所模型の図 |
| TOP4D8 | 浸入円板・交叉数・自己交叉・Whitney diskの障害 | TOP4D7,MORS14 | proper immersed disc、自己交点符号とWhitney円を定義し2+2=4の障害を計算 | 逆符号対でも円板内部が交叉する図 |
| TOP4D9 | kinky handle・符号付き木・Casson towerの有限段 | TOP4D8 | kinkの局所模型と符号付き木、次段の付着円を追う | 二段towerの木と断面 |
| TOP4D10 | Casson handleの無限塔・開集合・endの管理 | TOP4D9 | 入れ子のtowerと無限合併、endの意味を定義し有限段と区別 | 有限段の共通境界と無限枝 |
| TOP4D11 | Casson handle定理：位相的標準開2ハンドルと滑らかな主張の差 | TOP4D10 | Casson handleが標準開2-handleと相対的に同相になる定理を正確引用。微分同相は結論にない | 標準開ハンドルとの比較 |
| TOP4D12 | capped grope・capsの交叉・height raisingの構成 | TOP4D8–10 | gropeの段・cap・交叉と高さ上げを模型で説明し埋込み条件を区別 | 高さ2のgrope、cap交叉図 |
| TOP4D13 | 円板埋込み定理の仮定・代数的双対球面・good group | TOP4D8,12 | good group、framed algebraic dualと群環交叉条件、埋込み円板と幾何的双対の結論を原典で固定 | π=1の例、一般群への誤適用 |
| TOP4D14 | 円板埋込み定理の核心 I：grope／towerへの還元 | TOP4D12–13 | Powell–Ray–Teichnerの高さ上げ・二重点ループ制御・towerへの還元を研究講読。必要補題を明記 | 段ごとの仮定台帳 |
| TOP4D15 | 円板埋込み定理の核心 II：無限構成・局所平坦性と幾何的双対 | TOP4D11,14 | 無限構成と局所平坦性、幾何的双対球面の確保を原典の定理/補題に沿って区別 | 代数的双対だけでは不足する図 |
| TOP4D16 | 4次元topological surgeryと5次元topological h-cobordismの適用条件 | TOP4D13–15,CBO10,SURG11 | good群の4次元TOP手術・5次元TOP s-cobordismの入力を引用し適用条件を追う | smooth 5次元との比較 |
| TOP4D17 | Freedmanの存在定理：unimodular form・KSの整合 | TOP4D2–3,16 | 単連結閉TOP多様体の形式実現とKS制約、偶形式/奇形式の分岐を正確に引用 | H,E₈の許容性 |
| TOP4D18 | Freedmanの分類・一意性：単連結閉位相4多様体 | TOP4D17 | 向き付き単連結閉TOPの交叉形式とKSによる分類の仮定、存在と一意性を分ける | CP²とS²×S²の識別 |
| TOP4D19 | ホモトピー4球面の交叉形式0・KS=0・S^4同相の導出 | TOP4D18,HTOP6 | ホモトピー4球面から単連結・H²=0・signature=0を導き、偶形式に対するFreedmanのKS合同式からKS=0を得て分類をS⁴へ適用 | 位相同相と微分同相の違い |
| TOP4D20 | E8多様体・滑らかさの障害・高次元の手術との比較 | TOP4D17–19 | E₈形式のsignatureとKS、Rokhlin/滑らかさ障害の仮定を照合 | E₈多様体と滑らかなK3の比較 |

## 3. 証明契約

| 系列 | 本文・canonical dependencyで閉じる核心 | 外部定理として許容する明確な停止線 |
|---|---|---|
| TOP4D | 交叉形式の計算、Kirby movesの局所例、Whitney disk障害、Casson towerの有限段、disk embeddingの正確な仮定、Freedman分類からS^4の論理 | 無限Casson handleの全位相認識・disk embedding theorem・Freedman分類の原論文完全証明は外部入力として明示し、核心構成と依存関係を研究講読する。完全自力証明を達成したとは称さない。good groupを全群と混同しない |

## 4. 標準文献と設計校正

| 系列 | 文献 | 設計判断 |
|---|---|---|
| TOP4D | [Gompf–Stipsicz, 4-Manifolds and Kirby Calculus](https://doi.org/10.1090/gsm/020)、[Freedman–Quinn, Topology of 4-Manifolds](https://www.jstor.org/stable/j.ctt7ztz2d)、[Powellのdisk embedding講義資料](https://www.maths.gla.ac.uk/~mpowell/freedmannotes.html)、[Powell–Ray–Teichner, The 4-dimensional disc embedding theorem and dual spheres](https://doi.org/10.1007/s00029-025-01069-y) | finite towerと無限Casson handle、代数的／幾何的双対の区別。現代の証明修正も反映 |

2025年のPowell–Ray–Teichnerの[公刊版](https://doi.org/10.1007/s00029-025-01069-y)を照合し、代数的双対から幾何的双対を得る結論とgood groupの役割を分ける。TOP4D16の5次元TOP s-cobordismもgood group条件付きの外部入力とする。

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録した。全20講の実装と系列監査を終え、本PLANをplan_doneへ移す。

## 系列完了記録（2026-12-15）

- TOP4D1–20は全講completed。60ファイル（本文・chapter.yaml・knowledge.yaml）、科目別目次20項目、章ID・前提の一致、knowledgeのcoverage、全161演習（A80/B61/C20）と161詳細解答の実在を照合。TOP4D13のみB4題、他講はB3題。
- TOP4D1–17および19の既存追跡監査、TOP4D18の区分Cの新規執筆査読のマージ済み本文blobと今回の作業ブランチの本文blobが一致。TOP4D18は別個の追跡監査を実施したとは記録しない。TOP4D20は今回の追跡監査・局所修正。既存の査読証拠を再利用し、先行19講の全証明を今回再証明したわけではない。
- 証明責務の境界は第3節を維持：Casson handle認識、disk embedding、5次元TOP s-cobordism、Freedman分類、Donaldson等の深い外部定理は既存の原典引用・仮定照合と適用を学習対象とし、外部定理の全原証明の独立再構成を完了とはしない。
- 科目別公開目次と共通ルーティングは維持し、系列manifestと判明した直接PLAN参照を移動先へ更新。最終統合の必要CIはこの完了処理PRのチェック欄を正本とする。査読主体は同一AI担当者による既存査読記録と今回の照合であり、新たな第三者独立査読・実ブラウザ目視は行っていない。

| 講義 | 査読記録 |
|---|---|
| TOP4D1 | [#5469](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5469)（追跡監査） |
| TOP4D2 | [#5481](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5481)（追跡監査） |
| TOP4D3 | [#5496](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5496)（追跡監査） |
| TOP4D4 | [#5499](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5499)（追跡監査） |
| TOP4D5 | [#5514](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5514)（追跡監査） |
| TOP4D6 | [#5523](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5523)（追跡監査） |
| TOP4D7 | [#5531](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5531)（追跡監査） |
| TOP4D8 | [#5542](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5542)（追跡監査） |
| TOP4D9 | [#5551](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5551)（追跡監査） |
| TOP4D10 | [#5565](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5565)（追跡監査） |
| TOP4D11 | [#5579](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5579)（追跡監査） |
| TOP4D12 | [#5587](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5587)（追跡監査） |
| TOP4D13 | [#5596](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5596)（追跡監査） |
| TOP4D14 | [#5606](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5606)（追跡監査） |
| TOP4D15 | [#5611](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5611)（追跡監査） |
| TOP4D16 | [#5625](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5625)（追跡監査） |
| TOP4D17 | [#5632](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5632)（追跡監査） |
| TOP4D18 | [#5630](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5630)（区分C） |
| TOP4D19 | [#5655](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5655)（追跡監査） |
| TOP4D20 | 本完了処理PRの追跡監査記録 |
