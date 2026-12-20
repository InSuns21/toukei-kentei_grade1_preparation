# PQC2 格子の基底と双対格子

前講では、耐量子暗号の安全性は量子敵対者に対して困難であると仮定した問題に結び付けて評価することを学びました。ここからは格子の幾何学を構成します。[NDA3の格子と基本領域の定義](../../../代数系/NDA/NDA3/index.md#def-nda3-lattice)を復習し、暗号で必要な基底変換と整数値の内積を詳しく調べます。

線形代数では基底に実数係数を掛けて全空間を得ました。係数を整数に制限すると、連続的な空間ではなく規則的に並ぶ点の集合ができます。例えば $(2,0)$ と $(1,1)$ を整数係数で足すと $(2u+v,v)$ です。$(1,0)$ を得るには $v=0$、$2u=1$ が必要なので整数係数では作れません。ところが二本のベクトルは実数係数なら平面全体を張ります。こうした違いを、基底を選び直しても変わらない量によって記述します。

## 1. 実数係数から整数係数へ

本講では $n\ge1$ とし、$\mathbb R^n$ に標準Euclid内積 $\langle x,y\rangle=x^{\mathsf T}y$ とノルム $\|x\|=\sqrt{\langle x,x\rangle}$ を入れます。[内積の公理](../../../基礎科目/F0/F0-00E1/index.md#def-f0-00e1-inner-product)に従います。$x^{\mathsf T}$ は列ベクトル $x$ の転置です。本講では点を列ベクトルとみなし、文章中の $(x_1,\ldots,x_n)$ もその列を表すものとします。$I_n$ は $n$ 次単位行列（次元が明らかなときは $I$）、$\operatorname{diag}(a_1,\ldots,a_n)$ は対角成分が順に $a_i$ で他が0の行列です。基底は実線形独立な $n$ 本の列ベクトルを並べた行列で表します。

<a id="def-pqc2-lattice"></a>

<!-- formal-statement-start -->
> **定義（全階数格子と格子基底）**
>
> $b_1,\ldots,b_n$ を $\mathbb R^n$ の実線形独立なベクトルとし、$B=(b_1\ \cdots\ b_n)$ とする。このとき

$$
L(B)=B\mathbb Z^n
=\left\{\sum_{i=1}^{n}z_i b_i:z_i\in\mathbb Z\right\}
$$

> を $\mathbb R^n$ の全階数格子と呼び、順序付き組 $(b_1,\ldots,b_n)$ をその格子基底と呼ぶ。本講で格子という場合はこの全階数の場合を指す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc2-lattice -->
**定義の確認**：$B=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ とすると $\det B=2$ です。

[行列式による可逆性判定](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible)により $B$ は可逆、従って列は実線形独立です。

点 $(5,1)$ は $B(2,1)^{\mathsf T}=(5,1)^{\mathsf T}$ なので格子点です。

一般に $B(u,v)^{\mathsf T}=(2u+v,v)^{\mathsf T}$ なので、点 $(x,y)$ の基底座標は $v=y,\ u=(x-y)/2$ です。$(1,0)$ なら係数 $(1/2,0)$ が必要で格子点ではありません。

[基底展開の存在と一意性](../../../基礎科目/F0/F0-00E/index.md#prop-f0-00e-basis-expansion-unique)から別の整数係数で表すこともできません。
<!-- definition-example-end -->

格子は加法と符号反転で閉じます。実際に $Bz+Bw=B(z+w)$ と $-Bz=B(-z)$ であり、$z+w,-z$ は整数ベクトルです。ただし一般の実数倍では閉じません。

[NDA3の共体積の基底不変性の命題](../../../代数系/NDA/NDA3/index.md#prop-nda3-covolume-independent)では、格子点は有限の範囲に無数に集まらないことも示しました。ここでは座標ごとの上界を求め直します。[有界集合の定義](../../../基礎科目/F0/F0-00B/index.md#def-f0-00b-06)を使います。これは短いベクトルを探す問題で、候補を有限個に絞れる根拠になります。

<a id="thm-pqc2-discrete"></a>

<!-- formal-statement-start -->
> **定理（格子の有界集合内での有限性）**
>
> 可逆な実 $n$ 次正方行列 $B$ に対し、任意の有界集合 $S\subset\mathbb R^n$ と格子 $L(B)$ の共通部分は有限集合である。
<!-- formal-statement-end -->

### 証明の見取り図

格子点を基底座標へ戻し、各整数座標の大きさを一様に抑えます。

<!-- proof-start -->
### 証明

$S$ が有界なので、ある中心 $x_0$ と半径 $r>0$ があり、$x\in S$ なら $\|x-x_0\|<r$ です。

各座標について $|x_j|\le |(x_0)_j|+|x_j-(x_0)_j|\le |(x_0)_j|+r$ ですから、$R=r+\max_j|(x_0)_j|$ とすれば全座標が $|x_j|\le R$ を満たします。

$x=Bz\in S\cap L(B)$ なら $z=B^{-1}x$ です。

逆行列の成分を $a_{ij}$ と書くと

$$
|z_i|=\left|\sum_{j=1}^{n}a_{ij}x_j\right|
\le R\sum_{j=1}^{n}|a_{ij}|.
$$

右辺は $x$ に依存しない有限の定数です。ここで $i$ は基底座標の番号、$j$ は標準座標の番号です。各 $z_i$ は整数だから、この区間に入る候補は有限個しかありません。$n$ 個の有限集合の直積も有限なので $z$ の候補は有限個です。$B$ は写像として単射なので各 $z$ は高々一つの $x$ を与え、結論が従います。
<!-- proof-end -->

例えば上の格子では $v=y$、$u=(x-y)/2$ です。

$|x|,|y|\le2$ なら $|v|\le2$ と $|u|\le2$ になり、整数係数を有限個に絞れます。

なお実線形独立を落とし、実直線上で $1,\sqrt2$ の整数結合を許すと、異なる整数対から任意に近い点が生じます。

実際、$k\sqrt2$ の小数部分を $k=0,\ldots,N$ の $N+1$ 個取り、$[0,1)$ を $N$ 等分すると同一区間に二つ入ります。

差を取れば $0<|(k-l)\sqrt2-m|<1/N$ となる整数 $k-l\ne0,m$ が存在します。

無理性から差は0でないので、0に近づく非零点が生じます。

上の証明では $B^{-1}$ が存在しないため座標の上界を得られません。

## 2. 同じ格子を表す基底の条件

例えば $(2,0),(1,1)$ を $(2,0),(3,1)$ に変えると、第二ベクトルへ第一ベクトルを足しただけです。逆に新しい第二ベクトルから第一ベクトルを引けば元に戻ります。この二つの操作では整数係数のまま行き来できるため同じ格子を表します。

実基底の変換行列なら任意の実可逆行列を許しますが、格子基底を変更するには整数係数を保つ必要があります。

<a id="def-pqc2-unimodular"></a>

<!-- formal-statement-start -->
> **定義（整数ユニモジュラ行列）**
>
> 整数成分を持つ $n$ 次正方行列 $U$ が整数成分の逆行列を持つとき、整数ユニモジュラ行列と呼び、その集合を $\mathrm{GL}_n(\mathbb Z)$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc2-unimodular -->
**定義の確認**：$U=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ と $V=\begin{pmatrix}1&-1\\0&1\end{pmatrix}$ は共に整数成分で、$UV=VU=I$ です。従って $U$ は整数ユニモジュラ行列です。$\operatorname{diag}(2,1)$ は可逆ですが逆行列の第一対角成分が $1/2$ なので条件を満たしません。
<!-- definition-example-end -->

<a id="thm-pqc2-basis-change"></a>

<!-- formal-statement-start -->
> **定理（格子基底の整数変換判定）**
>
> 可逆な実 $n$ 次正方行列 $B,C$ に対して次の三条件は同値である。
>
> 1. $L(B)=L(C)$。
> 2. $C=BU$ を満たす $U\in\mathrm{GL}_n(\mathbb Z)$ が存在する。
> 3. $U=B^{-1}C$ は整数成分で、$\det U\in\{1,-1\}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

同じ格子なら互いの基底ベクトルを整数係数で書けます。逆変換が整数である条件を行列式で判定します。

<!-- proof-start -->
### 証明

1から2を示します。

$C$ の列 $c_j$ は $L(C)=L(B)$ に属するため、$c_j=Bu_j$ と書ける $u_j\in\mathbb Z^n$ が存在します。

列を並べれば $C=BU$、$U$ は整数行列です。

逆に $B$ の各列を $C$ の整数結合で表し、整数行列 $V$ を用いて $B=CV$ を得ます。

代入して $B=BUV$ なので、左から $B^{-1}$ を掛ければ $UV=I$ です。

また $C=CVU$ より $VU=I$。

従って $V=U^{-1}$ も整数成分です。

2から1を示します。任意の $z\in\mathbb Z^n$ について $Cz=B(Uz)\in L(B)$ なので $L(C)\subset L(B)$。任意の $w\in\mathbb Z^n$ について $Bw=C(U^{-1}w)\in L(C)$ なので逆包含も得ます。

2から3を示します。[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative)より $\det U\det U^{-1}=1$。両者は整数行列の行列式なので整数です。積が1となる整数対は $(1,1),(-1,-1)$ だけです。

3から2を示します。整数行列 $U$ の余因子行列の成分は整数の積と和で表されるため整数です。[余因子行列の基本恒等式](../../../基礎科目/LA/LA3C/index.md#thm-la3c-adjugate-identity)より

$$
U^{-1}=\frac{\operatorname{adj}U}{\det U}.
$$

$\det U=\pm1$ なら右辺は整数行列になります。$C=BU$ であり、[整数ユニモジュラ行列](#def-pqc2-unimodular)の条件を満たします。
<!-- proof-end -->

具体的に

$$
B=\begin{pmatrix}2&1\\0&1\end{pmatrix},
\quad C=\begin{pmatrix}2&3\\0&1\end{pmatrix},
\quad B^{-1}=\begin{pmatrix}1/2&-1/2\\0&1\end{pmatrix}
$$

ならば

$$
B^{-1}C
=\begin{pmatrix}1&1\\0&1\end{pmatrix}
$$

です。整数成分で行列式1なので、[格子基底の整数変換判定](#thm-pqc2-basis-change)より同じ格子です。逆に $\det C=\det B$ だけでは同じ格子とはいえません。$B=\operatorname{diag}(2,1)$ と $C=\operatorname{diag}(1,2)$ は同じ行列式ですが、$(1,0)$ は後者にだけ含まれます。この差は $B^{-1}C=\operatorname{diag}(1/2,2)$ が整数行列でないことに現れます。

## 3. 空間を一つのセルで代表させる

格子点の間隔を調べる際に、無限の点をそのまま扱うのは大変です。格子点だけ平行移動するなら同じ配置が繰り返されるので、座標の整数部分を除き、小数部分を集めます。境界で二重に数えないよう、座標の範囲を半開区間にします。これは[NDA3の基本領域](../../../代数系/NDA/NDA3/index.md#def-nda3-lattice)を基底 $B$ の記号で表したものです。

<a id="def-pqc2-domain"></a>

<!-- formal-statement-start -->
> **定義（格子の半開基本平行多面体）**
>
> 可逆な実 $n$ 次正方行列 $B$ に対し、

$$
P(B)=B[0,1)^n
=\left\{\sum_{i=1}^{n}t_i b_i:0\le t_i<1\right\}
$$

> を基底 $B$ に対応する格子の半開基本平行多面体と呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc2-domain -->
**定義の確認**：$B=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ なら $x=2t_1+t_2,y=t_2$ です。

従って $P(B)$ は $0\le y<1$ かつ $y\le x<y+2$ の領域です。

例えば $(3/2,1/2)$ は $t_1=(3/2-1/2)/2=1/2,t_2=1/2$ で属します。

$(5/2,1/2)$ は $t_1=1$ で右の境界なので含みません。
<!-- definition-example-end -->

<a id="thm-pqc2-tiling"></a>

<!-- formal-statement-start -->
> **定理（基本平行多面体による一意分割）**
>
> 格子 $L(B)$ と半開基本平行多面体 $P(B)$ に対して、任意の $x\in\mathbb R^n$ は一意に

$$
x=\ell+p,\qquad \ell\in L(B),\quad p\in P(B)
$$

> と表される。従って平行移動族 $\ell+P(B)$ は $\mathbb R^n$ を重なりなく覆う。
<!-- formal-statement-end -->

### 証明の見取り図

基底座標を整数部分と $[0,1)$ の小数部分に分解します。

<!-- proof-start -->
### 証明

$y=B^{-1}x$ と置きます。各座標について $z_i=\lfloor y_i\rfloor$（$y_i$ 以下の最大の整数）、$t_i=y_i-z_i$ と置くと $z_i\in\mathbb Z$ かつ $0\le t_i<1$ です。よって

$$
x=B(z+t)=Bz+Bt
$$

であり、$Bz\in L(B),Bt\in P(B)$ です。

一意性を示すため $Bz+Bt=Bz'+Bt'$ とします。両辺へ $B^{-1}$ を作用させると $z-z'=t'-t$ です。各座標は左辺が整数で右辺が $(-1,1)$ にあるため0しか取りません。従って $z=z'$ と $t=t'$ です。全ての点について存在と一意性が成立するので平行移動族は重複なく全空間を覆います。
<!-- proof-end -->

例えば同じ $B$ で $x=(7/2,-1/2)$ とすると

$$
B^{-1}x=(2,-1/2)^{\mathsf T}.
$$

整数部分は $(2,-1)$、小数部分は $(0,1/2)$ です。従って $\ell=B(2,-1)^{\mathsf T}=(3,-1)^{\mathsf T}$、$p=B(0,1/2)^{\mathsf T}=(1/2,1/2)^{\mathsf T}$。和は元の $x$ に一致します。負の座標では0に向けた切り捨てではなく床関数を使う点が大切です。

## 4. セルの体積と基底によらない量

単位立方体の各辺を基底の列ベクトルに移す線形写像が $B$ です。

単位立方体 $[0,1)^n$ はJordan可測で体積1なので、[線形写像の体積倍率](../../../基礎科目/RA/RA7/index.md#thm-ra7-linear-volume)を $A=B,E=[0,1)^n$ に適用できます。

可逆性は基底の実線形独立性から従います。

体積は $|\det B|$ となります。

NDA3で定義した[格子の共体積](../../../代数系/NDA/NDA3/index.md#def-nda3-lattice)と同じ量です（本講では余体積とも呼びます）。

基底に依存しないことはNDA3の[共体積の基底不変性](../../../代数系/NDA/NDA3/index.md#prop-nda3-covolume-independent)で証明済みですが、ここで整数基底変換の判定と結び付けて確認します。

<a id="def-pqc2-covolume"></a>

<!-- formal-statement-start -->
> **定義（格子の余体積）**
>
> 格子 $L(B)$ の基底 $B$ による半開基本平行多面体の体積を余体積（covolume）と呼び、$\operatorname{covol}(L(B))$ と書く。

$$
\operatorname{covol}(L(B))=|P(B)|=|\det B|.
$$

> ここで体積は $\mathbb R^n$ の通常の $n$ 次元体積である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc2-covolume -->
**定義の確認**：$B=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ では $P(B)$ の各水平断面が幅2で、高さの範囲が $[0,1)$ なので面積は $2\cdot1=2$ です。行列式も $2\cdot1-0\cdot1=2$ で一致します。負向きの基底 $(-b_1,b_2)$ では行列式が $-2$ ですが、体積は正なので絶対値が必要です。
<!-- definition-example-end -->

<a id="thm-pqc2-covolume-invariance"></a>

<!-- formal-statement-start -->
> **定理（余体積の基底不変性）**
>
> 可逆な実 $n$ 次正方行列 $B,C$ が同じ格子を表すなら、その余体積は基底によらず $|\det B|=|\det C|$ である。
<!-- formal-statement-end -->

### 証明の見取り図

格子基底の変換行列の行列式が $\pm1$ であることを使います。

<!-- proof-start -->
### 証明

[格子基底の整数変換判定](#thm-pqc2-basis-change)より $C=BU$、$\det U=\pm1$ です。[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative)を代入すると

$$
|\det C|=|\det(BU)|
=|\det B|\,|\det U|=|\det B|.
$$

[余体積の定義](#def-pqc2-covolume)により二つのセルの体積は一致します。
<!-- proof-end -->

基底を短く選び直すことはできても、同じ格子ならセルの体積は変わりません。次講ではこの量を凸体の体積と比較して非零格子点の存在を調べます。

## 5. 整数値の内積を取るもう一つの格子

元の格子 $L$ の任意の点に対し、内積が整数になるようなベクトルを探します。

例えば $2\mathbb Z$ の全ての点と掛け算したとき整数になる実数は $y=k/2$ です。

元の点の間隔が2なら、相手の点の間隔は $1/2$ です。

この関係を高次元へ拡張します。

[QMC3のランク1格子則における双対格子](../../QMC/QMC3/index.md#def-qmc3-dual-lattice)では整数周波数が生成ベクトルとの合同条件を満たすことを要求しました。

本講は一般の全階数格子を対象とし、その条件を全格子点との内積が整数になる条件として扱います。

<a id="def-pqc2-dual"></a>

<!-- formal-statement-start -->
> **定義（全階数格子の双対）**
>
> $L=L(B)\subset\mathbb R^n$ を全階数格子とする。標準Euclid内積に関して

$$
L^*=\{y\in\mathbb R^n:
\langle y,x\rangle\in\mathbb Z\ \text{for all }x\in L\}
$$

> を $L$ の双対格子と呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc2-dual -->
**定義の確認**：$L=\operatorname{diag}(2,3)\mathbb Z^2$ では、$(2,0)$ と $(0,3)$ との内積がそれぞれ $2y_1,3y_2$ なので、必要条件は両者が整数となることです。

逆に $y=(a/2,b/3)$、$a,b\in\mathbb Z$ なら、任意の $x=(2u,3v)\in L$ と内積を取ると $au+bv$ は整数です。

よって双対は $(1/2)\mathbb Z\times(1/3)\mathbb Z$ です。

例えば $(1/2,2/3)$ は属しますが $(1/3,0)$ は $(2,0)$ との内積 $2/3$ が整数でないので属しません。
<!-- definition-example-end -->

<a id="thm-pqc2-dual-basis"></a>

<!-- formal-statement-start -->
> **定理（双対格子の基底公式）**
>
> 可逆な実 $n$ 次正方行列 $B$ に対し、$B^{-\mathsf T}=(B^{-1})^{\mathsf T}$ と書くと、

$$
L(B)^*=B^{-\mathsf T}\mathbb Z^n.
$$

> 特に双対格子は全階数格子であり、$B^{-\mathsf T}$ の第 $i$ 列 $b_i^*$ は

$$
\langle b_j,b_i^*\rangle=\delta_{ji}
$$

> を満たす。ここで $\delta_{ji}$ は $j=i$ なら1、それ以外は0である。
<!-- formal-statement-end -->

### 証明の見取り図

任意の格子点との内積が整数になる条件を、基底との $n$ 個の内積が整数になる条件に置き換えます。

<!-- proof-start -->
### 証明

まず [双対格子](#def-pqc2-dual) の定義で $x=b_j$ とすると、全ての $j$ で $b_j^{\mathsf T}y\in\mathbb Z$ が必要です。行列 $B^{\mathsf T}$ の第 $j$ 行は $b_j^{\mathsf T}$ なので、これは

$$
B^{\mathsf T}y\in\mathbb Z^n
$$

と同値です。逆に $B^{\mathsf T}y=w\in\mathbb Z^n$ とします。任意の $x=Bz,z\in\mathbb Z^n$ に対して

$$
\langle y,x\rangle
=y^{\mathsf T}Bz
=(B^{\mathsf T}y)^{\mathsf T}z
=\sum_{j=1}^{n}w_j z_j\in\mathbb Z.
$$

従ってこの条件は十分でもあります。$B^{\mathsf T}$ は可逆ですから $B^{\mathsf T}y=w$ を解くと $y=B^{-\mathsf T}w$ となります。逆転置は可逆なので、その列は実線形独立であり、双対格子は全階数です。

第 $i$ 成分だけが1で他が0の標準基底ベクトルを $e_i$ と書きます。$b_i^*=B^{-\mathsf T}e_i$ とすると $B^{\mathsf T}b_i^*=e_i$ です。第 $j$ 成分を比較すると $b_j^{\mathsf T}b_i^*=\delta_{ji}$ を得ます。
<!-- proof-end -->

先ほどの斜めの基底について計算すると

$$
B^{-\mathsf T}=\begin{pmatrix}1/2&0\\-1/2&1\end{pmatrix}.
$$

従って $b_1^*=(1/2,-1/2)^{\mathsf T}$、$b_2^*=(0,1)^{\mathsf T}$ です。四つの内積は順に

$$
\begin{pmatrix}
\langle b_1,b_1^*\rangle&\langle b_1,b_2^*\rangle\\
\langle b_2,b_1^*\rangle&\langle b_2,b_2^*\rangle
\end{pmatrix}
=\begin{pmatrix}
2(1/2)&0\\
1/2-1/2&1
\end{pmatrix}=I.
$$

QMC3の例との対応も確認します。

$N=5,z=(1,2)^{\mathsf T}$ に対して、格子 $L=\mathbb Z^2+\mathbb Z(z/5)$ を考えます。

基底を $b_1=z/5,b_2=(0,1)^{\mathsf T}$ と取れます。

実際、$5b_1-2b_2=(1,0)^{\mathsf T}$ であり、両者が生成する整数結合は一致し、行列式は $1/5$ で非零です。

双対の基底との内積条件は $y_2\in\mathbb Z$ と $(y_1+2y_2)/5\in\mathbb Z$。

この二条件から $y_1\in\mathbb Z$ も従い、逆に $y\in\mathbb Z^2$ かつ $y_1+2y_2\equiv0\pmod5$ なら両条件を満たします。

よって[QMC3の双対格子](../../QMC/QMC3/index.md#def-qmc3-dual-lattice)と一致します。

逆行列の列をそのまま使うと、一般にはこの条件を満たしません。列を基底として並べているため、内積の式で転置が現れます。

<a id="cor-pqc2-dual-invariants"></a>

<!-- formal-statement-start -->
> **系（二重双対と余体積の逆数公式）**
>
> 全階数格子 $L\subset\mathbb R^n$ に対して

$$
(L^*)^*=L,\qquad
\operatorname{covol}(L^*)=\frac{1}{\operatorname{covol}(L)}
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

双対を取る操作を行列の逆転置として二度適用します。また逆行列の行列式は元の行列式の逆数です。

<!-- proof-start -->
### 証明

$L=L(B)$ とし、[双対格子の基底公式](#thm-pqc2-dual-basis)を適用すると $D=B^{-\mathsf T}$ が双対格子の基底行列です。$D^{\mathsf T}=B^{-1}$ なので、その逆行列は $B$ です。再び同公式を $D$ に適用すると

$$
(L^*)^*=L(D^{-\mathsf T})=L(B)=L.
$$

[余体積の定義](#def-pqc2-covolume)および[転置で行列式は変わらない性質](../../../基礎科目/LA/LA3B/index.md#thm-la3b-det-transpose)と[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative)より

$$
|\det D|=|\det(B^{-1})|
=\frac1{|\det B|}.
$$

従って余体積の逆数公式が得られます。
<!-- proof-end -->

$B$ の余体積2に対して上で計算した $D$ の余体積は $1/2$ です。ただし余体積が逆数になることは、双対格子が元の格子を一様に拡大縮小した形になるという意味ではありません。斜めの基底の例では、元の格子と異なる向きの基底が現れました。

## 6. 演習

<a id="pqc2-a01"></a>
### PQC2-A01 格子点の判定
- Level: A

$B=\begin{pmatrix}3&1\\0&2\end{pmatrix}$ とする。$(4,2)$、$(1,2)$、$(2,1)$ が格子点か判定せよ。

<!-- solution-start -->
**詳細解答**

[全階数格子の定義](#def-pqc2-lattice)に従い $B(u,v)^{\mathsf T}=(3u+v,2v)^{\mathsf T}$ を解きます。

$(4,2)$ では $v=1,u=1$、$(1,2)$ では $v=1,u=0$ なので属します。

$(2,1)$ では $v=1/2$ になり整数ではないので属しません。

$\det B=6\ne0$ なので別解はありません。
<!-- solution-end -->

<a id="pqc2-a02"></a>
### PQC2-A02 整数基底変換
- Level: A

$B=I_2$、$C=\begin{pmatrix}1&2\\1&3\end{pmatrix}$ とする。格子が一致することを示し、元の標準基底を $C$ の列の整数結合で書け。

<!-- solution-start -->
**詳細解答**

$U=B^{-1}C=C$ は整数行列で $\det U=3-2=1$。従って[格子基底の整数変換判定](#thm-pqc2-basis-change)より同じ格子です。逆行列は $\begin{pmatrix}3&-2\\-1&1\end{pmatrix}$ です。列を $c_1,c_2$ とすれば $3c_1-c_2=(1,0)^{\mathsf T}$、$-2c_1+c_2=(0,1)^{\mathsf T}$ で確認できます。
<!-- solution-end -->

<a id="pqc2-a03"></a>
### PQC2-A03 負の基底座標と代表元
- Level: A

$B=\operatorname{diag}(2,3)$、$x=(-1,8)^{\mathsf T}$ を取る。$x=\ell+p$、$\ell\in L(B),p\in P(B)$ の分解を求めよ。

<!-- solution-start -->
**詳細解答**

$B^{-1}x=(-1/2,8/3)^{\mathsf T}$ です。

[基本平行多面体による一意分割](#thm-pqc2-tiling)に従い整数部分を $z=(-1,2)^{\mathsf T}$ とすると $t=(1/2,2/3)^{\mathsf T}$。

従って $\ell=Bz=(-2,6)^{\mathsf T}$、$p=Bt=(1,2)^{\mathsf T}$ です。

両座標の $t$ が $[0,1)$ にあり、和が $(-1,8)^{\mathsf T}$ なので条件を満たします。
<!-- solution-end -->

<a id="pqc2-a04"></a>
### PQC2-A04 余体積と向き
- Level: A

$B=\begin{pmatrix}2&3\\1&1\end{pmatrix}$ とし、余体積を求めよ。また列を交換した基底の余体積も求めよ。

<!-- solution-start -->
**詳細解答**

$\det B=2-3=-1$ なので[余体積の定義](#def-pqc2-covolume)から余体積1です。交換後は $\begin{pmatrix}3&2\\1&1\end{pmatrix}$ で行列式 $3-2=1$、余体積1です。交換行列は整数成分で行列式 $-1$ なので、[整数変換判定](#thm-pqc2-basis-change)により同じ格子です。
<!-- solution-end -->

<a id="pqc2-a05"></a>
### PQC2-A05 双対格子の計算
- Level: A

$B=\begin{pmatrix}3&1\\0&2\end{pmatrix}$ の双対格子の基底を求め、二つの基底間の内積行列を確認せよ。

<!-- solution-start -->
**詳細解答**

$B^{-1}=\begin{pmatrix}1/3&-1/6\\0&1/2\end{pmatrix}$ なので[双対格子の基底公式](#thm-pqc2-dual-basis)より双対基底は $(1/3,-1/6)^{\mathsf T}$ と $(0,1/2)^{\mathsf T}$ です。

$$
B^{\mathsf T}B^{-\mathsf T}
=\begin{pmatrix}3&0\\1&2\end{pmatrix}
\begin{pmatrix}1/3&0\\-1/6&1/2\end{pmatrix}
=\begin{pmatrix}1&0\\1/3-1/3&1\end{pmatrix}=I.
$$

[余体積の定義](#def-pqc2-covolume)より、元は $3\cdot2=6$、双対は $(1/3)(1/2)=1/6$ です。[余体積の逆数公式](#cor-pqc2-dual-invariants)とも一致します。
<!-- solution-end -->

<a id="pqc2-b01"></a>
### PQC2-B01 基底の変更と真部分集合
- Level: B

$B=I_2$、$C=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ とする。$L(C)\subsetneq L(B)$ を証明し、$L(C)$ に属する整数点 $(x,y)$ の条件を求めよ。

<!-- solution-start -->
**詳細解答**

$C(u,v)^{\mathsf T}=(2u+v,v)^{\mathsf T}$ なので整数係数なら整数点で、包含が成立します。逆に整数点について $v=y,u=(x-y)/2$ となるため、$x-y$ が偶数であることが必要十分です。$(1,0)$ は差が奇数なので含まれず、真部分集合です。$\det C=2$ は $\pm1$ でないので[格子基底の整数変換判定](#thm-pqc2-basis-change)でも不一致を確認できます。
<!-- solution-end -->

<a id="pqc2-b02"></a>
### PQC2-B02 有限な候補の列挙
- Level: B

$B=\begin{pmatrix}2&1\\0&1\end{pmatrix}$ とする。$|x|\le1,|y|\le1$ を満たす全ての格子点 $(x,y)$ を列挙せよ。

<!-- solution-start -->
**詳細解答**

格子点は $(2u+v,v)$ なので、$v$ は $-1,0,1$ のいずれかです。

$v=-1$ のとき $-1\le2u-1\le1$ より $0\le u\le1$、点は $(-1,-1),(1,-1)$。

$v=0$ のとき $-1/2\le u\le1/2$ より $u=0$、点は $(0,0)$。

$v=1$ のとき $-1\le2u+1\le1$ より $-1\le u\le0$、点は $(-1,1),(1,1)$。

この5点で全てです。

[格子の有界集合内での有限性](#thm-pqc2-discrete)の座標の評価を具体的に行いました。
<!-- solution-end -->

<a id="pqc2-b03"></a>
### PQC2-B03 包含と双対
- Level: B

全階数格子 $L_1\subset L_2$ を取る。$L_2^*\subset L_1^*$ を示し、$L_1=2\mathbb Z,L_2=\mathbb Z$ で具体的に確認せよ。

<!-- solution-start -->
**詳細解答**

任意の $y\in L_2^*$ を取ります。

[双対格子の定義](#def-pqc2-dual)から任意の $x\in L_2$ に対して $\langle y,x\rangle$ は整数です。

$L_1$ の点はすべて $L_2$ の点でもあるので同じ性質を満たし、$y\in L_1^*$ です。

具体例では双対はそれぞれ $(1/2)\mathbb Z$ と $\mathbb Z$。

整数 $k$ は $(2k)/2$ と書けるので $\mathbb Z\subset(1/2)\mathbb Z$ です。

$1/2$ は左側に属さず真の包含です。
<!-- solution-end -->

<a id="pqc2-c01"></a>
### PQC2-C01 斜めの基底の変更と双対
- Level: C

$B=\begin{pmatrix}2&1\\0&3\end{pmatrix}$、$U=\begin{pmatrix}1&1\\1&2\end{pmatrix}$、$C=BU$ とする。同じ格子であること、余体積、$C^{-\mathsf T}=B^{-\mathsf T}U^{-\mathsf T}$ を確かめ、双対の基底が変わっても双対格子が変わらないことを示せ。

<!-- solution-start -->
**詳細解答**

まず

$$
C=\begin{pmatrix}3&4\\3&6\end{pmatrix},
\qquad \det U=2-1=1.
$$

$U$ は整数行列で行列式1なので、[格子基底の整数変換判定](#thm-pqc2-basis-change)より $L(C)=L(B)$ です。[余体積の定義](#def-pqc2-covolume)では $|\det B|=6$、$|\det C|=|18-12|=6$。

$(BU)^{-1}=U^{-1}B^{-1}$ なので、転置すると $C^{-\mathsf T}=B^{-\mathsf T}U^{-\mathsf T}$ です。実際に

$$
B^{-\mathsf T}=\begin{pmatrix}1/2&0\\-1/6&1/3\end{pmatrix},
\quad U^{-\mathsf T}=\begin{pmatrix}2&-1\\-1&1\end{pmatrix}
$$

を掛ければ

$$
B^{-\mathsf T}U^{-\mathsf T}
=\begin{pmatrix}1&-1/2\\-2/3&1/2\end{pmatrix}.
$$

一方 $C^{-1}=(1/6)\begin{pmatrix}6&-4\\-3&3\end{pmatrix}$ の転置も同じです。

$U^{-\mathsf T}$ は整数成分で行列式 $2-1=1$ なので、[整数変換判定](#thm-pqc2-basis-change)より $L(B^{-\mathsf T})=L(C^{-\mathsf T})$。

これらは[双対基底公式](#thm-pqc2-dual-basis)により同じ双対格子を表します。

また行列式は $1\cdot(1/2)-(-1/2)(-2/3)=1/6$ です。[余体積の定義](#def-pqc2-covolume)より余体積は $1/6$ であり、[余体積の逆数公式](#cor-pqc2-dual-invariants)とも一致します。
<!-- solution-end -->

## 7. 参考文献

- Chris Peikert, [A Decade of Lattice Cryptography (2016)](https://eprint.iacr.org/2015/939)：格子の基底・双対と格子問題。
- Jeffrey Hoffstein, Jill Pipher, Joseph H. Silverman, [An Introduction to Mathematical Cryptography, 2nd ed. (2014)](https://link.springer.com/book/10.1007/978-1-4939-1711-2)：格子の数学的基礎と暗号への接続。
