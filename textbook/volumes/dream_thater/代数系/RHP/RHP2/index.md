# RHP2 重み付き素数冪和とMellin・Perron反転

[RHP1](../RHP1/index.md)で零点の位置・位数・原始化を区別しました。[ANT7の一次平滑化した明示公式](../../ANT/ANT7/index.md#thm-ant7-smoothed-explicit-formula)ではζの零点を素数冪和に戻しました。ここでは複数のDirichlet L関数を一つの非負の算術的重みに結び付けます。目標は、素数冪側の主項を取り除いた関数の積分変換に、どの零点がどの符号で現れるかを確定することです。零点を実際に排除する片側評価は次講以降の課題です。

## 1. 二つの条件を同時に課す重み

奇素数 $d$ と正整数 $q$ を固定し、$\gcd(d,q)=1$ とします。

$\chi_K(n)=(n/d)$ は [Legendre 記号](../../NT/NT3/index.md#def-nt3-legendre-symbol)で定める二次文字です。値は平方剰余で $1$、平方非剰余で $-1$、法の倍数で零です。

[Dirichlet文字の定義](../../ANT/ANT3/index.md#def-ant3-character)では、法の単数群上の乗法的な指標を非単数上で零に延長します。Legendre 記号は法 $d$ で周期的であり、非零剰余上では値が $\pm1$、$d$ の倍数上では零です。

[乗法性](../../NT/NT3/index.md#prop-nt3-legendre-multiplicative)と $\chi_K(1)=1$ を合わせると、法 $d$ のDirichlet文字となります。以下の解析には奇素数であれば十分ですが、後続の算術的構成では $d\equiv7\pmod8$ の場合が使われます。

[von Mangoldt関数](../../NT/NT8/index.md#def-nt8-von-mangoldt) $\Lambda(n)$ は素数冪 $n=p^k$（$k\ge1$）で $\log p$、それ以外で零となる算術関数です。

従って $1-\chi_K(n)$ を掛けると、平方非剰余の素数冪を二倍し、平方剰余を消します。さらに剰余類 $1$ に制限します。

<a id="def-rhp2-weight"></a>

<!-- formal-statement-start -->
> **定義（二次文字と剰余類で選ぶ素数冪重み）**
>
> 奇素数 $d$、正整数 $q$、$\gcd(d,q)=1$ のもと、整数 $n\ge1$ に対して

$$
\lambda_{d,q}(n)=\Lambda(n)(1-\chi_K(n))
\mathbf 1_{n\equiv1\pmod q}
$$

> と定義する。指示関数は条件成立時に $1$、不成立時に $0$ である。
<!-- formal-statement-end -->

法 $1$ では全整数が条件を満たします。法 $q$ が一般の場合にも重みは実数で $0\le\lambda_{d,q}(n)\le2\log n$ です。$p=d$ の冪は剰余類条件を満たせば二倍ではなく一倍になる点に注意します。

<!-- definition-example-start: def-rhp2-weight -->
**定義の確認**。例として $d=7,q=3$ とします。7は奇素数、3は正整数で互いに素です。法 $7$ の非零平方剰余は $1,2,4$ です。次の表で、素数冪であること、剰余類、二次文字の値を順に確かめます。

| $n$ | $\Lambda(n)$ | $n\bmod3$ | $\chi_K(n)$ | $\lambda_{7,3}(n)$ |
|---|---|---|---|---|
| $3$ | $\log3$ | $0$ | $-1$ | $0$ |
| $4$ | $\log2$ | $1$ | $1$ | $0$ |
| $7$ | $\log7$ | $1$ | $0$ | $\log7$ |
| $10$ | $0$ | $1$ | $-1$ | $0$ |
| $13$ | $\log13$ | $1$ | $-1$ | $2\log13$ |

例えば13は素数で法3の条件を満たし、法7で余り6は平方非剰余です。三因子の積は

$$
(\log13)(1-(-1))\cdot1=2\log13
$$

となります。3は剰余類の条件を満たさず、4は二次文字が1、10は素数冪でないため、それぞれ別の因子が零になります。
<!-- definition-example-end -->

法 $q\ge2$ の単数群を $U_q=(\mathbb Z/q\mathbb Z)^\times$ と書き、その全Dirichlet文字の集合を $\widehat U_q$ とします。[文字の直交関係](../../ANT/ANT3/index.md#thm-ant3-orthogonality)により、その個数は [$\varphi(q)$（Eulerのφ関数）](../../NT/NT2/index.md#def-nt2-euler-phi) です。

単数上で常に $1$ を取る文字が[主文字](../../ANT/ANT3/index.md#def-ant3-principal)です。

法 $1$ では $\varphi(1)=1$ であり、全整数上で $1$ を取る唯一の文字を主文字とします。

$\psi\chi_K$ は整数上の積で、法 $qd$ の文字です。[中国剰余定理](../../NT/NT1/index.md#thm-nt1-crt-constructive)で

$$
n\equiv1\pmod q,\qquad n\bmod d\text{ は非零平方非剰余}
$$

となる整数を取れば、$n$ は $qd$ と互いに素で $\psi(n)=1$、$\chi_K(n)=-1$ です。したがって積は $-1$ となり、どの $\psi$ に対しても積は非主文字です。法 $1$ の場合も、法 $d$ の非零平方非剰余を一つ取れば同じ結論になります。

一方、$\widehat U_q$ には主文字がちょうど一つあります。この非対称性が主項を一つだけ生みます。

## 2. Dirichlet級数と極の除去

以下、$d,q$ は固定し、$s$ を複素変数とします。正実数 $u$ の複素冪を

$$
u^s=e^{s\log u}
$$

と定めます。ここで $\log u$ は自然対数です。

[Dirichlet L関数](../../ANT/ANT3/index.md#def-ant3-l-function)を $L(s,\eta)$ と書き、プライムは文字 $\eta$ を固定した $s$ による複素微分を表します。対数微分は

$$
\frac{L'}L(s,\eta)=\frac{L'(s,\eta)}{L(s,\eta)}
$$

を意味し、分母が非零の点で定義されます。法 $1$ では $L(s,1)=\zeta(s)$ です。

重みを複素変数の関数へ移すため

$$
D_q(s)=\sum_{n\ge1}\lambda_{d,q}(n)n^{-s}
$$

と置きます。$\sigma=\operatorname{Re}s>1$ では $\sum_{n\ge2}2\log n\,n^{-\sigma}$ が積分比較で収束するので、絶対収束します。任意の $\sigma_0>1$ の右側で一様にこの和で抑えられます。

<a id="prop-rhp2-dirichlet-series"></a>

<!-- formal-statement-start -->
> **命題（重み付き級数の文字平均表示）**
>
> 奇素数 $d$、正整数 $q$、$\gcd(d,q)=1$ とし、上記の重みから作った $D_q$ に対し、$\operatorname{Re}s>1$ で

$$
D_q(s)=\frac1{\varphi(q)}
\sum_{\psi\in\widehat U_q}
\left(\frac{L'}{L}(s,\psi\chi_K)
-\frac{L'}{L}(s,\psi)\right).
$$

<!-- formal-statement-end -->

### 証明の見取り図

指示関数を文字の平均に変え、各文字付きの素数冪級数を対数微分に戻します。

<!-- proof-start -->
### 証明

$q\ge2$ では [既約剰余類の指示関数](../../ANT/ANT3/index.md#cor-ant3-residue-projector)で剰余類を $1$ に取れば、$\psi(1)=1$ なので

$$
\mathbf1_{n\equiv1\pmod q}
=\frac1{\varphi(q)}\sum_{\psi\in\widehat U_q}\psi(n).
$$

非単数の場合は両辺が零、法 $1$ の場合は両辺が $1$ です。これを[重みの定義](#def-rhp2-weight)に代入すると

$$
\lambda_{d,q}(n)=\frac{\Lambda(n)}{\varphi(q)}
\sum_{\psi\in\widehat U_q}(\psi(n)-\psi(n)\chi_K(n)).
$$

文字の絶対値は $1$ 以下であり、$\sigma>1$ では $\sum\Lambda(n)n^{-\sigma}$ が収束します。有限文字和と絶対収束級数を交換し、法が2以上なら[文字付きvon Mangoldt級数](../../ANT/ANT8/index.md#prop-ant8-character-log-derivative)を各文字に適用します。法1の唯一の文字の場合は[ζの対数微分とvon Mangoldt級数](../../ANT/ANT5/index.md#thm-ant5-logarithmic-derivative)が同じ等式を与えます。

$$
\sum_{n\ge1}\Lambda(n)\psi(n)n^{-s}
=-\frac{L'}{L}(s,\psi).
$$

積文字についても同じ式が成立するので、差の符号を保って目的の等式を得ます。
<!-- proof-end -->

例えば $q=1$ なら $D_1=L'/L(s,\chi_K)-\zeta'/\zeta(s)$ です。素数 $p$ が平方非剰余なら、その奇数冪の係数は $2\log p$、偶数冪の係数は零となります。実際、$-\zeta'/\zeta$ の係数は $\log p$、$L'/L(s,\chi_K)$ の係数は $-(-1)^k\log p$ です。

主文字のL関数だけが $1$ で単純極を持つため、対数微分のままでは定数項を取り出しにくくなります。そこで主文字の極を一次因子で消します。任意の法の文字 $\eta$ に対し

$$
E_\eta(s)=
\begin{cases}
(s-1)L(s,\eta),&\eta\text{ が主文字},\\
L(s,\eta),&\eta\text{ が非主文字}
\end{cases}
$$

とします。これはGamma因子を掛ける完成関数ではありません。[誘導文字の有限Euler因子表示](../../ANT/ANT8/index.md#prop-ant8-induced-l-factor)と[原始非主文字の整関数性](../RHP1/index.md#thm-rhp1-primitive-reflection)から、非主文字の場合は整関数です。主文字なら[ζの有理型解析接続](../../../解析系/CA/CA12/index.md#thm-ca12-meromorphic-continuation)で得られる単純極を消した整関数に有限Euler因子を掛けたものです。

主文字 $\eta$ の法を $m$ とします。[主文字のEuler積表示](../../ANT/ANT3/index.md#thm-ant3-l-euler)とζの $1$ での留数が $1$ であることから、

$$
E_\eta(1)=\prod_{p\mid m}(1-p^{-1})>0.
$$

法 $1$ の空積は $1$ です。非主文字も [RHP1の直線上の非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary)により $E_\eta(1)\ne0$ です。

これらの整関数の対数微分を文字ごとに足し合わせ、主文字の極から来る補正を定数として分けます。$E_\eta'/E_\eta$ も $s$ による微分の商です。

次の $S_r$ は整数 $n$ についての有限和で、$r$ は $0,1$ の二通り、$x$ は和の上限となる実数です。

その差から対数主項と定数を引いたものを余項と呼びます。主項の係数と定数を選ぶ理由は次節で積分して確かめます。

<a id="def-rhp2-remainder"></a>

<!-- formal-statement-start -->
> **定義（主項を除いた素数冪余項）**
>
> 奇素数 $d$、正整数 $q$、$\gcd(d,q)=1$ のもと、上の整関数 $E_\eta$ を用い

$$
G_q(s)=\frac{1}{\varphi(q)}
\left(\sum_{\psi\in\widehat U_q}
\left(\frac{E_{\psi\chi_K}'}{E_{\psi\chi_K}}(s)
-\frac{E_\psi'}{E_\psi}(s)\right)-1\right),
\qquad c_q=\operatorname{Re}G_q(1)
$$

> と定める。実数 $x\ge1$ に対し

$$
S_r(x)=x^{-r}\sum_{n\le x}\lambda_{d,q}(n)n^{r-1}
\quad(r=0,1),
$$

$$
R_q(x)=S_0(x)-S_1(x)-\frac{\log x}{\varphi(q)}-c_q
$$

> と定める。
<!-- formal-statement-end -->

$S_0-S_1$ は端点 $n=x$ の寄与を消す連続な和です。

$$
S_0(x)-S_1(x)
=\sum_{n\le x}\lambda_{d,q}(n)(1/n-1/x).
$$

<!-- definition-example-start: def-rhp2-remainder -->
**定義の確認**。先ほどの法7と法3を用い、$x=10$ とします。法の条件を満たし、実変数は1以上です。

$1\le n\le10$ で $n\equiv1\pmod3$ を満たす候補は $1,4,7,10$ です。

[重みの定義](#def-rhp2-weight)に従うと、1と10は素数冪でなく、4は平方剰余、7は法7の倍数なので、非零の重みは7の項だけです。二つの和は

$$
S_0(10)=\frac{\log7}{7},\qquad
S_1(10)=\frac{\log7}{10}.
$$

法3の文字は主文字と非主文字の二つであり、$\varphi(3)=2$ です。主文字を $\psi_0$、非主文字を $\psi_1$ とします。

法3の単数は1と2で、$2^2\equiv1\pmod3$ です。従って単数群の指標として可能な値は

$$
\psi_0(2)=1,\qquad\psi_1(2)=-1
$$

の二通りです。$n=13$ では両文字が $1$、$\chi_K(13)=-1$ なので、積文字はいずれも非主文字です。主文字については

$$
E_{\psi_0}(1)=1-1/3=2/3
$$

であり、残る三つの整関数も[RHP1の境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary)で $1$ において非零です。よって四つの対数微分を $s=1$ で評価でき、

$$
c_3=\frac12\operatorname{Re}
\left(
\frac{E'_{\psi_0\chi_K}}{E_{\psi_0\chi_K}}(1)
+\frac{E'_{\psi_1\chi_K}}{E_{\psi_1\chi_K}}(1)
-\frac{E'_{\psi_0}}{E_{\psi_0}}(1)
-\frac{E'_{\psi_1}}{E_{\psi_1}}(1)-1
\right)
$$

は有限の実数です。ここでは定数を数値近似せず、定義できることと各項の代入を確認します。定義の各項を代入すると

$$
R_3(10)=\frac{3\log7}{70}-\frac{\log10}{2}-c_3.
$$

重み自体は非負ですが、主項と定数を引いた後の余項は非負とは限りません。
<!-- definition-example-end -->

## 3. Mellin積分で余項の変換を求める

今度は和から積分へ移ります。変数を $x=e^v$ とすると、$x\ge1$ は $v\ge0$ に対応し、$dx=e^v\,dv$ です。有限区間で連続な被積分関数の実部と虚部にそれぞれ[置換積分](../../../基礎科目/RA/RA4/index.md#thm-ra4-substitution)を適用すると

$$
\int_1^\infty R_q(x)x^{-s}\,dx
=\int_0^\infty R_q(e^v)e^{(1-s)v}\,dv
$$

となります（広義積分ではまず有限上端で置換し、収束を確認して極限を取ります）。これによりMellin型の積分をLaplace型の積分として扱えます。

<a id="thm-rhp2-mellin"></a>

<!-- formal-statement-start -->
> **定理（重み付き余項のMellin表示）**
>
> 奇素数 $d$、正整数 $q$、$\gcd(d,q)=1$ とし、上で定めた $D_q,G_q,R_q,c_q$ を用いる。$\operatorname{Re}s>1$ で

$$
D_q(s)=\frac{s}{\varphi(q)(s-1)}+G_q(s),
$$

$$
\int_0^\infty R_q(e^v)e^{(1-s)v}\,dv
=\frac{G_q(s)/s-c_q}{s-1}.
$$

> 積分は絶対収束する。また $G_q$ は閉半平面 $\operatorname{Re}s\ge1$ の各点で正則であり、$G_q(1)=c_q$ である。
<!-- formal-statement-end -->

### 証明の見取り図

主文字の対数微分に残る単純極を分けます。その後、各 $n$ の寄与が始まる点 $v=\log n$ から指数関数を積分し、二つの和の差を取ります。二重極が対数主項に対応します。

<!-- proof-start -->
### 証明

$L(s,\eta)=E_\eta(s)/(s-1)$ が主文字の場合の式です。$s$ で微分すると、主文字の場合 $L'=E_\eta'/(s-1)-E_\eta/(s-1)^2$ です。$L$ で割って符号を反転すると（非主文字では $L=E_\eta$ を用います）、

$$
-\frac{L'}{L}(s,\eta)
=\frac{\mathbf1_{\eta\text{ が主文字}}}{s-1}
-\frac{E_\eta'}{E_\eta}(s).
$$

[文字平均表示](#prop-rhp2-dirichlet-series)へ代入します。積文字には主文字がなく、元の文字に一つだけあるので

$$
D_q(s)=\frac{1}{\varphi(q)(s-1)}+G_q(s)+\frac1{\varphi(q)}.
$$

右辺の第一項と第三項をまとめると定理の第一式です。

$r=0,1$ に対し、$n\le e^v$ は $v\ge\log n$ と同値です。各項を積分すると

$$
\int_{\log n}^{\infty} e^{-(s+r-1)v}\,dv
=\frac{n^{-(s+r-1)}}{s+r-1}.
$$

ここで $\sigma>1$ なので指数の実部は負です。和と積分の交換を確認すると、絶対値の積分を足したものは

$$
\sum_{n\ge1}\lambda_{d,q}(n)n^{r-1}
\frac{n^{-(\sigma+r-1)}}{\sigma+r-1}
=\frac{D_q(\sigma)}{\sigma+r-1}<\infty.
$$

従って

$$
\int_0^\infty S_r(e^v)e^{(1-s)v}\,dv
=\frac{D_q(s)}{s+r-1}.
$$

差を取れば分母は $s(s-1)$ になります。

$$
\int_0^\infty (S_0(e^v)-S_1(e^v))e^{(1-s)v}\,dv
=\frac{D_q(s)}{s(s-1)}.
$$

一方、$x=e^v$ で $\log x=v$ です。指数関数の積分と部分積分から

$$
\int_0^\infty e^{-(s-1)v}\,dv=\frac1{s-1},
\qquad
\int_0^\infty v e^{-(s-1)v}\,dv=\frac1{(s-1)^2}.
$$

従って余項の積分も絶対収束し、

$$
\begin{aligned}
\int_0^\infty R_q(e^v)e^{(1-s)v}\,dv
&=\frac{D_q(s)}{s(s-1)}
-\frac1{\varphi(q)(s-1)^2}-\frac{c_q}{s-1}\\
&=\frac{G_q(s)/s-c_q}{s-1}.
\end{aligned}
$$

$\operatorname{Re}s>1$ では、法2以上なら [Dirichlet L関数のEuler積](../../ANT/ANT3/index.md#thm-ant3-l-euler)、法1なら [ζのEuler積](../../../解析系/CA/CA12/index.md#thm-ca12-euler-product)から、$E_\eta$ は非零です。

境界については [RHP1の非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary)を用います。主文字の $s=1$ も上で確認した積により非零です。

従ってその対数微分の有限和である $G_q$ は、この半平面の各点の近傍で正則です。

実数 $\sigma>1$ では $D_q(\sigma)$ が実数なので、第一式から $G_q(\sigma)$ も実数です。連続性により $\sigma\downarrow1$ の極限は実数で、$G_q(1)=c_q$ を得ます。
<!-- proof-end -->

法 $1$ の定数を明示しておきます。$h>0$ について

$$
\zeta(1+h)-\frac1h
=\sum_{n\ge1}\left(n^{-1-h}-\int_n^{n+1}u^{-1-h}\,du\right).
$$

$0<h\le1$ では各差は非負で、平均値評価により $2n^{-2}$ 以下です。従って $h\downarrow0$ で項別に極限を取れます。

最初の $N$ 項の極限は

$$
\sum_{n=1}^N\frac1n-\log(N+1)
$$

なので、$N\to\infty$ で [Euler定数](../../ANT/ANT1/index.md#def-ant1-euler-constant) $\gamma$ を得ます。有理型接続から

$$
\zeta(1+h)=h^{-1}+\gamma+O(h).
$$

よって $E_1(s)=(s-1)\zeta(s)$ の対数微分は $s=1$ で $\gamma$ となります。法 $1$ では文字が一つだけなので [余項の定義](#def-rhp2-remainder)から

$$
c_1=\operatorname{Re}\frac{L'}{L}(1,\chi_K)-\gamma-1.
$$

法 $q>1$ では主文字の有限Euler因子も残るため、この式をそのまま使うことはできません。

実変数上の粗い評価も求めておきます。[対数の約数和と階乗恒等式](../../NT/NT8/index.md#prop-nt8-von-mangoldt-divisor-sum)により、整数 $N\ge1$ について

$$
\sum_{n\le N}\Lambda(n)\lfloor N/n\rfloor=\log(N!)
$$

です。各 $k\le N$ の素因数分解から $\sum_{n\mid k}\Lambda(n)=\log k$ を得て、$k$ で足せばこの式になります。

$N/n\le2\lfloor N/n\rfloor$ より

$$
\sum_{n\le N}\frac{\Lambda(n)}{n}
\le\frac{2}{N}\log(N!)\le2\log N.
$$

これを $N=\lfloor x\rfloor$ に適用すると、$0\le S_0(x)-S_1(x)\le4\log x$ です。従って

$$
|R_q(x)|\le5\log x+|c_q|\qquad(x\ge1).
$$

この初歩的評価からも $\operatorname{Re}s>1$ での余項積分の収束を確認できます。ただし、より左の半平面での積分収束までは保証しません。

## 4. Perron反転と零点の留数

積分変換を逆に使うと、元の和を再構成できます。[ANT7の反転核](../../ANT/ANT7/index.md#lem-ant7-perron-kernel)の変数を $s-1$ にずらすことで、今回は $n^{-1}$ の重みまで含めた形になります。

<a id="prop-rhp2-perron"></a>

<!-- formal-statement-start -->
> **命題（逆数重み付きPerron反転）**
>
> 奇素数 $d$、正整数 $q$、$\gcd(d,q)=1$、$x\ge1$、実数 $b>1$ とする。このとき縦線積分は絶対収束し、

$$
S_0(x)-S_1(x)=
\frac1{2\pi i}\int_{b-i\infty}^{b+i\infty}
D_q(s)\frac{x^{s-1}}{s(s-1)}\,ds.
$$

<!-- formal-statement-end -->

### 証明の見取り図

各項から逆数重みを分離し、縦線積分の絶対収束を確かめてから既習の反転核を適用します。

<!-- proof-start -->
### 証明

級数の第 $n$ 項を取り出すと

$$
n^{-s}x^{s-1}
=\frac1n(x/n)^{s-1}.
$$

縦線を $s=b+it$（$t$ は実変数）と表し、$ds=i\,dt$ とします。縦線上の絶対値を足した積分は

$$
\frac{x^{b-1}D_q(b)}{2\pi}
\int_{\mathbb R}\frac{dt}{|(b+it)(b-1+it)|}<\infty
$$

です。分母は有限区間で非零、無限遠では $t^2$ の大きさを持つので、和と積分を交換できます。

[一次平滑化の反転核](../../ANT/ANT7/index.md#lem-ant7-perron-kernel)に $y=x/n$、積分変数 $u=s-1$、縦線実部 $b-1>0$ を代入します。

$$
du=ds,\qquad s(s-1)=u(u+1).
$$

以下の $\int_{(b)}$ は実部 $b$ の縦線を下から上へ積分する略記です。

$$
\frac1{2\pi i}\int_{(b)}
\frac{n^{-s}x^{s-1}}{s(s-1)}\,ds
=\frac1n\max(1-n/x,0).
$$

従って総和は $\sum_{n\le x}\lambda_{d,q}(n)(1/n-1/x)$ となります。$x=n$ のときも核は零なので端点の半重みは不要です。
<!-- proof-end -->

零点の寄与を読むために、[Mellin表示](#thm-rhp2-mellin)の右辺を

$$
g_q(s)=\frac{G_q(s)/s-c_q}{s-1}
$$

と書きます。[留数](../../../解析系/CA/CA4/index.md#def-ca4-residue)はLaurent展開の $(s-\rho)^{-1}$ の係数です。

整関数 $E$ が $\rho$ で位数 $m$ の零点を持つとは、局所的に

$$
E(s)=(s-\rho)^m h(s),\qquad h(\rho)\ne0
$$

と書けることです。非零点では $m=0$ とします。この整数を $\operatorname{ord}_\rho E$ と書きます。

[対数微分の留数](../../../解析系/CA/CA4/index.md#lem-ca4-log-derivative-residue)により $E'/E$ の留数が $m$ になるので、差を取る順序が重要です。

<a id="thm-rhp2-residue"></a>

<!-- formal-statement-start -->
> **定理（重み付き余項変換の零点留数）**
>
> 奇素数 $d$、正整数 $q$、$\gcd(d,q)=1$ とする。
>
> 上で定義した $g_q$ は全平面へ有理型に延長され、$\operatorname{Re}\rho>0$ の各点では高々単純極を持つ。
>
> $s=1$ は除去可能であり、$\operatorname{Re}\rho>0,\ \rho\ne1$ での留数（$g_q$ が $\rho$ で正則なら零）は

$$
\operatorname{Res}_{s=\rho}g_q(s)
=
\frac{\sum_{\psi\in\widehat U_q}
(\operatorname{ord}_\rho E_\psi-\operatorname{ord}_\rho E_{\psi\chi_K})}
{\varphi(q)\rho(1-\rho)}.
$$

<!-- formal-statement-end -->

### 証明の見取り図

各対数微分を局所因数分解で調べ、分母の $s(s-1)$ の符号を反転します。$1$ だけは分母自体が零なので別に処理します。

<!-- proof-start -->
### 証明

$E$ は絶対収束域で非零なので恒等的に零ではありません。局所因数分解から

$$
\frac{E'}E(s)=\frac{m}{s-\rho}+\frac{h'}h(s).
$$

後者は $\rho$ の近傍で正則です。従って $G_q$ は有理型で、各点で高々単純極を持ちます。$\operatorname{Re}\rho>0$ かつ $\rho\ne1$ なら $\rho(\rho-1)\ne0$ です。よって

$$
\begin{aligned}
\operatorname{Res}_{s=\rho}g_q
&=\frac{\operatorname{Res}_{s=\rho}G_q}{\rho(\rho-1)}\\
&=\frac{\sum_\psi(\operatorname{ord}_\rho E_{\psi\chi_K}
-\operatorname{ord}_\rho E_\psi)}{\varphi(q)\rho(\rho-1)}.
\end{aligned}
$$

分子と分母の符号を同時に反転すれば求める式です。

$s=1$ では [Mellin表示](#thm-rhp2-mellin)から $G_q$ が正則で $G_q(1)=c_q$ です。Taylor展開で

$$
\frac{G_q(s)}s=c_q+(G_q'(1)-c_q)(s-1)+O((s-1)^2)
$$

となるので、$g_q$ の極は除去可能で、その値は $G_q'(1)-c_q$ です。

$s=0$ は本定理の半平面に含めていません。
<!-- proof-end -->

例えば実数 $\rho\in(1/2,1)$ で元の文字に位数 $2$ の零点があり、ほかの元の文字も積文字も非零なら、留数は $2/[\varphi(q)\rho(1-\rho)]>0$ です。逆に積文字だけの零点なら負になります。両側に同じ総位数の零点があると留数は零になり、極が消えます。零点が存在しないことと、差の留数が消えることは同値ではありません。

### 積分路上で主項と零点を見る

[逆数重み付きPerron反転](#prop-rhp2-perron)の被積分関数を $H_x(s)=D_q(s)x^{s-1}/[s(s-1)]$ と書きます。[Mellin表示](#thm-rhp2-mellin)を代入すると

$$
H_x(s)=x^{s-1}
\left(\frac{1}{\varphi(q)(s-1)^2}
+\frac{G_q(s)}{s(s-1)}\right).
$$

$s=1+h$ とおけば $x^h=1+h\log x+O(h^2)$ です。よって $1$ での留数は

$$
\frac{\log x}{\varphi(q)}+c_q.
$$

これは余項を定義するときに引いた二項そのものです。$\operatorname{Re}\rho>0$、$\rho\ne1$ では [零点留数の定理](#thm-rhp2-residue)から

$$
\operatorname{Res}_{s=\rho} H_x(s)
=x^{\rho-1}\operatorname{Res}_{s=\rho}g_q(s).
$$

実部 $\beta=\operatorname{Re}\rho$ の零点の寄与は大きさ $x^{\beta-1}$ の冪と振動因子 $e^{i\operatorname{Im}(\rho)\log x}$ に分かれます。

ただし留数を足すだけで無限の零点和の公式を宣言してはいけません。実数 $0<a<1<b$ と高さ $T>0$ を、境界に極がないように選ぶと、[留数定理](../../../解析系/CA/CA4/index.md#thm-ca4-residue)で有限長方形の境界積分は内部の留数和の $2\pi i$ 倍になります。右辺の縦線を上向きに、上辺を左向きに、左辺を下向きに、下辺を右向きに回るため、

$$
\frac1{2\pi i}\int_{b-iT}^{b+iT}H_x(s)\,ds
=\sum_{\rho\ \mathrm{inside}}\operatorname{Res}_\rho H_x
+\frac1{2\pi i}\int_{a-iT}^{a+iT}H_x(s)\,ds
-\frac1{2\pi i}\left(\int_{\mathrm{top}}+\int_{\mathrm{bottom}}\right)H_x(s)\,ds.
$$

ここで和には $s=1$ も含めます。固定した $a,b$ で $T\to\infty$ とするには水平辺、左縦線、零点和の評価が別に必要です。ANT7ではζだけの場合に[積分路を移すための高さの選択](../../ANT/ANT7/index.md#lem-ant7-contour-height)を証明しました。本講では一般の文字平均について無限零点和を仮定せず、余項の積分変換の極と留数を確定したところで次講の議論につなぎます。

## 5. 演習

### Level A：重みと変換を直接計算する


<a id="ex-rhp2-a1"></a>

#### A1. 二次文字の重み

$d=7,q=3$ のとき $1\le n\le14$ で非零の重みを全て求めよ。

- Level: A
- ID: RHP2-A1

<!-- solution-start -->
**詳細解答。** $n\equiv1\pmod3$ の候補は $1,4,7,10,13$ です。$1,10$ は素数冪でないので零です。

残りの候補では、法7の平方剰余が $1,2,4$ であることから次の値を得ます。

| $n$ | $\chi_K(n)$ | $1-\chi_K(n)$ |
|---|---|---|
| $4$ | $1$ | $0$ |
| $7$ | $0$ | $1$ |
| $13$ | $-1$ | $2$ |

[重みの定義](#def-rhp2-weight)から非零項は

$$
\lambda_{7,3}(7)=\log7,\qquad \lambda_{7,3}(13)=2\log13
$$

だけです。
<!-- solution-end -->

<a id="ex-rhp2-a2"></a>

#### A2. 平滑化の端点

$d=7,q=1,x=5$ で $S_0,S_1,S_0-S_1$ を求めよ。

- Level: A
- ID: RHP2-A2

<!-- solution-start -->
**詳細解答。** $2,4$ は平方剰余、$3,5$ は平方非剰余なので、非零項は $2\log3,2\log5$ です。[余項の定義](#def-rhp2-remainder)により

$$
S_0=\frac{2\log3}{3}+\frac{2\log5}{5},
\qquad S_1=\frac{2\log3+2\log5}{5}.
$$

差を取ると

$$
S_0-S_1=2\log3\left(\frac13-\frac15\right)
=\frac{4\log3}{15}.
$$$n=x=5$ の項は相殺されるので、端点でも和は連続です。
<!-- solution-end -->

<a id="ex-rhp2-a3"></a>

#### A3. 極除去の局所計算

主文字の $L(s)=A/(s-1)+B+O(s-1)$、$A\ne0$ とする。$E=(s-1)L$ の $E'/E(1)$ と $-L'/L$ の $1$ での留数を求めよ。

- Level: A
- ID: RHP2-A3

<!-- solution-start -->
**詳細解答。** $E(s)=A+B(s-1)+O((s-1)^2)$ です。$E(1)=A\ne0$、$E'(1)=B$ なので $E'/E(1)=B/A$ です。$L=E/(s-1)$ を微分して割ると

$$
-\frac{L'}L=\frac1{s-1}-\frac{E'}E.
$$

第二項は正則なので留数は $1$ です。
<!-- solution-end -->

<a id="ex-rhp2-a4"></a>

#### A4. 一つの素数冪からの積分

$n\ge2$、$r=0,1$、$\operatorname{Re}s>1$ とし、$\int_{\log n}^\infty n^{r-1}e^{-(s+r-1)v}dv$ を計算せよ。

- Level: A
- ID: RHP2-A4

<!-- solution-start -->
**詳細解答。** $\operatorname{Re}(s+r-1)>0$ なので上端の指数関数は零に収束します。下端を代入すると

$$
n^{r-1}\frac{e^{-(s+r-1)\log n}}{s+r-1}
=\frac{n^{-s}}{s+r-1}.
$$

これは [Mellin表示](#thm-rhp2-mellin)で和と積分を交換する際の各項です。
<!-- solution-end -->

### Level B：変換と留数を再構成する

<a id="ex-rhp2-b1"></a>

#### B1. 主文字が一つだけ残る理由

$q=4,d=7$ とする。法 $4$ の二文字を $\psi_0,\psi_1$ とし、積文字がともに非主文字であることを整数 $n$ を一つ使って確認せよ。続けて $D_4$ の $1$ での留数を求めよ。

- Level: B
- ID: RHP2-B1

<!-- solution-start -->
**詳細解答。** $n=5$ は $1\pmod4$、法 $7$ では平方非剰余 $5$ です。両文字とも $\psi_j(5)=1$ なので $\psi_j(5)\chi_K(5)=-1$ です。$5$ は $28$ と互いに素であり、主文字なら値 $1$ のはずです。従って両方とも非主文字です。

[文字平均表示](#prop-rhp2-dirichlet-series)には主文字 $\psi_0$ の $-L'/L$ だけが単純極を持って現れ、その留数は[A3の計算](#ex-rhp2-a3)で $1$ です。

他は[RHP1の境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary)により $1$ で正則です。$\varphi(4)=2$ で割るので留数は $1/2$ です。
<!-- solution-end -->

<a id="ex-rhp2-b2"></a>

#### B2. Mellinの二つの分母

$\operatorname{Re}s>1$ で $S_0-S_1$ の変換を各和から計算し、$R_q$ の変換に現れる二重極の項が相殺することを示せ。

- Level: B
- ID: RHP2-B2

<!-- solution-start -->
**詳細解答。** [A4の積分](#ex-rhp2-a4)を各 $n$ に適用します。絶対値を積分した和は $D_q(\sigma)/(\sigma+r-1)<\infty$ なので交換できます。$r=0$ の変換は $D_q(s)/(s-1)$、$r=1$ の変換は $D_q(s)/s$ です。差は

$$
\frac{D_q(s)}{s(s-1)}
=\frac1{\varphi(q)(s-1)^2}+\frac{G_q(s)}{s(s-1)}.
$$

ここで [Mellin表示の第一式](#thm-rhp2-mellin)を使いました。対数主項の変換は部分積分で $1/[\varphi(q)(s-1)^2]$、定数の変換は $c_q/(s-1)$ です。前者を引くと二重極の項が消え、後者も引けば $(G_q(s)/s-c_q)/(s-1)$ が残ります。
<!-- solution-end -->

<a id="ex-rhp2-b3"></a>

#### B3. 零点の相殺と符号

$q=3$、実数 $\rho=3/4$ とし、元の文字の零点位数の総和が $3$、積文字の総和が $1$ だと仮定する。$g_q$ の留数を求めよ。両方が $3$ なら何が変わるか。

- Level: B
- ID: RHP2-B3

<!-- solution-start -->
**詳細解答。** $\varphi(3)=2$、$\rho(1-\rho)=3/16$ です。[零点留数の定理](#thm-rhp2-residue)により

$$
\operatorname{Res}_{\rho}g_q
=\frac{3-1}{2\cdot3/16}=\frac{16}{3}>0.
$$

両側が $3$ なら分子は零で、高々単純極という仮定から正則です。個別のL関数が非零になったわけではありません。
<!-- solution-end -->

### Level C：反転と零点寄与を統合する

<a id="ex-rhp2-c1"></a>

#### C1. 主項と零点項を同じ積分から読む

$x\ge1$、$0<a<\beta<1<b$、$T>|\gamma|$ とする。有限長方形の境界に極がなく、内部の $H_x$ の極が $1$ と $\rho=\beta+i\gamma$、その共役（$\gamma\ne0$）だけであると仮定する。$g_q$ の $\rho$ での留数を $A$ とするとき、右辺の縦線積分を主項、振動項、残る境界積分に分解せよ。

- Level: C
- ID: RHP2-C1

<!-- solution-start -->
**詳細解答。** まず [Mellin表示](#thm-rhp2-mellin)から $H_x(s)=x^{s-1}[\varphi(q)^{-1}(s-1)^{-2}+G_q(s)/(s(s-1))]$ です。$h=s-1$ と置いて $x^h=1+h\log x+O(h^2)$、$G_q(1+h)=c_q+O(h)$ を代入すると、$h^{-1}$ の係数は $\log x/\varphi(q)+c_q$ です。

$\rho$ では $H_x-x^{s-1}g_q$ は正則です。その差は

$$
x^{s-1}\left[\frac{1}{\varphi(q)(s-1)^2}+\frac{c_q}{s-1}\right]
$$

だからです。従って $\rho$ での留数は $x^{\rho-1}A$ です。

$D_q$ は絶対収束域で実係数を持つため

$$
D_q(\bar s)=\overline{D_q(s)}
$$

であり、[恒等定理](../../../解析系/CA/CA3/index.md#thm-ca3-isolated-zeros-identity)による有理型接続の一意性から全平面でも成立します。$G_q,g_q$ も同じ対称性を持ち、複素共役 $\bar\rho$ における留数は $\bar A$ です。

二点の寄与の和は

$$
A x^{\rho-1}+\bar A x^{\bar\rho-1}
=2x^{\beta-1}\operatorname{Re}(Ae^{i\gamma\log x}).
$$

[留数定理](../../../解析系/CA/CA4/index.md#thm-ca4-residue)を反時計回りの長方形へ適用すれば

$$
\begin{aligned}
\frac1{2\pi i}\int_{b-iT}^{b+iT}H_x(s)ds
&=\frac{\log x}{\varphi(q)}+c_q\\
&\quad+2x^{\beta-1}\operatorname{Re}(Ae^{i\gamma\log x})\\
&\quad+\frac1{2\pi i}\int_{a-iT}^{a+iT}H_x(s)ds\\
&\quad-\frac1{2\pi i}\left(\int_{\mathrm{top}}+
\int_{\mathrm{bottom}}\right)H_x(s)ds.
\end{aligned}
$$

有限長方形についての仮定なので、最後の二行を零と置く根拠はありません。片側の上界から零点を排除するには、別の論理が必要です。
<!-- solution-end -->

## 6. 次講への接続と参照資料

余項の積分変換が零点の総位数の差を記録することを確かめました。次講では、実数上で留数が非負となる条件と余項の片側上界を組み合わせ、積文字の零点と元の文字の零点の相殺を避ける方法を学びます。

研究講読の記号は [Ye Yu の固定版 Part 1 §2.1](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Proof_EN.md#21-weighted-prime-power-remainders-and-the-mellin-representation) の $\lambda_{d,q},S_r,G_q,c_q,R_q$ に対応します。本講はその解析的等式と留数を古典的な道具から導出したものです。算術的な主不等式や二次文字を選ぶ零点密度評価はここでは使用していません。

可読版Leanの固定コミットにある [PrimeError.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean) では、以下の名前で対応する対象が定義・証明されています。

| 本講の対象 | Leanの名前 |
|---|---|
| $\lambda_{d,q},S_r$ | New.lambdaKResidueClass, New.lambdaKSum |
| $G_q,R_q$ | New.logDerivMean, New.primeRemainder |
| 級数の主極分離 | New.LSeries_lambdaKResidueClass_eq_add_logDerivMean |
| 余項の積分 | New.integral_primeRemainder |
| 零点留数 | New.isPolar_primeRemainder |

Leanの積分補題は $\operatorname{Re}s>2$ を仮定し、最後の極の命題では $d\equiv7\pmod8$ を課しています。本講では重みの対数上界と絶対収束級数から直接積分を正当化したため、積分は $\operatorname{Re}s>1$ で成立し、極の計算には奇素数という仮定で十分です。Perron反転は零点が素数側へ現れる仕組みを理解するための別の導出であり、上記Leanの積分補題と同じ証明手順だとは主張しません。
