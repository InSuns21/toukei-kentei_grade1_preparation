# ATG5 数体の高さ・積公式：ANF2/5/9–12/19を使い、局所次数と分母の寄与を有理数・二次体で計算

[前講の等しい切断階数を持つテンソルの平面価格差](../ATG4/index.md#thm-atg4-cut-gap) では、切断階数とは異なる幾何的費用を学びました。しかし係数の全体を非零スカラーで倍しても、互いに局所制限できるため価格は変わりません。たとえば係数 $1$ と $2^{-100}$ は同じ一地点の価格を持ちます。後者を有限精度で扱うには分母の情報が必要です。

今回は係数一個を複数の絶対値で測り、分母と複素共役の両方を追跡します。標準的な数論の高さを定め、次講の二進有理数による近似の精度とは区別します。背景は Bombieri–Gubler, [Heights in Diophantine Geometry](https://doi.org/10.1017/CBO9780511542879) の高さの標準理論と、[Arithmetic tensor geometry, §1.3, §16](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) です。以下の対数は底2とします。

## 1. 有理数をすべての素数で測る

有理数 $x\ne0$ を素因数分解して $x=\pm\prod_p p^{k_p}$ とします。指数 $k_p$ は整数で、非零のものは有限個です。[p進付値](../../../代数系/ANF/ANF9/index.md#def-anf9-p-adic-valuation) は $v_p(x)=k_p$ です。[p進絶対値と距離](../../../代数系/ANF/ANF9/index.md#def-anf9-p-adic-absolute) により $|x|_p=p^{-k_p}$。通常の実絶対値は $|x|_\infty=\prod_p p^{k_p}$ です。

例えば $x=12/5$ について、非自明な因子を表にします。

| 測る場所 | 指数 | 絶対値 |
|---|---:|---:|
| 実数 | — | $12/5$ |
| $p=2$ | $2$ | $1/4$ |
| $p=3$ | $1$ | $1/3$ |
| $p=5$ | $-1$ | $5$ |
| その他 | $0$ | $1$ |

すべてを掛けると $(12/5)(1/4)(1/3)5=1$。実数での大きさは分子・分母に由来する有限素数での大きさと釣り合います。

## 2. 数体で局所次数を数える

[数体](../../../代数系/ANF/ANF1/index.md#def-anf1-number-field) $K$ は有理数体の有限次拡大です。次数を $d=[K:\mathbb Q]$ とします。[Minkowski埋め込み](../../../代数系/ANF/ANF5/index.md#def-anf5-minkowski-embedding) の実埋め込みと複素共役の対を使い、実埋め込み一つを実素点、非実共役対一つを複素素点として数えます。実素点の完備化は $\mathbb R$、複素素点の完備化は $\mathbb C$ です。

有限素点は [整数環](../../../代数系/ANF/ANF1/index.md#def-anf1-ring-of-integers) $\mathcal O_K$ の非零素イデアル $\mathfrak p$ に対応します。その下の有理素数 $p$ は $\mathfrak p\cap\mathbb Z=p\mathbb Z$ を満たします。[数体の素イデアル付値と局所完備化](../../../代数系/ANF/ANF9/index.md#def-anf9-prime-valuation) に従い、対応する完備化を $K_v=K_{\mathfrak p}$ と書きます。

素点を表す添字 $v$ と、付値関数を表す記号 $v_{\mathfrak p}$ は区別します。本講の $\operatorname{ord}_{\mathfrak p}(x)=\operatorname{ord}_v(x)=v_{\mathfrak p}(x)$ は、一様化元（局所整数環の極大イデアルの生成元）の付値を1とした同じ規格化付値です。零元の付値は $\infty$ です。

[局所拡大の分岐指数・剰余次数](../../../代数系/ANF/ANF11/index.md#def-anf11-e-f) を用い、

$$
e_v=\operatorname{ord}_{\mathfrak p}(p),\qquad
f_v=[\mathcal O_K/\mathfrak p:\mathbb F_p]
$$

とします。剰余体は局所完備化の剰余体と一致するので、元の個数は $p^{f_v}$ です。[局所拡大の次数公式](../../../代数系/ANF/ANF11/index.md#thm-anf11-ef-degree) により、局所次数 $n_v=[K_v:\mathbb Q_p]$ は $e_v f_v$ です。

各場所で基礎体の通常の絶対値を延長したものを $a_v(x)$ と書き、局所次数 $n_v$ と組にして扱います。

| 素点 $v$ | $a_v(x)$（非零元） | $n_v$ |
|---|---|---:|
| 実埋め込み $\sigma$ | $\lvert\sigma(x)\rvert$ | 1 |
| 複素埋め込み $\tau$ の共役対 | $\lvert\tau(x)\rvert$ | 2 |
| $\mathfrak p$（$p$ の上） | $p^{-\operatorname{ord}_{\mathfrak p}(x)/e_v}$ | $e_v f_v$ |

零元には $a_v(0)=0$ とします。有限素点では [局所拡大の次数公式](../../../代数系/ANF/ANF11/index.md#thm-anf11-ef-degree) の制限則 $\operatorname{ord}_v(t)=e_v v_p(t)$ が任意の $t\in\mathbb Q^\times$ について成立するため、

$$
a_v(t)=p^{-e_v v_p(t)/e_v}=|t|_p.
$$

従って基礎体の絶対値を延長しています。複素素点では共役した埋め込みを選んでも絶対値は同じです。

[数体の大域積公式](../../../代数系/ANF/ANF19/index.md#thm-anf19-product-formula) は、複素素点の値を既に二乗し、有限素点では剰余体の位数を使う規格化でした。これを今の表に直します。有限素点では

$$
a_v(x)^{n_v}
=(p^{-\operatorname{ord}_{\mathfrak p}(x)/e_v})^{e_v f_v}
=(p^{f_v})^{-\operatorname{ord}_{\mathfrak p}(x)}.
$$

実素点は一乗、複素素点は二乗するので、三種類とも同じ積公式の因子になります。従って $x\ne0$ なら

$$
\prod_v a_v(x)^{n_v}=1,
\qquad
\sum_v n_v\log_2 a_v(x)=0.
$$

これは既習の公式の規格化を変えたものです。有限素点の非自明な因子は有限個だけなので無限級数の収束問題は生じません。この有限性は高さの和にも引き継がれます。

### 実二次体の計算

$K=\mathbb Q(\sqrt2)$、$x=1/\sqrt2$ とします。二つの実埋め込みの像は $\pm 1/\sqrt2$ です。

有限素点について、まず [二次体の整数環](../../../代数系/ANF/ANF1/index.md#thm-anf1-quadratic-integers) から $\mathcal O_K=\mathbb Z[\sqrt2]$ です。$(2)=(\sqrt2)^2$ で、$(\sqrt2)$ は素イデアルです。実際、整数基底で $a+b\sqrt2$ と書いた元を $a\bmod 2$ へ送る剰余写像の核は $(\sqrt2)$ であり、剰余体は $\mathbb F_2$ です。[素イデアル分解](../../../代数系/ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization) の一意性により、2の上の素点はこの一つだけです。

また $X^2-2$ は、非先頭係数 $0,-2$ が2で割れ、定数項が4で割れないので [Eisenstein 多項式](../../../代数系/ANF/ANF10/index.md#def-anf10-eisenstein) です。[Eisenstein 拡大の局所体構造](../../../代数系/ANF/ANF10/index.md#thm-anf10-eisenstein-extension) より、完備化 $\mathbb Q_2(\sqrt2)$ は全分岐拡大で、$e_v=2,f_v=1$、$\operatorname{ord}_v(\sqrt2)=1$ です。

他の素点では $x$ は単元です。実際、$\sqrt2$ とその逆数は2を可逆にすればともに整となります。

このため有限素点で $a_v(x)=2^{1/2}$、$n_v=2$ です。積は $(1/\sqrt2)^2(2^{1/2})^2=1$。有限素点での増大が二つの実埋め込みの縮小と釣り合います。

## 3. 大きい側だけを足す

積公式の対数の総和は常に零です。そのままでは係数の大きさを区別できません。各場所で1を超える寄与だけを残して平均すれば、釣り合いの片側を測れます。

<a id="def-atg5-scalar-height"></a>

<!-- formal-statement-start -->
> **定義（数体上のスカラーの対数高さ）**
>
> 次数 $d$ の数体 $K$ の各素点 $v$ で、有理数体の通常の絶対値または $p$ 進絶対値を延長した値を $a_v$ とする。局所次数 $n_v$ は実素点で1、複素素点で2、有限素点で $[K_v:\mathbb Q_p]$ とする。
>
> $x\in K$ の対数高さを

$$
h_K(x)=\frac1d\sum_v n_v\log_2\max(1,a_v(x))
$$

> とする。ここでは $K$ を固定して計算する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atg5-scalar-height -->
**定義の確認**：第1節の $12/5$ を $K=\mathbb Q$（$d=1$、すべての局所次数は1）で計算します。実素点では $12/5>1$、有限素点では5進絶対値だけが1より大きいので

$$
h_{\mathbb Q}(12/5)=\log_2(12/5)+\log_2 5=\log_2 12.
$$

零元の場合はすべて $\max(1,0)=1$ なので $h_K(0)=0$ です。第2節の $1/\sqrt2$ では二つの実寄与は零、有限素点の寄与は $2\log_2\sqrt2=1$。次数2で割って $h_K(1/\sqrt2)=1/2$ になります。
<!-- definition-example-end -->

## 4. 高さが分母を数える仕組み

有理数の既約分子を $m$、正の分母を $b$ とすれば、各素数の分母への寄与は互いに独立です。これに実数での寄与を加えると、分子の絶対値と分母の大きい方が残ります。

<a id="thm-atg5-rational-height"></a>

<!-- formal-statement-start -->
> **定理（有理数の高さと既約分母）**
>
> $m,b$ を整数、$b\ge1$、$\gcd(m,b)=1$ とする。数体 $\mathbb Q$ 上の高さは

$$
h_{\mathbb Q}(m/b)=\log_2\max(|m|,b).
$$
<!-- formal-statement-end -->

### 証明の見取り図

分母に出る素数だけが有限素点の正の寄与を作ります。分母全体の対数に実素点の正の寄与を加えます。

<!-- proof-start -->
### 証明

$m=0$ なら互いに素という仮定から $b=1$ であり、両辺は零です。以下 $m\ne0$ とします。

$p$ が $b$ を割るなら $p$ は $m$ を割らないので、$v_p(m/b)=-v_p(b)$。したがって $|m/b|_p=p^{v_p(b)}>1$ です。一方 $p$ が $b$ を割らなければ $v_p(m/b)\ge0$ であり正の対数寄与はありません。ゆえに有限素点の和は

$$
\sum_{p\mid b}v_p(b)\log_2 p
=\log_2 b.
$$

実素点の寄与を加えると

$$
\begin{aligned}
h_{\mathbb Q}(m/b)
&=\log_2 b+\log_2\max(1,|m|/b)\\
&=\log_2\bigl(b\max(1,|m|/b)\bigr)\\
&=\log_2\max(b,|m|).
\end{aligned}
$$
<!-- proof-end -->

この公式により、$1/2^{100}$ の高さは100です。実絶対値が小さいという情報だけでは分母の費用を見落とします。

## 5. 積公式で逆数を比較する

次の講義からは係数を掛け、誤差を加えます。高さがこれらの操作でどう増えるかを確認します。

<a id="prop-atg5-height-rules"></a>

<!-- formal-statement-start -->
> **命題（固定数体での高さの演算評価）**
>
> 数体 $K$ において任意の $x,y\in K$、正整数 $k$ に対し、

$$
\begin{aligned}
h_K(xy)&\le h_K(x)+h_K(y),\\
h_K(x+y)&\le 1+h_K(x)+h_K(y),\\
h_K(x^k)&=k h_K(x).
\end{aligned}
$$

> さらに $x\ne0$ なら $h_K(x^{-1})=h_K(x)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

積と冪は各絶対値の乗法性で評価します。和だけは実・複素素点で因子2が出ます。逆数では積公式が正負の対数寄与を釣り合わせます。

<!-- proof-start -->
### 証明

[数体上のスカラーの対数高さ](#def-atg5-scalar-height) の各素点での寄与を $M_v(t)=\max(1,a_v(t))$ と書きます。$a_v$ は乗法的なので、

$$
M_v(xy)=\max(1,a_v(x)a_v(y))
\le M_v(x)M_v(y).
$$

対数を取り重み $n_v/d$ で足せば積の評価になります。また

$$
M_v(x^k)=\max(1,a_v(x)^k)=M_v(x)^k
$$

から冪の等式を得ます。和に対して有限素点では [局所体へ向かう基本構造](../../../代数系/ANF/ANF9/index.md#prop-anf9-number-field-completion) の付値の和の性質を使います。$x,y$ が非零なら $\operatorname{ord}_v(x+y)\ge\min(\operatorname{ord}_v(x),\operatorname{ord}_v(y))$ なので、

$$
a_v(x+y)\le\max(a_v(x),a_v(y)).
$$

これは零元を含む場合にも成り立ちます。従って

$$
M_v(x+y)\le\max(M_v(x),M_v(y))\le M_v(x)M_v(y).
$$

実・複素素点では埋め込みが加法を保つので、絶対値の評価は $a_v(x+y)\le a_v(x)+a_v(y)$ です。両辺を1以上に切り上げて評価すると、

$$
\begin{aligned}
M_v(x+y)&\le\max(1,a_v(x)+a_v(y))\\
&\le M_v(x)+M_v(y)\\
&\le 2M_v(x)M_v(y).
\end{aligned}
$$

実素点の個数を $r_1$、複素素点の個数を $r_2$ とすると無限素点の局所次数の和は [Minkowski埋め込み](../../../代数系/ANF/ANF5/index.md#def-anf5-minkowski-embedding) の埋め込みの数え方から $r_1+2r_2=d$ です。従って対数に現れる追加の1は重み付きで $d/d=1$ となり、和の評価が成立します。

最後に $x\ne0$ とし $t_v=\log_2 a_v(x)$ と置きます。任意の実数 $t$ について $\max(0,t)-\max(0,-t)=t$。乗法性によって逆数の対数は $-t_v$ なので

$$
d(h_K(x)-h_K(x^{-1}))
=\sum_v n_v t_v=0.
$$

最後の等号は [数体の大域積公式](../../../代数系/ANF/ANF19/index.md#thm-anf19-product-formula) を局所次数で書き直したものです。
<!-- proof-end -->

例えば $K=\mathbb Q(\sqrt2)$ の単元 $u=1+\sqrt2$ は $u^{-1}=\sqrt2-1$ も代数的整数です。有限寄与はすべて零ですが、実埋め込みの一方で $|u|>1$、他方で $|1-\sqrt2|<1$ です。高さは $\tfrac12\log_2(1+\sqrt2)>0$。分母がない場合でも共役の増大が残ります。

## 6. 分母の共通上界と次講への準備

有限個の係数 $x_j\in K$ を持つテンソルでは、各係数の高さを測ることと共通分母を追うことは異なります。たとえば $\mathbb Q$ で二つの係数 $1/3,1/5$ の個々の高さは $\log_2 3,\log_2 5$ ですが、共通分母は15です。

分母を消す正整数 $D$ に対し、全成分で $Dx_j\in\mathcal O_K$ となる必要があります。有理数の場合、既約分母 $b_j$ が $D$ を割ることと、分母が消えることは同値です。

[有理数の高さと既約分母](#thm-atg5-rational-height) から、

$$
h_{\mathbb Q}(x_j)\le H
\quad\Longrightarrow\quad b_j\le 2^H.
$$

係数が $N$ 個なら共通分母の最小値は

$$
D=\operatorname{lcm}(b_1,\ldots,b_N)
\le\prod_{j=1}^N b_j\le 2^{NH}.
$$

この評価は有理数の場合のもので、一般の数体では各有限素点の整性を別に確認します。

次講は分母が2の冪である係数を扱います。その際には一次資料の「絶対値と既約分母をそれぞれ $2^h$ 以下に抑える」という高さ制約を使います。本講の対数高さと等しい定義ではありません。分母 $2^b$ を持つ既約数 $m/2^b$ なら、本講の高さは $\log_2\max(|m|,2^b)$ であり、一次資料の制約では $b$ と $|m|/2^b$ を別々に記録します。

## 7. 演習

<a id="ex-atg5-a01"></a>

### ATG5-A01

- Level: A

$x=-18/35$ の非自明な有限素点での絶対値と、実絶対値を求め、積公式を検算してください。

<!-- solution-start -->
**詳細解答**

$18=2\cdot3^2$、$35=5\cdot7$ なので付値は $1,2,-1,-1$ です。[p進絶対値と距離](../../../代数系/ANF/ANF9/index.md#def-anf9-p-adic-absolute) に代入すると $1/2,1/9,5,7$。実絶対値は $18/35$ です。

$$
(18/35)(1/2)(1/9)5\cdot7=1.
$$
他の素点は1なので積全体も1です。
<!-- solution-end -->


<a id="ex-atg5-a02"></a>

### ATG5-A02

- Level: A

$x=14/9$ と $y=9/14$ の高さを、有限寄与と実寄与に分けて計算してください。

<!-- solution-start -->
**詳細解答**

[数体上のスカラーの対数高さ](#def-atg5-scalar-height) に $d=n_v=1$ を代入します。$x$ の有限寄与は3の指数2から $\log_2 9$、実寄与は $\log_2(14/9)$ です。和は $\log_2 14$。$y$ は実絶対値が1未満なので実寄与は零、有限寄与は2と7から $\log_2 2+\log_2 7=\log_2 14$。逆数の高さが一致します。
<!-- solution-end -->


<a id="ex-atg5-a03"></a>

### ATG5-A03

- Level: A

$K=\mathbb Q(\sqrt2)$、$x=\sqrt2$ とします。全素点の積と高さを求めてください。

<!-- solution-start -->
**詳細解答**

第2節で用いた [Eisenstein 拡大の局所体構造](../../../代数系/ANF/ANF10/index.md#thm-anf10-eisenstein-extension) から、2の上の唯一の素点で $\operatorname{ord}_v(\sqrt2)=1$、$e_v=2$、$n_v=2$ なので $a_v(x)=2^{-1/2}$。実素点二つの値はいずれも $\sqrt2$ です。他の有限素点では単元なので値は1。積は $(\sqrt2)^2(2^{-1/2})^2=1$。高さでは実素点二つだけが寄与するため $(\log_2\sqrt2+\log_2\sqrt2)/2=1/2$ です。
<!-- solution-end -->


<a id="ex-atg5-a04"></a>

### ATG5-A04

- Level: A

$K=\mathbb Q(i)$、$x=i$ の高さを求めてください。複素素点の局所次数を明示してください。

<!-- solution-start -->
**詳細解答**

$i$ と $-i$ はともに $X^2+1$ の根で代数的整数です。$i^{-1}=-i$ も整なので有限素点ではすべて単元、絶対値は1。複素素点は共役対一つで $n_v=2$、$a_v(i)=1$。全対数寄与が零なので $h_K(i)=0$ です。
<!-- solution-end -->


<a id="ex-atg5-b01"></a>

### ATG5-B01

- Level: B

$K=\mathbb Q(i)$、$x=i/2$ とします。2の上の素点で一様化元が $1+i$、分岐指数2、剰余次数1であることを使って積公式と高さを計算してください。

<!-- solution-start -->
**詳細解答**

$i$ は単元で、$(1+i)^2=2i$ だから $\operatorname{ord}_v(2)=2$。従って $\operatorname{ord}_v(x)=-2$、$a_v(x)=2^{-(-2)/2}=2$、$n_v=2$。他の有限素点の値は1です。複素素点では $a_v(x)=1/2$、$n_v=2$。積は $2^2(1/2)^2=1$。[数体上のスカラーの対数高さ](#def-atg5-scalar-height) の正の寄与は有限素点だけで $2\log_2 2=2$、次数2で割り $h_K(x)=1$ です。
<!-- solution-end -->


<a id="ex-atg5-b02"></a>

### ATG5-B02

- Level: B

$K=\mathbb Q$、$x=3/4$、$y=5/8$ について $h(x+y)$、$h(xy)$、$h(x^3)$ を計算し、演算評価と比較してください。

<!-- solution-start -->
**詳細解答**

この問題では $h=h_{\mathbb Q}$ と略記します。[有理数の高さと既約分母](#thm-atg5-rational-height) より $h(x)=2,h(y)=3$。和は $6/8+5/8=11/8$、積は $15/32$、冪は $27/64$ で、各分数は既約です。よって高さは順に $\log_2 11,5,6$。[固定数体での高さの演算評価](#prop-atg5-height-rules) の和の上界は $1+2+3=6$（$11<64$）、積の上界は $2+3=5$、冪は $3\cdot2=6$。後二つは等号です。
<!-- solution-end -->


<a id="ex-atg5-b03"></a>

### ATG5-B03

- Level: B

$K=\mathbb Q(\sqrt2)$ の $u=3+2\sqrt2$ は整数環の単元です。$u^{-1}$ を計算し、$h_K(u)$ と $h_K(u^{-1})$ が一致することを各素点から確認してください。

<!-- solution-start -->
**詳細解答**

$(3+2\sqrt2)(3-2\sqrt2)=9-8=1$ なので $u^{-1}=3-2\sqrt2$ です。両者は整数係数モニック多項式 $X^2-6X+1$ の根なので整です。有限素点では単元ゆえ寄与は零。実素点では $u$ の像は $3+2\sqrt2>1$ と $3-2\sqrt2=1/(3+2\sqrt2)<1$。逆数では二つの像が交換されます。従ってどちらも高さは $\tfrac12\log_2(3+2\sqrt2)$ です。
<!-- solution-end -->


<a id="ex-atg5-c01"></a>

### ATG5-C01

- Level: C

非零有理数の列 $x_j=m_j/b_j$（既約、$b_j>0$、$1\le j\le N$）が $h_{\mathbb Q}(x_j)\le H$ を満たすとします。全係数の分母を消す正整数の最小値 $D$ に対して $\log_2 D\le NH$ を示し、$N=2$ で $2^H$ が共通分母の上界にならない例を挙げてください。

<!-- solution-start -->
**詳細解答**

整数 $D$ について $Dx_j$ が整数になる条件は $b_j\mid D$ です。実際、$b_j$ が $Dm_j$ を割り、$m_j,b_j$ は互いに素なので $b_j$ が $D$ を割ります。逆向きは代入すれば成立します。従って最小の正整数は最小公倍数です。

$$
D=\operatorname{lcm}(b_1,\ldots,b_N)\le\prod_{j=1}^N b_j.
$$

[有理数の高さと既約分母](#thm-atg5-rational-height) から $\log_2 b_j\le H$。対数を取れば $\log_2 D\le\sum_j\log_2 b_j\le NH$ です。

$x_1=1/3,x_2=1/5$ とし $H=\log_2 5$ とすれば双方の高さは上界以下ですが、$D=15>5=2^H$ です。個別高さの上界をそのまま共通分母の上界にすることはできません。
<!-- solution-end -->

## 8. 次講へ

一つの係数について分母と共役の寄与を同じ高さで記録できました。次講では分母が2の冪の近似を使い、実数で小さい差と2の高い冪で割れる差を別々に評価します。
