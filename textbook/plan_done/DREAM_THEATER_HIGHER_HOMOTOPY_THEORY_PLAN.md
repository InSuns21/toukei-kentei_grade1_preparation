# DREAM THEATER — HTOP — 高次ホモトピー理論（14講）

2026-11-29 分冊・詳細設計。HTOP1実装に着手。元の[一般化Poincaré横断ルート](../plans/DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)のID・講数を維持する。

## 1. 入口・到達点

入口候補: ATOP1–42（独立PLAN、必要箇所のみ）、CATB7必要部分。

[ATOP](../plan_done/DREAM_THEATER_ALGEBRAIC_TOPOLOGY_PLAN.md)の該当章を先に確認。HTOP6を[M3T](../plans_progress/DREAM_THEATER_THREE_MANIFOLD_TOPOLOGY_PLAN.md)11の入力とし、HTOP1–6を[CBO](../plans/DREAM_THEATER_COBORDISM_THEORY_PLAN.md)へ、HTOP7–14を[SURG](../plans/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md)へ接続。

## 2. 各講の中心問い・証明責務・演習設計

以下の直接前提は候補。前講全体を機械的に必修にせず実装時に必要結果を確認する。

| 講義ID | 中心問い | 直接前提候補 | 導入順・核心証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| HTOP1 | 相対ホモトピー群・完全列・基点と作用 | ATOP4,6,8,18 | 円板対の写像・境界写像・基点変更を定義し完全性を代表元で証明。相対一次の基点付き集合・相対二次の非可換性を分ける | (D²,S¹)の境界、相対群の図 |
| HTOP2 | ファイブレーションとホモトピー持上げ・長完全列 | HTOP1,ATOP5 | 持上げ性を定義しファイバーの長完全列を構成、完全性をホモトピーで確認 | 積束と被覆、持上げ正方形 |
| HTOP3 | Hopfファイブレーションと球面の低次ホモトピー群 | HTOP2,ATOP23,GBG2,MORS1 | S¹→S³→S²の局所自明化と長完全列からπ₂(S²),π₃(S²)を計算。π₂(S³)=0は滑らかな近似とSardによる像の点回避（基点固定近似補題を本講で証明、SardはMORS1の既出定理）で先に示す。Hopf写像・局所表示はGBG2を再利用し、三次元球面の自己写像の分類にはMilnor §7のHopf写像度分類定理を明示引用して基点固定化と加法性を導く。胞体近似はHTOP4で一般化 | Hopf繊維と生成元 |
| HTOP4 | CW近似・胞体近似・相対CW対 | ATOP22,HTOP1 | 相対CW対・胞体近似を定式化し骨格ごとの延長を示す。CW近似の構成と弱同値を区別 | Sⁿの低次群消滅、骨格図 |
| HTOP5 | Whitehead定理・弱ホモトピー同値 | HTOP1,4 | 弱同値から写像円柱の相対群消滅、胞体ごとの延長でホモトピー逆を構成 | 非CWでの適用不可、円柱図 |
| HTOP6 | Hurewicz定理と単連結ホモロジー球面の判定 | HTOP4–5,ATOP16,26 | 最初の非消滅次数でのHurewicz同型をCW鎖との対応で示す。単連結整数ホモロジー球面から帰納で連結性、次数1写像とWhiteheadで同値 | Sⁿ、CP²との比較。M3T11のπ₃入力 |
| HTOP7 | ホモトピー余ファイブレーション・写像錐・懸垂 | HTOP4–6 | 包含の余ファイブレーション性、写像錐・懸垂、Puppe列を構成。群になる次数を明示 | 次数m写像の錐、Moore空間 |
| HTOP8 | Blakers–MasseyとFreudenthal懸垂定理の適用条件 | HTOP1,6–7 | Blakers–MasseyとFreudenthalの連結性・同型/全射範囲を正確引用し懸垂写像へ適用 | S²の安定範囲、境界次数の反例 |
| HTOP9 | 安定ホモトピー群・スペクトルの入口 | HTOP7–8 | 懸垂による直系と安定群、スペクトルの構造写像を定義。安定範囲の導出を示す | π₀安定球面群、非安定との差 |
| HTOP10 | スペクトル系列のフィルトレーション・収束・低次数計算 | CATB7,ATOP29,HTOP7 | 有界フィルトレーションからE₀,E₁、微分の次数、E∞と随伴次数を導出。拡大問題を区別 | 二段フィルトレーションの手計算 |
| HTOP11 | Serreスペクトル系列と球面ファイブレーションの例 | HTOP2,10 | Serre列の係数系と収束を引用、球面束で非零微分と拡大を計算 | Hopf束・積束のE₂表 |
| HTOP12 | Eilenberg–Mac Lane空間・Postnikov塔 | HTOP4–6,11 | K(A,n)の表現性・Postnikov切断を定式化、k不変量が段の接着を支配する仕組み | K(Z,1),K(Z,2)、塔の図 |
| HTOP13 | ベクトル束の分類空間・安定束・KO理論の入口 | GBGの束,HTOP4,9 | Grassmannian分類を引用し安定化とGrothendieck群、実複素の区別を導出 | 円周の実直線束、KOの低次例 |
| HTOP14 | J準同型・安定ホモトピーと球面の微分構造への接続 | HTOP9,13 | 直交群の作用からJ写像を定義し安定化との整合を示す。像の一般計算は引用 | framed球面、SURG15への入力 |

