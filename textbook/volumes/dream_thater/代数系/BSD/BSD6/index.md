# BSD6 Tate曲線・分裂乗法的還元・局所高さの検算

## 1. 曲線の点を乗法群で表したい

[BSD5の成分群によるTamagawa数の表示](../BSD5/index.md#thm-bsd5-tamagawa-components)は局所点が属する成分を数えました。しかし、個々の点がどの成分へ落ちるか、そこで高さがどれだけ変わるかはまだ計算していません。本講では分裂乗法的還元の場合に、点の加法を数の乗法で表します。

素数 $p$ を固定し、[p進数体のCauchy完備化](../../ANF/ANF9/index.md#def-anf9-completion)で得た $K=\mathbb Q_p$ を使います。[p進付値と絶対値](../../ANF/ANF9/index.md#def-anf9-p-adic-absolute)の記法を

$$
v=v_p,\quad v(p)=1,\quad |a|_p=p^{-v(a)}
$$

とします。零では $v(0)=+\infty,\ |0|_p=0$ とします。

[p進整数環の単元とイデアル](../../ANF/ANF9/index.md#prop-anf9-dvr-structure)に従い、整数環と剰余体を

$$
R=\mathbb Z_p=\{a\in K:v(a)\ge0\},\qquad
k=R/pR=\mathbb F_p
$$

とします。単元は付値0の元で、$\bar a$ は $a\in R$ の $k$ への還元を表します。

以下の $q$ は剰余体の位数ではなく、$0<|q|_p<1$ を満たす曲線のパラメータです。

複素数体では格子によって点を表しましたが、ここでは $q$ の整数乗で割り算しても同じ点となる仕組みを使います。収束の向きは実数の大小ではなくp進付値で判断します。

## 2. Tate曲線と一様化

まず、正整数 $j$ に対して次の級数を準備します。

$$
s_j(q)=\sum_{m\ge1}\frac{m^j q^m}{1-q^m}.
$$

各分母は単元です。各項の付値は $m v(q)+jv(m)\ge m v(q)$ なので、[非Archimedes三角不等式](../../ANF/ANF9/index.md#prop-anf9-ultrametric)によって部分和はCauchy列となり、完備性によって収束します。以下の係数の分母12も、整数係数の級数と見れば問題ありません。実際 $5m^3+7m^5=m^3(5+7m^2)$ は、$3\mid m$ または $m^2\equiv1\pmod3$ により3で割り切れ、$m$ が偶数なら $4\mid m^3$、奇数なら $5+7m^2\equiv0\pmod4$ です。

ここで用いる [Weierstrass三次曲線と指定点](../../EC/EC1/index.md#def-ec1-weierstrass-curve) の一般形は、有限座標を $x=X/Z,\ y=Y/Z$ とする射影座標 $[X:Y:Z]$ で斉次化した三次曲線です。本講では $a_1=1,\ a_2=a_3=0$ と固定し、残りの係数 $a_4,a_6$ を $q$ から作ります。$Z=0$ では $X=0$ となり、指定点は $O=[0:1:0]$ です。

<a id="def-bsd6-tate-curve"></a>

<!-- formal-statement-start -->
> **定義（Tate曲線）**
> $q\in\mathbb Q_p^\times$、$n=v_p(q)>0$ とする。次の係数を持つWeierstrass方程式の射影閉包を $E_q$ とする。

$$
a_4(q)=-5s_3(q),\qquad
a_6(q)=-\frac{5s_3(q)+7s_5(q)}{12},
$$

$$
E_q:\quad y^2+xy=x^3+a_4(q)x+a_6(q).
$$

> この曲線をTate曲線といい、無限遠点を原点 $O$ とする。
<!-- formal-statement-end -->

[Weierstrass判別式と不変量](../../EC/EC1/index.md#def-ec1-invariants) により、[判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion) に従い、この方程式が楕円曲線になるには判別式が非零であることを確かめればよいです。点の表示には非零元の乗法群 $K^\times$ とその部分群 $q^{\mathbb Z}=\{q^\ell:\ell\in\mathbb Z\}$ を用います。商 $K^\times/q^{\mathbb Z}$ の元 $[u]$ は、$u$ と $uq^\ell$ を同一視した同値類です。商の積は $[u][w]=[uw]$ です。

[乗法的還元と分裂性](../../EC/EC9/index.md#def-ec9-reduction-types) とは、最小整モデル（整係数のWeierstrass方程式で判別式の付値が最小のもの）の還元が唯一の特異点として節点を持ち、その二本の接線が剰余体上で別々に定義されることです。この判定は局所体上のモデルでも同じです。非特異性と点の表示をまとめて与えるのが次の外部定理です。

<a id="thm-bsd6-tate-uniformization"></a>

<!-- formal-statement-start -->
> **定理（Tate一様化定理）**
> $K=\mathbb Q_p$、$q\in K^\times$、$|q|_p<1$ とする。$E_q$ は楕円曲線で、判別式は

$$
\Delta(q)=q\prod_{m\ge1}(1-q^m)^{24}
$$

> である。乗法群の商から点の加法群への同型

$$
\phi:K^\times/q^{\mathbb Z}\longrightarrow E_q(K)
$$

> が存在し、$[1]$ は $O$ に対応する。$u\notin q^{\mathbb Z}$ のとき、$P=\phi([u])$ の $x$ 座標は

$$
x(P)=\sum_{m\in\mathbb Z}\frac{q^mu}{(1-q^mu)^2}-2s_1(q).
$$

> 逆に $K$ 上で分裂乗法的還元を持つ楕円曲線は、ただ一つの $q$（$0<|q|_p<1$）に対する $E_q$ と $K$ 上同型になる。
<!-- formal-statement-end -->

この定理は Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter V, §§3–5 のTate一様化から引用します。非Archimedes解析上の一様化写像の構成と代数化には本講の範囲を超える解析理論が必要です。本講では同型・座標式・判別式を入力にして、還元と局所高さの計算を導きます。

座標級数の両側の収束を確認しましょう。$f(t)=t/(1-t)^2$ は $t\ne0,1$ で

$$
f(t^{-1})=\frac{t^{-1}}{(1-t^{-1})^2}
=\frac{t}{(t-1)^2}=f(t)
$$

です。$u\notin q^{\mathbb Z}$ なので全項の分母は非零です。$n=v(q)$ と置くと、両側の添字に対して

$$
v(q^mu)=mn+v(u)\longrightarrow+\infty\quad(m\to+\infty),
$$

$$
v((q^mu)^{-1})=-mn-v(u)\longrightarrow+\infty\quad(m\to-\infty).
$$

$v(t)>0$ なら $v(1-t)=0$ なので $v(f(t))=v(t)$ です。従って両側の尾部の付値は無限大に向かい、非Archimedes三角不等式と完備性により収束します。

添字を一つずらすと有限部分和の差は端の項だけで、その差は極限で零となります。従って $u$ と $qu$ の $x$ 座標は一致します。点そのものの一致は一様化定理の群同型によります。

<!-- definition-example-start: def-bsd6-tate-curve -->
**定義の確認**　$p=5,q=5^3$ とします。

$v_5(q)=3>0$ なので各級数が収束します。係数の先頭項は $s_3(q),s_5(q)\in q+q^2R$ なので $a_4\in -5q+q^2R$、$a_6\in -q+q^2R$ です（$a_6$ の各項の整数性は定義の直前で確認しました）。従って両係数は $qR$ に入ります。[Tate一様化定理](#thm-bsd6-tate-uniformization) の判別式の積では各因子が $1+pR$ に入り、部分積も $1+pR$ に入ります。極限も $1+pR$ に入るので $v_5(\Delta)=3$、従って $\Delta\ne0$ です。

[Weierstrass判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion)から射影閉包は非特異です。

$\phi([5])$ は $5$ が $q^{\mathbb Z}$ に属さないので有限点で、[Tate一様化定理](#thm-bsd6-tate-uniformization) の群同型により $3\phi([5])=\phi([125])=O$ です。1倍、2倍では付値がそれぞれ1、2で $3$ の倍数でないため、位数はちょうど3です。
<!-- definition-example-end -->

## 3. 判別式と分裂性

曲線の係数 $a_4,a_6$ は $qR$ に属するので、剰余体上では $y^2+xy=x^3$ となります。二次部分が $y(y+x)$ と分解し、二つの異なる接線 $y=0,y=-x$ が $k$ 上で見えます。これが [乗法的還元・分裂性](../../EC/EC9/index.md#def-ec9-reduction-types)の判定に結び付きます。ただし、まずモデルの最小性を確認する必要があります。

以下では級数の形式変数としても $q$ を用い、$O(q^h)$ は $q^h\mathbb Z[[q]]$ に属する級数を表します。$c_4,\Delta$ は [Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) であり、$j=c_4^3/\Delta$ は判別式が非零のときの不変量です。$j$ の展開は負の次数を一つ含むLaurent級数（有限個の負の次数を許す形式級数）になります。数としての $q\in pR$ を代入すると、整数係数の正次数の尾部はp進的に収束します。

<a id="prop-bsd6-invariants"></a>

<!-- formal-statement-start -->
> **命題（Tate曲線の不変量と還元）**
> $K=\mathbb Q_p$、$n=v_p(q)>0$ のTate曲線の上記方程式は最小整モデルで、分裂乗法的還元を持つ。その不変量は

$$
v_p(c_4)=0,\qquad v_p(\Delta)=n,\qquad v_p(j(E_q))=-n.
$$

> さらに、整数係数のLaurent級数として

$$
j(E_q)=q^{-1}+744+O(q)
$$

> が成り立つ。ここで $O(q)$ は $q\mathbb Z[[q]]$ の元を表す。
<!-- formal-statement-end -->

### 証明の見取り図

係数の先頭項から $c_4$ を求め、判別式の積から $\Delta$ の次の項を求めます。$c_4$ が単元なので座標変換によって判別式だけを小さくすることはできません。

<!-- proof-start -->
### 証明

$a_1=1,a_2=a_3=0$ を [Weierstrass不変量の定義](../../EC/EC1/index.md#def-ec1-invariants) に入れると $b_2=1,b_4=2a_4$ であり、

$$
c_4=b_2^2-24b_4=1-48a_4=1+240s_3(q).
$$

$m=1$ の項は $q/(1-q)=q+q^2+ \cdots$、$m\ge2$ の項は次数2以上なので $s_3(q)=q+O(q^2)$ です。従って $c_4=1+240q+O(q^2)$ です。特に $v(c_4)=0$。[Tate一様化定理](#thm-bsd6-tate-uniformization) の判別式の積では $m\ge2$ の因子が $1+O(q^2)$ であり、

$$
\Delta=q(1-24q+O(q^2)),\qquad v(\Delta)=n.
$$

[許されるWeierstrass座標変換](../../EC/EC1/index.md#prop-ec1-admissible-change)ではスケール $d\in K^\times$ により $c'_4=d^{-4}c_4,\ \Delta'=d^{-12}\Delta$ です。判別式の付値が減るには $v(d)>0$ が必要ですが、そのとき $v(c'_4)=-4v(d)<0$ となり、整係数から作る不変量が整であることに反します。よって最小です。

特殊ファイバー（整モデルの係数を $k$ に還元した曲線）の特異点を、[幾何学的非特異性の定義](../../EC/EC1/index.md#def-ec1-geometrically-smooth) に従い代数閉包上で調べます。有限座標の多項式を $F(x,y)=y^2+xy-x^3$ とします。添字 $F_x,F_y$ は、EC1で用いた多項式の偏微分を表します。例えば $F_x$ は $y$ を固定し、各単項式の $x$ の次数を係数に掛けて次数を一つ下げ、剰余体の中で計算します。実数上の微分の極限は用いません。

$$
F_x=y-3x^2,\qquad F_y=2y+x.
$$

原点では両方とも零で、二次部分 $y(y+x)$ は標数2でも異なる一次因子の積です。$x=0$ なら方程式から $y=0$ です。$x\ne0$ なら $t=y/x$ と置き、方程式を $x^2$ で割ると

$$
x=t^2+t,\qquad y=t(t^2+t).
$$

これを偏微分に戻すと

$$
F_x+tF_y
=x(t-3x)+tx(2t+1)
=2xt(t+1)-3x^2=-x^2\ne0
$$

となるので、二つの偏微分が同時に零になることはありません。無限遠点では斉次式 $Y^2Z+XYZ-X^3$ の $Z$ に関する偏微分が $O=[0:1:0]$ で1となり、非特異です。従って代数閉包上で唯一の特異点は原点の節点です。すでにモデルの最小性も確認しました。[乗法的還元・加法的還元・分裂性](../../EC/EC9/index.md#def-ec9-reduction-types)の条件を満たすので、分裂乗法的還元です。

最後に $j=c_4^3/\Delta$ を計算します。

$$
c_4^3=1+720q+O(q^2),\qquad
(1-24q+O(q^2))^{-1}=1+24q+O(q^2).
$$

$$
j=q^{-1}(1+744q+O(q^2)).
$$

分子は単元、分母の付値は $n$ なので $v(j)=-n$ です。
<!-- proof-end -->

例えば $q=5^3$ では $v_5(j)=-3$ です。$744$ がどの素数で単元かには依存しません。先頭項 $q^{-1}$ の付値が負で、残りは整だからです。

## 4. 点の付値から成分を特定する

商の各元について $u$ の付値を $0,1,\dots,n-1$ の範囲に戻せます。これは点を一意に決めるのではなく、同じ成分の中にある点の差を捨てる操作です。

<a id="prop-bsd6-valuation-component"></a>

<!-- formal-statement-start -->
> **命題（Tate曲線の付値による成分群表示）**
> $E_q/\mathbb Q_p$、$n=v_p(q)>0$ とし、$E_0(K)$ を最小整モデルの非特異点に還元される部分群とする。一様化の下で

$$
E_q(K)/E_0(K)\simeq\mathbb Z/n\mathbb Z,\qquad
\phi([u])\longmapsto v_p(u)\bmod n.
$$

> 従って局所Tamagawa数は $c_p=n$ である。
<!-- formal-statement-end -->

### 証明の見取り図

$u$ を $q$ の整数乗で調整して $0\le v(u)<n$ とします。付値が正の代表は節点に落ち、単元の代表は節点以外へ落ちることを座標級数で確かめます。

<!-- proof-start -->
### 証明

[Tate一様化定理](#thm-bsd6-tate-uniformization)により、$u$ を $uq^\ell$ に替えても点は変わりません。付値の差は $\ell n$ なので $v(u)\bmod n$ は代表によらず、積に対し付値は加法的です。任意の剰余類 $i$ に $u=p^i$ が対応するので全射です。

$0<v(u)<n$ とします。座標級数の $m\ge0$ の項では $v(q^mu)>0$、$m\le-1$ の項では $v(q^mu)<0$ です。後者は $f(t^{-1})=f(t)$ で正の付値に戻せます。全項と $s_1(q)$ が $pR$ に属するため $x(P)\in pR$ です。方程式の右辺も $pR$ に属します。もし $v(y)<0$ なら $v(y^2)<v(xy)$ となって左辺の付値が負となり矛盾します。よって $y\in R$、還元して $\bar y^2=0$、すなわち $(\bar x,\bar y)=(0,0)$ です。

一方 $v(u)=0$、$u\ne1$ とします。$m\ne0$ の項と $s_1$ は $pR$ に入るので

$$
x(P)=\frac{u}{(1-u)^2}+z,\qquad z\in pR.
$$

$u\not\equiv1\pmod p$ なら $x(P)$ は単元です。先ほどと同じ負付値の矛盾により $y\in R$ であり、還元は節点ではありません。

$u\equiv1\pmod p$ なら $v(x)=-2v(1-u)<0$。この場合 $a_4,a_6\in R$ なので

$$
3v(x)<v(a_4x),\qquad 3v(x)<v(a_6).
$$

従って右辺の最小付値は $x^3$ の項だけであり、方程式から $v(y^2+xy)=3v(x)$ です。$v(y)\ge v(x)$ なら左辺は付値 $2v(x)$ 以上となり矛盾するので $v(y)<v(x)$。従って $2v(y)=3v(x)$ です。射影座標 $[x/y:1:1/y]$ は $[0:1:0]$ へ還元されます。これは滑らかな原点です。$u=1$ の場合も原点に対応します。

以上より核は $E_0(K)$。二点の成分番号が等しいことは、それらの差が核に入ることと同値です。従って各剰余類に対して $E_q(K)/E_0(K)$ の元がちょうど一つ対応し、加法も保存されるため主張の同型が得られます。[成分群によるTamagawa数の表示](../BSD5/index.md#thm-bsd5-tamagawa-components)に従ってその位数を取れば $c_p=n$ です。
<!-- proof-end -->

例えば $q=5^3$ のとき $u=5^8$ は $u'=5^2$ と同じ点で成分2、$u=2\cdot5^3$ は $u'=2$ と同じ点で成分0です。成分0は原点一個だけではありません。

[BSD5の乗法的還元のTamagawa数の計算](../BSD5/index.md#prop-bsd5-multiplicative-tamagawa)によれば、非分裂の場合には幾何学的成分群上のFrobenius作用が反転となります。例えば $n=3$ では固定成分は0だけなので $c_p=1$ です。従って、判別式指数や $j$ の付値だけでは $K^\times/q^{\mathbb Z}$ による $K$ 上の一様化の仮定を確認したことになりません。

## 5. 成分の位置と局所高さ

[BSD3の局所高さの定義](../BSD3/index.md#def-bsd3-local-height)は大域高さ $H=2\widehat h$ に合わせ、補正前 $L_p$ と判別式補正後 $\lambda_p$ を区別しました。

本講ではこの規約のまま、成分を表す整数 $i$ を $n$ で割って $r=i/n$ とします。代表を $0\le i<n$ に調整しているので $0\le r<1$ です。これは成分の環を長さ1の円周とみなしたときの位置です。

以降の $\log$ は実数の自然対数で、実数値のp進絶対値に適用します。

[Bernoulli多項式](../../IWA/IWA14/index.md#def-iwa14-bernoulli-polynomial) のうち、本講で必要なのは第2次の明示式だけです。岩澤理論の測度・合同の議論を使う必要はありません。

$$
B_2(t)=t^2-t+\frac16,\qquad
\widetilde B_2(t)=B_2(t-\lfloor t\rfloor).
$$

例えば $t=4/3$ なら小数部分は $1/3$ なので

$$
\widetilde B_2(4/3)=1/9-1/3+1/6=-1/18.
$$

$t=1/3$ に対しても同じ値です。$B_2(0)=B_2(1)=1/6$ なので周期延長は整数点でも連続です。また $B_2(1/2)=-1/12$ で、$B_2(1-t)=B_2(t)$ です。

<a id="prop-bsd6-local-height"></a>

<!-- formal-statement-start -->
> **命題（Tate曲線のBSD規約局所高さ）**
> $K=\mathbb Q_p$、$n=v_p(q)>0$ とし、$P=\phi([u])\ne O$ に対し $0\le i=v_p(u)<n$ となる代表を選ぶ。BSD3の判別式補正後と補正前の高さはそれぞれ

$$
\lambda_p(P)=\left(2v_p(1-u)+n B_2(i/n)\right)\log p,
$$

$$
L_p(P)=\left(2v_p(1-u)-\frac{i(n-i)}n\right)\log p.
$$

> $i>0$ では $v_p(1-u)=0$ である。
<!-- formal-statement-end -->

### 証明の見取り図

Tateの局所高さの標準公式を引用し、積の因子がすべて単元となる範囲で簡約します。最後に2倍の規約と判別式補正を別々に適用します。

<!-- proof-start -->
### 証明

Silverman, *Advanced Topics*, Chapter VI, Theorem 4.2 の分裂乗法的還元における局所正規高さ公式を外部定理として使います。証明には局所正規高さの一意性とTate曲線上の解析的関数の関係式が必要です。$\widehat h$ に対応する判別式補正済み局所値を $\ell_p$ と書くと、$0\le v(u)<v(q)$ で

$$
\ell_p(P)=-\frac12B_2(i/n)\log|q|_p-\log|1-u|_p.
$$

この範囲で無限積による表示を使っても、$m\ge1$ に対し $v(q^mu)=mn+i>0$、$v(q^m/u)=mn-i>0$ なので $1-q^mu$ と $1-q^m/u$ の絶対値は1です。したがってそれらの対数項は零です。$u\ne1$ なので残る対数は有限です。

[BSD3の局所高さの規約](../BSD3/index.md#def-bsd3-local-height)では $\lambda_p=2\ell_p$。$-\log|q|_p=n\log p$、$-\log|1-u|_p=v(1-u)\log p$ を代入すると最初の式を得ます。

さらに同じ定義を解いて $L_p=\lambda_p+\frac16\log|\Delta|_p$。 [Tate曲線の不変量と還元](#prop-bsd6-invariants)より $\log|\Delta|_p=-n\log p$ なので

$$
L_p/\log p=2v(1-u)+n\bigl(B_2(i/n)-1/6\bigr).
$$

$$
n\bigl(B_2(i/n)-1/6\bigr)=i^2/n-i=-i(n-i)/n.
$$

$i>0$ なら $1-u$ は単元です。
<!-- proof-end -->

例えば $p=5,q=5^3$ のとき、次の表が得られます。高さの列は $\log5$ で割った値です。

| 代表 $u$ | $i$ | $v_5(1-u)$ | $\lambda_5/\log5$ | $L_5/\log5$ |
| --- | ---: | ---: | ---: | ---: |
| $2$ | 0 | 0 | $1/2$ | $0$ |
| $6$ | 0 | 1 | $5/2$ | $2$ |
| $5$ | 1 | 0 | $-1/6$ | $-2/3$ |
| $25$ | 2 | 0 | $-1/6$ | $-2/3$ |

$i=1$ では $3B_2(1/3)=3(-1/18)=-1/6$。$i=2$ も対称性により同じです。原点近傍の $u=1+p^a$ では補正前高さが $2a\log p$ であり、成分の中心付近では負の値も取ります。

### 倍加式で符号を検算する

$q=5^3,u=6$ とします。$2P$ の代表は $36$ で、$v_5(1-36)=1$ です。従って $\lambda_5(P)=\lambda_5(2P)=(5/2)\log5$ です。

この場合座標式から $v(x)=-2$、方程式から $v(y)=-3$ です。$p=5$ なので $v(2y)=v(y)=-3$、$v(x)=-2$ より $v(2y+x)=-3$。[BSD3の局所高さ](../BSD3/index.md#def-bsd3-local-height) の倍加式の右辺は、$\log5$ を単位にして

$$
4(5/2)-2(3)+\tfrac12(-3)=5/2
$$

となり一致します。ここで $-\!2\log|2y+x|_5$ の符号と判別式補正の符号を同時に検査できました。位数2の点など $2P=O$ の場合にはこの倍加式をそのまま適用しません。

## 6. 演習

### A1. 代表元を取り直す

- Level: A
- ID: BSD6-A1

$p=7,q=7^4$ とする。$u=3\cdot7^{-9}$ の標準範囲の代表と成分を求めよ。

<!-- solution-start -->
### 詳細解答

$-9+4\cdot3=3$ なので $uq^3=3\cdot7^3$ は付値3です。[付値による成分群表示](#prop-bsd6-valuation-component)から成分は $3\bmod4$ です。$u$ 自身と $uq^3$ は同じ点を表します。
<!-- solution-end -->

### A2. 不変量を読み取る

- Level: A
- ID: BSD6-A2

$p=3,q=3^5$ とする。$v_3(c_4),v_3(\Delta),v_3(j)$ と $c_3$ を求めよ。

<!-- solution-start -->
### 詳細解答

$v_3(q)=5$。 [Tate曲線の不変量と還元](#prop-bsd6-invariants)により $c_4=1+240s_3(q)$ は単元で $v_3(c_4)=0$。判別式は $q$ と単元の積なので $v_3(\Delta)=5$。$j=c_4^3/\Delta$ から $v_3(j)=3\cdot0-5=-5$。分裂乗法的還元なので [付値による成分群表示](#prop-bsd6-valuation-component)より $c_3=5$。
<!-- solution-end -->

### A3. Bernoulli多項式の対称性

- Level: A
- ID: BSD6-A3

$B_2(1-t)=B_2(t)$ を示し、$t=1/4,1/2,3/4$ の値を求めよ。

<!-- solution-start -->
### 詳細解答

[Bernoulli多項式](../../IWA/IWA14/index.md#def-iwa14-bernoulli-polynomial)の第2次の明示式に $1-t$ を代入すると

$$
(1-t)^2-(1-t)+1/6=t^2-t+1/6.
$$

$B_2(1/4)=1/16-1/4+1/6=(3-12+8)/48=-1/48$。$B_2(1/2)=1/4-1/2+1/6=-1/12$。対称性から $B_2(3/4)=-1/48$ です。
<!-- solution-end -->

### A4. 原点に近い単元

- Level: A
- ID: BSD6-A4

$p=7,q=7^6,u=1+7^2$ の点について $\lambda_7,L_7$ を求めよ。

<!-- solution-start -->
### 詳細解答

$i=0,n=6,v(1-u)=2$ です。$u\ne1$ なので有限点です。[Tate曲線のBSD規約局所高さ](#prop-bsd6-local-height)より

$$
\lambda_7=(2\cdot2+6/6)\log7=5\log7.
$$

$L_7=\lambda_7-(6/6)\log7=4\log7$ です。
<!-- solution-end -->

### B1. 商の位数と点の位数

- Level: B
- ID: BSD6-B1

$q=5^6$ とする。$u=5^4$ と $w=2\cdot5^4$ の成分の位数を求め、点の位数が等しいか判定せよ。

<!-- solution-start -->
### 詳細解答

[付値による成分群表示](#prop-bsd6-valuation-component)では両者とも $4\bmod6$。$4,8,12$ のうち初めて6の倍数になるのは12なので成分の位数は3です。

[Tate一様化定理](#thm-bsd6-tate-uniformization)によって $u^3=5^{12}=q^2$ なので点の位数も3です。一方 $w^m=q^\ell$ と仮定すると付値から $4m=6\ell$。この等式を元の式へ戻すと $2^m=1$ になります。正整数 $m$ では有理数として $2^m>1$ であり、有理数体からp進数体への埋め込みは単射です。従って $w$ の点は無限位数です。成分の有限位数は点の有限位数を意味しません。
<!-- solution-end -->

### B2. 分裂条件を外した場合

- Level: B
- ID: BSD6-B2

乗法的還元の幾何学的成分群が $\mathbb Z/6\mathbb Z$ の曲線について、分裂・非分裂それぞれの局所Tamagawa数を求めよ。非分裂曲線を $q\in K$ のTate曲線として表せるか。

<!-- solution-start -->
### 詳細解答

[乗法的還元のTamagawa数の計算](../BSD5/index.md#prop-bsd5-multiplicative-tamagawa)では分裂なら全成分が固定されるので6。非分裂なら $i=-i\bmod6$ が必要で、$2i=0\bmod6$ の解は0と3の二つなので2です。[Tate曲線の不変量と還元](#prop-bsd6-invariants)から $q\in K$ のTate曲線は分裂するため、非分裂曲線はそのような曲線と $K$ 上同型ではありません。成分群の幾何学的位数6だけでは分裂性は判定できません。
<!-- solution-end -->

### B3. 成分の高さの最小値

- Level: B
- ID: BSD6-B3

$n=8$ のTate曲線について $i=1,2,3,4$ の $L_p/\log p$ を求め、残りの正の成分を含めた最小値を求めよ。

<!-- solution-start -->
### 詳細解答

$i>0$ では $v(1-u)=0$。[Tate曲線のBSD規約局所高さ](#prop-bsd6-local-height)により $L_p/\log p=-i(8-i)/8$。順に $-7/8,-12/8,-15/8,-16/8$ です。$i$ と $8-i$ では積 $i(8-i)$ が同じなので、残りは $-15/8,-12/8,-7/8$。最小値は成分4で $-2$ です。補正後は定数 $8/6$ を加えるので最小値は $-2+4/3=-2/3$ となります。
<!-- solution-end -->

### B4. 原点への還元と座標

- Level: B
- ID: BSD6-B4

$p=5,q=5^4$ とする。$u=1+25$ と $w=5^2$ について $x$ 座標の付値を求めるか、正であることを示し、どの成分へ落ちるか説明せよ。

<!-- solution-start -->
### 詳細解答

[Tate一様化定理](#thm-bsd6-tate-uniformization)の座標式で、$u$ は単元なので $m\ne0$ の項と $s_1$ は $5R$ に入ります。$m=0$ の項は $v(u)-2v(1-u)=0-4=-4$。残りと付値が異なるため $v(x)=-4$。方程式の右辺の最小付値は $3v(x)=-12$ です。もし $v(y)\ge-4$ なら左辺の付値は $-8$ 以上となり矛盾します。従って $v(y)<-4$ で $y^2$ が $xy$ より小さい付値を持ち、

$$
2v(y)=-12,\qquad v(y)=-6.
$$

射影座標 $[x/y:1:1/y]$ の第一・第三成分の付値はそれぞれ2、6なので $[0:1:0]$ に還元されます。[付値による成分群表示](#prop-bsd6-valuation-component)から成分は0です。

$w$ は付値2で $0<2<4$。$m\ge0$ なら $v(q^mw)=4m+2>0$、$m<0$ なら $v((q^mw)^{-1})=-4m-2>0$ なので全項は $5R$ に入ります。よって $v(x)>0$（$x=0$ も含む）。方程式の右辺は $5R$ に入ります。$v(y)<0$ なら $2v(y)<v(x)+v(y)$ なので左辺の付値は負となり矛盾します。従って $y\in R$ で、還元すると $\bar y^2=0$、すなわち $\bar y=0$ です。節点に還元され、[付値による成分群表示](#prop-bsd6-valuation-component)から成分は2です。
<!-- solution-end -->

### C1. 同じ成分でも異なる高さ

- Level: C
- ID: BSD6-C1

$p=7,q=7^4$、$u=7^3,w=1+7,z=1+7^2$ とする。各点とその2倍の成分、補正後・補正前局所高さを求めよ。$w$ に対応する点についてBSD3の倍加式を検算せよ。

<!-- solution-start -->
### 詳細解答

[Tate一様化定理](#thm-bsd6-tate-uniformization)で2倍は代表の二乗に対応します。$u^2=7^6$ は $q$ で割って $7^2$、$w^2=64$、$z^2=2500$ は単元のままです。従って [付値による成分群表示](#prop-bsd6-valuation-component)より $u, u^2$ の成分は3,2、残りは0です。$v(1-8)=1,\ v(1-64)=v(-63)=1$、$v(1-50)=2,\ v(1-2500)=v(-2499)=2$（$2499=49\cdot51$）です。

[Tate曲線のBSD規約局所高さ](#prop-bsd6-local-height)に代入します。成分3では $L_7/\log7=-3(4-3)/4=-3/4$、成分2では $-2(4-2)/4=-1$。補正後は $4/6=2/3$ を加えます。成分0では補正前は $2v(1-u)$ です。

| 代表 | 成分 | $L_7/\log7$ | $\lambda_7/\log7$ |
| --- | ---: | ---: | ---: |
| $7^3$ | 3 | $-3/4$ | $-1/12$ |
| $7^2$ | 2 | $-1$ | $-1/3$ |
| $8,64$ | 0 | $2$ | $8/3$ |
| $50,2500$ | 0 | $4$ | $14/3$ |

$w=8$ の点 $P$ については [Tate一様化定理](#thm-bsd6-tate-uniformization) の座標式の $m=0$ の項が付値 $-2$、残りが正なので $v(x)=-2$ です。

[付値による成分群表示](#prop-bsd6-valuation-component) の証明と同じ判定で、方程式の右辺は付値 $-6$ です。$v(y)\ge-2$ なら左辺は $-4$ 以上となって矛盾します。従って

$$
2v(y)=-6,\qquad v(y)=-3.
$$

7は奇素数なので $v(2y+x)=-3$ です。[Tate曲線の不変量と還元](#prop-bsd6-invariants) より $v(\Delta)=4$ です。

8と64はどちらも付値0で1ではないので $q^{\mathbb Z}$ に属さず、$P,2P$ は有限点です。

[BSD3の倍加式](../BSD3/index.md#def-bsd3-local-height)の右辺を $\log7$ で割ると

$$
4\cdot\frac83-2\cdot3+\frac12(-4)
=\frac{32}{3}-8=\frac83.
$$

表の2倍の値と一致します。成分0でも $w$ と $z$ は異なる高さを持つため、成分番号だけから全ての局所高さが決まるわけではありません。
<!-- solution-end -->

## 7. 次講への接続

乗法的還元の成分と高さ補正を、同じパラメータ $q$ の付値から追跡できました。次講では曲線上の微分の規格化を調べ、実・複素周期を精密BSD予想の式に接続します。

## 参考文献

- J. H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Springer, 1994, Chapter V, §§3–5; Chapter VI, Theorem 4.2.
- B. Conrad, [Modular curves](https://virtualmath1.stanford.edu/~conrad/248BPage/handouts/modularcurves.pdf), Tate curve の節。
