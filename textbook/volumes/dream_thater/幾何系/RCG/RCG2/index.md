# RCG2 測地線・距離関数・cut locusの障害とHessian比較

前提：[RCG1](../RCG1/index.md)、[GEO18 比較幾何入門](../../GEO/GEO18/index.md)。GEO18 の前提である GEO15・GEO17 の結果を使います。

## 1. 距離はどこで微分できるか

曲率の値が分かっても、点からの距離をそのまま二階微分できるとは限りません。球面の北極から南極へはどの経線でも同じ長さで到達できます。このような点を除いた領域で、距離の二階微分が断面曲率とどう結び付くかを調べます。

以下、$(M,g)$ は連結、完備、境界なしの $n\ge2$ 次元 Riemann 多様体、$p\in M$、$r(q)=d(p,q)$ とします。

$d$ は [Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance)、完備とはこの距離に関する完備性です。$|v|=\sqrt{g(v,v)}$ は接ベクトルの長さです。[Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) $\nabla$ を用い、曲率作用素の符号は [GEO16 の定義](../../GEO/GEO16/index.md#def-geo16-curvature)および RCG1 と同じです。

$u$ は $T_pM$ の単位ベクトル、$\gamma_u(t)=\exp_p(tu)$ は [指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map)で表した単位速測地線です。$\dot\gamma_u=d\gamma_u/dt$ は速度です。[最短測地線](../../GEO/GEO15/index.md#def-geo15-minimizing-geodesic)とは長さが端点間の距離に等しい測地線です。

$(d\exp_p)_v$ は $T_v(T_pM)$ を $T_pM$ と同一視した指数写像の微分 $T_pM\to T_{\exp_p(v)}M$ です。$dr_q$ は $r$ が微分可能な点 $q$ での微分、$\nabla r=\operatorname{grad}_g r$ は [Riemannian 勾配](../../GEO/GEO12/index.md#def-geo12-gradient)で、$g(\nabla r,X)=dr(X)$ を満たします。接続の記号 $\nabla_X$ とは作用対象が異なります。

[Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow)により指数写像は全域定義され、任意の点へ最短測地線が届きます。

[GEO15 の切断時刻](../../GEO/GEO15/index.md#def-geo15-cut-time) $c_p(u)$ は $\gamma_u$ が最短である時刻の上限です。途中で最短でなくなると、その先も最短でない（短い経路を途中まで使えば全体を短縮できる）ので、最短である時刻は区間をなします。距離の連続性から有限の上限時刻でも最短です。[切断点集合](../../GEO/GEO15/index.md#def-geo15-cut-point-locus) $\operatorname{Cut}(p)$ は有限の切断時刻に到達する点の集合です。

まず切断時刻の手前では何が成立するかを確かめます。

<a id="thm-rcg2-distance-regularity"></a>

<!-- formal-statement-start -->
> **定理（切断点集合の外での距離の滑らかさ）**
> 連結完備な境界なし Riemann 多様体 $(M,g)$ の点 $p$ を固定し、$q\ne p$ とする。次は同値である。
>
> 1. $q\notin\operatorname{Cut}(p)$。
> 2. $p$ から $q$ への単位速最短測地線 $\gamma:[0,L]\to M$ が一意であり、$L=d(p,q)$ としたとき $(d\exp_p)_{L\dot\gamma(0)}$ が可逆である。
>
> このとき $q$ の開近傍で $r=d(p,\cdot)$ は滑らかで、$\nabla r(q)=\dot\gamma(L)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

最短測地線を少し先へ延ばせるなら、途中で別の最短経路と合流したり、指数写像の微分が退化したりすることはできません。逆向きでは、局所逆写像と最短初速度のコンパクト性を組み合わせます。

<!-- proof-start -->
### 証明

$q$ が切断点でないとし、最短測地線の初速度を $u$ とします。

$L\le c_p(u)$ であり、等号なら切断点なので $L<c_p(u)$ です。

$L<T<c_p(u)$ を取ります。

別の最短測地線が $q$ に到達するなら、それに $\gamma_u|_{[L,T]}$ をつなぐと長さ $T=d(p,\gamma_u(T))$ の最短曲線になります。

[最短な区分的測地線に角はない](../../GEO/GEO15/index.md#lem-geo15-no-corner)ので接続点の速度は一致し、[測地線の初期値一意性](../../GEO/GEO14/index.md#thm-geo14-geodesic-existence)により逆向きに解けば二本は一致します。

[共役点](../../GEO/GEO17/index.md#def-geo17-conjugate)とは、始点と終点の両方で消える非零の [Jacobi 場](../../GEO/GEO17/index.md#def-geo17-jacobi)（測地線の変分を記述する場）が存在する点です。[区間内部の共役点は局所最短性を壊す定理](../../GEO/GEO17/index.md#thm-geo17-interior-conjugate-not-minimizing)を $[0,T]$ に適用すると、$0<t\le L$ に共役点はありません。[共役点と指数写像の微分の退化](../../GEO/GEO17/index.md#thm-geo17-conjugate-exp)から $(d\exp_p)_{Lu}$ は可逆です。

逆に条件2を仮定します。

滑らかな指数写像の微分が可逆なので、局所座標で [逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)を適用すると、$Lu$ の開近傍 $U$ と $q$ の開近傍 $V$ の間に指数写像の滑らかな逆写像 $\psi$ が得られます。

$V$ を縮めると、近傍の点への最短初速度（時刻1の指数写像への入力）はすべて $U$ に入ります。

これを否定すると $q_j\to q$ と $v_j\notin U$ で

$$
\exp_p(v_j)=q_j,\qquad |v_j|=d(p,q_j)
$$

となる列が取れます。三角不等式から $|d(p,q_j)-L|\le d(q_j,q)\to0$ なので $v_j$ は有界です。有限次元の $T_pM$ の閉有界球はコンパクトだから部分列 $v_j\to v_*$ があり、連続性から

$$
\exp_p(v_*)=q,\qquad |v_*|=L.
$$

最短性と一意性から $v_*=Lu\in U$ です。これは $v_j\notin U$ と矛盾します。

したがって近傍では $r(y)=|\psi(y)|$ です。

$U$ は原点を除くように取れるのでこれは滑らかです。

また小さい $\varepsilon>0$ について $(L+\varepsilon)u\in U$、$\gamma_u(L+\varepsilon)\in V$ です。

その点への最短初速度は逆写像で一意に $(L+\varepsilon)u$ となり、距離は $L+\varepsilon$ です。

よって $L<c_p(u)$ です。

他の方向の切断点として $q$ が表されるなら、そこでの放射測地線も長さ $L$ の最短測地線であるため、一意性から同じ方向となり矛盾します。

同じ逆写像の近傍 $V$ では、最短初速度がすべて $U$ に入り、$\exp_p|_U$ の微分は可逆です。よって $V$ 内の各点は条件2を満たします。$V$ を基点 $p$ を含まないように取れば、示した同値性により $M\setminus(\{p\}\cup\operatorname{Cut}(p))$ は開集合です。

勾配を求めます。[指数写像に関する Gauss の補題](../../GEO/GEO14/index.md#thm-geo14-gauss-lemma)により、$y=\exp_p(v)$ で $v=\psi(y)$、$w\in T_pM$ とすると

$$
g\bigl(\dot\gamma_{v/|v|}(|v|),(d\exp_p)_v w\bigr)
=\frac{g_p(v,w)}{|v|}.
$$

Gauss の補題の $(d\exp_p)_v v=|v|\dot\gamma_{v/|v|}(|v|)$ を使い、両辺を $|v|$ で割った式です。右辺はノルムの点 $v$ での方向微分です。局所的に $r\circ\exp_p(v)=|v|$ なので、連鎖律により $dr_y((d\exp_p)_v w)$ に等しいです。

$(d\exp_p)_v$ は可逆で任意の接ベクトルをこの形で書けるため、[Riemannian 勾配の定義](../../GEO/GEO12/index.md#def-geo12-gradient)から $\nabla r(y)=\dot\gamma_{v/|v|}(|v|)$ です。
<!-- proof-end -->

この定理は切断点が「複数の最短測地線」または「最短測地線の終点での指数写像の退化」の少なくとも一方を持つことも示します。

前者では距離は微分可能でありません。

実際、任意の最短測地線 $\eta$ について $r(\eta(L-h))=L-h$ なので、微分可能なら $dr_q(\dot\eta(L))=1$ です。

三角不等式から $r$ は 1-Lipschitz（距離の差の絶対値が点間距離以下）であり、微分可能なら $|\nabla r|\le1$ です。

従って $g(\nabla r,\dot\eta(L))=1$、$|\dot\eta(L)|=1$ なので

$$
|\nabla r-\dot\eta(L)|^2=|\nabla r|^2+1-2\le0.
$$

よって $\nabla r=\dot\eta(L)$ がすべての最短測地線に必要となります。[測地線の初期値一意性](../../GEO/GEO14/index.md#thm-geo14-geodesic-existence)により終点から逆向きに解けば二本は一致し、矛盾します。

後者で最短測地線が一意の場合にも、$q$ の近傍で $r$ が滑らかとはなりません。

もし滑らかなら近傍の各点 $y$ で最短測地線の終速度が $\nabla r(y)$ に一致します。

そこで $y$ を初期点、$-\nabla r(y)$ を初速度として時間 $r(y)$ だけ逆に進み、終速度の符号を反転して $r(y)$ 倍すると、$T_pM$ に値を取る滑らかな最短初速度写像 $v(y)$ が得られます（[測地線の滑らかな初期値依存](../../GEO/GEO14/index.md#thm-geo14-geodesic-existence)）。

$\exp_p(v(y))=y$ なので微分すると $(d\exp_p)_{v(q)}dv_q=I$、同次元だから指数写像の微分は可逆となり矛盾します。

## 2. 距離の二階微分を測る

距離の勾配は放射方向を向きます。距離球面に接する方向へ動いたとき、この勾配がどの程度回転するかを測れば距離球面の広がり方が分かります。

[切断点集合の外での距離の滑らかさ](#thm-rcg2-distance-regularity)により、その領域で $\nabla r$ は滑らかなベクトル場です。[Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita)で方向 $X$ に共変微分し、$Y$ との内積を取ります。各点の二つの接ベクトルに実数を割り当てる実双線形形式（各入力について線形な形式）が得られます。

<a id="def-rcg2-distance-hessian"></a>

<!-- formal-statement-start -->
> **定義（距離関数の Hessian）**
> 連結完備な境界なし Riemann 多様体 $(M,g)$ の点 $p$ からの距離 $r=d(p,\cdot)$ を、開集合 $M\setminus(\{p\}\cup\operatorname{Cut}(p))$ 上で考える。Levi-Civita 接続を $\nabla$ とし、各点 $q$ の接ベクトル $X,Y\in T_qM$ に対して（$\nabla_X\nabla r$ は点 $q$ での共変微分）
>
$$
\operatorname{Hess}r(X,Y)=g(\nabla_X\nabla r,Y)
$$
>
> と定める。
<!-- formal-statement-end -->

これは一般の滑らかな関数の共変二階微分 $(\nabla dr)(X,Y)$ です。[テンソルの共変微分](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative)と計量両立性から

$$
\operatorname{Hess}r(X,Y)=X(Yr)-(\nabla_XY)r.
$$

右辺では $X,Y$ を局所ベクトル場に延長します。交換した差は

$$
[X,Y]r-(\nabla_XY-\nabla_YX)r=0
$$

です。[Levi-Civita 接続の捩率0条件](../../GEO/GEO13/index.md#def-geo13-levi-civita)を使ったので対称です。元の定義の $\nabla_X\nabla r$ は $X$ に関して点ごとに線形であり、計量 $g$ は両入力について線形なので、延長に依存せず実双線形形式となります。

<!-- definition-example-start: def-rcg2-distance-hessian -->
**定義の確認**：Euclid 空間 $\mathbb R^n$。$p=0$、標準座標 $x=(x_1,\ldots,x_n)\ne0$ とし、$r=(\sum_i x_i^2)^{1/2}$ とします。$e_i$ は標準正規直交基底の第 $i$ ベクトル、$\partial_i=\partial/\partial x_i$ は他の座標を固定して $x_i$ だけを微分する演算子です。添字 $i,j$ は $1,\ldots,n$ を走り、$\delta_{ij}$ は $i=j$ なら1、それ以外は0です。

標準座標では計量成分 $g_{ij}=\delta_{ij}$ が一定なので、[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel)より $\nabla_{e_j}e_i=0$ です。したがって Hessian の定義から得た式により

$$
\operatorname{Hess}r(e_j,e_i)
=e_j(e_i r)-(\nabla_{e_j}e_i)r
=\partial_j\partial_i r.
$$

連鎖律で $\partial_i r=x_i/r$ を得て、商の微分から

$$
\partial_j\partial_i r
=\frac{\delta_{ij}}r-\frac{x_i}{r^2}\frac{x_j}r
=\frac{\delta_{ij}}r-\frac{x_ix_j}{r^3}.
$$

$X=\sum_j X_j e_j$、$Y=\sum_i Y_i e_i$ と展開すると、双線形性より

$$
\operatorname{Hess}r(X,Y)
=\sum_{j,i}X_jY_i\operatorname{Hess}r(e_j,e_i)
$$

なので、Euclid 内積を $\langle\cdot,\cdot\rangle$ と書けば

$$
\operatorname{Hess}r(X,Y)
=\frac{\langle X,Y\rangle-\langle X,x/r\rangle\langle Y,x/r\rangle}{r}.
$$

両項は各入力に線形であり、$X,Y$ を交換しても同じなので対称性と実双線形性が直接確認できます。単位放射ベクトル $e_r=x/r$ を一方に入れると分子は $\langle e_r,Y\rangle-\langle e_r,e_r\rangle\langle Y,e_r\rangle=0$ です。$X=Y$ が $e_r$ に直交する単位ベクトルなら分子は $1-0=1$ となり、値は $1/r$ です。
<!-- definition-example-end -->

一般にも[切断点集合の外での距離の滑らかさ](#thm-rcg2-distance-regularity)より $|\nabla r|^2=1$ なので、任意の $X$ に対して

$$
0=X|\nabla r|^2=2g(\nabla_X\nabla r,\nabla r)
=2\operatorname{Hess}r(X,\nabla r).
$$

対称性もあるため、任意の $X$ を $X=a\nabla r+X^\perp$ に分けると $\operatorname{Hess}r(X,X)=\operatorname{Hess}r(X^\perp,X^\perp)$ です。従って放射方向に直交する入力だけを比較すれば十分です。

## 3. Jacobi 場で二階微分を端点へ運ぶ

距離球面上で終点を動かし、それに対応する放射測地線全体を動かします。[測地線変分からの Jacobi 方程式](../../GEO/GEO17/index.md#thm-geo17-geodesic-variation-jacobi)により、その変分ベクトル場は [Jacobi 場](../../GEO/GEO17/index.md#def-geo17-jacobi)です。[曲線に沿う共変微分](../../GEO/GEO13/index.md#def-geo13-curve-covariant-derivative)を $J'=DJ/dt=\nabla_{\dot\gamma}J$、$J''=D(J')/dt$ と書きます。スカラー関数のプライムは通常の $t$ 微分です。Jacobi 場は

$$
J''+R(J,\dot\gamma)\dot\gamma=0
$$

を満たします。[指数形式](../../GEO/GEO17/index.md#def-geo17-index-form)は区間 $[0,L]$ に沿うベクトル場 $V,W$ に対し

$$
I(V,W)=\int_0^L\{g(V',W')-g(R(V,\dot\gamma)\dot\gamma,W)\}\,dt
$$

です。これは [エネルギーの第二変分公式](../../GEO/GEO17/index.md#thm-geo17-second-variation)で得た二次形式を双線形化したもので、GEO17 では両端が0の場について定義しましたが、ここでは終点が動く連続で区分的に滑らかな場にも同じ積分式を使います。

<a id="prop-rcg2-hessian-index"></a>

<!-- formal-statement-start -->
> **命題（距離 Hessian の指数形式表示）**
> 連結完備な境界なし Riemann 多様体 $(M,g)$ で $q\notin\{p\}\cup\operatorname{Cut}(p)$、$L=d(p,q)$、$\gamma:[0,L]\to M$ を一意な単位速最短測地線とする。$X\in T_qM$ が $\dot\gamma(L)$ と直交するとき、$J(0)=0,\ J(L)=X$ の Jacobi 場 $J$ が一意に存在し、$\gamma$ に直交する。さらに
>
$$
\operatorname{Hess}r(X,X)=g(J'(L),X)=I(J,J)
$$
>
> であり、同じ端点を持つ任意の連続で区分的に滑らかな場 $V$ に対して $I(J,J)\le I(V,V)$ が成立する。等号は $V=J$ の場合に限る。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[切断点集合の外での距離の滑らかさ](#thm-rcg2-distance-regularity)の証明により、$[0,L]$ の始点を除いて共役点はありません。

[指数写像の微分と Jacobi 場](../../GEO/GEO17/index.md#prop-geo17-exp-jacobi)により、$J(0)=0$ の初期微分 $J'(0)=w$ から終値への写像は $w\mapsto (d\exp_p)_{Lu}(Lw)$ です。

$L>0$、指数写像の微分が可逆なので所望の $w$ が一意に決まります。

$h(t)=g(J,\dot\gamma)$ とおきます。[測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation)より $D\dot\gamma/dt=0$ です。[計量両立性による内積の微分](../../GEO/GEO13/index.md#prop-geo13-parallel-isometry)を二回使い、Jacobi 方程式と [曲率テンソルの反対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)から

$$
h'=g(J',\dot\gamma),\qquad
h''=g(J'',\dot\gamma)=-g(R(J,\dot\gamma)\dot\gamma,\dot\gamma)=0
$$

を得ます。

$h(0)=h(L)=0$ だから $h\equiv0$ です。

$u=\dot\gamma(0)$ とし、第1節の [切断点集合の外での距離の滑らかさ](#thm-rcg2-distance-regularity)の局所逆写像 $\psi$ に対応させ、$|v(s)|=L$、$v(0)=Lu$、$v'(0)= (d\exp_p)_{Lu}^{-1}X$ の曲線を取ります。ここで $v'(0)=dv/ds(0)$ は固定ベクトル空間 $T_pM$ での通常の $s$ 微分です。

[指数写像に関する Gauss の補題](../../GEO/GEO14/index.md#thm-geo14-gauss-lemma)で $g(v(0),v'(0))=0$ なのでこれは接空間の半径 $L$ の球面に接する速度であり、例えば $v(s)=L(Lu+sv'(0))/|Lu+sv'(0)|$ と構成できます。

$F(s,t)=\exp_p(tv(s)/L)$ は単位速測地線の変分です。$\partial_tF$ は $s$ を固定した速度、$\partial_sF$ は $t$ を固定した変分方向の接ベクトルです。[測地線変分からの Jacobi 方程式](../../GEO/GEO17/index.md#thm-geo17-geodesic-variation-jacobi)により $J_F(t)=\partial_sF(0,t)$ は Jacobi 場で、

$$
J_F(0)=0,\qquad J_F(L)=(d\exp_p)_{Lu}v'(0)=X.
$$

端点条件の一意性から $J_F=J$ です。$s$ が十分小さければ $v(s)$ は第1節の逆写像の定義域 $U$ に属し、各終点までの放射測地線は最短です。[切断点集合の外での距離の滑らかさ](#thm-rcg2-distance-regularity)の勾配公式より $\partial_t F(s,L)=\nabla r(F(s,L))$ です。以下の $D/\partial s,D/\partial t$ はそれぞれ他方を固定した曲線に沿う共変微分です。

捩率0による [変分方向と曲線方向の共変微分の交換](../../GEO/GEO17/index.md#lem-geo17-variation-commutation)から

$$
\nabla_X\nabla r=\left.\frac D{\partial s}\partial_tF(s,L)\right|_{s=0}
=\left.\frac D{\partial t}\partial_sF(s,L)\right|_{s=0}
=J'(L).
$$

さらに [計量両立性による内積の微分](../../GEO/GEO13/index.md#prop-geo13-parallel-isometry)から $d\,g(J',W)/dt=g(J'',W)+g(J',W')$ です。区分的に滑らかな $W$ では各区間で部分積分し、連続性で内部境界項を相殺すると

$$
I(J,W)=[g(J',W)]_0^L-\int_0^L g(J''+R(J,\dot\gamma)\dot\gamma,W)\,dt
=[g(J',W)]_0^L.
$$

$W=J$ なら $I(J,J)=g(J'(L),X)$、$W=V-J$ なら両端0なので $I(J,W)=0$ です。[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)より $g(R(V,\dot\gamma)\dot\gamma,W)=g(R(W,\dot\gamma)\dot\gamma,V)$ となり $I$ は対称だから

$$
I(V,V)=I(J,J)+2I(J,W)+I(W,W)
=I(J,J)+I(W,W).
$$

共役点がないため [指数形式の正定値性](../../GEO/GEO17/index.md#thm-geo17-index-positive)を $W$ に適用でき、$W\ne0$ なら $I(W,W)>0$ となります。これで最小性と等号条件が得られました。
<!-- proof-end -->

## 4. 曲率の上限・下限を二階微分の評価へ変える

[GEO18 の比較関数](../../GEO/GEO18/index.md#def-geo18-model-space) $s_k$ は $s_k''+ks_k=0,\ s_k(0)=0,\ s_k'(0)=1$ を満たし、$k>0$ なら $\sin(\sqrt{k}t)/\sqrt{k}$、$k=0$ なら $t$、$k<0$ なら $\sinh(\sqrt{-k}t)/\sqrt{-k}$ です。

$s_k$ が正である区間で $b_k(t)=s_k'(t)/s_k(t)$ と書きます。

法方向とは放射測地線の速度 $\dot\gamma$ に直交する方向です。[断面曲率の定義](../../GEO/GEO16/index.md#def-geo16-sectional-curvature)から、非零の法方向ベクトル $V$ と単位速度 $\dot\gamma$ の張る平面 $\sigma$ について

$$
g(R(V,\dot\gamma)\dot\gamma,V)=K(\sigma)|V|^2
$$

となります。この等式が曲率の上下界を指数形式へ移す根拠です。$V=0$ なら曲率項は0です。

曲率が一定なら法方向の Jacobi 場はこの関数で書け、端点の微分と値の比が Hessian に現れます。

一般の場合は指数形式の最小性で比較します。

<a id="thm-rcg2-hessian-comparison"></a>

<!-- formal-statement-start -->
> **定理（Hessian 比較定理）**
> 連結完備な境界なし Riemann 多様体 $(M,g)$、点 $p$、$q\notin\{p\}\cup\operatorname{Cut}(p)$、$L=d(p,q)$、一意な単位速最短測地線 $\gamma$ を取る。$k\in\mathbb R$ とし、比較関数 $s_k(t)>0$ が $0<t\le L$ で成り立つとする（$k>0$ なら $L<\pi/\sqrt k$）。
> $\gamma$ に沿うすべての放射方向を含む二次元接平面の断面曲率を $K$ とする。
>
> - $K\ge k$ なら $\operatorname{Hess}r(X,X)\le b_k(L)(|X|^2-dr(X)^2)$。
> - $K\le k$ なら $\operatorname{Hess}r(X,X)\ge b_k(L)(|X|^2-dr(X)^2)$。
>
> ここで $X\in T_qM$ は任意であり、$r=d(p,\cdot)$、$b_k=s_k'/s_k$ である。
<!-- formal-statement-end -->

### 証明の見取り図

曲率下界なら模型の場を実空間へ移して試験します。曲率上界なら実空間の最小化場を模型へ移して下から評価します。どちらも同じ端点を持つ場の指数形式を比較する操作です。

<!-- proof-start -->
### 証明

半径方向の Hessian は0なので $X\perp\dot\gamma(L)$ としてよいです。

$X=0$ は自明とし、$X$ を平行移動して $E(L)=X$ の平行場 $E$ を得ます。

[平行移動の等長性](../../GEO/GEO13/index.md#prop-geo13-parallel-isometry)により $|E|=|X|$、$E\perp\dot\gamma$ が保たれます。

曲率下界 $K\ge k$ の場合、$f(t)=s_k(t)/s_k(L)$ とし、$V=fE$ を試験場とします。$V(0)=0,V(L)=X$、$V'=f'E$ であり、

$$
g(R(V,\dot\gamma)\dot\gamma,V)\ge k f^2|X|^2.
$$

[距離 Hessian の指数形式表示](#prop-rcg2-hessian-index)の最小性から

$$
\operatorname{Hess}r(X,X)\le I(V,V)
\le |X|^2\int_0^L((f')^2-kf^2)\,dt.
$$

$f''=-kf$ なので $(ff')'=(f')^2-kf^2$ です。$f(0)=0,f(L)=1,f'(L)=b_k(L)$ より積分は $b_k(L)$ となります。

曲率上界 $K\le k$ の場合は端点 $X$ の Jacobi 場 $J$ を使います。終点での法方向空間の正規直交基底を [平行移動](../../GEO/GEO13/index.md#def-geo13-parallel-transport)して平行正規直交標構 $E_1(t),\dots,E_{n-1}(t)$ を取ります。$E_i'=0$ なので $J=\sum_i x_i(t)E_i(t)$ と展開すると $J'=\sum_i x_i'(t)E_i(t)$ です。ここで $x_i'=dx_i/dt$ はスカラー成分の微分です。よって $|J'|^2=\sum_i(x_i')^2$、$|J|^2=\sum_i x_i^2$ となり

$$
I(J,J)\ge\int_0^L\sum_i((x_i')^2-kx_i^2)\,dt.
$$

$x_i(0)=0$ で、$a_i=x_i(L)$ とおきます。各成分を $x_i=f a_i+w_i$ と分けると $w_i(0)=w_i(L)=0$ です。交差項は部分積分により

$$
\int_0^L(f'w_i'-kfw_i)\,dt
=[f'w_i]_0^L-\int_0^L(f''+kf)w_i\,dt=0.
$$

残りの積分は非負です。実際、$0<t\le L$ で $b=b_k$ とすると $s_k>0$ だから商の微分により

$$
b'=\frac{s_k''s_k-(s_k')^2}{s_k^2}=-k-b^2.
$$

この式で平方を展開すると

$$
(w_i'-bw_i)^2+(bw_i^2)'=(w_i')^2-kw_i^2.
$$

$t=0$ の近くでは比較関数の Taylor 展開 $s_k=t+O(t^3),s_k'=1+O(t^2)$ より $b=1/t+O(t)$、$w_i=O(t)$ だから $bw_i^2\to0$。終端でも $w_i(L)=0$ です。まず $\varepsilon>0$ として $[\varepsilon,L]$ で積分すると

$$
\int_\varepsilon^L((w_i')^2-kw_i^2)\,dt
=\int_\varepsilon^L(w_i'-bw_i)^2\,dt-b(\varepsilon)w_i(\varepsilon)^2.
$$

右辺の平方積分は非負で、境界項は $\varepsilon\downarrow0$ で0に収束します。左辺の被積分関数は $0$ でも連続なので極限が取れます。よって $\int_0^L((w_i')^2-kw_i^2)\,dt\ge0$。以上から

$$
\operatorname{Hess}r(X,X)=I(J,J)
\ge\sum_i a_i^2\int_0^L((f')^2-kf^2)\,dt
=b_k(L)|X|^2.
$$

一般の $X$ については $X^\perp=X-dr(X)\nabla r$ と置くと $|X^\perp|^2=|X|^2-dr(X)^2$ であり、第2節の半径方向の消失から両不等式が成立します。
<!-- proof-end -->

特に定断面曲率 $k$ の空間では両方を適用できるので等号です。分母が0になる模型の共役時刻では比較式が定義できないことに注意します。

## 5. 球面と双曲空間：距離球面の広がり方

半径 $a$ の標準球面では $k=1/a^2$ で、北極からの距離 $L$ は南極に達するまで $0<L<\pi a$ です。

南極へは異なる経線がすべて長さ $\pi a$ で届き、最短性の一意性が失われます。

また [球面の対蹠点は共役点](../../GEO/GEO17/index.md#prop-geo17-sphere-conjugate)なので指数写像も退化します。

![北極から南極への二本の半大円と切断点](cut-locus.svg)

図の $p$ は北極、$q$ は南極（切断点）です。実線の経路1と破線の経路2は、ともに長さ $\pi a$ の最短測地線です。

[Hessian 比較定理](#thm-rcg2-hessian-comparison)の等号から、法方向の単位ベクトル $X$ について

$$
\operatorname{Hess}r(X,X)=a^{-1}\cot(L/a).
$$

赤道では0、南半球では負、南極へ近づくと負に発散します。これは最短経路が南極へ収束することを二階微分で捉えたものです。

曲率 $-1/a^2$ の標準双曲空間は完備単連結なので [Cartan--Hadamard の定理](../../GEO/GEO18/index.md#thm-geo18-cartan-hadamard)から指数写像は大域微分同相です。[Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow)による最短測地線が一意で微分も可逆なので、切断点集合は空です。比較関数は $a\sinh(t/a)$ であり、$L>0$ の任意の点で

$$
\operatorname{Hess}r(X,X)
=\frac1a\coth(L/a)(|X|^2-dr(X)^2).
$$

これは正で、法方向の単位ベクトルについて $L\to\infty$ で $1/a$ に近づきます。一方 Euclid 空間の $1/L$ は0に近づきます。遠く離れた距離球面でも負曲率の効果が残ることが分かります。

平坦円柱では局所曲率が0で共役点はありませんが、円周方向の反対側には二本の最短経路があるため切断点が生じます。曲率だけから切断点集合が空とは結論できません。

## 6. 演習

<a id="ex-rcg2-a01"></a>
### RCG2-A01 Euclid の距離の Hessian

- Level: A

$\mathbb R^2$ で $p=0,q=(3,4),X=(1,2)$ とする。$dr_q(X)$ と $\operatorname{Hess}r(X,X)$ を求めよ。

<!-- solution-start -->
$r(q)=5,\nabla r=(3/5,4/5)$ なので $dr(X)=3/5+8/5=11/5$。[距離 Hessian の定義と Euclid の確認例](#def-rcg2-distance-hessian)の式に $|X|^2=5$ を入れると

$$
\operatorname{Hess}r(X,X)=\frac15(5-121/25)=\frac4{125}.
$$

半径方向と直交する単位ベクトル $(-4/5,3/5)$ への成分は $2/5$ なので、その二乗を5で割っても同じです。
<!-- solution-end -->

<a id="ex-rcg2-a02"></a>
### RCG2-A02 球面の距離球面

- Level: A

半径2の標準球面で、北極から距離 $L=2\pi/3$ と $L=4\pi/3$ の各点における法方向単位ベクトルへの距離 Hessian を求めよ。比較式の有効範囲も確認せよ。

<!-- solution-start -->
切断時刻は $2\pi$ なので両点は手前にあります。[Hessian 比較定理](#thm-rcg2-hessian-comparison)で上下界を $k=1/4$ とすれば等号となります。

$$
b_{1/4}(L)=\tfrac12\cot(L/2).
$$

それぞれ $L/2=\pi/3,2\pi/3$ なので $1/(2\sqrt3),-1/(2\sqrt3)$ です。$L=2\pi$ では分母 $\sin(L/2)$ が0となり、切断点でもあるので式の適用外です。
<!-- solution-end -->

<a id="ex-rcg2-a03"></a>
### RCG2-A03 双曲空間の比較関数

- Level: A

定断面曲率 $-4$ の標準双曲空間で $s_{-4}(t)$ の初期条件と微分方程式を確認し、法方向の距離 Hessian の係数と無限遠での極限を求めよ。

<!-- solution-start -->
$s(t)=\sinh(2t)/2$ なので $s'(t)=\cosh(2t)$、$s''(t)=2\sinh(2t)=4s(t)$、$s(0)=0,s'(0)=1$ です。$t>0$ で $s>0$ だから [Hessian 比較定理](#thm-rcg2-hessian-comparison)の等号から係数は $2\coth(2t)$ です。

$$
2\coth(2t)=2\frac{1+e^{-4t}}{1-e^{-4t}}\longrightarrow2.
$$
<!-- solution-end -->

<a id="ex-rcg2-a04"></a>
### RCG2-A04 平坦円柱の切断点

- Level: A

円周長 $2\pi a$ の円と直線の積に標準積計量を入れ、点 $p=(0,0)$ から $q=(\theta,z)$ への距離を求めよ。角度は $\theta$ を $2\pi$ 周期で同一視する。

<!-- solution-start -->
円周座標を実数へ持ち上げると計量は $a^2d\theta^2+dz^2$ です。円周の被覆写像 $(\theta,z)\mapsto(\theta\bmod 2\pi,z)$ は局所的に等長です。$p$ からの各区分的に滑らかな曲線は始点 $(0,0)$、終点 $(\theta+2m\pi,z)$ の曲線として持ち上がり、長さを保ちます（曲線を局所的に角度が連続に選べる小区間に分け、前の区間の終角度と一致するよう $2\pi$ の整数倍を足せば持ち上がります）。平面での最短経路は線分であり、各線分を円柱へ戻せます。したがって

$$
r(q)=\min_{m\in\mathbb Z}\sqrt{a^2(\theta+2m\pi)^2+z^2}.
$$

$\theta=\pi$ では $m=0,-1$ が同じ最小値を与え、二本の異なる最短測地線が届きます。

角度の代表元を $-\pi<\theta\le\pi$ と選ぶと、$-\pi<\theta<\pi$ では $m=0$ が一意な最小値を与えます。

平坦なので [Jacobi 方程式](../../GEO/GEO17/index.md#def-geo17-jacobi)は平行標構で $J''=0$ となります。各成分は $A_it+B_i$ であり、両端0なら $B_i=0$、$L A_i=0$、$L>0$ より $A_i=0$ です。従って $J=0$ です。

従って共役点はなく、[切断点集合の外での距離の滑らかさ](#thm-rcg2-distance-regularity)から切断点集合は $\theta=\pi$ の直線です。
<!-- solution-end -->

<a id="ex-rcg2-b01"></a>
### RCG2-B01 曲率下界で試験場を選ぶ

- Level: B

切断時刻の手前にある長さ $L$ の単位速最短測地線に沿い、すべての放射断面曲率が $K\ge-1$ とする。法方向単位ベクトル $X$ への距離 Hessian の上界を指数形式から導け。

<!-- solution-start -->
終点で $X$ を取る平行場 $E$ を作り、$f(t)=\sinh t/\sinh L$、$V=fE$ とします。$V(0)=0,V(L)=X$、$|E|=1$。曲率下界から $g(R(V,\dot\gamma)\dot\gamma,V)\ge-f^2$ なので、[距離 Hessian の指数形式表示](#prop-rcg2-hessian-index)の最小性により

$$
\operatorname{Hess}r(X,X)\le I(V,V)
\le\int_0^L((f')^2+f^2)\,dt.
$$

$f''=f$ だから 被積分関数は $(ff')'$ です。$f(0)=0,f(L)=1,f'(L)=\coth L$ を代入し、上界 $\coth L$ を得ます。
<!-- solution-end -->

<a id="ex-rcg2-b02"></a>
### RCG2-B02 曲率上界と積分の正性

- Level: B

切断時刻の手前で $K\le0$ とし、法方向の端点 $X$ に対する Jacobi 場を平行標構で $J=\sum_i x_iE_i$ と書く。各成分を一次関数と両端0の関数へ分解し、$\operatorname{Hess}r(X,X)\ge |X|^2/L$ を示せ。

<!-- solution-start -->
曲率項は非正なので [距離 Hessian の指数形式表示](#prop-rcg2-hessian-index)から

$$
\operatorname{Hess}r(X,X)=I(J,J)\ge\sum_i\int_0^L(x_i')^2\,dt.
$$

$a_i=x_i(L)$、$w_i=x_i-a_it/L$ とすれば両端0です。各積分を展開すると

$$
\int_0^L(x_i')^2dt=\frac{a_i^2}{L}
+\frac{2a_i}{L}[w_i]_0^L+\int_0^L(w_i')^2dt
\ge\frac{a_i^2}{L}.
$$

中間項は0です。正規直交標構だから $\sum_i a_i^2=|X|^2$ となり結論を得ます。
<!-- solution-end -->

<a id="ex-rcg2-b03"></a>
### RCG2-B03 最短初速度の安定性

- Level: B

完備多様体で $q\ne p$ への最短測地線が一意とする。$q_j\to q$、$\exp_p(v_j)=q_j$、$|v_j|=d(p,q_j)$ とするとき $v_j\to v$（$v$ は $q$ への最短初速度）を証明せよ。指数写像の微分の可逆性は必要か。

<!-- solution-start -->
三角不等式で $||v_j|-|v||\le d(q_j,q)\to0$ なので $v_j$ は有界です。

収束しないならある $\varepsilon>0$ と部分列で $|v_j-v|\ge\varepsilon$ となります。

有限次元の閉有界球はコンパクトなのでさらに部分列 $v_j\to v_*$ が取れます。

連続性で $\exp_p(v_*)=q,|v_*|=d(p,q)$ ですから $v_*$ は最短初速度です。

一意性から $v_*=v$ となり、距離が $\varepsilon$ 以上という条件と矛盾します。

可逆性はこの連続性の証明には不要です。しかし局所逆写像の滑らかさを得るには必要であり、[切断点集合の外での距離の滑らかさ](#thm-rcg2-distance-regularity)では両条件を使います。
<!-- solution-end -->

<a id="ex-rcg2-c01"></a>
### RCG2-C01 距離の二乗の凸性と曲率

- Level: C

連結完備単連結で $K\le0$ の Riemann 多様体を考える。$p$ からの距離 $r$ と $h=r^2/2$ に対し、$q\ne p$ で $\operatorname{Hess}h(X,X)\ge |X|^2$ を示せ。さらに $p$ でも滑らかに延長できることを示し、任意の単位速測地線 $\eta:[0,T]\to M$ に沿って

$$
h(\eta(t))\le (1-t/T)h(\eta(0))+(t/T)h(\eta(T))-\tfrac12t(T-t)
$$

を導け（$T>0$）。

<!-- solution-start -->
[Cartan--Hadamard の定理](../../GEO/GEO18/index.md#thm-geo18-cartan-hadamard)から指数写像は大域微分同相です。[切断点集合の外での距離の滑らかさ](#thm-rcg2-distance-regularity)により $r$ は $p$ を除いて滑らかです。一般の滑らかな関数にも [Hessian の定義](#def-rcg2-distance-hessian)と同じ式 $\operatorname{Hess}h(X,Y)=g(\nabla_X\nabla h,Y)$ を使います。積の微分から $\nabla h=r\nabla r$ であり、$\nabla_X(r\nabla r)=dr(X)\nabla r+r\nabla_X\nabla r$ なので

$$
\operatorname{Hess}h(X,X)=dr(X)^2+r\operatorname{Hess}r(X,X).
$$

[Hessian 比較定理](#thm-rcg2-hessian-comparison)に $k=0$ を用いると $b_0(r)=1/r$ だから

$$
\operatorname{Hess}h(X,X)\ge dr(X)^2+|X|^2-dr(X)^2=|X|^2.
$$

$p$ の [正規座標](../../GEO/GEO14/index.md#def-geo14-normal-coordinates) $v$ では [正規球での基点からの距離](../../GEO/GEO14/index.md#cor-geo14-normal-distance)により $h=\sum_i(v^i)^2/2$ です。

従って $p$ でも滑らかです。原点 $v=0$ では $\partial_i h=v^i=0$、$\partial_j\partial_i h=\delta_{ij}$ です。Hessian の定義から得た第2節の式で接続の補正項 $(\nabla_{\partial_j}\partial_i)h$ は0なので、正規直交基底に関する成分が $\delta_{ij}$、すなわち Hessian は $g_p$ に等しいです。

$F(t)=h(\eta(t))$ と置きます。$F'=g(\nabla h,\dot\eta)$ を $t$ で微分し、計量両立性と [測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation) $\nabla_{\dot\eta}\dot\eta=0$ を使うと

$$
F''(t)=g(\nabla_{\dot\eta}\nabla h,\dot\eta)
+g(\nabla h,\nabla_{\dot\eta}\dot\eta)
=\operatorname{Hess}h(\dot\eta,\dot\eta)\ge1.
$$

$G(t)=F(t)-t^2/2$ と置くと $G''\ge0$ なので $G'$ は単調非減少です。$0<t<T$ では

$$
\frac{G(t)-G(0)}{t}
=\frac1t\int_0^t G'(s)\,ds
\le G'(t)
\le\frac1{T-t}\int_t^T G'(s)\,ds
=\frac{G(T)-G(t)}{T-t}.
$$

正の $t(T-t)$ を掛けて移項すると $TG(t)\le(T-t)G(0)+tG(T)$ です。両端でも等号で成立します。定義を代入すると

$$
F(t)-t^2/2\le(1-t/T)F(0)+(t/T)(F(T)-T^2/2).
$$

$t^2/2$ を右辺へ移して $-tT/2+t^2/2=-t(T-t)/2$ を得ます。曲率の符号が距離二乗の強い凸性として現れました。
<!-- solution-end -->

## 7. 次に進む

距離の Hessian は放射方向では0、法方向では Jacobi 場の終値と終端微分を結ぶ写像として理解できました。次講ではこの写像を行列として追跡し、Riccati 方程式とトレースによる Laplace 比較へ進みます。
