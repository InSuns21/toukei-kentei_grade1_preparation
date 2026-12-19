# DIOG7 正準高さ：反復極限とAbel多様体

前講の[Weil高さ機械](../DIOG6/index.md#thm-diog6-height-machine)では、可逆層のテンソル積や引戻しが高さの加法や合成に対応しました。ただし等式には一様有界な誤差が残りました。点を写像で何度も動かすとき、この誤差を除いて正確な倍率を得られるでしょうか。

対数は前講までと同じく底2です。$O(1)$ は点によらず一様に有界な実数値関数を表し、高さの代表関数を取り替えるとこの項が変わります。楕円曲線のEC・BSD講義では自然対数を使用したので、最後に換算します。

## 1. 有界誤差を極限で消す

例えば射影直線上の $f([x:y])=[x^2:y^2]$ では、[射影高さ](../DIOG2/index.md#def-diog2-projective-height) $h$ は各素点の最大値を測るため $h(f(P))=2h(P)$ です。別の代表 $h'=h+3$ を使うと $h'(f(P))-2h'(P)=-3$ です。この定数は反復回数で割り引けば消えます。

一般に集合 $S$ の自己写像 $f$ と実数値関数 $h$ を考えます。$f^n$ は $n$ 回の合成で $f^0$ は恒等写像です。$q>1$ は期待する高さの倍率です。次の極限で、有界誤差を含む高さから正確な倍率を持つ関数を選びます。

<a id="def-diog7-iterate-height"></a>

<!-- formal-statement-start -->
> **定義（反復極限による高さ）**
>
> 集合 $S$、自己写像 $f:S\to S$、実数 $q>1$、関数 $h:S\to\mathbb R$ に対し、有限な極限が存在するとき
>
$$
H_f(P)=\lim_{n\to\infty}q^{-n}h(f^n(P))
$$
> と定める。ここで $P\in S$ であり、$n$ は非負整数を動く。記号 $H_f$ では固定した $q,h$ を省略している。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog7-iterate-height -->
**定義の確認**：上の射影直線で $P=[3:2]$ とします。$f^n(P)=[3^{2^n}:2^{2^n}]$ は互いに素な整数座標なので、[原始整数座標による射影高さ](../DIOG2/index.md#thm-diog2-rational-height)は $2^n\log_2 3$ です。$h'=h+3$ なら $2^{-n}h'(f^n(P))=\log_2 3+3\cdot2^{-n}$ となり、極限は有限で $\log_2 3$ です。
<!-- definition-example-end -->

誤差を各段階で直接推定できれば、極限の存在だけでなく有限回の計算の誤差も評価できます。

<a id="thm-diog7-iterate-limit"></a>

<!-- formal-statement-start -->
> **定理（反復高さの存在・一意性）**
>
> 集合 $S$、自己写像 $f$、実数 $q>1$、関数 $h:S\to\mathbb R$ を取る。ある $C\ge0$ がすべての $P\in S$ について
>
$$
|h(f(P))-qh(P)|\le C
$$
> を満たすとする。このとき反復極限による高さ $H_f$ は全点で存在し、
>
$$
H_f(f(P))=qH_f(P)
$$
$$
|H_f(P)-q^{-n}h(f^n(P))|
\le \frac{C}{(q-1)q^n}\quad(n\ge0)
$$
> を満たす。また $h$ と一様有界な差を持ち、倍率の等式を満たす関数は $H_f$ に限る。
<!-- formal-statement-end -->

### 証明の見取り図

隣接項の差を等比級数で抑えます。一意性は二つの候補の差が反復によって拡大するのに、全点で有界であることから従います。

<!-- proof-start -->
### 証明

$a_n(P)=q^{-n}h(f^n(P))$ と置きます。仮定を $f^n(P)$ に適用すると
$$
|a_{n+1}(P)-a_n(P)|
=q^{-n-1}|h(f^{n+1}(P))-qh(f^n(P))|
\le Cq^{-n-1}.
$$
$m>n$ に対して差を望遠和に直せば
$$
|a_m(P)-a_n(P)|
\le \sum_{j=n}^{m-1}Cq^{-j-1}
\le \frac{Cq^{-n}}{q-1}.
$$
右辺は $n\to\infty$ で0になり、[実数の完備性](../../../基礎科目/RA/RA1/index.md#thm-ra1-real-completeness)から極限が存在します。$m\to\infty$ とすれば主張の誤差評価です。$n=0$ では $|H_f-h|\le C/(q-1)$ となります。

倍率は添字を一つずらして
$$
H_f(f(P))=q\lim_{n\to\infty}q^{-n-1}h(f^{n+1}(P))
=qH_f(P)
$$
です。別の関数 $G$ が倍率を満たし $|G-h|\le D$ なら、倍率を $n$ 回適用して
$$
|G(P)-a_n(P)|=q^{-n}|G(f^n(P))-h(f^n(P))|
\le Dq^{-n}.
$$
右辺が0に収束するので $G(P)=H_f(P)$ です。
<!-- proof-end -->

$q=1$ にすると、例えば $S=\mathbb Z_{\ge0}$、$f(k)=k+1$、$h(k)=k$ では一回の誤差が1でも反復極限は発散します。倍率が1より大きいことが割引の核心です。

## 2. 幾何学から倍率を得る

数体 $K$ 上の既約射影多様体 $X$、自己射 $f:X\to X$、可逆層 $L$ を取ります。自己射とはここでは $K$ 上で定義された $X$ から $X$ への射です。$f^*L$ は $f$ による引戻し、$L^{\otimes q}$ は $L$ の $q$ 個のテンソル積、$\simeq$ は可逆層としての同型を表します。高さ $h_L$ は [Weil高さ機械](../DIOG6/index.md#thm-diog6-height-machine) が $L$ に対応させる有界差同値類の実数値代表で、定義域は $X(\overline K)$（代数閉包 $\overline K$ 上の点全体）です。ある整数 $q>1$ について引戻しが $L^{\otimes q}$ と同型であるとします。この条件により、写像の反復が高さの増加と結び付きます。$L$ が豊富（ample）なら、ある正のテンソル冪が射影埋込みを与えるので、高さは点の有限性も制御します。

<a id="thm-diog7-polarized-height"></a>

<!-- formal-statement-start -->
> **定理（引戻しによる正確な高さ倍率）**
>
> 数体 $K$ 上の既約射影多様体 $X$、$K$ 上の自己射 $f:X\to X$、可逆層 $L$、整数 $q>1$ が
>
$$
f^*L\simeq L^{\otimes q}
$$
> を満たすとする。$L$ のWeil高さの任意の代表 $h_L$ に反復極限を適用すると、代表によらない関数 $H_L:X(\overline K)\to\mathbb R$ が得られ、
>
$$
H_L=h_L+O(1),\qquad H_L\circ f=qH_L
$$
> となる。さらに $L$ が豊富なら $H_L\ge0$ であり、$H_L(P)=0$ と反復軌道が有限であることは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

高さ機械で一回分の誤差を抑え、反復高さの定理を適用します。豊富性を使う段階では、全軌道の定義体が固定されることが重要です。

<!-- proof-start -->
### 証明

[Weil高さ機械](../DIOG6/index.md#thm-diog6-height-machine)の関手性より $h_L(f(P))=h_{f^*L}(P)+O(1)$、加法性を $q$ 個の因子に適用して $h_{L^{\otimes q}}=qh_L+O(1)$ です。同型条件を代入し、二つの一様有界な誤差を足すと $|h_L\circ f-qh_L|\le C$ となります。

[反復高さの存在・一意性](#thm-diog7-iterate-limit)を $S=X(\overline K)$ に適用します。別代表 $h_L'$ との差が $D$ 以下なら、反復列の差は $Dq^{-n}$ 以下なので極限は一致します。

豊富性の仮定下では [豊富な可逆層の高さの有限性の証明](../DIOG6/index.md#thm-diog6-ample-northcott)で得た下界 $h_L\ge -B$ が使えます。したがって
$$
H_L(P)=\lim_{n\to\infty}q^{-n}h_L(f^n(P))\ge0.
$$
軌道が有限ならその上で $h_L$ は有界だから極限は0です。逆に $H_L(P)=0$ なら倍率から $H_L(f^n(P))=0$。一様有界差から全軌道で $h_L\le C/(q-1)$ です。

$P$ を定義する有限拡大 $F/K$ を固定します。$f$ は $K$ 上で定義されているため $f^n(P)\in X(F)$ であり、各点の次数は $[F:K]$ 以下です。[豊富な可逆層の高さの有限性](../DIOG6/index.md#thm-diog6-ample-northcott)にこの次数上限と高さ上限を代入すれば軌道は有限になります。
<!-- proof-end -->

例えば $X=\mathbb P^1$、$L=\mathcal O(1)$、$f([x:y])=[x^d:y^d]$（整数 $d\ge2$）では、二つの次数 $d$ の同次式に射影点としての共通零点がないので、[射影多様体の射の定義](../../AG/AG2-03/index.md#def-ag2-03-projective-morphism) により全点で射が定義されます。座標切断の引戻しは $x^d,y^d$ で、その遷移比は元の比の $d$ 乗です。従って $f^*L\simeq\mathcal O(d)$ であり、正確な高さは元の射影高さです。$[1:1]$ は固定点で高さ0、$[2:1]$ は高さ1で反復ごとに $d$ 倍されます。

## 3. 群の倍加から二次形式へ

楕円曲線では [EC5の正規高さ](../../EC/EC5/index.md#def-ec5-canonical-height) が $x$ 座標の高さを使った倍加極限として導入されました。高次元でも点の和を持つ射影多様体に同じ構成を適用できます。

Abel多様体とは、幾何学的に連結な滑らかな射影多様体で、点の加法・逆元が代数的な射となり、可換群をなすものです。滑らかとは各点で特異点がないことです。$[m]P$ は $P$ の整数 $m$ 倍（負なら逆元を使う）で、原点を $O$ とします。楕円曲線は一次元の例です。積 $E\times E$ では加法は $(P,Q)+(R,S)=(P+R,Q+S)$ です。

逆元写像 $[-1]$ による引戻しが元の可逆層と同型であるとき、その可逆層を対称と呼びます。対称な可逆層については次の二つの幾何学的同型を使います。これは Abel 多様体の線束に関する立方体定理の帰結（Hindry–Silverman, *Diophantine Geometry*, Part A の高さ理論）で、ここでは外部定理として用います。

数体上の Abel 多様体 $A$ と対称な可逆層 $L$ に対し、$[m]^*L\simeq L^{\otimes m^2}$ が任意の整数 $m$ で成立します。また $s(P,Q)=P+Q$、$d(P,Q)=P-Q$、$p_i$ を第 $i$ 成分への射影とすると
$$
s^*L\otimes d^*L\simeq
p_1^*(L^{\otimes2})\otimes p_2^*(L^{\otimes2}).
$$
この同型は群構造に固有の入力です。任意の射影多様体の線束にこの式を適用できるわけではありません。以下ではこの入力から高さの二次性を証明します。

<a id="thm-diog7-abel-quadratic"></a>

<!-- formal-statement-start -->
> **定理（対称可逆層の高さの二次性）**
>
> 数体 $K$ 上の Abel 多様体 $A$ と対称な可逆層 $L$ を取る。$h_L$ をWeil高さとし、
>
$$
H_L(P)=\lim_{n\to\infty}4^{-n}h_L([2^n]P)
$$
> とする。この極限は存在し、任意の整数 $m$ と任意の代数的点 $P,Q$ に対して
>
$$
H_L([m]P)=m^2 H_L(P),
$$
$$
H_L(P+Q)+H_L(P-Q)=2H_L(P)+2H_L(Q).
$$
> $L$ が豊富なら $H_L(P)\ge0$ で、零となる点は有限位数の点に限り、その逆も成立する。
<!-- formal-statement-end -->

### 証明の見取り図

倍加写像と対称層の引戻しの同型から倍率4を得ます。和差の同型は積多様体上の高さの有界誤差等式を与えるので、二点を同時に倍加すれば誤差が消えます。

<!-- proof-start -->
### 証明

$m=2$ の引戻し同型に[引戻しによる正確な高さ倍率](#thm-diog7-polarized-height)を適用し、$q=4$ とします。

一般の整数 $m$ について同じ引戻し同型と [Weil高さ機械](../DIOG6/index.md#thm-diog6-height-machine) から
$$
h_L([m]R)=m^2h_L(R)+e_m(R),\qquad |e_m(R)|\le C_m
$$
を得ます（$m=0$ のときも左辺は定数です）。$R=[2^n]P$ と置き、群の倍数写像が可換であることを使うと
$$
4^{-n}h_L([2^n][m]P)=
m^2 4^{-n}h_L([2^n]P)+4^{-n}e_m([2^n]P).
$$
最後の項は0に収束します。従って倍率は $m^2$ です。

積 $A\times A$ は射影多様体です。和差の同型に高さ機械の加法性と関手性を適用すれば、定数 $D$ が存在して
$$
|h_L(R+S)+h_L(R-S)-2h_L(R)-2h_L(S)|\le D.
$$
$R=[2^n]P,\ S=[2^n]Q$ として全体を $4^n$ で割ります。群の可換性から $R\pm S=[2^n](P\pm Q)$ で、各高さ項は定義の極限へ収束します。誤差は $D4^{-n}\to0$ なので和差の等式を得ます。

$L$ が豊富なら先の定理で非負性と有限軌道判定を得ています。有限位数の点は倍加軌道が有限です。逆に有限軌道なら異なる非負整数 $a<b$ が存在して $[2^a]P=[2^b]P$。差を取ると
$$
[2^a(2^{b-a}-1)]P=O.
$$
括弧内は正整数なので $P$ は有限位数です。
<!-- proof-end -->

<a id="ref-diog7-height-pairing"></a>

二次性があれば二点間の高さの相互作用は
$$
B_L(P,Q)=\frac{H_L(P+Q)-H_L(P-Q)}4
$$
で測れます。[BSD2の高さペアリングの双線形性](../../BSD/BSD2/index.md#thm-bsd2-height-pairing)と同じ代数的操作を一般の群にも適用できます。実際、定義を展開し、和差等式をそれぞれ $(P+Q,R)$ と $(P-Q,R)$ に適用します。
$$
\begin{aligned}
&4\{B_L(P+R,Q)+B_L(P-R,Q)\}\\
&=H_L(P+Q+R)+H_L(P+Q-R)\\
&\quad-H_L(P-Q+R)-H_L(P-Q-R)\\
&=2H_L(P+Q)-2H_L(P-Q)\\
&=8B_L(P,Q).
\end{aligned}
$$
両辺を4で割ります。[対称可逆層の高さの二次性](#thm-diog7-abel-quadratic) に $m=-1$ を代入すると $H_L(-U)=H_L(U)$ です。従って定義から $B_L(-U,Q)=-B_L(U,Q)$ です。最初の等式で $P$ と $R$ を交換し、$R-P=-(P-R)$ を使えば
$$
B_L(P+R,Q)-B_L(P-R,Q)=2B_L(R,Q).
$$
二式を足して第一変数の加法性を得ます。対称性は $H_L(-U)=H_L(U)$ から従うので第二変数も加法的です。

<a id="ref-diog7-ec-convention"></a>

## 4. 楕円曲線との規約の対応

非特異な整数係数の短Weierstrass方程式の楕円曲線 $E/\mathbb Q$ に戻ります。座標射 $x:E\to\mathbb P^1$ の原点での極を調べます。射影方程式は
$$
Y^2Z=X^3+aXZ^2+bZ^3.
$$
原点 $O=[0:1:0]$ を含むチャートで $u=X/Y,\ v=Z/Y$ と置くと
$$
v=u^3+auv^2+bv^3.
$$
原点では $(u,v)=(0,0)$ です。曲線を定める多項式を $F(u,v)=v-u^3-auv^2-bv^3$ と書くと、$u$ を固定した偏微分は

$$
\frac{\partial F}{\partial v}=1-2auv-3bv^2
$$

であり、原点では1です。実際に局所環で式を
$$
v(1-auv-bv^2)=u^3
$$
と直すと、括弧は原点で1となる可逆な局所関数です。従って $v$ は $u^3$ と可逆元の積で、原点の極大イデアル $(u,v)$ は $(u)$ に等しくなります。[滑らかな曲線の局所パラメータ](../../AG/AG2-07/index.md#lem-ag2-07-local-parameter) により $u$ は位数1の局所パラメータです。[有理関数の位数](../../AG/AG2-07/index.md#def-ag2-07-order-principal) を使うと

$$
\operatorname{ord}_O(v)=3,\qquad
\operatorname{ord}_O(u/v)=1-3=-2.
$$

アフィン部分に他の極はありません。射影直線の無限遠点の局所方程式は $1/x$ なので、その引戻しの零点因子は $2(O)$ です。[因子に付随する可逆層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle) の対応から
$$
L=x^*\mathcal O(1)\simeq\mathcal O(2(O)).
$$
[逆元の公式](../../EC/EC2/index.md#def-ec2-inverse)から逆元は $x$ を変えないので、この可逆層は対称です。

[EC5の正規高さ](../../EC/EC5/index.md#def-ec5-canonical-height)を自然対数規約で $\widehat h_{\rm EC}$ と書くと、
$$
H_L(P)=\frac{2\widehat h_{\rm EC}(P)}{\ln 2}.
$$
理由は高さ機械の関手性で $h_L$ を底2の $x$ 座標高さとして選べることと、EC5が極限に係数 $1/2$ を掛けていることです。[BSD3の局所高さの大域和](../../BSD/BSD3/index.md#thm-bsd3-global-sum)は有限有理点について自然対数規約で $2\widehat h_{\rm EC}$ を与えるので、その和を $\ln2$ で割れば上の $H_L$ と一致します。

例えば $E:y^2=x^3-x$ の $T=(0,0)$ は逆元が自分自身なので $[2]T=O$ です。$x(T)=[0:1]$、$x(O)=[1:0]$ の高さはともに0です。倍加極限も0であり、有限位数判定と一致します。一般に豊富な対称可逆層の正確な高さは有理点群の降下に利用できますが、有限生成性を得るには剰余類の有限性などの別の算術的入力が必要です。

## 演習

<a id="ex-diog7-a01"></a>

### DIOG7-A01

- Level: A

$q=3,C=6$ のとき反復高さの第2近似の誤差上限を求めてください。

<!-- solution-start -->
**詳細解答**

[反復高さの存在・一意性](#thm-diog7-iterate-limit)で $n=2$ とすると $6/((3-1)3^2)=1/3$ です。
<!-- solution-end -->

<a id="ex-diog7-a02"></a>

### DIOG7-A02

- Level: A

$S=\mathbb Z_{\ge0}$、$f(k)=2k$、$h(k)=k+5$、$q=2$ の反復極限と一回の誤差を求めてください。

<!-- solution-start -->
**詳細解答**

$h(2k)-2h(k)=2k+5-2k-10=-5$ なので $C=5$ とできます。$f^n(k)=2^nk$ より $2^{-n}h(f^n(k))=k+5\cdot2^{-n}\to k$ です。
<!-- solution-end -->

<a id="ex-diog7-a03"></a>

### DIOG7-A03

- Level: A

底2の $H_L(P)=3$ が得られたとき、EC5規約の正規高さとBSD規約の高さを求めてください。

<!-- solution-start -->
**詳細解答**

[本文の規約換算](#ref-diog7-ec-convention) の式 $H_L=2\widehat h_{\rm EC}/\ln2$ より $\widehat h_{\rm EC}=(3/2)\ln2$、BSD規約の $2\widehat h_{\rm EC}$ は $3\ln2$ です。
<!-- solution-end -->

<a id="ex-diog7-a04"></a>

### DIOG7-A04

- Level: A

対称可逆層の高さが $H_L(P)=2$ のとき $H_L([-3]P)$ と $H_L(O)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[対称可逆層の高さの二次性](#thm-diog7-abel-quadratic)に $m=-3,0$ を代入して、それぞれ $9\cdot2=18$ と $0^2\cdot2=0$ です。
<!-- solution-end -->

<a id="ex-diog7-b01"></a>

### DIOG7-B01

- Level: B

高さ代表 $h'$ が $|h-h'|\le7$ を満たし、$q=4$ とします。反復列の差を評価し、極限が一致することを示してください。

<!-- solution-start -->
**詳細解答**

反復点 $f^n(P)$ にも有界差の仮定が適用できるので
$$
|4^{-n}h(f^n(P))-4^{-n}h'(f^n(P))|\le7\cdot4^{-n}.
$$
右辺は0に収束するため、一方の極限が存在すれば他方も同じ値に収束します。
<!-- solution-end -->

<a id="ex-diog7-b02"></a>

### DIOG7-B02

- Level: B

$H_L(P)=4,H_L(Q)=1,H_L(P+Q)=7$ とします。$H_L(P-Q)$、$B_L(P,Q)$、$H_L(2P+Q)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[対称可逆層の高さの二次性](#thm-diog7-abel-quadratic)から $H_L(P-Q)=8+2-7=3$。従って $B_L(P,Q)=(7-3)/4=1$ です。和差等式から $H_L(U+V)=H_L(U)+H_L(V)+2B_L(U,V)$ なので $U=2P,V=Q$ を代入します。[高さペアリングの加法性](#ref-diog7-height-pairing) から $B_L(2P,Q)=B_L(P,Q)+B_L(P,Q)=2$、[対称可逆層の高さの二次性](#thm-diog7-abel-quadratic)から $H_L(2P)=16$。よって $H_L(2P+Q)=16+1+4=21$ です。
<!-- solution-end -->

<a id="ex-diog7-b03"></a>

### DIOG7-B03

- Level: B

豊富性を仮定しない場合の零高さ判定の反例として $X=\mathbb P^1$、自明な可逆層 $L$、$f([x:y])=[x^2:y^2]$、$P=[2:1]$ を調べてください。

<!-- solution-start -->
**詳細解答**

自明層の引戻しと任意のテンソル冪は自明なので $q=2$ の同型条件は成立します。高さの代表0を選べば反復極限も0です。しかし軌道は $[2^{2^n}:1]$ で、第一座標が狭義増加するため無限です。豊富性がないと高さ上限から有限性を得る段階が壊れます。
<!-- solution-end -->

<a id="ex-diog7-c01"></a>

### DIOG7-C01

- Level: C

第2節と同じ数体 $K$ 上の既約射影多様体 $X$ と可逆層 $L$ を取り、$K$ 上の自己射 $f,g$ が可換で、$f^*L\simeq L^{\otimes q}$（整数 $q>1$）、$g^*L\simeq L^{\otimes r}$（整数 $r>1$）とします。$H_L$ を $f$ による反復極限で作ったとき $H_L(g(P))=rH_L(P)$ を示し、$g$ の反復極限も一致することを証明してください。

<!-- solution-start -->
**詳細解答**

[Weil高さ機械](../DIOG6/index.md#thm-diog6-height-machine)から $h_L(g(R))=rh_L(R)+e(R)$、$|e(R)|\le D$ です。$R=f^n(P)$ を代入し可換性 $g(f^n(P))=f^n(g(P))$ を使うと
$$
q^{-n}h_L(f^n(g(P)))=
rq^{-n}h_L(f^n(P))+q^{-n}e(f^n(P)).
$$
最後の項の絶対値は $Dq^{-n}$ 以下なので極限で消え、$H_L\circ g=rH_L$ です。また $H_L=h_L+O(1)$ は $f$ に対する [引戻しによる正確な高さ倍率](#thm-diog7-polarized-height) で得ています。[反復高さの存在・一意性](#thm-diog7-iterate-limit)を今度は $g,r,h_L$ に適用すれば、これら二条件を満たす関数は $g$ の極限に限ります。従って二つの極限は一致します。
<!-- solution-end -->
