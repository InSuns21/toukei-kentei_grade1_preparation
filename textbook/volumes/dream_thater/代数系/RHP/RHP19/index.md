# RHP19 平均傾き不等式と素数の利得

前提講座：[RHP18 Hermitian格子のArakelov次数と傾き](../RHP18/index.md)、[RHP17 ほぼ直交性と次元評価](../RHP17/index.md)、[RHP12 局所鎖と保型周期による評価の整除性](../RHP12/index.md)、[LA6 スペクトル・二次形式・極分解・複素特異値分解](../../../基礎科目/LA/LA6/index.md)。

## 1. 一つの周期から周期の族へ

前講では整数構造を拡大すると次数が増えることを学んだ。しかし周期写像の族が全部同じ高い傾きの方向へ入ってしまえば、個々の像の傾きが高くても全体の平均を評価できない。例えば長さが $1,100$ の直交基底をもつ格子では、第1方向だけを何度測っても第2方向の長さは分からない。そこで RHP17 の二乗平均評価を、傾きの高い方向だけ残した場合にも使える形にする。

以下、総虚数体 $K$（実埋め込みを持たない数体）、その整数環 $O$、数体の次数 $n=[K:\mathbb Q]$ とする。複素埋め込みの共役対から一つずつ選んだ集合を $S$ とする。格子には [数体上のHermitian格子](../RHP18/index.md#def-rhp18-hermitian-lattice) の計量を用いる。本講では Adriazola §13 の規格化に合わせ、[Hermitian格子の傾き](../RHP18/index.md#def-rhp18-slope) の正規化傾きをさらに2倍する。

$$
\mu(L)=\frac{2\widehat{\deg}(L)}{n\operatorname{rk}L}.
$$

ここで $\widehat{\deg}$ は前講の [Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree)、$\operatorname{rk}$ は格子が張る $K$ ベクトル空間の次元、$\log$ は自然対数である。零格子の傾きは定めない。

全埋め込みで長さを $c>0$ 倍すると、階数 $r$ の各Gram行列は $c^2$ 倍され、行列式は $c^{2r}$ 倍となる。従って次数と本講の傾きの変化量は

$$
\Delta\widehat{\deg}=-nr\log c,\qquad
\Delta\mu=-2\log c.
$$

[整数環の共体積を用いた次数の表示](../RHP18/index.md#def-rhp18-arakelov-degree) と合わせると、$\operatorname{covol}(L)$ を実Minkowski空間での共体積として

$$
\mu(L)=-\frac{2\log\operatorname{covol}(L)}{n\operatorname{rk}L}
-\log2+\frac{\log|\Delta_K|}{n}.
$$

ここで $\Delta_K$ は [数体の判別式](../../ANF/ANF2/index.md#def-anf2-field-discriminant) である。実部・虚部を別の実座標とする共体積なので、前講の共体積公式では非実埋め込みの対の数が $n/2$ となる。以下では規格化を途中で変えない。

## 2. 写像の高さと傾きの移動

写像による長さの増加を測る。各複素素点 $v\in S$ で、[作用素ノルム](../../../基礎科目/LA/LA6/index.md#def-la6-operator-norm) は非零ベクトルに対する像の長さと元の長さの比の上限である。例えば全方向を2倍する写像はノルム2を持つ。

格子が張る $K$ ベクトル空間の複素化とは、その空間の係数を埋め込み $v:K\hookrightarrow\mathbb C$ で複素数へ拡張することを指す。$B_v$ は基底に関する $B$ の行列の各成分を $v$ で埋め込んだ写像である。

ノルム $\|\cdot\|_{\mathrm{op}}$ は LA6 の $\|\cdot\|_2$ と同じものを各素点の計量で測る。非零写像は各埋め込みでも非零なので対数が定義できる。素点ごとの対数を平均すれば、格子の傾きと比較できる。

<a id="def-rhp19-map-height"></a>

<!-- formal-statement-start -->
> **定義（無限素点での写像の高さ）**
>
> 総虚数体 $K$ 上のHermitian格子が張るベクトル空間間の非零 $K$ 線形写像 $B$ に対し、各 $v\in S$ での複素化を $B_v$ とする。作用素ノルムを用いて

$$
h(B)=\frac{2}{n}\sum_{v\in S}\log\|B_v\|_{\mathrm{op}}^2
$$

> を無限素点での写像の高さとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp19-map-height -->
**定義の確認**

$K=\mathbb Q(i)$、[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) により $O=\mathbb Z[i]$ とする。両格子を標準計量の $O^2$ とし、$B(x,y)=(2x,y)$ とする。係数は整数環に属し、$K$ 線形かつ非零。$n=2$ で複素素点は一つである。長さの比の二乗は

$$
\frac{4|x|^2+|y|^2}{|x|^2+|y|^2}\le4.
$$

$x\ne0,y=0$ で4を取るので作用素ノルムは2、高さは $2\log2$。これは最大方向の伸びであって行列式の対数そのものではない。
<!-- definition-example-end -->

各非零格子 $L$ に対し、$K$ 部分空間 $W$ との共通部分 $P=L\cap W$ を飽和部分格子という（[飽和完全列における次数の加法性](../RHP18/index.md#thm-rhp18-degree-additivity) の設定）。このとき商は $K$ 空間の商に埋め込まれ、捩れを持たない。

非零部分格子の傾きの上限を $\mu_{\max}(L)$、飽和真部分格子 $P$ による非零商 $L/P$ の傾きの下限を $\mu_{\min}(L)$ と書く。$P=0$ も許し、制限計量・商計量は [飽和完全列における次数の加法性](../RHP18/index.md#thm-rhp18-degree-additivity) と同じとする。

同じ $K$ 部分空間内で飽和化すると [Arakelov次数の基底独立性](../RHP18/index.md#thm-rhp18-degree-independence) により次数が増えるため、最大傾きを取る際は飽和部分格子に限ってよい。

<a id="def-rhp19-extreme-slopes"></a>

<!-- formal-statement-start -->
> **定義（Hermitian格子の最大傾きと最小傾き）**
>
> 正階数のHermitian格子 $L$ に対し、非零飽和部分格子 $P$ の傾きの上限と、飽和真部分格子 $P$（零も含む）による商の傾きの下限をそれぞれ

$$
\mu_{\max}(L)=\sup_{0\ne P\subset L}\mu(P),
\qquad
\mu_{\min}(L)=\inf_{P\subsetneq L}\mu(L/P)
$$

> とする。部分には制限計量、商には商計量を入れる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp19-extreme-slopes -->
**定義の確認**

$K=\mathbb Q(i)$ の標準計量の階数1自由格子 $O$ では、飽和非零部分格子は全体だけで、飽和真部分格子は零だけである。実際、$K$ 上の一次元空間の部分空間は零と全体だけであり、飽和格子はそれらと $O$ の共通部分である。

基底 $1$ の長さは両埋め込みで1、Gram行列は $(1)$、指数は1なので [Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) は0。従って比較する傾きは両方とも $\mu(O)=0$ のみで、最大・最小とも0となる。

階数1の基底を長さ $c>0$ に変えれば同じ理由で両方 $-2\log c$ となる。
<!-- definition-example-end -->

ここで古典的Harder–Narasimhan理論を入力とする。一般の数体上の任意の正階数Hermitian格子に [Harder–Narasimhan型フィルトレーション](../RHP18/index.md#def-rhp18-hn) が存在するという結果である。各半安定商の傾きをその階数だけ繰り返した列を $x_1\ge\cdots\ge x_r$ と書き、閾値 $a$ 以上の商まで含む段を $L_{\ge a}$ とする（該当なしなら零）。使う古典的性質は次である。

- $\operatorname{rk}L_{\ge a}=\#\{j:x_j\ge a\}$。
- $x_1=\mu_{\max}(L),\ x_r=\mu_{\min}(L)$。
- 非零 $L_{\ge a}$ の最小傾きは $a$ 以上。
- 非零部分格子 $P\subset L$ の最小傾きが $a$ 以上なら $P\subset L_{\ge a}$。

平均の公式は [次数の加法性](../RHP18/index.md#thm-rhp18-degree-additivity) を各段に適用すれば得られる。

$$
\sum_{j=1}^r x_j=r\mu(L).
$$

これらの一般存在・極値・包含の性質は Stuhler、Grayson、Bost、Gaudron の傾き理論（末尾資料 §13.1）を用いる。前講の階数2の例だけから一般存在を導いたわけではない。

写像が単射なら、最大伸びで行列式を抑えられる。単射でない場合は、核を除いた商に適用するのが重要である。

<a id="thm-rhp19-image-slope"></a>

<!-- formal-statement-start -->
> **定理（像の最小傾き不等式）**
>
> 総虚数体 $K$ 上のHermitian格子 $L$ から共役埋め込み間で整合するHermitian計量を備えた有限次元 $K$ ベクトル空間への $K$ 線形写像 $B$ を取り、像格子 $B(L)$ が非零とする。像には制限計量を入れる。このとき

$$
\mu_{\min}(B(L))\ge\mu_{\min}(L)-h(B).
$$

> $B$ が単射ならさらに $\mu(B(L))\ge\mu(L)-h(B)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

単射の場合の共体積増加を各素点で評価する。像の任意の非零商を元の格子の商に引き戻すと、最小傾きについても同じ評価が成立する。

<!-- proof-start -->
### 証明

まず単射で $r=\operatorname{rk}L>0$ とする。各素点で元の空間と像の正規直交基底を取り、写像の正方行列を $M_v$ とする。[複素特異値分解](../../../基礎科目/LA/LA6/index.md#thm-la6-complex-svd) により、正の特異値は全て $\|B_v\|_{\mathrm{op}}$ 以下で、その積が $|\det M_v|$ である。したがって

$$
|\det M_v|^2\le\|B_v\|_{\mathrm{op}}^{2r}.
$$

複素線形写像の実体積倍率は $|\det M_v|^2$ である（[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) の導入で確認したように、複素行列の実表示を複素化すると $M_v,\overline{M_v}$ の二ブロックになる）。共体積の比は各複素素点での倍率の積なので

$$
\log\frac{\operatorname{covol}(B(L))}{\operatorname{covol}(L)}
\le r\sum_{v\in S}\log\|B_v\|_{\mathrm{op}}^2.
$$

階数が同じため第1節の共体積表示で判別式の定数は相殺され、両辺を $-2/(nr)$ 倍すると単射の場合の主張を得る。

一般の場合、像格子の飽和真部分格子 $P$ を取り、像格子が張る空間から $KP$ による商への射影を $\pi$ とする。$L_0=L\cap\ker(\pi B)$ は飽和で、商 $L/L_0$ は非零である。誘導写像 $\bar B$ はこの商が張る空間から像の商が張る空間への単射であり、格子を $B(L)/P$ へ全射する。

[飽和完全列における次数の加法性](../RHP18/index.md#thm-rhp18-degree-additivity) と同じ商計量を使う。各複素素点では代表元を核に平行な成分と直交する成分に分解すると、直交成分が最小の長さを持つ。ここで $[x]$ は核による剰余類を表す。従って各素点で

$$
\|\bar B_v[x]\|\le\|B_vx\|
\le\|B_v\|_{\mathrm{op}}\|x\|.
$$

代表元 $x$ について最小を取れば $\|\bar B_v\|_{\mathrm{op}}\le\|B_v\|_{\mathrm{op}}$。よって高さも増えない。単射の場合の結果を $\bar B$ に適用して

$$
\mu(B(L)/P)\ge\mu(L/L_0)-h(B)
\ge\mu_{\min}(L)-h(B).
$$

任意の $P$ について下限を取ると結論が従う。
<!-- proof-end -->

例えば標準計量の $O$ から $O$ への $B(x)=px$（$p$ は有理素数）では、像 $pO$ の指数が $p^n$ なので傾きは $-2\log p$、高さは $2\log p$。不等式は等号である。一方、整数格子を拡大する場合は指数が正の利得となる。

## 3. 少数の列を落としても階数を保つ

[RHP17のGram二乗平均による像の次元評価](../RHP17/index.md#prop-rhp17-gram-second-moment) では全ての列を使った。今は各格子から低い傾きの方向を捨てるので、残った部分空間の像の直交補を評価する。

有限非空添字集合 $I$、各正整数 $d_i$、全列数 $\Delta=\sum_{i\in I}d_i$ とする。複素行列 $A_i$ は標準内積を入れた $\mathbb C^{d_i}$ から共通の $\mathbb C^m$ への写像を表す。

$X^*$ は共役転置、$I_k$ は $k$ 次の単位行列、$\operatorname{tr}$ は正方行列の対角成分の和（跡）を表す。Hilbert–Schmidtノルムの二乗は、[Bessel列の規格化Gram作用素](../RHP17/index.md#def-rhp17-normalized-bessel-gram) の導入と同じく

$$
\|X\|_{\mathrm{HS}}^2=\sum_{j,k}|X_{jk}|^2=\operatorname{tr}(X^*X)
$$

である。$A_i$ の第 $j$ 列を $a_{ij}$ とすれば $(A_i^*A_i)_{jk}=a_{ij}^*a_{ik}$ は列の内積である。重み $\gamma_i>0$ を掛けると、規格化列 $\sqrt{\gamma_i}a_{ij}$ のGram行列になる。これと単位行列との差は、列の長さの二乗が1からずれる分と、異なる列の内積が0からずれる分を測る。

一方、出力側の行列 $Q=\sum_i\gamma_i A_iA_i^*$ は全ての規格化列の方向を集めたものであり、任意の出力ベクトル $z$ について

$$
z^*Qz=\sum_{i,j}\gamma_i|a_{ij}^*z|^2\ge0.
$$

従って $Q$ は [Hermitian半正定値行列](../../../基礎科目/LA/LA6/index.md#def-la6-psd) である。[複素正規作用素のスペクトル定理](../../../基礎科目/LA/LA5/index.md#thm-la5-normal-spectral) をHermitian行列 $Q$ に適用すると、正規直交固有基底で対角化できる。固有値を $\lambda_1,\ldots,\lambda_m$、その平均を $\bar\lambda=\operatorname{tr}Q/m$ とすれば

$$
\sum_{j=1}^m(\lambda_j-\bar\lambda)^2
=\operatorname{tr}(Q^2)-\frac{(\operatorname{tr}Q)^2}{m}.
$$

従って第2の誤差は固有値の偏りを測る。これら二種類の誤差を frame 条件で管理する。

<a id="def-rhp19-frame"></a>

<!-- formal-statement-start -->
> **定義（平均傾きのframe条件）**
>
> 正整数 $m,d_i$、複素 $m\times d_i$ 行列 $A_i$、正数 $\gamma_i$ に対し

$$
Q=\sum_i\gamma_i A_iA_i^*,\qquad \Delta=\sum_i d_i
$$

> とする。$0\le e\le1/4,\ \eta\ge0$ の下で次の二条件を満たすとき、誤差 $(e,\eta)$ のframe条件を満たすとする。

$$
\sum_i\|\gamma_i A_i^*A_i-I_{d_i}\|_{\mathrm{HS}}^2\le e\Delta,
$$

$$
\operatorname{tr}(Q^2)\le(1+\eta)\frac{(\operatorname{tr}Q)^2}{m}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp19-frame -->
**定義の確認**

$m=2,\ I=\{1,2\},d_1=d_2=1$、列 $A_1=(1,0)^T,A_2=(0,1)^T$、重みはいずれも1。寸法と正値条件を満たす。各 $A_i^*A_i=1$ なので対角誤差0。$Q=I_2$ で $\operatorname{tr}(Q^2)=2=(\operatorname{tr}Q)^2/2$。従って $e=\eta=0$ が許される。同じ列 $(1,0)^T$ を二度使うと、各列のGram行列は依然として $(1)$ だが

$$
Q=2\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
\operatorname{tr}(Q^2)=4,\quad\operatorname{tr}Q=2.
$$

従って第2条件は $4\le(1+\eta)2$、つまり $\eta\ge1$ を要求する。第1条件だけでは出力の全方向を均等に測れない。
<!-- definition-example-end -->

<a id="lem-rhp19-frame-corank"></a>

<!-- formal-statement-start -->
> **補題（frame条件による部分像の階数欠損評価）**
>
> [平均傾きのframe条件](#def-rhp19-frame) の下、$U_i\subset\mathbb C^{d_i}$ を部分空間、$0\le\varepsilon\le1$ とし、

$$
\sum_i(d_i-\dim U_i)\le\varepsilon\Delta
$$

> とする。$E=\sum_iA_i(U_i)$ なら

$$
m-\dim E\le(\eta+4\varepsilon+4\sqrt e)m.
$$
<!-- formal-statement-end -->

### 証明の見取り図

残った像に直交する方向では、捨てた列だけが二乗ノルムを供給できる。一方、全列の二乗平均が均一なら、その方向にも相当のノルムが必要である。両側を比較する。

<!-- proof-start -->
### 証明

$E_i=\gamma_i A_i^*A_i-I_{d_i}$、$t=\operatorname{tr}Q$ とおく。跡の巡回性により $t=\sum_i\operatorname{tr}(\gamma_i A_i^*A_i)$ なので $t-\Delta=\sum_i\operatorname{tr}E_i$ である。成分に Cauchy–Schwarz を適用すれば $|\operatorname{tr}E_i|\le\sqrt{d_i}\|E_i\|_{\mathrm{HS}}$。さらに添字 $i$ に Cauchy–Schwarz を適用して

$$
|t-\Delta|\le\sum_i\sqrt{d_i}\|E_i\|_{\mathrm{HS}}
\le\Delta\sqrt e.
$$

よって $t\ge\Delta/2>0$。$\lambda=t/m$ とすれば

$$
\|Q-\lambda I_m\|_{\mathrm{HS}}^2
=\operatorname{tr}(Q^2)-t^2/m
\le\eta t^2/m.
$$

$E^\perp$ への直交射影を $P$、その階数を $w$ とする。$P^2=P=P^*$ より $\|P\|_{\mathrm{HS}}=\sqrt w$。$\operatorname{tr}P=w$ であり、行列の成分に対する Cauchy–Schwarz から $|\operatorname{tr}(P(Q-\lambda I_m))|\le\sqrt w\|Q-\lambda I_m\|_{\mathrm{HS}}$。従って

$$
\operatorname{tr}(PQ)\ge t\left(\frac wm-\sqrt{\frac{w\eta}{m}}\right).
$$

$PA_i$ は $U_i$ 上で零なので、$U_i^\perp$ への射影 $R_i$ に対し $PA_i=PA_iR_i$。$k_i=\operatorname{rk}R_i$ とする。射影が長さを増やさないことと跡の巡回性から

$$
\begin{aligned}
\operatorname{tr}(PQ)
&=\sum_i\gamma_i\|PA_iR_i\|_{\mathrm{HS}}^2\\
&\le\sum_i\gamma_i\|A_iR_i\|_{\mathrm{HS}}^2\\
&=\sum_i(k_i+\operatorname{tr}(R_iE_i)).
\end{aligned}
$$

ここで $\|R_i\|_{\mathrm{HS}}=\sqrt{k_i}$、$\sum_i k_i\le\varepsilon\Delta$ である。従って

$$
\left|\sum_i\operatorname{tr}(R_iE_i)\right|
\le\sum_i\sqrt{k_i}\|E_i\|_{\mathrm{HS}}
\le\sqrt{\varepsilon\Delta}\sqrt{e\Delta}.
$$

これと $\Delta\le2t$ を使うと右辺は

$$
\varepsilon\Delta+\sqrt{\varepsilon\Delta}\sqrt{e\Delta}
\le2t(\varepsilon+\sqrt{\varepsilon e}).
$$

両側を $t$ で割り、$q=w/m$ とおく。$2\sqrt{q\eta}\le q+\eta$ なので

$$
q-\frac{q+\eta}{2}\le2(\varepsilon+\sqrt{\varepsilon e}).
$$

従って $q\le\eta+4\varepsilon+4\sqrt{\varepsilon e}$。最後に $\varepsilon\le1$ から $\sqrt{\varepsilon e}\le\sqrt e$、$w=qm$ を用いる。
<!-- proof-end -->

例えば完全なframeで100方向のうち全列の1%を捨てると、一般評価でも欠損は4方向以下である。係数4は証明の緩め方による上限で、実際の欠損が4と決まるわけではない。

## 4. 閾値ごとの欠損を積分する

平均値が高くても少数の極端に低い数が存在できる。しかし全ての値が平均の少し上までに収まるなら、低い数の割合を抑えられる。

<a id="lem-rhp19-tail"></a>

<!-- formal-statement-start -->
> **補題（傾きの下側割合と積分）**
>
> 正整数 $\Delta$ に対し、実数列 $y_1,\ldots,y_\Delta$ の平均が $s$ 以上で、各 $y_j\le s+u$、$u\ge0$ とする。$\tau\ge0$ について

$$
\frac{\#\{j:y_j<s-\tau\}}{\Delta}\le
\begin{cases}u/(u+\tau)&u>0,\\0&u=0.\end{cases}
$$

> また正整数 $D$ と実数列 $z_1,\ldots,z_D$ があり、全て $z_k\ge s-H$、$H\ge0$ とする。可積分な非負関数 $w$ が

$$
\#\{k:z_k<s-\tau\}\le Dw(\tau)\quad(0\le\tau\le H)
$$

> を満たせば

$$
\frac1D\sum_k z_k\ge s-\int_0^H\min(1,w(\tau))\,d\tau.
$$
<!-- formal-statement-end -->

### 証明の見取り図

低い値を閾値で、高い値を上限で置き換えて和を比較する。積分は各値の不足分を指示関数の面積として数える。

<!-- proof-start -->
### 証明

低い値の個数を $F$ とする。仮定から

$$
\Delta s\le\sum_j y_j
\le F(s-\tau)+(\Delta-F)(s+u)
=\Delta(s+u)-F(u+\tau).
$$

$u>0$ なら正の $u+\tau$ で割って前半を得る。$u=0$ なら全て $y_j\le s$ で平均が $s$ 以上なので、全て等号となり $F=0$。

後半について、各 $z_k$ の不足分の正部分を $(s-z_k)_+=\max(s-z_k,0)$ と書く。$\mathbf1_{\{z_k<s-\tau\}}$ は条件を満たすとき1、それ以外で0となる指示関数である。積分変数は閾値の移動量 $\tau$ で、$z_k,s,H$ は固定する。すると

$$
(s-z_k)_+=\int_0^H{\bf1}_{\{z_k<s-\tau\}}\,d\tau.
$$

$z_k\ge s$ なら両辺0、$s-H\le z_k<s$ なら積分区間の長さが $s-z_k$ となるためである。端点一つの違いは積分に影響しない。有限和と積分を交換できるので

$$
\begin{aligned}
Ds-\sum_k z_k
&\le\sum_k(s-z_k)_+\\
&=\int_0^H\#\{k:z_k<s-\tau\}\,d\tau\\
&\le D\int_0^H\min(1,w(\tau))\,d\tau.
\end{aligned}
$$

$D>0$ で割って移項すれば結論を得る。
<!-- proof-end -->

以下では積分から出る量を

$$
\Lambda(u,H)=
\begin{cases}u\log(1+H/u)&u>0,\\0&u=0\end{cases}
$$

と書く。$u>0$ の場合は $\int_0^H u/(u+\tau)\,d\tau$ に等しい。積分変数 $\tau$ を固定したとき $u>0$ について $u/(u+\tau)$ は非減少であり、被積分関数が非負なので $H$ についても非減少である。$H=0$ なら0。固定した $H>0$ について $u\downarrow0$ のとき、十分小さい $u$ では $\sqrt{u}<H$ とできる。積分を $[0,\sqrt u]$ と $[\sqrt u,H]$ に分け、前者の被積分関数を1、後者を $\sqrt u$ で上から抑えれば $\Lambda(u,H)\le(1+H)\sqrt u\to0$ となる。

## 5. 平均傾き不等式

周期写像 $B_i$ の像が入る格子を $C$ とする。各複素行列は一つの素点での写像を表すが、Bessel級数の全空間は $C$ の複素化より大きくてよい。その余分な方向の割合を $\delta$ で管理する。[可逆な左右乗算は階数を変えない](../../../基礎科目/LA/LA6/index.md#lem-la6-rank-invertible-invariance) ので、一つの複素素点での階数から $K$ 上の階数が分かる。ここで座標変換は階数比較だけに使い、写像の高さは元のHermitian計量により測る。

<a id="thm-rhp19-mean-slope"></a>

<!-- formal-statement-start -->
> **定理（frameによる平均傾き不等式）**
>
> 総虚数体 $K$ 上のHermitian格子 $N_i,C$ の階数を $d_i,D>0$ とする。有限非空集合 $I$ について $K$ 線形写像 $B_i$ が $B_i(N_i)\subset C$ を満たすとする。非零 $B_i$ について $h(B_i)\le h_i$ とする。
>
> 一つの複素素点で、共通の出力座標と各入力座標の可逆な基底変換後の $B_i$ の行列が、[平均傾きのframe条件](#def-rhp19-frame) を満たす $A_i$ の最初の $D$ 行に一致するとする。
>
> $A_i$ の行数を $m=D+D_1$、$D_1\ge0$ とする。$0\le\delta<1$ について

$$
(1-\delta)m\le D
$$

> とする。
>
> $\Delta=\sum_i d_i$ とし、実数 $s,u,H$ が $u,H\ge0$ および

$$
s\Delta\le\sum_i d_i(\mu(N_i)-h_i),
$$

$$
\mu_{\max}(N_i)-h_i\le s+u,\qquad
s-\mu_{\min}(C)\le H
$$

> を満たすとする。このとき

$$
\mu(C)\ge s-
\frac{4\Lambda(u,H)+(\eta+4\sqrt e)H}{1-\delta}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各入力の高い傾きの部分を選び、像の最小傾きを評価する。それらは出力の同じ閾値以上の段に入る。捨てた入力の割合から出力の階数欠損を求め、不足分を積分する。

<!-- proof-start -->
### 証明

$\tau\in[0,H]$ を固定し、$N_i^\tau=(N_i)_{\ge s-\tau+h_i}$ とする。$N_i$ の傾き列を $x_{ij}$ とし、$y_{ij}=x_{ij}-h_i$ と置く。第2節で示したように、[飽和完全列における次数の加法性](../RHP18/index.md#thm-rhp18-degree-additivity) を各段に適用して

$$
\sum_{i,j}y_{ij}=\sum_i d_i(\mu(N_i)-h_i)\ge s\Delta.
$$

また $y_{ij}\le s+u$。 [傾きの下側割合と積分](#lem-rhp19-tail) をこの $\Delta$ 個の値に適用すると、$\varepsilon(\tau)=u/(u+\tau)$（$u=0$ なら0）として

$$
\sum_i(d_i-\operatorname{rk}N_i^\tau)\le\varepsilon(\tau)\Delta.
$$

$B_i(N_i^\tau)\ne0$ なら、第2節のフィルトレーションの性質と [像の最小傾き不等式](#thm-rhp19-image-slope) から

$$
\mu_{\min}(B_i(N_i^\tau))
\ge \mu_{\min}(N_i^\tau)-h(B_i)
\ge s-\tau.
$$

従ってその像は $C_\tau=C_{\ge s-\tau}$ に入る。零の像も含めて $M_\tau=\sum_i B_i(N_i^\tau)\subset C_\tau$。

一つの複素素点で $N_i^\tau$ の張る空間を基底変換した部分空間 $U_i$ とする。$K$ 上の基底の線形独立性は非零小行列式が埋め込み後も非零であることから保存され、$\dim_{\mathbb C}U_i=\operatorname{rk}N_i^\tau$ となる。同じ理由で $M_\tau$ の複素化の次元は $\operatorname{rk}M_\tau$。

最初の $D$ 座標への射影を $p$、$E=\sum_i A_i(U_i)$ とすると、$p(E)$ は $M_\tau$ の座標空間に含まれる。$\ker p$ は $D_1$ 次元なので

$$
\dim E\le\operatorname{rk}M_\tau+D_1.
$$

[frame条件による部分像の階数欠損評価](#lem-rhp19-frame-corank) を用いると

$$
\begin{aligned}
D-\operatorname{rk}C_\tau
&\le D-\operatorname{rk}M_\tau\\
&\le m-\dim E\\
&\le (\eta+4\varepsilon(\tau)+4\sqrt e)m.
\end{aligned}
$$

$m\le D/(1-\delta)$ を代入する。$C$ の傾き列を $z_1,\ldots,z_D$ とすると、閾値未満の個数は $D-\operatorname{rk}C_\tau$、各 $z_k\ge s-H$ である。再度 [傾きの下側割合と積分](#lem-rhp19-tail) を適用し、$\min(1,w)\le w$ を使う。

$$
\begin{aligned}
\mu(C)&\ge s-\frac{1}{1-\delta}
\int_0^H(\eta+4\varepsilon(\tau)+4\sqrt e)\,d\tau\\
&=s-\frac{(\eta+4\sqrt e)H+4\Lambda(u,H)}{1-\delta}.
\end{aligned}
$$

$u=0$ の場合は $\varepsilon(\tau)=0$ と定義したので、その項の積分 $\Lambda(0,H)$ は0となる。ただし $\eta+4\sqrt e$ の項は一般には残る。分母 $u+\tau$ の零点を扱う必要はない。
<!-- proof-end -->

入力の傾きがすべて高さ補正後に $s$ と一致し、frameが完全なら $u=e=\eta=0$ となり、$H$ が大きくても $\mu(C)\ge s$ である。逆に、出力の最小傾きに下限がない場合は、少数の方向の極端な低傾きが平均を押し下げる。

## 6. 素数の利得を平均の上界へ変える

原資料の §13 では保型形式の格子を $R$ とし、その張る $K$ ベクトル空間を $R_K=KR$ と書く。$\operatorname{Hom}_K(R_K,K)$ は $R_K$ から $K$ への $K$ 線形写像の空間である。その中で $R$ に対して整数環値を取る写像全体を代数的双対格子 $C=R^\vee$ とする。具体的には

$$
R^\vee=\{\ell\in\operatorname{Hom}_K(R_K,K):\ell(R)\subset O\}
$$

である。各素点では線形汎関数の作用素ノルムを使う。この構成は実Euclid空間内の整数内積による双対とは異なり、整数環 $O$ に値を取る $K$ 線形汎関数を対象とする。

古典的傾き理論の双対性により $\mu(R^\vee)=-\mu(R)$、$\mu_{\min}(R^\vee)=-\mu_{\max}(R)$ となる。例えば階数1の自由格子で基底の長さが $c$ なら双対基底は長さ $1/c$ となり、傾きの符号が反転する。

[RHP17のほぼ直交性からの二乗平均評価](../RHP17/index.md#prop-rhp17-bessel-frame-estimate) が適用でき、規格化された圧縮後の行列の最初の $D$ 行が周期写像を可逆基底変換した行列と一致するなら、同命題の結論から

$$
e=2e_0,\qquad \eta=5\sigma+3\sqrt{\delta'}
$$

と選べる。ここでは RHP17 の出力次元を本講の $m$ と読み替え、圧縮後の規格化行列を $A_i$ として重みを1に取る。同命題の仮定（非対角評価、対角評価、次元比較、全列数と制限割合）を全て引き継ぐ。特に

$$
\sqrt{e_0}\le\sigma/2\le1/40,\qquad
e=2e_0\le1/800\le1/4
$$

であり、$\eta\ge0$ と合わせてframe条件の誤差の範囲を満たす。

さらに整数性、写像の高さ上界、$H\ge s+\mu_{\max}(R)$ が必要である。$s$ を階数加重平均そのものとし、

$$
u=\max_i(\mu_{\max}(N_i)-h_i)-s
$$

とすれば、最大傾きは全体の傾き以上なので $u\ge0$。[frameによる平均傾き不等式](#thm-rhp19-mean-slope) の誤差は

$$
E_3=\frac{4\Lambda(u,H)+(5\sigma+3\sqrt{\delta'}+4\sqrt{2e_0})H}{1-\delta}.
$$

したがって $s-E_3\le-\mu(R)$。ここまでが原資料の会計条件 A3 への還元である。行列の実現・ほぼ直交性・局所整数性が成立すること自体は傾き理論から従わない。

整除性の利得を明示するため、自由な基準格子 $M_i$ を取る。正整数 $a_i=\prod_p p^{k_{ip}}$（有限積、指数は非負整数）について $B_i(M_i)\subset a_i C$ が分かっているとする。このとき $N_i=a_i^{-1}M_i$ とすれば $B_i(N_i)\subset C$ である。計量を変えず格子だけを拡大したので高さ $h(B_i)$ は変わらない。

<a id="prop-rhp19-prime-budget"></a>

<!-- formal-statement-start -->
> **命題（整除性の平均利得の上界）**
>
> [frameによる平均傾き不等式](#thm-rhp19-mean-slope) の仮定を満たす $N_i=a_i^{-1}M_i$ を考える。各 $a_i$ は正整数、$M_i$ は自由な正階数Hermitian格子で、計量は各 $N_i$ と $M_i$ が張る共通のベクトル空間上で固定する。
>
> $s$ を高さ補正後の階数加重平均とし、同定理の誤差を $E_3$ と書く。このとき

$$
\frac{2}{\Delta}\sum_i d_i\sum_p k_{ip}\log p
\le \mu(C)-\frac1\Delta\sum_i d_i(\mu(M_i)-h_i)+E_3.
$$
<!-- formal-statement-end -->

### 証明の見取り図

格子拡大の指数を素数ごとに数え、その対数を傾きの増分に変換する。平均傾き不等式で全体を抑える。

<!-- proof-start -->
### 証明

$M_i$ の自由基底を $d_i$ 本選ぶ。剰余類の対応

$$
a_i^{-1}M_i/M_i\longrightarrow M_i/a_iM_i,
\qquad [x]\longmapsto[a_ix]
$$

は代表元の選択によらず、逆写像は $[y]\mapsto[a_i^{-1}y]$ である。自由基底の座標を用いると後者は $(O/a_iO)^{d_i}$ に同型である。

[整数基底の存在](../../ANF/ANF1/index.md#thm-anf1-integral-basis) により $O$ の加法群は $\mathbb Z^n$ だから、$O/a_iO$ の各整数座標は $a_i$ 通りであり、商全体の位数は $a_i^{nd_i}$ である。

[Arakelov次数の基底独立性](../RHP18/index.md#thm-rhp18-degree-independence) により

$$
\widehat{\deg}(N_i)-\widehat{\deg}(M_i)=nd_i\log a_i.
$$

従って本講の規格化では

$$
\mu(N_i)=\mu(M_i)+2\log a_i
=\mu(M_i)+2\sum_p k_{ip}\log p.
$$

これを $s=\Delta^{-1}\sum_i d_i(\mu(N_i)-h_i)$ に代入し、[frameによる平均傾き不等式](#thm-rhp19-mean-slope) の $s\le\mu(C)+E_3$ から基準傾きの平均を引く。
<!-- proof-end -->

例えば $K=\mathbb Q(i)$、$C=M=O$、標準計量、$B(x)=3x$ とする。$N=3^{-1}O$ に拡大すると $\mu(N)=2\log3$、$h(B)=2\log3$ で補正後の傾きは0。行列を重み $1/9$ で規格化すれば $e=\eta=0$、$u=H=\delta=0$。利得と無限素点での伸びがちょうど相殺する。

本物の構成では [局所鎖の周期付値への移送](../RHP12/index.md#prop-rhp12-period-transfer) のように整除性が素数和を供給し、周期の無限素点での高さ、格子の傾き、frameの誤差を別々に抑える。[Arakelov理論からの解説 §2.3、§4.3](https://hexagonmath.org/pdf/2611.00833v1) では双対側ではなく評価写像側から同じ構造を記述する。双対化すると最小・最大傾きが逆転し、評価写像の有限素点での負の高さはここでの格子拡大の正の利得に対応する。零点評価は多くの評価条件を課したとき残る空間の次元を制御する役割、算術的Hilbert–Samuel型評価は格子の傾きの数量的な下界を供給する役割を持つ。後者の実際の定数と周期の高さを本講の線形代数だけで得たことにはならない。

## 7. 演習

### Level A

<a id="ex-rhp19-a1"></a>

#### A1. 規格化と作用素ノルム

- Level: A

$K=\mathbb Q(i)$、標準計量の $O^2$ 上の写像 $B=\operatorname{diag}(3,2)$ の高さと像の傾きを求めよ。

<!-- solution-start -->
長さの比の二乗は $(9|x|^2+4|y|^2)/(|x|^2+|y|^2)\le9$ で第1方向に等号。$n=2$、複素素点は一つだから [無限素点での写像の高さ](#def-rhp19-map-height) は $\log9=2\log3$。像の基底は $(3,0)^T,(0,2)^T$ なのでGram行列は $\operatorname{diag}(9,4)$、両埋め込みで行列式36。[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) は自由基底を用いて $-\tfrac12(2\log36)=-\log36$。規格化傾きは

$$
\mu(B(O^2))=\frac{2(-\log36)}{2\cdot2}=-\log6.
$$

元の傾きは0なので $-\log6\ge-2\log3$（$6\le9$）となり、[像の最小傾き不等式](#thm-rhp19-image-slope) の単射の場合の評価を確認できる。
<!-- solution-end -->

<a id="ex-rhp19-a2"></a>

#### A2. frameの方向の偏り

- Level: A

$m=2$、$A_1=A_2=(1,0)^T$、$\gamma_i=1$ の最小の $e,\eta$ を求めよ。

<!-- solution-start -->
各 $A_i^*A_i=1$ なので [平均傾きのframe条件](#def-rhp19-frame) の第1条件は $e=0$ で成立。ここでは $\Delta=2$ であり、左辺が0なのでこれが最小である。$Q=\operatorname{diag}(2,0)$ だから跡2、二乗の跡4。第2条件は $4\le(1+\eta)4/2$、すなわち $\eta\ge1$。最小値は1。像の次元は1で、第1条件だけでは全空間を張れない。
<!-- solution-end -->

<a id="ex-rhp19-a3"></a>

#### A3. 下側割合

- Level: A

100個の実数の平均が5以上、最大が6以下のとき、2未満の値は最大何個まで許されるか。補題の上界と厳密不等号の効果を答えよ。

<!-- solution-start -->
$s=5,u=1,\tau=3$ を [傾きの下側割合と積分](#lem-rhp19-tail) に代入すると個数は $100/(1+3)=25$ 以下。ただし25個が厳密に2未満なら和は $25\cdot2+75\cdot6=500$ より厳密に小さくなり、平均5以上に反する。24個を $1.9$、残り76個を6とすれば和は $45.6+456=501.6$ なので24個は実現できる。
<!-- solution-end -->

<a id="ex-rhp19-a4"></a>

#### A4. 積分で不足分を測る

- Level: A

$s=4,H=3$、傾き列 $(1,3,4,6)$ の閾値未満の個数を求め、積分した不足分と平均を比較せよ。

<!-- solution-start -->
$0\le\tau<1$ なら1と3の二つ、$1\le\tau<3$ なら1の一つ、$\tau=3$ なら0。個数の積分は $2\cdot1+1\cdot2=4$。 [傾きの下側割合と積分](#lem-rhp19-tail) から平均は $4-4/4=3$ 以上。実際の平均は $(1+3+4+6)/4=3.5$。6の超過分2を下界では捨てたため差が $2/4$ 生じる。
<!-- solution-end -->

### Level B

<a id="ex-rhp19-b1"></a>

#### B1. 非単射と商計量

- Level: B

標準計量の $O^2$ に対して $B(x,y)=x+y$ を標準計量の $O$ へ写す。作用素ノルム、核による商の基底の長さ、像の傾きを計算し、商に対する単射評価を確認せよ。$K=\mathbb Q(i)$ とする。

<!-- solution-start -->
$|x+y|^2\le2(|x|^2+|y|^2)$ で $x=y\ne0$ に等号。従って $h(B)=\log2$。

核は $(t,-t)$ の直線で、商は和 $x+y$ で $K$ と同一視できる。和1の代表元は $(1/2+t,1/2-t)$ であり、長さの二乗は

$$
|1/2+t|^2+|1/2-t|^2=1/2+2|t|^2
$$

なので最小値は $1/2$ である。

商格子は $O$ で基底の長さは $1/\sqrt2$、傾きは $\log2$。像は標準計量の $O$ で傾き0。

誘導単射の長さ比は $\sqrt2$、よって [像の最小傾き不等式](#thm-rhp19-image-slope) の単射評価で $0=\log2-\log2$ が成立する。核で割らず元の階数2の行列式を取る方法は使えない。
<!-- solution-end -->

<a id="ex-rhp19-b2"></a>

#### B2. 余分な行と階数

- Level: B

$m=5,D=4$、$A_1=I_5$、重み1とする。$U_1$ を最初の3座標の空間とする。frame誤差、列の欠損率、最初の4行への射影後の像の次元、定理の欠損上界を求めよ。

<!-- solution-start -->
$A_1^*A_1=Q=I_5$、跡5、二乗の跡5なので $e=\eta=0$。$d_1=5$、欠損2なので $\varepsilon=2/5$。$E=U_1$ は3次元、射影後も3次元なので出力欠損は $4-3=1$。$\delta=1/5$ なら $(1-\delta)m=4$。 [frame条件による部分像の階数欠損評価](#lem-rhp19-frame-corank) と第5節の射影比較から上界は $4(2/5)\cdot4/(4/5)=8$。これは自明な上界4より緩い。誤差が大きい場合は評価が有効とは限らないことも分かる。
<!-- solution-end -->

<a id="ex-rhp19-b3"></a>

#### B3. 誤差の尺度

- Level: B

$u\le U$、$U\ge b>0$、$H=Xb$、$X\ge1$、$\delta\le1/2$ とする。$5\sigma=5/X$、$3\sqrt{\delta'}+4\sqrt{2e_0}\le1/X$ なら第6節の誤差が $8U\log(1+X)+12b$ 以下と示せ。

<!-- solution-start -->
$\Lambda(u,H)$ は積分表示から $u$ について非減少なので

$$
\Lambda(u,H)\le U\log(1+H/U)\le U\log(1+X).
$$

第2項の係数は $6/X$ 以下、従って $H=Xb$ を掛けると $6b$ 以下である。分母 $1-\delta\ge1/2$ を用いると

$$
E_3\le2(4U\log(1+X)+6b).
$$

これで主張が従う。$u=0$ も $\Lambda(0,H)=0$ の規約で含まれる。
<!-- solution-end -->

<a id="ex-rhp19-b4"></a>

#### B4. frameがない場合の反例

- Level: B

$K=\mathbb Q(i)$、標準計量の $N_1=N_2=O$ から、基底長さ $1,100$ の直交格子 $C=O^2$ の第1方向へ単位列で写す。補正後の平均 $s$、$u$、$\mu(C)$ を求めよ。なぜ誤差0の平均傾き不等式は適用できないか。

<!-- solution-start -->
各入力の傾き0、写像の作用素ノルム1で高さ0だから $s=u=0$。各埋め込みでGram行列は $\operatorname{diag}(1,10000)$、次数は $-\log10000$。従って $\mu(C)=-\log100$ より $\mu(C)<s$。出力の正規直交座標でも両列は同じ第1方向であり、重みを正数 $\gamma_1,\gamma_2$ とすると $Q$ の固有値は $\gamma_1+\gamma_2,0$。跡の二乗と二乗の跡が等しいため $\eta\ge1$ が必要。誤差0というframe条件を失ったことが平均比較を壊した。
<!-- solution-end -->

### Level C

<a id="ex-rhp19-c1"></a>

#### C1. 二つの素数の利得と誤差会計

- Level: C

$K=\mathbb Q(i)$、$C=O^2$ に標準計量を入れ、$M_1=M_2=O$ にも標準計量を入れる。$B_1(x)=(6x,0),B_2(x)=(0,10x)$、$N_1=6^{-1}O,N_2=10^{-1}O$ とする。整数性、各傾きと高さ、適切な重みによるframe条件、平均傾き不等式と利得の上界を順に確認せよ。

<!-- solution-start -->
$B_1(N_1)=Oe_1,B_2(N_2)=Oe_2$ なので整数性が成立。$a_1=6,a_2=10$ で格子拡大の指数は $36,100$。第1節の規格化で $\mu(N_1)=2\log6,\ \mu(N_2)=2\log10$。写像のノルムは6と10だから $h_1=2\log6,\ h_2=2\log10$ が高さに等しい。入力の階数は1なので最大・最小傾きは全体の傾きと一致し、補正後の傾きはいずれも0。よって $\Delta=2,s=u=0$。

出力 $O^2$ は半安定である。実際、$O=\mathbb Z[i]$ では複素数の実部・虚部を最も近い整数に丸めることで、除法の余りのノルム（絶対値の二乗）を除数のノルムより小さくできる。従ってEuclidの互除法で最大公約元を求められる。

任意の階数1の係数部分空間で、分母を払い座標の最大公約元を除けば、原始ベクトル $(a,b)$ が得られる。互除法から $ra+sb=1$ となる $r,s\in O$ が存在する。従って $t(a,b)\in O^2$ なら $t=r(ta)+s(tb)\in O$ であり、飽和部分格子はこのベクトルで生成される。

その長さは $\sqrt{|a|^2+|b|^2}\ge1$。従って [Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) と本講の規格化によれば、その傾きは $-\log(|a|^2+|b|^2)\le0$、全体の傾きは0である。階数1の飽和部分格子 $P$ に対し [次数の加法性](../RHP18/index.md#thm-rhp18-degree-additivity) から

$$
0=2\mu(C)=\mu(P)+\mu(C/P)
$$

なので $\mu(C/P)\ge0$。零部分格子による商 $C$ は傾き0だから、[最小傾きの定義](#def-rhp19-extreme-slopes) により $\mu_{\min}(C)=0$、$H=0$ と取れる。

標準座標の行列は $A_1=(6,0)^T,A_2=(0,10)^T$。重みを $1/36,1/100$ とすれば各規格化Gram行列は1、$Q=I_2$。 [平均傾きのframe条件](#def-rhp19-frame) は $e=\eta=0$、余分な行がないので $\delta=0$。 [frameによる平均傾き不等式](#thm-rhp19-mean-slope) の誤差 $E_3$ は0、結論は $0\ge0$。

[整除性の平均利得の上界](#prop-rhp19-prime-budget) の左辺は

$$
\frac{2}{2}(\log2+\log3+\log2+\log5)=\log60.
$$

右辺は $\mu(C)=0$、基準傾き0、高さの平均 $(2\log6+2\log10)/2=\log60$、誤差0なので同じく $\log60$。素数2は両方の格子に寄与し、重複を消してはいけない。これは局所利得の正符号と高さの負補正が一致するモデルである。
<!-- solution-end -->

## 8. 参照資料と次の問い

- J. Adriazola, [The Alpöge Proof of the Riemann Hypothesis, §13](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec13_frame.tex), 2026-11-24固定版。古典的傾き理論の文献は同節の Stuhler、Grayson、Bost、Gaudron を参照。
- [An Arakelov-theoretic perspective on the Alpöge–Claude argument on RH](https://hexagonmath.org/pdf/2611.00833v1), 2026-11-22付、§2.3、§4.3–4.4。評価写像側の平均傾き不等式と零点評価・算術的Hilbert–Samuel型評価の役割。

次講では、ここで上界として与えた無限素点の高さをtheta核と周期写像についてどう評価するかを考える。
