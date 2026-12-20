# DIFF4D3 Dirac作用素・Weitzenböck公式・指数定理の適用

前講では[半スピノル束](../DIFF4D2/index.md#def-diff4d2-spinor-bundles) $W^+,W^-$ と、それらを交換するClifford作用を構成しました。今度は場を微分することで、どのようなスピノルが方程式を満たすのかを調べます。微分を二回合成すると、計量と線束の曲率が現れます。最後に解空間の次元の差を位相的な数で計算します。

以下、$M$ は連結・閉（コンパクトで境界なし）・向き付き滑らかな4次元Riemann多様体とし、Spinᶜ構造を固定します。

$L$ は[行列式線束](../DIFF4D2/index.md#def-diff4d2-det-line)、$A$ はその滑らかなユニタリ接続、$F_A$ は虚数値2形式である曲率です。$c(v)$ は前講のClifford作用、$c_a=c(e_a)$ は正規直交枠での略記です。

[曲率テンソル](../../GEO/GEO16/index.md#def-geo16-curvature) の符号は

$$
R(X,Y)=\nabla_X\nabla_Y-\nabla_Y\nabla_X-\nabla_{[X,Y]}
$$

とし、断面曲率は $\langle R(e_i,e_j)e_j,e_i\rangle$ とします。

<!-- definition-example-audit: strict -->

## 1. 行列式線束の接続から微分を作る

[Spinᶜの二重被覆](../DIFF4D2/index.md#prop-diff4d2-double-cover) の二つの射影を合わせた微分は Lie 環の同型です。直交枠束のLevi–Civita接続と $L$ の単位枠束の接続を直積に入れ、二重被覆の微分の逆で持ち上げます。[主束の接続1形式](../../GBG/GBG7/index.md#def-gbg7-connection-form) の再生条件は垂直ベクトルの射影が Lie 環写像で与えられることから、右同変条件はこの写像が随伴作用を保つことから従います。したがって持ち上げは接続です。

局所正規直交枠 $e_1,\dots,e_4$ を選びます。$\omega_{ab}(X)=\langle\nabla_X e_a,e_b\rangle$ は実交代行列の成分です。$A$ の局所接続1形式を $\alpha$ と書き、スピノルの局所成分に対する接続を

$$
\nabla^A_X\psi=X\psi+B(X)\psi+\tfrac12\alpha(X)\psi,\qquad
B(X)=\tfrac14\sum_{a,b}\omega_{ab}(X)c_ac_b
$$

と表します。

この式の係数を確かめます。[Clifford関係](../DIFF4D2/index.md#prop-diff4d2-clifford-relations) から、$[c_ac_b,c_j]=2(\delta_{aj}c_b-\delta_{bj}c_a)$ です。$[S,T]=ST-TS$ としました。実際、$a=j\ne b$ なら $c_jc_bc_j=c_b$ と $c_jc_jc_b=-c_b$ の差が $2c_b$、$b=j\ne a$ なら逆符号、全て異なれば二回の交換で差が零です。従って

$$
[B(X),c_j]=\tfrac12\sum_b\omega_{jb}(X)c_b-\tfrac12\sum_a\omega_{aj}(X)c_a
=\sum_b\omega_{jb}(X)c_b.
$$

これは枠の回転の無限小作用です。実際、スピン表現の微分もClifford作用との両立性を満たします。両者の差は全ての $c_a$ と可換であり、$c_1$ と可換することから二つの対角ブロックが等しく、残りの $c_a$ との可換性からそのブロックは四元数の虚単位の行列表現全てと可換です。従ってスカラー行列となり、各半スピン成分で跡零であることから差は零です。

$B$ はスピン表現の無限小作用（反自己共役・各半スピン成分で跡零）であり、Clifford作用と両立します。

位相については [半スピン表現](../DIFF4D2/index.md#prop-diff4d2-half-spin-reps) では $z$、行列式指標では $z^2$ が作用します。$z(t)=\exp(it\theta)$ とすればそれぞれの微分は $i\theta,2i\theta$。従って行列式接続の局所形式 $\alpha$ がスピノル上で作用するときは $\alpha/2$ です。

この半分は局所表示の話であり、大域的な平方根線束の存在を要求しません。

どちらの接続行列も反自己共役で、半スピノル束を保存します。また任意の接ベクトル場 $Y$ について

$$
\nabla_X^A(c(Y)\psi)=c(\nabla_X Y)\psi+c(Y)\nabla_X^A\psi
$$

です。実際、$Y=\sum_j Y^je_j$ と書けば左辺から右辺の最後の項を引いたものは $\sum_j(XY^j)c_j\psi+\sum_j Y^j[B(X),c_j]\psi$ であり、上の交換子の式から $c(\nabla_XY)\psi$ です。

<a id="def-diff4d3-dirac"></a>

<!-- formal-statement-start -->
> **定義（Spinᶜ Dirac作用素）**  
> 上記の行列式線束接続 $A$ が誘導する接続 $\nabla^A$ とClifford作用に対して

$$
D_A:\Gamma(W^+\oplus W^-)\to\Gamma(W^+\oplus W^-),\qquad
D_A\psi=\sum_{a=1}^4 c_a\nabla^A_{e_a}\psi
$$

> と定める。$\Gamma$ は滑らかな切断全体を表す。$D_A$ の $W^+$ から $W^-$ への制限を $D_A^+$、逆向きの制限を $D_A^-$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d3-dirac -->
**定義の確認**。標準平坦トーラス $\mathbb R^4/(2\pi\mathbb Z)^4$ に周期的なスピン構造と自明な行列式線束の自明接続を入れます。標準枠が大域的にあり、全遷移関数を恒等元に取れるため、半スピノル束は各々自明な複素階数2の束です。接続行列は零で、$D_A=\sum_a c_a\partial_a$ です。$u$ を定数の正スピノルとすると $\psi=\sin x^1 u$ は周期的な滑らかな正スピノルで、

$$
D_A^+\psi=\cos x^1 c_1u
$$

は負スピノルです。$c_1^2=-I$ なので $u\ne0$ のとき $\cos x^1\ne0$ の点では零になりません。定数切断なら全ての偏微分が零になり、Dirac方程式を満たします。
<!-- definition-example-end -->

## 2. 最高次の微分と積分

一階作用素で方向微分 $\partial_a$ を $i\xi_a$ に置き換えた行列を主記号と呼びます。全ての非零余接ベクトル $\xi$ でこれが可逆であれば楕円的です。正負のスピノルを交換するため、片方向の主記号についても可逆性を調べます。

<a id="prop-diff4d3-symbol"></a>

<!-- formal-statement-start -->
> **命題（Spinᶜ Dirac作用素の主記号と形式随伴）**  
> 上記の $M,A$ に対して $D_A$ は枠に依存せず、$D_A^\pm$ は一階楕円作用素である。主記号の規約を $\sigma(\partial_a)=i\xi_a$ とすると

$$
\sigma(D_A)=ic(\xi^\sharp).
$$

> ここで $\xi^\sharp$ は計量で対応する接ベクトル。滑らかな切断に対して $D_A$ は形式的自己共役で、正負の制限は次の関係を満たす。

$$
(D_A^+)^*=D_A^-.
$$
<!-- formal-statement-end -->

### 証明の見取り図

枠の回転は直交行列の成分の積を足し合わせると消え、Clifford関係は主記号の平方を正のスカラーにします。随伴については積の微分を体積積分して境界項を消します。

<!-- proof-start -->
### 証明

$e'_a=\sum_b e_b O_{ba}$ と置くと $O$ は直交行列であり、接続は微分方向に関して関数線形です。[Dirac作用素の枠独立性](../../GBG/GBG30/index.md#thm-gbg30-dirac-covariance) と同じ縮約で

$$
\sum_a c(e'_a)\nabla^A_{e'_a}
=\sum_{a,b,d}O_{ba}O_{da}c_b\nabla^A_{e_d}
=\sum_b c_b\nabla^A_{e_b}.
$$

接続は正負を保存し $c_b$ が正負を交換するので制限は記した方向に定まります。零階の接続行列は主記号に入らず、$\sigma= i\sum_a\xi_a c_a$ です。[Clifford関係](../DIFF4D2/index.md#prop-diff4d2-clifford-relations) を使うと

$$
\sigma^2=-\sum_a\xi_a^2c_a^2-\sum_{a<b}\xi_a\xi_b(c_ac_b+c_bc_a)=|\xi|^2I.
$$

従って $\xi\ne0$ なら正から負への主記号の逆は負から正への主記号を $|\xi|^2$ で割ったものです。逆向きも同じです。

Hermitian内積を第一変数で共役線形とします。任意の滑らかな $\phi,\psi$ に対し複素ベクトル場 $V=\sum_a\langle\phi,c_a\psi\rangle e_a$ を作ります。点で接続係数が零となる正規直交枠を選んで発散を計算します。接続の計量保存性とClifford作用との両立性から

$$
\operatorname{div}V
=\sum_a\langle\nabla^A_{e_a}\phi,c_a\psi\rangle
+\sum_a\langle\phi,c_a\nabla^A_{e_a}\psi\rangle.
$$

$c_a^*=-c_a$ なので右辺は $-\langle D_A\phi,\psi\rangle+\langle\phi,D_A\psi\rangle$。閉多様体上で実部・虚部の発散の積分はともに零です。よって $L^2$ 内積に関する形式随伴の等式が従います。$\phi$ を正、$\psi$ を負に取ると最後の主張を得ます。
<!-- proof-end -->

## 3. 曲率を取り出す

[接続Laplacian](../../GA/GA7/index.md#def-ga7-rough-laplacian) と同じ規約で、スピノル上の非負の二階作用素を

$$
(\nabla^A)^*\nabla^A
=-\sum_a(\nabla^A_{e_a}\nabla^A_{e_a}-\nabla^A_{\nabla_{e_a}e_a})
$$

とします。計量保存性と[発散定理](../../VC/VC4/index.md#thm-vc4-gauss-divergence)からその二次形式は $\int_M|\nabla^A\psi|^2$ です。スカラー曲率を $s=2\sum_{i<j}\langle R(e_i,e_j)e_j,e_i\rangle$ とし、虚数値2形式にもClifford作用を複素線形に延長します。

<a id="thm-diff4d3-weitzenbock"></a>

<!-- formal-statement-start -->
> **定理（Spinᶜ Weitzenböck公式）**  
> 上記の滑らかな行列式線束接続 $A$ について、全スピノル束上で

$$
D_A^2=(\nabla^A)^*\nabla^A+\tfrac{s}{4}I+\tfrac12 c(F_A).
$$

> 特に正スピノル束上では

$$
D_A^-D_A^+=(\nabla^A)^*\nabla^A+\tfrac{s}{4}I+\tfrac12 c(F_A^+).
$$

> ここで $F_A^+$ は曲率の自己双対成分である。
<!-- formal-statement-end -->

### 証明の見取り図

一点で正規枠を選び、微分の対角部分と交換子を分けます。交換子に現れるスピン曲率を、添字の一致・一つだけ共有・全て相異なる三場合に分けて縮約します。

<!-- proof-start -->
### 証明

点 $p$ で $\nabla e_a=0$ となる枠を取ります。この点では $[e_i,e_j]=0$ でもあります。Clifford作用との両立性を使って $D_A^2$ を展開します。対角項は $c_i^2=-I$ なので接続Laplacianになります。非対角項は $c_jc_i=-c_ic_j$ でまとめられます。

$$
D_A^2=(\nabla^A)^*\nabla^A+\sum_{i<j}c_ic_j R^W_{ij},
$$

$$
R^W_{ij}=[\nabla^A_{e_i},\nabla^A_{e_j}]-\nabla^A_{[e_i,e_j]}.
$$

$R_{ijab}=\langle R(e_i,e_j)e_a,e_b\rangle$ と置きます。1節で計算したLie環表現の微分は交換子を保つので、接続の曲率（局所的に $dB+B\wedge B$）にも同じ表現が作用します。位相部分はスカラーなので $B$ との交差項は交換子で零、また $\alpha\wedge\alpha=0$ です。従って

$$
R^W_{ij}=\tfrac14\sum_{a,b}R_{ijab}c_ac_b+\tfrac12 F_A(e_i,e_j)I.
$$

第二項の縮約は定義から $\tfrac12 c(F_A)$ です。第一項は末尾二添字の交代性により

$$
T=\tfrac12\sum_{i<j,\ a<b}R_{ijab}c_ic_jc_ac_b
$$

となります。[Levi–Civita曲率の対称性と第一Bianchi恒等式](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) のうち対交換対称性 $R_{ijab}=R_{abij}$ と第一Bianchi恒等式を使います。

まず $(i,j)=(a,b)$ では $c_ic_jc_ic_j=-I$ なので

$$
T_{\rm diag}=-\tfrac12\sum_{i<j}R_{ijij}I
=\tfrac14 sI.
$$

次に二組の添字がちょうど一つを共有すると、対応する二つのClifford積は反交換します。例えば $c_ic_jc_ic_b=c_jc_b$ で、$c_ic_bc_ic_j=c_bc_j=-c_jc_b$。対を交換した係数は等しいため和は零です。

最後に四つの添字が異なる場合、4次元では添字集合は $\{1,2,3,4\}$ です。対の交換は四回の交換に相当して積を保つので、残る項は

$$
(R_{1234}-R_{1324}+R_{1423})c_1c_2c_3c_4.
$$

第一Bianchi恒等式を $R(e_1,e_2)e_3+R(e_2,e_3)e_1+R(e_3,e_1)e_2=0$ と書き $e_4$ との内積を取ると $R_{1234}+R_{2314}+R_{3124}=0$。対交換と交代性で上の係数は零になります。よって $T=sI/4$。全ての点でこの計算ができるので全束上の式が従います。

[自己双対2形式と半スピノル](../DIFF4D2/index.md#prop-diff4d2-dual-action) により $c(F_A^-)$ は正スピノル上で零です。また接続は正負を保ちます。全束上の式を正側へ制限すれば第二式が得られます。
<!-- proof-end -->

ここから正スピノルについて積分恒等式を得ます。[形式随伴の命題](#prop-diff4d3-symbol) と接続Laplacianの部分積分により

$$
\|D_A^+\psi\|_2^2=\|\nabla^A\psi\|_2^2
+\int_M\left(\tfrac{s}{4}|\psi|^2+\tfrac12\langle\psi,c(F_A^+)\psi\rangle\right)dV.
$$

虚数値曲率のClifford作用はHermitianです。実2形式の作用は反自己共役であるため、虚数倍すると自己共役になります。曲率項は正とは限りません。例えば $F_A^+=0$ かつ $s>0$ なら零モードは存在しません。$D_A^+\psi=0$ を代入すると右辺は非負項の和であり、連続な正関数 $s$ の最小値が正なので $\|\psi\|_2^2=0$ が従うからです。$s=0,F_A^+=0$ なら結論は $\nabla^A\psi=0$ までです。

## 4. 解の差を数える

[多様体上のSobolev空間](../../GA/GA2/index.md#def-ga2-sobolev) と同じ有限個の切断座標の方法で、切断と弱い一階微分が二乗可積分な空間を $H^1(W^\pm)$ とします。零階の空間は $L^2(W^\pm)$ です。

一般の楕円作用素の解析をここで使います。閉多様体上の滑らかな係数を持つ一階楕円微分作用素は $H^1$ から $L^2$ への Fredholm 作用素（核・余核が有限次元、像が閉）となり、分布の意味での斉次方程式の解は滑らかです。この一般定理は [GBG30の指数の導入](../../GBG/GBG30/index.md#def-gbg30-index) と同じ外部入力です。[主記号の命題](#prop-diff4d3-symbol) により $D_A^+$ は仮定を満たします。余核は閉じた像の直交補空間であり、形式随伴の弱い核です。楕円正則性によりその元は滑らかなので、実際に $D_A^-$ の核になります。

<a id="def-diff4d3-index"></a>

<!-- formal-statement-start -->
> **定義（Spinᶜ Dirac作用素の複素指数）**  
> 閉向き付きRiemann 4多様体上のSpinᶜ構造と滑らかな行列式線束接続 $A$ に対し、

$$
\operatorname{ind}_{\mathbb C}D_A^+
=\dim_{\mathbb C}\ker D_A^+-\dim_{\mathbb C}\ker D_A^-
$$

> と定める。核は滑らかな切断の解空間としてよい。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d3-index -->
**定義の確認**。1節の周期的な平坦4トーラスでは $s=0,F_A=0$。 [Weitzenböck公式](#thm-diff4d3-weitzenbock) を正負双方に適用すると、零モードは平行です。自明接続で平行とは全偏微分が零という意味なので連結性から定数です。逆に全ての定数切断は方程式の解です。正負とも複素階数2のため、核次元はそれぞれ2、指数は $2-2=0$ です。
<!-- definition-example-end -->

$\sigma(M)$ を[符号数](../../TOP4D/TOP4D1/index.md#def-top4d1-signature) とし、$c_1(L)^2[M]$ は第一Chern類の外積平方を基本類に評価した整数とします。

<a id="thm-diff4d3-index"></a>

<!-- formal-statement-start -->
> **定理（4次元Spinᶜ Dirac指数公式）**  
> 閉向き付きRiemann 4多様体 $M$ とSpinᶜ構造の行列式線束 $L$ の任意の滑らかなユニタリ接続 $A$ に対し、

$$
\operatorname{ind}_{\mathbb C}D_A^+
=\frac{c_1(L)^2[M]-\sigma(M)}8.
$$
<!-- formal-statement-end -->

### 導出の見取り図

Atiyah–Singer指数定理のSpinᶜ版とHirzebruch符号数定理を入力し、次数4だけを抽出します。行列式線束の係数が指数の分母8に反映します。

<!-- proof-start -->
### 証明（指数定理からの導出）

符号の確認として、前講のClifford行列表現では $c_1c_2=\operatorname{diag}(J_1,-J_1)$、$c_3c_4=\operatorname{diag}(J_1,J_1)$、$J_1^2=-I$ です。従って複素体積作用素 $-c_1c_2c_3c_4$ は $\operatorname{diag}(I,-I)$ となり、指数の正負の順序は $W^+,W^-$ と一致します。

Atiyah–Singer指数定理のSpinᶜ版を外部定理として用います（[Morgan, The Seiberg–Witten Equations and Applications to the Topology of Smooth Four-Manifolds, 1996, 第3章](https://www.jstor.org/stable/j.ctt7ztfpc)）。上の仮定のもとで

$$
\operatorname{ind}_{\mathbb C}D_A^+
=\langle \widehat A(TM)e^{c_1(L)/2},[M]\rangle
$$

です。これは一般の指数定理からの引用であり、ここでその一般証明は行いません。[スピンDirac型指数定理](../../GBG/GBG30/index.md#thm-gbg30-index-bridge) では別の捩り束のChern指標が掛かっていましたが、今回はSpinᶜ構造の行列式線束そのものが半分の係数で現れます。

$c=c_1(L)$ と略記します。$\widehat A(TM)=1-p_1(TM)/24$ （次数4まで）であり、$e^{c/2}=1+c/2+c^2/8$ （次数4まで）です。$c$ は次数2、$p_1$ は次数4なので、両者の積の次数4の成分は

$$
[\widehat A(TM)e^{c/2}]_4=\tfrac18c^2-\tfrac1{24}p_1(TM).
$$

Hirzebruch符号数定理の4次元の場合を外部入力とします。閉向き付き滑らかな4多様体について $p_1(TM)[M]=3\sigma(M)$ です。この式を代入すれば

$$
\operatorname{ind}_{\mathbb C}D_A^+=\tfrac18c^2[M]-\tfrac3{24}\sigma(M)
=\tfrac18(c^2[M]-\sigma(M)).
$$

指数は複素次元差なので整数です。対応する実線形作用素の指数はこの2倍です。
<!-- proof-end -->

**例：K3曲面。** [TOP4D3のK3の交叉形式とスピン条件](../../TOP4D/TOP4D3/index.md#thm-top4d3-spin-even) の具体例では正方向3、負方向19で $\sigma=3-19=-16$、スピン構造を持ちます。スピン構造から自明な行列式線束を持つSpinᶜ構造を作ると $c=0$ です。[指数公式](#thm-diff4d3-index) から指数は $(0-(-16))/8=2$。任意の滑らかな行列式接続について $\dim_{\mathbb C}\ker D_A^+=2+\dim_{\mathbb C}\ker D_A^-\ge2$ です。特定の計量の核次元をそれぞれ決めたわけではありません。

**例：複素射影平面。** 複素向きで交叉形式は $(1)$ なので $\sigma=1$ です。整数生成元 $h$ の平方は $h^2[M]=1$。前講の[持ち上げ条件](../DIFF4D2/index.md#thm-diff4d2-lift-obstruction) によって $c=(2m+1)h$（$m$ は任意の整数）の行列式線束が許されます。指数は

$$
\frac{(2m+1)^2-1}{8}=\frac{m(m+1)}2
$$

であり、連続する二整数の積は偶数なので整数です。

## 5. 演習と詳細解答

<a id="ex-diff4d3-a1"></a>

### DIFF4D3-A1 半分の接続
- Level: A

行列式接続を $A+2i\,df$ に変える。スピノル接続とDirac作用素の差を求めよ。ただし $f$ は滑らかな実関数。

<!-- solution-start -->
**詳細解答**。[Spinᶜ Dirac作用素](#def-diff4d3-dirac) の接続では行列式の変化の半分がスカラーとして作用します。従って差は $i\,df(X)\psi$。Dirac作用素の差は $\sum_a i\,df(e_a)c_a\psi=ic((df)^\sharp)\psi$ です。正から負への制限もこの式で与えられます。
<!-- solution-end -->

<a id="ex-diff4d3-a2"></a>

### DIFF4D3-A2 主記号の逆
- Level: A

正規直交枠で $\xi=(1,2,0,0)$ とする。全主記号の二乗と逆を求めよ。

<!-- solution-start -->
**詳細解答**。[主記号の命題](#prop-diff4d3-symbol) から $\sigma=i(c_1+2c_2)$。二乗は $-(c_1^2+2(c_1c_2+c_2c_1)+4c_2^2)=5I$。従って逆は $i(c_1+2c_2)/5$。各正負成分でも合成は5倍の恒等写像なので片方向の逆が得られます。
<!-- solution-end -->

<a id="ex-diff4d3-a3"></a>

### DIFF4D3-A3 正の曲率
- Level: A

断面曲率が定数 $K=2$ の4次元計量で $F_A=0$ とする。Weitzenböck公式の零階項を求めよ。

<!-- solution-start -->
**詳細解答**。異なる二方向の組は $\binom42=6$ 組です。$s=2\cdot6\cdot2=24$。行列式曲率項は零なので [Weitzenböck公式](#thm-diff4d3-weitzenbock) の零階項は $24I/4=6I$。閉多様体の仮定の下で非零零モードは存在しません。
<!-- solution-end -->

<a id="ex-diff4d3-a4"></a>

### DIFF4D3-A4 指数と実次元
- Level: A

$c_1(L)^2[M]=9,\ \sigma(M)=1$ のとき複素指数と実指数を求めよ。

<!-- solution-start -->
**詳細解答**。[指数公式](#thm-diff4d3-index) に代入すると $(9-1)/8=1$。複素線形作用素の核と余核は複素ベクトル空間で、複素基底 $v_1,\ldots,v_d$ から実基底 $v_1,iv_1,\ldots,v_d,iv_d$ が得られるため、実指数は2です。
<!-- solution-end -->

<a id="ex-diff4d3-b1"></a>

### DIFF4D3-B1 スピン曲率の縮約
- Level: B

$R_{1213}=R_{1312}=q$ の二項が $T$ に与える寄与を計算せよ。また $R_{1212}=-K$ の対角項の寄与を求めよ。

<!-- solution-start -->
**詳細解答**。[Weitzenböck公式の証明](#thm-diff4d3-weitzenbock) の $T=\tfrac12\sum_{i<j,a<b}R_{ijab}c_ic_jc_ac_b$ を使います。前二項は $q(c_1c_2c_1c_3+c_1c_3c_1c_2)/2=q(c_2c_3+c_3c_2)/2=0$。対角項は $-Kc_1c_2c_1c_2/2=KI/2$。スカラー曲率にはこの断面から $2K$ が寄与するため $s/4$ と一致します。
<!-- solution-end -->

<a id="ex-diff4d3-b2"></a>

### DIFF4D3-B2 曲率の下界と消滅
- Level: B

$s\ge8$ かつ $c(F_A^+)$ の各点での最小固有値が $-2$ 以上であるとする。正零モードがないことを示せ。

<!-- solution-start -->
**詳細解答**。[Weitzenböck公式](#thm-diff4d3-weitzenbock) の積分形では $\langle\psi,c(F_A^+)\psi\rangle\ge-2|\psi|^2$ です。$s/4\ge2$ なので零階部分は $(2-1)|\psi|^2$ 以上。従って $\|D_A^+\psi\|_2^2\ge\|\nabla^A\psi\|_2^2+\|\psi\|_2^2$。左辺が零なら $\|\psi\|_2^2=0$、滑らかさから $\psi=0$ です。
<!-- solution-end -->

<a id="ex-diff4d3-b3"></a>

### DIFF4D3-B3 捩りと指数の増分
- Level: B

Spinᶜ構造を複素線束 $E$ で捩ると行列式が $L\otimes E^2$ になる。$e=c_1(E)$ として指数の増分を求め、$\mathbb{CP}^2$ で $c=h,e=h$ の場合を計算せよ。

<!-- solution-start -->
**詳細解答**。行列式指標が二乗であることは [半スピン表現](../DIFF4D2/index.md#prop-diff4d2-half-spin-reps) から従います。第一Chern類は $c+2e$。 [指数公式](#thm-diff4d3-index) で符号数が相殺され、増分は $((c+2e)^2-c^2)[M]/8=(ce+e^2)[M]/2$。次数2同士は交換可能なので交差項は $4ce$ です。射影平面では $(ce+e^2)[M]=2$ だから増分1。元の指数 $(1-1)/8=0$、新しい指数 $(9-1)/8=1$ です。
<!-- solution-end -->

<a id="ex-diff4d3-c1"></a>

### DIFF4D3-C1 指数による計量の障害
- Level: C

K3のスピン構造から作る自明な行列式線束のSpinᶜ構造について、正スカラー曲率を全点で持つ計量が存在しないことを示せ。平坦トーラスで同じ議論が成立するかも答えよ。

<!-- solution-start -->
**詳細解答**。K3の交叉形式は4節の通り $\sigma=-16$ です。自明な行列式線束では $c=0$ かつ平坦なユニタリ接続を選べるので $F_A=0$。任意の計量について [指数公式](#thm-diff4d3-index) は指数2を与え、正核の複素次元は少なくとも2です。他方、正スカラー曲率の計量を仮定します。[Spinᶜ Weitzenböck公式](#thm-diff4d3-weitzenbock) により $\|D_A^+\psi\|_2^2\ge(\min s)/4\,\|\psi\|_2^2$。閉多様体で $\min s>0$ なので正核は零となり矛盾します。平坦トーラスでは指数0で、指数の不等式は正核の存在を強制しません。実際平坦計量では $s=0$ で消滅評価の厳密な正の下界が失われ、両核に定数切断が存在します。従ってここで用いた指数だけによる障害は同じ形では成立しません。
<!-- solution-end -->

## 6. 次の問い

Dirac方程式には接続が入り、接続を変えると作用素も変わります。次講では接続全体を完備な関数空間として扱い、ゲージ変換で同じ接続を表してしまう自由度を分離します。
