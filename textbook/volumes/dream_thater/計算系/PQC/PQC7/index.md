# PQC7 離散Gaussianと平滑化

前講では合同式で定まる格子と、その上の短いベクトルの探索を扱いました。暗号では短い点を一つ見つけるだけでなく、指定した確率で格子点を選ぶことが必要になります。例えば整数から 0, ±1, ±2 を選ぶとき、0 に大きな確率を与え、遠い点ほど選びにくくすると、小さな誤差を作れます。一方で幅を広げると、整数を法で分類した各剰余類の確率が近づきます。この二つの要求を数式で結び付けます。

## 1. 格子点に確率を割り当てる

$L=B\mathbb Z^d$ は可逆な実 $d\times d$ 行列 $B$ が張る[全階数格子](../PQC2/index.md#def-pqc2-lattice)とします。

$c\in\mathbb R^d$ は中心、$s>0$ は分布の幅です。連続分布の密度をそのまま確率とするのではなく、格子点上の重みの総和で割ります。幅 $s$ は標準偏差そのものではありません。

$\|\cdot\|$ は標準Euclidノルムで、$X$ は格子点を値に取る確率変数です。正規化定数 $Z_{L,s,c}$ の添字は格子・幅・中心を固定していることを表し、和の中では格子点 $x$ を動かします。

<a id="def-pqc7-discrete-gaussian"></a>

<!-- formal-statement-start -->
> **定義（格子上の離散Gaussian分布）**
>
> $d\ge1$、全階数格子 $L\subset\mathbb R^d$、中心 $c\in\mathbb R^d$、$s>0$ に対し、重みと総和を

$$
\rho_s(x)=e^{-\pi\|x\|^2/s^2},\qquad Z_{L,s,c}=\sum_{x\in L}\rho_s(x-c)
$$

> とする。離散Gaussian分布 $D_{L,s,c}$ は台 $L$ 上で

$$
\Pr[X=x]=\rho_s(x-c)/Z_{L,s,c}
$$

> と定める。$c=0$ では $D_{L,s}$ と略記する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc7-discrete-gaussian -->
**定義の確認**：$L=\mathbb Z,c=0,s=1$ とします。$0,1,-1$ の重みは $1,e^{-\pi},e^{-\pi}$ です。$k\ge1$ なら $k^2\ge k$ なので、総和は $1+2e^{-\pi}/(1-e^{-\pi})$ 以下であり有限かつ正です。従って各重みを総和で割った値は正で、総和は1になります。例えば $\Pr[X=1]/\Pr[X=0]=e^{-\pi}$ です。
<!-- definition-example-end -->

一般の格子でも無限和が有限であることを確かめます。行列 $T$ の作用素ノルム $\|T\|_{\rm op}$ は、単位ベクトル $v$ に対する $\|Tv\|$ の最大値です。$B$ は可逆なので $a=1/\|B^{-1}\|_{\rm op}>0$ と置けます。$z=B^{-1}(Bz)$ より

$$
\|z\|\le\|B^{-1}\|_{\rm op}\|Bz\|,
\qquad
\|Bz\|\ge a\|z\|.
$$

三角不等式と $(u+v)^2\le2u^2+2v^2$ から

$$
a^2\|z\|^2\le 2\|Bz-c\|^2+2\|c\|^2
$$

を得ます。よって各重みは $C e^{-b\|z\|^2}$ 以下です。ただし $C=e^{\pi\|c\|^2/s^2}$、$b=\pi a^2/(2s^2)>0$ です。座標ごとの積に分けると総和は $C(1+2e^{-b}/(1-e^{-b}))^d$ 以下となり、少なくとも $x=0$ の正の重みがあるので正規化できます。

## 2. 格子の周期性を双対格子から見る

中心 $c$ を格子点 $v\in L$ だけ平行移動すると、和の変数を $x'=x-v$ と置き換えられます。これは $L$ 上の全単射なので $Z_{L,s,c+v}=Z_{L,s,c}$ です。

中心を少しずらした場合にも総和がほぼ一定となる条件を求めたいので、周期関数の周波数成分を調べます。

[双対格子](../PQC2/index.md#def-pqc2-dual) $L^*$ は全ての $x\in L$ に対して内積が整数になる点の集合です。[双対基底公式](../PQC2/index.md#thm-pqc2-dual-basis)より $L^*=B^{-T}\mathbb Z^d$ です。ここで $B^{-T}=(B^{-1})^T$ は逆行列の転置です。

また [格子の余体積](../PQC2/index.md#def-pqc2-covolume) $D=|\det B|$ は基底の基本平行多面体の体積です。

可積分な関数 $g$ の [Fourier 変換](../../../解析系/FOU/FOU3/index.md#def-fou3-fourier-transform)を、$d$ 次元に拡張して次の規約で使います。

$$
\widehat g(y)=\int_{\mathbb R^d}g(x)e^{-2\pi i\langle x,y\rangle}\,dx.
$$

$x$ は積分変数、$y$ は固定した周波数ベクトル、$i$ は虚数単位です。FOU3の一次元の角周波数を $2\pi y$ に置き換えた規約です。格子上の和と双対格子上の周波数の和を結ぶ Poisson 和公式のうち、ここで必要な Gaussian の場合を直接導きます。

<a id="thm-pqc7-gaussian-periodization"></a>

<!-- formal-statement-start -->
> **定理（Gaussianの格子周期化公式）**
>
> $d\ge1$、全階数格子 $L=B\mathbb Z^d$、$s>0$、$c\in\mathbb R^d$ に対し、$D=|\det B|$ とすると

$$
Z_{L,s,c}=\frac{s^d}{D}\sum_{y\in L^*}
 e^{-\pi s^2\|y\|^2}e^{2\pi i\langle y,c\rangle}.
$$

> 両側の和は絶対収束する。
<!-- formal-statement-end -->

### 証明の見取り図

Gaussian の Fourier 変換を求め、周期化の Fourier 係数を計算します。零周波数が一定項、非零周波数が中心への依存性を表します。

<!-- proof-start -->
### 証明

一次元の [GaussianのFourier変換](../../../解析系/FOU/FOU3/index.md#lem-fou3-gaussian-transform)に $a=\pi/s^2$、角周波数 $\xi=2\pi y$ を代入します。

$$
\int_{\mathbb R}e^{-\pi x^2/s^2}e^{-2\pi ixy}\,dx
=\sqrt{\frac{\pi}{\pi/s^2}}e^{-(2\pi y)^2/(4\pi/s^2)}
=s e^{-\pi s^2 y^2}.
$$

$d$ 次元の積分は絶対可積分です。各座標の Gaussian に積分を分けると

$$
\widehat{\rho_s}(y)=\prod_{j=1}^d s e^{-\pi s^2 y_j^2}
=s^d e^{-\pi s^2\|y\|^2}.
$$

Poisson 和公式のこの場合を確認します。$H(t)=\sum_{z\in\mathbb Z^d}\rho_s(B(t+z))$ とします。先の正規化の評価は $t\in[0,1]^d$ で一様な上界を与えるので、この和は一様絶対収束し $H$ は連続な各座標1周期の関数です。整数ベクトル $k\in\mathbb Z^d$ に対する Fourier 係数は

$$
h_k=\int_{[0,1]^d}H(t)e^{-2\pi i\langle k,t\rangle}\,dt.
$$

一様収束で和と積分を交換します。各項で $u=t+z$ と置くと $e^{2\pi i\langle k,z\rangle}=1$ なので積分領域を整数平行移動した立方体で埋められます。従って

$$
h_k=\int_{\mathbb R^d}\rho_s(Bu)e^{-2\pi i\langle k,u\rangle}\,du
=\frac1D\widehat{\rho_s}(B^{-T}k).
$$

最後の等号は可逆な線形変換 $x=Bu$ によります。Jacobian の絶対値は $D$ なので $du=dx/D$ となり、内積は

$$
\langle k,u\rangle
=k^TB^{-1}x
=\langle B^{-T}k,x\rangle
$$

と変わります。係数は双対格子上の Gaussian 重みなので絶対総和可能です。従ってその Fourier 級数は一様収束します。この級数と $H$ の差は連続な周期関数で、全 Fourier 係数が0です。一次元では [Fejér平均の一様近似定理](../../../解析系/FOU/FOU2/index.md#thm-fou2-fejer-uniform)（周期を $2\pi$ から1へ変数変換し、実部・虚部へ別々に適用）により差が0です。実際、全係数が0なら全ての有限 Fejér 平均が0で、一様極限も0です。多次元でも帰納法を使えます。差を $G(t_1,t')$ とし、任意の整数 $k_1$ に対して

$$
G_{k_1}(t')=\int_0^1G(t_1,t')e^{-2\pi i k_1 t_1}\,dt_1
$$

は連続で、残る $d-1$ 座標の全 Fourier 係数が0です。帰納法により $G_{k_1}=0$ です。各 $t'$ を固定した一次元の関数 $G(\cdot,t')$ は全係数が0なので再び一次元の結果で0です。これで級数は $H$ と一致します。

任意の $c$ について $t=B^{-1}c$ とすれば $\rho_s$ の偶対称性と $z\mapsto-z$ により $H(t)=Z_{L,s,c}$ です。

$k$ を $y=B^{-T}k$ に置き換えれば主張を得ます。
<!-- proof-end -->

## 3. 平滑化パラメータ

[Gaussianの格子周期化公式](#thm-pqc7-gaussian-periodization)の和で $y=0$ の項は1です。残りの絶対値の総和が小さければ、中心をどこに置いても総和はほぼ同じになります。この許容誤差を $\varepsilon$ とし、必要な幅を定義します。$\inf$ は条件を満たす幅 $s>0$ の集合の下限です。

<a id="def-pqc7-smoothing"></a>

<!-- formal-statement-start -->
> **定義（格子の平滑化パラメータ）**
>
> 全階数格子 $L\subset\mathbb R^d$ と $0<\varepsilon<1$ に対し

$$
\eta_\varepsilon(L)=\inf\{s>0:\sum_{y\in L^*\setminus\{0\}}e^{-\pi s^2\|y\|^2}\le\varepsilon\}
$$

> を平滑化パラメータと呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc7-smoothing -->
**定義の確認**：$L=\mathbb Z$ の双対は $\mathbb Z$ です。$s=1$ なら非零項の和は $2\sum_{k\ge1}e^{-\pi k^2}\le2e^{-\pi}/(1-e^{-\pi})<0.1$ です。従って $\eta_{0.1}(\mathbb Z)\le1$ です。
<!-- definition-example-end -->

非零項の和は $s>0$ で連続かつ狭義単調減少です。連続性は任意の $s\ge s_0>0$ で $s_0$ の収束する和が一様な上界となることから従い、単調性は各非零項が狭義減少することから従います。$s\to\infty$ で各項は0に近づき、同じ上界で和も0に近づきます。$s\to0$ では任意の有限個の非零項が全て1へ近づくので和は無限大へ発散します。従って定義中の下限は正の値として達成されます。

<a id="thm-pqc7-flat"></a>

<!-- formal-statement-start -->
> **定理（平滑化による重み総和の一様評価）**
>
> $L=B\mathbb Z^d$ を全階数格子、$0<\varepsilon<1$ とする。$s\ge\eta_\varepsilon(L)$ なら任意の中心 $c\in\mathbb R^d$ に対して

$$
(1-\varepsilon)\frac{s^d}{D}\le Z_{L,s,c}\le(1+\varepsilon)\frac{s^d}{D},
\qquad D=|\det B|.
$$
<!-- formal-statement-end -->

### 証明の見取り図

周期化公式の一定項を引きます。残った複素数の和の絶対値を、各項の絶対値の総和で上から抑えます。

<!-- proof-start -->
### 証明

[Gaussianの格子周期化公式](#thm-pqc7-gaussian-periodization)に $s,c$ を代入すると

$$
\left|\frac{D}{s^d}Z_{L,s,c}-1\right|
=\left|\sum_{y\ne0}e^{-\pi s^2\|y\|^2}e^{2\pi i\langle y,c\rangle}\right|.
$$

各複素指数の絶対値は1です。従って右辺は $\sum_{y\ne0}e^{-\pi s^2\|y\|^2}\le\varepsilon$ 以下です。実数 $Z_{L,s,c}$ について両側の不等式を解けば結論です。
<!-- proof-end -->

例えば $L=2\mathbb Z$ なら双対は $\frac12\mathbb Z$ であり、$s=2$ で先の $L=\mathbb Z,s=1$ と同じ非零周波数の和になります。細かな双対格子ほど消えにくい低周波数があり、平滑化に大きな幅が必要です。

## 4. 裾確率と有限サンプリング

無限個の格子点から計算機で直接抽出することはできません。有限個の候補に絞って抽出した場合、落とした確率がどれだけあるかを測ります。

<a id="thm-pqc7-tail"></a>

<!-- formal-statement-start -->
> **定理（離散Gaussianの裾確率の比較評価）**
>
> $L\subset\mathbb R^d$ を全階数格子、$c\in\mathbb R^d$ とする。$X\sim D_{L,s,c}$、$t\ge0$、$u>s>0$ に対して

$$
\Pr[\|X-c\|\ge t]\le
e^{-\pi t^2(1/s^2-1/u^2)}\frac{Z_{L,u,c}}{Z_{L,s,c}}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

幅を広げた重みとの比をとり、遠い点ではその比が小さくなることを利用します。

<!-- proof-start -->
### 証明

$r=\|x-c\|\ge t$ では $1/s^2-1/u^2>0$ より

$$
e^{-\pi r^2/s^2}
=e^{-\pi r^2/u^2}e^{-\pi r^2(1/s^2-1/u^2)}
\le e^{-\pi r^2/u^2}e^{-\pi t^2(1/s^2-1/u^2)}.
$$

対象点について足し合わせ、第一因子の和を全格子での和 $Z_{L,u,c}$ で上から抑え、正の $Z_{L,s,c}$ で割ります。
<!-- proof-end -->

特に $s\ge\eta_\varepsilon(L)$ と $u=\sqrt2s$ なら [平滑化による評価](#thm-pqc7-flat)を分子・分母に適用できます。$u\ge s$ なので両方の幅が平滑化条件を満たし、

$$
\frac{Z_{L,u,c}}{Z_{L,s,c}}
\le\frac{1+\varepsilon}{1-\varepsilon}(u/s)^d
=2^{d/2}\frac{1+\varepsilon}{1-\varepsilon}.
$$

[裾確率の比較評価](#thm-pqc7-tail)では $1/s^2-1/u^2=1/(2s^2)$ となるため、

$$
\Pr[\|X-c\|\ge t]\le
2^{d/2}\frac{1+\varepsilon}{1-\varepsilon}e^{-\pi t^2/(2s^2)}
$$

です。次元 $d$ が増えると前置因子も増えることに注意します。

有限集合 $F=\{x\in L:\|x-c\|\le t\}$ が空でないとします。[格子の有界集合内での有限性](../PQC2/index.md#thm-pqc2-discrete)から $F$ は有限です。実装するには $\|B^{-1}\|_{\rm op}(\|c\|+t)$ 以下の長さの整数座標を列挙し、距離で絞ります。

[MCR3の統計距離](../../MCR/MCR3/index.md#def-mcr3-statistical-distance)を可算集合上の分布へ拡張します。二つの確率分布 $P,Q$ の全変動距離を $\frac12\sum_x|P(x)-Q(x)|$ とします。$P$ を元の分布、$Q$ を $F$ に条件付けた分布とし、$\delta=P(F^c)$ と置くと $x\in F$ では $Q(x)=P(x)/(1-\delta)$、外では0です。 可算集合でも各項は $|P(x)-Q(x)|\le P(x)+Q(x)$ を満たし、右辺の総和は2なので絶対収束します。

$$
\sum_{x\in F}|Q(x)-P(x)|=\frac{\delta}{1-\delta}P(F)=\delta.
$$

外側の差の和も $\delta$ なので全変動距離はちょうど $\delta$ です。従って裾確率の評価で抽出誤差を制御できます。

有限候補に正規化した重み $p_1,\ldots,p_N$ を割り振り、$U$ を $[0,1)$ 上の一様乱数とします。

累積和を

$$
S_0=0,\qquad S_j=\sum_{i=1}^j p_i
$$

とします。$S_{j-1}\le U<S_j$ の候補を返せば、その区間の長さが $p_j$ なので目的の有限分布に従います。

有限精度で各累積境界を誤差 $h$ 以内に丸めるとします（境界の順序と端点0,1は保ちます）。同じ一様乱数で異なる候補を返すのは、元の境界と丸めた境界の間だけです。内部境界が $N-1$ 個あるので、その確率は高々 $(N-1)h$ です。同じ乱数で得た二つの出力を $Y,Y'$ とすると、任意の候補 $x$ について

$$
|\Pr[Y=x]-\Pr[Y'=x]|
\le \Pr[Y=x,Y'\ne x]+\Pr[Y'=x,Y\ne x].
$$

候補全体で足して2で割れば全変動距離は $\Pr[Y\ne Y']$ 以下です。従って境界の丸めによる全変動距離も高々 $(N-1)h$ です。

実際の有限ビット乱数や精度も別途評価が必要です。この列挙法は高次元では効率的とは限らず、実用のサンプラーを与えるものではありません。

## 5. 演習

<a id="pqc7-a01"></a>
### PQC7-A01 確率比
- Level: A

$L=\mathbb Z,c=0,s=2$ のとき $\Pr[X=2]/\Pr[X=1]$ を求めよ。

<!-- solution-start -->
**詳細解答**

[離散Gaussian分布](#def-pqc7-discrete-gaussian)の共通分母を約分します。

$$
\frac{e^{-\pi 4/4}}{e^{-\pi/4}}=e^{-3\pi/4}.
$$

幅を変えても比は正ですが、距離の差が大きいほど小さくなります。
<!-- solution-end -->

<a id="pqc7-a02"></a>
### PQC7-A02 中心の平行移動
- Level: A

$L=\mathbb Z,c=1/2$ と $c=3/2$ の正規化定数が等しいことを示せ。

<!-- solution-start -->
**詳細解答**

$Z_{\mathbb Z,s,3/2}=\sum_{k\in\mathbb Z}e^{-\pi(k-3/2)^2/s^2}$ で $j=k-1$ と置きます。整数全体の全単射なので、絶対収束する和は $\sum_{j\in\mathbb Z}e^{-\pi(j-1/2)^2/s^2}=Z_{\mathbb Z,s,1/2}$ になります。
<!-- solution-end -->

<a id="pqc7-a03"></a>
### PQC7-A03 双対格子と幅
- Level: A

$L=3\mathbb Z$ に対し $\eta_{0.1}(L)\le3$ を示せ。

<!-- solution-start -->
**詳細解答**

[双対格子](../PQC2/index.md#def-pqc2-dual)は $3y\in\mathbb Z$ を満たす $y$ なので $\frac13\mathbb Z$ です。$s=3$ で非零項の和は $2\sum_{k\ge1}e^{-\pi k^2}\le2e^{-\pi}/(1-e^{-\pi})<0.1$。よって[平滑化パラメータ](#def-pqc7-smoothing)の条件を満たします。
<!-- solution-end -->

<a id="pqc7-a04"></a>
### PQC7-A04 有限抽出
- Level: A

候補 $-1,0,1$ の重みが $1/2,1,1/2$ の場合、累積区間を求めよ。

<!-- solution-start -->
**詳細解答**

総和は2なので確率は $1/4,1/2,1/4$ です。区間は順に $[0,1/4),[1/4,3/4),[3/4,1)$。区間長が各確率であり、重なりなく全区間を覆います。
<!-- solution-end -->

<a id="pqc7-b01"></a>
### PQC7-B01 平滑化の拡大則
- Level: B

$a>0$ に対して $\eta_\varepsilon(aL)=a\eta_\varepsilon(L)$ を証明せよ。

<!-- solution-start -->
**詳細解答**

[双対格子の定義](../PQC2/index.md#def-pqc2-dual)から $\langle y,ax\rangle\in\mathbb Z$ が全ての $x\in L$ で成り立つことは $ay\in L^*$ と同値です。従って $(aL)^*=a^{-1}L^*$ です。非零項の和は

$$
\sum_{y\in L^*\setminus\{0\}}e^{-\pi(s/a)^2\|y\|^2}.
$$

これが $\varepsilon$ 以下なのは $s/a\ge\eta_\varepsilon(L)$ の場合と同値なので、最小幅は $a\eta_\varepsilon(L)$ です。
<!-- solution-end -->

<a id="pqc7-b02"></a>
### PQC7-B02 裾の数値評価
- Level: B

$L=\mathbb Z,s=1,c=0$ で $\Pr[|X|\ge3]$ の上界を $\varepsilon=0.1$ と $u=\sqrt2$ で求めよ。

<!-- solution-start -->
**詳細解答**

[平滑化パラメータの定義例](#def-pqc7-smoothing)で $s=1\ge\eta_{0.1}(\mathbb Z)$ を確認しました。[裾確率の比較評価](#thm-pqc7-tail)に $t=3$ を代入し、[平滑化による評価](#thm-pqc7-flat)から比を $\sqrt2(1.1)/(0.9)$ 以下とします。

$$
\Pr[|X|\ge3]\le \sqrt2\frac{11}{9}e^{-9\pi/2}<1.3\times10^{-6}.
$$

これは近似値ではなく上界です。
<!-- solution-end -->

<a id="pqc7-b03"></a>
### PQC7-B03 二次元の周期化
- Level: B

$L=2\mathbb Z\times3\mathbb Z$、$c=(1,0)$ で周期化公式の非零周波数 $(1/2,0)$ と $(0,1/3)$ の寄与を符号付きで求めよ。

<!-- solution-start -->
**詳細解答**

基底は対角行列 $\operatorname{diag}(2,3)$（対角成分が2と3、他は0）です。[格子の余体積](../PQC2/index.md#def-pqc2-covolume)は $|2\cdot3|=6$ です。[双対基底公式](../PQC2/index.md#thm-pqc2-dual-basis)で両周波数は双対格子点です。[周期化公式](#thm-pqc7-gaussian-periodization)で内積は順に $1/2,0$ なので複素指数は $-1,1$ です。従って寄与は

$$
-\frac{s^2}{6}e^{-\pi s^2/4},\qquad
\frac{s^2}{6}e^{-\pi s^2/9}.
$$

反対符号の周波数も同じ寄与を持ちます。
<!-- solution-end -->

<a id="pqc7-c01"></a>
### PQC7-C01 剰余類への平滑化
- Level: C

$q\ge2$ を整数、$X\sim D_{\mathbb Z,s}$ とする。$s\ge\eta_\varepsilon(q\mathbb Z)$ のとき、$X\bmod q$ の分布と $q$ 個の剰余類上の一様分布との全変動距離が $\varepsilon/(1-\varepsilon)$ 以下であることを示せ。

<!-- solution-start -->
**詳細解答**

剰余 $j=0,\ldots,q-1$ の重みは

$$
w_j=\sum_{k\in\mathbb Z}e^{-\pi(qk+j)^2/s^2}=Z_{q\mathbb Z,s,-j}
$$

です。[平滑化による評価](#thm-pqc7-flat)を余体積 $q$ の格子に適用すると $w_j=(s/q)(1+e_j)$、$|e_j|\le\varepsilon$ と書けます。$\bar e=q^{-1}\sum_j e_j$ と置くと $\sum_jw_j=s(1+\bar e)$ なので

$$
p_j=\frac{1+e_j}{q(1+\bar e)},\qquad
p_j-\frac1q=\frac{e_j-\bar e}{q(1+\bar e)}.
$$

$|\bar e|\le\varepsilon<1$ だから分母は正で、各絶対差は $2\varepsilon/[q(1-\varepsilon)]$ 以下です。全変動距離は絶対差の総和の半分なので $\varepsilon/(1-\varepsilon)$ 以下です。幅が小さい場合は零剰余への集中が起き、同じ評価を平滑化なしで主張できません。
<!-- solution-end -->

## 6. 参考文献

- Daniele Micciancio, Oded Regev, [Worst-Case to Average-Case Reductions Based on Gaussian Measures](https://doi.org/10.1137/S0097539705447360)：平滑化パラメータと格子上の Gaussian 測度。
- Chris Peikert, [A Decade of Lattice Cryptography](https://eprint.iacr.org/2015/939), §2.3, §5.4：離散分布と格子サンプリング。一般の効率的サンプラーには追加の構造と条件が必要です。

次講では、短い整数ベクトルを合同式の核から探す問題と、ハッシュの衝突との関係を証明します。
