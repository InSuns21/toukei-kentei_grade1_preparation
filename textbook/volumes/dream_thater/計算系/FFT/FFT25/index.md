# FFT25 等比格子上の評価・補間とNewton分解

[固定基数Fourier変換の短い操作列](../FFT24/index.md#prop-fft24-radix-word) は、根の位数と変換の長さが一致する場合に使えた。今度は等比数列の途中までを評価点として使いたい。長さが根の位数と一致しなくても、多項式の係数と評価値を互いに変換したいからである。一般の密な評価行列をそのまま計算する代わりに、同じ対角線上に同じ係数が並ぶ三角行列へ分解する。

## 1. 等比格子と多項式評価

体 $K$、正整数 $a$、非零元 $q\in K$ を固定する。係数を列に並べた多項式 $f(X)=\sum_{j=0}^{a-1}c_jX^j$ の値を、点 $1,q,\ldots,q^{a-1}$ で順番に読む。以下では添字を0から数え、行列は列ベクトルに左から作用させる。上付きの $\mathsf T$ は転置を表す。多項式は形式多項式として扱い、係数が一致するときに等しいとみなす。

<a id="def-fft25-geometric-evaluation"></a>

<!-- formal-statement-start -->
> **定義（等比格子上の評価行列）**
>
> 体 $K$、整数 $a\ge1$、非零元 $q\in K$ に対し、等比格子上の評価行列を

$$
V_a(q)=(q^{ij})_{0\le i,j<a}
$$

> とする。列ベクトル $c$ に作用させると、第 $i$ 成分は多項式 $\sum_{j=0}^{a-1}c_jX^j$ の $q^i$ における評価値となる。以下では $V=V_a(q)$ と略記する。評価点が相異なるとは、$0\le i<j<a$ で $q^i\ne q^j$ が成立することをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-fft25-geometric-evaluation -->
**定義の確認**：$K=\mathbb Q,\ a=3,\ q=2$ なら評価点は $1,2,4$ で、どの二点も異なる。各行に点の0乗、1乗、2乗を並べるので

$$
V_3(2)=
\begin{pmatrix}
1&1&1\\
1&2&4\\
1&4&16
\end{pmatrix}.
$$

行番号 $i$ は評価点 $q^i$、列番号 $j$ は単項式 $X^j$ に対応する。係数列 $c$ に対して

$$
(Vc)_i=\sum_{j=0}^{a-1}q^{ij}c_j
=\sum_{j=0}^{a-1}c_j(q^i)^j=f(q^i).
$$

例えば $f(X)=1+X+X^2$ の係数列を掛けると、

$$
V_3(2)\begin{pmatrix}1\\1\\1\end{pmatrix}
=\begin{pmatrix}1+1+1\\1+2+4\\1+4+16\end{pmatrix}
=\begin{pmatrix}3\\7\\21\end{pmatrix}.
$$

これは順に $f(1),f(2),f(4)$ である。
<!-- definition-example-end -->

$q$ が非零なので $q^i=q^j$ は $q^{j-i}=1$ と同値である。従って相異なる評価点の条件は

$$
q^k\ne1\qquad(1\le k<a)
$$

である。乗法群 $K^\times=K\setminus\{0\}$ における [元の位数](../../../代数系/GRP/GRP1/index.md#def-grp1-element-order) は、$q^m=1$ を満たす最小の正整数 $m$ である。

そのような整数が存在する場合、評価点の相異性は $m\ge a$ と同値である。

$a=1$ では条件は空で、$V_1(q)=(1)$ である。

例えば $a=3,q=-1$ を有理数体で選ぶと点は $1,-1,1$ となり、第一行と第三行が一致する。異なる評価点という仮定は補間の一意性に必要である。

## 2. 評価したときに零が並ぶ基底

次数 $a$ 未満の形式多項式の空間では、$1,X,\ldots,X^{a-1}$ を冪基底と呼ぶ。係数が一意に定まるので、これは [体上の一次独立・基底](../../../代数系/FLD/FLD0/index.md#def-fld0-basis-over-field) の条件を満たす。各単項式を非零の評価点で評価しても零にならない。そこで第 $j$ 番目の多項式を最初の $j$ 点で零になるよう作る。次数を $j$、最高次係数を1にすれば、冪基底との間で係数を一意に変換できる。

<a id="def-fft25-geometric-newton"></a>

<!-- formal-statement-start -->
> **定義（等比格子のNewton基底）**
>
> 体 $K$、整数 $a\ge1$、非零元 $q\in K$ に対し、次数 $a$ 未満の多項式空間で

$$
n_j(X)=\prod_{s=0}^{j-1}(X-q^s)
\qquad(0\le j<a)
$$

> を考える。空積 $n_0(X)$ は1とする。これらを等比格子のNewton基底とする。行 $i$、列 $j$ に $n_j$ の $X^i$ の係数を置いた $a$ 次正方行列を $P$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-fft25-geometric-newton -->
**定義の確認**：$a=3,q=2$ では $n_0=1,\ n_1=X-1,\ n_2=(X-1)(X-2)=X^2-3X+2$ である。指定された点で消える因子がそれぞれ入っており、次数は $0,1,2$、最高次係数はいずれも1である。従って

$$
P=\begin{pmatrix}1&-1&2\\0&1&-3\\0&0&1\end{pmatrix}.
$$

Newton係数列を $b=(b_0,\ldots,b_{a-1})^{\mathsf T}$ とする。$n_j(X)=\sum_{i=0}^{a-1}P_{ij}X^i$ を代入すると、

$$
\sum_{j=0}^{a-1}b_jn_j(X)
=\sum_{i=0}^{a-1}\left(\sum_{j=0}^{a-1}P_{ij}b_j\right)X^i.
$$

従って冪係数列 $c$ と Newton係数列の関係は $c=Pb$ である。一般にも $P_{ij}=0$（$i>j$）、$P_{jj}=1$ なので、$P$ は対角成分1の上三角行列である。任意の $c$ に対して最後の行から順に

$$
b_i=c_i-\sum_{j=i+1}^{a-1}P_{ij}b_j
\qquad(i=a-1,\ldots,0)
$$

と一意に解ける。任意の多項式を表せることが線形包の条件、零多項式の係数が $b=0$ に限ることが一次独立の条件であり、[体上の一次独立・基底](../../../代数系/FLD/FLD0/index.md#def-fld0-basis-over-field) より基底である。評価点の相異性はこの基底性には不要である。
<!-- definition-example-end -->

ここから補間を扱うため、評価点が相異なると仮定する。[等比格子上の評価行列](#def-fft25-geometric-evaluation) を使うと、評価値列 $y=(f(q^i))_{i=0}^{a-1}$ は $y=Vc=VPb$ となる。Newton基底を直接評価する行列を $L=VP$ とおくと、

$$
L_{ij}=\sum_{k=0}^{a-1}q^{ik}P_{kj}
=n_j(q^i).
$$

$i<j$ なら積の $s=i$ の因子が零になる。従って $L$ は下三角である。対角成分は相異なる点の差の積

$$
L_{ii}=\prod_{s=0}^{i-1}(q^i-q^s)
$$

であり、空積の場合も含めて非零である。

先の三点では $n_1(1)=0,\ n_1(2)=1,\ n_1(4)=3$、$n_2(1)=n_2(2)=0,\ n_2(4)=6$ なので、

$$
L=\begin{pmatrix}1&0&0\\1&1&0\\1&3&6\end{pmatrix}.
$$

この時点で補間が可能であることは分かる。$L$ の連立方程式を前の行から解き、得たNewton係数に $P$ を掛ければよい。さらに $L$ に隠れた規則性を取り出すと、変換を少数の種類の行列に統一できる。

## 3. 係数が対角線に沿って反復する作用

Newton基底で評価すると行列の上側が零になった。しかし一般の下三角行列では、下側に並ぶ係数を一つずつ指定する必要がある。対角線ごとに同じ値を共有する行列なら、必要な係数の個数は行列の一辺の長さにまで減る。この構造を利用すると、評価を固定多項式との乗算へ帰着できる。

<a id="def-fft25-triangular-toeplitz"></a>

<!-- formal-statement-start -->
> **定義（三角Toeplitz行列）**
>
> 体 $K$ 上の整数 $a\ge1$ 次の下三角Toeplitz行列 $T$ は、係数 $t_0,\ldots,t_{a-1}\in K$ を用いて

$$
T_{ij}=
\begin{cases}
t_{i-j}&i\ge j,\\
0&i<j
\end{cases}
\qquad(0\le i,j<a)
$$

> と表される行列である。その転置を上三角Toeplitz行列とする。これらは $t_0\ne0$ のとき、かつそのときに限り可逆である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-fft25-triangular-toeplitz -->
**定義の確認**：$a=3$ で $t=(2,3,5)$ とすると

$$
T=\begin{pmatrix}2&0&0\\3&2&0\\5&3&2\end{pmatrix}.
$$

主対角線はすべて2、一段下は3、二段下は5であり、主対角線より上は零である。行と列の差 $i-j$ ごとに一定であることを確認できる。$\mathbb Q$ 上では $2$ は非零であり、$Tx=y$ を上の行から順に解くと

$$
\begin{aligned}
x_0&=y_0/2,\\
x_1&=(y_1-3x_0)/2,\\
x_2&=(y_2-5x_0-3x_1)/2
\end{aligned}
$$

と一意に決まる。一般の $a$ でも $t_0\ne0$ なら同じ順序で各行を解ける。逆に $t_0=0$ なら第0行全体が零となり、全射でない。上三角の場合は転置、または最後の行から解くことで同じ判定を得る。
<!-- definition-example-end -->

第 $i$ 行の出力を多項式の係数と対応させる。二つの多項式を

$$
h(X)=\sum_{k=0}^{a-1}t_kX^k,\qquad
g(X)=\sum_{j=0}^{a-1}x_jX^j
$$

とすると、$[X^i]$ を多項式から $X^i$ の係数を取り出す記号とする。積の第 $i$ 係数は、$h$ の次数と $g$ の次数の和が $i$ になる項を足すので、次の式になる。

$$
[X^i](h(X)g(X))
=\sum_{j=0}^it_{i-j}x_j=(Tx)_i
\qquad(0\le i<a).
$$

[固定多項式との乗算とFourier変換](../FFT4/index.md#thm-fft4-fixed-multiplication) で扱った線形性を、ここでは次数 $a$ 以上を捨てる乗算に適用する。

記号 $K[X]/(X^a)$ はこの切断された多項式の演算を表す。二つの多項式は低次の $a$ 係数が等しければ同じ元とみなす。

<a id="prop-fft25-toeplitz-inverse"></a>

<!-- formal-statement-start -->
> **命題（三角Toeplitz行列の逆）**
>
> 体 $K$ 上の $a$ 次下三角Toeplitz行列 $T$ の係数列を $t_0,\ldots,t_{a-1}$ とし、$t_0\ne0$ とする。その逆行列は下三角Toeplitz行列であり、係数列 $r_0,\ldots,r_{a-1}$ は

$$
r_0=t_0^{-1},\qquad
r_k=-t_0^{-1}\sum_{i=1}^kt_i r_{k-i}
\quad(1\le k<a)
$$

> で与えられる。上三角Toeplitz行列の逆も上三角Toeplitz行列である。
<!-- formal-statement-end -->

逆も同じ形になる理由は、固定多項式を掛けた後にその逆元を掛ける操作に対応するからである。

<!-- proof-start -->
### 証明

$h(X)=\sum_{i=0}^{a-1}t_iX^i$、$r(X)=\sum_{i=0}^{a-1}r_iX^i$ とする。[三角Toeplitz行列](#def-fft25-triangular-toeplitz) の作用を切断多項式の乗算とみなす。積の定数係数は $t_0r_0=1$、第 $k$ 係数は

$$
\sum_{i=0}^kt_ir_{k-i}
=t_0r_k+\sum_{i=1}^kt_ir_{k-i}=0
$$

となるよう順に $r_k$ を決める。割るのは非零の $t_0$ だけなので、任意の標数で一意に定まり、$hr=1$ が $K[X]/(X^a)$ で成立する。任意の入力多項式 $g$ について $(hr)g=g$ かつ $(rh)g=g$ であるため、$r$ を掛ける行列は $T$ の両側逆である。転置により $(T^{\mathsf T})^{-1}=(T^{-1})^{\mathsf T}$ を得る。
<!-- proof-end -->

例えば $h=1-X+X^2/3$、$a=3$ なら $r_0=1,\ r_1=1,\ r_2=1-1/3=2/3$ である。積の第1係数は $1-1=0$、第2係数は $2/3-1+1/3=0$ となる。

## 4. 等比格子のNewton分解（Lemma 6.2）

Newton基底を評価した $L$ では、点の差 $q^i-q^s$ が等比数列の冪を含む。このため、行番号だけで決まる因子、列番号だけで決まる因子、差 $i-j$ だけで決まる因子へ分けられる。

<a id="lem-fft25-newton-factorization"></a>

<!-- formal-statement-start -->
> **補題（等比格子のNewton分解）**
>
> 体 $K$、整数 $a\ge1$、非零元 $q\in K$ を取り、$1,q,\ldots,q^{a-1}$ は相異なると仮定する。$V=V_a(q)$ は等比格子上の評価行列、$P$ はNewton基底から冪基底への係数変換行列、$L=VP$ とする。
>
> $H_i=\prod_{k=1}^i(1-q^k)$（$H_0=1$）、$\Delta=\operatorname{diag}(L_{00},\ldots,L_{a-1,a-1})$ とおく。$\operatorname{diag}$ は指定した成分を主対角線に並べ、他を零とする行列を表す。このとき $L$ は可逆な下三角行列で、$i\ge j$ に対して

$$
L_{ij}=(-1)^j q^{j(j-1)/2}\frac{H_i}{H_{i-j}}.
$$

> 特に $L$ は二つの可逆対角行列と一つの可逆下三角Toeplitz行列の積で表され、

$$
V=L\Delta^{-1}L^{\mathsf T}.
$$

> 従って $V$ と $V^{-1}$ は、それぞれ高々五つの可逆対角行列または可逆三角Toeplitz行列の積で表せる。
<!-- formal-statement-end -->

原論文のLemma 6.2である。証明の核心は、$L=VP$ の成分計算と、対角成分が1の三角行列による分解の一意性を $V^{\mathsf T}=V$ に適用することにある。行と列に同じ等比格子の添字を使うことで対称性が生まれる。

<!-- proof-start -->
### 証明

[等比格子のNewton基底](#def-fft25-geometric-newton) より、$P$ は可逆で対角成分1の上三角行列である。$L=VP$ の第 $i,j$ 成分は $n_j(q^i)$ である。$i<j$ のとき因子 $s=i$ が零になる。$i\ge j$ なら

$$
q^i-q^s=-q^s(1-q^{i-s})
$$

を $s=0,\ldots,j-1$ について掛けると

$$
L_{ij}=(-1)^j q^{\sum_{s=0}^{j-1}s}
\prod_{s=0}^{j-1}(1-q^{i-s}).
$$

指数の和は $j(j-1)/2$ であり、これは整数指数であって体の中で2で割る操作ではない。積の添字 $i-s$ は $i-j+1$ から $i$ までの整数を逆順に動く。相異なる評価点の条件から全ての $H_i$ は非零なので、

$$
\prod_{s=0}^{j-1}(1-q^{i-s})
=\frac{H_i}{H_{i-j}}.
$$

特に $L_{ii}=(-1)^i q^{i(i-1)/2}H_i$ は非零である。よって $L$ と $\Delta$ は可逆で、$V=LP^{-1}$ も可逆になる。

行番号と列番号の因子をそれぞれ

$$
A=\operatorname{diag}(H_i)_{i=0}^{a-1},
\qquad
B=\operatorname{diag}((-1)^j q^{j(j-1)/2})_{j=0}^{a-1}
$$

とし、[三角Toeplitz行列](#def-fft25-triangular-toeplitz) $T$ の下側の係数を $t_k=1/H_k$ とする。$t_0=1$ なので $T$ は可逆であり、$A,B$ の全対角成分も非零である。$i\ge j$ のとき $(ATB)_{ij}=H_i t_{i-j} B_{jj}=L_{ij}$、$i<j$ なら両辺は零。従って $L=ATB$ である。

次に

$$
M=L\Delta^{-1},\qquad N=P^{-1}
$$

とおく。$M$ は $L$ の各列を対応する非零対角成分で割った対角成分1の下三角行列である。

$e_j$ を第 $j$ 成分だけ1の列とする。$N$ の第 $j$ 列は、上三角行列 $P$ に対する後退代入で $Pb=e_j$ を解いた列である。

$$
b_i=0\ (i>j),\qquad b_j=1
$$

となるので、$N$ は対角成分1の上三角行列である。従って

$$
V=M\Delta N.
$$

ここで可逆対角行列を挟むこの種の分解は一意である。実際、同じ行列に $M_1D_1N_1=M_2D_2N_2$ という二つの分解があれば

$$
M_2^{-1}M_1=D_2N_2N_1^{-1}D_1^{-1}.
$$

上三角行列の逆は上の後退代入、下三角行列の逆は前進代入で同じ三角形を保ち、対角成分が1なら逆も1を保つ。同じ種類の三角行列の積も三角であり、積の対角成分は各因子の対角成分の積である。従って左辺は対角成分1の下三角、右辺は上三角だから共に対角行列であり、左辺の対角成分から恒等行列でなければならない。右辺の対角成分は $(D_2)_{ii}/(D_1)_{ii}$ なので $D_2=D_1$。残りの等式から $M_2=M_1,\ N_2=N_1$ を得る。

$V_{ij}=q^{ij}=V_{ji}$ より $V=V^{\mathsf T}=N^{\mathsf T}\Delta M^{\mathsf T}$ でもある。$N^{\mathsf T}$ は対角成分1の下三角、$M^{\mathsf T}$ は対角成分1の上三角である。今示した一意性から $N=M^{\mathsf T}=\Delta^{-1}L^{\mathsf T}$ となる。よって

$$
V=M\Delta N=L\Delta^{-1}L^{\mathsf T}
$$

である。$L=ATB$ を代入し、隣接する対角因子をまとめると

$$
V=A T (B\Delta^{-1}B) T^{\mathsf T} A.
$$

中央の行列を $D=B\Delta^{-1}B$ とおく。これは可逆対角行列である。ここで行列の積は右端から列ベクトルに作用する。[三角Toeplitz行列の逆](#prop-fft25-toeplitz-inverse) により、逆行列を取っても因子の種類は変わらない。具体的には

$$
V^{-1}=A^{-1}(T^{\mathsf T})^{-1}D^{-1}T^{-1}A^{-1}.
$$

この五因子が主張を与える。
<!-- proof-end -->

## 5. 三点で順変換と逆変換を追う

[等比格子のNewton分解](#lem-fft25-newton-factorization) を $a=3,q=2$ に適用する。評価点 $1,2,4$ は相異なるので、$H_0=1,H_1=-1,H_2=3$、$A=\operatorname{diag}(1,-1,3)$、$B=\operatorname{diag}(1,-1,2)$ である。補題の下三角Toeplitz行列は

$$
T=\begin{pmatrix}1&0&0\\-1&1&0\\1/3&-1&1\end{pmatrix}.
$$

まず左から $A$ を掛けると各行が対応する対角成分だけ拡大縮小される。

$$
AT=\begin{pmatrix}1&0&0\\1&-1&0\\1&-3&3\end{pmatrix}.
$$

次に右から $B$ を掛けると列1は符号反転し、列2は2倍されるので $ATB=L$ になる。$\Delta=\operatorname{diag}(1,1,6)$ で、

$$
L\Delta^{-1}=\begin{pmatrix}1&0&0\\1&1&0\\1&3&1\end{pmatrix}.
$$

右から $L^{\mathsf T}$ を掛ければ、各行は $(1,1,1),(1,2,4),(1,4,16)$ となり、直接評価と一致する。

[等比格子のNewton分解](#lem-fft25-newton-factorization) で得た式を使うと、係数から値を得るには $L^{\mathsf T}$、$\Delta^{-1}$、$L$ の順に作用させる。逆は

$$
V^{-1}=(L^{\mathsf T})^{-1}\Delta L^{-1}.
$$

右端から作用させるので、補間では $L^{-1}$、$\Delta$、$(L^{\mathsf T})^{-1}$ の順である。

$y=(3,7,21)^{\mathsf T}$ を補間してみる。まず $Lz=y$ を上の行から順に解く。

$$
\begin{aligned}
z_0&=3,\\
z_1&=7-3=4,\\
z_2&=(21-3-3\cdot4)/6=1.
\end{aligned}
$$

次に $\Delta z=(3,4,6)^{\mathsf T}$ を作る。最後に $L^{\mathsf T}c=\Delta z$ を下の行から順に解く。

$$
\begin{aligned}
c_2&=6/6=1,\\
c_1&=4-3c_2=1,\\
c_0&=3-c_1-c_2=1.
\end{aligned}
$$

従って $f=1+X+X^2$ に戻った。三角Toeplitz因子にまで分ける場合も、右端から順に適用することは同じである。少数の因子に分解できたこと自体は、その各因子が短い操作列で計算できるという主張ではない。次講では、[モノミアル層・せん断層・操作列](../FFT24/index.md#def-fft24-layer-word) を用い、既に値が入っている補助座標を復元しながら三角Toeplitz因子を実装する方法を学ぶ。

## 6. 演習

### Level A

<a id="ex-fft25-a01"></a>

#### FFT25-A01 点の相異性
- Level: A

$\mathbb F_7$ 上で $q=2$ とする。評価点が相異なる最大の長さ $a$ を求めよ。

<!-- solution-start -->
##### 詳細解答

[等比格子上の評価行列](#def-fft25-geometric-evaluation) の評価点を順に求める。

$$
2^1=2,\qquad 2^2=4,\qquad 2^3=8\equiv1\pmod 7.
$$

点 $1,2,4$ は相異なるが、4点目は1に戻る。$q^i=q^j$ と $q^{j-i}=1$ は同値なので、最大の $a$ は3である。
<!-- solution-end -->

<a id="ex-fft25-a02"></a>

#### FFT25-A02 Newton係数行列
- Level: A

$\mathbb Q$ 上で $a=3,q=3$ とし、Newton多項式と係数行列 $P$ を求めよ。

<!-- solution-start -->
##### 詳細解答

[等比格子のNewton基底](#def-fft25-geometric-newton) に従うと $n_0=1,\ n_1=X-1,\ n_2=(X-1)(X-3)=X^2-4X+3$。定数項、一次項、二次項を各列に並べると

$$
P=\begin{pmatrix}1&-1&3\\0&1&-4\\0&0&1\end{pmatrix}.
$$

対角成分はすべて1であり、後ろの行から未知係数が一意に決まる。
<!-- solution-end -->

<a id="ex-fft25-a03"></a>

#### FFT25-A03 三角Toeplitz作用
- Level: A

係数 $(1,2,-1)$ の下三角Toeplitz行列を $\mathbb Q$ 上で作り、$(3,4,5)^{\mathsf T}$ に作用させよ。

<!-- solution-start -->
##### 詳細解答

[三角Toeplitz行列](#def-fft25-triangular-toeplitz) の成分指定より

$$
T=\begin{pmatrix}1&0&0\\2&1&0\\-1&2&1\end{pmatrix}.
$$

出力は $(3,2\cdot3+4,-3+2\cdot4+5)^{\mathsf T}=(3,10,10)^{\mathsf T}$。これは $(1+2X-X^2)(3+4X+5X^2)$ の低次三係数に一致する。
<!-- solution-end -->

<a id="ex-fft25-a04"></a>

#### FFT25-A04 切断逆元
- Level: A

$\mathbb Q$ 上で $h=2+X+3X^2$ の $X^3$ を法とする逆元を求めよ。

<!-- solution-start -->
##### 詳細解答

[三角Toeplitz行列の逆](#prop-fft25-toeplitz-inverse) の係数漸化式に $t_0=2,t_1=1,t_2=3$ を入れる。$r_0=1/2,\ r_1=-(1/2)(1/2)=-1/4$ であり、

$$
r_2=-\frac12\left(-\frac14+\frac32\right)=-\frac58.
$$

逆元は $1/2-X/4-5X^2/8$。積の定数項は1、一次項は $-1/2+1/2=0$、二次項は $-5/4-1/4+3/2=0$ である。
<!-- solution-end -->

### Level B

<a id="ex-fft25-b01"></a>

#### FFT25-B01 正標数でのNewton分解
- Level: B

$\mathbb F_7$ 上で $a=3,q=2$ とし、$H_i,L,\Delta$ を求めて $L\Delta^{-1}L^{\mathsf T}=V_3(2)$ を確かめよ。

<!-- solution-start -->
##### 詳細解答

点 $1,2,4$ は相異なるので [等比格子のNewton分解](#lem-fft25-newton-factorization) を適用できる。$H=(1,1-2,(1-2)(1-4))=(1,6,3)$（法7）。[等比格子のNewton基底](#def-fft25-geometric-newton) の各列は $1,\ X-1,\ (X-1)(X-2)$ を点 $1,2,4$ で評価したものである。第2列（添字2）の最終成分は $(4-1)(4-2)=6$ だから

$$
L=\begin{pmatrix}1&0&0\\1&1&0\\1&3&6\end{pmatrix},
\qquad \Delta=\operatorname{diag}(1,1,6).
$$

$6^{-1}=6$（法7）であり、$L\Delta^{-1}$ の行は $(1,0,0),(1,1,0),(1,3,1)$ となる。$L^{\mathsf T}$ を掛けた行は $(1,1,1),(1,2,4),(1,4,16)$。最後の16は法7で2なので、$V$ の各成分 $2^{ij}$ と一致する。
<!-- solution-end -->

<a id="ex-fft25-b02"></a>

#### FFT25-B02 対角成分を固定する理由
- Level: B

二次の恒等行列 $I_2$ を、可逆な下三角行列、可逆対角行列、可逆上三角行列の積に分ける。三角因子の対角成分を1に固定しない場合の非一意性を示し、固定すると何が変わるか説明せよ。

<!-- solution-start -->
##### 詳細解答

$\mathbb Q$ 上で任意の非零 $s$ を取り、

$$
M=\operatorname{diag}(s,1),\qquad
D=\operatorname{diag}(1/s,1),\qquad N=I_2
$$

とおく。対角行列の積を取ると $MDN=I_2$ である。例えば $s=1,2$ で異なる分解となる。

三角因子を対角成分1に固定した場合、二つの分解の比較で $M_2^{-1}M_1$ は下三角かつ上三角になり、対角成分1なので恒等行列になる。

さらに右辺の対角成分を比較すると $D_2=D_1$、残りから $N_2=N_1$ となる。[等比格子のNewton分解](#lem-fft25-newton-factorization) の一意性の議論はこの正規化を用いている。
<!-- solution-end -->

<a id="ex-fft25-b03"></a>

#### FFT25-B03 逆変換の順序
- Level: B

$\mathbb Q$ 上で $a=2,q=3$ とする。値 $(4,10)^{\mathsf T}$ を補間せよ。また逆行列の因子を誤って $L^{-1}\Delta(L^{\mathsf T})^{-1}$ と並べた場合の出力も求めよ。

<!-- solution-start -->
##### 詳細解答

点 $1,3$ は相異なる。[等比格子のNewton基底](#def-fft25-geometric-newton) の $1,X-1$ をこの順に評価すると

$$
L=\begin{pmatrix}1&0\\1&2\end{pmatrix},
\qquad\Delta=\operatorname{diag}(1,2).
$$

[等比格子のNewton分解](#lem-fft25-newton-factorization) の逆を取ると $(L^{\mathsf T})^{-1}\Delta L^{-1}$ である。値の列を $y=(4,10)^{\mathsf T}$ とし、まず $Lz=y$ を解く。

$$
z_0=4,\qquad z_1=(10-4)/2=3.
$$

次に $\Delta z=(4,6)^{\mathsf T}$。最後に $L^{\mathsf T}c=\Delta z$ を後ろの行から解く。

$$
2c_1=6,\qquad c_0+c_1=4.
$$

従って $c=(1,3)^{\mathsf T}$ で、$1+3X$ の値は確かに4と10である。

誤った順序では最初に $L^{\mathsf T}w=y$ を解く。

$$
2w_1=10,\qquad w_0+w_1=4
$$

より $w=( -1,5)^{\mathsf T}$、次に $\Delta w=(-1,10)^{\mathsf T}$。最後に $Lv=\Delta w$ を解くと

$$
v_0=-1,\qquad v_1=(10+1)/2=11/2.
$$

この多項式の $X=1$ での値は $-1+11/2=9/2$ で4ではない。
<!-- solution-end -->

### Level C

<a id="ex-fft25-c01"></a>

#### FFT25-C01 五因子による評価と補間
- Level: C

$\mathbb Q$ 上で $q=2,a=3$ とする。$V=A T D T^{\mathsf T} A$ の中央対角行列 $D=B\Delta^{-1}B$ を求め、係数列 $(2,-1,1)^{\mathsf T}$ を五因子で評価せよ。さらに $T^{-1}$ の係数を求め、逆の五因子で元の係数を回復せよ。

<!-- solution-start -->
##### 詳細解答

点 $1,2,4$ は相異なる。[等比格子のNewton分解](#lem-fft25-newton-factorization) を使う。第5節の計算と同じく、

$$
A=\operatorname{diag}(1,-1,3),\quad
B=\operatorname{diag}(1,-1,2),\quad
\Delta=\operatorname{diag}(1,1,6).
$$

各対角成分を掛け合わせると、

$$
D=B\Delta^{-1}B
=\operatorname{diag}(1,1,4/6)
=\operatorname{diag}(1,1,2/3).
$$

$T$ の係数は $(1,-1,1/3)$ である。入力 $c=(2,-1,1)^{\mathsf T}$ に右端から因子を作用させる。

$$
Ac=(2,1,3)^{\mathsf T},
$$

$$
T^{\mathsf T}Ac=(2-1+1,1-3,3)^{\mathsf T}
=(2,-2,3)^{\mathsf T},
$$

$$
DT^{\mathsf T}Ac=(2,-2,2)^{\mathsf T}.
$$

続けて $T$ を掛けると $(2,-2-2,2/3+2+2)^{\mathsf T}=(2,-4,14/3)^{\mathsf T}$。左端の $A$ を掛けて $y=(2,4,14)^{\mathsf T}$ となる。直接評価でも $2-1+1=2,\ 2-2+4=4,\ 2-4+16=14$ である。

[三角Toeplitz行列の逆](#prop-fft25-toeplitz-inverse) に $t_0=1,t_1=-1,t_2=1/3$ を代入すると、

$$
r_0=1,\qquad r_1=-(-1)=1,
\qquad r_2=-(-1+1/3)=2/3.
$$

逆の係数は $(1,1,2/3)$ である。逆因子の作用順は $A^{-1},T^{-1},D^{-1},(T^{\mathsf T})^{-1},A^{-1}$ である。まず $A^{-1}y=(2,-4,14/3)^{\mathsf T}$、続けて

$$
T^{-1}A^{-1}y
=(2,2-4,4/3-4+14/3)^{\mathsf T}
=(2,-2,2)^{\mathsf T}.
$$

$D^{-1}$ を掛けると $(2,-2,3)^{\mathsf T}$。$(T^{\mathsf T})^{-1}$ は逆Toeplitz行列の転置なので出力は $(2-2+2,-2+3,3)^{\mathsf T}=(2,1,3)^{\mathsf T}$。最後に $A^{-1}$ を掛けて $(2,-1,1)^{\mathsf T}$ を回復する。
<!-- solution-end -->

## 参考文献

- OpenAI, [The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/layers.tex), 2026, §6.2（Lemma 6.2）。
