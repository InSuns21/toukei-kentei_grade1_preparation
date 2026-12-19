# DIOG9 S整数とS単数

整数の分母には素数が現れません。しかし有理数 $3/8$ のように、2だけを分母に許す問題も考えられます。分母に許す素点を有限個選ぶと、整数環と体の間に新しい環ができます。その環で逆数も取れる元を調べると、乗法に関する自由度が有限個に抑えられます。次の段階では、その元の間に加法の条件を課します。

## 1. 分母を許す素点を選ぶ

[数体](../../ANF/ANF1/index.md#def-anf1-number-field) $K$ の[整数環](../../ANF/ANF1/index.md#def-anf1-ring-of-integers)を $A=\mathcal O_K$ とします。有限素点は $A$ の非零素イデアルに対応します。

[素イデアル付値](../../ANF/ANF9/index.md#def-anf9-prime-valuation)の $v_{\mathfrak p}(x)$ を、本講では $\operatorname{ord}_{\mathfrak p}(x)$ と書きます。

非零元 $x$ の局所表示 $x=\pi^e u$（$\pi$ は一様化元、$u$ は局所環の単元）における指数 $e$ です。

零の付値は $\infty$ とします。無限素点は実埋め込みと非実埋め込みの複素共役対に対応します。

有理数体の場合、[素数 $p$ に対する付値](../../ANF/ANF9/index.md#def-anf9-p-adic-valuation)は既約分数の分子の $p$ の指数から分母の指数を引いたものです。

例えば $x=3/8=3\cdot2^{-3}$ では2進付値は $-3$、3進付値は1、その他の有限素点の付値は0です。2だけを有限素点として許せば、負の付値を持ってもよい場所は2だけになります。

集合 $S$ には全無限素点を入れる約束とし、有限素点の集合を $S_f$ と書きます。

<a id="def-diog9-s-integer"></a>

<!-- formal-statement-start -->
> **定義（S整数）**
>
> 数体 $K$ の全無限素点を含む有限な素点集合 $S$ に対し、次の集合の元をS整数とする。

$$
\mathcal O_{K,S}=
\{x\in K:\operatorname{ord}_{\mathfrak p}(x)\ge0
\ \text{for all }\mathfrak p\notin S_f\}.
$$

> 条件を課す $\mathfrak p$ は有限素点とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog9-s-integer -->
**定義の確認**：$K=\mathbb Q$、$S=\{\infty,2\}$ とします。$3/8$ は2以外の全素数で付値が非負なのでS整数です。$1/6$ は3で付値 $-1$ となるため違います。零は全有限素点の付値が $\infty$ なので含まれます。
<!-- definition-example-end -->

[付値の積と和の性質](../../ANF/ANF9/index.md#prop-anf9-number-field-completion)から、制限を課す各 $\mathfrak p$ で二元の積の付値は和、二元の和の付値は最小値以上です。従って非負性は積と和で保たれます。符号を変えても付値は変わらず、0と1を含むので $\mathcal O_{K,S}$ は環です。

## 2. 逆数にも同じ条件を課す

普通の整数では2の逆数は整数ではありませんが、2を分母に許した環では $1/2$ も入ります。一方3の逆数は入りません。こうして新しい環の単数群が得られます。

[IWA11のS単数の定義](../../IWA/IWA11/index.md#def-iwa11-s-units)では有限素イデアル集合だけを $S$ と表していました。本講の $S_f$ がそれに対応します。

S単数は非零のS整数 $u$ で逆数 $u^{-1}$ もS整数となる元であり、その群を $\mathcal O_{K,S}^{\times}$ と書きます。

**例**：$K=\mathbb Q$、$S=\{\infty,2\}$ のとき $u=-8$ と $u^{-1}=-1/8$ はともに2以外で付値0です。よって $u$ はS単数です。

$3/8$ はS整数ですが、逆数 $8/3$ は3で付値 $-1$ なのでS単数ではありません。

[付値の積の性質](../../ANF/ANF9/index.md#prop-anf9-number-field-completion)を $uu^{-1}=1$ に使うと、$\operatorname{ord}_{\mathfrak p}(u)+\operatorname{ord}_{\mathfrak p}(u^{-1})=0$ です。よって双方が非負である条件は

$$
u\in K^\times,\qquad
\operatorname{ord}_{\mathfrak p}(u)=0
\quad(\mathfrak p\notin S_f)
$$

と同値です。[局所重みの定義](../DIOG1/index.md#def-diog1-place-weight)では、有限素点 $v$ に対応する素イデアル $\mathfrak p$ の下にある有理素数を $p$、分岐指数を $e_v>0$ とします。

非零元 $x$ の絶対値は

$$
a_v(x)=p^{-\operatorname{ord}_{\mathfrak p}(x)/e_v}.
$$

$p>1$ なので、付値が非負であることと $a_v(x)\le1$ は同値です。S整数の判定ではこの条件を $S_f$ の外の全有限素点で調べます。

零でも $a_v(0)=0$ なので同じ判定が成立します。S単数の条件は、$S_f$ の外の全有限素点で $a_v(u)=1$ となることです。

有理数体で $S_f=\{p_1,\ldots,p_t\}$ の場合、既約分数の分子・分母の素因数分解から

$$
\mathcal O_{\mathbb Q,S}=\mathbb Z[1/p_1,\ldots,1/p_t],
$$

$$
\mathcal O_{\mathbb Q,S}^{\times}
=\{\pm p_1^{m_1}\cdots p_t^{m_t}:m_j\in\mathbb Z\}.
$$

第一式では分母だけが制限され、第二式では分子も制限されます。数体の場合は素イデアルが一つの元で生成されないこともあるので、単純に素イデアルを元と見なすことはできません。

## 3. 数体でも生成元の個数を有限にする

$S_f=\{\mathfrak p_1,\ldots,\mathfrak p_t\}$ とします。S単数の有限素点での付値を並べると、整数ベクトルが得られます。零ベクトルに写る元は、分母にも分子にも有限素点の因子がない[普通の単数](../../ANF/ANF7/index.md#def-anf7-unit-group)です。これに [Dirichletの単数定理](../../ANF/ANF7/index.md#thm-anf7-dirichlet-unit)で得た自由部分の階数（整数冪の指数を独立に選べる生成元の個数）と、有限位数の元である1の冪根の群を組み合わせます。

<a id="thm-diog9-s-unit-rank"></a>

<!-- formal-statement-start -->
> **定理（S単数群の有限生成性と階数）**
>
> 数体 $K$ の実埋め込みの個数を $r_1$、複素共役対の個数を $r_2$ とする。全無限素点を含む有限な素点集合 $S$ の有限素点数を $t$ とすると、

$$
\mathcal O_{K,S}^{\times}
\simeq \mu(K)\times\mathbb Z^{r_1+r_2-1+t}.
$$

> ここで $\mu(K)$ は $K$ に含まれる1の冪根の群である。
<!-- formal-statement-end -->

### 証明の見取り図

有限素点の付値を記録する写像を作り、その核を普通の単数群として求めます。像には各座標方向の非零整数倍が入ることをイデアル類群の有限性から示します。像の整数基底を元へ持ち上げると、普通の単数に加えるべき生成元の個数が分かります。

<!-- proof-start -->
### 証明

$U_S=\mathcal O_{K,S}^{\times}$ として、写像

$$
\nu:U_S\longrightarrow\mathbb Z^t,\qquad
u\longmapsto
(\operatorname{ord}_{\mathfrak p_j}(u))_{j=1}^t
$$

を考えます。付値の加法性から $\nu(uv)=\nu(u)+\nu(v)$ です。[S単数・付値・類群の完全列](../../IWA/IWA11/index.md#thm-iwa11-s-unit-exact)の付値写像に当たります。

この写像の核を具体的に確認します。核の元は全有限素点で付値0を持ちます。[Dedekind整域の素イデアル分解](../../ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization)を分数イデアルに適用すると、$(u)=A$ と同値です。分数イデアルの場合は共通分母を掛けて整イデアルに直し、その分母の指数を引けばよいので、指数は整数となります。

$(u)=A$ なら $u\in A$ かつ $1\in uA$ なので $u^{-1}\in A$ です。逆も成立します。従って核は $A^\times$ です。

[イデアル類群の有限性](../../ANF/ANF6/index.md#thm-anf6-minkowski-class-bound)により、群の位数 $h$ は有限です。各 $\mathfrak p_j$ の類の $h$ 乗は単位元なので、ある $\alpha_j\in K^\times$ で

$$
\mathfrak p_j^h=(\alpha_j)
$$

となります。素イデアル分解から $\alpha_j$ の有限素点での付値は第 $j$ 座標だけが $h$、他は0です。

ここで $e_j$ は $\mathbb Z^t$ の第 $j$ 座標が1、その他が0の標準基底ベクトルです。よって $\alpha_j\in U_S$ で $\nu(\alpha_j)=h e_j$ です。

像 $L=\nu(U_S)$ について

$$
h\mathbb Z^t\subseteq L\subseteq\mathbb Z^t
$$

を得ます。

[S単数・付値・類群の完全列](../../IWA/IWA11/index.md#thm-iwa11-s-unit-exact)の像の余核が有限になることもこの包含から分かります。

本講ではさらに、$L$ に $t$ 個の整数基底が取れる理由を示します。

$t=0$ なら零群です。

$t>0$ では最後の座標への射影像は $\mathbb Z$ の部分群で $h$ を含みます。

最小正元 $d$ を取ると、割り算の余りが $d$ 未満で同じ部分群に属するため余りは0となり、射影像は $d\mathbb Z$ です。

最後の座標が $d$ の $w\in L$ を選びます。

任意の $z\in L$ の最後の座標は $kd$ なので $z-kw$ は最後の座標が0です。

そのような元の群は最初の $t-1$ 座標で $h\mathbb Z^{t-1}$ を含み、帰納法により $t-1$ 個の整数基底を持ちます。

それらに $w$ を加えれば $L$ を生成し、最後の座標を見れば $w$ の係数は一意、残りも帰納法で一意です。

$L$ の基底を $b_1,\ldots,b_t$ とし、像の定義から $\nu(\beta_j)=b_j$ となる $\beta_j\in U_S$ を選びます。任意の $u\in U_S$ について $\nu(u)=\sum_j m_jb_j$ と一意に書けるので

$$
\nu\left(u\prod_j\beta_j^{-m_j}\right)=0.
$$

括弧内は $A^\times$ に属します。[Dirichletの単数定理](../../ANF/ANF7/index.md#thm-anf7-dirichlet-unit)を使い、普通の単数の基本単数を $\varepsilon_1,\ldots,\varepsilon_{r_1+r_2-1}$ とすると

$$
u=\zeta\prod_i\varepsilon_i^{n_i}
\prod_j\beta_j^{m_j},
\qquad \zeta\in\mu(K)
$$

と表せます。付値を取れば $m_j$ が一意に決まり、残った普通の単数の表示もDirichletの定理で一意です。従って主張の群同型を得ます。
<!-- proof-end -->

ここで $\alpha_j$ の付値 $h e_j$ は像が十分大きいことを示すために使いました。これらだけが像の基底になるとは限りません。例えば $K=\mathbb Q$、$S_f=\{2,3\}$ なら2と3が基底に対応し、自由部分の階数は2です。無限素点を数えると $|S|-1=3-1=2$ となります。

## 4. 乗法の自由度に加法条件を課す

S単数だけでは指数をいくらでも大きくできます。ところが二つのS単数の和を1に固定すると、乗法の自由度が互いに制約されます。

<a id="def-diog9-s-unit-equation"></a>

<!-- formal-statement-start -->
> **定義（S単数方程式）**
>
> 数体 $K$ と全無限素点を含む有限な素点集合 $S$ を固定し、次を満たす組を求める方程式を考える。

$$
x+y=1,\qquad x,y\in\mathcal O_{K,S}^{\times}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog9-s-unit-equation -->
**定義の確認**：$K=\mathbb Q$、$S=\{\infty,2,3\}$ では $(x,y)=(1/3,2/3)$ は分子・分母の素因数が2と3に限られ、和は1なので解です。$(1/5,4/5)$ は和が1でも5で負の付値を持つので解ではありません。
<!-- definition-example-end -->

$S=\{\infty,2\}$ で正の解をすべて求めましょう。両方が1未満なので $x=2^{-a},y=2^{-b}$、$a,b$ は正整数です。対称性により $a\le b$ とします。両辺に $2^b$ を掛けると

$$
2^{b-a}+1=2^b.
$$

$b>a$ なら左辺は奇数、右辺は偶数で矛盾します。従って $a=b$ で $2=2^b$ より $a=b=1$ です。負の元も許すと、例えば $2+(-1)=1$ が解です。一般の $S$ では同じ偶奇議論だけでは指数を制御できません。一般の有限性は後の講義で扱います。

## 演習

<a id="ex-diog9-a01"></a>

### DIOG9-A01

- Level: A

$K=\mathbb Q,S=\{\infty,2,5\}$ で $15/8,7/25,5/6$ がS整数かS単数か判定してください。

<!-- solution-start -->
**詳細解答**

[S整数](#def-diog9-s-integer)は分母、[S単数](../../IWA/IWA11/index.md#def-iwa11-s-units)は分子も調べます。$15/8=3\cdot5/2^3$ はS整数ですが3の付値1によりS単数ではありません。$7/25$ もS整数ですが7の付値1で単数ではありません。$5/6$ は3の付値 $-1$ でS整数でなく、従ってS単数でもありません。
<!-- solution-end -->

<a id="ex-diog9-a02"></a>

### DIOG9-A02

- Level: A

$K=\mathbb Q,S=\{\infty,3\}$ のとき $9/27,-1/9,2$ のうちS単数を判定してください。

<!-- solution-start -->
**詳細解答**

[S単数の条件](../../IWA/IWA11/index.md#def-iwa11-s-units)は3以外の付値0です。$9/27=3^{-1}$ と $-1/9=-3^{-2}$ は条件を満たします。2は2で付値1、逆数は2で付値 $-1$ なので違います。
<!-- solution-end -->

<a id="ex-diog9-a03"></a>

### DIOG9-A03

- Level: A

$K$ が実二次体で $S_f$ が3個の素イデアルを含むとき、S単数群の自由部分の階数を求めてください。

<!-- solution-start -->
**詳細解答**

実埋め込み2個、複素共役対0個なので、[S単数群の階数](#thm-diog9-s-unit-rank)に $r_1=2,r_2=0,t=3$ を代入して $2+0-1+3=4$ です。有理素数の個数ではなく素イデアルの個数を数えます。
<!-- solution-end -->

<a id="ex-diog9-a04"></a>

### DIOG9-A04

- Level: A

$K=\mathbb Q$ で $S_f=\{2,3\}$ とします。$u=-12/27$ の付値ベクトル $\nu(u)$ と逆元のベクトルを求めてください。

<!-- solution-start -->
**詳細解答**

$u=-4/9=-2^2 3^{-2}$ なので $\nu(u)=(2,-2)$ です。逆元は $-9/4=-2^{-2}3^2$ で $\nu(u^{-1})=(-2,2)$ です。他の有限素点で付値0なので両方とも[S単数](../../IWA/IWA11/index.md#def-iwa11-s-units)です。
<!-- solution-end -->

<a id="ex-diog9-b01"></a>

### DIOG9-B01

- Level: B

$S_f$ が空ならS整数環は $A$ に一致することを示してください。

<!-- solution-start -->
**詳細解答**

零は双方に入ります。非零 $x$ について [素イデアル分解](../../ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization)を分数イデアルへ広げると $(x)=\prod_{\mathfrak p}\mathfrak p^{\operatorname{ord}_{\mathfrak p}(x)}$ です。全指数が非負なら各因子は整イデアルで、その積は $A$ に含まれます。従って $x\in(x)\subseteq A$ です。逆に $x\in A$ なら $(x)$ は整イデアルで分解指数は非負です。これは[S整数の条件](#def-diog9-s-integer)そのものです。
<!-- solution-end -->

<a id="ex-diog9-b02"></a>

### DIOG9-B02

- Level: B

$S=\{\infty,2\}$、$K=\mathbb Q$ のS単数方程式で負の元を含む解をすべて求めてください。

<!-- solution-start -->
**詳細解答**

両方負なら和も負です。

一方が負として $x=-2^a,y=2^b$、$a,b\in\mathbb Z$ と置くと $y=1+2^a>1$ なので $b\ge1$。

$2^a=2^b-1$ は正の奇整数です。$a<0$ なら $0<2^a<1$ で整数にならず、$a>0$ なら偶数になります。従って $a=0$ です。

$2^b-1=1$ より $b=1$。

従って $(-1,2)$ と順序を逆にした $(2,-1)$ のみです。

いずれも[S単数方程式](#def-diog9-s-unit-equation)の条件を満たします。
<!-- solution-end -->

<a id="ex-diog9-b03"></a>

### DIOG9-B03

- Level: B

$L=\{(a,b)\in\mathbb Z^2:a+b\text{ は偶数}\}$ とします。$2\mathbb Z^2\subset L$ を確認し、整数基底を求めてください。

<!-- solution-start -->
**詳細解答**

$(2m,2n)$ の座標和は偶数です。一方 $L$ の元なら $a-b=(a+b)-2b$ は偶数なので $(a,b)=((a-b)/2)(2,0)+b(1,1)$ と書けます。二つの基底候補はともに $L$ に入り、第二座標で $b$、第一座標で残りの係数が決まるため表示は一意です。これは[S単数群の証明](#thm-diog9-s-unit-rank)で用いた像の基底構成の具体例です。
<!-- solution-end -->

<a id="ex-diog9-c01"></a>

### DIOG9-C01

- Level: C

$K=\mathbb Q(\sqrt{-5})$、$A=\mathbb Z[\sqrt{-5}]$ とし、$S_f=\{\mathfrak p\}$、$\mathfrak p=(2,1+\sqrt{-5})$ とします。$\mathfrak p$ の類は位数2で、$(2)=\mathfrak p^2$ であるとします。$A^\times=\{\pm1\}$ を確認し、S単数群を具体的に求めてください。

<!-- solution-start -->
**詳細解答**

$a,b\in\mathbb Z$ とします。$a+b\sqrt{-5}\in A$ の共役は $a-b\sqrt{-5}$ なので、[ノルムの埋め込みによる表示](../../ANF/ANF2/index.md#thm-anf2-embedding-formulas)から

$$
N_{K/\mathbb Q}(a+b\sqrt{-5})
=(a+b\sqrt{-5})(a-b\sqrt{-5})
=a^2+5b^2.
$$

[ノルムの乗法性](../../ANF/ANF2/index.md#prop-anf2-trace-norm-properties)から、積のノルムはそれぞれのノルムの積です。

単数なら逆元も整数環にあり、両者の正整数ノルムの積は1なので $a^2+5b^2=1$。

従って $b=0,a=\pm1$ であり、逆も成立します。

S単数 $u$ は [S単数の条件](../../IWA/IWA11/index.md#def-iwa11-s-units)と[素イデアル分解](../../ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization)から $(u)=\mathfrak p^k$ となります。

左辺の類は単位元なので位数2の仮定から $k=2m$ です。

$(2)=\mathfrak p^2$ を使うと $(u/2^m)=A$ となり、$u/2^m=\pm1$ です。

逆に $\pm2^m$ は有限素点で $\mathfrak p$ 以外の付値0なのでS単数です。

従って群は $\{\pm 2^m:m\in\mathbb Z\}$ です。

自由部分の階数1は[S単数群の階数](#thm-diog9-s-unit-rank)の $0+1-1+1$ と一致します。
<!-- solution-end -->
