# DREAM THEATER — CBO — コボルディズムとh/s-cobordism（12講）

2026-11-29 分冊・詳細設計。第1講実装着手、2026-12-12 全12講の系列完了監査。進捗は[系列manifest](../dream-theater-series/CBO.yaml)を参照。元の[一般化Poincaré横断ルート](../plans/DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)のID・講数を維持する。

## 1. 入口・到達点

入口候補: MORS、HTOP1–6、ATOP16–22,28–37,42（必要箇所）。

[MORS](../plan_done/DREAM_THEATER_DIFFERENTIAL_TOPOLOGY_MORSE_PLAN.md)14の次元制約と[HTOP](../plan_done/DREAM_THEATER_HIGHER_HOMOTOPY_THEORY_PLAN.md)1–6を確認。W≥6、境界≥5、n≥6の球面に適用。ただし MORS14 の十分条件は付着球・ベルト球がともに3次元以上であり、中間境界が5次元の場合や片方が2次元の場合を含まない。これら余次元2の事例で必要となる補集合の基本群・円板と標構の処理は CBO6 で別途証明する。n=5は[SURG](../plans/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md)12の別責務。

## 2. 各講の中心問い・証明責務・演習設計

以下の直接前提は候補。前講全体を機械的に必修にせず実装時に必要結果を確認する。

| 講義ID | 中心問い | 直接前提候補 | 導入順・核心証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| CBO1 | コボルディズム・向き・境界・積・同値関係 | MORS5,9,ATOP34 | 向き付き境界と貼り合わせを定義、積・逆向き・同値関係を構成 | 円筒とpair of pants |
| CBO2 | 相対ハンドル分解とホモトピー同値の条件 | CBO1,MORS8–9 | 相対ハンドル複体と両境界包含、相対群/ホモロジーの条件を区別 | 積への相殺対追加 |
| CBO3 | 単連結h-cobordismの相対鎖複体・acyclic性 | CBO2,HTOP5–6,ATOP18 | 包含の同値から相対鎖のacyclic性、単連結CW対での逆向きの条件 | 短完全な自由鎖の計算 |
| CBO4 | 低指数ハンドルの消去・連結性の制御 | CBO2–3,MORS11,14 | 0/1・双対低指数の除去に必要な連結性と幾何的手順を示す | ハンドル次数の台帳 |
| CBO5 | 交叉行列を単位行列へ：整数基本変形とhandle slide | CBO3–4,MORS10 | 自由Z鎖の分裂と基底変更を導出しslideに対応付ける | Smith標準形、相殺可能な行列 |
| CBO6 | Whitney trickで代数的交叉を幾何的交叉にする条件 | CBO5,MORS14 | 代数交叉の逆符号対にWhitney円板を作る条件、framingと内部の回避を確認。MORS14の両球3次元以上と余次元2の事例を区別し、後者に必要な補集合の基本群・円板の処理を証明 | 交点対消去、Wの次元を追う |
| CBO7 | 相殺の実行とSmaleのh-cobordism定理（Wの次元6以上） | CBO4–6,MORS11 | 低指数除去→行列単位化→幾何交叉→相殺→積を証明。W≥6を各段で確認 | 相対ハンドル台帳、5次元への誤適用 |
| CBO8 | 非単連結の場合：群環の交叉係数と基点の道 | CBO2,5,ATOP4–9 | 基点への道と群環係数、向きと群元積の規約を定め交叉行列を計算 | Z[π]の係数変更 |
| CBO9 | Whitehead torsion・K1・Wh群と計算例 | CBO8,CATB7 | 基底付きacyclic複体のtorsion、K₁とWhへの商、基底変更公式を導出 | 単位行列と非自明候補の差 |
| CBO10 | s-cobordism定理・torsion零の条件・実現の引用境界 | CBO7–9 | s-cobordismの次元・torsion零・実現の定理を正確引用し単連結版との関係を示す | Wh(1)=0、積の判定 |
| CBO11 | ホモトピー球面から二円板の貼り合わせへ（n>=6） | CBO7,HTOP5–6 | ホモトピー球面の二円板除去、van Kampenと切除/双対から両包含の同値を導出しh-cobordism適用 | 穿孔球面と境界次元 |
| CBO12 | Alexander trick・位相同相の結論・滑らかな延長の限界 | CBO11 | 境界同相の放射状延長を構成し連続性・逆写像を確認、滑らかさは別問題 | 円板貼り合わせと原点の微分 |

## 3. 証明契約

| 系列 | 本文・canonical dependencyで閉じる核心 | 外部定理として許容する明確な停止線 |
|---|---|---|
| CBO | 単連結smooth h-cobordismをMilnorの順に相対ハンドル、行列、Whitney、相殺から再構成。W>=6、境界>=5。n>=6球面の証明 | 一般s-cobordismの全実現・分類、K理論一般。引用しても単連結証明は省略しない |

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

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録する。章・manifest・公開目次・DAGの先行登録はしない。

## 系列完了記録（2026-12-12）

- 全12講が実装済み。系列 manifest と科目別公開目次（`textbook/dream-theater-toc/050_幾何系/056_cobordism-theory.md`）、各章の chapter/knowledge の直接前提、演習数を照合。全109題（A48/B49/C12）に詳細解答、本文内 proof block 50件。系列内・章内 anchor リンク328箇所の参照先を照合し欠落・後続章参照なし。
- CBO1–11 の追跡監査記録（PR #5421, #5432, #5444, #5453, #5460, #5471, #5485, #5489, #5505, #5512, #5519）は全てマージ済み。現行の各 index.md の blob SHA は各監査PRの最終変更ファイルと一致。CBO12 は新規実装PR #5520 に続き、放射状延長・商空間・原点での微分可能性・全9解答を再計算して局所補強した。系列完了PRの査読記録を参照。
- CBO2–7 の相対ハンドル・鎖複体・低指数消去・行列単位化・Whitney 円板・幾何的相殺を経て、全体の次元6以上で Smale の単連結版へ接続。CBO8–10 は群環・Whitehead torsion と一般の s-cobordism の引用境界を保持。CBO11 の二円板表示を CBO12 の Alexander trick に接続し、n>=6 の位相同相を得る。滑らかな延長の一般的存在は主張しない。n=5 および滑らかな分類は SURG の別責務。
- 今回の系列監査は既存各章の査読記録と現行版の同一性、章間接続、公開索引を照合する方式で、CBO1–11 の全証明を今回改めて独立に再証明したものではない。第三者独立査読・実ブラウザの視覚確認は実施していない。外部引用定理の証明は当初の引用境界のまま。
- 完了移動は manifest と直接参照を同時に更新する。統合結果の必須CI通過をマージ条件とする。
