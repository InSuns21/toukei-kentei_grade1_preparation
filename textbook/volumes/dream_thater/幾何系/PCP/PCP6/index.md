# PCP6 局所非崩壊 II：局所化・曲率上界・背理法

## 1. 曲率が小さければ体積も十分にあるのか

平坦な細いトーラスでは曲率が零でも、短い周期より大きな半径の球は Euclid 球に比べて小さな体積しか持ちません。曲率だけから体積の下界を出すことはできません。しかし閉多様体の Ricci フローでは、初期計量と有限な時間上限を固定すれば、エントロピーの一様下界がこの不足を補います。

[Perelmanのmu汎関数](../PCP4/index.md#def-pcp4-mu) は規格化された W の下限です。前講の [局所体積比によるmuの上界](../PCP5/index.md#thm-pcp5-local-test-bound) は、曲率上界に加えて外球と内球の体積の比の上界を必要としました。今回は体積の小さい球の内部から、その比が制御された尺度を探します。曲率上界は小さい球にも引き継げるので、そこでエントロピーを比較できます。

$(M,g)$ を連結な向き付き滑らかな閉（コンパクトで境界のない）$n$ 次元 [Riemann 多様体](../../GEO/GEO12/index.md#def-geo12-riemannian-metric)（$n\ge3$）とします。点 $x$ と計量 $g$ を固定し、[Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance) $d_g$ と [Riemann 体積形式](../../GEO/GEO12/index.md#def-geo12-volume) による体積要素 $dV_g$ を使って

$$
B_g(x,s)=\{y\in M:d_g(x,y)<s\},
\qquad
V(s)=\operatorname{Vol}_g B_g(x,s)=\int_{B_g(x,s)}dV_g
$$

と書きます。変数 $s>0$ は半径です。球は空でない開集合なので $V(s)>0$ です。$q(s)=V(s)/s^n$ は無次元の体積比、$\omega_n$ は $n$ 次元 Euclid 単位球の体積とします。

## 2. 半径を半分ずつにする

滑らかな計量では、十分小さな球は接空間の球に近付きます。各点・各計量でのこの事実だけを使い、フロー全体で一様な近似半径を仮定しないことが重要です。

<a id="lem-pcp6-small-ball"></a>

<!-- formal-statement-start -->
> **補題（微小球の体積比の極限）**
>
> 連結な向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$ の任意の点 $x$ に対して

$$
\lim_{s\downarrow0}\frac{\operatorname{Vol}_g B_g(x,s)}{s^n}=\omega_n.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

点 $x$ の接空間に向きと整合する正規直交基底を取り、指数写像による [正規座標](../../GEO/GEO14/index.md#def-geo14-normal-coordinates) を使います。座標を $z=(z^1,\ldots,z^n)$ とし、$\partial_{z^i}$ は他の座標を固定した第 $i$ 座標方向の偏微分を表す座標ベクトル場とします。

[Riemann 距離が多様体位相を誘導する](../../GEO/GEO12/index.md#thm-geo12-distance-topology) ので、十分小さい半径 $s$ の距離球は正規座標近傍に含まれます。[正規球での基点からの距離](../../GEO/GEO14/index.md#cor-geo14-normal-distance) から、この距離球の座標像は $|z|<s$ です。

計量行列 $G(z)=(g_{ij}(z))$ の成分は、座標ベクトルの内積 $g_{ij}=g(\partial_{z^i},\partial_{z^j})$ です。任意の非零実ベクトル $a=(a^1,\ldots,a^n)$ に対して

$$
a^{\mathsf T}G(z)a
=g\left(\sum_i a^i\partial_{z^i},\sum_j a^j\partial_{z^j}\right)>0
$$

となるので、$G$ は正定値であり $\det G>0$ です。[正規座標の基点での基本性質](../../GEO/GEO14/index.md#thm-geo14-normal-coordinate-properties) によれば $G(0)=I_n$ です。向きと整合する座標での [Riemann 体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) から

$$
\begin{aligned}
V(s)&=\int_{|z|<s}\sqrt{\det G(z)}\,dz,\\
q(s)&=\int_{|w|<1}\sqrt{\det G(sw)}\,dw.
\end{aligned}
$$

第2式では $s>0$ を固定し、積分変数を $z=sw$ に取り替えました。変換の逆写像は $w=z/s$、Jacobian 行列は $sI_n$ なので、体積要素は $dz=s^n\,dw$ となります。この $s^n$ が $q(s)$ の分母と相殺します。

計量の滑らかさと行列式の連続性、$G(0)=I_n$ から、任意の $\epsilon>0$ に対してある $\delta>0$ があり、$|z|<\delta$ なら $|\sqrt{\det G(z)}-1|<\epsilon$ です。従って $0<s<\delta$ では全ての $|w|<1$ に対して $|sw|<\delta$ なので

$$
|q(s)-\omega_n|
\le\int_{|w|<1}|\sqrt{\det G(sw)}-1|\,dw
\le\epsilon\omega_n.
$$

これが求める極限です。
<!-- proof-end -->

半径 $s$ を $s/2$ にしたとき、体積の比 $V(s)/V(s/2)$ が $2^n$ を超えれば、体積比も減ります。さらに各段で体積の比が固定した定数 $D>2^n$ を超えるなら、体積比は一定の係数以下で減り続け、微小球の極限と矛盾します。

<a id="lem-pcp6-dyadic"></a>

<!-- formal-statement-start -->
> **補題（半径半減による尺度選択）**
>
> 連結な向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$、点 $x$、半径 $r>0$ を取る。$V(s)$ は中心 $x$ の開球体積、$q(s)=V(s)/s^n$ とする。任意の $D>2^n$ に対して、ある整数 $j\ge0$ と $s=2^{-j}r$ が存在し、

$$
V(s)\le D V(s/2),\qquad q(s)\le q(r)
$$

> が成り立つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$s_j=2^{-j}r$、$q_j=q(s_j)$ とします。もし $V(s_j)>D V(s_{j+1})$ なら

$$
q_{j+1}=\frac{2^nV(s_{j+1})}{s_j^n}
<\frac{2^n}{D}q_j.
$$

$a=2^n/D$ は $0<a<1$ を満たします。全ての $j$ でこの厳密不等式が成立すると仮定すると、帰納的に $0<q_j\le a^j q_0$ です。右辺は零へ収束します。しかし [微小球の体積比の極限](#lem-pcp6-small-ball) によれば、$s_j\downarrow0$ なので $q_j\to\omega_n>0$ です。矛盾です。

従って $V(s_j)\le D V(s_{j+1})$ となる最初の整数 $j$ が存在します。$j=0$ なら $q_j=q_0$。$j>0$ ならそれ以前の各段で $q_{k+1}<a q_k$ なので $q_j<a^j q_0\le q_0$ です。
<!-- proof-end -->

例えば $n=3,D=16$ とし、$V(r)/V(r/2)=32$ なら

$$
\frac{q(r/2)}{q(r)}=2^3\frac{V(r/2)}{V(r)}=\frac{8}{32}=\frac14.
$$

最初の比は $32>16$ なので半減します。次の比が $V(r/2)/V(r/4)=10\le16$ なら $s=r/2$ で止められ、$q(s)=q(r)/4\le q(r)$ も満たします。得たいのは最初の球と同等以下の体積比を持ち、切断関数の勾配費用を抑えられる球です。

## 3. 有限時間フローの非崩壊

半径の条件に応じた体積下界がすべての中心と時刻で共通の正定数を持つことを、局所非崩壊と呼びます。ここではまず時刻 $t$ の [スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) $R=R_{g(t)}$ の上界だけを使う形を証明します。[非正規化 Ricci フロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) は

$$
\partial_t g(t)=\frac{\partial g(t)}{\partial t}=-2\operatorname{Ric}_{g(t)}
$$

を満たす計量族です。左辺は空間点と座標を固定して時刻 $t$ で微分した計量、右辺はその時刻の Ricci 曲率です。各球とその体積は指定された時刻の計量で測ります。

<a id="thm-pcp6-noncollapse"></a>

<!-- formal-statement-start -->
> **定理（有限時間閉Ricciフローの局所非崩壊）**
>
> 連結な向き付き滑らかな閉 $n$ 次元多様体（$n\ge3$）上の滑らかな非正規化 Ricci フロー $g(t)$ が $0\le t<T<\infty$（$T>0$）で与えられているとする。有限定数 $r_0>0$ と $K\ge0$ を固定する。このとき $g(0),T,r_0,K$ にのみ依存する定数 $\kappa>0$ が存在し、任意の $x\in M$、$0\le t<T$、$0<r\le r_0$ について

$$
R_{g(t)}\le Kr^{-2}\quad\text{on }B_{g(t)}(x,r)
$$

> ならば

$$
\operatorname{Vol}_{g(t)} B_{g(t)}(x,r)\ge\kappa r^n.
$$
<!-- formal-statement-end -->

### 証明の見取り図

崩壊する球の列を仮定し、それぞれの球を半径半減で縮めます。[半径半減による尺度選択](#lem-pcp6-dyadic) で選んだ球では体積比は元の球以下であり、[局所体積比によるmuの上界](../PCP5/index.md#thm-pcp5-local-test-bound) が使えます。その mu の上界が負の無限大へ向かう一方、初期計量から来る下界は有限です。

<!-- proof-start -->
### 証明

定数が存在しないと仮定します。各整数 $i\ge1$ に対して下界候補 $1/i$ を破る球を選べます。すなわち時刻 $0\le t_i<T$、中心 $x_i\in M$、半径 $0<r_i\le r_0$ が存在します。$V_i(u)=\operatorname{Vol}_{g(t_i)}B_{g(t_i)}(x_i,u)$ と置くと、これらは

$$
R_{g(t_i)}\le K/r_i^2\quad\text{on }B_{g(t_i)}(x_i,r_i),
\qquad \frac{V_i(r_i)}{r_i^n}<1/i.
$$

を満たします。

各固定計量 $g(t_i)$ に [半径半減による尺度選択](#lem-pcp6-dyadic) を $D=2^{n+1}$ として適用します。得られた $0<s_i\le r_i$ は

$$
V_i(s_i)\le D V_i(s_i/2),\qquad
V_i(s_i)/s_i^n<1/i
$$

を満たします。球の包含と $K\ge0$ から、小球上では

$$
R_{g(t_i)}\le K/r_i^2\le K/s_i^2.
$$

ここで [局所体積比によるmuの上界](../PCP5/index.md#thm-pcp5-local-test-bound) を計量 $g(t_i)$、半径 $s_i$ に適用すると

$$
\begin{aligned}
\mu(g(t_i),s_i^2)&\le\log(V_i(s_i)/s_i^n)+C\\
&<-\log i+C,\\
C&=16D+K-\frac n2\log(4\pi)-n.
\end{aligned}
$$

一方、$t_i>0$ なら [muとnuの時間単調性](../PCP4/index.md#thm-pcp4-time-comparison) を区間 $[0,t_i]$、終端尺度 $s_i^2$ に適用できます。$t_i=0$ なら比較する二つの値は同一です。いずれの場合も

$$
\mu(g(t_i),s_i^2)\ge\mu(g(0),s_i^2+t_i).
$$

$0<s_i^2+t_i\le r_0^2+T$ なので、[初期計量の有限尺度一様下界](../PCP4/index.md#thm-pcp4-uniform-lower) を $A=r_0^2+T$ として使えます。$i$ によらない有限実数 $B$ が存在して

$$
B\le\mu(g(t_i),s_i^2)<C-\log i.
$$

$i>\exp(C-B)$ とすれば右辺は $B$ より小さくなり矛盾です。

さらに同じ評価を任意の仮定を満たす球に直接適用します。時刻 $t$ の計量と中心 $x$ で $q(u)=\operatorname{Vol}_{g(t)}B_{g(t)}(x,u)/u^n$ と置きます。[半径半減による尺度選択](#lem-pcp6-dyadic) で得た $s$ は $0<s\le r$、$q(s)\le q(r)$ を満たします。小球で曲率上界が保たれ、二半径間の体積比も $D$ 以下なので、上と同じ mu の上界・下界を適用でき、

$$
B\le \log q(s)+C\le \log q(r)+C.
$$

従って $\kappa=\exp(B-C)>0$ と取れます。必要なら $\min(\omega_n,\exp(B-C))$ に小さくしても構いません。
<!-- proof-end -->

ここで $B$ は初期計量と $r_0^2+T$ に依存し、$C$ は次元と $K$ に依存します。各時刻の Sobolev 定数を別々に選んだのではありません。特異時刻 $T$ に近付いても同じ下界が使えるのはこのためです。

## 4. 空間と時空間の曲率上界

点ごとに計量 $g$ の正規直交基底 $e_1,\ldots,e_n$ を選び、曲率テンソルの成分を $\mathrm{Rm}_{abcd}=\mathrm{Rm}(e_a,e_b,e_c,e_d)$ と書きます。各添字は $1$ から $n$ まで動きます。ノルムは

$$
|\mathrm{Rm}|=\left(\sum_{a,b,c,d=1}^{n}|\mathrm{Rm}_{abcd}|^2\right)^{1/2}
$$

とします。別の正規直交基底を $e'_a=\sum_i O_{ia}e_i$ と書くと、$O$ は直交行列です。例えば第一添字だけを変換すると、多重線形性と $\sum_a O_{ia}O_{ja}=\delta_{ij}$ により

$$
\begin{aligned}
\sum_a\left(\sum_i O_{ia}\mathrm{Rm}_{ibcd}\right)^2
&=\sum_{i,j}\mathrm{Rm}_{ibcd}\mathrm{Rm}_{jbcd}
\sum_a O_{ia}O_{ja}\\
&=\sum_i\mathrm{Rm}_{ibcd}^2.
\end{aligned}
$$

残りの三添字にも同じ恒等式を順に適用できるため、このノルムは正規直交基底の選択によらず定まります。

[Ricci 曲率・スカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) で $Y=Z=e_j$ と置くと

$$
\begin{aligned}
\operatorname{Ric}(e_j,e_j)&=\sum_{i=1}^n\mathrm{Rm}_{ijji},\\
R&=\sum_{j=1}^n\operatorname{Ric}(e_j,e_j)
=\sum_{i,j=1}^n\mathrm{Rm}_{ijji}.
\end{aligned}
$$

[Riemann 曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) により $i=j$ の項は零です。各成分の絶対値は二乗和の平方根以下なので、残る $n(n-1)$ 項について

$$
|R|\le\sum_{i\ne j}|\mathrm{Rm}_{ijji}|
\le n(n-1)|\mathrm{Rm}|.
$$

このためテンソル全体の上界はスカラー曲率の上界を与えます。

放物近傍とは、長さ尺度 $r$ と時間尺度 $r^2$ を組み合わせた時空間領域です。ここでは終端の計量で空間領域を固定した

$$
P(x,t,r)=B_{g(t)}(x,r)\times[t-r^2,t]
$$

を使います。全区間がフローの定義域に含まれるため $t\ge r^2$ とします。時間ごとの球 $B_{g(u)}(x,r)$ を使う別の規約でも、終端の球は同じです。

<a id="cor-pcp6-parabolic"></a>

<!-- formal-statement-start -->
> **系（空間曲率上界と放物近傍からの非崩壊）**
>
> 連結な向き付き滑らかな閉 $n\ge3$ 次元多様体上の滑らかな非正規化 Ricci フロー $g(t)$（$0\le t<T<\infty$、$T>0$）と有限な $r_0>0$ に対し、$g(0),T,r_0$ のみに依存する $\kappa>0$ が存在する。任意の $0<r\le r_0$ と時刻 $0\le t<T$、点 $x\in M$ について、終端球上で $|\mathrm{Rm}_{g(t)}|\le r^{-2}$ なら

$$
\operatorname{Vol}_{g(t)}B_{g(t)}(x,r)\ge\kappa r^n.
$$

> 特に $r^2\le t$ かつ固定空間領域の放物近傍 $P(x,t,r)$ 全体で $|\mathrm{Rm}_{g(u)}|\le r^{-2}$ なら同じ結論が成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

終端球でのテンソルノルム上界は縮約の評価から $R\le n(n-1)r^{-2}$ を与えます。[有限時間閉Ricciフローの局所非崩壊](#thm-pcp6-noncollapse) に $K=n(n-1)$ を代入します。放物近傍の仮定を $u=t$ に制限すれば終端球での仮定が得られます。
<!-- proof-end -->

この系は後退時間区間に曲率上界を要求する版より弱い仮定で体積下界を得ています。ただし、逆向きに終端球の曲率上界から過去の曲率上界を導く論証ではありません。

固定初期計量の条件が必要なことは、平坦トーラス $M_\ell=\mathbb R^n/(\ell\mathbb Z\times\mathbb Z^{n-1})$（$0<\ell\le1$）で確認できます。格子による平行移動が Euclid 計量を保つため、商空間の局所座標では計量は単位行列です。周期 $\ell,1,\ldots,1$ の直方体が基本領域で、向きも平行移動で保たれるので、この商は連結な向き付き滑らかな閉多様体です。局所計量の係数が一定で Euclid 空間と局所的に等長なので曲率は零です。基本領域の境界は体積零であり、体積は $\ell$ です。[Ricci 曲率・スカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) から Ricci 曲率も零となり、時間一定の計量 $g(t)=g(0)$ は [非正規化 Ricci フロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) の方程式を満たします。半径1の球の体積は全体積以下なので、$\ell\downarrow0$ とすると体積比は零へ向かいます。異なる初期計量に同じ $\kappa>0$ を強制することはできません。

## 5. 演習

<a id="ex-pcp6-a01"></a>
### PCP6-A01 微小球の比

- Level: A

三次元 Euclid 空間で $V(r)/V(r/2)$ を計算し、$D=16$ の尺度選択が最初の段で止まることを示せ。

<!-- solution-start -->
$V(r)=4\pi r^3/3$、$V(r/2)=4\pi r^3/(3\cdot8)$ なので比は8です。$8\le16$ だから最初の球が条件を満たし、$s=r$ とできます。体積比は $4\pi/3$ のままです。これは [半径半減による尺度選択](#lem-pcp6-dyadic) の停止条件の数値例であり、閉多様体についての補題を非コンパクト空間に適用したわけではありません。
<!-- solution-end -->

<a id="ex-pcp6-a02"></a>
### PCP6-A02 半減の費用

- Level: A

$n=4$、$V(r)/V(r/2)=64$ とする。$q(r/2)/q(r)$ を求めよ。

<!-- solution-start -->
$q(r/2)=16V(r/2)/r^4$、$q(r)=V(r)/r^4$ です。従って商は $16/64=1/4$ です。体積の減少率と体積比の減少率は異なります。
<!-- solution-end -->

<a id="ex-pcp6-a03"></a>
### PCP6-A03 曲率上界の継承

- Level: A

$r=2$、$s=1/2$、$K=3$ とする。大球で $R\le K/r^2$ が成立するなら小球上の $R$ の上界と $s^2R$ の上界を求めよ。

<!-- solution-start -->
小球は大球に含まれるため $R\le3/4$ がそのまま成立します。$s^2=1/4$ を掛けて $s^2R\le3/16$ です。特に $s^2R\le K$ なので [局所体積比によるmuの上界](../PCP5/index.md#thm-pcp5-local-test-bound) の曲率条件は満たします。同定理を適用するには二半径間の体積比の上界も別に確認します。
<!-- solution-end -->

<a id="ex-pcp6-a04"></a>
### PCP6-A04 終端尺度と初期尺度

- Level: A

$t=5$、$r=1/2$、$s=r/4$ とする。連結な向き付き滑らかな閉 $n\ge3$ 次元多様体上の滑らかな非正規化 Ricci フローが区間 $[0,5]$ に存在するとき、[muとnuの時間単調性](../PCP4/index.md#thm-pcp4-time-comparison) で比較すべき初期尺度を求めよ。

<!-- solution-start -->
$s=1/8$ なので終端尺度は $s^2=1/64$ です。時間区間の長さ5を足して初期尺度は $5+1/64=321/64$ です。[muとnuの時間単調性](../PCP4/index.md#thm-pcp4-time-comparison) を始点0、終点5の区間で適用すると

$$
\mu(g(5),1/64)\ge\mu(g(0),321/64).
$$
<!-- solution-end -->

<a id="ex-pcp6-b01"></a>
### PCP6-B01 停止条件の境界

- Level: B

[半径半減による尺度選択](#lem-pcp6-dyadic) の証明で $D=2^n$ とすると、なぜ極限による矛盾が自動的には得られないか。単調減少する正の数列で極限が正の例を作れ。

<!-- solution-start -->
[半径半減による尺度選択](#lem-pcp6-dyadic) で $D=2^n$ の場合は $a=2^n/D=1$ なので、停止しないことから得られるのは $q_{j+1}<q_j$ だけです。例えば $q_j=\omega_n+2^{-j}$ と置くと、$q_{j+1}=\omega_n+2^{-j}/2<q_j$ でありながら $q_j\to\omega_n>0$ です。この数列を実際の多様体の体積比と主張しているのではなく、厳密減少と正の極限は両立するという論理上の障害を示しています。
<!-- solution-end -->

<a id="ex-pcp6-b02"></a>
### PCP6-B02 一様下界の量化

- Level: B

有限時間上限 $T=10$、半径上限 $r_0=2$、$K=1$、$n=3$ とする。初期計量の有限尺度一様下界を $B=-20$ と仮定して、本講の定理で取れる $\kappa$ を計算せよ。

<!-- solution-start -->
[初期計量の有限尺度一様下界](../PCP4/index.md#thm-pcp4-uniform-lower) を使う尺度上限は $r_0^2+T=14$ です。$D=2^{3+1}=16$ とすると [局所体積比によるmuの上界](../PCP5/index.md#thm-pcp5-local-test-bound) の定数は

$$
C=16\cdot16+1-\tfrac32\log(4\pi)-3
=254-\tfrac32\log(4\pi).
$$

[有限時間閉Ricciフローの局所非崩壊](#thm-pcp6-noncollapse) の証明から

$$
\kappa=e^{B-C}=(4\pi)^{3/2}e^{-274}.
$$

これは小さいですが正で、時刻・中心・球半径には依存しません。鋭い定数を求める証明ではありません。
<!-- solution-end -->

<a id="ex-pcp6-b03"></a>
### PCP6-B03 放物近傍の時刻

- Level: B

連結な向き付き滑らかな閉 $n\ge3$ 次元多様体上の非正規化 Ricci フローの時間区間を $[0,4)$ とする。$t=1/4$、$r=1$ とする。放物近傍版の仮定は設定可能か。終端球でテンソルノルムが1以下なら何が言えるか。

<!-- solution-start -->
$t-r^2=1/4-1=-3/4<0$ なので所定の放物近傍は定義域外へ出ます。一方、終端球では $|\mathrm{Rm}|\le1=r^{-2}$ です。$r_0\ge1$ を取って [空間曲率上界と放物近傍からの非崩壊](#cor-pcp6-parabolic) の空間版を適用できます。$T=4$ とすれば $\operatorname{Vol}_{g(t)} B_{g(t)}(x,1)\ge\kappa$ です。過去の曲率制御はこの結論に不要です。
<!-- solution-end -->

<a id="ex-pcp6-c01"></a>
### PCP6-C01 崩壊列を排除する

- Level: C

連結な向き付き滑らかな閉多様体上の $n\ge3$ 次元滑らかな非正規化 Ricci フロー $0\le t<T<\infty$ を固定する。有限定数 $K\ge0$、$r_0>0$ を固定し、各正整数 $i$ に対して $0\le t_i<T$、$x_i\in M$、$0<r_i\le r_0$ があり、球 $B_{g(t_i)}(x_i,r_i)$ 上で $R\le K/r_i^2$、体積比が $e^{-i}$ 以下と仮定する。$D=3\cdot2^n$ を使って矛盾を導け。半減の回数が $i$ とともに増えても問題ない理由も述べよ。

<!-- solution-start -->
[半径半減による尺度選択](#lem-pcp6-dyadic) の縮小係数は $2^n/D=1/3$ です。$V_i(u)=\operatorname{Vol}_{g(t_i)}B_{g(t_i)}(x_i,u)$、$q_i(u)=V_i(u)/u^n$ と置きます。各 $i$ について有限回で止まる半径 $s_i$ が得られ、

$$
0<s_i\le r_i,\qquad
q_i(s_i)\le q_i(r_i)\le e^{-i},\qquad
V_i(s_i)/V_i(s_i/2)\le D
$$

です。小球の包含と $K\ge0$ から $R\le K/r_i^2\le K/s_i^2$ です。

[局所体積比によるmuの上界](../PCP5/index.md#thm-pcp5-local-test-bound) に半径 $s_i$ を入れると

$$
\mu(g(t_i),s_i^2)\le-i+16D+K-\frac n2\log(4\pi)-n.
$$

一方、[muとnuの時間単調性](../PCP4/index.md#thm-pcp4-time-comparison) を区間 $[0,t_i]$ に適用します（$t_i=0$ のときは比較が等号）。$0<s_i^2+t_i\le r_0^2+T$ なので、[初期計量の有限尺度一様下界](../PCP4/index.md#thm-pcp4-uniform-lower) を $A=r_0^2+T$ として使うと、$i$ によらない有限実数 $B$ が得られ

$$
\mu(g(t_i),s_i^2)\ge\mu(g(0),s_i^2+t_i)\ge B
$$

です。従って $i\le16D+K-(n/2)\log(4\pi)-n-B$ が全ての正整数で必要になり、矛盾です。半減の回数が増えて $s_i$ が極端に小さくなっても、初期計量の下界は尺度の正の下端を必要としません。これが各球ごとの尺度選択と一様な非崩壊を接続する点です。
<!-- solution-end -->

## 6. 次講への接続

有限時間の閉 Ricci フローで曲率を制御できる球は、その尺度の $n$ 乗に比例する体積下界を持ちます。後の特異点拡大では、拡大した球の体積が零に潰れないための入力になります。次講は後退時間の曲線に沿った長さの汎関数へ進みます。ここまでの証明は滑らかなフローに対するもので、手術で時空間が切断される場合の非崩壊には別の論証が必要です。

参考：Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), §4.1（エントロピーによる非崩壊）。
