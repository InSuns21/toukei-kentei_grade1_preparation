# RCG4 Bishop–Gromov体積比較・スケールと下限

前提：[RCG3](../RCG3/index.md)、[積測度・Tonelli・Fubini](../../../解析系/F0/F0-00D2C/index.md)。

## 1. 一本の測地線の比較から球の比較へ

前講では [Laplace 比較定理](../RCG3/index.md#thm-rcg3-laplacian-comparison) により、Ricci 曲率の下界から放射測地線に沿う距離球面の広がり率を評価しました。今度は方向をすべて合わせて球の体積を評価します。

例えば平面の円板の面積は $\pi R^2$、半径1の球面上の測地円板の面積は $2\pi(1-\cos R)$（$0<R<\pi$）です。球面では遠くへ進むと経線が再び集まり、最後には反対側の極へ到達します。極座標の積分をそのまま無限に続けることはできません。平坦な円柱でも、曲率は0なのに円周を半周した点で最短経路が合流します。

以下、$(M,g)$ は連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体とし、$p\in M$ を固定します。

$B_g(p,R)=\{q:d_g(p,q)<R\}$ は開距離球、$V_p(R)$ はその Riemann 体積です。[Riemann 体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) に従い、局所座標では係数 $\sqrt{\det(g_{ij})}$ （正の値）を Lebesgue 測度に掛けて体積を測ります。

座標を $x$ から $y$ に替え、それぞれの計量行列を $G_x,G_y$、座標変換の微分行列を $A=(\partial x^i/\partial y^j)$ とします。計量の双線形性により $G_y=A^{\mathsf T}G_xA$ です。[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative) により

$$
\sqrt{\det G_y}=|\det A|\sqrt{\det G_x}.
$$

通常の積分の変数変換で現れる Jacobian の絶対値と一致するので、向き付け不可能な多様体でも、局所座標での Riemann 体積の積分は座標間で整合します。$d=n-1$ と略記します。

$S_p=\{u\in T_pM:g_p(u,u)=1\}$ は接空間の単位球面です。接空間の内積が誘導する球面の面積要素を $d\sigma(u)$、その面積測度を $\sigma$、全面積を $\omega_d=\sigma(S_p)$ とします。ここで $\omega_d$ は球面の面積であり、単位球の体積ではありません。

## 2. 極座標の体積密度

放射測地線 $\gamma_u(t)=\exp_p(tu)$ を考えます。[切断時刻](../../GEO/GEO15/index.md#def-geo15-cut-time) を $c_p(u)$ とします。これは放射測地線が最短であり続ける時刻の上限で、無限大も許します。有限の切断時刻で到達する点全体が [切断点集合](../../GEO/GEO15/index.md#def-geo15-cut-point-locus) です。まず $0<t<c_p(u)$ に限定します。この区間では共役点がなく、指数写像が退化しないことを [切断点集合の外での距離の滑らかさ](../RCG2/index.md#thm-rcg2-distance-regularity) で確認しました。

角度を微小に変化させたときのずれは、前講の [放射 Jacobi テンソル](../RCG3/index.md#def-rcg3-jacobi-tensor) $J_u(t)$ で表せます。

初期法空間 $u^\perp$ の正規直交基底 $w_1,\ldots,w_d$ を放射測地線に沿って平行移動した基底を $E_1(t),\ldots,E_d(t)$ とします。これらは速度に直交する法空間の正規直交基底です。角度の初期変化 $w=\sum_i v_iw_i$ の成分を $v=(v_1,\ldots,v_d)^{\mathsf T}$ とします。対応する Jacobi 場の成分は $J_u(t)v$ なので、実際の接ベクトルは

$$
Y_w(t)=\sum_{j=1}^d(J_u(t)v)_jE_j(t).
$$

つまり $J_u(t)$ の第 $i$ 列は初期変化 $w_i$ に対応する場の成分です。角度方向の小さな平行六面体の体積倍率は、この正規直交基底での行列式の絶対値で測れます。以下、プライムは $u$ を固定した時刻 $t$ に関する微分、$\dot\gamma_u=d\gamma_u/dt$ は測地線の速度を表します。

<a id="def-rcg4-polar-density"></a>

<!-- formal-statement-start -->
> **定義（放射体積密度）**
>
> 連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体の点 $p$ と単位初速度 $u$ に対し、切断時刻を $c_p(u)$ とする。法空間の平行正規直交基底で表した放射 Jacobi テンソルを $J_u$ とする。$0<t<c_p(u)$ における放射体積密度は
>
$$
D_p(t,u)=\det J_u(t)
$$
>
> である。
<!-- formal-statement-end -->

初期条件 $J_u(0)=0$、$J_u'(0)=I_d$（$d$ 次単位行列）から $J_u(t)/t\to I_d$ です。行列式の連続性と各列から $t$ をくくり出す性質により

$$
\frac{D_p(t,u)}{t^d}=\det(J_u(t)/t)\longrightarrow1
\qquad(t\downarrow0).
$$

切断時刻の手前では $J_u$ は可逆であり、[行列式と可逆性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible) よりその行列式は0になりません。始点近くで正なので連続性から全区間で $D_p>0$ です。

初期法基底を直交行列 $O$ で取り替えると、平行基底も同じ $O$ で変わります。新しい基底での初期成分 $v_{\rm new}$ は旧基底では $Ov_{\rm new}$ であり、場の旧成分は $J_u Ov_{\rm new}$ です。これを新基底の成分へ戻すと $O^{\mathsf T}J_u Ov_{\rm new}$ になります。

[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative) と $O^{\mathsf T}O=I_d$ から

$$
\det(O^{\mathsf T}J_u O)=\det(O)^2\det J_u=\det J_u.
$$

従って定義は基底に依存しません。

<!-- definition-example-start: def-rcg4-polar-density -->
**定義の確認**

三次元 Euclid 空間で点 $p=0$、任意の単位初速度 $u$ を取ります。直線 $tu$ はすべての $t>0$ で最短なので切断時刻は無限大です。初期法空間の正規直交基底を $w_1,w_2$ とすれば、Euclid 空間では同じベクトルが時刻 $t$ の平行基底です。曲率行列は0で、[放射 Jacobi テンソル](../RCG3/index.md#def-rcg3-jacobi-tensor) の初期値問題は

$$
J''=0,\qquad J(0)=0,\qquad J'(0)=I_2.
$$

各成分を積分して $J'=I_2$、さらに $J=tI_2$ を得ます。初期変化 $w_i$ に対応する場は $tw_i$ で、二辺は長さ $t$、互いに直交します。従って行列の対角成分はともに $t$ であり、

$$
D_p(t,u)=\det(tI_2)=t^2>0
$$

となります。定義域は全ての $t>0$ で、この面積倍率は基底の選び方によらないことも分かります。
<!-- definition-example-end -->

放射体積密度を実際の体積要素へ結び付けます。

<a id="prop-rcg4-polar-volume"></a>

<!-- formal-statement-start -->
> **命題（測地極座標の体積積分公式）**
>
> 連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体 $(M,g)$、点 $p$、半径 $R>0$ を取る。$S_p$ は接空間の単位球面、$d\sigma$ はその面積要素、$c_p$ は切断時刻、$D_p$ は放射体積密度とする。このとき切断点集合は Riemann 体積0であり、
>
$$
V_p(R)=
\int_{S_p}\int_0^{\min(R,c_p(u))}
D_p(t,u)\,dt\,d\sigma(u).
$$
<!-- formal-statement-end -->

### 証明の見取り図

極座標写像は切断点集合と基点を除けば一対一です。微分は半径方向に単位速度、角度方向に Jacobi テンソルを与えます。残る問題は切断点集合を積分から取り除いてよいことです。各方向には有限の切断時刻が高々一つしかないので、そのグラフは積測度0になります。滑らかな写像が同次元の零集合を零集合へ送ることを使います。

<!-- proof-start -->
### 証明

**極座標領域。** [Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により任意の点へ最短測地線が届きます。写像 $F(t,u)=\exp_p(tu)$ を $(0,\infty)\times S_p$ 上で考えます。

$U=\{(t,u):0<t<c_p(u)\}$ と置きます。[距離の滑らかさの定理](../RCG2/index.md#thm-rcg2-distance-regularity) とその証明から、$F|_U$ は基点と切断点集合を除いた開集合への全単射であり、各点の近傍で滑らかな逆を持ちます。実際、最短初速度が一意で指数写像の微分が可逆な点では、近傍の最短初速度も局所逆写像から得られます。この近傍の初速度はすべて切断時刻より前なので、$U$ 自身も開集合です。局所逆をつなげれば $F|_U$ は微分同相です。

**体積要素。** $u$ で球面に接する正規直交基底を $w_1,\ldots,w_d$ とします。球面接空間は $u^\perp$ です。$u$ を固定して $t$ で微分すると $\partial_t F(t,u)=\dot\gamma_u(t)$ です。一方、$t$ を固定した角度方向の微分は、[指数写像の微分と Jacobi 場](../../GEO/GEO17/index.md#prop-geo17-exp-jacobi) により

$$
dF_{(t,u)}(0,w_i)=(d\exp_p)_{tu}(tw_i).
$$

これは法空間の平行正規直交基底では $J_u(t)e_i$ と表示されます。$e_i$ は $\mathbb R^d$ の標準基底です。[指数写像に関する Gauss の補題](../../GEO/GEO14/index.md#thm-geo14-gauss-lemma) により角度方向は半径方向と直交し、半径方向は長さ1です。角度方向の第 $i$ 列と第 $j$ 列の内積は、法空間の正規直交基底で計算すると

$$
g(dF(0,w_i),dF(0,w_j))
=\sum_{\ell=1}^d (J_u)_{\ell i}(J_u)_{\ell j}
=(J_u^{\mathsf T}J_u)_{ij}.
$$

従って引き戻した計量の行列は

$$
\begin{pmatrix}
1&0\\
0&J_u^{\mathsf T}J_u
\end{pmatrix}.
$$

[Riemann 体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) から、その体積倍率は $\sqrt{\det(J_u^{\mathsf T}J_u)}=|\det J_u|=D_p$ です。ここでは積計量 $dt^2+g_{S_p}$ の正規直交基底を使ったので、元の体積要素は $dt\,d\sigma(u)$ です。

**切断点集合の零測度。** 最短性が成り立つ時刻は閉じた初期区間です。従って任意の $a>0$ で

$$
\{u:c_p(u)\ge a\}
=\{u:d_g(p,F(a,u))=a\}
$$

は連続関数の等値集合として閉じています。したがって $c_p$ は無限大を許す Borel 可測関数です。有限の切断時刻のグラフ

$$
G=\{(t,u):0<t=c_p(u)<\infty\}
$$

も Borel 集合です。各 $u$ に対する切断 $G_u=\{t:(t,u)\in G\}$ は空集合または一点なので、一次元 Lebesgue 測度 $\mathcal L^1(G_u)$ は0です。球面の面積測度は有限、半直線の Lebesgue 測度は $\sigma$ 有限なので積測度を作れます。[切断測度公式](../../../解析系/F0/F0-00D2C/index.md#lem-section-measure) を適用すると

$$
(\mathcal L^1\times\sigma)(G)=\int_{S_p}\mathcal L^1(G_u)\,d\sigma(u)=0.
$$

この零集合を $F$ で写しても体積は0である理由を補います。滑らかな写像を始域・終域の局所座標で表し、始域の小さい閉立方体上に制限すれば微分が有界です。線分に沿って積分すると、座標表示はある有限定数 $L\ge1$ の Lipschitz 写像になります（距離を高々 $L$ 倍に伸ばすという意味です）。

零集合を一辺 $a_j$ の立方体で覆い、$\sum_j a_j^n$ を任意に小さくできます。各立方体の像の直径は高々 $L\sqrt n\,a_j$ なので、一辺 $2L\sqrt n\,a_j$ の立方体で覆えます。像を覆う体積の和は

$$
(2L\sqrt n)^n\sum_j a_j^n
$$

以下となり、像も零集合です。小立方体の外にはみ出す被覆は小立方体との共通部分に制限すれば、同じ直径評価が使えます。局所座標での正の滑らかな体積密度はコンパクトな座標箱上で上下から有界なので、座標 Lebesgue 零集合と体積零集合は一致します。多様体の第二可算性によりこの議論を可算個の座標箱で適用すれば十分です。

切断点集合は定義により $F(G)$ です。以上から体積0です。基点一個も体積0です。

**積分。** $U$ 内では $d_g(p,F(t,u))=t$ です。従って開距離球から基点と切断点集合を除いた部分は $U\cap\{t<R\}$ の微分同相像です。正の体積密度の変数変換により、その体積は $D_p$ の積分です。この変数変換は座標箱のコンパクト台上で通常の変数変換を用い、非負の積分を開集合全体へ広げて得られます。

$U$ 外で被積分関数を0にすれば非負可測関数となります。[Tonelli の定理](../../../解析系/F0/F0-00D2C/index.md#thm-tonelli) によって積分を方向ごとの反復積分にすると、主張の式になります。
<!-- proof-end -->

例えば平坦円柱 $S^1(a)\times\mathbb R$ では局所的に平面なので $D_p(t,u)=t$ ですが、円周方向の切断時刻は $\pi a$ です。密度は正のままでも最短性が失われるため、積分の上端を切断時刻で止める必要があります。

## 3. 模型で割ると単調な量が得られる

実数 $k$ に対する [比較関数](../../GEO/GEO18/index.md#def-geo18-model-space) を

$$
s_k(t)=
\begin{cases}
\sin(\sqrt{k}t)/\sqrt{k}&k>0,\\
t&k=0,\\
\sinh(\sqrt{-k}t)/\sqrt{-k}&k<0
\end{cases}
$$

とします。$L_k=\pi/\sqrt{k}$（$k>0$）、$L_k=\infty$（$k\le0$）と書けば、$0<t<L_k$ で $s_k>0$ です。

定断面曲率 $k$ の標準模型は、$k>0$ では半径 $1/\sqrt{k}$ の球面、$k=0$ では Euclid 空間、$k<0$ では単連結の標準双曲空間です。[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) によって $R_t=kI_d$ なので、[放射 Jacobi テンソルの定義](../RCG3/index.md#def-rcg3-jacobi-tensor) の初期値問題に $J=s_k I_d$ を代入すると方程式と両初期条件を満たします。解の一意性からこれが模型のテンソルです。

球面の最短測地線は大円の短い方の弧なので、切断時刻は反対側の極に達する $L_k$ です。Euclid 空間は直線が常に最短、双曲空間は [Cartan--Hadamard の定理](../../GEO/GEO18/index.md#thm-geo18-cartan-hadamard) と最短測地線の存在から全方向で切断時刻が無限大です。その模型の球体積は [測地極座標の体積積分公式](#prop-rcg4-polar-volume) によって

$$
v_k(R)=\omega_d\int_0^{\min(R,L_k)}s_k(t)^d\,dt
$$

となります。正曲率の模型では反対側の極で積分を止めます。$k=0$ なら $v_0(R)=\omega_d R^n/n$ です。

[Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) は曲率作用素の跡から得られる二変数の共変テンソルです。曲率下界は放射方向の Ricci 曲率だけでなく、全点の全接ベクトルに対して仮定します。すなわち $\operatorname{Ric}_g(X,X)\ge dk\,g(X,X)$ です。

<a id="thm-rcg4-bishop-gromov"></a>

<!-- formal-statement-start -->
> **定理（Bishop–Gromov 体積比較定理）**
>
> $(M,g)$ を連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体とし、実数 $k$ について $\operatorname{Ric}_g\ge(n-1)kg$ と仮定する。$p\in M$、$V_p(R)$ を開距離球の体積、$v_k(R)$ を同じ次元の標準定断面曲率 $k$ の模型の開距離球の体積とする。
>
> このとき任意の $0<r<R<\infty$ に対して
>
$$
0<\frac{V_p(R)}{v_k(R)}
\le\frac{V_p(r)}{v_k(r)}\le1
$$
>
> が成立する。$L_k$ を $k>0$ なら $\pi/\sqrt{k}$、$k\le0$ なら $\infty$ とする。また $0<R<L_k$ で $V_p(R)=v_k(R)$ なら、中心を対応させる等長写像が模型の半径 $R$ の開球と $B_g(p,R)$ の間に存在する（各開球の誘導 Riemann 計量に関する等長性）。
<!-- formal-statement-end -->

### 証明の見取り図

体積密度そのものは増えることもありますが、模型の密度で割れば非増加になります。切断時刻で密度を0に延長してもこの性質は保たれます。方向平均も非増加なので、球体積の比はその加重平均となり、半径を増やすほど小さい値が加わります。

<!-- proof-start -->
### 証明

**方向ごとの密度比較。** $0<t<\min(c_p(u),L_k)$ では $D_p>0$ です。$S=J_u'J_u^{-1}$ は [放射 Jacobi テンソルの対数微分](../RCG3/index.md#def-rcg3-radial-shape-operator)、$r=d_g(p,\cdot)$ は点を変数とする距離関数です。

[RCG3 の行列式の対数微分の計算](../RCG3/index.md#ex-rcg3-c01) と距離 Hessian の跡表示により

$$
\partial_t\log D_p(t,u)=\operatorname{tr}S(t)
=(\Delta_g r)(\gamma_u(t)).
$$

左辺は方向 $u$ を固定した時刻微分であり、右辺は点を変数とする Laplace–Beltrami 作用素を放射測地線上で評価した値です。以下、これらをそれぞれ $(\log D_p)'$、$\Delta_g r$ と略記します。

[Laplace 比較定理](../RCG3/index.md#thm-rcg3-laplacian-comparison) を各時刻 $t$ に適用します。速度は単位長なので仮定から $\operatorname{Ric}(\dot\gamma_u,\dot\gamma_u)\ge dk$ です。よって

$$
\frac{d}{dt}\log\frac{D_p(t,u)}{s_k(t)^d}
=\Delta_g r-d\frac{s_k'}{s_k}\le0.
$$

初期値問題より $D_p/t^d\to1$、$s_k/t\to1$ なので密度比は1に近づきます。従って密度比は正で1以下、かつ非増加です。

$0<t<L_k$ で新しい関数 $Q$ を

$$
Q(t,u)=
\begin{cases}
D_p(t,u)/s_k(t)^d & t<c_p(u),\\
0 & t\ge c_p(u)
\end{cases}
$$

と置きます。切断時刻で正から0への落ち込みしかないので、各方向で $Q$ は非増加かつ $0\le Q\le1$ です。定義により可測です。

**球体積比。** $h(t)=\omega_d^{-1}\int_{S_p}Q(t,u)\,d\sigma(u)$ と置きます。点ごとの不等式を積分すれば $h$ は非増加かつ $0\le h\le1$ です。$0<R<L_k$ では [測地極座標の体積積分公式](#prop-rcg4-polar-volume) によって

$$
\frac{V_p(R)}{v_k(R)}
=\frac{\int_0^R h(t)s_k(t)^d\,dt}
{\int_0^R s_k(t)^d\,dt}.
$$

$w(t)=s_k(t)^d>0$、$I(a)=\int_0^a w(t)\,dt$ と置きます。$0<r<R<L_k$ なら $h(t)\ge h(s)$（$0<t<r<s<R$）です。両辺に $w(t)w(s)$ を掛けて積分します。

$$
\left(\int_0^r hw\right)(I(R)-I(r))
\ge I(r)\int_r^R hw.
$$

両辺に $I(r)\int_0^r hw$ を加えると

$$
I(R)\int_0^r hw\ge I(r)\int_0^R hw.
$$

$I(r)I(R)>0$ で割れば体積比の非増加性を得ます。この議論では $h$ の微分可能性は要求していません。上界1は $h\le1$ を積分すれば得られます。

任意の正半径の球は基点の小さい座標近傍を含み、正の体積密度を積分するため体積は正です。

また各方向で $Q(t,u)\to1$、$0\le Q\le1$ です。球面の面積は有限で $Q$ を定数1で支配できるので、[Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01) により $h(t)\to1$ です。

任意の $\varepsilon>0$ について十分小さい $R$ では $1-\varepsilon\le h(t)\le1$（$0<t<R$）だから

$$
\lim_{R\downarrow0}\frac{V_p(R)}{v_k(R)}=1.
$$

**正曲率での大きい半径。** $k>0$ で $c_p(u)>L_k$ と仮定すると、$J_u(L_k)$ は可逆で $D_p(L_k,u)>0$ です。しかし $t<L_k$ での密度比較は $D_p(t,u)\le s_k(t)^d$ を与え、$t\uparrow L_k$ で右辺は0になります。連続性と矛盾するため $c_p(u)\le L_k$ です。

[Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により任意の点の距離は最短測地線の長さで表せるので $d_g(p,q)\le L_k$。半径 $L_k$ に等しい点は切断点集合に属し、体積0です。従って $R\ge L_k$ で $V_p(R)=V_p(L_k)$、模型体積も一定です。これで全半径について単調性が成立します。

**等号の場合。** $R<L_k$ で $V_p(R)=v_k(R)$ とします。体積積分公式と $0\le Q\le1$ により

$$
\int_{S_p}\int_0^R (1-Q(t,u))w(t)\,dt\,d\sigma(u)=0.
$$

まず全方向で $c_p(u)\ge R$ でなければなりません。もし $c_p(u_0)<a<R$ なら、$\{u:c_p(u)<a\}$ は上で示した閉集合の補集合として開で、$u_0$ を含みます。その開集合は正の球面面積を持ちます。そこでは $a<t<R$ で $Q=0$ なので欠損積分は正となり矛盾します。

次に $0<t<R$ ではすべての方向で $Q$ は滑らかです。もしある点で $Q<1$ なら連続性から近傍で $1-Q$ が正の定数以上となり、再び欠損積分が正となります。従って全点で $Q=1$ です。

各方向で $D_p=s_k^d$ の対数微分を取ると $\Delta_g r=ds_k'/s_k$ です。任意の $0<t<R$ を終点として、前講の [Laplace 比較定理の等号の場合](../RCG3/index.md#thm-rcg3-laplacian-comparison) を適用すると

$$
S(t)=\frac{s_k'(t)}{s_k(t)}I_d.
$$

$S=J_u'J_u^{-1}$ の右から $J_u$ を掛ければ $J_u'=(s_k'/s_k)J_u$ です。$s_k>0$ なので商を微分でき、

$$
(J_u/s_k)'=J_u'/s_k-J_u s_k'/s_k^2=0.
$$

始点で $J_u/s_k\to I_d$ なので $J_u=s_k I_d$ が得られます。[測地極座標の体積積分公式の証明](#prop-rcg4-polar-volume) で求めた計量行列に代入すると、極座標の計量全体は

$$
dt^2+s_k(t)^2g_{S_p}.
$$

これは模型の極座標計量と一致します。模型の中心の接空間から $T_pM$ への線形等長写像を一つ選び、それを角度の対応に使います。両方の指数写像は半径 $R$ 未満で一対一かつ微分が可逆なので、この対応は中心を除いて等長な微分同相となります。中心近くでは指数写像とその局所逆の合成で表されるので滑らかに延長され、計量の一致も連続性から中心で成立します。これが主張の等長写像です。
<!-- proof-end -->

等号の結論は指定した開球の計量についてです。例えば平坦トーラスの十分小さい球は平面の球と等長ですが、トーラス全体は Euclid 空間ではありません。

## 4. 大きな球の下限を小さな球へ運ぶ

比較定理は体積の上界だけではありません。大きい球の体積を下から知っているとき、小さい球の体積を下から評価できます。

<a id="cor-rcg4-volume-lower-bound"></a>

<!-- formal-statement-start -->
> **系（体積下界の小半径への伝播）**
>
> $(M,g)$ を連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体、$\operatorname{Ric}_g\ge(n-1)kg$ とする。$V_p$ は中心 $p$ の球体積、$v_k$ は同次元の定断面曲率 $k$ の模型球体積とする。$0<r\le R$ で $V_p(R)\ge v_*>0$ なら
>
$$
V_p(r)\ge v_*\frac{v_k(r)}{v_k(R)}.
$$
<!-- formal-statement-end -->

[Bishop–Gromov 体積比較定理](#thm-rcg4-bishop-gromov) から $V_p(r)/v_k(r)\ge V_p(R)/v_k(R)$ です。右辺の分子を $v_*$ に下げ、正の $v_k(r)$ を掛ければ結論です。

例えば $n=3$、$\operatorname{Ric}\ge0$、$V_p(2)\ge8$ なら $v_0(r)/v_0(2)=(r/2)^3$ なので $V_p(1/2)\ge8/64=1/8$ です。小半径で下限が $r^3$ に比例するのは自然な次元の効果です。

中心も移せます。$d_g(p,q)\le A$ なら三角不等式により $B_g(p,R)\subset B_g(q,R+A)$。従って $V_q(R+A)\ge v_*$ です。上の [体積下界の伝播](#cor-rcg4-volume-lower-bound) を中心 $q$ に適用すると、$0<r\le R+A$ で

$$
V_q(r)\ge v_*\frac{v_k(r)}{v_k(R+A)}.
$$

曲率下界だけで正の一様な体積下限は出ません。例えば円周 $2\pi a$ の平坦円柱では、点からの半径1の球は高さ差1未満の帯に含まれるので、その面積は高々 $4\pi a$。$a\downarrow0$ で面積は0に近づきます。曲率は全て0のままです。このような体積の縮小を排除するためには別の下限が必要です。

## 5. 計量を拡大したときの比較

長さの単位を変えると、体積と曲率の数値も変化します。一定数 $\lambda>0$ に対して $\widetilde g=\lambda^2g$ とします。$\lambda$ は長さの倍率です。

<a id="prop-rcg4-volume-scaling"></a>

<!-- formal-statement-start -->
> **命題（計量の定数倍と球体積比）**
>
> 連結な $n\ge2$ 次元 Riemann 多様体 $(M,g)$ と定数 $\lambda>0$ に対し、$\widetilde g=\lambda^2g$ とする。任意の点 $p$、半径 $R>0$ について
>
$$
d_{\widetilde g}=\lambda d_g,\qquad
V^{\widetilde g}_p(R)=\lambda^n V^g_p(R/\lambda).
$$
>
> $\operatorname{Ric}_g\ge(n-1)kg$ なら
>
$$
\operatorname{Ric}_{\widetilde g}
\ge(n-1)(k/\lambda^2)\widetilde g.
$$
>
> 模型球体積を $v_k$ とすると
>
$$
\frac{V^{\widetilde g}_p(R)}{v_{k/\lambda^2}(R)}
=\frac{V^g_p(R/\lambda)}{v_k(R/\lambda)}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

長さは計量の平方根、体積は計量行列式の平方根から得られます。一方、定数倍では接続が変わらないので Ricci テンソルは二つの共変添字を持つ形式として変わりません。新しい計量を基準にした曲率下界が $\lambda^{-2}$ 倍になります。

<!-- proof-start -->
### 証明

[曲線の Riemann 長の定義](../../GEO/GEO12/index.md#def-geo12-length-energy) により任意の曲線の長さは

$$
\ell_{\widetilde g}(\gamma)
=\int\sqrt{\lambda^2 g(\dot\gamma,\dot\gamma)}\,dt
=\lambda\ell_g(\gamma).
$$

曲線全体で下限を取ると距離も $\lambda$ 倍になります。従って球は集合として $B_{\widetilde g}(p,R)=B_g(p,R/\lambda)$ です。

[Riemann 体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) によれば、計量の行列式は $\lambda^{2n}$ 倍、体積密度は $\lambda^n$ 倍です。同じ集合上で積分すれば体積の式が従います。

[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) で逆計量の係数は $\lambda^{-2}$ 倍、計量の各偏微分は $\lambda^2$ 倍になります。二つの倍率が相殺するので接続は不変です。[Riemann 曲率作用素](../../GEO/GEO16/index.md#def-geo16-curvature) により曲率作用素 $R(X,Y)Z$ も不変です。

$g$ の正規直交基底を $e_i$ とすると $\widetilde e_i=e_i/\lambda$ は $\widetilde g$ の正規直交基底です。[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) にこれを代入すると

$$
\begin{aligned}
\operatorname{Ric}_{\widetilde g}(X,Y)
&=\sum_i\widetilde g(R(\widetilde e_i,X)Y,\widetilde e_i)\\
&=\sum_i g(R(e_i,X)Y,e_i)\\
&=\operatorname{Ric}_g(X,Y).
\end{aligned}
$$

従って $\operatorname{Ric}_{\widetilde g}\ge dk g=(dk/\lambda^2)\widetilde g$ です。

模型の [比較関数](../../GEO/GEO18/index.md#def-geo18-model-space) について $\widetilde s(t)=\lambda s_k(t/\lambda)$ と置きます。$\lambda$ は定数で、連鎖律により

$$
\widetilde s'(t)=\lambda s_k'(t/\lambda)\frac1\lambda=s_k'(t/\lambda),
\qquad
\widetilde s''(t)=\frac1\lambda s_k''(t/\lambda).
$$

元の方程式 $s_k''=-ks_k$ を代入すると

$$
\widetilde s''(t)=-\frac{k}{\lambda}s_k(t/\lambda)
=-\frac{k}{\lambda^2}\widetilde s(t).
$$

初期条件も $\widetilde s(0)=0$、$\widetilde s'(0)=1$ なので一意性から $\widetilde s=s_{k/\lambda^2}$ です。

$t=\lambda z$ で模型球体積の積分を変数変換します。$\lambda>0$ なので単調な変数変換であり、$dt=\lambda\,dz$ です。正曲率の場合の上端も $L_{k/\lambda^2}=\lambda L_k$ になるため、

$$
v_{k/\lambda^2}(R)
=\omega_d\lambda^{d+1}\int_0^{\min(R/\lambda,L_k)}s_k(z)^d\,dz
=\lambda^n v_k(R/\lambda).
$$

球体積の変換式をこの式で割ると最後の等式が得られます。
<!-- proof-end -->

例えば半径1の標準球面を長さの倍率2で拡大すれば、半径は2、断面曲率は $1/4$ になります。二次元なら同じ対応領域の面積は4倍です。半径 $r$ の球を単位球に正規化するときは $\lambda=1/r$ を選びます。新しい計量は $r^{-2}g$ で、単位球の体積は $r^{-n}V_p^g(r)$ です。この比が小さくならないことが後のコンパクト性の議論で重要になります。

## 6. 演習

<a id="ex-rcg4-a01"></a>
### RCG4-A01 Euclid 球の体積

- Level: A

四次元 Euclid 空間の単位三次元球面の面積を $\omega_3=2\pi^2$ として、放射体積密度と半径2の球体積を求めよ。

<!-- solution-start -->
$d=3$ で曲率行列は0です。[放射 Jacobi テンソル](../RCG3/index.md#def-rcg3-jacobi-tensor) は $J=tI_3$ なので [放射体積密度](#def-rcg4-polar-density) は $D_p=t^3$。切断時刻は無限大です。[測地極座標の体積積分公式](#prop-rcg4-polar-volume) から

$$
V_p(2)=2\pi^2\int_0^2 t^3\,dt
=2\pi^2\frac{2^4}{4}=8\pi^2.
$$

模型は $k=0$ で同じ空間なので体積比は1です。
<!-- solution-end -->

<a id="ex-rcg4-a02"></a>
### RCG4-A02 球面の面積と切断時刻

- Level: A

半径2の標準二次元球面で、中心を一点に固定する。半径 $\pi$ と $3\pi$ の開距離球の面積を求めよ。

<!-- solution-start -->
$k=1/4$、$d=1$、切断時刻は反対側の極へ達する $2\pi$ です。$s_k(t)=2\sin(t/2)$ です。

[測地極座標の体積積分公式](#prop-rcg4-polar-volume) により $R\le2\pi$ では

$$
V_p(R)=2\pi\int_0^R 2\sin(t/2)\,dt
=8\pi(1-\cos(R/2)).
$$

$R=\pi$ なら $8\pi$。$R=3\pi$ では上端を $2\pi$ に止めるので $V_p(3\pi)=8\pi(1-(-1))=16\pi$。球面全体の面積に一致します。
<!-- solution-end -->

<a id="ex-rcg4-a03"></a>
### RCG4-A03 双曲面の面積

- Level: A

断面曲率 $-4$ の標準双曲面の半径 $R>0$ の球体積を求め、小半径で Euclid 面積との比が1に近づくことを示せ。

<!-- solution-start -->
$d=1$、比較関数は $s_{-4}(t)=\sinh(2t)/2$ で、切断時刻は無限大です。[測地極座標の体積積分公式](#prop-rcg4-polar-volume) より

$$
v_{-4}(R)=2\pi\int_0^R \frac{\sinh(2t)}2\,dt
=\frac{\pi}{2}(\cosh(2R)-1).
$$

$\cosh(2R)=1+2R^2+O(R^4)$ を代入すると $v_{-4}(R)=\pi R^2+O(R^4)$。従って $\pi R^2$ で割った比は $1+O(R^2)\to1$ です。
<!-- solution-end -->

<a id="ex-rcg4-a04"></a>
### RCG4-A04 体積下界を移す

- Level: A

連結完備な境界なしの四次元 Riemann 多様体で $\operatorname{Ric}\ge0$、$V_p(4)\ge16$ とする。$V_p(1)$ の下界を求めよ。

<!-- solution-start -->
曲率下界の模型は $k=0$ です。四次元なので $v_0(r)/v_0(R)=(r/R)^4$。[体積下界の小半径への伝播](#cor-rcg4-volume-lower-bound) で $r=1,R=4,v_*=16$ を代入すれば

$$
V_p(1)\ge16(1/4)^4=1/16.
$$
<!-- solution-end -->

<a id="ex-rcg4-b01"></a>
### RCG4-B01 切断時刻で密度が消えるとは限らない

- Level: B

平坦円柱 $S^1(a)\times\mathbb R$ の点 $p$ を固定し、初速度を円周の正方向の単位ベクトルに取る。切断時刻、その手前の放射体積密度、その方向の $Q(t,u)$ を $k=0$ について求めよ。

<!-- solution-start -->
円周の弧長座標を実数へ持ち上げれば、時刻 $t$ の点への円周方向の差は $t+2\pi aj$（$j$ は整数）です。最短長はその絶対値の最小値です。高さ方向の変化は長さを減らさないので、$0<t\le\pi a$ では最初の放射曲線が最短であり、$\pi a<t<2\pi a$ では逆向きの経路の方が短くなります。従って $c_p(u)=\pi a$ です。

局所的な計量は Euclid 計量なので曲率行列は0、$J=t$ です。[放射体積密度](#def-rcg4-polar-density) は $D_p(t,u)=t$（$0<t<\pi a$）。左からの極限は $\pi a>0$ です。しかし模型密度は $s_0(t)=t$ なので

$$
Q(t,u)=
\begin{cases}1&0<t<\pi a,\\0&t\ge\pi a.\end{cases}
$$

これは非増加ですが、切断時刻で不連続です。従って球体積比を証明する際に、$Q$ が全時刻で微分可能だと仮定してはいけません。
<!-- solution-end -->

<a id="ex-rcg4-b02"></a>
### RCG4-B02 中心を移して下限を得る

- Level: B

連結完備な境界なしの三次元 Riemann 多様体で $\operatorname{Ric}\ge0$、$V_p(2)\ge4$、$d_g(p,q)\le1$ とする。$V_q(1/2)$ を下から評価せよ。

<!-- solution-start -->
$x\in B_g(p,2)$ なら三角不等式から

$$
d_g(q,x)\le d_g(q,p)+d_g(p,x)<1+2=3.
$$

従って $B_g(p,2)\subset B_g(q,3)$ なので $V_q(3)\ge4$ です。[体積下界の小半径への伝播](#cor-rcg4-volume-lower-bound) に中心 $q$、$R=3,r=1/2,k=0$ を代入すると

$$
V_q(1/2)\ge4\left(\frac{1/2}{3}\right)^3
=\frac1{54}.
$$

大きい球の中心が変わったため、分母の半径も2から3へ変わったことに注意します。
<!-- solution-end -->

<a id="ex-rcg4-b03"></a>
### RCG4-B03 計量の正規化

- Level: B

五次元 Riemann 多様体で $\operatorname{Ric}_g\ge-4g$、$V_p^g(1/2)\ge1/64$ とする。$\widetilde g=4g$ としたときの Ricci 曲率下界を $\widetilde g$ で表し、$V_p^{\widetilde g}(1)$ の下界を求めよ。

<!-- solution-start -->
$\lambda=2$、$n=5$、$k=-1$ です。[計量の定数倍と球体積比](#prop-rcg4-volume-scaling) より新しい模型曲率は $k/\lambda^2=-1/4$。従って

$$
\operatorname{Ric}_{\widetilde g}
\ge4(-1/4)\widetilde g=-\widetilde g.
$$

同命題の体積式に $R=1$ を代入すると

$$
V_p^{\widetilde g}(1)=2^5V_p^g(1/2)
\ge32/64=1/2.
$$

二つの共変添字を持つ Ricci テンソル自体は変わらず、計量に対する下界の係数だけが変わっています。
<!-- solution-end -->

<a id="ex-rcg4-b04"></a>
### RCG4-B04 切断時刻のグラフと零測度

- Level: B

単位円周上の角度 $\theta$ を $0\le\theta<2\pi$ とし、$c(\theta)=2+\cos\theta$ と置く。この関数を切断時刻の可測性と積分を練習するための抽象的な模型として用いる（実際の多様体の切断時刻と主張するものではない）。

1. $G=\{(t,\theta):t=c(\theta)\}$ が二次元の積測度0であることを示せ。
2. 密度 $D=t$ を $0<t<c(\theta)$ で使うとき、半径3までの積分値を求めよ。

<!-- solution-start -->
(1) $c$ は連続なのでグラフは Borel 可測です。各 $\theta$ に対する切断 $G_\theta=\{2+\cos\theta\}$ は一点なので長さ0です。[切断測度公式](../../../解析系/F0/F0-00D2C/index.md#lem-section-measure) を適用すれば

$$
\mathcal L^2(G)=\int_0^{2\pi}\mathcal L^1(G_\theta)\,d\theta
=\int_0^{2\pi}0\,d\theta=0.
$$

(2) $1\le c(\theta)\le3$ なので、半径3での積分上端は $c(\theta)$ です。

$$
\int_0^{2\pi}\int_0^{c(\theta)}t\,dt\,d\theta
=\frac12\int_0^{2\pi}(2+\cos\theta)^2\,d\theta.
$$

二乗を展開すると $4+4\cos\theta+\cos^2\theta$ です。一周期で $\cos\theta$ の積分は0、$\cos^2\theta=(1+\cos2\theta)/2$ の積分は $\pi$ です。従って

$$
\frac12(4\cdot2\pi+0+\pi)=\frac{9\pi}{2}.
$$

切断時刻を無視した場合の積分は $2\pi\cdot 3^2/2=9\pi$ となり、二倍に過大評価されます。
<!-- solution-end -->

<a id="ex-rcg4-c01"></a>
### RCG4-C01 体積比が一定になる条件

- Level: C

[Bishop–Gromov 体積比較定理](#thm-rcg4-bishop-gromov) の仮定の下で $0<r<R<L_k$ とする。証明で定義した方向平均 $h(t)$ と重み $w(t)=s_k(t)^d$ を用いる。

1. $V_p(r)/v_k(r)=V_p(R)/v_k(R)$ なら $h$ が $(0,R)$ 上でほとんど至る所一定であることを示せ。
2. その定数が1であり、半径 $R$ の開球が模型球と等長であることを示せ。
3. 平坦円柱の円周が $2\pi a$ のとき、$0<r<R<\pi a$ では等号が成立するが、多様体全体の等長性は得られない理由を述べよ。

<!-- solution-start -->
(1) $I(x)=\int_0^x w(t)\,dt$ と置きます。仮定の等式に正の $I(r)I(R)$ を掛け、$I(R)=I(r)+\int_r^R w$ を代入します。共通の項を消去すると

$$
\int_0^r\int_r^R
(h(t)-h(s))w(t)w(s)\,ds\,dt=0.
$$

$h$ は非増加で $t<s$ なので被積分関数は非負です。$w$ は正ですから $h(t)=h(s)$ が積測度に関してほとんど至る所で成立します。

$h$ は単調で可測なので、等号を満たさない組の集合も可測です。この集合の積測度は0であり、[切断測度公式](../../../解析系/F0/F0-00D2C/index.md#lem-section-measure) により、ほとんど全ての $s$ についてその切断の長さは0です。従ってある $s_0\in(r,R)$ を固定しても $h(t)=h(s_0)$ がほとんどすべての $t\in(0,r)$ で成立します。その定数を $b$ とします。

切断測度公式を反対の変数についても適用できます。上で求めた定数との一致は、ほとんどすべての $s\in(r,R)$ について、$h(s)=h(t)$ を満たす $t$ の集合と $h(t)=b$ を満たす $t$ の集合がともに $(0,r)$ の全測度を持つことから従います。両者の共通部分は空でないため $h(s)=b$ です。よって $(0,R)$ のほとんど至る所で一定です。

(2) 第3節の初期極限 $h(t)\to1$ を用います。$h(t)=b$ を満たす時刻を各 $(0,\min(r,1/j))$ から一つずつ取れば、それらは0に近づくので $b=1$ です。体積積分公式の分子と分母が一致し $V_p(R)=v_k(R)$。[Bishop–Gromov 体積比較定理の等号条件](#thm-rcg4-bishop-gromov) により、半径 $R$ の開球は模型球と等長です。

(3) 円柱を弧長座標で平面へ持ち上げます。中心の持ち上げを原点に取り、円周方向の周期は $2\pi a$ です。半径 $R<\pi a$ の円板内の点は円周方向の座標差が絶対値で $2R<2\pi a$ なので、異なる二点が同一視されません。また原点からの距離は、周期方向の他の持ち上げの方が長いので Euclid 距離と一致します。従ってこの円板から円柱の距離球への写像は全単射で、局所計量 $dx^2+dy^2$ を保つため、誘導 Riemann 計量に関して等長です。体積比は1です。

一方、円柱全体の半径 $T$ の球の体積は高さ差 $T$ 未満の帯の面積 $4\pi a T$ 以下です。Euclid 平面の球の面積は $\pi T^2$ であり、$T>4a$ では後者の方が大きくなります。等長写像なら距離球とその面積を保存するため、全体は等長になりません。
<!-- solution-end -->

## 7. まとめ

放射 Jacobi テンソルの行列式を体積密度に変換し、切断時刻で積分を止めれば、Laplace 比較から Bishop–Gromov 体積比較が得られます。大きな球の体積下限は小さな球へ伝播し、計量の定数倍によって模型と実際の球の体積比は保たれます。

次講では、曲率の制御と体積下限から、指数写像がどの範囲で一対一かを測る単射半径へ進みます。
