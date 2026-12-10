# RFL15 Ricci soliton・自己相似解・丸い球と円柱

## 1. 形の変化と大きさの変化を分離する

[非崩壊条件付きの特異点拡大極限](../RFL14/index.md#cor-rfl14-blowup-limit) では、条件を満たす拡大列から新たな Ricci フローを取り出しました。しかしその極限をどのように記述すればよいでしょうか。球面なら半径だけが変わります。円柱では球面の半径は変わる一方、直線方向の計量は変わりません。それでも直線の座標を伸縮すれば、円柱全体の計量を一つの定数倍で表せます。このようなスケールと微分同相だけで記述される解を自己相似解といい、その初期計量に対する静的な条件を探します。

$M$ は連結な境界なしの滑らかな $n$ 次元多様体（$n\ge2$）、$g$ は滑らかな [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) とします。

$\operatorname{Ric}(g)$ は共変2テンソルとしての [Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) です。[非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) の符号を固定します。$\partial_t=\partial/\partial t$ は空間点と接ベクトルを固定する時間微分です。

$$
\partial_t g(t)=-2\operatorname{Ric}(g(t)).
$$

実数値関数 $c(t)$ については $c'(t)=dc/dt$ と書きます。固定座標 $x^1,\ldots,x^n$ では $\partial_i=\partial/\partial x^i$ が座標基底であり、計量成分は $g_{ij}=g(\partial_i,\partial_j)$ です。$g^{ij}$ はその逆行列の成分です。

微分同相 $F$ による [計量の引き戻し](../../GEO/GEO12/index.md#def-geo12-isometry) は、点 $p$ の接ベクトル $v,w$ に対して

$$
(F^*g)_p(v,w)=g_{F(p)}(dF_pv,dF_pw)
$$

で定まります。$dF_p$ は空間点での写像の微分であり、写像族の時間微分とは異なります。

ベクトル場 $X$ の局所流れ $\psi_s$ は、次の初期値問題を満たす写像族です。

$$
\partial_s\psi_s(p)=X(\psi_s(p)),\qquad
\psi_0(p)=p.
$$

添字 $s$ は時刻を指定し、$\partial_s$ は初期点 $p$ を固定した微分です。$X$ が完備であるとは、この流れが全ての実数 $s$ と全ての点で存在することです。

一方、[計量の完備性](../../GEO/GEO15/index.md#def-geo15-metric-complete) は計量が定める距離で全ての Cauchy 列が収束することを指します。こちらは点列に関する性質であり、上で定義した $X$ の性質とは別です。

[微分同相に沿う計量の変分](../RFL4/index.md#prop-rfl4-metric-lie-variation) により、Lie 微分は次の成分を持ちます。

$$
(\mathcal L_X g)_{ij}=\nabla_iX_j+\nabla_jX_i,
\qquad X_j=g_{jk}X^k.
$$

ここで $\nabla$ は $g$ の [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita)、$\nabla_i$ は $\partial_i$ に沿う共変微分です。繰り返す上下の添字は $1$ から $n$ までの総和を表します。

初期時刻0に、計量を定数倍する速度を $-2\lambda g$、座標を動かす速度を $\mathcal L_Xg$ と指定すると、Ricci フローの速度と一致するためには

$$
-2\operatorname{Ric}(g)=-2\lambda g+\mathcal L_Xg
$$

が必要です。この釣り合いを、計量とベクトル場に関する次の静的な方程式として取り出します。

<a id="def-rfl15-ricci-soliton"></a>

<!-- formal-statement-start -->
> **定義（Ricci soliton）**  
> 境界なしの滑らかな多様体 $M$ 上の滑らかな Riemann 計量 $g$、滑らかなベクトル場 $X$、定数 $\lambda\in\mathbb R$ が

$$
\operatorname{Ric}(g)+\tfrac12\mathcal L_Xg=\lambda g
$$

> を満たすとき、$(M,g,X,\lambda)$ を Ricci soliton という。$\lambda>0$、$\lambda=0$、$\lambda<0$ の場合をそれぞれ縮小型、定常型、拡大型という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl15-ricci-soliton -->
**定義の確認**：例えば単位丸球面 $S^n$（$n\ge2$）は境界のない滑らかな多様体です。標準計量 $g_S$ は接空間に制限した Euclid 内積であり、任意の非零接ベクトルの二乗ノルムが正なので滑らかな Riemann 計量です。

$X=0$ は滑らかなベクトル場、$\lambda=n-1$ は点に依存しない実定数です。単位球面の断面曲率は1なので、[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) より Ricci テンソルは $(n-1)g_S$ です。零ベクトル場の Lie 微分は零だから

$$
\operatorname{Ric}(g_S)+\tfrac12\mathcal L_0g_S=(n-1)g_S=\lambda g_S.
$$

全ての条件が成立し、$\lambda>0$ なので縮小型です。
<!-- definition-example-end -->

## 2. ポテンシャル関数でベクトル場を表す

一般の $X$ は $n$ 個の成分を持ちますが、滑らかな実関数 $f$ から作る勾配なら一つの関数で記述できます。

[勾配](../../GEO/GEO12/index.md#def-geo12-gradient) は全ての接ベクトル $Y$ に対し

$$
g(\operatorname{grad}_g f,Y)=df(Y)
$$

を満たすベクトル場です。$df$ は関数の微分で、$df(\partial_j)=\partial_j f$ です。

Hessian $\nabla^2f$ は $df$ の共変微分であり、二つの接ベクトルに作用する共変2テンソルです。固定座標で

$$
\nabla_{\partial_i}\partial_j=\Gamma^k_{ij}\partial_k
$$

と書きます。[テンソル場の共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate) の1形式の場合を $df$ に適用して

$$
(\nabla^2 f)_{ij}
=\partial_i\partial_j f-\Gamma^k_{ij}\partial_k f.
$$

Levi-Civita 接続は [捩率](../../GEO/GEO13/index.md#def-geo13-torsion) が零なので $\Gamma^k_{ij}=\Gamma^k_{ji}$、従って Hessian は対称です。

$X=\operatorname{grad}_g f$ の場合、勾配の定義を $Y=\partial_j$ に適用すると

$$
X_j=g(X,\partial_j)=df(\partial_j)=\partial_j f
$$

です。[計量の Lie 微分](../RFL4/index.md#prop-rfl4-metric-lie-variation) にこの成分を代入すると、

$$
\tfrac12(\mathcal L_Xg)_{ij}
=\tfrac12(\nabla_i\partial_j f+\nabla_j\partial_i f)
=(\nabla^2 f)_{ij}.
$$

この式が、ベクトル場の条件をスカラー関数の二階微分の条件へ変える橋です。特に勾配から生じる場合には、未知量を関数一つに置き換えられます。

<a id="def-rfl15-gradient-soliton"></a>

<!-- formal-statement-start -->
> **定義（勾配 Ricci soliton）**  
> 境界なしの滑らかな多様体 $M$ 上の滑らかな Riemann 計量 $g$、滑らかな実関数 $f$、実定数 $\lambda$ が

$$
\operatorname{Ric}(g)+\nabla^2 f=\lambda g
$$

> を満たすとき、$(M,g,f,\lambda)$ を勾配 Ricci soliton という。対応するベクトル場は $X=\operatorname{grad}_g f$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl15-gradient-soliton -->
**定義の確認**：境界のない滑らかな多様体 $\mathbb R^n$ 上の標準計量 $\delta$ を取ります。任意の非零ベクトル $v$ に対し $\delta(v,v)=\sum_i(v^i)^2>0$ で、計量成分は一定です。

実定数 $\lambda$ を固定し、滑らかな関数 $f(x)=\lambda |x|^2/2$ を取ります。標準座標では $\delta_{ij}$ は $i=j$ なら1、それ以外は0です。また $|x|^2=\sum_i(x^i)^2$ です。

計量成分が一定なので [Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) の全微分項が零となり、[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) の微分項と積の項も零です。従って Ricci 曲率は0です。座標微分は

$$
\partial_i f=\lambda x^i,\qquad \partial_i\partial_j f=\lambda\delta_{ij}.
$$

接続係数が0なので、$(\nabla^2 f)_{ij}=\partial_i\partial_j f-0=\lambda\delta_{ij}$ です。成分の一致がテンソル方程式を意味する理由は、座標基底で $v=v^i\partial_i$、$w=w^j\partial_j$ と展開すれば、任意の共変2テンソル $T$ が $T(v,w)=v^iw^jT_{ij}$ を満たすからです。従って任意の接ベクトル $v,w$ に対し

$$
(\operatorname{Ric}+\nabla^2f)(v,w)=\lambda\delta(v,w).
$$

定数、関数、計量、テンソル方程式の各条件が成立します。これは Gaussian 型の例です。特に $\lambda=1/2$ なら $f=|x|^2/4$ です。
<!-- definition-example-end -->

[スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) を $R$ と書きます（RFL1 の $S_g$ と同じ量です）。共変2テンソルの計量による跡は、正規直交基底で対角成分を足す操作であり、一般座標では逆計量で縮約します。本講では Laplace 作用素を Hessian の跡で定義します。この定義には多様体全体の体積形式を選ぶ必要がありません。

局所座標領域で座標の順序を固定して体積形式を選ぶと、[Laplace 作用素](../../GEO/GEO12/index.md#def-geo12-div-laplacian) の発散と勾配による定義に一致します。実際、[計量両立性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility) より $\nabla_i(\operatorname{grad}_g f)^i=g^{ij}\nabla_i(df)_j$ ですから、

$$
R=g^{ij}\operatorname{Ric}_{ij},\qquad
\Delta f=g^{ij}(\nabla^2 f)_{ij}.
$$

<a id="prop-rfl15-trace"></a>

<!-- formal-statement-start -->
> **命題（勾配ソリトンの跡の恒等式）**  
> $n$ 次元の勾配 Ricci soliton $(M,g,f,\lambda)$ では

$$
R+\Delta f=n\lambda.
$$

<!-- formal-statement-end -->

[勾配 Ricci soliton の方程式](#def-rfl15-gradient-soliton) の両辺の共変2テンソルを逆計量 $g^{ij}$ で縮約します。逆行列の関係 $g^{ij}g_{jk}=\delta^i_k$ と計量の対称性を用いれば、

$$
g^{ij}\operatorname{Ric}_{ij}+g^{ij}(\nabla^2f)_{ij}
=\lambda g^{ij}g_{ij}
=\lambda\sum_{i=1}^n 1
=n\lambda.
$$

左辺は $R+\Delta f$ です。これはテンソル方程式から得られる必要条件で、一般には十分条件ではありません。例えば平面の $f=x^2-y^2$ は $\Delta f=0$ ですが Hessian は対角成分 $2,-2$ を持つので、$\lambda=0$ の勾配ソリトン方程式は成立しません。

## 3. 静的方程式から時間発展を組み立てる

ソリトン方程式は時刻0での速度だけを表しているように見えます。しかし定数倍では共変 Ricci テンソルは変わらず、微分同相による引き戻しでは Ricci テンソルも同じように引き戻されます。この二つの性質により、時刻0の釣り合いを全時刻へ運べます。

<a id="thm-rfl15-self-similar"></a>

<!-- formal-statement-start -->
> **定理（ソリトン方程式と自己相似解）**  
> $(M,g,X,\lambda)$ を Ricci soliton とし、$X$ は完備とする。$c(t)=1-2\lambda t$ とし、0を含む区間 $I=\{t:c(t)>0\}$ 上で

$$
s(t)=\int_0^t\frac{du}{c(u)},\qquad
\phi_t=\psi_{s(t)}
$$

> と置く。ここで $\psi_s$ は $X$ の流れである。このとき

$$
g(t)=c(t)\phi_t^*g
$$

> は $I$ 上の非正規化 Ricci フローで、$g(0)=g$ である。逆に、0を含む開区間上の Ricci フローが滑らかな正値関数 $a(t)$、滑らかな微分同相族 $\Phi_t$ を用いて $g(t)=a(t)\Phi_t^*g$ と書け、$a(0)=1$、$\Phi_0=\mathrm{id}$ なら、初期計量は $X=\partial_t\Phi_t|_{t=0}$、$\lambda=-a'(0)/2$ に対する Ricci soliton である。
<!-- formal-statement-end -->

### 証明の見取り図

倍率の微分は $c'=-2\lambda$ です。[時間依存引き戻しの微分公式](../RFL4/index.md#rfl4-time-dependent-pullback) では、写像族の生成ベクトル場は $V_t=(\partial_t\phi_t)\circ\phi_t^{-1}$ でした。これが $X/c(t)$ となるよう時間を取り直します。すると計量の時間微分に現れる二項が、まさにソリトン方程式の右辺と一致します。逆方向は時刻0で同じ微分を行うだけです。

<!-- proof-start -->
### 証明

$I$ 上では $c(t)>0$ なので積分の被積分関数は滑らかです。時間差 $\varepsilon$ に対して $s(t+\varepsilon)-s(t)$ は区間の積分 $\int_t^{t+\varepsilon}du/c(u)$ です。差を $\varepsilon$ で割ると被積分関数の区間平均になり、その連続性から極限は $1/c(t)$ です。従って

$$
s'(t)=\frac{ds}{dt}=\frac1{c(t)}.
$$

点 $p$ を固定した流れの連鎖律より

$$
\partial_t\phi_t(p)
=\left.\partial_s\psi_s(p)\right|_{s=s(t)}s'(t)
=\frac{X(\phi_t(p))}{c(t)}.
$$

この式に $p=\phi_t^{-1}(q)$ を入れると $V_t(q)=X(q)/c(t)$ です。$\phi_t$ は完備な流れの微分同相であり、$c(t)>0$ なので $g(t)$ は滑らかで正定値です。

[時間依存引き戻しの微分公式](../RFL4/index.md#rfl4-time-dependent-pullback) を時間に依存しないテンソル $g$ と生成ベクトル場 $X/c(t)$ に適用します。$c(t)$ は空間点に依存しないので、Lie 微分の空間微分で $c(t)$ の微分は出ません。以下、引き戻し計量の $d/dt$ は、空間点・接ベクトルを固定した $\partial_t$ と同じ時間微分を表します。

$$
\frac{d}{dt}\phi_t^*g
=\phi_t^*(\mathcal L_{X/c(t)}g)
=\frac{1}{c(t)}\phi_t^*(\mathcal L_Xg).
$$

積の微分に代入すると

$$
\begin{aligned}
\partial_t g(t)
&=c'(t)\phi_t^*g+c(t)\partial_t(\phi_t^*g)\\
&=\phi_t^*(-2\lambda g+\mathcal L_Xg)\\
&=-2\phi_t^*\operatorname{Ric}(g).
\end{aligned}
$$

定数倍で接続係数は不変です。計量の完備性を仮定していないので、ここでは [Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) を直接使います。固定時刻の計量 $h$ に対し $\widetilde h=ch$ とすれば、$\widetilde h^{ij}=c^{-1}h^{ij}$、$\partial_i\widetilde h_{jk}=c\partial_i h_{jk}$ なので

$$
\Gamma(\widetilde h)^k_{ij}
=\tfrac12 c^{-1}h^{k\ell}
(c\partial_i h_{j\ell}+c\partial_j h_{i\ell}-c\partial_\ell h_{ij})
=\Gamma(h)^k_{ij}.
$$

[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) から $R^\ell{}_{kij}$ は不変で、$\operatorname{Ric}_{jk}=R^i{}_{kij}$ の縮約も不変です。[Ricci フロー作用素の微分同相共変性](../RFL4/index.md#prop-rfl4-ricci-naturality) と合わせて

$$
\operatorname{Ric}(c(t)\phi_t^*g)
=\operatorname{Ric}(\phi_t^*g)
=\phi_t^*\operatorname{Ric}(g).
$$

これを上の時間微分へ代入すれば所望の方程式です。$c(0)=1$、$s(0)=0$、$\psi_0=\mathrm{id}$ から初期値も一致します。$X$ の完備性は全ての $t\in I$ で $\psi_{s(t)}$ が全域微分同相として存在することに使いました。

逆方向では $\Phi_t$ が滑らかな微分同相族なので $W_t=(\partial_t\Phi_t)\circ\Phi_t^{-1}$ は生成ベクトル場です。$\Phi_0=\mathrm{id}$ から $W_0=X$ であり、$a'(0)=da/dt|_{t=0}$ です。

初期時刻では引き戻しの座標成分は $g_{ab}(\Phi_t(x))\partial_i\Phi_t^a\partial_j\Phi_t^b$ です。三因子を微分する際、$\partial_i\Phi_0^a=\delta_i^a$ と $\left.\partial_t\partial_i\Phi_t^a\right|_0=\partial_iX^a$ を使います。

$$
\left.\partial_t(\Phi_t^*g)_{ij}\right|_0
=X^a\partial_a g_{ij}+g_{aj}\partial_iX^a+g_{ia}\partial_jX^a.
$$

これは [微分同相に沿う計量の変分](../RFL4/index.md#prop-rfl4-metric-lie-variation) の証明で求めた Lie 微分の成分です。写像族が自律的な流れでなくても、初期時刻の速度だけで同じ式が得られます。積の微分と $a(0)=1$ を使うと

$$
-2\operatorname{Ric}(g)
=\left.\partial_tg(t)\right|_{t=0}
=a'(0)g+a(0)\mathcal L_{W_0}g
=a'(0)g+\mathcal L_Xg.
$$

両辺を $-2$ で割り Lie 微分を左へ移すと $\operatorname{Ric}(g)+\tfrac12\mathcal L_Xg=-a'(0)g/2$ となります。この逆方向は $X$ の完備性を結論しません。
<!-- proof-end -->

$\lambda\ne0$ のとき、$u$ で微分した $-\log(1-2\lambda u)/(2\lambda)$ は $1/c(u)$ です。$0$ と $t$ の間で $c(u)>0$ なので、

$$
s(t)=-\frac{\log(1-2\lambda t)}{2\lambda}.
$$

$\lambda=0$ のときは被積分関数が1なので $s(t)=t$ です。従って縮小型なら $t<1/(2\lambda)$、定常型なら全実数、拡大型なら $t>1/(2\lambda)$ でこの表示が有効です。完備計量を出発点にした場合、[Riemann 等長写像による距離の保存](../../GEO/GEO12/index.md#prop-geo12-isometry-distance) を $\phi_t:(M,\phi_t^*g)\to(M,g)$ に適用できます。[計量の定数倍と距離](../../RCG/RCG4/index.md#prop-rcg4-volume-scaling) により $d_{g(t)}(p,q)=\sqrt{c(t)}d_g(\phi_t(p),\phi_t(q))$ なので、各時刻も完備です。

縮小型の表示の右端が有限だからといって、常に曲率特異点になるわけではありません。次の平坦例では写像による拡大と倍率による縮小が完全に相殺します。

## 4. 三つのモデルを全成分で確かめる

### Gaussian 型

$f=\lambda|x|^2/2$ では $X(x)=\lambda x$ です。流れの常微分方程式を

$$
\frac{d\psi_s(x)}{ds}=\lambda\psi_s(x)
$$

と書きます。$x$ は初期点として固定します。積の微分を使うと

$$
\frac{d}{ds}(e^{-\lambda s}\psi_s(x))=0.
$$

初期条件 $\psi_0(x)=x$ から $\psi_s(x)=e^{\lambda s}x$ です。全実数 $s$ で存在します。[ソリトン方程式と自己相似解](#thm-rfl15-self-similar) に代入すると、$\lambda\ne0$ で

$$
\phi_t(x)=c(t)^{-1/2}x,\qquad
\phi_t^*\delta=c(t)^{-1}\delta.
$$

最初の式は $e^{\lambda s(t)}=e^{-\log c(t)/2}=c(t)^{-1/2}$ から、二番目の式は空間微分 $d\phi_t$ による二つの接ベクトルの倍率の積から従います。従って $g(t)=\delta$ です。$\lambda=0$ でも $X=0$、$c=1$ で同じ静止解になります。縮小型という分類はこのソリトンの表示に対するもので、計量が実際に縮むという意味ではありません。

### 丸い球面

半径 $r>0$ の球面の計量を $g_r=r^2g_S$ とします。単位球面は連結完備であり、[定断面曲率の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と [曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) から

$$
\operatorname{Ric}(g_r)=(n-1)g_S
=\frac{n-1}{r^2}g_r.
$$

$f$ を定数、$\lambda=(n-1)/r^2$ とすれば Hessian は0で、勾配ソリトン方程式が成立します。対応する $X=0$ は完備で $\phi_t=\mathrm{id}$ ですから、[自己相似解の構成](#thm-rfl15-self-similar) により

$$
g(t)=(r^2-2(n-1)t)g_S.
$$

半径は $\sqrt{r^2-2(n-1)t}$、[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により断面曲率はその半径の二乗の逆数です。従って $T=r^2/[2(n-1)]$ で曲率が発散します。Gaussian 型と異なり、ここでは本当に有限時間特異点が生じます。

### 丸い円柱

$2\le k<n$ とし、$r>0$ として $M=S^k\times\mathbb R^{n-k}$、$g=r^2g_{S^k}+\delta$ とします。接空間は球面方向と Euclid 方向の直和です。[Ricci フローの直積解](../RFL1/index.md#prop-rfl1-product-flow) の曲率計算から混合成分は0で、Ricci テンソルは球面方向に $(k-1)g_{S^k}$、Euclid 方向に0です。

$\lambda=(k-1)/r^2$、$f(p,z)=\lambda |z|^2/2$ とします。

積接続が各因子の接続の直和となることは [積の曲率計算](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) で用いました。積座標 $(p,z)$ では計量行列が因子別のブロックに分かれ、各ブロックは他方の座標に依存しません。Christoffel 係数公式の混合項は零です。$f$ は $z$ のみの関数なので、球面方向の偏微分は0、混合 Hessian も0です。Euclid 方向では接続係数が0で、$\partial_{z^a}\partial_{z^b}f=\lambda\delta_{ab}$ です。二つの因子をまとめると

$$
\operatorname{Ric}(g)+\nabla^2 f
=(k-1)g_{S^k}+\lambda\delta
=\lambda g.
$$

全ての方向で方程式を検証できました。$X=(0,\lambda z)$ の流れは $(p,e^{\lambda s}z)$ で全時刻に存在します。従って [自己相似解の構成](#thm-rfl15-self-similar) から

$$
\begin{aligned}
\phi_t(p,z)&=(p,c(t)^{-1/2}z),\\
g(t)&=c(t)r^2g_{S^k}+\delta\\
&=(r^2-2(k-1)t)g_{S^k}+\delta.
\end{aligned}
$$

球面方向だけが縮み、直線方向の長さは変わりません。円柱はスケールと微分同相を両方使う必要性を示します。$t=0$ のスカラー曲率は $k(k-1)/r^2=k\lambda$、$\Delta f=(n-k)\lambda$ ですから [跡の恒等式](#prop-rfl15-trace) とも一致します。

## 5. 演習

<a id="ex-rfl15-a01"></a>

### RFL15-A01 Euclid 型の全成分検算

- Level: A

$\mathbb R^3$ に標準計量を入れ、$f=|x|^2/4$ とする。Hessian、$\lambda$、スカラー曲率、$\Delta f$ を求めよ。

<!-- solution-start -->
**詳細解答**

標準座標で計量の成分は定数です。[Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) の微分項が全て0となり、接続係数も0です。$\partial_i f=x^i/2$ をさらに $x^j$ で微分すれば

$$
(\nabla^2 f)_{ij}=\partial_i\partial_j f=\tfrac12\delta_{ij}.
$$

Ricci 曲率は0だから [勾配 Ricci soliton](#def-rfl15-gradient-soliton) の式は $\lambda=1/2$ で成り立つ。$R=0$、$\Delta f=\sum_{i=1}^3 1/2=3/2$ で、[跡の恒等式](#prop-rfl15-trace) の右辺 $3\lambda=3/2$ と一致する。
<!-- solution-end -->

<a id="ex-rfl15-a02"></a>

### RFL15-A02 球面の消滅時刻

- Level: A

半径3の丸い $S^4$ の定数ポテンシャルに対する $\lambda$ と、時刻1での半径、消滅時刻を求めよ。

<!-- solution-start -->
**詳細解答**

単位 $S^4$ の [定断面曲率の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と完備球面に対する [曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) から $\operatorname{Ric}(9g_S)=3g_S$ です。

定数ポテンシャルの Hessian は0なので $9\lambda=3$、すなわち $\lambda=1/3$ です。$X=0$ で [自己相似解の構成](#thm-rfl15-self-similar) を適用すると

$$
g(t)=(9-6t)g_S.
$$

時刻1で半径は $\sqrt3$、正値性が失われる時刻は $T=9/6=3/2$ です。断面曲率 $1/(9-6t)$ はそこへ向けて発散します。
<!-- solution-end -->

<a id="ex-rfl15-a03"></a>

### RFL15-A03 拡大型の時間領域

- Level: A

定数 $\lambda=-2$ のソリトンで、対応するベクトル場 $X$ が完備であるとする。このとき、$c(t)$、$s(t)$ と時間領域を求めよ。

<!-- solution-start -->
**詳細解答**

[自己相似解の構成](#thm-rfl15-self-similar) で $c(t)=1+4t$。正値条件は $t>-1/4$。積分を実行すると

$$
s(t)=\int_0^t\frac{du}{1+4u}=\frac14\log(1+4t).
$$

$s'(t)=1/(1+4t)$、$s(0)=0$ も成立する。
<!-- solution-end -->

<a id="ex-rfl15-a04"></a>

### RFL15-A04 跡では失われる情報

- Level: A

Euclid 平面上の $f=xy$ について、$\lambda=0$ の跡の恒等式と勾配ソリトン方程式をそれぞれ判定せよ。

<!-- solution-start -->
**詳細解答**

標準座標基底 $(\partial_x,\partial_y)$ での Hessian の成分行列を求めます。接続係数が0なので各成分は二階偏微分です。$\partial_x f=y$、$\partial_y f=x$ から、二つの純粋二階微分は0、混合微分は $\partial_x\partial_y f=\partial_x x=1$ と $\partial_y\partial_x f=\partial_y y=1$ です。

$$
((\nabla^2 f)_{ij})=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

$R=0$、$\Delta f=0+0=0$ なので [跡の恒等式](#prop-rfl15-trace) は成立する。しかし Ricci は0、Hessian の非対角成分は1で、$\lambda g=0$ と一致しない。縮約で消える成分があるため、跡だけでは十分でない。
<!-- solution-end -->

<a id="ex-rfl15-b01"></a>

### RFL15-B01 負曲率の Einstein 計量

- Level: B

完備な $n\ge2$ 次元定断面曲率 $-1$ の計量 $h$ に定数ポテンシャルを入れる。型、自己相似解、時刻 $t$ の断面曲率を求めよ。

<!-- solution-start -->
**詳細解答**

[定断面曲率の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) で $K=-1$ を入れると $\operatorname{Ric}(h)=-(n-1)h$、定数ポテンシャルの Hessian は0なので $\lambda=-(n-1)$ の拡大型である。$X=0$ は完備で、[自己相似解の構成](#thm-rfl15-self-similar) により

$$
g(t)=(1+2(n-1)t)h,\quad t>-\frac1{2(n-1)}.
$$

定数倍では接続は不変で断面曲率の分子（計量と曲率作用素の内積）に倍率が1回、分母に2回掛かるから

$$
K(t)=\frac{-1}{1+2(n-1)t}.
$$

$t\to+\infty$ では負の側から0へ近づく。
<!-- solution-end -->

<a id="ex-rfl15-b02"></a>

### RFL15-B02 逆方向の計算

- Level: B

Euclid 計量 $\delta$ を静止させたフローを $a(t)=e^{-2bt}$、$\Phi_t(x)=e^{bt}x$（$b\in\mathbb R$）で表す。初期速度からソリトン方程式を確認せよ。

<!-- solution-start -->
**詳細解答**

$I_n$ を空間の恒等線形写像とすると、空間微分は $d\Phi_t=e^{bt}I_n$ です。[計量の引き戻し](../../GEO/GEO12/index.md#def-geo12-isometry) から

$$
(\Phi_t^*\delta)(v,w)=\delta(e^{bt}v,e^{bt}w)=e^{2bt}\delta(v,w).
$$

従って $a(t)\Phi_t^*\delta=\delta$。各 $\Phi_t$ は逆写像 $x\mapsto e^{-bt}x$ を持ち、$a(t)>0$ です。$a(0)=1$、$\Phi_0=\mathrm{id}$ であり、今度は空間点 $x$ を固定して時間微分します。

$$
a'(0)=-2b,\qquad
X(x)=\left.\partial_t(e^{bt}x)\right|_{t=0}=bx.
$$

[ソリトン方程式と自己相似解](#thm-rfl15-self-similar) の逆方向で $\lambda=b$ を得る。$X_j=bx^j$ なので $\partial_iX_j=b\delta_{ij}$、[計量の Lie 微分](../RFL4/index.md#prop-rfl4-metric-lie-variation) は $(\mathcal L_X\delta)_{ij}=b\delta_{ij}+b\delta_{ji}=2b\delta_{ij}$。従って $\operatorname{Ric}+\mathcal L_X\delta/2=b\delta$。この例では $a(t)$ 自体は定理の順方向の線形倍率でなくてもよい。
<!-- solution-end -->

<a id="ex-rfl15-b03"></a>

### RFL15-B03 一定倍率による正規化

- Level: B

勾配ソリトン $(M,g,f,\lambda)$ に対して $h=ag$（$a>0$）とし、$f$ を変更しない。新しい定数と勾配ベクトル場を求めよ。$\lambda>0$ なら新しい定数を $1/2$ にする $a$ も求めよ。

<!-- solution-start -->
**詳細解答**

第3節の定数倍変換の計算を使います。[Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) では空間一定の倍率 $a>0$ が相殺されるので、接続と共変 Ricci テンソルは不変です。Hessian の成分も $\partial_i\partial_j f-\Gamma^k_{ij}\partial_k f$ であり、$f$ と $\Gamma^k_{ij}$ が同じなので不変です。よって

$$
\operatorname{Ric}(h)+\nabla_h^2 f
=\lambda g=(\lambda/a)h.
$$

新しい定数は $\lambda/a$。任意の $Y$ について $h(a^{-1}\operatorname{grad}_g f,Y)=df(Y)$ だから新しい勾配は $a^{-1}\operatorname{grad}_g f$。$\lambda/a=1/2$ を解くと $a=2\lambda>0$。元の勾配場が完備なら、流れのパラメータを $s/a$ に変えるだけなので新しい勾配場も完備である。
<!-- solution-end -->

<a id="ex-rfl15-b04"></a>

### RFL15-B04 円柱の二つの方向

- Level: B

$S^2\times\mathbb R^2$ に計量 $4g_{S^2}+\delta$ を与える。Euclid 因子の座標を $z\in\mathbb R^2$ とし、ポテンシャルを $f(p,z)=\alpha|z|^2/2$（$\alpha\in\mathbb R$）に限る。勾配ソリトンの定数、$\alpha$、スカラー曲率、時刻1での球面半径を求めよ。

<!-- solution-start -->
**詳細解答**

[直積解の曲率計算](../RFL1/index.md#prop-rfl1-product-flow) により球面方向の Ricci は $g_{S^2}$、平坦方向は0。指定された形のポテンシャルは球面方向に依存せず、積接続による球面方向の Hessian は0です。[勾配ソリトン方程式](#def-rfl15-gradient-soliton) の球面方向から $4\lambda=1$、従って $\lambda=1/4$。

$z=(z^1,z^2)$ とすると、Euclid 方向の Hessian は $\alpha\delta$ なので、Euclid 方向の方程式から $\alpha=\lambda=1/4$ です。従って $f=|z|^2/8$ となります。

球面方向には依存せず、積接続の混合係数は0です。平坦方向では

$$
\partial_{z^a} f=z^a/4,\qquad
\partial_{z^b}\partial_{z^a}f=\delta_{ab}/4.
$$

従って Hessian は球面・混合方向で0、平坦方向で $\delta/4$ となり、

$$
\operatorname{Ric}+\nabla^2 f=g_{S^2}+\tfrac14\delta
=\tfrac14(4g_{S^2}+\delta).
$$

全方向の方程式が成立します。

スカラー曲率と Laplace 作用素による跡は

$$
R=2\lambda=\frac24=\frac12,\qquad
\Delta f=2\lambda=\frac24=\frac12.
$$

前者は球面側の二つの正規直交方向、後者は平坦側の二つの方向が寄与します。従って和は [跡の恒等式](#prop-rfl15-trace) の $4\lambda=1$ と一致します。

勾配場 $(0,z/4)$ は完備で、[自己相似解の構成](#thm-rfl15-self-similar) により球面計量は $(4-2t)g_{S^2}$。時刻1の半径は $\sqrt2$。
<!-- solution-end -->

<a id="ex-rfl15-c01"></a>

### RFL15-C01 異なる曲率の二因子

- Level: C

$S^k\times S^\ell\times\mathbb R^m$（$k,\ell\ge2$、$m\ge1$）に計量 $r^2g_{S^k}+q^2g_{S^\ell}+\delta$（$r,q>0$）を入れる。Euclid 因子の座標を $z\in\mathbb R^m$、$\alpha\in\mathbb R$ とし、ポテンシャルを $f=\alpha|z|^2/2$ に限るとき、勾配ソリトンとなる必要十分条件を求め、成立時のフローを導出せよ。条件が成り立たない場合でも直積 Ricci フローが存在する理由を述べよ。

<!-- solution-start -->
**詳細解答**

積接続では各因子への制限が各自の接続となり、混合曲率と混合 Hessian は0。[直積解の曲率計算](../RFL1/index.md#prop-rfl1-product-flow) で Ricci の三成分は $(k-1)g_{S^k}$、$(\ell-1)g_{S^\ell}$、0。$f$ の球面方向の偏微分は0で、積接続の混合係数も0です。Euclid 方向では $\partial_{z^a}f=\alpha z^a$、$\partial_{z^b}\partial_{z^a}f=\alpha\delta_{ab}$ なので Hessian の三成分は0、0、$\alpha\delta$ です。従って [勾配 Ricci soliton](#def-rfl15-gradient-soliton) の条件は

$$
k-1=\lambda r^2,\quad
\ell-1=\lambda q^2,\quad
\alpha=\lambda.
$$

三成分と混合成分を全て比較したので、これらは十分でもある。必要十分条件は

$$
\frac{k-1}{r^2}=\frac{\ell-1}{q^2}=\alpha.
$$

成立すれば $\lambda=\alpha>0$、$X=(0,0,\lambda z)$ は完備である。[自己相似解の構成](#thm-rfl15-self-similar) で $c=1-2\lambda t$、$\phi_t(p,u,z)=(p,u,c^{-1/2}z)$ を用いると

$$
\begin{aligned}
g(t)&=cr^2g_{S^k}+cq^2g_{S^\ell}+\delta\\
&=(r^2-2(k-1)t)g_{S^k}\\
&\quad +(q^2-2(\ell-1)t)g_{S^\ell}+\delta.
\end{aligned}
$$

二球面の消滅時刻はともに $1/(2\lambda)$。一方、比が一致しなくても [Ricci フローの直積解](../RFL1/index.md#prop-rfl1-product-flow) として同じ最後の式は両球面の係数が正の区間で成立します。実際、各球面係数の時間微分はそれぞれ $-2(k-1)$、$-2(\ell-1)$ で、その係数を持つ計量の Ricci テンソルの $-2$ 倍と一致します。平坦因子は時間微分も Ricci 曲率も0です。従って各因子が独立に方程式を満たします。この場合の消滅時刻は二つの時刻の小さい方で、指定した形の単一ソリトン方程式は成立しない。
<!-- solution-end -->

## 6. 次講への接続

ソリトン方程式を時間発展へ変換し、球面・円柱・平坦空間のモデルを計算しました。これらは拡大極限を比較するときの候補ですが、一般の拡大極限が必ずソリトンになることはここでは証明していません。次講 RFL16 では非負曲率のフローに対する Hamilton の Harnack 評価と、過去へ無限に延びる解との関係を扱います。

## 参考文献

- B. Chow, P. Lu, L. Ni, Hamilton's Ricci Flow, Graduate Studies in Mathematics 77, AMS, 2006.
- P. Topping, Lectures on the Ricci Flow, London Mathematical Society Lecture Note Series 325, Cambridge University Press, 2006.
