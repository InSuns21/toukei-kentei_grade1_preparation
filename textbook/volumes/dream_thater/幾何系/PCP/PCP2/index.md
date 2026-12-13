# PCP2 F汎関数の第一変分と単調性

## 1. 曲率と密度を一つの量で測る

[共役熱方程式](../PCP1/index.md#def-pcp1-conjugate-heat) によって、計量が変わっても総量を保存する正値関数 $u$ を重みとして用意できました。次はその重みを使って曲率を平均し、密度の空間的な偏りも測ります。単に曲率を積分するだけでは密度の変化を制御できません。そこで密度の対数の勾配の二乗を加え、二つの変化を一つの平方にまとめます。

$M$ は向きを定めた滑らかな閉 $n$ 次元多様体（コンパクトで境界がなく、$n\ge2$）とします。$g$ は滑らかな [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric)、$R$ と $\operatorname{Ric}$ は [スカラー曲率と Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) です。RFL の $S,H$ に対応します。

$dV_g$ は [Riemann 体積形式](../../GEO/GEO12/index.md#def-geo12-volume) による体積要素です。$\nabla_XY$ は [Levi-Civita 接続](../../GEO/GEO13/index.md#thm-geo13-levi-civita-existence) による共変微分、$\nabla f$ は [Riemannian 勾配](../../GEO/GEO12/index.md#def-geo12-gradient)（$g(\nabla f,X)=df(X)=Xf$）を表します。関数 $f$ の二階共変微分 $\nabla^2 f$ は、ベクトル $X,Y$ に対して

$$
(\nabla^2 f)(X,Y)=X(Yf)-(\nabla_XY)f
$$

で与えられる Hessian です。[捩率ゼロ](../../GEO/GEO13/index.md#def-geo13-torsion) により対称で、そのトレースが [Laplace–Beltrami作用素](../../GEO/GEO12/index.md#def-geo12-div-laplacian) $\Delta f=\operatorname{div}\nabla f$ です。

時間や変分パラメータに依存しない局所座標 $(x^1,\ldots,x^n)$ を取り、$\partial_i=\partial/\partial x^i$ とします。計量成分 $g_{ij}=g(\partial_i,\partial_j)$ の行列を $G$ とし、逆行列の成分を $g^{ij}$ とします。

添字は $1,\ldots,n$ を走り、上下の反復添字を縮約します。$\nabla_i$ は $\partial_i$ 方向の共変微分です。[計量による添字の上げ下げ](../../GEO/GEO12/index.md#def-geo12-musical) により、任意の2共変テンソル $h$ に対し

$$
h^{ij}=g^{ia}g^{jb}h_{ab}
$$

と書きます。これは $h$ の逆行列ではありません。対称2共変テンソル $A,B$ の内積とノルムを

$$
\langle A,B\rangle=g^{ia}g^{jb}A_{ij}B_{ab},\qquad
|A|^2=\langle A,A\rangle
$$

とします。正規直交基底では成分ごとの積の和になります。

前講では終端時刻 $T$ を固定し、後退時間 $\tau=T-t>0$ に対して [対数密度](../PCP1/index.md#def-pcp1-log-density) $f_{\mathrm{prev}}$ を使いました。この講では $u=e^{-f}$、すなわち $f=-\log u$ と書きます。二つの記法の関係は

$$
u=(4\pi\tau)^{-n/2}e^{-f_{\mathrm{prev}}},
\qquad f=f_{\mathrm{prev}}+\frac n2\log(4\pi\tau)
$$

です。加えた項は空間定数なので空間勾配と Hessian は変わりません。一方、固定した点での時間微分は $d\tau/dt=-1$ により

$$
\partial_t f=\partial_t f_{\mathrm{prev}}-\frac{n}{2\tau}
$$

となります。

曲率と勾配の二乗をこの重みで積分し、計量と関数の対 $(g,f)$ に実数を対応させる汎関数を定めます。

<a id="def-pcp2-f-functional"></a>

<!-- formal-statement-start -->
> **定義（PerelmanのF汎関数）**
>
> 滑らかな閉 Riemann 多様体 $(M,g)$ と滑らかな実数値関数 $f$ に対し、

$$
\mathcal F(g,f)=\int_M(R+|\nabla f|^2)e^{-f}dV_g
$$

> を PerelmanのF汎関数という。本講では重みの総量を次で規格化した対を主に扱う。

$$
\int_M e^{-f}dV_g=1.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp2-f-functional -->
**定義の確認**：単位丸球面 $S^n\subset\mathbb R^{n+1}$ は滑らかでコンパクト、境界がなく、外向き法線により向きを定められます。Euclid 計量を接空間に制限した計量を $g_0$、体積を $V_0$ とし、定数 $b>0$ に対して $g=bg_0$ を取ります。任意の非零接ベクトル $w$ に対し $g(w,w)=b g_0(w,w)>0$ であり、滑らかさと対称性も保たれます。

重みの積分を確認するため、向きと整合する局所座標の計量行列 $G_0=((g_0)_{ij})$ を使います。[Riemann 体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) によれば体積要素はその行列式の正の平方根で決まります。$n$ 本の列がそれぞれ $b$ 倍されるので、

$$
\det(bG_0)=b^n\det G_0,\qquad
dV_g=b^{n/2}dV_{g_0}.
$$

この関係は各座標で成立するため、積分して $V=\int_M dV_g=b^{n/2}V_0>0$ を得ます。空間定数 $f=\log V$ は滑らかな実関数で、$e^{-f}=1/V>0$ です。従って

$$
\int_M e^{-f}dV_g=V^{-1}V=1.
$$

[定断面曲率空間の縮約公式](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と [曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により $R=n(n-1)/b$。$f$ が空間定数なので勾配は0です。従って積分は

$$
\mathcal F(bg_0,\log V)=\frac{n(n-1)}b.
$$

規格化により体積が相殺され、スカラー曲率そのものを得ました。
<!-- definition-example-end -->

## 2. 第一変分を作る

一つの計量を少し変えたときの F の変化率を調べます。$s=0$ の近傍で滑らかな一径数族 $g(s),f(s)$ を取ります。$s=0$ における微分を

$$
h=\left.\partial_sg\right|_{s=0},\qquad
v=\left.\partial_sf\right|_{s=0}
$$

とします。$\partial_s$ は点と座標基底を固定したパラメータ微分です。例えば $v(x)=\partial f(s,x)/\partial s|_{s=0}$ です。

一方、積分後の実数値関数 $s\mapsto\mathcal F(g(s),f(s))$ の導関数は $d/ds$ と書けます。以下の $\partial_s\mathcal F$ もこの導関数を表します。

$h$ は対称2共変テンソルで、$h$ のトレースを次のように書きます。

$$
H=\operatorname{tr}_g h=g^{ij}h_{ij}
$$

この $H$ は変分のトレースであって Ricci 曲率ではありません。重み付き体積要素を $dm=e^{-f}dV_g$ と書きます。

[Riemann 体積要素の時間微分](../../RFL/RFL2/index.md#prop-rfl2-volume-variation) を変分パラメータ $s$ に適用し、指数を微分すると

$$
\partial_s dm=(H/2-v)dm.
$$

総量を保つという条件はこの右辺の積分が零になることです。一方、測度固定の第一変分とは各点で $v=H/2$ とする、より強い条件です。これを実現するには、任意の滑らかな対称テンソル $h$ に対して $g(s)=g+sh$ とし、

$$
f(s)=f+\log\frac{dV_{g(s)}}{dV_g}
$$

と取ればよいです。コンパクト性と正定値性により十分小さい $|s|$ で計量は正定値、体積要素の比は滑らかで正の関数です。指数を取れば $e^{-f(s)}dV_{g(s)}=dm$ です。

### 2.1 スカラー曲率の変分

計量の変化は逆計量と接続の両方を変えます。二つの寄与を分けてから縮約します。

<a id="prop-pcp2-scalar-variation"></a>

<!-- formal-statement-start -->
> **命題（一般の計量変分におけるスカラー曲率）**
>
> 滑らかな計量族 $g(s)$ において $h=\partial_s g$、$H=\operatorname{tr}_g h$ とする。その時刻の接続による微分を用いると

$$
\partial_sR=-\langle h,\operatorname{Ric}\rangle
+\nabla_k\nabla_i h^{ik}-\Delta H.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Riemann 逆計量の時間微分](../../RFL/RFL2/index.md#prop-rfl2-inverse-variation) から $\partial_s g^{ij}=-h^{ij}$ です。$R=g^{ij}\operatorname{Ric}_{ij}$ を積の微分により展開すると

$$
\partial_s R=-h^{ij}\operatorname{Ric}_{ij}
+g^{ij}\partial_s\operatorname{Ric}_{ij}.
$$

[Riemann 曲率作用素の時間変分](../../RFL/RFL3/index.md#prop-rfl3-curvature-variation) を使います。$\Gamma^k_{ij}$ は固定座標の接続係数、$A^k_{ij}=\partial_s\Gamma^k_{ij}$ はその変分です。曲率の規約 $R(\partial_i,\partial_j)\partial_l=R^k{}_{lij}\partial_k$ では $\operatorname{Ric}_{ij}=R^k{}_{jki}$ なので、$l=j$ とし曲率の第一・第三添字を縮約すると

$$
\partial_s\operatorname{Ric}_{ij}
=\nabla_k A^k_{ij}-\nabla_i A^k_{kj}.
$$

[Riemann 計量族の接続変分](../../RFL/RFL2/index.md#prop-rfl2-connection-variation) を代入します。[計量両立性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility) によって縮約と共変微分は交換でき、$h$ は対称なので

$$
g^{ij}A^k_{ij}
=\nabla_i h^{ik}-\tfrac12\nabla^k H,
$$

$$
A^k_{kj}=\tfrac12\nabla_j H.
$$

これらは次の縮約から得られます。計量両立性 $\nabla g=0$ を使って、

$$
\begin{aligned}
g^{ij}A^k_{ij}
&=\tfrac12 g^{k\ell}g^{ij}
(\nabla_i h_{j\ell}+\nabla_j h_{i\ell}-\nabla_\ell h_{ij})\\
&=\tfrac12(2\nabla_i h^{ik}-\nabla^k H),\\
A^k_{kj}
&=\tfrac12 g^{k\ell}
(\nabla_k h_{j\ell}+\nabla_j h_{k\ell}-\nabla_\ell h_{kj})\\
&=\tfrac12\nabla_j H.
\end{aligned}
$$

後者では $k,\ell$ の交換と $h$ の対称性で第一項と第三項が相殺します。従って

$$
g^{ij}\partial_s\operatorname{Ric}_{ij}
=\nabla_k\nabla_i h^{ik}-\tfrac12\Delta H-\tfrac12\Delta H.
$$

これを曲率の積の微分に戻せば結論です。
<!-- proof-end -->

### 2.2 重みを含む部分積分

閉多様体なので [Riemann多様体の発散定理](../../GA/GA1/index.md#thm-ga1-divergence) により任意の滑らかなベクトル場 $X$ に対し $\int_M\operatorname{div}(e^{-f}X)dV_g=0$ です。積を微分して

$$
\int_M\operatorname{div}X\,dm
=\int_M df(X)\,dm
$$

を得ます。通常の部分積分に比べ、重みの微分から $df$ が一つ現れます。

<a id="thm-pcp2-first-variation"></a>

<!-- formal-statement-start -->
> **定理（F汎関数の第一変分公式）**
>
> 滑らかな閉 Riemann 多様体上の滑らかな計量・関数の族を考え、変分を $h=\partial_sg$、$v=\partial_sf$、$H=\operatorname{tr}_g h$ とする。$dm=e^{-f}dV_g$ とすれば

$$
\begin{aligned}
\partial_s\mathcal F={}&\int_M-\langle h,\operatorname{Ric}+\nabla^2 f\rangle\,dm\\
&+\int_M(H/2-v)(2\Delta f-|\nabla f|^2+R)\,dm.
\end{aligned}
$$

> 特に測度固定変分では第二の積分は零となる。
<!-- formal-statement-end -->

曲率の二階微分項を重みへ移すと Hessian が現れます。一方、勾配の二乗の変分から出る項と重みの二階微分の一部が相殺します。

<!-- proof-start -->
### 証明

コンパクト性と滑らかさにより積分の下で微分できます。[一般の計量変分におけるスカラー曲率](#prop-pcp2-scalar-variation) を使い、勾配の二乗 $g^{ij}\partial_i f\partial_j f$ も微分します。ここで $f_i=\partial_i f$ とし、滑らかさにより $\partial_s f_i=\partial_i v$ です。[逆計量の時間微分](../../RFL/RFL2/index.md#prop-rfl2-inverse-variation) と積の微分から

$$
\partial_s|\nabla f|^2
=-h^{ij}f_i f_j+2\langle\nabla f,\nabla v\rangle,
$$

重みの変分と合わせると

$$
\begin{aligned}
\partial_s\mathcal F=\int_M\big[&
-\langle h,\operatorname{Ric}\rangle
+\nabla_k\nabla_i h^{ik}-\Delta H\\
&-h^{ij}f_i f_j+2\langle\nabla f,\nabla v\rangle\\
&+(H/2-v)(R+|\nabla f|^2)\big]dm.
\end{aligned}
$$

まず発散の項に [Riemann多様体の発散定理](../../GA/GA1/index.md#thm-ga1-divergence) を二回使います。初めに $X^k=\nabla_i h^{ik}$、次に $Y^i=h^{ik}f_k$ を取ります。積の微分から

$$
\begin{aligned}
\int_M\nabla_k\nabla_i h^{ik}\,dm
&=\int_M f_k\nabla_i h^{ik}\,dm\\
&=\int_M(h^{ik}f_if_k-h^{ik}\nabla_i f_k)\,dm.
\end{aligned}
$$

これを代入すると $h^{ik}f_if_k$ が消え、$-\langle h,\nabla^2 f\rangle$ が残ります。次に $X=\nabla H$、$Y=H\nabla f$ に対して同じ重み付き発散の式を順に使うと

$$
-\int_M\Delta H\,dm=-\int_M\langle\nabla H,\nabla f\rangle\,dm
=\int_M H(\Delta f-|\nabla f|^2)\,dm.
$$

最後に $X=v\nabla f$ の発散を展開して

$$
\int_M 2\langle\nabla f,\nabla v\rangle\,dm
=\int_M 2v(|\nabla f|^2-\Delta f)\,dm.
$$

従って $H,v$ を含む残りの項は

$$
\begin{aligned}
&H(\Delta f-|\nabla f|^2)
-2v(\Delta f-|\nabla f|^2)\\
&\quad +(H/2-v)(R+|\nabla f|^2)\\
&=(H/2-v)(R+2\Delta f-|\nabla f|^2).
\end{aligned}
$$

曲率と Hessian の項を戻せば所望の公式です。
<!-- proof-end -->

測度固定の変分では、変分方向 $h$ とテンソル $-(\operatorname{Ric}+\nabla^2 f)$ の重み付き内積が導関数になります。対称テンソルの内積を $\int_M\langle h,k\rangle dm$ と定めれば、これは F の測度固定の勾配を表しています。実際、$h=-2(\operatorname{Ric}+\nabla^2 f)$ を選べば導関数は非負の平方積分となります。しかし通常の Ricci フローには Hessian がありません。座標を動かしてこの差を補います。

## 3. 微分同相による補正

微分同相 $\phi:M\to M$ によって計量を引き戻し、関数を $f\circ\phi$ に取り替えると、幾何的な量を同じ点の対応で測り直すだけです。引き戻した計量に対してスカラー曲率は $R\circ\phi$、勾配の二乗も $|\nabla f|^2\circ\phi$、体積密度は引き戻しになります。従って変数変換により F は不変です（向きを保つ微分同相を用います）。

ベクトル場 $X$ の局所流を $\phi_s$ とし、$\phi_0=\mathrm{id}$（恒等写像）、$\partial_s\phi_s(x)=X(\phi_s(x))$ とします。[コンパクト多様体上のベクトル場の完備性](../../GEO/GEO5/index.md#prop-geo5-compact-complete) と [最大流の滑らかさと局所合成則](../../GEO/GEO5/index.md#thm-geo5-maximal-flow) により、この流れは共通時間で存在し、逆は負時間の流れです。$X=-\nabla f$ と選びます。ここでの $g,f$ は変分の出発点の計量と関数に固定してベクトル場を作ります。この流れに沿った変分を計算すると、曲率方向に不足していた Hessian の項が得られます。

<a id="prop-pcp2-diffeomorphism"></a>

<!-- formal-statement-start -->
> **命題（F汎関数の微分同相方向の変分）**
>
> 滑らかな閉 Riemann 多様体上の滑らかな関数 $f$ に対し、計量と関数の変分方向を

$$
h=-2\nabla^2 f,\qquad v=-|\nabla f|^2
$$

> と取ると、その方向への F汎関数の第一変分は零である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$X=-\nabla f$ の流れによる引き戻しを考えます。$\phi_s^*g$ は点 $x$ の接ベクトル $v,w$ を微分 $d\phi_s$ で移した先で計量を評価するもので、$(\phi_s^*g)_x(v,w)=g_{\phi_s(x)}(d\phi_s(v),d\phi_s(w))$ です。$\phi_s^a$ を局所座標での第 $a$ 成分とすれば、座標で

$$
(\phi_s^*g)_{ij}(x)=g_{ab}(\phi_s(x))
\partial_i\phi_s^a(x)\partial_j\phi_s^b(x).
$$

$s=0$ では $\partial_i\phi_0^a=\delta_i^a$、$\partial_s\phi_s^a|_0=X^a$、$\partial_s\partial_i\phi_s^a|_0=\partial_iX^a$ です。連鎖律と積の微分を行うと

$$
\partial_s(\phi_s^*g)_{ij}|_0
=X^a\partial_ag_{ij}+g_{aj}\partial_iX^a+g_{ia}\partial_jX^a.
$$

$X_j=g_{ja}X^a$ と置き、計量両立性と捩率ゼロを用いると右辺は $\nabla_iX_j+\nabla_jX_i$ です。実際、共変微分を展開すると

$$
\begin{aligned}
\nabla_i X_j+\nabla_j X_i
={}&g_{ja}\partial_i X^a+g_{ia}\partial_j X^a\\
&+X^a(\partial_i g_{ja}+\partial_j g_{ia}-2\Gamma^b_{ij}g_{ba}).
\end{aligned}
$$

[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) により括弧内は $\partial_a g_{ij}$ となり、引き戻しの微分と一致します。

$X_j=-f_j$ と Hessian の対称性から $h=-2\nabla^2 f$ です。連鎖律で $v=df(X)=-|\nabla f|^2$。

引き戻した Levi-Civita 接続は捩率ゼロと計量両立性を満たすため、[Levi-Civita 接続の一意性](../../GEO/GEO13/index.md#thm-geo13-levi-civita-existence) によって引き戻し計量の接続です。曲率の定義と計量での縮約も引き戻しと交換するので、被積分密度全体が元の密度の引き戻しです。変数変換により F は一定であり、その微分が零です。
<!-- proof-end -->

## 4. Ricci フローの単調性

[非正規化 Ricci フロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) $\partial_t g=-2\operatorname{Ric}$ と [共役熱方程式](../PCP1/index.md#def-pcp1-conjugate-heat) $\partial_t u=-\Delta u+Ru$ の対を考えます。実際のフローでは重みが点ごとに固定されるとは限りません。しかし微分同相の方向を加えても F の導関数は変わりません。その方向を選んで測度固定の条件を作ります。

<a id="thm-pcp2-monotonicity"></a>

<!-- formal-statement-start -->
> **定理（F汎関数の単調性公式）**
>
> 向きを定めた滑らかな閉多様体上の時間区間における滑らかな非正規化 Ricci フロー $g(t)$ と、その計量に関する共役熱方程式の正の滑らかな解 $u(t,x)$ を考える。$f=-\log u$ と置き、$\int_M u\,dV_{g(t)}=1$ とする。このとき

$$
\frac{d}{dt}\mathcal F(g(t),f(t))
=2\int_M|\operatorname{Ric}+\nabla^2 f|^2e^{-f}dV_{g(t)}\ge0.
$$

> ある時刻で導関数が零となることは、その時刻の全点で $\operatorname{Ric}+\nabla^2 f=0$ となることと同値である。
<!-- formal-statement-end -->

ここで現れる方程式は、曲率による計量の変化が関数の勾配の流れによる引き戻しで補償されることを表します。時間に関して増加するのは重み付き積分であって、スカラー曲率が全点で増加するという主張ではありません。

<!-- proof-start -->
### 証明

[共役熱方程式](../PCP1/index.md#def-pcp1-conjugate-heat) で $u=e^{-f}$ と置きます。$\partial_t$ は点を固定した時間微分で、連鎖律から $\partial_tu=-u\partial_t f$、$\nabla u=-u\nabla f$ です。各時刻の計量で発散を取ると、

$$
\begin{aligned}
\Delta u
&=\operatorname{div}(-u\nabla f)\\
&=-g(\nabla u,\nabla f)-u\Delta f\\
&=u(|\nabla f|^2-\Delta f).
\end{aligned}
$$

これらを $\partial_t u=-\Delta u+Ru$ に代入し、$u>0$ で割ると

$$
\partial_t f=-\Delta f+|\nabla f|^2-R.
$$

従って実際の変分は

$$
h_0=-2\operatorname{Ric},\qquad
v_0=-\Delta f+|\nabla f|^2-R
$$

です。[F汎関数の微分同相方向の変分](#prop-pcp2-diffeomorphism) の方向をこれに加えます。[F汎関数の第一変分公式](#thm-pcp2-first-variation) は $h,v$ に線形なので、加えた方向の導関数は実際の時間導関数と同じです。合成した変分は

$$
h=-2(\operatorname{Ric}+\nabla^2 f),\qquad
v=-\Delta f-R.
$$

そのトレースは $H=-2(R+\Delta f)$ であり、$H/2-v=0$。第一変分公式の第二積分が消え、第一積分は

$$
-\int_M\langle -2(\operatorname{Ric}+\nabla^2 f),
\operatorname{Ric}+\nabla^2 f\rangle\,dm
=2\int_M|\operatorname{Ric}+\nabla^2 f|^2dm
$$

となります。計量の正定値性により平方は非負です。重みは正で、被積分関数は連続です。もし一点で平方が正なら、その近傍の正の体積により積分も正です。これで等号条件も得られます。
<!-- proof-end -->

### 4.1 丸球面と平坦トーラス

[Einstein 計量からの定数倍解](../../RFL/RFL1/index.md#prop-rfl1-einstein-flow) により丸球面は $g(t)=b(t)g_0$、$b(t)=b_0-2(n-1)t>0$ として Ricci フローになります。

第1節の体積の計算から $V(t)=b(t)^{n/2}V_0$、$b'(t)=db/dt=-2(n-1)$ です。一様な密度 $u=1/V(t)$ は

$$
\partial_t u=-\frac{n}{2}\frac{b'(t)}{b(t)}u
=\frac{n(n-1)}{b(t)}u=Ru,\qquad \Delta u=0
$$

を満たすので共役熱方程式の解です。$f=\log V(t)$ なので Hessian は零で、[F汎関数の定義例](#def-pcp2-f-functional) で求めた F を $t$ の一変数関数として微分すると

$$
\frac{d}{dt}\mathcal F
=\frac{2n(n-1)^2}{b(t)^2}.
$$

Ricci 曲率は $(n-1)g/b$ で、正規直交基底では対角に $(n-1)/b$ が $n$ 個あるため $|\operatorname{Ric}|^2=n(n-1)^2/b^2$ です。重みの総量が1なので単調性公式の右辺も同じです。一方、標準平坦トーラスと一様密度では曲率・Hessian がともに零で F は常に0です。

### 4.2 測度固定と総量保存を混同すると何が起きるか

固定した標準平坦トーラス $(\mathbb R/2\pi\mathbb Z)^n$ で非定数の滑らかな $f$ とし、総量1になるよう定数を加えておきます。$q=2\Delta f-|\nabla f|^2$、$\bar q=\int_M q\,dm$ とします。

計量を固定して $f(s)=f+s(q-\bar q)+c(s)$ と取ります。

$$
c(s)=\log\int_M e^{-f-s(q-\bar q)}dV_g
$$

とすれば全変分パラメータで総量1です。$c(0)=0$、$c'(0)=dc/ds|_{s=0}=-\int_M(q-\bar q)dm=0$ なので $v=q-\bar q$。[第一変分公式](#thm-pcp2-first-variation) の第二積分は

$$
-\int_M(q-\bar q)q\,dm=-\int_M(q-\bar q)^2dm.
$$

例えば $f=a\cos x^1+\text{定数}$（$a\ne0$）なら $q=-2a\cos x^1-a^2\sin^2x^1$ は非定数で、導関数は負です。総量保存だけで第二積分を落としたり、任意の総量保存変分に単調性を主張したりできないことが分かります。

## 5. 演習

<a id="ex-pcp2-a01"></a>
### PCP2-A01 測度を固定する変分

- Level: A

滑らかな閉 $n$ 次元 Riemann 多様体で $g(s)=e^{2s}g$、$f(s)=f+ns$ とする。測度が固定されることを示し、$h,H,v$ を求めよ。

<!-- solution-start -->
固定座標で計量行列は $e^{2s}G$ です。[体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) から、行列式は $e^{2ns}$ 倍、体積要素はその平方根 $e^{ns}$ 倍です。従って

$$
e^{-f(s)}dV_{g(s)}=e^{-f-ns}e^{ns}dV_g=dm.
$$

$s=0$ で $h=2g$、トレースは $H=2g^{ij}g_{ij}=2n$、$v=n$。よって $H/2-v=n-n=0$ です。
<!-- solution-end -->

<a id="ex-pcp2-a02"></a>
### PCP2-A02 共形変分の曲率

- Level: A

$g(s)=e^{2s\psi}g$ とし、$\psi$ は滑らかな実関数とする。$s=0$ でスカラー曲率の変分を求めよ。

<!-- solution-start -->
点を固定して $e^{2s\psi}$ を $s$ で微分すると、$s=0$ で $h=2\psi g$、$H=2n\psi$ です。[一般の計量変分におけるスカラー曲率](#prop-pcp2-scalar-variation) に代入します。

第一項は $-\langle h,\operatorname{Ric}\rangle=-2\psi R$ です。計量両立性から

$$
\nabla_i h^{ik}=2\nabla^k\psi,\qquad
\nabla_k\nabla_i h^{ik}=2\Delta\psi.
$$

最後の項は $-\Delta H=-2n\Delta\psi$ です。従って

$$
\partial_sR|_0=-2\psi R-2(n-1)\Delta\psi.
$$
<!-- solution-end -->

<a id="ex-pcp2-a03"></a>
### PCP2-A03 重み付き部分積分

- Level: A

滑らかな閉 Riemann 多様体で $f,w$ を滑らかな実関数とする。$\int_M \Delta w\,e^{-f}dV_g$ を一階微分の積分に直せ。

<!-- solution-start -->
[Riemann多様体の発散定理](../../GA/GA1/index.md#thm-ga1-divergence) を $e^{-f}\nabla w$ に適用します。閉多様体なので発散の積分は零です。積の微分は

$$
\operatorname{div}(e^{-f}\nabla w)
=e^{-f}\Delta w-e^{-f}\langle\nabla f,\nabla w\rangle.
$$

従って

$$
\int_M\Delta w\,dm=\int_M\langle\nabla f,\nabla w\rangle\,dm.
$$

固定体積だけの場合と異なり右辺は一般に零ではありません。
<!-- solution-end -->

<a id="ex-pcp2-a04"></a>
### PCP2-A04 負の曲率の場合

- Level: A

滑らかな連結閉 $n$ 次元 Riemann 多様体 $(M,g_0)$ で $\operatorname{Ric}(g_0)=-g_0$ とする。$g(t)=(1+2t)g_0$、$t\ge0$ とし、一様な総量1の密度を取る。F とその導関数を求めよ。

<!-- solution-start -->
[Einstein 計量からの定数倍解](../../RFL/RFL1/index.md#prop-rfl1-einstein-flow) によりこれは Ricci フローです。$b=1+2t$ とすると $\operatorname{Ric}=-g/b$、$R=-n/b$。密度の対数は空間定数なので勾配は零、重みの積分は1です。定義より $\mathcal F=-n/b$、$b'=db/dt=2$ なので

$$
\mathcal F'=\frac{d}{dt}\mathcal F(g(t),f(t))
=\frac{nb'}{b^2}=\frac{2n}{(1+2t)^2}>0.
$$

Ricci の成分二乗和は $n/b^2$ であり、[単調性公式](#thm-pcp2-monotonicity) と一致します。一様密度は $u=b^{-n/2}/V_0$ なので、$\partial_tu=-(n/2)(b'/b)u=-nu/b=Ru$、空間 Laplacian は零です。
<!-- solution-end -->

<a id="ex-pcp2-b01"></a>
### PCP2-B01 尺度と第一変分

- Level: B

$g(s)=e^{2s}g$、$f(s)=f+ns$ とする。F の尺度変化を直接求め、第一変分公式と照合せよ。

<!-- solution-start -->
[A01 の計算](#ex-pcp2-a01) で測度は固定です。空間的に一定の倍率なので [曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により接続は不変で、Ricci の2共変成分も不変です（多様体が非連結なら成分ごとに適用します）。逆計量は $e^{-2s}$ 倍なのでスカラー曲率と勾配の二乗はともに $e^{-2s}$ 倍です。従って $\mathcal F(s)=e^{-2s}\mathcal F(0)$、導関数は $-2\mathcal F(0)$。

[第一変分公式](#thm-pcp2-first-variation) の測度固定の場合に $h=2g$ を代入すると

$$
\partial_s\mathcal F|_0=-2\int_M(R+\Delta f)\,dm.
$$

[A03 の重み付き部分積分](#ex-pcp2-a03) で $w=f$ と取ると $\int_M\Delta f\,dm=\int_M|\nabla f|^2dm$。従って $-2\mathcal F(0)$ に一致します。
<!-- solution-end -->

<a id="ex-pcp2-b02"></a>
### PCP2-B02 固定計量で密度だけを変える

- Level: B

滑らかな閉 Riemann 多様体で $\int_M e^{-f}dV_g=1$ とする。任意の滑らかな実関数 $\eta$ に対し $f(s)=f+s\eta+c(s)$ を総量1となるよう規格化せよ。$Q=R+2\Delta f-|\nabla f|^2$ と置き、第一変分を $\eta$ と $Q$ の重み付き平均を使って表せ。

<!-- solution-start -->
総量は $e^{-c(s)}\int_M e^{-f-s\eta}dV_g$ なので

$$
c(s)=\log\int_M e^{-f-s\eta}dV_g.
$$

積分は正で滑らか、$c(0)=0$。対数微分により $c'(0)=dc/ds|_{s=0}=-\int_M\eta\,dm=-\bar\eta$ と書けます。従って $h=0$、$v=\eta-\bar\eta$。 [第一変分公式](#thm-pcp2-first-variation) から

$$
\partial_s\mathcal F|_0=-\int_M(\eta-\bar\eta)Q\,dm.
$$

$\bar Q=\int_M Q\,dm$ とすれば $\int_M(\eta-\bar\eta)dm=0$ なので

$$
\partial_s\mathcal F|_0=-\int_M(\eta-\bar\eta)(Q-\bar Q)\,dm.
$$

任意の総量保存変分で導関数が零なら $\eta=Q$ と選んで二乗積分が零です。連続性と重みの正値性により $Q$ は全点で定数です。逆も式から従います。
<!-- solution-end -->

<a id="ex-pcp2-b03"></a>
### PCP2-B03 平坦トーラス上の非一様密度

- Level: B

標準平坦トーラス $(\mathbb R/2\pi\mathbb Z)^n$、時間区間 $0\le t\le T$（$T>0$）で計量を固定し、$u=(2\pi)^{-n}(1+a(t)\cos x^1)$、$a(t)=a_0e^{t-T}$、$0<a_0<1$ とする。共役熱方程式を確認し、$f=-\log u$ の Hessian を求めて F の導関数が正であることを示せ。

<!-- solution-start -->
$a'=da/dt=a$ なので $\partial_tu=(2\pi)^{-n}a\cos x^1$、$\Delta u=-(2\pi)^{-n}a\cos x^1$。$R=0$ で [共役熱方程式](../PCP1/index.md#def-pcp1-conjugate-heat) を満たします。$0<a<1$ だから正で、余弦の一周期の積分が零なので総量1です。

$x=x^1$ と略記し、$f_x=\partial f/\partial x$、$f_{xx}=\partial^2 f/\partial x^2$ と書きます。ここでは時刻 $t$ を固定するので $a=a(t)$ は定数です。$f=n\log(2\pi)-\log(1+a\cos x)$ より、唯一の非零となり得る一階成分は $f_x=a\sin x/(1+a\cos x)$ です。分母は $1-a>0$ 以上であり、商の微分により

$$
f_{xx}=\frac{a\cos x(1+a\cos x)+a^2\sin^2x}{(1+a\cos x)^2}
=\frac{a\cos x+a^2}{(1+a\cos x)^2}.
$$

標準座標では計量行列が単位行列で、計量成分の空間微分はすべて零です。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) により接続係数は零です。従って Hessian の成分は二階偏微分そのもので、他成分は零です。$x=0$ で $f_{xx}=a/(1+a)>0$。[単調性公式](#thm-pcp2-monotonicity) の右辺は $2\int_M f_{xx}^2u\,dV_g$ で、連続性から正の近傍があるため厳密に正です。計量が固定されていても密度の変化だけで F は増加します。
<!-- solution-end -->

<a id="ex-pcp2-c01"></a>
### PCP2-C01 測度固定の最急増加方向と等号

- Level: C

滑らかな閉 Riemann 多様体上で $dm=e^{-f}dV_g$ を総量1とする。$A=\operatorname{Ric}+\nabla^2 f$、テンソルの重み付きノルムを $\|h\|_m^2=\int_M|h|^2dm$ とする。

1. 測度固定変分で $\|h\|_m=1$ とするとき、F の導関数の最大値と達成方向を求めよ。$A=0$ の場合も扱え。
2. Ricci フローと共役熱方程式の対に沿う変分が、この測度固定の方向とどのように関係するか説明せよ。
3. 単調性の等号が成立する時刻に $R+\Delta f=0$ であることを示し、$\mathcal F=0$ を導け。

<!-- solution-start -->
**第1問**：[第一変分公式](#thm-pcp2-first-variation) の測度固定の場合は

$$
D\mathcal F[h]=-\int_M\langle h,A\rangle\,dm.
$$

滑らかな対称テンソルの空間上で $(h,k)_m=\int_M\langle h,k\rangle dm$ は実内積です。双線形性と対称性は各点の内積から従い、$h\ne0$ なら連続性と正の重みにより $(h,h)_m>0$ です。従ってこの内積に [Cauchy--Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) を適用すると絶対値は $\|h\|_m\|A\|_m=\|A\|_m$ 以下です。

$\|A\|_m>0$ なら $h=-A/\|A\|_m$ と取るとノルム1、導関数は $\|A\|_m$ です。

$g(s)=g+sh$ と体積比による $f(s)$ の構成（第2節）でこの方向は実現します。

$\|A\|_m=0$ なら連続性により $A=0$ で全方向の導関数は零です。

**第2問**：[単調性公式の証明](#thm-pcp2-monotonicity) で求めた実際の変分は $h_0=-2\operatorname{Ric}$、$v_0=-\Delta f+|\nabla f|^2-R$ です。[微分同相方向の変分](#prop-pcp2-diffeomorphism) を加えると $h=-2A$、$v=-\Delta f-R$。$\operatorname{tr}_g h/2=v$ なので測度固定であり、$A\ne0$ なら第1問の最大方向と同じ向きです。

長さは $2\|A\|_m$ だから導関数は $2\|A\|_m^2$。$A=0$ なら方向も導関数も零です。

**第3問**：[単調性公式](#thm-pcp2-monotonicity) の等号条件から $A=0$。計量でトレースを取ると $R+\Delta f=0$。 [A03 の重み付き部分積分](#ex-pcp2-a03) に $w=f$ を入れて積分すると

$$
\mathcal F=\int_M(R+|\nabla f|^2)dm
=\int_M(R+\Delta f)dm=0.
$$

等号条件から直接従う結論であり、F の値が零という条件だけでテンソルが零とは言えません。
<!-- solution-end -->

## 6. 次の講義へ

曲率と対数密度の勾配を組み合わせると、第一変分は測度固定の下で一つのテンソル内積になり、Ricci フローの変分に微分同相方向を加えることで非負の平方積分が得られました。次講では時間尺度も変数に入れた W エントロピーを扱い、縮小する幾何に適した単調性公式を導きます。

参考：G. Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), 2002, §1（F汎関数の第一変分と Ricci フロー）。本講では閉多様体での滑らかな変分と正の共役熱密度に限って第一変分と単調性を導出しました。
