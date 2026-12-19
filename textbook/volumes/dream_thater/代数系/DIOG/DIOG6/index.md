# DIOG6 Weil高さ機械

前講では因子に付随する直線束の繊維を測って局所的な近さを作りました。しかし測り方には生成切断の選択が残ります。今回はその選択を変えても高さが一様有界な量しか変わらないことを証明します。さらに、直線束の積や写像による引戻しが高さの加法や合成に対応することを示し、有理点の有限性へ結び付けます。

以下 $X\subset\mathbb P^N_K$ は数体 $K$ 上の既約射影多様体とし、$P\in X(F)$ は任意の有限拡大 $F/K$ 上の点です。$v$ は $F$ の素点、$u$ は $K$ の素点を表します。$w_v$ と $a_v$ は [局所重み](../DIOG1/index.md#def-diog1-place-weight) の規約とします。対数は底2です。

## 1. 大域切断を揃える

[生成切断による繊維ノルム](../DIOG5/index.md#def-diog5-generated-norm) を任意の可逆層に適用したいところですが、負の次数を持つ直線束などでは大域切断が足りません。射影埋込みの座標切断を何回か掛けて、各チャートで定義された切断の分母を消します。

標準チャート $U_i=X\cap\{X_i\ne0\}$ はアフィンで、座標環は $K[X_j/X_i]$ の商です（[Projの標準開集合はアフィン](../../AG/AG3-09/index.md#thm-ag3-09-standard-open-affine)）。[可逆層](../../AG/AG2-06/index.md#def-ag2-06-invertible-sheaf) は局所的に構造層と同型なので [準連接](../../AG/AG3-06/index.md#def-ag3-06-quasicoherent) で [有限型](../../AG/AG3-06/index.md#def-ag3-06-finite-type-presentation) です。$\mathcal O_X(m)$ は標準チャート間の遷移比 $(X_j/X_i)^m$ で定まる可逆層です。$L$ とこれをテンソル積する操作をねじりと呼びます。$B^{-1}$ は $B$ の双対層を表します。

<a id="lem-diog6-global-generation"></a>

<!-- formal-statement-start -->
> **補題（ねじりによる大域生成）**
>
> 数体 $K$ 上の既約射影多様体 $X\subset\mathbb P^N$ と可逆層 $L$ を取る。十分大きい非負整数 $m$ に対して

$$
L(m)=L\otimes\mathcal O_X(m)
$$

> は有限個の大域切断で生成される。従って大域生成される可逆層 $A,B$ を選んで

$$
L\simeq A\otimes B^{-1}
$$

> と表せる。
<!-- formal-statement-end -->

### 証明の見取り図

各アフィンチャートで有限生成元を取ります。他のチャートとの重なりではそれらは局所化の分数なので、座標の十分大きな冪を掛ければ延長できます。

<!-- proof-start -->
### 証明

$\Gamma(U_i,L)$ は $U_i$ 上の切断全体の加群を表します。[アフィンスキーム上の準連接層と加群](../../AG/AG3-06/index.md#thm-ag3-06-affine-equivalence) により、有限型の $L$ に対応する各 $U_i$ 上の加群 $M_i=\Gamma(U_i,L)$ は有限生成です。有限生成元 $q_{i,k}$ を選びます。空のチャートは除きます。

$U_i\cap U_j$ は $U_j$ の主開集合 $D(X_i/X_j)$ です。従って同じ定理の局所化公式により、そこでの $q_{i,k}$ は

$$
q_{i,k}=\frac{u_{ijk}}{(X_i/X_j)^{n_{ijk}}},
\qquad u_{ijk}\in M_j,\ n_{ijk}\ge0
$$

と書けます。ここで $i$ は出発チャート、$k$ はそこでの加群生成元、$j$ は延長先チャートです。添字の組は有限個なので $m$ をすべての $n_{ijk}$ 以上に取ります。

$L(m)$ の $U_i$ 上の切断 $q_{i,k}X_i^m$ を考えます。[射影空間の $\mathcal O(d)$](../../AG/AG2-06/index.md#def-ag2-06-twisting-sheaf) の局所基底 $X_j^m$ に関して、重なりでは

$$
q_{i,k}X_i^m
=u_{ijk}(X_i/X_j)^{m-n_{ijk}}X_j^m.
$$

右辺は指数が非負なので $U_j$ 全体の切断になります。任意の二つの延長は元の $U_i$ と共通する密な開集合上で一致します。$X$ は既約かつ被約、$L(m)$ は局所自由なので、差の局所係数である正則関数が密な開集合で零なら全体で零です。よって延長は貼り合わさります。

$U_i$ では得られた切断 $q_{i,k}X_i^m$ が繊維を生成します。$q_{i,k}$ が加群を生成し、$X_i^m$ がそのチャート上の基底だからです。すべての $i,k$ を集めると全体の有限生成切断系となります。

$\mathcal O_X(m)$ も次数 $m$ の座標単項式、特に $X_i^m$ で生成されます。従って $A=L(m)$、$B=\mathcal O_X(m)$ と置けば $L=A\otimes B^{-1}$ です。
<!-- proof-end -->

例えば $\mathbb P^1$ の $\mathcal O(-1)$ は単独では生成できませんが、$m=1$ とすれば $\mathcal O(0)$ の切断1で生成でき、$\mathcal O(-1)=\mathcal O(0)\otimes\mathcal O(1)^{-1}$ と表せます。

## 2. 生成切断から高さへ

可逆層 $L$ が生成切断 $\mathbf s=(s_0,\ldots,s_r)$ を持つとします。各素点での長さには [生成切断による繊維ノルム](../DIOG5/index.md#def-diog5-generated-norm) を使います。

繊維の任意の非零元 $e\in L_P$ を選び、$s_j(P)=b_j e$ と書くと、生成性により少なくとも一つの $b_j$ が非零なので $[b_0:\cdots:b_r]$ は射影点です。

$e'=g e$ なら新しい係数は $b_j/g$ です。$g\ne0$ なので全座標の同時スカラー倍は射影点を変えません。

<a id="def-diog6-line-height"></a>

<!-- formal-statement-start -->
> **定義（生成切断による高さ）**
>
> 数体 $K$ 上の射影多様体 $X$ の可逆層 $L$ に、全点の繊維を生成する有限個の大域切断 $\mathbf s$ を与える。有限拡大 $F/K$ の点 $P\in X(F)$ と非零繊維元 $z\in L_P$ について、$F$ の全素点 $v$ を走る和で

$$
h_{\mathbf s}(P)=-\sum_v w_v\log_2\|z\|_{\mathbf s,v}
$$

> とする。$L=A\otimes B^{-1}$ と生成切断系 $\mathbf a,\mathbf b$ を与えた場合は $h_L(P)=h_{\mathbf a}(P)-h_{\mathbf b}(P)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog6-line-height -->
**定義の確認**：$X=\mathbb P^1$、$L=\mathcal O(1)$、$\mathbf s=(S,T)$、$P=[2:3]$ とします。$z=S(P)$ を取ると係数は $(1,3/2)$ です。

ノルムの逆数は実素点で $3/2$、2進素点で2、他は1です。和は $\log_2(3/2)+\log_2 2=\log_2 3$ です。基礎体は $\mathbb Q$ なので各重みは1です。

$z'=3z$ に替えると各ノルムは $a_v(3)$ 倍されます。負の対数には実素点で $-\log_2 3$、3進素点で $+\log_2 3$ が加わり、総和は変わりません。
<!-- definition-example-end -->

繊維の基底を $z$ 自身に選ぶと、[繊維ノルム](../DIOG5/index.md#def-diog5-generated-norm) の分子は1です。従ってこの高さは [射影高さ](../DIOG2/index.md#def-diog2-projective-height) $h([b_j])$ そのもので、和の有限性・非零繊維元の選択と数体拡大への不変性が [射影高さの不変性](../DIOG2/index.md#thm-diog2-height-invariance) から従います。切断が一つだけの場合には、その切断自身を繊維基底に選べば係数は1なので、高さは0です。

因子 $D$ に付随する可逆層を測る場合、台の外で $z=s_D(P)$ を選べば

$$
h_D(P)=\sum_v w_v\lambda_{D,v}(P).
$$

台の上でも繊維には別の非零元が存在するので高さは定義できます。局所Weil関数の式は台の外に限られることと、高さ自体の定義域を区別します。

## 3. 生成切断系を取り替える

同じ可逆層に対して二つの生成切断系を取ります。各標準アフィンチャートでは、一方の切断は他方の切断の正則係数による線形結合です。その正則係数を、射影座標の絶対値が最大となるチャートで評価します。

<a id="thm-diog6-bounded-difference"></a>

<!-- formal-statement-start -->
> **定理（生成切断系による高さの一様有界差）**
>
> 数体 $K$ 上の既約射影多様体 $X$ の可逆層 $L$ が二つの有限生成切断系 $\mathbf s,\mathbf t$ を持つとする。このとき定数 $C$ が存在し、任意の有限拡大上の点 $P\in X(\overline K)$ に対して

$$
|h_{\mathbf s}(P)-h_{\mathbf t}(P)|\le C.
$$

<!-- formal-statement-end -->

### 証明の見取り図

最大座標で割った座標は各素点で絶対値1以下です。そこで正則係数の多項式表示を一様に評価し、二つの切断系を相互に比較します。

<!-- proof-start -->
### 証明

[アフィンの加群と層の対応](../../AG/AG3-06/index.md#thm-ag3-06-affine-equivalence) と [完全性](../../AG/AG3-06/index.md#prop-ag3-06-exactness) により、$U_i$ 上の切断加群は $\mathbf s$ の制限で生成されます。理由は各茎で切断の一つが基底となり、層の自由加群からの射が全射になるからです。従って各 $t_k$ に対し

$$
t_k|_{U_i}=\sum_j c_{ikj}s_j|_{U_i},
\qquad c_{ikj}\in\Gamma(U_i,\mathcal O_X)
$$

と書けます。同様に $s_j$ を $t_k$ の正則係数による線形結合として表せます。

点 $P=[x_0:\cdots:x_N]$ と素点 $v$ を固定します。$a_v(x_i)$ が最大となる添字 $i$ を選ぶと $x_i\ne0$ であり、座標比 $y_j=x_j/x_i$ は

$$
a_v(y_j)\le1\qquad(0\le j\le N)
$$

を満たします。標準チャートの座標環は多項式環の商なので、各係数を座標比の多項式で代表できます。多項式を次のように表します。ここで $\alpha=(\alpha_0,\ldots,\alpha_N)$ は非負整数の組、$y^\alpha=\prod_{\ell=0}^N y_\ell^{\alpha_\ell}$ です。

$$
c(y)=\sum_\alpha d_\alpha y^\alpha.
$$

[素点ごとの絶対値](../DIOG1/index.md#def-diog1-place-weight) の乗法性により、各単項式の絶対値は係数の絶対値以下です。

$$
a_v(d_\alpha y^\alpha)\le a_v(d_\alpha).
$$

有限素点の絶対値は強三角不等式を満たします。これは [p進絶対値の非Archimedes三角不等式](../../ANF/ANF9/index.md#prop-anf9-ultrametric) と同じ性質で、数体上では付値の和が二つの付値の小さい方以上であることから従います。すなわち二項について $a_v(z+z')\le\max(a_v(z),a_v(z'))$ です。これを有限個の項に繰り返すと、各単項式の評価と合わせて

$$
a_v(c(y))\le\max_\alpha a_v(d_\alpha)
$$

を得ます。一方、無限素点の絶対値は [局所重みの規約](../DIOG1/index.md#def-diog1-place-weight) における通常の実または複素絶対値です。二項の三角不等式 $a_v(z+z')\le a_v(z)+a_v(z')$ を有限回繰り返すと

$$
a_v(c(y))\le\sum_\alpha a_v(d_\alpha)
$$

となります。

固定された数体 $K$ の素点 $u$ ごとに、両方向の多項式の係数評価と切断数を含む定数 $C_u\ge1$ を選びます。具体的には有限素点では多項式の全係数の絶対値の最大と1の最大値を取ります。無限素点では一つの線形結合に含まれる全多項式の全係数の絶対値を足し、そのような和の最大と1の最大値を取ります。多項式と係数は有限個しかないので、有限素点のほとんど全てで $C_u=1$ です。

繊維基底 $e$ に対する $\mathbf s,\mathbf t$ の係数の絶対値の最大をそれぞれ $M_s,M_t$ とします。$v$ が $u$ の上にあれば係数の絶対値は $u$ での値に等しいため、上の評価を線形結合に適用します。

$s_j(P)=b_j e$、$t_k(P)=d_k e$ とおけば $d_k=\sum_j c_{ikj}(P)b_j$ です。

有限素点では、先ほどの [強三角不等式](../../ANF/ANF9/index.md#prop-anf9-ultrametric) を各項に適用します。すると

$$
a_v(d_k)\le\max_j a_v(c_{ikj}(P))M_s
$$

です。

無限素点では、通常の絶対値の三角不等式を各項に適用します。すると

$$
a_v(d_k)\le\left(\sum_j a_v(c_{ikj}(P))\right)M_s
$$

です。いずれも $C_uM_s$ 以下です。逆方向にも同じ定数を使えるので

$$
M_t\le C_u M_s,\qquad M_s\le C_u M_t.
$$

両者は正ですから

$$
|\log_2 M_t-\log_2 M_s|\le\log_2 C_u.
$$

[生成切断による高さ](#def-diog6-line-height) の局所項の差はちょうどこの対数の差です。[数体拡大での重みの保存](../DIOG1/index.md#thm-diog1-weight-refinement) によって

$$
|h_{\mathbf s}(P)-h_{\mathbf t}(P)|
\le\sum_{u} w_u\log_2 C_u.
$$

右辺は有限和であり、点や拡大体によらない定数です。
<!-- proof-end -->

例えば $\mathcal O(1)$ の $(S,T)$ を $(2S,T)$ に替えると、各素点で二つの最大値の比は $C_v^{-1}$ 以上 $C_v$ 以下です。$C_\infty=C_2=2$、他は1と取れるので高さの差は高々2です。実際には原始整数座標によってもっと鋭い上界1を得られますが、定理は鋭さより一様性を目的としています。

## 4. 高さの同値類を使う

関数 $h,h'$ が全代数的点にわたって一様有界な差を持つとき $h=h'+O(1)$ と書きます。この関係は差の三角不等式によって推移的であり、対称性・反射性も満たす同値関係です。加法は同値類上で定まります。$L$ の同型類の集合をテンソル積で群としたものは [Cartier因子類と可逆層](../../AG/AG2-07/index.md#thm-ag2-07-cartier-picard) で学んだ $\operatorname{Pic}(X)$ です。

<a id="thm-diog6-height-machine"></a>

<!-- formal-statement-start -->
> **定理（Weil高さ機械）**
>
> 数体 $K$ 上の既約射影多様体 $X$ に対して、可逆層の同型類 $[L]$ には一様有界な差を同一視した高さの同値類が対応する。この対応は次を満たす。
>
> (i) $h_{\mathcal O_X(1)}$ は射影高さに一致する代表を持つ。
>
> (ii) 可逆層 $L,M$ に対し

$$
h_{L\otimes M}=h_L+h_M+O(1).
$$

> (iii) 数体上の射影多様体の射 $f:X\to Y$ と $Y$ 上の可逆層 $M$ に対し

$$
h_{f^*M}(P)=h_M(f(P))+O(1).
$$

> (iv) 主因子の高さは一様有界である。
<!-- formal-statement-end -->

### 証明の見取り図

生成切断の全組合せを積の切断にすると最大値がちょうど積になります。任意の可逆層は生成される層の商に直せるので、その等式を商まで延長します。

<!-- proof-start -->
### 証明

まず大域生成される可逆層 $A,B$ と生成切断系 $(a_i),(b_j)$ を取ります。全組合せ $a_i\otimes b_j$ は各点の繊維で非零な組が存在するため、積の生成切断系です。局所基底 $e_A,e_B$ に対する係数を $\alpha_i,\beta_j$ とすると

$$
\max_{i,j}a_v(\alpha_i\beta_j)
=(\max_i a_v(\alpha_i))(\max_j a_v(\beta_j)).
$$

負の値を取り得る係数でも絶対値は非負で、各最大値を達成する二添字を組み合わせれば等号が成立します。対数と重み付き和を取ると積の高さは二つの高さの和に正確に等しくなります。

[ねじりによる大域生成](#lem-diog6-global-generation) により任意の $L$ を $A\otimes B^{-1}$ と表せます。別の表示 $A'\otimes (B')^{-1}$ があるとすると $A\otimes B'\simeq A'\otimes B$ です。同型は繊維基底を非零スカラー倍まで対応させるため、生成切断を同型で移しても射影座標の比は変わりません。[高さの一様有界差](#thm-diog6-bounded-difference) をこの二つの生成系に適用すると

$$
h_A+h_{B'}=h_{A'}+h_B+O(1).
$$

従って $h_A-h_B=h_{A'}-h_{B'}+O(1)$ で、商表示に依存しない同値類を得ます。$M=C\otimes E^{-1}$ と書けば積は $(A\otimes C)\otimes(B\otimes E)^{-1}$ です。積の等式を分子と分母に適用して (ii) を得ます。

(i) は $\mathcal O_X(1)$ の座標切断が生成系となるため、[生成切断による高さ](#def-diog6-line-height) が射影高さに一致することから従います。

(iii) ではまず $M$ が生成切断系 $(s_j)$ を持つ場合を考えます。[アフィン射による引戻し](../../AG/AG3-06/index.md#prop-ag3-06-affine-base-change) により、各点 $P$ で引戻した繊維は $M_{f(P)}$ と同一視されます。その同一視の下で切断の値は

$$
(f^*s_j)(P)=s_j(f(P))
$$

です。従って生成性が保たれ、座標係数の最大値も一致します。このため高さは正確に $h_M\circ f$ になります。

一般の $M$ も二つの生成される層の商で表し、両者を引き戻せば同じ式が有界差を除いて成立します。有界な関数を $f$ と合成しても有界です。

(iv) 主因子の可逆層は自明なので生成切断1による高さ0を持ちます。[Cartier因子類と可逆層](../../AG/AG2-07/index.md#thm-ag2-07-cartier-picard) により線形同値な因子の可逆層は同型ですから、それらの高さも有界差しかありません。
<!-- proof-end -->

例えば $\mathbb P^1$ の写像 $f([S:T])=[S^d:T^d]$（$d\ge1$）では $f^*\mathcal O(1)=\mathcal O(d)$ です。局所基底 $S,T$ の引戻しは $S^d,T^d$ で、遷移比は元の比の $d$ 乗になるからです。ここでは

$$
h(f(P))=d\,h(P)
$$

が最大値の $d$ 乗から正確に成立します。一般の射や高さ代表では有界な誤差を伴う点が重要です。

## 5. 高さが有限性を生む条件

閉埋込みは像が閉部分多様体であり、その像と元の多様体が同型になる射です。ある正の整数 $m$ に対して $L^{\otimes m}$ が射影空間への閉埋込みから引き戻した $\mathcal O(1)$ と同型になるという条件が、射影多様体上の ample（豊富）な可逆層の条件です。例えば $\mathcal O(1)$ は元の射影埋込みで $m=1$ が使えます。$\mathcal O(d)$（$d>0$）は [Veronese写像の埋め込み](../../AG/AG2-03/index.md#prop-ag2-03-veronese-embedding) により閉埋込みを与えます。

<a id="thm-diog6-ample-northcott"></a>

<!-- formal-statement-start -->
> **定理（豊富な可逆層の高さの有限性）**
>
> 数体 $K$ 上の既約射影多様体 $X$ と ample な可逆層 $L$ を取る。正整数 $d$、実数 $B$ に対し

$$
\{P\in X(\overline K):
[K(P):K]\le d,\ h_L(P)\le B\}
$$

> は有限である。ここで $K(P)$ は点の座標比で生成される最小の定義体であり、$h_L$ は高さの同値類の任意の代表である。
<!-- formal-statement-end -->

### 証明の見取り図

正の冪で射影埋込みに移せば、$m h_L$ が射影高さと有界差になります。射影点の座標比の高さと次数を制限し、Northcottの有限性を適用します。

<!-- proof-start -->
### 証明

ample の条件より $i:X\hookrightarrow\mathbb P^r$ と $m\ge1$ があって $L^{\otimes m}\simeq i^*\mathcal O(1)$ です。[Weil高さ機械](#thm-diog6-height-machine) の加法性を $m$ 回使い、関手性も適用すると定数 $C\ge0$ が存在して

$$
h(i(P))\le m h_L(P)+C\le mB+C.
$$

$i$ は $K$ 上の射なので $i(P)$ は $K(P)$ 上の点です。従って座標比は次数が $[K:\mathbb Q]d$ 以下の代数的数となります。

射影点 $Q=[x_0:\cdots:x_r]$ で $x_j\ne0$ を選び、各比 $y_k=x_k/x_j$ を取ります。座標を $x_j$ で割った代表元に [射影高さの不変性](../DIOG2/index.md#thm-diog2-height-invariance) を適用すると、全素点で

$$
\max(1,a_v(y_k))\le\max_l a_v(y_l).
$$

対数を取り重み付き和を計算すると $h([1:y_k])\le h(Q)\le mB+C$ です。[Northcottの有限性](../DIOG3/index.md#thm-diog3-northcott) は乗法的高さ $H$ の上限についての定理です。$mB+C<0$ なら射影高さの非負性により対象点はありません。そうでなければ各座標比の乗法的高さは

$$
H(y_k)=2^{h([1:y_k])}\le2^{mB+C}
$$

であり、次数は $[K:\mathbb Q]d$ 以下です。この二つの上限を [Northcottの有限性](../DIOG3/index.md#thm-diog3-northcott) に代入すると、各 $y_k$ は有限集合に属します。添字 $j$ も有限個なので、そのような $Q$ は有限個です。

$i$ は閉埋込みなので代数閉包上でも単射です。従って各 $Q$ に対応する $P$ は高々一つであり、求める集合は有限です。高さの代表を変えても一様有界な差しかなく、上限 $B$ を一定量増やすだけなので有限性は保たれます。
<!-- proof-end -->

自明な可逆層では高さ0の代表があり、$\mathbb P^1(\mathbb Q)$ は無限集合です。従って単に可逆層から高さを作れるだけでは有限性を保証できません。また高さの下界も得られます。射影高さは非負なので $m h_L(P)\ge-C$、つまり $h_L(P)\ge-C/m$ です。

次講ではこの有界誤差を反復極限で取り除く正準高さを構成します。

## 6. 演習

<a id="ex-diog6-a01"></a>

### DIOG6-A01

- Level: A

$P=[2:5]$ の $\mathcal O(1)$ の高さを座標切断で求めてください。

<!-- solution-start -->
**詳細解答**

[生成切断による高さ](#def-diog6-line-height) は射影高さです。整数座標2,5は互いに素なので [原始整数座標による射影高さ](../DIOG2/index.md#thm-diog2-rational-height) から $\log_2 5$ です。
<!-- solution-end -->

<a id="ex-diog6-a02"></a>

### DIOG6-A02

- Level: A

$\mathcal O(2)$ の生成系 $(S^2,ST,T^2)$ で同じ点の高さを計算してください。

<!-- solution-start -->
**詳細解答**

$S(P)^2$ を繊維基底に選ぶと三つの切断の係数は $(1,5/2,25/4)$ です。[生成切断による高さ](#def-diog6-line-height) が測る射影点は、全係数に4を掛けた $[4:10:25]$ です。最大公約数は1、最大値25なので [原始整数座標による射影高さ](../DIOG2/index.md#thm-diog2-rational-height) は $\log_2 25=2\log_2 5$ です。
<!-- solution-end -->

<a id="ex-diog6-a03"></a>

### DIOG6-A03

- Level: A

自明層の生成切断を $(1,3)$ とした高さはいくつですか。生成切断1だけの場合と比較してください。

<!-- solution-start -->
**詳細解答**

どの点でも係数が $(1,3)$ なので高さは $h([1:3])=\log_2 3$ です。切断1だけなら0です。差は定数 $\log_2 3$ で [高さの一様有界差](#thm-diog6-bounded-difference) と整合します。
<!-- solution-end -->

<a id="ex-diog6-a04"></a>

### DIOG6-A04

- Level: A

$L=\mathcal O(1)$ の座標切断の高さを $h$ とします。$L^{-1}$ の代表を生成層の商で作り、$h_{L^{-1}}(P)$ を求めてください。

<!-- solution-start -->
**詳細解答**

$L^{-1}=\mathcal O_X\otimes L^{-1}$ と表し、分子を切断1で、分母を座標切断で測ります。[生成切断による高さ](#def-diog6-line-height) より $0-h(P)=-h(P)$ です。負の高さを持っても射影高さの非負性とは矛盾しません。
<!-- solution-end -->

<a id="ex-diog6-b01"></a>

### DIOG6-B01

- Level: B

$\mathcal O(1)$ の生成切断 $(S,T)$ と $(3S,T)$ の高さの差の絶対値が $\log_2 3$ 以下であることを、素点ごとの評価で示してください。

<!-- solution-start -->
**詳細解答**

無限素点では $M=\max(a_v(S),a_v(T))$、$M'=\max(3a_v(S),a_v(T))$ なので

$$
1\le M'/M\le3
$$

です。有限素点 $v$ が3の上にあれば $a_v(3)=1/3$ なので

$$
1/3\le M'/M\le1
$$

です。3の上以外の有限素点では比は1です。

数体拡大でも実・複素素点の重みの合計と3の上の重みの合計はそれぞれ1です。[局所重みの保存](../DIOG1/index.md#thm-diog1-weight-refinement) により、正の寄与の和は高々 $\log_2 3$、負の寄与の和は少なくとも $-\log_2 3$ です。全体もこの区間に入ります。
<!-- solution-end -->

<a id="ex-diog6-b02"></a>

### DIOG6-B02

- Level: B

$\mathbb P^1$ の射 $f([S:T])=[S^3:T^3]$ に対し、$h(f(P))=3h(P)$ を全素点から示してください。

<!-- solution-start -->
**詳細解答**

$S,T$ は同時に零にならないので出力も射影点です。各素点で $\max(a_v(S^3),a_v(T^3))=\max(a_v(S),a_v(T))^3$ です。[射影高さ](../DIOG2/index.md#def-diog2-projective-height) に代入すると対数は3倍、重み付き和も3倍です。
<!-- solution-end -->

<a id="ex-diog6-b03"></a>

### DIOG6-B03

- Level: B

$L=\mathcal O(-1)$ の高さが上から有界でも有理点の有限性が成り立たないことを示してください。

<!-- solution-start -->
**詳細解答**

[Weil高さ機械](#thm-diog6-height-machine) の加法性によって $h_L=-h_{\mathcal O(1)}$ を代表に選べます。各正整数 $n$ について $P_n=[1:n]$ は互いに異なる有理点で $h_L(P_n)=-\log_2 n\le0$ です。従って次数1、上限0でも無限個あります。この層は ample ではありません。実際、もし正の冪が閉埋込みに対応すればその高さは下から有界ですが、この列では負の無限大に向かいます。
<!-- solution-end -->

<a id="ex-diog6-c01"></a>

### DIOG6-C01

- Level: C

$X$ 上の ample な $L$ について $h_L(P)\le B$ を満たす点の集合が有界次数条件なしでは無限になり得ることを $\mathbb P^1$ で示し、$K=\mathbb Q$、$X=\mathbb P^1$、$L=\mathcal O(2)$、次数1、$B=2$ の場合の点を全て列挙してください。高さには生成切断 $(S^2,ST,T^2)$ による代表を用いてください。

<!-- solution-start -->
**詳細解答**

$P=[1:\zeta]$ とし $\zeta$ を任意の1の根とします。ある正整数 $n$ で $\zeta^n=1$ なので各素点で $a_v(\zeta)^n=1$、つまり $a_v(\zeta)=1$。従って射影高さ0で、[Weil高さ機械](#thm-diog6-height-machine) の座標積による代表 $h_{\mathcal O(2)}=2h$ も0です。相異なる1の根は無限個あるので次数制限を落とせません。

次に有理点は [原始整数座標](../DIOG2/index.md#def-diog2-primitive-coordinates) $(a,b)$ を持ちます。生成切断 $(S^2,ST,T^2)$ による高さは各素点で

$$
\max(a_v(a)^2,a_v(a)a_v(b),a_v(b)^2)
=\max(a_v(a),a_v(b))^2
$$

となるため、正確に射影高さの2倍です。[原始整数座標による射影高さ](../DIOG2/index.md#thm-diog2-rational-height) から、同じ代表で

$$
2\log_2\max(|a|,|b|)\le2
$$

なので最大値は2以下です。

$a=0$ の場合は $[0:1]$ のみ。$a>0$ に符号を揃えると $a=1$ で $b=-2,-1,0,1,2$ の5個、$a=2$ で $b=-1,1$ の2個です。

合計8点です。これは [豊富な可逆層の高さの有限性](#thm-diog6-ample-northcott) の具体例です。
<!-- solution-end -->
