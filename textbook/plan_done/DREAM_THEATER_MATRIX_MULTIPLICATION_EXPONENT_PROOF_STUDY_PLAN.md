# DREAM THEATER 行列乗算指数とテンソル幾何学 証明研究講読 計画

構成確定日: 2026-11-25 JST
状態: done（全32講実装・個別追跡監査・教材系列横断査読完了。外部Lean実行検証は任意）
系列ID: MMX（series manifest 登録済み）
講数: **全32講**（既存基礎科目・EOM横断4講を含まない）

## 1. 中心問いと停止線

任意の体 $F$ 上の形式的算術回路における正方行列乗算指数 $\omega_F=9/4$ という2026年11月24日版の主張について、既知の上界・新しい下界を分離して研究読解する。教科書的な行列積から始めるが、定義・証明の正本は既存ACOMP/TSP等に置く。上界の発見と下界の証明、有限サイズのrank・border rank・漸近rank、算術演算とbit complexity・浮動小数点実測を混同しない。$\omega$ は上界指数の下限であり、任意の $\varepsilon>0$ に対する $O_{F,\varepsilon}(n^{9/4+\varepsilon})$ と、ちょうど $O(n^{9/4})$ の達成を区別する。有限体上でも形式多項式／有理関数恒等式を要求し、多項式関数だけの一致で代用しない。

下界論文の証明には同日版の Euclidean geometry と Circuit lower bounds が必要である。AnthropicのVP/VNP論文（VNP系列）は別の著者・別の証明であり、類似のpriceや圧縮を同一補題として無条件に流用しない。関連論文のうち本定理に必要な部分をMMXで扱い、ハミルトン閉路・permanentの全定理やsunflower等は独立の中心問いなのでこの32講に追加しない。

## 2. 前提・再利用・実装順序

[VP/VNP横断ルート](../plans/DREAM_THEATER_VP_VNP_ROUTE_PLAN.md)で計画済みの基礎5系列（GCT16、ACOMP24、TSP16、NPCG12、FML7、計75講）から直接必要な章だけを選択履修する。VNP24講の完成をMMX全体の必修とせず、MMXにもVNPを依存させない。既存LA・AG（体、局所化、Zariski閉包）、COMB・INFO（条件付きentropy）、FOU、QFT（外積・フェルミオンの符号）、LREP等は対応する章とanchorを実装時に確認する。特に有限生成環の有限体への特殊化、非Archimedes付値、ultralimit、球面テンソル、sorting network、tagged permutation、符号付き計数は未導入なら下表の担当講で具体例・補題から導入する。新規一般基礎系列を増やさず、必要な橋渡しはMMX内で完結させる。

各行の前提に科目内の直接依存だけを挙げる（推移的依存は重複しない）。関連正本の未完成章はplannedのままとし、名称だけで前提充足と判定しない。

## 3. 確定講義構成（32講）

