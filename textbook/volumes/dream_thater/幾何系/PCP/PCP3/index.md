# PCP3 Wエントロピー・規格化・単調性の全計算

## 1. 縮小する幾何を測る

前講の [F汎関数](../PCP2/index.md#def-pcp2-f-functional) は曲率と密度の勾配の二乗を積分する量でした。しかし球面が縮むと曲率は半径の二乗の逆数に比例して大きくなり、F 自体の値は尺度に依存します。時間と長さの二乗を対応させ、縮小する解を一定の尺度で比較できる量を作りましょう。

$M$ は向きを定めた滑らかな閉 $n$ 次元多様体（$n\ge2$）とします。閉とはコンパクトかつ境界がないことです。[Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) $g$ に対し、$dV_g$ は [体積形式](../../GEO/GEO12/index.md#def-geo12-volume) による体積要素、$\operatorname{Ric}$ と $R$ は [Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) です。

$\nabla f$ は [計量勾配](../../GEO/GEO12/index.md#def-geo12-gradient) です。[Laplace–Beltrami 作用素](../../GEO/GEO12/index.md#def-geo12-div-laplacian) は $\Delta f=\operatorname{div}_g(\nabla f)$ とし、Euclid 空間で $\sum_i\partial_i^2 f$ となる符号を採用します。$\partial_i=\partial/\partial x^i$ は局所座標の偏微分です。上下に反復する添字は $1,\ldots,n$ について和を取ります。

$\nabla^2 f$ は [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) による関数 $f$ の Hessian です。これは $df$ の [共変微分](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative) で、$\Gamma^k_{ij}$ は接続係数、$g^{ij}$ は計量行列 $(g_{ij})$ の逆行列成分です。座標成分は

$$
f_{ij}=\partial_i\partial_j f-\Gamma^k_{ij}\partial_k f
$$

です。内積・ノルムは現在の計量を用います。例えば $\Delta f=g^{ij}f_{ij}$ です。2共変テンソル $D$ のトレースは $\operatorname{tr}_g D=g^{ij}D_{ij}$、ノルムの二乗は $|D|^2=g^{ia}g^{jb}D_{ij}D_{ab}$ です。正規直交基底では $g_{ij}=g^{ij}=\delta_{ij}$（$i=j$ なら1、他は0）なので、ノルムの二乗は $\sum_{i,j}D_{ij}^2$ です。

正の時間尺度 $\tau$ と滑らかな実関数 $f$ を使い、[Perelmanの対数密度](../PCP1/index.md#def-pcp1-log-density) の表示に従って

$$
u=(4\pi\tau)^{-n/2}e^{-f},\qquad dm=u\,dV_g
$$

と置きます。総量を1とします。$\tau$ を曲率や勾配の二乗に掛けて尺度を打ち消し、さらに $f$ の平均を加えると、密度の広がりも測れます。この組合せを次の定義で一つの汎関数として扱います。定数 $-n$ は後で平坦空間の Gaussian の値が零になるように選ばれています。

<a id="def-pcp3-w-entropy"></a>

<!-- formal-statement-start -->
> **定義（PerelmanのWエントロピー）**
>
> 向きを定めた滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$、滑らかな実関数 $f$、正数 $\tau$ が与えられ、次の規格化を満たすとする。

$$
\int_M (4\pi\tau)^{-n/2}e^{-f}dV_g=1.
$$

> このとき PerelmanのWエントロピーを

$$
\mathcal W(g,f,\tau)
=\int_M [\tau(R+|\nabla f|^2)+f-n]
(4\pi\tau)^{-n/2}e^{-f}dV_g
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp3-w-entropy -->
**定義の確認**：標準平坦トーラス $(\mathbb R/2\pi\mathbb Z)^n$ に標準向きと計量を入れます。[共役熱方程式の定義例](../PCP1/index.md#def-pcp1-conjugate-heat) と同じ閉多様体で、局所 Euclid 座標で $g_{ij}=\delta_{ij}$ なので非零接ベクトル $v$ に対し $g(v,v)=\sum_i(v^i)^2>0$ です。座標間の平行移動で計量は整合します。[接続係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) で計量微分が零なので接続係数も零となり、[曲率の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) から曲率は零です。[体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) では体積密度が1となるので、基本領域の体積は $V=(2\pi)^n$ です。

任意の $\tau>0$ に対して空間定数

$$
f=\log V-\frac n2\log(4\pi\tau)
$$

を取ります。これは滑らかであり、$e^{-f}=V^{-1}(4\pi\tau)^{n/2}$ なので $u=V^{-1}>0$ かつ $\int_M dm=V^{-1}V=1$。勾配が零なので定義の積分は

$$
\mathcal W=\log V-\frac n2\log(4\pi\tau)-n
$$

です。積分の台、正の尺度、規格化のすべてを満たします。
<!-- definition-example-end -->

規格化を忘れると、$f$ に定数を足すだけで重みの総量も変わります。任意の滑らかな $\psi$ から規格化された $f$ を作るには

$$
c=\log\left((4\pi\tau)^{-n/2}\int_M e^{-\psi}dV_g\right),
\qquad f=\psi+c
$$

とすればよいです。積分はコンパクト性と正値性から有限かつ正であり、$e^{-c}$ を掛けることで総量が1となります。

## 2. 時間発展と重み付き微分

滑らかな [非正規化 Ricci フロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) $g(t)$（$\partial_t g=-2\operatorname{Ric}$）を開時間区間 $I\subset(-\infty,T)$ 上で考えます。$T$ は固定実数で、$\tau=T-t>0$、$\tau'=-1$ です。$T$ で計量が存在する必要はありません。

プライムは時間だけの関数の全微分 $d/dt$ を表し、$\tau'=d\tau/dt=-1$ です。空間にも依存する関数では $f_t=\partial_t f$、$u_t=\partial_t u$ と書き、空間点を固定して微分します。一方、積分後の $\mathcal W(t)=\mathcal W(g(t),f(t),\tau(t))$ のプライムは全体の時間微分です。空間微分 $\nabla,\Delta$ では時間を固定し、その時刻の計量を用います。

正値の滑らかな実関数 $u$ が [共役熱方程式](../PCP1/index.md#def-pcp1-conjugate-heat) $\partial_t u=-\Delta u+Ru$ を満たし、ある時刻に総量1とします。[積分恒等式と質量保存](../PCP1/index.md#thm-pcp1-duality) から全区間で総量1です（開区間の場合は任意のコンパクトな部分区間に適用します）。

[対数密度の発展式](../PCP1/index.md#thm-pcp1-log-evolution) により

$$
f_t=-\Delta f+|\nabla f|^2-R+\frac n{2\tau}.
$$

実際、$u>0$ により対数微分ができ、

$$
\partial_t\log u=-\frac n2\frac{\tau'}{\tau}-f_t
=\frac n{2\tau}-f_t.
$$

空間では $\tau$ が定数なので $\nabla u=-u\nabla f$ です。発散の積の微分から

$$
\Delta u=-\langle\nabla u,\nabla f\rangle-u\Delta f
=u(|\nabla f|^2-\Delta f).
$$

共役熱方程式を $u$ で割って代入し、$f_t$ について解くと上式になります。

任意の滑らかな時間依存関数 $w$ に対して $Lw=\partial_t w-\Delta w$ と略記すると、[積分恒等式](../PCP1/index.md#thm-pcp1-duality) は

$$
\frac{d}{dt}\int_M w\,dm=\int_M Lw\,dm
$$

です。また固定時刻で [Riemann多様体の発散定理](../../GA/GA1/index.md#thm-ga1-divergence) を $u\nabla w$ に適用すると、境界がないことと $\nabla u=-u\nabla f$ から

$$
0=\int_M\operatorname{div}(u\nabla w)dV_g
=\int_M(\Delta w-\langle\nabla f,\nabla w\rangle)dm.
$$

従って重み付き積分では Laplacian を単に消すのではなく、

$$
\int_M\Delta w\,dm=\int_M\langle\nabla f,\nabla w\rangle dm
$$

とします。この置換が後の相殺に必要です。

## 3. Bochner の計算と二階微分の発展

W の積分内の勾配の二乗を時間微分すると三階微分が出ます。これを Hessian の二乗へ変えるには、空間微分の順を交換する必要があります。まず固定時刻の一点で正規直交基底を取り、共変微分の成分をその基底で評価します（二階共変微分には第一微分の方向添字への接続も含めます）。この基底で繰り返す添字は $1,\ldots,n$ について和を取るとします。$f_j=\nabla_j f$、$f_{ij}=\nabla_i f_j$ とします。

[共変テンソルの曲率交換公式](../../RFL/RFL3/index.md#prop-rfl3-covariant-commutator) を1形式 $df$ に適用します。Hessian の対称性、同講の曲率作用素を $\mathcal R$ と書いたときの成分 $P_{ijba}=g(\mathcal R(e_i,e_j)e_a,e_b)$ を用いると

$$
\begin{aligned}
\nabla_i\nabla_i f_j
&=\nabla_i\nabla_j f_i\\
&=\nabla_j\nabla_i f_i-P_{ijbi}f_b\\
&=\nabla_j\Delta f+\operatorname{Ric}_{jb}f_b .
\end{aligned}
$$

最後は [Ricci 曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) と [曲率の対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) によります。

$$
\sum_i P_{ijbi}
=\sum_i g(\mathcal R(e_i,e_j)e_i,e_b)
=-\sum_i g(\mathcal R(e_i,e_j)e_b,e_i)
=-\operatorname{Ric}_{jb}.
$$

添字付きの $P_{ijbi}$ は曲率成分であり、後で導入する添字なしの補助関数 $P$ とは区別します。計量両立性によってノルムを微分すると、$\nabla_i|\nabla f|^2=2f_j f_{ij}$ であり、さらに縮約した微分は

$$
\begin{aligned}
\frac12\Delta|\nabla f|^2
&=f_{ij}f_{ij}+f_j\nabla_i\nabla_i f_j\\
&=|\nabla^2 f|^2+\langle\nabla f,\nabla\Delta f\rangle
+\operatorname{Ric}(\nabla f,\nabla f).
\end{aligned}
$$

これがここで必要な Bochner の公式です。Ricci 項の符号は正です。

次に時間微分は固定座標で行います。[Ricci フローにおける変分公式](../../RFL/RFL2/index.md#cor-rfl2-flow-variations) から $\partial_t g^{ij}=2\operatorname{Ric}^{ij}$。固定座標で $|\nabla f|^2=g^{ij}\partial_i f\,\partial_j f$ と書き、積の微分と滑らかさによる $\partial_t\partial_i f=\partial_i f_t$ を用いると

$$
\partial_t|\nabla f|^2
=2\operatorname{Ric}(\nabla f,\nabla f)
+2\langle\nabla f,\nabla f_t\rangle.
$$

上の Bochner の式を2倍して引けば、Ricci 項が相殺し

$$
L|\nabla f|^2=2\langle\nabla f,\nabla Lf\rangle-2|\nabla^2 f|^2
$$

を得ます。

Laplacian の時間微分では接続も変化します。$B^k_{ij}=\partial_t\Gamma^k_{ij}$ とすると、同じ [変分公式](../../RFL/RFL2/index.md#cor-rfl2-flow-variations) により

$$
B^k_{ij}=-g^{ka}(\nabla_i\operatorname{Ric}_{ja}
+\nabla_j\operatorname{Ric}_{ia}-\nabla_a\operatorname{Ric}_{ij}).
$$

[Ricci フローで用いる Bianchi 恒等式の縮約](../../RFL/RFL3/index.md#prop-rfl3-contracted-bianchi) により $2\nabla^i\operatorname{Ric}_{ia}=\nabla_aR$ です。計量両立性で縮約すると

$$
g^{ij}B^k_{ij}=-g^{ka}(2\nabla^i\operatorname{Ric}_{ia}-\nabla_a R)=0.
$$

$\Delta f=g^{ij}f_{ij}$ に積の微分を適用すると

$$
\begin{aligned}
\partial_t\Delta f
&=2\operatorname{Ric}^{ij}f_{ij}
+g^{ij}(\partial_i\partial_j f_t-\Gamma^k_{ij}\partial_k f_t-B^k_{ij}f_k)\\
&=2\langle\operatorname{Ric},\nabla^2 f\rangle+\Delta f_t .
\end{aligned}
$$

従って $L\Delta f=\Delta Lf+2\langle\operatorname{Ric},\nabla^2 f\rangle$ です。

ここで積分内の勾配二乗を二階微分に置き換えるために

$$
P=2\Delta f-|\nabla f|^2+R,\qquad
A=\operatorname{Ric}+\nabla^2 f
$$

と書きます。$P$ は関数、$A$ は対称2共変テンソルです。先の重み付き部分積分を $w=f$ に適用すると

$$
\int_M P\,dm
=\int_M(R+\Delta f)dm
=\int_M\operatorname{tr}_g A\,dm .
$$

しかもこの積分は $\int_M(R+|\nabla f|^2)dm$ にも等しいため、W に含まれる曲率・勾配の項を $P$ に置き換えられます。

<a id="prop-pcp3-p-evolution"></a>

<!-- formal-statement-start -->
> **命題（Wの補助関数の発展式）**
>
> 向きを定めた滑らかな閉 $n$ 次元多様体（$n\ge2$）上の滑らかな非正規化 Ricci フロー $g(t)$ と正の滑らかな共役熱方程式の解 $u$ を考える。時間区間は開区間 $I\subset(-\infty,T)$ とし、$T$ は固定実数とする。
>
> $\tau=T-t$ とし、次の式で $f$ を定める。

$$
u=(4\pi\tau)^{-n/2}e^{-f}.
$$

> $\Delta$ は現在の計量の Laplace–Beltrami作用素、$L=\partial_t-\Delta$ とする。関数 $P$ とテンソル $A$ を

$$
P=2\Delta f-|\nabla f|^2+R,\qquad A=\operatorname{Ric}+\nabla^2 f
$$

> と置くと、

$$
LP=-2\Delta P+2\langle\nabla f,\nabla P\rangle+2|A|^2
$$

> が成り立つ。
<!-- formal-statement-end -->

二階微分の発展式と Bochner の計算を組み合わせると、Ricci と Hessian の交差項がちょうど平方の係数になります。

<!-- proof-start -->
### 証明

第2節の $f_t$ から $Lf=-P+n/(2\tau)$ です。従って空間微分について $\Delta Lf=-\Delta P$、$\nabla Lf=-\nabla P$。

第3節で導いた二つの発展式と [非正規化 Ricci フローのスカラー曲率発展式](../../RFL/RFL3/index.md#thm-rfl3-scalar-evolution) の $LR=2|\operatorname{Ric}|^2$ を代入します。

$$
\begin{aligned}
LP&=2L\Delta f-L|\nabla f|^2+LR\\
&=-2\Delta P+4\langle\operatorname{Ric},\nabla^2 f\rangle\\
&\quad+2\langle\nabla f,\nabla P\rangle+2|\nabla^2 f|^2
+2|\operatorname{Ric}|^2.
\end{aligned}
$$

正規直交基底で $|A|^2=\sum_{ij}(\operatorname{Ric}_{ij}+f_{ij})^2$ を展開すれば、最後の三種類のテンソル項の和が $2|A|^2$ です。
<!-- proof-end -->

## 4. W の単調性

W の時間微分では、$P$ の積分の発展に加えて、時間尺度そのものの微分 $-1$ が現れます。この二種類の寄与を組み合わせると、曲率と Hessian の和が $g/(2\tau)$ に近づくほど増加率が小さくなるという公式が得られます。

<a id="thm-pcp3-w-monotonicity"></a>

<!-- formal-statement-start -->
> **定理（Wエントロピーの単調性公式）**
>
> 向きを定めた滑らかな閉 $n$ 次元多様体（$n\ge2$）上に滑らかな非正規化 Ricci フロー $g(t)$ と正の滑らかな共役熱方程式の解 $u$ が開区間 $I\subset(-\infty,T)$ 上で与えられているとする。
>
> $\tau=T-t$ とし、対数密度と規格化条件を

$$
u=(4\pi\tau)^{-n/2}e^{-f},\qquad \int_M u\,dV_{g(t)}=1
$$

> とする。このとき

$$
\frac{d}{dt}\mathcal W(g(t),f(t),\tau(t))
=2\tau\int_M\left|\operatorname{Ric}+\nabla^2 f-\frac{g}{2\tau}\right|^2u\,dV_{g(t)}
\ge0.
$$

> ある時刻で導関数が零であることは、その時刻の全点で次の式を満たすことと同値である。

$$
\operatorname{Ric}+\nabla^2 f=\frac{g}{2\tau}.
$$
<!-- formal-statement-end -->

核心は、重み付き発散の積分が零になることと、$|g|^2=n$ による平方完成です。

<!-- proof-start -->
### 証明

第2節の重み付き部分積分（$w=f$）によって、[PerelmanのWエントロピー](#def-pcp3-w-entropy) を

$$
\mathcal W=\int_M(\tau P+f-n)dm
$$

と書けます。[共役熱方程式の積分恒等式](../PCP1/index.md#thm-pcp1-duality) を試験関数 $\tau P+f-n$ に適用します。$\tau$ は空間定数で $\tau'=-1$ なので

$$
\mathcal W'=\int_M(-P+\tau LP+Lf)dm.
$$

[補助関数の発展式](#prop-pcp3-p-evolution) と $Lf=-P+n/(2\tau)$ から

$$
\begin{aligned}
\mathcal W'=\int_M\big[
&-2P+\frac n{2\tau}+2\tau |A|^2\\
&-2\tau\Delta P+2\tau\langle\nabla f,\nabla P\rangle
\big]dm .
\end{aligned}
$$

第2節の部分積分に $w=P$ を入れると最終行の積分は零です。さらに $\int_M Pdm=\int_M\operatorname{tr}_g A\,dm$ であるため

$$
\mathcal W'=\int_M\left(
2\tau|A|^2-2\operatorname{tr}_g A+\frac n{2\tau}
\right)dm .
$$

一点で正規直交基底を選ぶと $g_{ij}=\delta_{ij}$、$\langle A,g\rangle=\sum_i A_{ii}=\operatorname{tr}_g A$、$|g|^2=n$ です。従って

$$
\begin{aligned}
2\tau|A-g/(2\tau)|^2
&=2\tau|A|^2-2\langle A,g\rangle
+\frac{|g|^2}{2\tau}\\
&=2\tau|A|^2-2\operatorname{tr}_g A+\frac n{2\tau}.
\end{aligned}
$$

積分に戻して公式を得ます。$\tau>0$、$u>0$ であり、平方は連続な非負関数なので、もし一点で正ならその近傍で正の積分を持ちます。従って導関数が零なら全点で平方が零です。逆も公式から従います。
<!-- proof-end -->

等号のテンソル方程式は [勾配 Ricci soliton](../../RFL/RFL15/index.md#def-rfl15-gradient-soliton) の定数 $\lambda=1/(2\tau)>0$ の場合、すなわち縮小型に一致します。一時刻の等号はその時刻の方程式を与えます。区間上で W が一定なら各時刻でこの方程式が成り立ちます。点ごとのトレースだけではテンソル方程式は判定できません。

### 4.1 F の単調性を使った別計算

$F_*=\int_M(R+|\nabla f|^2)dm$ と書きます。$f_*=-\log u=f+(n/2)\log(4\pi\tau)$ は空間定数だけずれるので勾配・Hessian は一致します。

[F汎関数の単調性公式](../PCP2/index.md#thm-pcp2-monotonicity) を $f_*$ に適用すると $F_*'=2\int_M|A|^2dm$ です。

$E=\int_M fdm$ と置くと、[積分恒等式](../PCP1/index.md#thm-pcp1-duality) と $Lf=-P+n/(2\tau)$ により

$$
E'=-F_*+\frac n{2\tau}.
$$

規格化から $\mathcal W=\tau F_*+E-n$。従って

$$
\mathcal W'=-F_*+2\tau\int_M|A|^2dm-F_*+\frac n{2\tau}.
$$

$F_*=\int_M\operatorname{tr}_g A\,dm$ を使えば第4節と一致します。F の単調性だけでは W の単調性は直ちには言えず、$E'$ と $\tau'=-1$ が不可欠です。

## 5. 二つの縮小モデル

### 5.1 丸球面

単位球面の体積を $\omega_n$ とします。[Einstein 計量からの定数倍解](../../RFL/RFL1/index.md#prop-rfl1-einstein-flow) により、$b(t)=b_0-2(n-1)t>0$、$g(t)=b(t)g_{\rm unit}$ はフローです。

[PCP1の質量保存と球面の計算](../PCP1/index.md#thm-pcp1-duality) で扱った球面です。

[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から $R=n(n-1)/b$、体積は $V=\omega_n b^{n/2}$ です。$u=1/V$ は空間定数なので $\Delta u=0$。$u_t/u=-V'/V=-nb'/(2b)=R$ となり、共役熱方程式と総量1を満たします。

$f=\log V-(n/2)\log(4\pi\tau)$ は空間定数。$b'=-2(n-1)$、$\tau'=-1$ を使うと

$$
\mathcal W=\frac{n(n-1)\tau}{b}+\log\omega_n
+\frac n2\log\frac b{4\pi\tau}-n .
$$

$\tau=b/(2(n-1))$ の場合には両者の時間微分が一致して比が一定となり、

$$
\mathcal W=\log\omega_n+\frac n2\log\frac{n-1}{2\pi}-\frac n2
$$

です。Ricci は $(n-1)g/b=g/(2\tau)$、Hessian は零なので等号です。

### 5.2 Euclid 空間の Gaussian

ここだけ閉多様体という仮定を外し、$\mathbb R^n$ の標準計量を固定します。[PCP1 の対数密度の発展式](../PCP1/index.md#thm-pcp1-log-evolution) の直後の Gaussian と同じ

$$
u=(4\pi\tau)^{-n/2}e^{-|x|^2/(4\tau)},\qquad
f=\frac{|x|^2}{4\tau}
$$

を考えます。一次元 Gaussian 積分は $\sqrt{4\pi\tau}$、積の積分により $\int u\,dx=1$ です。一次元で $\partial_x(x e^{-x^2/(4\tau)})=(1-x^2/(2\tau))e^{-x^2/(4\tau)}$ を積分すると両端の値が零なので各座標の二乗平均は $2\tau$ です。従って $\int |x|^2u\,dx=2n\tau$。

$R=0$、$\nabla f=x/(2\tau)$、$\nabla^2 f=g/(2\tau)$ であり、

$$
\int_{\mathbb R^n}(\tau|\nabla f|^2+f-n)u\,dx
=\frac{2n\tau}{2\tau}-n=0.
$$

これは有限な積分の直接計算であって、一般の非コンパクト解に閉多様体の定理を適用したわけではありません。一般には無限遠の境界項・積分可能性を別に確認する必要があります。

## 6. 演習

<a id="ex-pcp3-a01"></a>
### PCP3-A01 規格化の定数

- Level: A

体積 $V>0$ の滑らかな閉 Riemann 多様体で $f$ を空間定数とする。$\tau>0$ のとき総量1を満たす $f$ を求めよ。

<!-- solution-start -->
[PerelmanのWエントロピー](#def-pcp3-w-entropy) の規格化は $(4\pi\tau)^{-n/2}e^{-f}V=1$。両辺の対数を取ると $-(n/2)\log(4\pi\tau)-f+\log V=0$、従って $f=\log V-(n/2)\log(4\pi\tau)$。$V,\tau$ が正なので実数として一意です。
<!-- solution-end -->

<a id="ex-pcp3-a02"></a>
### PCP3-A02 後退時間の符号

- Level: A

$u=(4\pi\tau)^{-n/2}e^{-f}$、$\tau=T-t>0$ とする。$u$ が共役熱方程式を満たすとき $Lf$ を求めよ。

<!-- solution-start -->
$\partial_t\log u=-(n/2)\tau'/\tau-f_t=n/(2\tau)-f_t$。空間微分では $\nabla u=-u\nabla f$ なので $\Delta u=-\langle\nabla u,\nabla f\rangle-u\Delta f=u(|\nabla f|^2-\Delta f)$。[共役熱方程式](../PCP1/index.md#def-pcp1-conjugate-heat) に代入すると $n/(2\tau)-f_t=\Delta f-|\nabla f|^2+R$。移項しさらに $\Delta f$ を引けば $Lf=-2\Delta f+|\nabla f|^2-R+n/(2\tau)=-P+n/(2\tau)$。
<!-- solution-end -->

<a id="ex-pcp3-a03"></a>
### PCP3-A03 平方完成

- Level: A

3次元の正規直交基底で $A=\operatorname{diag}(1,2,3)$、$\tau=1/2$ とする。$2\tau|A-g/(2\tau)|^2$ と展開式をそれぞれ計算せよ。

<!-- solution-start -->
この基底で $g=I_3$。$g/(2\tau)=I_3$ なので差の対角成分は $0,1,2$、二乗和は $0+1+4=5$。一方 $|A|^2=1+4+9=14$、$\operatorname{tr} A=6$、$|g|^2=3$ です。展開式は $2\tau|A|^2-2\operatorname{tr} A+n/(2\tau)=14-12+3=5$ となります。
<!-- solution-end -->

<a id="ex-pcp3-a04"></a>
### PCP3-A04 平坦トーラスの単調性

- Level: A

体積 $V$ の標準平坦トーラスの固定計量、一様密度 $u=1/V$、$\tau=T-t>0$ について W とその導関数を計算せよ。

<!-- solution-start -->
$R=\Delta u=u_t=0$ なので共役熱方程式を満たします。[A01](#ex-pcp3-a01) の $f$ は空間定数で、W は $\log V-(n/2)\log(4\pi\tau)-n$。

微分すると $\mathcal W'=n/(2\tau)>0$。[単調性公式](#thm-pcp3-w-monotonicity) の右辺は $2\tau |g/(2\tau)|^2=n/(2\tau)$ で一致します。固定計量であっても $\tau$ が変わるため W は一定ではありません。
<!-- solution-end -->

<a id="ex-pcp3-b01"></a>
### PCP3-B01 球面の尺度がずれた場合

- Level: B

第5節の丸球面で $b>0,\tau>0$ とし、必ずしも $b=2(n-1)\tau$ とは仮定しない。W の直接微分から平方完成せよ。

<!-- solution-start -->
$c=n-1$ と略記します。$b'=-2c,\tau'=-1$ より、曲率項の微分は $nc(-1/b+2c\tau/b^2)$。対数項の微分は $(n/2)(-2c/b+1/\tau)$。和は

$$
\mathcal W'=n\left(\frac{2c^2\tau}{b^2}-\frac{2c}{b}+\frac1{2\tau}\right)
=2n\tau\left(\frac c b-\frac1{2\tau}\right)^2.
$$

第5節と同じ正の規格化密度では Hessian は零で、Ricci の正規直交成分は $(c/b)\delta_{ij}$。従って [単調性公式](#thm-pcp3-w-monotonicity) の積分もこの値です。等号は $b=2c\tau$ に限ります。
<!-- solution-end -->

<a id="ex-pcp3-b02"></a>
### PCP3-B02 規格化を保つ尺度変換

- Level: B

滑らかな閉 Riemann 多様体で $(g,f,\tau)$ が規格化されている。$a>0$ に対して $(ag,f,a\tau)$ の規格化と W の値を調べよ。

<!-- solution-start -->
[体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) では局所計量行列 $G=(g_{ij})$ に対して体積密度が $\sqrt{\det G}$ です。$ag$ の行列は $aG$ で、各列から $a$ をくくると $\det(aG)=a^n\det G$。$a>0$ なので

$$
dV_{ag}=a^{n/2}dV_g,\qquad
(4\pi a\tau)^{-n/2}e^{-f}=a^{-n/2}u.
$$

従って重み付き測度 $dm$ は不変、総量1です。

空間定数倍では [Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) の逆計量の $a^{-1}$ と計量微分の $a$ が相殺し、接続は不変です。[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) も不変で、[Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) は $X\mapsto\mathcal R(X,Y)Z$ のトレースなので2共変 Ricci も不変です。

スカラー曲率と勾配二乗は逆計量で縮約するため、それぞれ

$$
R_{ag}=a^{-1}R_g,\qquad
|\nabla f|_{ag}^2=(ag)^{ij}f_if_j=a^{-1}|\nabla f|_g^2
$$

です。従って [PerelmanのWエントロピー](#def-pcp3-w-entropy) の括弧内は

$$
a\tau(a^{-1}R+a^{-1}|\nabla f|^2)+f-n
=\tau(R+|\nabla f|^2)+f-n.
$$

重みも不変なので W の値は同じです。
<!-- solution-end -->

<a id="ex-pcp3-b03"></a>
### PCP3-B03 トレースとテンソルの違い

- Level: B

2次元の一点で $g=I_2$、$\tau=1$、$A=\operatorname{diag}(0,1)$ とする。トレース条件 $\operatorname{tr}_g A=n/(2\tau)$ と単調性公式の被積分平方を比較せよ。

<!-- solution-start -->
トレースは1で、右辺 $2/(2\cdot1)=1$ と一致します。しかし $A-g/(2\tau)=\operatorname{diag}(-1/2,1/2)$。ノルムの二乗は $1/4+1/4=1/2$ なので $2\tau$ を掛けると1です。

これはテンソルの代数的な反例であり、特定のフローの存在を主張してはいません。[単調性公式](#thm-pcp3-w-monotonicity) の等号判定には全成分が零になることが必要で、トレースだけでは不足します。
<!-- solution-end -->

<a id="ex-pcp3-b04"></a>
### PCP3-B04 重み付き発散の相殺

- Level: B

滑らかな閉多様体上の非正規化 Ricci フローと総量1の正の共役熱方程式の解を考える。第3節の $P$ に対して $\frac d{dt}\int_M Pdm$ を計算し、F の単調性と照合せよ。

<!-- solution-start -->
滑らかな閉多様体、正の共役熱密度という仮定の下で [積分恒等式](../PCP1/index.md#thm-pcp1-duality) と [補助関数の発展式](#prop-pcp3-p-evolution) を使うと

$$
\frac d{dt}\int_M Pdm
=\int_M(-2\Delta P+2\langle\nabla f,\nabla P\rangle+2|A|^2)dm.
$$

第2節で $w=P$ とした部分積分より第一項と第二項の積分が相殺し、$2\int_M|A|^2dm$ です。$w=f$ とした部分積分により $\int Pdm=\int(R+|\nabla f|^2)dm$。

$f_*=-\log u=f+(n/2)\log(4\pi\tau)$ と空間定数だけ異なるため、[F汎関数の単調性公式](../PCP2/index.md#thm-pcp2-monotonicity) の右辺と一致します。
<!-- solution-end -->

<a id="ex-pcp3-c01"></a>
### PCP3-C01 異なる二つの縮小速度

- Level: C

$k,\ell\ge2$ とし、$S^k\times S^\ell$ に $g(t)=b(t)g_{\rm unit,k}\oplus d(t)g_{\rm unit,\ell}$ を入れる。$b=b_0-2(k-1)t>0$、$d=d_0-2(\ell-1)t>0$、$\tau=T-t>0$ とする。一様密度を用いて規格化し、W の導関数を直接計算して単調性公式と照合せよ。等号条件も求めよ。

<!-- solution-start -->
[直積 Ricci フロー](../../RFL/RFL1/index.md#prop-rfl1-product-flow) により各因子の方程式を満たすので全体もフローです。$n=k+\ell$、$p=k-1,q=\ell-1$、単位球面体積を $\omega_k,\omega_\ell$ とします。

各球面の座標を並べると直積計量行列はブロック対角になります。その行列式は両因子の行列式の積なので、[体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) と [B02](#ex-pcp3-b02) の尺度計算により

$$
V=\omega_k\omega_\ell b^{k/2}d^{\ell/2}.
$$

[Ricci フローの直積解](../../RFL/RFL1/index.md#prop-rfl1-product-flow) の証明で確認したとおり、Ricci は因子ごとの直和です。

[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) により、正規直交基底での Ricci の対角値は $p/b$ が $k$ 個、$q/d$ が $\ell$ 個です。トレースは $R=kp/b+\ell q/d$ です。

$u=1/V$ は正で空間定数、総量1。対数微分すると

$$
\frac{u_t}{u}=-\frac{k b'}{2b}-\frac{\ell d'}{2d}
=\frac{kp}b+\frac{\ell q}d=R .
$$

$\Delta u=0$ なので共役熱方程式を満たします。$f=\log V-(n/2)\log(4\pi\tau)$、$\nabla f=0$ です。[PerelmanのWエントロピー](#def-pcp3-w-entropy) より

$$
\mathcal W=\tau(kp/b+\ell q/d)+\log V-\frac n2\log(4\pi\tau)-n .
$$

微分には $b'=-2p,d'=-2q,\tau'=-1$ を使います。

$$
\begin{aligned}
\mathcal W'={}&-kp/b-\ell q/d
+2\tau(kp^2/b^2+\ell q^2/d^2)\\
&-kp/b-\ell q/d+n/(2\tau).
\end{aligned}
$$

$n=k+\ell$ として定数項を二つに分け、各因子で平方完成すると

$$
\mathcal W'=2\tau\left[
k\left(\frac p b-\frac1{2\tau}\right)^2+
\ell\left(\frac q d-\frac1{2\tau}\right)^2\right].
$$

直積の正規直交基底では Ricci の対角値は $p/b$ が $k$ 個、$q/d$ が $\ell$ 個で、混合成分は零です。Hessian は零で重みの積分は1なので [単調性公式](#thm-pcp3-w-monotonicity) と一致します。

二つの二乗の係数は正なので等号は $b=2p\tau$ かつ $d=2q\tau$ と同値です。初期値を代入すると

$$
b_0=2pT,\qquad d_0=2qT.
$$

つまり両因子の縮小時刻が $T$ と一致する必要があり、その場合は全存在区間で等号となります。
<!-- solution-end -->

## 7. 次の講義へ

正の規格化密度が共役熱方程式に沿って動くとき、W は時間 $t$ の増加とともに増加します。等号は縮小型勾配ソリトン方程式を与えます。次講では固定計量・固定尺度で密度を変えて W の下限を取り、計量そのものを比較する量へ進みます。

参考：G. Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), 2002, §3（Wの定義と単調性）。
