# DIOG17 近接関数と計数関数

[DIOG6のWeil高さ機械](../DIOG6/index.md#thm-diog6-height-machine) では各素点の寄与を足し合わせました。しかし、実数として零に近づく点と、ある素数で零に近づく点は、同じ高さを持っていても算術的には違います。今回は素点を二群に分け、許された素点での近さと、それ以外で因子に出会う量を別々に測ります。この分解から整数点条件を読み取ります。

## 1. 高さを二つに分ける

数体 $K$ 上の既約射影多様体 $X$、Cartier因子 $D$ を取ります。因子の台 $|D|$ は局所方程式が単元でない点の集合です。[局所Weil関数](../DIOG5/index.md#def-diog5-local-weil) の一つのノルムを固定し、$P\in X(F)\setminus |D|$（$F/K$ は有限拡大）での値を $\lambda_{D,v}(P)$ とします。$v$ は $F$ の素点、$w_v$ は [素点ごとの局所重み](../DIOG1/index.md#def-diog1-place-weight) です。対数は底2で統一します。

$S$ は $K$ の素点の有限集合で、全無限素点を含むとします。$S_F$ はその上にある $F$ の素点全部です。$S_F$ では近づくことを許し、それ以外の有限素点での寄与を別に集めます。

<a id="def-diog17-proximity-counting"></a>

<!-- formal-statement-start -->
> **定義（近接関数と計数関数）**
>
> 数体 $K$ 上の既約射影多様体 $X$、Cartier因子 $D$、その固定した局所Weil関数、全無限素点を含む有限集合 $S$ を取る。有限拡大 $F/K$ の点 $P\in X(F)\setminus |D|$ に対し、

$$
m_{D,S}(P)=\sum_{v\in S_F}w_v\lambda_{D,v}(P),\qquad
N_{D,S}(P)=\sum_{v\notin S_F}w_v\lambda_{D,v}(P)
$$

> をそれぞれ近接関数、計数関数とする。ここで $S_F$ は $S$ の上の素点の集合である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog17-proximity-counting -->
**定義の確認**：$K=F=\mathbb Q$、$X=\mathbb P^1$、座標 $[x:y]$、$D$ を $y=0$ とします。[局所Weil関数の具体式](../DIOG5/index.md#def-diog5-local-weil) から $\lambda_{D,v}=\log_2(\max(a_v(x),a_v(y))/a_v(y))$ です。$P=[5:12]$ は $y\ne0$ なので定義域に入ります。実素点では分子・分母とも12、有限素点では互いに素な整数座標なので最大値1です。$12=2^2\cdot3$ より2進で2、3進で $\log_2 3$、他は0です。$S=\{\infty,2\}$ なら $m=2$、$N=\log_2 3$ となります。
<!-- definition-example-end -->

各項は有限でも、有限素点は無限個あります。和が定義できる理由は、繊維の基底を点で固定すると生成切断系の係数が有限個の代数的数となり、その非零係数はほとんどすべての有限素点で単元だからです。生成系の商で作ったノルムでも同じです。

<a id="thm-diog17-height-splitting"></a>

<!-- formal-statement-start -->
> **定理（高さの近接・計数分解）**
>
> 数体 $K$ 上の既約射影多様体 $X$、Cartier因子 $D$、全無限素点を含む有限集合 $S$ と、生成切断系の商による固定したノルムを取る。任意の有限拡大 $F/K$ の点 $P\in X(F)\setminus |D|$ で

$$
h_D(P)=m_{D,S}(P)+N_{D,S}(P)
$$

> が成立する。また二つの部分和は点の定義体を拡大しても変化しない。生成切断系を取り替えた場合、各部分和は点と定義体によらない有界量だけ変わる。
<!-- formal-statement-end -->

### 証明の見取り図

全素点の和を二分し、拡大した素点の重みを元の素点ごとに集めます。ノルム変更では局所ごとの誤差を足します。

<!-- proof-start -->
### 証明

[生成切断による高さ](../DIOG6/index.md#def-diog6-line-height) において非零繊維元を $s_D(P)$ に取ると、$h_D(P)=\sum_v w_v\lambda_{D,v}(P)$ です。有限和を $S_F$ とその補集合に分ければ第一の等式になります。

$E/F$ を有限拡大とします。$u$ を $E$ の素点とし、$u\mid v$ なら絶対値は $F$ 上で一致します。生成切断の係数は $F$ に属するため $\lambda_{D,u}(P)=\lambda_{D,v}(P)$ です。[数体拡大における局所重みの保存](../DIOG1/index.md#thm-diog1-weight-refinement) により

$$
\sum_{u\mid v}w_u\lambda_{D,u}(P)
=\lambda_{D,v}(P)\sum_{u\mid v}w_u
=w_v\lambda_{D,v}(P).
$$

$u$ が $S_E$ に入ることと $v$ が $S_F$ に入ることは同値です。よって両部分和がそれぞれ不変です。

[生成切断系による高さの一様有界差](../DIOG6/index.md#thm-diog6-bounded-difference) の証明では、基礎体の素点 $q$ ごとに $C_q\ge1$ を選び、$v\mid q$ における局所対数の差を $\log_2 C_q$ 以下に抑えました。生成される二つの層の商では分子・分母の二つの定数の積を取ります。異なる商表示も交差積により同じ層の二つの生成系の比較になります。従ってほとんどすべての $q$ で $C_q=1$ とでき、どちらの部分和の差も

$$
\sum_{q}w_q\log_2 C_q
$$

以下です。これは有限で、点と拡大体に依存しません。
<!-- proof-end -->

一般の因子やノルムでは局所値に負の値もあり得ます。次に、有限素点で非負の整数の倍数として計数できる具体的な模型を固定します。

## 2. 有限素点で因子に出会うとは

射影空間 $\mathbb P^n_K$ に、整数係数の非零斉次多項式 $G\in\mathcal O_K[X_0,\ldots,X_n]$（次数 $d\ge1$）で定まる因子 $D$ を取ります。各有限素点 $v$ に対応する素イデアルを $\mathfrak p_v$ とし、その剰余体を $\kappa_v=\mathcal O_F/\mathfrak p_v$ と書きます。

射影点の座標を一つの最大絶対値の座標で割ると、全座標は局所整数環に入り、少なくとも一つが単元です。その座標を極大イデアルで割った剰余体に移す操作を還元と呼びます。還元された点が $G=0$ を満たすかどうかは、分母を払った整数座標で判定できます。ただし数体全体で同時に原始座標を選べるとは仮定しません。

$G$ は $\mathcal O(d)$ の切断です。次数 $d$ の全単項式を生成切断に取ると、それらの絶対値の最大は $\max_i a_v(x_i)^d$ です。従って [生成切断による繊維ノルム](../DIOG5/index.md#def-diog5-generated-norm) により

$$
\lambda_{D,v}(P)=\log_2\frac{\max_i a_v(x_i)^d}{a_v(G(x))}.
$$

有限素点で最大座標 $x_j$ を選んだとき、$z_i=x_i/x_j$ と置けば、$G(z)=G(x)/x_j^d$ となります。$\operatorname{ord}_v$ は一様化元の付値を1とする整数値付値です。$e_v,f_v$ は有理素数 $p$ に対する分岐指数・剰余次数とします。

<a id="def-diog17-local-contact"></a>

<!-- formal-statement-start -->
> **定義（有限素点での接触重複度）**
>
> 数体 $K$ 上の射影空間の非零整数係数斉次多項式 $G$（正次数）と、有限拡大 $F/K$ の点 $P\in\mathbb P^n(F)$ で $G(P)\ne0$ を取る。有限素点 $v$ で最大絶対値の座標 $x_j$ を選び、

$$
i_v(P,D)=\operatorname{ord}_v(G(x/x_j))
$$

> を固定した整数模型における接触重複度とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog17-local-contact -->
**定義の確認**：$G=Y-X$、$P=[1:9]$、$v=2$ では $z=(1,9)$ の両成分が2進整数で、$G(z)=8\ne0$ です。$i_2=3$。最大座標を $9$ に替えると $G(1/9,1)=8/9$ で、9は2進単元なのでやはり3です。法2の還元は $[1:1]$ となり、確かに因子に出会います。
<!-- definition-example-end -->

<a id="prop-diog17-contact-formula"></a>

<!-- formal-statement-start -->
> **命題（有限素点の計数と整数模型）**
>
> 数体 $K$ 上の射影空間の非零整数係数斉次多項式 $G$（正次数）と、有限拡大 $F/K$ の点 $P\in\mathbb P^n(F)$ で $G(P)\ne0$ を取る。各有限素点で 接触重複度 $i_v$ は非負整数で、最大座標の選択によらない。局所Weil関数は次数 $d=\deg G$ の全単項式によるノルムで測り、$w_v$ は局所重み、$\kappa_v$ は剰余体とする。還元された点が $G=0$ を満たすことと $i_v>0$ は同値である。また

$$
w_v\lambda_{D,v}(P)
=\frac{i_v(P,D)\log_2|\kappa_v|}{[F:\mathbb Q]}.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

最大座標で割った各 $z_i$ は局所整数環にあり、係数も整なので $G(z)$ は整です。$G(P)\ne0$ によりその付値は有限の非負整数です。別の最大座標 $x_k$ に変更すると $G(x/x_k)=(x_j/x_k)^d G(x/x_j)$ となり、$x_j/x_k$ は単元だから付値は変化しません。

還元された座標は少なくとも一つが非零です。多項式の評価と還元は交換するので、還元が因子上にあることは $G(z)$ が極大イデアルに入ること、すなわち $i_v\ge1$ と同値です。

[素点ごとの局所重み](../DIOG1/index.md#def-diog1-place-weight) に従えば $a_v(G(z))=p^{-i_v/e_v}$、$w_v=e_vf_v/[F:\mathbb Q]$ です。最大座標を1にした式では $\lambda_{D,v}=-\log_2 a_v(G(z))$ なので

$$
w_v\lambda_{D,v}
=\frac{e_v f_v}{[F:\mathbb Q]}\frac{i_v}{e_v}\log_2 p
=\frac{i_v\log_2(p^{f_v})}{[F:\mathbb Q]}.
$$

剰余体の濃度は $p^{f_v}$ なので結論が得られます。
<!-- proof-end -->

この模型での $S_F$ 整数点とは、台の外の点で、$S_F$ 外のすべての有限素点で還元が因子を避けるものとします。これは一般の開多様体の整数点を考える際の具体的な局所条件です。模型を変更すれば条件も変わり得るので、固定した模型に対して述べます。

<a id="thm-diog17-integrality"></a>

<!-- formal-statement-start -->
> **定理（計数関数による整数点判定）**
>
> 数体 $K$ 上の射影空間の非零整数係数斉次多項式 $G$（正次数）で定めた因子 $D$ とその単項式生成系のノルムを固定する。全無限素点を含む有限集合 $S$ と有限拡大 $F/K$ に対し、$P\in\mathbb P^n(F)\setminus |D|$ がすべての $v\notin S_F$ で還元された因子を避けることと、$N_{D,S}(P)=0$ は同値である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[有限素点の計数と整数模型](#prop-diog17-contact-formula) から

$$
N_{D,S}(P)=\frac{1}{[F:\mathbb Q]}
\sum_{v\notin S_F} i_v(P,D)\log_2|\kappa_v|.
$$

各項は非負で $\log_2|\kappa_v|>0$ です。有限和が零となる必要十分条件は各 $i_v=0$ です。同命題の還元判定で、これはすべての還元が因子を避けることと同値です。
<!-- proof-end -->

## 3. 射影直線で三点を除く

$[x:y]$ のアフィン座標を $t=y/x$ とします。$D_\infty$ は $x=0$、$D_0$ は $y=0$、$D_1$ は $y-x=0$ です。$D=D_\infty+D_0+D_1$ を $G=XY(Y-X)$ で表します。

$F=\mathbb Q$ で $t=b/a$、$a>0$、$\gcd(a,b)=1$、$b\ne0,a$ とします。有限素点で最大絶対値は1なので

$$
i_p(P,D)=\operatorname{ord}_p(ab(b-a)).
$$

各素数は $a,b,b-a$ のうち高々一つを割ります。例えば $p\mid a,b-a$ なら $p\mid b$ となり、互いに素という仮定に反します。

$N=0$ という条件は $a,b,b-a$ の非零素因数がすべて $S$ 内にあることです。[S整数・S単数](../DIOG9/index.md#def-diog9-s-integer) の判定により、これは $t$ と $1-t$ がともにS単数であることと同値です。逆に $t,1-t$ がS単数なら $S$ 外で $a,b,b-a$ の付値の差がすべて0となり、三数の互いに素という性質から各付値は0です。

たとえば $t=1/2$ と $S=\{\infty,2\}$ なら $(a,b,b-a)=(2,1,-1)$ なので $N=0$ です。$t=1/3$ では $(3,1,-2)$ に3が現れ、$N=\log_2 3$ です。

$G$ を $cG$（非零整数 $c$）に変えると因子は数体上で同じですが、有限素点で $i_p$ が $\operatorname{ord}_p(c)$ 増えます。整数模型を固定する意味はここにあります。

次講では接触が一回でも起きた素点を重複度1として数える方法を導入します。

## 演習

<a id="ex-diog17-a01"></a>

### DIOG17-A01

- Level: A

$D:y=0$、$P=[3:20]$、$S=\{\infty,2\}$ で $m,N,h_D$ を求めてください。

<!-- solution-start -->
**詳細解答**

実素点の局所値は0、有限素点では最大値1です。$20=2^2\cdot5$ なので2進で2、5進で $\log_2 5$、他は0。[近接関数と計数関数](#def-diog17-proximity-counting) より $m=2,N=\log_2 5$。[高さの近接・計数分解](#thm-diog17-height-splitting) より $h_D=\log_2 20$ です。
<!-- solution-end -->

<a id="ex-diog17-a02"></a>

### DIOG17-A02

- Level: A

$G=Y-X$、$P=[2:7]$ の5進接触重複度を二通りの最大座標で求めてください。

<!-- solution-start -->
**詳細解答**

2,7はいずれも5進単元です。2で割ると $G=5/2$、7で割ると $G=5/7$。両方とも付値1で、[接触重複度](#def-diog17-local-contact) は1です。
<!-- solution-end -->

<a id="ex-diog17-a03"></a>

### DIOG17-A03

- Level: A

$[F:\mathbb Q]=6$、$p=3$、$e_v=2,f_v=3$、$i_v=4$ とします。重み、局所Weil関数、重み付き寄与を求めてください。

<!-- solution-start -->
**詳細解答**

$w_v=2\cdot3/6=1$。$a_v(G(z))=3^{-4/2}=1/9$ なので $\lambda=2\log_2 3$。[有限素点の計数と整数模型](#prop-diog17-contact-formula) の右辺も $4\log_2(3^3)/6=2\log_2 3$ です。
<!-- solution-end -->

<a id="ex-diog17-a04"></a>

### DIOG17-A04

- Level: A

$G=XY(Y-X)$、$P=[5:2]$ で $N=0$ となる最小の $S$ を求めてください。

<!-- solution-start -->
**詳細解答**

$G(5,2)=-30=-2\cdot3\cdot5$。互いに素な座標なので [計数関数による整数点判定](#thm-diog17-integrality) から2,3,5をすべて入れる必要があり、入れれば十分です。無限素点も含め $S=\{\infty,2,3,5\}$ です。
<!-- solution-end -->

<a id="ex-diog17-b01"></a>

### DIOG17-B01

- Level: B

$D:x=0$、$P=[6:5]$、$S=\{\infty,2\}$ で $m,N$ を求め、$S$ に3を加えた場合の変化を求めてください。

<!-- solution-start -->
**詳細解答**

実素点の最大値は6、分母も6なので0。有限素点では $6=2\cdot3$ から2進で1、3進で $\log_2 3$。最初は $m=1,N=\log_2 3$、3を加えると $m=1+\log_2 3,N=0$。和はともに $\log_2 6$ です。
<!-- solution-end -->

<a id="ex-diog17-b02"></a>

### DIOG17-B02

- Level: B

$G=Y$ と $G'=6Y$、$P=[1:5]$、$S=\{\infty,2\}$ で計数関数の差を求めてください。

<!-- solution-start -->
**詳細解答**

最大座標で割った値は有限素点で $G$ と $G'$ の間に因子6が掛かるので $i'_p-i_p=\operatorname{ord}_p6$。$S$ 外では3だけが寄与し、[有限素点の計数と整数模型](#prop-diog17-contact-formula) より $N'-N=\log_2 3$ です。数体上の零点は同じでも整数模型は異なります。
<!-- solution-end -->

<a id="ex-diog17-b03"></a>

### DIOG17-B03

- Level: B

$P$ が $F$ 上で定義されるとします。$F$ の素点 $v$ の重みが $1/2$、$\lambda=3$ で、拡大体の上で二素点に重み $1/6,1/3$ と分かれたときの寄与を求め、$S$ 外であった場合の意味を説明してください。

<!-- solution-start -->
**詳細解答**

元の寄与は $3/2$。延長された絶対値は $F$ 上で同じなので両局所値は3です。和は $3(1/6+1/3)=3/2$。[高さの近接・計数分解](#thm-diog17-height-splitting) の証明どおり、$v$ が $S$ 外なら両方とも拡大後の $S$ 外なので計数関数への寄与が保存されます。
<!-- solution-end -->

<a id="ex-diog17-c01"></a>

### DIOG17-C01

- Level: C

$t=8/9$、$S=\{\infty,2\}$、$D=D_0+D_1+D_\infty$ とし、有限素点の接触、実素点の寄与、$m,N,h_D$ を求め、整数点にするには何を追加すべきか答えてください。

<!-- solution-start -->
**詳細解答**

$P=[9:8]$、$G=XY(Y-X)$ では $G(9,8)=-72=-2^3 3^2$ です。最大絶対値が有限素点で1なので $i_2=3,i_3=2$、他は0。実素点では次数3、最大9なので $\lambda_\infty=\log_2(9^3/72)=\log_2(81/8)$。従って $m=3+\log_2(81/8)=\log_2 81$、$N=2\log_2 3$、$h_D=6\log_2 3=3\log_2 9$。3を $S$ に加えれば [計数関数による整数点判定](#thm-diog17-integrality) により整数点となります。実際 $t=2^3/3^2$、$1-t=1/3^2$ はその集合に関するS単数です。
<!-- solution-end -->
