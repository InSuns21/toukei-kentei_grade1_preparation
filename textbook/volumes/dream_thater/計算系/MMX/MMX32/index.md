# MMX32 総合証明監査：全論文の依存台帳、Lean statement・公理・固定版・再ビルド・独立検証、数値性能とAI研究への非含意

正方形の指数、有限サイズの階数、長方形の指数を順に比較してきました。最終講では、一つの数値を覚える代わりに、その数値に至る証明をどこから再現できるかを調べます。上界と下界を別々に追い、論文の計算モデルをLeanの型と照合し、最後に実用上の計算時間との違いを検算します。

直接前提：[MMX28](../MMX28/index.md)、[MMX29](../MMX29/index.md)、[MMX30](../MMX30/index.md)、[MMX31](../MMX31/index.md)、[FML3](../../FML/FML3/index.md)、[FML4](../../FML/FML4/index.md)、[FML5](../../FML/FML5/index.md)、[FML6](../../FML/FML6/index.md)、[FML7](../../FML/FML7/index.md)。

## 1. 上界と下界を別の経路として読む

2026年11月24日版の[正方形の論文](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex)は任意の体 $F$ 上の[除算を許す形式回路](../MMX29/index.md#def-mmx29-formal-circuit)で正方形の行列乗算指数が $9/4$ であると主張します。論文の添字 $n$ は正方行列の一辺です。計算の正しさは独立変数の有理関数としての恒等式であり、非零有理関数による除算を許します。

この等式を得るには、上からの $9/4$ と下からの $9/4$ の両方が必要です。以下の表は論文の部品を読んだときに、次に確認すべき入力を指定するものです。証拠の記録法は [証拠台帳](../../FML/FML7/index.md#def-fml7-proof-ledger) を用います。各行の「講義で再現する部分」と「原資料に戻る部分」を区別してください。表だけで全ての証明が再検証されたことにはなりません。

| 一次資料・担当範囲 | 講義で再現する部分 | 原資料に戻る部分 |
| --- | --- | --- |
| [10月2日上界論文](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/README.md)、[Lü](https://arxiv.org/abs/2610.18914v1)、[Amanov–van den Berg–Zuiddam](https://arxiv.org/abs/2610.30054v1)、[Shpilka](https://eccc.weizmann.ac.il/report/2026/281/) | MMX1–7、[任意の体上の行列積指数の上界](../MMX6/index.md#thm-mmx6-field-upper-bound) | 複素数上の構成、共有脚分離の任意標数化、三つの脚の巡回による上界 |
| [Euclidean geometry](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/main.tex) の prices・curvature・ew・hilbert | MMX8–10、[平坦空間の共有ラベル公式](../MMX9/index.md#thm-mmx9-flat-law) と [価格を保存する距離極限](../MMX10/index.md#thm-mmx10-limit-prices) | 全配置に共通の価格の存在と拡張、極限がスペクトルの性質を保つ条件 |
| 同論文の ports・catalysts・protocol・width・compressor・exact・descent・diagonal | MMX11–12、[有限最大平坦次元から ports](../MMX11/index.md#thm-mmx11-ports)、[償却ネットワーク圧縮](../MMX12/index.md#thm-mmx12-amortized) | 最大平坦次元、触媒の借用と返却、厳密な配線の実現 |
| [Circuit lower bounds](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/main.tex) の prices・comparison・entropy・product、lamps〜packing | MMX13、[観測エントロピー比較](../MMX13/index.md#thm-mmx13-observable-entropy) と [ports のないクラスの積閉部分クラス](../MMX13/index.md#thm-mmx13-product) | 積閉性と共通の距離表、定数の一様性。主論文の no-ports 側へ渡す入力 |
| 同論文の model・compress・gap・batch | MMX14、[厳密バッチ下界](../MMX14/index.md#thm-mmx14-exact-batch) | 符号付き計数テンソルの構成、対角化と有限体上の計数。parse・curve・cartier・border による同論文自身の全帰結は別の問い |
| [正方形論文](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/main.tex) の list | MMX15–18、[no-ports 側のバッチ相異性下界](../MMX17/index.md#thm-mmx17-list) と [ports 側のバッチ相異性下界](../MMX18/index.md#thm-mmx18-list) | 同じ有限体と同じネットワーク模型で、複製数の全範囲を覆うこと |
| 同論文の prices・valued・motion・boundary・contact・sync・fermions・sphere・incidence | MMX19–23、[基準率の下界と接触プロファイル](../MMX19/index.md#thm-mmx19-profile-rigidity)、[多項式テンソル族のパラメータ同期](../MMX21/index.md#thm-mmx21-sync)、[球面価格の漸近評価](../MMX23/index.md#thm-mmx23-sphere-price) | 同じ価格の選択で全入力の評価が同時に成り立つこと。臨界率と厳密改善仮定 |
| 同論文の sorting・local・rounds・assembly・shaving | MMX24–27、[ネットワークの一括表評価](../MMX24/index.md#thm-mmx24-batch)、[ラウンド反復の項別予算](../MMX26/index.md#thm-mmx26-iteration)、[テンソル冪の三価圧縮](../MMX27/index.md#thm-mmx27-shaving) | 幅・費用・複製数、誤差と独立の外部端子を保存する一様な構成 |
| 同論文の [obstruction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/obstruction.tex)・[consequences](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/consequences.tex) | MMX28–31、有限体での矛盾、任意の体への移送、階数と長方形への帰結 | 双線形化で得る係数環、体の特殊化と極限の順序 |
| [Lean scope 107](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/107.md)（9月24日の長方形・任意の体の上界2論文も参照） | MMX31および本講、正方形と剛性からの長方形公式 | 型、参照定義、推移的な公理依存、固定版の再検査 |

上界の経路は下界論文の圧縮に依存しません。下界の経路では幾何と回路下界の両方が入力であり、最後に矛盾を導く短い計算だけを再現してもその入力の正しさを検証したことにはなりません。

また [Circuit lower bounds の導入](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/intro.tex) は Hamiltonian cycle と permanent の次数成分の境界複雑性を扱います。後者には標数2を除く条件があります。MMXで必要なのはその論文のネットワークに関する部品であり、主結果をそのまま全標数のリスト下界と読み替えてはいけません。

## 2. 下界の最後の矛盾を再現する

有限体 $k$ を固定し、$w$ を正整数、$n=2w2^w$、$h=\lceil\log_2 n\rceil$ とします。天井記号 $\lceil u\rceil$ は $u$ 以上の最小整数です。以下の極限では $k$ を固定して $w$ を無限大にします。

[有限体の一様リスト体積下界](../MMX28/index.md#thm-mmx28-uniform-list) は、ある $\sigma>0$ に対し、十分大きい $w$ と全整数 $1\le t\le 2^w$ で

$$
\operatorname{vol}_k(D_w^{\otimes t})>tnw^\sigma
$$

と主張します。ここで $D_w$ は $2^w$ 個の $2w$ ビット語が全て異なるかを返すテンソルで、$t$ は独立リスト数です。

[ビットネットワークのサイズと体積](../MMX15/index.md#def-mmx15-volume) に従い、頂点数 $v$、内部辺数 $i$、外部端子数 $e$ のネットワークのサイズと体積をそれぞれ

$$
m=v+e,\qquad V=v+i+e
$$

とします。三価とは各頂点の端子数が3以下であることです。$\operatorname{vol}_k(T)$ は境界テンソル $T$ を厳密に実現する三価ネットワークの体積の最小値です。

これに対し、$\omega_k$ を体 $k$ 上の[行列積指数](../../TSP/TSP14/index.md#def-tsp14-omega) として $\omega_k<9/4$ と仮定すると、[テンソル冪の三価圧縮](../MMX27/index.md#thm-mmx27-shaving) を適用できます。

[相異性テンソルの初期ネットワーク](../MMX15/index.md#thm-mmx15-initial) による初期整列ネットワークは、リスト数 $t_0=1$、サイズ $m_0=O(nw^2)$ です。$0<\eta<\sigma$ とし、圧縮が与える $\gamma>0$ を固定します。

第 $j$ 段階のリスト数を $t_j$、サイズを $m_j$ とすると、外部ビット数は $t_jn$。$x_j=m_j/(t_jn)$ と置けば

$$
t_{j+1}=d_jt_j,\qquad
x_{j+1}\le h^{-\gamma}x_j+h^\eta.
$$

例えば第2段階では

$$
x_2\le h^{-2\gamma}x_0+h^\eta(1+h^{-\gamma}).
$$

これを一般の固定整数 $J$ に反復した [固定尺度での圧縮反復](../MMX28/index.md#lem-mmx28-iteration) を適用します。$J>2/\gamma$ を選べば $x_0=O(w^2)$ と $h/w\to1$ により

$$
x_J\le h^{-J\gamma}x_0
+h^\eta\sum_{r=0}^{J-1}h^{-r\gamma}=O(w^\eta).
$$

各適用前に $m_j\le n^{1.05}$ が必要です。これを構成の帰納法で確認します。$h/w\to1$ は $\log_2 n=w+\log_2(2w)$ と天井の誤差が1未満であることから従います。$J$ は $w$ に依存しない定数です。

$d_j\le n^{o(1)}$ の一様性とは、入力によらない $\varepsilon(n)\ge0$（$\varepsilon(n)\to0$）で $d_j\le n^{\varepsilon(n)}$ とできることです。

初期段階では $t_0=1$ で $m_0=O(nw^2)\le n^{1.05}$ が十分大きい $w$ で成立します。第 $j$ 段階でサイズ条件が成立していれば圧縮を適用でき、次段階では

$$
1\le t_{j+1}=\prod_{i=0}^{j}d_i\le n^{J\varepsilon(n)},\qquad x_{j+1}\le x_0+Jh^\eta.
$$

したがって $t_{j+1}=n^{o(1)}$（$\log_2t_{j+1}/\log_2 n\to0$）であり、$w^2+w^\eta$ も $n^{o(1)}$ なので

$$
m_{j+1}=t_{j+1}nx_{j+1}\le n^{1+o(1)}\le n^{1.05}.
$$

有限回の帰納法で全段階のサイズ条件が成立します。さらに $\log_2t_J=o(\log_2 n)=o(w)$ だから $1\le t_J\le2^w$。外部ビット数は常に $t_jn\ge n$ です。

[三価の費用比較](../MMX15/index.md#lem-mmx15-cost) により $2i+e\le3v$ なので、$V=v+i+e\le(5/2)v+e/2\le(5/2)m$ です。従って構成されたネットワークの体積を $V_J$ とすると

$$
w^\sigma <\frac{\operatorname{vol}_k(D_w^{\otimes t_J})}{t_J n}
\le\frac{V_J}{t_Jn}\le Cw^\eta .
$$

両端を $w^\eta>0$ で割れば $w^{\sigma-\eta}<C$ ですが、$\sigma-\eta>0$ により左辺は発散します。これが [有限体上の行列乗算指数下界](../MMX28/index.md#thm-mmx28-finite-field) の矛盾です。圧縮が選ぶ $t_J$ に対して下界を適用するため、一様性を外すことはできません。

## 3. 体・回路・階数を移すときの条件

次に [形式回路の双線形化](../MMX29/index.md#lem-mmx29-bilinearization) を用います。非スカラー乗除算を $q$ 個使う形式回路があれば、代数閉包上で行列積テンソルの階数が $2q$ 以下です。もし指数が $9/4$ より真に小さければ、ある $\delta>0$ と $C>0$ に対して十分大きい辺長 $s$ で $q\le Cs^{9/4-\delta}$ となります。そのため $s^\delta>2C$ を満たす整数 $s\ge2$ を一つ選ぶと

$$
2q\le 2Cs^{9/4-\delta}<s^{9/4}.
$$

この一つの分解の係数を [有限生成係数環の有限体への特殊化](../MMX29/index.md#lem-mmx29-finite-residue) で有限体 $k$ に移します。分解の等式は係数ごとの多項式等式であるため準同型で保存されます。具体的には分解を $T_s=\sum_{\ell=1}^r a_\ell\otimes b_\ell\otimes c_\ell$ と書き、固定した三因子の基底で添字 $i,j,l$ の成分を比較します。

$$
(T_s)_{ijl}=\sum_{\ell=1}^r(a_\ell)_i(b_\ell)_j(c_\ell)_l.
$$

左辺は行列積テンソルの0または1で、右辺の係数は有限生成環に入っています。単位元を保つ環準同型は和と積と0,1を保存するため、同じ成分等式が有限体上でも成立します。分解項数を $r$ とすると $r<s^{9/4}$。同一の $k$ で同じ分解を再帰的に用いる [形式回路の指数下界の移送](../MMX29/index.md#thm-mmx29-transfer) から $\omega_k\le\log_s r<9/4$。先ほどの有限体下界と矛盾します。

ここで全ての $s$ の回路を別々の有限体へ写してしまうと、固定した有限体について指数を評価できません。一つの有限サイズに固定してから繰り返すことが移送の要点です。

[任意の体上の行列積指数の上界](../MMX6/index.md#thm-mmx6-field-upper-bound) と組み合わせると正方形の等式が得られます。この推論は第1節の入力が成立することを前提にしています。

[正方行列積の有限サイズ下界と漸近階数](../MMX30/index.md#thm-mmx30-finite-bounds) により、例えば $s=16$ であれば

$$
16^{9/4}=2^{4\cdot9/4}=512.
$$

双線形算法の積数と幾何的境界階数は512以上、漸近階数は512、一般の形式回路の非スカラー乗除算数は256以上です。これは「512回の演算で終わる算法がある」という意味ではありません。有限サイズの階数の下界、冪を取ったときの極限、全算術演算数は別の量です。

## 4. Lean の三つの命題を読む

同じ数学記号でも、型と量化順序が変われば別の主張になります。[数学的主張の条件と適用範囲](../../FML/FML5/index.md#def-fml5-claim) に沿って、[Comparatorの問題側](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/MatrixExponent.lean) と [実装側](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean) を比較します。

| 対象 | 問題側の内容 | 実装側の直近の証明経路 |
| --- | --- | --- |
| square_exponent | 任意の体で formalOmega F 1 1 1 = 9/4 | formalOmega_square_eq_omega と MatrixExponent.omega_eq |
| dual_exponent | formalAlpha F = 1/2 | omega_eq_and_rigidity、formalOmega_eq_integral、Integral.agreement、Rectangle.cycle、Rectangle.dual_square |
| rectangular_exponent | 任意の実数重みを非負部分にし、降順に並べた比較公式 | formalOmega_max_zero、formalOmega_eq_integral、Integral.exponent_eq、benchmark_sorted |

三宣言は名前空間 OAI.LinearAlgebra.SpectralBooks にあります。[実装側](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean) の直接 import は Integral.RingFormula、DualExponent、RectangularCircuitModel、SquareRankModel の4モジュールです。これはファイル単位の依存で、各定理が実際に使う全宣言の集合とは違います。

問題側では加算・減算・乗算を各1と数え、入力や定数の読み出しは0と数えます。[形式多項式を用いた等式](../../FML/FML3/index.md#prop-fml3-finite-field) と同様に、FormalCorrect は各出力レジスタの多変数多項式が対応する行列積の成分に等しいことを要求します。

指数候補 $\tau$ の条件は、任意の $\varepsilon>0$ に対し、ある $C>0$ が存在し、全整数 $N\ge1$ に対して形式的に正しい回路を選べて、その費用が $CN^{\tau+\varepsilon}$ 以下であることです。$C$ は $F$、重み、$\tau$、$\varepsilon$ に依存してもよいですが $N$ には依存しません。formalOmega はそのような $\tau$ の下限です。

wireDimension N w は $\lceil N^w\rceil$ です。ここで $N\ge1$ は整数の基準サイズ、$w$ は実数の重みです。$N$ を固定して重みを変えると、$w\le0$ なら $0<N^w\le1$ なのでその天井は1、零重みと同じです。正方形の論文では除算を許す一方、Leanの問題側では許しません。論文の下界が成立すれば除算なしの部分クラスにも適用できますが、上界は除算なしで実現できることを別途確認する必要があります。

ここで $w_F(a,b,c)$ は体 $F$ 上の[長方形行列積指数](../MMX7/index.md#def-mmx7-rectangular-exponent) で、$\alpha_F$ は [双対行列積指数](../MMX7/index.md#def-mmx7-dual-exponent)、すなわち $w_F(1,\beta,1)=2$ となる非負重み $\beta$ の上限です。

[長方形の有限サイズ下界](../MMX31/index.md#thm-mmx31-rectangular-rank-lower) から双対指数の上界 $\alpha_F\le2/3$ が得られます。原論文が引用する別の長方形算法による $w_F(1,1,1/2)=2$ と[長方形指数の対称性](../MMX7/index.md#prop-mmx7-normalization) から $\alpha_F\ge1/2$ も得られます。

厳密な $1/2$ には [剛性と正方形等式からの長方形公式](../MMX31/index.md#thm-mmx31-rigidity-consequence) の入力が必要になります。

[FieldFormula](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/MatrixExponent/FieldFormula.lean) と [RingFormula](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/MatrixExponent/Integral/RingFormula.lean) は、この論理とモデル移送を調べる入口です。

具体的に $(1,1,3/5)$ の重みなら [長方形の有限サイズ下界](../MMX31/index.md#thm-mmx31-rectangular-rank-lower) による体積項は $3(1+1+3/5)/4=39/20$ で2未満、最大面の指数は2です。これに対し、[長方形指数の比較関数](../MMX31/index.md#def-mmx31-benchmark) は

$$
2+\frac{(2(3/5)-1)^2}{4(3/5)}
=2+\frac{1}{60}.
$$

従って強い公式が成立すれば指数は2より大きくなります。これは弱い下界を読み直すだけでは得られない情報です。

## 5. 固定版を第三者が再検査する

以下は一次資料の同じコミットに対する実行手順です。[定理ステートメント照合](../../FML/FML6/index.md#def-fml6-statement-matching) で検査する型と参照定義、[数学的証明の許容公理集合](../../FML/FML5/index.md#def-fml5-policy) で検査する公理を区別します。

| 固定する項目 | 値 |
| --- | --- |
| OpenAI math コミット | 3344da59991ed94f9ba711217b29c1d760badfa6 |
| [lean-toolchain](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/lean-toolchain) | leanprover/lean4:v4.34.1 |
| [lake-manifest.json](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/lake-manifest.json) の Mathlib | d13f23b723b8a846827a245b89c10fc7d3f11612 |
| 依存パッケージ | 同じ manifest 全体と [lakefile.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/lakefile.lean)、互換パッチ |
| [比較設定](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/MatrixExponent.json) | 3定理、許容公理 propext、Quot.sound、Classical.choice |
| 独立カーネル | 同設定では enable_nanoda が false |

FML6の教材は Lean 4.35.0 を使用しますが、この資料は4.34.1なので、その教材の Lake 統合 Comparator コマンドをそのまま使いません。[当該版のComparator手順](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/README.md) は外部の comparator、landrun、lean4export を要求しています。検査ツールそのものについても対応する版・コミットを記録します。

未信頼のソースを実行するため、機密情報を置かない隔離環境を用意します。以下はクリーンな作業ディレクトリで、対応版の外部ツールと Lean を用意した後の手順です。固定コミットで取得し、依存解決を行った後も manifest の変更を確認します。

~~~bash
set -euo pipefail
git clone https://github.com/openai/math.git mmx-audit
cd mmx-audit
git checkout --detach 3344da59991ed94f9ba711217b29c1d760badfa6
git rev-parse HEAD
cd lean
lean --version
lake --version
cp lake-manifest.json /tmp/mmx-manifest-before.json
lake update
cmp lake-manifest.json /tmp/mmx-manifest-before.json
# 固定 manifest に変更があればここで停止し差分を調べる
lake build OAI.LinearAlgebra.SpectralBooks.ExactExponent 2>&1 | tee /tmp/mmx-build.log
~~~

プロジェクト全体を無条件にビルドするのではなく目的のモジュールから始めます。一次資料の README は環境によって mmap の制限が問題になることも説明しています。必要な依存を解決できない場合は、その失敗を保存します。キャッシュを使う再現と空の成果物からの再ビルドは区別します。

実装側のみに対して、別のファイル AuditMMX.lean を作って次のコマンドを記述します。

~~~lean
import OAI.LinearAlgebra.SpectralBooks.ExactExponent

#print OAI.LinearAlgebra.SpectralBooks.square_exponent
#print axioms OAI.LinearAlgebra.SpectralBooks.square_exponent
#print axioms OAI.LinearAlgebra.SpectralBooks.dual_exponent
#print axioms OAI.LinearAlgebra.SpectralBooks.rectangular_exponent
~~~

~~~bash
lake env lean AuditMMX.lean 2>&1 | tee /tmp/mmx-axioms.log
lake env comparator ComparatorChallenges/MatrixExponent.json \
  2>&1 | tee /tmp/mmx-comparator.log
~~~

出題側を同時に import してはいけません。出題側の三つの sorry は検査したい命題を記述するためのもので、解答側の証明を置き換えるものではありません。解答側の三定理の証明本体に直接 sorry が書かれていないことはソースから確認できますが、推移的な公理依存は上記の実行出力で調べます。

[数学的証明の許容公理集合](../../FML/FML5/index.md#def-fml5-policy) の記法に従い、許容集合を $A=\{\text{propext},\text{Quot.sound},\text{Classical.choice}\}$ としたとき、各定理 $T$ に必要な公理の集合を $\operatorname{Ax}(T)$ とします。合格条件は $\operatorname{Ax}(T)\subseteq A$ です。例えば propext だけなら合格で、propext に加えて sorryAx が現れれば不合格です。三公理を全て使うことは要求しません。

比較設定では独立検査器 nanoda が無効です。[複数カーネルによる受入条件](../../FML/FML6/index.md#def-fml6-multikernel) を満たしたい場合は、対応版のエクスポート形式と独立検査器を用意し、同じ証明データを再検査して結果を記録します。元の設定での合格を独立検査の合格に読み替えてはいけません。

| 証拠 | この固定版について確認できる範囲 |
| --- | --- |
| 論文の主張、比較対象の型、直接 import、比較設定 | ソースから確認 |
| 上界・圧縮・リスト下界からの論理、有限体への移送、数値例 | 第1〜4節と対応講義で再構成。外部補題を全件独立に再証明したものではない |
| クリーン再ビルド、三定理の推移的公理集合、実際の Comparator 受理 | 本講に実行ログはない。上記手順で判定する |
| 独立カーネルの受理、第三者による全証明の独立検証、査読出版 | このソース確認からは判定できない |

保存すべき証拠はコミット、環境、全コマンド、終了コード、ログ、出題側・解答側の由来、証明のエクスポートのハッシュです。実行結果は上の表に別欄として記録してください。記録が欠けていることは直ちに定理が偽であることを意味しません。

## 6. 算術指数と計算時間は何が違うか

演算数の指数が小さくても、定数・メモリ・通信・丸め誤差・実装の並列性は指定されません。ここでは実測の秒数ではなく、正の実数で表した仮想費用を比較します。有限のサイズでどちらが小さいかは、漸近指数だけでは決まりません。

<a id="prop-mmx32-cost-crossover"></a>

<!-- formal-statement-start -->
> **命題（異なる指数の費用交差）**
>
> $A,B>0$、$p>q\ge0$ とする。実数 $n\ge1$ で費用 $An^p$ と $Bn^q$ を比較すると、後者が真に小さいための必要十分条件は
>
$$
n>(B/A)^{1/(p-q)}
$$
>
> である。
<!-- formal-statement-end -->

見取り図：共通の正の因子を除き、残る正のべきの単調性を利用します。

<!-- proof-start -->
### 証明

$Bn^q<An^p$ を $An^q>0$ で割ると $B/A<n^{p-q}$ を得る。$p-q>0$ なので正の実数上で $u\mapsto u^{1/(p-q)}$ は厳密単調増加である。従ってこの不等式は $(B/A)^{1/(p-q)}<n$ と同値である。逆向きにも同じ操作が可能である。
<!-- proof-end -->

例えば $A=1,p=3,B=10^6,q=9/4$ なら指数の差は $3/4$ です。交差点は $(10^6)^{4/3}=10^8$。この仮想例では小さい指数の算法が勝つのは $n>10^8$ の場合だけです。実際の算法の定数が $10^6$ という主張ではありません。

有限個の測定値を得ても指数そのものが決まらないことを、もう一つの例で確かめます。正整数 $n$ を添字とする正の費用列 $f(n)$ の指数を、ある $C>0$ と整数 $n_0\ge1$ が存在して全 $n\ge n_0$ で $f(n)\le Cn^s$ を満たす実数 $s$ の下限として扱います。

<a id="prop-mmx32-finite-observations"></a>

<!-- formal-statement-start -->
> **命題（有限測定からの指数の非一意性）**
>
> 整数 $M\ge1$ と正の測定値 $v_1,\ldots,v_M$ を任意に固定する。任意の実数 $p\ge0$ に対し、最初の $M$ 個の値がこれらの測定値と一致し、漸近的な費用指数が $p$ となる正の費用列が存在する。
<!-- formal-statement-end -->

見取り図：観測した範囲を変えず、観測していない部分に指定したべきを接続します。

<!-- proof-start -->
### 証明

正整数 $n$ に対し

$$
f_p(n)=
\begin{cases}
v_n,&1\le n\le M,\\
n^p,&n>M
\end{cases}
$$

と定める。全て正で最初の $M$ 個の値は一致する。$n_0=M+1,C=1$ と取れば $s=p$ は指数候補である。一方 $s<p$ とすると、任意の $C>0,n_0\ge1$ に対し $n>\max(M,n_0,C^{1/(p-s)})$ を満たす整数を選べる。この整数では

$$
\frac{f_p(n)}{n^s}=n^{p-s}>C.
$$

従って $s<p$ は候補にならない。下限は $p$ である。
<!-- proof-end -->

例えば最初の10個の測定値が全て $n^2$ と一致していても、その先が $n^{9/4}$ の列と $n^3$ の列を区別できません。この構成は正の数列に関する結果で、各列が実際の行列積算法で実現できることは述べていません。

AIの学習・推論では行列積が重要な演算ですが、浮動小数点の精度、疎性、バッチの形状、メモリの転送や通信などが効きます。行列乗算指数の下界はそれらを含めた実測速度の下界ではありません。また、この算術回路の下界だけから VP と VNP、P と NP、指数時間仮説、AI研究の進歩速度などの別の問題を決めることはできません。別の主張へ移るためには、その計算モデルと還元を明示した論証が必要です。

## 7. 演習と詳細解答

### Level A

<a id="ex-mmx32-a01"></a>

#### MMX32-A01 有限サイズの下界
- Level: A
- ID: MMX32-A01

正方指数の等式を仮定し、辺長256の双線形積数、一般形式回路の非スカラー乗除算数の下界、漸近階数を求めよ。

<!-- solution-start -->
##### 詳細解答

[正方行列積の有限サイズ下界と漸近階数](../MMX30/index.md#thm-mmx30-finite-bounds) を $n=256=2^8$ に適用する。

$$
n^{9/4}=2^{8\cdot9/4}=2^{18}=262144.
$$

従って双線形積数は262144以上、非スカラー乗除算数は $\lceil262144/2\rceil=131072$ 以上、漸近階数は262144である。有限サイズの最小積数が下界と等しいとは限らない。
<!-- solution-end -->

<a id="ex-mmx32-a02"></a>

#### MMX32-A02 公理の部分集合
- Level: A
- ID: MMX32-A02

許容集合を propext、Quot.sound、Classical.choice の3つとする。仮想の実行ログで定理Tには Quot.sound のみ、定理Uには Classical.choice と sorryAx が列挙された。どちらが公理条件を満たすか。

<!-- solution-start -->
##### 詳細解答

[数学的証明の許容公理集合](../../FML/FML5/index.md#def-fml5-policy) に従い、必要な公理を1つずつ照合する。Tの Quot.sound は許容集合の元なのでTの集合は部分集合である。Uの Classical.choice は許容されるが sorryAx は許容されないのでUは部分集合ではない。従って公理条件はTのみ合格する。型の照合や独立検査についてはこのログだけでは判定できない。
<!-- solution-end -->

<a id="ex-mmx32-a03"></a>

#### MMX32-A03 指数と費用の交差
- Level: A
- ID: MMX32-A03

費用 $n^3$ と $64n^{9/4}$ を比較し、後者が小さくなる最小の正整数 $n$ を求めよ。

<!-- solution-start -->
##### 詳細解答

[異なる指数の費用交差](#prop-mmx32-cost-crossover) に $A=1,B=64,p=3,q=9/4$ を代入する。差は $3/4$ なので交差点は

$$
64^{4/3}=(2^6)^{4/3}=2^8=256.
$$

厳密不等式は $n>256$。従って整数の最小値は257である。256では等しい。
<!-- solution-end -->

<a id="ex-mmx32-a04"></a>

#### MMX32-A04 零と負の重み
- Level: A
- ID: MMX32-A04

Lean の wireDimension N w を $N=16,w=-1/2,0,1/2$ で計算せよ。長方形公式を仮定すると重み $(-1/2,1,1/2)$ の指数はいくらか。

<!-- solution-start -->
##### 詳細解答

$16^{-1/2}=1/4$ の天井は1、$16^0=1$ の天井も1、$16^{1/2}=4$ の天井は4。負重みと零重みの辺長は一致する。

非負部分に直して降順に並べると $(x,y,z)=(1,1/2,0)$。[長方形指数の比較関数](../MMX31/index.md#def-mmx31-benchmark) の零重みの分岐で $x+y=3/2$。補正項の分母は零なので通常の実数分数を計算しない。
<!-- solution-end -->

### Level B

<a id="ex-mmx32-b01"></a>

#### MMX32-B01 反復の定数とコピー数
- Level: B
- ID: MMX32-B01

第2節の設定で、下界と圧縮定理が仮に $\sigma=1/4,\eta=1/8,\gamma=1/2$ を許すとする。初期値 $x_0=O(w^2)$ を消すための固定反復回数を一つ選び、$t_J=n^{o(1)}$ ならリスト体積下界の範囲に入る理由を示せ。

<!-- solution-start -->
##### 詳細解答

[固定尺度での圧縮反復](../MMX28/index.md#lem-mmx28-iteration) に従い $J>2/\gamma=4$ とすればよい。$J=5$ と取ると $h^{-5/2}x_0=O(w^{-1/2})$。残りは $h^{1/8}\sum_{r=0}^{4}h^{-r/2}$ で、$h\ge1$ なら和は5以下なので $O(w^{1/8})$ となる。

$\log_2 n=w+\log_2(2w)$ であるから $\log_2t_5=o(\log_2 n)=o(w)$。十分大きい $w$ で $\log_2t_5\le w$、すなわち $1\le t_5\le2^w$ である。従って [有限体の一様リスト体積下界](../MMX28/index.md#thm-mmx28-uniform-list) が適用でき、$w^{1/4}<Cw^{1/8}$ となるが、$w^{1/8}$ は発散するため矛盾する。
<!-- solution-end -->

<a id="ex-mmx32-b02"></a>

#### MMX32-B02 量化順序の違い
- Level: B
- ID: MMX32-B02

正の整数 $N$ ごとの費用が $N^2$ であるとする。候補 $\tau=1$ について、任意の $\varepsilon>0$ に対し $N$ に依存する $C$ を許すと指数条件が成立してしまうことを示せ。$C$ を $N$ に依存させない本来の条件ではどうなるか。

<!-- solution-start -->
##### 詳細解答

$C_N=N^{1-\varepsilon}>0$ と取ると $C_NN^{1+\varepsilon}=N^2$。従って各 $N$ の後で $C_N$ を選べる条件は成立する。

本来の量化順序で $\varepsilon=1/2$ を選ぶと、全 $N$ に共通な $C$ に対して $N^2\le CN^{3/2}$ が必要。正の $N^{3/2}$ で割って $\sqrt N\le C$ となるが、$N>C^2$ を選ぶと矛盾する。従って $\tau=1$ は候補ではない。[数学的主張の条件と適用範囲](../../FML/FML5/index.md#def-fml5-claim) を確認すると、量化順序の変更が主張を弱めたことが分かる。
<!-- solution-end -->

<a id="ex-mmx32-b03"></a>

#### MMX32-B03 二つの長方形の結論
- Level: B
- ID: MMX32-B03

正方形の論文の下界と厳密公式を区別し、重み $(1,1,2/3)$ について体積からの指数下界と、厳密公式の値を求めよ。

<!-- solution-start -->
##### 詳細解答

[長方形の有限サイズ下界](../MMX31/index.md#thm-mmx31-rectangular-rank-lower) では体積の指数は $3(2+2/3)/4=2$。最大面も2なので論文の下界だけでは指数2を排除できない。

より強い [長方形指数の比較関数](../MMX31/index.md#def-mmx31-benchmark) の式を使うと、差は $2(2/3)-1=1/3$、分母は $4(2/3)=8/3$。補正項は $(1/9)/(8/3)=1/24$ であり、指数は $49/24>2$。剛性とモデル移送の証拠が必要になる理由がここにある。
<!-- solution-end -->

<a id="ex-mmx32-b04"></a>

#### MMX32-B04 測定と指数
- Level: B
- ID: MMX32-B04

最初の100個の費用が $v_n=2n^2$ で一致する二つの正の費用列で、指数がそれぞれ $9/4$ と3となるものを作れ。後者が前者より十分大きな $n$ でどれだけ大きくなるか比を求めよ。

<!-- solution-start -->
##### 詳細解答

[有限測定からの指数の非一意性](#prop-mmx32-finite-observations) の構成で $M=100$ として、101以降をそれぞれ $n^{9/4}$ と $n^3$ にする。最初の100項は同じで、101以降は純粋なべきなので同命題によって指数はそれぞれ $9/4,3$。$n>100$ で比は $n^3/n^{9/4}=n^{3/4}$。これは $n\to\infty$ で発散する。有限測定への一致は比の有界性すら保証しない。
<!-- solution-end -->

### Level C

<a id="ex-mmx32-c01"></a>

#### MMX32-C01 研究主張の受入記録
- Level: C
- ID: MMX32-C01

仮想の報告で、固定コミットに対する Lean のビルドは成功し、square_exponent の公理一覧は propext と Quot.sound のみだった。しかし Comparator は実行されず、別の二定理の公理一覧もない。独立検査器は無効だった。さらに報告者は、有限体上の入力点全てでの回路出力の一致を根拠に、任意の体の長方形公式と実用GPUの高速化まで確認したと述べている。

この報告について、何を確認済みとし、何を追加検査すべきかを証拠台帳として説明せよ。有限体での評価の一致が形式恒等式を保証しないことを具体例で示し、長方形公式を使うために必要な追加の論理を述べよ。

<!-- solution-start -->
##### 詳細解答

まず [数学的証明の許容公理集合](../../FML/FML5/index.md#def-fml5-policy) の3公理を採用すると、square_exponent について報告された2公理はどちらも集合に含まれる。従ってこの報告の範囲で正方形定理の公理条件は合格である。ただし他の二定理の推移的公理は未確認であり、ビルド成功は別の定義で書かれた問題側の命題との一致を保証しない。

次に [定理ステートメント照合](../../FML/FML6/index.md#def-fml6-statement-matching) を3定理に対して実行し、参照定義と量化順序まで比較する。独立検査器は無効だったので [複数カーネルによる受入条件](../../FML/FML6/index.md#def-fml6-multikernel) を満たしたとは記録できない。固定したソース・ツール・証明データとログを保存して対応版で独立検査を行う。

二元体 $\mathbb F_2$ 上では $x=0$ に対し $x^2-x=0$、$x=1$ に対しても $x^2-x=1-1=0$ である。しかし多項式 $x^2-x$ の二次係数は1なので零多項式ではない。[有限体での評価と形式多項式の区別](../../FML/FML3/index.md#prop-fml3-finite-field) に従い、入力点上の一致で FormalCorrect を置き換えない。

正方形の等式が確認できたとしても、[剛性と正方形等式からの長方形公式](../MMX31/index.md#thm-mmx31-rigidity-consequence) には長方形の剛性条件が必要であり、さらに形式回路と内部指数の移送が必要である。よって rectangular_exponent と dual_exponent の型・公理・比較検査をそれぞれ記録する。

最後に [異なる指数の費用交差](#prop-mmx32-cost-crossover) は、指数の差があっても有限サイズの優劣が定数に依存することを示す。GPUの速度については対象形状、精度、通信、メモリ、実装を指定して実測する必要がある。

| 項目 | 判定 |
| --- | --- |
| 固定版のビルド | 報告では成功 |
| 正方形定理の公理条件 | 報告された集合では合格 |
| 残る二定理の公理と3定理の型照合 | 未確認 |
| 独立検査器による受入 | 未実施 |
| 有限体の点上の一致から形式恒等式への推論 | 反例により不成立 |
| 実用GPUの速度 | 算術指数のみでは判定不能 |

このように、一つの成功を別の問いの成功に拡大しないことが研究読解の結論である。
<!-- solution-end -->

## 8. まとめ

等式 $9/4$ に至る道筋は、上界、二分岐のリスト下界、圧縮、有限体の矛盾、係数の特殊化です。長方形の厳密公式にはさらに剛性とモデル移送が加わります。論文と形式証明と実測の問いを分け、各々について必要な証拠を用意することが、32講を通じて学んだ方法です。
