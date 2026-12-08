# RFL1 Ricciフロー・定曲率空間・積計量・スケール

## 1. 空間を固定して長さの測り方を動かす

RCGでは一つの計量を与え、曲率から距離や体積を比較しました。しかし、曲率が場所や方向によって異なる空間を、もっと扱いやすい幾何へ変形したい場合はどうすればよいでしょうか。Hamiltonの方法は、多様体そのものではなく計量を時間とともに変えることです。曲率の高い方向で長さの二乗を速く減らすという規則から、空間の変形を追います。

滑らかな境界なしの連結多様体 $M$ を固定し、次元を $n\ge2$ とします（積の因子としては1次元も扱います）。各時刻 $t$ の [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) $g(t)$ は、各点の接空間上の正定値対称双線形形式です。

時間に依存しない局所座標 $(x^1,\ldots,x^n)$ を取り、座標基底を $\partial_i=\partial/\partial x^i$ とします。計量成分は、この基底の二つのベクトルに計量を評価した値です。

$$
g_{ij}(t,x)=g(t)_x(\partial_i,\partial_j).
$$

$\partial_t g=\partial g/\partial t$ は点と接ベクトルを固定して時間微分した双線形形式です。固定した点 $p$ と $v,w\in T_pM$ では

$$
(\partial_t g)_p(v,w)=\frac{d}{dt}\bigl(g(t)_p(v,w)\bigr).
$$

左辺はテンソル場の時間偏微分、右辺は時間だけの実数値関数の常微分です。空間方向の微分 $\partial_i$ とは区別します。実数値関数 $c(t)$ の導関数は $c'(t)=dc/dt$ とも書きます。

