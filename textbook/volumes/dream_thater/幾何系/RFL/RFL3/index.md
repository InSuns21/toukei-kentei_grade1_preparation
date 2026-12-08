# RFL3 曲率テンソル・Ricci・スカラー曲率の発展

前提：[RFL2 逆計量・体積要素・接続の変分](../RFL2/index.md)、[RCG1 曲率テンソル・Ricci・断面曲率の規約と次元3の恒等式](../../RCG/RCG1/index.md)。

## 1. 接続の変化から曲率の変化へ

前講の[Riemann 計量族の接続変分](../RFL2/index.md#prop-rfl2-connection-variation)によって計量の変化を接続の変化に変換できました。今度は曲率の変化を計算します。曲率が空間的に一様なら普通の微分方程式ですが、一般には場所による変化もあるため、二階の空間微分が現れます。さらに計量自身が曲率によって動くため、曲率同士の積が現れます。

境界なしの滑らかな $n$ 次元多様体（$n\ge2$）上の開時間区間 $I$ における滑らかな[非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow)を考えます。存在を仮定して発展式を求めます。存在定理はまだ使いません。

[曲率作用素・Riemann 曲率テンソル](../../GEO/GEO16/index.md#def-geo16-curvature)の符号を維持し、添字順を次で固定します。

$$
P_{ijkl}=g(R(e_i,e_j)e_l,e_k).
$$

固定座標では $e_i=\partial_i=\partial/\partial x^i$、一点の計算ではその時刻の正規直交基底を使います。添字は $1,\ldots,n$ を走り、明示的な和を除いて上下に一度ずつ現れる添字は Einstein の総和規約で縮約します。$g_{ij}=g(e_i,e_j)$、$g^{ij}$ はその逆行列の成分です。

$\partial_t=\partial/\partial t$ は空間点と時間に依存しない座標基底を固定した微分です。時間だけの関数 $c(t)$ では $c'=dc/dt=\partial_t c$ と書きます。時間とともに基底を動かす場合には基底の微分も加わるため、第5節で区別します。

GEO16 の添字順では $P_{ijkl}=R_{klij}$ です。[Riemann 曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)により、最初と最後の添字対それぞれで反対称、対の交換で対称です。[Ricci 曲率・スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)をそれぞれ $H$ と $S$ で表します。

$$
H_{jl}=g^{ik}P_{ijkl},\qquad S=g^{jl}H_{jl}.
$$

ここで $H$ は計量の変分ではなく Ricci 曲率です。[断面曲率の定義](../../GEO/GEO16/index.md#def-geo16-sectional-curvature)の分母 $g(e_i,e_i)g(e_j,e_j)-g(e_i,e_j)^2$ は直交単位ベクトル（$i\ne j$）なら1です。よって $P_{ijij}$ がその平面の断面曲率であり、単位球面では1です。

空間微分は各時刻の [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) $\nabla$ で行います。$\nabla_a$ は $e_a$ 方向の共変微分です。テンソル $T$ に対して二階共変微分の最初の二添字を縮約した演算を $\Delta T=g^{ab}\nabla_a\nabla_b T$ と書きます。

ここで二階微分には第一微分の微分方向の添字への接続も含めます。関数ならこれは Laplace 作用素で、Euclid 座標では二階偏微分の和です。以下、一点での縮約計算はその時刻の正規直交基底で行い、縮約添字の和を明示します。

## 2. 曲率の変分と空間微分の交換

時間に依存しない座標で [Christoffel 係数](../../GEO/GEO13/index.md#def-geo13-christoffel) $\Gamma^k_{ij}$（$\nabla_{\partial_i}\partial_j=\Gamma^k_{ij}\partial_k$）の時間変分を $A^k_{ij}=\partial_t\Gamma^k_{ij}$ とします。[Riemann 計量族の接続変分](../RFL2/index.md#prop-rfl2-connection-variation)でこれはテンソルであることを確かめました。

<a id="prop-rfl3-curvature-variation"></a>

<!-- formal-statement-start -->
> **命題（Riemann 曲率作用素の時間変分）**
>
> 滑らかな Riemann 計量族の固定座標において、接続の時間変分を $A^k_{ij}$ とする。このとき

$$
\partial_t R^k{}_{lij}
=\nabla_i A^k_{jl}-\nabla_j A^k_{il}.
$$

> 添字は $R(\partial_i,\partial_j)\partial_l=R^k{}_{lij}\partial_k$ の規約とする。
<!-- formal-statement-end -->

接続の空間微分と積を時間微分すると、接続の変分の共変微分が現れます。固定座標を使うのは時間微分と基底の変化を混ぜないためです。

<!-- proof-start -->
### 証明

[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate)から

$$
R^k{}_{lij}=\partial_i\Gamma^k_{jl}-\partial_j\Gamma^k_{il}
+\Gamma^k_{ia}\Gamma^a_{jl}-\Gamma^k_{ja}\Gamma^a_{il}.
$$

滑らかさにより微分を交換でき、積の微分により

$$
\partial_t R^k{}_{lij}=\partial_i A^k_{jl}-\partial_j A^k_{il}
+A^k_{ia}\Gamma^a_{jl}+\Gamma^k_{ia}A^a_{jl}
-A^k_{ja}\Gamma^a_{il}-\Gamma^k_{ja}A^a_{il}.
$$

一方、[テンソル場の共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate)を $A$ に適用すると

$$
\nabla_i A^k_{jl}=\partial_i A^k_{jl}+\Gamma^k_{ia}A^a_{jl}
-\Gamma^a_{ij}A^k_{al}-\Gamma^a_{il}A^k_{ja}.
$$

$i,j$ を交換した式を引くと、[捩率ゼロ](../../GEO/GEO13/index.md#def-geo13-torsion)による $\Gamma^a_{ij}=\Gamma^a_{ji}$ で第三項が消え、残る六項は時間微分の式と一致します。
<!-- proof-end -->

例えば $g(t)=c(t)g_0$（$c(t)>0$）なら変分は

$$
h=\partial_t g=c'g_0=(c'/c)g.
$$

[計量両立性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility)により $\nabla g=0$ で、$c'/c$ は空間的に一定なので $\nabla h=0$ です。

[Riemann 計量族の接続変分](../RFL2/index.md#prop-rfl2-connection-variation)に代入すれば $A=0$ です。すると1反変3共変の曲率成分は不変ですが、添字を下げた $P$ には計量の変化が残ります。

次に二階微分の順序を交換する道具を作ります。$m$ 共変テンソルは $m$ 個のベクトルを入力とする多重線形形式です。その微分は[テンソル場の共変微分](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative)に従い各入力の微分を補正します。

記号 $[\nabla_i,\nabla_j]$ は $\nabla_i\nabla_j-\nabla_j\nabla_i$ を表します。ベクトルに対する交換の差は曲率です。共変テンソルでは各入力方向に曲率が作用し、符号が反転します。

<a id="prop-rfl3-covariant-commutator"></a>

<!-- formal-statement-start -->
> **命題（共変テンソルの曲率交換公式）**
>
> Levi-Civita 接続を持つ Riemann 多様体上の滑らかな $m$ 共変テンソル $T$ に対し、二階共変微分の交換子は、正規直交基底で

$$
[\nabla_i,\nabla_j]T_{a_1\cdots a_m}
=-\sum_{s=1}^m\sum_b P_{ijba_s}
 T_{a_1\cdots a_{s-1}b a_{s+1}\cdots a_m}.
$$

> 左辺は二階共変微分の微分方向の差を表す。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

点の近傍でベクトル場 $v_1,\ldots,v_m$ を取り、関数 $f=T(v_1,\ldots,v_m)$ を作ります。[テンソル場の共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate)の積の規則を二回使います。

方向を $X,Y$ とすると、二階微分には $T$ の二階微分、$v_s$ の二階微分、異なる因子を一回ずつ微分する項が現れます。$X,Y$ の順を交換して引くと、最後の種類の項は同じ組が逆順で現れて消えます。

関数では [Lie 括弧の定義](../../GEO/GEO5/index.md#def-geo5-lie-bracket)から $XYf-YXf-[X,Y]f=0$ です。従って Lie 括弧方向の微分も引けば、

$$
0=(R(X,Y)T)(v_1,\ldots,v_m)
+\sum_s T(v_1,\ldots,R(X,Y)v_s,\ldots,v_m).
$$

ここで左のテンソルへの $R(X,Y)$ は接続の交換子から括弧方向を引いた作用です。捩率ゼロにより、成分では二階共変微分の反対称部分と一致します。実際、方向ベクトルの微分による差は $\nabla_XY-\nabla_YX=[X,Y]$ となります。

正規直交基底において $R(e_i,e_j)e_{a_s}=\sum_b P_{ijba_s}e_b$ を代入し、第二項を移項すれば公式です。
<!-- proof-end -->

単位球面上で $i=1,j=2$ とすると $R(e_1,e_2)e_2=e_1$ です。1形式 $\omega$ の交換子の第2成分は $-\omega_1$ となります。入力ベクトルへの作用と反対符号であることが確認できます。

## 3. Bianchi 恒等式を縮約する

曲率の変分には Ricci 曲率の二階微分が含まれます。Ricci 曲率の微分を曲率テンソルの微分に戻すために、[第二 Bianchi 恒等式](../../GEO/GEO16/index.md#thm-geo16-second-bianchi)を使います。

<a id="prop-rfl3-contracted-bianchi"></a>

<!-- formal-statement-start -->
> **命題（Ricci フローで用いる Bianchi 恒等式の縮約）**
>
> 滑らかな Riemann 計量について、任意の点の正規直交基底で

$$
\sum_p\nabla_p P_{pjkl}=\nabla_k H_{jl}-\nabla_l H_{jk},
$$

$$
\sum_p\nabla_p H_{jp}=\frac12\nabla_j S.
$$

> ここで $P_{ijkl}=g(R(e_i,e_j)e_l,e_k)$、$H=\operatorname{Ric}$、$S=\operatorname{tr}_g H$ とする。
<!-- formal-statement-end -->

第一式は曲率の発散（微分方向と一つの添字を縮約した量）、第二式は Ricci 曲率の発散を表します。

<!-- proof-start -->
### 証明

一点で正規直交基底を用い、[第二 Bianchi 恒等式](../../GEO/GEO16/index.md#thm-geo16-second-bianchi)を添字順に合わせて書くと

$$
\nabla_p P_{klab}+\nabla_k P_{lpab}
+\nabla_l P_{pkab}=0.
$$

$a=p,b=j$ とし $p$ について和を取ります。対交換対称性により第一項は $\sum_p\nabla_p P_{pjkl}$。第二項は $\sum_p P_{lppj}=-H_{lj}$、第三項は $\sum_p P_{pkpj}=H_{kj}$ の微分です。計量両立性により縮約と共変微分は交換します。これで第一式を得ます。

さらに $j=l$ として和を取ります。左辺は $\sum_p\nabla_p H_{pk}$、右辺は $\nabla_k S-\sum_j\nabla_j H_{jk}$ です。[Ricci 曲率の対称性](../../GEO/GEO16/index.md#prop-geo16-ricci-symmetric)により二つの発散は等しく、移項して2で割れば第二式です。
<!-- proof-end -->

例えば $H=f g$ なら発散は $df$、スカラー曲率は $nf$ です。従って $(n-2)df=0$。次元2では恒等式だけでは $f$ が一定とは言えません。

## 4. Ricci 曲率とスカラー曲率の発展

固定座標で Ricci 曲率を微分する際、曲率作用素の縮約 $H_{jl}=R^p{}_{lpj}$ には逆計量が現れません。しかしスカラー曲率への縮約には逆計量が現れるため、別途微分が必要です。

<a id="thm-rfl3-ricci-evolution"></a>

<!-- formal-statement-start -->
> **定理（非正規化 Ricci フローの Ricci 曲率発展式）**
>
> 滑らかな非正規化 Ricci フローにおける2共変 Ricci 曲率 $H$ は、固定座標の時間微分を一点の正規直交基底で評価すると

$$
\partial_t H_{jl}=\Delta H_{jl}
+2\sum_{p,a}P_{jpla}H_{pa}
-2\sum_a H_{ja}H_{al}.
$$

> 右辺の縮約はその時刻の計量による。
<!-- formal-statement-end -->

熱方程式に似た二階微分と、二つの曲率の積からなります。鍵は、発散をスカラー曲率の勾配へ変換することです。[Ricci フローで用いる Bianchi 恒等式の縮約](#prop-rfl3-contracted-bianchi)を使って、その二階微分を消します。

<!-- proof-start -->
### 証明

[Riemann 曲率作用素の時間変分](#prop-rfl3-curvature-variation)を縮約すると

$$
\partial_t H_{jl}=\nabla_p A^p_{jl}-\nabla_j A^p_{pl}.
$$

[Ricci フローにおける変分公式](../RFL2/index.md#cor-rfl2-flow-variations)から

$$
A^p_{jl}=-g^{pa}(\nabla_j H_{la}+\nabla_l H_{ja}-\nabla_a H_{jl}).
$$

$j=p$ として縮約すると、正規直交基底では

$$
\sum_p A^p_{pl}=-\sum_p(\nabla_p H_{lp}+\nabla_l H_{pp}-\nabla_p H_{pl}).
$$

[Ricci 曲率の対称性](../../GEO/GEO16/index.md#prop-geo16-ricci-symmetric)で第一項と第三項が相殺し、計量両立性で縮約と共変微分を交換すれば $A^p_{pl}=-\nabla_l S$ となります。従って一点の正規直交基底では

$$
\partial_t H_{jl}=\Delta H_{jl}
-\sum_p\nabla_p\nabla_j H_{lp}
-\sum_p\nabla_p\nabla_l H_{jp}
+\nabla_j\nabla_l S.
$$

[共変テンソルの曲率交換公式](#prop-rfl3-covariant-commutator)に $T=H$ を入れます。

$$
\sum_p[\nabla_p,\nabla_j]H_{lp}
=-\sum_{p,a}(P_{pjal}H_{ap}+P_{pjap}H_{la}).
$$

$P_{pjal}=P_{jpla}$、$\sum_p P_{pjap}=-H_{ja}$ なので右辺は

$$
-\sum_{p,a}P_{jpla}H_{pa}+\sum_a H_{ja}H_{al}.
$$

$j,l$ を交換して得るもう一つの交換子では、[曲率の対交換対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)と $H_{pa}=H_{ap}$ により

$$
\sum_{p,a}P_{lpja}H_{pa}
=\sum_{p,a}P_{jalp}H_{pa}
=\sum_{p,a}P_{jpla}H_{pa}.
$$

もう一方の項も $\sum_a H_{la}H_{aj}=\sum_a H_{ja}H_{al}$ なので、同じ値になります。交換後の微分は [Ricci フローで用いる Bianchi 恒等式の縮約](#prop-rfl3-contracted-bianchi)により

$$
\sum_p\nabla_j\nabla_p H_{lp}=\tfrac12\nabla_j\nabla_l S,
$$

$$
\sum_p\nabla_l\nabla_p H_{jp}=\tfrac12\nabla_l\nabla_j S.
$$

関数の二階共変微分は捩率ゼロにより対称です。従って二項の負符号と最後の $+\nabla_j\nabla_l S$ が相殺し、交換子の負の二倍だけが残ります。
<!-- proof-end -->

断面曲率 $K$ が空間的に一定なら、[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions)より $H=(n-1)K g$ です。この場合 $\nabla H=0$、曲率との縮約と Ricci 曲率同士の縮約は正規直交基底で

$$
\sum_{p,a}P_{jpla}H_{pa}=(n-1)K\sum_p P_{jplp}=(n-1)KH_{jl},
$$

$$
\sum_a H_{ja}H_{al}=(n-1)KH_{jl}
$$

となり、固定座標での時間変化は0です。計量が縮んでもこの2共変テンソルは変わらないことと一致します。

<a id="thm-rfl3-scalar-evolution"></a>

<!-- formal-statement-start -->
> **定理（非正規化 Ricci フローのスカラー曲率発展式）**
>
> 滑らかな非正規化 Ricci フローに沿って、スカラー曲率 $S$ は

$$
\partial_t S=\Delta S+2|H|_g^2
$$

> を満たす。ここで $|H|_g^2=g^{ia}g^{jb}H_{ij}H_{ab}$ は Ricci 曲率の計量による成分二乗和である。
<!-- formal-statement-end -->

拡散項は周囲との曲率差を均す方向に働き、二乗和は非負なので局所的に曲率を押し上げる方向に働きます。個々の点で常に増加するとは限りません。

<!-- proof-start -->
### 証明

$S=g^{jl}H_{jl}$ を固定座標で微分します。$H^{jl}=g^{ja}g^{lb}H_{ab}$ は逆計量で両添字を上げた成分です。[Ricci フローにおける変分公式](../RFL2/index.md#cor-rfl2-flow-variations)により

$$
\partial_t S=2H^{jl}H_{jl}+g^{jl}\partial_t H_{jl}.
$$

第二項を [非正規化 Ricci フローの Ricci 曲率発展式](#thm-rfl3-ricci-evolution)により評価します。正規直交基底で第一の二次項のトレースは

$$
2\sum_{j,p,a}P_{jpja}H_{pa}
=2\sum_{p,a}H_{pa}^2.
$$

第二の二次項のトレースは $-2\sum_{j,a}H_{ja}H_{aj}=-2|H|_g^2$。両者は消えます。計量両立性により $g^{jl}\Delta H_{jl}=\Delta(g^{jl}H_{jl})=\Delta S$。従って結論を得ます。
<!-- proof-end -->

単位 $n$ 次元球面から始める[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow)では $c(t)=1-2(n-1)t>0$、$S=n(n-1)/c$ です。空間微分は0なので直接微分すると

$$
S'=\frac{2n(n-1)^2}{c^2}=2|H|_g^2.
$$

## 5. 正規直交枠を計量に合わせて動かす

固定座標の基底は計量が縮めば単位長でなくなります。断面曲率を比較するには、毎時刻の正規直交基底で曲率を読むと便利です。

$H^\sharp$ は $g(H^\sharp v,w)=H(v,w)$ を任意の接ベクトル $v,w$ について満たす線形写像とします。[Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric)の正定値性により計量行列は可逆です。$H^\sharp e_j=\sum_i M^i{}_j e_i$ とおいて $v=e_j,w=e_k$ を代入すると

$$
\sum_i g_{ki}M^i{}_j=H_{jk}=H_{kj}.
$$

逆計量を掛けると $M^i{}_j=g^{ia}H_{aj}$ と一意に決まります。逆にこの成分を代入すれば計量と逆計量が相殺し、基底上で等式が成立します。双線形性から任意の $v,w$ についても成立します。

一点の接空間を固定して、時間とともに変わるベクトル $e_i(t)$ の通常の微分を $\dot e_i=de_i/dt$ と書きます。これは空間方向の共変微分ではありません。

<a id="prop-rfl3-moving-frame"></a>

<!-- formal-statement-start -->
> **命題（Ricci フローに沿う正規直交枠の輸送）**
>
> 滑らかな Ricci フローの一点で、初期正規直交基底 $e_i(t_0)$ を線形常微分方程式

$$
\dot e_i=H^\sharp e_i
$$

> に従って動かすと、フローの存在区間内で正規直交基底を保つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

一点の固定基底で滑らかな係数を持つ有限次元線形常微分方程式なので、初期値から区間内の解が存在します。積の微分と $\partial_tg=-2H$ により

$$
\frac d{dt}g(e_i,e_j)
=-2H(e_i,e_j)+g(H^\sharp e_i,e_j)
+g(e_i,H^\sharp e_j)=0.
$$

最後の二項は $H^\sharp$ の定義と $H$ の対称性により、それぞれ $H(e_i,e_j)$ と $H(e_j,e_i)=H(e_i,e_j)$ です。

初期内積が Kronecker のデルタ $\delta_{ij}$（$i=j$ なら1、それ以外なら0）なので全時刻で保たれ、正規直交性から線形独立で次元 $n$ 個の基底となります。
<!-- proof-end -->

単位球面の定数倍解では $H^\sharp=(n-1)c^{-1}I$ です。$e_i=c^{-1/2}e_i(0)$ とすれば微分は $(n-1)c^{-3/2}e_i(0)$ となり、輸送方程式と一致します。固定ベクトルの長さは縮み、動く枠のベクトルの座標成分は増えます。

この枠での $P_{ijkl}(t)$ は一点で $P(t)(e_i(t),e_j(t),e_k(t),e_l(t))$ を評価した値です（$P$ の引数順は第1節の成分順）。

$d/dt$ は時間依存の四つの入力も含めた微分です。固定座標の $\partial_t P$ と区別します。

この枠で曲率の成分を読み直すと、計量変分に由来する一次の作用が消えて曲率同士の積が残ります。各時刻における $\Delta P$ はテンソルの二階共変微分を枠で評価したもので、枠の成分を普通に二回偏微分したものではありません。

<a id="thm-rfl3-moving-curvature"></a>

<!-- formal-statement-start -->
> **定理（Ricci フローの動く正規直交枠における曲率発展式）**
>
> 滑らかな非正規化 Ricci フローについて、各点の初期正規直交枠を $\dot e_i=H^\sharp e_i$ で輸送する。$P_{ijkl}=g(R(e_i,e_j)e_l,e_k)$ の枠成分は

$$
\begin{aligned}
\frac d{dt}P_{ijkl}={}&(\Delta P)_{ijkl}
+\sum_{p,a}P_{ijpa}P_{pakl}\\
&+2\sum_{p,a}(P_{ipka}P_{jpla}-P_{ipla}P_{jpka}).
\end{aligned}
$$

> を満たす。全添字はその時刻の正規直交枠で評価する。
<!-- formal-statement-end -->

第一の二次項は、[曲率の行列表示](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix)の二乗に対応します（順序を逆にした添字対も数えるので係数2が付きます）。第二の二次項は二つの対の間で添字を交換して縮約する項です。

<!-- proof-start -->
### 証明

点と時刻を固定し、固定座標の基底がその時刻・その点で正規直交になるよう選びます。以下の和はすべて $1$ から $n$ です。まず固定基底で $P_{ijkl}=g_{kb}R^b{}_{lij}$ を微分します。[Riemann 曲率作用素の時間変分](#prop-rfl3-curvature-variation)と[Ricci フローにおける変分公式](../RFL2/index.md#cor-rfl2-flow-variations)から

$$
\partial_t P_{ijkl}=-2\sum_a H_{ka}P_{ijal}
+\nabla_i A_{jlk}-\nabla_j A_{ilk},
$$

$$
A_{jlk}=-\nabla_j H_{lk}-\nabla_l H_{jk}+\nabla_k H_{jl}.
$$

ここで $A_{jlk}=g_{kb}A^b_{jl}$ です。代入し、[Ricci フローで用いる Bianchi 恒等式の縮約](#prop-rfl3-contracted-bianchi)の第一式を使うと

$$
\partial_t P_{ijkl}=-2\sum_a H_{ka}P_{ijal}
-[\nabla_i,\nabla_j]H_{lk}
+\sum_p(\nabla_i\nabla_p P_{pjkl}
-\nabla_j\nabla_p P_{pikl}).
$$

最後の行で微分順を交換します。[第二 Bianchi 恒等式](../../GEO/GEO16/index.md#thm-geo16-second-bianchi)と最初の対の反対称性から

$$
\nabla_i P_{pjkl}-\nabla_j P_{pikl}=\nabla_p P_{ijkl}.
$$

従って最後の行は $\Delta P_{ijkl}+C_{ijkl}$ で、

$$
C_{ijkl}=\sum_p([\nabla_i,\nabla_p]P_{pjkl}
-[\nabla_j,\nabla_p]P_{pikl}).
$$

[共変テンソルの曲率交換公式](#prop-rfl3-covariant-commutator)を四つの入力にそれぞれ適用します。第一の交換子の和は

$$
-\sum_a H_{ia}P_{ajkl}
-\sum_{p,a}P_{ipaj}P_{pakl}
$$

$$
-\sum_{p,a}(P_{ipak}P_{pjal}+P_{ipal}P_{pjka}).
$$

第一項では $\sum_p P_{ipap}=H_{ia}$ を用いました。第二の交換子は $i,j$ を交換したもので、全体に負号を付けます。よって $C$ の Ricci を含む項は

$$
-\sum_a(H_{ia}P_{ajkl}+H_{ja}P_{iakl}).
$$

残る項のうち第二項の組は

$$
\sum_{p,a}(P_{jpai}-P_{ipaj})P_{pakl}.
$$

[第一 Bianchi 恒等式](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)を $R(e_i,e_j)e_p+R(e_j,e_p)e_i+R(e_p,e_i)e_j=0$ に適用して $P_{jpai}-P_{ipaj}=-P_{ijap}=P_{ijpa}$ を得ます。

残る四項は反対称性を用いて

$$
-P_{ipak}P_{pjal}+P_{jpak}P_{pial}
-P_{ipal}P_{pjka}+P_{jpal}P_{pika}
=2P_{ipka}P_{jpla}-2P_{ipla}P_{jpka}
$$

となります（各項は順に $+P_{ipka}P_{jpla}$、$-P_{ipla}P_{jpka}$、$-P_{ipla}P_{jpka}$、$+P_{ipka}P_{jpla}$ です）。

固定基底で残る交換子の項にも [共変テンソルの曲率交換公式](#prop-rfl3-covariant-commutator) を適用します。対象は $-[\nabla_i,\nabla_j]H_{lk}$ です。従って

$$
\sum_a(P_{ijal}H_{ak}+P_{ijak}H_{la})
=\sum_a(H_{ka}P_{ijal}-H_{la}P_{ijka}).
$$

これと計量の微分の $-2\sum_a H_{ka}P_{ijal}$ を合わせると、固定基底の式には

$$
-\sum_a(H_{ka}P_{ijal}+H_{la}P_{ijka})
$$

が残ります。以上、固定基底の発展式には各入力に $-H^\sharp$ が作用する四項と、定理の二次項・拡散項があります。

最後に[Ricci フローに沿う正規直交枠の輸送](#prop-rfl3-moving-frame)によって $e_i$ を動かして評価すると、多重線形性と積の微分により四つの入力に $+H^\sharp$ が作用する四項が追加されます。具体的には枠を動かすことによる加算項は

$$
\begin{aligned}
&\sum_a H_{ia}P_{ajkl}+\sum_a H_{ja}P_{iakl}\\
&+\sum_a H_{ka}P_{ijal}+\sum_a H_{la}P_{ijka}
\end{aligned}
$$

です。これは正規直交枠で $H^\sharp e_i=\sum_a H_{ai}e_a$ となることを各入力に適用したものです。これらは固定基底の四項と一つずつ打ち消し合います。従って定理の式が成立します。
<!-- proof-end -->

### 5.1 曲率の行列と二次項の照合

[RCG1 の曲率行列](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix)と対応させるため、$i<j$、$k<l$ の対を添字にした行列 $B_{ij,kl}=P_{ijkl}$ を作ります。向きを持つ二平面の基底の符号を反転すると対応成分の符号も反転します。[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)により実対称行列です。

$B$ は $n(n-1)/2$ 次の正方行列で、行列積の定義により

$$
(B^2)_{ij,kl}=\sum_{p<a}B_{ij,pa}B_{pa,kl}
=\sum_{p<a}P_{ijpa}P_{pakl}.
$$

最初の二次項では $p<a$ と $a<p$ の積が二回の符号反転で等しく、$p=a$ は0なので $2(B^2)_{ij,kl}$ です。

定断面曲率 $K$ の場合は[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor)から

$$
P_{ijkl}=K(\delta_{ik}\delta_{jl}-\delta_{il}\delta_{jk}).
$$

$1,2,1,2$ 成分の第一の二次項は $2K^2$。第二の二次項では

$$
\sum_{p,a}P_{1p1a}P_{2p2a}=(n-2)K^2,
\qquad
\sum_{p,a}P_{1p2a}P_{2p1a}=0.
$$

第一の和は $p=a$ が $1,2$ 以外のときだけ寄与し、第二の積は $(p,a)=(2,1)$ と $(1,2)$ を同時に要求するため0です。空間的に一定なら $\Delta P=0$。従って $K'=2(n-1)K^2$ であり、定数倍解の $K=K_0/(1-2(n-1)K_0t)$ と一致します。

3次元では [RCG1 の曲率行列](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix)と同じ向き付きの対 $23,31,12$ を使います。先ほどの $13$ を $31$ に替えると対応する行と列の符号が反転するだけです。

この基底で $B$ が対角である場合を考え、対角成分（各座標平面の断面曲率）を順に $x,y,z$ とします。

$12,12$ 成分の第一項は $2z^2$ です。第二項の第一の積は $p=a=3$ のときだけ非零となり、

$$
P_{1313}P_{2323}=yx
$$

です。第二の積は上の定曲率計算と同じ添字条件で0です。従って二次反応項は $2(z^2+xy)$ です。対を循環させると

$$
Q_x=2(x^2+yz),\quad Q_y=2(y^2+zx),\quad Q_z=2(z^2+xy).
$$

これは拡散項を取り除いた反応の式です。一般の場所依存解で固有値がこの常微分方程式だけに従うという意味ではありません。[球面と直線の積の曲率](../../RCG/RCG1/index.md#ref-rcg1-product-curvature)では $x=y=0,z=K$ で、反応は $(0,0,2K^2)$。実際に球面因子だけが縮む直積解と一致します。

## 6. 演習

<a id="ex-rfl3-a01"></a>
### RFL3-A01 定数倍計量と曲率変分

- Level: A

単位球面上の滑らかな計量族 $g(t)=c(t)g_0$（$c>0$、空間的に一定）で、固定座標の $R^k{}_{lij}$、$P_{ijkl}$ の時間微分を求めよ。

<!-- solution-start -->
[Riemann 計量族の接続変分](../RFL2/index.md#prop-rfl2-connection-variation)で $h=c'g_0=(c'/c)g$ は空間共変微分0なので $A=0$。

[Riemann 曲率作用素の時間変分](#prop-rfl3-curvature-variation)により $\partial_t R^k{}_{lij}=0$。従って固定座標の $P_{ijkl}=c(t)(P_0)_{ijkl}$ を微分して

$$
\partial_t P_{ijkl}=c'(t)(P_0)_{ijkl}=(c'/c)P_{ijkl}.
$$

一方、その時刻の直交単位枠 $e_i(t)=c(t)^{-1/2}e_i^0$（$e_i^0$ は $g_0$ の直交単位枠）では、四つの入力の倍率とテンソルの倍率を合わせて $P_{ijij}=c^{-2}c=1/c$（$i\ne j$）なので、その全微分は $-c'/c^2$ です。二つの微分は対象の基底が違います。
<!-- solution-end -->

<a id="ex-rfl3-a02"></a>
### RFL3-A02 Ricci 曲率の発散

- Level: A

連結な $n>2$ 次元の滑らかな Riemann 多様体で $H=f g$ とする。$f=S/n$ は滑らかである。$f$ が空間的に一定であることを示せ。

<!-- solution-start -->
計量両立性より $\nabla_p H_{jp}=(\nabla_p f)g_{jp}$（和はこの段階で取らない）。正規直交基底で $p$ を和にすると $\nabla_j f$ です。

$S=nf$ だから [Ricci フローで用いる Bianchi 恒等式の縮約](#prop-rfl3-contracted-bianchi)を使うと

$$
\nabla_j f=\tfrac n2\nabla_j f.
$$

$n>2$ より全ての方向で微分0。局所座標の小球で線分に沿って積分すると局所定数となり、連結性から全体で定数です。
<!-- solution-end -->

<a id="ex-rfl3-a03"></a>
### RFL3-A03 スカラー曲率の反応

- Level: A

3次元 Ricci フローの一点で Ricci 曲率が正規直交基底で対角 $(2,-1,3)$、$\Delta S=-5$ とする。$S$ と $\partial_t S$ を求めよ。

<!-- solution-start -->
[Ricci 曲率・スカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)から、正規直交基底ではトレースは対角成分の和 $S=2-1+3=4$ です。非対角成分がすべて0なので、成分二乗和は $|H|_g^2=4+1+9=14$。[非正規化 Ricci フローのスカラー曲率発展式](#thm-rfl3-scalar-evolution)へ代入して

$$
\partial_t S=-5+2\cdot14=23.
$$

負の Ricci 固有値も反応項では二乗されます。
<!-- solution-end -->

<a id="ex-rfl3-a04"></a>
### RFL3-A04 動く枠

- Level: A

単位3次元球面からのフローで $g(t)=(1-4t)g_0$ とする。初期単位ベクトル $v_0$ を枠の輸送で動かした $v(t)$ と、$g(t)(v(t),v(t))$ を求めよ。

<!-- solution-start -->
$0\le t<1/4$ で $c=1-4t>0$。[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow)で Ricci 曲率は $2g_0$ なので $H^\sharp=(2/c)I$。[Ricci フローに沿う正規直交枠の輸送](#prop-rfl3-moving-frame)の線形方程式は $\dot v=(2/c)v$ です。

$v=c^{-1/2}v_0$ と置くと

$$
\dot v=2c^{-3/2}v_0=(2/c)v
$$

となり、初期値も合います。従って

$$
g(t)(v,v)=c\cdot c^{-1}g_0(v_0,v_0)=1.
$$
<!-- solution-end -->

<a id="ex-rfl3-b01"></a>
### RFL3-B01 曲面のスカラー発展

- Level: B

2次元の Ricci フローで断面曲率を $K$ とする。$K$ の発展式を導き、空間的に一定の初期曲率 $K_0=-1$ の定曲率解で照合せよ。

<!-- solution-start -->
[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions)と同じ一点の曲率計算により、2次元では各点の唯一の平面の曲率 $K$ に対して $H=Kg$、$S=2K$ です。$K$ が場所によって変化してもこの点ごとの縮約は成り立ちます。

正規直交基底では $|H|_g^2=2K^2$。従って [非正規化 Ricci フローのスカラー曲率発展式](#thm-rfl3-scalar-evolution)から

$$
2\partial_t K=2\Delta K+4K^2,
\qquad \partial_t K=\Delta K+2K^2.
$$

[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow)では $c=1+2t$、$K=-1/c$。$t\ge0$ で $c>0$、$\Delta K=0$ であり、直接微分は $2/(1+2t)^2=2K^2$ です。
<!-- solution-end -->

<a id="ex-rfl3-b02"></a>
### RFL3-B02 交換子の縮約

- Level: B

一点の正規直交基底で $H$ が対角、対角成分を $\lambda_i$ とする。$\sum_p[\nabla_p,\nabla_j]H_{jp}$ を断面曲率 $K_{jp}=P_{jpjp}$（$K_{jj}=0$）で表せ。

<!-- solution-start -->
[共変テンソルの曲率交換公式](#prop-rfl3-covariant-commutator)を2共変テンソル $H$ に適用すると

$$
-\sum_{p,a}(P_{pjaj}H_{ap}+P_{pjap}H_{ja})
$$

です。第一項は $a=p$ のみ寄与し $P_{pjpj}=P_{jpjp}=K_{jp}$ なので $-\sum_p K_{jp}\lambda_p$。第二項は $a=j$ のみ寄与し $P_{pjjp}=-K_{jp}$ なので $+\sum_p K_{jp}\lambda_j$。従って

$$
\sum_p[\nabla_p,\nabla_j]H_{jp}
=\sum_p K_{jp}(\lambda_j-\lambda_p).
$$

全ての $\lambda_p$ が等しいときは0になります。
<!-- solution-end -->

<a id="ex-rfl3-b03"></a>
### RFL3-B03 3次元の曲率反応

- Level: B

動く正規直交枠で曲率行列が対角で、その値が $(x,y,z)=(-1,2,3)$ とする。拡散項を除いた三成分の反応、スカラー曲率およびその反応を求めよ。

<!-- solution-start -->
[Ricci フローの動く正規直交枠における曲率発展式](#thm-rfl3-moving-curvature)の対角反応は第5.1節の計算から

$$
Q_x=2(1+6)=14,\quad Q_y=2(4-3)=2,
\quad Q_z=2(9-2)=14.
$$

[RCG1 の曲率行列と Ricci 曲率の対応](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix)より、Ricci の対角成分は $(y+z,z+x,x+y)=(5,2,1)$。従って $S=8$、$|H|^2=25+4+1=30$。

[非正規化 Ricci フローのスカラー曲率発展式](#thm-rfl3-scalar-evolution)の反応は $60$ です。一方 $S=2(x+y+z)$ だから曲率行列からの反応は $2(14+2+14)=60$ となり一致します。
<!-- solution-end -->

<a id="ex-rfl3-c01"></a>
### RFL3-C01 二つの曲率尺度の積

- Level: C

単位2次元球面と半径2の標準3次元球面の積の初期計量から、直積解を作る。初期時刻 $t=0$ 以降の共通存在時間範囲、各因子の断面曲率、スカラー曲率、その時間微分を求め、固定座標の Ricci 発展式および動く枠の曲率発展式との一致を確認せよ。

<!-- solution-start -->
[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow)と[Ricci フローの直積解](../RFL1/index.md#prop-rfl1-product-flow)により初期計量に対する倍率は $c_1=1-2t,c_2=1-t$。第二因子の初期 Ricci 比例係数は $(3-1)/4=1/2$ です。よって共通の範囲は $0\le t<1/2$ です。各因子の断面曲率は

$$
K_1=c_1^{-1},\qquad K_2=(4c_2)^{-1}.
$$

[Ricci フローの直積解](../RFL1/index.md#prop-rfl1-product-flow)で接続と曲率は因子ごとに分かれます。異なる因子に属する座標平面の曲率は0です。[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions)によれば、各因子に適合した正規直交基底の Ricci 対角成分は $(K_1,K_1,2K_2,2K_2,2K_2)$。従って

$$
S=2K_1+6K_2,\qquad |H|^2=2K_1^2+12K_2^2.
$$

直接微分すると $K_1'=2K_1^2$、$K_2'=4K_2^2$ なので $S'=4K_1^2+24K_2^2=2|H|^2$。$S$ は空間的に一定で $\Delta S=0$ ですから [非正規化 Ricci フローのスカラー曲率発展式](#thm-rfl3-scalar-evolution)と一致します。

固定座標で Ricci 曲率は各因子の初期 Ricci 曲率の和で一定です。[非正規化 Ricci フローの Ricci 曲率発展式](#thm-rfl3-ricci-evolution)を確認すると、各因子は平行な計量の空間的定数倍なので $\Delta H=0$。第 $m$ 因子の Ricci 対角値を $\lambda=(d_m-1)K_m$ とすれば

$$
\sum_{p,a}P_{jpla}H_{pa}=\lambda H_{jl}
=\sum_a H_{ja}H_{al}
$$

が因子内の成分で成立します。混合成分はどちらも0なので固定座標の時間微分は0です。

[Ricci フローの動く正規直交枠における曲率発展式](#thm-rfl3-moving-curvature)では因子内の断面曲率成分について、和は純粋な因子内の添字だけが寄与します。

第5.1節の定曲率計算を $n=d_m$、$K=K_m$ として各因子内で適用すると、第一の二次項は $2K_m^2$、第二の二次項は $2(d_m-2)K_m^2$ です。したがって

$$
K_m'=2K_m^2+2(d_m-2)K_m^2
=2(d_m-1)K_m^2.
$$

混合平面 $i,j$ については $P_{ijpa}=0$ です。積 $P_{ipia}P_{jpja}$ は、縮約する二添字が両因子に同時に属することを要求するため0です。もう一方の積も混合成分なので0になります。

曲率テンソルは積の平行な計量から定数係数で作られるので $\Delta P=0$。これで混合曲率も0のままです。
<!-- solution-end -->

## 7. 次講への接続

曲率そのものの発展は拡散と二次反応から構成されます。ところが計量を未知関数とする元の方程式は、座標変換の自由度があるため単純な熱方程式とは異なります。次講では計量方程式の最高階微分を取り出し、この違いを調べます。
