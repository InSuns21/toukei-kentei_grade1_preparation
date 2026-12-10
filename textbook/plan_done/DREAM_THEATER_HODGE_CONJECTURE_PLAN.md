# DREAM THEATER — HCP — Hodge予想と発展Hodge理論（12講）

2026-11-29 分冊。2026-12-10 全12講実装・系列監査完了。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: HOD1、CAG1-05〜10、CYC、ATOP、DEF1-12〜13（変動のみ）。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| HCP1 | 有理Hodge類・Tate twist・予想の同値定式化 | HOD1-11/13/15、CYC10 | 純Hodge構造・Tate twist・有理Hodge類、cycle classが(p,p)型の理由、予想の全射形。 | 曲線・P¹×P¹のdiamond、有理構造。 |
| HCP2 | 指数完全列・Picard群・第一Chern類 | HCP1、CAGのGAGA、CMの層 | 指数列の局所対数から完全性、H¹(O×)→H²(Z)とc1規格化。 | P¹の遷移関数z^d、2πi、層と大域全射の差。 |
| HCP3 | Lefschetz (1,1)定理：指数列・Hodge分解・GAGAで閉じる | HCP2、HOD1、CAG | H²(Z)→H²(O)が(0,2)射影と対応、共役性から整数(1,1)類、GAGAで代数的線束。 | torsionを含む整数類、有理類の分母払い。 |
| HCP4 | Hard Lefschetzで複素次元3以下の全余次元を証明 | HCP3、HOD1-13、CYC9–10 | Hard Lefschetzで次元3のH²→H⁴、Q同型・型移動・超平面類の積から証明、端次数も確認。 | 次元4の中間次数では届かない理由。 |
| HCP5 | 曲線の積・射影空間・曲面の例と具体cycle class | HCP4、CYC12 | Künnethとcycle classで射影空間・曲面・曲線積、H¹⊗H¹はJacobian間Hom対応を条件付き引用。 | 対角・水平垂直因子、楕円曲線積。 |
| HCP6 | K3曲面のPicard格子・有理(1,1)とHodge数の区別 | HCP3/5、HOD1 | K3のHodge数・H²格子、Néron–Severi群、Picard数とh¹¹を区別。格子符号は定理明示。 | 偏極の平方、Picard数1と高Picard数。 |
| HCP7 | 中間Jacobian・Abel–Jacobi写像と積分の周期 | HCP1、CYC10–11 | homologically trivial cycleの境界鎖と周期差、filtrationから中間JacobianとAbel–Jacobiを構成。 | 曲線の点差と経路積分、鎖変更で周期差。 |
| HCP8 | Griffiths群・通常関数・有理同値より弱い不変量 | HCP7、CYC11 | Griffiths群（ホモロジー/代数同値）と有理同値、Abel–Jacobiは代数同値で一般に零ではない。通常関数と水平性の入力。 | 曲線の次数0因子、族の周期変化。 |
| HCP9 | 混合Hodge構造：重み・開曲線の具体例 | HCP1、ATOPの対の長完全列 | 重み・Hodge filtration、開曲線の留数列から重み1/2。一般存在は引用。 | P¹からr点、穿孔楕円曲線の次元。 |
| HCP10 | Hodge構造の変動・Hodge locus・Cattani–Deligne–Kaplanの適用境界 | HCP9、DEF1-12/13 | 局所系・Gauss–Manin・周期写像・Griffiths横断性、Hodge locusとCattani–Deligne–Kaplanを仮定付き引用。 | 楕円曲線の周期、固定類と可変filtrationの図。 |
| HCP11 | 整数Hodge予想の反例・torsionと有理係数の違い | HCP3/10、ATOPの整数係数 | 整数版と有理版、Atiyah–Hirzebruch型torsion障害を原典引用しQ化で消えることを示す。 | torsion群のQ化、整数反例は有理反例でない。 |
| HCP12 | 次元4の中間次数・既知例・Tate予想／モチーフとの接点と未解決性 | HCP4–11 | 次元4のprimitive中間次数、既知例の仮定と未解決、Tate/モチーフとの接点は定式化のみ。 | Lefschetz分解の次数、既知と未知部分。 |

## 2. 証明契約・依存

cycle classの型、指数列から(1,1)、Hard Lefschetzによる複素次元3以下の有理Hodge予想を証明。混合Hodge一般、Hodge locus、整数反例の原論文全証明は引用。一般予想は未解決。

HCP9–10の周期写像はDEF1-12/13を参照。HCP4は後半に依存しない。モチーフ・Tate予想一般は対象外。