曲率の符号は [GEO16の曲率作用素](../../GEO/GEO16/index.md#def-geo16-curvature) に従います。各時刻の正規直交基底を $e_1,\ldots,e_n$ とすると、[Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) は

$$
\operatorname{Ric}_g(Y,Z)=\sum_{i=1}^n g(R_g(e_i,Y)Z,e_i),
$$

$$
S_g=\sum_{i=1}^n\operatorname{Ric}_g(e_i,e_i).
$$

ここで $Y,Z$ は同じ点の接ベクトル、$R_g$ は計量 $g$ の曲率作用素、$S_g$ はスカラー曲率です（GEO16 の $\operatorname{Scal}$ と同じ量です）。[Ricci 曲率の対称性](../../GEO/GEO16/index.md#prop-geo16-ricci-symmetric) により、Ricci 曲率は対称な2共変テンソルなので、計量の時間微分と等置できます。

空間の大きさを保つための補正項を加えない、最も基本的な発展方程式を考えます。

<a id="def-rfl1-ricci-flow"></a>

<!-- formal-statement-start -->
> **定義（非正規化 Ricci フロー）**
>
> 滑らかな境界なしの多様体 $M$ 上の滑らかな Riemann 計量の族 $g(t)$ が、時間区間 $I$ の各時刻で

$$
\frac{\partial g(t)}{\partial t}=-2\operatorname{Ric}_{g(t)}
$$

> を満たすとき、非正規化 Ricci フローという。初期時刻を $0\in I$ とするときは初期計量 $g(0)=g_0$ を指定する。
<!-- formal-statement-end -->

以下、単に Ricci フローという場合はこの方程式を指します。時刻区間が端点を含むときはそこで片側の時間微分を取ります。

<!-- definition-example-start: def-rfl1-ricci-flow -->
**定義の確認**：例えば境界のない $\mathbb R^n$ の標準座標で、座標基底に双対な1形式 $dx^i$ を用いて $g(t)=\sum_{i=1}^n dx^i\otimes dx^i$ と置きます。$v=\sum_i v^i\partial_i$ なら $dx^i(v)=v^i$ なので

$$
g(t)(v,w)=\sum_{i=1}^n v^i w^i.
$$

これは対称で双線形です。計量成分 $g_{ij}$ は $i=j$ なら1、そうでなければ0であり、空間にも時間にも依存しません。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) の計量成分の微分が全て0なので接続係数は0です。[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) の微分項と積の項も0なので $R_g=0$ です。上の [Ricci 曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) の各項が0となり、$\operatorname{Ric}_g=0$ です。計量は滑らかで、任意の非零接ベクトル $v$ に対し $g(t)(v,v)=\sum_i(v^i)^2>0$。左辺も0なので全時刻で方程式を満たします。
<!-- definition-example-end -->

一般には固定した非零ベクトル $v$ に対し

$$
\frac{d}{dt}g(t)(v,v)=-2\operatorname{Ric}_{g(t)}(v,v).
$$

右辺が負ならその瞬間に長さの二乗は減少します。曲率そのものが減少するとは限りません。次の球面の計算では、長さが縮む一方で曲率は増大します。

## 2. 形を保ったまま縮小・拡大する解

各方向の曲率の縮約が計量に比例するなら、一つの倍率で計量全体を動かせそうです。そこでまず、その比例係数が空間的に一定となる計量を取り上げます。

<a id="def-rfl1-einstein-metric"></a>

<!-- formal-statement-start -->
> **定義（Einstein 計量）**
>
> Riemann 多様体 $(M,g_0)$ において、空間的に一定の実数 $\lambda$ が存在し

$$
\operatorname{Ric}_{g_0}=\lambda g_0
$$

> が全ての点で成り立つとき、$g_0$ を Einstein 計量という。$\lambda$ はその比例定数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl1-einstein-metric -->
**定義の確認**：例えばすべての点の二次元接平面で同じ定数 $k$ を [断面曲率](../../GEO/GEO16/index.md#def-geo16-sectional-curvature) に持つ $n\ge2$ 次元の Riemann 計量を考えます。以下、平面の断面曲率を $K$ と書き、定断面曲率の場合は $K=k$ です。[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) により

$$
\operatorname{Ric}_{g_0}=(n-1)k g_0.
$$

これは全点の双線形形式の等式であり、$\lambda=(n-1)k$ は空間的に一定です。よって Einstein 計量の条件を満たします。特に単位球面では $k=1$ なので $\lambda=n-1$ です。
<!-- definition-example-end -->

計量の倍率を $c(t)$ とし、初期値を $c(0)=1$ にします。計量が正定値であるためには $c(t)>0$ が必要です。この形の解では、各時刻に [曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) を適用するのが鍵となります。Ricci 曲率は2共変テンソルとしては倍率を変えても同じです。

<a id="prop-rfl1-einstein-flow"></a>

<!-- formal-statement-start -->
> **命題（Einstein 計量からの定数倍解）**
>
> $(M,g_0)$ を連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体とし、$\operatorname{Ric}_{g_0}=\lambda g_0$ を満たす定数 $\lambda\in\mathbb R$ が存在するとする。$t\ge0$ で $1-2\lambda t>0$ の範囲において

$$
g(t)=(1-2\lambda t)g_0
$$

> は初期計量 $g_0$ からの Ricci フローである。また、初期倍率1の定数倍解はこの式に限られる。
<!-- formal-statement-end -->

比例係数が正なら有限時間で倍率が0へ向かい、負なら倍率が増大します。証明では、時間ごとに定数倍変換を使うことで、未知の計量についての方程式が一変数の常微分方程式になります。

<!-- proof-start -->
### 証明

$g(t)=c(t)g_0$ と置き、$c(t)>0$ と仮定します。このとき計量の滑らかさと正定値性は $g_0$ と正の滑らかな倍率から従います。各固定時刻で $c(t)$ は空間的に一定です。[曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) を $g=g_0$、$h=c(t)g_0$ に適用すると

$$
\operatorname{Ric}_{g(t)}=\operatorname{Ric}_{g_0}=\lambda g_0.
$$

左辺の時間微分は $c'(t)g_0$ です。[Ricci フローの方程式](#def-rfl1-ricci-flow) に代入し、

$$
c'(t)g_0=-2\lambda g_0
$$

を得ます。非零接ベクトル $v$ に両辺を評価すれば $g_0(v,v)>0$ なので割ることができ、

$$
c'(t)=-2\lambda,\qquad c(0)=1.
$$

両辺を $0$ から $t$ まで積分すると

$$
c(t)-c(0)=\int_0^t c'(u)\,du=-2\lambda t.
$$

初期条件 $c(0)=1$ を使います。従って任意の定数倍解はこの式となります。逆にこの $c(t)$ を選べば、正値の時間範囲で滑らかな計量を定め、上の代入を逆に辿って方程式と初期条件を満たします。
<!-- proof-end -->

この一意性は定数倍という形に制限したものです。任意の初期計量についての短時間存在と一意性は第6講で扱います。

### 2.1 丸い球面はいつ消滅するか

半径 $a>0$ の標準球面の計量を単位球面上へ移して考えます。単位 $n$ 次元球面の標準計量を $g_{\mathrm{unit}}$ とします。写像 $p\mapsto ap$ の微分は接ベクトルを $a$ 倍するので、[計量の引き戻し](../../GEO/GEO12/index.md#def-geo12-isometry) により初期計量は

$$
g_0=a^2g_{\mathrm{unit}}
$$

となります。球面は連結・完備で境界がありません。単位球面の断面曲率は1なので、[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により初期断面曲率は $1/a^2$ です。

[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) による比例定数は $\lambda=(n-1)/a^2$ です。[定数倍解](#prop-rfl1-einstein-flow) に代入すると

$$
g(t)=\bigl(a^2-2(n-1)t\bigr)g_{\mathrm{unit}}.
$$

その半径 $a(t)$ と正定値性が失われる時刻 $T$ は

$$
a(t)=\sqrt{a^2-2(n-1)t},\qquad
T=\frac{a^2}{2(n-1)}.
$$

[計量の定数倍と球体積比](../../RCG/RCG4/index.md#prop-rcg4-volume-scaling) で長さの倍率は $a(t)/a$、体積の倍率はその $n$ 乗です。固定した曲線の長さは0へ向かいますが、[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により

$$
K(t)=\frac{1}{a^2-2(n-1)t},\qquad
S(t)=\frac{n(n-1)}{a^2-2(n-1)t}.
$$

例えば $n=3$、$a=2$ なら $T=1$、$K(t)=1/[4(1-t)]$。$t=3/4$ で半径は1、曲率は1です。$t\uparrow T$ では断面曲率が発散し、計量は0テンソルに近づくため正定値な滑らかな計量としてこの解を時刻 $T$ まで延長できません。点集合としての多様体が消えるのではなく、距離を測る計量が退化するという意味です。

### 2.2 負曲率と零曲率

完備な定断面曲率 $-1$ の計量 $g_0$ では、[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から $\lambda=-(n-1)$ です。[定数倍解](#prop-rfl1-einstein-flow) は

$$
g(t)=(1+2(n-1)t)g_0,\qquad
K(t)=-\frac{1}{1+2(n-1)t}.
$$

この明示解はすべての $t\ge0$ で正定値です。曲率は負のまま絶対値が減少します。$\lambda=0$ の Einstein 計量なら $g(t)=g_0$ です。したがって Ricci 曲率が0であることと、全ての断面曲率が0であることは区別して扱う必要があります。

## 3. 積計量では各因子が別々に動く

球面と直線を組み合わせると、球面方向だけが縮む空間を作れます。二つの多様体 $M_1,M_2$ の積では接空間を二因子の接空間の直和として扱い、計量 $g_1\oplus g_2$ を

$$
(g_1\oplus g_2)((X,U),(Y,V))
=g_1(X,Y)+g_2(U,V)
$$

と書きます。両因子の計量が滑らか、対称、双線形なので、その和もこれらを満たします。非零ベクトルでは少なくとも一因子が非零なので和は正となります。従って Riemann 計量です。これは [RCG1の積の曲率計算](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) で用いた計量です。そこで得た曲率作用素の因子分解を使えば、Ricci 曲率も因子別に計算できます。

<a id="prop-rfl1-product-flow"></a>

<!-- formal-statement-start -->
> **命題（Ricci フローの直積解）**
>
> 境界なしの Riemann 多様体 $M_1,M_2$ 上の滑らかな計量族 $g_1(t),g_2(t)$ を共通の時間区間 $I$ 上で考える。積計量の族

$$
g(t)=g_1(t)\oplus g_2(t)
$$

> が Ricci フローであることと、各因子の計量族がそれぞれ Ricci フローの方程式を満たすことは同値である。
<!-- formal-statement-end -->

曲率作用素を求め直す必要はありません。積計量の曲率作用素を二因子の作用素へ分け、正規直交基底で縮約します。

<!-- proof-start -->
### 証明

各時刻を固定して、[積の曲率作用素の因子分解](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) を用います。点 $(p,q)$ で各因子の正規直交基底を $(e_i)_{i=1}^{m}$、$(f_\alpha)_{\alpha=1}^{\ell}$ とします。ここで $m,\ell$ は因子の次元です。積計量に対し $(e_i,0),(0,f_\alpha)$ が正規直交基底となります。

任意の接ベクトル $(Y,V),(Z,W)$ に [Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) を適用します。曲率作用素を $R_1,R_2$ とすると、第一因子側の基底を縮約する項は

$$
g(R((e_i,0),(Y,V))(Z,W),(e_i,0))
=g_1(R_1(e_i,Y)Z,e_i).
$$

第二因子側の基底については

$$
g(R((0,f_\alpha),(Y,V))(Z,W),(0,f_\alpha))
=g_2(R_2(f_\alpha,V)W,f_\alpha).
$$

それぞれを全ての $i,\alpha$ について足せば

$$
\operatorname{Ric}_g((Y,V),(Z,W))
=\operatorname{Ric}_{g_1}(Y,Z)+\operatorname{Ric}_{g_2}(V,W).
$$

他方、積計量の時間微分は固定した接ベクトルに対して

$$
(\partial_tg)((Y,V),(Z,W))
=(\partial_tg_1)(Y,Z)+(\partial_tg_2)(V,W).
$$

従って各因子の [Ricci フローの方程式](#def-rfl1-ricci-flow) が成立すれば、和を取って積の方程式が成立します。逆に積の方程式で $V=W=0$ と置くと第一因子の方程式、$Y=Z=0$ と置くと第二因子の方程式が従います。
<!-- proof-end -->

### 3.1 円柱の半径と曲率

$m\ge2$ として $S^m\times\mathbb R$ 上で初期計量を $a^2g_{\mathrm{unit}}\oplus dz^2$ とします。$dz^2$ は $dz\otimes dz$ の略で、直線の計量です。直線は座標 $z$ における接続係数が0なので曲率も0です。[定数倍解](#prop-rfl1-einstein-flow) と [直積解](#prop-rfl1-product-flow) より

$$
g(t)=A(t)g_{\mathrm{unit}}\oplus dz^2,\qquad
A(t)=a^2-2(m-1)t.
$$

時間範囲は $0\le t<T=a^2/[2(m-1)]$ です。球面の半径は $\sqrt{A(t)}$、直線方向の長さは不変です。[積の曲率計算](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) から、球面に含まれる接平面の断面曲率は $1/A(t)$、直線方向と球面方向で張られる平面の曲率は0です。球面側の正規直交基底を $e_1,\ldots,e_m$、直線側の単位ベクトルを $e_{m+1}$ とします。[Ricci 曲率・スカラー曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) では、各 $i\le m$ について他の $m-1$ 個の球面方向だけが寄与します。直線方向の寄与は0なので

$$
\operatorname{Ric}_g(e_i,e_i)=\frac{m-1}{A(t)}\quad(1\le i\le m),
\qquad \operatorname{Ric}_g(e_{m+1},e_{m+1})=0,
$$

$$
S(t)=\frac{m(m-1)}{A(t)}.
$$

例えば $m=2$、$a=2$ なら $T=2$ です。$t=1$ で球面方向の半径は $\sqrt2$、断面曲率は $1/2$、スカラー曲率は1。直線方向は縮みません。球面と同様に有限時間で曲率が発散しますが、全方向が同じ速さで縮むわけではありません。

この積は、初期球面方向の非零ベクトルに対する Ricci 曲率の比例係数が $(m-1)/a^2$、直線方向では0なので、[Einstein 計量](#def-rfl1-einstein-metric) ではありません。一つの倍率では表せない解を因子別に構成できました。

## 4. 空間と時間を一緒に拡大する

曲率が大きい時刻の周囲を拡大して観察するには、計量の倍率だけでなく時間の目盛も変える必要があります。[計量の定数倍と距離](../../RCG/RCG4/index.md#prop-rcg4-volume-scaling) および [曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により、計量を $c>0$ 倍すると長さは $\sqrt c$ 倍になり、断面曲率とスカラー曲率は $1/c$ 倍になります。一方で Ricci 曲率を2共変テンソルとして見ると変わりません。この不一致を時間の取り直しで調整します。

<a id="prop-rfl1-parabolic-scaling"></a>

<!-- formal-statement-start -->
> **命題（Ricci フローの放物スケール変換）**
>
> $I$ を時間区間とし、連結な境界なしの $n\ge2$ 次元 Riemann 多様体上の Ricci フロー $g(t)$ が各時刻で完備であるとする。$t_0\in I$ と定数 $c>0$ を選ぶ。新しい時刻 $s$ の範囲を

$$
J=\{s\in\mathbb R:t_0+s/c\in I\}
$$

> とすると

$$
\widetilde g(s)=c\,g(t_0+s/c)
$$

> は $J$ 上の Ricci フローである。
<!-- formal-statement-end -->

証明の核心は時間微分で生じる $1/c$ が計量の倍率 $c$ を打ち消すことです。

<!-- proof-start -->
### 証明

$t=t_0+s/c$ と置くと $dt/ds=1/c$ です。正値の倍率 $c$ により $\widetilde g(s)$ は滑らかで正定値です。時間微分の連鎖律と [Ricci フローの方程式](#def-rfl1-ricci-flow) から

$$
\frac{\partial \widetilde g}{\partial s}
=c\frac{\partial g}{\partial t}(t)\frac{dt}{ds}
=\frac{\partial g}{\partial t}(t)
=-2\operatorname{Ric}_{g(t)}.
$$

さらに [曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) を固定時刻 $t$ で適用すると

$$
\operatorname{Ric}_{c g(t)}=\operatorname{Ric}_{g(t)}.
$$

従って $\partial_s\widetilde g=-2\operatorname{Ric}_{\widetilde g}$ となります。$s$ の範囲を $J$ としたので元の計量が定義されない時刻は使用していません。
<!-- proof-end -->

このように長さを $b=\sqrt c$ 倍すると、時間間隔は $b^2$ 倍になります。この長さと時間の関係が放物型方程式に共通する尺度なので、放物スケールと呼ばれます。

例えば単位2次元球面の明示解 $g(t)=(1-2t)g_{\mathrm{unit}}$、$0\le t<1/2$ を考えます。時刻 $t_0=3/8$ における断面曲率は4なので $c=4$ を選びます。[放物スケール変換](#prop-rfl1-parabolic-scaling) に代入すると

$$
\widetilde g(s)=4(1-2(3/8+s/4))g_{\mathrm{unit}}
=(1-2s)g_{\mathrm{unit}}.
$$

時間範囲は $0\le3/8+s/4<1/2$、すなわち $-3/2\le s<1/2$。新しい時刻0では断面曲率が1です。元の残り時間 $1/8$ は新しい時刻では $1/2$ になりました。曲率の大きさと時刻の幅を同時に揃える手法を、後の特異点解析に用います。

計量だけを $c$ 倍した族 $h(t)=cg(t)$ は一般には解になりません。[Ricci フローの方程式](#def-rfl1-ricci-flow) と [Ricci 曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) から

$$
\partial_t h=c\partial_t g=-2c\operatorname{Ric}_g,\qquad
-2\operatorname{Ric}_h=-2\operatorname{Ric}_g.
$$

したがって、$c\ne1$ かつ Ricci 曲率が0でない場所では一致しません。

## 5. 演習

<a id="ex-rfl1-a01"></a>
### RFL1-A01 固定ベクトルの長さの変化

- Level: A

Ricci フローのある時刻と点で、固定した接ベクトル $v$ の長さが2、$\operatorname{Ric}_g(v,v)=6$ であるとする。その時刻で長さの二乗と長さ自体の時間微分を求めよ。

<!-- solution-start -->
[方程式](#def-rfl1-ricci-flow) を $(v,v)$ に評価します。$L(t)=\sqrt{g(t)(v,v)}$ と書くと

$$
\frac{d}{dt}L^2=-2\operatorname{Ric}_g(v,v)=-12.
$$

長さはその時刻で2なので正です。$L'=dL/dt$ と書き、連鎖律を用いると

$$
\frac{d}{dt}(L(t)^2)=2L(t)L'(t)=-12.
$$

従って $L'=-12/(2\cdot2)=-3$ です。ベクトルを固定したため、ベクトル自体の時間微分は生じません。
<!-- solution-end -->

<a id="ex-rfl1-a02"></a>
### RFL1-A02 四次元球面の消滅時刻

- Level: A

半径3の標準4次元球面から始まる定数倍解について、計量が正定値である時間範囲と、$t=1$ における半径・断面曲率・スカラー曲率を求めよ。

<!-- solution-start -->
[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) に $n=4,k=1/9$ を入れると $\lambda=3/9=1/3$。[定数倍解](#prop-rfl1-einstein-flow) は

$$
g(t)=(1-2t/3)9g_{\mathrm{unit}}
=(9-6t)g_{\mathrm{unit}}.
$$

$9-6t>0$ より $0\le t<3/2$。$t=1$ で倍率は3なので半径は $\sqrt3$、断面曲率は $1/3$ です。[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から $S=4\cdot3/3=4$ です。
<!-- solution-end -->

<a id="ex-rfl1-a03"></a>
### RFL1-A03 負の定断面曲率

- Level: A

連結完備な境界なしの3次元多様体上の定断面曲率 $-2$ の計量 $g_0$ から始まる定数倍解を求め、$t=1/4$ での曲率を計算せよ。

<!-- solution-start -->
[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から $\lambda=(3-1)(-2)=-4$。[定数倍解](#prop-rfl1-einstein-flow) を適用すると

$$
g(t)=(1+8t)g_0.
$$

正の倍率なので全ての $t\ge0$ に存在します。[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) から $K(t)=-2/(1+8t)$。指定時刻では倍率が $1+2=3$ なので $K=-2/3$、スカラー曲率は $3\cdot2(-2/3)=-4$ です。
<!-- solution-end -->

<a id="ex-rfl1-a04"></a>
### RFL1-A04 円柱の二種類の接平面

- Level: A

$S^3\times\mathbb R$ 上の初期計量を $16g_{\mathrm{unit}}\oplus dz^2$ とする。直積解が存在する時間範囲と、$t=3$ での球面方向および混合平面の断面曲率、スカラー曲率を求めよ。

<!-- solution-start -->
[定数倍解](#prop-rfl1-einstein-flow) と [直積解](#prop-rfl1-product-flow) により

$$
g(t)=(16-4t)g_{\mathrm{unit}}\oplus dz^2.
$$

$16-4t>0$ より $0\le t<4$。$t=3$ では球面計量の倍率は4、半径は2です。[積の曲率計算](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) から球面の接平面では $K=1/4$、混合平面では0です。正規直交基底の6個の平面のうち、球面内の3個だけが $1/4$ なので [スカラー曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) から $S=2\cdot3/4=3/2$ となります。
<!-- solution-end -->

<a id="ex-rfl1-b01"></a>
### RFL1-B01 空間倍率と時間倍率の必要条件

- Level: B

連結な境界なしの $n\ge2$ 次元多様体上の各時刻で完備な Ricci フロー $g(t)$ から $h(s)=c g(t_0+ds)$ を作る。$c,d>0$ とする。元の時間区間に収まる新しい時刻の範囲で、少なくとも一つの対応する時刻・点で Ricci 曲率が非零なら、$h$ が解であるための必要十分条件は $cd=1$ であることを示せ。

<!-- solution-start -->
$t=t_0+ds$ とします。連鎖律と [方程式](#def-rfl1-ricci-flow) により

$$
\partial_s h=cd\,\partial_tg=-2cd\operatorname{Ric}_g.
$$

[定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により $\operatorname{Ric}_h=\operatorname{Ric}_g$ なので、$h$ の方程式と同値なのは

$$
(cd-1)\operatorname{Ric}_g=0
$$

が対象の全時刻・全点で成り立つことです。Ricci 曲率が非零の点で非零成分を一つ選べば $cd=1$ が必要です。逆に $cd=1$ なら等式は全点で成り立ち、正の倍率によって計量の条件も保たれます。Ricci 曲率が恒等的に0の場合はこの必要性はなく、任意の $c,d>0$ で静止解となります。
<!-- solution-end -->

<a id="ex-rfl1-b02"></a>
### RFL1-B02 二つの球面の異なる縮小速度

- Level: B

$S^2\times S^3$ の初期計量を $4g_{\mathrm{unit},2}\oplus 9g_{\mathrm{unit},3}$ とする。ここで添字は球面の次元を表す。直積解と最初に計量が退化する時刻、その直前における第二因子の半径の極限を求めよ。また、初期計量が Einstein 計量かを判定せよ。

<!-- solution-start -->
[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から初期の比例係数は第一因子で $1/4$、第二因子で $2/9$ です。[定数倍解](#prop-rfl1-einstein-flow) を各因子に適用して [直積解](#prop-rfl1-product-flow) を作ると

$$
g(t)=(4-2t)g_{\mathrm{unit},2}\oplus(9-4t)g_{\mathrm{unit},3}.
$$

二つの倍率が正である条件は $t<2$ と $t<9/4$ なので、共通の範囲は $0\le t<2$ です。$t\uparrow2$ で第一因子の倍率は0、第二因子は $9-8=1$ なので半径は1に近づきます。

積の Ricci 曲率は [直積解の証明](#prop-rfl1-product-flow) で求めたように因子別の縮約の和です。第一因子の非零ベクトルで比例定数を判定すると $1/4$、第二因子の非零ベクトルでは $2/9$ が必要です。異なる定数なので [Einstein 計量の条件](#def-rfl1-einstein-metric) は満たしません。
<!-- solution-end -->

<a id="ex-rfl1-b03"></a>
### RFL1-B03 曲率と残り時間の正規化

- Level: B

半径 $a>0$ の標準 $n\ge2$ 次元球面から始まる定数倍解を $g(t)$ とし、$0<t_0<T=a^2/[2(n-1)]$ とする。時刻 $t_0$ の断面曲率を $c$ として放物スケール変換した解を求めよ。新しい時刻の範囲と曲率が1になる時刻、残り時間を示せ。

<!-- solution-start -->
[定数倍解](#prop-rfl1-einstein-flow) と球面の曲率から

$$
A=a^2-2(n-1)t_0>0,\qquad c=1/A.
$$

[放物スケール変換](#prop-rfl1-parabolic-scaling) では $t=t_0+s/c=t_0+As$ です。従って

$$
\begin{aligned}
\widetilde g(s)
&=A^{-1}\bigl(a^2-2(n-1)(t_0+As)\bigr)g_{\mathrm{unit}}\\
&=(1-2(n-1)s)g_{\mathrm{unit}}.
\end{aligned}
$$

元の時刻の条件 $0\le t_0+As<T$ を解くと $-t_0/A\le s<(T-t_0)/A$。$A=2(n-1)(T-t_0)$ なので右端は $1/[2(n-1)]$ です。$s=0$ の倍率は1、断面曲率も1。正規化後の残り時間は $1/[2(n-1)]$ であり、元の半径や観察時刻に依存しません。
<!-- solution-end -->

<a id="ex-rfl1-c01"></a>
### RFL1-C01 球面と円柱の特異時刻近くを比較する

- Level: C

$M=S^m\times\mathbb R$、$m\ge2$、$a>0$ とし、円柱解 $g(t)=A(t)g_{\mathrm{unit}}\oplus dz^2$ を考える。$A(t)=a^2-2(m-1)t$、$0\le t<T=a^2/[2(m-1)]$ とする。$t_j\uparrow T$（各 $t_j\ge0$）、$c_j=1/A(t_j)$ と置く。

1. $\widetilde g_j(s)=c_jg(t_j+s/c_j)$ の計量と時間範囲を求めよ。
2. 写像 $F_j(p,y)=(p,y/\sqrt{c_j})$ を使い、引き戻した計量を計算せよ。
3. 時刻0での新しい円柱の断面曲率、スカラー曲率を求め、同次元の断面曲率1の球面と比較せよ。

<!-- solution-start -->
(1) $A_j=A(t_j)>0$ と略記します。[放物スケール変換](#prop-rfl1-parabolic-scaling) を適用すると $1/c_j=A_j$ なので球面の係数は

$$
c_j A(t_j+s/c_j)
=c_j A_j-2(m-1)s=1-2(m-1)s.
$$

従って

$$
\widetilde g_j(s)=(1-2(m-1)s)g_{\mathrm{unit}}\oplus c_j dz^2.
$$

元の時間条件 $0\le t_j+A_js<T$ と $A_j=2(m-1)(T-t_j)$ から

$$
-t_j/A_j\le s<\frac{1}{2(m-1)}.
$$

$t_j\to T>0$、$A_j\to0$ なので左端は $-\infty$ へ向かいます。

(2) $F_j$ は正の定数による直線座標変換なので滑らかな逆写像 $(p,z)\mapsto(p,\sqrt{c_j}z)$ を持ちます。球面座標は不変です。直線座標 $z=y/\sqrt{c_j}$ の導関数は $dz/dy=1/\sqrt{c_j}$ なので、接ベクトル $(X,u\partial_y)$ は微分 $dF_j$ によって $(X,(u/\sqrt{c_j})\partial_z)$ に移ります。1形式の引き戻しは接ベクトルにこの微分を作用させて評価するため

$$
(F_j^*dz)(X,u\partial_y)=u/\sqrt{c_j}
=(dy/\sqrt{c_j})(X,u\partial_y).
$$

つまり $F_j^*dz=dy/\sqrt{c_j}$ です。よって [Riemann 等長写像の定義にある引き戻しの式](../../GEO/GEO12/index.md#def-geo12-isometry) を接ベクトルへ適用して

$$
c_jF_j^*(dz^2)=c_j(dy/\sqrt{c_j})^2=dy^2.
$$

全体は

$$
F_j^*\widetilde g_j(s)
=(1-2(m-1)s)g_{\mathrm{unit}}\oplus dy^2.
$$

この式は $j$ に依存しません。任意の固定した $s<1/[2(m-1)]$ では十分大きい $j$ について定義され、同じ円柱計量になります。

(3) 時刻0では球面因子は単位球面です。[積の曲率計算](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) により球面方向の接平面で $K=1$、直線方向と球面方向で張られる混合平面で $K=0$ です（任意の傾いた平面がこの二種類に限られるわけではありません）。球面方向の Ricci 成分はそれぞれ $m-1$、直線方向は0。よって

$$
S_{\mathrm{cylinder}}=m(m-1).
$$

全次元は $m+1$ です。同次元で断面曲率1の球面は [定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) によって

$$
S_{\mathrm{sphere}}=(m+1)m.
$$

円柱は曲率を正規化しても直線方向の混合平面の曲率が0のままです。球面と円柱はともに有限時間で曲率が発散しますが、正規化して得られる幾何は異なります。
<!-- solution-end -->

## 6. まとめと次講

- Ricci フローは多様体を固定し、曲率の縮約によって計量を時間発展させます。
- Einstein 計量からは倍率の一次式で明示解が得られ、球面は有限時間で縮小し、負の定断面曲率空間は拡大します。
- 積計量では因子ごとに発展し、円柱は全方向が一様には縮みません。
- 計量を $c$ 倍する際に時間間隔も $c$ 倍すると、同じ方程式を満たします。

次講では計量が時間とともに変わるとき、逆計量・体積要素・接続をどのように微分するかを調べます。これが曲率そのものの発展方程式を導く準備になります。

## 参考文献

- P. Topping, [Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/), Cambridge University Press, 2006, §1.2（例と特殊解）、§2.2（Einstein 計量）。
