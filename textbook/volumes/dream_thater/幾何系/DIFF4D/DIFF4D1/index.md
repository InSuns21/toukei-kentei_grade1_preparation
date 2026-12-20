# DIFF4D1 4次元Hodge星・自己双対／反自己双対2形式

[4次元の中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form)は4次元多様体の中間次数の積を測りました。しかし、その正・負の方向を微分方程式の解として取り出すには計量が必要です。[GA6のHodge--de Rham同型](../../GA/GA6/index.md#thm-ga6-hodge-de-rham)では各コホモロジー類を調和形式で表せました。今回は2形式に特有の星の固有値が、交叉形式の正負にどう対応するかを証明します。後に曲率の半分を消す方程式を作る際にもこの分解を使います。

以下、点ごとの計算では向き付き正定値実内積4次元空間を使います。大域的な調和形式の議論では $(M,g)$ を滑らか・連結・向き付き・コンパクト・境界なしの4次元Riemann多様体とします。微分形式は実数値です。

<!-- definition-example-audit: strict -->

## 1. 2形式の6方向を分ける

接空間の正の正規直交基底を $e_1,\ldots,e_4$、双対な余接基底を $e^1,\ldots,e^4$ とします。双対とは $e^i(e_j)=\delta_{ij}$（$i=j$ なら1、それ以外は0）を満たすことです。$e^{ij}=e^i\wedge e^j$（$i<j$）と略記します。6個の $e^{ij}$ が2形式の正規直交基底です。体積形式は $dV=e^1\wedge e^2\wedge e^3\wedge e^4$ です。

[Hodge星作用素](../../GA/GA6/index.md#def-ga6-hodge-star)は次の関係で定まります。

$$
\alpha\wedge *\beta=\langle\alpha,\beta\rangle_g dV.
$$

4次元の2形式では補集合も2個の添字を持ちます。符号は添字を $1,2,3,4$ の順に並べ替える交換の回数で決まります。

| 入力 | 星を作用させた結果 |
| --- | --- |
| $e^{12}$ | $e^{34}$ |
| $e^{13}$ | $-e^{24}$ |
| $e^{14}$ | $e^{23}$ |
| $e^{34}$ | $e^{12}$ |
| $e^{24}$ | $-e^{13}$ |
| $e^{23}$ | $e^{14}$ |

例えば $e^{13}\wedge e^{24}=-dV$ なので、星の定義で内積1を得るには $-e^{24}$ が必要です。他の基底と $-e^{24}$ の外積は添字が重複して零です。従ってすべての入力に対する定義式が成立します。

[4次元の星の二乗](../../GBG/GBG27/index.md#prop-gbg27-star-involution)で確認したとおり、この表を二回適用すると恒等写像になり、星は内積も保ちます。正定値計量を使うことが重要です。

星の二乗が恒等写像なので、非零の固有ベクトルの固有値 $\lambda$ は $\lambda^2=1$ を満たします。表から $e^{12}+e^{34}$ と $e^{12}-e^{34}$ はそれぞれ $+1,-1$ の固有ベクトルです。この二方向を区別すると、外積の符号まで分かるようになります。

<a id="def-diff4d1-dual-forms"></a>

<!-- formal-statement-start -->
> **定義（自己双対・反自己双対2形式）**  
> 向き付き正定値4次元実内積空間の2形式 $\alpha$ について

$$
*\alpha=\alpha,\qquad *\alpha=-\alpha
$$

> をそれぞれ自己双対、反自己双対の条件とする。各条件を満たす線形部分空間を $\Lambda^+$、$\Lambda^-$ と書く。多様体上では各点でこの条件を満たす滑らかな2形式を考える。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d1-dual-forms -->
**定義の確認**。$\alpha=e^{12}+e^{34}$ に星を作用させると $e^{34}+e^{12}=\alpha$ です。一方 $\beta=e^{13}+e^{24}$ に対しては $*\beta=-e^{24}-e^{13}=-\beta$ です。両者は同じ点の実2形式で、前者は自己双対、後者は反自己双対です。
<!-- definition-example-end -->

任意の2形式から二つの方向を抽出するには、星の作用前後の平均と差を取ります。

<a id="prop-diff4d1-splitting"></a>

<!-- formal-statement-start -->
> **命題（2形式の自己双対直交分解）**  
> 向き付き正定値4次元実内積空間では、任意の2形式 $\alpha$ が

$$
\alpha=\alpha^++\alpha^-,
\qquad
\alpha^\pm=\tfrac12(\alpha\pm *\alpha)
$$

> と一意に分解される。二成分は直交し、$\Lambda^+$ と $\Lambda^-$ はそれぞれ3次元である。
<!-- formal-statement-end -->

### 証明の見取り図

星の二乗が恒等写像なので平均と差に再度星を作用させれば固有値を確認できます。基底を対にして各固有空間の次元も求めます。

<!-- proof-start -->
### 証明

[星の二乗と等長性](../../GBG/GBG27/index.md#prop-gbg27-star-involution)を使うと

$$
*\alpha^\pm=\tfrac12(*\alpha\pm\alpha)=\pm\alpha^\pm.
$$

二つの式を加えれば $\alpha$ に戻ります。$u\in\Lambda^+$、$v\in\Lambda^-$ なら

$$
\langle u,v\rangle_g=\langle *u,*v\rangle_g
=-\langle u,v\rangle_g,
$$

従って内積は零です。両方の空間に入る形式は $u=-u$ を満たすので零だけです。二つの分解の差を取れば、分解の一意性が従います。

上の基底表に従い、各符号の候補を

$$
u_1^\pm=(e^{12}\pm e^{34})/\sqrt2,
$$

$$
u_2^\pm=(e^{13}\mp e^{24})/\sqrt2,
$$

$$
u_3^\pm=(e^{14}\pm e^{23})/\sqrt2
$$

と置きます。それぞれ星の固有値は $\pm1$ で、元の基底の直交性から各符号内で正規直交しています。六つを合わせると互いに直交する6個の非零ベクトルなので、6次元の全空間を張ります。各固有空間の次元は3です。

多様体上では滑らかな局所正の正規直交余接基底で同じ計算ができます。恒等作用素を $I$ と書くと、二つの射影 $(I\pm *)/2$ は基底に依存せず滑らかです。従って各固有空間をファイバーとする階数3の部分ベクトル束が得られます。
<!-- proof-end -->

## 2. 外積の符号を計量で読む

2形式の外積は4形式になります。星で内積を表せるので、自己双対成分なら外積が正、反自己双対成分なら負に寄与します。

<a id="prop-diff4d1-wedge-sign"></a>

<!-- formal-statement-start -->
> **命題（2形式の外積と正負成分）**  
> 向き付き正定値4次元実内積空間の2形式 $\alpha,\beta$ について

$$
\alpha\wedge\beta=
(\langle\alpha^+,\beta^+\rangle_g-
\langle\alpha^-,\beta^-\rangle_g)dV.
$$

> 特に

$$
\alpha\wedge\alpha=
(|\alpha^+|_g^2-|\alpha^-|_g^2)dV.
$$
<!-- formal-statement-end -->

### 証明の見取り図

星の定義式に二度星を作用させて、外積を内積へ移します。直交する成分の交差項が消えることが核心です。

<!-- proof-start -->
### 証明

[Hodge星作用素の定義](../../GA/GA6/index.md#def-ga6-hodge-star)の第二入力に $*\beta$ を代入します。[星の二乗](../../GBG/GBG27/index.md#prop-gbg27-star-involution)から

$$
\alpha\wedge\beta=\langle\alpha,*\beta\rangle_g dV.
$$

[2形式の自己双対直交分解](#prop-diff4d1-splitting)を両辺の入力に使えば

$$
\langle\alpha,*\beta\rangle_g
=\langle\alpha^++\alpha^-,\beta^+-\beta^-\rangle_g.
$$

交差する二項は直交性から零です。残る二項が主張の式です。$\beta=\alpha$ を代入すれば二乗の式になります。
<!-- proof-end -->

例えば $e^{12}$ 自身は二乗外積が零ですが、その自己双対・反自己双対成分はどちらも非零です。零という値は成分の長さが等しく打ち消し合った結果であり、形式が零という意味ではありません。

## 3. 調和2形式にも分解が残るか

点ごとの分解だけでは、コホモロジー類の分解にはなりません。閉形式 $\omega$ でも $*\omega$ が閉とは限らないからです。そこで閉性に加えて余微分が零である[調和形式](../../GA/GA6/index.md#def-ga6-harmonic-form)に限定します。ここで $d$ は[外微分](../../GEO/GEO7/index.md#def-geo7-exterior-derivative)で、形式の次数を1上げます。

[余微分の定義](../../GA/GA6/index.md#def-ga6-codifferential)では、4次元で正の次数の形式に対して $\delta=-*d*$ です。[エネルギー恒等式と調和性の判定](../../GA/GA6/index.md#thm-ga6-energy)によれば、閉多様体（コンパクトで境界なし）で調和形式であることは $d\omega=0$ かつ $\delta\omega=0$ と同値です。2形式の積分内積を

$$
(\omega,\eta)_2=\int_M\langle\omega,\eta\rangle_g dV
$$

と書きます。

<a id="prop-diff4d1-harmonic-splitting"></a>

<!-- formal-statement-start -->
> **命題（調和2形式の自己双対分解）**  
> 閉向き付き滑らかな4次元Riemann多様体 $(M,g)$ の調和2形式の空間を $\mathcal H^2$ とする。星は $\mathcal H^2$ を保つ。従って

$$
\mathcal H^2=\mathcal H^+\oplus\mathcal H^-,
\qquad
\mathcal H^\pm=\{\omega\in\mathcal H^2:*\omega=\pm\omega\}.
$$

> この直和は積分内積について直交する。
<!-- formal-statement-end -->

### 証明の見取り図

調和形式の二つの零条件が星によって交換されることを確認し、点ごとの射影を適用します。

<!-- proof-start -->
### 証明

$\omega\in\mathcal H^2$ とします。前述の[調和性の判定](../../GA/GA6/index.md#thm-ga6-energy)で $d\omega=\delta\omega=0$ です。[余微分の式](../../GA/GA6/index.md#def-ga6-codifferential)から $*d(*\omega)=0$。3形式から1形式への星は可逆なので $d(*\omega)=0$ です。

また

$$
\delta(*\omega)=-*d(*(*\omega))=-*d\omega=0
$$

です。

再び[調和性の判定](../../GA/GA6/index.md#thm-ga6-energy)を適用して $*\omega$ も調和形式と分かります。

従って $\omega$ と $*\omega$ の線形結合である $\omega^\pm$ も調和形式です。

[自己双対・反自己双対成分への分解](#prop-diff4d1-splitting)から一意性と各点での直交性が従い、積分しても内積は零です。
<!-- proof-end -->

例えば平坦トーラス $\mathbb R^4/\mathbb Z^4$ では局所座標 $x^i$ の微分 $dx^i$ が平行移動で不変なので大域1形式を定めます。$dx^{ij}=dx^i\wedge dx^j$ と略記します。係数一定の $dx^{12}+dx^{34}$ は外微分が零で、星を取っても係数一定なので余微分も零です。従って[調和性の判定](../../GA/GA6/index.md#thm-ga6-energy)と[星の基底計算](#prop-diff4d1-splitting)から非零の自己双対調和形式です。

## 4. 交叉形式の正負と調和形式の次元

[de Rham比較定理](../../ATOP/ATOP41/index.md#thm-atop41-de-rham)は実係数のコホモロジーと微分形式のコホモロジーを同一視します。[積との整合性](../../ATOP/ATOP41/index.md#thm-atop41-ring)によって cup積は外積に対応し、基本類への評価は体積方向の積分になります。このため実係数に拡張した[中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form)は閉2形式の代表で

$$
Q([\omega],[\eta])=\int_M\omega\wedge\eta
$$

と書けます。

例えば代表 $\omega$ を $\omega+d\xi$ に変えても、$\eta$ が閉なら差は[次数付きLeibniz則](../../GEO/GEO7/index.md#thm-geo7-graded-leibniz)（$\xi$ の次数は1）から

$$
d(\xi\wedge\eta)=d\xi\wedge\eta-\xi\wedge d\eta=d\xi\wedge\eta
$$

となり、$\int_M d(\xi\wedge\eta)=0$ です。

ここで境界なしの[一般 Stokes の定理](../../GEO/GEO8/index.md#thm-geo8-general-stokes)を使いました。

[4次元多様体の符号数](../../TOP4D/TOP4D1/index.md#def-top4d1-signature)では交叉形式の実対称行列の正負の慣性指数を考えました。それらを $b_2^+,b_2^-$ と書きます。

<a id="thm-diff4d1-betti-sign"></a>

<!-- formal-statement-start -->
> **定理（調和2形式と交叉形式の慣性指数）**  
> 閉向き付き連結滑らかな4次元Riemann多様体 $(M,g)$ について

$$
b_2^\pm=\dim_{\mathbb R}\mathcal H^\pm,
$$

$$
b_2=b_2^++b_2^-,
\qquad
\sigma(M)=b_2^+-b_2^-.
$$

> ここで $b_2$ は第2 Betti数、$\sigma(M)$ は符号数である。従って正負の調和空間の次元は計量の選び方によらない。
<!-- formal-statement-end -->

### 証明の見取り図

調和代表を使って交叉形式を調和空間に移します。自己双対空間と反自己双対空間では、外積の積分がそれぞれ内積とその負になります。

<!-- proof-start -->
### 証明

[Hodge--de Rham同型](../../GA/GA6/index.md#thm-ga6-hodge-de-rham)と[de Rham比較定理](../../ATOP/ATOP41/index.md#thm-atop41-de-rham)を次数2で合成します。

$$
\mathcal H^2(M)\longrightarrow H^2(M;\mathbb R),
\quad \omega\longmapsto[\omega]
$$

は線形同型です。[調和2形式の自己双対分解](#prop-diff4d1-harmonic-splitting)から、調和空間は二つの部分空間の直和です。[2形式の外積と正負成分](#prop-diff4d1-wedge-sign)を使えば、$\omega^\pm,\eta^\pm$ に対して

$$
Q([\omega^+],[\eta^+])=(\omega^+,\eta^+)_2,
$$

$$
Q([\omega^-],[\eta^-])=-(\omega^-,\eta^-)_2,
$$

$$
Q([\omega^+],[\eta^-])=0.
$$

非零の滑らかな形式はある開集合で長さが正なので、その長さの二乗の積分は正です。従って各部分空間で正定値、負定値になります。各空間の積分内積の正規直交基底を取り、その連結を交叉形式の基底とすれば行列は

$$
\begin{pmatrix} I_p&0\\0&-I_q\end{pmatrix},
\quad p=\dim\mathcal H^+,\quad q=\dim\mathcal H^-.
$$

[慣性法則](../../../基礎科目/LA/LA6/index.md#thm-la6-inertia)により $p,q$ は交叉形式の正負の慣性指数です。全次元は直和の次元の和です。[4次元多様体の符号数](../../TOP4D/TOP4D1/index.md#def-top4d1-signature)は正負の慣性指数の差なので、残りの式も従います。交叉形式は計量によらず定義されるので $p,q$ も計量に依存しません。
<!-- proof-end -->

複素射影平面 $\mathbb{CP}^2$ では、局所複素座標の実部と虚部を交互に並べた順序を正とします。

[複素射影空間のコホモロジー環](../../ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)では二次の生成元 $h$ に対し $h^2$ の基本類への評価が1です。

従って実交叉行列は $(1)$、第2 Betti数は1です。

[調和2形式と交叉形式の慣性指数](#thm-diff4d1-betti-sign)で任意のRiemann計量に対して $\dim\mathcal H^+=1$、$\dim\mathcal H^-=0$ です。

非零の調和2形式は必ず自己双対となります。

向きを反転すると体積形式と交叉形式の符号が反転するので、正負が交換されます。

## 5. 演習

<a id="ex-diff4d1-a1"></a>

### DIFF4D1-A1 星の符号

- Level: A

標準向きのEuclid4空間で $*e^{24}$ と $*e^{23}$ を、外積の順序から求めてください。

<!-- solution-start -->
$e^{24}\wedge e^{13}$ の順序は $2,4,1,3$ で、逆転数は3です。従って $e^{24}\wedge(-e^{13})=dV$。他の基底との外積は零なので [Hodge星の定義](../../GA/GA6/index.md#def-ga6-hodge-star)から $*e^{24}=-e^{13}$ です。$e^{23}\wedge e^{14}$ の順序 $2,3,1,4$ の逆転数は2なので $*e^{23}=e^{14}$ です。
<!-- solution-end -->

<a id="ex-diff4d1-a2"></a>

### DIFF4D1-A2 二成分の計算

- Level: A

同じ空間で $\alpha=3e^{12}+e^{34}$ を自己双対・反自己双対に分けてください。

<!-- solution-start -->
$*\alpha=3e^{34}+e^{12}$ です。[直交分解](#prop-diff4d1-splitting)に代入すると

$$
\alpha^+=2(e^{12}+e^{34}),\qquad
\alpha^-=e^{12}-e^{34}.
$$

足せば元の形式に戻り、星で前者は不変、後者は符号反転します。
<!-- solution-end -->

<a id="ex-diff4d1-a3"></a>

### DIFF4D1-A3 外積の値

- Level: A

同じ空間で $\alpha=2e^{13}+3e^{24}$ の二乗外積を直接計算し、正負の長さの差と照合してください。

<!-- solution-start -->
各基底自身の二乗は零です。$e^{13}\wedge e^{24}=-dV$ で次数2同士は可換なので、交差項の合計は $-2\cdot2\cdot3\,dV=-12dV$ です。

星を作用させると $-2e^{24}-3e^{13}$ です。[自己双対直交分解](#prop-diff4d1-splitting)の射影公式に代入すると

$$
\alpha^+=(-e^{13}+e^{24})/2,\qquad
\alpha^-=5(e^{13}+e^{24})/2.
$$

長さの二乗は $1/2$ と $25/2$。差は $-12$ で[2形式の外積と正負成分](#prop-diff4d1-wedge-sign)と一致します。
<!-- solution-end -->

<a id="ex-diff4d1-a4"></a>

### DIFF4D1-A4 向き反転

- Level: A

計量は変えず向きだけを反転したとき、新しい星 $*'$ と元の星の関係を導き、調和2形式の正負の次元の変化を求めてください。

<!-- solution-start -->
新しい体積形式は $-dV$ です。[星の定義](../../GA/GA6/index.md#def-ga6-hodge-star)により

$$
\alpha\wedge *'\beta=-\langle\alpha,\beta\rangle_g dV
=\alpha\wedge(-*\beta).
$$

任意の $\alpha$ に対して成り立ち、星の一意性から $*'=-*$。[余微分の式](../../GA/GA6/index.md#def-ga6-codifferential)には星が二度現れます。

$$
\delta'=-*'d*'=-(-*)d(-*)=\delta.
$$

従って [調和性の判定](../../GA/GA6/index.md#thm-ga6-energy)により調和空間も変わりません。固有値が交換するので [調和2形式と交叉形式の慣性指数](#thm-diff4d1-betti-sign)から $b_2^{\prime+}=b_2^-$、$b_2^{\prime-}=b_2^+$ です。
<!-- solution-end -->

<a id="ex-diff4d1-b1"></a>

### DIFF4D1-B1 閉形式だけでは足りない

- Level: B

標準計量の平坦トーラス $\mathbb R^4/\mathbb Z^4$ で $\omega=\sin(2\pi x^1)dx^{12}$ とする。$d\omega=0$ だが $d(*\omega)$ は恒等的に零ではないことを確かめてください。

<!-- solution-start -->
ここで $dx^{ij}=dx^i\wedge dx^j$ は大域的に定まる周期的な1形式の外積です。$x^1$ は周期1の局所座標で、係数 $f=\sin(2\pi x^1)$ は他の座標に依存しません。[外微分](../../GEO/GEO7/index.md#def-geo7-exterior-derivative)と連鎖律から

$$
df=\sum_{a=1}^4\frac{\partial f}{\partial x^a}dx^a
=2\pi\cos(2\pi x^1)dx^1.
$$

各 $dx^a$ は閉形式なので、[次数付きLeibniz則](../../GEO/GEO7/index.md#thm-geo7-graded-leibniz)で $d(fdx^{12})=df\wedge dx^{12}$ です。従って

$$
d\omega=2\pi\cos(2\pi x^1)dx^1\wedge dx^{12}=0.
$$

星は係数を変えず $dx^{12}$ を $dx^{34}$ に移すので

$$
d(*\omega)=2\pi\cos(2\pi x^1)dx^{134}.
$$

$x^1=0$ で非零です。余微分も非零で、[調和性の判定](../../GA/GA6/index.md#thm-ga6-energy)の二条件のうち一方しか満たしません。このため閉形式全体では星による分解が閉形式にとどまるとは限りません。
<!-- solution-end -->

<a id="ex-diff4d1-b2"></a>

### DIFF4D1-B2 交叉形式から解の次元を求める

- Level: B

閉向き付き連結滑らかな4多様体で $b_1=2,\ \chi=8,\ \sigma=-2$ とする。$b_2^\pm$ と調和2形式の全次元を求めてください。

<!-- solution-start -->
[閉向き付き4次元多様体のEuler標数](../../TOP4D/TOP4D1/index.md#prop-top4d1-euler-duality)で $\chi=2-2b_1+b_2$ です。代入して $8=2-4+b_2$、従って $b_2=10$。

[調和2形式と交叉形式の慣性指数](#thm-diff4d1-betti-sign)から

$$
b_2^++b_2^-=10,\quad b_2^+-b_2^-=-2.
$$

加えると $2b_2^+=8$、差を取ると $2b_2^-=12$。従って正は4、負は6、全調和空間は10次元です。
<!-- solution-end -->

<a id="ex-diff4d1-b3"></a>

### DIFF4D1-B3 完全な自己双対形式

- Level: B

閉向き付き滑らかな4次元Riemann多様体で、滑らかな1形式 $\xi$ に対し $\omega=d\xi$ が自己双対なら $\omega=0$ を証明してください。

<!-- solution-start -->
[外微分の二乗が零になること](../../GEO/GEO7/index.md#thm-geo7-d-square-zero)から $d\omega=0$ です。[2形式の外積と正負成分](#prop-diff4d1-wedge-sign)により $\omega\wedge\omega=|\omega|_g^2dV$。

[次数付きLeibniz則](../../GEO/GEO7/index.md#thm-geo7-graded-leibniz)を次数1の $\xi$ に用いると

$$
d(\xi\wedge\omega)=d\xi\wedge\omega-\xi\wedge d\omega
=\omega\wedge\omega.
$$

境界なしの[一般 Stokes の定理](../../GEO/GEO8/index.md#thm-geo8-general-stokes)で積分は零です。従って $\int_M|\omega|_g^2dV=0$。連続な非負関数がどこかで正なら開集合で正の積分を持つので、$\omega=0$ です。
<!-- solution-end -->

<a id="ex-diff4d1-c1"></a>

### DIFF4D1-C1 平坦トーラスの正負調和基底

- Level: C

標準向き・標準計量の $T^4=\mathbb R^4/\mathbb Z^4$ について、$b_2=6$ としてよい。自己双対・反自己双対調和2形式の基底を作り、交叉行列と符号数を求めてください。

<!-- solution-start -->
六つの $dx^{ij}$ は周期的で滑らかです。係数一定なので外微分は零で、星の結果も係数一定なので余微分が零になります。[調和性の判定](../../GA/GA6/index.md#thm-ga6-energy)から全て調和形式です。各点で線形独立であり、[Hodge--de Rham同型](../../GA/GA6/index.md#thm-ga6-hodge-de-rham)による調和空間の次元6に達するので基底になります。

[自己双対直交分解](#prop-diff4d1-splitting)で求めた基底を使い

$$
u_1^\pm=(dx^{12}\pm dx^{34})/\sqrt2,
$$

$$
u_2^\pm=(dx^{13}\mp dx^{24})/\sqrt2,
$$

$$
u_3^\pm=(dx^{14}\pm dx^{23})/\sqrt2
$$

とします。各符号の星条件を満たし、線形結合なので調和です。基本領域の体積は1。点ごとの同符号間の内積が $\delta_{ij}$（$i=j$ なら1、それ以外は0）なので積分内積も $\delta_{ij}$ になります。

[2形式の外積と正負成分](#prop-diff4d1-wedge-sign)により同符号間の交叉値は正側で $\delta_{ij}$、負側で $-\delta_{ij}$、異符号間は0。実基底で交叉行列は $\operatorname{diag}(1,1,1,-1,-1,-1)$ です。従って正負は各3、符号数は0です。
<!-- solution-end -->

## 6. 次の問い

2形式の正負の分解ができました。次講では、接ベクトルを複素ベクトル空間上の作用素として扱う仕組みを使い、自己双対2形式とスピノルの片側がどう対応するかを調べます。
