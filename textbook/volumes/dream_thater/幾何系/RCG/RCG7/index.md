# RCG7 pointed Cheeger–Gromov収束・幾何的コンパクト性

## 1. 異なる多様体の計量を比較する

[単射半径](../RCG5/index.md#def-rcg5-injectivity-radius)と[調和半径](../RCG6/index.md#def-rcg6-harmonic-radius)は、点の周囲で使える座標の大きさを測る量でした。今回は、半径が大きくなる球面など、台となる多様体そのものが変化する列を比較します。球面の北極付近を一定の物理的な大きさで見ると平面に近づきますが、球面と平面の間に大域的な微分同相はありません。そこで、観察する中心を指定し、その周囲の任意の有限範囲を順次比較します。

以下、全ての多様体は連結で境界なし、次元は固定した $n\ge2$ とします。

$g$ は各接空間上の正定値対称双線形形式が滑らかに変化する [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) です。$d_g$ を [Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance)、$B_g(p,R)$ をその開球、$B_e(0,R)$ を Euclid 距離の開球とします。$p$ を指定した三つ組 $(M,g,p)$ を基点付き Riemann 多様体とします。[距離完備性](../../GEO/GEO15/index.md#def-geo15-metric-complete) とは、$d_g$ に関する全ての Cauchy 列が多様体内で収束することです。

開集合 $U$ から $M$ への [滑らかな埋込み](../../GEO/GEO3/index.md#def-geo3-embedding) は、単射なはめ込みで像への同相写像です。ここでは同次元なので微分は可逆であり、[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) によって像は開集合となり、逆写像も滑らかです。計量を $U$ へ移すには、点 $x$ の接ベクトル $v,w$ を写像 $\Phi$ の微分で移してから長さを測ります。これが引き戻しです。

$$
(\Phi^*g)_x(v,w)=g_{\Phi(x)}(d\Phi_x v,d\Phi_x w).
$$

固定された座標 $x^a$ と像側の座標 $y^i$ を用います。$\partial_a=\partial/\partial x^a$ とし、$\Phi^i=y^i\circ\Phi$ を像側の第 $i$ 座標成分とします。$\partial_a\Phi^i$ は $x^a$ だけを変化させた偏微分です。以下、座標成分の積では上下に反復する添字について $1$ から $n$ まで和を取ります。

[微分の座標表示](../../GEO/GEO2/index.md#thm-geo2-differential-coordinate) により $d\Phi_x(\partial_a)=\sum_i(\partial_a\Phi^i)\partial/\partial y^i$ です。この二つの基底ベクトルの像を引き戻しの定義に代入すると、成分は

$$
(\Phi^*g)_{ab}(x)
=g_{ij}(\Phi(x))\partial_a\Phi^i(x)\partial_b\Phi^j(x).
$$

この行列表示は、両接ベクトルを座標基底で展開して双線形性を使ったものです。一般の列ベクトル $v,w$ の組に対する値は $v^T(D\Phi)^T(G\circ\Phi)D\Phi w$ となるので、計量の比較はこの行列の成分の比較に帰着します。$I$ は恒等行列です。固定した領域で、全ての成分と任意階の偏微分が各コンパクト部分集合上一様に収束することを $C^\infty_{\mathrm{loc}}$ 収束と書きます。座標変更は固定された滑らかな写像であるから連鎖律によりこの条件は座標に依存しません。

<a id="def-rcg7-pointed-smooth-convergence"></a>

<!-- formal-statement-start -->
> **定義（基点付き滑らかな Cheeger–Gromov 収束）**
>
> 連結完備な滑らかな $n$ 次元 Riemann 多様体の基点付き列 $(M_j,g_j,p_j)$ と基点付き連結完備多様体 $(M_\infty,g_\infty,p_\infty)$ を取る。増大する開集合 $U_j\subset M_\infty$ と滑らかな埋込み $\Phi_j:U_j\to M_j$ が存在し、各 $U_j$ は $p_\infty$ を含み、任意のコンパクト集合は十分大きい $j$ の $U_j$ に含まれ、次を満たすとき、この列は基点付き滑らかな Cheeger–Gromov 収束をするという。

$$
\Phi_j(p_\infty)=p_j,\qquad
\Phi_j^*g_j\longrightarrow g_\infty
\quad\text{in }C^\infty_{\mathrm{loc}}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-rcg7-pointed-smooth-convergence -->
**定義の確認**：$M_j=\mathbb R^n$、$g_j=4I$、$p_j=0$ とし、極限候補を $(\mathbb R^n,I,0)$ とします。$U_j=B_e(0,j)$ と $\Phi_j(x)=x/2$ を取ります。開球は増大し全コンパクト集合を最終的に含み、$\Phi_j$ は半径 $j/2$ の開球への微分同相で原点を保ちます。標準座標で微分は $I/2$ です。像側の計量行列 $4I$ と微分を引き戻しの成分表示に直接代入すると

$$
\Phi_j^*(4I)=(I/2)^T(4I)(I/2)=I.
$$

従って任意の接ベクトル $v,w$ で引き戻し計量の値は $v^Tw$ です。成分は極限計量と完全に一致し、全階の差の微分が0です。元の距離は Euclid 距離の2倍、極限の距離は Euclid 距離なので、どちらの Cauchy 列も Euclid 空間内で収束します。両空間は連結完備であり、定義の全条件を満たします。
<!-- definition-example-end -->

恒等写像で比較すれば $4I$ のままです。計量だけを比較するのでなく、どの写像で比較するかが本質です。

### 長さと曲率はどう収束するか

<a id="prop-rcg7-local-geometric-convergence"></a>

<!-- formal-statement-start -->
> **命題（引き戻し計量の収束と幾何量）**
>
> 基点付き滑らかな Cheeger–Gromov 収束において、極限多様体のコンパクト集合 $K$ に対し、十分大きい $j$ について $\epsilon_j\to0$、$0\le\epsilon_j<1$ となる定数があり、$K$ 上で

$$
(1-\epsilon_j)g_\infty\le\Phi_j^*g_j
\le(1+\epsilon_j)g_\infty.
$$

> 特に $K$ に含まれる区分的滑らかな曲線の長さと、$K$ 内の可測集合の体積は対応する極限の量に収束する。また、全階の共変微分を含む曲率テンソルを引き戻したものも局所滑らかに収束する。
<!-- formal-statement-end -->

計量の不等式は全ての接ベクトル $v$ に代入した二次形式の不等式を意味します。計量の正定値性は長さと体積の比較を可能にし、曲率については二階以上の微分の収束が必要です。

<!-- proof-start -->
### 証明

$h_j=\Phi_j^*g_j$ と置きます。$K$ を閉包が座標領域内のコンパクト集合となる有限個の小座標近傍で覆い、各座標で $g_\infty$ の最小固有値の正の下界 $\lambda$ を取ります。$h_j-g_\infty$ の各成分の絶対値が $\delta_j$ 以下なら

$$
|v^T(h_j-g_\infty)v|\le n\delta_j|v|^2
\le(n\delta_j/\lambda)v^Tg_\infty v.
$$

有限個の評価の最大を $\epsilon_j$ とすると結論の不等式が得られます。[曲線の Riemann 長](../../GEO/GEO12/index.md#def-geo12-length-energy)に代入して平方根を取って積分すれば

$$
\sqrt{1-\epsilon_j}L_{g_\infty}(\gamma)
\le L_{g_j}(\Phi_j\circ\gamma)
\le\sqrt{1+\epsilon_j}L_{g_\infty}(\gamma).
$$

$g_\infty$ 正規直交基底での $h_j$ の固有値は全て $[1-\epsilon_j,1+\epsilon_j]$ 内です。[体積密度の公式](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate)によれば体積密度の比はその積の平方根です。多様体の向きが指定されない場合にも、座標変換では Jacobian の絶対値を用いるので、体積は各座標の $\sqrt{\det G}$ を積分して求められます。各固有値を $\lambda_i$ とすると

$$
(1-\epsilon_j)^{n/2}
\le \sqrt{\lambda_1\cdots\lambda_n}
\le (1+\epsilon_j)^{n/2}.
$$

積分して体積の収束を得ます。

逆行列は余因子と行列式の商であり、分母はコンパクト集合上で0から離れています。従って逆行列も全階で収束します。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel)から接続係数が収束し、[曲率の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate)からその一階微分と二次積で作る曲率成分も収束します。[テンソルの共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate)では偏微分と各添字への接続係数の作用を足すので、任意回繰り返しても収束します。引き戻した接続は捩率0かつ引き戻し計量と両立するため、[Levi-Civita 接続の一意性](../../GEO/GEO13/index.md#thm-geo13-levi-civita-existence)により $h_j$ の接続です。従ってこの計算は元の幾何量の引き戻しを計算しています。
<!-- proof-end -->

ここで曲線を固定領域内に制限したことに注意します。二点間の最短測地線がその領域の外を通る可能性があるので、局所的な長さの比較と大域的な距離の比較は区別します。

## 2. 曲率から座標成分の全階評価へ

$|\nabla^m\operatorname{Rm}|_g$ は、[Riemann 曲率テンソル](../../GEO/GEO16/index.md#def-geo16-curvature)を [テンソルの共変微分](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative)で $m$ 回微分し、全ての添字を計量の正規直交基底で測ったノルムです。$m=0$ は曲率自身です。計量が滑らかでもこれらの一様上界は自動ではありません。

前講の[調和半径下界](../RCG6/index.md#thm-rcg6-harmonic-radius-lower)と[調和座標の Ricci 方程式](../RCG6/index.md#thm-rcg6-ricci-harmonic)は、座標と楕円型方程式を結び付けました。本講は全階の曲率導関数を仮定するため、正規座標と放射方向の平行移動を使って全階評価を直接導きます。これにより高階楕円正則性を追加前提にする必要がありません。

<a id="lem-rcg7-normal-chart-bounds"></a>

<!-- formal-statement-start -->
> **補題（曲率導関数による正規座標の全階評価）**
>
> 完備な滑らかな $n$ 次元 Riemann 多様体の点 $q$ において単射半径が $i_*>0$ 以上とし、全ての非負整数 $m$ について共通定数 $C_m$ があり、$|\nabla^m\operatorname{Rm}|_g\le C_m$ とする。$n,i_*,C_0$ だけに依存する $a>0$ を選べば、任意の正規直交基底から作った正規座標の Euclid 球 $B_e(0,a)$ 上で、計量行列 $G$ が

$$
\tfrac14 I\le G\le4I,\qquad
\sup_{B_e(0,a)}|\partial^m G|\le D_m
$$

> を満たす。$D_m$ は $n,i_*,C_0,\ldots,C_m$ だけに依存する。各微分のノルムは有限個の座標成分の最大とする。ここで $\partial^m$ は全ての $m$ 階座標偏微分をまとめて表し、$m=0$ は微分しない成分とする。
<!-- formal-statement-end -->

鍵は、正規座標の基底と、放射方向に平行移動した正規直交基底を区別することです。後者では曲率の成分を直接評価でき、両者の変換行列と接続係数が連立積分方程式を満たします。

<!-- proof-start -->
### 証明

$a<i_*$ とし、基点の正規直交基底で接空間を $\mathbb R^n$ と同一視します。[正規座標](../../GEO/GEO14/index.md#def-geo14-normal-coordinates)の逆写像は $x\mapsto\exp_q(x)$ です。基底を放射測地線に沿って平行移動した場 $e_b(x)$ を取ります。[平行移動の内積保存](../../GEO/GEO13/index.md#prop-geo13-parallel-isometry)により正規直交基底です。測地線と平行移動の方程式の滑らかな初期値依存性から原点を含め滑らかです。

座標ベクトルと接続をこの基底で表し、列ベクトル $E_i$ と $n$ 次正方行列 $A_i$ を

$$
\partial_i=\sum_b E_i^b e_b,\qquad
\nabla_{\partial_i}e_b=\sum_c(A_i)^c{}_b e_c
$$

で定めます。$E$ は列 $E_i$ を並べた行列なので $G=E^TE$ です。放射方向の平行性と測地線の速度から

$$
x^i A_i=0,\qquad x^i E_i=x
$$

です（右辺は基点基底での列ベクトル）。

まず $E$ を0階で押さえます。変数 $x,v$ を固定して、放射測地線

$$
\gamma(t)=\exp_q(tx),\qquad 0\le t\le1
$$

を考えます。Jacobi 場の初期値を

$$
J(0)=0,\qquad J'(0)=v
$$

とします。ここで $J'$ は場としては $\nabla_{\dot\gamma}J$ を意味し、平行基底で成分を取ると通常の $dJ/dt$ です。以下の二階微分も成分の $t$ による微分です。

[指数写像の微分と Jacobi 場の対応](../../GEO/GEO17/index.md#prop-geo17-exp-jacobi) により、この Jacobi 場の終点の成分は $E(x)v$ です。

平行基底で [Jacobi 方程式](../../GEO/GEO17/index.md#def-geo17-jacobi) は $J''=-\mathcal R(t)J$、$\|\mathcal R(t)\|\le C_0 a^2$ となります（曲線の速度は $|x|$）。二度積分すると

$$
J(t)=tv-\int_0^t(t-s)\mathcal R(s)J(s)\,ds.
$$

$C_0a^2\le1/4$ とすれば、$S=\sup_{0\le t\le1}|J(t)|$ は $S\le |v|+S/8$ を満たし、$S\le 2|v|$。従って $|E(x)v-v|\le C_0a^2|v|\le|v|/4$ です。これより $\tfrac12 |v|\le|Ev|\le2|v|$、従って計量の主張を得ます。

次に $F_{ji}$ を曲率作用素 $R(\partial_j,\partial_i)$ の平行基底での行列とします。[曲率作用素の定義](../../GEO/GEO16/index.md#def-geo16-curvature)に $e_b$ を代入し積の微分を行うと

$$
F_{ji}=\partial_j A_i-\partial_i A_j+A_j A_i-A_i A_j.
$$

$x^jA_j=0$ を $\partial_i$ で微分すれば $x^j\partial_i A_j=-A_i$。従って

$$
x^j F_{ji}=x^j\partial_j A_i+A_i.
$$

一方、[Levi-Civita 接続の捩率0](../../GEO/GEO13/index.md#def-geo13-levi-civita) と座標ベクトルの交換可能性から

$$
\partial_j E_i-\partial_i E_j+A_j E_i-A_i E_j=0.
$$

$x^j E_j=x$ を微分すると $x^j\partial_i E_j=u_i-E_i$（$u_i$ は標準基底）なので

$$
x^j\partial_j E_i+E_i=u_i+A_i x.
$$

$x$ を固定して $t$ だけを動かします。積の微分と連鎖律により、両式の左辺を点 $tx$ で評価したものは

$$
\begin{gathered}
\frac{d}{dt}\bigl(tA_i(tx)\bigr)
=A_i(tx)+t x^j(\partial_j A_i)(tx)
=t x^j F_{ji}(tx),\\
\frac{d}{dt}\bigl(tE_i(tx)\bigr)
=E_i(tx)+t x^j(\partial_j E_i)(tx)
=u_i+t A_i(tx)x.
\end{gathered}
$$

です。原点でも滑らかなので $t=0$ で両積は0です。$0$ から $1$ まで積分すると

$$
A_i(x)=\int_0^1 t x^jF_{ji}(tx)\,dt,
$$

$$
E_i(x)=u_i+\int_0^1 t A_i(tx)x\,dt.
$$

$F_{ji}$ は平行基底での曲率成分と $E_j,E_i$ の双線形な積です。既に $E$ を押さえたので第1式から $|A_i|\le c(n) a C_0$ を得ます。

任意階の微分を帰納的に評価します。平行基底での $\nabla^\ell\operatorname{Rm}$ の成分配列を $T_\ell$ と置きます。

偏微分 $\partial_i T_\ell$ は、[テンソル共変微分の定義](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative) に平行移動で作った基底を代入し、各基底ベクトルの微分を $A_i$ で表すと、$T_{\ell+1}$ の微分方向の添字を $E_i$ と縮約したものと、各テンソル添字について $A_i$ を作用させた有限和からなります。

例えば共変添字 $b$ 一つの場合は、成分 $T_b=T(e_b)$ に積の微分を適用して

$$
\partial_i(T_b)
=(\nabla_{\partial_i}T)(e_b)+T(\nabla_{\partial_i}e_b)
=(\nabla_{\partial_i}T)_b+(A_i)^c{}_b T_c.
$$

従ってこの公式は座標基底ではない $e_b$ に対しても成立します。

したがって $m-1$ 階までの $E,A$ の評価があれば、積の微分を繰り返して $\partial^m T_0$ が $C_0,\ldots,C_m$ とその低階評価で押さえられます。

多重添字 $\alpha=(\alpha_1,\ldots,\alpha_n)$ に対して $|\alpha|=\sum_i\alpha_i$、$\partial^\alpha=\partial_1^{\alpha_1}\cdots\partial_n^{\alpha_n}$ と書きます。$m$ 階微分の最大を $X_m$（$E$）、$Y_m$（$A$）とします。第1積分式を $m$ 回微分します。最高階の $E$ が現れるのは $F_{ji}=R(E_j,E_i)$ の片方だけを $m$ 回微分した二つの項です。他の項は既に評価済みです。$\partial^m f(tx)=t^m(\partial^m f)(tx)$ で $t^m\le1$ であり、外側の $x$ に微分が当たる項も低階です。第2式も同様に、最高階は $x$ を微分せず $A_i$ に全微分を当てた項だけです。従って

$$
Y_m\le b_m+c_1(n)a C_0 X_m,\qquad
X_m\le d_m+c_2(n)a Y_m.
$$

$b_m,d_m$ は既に評価した量に依存します。$c_1,c_2$ は最高階の項数（二つと一つ）および添字の縮約数だけから選べ、$m$ に依存しません。厳密には任意の閉球 $|x|\le a'<a$ 上で最大を取り、右辺の半径を $a$ で上から評価します。初めに $a$ をさらに小さくして $c_1c_2 a^2 C_0\le1/2$ とすれば

$$
X_m\le 2(d_m+c_2a b_m),
\qquad Y_m\le b_m+c_1a C_0 X_m.
$$

この上界は $a'$ に依存しないので開球全体にも通用します。$m=1$ から帰納して全階が有界となり、$G=E^TE$ の積の微分から主張を得ます。
<!-- proof-end -->

曲率自身だけが有界な場合、上の0階の評価は使えても、$T_1,T_2,\ldots$ が制御されないため全階収束のための帰納法は進みません。

## 3. 基点から有限距離の領域を有限個の座標で覆う

曲率と基点の単射半径が制御されても、最初は基点以外の単射半径は分かりません。体積比較を使って基点から有限距離の点へ非崩壊条件を伝えます。

<a id="prop-rcg7-local-cover"></a>

<!-- formal-statement-start -->
> **命題（基点の非崩壊から局所被覆の一様制御）**
>
> 完備な基点付き $n$ 次元 Riemann 多様体の族で、次の共通評価を仮定する。

$$
|\operatorname{Rm}|_g\le C_0,\qquad i(p)\ge i_0>0.
$$

> 任意の $R>0$ に対して、次の範囲の全ての点で単射半径に共通の正の下界がある。

$$
d_g(p,q)\le R.
$$

> また任意の $\eta>0$ に対し、閉球 $\overline B_g(p,R)$ を半径 $\eta$ の開球で覆うのに必要な個数に、次元と仮定の定数、二つの半径のみで決まる上界がある。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$V_q(t)=\operatorname{Vol}_g(B_g(q,t))$ と書きます。前節の [正規座標評価](#lem-rcg7-normal-chart-bounds) の0階部分を基点に適用します。この部分は曲率自身の上界しか使っていません。共通半径 $s<i_0$ で $G\ge I/4$ なので、[正規球での基点からの距離](../../GEO/GEO14/index.md#cor-geo14-normal-distance) により座標球が測地球に対応します。[Riemann 体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) により体積密度は $\sqrt{\det G}\ge 2^{-n}$ です。これを座標球で積分すると

$$
V_p(s)\ge 2^{-n}\omega_n s^n=:v_*>0.
$$

$\omega_n$ は単位 Euclid 球の体積です。断面曲率は $|K|\le C_0$ で、Ricci 下界は $-(n-1)C_0g$ です。実際、単位ベクトルの Ricci 曲率はそれを含む正規直交基底における $n-1$ 個の断面曲率の和です（[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)）。

$v_{-C_0}(t)$ を同次元の定曲率 $-C_0$ の模型球体積とします。$d(p,q)\le R$ なら三角不等式から $B_g(p,s)\subset B_g(q,R+s)$。任意の $0<t\le R+s$ に対して [Bishop–Gromov 体積比較の系](../RCG4/index.md#cor-rcg4-volume-lower-bound)を $q$ で使うと

$$
V_q(t)\ge v_*\frac{v_{-C_0}(t)}{v_{-C_0}(R+s)}.
$$

$t=1$ を使うため、必要なら $R$ を $\max(R,1)$ に増やします。この単位球の下界と $|K|\le C_0$ を[一様単射半径下界](../RCG5/index.md#cor-rcg5-uniform-injectivity)に入れれば、$q$ に依存しない正の下界を得ます。

被覆については $\delta=\min(\eta/2,s/2)$ として、互いに距離が $\delta$ 以上離れた点を閉球内で順次選びます。各点を中心とする半径 $\delta/2$ の開球は互いに素で、$B_g(p,R+\delta)$ に含まれます。各球の体積は上の伝播式で

$$
w=v_*\frac{v_{-C_0}(\delta/2)}{v_{-C_0}(R+s)}>0
$$

以上です。[Bishop–Gromov 体積比較](../RCG4/index.md#thm-rcg4-bishop-gromov)と原点側の体積比1から $V_p(R+\delta)\le v_{-C_0}(R+\delta)$。従って選べる点の個数 $N$ は

$$
N\le v_{-C_0}(R+\delta)/w.
$$

選択が停止すれば、全ての点は選んだ中心のどれかから距離 $\delta$ 未満です。そうでなければさらに中心を追加できるからです。従って半径 $\eta$ の球で覆えます。
<!-- proof-end -->

半径 $R$ を固定したときの結論であり、単射半径の下界や被覆数を全多様体で共通にできるとは限りません。基点から遠い細い端は、有限範囲ごとに扱います。

## 4. 滑らかな幾何的コンパクト性

<a id="thm-rcg7-pointed-compactness"></a>

<!-- formal-statement-start -->
> **定理（基点付き滑らかな幾何的コンパクト性）**
>
> 連結完備な滑らかな境界なしの $n$ 次元基点付き Riemann 多様体の列 $(M_j,g_j,p_j)$ を取る。次元 $n$ は固定し、全ての $j$ に共通の $i_0>0$ と、各非負整数 $m$ に共通の有限定数 $C_m$ があり、

$$
i_{g_j}(p_j)\ge i_0,\qquad
\sup_{M_j}|\nabla^m\operatorname{Rm}(g_j)|_{g_j}\le C_m
\quad(m=0,1,2,\ldots)
$$

> とする。このとき、ある部分列が連結完備な滑らかな $n$ 次元基点付き Riemann 多様体へ基点付き滑らかな Cheeger–Gromov 収束をする。
<!-- formal-statement-end -->

証明の見取り図は次の通りです。有限範囲を有限個の小球で近似して点間距離の極限を作ります。各点の周囲では第2節の座標評価によって計量と座標変換を収束させ、距離の極限に滑らかな多様体の構造を入れます。最後に、各座標で得られた比較写像を貼り合わせて、定義に必要な一つの埋込みを作ります。各座標の収束だけで終わらせない点が重要です。

<!-- proof-start -->
### 証明

**段階1：距離の極限を作る。**

各正整数 $R,l$ について、[局所被覆の一様制御](#prop-rcg7-local-cover)により $\overline B_{g_j}(p_j,R)$ を半径 $2^{-l}$ の有限個の球で覆います。中心は閉球内に取れ、個数は $j$ に依存しない上限以下です。

中心を番号付けし、余った番号には $p_j$ を入れます。基点も一つの番号として含めます。全組 $(R,l)$ の番号を合わせると可算な点列の族 $z_{j,a}$ を得ます。番号 $a$ ごとに基点からの距離には共通の上界があります。

二つの番号 $a,b$ を固定すると $d_{g_j}(z_{j,a},z_{j,b})$ は有界な実数列です。可算個の組を順に列挙し、一つずつ収束部分列を取ります。第 $k$ 段階で得た部分列の第 $k$ 項を選ぶ（添字を増加させる）と、固定した段階以降の項は全てその段階の部分列に入ります。この対角抽出で全組について極限 $d(a,b)$ が存在します。

非負性、対称性、三角不等式は極限で保たれます。ただし異なる番号間の距離が0となることがあるので、距離0の番号を同一視します。その後 Cauchy 列による完備化を行い距離空間 $(X,d)$ とします。基点の番号の像を $p_\infty$ とします。完備化は、Cauchy 列の組の距離の極限を距離とし、その値が0の組を同一視する構成です。

以下、$q_j\in M_j$ が $x\in X$ に近づくとは、各番号 $a$ について $d_{g_j}(q_j,z_{j,a})\to d(x,z_a)$ となることを意味します。ここで $z_a$ は番号 $a$ の極限点です。この意味で次の事実を確認します。

- $d_{g_j}(p_j,q_j)$ が有界なら、任意の部分列からさらに部分列を取って $X$ の点に近づけます。実際、$q_j$ が入る共通の整数半径 $R$ を選びます。各 $l$ の被覆には有限個の番号しかないため、$q_j$ の距離 $2^{-l}$ 未満の中心番号を部分列上で固定できます。$l=1,2,\ldots$ と抽出して対角列を取れば、固定された中心の極限の間の距離は

  $$
  d(z_{a_l},z_{a_k})\le 2^{-l}+2^{-k}
  $$

  です。Cauchy 列なので $x\in X$ に収束します。三角不等式により、任意の番号 $a$ に対し距離の誤差の上極限は $2^{-l}+d(z_{a_l},x)$ 以下、$l\to\infty$ で0です。
- 全ての $x\in X$ はこの意味で近づく点列 $q_j$ を持ちます。番号点 $z_{a_l}$ を $x$ から距離 $2^{-l}$ 未満に選び、最初の $l$ 個の番号への距離の誤差が $2^{-l}$ 未満になるまで $j$ を大きくします。十分大きい添字で $q_j=z_{j,a_l}$ とし、$l$ をゆっくり無限大にすると全ての番号への距離が収束します。基点への距離も収束するので有界です。
- $q_j\to x$、$q'_j\to y$ なら $d_{g_j}(q_j,q'_j)\to d(x,y)$ です。上界は $x,y$ の近くの二つの番号点を経由する三角不等式、下界は $x$ の近くの一つの番号点から測った二点への距離の差で得られます。例えば $d(x,z_a)<\varepsilon$ として下極限は $d(y,z_a)-d(x,z_a)\ge d(x,y)-2\varepsilon$、上極限は $d(x,z_a)+d(y,z_a)\le d(x,y)+2\varepsilon$ です。

$X$ の有界な閉球はコンパクトです。実際、閉球より半径を1以上大きく取った元の閉球の有限被覆を使います。番号点で近似してから元の点列の距離を極限へ送れば、各 $x$ の近似列は最終的にこの大きな閉球に含まれるので、ある固定された中心番号が無限回選ばれます。距離を極限へ送れば $d(x,z_a)\le2^{-l}$ です。従って同じ有限個の中心の半径 $2^{1-l}$ の球で極限の閉球を覆えます。完備性とこの任意の細かさでの有限被覆から、どの点列にも Cauchy 部分列が存在し、閉球内に収束します。

さらに $X$ の二点には距離を実現する曲線があります。上で作った二点の近似列を結ぶ最短測地線を [Hopf–Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) で選び、区間 $[0,1]$ を一定速で走らせます。全ての測地線は基点から有限の共通距離に留まります。有理数時刻で逐次抽出すると、時刻 $s,t$ の極限点間の距離は $|s-t|d(x,y)$ です。完備性により有理数から全時刻に連続に延長でき、その曲線は長さ $d(x,y)$ を持ちます。ここで曲線を作るための追加抽出は二点ごとでよく、番号点の既に確定した距離を変えません。

**段階2：距離の極限に座標を入れる。**

各番号点 $z_a$ の元の中心 $z_{j,a}$ で正規直交基底を一つ選びます。第3節の[単射半径下界](#prop-rcg7-local-cover)と第2節の[座標評価](#lem-rcg7-normal-chart-bounds)から、中心ごとに共通半径 $4r_a>0$ で指数写像 $\psi_{j,a}:B_e(0,4r_a)\to M_j$ を取れます。半径は中心の基点からの距離の整数上界のみに依存するように選びます。したがって有界な範囲の中心には同じ正の下限の半径を使えます。

$H_{j,a}=\psi_{j,a}^*g_j$ と置きます。$I/4\le H_{j,a}\le4I$ で全階の微分は一様有界です。例えばコンパクトな小さい閉球上では、各 $m$ 階微分の次の階の上界がその微分の Lipschitz 定数を与えます。有界な実数列の部分列抽出を稠密な可算点集合上で行い、有限の細かい格子を通じて Lipschitz 評価を使うと、点ごとの Cauchy 性が一様 Cauchy 性になります。具体的には格子点までの距離を $\delta$、共通 Lipschitz 定数を $L$ とすれば、任意点での二項の差は格子点での差の最大に $2L\delta$ を足した値以下です。これは [Arzela-Ascoli定理](../../../基礎科目/RA/RA8/index.md#thm-ra8-arzela-ascoli) の証明で用いる抽出です。全階・全ての内部閉球・全番号 $a$ について対角抽出します。一様極限が微分と整合するのは、座標方向の線分で

$$
f_j(x+h u_i)-f_j(x)=\int_0^h\partial_i f_j(x+t u_i)\,dt
$$

の極限を取り、$h\to0$ とすることで確認できます。従って $H_{j,a}\to H_a$ は局所滑らかな収束で、$H_a$ は正定値です。

さらに各 $\psi_{j,a}$ の有理座標点の像を番号点の族に追加し、全ての旧番号との距離と新番号同士の距離が収束するよう対角抽出します。追加点は有限の基点距離にあり、段階1の有限被覆によりそれぞれの極限は既に $X$ 内にあります（固定した追加点に対する中心番号を各精度で選べば段階1と同じ Cauchy 列になる）。この操作は $X$ を変えません。

$|u|,|v|<r_a$ のとき、座標直線は長さ $2|u-v|$ 以下です。逆に、正規球 $B_{g_j}(z_{j,a},4r_a)$ を出る曲線は、基点からの距離の差だけで往復に少なくとも $6r_a$ を要し、座標直線の長さ $4r_a$ 未満より長くなります。球内の曲線は計量下界から Euclid 長の半分以上です。従って

$$
\tfrac12|u-v|\le d_{g_j}(\psi_{j,a}(u),\psi_{j,a}(v))
\le2|u-v|.
$$

有理点から連続に延長すると、同じ不等式を満たす $\psi_a:B_e(0,r_a)\to X$ が得られます。$d(z_a,\psi_a(u))=|u|$ は [正規球の距離公式](../../GEO/GEO14/index.md#cor-geo14-normal-distance) を極限に送ったものです。

逆に $d(z_a,x)<r_a$ なら段階1の近似列は十分大きい $j$ で正規球の半径 $r_a$ 内です。その逆座標から部分列を取れば $u$ に収束し、$|u|=d(z_a,x)<r_a$。座標距離の上界から $x=\psi_a(u)$ です。

よって $\psi_a$ は開球 $B_d(z_a,r_a)$ への同相写像です。番号点は稠密で有界範囲内の $r_a$ に正の下限があるので、この可算個の球は $X$ を覆います。

**段階3：座標変換と計量を貼り合わせる。**

二つの極限座標の重なりの内部のコンパクト集合を取ります。距離の収束は各座標内で一様です。実際、稠密点での収束と上の Lipschitz 評価で任意点へ延長できます。従って十分大きい $j$ では対応する元の点は相手の座標球内に入ります。そこで元の座標変換 $f_j=\psi_{j,b}^{-1}\circ\psi_{j,a}$ を考えます。

$$
H_{j,a}=(Df_j)^T(H_{j,b}\circ f_j)Df_j.
$$

両計量の上下界から $|Df_j v|\le4|v|$、逆微分も同じ上界です。接続係数をそれぞれ $\Gamma_{j,a},\Gamma_{j,b}$ とすると、[Levi-Civita 接続の一意性](../../GEO/GEO13/index.md#thm-geo13-levi-civita-existence)と[共変微分の座標公式](../../GEO/GEO13/index.md#prop-geo13-coordinate-formula)により

$$
\partial_i\partial_k f_j^\mu
=(\Gamma_{j,a})^l_{ik}\partial_l f_j^\mu
-(\Gamma_{j,b})^\mu_{\nu\sigma}(f_j)
  \partial_i f_j^\nu\partial_k f_j^\sigma.
$$

これは $\nabla_{\partial_i}\partial_k$ を $f_j$ で移したものを、像側で積の微分して展開した式です。第2節の全階評価で計量成分の微分は有界です。逆行列の各成分は余因子を行列式で割ったもので、行列式は下から正に押さえられるため、逆計量の全階微分も有界です。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) により $\Gamma$ の全階微分は有界です。

この式で $D^2 f_j$ を押さえ、さらに $m$ 回微分すれば右辺の $f_j$ の微分は高々 $m+1$ 階、左辺は $m+2$ 階なので帰納法で全階が有界です。段階2と同じ抽出を重なりの内部の可算個の閉小球で行います。

極限座標変換が $\psi_b^{-1}\circ\psi_a$ であることは段階1の距離の一意性から従います。逆向きの変換も同じ手順で滑らかなので滑らかな座標系になり、上の計量変換式も極限で保たれます。三つの座標の合成則は同じ $X$ の点を表すことから成立します。$X$ は距離空間なので Hausdorff、可算個の Euclid 球の座標から第二可算です。よって $M_\infty=X$ は滑らかな多様体、$H_a$ は一つの滑らかな計量 $g_\infty$ を定めます。

この計量の距離は元の $d$ と一致します。各座標の十分小さい部分で、二点を結ぶ最短曲線は大きな正規球から出ないという段階2の議論を使えます。例えば $B_e(0,r_a/4)$ 内の二点を結ぶ座標直線の長さは $r_a$ 以下、半径 $r_a$ の球を出て戻る長さは $3r_a/2$ 以上です。

従って両点間の距離は $B_e(0,r_a)$ 内の曲線の長さの下限で計算できます。$H_{j,a}\to H_a$ はその閉球の少し外まで成立し正定値なので、[長さの比較](#prop-rcg7-local-geometric-convergence)と同じ評価を全曲線に一様に使い、その下限を取れます。

極限座標の任意の点 $u\in B_e(0,r_a)$ についても、$\rho>0$ を選んで $\overline B_e(u,4\rho)\subset B_e(0,r_a)$ とします。$B_e(u,\rho/4)$ 内の二点を結ぶ座標直線の長さは $2(\rho/2)=\rho$ 以下です。一方、半径 $2\rho$ の球から出て戻る曲線は、計量下界 $I/4$ によって長さが少なくとも

$$
\tfrac12(2\rho-\rho/4)+\tfrac12(2\rho-\rho/4)
=7\rho/4
$$

です。この評価は元の各計量と極限計量の双方に成立します。したがって距離を計算する曲線を $B_e(u,2\rho)$ 内に制限でき、その閉包上の計量の一様収束を用いて先ほどと同じ長さの比較ができます。よって $d$ と $g_\infty$ の局所距離は一致します。

任意の区分的滑らかな曲線を有限個のそのような局所領域に分割すると、三角不等式から端点の $d$ は Riemann 長以下です。逆向きには段階1で得た距離実現曲線を細分し、各小区間の端点を局所計量の距離に任意に近い長さの区分的滑らかな曲線で結びます。長さの和は $d$ に任意に近くできるので Riemann 距離は $d$ 以下です。従って一致します。段階1により距離実現曲線が全ての二点を結び、$d$ は完備なので $M_\infty$ は連結完備です。

**段階4：一つの比較写像を作る。**

ここまでは局所比較写像 $\psi_{j,a}\circ\psi_a^{-1}$ があるだけです。重なり上でこれらは相手側の座標に直すと恒等写像へ全階で近づきますが、有限の $j$ で完全に一致するとは限りません。

任意のコンパクト領域 $K$ を取り、内部に $K$ を含む有限個の座標を選びます（基点の座標も含めます）。各座標の中に閉包がコンパクトに含まれる小領域を選んで $K$ を覆います。これらを一つずつ追加して比較写像を作ります。

具体的に、既に作った写像 $P_j$ が開集合 $U$ 上にあり、新しい座標 $V=\psi_a(B_e(0,r_a))$ を追加するとします。必要なコンパクト集合を含み、閉包が $U\cup V$ 内でコンパクトとなる開集合 $W$ を取ります。

[滑らかな1の分割の存在](../../GEO/GEO4/index.md#thm-geo4-partition-of-unity)により $U,V$ に従属する非負関数 $\chi_U,\chi_V$ で和が1となるものを取ります。

ここで台とは、関数が非零になる点の集合の閉包を指します。1 の分割の台はそれぞれ $U,V$ に含まれるので、

$$
L=\overline W\cap\operatorname{supp}\chi_U
\cap\operatorname{supp}\chi_V
\subset U\cap V
$$

はコンパクトです（閉包と台は $U\cup V$ 内で取ります）。$L$ の新座標は開球 $B_e(0,r_a)$ の内部にコンパクトに含まれ、その境界まで正の余裕があります。既存の比較写像の座標収束により、十分大きい $j$ で $L$ の近傍でも $\psi_{j,a}^{-1}P_j$ が定義され、その値は $B_e(0,r_a)$ に入ります。そこで $L$ の近傍では新しい写像を

$$
\widetilde P_j(x)=\psi_{j,a}\left(
  \chi_U(x)\psi_{j,a}^{-1}(P_j(x))
  +\chi_V(x)\psi_a^{-1}(x)\right)
$$

と定めます。$V$ の座標像は凸な Euclid 球であり、二つの座標値はともにその中にあるため、重みが非負で和が1の平均も座標内です。

両方の台が重ならない領域には、次のように定義を延長します。

- $\operatorname{supp}\chi_V$ の外では、既存の写像 $P_j$ のみを使います。
- $\operatorname{supp}\chi_U$ の外では、新しい写像 $\psi_{j,a}\circ\psi_a^{-1}$ のみを使います。

これらの開領域と $L$ の近傍は $W$ を覆います。重なる部分では上の式が対応する元の写像と一致するので、逆写像の定義域外で式を評価することなく滑らかな写像が得られます。

基点を含む既存領域内の小さい閉近傍を選び、そこで $\chi_U=1$ となるよう分割を選びます。

この式を新座標 $y=\psi_a^{-1}(x)$ で見ると、括弧内と $y$ の差は

$$
\chi_U(\psi_a(y))
\bigl(\psi_{j,a}^{-1}P_j\psi_a(y)-y\bigr).
$$

第二因子が全階で0へ収束し、第一因子は固定された滑らかな関数です。積の微分と座標変換の収束により、貼り合わせ後も全ての座標で比較写像は極限の座標変換に近づきます。有限回の追加では、各回の $W$ をそれまでの小領域と新しい小領域の閉包を含むよう選び、最後に $K$ の近傍で一つの写像を得ます。この構成は Smith の文献 Appendix B, Proposition B.9 の貼り合わせに対応します。

局所座標での微分が恒等行列へ収束するため、コンパクトな小領域上で十分大きい $j$ では可逆です。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) により局所微分同相です。

コンパクトな $K$ の近傍の、閉包が構成領域に含まれる開集合へ制限すれば、十分大きい $j$ で一対一にもなります。そうでないと相異なる $x_j,y_j$ が同じ像を持ち、コンパクト性により部分列で $x_j\to x,y_j\to y$ とできます。局所座標での比較写像の収束と段階1の距離評価から両像間の距離は $d(x,y)$ に収束するので $x=y$ です。

その点の凸な小座標球で比較写像の座標表示を $F_j$ とすると、十分大きい $j$ で $\|DF_j-I\|\le1/2$。線分積分から

$$
|F_j(u)-F_j(v)-(u-v)|\le\tfrac12|u-v|,
$$

よって異なる二点の像は異なります。これは衝突と矛盾します。したがって比較写像は埋込みです。基点の座標の中心から構成を始め、その近くの写像を変えないよう選べば基点を保ちます。

最後に $K=\overline B_{g_\infty}(p_\infty,k+1)$ として各正整数 $k$ に対しこの構成を行い、$U_k=B_{g_\infty}(p_\infty,k)$ に制限します。

コンパクト性は段階1から得られています。可算座標系の各座標内の閉小球を可算に列挙し、その内部が全てのコンパクト集合を局所的に覆うようにします。第 $k$ 段階では最初の $k$ 個のうち $U_k$ に含まれる全ての閉小球で、$k$ 階までの誤差が $1/k$ 未満になるほど大きい元の添字 $j_k$ を選びます。

局所比較写像を $f$ と書けば引き戻しの成分は $(Df)^T(H_{j,a}\circ f)Df$ です。写像と計量成分の全階収束を積と合成に適用すると、引き戻し計量もその誤差を任意に小さくできます。

$j_k$ を増加させれば、任意の固定コンパクト集合と固定微分階数は最終的にこの制御に入ります。従って $\Phi_k:U_k\to M_{j_k}$ は [基点付き滑らかな Cheeger–Gromov 収束](#def-rcg7-pointed-smooth-convergence) を満たします。
<!-- proof-end -->

この定理は曲率導関数の上界を全域に課した形です。基点から任意の有限半径ごとに上界を課す局所版も重要です（Topping, Lectures on the Ricci Flow, §7.1, Theorem 7.1.3）。その場合には体積比較や座標評価に使う球を一段大きく取って、必要な曲率上界を確保します。

## 5. 極限を実際に計算する

### 半径が無限大になる球面

$M_j=S^n(j)\subset\mathbb R^{n+1}$ を半径 $j$ の標準球面、$p_j=(0,\ldots,0,j)$ とします。[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor)では曲率成分が計量と定数 $1/j^2$ で表され、計量両立性から $\nabla\operatorname{Rm}=0$ です。従って曲率自身は一様有界で高階導関数は全て0です。大円測地線は対蹠点まで最短なので単射半径は $\pi j$ です。

極限を $(\mathbb R^n,I,0)$ とし、$U_j=B_e(0,j/2)$ 上で

$$
\Phi_j(x)=(x,\sqrt{j^2-|x|^2})
$$

と置きます。これは北半球の開部分への滑らかな埋込みで基点を保ちます。引き戻し計量は

$$
(\Phi_j^*g_j)_{ab}=\delta_{ab}+\frac{x_ax_b}{j^2-|x|^2}.
$$

実際、最後の成分の偏微分は $-x_a/\sqrt{j^2-|x|^2}$ で、周囲の Euclid 内積を取れば上式になります。固定した $|x|\le L$ で $j>2L$ なら

$$
\frac{x_ax_b}{j^2-|x|^2}
=j^{-2}x_ax_b(1-j^{-2}|x|^2)^{-1}.
$$

$t=j^{-2}$ とすると $(x,t)\mapsto x_ax_b/(1-t|x|^2)$ は $|x|\le L$、$0\le t\le1/(4L^2)$ の近傍で滑らかです（$L>0$）。

任意階の $x$ 微分はそのコンパクト集合上で有界なので、外側の $j^{-2}$ を掛ければ0へ収束します。開集合 $U_j$ は全コンパクト集合を最終的に含み、[基点付き滑らかな Cheeger–Gromov 収束](#def-rcg7-pointed-smooth-convergence) から球面列は平坦な $\mathbb R^n$ に収束します。球面全体を平面へ写す必要はありません。

### 曲率は0でも崩壊する

[RCG5の平坦トーラスの計算](../RCG5/index.md#cor-rcg5-uniform-injectivity) と同じく、$M_j=(\mathbb R/\epsilon_j\mathbb Z)\times(\mathbb R/\mathbb Z)$、$\epsilon_j\downarrow0$ の平坦積計量を考えます。曲率と全共変微分は0ですが、単射半径は $\epsilon_j/2$、全体積は $\epsilon_j$ です。もし二次元の滑らかな極限があれば、その中の閉じた小座標球 $K$ は正の体積を持ち、[引き戻し計量の収束と幾何量](#prop-rcg7-local-geometric-convergence) により像の体積は $\operatorname{Vol}_{g_\infty}(K)>0$ へ収束するはずです。しかし像の体積は $\epsilon_j$ 以下なので矛盾します。

一方、距離だけを比較するなら、異なる次元の空間も近づくことができます。点の対応を一対一にする必要はなく、対応する点同士の距離の誤差を調べます。直積 $X\times Y$ の部分集合を使って、各 $x\in X$ に少なくとも一つの $y\in Y$、各 $y\in Y$ に少なくとも一つの $x\in X$ が組になるようにします。これが両射影の全射性です。距離差の絶対値の上限を歪みと呼びます。

<a id="def-rcg7-gh-distance"></a>

<!-- formal-statement-start -->
> **定義（Gromov–Hausdorff 距離）**
>
> 空でないコンパクト距離空間 $(X,d_X),(Y,d_Y)$ に対し、集合 $\mathcal C\subset X\times Y$ の両方への射影が全射であるとき、これを対応という。その歪みを

$$
\operatorname{dis}(\mathcal C)=
\sup_{(x,y),(x',y')\in\mathcal C}
|d_X(x,x')-d_Y(y,y')|
$$

> とする。全ての対応について歪みの下限を取り、

$$
d_{\mathrm{GH}}(X,Y)=\tfrac12\inf_{\mathcal C}\operatorname{dis}(\mathcal C)
$$

> を Gromov–Hausdorff 距離とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rcg7-gh-distance -->
**定義の確認**：二点距離空間 $X=\{x_0,x_1\},Y=\{y_0,y_1\}$ の異なる二点間の距離をそれぞれ1, 2とします。どちらも有限でコンパクトです。対応 $\mathcal C=\{(x_0,y_0),(x_1,y_1)\}$ は両射影が全射で、同じ組を比較した誤差は0、異なる組を比較した誤差は1です。従って歪みは1。逆に任意の対応には $y_0,y_1$ のそれぞれに対応する組が存在し、$X$ 側の距離は0または1、$Y$ 側の距離は2なので歪みは1以上です。下限は1、距離は $1/2$ です。
<!-- definition-example-end -->

これはコンパクト距離空間を等長同型で同一視したときに距離になる量です（Burago–Burago–Ivanov, A Course in Metric Geometry, §7.3）。ここではその一般論ではなく、対応から距離の上界を得る操作だけを使います。

トーラスから長さ1の円への射影 $\pi$ は全射で、積計量による距離は短い方の円弧の長さ $a$（薄い方向）、$b$（長い方向）を用いて $\sqrt{a^2+b^2}$ です。実際、平面へ持ち上げた端点間の直線の長さを格子平行移動について最小化すれば、二方向の最短差を別々に選べます。$0\le a\le\epsilon_j/2$ なので

$$
0\le\sqrt{a^2+b^2}-b\le a\le\epsilon_j/2.
$$

対応 $\mathcal C=\{(z,\pi(z)):z\in M_j\}$ は両射影が全射で歪みが $\epsilon_j/2$ 以下、従って [Gromov–Hausdorff 距離の定義](#def-rcg7-gh-distance) より距離は $\epsilon_j/4$ 以下です。距離だけの極限は一次元の円ですが、二次元の滑らかな Cheeger–Gromov 極限は存在しません。単射半径下界はこのような次元の崩壊を防ぎます。

## 6. 演習

<a id="ex-rcg7-a01"></a>
### RCG7-A01 定数倍と比較写像

- Level: A

$(\mathbb R^n,9I,0)$ の定数列が $(\mathbb R^n,I,0)$ に基点付き滑らかに収束するための写像を作り、全条件を確認せよ。

<!-- solution-start -->
$U_j=B_e(0,j)$、$\Phi_j(x)=x/3$ とします。これは開球から半径 $j/3$ の球への微分同相で、原点を原点へ写します。$D\Phi_j=I/3$ だから

$$
\Phi_j^*(9I)=(I/3)^T(9I)(I/3)=I.
$$

計量の差は恒等的に0なので、任意階の微分の差も0です。開球は増大し任意のコンパクト集合を最終的に含み、極限計量と元の計量は完備です。従って[基点付き滑らかな Cheeger–Gromov 収束](#def-rcg7-pointed-smooth-convergence)の条件を全て満たします。
<!-- solution-end -->

<a id="ex-rcg7-a02"></a>
### RCG7-A02 長さと体積の誤差

- Level: A

二次元の固定領域上で $0.81g\le h\le1.21g$ とする。曲線の長さと領域の体積の比を挟め。

<!-- solution-start -->
接ベクトルの長さの二乗を挟む条件なので、平方根を取って $0.9|v|_g\le|v|_h\le1.1|v|_g$。曲線速度に代入して積分すると

$$
0.9L_g\le L_h\le1.1L_g.
$$

体積については $g$ 正規直交基底で $h$ の二固有値がともに $[0.81,1.21]$ に属します。その積の平方根が体積密度の比であり、$0.81\le\sqrt{\lambda_1\lambda_2}\le1.21$ です。積分して $0.81\operatorname{Vol}_g\le\operatorname{Vol}_h\le1.21\operatorname{Vol}_g$ を得ます。これは [幾何量の収束の命題](#prop-rcg7-local-geometric-convergence) の評価を具体化したものです。
<!-- solution-end -->

<a id="ex-rcg7-a03"></a>
### RCG7-A03 基点の体積を移す

- Level: A

完備平坦三次元多様体で $V_p(1)=\operatorname{Vol}_g(B_g(p,1))\ge1$ とする。$d(p,q)\le2$ の点の半径 $1/2$ の球体積を下から評価せよ。

<!-- solution-start -->
三角不等式から $B_g(p,1)\subset B_g(q,3)$、従って $V_q(3)\ge1$。曲率0なので Ricci 下界0です。[体積下界の伝播](../RCG4/index.md#cor-rcg4-volume-lower-bound)を $q$、小半径 $1/2$、大半径3に適用し、模型体積 $v_0(t)=4\pi t^3/3$ を代入すると

$$
V_q(1/2)\ge V_q(3)\frac{v_0(1/2)}{v_0(3)}
\ge\frac{(1/2)^3}{3^3}=\frac1{216}.
$$

評価は $q$ に依存しません。
<!-- solution-end -->

<a id="ex-rcg7-a04"></a>
### RCG7-A04 曲率上界だけの限界

- Level: A

長さ $2/j$ の円と長さ3の円の平坦積トーラスについて、単射半径、全体積、曲率を求めよ。$j\ge1$ とする。

<!-- solution-start -->
平面の格子は $(2m/j,3k)$（$m,k$ は整数）です。非零格子ベクトルの長さは $2/j$ 以上で、$(m,k)=(1,0)$ で等号です。開球内の二点が同じ商の点を表すには差が非零格子ベクトルである必要があるため、半径 $1/j$ までは単射、それを超えると $(\pm1/j,0)$ が衝突します。

[単射半径](../RCG5/index.md#def-rcg5-injectivity-radius) は $1/j$。基本長方形の面積は $(2/j)3=6/j$ です。局所座標で計量が恒等行列なので [Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) の計量偏微分は全て0です。[曲率の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) の接続係数の微分と積も全て0です。単射半径下界がなく、[滑らかな幾何的コンパクト性の定理](#thm-rcg7-pointed-compactness) は適用できません。
<!-- solution-end -->

<a id="ex-rcg7-b01"></a>
### RCG7-B01 対角抽出を実行する

- Level: B

固定した半径の閉 Euclid 球上の滑らかな実数値関数列 $f_j$ について、全階の微分が一様有界とする。内部の任意の内部閉球上で全階の微分が一様収束する部分列を構成せよ。

<!-- solution-start -->
内部全体を覆う増大する閉球 $K_l$ を取り、その上の有理座標点と多重添字 $\alpha$ の組を可算に列挙します。$\partial^\alpha$ は第2節で導入した多重添字による偏微分、$u_i$ は第 $i$ 標準基底ベクトル（多重添字では第 $i$ 成分を1増やす添字）です。$\partial^\alpha f_j$ の各点での値は有界なので一つずつ収束部分列を取り、対角列を選びます。

固定した $l,\alpha$ では次階微分の上界から共通 Lipschitz 定数 $L$ が得られます。任意の $\varepsilon>0$ に対して有限個の有理点で $K_l$ を半径 $\delta<\varepsilon/(4(L+1))$ の球で覆います。十分大きい二添字 $j,k$ の格子点での差は $\varepsilon/2$ 未満なので、任意の $x\in K_l$ では

$$
|\partial^\alpha f_j(x)-\partial^\alpha f_k(x)|
\le 2L\delta+\varepsilon/2<\varepsilon.
$$

従って一様 Cauchy で、連続な極限 $F_\alpha$ を持ちます。内部の線分で

$$
\partial^\alpha f_j(x+h u_i)-\partial^\alpha f_j(x)
=\int_0^h\partial^{\alpha+u_i}f_j(x+t u_i)\,dt
$$

の極限を取り、$h$ で割って $h\to0$ とすれば $\partial_i F_\alpha=F_{\alpha+u_i}$。$F_0$ は滑らかで任意の内部閉球上で全階の微分が一様収束します。これは第4節の座標成分抽出をスカラー関数について再構成したものです。
<!-- solution-end -->

<a id="ex-rcg7-b02"></a>
### RCG7-B02 放射方向の積分評価

- Level: B

行列 $\mathcal R(t)$ が $\|\mathcal R(t)\|\le1/8$ を満たし、$J''=-\mathcal R J$、$J(0)=0$、$J'(0)=v$ とする。$t\in[0,1]$ で $S=\sup |J(t)|$ を押さえ、$|J(1)-v|$ を評価せよ。

<!-- solution-start -->
一度積分して $J'(t)=v-\int_0^t\mathcal R(s)J(s)\,ds$、さらに積分して

$$
J(t)=tv-\int_0^t(t-s)\mathcal R(s)J(s)\,ds.
$$

よって $|J(t)|\le|v|+(1/8)S(t^2/2)\le |v|+S/16$。上限を取って $(15/16)S\le|v|$、すなわち $S\le16|v|/15$ です。$t=1$ の式から

$$
|J(1)-v|\le S/16\le |v|/15.
$$

従って $14|v|/15\le |J(1)|\le16|v|/15$。第2節の[正規座標評価](#lem-rcg7-normal-chart-bounds)における $E$ の上下界の機構と同じです。
<!-- solution-end -->

<a id="ex-rcg7-b03"></a>
### RCG7-B03 座標写像の貼り合わせ

- Level: B

区間 $(-2,2)$ 上の滑らかな固定関数 $\chi$ が $0\le\chi\le1$ を満たすとする。二つの比較写像の座標表示が $F_j(x)=x+j^{-1}\sin x$ と恒等写像 $x$ であるとき、$P_j=\chi F_j+(1-\chi)x$ が局所滑らかに恒等写像へ収束し、固定した閉区間上で最終的に単射になることを示せ。

<!-- solution-start -->
この問題の変数は $x$ だけです。プライムと $(m)$ はそれぞれ $d/dx$ と $d^m/dx^m$ を表します。差は $P_j-x=j^{-1}\chi(x)\sin x$ です。固定閉区間では $\chi$ とその全階微分は有界で、$\sin x$ の全階微分も有界です。任意の $m$ について [積の微分公式](../../../基礎科目/RA/RA3/index.md#prop-ra3-product-rule) を帰納的に適用すると

$$
\frac{d^m}{dx^m}(P_j-x)=j^{-1}\sum_{k=0}^m
\binom mk\chi^{(k)}(\sin x)^{(m-k)}
$$

であり、一様に0へ収束します。特に

$$
|P'_j-1|\le j^{-1}(\sup|\chi'|+1).
$$

右辺が $1/2$ 以下になる $j$ では $P'_j\ge1/2$。$x<y$ の二点について積分すると $P_j(y)-P_j(x)\ge(y-x)/2>0$ で単射です。局所座標で写像を平均したあと微分を確認する必要がある理由です。
<!-- solution-end -->

<a id="ex-rcg7-b04"></a>
### RCG7-B04 崩壊する距離と体積

- Level: B

長さ $1/j$ の円と長さ4の円の平坦積トーラスと、長さ4の円の Gromov–Hausdorff 距離を上から評価せよ。また二次元滑らかな極限がないことを示せ。

<!-- solution-start -->
射影 $\pi$ は全射です。二点間の薄い方向の短い円弧長は $0\le a\le1/(2j)$、長い方向は $0\le b\le2$。トーラス距離は $\sqrt{a^2+b^2}$、像の距離は $b$ です。$\sqrt{a^2+b^2}\le a+b$ から歪みは $1/(2j)$ 以下です。射影のグラフは両空間を覆う対応なので [Gromov–Hausdorff 距離の定義](#def-rcg7-gh-distance) より距離はその半分 $1/(4j)$ 以下です。

一方、全体積は $4/j$。二次元滑らかな極限があるなら、その中の正の体積を持つ小さい閉座標球の像の体積が [幾何量の収束の命題](#prop-rcg7-local-geometric-convergence) により正の値に収束します。しかし各像の体積は $4/j\to0$ 以下なので矛盾です。
<!-- solution-end -->

<a id="ex-rcg7-c01"></a>
### RCG7-C01 円柱の拡大極限を構成する

- Level: C

平坦円柱 $M_j=(\mathbb R/(2\pi j)\mathbb Z)\times\mathbb R$ に積計量を入れ、基点を $([0],0)$ とする。幾何的コンパクト性の仮定を検証し、さらに定理に頼らず具体的な埋込みで平面への収束を示せ。有限範囲に限定する理由も述べよ。

<!-- solution-start -->
局所座標は平面の座標と同じ計量であり、[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) から接続係数は0、[曲率の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) から曲率は0です。零テンソルの共変微分は全て0です。完備性は、二点間距離が円周方向の最短円弧長と直線方向の差の二乗和の平方根であることから、各方向の Cauchy 列が収束することで確認できます。

指数写像は平面から円柱への商写像です。非零の格子差は $(2\pi jm,0)$（非零整数 $m$）であり、その最小長は $2\pi j$。半径 $\pi j$ 以下の開球の二点の差はこれより短く、半径 $\pi j$ を超えると $(\pi j,0)$ と $(-\pi j,0)$ が衝突します。

微分は局所恒等なので [単射半径](../RCG5/index.md#def-rcg5-injectivity-radius) は $\pi j\ge\pi$。従って [基点付き滑らかな幾何的コンパクト性](#thm-rcg7-pointed-compactness) の全仮定を満たします。

具体的には $U_j=B_e(0,j)$ として

$$
\Phi_j(x,y)=([x],y)
$$

を取ります。$U_j$ 内の二点が同じ像を持つなら $y$ が一致し、$x$ の差は $2\pi j$ の整数倍です。しかし差の絶対値は $2j<2\pi j$ なので0、すなわち写像は単射です。微分は恒等行列なので像への微分同相であり、引き戻し計量は全域で $I$、差の全微分は0です。原点を保ち、$U_j$ は全てのコンパクト集合を最終的に含み、極限の平面は完備です。よって [収束の定義](#def-rcg7-pointed-smooth-convergence) を満たします。

平面全域でこの商写像を使うと $(0,0)$ と $(2\pi j,0)$ が同じ像になり、埋込みではありません。有限範囲を順に大きくする定義が、曲率が0でも大域的な周期性の異なる空間の比較を可能にしています。
<!-- solution-end -->

## 7. 次の講義へ

本講の定理により、曲率とその導関数を制御し基点で単射半径が縮まない列から、滑らかな極限を取り出せるようになりました。次講では計量のスケール変換でこれらの仮定がどう変化するかを計算し、幾何的な拡大極限を作る方法を学びます。

## 参考文献

- P. Topping, [Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/), Cambridge University Press, 2006, §7.1, Definition 7.1.1, Theorem 7.1.3.
- G. Smith, [An Arzela-Ascoli theorem for immersed submanifolds](https://doi.org/10.5802/afst.1168), Annales de la Faculté des sciences de Toulouse, 16 (2007), 817–866, Appendix B, 特に Proposition B.9（局所比較写像の貼り合わせ）。

- D. Burago, Y. Burago, S. Ivanov, [A Course in Metric Geometry](https://doi.org/10.1090/gsm/033), AMS, 2001, §7.3（対応による距離）。
