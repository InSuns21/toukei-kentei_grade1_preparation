# ABC2 abcの同値な定式化：有限例外と定数の量化

[ABC1](../ABC1/index.md)では、原始abc三つ組 $(a,b,c)$ に対して、素因数の種類の積 $R$ と整数の大きさ $c$ を [quality](../ABC1/index.md#def-abc1-quality) で比較しました。ここでは、すべての組を一つの定数で評価することと、ある不等式に違反する組が有限個しかないことが、どのようにつながるかを証明します。

本講で示すのは主張の同値性と指数1の限界です。古典的なabcの不等式そのものの証明は、後続の講義で扱います。

## 1. 定数と指数をどの順で選ぶか

以後、$T$ は [原始abc三つ組](../ABC1/index.md#def-abc1-triple) 全体の集合とし、$t=(a,b,c)\in T$ に対して [radical](../ABC1/index.md#def-abc1-radical) を $R(t)=\operatorname{rad}(abc)$、$c(t)=c$ とします。[和の条件と互いに素な条件](../ABC1/index.md#prop-abc1-pairwise)により $R(t)\ge2$ です。

指数を $1+\varepsilon$ と書き、$\varepsilon>0$ は指数1からの増分とします。たとえば $(3,125,128)$ で指数 $1+\varepsilon=3/2$ を選ぶなら $128<30^{3/2}$ ですが、指数を $1+1/10$ とすればその組にはより大きい乗数が必要です。一つの組を見てから定数を決めるのではなく、指数を指定した後、すべての組に共通する正の定数があるかを問います。

<a id="def-abc2-classical-abc"></a>

<!-- formal-statement-start -->
> **定義（古典的abcの主張）**
>
> 古典的abcの主張とは、次の命題を指す。任意の実数 $\varepsilon>0$ に対し、正の実定数 $K_\varepsilon$ が存在し、すべての原始abc三つ組 $(a,b,c)$ について
>
$$
c\le K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}
$$
>
> が成立する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-abc2-classical-abc -->
**定義の確認**

例えば誤差 $\varepsilon=1/2$ を指定し、候補の定数を $K=1$ とします。$(1,8,9)$ は原始abc三つ組で、$R=6$ です。候補の不等式は $9\le6^{3/2}$ となり、両辺が正なので平方すると $81\le216$ です。一方、$(1,1,2)$ も原始abc三つ組で $R=2$、同じ定数で $2\le2^{3/2}$ が成立します。ここでは同一の誤差と定数で二つの組を確認しただけで、全ての組への成立はまだ示していません。
<!-- definition-example-end -->

この主張の量化順序は次です。

$$
\forall\varepsilon>0\quad
\exists K_\varepsilon>0\quad
\forall t\in T.
$$

$K_\varepsilon$ は $\varepsilon$ に依存してよいですが、三つ組 $t$ に依存してはいけません。$K_\varepsilon\ge1$ としても一般性を失いません。既に正定数 $K_\varepsilon$ があるなら、それを $\max(1,K_\varepsilon)$ に置き換えても不等式が保たれるからです。

逆に、組ごとに定数を選べるなら $K=c/R^{1+\varepsilon}$ を選ぶだけで等号が成立し、深い数学的主張ではなくなります。

## 2. 有限例外との同値性

定数を1に固定した不等式に違反する組を集めてみましょう。例えば $t=(1,8,9)$ と $\varepsilon=1/10$ では $9>6^{11/10}$ です。実際 $9^{10}/6^{11}=3^9/2^{11}>1$ です。従ってこの組は違反集合に入ります。

<a id="def-abc2-exception-set"></a>

<!-- formal-statement-start -->
> **定義（abcの有限例外形式における例外集合）**
>
> 実数 $\varepsilon>0$ に対し、原始abc三つ組の集合 $T$ の部分集合
>
$$
E_\varepsilon=\{t\in T:c(t)>R(t)^{1+\varepsilon}\}
$$
>
> を考える。
<!-- formal-statement-end -->

<!-- definition-example-start: def-abc2-exception-set -->
**定義の確認**

$\varepsilon=1/2$ とします。$(1,8,9)$ と $(3,125,128)$ はともに正整数の和の条件と最大公約数1の条件を満たします。前者では $R=6$、後者では $R=30$ です。平方して比較すると

$$
9^2=81<6^3=216,\qquad
128^2=16384<30^3=27000.
$$

従って両者とも $E_{1/2}$ には入りません。これに対し $\varepsilon=1/10$ では、前節で計算した $9^{10}/6^{11}>1$ により前者は $E_{1/10}$ に入ります。
<!-- definition-example-end -->

等号の組はこの集合に含まれません。[qualityと指数付きの比](../ABC1/index.md#prop-abc1-quality-ratio)によって $E_\varepsilon$ はqualityが $1+\varepsilon$ を真に超える組全体です。

<a id="thm-abc2-equivalence"></a>

<!-- formal-statement-start -->
> **定理（abcの三つの同値な形式）**
>
> 原始abc三つ組全体を $T$ とし、各組 $t=(a,b,c)$ に対し $R(t)=\operatorname{rad}(abc)$、$c(t)=c$ とする。次の主張は互いに同値である。
>
> 1. 任意の実数 $\varepsilon>0$ に対して $K_\varepsilon>0$ が存在し、全ての $t\in T$ で $c(t)\le K_\varepsilon R(t)^{1+\varepsilon}$ が成立する。
> 2. 任意の実数 $\varepsilon>0$ に対して $E_\varepsilon$ は有限集合である。
> 3. 任意の実数 $\varepsilon>0$ に対して、qualityが $1+\varepsilon$ を超える原始abc三つ組は有限個である。
<!-- formal-statement-end -->

第一の形式から第二の形式を示すとき、同じ指数の不等式だけでは十分ではありません。より小さい誤差 $\varepsilon/2$ を選ぶと、二つの冪の差から $R$ を上から抑えられます。さらに不等式へ戻って $c$ も抑えます。第三の形式は対数による同じ条件の表現です。

<!-- proof-start -->
### 証明

1を仮定し、任意に $\varepsilon>0$ を固定します。$\delta=\varepsilon/2>0$ と選ぶと、$K_\delta\ge1$ が存在して全ての組について $c(t)\le K_\delta R(t)^{1+\delta}$ が成立します。

$t\in E_\varepsilon$ なら

$$
R(t)^{1+\varepsilon}<c(t)
\le K_\delta R(t)^{1+\delta}.
$$

正の $R(t)^{1+\delta}$ で割ると $R(t)^{\varepsilon/2}<K_\delta$ となります。よって $R(t)<K_\delta^{2/\varepsilon}$ です。これを上側の不等式に代入して

$$
c(t)\le K_\delta R(t)^{1+\varepsilon/2}
\le K_\delta^{2+2/\varepsilon}.
$$

$K_\delta=1$ のとき例外集合は空なので、最後の弱い不等式で全ての場合を扱えます。右辺を $M=K_\delta^{2+2/\varepsilon}$ と置くと、$M$ は組に依存せず $M\ge1$ です。

$a,b$ は正整数で $a+b=c$ だから、各整数 $j=c$ に対して $a=1,\ldots,j-1$ と選べば $b=j-a$ が一意に定まります。$\lfloor M\rfloor$ は $M$ 以下の最大の整数です。原始性を課さない場合も含めて、$c\le M$ の順序付き組は高々

$$
\sum_{j=2}^{\lfloor M\rfloor}(j-1)
=\frac{\lfloor M\rfloor(\lfloor M\rfloor-1)}{2}
$$

個です（ここでは $M\ge1$）。従って $E_\varepsilon$ は有限です。

逆に2を仮定し、任意の $\varepsilon>0$ について

$$
K_\varepsilon=
\max\left(\{1\}\cup
\left\{\frac{c(t)}{R(t)^{1+\varepsilon}}:
t\in E_\varepsilon\right\}\right)
$$

と置きます。有限かつ空でない正の実数集合の最大値なので存在します。$t\in E_\varepsilon$ なら比は最大値以下、$t\notin E_\varepsilon$ なら比は1以下です。従って全ての $t$ で $c(t)\le K_\varepsilon R(t)^{1+\varepsilon}$ となります。

2と3の同値性は[qualityと指数付きの比](../ABC1/index.md#prop-abc1-quality-ratio)を $s=1+\varepsilon$ に適用した条件の一致から従います。
<!-- proof-end -->

例えば $\varepsilon=1/2$ に対し、誤差 $1/4$ の定数が仮に2と分かっているなら、例外では $R<2^4=16$、$c\le2^6=64$ です。この場合、$2\le c\le64$ の組を調べる有限の計算に帰着します。これは説明用に仮定した定数であって、実際の全原始abc三つ組に対する定数2を証明したものではありません。

定数の存在だけからその数値が分かるわけではありません。有限集合の最大値を使う逆向きの証明も、例外を漏れなく列挙する方法を自動的に与えるものではありません。

## 3. 誤差を0にすることはできるか

$\varepsilon>0$ をどれほど小さく選んでも主張が成立するとしても、$\varepsilon=0$ を代入できるとは限りません。実際、指数1のままではどれほど大きな定数を選んでも不等式を破る原始abc三つ組を構成できます。

$c$ を4の冪にすると $R$ には2が一度だけ現れます。さらに $b=c-1$ が大きな3の冪で割り切れるように指数を選びます。

<a id="thm-abc2-no-zero-error"></a>

<!-- formal-statement-start -->
> **定理（指数1に対する一様定数の不存在）**
>
> 任意の実数 $K>0$ に対し、ある原始abc三つ組 $(a,b,c)$ が存在して
>
$$
c>K\operatorname{rad}(abc)
$$
>
> が成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

整数 $k\ge0$ に対し $x_k=4^{3^k}$ と置きます。$3^{k+1}\mid x_k-1$ を帰納法で示します。$k=0$ なら $x_0-1=3$ です。$k$ で成立するとし、$x_k=1+3^{k+1}u$ と書きます。$x_{k+1}=x_k^3$ なので

$$
x_{k+1}-1=(x_k-1)(x_k^2+x_k+1).
$$

第二因子に $x_k=1+3^{k+1}u$ を代入すると

$$
x_k^2+x_k+1
=(1+3^{k+1}u)^2+(1+3^{k+1}u)+1
$$

です。平方を展開して定数項と $u$ の項をまとめると

$$
x_k^2+x_k+1=3+3^{k+2}u+3^{2k+2}u^2
$$

となり、$k\ge0$ なので全項が3で割り切れます。従って積は $3^{k+2}$ で割り切れ、帰納法が閉じます。

$t_k=(1,x_k-1,x_k)$ は和の条件と $\gcd(1,x_k-1)=1$ を満たす原始abc三つ組です。$b=x_k-1$ の素因数分解では3の指数が少なくとも $k+1$ です。[radicalの基本性質](../ABC1/index.md#prop-abc1-radical-properties)の証明と同じく、$b/\operatorname{rad}(b)$ の3の指数は少なくとも $k$ なので

$$
\operatorname{rad}(b)\le\frac{b}{3^k}.
$$

$c=x_k=2^{2\cdot3^k}$ のradicalは2です。[和の条件と互いに素な条件](../ABC1/index.md#prop-abc1-pairwise)から

$$
R(t_k)=2\operatorname{rad}(b)\le\frac{2b}{3^k}.
$$

従って

$$
\frac{c}{R(t_k)}\ge\frac{3^k c}{2b}>\frac{3^k}{2}
$$

です。任意の $K>0$ に対して $3^k/2>K$ となる整数 $k\ge0$ を取れば結論が成立します。
<!-- proof-end -->

$k=1$ では $1+63=64$、$63=3^2\cdot7$ なので $R=42$、$c/R=64/42>3/2$ です。$k=2$ では $1+262143=262144$ で、帰納法により $3^3\mid262143$ です。全ての素因数を求めなくても $c/R>9/2$ と分かります。

もし全ての $\varepsilon>0$ に対して同じ定数 $K$ が使えるなら、固定した組について $\varepsilon\to0+$ とすれば $c\le KR$ となります。しかし[指数1に対する一様定数の不存在](#thm-abc2-no-zero-error)に反します。従って古典的な主張で許される定数の指数依存性は本質的です。

## 演習

<a id="ex-abc2-a01"></a>

### ABC2-A01

- Level: A

$t=(1,8,9)$ が $E_{1/2}$ に入るかを厳密に判定してください。

<!-- solution-start -->
**詳細解答**

$R=6$ であり、[例外集合](#def-abc2-exception-set)の条件は $9>6^{3/2}$ です。両辺正なので平方して $81>216$ か判定します。成立しないため入りません。
<!-- solution-end -->


<a id="ex-abc2-a02"></a>

### ABC2-A02

- Level: A

ある固定した $\varepsilon>0$ に対して、指数 $1+\varepsilon$ で定数 $K=1/2$ が全ての組に使えると仮定します。その指数で定数1も使える理由を述べてください。

<!-- solution-start -->
**詳細解答**

$R^{1+\varepsilon}>0$ なので $(1/2)R^{1+\varepsilon}\le R^{1+\varepsilon}$ です。元の上界と合わせれば定数1でも全ての組に対して成立します。
<!-- solution-end -->


<a id="ex-abc2-a03"></a>

### ABC2-A03

- Level: A

$E_{\varepsilon_2}\subseteq E_{\varepsilon_1}$ が $0<\varepsilon_1<\varepsilon_2$ で成立することを示してください。

<!-- solution-start -->
**詳細解答**

$R\ge2$ なので $R^{1+\varepsilon_2}>R^{1+\varepsilon_1}$ です。[例外集合の定義](#def-abc2-exception-set)より $t\in E_{\varepsilon_2}$ なら $c>R^{1+\varepsilon_2}>R^{1+\varepsilon_1}$ であり、$t\in E_{\varepsilon_1}$ です。
<!-- solution-end -->


<a id="ex-abc2-a04"></a>

### ABC2-A04

- Level: A

組ごとに異なる定数を許す場合、任意の $\varepsilon>0$ で不等式を満たす定数を構成してください。

<!-- solution-start -->
**詳細解答**

組 $t$ と指数を固定して $K=c(t)/R(t)^{1+\varepsilon}>0$ と置けば、$KR(t)^{1+\varepsilon}=c(t)$ です。これは組に依存するため、[古典的abcの主張](#def-abc2-classical-abc)の量化順序とは異なります。
<!-- solution-end -->


<a id="ex-abc2-b01"></a>

### ABC2-B01

- Level: B

仮に誤差 $1/6$ で定数3が成立するとします。$E_{1/3}$ の組について $R,c$ の上界を求めてください。

<!-- solution-start -->
**詳細解答**

[同値性の定理](#thm-abc2-equivalence)の証明に沿って $R^{4/3}<c\le3R^{7/6}$ を得ます。正の $R^{7/6}$ で割って $R^{1/6}<3$、よって $R<3^6=729$ です。上界式に戻ると $c<3(3^6)^{7/6}=3^8=6561$ です。これは仮定付き評価です。
<!-- solution-end -->


<a id="ex-abc2-b02"></a>

### ABC2-B02

- Level: B

固定した $\varepsilon>0$ の例外集合が空ならどの定数が使えますか。有限で空でない場合の定数も構成してください。

<!-- solution-start -->
**詳細解答**

空なら定義から全ての組で $c\le R^{1+\varepsilon}$、定数1が使えます。有限で空でないなら例外に対する正の比 $c/R^{1+\varepsilon}$ の最大値 $M$ が存在します。[同値性の定理](#thm-abc2-equivalence)に従い $K=\max(1,M)$ とすれば例外にも非例外にも成立します。例外を具体的に列挙できることはこの議論だけでは保証されません。
<!-- solution-end -->


<a id="ex-abc2-b03"></a>

### ABC2-B03

- Level: B

同一の $K$ を全ての $\varepsilon>0$ で使えると仮定して矛盾を導いてください。

<!-- solution-start -->
**詳細解答**

任意の組を固定し $\varepsilon=1/n$（$n$ は正整数）と取ると $c\le KR\exp((\log R)/n)$ です。右辺は $KR$ に収束するので $c\le KR$。組は任意だったので全ての組で成立しますが、[指数1に対する一様定数の不存在](#thm-abc2-no-zero-error)に矛盾します。
<!-- solution-end -->


<a id="ex-abc2-c01"></a>

### ABC2-C01

- Level: C

非負整数 $k$ に対し、$c_k=9^{2^k}$、$b_k=c_k-1$ とします。$2^{k+3}\mid b_k$ を帰納法で示し、$(1,b_k,c_k)$ から指数1の不等式を破る別の無限族を作ってください。

<!-- solution-start -->
**詳細解答**

$k=0$ では $b_0=8$ です。$2^{k+3}\mid b_k$ を仮定すると $c_k$ は奇数であり、$c_{k+1}=c_k^2$ なので $b_{k+1}=b_k(c_k+1)$。第二因子は偶数なので $2^{k+4}\mid b_{k+1}$ です。

$c_k\ge9$ なので $b_k>0$ です。$1+b_k=c_k$ かつ $\gcd(1,b_k)=1$ なので [原始abc三つ組](../ABC1/index.md#def-abc1-triple) です。

$b_k$ における2の指数は少なくとも $k+3$ です。[radicalの基本性質](../ABC1/index.md#prop-abc1-radical-properties)の証明で確認したように、radicalで割ると各素因数の指数が1ずつ減るため、$b_k/\operatorname{rad}(b_k)$ は $2^{k+2}$ で割り切れます。$c_k=3^{2^{k+1}}$ のradicalは3なので、[和の条件と互いに素な条件](../ABC1/index.md#prop-abc1-pairwise)から

$$
R=3\operatorname{rad}(b_k)\le 3b_k/2^{k+2}.
$$

従って $c_k/R\ge 2^{k+2}c_k/(3b_k)>2^{k+2}/3$ で発散します。任意の $K>0$ より右辺を大きくする $k$ が存在するため、指数1では一様定数が存在しません。
<!-- solution-end -->

## まとめ

指数を先に固定する古典的な主張は、各正の誤差について例外が有限という主張と同値です。指数1では一様定数は存在しません。次講は多項式の場合に類似する不等式を実際に証明します。