| ID | 中心問い・証明責務 | 直接前提／既存正本 |
| --- | --- | --- |
| MMX1 | 行列積の算術モデル・指数のinfimum、出力サイズ、Strassenの7積を全展開、再帰・paddingとビット計算との差 | LA、ACOMP1–4、TSP7–9、TSP14（指数の正本と回路モデルの比較） |
| MMX2 | 双線形分解と行列積テンソル、冪と漸近rank、通常rankの定数倍下界と指数下界の違い | MMX1、TSP2–9,14 |
| MMX3 | 上下界の古典史：Biniの補間、Schönhage漸近和不等式、laser法・手法限定障壁の量化 | MMX2、ACOMP21–22、TSP11–12,14 |
| MMX4 | 多項式乗算テンソルと次数profile・補間、スペクトル点への評価 | MMX3、TSP10–14 |
| MMX5 | 共有脚をもつ独立ブロックの分離・退化、複素数上の9/4上界の中心不等式 | MMX4 |
| MMX6 | 任意標数の分離補題、任意の体への9/4上界、Amanov–van den Berg–Zuiddamの証明とShpilka解説の照合 | MMX5、ACOMP4,21–22 |
| MMX7 | 長方形乗算・dual exponentの定義、既知上界と平方の場合の関係、指数の正規化 | MMX6 |
| MMX8 | price・wire・共通ラベル・局所restriction：辺長の和とrank分解の不等式、Euclid三角形の比2 | MMX2、TSP10–16 |
| MMX9 | Euclidean geometry companion：compatible spectral system、mean width、Gaussian表示、flat lawの証明と共有ラベルの増分 | MMX8、INFO、NPCG1–8 |
| MMX10 | spectral priceの曲率・完備化・ultralimit・積・合同と拡張条件、Euclid flatと非平坦空間の違い | MMX9、NPCG3–12 |
| MMX11 | portsの定義、グラフの非線形Poincaré、catalyst・protocolと幅の評価、二分岐の論理 | MMX10、GCT14–16 |
| MMX12 | companionのcompressor・exact・descent：タグ付き置換をoracleにしたネットワーク圧縮、サイズと複製数の台帳 | MMX11、TSP6 |
| MMX13 | Circuit lower bounds companionの比較・entropy・product theorem：no-ports側のグラフentropy boundを導く | MMX10–11、INFO |
| MMX14 | 同 companionのmodel/compress/gap/batch：ports側の符号付き普遍計数テンソルと厳密なbatch下界、その証明依存と対角線論法 | MMX12–13、GCT15–16、ACOMP6–12 |
| MMX15 | trivalent bit tensorの体積・境界、Batcher sorting network、比較・交換・fanout・隣接非一致で初期サイズを構成 | MMX2、TSP6、GCT |
| MMX16 | tagged permutationへの二つのdistinctness testによる帰着、signed selectorの恒等式（標数2も含む） | MMX15 |
| MMX17 | no-ports側の一様宛先下界：距離表の凸性・minimax・条件付きentropy・平方根log評価 | MMX13,16 |
| MMX18 | ports側のリスト下界：oracle descentとbatch下界の合成、$1\le t\le2^w$ の一様性とパラメータ選択 | MMX12,14,16 |
| MMX19 | 臨界tripodの腕とラベルrate、rectangular decoderと多項式乗算のrigidity、比 $6/(8/3)=9/4$ の位置づけ | MMX7–11 |
| MMX20 | valued・motion：付値・衝突・極限、siteの動きからhomogeneous tripodへの帰着 | MMX19、ACOMP21 |
| MMX21 | boundary・contact・sync：厳密saving仮定から動きを排除し、複数のtensorを同じprice拡張で評価する | MMX20 |
| MMX22 | fermions・sphere：外積の縮約と符号、marked pointで定義される球面テンソル、衝突時の分解と脚幅 | MMX21、LA/QFTの対応正本 |
| MMX23 | sphere・incidence：最安の共通siteへの輸送コスト、脚幅を指定した漸近priceとincidence不等式 | MMX22 |
| MMX24 | sorting：stable sorting・batched table lookup、$2^u$ recordsで幅$O(u)$、$p<2$ の指数台帳 | MMX15,23 |
| MMX25 | sorting後半・local：wide recordのコスト、seamを跨ぐ挿入、stationの統合と二乗脚幅の制御 | MMX24 |
| MMX26 | rounds：局所arity集中を反復してnetwork volumeを削る、各roundの仮定・サイズ・誤差 | MMX25 |
| MMX27 | assembly・shaving：代替配線の符号化、routing・lookup・和の費用、複製数$d\le n^{o(1)}$と圧縮定理の証明 | MMX24,26 |
| MMX28 | obstruction：圧縮を定数回反復、$x_{j+1}\le h^{-\gamma}x_j+h^\eta$ とリスト下界の矛盾、有限体下界を閉じる | MMX17–18,27 |
| MMX29 | formal circuitの双線形化：二重切断変数による積・商の係数式、有限生成係数環の有限体への特殊化、全体への移送 | MMX28、ACOMP1–5,21 |
| MMX30 | 有限サイズのgate/rank/border rank・漸近rank、Zariski閉包の冪と体拡大、tight tensor予想への反例の検算 | MMX6,29、TSP8–14 |
| MMX31 | 長方形指数：原論文の帰結とLean scopeのより強い公式を区別、dual exponent・正方極限・軸境界・rigidityの依存を追う | MMX7,30 |
| MMX32 | 総合証明監査：全論文の依存台帳、Lean statement・公理・固定版・再ビルド・独立検証、数値性能とAI研究への非含意 | MMX28–31、FML3–7 |

