# DIOG24 Witt環の整数係数性と関手性

## 1. 割れない環にも演算を持ち込む

前講の [長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) は、$p$ が可逆なら ghost座標を逆算して得られました。しかし例えば $\mathbb Z/p\mathbb Z$ では $p=0$ です。ここで $p$ で割ることはできません。

そこで整数係数の多項式環で先に演算式を作り、それから目的の環に係数と変数を代入します。分母が現れないことを任意の長さで証明できれば、[標数](../../FLD/FLD3/index.md#def-fld3-characteristic-prime-field-finite-field) $p$ の体でも、その成分に演算を定義できます。以下、$p$ は素数、環は単位元を持つ可換環、環の写像は単位元を保つ [環準同型](../../RNG/RNG1/index.md#def-rng1-ring-homomorphism) とします。

## 2. ghost写像で比較できる条件

前講の [ghost写像](../DIOG23/index.md#def-diog23-ghost-map) を任意の長さで比較します。

$R$ で整数 $p$ 倍する写像が単射とは、$pa=0$ なら $a=0$ ということです。$p$ が単元である必要はありません。例えば整数環では2倍する写像は単射ですが、2は単元ではありません。


<a id="thm-diog24-ghost-injective"></a>

<!-- formal-statement-start -->
> **定理（ghost写像の単射性）**
>
> 素数 $p$、単位元付き可換環 $R$、整数 $n\ge2$ に対して、ghost写像 $w:R^n\to R^n$ が単射であることと、$R$ 上の $p$ 倍写像が単射であることは同値である。$n=1$ では $w$ は常に恒等写像である。
<!-- formal-statement-end -->

### 証明の見取り図

等しい ghost座標から入力を順に比較します。逆向きでは最後の成分だけを変えれば反例を作れます。

<!-- proof-start -->
### 証明

$p$ 倍写像が単射なら、$p^i a=0$ から $p$ の因子を $i$ 回消して $a=0$ が得られます。$w(x)=w(y)$ とします。添字0で $x_0=y_0$ です。$j<i$ について $x_j=y_j$ と仮定すると、添字 $i$ の差は

$$
0=\sum_{j<i}p^j(x_j^{p^{i-j}}-y_j^{p^{i-j}})+p^i(x_i-y_i)
=p^i(x_i-y_i).
$$

よって $x_i=y_i$。帰納法で $x=y$ です。

逆に $a\ne0$ かつ $pa=0$ とします。組 $x=(0,\ldots,0,a)$ と零の組を取ります。$x$ の最後より前の ghost座標は全て0であり、最後も $p^{n-1}a=0$ なので両者の像は等しいです。$n\ge2$ であるため $n-1\ge1$ が使えます。$n=1$ では $w_0(x)=x_0$ です。
<!-- proof-end -->

例えば $R=\mathbb F_p=\mathbb Z/p\mathbb Z$ では $(0,1)$ と $(0,0)$ は長さ2で同じ ghost座標を持ちます。従ってこの環で ghost座標の等式だけから演算の結果を一意に決めることはできません。

## 3. 整数係数を保証する合同

ここからは合同の精度を一段ずつ上げます。$a\equiv b\pmod {p^k R}$ は $a-b\in p^kR$ の意味です。


<a id="lem-diog24-power-congruence"></a>

<!-- formal-statement-start -->
> **補題（冪による合同の持ち上げ）**
>
> 素数 $p$、単位元付き可換環 $R$、整数 $k\ge1$、$a,b\in R$ に対して、$a-b\in p^kR$ ならば $a^p-b^p\in p^{k+1}R$ である。
<!-- formal-statement-end -->

### 証明の見取り図

[二項定理](../../../計算系/COMB/COMB2/index.md#thm-comb2-binomial-theorem) の係数は、前講と同じく分配則で $p$ 個の因子から選ぶ位置を数えることで、任意の可換環でも得られます。展開の一次項には係数 $p$ が付き、二次以上の項には少なくとも $p^{2k}$ が付きます。

<!-- proof-start -->
### 証明

$a=b+p^k t$ と書きます。

$$
a^p-b^p=\sum_{\ell=1}^p\binom p\ell b^{p-\ell}p^{k\ell}t^\ell.
$$

$\ell=1$ の項は $p^{k+1}b^{p-1}t$ です。$\ell\ge2$ では $k\ell\ge2k\ge k+1$ です。従って各項は $p^{k+1}R$ に属し、和も属します。これを繰り返すと、$a-b\in pR$ なら任意の整数 $h\ge0$ について

$$
a^{p^h}-b^{p^h}\in p^{h+1}R
$$

が得られます。
<!-- proof-end -->

例として $p=2$、$a=3,b=1$ なら $a-b=2$、$a^2-b^2=8$ は4の倍数で、$a^4-b^4=80$ は8の倍数です。必要な整除は保証されますが、余分に割れることもあります。

## 4. ghost座標として実現できる組

整数係数多項式環を考えるとき、各変数を $p$ 乗に置き換え、整数係数を固定する写像を使えます。一般の環でも、元の $p$ 乗と $pR$ を法として一致する環準同型があれば、実現可能な ghost座標を合同だけで判定できます。環からそれ自身への環準同型をここでは環自己準同型と呼びます。


<a id="thm-diog24-ghost-image"></a>

<!-- formal-statement-start -->
> **定理（ghost像の合同判定）**
>
> 素数 $p$、単位元付き可換環 $R$、正整数 $n$ とする。環自己準同型 $\sigma:R\to R$ がすべての $a\in R$ について $\sigma(a)-a^p\in pR$ を満たすとする。組 $g\in R^n$ が ghost写像の像に属するための必要十分条件は

$$
g_i-\sigma(g_{i-1})\in p^iR\qquad(1\le i<n)
$$

> である。
<!-- formal-statement-end -->

### 証明の見取り図

必要性は既にある入力を評価して比較します。十分性は最初の成分から入力を作り、合同条件で次の成分を選ぶための整除を得ます。

<!-- proof-start -->
### 証明

まず $g=w(x)$ とします。$\sigma$ は整数を固定するので

$$
\sigma(g_{i-1})=\sum_{j<i}p^j\sigma(x_j)^{p^{i-1-j}}.
$$

仮定と [冪による合同の持ち上げ](#lem-diog24-power-congruence) を $a=x_j^p,b=\sigma(x_j),h=i-1-j$ に適用すると

$$
x_j^{p^{i-j}}-\sigma(x_j)^{p^{i-1-j}}\in p^{i-j}R.
$$

$p^j$ を掛けて各項が $p^iR$ に入ります。さらに $g_i$ の最後の項は $p^i x_i$ なので、差全体が $p^iR$ に入ります。

次に合同条件を満たす $g$ が与えられたとします。$x_0=g_0$ と置き、$x_0,\ldots,x_{i-1}$ が最初の $i$ 個の ghost座標を実現すると仮定します。既知の成分だけで

$$
T_i=\sum_{j<i}p^j x_j^{p^{i-j}}
$$

を作ります。先ほどの項ごとの比較により $T_i-\sigma(g_{i-1})\in p^iR$ です。仮定との差を取れば

$$
g_i-T_i=(g_i-\sigma(g_{i-1}))-(T_i-\sigma(g_{i-1}))\in p^iR.
$$

従って $g_i-T_i=p^i x_i$ となる $x_i\in R$ が存在します。これで $w_i(x)=g_i$ になり、帰納法が進みます。$p$ 倍写像の単射性は存在の議論に不要ですが、[単射性の定理](#thm-diog24-ghost-injective) によって追加仮定があれば逆像は一意です。
<!-- proof-end -->

例えば $R=\mathbb Z$、$p=2$ なら $\sigma$ を恒等写像として使えます。任意の整数 $a$ について $a^2-a=a(a-1)$ は偶数です。長さ3の候補 $(1,3,7)$ は $3-1=2$、$7-3=4$ を満たすので実現可能です。実際 $x_0=1,x_1=(3-1)/2=1,x_2=(7-1-2)/4=1$ です。一方 $(1,3,5)$ は $5-3=2$ が4の倍数ではないため実現できません。

## 5. 普遍多項式を作る

任意の長さ $n$ について、独立な変数 $X_0,\ldots,X_{n-1},Y_0,\ldots,Y_{n-1}$ を持つ整数係数多項式環 $A$ を使います。各変数をその $p$ 乗に置き換え、整数係数は固定する写像 $\sigma$ を定めます。和・積・1を保存するので環自己準同型です。

整数を $p$ で割った余りの環では $c^p=c$ です。これは前講の [長さ2の演算公式の導出](../DIOG23/index.md#prop-diog23-low-operations) に続く二項係数の整除から

$$
(c+1)^p\equiv c^p+1\pmod p
$$

が成り立つため、剰余類の代表元 $0,\ldots,p-1$ について帰納法で示せます。

また同じ二項展開により $p$ を法として有限和の $p$ 乗は各項の $p$ 乗の和です。

各単項式の指数を非負整数の組 $\alpha=(\alpha_X,\alpha_Y)$ で表します。

$$
X^{\alpha_X}=\prod_{j=0}^{n-1}X_j^{(\alpha_X)_j}
$$

とし、$Y$ についても同じ記法を使います。従って多項式

$$
F=\sum_\alpha c_\alpha X^{\alpha_X}Y^{\alpha_Y}
$$

では

$$
F^p\equiv\sum_\alpha c_\alpha^p X^{p\alpha_X}Y^{p\alpha_Y}
\equiv\sigma(F)\pmod {pA}.
$$

$A$ は整数係数の環なので $pF=0$ なら各係数が0、従って $F=0$ です。


<a id="thm-diog24-universal-integrality"></a>

<!-- formal-statement-start -->
> **定理（Witt演算の整数係数性）**
>
> 素数 $p$ と正整数 $n$ に対して、整数係数多項式 $S_i(X,Y),M_i(X,Y),I_i(X)$ が $0\le i<n$ について一意に存在し、次の多項式恒等式を満たす。

$$
w_i(S)=w_i(X)+w_i(Y),\qquad
w_i(M)=w_i(X)w_i(Y),
$$

$$
w_i(I)=-w_i(X).
$$

> 各 $S_i,M_i$ は添字 $i$ 以下の変数だけを含み、各 $I_i$ も添字 $i$ 以下の $X$ の変数だけを含む。
<!-- formal-statement-end -->

### 証明の見取り図

整数係数環上の [ghost像の合同判定](#thm-diog24-ghost-image) を使います。ghost座標の和・積・負号が合同を保つため、逆算時に必要な整除がすべて保証されます。

<!-- proof-start -->
### 証明

上の整数係数環 $A$ と $\sigma$ は [ghost像の合同判定](#thm-diog24-ghost-image) の仮定を満たします。$u=w(X),v=w(Y)$ とすると

$$
u_i-\sigma(u_{i-1}),\ v_i-\sigma(v_{i-1})\in p^i A.
$$

和については両差を足せば $(u_i+v_i)-\sigma(u_{i-1}+v_{i-1})\in p^iA$。積については

$$
u_i v_i-\sigma(u_{i-1}v_{i-1})
=(u_i-\sigma(u_{i-1}))v_i
+\sigma(u_{i-1})(v_i-\sigma(v_{i-1})).
$$

両項が $p^iA$ に入ります。負号についても $-u_i-\sigma(-u_{i-1})=-(u_i-\sigma(u_{i-1}))\in p^iA$ です。従ってそれぞれ ghost座標となる組が存在します。$A$ 上の $p$ 倍写像は単射なので [単射性の定理](#thm-diog24-ghost-injective) により一意です。

添字 $i$ の構成では $X_0,\ldots,X_i,Y_0,\ldots,Y_i$ だけの整数係数多項式環に同じ議論を適用できます。その解を $A$ へ移すと最初の $i+1$ 個の ghost座標が一致するため、長さ $i+1$ での一意性から同じ成分です。負号も $Y$ を持たない環で同様に、$-w(X)$ が合同を満たすのでその逆像が存在し、一意性で一致します。よって余分な変数は不要です。
<!-- proof-end -->

たとえば $p=2$ では前講の [長さ2のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) の加法は $S_1=X_1+Y_1-X_0Y_0$ です。一般の長さでも係数が整数であることが証明できたので、$p^i$ で割る式を標数 $p$ の環で直接評価するのではなく、まず整数係数の式を確定させます。

## 6. 任意の環に演算を移す

長さ $n$ の組に先ほどの整数係数多項式を評価し、和と積を定めます。これで環になることを、ghost写像が単射である多項式環で恒等式を証明してから示します。


<a id="def-diog24-witt-ring"></a>

<!-- formal-statement-start -->
> **定義（切断Witt環）**
>
> 素数 $p$、単位元付き可換環 $R$、正整数 $n$ に対し、集合 $R^n$ に普遍整数係数多項式 $S_i,M_i,I_i$ の評価による和・積・加法逆元を備えたものを長さ $n$ の p-typical 切断Witt環 $W_n(R)$ という。零元と単位元は

$$
0_W=(0,\ldots,0),\qquad 1_W=(1,0,\ldots,0)
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog24-witt-ring -->
**定義の確認**：$p=2$、$R=\mathbb F_2$、$n=2$ では [長さ2のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) の整数係数式を還元して

$$
s=(x_0+y_0,\ x_1+y_1+x_0y_0),
$$

$$
m=(x_0y_0,\ x_0^2y_1+y_0^2x_1).
$$

$x_0^2=x_0$ などを使います。負号について $s_0=0$ から $I_0=x_0$、$s_1=0$ から $I_1=x_1+x_0$。従って全成分が $\mathbb F_2$ に入ります。零元を足すと $(x_0,x_1)$、単位元を掛けると $(x_0,x_1)$、上の逆元を足すと $(0,0)$ になります。環の結合則・分配則を含む全公理は次の定理で保証します。
<!-- definition-example-end -->

環を別の環へ写すとき、Witt環も同時に移したいです。環準同型を成分ごとに作用させて、恒等写像と合成を保つような対応を関手性と呼びます。以下では和・積を $+_W,\cdot_W$ と書きます。

<a id="thm-diog24-ring-functor"></a>

<!-- formal-statement-start -->
> **定理（Witt環の環構造と関手性）**
>
> 素数 $p$、正整数 $n$ とする。各単位元付き可換環 $R$ に対して切断Witt環 $W_n(R)$ は単位元付き可換環であり、ghost写像は成分ごとの演算を備えた $R^n$ への環準同型である。
>
> 単位元を保つ任意の環準同型 $f:R\to T$ に対し、

$$
W_n(f)(x_0,\ldots,x_{n-1})
=(f(x_0),\ldots,f(x_{n-1}))
$$

> は環準同型であり、恒等写像と写像の合成を保つ。$1\le k\le n$ に対する先頭 $k$ 成分への射影も $W_n(R)\to W_k(R)$ の環準同型である。
<!-- formal-statement-end -->

### 証明の見取り図

環の公理を ghost座標で確認できる整数係数多項式環に移して証明します。そこでの多項式恒等式は任意の環への代入で保たれます。

<!-- proof-start -->
### 証明

必要な変数の組（結合則では $X,Y,Z$）をすべて独立に持つ整数係数多項式環 $B$ を取ります。[整数係数性の定理](#thm-diog24-universal-integrality) の恒等式は $B$ で評価できます。例えば和の結合則の両辺について、各 $i$ で

$$
w_i((X+_W Y)+_W Z)
=(w_i(X)+w_i(Y))+w_i(Z),
$$

$$
w_i(X+_W(Y+_W Z))
=w_i(X)+(w_i(Y)+w_i(Z)).
$$

右辺は $B$ の加法結合則で等しいです。積の結合則では同じ二つの式の全ての加法を乗法に変えて $B$ の乗法結合則を使います。分配則の左右は

$$
w_i(X) (w_i(Y)+w_i(Z)),\qquad
w_i(X)w_i(Y)+w_i(X)w_i(Z)
$$

となって一致します。加法・乗法の交換則もそれぞれ $w_i(X)+w_i(Y)=w_i(Y)+w_i(X)$、$w_i(X)w_i(Y)=w_i(Y)w_i(X)$ から得ます。$w_i(0_W)=0$、$w_i(1_W)=1$ なので $X+_W0_W$ と $X$、$X\cdot_W1_W$ と $X$ の ghost座標は一致します。また $w_i(X+_WI(X))=w_i(X)-w_i(X)=0$ です。

$B$ 上の $p$ 倍写像は単射ですから [単射性の定理](#thm-diog24-ghost-injective)（$n=1$ も含む）によってそれぞれの組自体が一致します。両辺は整数係数の多項式なので、各変数を任意の $R$ の元に代入しても等式は成立します。これで可換環の全公理が成立します。ghost写像は演算を保存する恒等式と $w(1_W)=(1,\ldots,1)$ によって環準同型です。

$f$ は加法・乗法・整数倍を保つため、どの整数係数多項式 $P$ に対しても $f(P(x))=P(f(x))$ です。各 $S_i,M_i$ に適用すると $W_n(f)$ は和と積を保ち、$f(0)=0,f(1)=1$ から零元と単位元も保ちます。恒等写像・合成の保存は各成分の写像の恒等性と合成を確認すれば成立します。このように環と環準同型を対応させ、恒等写像と合成を保つ性質が関手性です。

最後に $S_i,M_i$ は添字 $i$ 以下の変数だけに依存するので、先頭 $k$ 個の結果は入力を先頭 $k$ 個に切断して計算した結果と一致します。零元・単位元も射影で対応するため、この射影も環準同型です。
<!-- proof-end -->

## 7. ghost座標で見えない情報

$W_2(\mathbb F_2)$ では先ほどの [切断Witt環](#def-diog24-witt-ring) の演算から

$$
(1,0)+_W(1,0)=(0,1),\qquad
(0,1)+_W(1,0)=(1,1),
$$

$$
(1,1)+_W(1,0)=(0,0).
$$

単位元の整数倍だけで全4元を得ます。写像 $\mathbb Z\to W_2(\mathbb F_2)$ を $k\mapsto k1_W$ とすると、分配則から整数の積を保存し、加法・1も保存します。核は $4\mathbb Z$ で、[環の第一同型定理](../../RNG/RNG1/index.md#thm-rng1-first-isomorphism-ring) により $W_2(\mathbb F_2)\cong\mathbb Z/4\mathbb Z$ です。

一方 ghost写像は $w(x_0,x_1)=(x_0,x_0^2)=(x_0,x_0)$ です。例えば $(0,1)$ と $(0,0)$ は異なる元ですが同じ像を持ちます。整数係数の普遍式によって環を構成したので、像が同じでも入力側の情報は失われません。

## 演習

<a id="ex-diog24-a01"></a>

### DIOG24-A01

- Level: A

$p=3$、$R=\mathbb Z/9\mathbb Z$ で長さ2の ghost写像が単射でないことを具体的に示してください。

<!-- solution-start -->
**詳細解答**

$3\cdot3=0$ が $R$ で成り立ち、$3\ne0$ です。$(0,3)$ の ghost座標は $(0,3\cdot3)=(0,0)$ で零の組と一致します。[単射性の定理](#thm-diog24-ghost-injective) の逆向きの例です。
<!-- solution-end -->

<a id="ex-diog24-a02"></a>

### DIOG24-A02

- Level: A

$p=2$、$R=\mathbb Z$ で $g=(2,4,12)$ は長さ3の ghost写像の像に属しますか。

<!-- solution-start -->
**詳細解答**

$\sigma=\mathrm{id}$ は $a^2-a$ が偶数なので使えます。$4-2=2$、$12-4=8$ はそれぞれ2と4の倍数です。[ghost像の合同判定](#thm-diog24-ghost-image) から属します。実際 $x_0=2,x_1=(4-4)/2=0,x_2=(12-16)/4=-1$ です。
<!-- solution-end -->

<a id="ex-diog24-a03"></a>

### DIOG24-A03

- Level: A

$p=3$、整数 $a=4,b=1$ を用いて冪による合同の持ち上げを2段確認してください。

<!-- solution-start -->
**詳細解答**

$a-b=3$ は3の倍数です。$a^3-b^3=64-1=63=9\cdot7$。次は $4^9-1=262143=27\cdot9709$ で27の倍数です。各段で [冪による合同の持ち上げ](#lem-diog24-power-congruence) の $k=1,2$ の結論を確認できました。
<!-- solution-end -->

<a id="ex-diog24-a04"></a>

### DIOG24-A04

- Level: A

$W_2(\mathbb F_2)$ で $(1,1)+_W(1,1)$ と $(1,1)\cdot_W(1,1)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[切断Witt環](#def-diog24-witt-ring) の長さ2の式を使います。和は $(1+1,1+1+1\cdot1)=(0,1)$。積は $(1\cdot1,1^2\cdot1+1^2\cdot1)=(1,0)$ です。
<!-- solution-end -->

<a id="ex-diog24-b01"></a>

### DIOG24-B01

- Level: B

$p=2$、$R=\mathbb Z[X]$、$\sigma(F)=F(X^2)$ とします。$g=(X, X^2+2, X^4+2)$ が長さ3の ghost像に入るか判定し、逆像を求めてください。

<!-- solution-start -->
**詳細解答**

任意の $F$ で $F(X)^2\equiv F(X^2)\pmod{2R}$ です。$g_1-\sigma(g_0)=2$、$g_2-\sigma(g_1)=0$。従って [ghost像の合同判定](#thm-diog24-ghost-image) から像に入ります。$x_0=X$、$x_1=(X^2+2-X^2)/2=1$、$x_2=(X^4+2-X^4-2)/4=0$ なので $(X,1,0)$ です。
<!-- solution-end -->

<a id="ex-diog24-b02"></a>

### DIOG24-B02

- Level: B

$p=3$、$W_2(\mathbb Z)\to W_2(\mathbb F_3)$ の成分ごとの還元について、$x=(2,1),y=(1,2)$ の和を計算し、還元の前後で一致することを確認してください。

<!-- solution-start -->
**詳細解答**

前講の [長さ2の演算公式](../DIOG23/index.md#prop-diog23-low-operations) の整数係数式では $s_0=2+1=3$、$s_1=1+2-2^2\cdot1-2\cdot1^2=-3$。還元後は $(0,0)$ です。先に還元した組は $(2,1),(1,2)$ の各成分を剰余類としたもので、同じ式の第二成分は $1+2-4-2=-3\equiv0$、第一成分も0。よって [関手性の定理](#thm-diog24-ring-functor) の結論を確認できました。
<!-- solution-end -->

<a id="ex-diog24-b03"></a>

### DIOG24-B03

- Level: B

$W_2(\mathbb F_3)$ で $1_W$ を3回足し、その元をさらに3回足してください。

<!-- solution-start -->
**詳細解答**

[長さ2のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) の整数係数式では $s_1=x_1+y_1-x_0^2y_0-x_0y_0^2$ です。$1_W=(1,0)$ を2回足すと $(2,-2)=(2,1)$。さらに $(1,0)$ を足すと第一成分は0、第二成分は $1-2^2-2=-5\equiv1$ なので $(0,1)$ です。第一成分が0同士では第二成分は通常の和になるため $(0,1)$ を3回足すと $(0,0)$ です。単位元の加法位数は9です。
<!-- solution-end -->

<a id="ex-diog24-c01"></a>

### DIOG24-C01

- Level: C

$p$ を任意の素数とし、$W_2(\mathbb F_p)$ が $\mathbb Z/p^2\mathbb Z$ と同型であることを示してください。

<!-- solution-start -->
**詳細解答**

整数係数の演算で $1_W$ を $k$ 回足した組をまず $W_2(\mathbb Z)$ で考えます。$k\ge0$ とします。[関手性の定理](#thm-diog24-ring-functor) により ghost座標は $(k,k)$ になります。第一成分は $k$、第二成分 $t$ は $k^p+pt=k$ を満たすので

$$
t=(k-k^p)/p.
$$

整数の環において $p$ 倍写像は単射なのでこの値は一意です。特に $k=p$ では

$$
t=1-p^{p-1}.
$$

これを成分ごとに $\mathbb F_p$ へ還元すると

$$
p1_W=(0,1)
$$

になります。

第一成分が0の二元の加法では [長さ2のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) の補正項は0なので、$(0,1)$ の $p$ 倍は零元です。従って

$$
p^2 1_W=0,\qquad p1_W\ne0.
$$

$1_W$ の加法位数は $p^2$ の約数で $p$ の約数でないため $p^2$ です。

環準同型 $\mathbb Z\to W_2(\mathbb F_p)$、$k\mapsto k1_W$ の核は $p^2\mathbb Z$、像には $p^2$ 個の異なる元があります。全体の元数も $p^2$ なので全射です。[環の第一同型定理](../../RNG/RNG1/index.md#thm-rng1-first-isomorphism-ring) から所望の同型が得られます。
<!-- solution-end -->

## 次の講義へ

整数係数の演算と関手性が得られたので、環の間の写像を成分から構成できるようになりました。次は Witt座標の移動と乗法の関係を調べます。

参考：[Kedlaya, Witt vectors](https://kskedlaya.org/prismatic/sec_Witt.html)。
