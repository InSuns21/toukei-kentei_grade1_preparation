# RCG3 Jacobi場とRiccati方程式・Laplace比較

前提：[RCG2](../RCG2/index.md)。曲率の符号は [GEO16 の曲率作用素の定義](../../GEO/GEO16/index.md#def-geo16-curvature) および RCG1 と同じです。

## 1. 一本の測地線から距離球面全体の広がりへ

前講の [Hessian 比較定理](../RCG2/index.md#thm-rcg2-hessian-comparison) では、放射方向を含む全ての平面の断面曲率に下界を要求しました。しかし体積の増え方を調べたいなら、各方向の二階微分を別々に知る必要はありません。その和を直接評価できないでしょうか。

連結完備で境界のない $n\ge2$ 次元 Riemann 多様体 $(M,g)$ の点 $p$ と単位ベクトル $u\in T_pM$ を固定します。

[指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) により $\gamma(t)=\exp_p(tu)$ とし、$\dot\gamma=d\gamma/dt$ はその速度です。

$d=n-1$ と書きます。ここで $d$ は次元を表す整数であり、距離関数は $r(q)=d_g(p,q)$ と表記します。$d_g$ は [Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance)、完備性はこの距離に関するものです。

接続 $\nabla$ は [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) とし、関数 $r$ に対する $\nabla r$ は [Riemannian 勾配](../../GEO/GEO12/index.md#def-geo12-gradient) を表します。

[GEO15 の切断時刻](../../GEO/GEO15/index.md#def-geo15-cut-time) を $c_p(u)$ とします。$0<t<c_p(u)$ では [切断点集合の外での距離の滑らかさ](../RCG2/index.md#thm-rcg2-distance-regularity) が使え、$\nabla r(\gamma(t))=\dot\gamma(t)$ です。

放射方向に直交する接ベクトルの空間を法空間 $N_t=\dot\gamma(t)^\perp$ とします。これは $\gamma(t)$ での接空間の部分空間で、単位速度と直交するので次元は $d$ です。

$N_0=u^\perp$ の正規直交基底を平行移動して $E_1(t),\ldots,E_d(t)$ を作ります。

[平行移動の等長性](../../GEO/GEO13/index.md#prop-geo13-parallel-isometry) と[測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation)により、各時刻でこれは $N_t$ の正規直交基底です。

以後、$N_t$ のベクトルをこの基底で列ベクトルとして表します。

曲線に沿う場 $Y(t)=\sum_{i=1}^d y_i(t)E_i(t)$ に対し、[曲線に沿う共変微分](../../GEO/GEO13/index.md#def-geo13-curve-covariant-derivative) と平行性 $DE_i/dt=0$ から

$$
\frac{DY}{dt}=\sum_{i=1}^d
\left(\frac{dy_i}{dt}E_i+y_i\frac{DE_i}{dt}\right)
=\sum_{i=1}^d y_i'(t)E_i(t).
$$

従って場の $Y'$ は $DY/dt$、$Y''$ は $D(Y')/dt$ と書き、成分・行列・スカラーのプライムは通常の $t$ 微分を表します。行列は成分ごとに微分します。添字 $i,j$ は法空間では $1,\ldots,d$ を走ります。

$R_t$ は $X\mapsto R(X,\dot\gamma)\dot\gamma$ のこの基底での $d\times d$ 行列です。

[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) により $g(R(X,\dot\gamma)\dot\gamma,\dot\gamma)=0$ なので出力は $N_t$ に属します。列 $j$ の第 $i$ 成分は

$$
(R_t)_{ij}=g(R(E_j,\dot\gamma)\dot\gamma,E_i)
=g(R(E_i,\dot\gamma)\dot\gamma,E_j).
$$

最後の等号は曲率の対交換と二回の反対称性によります。従って $R_t$ は対称行列です。$\mathsf T$ は転置、$\operatorname{tr}$ は対角成分の和（跡）を表します。

[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) に $\dot\gamma$ を加えた正規直交基底を代入すると

$$
\operatorname{tr}R_t
=\sum_{i=1}^d g(R(E_i,\dot\gamma)\dot\gamma,E_i)
=\operatorname{Ric}(\dot\gamma,\dot\gamma).
$$

放射方向自身の項は曲率の反対称性により0です。

[GEO17 の Jacobi 場](../../GEO/GEO17/index.md#def-geo17-jacobi) は測地線の初期条件を少し変えたときのずれを表します。[Jacobi 方程式](../../GEO/GEO17/index.md#def-geo17-jacobi) は $Y''+R(Y,\dot\gamma)\dot\gamma=0$ です。法空間に値を取る場を法 Jacobi 場と呼びます。上の平行基底表示ではこの方程式は列ベクトル $y$ に対して $y''+R_ty=0$ になります。

始点の値を0とし、第 $j$ 基底ベクトルを初期微分に持つ解の成分を第 $j$ 列に並べると、初速度のずれを全法方向について扱える一つの $d\times d$ 行列が得られます。$I_d$ は $d$ 次単位行列です。

<a id="def-rcg3-jacobi-tensor"></a>

<!-- formal-statement-start -->
> **定義（放射 Jacobi テンソル）**
> $n\ge2$ 次元 Riemann 多様体の単位速測地線 $\gamma:[0,T]\to M$ に沿う法空間 $\dot\gamma(t)^\perp$ の平行正規直交基底を取る。
>
> $d=n-1$、$R_t$ は $X\mapsto R(X,\dot\gamma)\dot\gamma$ のこの基底での行列とする。
>
> 次の行列初期値問題の解 $J$ を放射 Jacobi テンソルとする。
>
$$
J''+R_t J=0,\qquad J(0)=0,\qquad J'(0)=I_d.
$$
>
> 各列は $N_t$ に値を持つ Jacobi 場の成分を表す。
<!-- formal-statement-end -->

各列について線形二階常微分方程式の初期値一意性が使えるので、この行列は一意に定まります。

任意の初期微分 $w\in N_0$ の成分を $v$ と書くと、対応する場の成分は $J(t)v$ です。

実際、その初期値は0、初期微分は $I_d v=v$ で、方程式も線形性により成立します。

<!-- definition-example-start: def-rcg3-jacobi-tensor -->
**定義の確認**：Euclid 空間では $R_t=0$ なので $J(t)=tI_d$ と置くと、方程式と二つの初期条件を全て満たします。

$$
J''+R_tJ=0,\qquad J(0)=0,\qquad J'(0)=I_d.
$$

例えば三次元で $p=0$、$u=(0,0,1)$ とし、法空間の平行基底を $(1,0,0),(0,1,0)$ とします。$w=(a,b,0)$ の成分 $v=(a,b)^{\mathsf T}$ に対して

$$
J(t)v=(ta,tb)^{\mathsf T}
$$

となり、元の接ベクトルは $(ta,tb,0)$ です。これは測地線変分 $\gamma_s(t)=t(u+sw)$ を $t$ を固定して $s$ で微分した $\left.\partial\gamma_s(t)/\partial s\right|_{s=0}=tw$ と一致します。変分の各測地線が単位速である必要はなく、中心の $\gamma_0$ は単位速です。
<!-- definition-example-end -->

[GEO17 の指数写像の微分と Jacobi 場](../../GEO/GEO17/index.md#prop-geo17-exp-jacobi) から、基底による同一視を戻すと $J(t)v$ は $(d\exp_p)_{tu}(tw)$ の成分です。

[GEO17 の共役点](../../GEO/GEO17/index.md#def-geo17-conjugate) が生じるとは、両端が0である非零 Jacobi 場が存在することです。

その場を $Y$ とし、放射成分を $h=g(Y,\dot\gamma)$ と置きます。

[測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation) から $D\dot\gamma/dt=0$ です。[計量両立性による内積の微分](../../GEO/GEO13/index.md#prop-geo13-parallel-isometry) を二回使い、[Jacobi 方程式](../../GEO/GEO17/index.md#def-geo17-jacobi) と [曲率テンソルの反対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) を代入すると

$$
h'=g(Y',\dot\gamma),\qquad
h''=g(Y'',\dot\gamma)
=-g(R(Y,\dot\gamma)\dot\gamma,\dot\gamma)=0.
$$

両端が0なら一次関数 $h$ は恒等的に0です。

従ってその場は法方向にあり、初期微分も法方向です。初期値と初期微分がともに0なら線形方程式の一意性から零の場になるため、初期微分は非零です。

逆に $J(t)v=0$ となる非零 $v$ があれば、初期微分が $v$ である非零の場が両端で0です。

こうして $J(t)$ の非可逆性と共役点の存在が同値になります。

特に $0<t<c_p(u)$ では共役点がないことが [距離の滑らかさの定理](../RCG2/index.md#thm-rcg2-distance-regularity) の証明で示されているので、$J(t)$ は可逆です。切断時刻と最初の共役時刻は必ずしも一致しません。

## 2. 二階の方程式から一階の方程式へ

$J$ は初速度のずれを現在のずれに変換します。現在のずれを入力として、その変化率を直接出力できる行列が欲しくなります。現在の成分が $x=Jv$ なら、初期微分の成分 $v$ を固定したまま微分すると変化率は $J'v$ です。

$J$ が可逆な時刻では $v=J^{-1}x$ を代入できるため、変化率は

$$
J'v=J'J^{-1}x
$$

となります。これをスカラーの対数微分 $f'/f$（$f>0$ なら $(\log f)'$）に対応させ、行列の対数微分と呼びます。

<a id="def-rcg3-radial-shape-operator"></a>

<!-- formal-statement-start -->
> **定義（放射 Jacobi テンソルの対数微分）**
> 放射 Jacobi テンソル $J$ が可逆な時刻に、その対数微分を
>
$$
S(t)=J'(t)J(t)^{-1}
$$
>
> と定める。
<!-- formal-statement-end -->

ここで対数微分という名称はスカラーの $f'/f$ に対応します。行列の対数を計算したものではなく、積の順序も固定されています。

<!-- definition-example-start: def-rcg3-radial-shape-operator -->
**定義の確認**：[放射 Jacobi テンソル](#def-rcg3-jacobi-tensor) の Euclid 空間での例 $J=tI_d$ を使います。$t>0$ なら $J(t)(t^{-1}I_d)=I_d$ なので可逆であり、$J'=I_d$ です。従って

$$
S=I_d(t^{-1}I_d)=t^{-1}I_d.
$$

現在のずれ $x=tv$ に作用させると $Sx=x/t=v$ となり、場の変化率 $J'v=v$ と一致します。$t=0$ では可逆性の条件を満たさないので $S$ は定義されません。
<!-- definition-example-end -->

この行列が対称になることは後で和を評価するときに重要です。さらに、もとの [Jacobi 方程式](../../GEO/GEO17/index.md#thm-geo17-geodesic-variation-jacobi) を使えば逆行列の微分から一階の方程式が得られます。

<a id="prop-rcg3-matrix-riccati"></a>

<!-- formal-statement-start -->
> **命題（行列 Riccati 方程式）**
> 単位速測地線に沿う放射 Jacobi テンソル $J$ とその対数微分 $S$ を考える。$J$ が可逆な時刻の区間で $S$ は対称行列であり、
>
$$
S'+S^2+R_t=0
$$
>
> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

行列 $J^{\mathsf T}J'-J'^{\mathsf T}J$ は曲率行列の対称性によって時間に依存しません。初期条件からこれは0であり、逆行列を両側から掛けると $S$ の対称性が得られます。その後 $S$ を微分します。

<!-- proof-start -->
### 証明

$W=J^{\mathsf T}J'-J'^{\mathsf T}J$ と置きます。積の微分により

$$
W'=J^{\mathsf T}J''-J''^{\mathsf T}J.
$$

[放射 Jacobi テンソルの定義](#def-rcg3-jacobi-tensor) から $J''=-R_tJ$ なので

$$
W'=-J^{\mathsf T}R_tJ+J^{\mathsf T}R_t^{\mathsf T}J=0.
$$

初期条件から $W(0)=0$、従って全時刻で $J^{\mathsf T}J'=J'^{\mathsf T}J$。左から $(J^{-1})^{\mathsf T}$、右から $J^{-1}$ を掛けると

$$
J'J^{-1}=(J^{-1})^{\mathsf T}J'^{\mathsf T}.
$$

右辺は $S^{\mathsf T}$ です。

次に $JJ^{-1}=I_d$ を微分すると

$$
J'J^{-1}+J(J^{-1})'=0.
$$

左から $J^{-1}$ を掛けて

$$
(J^{-1})'=-J^{-1}J'J^{-1}.
$$

従って

$$
S'=J''J^{-1}-J'J^{-1}J'J^{-1}.
$$

$J''=-R_tJ$ を代入すれば $S'=-R_t-S^2$ となります。
<!-- proof-end -->

## 3. 距離の Laplace--Beltrami 作用素と Ricci 曲率

$0<t<c_p(u)$ で、$X\in N_t$ の成分を $x$ とします。

[距離 Hessian の指数形式表示](../RCG2/index.md#prop-rcg2-hessian-index) の証明では、始点0、終点 $X$ の Jacobi 場 $Y$ に対して $\nabla_X\nabla r=Y'(t)$ が示されました。

ここでは終点時刻 $t$ と終値の成分 $x$ を固定し、曲線上の変数を $\tau\in[0,t]$ とします。第1節の初期値問題の一意性から、場 $Y$ の成分は $y(\tau)=J(\tau)J(t)^{-1}x$ です。実際 $y(0)=0$、$y(t)=x$ を満たします。

$\tau$ だけを微分してから $\tau=t$ と置けば、$Y'(t)$ の成分は

$$
\left.\frac{dy}{d\tau}\right|_{\tau=t}
=J'(t)J(t)^{-1}x=S(t)x.
$$

$Y$ と混同しないよう、任意の別の法ベクトル $Z$ の成分を $z$ と書くと、[距離関数の Hessian](../RCG2/index.md#def-rcg2-distance-hessian) の定義により

$$
\operatorname{Hess}r(X,Z)=z^{\mathsf T}S(t)x.
$$

前講の [距離関数の Hessian](../RCG2/index.md#def-rcg2-distance-hessian) の議論と同様に、$|\nabla r|^2=1$ を方向 $X$ に微分すると

$$
0=X|\nabla r|^2=2\operatorname{Hess}r(X,\nabla r).
$$

Hessian の対称性により半径方向の行・列は0です。全接空間の正規直交基底 $(\dot\gamma,E_1,\ldots,E_d)$ における Hessian の跡は従って $S$ の跡です。

[GEO12 の Laplace--Beltrami 作用素](../../GEO/GEO12/index.md#def-geo12-div-laplacian) は $\Delta_g f=\operatorname{div}_g\nabla f$ でした。

この発散が共変微分の跡であることを確認します。

向きは局所的に選べば十分です。

局所正規直交標構 $e_1,\ldots,e_n$ を向きに整合させると [Riemann 体積形式](../../GEO/GEO12/index.md#def-geo12-volume) $\mu$ は $\mu(e_1,\ldots,e_n)=1$ を満たします。

ここで $i$ は全接空間の基底の添字なので $1,\ldots,n$ を走ります。局所の向きを反転させても発散の定義式の両辺で $\mu$ の符号が変わるだけなので、発散は向きによらない量です。

ベクトル場 $V$ による [Lie 微分](../../GEO/GEO7/index.md#def-geo7-lie-derivative) をこの標構で評価します。

$V$ の局所流を $\Phi_\sigma$ とし、$\sigma$ は放射測地線の時刻 $t$ とは別の流れの変数です。点 $q$ を固定したまま引き戻しを $\sigma=0$ で微分します。

[流れによる Lie 括弧の解釈](../../GEO/GEO5/index.md#thm-geo5-bracket-flow) から、$\mu(e_1,\ldots,e_n)$ の引き戻しを微分すると

$$
V(\mu(e_1,\ldots,e_n))
=(\mathcal L_V\mu)(e_1,\ldots,e_n)
+\sum_i\mu(e_1,\ldots,[V,e_i],\ldots,e_n).
$$

左辺は定数1の微分で0です。従って

$$
(\mathcal L_V\mu)(e_1,\ldots,e_n)
=-\sum_{i=1}^n g([V,e_i],e_i).
$$

これは第 $i$ 引数を $[V,e_i]$ に置換した体積形式の値が、その $e_i$ 成分だけを残すためです。[Levi-Civita 接続の定義](../../GEO/GEO13/index.md#def-geo13-levi-civita) の捩率0条件より $[V,e_i]=\nabla_V e_i-\nabla_{e_i}V$ です。計量両立性より

$$
0=Vg(e_i,e_i)=2g(\nabla_V e_i,e_i).
$$従って

$$
\operatorname{div}_g V=\sum_{i=1}^n g(\nabla_{e_i}V,e_i).
$$

$V=\nabla r$ を代入すると

$$
m(t):=\Delta_g r(\gamma(t))=\operatorname{tr}S(t).
$$

これは距離球面の各法方向への広がり率を合計した量です。正の値なら局所的に広がり、負なら縮む方向にあります。

<a id="prop-rcg3-trace-riccati"></a>

<!-- formal-statement-start -->
> **命題（跡 Riccati 不等式）**
> 連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体で、点 $p$ からの単位速放射測地線 $\gamma$ の切断時刻より前の正の時刻を考える。
>
> $r=d_g(p,\cdot)$、$m(t)=\Delta_g r(\gamma(t))$、$d=n-1$ とし、$S$ を放射 Jacobi テンソルの対数微分とする。
>
> このとき
>
$$
m'=-\operatorname{tr}(S^2)-\operatorname{Ric}(\dot\gamma,\dot\gamma)
$$
>
> であり、
>
$$
m'+\frac{m^2}{d}+\operatorname{Ric}(\dot\gamma,\dot\gamma)\le0.
$$
>
> 後者の等号は、その時刻で $S=(m/d)I_d$ の場合に限る。
<!-- formal-statement-end -->

### 証明の見取り図

行列 Riccati 方程式の跡を取ると、曲率項は Ricci 曲率に変わります。二乗の跡は平均の二乗より小さくなれないので、不等式になります。

<!-- proof-start -->
### 証明

[行列 Riccati 方程式](#prop-rcg3-matrix-riccati) の跡を取ります。跡は有限個の対角成分の和なので微分と交換でき、[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) から第1節で得た縮約式を代入すると

$$
m'=\operatorname{tr}S'
=-\operatorname{tr}(S^2)-\operatorname{Ric}(\dot\gamma,\dot\gamma).
$$

[行列 Riccati 方程式の命題](#prop-rcg3-matrix-riccati) で示したように $S$ は対称なので

$$
\operatorname{tr}(S^2)=\sum_{i,j=1}^d S_{ij}^2.
$$

対角成分の和が $m$ であることから

$$
\operatorname{tr}(S^2)-\frac{m^2}{d}
=\sum_{i=1}^d(S_{ii}-m/d)^2
+\sum_{i\ne j} S_{ij}^2\ge0.
$$

これは跡に対する Cauchy--Schwarz の不等式を、等号条件も分かる形で書いたものです。全ての二乗が0になるのは $S=(m/d)I_d$ のときに限ります。跡の等式へ代入すれば所望の不等式です。
<!-- proof-end -->

Ricci 曲率が下から抑えられていれば、方向ごとの曲率を知らなくても $m$ を支配する微分不等式が得られます。

ただし $t=0$ では $J(0)=0$ なので $S$ や $m$ に有限の初期値を与えることはできません。

始点近くの発散の仕方を合わせて比較する必要があります。

## 4. 特異な初期条件から Laplace 比較を導く

[放射 Jacobi テンソルの初期値問題](#def-rcg3-jacobi-tensor) より $J''(0)=-R_0 J(0)=0$ です。滑らかな係数を持つ方程式なので Taylor 展開から

$$
J(t)=tI_d+O(t^3),\qquad J'(t)=I_d+O(t^2).
$$

ここで $O(t^j)$ は行列の各成分が絶対値で定数倍の $t^j$ 以下になることを表します。$J/t=I_d+B(t)$ と書くと $B=O(t^2)$ で、逆行列は原点近傍で有界です。恒等式

$$
(I_d+B)^{-1}-I_d=-(I_d+B)^{-1}B
$$

より $(I_d+B)^{-1}=I_d+O(t^2)$。従って $J^{-1}=t^{-1}(I_d+O(t^2))$ です。[対数微分の定義](#def-rcg3-radial-shape-operator) に代入して

$$
S(t)=\frac1t(I_d+O(t^2))(I_d+O(t^2))
=\frac1t I_d+O(t).
$$

跡を取ると $m(t)=d/t+O(t)$ です。

模型の [比較関数](../../GEO/GEO18/index.md#def-geo18-model-space) $s_k$ は $s_k''+ks_k=0$、$s_k(0)=0$、$s_k'(0)=1$ の解です。

$s_k>0$ の区間では $b_k=s_k'/s_k$ と置けます。

商の微分と模型の方程式から

$$
b_k'=\frac{s_k''}{s_k}-\left(\frac{s_k'}{s_k}\right)^2
=-k-b_k^2.
$$

$s_k''(0)=0$ なので Taylor 展開で $s_k=t+O(t^3)$、$s_k'=1+O(t^2)$ です。これらを商に代入すると $b_k=1/t+O(t)$ になります。

<a id="thm-rcg3-laplacian-comparison"></a>

<!-- formal-statement-start -->
> **定理（Laplace 比較定理）**
> 連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体 $(M,g)$ の点 $p$、単位ベクトル $u$、放射測地線 $\gamma(t)=\exp_p(tu)$ を取る。$d=n-1$、$0<L<c_p(u)$ とする。実数 $k$ に対し、$s_k$ は初期値 $s_k(0)=0$、$s_k'(0)=1$ を持つ方程式 $s_k''+ks_k=0$ の解とする。
>
> $0<t\le L$ で $s_k(t)>0$ かつ
>
$$
\operatorname{Ric}(\dot\gamma(t),\dot\gamma(t))\ge dk
$$
>
> と仮定する。このとき $r=d_g(p,\cdot)$ に対して
>
$$
\Delta_g r(\gamma(L))\le d\frac{s_k'(L)}{s_k(L)}.
$$
>
> $k>0$ の場合には模型の条件として $L<\pi/\sqrt{k}$ が必要である。
<!-- formal-statement-end -->

### 証明の見取り図

$m$ と模型の値 $db_k$ は始点で同じ $d/t$ の発散を持ちます。差の微分不等式に $s_k^2$ を掛けると左辺が一つの積の微分になるため、始点の特異性を消して積分できます。

<!-- proof-start -->
### 証明

[跡 Riccati 不等式](#prop-rcg3-trace-riccati) に Ricci 下界を代入すると

$$
m'+m^2/d+dk\le0.
$$

$b=b_k$、$w=m-db$ と置きます。$db'=-dk-db^2$ なので

$$
w'=m'-db'\le -m^2/d+db^2.
$$

$m=db+w$ を代入して二乗を展開すると

$$
w'+2bw\le-w^2/d.
$$

$s=s_k$ は正で $s'/s=b$ だから

$$
(s^2w)'=s^2(w'+2bw)\le -s^2w^2/d\le0.
$$

任意の $0<\varepsilon<L$ について、この閉区間では $J$ が可逆で $s$ も正なので積の微分は連続です。積分すると

$$
s(L)^2w(L)\le s(\varepsilon)^2w(\varepsilon).
$$

始点で $w=O(t)$、$s=t+O(t^3)$ なので右辺は $O(\varepsilon^3)$。$\varepsilon\downarrow0$ とすれば $s(L)^2w(L)\le0$ です。$s(L)>0$ なので

$$
w(L)\le0,\qquad m(L)\le db(L).
$$
<!-- proof-end -->

等号の仕組みも確認できます。非負の量

$$
E(t)=\operatorname{tr}(S^2)-m^2/d
+\operatorname{Ric}(\dot\gamma,\dot\gamma)-dk
$$

を使うと、上の積の微分は正確には

$$
(s^2w)'=-s^2(w^2/d+E).
$$

$w(L)=0$ なら、始点での積の極限も0なので、単調な $s^2w$ は $(0,L]$ で恒等的に0です。

$s>0$ だから $w=0$、さらに $E=0$。

従って全区間で $S=bI_d$ と $\operatorname{Ric}(\dot\gamma,\dot\gamma)=dk$ が成立します。

[行列 Riccati 方程式](#prop-rcg3-matrix-riccati) に代入すると $R_t=-(b'+b^2)I_d=kI_d$ です。

これは一本の放射測地線に沿う結論であり、多様体全体が定曲率とは限りません。

## 5. 三つの模型と体積への接続

[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) により、定曲率 $k$ なら $R_t=kI_d$ です。[放射 Jacobi テンソルの定義](#def-rcg3-jacobi-tensor) に $J=s_k I_d$ を代入すると、方程式と二つの初期条件を満たします。一意性からこれが解です。模型関数が正の区間では $J^{-1}=s_k^{-1}I_d$ なので [対数微分](#def-rcg3-radial-shape-operator) を取ると

$$
S=\frac{s_k'}{s_k}I_d,\qquad m=d\frac{s_k'}{s_k}.
$$

[GEO18 の比較関数](../../GEO/GEO18/index.md#def-geo18-model-space) の三つの式を代入すれば次の表になります。

| 曲率 $k$ | $J(t)$ | $S(t)$ | $\Delta_g r$ |
|---|---|---|---|
| $0$ | $tI_d$ | $I_d/t$ | $d/t$ |
| $1/a^2$ | $a\sin(t/a)I_d$ | $\cot(t/a)I_d/a$ | $d\cot(t/a)/a$ |
| $-1/a^2$ | $a\sinh(t/a)I_d$ | $\coth(t/a)I_d/a$ | $d\coth(t/a)/a$ |

$a>0$ とします。標準球面では $0<t<\pi a$、標準双曲空間および Euclid 空間では $0<t<\infty$ です。球面では赤道で跡が0となり、南極へ近づくと負に発散します。双曲空間では遠方でも $d/a$ に近づきます。

法方向の基底を辺とする単位立方体を $J$ がどれだけ拡大するかは、行列式 $\det J$ の絶対値で測れます。

第4節の $J/t\to I_d$ から行列式の連続性で $\det J/t^d\to1$ です。切断時刻より前では $J$ は可逆なので [行列式と可逆性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible) により $\det J$ は0にならず、始点近くで正であることから全区間で正です。

次講ではこの量を極座標での体積密度として使います。

今回は演習で、その対数微分が $m$ になる理由と比較の帰結を確かめます。

## 6. 演習

<a id="ex-rcg3-a01"></a>
### RCG3-A01 初期微分からの Jacobi テンソル

- Level: A

四次元 Euclid 空間で放射 Jacobi テンソルを求め、法方向の初期微分の成分 $(2,-1,3)^{\mathsf T}$ に対応する場の時刻 $2$ での成分と変化率を計算せよ。

<!-- solution-start -->
$d=3$、$R_t=0$ なので [放射 Jacobi テンソルの定義](#def-rcg3-jacobi-tensor) は $J''=0$、$J(0)=0$、$J'(0)=I_3$。

積分して $J'=I_3$、$J=tI_3$ です。

$v=(2,-1,3)^{\mathsf T}$ に対して $J(2)v=2v=(4,-2,6)^{\mathsf T}$、$J'(2)v=v$。

また [対数微分](#def-rcg3-radial-shape-operator) $S(2)=I_3/2$ を現在の成分に掛けても $(2,-1,3)^{\mathsf T}$ が得られます。
<!-- solution-end -->

<a id="ex-rcg3-a02"></a>
### RCG3-A02 球面の符号

- Level: A

半径2の標準三次元球面上で点 $p$ を固定する。$r=d_g(p,\cdot)$ とし、$p$ からの単位速放射測地線に沿って $t=\pi/2$ と $t=3\pi/2$ における $S$ と $\Delta_g r$ を求めよ。

<!-- solution-start -->
$d=2$、$k=1/4$ です。切断時刻は球面の対蹠点に到達する $2\pi$ なので、両時刻は切断時刻より前です。[距離 Hessian の指数形式表示](../RCG2/index.md#prop-rcg2-hessian-index) と第3節の跡表示が使えます。

第5節の模型の解を [対数微分](#def-rcg3-radial-shape-operator) に代入して

$$
J=2\sin(t/2)I_2,\qquad J'=\cos(t/2)I_2,
$$

$$
S=\frac12\cot(t/2)I_2.
$$

$t=\pi/2$ では $\cot(\pi/4)=1$、$t=3\pi/2$ では $\cot(3\pi/4)=-1$ です。従って

$$
S(\pi/2)=I_2/2,\qquad \Delta_g r(\gamma(\pi/2))=1,
$$

$$
S(3\pi/2)=-I_2/2,\qquad \Delta_g r(\gamma(3\pi/2))=-1.
$$
<!-- solution-end -->

<a id="ex-rcg3-a03"></a>
### RCG3-A03 双曲空間の Riccati 方程式

- Level: A

曲率 $-4$ の標準双曲空間で $S=2\coth(2t)I_d$ が [行列 Riccati 方程式](#prop-rcg3-matrix-riccati) を満たすことを直接確認し、$t\to\infty$ での跡の極限を求めよ。

<!-- solution-start -->
[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) より $R_t=-4I_d$ です。$\coth z=\cosh z/\sinh z$ を変数 $z$ で微分すると

$$
\frac{d}{dz}\coth z
=\frac{\sinh^2 z-\cosh^2 z}{\sinh^2 z}
=-\frac{1}{\sinh^2 z}.
$$

ここで $z=2t$ とし、$dz/dt=2$ を連鎖律で掛けると

$$
S'=-4I_d/\sinh^2(2t),\qquad S^2=4\coth^2(2t)I_d.
$$

$\cosh^2 z-\sinh^2 z=1$ から $\coth^2 z-1=1/\sinh^2 z$ となり、$S'+S^2+R_t=0$。また $\coth(2t)=(1+e^{-4t})/(1-e^{-4t})\to1$ なので $\operatorname{tr}S\to 2d$ です。
<!-- solution-end -->

<a id="ex-rcg3-a04"></a>
### RCG3-A04 跡だけでは各方向の値は決まらない

- Level: A

$d=2$、$S=\begin{pmatrix}3&1\\1&-1\end{pmatrix}$ とする。$m$、$\operatorname{tr}(S^2)$、$\operatorname{tr}(S^2)-m^2/d$ を計算せよ。

<!-- solution-start -->
$m=3-1=2$。行列積から

$$
S^2=\begin{pmatrix}10&2\\2&2\end{pmatrix}
$$

なので $\operatorname{tr}(S^2)=12$、$m^2/d=4/2=2$。

差は10です。

[跡 Riccati 不等式](#prop-rcg3-trace-riccati) の証明の二乗和でも $(3-1)^2+(-1-1)^2+1^2+1^2=10$ となります。

跡が同じ $I_2$ と比較すると、方向ごとの不均一さが二乗和を増加させています。
<!-- solution-end -->

<a id="ex-rcg3-b01"></a>
### RCG3-B01 切断点と行列の可逆性

- Level: B

半径 $a>0$ の円と実直線の平坦円柱を考える。点 $p$ から円周方向に単位速で進む測地線の $J$ と $S$ を求め、時刻 $\pi a$ で $S$ は定義できるが距離 Hessian は定義できない理由を述べよ。

<!-- solution-start -->
局所的に円弧長 $x$ と高さ $y$ を座標とすれば計量は $dx^2+dy^2$ です。計量成分は一定です。

[Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) にこの計量を代入すると、計量成分の偏微分がすべて0なので接続係数もすべて0です。

[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) にこれらの係数を代入すると曲率も0です。次元は2なので $d=1$ です。

[放射 Jacobi テンソル](#def-rcg3-jacobi-tensor) は $J(t)=t$、[対数微分](#def-rcg3-radial-shape-operator) は $S=1/t$。

よって $\pi a$ でも非退化で $S=1/(\pi a)$ です。

円周の反対側へは時計回り・反時計回りの二経路がそれぞれ長さ $\pi a$ で到達します。

円弧長の座標を実数へ持ち上げると、到達点の可能な差は $(2j+1)\pi a$、$j\in\mathbb Z$ であり、絶対値の最小は $\pi a$ です。

高さの変化を加えても長さは短くなりません。

従って両者は最短です。

[切断点集合の外での距離の滑らかさ](../RCG2/index.md#thm-rcg2-distance-regularity) の議論により、この二本の終速度が反対なので距離は微分可能でありません。

Jacobi テンソルは一本の測地線の局所的なずれを記述し、別の最短測地線との合流を検出するものではないため、可逆性だけでは Hessian との同一視はできません。
<!-- solution-end -->

<a id="ex-rcg3-b02"></a>
### RCG3-B02 始点近傍の曲率の効果

- Level: B

$R_t$ が滑らかとする。$J'''(0)$ を計算し、$S(t)=I_d/t-tR_0/3+O(t^2)$ と $m(t)=d/t-t\operatorname{Ric}(u,u)/3+O(t^2)$ を導け。

<!-- solution-start -->
[放射 Jacobi テンソルの定義](#def-rcg3-jacobi-tensor) を微分すると

$$
J'''=-R_t'J-R_tJ'.
$$

$J(0)=0$、$J'(0)=I_d$ なので $J'''(0)=-R_0$。また $J''(0)=0$ であるため Taylor 展開は

$$
J=tI_d-t^3R_0/6+O(t^4),
$$

$$
J'=I_d-t^2R_0/2+O(t^3).
$$

$J/t=I_d+B$、$B=-t^2R_0/6+O(t^3)$ とおきます。$(I_d+B)(I_d-B)=I_d-B^2$ から

$$
(I_d+B)^{-1}=I_d-B+(I_d+B)^{-1}B^2.
$$

$B=O(t^2)$ で逆行列は有界なので、最後の項は $O(t^4)$ です。従って

$$
J^{-1}=t^{-1}(I_d+t^2R_0/6+O(t^3)).
$$

[対数微分の定義](#def-rcg3-radial-shape-operator) に従ってこれを $J'$ に右から掛けると

$$
S=t^{-1}\left(I_d-\frac{t^2}{2}R_0+O(t^3)\right)
\left(I_d+\frac{t^2}{6}R_0+O(t^3)\right).
$$

$t$ の係数は $(-1/2+1/6)R_0=-R_0/3$ です。従って

$$
S=t^{-1}I_d-tR_0/3+O(t^2).
$$

跡を取り、[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) により $\operatorname{tr}R_0=\operatorname{Ric}(u,u)$ を代入すれば所望の式です。
<!-- solution-end -->

<a id="ex-rcg3-b03"></a>
### RCG3-B03 Ricci 下界は断面曲率下界より弱い

- Level: B

単位二次元球面と実直線の積に積計量を入れる。

放射方向を球面の単位接ベクトルとし、曲率行列、$J$、$S$、$m$ を求めよ。

放射測地線の始点からの距離を $r$ とする。

$0<t<\pi$ で、$k=1/2$ の Laplace 比較は使えるが、同じ $k$ の断面曲率下界を仮定する Hessian 比較は使えないことを説明せよ。

<!-- solution-start -->
[RCG1 の積計量の曲率](../RCG1/index.md#ref-rcg1-product-curvature) より、球面内の法方向の曲率は1、直線方向との混合平面は0。平行基底をこの順で取ります。曲率作用素は第一基底ベクトルをそのまま返し、第二基底ベクトルを0に送るので $R_t=\operatorname{diag}(1,0)$ です。$\operatorname{diag}$ は指定した成分を対角に並べ、他の成分を0とする行列を表します。[放射 Jacobi テンソル](#def-rcg3-jacobi-tensor) の各成分の初期値問題を解くと

$$
J=\operatorname{diag}(\sin t,t),\qquad
J'=\operatorname{diag}(\cos t,1).
$$

$0<t<\pi$ では両対角成分が非零なので $J$ は可逆です。[対数微分](#def-rcg3-radial-shape-operator) から

$$
S=J'J^{-1}=\operatorname{diag}(\cot t,1/t),
\qquad m=\operatorname{tr}S=\cot t+1/t.
$$この区間で球面測地線は一意な最短測地線です。積の任意の競合曲線を $(\alpha(\tau),z(\tau))$ と書けば、その長さは

$$
\int \sqrt{|\dot\alpha|^2+|\dot z|^2}\,d\tau
\ge \int |\dot\alpha|\,d\tau\ge t.
$$

等号なら直線成分は一定で、球面成分は最短曲線です。従って積でも最短測地線は一意です。$t=\pi$ で球面は対蹠点となり、それより先では球面上で短い経路を取れるので、積の切断時刻も $\pi$ です。

$d=2$、$\operatorname{Ric}(\dot\gamma,\dot\gamma)=1=dk$ で、模型の正の区間は $0<t<\sqrt2\pi$。従って [Laplace 比較定理](#thm-rcg3-laplacian-comparison) を使えます。

$$
\cot t+1/t\le\sqrt2\cot(t/\sqrt2).
$$

一方、混合平面の断面曲率 $0$ は $1/2$ より小さいため、[Hessian 比較定理](../RCG2/index.md#thm-rcg2-hessian-comparison) の下界側の仮定を満たしません。これは測地線に沿う Ricci 下界を用いた例であり、多様体全体で $\operatorname{Ric}\ge g$ と主張しているわけではありません。
<!-- solution-end -->

<a id="ex-rcg3-c01"></a>
### RCG3-C01 行列式の対数微分と密度比

- Level: C

[Laplace 比較定理](#thm-rcg3-laplacian-comparison) の仮定を満たす放射測地線を考え、$D(t)=\det J(t)$ とする。

1. $D(t)>0$ と $(\log D)'=\operatorname{tr}(J'J^{-1})$ を示せ。
2. $D(t)/s_k(t)^d$ が $(0,L]$ で非増加であり、1以下であることを証明せよ。
3. 時刻 $L$ で比が1なら、全区間で $R_t=kI_d$ であることを示せ。

<!-- solution-start -->
(1) 第4節の $J=t(I_d+O(t^2))$ より $D/t^d\to1$ です。従って十分小さい正の時刻で $D>0$。切断時刻より前では [距離の滑らかさの定理](../RCG2/index.md#thm-rcg2-distance-regularity) の証明により共役点がなく、$J$ は可逆です。

[行列式と可逆性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible) により $D$ は0にならず、連続性から符号は変わりません。

固定した $t$ で時刻の増分 $h$ を0へ近づけます。$o(h)$ は各成分を $h$ で割ると0へ収束する剰余を表します。$J(t+h)=J(t)+hJ'(t)+o(h)$ と展開すると

$$
J(t+h)=\bigl(I_d+hJ'(t)J(t)^{-1}+o(h)\bigr)J(t).
$$

行列式の置換展開で、単位行列からの一次の寄与は対角成分を一つ選ぶ場合だけです。非恒等置換は少なくとも二つの非対角成分を選ぶため二次以上です。従って任意の行列 $A$ に対して $\det(I_d+hA+o(h))=1+h\operatorname{tr}A+o(h)$ となります。[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative) を使うと

$$
D(t+h)=D(t)(1+h\operatorname{tr}S(t)+o(h)).
$$

差を $h$ で割り極限を取って $D'=Dm$。$D>0$ なので $(\log D)'=D'/D=m$ です。

(2) 比を $Q=D/s_k^d$ とします。$Q>0$ なので

$$
(\log Q)'=m-ds_k'/s_k\le0.
$$

最後の不等式は [Laplace 比較定理](#thm-rcg3-laplacian-comparison) を各 $t\le L$ に適用したものです。

よって $Q'=Q(\log Q)'\le0$。

$D/t^d\to1$、$s_k/t\to1$ から $Q(t)\to1$ と分かり、任意の正の時刻で $Q\le1$ です。

(3) $Q(L)=1$ なら単調性と初期極限から $Q\equiv1$。従って $(\log Q)'=0$、$m=db_k$ です。[跡 Riccati 不等式](#prop-rcg3-trace-riccati) の証明に戻ると

$$
0=m'+m^2/d+dk
=-\bigl(\operatorname{tr}(S^2)-m^2/d\bigr)
-\bigl(\operatorname{Ric}(\dot\gamma,\dot\gamma)-dk\bigr).
$$

右辺の括弧はどちらも非負なので両方0です。跡不等式の等号条件より $S=(m/d)I_d=b_kI_d$。これを [行列 Riccati 方程式](#prop-rcg3-matrix-riccati) に代入し $b_k'+b_k^2=-k$ を使うと $R_t=kI_d$。連続性により始点でも成立します。結論はその測地線の放射曲率についてのものであり、大域的な等長性を意味しません。
<!-- solution-end -->

## 7. まとめ

一本の測地線に沿う全ての法 Jacobi 場を行列 $J$ にまとめ、$S=J'J^{-1}$ を作ると、距離 Hessian の時間発展を行列 Riccati 方程式で表せました。その跡により、個々の断面曲率ではなく Ricci 曲率の下界から距離の Laplace 比較が得られます。次講では、この比較を極座標の体積密度の積分に移し、切断時刻を扱いながら Bishop--Gromov 体積比較を導きます。
