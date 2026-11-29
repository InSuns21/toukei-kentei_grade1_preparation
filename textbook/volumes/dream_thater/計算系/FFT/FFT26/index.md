# FFT26 使用中の補助座標を復元するToeplitz・等比評価の操作列

[等比格子のNewton分解](../FFT25/index.md#lem-fft25-newton-factorization) は評価と補間を対角行列と三角Toeplitz行列の高々五因子に分解した。今度は各因子を短い操作列で実行したい。ただし別の軸のデータを一時的に借りるなら、その値を零と仮定することはできない。借りた値をそのまま返しながら目的の変換を実行する仕組みを作る。

## 1. 任意の初期値を復元する操作

[モノミアル層・せん断層・操作列](../FFT24/index.md#def-fft24-layer-word) を体 $E$ 上で用いる。座標の値を保持する場所をレジスタと呼び、目的の入力以外に一時利用するレジスタを補助座標と呼ぶ。以下では列ベクトルを用い、行列積は右端から作用させる。$I_m$ は $m$ 次単位行列、$\oplus$ は作用する座標を分けるブロック対角の直和を表す（[操作列の同期と反転](../FFT24/index.md#prop-fft24-layer-sync)）。$m=0$ なら補助座標はなく、$I_m$ の部分は空である。操作列の長さはモノミアル層とせん断層の総数とする。

<a id="def-fft26-restored-workspace"></a>

<!-- formal-statement-start -->
> **定義（補助座標を復元する操作列）**
>
> $T$ を体 $E$ 上の可逆な $a$ 次行列とし、$a\ge1,m\ge0$ は整数とする。$a+m$ 座標上の操作列が、任意の $x\in E^a,z\in E^m$ に対して

$$
(x,z)\mapsto(Tx,z)
$$

> と作用するとき、補助座標を復元する操作列という。作用行列は直和 $T\oplus I_m$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-fft26-restored-workspace -->
**定義の確認**：記号 $\gets$ は右辺を更新直前の値で計算し、左辺の座標に代入することを表す。有理数体で $a=m=1,T=(2)$ とする。$z\gets z+x$、$x\gets2x$、$z\gets z-x/2$ の順に行う。最初の値を $x_0,z_0$ とすると、各段の値は

$$
(x_0,z_0+x_0),\quad (2x_0,z_0+x_0),\quad(2x_0,z_0)
$$

となる。$T=(2)$ は有理数体で可逆である。

係数 $c\ne0$ の加算 $z\gets z+cx$ は、順序 $(x,z)$ で $z$ だけに作用する下三角のせん断である。[単位せん断](../FFT24/index.md#def-fft24-shear) $U$ と二座標を交換する置換行列 $M$ を使う。$\operatorname{diag}$ は指定した成分を主対角線に置く行列である。このとき

$$
\begin{pmatrix}1&0\\c&1\end{pmatrix}
=\operatorname{diag}(1,c)MUM
\operatorname{diag}(1,c^{-1})
$$

となる。$c=0$ なら恒等操作とする。従って $c=1,-1/2$ の加算と非零係数2による拡大縮小は、許された層を順に合成した操作列である。

最初の値を任意の $x_0,z_0$ として計算したので、作用行列は標準基底の像を列に並べて

$$
T\oplus I_1=\begin{pmatrix}2&0\\0&1\end{pmatrix}
$$

となる。第一列は入力 $(1,0)^{\mathsf T}$ の像、第二列は $(0,1)^{\mathsf T}$ の像であり、上付き $\mathsf T$ は転置を表す。目的座標の変換と補助座標の保存の両方を、全入力について確かめたことになる。
<!-- definition-example-end -->

例えば $z_0=7,x_0=3$ なら途中の補助値は10だが、最後は7である。零から始める場合だけ正しく動く計算とは区別する。

## 2. 二つの線形写像の積を加える

行列 $A$ を入力に作用させた値を別の配列へ加える操作 $(x,y)\mapsto(x,y+Ax)$ を考える。$A$ 自身は可逆でなくても、この操作の逆は $y\gets y-Ax$ である。二つの写像を合成して加えるには中間結果を一時記憶したいが、中間配列には既に値が入っている。

<a id="prop-fft26-composed-addition"></a>

<!-- formal-statement-start -->
> **命題（補助座標を復元する合成加算）**
>
> 体 $E$ 上で $A_1:E^a\to E^b$、$A_2:E^b\to E^c$ を線形写像とする。$x,z,y$ をそれぞれ長さ $a,b,c$ の互いに素な配列（同じレジスタを共有しない配列）とする。次の四更新を

$$
\begin{gathered}
z\gets z+A_1x,\qquad y\gets y+A_2z,\\
z\gets z-A_1x,\qquad y\gets y-A_2z.
\end{gathered}
$$

> 上の左から右、次に下の左から右の順に実行したとき、任意の初期値に対して $(x,z,y)\mapsto(x,z,y+A_2A_1x)$ となる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

初期値を $x_0,z_0,y_0$ とする。最初の二更新の後は $x=x_0$ であり、

$$
z=z_0+A_1x_0,\qquad
y=y_0+A_2z_0+A_2A_1x_0
$$

である。第三更新は $z$ を $z_0+A_1x_0-A_1x_0=z_0$ に戻す。第四更新では復元後の $z=z_0$ を使うので、

$$
y=y_0+A_2z_0+A_2A_1x_0-A_2z_0
=y_0+A_2A_1x_0.
$$

従って中間配列の元の値は出力へ残らず、入力も変更されない。負の更新は正の更新の逆操作である。各更新がさらに補助配列を借りる操作列で実装されていれば、それらも各更新の直後に復元される。
<!-- proof-end -->

有理数体で $A_1=(2),A_2=(3)$、初期値 $(x,z,y)=(4,5,7)$ とすると、$(4,13,7)$、$(4,13,46)$、$(4,5,46)$、$(4,5,31)$ の順になる。実際 $31=7+3\cdot2\cdot4$ である。最後の減算を省けば $3\cdot5$ が余分に残る。

## 3. 巡回畳み込みを使ってToeplitz作用を加える

[原始1のN乗根](../FFT1/index.md#def-fft1-primitive-root) の定義に従い、原始 $b$ 乗根は位数が $b$ の元とする。以下で $u$ がそのような元なら整数 $b$ を体の元 $b1_E$ とみなしたものは可逆である（$1_E$ は体の乗法単位元）。実際、正標数 $p$ が $b$ を割り $b=pm$ なら、$(u^m-1)^p=u^b-1=0$ から $u^m=1$ となり、位数 $b$ に反する。

長さ $a$ の一般のToeplitz行列 $A$ は、行・列番号を0から数えると $A_{ij}=t_{i-j}$ と書ける。係数の添字は $-(a-1)$ から $a-1$ までである。巡回畳み込みでは添字を法 $b$ で読む。$b\ge2a$ ならこの $2a-1$ 個の整数の差の絶対値は $2a-2<b$ なので、法 $b$ の剰余は衝突しない。

長さ $b$ の列 $\lambda$ のうち、添字 $d\bmod b$ に $t_d$ を置き、残りは零とする。$L_{ij}=\lambda_{(i-j)\bmod b}$ で定める巡回行列 $L$ は長さ $b$ の巡回畳み込みを表す。$J:E^a\to E^b$ は末尾を零で埋める写像、$R:E^b\to E^a$ は最初の $a$ 成分を読む写像とする。

<a id="prop-fft26-toeplitz-addition"></a>

<!-- formal-statement-start -->
> **命題（巡回行列を経由するToeplitz加算）**
>
> 整数 $a\ge1$、$2a\le b\le6a$ とし、体 $E$ に原始 $b$ 乗根 $u$ があるとする。Fourier行列を

$$
F_b=(u^{ki})_{0\le k,i<b}
$$

> とする。$C\ge1$ と非負整数 $D$ に対し、長さ $D$ の [補助座標を復元する操作列](#def-fft26-restored-workspace) が $F_b\oplus I$ を高々 $Cb$ 座標上で実装すると仮定する。ここで $I$ は実際に使用する補助座標上の恒等行列である。
>
> 任意の $a$ 次Toeplitz行列 $A$ について、$(x,y)\mapsto(x,y+Ax)$ を長さ $O(D+1)$、全座標数 $O((C+1)a)$ の操作列で実装でき、追加の補助座標は任意の初期値に復元される。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

上記の $J,R,L$ に対し、$0\le i<a$ のとき

$$
(RLJx)_i=\sum_{j=0}^{a-1}\lambda_{(i-j)\bmod b}x_j
=\sum_{j=0}^{a-1}t_{i-j}x_j=(Ax)_i
$$

なので $A=RLJ$ である。ここで $J$ は数学上の零詰め写像だが、実際の補助配列に零を代入する必要はない。

[巡回Fourier変換の反転](../FFT1/index.md#thm-fft1-field-inversion) により $F_b$ は可逆である。巡回行列を対角化する式を添字から導く。$v\in E^b$ に対して

$$
(F_bLv)_k=\sum_{i=0}^{b-1}\sum_{j=0}^{b-1}
u^{ki}\lambda_{(i-j)\bmod b}v_j.
$$

$j$ を固定し、$d=(i-j)\bmod b$ とすると $d$ は全剰余を一度ずつ走り、$u^{ki}=u^{k(d+j)}$ となる。従って

$$
(F_bLv)_k=\left(\sum_{d=0}^{b-1}u^{kd}\lambda_d\right)
\left(\sum_{j=0}^{b-1}u^{kj}v_j\right)
=\mu_k(F_bv)_k.
$$

ここで $\mu_k=(F_b\lambda)_k$ は固定係数である。$F_bLF_b^{-1}=\operatorname{diag}(\mu_k)$ を得た。

二つの長さ $b$ の配列 $v,w$ をそれぞれ $F_b$ で変換し、得た値を $v'=F_bv,w'=F_bw$ と書く。周波数ごとに $w'_k\gets w'_k+\mu_k v'_k$ と更新する。$\mu_k=0$ なら固定し、非零なら対角共役した単位せん断を使う。互いに素な二座標の組なので全てを高々三層（対角・せん断・逆対角）で行える。最後に両配列を $F_b^{-1}$ で戻す。更新した $w'$ は $F_bw+\operatorname{diag}(\mu_k)F_bv$ である。出力は

$$
v,\qquad F_b^{-1}(F_bw+\operatorname{diag}(\mu_k)F_bv)=w+Lv
$$

となる。[操作列の同期と反転](../FFT24/index.md#prop-fft24-layer-sync) により逆変換も長さ $O(D)$、補助座標は各変換の終了時に復元される。

$J$ の加算は長さ $b$ の配列の先頭 $a$ 成分へ入力を加える一層であり、$R$ の加算も先頭 $a$ 成分から別配列へ加える一層である。[補助座標を復元する合成加算](#prop-fft26-composed-addition) をまず $J,L$ に適用して $LJ$ の加算を作り、さらに $LJ,R$ に適用する。この二回の合成で $RLJ=A$ の加算が得られ、すべての中間配列は任意の初期値に戻る。

費用を数える。$L$ の加算には順変換2回、逆変換2回と高々三層の係数付き加算を使う。逆変換は [操作列の同期と反転](../FFT24/index.md#prop-fft24-layer-sync) の構成で高々 $3D$ 層なので、全体の層数は高々

$$
2D+2(3D)+3=8D+3
$$

である。$-L$ の加算も係数 $\mu_k$ を $-\mu_k$ にするだけで同じ評価を満たす。

$J$ と $R$ の加算・減算は符号付き単位せん断の対角共役で高々三層ずつである。従って $LJ$ の加算・減算は高々

$$
2\cdot3+2(8D+3)
$$

層となり、$RLJ$ の加算は高々

$$
2\{6+2(8D+3)\}+6=32D+30
$$

層となる。長さ $b$ のFourier呼出数は固定定数以下である。中間配列二つは各 $b$ 座標、入力・出力は各 $a$ 座標である。Fourier用補助配列は呼出しを逐次実行すれば再利用でき、高々 $Cb$ 座標分で足りる。よって全座標数は高々 $2a+2b+Cb$（余分に確保しても定数倍）で、$b\le6a$ より $O((C+1)a)$ である。層数は $O(D+1)$ となる。
<!-- proof-end -->

例えば $a=2,b=4$、$t_{-1}=3,t_0=2,t_1=5$ なら $\lambda=(2,5,0,3)$ である。

$$
L=\begin{pmatrix}2&3&0&5\\5&2&3&0\\0&5&2&3\\3&0&5&2\end{pmatrix}.
$$

$J(1,2)^{\mathsf T}=(1,2,0,0)^{\mathsf T}$ に対し $LJx=(8,9,10,3)^{\mathsf T}$、切断すれば $(8,9)^{\mathsf T}$ となり、$A$ の直接作用と一致する。$b=2$ では $-1$ と $1$ が衝突し、異なる二本の対角線を一般には区別できない。

## 4. 三角Toeplitz行列を共役の積にする

前節は目的の値を別配列へ加える操作だった。今度は入力そのものを置き換えたい。単に別配列と交換すると借りた値が失われるため、元の配列だけに作用する積を構成する。

[三角Toeplitz行列](../FFT25/index.md#def-fft25-triangular-toeplitz) の下三角の場合は、[切断多項式環](../../MMX/MMX6/index.md#def-mmx6-truncated-polynomial) $E[X]/(X^a)$ 上で固定多項式 $h$ を掛ける行列である。

具体的に冪基底 $1,X,\ldots,X^{a-1}$ で入力多項式と固定多項式を

$$
g=\sum_{j=0}^{a-1}g_jX^j,\qquad
h=\sum_{i=0}^{a-1}h_iX^i
$$

と書く。$[X^i]$ は $X^i$ の係数を取り出す記号で、$\bmod X^a$ は次数 $a$ 以上の項を捨てる演算である。このとき

$$
[X^i](hg\bmod X^a)=\sum_{j=0}^i h_{i-j}g_j
\qquad(0\le i<a).
$$

右辺が行列の第 $i$ 行の作用なので下三角Toeplitz行列となる。[三角Toeplitz行列の逆](../FFT25/index.md#prop-fft25-toeplitz-inverse) により $h_0\ne0$ なら可逆であり、まず定数項で割って $h(0)=1$ と正規化する。

$u\in E^\times=E\setminus\{0\}$ に対し、$D_u$ は形式変数 $X$ を $uX$ に置き換える作用とする。$X^i$ の像は $u^iX^i$ なので、同じ冪基底での行列は $\operatorname{diag}(1,u,\ldots,u^{a-1})$ となる。次数 $a$ 以上の項は置換後も次数 $a$ 以上であり、切断環上でもこの作用を定義できる。逆は $D_{u^{-1}}$ である。

<a id="lem-fft26-series-conjugacy"></a>

<!-- formal-statement-start -->
> **補題（切断級数の共役分解）**
>
> 体 $E$、整数 $a\ge1$、$u\in E^\times$ に対し、$u^i\ne1$（$1\le i<a$）とする。$h\in E[X]/(X^a)$ は定数項1の元とする。このとき定数項1の元 $f$ で

$$
f(uX)=h(X)f(X)\pmod{X^a}
$$

> を満たすものが一意に存在する。$S$ を $f$ の乗算行列、$T$ を $h$ の乗算行列とすれば

$$
T=D_uSD_u^{-1}S^{-1}
$$

> が成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$h=\sum_{i=0}^{a-1}h_iX^i$、$f=\sum_{i=0}^{a-1}f_iX^i$ とし、$h_0=f_0=1$ とする。[形式冪級数の積](../../ACOMP/ACOMP21/index.md#def-acomp21-power-series) と同じ係数計算で、$f(uX)$ の第 $i$ 係数は $u^if_i$、$h(X)f(X)$ の第 $i$ 係数は $\sum_{j=0}^ih_jf_{i-j}$ である。従って $1\le i<a$ について等式は

$$
u^if_i=f_i+\sum_{j=1}^ih_jf_{i-j}
$$

と同値である。従って

$$
f_i=\frac{\sum_{j=1}^ih_jf_{i-j}}{u^i-1}.
$$

分子は既に決まった係数だけを使い、分母は仮定により非零なので一意に決まる。定数項も一致しており、低次 $a$ 係数が全て一致するから切断環で等式が成立する。$a=1$ なら $f=1$ である。

[三角Toeplitz行列の逆](../FFT25/index.md#prop-fft25-toeplitz-inverse) により $S$ は可逆である。任意の入力多項式 $g$ に $D_u^{-1},S,D_u$ を順に作用させると

$$
g(X)\longmapsto g(u^{-1}X)
\longmapsto f(X)g(u^{-1}X)
\longmapsto f(uX)g(X).
$$

従って $D_uSD_u^{-1}$ は $f(uX)=h(X)f(X)$ を掛ける作用、すなわち $TS$ である。右から $S^{-1}$ を掛けて主張を得る。
<!-- proof-end -->

有理数体で $a=3,u=2,h=1+X+X^2$ とすると $f_1=1$、$f_2=(1+1)/3=2/3$ である。実際 $f(2X)=1+2X+8X^2/3$、$hf=1+2X+(1+1+2/3)X^2$ と一致する。$u=1,h=1+X$、$a=2$ なら一次係数の方程式が $0=1$ となり解けない。原始 $b$ 乗根を使う場合は $a\le b/2$ なので必要な全分母が非零になる。

## 5. 補助配列だけを元に戻す（Lemma 6.3）

二つの配列に $S$ と $S^{-1}$ を別々に作用させる行列を作り、その共役を用いる。これにより補助配列に生じる変化を打ち消せる。

<a id="lem-fft26-occupied-workspace"></a>

<!-- formal-statement-start -->
> **補題（使用中の補助座標を用いる一因子の操作列）**
>
> $a,b$ は正整数、$2a\le b\le6a$ とする。体 $E$ は原始 $b$ 乗根 $u$ を含むとし、

$$
F_b=(u^{ki})_{0\le k,i<b}
$$

> に対する補助座標復元付き操作列が長さ $D$、全座標数高々 $Cb$ で存在するとする。
>
> $T$ が $E$ 上の可逆な $a$ 次三角Toeplitz行列、相異なる節点を持つ $a$ 次 [等比格子上の評価行列](../FFT25/index.md#def-fft25-geometric-evaluation) $V_a(q)$（$q\in E^\times$）、またはその逆行列なら、$T\oplus I$ を長さ $O(D+1)$、全座標数 $O((C+1)a)$ の操作列で実装できる。暗黙定数は体、行列、$a,b,C,D$ に依存しない。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

下三角Toeplitz行列を取り、まず主対角成分 $h_0\ne0$ で割って正規化した行列を $T_0$ とする。[切断級数の共役分解](#lem-fft26-series-conjugacy) から $T_0=D_uSD_u^{-1}S^{-1}$ を得る。$S$ とその逆は [三角Toeplitz行列の逆](../FFT25/index.md#prop-fft25-toeplitz-inverse) により共にToeplitz行列なので、[巡回行列を経由するToeplitz加算](#prop-fft26-toeplitz-addition) により任意の初期値を保つ補助配列を使って加算できる。

二つの長さ $a$ の配列に対し、次の行列を考える。各 $I$ は $a$ 次単位行列である。

$$
P=\begin{pmatrix}I&S\\0&I\end{pmatrix},
\quad Q=\begin{pmatrix}I&0\\-S^{-1}&I\end{pmatrix},
\quad W=\begin{pmatrix}0&-I\\I&0\end{pmatrix}.
$$

$P,Q$ はToeplitz加算、$W$ は符号付き交換というモノミアル層である。積を計算すると

$$
PQ=\begin{pmatrix}0&S\\-S^{-1}&I\end{pmatrix},
\qquad
PQP=\begin{pmatrix}0&S\\-S^{-1}&0\end{pmatrix}.
$$

さらに右から $W$ を掛けると

$$
B=PQP W=\begin{pmatrix}S&0\\0&S^{-1}\end{pmatrix}.
$$

これで $B$ と、その逆 $B^{-1}=\operatorname{diag}(S^{-1},S)$ の短い操作列を得る。逆の層数は [操作列の同期と反転](../FFT24/index.md#prop-fft24-layer-sync) で $O(D+1)$ である。

今度は第一配列だけを $D_u$ で拡大縮小する $H=D_u\oplus I$ を用いる。積のブロックを計算すると

$$
HBH^{-1}B^{-1}
=\begin{pmatrix}D_uSD_u^{-1}S^{-1}&0\\0&S^{-1}S\end{pmatrix}
=T_0\oplus I.
$$

第二配列は任意の初期値 $z$ について $S^{-1}Sz=z$ となる。第一配列だけを $h_0$ 倍すれば $T\oplus I$ を得る。使用した加算列の個数は固定定数であり、補助配列を再利用できるため、全座標数は長さ $a$ の第二配列と命題の $O((C+1)a)$ 座標を合わせても同じオーダーである。層数も $O(D+1)$ である。

上三角Toeplitz行列では座標を逆順に並べる置換 $M$ を使う。下三角Toeplitz行列 $A$ に対し $(MAM)_{ij}=A_{a-1-i,a-1-j}$ である。$i\le j$ のとき係数は $t_{j-i}$、$i>j$ なら零なので $MAM=A^{\mathsf T}$ となる。前後の置換は第一配列だけに行えばよい。

最後に [等比格子のNewton分解](../FFT25/index.md#lem-fft25-newton-factorization) を使う。相異なる節点の仮定により評価行列とその逆は可逆対角因子・可逆三角Toeplitz因子の高々五個の積になる。対角因子は一層、三角Toeplitz因子は今証明した操作列で実装する。各因子の終了時に補助配列は復元されるので同じ配列を使い回せる。五因子を右から順に実行しても層数・座標数の評価は変わらない。
<!-- proof-end -->

ここで得たのは一軸の操作列の長さと総座標数である。例えば [固定基数Fourier変換の短い操作列](../FFT24/index.md#prop-fft24-radix-word) を使える長さ $b=\ell^j$ なら $C=1$、$D=O(1+\log b)$ とできる。任意の体でその根が存在するとはまだ仮定できない。また、操作列の長さはゲート数と同じではない。次講では各軸の長さが異なる場合でも、補助配列を軸間で貸し借りして総座標数を抑える。

## 6. 演習

### Level A

<a id="ex-fft26-a01"></a>

#### FFT26-A01 中間値の復元
- Level: A

有理数体で $A_1=3,A_2=-2$、初期値 $(x,z,y)=(2,4,5)$ とする。合成加算の四更新を追え。

<!-- solution-start -->
##### 詳細解答

[補助座標を復元する合成加算](#prop-fft26-composed-addition) の順に、$z=4+3\cdot2=10$、$y=5-2\cdot10=-15$、$z=10-3\cdot2=4$、$y=-15+2\cdot4=-7$ となる。結果は $(2,4,-7)$ で、$5+(-2)3\cdot2=-7$ と一致する。
<!-- solution-end -->

<a id="ex-fft26-a02"></a>

#### FFT26-A02 巡回埋め込み
- Level: A

$a=2,b=4$、Toeplitz係数 $(t_{-1},t_0,t_1)=(-1,4,2)$ とする。巡回係数と行列を作り、$x=(3,1)^{\mathsf T}$ の作用を確認せよ。

<!-- solution-start -->
##### 詳細解答

[巡回行列を経由するToeplitz加算](#prop-fft26-toeplitz-addition) の構成で剰余 $3,0,1$ は相異なるので $\lambda=(4,2,0,-1)$ である。

$$
L=\begin{pmatrix}4&-1&0&2\\2&4&-1&0\\0&2&4&-1\\-1&0&2&4\end{pmatrix}.
$$

$L(3,1,0,0)^{\mathsf T}=(11,10,2,-3)^{\mathsf T}$ であり、最初の二成分は $A(3,1)^{\mathsf T}=(12-1,6+4)^{\mathsf T}=(11,10)^{\mathsf T}$ に一致する。
<!-- solution-end -->

<a id="ex-fft26-a03"></a>

#### FFT26-A03 係数の漸化式
- Level: A

有理数体で $a=3,u=3,h=1+2X$ とする。定数項1で $f(3X)=hf\bmod X^3$ を満たす $f$ を求めよ。

<!-- solution-start -->
##### 詳細解答

[切断級数の共役分解](#lem-fft26-series-conjugacy) で $f_0=1,f_1=2/(3-1)=1,f_2=2f_1/(9-1)=1/4$ となる。従って $f=1+X+X^2/4$。左辺は $1+3X+9X^2/4$、右辺は $1+3X+(2+1/4)X^2$ で一致する。
<!-- solution-end -->

<a id="ex-fft26-a04"></a>

#### FFT26-A04 根の条件を失う場合
- Level: A

有理数体で $a=3,u=-1,h=1+X$ とする。定数項1の $f$ が存在するか判定せよ。

<!-- solution-start -->
##### 詳細解答

[切断級数の共役分解](#lem-fft26-series-conjugacy) の証明で得た係数比較（分母で割る前の式）を用いる。一次係数は $(-1-1)f_1=1$ なので $f_1=-1/2$ となる。二次係数は $(1-1)f_2=f_1=-1/2$ であり、左辺が零なので矛盾する。$u^2=1$ が [切断級数の共役分解](#lem-fft26-series-conjugacy) の分母非零条件を破っている。
<!-- solution-end -->

### Level B

<a id="ex-fft26-b01"></a>

#### FFT26-B01 Fourier側の対角係数
- Level: B

複素数体で $b=4,u=\mathrm i,\lambda=(1,2,0,0)$ とする。巡回行列のFourier側の対角係数を求め、入力 $(1,0,0,0)^{\mathsf T}$ の変換後の巡回作用を確認せよ。

<!-- solution-start -->
##### 詳細解答

[巡回行列を経由するToeplitz加算](#prop-fft26-toeplitz-addition) の式で $\mu_k=1+2u^k$ だから

$$
\mu=(3,1+2\mathrm i,-1,1-2\mathrm i).
$$

入力の第0成分だけが1なので、Fourier像の第 $k$ 成分は $u^{k\cdot0}=1$ である。従って対角作用後は $\mu$ となる。元の巡回行列の第一列は $\lambda$ だから直接作用は $(1,2,0,0)^{\mathsf T}$。逆Fourier変換により $\mu=F_4\lambda$ はこの列に戻る。[巡回Fourier変換の反転](../FFT1/index.md#thm-fft1-field-inversion) の式に $N=4,\zeta=u=\mathrm i$ を代入する。逆変換後の成分を $v_j=\frac14\sum_{k=0}^3\mu_ku^{-kj}$ と書くと、

$$
\begin{aligned}
4v_0&=3+(1+2\mathrm i)-1+(1-2\mathrm i)=4,\\
4v_1&=3-\mathrm i(1+2\mathrm i)+1+\mathrm i(1-2\mathrm i)=8,\\
4v_2&=3-(1+2\mathrm i)-1-(1-2\mathrm i)=0,\\
4v_3&=3+\mathrm i(1+2\mathrm i)+1-\mathrm i(1-2\mathrm i)=0.
\end{aligned}
$$

従って $v=(1,2,0,0)^{\mathsf T}$ である。
<!-- solution-end -->

<a id="ex-fft26-b02"></a>

#### FFT26-B02 二配列での符号付き交換
- Level: B

有理数体で $S=(3)$ とし、$(x,z)=(2,5)$ に $B=PQP W$ を右から順に作用させよ。ただし $P,Q,W$ は第5節の行列とする。

<!-- solution-start -->
##### 詳細解答

$W$ は $(-z,x)=(-5,2)$ を作る。右側の $P$ は第一成分に第二成分の3倍を加えるので $(1,2)$。$Q$ は第二成分から第一成分の $1/3$ を引くので $(1,5/3)$。最後の $P$ は $(1+3\cdot5/3,5/3)=(6,5/3)$ を作る。これは $(Sx,S^{-1}z)$ に等しく、[一因子の操作列の補題](#lem-fft26-occupied-workspace) の途中のブロック積を確認している。
<!-- solution-end -->

<a id="ex-fft26-b03"></a>

#### FFT26-B03 正標数での共役
- Level: B

$\mathbb F_7$ 上で $a=3,u=3,h=1+2X+X^2$ とする。$f$ とその切断逆元を求め、$f(3X)f(X)^{-1}=h$ を確認せよ。

<!-- solution-start -->
##### 詳細解答

$3-1=2$、$3^2-1=1$（法7）なので [切断級数の共役分解](#lem-fft26-series-conjugacy) を適用できる。$f_1=2/2=1$、$f_2=(2+1)/1=3$。従って $f=1+X+3X^2$ である。

[三角Toeplitz行列の逆](../FFT25/index.md#prop-fft25-toeplitz-inverse) から逆元の係数を $r_0,r_1,r_2$ とすれば $r_0=1,r_1=-1,r_2=-(r_1+3r_0)=-2$ なので、逆元は $1-X-2X^2$。積の二次係数は $-2-1+3=0$ である。$f(3X)=1+3X+27X^2=1+3X+6X^2$ なので、その逆元との積の一次係数は $3-1=2$、二次係数は $6-3-2=1$。確かに $h$ が得られる。
<!-- solution-end -->

<a id="ex-fft26-b04"></a>

#### FFT26-B04 等比評価の費用台帳
- Level: B

可逆対角因子が一層、三角Toeplitz因子一個の操作列が高々 $k(D+1)$ 層、補助座標数が高々 $m(C+1)a$ とする。等比格子上の評価と補間の費用を評価せよ。

<!-- solution-start -->
##### 詳細解答

[等比格子のNewton分解](../FFT25/index.md#lem-fft25-newton-factorization) の五因子は対角3個と三角Toeplitz2個である。逆順に各因子の逆を取っても同じ種類と個数になる。従ってどちらも層数は高々 $3+2k(D+1)$。各因子で [補助座標を復元する操作列](#def-fft26-restored-workspace) の条件を満たすため、補助配列は一因子分を使い回せる。全座標数は高々 $a+m(C+1)a$。順変換も逆変換も同じ境界である。
<!-- solution-end -->

### Level C

<a id="ex-fft26-c01"></a>

#### FFT26-C01 二次Toeplitz作用を補助配列とともに復元する
- Level: C

$\mathbb F_5$ 上で $a=2,b=4,u=2,h=1+3X$ とする。$f,S,S^{-1}$ を求め、$HBH^{-1}B^{-1}$ を入力 $x=(1,2)^{\mathsf T}$、補助値 $z=(3,4)^{\mathsf T}$ に作用させよ。$H=D_u\oplus I$、$B=\operatorname{diag}(S,S^{-1})$ とする。

<!-- solution-start -->
##### 詳細解答

$2^2=4,2^3=3,2^4=1$（法5）なので $u$ は原始4乗根であり $2a\le b\le6a$ を満たす。[切断級数の共役分解](#lem-fft26-series-conjugacy) の漸化式から $f_1=3/(2-1)=3$。$f=1+3X$ の切断逆元は $1-3X$ である。積は $1-9X^2$ となり、$X^2$ 以上を捨てれば1だからである。冪基底 $(1,X)$ で $S$ の二列は $f\cdot1,f\cdot X\bmod X^2$ の係数列、$S^{-1}$ の二列は逆元による同じ乗算の係数列である。従って

$$
S=\begin{pmatrix}1&0\\3&1\end{pmatrix},
\quad S^{-1}=\begin{pmatrix}1&0\\2&1\end{pmatrix},
\quad D_u=\operatorname{diag}(1,2).
$$

[使用中の補助座標を用いる一因子の操作列](#lem-fft26-occupied-workspace) の積を右から作用させる。まず $B^{-1}$ により

$$
x'=(1,2+2)=(1,4),\qquad z'=(3,9+4)=(3,3).
$$

次に $H^{-1}$ では $2^{-1}=3$ なので第一配列は $(1,12)=(1,2)$、第二配列は $(3,3)$ のままである。続く $B$ の作用は

$$
x''=(1,3+2)=(1,0),\qquad z''=(3,6+3)=(3,4).
$$

最後に $H$ を掛けても第一配列は $(1,0)$ のままで、第二配列は $(3,4)$ である。直接に $h(1+2X)=1+5X+6X^2$ を $X^2$ で切断すると $1$ なので、第一配列の結果も一致する。補助配列の値は零ではないが正確に復元された。
<!-- solution-end -->

## 参考文献

- OpenAI, [The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/layers.tex), 2026, §6.3（Lemma 6.3）。