## 3. 証明契約

| 系列 | 本文・canonical dependencyで閉じる核心 | 外部定理として許容する明確な停止線 |
|---|---|---|
| HTOP | 相対群、完全列、Whitehead/Hurewiczから球面判定、Hopfの計算、スペクトル系列の例 | Freudenthal、Blakers–Massey、一般Serre spectral sequenceの構成・収束の深い部分、安定ステムの大規模計算 |

## 4. 標準文献と設計校正

| 系列 | 文献 | 設計判断 |
|---|---|---|
| HTOP | [Hatcher, Algebraic Topology Ch.4](https://pi.math.cornell.edu/~hatcher/AT/ATchapters.html)、May, A Concise Course in Algebraic Topology | 相対群→Whitehead/Hurewicz→安定化。全高次ホモトピー群計算は対象外 |

標準書の構成・公開講義の範囲を踏まえ、上表の担当を固定する。

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

HTOP1：実装対象。円板と境界円の巻き数計算のため ATOP6、相対二次の非可換例のため ATOP8 を直接前提に追加し、ATOP5 は ATOP6 の依存から到達する。

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録する。章・manifest・公開目次・DAGの先行登録はしない。


## 系列完了記録（2026-11-30）

HTOP1–14 の全講実装・追跡監査PRのマージを確認。manifest の全14講 completed、実在する各 index.md / chapter.yaml / knowledge.yaml の章ID・直接 prerequisite の一致、科目別公開目次14項目の一致を確認した。実本文の演習ID・解答markerの数は次表のとおりで、chapter.yaml の exercise_counts と一致する。HTOP1–14 の現行本文 blob は各追跡監査PRの最終headの本文と一致する。数理・読者粒度査読の詳細は各PRを正本とする。

| 講義 | 追跡監査PR | A | B | C | 詳細解答 |
|---|---|---:|---:|---:|---:|
| HTOP1 | [#5084](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5084) | 4 | 3 | 1 | 8 |
| HTOP2 | [#5095](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5095) | 4 | 3 | 1 | 8 |
| HTOP3 | [#5099](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5099) | 4 | 3 | 1 | 8 |
| HTOP4 | [#5107](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5107) | 4 | 4 | 1 | 9 |
| HTOP5 | [#5116](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5116) | 4 | 5 | 1 | 10 |
| HTOP6 | [#5124](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5124) | 4 | 4 | 1 | 9 |
| HTOP7 | [#5131](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5131) | 4 | 4 | 1 | 9 |
| HTOP8 | [#5139](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5139) | 4 | 4 | 1 | 9 |
| HTOP9 | [#5149](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5149) | 4 | 3 | 1 | 8 |
| HTOP10 | [#5155](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5155) | 4 | 3 | 1 | 8 |
| HTOP11 | [#5164](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5164) | 4 | 3 | 1 | 8 |
| HTOP12 | [#5173](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5173) | 4 | 3 | 1 | 8 |
| HTOP13 | [#5182](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5182) | 4 | 3 | 1 | 8 |
| HTOP14 | [#5192](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5192) | 4 | 3 | 1 | 8 |
| 合計 | 14講 | 56 | 48 | 14 | 118 |

HTOP1 の残存CI不合格（数式密度5段落）は #5084 で修正し、全5件のCI成功後にマージ。HTOP14 のループ積の誤式と滑らかな法フレーム・安定化の適用条件を #5192 で修正し、全5件のCI成功後にマージした。HTOP1の基点変更・群構造・絶対群の使用条件は HTOP14 の修正後本文との整合を確認した。

図の企画は、HTOP1の固定辺模式図・条件表、HTOP2の持上げ可換図式、HTOP3の局所積表示、HTOP4の骨格模式図と表、HTOP5の写像円柱の構成説明、HTOP8の安定範囲表、HTOP10–11の添字・ページの表、HTOP12の塔の図式など、実本文の数式・文字図・表・具体例で実現している。独立SVGファイルを要求する設計ではなく、今回新規画像・SVGの追加はない。各章の数理査読は既存PRを再利用したもので、系列全14講の全証明を今回改めて独立再証明したものではない。外部入力の原典全証明、第三者独立査読、公開サイト全ページの実ブラウザ再目視は実施していない。

完了移動では HTOP manifest と一般化Poincaré横断ルート、M3T、CBO、SURG の直接PLANリンクを同期する。別系列の講義status・計画内容は変更しない。共通ルーターの設定は変更不要。

全体CI初回のテキスト検証では別系列MORS14 B02の制御文字2箇所で不合格となった。mainでTeXコマンドの復元済みblob（ff6bd1c083f55d0f6a7ad69f63a042d0e3d02d80）を確認したため、HTOP側は別系列本文を変更せず統合CIを再実行する。
