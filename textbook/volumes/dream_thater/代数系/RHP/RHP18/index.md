# RHP18 Hermitian格子のArakelov次数と傾き

前提講座：[RHP17 ほぼ直交性と次元評価](../RHP17/index.md)、[ANF4 素イデアルの分解](../../ANF/ANF4/index.md)、[ANF5 Minkowski埋め込み](../../ANF/ANF5/index.md)。

## 1. 次元だけでは見えない整数構造

[RHP17のGram二乗平均による像の次元評価](../RHP17/index.md#prop-rhp17-gram-second-moment) は独立な列の本数を測る。しかし整数の列 $(1,0),(0,1)$ と $(2,0),(0,3)$ はともに二次元を張るのに、後者の整数格子は前者の中で指数6を持つ。計量が変われば同じ整数基底でも長さが変わる。これらをまとめて測りたい。

[数体](../../ANF/ANF1/index.md#def-anf1-number-field) $K$ の[整数環](../../ANF/ANF1/index.md#def-anf1-ring-of-integers)を $O$、次数を $d=[K:\mathbb Q]$ とする。$\Sigma$ は複素数体への全埋め込みの集合で、実埋め込みは一度、非実の共役対は二度数える。[Minkowski埋め込み](../../ANF/ANF5/index.md#def-anf5-minkowski-embedding) では非実の対を一つの複素座標で表したが、ここでは全埋め込みを用いて重みを管理する。

$V$ を階数 $r=\dim_K V$ の $K$ ベクトル空間とする。各埋め込み $\sigma$ で係数を複素数に移した空間を

$$
V_\sigma=V\otimes_{K,\sigma}\mathbb C
$$

と書く。例えば $K$ 基底が $e_1,\ldots,e_r$ なら、$V_\sigma$ はその像 $e_i\otimes1$ を基底とする $\mathbb C^r$ である。以下では像も $e_i$ と略記する。

$v=\sum_i a_i e_i$ の像は $\sum_i\sigma(a_i)e_i$ であり、$\bar\sigma(a)=\overline{\sigma(a)}$ と書く。$V_\sigma$ の元 $x=\sum_i x_i e_i$ に対し、

$$
\bar x=\sum_i\overline{x_i}e_i\in V_{\bar\sigma}
$$

と定める。基底を変えても、変換係数も共役されるのでこの対応は変わらない。

整数構造 $M$ は $V$ を張る有限生成 $O$ 部分加群とする。自由とは限らないが、$M$ から選んだ基底 $b_i$ が生成する自由格子を $F=\sum_i Ob_i$ とおく。

有限個の生成元の座標の分母を共通の非零整数 $a$ で払うと

$$
aM\subset F,\qquad M/F\subset a^{-1}F/F
$$

となる。右辺は $F/aF$ と同型である。[整数基底の存在](../../ANF/ANF1/index.md#thm-anf1-integral-basis) により $F$ の加法群は $\mathbb Z^{dr}$ だから、その商の位数は $|a|^{dr}$。よって $M/F$ も有限である。

各埋め込みで [複素内積](../../../基礎科目/LA/LA5/index.md#def-la5-complex-inner-product) を与える。すなわち第1変数で共役線形、第2変数で線形、$h_\sigma(y,x)=\overline{h_\sigma(x,y)}$ かつ非零 $x$ に対し $h_\sigma(x,x)>0$ である。長さは $\|x\|_\sigma=\sqrt{h_\sigma(x,x)}$ とする。実双線形の内積とは共役線形性が異なる。共役な埋め込みでは内積も共役に対応させる。

<a id="def-rhp18-hermitian-lattice"></a>

<!-- formal-statement-start -->
> **定義（数体上のHermitian格子）**
>
> 数体 $K$ の整数環を $O$ とする。有限次元 $K$ ベクトル空間 $V$、$V$ を張る有限生成 $O$ 部分加群 $M$、各 $\sigma:K\hookrightarrow\mathbb C$ に対する $V_\sigma$ 上の正定値Hermitian内積 $h_\sigma$ の組を考える。
>
> 自然な反線形写像 $x\mapsto\bar x$ が $V_\sigma$ から $V_{\bar\sigma}$ への対応を与えるとき

$$
h_{\bar\sigma}(\bar x,\bar y)=\overline{h_\sigma(x,y)}
$$

> が成立する組を数体上のHermitian格子とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp18-hermitian-lattice -->
**定義の確認**

$K=\mathbb Q(i)$、$V=K^2$、$M=\mathbb Z[i]e_1+\mathbb Z[i]e_2$ とする。[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) からこの場合 $O=\mathbb Z[i]$ である。二つの生成元は $K$ 基底なので有限生成性と張る条件を満たす。二つの埋め込み $i\mapsto\pm i$ の両方で

$$
h_\sigma(x,y)=\bar x_1y_1+4\bar x_2y_2
$$

とする。第1変数に反線形、第2変数に線形で、交換で共役になる。$h_\sigma(x,x)=|x_1|^2+4|x_2|^2>0$ は $x\ne0$ に対して成立する。共役埋め込みでの値は $\overline{\bar x_1} \bar y_1+4\overline{\bar x_2}\bar y_2=x_1\bar y_1+4x_2\bar y_2$ で、元の値の共役に等しい。基底の長さは1,2である。
<!-- definition-example-end -->

## 2. 局所長さと指数

有限商 $T=M/F$ を零でない素イデアルごとに調べる。[整数環はDedekind整域](../../ANF/ANF3/index.md#thm-anf3-number-ring-dedekind) なので、これらはすべて極大である。

$\mathfrak p$ に属さない元を分母として許す操作を $\mathfrak p$ での局所化と書き、$T_\mathfrak p$ をその結果とする。分数 $x/s$ が零とは、ある $t\notin\mathfrak p$ に対して $tx=0$ となることである。

$N\mathfrak p=|O/\mathfrak p|$ は [イデアルノルム](../../ANF/ANF4/index.md#def-anf4-ideal-norm) である。

有限加群は非零で真の非零部分加群を持たない単純商へ段階的に分解できる。単純商は非零元一つで生成され、その零化イデアルが極大なので $O/\mathfrak q$ の形である。局所化後に残る単純商の数を局所長さとする。

<a id="prop-rhp18-index-length"></a>

<!-- formal-statement-start -->
> **命題（有限商の指数と局所長さ）**
>
> $K$ を数体、$O$ をその整数環、$T$ を有限 $O$ 加群とする。零でない素イデアル $\mathfrak p$ で局所化した加群の組成長を $\ell_\mathfrak p(T)$ とする。このとき

$$
\log|T|=\sum_{\mathfrak p}\ell_\mathfrak p(T)\log N\mathfrak p.
$$

> 和は零でない素イデアルについて取り、非零の長さは有限個だけである。有限加群の短完全列 $0\to T'\to T\to T''\to0$ では局所長さは加法的である。
<!-- formal-statement-end -->

### 証明の見取り図

単純商の位数を掛け合わせる。局所化は指定した素イデアル以外の因子を消す。

<!-- proof-start -->
### 証明

有限加群の部分加群の厳密な増大列は有限で止まる。極大な真部分加群を繰り返し選んで単純商 $O/\mathfrak q_j$ の列を得る。[短完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-short-exact) $0\to A\to B\to C\to0$（$A$ は $B$ に単射で入り、$C$ はその像による商）では各 $c\in C$ の逆像は $A$ の剰余類だから $|B|=|A||C|$。従って $|T|=\prod_j N\mathfrak q_j$。

局所化後に像が零となる分数 $x/s$ は、ある $t\notin\mathfrak p$ について $tx$ の像が零となる。元の完全性で $tx$ は前の写像の像なので $x/s=tx/(ts)$ も局所化後の像に属する。単射性・全射性も分数表示で保たれる。$\mathfrak q_j\ne\mathfrak p$ なら $\mathfrak q_j\setminus\mathfrak p$ の元が単元になって商は零となる。等しい場合は剰余体の非零元だけを逆にするので商は変わらない。

従って $|T_\mathfrak p|=(N\mathfrak p)^{\ell_\mathfrak p(T)}$。$N\mathfrak p>1$ だから長さは組成列によらない。元の位数の積を素イデアル別にまとめて対数を取れば主張が得られる。完全列を局所化し、位数の積を取って底 $N\mathfrak p$ の対数を取れば加法性も得られる。
<!-- proof-end -->

例えば $O=\mathbb Z$ で $T=\mathbb Z/12\mathbb Z$ なら2の長さは2、3の長さは1で、$\log12=2\log2+\log3$。RHP15の [切断余長の層表示](../RHP15/index.md#prop-rhp15-length-layers) も局所の層を数える機構である。

## 3. Arakelov次数と傾き

基底 $b=(b_i)$ の埋め込み $\sigma$ でのGram行列を $G_\sigma(b)=(h_\sigma(b_i,b_j))$ とする。$x=\sum_i x_i b_i$、$y=\sum_j y_j b_j$ の座標列をそれぞれ $u,v$ とすると、内積の共役線形性と線形性により

$$
h_\sigma(x,y)=\sum_{i,j}\overline{x_i}h_\sigma(b_i,b_j)y_j=u^*G_\sigma(b)v.
$$

ここで $*$ は共役転置を表す。特に $h_\sigma(x,x)=u^*G_\sigma(b)u$ なので、基底の座標対応が全単射であることから内積の正定値性は行列の正定値性に対応する。[複素Gram–Schmidt直交化](../../../基礎科目/LA/LA5/index.md#thm-la5-complex-gram-schmidt) で得た正規直交基底における $b_i$ の座標を第 $i$ 列に並べた可逆行列を $B$ とすれば

$$
G_\sigma(b)=B^*B,\qquad \det G_\sigma(b)=|\det B|^2>0.
$$

実埋め込みでは共役条件により実部分空間上の内積は実数値なので、その実正規直交座標の体積倍率は $|\det B|=\sqrt{\det G_\sigma(b)}$ である。非実埋め込みの複素 $r$ 次元空間を実 $2r$ 次元として測る体積倍率は $|\det B|^2=\det G_\sigma(b)$ である（実表示の行列を複素化すると $B,\overline B$ の二ブロックになる）。共役対を二度数える理由もここにある。自由基底で表せない $M$ は自由部分格子との差を指数で補正する。小さい格子は共体積が大きく次数が小さいという符号を選ぶ。

<a id="def-rhp18-arakelov-degree"></a>

<!-- formal-statement-start -->
> **定義（Hermitian格子のArakelov次数）**
>
> 数体上のHermitian格子 $(V,M,h)$ について、$M$ 内の $K$ 基底 $b$ が生成する自由部分格子を $F$ とする。全複素埋め込みを数えて

$$
\widehat{\deg}(M)=\log|M/F|-\frac12\sum_{\sigma\in\Sigma}\log\det G_\sigma(b)
$$

> と定める。階数0の零格子の次数は0とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp18-arakelov-degree -->
**定義の確認**

第1節の $\mathbb Q(i)$ の格子で $F=M$ と選べば指数1。二つの埋め込みで基底 $e_1,e_2$ の内積は $h_\sigma(e_1,e_1)=1$、$h_\sigma(e_2,e_2)=4$、$h_\sigma(e_1,e_2)=h_\sigma(e_2,e_1)=0$ である。従って $G_\sigma=\operatorname{diag}(1,4)$（$\operatorname{diag}$ は対角成分を並べた行列）、行列式は4なので次数は

$$
-\frac12(2\log4)=-\log4.
$$$F'=2Oe_1+Oe_2$ と選び直すと $|M/F'|=|O/2O|=4$（整数基底 $1,i$ の係数がそれぞれ二通り）。各Gram行列は $\operatorname{diag}(4,4)$ で行列式16。従って $\log4-\log16=-\log4$ となり一致する。
<!-- definition-example-end -->

<a id="thm-rhp18-degree-independence"></a>

<!-- formal-statement-start -->
> **定理（Arakelov次数の基底独立性）**
>
> 数体上のHermitian格子のArakelov次数は、選んだ自由部分格子とその基底に依存しない。同じ計量の全階数格子 $L\subset M$ について

$$
\widehat{\deg}(M)-\widehat{\deg}(L)=\log|M/L|
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

包含する二つの自由格子の基底変換を調べる。行列式の埋め込み積と整数格子の指数が一致する。

<!-- proof-start -->
### 証明

自由格子 $F'\subset F$ の基底を $b'_j=\sum_i b_i A_{ij}$ と書く。$A$ は $O$ 上の $r\times r$ 行列で $\det A\ne0$。$\sigma(A)$ は各成分を埋め込んだ行列である。内積の共役線形性と線形性から

$$
h_\sigma(b'_j,b'_k)=\sum_{i,l}\overline{\sigma(A_{ij})}h_\sigma(b_i,b_l)\sigma(A_{lk})
$$

となり、

$$
G_\sigma(b')=\sigma(A)^*G_\sigma(b)\sigma(A),
\qquad
\det G_\sigma(b')=|\sigma(\det A)|^2\det G_\sigma(b).
$$

[整数基底の存在](../../ANF/ANF1/index.md#thm-anf1-integral-basis) により $F$ は階数 $dr$ の整数格子である。$A$ の $\mathbb Q$ 線形作用を複素化し、各埋め込みへの座標に移すと $\sigma(A)$ の直和となる。

この座標変換は [Minkowski埋め込み](../../ANF/ANF5/index.md#def-anf5-minkowski-embedding) の非実座標を複素化して共役対も別々に数えるもの。従って有理数上の行列式は

$$
\prod_\sigma\sigma(\det A).
$$

[格子の共体積](../../NDA/NDA3/index.md#def-nda3-lattice) は基底平行体の体積である。$F'$ の基本領域は $F/F'$ の代表元で平行移動した $F$ の基本領域を集めたものと同じ体積を持つので、指数は体積比、すなわち整数基底で表した $A$ の行列式の絶対値となる。[埋め込みによる跡・ノルムの公式](../../ANF/ANF2/index.md#thm-anf2-embedding-formulas) を使えば

$$
|F/F'|=|N_{K/\mathbb Q}(\det A)|
=\prod_\sigma|\sigma(\det A)|.
$$

よってGramの変化量は

$$
\frac12\sum_\sigma\log\det G_\sigma(b')
-\frac12\sum_\sigma\log\det G_\sigma(b)
=\log|F/F'|.
$$

また $|M/F'|=|M/F||F/F'|$ だから次数の補正と相殺する。任意の二つの自由部分格子は分母を払うことで一方の非零整数倍という共通の自由部分格子を持つ。比較を二度適用すれば独立性が従う。最後に $L$ 内の基底から作った自由格子 $F$ を両方の次数に使うとGram項が相殺して $\log|M/F|-\log|L/F|=\log|M/L|$ となる。
<!-- proof-end -->

例えば $K=\mathbb Q$ の階数2の整数格子 $M$ を $pM$（整数 $p\ge2$）に縮小すれば指数は $p^2$、[Arakelov次数の基底独立性](#thm-rhp18-degree-independence) により次数は $2\log p$ 減る。一方向当たりの変化を測りたい。

<a id="def-rhp18-slope"></a>

<!-- formal-statement-start -->
> **定義（Hermitian格子の傾き）**
>
> 正の階数 $r$ のHermitian格子 $M$ の傾きを

$$
\widehat\mu(M)=\widehat{\deg}(M)/r
$$

> とする。数体の次数でも割った正規化傾きは $\widehat\mu(M)/[K:\mathbb Q]$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp18-slope -->
**定義の確認**

上の $\mathbb Q(i)$ の格子は階数2、次数 $-\log4$ だから傾き $-\log2$、正規化傾き $-\log2/2$ となる。階数は埋め込みの数を掛けた4ではなく $K$ 上の2である。階数0では割らない。
<!-- definition-example-end -->

[整数環とイデアルの共体積](../../ANF/ANF5/index.md#thm-anf5-ideal-covolume) をイデアル $O$ に適用する。標準的なMinkowski座標で複素座標を実部・虚部で測ると、整数環の共体積は

$$
2^{-r_2}\sqrt{|\Delta_K|}.
$$

$r_2$ は非実埋め込みの共役対の数、$\Delta_K$ は [数体の判別式](../../ANF/ANF2/index.md#def-anf2-field-discriminant)（ANF5の $D_K$ と同じ量）である。

計量の正規直交座標への変換は実埋め込みでは $\sqrt{\det G_\sigma}$、非実の対では $\det G_\sigma$ を体積に掛ける。基底 $b$ から作った $F\simeq O^r$ の標準座標での共体積は整数環の共体積の $r$ 乗。各埋め込みの体積倍率を掛けると、共役条件により $\operatorname{covol}_{\mathbb R}(F)=(2^{-r_2}\sqrt{|\Delta_K|})^r\prod_\sigma\sqrt{\det G_\sigma(b)}$ となる。$M$ の共体積はこれを $|M/F|$ で割った量なので、対数を取って

$$
\log\operatorname{covol}_{\mathbb R}(M)
=r\log(2^{-r_2}\sqrt{|\Delta_K|})-\widehat{\deg}(M).
$$

次数は判別式因子を除いた負の対数共体積となる。

## 4. 部分格子と商の計量

部分空間 $W\subset V$ に沿って整数構造をすべて拾った $N=M\cap W$ を飽和部分格子という。$M/N$ は $V/W$ に埋め込まれるので捩れがない。ここで捩れとは、非零の元がある $0\ne a\in O$ を掛けると零になることを指す。逆に $M/N$ に捩れがなければ、$N$ の張る $W$ に属する $m\in M$ は分母を払うと $am\in N$ となるので $m\in N$。飽和性は商を格子として扱う条件である。

部分空間には内積を制限し、商の元には代表元の直交補への射影の長さを与える。代表元を部分空間の元だけ変えても射影は変わらない。これが商計量である。例えば $K=\mathbb Q$、$V=\mathbb Q^2$、$W=\mathbb Q e_1$ として唯一の埋め込みで標準計量を入れると、$W_\sigma=\mathbb C e_1$ への直交補は $\mathbb C e_2$ なので $(x,y)$ の商の長さは $|y|$。

<a id="thm-rhp18-degree-additivity"></a>

<!-- formal-statement-start -->
> **定理（飽和完全列における次数の加法性）**
>
> 数体上のHermitian格子 $(V,M,h)$ と $K$ 部分空間 $W$ に対し $N=M\cap W$、$P=M/N$ とする。$N$ に制限計量、$P$ に商計量を与えると

$$
\widehat{\deg}(M)=\widehat{\deg}(N)+\widehat{\deg}(P).
$$

> 両方の階数が正なら全体の傾きは階数を重みとする平均となる。
<!-- formal-statement-end -->

### 証明の見取り図

部分格子の基底と商の基底を表す代表元を合わせる。Gram行列式は直交射影で、有限指数は完全列で、それぞれ二つの積に分かれる。

<!-- proof-start -->
### 証明

$W=0,V$ は零格子の規約により成立する。$0<s=\dim_K W<r$ とする。$N$ は $W$ の基底の分母を払うと $M$ に入るので $W$ を張る。$M$ は有限生成整数加群、その部分群も有限生成整数加群なので $N$ も有限生成 $O$ 加群である。$P$ は $M$ の商なので有限生成で $V/W$ を張る。

$N$ 内の $K$ 基底を $a_i$、$P$ 内の $K$ 基底を $\bar b_j$ とし、$\bar b_j$ を像にもつ $M$ の代表元を $b_j$ とする。$(a,b)$ の線形関係を商へ移せば $b$ の係数が零、次に $a$ の係数も零となり、基底となる。各自由部分格子を $F_N,F_P,F_M$ と書く。$F_M\cap N=F_N$ で、$F_M$ の商への像は $F_P$ だから

$$
0\to N/F_N\to M/F_M\to P/F_P\to0
$$

が完全である。商への像が $F_P$ に属する元は $b$ の対応する整数環係数の結合を引くと $N$ に入る。従って $|M/F_M|=|N/F_N||P/F_P|$。

各埋め込みで $b_j=w_j+b_j^\perp$、$w_j\in W_\sigma$、$b_j^\perp\perp W_\sigma$ と分解する。$w_j=\sum_i a_i C_{ij}$ とすると基底変換は

$$
U=\begin{pmatrix}I_s&-C\\0&I_{r-s}\end{pmatrix},
\qquad \det U=1.
$$

[Arakelov次数の基底独立性](#thm-rhp18-degree-independence) の証明で得たGram変換式により行列式は不変。変換後はブロック対角で、後半は商計量のGram行列だから

$$
\det G_\sigma(a,b)=\det G_\sigma(a)\det G_\sigma(\bar b).
$$

有限指数の積とこの式を [Arakelov次数](#def-rhp18-arakelov-degree) へ代入すれば加法性が得られる。次数を階数×傾きと書いて $r$ で割ると重み付き平均となる。
<!-- proof-end -->

飽和性がなければ例えば $2\mathbb Z\subset\mathbb Z$ の商は位数2の捩れを持つ。階数0の格子として捨てると $\log2$ の差が消えるので有限商を別に数える必要がある。

## 5. 傾きの大きい方向を分離する

$K=\mathbb Q$ で長さ1と4の直交基底を持つ整数格子の全体の傾きは $-\log2$ だが、第一方向は傾き0である。全ての非零飽和部分格子の傾きが全体以下なら、短い方向への偏りはない。この条件を半安定性といい、傾きが大きい部分から順に分けるのがHarder–Narasimhanの考え方である。

<a id="def-rhp18-hn"></a>

<!-- formal-statement-start -->
> **定義（Hermitian格子の半安定性とHarder–Narasimhan型フィルトレーション）**
>
> 正階数の数体上のHermitian格子 $M$ が、任意の非零飽和部分格子 $N$ について $\widehat\mu(N)\le\widehat\mu(M)$ を満たすとき半安定という。
>
> 飽和部分格子の厳密な増大列

$$
0=M_0\subsetneq M_1\subsetneq\cdots\subsetneq M_t=M
$$

> で、制限・商計量による各商 $Q_j=M_j/M_{j-1}$ が半安定であり、

$$
\widehat\mu(Q_1)>\widehat\mu(Q_2)>\cdots>\widehat\mu(Q_t)
$$

> を満たすものをHarder–Narasimhan型フィルトレーションとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp18-hn -->
**定義の確認**

$K=\mathbb Q$、$M=\mathbb Z^2$、標準基底 $e_1,e_2$ を直交させ、長さを1,4とする。内積の値を並べたGram行列は $\operatorname{diag}(1,16)$ であり、$h(x,x)=|x_1|^2+16|x_2|^2>0$（$x\ne0$）なので正定値である。$M_1=\mathbb Ze_1=M\cap\mathbb Q e_1$ なので飽和。$M_1$ と $M/M_1$ は階数1で非零飽和部分格子は自身のみ、従って半安定。制限計量の長さは1、商計量の長さは4で、傾きは0と $-\log4$。厳密に減少するので全条件を満たす。一方、全体の傾き $-\log2$ より $M_1$ の傾き0が大きいので、全体は半安定ではない。
<!-- definition-example-end -->

<a id="prop-rhp18-rank-two-slopes"></a>

<!-- formal-statement-start -->
> **命題（直交階数2格子の傾き分解）**
>
> $M=\mathbb Ze_1+\mathbb Ze_2$ に直交計量を入れ、基底の長さを $0<a\le b$ とする。
> 非零飽和部分格子 $N$ 全体を動かしたときの傾き $\widehat\mu(N)$ の最大値を $\mu_{\max}(M)$ と書く。この値は

$$
\mu_{\max}(M)=-\log a
$$

> である。$a<b$ なら最大傾きの部分格子は $\mathbb Ze_1$ のみで、これと全体の列はHarder–Narasimhan型フィルトレーションになる。
> $a=b$ なら $M$ は半安定である。
<!-- formal-statement-end -->

### 証明の見取り図

整数の直線は互いに素な整数座標を持つベクトルで生成される。その長さを最短の基底方向と比較する。

<!-- proof-start -->
### 証明

飽和階数1の部分格子は $M\cap\mathbb Q(me_1+ne_2)$ であり、$(m,n)$ は零でない互いに素な整数対に取れる。$q(m,n)$ が整数座標ならBézoutの関係 $um+vn=1$ に $q$ を掛けて $q=u(qm)+v(qn)\in\mathbb Z$。従って格子はそのベクトル一つで生成される。[Arakelov次数](#def-rhp18-arakelov-degree) におけるGram行列は $1\times1$ で傾きは

$$
-\frac12\log(a^2m^2+b^2n^2)\le-\log a.
$$

$m^2+n^2\ge1$ を用いた。$a<b$ で等号なら $n=0,m=\pm1$。全階数の飽和部分格子は $M$ 自身で、傾きは $-(\log a+\log b)/2\le-\log a$。$a<b$ のとき厳密不等号なので第一方向が唯一の最大である。第一方向と商の傾きは $-\log a,-\log b$ で、階数1のため半安定。従って [Harder–Narasimhan型フィルトレーション](#def-rhp18-hn) の条件を満たす。$a=b$ なら全体の傾きは $-\log a$ で、全非零飽和部分格子の傾きはそれ以下。よって半安定である。
<!-- proof-end -->

$a=1,b=4$ の例では点 $(0,0),(1,0),(2,-\log4)$ を順に結ぶ折れ線の各線分の傾きが部分と商の傾きに一致する。全体の平均は始点と終点を直接結んだ傾きである。一般数体・任意階数でのフィルトレーションの存在一意性をこの小例から結論してはいけない。

## 6. 形式証明の高さ・共体積へ接続する

非零有理数 $q=m/n$（$m,n$ は整数、$n>0$）に対し、$v_p(q)$ は分子に含まれる素数 $p$ の指数から分母の指数を引いた整数である。したがって $q=\pm\prod_p p^{v_p(q)}$（非零の指数は有限個）と表される。$|q|_p=p^{-v_p(q)}$ とおく。分母が $p$ で割れない形で表せる有理数と零の集合を局所環 $\mathbb Z_{(p)}$ と書く。非零元がこの環に属することと $v_p(q)\ge0$ は同値である。積では付値は加算される。これらの記号を用いると

$$
\log|q|+\sum_p\log|q|_p=0
$$

となる。$\log|q|=\sum_p v_p(q)\log p$ と有限素数項の符号が逆だからである。この積公式で局所整数化の損失と無限素点の共体積を合わせる。

<a id="prop-rhp18-determinant-budget"></a>

<!-- formal-statement-start -->
> **命題（有理Gram行列式と局所損失の会計）**
>
> $G$ を正定値の有理対称行列とし、$\log\det G\le c$ とする。各素数 $p$ で同じサイズの正方行列 $U_p$ があり、その成分および $U_p^{\mathsf T}GU_p$ の成分は分母が $p$ で割れない有理数であるとする。$\det U_p\ne0$ とし、$v_p(\det U_p)\le e_p$、$e_p\ge0$ とする。
>
> $\sum_p e_p\log p\le\delta<\infty$ なら

$$
0\le c+2\delta.
$$
<!-- formal-statement-end -->

### 証明の見取り図

整数化行列はGram行列の左右に現れるので付値が二倍になる。積公式で符号を合わせる。

<!-- proof-start -->
### 証明

$q=\det G>0$ とおく。局所環上の行列式も局所環に属するので整数化後の行列式の付値は非負。積の行列式から

$$
\begin{aligned}
v_p(q)+2v_p(\det U_p)&\ge0,\\
\log|q|_p=-v_p(q)\log p&\le2e_p\log p.
\end{aligned}
$$

積公式の有限個の非零項を足し、$e_p\ge0$ により全素数の上界へ広げると

$$
0=\log q+\sum_p\log|q|_p
\le c+2\sum_p e_p\log p\le c+2\delta.
$$
<!-- proof-end -->

$G=\operatorname{diag}(1/4,1)$ なら $c=-2\log2$。$U_2=\operatorname{diag}(2,1)$ はGramを $I$ にし、他の素数では $U_p=I$ でよい。$\delta=\log2$ なので等号となる。係数2を1に変えると不等式は壊れる。

可読版 [Heights.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean) の HeightLe は、素数と体同型

$$
\iota:\mathbb C\simeq\overline{\mathbb Q}_p
$$

の組ごとに値が変わる族 $y_\iota$ を扱う。共通の乗数 $H\ne0$、実数 $\alpha$、非負の実数 $h_p$ が存在し、全複素体自己同型 $\sigma$ と各 $\iota$ でそれぞれ

$$
|\sigma H|\le e^\alpha,\qquad
|\iota(Hy_\iota)|_p\le p^{h_p}
$$

を満たす。さらに任意の有限素数集合 $T$ で

$$
\alpha+\sum_{p\in T}h_p\log p\le c
$$

が成立することが高さ上界の条件である。HeightLe.nonneg_of_one は定数族1の高さ上界が非負であることを示す。証明では一様な局所評価から $H$ の代数性を得る。次に [体ノルム](../../ANF/ANF2/index.md#def-anf2-field-norm) $q=N_{\mathbb Q(H)/\mathbb Q}(H)\in\mathbb Q^\times$ を取る。$n=[\mathbb Q(H):\mathbb Q]>0$ とすると、ノルムは $n$ 個の共役値の積なので $\log|q|\le n\alpha$、$\log|q|_p\le nh_p\log p$ となる。積公式に現れる有限素数集合 $T$ に対して

$$
0=\log|q|+\sum_{p\in T}\log|q|_p
\le n\left(\alpha+\sum_{p\in T}h_p\log p\right)\le nc.
$$

$n>0$ で割って $0\le c$ を得る。上の有理模型はこの最後の相殺を再現している。

[TwistedLattice.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean) の CovolumeLe は自明な捻りにおける全共役座標のGram行列式を $e^c$ で抑える条件で、共体積の二乗の対数を使う。IndexLe は局所整数化行列の行列式の付値を素数ごとに一様に評価する。完全な基底に必要な $n'$ 本の補完列の長さの上界 $b_{\rm short}$、分母の高さ上界 $b_{\rm denom}$、捻り間の体積比の高さ上界 $b_{\rm volume}$ を用いた covolume_add_index_nonneg の結論は

$$
0\le c+2\delta+n'(b_{\rm short}+b_{\rm denom})+b_{\rm volume}.
$$

この結論には捻りごとの lift の単射性、元の列と補完列を合わせた線形独立性と全次元に一致する本数、各局所で許容される捻り、非零の整数化乗数および上記の各評価が必要である。補完列の長さの評価は長さの二乗に対するもの。補完列と捻り比は次の講義群で扱う。通常のHermitian格子の傾きとこの族の高さを同一視せず、共体積の符号、指数の二倍、階数の重みという共通の計算機構を取り出す。

## 7. 演習

### Level A

<a id="ex-rhp18-a1"></a>

#### A1. Gram行列と次数
- Level: A
- ID: RHP18-A1

$K=\mathbb Q$、$M=\mathbb Z^2$、Gram行列が $\begin{pmatrix}5&2\\2&1\end{pmatrix}$ とする。正定値性、次数、傾きを求めよ。

<!-- solution-start -->
**詳細解答。** 標準基底の座標を $(x,y)$ とする。Gram行列による内積の表示から

$$
h((x,y),(x,y))=5|x|^2+2\bar xy+2\bar yx+|y|^2
=|x|^2+|2x+y|^2.
$$

右辺が零なら $x=0$ かつ $2x+y=0$、従って $y=0$。よって非零ベクトルに対して正。実対称なので共役条件も満たす。行列式は $5-4=1$、$F=M$ で指数1、埋め込みは一つ。[Arakelov次数](#def-rhp18-arakelov-degree) は $-\frac12\log1=0$、傾きも0。
<!-- solution-end -->

<a id="ex-rhp18-a2"></a>

#### A2. 有限商の局所長さ
- Level: A
- ID: RHP18-A2

$T=\mathbb Z/18\mathbb Z\oplus\mathbb Z/12\mathbb Z$ の各素数での局所長さと位数を求めよ。

<!-- solution-start -->
**詳細解答。** $18=2\cdot3^2$、$12=2^2\cdot3$。2で局所化すると3が単元なので商は位数2,4、長さは $1+2=3$。3では位数9,3で長さ $2+1=3$。他は零。各 $p^k$ の商は $p$ 倍の層を $k$ 個持つ。[有限商の指数と局所長さ](#prop-rhp18-index-length) により位数は $2^3 3^3=216=18\cdot12$。
<!-- solution-end -->

<a id="ex-rhp18-a3"></a>

#### A3. 非実埋め込みの重み
- Level: A
- ID: RHP18-A3

$K=\mathbb Q(i)$、$M=Oe$、両埋め込みで $\|e\|=3$ とする。次数と二種類の傾きを求めよ。

<!-- solution-start -->
**詳細解答。** $F=M$、各Gram行列は $(9)$。全埋め込みは2個だから [Arakelov次数](#def-rhp18-arakelov-degree) は $-\frac12(2\log9)=-\log9$。階数1なので傾きも $-\log9$、正規化傾きは $-\frac12\log9=-\log3$。共役対を一つだけ数えると次数が半分になる。
<!-- solution-end -->

<a id="ex-rhp18-a4"></a>

#### A4. 指数の符号
- Level: A
- ID: RHP18-A4

標準計量の $M=\mathbb Z^2$ で $L=3\mathbb Ze_1+5\mathbb Ze_2$ とする。指数と次数を求めよ。

<!-- solution-start -->
**詳細解答。** 剰余類は第1成分3通り、第2成分5通りなので指数15。$M$ の次数は0。[Arakelov次数の基底独立性](#thm-rhp18-degree-independence) から $0-\widehat{\deg}(L)=\log15$。直接にもGram行列は $\operatorname{diag}(9,25)$、行列式225、次数 $-\frac12\log225=-\log15$。
<!-- solution-end -->

### Level B

<a id="ex-rhp18-b1"></a>

#### B1. 基底の取り替えと指数補正
- Level: B
- ID: RHP18-B1

標準計量の $M=\mathbb Z^2$ において $F$ を $(2,0),(1,3)$ が生成する格子とする。指数とGram行列式を別々に計算し、$F$ で $M$ の次数を求めよ。

<!-- solution-start -->
**詳細解答。** 第2座標を第2生成元で $0,1,2$ へ直し、その後第1生成元で第1座標を $0,1$ へ直す。二つの代表の差が $F$ に属すれば第2座標差が3の倍数なので0、第1座標差も2の倍数なので0。指数は6。標準内積で二つの生成元 $b_1=(2,0),b_2=(1,3)$ を内積に入れると

$$
h(b_1,b_1)=4,\quad h(b_1,b_2)=2,\quad h(b_2,b_2)=10.
$$

従ってGram行列は $\begin{pmatrix}4&2\\2&10\end{pmatrix}$、行列式は $40-4=36$。[Arakelov次数](#def-rhp18-arakelov-degree) は $\log6-\frac12\log36=0$。
<!-- solution-end -->

<a id="ex-rhp18-b2"></a>

#### B2. 直交でない完全列
- Level: B
- ID: RHP18-B2

$M=\mathbb Z^2$ のGram行列を $\begin{pmatrix}4&2\\2&5\end{pmatrix}$ とする。$N=\mathbb Ze_1$、$P=M/N$ の商計量、両者の次数、全体の次数を求めよ。

<!-- solution-start -->
**詳細解答。** 二次形式は $4|x+y/2|^2+4|y|^2$ で正定値。$N=M\cap\mathbb Q e_1$ なので飽和。$h(e_1,e_2)=2$、$h(e_1,e_1)=4$。第2変数の線形性により、直交成分 $e_2-te_1$ の係数は $h(e_1,e_2-te_1)=2-4t=0$ から $t=1/2$。従って商の基底 $\bar e_2=e_2+N$ の長さの二乗は

$$
h(e_2-\tfrac12e_1,e_2-\tfrac12e_1)=5-2\cdot(1/2)\cdot2+(1/4)4=4.
$$$N,P$ の次数はともに $-\log2$。全体の行列式は $20-4=16$、次数 $-\log4$。[飽和完全列における次数の加法性](#thm-rhp18-degree-additivity) と一致する。商に元の長さ $\sqrt5$ を使うと加法性を壊す。
<!-- solution-end -->

<a id="ex-rhp18-b3"></a>

#### B3. 最大傾きと飽和性
- Level: B
- ID: RHP18-B3

$M=\mathbb Z^2$ の直交基底の長さを $2,8$ とする。最大傾き、全体の傾き、分解の商の傾きを求め、$2\mathbb Ze_1$ が第一段として不適切な理由を述べよ。

<!-- solution-start -->
**詳細解答。** [直交階数2格子の傾き分解](#prop-rhp18-rank-two-slopes) で $a=2<b=8$。飽和直線の原始生成元 $(m,n)$ の長さの二乗は $4m^2+64n^2\ge4$、等号は $(\pm1,0)$ のみ。最大傾き $-\log2$、全体は $-\frac12(\log2+\log8)=-\log4$、商は $-\log8$。$2\mathbb Ze_1$ は $M\cap\mathbb Q e_1=\mathbb Ze_1$ と異なり、商で $e_1$ の類が位数2を持つため飽和でない。
<!-- solution-end -->

<a id="ex-rhp18-b4"></a>

#### B4. 積公式と二倍の係数
- Level: B
- ID: RHP18-B4

$G=\operatorname{diag}(1/9,1/25)$ とする。素数ごとの整数化行列を選び、$c=\log\det G$ として局所損失の会計の等号を確認せよ。

<!-- solution-start -->
**詳細解答。** $q=1/225$ だから $c=-2\log15$。$U_3=\operatorname{diag}(3,1)$ ならGramは $\operatorname{diag}(1,1/25)$ で3での局所環に属する。$U_5=\operatorname{diag}(1,5)$ なら $\operatorname{diag}(1/9,1)$ で5での局所環に属する。他は $U_p=I$。従って $e_3=e_5=1$、他は0、$\delta=\log15$。$v_3(q)=v_5(q)=-2$ なので各局所不等式も等号で、[有理Gram行列式と局所損失の会計](#prop-rhp18-determinant-budget) は $c+2\delta=0$ となる。
<!-- solution-end -->

### Level C

<a id="ex-rhp18-c1"></a>

#### C1. 格子縮小・局所損失・傾き
- Level: C
- ID: RHP18-C1

$K=\mathbb Q$、$M=\mathbb Z^2$ に長さ $1/2,3$ の直交計量を入れる。$L=4\mathbb Ze_1+3\mathbb Ze_2$ とする。

(1) 両格子の次数と傾きを直接計算し、差を指数・局所長さから確認せよ。

(2) $L$ の最大傾きの部分格子と商の傾きを求め、$M$ 内での飽和性との違いを説明せよ。

(3) $M$ のGram行列を [有理Gram行列式と局所損失の会計](#prop-rhp18-determinant-budget) の条件を満たす行列で局所的に整数化する最小の行列式付値を各素数で求め、局所損失の会計を確認せよ。

<!-- solution-start -->
**詳細解答。** (1) $M$ のGram行列は $\operatorname{diag}(1/4,9)$、行列式 $9/4$。次数は $-\log(3/2)$、傾きは $-\frac12\log(3/2)$。$L$ の基底の長さは $4/2=2,3\cdot3=9$ なので行列式 $4\cdot81=324$、次数 $-\log18$、傾き $-\frac12\log18$。$M/L=\mathbb Z/4\mathbb Z\oplus\mathbb Z/3\mathbb Z$ だから2で長さ2、3で長さ1。他は0。[有限商の指数と局所長さ](#prop-rhp18-index-length) により対数指数は $2\log2+\log3=\log12$。次数の差も $-\log(3/2)+\log18=\log12$。

(2) [直交階数2格子の傾き分解](#prop-rhp18-rank-two-slopes) に $a=2,b=9$ を代入する。最大 $-\log2$、第一段 $4\mathbb Ze_1$、商は $-\log9$。第一段は $L\cap\mathbb Q e_1$ だが $M\cap\mathbb Q e_1=\mathbb Ze_1$ とは異なる。

(3) 整数化行列は成分が $\mathbb Z_{(p)}$ に属し、行列式は非零という [有理Gram行列式と局所損失の会計](#prop-rhp18-determinant-budget) の条件のもとで最小化する。行列式も局所環に属するため付値は非負。2以外では $U_p=I$ が使え、最小付値0。

2では $U_2=\operatorname{diag}(2,1)$ により整数化し付値1。$v_2(\det G)=-2$ なので整数化後の行列式の付値は

$$
-2+2v_2(\det U_2)\ge0
$$

でなければならない。従って最小は1である。

$c=\log(9/4)$、$\delta=\log2$ を [有理Gram行列式と局所損失の会計](#prop-rhp18-determinant-budget) に入れると $c+2\delta=\log9>0$。3での $q$ の付値が正なので厳密不等号となる。(1) の指数12と整数化に必要な最小損失2は異なる。
<!-- solution-end -->
