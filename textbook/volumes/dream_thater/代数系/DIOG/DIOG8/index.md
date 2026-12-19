# DIOG8 Hermitian格子とArakelov次数

これまで高さは点の座標を局所的に測り、それらを数体全体で足し合わせて作りました。今度は複数のベクトルを同時に測ることを考えます。例えば整数格子の基底が $(2,0),(0,3)$ なら基本領域の面積は6です。しかし同じ整数格子でも長さを測る計量を変えると面積は変わります。格子そのものの算術的情報と、無限素点での計量を統合する量がArakelov次数です。

対数は底2です。数体 $K$ の次数を $n=[K:\mathbb Q]$、実埋め込みの数を $r_1$、複素共役対の数を $r_2$ とし、$n=r_1+2r_2$ とします。[整数環](../../ANF/ANF1/index.md#def-anf1-ring-of-integers)を $R=\mathcal O_K$ と書きます。

## 1. 整数加群に長さを入れる

[ANF5のMinkowski埋め込み](../../ANF/ANF5/index.md#def-anf5-minkowski-embedding) では、各実埋め込み $\sigma$ と各複素共役対の一方 $\tau$ を取って $K$ を $\mathbb R^{r_1}\times\mathbb C^{r_2}$ に写しました。今回は $K^r$ を同じ方法で実空間へ写し、各埋め込みの先に長さを測る内積を置きます。

整数環上の有限生成加群 $M$ を $K$ ベクトル空間 $V$ の部分加群とし、$K$ 係数で生成すると $V$ 全体になるとします。これが整数構造です。$V$ の次元 $r>0$ が加群の階数です。無限素点 $\sigma$ ごとに、実または複素の空間 $V_\sigma=V\otimes_{K,\sigma}K_\sigma$ を取ります。ここで $K_\sigma$ は実素点では $\mathbb R$、複素素点では $\mathbb C$ です。

各素点で基底 $e_1,\ldots,e_r$ を選び、内積を第一変数について共役線形、第二変数について線形とします（実素点では共役は恒等写像です）。Gram行列 $G_\sigma=(\langle e_i,e_j\rangle_\sigma)_{i,j=1}^r$ は基底ベクトル同士の内積を並べた行列です。ベクトルの座標列を $z=(z_i)_i$、$w=(w_j)_j$ と書くと、内積の線形性から

$$
\left\langle\sum_i z_i e_i,\sum_j w_j e_j\right\rangle_\sigma
=\sum_{i,j}\overline{z_i}w_j\langle e_i,e_j\rangle_\sigma
=z^*G_\sigma w.
$$

ここで $z^*$ は共役転置です。逆にこの式で内積を作るには、共役対称性と正定値性を確かめればよいことが分かります。実素点では正定値対称行列、複素素点では正定値Hermitian行列（共役転置が自分に等しい行列）を用い、$z^*G_\sigma z>0$ が非零 $z$ で成立するようにします。複素共役のもう一方では共役された行列を使う規約です。これにより長さは $\|z\|_\sigma=\sqrt{z^*G_\sigma z}$ となります。

この組は[RHP18の数体上のHermitian格子](../../RHP/RHP18/index.md#def-rhp18-hermitian-lattice)です。全複素埋め込みを使う表現では、実埋め込みについて共役不変な実部分空間を取り、非実埋め込みでは共役対の一方を選びます。残りの計量は共役条件で決まるので、同じ情報を表しています。以下、この格子を $\overline M$ と書きます。

**例**：$K=\mathbb Q,\ V=\mathbb Q^2,\ M=\mathbb Z^2$ とし、唯一の無限素点で $G=\operatorname{diag}(4,9)$ とします。$\operatorname{diag}$ は指定した値を対角に並べ、非対角成分を0とした行列です。

$M$ は二つの標準整数ベクトルで有限生成され、それらは $V$ の $\mathbb Q$ 基底です。上の座標表示で内積は

$$
\langle (a,b),(c,d)\rangle=4ac+9bd
$$

となり、対称かつ双線形です。非零の実ベクトル $(a,b)$ に対し $4a^2+9b^2>0$ なので正定値です。

複素素点はなく、実埋め込みでの複素化のGram行列は実成分なので共役条件も満たします。長さは標準基底でそれぞれ2と3です。

整数構造が本当に実空間の格子になることも確かめましょう。$M$ から $K$ 基底 $e_1,\ldots,e_r$ を選び、$N=\bigoplus_i Re_i$ とします。$M$ の有限生成元の基底座標は $K$ に属し、共通の正整数 $a$ を掛ければすべて $R$ に入ります。従って
$$
N\subseteq M\subseteq a^{-1}N.
$$
[整数環のMinkowski格子](../../ANF/ANF5/index.md#thm-anf5-ideal-covolume)を $r$ 個直積にしたものが $N$ の像です。階数は $nr$ で、$a^{-1}N/N$ は有限です。従って $M$ の像も離散で実空間を張る全階数格子です。$M$ 自身が $R$ 上の自由加群であることは仮定していません。

## 2. 共体積を次数に変える

実空間
$$
W=\prod_{\sigma\ {\rm real}}V_\sigma
\times\prod_{\tau\ {\rm complex}}V_\tau
$$
に実内積を入れます。実素点の内積と複素素点の内積の実部を足し合わせる規約とします。その長さの二乗は各素点の長さの二乗の和です。これに対応するEuclid体積で $M$ の像の基本領域を測り、$\operatorname{vol}(\overline M)$ と書きます。[格子の共体積の基底不変性](../../NDA/NDA3/index.md#prop-nda3-covolume-independent) により整数基底に依存しません。

標準計量を持つ $R$ 自身にも共体積があります。[整数環とイデアルの共体積](../../ANF/ANF5/index.md#thm-anf5-ideal-covolume) による値を $c_K$ とします。
$$
c_K=2^{-r_2}\sqrt{|D_K|}.
$$
$D_K$ は[数体の判別式](../../ANF/ANF2/index.md#def-anf2-field-discriminant)です。何も計量を変えていない $R^r$ の共体積は $c_K^r$ なので、これを基準に比を取ります。共体積が小さければ次数が大きくなるよう、対数に負号を付けます。

[RHP18のArakelov次数](../../RHP/RHP18/index.md#def-rhp18-arakelov-degree)は、整数構造の指数と各埋め込みのGram行列から定義されます。本講では自然対数の値を $\ln 2$ で割った底2の値を $\widehat{\deg}(\overline M)$ とします。第1節で選んだ自由部分加群 $N=\bigoplus_i Re_i$ に対し、指数 $I=|M/N|$ は剰余類の個数です。実埋め込みを一度、非実埋め込みを共役対ごとに二度数えるので、次数公式は

$$
\widehat{\deg}(\overline M)=
\log_2 I-\frac12\sum_{\sigma\ {\rm real}}\log_2\det G_\sigma
-\sum_{\tau\ {\rm complex}}\log_2\det G_\tau.
$$

ここで $G_\sigma$ は $N$ を生成する $K$ 基底に関するGram行列です。正定値性によって行列式は正なので対数が定義されます。数体を越えた比較には、さらに数体次数で割った量が便利です。

<a id="def-diog8-degree"></a>

<!-- formal-statement-start -->
> **定義（数体次数で正規化したArakelov次数）**
>
> 数体 $K$ 上の階数 $r>0$ のHermitian格子 $\overline M$ の底2によるArakelov次数を $\widehat{\deg}(\overline M)$ とする。正規化次数を
>
$$
\deg_{\rm norm}(\overline M)
=\frac{\widehat{\deg}(\overline M)}{[K:\mathbb Q]}
$$
> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog8-degree -->
**定義の確認**：先の $\mathbb Q$ 上の格子では標準基底が整数構造を生成するので $N=M$、$I=1$ です。第1節で正定値性まで確かめたGram行列の行列式は $4\cdot9=36$ です。[Arakelov次数の定義](../../RHP/RHP18/index.md#def-rhp18-arakelov-degree) を実素点一つに適用すると

$$
\widehat{\deg}(\overline M)=\log_2 1-\frac12\log_2 36=-\log_2 6.
$$
数体次数は1なので正規化次数も $-\log_2 6$ になります。
<!-- definition-example-end -->

<a id="ref-diog8-covolume"></a>

### 共体積からの計算

$M$ 内の $K$ 基底 $e_i$ が生成する自由部分加群を $N$、指数を $I=|M/N|$ とします。[Arakelov次数の定義](../../RHP/RHP18/index.md#def-rhp18-arakelov-degree)で全埋め込みの和を実埋め込みと非実共役対に分けると、
$$
\widehat{\deg}(\overline M)=
\log_2 I
-\frac12\sum_{\sigma\ {\rm real}}\log_2\det G_\sigma
-\sum_{\tau\ {\rm complex}}\log_2\det G_\tau.
$$
ここで $G_\sigma$ は選んだ基底に関する内積行列です。[RHP18の次数の基底独立性](../../RHP/RHP18/index.md#thm-rhp18-degree-independence)に対応する共体積の計算を確認します。まず自由部分加群の共体積を求め、複素方向では実次元が二倍であることを使い、最後に指数で割ります。

既に $N\subseteq M\subseteq a^{-1}N$ を示したので $I$ は有限です。標準計量において $N$ の像は $r$ 個の整数環格子の直積で共体積 $c_K^r$ です。

実素点で内積行列 $G$ を使うとき、正定値性から計量に関するGram–Schmidtの操作が可能です。基底から既に作った直交規格化ベクトル $u_i$（$i<j$）への成分を除きます。
$$
v_j=e_j-\sum_{i<j}\langle u_i,e_j\rangle u_i.
$$
$v_j$ は基底の一次独立性により非零です。正の長さで割り、$u_j=v_j/\|v_j\|$ とします。

元の基底座標から規格化基底座標への変換行列を $T$ とします。すなわち $e_j=\sum_i u_iT_{ij}$ です。規格化基底では $\langle u_i,u_k\rangle=\delta_{ik}$（$i=k$ なら1、そうでなければ0）なので、実の場合は

$$
G_{jk}=\langle e_j,e_k\rangle=\sum_i T_{ij}T_{ik}.
$$

従って
$$
G=T^{\mathsf T}T,\qquad
(\det T)^2=\det G.
$$
従って体積倍率は $|\det T|=\sqrt{\det G}$ です。

複素素点でも同じ直交化を使います。内積は第一変数で共役線形、第二変数で線形なので、上の射影係数はそのまま使えます。座標変換行列は $G=T^*T$ を満たします。直交化の順序から $T$ は上三角行列で、対角成分 $t_{jj}=\|v_j\|$ は正の実数です。複素成分を実部・虚部の順に並べると、実行列はブロック上三角で、対角ブロックは $t_{jj}I_2$ です。従って実体積倍率は $\prod_j t_{jj}^2=|\det T|^2=\det G$ です。従って
$$
\operatorname{vol}(\overline N)=c_K^r
\prod_{\sigma\ {\rm real}}\sqrt{\det G_\sigma}
\prod_{\tau\ {\rm complex}}\det G_\tau.
$$
指数 $I$ は $M$ の $N$ による剰余類数です。$M$ の基本領域を $I$ 個の剰余類代表で平行移動すれば、境界を半開に取ることで $N$ の基本領域が得られます。よって $\operatorname{vol}(\overline N)=I\operatorname{vol}(\overline M)$ です。

この二式で共体積を表し、対数の積を和に直すと、
$$
-\log_2\frac{\operatorname{vol}(\overline M)}{c_K^r}
=\widehat{\deg}(\overline M).
$$
これは先ほどの次数公式と一致します。共体積が基底によらないので、右辺の指数と計量の組合せも基底によらない値です。特に最初の実格子では共体積6、基準共体積1なので次数は $-\log_2 6$ と再確認できます。

特に自由加群で基底が整数構造全体を生成すると $I=1$ です。例えば $K=\mathbb Q(i)$ では $c_K=1$ です。$M=R$ の複素計量で $\|z\|=3|z|$ とすると $G=(9)$ なので次数は $-\log_2 9=-2\log_2 3$、正規化次数は $-\log_2 3$ です。複素方向を実一次元と誤解すると次数が半分になってしまいます。

非零整イデアル $\mathfrak a\subset R$ を階数1の加群とし、各無限素点の長さを $t_\sigma|z|$（$t_\sigma>0$）とします。[イデアルの共体積](../../ANF/ANF5/index.md#thm-anf5-ideal-covolume)で標準計量の共体積は $c_K N(\mathfrak a)$ です。ここで $N(\mathfrak a)=|R/\mathfrak a|$ です。実方向と複素方向をそれぞれ $t_\sigma,t_\tau^2$ 倍するので
$$
\widehat{\deg}(\overline{\mathfrak a})
=-\log_2 N(\mathfrak a)
-\sum_{\sigma\ {\rm real}}\log_2 t_\sigma
-2\sum_{\tau\ {\rm complex}}\log_2 t_\tau.
$$
底2の規約では、自然対数で定義した次数を $\ln 2$ で割った値に相当します。さらに $n$ で割る正規化は [素点ごとの局所重み](../DIOG1/index.md#def-diog1-place-weight) の無限素点の重み $1/n,2/n$ と対応します。

## 3. 階数あたりの次数

次数は格子の階数によって増減するので、異なる階数の格子を比べるには一階数あたりの値が必要です。数体の次数による正規化も同時に行います。

[RHP18のHermitian格子の傾き](../../RHP/RHP18/index.md#def-rhp18-slope)は次数を階数で割った量で、同講では数体次数でも割った正規化傾きが導入されています。本講の $\mu$ は、その正規化傾きを底2に換算した量です。
$$
\mu(\overline M)=\frac{\widehat{\deg}(\overline M)}{[K:\mathbb Q]r}.
$$

**例**：$\mathbb Q$ 上の $M=\mathbb Z^2$ に対し $G=\operatorname{diag}(1/4,4)$ とします。非零の $(a,b)$ に対し $a^2/4+4b^2>0$ なので正定値です。階数2、行列式1なので次数0、傾き0です。

一方、第一軸の部分加群 $\mathbb Z(1,0)$ は階数1、基底の長さは $1/2$ なので次数1、傾き1です。全体の傾きは部分加群の傾きを上から抑えるとは限りません。

二つの格子の直和に各素点で直交和の計量を入れると、基本領域も直積になります。従って共体積の積と基準値 $c_K^{r+s}=c_K^rc_K^s$ から次数は加法的で、傾きは階数による重み付き平均になります。

## 4. 短い非零ベクトルが存在する理由

傾きが大きいということは、基準に比べて格子の基本領域が小さいということです。小さい領域なら短い非零格子点を見つけやすくなります。定量的にどの程度の短さを保証できるかを求めます。

<a id="thm-diog8-short-vector"></a>

<!-- formal-statement-start -->
> **定理（傾きによる短いベクトル評価）**
>
> 数体 $K$ 上の階数 $r>0$ の Hermitian 格子 $\overline M$ を取る。$n=[K:\mathbb Q]$、$N=nr$ とし（この節の $N$ は実次元）、無限素点の長さの二乗の和の平方根を $\|x\|_W$ とする。$c_K=2^{-r_2}\sqrt{|D_K|}$ は標準計量の整数環の共体積、$\mu(\overline M)=\widehat{\deg}(\overline M)/(nr)$ は底2の正規化傾きとする。このとき非零 $x\in M$ が存在して
>
$$
\|x\|_W\le \sqrt{N}\,c_K^{1/n}2^{-\mu(\overline M)}
$$
> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

実次元 $N$ の直交座標に立方体を置き、その体積を格子の共体積の $2^N$ 倍に選びます。凸体定理から非零格子点が得られ、各座標の上限からEuclid長さを評価します。

<!-- proof-start -->
### 証明

$W$ の直交規格化基底を取ると $W$ は $\mathbb R^N$ と等長です。$M$ の像は第1節で示した全階数格子です。$v=\operatorname{vol}(\overline M)>0$、$t=v^{1/N}$ と置き、閉立方体
$$
C=\{(x_1,\ldots,x_N): |x_j|\le t\}
$$
を取ります。この集合は閉、有界、原点対称であり、各座標の区間が凸なので直積も凸です。$t>0$ なので内部を持ちます。体積は $(2t)^N=2^Nv$ です。

[NDA3のMinkowskiの凸体定理](../../NDA/NDA3/index.md#thm-nda3-minkowski) の等号の場合を適用すると、$C$ に非零格子点 $x$ が存在します。各座標の二乗は $t^2$ 以下なので
$$
\|x\|_W^2=\sum_{j=1}^N x_j^2\le Nt^2.
$$
[共体積による次数の計算](#ref-diog8-covolume) と [傾き](../../RHP/RHP18/index.md#def-rhp18-slope) の式を順に解くと
$$
v=c_K^r2^{-\widehat{\deg}(\overline M)}
=c_K^r2^{-nr\mu(\overline M)}.
$$
両辺の $N$ 乗根は $t=c_K^{1/n}2^{-\mu(\overline M)}$ です。長さの上界へ代入して結論を得ます。
<!-- proof-end -->

例えば $\mathbb Q$ 上の $\mathbb Z^2$ に $G=\operatorname{diag}(1/4,4)$ を入れた例では、傾き0なので非零ベクトルの長さが $\sqrt2$ 以下となることを保証します。実際に $(1,0)$ の長さは $1/2$ です。定理は最短ベクトルを特定するアルゴリズムではなく、存在を保証します。また傾きが同じ標準計量の格子では最短長が1なので、傾きだけから最短長を一意に復元することはできません。

ここまでの算術的な整数構造と無限素点の計量の組合せは、後に整数点の探索や補助多項式の係数を制御するときの基礎になります。

## 演習

<a id="ex-diog8-a01"></a>

### DIOG8-A01

- Level: A

$\mathbb Q$ 上の $M=\mathbb Z^2$ に計量 $G=\operatorname{diag}(4,16)$ を入れ、共体積・次数・傾きを求めてください。

<!-- solution-start -->
**詳細解答**

基底の長さは2,4で直交するので共体積は8です。[共体積による次数の計算](#ref-diog8-covolume) で $c_{\mathbb Q}=1$ だから $-\log_2 8=-3$、[傾き](../../RHP/RHP18/index.md#def-rhp18-slope) は $-3/2$ です。
<!-- solution-end -->

<a id="ex-diog8-a02"></a>

### DIOG8-A02

- Level: A

$\mathbb Q$ 上の $M=3\mathbb Z$ に標準計量を入れます。次数と傾きはいくつですか。

<!-- solution-start -->
**詳細解答**

基底3の長さが3で、共体積も3です。$c_{\mathbb Q}=1,n=r=1$ なので [共体積による次数の計算](#ref-diog8-covolume) と [傾き](../../RHP/RHP18/index.md#def-rhp18-slope) はともに $-\log_2 3$ です。
<!-- solution-end -->

<a id="ex-diog8-a03"></a>

### DIOG8-A03

- Level: A

$K=\mathbb Q(i)$、$M=\mathcal O_K$、$\|z\|=2|z|$ のとき次数、正規化次数、傾きを求めてください。

<!-- solution-start -->
**詳細解答**

複素素点一つ、$n=2,r=1$ です。標準基底 $1$ が $M$ を生成するので指数は1です。長さが $2|z|$ であることから内積は $4\overline z w$、行列 $G=(4)$ なので [次数公式](../../RHP/RHP18/index.md#def-rhp18-arakelov-degree) の複素項は $-\log_2 4=-2$ です。正規化次数は $-2/2=-1$、傾きも $-1$ です。
<!-- solution-end -->

<a id="ex-diog8-a04"></a>

### DIOG8-A04

- Level: A

$\mathbb Q$ 上の $M=\mathbb Z^2$ の標準計量について、$N=2\mathbb Z\oplus3\mathbb Z$ を選び、次数公式から次数を求めてください。

<!-- solution-start -->
**詳細解答**

$I=|M/N|=2\cdot3=6$、$N$ の基底で $G=\operatorname{diag}(4,9)$ なので $\det G=36$ です。[次数公式](../../RHP/RHP18/index.md#def-rhp18-arakelov-degree) は $\log_2 6-\frac12\log_2 36=0$ となり、$M$ 自身の標準基底で計算した値と一致します。
<!-- solution-end -->

<a id="ex-diog8-b01"></a>

### DIOG8-B01

- Level: B

全無限素点の長さを一律 $s>0$ 倍したとき、次数と傾きの変化を求めてください。

<!-- solution-start -->
**詳細解答**

実空間の次元は $nr$ なので全方向の長さを $s$ 倍すると共体積は $s^{nr}$ 倍です。[共体積による次数の計算](#ref-diog8-covolume) から新次数は旧次数 $-nr\log_2 s$。これを $nr$ で割ると新傾きは旧傾き $-\log_2 s$ です。複素素点の各方向が実二次元であることが次元 $nr$ に反映されています。
<!-- solution-end -->

<a id="ex-diog8-b02"></a>

### DIOG8-B02

- Level: B

$K=\mathbb Q(i)$、$\mathfrak a=(1+i)$ に標準計量を入れます。整数基底から共体積を求め、次数を計算してください。

<!-- solution-start -->
**詳細解答**

整数環の基底 $1,i$ に掛けると $\mathfrak a$ の基底は $1+i,-1+i$ です。実座標の列は $(1,1),(-1,1)$ なので行列式は $1-(-1)=2$。$c_K=1$ より [共体積による次数の計算](#ref-diog8-covolume) は $-\log_2 2=-1$ です。行列式の絶対値は指数2でもあり、イデアル公式と一致します。
<!-- solution-end -->

<a id="ex-diog8-b03"></a>

### DIOG8-B03

- Level: B

$\mathbb Q$ 上の $M=\mathbb Z^2$、計量 $G=\begin{pmatrix}5&1\\1&1\end{pmatrix}$ に [短いベクトル評価](#thm-diog8-short-vector) を適用し、実際の非零ベクトルを一つ確認してください。

<!-- solution-start -->
**詳細解答**

対称行列であり、座標列 $(a,b)^{\mathsf T}$ に対する二次形式は

$$
5a^2+2ab+b^2=4a^2+(a+b)^2
$$

です。右辺が0なら $a=0$ かつ $a+b=0$ なので $b=0$ です。従って正定値です。

行列式は $5-1=4$ なので、[共体積による次数の計算](#ref-diog8-covolume) と [傾き](../../RHP/RHP18/index.md#def-rhp18-slope) から

$$
\operatorname{vol}(\overline M)=\sqrt4=2,\qquad
\widehat{\deg}(\overline M)=-\log_2 2=-1,\qquad
\mu(\overline M)=-1/2.
$$

[短いベクトル評価](#thm-diog8-short-vector) の上界は $\sqrt2\cdot2^{1/2}=2$ です。$(0,1)$ の長さの二乗は1なので長さ1で上界を満たします。
<!-- solution-end -->

<a id="ex-diog8-c01"></a>

### DIOG8-C01

- Level: C

$\mathbb Q$ 上の $M=\mathbb Z^2$ と計量 $G=\operatorname{diag}(s^2,s^{-2})$（$s>0$）を考えます。次数と傾き、最短非零ベクトルの長さを求め、傾きだけで最短長を下から正に抑えられないことを示してください。

<!-- solution-start -->
**詳細解答**

$s>0$ であり、非零の実座標列 $(a,b)^{\mathsf T}$ に対し $s^2a^2+s^{-2}b^2>0$ です。対称かつ正定値で、行列式は $s^2s^{-2}=1$ なので共体積も1となり、[共体積による次数の計算](#ref-diog8-covolume) と [傾き](../../RHP/RHP18/index.md#def-rhp18-slope) はともに0です。

非零整数対 $(a,b)$ の長さの二乗は
$$
\|(a,b)\|_W^2=s^2a^2+s^{-2}b^2.
$$
$a\ne0$ なら第一項が $s^2$ 以上、$b\ne0$ なら第二項が $s^{-2}$ 以上です。少なくとも一方が成立するため長さは $\min(s,s^{-1})$ 以上です。

二つの基底ベクトルの長さはそれぞれ $s,s^{-1}$ なので、最短長は
$$
\min(s,s^{-1})
$$
です。$s\to0$ とすれば傾きは常に0なのに最短長は0へ近づきます。[短いベクトル評価](#thm-diog8-short-vector) の上界は $\sqrt2$ ですが、逆向きの正の一様下界を意味しません。
<!-- solution-end -->
