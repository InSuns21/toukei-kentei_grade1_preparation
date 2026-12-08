# RHP8 レムニスケートの具体計算

[RHP7の評価像の整除性の合成](../RHP7/index.md#thm-rhp7-integrality)では、各段の整数構造が与えられれば整除因子を掛け合わせられました。では、整数となる微分値をどのように作り、その素数因子と絶対値を別々に調べるのでしょうか。ここでは一変数の楕円関数と正方格子で両方を計算します。円に対する正弦関数と同様に、積分の逆関数から始めますが、複素平面の極と素数ごとの合同式が結び付きます。

## 1. 積分を逆にして曲線上を動く

実数 $|t|<1$ では $1-t^4>0$ です。原点近くでは複素変数でも平方根の値を1に選べます。この積分の逆関数を考えます。以下、関数に付けたプライムはその関数の引数による微分を表します。例えば $\ell'(t)=d\ell/dt$、$s'(u)=ds/du$ です。積分の中では $\xi$ を積分変数とし、$s$ は逆関数の名前に使います。

<a id="def-rhp8-lemniscate-sine"></a>

<!-- formal-statement-start -->
> **定義（レムニスケート正弦）**
> 原点の近傍において正則な関数 $\ell$ を
$$
\ell(t)=\int_0^t\frac{d\xi}{\sqrt{1-\xi^4}}
$$
> とする。平方根は原点で1となる枝を選ぶ。$\ell'(0)=1$ なので原点における局所逆関数が存在する。これを $s(u)=\operatorname{sl}(u)$ とし、実定数を
$$
\varpi=2\int_0^1\frac{dt}{\sqrt{1-t^4}}
$$
> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp8-lemniscate-sine -->
**定義の確認**。 原点近くでは二項級数で平方根の逆数が正則に定まり、値は1です。その原始関数を原点で0に選ぶので、$\ell(0)=0,\ell'(0)=1$ となります。局所逆関数は原点で0、微分値1を持ちます。被積分関数の展開を積分すると

$$
\ell(t)=\int_0^t (1+\xi^4/2+O(\xi^8))\,d\xi
=t+t^5/10+O(t^9).
$$

逆関数の係数を代入で判定します。$\ell(s(u))=s(u)+s(u)^5/10+O(u^9)$ であり、$s(u)=u+O(u^2)$ なので次数2から4の係数は0、次数5の係数は $-1/10$、次数6から8の係数は0です。従って

$$
s(u)=u-u^5/10+O(u^9).
$$

これは局所逆関数の実際の Taylor 係数を求めたものです。積分の端点1では $1-t^4=(1-t)(1+t+t^2+t^3)$ なので被積分関数は $(1-t)^{-1/2}$ 以下、積分は有限です。
<!-- definition-example-end -->

合成関数 $\ell(s(u))=u$ を $u$ で微分します。連鎖律と原始関数の導関数より

$$
\frac{d}{du}\ell(s(u))
=\ell'(s(u))s'(u)
=\frac{s'(u)}{\sqrt{1-s(u)^4}}=1.
$$

平方根は原点近くで非零です。これを二乗し、さらに $u$ で微分すると $2s's''=-4s^3s'$ です。従って
$$
s'(u)^2=1-s(u)^4,\qquad s''(u)=-2s(u)^3.
$$
二つ目では原点近くで $s'(u)\ne0$ なので両辺を $2s'$ で割っています。初期値は $s(0)=0,\ s'(0)=1$ です。$x=s(u), y=s'(u)$ は四次曲線 $y^2=1-x^4$ 上を動きます。$x\ne0$ の範囲で
$$
X=x^{-2},\qquad Y=-y x^{-3}
$$
と置きます。曲線の方程式と連鎖律により

$$
Y^2=x^{-6}(1-x^4)=x^{-6}-x^{-2}=X^3-X,
$$

$$
X'=\frac{dX}{du}=-2x^{-3}\frac{dx}{du}=-2x^{-3}y=2Y.
$$

この座標変換は大域的な一対一対応ではありません。像で $X\ne0$ なら、$x^2=1/X$ の二つの平方根から一つを選び、$y=-Yx^3$ と復元できます。三次曲線の方程式から

$$
y^2=\frac{X^3-X}{X^3}=1-x^4
$$

となるため、復元した点も四次曲線上にあります。原点近くのパラメータについては $x=s(u)\sim u$ という枝を選びます。

ここで $x\mapsto ix,\ y\mapsto y$ は四次曲線の方程式を保ち、三次曲線上の $(X,Y)\mapsto(-X,iY)$ に対応します。

三次曲線上のこの写像は群の原点（無限遠点）を保ち、その二乗は $(X,Y)\mapsto(X,-Y)$ です。[格子表示における複素乗法](../../EC/EC3/index.md#def-ec3-complex-multiplication)との関係を次節で具体化します。

## 2. 正方格子から極の場所を決める

原点の Taylor 展開だけでは収束半径を決定できません。そこで $X$ を [Weierstrass wp 関数](../../../解析系/CA/CA9/index.md#def-ca9-weierstrass-p) として構成します。$\mathbb Z[i]=\{a+bi:a,b\in\mathbb Z\}$ は Gaussian 整数の正方格子です。$g_2,g_3$ は格子に付随する [Eisenstein 不変量](../../../解析系/CA/CA9/index.md#def-ca9-eisenstein-invariants) で、$\wp$ の微分方程式の係数を決めます。[有理型関数](../../../解析系/CA/CA4/index.md#def-ca4-meromorphic) は極以外では正則な関数であり、留数は [Laurent 展開の次数 $-1$ の係数](../../../解析系/CA/CA4/index.md#def-ca4-residue) です。

<a id="thm-rhp8-poles"></a>

<!-- formal-statement-start -->
> **定理（レムニスケート正弦の極と対称性）**
> [レムニスケート正弦](#def-rhp8-lemniscate-sine) は複素平面上の有理型関数へ一意に延長される。$\mathcal P=\varpi\mathbb Z[i]$、$u_0=(1+i)\varpi/2$ とすると
$$
s(u)^2=\wp_{\mathcal P}(u)^{-1},
\qquad g_2(\mathcal P)=4,\quad g_3(\mathcal P)=0.
$$
> 零点は $\mathcal P$、極は $u_0+\mathcal P$ にあり、いずれも単純である。また
$$
s(iu)=is(u),\quad s(-u)=-s(u),
$$
$$
s(u+\varpi)=s(u+i\varpi)=-s(u).
$$
> $u_0+(a+bi)\varpi$ （$a,b\in\mathbb Z$）における留数は $-i(-1)^{a+b}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

[半周期値](../../../解析系/CA/CA9/index.md#def-ca9-half-period-values) は正方格子の場合 $e,-e,0$ になります。尺度を選んで $e=1$ にすれば、四次曲線の座標は $\wp$ の逆平方根になります。原点から正の実軸・対角線を追うことで平方根と留数の符号を確定します。

<!-- proof-start -->
### 証明

$\Lambda=\lambda\mathbb Z[i]$、$\lambda>0$ と置きます。[格子のスケーリング則](../../../解析系/CA/CA9/index.md#prop-ca9-scaling)を $i\Lambda=\Lambda$ に適用すると $\wp(iu)=i^{-2}\wp(u)=-\wp(u)$、$g_3=i^{-6}g_3=-g_3$。従って $g_3=0$ です。共役が格子を保つので、級数の各項を共役に取ることにより $\wp(\bar u)=\overline{\wp(u)}$ です。

$e=\wp(\lambda/2)$ は実数であり、回転則から $\wp(i\lambda/2)=-e$ です。対角半周期 $w=(1+i)\lambda/2$ では $iw=w-\lambda$ なので、周期性と回転則を順に適用すると
$$
\wp(w)=\wp(iw)=-\wp(w)=0
$$
です。[三次多項式の非退化](../../../解析系/CA/CA9/index.md#thm-ca9-discriminant-nonzero)と [Weierstrass の微分方程式](../../../解析系/CA/CA9/index.md#thm-ca9-weierstrass-differential-equation)から、三つの相異なる根は $e,-e,0$ であり、$g_2=4e^2>0$ です。

正の実軸では $\wp(u)=u^{-2}+O(u^2)$ から出発します。[半周期での導関数の零点](../../../解析系/CA/CA9/index.md#thm-ca9-half-period-critical-points)より $(0,\lambda/2)$ では導関数が消えないため、減少し続けます。途中で最大の根 $|e|$ に達せば微分方程式から導関数が零となるため、端点までは $\wp(u)>|e|$。従って端点の値は $e=|e|>0$ です。

尺度変更 $\lambda\mapsto e^{1/2}\lambda$ で半周期値は1になります。この尺度の格子を $\mathcal P'$ とします。

$\wp$ の極は格子点で二位、零点は対角半周期で二位です。後者は $\wp'=0$ と [wp の二対一性](../../../解析系/CA/CA9/index.md#prop-ca9-degree-two-weierstrass) によります。ゆえに $f=1/\wp$ のすべての零点と極の位数は偶数です。零点・極を除いた平面で $f'/2f$ を積分して指数を取れば平方根を構成できます。閉路に沿う積分は [留数定理](../../../解析系/CA/CA4/index.md#thm-ca4-residue) により $2\pi i$ の整数倍（各留数は位数の半分）だから指数は一価です。局所的に偶数位の因子を平方根に取れるため、除いた点へ有理型に延長できます。原点で $1/\wp=u^2(1+O(u^4))$ なので符号を $s'(0)=1$ で固定します。

$s^2=1/\wp$ を $u$ で微分して $2ss'=-\wp'/\wp^2$ を得ます。零点・極のない場所で二乗して [Weierstrass の微分方程式](../../../解析系/CA/CA9/index.md#thm-ca9-weierstrass-differential-equation) を使うと

$$
s'^2=\frac{\wp'^2}{4\wp^3}
=1-\wp^{-2}=1-s^4.
$$

これは有理型関数の恒等式として延長されます。原点近くでは $s'(0)=1$ なので正しい平方根の枝を選べて、$d\ell(s(u))/du=1$ と $\ell(s(0))=0$ から局所逆関数と一致します。尺度変更後の正の実半周期を $a$ とすると、$0<u<a$ では $\wp$ が1より大きく減少し、$s=1/\sqrt{\wp}$ は0から1へ増加します。この区間では $s'>0$ なので

$$
\frac{d}{du}\ell(s(u))=\frac{s'(u)}{\sqrt{1-s(u)^4}}=1.
$$

$u\uparrow a$ とすれば定義で示した積分の有限性により $a=\ell(1)$ です。従って $\mathcal P'=\mathcal P$ です。

平方根の一意性から $s(iu)=is(u)$、$s(-u)=-s(u)$、$s(\bar u)=\overline{s(u)}$。また $s(u+\varpi)/s(u)$ は平方が1の有理型関数だから定数であり、$u=-\varpi/2$ を入れると $-1$。回転の式により虚軸方向でも符号が反転します。

$u_0$ の単純極の留数を $r$ とすると、微分方程式の最高位の係数は $r^2=-r^4$、従って $r=\pm i$ です。実数 $t$ に対して

$$
b(t)=\frac{s((1+i)t)}{1+i}
$$

と置くと、共役と回転の式により実数値で、$b(0)=0,b'(0)=1$ です。ここで $b'(t)=s'((1+i)t)$ なので、$(1+i)^4=-4$ より

$$
b'(t)^2=1+4b(t)^4.
$$

従って $0<t<\varpi/2$ で $b'>0$ です。$b(t)$ は $t=\varpi/2$ に単純極を持ち、正の値から発散します。その主要項は

$$
\frac{r}{2i(t-\varpi/2)}
$$

です。$t-\varpi/2<0$ だから $r=-i$ と分かります。各平行移動で符号が反転するので一般の留数も得られます。
<!-- proof-end -->

最も近い極は $\varpi(\pm1\pm i)/2$ の4点です。その距離は $R=\varpi/\sqrt2$、次の極までの距離は $\sqrt5R$。また $\mathcal P$ は $\wp$ の周期格子であって、$s$ 自体の周期格子と同一ではありません。例えば $\varpi$ の平行移動は符号を反転させます。

三次曲線の点 $(X,Y)=(\wp,\wp'/2)$ は [格子加法と割線・接線加法の一致](../../EC/EC3/index.md#thm-ec3-group-uniformization) により格子上の加法を表します。$u\mapsto iu$ は $\mathcal P$ を保ち、座標に作用する式は第1節で求めたものです。これが $\mathbb Z[i]$ による複素乗法の具体例です。

## 3. 微分値が整数になる仕組み

通常の Taylor 係数には分母が現れても、原点での微分値は整数となる場合があります。収束するかどうかとは切り離して、形式的冪級数（各次数の係数だけを順に計算する級数）を扱います。標数0の体では正整数の倍数の1が0にならないので階乗で割れます。ここではその体と同じ1を持つ部分環 $B$ に微分値に相当する係数が入ることを条件にします。

<a id="def-rhp8-hurwitz-series"></a>

<!-- formal-statement-start -->
> **定義（Hurwitz級数）**
> 標数0の体の単位元を含む部分環 $B$ に対し、形式的冪級数 $\sum_{n\ge0}a_nu^n/n!$ がすべての $n$ で $a_n\in B$ を満たすとき、$B$ 上の Hurwitz級数とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp8-hurwitz-series -->
**定義の確認**。 $\exp(u)$ の各 $a_n$ は1なので $\mathbb Z$ 上の Hurwitz級数です。一方、$(\exp(u)-1)/u$ の $a_n$ は $1/(n+1)$。$n=1$ で $1/2$ となるため整数環上の条件を満たしません。
<!-- definition-example-end -->

<a id="lem-rhp8-hurwitz-closure"></a>

<!-- formal-statement-start -->
> **補題（Hurwitz級数の演算閉性）**
> 標数0の体の単位元を含む部分環 $B$ 上の [Hurwitz級数](#def-rhp8-hurwitz-series) は和・積・形式微分・定数項0の原始関数で閉じる。さらに定数項0の Hurwitz級数 $h$ に対し、$h^j/j!$（$j\ge0$）および $\exp(h)$ も Hurwitz級数である。
<!-- formal-statement-end -->

### 証明の見取り図

積を取ると係数に二項係数が現れます。階乗で割った冪は微分によって一つ前の冪へ還元できます。

<!-- proof-start -->
### 証明

二つの係数列を $a_n,b_n$ とすると積の $u^n/n!$ の係数は
$$
\sum_{k=0}^n\binom nk a_k b_{n-k}\in B.
$$
和は成分ごとの和、微分では $a_n$ を $a_{n+1}$ に、定数項0の積分では $a_n$ を $a_{n-1}$（$n\ge1$）に移します。$j=0$ の級数は1。$j\ge1$ の場合、
$$
\frac{d}{du}\frac{h^j}{j!}=\frac{h^{j-1}}{(j-1)!}h'.
$$
右辺は帰納仮定と積の閉性により Hurwitz級数、左辺の原始関数は定数項0なので結論が成立します。$h$ の定数項が0なら $h^j$ は次数 $j$ 未満に項を持たず、指数級数の各係数には有限個の項しか寄与しません。
<!-- proof-end -->

<a id="thm-rhp8-derivative-integers"></a>

<!-- formal-statement-start -->
> **定理（レムニスケート微分値の整数性）**
> [レムニスケート正弦](#def-rhp8-lemniscate-sine) の $n$ 階微分値を $A_n=s^{(n)}(0)$（$n\ge0$）とする。$A_0=0,A_1=1$ であり、$n\ge0$ について
$$
A_{n+2}=-2\sum_{a+b+c=n}\frac{n!}{a!b!c!}A_aA_bA_c
$$
> が成立する（添字は非負整数）。すべての $A_n$ は整数であり、$n\not\equiv1\pmod4$ では零、$n=4k+1$ では $(-1)^kA_n$ は $4^k$ で割れる正整数である。
<!-- formal-statement-end -->

### 証明の見取り図

微分方程式の次数を合わせると整数係数の漸化式が得られます。さらに複素数 $1+i$ で変数を拡大し、符号と2の因子を取り出します。

<!-- proof-start -->
### 証明

$s=\sum A_nu^n/n!$ を $s''=-2s^3$ に代入すると左辺は $\sum A_{n+2}u^n/n!$、右辺の三重積は定理の和になります。多項係数は $\binom na\binom{n-a}b$ だから整数であり帰納的にすべての $A_n$ が整数です。[レムニスケート正弦の極と対称性](#thm-rhp8-poles) の $s(iu)=is(u)$ より $(i^n-i)A_n=0$。従って $n\equiv1\pmod4$ 以外は零です。

$\mu=1+i$ と置き $g(x)=\mu s(x/\mu)$ とすれば $\mu^4=-4$ より
$$
g'(x)=s'(x/\mu),\qquad
g''(x)=\mu^{-1}s''(x/\mu)
=-2\mu^{-4}g(x)^3=\tfrac12g(x)^3.
$$
$g=\sum G_nx^n/n!$ と書くと

$$
G_0=0,\quad G_1=1,\quad G_{4k+1}=(-4)^{-k}A_{4k+1}.
$$

$G_{n+2}$ の漸化式は上の三重和の $-2$ を $1/2$ に変えたものです。非零の寄与は $a,b,c\ge1$ に限られます。添字がすべて異なる項は6通りの順列で同じ値を取ります。

二つ以上が等しい場合は、例えば $a=b$ とすると多項係数に

$$
\binom{2a}{a}=2\binom{2a-1}{a-1}
$$

が因子として現れます。よって帰納仮定で各 $G_j$ が非負整数なら三重和は偶数の非負整数です。

$k\ge1$ では $n=4k-1$ と置いて $(a,b,c)=(1,1,4k-3)$ の項が正となるため、$G_{4k+1}>0$ も帰納的に従います。
<!-- proof-end -->

例えば $A_5=-2\cdot3!=-12$。$A_9$ は $n=7$ の和で $(1,1,5)$ の三通りだけから
$$
A_9=-2\cdot3\cdot\frac{7!}{5!}(-12)=3024
$$
となります。$A_{13}$ では $(1,1,9)$ と $(1,5,5)$ が寄与し、$-2(3\cdot110\cdot3024+3\cdot2772\cdot144)=-4390848$ です。通常の係数 $A_5/5!=-1/10$ は整数ではありません。微分値と通常の係数は異なります。

逆関数の級数も明示できます。二項展開を原点の近くで積分すると
$$
\ell(t)=\sum_{k\ge0}\frac{\kappa_k}{4k+1}t^{4k+1},
\qquad \kappa_k=\frac{1}{4^k}\binom{2k}{k}.
$$
例えば $\ell(t)=t+t^5/10+t^9/24+O(t^{13})$。この分母の素数付値を後で追います。

## 4. 正方格子上の級数から整数に近い係数を取り出す

正方格子の点 $\lambda=a+bi$（$a,b$ は整数）を Gaussian の重み $e^{-\pi|\lambda|^2}$ で足し合わせます。この重みなら格子全体を足しても収束し、微分すると各格子点の冪が現れます。

<a id="def-rhp8-gaussian-theta"></a>

<!-- formal-statement-start -->
> **定義（Gaussian格子のtheta級数とモーメント）**
> $z\in\mathbb C$、整数 $n\ge0$ に対し（次数0の微分は関数自身を表す）
$$
\Theta(z)=\sum_{\lambda\in\mathbb Z[i]}
 e^{-\pi|\lambda|^2+\lambda z},
\qquad T_n=\Theta^{(n)}(0)
$$
> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp8-gaussian-theta -->
**定義の確認**。 任意の実数 $K>0$ を固定し、$|z|\le K$ とします。各項の絶対値は、$|\lambda|\ge2K/\pi$ なら
$$
\left|e^{-\pi|\lambda|^2+\lambda z}\right|
\le e^{-\pi|\lambda|^2+K|\lambda|}
\le e^{-\pi|\lambda|^2/2}
$$
です。次数 $n$ の微分後も $|\lambda|^n$ を掛けた同様の指数減衰で抑えられ、[格子点個数の二次評価](../../../解析系/CA/CA9/index.md#lem-ca9-lattice-point-count) によりコンパクト集合上で一様絶対収束します。従って整関数を定め、項別微分により
$$
T_n=\sum_{\lambda\in\mathbb Z[i]}\lambda^ne^{-\pi|\lambda|^2}
$$
を得ます。次数0では $\lambda^0=1$（$\lambda=0$ も含む）とします。$T_0\ge1>0$ であり、$\lambda\mapsto i\lambda$ は全格子点を置換して絶対値を保つので

$$
T_2=\sum_{\lambda\in\mathbb Z[i]}(i\lambda)^2e^{-\pi|\lambda|^2}
=-T_2=0.
$$

こうして収束と原点での微分値の両方を直接確認しました。
<!-- definition-example-end -->

次の等式は解析的に定義した正方格子上の級数を、整数の微分値を持つ級数へ変換します。$M(u)$ を $M''(u)=s(u)^2,\ M(0)=M'(0)=0$ で定まる原点近くの関数とします。

<a id="thm-rhp8-theta-moments"></a>

<!-- formal-statement-start -->
> **定理（Gaussian格子モーメントの規格化）**
> [Gaussian格子のtheta級数](#def-rhp8-gaussian-theta) と [レムニスケート正弦](#def-rhp8-lemniscate-sine) に対し、$M''=s^2,\ M(0)=M'(0)=0$ を満たす原点近くの正則関数 $M$ を取る。このとき原点近くで
$$
\frac{\Theta(2\pi u/\varpi)}{T_0}=\exp(2M(u)).
$$
> $k\ge0$ に対し
$$
r_k=\frac{T_{4k}}{T_0(\varpi/\pi)^{4k}}
\in 4^{-k}\mathbb Z.
$$
> 特に $r_0=1,\ r_1=1/4,\ r_2=17/16$ である。
<!-- formal-statement-end -->

### 証明の見取り図

一変数の正方格子上の級数を二つ掛け合わせて $\Theta$ を作り、その零点を数えます。対数の二階微分は周期関数になり、$2s^2$ と極の主部が一致します。分母の評価には第3節の整数性を再利用します。

<!-- proof-start -->
### 証明

$\theta(z)=\sum_{a\in\mathbb Z}e^{-\pi a^2+az}$ と書けば絶対収束により $\Theta(z)=\theta(z)\theta(iz)$。添字を一つずらして
$$
\theta(z+2\pi)=e^{\pi+z}\theta(z),\quad
\theta(z+2\pi i)=\theta(z)
$$
を得ます。前者は $-\pi a^2+2\pi a=-\pi(a-1)^2+\pi$ を使います。$\theta$ は偶関数で $\theta(0)>0$ なので恒等的に零ではありません。

境界に零点を含まない辺長 $2\pi$ の正方形を一つ取り、$h=\theta'/\theta$ を反時計回りに積分します。水平方向の対辺は虚周期で相殺し、垂直方向は $h(z+2\pi)-h(z)=1$ から積分が $2\pi i$ です。[偏角原理](../../../解析系/CA/CA4/index.md#thm-ca4-argument-principle) より内部には重複度込みで零点が1個あります。

$z_0=\pi(-1+i)$ を代入すると、級数の各項は
$$
(-1)^ae^{-\pi a(a+1)}
$$
となり、$a\mapsto-1-a$ の組で互いに打ち消し合います。従って $z_0$ は単純零点で、すべての零点はその $2\pi\mathbb Z[i]$ 平行移動です。実際、任意の零点類の代表を境界を避けた基本正方形に移せば上の個数評価に入ります。

$\theta(iz)$ の零点類も $-iz_0=z_0+2\pi$ から同じです。

$\Psi(u)=\Theta(2\pi u/\varpi)$ とします。$\Theta$ の変換則は
$$
\Theta(z+2\pi)=e^{\pi+z}\Theta(z),\quad
\Theta(z+2\pi i)=e^{\pi-iz}\Theta(z).
$$
後者では $\theta(iz-2\pi)=e^{\pi-iz}\theta(iz)$ を用いました。従って $(\Psi'/\Psi)'$ は $\mathcal P$ 周期です。零点は $u_0+\mathcal P$ にあり二位ですから、零点 $v$ の近くで $\Psi=(u-v)^2h_v$（$h_v(v)\ne0$）と書くと

$$
(\Psi'/\Psi)'=-\frac{2}{(u-v)^2}+(h_v'/h_v)'.
$$

一方 [レムニスケート正弦の極と対称性](#thm-rhp8-poles) から

$$
s(u)=\frac{r}{u-v}+c+O(u-v),\qquad r^2=-1.
$$

$s''=-2s^3$ で $(u-v)^{-2}$ の係数を比較すると $0=-6r^2c$ なので $c=0$ です。よって $2s^2$ の主部も $-2/(u-v)^2$ のみです。

差 $(\Psi'/\Psi)'-2s^2$ は極のない楕円関数であり、[非定数楕円関数は極を持つ](../../../解析系/CA/CA9/index.md#cor-ca9-nonconstant-has-pole) から定数です。$\Theta$ は回転で不変であるため $\Theta'(0)=\Theta''(0)=0$、$s(0)=0$。差を原点で評価すると0。従って原点近くで対数を二回積分し、初期値 $\Psi(0)=T_0,\Psi'(0)=0$ を使えば第一式が得られます。

[レムニスケート微分値の整数性](#thm-rhp8-derivative-integers) の証明で使った $g(x)=\mu s(x/\mu)$（$\mu=1+i$）は整数環上の Hurwitz級数でした。$E(x)=2M(x/\mu)$、すなわち $2M(u)=E(\mu u)$ と置きます。$x$ で二回微分し、$s(x/\mu)=g(x)/\mu$ を代入すると
$$
E''(x)=2\mu^{-2}M''(x/\mu)
=2\mu^{-4}g(x)^2=-\tfrac12 g(x)^2,\quad E(0)=E'(0)=0.
$$
$g(0)=0$ なので $g^2/2=\int_0^x gg'\,dx$ は [Hurwitz級数の演算閉性](#lem-rhp8-hurwitz-closure) により整数環上の Hurwitz級数です。従って $E$ と $\exp(E)$ もそうです。$\exp(E)=\sum e_nx^n/n!$ とすれば $e_n\in\mathbb Z$。$u^{4k}$ の係数を第一式で比較して
$$
\frac{T_{4k}(2\pi/\varpi)^{4k}}{T_0}
=e_{4k}\mu^{4k}=(-4)^k e_{4k}.
$$
従って $r_k=(-1)^k e_{4k}/4^k$ です。

具体値は $s=u-u^5/10+O(u^9)$ から $s^2=u^2-u^6/5+O(u^{10})$、
$$
2M=u^4/6-u^8/140+O(u^{12}),
$$
$$
\exp(2M)=1+u^4/6+17u^8/2520+O(u^{12})
$$
となります。$r_k$ は $\exp(2M)$ の $u^{4k}$ の係数に $(4k)!/2^{4k}$ を掛けたものなので $r_1=24/(6\cdot16)=1/4$、$r_2=40320\cdot17/(2520\cdot256)=17/16$ です。
<!-- proof-end -->

この計算で正方格子上の級数そのものが整数になるのではなく、周期の冪と $T_0$ を除いた数の分母が制御されます。$T_0$ は絶対収束する正の定数で、$T_0=\theta(0)^2$ です。ここでの主眼は比 $T_{4k}/T_0$ なので、$T_0$ の絶対的な周期表示は原典 Proposition Le7 を参照してください。

## 5. 極の位置で微分値の大きさを測る

整除条件が多くても整数が巨大なら素数への制約は弱くなります。第2節の極の位置を使い、微分値の大きさを明示的に評価します。

<a id="thm-rhp8-size"></a>

<!-- formal-statement-start -->
> **定理（最短極によるレムニスケート係数の評価）**
> $A_n=s^{(n)}(0)$、$R=\varpi/\sqrt2$ とする。任意の固定実数 $1<C<\sqrt5$ に対し、$n=4k+1\to\infty$ で
$$
\frac{A_n}{n!}=4(-1)^kR^{-n-1}(1+O(C^{-n})).
$$
> 特に
$$
\log|A_n|=\log n!-(n+1)\log R+\log4+O(C^{-n}).
$$
<!-- formal-statement-end -->

### 証明の見取り図

最も近い四つの単純極の主部を取り除けば、残った関数はより大きい円板で正則です。主部の Taylor 係数は幾何級数で読め、残りには Cauchy の評価を使います。

<!-- proof-start -->
### 証明

[レムニスケート正弦の極と対称性](#thm-rhp8-poles) から最近接極は $P_j=i^ju_0$（$j=0,1,2,3$）、留数は $-i(-1)^j$ です。次の極までの距離は $\sqrt5R$ なので
$$
H(u)=s(u)-\sum_{j=0}^3\frac{-i(-1)^j}{u-P_j}
$$
は $|u|<\sqrt5R$ で正則です。$r=CR$ と置くと $H$ は閉円板 $|u|\le r$ の近傍で正則だから、[Cauchy評価](../../../解析系/CA/CA3/index.md#thm-ca3-cauchy-estimate) より

$$
|[u^n]H|\le\max_{|u|=r}|H(u)|r^{-n}.
$$

ここで $[u^n]$ は普通の冪級数係数を表します。Hurwitz級数の係数とは $A_n=n![u^n]s$ の関係にあります。

各主部は $|u|<R$ で幾何級数展開でき、$u^n$ の係数は $i(-1)^jP_j^{-n-1}$。$n=4k+1$ なら $i^{-j(n+1)}=(-1)^j$ で4項すべてが $iu_0^{-n-1}$ に等しい。$u_0=Re^{i\pi/4}$ を代入すると
$$
4iu_0^{-n-1}=4(-1)^k R^{-n-1}.
$$
誤差 $O((CR)^{-n})$ を主項で割れば $O(C^{-n})$ です。十分大きい $n$ で誤差の絶対値は $1/2$ 以下となるため $\log(1+O(C^{-n}))=O(C^{-n})$ が成立し、対数の式を得ます。
<!-- proof-end -->

$n=5$ では $A_5/5!=-1/10$、$R\approx1.8541$ による主項は約 $-0.0985$。一方、微分値には $n!$ が残ることに注意してください。絶対値を評価するうえで周期がもたらす節約は $R^{-n}$ ですが、階乗の成長を打ち消すわけではありません。

## 6. 惰性素数の利得を具体的に計算する

[RHP6の二次文字による補助体の素数選択](../RHP6/index.md#thm-rhp6-character-splitting) により、$\mathbb Q(i)$ で惰性となる奇素数は $p\equiv3\pmod4$ です。

[p進付値](../../ANF/ANF9/index.md#def-anf9-p-adic-valuation) を有理数へ拡張した $v_p$ を用い、$v_p(0)=+\infty$ とします。[局所化整数環](../../ANF/ANF9/index.md#def-anf9-localized-integers) を

$$
B=\mathbb Z_{(p)}=\{a/b:a,b\in\mathbb Z,\ p\nmid b\}
$$

とします。これは $v_p\ge0$ の有理数からなる環です。以下の $B[[t]]$ は $B$ の元を係数とする形式的冪級数の環であり、合同式は各係数についての合同式です。

普通の Taylor 係数に分母があっても、適切な座標に換えた後に微分すれば利得が得られます。

まず逆積分の係数 $\kappa_k$ の合同式を確認します。$N!_p$ は $1$ から $N$ までのうち $p$ で割れない整数だけを掛けた積（空積は1）とします。

<a id="lem-rhp8-log-congruence"></a>

<!-- formal-statement-start -->
> **補題（レムニスケート逆積分の合同式）**
> $p\equiv3\pmod4$ を素数、$q=p^2$、$B=\mathbb Z_{(p)}$ とする。[レムニスケート正弦](#def-rhp8-lemniscate-sine) の逆級数 $\ell$ について
$$
\ell(t)+p^{-1}\ell(t^q)\in B[[t]].
$$
<!-- formal-statement-end -->

### 証明の見取り図

分母 $4k+1$ の付値に応じて場合分けします。分母が $p^2$ を含む場合には二段階で階乗の $p$ の因子を除き、残る単元の積を法 $p^{a-1}$ で比較します。

<!-- proof-start -->
### 証明

$N!=p^{\lfloor N/p\rfloor}\lfloor N/p\rfloor!N!_p$ は $p$ の倍数を分けた等式です。$P=p^b$、$b\ge1$ とすると、法 $P$ で $p$ と互いに素な剰余類全体の積は $-1$。逆元で組にすれば残る自己逆元は $\pm1$ のみです（$P\mid(x-1)(x+1)$ かつ $p$ は奇数）。従って
$$
(N+P)!_p\equiv-N!_p\pmod P.
$$
また $0\le d<P$ で $(P-1)!_p$ の最後の $d$ 個の整数から $p$ の倍数を除くと、それらは $-1,-2,\ldots,-d$ のうち単元の積に合同なので
$$
d!_p(P-1-d)!_p\equiv(-1)^{1+d-\lfloor d/p\rfloor}\pmod P.
$$

$m=4k+1$、$a=v_p(m)$ とします。$a=0$ なら $\kappa_k/m\in B$。$a\ge1$ のとき $m=p(4j+3)$ と書けます。実際 $p\equiv-1\pmod4$ なので $m/p\equiv3\pmod4$。すると
$$
k=pj+(3p-1)/4,\quad
2k=p(2j+1)+(p-1)/2.
$$
余りはいずれも $0$ 以上 $p$ 未満です。階乗の分解より
$$
\binom{2k}{k}
=p(2j+1)\binom{2j}{j}\frac{(2k)!_p}{(k!_p)^2}.
$$
最後の比は $p$ で割れないので $v_p(\kappa_k)\ge1$。$a=1$ の場合の係数も $B$ に入ります。

$a\ge2$ なら $m=q(4k'+1)$。$j=pk'+(p-3)/4$、$2j=2pk'+(p-3)/2$ なので、さらに階乗を分解して
$$
\kappa_k=p\kappa_{k'}(2j+1)4^{k'-k}
 \frac{(2k)!_p(2j)!_p}{(k!_p j!_p)^2}.
$$
$P=p^{a-1}$ と置き $m/p=Pw$（$w$ は正の奇数）と書きます。$2(2j+1)=Pw-1$ から $2j+1\equiv-1/2\pmod P$。また $4(k-k')=(q-1)(4k'+1)$ であり、$p^{a-2}$ が $4k'+1$ を割るので $2(k-k')$ は $\varphi(P)=(p-1)p^{a-2}$ の倍数です。単元群の位数による冪の合同式より $4^{k'-k}=2^{-2(k-k')}\equiv1\pmod P$。

次に $2k=P(pw-1)/2+(P-1)/2$、$2j+1=P(w-1)/2+(P-1)/2$ と分解します。$d=(P-1)/2$ と置くと上の周期式から
$$
(2k)!_p(2j+1)!_p\equiv
(-1)^{(p+1)w/2-1}(d!_p)^2.
$$
指数 $(p+1)w/2-1$ は奇数です。また $1+d-\lfloor d/p\rfloor=1+p^{a-2}(p-1)/2$ は偶数なので反転の合同式から $(d!_p)^2\equiv1$。従って左辺は $-1$ に合同で、$2j+1\equiv-1/2\pmod P$ は単元です。$(2j+1)!_p=(2j+1)(2j)!_p$ なので、左辺の合同式 $-1$ を $-1/2$ で割ると $(2k)!_p(2j)!_p\equiv2\pmod P$ です。

分母については $k+j=P(p+1)w/4-1$。$k$ の $P$ での余りを $k_0$ とすると $j$ の余りは $P-1-k_0$。周期式と反転の式により $k!_p j!_p\equiv\pm1\pmod P$、従ってその平方は1に合同です。すべてを合わせると
$$
(2j+1)4^{k'-k}
\frac{(2k)!_p(2j)!_p}{(k!_p j!_p)^2}
\equiv(-1/2)\cdot1\cdot2=-1\pmod P.
$$

$p\kappa_{k'}$ を掛けると、$\kappa_{k'}\in B$ と $pP=p^a$ により

$$
\kappa_k+p\kappa_{k'}\in p\kappa_{k'}P B\subseteq p^a B.
$$
$\ell(t)+p^{-1}\ell(t^q)$ の $t^m$ の係数は $a\ge2$ の場合 $(\kappa_k+p\kappa_{k'})/m$ なので $B$ に属します。$m\not\equiv1\pmod4$ では $q\equiv1\pmod4$ より両方の寄与は零です。これで全次数が処理されました。
<!-- proof-end -->

例えば $p=3$ では $\kappa_2=3/8$、$m=9$ で $\kappa_2+3=27/8$。係数は $3/8$ となります。符号を反対にすると $(3/8-3)/9=-7/24$ となり $3$ の分母が残ります。

次は座標変換を構成します。$L(T)=\sum_{e\ge0}(-1)^e T^{q^e}/p^e$ と置くと $L(T)+L(T^q)/p=T$ です。線形項1、定数項0の級数の合成逆は次数順に一意に決まるため、$U=s\circ L$ が定義できます。以下の二つの計算はこの一変数の例に限定します。一般の形式群とその高さは次講で扱います。

<a id="lem-rhp8-integral-coordinate"></a>

<!-- formal-statement-start -->
> **補題（レムニスケートの整係数座標変換）**
> $p\equiv3\pmod4$ を満たす素数 $p$ に対し、$q=p^2$、$B=\mathbb Z_{(p)}$ とする。[レムニスケート正弦](#def-rhp8-lemniscate-sine) の原点での Taylor 級数を $s$ とする。
$$
L(T)=\sum_{e\ge0}(-1)^ep^{-e}T^{q^e}
$$
> と置く。このとき $U=s\circ L$ は奇級数であり、
$$
U\in B[[T]],\qquad U'(0)=1
$$
> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

$\ell(U)=L$ を一係数ずつ解きます。法 $p$ での $q$ 乗と変数の $q$ 乗が一致することにより、逆積分の分母を打ち消せます。

<!-- proof-start -->
### 証明

この証明では $[t^m]$ を通常の冪級数係数、$U'(0)$ を $T$ に関する形式微分の定数項とします。$\phi(t)=\ell(t)+\ell(t^q)/p$ は [レムニスケート逆積分の合同式](#lem-rhp8-log-congruence) より $B[[t]]$ の元で線形項1。$\ell_m=[t^m]\ell,\ \phi_m=[t^m]\phi$ と書けば $\ell_m=\phi_m-p^{-1}\ell_{m/q}$（$q\nmid m$ では第二項0）。従って正整数 $m$ について $q^e\mid m,\ q^{e+1}\nmid m$ なら

$$
\ell_m=\sum_{r=0}^{e}(-1)^rp^{-r}\phi_{m/q^r},
\qquad v_p(\ell_m)\ge-e
$$

です。

定数項0の $A,B_1\in B[[T]]$ が $A\equiv B_1\pmod p$ を満たすとします。二項展開より

$$
A^p-B_1^p\in p^2B[[T]].
$$

より一般に、$C-D\in p^dB[[T]]$（$d\ge1$）なら

$$
C^p-D^p\in p^{d+1}B[[T]].
$$

中間の二項係数は $p$ の倍数、最後の項は $p^{dp}$ を含みます。$m=p^h m_0$（$p\nmid m_0$）とし、まず $m_0$ 乗の差に $p$ が残ることを因数分解で確認してから $h$ 回 $p$ 乗すると
$$
A^m-B_1^m\in p^{1+h}B[[T]].
$$
$q^e\mid m$ なら $h\ge2e$。従って $\ell_m(A^m-B_1^m)$ は $p^{1+h-e}B[[T]]\subseteq pB[[T]]$ に入り、各係数で有限和を取ることにより $\ell(A)-\ell(B_1)\in pB[[T]]$ です。

$U=T+\sum_{n\ge2}u_nT^n$ とし、$n$ 未満の係数が $B$ に属すると仮定します。$V$ を次数 $n-1$ までの切断とします。従って $U-V=u_nT^n+O(T^{n+1})$ です。この節の $O(T^m)$ は次数 $m$ 未満の係数がすべて0であることを意味し、解析的収束は仮定しません。$\phi$ の線形項が1、$q>1$ なので法 $T^{n+1}$ で
$$
L=\ell(U)=\phi(U)-p^{-1}\ell(U^q)
 \equiv\phi(V)+u_nT^n-p^{-1}\ell(V^q).
$$
[局所化整数環の剰余環](../../ANF/ANF9/index.md#lem-anf9-localized-quotients) $B/pB=\mathbb F_p$ では

$$
V(T)^q\equiv V(T^q)\pmod p.
$$

これは二項係数の消失と各係数の $q$ 乗が元の係数に等しいことによります。先ほどの差の評価を適用すると

$$
\ell(V^q)=\ell(V(T^q))+pW,\qquad W\in B[[T]].
$$

また $V(T^q)$ と $U(T^q)$ は法 $T^{n+1}$ で一致するため

$$
\ell(V(T^q))\equiv L(T^q)\pmod{T^{n+1}}.
$$

従って
$$
u_nT^n\equiv L+p^{-1}L(T^q)-\phi(V)+W
=T-\phi(V)+W\pmod{T^{n+1}}.
$$
右辺の係数は $B$ に入るので帰納法が閉じます。$L$ と $s$ は奇級数（偶数次数の係数がすべて0）なので $U(-T)=s(L(-T))=-s(L(T))$ です。従って $U$ も奇級数です。
<!-- proof-end -->

$p=3$ の具体値は $L(T)=T-T^9/3+O(T^{81})$ であり
$$
s(L(T))=T-T^5/10-13T^9/40+O(T^{13}).
$$
分母10,40はいずれも3と互いに素です。$L$ の符号を正に変えれば $T^9$ の係数は $41/120$ となり失敗します。

<a id="thm-rhp8-inert-divisibility"></a>

<!-- formal-statement-start -->
> **定理（惰性素数でのレムニスケート微分値の下界）**
> $p\equiv3\pmod4$ を素数とし、[レムニスケート正弦](#def-rhp8-lemniscate-sine) の $A_n=s^{(n)}(0)$、$n\ge1$ とする。このとき
$$
v_p(A_n)\ge\left\lfloor\frac{np}{p^2-1}\right\rfloor .
$$
<!-- formal-statement-end -->

### 証明の見取り図

モデル級数 $L$ の逆級数に対して変数を拡大すると Hurwitz級数になります。実際の $s$ はその逆級数と整係数座標変換との合成です。最後に階乗の付値を足し、床関数の誤差まで調べます。

<!-- proof-start -->
### 証明

$q=p^2$、$\tau=p^{p/(q-1)}>0$、$b=L^{-1}$ とします。ここで $L$ は [整係数座標変換](#lem-rhp8-integral-coordinate) のモデル級数、$b$ はその形式的な合成逆です（第2節の実関数 $b(t)$ とは別の局所記号です）。$L$ の線形項が1であることが逆級数の存在条件です。$b$ は $L(b(z))=z$ より
$$
b(z)=z-\sum_{e\ge1}(-1)^ep^{-e}b(z)^{q^e}
$$
を満たします。次数帰納法から $b$ の非零項の次数は $1\bmod(q-1)$ に限られます。実際、$q^e$ 個のそのような次数の和は $q^e\equiv1\bmod(q-1)$。$q^e\ge2$ なので右辺の次数 $n$ は $b$ の次数 $n$ 未満だけで決まります。

この節では新たに $H(x)=\tau b(x/\tau)$ と置きます（第5節で使った $H$ とは別です）。$L(b(x/\tau))=x/\tau$ に $\tau$ を掛け、$b(x/\tau)=H(x)/\tau$ を各項に代入すると、係数は有理数（非零次数 $n$ では $\tau^{1-n}$ が整数冪の $p$）であり
$$
H=x-\sum_{e\ge1}\frac{(-1)^e}{p^{d_e}}H^{q^e},
\qquad d_e=e+\frac{p(q^e-1)}{q-1}.
$$
[二項係数の素数付値公式](../RHP5/index.md#thm-rhp5-binomial-valuation) により
$$
v_p(q^e!)=\sum_{j=1}^{2e}p^{2e-j}
=\frac{q^e-1}{p-1}.
$$
これと $d_e$ の差は $(q^e-1)/(q-1)-e=1+q+\cdots+q^{e-1}-e\ge0$。従って $q^e!/p^{d_e}$ は整数です。各次数に寄与する $e$ は有限個であり、次数 $n-1$ までの $H$ が整数環上の Hurwitz級数なら [Hurwitz級数の演算閉性](#lem-rhp8-hurwitz-closure) によって $H^{q^e}/q^e!$ の次数 $n$ の微分値は整数です。この値は $H$ の次数 $n$ の項を使わないので帰納法で $H$ 自身の微分値の整数性が従います。

[レムニスケートの整係数座標変換](#lem-rhp8-integral-coordinate) より $U=s\circ L$ と $L\circ b=\mathrm{id}$ から

$$
s(z)=U(b(z)),\qquad U(T)=\sum_{j\ge1}u_jT^j.
$$

ここで $u_j\in B$、偶数 $j$ では $u_j=0$ です。$b(z)=\tau^{-1}H(\tau z)$ と書き、

$$
\frac{H(x)^j}{j!}=\sum_{n\ge0}h_{j,n}\frac{x^n}{n!}
$$

と置くと $h_{j,n}\in\mathbb Z$ です。$n<j$ または $n\not\equiv j\bmod(q-1)$ なら $h_{j,n}=0$ です。したがって
$$
A_n=\sum_{\substack{1\le j\le n\\j\equiv n\bmod(q-1)}}
 u_jj!\,p^{p(n-j)/(q-1)}h_{j,n}.
$$

最後に $j$ が奇数であることを使います。$j=\sum_{h\ge0}d_hp^h$、$0\le d_h<p$ と展開して階乗付値公式の有限和の順序を交換すると $v_p(j!)=\sum_h d_h(p^h-1)/(p-1)$。よって
$$
(q-1)v_p(j!)-pj
=-pd_0-d_1+\sum_{h\ge2}d_h(p^h-p-1).
$$
右辺は $-(q-1)$ 以上で、等号となるのは $d_0=d_1=p-1$、他の桁がすべて0の場合、すなわち $j=q-1$ のみ。$j$ は奇数なのでこの例外はありません。従って $v_p(j!)>pj/(q-1)-1$、整数であることから $v_p(j!)\ge\lfloor pj/(q-1)\rfloor$。上の和の各非零項では $p(n-j)/(q-1)$ は整数であり、その付値は
$$
\left\lfloor\frac{pj}{q-1}\right\rfloor+
\frac{p(n-j)}{q-1}
=\left\lfloor\frac{pn}{q-1}\right\rfloor
$$
以上です。[付値の和の評価](../../ANF/ANF9/index.md#prop-anf9-valuation-rules) から和にも同じ下界が成立します。
<!-- proof-end -->

例えば $A_9=3024=2^4\cdot3^3\cdot7$ では $p=3,7$ に対する下界はそれぞれ $\lfloor27/8\rfloor=3$、$\lfloor63/48\rfloor=1$ でともに等号です。$p=5$ は分裂する素数であり、$v_5(A_9)=0<\lfloor45/24\rfloor=1$。惰性という仮定を除けないことが分かります。

## 7. 整除性と大きさを比較する

$n=4k+1$ なら [レムニスケート微分値の整数性](#thm-rhp8-derivative-integers) により $A_n\ne0$ かつ $v_2(A_n)\ge2k$。奇素数には [惰性素数でのレムニスケート微分値の下界](#thm-rhp8-inert-divisibility) を適用します。[整除性の対数会計](../RHP5/index.md#thm-rhp5-log-divisibility-budget) により
$$
\frac{n-1}{2}\log2+
\sum_{p\equiv3\ (4)}
\left\lfloor\frac{np}{p^2-1}\right\rfloor\log p
\le\log|A_n|.
$$
和は有限です。なぜなら $p>n$ なら $np\le p(p-1)<p^2-1$ だからです。[最短極によるレムニスケート係数の評価](#thm-rhp8-size) を右辺に代入すると
$$
\log|A_n|=\log n!-(n+1)\log R+\log4+O(C^{-n})
$$
となります。利得係数 $p/(p^2-1)=1/p+1/p^3+1/p^5+\cdots$ は奇数位置の素数冪の重みを取り出しています。右辺には階乗が残り、素数の選択も $\mathbb Q(i)$ の惰性素数に固定されます。さらに一つの曲線から得られる微分値だけでは、多数の評価写像の階数・高さ・分母を同時に制御できません。

Rubinstein v2 §III.12 の Le1–Le4、Le6–Le9、Le11–Le19 のうち、本講は正方格子での極、微分値の整数性、格子モーメントの規格化、最近接極の主項、惰性素数での一変数の下界と会計を再現しました。これは原典が証明本体と区別している具体例です。一般の CM 体・多変数の核・格子の階数に同じ結論が成立することをここから推論してはいけません。

## 8. 演習

### Level A：基本計算

<a id="ex-rhp8-a1"></a>

#### A1. 四次曲線から三次曲線へ

$x=s(u),y=s'(u)$ とし $x\ne0$。$X=x^{-2},Y=-yx^{-3}$ について $X'=2Y$ と $Y^2=X^3-X$ を示し、$x\mapsto ix,y\mapsto y$ の像を計算せよ。

- Level: A
- ID: RHP8-A1

<!-- solution-start -->
**詳細解答。** $x'=y$ より $X'=-2x^{-3}y=2Y$。$y^2=1-x^4$ を使えば $Y^2=x^{-6}(1-x^4)=X^3-X$。また $(ix)^{-2}=-X$、$(ix)^{-3}=ix^{-3}$ だから新しい $Y$ は $iY$ です。二乗して $(X,-Y)$ となり、位数4の作用であることが確かめられます。
<!-- solution-end -->

<a id="ex-rhp8-a2"></a>

#### A2. 微分値と係数

漸化式から $A_5,A_9$ を求め、$s$ の次数9までの普通の Taylor 係数を求めよ。

- Level: A
- ID: RHP8-A2

<!-- solution-start -->
**詳細解答。** [レムニスケート微分値の整数性](#thm-rhp8-derivative-integers) より非零候補は次数1,5,9。$n=3$ では $(1,1,1)$ の項のみなので $A_5=-2\cdot6=-12$。$n=7$ では $(1,1,5)$ の3順列なので $A_9=-2\cdot3\cdot42\cdot(-12)=3024$。$5!=120,9!=362880$ で割ると
$$
s(u)=u-u^5/10+u^9/120+O(u^{13}).
$$
<!-- solution-end -->

<a id="ex-rhp8-a3"></a>

#### A3. 正方格子の極

$u_0=\varpi(1+i)/2$ とする。$u_0-\varpi$、$u_0+i\varpi$ の距離と留数を求めよ。

- Level: A
- ID: RHP8-A3

<!-- solution-start -->
**詳細解答。** [レムニスケート正弦の極と対称性](#thm-rhp8-poles) より第一点は $(a,b)=(-1,0)$、第二点は $(0,1)$ です。座標はそれぞれ $\varpi(-1+i)/2,\varpi(1+3i)/2$。距離は $\varpi\sqrt2/2=R$、$\varpi\sqrt{10}/2=\sqrt5 R$。どちらも $a+b$ は奇数なので留数は $i$ です。
<!-- solution-end -->

<a id="ex-rhp8-a4"></a>

#### A4. 付値と分裂素数

$A_{13}=-4390848$ の $2,3,7,11,5$ に関する付値を求め、定理の下界と比較せよ。

- Level: A
- ID: RHP8-A4

<!-- solution-start -->
**詳細解答。** $4390848/64=68607$、$68607/81=847=7\cdot121$ なので $|A_{13}|=2^6\cdot3^4\cdot7\cdot11^2$。指定順に付値は $6,4,1,2,0$。[レムニスケート微分値の整数性](#thm-rhp8-derivative-integers) による2の下界は $(13-1)/2=6$。[惰性素数でのレムニスケート微分値の下界](#thm-rhp8-inert-divisibility) は3で $\lfloor39/8\rfloor=4$、7で $\lfloor91/48\rfloor=1$、11で $\lfloor143/120\rfloor=1$。5は分裂素数であり、定理の対象外です。
<!-- solution-end -->

### Level B：証明と規格化

<a id="ex-rhp8-b1"></a>

#### B1. 逆積分と正しい符号

$p=3$ とし $\ell(T)$ の次数9までの係数を求めよ。$\ell(T)\pm\ell(T^9)/3$ の $T^9$ の係数をそれぞれ求め、どちらが3に関して整か確認せよ。

- Level: B
- ID: RHP8-B1

<!-- solution-start -->
**詳細解答。** $\kappa_0=1,\kappa_1=2/4=1/2,\kappa_2=6/16=3/8$ なので $\ell(T)=T+T^5/10+T^9/24+O(T^{13})$。$T^9$ の係数は加号で $1/24+1/3=3/8$、減号で $1/24-1/3=-7/24$。前者の付値は1、後者は $-1$。これは [レムニスケート逆積分の合同式](#lem-rhp8-log-congruence) の加号が必要であることを示す具体例です。
<!-- solution-end -->

<a id="ex-rhp8-b2"></a>

#### B2. モーメントの第二の値

$s(u)=u-u^5/10+O(u^9)$ から $2M$ と $\exp(2M)$ を次数8まで求め、$r_2$ を再計算せよ。

- Level: B
- ID: RHP8-B2

<!-- solution-start -->
**詳細解答。** $s^2=u^2-u^6/5+O(u^{10})$。二回の積分により $2M=2u^4/(3\cdot4)-2u^8/(5\cdot7\cdot8)+O(u^{12})=u^4/6-u^8/140+O(u^{12})$。指数級数の二次項まで使うと $u^8$ の係数は $-1/140+1/72=17/2520$。[Gaussian格子モーメントの規格化](#thm-rhp8-theta-moments) により $r_2=8!(17/2520)/2^8=17/16$。分母が $4^2$ を割ることも確認できます。
<!-- solution-end -->

<a id="ex-rhp8-b3"></a>

#### B3. 階乗付値の例外

$p=3$ とし、$j=5,8,9$ に対し $v_3(j!)$ と $\lfloor3j/8\rfloor$ を比較せよ。なぜ第6節で偶数次数を排除したか説明せよ。

- Level: B
- ID: RHP8-B3

<!-- solution-start -->
**詳細解答。** [二項係数の素数付値公式](../RHP5/index.md#thm-rhp5-binomial-valuation) から $v_3(5!)=1$、$v_3(8!)=2$、$v_3(9!)=3+1=4$。床関数は順に1,3,3。$j=8=3^2-1$ だけ下界を1下回ります。[惰性素数でのレムニスケート微分値の下界](#thm-rhp8-inert-divisibility) の証明では $U$ が奇級数なので $j=8$ の寄与がありません。偶数項のある任意の級数への無条件の適用はできません。
<!-- solution-end -->

<a id="ex-rhp8-b4"></a>

#### B4. モデル逆級数の拡大

$p=3$、$q=9$ として $L(T)=T-T^9/3+O(T^{81})$ の逆級数 $b(z)$ を次数9まで求めよ。$\tau=3^{3/8}$、$H(x)=\tau b(x/\tau)$ の9階微分値が整数となることを直接確認せよ。

- Level: B
- ID: RHP8-B4

<!-- solution-start -->
**詳細解答。** $b=z+cz^9+O(z^{17})$ と置くと $L(b)=z+(c-1/3)z^9+O(z^{17})$ なので $c=1/3$。$H=x+\tau^{-8}x^9/3+O(x^{17})=x+x^9/81+O(x^{17})$。9階微分値は $9!/81=4480$。$v_3(9!)=4$ と $v_3(81)=4$ が一致し、階乗が分母をすべて打ち消しています。
<!-- solution-end -->

### Level C：整数の大きさと利得の接続

<a id="ex-rhp8-c1"></a>

#### C1. 惰性素数と大きさの比較

$n=17$ のとき下界が非零となる惰性素数を列挙し、2の下界を含めた積を計算せよ。$A_{17}=21224560896$ と比較し、さらに最近接極から得る一般の対数評価と結び付けよ。

- Level: C
- ID: RHP8-C1

<!-- solution-start -->
**詳細解答。** $p>17$ なら $17p<p^2-1$。従って候補は $3,7,11$ のみです。[惰性素数でのレムニスケート微分値の下界](#thm-rhp8-inert-divisibility) による指数は $\lfloor51/8\rfloor=6,\lfloor119/48\rfloor=2,\lfloor187/120\rfloor=1$。[レムニスケート微分値の整数性](#thm-rhp8-derivative-integers) による2の指数は $(17-1)/2=8$ なので積は
$$
2^8\cdot3^6\cdot7^2\cdot11=100590336.
$$
$21224560896/100590336=211$ であり、実際に割り切れます。211はここで下界が要求しなかった因子です。

一般の $n\equiv1\bmod4$ では同じ積を $D_n$ とすれば $D_n\mid |A_n|$、$A_n\ne0$ より $D_n\le |A_n|$。[最短極によるレムニスケート係数の評価](#thm-rhp8-size) と合わせて
$$
\log D_n\le\log n!-(n+1)\log R+\log4+O(C^{-n}).
$$
この評価は $n$ を大きくすると階乗の項を含むので、これだけでは Riemann予想に必要な主不等式を得られません。利得の係数と大きさの損失を別々に改善する必要があります。
<!-- solution-end -->

## 9. 次講への橋

一つの関数の微分値に対して、格子から絶対値の評価を、素数ごとの座標変換から整除性を得ました。次講ではこの局所座標の背後にある形式群を学び、なぜ $p^2$ の次数が現れるか、どの条件のもとで多変数の係数へ一般化できるかを考えます。

### 参考文献

- [Rubinstein v2, §III.12（2026-11-22）](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)（Le1–Le4, Le6–Le9, Le11–Le19。最近接極の主項までを扱い、次の極の補正、全次数の theta 核の局所整性、一般の形式群への拡張は区別する）。
- [CA9 楕円関数・Weierstrass wp 関数](../../../解析系/CA/CA9/index.md)
- [EC3 複素一様化・格子・j不変量](../../EC/EC3/index.md)
