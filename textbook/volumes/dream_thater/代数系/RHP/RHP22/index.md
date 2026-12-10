# RHP22 局所次数と補助素点の誤差

## 1. 有限素点で払う分母

前講の[鎖の条件付き共体積評価](../RHP21/index.md#thm-rhp21-assembly)では無限素点の計量も含む格子の大きさを扱った。本講では反復する持ち上げ写像の分母を有限素点ごとに数え、Adriazola の再構成原稿 §16 の会計条件 (A5) を導く。局所評価は素数ごとに異なり、分岐した数体では付値を単純に足すだけでは正しい次数にならない。さらにレベル素数で生じる大きな主項は、後の補助素数の大きさの条件 (A6) と相殺する必要がある。

以下、対数は自然対数とする。$L/\mathbb Q$ は虚二次体 $K=\mathbb Q(\sqrt{-d})$（$d$ は素数）を含む有限Galois拡大、$D=[L:\mathbb Q]$、$O_L$ は整数環とする。

有限素点 $w$ は零でない素イデアル $\mathfrak p_w$ に対応する。$p_w$ はその下の有理素数、$e_w,f_w$ は[分岐指数と剰余次数](../../ANF/ANF4/index.md#def-anf4-ramification-residue)である。

$y\in L^\times=L\setminus\{0\}$ に対し $v_w(y)$ は、主分数イデアル $yO_L$ の[素イデアル分解](../../ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization)に現れる $\mathfrak p_w$ の指数である。分数元にも負の指数を許す。$w\mid p$ は $\mathfrak p_w$ が $(p)$ を含むことを表す。

有理数 $q\ne0$ に対する $v_p(q)$ は、有理素数 $p$ の指数（分子の指数から分母の指数を引いたもの）とする。$w\mid p$ なら $v_w(p)=e_w$、従って $v_w(q)=e_w v_p(q)$ である。以下で使う $N_{L/\mathbb Q}(z)$ は[数体のノルム](../../ANF/ANF2/index.md#def-anf2-field-norm)であり、虚二次体の元では $\bar z$ は複素共役を表す。

有限素点の指数を前講の[Hermitian格子の傾き](../RHP18/index.md#def-rhp18-slope)の2倍の単位へ換算する。階数 $r>0$ の格子について、$\mu=2\widehat{\deg}/(Dr)$ と書く。ここで $\widehat{\deg}$ は[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree)である。換算係数2と $e_w$ の理由は第2.2節で計算する。

## 2. 局所次数を正規化する

この節の恒等式は任意の数体について成立する。例えば一つの有理素数 $p$ が二つに分裂する場合、各素点は全体の一部しか占めない。そこで剰余体の大きさと分岐指数を数体次数で割って重みを定める。

<a id="def-rhp22-local-weight"></a>

<!-- formal-statement-start -->
> **定義（正規化局所重み）**
>
> 次数 $D$ の数体 $L$ の有限素点 $w$ について、$p_w,e_w,f_w$ を上記の有理素数・分岐指数・剰余次数とし、実数 $y$ に対し

$$
\ell_w=\frac{f_w\log p_w}{D},\qquad
\sigma(w,y)=2\ell_we_w y
$$

> と定める。$\sigma(w,y)$ は有理素数を単位とする指数 $y$ を、傾きの単位に直す重み付き量である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp22-local-weight -->
**定義の確認**：$L=\mathbb Q(i)$ では $D=2$、[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers)より $O_L=\mathbb Z[i]$。剰余次数は剰余体の位数から、分岐指数は $(p)$ の素イデアル分解から判定する。

$5=(2+i)(2-i)$ で、$i$ を $-2$ または $2$ に写す環準同型

$$
a+bi\longmapsto a\mp2b\bmod 5
$$

は全射である。例えば前者の核は $(2+i)$ である。実際、$a-2b\in5\mathbb Z$ なら

$$
a+bi=(a-2b)+b(2+i)
$$

で、$5$ も $(2+i)$ に属する。後者も

$$
a+bi=(a+2b)+b(i-2)
$$

と書けば核は $(2-i)$ となる。従って剰余体はともに $\mathbb F_5$。$-2$ と $2$ は法5で異なるから素イデアルも異なり、積が $(5)$ なので各 $e_w=f_w=1$。

一方 $2=-i(1+i)^2$ で、$a+bi\mapsto a-b\bmod 2$ の核は $(1+i)$（$2\in(1+i)$）である。剰余体は $\mathbb F_2$、$-i$ は単元なので2の上には $e_w=2,f_w=1$ の一素点がある。

5の一素点での重みと指数3の値は

$$
\ell_w=\log5/2,\qquad \sigma(w,3)=3\log5.
$$

2の素点では

$$
\ell_w=\log2/2,\qquad \sigma(w,3)=6\log2.
$$

同じ指数3でも重みが異なる。
<!-- definition-example-end -->

### 2.1 二つのノルム恒等式

<a id="prop-rhp22-local-sums"></a>

<!-- formal-statement-start -->
> **命題（正規化局所和の恒等式）**
>
> 数体 $L/\mathbb Q$ の次数を $D$、$p$ を有理素数とする。第2節の正規化局所重みについて、任意の $z\in L^\times$ に対し

$$
\sum_{w\mid p}\ell_we_w=\log p,\qquad
\sum_{w\mid p}\ell_w v_w(z)
=\frac{\log p}{D}v_p(N_{L/\mathbb Q}(z)).
$$
<!-- formal-statement-end -->

### 証明の見取り図

第一式は分岐指数・剰余次数の次数公式、第二式は元のノルムの素因数分解を使う。

<!-- proof-start -->
### 証明

[分岐指数・剰余次数の次数公式](../../ANF/ANF4/index.md#thm-anf4-fundamental-identity)により $\sum_{w\mid p}e_wf_w=D$。従って第一式は $\log p\sum_{w\mid p}e_wf_w/D=\log p$。

まず $z\in O_L\setminus\{0\}$ とする。[Arakelov次数の基底独立性の証明で用いた指数公式](../RHP18/index.md#thm-rhp18-degree-independence)を階数1の格子 $zO_L\subset O_L$ に使うと $|O_L/zO_L|=|N_{L/\mathbb Q}(z)|$。

[有限商の指数と局所長さ](../RHP18/index.md#prop-rhp18-index-length)により、局所で $z$ が局所素イデアルの生成元（一様化元）の $v_w(z)$ 乗と単元の積になるので局所商の長さは $v_w(z)$。剰余体の位数は $p_w^{f_w}$ だから

$$
|N_{L/\mathbb Q}(z)|=\prod_w p_w^{f_wv_w(z)}.
$$

一般の $z$ には正整数 $a$ を掛けて $az\in O_L$ とする。[ノルムの乗法性](../../ANF/ANF2/index.md#prop-anf2-trace-norm-properties)と付値の加法性から

$$
|N_{L/\mathbb Q}(z)|
=\frac{|N_{L/\mathbb Q}(az)|}{|N_{L/\mathbb Q}(a)|}
=\prod_w p_w^{f_w(v_w(az)-v_w(a))}
=\prod_w p_w^{f_wv_w(z)}.
$$

従って $v_p(N_{L/\mathbb Q}(z))=\sum_{w\mid p}f_wv_w(z)$（符号は有理素数の指数に影響しない）。両辺に $\log p/D$ を掛けると第二式になる。
<!-- proof-end -->

<a id="lem-rhp22-half-norm"></a>

<!-- formal-statement-start -->
> **補題（虚二次体の半ノルム公式）**
>
> 虚二次体 $K\subset L$ を含む有限Galois拡大 $L/\mathbb Q$、有理素数 $g$、$\pi\in O_K$ で $\pi\bar\pi=g$ を満たすもの、$\tau\in\operatorname{Gal}(L/\mathbb Q)$ に対して

$$
\sum_{w\mid g}\ell_w v_w(\tau(\bar\pi))=\frac12\log g.
$$
<!-- formal-statement-end -->

### 証明の見取り図

共役を変えても全埋め込みの積は同じであり、虚二次体の二つの埋め込みが全体の半分ずつを占める。

<!-- proof-start -->
### 証明

[埋め込みによる跡・ノルムの公式](../../ANF/ANF2/index.md#thm-anf2-embedding-formulas)でノルムを埋め込みの積として表す。$\tau$ との合成は $L$ の埋め込み全体を置換する。

さらに $K$ の各埋め込みは $[L:K]$ 通りずつ $L$ に延長される（$L/\mathbb Q$ はGaloisで、制限写像の各ファイバーは $\operatorname{Gal}(L/K)$ の剰余類）。従って

$$
N_{L/\mathbb Q}(\tau(\bar\pi))
=(\bar\pi\pi)^{[L:K]}=g^{D/2}.
$$

[正規化局所和の恒等式](#prop-rhp22-local-sums)の第二式に代入すると $\log g\,(D/2)/D=\log g/2$。
<!-- proof-end -->

例えば $L=K=\mathbb Q(i)$、$\pi=2+i$、$g=5$ なら $\bar\pi=2-i$ は片方の素点で付値1、他方で0。局所和は $\log5/2$ となる。どちらの素点でも付値1と置くと二倍になる。

### 2.2 傾きの符号と指数の単位

[Arakelov次数の基底独立性](../RHP18/index.md#thm-rhp18-degree-independence)と[有限商の指数と局所長さ](../RHP18/index.md#prop-rhp18-index-length)を合わせる。階数 $r>0$ の格子を一素点 $w$ で $\mathfrak p_w^{-k}$ 倍（$k\in\mathbb Z$）し、他の有限素点と全無限素点の計量を固定する。

$k\ge0$ なら格子は広がり、局所商は一様化元による $k$ 層、各層が剰余体上 $r$ 次元なので次数差は $rk f_w\log p_w$。$k<0$ は包含の向きを逆にして同じ符号付き式になる。

第1節で定めた正規化の傾きを使うと

$$
\mu_{\rm new}-\mu_{\rm old}=2\ell_w k.
$$

従って $k=e_w y$ が整数であるときこの差は $\sigma(w,y)$。$y$ は一様化元の指数そのものではなく、有理素数の付値を1とする単位である。実数 $y$ は評価のために許すが、実際の格子の変更には整数への丸めが必要である。全素点の局所和は既に共役側を含むため別の二倍を加えない。

無限素点の長さを全埋め込みで $c>0$ 倍する場合、内積は $c^2$ 倍になる。固定した $L$ 基底 $b_1,\ldots,b_r$ に対し、埋め込み $\tau$ でのHermitian内積を $h_\tau$ とする。

Gram行列とその変更後の行列は

$$
G_\tau=(h_\tau(b_i,b_j))_{i,j=1}^r,
\qquad G_{\tau,\rm new}=c^2G_\tau.
$$

各行から $c^2$ をくくると

$$
\det G_{\tau,\rm new}=c^{2r}\det G_\tau.
$$

整数格子は変えないため、[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree)の指数項は相殺され、全 $D$ 埋め込みの計量項の差だけが残る。

$$
\widehat{\deg}_{\rm new}-\widehat{\deg}_{\rm old}
=-\frac12 D\log(c^{2r})=-Dr\log c,
\qquad
\mu_{\rm new}-\mu_{\rm old}=-2\log c.
$$

有限素点で格子を広げる正符号と、無限素点で長さを大きくする負符号を区別する。

## 3. 素点ごとの分母指数を分類する

原稿では $K$ を含む補助CM数体 $E\subset L$ を使う。CM数体は総実数体の総虚二次拡大である。CM型 $\Phi$ は $E$ の複素共役な埋め込みの各対から一つを取る集合であり、ここでは各 $\rho\in\Phi$ が $L$ の自己同型 $\tau_\rho$ に延長できるものとする。

指数の計算対象は $E$ 内の元なので延長の選択には依存しない。

$m\ge1$ は持ち上げの段数を表す整数、$j=1,\ldots,m$ は段の番号、$u$ は有限な添字集合 $W$ の元。各 $u$ に対して補助素数 $T_u=\varpi_u\bar\varpi_u$（$\varpi_u\in O_K$）を取る。

互いに異なるレベル素数 $g_i=\pi_i\bar\pi_i$（$i=0,1$、$\pi_i\in O_K$）は $d,T_u$ とも異なるとする。

$D_\Gamma\ge1$ は正整数で、クラス和の安定化部分群（作用で点を固定する元の集合）の位数の公倍数であり、平均化に伴う分母を抑える整数である。$P^{\rm in}$ は有限な素数集合で、局所利得・損失を会計する素数の集合である。

各段 $j$ の重みの多項式模型の次数を $\Delta_j\ge0$、レベルでの追加損失を $\kappa_j\ge0$ とする。

$n_{u,j}(\rho)$ は $\bar\pi_i$ に掛かる指数で両レベル素数に共通の実数。

$\varepsilon^T_u\ge0$、$\varepsilon^d_j$、$\varepsilon^{\rm in}_{j,p}$ は補助・分岐・利得損失素数の局所誤差（後二者は符号付き実数）とする。これらの値の構成はここでは仮定する。

<a id="def-rhp22-local-error"></a>

<!-- formal-statement-start -->
> **定義（局所分母会計）**
>
> 上の数体・素数・指数データについて、補助素数で選ばれる素点集合を

$$
S_u=\{w\mid T_u:\ v_w(\tau_\rho(\varpi_u))>0
\text{ for every }\rho\in\Phi\}
$$

> とする。$p=p_w$ に対し、下の表の上から最初に該当する行の値を $E_{u,j}(w)$ とする。

| 条件 | $E_{u,j}(w)$ |
|---|---|
| $p=T_u,\ w\in S_u$ | $\varepsilon^T_u$ |
| $p=T_u,\ w\notin S_u$ | $0$ |
| $p=g_i$ | $v_p(D_\Gamma)-\Delta_j/2+\kappa_j+e_w^{-1}\sum_{\rho\in\Phi}n_{u,j}(\rho)v_w(\tau_\rho(\bar\pi_i))$ |
| $p=d$ | $v_p(D_\Gamma)+\varepsilon^d_j$ |
| $p\in P^{\rm in}$ | $v_p(D_\Gamma)+\varepsilon^{\rm in}_{j,p}$ |
| その他 | $v_p(D_\Gamma)$ |

$$
E_{u,j}=\sum_w\sigma(w,E_{u,j}(w)),\qquad
E_u=\sum_{j=1}^m E_{u,j}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp22-local-error -->
**定義の確認**：$L=E=K=\mathbb Q(\sqrt{-2})$、$s=\sqrt{-2}$、$\Phi=\{\mathrm{id}\}$、$d=2$ とする。レベル素数と補助素数は

$$
g_0=3,\quad g_1=11,\quad T_u=19,
$$

$$
\pi_0=1+s,\quad \pi_1=3+s,\quad \varpi_u=1+3s
$$

と選ぶ。[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers)より $O_L=\mathbb Z[s]$。各元と共役の積は $1+2=3$、$9+2=11$、$1+18=19$ であり、素数は相異なる。[Arakelov次数の基底独立性の証明](../RHP18/index.md#thm-rhp18-degree-independence)で得た階数1の指数の等式

$$
|O_L/zO_L|=|N_{L/\mathbb Q}(z)|
$$

を各元 $z$ に適用すると、各元が生成する主イデアルで割った環はそれぞれ素数個の元を持つので有限体である（標数がその素数となり、1が加法群を生成する）。従って各因子は素イデアルを生成し、剰余次数は1。共役する因子が同じ素イデアルに入るなら和の2,6,2も入るが、各剰余体の標数3,11,19では零でない。各 $(p)$ は相異なる二つの素イデアルの積だから、[分岐指数と剰余次数](../../ANF/ANF4/index.md#def-anf4-ramification-residue)より $e_w=f_w=1$。

残りの指数データを

$$
D_\Gamma=3,\quad\Delta_j=4,\quad\kappa_j=1,\quad
n_{u,j}(\mathrm{id})=6,
$$

$$
\varepsilon^T_u=2,\quad\varepsilon^d_j=0,\quad
P^{\rm in}=\varnothing
$$

とする。19では $\varpi_u$ の付値が1の一素点だけが $S_u$ に入り、局所和は $2\log19$。

3では基礎指数が $1-2+1=0$。$\bar\pi_0$ の付値1の素点だけ指数6なので局所和は $6\log3$。

11では基礎指数 $0-2+1=-1$ に片側だけ6が加わり、局所和は $(-1+5)\log11=4\log11$。2と残りは零である。よって

$$
E_{u,j}=6\log3+4\log11+2\log19.
$$

これは定義を検算する模型であり、実際の持ち上げの構成を主張していない。
<!-- definition-example-end -->

非零項の下の素数は $T_u,g_0,g_1,d$ と $P^{\rm in}$、$D_\Gamma$ の素因子に限られるため和は有限である。補助素数が $D_\Gamma$ を割っても第一・第二行が優先され、その素数の分母項を後で二重加算してはいけない。

## 4. 会計条件 (A5) の導出

### 4.1 一段の主項

レベル素数の二つの和は、半ノルム公式によって同じ形になる。$A$ は原稿の重みの総和 $\sum_{t\in T}a_t$（有限添字集合 $T$ と重み $a_t$）で、以下の評価では実数として固定する。$n_{u,j}=\sum_{\rho\in\Phi}n_{u,j}(\rho)$ と置く。

<a id="thm-rhp22-local-budget"></a>

<!-- formal-statement-start -->
> **定理（一段の条件付き局所誤差評価）**
>
> 第3節の局所分母会計のデータを取り、$B_0>0$、$\delta_j\ge0$、非負の定数 $C_g,C_T,C_\Gamma,C_d,C_{\rm in}$ が次を満たすとする。

$$
\begin{gathered}
|n_{u,j}-\Delta_j-A|\le\delta_j\quad\text{(E1)},\\
(\delta_j+2\kappa_j)\log(g_0g_1)\le C_g B_0\quad\text{(E2)},\\
2\varepsilon^T_u\log T_u\le C_T B_0\quad\text{(E3)},\\
2\log D_\Gamma\le C_\Gamma B_0\quad\text{(E4)},\\
2|\varepsilon^d_j|\log d\le C_d B_0\quad\text{(E5)},\\
\sum_{p\in P^{\rm in}}2|\varepsilon^{\rm in}_{j,p}|\log p
\le C_{\rm in} B_0\quad\text{(E6)}.
\end{gathered}
$$

> $C_E=C_g+C_T+C_\Gamma+C_d+C_{\rm in}$ とおけば

$$
|E_{u,j}-A\log(g_0g_1)|\le C_E B_0.
$$
<!-- formal-statement-end -->

### 証明の見取り図

レベル素数、補助素数、残りの素数に分ける。レベル素数の指数から $A$ を取り出し、整数分母の対数は素数全体で一回だけ数える。

<!-- proof-start -->
### 証明

まず $p=g_i$ とする。$c_i=v_{g_i}(D_\Gamma)-\Delta_j/2+\kappa_j$ と置くと

$$
\sigma(w,E_{u,j}(w))=
2\ell_we_wc_i+
2\ell_w\sum_{\rho\in\Phi}n_{u,j}(\rho)v_w(\tau_\rho(\bar\pi_i)).
$$

[正規化局所和の恒等式](#prop-rhp22-local-sums)の第一式を前項に、[虚二次体の半ノルム公式](#lem-rhp22-half-norm)を後項に適用する。よって

$$
\begin{aligned}
\sum_{w\mid g_i}\sigma(w,E_{u,j}(w))
&=2c_i\log g_i+n_{u,j}\log g_i\\
&=A\log g_i+
(n_{u,j}-\Delta_j-A+2\kappa_j
+2v_{g_i}(D_\Gamma))\log g_i.
\end{aligned}
$$

(E1) と $\kappa_j\ge0$ から両レベル素数を合わせた主項との差の絶対値は

$$
(\delta_j+2\kappa_j)\log(g_0g_1)
+2\sum_{i=0}^1v_{g_i}(D_\Gamma)\log g_i
$$

以下となる。

次に $p=T_u$ では $S_u$ が全素点の部分集合で、重み $\ell_we_w$ は正だから、[正規化局所和の恒等式](#prop-rhp22-local-sums)より

$$
0\le\sum_{w\mid T_u}\sigma(w,E_{u,j}(w))
=2\varepsilon^T_u\sum_{w\in S_u}\ell_we_w
\le2\varepsilon^T_u\log T_u.
$$

残りの素数について、$p=d$ なら $\lambda_p=\varepsilon^d_j$、$p\in P^{\rm in}\setminus\{d\}$ なら $\lambda_p=\varepsilon^{\rm in}_{j,p}$、それ以外は0とする。各 $w\mid p$ で指数は $v_p(D_\Gamma)+\lambda_p$ なので、同じ局所和の恒等式により寄与は $2(v_p(D_\Gamma)+\lambda_p)\log p$。その絶対値を足すと

$$
2\sum_{p\notin\{g_0,g_1,T_u\}}v_p(D_\Gamma)\log p
+2|\varepsilon^d_j|\log d
+\sum_{p\in P^{\rm in}}2|\varepsilon^{\rm in}_{j,p}|\log p
$$

以下。上の三つの上界を足すと分母項は $p\ne T_u$ で一回ずつ現れる。素因数分解により

$$
\sum_{p\ne T_u}v_p(D_\Gamma)\log p
=\log D_\Gamma-v_{T_u}(D_\Gamma)\log T_u
\le\log D_\Gamma.
$$

ここで $D_\Gamma$ が正整数なので各付値が非負であることを使った。従って (E2)〜(E6) を代入すれば五つの定数の和 $C_E$ が得られる。
<!-- proof-end -->

### 4.2 鎖全体の会計

<a id="cor-rhp22-a5"></a>

<!-- formal-statement-start -->
> **系（鎖の局所誤差条件 A5）**
>
> 全 $u\in W$ と $1\le j\le m$ で[一段の条件付き局所誤差評価](#thm-rhp22-local-budget)の仮定が共通の $A,B_0,C_E,g_0,g_1$ で成り立つとする。$g=\log(g_0g_1)$、$e_5=m C_E B_0$ とすると

$$
mAg-e_5\le E_u\le mAg+e_5.
$$
<!-- formal-statement-end -->

### 証明の見取り図

段ごとの誤差を三角不等式で合算し、段数を一度だけ掛ける。

<!-- proof-start -->
### 証明

定義より $E_u=\sum_j E_{u,j}$ なので

$$
|E_u-mAg|\le\sum_{j=1}^m|E_{u,j}-Ag|
\le mC_E B_0=e_5.
$$

絶対値の不等式を二つに分けると結論となる。
<!-- proof-end -->

原稿では $\mathcal B$ は非負の項の和で、その第二項が $mB_0$ である。従って $e_5\le C_E\mathcal B$。$C_E$ が $\varepsilon>0$ のみに依存するなら、$x\ge\max(1,C_E^{1/\varepsilon})$ で $e_5\le x^\varepsilon\mathcal B$ となる。定数を吸収するための閾値は $\varepsilon$ に依存してよいが、$u,j$ に依存させてはいけない。

## 5. 誤差予算を満たす条件

原稿のスケールを $0<\varepsilon<1/52$、$x>1$、$L_\varepsilon=x^\varepsilon$、$b=\exp(L_\varepsilon)$、$a=xb$、$X'=\exp(x^{\varepsilon/3})$、$X''=xnX'$ とし、$f=2n$、$m\ge2$、$B_0=fmbL_\varepsilon$ とする。ここで $n,m$ は正整数、$N_m$ は最終段の多項式模型の次元。

### 5.1 スケールの比較

原稿の階数・素数選択から必要とする入力を取り出す。$k\le2x^{4.7}$、$m\le2\sqrt x$、$n\le2x^3$、$g_i\le2(kb)^8$、$\log d\le x^{\varepsilon/5}\log^2x$ と仮定する。さらに原稿の補助次元 $r=k+m-1$、$n_W\le10r(f+f^2k^3L_\varepsilon^2)+8$、$T_O=\lceil x^{377}\rceil$、$t_r=8fr+4+T_On_W-r$、$N_m=k+m(t_r+1)$ とし、ここでは原稿と同じ強い階数入力 $f\le4x^{2.2}$ を課す。

十分大きな $x$ で $r\le3x^{4.7}$、$L_\varepsilon^2\le x^{0.04}$。従って $f^2k^3L_\varepsilon^2\le128x^{18.54}$、$f\le4x^{2.2}$ なので

$$
n_W\le10\cdot3x^{4.7}(4x^{2.2}+128x^{18.54})+8
\le x^{23.5}.
$$

最後は最大指数 $4.7+18.54=23.24<23.5$ を使う。定数倍を吸収するには $x^{0.26}$ が十分大きくなればよい。$T_O\le2x^{377}$ を代入すれば

$$
t_r\le96x^{6.9}+4+2x^{400.5}\le x^{401},
$$

$$
N_m\le2x^{4.7}+2\sqrt x(x^{401}+1)\le x^{402}.
$$

また $\log g_i\le9\log2+8\cdot4.7\log x+8L_\varepsilon\le9L_\varepsilon$、$\log d\le L_\varepsilon$ となる。最後の不等式は $\log^2 x/x^{4\varepsilon/5}\to0$ による。$\log a=\log x+L_\varepsilon\le2L_\varepsilon$ だから

$$
N_m^2X''\log a
\le4 x^{808+\varepsilon}\exp(x^{\varepsilon/3})\le b.
$$

最後の比較は対数を取ると $\log4+(808+\varepsilon)\log x+x^{\varepsilon/3}\le x^\varepsilon$ であり、両辺を $x^\varepsilon$ で割れば左辺は0へ収束する。いずれも固定 $\varepsilon$ で十分大きな $x$ の議論である。

<a id="lem-rhp22-size-budget"></a>

<!-- formal-statement-start -->
> **補題（局所サイズから誤差予算への移行）**
>
> 上のスケールで $\log g_i\le9L_\varepsilon$、$\log d\le L_\varepsilon$、$N_m\le b$、$\log(fN_m)\le L_\varepsilon$ とする。非負定数 $c_1,\ldots,c_5$ について

$$
\begin{gathered}
\delta_j\le c_1fb,\quad \kappa_j\le c_2fmb,\\
\varepsilon^T_u\le c_3fb,\quad\log T_u\le c_4mL_\varepsilon,\\
\log D_\Gamma\le c_5fN_m\log(fN_m),\quad
|\varepsilon^d_j|\le2fb
\end{gathered}
$$

> が成り立つとき、(E2)〜(E5) はそれぞれ

$$
C_g=18(c_1+2c_2),\quad C_T=2c_3c_4,\quad
C_\Gamma=2c_5,\quad C_d=4
$$

> で成立する。
<!-- formal-statement-end -->

### 証明の見取り図

各上界を $fmbL_\varepsilon$ の形に揃える。

<!-- proof-start -->
### 証明

$fb\le fmb$ と二つのレベル素数の対数和 $\le18L_\varepsilon$ を用いると

$$
(\delta_j+2\kappa_j)\log(g_0g_1)
\le18(c_1+2c_2)fmbL_\varepsilon.
$$

補助素数の項は $2c_3fb\cdot c_4mL_\varepsilon=2c_3c_4 B_0$ 以下。整数分母の項は $2c_5 fN_m\log(fN_m)\le2c_5fbL_\varepsilon\le2c_5B_0$。分岐素数の項は $2\cdot2fbL_\varepsilon\le4B_0$。これで四条件が成立する。
<!-- proof-end -->

上のスケール比較から $N_m\le x^{402}\le b$、$f\le4x^3$ なら $\log(fN_m)\le\log4+405\log x\le L_\varepsilon$ が十分大きな $x$ で成立する。しかし補題に入力した持ち上げの指数・サイズ条件自体は原稿の仮定であり、スケール比較だけで証明できない。

### 5.2 素数全体の損失

<a id="lem-rhp22-prime-series"></a>

<!-- formal-statement-start -->
> **補題（素数対数級数の上界）**
>
> 全有理素数 $p$ について

$$
\sum_p\frac{\log p}{p^2-1}<1.
$$
<!-- formal-statement-end -->

### 証明の見取り図

小素数2,3を別に計算し、残りは整数全体の和と積分で上から抑える。

<!-- proof-start -->
### 証明

$p\ge5$ で $p^2-1\ge(24/25)p^2$。実変数 $t\ge4$ に対し $h(t)=t^{-2}\log t$ と置く。積の微分法により

$$
h'(t)=\frac{dh}{dt}
=t^{-2}\frac1t-2t^{-3}\log t
=\frac{1-2\log t}{t^3}<0.
$$

従って $h$ は減少する。各整数 $n\ge5$ について $h(n)\le\int_{n-1}^{n}h(t)\,dt$ である。従って

$$
\begin{aligned}
\sum_{p\ge5}\frac{\log p}{p^2-1}
&\le\frac{25}{24}\sum_{n\ge5}h(n)\\
&\le\frac{25}{24}\int_4^\infty\frac{\log t}{t^2}\,dt\\
&=\frac{25}{24}\frac{\log4+1}{4}.
\end{aligned}
$$

最後は $F(t)=-(\log t+1)/t$ に対して $F'(t)=-(1/t)t^{-1}+(\log t+1)t^{-2}=h(t)$、かつ $\lim_{t\to\infty}F(t)=0$ となることを用いた。有限部分和に先に上界を適用し、非負項の部分和の単調性から無限和にも同じ上界が成り立つ。全体は $\log2/3+\log3/8+25(\log4+1)/96$ 以下であり、$\log2<0.694$、$\log3<1.099$、$\log4<1.388$ を代入すると $0.232+0.138+0.622=0.992<1$。
<!-- proof-end -->

$P^{\rm in}$ を、利得に使う元の類が自明で損失が閉じた式になる素数集合 $P^{\rm C}$ と、Frobenius作用（剰余体での $z\mapsto z^p$ から生じる置換）の軌道ごとの損失を使う $P^{\rm I}$ に分ける。

$w_j(\rho)$ は各埋め込みに対応する節点の正の重み。原稿では後者の軌道損失は独立の仮定である。

<a id="lem-rhp22-closed-loss"></a>

<!-- formal-statement-start -->
> **補題（閉形式の局所損失の合計）**
>
> 第5節のスケールで $N_m^2X''\log a\le b$、$mL_\varepsilon\ge2$、$|\Phi|\le f$、$0\le w_j(\rho)\le3b$ とする。$P^{\rm C}$ は $p\le X''$ の素数からなる有限集合、$c_{\rm dig}\ge0$ とし、各 $p\in P^{\rm C}$ で

$$
\varepsilon^{\rm in}_{j,p}
=c_{\rm dig} fN_m^2\frac{\log a}{\log p}
+\frac{\sum_{\rho\in\Phi}w_j(\rho)}{p^2-1}
$$

> とする。このとき

$$
\sum_{p\in P^{\rm C}}2\log p\,|\varepsilon^{\rm in}_{j,p}|
\le(2c_{\rm dig}+6)fb
\le(c_{\rm dig}+3)B_0.
$$
<!-- formal-statement-end -->

### 証明の見取り図

第一項は素数の個数の粗い上界で抑え、第二項は収束する素数対数級数を使う。

<!-- proof-start -->
### 証明

全項非負なので絶対値を外す。第一項に $2\log p$ を掛けると $\log p$ が消え、各素数につき $2c_{\rm dig}fN_m^2\log a$。$\#P^{\rm C}\le X''$ よりその総和は $2c_{\rm dig}fN_m^2X''\log a\le2c_{\rm dig}fb$。

第二項は $\sum_\rho w_j(\rho)\le3fb$ と[素数対数級数の上界](#lem-rhp22-prime-series)により

$$
2\sum_{\rho\in\Phi}w_j(\rho)
\sum_{p\in P^{\rm C}}\frac{\log p}{p^2-1}\le6fb.
$$

足して $mL_\varepsilon\ge2$ を使えば結論を得る。
<!-- proof-end -->

$P^{\rm I}$ の場合には別に

$$
\sum_{p\in P^{\rm I}}2|\varepsilon^{\rm in}_{j,p}|\log p
\le C'_{\rm in} B_0
$$

を全ての適格なデータについて仮定する必要がある。これと[閉形式の局所損失の合計](#lem-rhp22-closed-loss)を足せば (E6) が $C_{\rm in}=c_{\rm dig}+3+C'_{\rm in}$ で成立する。軌道別の構成に関する [Hecke損失から局所余長への移行](../RHP15/index.md#thm-rhp15-local-colength)だけでは、この一様な素数和を証明したことにはならない。

## 6. 他の会計条件への接続

原稿の (A2) では局所的な利得 $\mathrm{gain}_j(w)$ と追加量 $F_j(w)$ から分母量 $E_{u,j}(w)$ を引く。補助素数 $T_u$ 以外では格子を広げる指数の候補は

$$
s_u(w)=\sum_{j=1}^m(\mathrm{gain}_j(w)+F_j(w)-E_{u,j}(w)).
$$

第2.2節の計算から $\sigma(w,s_u(w))$ が傾きの差となる（実際には $e_ws_u(w)$ の整数化が必要）。従って分母量は傾きの式にマイナス符号で入る。

$E_u$ は $T_u$ 上も含む和である一方、ここではその素点を除くので、両者の差は $\sum_j2\varepsilon^T_u\sum_{w\in S_u}\ell_we_w$ である。

(E3) からこれは $0$ 以上 $mC_T B_0$ 以下。丸めや他の局所損失と区別して誤差に入れる必要がある。

(A3) が必要とする周期の整除性は、零でない周期 $z$ に対し $v_w(z)\ge e_w\sum_j(F_j(w)-E_{u,j}(w))$ の形であり、(A5) の数値会計だけからは従わない。(A4) の高さや (A3) の傾きで使う捻り型の素点の合同欠陥 $\eta_j(w)$ は別の量である。これを (A5) に重複計上しない。

(A6) の補助素数の対数下界には $+m\log(g_0g_1)$ が現れる。$A$ を掛けて (A5) の主項を引けば $Am\log(g_0g_1)-mAg=0$ となる。同じ $g$ を両方で使うことが重要である。

以上で (A5) の条件付き導出は閉じた。実際の持ち上げで (E1) の次数関係と第5.1節のサイズ条件が成り立つこと、惰性素数の軌道損失の一様評価は原稿でも未証明の入力として残る。次講では捻り型の素点の合同欠陥を扱う。

参照：J. Adriazola, [The Alpöge Proof of the Riemann Hypothesis, §16（2026-11-24固定版）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec16_local.tex), 特に r5:thm:Ebound、r5:cor:A5、r5:prop:H6I、r5:prop:H1。局所指数を実際に構成する証明と、会計不等式の証明を区別して読む。

## 7. 演習

### Level A

<a id="ex-rhp22-a1"></a>

#### A1. 分岐指数と重み

- Level: A

第2節と同様、Galois性を仮定しない次数6の数体で $p$ の上の $(e_w,f_w)$ が $(2,1),(1,2),(1,2)$ の三組である。各 $\ell_w e_w$ と $\sum_{w\mid p}\sigma(w,3)$ を求めよ。

<!-- solution-start -->
次数は $2+2+2=6$ で整合する。[正規化局所重み](#def-rhp22-local-weight)より各 $\ell_we_w=(2/6)\log p=\log p/3$。各 $\sigma(w,3)=2\cdot3\log p/3=2\log p$、三素点の和は $6\log p$。
<!-- solution-end -->

<a id="ex-rhp22-a2"></a>

#### A2. 半ノルムを分数にも使う

- Level: A

$L=K=\mathbb Q(i)$、$z=(2+i)^{-2}$ とする。5の上の正規化付値和を求めよ。

<!-- solution-start -->
$N_{L/\mathbb Q}(2+i)=5$ なので $N(z)=5^{-2}$。[正規化局所和の恒等式](#prop-rhp22-local-sums)より $(-2)\log5/2=-\log5$。局所的にも一素点で付値 $-2$、他方は0なので同じ結果となる。
<!-- solution-end -->

<a id="ex-rhp22-a3"></a>

#### A3. 分母の重複を避ける

- Level: A

$D_\Gamma=2^3\cdot5^2\cdot7$、$T_u=5$ とする。補助素数以外からの $2v_p(D_\Gamma)\log p$ の総和と、全素数で足した場合との差を求めよ。

<!-- solution-start -->
[局所分母会計](#def-rhp22-local-error)の表の優先順位から5を除く。2と7だけが残り $6\log2+2\log7$。全素数ではさらに $4\log5$ が加わる。従って差（全体引く補助素数を除いた和）は $4\log5$。
<!-- solution-end -->

<a id="ex-rhp22-a4"></a>

#### A4. 有限素点と無限素点の符号

- Level: A

$L=\mathbb Q(i)$ の階数2の格子を、2の上の唯一の素点で一様化元の逆二乗倍に広げ、全無限素点の長さを2倍する。傾きの差を求めよ。

<!-- solution-start -->
$D=2,f_w=1,e_w=2$、一様化元単位の指数 $k=2$ だから、有理素数単位では $y=k/e_w=1$。[正規化局所重み](#def-rhp22-local-weight)と第2.2節の計算により有限素点の差は

$$
\sigma(w,1)=2\ell_w k=2\frac{\log2}{2}\cdot2=2\log2.
$$

無限素点では各内積が4倍となるため、階数2のGram行列式は $4^2=16$ 倍。[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree)の計量項から、二埋め込み分の次数差は $-\frac12(2\log16)=-4\log2$。傾きは $2/(Dr)=1/2$ 倍なので $-2\log2$。合計0。
<!-- solution-end -->

### Level B

<a id="ex-rhp22-b1"></a>

#### B1. レベル素数の局所会計

- Level: B

第3節の定義例の数値を使い、$A=2$ とする。一段の主項との差を計算し、整数分母・追加損失・補助素数に分解せよ。

<!-- solution-start -->
$n_{u,j}=6,\Delta_j=4$ なので $n_{u,j}-\Delta_j-A=0$。主項は $2\log(3\cdot11)$、定義例の値からこれを引くと $4\log3+2\log11+2\log19$。

[一段の条件付き局所誤差評価](#thm-rhp22-local-budget)の証明中の式で整数分母は $2v_3(3)\log3=2\log3$、追加損失は $2\kappa_j\log(3\cdot11)=2\log3+2\log11$。

補助素点の寄与は $2\log19$。三者の和は計算した差に一致する。
<!-- solution-end -->

<a id="ex-rhp22-b2"></a>

#### B2. 誤差予算の定数

- Level: B

第5.1節の補題の全仮定を満たし $(c_1,c_2,c_3,c_4,c_5)=(2,1,3,4,5)$ とする。閉形式の損失で $c_{\rm dig}=2$、軌道損失の仮定で $C'_{\rm in}=7$ が使えるとき $C_E$ と $e_5/B_0$ を求めよ。

<!-- solution-start -->
[局所サイズから誤差予算への移行](#lem-rhp22-size-budget)より $C_g=18(2+2)=72$、$C_T=2\cdot3\cdot4=24$、$C_\Gamma=10$、$C_d=4$。

[閉形式の局所損失の合計](#lem-rhp22-closed-loss)と軌道損失を加えると $C_{\rm in}=2+3+7=12$。

従って $C_E=72+24+10+4+12=122$。[鎖の局所誤差条件 A5](#cor-rhp22-a5)の $e_5=m C_EB_0$ から比は $122m$。
<!-- solution-end -->

<a id="ex-rhp22-b3"></a>

#### B3. 軌道損失が残る理由

- Level: B

$P^{\rm C}=\varnothing$、$P^{\rm I}=\{3\}$、$B_0=10$ とし、指数 $\varepsilon^{\rm in}_{j,3}$ に制約がないとする。固定の $C_{\rm in}$ で (E6) が従わないことを示せ。

<!-- solution-start -->
閉形式部分は空和で0。任意の固定 $C_{\rm in}\ge0$ に対し $\varepsilon^{\rm in}_{j,3}=1+5C_{\rm in}/\log3$ と選ぶと左辺は $2\log3+10C_{\rm in}>10C_{\rm in}$。従って閉形式の評価が成立しても軌道部分の上界は得られない。この模型は実際の軌道構成の反例ではなく、欠けた仮定の必要性を示している。
<!-- solution-end -->

<a id="ex-rhp22-b4"></a>

#### B4. 補助素点の除外

- Level: B

$m=3$、$T_u=5$、$\varepsilon^T_u=2$、$\sum_{w\in S_u}\ell_we_w=\log5/2$ とする。$E_u$ と $T_u$ 上を除いた局所和の差を求め、(E3) の上界と比較せよ。

<!-- solution-start -->
[局所分母会計](#def-rhp22-local-error)の補助素数の行から、各段で除かれる項は $2\varepsilon^T_u\sum_{w\in S_u}\ell_we_w=2\cdot2\cdot\log5/2=2\log5$。3段で差は $6\log5$。各段の (E3) の左辺は $2\cdot2\log5=4\log5$、3段で $12\log5$ なので差はその半分である。$E_u$ をそのまま除外後の和に等置することはできない。
<!-- solution-end -->

### Level C

<a id="ex-rhp22-c1"></a>

#### C1. 相殺と一様性の検算

- Level: C

全段・全添字で (E1)〜(E6) が成立し $m=4,B_0=10,C_E=3,A=2,g_0=3,g_1=11$ とする。補助素数の対数が $\log T_u\ge H+mg-e_6$、$H=100,e_6=7,g=\log(g_0g_1)$ を満たすとき $A\log T_u-E_u$ の下界を求めよ。また同じ不等式を $m$ に依存しない $e_5$ で示せない理由を述べよ。

<!-- solution-start -->
[鎖の局所誤差条件 A5](#cor-rhp22-a5)より $E_u\le mAg+e_5$ かつ $e_5=m C_E B_0=120$。$A=2>0$ なので補助素数の下界に掛けても不等号の向きは同じで、

$$
\begin{aligned}
A\log T_u-E_u
&\ge A(H+mg-e_6)-(mAg+e_5)\\
&=AH-Ae_6-e_5\\
&=200-14-120=66.
\end{aligned}
$$

$mg$ を同じ単位で取ったため主項が消える。各段の誤差が同じ正の値 $C_E B_0$ になることを一段の上界は排除しない。この場合 $\sum_j(E_{u,j}-Ag)=mC_EB_0$ なので、追加の相殺構造がなければ $m$ を落とせない。
<!-- solution-end -->
