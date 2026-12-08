# RHP3 Landauの符号定理と片側零点判定

[RHP2の余項のMellin表示](../RHP2/index.md#thm-rhp2-mellin)では、素数冪から作った実関数の積分変換にL関数の零点が極として現れました。しかし、零点に由来する振動は正負に動き、異なるL関数の零点が相殺することもあります。絶対値の評価ではなく上からの評価だけで零点を排除するには、二つの仕組みが必要です。

まず上界から非負の関数を作り、積分の収束境界に現れる極の符号を調べます。次に二次文字を選び、元のL関数の零点を打ち消す極を調査範囲から取り除きます。最後に、整数上の上界から全実数上の上界を得る方法まで確かめます。

## 1. 非負積分の収束境界

実変数 $v\ge0$ に対する関数を指数関数で重み付けして積分すると、重みの指数を小さくするほど無限遠の寄与が増えます。被積分関数が非負なら、遠方の寄与が互いに打ち消し合うことはありません。この性質を複素変数での積分が収束する範囲の境界に結び付けます。積分はLebesgue積分として扱います。ここで[可測関数](../../../解析系/F0/F0-00D2/index.md#def-f0-00d2-07)とは、値域のBorel集合の逆像が可測な関数です。非負の関数では積分値が無限大になることも許します。収束する実数の集合の下端を収束横座標と呼びます。

<a id="def-rhp3-abscissa"></a>

<!-- formal-statement-start -->
> **定義（非負積分の収束横座標）**
>
> $V\ge0$ とし、非負可測関数 $h:[V,\infty)\to[0,\infty)$ が少なくとも一つの実数 $\sigma$ について次の積分を有限にすると仮定する。その収束横座標を拡張実数

$$
a=\inf\left\{\sigma\in\mathbb R:
\int_V^\infty h(v)e^{(1-\sigma)v}\,dv<\infty
\right\}
$$

> で定める。下に有界でない場合は $a=-\infty$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp3-abscissa -->
**定義の確認**。 $V=0$、$h(v)=e^{-v/4}$ とします。$V\ge0$ であり、$h$ は連続で非負なので[連続関数のBorel可測性](../../../解析系/F0/F0-00D2/index.md#thm-f0-00d2-02)を満たします。

収束を判定するには無限区間の積分を有限区間 $[0,T]$ に切って $T\to\infty$ とします。指数をまとめると、$\sigma\ne3/4$ では

$$
\int_0^T h(v)e^{(1-\sigma)v}\,dv
=\frac{e^{(3/4-\sigma)T}-1}{3/4-\sigma}.
$$

特に $\sigma=2$ では $e^{-5T/4}\to0$ なので積分値は $4/5$ となり、収束する実数が少なくとも一つ存在するという仮定も満たします。一般には

$$
\int_0^\infty e^{(3/4-\sigma)v}\,dv
=\frac1{\sigma-3/4}\qquad(\sigma>3/4).
$$

$\sigma=3/4$ では被積分関数が $1$、それより小さい $\sigma$ では指数的に増加するので発散します。収束する実数の集合は $(3/4,\infty)$、収束横座標は $3/4$ です。
<!-- definition-example-end -->

$\sigma$ を増やせば $e^{(1-\sigma)v}$ は減るので、一つの実数で収束すれば、それより大きい実数でも収束します。従って $a$ より右では収束し、左では発散します。境界での収束は定義だけでは決まりません。

以下、$s$ は複素変数、$\operatorname{Re}s$ と $\operatorname{Im}s$ はそれぞれ実部と虚部です。複素変数の積分を

$$
H(s)=\int_V^\infty h(v)e^{(1-s)v}\,dv
$$

とします。絶対値を取った積分は $s$ の実部での積分なので、$\operatorname{Re}s>a$ で絶対収束します。

<a id="thm-rhp3-positive-integral"></a>

<!-- formal-statement-start -->
> **定理（非負積分の収束境界の特異性）**
>
> $h,V,a,H$ を上の定義の通りとする。$H$ は $\operatorname{Re}s>a$ で正則である。$a$ が有限実数なら、$H$ は実点 $a$ の近傍へ正則に延長できない。
<!-- formal-statement-end -->

### 証明の見取り図

収束境界のすぐ右でTaylor展開を作ります。左へ移動すると、微分の符号 $(-1)^n$ と移動量の符号 $(-1)^n$ が打ち消し合い、級数の各項が非負になります。仮に境界を越えてTaylor級数が収束すれば、その和は境界より左での積分になり、収束横座標の定義に反します。

<!-- proof-start -->
### 証明

まず $\operatorname{Re}s>a$ の点の周りで、$a<b<c<\operatorname{Re}s$ を選びます（$a=-\infty$ なら任意の十分小さい有限の $b,c$ を選ぶ）。実部が $c$ 以上の近傍では、任意の非負整数 $n$ について

$$
v^n h(v)|e^{(1-z)v}|
\le K_n h(v)e^{(1-b)v},
\qquad
K_n=\sup_{v\ge0}v^ne^{-(c-b)v}<\infty.
$$

右辺は積分可能です。例えば小さい非零の複素増分 $w$ に対し、実変数 $t\in[0,1]$ について $d(e^{-twv})/dt=-wv e^{-twv}$ を積分し、$w$ で割ると

$$
\frac{e^{-wv}-1}{w}=-v\int_0^1 e^{-twv}\,dt
$$

となり、絶対値は $v e^{|w|v}$ 以下です。$|w|<\operatorname{Re}s-c$ とすれば差商も上の $n+1$ 次の評価で抑えられます。

従って[優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)を複素値の差商の実部・虚部それぞれに適用して、微分の交換を反復できます。積分変数 $v$ を固定すると

$$
\frac{d}{ds}e^{(1-s)v}=-ve^{(1-s)v}
$$

です。$H^{(n)}$ を複素変数 $s$ による $n$ 階微分（$H^{(0)}=H$）と書けば、$H$ の正則性と次の式を得ます。

$$
H^{(n)}(s)=\int_V^\infty(-v)^nh(v)e^{(1-s)v}\,dv
$$

次に $a$ が有限で、ある $r>0$ について $|s-a|<r$ に正則延長できると仮定します。$0<\epsilon<r/3$ を選び、

$$
s_1=a+\epsilon,\qquad s_2=a-\epsilon
$$

と置きます。中心 $s_1$、半径 $r-\epsilon$ の開円板は延長先の円板内にあり、

$$
|s_2-s_1|=2\epsilon<r-\epsilon
$$

です。従って[正則関数のTaylor展開](../../../解析系/CA/CA3/index.md#thm-ca3-taylor)を中心 $s_1$ に適用すると、級数は $s_2$ で有限値に収束します。以下の $H(s_2)$ は仮定した延長先での値であり、この時点では積分表示の成立を仮定していません。

$$
H(s_2)=\sum_{n=0}^\infty
\frac{(2\epsilon)^n}{n!}
\int_V^\infty v^nh(v)e^{(1-s_1)v}\,dv.
$$

各項の被積分関数は非負です。有限部分和は点ごとに単調増加するため、[単調収束定理](../../../解析系/F0/F0-00D2B/index.md#ref-limit-integral-exchange)で和と積分を交換できます。

$$
\begin{aligned}
H(s_2)
&=\int_V^\infty h(v)e^{(1-s_1)v}
\sum_{n=0}^\infty\frac{(2\epsilon v)^n}{n!}\,dv\\
&=\int_V^\infty h(v)e^{(1-s_1+2\epsilon)v}\,dv\\
&=\int_V^\infty h(v)e^{(1-s_2)v}\,dv.
\end{aligned}
$$

左辺は有限なので、$s_2<a$ でも積分が収束することになります。これは収束横座標の定義に矛盾します。
<!-- proof-end -->

例えば先ほどの $H(s)=1/(s-3/4)$ では、収束境界に実際に極が現れます。一般の非負積分では特異点が極であるとは限りません。次節で単純極という条件を別に課すのは、留数の符号からその特異点を取り除けるようにするためです。

## 2. 片側上界と留数の符号

[RHP2の余項](../RHP2/index.md#def-rhp2-remainder) $R_q$ のような符号の決まらない実関数に前節の結果を直接使うことはできません。しかし $f(v)$ が上から $e^{(\beta-1)v}$ で抑えられるなら、差

$$
e^{(\beta-1)v}-f(v)
$$

は十分遠方で非負になります。有限区間を除く操作は積分変換に整関数を加えるだけなので、零点に対応する極は変わりません。

[有理型関数](../../../解析系/CA/CA4/index.md#def-ca4-meromorphic)とは、領域内の各点で正則であるか有限位数の極を持つ関数です。単純極とは点 $a$ の近傍で

$$
g(s)=\frac{r}{s-a}+g_0(s)
$$

（$r\ne0$、$g_0$ は正則）と書ける極です。[留数](../../../解析系/CA/CA4/index.md#def-ca4-residue)を $\operatorname{Res}_{s=a}g(s)=r$ と書きます。この添字は変数 $s$ の展開中心を表します。関数がその点で正則なら留数は零とします。

<a id="thm-rhp3-landau"></a>

<!-- formal-statement-start -->
> **定理（片側Landau補題）**
>
> $\beta>0$、$f:[0,\infty)\to\mathbb R$ は可測とする。ある $C>0,V\ge0$ について

$$
|f(v)|\le Ce^v\quad(v\ge0),
\qquad f(v)\le e^{(\beta-1)v}\quad(v\ge V)
$$

> と仮定する。積分

$$
g(s)=\int_0^\infty f(v)e^{(1-s)v}\,dv
\qquad(\operatorname{Re}s>2)
$$

> が $\operatorname{Re}s>0$ に有理型延長され、$\operatorname{Re}s>\beta$ では高々単純極を持つとする。さらにすべての実数 $x>\beta$ で

$$
\operatorname{Re}\operatorname{Res}_{s=x}g(s)\ge0
$$

> とする（極でない点での留数は零）。このとき $g$ は $\operatorname{Re}s>\beta$ 全体で正則である。
<!-- formal-statement-end -->

### 証明の見取り図

非負にした関数の積分を $H$ とします。$H$ と $-g$ の差は、実点 $\beta$ 以外では正則です。もし収束横座標 $a$ が $\beta$ より右にあれば、そこには前節により特異点が存在します。

実数 $x>a$ での $H(x)\ge0$ はその留数を非負とし、$g$ の留数条件は逆の符号を要求します。単純極の係数が零になるので矛盾します。

<!-- proof-start -->
### 証明

$h(v)=e^{(\beta-1)v}-f(v)$ を $v\ge V$ で考えます。これは可測で非負です。$\sigma>\max(2,\beta)$ なら

$$
0\le h(v)e^{(1-\sigma)v}
\le e^{(\beta-\sigma)v}+Ce^{(2-\sigma)v}
$$

なので積分可能です。従って[収束横座標](#def-rhp3-abscissa) $a$ が存在します。

$H$ を前節の積分とすると、十分右で

$$
H(s)=\frac{e^{(\beta-s)V}}{s-\beta}
-g(s)+\int_0^V f(v)e^{(1-s)v}\,dv.
$$

第一項は指数関数を $V$ から積分して得ました。最後の有限区間積分は $|f(v)|\le Ce^V$ と $v\le V$ から任意のコンパクト集合で微分の交換ができ、整関数です。右辺は $H$ の正の半平面への有理型延長を与えます。

仮に $a>\beta$ とします。この場合 $a$ は有限です。[恒等定理](../../../解析系/CA/CA3/index.md#thm-ca3-isolated-zeros-identity)（有理型関数の場合は極の近傍へも一致を延長）で右辺は $\operatorname{Re}s>a$ で $H$ に一致します。

[非負積分の収束境界の特異性](#thm-rhp3-positive-integral)によれば実点 $a$ で正則にはなりません。一方、右辺の第一項と最後の項は $a$ の近傍で正則なので、$g$ は $a$ で単純極を持つはずです。

$r=\operatorname{Res}_{s=a}g(s)$ と置きます。実数 $x>a$ では $H(x)\ge0$ であるから

$$
0\le\lim_{x\downarrow a}(x-a)H(x)=-r.
$$

ここで極が高々単純という条件により有限の極限が存在します。特に $r$ は実数で $r\le0$ です。仮定より $\operatorname{Re}r\ge0$ なので $r=0$ となります。単純極の主要部が消え、$g$ は $a$ で正則となって矛盾します。

ゆえに $a\le\beta$（$a=-\infty$ を含む）です。[非負積分の正則性](#thm-rhp3-positive-integral)から $H$ は $\operatorname{Re}s>\beta$ 全域で正則です。

先ほどの等式を $g$ について解き、十分右での一致と[恒等定理](../../../解析系/CA/CA3/index.md#thm-ca3-isolated-zeros-identity)（極を除いた正則領域で適用し、極の近傍では有理型の一致に延長する）を使えば、$g$ も同じ半平面で正則であることが従います。
<!-- proof-end -->

この補題は $f$ の絶対値の小ささを要求していません。例えば $\beta=2/3$、$a=3/4$、$f(v)=-e^{(a-1)v}$ なら上界は成立しますが、変換は

$$
g(s)=-\frac1{s-a}
$$

となり、留数は $-1$ です。留数条件を外すと結論が壊れます。

また $f(v)=-ve^{(a-1)v}$ なら留数は零でも二重極が残ります。単純極の条件も不可欠です。

## 3. 二次文字を選んで相殺を避ける

法 $q$ の[Dirichlet文字](../../ANT/ANT3/index.md#def-ant3-character) $\psi$ と、$q$ に互いに素な奇素数 $d$ を取ります。[Legendre記号](../../NT/NT3/index.md#def-nt3-legendre-symbol) を用いると、法 $qd$ の文字
$$
n\longmapsto \psi(n)\left(\frac nd\right)
$$
が得られます。これは[RHP2の重み](../RHP2/index.md#def-rhp2-weight)に現れる積文字で、二次捻りともいいます。

[RHP2の零点留数](../RHP2/index.md#thm-rhp2-residue)の分子は、元の文字の零点位数の総和から積文字の零点位数の総和を引いたものです。元の文字の零点を調べたいときには、積文字が同じ範囲に零点を持たないように選ぶ必要があります。

固定した法 $q$、整数 $d_0$ が表す既約剰余類（$\gcd(d_0,q)=1$）、実数 $\beta>1/2$、高さ $H\ge0$ に対して、調査範囲を

$$
W_{\beta,H}=\{s\in\mathbb C:
\operatorname{Re}s\ge\beta,\ |\operatorname{Im}s|\le H\}
$$

とします。右端は無限ですが、[RHP1の境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary)と[Dirichlet L関数のEuler積](../../ANT/ANT3/index.md#thm-ant3-l-euler)から、零点を探す必要があるのは実部が $1$ 未満の部分だけです。以下では $1/2<\beta<1$ とします。

### 二次捻りの零点密度評価という入力

固定版の [QuadraticTwist.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean) の存在補題は、単に素数が無限に存在するという事実より強い定量的入力を使います。ここでは同ファイルの原始文字に対する評価を引用し、そこから一般の法・指定剰余類での選択までを導きます。

$\delta=(\beta-1/2)/9>0$ とし、[原始文字](../../ANT/ANT3/index.md#def-ant3-primitive) $\psi_*$ の法を $M$ とします。実数 $U>0$ に対し、次の三条件

$$
d\equiv7\pmod8,\qquad \gcd(M,d)=1,\qquad Md\le U^2
$$

を満たし、捻ったL関数が $W_{\beta,H}$ に零点を持つ素数 $d$ の個数は、十分大きな $U$ に対して

$$
\#\{d\text{ satisfying these conditions}\}
\le C_{\psi_*,\delta,H}U^{2-\delta}
$$

となります（同ファイルの exists_card_zero_quadTwist_le）。この入力は零点の延べ個数ではなく、少なくとも一つの零点を持つ素数の個数を評価しています。

その計算の仕組みを見ておきます。同ファイルの thetaTailIntegral は、文字を係数とするtheta級数と、その係数に[Möbius関数](../../NT/NT4/index.md#def-nt4-mobius)を掛けたtheta級数の絶対値を、$u>1/U$ で $du/u$ に関して積分した非負量です。これを $J_d$ と書きます。

ここで $j\in\{0,1\}$ は捻った文字の偶奇を表す添字です。$d\equiv7\pmod8$ なら[第一補充法則](../../NT/NT3/index.md#thm-nt3-supplement-minus-one)で $(-1/d)=-1$ となるため、捻った文字の $-1$ での値は

$$
-\psi_*(-1)=(-1)^j
$$

です。従って固定した $\psi_*$ に対して同じ $j$ をすべての $d$ に使えます。

整数 $v$ への拡張では、正整数 $n=2^k n_{\mathrm{odd}}$ の奇数部分 $n_{\mathrm{odd}}$ を用います。[Jacobi記号](../../NT/NT3/index.md#def-nt3-jacobi)を分母1の場合にも空積の1として拡張し、係数を

$$
c_v(n)=\psi_*(n)(-v/n_{\mathrm{odd}})_J
$$

とした同じ積分を $J_v$ と呼びます（添字 $v$ は整数で、前節の積分変数ではありません）。素数 $d$ についての元の積分と $J_v$ の $v=d$ の場合の一致は直後に示します。

原始かつ非主の捻りで法 $Md\le U^2$、所定の窓内に零点があれば、十分大きな $U$ で元の積分は $U^{2\delta}$ より大きくなります（eventually_rpow_lt_thetaTailIntegral）。また $|\psi_*(n)|\le1$ なので、固定した偶奇 $j$ について

$$
\sum_{1\le v\le U^2}J_v\le C U^{2+\delta}
$$

となります（sum_thetaTailIntegral_le）。この二つが解析的な入力です。積文字が原始かつ非主になる理由は次の定理の証明で確認します。

以下では分母が奇素数ならLegendre記号、一般の正の奇数ならJacobi記号（添字 $J$ を省略）とします。[Legendre記号の乗法性](../../NT/NT3/index.md#prop-nt3-legendre-multiplicative)と[平方剰余の相互法則](../../NT/NT3/index.md#thm-nt3-quadratic-reciprocity)により、$d\equiv7\pmod8$ なら、$n=2^k n_{\mathrm{odd}}$ に対して

$$
(n/d)=(2/d)^k(n_{\mathrm{odd}}/d)
=(-d/n_{\mathrm{odd}})
$$

となります。右辺のJacobi記号は分母が1の場合も含めています。[平方剰余の第二補充法則](../../NT/NT3/index.md#thm-nt3-supplement-two)から $(2/d)=1$ です。$n_{\mathrm{odd}}$ と $d$ が互いに素な場合、[Jacobi記号の相互法則](../../NT/NT3/index.md#prop-nt3-jacobi-laws)で

$$
(n_{\mathrm{odd}}/d)
=(-1)^{(n_{\mathrm{odd}}-1)/2}(d/n_{\mathrm{odd}})
=(-d/n_{\mathrm{odd}})
$$

となります。最後は[第一補充法則](../../NT/NT3/index.md#thm-nt3-supplement-minus-one)と[Jacobi記号の乗法性](../../NT/NT3/index.md#prop-nt3-jacobi-laws)を各素因子に使っています。$d\mid n_{\mathrm{odd}}$ の場合は両辺が零です。従って素数についての $J_d$ は整数に広げた平均の中に含まれ、非負性から

$$
\#\{\text{零点を持つ }d\}\,U^{2\delta}
\le \sum_{1\le v\le U^2}J_v
\le C U^{2+\delta}.
$$

$U^{2\delta}>0$ で割ると指数 $2-\delta$ が出ます。theta級数の平均評価と三直線評価そのものの証明は上記固定版の各補題を入力とするもので、本講のLandau補題の証明とは区別します。

<a id="thm-rhp3-twist-window"></a>

<!-- formal-statement-start -->
> **定理（二次捻りによる有限高さの零点分離）**
>
> 正整数 $q$ は $8$ の倍数、整数 $d_0$ は $d_0\equiv7\pmod8$、$\gcd(d_0,q)=1$ を満たすとする。任意の $\beta>1/2$、$H\ge0$ に対し、上記の原始文字の零点密度評価を用いると、素数 $d\equiv d_0\pmod q$ で次を満たすものが存在する。
>
> 法 $q$ のすべての文字 $\psi$ および $s\in W_{\beta,H}$ に対し

$$
E_{\psi(\cdot/d)}(s)\ne0.
$$

> ここで $E_\eta$ は主文字の極を取り除いた[RHP2の整関数](../RHP2/index.md#def-rhp2-remainder)である。
<!-- formal-statement-end -->

### 証明の見取り図

元の文字を原始化し、有限Euler因子が正の半平面で零点を作らないことを利用します。捻りが零点を持つ素数の個数は、原始文字の評価を有限個足し合わせても $X^{1-\eta}$ 程度にしか増えません。この個数上界からそのような素数の逆数和は収束しますが、指定した剰余類全体の逆数和は発散します。

<!-- proof-start -->
### 証明

$\beta\ge1$ の場合は $\beta'=3/4$ の結果から範囲を狭めればよいので、$1/2<\beta<1$ とします。$8\mid q$、$d\equiv d_0\pmod q$ から $d\equiv7\pmod8$ かつ $\gcd(q,d)=1$ です。

法 $q$ の文字 $\psi$ を誘導する原始文字 $\psi_*$ の法を $M\mid q$ とします。$\gcd(M,d)=1$ なので、原始文字 $\psi_*$ と法 $d$ の原始二次文字の積は法 $Md$ の原始文字です。

実際、[中国剰余定理](../../NT/NT1/index.md#thm-nt1-crt-constructive)で単数群を法 $M$ と法 $d$ の直積に分けます。真の約数 $D$ が $Md$ を割るなら
$$
D=D_1D_2,\qquad D_1\mid M,\qquad D_2\mid d
$$
と書け、少なくとも一方は真の約数です。

積文字が法 $D$ から誘導されると仮定します。第二座標を1に固定すると、第一座標の文字 $\psi_*$ が法 $D_1$ から誘導されることになります。同様に第一座標を1に固定すると、二次文字が法 $D_2$ から誘導されることになります。

少なくとも一方の法が真の約数であるため、いずれかの原始性に反します。法 $d$ の二次文字は非主文字であり、素数法の真の約数は1のみなので原始文字です。第二座標に非主文字が残るため、積文字も非主です。

$\psi(\cdot/d)$ はこの原始文字から法 $qd$ へ誘導されます。[原始化による零点保存](../RHP1/index.md#prop-rhp1-imprimitive-strip)より、実部が正の点では二つのL関数の零点位数は一致します。特に $W_{\beta,H}$ での零点の有無は同じです。

$X\ge1$ とし、$U=\sqrt{qX}$ と選びます。$d\le X$ なら $Md\le qX=U^2$ です。従って原始文字の個数評価から、固定した $\psi$ に対し零点を持つ捻りの素数の個数は

$$
C_{\psi_*,\delta,H}(\sqrt{qX})^{2-\delta}
=C_{\psi_*,\delta,H}q^{1-\delta/2}X^{1-\delta/2}
$$

以下です。法 $q$ の文字は有限個なので、すべての文字について和を取っても定数が変わるだけです。ある文字の捻りが範囲内に零点を持つ素数を数えた個数 $B(X)$ は、$\eta=\delta/2>0$ として

$$
B(X)\le C'X^{1-\eta}
$$

を満たします（有限の小さい $X$ は定数に吸収する）。

もし指定剰余類のすべての素数がこの集合に入るなら、$2^k<d\le2^{k+1}$ における逆数和は

$$
\sum_{\substack{2^k<d\le2^{k+1}\\d\equiv d_0\pmod q\\d\text{ prime}}}\frac1d
\le2^{-k}B(2^{k+1})
\le C'2^{1-\eta}2^{-k\eta}.
$$

右辺を $k\ge0$ で足した等比級数は公比 $2^{-\eta}<1$ なので収束します。これは[既約剰余類の素数の逆数和の発散](../../ANT/ANT4/index.md#cor-ant4-reciprocal-divergence)に矛盾します。

従って、どの文字の捻りも $W_{\beta,H}$ で零点を持たない素数が存在します。積文字は非主なので $E_{\psi(\cdot/d)}$ はそのL関数そのものです。
<!-- proof-end -->

例えば $q=8,d_0=7,\beta=3/4,H=10$ なら、$\gcd(7,8)=1$ であり、

$$
\delta=\frac1{36},\qquad \eta=\frac1{72}
$$

です。上記の個数評価は $O(X^{71/72})$ となります。この評価だけではどの特定の素数が使えるかまでは分かりません。

高さ $H$ を任意に大きく取れますが、選ばれる $d$ は $H$ に依存してよく、単一の $d$ が全高さで使えるとは結論していません。

## 4. 片側評価から零点を排除する

ここまでで、片側Landau補題に必要な実点での留数符号を、二次文字を選ぶことで確保できるようになりました。調べたい一つの零点候補 $\rho$ を先に固定するのが重要です。

<a id="thm-rhp3-one-sided-criterion"></a>

<!-- formal-statement-start -->
> **定理（片側余項上界による零点不存在判定）**
>
> $q,d_0$ は[有限高さの零点分離](#thm-rhp3-twist-window)の条件を満たし、$\beta>1/2$ とする。同定理の零点密度評価を入力とする。すべての素数 $d\equiv d_0\pmod q$ について、[RHP2の余項](../RHP2/index.md#def-rhp2-remainder) $R_q$（補助素数 $d$ を固定したときの余項）が、$d$ に依存してよい十分大きな実数 $y$ に対し

$$
R_q(y)\le y^{\beta-1}
$$

> を満たすと仮定する。このとき、法 $q$ の任意の文字 $\psi$ と $\rho\ne1$、$\operatorname{Re}\rho>\beta$ に対し

$$
L(\rho,\psi)\ne0.
$$
<!-- formal-statement-end -->

### 証明の見取り図

高さを $|\operatorname{Im}\rho|$ に選べば、実軸と零点候補を同時に含む範囲で積文字の零点をなくせます。実軸上の留数は非負になります。そこで[片側Landau補題](#thm-rhp3-landau)を使うと、候補 $\rho$ での留数が零となります。分子は非負整数の和なので、個別の元の文字の零点位数も零となります。

<!-- proof-start -->
### 証明

$\beta\ge1$ なら[RHP1の境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary)と[Dirichlet L関数のEuler積](../../ANT/ANT3/index.md#thm-ant3-l-euler)で結論が従うので、$1/2<\beta<1$ とします。

$\psi,\rho$ を固定し、[有限高さの零点分離](#thm-rhp3-twist-window)に $H=|\operatorname{Im}\rho|$ を代入して、適合する素数 $d$ を一つ選びます。この $d$ に対する余項と変換を $f(v)=R_q(e^v)$、$g_q(s)$ とします。

[RHP2のMellin表示](../RHP2/index.md#thm-rhp2-mellin)とその後の粗い評価から、$v\ge0$ で $v\le e^v$ を使うと

$$
|f(v)|\le5v+|c_q|\le(5+|c_q|)e^v
$$

です。余項は連続で可測であり、仮定より十分大きい $v$ では

$$
f(v)\le (e^v)^{\beta-1}=e^{(\beta-1)v}.
$$

[重み付き余項変換の零点留数](../RHP2/index.md#thm-rhp2-residue)により、$g_q$ は正の半平面へ有理型延長され、高々単純極を持ちます。選んだ $d$ の積文字は調査範囲内で非零なので、積文字側の零点位数はすべて零です。

ここで $\widehat U_q$ は法 $q$ の全Dirichlet文字の集合、$\varphi(q)$ は[Eulerのφ関数](../../NT/NT2/index.md#def-nt2-euler-phi)です。$\operatorname{ord}_s E_\chi$ は整関数 $E_\chi$ の点 $s$ での零点位数であり、非零なら0です。

変換の変数を $z$ とし、留数を取る点を $s$ と区別すると、$\operatorname{Re}s>\beta$、$|\operatorname{Im}s|\le H$、$s\ne1$ では

$$
\operatorname{Res}_{z=s}g_q(z)
=\frac{n(s)}{\varphi(q)s(1-s)},
\qquad n(s)=\sum_{\chi\in\widehat U_q}\operatorname{ord}_s E_\chi.
$$

実数 $x\in(\beta,1)$ では $x(1-x)>0$ で、$n(x)$ は非負整数です。よって留数は非負実数です。

$x=1$ では[零点留数の定理](../RHP2/index.md#thm-rhp2-residue)により除去可能です。$x>1$ では[Dirichlet L関数のEuler積](../../ANT/ANT3/index.md#thm-ant3-l-euler)により各零点位数が零なので留数も零です。ここで $x=1$ に分母 $x(1-x)$ の式を代入してはいません。

以上により[片側Landau補題](#thm-rhp3-landau)のすべての仮定が成立し、$g_q$ は $\operatorname{Re}s>\beta$ で正則となります。従って候補 $\rho$ における留数は零です。

$$
0=\frac{n(\rho)}{\varphi(q)\rho(1-\rho)}.
$$

$\varphi(q)>0$、$\operatorname{Re}\rho>\beta>0$ から $\rho\ne0$、また仮定から $\rho\ne1$ です。分母を掛ければ $n(\rho)=0$ です。各位数が非負整数なので $\operatorname{ord}_\rho E_\psi=0$、すなわち $E_\psi(\rho)\ne0$ です。

非主文字では $E_\psi=L(s,\psi)$ であり、主文字では $E_\psi(s)=(s-1)L(s,\psi)$ で、$\rho-1\ne0$ です。どちらの場合も $L(\rho,\psi)\ne0$ です。
<!-- proof-end -->

この結果の量化順は

$$
\forall d\text{ in the class}\ \exists Y_d\
\forall y\ge Y_d:\ R_q(y)\le y^{\beta-1}
$$

です。補助素数 $d$ を $\rho$ に応じて後から選ぶので、上界は選ばれ得るすべての $d$ について必要です。一方で $Y_d$ を $d$ に関して一様に取る必要はありません。

## 5. 整数上の片側評価を実数へ広げる

後続の算術的構成では整数で和を打ち切って評価する方が自然です。片側Landau補題には全実数上の評価が必要なので、その隙間を埋めます。

まず [von Mangoldt関数](../../NT/NT8/index.md#def-nt8-von-mangoldt) の和 $P(t)=\sum_{n\le t}\Lambda(n)$ に $P(t)\le6t$ という初歩的な評価を用意します。

整数 $N\ge2$、$m=\lfloor N/2\rfloor$、$k=N-m$ とすると、[約数和と階乗恒等式](../../NT/NT8/index.md#prop-nt8-von-mangoldt-divisor-sum)を三つの階乗に適用して

$$
\log {N\choose m}
=\sum_{n\le N}\Lambda(n)
\left(\left\lfloor\frac Nn\right\rfloor-
\left\lfloor\frac mn\right\rfloor-
\left\lfloor\frac kn\right\rfloor\right).
$$

括弧内は $0$ または $1$ です。実際 $N=m+k$ なので、床関数の差は $m/n,k/n$ の小数部分の和を床関数で切り下げた値です。$k<n\le N$ では $m/n,k/n<1$ かつ $1\le N/n<2$ となるため、その差は $1$ です。従って

$$
P(N)-P(k)\le\log{N\choose m}\le N\log2.
$$

$P(1)=0$、$k<N$、$m\ge N/3$ なので、帰納法の仮定 $P(k)\le6k$ を使えます。さらに $N\log2\le2N\le6m$ ですから

$$
P(N)\le6k+N\log2\le6k+6m=6N.
$$

実数 $t\ge1$ では $P(t)=P(\lfloor t\rfloor)\le6t$ です。

<a id="prop-rhp3-discrete-extension"></a>

<!-- formal-statement-start -->
> **命題（余項の整数評価から実数評価への拡張）**
>
> 奇素数 $d$ と正整数 $q$ は互いに素とし、$R_q$ は[RHP2の余項](../RHP2/index.md#def-rhp2-remainder)とする。$1\le y\le z$ に対して

$$
|R_q(z)-R_q(y)|\le13\log(z/y).
$$

> 特に $y\ge2$ とすると

$$
R_q(y)\le R_q(\lfloor y\rfloor)+26/y.
$$

> $C>0$、$-1\le t\le0$、$\epsilon>0$ とし、十分大きな全整数 $N$ において $R_q(N)\le C N^t$ と仮定する。このとき十分大きな全実数 $y$ において

$$
R_q(y)\le y^{t+\epsilon}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

余項の差を素数冪の計数誤差の積分で表すと、単位幅を移動しても変化は $O(1/y)$ に限られます。整数上の冪による上界と合わせ、余分な定数を小さな指数 $\epsilon$ で吸収します。

<!-- proof-start -->
### 証明

$A(u)=\sum_{n\le u}\lambda_{d,q}(n)$ と書きます。[重みの定義](../RHP2/index.md#def-rhp2-weight)では、$\Lambda(n)$ に掛かる二次文字の因子が $0,1,2$ のいずれかで、指示関数が $0$ または $1$ です。

従って $0\le\lambda_{d,q}(n)\le2\Lambda(n)$ であり、項ごとに足すと

$$
0\le A(u)\le2P(u)\le12u
$$

です。従って

$$
\left|A(u)-u/\varphi(q)\right|\le13u
\qquad(u\ge1).
$$

[余項の定義](../RHP2/index.md#def-rhp2-remainder)にある有限和の各項を積分に戻します。

$$
\begin{aligned}
\sum_{n\le y}\lambda_{d,q}(n)(1/n-1/y)
&=\sum_{n\le y}\lambda_{d,q}(n)\int_n^y u^{-2}\,du\\
&=\int_1^y A(u)u^{-2}\,du.
\end{aligned}
$$

ここで $\lambda_{d,q}(1)=0$ です。主項は $\log y/\varphi(q)=\int_1^y u^{-1}/\varphi(q)\,du$ ですから

$$
R_q(y)=\int_1^y\frac{A(u)-u/\varphi(q)}{u^2}\,du-c_q.
$$

よって $1\le y\le z$ のとき、差を取り絶対値を評価すると

$$
|R_q(z)-R_q(y)|\le
\int_y^z\frac{13}{u}\,du=13\log(z/y)
\le13(z-y)/y.
$$

最後は $\log(1+w)\le w$（$w\ge0$）によります。

実数 $y\ge2$ に対して $N=\lfloor y\rfloor$ とします。$y/2\le N\le y$、$0\le y-N<1$ なので

$$
R_q(y)-R_q(N)\le13(y-N)/N\le26/y.
$$

さらに $t\in[-1,0]$ なら $N^t\le(y/2)^t\le2y^t$ です。$y^{-1}\le y^t$ でもあるから、整数上の仮定を $N$ に適用して

$$
R_q(y)\le C N^t+26/y\le(2C+26)y^t.
$$

$\epsilon>0$ なら $y^\epsilon\to\infty$ です。従って $N$ が整数評価の範囲に入り、かつ $y^\epsilon\ge2C+26$ となる十分大きな $y$ では、結論を得ます。
<!-- proof-end -->

例えば $R_q(N)\le 10 N^{-2/5}$ が十分大きな全整数で成立するとします。任意の $\epsilon=1/20$ に対し $y^\epsilon\ge46$ なら $R_q(y)\le y^{-7/20}$ です。ここで整数評価が成立し始める点の条件も別に必要です。

### 一般の法への接続

[片側余項上界による零点不存在判定](#thm-rhp3-one-sided-criterion)は、法が8の倍数の場合を扱います。しかし任意の正整数 $Q$ に対し

$$
q=18480Q,\qquad d_0=q/2-1
$$

と選べば、$18480=16\cdot1155$ より $q/2$ は8の倍数なので $d_0\equiv7\pmod8$ です。

また $q=2m$、$m$ は偶数であり、$\gcd(m-1,2m)$ は $2$ を割る奇数だから1です。

もしこの剰余類のすべての補助素数 $d$ に対し、任意の $\epsilon>0$ について十分大きい実数 $y$ で $R_q(y)\le y^{-1/2+\epsilon}$ が成立すれば、任意の $\operatorname{Re}\rho>1/2$ に対して

$$
0<\epsilon<\operatorname{Re}\rho-1/2,\qquad
\beta=1/2+\epsilon
$$

と選ぶことができます。法 $Q$ の文字を法 $q$ へ誘導すると、[原始化による零点保存](../RHP1/index.md#prop-rhp1-imprimitive-strip)の有限Euler因子の議論により、正の半平面で元の零点は保存されます。

法 $q$ の零点不存在から法 $Q$ の零点不存在が従い、[GRHの同値な定式化](../RHP1/index.md#prop-rhp1-grh-equivalence)へ接続します。

ここで仮定した片側評価はまだ導出していません。次講以降は、この評価を与える算術的不等式とその補助評価を組み立てます。

## 6. 演習

### Level A：基本操作

<a id="ex-rhp3-a1"></a>

#### A1. 収束横座標

$h(v)=e^{-v/3}$、$V=1$ とする。[収束横座標](#def-rhp3-abscissa)と積分変換を求めよ。

- Level: A
- ID: RHP3-A1

<!-- solution-start -->
**詳細解答。** $h$ は連続非負です。$\sigma=2$ で有限なので定義を適用できます。積分の指数は $(2/3-s)v$ となり、$\operatorname{Re}s>2/3$ で

$$
H(s)=\int_1^\infty e^{-(s-2/3)v}\,dv
=\frac{e^{2/3-s}}{s-2/3}.
$$

実数 $\sigma=2/3$ では被積分関数は1、左では指数増加するので、収束横座標は $2/3$ です。
<!-- solution-end -->

<a id="ex-rhp3-a2"></a>

#### A2. 非負関数の変換

$f(v)=-e^{-v/4}$、$\beta=2/3$、$V=0$ とする。[片側Landau補題](#thm-rhp3-landau)の証明で定めた $g,H$ を計算し、同補題のどの仮定が破れているか確認せよ。

- Level: A
- ID: RHP3-A2

<!-- solution-start -->
**詳細解答。** $|f(v)|=e^{-v/4}\le e^v$、$f(v)\le e^{-v/3}$ なので成長条件と片側条件は成立します。$h(v)=e^{-v/3}+e^{-v/4}$ です。$g$ と $H$ の積分がともに収束する $\operatorname{Re}s>3/4$ では

$$
\begin{aligned}
g(s)&=-\int_0^\infty e^{(3/4-s)v}\,dv=-\frac1{s-3/4},\\
H(s)&=\int_0^\infty \bigl(e^{(2/3-s)v}+e^{(3/4-s)v}\bigr)\,dv\\
&=\frac1{s-2/3}+\frac1{s-3/4}.
\end{aligned}
$$

右辺の有理関数がそれぞれの有理型延長を与えます。

$g$ の極は $3/4>2/3$ で単純ですが、留数が $-1<0$ です。従って留数の非負条件が破れています。
<!-- solution-end -->

<a id="ex-rhp3-a3"></a>

#### A3. 零点位数と分母

$q=8$、$\rho=3/4$、元の文字の零点位数の総和が $2$、積文字はすべて非零だとする。変換の留数を求めよ。

- Level: A
- ID: RHP3-A3

<!-- solution-start -->
**詳細解答。** 法8の単数は $1,3,5,7$ なので [Eulerのφ関数](../../NT/NT2/index.md#def-nt2-euler-phi)は $\varphi(8)=4$ です。[RHP2の零点留数](../RHP2/index.md#thm-rhp2-residue)を適用すると

$$
r=\frac{2-0}{4(3/4)(1/4)}
=\frac2{3/4}=\frac83>0.
$$

実数 $\rho$ が0と1の間にあることが符号を決めています。
<!-- solution-end -->

<a id="ex-rhp3-a4"></a>

#### A4. 床関数の誤差

$y=10.5$ とする。[整数評価から実数評価への拡張](#prop-rhp3-discrete-extension)の証明で用いた $13(y-\lfloor y\rfloor)/\lfloor y\rfloor$ と $26/y$ を比較せよ。

- Level: A
- ID: RHP3-A4

<!-- solution-start -->
**詳細解答。** $N=10$、$y-N=1/2$ なので第一の評価は $13(1/2)/10=13/20=0.65$ です。第二の評価は $26/(21/2)=52/21$ です。$13/20<52/21$ なので、後者は粗いですが床関数に依存しない単純な形を得ています。
<!-- solution-end -->

### Level B：仮定の必要性と指数の会計

<a id="ex-rhp3-b1"></a>

#### B1. 留数が零でも残る極

$\beta=2/3$、$a=3/4$、$f(v)=-ve^{(a-1)v}$ とする。成長条件と片側条件を確認し、積分変換と実点の留数を計算せよ。

- Level: B
- ID: RHP3-B1

<!-- solution-start -->
**詳細解答。** $v\ge0$ で $v\le e^v$、$e^{(a-1)v}\le1$ なので $|f(v)|\le e^v$ です。また $f(v)\le0<e^{(\beta-1)v}$ です。$\operatorname{Re}s>a$ で部分積分すると

$$
\begin{aligned}
g(s)&=-\int_0^\infty ve^{-(s-a)v}\,dv\\
&=-\frac1{s-a}\int_0^\infty e^{-(s-a)v}\,dv
=-\frac1{(s-a)^2}.
\end{aligned}
$$

境界項は $v e^{-(s-a)v}\to0$ なので消えます。実点 $a$ で $(s-a)^{-1}$ の係数は零で、他の点も正則です。従って実点での留数はすべて零ですが、二重極が残ります。[片側Landau補題](#thm-rhp3-landau)の単純極条件を外すことはできません。
<!-- solution-end -->

<a id="ex-rhp3-b2"></a>

#### B2. 零点を持つ素数の逆数和

$\beta=4/5$ とし、第3節の条件を満たす固定した法 $q$、既約剰余類 $d_0$ と高さ $H$ について、同節の個数評価を用いる。$\delta,\eta$ を計算し、零点を持つ捻りの素数の逆数和の収束を示せ。

- Level: B
- ID: RHP3-B2

<!-- solution-start -->
**詳細解答。** $\beta-1/2=3/10$ なので $\delta=(3/10)/9=1/30$、$\eta=\delta/2=1/60$ です。$U=\sqrt{qX}$ を入れると $U^{2-\delta}=(qX)^{59/60}$ です。有限個の原始文字について定数を足せば、個数は $B(X)\le C X^{59/60}$ です。

$$
\sum_{\substack{2^j<d\le2^{j+1}\\d\text{ bad}}}\frac1d
\le C2^{-j}2^{(j+1)59/60}
=C2^{59/60}2^{-j/60}.
$$

$j\ge0$ の等比級数の公比は $2^{-1/60}<1$ です。従って逆数和が収束します。全剰余類の素数がここに含まれることは[逆数和の発散](../../ANT/ANT4/index.md#cor-ant4-reciprocal-divergence)に反します。
<!-- solution-end -->

<a id="ex-rhp3-b3"></a>

#### B3. 整数評価の指数を実数へ移す

ある固定した $d,q$ に対し十分大きな整数 $N$ で $R_q(N)\le 5N^{-9/20}$ が成立するとする。十分大きな実数 $y$ で $R_q(y)\le y^{-2/5}$ を示せ。

- Level: B
- ID: RHP3-B3

<!-- solution-start -->
**詳細解答。** $t=-9/20\in[-1,0]$、$\epsilon=1/20$ とします。[整数評価から実数評価への拡張](#prop-rhp3-discrete-extension)の中間式から

$$
R_q(y)\le(2\cdot5+26)y^{-9/20}
=36y^{-9/20}.
$$

$y^{1/20}\ge36$、すなわち $y\ge36^{20}$ なら

$$
36y^{-9/20}\le y^{1/20-9/20}=y^{-2/5}.
$$

さらに $\lfloor y\rfloor$ が整数評価の成立範囲に入るように下限を大きく取ります。
<!-- solution-end -->

<a id="ex-rhp3-b4"></a>

#### B4. 一つの候補と全高さを区別する

$\rho=3/4+12i$、$\beta=2/3$ とし、法 $q$ と剰余類 $d_0$ は第3節の条件を満たすとする。片側判定に必要な高さと、余項上界の量化順を記せ。高さ12で選んだ補助素数を高さ20でも使えると結論してよいか。

- Level: B
- ID: RHP3-B4

<!-- solution-start -->
**詳細解答。** $3/4>2/3$ なので候補は排除対象です。[有限高さの零点分離](#thm-rhp3-twist-window)に $H=|\operatorname{Im}\rho|=12$ を代入します。これで候補と実軸上の $x>\beta$ が範囲に入ります。

余項上界は全補助素数について、各 $d$ に対してある $Y_d$ が存在し、全 $y\ge Y_d$ で $R_q(y)\le y^{-1/3}$ となることを要求します。

高さ12の非零性は高さ20の範囲の非零性を保証しません。高さ20については改めて存在定理を適用できますが、同じ $d$ が選べるとは限りません。
<!-- solution-end -->

### Level C：片側判定の統合

<a id="ex-rhp3-c1"></a>

#### C1. 任意の法への帰結

法 $Q=5$ を考える。$q=18480Q$、$d_0=q/2-1$ とする。すべての素数 $d\equiv d_0\pmod q$ について、十分大きな全整数 $N$ で

$$
R_q(N)\le C_d N^{-1/2+1/20}
$$

が成立すると仮定する（$C_d>0$）。法5の文字の零点 $\rho$ で $\operatorname{Re}\rho>3/5$、$\rho\ne1$ のものが存在しないことを示せ。

- Level: C
- ID: RHP3-C1

<!-- solution-start -->
**詳細解答。** $q=92400$、$d_0=46199$ です。$8\mid q$、$d_0=8\cdot5774+7$ です。また $q-2d_0=2$、$d_0$ は奇数なので $\gcd(q,d_0)=1$ です。

固定した各 $d$ に[整数評価から実数評価への拡張](#prop-rhp3-discrete-extension)を使います。$t=-1/2+1/20=-9/20$ と $\epsilon=1/20$ により、十分大きな実数 $y$ では

$$
R_q(y)\le y^{t+\epsilon}
=y^{-2/5}=y^{3/5-1}.
$$

成立し始める点は $d$ に依存して構いません。$\beta=3/5>1/2$ として[片側余項上界による零点不存在判定](#thm-rhp3-one-sided-criterion)を適用します。

従って法 $q$ の全文字について $\operatorname{Re}\rho>3/5$、$\rho\ne1$ の零点はありません。

法5の文字 $\psi$ を法 $q$ に誘導した文字を $\widetilde\psi$ とすれば、[有限Euler因子による零点保存](../RHP1/index.md#prop-rhp1-imprimitive-strip)と同じ因子表示から

$$
L(\rho,\widetilde\psi)
=L(\rho,\psi)
\prod_{\substack{p\mid q\\p\nmid5}}
(1-\psi(p)p^{-\rho}).
$$

$\operatorname{Re}\rho>3/5$ なら

$$
|\psi(p)p^{-\rho}|\le p^{-3/5}<1
$$

なので各因子は非零です。左辺は非零ですから $L(\rho,\psi)\ne0$ です。

ここで得た範囲は実部 $3/5$ より右であり、同じ片側判定で臨界線まで近づくには、任意に小さい正の指数余裕について同様の上界を得ることが必要です。
<!-- solution-end -->

## 7. 固定版資料と次講

自然言語版 [Ye Yu, Part 1 §2.2–2.3](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Proof_EN.md) のLemma 2.2、Theorem 2.3、Proposition 2.4(1) に対応します。形式証明の固定版では次の箇所に対応します。

| 本講の内容 | Leanの宣言・ファイル |
|---|---|
| 非負積分の収束境界と片側判定 | [Landau.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean) の IsPolar.landau |
| 二次捻りの選択 | [QuadraticTwist.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/QuadraticTwist.lean) の exists_entireL_quadTwist_ne_zero、zero_density_quadTwist |
| 片側零点判定 | [Criterion.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean) の New.LFunction_ne_zero_of_primeRemainder_le |
| 整数から実数への拡張 | [OneSidedBound.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean) の primeRemainder_sub_primeRemainder_floor_le、natFloor_rpow_le_two_mul_rpow |

自然言語版は素数定理による剰余類内の素数個数と零点密度評価を比較します。可読版Leanは逆数に対数重みを付けた和の発散を使います。本講では既習の素数の逆数和の発散と二進区間評価に置き換え、素数定理を入力せずに同じ存在結論を導きました。零点密度の解析的な二つの評価は引用した入力であり、原典照合・その全証明の再構成とは区別します。

次講では余項の片側上界を実際に生み出すための主不等式(M)と補助評価(B)/(C)を学びます。
