# DIOG25 Witt Frobenius・Verschiebung・Teichmüller代表

## 1. 成分を動かして環の構造を調べる

前講では [切断Witt環](../DIOG24/index.md#def-diog24-witt-ring) $W_n(R)$ の演算が任意の単位元付き可換環 $R$ で定まりました。ここでは素数を $p$、長さを正整数 $n$ と固定します。

和・積はWitt環のものとし、特に $px$ はWitt環における加法の $p$ 倍です。$1_W=(1,0,\ldots,0)$ はWitt環の単位元です。

成分の計算は $R$ で行い、$pR=0$ は全ての $a\in R$ に対して $pa=0$ となることを意味します。

体の [標数・素体・有限体](../../FLD/FLD3/index.md#def-fld3-characteristic-prime-field-finite-field) の記法に従い、$\mathbb F_p=\mathbb Z/p\mathbb Z$ とします。

[長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) を標数 $p$ の環で評価する際は注意が必要です。[Witt演算の整数係数性](../DIOG24/index.md#thm-diog24-universal-integrality) により、先に整数係数多項式として確定した式を成分に代入できます。分母を代入先の環で逆元にする必要はありません。

例えば $W_2(\mathbb F_2)$ を考えます。[長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) から $1_W+1_W=(0,1)$ でした。なぜ2倍が成分の移動に見えるのでしょうか。この仕組みを任意の長さで調べれば、標数 $p$ の体の情報から標数 $p^n$ の環を組み立てられます。

[ghost写像](../DIOG23/index.md#def-diog23-ghost-map) の第 $i$ 成分を

$$
w_i(x)=\sum_{j=0}^i p^j x_j^{p^{i-j}}
$$

と書きます。まずこの列の先頭を捨てる演算をWitt座標に戻します。

## 2. ghost座標を一つ進める

標数 $p$ の体での [Frobenius 写像](../../FLD/FLD3/index.md#def-fld3-frobenius) は $a\mapsto a^p$ です。Witt環では一般の環を入力に取るため、まず ghost座標を一つずらす写像を整数係数の式として作ります。長さが一つ減る点に注意します。大文字 $X_j$ は普遍多項式の独立変数、小文字 $x_j$ は代入値です。$F_i(X)$ は出力の第 $i$ 成分を与える多項式で、$Fx=(F_0(x),\ldots,F_{n-1}(x))$ と書きます。

<a id="def-diog25-witt-frobenius"></a>

<!-- formal-statement-start -->
> **定義（Witt Frobenius）**
>
> 素数 $p$、整数 $n\ge1$ に対して、次の恒等式を満たす普遍整数係数多項式の組を評価して得る写像を Witt Frobenius $F:W_{n+1}(R)\to W_n(R)$ とする。

$$
w_i(Fx)=w_{i+1}(x)\qquad(0\le i<n).
$$

> ここで $R$ は単位元付き可換環であり、恒等式は整数係数多項式環で要求する。多項式の存在と一意性は次の定理で保証する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog25-witt-frobenius -->
**定義の確認**

$n=1$ なら $w_0$ は恒等写像なので

$$
F(x_0,x_1)=x_0^p+px_1.
$$

$p=2$、$R=\mathbb Z$、$x=(3,2)$ なら $F(x)=13$ です。普遍多項式 $X_0^p+pX_1$ は整数係数であり、変数のままでも $w_0(FX)=F_0(X)=w_1(X)$ です。代入例では $w_0(13)=13=w_1(3,2)$ を満たします。$R=\mathbb F_2$ で評価すると第二成分の寄与は0になります。
<!-- definition-example-end -->

<a id="thm-diog25-frobenius-polynomial"></a>

<!-- formal-statement-start -->
> **定理（Witt Frobeniusの整数係数性と還元）**
>
> 素数 $p$ と整数 $n\ge1$ について、Witt Frobenius を定める多項式 $F_i$ は一意に存在し、添字 $i+1$ 以下の変数だけを含む。各 $i$ について

$$
F_i(X)\equiv X_i^p\pmod p
$$

> が成り立つ。任意の単位元付き可換環 $R$ で $F$ は単位元を保つ環準同型であり、$pR=0$ ならば

$$
F(x)=(x_0^p,\ldots,x_{n-1}^p).
$$
<!-- formal-statement-end -->

### 証明の見取り図

ghost列の隣同士の合同を調べる前講の方法を使います。さらに各成分の還元を帰納的に調べます。環準同型性は整数係数多項式環上で示してから任意の環へ移します。

<!-- proof-start -->
### 証明

$A=\mathbb Z[X_0,\ldots,X_n]$ とし、整数を固定して $X_j$ を $X_j^p$ に移す自己準同型を $\sigma$ とします。前講の [ghost像の合同判定](../DIOG24/index.md#thm-diog24-ghost-image) の仮定 $\sigma(a)\equiv a^p\pmod {pA}$ を満たします。実際、二項展開を還元すると有限和の $p$ 乗は各項の $p$ 乗の和となり、整数係数 $c$ も $c^p\equiv c\pmod p$ となるからです。

$g_i=w_{i+1}(X)$ と置きます。$1\le i<n$ について、$\sigma(w_i(X))$ は $w_{i+1}(X)$ の添字 $0$ から $i$ までの項と一致するので

$$
g_i-\sigma(g_{i-1})=p^{i+1}X_{i+1}\in p^iA.
$$

従って同定理により逆像 $F_i$ が存在し、[ghost写像の単射性](../DIOG24/index.md#thm-diog24-ghost-injective) により一意です。添字 $i+1$ までの多項式環で長さ $i+1$ の逆像を作り、大きい環での一意性を使えば、成分の変数範囲も確定します。

還元について $F_0=X_0^p+pX_1$ から始めます。$j<i$ で $F_j-X_j^p\in pA$ とすると、[冪による合同の持ち上げ](../DIOG24/index.md#lem-diog24-power-congruence) を $i-j$ 回使って

$$
F_j^{p^{i-j}}-X_j^{p^{i+1-j}}\in p^{i-j+1}A.
$$

ghost恒等式を整理すると

$$
\begin{aligned}
p^i(F_i-X_i^p)
={}&p^{i+1}X_{i+1}\\
&+\sum_{j<i}p^j(X_j^{p^{i+1-j}}-F_j^{p^{i-j}}).
\end{aligned}
$$

右辺は $p^{i+1}A$ に入ります。$A$ で $p$ 倍写像が単射なので、右辺を $p^{i+1}Q$ と書いて $p^i$ を消せば $F_i-X_i^p=pQ$ です。帰納法で全成分の合同が成立します。

次に独立な二組の変数 $X,Y$ を持つ整数係数多項式環で、[Witt環の環構造と関手性](../DIOG24/index.md#thm-diog24-ring-functor) を使います。

$$
w_i(F(X+Y))=w_{i+1}(X)+w_{i+1}(Y)
=w_i(FX+FY).
$$

積でも

$$
w_i(F(XY))=w_{i+1}(X)w_{i+1}(Y)
=w_i(FX\cdot FY).
$$

単位元・零元についても ghost座標はそれぞれ1・0です。単射性で各組は一致します。これらは整数係数多項式の恒等式なので任意の $R$ に代入できます。最後に $pR=0$ なら合同の差が0になります。
<!-- proof-end -->

例えば $p=2$ では $F_1$ を直接求めることもできます。

$$
\begin{aligned}
2F_1&=w_2(X)-F_0^2\\
&=X_0^4+2X_1^2+4X_2-(X_0^2+2X_1)^2\\
&=-2X_1^2-4X_0^2X_1+4X_2.
\end{aligned}
$$

従って $F_1=-X_1^2-2X_0^2X_1+2X_2$ で、標数2では $X_1^2$ になります。有限体の場合、[有限体上の Frobenius 写像は自己同型](../../FLD/FLD3/index.md#thm-fld3-frobenius-automorphism) なので、成分ごとの $p$ 乗は全単射です。ただしここでの $F$ 自身は最後の成分を捨てるため、長さ $n+1$ から $n$ への写像です。

## 3. 先頭に零を入れる

ghost列を進める $F$ と反対向きに、Witt座標を右へ移して長さを増やします。

<a id="def-diog25-verschiebung"></a>

<!-- formal-statement-start -->
> **定義（Verschiebung）**
>
> 素数 $p$、単位元付き可換環 $R$、整数 $n\ge1$ に対し、Verschiebung は写像 $V:W_n(R)\to W_{n+1}(R)$

$$
V(x_0,\ldots,x_{n-1})=(0,x_0,\ldots,x_{n-1})
$$

> である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog25-verschiebung -->
**定義の確認**

$p=3$、$R=\mathbb Z$、$x=(2,1)$ なら $Vx=(0,2,1)$ です。元の長さ2に先頭の零を足して長さ3を得ています。ghost座標は $w(x)=(2,11)$、$w(Vx)=(0,6,33)$ であり、移動と3倍が同時に起きています。
<!-- definition-example-end -->

<a id="thm-diog25-verschiebung-identities"></a>

<!-- formal-statement-start -->
> **定理（Verschiebungの加法性とFrobeniusとの関係）**
>
> 素数 $p$、単位元付き可換環 $R$、整数 $n\ge1$ に対して $V:W_n(R)\to W_{n+1}(R)$ は単射な加法準同型である。任意の $x\in W_n(R)$ に対して

$$
w_0(Vx)=0,\qquad w_i(Vx)=p w_{i-1}(x)\quad(1\le i\le n),
$$

$$
FVx=px.
$$

> さらに $pR=0$ のとき、任意の $y\in W_{n+1}(R)$ に対して

$$
py=VFy=(0,y_0^p,\ldots,y_{n-1}^p).
$$
<!-- formal-statement-end -->

### 証明の見取り図

零を先頭に入れた多項式を展開すると $p$ がくくれます。$FV$ はghost列の最初から一致しますが、$VF$ は第0成分だけ異なります。その差が還元後に消えることまで確認します。

<!-- proof-start -->
### 証明

定義を代入すると $w_0(Vx)=0$ であり、

$$
w_i(Vx)=\sum_{j=1}^{i}p^j x_{j-1}^{p^{i-j}}
=pw_{i-1}(x).
$$

独立変数の整数係数多項式環で [Witt環の環構造と関手性](../DIOG24/index.md#thm-diog24-ring-functor) によるghost座標の加法性を使い、$V(X+Y)$ と $VX+VY$ を比較します。第0成分のghost座標は0、$i\ge1$ では双方とも $p(w_{i-1}(X)+w_{i-1}(Y))$ です。[ghost写像の単射性](../DIOG24/index.md#thm-diog24-ghost-injective) と整数係数の式への代入により任意の $R$ で加法性が成立します。成分の移動は入力を失わないため単射です。一般には単位元を保存しません。

[Witt Frobenius](#def-diog25-witt-frobenius) により

$$
w_i(FVx)=w_{i+1}(Vx)=p w_i(x)=w_i(px).
$$

整数係数多項式環での単射性と代入により $FVx=px$ です。

次に $A=\mathbb Z[Y_0,\ldots,Y_n]$ 上で $u=pY$、$v=VF Y$ を比較します。$w_0(u)-w_0(v)=pY_0$ であり、$i\ge1$ では

$$
w_i(v)=p w_{i-1}(FY)=p w_i(Y)=w_i(u).
$$

従って $u_0-v_0\in pA$ です。$j<i$ で $u_j-v_j\in pA$ と仮定すると、[冪による合同の持ち上げ](../DIOG24/index.md#lem-diog24-power-congruence) により

$$
p^j(u_j^{p^{i-j}}-v_j^{p^{i-j}})\in p^{i+1}A.
$$

一方 $w_i(u)-w_i(v)=0$ なので

$$
p^i(u_i-v_i)=-\sum_{j<i}p^j(u_j^{p^{i-j}}-v_j^{p^{i-j}}).
$$

右辺は $p^{i+1}A$ に属します。$p$ 倍写像の単射性で $u_i-v_i\in pA$ が従います。帰納法で全成分が合同です。$pR=0$ なら代入後に差が消え、[Witt Frobeniusの還元](#thm-diog25-frobenius-polynomial) と合わせて結論を得ます。
<!-- proof-end -->

例えば $W_3(\mathbb F_2)$ で $2(1,1,0)=(0,1,1)$ です。もう一度2倍すると $(0,0,1)$、さらに2倍すると零元になります。対して $W_2(\mathbb Z)$ では $w_0(p1)=p$、$w_0(VF1)=0$ です。従って標数の仮定を外して $VF=p$ とすることはできません。

## 4. 一つの成分から乗法を保つ代表元を作る

先頭成分が $a$ で残りが零という組を考えます。Witt環の加法は複雑ですが、この組の乗法は特に簡単になります。

<a id="def-diog25-teichmuller"></a>

<!-- formal-statement-start -->
> **定義（Teichmüller代表）**
>
> 素数 $p$、単位元付き可換環 $R$、整数 $n\ge1$ とする。$a\in R$ の長さ $n$ の Teichmüller代表は

$$
[a]_n=(a,0,\ldots,0)\in W_n(R)
$$

> である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog25-teichmuller -->
**定義の確認**

$p=3$、$R=\mathbb F_3$、$n=3$ では $[2]_3=(2,0,0)$ です。先頭成分だけが指定値2で残りは零です。[ghost写像](../DIOG23/index.md#def-diog23-ghost-map) に代入すると $w_i([2]_3)=2^{3^i}=2$ となります。
<!-- definition-example-end -->

<a id="thm-diog25-teichmuller-expansion"></a>

<!-- formal-statement-start -->
> **定理（Teichmüller代表の乗法性と展開）**
>
> 素数 $p$、単位元付き可換環 $R$、整数 $n\ge1$ に対し、任意の $a,b\in R$ と $x\in W_n(R)$ について

$$
[a]_n[b]_n=[ab]_n,\qquad [1]_n=1_W,
$$

$$
x=\sum_{j=0}^{n-1}V^j([x_j]_{n-j}).
$$

> ここで $V^j$ は長さを一つ増やす写像の $j$ 回の合成である。展開の成分 $x_j$ は一意である。
<!-- formal-statement-end -->

### 証明の見取り図

乗法は一つの冪の積になり、展開はghost多項式の各項を分けた形になります。標数にかかわらず、整数係数多項式環に移して証明できます。

<!-- proof-start -->
### 証明

$w_i([a]_n)=a^{p^i}$ なので、独立変数 $A,B$ の整数係数多項式環では

$$
w_i([A]_n[B]_n)=A^{p^i}B^{p^i}
=w_i([AB]_n).
$$

[ghost写像の単射性](../DIOG24/index.md#thm-diog24-ghost-injective) で組が一致し、任意の $a,b$ へ代入します。[切断Witt環の定義](../DIOG24/index.md#def-diog24-witt-ring) では単位元が $(1,0,\ldots,0)$ なので $[1]_n=1_W$ です。

展開では [Verschiebungのghost公式](#thm-diog25-verschiebung-identities) を $j$ 回使います。$i<j$ なら零、$i\ge j$ なら

$$
w_i(V^j([X_j]_{n-j}))=p^j X_j^{p^{i-j}}.
$$

従って和の第 $i$ ghost座標は $\sum_{j=0}^{i}p^j X_j^{p^{i-j}}=w_i(X)$ です。整数係数多項式環で単射性を使い、任意の環へ代入します。同じ計算を任意の係数列に適用すると展開の和はその係数列そのものに等しいので、一意性も得られます。
<!-- proof-end -->

$W_2(\mathbb F_2)$ を例に取ります。[長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) から $[1]+[1]=(0,1)$ ですが $[1+1]=[0]=(0,0)$ です。乗法性を加法性と混同しないでください。$[1]+V([1]_1)=(1,1)$ という展開は、通常の成分ごとの加法を主張しているわけでもありません。

## 5. 有限体のWitt環と整数の剰余環

素体 $\mathbb F_p$ では各成分の $p$ 乗が元の成分に戻ります。実際、[Frobenius写像の準同型性](../../FLD/FLD3/index.md#thm-fld3-frobenius-automorphism) により、この写像は体の準同型で1を固定するため、1の整数倍である素体の全元を固定します。この場合に $p$ 倍が桁の移動を実現します。

<a id="thm-diog25-prime-field-witt"></a>

<!-- formal-statement-start -->
> **定理（素体上のWitt環と整数剰余環）**
>
> 素数 $p$ と正整数 $n$ に対して、整数の単位元倍から誘導される写像は環同型である。

$$
\mathbb Z/p^n\mathbb Z\xrightarrow{\ \sim\ }W_n(\mathbb F_p),
\qquad \bar k\longmapsto k1_W.
$$

> 一般に標数 $p$ の有限体 $k$ でも $W_n(k)$ の標数は $p^n$ である。また $k$ の元数が $q$ なら $W_n(k)$ の元数は $q^n$ である。
<!-- formal-statement-end -->

### 証明の見取り図

$1_W$ を繰り返し $p$ 倍していつ零になるか調べます。素体の場合は得られる整数倍の個数と全体の元数が一致します。

<!-- proof-start -->
### 証明

$n=1$ では $W_1(k)=k$ であり、$1_W$ の加法位数は $p$ です。$n\ge2$ では [VerschiebungとFrobeniusの関係](#thm-diog25-verschiebung-identities) を長さ $n$ の元に適用します。標数 $p$ なので $p$ 倍すると先頭に0を入れ、各成分を $p$ 乗し、最後の成分を捨てます。$1_W=(1,0,\ldots,0)$ から出発すれば $0\le j<n$ で

$$
p^j1_W=(\underbrace{0,\ldots,0}_{j},1,0,\ldots,0).
$$

よって $p^{n-1}1_W\ne0$、$p^n1_W=0$ です。単位元の加法位数は $p^n$ の約数であり $p^{n-1}$ の約数ではないため $p^n$ です。

整数からの環準同型 $m\mapsto m1_W$ は核が $p^n\mathbb Z$ です。[環の第一同型定理](../../RNG/RNG1/index.md#thm-rng1-first-isomorphism-ring) により像の元数は $p^n$。集合として $W_n(k)=k^n$ なので全体は $q^n$ 元です。$k=\mathbb F_p$ なら両者の元数が一致して全射になります。
<!-- proof-end -->

例えば $W_3(\mathbb F_2)$ の $1_W,2\,1_W,4\,1_W$ はそれぞれ $(1,0,0),(0,1,0),(0,0,1)$ です。整数の8を足しても同じ元に戻ります。一般の有限体では $q>p$ なら整数倍だけでは全体を埋められません。次講ではこの同型の逆写像を計算し、通常の桁とWitt座標を比較します。

## 演習

<a id="ex-diog25-a01"></a>

### DIOG25-A01

- Level: A

$p=3$、$R=\mathbb Z$ とし、$F(2,4)\in W_1(R)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[Witt Frobenius](#def-diog25-witt-frobenius) で $w_0(Fx)=w_1(x)$。従って $F(2,4)=2^3+3\cdot4=20$ です。
<!-- solution-end -->

<a id="ex-diog25-a02"></a>

### DIOG25-A02

- Level: A

$p=2$、$R=\mathbb Z$ で $x=(3,1)$ の $w(x)$ と $w(Vx)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[ghost写像](../DIOG23/index.md#def-diog23-ghost-map) から $w(x)=(3,11)$。$Vx=(0,3,1)$ なので $w(Vx)=(0,2\cdot3,2\cdot3^2+4\cdot1)=(0,6,22)$ です。[Verschiebungのghost公式](#thm-diog25-verschiebung-identities) の2倍と一致します。
<!-- solution-end -->

<a id="ex-diog25-a03"></a>

### DIOG25-A03

- Level: A

$W_3(\mathbb F_3)$ で $3(2,1,2)$ と $9(2,1,2)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[Verschiebungの加法性とFrobeniusとの関係](#thm-diog25-verschiebung-identities) を使います。$\mathbb F_3$ では $2^3=2$、$1^3=1$ なので最初は $(0,2,1)$、これを再度3倍して $(0,0,2)$ です。
<!-- solution-end -->

<a id="ex-diog25-a04"></a>

### DIOG25-A04

- Level: A

$W_2(\mathbb F_3)$ で $[2]_2^2$ と $[1]_2+[1]_2$ を求めてください。

<!-- solution-start -->
**詳細解答**

[Teichmüller代表の乗法性](#thm-diog25-teichmuller-expansion) により $[2]^2=[4]=[1]=(1,0)$ です。加法も計算します。[長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) の整数係数形を使います。$p=3$ では補正多項式が $-X_0^2Y_0-X_0Y_0^2$ です。従って $\mathbb F_3$ で

$$
[1]_2+[1]_2=(2,-1^2\cdot1-1\cdot1^2)=(2,1).
$$

これは $[2]_2=(2,0)$ とは異なります。
<!-- solution-end -->

<a id="ex-diog25-b01"></a>

### DIOG25-B01

- Level: B

$p=2$、$x=(1,2,3)\in W_3(\mathbb Z)$ で $Fx$ を計算し、成分ごとの還元で $F$ の標数2での公式を確認してください。

<!-- solution-start -->
**詳細解答**

[Witt Frobeniusの定義](#def-diog25-witt-frobenius) から $F_0=w_1(x)=1^2+2\cdot2=5$ です。第1 ghost座標の等式は

$$
\begin{aligned}
w_1(Fx)&=F_0^2+2F_1=w_2(x)\\
&=1+2\cdot2^2+4\cdot3=21.
\end{aligned}
$$

整数環で $2F_1=21-25=-4$ を解くと $F_1=-2$ です。$(5,-2)$ を還元すると $(1,0)$。入力を還元した $(1,0,1)$ の先頭二成分を2乗しても $(1,0)$ となり、[還元公式](#thm-diog25-frobenius-polynomial) と一致します。
<!-- solution-end -->

<a id="ex-diog25-b02"></a>

### DIOG25-B02

- Level: B

$\mathbb F_4=\mathbb F_2[t]/(t^2+t+1)$ とし、$W_3(\mathbb F_4)$ で $2(t,1,t)$ と $4(t,1,t)$ を求め、環の元数・標数を答えてください。

<!-- solution-start -->
**詳細解答**

商環の各元は $0,1,t,t+1$ のいずれかです。実際、$t^2=t+1$ で二次以上の項を消せ、次数2未満の非零多項式は $t^2+t+1$ の倍数になりません。

非零元はすべて可逆です。1は自分自身が逆元であり、

$$
t(t+1)=t^2+t=1
$$

なので残り二つの非零元も互いに逆元です。従ってこの商環は4元の体です。また

$$
t^4=(t+1)^2=t^2+1=t.
$$

[Verschiebungの加法性とFrobeniusとの関係](#thm-diog25-verschiebung-identities) を使うと、各成分の2乗と移動から

$$
2(t,1,t)=(0,t+1,1),
$$

$$
4(t,1,t)=(0,0,(t+1)^2)=(0,0,t)
$$

を得ます。[素体上のWitt環と整数剰余環](#thm-diog25-prime-field-witt) の有限体部分から、元数は $4^3=64$、標数は $2^3=8$ です。
<!-- solution-end -->

<a id="ex-diog25-b03"></a>

### DIOG25-B03

- Level: B

$p=2$、$R=\mathbb Z$ で $(2,3,1)$ のTeichmüller展開の各項と和のghost座標を求めてください。

<!-- solution-start -->
**詳細解答**

[Teichmüller展開](#thm-diog25-teichmuller-expansion) による項は $(2,0,0),(0,3,0),(0,0,1)$ です。[ghost写像](../DIOG23/index.md#def-diog23-ghost-map) を各項に評価します。

$$
\begin{aligned}
w(2,0,0)&=(2,4,16),\\
w(0,3,0)&=(0,6,18),\\
w(0,0,1)&=(0,0,4).
\end{aligned}
$$

成分ごとの和は $(2,10,38)$ です。入力も

$$
w(2,3,1)=(2,2^2+2\cdot3,2^4+2\cdot3^2+4\cdot1)=(2,10,38)
$$

なので [単射性](../DIOG24/index.md#thm-diog24-ghost-injective) から展開が確認できます。
<!-- solution-end -->

<a id="ex-diog25-c01"></a>

### DIOG25-C01

- Level: C

標数 $p$ の有限体 $k$、$1\le j<n$ に対して、$W_n(k)$ 上の $p^j$ 倍写像の像は先頭 $j$ 成分が零である組全体に等しく、核は先頭 $n-j$ 成分が零である組全体に等しいことを示してください。

<!-- solution-start -->
**詳細解答**

[Verschiebungの加法性とFrobeniusとの関係](#thm-diog25-verschiebung-identities) を反復します。$j=1$ はその公式であり、もう一度 $p$ 倍すると先頭零が一つ増え、残った各成分の指数が $p$ 倍されます。帰納法で

$$
p^j x=(\underbrace{0,\ldots,0}_{j},x_0^{p^j},\ldots,x_{n-j-1}^{p^j}).
$$

[有限体上の Frobenius 写像は自己同型](../../FLD/FLD3/index.md#thm-fld3-frobenius-automorphism) なのでその $j$ 回の合成も全単射です。従って任意の後半 $n-j$ 成分を実現でき、像は主張の集合です。結果が零になる条件は $x_i^{p^j}=0$ が $0\le i<n-j$ で成立すること、すなわち $x_i=0$ がその範囲で成立することです。残り $j$ 成分は任意です。
<!-- solution-end -->

## 次の講義へ

素体のWitt環を整数の剰余環と同一視できました。次はこの対応で各成分が通常の桁にどう変換されるか調べます。

参考：[Kedlaya, Witt vectors](https://kskedlaya.org/prismatic/sec_Witt.html)。
