# ABC1 radicalとquality：足し算と素因数の関係

整数の素因数分解では、積を構成する素数と、それぞれが現れる回数を区別できます。一方、$a+b=c$ という足し算の関係から、三数の素因数分解を直接読み取ることは一般にできません。例えば $1+8=9$ では、右辺は3の冪ですが、左辺の8は2の冪です。このように足し算で結ばれた整数が少数の素数だけからできているとき、その整数はどれほど大きくなれるでしょうか。

本講では、素因数の種類だけを残す積と、整数の大きさをその積と比較する指標を導入します。次講では、これらを使って abc の主張を正確な量化付きの不等式にします。

## 1. 素因数の種類だけを取り出す

整数の[整除](../../RNG/RNG3/index.md#def-rng3-divisibility-unit-associate)と[一意分解整域の理論](../../RNG/RNG3/index.md#thm-rng3-pid-implies-ufd)を使います。正整数 $n>1$ は相異なる正の素数 $p_1,\ldots,p_r$ と正整数 $e_i$ によって一意に（順序を除いて）

$$
n=\prod_{i=1}^r p_i^{e_i}
$$

と書けます。例えば72は $2^3\cdot3^2$ です。指数3と2をいずれも1に置き換えると6になります。1には素因数がなく、空積を1とします。

ここで $p\mid n$ は $n$ が素数 $p$ で割り切れることを表し、$\prod$ は指定された添字または条件を満たす素数についての積です。また、二つの正整数 $m,n$ に対し、$\gcd(m,n)$ は [最大公約元](../../RNG/RNG3/index.md#def-rng3-gcd-bezout) の正の代表（最大公約数）を表します。これが1のとき、二数は互いに素であるといいます。

<a id="def-abc1-radical"></a>

<!-- formal-statement-start -->
> **定義（正整数のradical）**
>
> 正整数 $n$ の相異なる素因数全体の積を $\operatorname{rad}(n)$ と書く。
>
$$
\operatorname{rad}(n)=\prod_{p\mid n,\ p\text{ は素数}}p.
$$
>
> 特に $\operatorname{rad}(1)=1$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-abc1-radical -->
**定義の確認**

例えば $180=2^2\cdot3^2\cdot5$ では、2、3、5は互いに異なる素数で、これ以外の素因数はありません。従って $\operatorname{rad}(180)=30$ です。30自体は $2\cdot3\cdot5$ なので、もう一度radicalを取っても30です。
<!-- definition-example-end -->

<a id="prop-abc1-radical-properties"></a>

<!-- formal-statement-start -->
> **命題（radicalの基本性質）**
>
> 任意の正整数 $m,n$ に対して次が成立する。
>
$$
\operatorname{rad}(n)\mid n,\qquad
\operatorname{rad}(\operatorname{rad}(n))=\operatorname{rad}(n).
$$
>
> さらに
>
$$
\operatorname{rad}(mn)=
\frac{\operatorname{rad}(m)\operatorname{rad}(n)}
{\operatorname{rad}(\gcd(m,n))}.
$$
>
> 特に $m,n$ が互いに素なら右辺の分母は1となる。
<!-- formal-statement-end -->

積の両方に現れる素数だけが二重に数えられるため、最大公約数のradicalで割れば一度ずつに戻ります。

<!-- proof-start -->
### 証明

[素因数分解の一意性](../../RNG/RNG3/index.md#thm-rng3-pid-implies-ufd)により、$n/\operatorname{rad}(n)$ は各指数 $e_i$ を $e_i-1$ にした積です。指数は非負整数なので商は整数です。radical自体の各指数は1なので、再度取っても同じです。$n=1$ の場合も空積によって成立します。

次に、任意の素数 $p$ について $m,n$ における指数をそれぞれ $u,v$ とします。積では $u+v$、最大公約数では $\min(u,v)$ です。後者は、共通約数の指数が両方以下でなければならず、各素数で小さい方を選んだ積が実際に両方を割ることから従います。

radicalの指数は、元の指数が正なら1、零なら0です。$u,v$ がともに正なら右辺の指数は $1+1-1=1$、片方だけ正なら $1+0-0=1$、両方零なら0です。どの場合も左辺の指数と一致し、一意性から等式が成立します。
<!-- proof-end -->

例として $m=12,n=18$ ならそれぞれのradicalは6、最大公約数は6です。積216は $2^3\cdot3^3$ なので、公式の $6\cdot6/6=6$ と一致します。互いに素でない場合に単純に掛けると36となり、誤りです。

## 2. 足し算の三数を原始的な組にする

例えば $6+48=54$ は $1+8=9$ を6倍したものです。同じ足し算を拡大しただけの組を区別すると、共通因子によって素数の種類を増やさず大きさを増やせてしまいます。そこで最大公約数が1の組に限定します。

<a id="def-abc1-triple"></a>

<!-- formal-statement-start -->
> **定義（原始abc三つ組）**
>
> 正整数の順序付き三つ組 $(a,b,c)$ が
>
$$
a+b=c,\qquad \gcd(a,b)=1
$$
>
> を満たすとき、原始abc三つ組とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-abc1-triple -->
**定義の確認**

$(1,8,9)$ は $1+8=9$ であり、1と8の最大公約数は1なのでこの定義を満たします。$(6,48,54)$ は和の条件を満たしますが、最大公約数6のため満たしません。順序付きなので $(8,1,9)$ も別の組として数えます。
<!-- definition-example-end -->

<a id="prop-abc1-pairwise"></a>

<!-- formal-statement-start -->
> **命題（和の条件と互いに素な条件）**
>
> 正整数 $a,b,c$ が $a+b=c$ を満たすなら
>
$$
\gcd(a,b)=\gcd(a,c)=\gcd(b,c).
$$
>
> 特に原始abc三つ組では各二数が互いに素であり、
>
$$
\operatorname{rad}(abc)
=\operatorname{rad}(a)\operatorname{rad}(b)\operatorname{rad}(c)\ge2.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$a,b$ の公約数は和 $c$ も割ります。逆に $a,c$ の公約数は差 $c-a=b$ も割ります。このため二組の公約数集合は等しく、最大公約数も等しいです。$b,c$ についても $a=c-b$ を使えば同じ公約数集合になります。

最大公約数が1なら一つの素数が二数を割ることはありません。三数の素因数集合は互いに交わらず、[radicalの基本性質](#prop-abc1-radical-properties)（またはその素因数集合による証明）から三数のradicalの積が得られます。$a,b\ge1$ なので $c\ge2$ であり、$c$ は少なくとも一つの素因数を持つため積は2以上です。
<!-- proof-end -->

原始abc三つ組を調べるときは $c$ が常に最大の数になります。従って三数の最大値を別に探す必要はありません。

## 3. 大きさの比較を対数で行う

原始abc三つ組について $R=\operatorname{rad}(abc)$ と置きます。例えば $(1,8,9)$ では $R=6,c=9$ です。差3だけでなく $9=6^q$ と書いて比較しましょう。一般に $c=R^q$ と書くと、底が2以上なのでこの指数 $q$ は一意に定まります。$\log$ は自然対数とし、両辺の対数を取ると

$$
q\log R=\log c
$$

です。[和の条件と互いに素な条件](#prop-abc1-pairwise)により $\log R>0$ なので、$\log R$ で割れば指数を求められます。

<a id="def-abc1-quality"></a>

<!-- formal-statement-start -->
> **定義（abc三つ組のquality）**
>
> 原始abc三つ組 $(a,b,c)$ に対し、$R=\operatorname{rad}(abc)$ とするとき
>
$$
q(a,b,c)=\frac{\log c}{\log R}
$$
>
> をqualityとする。対数は自然対数を用いる。
<!-- formal-statement-end -->

定義の分母が正であることは[和の条件と互いに素な条件](#prop-abc1-pairwise)で確認済みです。対数の底を別の1より大きい数へ変えても、分子と分母に同じ換算係数が掛かるため比は変わりません。

<!-- definition-example-start: def-abc1-quality -->
**定義の確認**

$1+8=9$ は原始abc三つ組です（1と8の最大公約数は1です）。$abc=2^3\cdot3^2$ から $R=6$、従って

$$
q(1,8,9)=\frac{\log9}{\log6}\simeq1.2263.
$$

次に $3+125=128$ では $125=5^3$、$128=2^7$ です。3と125は共通素因数を持たないので原始abc三つ組です。

$$
abc=3\cdot5^3\cdot2^7,\qquad R=2\cdot3\cdot5=30.
$$

従って

$$
q(3,125,128)=\frac{7\log2}{\log30}\simeq1.4266.
$$

$c=128$ は大きい一方、素因数は2、3、5だけです。qualityの大小は整数そのものの大小ではなく、このような冪の集中の程度を比較しています。
<!-- definition-example-end -->

<a id="prop-abc1-quality-ratio"></a>

<!-- formal-statement-start -->
> **命題（qualityと指数付きの比）**
>
> 原始abc三つ組について $R=\operatorname{rad}(abc)$ とし、任意の実数 $s$ を取る。このとき
>
$$
q(a,b,c)>s\quad\Longleftrightarrow\quad c>R^s.
$$
>
> また $K>0$ なら
>
$$
c\le KR^s
\quad\Longleftrightarrow\quad
q(a,b,c)\le s+\frac{\log K}{\log R}.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[abc三つ組のquality](#def-abc1-quality)と $\log R>0$ より $q>s$ は $\log c>s\log R$ と同値です。指数関数は単調増加なので $c>\exp(s\log R)=R^s$ と同値になります。

同じ単調性により $c\le KR^s$ は $\log c\le\log K+s\log R$ と同値です。両辺を正の $\log R$ で割れば第二式を得ます。逆向きもこれらの同値変形を逆にたどれば成立します。
<!-- proof-end -->

この命題で、指数 $s$ と乗数 $K$ は別物だと分かります。例えば $c=128,R=30$ では $s=1$ に対する比は $128/30=64/15$ です。$s=3/2$ なら $128^2=16384<30^3=27000$ なので、同じ組でも $K=1$ で不等式を満たします。一つの組で成立することから全ての組で成立するとは結論できません。

## 演習

<a id="ex-abc1-a01"></a>

### ABC1-A01

- Level: A

$n=1,72,360$ それぞれのradicalを求めてください。

<!-- solution-start -->
**詳細解答**

[定義](#def-abc1-radical)から1は空積1です。$72=2^3\cdot3^2$ なので6、$360=2^3\cdot3^2\cdot5$ なので30です。
<!-- solution-end -->


<a id="ex-abc1-a02"></a>

### ABC1-A02

- Level: A

$(4,9,13)$ と $(4,10,14)$ は原始abc三つ組ですか。

<!-- solution-start -->
**詳細解答**

[定義](#def-abc1-triple)の和と最大公約数を確認します。$4+9=13$ で $4=2^2,9=3^2$ は共通素因数がないため原始的です。$4+10=14$ ですが $\gcd(4,10)=2$ なので原始的ではありません。
<!-- solution-end -->


<a id="ex-abc1-a03"></a>

### ABC1-A03

- Level: A

$2+25=27$ の三つ組のradicalとqualityを対数の式で求めてください。

<!-- solution-start -->
**詳細解答**

2と25は互いに素なので原始abc三つ組です。$abc=2\cdot5^2\cdot3^3$ より [radical](#def-abc1-radical) は30、[quality](#def-abc1-quality) は $\log27/\log30$ です。
<!-- solution-end -->


<a id="ex-abc1-a04"></a>

### ABC1-A04

- Level: A

$1+15=16$ の組のqualityが1より大きいかを対数の近似なしで判定してください。

<!-- solution-start -->
**詳細解答**

和の条件と $\gcd(1,15)=1$ を満たします。$abc=3\cdot5\cdot2^4$ から $R=30$。$16<30$ なので $\log16<\log30$ であり、[abc三つ組のquality](#def-abc1-quality)から $q<1$ です。
<!-- solution-end -->


<a id="ex-abc1-b01"></a>

### ABC1-B01

- Level: B

$m=84,n=150$ に対し、radicalの積の公式を数値で検証してください。

<!-- solution-start -->
**詳細解答**

$84=2^2\cdot3\cdot7$、$150=2\cdot3\cdot5^2$ なのでradicalは42と30です。最大公約数は $2\cdot3=6$、そのradicalも6です。右辺は $42\cdot30/6=210$。左辺は $mn=2^3\cdot3^2\cdot5^2\cdot7$ より $2\cdot3\cdot5\cdot7=210$ で、[積の公式](#prop-abc1-radical-properties)に一致します。
<!-- solution-end -->


<a id="ex-abc1-b02"></a>

### ABC1-B02

- Level: B

正整数 $x,y$ に対し $\operatorname{rad}(x^2y^3)=\operatorname{rad}(xy)$ を証明してください。

<!-- solution-start -->
**詳細解答**

任意の素数の $x,y$ での指数を $u,v\ge0$ とします。$2u+3v>0$ は $u>0$ または $v>0$ と同値で、$u+v>0$ とも同値です。従って両方の整数を割る素数集合が等しく、[定義](#def-abc1-radical)による積も等しくなります。
<!-- solution-end -->


<a id="ex-abc1-b03"></a>

### ABC1-B03

- Level: B

$(1,8,9)$ と $(3,125,128)$ のうち、qualityが $4/3$ を超える組を厳密に判定してください。

<!-- solution-start -->
**詳細解答**

[qualityと指数付きの比](#prop-abc1-quality-ratio)に $s=4/3$ を代入すると、$q>4/3$ は $c>R^{4/3}$ と同値です。両辺が正で3乗が単調増加するため、$c^3>R^4$ を判定します。第一の組は $9^3=729<6^4=1296$。第二の組は $128^3=2097152>30^4=810000$。従って第二の組だけです。
<!-- solution-end -->


<a id="ex-abc1-c01"></a>

### ABC1-C01

- Level: C

正整数 $a,b$ と $c=a+b$ について $d=\gcd(a,b)$ とします。$(a/d,b/d,c/d)$ が原始abc三つ組になることを証明し、$(6,48,54)$ と比較してください。さらに、原始性を課さなければ任意の固定実数 $s>0$ に対する $c/\operatorname{rad}(abc)^s$ が[上に有界](../../../基礎科目/F0/F0-00A1/index.md#def-f0-00a1-boundedness)でないことを示してください。

<!-- solution-start -->
**詳細解答**

$d$ は $a,b$ を割り、その和も割るので三つの商は正整数です。和の条件は除算後も保たれます。商の最初の二数の正の公約数が $h>1$ なら、ある正整数 $u,v$ によって $a/d=hu,\ b/d=hv$ と書けます。従って

$$
a=dhu,\qquad b=dhv
$$

となり、$dh>d$ が元の二数の公約数になるので $d$ の最大性に反します。従って [原始abc三つ組](#def-abc1-triple) です。$(6,48,54)$ は $d=6$ で $(1,8,9)$ に戻ります。両者のradicalは6ですが、前者の $c$ は54、後者は9です。

一般に $(a,b,c)=(2^k,2^k,2^{k+1})$（$k\ge1$）では $abc=2^{3k+1}$ なので [radical](#def-abc1-radical) は2です。比は $2^{k+1-s}$ で $k\to\infty$ とともに無限大に発散します。これらの組は最大公約数 $2^k>1$ を持ち、原始性を欠きます。
<!-- solution-end -->

## まとめ

素因数の種類を残すradicalと、原始性、qualityを使えば、足し算で結ばれた整数の大きさを指数として比較できます。次講では全ての組に対する評価と有限例外の関係を調べます。
