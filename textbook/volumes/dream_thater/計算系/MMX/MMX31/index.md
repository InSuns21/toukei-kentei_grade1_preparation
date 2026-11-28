# MMX31 長方形指数：原論文の帰結とLean scopeのより強い公式を区別、dual exponent・正方極限・軸境界・rigidityの依存を追う

[MMX7](../MMX7/index.md) では三辺の増大率を指定して、最大の面の成分数と正方行列積から長方形の指数を挟みました。[MMX30](../MMX30/index.md) では正方形の指数が $9/4$ という仮定を有限サイズの下界に移しました。しかし、正方形の値だけで長方形の値まで決まるわけではありません。本講では、正方版論文から得られる帰結を自力で導いた後、別途必要な幾何学的な条件を明示して厳密公式を読み解きます。

直接前提：[MMX7](../MMX7/index.md)、[MMX30](../MMX30/index.md)。

## 1. 正方形の下界を長方形へ移す

体 $F$ を固定し、正整数 $m,k,p$ に対する [行列積テンソル](../../TSP/TSP7/index.md#def-tsp7-matrix-multiplication) を $M_{m,k,p}$ とします。左入力の座標写像を $a^{ih}$、右入力の座標写像を $b^{hj}$、出力の標準基底を $E_{ij}$ とすると、

$$
M_{m,k,p}=\sum_{i=1}^m\sum_{h=1}^k\sum_{j=1}^p a^{ih}\otimes b^{hj}\otimes E_{ij}.
$$

$i,h,j$ はそれぞれ行、縮約方向、列の番号であり、三因子の次元は順に $mk,kp,mp$ です。

$R_F(T)$ は [テンソル階数](../../TSP/TSP2/index.md#def-tsp2-tensor-rank)、すなわち単純テンソルの和の最小項数です。$\widetilde R_F(T)$ は [漸近階数](../../TSP/TSP9/index.md#def-tsp9-asymptotic-rank) で、$\boxtimes$ を [テンソルのKronecker積](../../TSP/TSP5/index.md#def-tsp5-kronecker) とすると

$$
\widetilde R_F(T)=\lim_{q\to\infty}R_F(T^{\boxtimes q})^{1/q}.
$$

$q$ は正整数の反復回数で、列番号 $j$ とは別です。$\underline R_{\mathrm{geom}}(T)$ は代数閉包上での [幾何的境界階数](../MMX30/index.md#def-mmx30-geometric-border) です。正方形の指数を $\omega_F$ と書きます。これは [正方行列積指数](../../TSP/TSP14/index.md#def-tsp14-omega) の定義によります。

三つの量は有限サイズの全演算数とは区別します。

<a id="thm-mmx31-rectangular-rank-lower"></a>

<!-- formal-statement-start -->
> **定理（長方形の有限サイズ下界）**
>
> MMX30と同じく、任意の体上の形式回路による正方行列積指数が $9/4$ であると仮定する。任意の体 $F$、正整数 $m,k,p$ に対し、
>
$$
\min\{R_F(M_{m,k,p}),\widetilde R_F(M_{m,k,p}),
\underline R_{\mathrm{geom}}(M_{m,k,p})\}
\ge \max\{mk,kp,pm,(mkp)^{3/4}\}.
$$
<!-- formal-statement-end -->

見取り図：まず三つの面を平坦化して成分数を数えます。次に三方向の長方形をテンソル積で組み合わせ、正方形の下界を三乗根に戻します。

<!-- proof-start -->
### 証明

[テンソルの平坦化](../../TSP/TSP3/index.md#def-tsp3-flattening) は、基底展開の一因子を行、残り二因子を列として同じ係数を行列に並べる操作である。第1因子を行側とすると $mk$ 行、$(kp)(mp)$ 列の行列になる。$\delta_{uv}$ を $u=v$ のとき1、それ以外で0とする。行 $(i,h)$、列 $((h',j),(i',j'))$ の成分は

$$
\delta_{hh'}\delta_{ii'}\delta_{jj'}.
$$

これは上の基底展開で三つの添字対が一致する条件を表す。各列番号から非零成分を持ち得る行 $(i',h')$ が一意に決まる。各行には例えば列 $((h,1),(i,1))$ に1があるため、行の線形結合が零ならこの列を見てその行の係数が0と分かる。従って $mk$ 本の行は独立で階数は $mk$。

他の因子についても $(h,j)$ を固定した行には $(i,h),(i,j)$ が、$(i,j)$ を固定した行には $(i,h),(h,j)$ が現れ、互いに台が重ならないため、階数はそれぞれ $kp,pm$ である。

[平坦化による階数下界](../../TSP/TSP3/index.md#thm-tsp3-flattening-bound) により、単純テンソルの平坦化階数は高々1なので、通常階数は三つの値以上である。行列の階数が $r$ 以下という条件はすべての $(r+1)$ 次小行列式が零という閉条件であり、代数閉包上での境界階数にも同じ下界が成立する。

冪では [行列積テンソルの積と階数評価](../../TSP/TSP7/index.md#thm-tsp7-product) により三辺が $m^q,k^q,p^q$ となる。従って通常階数は少なくとも $\max\{(mk)^q,(kp)^q,(pm)^q\}$。$q$ 乗根を取ると下界は $q$ に依存しない $\max\{mk,kp,pm\}$ となる。極限に移せば漸近階数にも三面の下界が成立する。

次に [長方形指数の基本上下界](../MMX7/index.md#thm-mmx7-bounds) の三方向の積と同じ添字の組を作る。

$$
M_{m,k,p}\boxtimes M_{k,p,m}\boxtimes M_{p,m,k}
\simeq M_{d,d,d},\qquad d=mkp.
$$

通常階数の三方向の値は [長方形指数の正規化と対称性](../MMX7/index.md#prop-mmx7-normalization) の証明にある基底の付け替えと脚の置換で等しい。[階数の劣乗法性](../../TSP/TSP5/index.md#thm-tsp5-rank-subrank-operations) を二回使うと

$$
R_F(M_{d,d,d})\le R_F(M_{m,k,p})^3.
$$

各三辺を $q$ 乗した場合にも同じ比較が成立し、左辺は $R_F(M_{d,d,d}^{\boxtimes q})$、右辺は $R_F(M_{m,k,p}^{\boxtimes q})^3$ になる。両辺の $q$ 乗根を取り、$q\to\infty$ として

$$
\widetilde R_F(M_{d,d,d})\le\widetilde R_F(M_{m,k,p})^3
$$

を得る。

境界階数の劣乗法性も確認する。代数閉包 $L=\overline F$ 上の二つのテンソル空間で、階数がそれぞれ高々 $r,s$ の集合を $A_r,B_s$ とし、積の空間で階数が高々 $rs$ の集合を $C_{rs}$ とする。上線に $Z$ を添える記法は [幾何的境界階数](../MMX30/index.md#def-mmx30-geometric-border) の定義で用いた Zariski 閉包を表す。

$U\in A_r,V\in B_s$ なら分解の積は高々 $rs$ 項なので $U\boxtimes V\in C_{rs}$。$V\in B_s$ を固定したとき、集合

$$
\{U:U\boxtimes V\in\overline{C_{rs}}^{\,Z}\}
$$

は $U\mapsto U\boxtimes V$ が多項式写像であるため Zariski 閉集合であり、$A_r$ を含む。よって $\overline{A_r}^{\,Z}$ も含む。

次に任意の $U\in\overline{A_r}^{\,Z}$ を固定する。同じ逆像の議論で

$$
\{V:U\boxtimes V\in\overline{C_{rs}}^{\,Z}\}
\supseteq\overline{B_s}^{\,Z}
$$

となる。従って $r,s$ を二つのテンソルの幾何的境界階数に取れば、積の幾何的境界階数は高々 $rs$ である。脚・添字の置換は逆も多項式写像となる線形同型であり、階数の集合を相互に移すため閉包も相互に移す。よって三方向の境界階数の値は等しく、正方形の境界階数はその三乗以下である。

そこで三種類のうち任意の量を $Q$ と書く。[正方行列積の有限サイズ下界と漸近階数](../MMX30/index.md#thm-mmx30-finite-bounds) を $d\ge2$ に適用すると

$$
Q(M_{m,k,p})^3\ge Q(M_{d,d,d})\ge d^{9/4}.
$$

三乗根を取ると $(mkp)^{3/4}$ 以上となる。$d=1$ なら三辺はすべて1で、非零のスカラー積テンソルの三種類の値はすべて1である。三面の下界と合わせて結論を得る。
<!-- proof-end -->

例えば三辺が $8,8,8$ なら面の下界は64、体積からの下界は $8^{9/4}=64\cdot 8^{1/4}>64$ です。一方 $8,2,8$ なら面の下界は64、体積からの下界は $128^{3/4}=2^{21/4}<2^6=64$ です。形状によってどちらが強いかが変わります。

## 2. 原論文が与える双対指数の範囲

[長方形行列積指数](../MMX7/index.md#def-mmx7-rectangular-exponent) を $w_F(a,b,c)$ とします。$a,b,c$ は非負の実数で、基準サイズ $N\ge1$ に対して三辺は $\lceil N^a\rceil,\lceil N^b\rceil,\lceil N^c\rceil$ です。

[MMX7第3節の再帰と双線形化](../MMX7/index.md#thm-mmx7-bounds) により、除算なしの形式恒等式を計算する全算術演算数でも同じ指数を得ます。有限体では入力点上だけで一致する多項式関数ではなく、係数まで一致する恒等式を要求します。

[長方形指数の基本上下界](../MMX7/index.md#thm-mmx7-bounds) に正方形の等式 $\omega_F=9/4$ を代入すると、降順の重み $x\ge y\ge z$ に対して

$$
\max\{x+y,3(x+y+z)/4\}
\le w_F(a,b,c)\le x+y+z/4.
$$

この評価は $0\le\beta\le1$ として $x=y=1,z=\beta$ に対して

$$
w_F(1,1,\beta)\ge\max\{2,3(2+\beta)/4\}
$$

となります。[長方形指数の正規化と対称性](../MMX7/index.md#prop-mmx7-normalization) により $w_F(1,\beta,1)=w_F(1,1,\beta)$ です。[双対行列積指数](../MMX7/index.md#def-mmx7-dual-exponent) $\alpha_F$ を定める集合に $\beta$ が入るには $3(2+\beta)/4\le2$ が必要です。

両辺を4倍して6を引けば $3\beta\le2$、従って $\alpha_F\le2/3$ です。

2026年11月24日版の [原論文の帰結（consequences.tex）](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/consequences.tex) は、別の長方形算法の結果 $w_F(1,1,1/2)=2$ を引用しています。これを用いると $1/2$ が双対指数の集合に入るので $\alpha_F\ge1/2$。よってこの論文の帰結は

$$
1/2\le\alpha_F\le2/3
$$

です。この段階では $\beta=3/5$ の指数が2かどうかすら確定しません。正方形の下界から得た情報を、長方形についての等式へ勝手に強めてはいけません。

## 3. 長方形指数の比較関数

ここからは [Lean scope 107](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/107.md) のより強い主張を検討します。まず三つの重みから実数を一つ返す候補 $U$ を定め、その性質を計算します。候補を定義しただけでは算法の存在も下界も示したことになりません。重みを降順に並べた $x\ge y\ge z$ のうち最大二辺の和 $x+y$ に非負の補正項を足す形にし、補正項が正になる正の重みの組を活性形状と呼びます。

<a id="def-mmx31-benchmark"></a>

<!-- formal-statement-start -->
> **定義（長方形指数の比較関数）**
>
> 非負実数 $a,b,c$ の降順の並べ替えを $x\ge y\ge z$ とする。長方形指数の比較関数 $U$ を
>
$$
U(a,b,c)=
\begin{cases}
x+y+\dfrac{\max(0,(x+y)z-xy)^2}{4xyz},&z>0,\\
x+y,&z=0
\end{cases}
$$
>
> とする。$U(a,b,c)>x+y$ を満たす正の重みの形状を活性形状と呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mmx31-benchmark -->
**定義の確認**

$(a,b,c)=(1,1,3/4)$ なら降順のままで $z>0$。$(x+y)z-xy=2(3/4)-1=1/2$、分母は $4(3/4)=3$ なので

$$
U(1,1,3/4)=2+\frac{(1/2)^2}{3}=25/12.
$$

$25/12>2$ なので活性形状です。一方 $(1,1,1/4)$ では差が $-1/2$ なので最大値は0、$U$ の値は2となり活性ではありません。$(1,0,2)$ では並べ替えが $(2,1,0)$ で、分母を使わず $U=3$ です。
<!-- definition-example-end -->

正の重みについて分母は正です。従って補正項が正になる必要十分条件は $(x+y)z-xy>0$、すなわち $z>xy/(x+y)$ です。閾値 $h=xy/(x+y)$ は $0<h<y$ を満たします。実際 $h/y=x/(x+y)<1$ です。

補正項は $z>h$ のとき

$$
\frac{(x+y)^2(z-h)^2}{4xyz}
$$

と書けます。閾値直後では二次の小さな増分から始まります。$z\downarrow0$ ではいずれ $z<h$ となるため補正項は恒等的に0です。$x,y$ を正に固定した軸境界への極限は $x+y$ で、零除算は必要ありません。

また $t>0$ で三辺の重みを $t$ 倍すると補正項の分子は $t^4$ 倍、分母は $t^3$ 倍なので $U(ta,tb,tc)=tU(a,b,c)$。$t=0$ でも両辺0です。

## 4. 剛性の二者択一と正方形による決着

[長方形指数の比較関数](#def-mmx31-benchmark) を基準に、すべての正の重みで等号が成立するか、すべての活性形状で厳密に小さいか、という二者択一を考えます。これを長方形の剛性の二者択一と呼びます。単に $w_F$ が連続、単調、対称という性質とは異なります。

<a id="def-mmx31-rigidity"></a>

<!-- formal-statement-start -->
> **定義（長方形の剛性条件）**
>
> 体 $F$ について、次の二つの命題の少なくとも一方が成り立つことを長方形の剛性条件とする。
>
> 1. すべての正の重み $a,b,c$ で $w_F(a,b,c)=U(a,b,c)$。
> 2. すべての活性形状 $a,b,c$ で $w_F(a,b,c)<U(a,b,c)$。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mmx31-rigidity -->
**定義の確認**

仮想の比較対象 $f(a,b,c)=U(a,b,c)$ は正の重みのすべてで等しいので、$w_F$ の位置に $f$ を入れた条件1を満たします。

$g(a,b,c)=x+y$（$x,y$ は最大と次大の重み）は、活性形状の定義そのものから常に $g<U$ なので条件2を満たします。これは論理構造の例であり、$g$ が実際の行列積指数だという主張ではありません。

逆に正方形では $U(1,1,1)=2+(2-1)^2/4=9/4$ と一致し、例えば活性形状 $(1,1,3/4)$ では $U=25/12$ 未満となる関数は、条件1を後者で破り、条件2を正方形で破ります。正方形も $9/4>2$ より活性形状です。従って一つの形状での等式だけでは剛性条件を検証できません。
<!-- definition-example-end -->

<a id="thm-mmx31-rigidity-consequence"></a>

<!-- formal-statement-start -->
> **定理（剛性と正方形等式からの長方形公式）**
>
> 体 $F$ について長方形の剛性条件と $w_F(1,1,1)=9/4$ を仮定する。このときすべての非負重み $a,b,c$ について $w_F(a,b,c)=U(a,b,c)$ である。
<!-- formal-statement-end -->

見取り図：正方形は活性形状なので、厳密な改善がすべての活性形状で起きる場合を排除できます。零の重みだけは以前の初等的な上下界で決めます。

<!-- proof-start -->
### 証明

[長方形指数の比較関数](#def-mmx31-benchmark) に $x=y=z=1$ を代入すると

$$
U(1,1,1)=2+\frac{(2-1)^2}{4}=9/4>2.
$$

したがって正方形は活性形状である。[長方形の剛性条件](#def-mmx31-rigidity) の条件2を仮定すると、正方形について $w_F(1,1,1)<9/4$ となり仮定に矛盾する。選言の少なくとも一方が成立し条件2は偽なので、条件1が成立し、すべての正の重みの等式が得られる。

非負重みで一つ以上が零なら、降順の最小値 $z=0$ である。[長方形指数の基本上下界](../MMX7/index.md#thm-mmx7-bounds) は

$$
x+y\le w_F(a,b,c)\le x+y+(\omega_F-2)0=x+y.
$$

従って $w_F=x+y=U$。すべて零でも上下界は0である。以上で全非負重みを覆う。
<!-- proof-end -->

この証明は剛性条件それ自体を証明していません。剛性条件は次の一次資料に依存する研究上の入力です。

## 5. Lean側の証明経路と計算モデル

以下のリンクは同じコミット 3344da59991ed94f9ba711217b29c1d760badfa6 のソースを指します。

| 段階 | ソースと定理 | 論理的な役割 |
| --- | --- | --- |
| 幾何・ネットワーク | [Obstruction.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/MatrixExponent/Obstruction.lean) の contact_of_network_estimates | 素体上の hard と stage を入力に、shared pricing からの圧縮とリスト下界の矛盾を使う |
| 入力の実現 | [Realization.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/MatrixExponent/Realization.lean) の contact_of_installations | BatchDescent.hard と設置条件から上の入力を供給する |
| 正方形と剛性 | [FieldFormula.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/MatrixExponent/FieldFormula.lean) の omega_eq_and_rigidity | Rounds.installable を適用し、正方形等式と Rectangle.Rigidity を同時に得る |
| 形状への伝播 | [Rectangle/Model.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/MatrixExponent/Rectangle/Model.lean)、[Rectangle/Dual.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/MatrixExponent/Rectangle/Dual.lean) | Rigidity の二分岐を positive_shapes で解消し、all_shapes で軸を追加する |
| 除算なしの計算 | [Integral/RingFormula.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/MatrixExponent/Integral/RingFormula.lean) の exponent_eq | 体上の公式を of_fields に渡し、非自明な可換環の除算なしの指数へ移す |
| 公開された主張 | [RectangularCircuitModel.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/SpectralBooks/RectangularCircuitModel.lean)、[ExactExponent.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean) | formalOmega_eq_integral と benchmark_sorted により定義と重みの順番を合わせる |

注意すべきなのは Rectangle.exponent と formalOmega が同一の定義ではないことです。前者の剛性を後者へ移すにはモデルの比較が必要です。上表の Integral の段階がそれを担います。ここではその定理を外部入力とし、全ネットワーク・幾何の証明を改めて展開することはしません。

[Comparator の宣言](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/MatrixExponent.lean) は、加算・減算・乗算の費用を1、入力・定数の読み出しを0とするプログラムの形式恒等式を対象にしています。

wireDimension は自然数 $N\ge1$ に対する $\lceil N^w\rceil$ です。任意の $\varepsilon>0$ について $C N^{s+\varepsilon}$ 以下という条件を満たす $s$ の下限を取ります。

MMX7の定義で上界に任意の正の余裕を許すことと同じ下限になる理由は、余裕なしの指数が集合に入れば余裕ありの条件を満たし、逆に余裕ありの指数 $s$ から任意の $s+\varepsilon$ が余裕なしの集合に入るからです。

Comparator では引数 $(w_{12},w_{23},w_{31})$ と行列の辺 $(m,k,p)$ の対応が $(w_{31},w_{12},w_{23})$ です。[長方形指数の正規化と対称性](../MMX7/index.md#prop-mmx7-normalization) によりこの巡回は指数を変えません。

負の重みの場合も $0<N^w\le1$ なので天井は1となり、重み0に置き換えられます。

Leanの実数の除算では分母0の商を0とするため、数式の零の重みは第3節の別分岐と一致します。通常の実数の分数では $0/0$ を計算してはいけません。

Comparator の定理本体には sorry が置かれ、比較する型を記述しています。実装側 ExactExponent の三定理にはその箇所に sorry はありませんが、この事実だけでは推移的な依存の公理やビルド成功は分かりません。定理の宣言、実装の証明項、カーネルの検査、独立した数学的検証は別の段階です。本講の初等的な帰結は外部入力を明示した条件付きの論証として読み、全依存の検査は次講の課題とします。

## 6. 厳密公式から双対指数を計算する

以降はすべての非負重みで $w_F=U$ が成立することを仮定します。最大二辺の指数を固定したとき、最小辺をどれだけ大きくできるでしょうか。

<a id="thm-mmx31-harmonic-threshold"></a>

<!-- formal-statement-start -->
> **定理（最大面の指数を保つ閾値）**
>
> 体 $F$ 上で $w_F=U$ がすべての非負重みに対して成立すると仮定する。$x\ge y>0$、$0\le z\le y$ に対し、
>
$$
w_F(x,y,z)=x+y
\quad\Longleftrightarrow\quad
z\le\frac{xy}{x+y}.
$$
>
> 特に双対行列積指数 $\alpha_F=1/2$ であり、$0\le\beta\le1$ では
>
$$
w_F(1,1,\beta)=
\begin{cases}
2,&0\le\beta\le1/2,\\
2+\dfrac{(\beta-1/2)^2}{\beta},&1/2<\beta\le1.
\end{cases}
$$
<!-- formal-statement-end -->

見取り図：正の分母を持つ平方が零になる条件を解きます。零の重みを別に確認して、集合の上限が実際に達成されることまで示します。

<!-- proof-start -->
### 証明

$z=0$ なら [長方形指数の比較関数](#def-mmx31-benchmark) により $w_F=x+y$ であり、右辺の閾値は正なので不等式も成立する。

$z>0$ の場合は分母 $4xyz$ が正であるから、$U=x+y$ と補正項の分子が零であることが同値である。

$$
\max(0,(x+y)z-xy)^2=0
\iff (x+y)z-xy\le0.
$$

$x+y>0$ で割れば $z\le xy/(x+y)$。逆の推論もすべて同値変形である。$xy/(x+y)$ は区間 $(0,y)$ に属するので、条件を満たす重み全体は閉区間 $[0,xy/(x+y)]$ である。

$x=y=1$ なら閾値は $1/2$。[長方形指数の正規化と対称性](../MMX7/index.md#prop-mmx7-normalization) により [双対行列積指数](../MMX7/index.md#def-mmx7-dual-exponent) の集合は $[0,1/2]$ となる。上限は $1/2$ であり端点も含まれる。

$\beta>1/2$ なら $(x+y)z-xy=2\beta-1>0$ なので、

$$
\frac{(2\beta-1)^2}{4\beta}
=\frac{(\beta-1/2)^2}{\beta}.
$$

これで二つの分岐の式が従う。
<!-- proof-end -->

例えば $\beta=3/5$ なら増分は $(1/10)^2/(3/5)=1/60$ なので指数は $121/60$。原論文からの評価だけでは確定しなかった形状が、より強い条件により判定できました。

$\beta\uparrow1$ では分母が1に近づき増分が $1/4$ に近づくため、正方形の $9/4$ と一致します。

指数が2という主張は任意の正の余裕を含む漸近的な主張であり、有限の行列で必ず最速になることや、厳密な二次の費用で計算できることを意味しません。

## 7. 演習と詳細解答

### Level A

<a id="ex-mmx31-a01"></a>

#### MMX31-A01 三面と体積
- Level: A
- ID: MMX31-A01

任意の体上の形式回路による正方指数 $9/4$ を仮定し、三辺 $(16,16,4)$ の有限サイズ下界を求めよ。

<!-- solution-start -->
##### 詳細解答

[長方形の有限サイズ下界](#thm-mmx31-rectangular-rank-lower) により三面は $256,64,64$、体積は $16\cdot16\cdot4=2^{10}$。体積項は $2^{30/4}=2^{7.5}<2^8$。従って三種類の量は少なくとも256である。
<!-- solution-end -->

<a id="ex-mmx31-a02"></a>

#### MMX31-A02 非対称な閾値
- Level: A
- ID: MMX31-A02

重み $x=3,y=2,z=1$ で $U$ の値と活性かどうかを求めよ。

<!-- solution-start -->
##### 詳細解答

[長方形指数の比較関数](#def-mmx31-benchmark) の閾値は $6/5$。$1<6/5$ なので差 $(3+2)1-3\cdot2=-1$、最大値は0。従って $U=5$ で活性ではない。
<!-- solution-end -->

<a id="ex-mmx31-a03"></a>

#### MMX31-A03 軸と原点
- Level: A
- ID: MMX31-A03

重み $(0,4,2)$ と $(0,0,0)$ の指数を、剛性条件を使わず求めよ。

<!-- solution-start -->
##### 詳細解答

[長方形指数の基本上下界](../MMX7/index.md#thm-mmx7-bounds) で $z=0$ なので下界と上界はともに $x+y$。前者は $4+2=6$、後者は $0+0=0$。後者では実際に三辺とも1である。
<!-- solution-end -->

<a id="ex-mmx31-a04"></a>

#### MMX31-A04 正方出力の比較
- Level: A
- ID: MMX31-A04

厳密公式を仮定し、$\beta=2/3$ の $w_F(1,1,\beta)$ を計算せよ。

<!-- solution-start -->
##### 詳細解答

[最大面の指数を保つ閾値](#thm-mmx31-harmonic-threshold) より $2/3>1/2$ なので増分は $(2/3-1/2)^2/(2/3)=(1/6)^2\cdot3/2=1/24$。指数は $49/24>2$。
<!-- solution-end -->

### Level B

<a id="ex-mmx31-b01"></a>

#### MMX31-B01 正方形の帰結だけの限界
- Level: B
- ID: MMX31-B01

$\omega_F=9/4$ と $w_F(1,1,1/2)=2$ を仮定する。$\alpha_F$ の範囲を導け。また $\beta=3/5$ では三方向の積の下界だけで指数2を否定できるか。

<!-- solution-start -->
##### 詳細解答

[双対行列積指数](../MMX7/index.md#def-mmx7-dual-exponent) の集合は $1/2$ を含む。指数2を満たす $\beta$ には [長方形指数の基本上下界](../MMX7/index.md#thm-mmx7-bounds) より $2\ge3(2+\beta)/4$ が必要である。

$8\ge6+3\beta$ から $\beta\le2/3$、上限もこの値以下である。従って $1/2\le\alpha_F\le2/3$。

$\beta=3/5$ の体積項は $3(13/5)/4=39/20<2$、最大面の下界は2なので否定できない。
<!-- solution-end -->

<a id="ex-mmx31-b02"></a>

#### MMX31-B02 剛性の必要性
- Level: B
- ID: MMX31-B02

正の重みを降順に並べた $x,y,z$ に対し $f=\max\{x+y,3(x+y+z)/4\}$ とする。$f$ は正方形で $U$ に一致するが、剛性条件を満たさないことを示せ。

<!-- solution-start -->
##### 詳細解答

[長方形指数の比較関数](#def-mmx31-benchmark) から $U(1,1,1)=9/4$。正方形で $f=\max\{2,9/4\}=9/4=U$。従って活性な正方形で厳密な不等式がないので [長方形の剛性条件](#def-mmx31-rigidity) の条件2は偽。

一方 $(1,1,3/5)$ では $f=\max\{2,39/20\}=2$、$U=2+((6/5-1)^2)/(12/5)=2+1/60$ であるから条件1も偽。

$f$ は下界の候補にすぎず実際の指数と主張していない。この例は正方形での等式と下界だけでは二者択一を導けないことを示す。
<!-- solution-end -->

<a id="ex-mmx31-b03"></a>

#### MMX31-B03 非対称な活性形状
- Level: B
- ID: MMX31-B03

厳密公式を仮定し、$w_F(2,3,3/2)$ を求め、正方ブロック上界と比較せよ。

<!-- solution-start -->
##### 詳細解答

降順は $(3,2,3/2)$。閾値 $6/5<3/2$ なので活性である。[長方形指数の比較関数](#def-mmx31-benchmark) の差は $5\cdot3/2-6=3/2$、分母は $4\cdot3\cdot2\cdot3/2=36$。

補正項は $(9/4)/36=1/16$、従って $w_F=81/16$。

[長方形指数の基本上下界](../MMX7/index.md#thm-mmx7-bounds) と正方形等式からブロック上界は $5+3/8=86/16$。厳密公式の値はこれより $5/16$ 小さい。
<!-- solution-end -->

<a id="ex-mmx31-b04"></a>

#### MMX31-B04 正規化と閾値の連続性
- Level: B
- ID: MMX31-B04

$x,y>0$ を固定して $h=xy/(x+y)$ とする。$U$ の $z$ に関する左右の極限が $z=h$ で一致すること、および三重みを $t>0$ 倍すると閾値が $t$ 倍になることを示せ。

<!-- solution-start -->
##### 詳細解答

[長方形指数の比較関数](#def-mmx31-benchmark) を用いる。$h/x=y/(x+y)<1$、$h/y=x/(x+y)<1$ なので、$h<\min(x,y)$ であり閾値の両側は最小辺の範囲にある。左では補正項が0、右では $(x+y)^2(z-h)^2/(4xyz)$ である。$z\downarrow h$ で分子は0、分母は $4xyh>0$ に近づくので右極限も $x+y$。また $h(tx,ty)=t^2xy/[t(x+y)]=th(x,y)$。重みの正規化で活性かどうかは変わらない。
<!-- solution-end -->

### Level C

<a id="ex-mmx31-c01"></a>

#### MMX31-C01 証明経路の再構成
- Level: C
- ID: MMX31-C01

体 $F$ 上で $w_F(1,1,1)=9/4$ と剛性条件を仮定する。$w_F(2,2,z)$ が4になる $z\in[0,2]$ の範囲を求め、$z=3/2$ の指数を計算せよ。さらにこの結論を正方版論文だけから導いたと主張できない理由を説明せよ。

<!-- solution-start -->
##### 詳細解答

まず [長方形の剛性条件](#def-mmx31-rigidity) の条件2を正方形に適用すると $w_F(1,1,1)<U(1,1,1)=9/4$。仮定に矛盾するため条件1が成立する。零重みでは [長方形指数の基本上下界](../MMX7/index.md#thm-mmx7-bounds) が一致する。従って [剛性と正方形等式からの長方形公式](#thm-mmx31-rigidity-consequence) の結論を得る。

$x=y=2$ では [最大面の指数を保つ閾値](#thm-mmx31-harmonic-threshold) が $4/4=1$ を与えるため、範囲は $[0,1]$。

$z=3/2$ では差 $4(3/2)-4=2$、分母 $4\cdot2\cdot2\cdot(3/2)=24$、補正項 $4/24=1/6$。指数は $25/6$。

[長方形指数の正規化と対称性](../MMX7/index.md#prop-mmx7-normalization) に $t=2$ を適用しても、次のように一致する。

$$
w_F(2,2,3/2)=2w_F(1,1,3/4)=2(25/12)=25/6.
$$

[長方形指数の基本上下界](../MMX7/index.md#thm-mmx7-bounds) による体積下界はこの形状で $3(2+2+3/2)/4=33/8$、最大面下界は4である。$33/8=99/24<100/24=25/6$ なので下界だけでは厳密値に届かない。剛性の入力および回路モデルの移送が別途必要である。
<!-- solution-end -->

## 8. 次講への接続

正方形の等式から直接出る帰結と、剛性・モデル移送によって初めて得られる長方形公式を分けました。次講 MMX32 では各論文の依存関係と形式化の検査範囲をまとめ、どの数学的主張がどの仮定に依存するかを整理します。
