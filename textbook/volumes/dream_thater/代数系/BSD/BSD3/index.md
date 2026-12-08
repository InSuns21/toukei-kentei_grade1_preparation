# BSD3 局所高さ・大域高さの分解と規格化

## 1. 一つの高さを素数ごとに読む

[BSD2の正規高さの二次性](../BSD2/index.md#thm-bsd2-parallelogram)では、BSD規約の高さを $H=2\widehat h$ としました。ここで $\widehat h$ は [EC5の正規高さ](../../EC/EC5/index.md#def-ec5-canonical-height)です。整数の分子と分母をまとめて測る代わりに、各素数で分母がどれほど大きいか、実数としてどれほど大きいかを分けて測ります。この分解は、後に悪い還元を持つ素数だけを個別に計算するために必要です。

素点とはここでは、有理数の絶対値を一つ選んだものです。実素点を $\infty$、有限素点を素数 $p$ で表し、$|\cdot|_\infty$ は通常の絶対値、$|a|_p=p^{-v_p(a)}$ は [ANF9のp進絶対値](../../ANF/ANF9/index.md#def-anf9-p-adic-absolute)とします。

対応する完備体は $\mathbb Q_\infty=\mathbb R$ と [p進数体](../../ANF/ANF9/index.md#def-anf9-completion) $\mathbb Q_p$ です。以下、対数は自然対数です。

添字 $v$ は実素点と全ての素数を動きます。$|0|_v=0$ とし、有限素点では [完備化の定理](../../ANF/ANF9/index.md#thm-anf9-completion-field) により絶対値を $\mathbb Q_p$ に延長します。

$v_p(a)$ は非零有理数の分子に現れる $p$ の指数から分母の指数を引いた [p進付値](../../ANF/ANF9/index.md#def-anf9-p-adic-valuation) です。

例えば $a=12/25$ では実素点の対数は $\log(12/25)$、$2,3,5$ での対数はそれぞれ $-2\log2,-\log3,2\log5$ となり、合計は零です。この相殺は任意の非零有理数について成立します。

<a id="prop-bsd3-rational-product"></a>

<!-- formal-statement-start -->
> **命題（有理数の積公式）**
> 非零有理数 $a$ と、本講の実素点および全有限素点の絶対値に対して、有限個以外の因子は1であり、

$$
\prod_v |a|_v=1,\qquad \sum_v\log|a|_v=0
$$

> が成り立つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

非零有理数は $a=\pm\prod_p p^{e_p}$ と書け、非零指数は有限個です。[p進絶対値と距離](../../ANF/ANF9/index.md#def-anf9-p-adic-absolute)により

$$
\log|a|_\infty=\sum_p e_p\log p,\qquad
\log|a|_p=-e_p\log p.
$$

従って対数の和は零、指数関数を取れば積は1です。零にはこの公式を適用しません。
<!-- proof-end -->

[有理数の対数的高さ](../../EC/EC5/index.md#def-ec5-rational-height)を射影座標で扱います。射影点 $[X:Z]$ は非零座標対 $(X,Z)$ を非零定数倍で同一視したものです。具体的には

$$
[X:Z]=
\begin{cases}
[X/Z:1] & (Z\ne0),\\
[1:0] & (Z=0)
\end{cases}
$$

です。代表 $w=(X,Z)\ne(0,0)$ の各素点での最大ノルムを

$$
\|w\|_v=\max(|X|_v,|Z|_v)
$$

とします。これは曲線上の点の二座標 $(x,y)$ ではなく、$x$ 座標を射影直線上に記録する対の大きさです。

<a id="prop-bsd3-projective-local-sum"></a>

<!-- formal-statement-start -->
> **命題（有理射影高さの素点分解）**
> 任意の非零有理座標対 $w=(X,Z)$ に対し、和は有限個の非零項のみを持ち、

$$
h([X:Z])=\sum_v\log\|w\|_v
$$

> が成り立つ。左辺は既約整数座標の最大絶対値の対数である。
<!-- formal-statement-end -->

### 証明の見取り図

既約整数座標なら有限素点での最大絶対値は常に1です。代表を変えたときに生じる誤差は[有理数の積公式](#prop-bsd3-rational-product)が消します。

<!-- proof-start -->
### 証明

互いに素な整数 $a,b$ を選び、$[X:Z]=[a:b]$ とします。任意の素数 $p$ について両整数が同時に $p$ で割れることはないので、$\max(|a|_p,|b|_p)=1$ です。従って和は $\log\max(|a|,|b|)$ になります。

任意の代表は $(X,Z)=c(a,b)$（$c\in\mathbb Q^\times$）と書けます。

各項には $\log|c|_v$ が加わるだけで、[有理数の積公式](#prop-bsd3-rational-product)により全体の変化は零です。$c$ の素因数も有限個なので和の有限性が保たれます。
<!-- proof-end -->

$x=a/b$ が既約で $b>0$ なら、代表を $(x,1)$ に選ぶことで

$$
h([x:1])=\log\max(1,|x|)+\sum_{p\mid b}v_p(b)\log p.
$$

例えば $x=129/100$ では実素点が $\log(129/100)$、有限素点が $2\log2+2\log5=\log100$、合計が $\log129$ です。これはまだ倍加極限を取る前の高さであり、正規高さとは区別します。

## 2. 倍加を素点ごとに繰り返す

一般Weierstrass方程式を

$$
E:y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6
$$

とし、係数 $a_i$ は有理数、[Weierstrass判別式](../../EC/EC1/index.md#def-ec1-invariants) $\Delta\ne0$ とします。この条件は [幾何学的非特異性](../../EC/EC1/index.md#thm-ec1-discriminant-criterion) と同値です。

$E(k)$ は体 $k$ に座標を持つ曲線上の点の集合で、無限遠点 $O=[0:1:0]$ も含みます。有限点とは $O$ 以外の点です。$x(O)=[1:0]$ は曲線の射影座標そのものではなく、射影直線への $x$ 座標の値です。

$2P=P+P$ は [割線・接線による加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) で定めます。

[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) のうち、次の四つを使います。

$$
\begin{aligned}
b_2&=a_1^2+4a_2,\qquad b_4=2a_4+a_1a_3,\\
b_6&=a_3^2+4a_6,\\
b_8&=a_1^2a_6+4a_2a_6-a_1a_3a_4+a_2a_3^2-a_4^2.
\end{aligned}
$$

これらは座標変数ではなく、方程式の係数から作る量です。

倍加した点の $x$ 座標を求めるため、分子と分母を同次4次式として保持します。

$$
\begin{aligned}
N(X,Z)&=X^4-b_4X^2Z^2-2b_6XZ^3-b_8Z^4,\\
D(X,Z)&=4X^3Z+b_2X^2Z^2+2b_4XZ^3+b_6Z^4,\\
F(X,Z)&=(N(X,Z),D(X,Z)).
\end{aligned}
$$

この対は $x(2P)$ の射影座標を与えます。短い方程式 $y^2=x^3+Ax+B$ なら $b_2=0,b_4=2A,b_6=4B,b_8=-A^2$ を代入して [EC5の倍加式](../../EC/EC5/index.md#lem-ec5-height-doubling)に戻ります。

一般形も確認しましょう。$q(x)=4x^3+b_2x^2+2b_4x+b_6$ と置くと、平方完成で $(2y+a_1x+a_3)^2=q(x)$ です。$Y=y+(a_1x+a_3)/2$ と置けば $Y^2=q(x)/4$。

ここで $q'(x)=dq(x)/dx$ は係数を固定した $x$ に関する多項式の微分です。$q(x)\ne0$ なら $Y\ne0$ なので、接線の傾き $m$ は

$$
2Y m=q'(x)/4,\qquad m=\frac{q'(x)}{8Y}
$$

を満たします。実数上では $m=dY/dx$ と読み、一般の体では [割線・接線による加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) と同じく多項式の形式微分による接線の式です。

接点の $x$ 座標を $x_0$ とし、接線を $Y=mx+c$ と書いて代入すると

$$
0=x^3+(b_2/4-m^2)x^2+(b_4/2-2mc)x+b_6/4-c^2.
$$

根は $x_0,x_0,x(2P)$ です。接線の第三交点を反転しても $x$ 座標は変わらないためです。根と係数の関係から $2x_0+x(2P)=m^2-b_2/4$。$Y^2=q(x_0)/4$ を代入し、$x_0$ を $x$ と書き戻すと

$$
x(2P)=\frac{q'(x)^2}{16q(x)}-\frac{b_2}{4}-2x.
$$

分子を通分します。$q'(x)/4=3x^2+(b_2/2)x+b_4/2$ なので

$$
\begin{aligned}
q'(x)^2/16
&=9x^4+3b_2x^3+(b_2^2/4+3b_4)x^2\\
&\quad +(b_2b_4/2)x+b_4^2/4,\\
(b_2/4+2x)q(x)
&=8x^4+3b_2x^3+(b_2^2/4+4b_4)x^2\\
&\quad +(b_2b_4/2+2b_6)x+b_2b_6/4.
\end{aligned}
$$

定数項の差は $(b_4^2-b_2b_6)/4$ です。[Weierstrass不変量と判別式](../../EC/EC1/index.md#def-ec1-invariants) を定義した際の計算と同じく、

$$
\begin{aligned}
b_2b_6-b_4^2
&=(a_1^2+4a_2)(a_3^2+4a_6)-(2a_4+a_1a_3)^2\\
&=4(a_1^2a_6+a_2a_3^2+4a_2a_6-a_4^2-a_1a_3a_4)\\
&=4b_8.
\end{aligned}
$$

これを定数項へ代入し、他の次数の係数も引き算すると

$$
\frac{q'(x)^2}{16}-(b_2/4+2x)q(x)
=x^4-b_4x^2-2b_6x-b_8.
$$

$q(x)=0$ のときは接線が垂直で $2P=O$ です。判別式非零なら $q'(x)\ne0$ なので分子は非零、同次式は $[1:0]$ を与えます。$F(1,0)=(1,0)$ なので $P=O$ も扱えます。

各素点で、次の一回分の誤差を測ります。有限素点で使う [p進整数環](../../ANF/ANF9/index.md#def-anf9-p-adic-integers) は $\mathbb Z_p=\{a:|a|_p\le1\}$ です。

[単元と剰余体](../../ANF/ANF9/index.md#prop-anf9-dvr-structure) により、単元は絶対値1の元で、法 $p$ の還元は $\mathbb Z_p\to\mathbb F_p$ への写像です。特に係数がp進整数なら $N,D$ を還元して計算できます。

$$
e_v(w)=\log\|F(w)\|_v-4\log\|w\|_v.
$$

$F(cw)=c^4F(w)$ なので $e_v(cw)=e_v(w)$。これは座標対の選び方によらない量です。

<a id="lem-bsd3-local-error"></a>

<!-- formal-statement-start -->
> **補題（素点別倍加誤差の有界性）**
> 上の非特異な有理Weierstrass方程式について、各素点 $v$ ごとに定数 $C_v\ge0$ が存在し、任意の非零座標対 $w\in\mathbb Q_v^2$ に対し

$$
|e_v(w)|\le C_v
$$

> が成り立つ。係数がp進整数で $|\Delta|_p=1$ の素数では $e_p(w)=0$ と取れる。
<!-- formal-statement-end -->

### 証明の見取り図

最大絶対値が1の座標対だけを調べれば十分です。分子と分母が同時に零にならなければ、コンパクトな集合上で正の下限を取れます。良い素数では剰余体でも同時零がないため、下限と上限がともに1になります。

<!-- proof-start -->
### 証明

標数0では $Z=0$ なら $N=X^4\ne0$、$Z\ne0$ で $D=0$ なら $q(X/Z)=0$ です。

上の分子恒等式と [判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion)により $q'(X/Z)\ne0$ なので $N\ne0$ です。

任意の $w\ne0$ について、最大絶対値を持つ非零成分を $d$ とすれば $\|d^{-1}w\|_v=1$ です。従って最大ノルム1の集合に制限できます。実素点の単位最大ノルム集合は閉かつ有界でコンパクトです。

有限素点でも最大ノルム1の集合はコンパクトです。実際、任意の列から法 $p$ で二成分が一定の部分列、そこから法 $p^2$ で一定の部分列を順に選びます。

対角部分列は両成分がCauchy列で、[完備性](../../ANF/ANF9/index.md#thm-anf9-completion-field)により収束します。最大ノルムは連続なので極限も1です。有限個の剰余類しかないことは [p進整数と逆極限の同定](../../ANF/ANF9/index.md#thm-anf9-inverse-limit-isomorphism)によります。

この集合上で連続関数 $\|F(w)\|_v$ は正の最小値と有限の最大値を持ちます。対数を取った絶対値の最大で $C_v$ を選び、同次性を使えば任意の非零座標対に評価が移ります。

さらに係数がp進整数で $\Delta$ が単元とします。最大ノルム1にした座標対を法 $p$ で還元すると非零対です。$Z=0$ なら $N=X^4\ne0$。$Z\ne0$ で $p\ne2$ なら上の $q'$ と分子の議論が剰余体上でも成立します。

$p=2$ では $D(x,1)=(a_1x+a_3)^2$ です。$a_1=0$ なら $\Delta=a_3^4\ne0$ なので $D$ は非零です。$a_1\ne0$ で $D=0$ なら $x=a_3/a_1$。標数2で $b_4=a_1a_3$ を用いて

$$
\begin{aligned}
a_1^4N(a_3/a_1,1)
&=a_3^4+a_1^3a_3^3+a_1^4b_8\\
&=\Delta\ne0.
\end{aligned}
$$

最後の等号は [判別式の定義](../../EC/EC1/index.md#def-ec1-invariants) で $b_2=a_1^2,\ b_4=a_1a_3,\ b_6=a_3^2$ を代入して得ます。標数2では符号の違いも消えるので

$$
\Delta=b_2^2b_8+b_6^2+b_2b_4b_6
=a_1^4b_8+a_3^4+a_1^3a_3^3.
$$

したがってどの標数でも少なくとも一成分は単元で、$\|F(w)\|_p=1$。元の座標対へ戻しても $e_p(w)=0$ です。
<!-- proof-end -->

## 3. 局所高さとその規格化

一回の誤差を4の冪で割って足し合わせれば、各素点で倍加極限を作れます。$F^n$ は $n$ 回の合成（$F^0$ は恒等写像）とし、まず

$$
G_v(w)=\lim_{n\to\infty}4^{-n}\log\|F^n(w)\|_v
$$

と置きます。隣り合う項の差は $4^{-n-1}e_v(F^n(w))$ であり、[素点別倍加誤差の有界性](#lem-bsd3-local-error)から

$$
G_v(w)=\log\|w\|_v+
\sum_{n=0}^{\infty}4^{-n-1}e_v(F^n(w)).
$$

添字 $0$ から $m-1$ までの和は、隣接項の差が相殺して $4^{-m}\log\|F^m(w)\|_v$ になります。残りは等比級数で抑えられます。

$$
\sum_{n=m}^\infty 4^{-n-1}|e_v(F^n(w))|
\le C_v\frac{4^{-m-1}}{1-1/4}
=\frac{C_v}{3\cdot4^m}.
$$

上界は $w$ に依存しないため、非零座標対の集合で収束は一様です。また $F^n(cw)=c^{4^n}F^n(w)$ より $G_v(cw)=G_v(w)+\log|c|_v$、定義の添字をずらすと $G_v(F(w))=4G_v(w)$ です。

有限点では代表を $(x(P),1)$ に統一できるので、これを高さとして使います。ただしモデルを変えるとこの値も変わります。判別式の対数で補正した規約を併記します。

<a id="def-bsd3-local-height"></a>

<!-- formal-statement-start -->
> **定義（局所高さ）**
> 上の非特異なWeierstrass方程式と素点 $v$ に対し、$P\in E(\mathbb Q_v)\setminus\{O\}$ の補正前および判別式補正後の局所高さをそれぞれ

$$
L_v(P)=G_v((x(P),1)),\qquad
\lambda_v(P)=L_v(P)-\frac16\log|\Delta|_v
$$

> と定める。いずれもBSD規約の $H=2\widehat h$ に対応する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd3-local-height -->
**定義の確認**　$E:y^2=x^3-x$、$T=(0,0)$ を取ります。$0^2=0^3-0$ なので $T$ は曲線上の有限点です。

[Weierstrass判別式](../../EC/EC1/index.md#def-ec1-invariants) は短い形で

$$
\Delta=-16(4A^3+27B^2)=64\ne0
$$

となり、全ての $\mathbb Q_v$ 上でも非特異です。

$A=-1,B=0$ を倍加対へ入れると

$$
N=(X^2+Z^2)^2,\qquad D=4XZ(X^2-Z^2)
$$

です。従って $F(0,1)=(1,0)$、$F(1,0)=(1,0)$。$n\ge1$ で最大ノルムは常に1なので全ての素点で $G_v(0,1)=0$、従って $L_v(T)=0$ です。実素点では $\lambda_\infty(T)=-\log2$、$p=2$ では $\lambda_2(T)=\log2$、その他の素点では零となります。局所値は負でも構いません。
<!-- definition-example-end -->

一般の局所正規高さの存在・一意性と分解は Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves* (1994), Chapter VI, Theorems 1.1, 2.1 の外部定理です。本講では有理数体のWeierstrass座標について上の具体構成で収束を確かめました。同書の判別式補正済みで $\widehat h$ に対応する局所高さを2倍したものが本講の $\lambda_v$ です。

この対応を特徴づける倍加式も確認できます。$P,2P\ne O$ なら $D(x,1)=q(x)\ne0$ であり、$F(x,1)=q(x)(x(2P),1)$ なので

$$
L_v(2P)=4L_v(P)-\log|q(x)|_v.
$$

$q(x)=(2y+a_1x+a_3)^2$ を代入して補正を移すと

$$
\lambda_v(2P)=4\lambda_v(P)
-2\log|2y+a_1x+a_3|_v+\tfrac12\log|\Delta|_v.
$$

さらに $|x(P)|_v\to\infty$ とすると、同次性から

$$
G_v(x,1)=\log|x|_v+G_v(1,1/x)
$$

です。$G_v(1,1/x)\to G_v(1,0)=0$（上の一様収束と連続性による）なので

$$
\lambda_v(P)-\log|x(P)|_v\longrightarrow-\frac16\log|\Delta|_v
$$

です。これは原点近傍の対数的な発散を表します。$O$ 自体には有限の局所高さを定義しません。倍加で $O$ に到達する点も、同次座標の極限を使えば上の定義で計算できます。

## 4. 良い素数と大域和

係数がp進整数で、法 $p$ による還元が非特異であるモデルを考えます。[判別式判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion)によれば、この条件は $|\Delta|_p=1$ と同値です。この状況では曲線は $p$ で良還元を持ちます（一般のモデル選択は次講で扱います）。

<a id="prop-bsd3-good-prime"></a>

<!-- formal-statement-start -->
> **命題（良いモデルでの局所高さの公式）**
> 係数がp進整数で $|\Delta|_p=1$ のWeierstrass方程式上の有限点 $P\in E(\mathbb Q_p)$ に対し

$$
\lambda_p(P)=L_p(P)=\log\max(1,|x(P)|_p)
$$

> が成り立つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[素点別倍加誤差の有界性](#lem-bsd3-local-error)の最後の主張で、全ての非零座標対について $e_p(w)=0$ です。[局所高さの定義](#def-bsd3-local-height) に用いた第3節の級数に $w=(x(P),1)$ を代入すると全補正項が零なので $L_p(P)=\log\|(x(P),1)\|_p$。

さらに $|\Delta|_p=1$ なので判別式補正も零です。
<!-- proof-end -->

例えば $E:y^2=x^3-2$、$P=(3,5)$ なら $x(2P)=129/100$、$\Delta=-1728=-2^6 3^3$ です。$5$ では係数は整数で $5\nmid\Delta$ なので

$$
\lambda_5(P)=0,\qquad \lambda_5(2P)=2\log5.
$$

局所高さは一般には二次性を満たしません。実際ここでは $\lambda_5(2P)\ne4\lambda_5(P)$ です。大域和でのみ余分な項が消えます。

<a id="thm-bsd3-global-sum"></a>

<!-- formal-statement-start -->
> **定理（局所高さの大域和）**
> 有理数体上の非特異なWeierstrass方程式について、有限点 $P\in E(\mathbb Q)$ の局所高さは有限個の素点を除いて零であり、BSD規約の正規高さを

$$
H(P)=\sum_v L_v(P)=\sum_v\lambda_v(P)
$$

> と分解できる。
<!-- formal-statement-end -->

### 証明の見取り図

各倍加の射影高さを素点ごとに分解します。係数の分母、判別式、最初の点の分母に関係しない素数では全ての倍加誤差が零なので、有限和のままで極限を取れます。

<!-- proof-start -->
### 証明

$S$ を実素点、係数の分母に現れる素数、$\Delta$ の分子または分母に現れる素数、$x(P)$ の分母に現れる素数の集合とします。これは有限集合です。

$v\notin S$ なら $\|(x(P),1)\|_v=1$、かつ[素点別倍加誤差の有界性](#lem-bsd3-local-error)で $\|F(w)\|_v=\|w\|_v^4$ です。従って任意の $n\ge0$ で

$$
\|F^n(x(P),1)\|_v=1
$$

です。局所極限と判別式補正は共に零です。

$w=(x(P),1)$ とすると [有理射影高さの素点分解](#prop-bsd3-projective-local-sum) により

$$
4^{-n} h_x(2^nP)=\sum_{v\in S}4^{-n}\log\|F^n(w)\|_v.
$$

$2^nP=O$ となる場合も $h_x(O)=0$ と $x(O)=[1:0]$ の規約で同じ式が成立します。

有限和なので極限を項別に取れます。[EC5の正規高さの定義](../../EC/EC5/index.md#def-ec5-canonical-height)と [BSD2の2倍規約](../BSD2/index.md#thm-bsd2-parallelogram) から左辺は $H(P)$ です。

EC5の定義は整数係数の短い形で述べられていますが、BSD2第1節で一般有理モデルへの拡張を確認しています（可逆座標変換による $h_x$ の一様有界な差を $4^n$ で割る）。右辺の極限は

$$
\sum_{v\in S}L_v(P)
$$

です。

最後に $\Delta\in\mathbb Q^\times$ なので[有理数の積公式](#prop-bsd3-rational-product)で $\sum_v\log|\Delta|_v=0$。従って補正前と補正後の和は一致します。
<!-- proof-end -->

なお $H(O)=0$ は大域的には定義されていますが、有限点でない $O$ にこの局所和を直接適用してはいけません。

## 5. モデルを変えたら何が変わるか

同じ曲線でも座標の単位を変更すれば、分母や判別式が変わります。[許されるWeierstrass座標変換](../../EC/EC1/index.md#prop-ec1-admissible-change)に従い、旧座標と新座標を

$$
x=u^2x'+r,\qquad y=u^3y'+u^2sx'+t,\qquad u\ne0
$$

で結びます。ここでは $u,r,s,t$ は有理数とし、対応する点を $P,P'$ と書きます。この節で座標・係数・写像に付くプライムは新モデルを表す印で、第2節の $q'(x)=dq/dx$ のような微分ではありません。新判別式は $\Delta'=\Delta/u^{12}$ です。

<a id="thm-bsd3-model-change"></a>

<!-- formal-statement-start -->
> **定理（局所高さの座標変換則）**
> 上の有理Weierstrass座標変換で対応する有限点について、各素点 $v$ で

$$
L_v(P)=L'_v(P')+2\log|u|_v,\qquad
\lambda_v(P)=\lambda'_v(P')
$$

> が成立する。特に大域和はモデルに依存しない。
<!-- formal-statement-end -->

### 証明の見取り図

倍加は座標変換と可換です。ただし同次座標の多項式対は完全に同じではなく、共通因子 $u^6$ が現れます。反復で蓄積される共通因子を測り、判別式補正で消します。

<!-- proof-start -->
### 証明

$T(X',Z')=(u^2X'+rZ',Z')$ とし、新方程式の倍加多項式対を $F'$ と書きます。[許されるWeierstrass座標変換](../../EC/EC1/index.md#prop-ec1-admissible-change)の係数変換式

$$
ua'_1=a_1+2s,\qquad u^3a'_3=a_3+ra_1+2t
$$

を用いると

$$
2y+a_1x+a_3=u^3(2y'+a'_1x'+a'_3).
$$

この関係を平方完成した方程式に代入します。旧方程式の左辺から右辺を引いた多項式は、新方程式のそれの $u^6$ 倍なので、$y'$ の項を消去すると $x'$ の多項式恒等式

$$
q(u^2x'+r)=u^6q_{\mathrm{new}}(x')
$$

を得ます。$q_{\mathrm{new}}$ は新方程式の三次多項式です。同次化すると倍加対の第二成分は $D(Tw')=u^6D'(w')$ です。

第一成分は曲線上の有理点が何個あるかによらず、多項式として比較できます。新しい $b_2$ を $b_{2,\mathrm{new}}$ と書き、$q(u^2z+r)=u^6q_{\mathrm{new}}(z)$ の二次係数を比べると

$$
u^2b_{2,\mathrm{new}}=b_2+12r.
$$

また $z$ に関して微分すると $u^2(dq/dx)(u^2z+r)=u^6(dq_{\mathrm{new}}/dz)(z)$ です。第2節の分子恒等式に代入し、$b_2/4+2(u^2z+r)=u^2(b_{2,\mathrm{new}}/4+2z)-r$ を使うと

$$
\begin{aligned}
N(u^2z+r,1)
&=u^8\frac{(dq_{\mathrm{new}}/dz)^2}{16}\\
&\quad-u^6\{u^2(b_{2,\mathrm{new}}/4+2z)-r\}q_{\mathrm{new}}(z)\\
&=u^6\{u^2N'(z,1)+rD'(z,1)\}.
\end{aligned}
$$

同次化によって $N(Tw')=u^6(u^2N'(w')+rD'(w'))$ となります。多項式恒等式なので分母零や $Z'=0$ でも成立します。

従って $F(Tw')=u^6T F'(w')$ であり、同次4次性により帰納的に

$$
F^n(Tw')=u^{6(1+4+\cdots+4^{n-1})}T(F'^n(w')).
$$

ここで $T$ は射影直線の代表に作用する線形写像で、行列と逆写像は

$$
T=\begin{pmatrix}u^2&r\\0&1\end{pmatrix},\qquad
T^{-1}(X,Z)=((X-rZ)/u^2,Z).
$$

$u\ne0$ のため逆写像が存在します。$z=(X,Z)$ に対し、三角不等式（有限素点では [非Archimedes三角不等式](../../ANF/ANF9/index.md#prop-anf9-ultrametric)）から

$$
\|Tz\|_v\le \max(1,|u|_v^2+|r|_v)\|z\|_v
$$

です。逆写像にも同じ評価を使うと $\|z\|_v\le \max(1,(1+|r|_v)/|u|_v^2)\|Tz\|_v$ です。従って $z\ne0$ のとき $\|Tz\|_v/\|z\|_v$ は正の定数で上下から抑えられます。従ってその対数を $4^n$ で割った差は零へ収束します。さらに $6(1+4+\cdots+4^{n-1})/4^n=2(1-4^{-n})$ なので、極限から

$$
G_v(Tw')=G'_v(w')+2\log|u|_v
$$

です。$w'=(x(P'),1)$ を選べば補正前の式を得ます。補正後の差は

$$
\begin{aligned}
\lambda_v(P)-\lambda'_v(P')
&=2\log|u|_v-\tfrac16\log|\Delta/\Delta'|_v\\
&=2\log|u|_v-\tfrac{12}{6}\log|u|_v=0.
\end{aligned}
$$

補正前の大域和についても[有理数の積公式](#prop-bsd3-rational-product)で $\sum_v2\log|u|_v=0$ となります。
<!-- proof-end -->

直接例として $E:y^2=x^3-x$ で $x=4x',y=8y'$ と変換します。$u=2$、$\Delta'=1/64$、新方程式は $y'^2=x'^3-x'/16$ です。点 $(0,0)$ では旧 $L_v=0$ でした。新しい倍加対は $F'(0,1)=(1/256,0)$ なので

$$
L'_v=\tfrac14\log|1/256|_v=-2\log|2|_v.
$$

実素点の値は $-2\log2$、2進素点は $2\log2$ です。判別式補正を加えると実素点 $-\log2$、2進素点 $\log2$ に戻ります。新モデルは2進整数係数ではないため、良いモデルでの公式をそのまま当てはめることはできません。

## 6. 演習

### A1. 積公式

$a=-18/35$ の実素点および非零の有限素点の対数絶対値を列挙し、和を求めよ。

- Level: A
- ID: BSD3-A1

<!-- solution-start -->
### 詳細解答

$18=2\cdot3^2$、$35=5\cdot7$ なので[有理数の積公式](#prop-bsd3-rational-product)の計算に従って

$$
\log|a|_\infty=\log2+2\log3-\log5-\log7.
$$

有限素点 $2,3,5,7$ の値は順に $-\log2,-2\log3,\log5,\log7$。他の素点は零であり合計は零です。負号はどの絶対値にも残りません。
<!-- solution-end -->

### A2. 射影高さの分解

$x=-49/12$ とする。素点ごとの $\log\max(1,|x|_v)$ とその総和を求めよ。

- Level: A
- ID: BSD3-A2

<!-- solution-start -->
### 詳細解答

$12=2^2\cdot3$ で分子との最大公約数は1です。実素点では $\log(49/12)$、2進素点は $2\log2$、3進素点は $\log3$。

7進絶対値は $7^{-2}$ なので最大値は1、他の有限素点でも寄与は零です。[有理射影高さの素点分解](#prop-bsd3-projective-local-sum)で合計は $\log(49/12)+\log12=\log49$ です。
<!-- solution-end -->

### A3. 良い素数の分母

$E:y^2=x^3-2$ と $Q=2(3,5)$ について、$5,7$ での局所高さを求めよ。

- Level: A
- ID: BSD3-A3

<!-- solution-start -->
### 詳細解答

$E$ は整数係数で $\Delta=-2^6 3^3$ なので $5,7$ はともに判別式を割りません。[EC5の倍加式](../../EC/EC5/index.md#lem-ec5-height-doubling) で

$$
x(Q)=\frac{3^4+16\cdot3}{4(27-2)}=\frac{129}{100}
$$

を得ます。$v_5(x(Q))=-2,\ v_7(x(Q))=0$ です。[良いモデルでの局所高さの公式](#prop-bsd3-good-prime)から $\lambda_5(Q)=2\log5,\lambda_7(Q)=0$ です。
<!-- solution-end -->

### A4. 規格化と符号

$E:y^2=x^3-x$、$T=(0,0)$ について、EC5規約に対応する判別式補正済み局所高さの実素点、2進素点、全体の和を求めよ。

- Level: A
- ID: BSD3-A4

<!-- solution-start -->
### 詳細解答

[局所高さの定義](#def-bsd3-local-height)で $F(0,1)=(1,0)$ なので全 $L_v(T)=0$。$\Delta=64$ からBSD規約では $\lambda_\infty=-\log2,\lambda_2=\log2$、その他は零です。

EC5規約はBSD規約の半分なので実素点 $-\frac12\log2$、2進素点 $\frac12\log2$、総和は零です。
<!-- solution-end -->

### B1. 反復級数の誤差

一つの素点で $C_v=6$ と評価できたとする。最初の4項（添字0から3）を使った $G_v$ の誤差上界を求め、一般の打切り添字でも導出せよ。

- Level: B
- ID: BSD3-B1

<!-- solution-start -->
### 詳細解答

[素点別倍加誤差の有界性](#lem-bsd3-local-error)から各級数項の絶対値は $C_v4^{-n-1}$ 以下です。添字 $m$ 以降の総和は

$$
\sum_{n=m}^\infty C_v4^{-n-1}
=\frac{C_v4^{-m-1}}{1-1/4}
=\frac{C_v}{3\cdot4^m}.
$$

$m=4$ で $6/(3\cdot256)=1/128$ です。打切り時の対数ノルムも含めた値は $4^{-4}\log\|F^4(w)\|_v$ に一致します。
<!-- solution-end -->

### B2. 良い素点の値は二次性を持たない

$E:y^2=x^3-2$、$P=(3,5)$、$p=5$ で、第3節の局所倍加式を直接検算せよ。大域的二次性との矛盾がない理由を述べよ。

- Level: B
- ID: BSD3-B2

<!-- solution-start -->
### 詳細解答

$\lambda_5(P)=0$、$\lambda_5(2P)=2\log5$ は [良いモデルでの局所高さの公式](#prop-bsd3-good-prime)によります。$2y=10$、$|10|_5=1/5$、$|\Delta|_5=1$ なので右辺は $4\cdot0-2\log(1/5)+0=2\log5$ です。

全素点の和を取れば $\sum_v\log|10|_v=0$、$\sum_v\log|\Delta|_v=0$ は[有理数の積公式](#prop-bsd3-rational-product)で消えます。[局所高さの大域和](#thm-bsd3-global-sum)から $H(2P)=4H(P)$ が得られ、局所値の非二次性と矛盾しません。
<!-- solution-end -->

### B3. 実素点の有限位数点を計算する

$E:y^2=x^3-x$、$U=(1,0)$ について $F(1,1)$ を求め、$L_\infty(U)$ と $\lambda_\infty(U)$ を求めよ。有限素点も計算し大域和を検算せよ。

- Level: B
- ID: BSD3-B3

<!-- solution-start -->
### 詳細解答

$A=-1,B=0$ から $N(1,1)=1+2+1=4$、$D(1,1)=4(1-1)=0$。従って $F(1,1)=(4,0)$ であり、その後は $F(X,0)=(X^4,0)$ です。$n\ge1$ なら $F^n(1,1)=(4^{4^{n-1}},0)$ となり、

$$
L_v(U)=\tfrac14\log|4|_v=\tfrac12\log|2|_v.
$$

$\Delta=64$ なので [局所高さの定義](#def-bsd3-local-height)により $\lambda_v(U)=-\tfrac12\log|2|_v$。実素点は $-\frac12\log2$、2進素点は $\frac12\log2$、他は零で総和は零です。$2U=O$ なので大域高さ零と一致します。
<!-- solution-end -->

### B4. 原点での誤用

$2T=O$ となる有限点で、第3節の倍加式に $2T$ を代入して値を求めることは可能か。同次座標による計算との違いを述べよ。

- Level: B
- ID: BSD3-B4

<!-- solution-start -->
### 詳細解答

$2T=O$ より $T=-T$ です。[Weierstrass曲線上の反転](../../EC/EC2/index.md#def-ec2-inverse) により $2y(T)+a_1x(T)+a_3=0$ です。

局所倍加式の対数は零の対数となり、左辺の $\lambda_v(O)$ も定義されません。従って適用不能です。

一方 $D(x(T),1)=0$ ですが、非特異性により $N(x(T),1)\ne0$。[局所高さの定義](#def-bsd3-local-height)ではこの座標対を使い、次から $F(X,0)=(X^4,0)$ となるので有限の値

$$
L_v(T)=\frac14\log|N(x(T),1)|_v
$$

が得られます。
<!-- solution-end -->

### C1. 同じ点を別のモデルで測る

$E:y^2=x^3-x$ の $U=(1,0)$ を、$x=9x',y=27y'$ によって新モデルへ移す。新方程式と判別式、$U'$ の座標を求め、実・2進・3進素点の $L'_v(U')$ と $\lambda'_v(U')$ を計算せよ。残りの有限素点と大域和も確認せよ。

- Level: C
- ID: BSD3-C1

<!-- solution-start -->
### 詳細解答

代入して $729$ で割ると

$$
E':y'^2=x'^3-x'/81,\qquad U'=(1/9,0)
$$

です。[許されるWeierstrass座標変換](../../EC/EC1/index.md#prop-ec1-admissible-change)で $\Delta'=64/3^{12}$。B3と [局所高さの座標変換則](#thm-bsd3-model-change)より

$$
L'_v(U')=\tfrac12\log|2|_v-2\log|3|_v.
$$

実素点では $\frac12\log2-2\log3$、2進素点では $-\frac12\log2$、3進素点では $2\log3$ です。新しい判別式補正は

$$
\tfrac16\log|\Delta'|_v=\log|2|_v-2\log|3|_v.
$$

差を取ると $\lambda'_v(U')=-\frac12\log|2|_v$ となり、実素点 $-\frac12\log2$、2進素点 $\frac12\log2$、3進素点零、その他の有限素点も零です。

新モデルの同次倍加対でも検算します。$A'=-1/81$、$x'=1/9$ なので

$$
N'(x',1)=(x'^2-A')^2=(2/81)^2=4/6561,
\qquad D'(x',1)=0.
$$

従って $L'_v=\frac14\log|4/6561|_v$ で上の変換則の結果と一致します。補正前・補正後ともに和は零で、[局所高さの大域和](#thm-bsd3-global-sum)と整合します。3進素点で新モデルは整数係数ではないので、分母だけから補正済み局所値を求めることはできません。
<!-- solution-end -->

## 7. 次章へ

大域高さの計算は、実素点と有限個の素数での局所計算に分けられました。判別式が単元である整係数モデルでは局所値は分母から直接読み取れます。次講は、判別式が単元にならない素数をどのモデルで調べ、還元の形を分類するかを学びます。

## 参考文献

- Joseph H. Silverman, [*Advanced Topics in the Arithmetic of Elliptic Curves*](https://link.springer.com/book/10.1007/978-1-4612-0851-8), Springer, 1994, Chapter VI, §§1–4（局所正規高さ・大域分解・良還元時の公式）。Theorems 1.1, 2.1, 4.1。
- Joseph H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Chapter III, §2（Weierstrass方程式の加法）、Chapter VIII, §9（正規高さ）。
