# DIOG27 Taylor jet・Hasse微分・算術p-derivation

## 1. 二つの有限精度

前講では [Witt座標と整数剰余類の変換](../DIOG26/index.md#thm-diog26-coordinate-conversion) により、整数を法 $p^n$ で見るときの桁を調べました。今度は関数を点の近くで見るとき、どの情報を残すかを考えます。

たとえば整数係数多項式 $f(X)=X^3$ について、点 $a$ からの変位を新しい変数 $T$ と書けば

$$
f(a+T)=a^3+3a^2T+3aT^2+T^3.
$$

$T^2$ 以上を捨てれば値と一次の変化だけが残ります。これが変位の次数で測る有限精度です。これに対し、算術では素数 $p$ による合同を精度とし、$p$ 乗とそれを近似する環準同型との差を調べます。二つの操作はどちらも高次の情報を作りますが、積の規則が異なります。

## 2. 変位を形式変数として扱う

以下 $R$ は単位元付き[可換環](../../RNG/RNG1/index.md#def-rng1-ring)です。[一変数多項式環](../../RNG/RNG4/index.md#def-rng4-polynomial-ring-degree) の多項式 $f(X)$ に $X=a+T$ を代入し、$T^{m+1}$ の倍数を同じものとみなします。剰余環 $R[T]/(T^{m+1})$ の各元は次数 $m$ 以下の多項式で一意に表せます。

実際、高次項を捨てれば代表が得られ、次数 $m$ 以下の二つの代表の差が $T^{m+1}$ の倍数なら、その差の全係数が零です。

<a id="def-diog27-taylor-jet"></a>

<!-- formal-statement-start -->
> **定義（Taylor jet）**
>
> 単位元付き可換環 $R$、$a\in R$、整数 $m\ge0$ に対して、$f\in R[X]$ の点 $a$ における $m$ 次 Taylor jet を

$$
J_a^m(f)=f(a+T)\bmod T^{m+1}
\in R[T]/(T^{m+1})
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog27-taylor-jet -->
**定義の確認**：$R=\mathbb Z$、$a=2$、$m=2$、$f=X^3$ のとき $(2+T)^3=8+12T+6T^2+T^3$ です。

最後の項は $T^3$ の倍数なので、剰余環の代表 $8+12T+6T^2$ が求める情報です。$m=1$ にすると $6T^2$ も捨てられます。
<!-- definition-example-end -->

各次数の係数を取り出す操作に名前を付けます。通常の形式微分 $f'=df/dX$ は変数 $X$ に関する操作で、係数 $c_i$ を固定して単項式 $c_iX^i$ を $ic_iX^{i-1}$ に写します。定数項の微分は零です。$f^{(k)}$ はこの操作を $k$ 回繰り返したもの（$k=0$ では $f$ 自身）です。

[標数](../../FLD/FLD3/index.md#def-fld3-characteristic-prime-field-finite-field) $p$（$p\cdot1_R=0$ となる最小の正整数が素数 $p$）では $p!$ が零になるため、高階微分を階乗で割って係数を復元できません。変位 $T$ の係数そのものを使えば割り算が不要です。$D^{[k]}$ の角括弧は通常の反復微分とは異なる操作であることを表します。

<a id="def-diog27-hasse"></a>

<!-- formal-statement-start -->
> **定義（Hasse微分）**
>
> 単位元付き可換環 $R$ と多項式 $f(X)=\sum_{i=0}^{d}c_iX^i\in R[X]$ に対し、非負整数 $k$ 番目の Hasse微分を

$$
D^{[k]}f(X)=\sum_{i=k}^{d}\binom{i}{k}c_iX^{i-k}
$$

> とする。$k>d$ なら空和を零とする。整数の二項係数は $R$ の単位元の整数倍として作用する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog27-hasse -->
**定義の確認**：$R=\mathbb F_3=\mathbb Z/3\mathbb Z$、$f=X^3+2X$ とします。定義の二項係数を各単項式に適用し、整数係数を法3で還元すると、

$$
D^{[0]}f=f,\qquad D^{[1]}f=3X^2+2=2,
$$

$$
D^{[2]}f=3X=0,\quad D^{[3]}f=1,\quad D^{[4]}f=0
$$

です。最後の式は $k>d=3$ の空和に対応します。

一次の情報だけでは $X^3$ の変化が見えませんが、三次の係数には残ります。
<!-- definition-example-end -->

<a id="thm-diog27-hasse-rules"></a>

<!-- formal-statement-start -->
> **定理（Hasse微分の展開・積則）**
>
> 単位元付き可換環 $R$、$f,g\in R[X]$ と整数 $k\ge0$ に対し、

$$
f(X+T)=\sum_{k\ge0}D^{[k]}f(X)T^k,
$$

$$
D^{[k]}(fg)=\sum_{i=0}^{k}D^{[i]}f\,D^{[k-i]}g.
$$

> 最初の和は有限和である。通常の形式微分を $f'$ とすると $D^{[1]}f=f'$ で、$f^{(k)}=k!D^{[k]}f$ が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

単項式ごとの二項展開で係数を求め、積の係数は二つの次数の和が指定された次数になる項だけ集めます。

<!-- proof-start -->
### 証明

[二項定理](../../../計算系/COMB/COMB2/index.md#thm-comb2-binomial-theorem) により各項 $c_i(X+T)^i$ を展開すると $\sum_{k=0}^i c_i\binom{i}{k}X^{i-k}T^k$ です。全ての $i$ について加え、$T^k$ の係数を集めると定義の和になります。

次に $(fg)(X+T)=f(X+T)g(X+T)$ にこの展開を代入します。右辺の積は

$$
\sum_{i,j\ge0}D^{[i]}f(X)D^{[j]}g(X)T^{i+j}.
$$

$T^k$ の係数に寄与するのは $i+j=k$ の項だけなので積則を得ます。

通常の形式微分は $c_iX^i$ を $ic_iX^{i-1}$ に写します。$k$ 回繰り返すと $i\ge k$ の項の係数は $i(i-1)\cdots(i-k+1)c_i=k!\binom{i}{k}c_i$、$i<k$ の項は零です。

$k=0$ では恒等操作です。従って主張が成立し、$k=1$ の場合も得られます。
<!-- proof-end -->

[Hasse微分の展開・積則](#thm-diog27-hasse-rules) から $J_a^m(f)=\sum_{k=0}^mD^{[k]}f(a)T^k$ です。たとえば標数3では $X^3$ の通常の形式微分は零ですが、展開は $a^3+T^3$ となります。階乗で割れない環でも高次の係数は失われません。

## 3. 変数を置き換える

$X=g(Y)$ と書いて別の座標 $Y$ で多項式を見ます。点 $b$ の周りでは $g(b+T)$ の定数項 $g(b)$ と、そこからの変位を分離するのが重要です。

<a id="thm-diog27-taylor-substitution"></a>

<!-- formal-statement-start -->
> **定理（Taylor jetの置換則）**
>
> 単位元付き可換環 $R$、$f,g\in R[X]$、$b\in R$、整数 $m\ge0$ とする。$a=g(b)$、$U=g(b+T)-a$ と置くと

$$
J_b^m(f\circ g)=
\sum_{k=0}^m D^{[k]}f(a)U^k\bmod T^{m+1}.
$$

> 特に $m=2$ では一次係数と二次係数はそれぞれ

$$
D^{[1]}f(a)D^{[1]}g(b),
$$

$$
D^{[1]}f(a)D^{[2]}g(b)
+D^{[2]}f(a)(D^{[1]}g(b))^2
$$

> である。
<!-- formal-statement-end -->

### 証明の見取り図

外側の多項式を点 $a$ で展開し、内側の変位を代入します。変位の定数項が零であるため、高次の項を安全に捨てられます。

<!-- proof-start -->
### 証明

[Hasse微分の展開・積則](#thm-diog27-hasse-rules) により $f(a+U)=\sum_{k\ge0}D^{[k]}f(a)U^k$ です。$g(b)=a$ なので $U$ の定数項は零、従って $U=TV$ と書けます。

$k>m$ なら $U^k=T^kV^k$ は $T^{m+1}$ の倍数です。残る項が主張の式です。

$m=2$ の場合、$u_i=D^{[i]}g(b)$ と置くと $U\equiv u_1T+u_2T^2$、$U^2\equiv u_1^2T^2\pmod{T^3}$ です。外側の展開の $k=0,1,2$ に代入すると

$$
f(a)+D^{[1]}f(a)u_1T+
(D^{[1]}f(a)u_2+D^{[2]}f(a)u_1^2)T^2
$$

が残ります。
<!-- proof-end -->

例えば $f=X^2$、$g=X+X^2$、$b=1$ を整数環で考えると $a=2$、$u_1=3$、$u_2=1$ です。

一次係数は $4\cdot3=12$、二次係数は $4\cdot1+1\cdot9=13$。直接 $(2+3T+T^2)^2$ を展開しても $4+12T+13T^2$ が得られます。

## 4. 算術における一次の変化

ここから $p$ は素数とします。整数 $z$ について $z^p\equiv z\pmod p$ です。これは法 $p$ での二項展開 $(z+1)^p\equiv z^p+1$ と $0^p=0$ から、剰余類 $0,\ldots,p-1$ について帰納的に得られます。

そこで $(z-z^p)/p$ を計算すれば、法 $p$ で捨てた差を一段高い精度で見られます。一般の環では恒等写像が $p$ 乗と合同とは限りません。

$p$ 乗と法 $p$ で一致する単位元付き環自己準同型を Frobenius持ち上げと呼び、$\phi$ と書きます。

$C_p(A,B)=(A^p+B^p-(A+B)^p)/p$ は整数係数多項式です。実際、両端の項を消すと係数は $-\binom p i/p$（$1\le i<p$）です。

[二項係数の計数公式](../../../計算系/COMB/COMB2/index.md#thm-comb2-binomial-count) で整数となる $\binom p i$ の分母 $i!(p-i)!$ は $p$ で割れず、分子 $p!$ は $p$ で割れるため、この商は整数です。[長さ2・3のWitt演算公式](../DIOG23/index.md#prop-diog23-low-operations) に現れた加法補正と同じ式です。従って任意の環で評価できます。

<a id="def-diog27-p-derivation"></a>

<!-- formal-statement-start -->
> **定義（算術p-derivation）**
>
> 素数 $p$、単位元付き可換環 $R$ に対し、写像 $\delta:R\to R$ が次を満たすとき算術p-derivationという。任意の $x,y\in R$ に対し

$$
\delta(0)=\delta(1)=0,
$$

$$
\delta(x+y)=\delta(x)+\delta(y)+C_p(x,y),
$$

$$
\delta(xy)=x^p\delta(y)+y^p\delta(x)+p\delta(x)\delta(y).
$$

> ここで $C_p(X,Y)=-\sum_{i=1}^{p-1}(\binom p i/p)X^iY^{p-i}$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog27-p-derivation -->
**定義の確認**：$R=\mathbb Z$、$p=2$ とし、$\delta(x)=(x-x^2)/2$ とします。連続する整数の積 $x(1-x)$ は偶数なので値は整数です。0と1で零になり、

$$
\delta(x+y)-\delta(x)-\delta(y)=-xy=C_2(x,y).
$$

また $x^2\delta(y)+y^2\delta(x)+2\delta(x)\delta(y)$ に定義式を代入して分母を2にそろえると、分子は

$$
x^2(y-y^2)+y^2(x-x^2)+(x-x^2)(y-y^2)
=xy-x^2y^2.
$$

従って積則も成立します。例えば $\delta(2)=-1$、$\delta(3)=-3$、$\delta(6)=-15$ で、積則の右辺は $-12-9+6=-15$ です。
<!-- definition-example-end -->

<a id="thm-diog27-frobenius-lift"></a>

<!-- formal-statement-start -->
> **定理（算術p-derivationとFrobenius持ち上げ）**
>
> 素数 $p$、単位元付き可換環 $R$ とする。算術p-derivation $\delta$ に対し $\phi(x)=x^p+p\delta(x)$ は単位元を保つ環自己準同型で、$\phi(x)\equiv x^p\pmod{pR}$ を満たす。
>
> 逆に $p$ 倍写像 $R\to R$ が単射であるとき、この合同を満たす任意の単位元付き環自己準同型 $\phi$ に対して

$$
\delta(x)=\frac{\phi(x)-x^p}{p}
$$

> が一意な算術p-derivationを定める。商は $R$ の中の一意な元を意味する。
<!-- formal-statement-end -->

### 証明の見取り図

加法の補正は二項展開の混合項を打ち消します。積の補正は $x^p+p\delta(x)$ と $y^p+p\delta(y)$ の積を展開した全項に対応します。逆向きでは $p$ 倍の単射性で約分します。

<!-- proof-start -->
### 証明

$\phi(0)=0$、$\phi(1)=1$ です。定義の加法則を代入すると

$$
\phi(x+y)=(x+y)^p+p\delta(x)+p\delta(y)+pC_p(x,y)
=\phi(x)+\phi(y).
$$

積についても

$$
\phi(xy)=x^py^p+p x^p\delta(y)+p y^p\delta(x)
+p^2\delta(x)\delta(y)
$$

で、これは $(x^p+p\delta(x))(y^p+p\delta(y))$ に等しいです。合同は定義から得られます。

逆向きでは合同により $\phi(x)-x^p\in pR$ です。$p$ 倍の単射性により商は存在して一意です。$\phi(0)=0$ と $\phi(1)=1$ から $\delta(0)=\delta(1)=0$。加法について

$$
p\delta(x+y)=\phi(x)+\phi(y)-(x+y)^p
=p(\delta(x)+\delta(y)+C_p(x,y)).
$$

積について

$$
p\delta(xy)=\phi(x)\phi(y)-x^py^p
=p(x^p\delta(y)+y^p\delta(x)+p\delta(x)\delta(y)).
$$

いずれも両辺の $p$ 倍を取り除けるので定義の恒等式が成立します。
<!-- proof-end -->

単射性の役割は重要です。例えば $R=\mathbb F_p$ では $pR=0$ なので商を一意に復元できません。実際この環には算術p-derivationは存在しません。

$\phi$ が恒等写像であるにもかかわらず、加法則を $p$ 個の1に反復適用すると矛盾します。具体的に、整数環上の写像を

$$
\delta_{\mathbb Z}(j)=(j-j^p)/p
$$

とします。$j=0$ から加法則を使って

$$
\delta(j\cdot1_R)=\delta_{\mathbb Z}(j)\cdot1_R
$$

が帰納的に成立します。ここで用いるのは [算術p-derivation](#def-diog27-p-derivation) の定義です。帰納段階では、その加法の恒等式に $x=j\cdot1_R$、$y=1_R$ を代入します。整数環で

$$
\delta_{\mathbb Z}(j)+C_p(j,1)
=\frac{j-j^p+j^p+1-(j+1)^p}{p}
=\delta_{\mathbb Z}(j+1)
$$

です。補正は整数係数多項式なので、$R$ でも同じ帰納式が成り立ちます。

$j=p$ では左辺は $\delta(0)=0$、右辺は $1-p^{p-1}=1$（$R$ の中での等式）です。

## 5. 算術座標を置き換える

整数係数多項式を環 $R$ の元 $x$ に評価するとき、環自己準同型は整数係数を固定します。これを使って変数の算術p-derivationを知っているときの合成を計算できます。

<a id="prop-diog27-arithmetic-substitution"></a>

<!-- formal-statement-start -->
> **命題（算術p-derivationの置換則）**
>
> 素数 $p$、$p$ 倍写像が単射な単位元付き可換環 $R$、算術p-derivation $\delta$、$x\in R$、$f\in\mathbb Z[X]$ とする。$\delta(x)=u$ と置くと

$$
\delta(f(x))=\frac{f(x^p+pu)-f(x)^p}{p}.
$$

> さらに右辺は次の整数係数多項式で評価できる。

$$
\delta(f(x))=Q_f(x)+
\sum_{k\ge1}p^{k-1}D^{[k]}f(x^p)u^k,
$$

$$
Q_f(X)=\frac{f(X^p)-f(X)^p}{p}\in\mathbb Z[X].
$$
<!-- formal-statement-end -->

### 証明の見取り図

Frobenius持ち上げは評価と可換です。$x^p$ から $pu$ だけずれた値でHasse展開を使い、各項を $p$ で割ります。

<!-- proof-start -->
### 証明

[算術p-derivationとFrobenius持ち上げ](#thm-diog27-frobenius-lift) により $\phi(f(x))=f(\phi(x))=f(x^p+pu)$ です。定義の関係式を使って第一式を得ます。

整数係数を法 $p$ に還元すれば、二項係数の整除により有限和の $p$ 乗は各項の $p$ 乗の和となり、係数 $c$ も $c^p\equiv c\pmod p$ です。

よって $f(X)^p\equiv f(X^p)\pmod p$ で $Q_f$ の係数は整数です。

[Hasse微分の展開・積則](#thm-diog27-hasse-rules) を $X=x^p,T=pu$ で評価すると

$$
f(x^p+pu)=f(x^p)+\sum_{k\ge1}p^kD^{[k]}f(x^p)u^k.
$$

ここから $f(x)^p$ を引いて $p$ 倍の単射性を使うと第二式になります。
<!-- proof-end -->

たとえば $p=2$、$f=X+1$ では $Q_f(X)=-X$、$D^{[1]}f=1$ なので $\delta(x+1)=u-x$ です。

$f=X^2$ では $Q_f=0$、$D^{[1]}f=2X$、$D^{[2]}f=1$ から $\delta(x^2)=2x^2u+2u^2$ です。通常の一次の積則だけでは得られない二次の補正が現れます。

| 比較する量 | 通常の変位 | 算術の変位 |
| --- | --- | --- |
| 出発点 | $x$ | $x^p$ |
| 追加の情報 | $T$ の係数 | $\phi(x)-x^p=p\delta(x)$ |
| 加法 | 係数ごとの和 | $C_p$ による補正 |
| 積 | Hasse微分の積則 | $p$ を含む補正項 |

次講ではこの置換をWitt座標で記述し、複数の条件を同時に課したときにどんな多項式が作れるかを調べます。

## 演習

<a id="ex-diog27-a01"></a>

### DIOG27-A01

- Level: A

$\mathbb Z[X]$ で $f=X^4+2X$ の点1における2次 Taylor jet を求めてください。

<!-- solution-start -->
**詳細解答**

[Taylor jet](#def-diog27-taylor-jet) の定義から $(1+T)^4+2(1+T)=3+6T+6T^2+4T^3+T^4$。$T^3$ 以上を捨てると $3+6T+6T^2$ です。
<!-- solution-end -->

<a id="ex-diog27-a02"></a>

### DIOG27-A02

- Level: A

$\mathbb F_2[X]$ で $X^4$ の Hasse微分を次数0から4まで求めてください。

<!-- solution-start -->
**詳細解答**

[Hasse微分の定義](#def-diog27-hasse) では二項係数 $1,4,6,4,1$ を法2で還元します。従って順に $X^4,0,0,0,1$ です。通常の一次微分が零でも4次の変化は零ではありません。
<!-- solution-end -->

<a id="ex-diog27-a03"></a>

### DIOG27-A03

- Level: A

$p=3$、$R=\mathbb Z$、$\phi=\mathrm{id}$ とする。$\delta(2),\delta(4)$ を計算し、積則で検算してください。

<!-- solution-start -->
**詳細解答**

[対応定理](#thm-diog27-frobenius-lift) より $\delta(2)=(2-8)/3=-2$、$\delta(4)=(4-64)/3=-20$。2同士の積の規則は $8(-2)+8(-2)+3(-2)^2=-16-16+12=-20$ です。
<!-- solution-end -->

<a id="ex-diog27-a04"></a>

### DIOG27-A04

- Level: A

$p=3$ の補正多項式 $C_3(X,Y)$ を展開し、整数環で $\delta(1+2)$ を求めてください。$\phi$ は恒等写像とします。

<!-- solution-start -->
**詳細解答**

$(X+Y)^3=X^3+3X^2Y+3XY^2+Y^3$ より $C_3=-X^2Y-XY^2$。$\delta(1)=0,\delta(2)=-2$ なので [算術p-derivation](#def-diog27-p-derivation) の加法則で $\delta(3)=0-2-2-4=-8$。直接 $(3-27)/3=-8$ です。
<!-- solution-end -->

<a id="ex-diog27-b01"></a>

### DIOG27-B01

- Level: B

$\mathbb Z[X]$ で $f=X^2+1,g=X^2$ とし、点 $b=2$ の合成の2次 Taylor jet を置換則で求めてください。

<!-- solution-start -->
**詳細解答**

$a=4$、$g(2+T)-4=4T+T^2$ です。[置換則](#thm-diog27-taylor-substitution) より定数項は17、一次係数は $8\cdot4=32$、二次係数は $8+4^2=24$。従って $17+32T+24T^2$ です。直接 $(2+T)^4+1$ の展開でも同じ係数を得ます。
<!-- solution-end -->

<a id="ex-diog27-b02"></a>

### DIOG27-B02

- Level: B

$p=2$、$R=\mathbb Z[X]$、$\phi$ を整数を固定し $X$ を $X^2+2$ に送る環自己準同型とする。算術p-derivationが定まることを示し、$\delta(X^2+1)$ を求めてください。

<!-- solution-start -->
**詳細解答**

法2では代入 $X\mapsto X^2$ は係数を固定し、各多項式の平方と一致します。$2$ 倍は整数係数環で単射なので [対応定理](#thm-diog27-frobenius-lift) が使えます。$\delta(X)=1$。直接、$\phi(X^2+1)=(X^2+2)^2+1=X^4+4X^2+5$、$(X^2+1)^2=X^4+2X^2+1$。差を2で割ると $X^2+2$ です。

[算術置換則](#prop-diog27-arithmetic-substitution) でも $Q_f=-X^2$、$D^{[1]}f(X^2)=2X^2$、$D^{[2]}f=1$ より $-X^2+2X^2+2=X^2+2$ です。
<!-- solution-end -->

<a id="ex-diog27-b03"></a>

### DIOG27-B03

- Level: B

単位元付き可換環 $R$ と $a,b\in R$、$f\in R[X]$ について、$D^{[2]}f(a+b)=\sum_{j\ge2}\binom j2 D^{[j]}f(a)b^{j-2}$ を示してください。

<!-- solution-start -->
**詳細解答**

[Hasse微分の展開](#thm-diog27-hasse-rules) で $f(a+b+T)=\sum_jD^{[j]}f(a)(b+T)^j$。各項の $T^2$ の係数は $j\ge2$ なら $\binom j2 b^{j-2}D^{[j]}f(a)$、$j<2$ なら零です。

左辺を点 $a+b$ で展開したときの同じ係数が $D^{[2]}f(a+b)$ なので成立します。
<!-- solution-end -->

<a id="ex-diog27-c01"></a>

### DIOG27-C01

- Level: C

$p=3$、$R=\mathbb Z[X]$、$\phi(X)=X^3+3$ とし、整数係数は固定する。$f=X^2+X$ とする。$\delta$ が存在することを確認し、$\delta(f(X))$ を直接計算と算術置換則の両方で求め、法3での値を比較してください。

<!-- solution-start -->
**詳細解答**

法3で $\phi$ は $X\mapsto X^3$、整数係数の3乗は元の係数と合同です。有限和の3乗も成分ごとの3乗と合同であり、3倍写像は単射なので [対応定理](#thm-diog27-frobenius-lift) から $\delta$ が存在し、$\delta(X)=1$ です。

直接計算では

$$
\phi(f(X))=(X^3+3)^2+X^3+3
=X^6+7X^3+12,
$$

$$
f(X)^3=X^6+3X^5+3X^4+X^3.
$$

差を3で割ると $-X^5-X^4+2X^3+4$ です。

[算術置換則](#prop-diog27-arithmetic-substitution) では $f(X^3)=X^6+X^3$ なので $Q_f=-X^5-X^4$。$D^{[1]}f(X^3)=2X^3+1$、$D^{[2]}f=1$ より

$$
\delta(f(X))=-X^5-X^4+(2X^3+1)+3.
$$

両者は一致し、法3では $2X^5+2X^4+2X^3+1$ になります。$Q_f$ が残るため、通常の一次微分だけを使う計算ではこの結果は得られません。
<!-- solution-end -->

