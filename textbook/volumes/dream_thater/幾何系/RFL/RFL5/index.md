# RFL5 DeTurck trick・strict parabolicity

## 1. 座標の自由度を方程式に組み込む

[前講の主記号と核](../RFL4/index.md#thm-rfl4-symbol)では、Ricci フローの計量の変化に減衰しないゲージ方向が現れました。これは座標変換に由来する自由度です。曲率を変えずにこの方向を制御できれば、計量の方程式を成分ごとの熱方程式に近づけられます。

以下、境界のない滑らかな $n$ 次元多様体 $M$（$n\ge2$）上で、滑らかな時間依存の Riemann 計量 $g$ と時間に依存しない滑らかな Riemann 計量 $\bar g$ を考えます。$\bar g$ は座標の基準を与える背景計量です。

両者の [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) を $\nabla,\bar\nabla$、[Christoffel 係数](../../GEO/GEO13/index.md#def-geo13-christoffel) を $\Gamma^k_{ij},\bar\Gamma^k_{ij}$ とします。

固定座標 $(x^1,\ldots,x^n)$ で $\partial_i=\partial/\partial x^i$ とし とします。計量の成分と逆行列は次の記号で表します。

$
g_{ij}=g(\partial_i,\partial_j),\qquad (g^{ij})=(g_{ij})^{-1}.
$

上下に繰り返す添字は $1$ から $n$ まで和を取り、$\partial_t$ は空間座標を固定した時間微分を表します。

同じ計量でも座標を変えれば接続係数の数値は変わります。しかし、二つの接続の差なら幾何学的な量になります。その差を逆計量で縮約すると、計量の一階微分を含むベクトル場が得られます。これを時間依存の座標変換に用いるのが DeTurck の方法です。

## 2. 背景接続との差を縮約する

[二つの接続の差はテンソル場](../../GEO/GEO13/index.md#prop-geo13-connection-difference)です。$A(U,V)=\nabla_U V-\bar\nabla_U V$ は二つのベクトルを入力してベクトルを返すテンソルです。成分 $A^k_{ij}$ の下二添字を $g^{-1}$ で縮約すれば、上添字だけが残ります。

<a id="def-rfl5-deturck-vector"></a>

<!-- formal-statement-start -->
> **定義（DeTurck ベクトル場）**
>
> 滑らかな Riemann 計量 $g,\bar g$ に対し、その Levi-Civita 接続係数を同じ座標で表す。背景計量 $\bar g$ に関する DeTurck ベクトル場 $W(g,\bar g)$ を

$$
W^k=g^{ab}(\Gamma^k_{ab}-\bar\Gamma^k_{ab})
$$

> によって定める。縮約に使う逆計量は発展する側の $g^{-1}$ である。
<!-- formal-statement-end -->

接続差はテンソルであり、逆計量もテンソルなので、この縮約は座標変換に対してベクトルの変換則を満たします。

<!-- definition-example-start: def-rfl5-deturck-vector -->
**定義の確認**：平面の座標 $(x,y)$ で $g=e^{2x}dx^2+dy^2$、$\bar g=dx^2+dy^2$ とします。$g$ の二次形式は $e^{2x}u^2+v^2$ で非零ベクトルに対して正、背景も正定値です。

[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel)に $g_{11}=e^{2x}$、$g_{22}=1$、$g_{12}=0$ を代入します。座標基底で計量の成分行列は $\operatorname{diag}(e^{2x},1)$ です。逆行列は $\operatorname{diag}(e^{-2x},1)$ なので、$g^{11}=e^{-2x}$、$g^{22}=1$、$g^{12}=g^{21}=0$ です。Christoffel 係数の唯一の非零成分は

$$
\Gamma^1_{11}=\tfrac12 e^{-2x}\partial_x e^{2x}=1.
$$

他の成分は $y$ 微分、定数成分の微分、非対角成分の微分だけが寄与し得るため零です。背景の係数もすべて零です。定義の縮約をこの座標で展開すると

$$
W^k=e^{-2x}(\Gamma^k_{11}-\bar\Gamma^k_{11})
+(\Gamma^k_{22}-\bar\Gamma^k_{22}).
$$

従って $W^1=e^{-2x}$、$W^2=0$ となり、$W=e^{-2x}\partial_x$ は滑らかなベクトル場です。特に同じ座標で $g=\bar g$ とすれば接続差は零、$W=0$ です。
<!-- definition-example-end -->

以後、$W$ はこの符号で固定します。文献によっては接続差の順序を逆にすることがあるので、方程式に加える Lie 微分の符号と組にして読む必要があります。

## 3. Lie 微分を加えた方程式

前講の [微分同相に沿う計量の変分](../RFL4/index.md#prop-rfl4-metric-lie-variation)によると、ベクトル場 $X$ が作る無限小の座標変換は $\mathcal L_Xg$ です。$W$ は $g$ の一階微分を含むので、$\mathcal L_Wg$ には計量の二階微分が現れます。これを [Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) の右辺に加えて余分な二階微分項を相殺します。以下、$\operatorname{Ric}(g)$ は [Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) を表します。

<a id="def-rfl5-ricci-deturck"></a>

<!-- formal-statement-start -->
> **定義（Ricci–DeTurck フロー）**
>
> 固定した滑らかな背景 Riemann 計量 $\bar g$ と初期 Riemann 計量 $g_0$ に対し、滑らかな Riemann 計量族 $g(t)$ が

$$
\partial_tg=-2\operatorname{Ric}(g)+\mathcal L_{W(g,\bar g)}g,
\qquad g(0)=g_0
$$

> を満たすとき、Ricci–DeTurck フローの解という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl5-ricci-deturck -->
**定義の確認**：$\mathbb R^n$ で $g_0=\bar g=\sum_i(dx^i)^2$ とし、$g(t)=g_0$ と置きます。成分が定数なので接続係数は零、その微分と積で作る曲率も零です。$W=0$ なので Lie 微分も零です。左辺の時間微分も零で初期値が一致し、全時刻で正定値です。従って解です。
<!-- definition-example-end -->

Ricci–DeTurck 方程式が熱方程式型であることを、まず一点での線形化から示します。前講の [Fourier 規約の主記号](../RFL4/index.md#def-rfl4-fourier-symbol) では、二階微分を $-\xi_a\xi_b$ に置き換えました。$\xi=\xi_a dx^a$ は点 $p$ の共変ベクトル、$|\xi|_g^2=g^{ab}\xi_a\xi_b$ は逆計量による長さの二乗です。$H$ は点 $p$ の対称2共変テンソル（計量変分の振幅）を表します。熱方程式の記号は $-|\xi|_g^2$ 倍です。全ての振幅がこの係数で減衰すれば、ゲージ方向だけが残ることはありません。

<a id="thm-rfl5-strict-parabolic"></a>

<!-- formal-statement-start -->
> **定理（Ricci–DeTurck 作用素の主部）**
>
> 滑らかな正定値計量 $g,\bar g$ に対し、$\bar g$ を固定して Ricci–DeTurck 方程式の右辺を $g$ について線形化する。点 $p$ の実共変ベクトル $\xi$ に対する Fourier 規約の主記号は、対称2共変テンソル $H$ 上で

$$
S^{D}_g(\xi)H=-g^{ab}\xi_a\xi_b H
$$

> である。また任意の固定座標における非線形作用素の成分は

$$
g^{ab}\partial_a\partial_b g_{ij}
+Q_{ij}(g,\partial g,\bar g,\partial\bar g,\partial^2\bar g)
$$

> と書ける。$Q$ は正定値計量の領域で滑らかであり、未知計量 $g$ の二階微分を含まない。
<!-- formal-statement-end -->

鍵は $W$ の変分の一階部分です。その Lie 微分を二階部分まで計算すると、前講で現れたトレースと発散の項を相殺します。

<!-- proof-start -->
### 証明

滑らかな対称2共変テンソル $h$ について $g_s=g+sh$ とし、局所的に $s$ を十分小さくして正定値を保ちます。任意の計量に依存する量 $B(g)$ について、背景と空間座標を固定した変分を

$$
DB_g[h]=\left.\frac{d}{ds}B(g_s)\right|_{s=0}
$$

と書きます。この $s$ は発展時刻 $t$ ではありません。$A^k_{ab}=\Gamma^k_{ab}-\bar\Gamma^k_{ab}$ と書きます。背景接続は固定されているので

$$
DW_g[h]^k=-h^{ab}A^k_{ab}
+g^{ab}D\Gamma_g[h]^k_{ab}.
$$

第一項は [Riemann 逆計量の時間微分](../RFL2/index.md#prop-rfl2-inverse-variation) のパラメータを $t$ から $s$ に替えたものです。$h^{ab}=g^{ai}g^{bj}h_{ij}$ は計量で添字を上げた変分であり、$h$ の逆行列ではありません。第二項へ [Riemann 計量族の接続変分](../RFL2/index.md#prop-rfl2-connection-variation) を代入します。

$$
g^{ab}D\Gamma_g[h]^k_{ab}
=\tfrac12 g^{ab}g^{k\ell}
(\nabla_a h_{b\ell}+\nabla_b h_{a\ell}-\nabla_\ell h_{ab}).
$$

[Ricci フロー作用素の線形化](../RFL4/index.md#prop-rfl4-linearization) と同じく $\nabla^a=g^{ab}\nabla_b$、$\operatorname{tr}_g h=g^{ab}h_{ab}$ と書きます。$a,b$ の交換で最初の二項は等しく、[計量両立性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility) から $\nabla_j g^{ab}=0$ です。$g_{jk}g^{k\ell}=\delta_j^\ell$ を使うと、

$$
\begin{gathered}
g_{jk}g^{ab}D\Gamma_g[h]^k_{ab}\\
=g^{ab}\nabla_a h_{bj}-\tfrac12 g^{ab}\nabla_j h_{ab}\\
=\nabla^a h_{aj}-\tfrac12\nabla_j\operatorname{tr}_g h.
\end{gathered}
$$

よって

$$
g_{jk}DW_g[h]^k
=\nabla^a h_{aj}-\tfrac12\nabla_j\operatorname{tr}_g h
-g_{jk}h^{ab}A^k_{ab}.
$$

最後の項は $h$ の零階項です。次に Lie 微分はベクトル場と計量のそれぞれについて線形なので、積の微分から

$$
D(\mathcal L_{W(g,\bar g)}g)[h]
=\mathcal L_{DW_g[h]}g+\mathcal L_Wh.
$$

右辺第二項は $h$ の一階以下です。[微分同相に沿う計量の変分](../RFL4/index.md#prop-rfl4-metric-lie-variation) を右辺第一項へ適用します。二階部分は

$$
\begin{gathered}
\nabla_i\nabla^a h_{aj}+\nabla_j\nabla^a h_{ai}\\
-\tfrac12(\nabla_i\nabla_j+\nabla_j\nabla_i)\operatorname{tr}_g h.
\end{gathered}
$$

[Ricci フロー作用素の線形化](../RFL4/index.md#prop-rfl4-linearization) の二階部分を加えます。最高階のみを見るので、共変微分の順序の違いは無視できます。実際、二階共変微分の最高階部分は二階偏微分であり、滑らかな $h$ では偏微分が交換します。主部だけを表す等号を $\equiv_2$ と書きます（差は $h$ の一階以下）。$F(g)=-2\operatorname{Ric}(g)$ とすると、前講の線形化から

$$
\begin{gathered}
(DF_g[h])_{ij}\equiv_2
g^{ab}\partial_a\partial_b h_{ij}\\
+\partial_j\partial_i(\operatorname{tr}_g h)
-\partial_i(\nabla^a h_{aj})
-\partial_j(\nabla^a h_{ai}).
\end{gathered}
$$

ここへ上の Lie 微分の変分を加えると、トレースの二階微分は係数 $1-1/2-1/2=0$、発散の微分はそれぞれ係数 $-1+1=0$ です。残るのは $\nabla^a\nabla_a h_{ij}$ の最高階部分だけです。

一点で係数を固定して [Fourier 規約の主記号](../RFL4/index.md#def-rfl4-fourier-symbol) を取ると、結論の $-g^{ab}\xi_a\xi_b H_{ij}$ が得られます。

非線形の式についても確認します。接続係数は $g^{-1}$ と $\partial g$ の積、曲率は接続係数の一階偏微分と二次積から作られます。従って $-2\operatorname{Ric}$ の二階微分への依存は線形で、係数は $g$ のみに依存します。$W$ は接続差と逆計量の積であり、

$$
(\mathcal L_Wg)_{ij}
=W^a\partial_a g_{ij}+g_{aj}\partial_i W^a+g_{ia}\partial_j W^a
$$

の最後の二項から生じる $\partial^2g$ も線形です。背景の微分は既知の係数に過ぎません。従って右辺を、未知の二階微分に線形な部分と残りに分けられます。

この線形部分の係数は、線形化して $h$ の二階微分に掛かる係数と一致します。係数そのものを変分しても $h$ の零階項しか生じないからです。任意の $\xi$ に対して主記号が一致するので、$\partial_a\partial_b$ の対称な係数は $g^{ab}$ 倍の恒等作用素です（二次形式の偏極、または $\xi=e_a,e_a+e_b$ の代入で係数を決定できます）。残りには未知の二階微分がありません。逆行列は正定値領域で滑らかなので、残りの $Q$ も滑らかです。
<!-- proof-end -->

## 4. 強い減衰と一様性

この方程式は未知計量の最高階微分に対して線形ですが、その係数は未知計量自身に依存します。これを準線形の形といいます。正定値性がある限り、どの非零波数でも $q=g^{ab}\xi_a\xi_b>0$ です。

ここで Fourier 規約の主記号の負定値性を定量化します。点の計量から誘導される対称テンソルの内積を $\langle H,K\rangle_g=g^{ia}g^{jb}H_{ij}K_{ab}$、ノルムを $\|H\|_g^2=\langle H,H\rangle_g$ と書きます。

<a id="def-rfl5-strict-parabolic"></a>

<!-- formal-statement-start -->
> **定義（Ricci–DeTurck 系の狭義放物性）**
>
> 二階発展系の Fourier 規約の主記号 $S_g(\xi)$ が、各点である $c>0$ に対して全ての共変ベクトル $\xi$ と対称テンソル $H$ について

$$
\langle S_g(\xi)H,H\rangle_g
\le -c|\xi|_g^2\|H\|_g^2
$$

> を満たすとき、ここでは狭義放物的とする。固定背景ノルムで同じ正の下界定数を対象領域全体に選べる場合を一様な評価と区別して扱う。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl5-strict-parabolic -->
**定義の確認**：[Ricci–DeTurck 作用素の主部](#thm-rfl5-strict-parabolic)より $S^D_g(\xi)H=-qH$ なので、左辺は $-q\|H\|_g^2$ です。$q=|\xi|_g^2$ だから $c=1$ で全ての $\xi,H$ に対して等号が成立します。対照的に [前講の主記号の核](../RFL4/index.md#thm-rfl4-symbol)では、非零のゲージ振幅を代入すると左辺が零、右辺が厳密に負となり条件が破れます。
<!-- definition-example-end -->

固定した背景に対して一様な負定値評価を得るには、計量の一様な上側比較 $g\le M_0\bar g$ があれば十分です。係数の上界も得たい場合には下側比較も用います。たとえば接ベクトル上で $m\bar g\le g\le M_0\bar g$（$0<m\le M_0<\infty$）とします。これは任意の接ベクトル $v$ に対する二次形式の大小関係です。

$\bar g$ 正規直交基底で $g$ は実対称正定値行列であるため、正規直交固有基底 $e_i$ を選べます。その双対基底を $e^i$ とすると、$v=v^ie_i$、$\xi=\xi_ie^i$ に対して

$$
\begin{gathered}
\bar g(v,v)=\sum_i(v^i)^2,\qquad
g(v,v)=\sum_i\lambda_i(v^i)^2,\\
q=\sum_i\frac{\xi_i^2}{\lambda_i}.
\end{gathered}
$$

$v=e_i$ を比較式に代入すると $\lambda_i\in[m,M_0]$ です。逆計量の固有値は $1/\lambda_i$ なので

$$
M_0^{-1}|\xi|_{\bar g}^2\le q\le m^{-1}|\xi|_{\bar g}^2.
$$

主記号が恒等作用素の定数倍であるため、背景テンソル内積で測っても

$$
\langle S^D_g(\xi)H,H\rangle_{\bar g}
\le -M_0^{-1}|\xi|_{\bar g}^2\|H\|_{\bar g}^2.
$$

コンパクトな多様体上の滑らかな正定値計量族が閉時間区間に存在していれば、背景に対する最大・最小固有値が正の有限範囲に収まるのでこの比較ができます。しかしこの事実だけでは解が存在することを示していません。次講で初期値から解を構成する定理の仮定を確認します。

### 4.1 平坦背景での振幅

$g=\bar g=\delta$ で線形化すると接続差・接続係数が零です。曲率項の変分は前講の偏微分式そのものになり、$DW$ も一階偏微分だけです。従って相殺後には低階項が残らず、線形化した方程式は $\partial_t h_{ij}=\sum_a\partial_a^2h_{ij}$ です。

固定した波数 $\xi$ に対し $h(t,x)=H(t)\cos(\xi_a x^a)$ とします。$H'=dH/dt$ は振幅の成分ごとの常微分です。空間微分では $H$ を固定し、時間微分では位相を固定するので、

$$
\begin{gathered}
\partial_t h=H'\cos(\xi_a x^a),\\
\sum_a\partial_a^2h=-|\xi|^2H\cos(\xi_a x^a).
\end{gathered}
$$

位相因子が恒等的に零ではないことから振幅は $H'=-|\xi|^2H$ を満たします。各成分に積分因子 $e^{|\xi|^2t}$ を掛ければその時間微分が零となるので、

$$
H(t)=e^{-|\xi|^2t}H(0).
$$

$\xi\ne0$ の全成分が減衰します。$\xi=0$ は空間的に定数の振幅であり、減衰しないのは通常の熱方程式と同じです。

## 5. 座標変換で元の方程式へ戻る

Ricci–DeTurck 方程式の解を得たとして、それは元の Ricci フローの解になるのでしょうか。直接には Lie 微分が余分にあります。そこで、計量を引き戻す写像の時間発展を、余分な項を打ち消すように選びます。$\dot\phi_t(x)=\partial_t\phi_t(x)$ は始点 $x$ を固定した曲線 $t\mapsto\phi_t(x)$ の速度で、$\phi_t(x)$ における接ベクトルです。$\phi_t^*g(t)$ は各時刻の空間微分 $d\phi_t$ による計量の引き戻しです。

<a id="thm-rfl5-pullback"></a>

<!-- formal-statement-start -->
> **定理（DeTurck 復元）**
>
> 滑らかな Ricci–DeTurck フローの解 $g(t)$ が与えられ、時間依存の滑らかな微分同相族 $\phi_t$ が同じ時間区間で

$$
\partial_t\phi_t=-W(g(t),\bar g)\circ\phi_t,
\qquad \phi_0=\mathrm{id}_M
$$

> を満たすとする。このとき $\widehat g(t)=\phi_t^*g(t)$ は初期値 $g_0$ の Ricci フローを満たす。
<!-- formal-statement-end -->

復元の流れは、まず固定した背景でRicci–DeTurck 方程式を解き、次に負のベクトル場の常微分方程式を解いて引き戻す、という順です。

$$
g_0
\xrightarrow{\text{Ricci–DeTurck 方程式}}g(t)
\xrightarrow{\phi_t^*,\ \dot\phi_t=-W\circ\phi_t}
\widehat g(t).
$$

<!-- proof-start -->
### 証明

引き戻しは各点で可逆な微分を用います。非零の接ベクトル $v$ について $d\phi_t(v)\ne0$ であり、

$$
\widehat g_x(t)(v,v)
=g_{\phi_t(x)}(t)(d\phi_t(v),d\phi_t(v))>0.
$$

従って $\widehat g$ は滑らかな正定値計量です。初期条件は $\phi_0=\mathrm{id}$ から $\widehat g(0)=g_0$ です。

時間依存の引き戻しについて、点 $x$ での成分は

$$
(\phi_t^*g(t))_{ij}(x)
=g_{ab}(t,\phi_t(x))\,\partial_i\phi_t^a(x)\partial_j\phi_t^b(x).
$$

$X_t=\dot\phi_t\circ\phi_t^{-1}$ と書くと、第一因子の時間微分には $\partial_t g_{ab}+X_t^c\partial_c g_{ab}$ が現れます。また $\dot\phi_t^a=X_t^a\circ\phi_t$ を空間微分すると

$$
\partial_t\partial_i\phi_t^a
=(\partial_cX_t^a)\circ\phi_t\,\partial_i\phi_t^c.
$$

$J_i^a=\partial_i\phi_t^a$ とおき、全ての $g,X_t$ とその微分を $\phi_t(x)$ で評価すると、三因子の積の微分は

$$
\begin{gathered}
\partial_t(\phi_t^*g(t))_{ij}\\
=(\partial_tg_{ab}+X_t^c\partial_c g_{ab})J_i^aJ_j^b\\
+g_{ab}(\partial_cX_t^a)J_i^cJ_j^b
+g_{ab}J_i^a(\partial_cX_t^b)J_j^c\\
=(\partial_t g_{ab}+X_t^c\partial_c g_{ab}
+g_{cb}\partial_aX_t^c+g_{ac}\partial_bX_t^c)J_i^aJ_j^b.
\end{gathered}
$$

最後の等号は和を取る添字を付け替えただけです。ここから、[Lie 微分の座標表示](../RFL4/index.md#prop-rfl4-metric-lie-variation)の三項が揃います。従って

$$
\partial_t(\phi_t^*g(t))
=\phi_t^*(\partial_tg+\mathcal L_{X_t}g).
$$

仮定から $X_t=-W$ です。Ricci–DeTurck 方程式を代入すれば

$$
\begin{gathered}
\partial_t\widehat g
=\phi_t^*(-2\operatorname{Ric}(g)+\mathcal L_Wg-\mathcal L_Wg)\\
=-2\phi_t^*\operatorname{Ric}(g).
\end{gathered}
$$

各時刻で [Ricci 曲率の微分同相共変性](../RFL4/index.md#prop-rfl4-ricci-naturality) を適用すると $\phi_t^*\operatorname{Ric}(g)=\operatorname{Ric}(\widehat g)$ です。よって元の Ricci フローの式を得ます。
<!-- proof-end -->

もし $\dot\phi_t=+W\circ\phi_t$ を選ぶと余分な項は消えず、引き戻しの内部に $2\mathcal L_Wg$ が残ります。背景の符号の約束と ODE の符号をセットで確認することが重要です。

復元定理はRicci–DeTurck 方程式の解と微分同相族が存在する場合の主張です。閉多様体での流れの構成は次講で扱います。非コンパクトな多様体では、点ごとの局所流れがあることから全多様体で同じ時間区間の微分同相があるとは直ちにはいえません。

## 6. 演習

<a id="ex-rfl5-a01"></a>
### RFL5-A01 定数計量と背景

- Level: A

$\mathbb R^2$ で $g=2dx^2+3dy^2$、$\bar g=dx^2+dy^2$ とする。$W$ を求め、時間一定の $g$ が Ricci–DeTurck フローの解であることを確認せよ。

<!-- solution-start -->
対角成分がともに正であるため正定値です。逆計量は $\operatorname{diag}(1/2,1/3)$ です。両計量は成分が定数であるため [Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) の全微分項は零です。[DeTurck ベクトル場](#def-rfl5-deturck-vector) は $W^k=g^{ab}(0-0)=0$ です。曲率も接続係数の微分と積がともに零となるので零です。従って [Ricci–DeTurck フロー](#def-rfl5-ricci-deturck) の右辺は零で、時間一定の左辺と一致します。
<!-- solution-end -->

<a id="ex-rfl5-a02"></a>
### RFL5-A02 非一定の背景

- Level: A

$\mathbb R^2$ で $g=dx^2+dy^2$、$\bar g=e^{2x}dx^2+dy^2$ とする。$W$ を計算せよ。

<!-- solution-start -->
二つの計量は正定値です。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) で $g$ の係数は全て零、背景では

$$
\bar\Gamma^1_{11}=\tfrac12 e^{-2x}(2e^{2x})=1
$$

だけが非零です。他の成分は $y$ 微分か定数成分の微分を含むため零です。[DeTurck ベクトル場](#def-rfl5-deturck-vector) の縮約は $g^{-1}$ を使うので $W^1=1(0-1)=-1$、$W^2=0$ です。従って $W=-\partial_x$ です。背景の逆計量で縮約して $-e^{-2x}$ とするのは誤りです。
<!-- solution-end -->

<a id="ex-rfl5-a03"></a>
### RFL5-A03 主記号の数値計算

- Level: A

一点で $g=\operatorname{diag}(2,8)$、$\xi=(2,4)$、$H=\begin{pmatrix}1&3\\3&-2\end{pmatrix}$ とする。$S_g^D(\xi)H$ を求めよ。

<!-- solution-start -->
逆計量は $\operatorname{diag}(1/2,1/8)$ です。従って $q=2^2/2+4^2/8=4$ です。[Ricci–DeTurck 作用素の主部](#thm-rfl5-strict-parabolic) の公式に代入すると

$$
S_g^D(\xi)H=-4H=\begin{pmatrix}-4&-12\\-12&8\end{pmatrix}.
$$

$H$ は非零で $\xi$ も非零です。記号の固有値は $-4$ であり、振幅のどの成分も零固有値に属しません。
<!-- solution-end -->

<a id="ex-rfl5-a04"></a>
### RFL5-A04 一様性の下界

- Level: A

背景正規直交基底で計量の全固有値が $[1/3,5]$ に入るとする。背景ノルムによる記号の負定値評価を求めよ。

<!-- solution-start -->
逆計量の固有値は $[1/5,3]$ に入ります。背景正規直交固有基底で $\xi$ を展開すると $q=\sum_i\xi_i^2/\lambda_i\ge |\xi|_{\bar g}^2/5$ です。[Ricci–DeTurck 作用素の主部](#thm-rfl5-strict-parabolic) より

$$
\langle S_g^D(\xi)H,H\rangle_{\bar g}
=-q\|H\|_{\bar g}^2
\le -\tfrac15|\xi|_{\bar g}^2\|H\|_{\bar g}^2.
$$

従って全点でこの固有値範囲が成立するなら一様な定数として $1/5$ を選べます。
<!-- solution-end -->

<a id="ex-rfl5-b01"></a>
### RFL5-B01 純ゲージ方向の減衰

- Level: B

Euclid 平面で $h=\mathcal L_X\delta$、$X=\sin(2x)\partial_y$ とする。元の Ricci フローと Ricci–DeTurck フローの線形化で、この初期変分がどう発展するか求めよ。

<!-- solution-start -->
[微分同相に沿う計量の変分](../RFL4/index.md#prop-rfl4-metric-lie-variation) より $h_{11}=h_{22}=0$、$h_{12}=h_{21}=2\cos(2x)$ です。$\xi=(2,0)$、振幅 $H_0=\begin{pmatrix}0&2\\2&0\end{pmatrix}$ は下右成分が零であり、[Ricci フロー線形化の主記号と核](../RFL4/index.md#thm-rfl4-symbol) によって核に属します。平坦背景の線形化には低階項がないので元のフローの振幅は $H'=0$、従って $H(t)=H_0$ です。

一方、[Ricci–DeTurck 作用素の主部](#thm-rfl5-strict-parabolic) に平坦背景を代入すると熱方程式型で、$q=4$ です。振幅は $H'=-4H$ を満たします。積分因子 $e^{4t}$ を掛けると $(e^{4t}H)'=0$ となり、

$$
H(t)=e^{-4t}H_0.
$$

同じ初期変分がRicci–DeTurck 方程式では減衰します。
<!-- solution-end -->

<a id="ex-rfl5-b02"></a>
### RFL5-B02 共形変分での相殺

- Level: B

Euclid $n$ 次元空間で $g_s=\delta+sf\delta$（局所的に正定値）、$\bar g=\delta$ とする。滑らかな関数 $f$ に対して $DW_\delta[f\delta]$ と Lie 微分の変分を求め、Ricci 項と合計せよ。

<!-- solution-start -->
平坦背景では接続差は零です。[Riemann 計量族の接続変分](../RFL2/index.md#prop-rfl2-connection-variation) に $h=f\delta$ を入れて縮約すると、

$$
\begin{gathered}
DW_\delta[h]^k
=\tfrac12\delta^{ab}\delta^{k\ell}
(\partial_a h_{b\ell}+\partial_b h_{a\ell}-\partial_\ell h_{ab})\\
=(1-n/2)\partial_k f.
\end{gathered}
$$

第一・第二項はそれぞれ $\partial_k f$、第三項は $-n\partial_k f$ を与えます。背景で $W=0$ なので $\mathcal L_Wh$ は零です。[微分同相に沿う計量の変分](../RFL4/index.md#prop-rfl4-metric-lie-variation) から残る変分は

$$
(D\mathcal L_Wg[h])_{ij}=(2-n)\partial_i\partial_j f.
$$

[Ricci フロー作用素の線形化](../RFL4/index.md#prop-rfl4-linearization) では、トレースは $nf$、発散は $\partial_j f$ です。従って

$$
DF_\delta[h]_{ij}=(\Delta f)\delta_{ij}+(n-2)\partial_i\partial_j f.
$$

二つを足せば Hessian の係数が $(2-n)+(n-2)=0$ となり、$(\Delta f)\delta_{ij}$ だけが残ります。$n=2$ ではこの共形変分に限ってもともと Hessian 項が零ですが、一般の変分では Lie 微分項が必要です。
<!-- solution-end -->

<a id="ex-rfl5-b03"></a>
### RFL5-B03 不正な符号

- Level: B

Ricci–DeTurck フローの右辺で $+\mathcal L_Wg$ を $-\mathcal L_Wg$ に置き換える。平坦背景で非零 $\xi$ の純ゲージ振幅 $H$ に対する主記号を求めよ。

<!-- solution-start -->
[前講の主記号と核](../RFL4/index.md#thm-rfl4-symbol) より Ricci 項の記号を $S$ とすれば純ゲージ振幅は $SH=0$ です。Lie 微分項の記号を $T$ と書くと [Ricci–DeTurck 作用素の主部](#thm-rfl5-strict-parabolic) より $S+T=-qI$ です。従って $TH=-qH-SH=-qH$ です。

符号を反転した作用素は $S-T$ となるので、

$$
(S-T)H=0-(-qH)=qH.
$$

$q>0$ であり、振幅は $H'=qH$、すなわち $H(t)=e^{qt}H(0)$ と増大します。従って符号の誤りは単に座標変換の呼び方の違いではなく、放物性を壊します。
<!-- solution-end -->

<a id="ex-rfl5-c01"></a>
### RFL5-C01 非自明な局所復元

- Level: C

時空間領域 $x+t<2$ で、$\bar g=dx^2+dy^2$、$g(t)=a(t,x)dx^2+dy^2$ を考える。ただし $a(t,x)=(4-2x-2t)^{-1}$ とする。$t\ge0$ の小さな時間と $x$ の原点近傍で次を確かめよ。

1. $g(t)$ は Ricci–DeTurck 方程式を満たす。
2. 負の DeTurck ベクトル場の流れを計算し、引き戻した計量が時間一定になることを示せ。

<!-- solution-start -->
分母が正の領域では $a>0$ で計量は正定値です。逆計量は $\operatorname{diag}(1/a,1)$ です。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) によれば非零になり得るのは

$$
\Gamma^1_{11}=\frac{\partial_x a}{2a}
$$

だけです。$y$ 方向の接続係数は全て零、残る係数は $y$ に依存しません。[曲率作用素](../../GEO/GEO16/index.md#def-geo16-curvature) は座標基底について $R(\partial_x,\partial_y)$ を調べれば足り、この二つのベクトルの括弧は零です。$\nabla_{\partial_y}\partial_x=\nabla_{\partial_x}\partial_y=\nabla_{\partial_y}\partial_y=0$ なので、$\partial_x,\partial_y$ のいずれを入力しても二重共変微分の差が零になります。特に $\nabla_{\partial_y}(\Gamma^1_{11}\partial_x)=0$ です。従って曲率、Ricci 曲率は零です。

背景の係数は零なので [DeTurck ベクトル場](#def-rfl5-deturck-vector) は

$$
W^1=\frac{\partial_x a}{2a^2},\qquad W^2=0.
$$

分母を微分すると $\partial_x a=2a^2$、$\partial_t a=2a^2$ です。よって $W=\partial_x$ は一定です。[微分同相に沿う計量の変分](../RFL4/index.md#prop-rfl4-metric-lie-variation) の座標表示から、$W$ の成分の微分が零なので $\mathcal L_Wg=(\partial_x a)dx^2$ です。これは $\partial_tg=(\partial_t a)dx^2$ と一致します。従ってRicci–DeTurck 方程式を満たします。

次に [DeTurck 復元](#thm-rfl5-pullback)  の ODE と初期条件は

$
\dot\phi_t^1=-1,\qquad\dot\phi_t^2=0,\qquad\phi_0(x,y)=(x,y).
$

積分して $\phi_t(x,y)=(x-t,y)$ となります。

例えば共通の定義域を $U=\{(x,y):|x|<1\}$、時間を $0\le t<1/2$ とすれば $g(t)$ は $U$ 上で定義されます。

始点を $V=\{(x,y):|x|<1/2\}$ に制限すると $\phi_t(V)\subset U$ です。逆写像は像 $\phi_t(V)$ 上で $(u,v)\mapsto(u+t,v)$ となり、時間ごとの微分同相 $V\to\phi_t(V)$ です。定理の引き戻しの計算はこの局所設定でも成り立ちます。

固定時刻の空間微分は $d(x-t)=dx$ です。引き戻した計量は

$$
\begin{gathered}
\phi_t^*g(t)=a(t,x-t)dx^2+dy^2\\
=\frac{dx^2}{4-2(x-t)-2t}+dy^2\\
=\frac{dx^2}{4-2x}+dy^2.
\end{gathered}
$$

これは初期計量と一致し時間一定です。曲率も零なので実際に Ricci フローを満たします。この例ではRicci–DeTurck 方程式で起きた変化が座標移動だけであり、負の流れによって消えました。ここでは共通の局所領域で計算しており、非コンパクト多様体での大域微分同相の存在を主張してはいません。
<!-- solution-end -->

## 7. 次講への接続

接続差から作るベクトル場で、Ricci フローの最高階の退化を取り除けました。Ricci–DeTurck 方程式の解が与えられれば、負のベクトル場の流れで元の方程式へ戻せます。次講 RFL6 では、正定値初期計量からRicci–DeTurck 方程式の短時間解を構成する準線形放物系の定理と、元の Ricci フローの一意性に必要な追加の論証を扱います。
