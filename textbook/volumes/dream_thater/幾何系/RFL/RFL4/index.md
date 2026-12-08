# RFL4 微分同相不変性と弱放物性

## 1. 曲率は熱方程式に似ているが、計量はどうか

[Ricci フローのスカラー曲率発展式](../RFL3/index.md#thm-rfl3-scalar-evolution)には Laplace 作用素が現れました。それなら計量そのものも熱方程式と同じように全方向で平滑化されるのでしょうか。

曲率は座標の選び方に依存しません。しかし計量の成分は座標によって変わります。たとえば Euclid 平面をせん断しても、引き戻した計量は一般に単位行列ではなくなる一方、曲率は依然として零です。この自由度が計量の方程式の最高階微分にどう現れるか調べます。

以下、$M$ は境界なしの滑らかな $n$ 次元多様体（$n\ge2$）、$g$ は滑らかな [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) です。時間依存の場合は滑らかな計量族を仮定します。座標は固定し、上下の同じ添字について総和を取ります。$F(g)=-2\operatorname{Ric}(g)$ とおくと、[非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow)は $\partial_t g=F(g)$ です。

## 2. 微分同相による引き戻し

滑らかな逆写像を持つ滑らかな写像 $\phi:M\to M$ を考えます。その微分 $d\phi_p$ で二つの接ベクトルを移してから計量で測れば、別の計量 $\phi^*g$ が得られます。

$$
(\phi^*g)_p(u,v)=g_{\phi(p)}(d\phi_p u,d\phi_p v).
$$

$d\phi_p$ は逆写像の微分を逆に持つので、非零 $u$ は非零のまま移り、正定値性が保たれます。対称性と滑らかさも右辺から従います。

<a id="prop-rfl4-ricci-naturality"></a>

<!-- formal-statement-start -->
> **命題（Ricci フロー作用素の微分同相共変性）**
>
> 滑らかな Riemann 計量 $g$ と時間に依存しない微分同相 $\phi$ に対し、

$$
\operatorname{Ric}(\phi^*g)=\phi^*\operatorname{Ric}(g).
$$

> 特に $g(t)$ が Ricci フローの解なら $\phi^*g(t)$ も解である。
<!-- formal-statement-end -->

鍵は、引き戻した接続も計量と両立し、捩率が零であることです。接続が対応すれば、曲率を計算して縮約する操作も対応します。

<!-- proof-start -->
### 証明

$\nabla$ を $g$ の Levi-Civita 接続とし、$\widetilde g=\phi^*g$ とおきます。ベクトル場 $U,V$ に対し、押し出しを $\phi_*U$ と書いて接続を

$$
\widetilde\nabla_U V
=\phi_*^{-1}(\nabla_{\phi_*U}\phi_*V)
$$

と作ります。接続の線形性と積の規則は、$\phi_*(fV)=(f\circ\phi^{-1})\phi_*V$ と連鎖律から従います。

ベクトル場を関数への微分作用素として見ると、任意の滑らかな関数 $f$ に対して

$$
(\phi_*U)f\circ\phi=U(f\circ\phi).
$$

この式を $U,V$ について二回適用して差を取ると、Lie 括弧（微分作用素の交換子）について $\phi_*[U,V]=[\phi_*U,\phi_*V]$ です。したがって捩率の三項を $\phi_*$ で移すと

$$
\phi_*(\widetilde\nabla_U V-\widetilde\nabla_V U-[U,V])
=\nabla_{\phi_*U}\phi_*V-\nabla_{\phi_*V}\phi_*U-[\phi_*U,\phi_*V]=0.
$$

また $g$ の計量両立性を $\phi_*U,\phi_*V,\phi_*W$ に適用して $\phi$ と合成すると

$$
U\widetilde g(V,W)
=\widetilde g(\widetilde\nabla_U V,W)
+\widetilde g(V,\widetilde\nabla_U W).
$$

よって [Levi-Civita 接続の存在一意性](../../GEO/GEO13/index.md#thm-geo13-levi-civita-existence)により、$\widetilde\nabla$ は $\widetilde g$ の Levi-Civita 接続です。

[曲率作用素](../../GEO/GEO16/index.md#def-geo16-curvature)の三項を一つずつ移すと

$$
\phi_*(\widetilde R(U,V)W)
=\nabla_{\phi_*U}\nabla_{\phi_*V}\phi_*W
-\nabla_{\phi_*V}\nabla_{\phi_*U}\phi_*W
-\nabla_{[\phi_*U,\phi_*V]}\phi_*W.
$$

右辺は $R(\phi_*U,\phi_*V)\phi_*W$ です。点 $p$ の $\widetilde g$ 正規直交基底 $e_i$ は、$d\phi_p$ によって $\phi(p)$ の $g$ 正規直交基底へ移ります。[Ricci 曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)をこの基底で計算すれば

$$
\begin{gathered}
\widetilde{\operatorname{Ric}}(U,V)
=\sum_i\widetilde g(\widetilde R(e_i,U)V,e_i)\\
=\sum_i g(R(d\phi e_i,d\phi U)d\phi V,d\phi e_i)\\
=\operatorname{Ric}(d\phi U,d\phi V).
\end{gathered}
$$

これが引き戻しの式です。時間に依存しない $\phi$ については引き戻しと時間微分が交換するので、

$$
\partial_t(\phi^*g)=\phi^*(\partial_t g)
=-2\phi^*\operatorname{Ric}(g)
=-2\operatorname{Ric}(\phi^*g).
$$

<!-- proof-end -->

例えば $\phi(x,y)=(x+y,y)$ とし、Euclid 計量を引き戻すと $(dx+dy)^2+dy^2$ です。成分は非対角ですが、任意の非零 $(a,b)$ について $(a+b)^2+b^2>0$ です。成分が定数なので [Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel)から接続係数は零、曲率も零になります。元の平坦計量と引き戻した計量はいずれも時間一定の解です。

## 3. 無限小の座標変換

座標変換を少しずつ動かすと、どのような計量の変分になるでしょうか。滑らかなベクトル場 $X$ の局所的な流れ $\phi_s$ は $\phi_0=\mathrm{id}$、$\partial_s\phi_s=X\circ\phi_s$ を満たす写像族です。以下はその流れが定義される近傍での計算であり、大域的な完備性は仮定しません。

引き戻しの $s=0$ での微分を計量の Lie 微分 $\mathcal L_Xg$ と書きます。方向 $X$ が座標をずらす効果と、微分 $d\phi_s$ が基底を動かす効果の両方が含まれます。

<a id="prop-rfl4-metric-lie-variation"></a>

<!-- formal-statement-start -->
> **命題（微分同相に沿う計量の変分）**
>
> 滑らかな Riemann 計量 $g$ と滑らかなベクトル場 $X$ の局所的な流れ $\phi_s$ に対して、

$$
\left.\frac{d}{ds}\right|_{s=0}\phi_s^*g
=\mathcal L_Xg,\qquad
(\mathcal L_Xg)_{ij}=\nabla_i X_j+\nabla_j X_i.
$$

> ここで $X_j=g_{jk}X^k$、$\nabla$ は $g$ の Levi-Civita 接続である。
<!-- formal-statement-end -->

座標表示の積を微分してから、計量両立性を使って共変微分へまとめます。

<!-- proof-start -->
### 証明

引き戻しの座標表示は

$$
(\phi_s^*g)_{ij}(x)
=g_{ab}(\phi_s(x))\,\partial_i\phi_s^a\,\partial_j\phi_s^b.
$$

$s=0$ で $\partial_i\phi_0^a=\delta_i^a$、$\partial_s\partial_i\phi_s^a|_0=\partial_iX^a$ です。三因子をそれぞれ微分すると

$$
(\mathcal L_Xg)_{ij}
=X^a\partial_a g_{ij}+g_{aj}\partial_iX^a+g_{ia}\partial_jX^a.
$$

[テンソル場の共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate)と計量両立性より $\nabla_i X_j=g_{ja}\nabla_iX^a$ です。和を展開すると

$$
\nabla_i X_j+\nabla_j X_i
=g_{ja}\partial_iX^a+g_{ia}\partial_jX^a
+(g_{ja}\Gamma^a_{ik}+g_{ia}\Gamma^a_{jk})X^k.
$$

捩率零による下二添字の対称性と $\nabla_k g_{ij}=0$ により、括弧は $\partial_k g_{ij}$ に等しいので結論を得ます。
<!-- proof-end -->

Euclid 平面で $X=y\partial_x$ を取ると、流れは $\phi_s(x,y)=(x+sy,y)$ です。引き戻した計量は

$$
(dx+s\,dy)^2+dy^2.
$$

$s=0$ の変分の成分は $h_{12}=h_{21}=1$、$h_{11}=h_{22}=0$ です。実際 $\partial_y X_1=1$、他の一階微分は零で、命題の式に一致します。このように座標変換だけで生じる計量の変分を、以下ではゲージ方向と表現します。

## 4. 計量に関する Ricci フロー作用素の線形化

曲率発展は時間に沿う変化でした。今度は背景計量 $g$ を固定し、別の変数 $s$ で計量を $g+sh$ と変えます。$h$ は滑らかな対称2共変テンソルです。局所的に $s$ が十分小さいと計量は正定値です（点の近傍を相対コンパクトに縮めれば一様に小さな $s$ を選べます）。

線形化 $DF_g[h]$ は $s=0$ での $F(g+sh)$ の微分です。曲率が計量の二階微分までに依存するので、線形化は $h$ の二階までの線形微分作用素になります。

<a id="prop-rfl4-linearization"></a>

<!-- formal-statement-start -->
> **命題（Ricci フロー作用素の線形化）**
>
> Riemann 計量 $g$ の滑らかな対称2共変テンソルによる局所変分 $h$ に対して、$F(g)=-2\operatorname{Ric}(g)$ の線形化は

$$
(DF_g[h])_{ij}
=\nabla^a\nabla_a h_{ij}
+\nabla_j\nabla_i(\operatorname{tr}_g h)
-\nabla_a\nabla_i h_j{}^a
-\nabla_a\nabla_j h_i{}^a.
$$

> ここで $\nabla^a=g^{ab}\nabla_b$、$\operatorname{tr}_g h=g^{ab}h_{ab}$ であり、二階共変微分の順序は表示通りとする。
<!-- formal-statement-end -->

接続変分を曲率変分へ代入するのが近道です。共変微分を交換する必要はありません。

<!-- proof-start -->
### 証明

変分パラメータを $s$ として [Riemann 計量族の接続変分](../RFL2/index.md#prop-rfl2-connection-variation)を適用します。

$$
A^k_{ij}
=\frac12 g^{ka}(\nabla_i h_{ja}+\nabla_j h_{ia}-\nabla_a h_{ij}).
$$

[曲率作用素の時間変分](../RFL3/index.md#prop-rfl3-curvature-variation)は任意の滑らかな計量族に成立し、パラメータ名を $s$ に替えて使えます。Ricci 曲率は $R^a{}_{iaj}$ の縮約なので

$$
D\operatorname{Ric}_g[h]_{ij}=\nabla_a A^a_{ji}-\nabla_j A^a_{ai}.
$$

縮約された接続変分では

$$
2A^a_{ai}=g^{ab}(\nabla_a h_{ib}+\nabla_i h_{ab}-\nabla_b h_{ai})
=\nabla_i(\operatorname{tr}_g h).
$$

第一項と第三項は $a,b$ を交換すると打ち消し合い、$\nabla g^{-1}=0$ が第二項をトレースの微分にします。もう一方は

$$
2\nabla_a A^a_{ji}
=\nabla_a\nabla_j h_i{}^a+\nabla_a\nabla_i h_j{}^a-\nabla^a\nabla_a h_{ij}.
$$

二式を Ricci の変分へ代入して $-2$ 倍すれば結論です。
<!-- proof-end -->

平坦な Euclid 背景では $\nabla_i=\partial_i$ となり、上式の四項がそのまま定数係数の二階微分作用素になります。最後の二項が、単なる成分ごとの熱方程式との違いです。

## 5. 最高階部分を一点で調べる

位置によって係数が変わる二階微分作用素でも、一点で係数を固定すると、最高階の部分が振動にどう作用するか調べられます。平坦背景で $h(x)=H\exp(i\xi_a x^a)$ とおけば一階微分は $i\xi_a$ 倍、二階微分は $-\xi_a\xi_b$ 倍です。ここで $H$ は定数の対称行列、$\xi$ は実共変ベクトル、$i^2=-1$ です。実部を取れば実テンソルの振動になります。

一般の背景でも一点の計量で内積を測り、最高階部分だけをこの置換で調べます。

<a id="def-rfl4-fourier-symbol"></a>

<!-- formal-statement-start -->
> **定義（Ricci フロー線形化の Fourier 規約による主記号）**
>
> $DF_g$ の二階偏微分の係数を点 $p$ で固定し、$\partial_a\partial_b$ を $-\xi_a\xi_b$ に置換した線形写像を $S_g(\xi)$ とする。ここで $\xi\in T_p^*M$ であり、写像の定義域・値域は点 $p$ の対称2共変テンソルの空間である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl4-fourier-symbol -->
**定義の確認**：Euclid 平面の座標で $\xi=(1,0)$ とします。$h=H\cos x$ について $\partial_x^2 h=-H\cos x$、混合微分と $\partial_y^2 h$ は零です。例えば $H_{22}=1$ で他の成分が零なら、前節の四項を順に代入して $S_g(\xi)H=\operatorname{diag}(-1,-1)$ になります。第一項は $\operatorname{diag}(0,-1)$、トレースの Hessian は $\operatorname{diag}(-1,0)$、発散を微分する二項は零です。出力は対称行列で、四項とも $H$ に線形です。振幅に作用する写像が得られ、零階や一階の項は定義上この写像に入れません。
<!-- definition-example-end -->

座標を変えたとき、二階微分の連鎖律で二つの Jacobian を持つ項だけが最高階です。Jacobian 自身を微分する項は一階以下になるので、この置換は共変ベクトル $\xi$ とテンソル $H$ の変換則に従います。

<a id="thm-rfl4-symbol"></a>

<!-- formal-statement-start -->
> **定理（Ricci フロー線形化の主記号と核）**
>
> Riemann 計量 $g$ の一点で $\xi$ を非零共変ベクトルとする。$q=g^{ab}\xi_a\xi_b>0$、$\xi^a=g^{ab}\xi_b$ とおく。Fourier 規約の主記号は

$$
(S_g(\xi)H)_{ij}
=-qH_{ij}-\xi_i\xi_j\operatorname{tr}_g H
+\xi_i\xi^a H_{aj}+\xi_j\xi^a H_{ai}.
$$

> 核は任意の共変ベクトル $v$ について $H_{ij}=\xi_i v_j+\xi_j v_i$ と書けるテンソル全体であり、次元は $n$ である。残りの固有値は $-q$ で、その固有空間の次元は $n(n-1)/2$ である。
<!-- formal-statement-end -->

核は座標の自由度と一致します。それ以外の固有方向では、熱方程式と同じ $-q$ が現れます。

<!-- proof-start -->
### 証明

[線形化の式](#prop-rfl4-linearization)で、共変微分は偏微分と零階の接続作用の和です。二回適用しても、接続が少なくとも一度現れる項は $h$ の一階以下です。したがって四つの二階微分項を順に置換すると表示した主記号を得ます。

$\xi$ の計量による双対ベクトルを正規化して第一基底とし、正規直交基底を完成させます。この基底では $\xi=(\sqrt q,0,\ldots,0)$ です。$a,b\ge2$ として $H$ をブロックに分けます。

$$
H=\begin{pmatrix}u&z^T\\ z&T\end{pmatrix},
\qquad \operatorname{tr}H=u+\operatorname{tr}T.
$$

第一成分は $-qu-q(u+\operatorname{tr}T)+2qu=-q\operatorname{tr}T$、混合成分は $-qz_a+qz_a=0$、残りは $-qT_{ab}$ となるので

$$
S_g(\xi)H=-q\begin{pmatrix}\operatorname{tr}T&0\\0&T\end{pmatrix}.
$$

$q>0$ より核は $T=0$ と同値です。このとき $v_1=u/(2\sqrt q)$、$v_a=z_a/\sqrt q$ と取ると $H_{ij}=\xi_i v_j+\xi_j v_i$ になります。逆にこの形なら $T=0$ です。$u$ と $z$ は任意で、自由度は $1+(n-1)=n$ です。

さらに

$$
H=\begin{pmatrix}u-\operatorname{tr}T&z^T\\z&0\end{pmatrix}
+\begin{pmatrix}\operatorname{tr}T&0\\0&T\end{pmatrix}.
$$

第一項は核、第二項は $S_g(\xi)$ により $-q$ 倍されます。両空間の共通部分は $T=0$ のとき第二項が零になることから零です。第二項の自由度は対称な $(n-1)\times(n-1)$ 行列 $T$ の成分数 $n(n-1)/2$ です。この直和分解で全空間を尽くすので、固有値と次元が確定します。
<!-- proof-end -->

### 5.1 ゲージ方向との一致

[微分同相に沿う計量の変分](#prop-rfl4-metric-lie-variation)では $X_j$ の一階微分が現れます。平坦背景で $X_j=v_j\sin(\xi_a x^a)$ とすると

$$
(\mathcal L_Xg)_{ij}
=(\xi_i v_j+\xi_j v_i)\cos(\xi_a x^a).
$$

したがって主記号の核は、このような座標変換による振動の振幅にちょうど一致します。一般背景で $DF_g[\mathcal L_Xg]$ 自体が零になるとは限りません。実際 [微分同相共変性](#prop-rfl4-ricci-naturality)の両辺を $\phi_s$ に沿って微分すると

$$
DF_g[\mathcal L_Xg]=\mathcal L_X F(g).
$$

右辺は背景の Ricci 曲率にも依存します。平坦背景では零ですが、主記号の核であるという主張とは区別が必要です。

## 6. 何が弱いのか

熱方程式の成分ごとの主記号は $-q$ 倍の恒等写像です。正の定数 $c$ を用いて全方向の固有値を $-cq$ 以下に抑えることができ、全成分が最高階で減衰します。Ricci フローでは非零の $\xi$ ごとに核があり、この条件を満たしません。本講でいう弱放物性は、主記号が実対角化できて固有値が非正だが、零固有値を持つという意味です。

この記号は通常のテンソル内積について自己共役とは限りません。例えば $n=2$、$q=1$、$H=\operatorname{diag}(-2,1)$ なら $S_g(\xi)H=\operatorname{diag}(-1,-1)$ で、内積は $2-1=1>0$ です。固有値が非正という事実から、元の内積での二次形式が非正だと結論してはいけません。

平坦背景で振幅 $H(t)$ を考えると、線形化された発展は $H'=S_g(\xi)H$ です。前節の直和分解で核成分を $K$、残りを $E$ とすれば、初期値 $K_0,E_0$ から

$$
H(t)=K_0+e^{-qt}E_0
$$

となります。微分すれば右辺は $-qe^{-qt}E_0$、主記号を適用しても同じです。ゲージ成分の振幅は減衰しません。

時間依存の微分同相 $\phi_t$ を使う場合は、固定した $\phi$ とは異なり追加項が現れます。$X_t=(\partial_t\phi_t)\circ\phi_t^{-1}$ とおけば、短い時間差で $\phi_{t+\varepsilon}=\psi_\varepsilon\circ\phi_t$、$\psi_0=\mathrm{id}$、$\partial_\varepsilon\psi_0=X_t$ です。引き戻しの合成順序は逆なので $\phi_{t+\varepsilon}^*g(t+\varepsilon)=\phi_t^*(\psi_\varepsilon^*g(t+\varepsilon))$ です。積の微分と [計量の変分](#prop-rfl4-metric-lie-variation)から

$$
\partial_t(\phi_t^*g(t))
=\phi_t^*(\partial_tg+\mathcal L_{X_t}g).
$$

したがって時間依存の座標変換は追加の Lie 微分を生みます。次講ではこの項を設計し、ゲージ方向にも熱方程式型の主部を与えます。ここでは解の短時間存在や一意性はまだ主張していません。

## 7. 演習

<a id="ex-rfl4-a01"></a>
### RFL4-A01 平坦計量の引き戻し

- Level: A

Euclid 平面で $\phi(x,y)=(2x+y,y)$ とする。引き戻し計量の行列、正定値性、Ricci 曲率を確認せよ。

<!-- solution-start -->
逆写像は $(u,v)\mapsto((u-v)/2,v)$ で滑らかです。$du=2dx+dy$、$dv=dy$ より

$$
\phi^*g=4dx^2+4dx\,dy+2dy^2,\qquad
G=\begin{pmatrix}4&2\\2&2\end{pmatrix}.
$$

非零ベクトル $(a,b)$ に対し二次形式は $(2a+b)^2+b^2$ で、零なら $b=0$、さらに $a=0$ となるため正です。元の計量は平坦であり、[微分同相共変性](#prop-rfl4-ricci-naturality)から Ricci 曲率は零です。行列が定数なので Christoffel 係数が零となることでも確認できます。
<!-- solution-end -->

<a id="ex-rfl4-a02"></a>
### RFL4-A02 膨張とせん断の変分

- Level: A

Euclid 平面で $X=(2x+y)\partial_x-y\partial_y$ とする。$\mathcal L_Xg$ の行列を求めよ。

<!-- solution-start -->
Euclid 計量では $X_1=2x+y$、$X_2=-y$ です。四つの一階微分は $\partial_xX_1=2$、$\partial_yX_1=1$、$\partial_xX_2=0$、$\partial_yX_2=-1$ です。[微分同相に沿う計量の変分](#prop-rfl4-metric-lie-variation)から

$$
\mathcal L_Xg=\begin{pmatrix}4&1\\1&-2\end{pmatrix}.
$$

対角成分には同じ微分が二回現れ、非対角成分には異なる微分の和が現れます。
<!-- solution-end -->

<a id="ex-rfl4-a03"></a>
### RFL4-A03 定数倍の変分

- Level: A

任意の Riemann 計量 $g$ について $h=3g$ とする。$DF_g[h]$ を求め、曲率の縮約からも確認せよ。

<!-- solution-start -->
計量両立性から $\nabla h=3\nabla g=0$ で、トレースも $3n$ という定数です。[線形化の式](#prop-rfl4-linearization)の四項は全て零です。別に $g_s=(1+3s)g$ とおくと $s>-1/3$ で正定値です。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel)では逆計量の倍率 $(1+3s)^{-1}$ と空間微分の倍率 $1+3s$ が相殺し、接続も $R^a{}_{iaj}$ も変化しません。従って Ricci の微分は零です。
<!-- solution-end -->

<a id="ex-rfl4-a04"></a>
### RFL4-A04 二次元の主記号

- Level: A

Euclid 平面で $\xi=(2,0)$、$H=\begin{pmatrix}3&1\\1&-2\end{pmatrix}$ とする。$S_g(\xi)H$ と核成分を求めよ。

<!-- solution-start -->
$q=4$、$T=(-2)$ です。[Ricci フロー線形化の主記号と核](#thm-rfl4-symbol)のブロック表示から

$$
S_g(\xi)H=-4\begin{pmatrix}-2&0\\0&-2\end{pmatrix}
=\begin{pmatrix}8&0\\0&8\end{pmatrix}.
$$

固有値 $-4$ の成分は $\operatorname{diag}(-2,-2)$ なので、これを元の行列から引けば核成分は

$$
K=\begin{pmatrix}5&1\\1&0\end{pmatrix}.
$$

実際、下右成分が零なので $S_g(\xi)K=0$ です。
<!-- solution-end -->

<a id="ex-rfl4-b01"></a>
### RFL4-B01 任意の方向のゲージ振幅

- Level: B

Euclid 平面で $\xi=(1,2)$、$v=(3,-1)$ とする。$H_{ij}=\xi_i v_j+\xi_j v_i$ を求め、主記号の一般式で核に属することを確認せよ。

<!-- solution-start -->
二つの外積を足すと

$$
H=\begin{pmatrix}6&5\\5&-4\end{pmatrix}.
$$

$q=5$、$\operatorname{tr}H=2$、$H\xi=(16,-3)^T$ です。[主記号の一般式](#thm-rfl4-symbol)の四項を行列で書くと

$$
S_g(\xi)H=-5H-2\xi\xi^T+\xi(H\xi)^T+(H\xi)\xi^T.
$$

最初の二項の和は

$$
\begin{pmatrix}-30&-25\\-25&20\end{pmatrix}
+\begin{pmatrix}-2&-4\\-4&-8\end{pmatrix}
=\begin{pmatrix}-32&-29\\-29&12\end{pmatrix}.
$$

最後の二項の和は

$$
\begin{pmatrix}16&-3\\32&-6\end{pmatrix}
+\begin{pmatrix}16&32\\-3&-6\end{pmatrix}
=\begin{pmatrix}32&29\\29&-12\end{pmatrix}.
$$

足せば零行列です。座標軸に沿わない振動でも退化が生じます。
<!-- solution-end -->

<a id="ex-rfl4-b02"></a>
### RFL4-B02 共形方向と次元

- Level: B

一点の任意の Riemann 計量で $H=fg$（$f$ は実数）とする。非零 $\xi$ に対する主記号を求め、$n=2$ のときとの違いを説明せよ。

<!-- solution-start -->
$\operatorname{tr}_g H=nf$、$\xi^a H_{aj}=f\xi_j$ です。[主記号の一般式](#thm-rfl4-symbol)へ代入すると

$$
S_g(\xi)(fg)=-qfg+(2-n)f\,\xi\otimes\xi.
$$

$n=2$ では第二項が消えるので、$fg$ は $f\ne0$ なら固有値 $-q$ の固有方向です。$n>2$ で $f\ne0$ なら、$\xi$ に直交する非零ベクトルへの評価から固有値候補は $-q$ ですが、$\xi$ の双対ベクトルへの評価には第二項が残ります。従って固有方向ではありません。$f=0$ は零テンソルです。
<!-- solution-end -->

<a id="ex-rfl4-b03"></a>
### RFL4-B03 時間依存座標変換は別の方程式

- Level: B

平坦計量 $g=dx^2+dy^2$ を時間一定の Ricci フロー解とする。$\phi_t(x,y)=(x+ty,y)$ による引き戻しは Ricci フロー解か。

<!-- solution-start -->
逆写像は $(u,v)\mapsto(u-tv,v)$ で、全ての時刻で微分同相です。

$$
\widetilde g(t)=(dx+t\,dy)^2+dy^2.
$$

任意の非零 $(a,b)$ に対して $(a+tb)^2+b^2>0$ です。[微分同相共変性](#prop-rfl4-ricci-naturality)の曲率の等式を各時刻で使えば $\operatorname{Ric}(\widetilde g)=0$ です。しかし時間微分は

$$
\partial_t\widetilde g
=\begin{pmatrix}0&1\\1&2t\end{pmatrix}
$$

で零ではありません。従って Ricci フロー解ではありません。生成ベクトル場は $X_t=y\partial_x$ であり、$\mathcal L_Xg$ の成分は非対角が1、対角が0です。これを $d\phi_t=\begin{pmatrix}1&t\\0&1\end{pmatrix}$ で引き戻すと

$$
\begin{pmatrix}1&0\\t&1\end{pmatrix}
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\begin{pmatrix}1&t\\0&1\end{pmatrix}
=\begin{pmatrix}0&1\\1&2t\end{pmatrix}.
$$

時間依存の引き戻し公式の追加項と一致します。
<!-- solution-end -->

<a id="ex-rfl4-c01"></a>
### RFL4-C01 退化した線形発展を解く

- Level: C

Euclid 三次元空間で波数 $\xi=(k,0,0)$、$k\ne0$ の実振動 $h(t,x)=H(t)\cos(kx^1)$ を考える。平坦背景での線形化方程式 $\partial_t h=DF_g[h]$ に対し、初期振幅

$$
H_0=\begin{pmatrix}4&2&-1\\2&1&3\\-1&3&2\end{pmatrix}
$$

から $H(t)$ を求めよ。また消えない成分が実際にベクトル場から生じることを確認せよ。

<!-- solution-start -->
平坦背景なので接続係数は零で、線形化は二階偏微分だけです。$\cos(kx^1)$ の二階微分は $-k^2\cos(kx^1)$、他の方向の微分は零です。従って [Ricci フロー線形化の主記号と核](#thm-rfl4-symbol)を用いると振幅の方程式は $H'=S_g(\xi)H$ です。余弦が1になる点で両辺を比較すれば振幅の等式が従います。

下右ブロックは

$$
T_0=\begin{pmatrix}1&3\\3&2\end{pmatrix},
\qquad \operatorname{tr}T_0=3.
$$

よって直和分解は

$$
K_0=\begin{pmatrix}1&2&-1\\2&0&0\\-1&0&0\end{pmatrix},
\qquad
E_0=\begin{pmatrix}3&0&0\\0&1&3\\0&3&2\end{pmatrix}.
$$

$K_0$ の下右ブロックは零、$E_0$ の第一対角成分は下右ブロックのトレースです。従って $S_g(\xi)K_0=0$、$S_g(\xi)E_0=-k^2 E_0$ です。

各成分の時間発展は $K'=0$、$E'=-k^2 E$ なので

$$
H(t)=K_0+e^{-k^2t}E_0.
$$

$t=0$ では $K_0+E_0=H_0$、微分は $-k^2 e^{-k^2t}E_0$ で主記号を適用した結果と一致します。$t\to\infty$ で $k^2>0$ により $H(t)\to K_0$ です。

ベクトル場を $X_j=v_j\sin(kx^1)$ とし、

$$
v=(1/(2k),\,2/k,\,-1/k)
$$

と選びます。[微分同相に沿う計量の変分](#prop-rfl4-metric-lie-variation)から第一対角成分は $2kv_1\cos(kx^1)=\cos(kx^1)$、混合成分は $kv_2\cos(kx^1)=2\cos(kx^1)$ と $kv_3\cos(kx^1)=-\cos(kx^1)$、残りの成分は零です。従って $\mathcal L_Xg=K_0\cos(kx^1)$ であり、減衰しない振動は座標変換の方向です。この結論は平坦背景の線形化についてのものであり、非線形解の大域存在を示すものではありません。
<!-- solution-end -->

## 8. 次講への接続

曲率の自然な変換則から、計量の最高階作用素が座標変換の方向を消してしまうことを確認しました。次の RFL5 では背景接続との差を使い、追加する Lie 微分によって主記号を熱方程式型へ変える DeTurck の方法を学びます。
