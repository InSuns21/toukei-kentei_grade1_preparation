# DIFF4D12 SW Weitzenböck評価・スピノル上界・曲率評価

前講の[Seiberg–Witten方程式](../DIFF4D11/index.md#def-diff4d11-equations) は接続とスピノルを同時に決める非線形方程式です。接続も未知量なのに、解の大きさを計量だけから制御できるでしょうか。正から負へ写すDirac作用素と負から正へ写すDirac作用素を合成すると、曲率方程式が正符号の三次項を作ります。この符号を使って解の一様上界と曲率の積分上界を得ます。

$M$ は連結・閉・向き付き滑らかな4次元Riemann多様体です。[Spinᶜ構造](../DIFF4D2/index.md#def-diff4d2-spinc-structure) と計量を固定し、$L$ を[行列式線束](../DIFF4D2/index.md#def-diff4d2-det-line)、$A$ をその滑らかなユニタリ接続、$\psi$ を[正半スピノル束](../DIFF4D2/index.md#def-diff4d2-spinor-bundles) $W^+$ の滑らかな切断とします。

$s$ はスカラー曲率、$dV$ はRiemann体積要素です。以下は非摂動SW方程式の解についての議論です。点ごとのノルムを $|\cdot|$、その二乗の積分の平方根で定まるノルムを $\|\cdot\|_2$ と表します。例えば

$$
\|\psi\|_2^2=\int_M|\psi|^2\,dV
$$

です。

## 1. スピノルのノルムを微分する

スピノルは束の切断なのでそのまま最大値を取るのではなく、非負の実関数 $u=|\psi|^2$ を使います。関数に対するLaplacianを

$$
\Delta=d^*d=-\operatorname{div}\operatorname{grad}
$$

とします。$d$ は外微分、$d^*$ は計量と体積要素で定まる $L^2$ 形式随伴です。[既習のLaplacian](../../GEO/GEO12/index.md#def-geo12-div-laplacian) は $\Delta_g=\operatorname{div}\operatorname{grad}$ の規約なので、本講の $\Delta$ はその負です。

ユークリッド座標では $\partial_j=\partial/\partial x_j$ として

$$
\Delta=-\sum_{j=1}^4\partial_j^2
$$

です。この規約では極大点で $\Delta u\ge0$ になります。

[Spinᶜ Dirac作用素](../DIFF4D3/index.md#def-diff4d3-dirac) の構成で行列式線束接続 $A$ から誘導したスピノル接続を $\nabla^A$ とし、$\nabla^A_{e_j}\psi$ は局所正規直交接枠 $e_j$ の方向の共変微分とします。ノルムは

$$
|\nabla^A\psi|^2=\sum_{j=1}^4|\nabla^A_{e_j}\psi|^2
$$

です。接続Laplacian $(\nabla^A)^*\nabla^A$ は切断に作用する二階作用素で、関数に作用する $\Delta$ とは区別します。

<a id="prop-diff4d12-scalar-identity"></a>

<!-- formal-statement-start -->
> **命題（SWスピノルのスカラー恒等式）**  
> 上の閉4次元多様体上の非摂動SW方程式の滑らかな解 $(A,\psi)$ について、$u=|\psi|^2$ と置くと

$$
\tfrac12\Delta u+|\nabla^A\psi|^2
+\tfrac14 su+\tfrac14 u^2=0
$$

> が各点で成立する。
<!-- formal-statement-end -->

### 証明の見取り図

[Spinᶜ Weitzenböck公式](../DIFF4D3/index.md#thm-diff4d3-weitzenbock) の曲率項を二次写像で置き換えると、スピノル自身に比例する正の項になります。さらに接続LaplacianとノルムのLaplacianの関係を、積の微分から導きます。

<!-- proof-start -->
### 証明

[Spinᶜ Dirac作用素](../DIFF4D3/index.md#def-diff4d3-dirac) の定義では $D_A^+$ は正から負へ、$D_A^-$ は負から正へ写します。Dirac方程式に $D_A^-$ を作用させ、[Spinᶜ Weitzenböck公式](../DIFF4D3/index.md#thm-diff4d3-weitzenbock) の正スピノル束上の式を適用します。$c_+$ は[前講のClifford作用の正側への制限](../DIFF4D11/index.md#def-diff4d11-quadratic) です。

$$
0=D_A^-D_A^+\psi
=(\nabla^A)^*\nabla^A\psi
+\tfrac14s\psi+\tfrac12 c_+(F_A^+)\psi.
$$

曲率方程式は $F_A^+=q(\psi)$ です。[二次写像の固有値とノルム](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) によって $c_+(q(\psi))\psi=u\psi/2$。従って

$$
0=(\nabla^A)^*\nabla^A\psi
+\tfrac14(s+u)\psi.
$$

内積の実部をスピノル自身と取ると零階の項は $(su+u^2)/4$ です。微分の項を計算します。点 $p$ でLevi–Civita接続の係数が零となる正規直交枠 $e_j$ を選びます。スピノル接続が内積を保つので

$$
e_j u=2\operatorname{Re}\langle\psi,\nabla^A_{e_j}\psi\rangle.
$$

さらに微分すると点 $p$ で

$$
e_je_ju=2|\nabla^A_{e_j}\psi|^2
+2\operatorname{Re}\langle\psi,\nabla^A_{e_j}\nabla^A_{e_j}\psi\rangle.
$$

ここで $e_j u=du(e_j)$ は関数の方向微分で、$e_je_ju=e_j(e_j u)$ です。一般の正規直交枠では Levi–Civita 接続を $\nabla^{LC}$ と書くと、

$$
\Delta u=-\sum_j\{e_je_ju-(\nabla^{LC}_{e_j}e_j)u\},
$$

$$
(\nabla^A)^*\nabla^A\psi
=-\sum_j\{\nabla^A_{e_j}\nabla^A_{e_j}\psi
-\nabla^A_{\nabla^{LC}_{e_j}e_j}\psi\}.
$$

選んだ点 $p$ では $\nabla^{LC}_{e_j}e_j=0$ なので、両式とも補正項が消えます。先ほどの二階微分の式を $j=1,\ldots,4$ について負の半分ずつ足すと

$$
\operatorname{Re}\langle\psi,(\nabla^A)^*\nabla^A\psi\rangle
=\tfrac12\Delta u+|\nabla^A\psi|^2.
$$

任意の点で同じ計算ができるため、内積を取った方程式へ代入すれば結論を得ます。
<!-- proof-end -->

特に四次項 $u^2=|\psi|^4$ の係数は正です。これは前講の曲率方程式の規格化とWeitzenböck公式の係数 $1/2$ の積から生まれます。

## 2. 最大値を取る点で評価する

$s_-(x)=\max(0,-s(x))$ と書きます。閉多様体では連続な $u,s_-$ は最大値を持ちます。$s_-$ の最大値を $S$ とします。

<a id="thm-diff4d12-spinor-bound"></a>

<!-- formal-statement-start -->
> **定理（SWスピノルの一様上界）**  
> 閉4次元Riemann多様体上の固定Spinᶜ構造に対し、非摂動SW方程式の任意の滑らかな解は

$$
\sup_M|\psi|^2\le S,\qquad S=\max_M s_-.
$$

> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

最大点ではLaplacianの符号が決まり、接続による微分項も非負です。残る二つの項の和は正になれません。

<!-- proof-start -->
### 証明

$u$ が最大となる点 $p$ を選びます。$u(p)=0$ なら非負性から $u\equiv0$ です。

$u(p)>0$ の場合、境界がないため $p$ は内点です。正規座標で各座標方向に制限した一変数関数は局所最大なので二階微分は零以下です。負の和を取れば $\Delta u(p)\ge0$ です。

[スカラー恒等式](#prop-diff4d12-scalar-identity) を $p$ に適用すると

$$
0\ge \tfrac14 s(p)u(p)+\tfrac14u(p)^2.
$$

$4/u(p)>0$ を掛けて $u(p)\le-s(p)\le S$ を得ます。最大点の選び方により全ての点で $u\le S$ です。
<!-- proof-end -->

例えば $s\ge-12$ なら $|\psi|\le\sqrt{12}$ です。$s\ge0$ の場合は $S=0$ なので全ての解が零スピノルを持ちます。これは非摂動方程式に対する結論であり、零スピノルの解の存在そのものや摂動した方程式の解の存在を保証しません。

## 3. 積分して計量への依存を精密化する

一様上界にはスカラー曲率の最も負の点だけが現れました。積分評価では負の部分がどれだけ広がっているかも反映できます。

<a id="prop-diff4d12-integral-bound"></a>

<!-- formal-statement-start -->
> **命題（SWスピノルの積分評価）**  
> 上の滑らかな解について

$$
4\|\nabla^A\psi\|_2^2+\int_M u^2\,dV
=-\int_M su\,dV,
$$

$$
\int_M u^2\,dV\le\int_M s_-^2\,dV.
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

閉多様体上ではLaplacianの積分が消えます。スカラー曲率の負の部分との積を[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)で評価します。

<!-- proof-start -->
### 証明

[発散定理](../../GA/GA1/index.md#thm-ga1-divergence) を $\operatorname{grad}u$ に適用します。$M$ は閉多様体で境界が空なので、

$$
\int_M\Delta u\,dV
=-\int_M\operatorname{div}(\operatorname{grad}u)\,dV=0.
$$

[スカラー恒等式](#prop-diff4d12-scalar-identity) の4倍を積分すれば第一式です。

$-s(x)\le s_-(x)$ で $u\ge0$ なので

$$
\int_M u^2\,dV
\le-\int_M su\,dV
\le\int_M s_-u\,dV.
$$

$u,s_-$ はコンパクトな $M$ 上の連続実関数なので二乗可積分です。実関数の $L^2$ 内積 $\langle v,w\rangle_{L^2}=\int_M vw\,dV$ に [Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) を適用すると右辺は

$$
\left(\int_M s_-^2\,dV\right)^{1/2}
\left(\int_M u^2\,dV\right)^{1/2}
$$

以下です。$\int_M u^2=0$ なら結論は自明です。正の場合はその平方根で割り、非負の両辺を二乗すれば第二式です。
<!-- proof-end -->

この評価はスピノルの共変微分も制御します。実際、$v=\|u\|_2$、$w=\|s_-\|_2$ と置くと第一式から

$$
4\|\nabla^A\psi\|_2^2\le wv-v^2
=\tfrac14 w^2-(v-w/2)^2\le\tfrac14w^2.
$$

従って $\|\nabla^A\psi\|_2^2\le\|s_-\|_2^2/16$ です。これは共変微分の評価で、局所座標での接続1形式そのものの評価とは異なります。

## 4. 全曲率を制御する

曲率方程式が指定するのは自己双対成分のみです。しかし固定線束の第一Chern類から、自己双対・反自己双対成分のノルムの差が決まります。

$F_A=i f$ と書き、$f$ は実2形式とします。$F_A^\pm=i f^\pm$ と表されます。[低次Chern形式の跡表示](../../GBG/GBG23/index.md#prop-gbg23-low-chern) を階数1に適用すると $\operatorname{tr} F_A=F_A$ なので、第一Chern形式は

$$
\frac{iF_A}{2\pi}=-\frac{f}{2\pi}
$$

です。[Chern形式の閉性・接続非依存性](../../GBG/GBG23/index.md#thm-gbg23-classes) に従って、これを第一Chern類 $c_1(L)$ の実係数の代表として用います。

$C=c_1(L)^2[M]$ とし、基本類 $[M]$ へのコホモロジー積の評価を表します。

<a id="prop-diff4d12-curvature-bound"></a>

<!-- formal-statement-start -->
> **命題（SW曲率のL²評価）**  
> 上の非摂動SW方程式の解の行列式接続は

$$
\|F_A^+\|_2^2=\tfrac18\int_M|\psi|^4\,dV
\le\tfrac18\|s_-\|_2^2,
$$

$$
\|F_A\|_2^2
=2\|F_A^+\|_2^2-4\pi^2 C
\le\tfrac14\|s_-\|_2^2-4\pi^2 C
$$

> を満たす。ここで $C=c_1(L)^2[M]$ とする。
<!-- formal-statement-end -->

### 証明の見取り図

自己双対部分は[SW二次写像の固有値とノルム](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) で評価します。全曲率については正負の成分の直交性からノルムの二乗和を取り、第一Chern類の平方でノルムの差を取り、その二式を組み合わせます。

<!-- proof-start -->
### 証明

曲率方程式 $F_A^+=q(\psi)$ を代入します。[SW二次写像の固有値とノルム](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) から点ごとに $|F_A^+|^2=|\psi|^4/8$。積分して[スピノルの積分評価](#prop-diff4d12-integral-bound) を適用すれば第一式です。

[自己双対・反自己双対形式の外積](../DIFF4D1/index.md#prop-diff4d1-wedge-sign) により $f^+\wedge f^-=0$ であり、

$$
f\wedge f=(|f^+|^2-|f^-|^2)dV.
$$

Chern類の代表 $-f/(2\pi)$ の外積平方は $f\wedge f/(4\pi^2)$ です。基本類への評価はこの4形式の積分であり、虚数値形式のノルムは実形式のノルムで測るので

$$
4\pi^2 C=\int_M f\wedge f
=\|F_A^+\|_2^2-\|F_A^-\|_2^2.
$$

[自己双対成分と反自己双対成分への分解](../DIFF4D1/index.md#prop-diff4d1-splitting) から $\|F_A\|_2^2=\|F_A^+\|_2^2+\|F_A^-\|_2^2$。差の式で後者を消去すると

$$
\|F_A\|_2^2=2\|F_A^+\|_2^2-4\pi^2 C.
$$

第一式の上界を代入すれば結論です。
<!-- proof-end -->

右辺が負なら非負の左辺と両立せず、解は存在しません。さらに差の式から $4\pi^2C\le\|F_A^+\|_2^2$ なので $C>0$ の場合には

$$
32\pi^2 C\le\int_M s_-^2\,dV
$$

という必要条件を得ます。例えば $s\ge0$ で $C>0$ の場合は解が存在しません。$C=0$ で $s\ge0$ の場合は解があれば全曲率が零になりますが、平坦接続を持つかどうかは線束の位相も確認する必要があります。

## 5. 演習と詳細解答

<a id="ex-diff4d12-a1"></a>

### DIFF4D12-A1 最大値
- Level: A

閉4多様体上の非摂動SW解について $s\ge-9$ とする。$|\psi|$ と $|F_A^+|$ の点ごとの上界を求めよ。

<!-- solution-start -->
**詳細解答**。[一様上界](#thm-diff4d12-spinor-bound) より $u\le9$。よって $|\psi|\le3$。[SW二次写像の固有値とノルム](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) により

$$
|F_A^+|^2=\frac{u^2}{8}\le\frac{81}{8}
$$

なので $|F_A^+|\le9/(2\sqrt2)$ です。
<!-- solution-end -->

<a id="ex-diff4d12-a2"></a>

### DIFF4D12-A2 平坦計量
- Level: A

平坦4トーラス上の非摂動SW解の行列式線束が自明であるとする。スピノルと全曲率を求めよ。

<!-- solution-start -->
**詳細解答**。$s=0$ なので [一様上界](#thm-diff4d12-spinor-bound) により $u=0$。曲率方程式から $F_A^+=0$ です。自明線束なので $C=0$。 [曲率の評価](#prop-diff4d12-curvature-bound) の等式から $\|F_A\|_2^2=0$ であり、滑らかさより全点で $F_A=0$。接続そのものが唯一とは限りません。
<!-- solution-end -->

<a id="ex-diff4d12-a3"></a>

### DIFF4D12-A3 積分評価
- Level: A

$\int_M s_-^2\,dV=80$ のとき $\int_M|\psi|^4dV$ と $\|F_A^+\|_2^2$ の上界を求めよ。

<!-- solution-start -->
**詳細解答**。[積分評価](#prop-diff4d12-integral-bound) から $\int_M|\psi|^4dV\le80$。 [曲率の評価](#prop-diff4d12-curvature-bound) の第一式から $\|F_A^+\|_2^2\le80/8=10$ です。
<!-- solution-end -->

<a id="ex-diff4d12-a4"></a>

### DIFF4D12-A4 Laplacianの符号
- Level: A

Euclid座標で $u(x)=5-\sum_{j=1}^4x_j^2$ とする。原点で $\Delta u$ を求めよ。

<!-- solution-start -->
**詳細解答**。$x_j$ 以外の座標を固定して微分すると $\partial_j u=-2x_j$、$\partial_j^2u=-2$ です。ここで $\Delta=-\sum_{j=1}^4\partial_j^2$ なので原点では $-4(-2)=8>0$。極大点での符号は非負です。
<!-- solution-end -->

<a id="ex-diff4d12-b1"></a>

### DIFF4D12-B1 負曲率の定数ノルム
- Level: B

$s=-8$、$u=8$ が全点で成立する非摂動SW解を仮定する。$\nabla^A\psi$ と $|F_A^+|^2$ を求めよ。この計算だけで解の存在が分かるか。

<!-- solution-start -->
**詳細解答**。$u$ は定数なので $\Delta u=0$。[スカラー恒等式](#prop-diff4d12-scalar-identity) の零階の和は $((-8)8+8^2)/4=0$。従って $|\nabla^A\psi|^2=0$ です。[SW二次写像の固有値とノルム](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) から $|F_A^+|^2=8^2/8=8$。これは既に解が存在すると仮定した必要条件であり、指定したスカラー曲率だけから平行スピノルと曲率方程式を同時に実現できるとは限りません。
<!-- solution-end -->

<a id="ex-diff4d12-b2"></a>

### DIFF4D12-B2 曲率分解の符号
- Level: B

非摂動SW解について $C=-2$、$\|F_A^+\|_2^2=3$ とする。$\|F_A^-\|_2^2$ と $\|F_A\|_2^2$ を求めよ。

<!-- solution-start -->
**詳細解答**。[曲率の評価](#prop-diff4d12-curvature-bound) の導出にある差の式は $3-\|F_A^-\|_2^2=4\pi^2(-2)=-8\pi^2$。従って $\|F_A^-\|_2^2=3+8\pi^2$。[自己双対成分と反自己双対成分への分解](../DIFF4D1/index.md#prop-diff4d1-splitting) の命題で示した正負の成分の直交性により $\|F_A\|_2^2=6+8\pi^2$ です。虚数値曲率をそのまま外積平方したときの負号をノルムと混同してはいけません。
<!-- solution-end -->

<a id="ex-diff4d12-b3"></a>

### DIFF4D12-B3 積分評価の等号
- Level: B

非摂動SW解について $\int_Mu^2\,dV=\int_Ms_-^2\,dV>0$ が成り立つとする。$\nabla^A\psi=0$ と $u=s_-$ を示せ。

<!-- solution-start -->
**詳細解答**。[積分評価](#prop-diff4d12-integral-bound) の証明で

$$
\int_Mu^2\le -\int_Msu\le\int_Ms_-u
\le\|s_-\|_2\|u\|_2=\int_Mu^2
$$

となるため全て等号です。第一の不等号が等号です。[SWスピノルの積分評価](#prop-diff4d12-integral-bound) にある第一式から $\|\nabla^A\psi\|_2^2=0$。滑らかなので共変微分は全点で零です。また $\|u\|_2=\|s_-\|_2$ で内積もその二乗に等しいので

$$
\int_M(u-s_-)^2\,dV
=\|u\|_2^2+\|s_-\|_2^2-2\int_Mus_-=0.
$$

両者は連続なので $u=s_-$ が全点で成立します。
<!-- solution-end -->

<a id="ex-diff4d12-c1"></a>

### DIFF4D12-C1 計量と位相の必要条件
- Level: C

閉4多様体の固定Spinᶜ構造に対して $C=1$ とし、ある計量について $s\ge-4$、体積が $\pi^2$ であるとする。非摂動SW解が存在しないことを示せ。

<!-- solution-start -->
**詳細解答**。$s_-\le4$ なので $\|s_-\|_2^2\le16\pi^2$。[曲率の評価](#prop-diff4d12-curvature-bound) により自己双対曲率のノルムの二乗は $2\pi^2$ 以下です。一方、第一Chern類の差の式に $C=1$ を代入すると

$$
4\pi^2=\|F_A^+\|_2^2-\|F_A^-\|_2^2
\le\|F_A^+\|_2^2\le2\pi^2.
$$

これは矛盾です。従ってその計量で非摂動解はありません。逆に必要な曲率積分下界を満たしても解の存在は保証されません。また計量を変えた場合や摂動した場合の不変量の議論はこの評価だけでは決まりません。
<!-- solution-end -->

## 6. 次の問い

解の大きさを制御できました。次講では解の近傍の方程式を線形化し、ゲージ方向を除いた変形の自由度を指数から求めます。
