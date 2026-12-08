# RFL2 逆計量・体積要素・接続の変分

## 1. 計量が動くと何が動くか

[非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) は計量の時間微分を指定します。しかし、曲率を計算するには逆計量や接続が必要です。計量の変化だけからそれらの変化を求めましょう。まず Ricci フローに限らない計量族を扱い、最後に方程式を代入します。

固定した境界なしの滑らかな多様体 $M$ 上の滑らかな [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) の族を $g(t)$ とします。次元は $n\ge2$、時間は開区間 $I$ に属します。初期時刻を端点とする解では、滑らかに端点まで延びる量の時間微分は片側微分として読みます。

局所座標 $x^1,\ldots,x^n$ は時間に依存しないものとします。点と座標ベクトルを固定して時間微分します。[Einstein の総和規約と自由添字・ダミー添字](../../VC/VC7/index.md#def-vc7-einstein) の記法を、ここでは上下の添字に用います。添字の範囲は三次元に限定せず $1$ から $n$ とし、一つの項で同じ添字が上下に一度ずつ現れれば和を取ります。

座標ベクトルを $e_i=\partial/\partial x^i$、計量の成分を $g_{ij}(t,x)=g(t)_x(e_i,e_j)$ と書きます。任意の接ベクトル $v=v^ie_i$ に対し、双線形性により

$$
g(t)_x(v,v)=g_{ij}(t,x)v^iv^j.
$$

したがって計量の対称性と正定値性は、座標基底での実対称行列 $(g_{ij})$ の対称性と正定値性に対応します。$g^{ij}$ はその逆行列の成分です。$\delta_i^j$ は $i=j$ なら1、それ以外なら0となる [Kronecker のデルタ](../../VC/VC7/index.md#def-vc7-delta) です。$\delta_{ij}$ も同じ数値を表し、Euclid 座標の単位行列の成分として用います。

$\partial_t=\partial/\partial t$ は空間座標 $x$ を固定した時間微分、$\partial_i=\partial/\partial x^i$ は時刻を固定した空間微分です。時間だけの関数 $a(t)$ では $a'(t)=da/dt=\partial_t a$ と書けます。

この族の瞬間的な変化率を計算の出発点にします。例えば $g(t)=(1+t)g_0$ なら、$t>-1$ で正定値性を保ち、変化率は $g_0$ です。

<a id="def-rfl2-metric-variation"></a>

<!-- formal-statement-start -->
> **定義（計量の変分）**
>
> 滑らかな Riemann 計量族 $g(t)$ の時間微分を計量の変分 $h(t)$ とする。固定した座標において

$$
h_{ij}=\partial_t g_{ij}.
$$

> これは各時刻で対称な2共変テンソル場である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl2-metric-variation -->
**定義の確認**：$\mathbb R^2$ で $g(t)=\operatorname{diag}(1+t,2-t)$ を座標成分とする計量族を考えます。$-1<t<2$ なら任意の非零ベクトル $v$ に対し

$$
g(t)(v,v)=(1+t)(v^1)^2+(2-t)(v^2)^2>0.
$$

成分は滑らかで対称です。固定座標で微分すると $h_{11}=1,\ h_{22}=-1,\ h_{12}=h_{21}=0$。一般に、時間に依存しない別の座標 $y^\alpha$ で $J^i{}_\alpha=\partial x^i/\partial y^\alpha$ とおけば、座標基底の変換と双線形性により

$$
\widetilde g_{\alpha\beta}=J^i{}_\alpha J^j{}_\beta g_{ij},
\qquad
\widetilde h_{\alpha\beta}
=J^i{}_\alpha J^j{}_\beta h_{ij}.
$$

二式目は $\partial_t J^i{}_\alpha=0$ として一式目を時間微分した結果です。よって変分は座標の選び方によらない2共変テンソル場となります。また $g_{ij}=g_{ji}$ の微分から $h_{ij}=h_{ji}$、滑らかな計量族の微分から $h$ の滑らかさも従います。$h$ 自体が正定値である必要はありません。
<!-- definition-example-end -->

## 2. 逆計量の変化

一次元の正の数 $a(t)$ の逆数を微分すると $-a'/a^2$ です。行列では左右の逆行列を区別しなければなりません。逆計量を微分するために、逆行列を掛けると恒等行列になることを利用します。

<a id="prop-rfl2-inverse-variation"></a>

<!-- formal-statement-start -->
> **命題（Riemann 逆計量の時間微分）**
>
> 滑らかな Riemann 計量族 $g(t)$ の変分を $h=\partial_t g$ とする。逆計量の時間微分は

$$
\partial_t g^{ij}=-g^{ia}g^{jb}h_{ab}
$$

> である。
<!-- formal-statement-end -->

核心は積の微分で生じる二項のうち、一方を移項して逆行列を掛けることです。計量が正定値なので逆行列は全時刻で存在します。

<!-- proof-start -->
### 証明

$g^{ia}g_{aj}=\delta^i_j$ を時間微分します。

$$
(\partial_t g^{ia})g_{aj}+g^{ia}h_{aj}=0.
$$

両辺に $g^{jk}$ を掛けて $j$ を縮約すると、

$$
(\partial_t g^{ia})\delta_a^k
=-g^{ia}h_{aj}g^{jk}.
$$

逆行列は対称なので右辺の $g^{jk}=g^{kj}$ と書けます。和を取る添字を先に $b$ に、自由添字 $k$ を $j$ に取り直せば主張を得ます。
<!-- proof-end -->

例えば先ほどの対角計量の逆行列は $\operatorname{diag}((1+t)^{-1},(2-t)^{-1})$ です。その時間微分は対角成分がそれぞれ $-(1+t)^{-2}$ と $(2-t)^{-2}$。命題に $h_{11}=1,\ h_{22}=-1$ を代入しても一致します。計量成分を縮める方向では、その逆の成分は増大します。

以後、[計量による添字の上げ下げ](../../GEO/GEO12/index.md#def-geo12-musical) を二つの添字に適用して $h^{ij}=g^{ia}g^{jb}h_{ab}$ と書きます。これは $h$ の逆行列ではなく、二つの添字を現在の計量で上げたものです。

## 3. 体積要素の変化

計量が異なる方向に異なる速度で伸縮するとき、体積の瞬間的な変化はどの方向の伸縮を合計すれば分かるでしょうか。向きを選んだ座標では [Riemann 体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) により

$$
dV_g=\sqrt{\det(g_{ij})}\,dx^1\wedge\cdots\wedge dx^n.
$$

向きを選べない多様体でも、座標の体積密度 $\sqrt{\det(g_{ij})}\,|dx^1\cdots dx^n|$ を使えば積分できます。座標変換の行列を $J=(\partial x^i/\partial y^\alpha)$ とすると、先ほどの成分変換は $\widetilde G=J^TGJ$ です。[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative) と [転置と行列式](../../../基礎科目/LA/LA3B/index.md#thm-la3b-det-transpose) により

$$
\det\widetilde G=(\det J)^2\det G,
\qquad
\sqrt{\det\widetilde G}=|\det J|\sqrt{\det G}.
$$

座標変換は微分同相なので $J$ は可逆です。この密度の変換係数は座標変換に伴う積分の絶対 Jacobian と一致します。以後 $dV_g$ はこの正の体積要素を表し、向き付きの場合は正向きの体積形式としても読めます。

$h$ の計量に関するトレースを $\operatorname{tr}_g h=g^{ij}h_{ij}$ と書きます。正規直交基底では対角成分の和です。

<a id="prop-rfl2-volume-variation"></a>

<!-- formal-statement-start -->
> **命題（Riemann 体積要素の時間微分）**
>
> 滑らかな Riemann 計量族 $g(t)$ の変分を $h=\partial_t g$ とすると、

$$
\partial_t dV_g=\frac12\operatorname{tr}_g h\,dV_g
$$

> が各点で成り立つ。
<!-- formal-statement-end -->

証明では、固定時刻の行列で割って恒等行列の近くの行列式を計算します。その一次の変化には対角成分だけが寄与します。

<!-- proof-start -->
### 証明

点と時刻 $t$ を固定し、行列 $G=(g_{ij}(t))$、$H=(h_{ij}(t))$ を置きます。小さな実数 $s$ に対して

$$
G(t+s)=G+sH+o(s)
=G(I_n+sG^{-1}H+o(s)).
$$

ここで $o(s)$ は各成分を $s$ で割ると0に収束する行列です。[行列式の交代多重線形性](../../../基礎科目/LA/LA3B/index.md#thm-la3b-det-alternating-multilinear) により、行列式は各列について線形なので、$I_n+sB+o(s)$ の行列式の一次項は、恒等行列の一列だけを $B$ の対応する列に置換した行列式の和です。第 $j$ 列を置換したとき、残りの列が標準基底なので非零の寄与は $B_{jj}$ のみです。よって

$$
\det(I_n+sB+o(s))
=1+s\sum_j B_{jj}+o(s).
$$

$B=G^{-1}H$ を代入し、[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative) を使うと

$$
\partial_t\det G
=(\det G)\operatorname{tr}(G^{-1}H).
$$

成分で $\operatorname{tr}(G^{-1}H)=g^{ij}h_{ji}=g^{ij}h_{ij}$ です。$\det G>0$ なので平方根の微分が可能で、

$$
\partial_t\sqrt{\det G}
=\frac{\partial_t\det G}{2\sqrt{\det G}}
=\frac12\sqrt{\det G}\operatorname{tr}_g h.
$$

座標の体積要素は時間に依存しないので、これを掛けて結論を得ます。
<!-- proof-end -->

例えば $\operatorname{diag}(1+t,2-t)$ では

$$
\operatorname{tr}_g h=\frac1{1+t}-\frac1{2-t}.
$$

$t=0$ では体積密度は $\sqrt2$、変化率は $\sqrt2/4$ です。一方、直接微分すると $\partial_t\sqrt{2+t-t^2}|_{t=0}=1/(2\sqrt2)$ となり一致します。一方向が伸び、他方向が縮んでも、元の計量に対する相対的な変化率で比較する必要があります。

## 4. 接続の変化

各時刻の [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) を $\nabla$ と書きます。[Christoffel 係数](../../GEO/GEO13/index.md#def-geo13-christoffel) $\Gamma^k_{ij}$ は座標ベクトルの共変微分の成分です。係数そのものはテンソルの成分ではありませんが、[二つの接続の差はテンソル場](../../GEO/GEO13/index.md#prop-geo13-connection-difference) です。時間微分した接続も、差を時間差で割った極限なのでテンソルになります。

ここで $\nabla_i h_{jk}$ は現在の時刻の接続で空間方向に微分した成分です。[テンソル場の共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate) によれば

$$
\nabla_i h_{jk}
=\partial_i h_{jk}-\Gamma^a_{ij}h_{ak}-\Gamma^a_{ik}h_{ja}.
$$

時間微分を偏微分だけで表すより、この共変微分で書く方が座標によらない式になります。

<a id="prop-rfl2-connection-variation"></a>

<!-- formal-statement-start -->
> **命題（Riemann 計量族の接続変分）**
>
> 滑らかな Riemann 計量族 $g(t)$ の変分を $h=\partial_tg$ とし、各時刻の Levi-Civita 接続の係数を $\Gamma^k_{ij}$ とする。時間に依存しない座標では

$$
\partial_t\Gamma^k_{ij}
=\frac12 g^{k\ell}
(\nabla_i h_{j\ell}+\nabla_j h_{i\ell}-\nabla_\ell h_{ij}).
$$

> 左辺は1反変2共変テンソルの成分である。
<!-- formal-statement-end -->

証明の鍵は、接続が捩率を持たず、計量を共変微分すると0になることです。計量両立性を時間微分し、添字を入れ替えた三本の式の和と差から未知の接続の変化を取り出します。

<!-- proof-start -->
### 証明

[二つの接続の差はテンソル場](../../GEO/GEO13/index.md#prop-geo13-connection-difference) なので、$(\nabla(t+s)-\nabla(t))/s$ は $s\ne0$ に対してテンソルです。成分の極限 $A^k_{ij}=\partial_t\Gamma^k_{ij}$ も同じ線形変換則を満たします。滑らかさは [Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) から従います。

[捩率](../../GEO/GEO13/index.md#def-geo13-torsion) は $T(X,Y)=\nabla_XY-\nabla_YX-[X,Y]$ です。座標ベクトルの Lie 括弧は0なので、捩率0から $\Gamma^k_{ij}=\Gamma^k_{ji}$、時間微分して $A^k_{ij}=A^k_{ji}$ となります。また [計量両立性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility) を座標で書くと

$$
0=\partial_i g_{j\ell}
-\Gamma^a_{ij}g_{a\ell}-\Gamma^a_{i\ell}g_{ja}.
$$

時間微分と空間微分は滑らかさにより交換できます。積を微分して

$$
0=\partial_i h_{j\ell}
-\Gamma^a_{ij}h_{a\ell}-\Gamma^a_{i\ell}h_{ja}
-A^a_{ij}g_{a\ell}-A^a_{i\ell}g_{ja}.
$$

初めの三項は $\nabla_i h_{j\ell}$ です。$A_{ij\ell}=g_{\ell a}A^a_{ij}$ とおくと、

$$
\nabla_i h_{j\ell}=A_{ij\ell}+A_{i\ell j}.
$$

$i,j$ を交換した式と、$\ell$ を微分方向にした式は

$$
\nabla_j h_{i\ell}=A_{ji\ell}+A_{j\ell i},
$$

$$
\nabla_\ell h_{ij}=A_{\ell ij}+A_{\ell ji}.
$$

最初の二式を加えて第三式を引きます。$A_{i\ell j}=A_{\ell ij}$、$A_{j\ell i}=A_{\ell ji}$ が消え、$A_{ij\ell}+A_{ji\ell}=2A_{ij\ell}$ が残ります。従って

$$
2A_{ij\ell}
=\nabla_i h_{j\ell}+\nabla_j h_{i\ell}-\nabla_\ell h_{ij}.
$$

$g^{k\ell}$ を掛けて $\ell$ について縮約すると、$g^{k\ell}g_{\ell a}=\delta^k_a$ により結論となります。
<!-- proof-end -->

### 4.1 空間的に異なる伸縮の例

$\mathbb R^2$ の座標 $(x,y)$ で $g(t)=e^{2tx}(dx^2+dy^2)$ とします。指数は正なので全時刻で正定値です。$t=0$ では Euclid 計量で、係数は0です。一般の時刻では $h_{ij}=2xe^{2tx}\delta_{ij}$ なので、$t=0$ における変分は $h_{ij}=2x\delta_{ij}$ です。従って $\nabla_1h_{ij}=2\delta_{ij}$、$\nabla_2h_{ij}=0$ です。[Riemann 計量族の接続変分](#prop-rfl2-connection-variation) に代入すると

$$
A^1_{11}=1,\qquad A^1_{22}=-1,\qquad
A^2_{12}=A^2_{21}=1.
$$

例えば $A^1_{22}=(0+0-2)/2=-1$ です。$k=1,2$ について全成分を判定するには、$x^1=x,\ x^2=y$ として上の公式を

$$
A^k_{ij}=\delta_{i1}\delta_{jk}
+\delta_{j1}\delta_{ik}-\delta_{k1}\delta_{ij}
$$

と書けばよく、列挙したもの以外は0となります。直接 [Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) に代入しても

$$
\Gamma^1_{22}=-\tfrac12 e^{-2tx}\partial_x(e^{2tx})=-t
$$

なので微分は $-1$。伸縮率が場所に依存すると接続も動くことが分かります。

## 5. Ricci フローへの代入

[非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) では $h_{ij}=-2\operatorname{Ric}_{ij}$ です。[Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) の縮約を座標で書けば $S=g^{ij}\operatorname{Ric}_{ij}$ です。したがって変分公式の右辺を Ricci 曲率で表せます。

<a id="cor-rfl2-flow-variations"></a>

<!-- formal-statement-start -->
> **系（Ricci フローにおける変分公式）**
>
> 滑らかな非正規化 Ricci フロー $g(t)$ に沿って、

$$
\partial_t g^{ij}=2\operatorname{Ric}^{ij},
$$

$$
\partial_t dV_g=-S\,dV_g,
$$

$$
\partial_t\Gamma^k_{ij}
=-g^{k\ell}(\nabla_i\operatorname{Ric}_{j\ell}
+\nabla_j\operatorname{Ric}_{i\ell}
-\nabla_\ell\operatorname{Ric}_{ij}).
$$

> ここで逆計量によって Ricci 曲率の添字を上げ、$S$ はスカラー曲率を表す。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Riemann 逆計量の時間微分](#prop-rfl2-inverse-variation) に $h=-2\operatorname{Ric}$ を入れると $-g^{ia}g^{jb}(-2\operatorname{Ric}_{ab})=2\operatorname{Ric}^{ij}$ です。[Riemann 体積要素の時間微分](#prop-rfl2-volume-variation) では

$$
\tfrac12 g^{ij}h_{ij}
=-g^{ij}\operatorname{Ric}_{ij}=-S.
$$

[Riemann 計量族の接続変分](#prop-rfl2-connection-variation) では $\nabla_i h_{j\ell}=-2\nabla_i\operatorname{Ric}_{j\ell}$ なので、係数 $1/2$ と $-2$ が掛け合わさって $-1$ になります。
<!-- proof-end -->

正のスカラー曲率を持つ点では、その瞬間の体積密度が減少します。負の点では増加します。曲率が混在する場合に全体の体積がどちらへ動くかは積分で決まります。

閉多様体（コンパクトで境界なし）では、固定した有限個の座標近傍と時間に依存しない分割を使って積分を微分できます。各固定時刻の近くのコンパクト時間区間では密度とその時間微分が局所有界で、コンパクトな台上で一様に抑えられるためです。従って

$$
\frac{d}{dt}\operatorname{Vol}_{g(t)}(M)
=-\int_M S\,dV_g.
$$

非コンパクトな場合には全体積や積分が有限とは限らないので、点ごとの式と区別します。

### 5.1 縮小する丸い球面での照合

[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow) により、単位球面では $g(t)=c(t)g_0$、$c=1-2(n-1)t>0$ です。[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から $S=n(n-1)/c$ です。

逆行列は $c^{-1}g_0^{-1}$ なので、その微分は $2(n-1)c^{-2}g_0^{-1}$。一方 $\operatorname{Ric}_g=(n-1)g_0$ なので、二つの添字を上げると同じ係数 $(n-1)c^{-2}$ が出ます。

体積密度は $c^{n/2}dV_{g_0}$ です。直接微分すると

$$
\partial_t dV_g
=\frac n2 c^{n/2-1}(-2(n-1))dV_{g_0}
=-\frac{n(n-1)}c dV_g.
$$

接続は空間的に一定の倍率で変化しません。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) では逆計量の $c^{-1}$ と空間微分の $c$ が相殺します。他方 $\operatorname{Ric}_g=(n-1)g_0$ は現在の計量の空間的な定数倍なので共変微分が0となり、接続の発展式でも0です。三つの式がすべて明示解と一致します。

## 6. 演習

<a id="ex-rfl2-a01"></a>
### RFL2-A01 逆計量の非対角成分

- Level: A

平面の固定座標で $G(t)=\begin{pmatrix}2&t\\t&3\end{pmatrix}$ とする。$t=0$ における逆行列の時間微分を求めよ。

<!-- solution-start -->
$|t|<\sqrt6$ では平方完成により

$$
v^TGv=2(v^1+tv^2/2)^2+(3-t^2/2)(v^2)^2>0
$$

が非零ベクトルについて成り立ちます。$t=0$ で $G^{-1}=\operatorname{diag}(1/2,1/3)$、$H_{12}=H_{21}=1$、対角成分は0です。[Riemann 逆計量の時間微分](#prop-rfl2-inverse-variation) の行列表示 $-G^{-1}HG^{-1}$ を計算すると

$$
-\begin{pmatrix}0&1/2\\1/3&0\end{pmatrix}
\begin{pmatrix}1/2&0\\0&1/3\end{pmatrix}
=\begin{pmatrix}0&-1/6\\-1/6&0\end{pmatrix}.
$$
<!-- solution-end -->

<a id="ex-rfl2-a02"></a>
### RFL2-A02 体積密度の一次変化

- Level: A

$G(t)=\operatorname{diag}(4+2t,1-t)$ とする。$t=0$ で体積密度とその時間微分を求めよ。

<!-- solution-start -->
$-2<t<1$ で対角成分は正です。初期密度は $\sqrt{4\cdot1}=2$、$H=\operatorname{diag}(2,-1)$ です。[Riemann 体積要素の時間微分](#prop-rfl2-volume-variation) のトレースは $2/4-1=-1/2$。従って微分は $(1/2)(-1/2)2=-1/2$ です。直接確認すると

$$
\sqrt{\det G(t)}=\sqrt{4-2t-2t^2},
$$

なので初期微分は $-2/(2\cdot2)=-1/2$ となります。
<!-- solution-end -->

<a id="ex-rfl2-a03"></a>
### RFL2-A03 空間的に一定の変分

- Level: A

Euclid 平面で $g(t)=\operatorname{diag}(e^t,e^{-t})$ とする。体積密度と Christoffel 係数の時間微分を求めよ。

<!-- solution-start -->
対角成分は正で滑らかです。$h=\operatorname{diag}(e^t,-e^{-t})$ なので $\operatorname{tr}_g h=1-1=0$。[Riemann 体積要素の時間微分](#prop-rfl2-volume-variation) により体積密度は不変で、初期値1に等しくなります。

成分が空間的に一定なので [Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) から全係数は0です。$h$ も空間的に一定で共変微分は0となり、[Riemann 計量族の接続変分](#prop-rfl2-connection-variation) から全係数の時間微分も0です。
<!-- solution-end -->

<a id="ex-rfl2-a04"></a>
### RFL2-A04 Ricci フローの一点での体積変化

- Level: A

ある3次元 Ricci フローの一点・一時刻で、正規直交基底における Ricci 曲率の対角成分が $2,1,-4$ である。体積密度の相対変化率を求めよ。

<!-- solution-start -->
正規直交基底では逆計量は単位行列なので [Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) の縮約は対角和 $S=2+1-4=-1$ です。[Ricci フローにおける変分公式](#cor-rfl2-flow-variations) より

$$
\partial_t dV_g= -(-1)dV_g=dV_g.
$$

従って相対変化率は $1$。ここでの正規直交基底はその時刻に選んだ基底であり、時間とともに動かして微分したわけではありません。
<!-- solution-end -->

<a id="ex-rfl2-b01"></a>
### RFL2-B01 位置に依存する伸縮

- Level: B

Euclid 平面で $g(t)=e^{2ty^2}(dx^2+dy^2)$ とする。$t=0$ で逆計量、体積密度、全 Christoffel 係数の時間微分を求めよ。

<!-- solution-start -->
指数関数が正なので全時刻で計量です。$t=0$ では $g_{ij}=\delta_{ij}$、$h_{ij}=2y^2\delta_{ij}$。[Riemann 逆計量の時間微分](#prop-rfl2-inverse-variation) から $\partial_tg^{ij}=-2y^2\delta_{ij}$。[Riemann 体積要素の時間微分](#prop-rfl2-volume-variation) では $\operatorname{tr}_g h=4y^2$、初期密度1なので密度の微分は $2y^2$ です。

初期接続は [Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) により全係数が0となる Euclid 接続なので $\nabla_1h_{ij}=0$、$\nabla_2h_{ij}=4y\delta_{ij}$。[Riemann 計量族の接続変分](#prop-rfl2-connection-variation) に代入すると

$$
A^k_{ij}=2y(\delta_{i2}\delta_{jk}
+\delta_{j2}\delta_{ik}-\delta_{k2}\delta_{ij}).
$$

$k=1$ なら $A^1_{11}=A^1_{22}=0$、$A^1_{12}=A^1_{21}=2y$。$k=2$ なら $A^2_{11}=-2y$、$A^2_{22}=2y$、$A^2_{12}=A^2_{21}=0$ です。

体積密度は直接計算で $e^{2ty^2}$、逆計量は $e^{-2ty^2}I_2$ です。どちらも先の微分と一致します。
<!-- solution-end -->

<a id="ex-rfl2-b02"></a>
### RFL2-B02 動くベクトルとの区別

- Level: B

一点の接空間で $g(t)$ と滑らかなベクトル族 $v(t)$ を考える。長さの二乗の微分を導き、$v(t)\ne0$ が常に単位ベクトルである場合の条件を求めよ。

<!-- solution-start -->
固定基底で $g(t)(v,v)=g_{ij}(t)v^i(t)v^j(t)$ と書きます。ここでは点を固定しているので全ての成分は時間だけの関数です。$\dot v^i=dv^i/dt$ とし、$\dot v$ を固定基底でこれらの成分を持つベクトルとします。積の微分を適用すると

$$
\frac{d}{dt}(g_{ij}v^iv^j)
=h_{ij}v^iv^j+g_{ij}\dot v^iv^j+g_{ij}v^i\dot v^j.
$$

計量の対称性から後ろ二項は等しいので、

$$
\frac{d}{dt}\bigl(g(t)(v(t),v(t))\bigr)
=h(v,v)+2g(\dot v,v).
$$

単位なら左辺は0、従って $g(\dot v,v)=-h(v,v)/2$ です。逆にこの条件が区間全体で成り立てば長さの二乗は一定で、初期値1なら全時刻で単位です。Ricci フローでは $h=-2\operatorname{Ric}$ なので $g(\dot v,v)=\operatorname{Ric}(v,v)$ となります。固定ベクトルの微分に余分な項がない理由も確認できます。
<!-- solution-end -->

<a id="ex-rfl2-b03"></a>
### RFL2-B03 縮約の時間微分

- Level: B

滑らかな2共変テンソル族 $T(t)$ の計量トレース $g^{ij}T_{ij}$ の微分を求めよ。特に $T=g$ のとき0となることを確かめよ。

<!-- solution-start -->
積の微分と [Riemann 逆計量の時間微分](#prop-rfl2-inverse-variation) により

$$
\partial_t(g^{ij}T_{ij})
=-g^{ia}g^{jb}h_{ab}T_{ij}+g^{ij}\partial_t T_{ij}.
$$

$T=g$ を代入すると $g^{jb}g_{ij}=\delta_i^b$ なので第一項は $-g^{ba}h_{ab}$、第二項は $g^{ij}h_{ij}$。縮約添字を取り直し対称性を使うと打ち消し合います。実際 $g^{ij}g_{ij}=n$ は定数です。

[非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) で $T=\operatorname{Ric}$ とすれば

$$
\partial_t S=2\operatorname{Ric}^{ij}\operatorname{Ric}_{ij}
+g^{ij}\partial_t\operatorname{Ric}_{ij}.
$$

第一項は正規直交基底で成分の二乗和の2倍です。次講では残りの項を接続の変分から求めます。
<!-- solution-end -->

<a id="ex-rfl2-c01"></a>
### RFL2-C01 二つの球面の積の体積発展

- Level: C

単位2次元球面と半径2の標準3次元球面の積に、初期積計量から始まる非正規化 Ricci フローを考える。共通の存在時間範囲、体積の初期相対変化率、接続の時間微分を求めよ。さらに全体積を初期体積 $V_0$ と時間で表し、直接微分して体積発展式を照合せよ。

<!-- solution-start -->
[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow) と [Ricci フローの直積解](../RFL1/index.md#prop-rfl1-product-flow) により、二因子の初期計量からの倍率は

$$
c_1(t)=1-2t,\qquad c_2(t)=1-t.
$$

第二因子は $n=3$、初期断面曲率 $1/4$ なので Ricci の比例係数は $2/4=1/2$ です。第一因子の係数は1です。初期時刻から前進する解で、両倍率が正である共通の時間範囲は $0\le t<1/2$。

各因子のスカラー曲率は [定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) より

$$
S_1=\frac2{1-2t},\qquad S_2=\frac{3}{2(1-t)}.
$$

積では Ricci 曲率が因子別に分かれ、逆計量もブロック対角なので $S=S_1+S_2$ です。[Ricci フローにおける変分公式](#cor-rfl2-flow-variations) から初期の体積の相対変化率は $-2-3/2=-7/2$。

積座標で各因子の計量成分は他方の座標に依存せず、混合成分は0です。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) の混合係数は、混合成分の微分または他因子方向の微分がすべて0なので消えます。純粋な因子内の係数では、$c_i^{-1}$ と $c_i$ が相殺されます。従って接続は全時刻で不変です。

行列式は二ブロックの行列式の積で、第一ブロックの倍率は $c_1^2$、第二ブロックは $c_2^3$ です。平方根を取るので

$$
V(t)=V_0(1-2t)(1-t)^{3/2}.
$$

ここで $V'(t)=dV(t)/dt$ は全体積の時間微分です。積とべきの微分を用いると

$$
V'(t)=V_0\{-2(1-t)^{3/2}
-\tfrac32(1-2t)(1-t)^{1/2}\}.
$$

正の $V(t)$ で割って

$$
\frac{V'(t)}{V(t)}
=-\frac2{1-2t}-\frac3{2(1-t)}=-S.
$$

$S$ は各時刻に空間的に一定なので $V'=-SV=-\int_M S\,dV_g$ と一致します。時刻 $1/2$ に第一因子の計量が退化し、第二因子はまだ正定値ですが積計量は正定値でなくなります。
<!-- solution-end -->

## 7. 次講への接続

逆計量の微分は縮約の変化を、体積要素の微分は積分の変化を、接続の微分は曲率の変化を調べる道具です。次講では接続係数の空間微分と積から曲率を計算する式を時間微分し、Ricci 曲率とスカラー曲率の発展を導きます。
