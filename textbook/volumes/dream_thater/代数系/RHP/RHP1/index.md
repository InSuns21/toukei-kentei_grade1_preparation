# RHP1 RH・Dirichlet GRHの零点主張と原始化

[ANT8のRiemann予想](../../ANT/ANT8/index.md#def-ant8-rh)と[Dirichlet GRH](../../ANT/ANT8/index.md#def-ant8-grh)では、零点が帯の中央にあるという主張を学びました。研究講読の最初に必要なのは、その主張がどの関数・どの点・どの文字に及ぶのかを確定することです。特に、原始文字と非原始文字では帯の外の零点が異なります。ここを区別しないと、後で素数冪和から零点を排除した際に何を証明したのかが分からなくなります。

本講では古典的な関数等式から零点の分類と反射を導き、原始化で臨界帯の零点が保存されることを示します。最後に、固定版の形式証明の到達命題と、そこからAbel数体に何が帰結するかを照合します。主不等式の証明は後の講で扱います。

## 1. ζの極・零点と命題の範囲

$s=\sigma+it$ と書き、$\sigma,t$ は実数とします。

正の実数 $x$ の複素冪は $x^s=\exp(s\log x)$（$\log$ は実自然対数）です。

臨界帯は $0<\sigma<1$、臨界線は $\sigma=1/2$ を指します。[Riemann ζ関数](../../../解析系/CA/CA12/index.md#def-ca12-riemann-zeta)は、$\sigma>1$ では

$$
\zeta(s)=\sum_{n\ge1}n^{-s}.
$$

[有理型解析接続](../../../解析系/CA/CA12/index.md#thm-ca12-meromorphic-continuation)により全平面で $1$ だけに単純極を持ち、留数は $1$ です。

例えば $\zeta(2)>1$ なので $2$ は零点ではありません。一方、[自明零点](../../../解析系/CA/CA12/index.md#cor-ca12-trivial-zeros)は $-2,-4,\ldots$ です。

[非自明零点の位置と対称性](../../ANT/ANT7/index.md#thm-ant7-zero-symmetry)により、残る零点は $0<\sigma<1$ にあり、$\rho,1-\rho,\bar\rho,1-\bar\rho$ の間で対称です。例えば仮に $\rho=3/5+2i$ が零点なら $2/5+2i$ も零点です。対称性だけでは $3/5=1/2$ にはなりません。

RHの量化は「すべての非自明零点について」であって、臨界線上のすべての点が零点という意味ではありません。極 $s=1$ は零点ではなく、有理型関数として値が発散する点です。形式化された複素数値関数は極にも値を割り当てることがあるため、後述のLean命題では $s\ne1$ を明示的に課しています。

## 2. 原始文字と完成関数

[Dirichlet文字](../../ANT/ANT3/index.md#def-ant3-character)は法 $q$ の単数群の乗法指標を非単数で零としたものです。

法 $q\ge2$ の単数上では、群の元の位数を $d$ とすれば $\chi(n)^d=1$ となるので $|\chi(n)|=1$ です。

[主文字](../../ANT/ANT3/index.md#def-ant3-principal)はすべての単数で $1$、非単数で $0$ を取る文字です。法 $1$ では全整数で値 $1$ の唯一の文字を許し、この文字は主文字かつ原始文字です。

法 $q\ge2$ では [Dirichlet L関数の定義](../../ANT/ANT3/index.md#def-ant3-l-function)により

$$
L(s,\chi)=\sum_{n\ge1}\chi(n)n^{-s}
\qquad(\sigma>1)
$$

とします。法 $1$ にも同じ式を用いると $L(s,\chi)=\zeta(s)$ となります。以後 $\bar\chi(n)=\overline{\chi(n)}$、$\chi^2(n)=\chi(n)^2$ と書き、どちらも同じ法の文字です。[誘導文字と原始文字](../../ANT/ANT3/index.md#def-ant3-primitive)の定義に従い、小さい法から誘導されない文字を原始とします。

$\chi(-1)^2=\chi(1)=1$ なので、偶奇 $a\in\{0,1\}$ を $\chi(-1)=(-1)^a$ で定められます。

例えば [法4の文字](../../ANT/ANT3/index.md#def-ant3-character) $\chi_4$ は剰余類 $1,3$ でそれぞれ $1,-1$、偶数で $0$ です。

単数群で $3^2\equiv1\pmod4$ かつ $(-1)^2=1$ なので乗法性が成立します。

法 $1,2$ では単数上の値は常に $1$ であり、$\chi_4(3)=-1$ なのでどちらからも誘導されず原始です。

$\chi_4(-1)=-1$ より $a=1$ です。

法 $5$ の二次文字は $-1\equiv4=2^2$ で値 $1$ なので $a=0$ です。

原始文字のL関数を左半平面へ反射するには、元の級数のままでは足りません。原始文字の法 $q$ を導手と呼びます。[Gamma関数](../../../解析系/CA/CA11/index.md#def-ca11-gamma-function)と導手・偶奇を反映する因子を掛け、次の完成関数を用います（[完成Hecke L関数の関数等式](../../AFR/AFR10/index.md#thm-afr10-completed-l)の規格化に、$s$ に依存しない係数 $q^{a/2}$ を掛けたもの）。

$$
\Lambda(s,\chi)=(q/\pi)^{(s+a)/2}
\Gamma((s+a)/2)L(s,\chi).
$$

法 $q>1$ の原始文字は非主文字です。主文字なら法 $1$ から誘導されるからです。完成関数はこの場合に整関数（全複素平面で正則な関数）となります。[Gauss和](../../ANT/ANT3/index.md#def-ant3-gauss-sum) $\tau(\chi)$ は一周期の文字値に複素指数を掛けて足したものです。

$$
\tau(\chi)=\sum_{r=1}^q\chi(r)e^{2\pi ir/q}.
$$
以下では、既習のGauss変換とFourier解析によって、導手の冪と反射定数まで計算します。

<a id="thm-rhp1-primitive-reflection"></a>

<!-- formal-statement-start -->
> **定理（原始Dirichlet L関数の古典的関数等式）**
>
> $q>1$、$\chi$ を法 $q$ の原始Dirichlet文字、$a\in\{0,1\}$ を $\chi(-1)=(-1)^a$ で定める。$\operatorname{Re}s>1$ で

$$
\Lambda(s,\chi)=(q/\pi)^{(s+a)/2}\Gamma((s+a)/2)L(s,\chi)
$$

と定めた完成関数は全平面に整関数として延長され、

$$
\Lambda(s,\chi)=\varepsilon_\chi
\Lambda(1-s,\bar\chi),
\qquad
\varepsilon_\chi=\frac{i^{-a}\tau(\chi)}{\sqrt q},
\qquad |\varepsilon_\chi|=1
$$

> が成立する。$\tau(\chi)=\sum_{r=1}^q\chi(r)e^{2\pi ir/q}$ はGauss和である。元の $L(s,\chi)$ も整関数に延長される。
<!-- formal-statement-end -->

### 証明の見取り図

Gaussianの周期化を法 $q$ の剰余類ごとに行い、各Fourier係数に文字の有限和を掛けます。これがGauss和に変わることで、変換後の文字は共役文字になります。最後にMellin積分を $t=1$ で分割すれば、関数等式と整関数性を同時に得ます。

<!-- proof-start -->
### 証明

ここから証明内の $t>0$ は $s$ の虚部ではなく独立な実数の積分パラメータです。$x$ を実積分変数、$y$ を実周波数として、

$$
g_t(x)=x^a e^{-\pi tx^2/q},
\qquad
\widehat g_t(y)=\int_{\mathbb R}g_t(x)e^{-2\pi ixy}\,dx
$$

とします。$a=0$ では $x^0=1$ とします。[GaussianのFourier変換](../../../解析系/FOU/FOU3/index.md#lem-fou3-gaussian-transform)で指数の係数を $\pi t/q$、周波数を $2\pi y$ に取ると

$$
\widehat{e^{-\pi tx^2/q}}(y)
=(q/t)^{1/2}e^{-\pi qy^2/t}.
$$

$a=1$ の場合は $x$ を掛ける操作を周波数 $y$ の微分に移します。$t,x$ を固定した積分核の $y$ 微分の絶対値は $2\pi|x|e^{-\pi tx^2/q}$ 以下で可積分です。[優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)を差商に適用して積分の下で微分すると

$$
\begin{aligned}
\frac{d}{dy}\widehat{e^{-\pi tx^2/q}}(y)
&=-2\pi i\int_{\mathbb R}x e^{-\pi tx^2/q}e^{-2\pi ixy}\,dx\\
&=-2\pi i\widehat g_t(y).
\end{aligned}
$$

一方、Gaussian変換を連鎖律で微分すると

$$
\frac{d}{dy}\bigl((q/t)^{1/2}e^{-\pi qy^2/t}\bigr)
=-2\pi(q/t)^{3/2}y e^{-\pi qy^2/t}.
$$

両式を等置して $-2\pi i$ で割り、$1/i=-i$ を使えば

$$
\widehat g_t(y)=
-i(q/t)^{3/2}y e^{-\pi qy^2/t}
\quad(a=1).
$$

両場合をまとめると

$$
\widehat g_t(y)=i^{-a}(q/t)^{a+1/2}
y^a e^{-\pi qy^2/t}.
$$

ここで $a=0$ では $y^0=1$ とします。周期 $q$ の関数 $P_t(x)=\sum_{k\in\mathbb Z}g_t(x+kq)$ を作ります。Gaussianの減衰によって、この和と任意階の $x$ 微分は有界区間上一様収束します。第 $m$ Fourier係数は

$$
\frac1q\int_0^q P_t(x)e^{-2\pi imx/q}\,dx
=\frac1q\widehat g_t(m/q).
$$

これは各項で $u=x+kq$ と置換し、$e^{2\pi imk}=1$ を使って積分区間を結合した結果です。滑らかな周期関数なので[Fourier級数の収束定理](../../../解析系/FOU/FOU2/index.md#thm-fou2-dirichlet-convergence)を周期 $q$ に変数変換して適用でき、係数もGaussian減衰により絶対総和可能です。

$$
P_t(r)=\frac1q\sum_{m\in\mathbb Z}
e^{2\pi imr/q}\widehat g_t(m/q).
$$

$\theta_\chi(t)=\sum_{n\in\mathbb Z}\chi(n)g_t(n)$ とおき、剰余類 $r=1,\ldots,q$ に分けます。[原始文字のGauss変換](../../ANT/ANT3/index.md#thm-ant3-gauss-transform)で有限和を計算すると

$$
\begin{aligned}
\theta_\chi(t)
&=\sum_{r=1}^q\chi(r)P_t(r)\\
&=\frac{\tau(\chi)}q
\sum_{m\in\mathbb Z}\bar\chi(m)\widehat g_t(m/q)\\
&=\frac{i^{-a}\tau(\chi)}{\sqrt q}
t^{-a-1/2}\theta_{\bar\chi}(1/t).
\end{aligned}
$$

最後の等号では $(q/t)^{a+1/2}(m/q)^a/q=q^{-1/2}t^{-a-1/2}m^a$ です。[Gauss和の絶対値](../../ANT/ANT3/index.md#thm-ant3-gauss-magnitude)により $|\varepsilon_\chi|=1$ です。ここで原始性を落とせばGauss変換の定理を適用できません。

$n=0$ の項は $\chi(0)=0$ のため消えます。負の整数の項は $\chi(-n)(-n)^a=\chi(n)n^a$ なので正の整数の項と等しくなります。従って $t\ge1$ では $\theta_\chi(t)$ は指数的に減衰します。実際、$n\ge1$ なら $e^{-\pi tn^2/q}\le e^{-\pi t/(2q)}e^{-\pi n^2/(2q)}$ なので、残る $n^a$ 付きの和は有限な定数で抑えられます。$t\downarrow0$ では変換式により $\theta_\chi(t)=O(t^{-a-1/2}e^{-\pi/(2qt)})$ です。

$\sigma>1$ で [Gamma関数のEuler積分](../../../解析系/CA/CA11/index.md#def-ca11-gamma-function)を $z=(s+a)/2$、$u=\pi n^2t/q$ として適用します。

$$
\int_0^\infty e^{-\pi n^2t/q}t^{(s+a)/2-1}\,dt
=(q/(\pi n^2))^{(s+a)/2}\Gamma((s+a)/2).
$$

絶対値を積分した総和は定数倍の $\sum_{n\ge1}n^{-\sigma}$ で有限なので、総和と積分を交換できます。

$$
\frac12\int_0^\infty
\theta_\chi(t)t^{(s+a)/2}\frac{dt}{t}
=\Lambda(s,\chi).
$$

両端の指数減衰は $s$ の任意のコンパクト集合上で冪および $\log t$ の任意の固定冪を上回るので、積分は全平面で正則です。$0<t<1$ の部分に変換式を代入します。$u=1/t$ は正の実数上で可逆で、逆関数 $t=1/u$ の導関数は $dt/du=-u^{-2}$ です。[置換積分](../../../基礎科目/RA/RA4/index.md#thm-ra4-substitution)により $dt/t=-du/u$ となり、積分端点は $\infty$ から $1$ へ逆転します。また

$$
t^{-a-1/2}t^{(s+a)/2}
=u^{(1-s+a)/2}.
$$

$J_\chi(s)=\frac12\int_1^\infty\theta_\chi(t)t^{(s+a)/2}\,dt/t$ と書けば

$$
\Lambda(s,\chi)=J_\chi(s)+\varepsilon_\chi J_{\bar\chi}(1-s).
$$

変換式を共役文字にも適用し二回反転すると、$\theta_\chi(t)=\varepsilon_\chi\varepsilon_{\bar\chi}\theta_\chi(t)$ となります。$t\to\infty$ で $e^{\pi t/q}\theta_\chi(t)\to2$（$n=1$ の寄与、残りは指数減衰）だから $\varepsilon_\chi\varepsilon_{\bar\chi}=1$ です。従って上の式に $\bar\chi,1-s$ を代入して $\varepsilon_\chi$ を掛けると、求める関数等式になります。

[逆Gamma関数の積表示](../../../解析系/CA/CA11/index.md#thm-ca11-reciprocal-product)により $1/\Gamma$ は整関数です。完成関数に $(q/\pi)^{-(s+a)/2}/\Gamma((s+a)/2)$ を掛けて $L$ を取り出すと整関数性も従います。
<!-- proof-end -->

法 $4$ の例では [Gauss和](../../ANT/ANT3/index.md#def-ant3-gauss-sum) は $i-(-i)=2i$、$a=1$、$\varepsilon_{\chi_4}=(-i)2i/2=1$ です。法 $1$ には $n=0$ の項を除いた上の議論をそのまま適用できません。[ζの関数等式](../../../解析系/CA/CA12/index.md#thm-ca12-functional-equation)を用い、$\pi^{-s/2}\Gamma(s/2)\zeta(s)$ の $0,1$ の極を保持します。

## 3. Gammaの極と零点の分類

[Gamma関数の解析接続](../../../解析系/CA/CA11/index.md#thm-ca11-meromorphic-continuation)と[非零性](../../../解析系/CA/CA11/index.md#cor-ca11-gamma-zero-free)によれば、Gamma関数は零点を持たず $0,-1,-2,\ldots$ に単純極を持ちます。従って逆Gamma関数の零点はそこにあります。

原始非主文字の $L$ では、この逆Gamma因子によって生じる零点を、完成関数自身の零点と区別します。境界 $\sigma=1$ の非零性も必要です。

<a id="thm-rhp1-dirichlet-boundary"></a>

<!-- formal-statement-start -->
> **定理（Dirichlet L関数の直線上の非零性）**
>
> 法 $q\ge1$ の任意のDirichlet文字 $\chi$ について、$L(s,\chi)$ は $\operatorname{Re}s=1$ 上で非零である。ただし主文字の $s=1$ は極なので除く。
<!-- formal-statement-end -->

### 証明の見取り図

$t\ne0$ の零点を仮定し、Euler積から非負の余弦多項式を作ります。零点の四次以上の消失がζの三次の極を上回るため、積が $1$ 以上という不等式と矛盾します。

<!-- proof-start -->
### 証明

$t=0$、非主文字の場合は[ANT4の境界非零性](../../ANT/ANT4/index.md#thm-ant4-l-one-nonzero)を使います。主文字の場合は[主L関数の極](../../ANT/ANT3/index.md#thm-ant3-l-continuation)（法 $1$ はζ）なので対象外です。

ここでは再び $s=\sigma+it$ とし、$t\ne0$ を固定します。

$\sigma>1$ で [Dirichlet L関数のEuler積](../../ANT/ANT3/index.md#thm-ant3-l-euler)（法 $q\ge2$）および [ζのEuler積](../../../解析系/CA/CA12/index.md#thm-ca12-euler-product)（法 $1$ も含む）を使います。

$p$ は素数、$k$ は正整数です。

$|w|<1$ で $-\log(1-w)=\sum_{k\ge1}w^k/k$ の実部を取ると $-\log|1-w|$ となります。$w=\chi(p)p^{-\sigma-it}$ を代入すると

$$
\log|L(\sigma+it,\chi)|
=\sum_p\sum_{k\ge1}\frac{\operatorname{Re}(\chi(p)^k e^{-ikt\log p})}{kp^{k\sigma}}.
$$

絶対値の総和は $\sum_p p^{-\sigma}/(1-p^{-\sigma})$ 以下で有限です。$\chi^2,2t$ についても同じ式を、ζについては係数 $1$、虚部 $0$ の式を使います。$z=\chi(p)^k e^{-ikt\log p}$ とすれば、$p\nmid q$ では $|z|=1$ であり、

$$
3+4\operatorname{Re}z+\operatorname{Re}(z^2)
=2(1+\operatorname{Re}z)^2\ge0.
$$

$p\mid q$ では $z=0$ なので左辺は $3$ です。各項に $p^{-k\sigma}/k>0$ を掛けて総和を取ると、絶対収束から

$$
\log\bigl(\zeta(\sigma)^3|L(\sigma+it,\chi)|^4
|L(\sigma+2it,\chi^2)|\bigr)\ge0.
$$

$L$ は $\sigma>0$ で主文字の $s=1$ を除いて正則です（法 $q\ge2$ は [ANT3の解析接続](../../ANT/ANT3/index.md#thm-ant3-l-continuation)、法 $1$ は [ζの解析接続](../../../解析系/CA/CA12/index.md#thm-ca12-meromorphic-continuation)）。

もし $L(1+it,\chi)=0$ なら、その零点の位数 $m$ は $m\ge1$ で、$h=\sigma-1\downarrow0$ に対し $|L(1+h+it,\chi)|=O(h^m)$ です。

$\zeta(1+h)=O(h^{-1})$ であり、$1+2it\ne1$ だから $L(1+h+2it,\chi^2)=O(1)$ です。

従って対数の中の積は $O(h^{4m-3})\to0$ となります。一方で不等式により積は $1$ 以上です。矛盾から主張が従います。
<!-- proof-end -->

<a id="thm-rhp1-primitive-zero-classification"></a>

<!-- formal-statement-start -->
> **定理（原始非主文字の零点分類と反射）**
>
> $q>1$ の原始Dirichlet文字 $\chi$ の偶奇を $a$ とする。$L(s,\chi)$ の閉半平面 $\operatorname{Re}s\le0$ にある零点は $s=-a-2n$（$n=0,1,2,\ldots$）だけで、すべて単純である。$\operatorname{Re}s\ge1$ には零点がない。
>
> 開いた臨界帯の零点は完成関数の零点と位数込みで一致する。そこで $\rho$ が $L(s,\chi)$ の零点なら $1-\bar\rho$ も同じ文字の同じ位数の零点であり、$\bar\rho,1-\rho$ は共役文字の零点である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$\sigma>1$ では [Euler積の非零性](../../ANT/ANT3/index.md#thm-ant3-l-euler)、$\sigma=1$ では[直線上の非零性](#thm-rhp1-dirichlet-boundary)を使います。Gamma因子はこの範囲で有限かつ非零、導手の指数因子も非零なので $\Lambda(s,\chi)\ne0$ です。

$\sigma\le0$ では $\operatorname{Re}(1-s)\ge1$ です。共役文字も原始であり、[古典的関数等式](#thm-rhp1-primitive-reflection)により $\Lambda(s,\chi)=\varepsilon_\chi\Lambda(1-s,\bar\chi)\ne0$ となります。

$$
L(s,\chi)=
(q/\pi)^{-(s+a)/2}\Lambda(s,\chi)
\frac1{\Gamma((s+a)/2)}.
$$

この領域で最初の二因子は非零です。[逆Gammaの積表示](../../../解析系/CA/CA11/index.md#thm-ca11-reciprocal-product)から第三因子の零点は $(s+a)/2=-n$ に限られ、単純です。変数変換の導関数 $1/2$ が非零なので位数も保存されます。

$0<\sigma<1$ では $(s+a)/2$ の実部が正であるためGamma因子は有限かつ非零です。従って $L$ と $\Lambda$ の零点は位数込みで一致します。関数等式を $\rho$ に適用すると $\Lambda(1-\rho,\bar\chi)=0$ です。

一方、絶対収束域では係数を共役にすることで

$$
L(\bar s,\bar\chi)=\overline{L(s,\chi)}
$$

が成立します。[恒等定理](../../../解析系/CA/CA3/index.md#thm-ca3-isolated-zeros-identity)で全平面へ延長でき、局所Taylor展開の係数を共役にしても最初の非零係数の次数は変わりません。従って $1-\bar\rho$ は元の文字の零点です。反射 $s\mapsto1-s$ は導関数 $-1$ の可逆な変換なので、関数等式も位数を保存します。
<!-- proof-end -->

例えば $\chi_4$ は奇文字なので自明零点は $-1,-3,\ldots$ です。偶原始非主文字なら $0,-2,\ldots$ です。ζについては $s=0$ が完成関数の極であるため、その逆Gammaの零点は極と打ち消し合います。[ζの特殊値](../../../解析系/CA/CA12/index.md#cor-ca12-special-values)は $\zeta(0)=-1/2$ です。偶文字の自明零点の列を法 $1$ にそのまま適用してはいけません。

## 4. 非原始文字は臨界帯で何を変えるか

文字 $\chi$ が法 $f\mid q$ の原始文字 $\chi^\ast$ から誘導されるとします。原始文字まで到達できる理由は、誘導可能な法の正の約数の中から最小のものを選べば、それ以上小さい法へ誘導されないためです。法 $f=1$ も許します。

[誘導文字による有限Euler因子](../../ANT/ANT8/index.md#prop-ant8-induced-l-factor)を適用すると

$$
L(s,\chi)=L(s,\chi^\ast)
\prod_{\substack{p\mid q\\p\nmid f}}
(1-\chi^\ast(p)p^{-s}).
$$

余分な局所因子はそれぞれ全関数で、個数も有限です。従って、この式で原始L関数の有理型接続を非原始文字へ移せます。余分な局所因子の零点がどこにあるかを計算しましょう。

<a id="prop-rhp1-imprimitive-strip"></a>

<!-- formal-statement-start -->
> **命題（原始化による正の半平面の零点保存）**
>
> 法 $q$ の文字 $\chi$ が法 $f\mid q$ の原始文字 $\chi^\ast$ によって誘導されるとする。$\operatorname{Re}s>0$ では、$L(s,\chi)$ と $L(s,\chi^\ast)$ の零点および極は位数込みで一致する。追加の有限Euler因子の零点はすべて $\operatorname{Re}s=0$ にある。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$p\mid q$、$p\nmid f$ では $\chi^\ast(p)$ は単位円上にあります。$p^{-s}=e^{-s\log p}$ なので

$$
|\chi^\ast(p)p^{-s}|=p^{-\sigma}.
$$

$\sigma>0$ でこれは $1$ 未満ですから $1-\chi^\ast(p)p^{-s}\ne0$ です。法 $q=1$ では $f=1$ で追加因子が空積 $1$ となり、零点保存はそのまま成立します。これらの因子はすべて正則かつ非零なので、ある点 $s_0$ の局所表示 $(s-s_0)^m h(s)$（$h(s_0)\ne0$、$m<0$ なら極）に掛けても指数 $m$ を変えません。

具体的に $\chi^\ast(p)=e^{i\theta}$ とおけば因子が零になる条件は

$$
p^{-\sigma}=1,\qquad
\theta-t\log p=2\pi k\quad(k\in\mathbb Z).
$$

従って $\sigma=0$、$t=(\theta-2\pi k)/\log p$ です。逆にこの値を代入すれば因子は零になります。
<!-- proof-end -->

例として法 $4$ の奇文字を法 $12$ に誘導すると $p=3$ だけが追加の素因子です。$\chi_4(3)=-1$ なので

$$
L(s,\chi_{12})=(1+3^{-s})L(s,\chi_4).
$$

$1+3^{-s}$ は $s=(2k+1)\pi i/\log3$ で零になります。これらは臨界帯の外であり、GRHの反例ではありません。

## 5. 形式証明の五つの命題を読む

2026年11月25日付の短縮可読版の固定コミットにおける [Statements.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Statements.lean) と [Main.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean) を照合します。以下の表は宣言名と数学的な意味の対応です。法 $N$ の条件は自然数 $N$ が零でないこと、すなわち $N\ge1$ です。

| 最終宣言 | 対象・条件・結論 |
|---|---|
| riemannHypothesis | MathlibのRiemannHypothesis |
| riemannZeta_eq_zero_re | ζの零点で負の偶数と $1$ を除けば実部は $1/2$ |
| LFunction_ne_zero_of_half_lt_re | 全法・全文字、実部が $1/2$ より大きく、主文字の $s=1$ でなければ非零 |
| LFunction_eq_zero_re | 全法・全文字、開いた臨界帯の零点は実部 $1/2$ |
| LFunction_eq_zero_re_of_isPrimitive | 原始文字に限定した直前の命題 |

最後の宣言は全文字版を原始文字へ制限するだけです。一方、右半平面版から帯全体の主張を導くときには、零点反射が必要です。

<a id="prop-rhp1-grh-equivalence"></a>

<!-- formal-statement-start -->
> **命題（Dirichlet GRHの三つの定式化の同値性）**
>
> 次の三条件は同値である。
>
> 1. 全法 $q\ge1$ の原始文字について開いた臨界帯の零点は臨界線上にある。
> 2. 全法 $q\ge1$ の任意の文字について開いた臨界帯の零点は臨界線上にある。
> 3. 全法 $q\ge1$ の任意の文字について $\operatorname{Re}s>1/2$ で非零である。ただし主文字の $s=1$ は除く。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

(1)から(2)：任意の文字を原始文字から誘導し、[正の半平面の零点保存](#prop-rhp1-imprimitive-strip)を臨界帯に適用します。原始文字の零点だから仮定(1)により実部 $1/2$ です。(2)から(1)は対象を制限すれば従います。

(2)から(3)：$1/2<\sigma<1$ では仮定により零点がなく、$\sigma>1$ では [Dirichlet L関数のEuler積](../../ANT/ANT3/index.md#thm-ant3-l-euler)（法 $q\ge2$）または [ζのEuler積](../../../解析系/CA/CA12/index.md#thm-ca12-euler-product)（法 $1$）、$\sigma=1$ では[直線上の非零性](#thm-rhp1-dirichlet-boundary)を使います。

(3)から(1)：原始文字の臨界帯内の零点 $\rho$ を取ります。$\operatorname{Re}\rho>1/2$ は(3)に反します。

$\operatorname{Re}\rho<1/2$ なら[原始非主文字の零点反射](#thm-rhp1-primitive-zero-classification)（法 $1$ なら[ζの零点対称性](../../ANT/ANT7/index.md#thm-ant7-zero-symmetry)）により $1-\bar\rho$ は同じ文字の零点です。その実部は

$$
1/2<\operatorname{Re}(1-\bar\rho)=1-\operatorname{Re}\rho<1
$$

なので例外の極ではありません。これも(3)と矛盾します。残る可能性は $\operatorname{Re}\rho=1/2$ です。
<!-- proof-end -->

この証明は三つの命題の論理的な関係を示したものであり、そのいずれかを新たに無条件で証明したのではありません。固定版 Main.lean は右半平面版を New.grh に、帯全体の版を New.zeros_on_line New.grh に結び付けています。元の証明の機械検証報告は [Waterlooの独立検証](https://mrubinst.github.io/grh-lean-verification/) と [MITの独立検証](https://math.mit.edu/~drew/grh/) を参照してください。New.grh の内部の証明（主不等式を出発点とする論証）は後の講義で扱います。

## 6. Abel数体のDedekindゼータへの帰結

有限Galois拡大 $K/\mathbb Q$ がAbel拡大であるとは、そのGalois群 $G$ が可換であることです。[Dedekindゼータ関数](../../ANF/ANF8/index.md#def-anf8-dedekind-zeta)は非零整イデアルのノルムに関する級数で、$\sigma>1$ では[素イデアルごとのEuler積](../../ANF/ANF8/index.md#prop-anf8-euler-product)を持ちます。

有限Abel群の文字は $G$ から非零複素数の乗法群 $\mathbb C^\times$ への群準同型です。文字全体を $\widehat G$ と書きます。大域類体論により各文字を有理数体の有限位数指標へ引き戻すことができ、原始Dirichlet文字に対応します。この対応が分岐素数の因子にも整合することを確認します。

<a id="thm-rhp1-abelian-zeta"></a>

<!-- formal-statement-start -->
> **定理（Abel数体のゼータ分解とGRHからの帰結）**
>
> $K/\mathbb Q$ を有限Abel Galois拡大、$G$ をそのGalois群とする。各複素文字 $\psi:G\to\mathbb C^\times$ に対応する原始Dirichlet文字を $\chi_\psi$ とすると、次の有理型恒等式が成立する。

$$
\zeta_K(s)=\prod_{\psi\in\widehat G} L(s,\chi_\psi).
$$

> ここで自明文字に対応する因子はζである。全Dirichlet文字に対するGRHが成り立つなら、$\zeta_K$ の開いた臨界帯の全零点の実部は $1/2$ である。
<!-- formal-statement-end -->

### 証明の見取り図

各有理素数 $p$ の上にある素イデアルの数と剰余次数を、Galois群の部分群とFrobeniusの位数で表します。文字の値の積を取ると、剰余次数だけ離れた冪を持つ因子が復元されます。分岐素数では惰性群上で自明な文字だけが寄与する点が重要です。

<!-- proof-start -->
### 証明

[Kronecker–Weber定理](../../ANF/ANF22/index.md#thm-anf22-kronecker-weber-route)によって $K$ はある円分体に含まれます。[大域Artin相互法則](../../ANF/ANF20/index.md#thm-anf20-global-reciprocity)と[剰余類群への下降判定](../../ANF/ANF21/index.md#prop-anf21-descent-criterion)から、Artin写像はある法 $m$ の有限剰余類群を経由して $G$ へ全射します。

したがって各 $\psi$ をこの写像に合成して法 $m$ の文字を得ます。それを最小の法に降下させて $\chi_\psi$ とします。自明な $\psi$ だけが法 $1$ の文字に対応します（全射性を使用）。

同じ対応を [AFR10の有限位数指標](../../AFR/AFR10/index.md#def-afr10-hecke-character)の記法で見ると、大域Artin積と $\psi$ の合成はイデール上の指標です。その $p$ 成分を $\lambda_p$ と書きます。

連続な有限位数指標なので $\lambda_p$ は十分深い主単数群 $1+p^n\mathbb Z_p$ 上で自明です。

単数群 $\mathbb Z_p^\times$ 上で自明なら $n_p=0$、そうでなければ自明になる最小の $n\ge1$ を $n_p$ とすると、導手は

$$
N=\prod_p p^{n_p}
$$

です。

[中国剰余定理](../../NT/NT1/index.md#thm-nt1-crt-constructive)で各単数群の指標を法 $N$ の指標へまとめ、逆指標を取るとAFR10の原始Dirichlet文字への対応が得られます。

各 $p\mid N$ について、指数の最小性により法 $p^{n_p-1}$ では単位元と同じ剰余類なのに $\lambda_p$ の値が $1$ でない単数があります。

他の成分を単位元にすれば法 $N/p$ への下降は不可能なので原始性が従います。

$N=1$ なら法 $1$ の文字です。

この逆指標が先ほどのArtin写像による引き戻しと一致する理由は、正整数 $a$ が法 $m$ と互いに素なら、その素因数での算術的Frobeniusの積が剰余類 $a$ のArtin像となり、対角元 $a$ のArtin像が恒等元であるため単数側の指標値の逆数に等しいからです。

$p$ を任意の有理素数とし、その上の素イデアルを一つ選びます。分解群 $D$ はこの素イデアルを固定する $G$ の部分群、惰性群 $I$ は剰余体に恒等的に作用する $D$ の部分群です。以下、$n_p$ は導手指数、$f$ は選んだ素イデアルの剰余次数であり、前節の導手 $f$ とは別の記号です。

[ANF13の惰性群と剰余体のGalois群の対応](../../ANF/ANF13/index.md#thm-anf13-inertia-exact)により、$D/I$ は剰余体のGalois群です。算術的Frobenius $F$（剰余体の $p$ 乗写像）で生成されます。次のように記号を置きます。

$$
f=\operatorname{ord}(F),\qquad e=|I|,\qquad g=[G:D].
$$

Abel性により素イデアルの選択で部分群は変わりません。[分岐指数・剰余次数の次数公式](../../ANF/ANF4/index.md#thm-anf4-fundamental-identity)から $|G|=efg$ です。

[局所相互法則](../../ANF/ANF17/index.md#thm-anf17-local-reciprocity)を $K$ の選んだ完備化と $\mathbb Q_p$ に適用します。局所写像は $\mathbb Q_p^\times$ から $D$ への全射です。

非分岐部分への制限では単数が恒等元、$p$ が $F$ に写ります。従って単数の像は $I$ に含まれます。

逆に $h\in I$ を取ります。写像が全射なので、原像を $p^ku$（$u$ は単数）と書けます。剰余体への作用は $F^k=1$ なので $f\mid k$ です。

この写像の核はノルム群です。拡大体の一様化元 $\pi_K$ のノルムの $p$ 進付値は $f$ です（[局所ノルムの付値公式](../../ANF/ANF12/index.md#prop-anf12-norm-valuation)）。従って

$$
v_p\bigl(p^ku\,N(\pi_K)^{-k/f}\bigr)=k-(k/f)f=0.
$$

この元は単数で、ノルム因子は核に入るので像は依然として $h$ です。これで単数の像と惰性群の一致が分かります。

従って $\chi_\psi$ の $p$ 因子は、次の二通りです。

$$
\begin{cases}
1,&\psi|_I\ne1,\\
(1-\psi(F)p^{-s})^{-1},&\psi|_I=1.
\end{cases}
$$

前者では導手が $p$ で割れます。ここで後者の $\psi(F)$ は $D/I$ から $G/I$ に入れた $F$ の値を表します。

この値の一致を確認します。$p\nmid N$ なら $\lambda_p$ は単数上で自明です。

$p$ 成分だけを $p$ とするイデールを対角有理数 $p$ で割ると、$p$ 成分は $1$、導手に関係する各素数 $\ell$ の単数成分は $p^{-1}$ になります。

対角有理数上で指標は自明で、正の実成分も自明なので、AFR10の逆指標への対応から

$$
\lambda_p(p)=\chi_\psi(p).
$$

局所相互法則の算術的Frobenius規約では、$\psi|_I=1$ のとき左辺は $\psi(F)$ です。これで分岐素数を含めた局所因子が確定します。

$H=G/I$ は位数 $fg$ の有限Abel群で、$F$ は位数 $f$ です。$H$ の全複素文字による $F$ の評価は、$f$ 次の各単位根をちょうど $g$ 回ずつ取ります。

これを確かめるため $H$ を有限巡回群の直積に分解します。その文字は各巡回成分の生成元へ任意の対応する単位根を割り当てて得られます。

巡回成分の位数を $d_j$、生成元を $b_j$、$F$ の第 $j$ 成分を $b_j^{r_j}$ とします。

この成分の位数は $f_j=d_j/\gcd(d_j,r_j)$ です。

文字が $b_j$ に割り当てる値を $e^{2\pi i k_j/d_j}$ とすると、$b_j^{r_j}$ での値は $e^{2\pi i k_jr_j/d_j}$ となり、$f_j$ 次単位根群を尽くします。

各成分の評価値を独立に掛けると、位数 $f_j$ の単位根群が生成する群は位数 $\operatorname{lcm}_j f_j=f$ の単位根群です。従って評価の像は $f$ 次単位根群全体です。

文字の総数は $|H|=fg$ です。評価準同型の各繊維の大きさは

$$
|\widehat H|/f=fg/f=g
$$

となります。

変数 $X=p^{-s}$ を用い、$f$ 次単位根 $\omega$ について $\prod_{\omega^f=1}(1-\omega X)=1-X^f$ であることから

$$
\prod_{\psi|_I=1}(1-\psi(F)X)^{-1}
=(1-X^f)^{-g}.
$$

右辺は $p$ の上の $g$ 個の素イデアルがそれぞれノルム $p^f$ を持つときのDedekindゼータの局所因子です。分岐素数でもこの計算は成立し、$I$ が非自明ならその上で非自明な文字が積から消える仕組みです。

$\sigma>1$ の絶対収束域で全素数の因子を掛け、有限個の文字について積を交換すると分解式を得ます。右辺の有理型接続が左辺の接続を与え、一致は[恒等定理](../../../解析系/CA/CA3/index.md#thm-ca3-isolated-zeros-identity)により保たれます。

臨界帯では全因子が正則です（ζの極は $1$ にあり帯外、非主原始文字は[整関数](#thm-rhp1-primitive-reflection)）。従って積が零になるのは少なくとも一つの因子が零になる場合に限られます。GRHの仮定により、その実部は $1/2$ です。
<!-- proof-end -->

この導出は既習の局所・大域類体論を入力にしています。その一般存在・相互法則の証明まで本講で再証明するものではありません。例えば $K=\mathbb Q(i)$ では、[二次体の素数分解](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting)によって $p=2$ で分岐、$p\equiv1\pmod4$ で完全分裂、$p\equiv3\pmod4$ で惰性です。

| 素数 | ζの因子と $\chi_4$ の因子の積 |
|---|---|
| $2$ | $(1-2^{-s})^{-1}$ |
| $p\equiv1\pmod4$ | $(1-p^{-s})^{-2}$ |
| $p\equiv3\pmod4$ | $(1-p^{-2s})^{-1}$ |

従って $\zeta_{\mathbb Q(i)}(s)=\zeta(s)L(s,\chi_4)$ です。一般の非Abel数体ではGalois群の表現が一次元文字だけとは限りません。例えばGalois群 $S_3$ には二次元既約表現があり、一次元文字だけを掛ける上の仕組みで一般のゼータ分解は得られません。一般Hecke L関数や保型L関数についても、Dirichlet GRHの量化対象に入るとは限りません。ここは形式証明が直接扱う命題と、別の定理を使った帰結との境界です。

## 7. 演習

### Level A：対象・例外・因子を判定する

<a id="ex-rhp1-a1"></a>

#### A1. ζの点の分類

$s=-6,0,1,2,1/2+10i$ を、本講で導入した零点分類と特殊値だけを使って、自明零点、極、非零と確定する点、臨界線上だがこれらの結果だけでは零点か判定できない点に分類せよ。

- Level: A
- ID: RHP1-A1

<!-- solution-start -->
**詳細解答。** [ζの自明零点](../../../解析系/CA/CA12/index.md#cor-ca12-trivial-zeros)から $-6=-2\cdot3$ は自明零点です。[特殊値](../../../解析系/CA/CA12/index.md#cor-ca12-special-values)から $\zeta(0)=-1/2$ なので非零、[解析接続](../../../解析系/CA/CA12/index.md#thm-ca12-meromorphic-continuation)から $1$ は単純極です。$2$ では絶対収束級数が正項の和で $1$ より大きいので非零です。最後の点は実部が $1/2$ ですが、臨界線に属することだけから値が零であるとはいえません。
<!-- solution-end -->

<a id="ex-rhp1-a2"></a>

#### A2. 偶原始文字の自明零点

法 $5$ の文字 $\chi$ を非零平方剰余 $1,4$ で $1$、$2,3$ で $-1$、$5$ の倍数で零とする。原始性、偶奇、自明零点の先頭三つを求めよ。

- Level: A
- ID: RHP1-A2

<!-- solution-start -->
**詳細解答。** 法 $5$ の単数群で平方剰余の集合 $\{1,4\}$ は指数 $2$ の部分群です。商の二元を $1,-1$ に対応させているので乗法性が成立します。

法 $5$ の真の正の約数は $1$ のみで、$\chi(2)=-1$ だから法 $1$ から誘導されません。[原始文字の定義](../../ANT/ANT3/index.md#def-ant3-primitive)から原始です。

$\chi(-1)=\chi(4)=1$ なので $a=0$ です。[零点分類](#thm-rhp1-primitive-zero-classification)に $n=0,1,2$ を代入すると

$$
s=-2n=0,-2,-4
$$

となり、すべて単純零点です。
<!-- solution-end -->

<a id="ex-rhp1-a3"></a>

#### A3. Gauss和と反射定数

法 $3$ の非主文字 $\eta$（$1$ で $1$、$2$ で $-1$）について $\tau(\eta)$ と $\varepsilon_\eta$ を求めよ。

- Level: A
- ID: RHP1-A3

<!-- solution-start -->
**詳細解答。** 法 $3$ は素数で、文字は主文字ではないため原始です。$\eta(-1)=\eta(2)=-1$ から $a=1$ です。[Gauss和の定義](../../ANT/ANT3/index.md#def-ant3-gauss-sum)に代入します。

$$
\tau(\eta)=e^{2\pi i/3}-e^{4\pi i/3}
=(-1/2+i\sqrt3/2)-(-1/2-i\sqrt3/2)=i\sqrt3.
$$

[古典的関数等式](#thm-rhp1-primitive-reflection)の定数は $\varepsilon_\eta=(-i)i\sqrt3/\sqrt3=1$ です。従って完成関数は $\Lambda(s,\eta)=\Lambda(1-s,\eta)$ を満たします。
<!-- solution-end -->

<a id="ex-rhp1-a4"></a>

#### A4. 誘導文字の有限因子

法 $1$ の文字から法 $6$ に誘導した主文字 $\chi$ の $L(s,\chi)$ と $s=1$ での留数を求めよ。

- Level: A
- ID: RHP1-A4

<!-- solution-start -->
**詳細解答。** 法 $6$ の素因子は $2,3$ で、導手 $1$ の文字はどちらにも値 $1$ を取ります。[誘導文字による有限Euler因子](../../ANT/ANT8/index.md#prop-ant8-induced-l-factor)により

$$
L(s,\chi)=(1-2^{-s})(1-3^{-s})\zeta(s).
$$

$s=1$ で因子の積は $(1-1/2)(1-1/3)=1/3$ で非零です。[ζの解析接続](../../../解析系/CA/CA12/index.md#thm-ca12-meromorphic-continuation)により $\lim_{s\to1}(s-1)\zeta(s)=1$ なので、積の留数は $1/3$ です。極は消えません。
<!-- solution-end -->

### Level B：証明を再現する

<a id="ex-rhp1-b1"></a>

#### B1. 複素文字の反射

法 $5$ の原始文字 $\chi$ が $\chi(2)=i$ を満たすとする。$\rho=2/7+3i$ がその零点だと仮定し、元の文字と共役文字に属する反射点を列挙せよ。右半平面版GRHとの関係も述べよ。

- Level: B
- ID: RHP1-B1

<!-- solution-start -->
**詳細解答。** $2$ は法 $5$ の単数群の生成元です。

$$
2^2=4\equiv-1\pmod5,\qquad \chi(-1)=i^2=-1.
$$

真の約数は $1$ だけで非主文字なので原始です。

$\rho$ は開いた臨界帯にあります。[零点分類と反射](#thm-rhp1-primitive-zero-classification)により、共役文字の零点は

$$
\bar\rho=2/7-3i,\qquad 1-\rho=5/7-3i
$$

です。後者を共役にすると元の文字の零点が得られます。

$$
1-\bar\rho=5/7+3i.
$$

この実部は $1/2$ より大きいので、仮定した零点が実在すれば右半平面版GRHに反します。$1-\rho$ が元の文字の零点であるとはこの論証だけではいえません。
<!-- solution-end -->

<a id="ex-rhp1-b2"></a>

#### B2. 追加因子の零点の全解

原始法 $4$ の奇文字 $\chi_4$ を法 $20$ に誘導した文字 $\chi$ を考える。有限Euler因子の零点をすべて求め、臨界帯の零点の位数が変わらない理由を示せ。

- Level: B
- ID: RHP1-B2

<!-- solution-start -->
**詳細解答。** $20$ を割り $4$ を割らない素数は $5$ のみです。$\chi_4(5)=\chi_4(1)=1$ なので[有限Euler因子](../../ANT/ANT8/index.md#prop-ant8-induced-l-factor)は $1-5^{-s}$ です。

$5^{-s}=1$ の絶対値と偏角を比較すると

$$
5^{-\sigma}=1,\qquad -t\log5=2\pi k
$$

となります。従って $\sigma=0$ で、全解は

$$
s=2\pi ik/\log5,\qquad k\in\mathbb Z
$$

です（整数の符号を取り替えても同じ集合）。複素変数 $s$ に関する導関数は、$5^{-s}=\exp(-s\log5)$ を連鎖律で微分すると $(\log5)5^{-s}$ です。各零点で $\log5\ne0$ なので因子の各零点は単純です。

臨界帯の点では因子は正則かつ非零です。原始L関数の局所表示を

$$
L(s,\chi_4)=(s-\rho)^m h(s),\qquad h(\rho)\ne0
$$

と書くと、積でも $h(\rho)(1-5^{-\rho})\ne0$ なので位数は $m$ のままです。
<!-- solution-end -->

<a id="ex-rhp1-b3"></a>

#### B3. Mellin積分の反転指数

$a=1$ とする。$\theta_\chi(t)=\varepsilon t^{-3/2}\theta_{\bar\chi}(1/t)$ を仮定し、$\int_0^1\theta_\chi(t)t^{(s+1)/2}\,dt/t$ を区間 $[1,\infty)$ の積分で表せ。$s=2$ の場合の冪も確認せよ。

- Level: B
- ID: RHP1-B3

<!-- solution-start -->
**詳細解答。** [古典的関数等式の導出](#thm-rhp1-primitive-reflection)で使った変換式を代入し、冪を合わせると $-3/2+(s+1)/2=(s-2)/2$ です。

$u=1/t$ では $t=1/u$、$dt/du=-u^{-2}$（$u>0$）です。[置換積分](../../../基礎科目/RA/RA4/index.md#thm-ra4-substitution)で $dt/t=-du/u$ となり、積分端点は $\infty$ から $1$ へ逆転します。よって

$$
\int_0^1\theta_\chi(t)t^{(s+1)/2}\frac{dt}{t}
=\varepsilon\int_1^\infty
\theta_{\bar\chi}(u)u^{(2-s)/2}\frac{du}{u}.
$$

$(2-s)/2=((1-s)+1)/2$ で、共役文字の完成関数の引数 $1-s$ に対応します。$s=2$ なら冪指数は零で、$u^0=1$ です。両端の積分はGaussianの指数減衰から収束するため、この置換は正当です。
<!-- solution-end -->

<a id="ex-rhp1-b4"></a>

#### B4. 直線上の零点排除の指数

$t\ne0$、$L(1+it,\chi)$ が二重零点と仮定する。第3節の非負多項式を使う積の $h=\sigma-1\downarrow0$ での上界を求め、矛盾を示せ。

- Level: B
- ID: RHP1-B4

<!-- solution-start -->
**詳細解答。** [直線上の非零性の証明](#thm-rhp1-dirichlet-boundary)で、$|L(1+h+it,\chi)|=O(h^2)$、ζは単純極だから $\zeta(1+h)^3=O(h^{-3})$、$1+2it\ne1$ だから $|L(1+h+2it,\chi^2)|=O(1)$ です。

四乗の寄与は $O(h^8)$ なので積全体は $O(h^5)\to0$ です。

他方 $3+4\operatorname{Re}z+\operatorname{Re}(z^2)\ge0$ によって積は $1$ 以上です。これが矛盾です。$t=0$ の主文字の極を同じように扱うことはできません。
<!-- solution-end -->

### Level C：複数の結果を接続する

<a id="ex-rhp1-c1"></a>

#### C1. 二次体のゼータと片側非零性

全Dirichlet文字について右半平面版GRHが成立すると仮定する。$K=\mathbb Q(i)$ とし、素数 $2$、$p\equiv1\pmod4$、$p\equiv3\pmod4$ の各局所因子を計算して $\zeta_K$ の分解を示せ。次に臨界帯の左半分と右半分の零点を排除せよ。一般の非Abel数体へこの証明をそのまま移せるか説明せよ。

- Level: C
- ID: RHP1-C1

<!-- solution-start -->
**詳細解答。** $K$ の判別式は $-4$ です。[二次体の分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting)により次の三つの場合があります。

- $2$ は分岐し、上にノルム $2$ の素イデアルが一つあります。
- $p\equiv1\pmod4$ は完全分裂し、ノルム $p$ の素イデアルが二つあります。
- $p\equiv3\pmod4$ は惰性で、ノルム $p^2$ の素イデアルが一つあります。

従って [DedekindのEuler積](../../ANF/ANF8/index.md#prop-anf8-euler-product)の各因子は順に

$$
(1-2^{-s})^{-1},\quad
(1-p^{-s})^{-2},\quad (1-p^{-2s})^{-1}.
$$

法 $4$ の奇文字は $2$ で零、奇素数では剰余類に応じて $1,-1$ です。[DirichletのEuler積](../../ANT/ANT3/index.md#thm-ant3-l-euler)と[ζのEuler積](../../../解析系/CA/CA12/index.md#thm-ca12-euler-product)を掛けると、分岐点の因子はζだけ、完全分裂では同じ因子の二乗、惰性では

$$
(1-p^{-s})^{-1}(1+p^{-s})^{-1}
=(1-p^{-2s})^{-1}
$$

となり一致します。絶対収束域から有理型接続して $\zeta_K(s)=\zeta(s)L(s,\chi_4)$ を得ます。

臨界帯ではどちらも正則です。$\beta>1/2$ の零点があれば少なくとも一方の因子が零になりますが、法 $1$ と法 $4$ に右半平面版の仮定を適用すると矛盾します。$\beta<1/2$ なら、零となった因子について [ζの反射](../../ANT/ANT7/index.md#thm-ant7-zero-symmetry) または [原始L関数の反射](#thm-rhp1-primitive-zero-classification)を使うと、同じ因子が実部 $1-\beta>1/2$ の点でも零となり矛盾します。従って $\beta=1/2$ しか残りません。

非Abelの場合にはGalois群の高次元表現が必要になることがあり、[Abel数体の分解](#thm-rhp1-abelian-zeta)のように一次元Dirichlet文字の積だけで表すことは一般にはできません。右半平面版GRHの仮定の対象もDirichlet文字に限定されているため、この証明を無条件に移すことはできません。
<!-- solution-end -->

## 8. 次の講へ

ここまでに、原始化と関数等式によって右半平面の非零性を臨界帯全体の零点主張へ変換できました。次は [文字付きvon Mangoldt級数](../../ANT/ANT8/index.md#prop-ant8-character-log-derivative) を出発点に、対数微分の極と留数を重み付き素数冪和へ移します。

### 文献と形式宣言の対応

| 本講の結果 | 参照と確認した範囲 |
|---|---|
| 原始文字の関数等式・自明零点 | Ye Yuの自然言語版 Part 1 §1、ANT3のGauss変換とCA11の逆Gamma積から本講で導出。Gamma因子そのものの零点とは区別した |
| 原始化・帯の零点保存 | ANT8の有限Euler因子、絶対値による本講の計算 |
| RHおよびDirichlet GRHの量化 | 固定版 Statements.lean と Main.lean の最終宣言。命題と例外を照合した |
| Abel数体の帰結 | 局所・大域類体論を既習入力としてEuler因子を比較した。非Abel数体への一般化は含まない |

- H. Davenport, Multiplicative Number Theory（Dirichlet L関数・関数等式）。
- J. S. Milne, [Class Field Theory](https://www.jmilne.org/math/CourseNotes/cft.html)（局所・大域相互法則）。
- [Yuの固定版資料](https://github.com/sdyy1990/riemann-hypothesis/tree/5edf43ce39c068fec64e0cc122e9cbdcec343b24)。
- [Sernau可読版の固定版](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)。
