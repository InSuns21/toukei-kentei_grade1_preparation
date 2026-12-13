# PCP1 共役熱方程式・測度の保存・後退時間

## 1. 計量の変化と熱の総量

Hamiltonの講義では、計量の発展から曲率や特異点を調べました。Perelmanの方法では、さらに空間に重みを与え、曲率が大きい領域もその重みを通して測ります。固定計量の熱方程式では熱の総量が保存されましたが、計量そのものが縮むと、一定の密度であっても総量は減ります。ここでは、計量が動いても総量を保存する密度の方程式を求めます。

$M$ は滑らかな閉多様体（コンパクトで境界がない多様体）とし、[多様体の向き](../../GEO/GEO8/index.md#def-geo8-oriented-atlas) を一つ定めます。次元は $n\ge2$ とします。

固定した点で時間微分し、$g(t)$ を時間区間 $[0,T]$ 上の滑らかな [非正規化 Ricci フロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) とします。$T>0$ は計量が滑らかで正定値な終端時刻です。端点の微分は片側で考えます。

各時刻の [Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) をそれぞれ $\operatorname{Ric}$ と $R$ と書きます。$R$ は RFL1・RFL2 の $S$ と同じ量です。

各時刻の [Riemann 体積形式](../../GEO/GEO12/index.md#def-geo12-volume) を積分に用いる体積要素を $dV_t$ とします。

向きと整合する固定局所座標 $(x^1,\ldots,x^n)$ を取り、$\partial_i=\partial/\partial x^i$ と書きます。計量成分とその逆行列は

$$
g_{ij}=g(t)(\partial_i,\partial_j),\qquad
G=(g_{ij}),\qquad G^{-1}=(g^{ij})
$$

です。上下に重複する添字は $1$ から $n$ まで和を取ります。

[体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) により局所体積密度は $\sqrt{\det G}$ です。

時間微分 $\partial_t=\partial/\partial t$ は空間座標を固定した偏微分です。時間だけの関数 $b(t)$ の $b'$ は $db/dt$ を表します。積分後の量も時間だけの関数なので $d/dt$ で微分します。

[Ricci フローにおける変分公式](../../RFL/RFL2/index.md#cor-rfl2-flow-variations) により

$$
\partial_t dV_t=-R\,dV_t.
$$

ここで体積要素を時間微分するとは、時間に依存しない座標でその密度を微分することです。

$\Delta_t$ は [Laplace–Beltrami作用素](../../GEO/GEO12/index.md#def-geo12-div-laplacian) で、Euclid 空間では $\sum_i\partial_i^2$ となる符号を採用します。

$\nabla_t$ は現在の計量による [Riemannian 勾配](../../GEO/GEO12/index.md#def-geo12-gradient)、$|\cdot|_t$ はそのノルムです。

例えば関数 $v$ の勾配は [勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate) により

$$
\nabla_t v=g^{ij}\partial_jv\,\partial_i
$$

です。共変ベクトル $\xi=\xi_i dx^i$ の長さは逆計量で測り、二乗は $g^{ij}\xi_i\xi_j$ です。

固定計量の熱方程式 $\partial_t v=\Delta_t v$ を、動く計量にそのまま適用したとします。体積要素の変分と積の微分から

$$
\frac{d}{dt}\int_M v\,dV_t
=\int_M(\Delta_t v-Rv)\,dV_t.
$$

[Greenの第一公式](../../GA/GA1/index.md#thm-ga1-green-first) に試験関数 $1$ を入れると、境界がないので $\int_M\Delta_t v\,dV_t=0$。

したがって総量の変化は $-\int_M Rv\,dV_t$ です。

例えば正曲率の縮小球面では $v=1$ は熱方程式を満たしても総量は減ります。

## 2. 後退時間と共役熱方程式

終端時刻の密度を先に指定し、過去へ向かって広がるようにしたいとします。終端時刻からの距離を表す後退時間を $\tau=T-t$ と呼びます。

$t$ が増えると $\tau$ は減ります。密度を表す滑らかな実数値関数を $u(x,t)$ とし、時間の表示を変えた関数 $U(x,\tau)=u(x,T-\tau)$ では、空間の点 $x$ を固定して連鎖律を使うと

$$
\partial_\tau U(x,\tau)
=\partial_tu(x,T-\tau)\frac{d(T-\tau)}{d\tau}
=-\partial_tu(x,T-\tau).
$$

この対応を $\partial_\tau=-\partial_t$ と略記します。

例えば $T=3$ なら $t=2$ で $\tau=1$、$t=1$ で $\tau=2$ となります。時間区間そのものを逆にしただけで、空間の点は動かしません。

この密度 $u$ を未知関数とし、$u\,dV_t$ を重み付きの体積要素と考えます。$u$ が非負ならこの要素で領域を積分して非負の測度を得ます。

総量の変化を Laplace–Beltrami作用素の積分だけにしたいので、時間微分に $Ru$ を加え、さらに後退時間で熱拡散となるよう空間二階微分に負号を付けます。

<a id="def-pcp1-conjugate-heat"></a>

<!-- formal-statement-start -->
> **定義（共役熱方程式）**
>
> 向きを定めた滑らかな境界なしの $n$ 次元多様体 $M$（$n\ge2$）上に滑らかな非正規化 Ricci フロー $g(t)$ が時間区間 $[0,T]$（$T>0$）に与えられているとする。スカラー曲率を $R$、Laplace–Beltrami作用素を $\Delta_t=\operatorname{div}_{g(t)}\nabla_{g(t)}$ とする。滑らかな実数値関数 $u$ に対する方程式

$$
\partial_t u=-\Delta_t u+Ru
$$

> を共役熱方程式という。閉多様体という仮定はこの点ごとの方程式の定義には不要である。後退時間 $\tau=T-t$ において、$U(x,\tau)=u(x,T-\tau)$ と置くと

$$
\partial_\tau U=\Delta_{T-\tau}U-R(x,T-\tau)U
$$

> となる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp1-conjugate-heat -->
**定義の確認**：$n\ge2$ とし、各座標を $2\pi$ 周期で同一視した平坦トーラス $M=(\mathbb R/2\pi\mathbb Z)^n$ に標準向きと標準計量を入れ、時間によらず固定します。局所座標の移り変わりは平行移動なので滑らかで向きを保ち、基本領域の閉立方体の像としてコンパクトで、各点は開 Euclid 座標近傍を持つので境界がありません。

局所座標基底で $g(\partial_i,\partial_j)=\delta_{ij}$（同じ添字なら1、異なれば0）です。従って $G=I_n$、$G^{-1}=I_n$、$\sqrt{\det G}=1$ です。任意の非零ベクトル $v=v^i\partial_i$ に対して $g(v,v)=\sum_i(v^i)^2>0$ なので正定値です。

[Levi-Civita 接続の Christoffel 係数の公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) により、計量成分の空間微分がすべて零であることから接続係数も零になります。[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) では係数の微分と積がすべて零になり、Ricci 曲率とスカラー曲率も零です。

[Ricci フローの定義](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) において $\partial_t g=0=-2\operatorname{Ric}$ です。

[Laplace–Beltrami作用素の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate) に計量成分と体積密度1を入れると

$$
\Delta_t u
=\frac{1}{\sqrt{\det G}}\partial_i\bigl(\sqrt{\det G}\,g^{ij}\partial_j u\bigr)
=\sum_{i=1}^n\partial_i^2u.
$$

$c=(2\pi)^{-n}$ とし、$0<a<1$ に対して

$$
u(x,t)=c(1+a e^{-(T-t)}\cos x^1)
$$

と置きます。周期的で滑らかであり、$u\ge c(1-a)>0$ です。$\partial_t u=cae^{-(T-t)}\cos x^1$ であり、$\Delta_t u=-cae^{-(T-t)}\cos x^1$ なので $\partial_t u=-\Delta_t u+Ru$ を全点で満たします。後退時間では $U=c(1+ae^{-\tau}\cos x^1)$ となり、$\partial_\tau U=-cae^{-\tau}\cos x^1=\Delta_{T-\tau}U$ です。終端時刻から離れるほど振幅が減ることを、方程式の両辺で確認できました。
<!-- definition-example-end -->

一方で $t$ を増やす向きに初期値を指定すると、平坦空間では周波数 $k$ の振幅が $e^{k^2t}$ 倍に増えます。このため普通の熱方程式と同じ向きで初期値問題を考えるのではなく、終端値 $u(\cdot,T)$ を指定します。

後退時間の方程式は、空間座標で [Laplace–Beltrami作用素の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate) を展開すると最高階項が $g^{ij}(T-\tau)\partial_i\partial_j U$ で、残りは滑らかな係数の一階項と零階項です。

固定背景計量 $g(T)$ と比較します。共変ベクトル（接空間上の線形汎関数）を $\xi=\xi_i dx^i$ とし、$|\xi|_{g(T)}$ は第1節の逆計量による長さです。

単位長さの共変ベクトル全体の束と時間区間 $[0,T]$ の積はコンパクトです。実際、コンパクトな底空間 $M$ を局所正規直交枠を持つ有限個の座標近傍で覆い、それぞれの中のコンパクトな部分集合で覆い直せば、単位球面束はそれらとコンパクトな単位球面との積の有限和で覆われます。

その上で $g^{ij}(T-\tau)\xi_i\xi_j$ は連続かつ正なので最小値 $c>0$ を持ちます。

任意の非零共変ベクトルを単位長さに規格化して、一様な評価

$$
g^{ij}(T-\tau)\xi_i\xi_j\ge c|\xi|_{g(T)}^2
$$

を得ます。従って [準線形放物系の短時間存在入力](../../RFL/RFL6/index.md#thm-rfl6-parabolic-input) を階数1の自明な実ベクトル束、初期切断 $U(\cdot,0)=u(\cdot,T)$ に適用できます。任意の滑らかな終端値から少なくとも短い後退時間に滑らかな解が一意に存在します。以下の恒等式は、解が滑らかに存在する時間区間で成立します。

## 3. 測度の総量と時間依存の試験関数

共役という名称は、熱方程式を満たす関数と共役熱方程式を満たす密度を掛けて積分すると、計量が動いてもその値が変わらないことに由来します。より一般に任意の滑らかな関数を密度で重み付けして、その変化率を計算します。

<a id="thm-pcp1-duality"></a>

<!-- formal-statement-start -->
> **定理（共役熱方程式の積分恒等式と質量保存）**
>
> 向きを定めた滑らかな閉 $n$ 次元多様体 $M$（$n\ge2$）上の滑らかな非正規化 Ricci フロー $g(t)$ に沿って、$u$ を滑らかな共役熱方程式の解、$\phi$ を滑らかな実数値関数とする。各時刻の体積要素を $dV_t$、Laplace–Beltrami作用素を $\Delta_t$ とすると

$$
\frac{d}{dt}\int_M\phi u\,dV_t
=\int_M(\partial_t\phi-\Delta_t\phi)u\,dV_t.
$$

> 特に $\int_M u\,dV_t$ は時間によらない。また $\partial_t\phi=\Delta_t\phi$ なら $\int_M\phi u\,dV_t$ も時間によらない。
<!-- formal-statement-end -->

核心は、体積要素の微分による $-R\phi u$ と密度の方程式による $+R\phi u$ が相殺され、残った空間微分を境界項なしで試験関数へ移せることです。

<!-- proof-start -->
### 証明

コンパクトな $M$ を有限個の固定座標近傍で覆い、時間に依存しない滑らかな1の分割を用いて積分を有限個の座標積分に分けます。局所台とコンパクト時間区間上では被積分関数および時間導関数が連続かつ有界なので、積分の下で微分できます。

積の微分と [Ricci フローにおける変分公式](../../RFL/RFL2/index.md#cor-rfl2-flow-variations) を用いると

$$
\frac{d}{dt}\int_M\phi u\,dV_t
=\int_M\bigl((\partial_t\phi)u+\phi\partial_tu-R\phi u\bigr)\,dV_t.
$$

ここで [共役熱方程式](#def-pcp1-conjugate-heat) の $\partial_tu=-\Delta_tu+Ru$ を代入すると

$$
=\int_M\bigl((\partial_t\phi)u-\phi\Delta_tu\bigr)\,dV_t.
$$

各固定時刻の $(M,g(t))$ に [Greenの第二公式](../../GA/GA1/index.md#thm-ga1-green-second) を適用します。$M$ には向きが定まり、コンパクトで境界がなく、$u,\phi$ は滑らかですから

$$
\int_M\phi\Delta_tu\,dV_t
=\int_M u\Delta_t\phi\,dV_t.
$$

これを代入して主張の積分恒等式を得ます。$\phi=1$ では $\partial_t1=\Delta_t1=0$ なので総量の導関数は零です。時間区間は連結だから総量は一定です。熱方程式を満たす $\phi$ の場合も同じ理由で導関数は零になります。
<!-- proof-end -->

[共役熱方程式](#def-pcp1-conjugate-heat) と体積変分を積の微分に入れると、点ごとの重み付き体積要素は

$$
\partial_t(u\,dV_t)=-\Delta_tu\,dV_t
$$

を満たします。右辺は一般に零ではありません。保存するのは全体の総量であって、各領域の測度が固定されるわけではないことに注意しましょう。

### 3.1 丸い球面で曲率項を照合する

単位 $n$ 次元球面の標準計量を $g_{\rm unit}$、その全体積を $\omega_n$ とします。

初期半径 $a>0$ からの [Einstein 計量からの定数倍解](../../RFL/RFL1/index.md#prop-rfl1-einstein-flow) は

$$
g(t)=b(t)g_{\rm unit},\qquad
b(t)=a^2-2(n-1)t.
$$

$0\le t\le T<a^2/(2(n-1))$ とします。単位球面の断面曲率は1です。[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により計量 $b(t)g_{\rm unit}$ の断面曲率は $1/b(t)$ です。

[定断面曲率空間の縮約公式](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) でこれを全方向について縮約すると $R=n(n-1)/b(t)$ です。

[体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) を使います。局所計量行列は $G(t)=b(t)G_{\rm unit}$ で、各列から $b(t)$ をくくると $\det G(t)=b(t)^n\det G_{\rm unit}$ です。$b(t)>0$ なので平方根を取ると体積要素は $b^{n/2}$ 倍、全体積は

$$
V(t)=\omega_n b(t)^{n/2}.
$$

空間的に一様な密度 $u=1/V(t)$ なら $\Delta_tu=0$ です。$b'=-2(n-1)$ なので

$$
\partial_tu=-\frac n2\omega_n^{-1}b^{-n/2-1}b'
=\frac{n(n-1)}{b}u=Ru.
$$

よって共役熱方程式を満たし、$\int_Mu\,dV_t=uV=1$。球面が縮むほど密度が増加し、総量1を保ちます。

### 3.2 境界があるときの違い

例えば固定計量の区間 $[0,1]$ 上では $u(x,t)=e^{\pi^2t}\sin(\pi x)$ が $\partial_tu=-u_{xx}$ と零境界値を満たします。ここで $u_{xx}=\partial_x^2u$ は時刻を固定した二階空間微分です。総量は $2e^{\pi^2t}/\pi$ で一定ではありません。実際

$$
-\int_0^1u_{xx}\,dx
=-[u_x]_0^1=2\pi e^{\pi^2t}.
$$

閉多様体では消えた境界からの流出入項が残っています。非コンパクト多様体でも無限遠での積分可能性と境界項の消失を別に確認する必要があります。

## 4. 正値解と対数表示

対数を取るには密度の正値性が必要です。終端値が正であれば、後退時間で解が存在する限り正値性は保たれます。曲率項による密度の減少を指数関数で補償すると、この事実を直接確かめられます。

<a id="prop-pcp1-positivity"></a>

<!-- formal-statement-start -->
> **命題（共役熱方程式の正値性の保存）**
>
> 向きを定めた滑らかな閉 $n$ 次元多様体 $M$（$n\ge2$）上に滑らかな非正規化 Ricci フロー $g(t)$ と共役熱方程式の滑らかな解 $u$ が $[a,T]$（$a<T$）で与えられているとする。$u(\cdot,T)\ge m>0$、またスカラー曲率 $R(x,t)\le C$ が全点・全時刻で成り立つとする。このとき

$$
u(x,t)\ge m e^{-C(T-t)}>0
$$

> がすべての点と時刻で成り立つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$\tau=T-t$、$U(x,\tau)=u(x,T-\tau)$ とし、$w(x,\tau)=e^{C\tau}U(x,\tau)$ と置きます。[共役熱方程式](#def-pcp1-conjugate-heat) の後退時間表示を用いると

$$
\begin{aligned}
\partial_\tau w
&=Cw+e^{C\tau}(\Delta_{T-\tau}U-RU)\\
&=\Delta_{T-\tau}w+(C-R)w.
\end{aligned}
$$

$w(\cdot,0)\ge m$ です。$L=T-a$ とし、$0<\varepsilon<m/(1+L)$ を取ります。比較関数 $b(\tau)=m-\varepsilon(1+\tau)>0$ を考えると、初期時刻では $w>b$ です。

もし初めて $w-b$ が零となる時刻 $\tau_*>0$ があるなら、コンパクト性からそこで最小値0を取る点 $x_*$ が存在します。

固定した $x_*$ でそれ以前は $w-b>0$ だったため $\partial_\tau(w-b)(x_*,\tau_*)\le0$ です。

一方、時刻 $\tau_*$ を固定すると $w-b$ は $x_*$ で最小です。$b$ は空間によらないので $\partial_i w(x_*,\tau_*)=0$ です。任意の座標方向 $v=(v^1,\ldots,v^n)$ に沿って局所座標で直線を取り、その上の一変数関数の二階導関数を計算すると

$$
v^iv^j\partial_i\partial_jw(x_*,\tau_*)\ge0.
$$

従って二階微分行列 $H=(\partial_i\partial_jw)$ は半正定値（任意の $v$ で $v^{\mathsf T}Hv\ge0$）です。[Laplace–Beltrami作用素の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate) の積の微分で生じる一階微分項は最小点で零です。この点で計量が単位行列になるよう座標を可逆な線形変換で選べば、逆計量も単位行列となり、各座標方向の二階微分が非負なので

$$
\Delta_{T-\tau_*}w(x_*,\tau_*)
=g^{ij}\partial_i\partial_jw(x_*,\tau_*)
=\sum_i\partial_i^2w(x_*,\tau_*)\ge0.
$$

よって

$$
\partial_\tau(w-b)
=\Delta_{T-\tau_*}w+(C-R)b+\varepsilon
\ge\varepsilon>0.
$$

これは時間微分の不等式と矛盾します。従って全区間で $w>b$ です。$\varepsilon\downarrow0$ とすると $w\ge m$ となり、$e^{-C\tau}$ を掛けて結論を得ます。
<!-- proof-end -->

平坦トーラスの第2節の例では $C=0$、終端値の最小値は $c(1-a)$ です。後退時間の最小値は $c(1-ae^{-\tau})\ge c(1-a)$ となり、下界と一致する方向に変化します。

### 4.1 対数密度

次に、$u>0$ の場合にその対数を取ります。熱が距離 $\sqrt{\tau}$ 程度に広がる平坦な場合、各座標の幅が $\sqrt{\tau}$ 倍になれば密度の高さは $\tau^{-n/2}$ 倍になります。

この因子を先に取り除き、残りを指数関数で表すと、後のエントロピーの計算を整理しやすくなります。

<a id="def-pcp1-log-density"></a>

<!-- formal-statement-start -->
> **定義（Perelmanの対数密度）**
>
> $n$ 次元多様体 $M$ 上の滑らかな非正規化 Ricci フロー $g(t)$ に沿って、$T$ を固定した終端時刻、$\tau=T-t>0$、$dV_t$ を体積要素とし、$u$ を滑らかな正値関数とする。実数値関数 $f$ を

$$
u=(4\pi\tau)^{-n/2}e^{-f},
\qquad
f=-\log u-\frac n2\log(4\pi\tau)
$$

> により定める。$u$ が総量1に規格化される条件は

$$
\int_M(4\pi\tau)^{-n/2}e^{-f}\,dV_t=1
$$

> である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp1-log-density -->
**定義の確認**：第3節の球面で $u=1/V(t)>0$、$t<T$ とします。$f=\log V(t)-(n/2)\log(4\pi\tau)$ は滑らかで、指数を取ると

$$
(4\pi\tau)^{-n/2}e^{-f}
=(4\pi\tau)^{-n/2}V(t)^{-1}(4\pi\tau)^{n/2}
=V(t)^{-1}.
$$

この関数を $dV_t$ で積分すると $V(t)^{-1}V(t)=1$ です。$\tau>0$ と $V(t)>0$ により実対数が存在し、規格化条件まで満たします。$f$ 自体は正である必要はありません。
<!-- definition-example-end -->

$u$ が零または負なら実対数を取れないので、積分恒等式の仮定と対数密度の仮定を区別します。正値の終端値を与えれば、[正値性の保存](#prop-pcp1-positivity) により、閉多様体上で滑らかな解が存在する区間では正値性が保たれます。

<a id="thm-pcp1-log-evolution"></a>

<!-- formal-statement-start -->
> **定理（Perelmanの対数密度の発展式）**
>
> 向きを定めた滑らかな境界なしの $n$ 次元多様体 $M$（$n\ge2$）上の滑らかな非正規化 Ricci フロー $g(t)$ に沿って、$R$ をスカラー曲率、$\Delta_t$ を Laplace–Beltrami作用素、$T$ を固定した終端時刻、$\tau=T-t>0$ とする。$\nabla_t$ と $|\cdot|_t$ は各時刻の勾配とノルムとする。滑らかな正値関数 $u=(4\pi\tau)^{-n/2}e^{-f}$ が共役熱方程式を満たすための必要十分条件は

$$
\partial_t f=-\Delta_t f+|\nabla_t f|_t^2-R+\frac n{2\tau}
$$

> である。後退時間の関数 $\widetilde f(x,\tau)=f(x,T-\tau)$ では

$$
\partial_\tau\widetilde f
=\Delta_{T-\tau}\widetilde f-|\nabla_{T-\tau}\widetilde f|_{T-\tau}^2
+R(x,T-\tau)-\frac n{2\tau}.
$$
<!-- formal-statement-end -->

空間微分では $\tau$ が定数ですが、時間微分では $\tau'=-1$ です。この区別から $n/(2\tau)$ の項が出ます。

<!-- proof-start -->
### 証明

まず固定した空間点で対数の時間微分を計算します。

$$
\frac{\partial_tu}{u}
=\partial_t\log u
=-\frac n2\frac{\partial_t\tau}{\tau}-\partial_tf
=\frac n{2\tau}-\partial_tf.
$$

空間微分では前因子 $(4\pi\tau)^{-n/2}$ が定数なので $\partial_i u=-u\partial_i f$。従って $\nabla_tu=-u\nabla_tf$ です。

固定時刻の [Riemannian 発散の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate) において $\operatorname{div}_t(uX)=\operatorname{div}_t X\cdot u+du(X)$ と積を微分すれば

$$
\begin{aligned}
\Delta_tu
&=\operatorname{div}_{g(t)}(-u\nabla_tf)\\
&=-u\Delta_tf-g(t)(\nabla_tu,\nabla_tf)\\
&=u(-\Delta_tf+|\nabla_tf|_t^2).
\end{aligned}
$$

$u>0$ なのでこれで割れます。[共役熱方程式](#def-pcp1-conjugate-heat) を $u$ で割った式に二つの計算を入れると

$$
\frac n{2\tau}-\partial_tf
=\Delta_tf-|\nabla_tf|_t^2+R.
$$

移項して発展式を得ます。逆に発展式が成立すれば、この等式に戻して $u$ を掛け、上の時間・空間微分を代入すると $\partial_tu=-\Delta_tu+Ru$ を得ます。したがって必要十分です。

$\widetilde f(x,\tau)=f(x,T-\tau)$ の時間微分は連鎖律で $-\partial_tf(x,T-\tau)$ となります。空間変数は固定されているので勾配と Laplace–Beltrami作用素には $g(T-\tau)$ を入れるだけです。これが後退時間の式です。
<!-- proof-end -->

### 4.2 平坦熱核で係数を照合する

ここだけ非コンパクトな Euclid 空間 $\mathbb R^n$ の固定標準計量を考えます。共役熱方程式と対数密度の発展式は点ごとの微分恒等式なので、閉多様体でなくても同じ局所計算が成立します。$R=0$ であり、[平坦熱核の計算](../../GA/GA5/index.md#thm-ga5-torus-gaussian) に現れた周期化前の Gaussian を

$$
u(x,t)=(4\pi\tau)^{-n/2}e^{-|x|^2/(4\tau)}
$$

と置きます。$z_i=x^i/(2\sqrt{\tau})$ と変数変換すると、変換の逆は $x^i=2\sqrt{\tau}\,z_i$ です。時刻を固定した変数変換の Jacobian 行列は $2\sqrt{\tau}\,I_n$ で行列式が正なので $dx=(2\sqrt{\tau})^n dz$ となり

$$
\int_{\mathbb R^n}u\,dx
=\pi^{-n/2}\prod_{i=1}^n\int_{\mathbb R}e^{-z_i^2}\,dz_i
=\pi^{-n/2}(\sqrt{\pi})^n=1.
$$

対数密度は $f=|x|^2/(4\tau)$。各成分の微分から

$$
\partial_i f=\frac{x^i}{2\tau},\qquad
\partial_i^2 f=\frac1{2\tau}
$$

です。従って $\Delta f=n/(2\tau)$、$|\nabla f|^2=|x|^2/(4\tau^2)$、$\partial_tf=|x|^2/(4\tau^2)$ です。[対数密度の発展式](#thm-pcp1-log-evolution) の右辺を計算すると

$$
-\frac n{2\tau}+\frac{|x|^2}{4\tau^2}
+\frac n{2\tau}=\frac{|x|^2}{4\tau^2}.
$$

この例では $-\Delta f$ と $n/(2\tau)$ がちょうど打ち消し合います。これにより共役熱方程式を満たすことも確認できます。この総量1は直接の Gaussian 積分で確かめた値です。非コンパクト空間では無限遠での境界項の消失を別に確かめる必要があります。

## 5. 演習

<a id="ex-pcp1-a01"></a>
### PCP1-A01 後退時間と周波数

- Level: A

標準平坦トーラス $(\mathbb R/2\pi\mathbb Z)^2$ で終端時刻を $T=2$、$u(x,t)=1+b(t)\cos(2x^1)$ とする。共役熱方程式を満たし $b(2)=1/2$ となる $b$ を求め、$t=1$ での振幅を求めよ。

<!-- solution-start -->
平坦固定計量なので $R=0$。$b'=db/dt$ と書くと、時間微分と空間微分は

$$
\partial_tu=b'\cos(2x^1),\qquad
\Delta_tu=-4b\cos(2x^1)
$$

です。[共役熱方程式](#def-pcp1-conjugate-heat) に代入し、例えば $x^1=0$ で両辺を比較すると $b'=4b$ となります。

積分因子 $e^{-4t}$ を掛けると、積の微分により

$$
\frac{d}{dt}(e^{-4t}b)=e^{-4t}(b'-4b)=0.
$$

したがって $e^{-4t}b$ は一定で、終端値 $b(2)=1/2$ から

$$
b(t)=\frac12 e^{4(t-2)}=\frac12 e^{-4\tau}.
$$

$t=1$ で $\tau=1$、振幅は $e^{-4}/2$ です。後退時間を増やすと減衰します。
<!-- solution-end -->

<a id="ex-pcp1-a02"></a>
### PCP1-A02 体積の減少と一様密度

- Level: A

単位2次元球面上で $g(t)=(4-2t)g_{\rm unit}$、$0\le t\le1$ とする。単位球面の面積を $4\pi$ とし、$v=1$ の総量とその時間導関数、および総量1の空間一様な密度 $u$ を求めよ。

<!-- solution-start -->
計量倍率は正です。[Einstein 計量からの定数倍解](../../RFL/RFL1/index.md#prop-rfl1-einstein-flow) なので Ricci フローです。

二次元の体積要素は倍率の $2/2=1$ 乗で変わるので、$V(t)=4\pi(4-2t)$。

よって $v$ の総量は $V(t)$、導関数は $-8\pi$ です。

総量1の一様密度は $u=1/[4\pi(4-2t)]$。直接微分すると

$$
\partial_tu=\frac{2}{4\pi(4-2t)^2}.
$$

[定断面曲率空間の縮約公式](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と [曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により $R=2/(4-2t)$、$\Delta_tu=0$ なので $Ru$ は上の時間導関数に一致します。
<!-- solution-end -->

<a id="ex-pcp1-a03"></a>
### PCP1-A03 指数関数の二階微分

- Level: A

固定 Euclid 平面上の $f(x,y)=x^2+2y^2$ と $u=C e^{-f}$（$C>0$ は定数）について $\Delta u/u$ を直接求め、$-\Delta f+|\nabla f|^2$ と照合せよ。

<!-- solution-start -->
$u_x=\partial_xu$、$u_{xx}=\partial_x^2u$ とし、$y$ に関しても同様に下付き添字で偏微分を表します。連鎖律と積の微分から

$$
\begin{aligned}
u_x&=-2xu, & u_{xx}&=-2u-2xu_x=(-2+4x^2)u,\\
u_y&=-4yu, & u_{yy}&=-4u-4yu_y=(-4+16y^2)u.
\end{aligned}
$$

$u=Ce^{-f}>0$ で割ることができ、$\Delta u=u_{xx}+u_{yy}$ なので

$$
\frac{\Delta u}{u}=-6+4x^2+16y^2.
$$

一方、$f_{xx}=2$、$f_{yy}=4$ から $\Delta f=6$。勾配は $(2x,4y)$ なので $|\nabla f|^2=4x^2+16y^2$ です。差を取ると直接計算と一致します。
<!-- solution-end -->

<a id="ex-pcp1-a04"></a>
### PCP1-A04 平坦熱核の規格化

- Level: A

$\mathbb R^2$ の固定標準計量で、$\tau>0$、$p\in\mathbb R^2$ とする。$u=C(\tau)\exp(-|x-p|^2/(4\tau))$ の全積分が1となる $C(\tau)$ と Perelmanの対数密度 $f$ を求めよ。$\int_{\mathbb R}e^{-z^2}\,dz=\sqrt\pi$ を用いてよい。

<!-- solution-start -->
$\tau$ と $p$ を固定して $z_i=(x^i-p^i)/(2\sqrt{\tau})$ と置きます。逆変換 $x^i=p^i+2\sqrt{\tau}\,z_i$ の Jacobian 行列は $2\sqrt{\tau}\,I_2$、行列式は $4\tau>0$ なので $dx=4\tau\,dz_1dz_2$ です。積分は

$$
C(\tau)4\tau
\left(\int_{\mathbb R}e^{-z^2}\,dz\right)^2
=4\pi\tau C(\tau).
$$

これを1と置くと $C(\tau)=(4\pi\tau)^{-1}$。二次元なので [Perelmanの対数密度](#def-pcp1-log-density) の前因子と一致し、$f=|x-p|^2/(4\tau)$ です。
<!-- solution-end -->

<a id="ex-pcp1-b01"></a>
### PCP1-B01 熱方程式との双対性

- Level: B

標準平坦トーラス $(\mathbb R/2\pi\mathbb Z)^2$、$0\le t\le T$ で

$$
\phi(x,t)=e^{-t}\cos x^1,\qquad
u(x,t)=\frac{1+a e^{-(T-t)}\cos x^1}{4\pi^2},
\quad 0<a<1
$$

とする。各方程式を確認し、$\int_M\phi u\,dV_t$ を直接計算して保存則を照合せよ。

<!-- solution-start -->
$\partial_t\phi=-e^{-t}\cos x^1=\Delta_t\phi$ です。一方 $\partial_tu=a e^{-(T-t)}\cos x^1/(4\pi^2)=-\Delta_tu$。$R=0$ なので [共役熱方程式](#def-pcp1-conjugate-heat) を満たします。$dV_t=dx^1dx^2$ で、$\cos x^1$ の一周期の積分は0、$\cos^2 x^1=(1+\cos(2x^1))/2$ の一周期の積分は $\pi$。従って

$$
\begin{aligned}
\int_M\phi u\,dV_t
&=\frac{ae^{-t}e^{-(T-t)}}{4\pi^2}\pi(2\pi)\\
&=\frac a2 e^{-T}.
\end{aligned}
$$

時間に依存せず、[積分恒等式と質量保存](#thm-pcp1-duality) に一致します。
<!-- solution-end -->

<a id="ex-pcp1-b02"></a>
### PCP1-B02 Ricci フロー以外での補正

- Level: B

向きを定めた滑らかな閉多様体上に滑らかな計量族 $g(t)$ があり、$h=\partial_tg$ とする。

体積要素を $dV_t$、$\Delta_t$ を現在の計量の Laplace–Beltrami作用素とする。

$u_t=\partial_tu$（空間点を固定）と略記し、滑らかな実数値関数 $q=q(x,t)$ に対して $u_t=-\Delta_tu+q u$ と置いたとき、積分の変化に体積要素の変分が残らないように $q$ を決め、Ricci フローの場合の符号を確認せよ。

<!-- solution-start -->
[Riemann 体積要素の時間微分](../../RFL/RFL2/index.md#prop-rfl2-volume-variation) から $\partial_t dV_t=(1/2)\operatorname{tr}_g h\,dV_t$。ここで $\operatorname{tr}_g h=g^{ij}h_{ij}$ は逆計量による縮約です。任意の滑らかな試験関数 $\phi$ に対し、$\phi_t=\partial_t\phi$ と略記して積の微分を行うと

$$
\frac{d}{dt}\int_M\phi u\,dV_t
=\int_M\left(u\phi_t-\phi\Delta_tu+
\phi u(q+\tfrac12\operatorname{tr}_g h)\right)dV_t.
$$

[Greenの第二公式](../../GA/GA1/index.md#thm-ga1-green-second) で空間微分を $\phi$ へ移せます。最後の零階項を点ごとに相殺するには

$$
q=-\tfrac12\operatorname{tr}_g h
$$

と選べばよいです。$h=-2\operatorname{Ric}$ の場合、$\operatorname{tr}_g h=-2R$ なので $q=R$ です。曲率項の正号は体積変分の負号を打ち消すためのものです。
<!-- solution-end -->

<a id="ex-pcp1-b03"></a>
### PCP1-B03 縮小球面の対数密度

- Level: B

単位3次元球面の計量を $g_{\rm unit}$、その体積を $\omega_3$ とする。$g(t)=(4-4t)g_{\rm unit}$、$0\le t<T=1/2$ とし、一様な総量1の密度 $u$ から $f$ を求め、その時間微分と対数密度の発展式を照合せよ。

<!-- solution-start -->
$b=4-4t>0$、$\tau=1/2-t>0$ と置きます。体積要素は $b^{3/2}$ 倍、$V=\omega_3 b^{3/2}$ なので $u=V^{-1}$。[Perelmanの対数密度](#def-pcp1-log-density) から

$$
f=\log\omega_3+\frac32\log b-\frac32\log(4\pi\tau).
$$

$b'=db/dt=-4$、$\tau'=d\tau/dt=-1$ を対数の連鎖律 $\partial_t f=\tfrac32 b'/b-\tfrac32\tau'/\tau$ に代入すると

$$
\partial_tf=-\frac6b+\frac3{2\tau}.
$$

空間的に定数なので $\Delta_t f=0$、$\nabla_t f=0$。

[定断面曲率空間の縮約公式](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と [曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) から $R=3\cdot2/b=6/b$。

従って [対数密度の発展式](#thm-pcp1-log-evolution) の右辺は $-6/b+3/(2\tau)$ となり一致します。
<!-- solution-end -->

<a id="ex-pcp1-b04"></a>
### PCP1-B04 正値の下界と曲率

- Level: B

単位2次元球面上で $g(t)=(4-2t)g_{\rm unit}$、$0\le t\le T=1$ とする。

全体積を $V(t)$ とし、一様な総量1の解 $u=1/V(t)$ を考える。

スカラー曲率の上界を $C$、終端値の最小値を $m$ として [正値性の保存](#prop-pcp1-positivity) の下界を $t=0$ で求め、実際の密度と比較せよ。単位球面の面積は $4\pi$ とする。

<!-- solution-start -->
$V(t)=4\pi(4-2t)$ なので $m=1/(8\pi)$ です。

[定断面曲率空間の縮約公式](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と [曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により $R=2/(4-2t)$。

これは増加し、$t=1$ で1なので $C=1$ とできます。

[正値性の保存](#prop-pcp1-positivity) を $T=1,t=0$ に適用すると

$$
u(x,0)\ge m e^{-1}=\frac{1}{8\pi e}.
$$

実際には $u(x,0)=1/(16\pi)$ であり、実際の値と下界の比は $e/2>1$ です。ここで $e>2$ は指数関数の級数の最初の二項の和が2で残りが正であることから従います。曲率の上界だけを使う比較は正値性を保証しますが、一般に正確な密度値までは決めません。
<!-- solution-end -->

<a id="ex-pcp1-c01"></a>
### PCP1-C01 動く重みの下の二乗偏差

- Level: C

向きを定めた滑らかな閉多様体上の滑らかな Ricci フロー $g(t)$ に沿って、$u>0$ は総量1の共役熱方程式の解、$\phi$ は滑らかな熱方程式 $\partial_t\phi=\Delta_t\phi$ の解とする。$m(t)=\int_M\phi u\,dV_t$ と置く。

1. $m(t)$ が一定であることを示せ。
2. $\Delta_t(\phi^2)$ を積の微分から求めよ。
3. $E(t)=\int_M(\phi-m(t))^2u\,dV_t$ の導関数を求め、単調性を示せ。
4. $M$ が連結である場合、ある時刻で $E'(t)=0$ となる条件を求めよ。

<!-- solution-start -->
(1) $m'=dm/dt$、以下 $E'=dE/dt$ と書きます。これらは空間積分後の量の常微分です。[積分恒等式と質量保存](#thm-pcp1-duality) を $\phi$ に適用すると

$$
m'=\int_M(\partial_t\phi-\Delta_t\phi)u\,dV_t=0.
$$

(2) 勾配の積の法則から $\nabla_t(\phi^2)=2\phi\nabla_t\phi$。[Riemannian 発散の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate) から $\operatorname{div}_t(2\phi\nabla_t\phi)=2\phi\operatorname{div}_t(\nabla_t\phi)+2d\phi(\nabla_t\phi)$ となります。$d\phi(\nabla_t\phi)=g(t)(\nabla_t\phi,\nabla_t\phi)$ なので

$$
\Delta_t(\phi^2)
=2\phi\Delta_t\phi+2|\nabla_t\phi|_t^2.
$$

(3) 総量1と $m=\int_M\phi u\,dV_t$ を使って二乗を展開すると

$$
E=\int_M\phi^2u\,dV_t-2m^2+m^2
=\int_M\phi^2u\,dV_t-m^2.
$$

$m'=0$ なので [積分恒等式](#thm-pcp1-duality) を試験関数 $\phi^2$ に適用して

$$
\begin{aligned}
E'
&=\int_M(2\phi\partial_t\phi-\Delta_t(\phi^2))u\,dV_t\\
&=\int_M(-2|\nabla_t\phi|_t^2)u\,dV_t\le0.
\end{aligned}
$$

熱方程式により $2\phi\partial_t\phi$ と $2\phi\Delta_t\phi$ が消えました。

(4) $u>0$ かつ $g(t)$ は正定値なので、ある点で勾配が非零なら連続性により近傍で被積分関数 $|\nabla_t\phi|_t^2u$ が正になり、その近傍の体積は正です。

従って $E'=0$ なら勾配は全点で零です。

連結な多様体は局所道連結なので道連結であり、任意の二点を結ぶ区分的滑らかな曲線に沿う $\phi$ の導関数が零となるため $\phi$ は空間的に定数です。

逆に空間的定数なら勾配が零で $E'=0$ です。
<!-- solution-end -->

## 6. 次の講義へ

共役熱方程式で総量を保つ密度を用意し、その対数の発展式を得ました。次は曲率と対数密度の勾配から作る積分量が、Ricci フローに沿ってどのように変化するかを調べます。

参考：G. Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), 2002, §3（規格化された密度とエントロピー）、§9（共役熱方程式と基本解）。ここでは滑らかな関数 $u$ による重み $u\,dV_t$ の積分恒等式と変数変換を導出しました。
