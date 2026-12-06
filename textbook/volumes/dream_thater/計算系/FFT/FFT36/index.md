# FFT36 有限Fourier変換の研究証明を読む――定理・形式化・計算モデル

FFT1からFFT35までで、文字表、幾何的な下界、予測と厳密修復、任意の体上の多項式乗算、そして小規模な実験を学んだ。本講では、これらを研究論文の結論へ戻して、何がどの仮定のもとで証明され、何がまだ確かめられていないかを区別する。論文の主張を読めることと、形式証明の全依存を検証できることは別の技能である。

## 1. 何を比較するのか

[有限Fourier変換の一括対数指数](../FFT34/index.md#thm-fft34-fourier-exponent) の対象は、位数 $N\ge2$ の有限可換群 $G_1,\ldots,G_J$（$J\ge1$）の順変換または正規化逆変換の直和 $T$ である。

各群の位数 $N$ は元の個数であり、[有限可換群の指数](../FFT2/index.md#def-fft2-group-exponent) は全ての元を消す最小の正整数である。

例えば巡回群 $C_m=\mathbb Z/m\mathbb Z$ の位数と指数はともに $m$ である。

体 $K$ で $N1_K$ が可逆で、各群の指数 $e$ に対し、乗法位数がちょうど $e$ の原始 $e$ 乗根が $K$ に存在すると仮定する。

以後、整数 $a$ を体の元として使うときは $a1_K$ を意味する。

$C_K(T)$ は [二入力線形回路](../FFT5/index.md#def-fft5-binary-linear-circuit) の二入力線形ゲート $au+bv$ の最小個数であり、出力で一つの値を選んでスカラー倍することや零を指定することは無料である。係数は体から自由に選べる。対数は底2とする。

直和は各ブロックの変換を独立な入力座標に作用させる写像であり、行列は対角ブロック以外が零になる。回路内部の配線まで独立である必要はない。

原論文 Theorem 1.1 の量化の順番は

$$
\exists c>0\ \forall\epsilon>0\ \exists C_\epsilon>0
$$

であり、その後に全ての適格な体、群、$J,N$、変換の向きが来る。そのもとで

$$
cJN\sqrt{\log_2N}
\le C_K(T)
\le C_\epsilon JN(1+\log_2N)^{1/2+\epsilon}
$$

となると主張する。定数を群や体ごとに選び直してよいという命題より強い。

例えば $K=\mathbb F_7$、$G_1=G_2=C_3$、$J=2$ なら $3\cdot5\equiv1$ であり、$q=2$ は $q^3=1$、$q,q^2\ne1$ を満たす。

群の元と文字番号をともに $0,1,2$ の順に並べる。[有限可換群のFourier変換](../FFT2/index.md#def-fft2-group-fourier) では入力 $x=(x_0,x_1,x_2)^{\mathsf T}$ に対し、文字番号 $i$ の出力は次式である。

$$
\sum_{j=0}^2 q^{ij}x_j.
$$

従って行 $i$、列 $j$ の成分は $q^{ij}$ となる。例えば $i=2$ の行は $1,4,2^4=2$（法7）である。順変換の行列を

$$
D=\begin{pmatrix}1&1&1\\1&2&4\\1&4&2\end{pmatrix}
$$

とすると、[有限可換群の文字の直交性と反転](../FFT2/index.md#thm-fft2-group-inversion) により逆変換は $5D'$ である。$D'$ は $D$ の根を $4=2^{-1}$ に替えた行列である。

行列積の成分を計算すると

$$
(DD')_{ik}=\sum_{j=0}^2 2^{ij}2^{-jk}
=\sum_{j=0}^2 2^{(i-k)j}.
$$

$i=k$ なら3、$i-k\equiv1$ なら $1+2+4=0$、$i-k\equiv2$ なら $1+4+2=0$（法7）である。従って $DD'=3I_3$、$D(5D')=I_3$ となり、正規化逆変換の行列であることを直接確かめられる。

順逆を混ぜた $T=D\oplus5D'$ は6次行列である。内部で6個の入力を混ぜる回路も下界の対象になる。単独変換だけに関する命題ではこの最後の条件を保証できない。

## 2. 原論文の論証をたどる

基準とする原論文は OpenAI, *The logarithmic exponent of finite Fourier transforms* (2026-11-24)。[公開原稿](https://mathcommunity.github.io/oai-math-revised/papers/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/) と、後述の固定版に含まれる LaTeX 原稿の定理環境を照合する。[証拠台帳](../../FML/FML7/index.md#def-fml7-proof-ledger) の考え方で、結論に必要な入力とそれを学んだ講義を整理する。

| 原論文の結果 | 必要な論証と対応する講義 |
| --- | --- |
| Theorem 2.1 | 平面のテンソル価格とコピーの規則。外部入力は同日の幾何論文。 [FFT7](../FFT7/index.md) |
| Theorem 2.2 | 文字表の矩形価格。上下界を一致させる。[FFT8](../FFT8/index.md)、[FFT10](../FFT10/index.md) |
| Lemma 2.3、Proposition 2.4 | 二つの文字位相による交換、交換から強制される価格。[FFT9](../FFT9/index.md)、[FFT10](../FFT10/index.md) |
| Lemmas 3.1–3.3 | 射影後のリスト、ブロック横断の行空間商、時間展開。[FFT11](../FFT11/index.md)、[FFT12](../FFT12/index.md)、[FFT13](../FFT13/index.md) |
| Theorem 1.2 | 頑健下界。前行の三結果と矩形価格を合成。[FFT13](../FFT13/index.md#thm-fft13-robust) |
| Lemmas 4.2–4.4 | 整数補間、行列による多項式評価、二重零点を使う修復。[FFT14](../FFT14/index.md)〜[FFT18](../FFT18/index.md) |
| Theorem 4.1、Corollary 4.5 | 同時スペクトル修復、奇標数での交換。[FFT19](../FFT19/index.md) |
| Theorem 5.1 | 核、経路割当、詰め込みと再帰。[FFT20](../FFT20/index.md)〜[FFT22](../FFT22/index.md#thm-fft22-prime-radix) |
| Proposition 5.2 | 正規化Walsh回路の安定性。[FFT23](../FFT23/index.md#thm-fft23-walsh-stability) |
| Lemmas 6.1–6.4 | せん断、等比Newton分解、作業領域、同期。[FFT24](../FFT24/index.md)〜[FFT27](../FFT27/index.md) |
| Lemmas 7.2–7.4 | 切断係数、素数巡回代数、共通変形。[FFT28](../FFT28/index.md)〜[FFT32](../FFT32/index.md) |
| Theorem 7.1、Corollary 7.5 | 乗算の再帰を閉じ、固定畳み込み・Toeplitzへ。[FFT32](../FFT32/index.md#thm-fft32-polynomial-multiplication) |
| Theorem 8.1 | 等比格子・三角Toeplitzのテンソル積。[FFT33](../FFT33/index.md#thm-fft33-geometric-grid-bound) |
| Theorem 1.1、Corollary 8.2 | 任意群の上下界、独立な形式多項式積の上下界。[FFT34](../FFT34/index.md#thm-fft34-fourier-exponent)、[乗算の系](../FFT34/index.md#cor-fft34-convolution-exponent) |

下界側で用いる [幾何論文](https://mathcommunity.github.io/oai-math-revised/papers/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/) は、有限次元平面での価格の存在・共有ラベル・距離に応じた価格・局所的な縮約等を供給する。単に行列の階数を使う下界ではない。価格を用いる各操作の仮定は FFT7–12 で確認する。上界側では予測の例外を許したまま出力するのではなく、修復で全入力の正確な出力を保証する。固定素数の構成の定数と任意群に対する一様定数の間を、同期、乗算、等比格子の構成でつなぐ。これらの依存を省略すると主定理の量化が変わってしまう。

[有限Fourier変換の頑健下界](../FFT13/index.md#thm-fft13-robust) では $h=JN$ とし、[二入力フィードバック線形系](../FFT13/index.md#def-fft13-feedback) の伝達行列（入力から出力への線形写像の行列表現）に低階数補正 $B$ と疎な補正 $Z$ を加える。

$B,Z$ はともに $h$ 次正方行列、$c,\beta,\eta$ は正の絶対定数である。

$k$ を $K$ の代数閉包とし、$s$ を状態数の上限とする。

$\operatorname{rank}B$ は列空間の次元、support $\operatorname{supp}Z$ は非零成分の添字の集合であり、ブロック外も含む。$k$ 上で三者の和のZariski閉包（その集合上で消える全多項式が消える点の集合）をとり、

$$
\operatorname{rank}B\le\beta h,\qquad
|\operatorname{supp}Z|\le\eta h2^{\sqrt{\log_2N}/8}
$$

を課す。$|\operatorname{supp}Z|$ は行列全体の非零成分の個数である。この閉包に $T$ が属すれば状態数 $s$ は $c h\sqrt{\log_2N}$ 以上となる。

通常の回路のゲートを、参照されるゲートが必ず参照するゲートより先に来る順（トポロジカル順）に並べる。

FFT13 の記号に合わせ、状態 $v\in k^s$ と入力 $x\in k^h$ の関係を次式で表す。

$$
v=Cv+Ax.
$$

$C$ は $s\times s$ の状態間係数行列、$A$ は $s\times h$ の入力係数行列である。元の係数は代数閉包 $k$ でもそのまま使える。

$C_{ij}=0$（$j\ge i$）なので、$C^s$ の各項が非零になるには $s+1$ 個の狭義減少する添字が必要だが、添字は $1,\ldots,s$ に限られる。

従って $C^s=0$（$s\ge1$）。

$$
(I-C)(I+C+\cdots+C^{s-1})=I-C^s=I
$$

となる。従って [一意解と伝達行列](../FFT13/index.md#prop-fft13-transfer) の条件に従い、$v=(I-C)^{-1}Ax$ が各入力に対して唯一の解となる。状態数零なら状態がないので出力の選択だけで決まる。$B=Z=0$ とすれば補正の条件を満たし、通常回路が頑健下界の対象に含まれる。この包含が単独の下界を一括へ足し合わせる議論とは違う。

## 3. Leanの命題を固定版で照合する

以下は 2026-12-07 に参照した公開リポジトリ [mathcommunity/oai-math-revised の固定コミット](https://github.com/mathcommunity/oai-math-revised/tree/a6ec047dee309f5e1348a0815e3249617edf8870) のソース読解である。Lean の版は [lean-toolchain](https://github.com/mathcommunity/oai-math-revised/blob/a6ec047dee309f5e1348a0815e3249617edf8870/lean/lean-toolchain) の v4.34.1、Mathlib は lakefile の d13f23b723b8a846827a245b89c10fc7d3f11612。版が変われば結果を取り直す。

[定理ステートメント照合](../../FML/FML6/index.md#def-fml6-statement-matching) では、証明項を調べる前に定義と量化が自然言語の命題に対応するかを調べる。[ExactFourier.lean（比較用）](https://github.com/mathcommunity/oai-math-revised/blob/a6ec047dee309f5e1348a0815e3249617edf8870/lean/ComparatorChallenges/ExactFourier.lean) の次の対応を読む。

| Leanの識別子 | 数学上の意味 |
| --- | --- |
| BinaryGate、Readout、Program | 二入力線形結合、単一値のスカラー倍または零、先行値のみを使うゲート列 |
| Admissible | 群の位数が体で非零、群の指数に等しい位数の原始根が存在 |
| fourierMatrix、inverseFourierMatrix | 文字による和、負の群元の文字と位数の逆元による逆変換 |
| FourierBlock、batchMatrix | 順逆を選べる同じ位数の群、座標をそろえたブロック対角行列 |
| JointErrorBorderAtMost | 代数閉包上でフィードバック・階数・全成分のsupport予算を同時に課す閉包 |
| FourierComplexityTheorem | 単独順逆の上下界と幾何的フィードバック下界 |
| BatchedFourierComplexityTheorem | 一括の上下界と同時誤差つき頑健下界 |

単独の定義では $c$ の存在が $\epsilon$、$C$、体・群の選択より前にある。

一括の定義では $c,\beta,\eta$ がそれらより前に置かれ、$h=Jn$（Lean の $n$ は第1節の $N$）、$l=\sqrt{\log_2n}$、疎補正の予算 $\eta h2^{l/8}$ が明示される。

ここで Lean の $B$ は長さ $J$ の群ブロックの族を表す（第2節の補正行列 $B$ とは別の記号）。各ブロックの点・周波数の両方に長さ $n$ の座標の全単射を要求する。この座標化は適格体での文字の列挙を使う。

これらは原稿 Theorems 1.1–1.2 の主要な量化・モデル・予算と対応する。ただし定義の同値性の機械的証明をここで行ったわけではない。

比較用ファイルの fourierComplexity と batchedFourierComplexity の本体は sorry である。これは比較対象の型を与える課題ファイルであって、解答の証明項とは別である。[ExactFourier.json](https://github.com/mathcommunity/oai-math-revised/blob/a6ec047dee309f5e1348a0815e3249617edf8870/lean/ComparatorChallenges/ExactFourier.json) は解答モジュールを OAI.LinearAlgebra.FiniteFourier.Main と指定する。[Main.lean](https://github.com/mathcommunity/oai-math-revised/blob/a6ec047dee309f5e1348a0815e3249617edf8870/lean/OAI/LinearAlgebra/FiniteFourier/Main.lean) は単独の結論を上下界から組み立て、[BatchedTheorem.lean](https://github.com/mathcommunity/oai-math-revised/blob/a6ec047dee309f5e1348a0815e3249617edf8870/lean/OAI/LinearAlgebra/FiniteFourier/BatchedTheorem.lean) は大きな位数の結果と小さな位数の結果を正の定数の最小値によって合成する。

例えば二範囲で下界の定数が $c_1,c_2>0$ なら $c=\min(c_1,c_2)>0$ と置けばどちらの範囲でも元の下界以上の主張を要求しない。誤差予算についても $\beta,\eta$ を各々の最小値に下げると対象集合が縮小する。その閉包も元の閉包に含まれるため、両範囲の下界が適用できる。境界の位数を固定してから群を選ぶので、ここで群別の定数にはならない。

### 何が確認できているか

[family 379](https://github.com/mathcommunity/oai-math-revised/blob/a6ec047dee309f5e1348a0815e3249617edf8870/lean/docs/379.md) と [family 130](https://github.com/mathcommunity/oai-math-revised/blob/a6ec047dee309f5e1348a0815e3249617edf8870/lean/docs/130.md) の記載、および実際に読んだソースを分ける。

| 結果 | 公開範囲・今回のソース照合 |
| --- | --- |
| 単独順逆の上下界 | scopeに掲載。比較命題と Main.lean の宣言を確認 |
| 一括順逆の上下界 | scopeに掲載。比較命題と BatchedTheorem.lean の宣言を確認 |
| 頑健下界 | scopeに掲載。比較用定義の閉包・階数・supportの量化を確認 |
| 多項式乗算の上界 | scopeに掲載。[IntegralConvolutionTheorem.lean](https://github.com/mathcommunity/oai-math-revised/blob/a6ec047dee309f5e1348a0815e3249617edf8870/lean/OAI/LinearAlgebra/FiniteFourier/IntegralConvolutionTheorem.lean) の integralConvolutionBound 宣言を確認。全定義の同値照合は未実施 |
| 多項式乗算の下界 | scopeで単独・一括とも未形式化と明記。自然言語の導出を第4節で検算 |
| Walsh安定性 | 上記scopeだけでは形式化を確認できない |

[数学的証明の許容公理集合](../../FML/FML5/index.md#def-fml5-policy) として JSON は propext、Quot.sound、Classical.choice の三つを許す。これは「この三つだけを実際に使った」と報告するものではない。enable_nanoda は false であり、設定だけから独立カーネルによる受入を結論できない。

再現する際は上記コミットをチェックアウトし、同じツールチェーンと依存版を用意する。解答モジュールを import したファイルで #print axioms を個々の定理について実行し、sorryAx や許可外の公理がないかを確認する。例えば次の検査を行う。

~~~lean
import OAI.LinearAlgebra.FiniteFourier.Main
import OAI.LinearAlgebra.FiniteFourier.IntegralConvolutionTheorem

#print axioms OAI.ExactFourier.main_theorem
#print axioms OAI.LinearAlgebra.FiniteFourier.fourierComplexity
#print axioms OAI.LinearAlgebra.FiniteFourier.batchedFourierComplexity
#print axioms OAI.LinearAlgebra.FiniteFourier.integralConvolutionBound
~~~

ExactFourier.json の theorem_names は単独・一括の定理および OAI.ExactFourier.main_theorem の3件であり、integralConvolutionBound はこの比較設定の対象外である。上の公理検査を追加で行うことと、その乗算定理について比較用の型・参照定義を照合することは別である。

比較用READMEに従い comparator、landrun、lean4export を準備し、lean ディレクトリで固定依存の解決・取得後に lake env comparator ComparatorChallenges/ExactFourier.json を実行する。依存の更新が固定版を変えないかも確認する。さらに [複数カーネルによる受入条件](../../FML/FML6/index.md#def-fml6-multikernel) に従って同じ命題と証明を独立の検査器で検証し、その版、実行出力、実際の公理を保存する。ここでは再ビルド、推移的な全 sorry の検査、公理出力の取得、独立カーネルの実行を行っていない。上表のいずれについても独立受入済みとはしない。原稿の全証明の独立査読や外部の査読完了もこの記録からは確認できない。

## 4. 形式化されていない乗算下界の導出を点検する

[独立な形式的多項式乗算の対数指数](../FFT34/index.md#cor-fft34-convolution-exponent) の下界は、単独Fourier回路の下界を掛け算のゲート数へ置き換えるだけでは得られない。次の四段階を確認する。

まず体 $K$、長さ $n\ge8$、独立な積の組数 $J\ge1$ を固定する。各積は次数 $n$ 未満の二つの多項式の全 $2n-1$ 係数を形式多項式として計算する。除算なしの二入力加算・減算・乗算からなる回路のゲート数を $s$ とする。ここで形式的とは、有限体上でも点ごとの値の一致ではなく多項式としての係数の一致を要求するという意味である。

長さ $m$ を $\lfloor n/2\rfloor$ と $\lfloor n/2\rfloor-1$ のうち体で非零な方とする。

標数0ではどちらも非零であり、正標数では連続整数を同じ素数が両方割ることはない。選んだ長さは

$$
m\ge n/2-3/2\ge n/4,\qquad 2m-1\le n
$$

を満たす。

したがって $m\ge2$ で $m1_K\ne0$ であり、[有限Fourier変換の根の存在条件](../FFT2/index.md#thm-fft2-splitting-condition) を $C_m$ に適用すると、有限拡大体 $E/K$ に原始 $m$ 乗根 $q$ を選べる。

次に [固定多項式積からの巡回Fourier変換の抽出](../FFT34/index.md#lem-fft34-chirp-product) を再計算する。任意の整数 $t$ に対して整数 $b(t)=t(t-1)/2$ を定める。連続する二整数の積は偶数なので、この割り算は体の中の除算ではない。

$$
b(i)+b(-j)-b(i-j)=ij
$$

である。左辺の2倍を展開すると

$$
i^2-i+j^2+j-(i^2-2ij+j^2-i+j)=2ij
$$

となるので、これは標数に依存しない整数等式である。

積の固定入力を $H$、他方を $Y_\nu$ とし、

$$
H=\sum_{d=-(m-1)}^{m-1}q^{-b(d)}X^{m-1+d},
\qquad
Y_\nu=\sum_{j=0}^{m-1}q^{b(-j)}x_{\nu,j}X^j
$$

とする。$\nu=1,\ldots,J$ は積の組、$j=0,\ldots,m-1$ はその組の入力番号である。

$X$ は多項式の不定元である。$[X^k]P$ は多項式 $P$ の $X^k$ の係数を表す。

積の項の指数は $m-1+d+j$ なので、$0\le i<m$ に対して第 $m-1+i$ 係数に寄与するのは

$$
m-1+d+j=m-1+i,\qquad d=i-j
$$

を満たす項だけである。この $d$ は $-(m-1)\le d\le m-1$ に収まる。従って

$$
[X^{m-1+i}](HY_\nu)
=\sum_{j=0}^{m-1}q^{-b(i-j)+b(-j)}x_{\nu,j}.
$$

両辺に $q^{b(i)}$ を掛け、先の整数恒等式を指数に使うと

$$
q^{b(i)}[X^{m-1+i}](HY_\nu)
=\sum_{j=0}^{m-1}q^{ij}x_{\nu,j}.
$$

$H$ の次数は $2m-2<n$、$Y_\nu$ の次数は高々 $m-1<n$ なので、零係数で補えば両方とも元の長さ $n$ の入力に収まる。

さらに元の算術回路の全変数について、[算術回路の一次成分の線形ゲート化](../FFT5/index.md#thm-fft5-linear-part) を行う。

各節点の形式多項式 $u$ の下付き添字 $0,1,\ge2$ は全 $Jm$ 個の独立変数 $x_{\nu,j}$ に関する全次数の成分を表す。$X$ の次数とは異なる。積 $uv$ について

$$
u=u_0+u_1+u_{\ge2},\qquad
v=v_0+v_1+v_{\ge2}
$$

と分けると、全次数の和が1になる組は $(0,1),(1,0)$ だけなので

$$
(uv)_1=u_0v_1+v_0u_1.
$$

定数項 $u_0,v_0$ は入力変数に依存しないため、一つの二入力線形ゲートで得られる。

和・差も一つで済む。入出力のスカラー倍はゲート係数または無料の出力に吸収する。

従って、元の回路が $s$ ゲートなら全 $J$ ブロックを同時に処理する $s$ 以下の線形回路が得られる。

最後に [有限Fourier変換の一括線形回路下界](../FFT13/index.md#cor-fft13-batch-lower) を拡大体 $E$、位数 $m$ に適用する。拡大次数はゲート数に掛けない。下界のために元の形式等式を拡大体へ移しただけだからである。$\log_2m\ge\log_2n-2\ge(\log_2n)/3$ なので

$$
s\ge cJm\sqrt{\log_2m}
\ge \frac{c}{4\sqrt3}Jn\sqrt{\log_2n}.
$$

$2\le n<8$ では第 $\nu$ 組の元の二入力の係数を $a_{\nu,j},b_{\nu,l}$（$0\le j,l<n$）とする。第 $k$ 係数は

$$
P_{\nu,k}=\sum_{\substack{0\le j,l<n\\j+l=k}}
a_{\nu,j}b_{\nu,l},
\qquad 0\le k\le2n-2.
$$

$j=\max(0,k-(n-1))$、$l=k-j$ を選べば和は非空である。

各単項式は組 $\nu$ と次数の和 $k=j+l$ を一意に決め、係数は体の単位元1である。従って全ての組にわたる $J(2n-1)$ 個の出力は互いに素な非空の単項式集合を持つ二次式である。

入力や定数ではなく、互いに非零スカラー倍でもないので $J(2n-1)$ 個以上の異なるゲート出力が必要である。

従って $s\ge Jn\ge Jn\sqrt{\log_2n}/\sqrt{\log_2 7}$。

二範囲の正の定数の最小値を使えばよい。この検算は乗算への移送を閉じるが、その入力である頑健下界の全証明を再検証したという意味ではない。

## 5. 指数の確定と残された問題

[有限Fourier変換の一括対数指数](../FFT34/index.md#thm-fft34-fourier-exponent) の上下界に [対数指数から正規化された対数の極限へ](../FFT5/index.md#thm-fft5-log-limit) を適用する。第1節の定数が一様なので、$N>2$、$t=\log_2N$ として、適格な体・群・変換の族（組数 $J$ も変えてよい）について

$$
\frac12+\frac{\log_2 c}{\log_2 t}
\le
\frac{\log_2(C_K(T)/(JN))}{\log_2 t}
$$

かつ

$$
\frac{\log_2(C_K(T)/(JN))}{\log_2 t}
\le
\frac{\log_2 C_\epsilon}{\log_2 t}
+\left(\frac12+\epsilon\right)
\frac{\log_2(1+t)}{\log_2 t}.
$$

$t\to\infty$ で定数項は零へ、最後の対数の比は1へ収束する。下極限は $1/2$ 以上、上極限は任意の $\epsilon>0$ に対し $1/2+\epsilon$ 以下である。よって正規化した対数の極限は $1/2$ である。これは端点 $\epsilon=0$ の上界とは別である。

例えば $t=\log_2N$ と置き、候補費用を $F(N)=N\sqrt t\log_2(1+t)$ とする。任意の $\epsilon>0$ に対し、自然対数 $\ln$ を使って $u=\ln(1+t)$ と置くと

$$
\frac{\log_2(1+t)}{(1+t)^\epsilon}
=\frac{u e^{-\epsilon u}}{\ln2}.
$$

$\epsilon>0$ を固定し、関数 $g(u)=ue^{-\epsilon u}$ を $u\ge0$ 上で考える。積の微分と連鎖律により

$$
\frac{dg}{du}
=e^{-\epsilon u}-\epsilon u e^{-\epsilon u}
=(1-\epsilon u)e^{-\epsilon u}.
$$

指数因子は正なので $u=1/\epsilon$ の前では増加、後では減少し、最大値は $1/(e\epsilon)$ である。よって $F(N)$ は $N(1+t)^{1/2+\epsilon}$ の定数倍で抑えられる。

一方、$F(N)/(N\sqrt t)=\log_2(1+t)$ は発散する。

この例は実際の最小回路費用を特定していないが、正の余裕を持つ上界族から端点の上界を論理的に導けないことを示す。

研究の結論を別分野へ移す際も費用の単位を合わせる必要がある。

| 研究対象 | 費用・仮定 |
| --- | --- |
| Fourierの主定理 | 任意係数の二入力線形ゲート。非一様な厳密回路 |
| 多項式乗算 | 形式的係数を出力する除算なし算術ゲート。体の演算を単位費用とする |
| 正規化Walsh | 特定の回路と係数表現のもとでの誤差評価。[FFT23](../FFT23/index.md#thm-fft23-walsh-stability) |
| MMXの行列積研究 | 行列サイズを変数とする算術回路の指数 $9/4$ の主張。Fourierの対数指数とは別 |
| 整数乗算 on tapes | 固定の多テープTuring機械、ビット時間。下界には Weak ETH という3-SATの計算困難性の仮説を課す |
| EOMでの研究評価 | 自然言語、定理の型、証明項、公理、再現の記録を区別する横断的な視点 |

整数の桁は形式多項式の係数と同じでない。例えば二進整数 $3\cdot3=9$ は $(11)_2(11)_2=(1001)_2$ である。

形式積 $(1+X)^2=1+2X+X^2$ に $X=2$ を代入して9になるが、係数2を桁としてそのまま出力することはできない。

桁上がり・係数のビット表現・メモリの移動を扱う必要がある。

[整数乗算の論文](https://mathcommunity.github.io/oai-math-revised/papers/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/) と [行列積の論文](https://mathcommunity.github.io/oai-math-revised/papers/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/) は独立の結果である。

また [FFT35](../FFT35/index.md) の実験で厳密なNTTや小規模修復が一致しても、新方式が全長で実装され高速化したことにはならない。係数の準備、丸め、記憶、並列化を含む性能は別の問いである。

## 6. 演習

### Level A

<a id="ex-fft36-a01"></a>
#### FFT36-A01 適格体と逆変換
- Level: A

法5の体で $G=C_2$ の順変換行列と正規化逆行列を求め、適格条件を確かめよ。

<!-- solution-start -->
**詳細解答**

位数と指数は2。$2^{-1}=3$、$-1=4$ は $4^2=1$ かつ $4\ne1$ なので原始2乗根である。

元と文字番号を $0,1$ の順に並べ、[有限可換群のFourier変換](../FFT2/index.md#def-fft2-group-fourier) に従って成分を $D_{ij}=4^{ij}$ とすれば順変換は

$$
D=\begin{pmatrix}1&1\\1&4\end{pmatrix}
$$

であり、$D^2$ の対角は2、非対角は $1+4=0$。従って $D^{-1}=3D$。これは [文字の直交性と反転](../FFT2/index.md#thm-fft2-group-inversion) の条件を直接確認した例である。
<!-- solution-end -->

<a id="ex-fft36-a02"></a>
#### FFT36-A02 全行列の補正予算
- Level: A

二つの長さ2のブロックを持つ4次行列で、補正 $Z$ の成分 $Z_{1,3},Z_{3,1},Z_{4,4}$ のみが非零である。support の個数を求め、各ブロック内部だけを数える方法がなぜ誤りか述べよ。

<!-- solution-start -->
**詳細解答**

非零成分は三つなので $|\operatorname{supp}Z|=3$。第1・第2行および列を第一ブロック、第3・第4行および列を第二ブロックとすると最初の二成分はブロック外にある。対角ブロックだけを数えると1となり予算を過小評価する。[頑健下界](../FFT13/index.md#thm-fft13-robust) の予算は全行列についてのものなので3を用いる。
<!-- solution-end -->

<a id="ex-fft36-a03"></a>
#### FFT36-A03 量化の順序
- Level: A

「任意の $\epsilon>0$ に対し、全ての適格な体・群で同じ上界定数が使える」という主張を、「体を選んだ後に定数を選べる」主張と比較せよ。

<!-- solution-start -->
**詳細解答**

前者の順序は $\forall\epsilon\ \exists C_\epsilon\ \forall K,G$、後者は $\forall\epsilon\ \forall K\ \exists C_{\epsilon,K}\ \forall G$。

前者が成り立てば後者では $C_{\epsilon,K}=C_\epsilon$ とすればよい。逆は一般には従わない。

例えば添字 $k\ge1$ に対して定数 $C_k=k$ が存在しても、全 $k$ について $k\le C$ を満たす有限の $C$ はない。定数の一様性は独立の論証を要する。
<!-- solution-end -->

<a id="ex-fft36-a04"></a>
#### FFT36-A04 証明課題と公理
- Level: A

比較用ファイルに sorry があり、解答側のトップレベルにはなく、設定には三公理だけを許すと書かれている。この情報から解答が三公理だけに依存すると結論できるか。

<!-- solution-start -->
**詳細解答**

できない。比較用の sorry は照合対象の宣言に属し、解答の依存とは限らない。一方、解答のトップレベルに sorry がなくても、援用した補題が sorry を使っていればその依存が残る。[許容公理集合](../../FML/FML5/index.md#def-fml5-policy) は検査の規則である。実際の依存を #print axioms で取得し、許可集合の部分集合かを検査し、比較用と解答の型の対応も調べる必要がある。
<!-- solution-end -->

### Level B

<a id="ex-fft36-b01"></a>
#### FFT36-B01 標数2の乗算への移送
- Level: B

$K=\mathbb F_2$、$n=12$、$J=3$ とする。第4節の方法で $m$ を選び、固定入力が元の長さに収まることと下界を示せ。$c$ は一括Fourier下界の定数とする。

<!-- solution-start -->
**詳細解答**

$\lfloor12/2\rfloor=6$ は標数2で零、5は非零なので $m=5$。$2m-1=9\le12$ で固定入力の次数は8、可変入力の次数は4。

例えば $\mathbb F_{16}$ は $\mathbb F_2$ を含み、$5\mid(16-1)$ なので [有限Fourier変換の根の存在条件](../FFT2/index.md#thm-fft2-splitting-condition) により原始5乗根を含む。

第4節の [固定多項式積からの巡回Fourier変換の抽出](../FFT34/index.md#lem-fft34-chirp-product) と [一次成分抽出](../FFT5/index.md#thm-fft5-linear-part) を3組に同時適用すれば、15入力の一括変換を元の算術ゲート数以下で計算できる。

[一括線形回路下界](../FFT13/index.md#cor-fft13-batch-lower) により $s\ge15c\sqrt{\log_2 5}$。体の拡大は形式等式を保存するためで、拡大次数を掛ける必要はない。
<!-- solution-end -->

<a id="ex-fft36-b02"></a>
#### FFT36-B02 端点の反例
- Level: B

$F(N)=N\sqrt{\log_2N}\sqrt{\ln(1+\log_2N)}$ とする。任意の $\epsilon>0$ で $F(N)=O_\epsilon(N(1+\log_2N)^{1/2+\epsilon})$ だが端点の上界は成立しないことを示せ。

<!-- solution-start -->
**詳細解答**

$t=\log_2N\ge1$、$u=\ln(1+t)$ と置く。比は

$$
\frac{F(N)}{N(1+t)^{1/2+\epsilon}}
=\sqrt{\frac{t}{1+t}}\sqrt{u}e^{-\epsilon u}
\le \sqrt{u}e^{-\epsilon u}.
$$

$\epsilon$ を固定して右辺の二乗を $h(u)=ue^{-2\epsilon u}$ と置く。$u\ge0$ で

$$
\frac{dh}{du}=(1-2\epsilon u)e^{-2\epsilon u}.
$$

符号は $u=1/(2\epsilon)$ の前で正、後で負なので、最大値は $h(1/(2\epsilon))=1/(2e\epsilon)$。従って比は $1/\sqrt{2e\epsilon}$ 以下である。一方、$F(N)/(N\sqrt{\log_2N})=\sqrt{\ln(1+t)}\to\infty$。従って正の余裕を持つ上界から端点を導く推論は成立しない。
<!-- solution-end -->

<a id="ex-fft36-b03"></a>
#### FFT36-B03 二範囲の定数
- Level: B

小さい位数で $(c,\beta,\eta)=(1/8,1/10,1/4)$、大きい位数で $(1/16,1/5,1/8)$ が頑健下界を保証すると仮定する。全位数で使える定数を作り、閉包の包含を説明せよ。

<!-- solution-start -->
**詳細解答**

$c=1/16,\ \beta=1/10,\ \eta=1/8$ と取る。新しい階数・support予算はどちらの範囲でも元の予算以下である。

補正可能な和の集合を $S$、各範囲で元の集合を $S_i$ とすれば $S\subseteq S_i$。

$S_i$ 上で消える任意の多項式は $S$ 上でも消えるため、$S$ の閉包の点は $S_i$ の閉包にも属する。

従って元の下界 $s\ge c_i h\sqrt{\log_2N}$ が適用でき、$c_i\ge c$ より新しい下界も成立する。
<!-- solution-end -->

<a id="ex-fft36-b04"></a>
#### FFT36-B04 線形ゲートの抽出
- Level: B

$u=2+x+y^2$、$v=3+4y+x^2$ を有理数体上で考え、$uv$ の定数項と一次部分を求め、二入力線形ゲートで一次部分を表せ。

<!-- solution-start -->
**詳細解答**

定数項は $2\cdot3=6$。一次項を生むのは定数と一次部分の積だけである。$u_1=x$、$v_1=4y$ なので

$$
(uv)_1=2(4y)+3x=3x+8y.
$$

ゲートの係数を3,2、入力線を $x,4y$ とすれば一つで計算できる。入力の $4y$ を直接 $y$ として係数8に吸収してもよい。[一次成分の線形ゲート化](../FFT5/index.md#thm-fft5-linear-part) はこの操作を全ゲートで行う。
<!-- solution-end -->

### Level C

<a id="ex-fft36-c01"></a>
#### FFT36-C01 研究結果の受入範囲
- Level: C

ある論文に単独・一括の厳密Fourier上下界、形式的多項式乗算の上下界、浮動小数点安定性があるとする。比較用の一括命題は量化・モデルが一致し、解答の型も一致した。独立した二つの健全なカーネルが、固定した同じ解答の証明を一括命題について許容公理の範囲内で受理したが、乗算下界の形式化はなく、安定性の検証は行っていない。何を受け入れられるか。乗算下界の自然言語での帰結、端点と整数乗算への移行の扱いも述べよ。

<!-- solution-start -->
**詳細解答**

まず [複数カーネルによる受入条件](../../FML/FML6/index.md#def-fml6-multikernel) に従えば、指定された一括の定理について型と許可公理の条件を満たす証明が受理されたといえる。$J=1$ とすれば単独順逆の上下界もその数学的特殊化で得られる。ただし単独用の別の証明項を再実行したことにはならない。

次に [独立な形式的多項式乗算の対数指数](../FFT34/index.md#cor-fft34-convolution-exponent) の下界への自然言語での移送を確認する。$n\ge8$ で $m\ge n/4$ を標数を避けて選び、原始根を含む拡大体へ移す。

[固定入力への特殊化](../FFT34/index.md#lem-fft34-chirp-product) と [全変数の一次成分抽出](../FFT5/index.md#thm-fft5-linear-part) で $J$ 個の長さ $m$ の変換を $s$ 以下の線形ゲートで計算できる。従って

$$
s\ge cJm\sqrt{\log_2m}
\ge cJn\sqrt{\log_2n}/(4\sqrt3).
$$

$2\le n<8$ では第4節の互いに素な単項式集合を持つ $J(2n-1)$ 個の出力から $s\ge Jn$ を得る。$\log_2n\le\log_2 7$ なので

$$
s\ge\frac{Jn\sqrt{\log_2n}}{\sqrt{\log_2 7}}.
$$

二範囲の定数の最小値が全長に通用する。この帰結は数学的には一括下界と移送の論証から得られるが、乗算下界自体の形式証明が独立に受理されたとはいえない。乗算上界の証明も別途確認する。安定性は正確な体演算の回路の型からは導けない。任意の $\epsilon>0$ の上界は $\epsilon=0$ を保証せず、整数のビット時間には係数表現と桁上がりの費用が必要になる。仮定された受理範囲を [証拠台帳](../../FML/FML7/index.md#def-fml7-proof-ledger) にそれぞれ別の行として残す。
<!-- solution-end -->

## 7. 総括

古典FFTは構造を分解して計算を再利用する。研究上の新しい構成は予測と修復、さらに異種の軸操作を同期させることでその再利用を深める。幾何的な下界は階数とsupportを同時に調べ、ブロックを横断する回路にも制約を与える。この両側を同じ計算モデルに置くことで、対数指数という結論の意味を理解できる。

研究証明を読むときは、主張の量化、外部入力、自然言語の証明、形式証明の型と証明項、再現された検査結果を区別する。その区別を保ったまま、新しい結果が出ればどの行を更新すべきか判断できるようになろう。