配分: 古典・上界7 + 幾何と関連下界7 + リスト下界4 + 球面テンソル5 + 圧縮4 + 下界閉包・帰結・監査5 = **32講**。研究論文のページ数で均等割りせず、中心的な補題を独習者が検算できる単位で確定した。MMX15–18はソート・ルーティングの橋渡しと下界、MMX19–23は新規幾何、MMX24–27は構成の費用解析を所有する。MMX8–14でVNPの類似概念を必要に応じて参照するが、新版の原文の定義・命題を別に照合する。

## 4. 主要定理・証拠台帳

- 正方版（論文intro/obstruction/consequences）：$\omega_F=9/4$、$n\ge2$ の非スカラー乗算・除算ゲート下界 $\lceil n^{9/4}/2\rceil$、双線形rankと幾何的border rankの下界 $n^{9/4}$、漸近rankの等式。非スカラー除算を含む論文のモデルとLeanのdivision-free形式恒等式モデルの差を記録する。
- リスト：$2^w$個の$2w$ bit語、$n_w=2w2^w$。ある$\sigma>0$について十分大きい$w$、全$1\le t\le2^w$で $\operatorname{vol}_k(D_w^{\otimes t})>tn_ww^\sigma$。通常のRAMの重複判定下界ではない。圧縮定理の$e\ge n$、$m\le n^{1.05}$、固定$\eta>0$、$d\le n^{o(1)}$の一様性を落とさない。
- 上界は10月2日版（複素数）と任意標数への拡張・独立の解説を分離。下界は11月24日版を対象にする。古典的な $\omega\ge2$ と有限サイズの二次の定数倍下界は別の事実。tight tensorのsupport条件・flatteningと漸近rankを区別する。
- 長方形：11月24日正方論文のcorollaryは $\max\{ab,bc,ca,(abc)^{3/4}\}$ と $1/2\le\alpha_F\le2/3$。一方Lean scope 107は $\alpha_F=1/2$ と、正の指数重みを降順に$x\ge y\ge z>0$とした場合の式
  $$\omega(F;a,b,c)=x+y+\frac{[\max(0,(x+y)z-xy)]^2}{4xyz}.$$
  正方版論文だけでこの公式が示されたと扱わず、Leanの関連定理・rigidityと別資料を追う。$x=y=z=1$、$x=y=1$かつ$z\le1/2$、$z=0$の別扱いを検算する。
- 原論文の主張、参照補題、証明の再構成、Lean statement matching、kernelチェック、追加公理・sorry、第三者の独立評価、査読出版を別欄に記録。本設計ではLean実行・全証明の独立再検証をしていない。未確認研究claimは既知の無条件定理として他科目に輸出しない。VP/VNP・P/NP・ETHと論理的に区別する。

## 5. 市販教科書・公開テキストによる校正基準

