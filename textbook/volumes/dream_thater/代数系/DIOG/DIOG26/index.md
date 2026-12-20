# DIOG26 p進桁とWitt座標の違い

## 1. 同じ剰余環に二つの座標がある

前講の [素体上のWitt環と整数剰余環](../DIOG25/index.md#thm-diog25-prime-field-witt) により、素数 $p$、正整数 $n$ に対して $W_n(\mathbb F_p)$ と $\mathbb Z/p^n\mathbb Z$ を同一視できます。しかしこの同型は、組 $(x_0,\ldots,x_{n-1})$ をそのまま通常の $p$ 進桁に読み替えるものではありません。

例えば $p=3,n=2$ で整数2の剰余類を考えます。通常の桁は $(2,0)$ ですが、Witt環では $2\,1_W=(2,1)$ です（[長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) で $1_W+1_W$ を計算）。ここでは $1_W=(1,0)$ です。上の演算公式は [Witt演算の整数係数性](../DIOG24/index.md#thm-diog24-universal-integrality) に従って、先に整数係数の式に直してから $\mathbb F_3$ で評価します。第1成分は

$$
-\frac{\binom31}{3}-\frac{\binom32}{3}=-2\equiv1\pmod3
$$

です。どちらの座標も先頭は2なのに次の桁が違います。

ここでは二つの座標を相互に変換する方法を証明し、桁を一つ増やしたときにも整合することを確認します。以下、$\mathbb F_p=\mathbb Z/p\mathbb Z$ とし、$A_n=\mathbb Z/p^n\mathbb Z$ と書きます。$a\in\mathbb F_p$ の代表整数として $0,\ldots,p-1$ の中の唯一の整数を選べます。

以下、剰余環の元 $t$ に対して $t\bmod p^m$（$m\le n$）は整数代表を法 $p^m$ に還元した剰余類を表します。

[剰余環の演算のwell-defined性](../../RNG/RNG1/index.md#thm-rng1-quotient-well-defined) と同様、整数代表の差が $p^n$ の倍数であるため、この還元は代表の選択に依存しません。

## 2. 乗法を保つ代表を剰余環で計算する

[Teichmüller代表](../DIOG25/index.md#def-diog25-teichmuller) を整数剰余環で表したいです。例えば $p=3$ のとき、法3では $2\cdot2=1$ です。しかし通常の代表整数2の平方4は法9で1に一致しません。代わりに $-1$ を選ぶと、法3で2に一致し、その平方は1です。これを任意の長さ・素数で構成します。

<a id="def-diog26-teichmuller-lift"></a>

<!-- formal-statement-start -->
> **定義（Teichmüller持ち上げ）**
>
> 素数 $p$、整数 $n\ge1$、$a\in\mathbb F_p$ に対して、剰余環 $A_n=\mathbb Z/p^n\mathbb Z$ の元 $t$ が

$$
t\bmod p=a,\qquad t^p=t\quad\text{in }A_n
$$

> を満たすとき、$a$ の長さ $n$ の Teichmüller持ち上げという。その存在と一意性を次の定理で示し、$\tau_n(a)$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog26-teichmuller-lift -->
**定義の確認**

$p=5,n=2,a=2$ では $t=7\bmod25$ が条件を満たします。$7\equiv2\pmod5$、$7^2=49\equiv-1\pmod{25}$ より $7^4\equiv1$、$7^5\equiv7$ です。一方、通常の代表2は $2^5=32\equiv7\pmod{25}$ で固定されません。
<!-- definition-example-end -->

<a id="thm-diog26-teichmuller-lift"></a>

<!-- formal-statement-start -->
> **定理（Teichmüller持ち上げの存在・一意性・整合性）**
>
> 素数 $p$、整数 $n\ge1$ とする。各 $a\in\mathbb F_p$ に対して Teichmüller持ち上げは一意に存在する。$a$ を表す任意の整数 $b$ に対し

$$
\tau_n(a)=b^{p^{n-1}}\bmod p^n.
$$

> 任意の $a,c\in\mathbb F_p$ と $1\le m\le n$ に対して

$$
\tau_n(ac)=\tau_n(a)\tau_n(c),
$$

$$
\tau_n(0)=0,\quad \tau_n(1)=1,\quad
\tau_n(a)\bmod p^m=\tau_m(a).
$$
<!-- formal-statement-end -->

### 証明の見取り図

最初に法 $p$ で一致する整数を $p$ 乗すると、法 $p^2$ で一致します。この精度の向上を繰り返します。固定点の条件も同じ合同で調べられます。

<!-- proof-start -->
### 証明

任意の整数 $b$ で $b^p-b\in p\mathbb Z$ です。実際、[標数 $p$ の体上の Frobenius 写像](../../FLD/FLD3/index.md#thm-fld3-frobenius-automorphism) は $\mathbb F_p$ 上で1と加法を保ちます。整数の剰余類を $\bar b=b\cdot1$ と書けば $(\bar b)^p=b\cdot1=\bar b$ です。[冪による合同の持ち上げ](../DIOG24/index.md#lem-diog24-power-congruence) を $n-1$ 回適用すると

$$
b^{p^n}-b^{p^{n-1}}\in p^n\mathbb Z.
$$

従って $t=b^{p^{n-1}}\bmod p^n$ は $t^p=t$ を満たします。また $b^p\equiv b\pmod p$ を反復すると $t\bmod p=a$ です。

別の整数 $c$ が同じ $a$ を表すなら $b-c\in p\mathbb Z$ です。冪による合同の持ち上げを $n-1$ 回適用すれば

$$
b^{p^{n-1}}-c^{p^{n-1}}\in p^n\mathbb Z.
$$

従って選んだ整数代表に依存しません。

一意性について、条件を満たす元 $u$ を整数 $d$ で表します。固定点条件を反復して $u=u^{p^{n-1}}$ です。$d-b\in p\mathbb Z$ なので上の合同から $u=d^{p^{n-1}}\bmod p^n=t$ となります。$n=1$ でも式は $u=a$ になります。

積について $t=\tau_n(a)$、$s=\tau_n(c)$ とすれば $(ts)^p=t^ps^p=ts$、$ts\bmod p=ac$ です。一意性により積は $\tau_n(ac)$ です。0と1もそれぞれ条件を満たします。最後に $t$ を法 $p^m$ で還元した元は固定点条件と法 $p$ の指定値を保存するため、長さ $m$ での一意性から $\tau_m(a)$ です。
<!-- proof-end -->

$p=3$ で $a=2$ なら $b=-1$ を使えます。指数 $3^{n-1}$ は奇数なので $\tau_n(2)=-1\bmod 3^n$ です。法3では2、法9では8、法27では26になります。桁が増えても前の精度は変わりません。

## 3. Witt座標を剰余類に変換する

[素体上のWitt環と整数剰余環](../DIOG25/index.md#thm-diog25-prime-field-witt) の同型の逆を $\phi_n:W_n(\mathbb F_p)\to A_n$ とします。Teichmüller代表の像が上の持ち上げと一致することを調べます。これにより全座標を変換できます。

<a id="thm-diog26-coordinate-conversion"></a>

<!-- formal-statement-start -->
> **定理（Witt座標と整数剰余類の変換）**
>
> 素数 $p$ と正整数 $n$ に対し、整数の単位元倍による同型の逆写像を $\phi_n:W_n(\mathbb F_p)\to\mathbb Z/p^n\mathbb Z$ とする。任意の $x\in W_n(\mathbb F_p)$ について

$$
\phi_n([a]_n)=\tau_n(a)\quad(a\in\mathbb F_p),
$$

$$
\phi_n(x)=\sum_{j=0}^{n-1}p^j\tau_n(x_j).
$$

> また $1\le m\le n$ に対して先頭 $m$ 成分への切断写像を $T_m$ と書けば

$$
\phi_m(T_m x)=\phi_n(x)\bmod p^m.
$$
<!-- formal-statement-end -->

### 証明の見取り図

Teichmüller代表は乗法を保ち、$p$ 乗で固定されるため、先ほど求めた持ち上げになります。素体上の成分移動は整数の $p$ 倍に対応します。以下、$V^j$ は [Verschiebung](../DIOG25/index.md#def-diog25-verschiebung) を長さを増やしながら $j$ 回適用する合成（$j=0$ は恒等写像）です。

<!-- proof-start -->
### 証明

整数からの写像 $b\mapsto b1_W$ は、先頭成分への射影を取ると $b\bmod p$ になります。実際、この射影は [Witt環の環構造と関手性](../DIOG24/index.md#thm-diog24-ring-functor) により環準同型で、単位元を1に送ります。従って $\phi_n([a]_n)\bmod p=a$ です。

[Teichmüller代表の乗法性](../DIOG25/index.md#thm-diog25-teichmuller-expansion) から $[a]_n^p=[a^p]_n=[a]_n$。$\phi_n$ は環準同型なので、その像も $p$ 乗で固定されます。[持ち上げの一意性](#thm-diog26-teichmuller-lift) より $\phi_n([a]_n)=\tau_n(a)$ です。

次に [標数 $p$ での $p$ 倍公式](../DIOG25/index.md#thm-diog25-verschiebung-identities) を $\mathbb F_p$ 上で反復します。成分の $p$ 乗は恒等写像なので

$$
p^j[a]_n=(\underbrace{0,\ldots,0}_j,a,0,\ldots,0)
=V^j([a]_{n-j}).
$$

[Teichmüller展開](../DIOG25/index.md#thm-diog25-teichmuller-expansion) にこの等式を適用すると

$$
x=\sum_{j=0}^{n-1}p^j[x_j]_n.
$$

環準同型 $\phi_n$ を作用させれば変換公式を得ます。

法 $p^m$ では $j\ge m$ の項は零になります。$j<m$ については [持ち上げの整合性](#thm-diog26-teichmuller-lift) により $\tau_n(x_j)$ を $\tau_m(x_j)$ へ還元できます。残った和は長さ $m$ の変換公式で $T_m x$ の像です。
<!-- proof-end -->

例えば $p=3,n=3,x=(2,1,2)$ の像は

$$
\phi_3(x)=26+3\cdot1+9\cdot26
=263\equiv20\pmod{27}.
$$

通常の桁で20は $2+0\cdot3+2\cdot9$ です。従って通常の桁は $(2,0,2)$ であり、Witt座標 $(2,1,2)$ とは異なります。長さ2に切断すると $\phi_2(2,1)=8+3=11\equiv2\pmod9$ で、20を法9で還元した値と一致します。

## 4. 一桁ずつ逆変換する

通常の桁では $p$ で割った余りを取り、余りを引いてから $p$ で割ります。Witt座標でも法 $p$ の余りを使いますが、引くものは普通の代表整数ではなくTeichmüller持ち上げです。剰余類を $p$ で割る操作は精度を一つ減らして行います。例えば法9で $6$ を表す整数として6と15を選ぶと、それぞれ3で割った商は2と5です。これらは法3で同じ剰余類になりますが、法9では同じではありません。従って次の段階の剰余環は法を一段下げます。

<a id="prop-diog26-inverse-coordinates"></a>

<!-- formal-statement-start -->
> **命題（Witt座標の逐次復元）**
>
> 素数 $p$、整数 $n\ge1$ とし、$A_n=\mathbb Z/p^n\mathbb Z$ の元 $z$ を取る。$z^{(0)}=z$ と置く。各段階の残りの剰余類を $z^{(j)}\in A_{n-j}$ と書く（上付きの括弧は冪ではなく段階番号である）。$0\le j<n$ の各段階で

$$
x_j=z^{(j)}\bmod p
$$

> を選び、$j<n-1$ なら

$$
z^{(j+1)}=
\frac{z^{(j)}-\tau_{n-j}(x_j)}{p}\bmod p^{n-j-1}
$$

> とする。ここで分子を表す整数を $p$ で割り、指定された法で還元する。商は整数代表の選択に依存しない。この手順で得られる組 $x$ は $\phi_n^{-1}(z)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

法 $p$ で先頭成分を決定した後、持ち上げを引けば分子は $p$ で割れます。変換公式の残りの項から次の長さの問題が現れます。

<!-- proof-start -->
### 証明

商を取る段階 $0\le j<n-1$ では $r=n-j\ge2$ とします。分子は $A_r$ で法 $p$ の剰余が0なので、整数代表は $p$ の倍数です。別の代表との差は $p^r$ の倍数であり、$p$ で割った後の差は $p^{r-1}$ の倍数です。従って商は $A_{r-1}$ の元として定まります。

[Witt座標と整数剰余類の変換](#thm-diog26-coordinate-conversion) で $x=\phi_n^{-1}(z)$ とします。初めは

$$
z^{(0)}=\sum_{k=0}^{n-1}p^k\tau_n(x_k).
$$

一般の段階で

$$
z^{(j)}=\sum_{k=j}^{n-1}p^{k-j}\tau_{n-j}(x_k)
\quad\text{in }A_{n-j}
$$

が成立すると仮定します。法 $p$ で還元すれば先頭項だけが残り $z^{(j)}\bmod p=x_j$ です。先頭項を引いて $p$ で割ると

$$
z^{(j+1)}=\sum_{k=j+1}^{n-1}
p^{k-j-1}\tau_{n-j-1}(x_k)
$$

となります。ここで [持ち上げの整合性](#thm-diog26-teichmuller-lift) を使いました。従って帰納法で全成分を復元できます。最後は法 $p$ の値を取るだけで終わります。
<!-- proof-end -->

例えば $p=3,n=3,z=17$ なら $x_0=2$ です。$\tau_3(2)=26$ を引くので

$$
z^{(1)}=(17-26)/3=-3\equiv6\pmod9.
$$

次は $x_1=0$、$\tau_2(0)=0$ なので $z^{(2)}=6/3=2\bmod3$。よって $x=(2,0,2)$ です。通常の桁は $17=2+2\cdot3+1\cdot9$ から $(2,2,1)$ となります。商が負になっても、次の法で還元すれば正しく復元できます。

## 5. 繰り上がりの違い

長さ2で $x=(a,u)$、$y=(b,v)$ を足します。通常の桁では先頭桁を $0,\ldots,p-1$ の整数として足し、その和が $p$ 以上かどうかで繰り上がりが生じます。Witt座標では第0成分の加法は同じですが、第1成分の補正には持ち上げの差が関わります。

<a id="prop-diog26-teichmuller-carry"></a>

<!-- formal-statement-start -->
> **命題（長さ2のTeichmüller繰り上がり）**
>
> 素数 $p$ と $a,b,u,v\in\mathbb F_p$ を取る。$x=(a,u),y=(b,v)$ の $W_2(\mathbb F_p)$ での和は

$$
x+y=(a+b,u+v+C(a,b)),
$$

$$
C(a,b)=\frac{\tau_2(a)+\tau_2(b)-\tau_2(a+b)}p
\bmod p.
$$

> 分子の整数代表を $p$ で割って還元する。この補正は

$$
C(a,b)=-\sum_{\ell=1}^{p-1}
\frac{\binom p\ell}{p}a^\ell b^{p-\ell}
\quad\text{in }\mathbb F_p
$$

> とも計算できる。係数は整数である。
<!-- formal-statement-end -->

### 証明の見取り図

変換公式で剰余環へ移し、第0成分の持ち上げを引きます。また持ち上げの具体式に二項展開を使えば、Witt加法の補正多項式が再び現れます。

<!-- proof-start -->
### 証明

[Witt座標と整数剰余類の変換](#thm-diog26-coordinate-conversion) より

$$
\phi_2(x+y)=\tau_2(a)+\tau_2(b)
+p(\tau_2(u)+\tau_2(v)).
$$

法 $p$ では $a+b$ が残るので、[逐次復元](#prop-diog26-inverse-coordinates) により第1成分は

$$
\frac{\tau_2(a)+\tau_2(b)-\tau_2(a+b)}p
+\tau_2(u)+\tau_2(v)\bmod p.
$$

最後の二項は $u+v$ に還元されます。分子は法 $p$ で0であり、整数代表を変えた差は $p^2$ の倍数なので商の法 $p$ での値は一定です。

整数 $A,B$ をそれぞれ $a,b$ の代表とします。[持ち上げの公式](#thm-diog26-teichmuller-lift) から $\tau_2(a)=A^p$、$\tau_2(b)=B^p$、$\tau_2(a+b)=(A+B)^p$ が法 $p^2$ で成立します。従って補正を求める分子は法 $p^2$ で

$$
A^p+B^p-(A+B)^p
=-\sum_{\ell=1}^{p-1}\binom p\ell A^\ell B^{p-\ell}.
$$

[長さ2のWitt演算の整数係数形](../DIOG23/index.md#prop-diog23-low-operations) の導出と同じく、素数 $p$ について $1\le\ell<p$ では二項係数が $p$ の倍数です。各係数を整数として $p$ で割ってから法 $p$ で還元すれば主張の式になります。これは [長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) の加法補正そのものです。
<!-- proof-end -->

$p=5,a=b=2$ では通常の桁では $2+2=4$ なので繰り上がりはありません。一方 $\tau_2(2)=7$、$\tau_2(4)=24$ なので

$$
C(2,2)=(7+7-24)/5=-2\equiv3\pmod5.
$$

従ってWitt環で $(2,0)+(2,0)=(4,3)$ です。対応する整数の和は法25で14であり、通常の整数2同士を足した結果ではありません。乗法では $[2]^2=[4]$ なので $7^2\equiv24$ と整合します。

## 6. 有限精度をつなぐ

精度 $n+1$ の剰余類から法 $p^n$ へ還元すると、Witt側では最後の成分だけを忘れます。この対応は長さごとに別の規則を作っているのではなく、前の精度を保ったまま延長できる規則です。

例えば $p=3$ で剰余類 $2\bmod9$ の三つの延長は $2,11,20\bmod27$ です。対応する長さ2の座標は $(2,1)$。[変換公式](#thm-diog26-coordinate-conversion) から長さ3では $(2,1,0),(2,1,1),(2,1,2)$ がそれぞれ $29\equiv2$、$38\equiv11$、$263\equiv20$ を表します。このように有限精度での全延長が末尾一成分の選択に対応します。

任意の長さで整合する剰余類の列 $(z_n)_{n\ge1}$（各 $z_n\in A_n$、$z_{n+1}\bmod p^n=z_n$）を考えると、逐次復元の結果も整合します。逆に無限の成分列 $(x_j)_{j\ge0}$ から各長さで変換公式を評価すれば整合する剰余類の列が得られます。この対応は [切断の整合性](#thm-diog26-coordinate-conversion) と各長さでの同型性により互いに逆になります。各精度で有限個の項を計算するだけで、整合する剰余類の列全体を扱えます。次の講義ではこの有限精度の考え方を、関数の高次の情報を記述する方法へつなげます。

## 演習

<a id="ex-diog26-a01"></a>

### DIOG26-A01

- Level: A

$p=5,n=2$ で $\tau_2(2),\tau_2(3),\tau_2(4)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[持ち上げの公式](#thm-diog26-teichmuller-lift) では5乗を法25で還元します。$2^5=32\equiv7$、$3^5=243\equiv18$、$4^5=1024\equiv24$ です。
<!-- solution-end -->

<a id="ex-diog26-a02"></a>

### DIOG26-A02

- Level: A

$p=3,n=3$ で $(1,2,1)$ を整数剰余類と通常の桁に直してください。

<!-- solution-start -->
**詳細解答**

[変換公式](#thm-diog26-coordinate-conversion) と $\tau_3(2)=26$ より $1+3\cdot26+9=88\equiv7\pmod{27}$。$7=1+2\cdot3+0\cdot9$ なので通常の桁は $(1,2,0)$ です。
<!-- solution-end -->

<a id="ex-diog26-a03"></a>

### DIOG26-A03

- Level: A

$p=5,n=2$ で整数 $13\bmod25$ のWitt座標を復元してください。

<!-- solution-start -->
**詳細解答**

[逐次復元](#prop-diog26-inverse-coordinates) から $x_0=3$、$\tau_2(3)=18$ なので $(13-18)/5=-1\equiv4\pmod5$。よって $(3,4)$ です。検算すると $18+5\cdot24=138\equiv13\pmod{25}$ となります。
<!-- solution-end -->

<a id="ex-diog26-a04"></a>

### DIOG26-A04

- Level: A

$p=3$ で $C(2,2)$ を求め、$W_2(\mathbb F_3)$ で $(2,1)+(2,2)$ を計算してください。

<!-- solution-start -->
**詳細解答**

[長さ2のTeichmüller繰り上がり](#prop-diog26-teichmuller-carry) から $a+b=1$、$\tau_2(2)=8$、$\tau_2(1)=1$ なので $C=(8+8-1)/3=5\equiv2\pmod3$。第1成分は $1+2+2=5\equiv2$、和は $(1,2)$ です。
<!-- solution-end -->

<a id="ex-diog26-b01"></a>

### DIOG26-B01

- Level: B

$p=2,n=4$ で通常の二進桁とWitt座標が全て一致することを証明し、$(1,0,1,1)$ を十進表記にしてください。

<!-- solution-start -->
**詳細解答**

$\mathbb F_2$ の元は0と1だけです。[持ち上げの公式](#thm-diog26-teichmuller-lift) でそれぞれの持ち上げは0と1なので、[変換公式](#thm-diog26-coordinate-conversion) は通常の二進桁の和 $\sum_{j=0}^3 2^j x_j$ に一致します。従って $1+4+8=13$ です。同じ議論は任意の長さにも成立します。
<!-- solution-end -->

<a id="ex-diog26-b02"></a>

### DIOG26-B02

- Level: B

$p=5,n=2$ で $(2,1)(3,2)$ をWitt座標で求めてください。整数剰余環を経由し、[長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) でも検算してください。

<!-- solution-start -->
**詳細解答**

[持ち上げの公式](#thm-diog26-teichmuller-lift) から $\tau_2(1)=1$、$\tau_2(2)=7$、$\tau_2(3)=18$ です。[変換公式](#thm-diog26-coordinate-conversion) で二つの像を求めます。

$$
\begin{aligned}
\phi_2(2,1)&=7+5=12,\\
\phi_2(3,2)&=18+5\cdot7=53\equiv3\pmod{25}.
\end{aligned}
$$

$\phi_2$ は環同型なので、積の像は $12\cdot3=36\equiv11\pmod{25}$ です。[逐次復元](#prop-diog26-inverse-coordinates) で先頭成分は $x_0=1$、残りの精度での商は

$$
z^{(1)}=(11-\tau_2(1))/5=2\bmod5.
$$

従って積は $(1,2)$ です。

直接計算でも [長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) の整数係数形から、第一成分は $2\cdot3=1$ です。第二成分は

$$
2^5\cdot2+3^5\cdot1+5\cdot1\cdot2
=2\cdot2+3\cdot1=7=2
\quad\text{in }\mathbb F_5.
$$

最後の項は標数5で消えます。両方の計算が一致しました。
<!-- solution-end -->

<a id="ex-diog26-b03"></a>

### DIOG26-B03

- Level: B

$p=3$ とし、法9での剰余類 $5$ の法27での全ての延長を列挙し、それぞれの長さ3のWitt座標を求めてください。

<!-- solution-start -->
**詳細解答**

延長は $5+9h$（$h=0,1,2$）、すなわち5,14,23です。[逐次復元](#prop-diog26-inverse-coordinates) で法9では $x_0=2$、$(5-8)/3=-1\equiv2$ なので $(2,2)$ です。[切断の整合性](#thm-diog26-coordinate-conversion) から長さ3では $(2,2,c)$ の形です。像は

$$
26+3\cdot26+9\tau_3(c)
\equiv23+9c\pmod{27}.
$$

$c=0,1,2$ に対し23,5,14となります。よって5に $(2,2,1)$、14に $(2,2,2)$、23に $(2,2,0)$ が対応します。
<!-- solution-end -->

<a id="ex-diog26-c01"></a>

### DIOG26-C01

- Level: C

任意の素数 $p$ と正整数 $n$、$z\in A_n$ について、$z$ が $p^j$ の倍数であることとWitt座標の先頭 $j$ 成分が零であることが同値であると証明してください（$0\le j\le n$）。さらに $p=5,n=3,z=75$ のWitt座標を求めてください。

<!-- solution-start -->
**詳細解答**

$j=0$ は全元について成立します。$1\le j\le n$ では $z$ が $p^j$ の倍数である条件は $z\bmod p^j=0$ です。[切断の整合性](#thm-diog26-coordinate-conversion) から、$x=\phi_n^{-1}(z)$ と置けば

$$
z\bmod p^j=\phi_j(T_jx).
$$

$\phi_j$ は [素体上のWitt環と整数剰余環の同型](../DIOG25/index.md#thm-diog25-prime-field-witt) の逆であり、零の逆像は零だけです。従って条件は $T_jx=0$、すなわち先頭 $j$ 成分が零と同値です。

$75=25\cdot3$ なので $x_0=x_1=0$。残る成分は [変換公式](#thm-diog26-coordinate-conversion) で $25\tau_3(x_2)\equiv75\pmod{125}$、すなわち $\tau_3(x_2)\equiv3\pmod5$ から $x_2=3$ です。よって $(0,0,3)$ です。なお $25\tau_3(3)$ の法125での値は $\tau_3(3)\equiv3\pmod5$ だけで決まります。
<!-- solution-end -->

参考：[Kedlaya, Witt vectors](https://kskedlaya.org/prismatic/sec_Witt.html)。
