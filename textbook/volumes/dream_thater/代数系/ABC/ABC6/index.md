# ABC6 Hall・Pillai・Catalan型方程式：abcによる条件付き評価と既知の独立定理の区別

[ABC5](../ABC5/index.md)では三つの冪の和を扱い、指数の逆数和が1より小さい場合に有限性を導きました。今度は二つの冪がどれだけ近づけるかを調べます。例えば $2^3=8$ と $3^2=9$ は1しか離れていません。整数が大きくなってもこのような近さが何度も起きるのでしょうか。

本講では[古典的abcの主張](../ABC2/index.md#def-abc2-classical-abc)を仮定した含意として評価を証明します。最後に、abcを仮定しない既知の定理と比較します。

## 1. 共通因子を除いてからabcを適用する

底を互いに素と仮定しない場合、冪の差から得た三つ組はそのままでは原始ではないことがあります。そこでまず冪そのものの最大公約数を取り除きます。$x,y$ は正整数、$m,n$ は2以上の整数とします。

<a id="def-abc6-power-gap"></a>

<!-- formal-statement-start -->
> **定義（二つの冪の差と正規化）**
>
> 正整数 $x,y$ と整数 $m,n\ge2$ に対し $x^m>y^n$ とする。大きい冪を $H=x^m$、差を $k=x^m-y^n>0$、共通因子を $g=\gcd(x^m,y^n)$ とする。正規化した三つ組を
>
$$
(a,b,c)=(y^n/g,k/g,x^m/g)
$$
>
> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-abc6-power-gap -->
**定義の確認**

$x=6,m=2,y=2,n=3$ とします。$x^m=36>8=y^n$ であり、$k=28$、$g=\gcd(36,8)=4$ です。従って

$$
(a,b,c)=(2,7,9).
$$

全て正整数で $2+7=9$、$\gcd(2,7)=1$ です。元の三つ組 $(8,28,36)$ は共通因子4を持つので、そのままabcに代入することはできません。
<!-- definition-example-end -->

正規化すると $a+b=c$ が保たれ、$\gcd(a,c)=1$ になるため、[原始abc三つ組](../ABC1/index.md#def-abc1-triple)となります。radicalは積に含まれる素因数の種類だけを記録します。共通因子を除いた後にどれだけ小さくできるかが重要です。

<a id="thm-abc6-gap-bound"></a>

<!-- formal-statement-start -->
> **定理（冪の差に対する条件付きabc評価）**
>
> [古典的abcの主張](../ABC2/index.md#def-abc2-classical-abc)を仮定する。正整数 $x,y$ と整数 $m,n\ge2$ が $x^m>y^n$ を満たすとする。[二つの冪の差と正規化](#def-abc6-power-gap)に従って $H,k,g$ を取る。任意の $\varepsilon>0$ に対しabc定数 $K_\varepsilon\ge1$ が存在して
>
$$
H\le K_\varepsilon (xyk)^{1+\varepsilon}g^{-\varepsilon}
\le K_\varepsilon(xyk)^{1+\varepsilon}
$$
>
> が成立する。定数は底・指数・差に依存しない。
<!-- formal-statement-end -->

最大公約数を取り除くと左辺が $1/g$ になりますが、右辺のradicalの上界も $1/g$ になります。冪指数が1より大きいので、最後には $g^{-\varepsilon}$ が残ります。

<!-- proof-start -->
### 証明

$g$ は $x^m,y^n$ の両方を割るので、差 $k$ も割ります。$a,b,c$ は全て正整数です。$\gcd(a,c)=\gcd(y^n/g,x^m/g)=1$ であり、$a+b=c$ から $a,b$ の共通因子は $c$ も割るため $\gcd(a,b)=1$ です。

素数 $\ell$ が $abc$ を割るとします。$\ell\mid a$ なら $\ell\mid y^n$ より $\ell\mid y$、$\ell\mid c$ なら $\ell\mid x$、$\ell\mid b$ なら $\ell\mid k/g$ です。従って異なる素因数の積 $R=\operatorname{rad}(abc)$ は整数 $xyk/g$ を割ります。特に

$$
R\le xyk/g.
$$

[古典的abcの主張](../ABC2/index.md#def-abc2-classical-abc)をこの三つ組に適用すると

$$
\frac{H}{g}=c\le K_\varepsilon R^{1+\varepsilon}
\le K_\varepsilon (xyk/g)^{1+\varepsilon}.
$$

両辺に $g$ を掛けて $H\le K_\varepsilon (xyk)^{1+\varepsilon}g^{-\varepsilon}$ となります。$g\ge1$ だから最後の上界が従います。
<!-- proof-end -->

例えば先の $(36,8)$ では正規化後の $R=\operatorname{rad}(2\cdot7\cdot9)=42$ です。上界は $xyk/g=6\cdot2\cdot7=84$ で、実際に $42\mid84$ です。

## 2. Hall型評価：立方数と平方数

立方数 $x^3$ と平方数 $y^2$ の距離を $d=|x^3-y^2|$ とします。$x=2,y=3$ なら $d=1$ です。距離が0の場合は $x=t^2,y=t^3$ のようにいくらでも作れるので、距離が正である場合を考えます。

小さい距離を仮定したとき、$y^2$ は $x^3$ の近くにあるので、$y$ はほぼ $x^{3/2}$ になります。この関係を前節の評価に代入します。

<a id="thm-abc6-hall"></a>

<!-- formal-statement-start -->
> **定理（Hall型の条件付き下界）**
>
> [古典的abcの主張](../ABC2/index.md#def-abc2-classical-abc)を仮定する。任意の実数 $0<\theta<1/2$ に対し、正の定数 $C_\theta$ が存在して、全ての正整数 $x,y$ で $x^3\ne y^2$ なら
>
$$
|x^3-y^2|\ge C_\theta x^{1/2-\theta}
$$
>
> が成立する。定数は $x,y$ に依存しない。
<!-- formal-statement-end -->

距離が既に $x^3$ より大きいなら下界は容易です。難しいのは $d\le x^3$ の場合です。

<!-- proof-start -->
### 証明

$\varepsilon=\theta/(3-\theta)>0$ を選び、対応するabc定数を $K=K_\varepsilon\ge1$ とします。$d\le x^3$ なら

$$
y^2\le x^3+d\le2x^3,
\qquad y\le\sqrt2 x^{3/2}.
$$

[冪の差に対する条件付きabc評価](#thm-abc6-gap-bound)を、大きい方の冪を $H=\max(x^3,y^2)$ として適用します。$y^2>x^3$ の場合は底と指数の役割を交換するだけで、積 $xy$ は変わりません。従って

$$
x^3\le H\le K(xyd)^{1+\varepsilon}
\le K(\sqrt2 x^{5/2}d)^{1+\varepsilon}.
$$

全て正なので両辺を $1/(1+\varepsilon)$ 乗し、$\sqrt2 x^{5/2}$ で割ります。

$$
d\ge \frac{1}{\sqrt2 K^{1/(1+\varepsilon)}}
x^{3/(1+\varepsilon)-5/2}.
$$

選んだ誤差は $1+\varepsilon=3/(3-\theta)$ を満たすので、指数は $3-\theta-5/2=1/2-\theta$ です。

$d>x^3$ なら $x\ge1$ なので $d>x^3\ge x^{1/2-\theta}$。そこで

$$
C_\theta=\min\left(1,\frac{1}{\sqrt2 K^{1/(1+\varepsilon)}}\right)
$$

と取れば両方の場合に成立します。
<!-- proof-end -->

この下界は $x$ が増えると距離も増えなければならないことを述べています。ただし $\theta=0$ は今回の選択では $\varepsilon=0$ となり、abcを適用できません。指数 $1/2$ で正定数が取れるという強い形とは区別します。

非零整数の $x,y$ へ拡張する場合、$x>0$ なら $|y|$ を使い、$x<0$ なら距離は $|x|^3+y^2\ge |x|^3$ となるので評価は容易です。

## 3. Pillai型：差を固定し指数を動かす

二つの冪の差をある正整数 $k$ に固定します。指数がともに2の場合、逆数和は1ですが、平方の差は積に分解できます。それ以外の場合は指数の逆数和に一様な余裕があります。

<a id="thm-abc6-pillai"></a>

<!-- formal-statement-start -->
> **定理（Pillaiの条件付き有限性）**
>
> [古典的abcの主張](../ABC2/index.md#def-abc2-classical-abc)を仮定する。正整数 $k$ を固定する。底と指数が全て2以上の順序付き四つ組で
>
$$
x^m-y^n=k
$$
>
> を満たすものは有限個である。底は互いに素でなくてもよい。
<!-- formal-statement-end -->

ここでは固定指数だけでなく、指数 $m,n$ の両方を動かします。従って定数を指数ごとに選び直さないことが鍵です。

<!-- proof-start -->
### 証明

まず $(m,n)\ne(2,2)$ とします。少なくとも一方が3以上なので $1/m+1/n\le1/2+1/3=5/6$ です。$H=x^m>y^n$ から

$$
xy\le H^{1/m+1/n}\le H^{5/6}.
$$

[冪の差に対する条件付きabc評価](#thm-abc6-gap-bound)で $\varepsilon=1/10$ を固定し、$K=K_{1/10}$ とすると

$$
H\le K(xyk)^{11/10}
\le K k^{11/10}H^{11/12}.
$$

指数の差は $1/12$ なので

$$
H^{1/12}\le K k^{11/10},
\qquad H\le K^{12}k^{66/5}.
$$

右辺は固定した $k$ にだけ依存します。底は2以上なので $2^m\le H$、$2^n\le y^n<H$ となり、指数はともに $\log_2 H$ 以下です。底も $H$ 以下ですから四つ組は有限個です。

次に $m=n=2$ とします。$x^2-y^2=k>0$ より $x>y$ であり、

$$
(x-y)(x+y)=k.
$$

$u=x-y$ は $k$ の正の約数、$v=k/u=x+y$ です。各 $u$ に対し

$$
x=(u+v)/2,\qquad y=(v-u)/2
$$

と一意に決まります。$u,v$ が同じ偶奇で、得られた底が2以上のときだけ解になります。正の約数は有限個なのでこの場合も有限です。
<!-- proof-end -->

例えば $k=15$ の平方の差では、正の因数の組 $(u,v)$ で $u<v$ なのは $(1,15),(3,5)$ です。前者から $(x,y)=(8,7)$、後者から $(4,1)$ が得られ、底2以上の条件に合うのは前者だけです。

Pillaiの主張を冪の値の集合について述べることもできます。この定理は四つ組の有限性を与えるので、その値の対も有限です。底1を許す場合は $x^m=1$ が左の大きい冪にはなれず、$y^n=1$ なら $x^m=k+1$ に固定されます。値の対は一つですが、指数 $n$ は無制限なので四つ組の有限性は一般に成立しません。

## 4. Catalanの定理との比較

差 $k=1$ の場合を考えます。$3^2-2^3=1$ は底・指数が全て2以上の解です。[Pillaiの条件付き有限性](#thm-abc6-pillai)では、このような解が有限個だと分かりますが、一つしかないことは分かりません。

Mihăilescuの定理（かつてのCatalan予想）は、整数 $x,y,m,n\ge2$ における $x^m-y^n=1$ の解が $(x,y,m,n)=(3,2,2,3)$ だけであると述べます。この結果はabcに依存しない証明で確立されました。本講では定理の証明に必要となる円分体の理論は扱わず、abcから導いた有限性との論理的な違いを示すために参照します。

| 対象 | 結論 |
|---|---|
| Hall型 | 立方数と平方数の非零の距離の下界（abcを仮定） |
| Pillai型 | 固定した正の距離に対する解の有限性（abcを仮定） |
| Catalan型 | 距離1の場合の解の一意性（abcに依存しない既知の定理） |

参考文献：[Z. Rudnick, The abc conjecture](https://www.math.tau.ac.il/~rudnick/courses/open%20problems%202018/abc.pdf)（Pillaiへの応用）；P. Mihăilescu, [Primary cyclotomic units and a proof of Catalan's conjecture](https://doi.org/10.1515/crll.2004.048), Journal für die reine und angewandte Mathematik 572 (2004), 167–195.

## 演習

<a id="ex-abc6-a01"></a>

### ABC6-A01

- Level: A

$x=4,m=3,y=6,n=2$ の差と正規化した三つ組を求めてください。

<!-- solution-start -->
**詳細解答**

$H=64$、$y^n=36$、$k=28$。最大公約数は $\gcd(64,36)=4$ なので $g=4$。正規化した三つ組は $(9,7,16)$ であり $9+7=16$、$\gcd(9,7)=1$ です。
<!-- solution-end -->

<a id="ex-abc6-a02"></a>

### ABC6-A02

- Level: A

$x=4,m=3,y=6,n=2$ とします。差 $k=28$、共通因子 $g=4$、正規化した三つ組 $(9,7,16)$ のradicalと $xyk/g$ を比較してください。

<!-- solution-start -->
**詳細解答**

[radicalの基本性質](../ABC1/index.md#prop-abc1-radical-properties)により $R=\operatorname{rad}(9\cdot7\cdot16)=3\cdot7\cdot2=42$。一方 $xyk/g=4\cdot6\cdot7=168$ なので $R$ はこれを割り、商は4です。
<!-- solution-end -->

<a id="ex-abc6-a03"></a>

### ABC6-A03

- Level: A

$x=3,y=5$ の立方と平方の距離を求め、Hall型評価で除くべき距離0の例も挙げてください。

<!-- solution-start -->
**詳細解答**

$3^3=27$、$5^2=25$ なので距離は2です。$x=4,y=8$ なら $4^3=64=8^2$ で距離0です。後者では差を正の整数としてabcに入れることができず、[Hall型の条件付き下界](#thm-abc6-hall)の仮定から除外されます。
<!-- solution-end -->

<a id="ex-abc6-a04"></a>

### ABC6-A04

- Level: A

差21の平方の対で、底がともに2以上のものを全て求めてください。

<!-- solution-start -->
**詳細解答**

$(x-y)(x+y)=21$ です。正の因数の組で前者が後者より小さいのは $(1,21),(3,7)$。それぞれ $x=(u+v)/2,y=(v-u)/2$ により $(11,10),(5,2)$ です。どちらも底2以上で、$121-100=25-4=21$ です。
<!-- solution-end -->

<a id="ex-abc6-b01"></a>

### ABC6-B01

- Level: B

正整数 $x,y$ に対し $d=|x^3-y^2|>0$ とします。Hall型評価で $\theta=1/4$ を指定した場合のabcの誤差と、$d\le x^3$ の場合の下界を求めてください。

<!-- solution-start -->
**詳細解答**

誤差は $\varepsilon=(1/4)/(3-1/4)=1/11$ です。[冪の差に対する条件付きabc評価](#thm-abc6-gap-bound)と $y\le\sqrt2 x^{3/2}$ から

$$
x^3\le K_{1/11}(\sqrt2 x^{5/2}d)^{12/11}.
$$

両辺を $11/12$ 乗すると $x^{11/4}\le K_{1/11}^{11/12}\sqrt2 x^{5/2}d$。従って $d\ge x^{1/4}/(\sqrt2 K_{1/11}^{11/12})$ です。
<!-- solution-end -->

<a id="ex-abc6-b02"></a>

### ABC6-B02

- Level: B

正整数 $x,y$ と整数 $m,n\ge3$ が $x^m-y^n=k>0$ を満たすとします。固定した差 $k$ について、誤差 $1/4$ のabc定数 $K$ から大きい冪 $H$ の上界を求めてください。

<!-- solution-start -->
**詳細解答**

逆数和は $1/m+1/n\le2/3$ なので $xy\le H^{2/3}$。 [冪の差に対する条件付きabc評価](#thm-abc6-gap-bound)より

$$
H\le K k^{5/4}H^{5/6}.
$$

両辺を $H^{5/6}$ で割り、6乗すると $H\le K^6 k^{15/2}$ となります。この定数は指数に依存しません。
<!-- solution-end -->

<a id="ex-abc6-b03"></a>

### ABC6-B03

- Level: B

差1について平方の差には底2以上の解がないことを示し、他の指数の解がないことまで従うか説明してください。

<!-- solution-start -->
**詳細解答**

$(x-y)(x+y)=1$ なら二つの正整数の因数はともに1。よって $x=1,y=0$ となって条件を満たしません。これは両方の指数が2の場合だけの議論であり、実際 $3^2-2^3=1$ があります。[Pillaiの条件付き有限性](#thm-abc6-pillai)だけからは他の解の不存在も導けません。
<!-- solution-end -->

<a id="ex-abc6-c01"></a>

### ABC6-C01

- Level: C

任意の固定した正整数 $k$ に対し、底 $x,y$ と指数 $m,n$ が全て2以上の方程式 $x^m-y^n=k$ を考えます。$\gcd(x,y)=1$ を仮定せず、$(m,n)\ne(2,2)$ の解の個数をabc定数 $K_{1/10}\ge1$ を用いて粗く上から評価してください。

<!-- solution-start -->
**詳細解答**

[Pillaiの条件付き有限性](#thm-abc6-pillai)の議論を再現します。$H=x^m>y^n$ とすれば $xy\le H^{5/6}$ です。共通因子を除いて得た[冪の差に対する条件付きabc評価](#thm-abc6-gap-bound)より

$$
H\le K_{1/10} k^{11/10}H^{11/12}.
$$

従って $H\le M=K_{1/10}^{12} k^{66/5}$ です。$M\ge1$ なので $L=\lfloor M\rfloor$ と $N=\lfloor\log_2 M\rfloor$ を定められます。底は2から $L$ まで、指数は2から $N$ までの整数です。選び方は高々

$$
\max(0,L-1)^2\max(0,N-1)^2
$$

個です。条件を満たさない四つ組も数えているため上界になります。最大公約数1を仮定する必要はありません。これは定数の存在に基づく個数評価であって、数値として計算済みの個数ではありません。
<!-- solution-end -->

## まとめ

共通因子を除いてからabcを適用することで、平方数・立方数の距離や固定差の有限性を評価できます。次講では整数の三つ組から楕円曲線を構成し、判別式と導手の比較へ進みます。
