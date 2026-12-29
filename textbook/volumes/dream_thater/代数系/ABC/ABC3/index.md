# ABC3 Mason–Stothers定理：標数0の多項式abc、Wronskianと重根、正標数反例

[ABC1](../ABC1/index.md) と [ABC2](../ABC2/index.md) では、整数の和と素因数の種類の関係を扱いました。整数では指数を少し大きくした評価が問題になります。一方、多項式では大きさを次数で測り、微分を使うことで、指数の緩和を要しない厳密な評価を証明できます。

## 1. 多項式のradical

以下、$K$ は体、$K[x]$ は [一変数多項式環](../../RNG/RNG4/index.md#def-rng4-polynomial-ring-degree) です。非零定数の次数は0とします。以下では非零多項式の積に対し、[積の次数公式](../../RNG/RNG4/index.md#prop-rng4-degree-product-units) を使います。体上の多項式環は [Euclid 整域](../../RNG/RNG4/index.md#cor-rng4-fx-euclidean) であり、[単項イデアル整域は一意分解整域](../../RNG/RNG3/index.md#thm-rng3-pid-implies-ufd) という結果（Euclid 整域から単項イデアル整域への [定理](../../RNG/RNG3/index.md#thm-rng3-ed-implies-pid) を経由）から、非零多項式は既約因子の積に一意に分解できます。各因子の先頭係数を1にそろえ、全体の係数を外へ出します。

ここで [単元・整除関係](../../RNG/RNG3/index.md#def-rng3-divisibility-unit-associate) と [既約元](../../RNG/RNG3/index.md#def-rng3-irreducible-prime) を多項式に適用します。体上では [次数と単元](../../RNG/RNG4/index.md#prop-rng4-degree-product-units) により非零定数だけが単元です。$K^\times=K\setminus\{0\}$ と書き、$p\mid f$ は $f=ph$ となる $h\in K[x]$ があること、$p\nmid f$ はその否定を表します。

[正整数のradical](../ABC1/index.md#def-abc1-radical) と同様に、重複する因子を一度だけ数えたいので、次の量を導入します。

<a id="def-abc3-polynomial-radical"></a>

<!-- formal-statement-start -->
> **定義（多項式のradical）**
>
> 体 $K$ 上の非零多項式を、相異なるモニック（先頭係数1の）既約多項式 $p_i$ と正整数 $m_i$ を用いて
>
$$
f=u\prod_{i=1}^r p_i^{m_i},\qquad u\in K^\times
$$
>
> と分解したとき、そのradicalを
>
$$
\operatorname{rad}(f)=\prod_{i=1}^r p_i
$$
>
> とする。$r=0$（非零定数）のときは空積1とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-abc3-polynomial-radical -->
**定義の確認**

$K=\mathbb Q$ で $f=3x^4(x-1)^2$ とします。$x,x-1$ は先頭係数1の相異なる一次多項式なので既約です。実際、二つの非単元の積なら次数は少なくとも2となり、一次式の次数1に反します。係数3は非零定数、指数4と2は正です。従ってradicalは $x(x-1)$、その次数は2です。元の次数6との差4は、二つの因子を一度ずつ残して除いた次数 $(4-1)+(2-1)=4$ に一致します。非零定数3ならradicalは1です。
<!-- definition-example-end -->

複素数係数なら既約因子は一次なので、radicalの次数は相異なる根の個数です。一般の体では既約因子の次数を足す量として扱います。

## 2. 微分が重複度を一つ減らす

[形式微分・根の重複度](../../FLD/FLD2/index.md#def-fld2-formal-diff-multiplicity) で導入した多項式の形式微分は、$f=\sum_{j=0}^n a_j x^j$ に対し

$$
f'=\sum_{j=1}^n ja_jx^{j-1}
$$

と計算する操作です。プライム $'$ は変数 $x$ に関する形式微分を表し、係数 $a_j$ は固定します。

微分が0となる定数も含め、零多項式には次数を割り当てず、次数比較は非零な項についてだけ行います。

ここで整数 $j$ は体の中で $1$ を $j$ 回加えた元です。[標数の定義](../../FLD/FLD3/index.md#def-fld3-characteristic-prime-field-finite-field) により、すべての正整数 $j$ が体の中で非零になる体が標数0の体です（例えば $\mathbb Q,\mathbb R,\mathbb C$）。標数0では非定数多項式の微分の次数はちょうど1下がり、微分が0なら定数です。

[形式微分の積の微分則](../../FLD/FLD2/index.md#lem-fld2-formal-diff-product) は単項式について $(x^i x^j)'=(i+j)x^{i+j-1}$ と両辺を計算して一致を確認し、係数を掛けて全項について加えることで得られます。従って $(p^m)'=mp^{m-1}p'$ です。

[最大公約元](../../RNG/RNG3/index.md#def-rng3-gcd-bezout) は両方を割り、どの公約元でも割り切れる元です。非零な入力があれば、先頭係数を1にそろえて一意に選べるので、この代表を $\gcd(f,g)$ と書きます。特に $\gcd(f,0)$ は $f$ をモニックにしたものです。$\gcd(f,g)=1$ のとき互いに素といいます。

<a id="lem-abc3-repeated-factor"></a>

<!-- formal-statement-start -->
> **補題（微分による重複因子の減少）**
>
> $K$ を標数0の体、$f\in K[x]$ を非零多項式とする。最大公約元（先頭係数を1に正規化したもの）を取ると
>
$$
\gcd(f,f')=f/(u\operatorname{rad}(f)),
$$
>
> ただし $u$ は $f$ の先頭係数である。
<!-- formal-statement-end -->

例えば $f=x^3(x-1)^2$ なら

$$
f'=x^2(x-1)(5x-3)
$$

です。$5x-3$ は $x,x-1$ のいずれでも割れません（$x=0,1$ でそれぞれ $-3,2$）。共通因子は $x^2(x-1)$ であり、各指数が一つずつ減っています。

<!-- proof-start -->
### 証明

既約因子 $p$ の $f$ における指数を $m\ge1$ とし、$f=p^m h$、$p\nmid h$ と書きます。積の微分則から

$$
f'=p^{m-1}(mp'h+ph').
$$

標数0では $m\ne0$ で、非定数の $p$ に対し $p'\ne0$ かつ $\deg p'<\deg p$ です。よって $p\nmid p'$ です。既約元は素元であること（[単項イデアル整域での既約元と素元](../../RNG/RNG3/index.md#thm-rng3-pid-irreducible-prime)）により $p\nmid mp'h$ です。一方 $p\mid ph'$ ですから、和 $mp'h+ph'$ は $p$ で割れません。従って $f'$ の $p$ の指数はちょうど $m-1$ です。

$f$ と $f'$ の最大公約元では各指数の小さい方を取るので、モニックにそろえれば積 $\prod_i p_i^{m_i-1}$ になります。非零定数なら $f'=0$、モニック最大公約元は1であり、同じ式が成立します。
<!-- proof-end -->

## 3. 二つの微分を組み合わせる

$a+b=c$ と書くと $a'+b'=c'$ です。単に微分するだけでは全ての因子を一つの式に集められません。そこで [ODE2のWronskian](../../../解析系/ODE/ODE2/index.md#def-ode2-wronskian) を二関数の場合に振り返ります。値を上段、微分を下段に並べた2行2列の行列式は

$$
\det\begin{pmatrix}a&b\\a'&b'\end{pmatrix}=ab'-a'b
$$

です。この計算は任意の体上の形式微分にも適用できます。列はそれぞれ一つの多項式とその形式微分を表し、ここで使うのは行列式の計算そのものです。ODEの解空間や初期値の仮定は必要としません。

<a id="def-abc3-wronskian"></a>

<!-- formal-statement-start -->
> **定義（二多項式のWronskian）**
>
> 体 $K$ 上の多項式 $a,b$ に対し、本講では符号を次の順に取る。
>
$$
W(a,b)=ab'-a'b.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-abc3-wronskian -->
**定義の確認**

$\mathbb Q[x]$ の $a=x^2,b=1-x^2$ に対し $a'=2x,b'=-2x$ です。定義の第一項は $-2x^3$、第二項は $2x-2x^3$ なので

$$
W(a,b)=-2x^3-(2x-2x^3)=-2x.
$$

二つの積の最高次項が打ち消し合います。順序を逆にすると符号も逆になります。
<!-- definition-example-end -->

$a+b=c$ のとき、$c'=a'+b'$ を代入すれば

$$
ac'-a'c=ab'-a'b,
$$

$$
cb'-c'b=ab'-a'b
$$

です。例えば第一式の左辺に $c=a+b$ と $c'=a'+b'$ を入れると

$$
a(a'+b')-a'(a+b)=ab'-a'b
$$

となります。第二式でも $(a+b)b'-(a'+b')b=ab'-a'b$ です。この三通りの表示が、$a,b,c$ 全ての重複因子を一つの非零多項式に集める鍵です。

<a id="thm-abc3-mason-stothers"></a>

<!-- formal-statement-start -->
> **定理（Mason–Stothers定理）**
>
> $K$ を標数0の体とする。非零多項式 $a,b,c\in K[x]$ が $a+b=c$ を満たし、二つずつ互いに素（どの二つのモニック最大公約元も1）で、少なくとも一つが非定数であるとする。このとき
>
$$
\max(\deg a,\deg b,\deg c)
\le \deg\operatorname{rad}(abc)-1.
$$
<!-- formal-statement-end -->

この定理は、重複因子を集めた積がWronskianを割ることによる次数の下界と、Wronskianの二項の次数の上界を比較するものです。最大次数を持つ多項式を避けて二つを選べることが、結論の最大値に対応します。

<!-- proof-start -->
### 証明

まず $W=W(a,b)$ が非零であることを示します。もし $ab'=a'b$ なら $a\mid a'b$ です。$a,b$ は互いに素なので [Bézout 等式](../../RNG/RNG3/index.md#thm-rng3-euclidean-algorithm) から $sa+tb=1$ となる多項式 $s,t$ が存在します。これに $a'$ を掛けると

$$
a'=sa a'+tb a'.
$$

右辺の両項が $a$ で割れるため $a\mid a'$。もし $a$ が非定数なら $a'\ne0$ で $\deg a'<\deg a$ に反します。従って $a$ は非零定数です。すると $ab'=0$ より $b'=0$、標数0なので $b$ も定数です。$c=a+b$ も定数となり仮定に反します。

次に各 $f=a,b,c$ に対し、先頭係数を $u_f$ として

$$
D_f=\frac{f}{u_f\operatorname{rad}(f)}
$$

と置きます。[微分による重複因子の減少](#lem-abc3-repeated-factor) により $D_f$ は $f,f'$ の双方を割ります。

[二多項式のWronskian](#def-abc3-wronskian) の三通りの表示から、$D_a,D_b,D_c$ はそれぞれ $W$ を割ります。例えば $D_c$ は $c,c'$ を割るので、$ac'-a'c$ の両項を割ります。

元の三多項式が二つずつ互いに素だから、三つの $D_f$ も二つずつ互いに素です。一意分解で各既約因子の指数を比較すれば、その積が $W$ を割ります。

$$
D_aD_bD_c\mid W.
$$

互いに素性から $\operatorname{rad}(abc)=\operatorname{rad}(a)\operatorname{rad}(b)\operatorname{rad}(c)$ です。$S=\deg a+\deg b+\deg c$、$R=\deg\operatorname{rad}(abc)$ と書けば

$$
\deg(D_aD_bD_c)=S-R\le\deg W.
$$

一方、$f'$ が非零なら $\deg f'=\deg f-1$ です。$W=ab'-a'b$ の非零な項の次数は高々 $\deg a+\deg b-1$ なので、和の次数もこの値以下です。従って

$$
S-R\le\deg W\le\deg a+\deg b-1.
$$

両端から $\deg a+\deg b$ を引いて $\deg c\le R-1$ を得ます。表示 $ac'-a'c$ では同様に非零な各項の次数は高々 $\deg a+\deg c-1$ なので $\deg b\le R-1$ です。表示 $cb'-c'b$ では $\deg W\le\deg c+\deg b-1$ なので $\deg a\le R-1$ です。三つを合わせれば主張が従います。
<!-- proof-end -->

例えば $a=x^2,b=1-x^2,c=1$ では $abc$ の相異なる因子は $x,x-1,x+1$ であり、最大次数2は $3-1=2$ と一致します。定理の $-1$ は実際に達成されます。

## 4. 標数0を落とすと何が壊れるか

素数 $p$ に対し、整数を $p$ で割った余りからなる体 $\mathbb F_p$ を考えます。この体では $p$ 回の1の和が0です。この状況を標数 $p$ といいます。

$\mathbb F_p[x]$ で

$$
x^p+(1-x)^p=1
$$

です。実際、二項展開の中間係数 $\binom pj$（$1\le j<p$）は $p$ で割れ、$(1-x)^p=1-x^p$ となります（$p=2$ では $-1=1$ です）。三多項式は二つずつ互いに素です。[多項式のradical](#def-abc3-polynomial-radical) は $x(x-1)$ で次数2ですが、最大次数は $p>1$ です。

ここでは $(x^p)'=px^{p-1}=0$、$((1-x)^p)'=0$ なのでWronskianも0です。非零な多項式の次数比較に帰着できず、重複因子の減少も成立しません。これは標数0の仮定が単なる便宜ではないことを示します。

## 演習

<a id="ex-abc3-a01"></a>

### ABC3-A01

- Level: A

$\mathbb Q[x]$ で $f=-2x^5(x+2)^3$ のradicalと次数を求めてください。

<!-- solution-start -->
**詳細解答**

$x,x+2$ は相異なるモニック一次式で、係数 $-2$ は単元です。[多項式のradical](#def-abc3-polynomial-radical) は $x(x+2)$、次数2です。元の次数は $5+3=8$ で、除かれた次数は6です。
<!-- solution-end -->

<a id="ex-abc3-a02"></a>

### ABC3-A02

- Level: A

$\mathbb Q[x]$ で $f=(x-2)^4(x+1)$ とします。微分を因数分解し、モニック最大公約元を求めてください。

<!-- solution-start -->
**詳細解答**

[形式微分の積の微分則](../../FLD/FLD2/index.md#lem-fld2-formal-diff-product) から

$$
f'=4(x-2)^3(x+1)+(x-2)^4
=(x-2)^3(5x+2).
$$

$5x+2$ は $x=2,-1$ でそれぞれ12、$-3$ となるので、いずれの一次因子も含みません。従って $\gcd(f,f')=(x-2)^3$ であり、[微分による重複因子の減少](#lem-abc3-repeated-factor) と一致します。
<!-- solution-end -->

<a id="ex-abc3-a03"></a>

### ABC3-A03

- Level: A

$\mathbb Q[x]$ で $a=x,b=1-x,c=1$ とします。Wronskianと定理の両辺を計算してください。

<!-- solution-start -->
**詳細解答**

$a'=1,b'=-1$ なので [Wronskian](#def-abc3-wronskian) は $-x-(1-x)=-1$ です。$a,b$ の根は0と1で異なり、$c$ は単元です。従って定理の仮定を満たします。radicalは $x(x-1)$ で次数2、最大次数は1です。[Mason–Stothers定理](#thm-abc3-mason-stothers) の等号が成り立ちます。
<!-- solution-end -->

<a id="ex-abc3-a04"></a>

### ABC3-A04

- Level: A

$\mathbb F_3[x]$ で $a=x^3,b=(1-x)^3,c=1$ を展開し、標数0の場合の次数評価に反することを確認してください。

<!-- solution-start -->
**詳細解答**

$b=1-3x+3x^2-x^3=1-x^3$ だから $a+b=1$ です。$b(0)=1$ なので $x$ を共通因子に持たず、$c$ は単元です。radicalは $x(x-1)$、次数2です。最大次数3は $2-1=1$ を超えます。また $a'=3x^2=0,b'=-3x^2=0$ なので [Wronskian](#def-abc3-wronskian) も0です。
<!-- solution-end -->

<a id="ex-abc3-b01"></a>

### ABC3-B01

- Level: B

$a=x^3,b=1-x^3,c=1$ を $\mathbb Q[x]$ で考え、重複因子の積とWronskianを求めて定理の等号を確認してください。

<!-- solution-start -->
**詳細解答**

$b=-(x-1)(x^2+x+1)$ で、二次因子は $x^2+x+1=(x+1/2)^2+3/4$ と書けるため有理根を持たず、[2次・3次多項式の既約判定](../../RNG/RNG4/index.md#prop-rng4-degree23-root) により既約です。三つの既約因子は相異なり、$a,b$ は互いに素です。radicalは $x(x-1)(x^2+x+1)$ で次数4です。$D_a=x^2,D_b=D_c=1$ です。[Wronskian](#def-abc3-wronskian) は

$$
W=x^3(-3x^2)-3x^2(1-x^3)=-3x^2.
$$

$D_aD_bD_c=x^2$ は確かに $W$ を割ります。最大次数3は $4-1$ と一致します。
<!-- solution-end -->

<a id="ex-abc3-b02"></a>

### ABC3-B02

- Level: B

標数0で $a,b$ が非零で互いに素、$W(a,b)=0$ なら両者が定数であることを、微分とBézout等式を用いて証明してください。

<!-- solution-start -->
**詳細解答**

[Wronskianの定義](#def-abc3-wronskian) から $ab'=a'b$ です。[Bézout 等式](../../RNG/RNG3/index.md#thm-rng3-euclidean-algorithm) により $sa+tb=1$ となる $s,t$ があり、

$$
a'=sa a'+tb a'=a(sa'+tb')
$$

となります。従って $a\mid a'$。非定数なら $a'\ne0$ で次数が下がるため矛盾です。$a$ が非零定数なら $a'=0$ なので $ab'=0$、従って $b'=0$ です。標数0で微分が0の多項式は定数なので $b$ も定数です。
<!-- solution-end -->

<a id="ex-abc3-b03"></a>

### ABC3-B03

- Level: B

$\mathbb Q[x]$ で $a=x^m,b=1-x^m,c=1$（$m\ge1$）が定理の等号例になることを示してください。

<!-- solution-start -->
**詳細解答**

$b(0)=1$ だから $a,b$ は互いに素、$c$ は単元です。微分は

$$
b'=-mx^{m-1}
$$

です。$m=1$ なら $b'$ は非零定数です。$m>1$ なら $b'$ のモニック既約因子は $x$ だけですが、$x\nmid b$ です。従って $\gcd(b,b')=1$ です。

[微分による重複因子の減少](#lem-abc3-repeated-factor) から $b$ の全ての既約因子の指数は1です。よってradicalの次数は $a$ の1と $b$ の $m$ を合わせた $m+1$ です。

最大次数は $m$ で [Mason–Stothers定理](#thm-abc3-mason-stothers) の等号となります。
<!-- solution-end -->

<a id="ex-abc3-c01"></a>

### ABC3-C01

- Level: C

標数0の体 $K$ 上の非零多項式 $a,b,c\in K[x]$ が $a+b=c$ を満たすとします。$g=\gcd(a,b)$ をモニックに選び、$A=a/g,B=b/g,C=c/g$ と置きます。共通因子を除いた三多項式が全て定数ではない場合、次の評価を証明してください。

$$
\max(\deg a,\deg b,\deg c)
\le\deg g+\deg\operatorname{rad}(ABC)-1.
$$

共通因子を除いた後が全て定数の場合の反例も示してください。

<!-- solution-start -->
**詳細解答**

$g\mid a,b$ なので $g\mid c$、従って $A,B,C$ は非零多項式で $A+B=C$ です。

もし既約因子 $p$ が $A,B$ をともに割るなら $gp$ が $a,b$ をともに割り、最大公約元の選び方に反します。

もし $p$ が $A,C$ を割れば $B=C-A$ を割り、$B,C$ の場合は $A=C-B$ を割ります。従って二つずつ互いに素です。

非定数があるので [Mason–Stothers定理](#thm-abc3-mason-stothers) を適用して

$$
\max(\deg A,\deg B,\deg C)
\le\deg\operatorname{rad}(ABC)-1.
$$

[積の次数公式](../../RNG/RNG4/index.md#prop-rng4-degree-product-units) により $\deg a=\deg g+\deg A$ であり、$b,c$ についても積の次数を足せば $\deg b=\deg g+\deg B,\deg c=\deg g+\deg C$ です。最大値に $\deg g$ を加えて目的の評価を得ます。

$a=b=x^2,c=2x^2$ を $\mathbb Q[x]$ で考えると、$g=x^2$、$(A,B,C)=(1,1,2)$ です。radicalは1で次数0、右辺は $2+0-1=1$、左辺は2です。従って非定数の仮定を落とせません。
<!-- solution-end -->

次講では、この評価を冪の方程式に代入し、有理関数の零点と極の重複度を幾何的に数えます。
