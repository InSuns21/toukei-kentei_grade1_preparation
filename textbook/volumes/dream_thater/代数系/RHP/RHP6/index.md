# RHP6 補助CM数体と惰性素数

[RHP4の二次文字付き重み表](../RHP4/index.md#def-rhp4-weight-table)では係数 $(1-\chi_d(p^h))\log p$ が現れました。[RHP5の整除性の対数会計](../RHP5/index.md#thm-rhp5-log-divisibility-budget)では素数ごとの利得を足しました。本講では、なぜこの係数が幾何的構成で扱う素数を選び出すのかを数体の言葉に翻訳します。さらに円分体を加えて、後続の評価写像を置く場所を作ります。

## 1. 虚二次体から補助数体へ

[数体](../../ANF/ANF1/index.md#def-anf1-number-field)とは有理数体の有限次拡大です。複素埋め込みは、有理数を固定して数体の元を複素数へ写す体の準同型です。どの複素埋め込みも数体の全元を実数へ送る場合を総実数体、実数体への埋め込みが一つも存在しない場合を総虚数体と呼びます。総実数体の二次拡大が総虚数体であれば、複素共役で対になる二つの埋め込みを一組として扱えます。

<a id="def-rhp6-cm-field"></a>

<!-- formal-statement-start -->
> **定義（CM数体）**
>
> 総実数体 $F$ の二次拡大 $E/F$ であって、$E$ が総虚数体であるとき、$E$ を CM数体という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp6-cm-field -->
**定義の確認**：$K=\mathbb Q(\sqrt{-7})$ を取ります。

$\mathbb Q$ の埋め込みは恒等写像で総実です。

$X^2+7$ は実根を持たず、二次式なので有理数上既約です。[単純代数拡大の次数公式](../../FLD/FLD1/index.md#cor-fld1-simple-extension-degree)から $[K:\mathbb Q]=2$ です。

ここで $\sqrt{-7}=i\sqrt7$ を選び、$i^2=-1$ とします。埋め込み $\sigma$ は有理数と積を保つので、

$$
\sigma(\sqrt{-7})^2=\sigma(-7)=-7.
$$

従って $\sigma(\sqrt{-7})=\pm i\sqrt7$ であり、どの体埋め込みもこの元を非実数に送るため、実数体への埋め込みは存在しません。

したがって $K$ は CM数体です。

複素共役 $c$ は $\sqrt{-7}\mapsto-\sqrt{-7}$ と作用します。$K$ の元を基底 $1,\sqrt{-7}$ で $a+b\sqrt{-7}$（$a,b\in\mathbb Q$）と表せば、共役で固定される条件は

$$
a+b\sqrt{-7}=a-b\sqrt{-7}
\quad\Longleftrightarrow\quad
2b\sqrt{-7}=0
\quad\Longleftrightarrow\quad b=0
$$

です。従って固定体は $\mathbb Q$ です。
<!-- definition-example-end -->

以下、$d\equiv7\pmod8$ を満たす素数 $d$ を取り $K=\mathbb Q(\sqrt{-d})$ とします。

[二次体の判別式](../../ANF/ANF2/index.md#thm-anf2-quadratic-discriminant)より $-d\equiv1\pmod4$ なので

$$
\mathcal O_K=\mathbb Z[(1+\sqrt{-d})/2],\qquad D_K=-d.
$$

## 2. 二次文字が分解を検出する

[Legendre 記号](../../NT/NT3/index.md#def-nt3-legendre-symbol)を使って、整数 $n$ に対し $\chi_K(n)=\left(\frac nd\right)$ と置きます。本文ではこの記号を $(n/d)$ とも略記します（通常の割り算ではありません）。

法 $d$ で非零平方なら1、非平方なら $-1$、$d$ の倍数なら0です。

ここでいう素数の惰性とは、[完全分裂・惰性・分岐](../../ANF/ANF4/index.md#def-anf4-splitting-types)のうち $(p)$ が素イデアルのまま残り、剰余次数が2となる場合です。

各素イデアル $\mathfrak p$ に対する [分岐指数と剰余次数](../../ANF/ANF4/index.md#def-anf4-ramification-residue)を $e,f$ と書きます。

二次体の完全分裂では二つの素イデアルで各 $e=f=1$、分岐では一つの素イデアルで $e=2,f=1$ です。

<a id="thm-rhp6-character-splitting"></a>

<!-- formal-statement-start -->
> **定理（二次文字による補助体の素数選択）**
>
> 素数 $d\equiv7\pmod8$ に対して $K=\mathbb Q(\sqrt{-d})$、$\chi_K(n)=(n/d)$ とする。
>
> 任意の有理素数 $p$ の分解型は次のように判定できる。

$$
\chi_K(p)=
\begin{cases}
1 & \text{完全分裂},\\
-1 & \text{惰性},\\
0 & \text{分岐}.
\end{cases}
$$

> 特に $2$ は完全分裂し、分岐する素数は $d$ のみである。
<!-- formal-statement-end -->

### 証明の見取り図

奇素数では判別式の平方性を、分母が $p$ の Legendre 記号から分母が $d$ の記号へ変換します。素数2は別に判定します。

<!-- proof-start -->
### 証明

奇素数 $p\ne d$ では [Legendre 記号の乗法性](../../NT/NT3/index.md#prop-nt3-legendre-multiplicative)、[平方剰余の相互法則](../../NT/NT3/index.md#thm-nt3-quadratic-reciprocity)と[第一補充法則](../../NT/NT3/index.md#thm-nt3-supplement-minus-one)により

$$
\begin{aligned}
(-d/p)&=(-1/p)(d/p)\\
&=(-1)^{(p-1)/2}
(-1)^{(p-1)(d-1)/4}(p/d)\\
&=(p/d).
\end{aligned}
$$

最後は $(d-1)/2$ が奇数であり、符号二つの積の指数が

$$
\frac{p-1}{2}\left(1+\frac{d-1}{2}\right)
=\frac{p-1}{2}\frac{d+1}{2}
$$

と偶数になるためです。

[二次体での分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting)を $D_K=-d$ に適用すると、値1なら完全分裂、値 $-1$ なら惰性です。

$p=d$ では判別式が零となり分岐、文字の値も0です。

$p=2$ の場合は $D_K\equiv1\pmod8$ なので完全分裂します。一方、[第二補充法則](../../NT/NT3/index.md#thm-nt3-supplement-two)より $(2/d)=1$ です。これで全素数を尽くしました。
<!-- proof-end -->

例えば $d=7$ の非零平方は $1,2,4$ です。

$2$ は分裂、$3$ は惰性、$7$ は分岐、$11$ は法7で4なので分裂します。

$p=3$ の剰余体は9元、$p=7$ の剰余体は7元であり、どちらも素イデアルが一つというだけでは同じ現象ではありません。

## 3. Frobenius は奇数回で共役を残す

素数 $p\ne d$ とその上の素イデアル $\mathfrak p$ を取ります。

剰余体 $\mathcal O_K/\mathfrak p$ の元を $\bar z$ と書き、$p$ 乗写像 $\bar z\mapsto\bar z^p$ を算術的 Frobenius と呼びます。持ち上げられた自己同型を以下では $\operatorname{Frob}_p$ と書きます。

非分岐の場合、局所体の自己同型へ一意に持ち上がります（[惰性群と剰余次数の完全列](../../ANF/ANF13/index.md#thm-anf13-inertia-exact)）。

二次体では素数が分裂するか惰性かによって、この作用は恒等または複素共役になります。

<a id="prop-rhp6-frobenius-parity"></a>

<!-- formal-statement-start -->
> **命題（二次体の Frobenius と冪の偶奇）**
>
> 上の $K$ と $p\ne d$ について、$K/\mathbb Q$ の算術的 Frobenius は $\chi_K(p)=1$ なら恒等写像、$\chi_K(p)=-1$ なら複素共役 $c$ である。任意の整数 $h\ge1$ について
>

$$
1-\chi_K(p^h)=
\begin{cases}
2&\text{惰性かつ }h\text{ が奇数},\\
0&\text{それ以外}
\end{cases}
$$
>
> であり、惰性の場合に限り奇数回の Frobenius が $c$ と一致する。
<!-- formal-statement-end -->

### 証明の見取り図

剰余次数が1なら剰余体上の作用は恒等、2なら位数2です。これを二次体の自己同型と対応させ、乗法性で冪に移します。

<!-- proof-start -->
### 証明

[二次文字による補助体の素数選択](#thm-rhp6-character-splitting)により分裂の場合は局所次数1です。したがって Frobenius は恒等写像です。惰性の場合は局所次数2、分岐指数1、剰余次数2です。[惰性群と剰余次数の完全列](../../ANF/ANF13/index.md#thm-anf13-inertia-exact)で惰性群の位数は1、剰余体の Galois 群は $p$ 乗写像が生成する位数2の群です。大域の複素共役は唯一の非自明な自己同型であり、惰性の素イデアルを固定するため局所体に作用します。従って持ち上げられた非自明な元は $c$ です。

[Legendre 記号の乗法性](../../NT/NT3/index.md#prop-nt3-legendre-multiplicative)より $\chi_K(p^h)=\chi_K(p)^h$ です。

値1なら全ての冪で1、値 $-1$ なら奇数冪で $-1$、偶数冪で1です。

自己同型の冪は写像の反復合成を表し、$c^2=\mathrm{id}$ です。従って $\operatorname{Frob}_p^h=c$ となるのは惰性かつ $h$ が奇数のときに限ります。
<!-- proof-end -->

$d=7,p=3$ では $\sqrt{-7}$ の剰余を $u$ とすると $u^2=-7=2$（法3）です。従って $u^3=2u=-u$、$u^9=(-u)^3=u$。実際に一回では共役、二回では恒等となります。分岐する $p=d$ ではこの非分岐の持ち上げを適用できません。$\chi_K(d^h)=0$ は別に処理します。

## 4. 重み付き恒等式：分岐項を落とさない

[RHP2の二次文字と剰余類で選ぶ素数冪重み](../RHP2/index.md#def-rhp2-weight)から、剰余類を指定しない重みは

$$
\Lambda_K(n)=\Lambda(n)(1-\chi_K(n))
$$

です。ここで $\Lambda(p^h)=\log p$、素数冪でない正整数では0です。

実数 $z$ の正の部分を $z_+=\max(z,0)$ と書きます。

以下、$a>0$、$w$ は整数 $n\ge2$ 上の正の重み、$g$ は同じ整数上の複素数値関数です。素数を添字とする和 $\sum_p$ は有理素数全体を走ります。

<a id="thm-rhp6-weighted-inert-sum"></a>

<!-- formal-statement-start -->
> **定理（惰性素数冪と分岐素数冪の重み付き恒等式）**
>
> 上の $K$、正実数 $a$、各整数 $n\ge2$ に対して $w(n)\ge w_*>0$ となる実数値関数 $w$、任意の複素数値関数 $g$ を取る。このとき
>

$$
\begin{aligned}
&\sum_{n\ge2}\Lambda_K(n)g(n)(a/n-w(n))_+\\
&=2\sum_{\chi_K(p)=-1}\log p
\sum_{\substack{h\ge1\\h\text{ 奇数}}}
g(p^h)(a/p^h-w(p^h))_+\\
&\quad+\log d\sum_{h\ge1}
g(d^h)(a/d^h-w(d^h))_+ .
\end{aligned}
$$
>
> 全ての和は有限である。
<!-- formal-statement-end -->

### 証明の見取り図

素数冪でない整数を除き、各素数について文字の値を三通りに分けます。分岐素数には奇数指数への制限も係数2もありません。

<!-- proof-start -->
### 証明

$n\ge a/w_*$ なら $a/n\le w_*\le w(n)$ なので正の部分は零です。従って和を有限個の素数冪の和として並べ替えられます。[Legendre 記号の乗法性](../../NT/NT3/index.md#prop-nt3-legendre-multiplicative)を分岐素数を含めて適用すると、$\chi_K(p^h)=\chi_K(p)^h$ なので左辺は次の式になります。

$$
\sum_p\log p\sum_{h\ge1}
(1-\chi_K(p)^h)g(p^h)(a/p^h-w(p^h))_+.
$$

[二次体の Frobenius と冪の偶奇](#prop-rhp6-frobenius-parity)により、分裂素数では全項零、惰性素数では奇数指数のみ係数2です。残る $p=d$ では $h\ge1$ に対して $0^h=0$ なので係数は1です。以上を代入すれば結論となります。
<!-- proof-end -->

例えば $d=7,a=10,w(n)=1,g(n)=1$ では対象となる素数冪は $2,3,4,5,7,8,9$ です。2は分裂、3と5は惰性、7は分岐します。9は惰性素数の偶数冪なので消えます。残る和は

$$
2\log3(10/3-1)+2\log5(10/5-1)
+\log7(10/7-1)
=\tfrac{14}{3}\log3+2\log5+\tfrac37\log7.
$$

$g(n)=\mathbf1_{n\equiv1\pmod q}$ とすれば剰余類を限定した重みになります。

[RHP4の重み表](../RHP4/index.md#def-rhp4-weight-table)では $g$ が行・列の選択、$w$ がセルごとの正の重みです。

セルが有限個なら最小の重みを $w_*$ に取れます。

係数2はこの文字の差から生じたものであり、個々の局所評価写像の消失度が既に2倍と証明されたわけではありません。

## 5. 円分 CM数体を作る

後続では $K$ だけでなく、整数 $q\ge2$ に対し [1の原始 $q$ 乗根](../../../幾何系/SQC/SQC5/index.md#def-sqc5-primitive-root) $\zeta_q=\exp(2\pi i/q)$ を添加します。

$$
E=K(\zeta_q)
$$

を用います。

[法 $q$ の単数群](../../NT/NT2/index.md#def-nt2-unit-group) $(\mathbb Z/q\mathbb Z)^\times$ は $q$ と互いに素な剰余類の乗法群であり、その元の個数を [Eulerのφ関数](../../NT/NT2/index.md#def-nt2-euler-phi) $\varphi(q)$ と書きます。

$\operatorname{Gal}(E/K)$ は $K$ を固定する $E$ の体自己同型からなる [Galois 群](../../FLD/FLD4/index.md#def-fld4-finite-galois)です。

円分体を加えると、重みを割り当てる埋め込みの集合を合同類でラベル付けできます。

ここでは $q$ と $d$ が互いに素という条件が重要になります。

<a id="thm-rhp6-cyclotomic-cm"></a>

<!-- formal-statement-start -->
> **定理（補助円分 CM数体の埋め込み）**
>
> 素数 $d\equiv7\pmod8$、整数 $q\ge2$、$\gcd(q,d)=1$ とし、$K=\mathbb Q(\sqrt{-d})$、$E=K(\zeta_q)$ とする。$E$ は CM数体であり、
>

$$
[E:K]=\varphi(q),\qquad
\operatorname{Gal}(E/K)\simeq(\mathbb Z/q\mathbb Z)^\times.
$$
>
> 固定した $K\subset\mathbb C$ の埋め込みを延長する $E$ の埋め込みは、複素共役で対にした全複素埋め込みからちょうど一つずつ選ぶ。
<!-- formal-statement-end -->

### 証明の見取り図

まず二次 Gauss 和を計算し、$K$ を $d$ 次円分体に入れます。

互いに素な二つの円分体の合成体の次数を比較して $K$ と $q$ 次円分体が独立であることを確かめます。

最後に複素共役の固定体が総実であることを確認します。

<!-- proof-start -->
### 証明

$\eta=\zeta_d$、$\chi(n)=(n/d)$ として $G=\sum_{a=1}^{d-1}\chi(a)\eta^a$ を考えます。

非零平方と非平方の個数はそれぞれ $(d-1)/2$ なので $\sum_{a=1}^{d-1}\chi(a)=0$ です。

複素共役は $\overline\eta=\eta^{-1}$ と作用し、$\chi(a)$ は実数です。

法 $d$ で添字を $a=-b$ と置き換えると非零剰余類全体の置換になるので、[Legendre 記号の乗法性](../../NT/NT3/index.md#prop-nt3-legendre-multiplicative)と[第一補充法則](../../NT/NT3/index.md#thm-nt3-supplement-minus-one)から

$$
\overline G=\sum_{a=1}^{d-1}\chi(a)\eta^{-a}
=\sum_{b=1}^{d-1}\chi(-b)\eta^b
=\chi(-1)G=-G
$$

です。

一方、$|G|^2$ の二重和で $a=tb$（法 $d$）と置き換えると、$b$ は非零なので $t$ も非零の全剰余類を走ります。乗法性と $\chi(b)^2=1$ より

$$
\begin{aligned}
|G|^2
&=\sum_{a,b=1}^{d-1}\chi(a)\chi(b)\eta^{a-b}\\
&=\sum_{t=1}^{d-1}\chi(t)
\sum_{b=1}^{d-1}\eta^{(t-1)b}\\
&=(d-1)-\sum_{t=2}^{d-1}\chi(t)=d .
\end{aligned}
$$

内側の和は $t=1$ で $d-1$、それ以外では等比級数 $\sum_{b=0}^{d-1}\eta^{(t-1)b}=0$ から $-1$ です。従って $G\overline G=-G^2=d$ であり、$G$ は $X^2+d$ の根です。よって $G=\pm\sqrt{-d}$ となり、$K\subset\mathbb Q(\eta)$ です。

$A=\mathbb Q(\eta)$、$B=\mathbb Q(\zeta_q)$ と書きます。

$\eta=\zeta_{dq}^{q}$、$\zeta_q=\zeta_{dq}^{d}$ であり、$u q+v d=1$ となる整数 $u,v$ が存在するので $\zeta_{dq}=\eta^u\zeta_q^v$ です。

よって合成体 $AB=\mathbb Q(\zeta_{dq})$ です。

[円分多項式の既約性](../../../幾何系/SQC/SQC5/index.md#thm-sqc5-cyclotomic-irreducibility)より

$$
[AB:\mathbb Q]=\varphi(dq)=\varphi(d)\varphi(q)=[A:\mathbb Q][B:\mathbb Q].
$$

中央の等式は $\gcd(d,q)=1$ のもとでの [φ 関数の積公式](../../NT/NT2/index.md#prop-nt2-totient-formula)によります。

[中国剰余定理](../../NT/NT1/index.md#thm-nt1-crt-constructive)によって法 $dq$ の単数が法 $d$ と法 $q$ の単数の組に一対一に対応するためです。

[塔の次数公式](../../FLD/FLD1/index.md#thm-fld1-tower-law)で $[AB:B]=[AB:\mathbb Q]/[B:\mathbb Q]=[A:\mathbb Q]$ です。

もし $K\subset B$ なら、$A$ の $K$ 上の基底 $a_1,\ldots,a_m$（$m=[A:K]$）を取ります。

$$
V=\sum_{j=1}^m B a_j
$$

は $A,B$ を含みます。$a_i a_j$ が $K$ 係数で基底展開できるため、積でも閉じています。

$V$ は体 $AB$ 内の有限次元 $B$ 部分空間です。非零元 $v\in V$ による乗法 $V\to V$ は単射、従って全射です。

よって $vw=1$ となる $w\in V$ があり、$V$ 自体が体です。従って $V=AB$ となります。

すると $[AB:B]\le m=[A:\mathbb Q]/2$ となり、先ほどの $[AB:B]=[A:\mathbb Q]$ と矛盾します。

従って $X^2+d$ は $B$ 上も既約で、$[E:B]=2$。

[塔の次数公式](../../FLD/FLD1/index.md#thm-fld1-tower-law)から

$$
[E:K]=[E:\mathbb Q]/2=[B:\mathbb Q]=\varphi(q).
$$

$\zeta_q$ の $K$ 上の最小多項式は次数 $\varphi(q)$ の円分多項式そのものです。

根 $\zeta_q^a$（$a$ は法 $q$ の単数を一度ずつ走る）は全て $E$ 内にあり、相異なります。

[有限分離拡大の埋め込み数](../../FLD/FLD4/index.md#thm-fld4-separable-embedding-count)より $K$ を固定する埋め込みは $\varphi(q)$ 個であり、それぞれ $\zeta_q$ の像となる根によって一意に決まります。

すべての像が $E$ 内にあるため $E/K$ は Galois 拡大です。各根に対応する自己同型は

$$
\zeta_q\mapsto\zeta_q^a
$$

で与えられます。

合成は指数の乗法となり、主張の群同型を得ます。

$E$ は $X^2+d$ と円分多項式の積の分解体であり、標数0なので $\mathbb Q$ 上も [有限 Galois 拡大](../../FLD/FLD4/index.md#def-fld4-finite-galois)です。制限写像

$$
\operatorname{Gal}(E/\mathbb Q)\to
\operatorname{Gal}(K/\mathbb Q)\times\operatorname{Gal}(B/\mathbb Q)
$$

は単射です。

[Galois 群の位数と拡大次数](../../FLD/FLD4/index.md#cor-fld4-galois-order-degree)より両群の位数は $2\varphi(q)$ なので全射でもあります。

$q\ge3$ では [円分体のGalois群](../../../幾何系/SQC/SQC5/index.md#prop-sqc5-cyclotomic-galois)は可換です。

$q=2$ でも $\zeta_2=-1\in\mathbb Q$ なので $B=\mathbb Q$、その Galois 群は自明群で可換です。

$K/\mathbb Q$ の群も位数2で可換ですから、直積と同型な $E/\mathbb Q$ の Galois 群も可換です。

複素共役 $c$ は $K$ 上で非自明なので位数2です。

[有限 Galois 理論の基本定理](../../FLD/FLD4/index.md#thm-fld4-fundamental-galois)から固定体 $E^+=\{x\in E:c(x)=x\}$ は $[E:E^+]=2$ を満たします。

任意の埋め込み $\sigma:E\to\mathbb C$ は Galois 性により自己同型とみなせ、任意の $x\in E^+$ に対して

$$
\overline{\sigma(x)}=c\sigma(x)=\sigma c(x)=\sigma(x).
$$

従って $E^+$ のどの埋め込みも全ての元を実数へ送ります（$E^+$ の埋め込みは $E$ に延長できます）。

$E$ 自体は虚二次体 $K$ を含むため総虚です。

[CM数体](#def-rhp6-cm-field)の条件を満たします。

任意の複素埋め込み $\sigma$ の共役 $c\sigma$ は $K$ 上で反対の埋め込みを誘導するため、各対のちょうど一方が固定した $K$ の埋め込みを延長します。
<!-- proof-end -->

例として $d=7,q=4$ なら $E=\mathbb Q(\sqrt{-7},i)$ です。$E^+=\mathbb Q(\sqrt7)$ となることは、$i\sqrt{-7}=-\sqrt7$ が共役で固定され、固定体の次数が2であることから分かります。$K$ を固定する二つの埋め込みは $i\mapsto i,-i$ です。

$K$ を固定する埋め込みの集合を $\Phi$ とします。

[数体のノルム](../../ANF/ANF2/index.md#def-anf2-field-norm)と同様、相対ノルム $N_{E/K}(y)$ は $K$ 線形写像 $z\mapsto yz$ の行列式と定義します（$y\in E$）。

$r=[E:K]=\varphi(q)$ と置き、$K$ 上の基底 $1,\zeta_q,\ldots,\zeta_q^{r-1}$ を使います。乗法の行列を $M$ とします。

$\Phi=\{\sigma_1,\ldots,\sigma_r\}$ に対する評価行列を

$$
P_{ij}=\sigma_i(\zeta_q)^{j-1},
\qquad 1\le i,j\le r
$$

とします。$P$ が係数ベクトルに作用すると各埋め込みでの値を並べたベクトルになります。

$\sigma_i(\zeta_q)$ は相異なるため、次数 $r-1$ 以下の多項式がこれら $r$ 個の点で零なら零多項式です。従って $P$ は可逆です。

各埋め込みは積を保つので、任意の $z\in E$ に対し $\sigma_i(yz)=\sigma_i(y)\sigma_i(z)$ です。基底の各元にこれを適用して

$$
PM=\operatorname{diag}(\sigma_1(y),\ldots,\sigma_r(y))P
$$

を得ます。[埋め込みによるノルム公式](../../ANF/ANF2/index.md#thm-anf2-embedding-formulas)の証明と同じ対角化がこの相対拡大でも成り立ち、行列式を取れば

$$
N_{E/K}(y)=\det M=\prod_{\sigma\in\Phi}\sigma(y)
$$

です。各埋め込みに別々の重みを付けた後、積や対数和として集約できることがこの構成の利点です。

## 6. 実際の補助体に課される合同条件

Ye Yu の [固定版 Part 1 §3.1](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Proof_EN.md) では正整数 $q_0$ と素数 $d$ に $18480\mid q_0,\ q_0\mid2(d+1),\ q_0\nmid d+1$ を課します。

$18480=16\cdot3\cdot5\cdot7\cdot11$ です。

$16\mid q_0$ なので $q_0=2m_0$ と書けます。$q_0\mid2(d+1)$ より $d+1=m_0 k$（$k$ は正整数）で、$q_0\nmid d+1$ より $k$ は奇数です。$k=2j+1$ と書けば

$$
d=m_0(2j+1)-1=j q_0+m_0-1,
$$

従って $d\equiv m_0-1\pmod{q_0}$ です。

特に $8\mid m_0$ なので $8\mid d+1$、$d\equiv7\pmod8$ となります。以下の $s$ は正整数、$\lfloor x\rfloor$ は $x$ 以下の最大の整数、$\log_3 s$ は底3の対数です。

<a id="prop-rhp6-auxiliary-modulus"></a>

<!-- formal-statement-start -->
> **命題（補助円分法の素数は分裂する）**
>
> 正整数 $q_0$、素数 $d$ が

$$
18480\mid q_0,\qquad q_0\mid2(d+1),\qquad q_0\nmid d+1
$$

> を満たすとする。整数 $s\ge1$ に対して

$$
T=3^{\lfloor\log_3 s\rfloor+5}2^s,\qquad q_1=q_0T
$$

> と置く。このとき $\gcd(q_1,d)=1$ である。
>
> $q_1$ を割る全素数は $K=\mathbb Q(\sqrt{-d})$ で完全分裂し、
>

$$
[K(\zeta_{q_1}):K]=\varphi(q_0)T .
$$
>
> 惰性または分岐する素数は13以上である。
<!-- formal-statement-end -->

### 証明の見取り図

法を拡大しても素因数は増えません。合同条件から法の各奇素因数で判別式が1となることを利用し、2は別に処理します。

<!-- proof-start -->
### 証明

$q_0\le2(d+1)$ より $d\ge9239>11$ です。$d\mid q_0$ なら $d\mid2(d+1)$ から $d\mid2$ となり矛盾します。$T$ の素因数は2,3のみで、どちらも $q_0$ を割ります。従って $q_1$ と $q_0$ の素因数集合は一致し、$d\nmid q_1$ です。

奇素数 $p\mid q_0$ なら $p\mid d+1$、従って $-d\equiv1\pmod p$ です。

[二次体での分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting)から完全分裂します。

2も $d\equiv7\pmod8$ と[二次文字による補助体の素数選択](#thm-rhp6-character-splitting)から完全分裂します。

2,3,5,7,11 が $q_0$ を割るため非分裂素数は13以上です。

$q_0=\prod_p p^{e_p}$、$T=\prod_p p^{t_p}$ と書き、$e_p,t_p$ は各素数の非負整数の指数とします。$t_p>0$ なら $e_p>0$ です。

法 $p^e$ の単数は全 $p^e$ 個から $p$ の倍数 $p^{e-1}$ 個を除いたものなので

$$
\varphi(p^e)=p^e(1-1/p)
$$

です。[φ 関数の積公式](../../NT/NT2/index.md#prop-nt2-totient-formula)で単数を数えると

$$
\varphi(q_1)=\prod_{p\mid q_0}p^{e_p+t_p}(1-1/p)
=T\varphi(q_0).
$$

[補助円分 CM数体の埋め込み](#thm-rhp6-cyclotomic-cm)を $q=q_1$ で適用して次数を得ます。
<!-- proof-end -->

この合同条件では、重みが非零となる素数冪は全て $q_1$ と互いに素です。よって次講ではその冪を $(\mathbb Z/q_1\mathbb Z)^\times$ の元として埋め込みのラベルへ作用させられます。ここまでで、非零重みを持つ素数の選択と、それを受け取る埋め込みの集合が準備できました。評価写像自体の構成、疎集合の存在、局所整除性は後続の課題です。

## 7. 演習

### Level A：分解と重み

<a id="ex-rhp6-a1"></a>

#### A1. 三つの分解型

$d=7$ とし、$p=2,3,7,11$ の分解型と剰余次数を求めよ。

- Level: A
- ID: RHP6-A1

<!-- solution-start -->
**詳細解答。** 法7の非零平方は $1^2=1,2^2=4,3^2=2$ の三つです。[二次文字による補助体の素数選択](#thm-rhp6-character-splitting)から、2と11（余り4）は分裂し二つの素イデアルの剰余次数は各1、3は非平方なので惰性で剰余次数2、7は文字値0で分岐し剰余次数1です。分岐指数は順に $1,1,2,1$ です。
<!-- solution-end -->

<a id="ex-rhp6-a2"></a>

#### A2. 剰余体の共役

$d=7,p=5$ とし、$u=\sqrt{-7}\bmod5$ とする。$u^5$ と $u^{25}$ を求めよ。

- Level: A
- ID: RHP6-A2

<!-- solution-start -->
**詳細解答。** 法5で $u^2=3$ は非平方（非零平方は1,4）なので $X^2-3$ は既約です。剰余体は $\mathbb F_5[u]$ の25元体で、$u^4=9=4$、$u^5=4u=-u$ です。従って $u^{25}=(u^5)^5=(-u)^5=-u^5=u$。二回の Frobenius が恒等となることを確認できました。
<!-- solution-end -->

<a id="ex-rhp6-a3"></a>

#### A3. 分岐項を含む和

$d=7,a=8,w(n)=1,g(n)=1$ として第4節の重み付き和を求めよ。

- Level: A
- ID: RHP6-A3

<!-- solution-start -->
**詳細解答。** 正の部分が非零なのは $n<8$。素数冪のうち2,4は分裂素数の冪なので零、3,5は惰性の一次冪、7は分岐の一次冪です。[惰性素数冪と分岐素数冪の重み付き恒等式](#thm-rhp6-weighted-inert-sum)から
$$
2(8/3-1)\log3+2(8/5-1)\log5+(8/7-1)\log7
=\tfrac{10}3\log3+\tfrac65\log5+\tfrac17\log7.
$$
<!-- solution-end -->

<a id="ex-rhp6-a4"></a>

#### A4. 円分体と固定体

$d=7,q=3$ の場合、$[E:K]$ と $E^+$ を求めよ。

- Level: A
- ID: RHP6-A4

<!-- solution-start -->
**詳細解答。** $\gcd(7,3)=1$ なので[補助円分 CM数体の埋め込み](#thm-rhp6-cyclotomic-cm)から $[E:K]=\varphi(3)=2$、$[E:\mathbb Q]=4$ です。

$\zeta_3=(-1+\sqrt{-3})/2$ なので $E=\mathbb Q(\sqrt{-7},\sqrt{-3})$。

積 $\sqrt{-7}\sqrt{-3}$ は $\pm\sqrt{21}$ で共役に固定されます。

$\sqrt{21}$ は有理数でないため $\mathbb Q(\sqrt{21})$ の次数は2であり、$E^+$ も次数2なので両者は一致します。
<!-- solution-end -->

### Level B：論証を再構成する

<a id="ex-rhp6-b1"></a>

#### B1. 剰余類を指定する

$d=7,a=40,w(n)=1,g(n)=\mathbf1_{n\equiv1\pmod4}$ とする。重み付き和を求めよ。

- Level: B
- ID: RHP6-B1

<!-- solution-start -->
**詳細解答。** [惰性素数冪と分岐素数冪の重み付き恒等式](#thm-rhp6-weighted-inert-sum)から惰性の奇数冪と7の冪だけを検討します。奇数 $p$ の奇数冪は法4で $p$ と同じ余りなので、$p\equiv1\pmod4$ が必要です。40未満のそのような素数は5,13,17,29,37です。法7の余りは順に5,6,3,1,2なので惰性は5,13,17のみです。最小の5でも三乗125は40以上。分岐素数7は一次冪で法4の余り3、二乗は49で範囲外です。従って
$$
2(40/5-1)\log5+2(40/13-1)\log13+2(40/17-1)\log17
=14\log5+\tfrac{54}{13}\log13+\tfrac{46}{17}\log17.
$$
<!-- solution-end -->

<a id="ex-rhp6-b2"></a>

#### B2. 互いに素な条件の必要性

$d=7,q=7$ とすると $[K(\zeta_7):K]=\varphi(7)$ が成り立たないことを示せ。

- Level: B
- ID: RHP6-B2

<!-- solution-start -->
**詳細解答。** [補助円分 CM数体の埋め込みの証明](#thm-rhp6-cyclotomic-cm)の Gauss 和の計算で $G^2=-7$、$G\in\mathbb Q(\zeta_7)$ を得ました。

従って $K\subset\mathbb Q(\zeta_7)$、$E=\mathbb Q(\zeta_7)$ です。

[円分多項式の既約性](../../../幾何系/SQC/SQC5/index.md#thm-sqc5-cyclotomic-irreducibility)より $[E:\mathbb Q]=6$。

[塔の次数公式](../../FLD/FLD1/index.md#thm-fld1-tower-law)で $[E:K]=6/2=3$ となり $\varphi(7)=6$ とは異なります。

第5節の証明では $\gcd(q,d)=1$ から $\varphi(dq)=\varphi(d)\varphi(q)$ を使いましたが、ここでは $\varphi(49)=42\ne36$ です。

埋め込みのラベルを全単数群から選ぶ論証はその箇所で壊れます。
<!-- solution-end -->

<a id="ex-rhp6-b3"></a>

#### B3. 補助法の拡大

$q_0=18480$、$s=1$ とし、$T,q_1,\varphi(q_0),\varphi(q_1)$ を求めよ。$d$ が第6節の条件を満たすと仮定して、$q_1$ の素因数が全て分裂する理由を述べよ。

- Level: B
- ID: RHP6-B3

<!-- solution-start -->
**詳細解答。** $\lfloor\log_3 1\rfloor=0$ なので $T=3^5\cdot2=486$、$q_1=18480\cdot486=8981280$ です。

$q_0=2^4\cdot3\cdot5\cdot7\cdot11$ から [φ 関数の積公式](../../NT/NT2/index.md#prop-nt2-totient-formula)と[補助円分法の素数は分裂する](#prop-rhp6-auxiliary-modulus)を用いて
$$
\varphi(q_0)=8\cdot2\cdot4\cdot6\cdot10=3840,\qquad
\varphi(q_1)=3840\cdot486=1866240.
$$
$q_1$ の素因数は2,3,5,7,11のみです。

奇素因数 $p$ では $p\mid d+1$ なので $-d\equiv1\pmod p$、また $8\mid d+1$ なので2でも判別式が法8で1になります。

[二次体での分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting)から全て完全分裂です。
<!-- solution-end -->

### Level C：重みと埋め込みの接続

<a id="ex-rhp6-c1"></a>

#### C1. 分岐項を含めた局所重みの合計

$d=7,q=4$ とする。$a=30$、$w(n)=1$（$n\equiv1\pmod4$）、$w(n)=2$（それ以外）と置き、$g=1$ の重み付き和を求めよ。さらに非零項の冪の法4でのラベルを求め、分岐素数を除外すると何が失われるか述べよ。

- Level: C
- ID: RHP6-C1

<!-- solution-start -->
**詳細解答。** 法7の非零平方は1,2,4です。30未満の素数2,3,5,7,11,13,17,19,23,29を判定すると惰性は3,5,13,17,19、分岐は7、他は分裂です（余りは順に2,3,5,0,4,6,3,5,2,1）。

[惰性素数冪と分岐素数冪の重み付き恒等式](#thm-rhp6-weighted-inert-sum)より、惰性の冪は奇数指数だけを考えます。3の三乗27は法4で3なので $30/27<2$ となって消えます。5以上の三乗は30以上です。分岐素数7の二乗以上も30以上です。一次冪では法4で3の3,7,19に重み2、法4で1の5,13,17に重み1が対応します。19では $30/19<2$ で零です。従って残る非零項と係数は

| 冪 | 法4のラベル | 係数（$\log p$ を除く） |
| --- | --- | --- |
| 3 | 3 | 16 |
| 5 | 1 | 10 |
| 7 | 3 | $16/7$ |
| 13 | 1 | $34/13$ |
| 17 | 1 | $26/17$ |

例えば7は分岐なので係数は $30/7-2=16/7$ であり、2倍してはいけません。従って総和は
$$
16\log3+10\log5+\tfrac{16}7\log7+
\tfrac{34}{13}\log13+\tfrac{26}{17}\log17.
$$

[補助円分 CM数体の埋め込み](#thm-rhp6-cyclotomic-cm)から法4の単数1,3は $E/K$ の二つの自己同型（$i\mapsto i,-i$）に対応します。分岐素数を落とすと正の項 $(16/7)\log7$ が消え、元の和とは一致しません。局所の分岐評価を別に用意する必要がある理由です。
<!-- solution-end -->

## 8. 次講への橋

文字の差で選ばれた素数冪を、円分 CM数体の埋め込みのラベルへ結び付けました。次講ではこの埋め込みごとに重みを持つ算術的対象を組み立て、評価写像がどのような整除条件を担うべきかを調べます。

### 参考文献

- [Ye Yu, GRH Proof EN, 固定版 Part 1 §§2–3](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Proof_EN.md)
- [同 Part 2, Lean4との対応](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Lean4_Correspondence.md)

本講で示したのは素数分解、円分 CM数体、有限和の恒等式までです。局所的な theta 関数の係数評価や主不等式の成立はこの計算からはまだ得られません。
