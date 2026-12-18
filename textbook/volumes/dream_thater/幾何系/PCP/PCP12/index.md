# PCP12 kappa解の曲率比較・Harnack・局所微分評価

## 1. 一点の曲率からどこまで制御できるか

[3次元κ解](../PCP11/index.md#def-pcp11-kappa-solution) は特異点を拡大して得られる模型です。前講では各有限時間区間の曲率が有界であることを条件にしました。しかしその上界は解ごとに異なります。異なる模型を比較するには、基点の曲率だけを使って周辺の曲率を一様に抑える必要があります。

以下、固定した $\kappa>0$ に対する3次元κ解 $g(t)$（$t\le0$）を考えます。

$R$ は [スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)、$q=|\mathrm{Rm}|$ は各時刻の計量による4共変曲率テンソルのノルムです。[前講のκ解の定義](../PCP11/index.md#def-pcp11-kappa-solution) に先立つ縮約式では、3つの曲率作用素の固有値 $\lambda_i$（$i=1,2,3$）が全て非負であり、

$$
R=2\sum_{i=1}^3\lambda_i,\qquad
q=2\sqrt{\sum_{i=1}^3\lambda_i^2}
$$

です。非負数の和と二乗和を比較すると

$$
q\le R\le\sqrt3 q
$$

が成立します。曲率作用素の非負性と Ricci テンソルの非負性は別の条件ですが、[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) により、単位接ベクトル $v$ を含む正規直交基底 $v,e_2,e_3$ では

$$
\operatorname{Ric}(v,v)=\sum_{j=2}^3\operatorname{Rm}(e_j,v,v,e_j)\ge0
$$

です。各項が非負なのは、曲率作用素の二次形式を単位外積 $e_j\wedge v$ に適用した値だからです。

$d_t$ は時刻 $t$ の距離、$B_t(z,r)$ はその距離による中心 $z$、半径 $r>0$ の開球、$\operatorname{Vol}B_t(z,r)$ は同じ時刻の計量による体積です。基点 $(p,t_0)$ の曲率を $Q=R(p,t_0)>0$ と置きます。

[κ解の放物スケール不変性](../PCP11/index.md#prop-pcp11-scaling) を使い、次の計量

$$
\widehat g(s)=Qg(t_0+s/Q)
$$

と置きます。帽子付きの量は拡大計量に関する量で、$s=Q(t-t_0)\le0$ は新しい時間です。スカラー曲率と距離の変換は

$$
\widehat R(y,s)=Q^{-1}R(y,t_0+s/Q),
\qquad
\widehat d_0=\sqrt Q\,d_{t_0}
$$

です。従って $\widehat R(p,0)=1$ になります。

元の距離がいくらであっても、積 $\sqrt Q\,d_{t_0}(p,y)$ が同じなら基点曲率から見た相対的な距離は同じです。

## 2. 時間をずらした曲率比較

本講では点 $x$ を固定した時間微分を

$$
R_t(x,t)=\partial_tR(x,t)=\frac{d}{dt}R(x,t)
$$

と書きます。右端は固定点での一変数関数の通常微分です。

[古代解の微分 Harnack 評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) の完備性、有限閉時間区間での曲率有界性、非負曲率作用素の仮定はκ解の定義で満たされます。接ベクトル $V=0$ を代入すると $R_t\ge0$ です。終端 $t=0$ でも滑らかな左極限により成立します。

また $\operatorname{Ric}\ge0$ なので、[Ricci フロー方程式](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) から固定した接ベクトル $w$ に対して

$$
\partial_t g(t)(w,w)=-2\operatorname{Ric}(w,w)\le0.
$$

従って $a\le s\le b$ なら $g(s)\le g(a)$ が二次形式として成立します。

任意の固定曲線 $c:[0,1]\to M$ の速度を $\dot c=dc/d\xi$（$\xi$ は曲線の変数）と書くと、

$$
L_{g(b)}(c)=\int_0^1|\dot c(\xi)|_{g(b)}\,d\xi
\le\int_0^1|\dot c(\xi)|_{g(a)}\,d\xi=L_{g(a)}(c).
$$

同じ端点を持つ全曲線について下限を取ると $d_b\le d_a$ です。時間が進むと球が点集合として広がる向きに注意します。

<a id="prop-pcp12-two-time"></a>

<!-- formal-statement-start -->
> **命題（κ解の二時刻曲率比較）**
>
> 3次元κ解の任意の点 $x,y$ と時刻 $a<b\le0$ に対して

$$
R(x,a)\le R(y,b)\exp\left(\frac{d_a(x,y)^2}{2(b-a)}\right).
$$

<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

完備性と [Hopf–Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により時刻 $a$ の最短測地線を取ります。これを区間 $[a,b]$ に等速で配分した曲線を $\gamma$ とします。

$$
\gamma(a)=x,\qquad\gamma(b)=y.
$$

$\dot\gamma(s)=d\gamma/ds$ は曲線の速度で、時刻 $s$ を動かす微分です。すると

$$
|\dot\gamma(s)|_{g(a)}=\frac{d_a(x,y)}{b-a}.
$$

計量の単調性により $\gamma$ の速度の二乗は、時刻 $s$ の計量で測ってもこの右辺の二乗以下です。

[古代解の経路に沿う曲率比較](../../RFL/RFL16/index.md#prop-rfl16-path-comparison) の仮定である曲率の正値性はκ解の定義で成立します。まず $b<0$ とすると、経路に沿う通常微分は固定点での時間偏微分とは異なり、空間方向微分も含みます。同命題でこれを積分した評価を使い、正の曲率の対数を取ると

$$
\log R(y,b)-\log R(x,a)
\ge-\frac12\int_a^b|\dot\gamma(s)|_{g(s)}^2ds
\ge-\frac{d_a(x,y)^2}{2(b-a)}.
$$

対数の差を移項して指数関数の単調性を使うと

$$
\frac{R(x,a)}{R(y,b)}
\le\exp\left(\frac{d_a(x,y)^2}{2(b-a)}\right).
$$

正の $R(y,b)$ を掛けると結論です。$b=0$ のときは $a<b_j<0$、$b_j\to0$ として各区間 $[a,b_j]$ で同じ端点 $x,y$ を結び直し、この評価の両辺の極限を取ります。
<!-- proof-end -->

同じ点なら指数は1です。異なる点を固定したまま $b-a$ を0に近づけると指数の上界が発散します。この議論だけでは同時刻の曲率比較は得られません。

## 3. 同時刻の距離比較

同じ基点曲率1に揃えた全κ解について、距離が有限の領域で曲率が一様有界になることが必要です。ここには Harnack とは別の幾何学的入力があります。

Kleiner–Lott, [Notes on Perelman's papers](https://math.berkeley.edu/~lott/ricciflow/perelman), Geometry & Topology 12 (2008), Corollary 42.1 (1) の二方向を用います。

半径 $r$、中心 $z$ の球について、規格化体積と規格化曲率はそれぞれ

$$
r^{-3}\operatorname{Vol} B_t(z,r),\qquad r^2 R(z,t)
$$

です。前者の正の下界と後者の有限上界が互いを制御します。

固定した次元と非崩壊定数に対し、任意の $A>0$ に対応する $v(A)>0$ が存在します。また任意の $v>0$ に対応する有限の $C(v)$ が存在し、

$$
r^2R(z,t)\le A
\ \Longrightarrow\
r^{-3}\operatorname{Vol}B_t(z,r)\ge v(A),
$$

$$
r^{-3}\operatorname{Vol}B_t(z,r)\ge v
\ \Longrightarrow\
r^2R(z,t)\le C(v).
$$

この結果は外部定理として使います。原典の第一方向（体積下界から曲率上界）の証明では点選択・拡大極限と Proposition 41.13 の非コンパクト解の体積成長に関する定理を用います。逆方向では体積比が中間値になる尺度で拡大し、平坦極限と全尺度非崩壊の矛盾を用います。次講の漸近縮小解の構成や標準近傍定理は前提にしません。体積成長に関する原典の結果は §41 の独立の議論からの入力であり、次講でその結論を再び扱う際に本講の距離比較から逆向きに証明したことにはしません。

PCP11のノルム版の非崩壊は、スカラー曲率が $r^{-2}$ 以下なら $q\le R$ によって原典のスカラー版の条件を満たします。完備・古代・正スカラー・非負曲率作用素・有限区間曲率有界の条件も満たしています。ここから具体的な距離比較を導きます。

以降の $\omega(D)$ は規格化距離の上限 $D\ge0$ に対する曲率比の上界で、非減少とは $D_1\le D_2$ のとき $\omega(D_1)\le\omega(D_2)$ となることです。

<a id="thm-pcp12-distance"></a>

<!-- formal-statement-start -->
> **定理（κ解の有界距離での曲率上界）**
>
> $\kappa>0$ にのみ依存する有限値の非減少関数 $\omega:[0,\infty)\to[1,\infty)$ が存在する。任意の3次元κ解、任意の同時刻の点 $p,y$ で

$$
R(y,t)\le R(p,t)\omega\left(\sqrt{R(p,t)}\,d_t(p,y)\right).
$$

<!-- formal-statement-end -->

### 証明の見取り図

基点の単位球の体積下界を得て、その球を離れた点の大きい球に含めます。Ricci 曲率非負の体積比較によって離れた点の単位球の体積も下から抑え、原典の逆方向を適用します。

<!-- proof-start -->
### 証明

[κ解の放物スケール不変性](../PCP11/index.md#prop-pcp11-scaling) で時刻を0、基点の曲率を1にします。以降この規格化計量で考えます。

上記 Corollary 42.1 (1) の曲率上界から体積下界への方向に $A=r=1$ を代入すると

$$
\operatorname{Vol}B_0(p,1)\ge v(1)=v_0>0.
$$

$d_0(p,y)\le D$ とします。三角不等式から

$$
B_0(p,1)\subset B_0(y,D+1)
$$

です。非負 Ricci 曲率の下での [Bishop–Gromov 体積比較定理](../../RCG/RCG4/index.md#thm-rcg4-bishop-gromov) では、半径を大きくすると体積を半径の3乗で割った値は非増加です。

中心 $y$ と半径 $1,D+1$ に適用します。$D=0$ の場合は半径が等しく、体積比較は等号です。

$$
\operatorname{Vol}B_0(y,1)
\ge\frac{\operatorname{Vol}B_0(y,D+1)}{(D+1)^3}
\ge\frac{v_0}{(D+1)^3}.
$$

Corollary 42.1 (1) の体積下界から曲率上界への方向を半径1で使うと

$$
R(y,0)\le C(v_0/(D+1)^3).
$$

非崩壊定数は固定した $\kappa$ とし、基点曲率1の全κ解を考えます。各 $D$ に対し、基点から距離 $D$ 以下の点の曲率値全体の上限と1の大きい方を $\omega(D)$ と取ります。今の評価で有限であり、対象集合は $D$ とともに広がるため非減少です。クラスが空なら1と取ればよいです。

規格化を戻すと曲率の比は $R(y,t)/R(p,t)$、距離は $\sqrt{R(p,t)}d_t(p,y)$ となり結論が従います。
<!-- proof-end -->

この関数の数値や増大速度はここでは求めていません。球面・円柱では同じ時刻のスカラー曲率は空間的に一定なので、これらの模型に限れば $\omega(D)=1$ で足ります。一般のκ解にその定数を共通使用できるとは限りません。

## 4. 曲率上界を時間方向へ延ばし、微分を評価する

同時刻の評価を過去側の動く球へ延ばします。動く球とは、中心と半径は固定し、距離を測る計量だけを各時刻の $g(s)$ に替えた球です。任意の $s\le t_0$ と $y\in B_s(p,Q^{-1/2})$ について

$$
d_{t_0}(p,y)\le d_s(p,y)<Q^{-1/2}
$$

です。さらに固定点の [古代解の微分 Harnack 評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) による $R_s=\partial_sR\ge0$ と [κ解の有界距離での曲率上界](#thm-pcp12-distance) によって

$$
q(y,s)\le R(y,s)\le R(y,t_0)\le Q\omega(1).
$$

時間区間を $[t_0-Q^{-1},t_0]$ に制限すれば、曲率上界・半径・時間幅がすべて $Q$ から決まります。

$\nabla$ は各時刻の Levi-Civita 接続による空間共変微分です。$\nabla^m\mathrm{Rm}$ は曲率テンソルを $m$ 回共変微分した $(4+m)$ 共変テンソルです。ノルムはその時刻の正規直交枠で全成分の二乗和の平方根を取ったものです。

スカラー関数については $\nabla R$ を計量で対応する勾配としても書きます。$\Delta R$ は二階空間共変微分の計量による跡です。これらは [Shi の高階局所導関数評価](../../RFL/RFL12/index.md#thm-rfl12-shi-local-higher) で扱った記法です。

<a id="thm-pcp12-derivatives"></a>

<!-- formal-statement-start -->
> **定理（κ解の尺度不変な局所微分評価）**
>
> 各整数 $m\ge1$ について $\kappa,m$ のみに依存する定数 $D_m$ が存在し、3次元κ解の任意の $(p,t_0)$、$Q=R(p,t_0)$ に対して

$$
|\nabla^m\mathrm{Rm}|(y,t_0)\le D_m Q^{1+m/2}
\quad(d_{t_0}(p,y)\le Q^{-1/2}/2).
$$

> 特に $\kappa$ のみから定まる正定数 $\eta$ により基点で

$$
|\nabla R|\le\eta R^{3/2},\qquad
0\le\partial_tR\le\eta R^2.
$$

<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

評価に使う定数をまとめます。

$$
W=\omega(1),\qquad r=Q^{-1/2},\qquad K=QW.
$$

時間を $u=s-(t_0-Q^{-1})$ に移すと区間は $[0,Q^{-1}]$ です。

上で示した動く半径 $r$ の球の曲率上界は $K$ です。完備性もあるので [Shi の高階局所導関数評価](../../RFL/RFL12/index.md#thm-rfl12-shi-local-higher) を適用できます。終端の $u=Q^{-1}$ では

$$
\begin{aligned}
|\nabla^m\mathrm{Rm}|
&\le C_{3,m}K(1/u+K+r^{-2})^{m/2}\\
&=C_{3,m} WQ\big((2+W)Q\big)^{m/2}.
\end{aligned}
$$

従って $D_m=C_{3,m}W(2+W)^{m/2}$ です。

計量と接続は共変微分について整合しているため、[スカラー曲率を取る二重縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) と共変微分は交換します。点と時刻を固定して正規直交枠 $e_1,e_2,e_3$ を選び、$\mathrm{Rm}_{ijji}=\mathrm{Rm}(e_i,e_j,e_j,e_i)$ と書きます。縮約の順序は断面曲率が正となる前講の規約です。添字 $a,i,j$ はそれぞれ $1,2,3$ を動きます。

$$
R=\sum_{i,j=1}^3\mathrm{Rm}_{ijji},\qquad
(\nabla R)_a=\sum_{i,j=1}^3(\nabla\mathrm{Rm})_{aijji}.
$$

[Cauchy–Schwarz 不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) で9項の和の二乗を評価し、$a$ についても和を取ると

$$
|\nabla R|^2
\le9\sum_{a,i,j=1}^3|(\nabla\mathrm{Rm})_{aijji}|^2
\le9|\nabla\mathrm{Rm}|^2.
$$

従って $|\nabla R|\le3|\nabla\mathrm{Rm}|$ です。二階もテンソルとして縮約するので、枠自体の微分を省略しているのではありません。

$$
\Delta R=\sum_{a,i,j=1}^3(\nabla^2\mathrm{Rm})_{aaijji}.
$$

27項に [Cauchy–Schwarz 不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) を適用すると

$$
|\Delta R|^2\le27\sum_{a,i,j=1}^3
|(\nabla^2\mathrm{Rm})_{aaijji}|^2
\le27|\nabla^2\mathrm{Rm}|^2.
$$

従って $|\Delta R|\le\sqrt{27}\,|\nabla^2\mathrm{Rm}|$ です。

[Ricci テンソルの対称性](../../GEO/GEO16/index.md#prop-geo16-ricci-symmetric) により、時刻と点を固定した正規直交基底での行列

$$
B_{ij}=\operatorname{Ric}(e_i,e_j)
$$

は実対称行列です。任意の接ベクトル $v=\sum_i z_i e_i$ について $\operatorname{Ric}(v,v)=z^{\mathsf T}Bz\ge0$ です。従って [実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral) で正規直交固有基底を取ると、各固有値 $\rho_i$ はその単位固有ベクトルに対する Ricci の値なので非負です。

跡の定義から $\sum_i\rho_i=R$ です。ノルムは対角成分の二乗和なので

$$
|\operatorname{Ric}|^2=\sum_i\rho_i^2
\le\left(\sum_i\rho_i\right)^2=R^2.
$$

[スカラー曲率発展式](../../RFL/RFL3/index.md#thm-rfl3-scalar-evolution) に代入し、基点で

$$
\partial_tR=\Delta R+2|\operatorname{Ric}|^2
\le(\sqrt{27}D_2+2)Q^2.
$$

下界0は [古代解の微分 Harnack 評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) です。従って $\eta=\max(3D_1,\sqrt{27}D_2+2,1)$ と取れます。
<!-- proof-end -->

なぜ指数が $3/2$ と2になるのでしょうか。

[曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により、計量を定数 $Q$ 倍にすると接続は変わらず、スカラー曲率は $Q^{-1}$ 倍です。勾配ノルムは逆計量による縮約でさらに $Q^{-1/2}$ 倍されます。

時間は $s=Q(t-t_0)$ で、点を固定した連鎖律から

$$
\partial_s\widehat R(y,s)
=Q^{-1}(\partial_tR)(y,t_0+s/Q)\frac{dt}{ds}
=Q^{-2}(\partial_tR)(y,t_0+s/Q).
$$

一方、空間勾配のノルムは $Q^{-3/2}$ 倍です。したがって

$$
\frac{|\widehat\nabla\widehat R|}{\widehat R^{3/2}}
=\frac{|\nabla R|}{R^{3/2}},
\qquad
\frac{\partial_s\widehat R}{\widehat R^2}
=\frac{\partial_tR}{R^2}.
$$

例えば [前講のκ解の確認](../PCP11/index.md#def-pcp11-kappa-solution) で扱った丸球面では空間微分は0で、定数 $a>0$ に対して

$$
R=\frac{6}{a-4t},\qquad R_t=\frac{24}{(a-4t)^2}
$$

です。従って $R_t/R^2=2/3$ です。円柱では定数 $b>0$ に対して

$$
R=\frac{2}{b-2t},\qquad R_t=\frac{4}{(b-2t)^2}
$$

なので比は1です。

## 5. 微分評価で近くの曲率を両側から挟む

曲率が正なので逆平方根と逆数を使うことができます。これらは曲率の大小を長さと時間の尺度へ変換した量です。

<a id="prop-pcp12-inverse"></a>

<!-- formal-statement-start -->
> **命題（逆曲率尺度の局所比較）**
>
> 3次元κ解で[κ解の尺度不変な局所微分評価](#thm-pcp12-derivatives) の定数を $\eta>0$ とする。同時刻の点 $p,y$ について $Q=R(p,t)$、$u=\eta\sqrt Q\,d_t(p,y)/2$ と置く。$u<1$ なら

$$
\frac{Q}{(1+u)^2}\le R(y,t)\le\frac{Q}{(1-u)^2}.
$$

> 固定した点 $p$ の時刻 $s\le t$ では

$$
\frac{R(p,t)}{1+\eta R(p,t)(t-s)}
\le R(p,s)\le R(p,t).
$$

<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[κ解の尺度不変な局所微分評価](#thm-pcp12-derivatives) は基点を任意に選べるので、全点で

$$
|\nabla(R^{-1/2})|
=\tfrac12 R^{-3/2}|\nabla R|\le\eta/2.
$$

完備性により [Hopf–Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) から、固定時刻 $t$ の単位速さの最短測地線 $\alpha:[0,\ell]\to M$ を取れます。ここで $\ell=d_t(p,y)>0$ とします。

曲線の変数を $\xi$ とし、時刻は固定します。連鎖律から

$$
\left|\frac{d}{d\xi}R(\alpha(\xi),t)^{-1/2}\right|
=\left|g(t)(\nabla R^{-1/2},\dot\alpha)\right|
\le\eta/2.
$$

$\xi$ を $0$ から $\ell$ まで積分すると

$$
|R(y,t)^{-1/2}-Q^{-1/2}|\le\eta d_t(p,y)/2.
$$

$p=y$ のときも差は0です。上下界に $\sqrt Q$ を掛けると $1-u\le\sqrt{Q/R(y,t)}\le1+u$ です。$u<1$ なら両端が正なので、逆数の二乗を取って空間評価を得ます。

同じ点の時間変化については、空間点 $p$ を固定し、時間変数を $\tau$ として連鎖律を使います。$R(p,\tau)>0$ なので

$$
-\eta\le\frac{d}{d\tau}\frac1{R(p,\tau)}
=-R(p,\tau)^{-2}\partial_\tau R(p,\tau)\le0.
$$

これを $s$ から $t$ まで積分すると

$$
0\le R(p,s)^{-1}-R(p,t)^{-1}\le\eta(t-s).
$$

従って

$$
R(p,t)^{-1}\le R(p,s)^{-1}
\le R(p,t)^{-1}+\eta(t-s).
$$

全て正なので逆数を取ると不等号が反転します。右端の逆数の分母・分子に $R(p,t)$ を掛ければ時間評価です。
<!-- proof-end -->

空間では $u\le1/2$ なら

$$
4Q/9\le R(y,t)\le4Q
$$

です。時間では $t-s\le1/(\eta Q)$ なら

$$
Q/2\le R(p,s)\le Q
$$

です。近くの点の比較を距離任意の評価と混同してはいけません。逆平方根の下界が0以下になった場合、その下界から曲率の有限上界を得ることはできないためです。

## 6. 演習

<a id="ex-pcp12-a01"></a>
### PCP12-A01 放物スケール

- Level: A

基点曲率が9、同時刻の点までの距離が2/3である。曲率1に規格化した距離を求めよ。

<!-- solution-start -->
[κ解の放物スケール不変性](../PCP11/index.md#prop-pcp11-scaling) で計量を9倍する。距離は3倍なので $3\cdot2/3=2$ です。
<!-- solution-end -->

<a id="ex-pcp12-a02"></a>
### PCP12-A02 二時刻比較

- Level: A

κ解で $a=-2,b=0$、$d_a(x,y)=2$、$R(y,b)=5$ とする。$R(x,a)$ の上界を求めよ。

<!-- solution-start -->
[κ解の二時刻曲率比較](#prop-pcp12-two-time) の指数は $2^2/(2\cdot2)=1$ です。従って $R(x,a)\le5e$ です。
<!-- solution-end -->

<a id="ex-pcp12-a03"></a>
### PCP12-A03 Shi評価の尺度

- Level: A

基点曲率 $Q=4$、$\omega(1)=3$ と仮定する。第4節の Shi 評価で使う半径、時間幅、曲率上界と $1/u+K+r^{-2}$ を計算せよ。

<!-- solution-start -->
[κ解の尺度不変な局所微分評価](#thm-pcp12-derivatives) の証明に従い、$r=4^{-1/2}=1/2$、移動後の終端時刻（時間幅）$u=1/4$、$K=4\cdot3=12$ です。従って

$$
1/u+K+r^{-2}=4+12+4=20.
$$

[Shi の高階局所導関数評価](../../RFL/RFL12/index.md#thm-rfl12-shi-local-higher) の右辺へ $m=1,2$ を代入すると、一次微分の上界は $12C_{3,1}\sqrt{20}$、二次微分の上界は $240C_{3,2}$ となります。
<!-- solution-end -->

<a id="ex-pcp12-a04"></a>
### PCP12-A04 円柱の時間微分

- Level: A

単位丸球面 $S^2$ の計量を $\sigma_2$、直線座標を $y$ とし、$dy^2=dy\otimes dy$ を直線上の標準計量とします。$g(t)=(6-2t)\sigma_2+dy^2$ の時刻 $t=-1$ における $R$ と $R_t/R^2$ を求めよ。

<!-- solution-start -->
[定断面曲率空間の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) により、2次元球面因子のスカラー曲率は $R=2/(6-2t)$ です。平坦な直線因子は寄与しません。点を固定して時間 $t$ で微分すると

$$
R_t=2(-1)(6-2t)^{-2}(-2)=\frac{4}{(6-2t)^2}.
$$

時刻 $-1$ では $6-2t=8$ なので $R=1/4$、$R_t=1/16$、比は $R_t/R^2=1$ です。
<!-- solution-end -->

<a id="ex-pcp12-b01"></a>
### PCP12-B01 体積下界の伝播

- Level: B

基点曲率1のκ解で $\operatorname{Vol}B(p,1)\ge v_0>0$ とする。同じ時刻の点 $y$ が $d(p,y)\le4$ を満たすとき、$B(y,2)$ の規格化体積の下界を求めよ。

<!-- solution-start -->
三角不等式で $B(p,1)\subset B(y,5)$ です。非負 Ricci 曲率による [Bishop–Gromov 体積比較定理](../../RCG/RCG4/index.md#thm-rcg4-bishop-gromov) を中心 $y$ の半径2と5に使います。

$$
\frac{\operatorname{Vol}B(y,2)}{8}
\ge \frac{\operatorname{Vol}B(y,5)}{125}
\ge v_0/125.
$$

Corollary 42.1 (1) を半径2に適用すると $4R(y)\le C(v_0/125)$ となります。中心を動かすだけで元の単位球と同じ体積下界を主張してはいけません。
<!-- solution-end -->

<a id="ex-pcp12-b02"></a>
### PCP12-B02 空間の両側評価

- Level: B

あるκ解で $\eta=2$ が微分評価の定数として使えるとする。$R(p,t)=4$、$d_t(p,y)\le1/8$ の場合に曲率の両側評価を求めよ。距離が1の場合は同じ方法で上界を得られるか。

<!-- solution-start -->
[逆曲率尺度の局所比較](#prop-pcp12-inverse) で $u=\eta\sqrt Q\,d/2\le1/4$。よって

$$
64/25\le R(y,t)\le64/9.
$$

距離1の場合は $u=2$ で逆平方根の下界 $1-u$ が負です。正の量を負の数で下から抑えても有限の曲率上界は出ません。その場合でも [κ解の有界距離での曲率上界](#thm-pcp12-distance) により $R(y,t)\le4\omega(2)$ です。
<!-- solution-end -->

<a id="ex-pcp12-b03"></a>
### PCP12-B03 時間の両側評価

- Level: B

$\eta=3$、$R(p,0)=2$ のκ解で、時刻 $-1/6$ における曲率の下界と上界を求めよ。また $t=0$ より未来にこの解が存在するとは結論できない理由を述べよ。

<!-- solution-start -->
[逆曲率尺度の局所比較](#prop-pcp12-inverse) で $1+\eta R(p,0)(0-s)=1+3\cdot2/6=2$。従って $1\le R(p,-1/6)\le2$。κ解の定義は $t\le0$ の存在しか要求していません。微分評価は既に解が存在する点で成立する不等式なので、それだけでは未来の存在区間は得られません。
<!-- solution-end -->

<a id="ex-pcp12-b04"></a>
### PCP12-B04 スカラー曲率の縮約

- Level: B

3次元の滑らかな非正規化 Ricci フローの一点・一時刻で $|\nabla\mathrm{Rm}|\le2Q^{3/2}$、$|\nabla^2\mathrm{Rm}|\le Q^2$、非負 Ricci 曲率、基点のスカラー曲率 $Q>0$ が分かっている。$|\nabla R|$ と $R_t$ の上界を求めよ。

<!-- solution-start -->
[κ解の尺度不変な局所微分評価](#thm-pcp12-derivatives) の証明で用いた縮約の不等式は、κ解であることとは独立に3次元の各点で成立します。$\nabla R$ の各成分は9項の和なので、そのノルムは $3|\nabla\mathrm{Rm}|$ 以下です。

Laplace 作用素は27項の和なので

$$
|\Delta R|\le\sqrt{27}Q^2.
$$

非負な Ricci 固有値の二乗和は和の二乗以下で $|\operatorname{Ric}|^2\le Q^2$ です。

[スカラー曲率発展式](../../RFL/RFL3/index.md#thm-rfl3-scalar-evolution) を用いて

$$
|\nabla R|\le6Q^{3/2},\qquad
R_t\le(\sqrt{27}+2)Q^2.
$$

この計算だけから $R_t\ge0$ は得られません。下界を [古代解の微分 Harnack 評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) で導くには、古代性に加えて完備性、非負曲率作用素、各有限閉時間区間の曲率有界性が必要です。Ricci の非負性だけでは曲率作用素の非負性を保証しません。
<!-- solution-end -->

<a id="ex-pcp12-c01"></a>
### PCP12-C01 一点から時空間評価へ

- Level: C

3次元κ解で $R(p,0)=Q>0$ とする。$L>0$ と整数 $m\ge1$ を固定し、$s\in[-L^2/Q,0]$、$d_s(p,y)<L/\sqrt Q$ の動く球を考える。

1. この領域の曲率ノルムを $Q$ と $\omega$ で抑えよ。
2. 時刻0で $d_0(p,y)\le L/(2\sqrt Q)$ の点の $m$ 階曲率微分の上界を求めよ。
3. $L$ を固定したとき $Q$ に依存しない規格化微分上界が得られる理由を述べよ。

<!-- solution-start -->
1. 非負 Ricci 曲率から $d_0(p,y)\le d_s(p,y)$、[古代解の微分 Harnack 評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) から $R(y,s)\le R(y,0)$ です。[κ解の有界距離での曲率上界](#thm-pcp12-distance) と $q\le R$ により

$$
q(y,s)\le R(y,0)\le Q\omega(L).
$$

2. [Shi の高階局所導関数評価](../../RFL/RFL12/index.md#thm-rfl12-shi-local-higher) に外側半径 $r=L/\sqrt Q$、時間幅 $u=L^2/Q$、曲率上界 $K=Q\omega(L)$ を代入する。動く球全体での曲率条件は1で確認済みです。

$$
1/u+K+r^{-2}=Q(2/L^2+\omega(L)).
$$

従って内側半径 $r/2$ で

$$
|\nabla^m\mathrm{Rm}|
\le C_{3,m}\omega(L)(2/L^2+\omega(L))^{m/2}Q^{1+m/2}.
$$

3. [曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により、計量を $Q$ 倍すると接続は変わらず、$(0,4)$ 曲率テンソルは $Q$ 倍です。$m$ 回共変微分したテンソルのノルムには、逆計量による $4+m$ 個の縮約が入ります。したがってノルムの倍率は

$$
Q^{1-(4+m)/2}=Q^{-1-m/2}.
$$

2の右辺の $Q^{1+m/2}$ は消え、残る係数は $\kappa,L,m$ にのみ依存します。

時間幅は規格化後に $L^2$、外側半径は $L$ です。
<!-- solution-end -->

## 7. 次講への接続

一点の曲率で規格化すると、距離が有界な領域の曲率と局所微分を一様に制御できます。次講では遠い過去へ時刻を移しながら基点と尺度を選び、漸近縮小解と体積成長を調べます。上で引用した体積・曲率の比較に含まれる外部定理と、次講で新たに構成する縮小極限とを区別します。

参考：Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), §11。Kleiner–Lott, Notes on Perelman's papers, §41–42, Corollary 42.1。Morgan–Tian, [Ricci Flow and the Poincaré Conjecture](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/), Chapter 9。