- Bürgisser, Clausen, Shokrollahi, [Algebraic Complexity Theory](https://link.springer.com/book/10.1007/978-3-662-03338-8)：multiplicative/bilinear complexity、行列乗算の漸近複雑性。MMX1–7,29–31。
- Landsberg, [Geometry and Complexity Theory](https://www.cambridge.org/core/books/abs/geometry-and-complexity-theory/contents/6DF28D133C6025F288E8ECBF0660C8D7)：第2–5章の行列乗算rank下界・漸近上界・幾何による分解・テンソルの複雑性。MMX2–5,30。
- Wigderson–Zuiddam, [Asymptotic Spectra: Theory, Applications, and Extensions](https://doi.org/10.1090/bull/1880)：半環・漸近双対性、graph tensor、tensor network compression。MMX4,8–14,24–27。新規price定理を古典的スペクトル双対性だけから自明としない。
- Bridson–Haefliger, [Metric Spaces of Non-Positive Curvature](https://link.springer.com/book/10.1007/978-3-662-12494-9)：測地線・CAT(0)・凸性・群作用。MMX9–11,17,19–21。
- Knuth, [The Art of Computer Programming, Vol. 3: Sorting and Searching](https://www-cs-faculty.stanford.edu/~knuth/taocp.html)（[日本語版](https://www.kadokawa.co.jp/product/312356800000/)）：比較・ソート・sorting networksの基礎。MMX15,24–25。Batcherのネットワークと一般RAMを区別する。
- 上記の公開目次・出版社の記述を設計に使用した。商用書籍の本文全体を読了・転載したわけではなく、実装時は該当節の定義と証明を参照し独自の例題で再構成する。研究固有の定理の出典は下記一次資料に限定する。

## 6. 一次資料（2026-11-25確認）

- OpenAI, [The matrix multiplication exponent is nine fourths, 2026-11-24](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026)（build/main.tex、intro、obstruction、consequences、history、list、prices〜shaving）。
- OpenAI, [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)、[Circuit lower bounds for Hamiltonian cycle and the permanent](https://github.com/openai/math/tree/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026)（ともに2026-11-24）。
- OpenAI, [An Upper Bound of 9/4 for the Matrix Multiplication Exponent](https://github.com/openai/math/tree/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026)；Amanov, van den Berg, Zuiddam, [Multiplying matrices via polynomials: exposition and barriers](https://arxiv.org/abs/2610.30054v1)；Lü, [Polynomial separation of a shared tensor leg and matrix multiplication in arbitrary characteristic](https://arxiv.org/abs/2610.18914)；Shpilka, [exposition and explicit algorithm](https://eccc.weizmann.ac.il/report/2026/281/)（下界論文のbibliographyに基づく関連資料）。
- [Lean scope 107](https://github.com/openai/math/blob/main/lean/docs/107.md)、[ExactExponent.lean](https://github.com/openai/math/blob/main/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean)、[Comparator statement](https://github.com/openai/math/blob/main/lean/ComparatorChallenges/MatrixExponent.lean)。論文の版とLeanのimport tree、実行環境、statement一致の確認対象を実装時に固定する。実行による再検証は環境を利用できる場合の任意の発展作業とする。
- [EOM横断4講](../plans/DREAM_THEATER_END_OF_MATHEMATICS_PLAN.md)、[TSP基礎16講](../plan_done/DREAM_THEATER_TENSOR_ASYMPTOTIC_SPECTRUM_PLAN.md)。

## 7. 完成条件

教材としての完成と、外部研究の形式証明の再受入は別の判定とする。固定版のソース・命題の型・参照定義・許容公理・検証手順を教材で説明し、実施済みと未実施の証拠を区別することは必須とする。一方、外部 Lean 環境を用いたクリーン再ビルド、推移的公理の実行出力、Comparator の実行、独立カーネルによる再検査は、環境を利用できる場合の任意の発展検証であり、PLAN の完了・plan_done への移動の条件に含めない。実行していない検証を成功と記録せず、教材内の数学的検算・依存関係・横断査読・リポジトリの CI は従来どおり必須とする。

- [x] 初回実装としてplans_progressへ移し、MMX manifestに全32講を登録。未実装章は公開目次に先行登録しない。
- [x] 全主要定義は使用前に導入、主定理・中間補題の仮定、添字、標数、次数、指数、定数依存、極限を検算。各講原則A4/B3/C1以上の独自演習と詳細解答（計算・反例・証明の再構成）。
- [x] 研究依存台帳を上界・geometry・circuit companion・下界・Leanに分け、閉じた証明と未検証・外部依存を明示。証明全体を独立再構成できない箇所を「明らか」としない。
- [x] 既存正本・章ID・chapter.yaml・knowledge.yaml・prerequisite・anchor、KaTeX、concept/knowledge/exercise/Pages検証、横断査読を完了してからplan_doneへ移す。

## 8. MMX32 実装時の記録（2026-11-29）

- 全32講を公開目次に登録する。MMX32では上界、幾何、回路下界、圧縮、有限体の矛盾、体の移送、帰結、Leanの直接依存を台帳として整理した。
- OpenAI math の固定版 3344da59991ed94f9ba711217b29c1d760badfa6、Lean 4.34.1、Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612、Comparator設定（三定理、許容三公理、enable_nanoda: false）を確認した。
- 実装時点で未実施：固定版のクリーン再ビルド、三定理の実際の推移的公理出力、Comparator実行、独立カーネル実行、外部論文の全証明の独立再構成および系列横断査読。講義の実装完了と研究証明の受入を区別する。

## 9. 完成条件の変更（2026-11-29）

- 利用できる外部Lean実行環境がないため、ユーザーの指示により第7節の外部Lean実行検証4項目を任意化した。未実施という研究証拠の状態は変更しない。
- MMX32 の追跡監査修正は [PR #5049](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5049) でマージ済み。全32講が manifest 上 completed であることを確認した。
- 教材の系列横断査読・第7節の未チェック項目は今回の条件変更だけでは完了にならないため、PLAN は plans_progress に保持する。外部論文の独立再構成の未実施記録も維持する。

## 10. 系列横断査読と教材完了記録（2026-11-29）

対象基点: `1ce45af8da371eafb68f5feaa6f3a9e10b4f9e20`。全32講の個別追跡監査PRが merged であることを確認し、各PRの最終headにある index.md のblob SHAを現行本文と照合した結果、32/32一致した。個別の定義初出・全主要証明・詳細解答の再計算記録を再利用し、今回は各章を横断する適用条件・モデル・量化・依存接続を重点的に確認した。全章の本文を新たに全件再証明したとの意味ではない。担当は同一ChatGPTによる確認（第三者の独立査読ではない）。

| 章 | マージ済み追跡監査PR | 詳細解答数 |
| --- | --- | --- |
| MMX1 | [#4794](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4794) | 9 |
| MMX2 | [#4802](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4802) | 8 |
| MMX3 | [#4814](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4814) | 9 |
| MMX4 | [#4818](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4818) | 9 |
| MMX5 | [#4828](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4828) | 9 |
| MMX6 | [#4839](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4839) | 10 |
| MMX7 | [#4847](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4847) | 8 |
| MMX8 | [#4854](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4854) | 8 |
| MMX9 | [#4862](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4862) | 9 |
| MMX10 | [#4868](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4868) | 9 |
| MMX11 | [#4882](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4882) | 9 |
| MMX12 | [#4887](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4887) | 9 |
| MMX13 | [#4894](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4894) | 12 |
| MMX14 | [#4900](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4900) | 10 |
| MMX15 | [#4909](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4909) | 8 |
| MMX16 | [#4919](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4919) | 8 |
| MMX17 | [#4930](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4930) | 9 |
| MMX18 | [#4937](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4937) | 9 |
| MMX19 | [#4944](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4944) | 9 |
| MMX20 | [#4950](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4950) | 9 |
| MMX21 | [#4960](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4960) | 10 |
| MMX22 | [#4962](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4962) | 10 |
| MMX23 | [#4970](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4970) | 10 |
| MMX24 | [#4978](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4978) | 8 |
| MMX25 | [#4992](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4992) | 11 |
| MMX26 | [#4998](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4998) | 12 |
| MMX27 | [#5008](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5008) | 11 |
| MMX28 | [#5015](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5015) | 9 |
| MMX29 | [#5021](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5021) | 9 |
| MMX30 | [#5028](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5028) | 9 |
| MMX31 | [#5040](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5040) | 9 |
| MMX32 | [#5049](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5049) | 9 |

- 全32講で本文の演習IDと詳細解答ブロックの個数、chapter.yamlのA/B/C countsを照合（A132/B126/C39、計297題、全講A4/B3/C1以上）。全32組のchapter.yaml / knowledge.yamlの章IDとprerequisitesは一致し、knowledge coverage は complete。MMX内部の直接前提はすべて先行章。科目別公開目次にはMMX1–32が順に各1回掲載されている。
- 上界 MMX1–7 → MMX29–30：MMX5は複素数、MMX6は任意標数への分離と代数閉包への移送を担当する。除算なしの形式算術上界は任意の体で成立するという主張をMMX6#thm-mmx6-field-upper-boundで受け、MMX29#thm-mmx29-transferの除算あり下界と合わせる。回路クラスの包含から ω_div ≤ ω ≤ 9/4、下界から ω_div ≥ 9/4。固定指数の下限と正確な O(n^(9/4)) の達成は区別する。
- 幾何 MMX8–14 → MMX17–18：MMX8#thm-mmx8-network-rankは共通のスペクトル価格と局所制限での単調性を使い、MMX9#def-mmx9-compatible は配置間で同一価格を保つ。MMX10#thm-mmx10-curvature の完備測地的CAT(0)空間をMMX11#def-mmx11-portsで量化する。no-ports側ではMMX13#thm-mmx13-product と #cor-mmx13-graph-entropy をMMX17の共通証人・需要分布へ接続。ports側のMMX14#thm-mmx14-exact-batch は公開時計と素体スカラーの存在を仮定する。MMX18では原論文 port-graphs / compress の標数不変性・素体での圧縮保証を明示して適用する。これらの外部入力を教材だけで無条件に証明したと扱わない。
- リスト MMX15–18 → MMX28：サイズ m=v+e と体積 V=v+i+e を区別し、2i+e≤3v から m≤V≤(5/2)m。MMX15#thm-mmx15-initial の初期 O(n_w w²)、MMX16#thm-mmx16-volume の2V+C tNhは厳密なテンソル実現。MMX17#thm-mmx17-list の弱不等号は指数を小さく取れば厳密になる（w>1）。MMX18#thm-mmx18-list と合わせ、固定有限体ごとに十分大きいwと全1≤t≤2^wの共通閾値を得る（MMX28#thm-mmx28-uniform-list）。通常RAM下界へは転用しない。
- 幾何から圧縮 MMX19–27：MMX19#thm-mmx19-profile-rigidity の代数閉体条件、MMX20の付値・尺度保存、MMX21#thm-mmx21-sync / #cor-mmx21-simultaneous の厳密改善仮定と共通価格、MMX22の外積符号・脚幅、MMX23#thm-mmx23-sphere-price / #thm-mmx23-incidence の指定幅・入射を接続。MMX25では有限体から代数閉包に全価格を同時に延長し、ω_bar(k)≤ω_k<9/4を用いる。MMX24#ref-mmx24-wide-input は明示的な入力Wであり、MMX25#thm-mmx25-wide の長幅再帰から戻って成立させるため無条件の後続結果の逆輸入ではない。a>1 なら p=2−1/(2a)∈(1,2)、ρ=p−1∈(0,1)。MMX24#thm-mmx24-batch の費用増加 (1+u)^ρ をMMX26–27で使用。MMX26#thm-mmx26-iteration の S=Rr^(sj) により sj回の二進グループ化で残るブロック数は R、各段階の整除性を保つ。MMX27#thm-mmx27-shaving は e≥n,m≤n^1.05、固定η、入力に一様な d≤n^o(1) を保証する。
- 下界の閉包 MMX27–32：固定有限体、η=σ/2、Jγ>2。x_{j+1}≤h^(-γ)x_j+h^η より x_J=O(w^η)。log₂ n=w+log₂(2w) なので h/w→1、固定J回の複製数積は n^o(1)、log₂ t_J=o(w) で t_J≤2^w。m_j=t_j n x_j≤n^(1+o(1))≤n^1.05 が次の適用前に成立し、V_J/(t_J n)=O(w^η) は w^σ の下界と矛盾。MMX29で s を一つ固定して r≤2Cs^(9/4−δ)<s^(9/4) とし、有限生成係数環だけを有限体に移す。単位的準同型は各テンソル成分の和積・0,1を保存し、同一有限体で再帰すれば ω_k≤log_s r<9/4。MMX30#thm-mmx30-finite-bounds の漸近階数、幾何的境界階数、通常階数、非スカラー乗除算数を分離。例 s=16 で512と256。MMX31#thm-mmx31-rigidity-consequence の長方形剛性とモデル移送は追加の外部入力。正方形だけでは双対指数の厳密値を決められない。比較関数の正方形 (1,1,1) では 2+1/4=9/4、(1,1,z) の z≤1/2 では補正0、z=0 は別分岐。MMX32の固定版Lean・実測の証拠台帳へ接続した。
- PLANの直接参照は系列manifest・EOM計画（既存の旧plans相対リンク2箇所も修正）・FFT計画を同時に更新する。共通ルーターと全章本文・公開目次は変更しない。リポジトリCIは本移動PRの検証結果によって判定する。

教材としての完了条件を満たしたことと研究主張の独立検証は別である。外部Lean実行4項目は第7節の任意作業のまま、外部論文の全証明の独立再構成・第三者査読・実ブラウザ手動目視も未実施のまま記録する。個々の章が明記した外部入力の妥当性を独立に保証するものではない。教材の範囲内では個別監査の現行版との同一性、横断適用、メタデータと公開導線を照合し、未解消の教材内の主要指摘はこの確認範囲で見つからなかった。