## 3. 文献と割付け

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| Hodge | Claire Voisin, Hodge Theory and Complex Algebraic Geometry I, II（[大学講義シラバス](https://math.illinois.edu/resources/syllabus-math-514)、[Cambridge I目次](https://www.cambridge.org/core/books/abs/hodge-theory-and-complex-algebraic-geometry-i/contents/30F15472C7CC34C4C61E0CF7533F94FC)）、[Deligne, CMI](https://www.claymath.org/millennium/hodge-conjecture/) | Kähler/Hodgeの既存講を維持しcycle classと既知例へ |

| 担当 | 参照する箇所（実装時に版・節を固定） |
|---|---|
| HCP1–12 | Voisin I/II：Hodge structures、cycle classes、Lefschetz、intermediate Jacobian、variation；混合Hodgeと整数反例は原典の該当定理 |

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装に伴い本PLANをplans_progressへ移動し、系列manifestとHCP1の公開目次を登録した。進捗の正本は [HCP.yaml](../dream-theater-series/HCP.yaml)。未実装章は公開目次に登録しない。

HCP1では既出の有理Hodge類・純Hodge構造を再利用し、CYC10・HOD1-15・KAH1-14を直接前提とした（HOD1-11/13はHOD1-15から到達可能）。特異サイクルの型の証明はArapura §5の解消方針に従い、特異点解消の存在を引用し、双対性と型別積分による核心を示す。予想の記述はDeligne §1と照合した。


## 系列完了記録（2026-12-10）

- HCP1–12 全12講 completed。36実ファイル（本文・chapter.yaml・knowledge.yaml）、科目別公開目次12項目、章とknowledgeの直接前提一致、全章 coverage complete を照合。本文のformal statement 54、proof block 39、演習103題（A48/B43/C12）と詳細解答103件、系列内・同一章のアンカー参照223件（欠落0）。全章の最低演習数を満たす。
- 追跡監査記録（順に HCP1–12）：[#5308](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5308)、[#5317](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5317)、[#5321](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5321)、[#5334](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5334)、[#5346](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5346)、[#5351](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5351)、[#5364](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5364)、[#5371](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5371)、[#5381](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5381)、[#5394](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5394)、[#5401](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5401)、[#5415](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5415)。全件merged、各最終headの5系統CI success、現行本文が各監査済み本文と同一であることを照合。HCP9は共有レジストリ等の変更を取り込んだ統合headで再CI後にマージ。HCP12もHCP9反映後に再CI・マージ。
- 系列接続：HCP1のサイクル類の型（#thm-hcp1-cycle-type）→HCP2の指数列の像・核（#prop-hcp2-obstruction-fibers）→HCP3の整数(1,1)判定とGAGA・因子による有理全射（#thm-hcp3-lefschetz-11、#thm-hcp3-rational-divisors）→HCP4の超平面cup積・有理Lefschetz同型による移送（#prop-hcp4-rational-lefschetz、#thm-hcp4-low-dimension）。HCP5/6は射影性・有理構造の交わりを保持。HCP7/8は周期格子を法とするAbel–Jacobi写像（#def-hcp7-abel-jacobi）と代数同値の区別。HCP9の混合重み（#def-hcp9-mixed-hodge）からHCP10の純変動・Hodge locusの仮定と適用限界を確認。HCP11の係数変更とtorsion（#prop-hcp11-coefficient-kernel、#prop-hcp11-rational-criterion）からHCP12の原始射影・有理全射判定（#prop-hcp12-primitive-projection、#prop-hcp12-primitive-span）へ接続。四次元の中央次数では L²:H²→H⁶ を用いるが H⁴ の全体の代数性は結論しない。ETO12のTate類への接続は幾何Frobeniusとtwistの規約を合わせた定式化の比較に限定。一般Hodge予想の解決を主張しない。
- 各章の全件再計算・読者粒度の根拠は上記査読記録を正本とし、本完了処理では現行本文との同一性・主要接続・構造・公開導線を横断確認した。担当はChatGPTによる査読および別観点再読であり第三者独立査読ではない。引用とした深い原典の全証明の独立再構成や公開サイトの実ブラウザ目視は行っていない。Pages assembly CIによる公開構成検証を確認。講義外の未解決問題・引用定理の全証明は当初の証明契約どおり完了対象外。
- この完了処理でPLANをplan_doneに移動し、HCP manifest・FOUR FRONTIERS・COURSE_DEPENDENCY_MAPの直接参照を同期する。全章completedのため次講なし。
