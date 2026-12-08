# BSD2 正準高さの二次性・双線形化・高さ行列（EC5–6との差分）

## 1. 倍加だけでは測れない方向の関係

[EC5の正規高さ](../../EC/EC5/index.md#def-ec5-canonical-height)（正準高さともいいます）では、非特異な整数係数短Weierstrass曲線

$$
E:y^2=x^3+Ax+B,\qquad 4A^3+27B^2\ne0
$$

上の有理点に対して、$h_x(P)=\log\max(|a|,|b|)$（$x(P)=[a:b]$ は互いに素な整数の射影座標、$x(O)=[1:0]$）を用いました。$O$ は群の単位元（無限遠点）です。

点の整数倍 $nP$ はEC5の $[n]P$ と同じ記法で、$h_x$ は[有理数の対数的高さ](../../EC/EC5/index.md#def-ec5-rational-height)です。この章で大文字の $H$ は点の正規高さの2倍を表し、EC5の有理数の対数を取る前の高さとは区別します。

[正規高さの存在とtorsion判定](../../EC/EC5/index.md#thm-ec5-canonical-height)により、BSD1と同じ規格化で

$$
H(P)=2\widehat h(P)=\lim_{n\to\infty}4^{-n}h_x(2^nP),
\qquad |H(P)-h_x(P)|\le C_E/3
$$

が成立します。ここで $C_E$ は曲線だけに依存する倍加高さ評価の定数です。

さらに $H(2P)=4H(P)$ と $H(P)\ge0$ が成立します。$H(P)=0$ であることと $P$ が有限位数であることは同値です。逆元の $x$ 座標は同じなので $H(-P)=H(P)$ です。

任意の有理数体上の楕円曲線は、[短Weierstrass形への変換](../../EC/EC1/index.md#thm-ec1-short-form)と分母払いでこの整数係数の形に移せます。有理係数 $A,B$ に対して共通分母の倍数 $m\ne0$ を取り、

$$
x'=m^2x,\qquad y'=m^3y
$$

とします。もとの方程式に代入すると

$$
(y')^2=(x')^3+(m^4A)x'+m^6B
$$

となり、係数は整数です。

[許容座標変換](../../EC/EC1/index.md#prop-ec1-admissible-change)では、一般に $x$ 座標は有理数 $u,r$（$u\ne0$）を用いて

$$
x'=u^2x+r
$$

と変わります。射影座標では

$$
\begin{pmatrix}a'\\b'\end{pmatrix}
=
\begin{pmatrix}u^2&r\\0&1\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}
$$

という変換に対応します（比例と約分を許す）。行列式は $u^2\ne0$ なので逆変換も存在します。分母を払った整数行列で既約座標を変換すると最大絶対値は固定定数倍以下になり、約分はそれを増やしません。逆行列にも同じ議論を使えば二つの対数的高さの差は一様有界です。倍加と同型は可換なので、この差を $4^n$ で割って極限を取ると $H$ は変わりません。

[BSDのレギュレータ](../BSD1/index.md#def-bsd1-regulator)は複数の生成点の相互関係を測る量でした。倍加の式だけでは $H(P+Q)$ と $H(P-Q)$ の関係はまだ分かりません。まず二点を同時に扱う高さ評価を作り、極限で誤差を消します。

## 2. 二点の和と差を同時に測る

$a,b,c,d$ を整数とし、$x(P)=[a:b]$、$x(Q)=[c:d]$ はそれぞれ既約とします。二つの射影点 $[e:f],[g:h]$ を重複度込みの根として記録する同次二次式を考えます。$X,Z$ は根を記録するための同次変数です。式は

$$
(fX-eZ)(hX-gZ)=fhX^2-(eh+fg)XZ+egZ^2.
$$

この方法なら無限遠点も $Z=0$ という根として扱えます。係数三つの最大絶対値を測れば、二点の高さの和に近い値を得られます。

<a id="lem-bsd2-pair-height"></a>

<!-- formal-statement-start -->
> **補題（二点の高さの比較）**
> 互いに素な整数座標を持つ二つの射影点 $[e:f],[g:h]$ に対し、二次式

$$
(fX-eZ)(hX-gZ)
$$

> の係数は原始的（全係数の最大公約数が1）である。その係数の最大絶対値を $M$、各座標対の最大絶対値を $M_1,M_2$ とすると、点によらない定数 $c>0$ が存在して

$$
cM_1M_2\le M\le2M_1M_2.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

任意の素数 $p$ で二つの一次式はそれぞれ非零多項式に還元されます。体上の多項式環は整域なので積も非零、従って全係数を同時に割る素数はありません。

各係数の絶対値は $2M_1M_2$ 以下です。逆に各座標対をその最大絶対値で割ると、最大絶対値1の実二次元ベクトルの対になります。この集合はコンパクトであり、積の係数の最大絶対値は連続かつ正（非零一次式の積）です。最小値を $c>0$ とし、元の大きさに戻すと下界が得られます。
<!-- proof-end -->

例えば $[2:3],[1:0]$ なら積は $-3XZ+2Z^2$ で原始的です。$M=3,M_1=3,M_2=1$ なので対数はちょうど二点の高さの和になります。

<a id="lem-bsd2-addition-height"></a>

<!-- formal-statement-start -->
> **補題（和差の高さの一様評価）**
> 非特異な整数係数短Weierstrass曲線 $E/\mathbb Q$ 上の全ての有理点 $P,Q$ に対し、曲線だけに依存する定数 $K_E$ が存在して

$$
|h_x(P+Q)+h_x(P-Q)-2h_x(P)-2h_x(Q)|\le K_E.
$$
<!-- formal-statement-end -->

### 証明の見取り図

[二点の高さの比較](#lem-bsd2-pair-height)を適用するため、和と差の $x$ 座標を二次式の二根としてまとめ、元の二つの座標対についてそれぞれ同次な式を得ます。実数上で大きさを比較するだけでなく、整数係数の約分で失う因子も一様に抑えることが核心です。

<!-- proof-start -->
### 証明

まず $x(P)=u,x(Q)=v$ が有限かつ異なる場合を考えます。次の対称式と一変数多項式を置きます。

$$
s=u+v,\quad t=uv,\quad D_0=(u-v)^2=s^2-4t,
$$

$$
F(z)=z^3+Az+B.
$$

ここで $D_0\ne0$ です。[割線・接線加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition)から、$y(P)=y_1,y(Q)=y_2$ とすると、割線の傾きは

$$
\frac{y_1\mp y_2}{u-v}
$$

です。その二乗から $u+v$ を引き、$y_1^2=F(u),y_2^2=F(v)$ を代入すると

$$
x(P\pm Q)=\frac{F(u)+F(v)\mp 2y_1y_2}{D_0}-s.
$$

$F(u)+F(v)=s^3-3st+As+2B$ なので分子の共通部分は

$$
F(u)+F(v)-sD_0=s(t+A)+2B=:L.
$$

従って二根の和は $2L/D_0$、積は $(L^2-4F(u)F(v))/D_0^2$ です。積を求めるため

$$
F(u)F(v)=t^3+At(s^2-2t)+B(s^3-3st)
+A^2t+ABs+B^2
$$

と展開します。$L^2=s^2(t+A)^2+4Bs(t+A)+4B^2$ から引くと

$$
\begin{aligned}
L^2-4F(u)F(v)
&=s^2(t-A)^2-4t(t-A)^2\\
&\quad-4Bs^3+16Bst\\
&=(s^2-4t)((t-A)^2-4Bs).
\end{aligned}
$$

従って二根を持つ二次式を分母 $D_0$ で払うと

$$
D_0X^2-2LXZ+((t-A)^2-4Bs)Z^2
$$

となります。ここで $u=a/b,v=c/d$ を代入し、全係数を $b^2d^2$ 倍して整数の同次式 $DX^2-SXZ+NZ^2$ にすると、

$$
\begin{aligned}
D&=(ad-bc)^2,\\
S&=2(ad+bc)(ac+Abd)+4Bb^2d^2,\\
N&=(ac-Abd)^2-4Bbd(ad+bc).
\end{aligned}
$$

いずれも座標対ごとに2次です。例外も確認します。

$P=O$ なら $a=1,b=0$ として

$$
(D,S,N)=(d^2,2cd,c^2).
$$

二次式は $(dX-cZ)^2$ なので、二根は共に $[c:d]$ です。$Q=O$ も対称性で従います。

有限で $x(P)=x(Q)=u$ なら、曲線の方程式から $Q=P$ または $Q=-P$ です。従って根は $x(2P)$ と無限遠点です。同じ座標対 $[a:b]=[c:d]$ を選べば

$$
D=0,\quad S=4b(a^3+Aab^2+Bb^3),\quad
N=a^4-2Aa^2b^2-8Bab^3+A^2b^4.
$$

これは[EC5の倍加式](../../EC/EC5/index.md#lem-ec5-height-doubling)の分母・分子です。$S=0$ のときも非特異性から $N\ne0$ で、二根とも無限遠点になります。

ここで $D,S,N$ が同時に零にならないことを、実数より広く標数0の射影座標で確かめます。$D=0$ なら二つの座標対は比例し、同じ射影点を表します。無限遠点なら $N\ne0$ です。

有限なら同次化の前の値は

$$
S=4F(u),\qquad N=(u^2-A)^2-8Bu
$$

です。$F(u)=0$ なら $B=-u^3-Au$ です。これを代入すると

$$
\begin{aligned}
N&=(u^2-A)^2+8u(u^3+Au)\\
&=9u^4+6Au^2+A^2=(3u^2+A)^2.
\end{aligned}
$$

ここで $F'(u)$ は多項式 $F(z)$ を変数 $z$ で微分して $z=u$ を代入した値です。

$$
F'(u)=3u^2+A.
$$

従って同時零なら $F(u)=F'(u)=0$ となり、[判別式判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion)に反します。

$U=\max(|a|,|b|),V=\max(|c|,|d|)$ と置き、両座標対を最大絶対値1に正規化します。上記の非消滅とコンパクト性から正定数 $c_1,c_2$ があって

$$
c_1U^2V^2\le\max(|D|,|S|,|N|)\le c_2U^2V^2.
$$

次は約分の制御です。$m=\gcd(D,S,N)>0$ とし、素数 $p$ と正整数 $k$ が $p^k\mid m$ を満たすとします。

$$
D=(ad-bc)^2\equiv0\pmod p
$$

なので体 $\mathbb Z/p\mathbb Z$ 上で $ad-bc=0$ です。両座標対は原始的なので法 $p$ でいずれも非零です。従って二つの非零列ベクトルの行列式が零であることから比例します。

片方の分母が0なら両方の分母が0、両分子は単元となります。このとき

$$
N\equiv a^2c^2\ne0\pmod p
$$

となり、仮定に反します。従って $b,d$ は共に法 $p^k$ で可逆です。

$\ell=\lceil k/2\rceil$ とすれば $(ad-bc)^2\equiv0\pmod{p^k}$ から $a/b\equiv c/d\pmod{p^\ell}$（分母の逆元を使用）です。

$z=a/b,\ w=c/d$ を法 $p^\ell$ で分母の逆元を使って読みます。$S,N$ を可逆な $b^2d^2$ で割ると

$$
\begin{aligned}
S/(b^2d^2)&=2(z+w)(zw+A)+4B,\\
N/(b^2d^2)&=(zw-A)^2-4B(z+w).
\end{aligned}
$$

両者は法 $p^\ell$ で零なので、$w\equiv z$ を代入すると

$$
4F(z)\equiv0,\qquad
(z^2-A)^2-8Bz\equiv0\pmod{p^\ell}.
$$

この二つの整数係数多項式には共通根がないことを先ほど確認しました。$\mathbb Q[z]$ のEuclidの互除法で Bézout 等式を作り、分母を払うと整数係数多項式 $U_0,V_0$ と非零整数 $R$ が存在して

$$
4U_0(z)F(z)+V_0(z)((z^2-A)^2-8Bz)=R.
$$

この等式も法 $p^\ell$ で評価でき、左辺が零なので $p^\ell\mid R$ です。$v_p(R)$ は非零整数 $R$ を割り切る $p$ の最大指数です。従って

$$
k\le 2\ell\le 2v_p(R).
$$

これはどの素数でも成立するので $m\mid R^2$ です。約分の損失は点に依存しません。

原始係数の最大絶対値は $\max(|D|,|S|,|N|)/m$ です。その対数は以上の上下界から $2\log U+2\log V$ と一様有界な差しかありません。一方、[二点の高さの比較](#lem-bsd2-pair-height)を $x(P+Q),x(P-Q)$ に適用すると、原始二次式の係数の最大絶対値の対数は $h_x(P+Q)+h_x(P-Q)$ と一様有界な差しかありません。二根は重複度込みで同じなので、二次式は有理数倍の違いしかありません。倍率を既約分数で書くと、その分母は原始整数式の全係数を割るため1です。逆方向も整数倍なので倍率は $\pm1$ です。二つの対数評価を足せば結論です。
<!-- proof-end -->

## 3. 極限が誤差を消す

有界な誤差は、点を何度倍加しても一定範囲に収まります。そこで両点を同時に倍加し、誤差を縮めます。

<a id="thm-bsd2-parallelogram"></a>

<!-- formal-statement-start -->
> **定理（正規高さの平行四辺形則と二次性）**
> 楕円曲線 $E/\mathbb Q$ 上の正規高さをBSD規約 $H=2\widehat h$ で測る。全ての $P,Q\in E(\mathbb Q)$ と整数 $n$ に対し

$$
H(P+Q)+H(P-Q)=2H(P)+2H(Q),\qquad
H(nP)=n^2H(P).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[和差の高さの一様評価](#lem-bsd2-addition-height)に $2^jP,2^jQ$ を代入します。[単位元・逆元・可換性](../../EC/EC2/index.md#prop-ec2-basic-laws)で得た可換性により、加える点の順序を入れ替えられます。[割線・接線加法の結合法則](../../EC/EC2/index.md#thm-ec2-associativity)を用いると、同じ和を繰り返す形に括弧をまとめられます。従って

$$
2^jP\pm 2^jQ=2^j(P\pm Q).
$$

式を $4^j$ で割ると誤差は $K_E4^{-j}$ 以下になります。四つの高さの項はそれぞれ[正規高さの定義](../../EC/EC5/index.md#def-ec5-canonical-height)から $H=2\widehat h$ に対応する極限に収束します。従って $j\to\infty$ で平行四辺形則が従います。

$Q=P$ の場合は $H(2P)=4H(P)$ です。一般に $(nP,P)$ を代入すれば

$$
H((n+1)P)=2H(nP)+2H(P)-H((n-1)P).
$$

$H(O)=0$、$H(1P)=H(P)$ を出発点として、$H(nP)=n^2H(P)$ と $H((n-1)P)=(n-1)^2H(P)$ を代入すると

$$
H((n+1)P)=(2n^2+2-(n-1)^2)H(P)=(n+1)^2H(P).
$$

帰納法で非負整数に成立し、$H(-P)=H(P)$ から負整数にも成立します。
<!-- proof-end -->

例えば $H(P)=h>0$ なら $H(3P)=9h$、$H(-2P)=4h$ です。$3P$ の有理座標を計算しなくても値の比率が分かります。

## 4. 高さの偏極：二点の相互関係

$H(P+Q)$ から個々の寄与を取り除くと交差項が残ります。この操作を偏極と呼び、[BSD1のレギュレータの定義](../BSD1/index.md#def-bsd1-regulator)に現れたペアリングを用います。以下では二点を引数に取る $B(P,Q)$ はこのペアリングを表し、短Weierstrass式の定数係数 $B$ とは区別します。ここでの双線形性はアーベル群の各引数について加法的かつ整数倍に対応すること（整数双線形性）です。実係数の双線形形式への拡張は次節で扱います。

<a id="thm-bsd2-height-pairing"></a>

<!-- formal-statement-start -->
> **定理（高さペアリングの双線形性）**
> 楕円曲線 $E/\mathbb Q$ の $H=2\widehat h$ に対して

$$
B(P,Q)=\frac{H(P+Q)-H(P)-H(Q)}2
$$

> と置くと、$B$ は対称で、各変数について加法的かつ整数倍と可換である。また $B(P,P)=H(P)$ であり、一方が有限位数点なら $B(P,Q)=0$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

対称性は群の可換性から従います。[平行四辺形則](#thm-bsd2-parallelogram)を使えば

$$
B(P,Q)=\frac{H(P+Q)-H(P-Q)}4.
$$

高さの偶性から $B(-P,Q)=-B(P,Q)$ です。同じ平行四辺形則を $(P+Q,R)$ と $(P-Q,R)$ に適用すると

$$
\begin{aligned}
H(P+Q+R)+H(P+Q-R)&=2H(P+Q)+2H(R),\\
H(P-Q+R)+H(P-Q-R)&=2H(P-Q)+2H(R).
\end{aligned}
$$

上の式から下の式を引いて4で割ります。左辺を $R$ の符号ごとに組み直すと

$$
\begin{aligned}
&\frac{H(P+R+Q)-H(P+R-Q)}4\\
&\quad+\frac{H(P-R+Q)-H(P-R-Q)}4\\
&=B(P+R,Q)+B(P-R,Q).
\end{aligned}
$$

右辺は $2B(P,Q)$ なので

$$
B(P+R,Q)+B(P-R,Q)=2B(P,Q).
$$

$P,R$ を入れ替えると奇性により

$$
B(P+R,Q)-B(P-R,Q)=2B(R,Q).
$$

両式を足して2で割れば $B(P+R,Q)=B(P,Q)+B(R,Q)$ です。対称性により第二変数も加法的です。加法を繰り返せば正整数倍、奇性で負整数倍、$B(O,Q)=0$ で零倍に対応します。

[二次性](#thm-bsd2-parallelogram)から

$$
B(P,P)=\tfrac12(H(2P)-2H(P))=H(P).
$$

有限位数点 $T$ について $mT=O$ となる正整数 $m$ を取ると、$mB(T,Q)=B(O,Q)=0$ です。値域は実数なので $B(T,Q)=0$ となります。
<!-- proof-end -->

具体的に、$H(P)=h>0$ とすれば

$$
B(2P,-3P)=\tfrac12(H(-P)-H(2P)-H(-3P))=-6h.
$$

これは整数双線形性による $2(-3)B(P,P)$ と一致します。$T$ が有限位数なら $H(P+T)=H(P)+2B(P,T)+H(T)=H(P)$ なので代表元に依存しません。

## 5. 自由部分を実数の方向へ広げる

[Mordell–Weil定理](../../EC/EC6/index.md#thm-ec6-general-mw)により $E(\mathbb Q)/E(\mathbb Q)_{\mathrm{tors}}$ は有限階数 $r$ の自由アーベル群です。ここで商を取る相手は[有限位数部分群](../../EC/EC5/index.md#def-ec5-rational-torsion)です。整数基底とは、この商の各元が一意に整数係数の和として表される基底です。その代表元を $P_1,\ldots,P_r$ とすれば、[高さペアリングの双線形性](#thm-bsd2-height-pairing)から任意の整数列 $n=(n_i)$ について

$$
H\left(\sum_i n_iP_i\right)
=\sum_{i,j}n_in_jB(P_i,P_j)=n^{\mathsf T}Gn,
\quad G=(B(P_i,P_j)).
$$

ここで $G_{ij}=B(P_i,P_j)$ は第 $i$ 行、第 $j$ 列の成分です。$n$ は長さ $r$ の列ベクトル、$\mathsf T$ は転置を表します。[有限位数点とのペアリングの消滅](#thm-bsd2-height-pairing)により、代表元を変えても $G$ は変わりません。

[BSD1の高さ行列の説明](../BSD1/index.md#def-bsd1-regulator)と同様に、この基底の座標を実数へ拡張すると、二つの実列ベクトル $v,w$ に対する実双線形形式を

$$
B_{\mathbb R}(v,w)=\sum_{i,j=1}^r v_iw_jG_{ij}=v^{\mathsf T}Gw
$$

と定められます。$G$ は $B(P_i,P_j)=B(P_j,P_i)$ により対称です。

この形式がすべての非零実ベクトル $v$ で $B_{\mathbb R}(v,v)>0$ となることが正定値性です。整数双線形性だけではなく、この実数係数での条件を示したいのです。整数点で正というだけでは十分ではありません。例えば $(x-\sqrt2y)^2$ は非零整数ベクトルで正でも、実数の方向 $(\sqrt2,1)$ で零になります。

<a id="thm-bsd2-height-positive"></a>

<!-- formal-statement-start -->
> **定理（高さ行列の正定値性）**
> 楕円曲線 $E/\mathbb Q$ の自由部分の整数基底を代表する点 $P_1,\ldots,P_r$ に対し、$H=2\widehat h$ をBSD規約の正規高さとし、

$$
B(P,Q)=\frac{H(P+Q)-H(P)-H(Q)}2,\qquad G=(B(P_i,P_j))
$$

> と置くと $G$ は実対称正定値である。すなわち

$$
v^{\mathsf T}Gv>0\qquad(v\in\mathbb R^r,\ v\ne0).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$r=0$ の場合は非零ベクトルがないので条件は空です。$r>0$ とします。[高さペアリングの双線形性](#thm-bsd2-height-pairing)と高さの非負性から、整数ベクトル $n$ で $n^{\mathsf T}Gn\ge0$ です。有理ベクトル $w=n/m$ についても $w^{\mathsf T}Gw=m^{-2}n^{\mathsf T}Gn\ge0$。有理ベクトルが実ベクトルに稠密で、二次式は連続なので実ベクトルでも非負です。

もし非零 $v$ で $v^{\mathsf T}Gv=0$ なら、任意の実ベクトル $w$ と実数 $t$ に対して

$$
0\le(v+tw)^{\mathsf T}G(v+tw)
=2t w^{\mathsf T}Gv+t^2w^{\mathsf T}Gw.
$$

一次項が非零なら十分小さい逆符号の $t$ で負になります。従って $w^{\mathsf T}Gv=0$ が全ての $w$ で成立し、標準基底を選べば $Gv=0$ です。

正整数 $k$ ごとに $kv$ の各成分を最も近い整数へ丸めて $n_k$ を作ります。誤差 $\epsilon_k=n_k-kv$ の各成分の絶対値は $1/2$ 以下です。$Gv=0$ と対称性から

$$
n_k^{\mathsf T}Gn_k=\epsilon_k^{\mathsf T}G\epsilon_k
\le \tfrac14\sum_{i,j}|G_{ij}|.
$$

$v\ne0$ なので少なくとも一成分の $n_k$ は絶対値が無限に大きくなり、相異なる整数ベクトルが無限個あります。基底の独立性により対応する点 $Q_k=\sum_i(n_k)_iP_i$ も無限個の相異なる点を与えます。しかし $H(Q_k)$ は一様有界で、[EC5の高さ誤差評価](../../EC/EC5/index.md#thm-ec5-canonical-height)から $h_x(Q_k)\le H(Q_k)+C_E/3$ も一様有界です。[有界高さの有限性](../../EC/EC5/index.md#lem-ec5-bounded-height)と各 $x$ に高々二つの有限点しかない事実から、これは矛盾です。従って非零実ベクトルで零になることはありません。
<!-- proof-end -->

例えば条件付きの高さデータとして

$$
G=\begin{pmatrix}4&1\\1&3\end{pmatrix}
$$

を考えます。整数係数 $n=(a,b)$ に対して $H(aP_1+bP_2)=4a^2+2ab+3b^2$ と対応します。実数 $a,b$ へ拡張しても

$$
4a^2+2ab+3b^2=4(a+b/4)^2+11b^2/4
$$

なので非零なら正、正定値性を直接確認できます。ここで特定の曲線にこの数値が実現すると主張しているわけではありません。

## 6. 基底を変えても変わらない量

[BSDのレギュレータ](../BSD1/index.md#def-bsd1-regulator)は $R_E=\det G$ でした。基底が変われば行列要素は変わりますが、その行列式は変わりません。整数基底に対して新しい生成点を整数列ベクトルで表し、それらを列に並べた $r\times r$ 行列を $M$ とします。新しい点が生成する部分群の指数とは、自由部分をその部分群で割った商の元（剰余類）の個数です。指数が1なら部分群は自由部分全体です。

<a id="thm-bsd2-regulator-change"></a>

<!-- formal-statement-start -->
> **定理（レギュレータの基底変換と指数公式）**
> 楕円曲線 $E/\mathbb Q$ の自由部分の階数を $r>0$、整数基底の代表元を $P_i$、BSD規約の高さペアリングによる行列を $G$、レギュレータを $R_E=\det G$ とする。$r\times r$ 整数行列 $M=(M_{ij})$ により $Q_j=\sum_{i=1}^r M_{ij}P_i$ とし、$\det M\ne0$ とする。$Q_j$ の高さ行列を $G_Q$、自由部分においてそれらが生成する部分群の指数を $d$ とすれば

$$
G_Q=M^{\mathsf T}GM,\qquad
d=|\det M|,\qquad \det G_Q=d^2 R_E.
$$

> 特に $Q_j$ も整数基底なら $d=1$ なのでレギュレータは不変である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[高さペアリングの双線形性](#thm-bsd2-height-pairing)より

$$
B(Q_j,Q_k)=\sum_{i,l}M_{ij}G_{il}M_{lk},
$$

従って行列表示は $M^{\mathsf T}GM$ です。代表元を有限位数点だけ変えてもペアリングは変わりません。行列式を取ると $\det G_Q=(\det M)^2\det G$ です。

指数を確認します。基底の座標で部分群は $M\mathbb Z^r$ です。整数行・列の交換、符号反転、他の行・列の整数倍の加算は行列式の絶対値を変えません。行操作は周囲の群の可逆変換、列操作は生成元の可逆変換なので、いずれも指数を変えません。第一列の非零成分を Euclid の互除法による行操作で最大公約数一つにまとめ、先頭行以外を0にします。先頭成分は非零です。残る右下の $(r-1)$ 次正方行列も行列式非零なので同じ操作を繰り返すと、非零対角成分 $d_1,\ldots,d_r$ の上三角行列になります。

この上三角行列の列が生成する群で割った剰余類は、最下成分から順に対応する列の整数倍を引いて、各成分を $0,\ldots,|d_i|-1$ にできます。二つのこの形のベクトルの差が列の整数結合なら、最下成分の差は $d_r$ の倍数かつ絶対値が $|d_r|$ 未満なので零であり、最下列係数も0です。上へ繰り返すと全成分が一致します。従って代表元はちょうど $\prod_i|d_i|=|\det M|$ 個です。

以上から指数公式が従います。基底なら指数1なので行列式不変です。また[高さ行列の正定値性](#thm-bsd2-height-positive)が成立するので、[BSD1で示した正定値行列の行列式の正値性](../BSD1/index.md#def-bsd1-regulator)を $G$ に適用でき、$R_E>0$ です。階数0ではBSD1の規約どおり空行列式は1です。
<!-- proof-end -->

先ほどの $G$ に対して $Q_1=P_1,Q_2=P_1+P_2$ を取ります。列が各新基底の旧基底座標なので

$$
M=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
GM=\begin{pmatrix}4&5\\1&4\end{pmatrix},\qquad
M^{\mathsf T}GM=\begin{pmatrix}4&5\\5&9\end{pmatrix}.
$$

旧行列式は $12-1=11$、新行列式は $36-25=11$ です。対して $Q_1=2P_1,Q_2=P_2$ なら $M=\operatorname{diag}(2,1)$、指数2、高さ行列は

$$
G_Q=\begin{pmatrix}16&2\\2&3\end{pmatrix},
\qquad\det G_Q=48-4=44.
$$

これはレギュレータの4倍です。独立な点を見つけただけでは整数基底とは限らず、指数の二乗による補正が必要です。さらにEC5の規約のペアリングを用いると各行列要素は半分なので、階数 $r$ では行列式は $2^{-r}R_E$ になります。

## 7. 演習

### A1. 整数倍の高さ

$H(P)=5/7$ とする。$H(-3P),H(5P)$ を求めよ。

- Level: A
- ID: BSD2-A1

<!-- solution-start -->
### 詳細解答

[二次性](#thm-bsd2-parallelogram)を整数 $-3,5$ に適用すると $H(-3P)=9(5/7)=45/7$、$H(5P)=25(5/7)=125/7$ です。符号は高さに残りません。
<!-- solution-end -->

### A2. 和差から交差項を求める

$H(P)=3,H(Q)=5,H(P+Q)=10$ とする。$H(P-Q)$ と $B(P,Q)$ を求めよ。

- Level: A
- ID: BSD2-A2

<!-- solution-start -->
### 詳細解答

[平行四辺形則](#thm-bsd2-parallelogram)の右辺は $2\cdot3+2\cdot5=16$。従って $H(P-Q)=16-10=6$。[高さペアリングの偏極式](#thm-bsd2-height-pairing)に代入すると

$$
B(P,Q)=\frac{10-3-5}{2}=1
$$

であり、差の表示でも $(10-6)/4=1$ です。
<!-- solution-end -->

### A3. 有限位数点の平行移動

$T$ が位数6、$H(P)=2$ のとき $B(P,T),H(2P+T)$ を求めよ。

- Level: A
- ID: BSD2-A3

<!-- solution-start -->
### 詳細解答

[高さペアリングの双線形性](#thm-bsd2-height-pairing)から $6B(P,T)=B(P,6T)=B(P,O)=0$、よって $B(P,T)=0$。$H(T)=B(T,T)=0$ です。[二次性](#thm-bsd2-parallelogram)も用いると、

$$
\begin{aligned}
H(2P+T)&=H(2P)+2B(2P,T)+H(T)\\
&=4H(P)+4B(P,T)+H(T)=8.
\end{aligned}
$$
<!-- solution-end -->

### A4. 高さ規約と行列式

階数2の整数基底に対するEC5規約の偏極行列が $\begin{pmatrix}2&1/2\\1/2&1\end{pmatrix}$ とする。BSD規約の行列とレギュレータを求めよ。

- Level: A
- ID: BSD2-A4

<!-- solution-start -->
### 詳細解答

$H=2\widehat h$ なので[偏極式](#thm-bsd2-height-pairing)の全項を2倍し、BSD規約の高さ行列は

$$
G=2\begin{pmatrix}2&1/2\\1/2&1\end{pmatrix}
=\begin{pmatrix}4&1\\1&2\end{pmatrix}.
$$

[レギュレータの定義](../BSD1/index.md#def-bsd1-regulator)から $\det G=8-1=7$。EC5規約の行列式 $2-1/4=7/4$ の $2^2=4$ 倍です。
<!-- solution-end -->

### B1. 同次式を例外点で確かめる

$E:y^2=x^3-2$、$P=Q=(3,5)$ に対して第2節の $D,S,N$ を計算し、二根が $x(P+Q),x(P-Q)$ であることを確認せよ。

- Level: B
- ID: BSD2-B1

<!-- solution-start -->
### 詳細解答

点は $5^2=3^3-2$ を満たし、非特異条件は $4A^3+27B^2=108\ne0$ です。[和差の高さの一様評価の証明](#lem-bsd2-addition-height)で得た同次式に $a=c=3,b=d=1,A=0,B=-2$ を代入すると

$$
D=0,\quad S=2(6)(9)-8=100,\quad
N=9^2+8(6)=129.
$$

二次式は $Z(-100X+129Z)$ で、根は $[1:0]$ と $[129:100]$ です。$P-Q=O$ なので、一つ目の根と一致します。

[EC5の倍加式](../../EC/EC5/index.md#lem-ec5-height-doubling)に $x=3,A=0,B=-2$ を入れると

$$
x(2P)=\frac{81+48}{4(27-2)}=\frac{129}{100}
$$

であり、二つ目の根とも一致します。係数の最大公約数は1です。
<!-- solution-end -->

### B2. 倍加則だけの限界

整数格子上の関数 $q(a,b)=\max(a^2,b^2)$ は $q(2v)=4q(v)$ を満たす。平行四辺形則を満たさないことを示せ。

- Level: B
- ID: BSD2-B2

<!-- solution-start -->
### 詳細解答

$\max((2a)^2,(2b)^2)=4\max(a^2,b^2)$ なので倍加則は成立します。$u=(1,0),v=(0,1)$ とすると $q(u)=q(v)=1$、$q(u+v)=q(u-v)=1$。和差の左辺は2、右辺は4なので一致しません。従って倍加則だけから偏極の双線形性を結論できません。
<!-- solution-end -->

### B3. 整数方向での正値と実方向

$q(a,b)=(a-\sqrt2b)^2$ とする。非零整数対で正なのに実数上で正定値でないこと、かつ有界な高さを持つ整数対が無限個あることを示せ。

- Level: B
- ID: BSD2-B3

<!-- solution-start -->
### 詳細解答

整数対で $q=0$ なら $a=\sqrt2 b$。$b\ne0$ なら $\sqrt2=a/b$ が有理数となる矛盾、$b=0$ なら $a=0$。従って非零整数対では正です。一方実ベクトル $(\sqrt2,1)$ では零です。各正整数 $k$ に対し $b=k$、$a$ を $\sqrt2k$ の最近整数にすると

$$
|a-\sqrt2 b|\le1/2,\qquad q(a,b)\le1/4.
$$

第二成分が異なるので無限個あります。[高さ行列の正定値性](#thm-bsd2-height-positive)の証明で使った[有界高さの有限性](../../EC/EC5/index.md#lem-ec5-bounded-height)が、この種の退化を排除しています。
<!-- solution-end -->

### B4. 非基底の高さ行列

自由部分の整数基底 $P_1,P_2$ に対し $G=\begin{pmatrix}5&2\\2&2\end{pmatrix}$ とする。$Q_1=P_1+P_2,Q_2=3P_2$ の高さ行列を求め、生成部分群の指数とその行列式を計算せよ。

- Level: B
- ID: BSD2-B4

<!-- solution-start -->
### 詳細解答

列座標から $M=\begin{pmatrix}1&0\\1&3\end{pmatrix}$。 [レギュレータの基底変換と指数公式](#thm-bsd2-regulator-change)により

$$
GM=\begin{pmatrix}7&6\\4&6\end{pmatrix},\qquad
M^{\mathsf T}GM=\begin{pmatrix}11&12\\12&18\end{pmatrix}.
$$

指数は $|\det M|=3$。元の行列式は $10-4=6$、新行列式は $198-144=54=3^2\cdot6$ です。生成部分群は全体ではありません。
<!-- solution-end -->

### C1. 与えられた部分群からレギュレータを回復する

階数2の曲線で、独立な点 $U,V$ が生成する自由部分の部分群の指数が2と証明済みとする。EC5規約の高さが

$$
\widehat h(U)=3,\qquad\widehat h(V)=5,\qquad
\widehat h(U+V)=10
$$

と与えられた。BSD規約の高さ行列を求め、正定値性、レギュレータ、$H(2U-V)$ を求めよ。指数が不明ならどの結論が失われるか説明せよ。

- Level: C
- ID: BSD2-C1

<!-- solution-start -->
### 詳細解答

まず $H(U)=6,H(V)=10,H(U+V)=20$。[偏極式](#thm-bsd2-height-pairing)から

$$
B(U,V)=\frac{20-6-10}{2}=2.
$$

[高さペアリングの双線形性](#thm-bsd2-height-pairing)から対角成分は高さに一致するので

$$
G_{U,V}=\begin{pmatrix}6&2\\2&10\end{pmatrix}.
$$

[高さペアリングの双線形性](#thm-bsd2-height-pairing)により、整数 $a,b$ について

$$
H(aU+bV)=6a^2+4ab+10b^2.
$$

右辺を実数 $a,b$ に拡張して平方完成すると

$$
6(a+b/3)^2+\tfrac{28}{3}b^2
$$

となり、非零実ベクトルで正です。行列式は $60-4=56$。[レギュレータの基底変換と指数公式](#thm-bsd2-regulator-change)で指数2を用いて

$$
R_E=56/2^2=14.
$$

また $H(2U-V)$ は列座標 $(2,-1)$ を二次式へ代入して

$$
H(2U-V)=6\cdot4+4(2)(-1)+10=26.
$$

指数が不明でも高さ行列・正定値性・この点の高さは計算できますが、$56=d^2 R_E$ の $d$ が決まらないため真のレギュレータを一意には決定できません。これらは与えられた高さデータを使う条件付き計算です。
<!-- solution-end -->

## 8. 次章への接続

大域的な高さの二次性とレギュレータの意味を確立しました。BSD3では、有理座標の分子・分母の素数ごとの寄与と実数での寄与を分離し、局所高さを足し合わせて大域高さを回復する規格化を扱います。

## 参考文献

- Joseph H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Chapter VIII, §§6, 9（高さの評価、正規高さ）。
- [EC5 有理数体上のtorsion・高さの入口](../../EC/EC5/index.md)、[EC6 Descent・weak Mordell–Weil・Mordell–Weil](../../EC/EC6/index.md)、[BSD1 弱BSD予想と精密BSD予想](../BSD1/index.md)。
