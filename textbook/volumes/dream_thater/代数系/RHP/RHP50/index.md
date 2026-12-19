# RHP50 素数窓の一シフト判定と疎な標本化

## 1. すべての点・すべてのシフトは必要か

[RHP31](../RHP31/index.md) では七つの会計条件から素数冪和の上界を取り出しました。ここでは Adriazola の [Paper 1（2026年12月11日版）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/Paper_1_Arithmetic_Criterion/sec6_arithmetic_bound.tex) が示す、各点で一つのシフトだけを選び、さらに点自体も疎にしてよいという解析的帰着を学びます。算術的な上界を作ることと、その上界から零点を排除することは別の仕事です。

[RHP4の原始文字の中心化平滑和](../RHP4/index.md#def-rhp4-centered-sum) の法1の場合を使います。[von Mangoldt関数](../../NT/NT8/index.md#def-nt8-von-mangoldt) $\Lambda(n)$、Euler定数 $\gamma$ に対し、法1の中心化平滑和を $G$ と書きます。実変数 $x\ge1$ に対し

$$
G(x)=\sum_{n\le x}\Lambda(n)(x/n-1)-x\log x+(1+\gamma)x .
$$

例えば $x=3$ では $n=2$ の項だけが非零で、$G(3)=(\log2)/2-3\log3+3(1+\gamma)$ です。目標はこの実数値関数の片側上界を得ることです。

## 2. 窓と標本点を選ぶ

大きな実数 $Y$ を起点とする区間 $[Y,Y^{3/2}]$ を窓と呼びます。窓内の有限な点列で、隣り合う点の差が点自身より小さい冪に抑えられるものを使います。

<a id="def-rhp50-window-mesh"></a>
<!-- formal-statement-start -->
> **定義（素数窓の疎メッシュ）**
>
> $Y>1,K>0,0<\kappa<1$ とする。有限列 $Y=x_0<x_1<\cdots<x_\nu=Y^{3/2}$ が
>
$$
x_{j+1}-x_j\le Kx_j^{1-\kappa}\quad(0\le j<\nu)
$$
>
> を満たすとき、定数 $K,\kappa$ の疎メッシュと呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp50-window-mesh -->
**定義の確認**。 $Y=16$、$K=1$、$\kappa=1/2$ なら $x_0=16$ として

$$
x_{j+1}=\min(x_j+\sqrt{x_j},64)
$$

と定めます。最初は $16,20,20+\sqrt{20},\ldots$ です。$16\le x_j<64$ の間は $\sqrt{x_j}>0$ なので、次の点は $x_j$ より大きく64以下です。終点に達しない増分は $\sqrt{x_j}\ge4$、終点で切った最後の増分は $0<64-x_j\le\sqrt{x_j}$ です。従って有限回で64に達したところで再帰を止めれば、両端・厳密な増加・間隔の三条件を満たします。
<!-- definition-example-end -->

各 $\varepsilon$ に対して $K,\kappa$ を先に固定し、その同じ定数で任意に大きな窓を取ります。窓ごとに $K$ を無制限に大きくすると、始点と終点だけの標本でも条件を満たしてしまいます。

## 3. 標本間の変化を零点の位置で抑える

[Chebyshevの素数冪和](../../NT/NT8/index.md#def-nt8-chebyshev-psi) $\psi(t)=\sum_{n\le t}\Lambda(n)$ とし、$\Theta$ をζの非自明零点の実部の上限とします。$\Theta$ は最大値である必要はなく、$1/2\le\Theta\le1$ です。

Paper 1 §2 は次の素数冪和の明示公式の帰結を使用します。

$$
|\psi(t)-t|\le A t^\Theta\log^2(2t)\quad(t\ge2).
$$

この評価の導出には、半整数での打切り明示公式と零点の単位高さ区間の計数を使います。

$z=\lfloor t\rfloor+1/2$ とすれば $\psi(z)=\psi(t)$ です。

高さ $T\asymp z$ までの各零点項は $z^\Theta/|\rho|$ 以下で、高さ $k$ から $k+1$ にある零点数が $O(\log(2+k))$ なので、和は $O(z^\Theta\log^2(2z))$ です。

実際、高さごとにまとめた和は

$$
\sum_{1\le k\le T}\frac{\log(2+k)}{k}=O(\log^2(2T))
$$

となります。

打切り誤差 $O(\log^2(2z))$ と $|z-t|\le1/2$ を足しても同じ上界です。明示公式と零点計数の原典は [Paper 1 §2](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/Paper_1_Arithmetic_Criterion/sec2_criterion.tex) の sampling-psi の引用先です。

<a id="prop-rhp50-mesh-propagation"></a>
<!-- formal-statement-start -->
> **命題（疎標本からの片側上界の伝播）**
>
> $G,\psi,\Theta$ を上記の平滑化した素数冪余項、素数冪和、非自明零点の実部の上限とする。
> $0<\theta<1$、$C>0$ とし、[素数窓の疎メッシュ](#def-rhp50-window-mesh) の各点で
>
$$
G(x_j)\le Cx_j^\theta
$$
>
> が成立すると仮定する。$C,K,\kappa$ は窓と独立とする。
> 上の明示公式の評価を仮定すれば、十分大きな $Y$ に対し、
> すべての $Y\le y\le Y^{3/2}$ で
>
$$
G(y)\le 2Cy^\theta+4AKy^{\Theta-\kappa}\log^2(2y)
$$
>
> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

$G$ の値を単に微分の一様上界で補間すると、ギャップの大きさそのものが誤差になります。$G(x)/x$ の微分を使えば、零点の位置に応じたさらに小さな誤差になります。

<!-- proof-start -->
### 証明

整数でない実数 $t$ では、近傍で和の添字集合が変わらないので有限和の各項を微分できます。$G'(t)=dG(t)/dt$ は $t$ に関する通常の導関数です。

$$
G'(t)=\sum_{n\le t}\frac{\Lambda(n)}n-\log t+\gamma .
$$

これに $t$ を掛け、$G(t)$ を引くと、共通の和と対数が消えて

$$
tG'(t)-G(t)=\psi(t)-t .
$$

各整数に達したときに新たに加わる項は零なので $G$ は連続です。$t>0$ で商の微分を取ると、整数でない点で

$$
\frac{d}{dt}\left(\frac{G(t)}t\right)
=\frac{tG'(t)-G(t)}{t^2}
=\frac{\psi(t)-t}{t^2}.
$$

$G(t)/t$ は連続で、有限区間内の整数で区切れば各小区間で微積分の基本定理が使えます。端点の値が相殺されるので $G(y)/y-G(u)/u$ が右辺の積分に等しくなります。両辺に $y>0$ を掛けると、$2\le u\le y$ に対し

$$
G(y)=\frac yuG(u)+y\int_u^y\frac{\psi(t)-t}{t^2}\,dt .
$$

$u$ を $y$ 以下の最後のメッシュ点とします。$y-u\le Ku^{1-\kappa}$、十分大きい $Y$ では $y/u\le2$ です。倍率は正なので片側上界を代入でき、

$$
\frac yuG(u)\le2Cu^\theta\le2Cy^\theta .
$$

積分には $t^{\Theta-2}\le u^{\Theta-2}$ と明示公式の評価を使います。

$$
\begin{aligned}
\left|y\int_u^y\frac{\psi(t)-t}{t^2}\,dt\right|
&\le Ay(y-u)u^{\Theta-2}\log^2(2y)\\
&\le AKyu^{\Theta-1-\kappa}\log^2(2y).
\end{aligned}
$$

$yu^{\Theta-1-\kappa}=y^{\Theta-\kappa}(y/u)^{1+\kappa-\Theta}$ です。指数は正で2以下なので $(y/u)^{1+\kappa-\Theta}\le4$ となり、主張を得ます。
<!-- proof-end -->

<a id="thm-rhp50-sparse-window"></a>
<!-- formal-statement-start -->
> **定理（疎メッシュ上の零点排除）**
>
> $0<\theta<1$ とする。固定定数 $C,K>0,0<\kappa<1$ を持つ疎メッシュが
> 任意に大きな窓 $[Y,Y^{3/2}]$ に存在し、そのすべての点で
>
$$
G(x_j)\le Cx_j^\theta
$$
>
> が成立すると仮定する。するとζのすべての非自明零点の実部は $\theta$ 以下である。
<!-- formal-statement-end -->

### 証明の見取り図

零点の実部の上限を $\Theta$ と置き、$\Theta>\theta$ なら窓全体に $\Theta$ より小さい指数の上界を作って矛盾させます。

<!-- proof-start -->
### 証明

$\Theta>\theta$ と仮定します。$\kappa>0$ だから $a=\max(\theta,\Theta-\kappa)<\Theta$ です。$a<\theta'<\theta''<\Theta$ と取れます。

[疎標本からの片側上界の伝播](#prop-rhp50-mesh-propagation) により、第一項の指数 $\theta$ と第二項の指数 $\Theta-\kappa$ はどちらも $\theta'$ 未満です。対数の冪は任意の正の冪より遅く増加するため、窓と独立な $C'$ に対して $G(y)\le C'y^{\theta'}$ となります。

さらに十分大きな $Y$ では $C'\le Y^{\theta''-\theta'}$ です。従って同じ窓全体で $G(y)\le y^{\theta''}$ です。[区間版の片側零点不存在判定](../RHP4/index.md#thm-rhp4-interval-landau) を指数 $\theta''<\Theta\le1$ で適用すると、すべての零点の実部は $\theta''$ 以下となり、上限の定義に矛盾します。
<!-- proof-end -->

## 4. 一シフトの算術仮定

窓を覆う $[U,U^J]$ で、補助素数 $q,d$ を一度だけ選びます。Paper 1 §4 の条件は、$q\equiv3\pmod8$、$d\equiv7\pmod{16}$、$d\equiv-1\pmod q$ と、三つの非主文字の中心化和についての上界および大引数での一様評価です。$q=3,d=23$ は合同式を満たしますが、それだけで解析的評価まで成立するとは限りません。

各メッシュ点 $x$ では、$b=\exp(x^\varepsilon)$、$Z=\exp(x^{\varepsilon/3})$、$n$ を $x^{2+8\varepsilon}$ 以上の最小の2冪とします。$H$ を位数 $n$ の円分方向の有限群（加法で表記）、$T_2\subset H$ を厚い節点に対応する集合、$\delta_2=|T_2|/n\ge x^{-\varepsilon}$ をその割合とし、重み集合 $T\subset H$ の大きさを $N_T$ とします。$T_2+s=\{h+s:h\in T_2\}$ は平行移動です。Paper 1 §5 の重み条件は、すべての $s\in H$ で $|T\cap(T_2+s)|$ が $N_T\delta_2$ に近くなることと、$n/N_T\le2x^{\varepsilon/8}$ です。

シフト $u_0\in H$ ごとに節点の厚い部分を移動させます。重み $a_t$ は $|a_t/b-x|\le1/x$、厚い節点 $w$ は $b\le w\le b(1+x^{-2})$、薄い節点は $0<w\le2xb/Z$ を満たすものとします。厚い点では比 $a_t/w$ が $x$ に近くなり、薄い点では大引数評価を使えます。

例えば $x=10$、$a_t=10b$、厚い節点 $w=b$ なら比は10であり、薄い節点 $w=10b/Z$ なら比は $Z$ です。同じ $a_t$ が両方の比に使われることが必要です。

同じシフト・同じ重みと節点から求める超過量を $D_{u_0}=\sum_{j,t} S_{jt}-\mathcal M$ とします。[七条件の会計不等式](../RHP31/index.md#thm-rhp31-accounting) により、七つの誤差を同じデータで実現できれば

$$
D_{u_0}\le e_1+e_2+e_3+e_4+e_5+Ae_6+e_7,\qquad A=\sum_t a_t .
$$

$e_6$ だけは対数の誤差であり、係数 $A$ を掛ける必要があります。任意の小さい $\varepsilon>0$ に対し、$J,K,\kappa$ を先に固定し、任意に大きな窓ごとに同じ素数対を取り、各メッシュ点で許容データの中に一つの $u_0$ が存在して

$$
D_{u_0}\le x^{5\varepsilon}\mathcal B,\qquad
\mathcal B=N_Txb(1+m^2/k)+2nm^2bx^\varepsilon
$$

となることが Hypothesis 6.1 の算術的入力です。$m$ は持上げ回数、$k$ は最初の二次空間の正指数です。規格化のため、同じ許容データは次の尺度条件も満たすものとします。

$$
x^{1/2-\varepsilon}\le m\le x^{1/2+\varepsilon/2},
\qquad k\ge xm .
$$

この条件を含めて一シフトの算術仮定と呼びます。これは各点の全シフトで上界を要求していませんが、七条件を別々のシフトで満たすだけでも不十分です。[同一許容データと鎖のブロック長](../RHP35/index.md#prop-rhp35-uniform-conjunction) の量化順を保持します。

## 5. 規格化と零点への接続

$Q=N_Tmb\delta_2/2>0$ とします。Paper 1 §5 の Proposition 5.2（原稿の prop:one-shift）では、有限群上の指標のFourier反転で得る関数 $F_x$ に対して

$$
\frac{D_{u_0}}Q=4\sum_{h\in H}F_x(1,0,h)+o(1)
$$

と評価します。$F_x$ は位数 $4n$ の群 $\mathcal G=(\mathbb Z/2)^2\times H$ 上の関数です。

$G_\chi(x)$ は [原始文字の中心化平滑和](../RHP4/index.md#def-rhp4-centered-sum) に対応する指標ごとの係数で、主文字の係数が $G(x)$ です。

指標のFourier反転では $F_x(g)$ を指標係数と逆指標 $\overline{\chi(g)}$ の積の和を $4n$ で割って表します。

$H$ 上の非自明な指標 $\xi$ に対し $\xi(h_0)\ne1$ となる $h_0\in H$ を取ると、平行移動で $\sum_h\xi(h)=\xi(h_0)\sum_h\xi(h)$ となるので和は零です。

自明な指標では和は $n$ です。従って $h$ について和を取って4倍すると、$4n$ の分母と $4n$ の因子が相殺されます。

残る四つは $1,\chi_{-q},\chi_{-d},\chi_{-q}\chi_{-d}$ で、第一成分が1の点では $\chi_{-d}$ を含むものだけが負になります。従って

$$
4\sum_h F_x(1,0,h)=G(x)+G_{\chi_{-q}}(x)-G_{\chi_{-d}}(x)-G_{\chi_{-q}\chi_{-d}}(x).
$$

三つの中心化和の絶対値をそれぞれ $x^{1/2+\varepsilon}$ 以下に抑えれば

$$
G(x)\le D_{u_0}/Q+3x^{1/2+\varepsilon}+o(1).
$$

$o(1)$ が窓・点・シフトについて一様であることが重要です。原稿 §5 の証明では $K_v(g)=F_v(g)/v$ とし、群の元 $g$ を固定して正の実変数 $v$ で微分した $K'_v(g)=\partial K_v(g)/\partial v$ について $\sum_g|K'_v(g)|\ll1/v$ を使います。$\|K_v\|_1=\sum_{g\in\mathcal G}|K_v(g)|$ と書きます。厚い節点では、$a_t/b\in[x-1/x,x+1/x]$、$w/b\in[1,1+x^{-2}]$ なので

$$
\frac{x-1/x}{1+x^{-2}}\le\frac{a_t}{w}\le x+1/x .
$$

左端は $x-2/x$ 以上です。従って $v$ の変化幅は $2/x$ 以下で、導関数の和の評価をこの範囲で積分すると変化は $O(x^{-2})$ です。薄い点では $a_t/w\ge Z(1-x^{-2})/2\ge Z/3$（$x\ge2$）なので大引数評価 $\omega=\exp(-x^{\varepsilon/8})$ を使えます。これらを $Q$ で割った費用は

$$
O\left(\delta_2^{-1}\{2nx\omega+x^{-1}+x^{-1}\|K_x\|_1\}\right)=o(1)
$$

です。ここで $\|K_x\|_1\ll1+\log Z$、$n<2x^{2+8\varepsilon}$、$\varepsilon<1/52$ を使います。重み集合の平行移動ごとの計数誤差も別途一様に抑えます。具体的に $C_s=|T\cap(T_2+s)|$ と置きます。原稿では選択確率 $p_*=x^{-\varepsilon/8}$、$N_2=|T_2|$ に対して

$$
\eta=\sqrt{\frac{12\log n}{p_*N_2}},\qquad
\left|\frac{C_s}{N_T\delta_2}-1\right|\le4\eta
$$

となる集合を選びます（$\eta$ は原稿で $\kappa$ と書く計数誤差であり、メッシュの $\kappa$ とは別です）。独立に確率 $p_*$ で重みを選ぶと各 $C_s$ の平均は $p_*N_2$ です。二項分布のChernoff上界と $n$ 個のシフトについての和から、平均からの相対誤差が $\eta$ を超える確率は合計 $2n\exp(-\eta^2p_*N_2/3)=2n^{-3}<1$ です。各重みがちょうど $N_2$ 回数えられるので $n^{-1}\sum_s C_s=N_T\delta_2$。従って両方が平均の $(1\pm\eta)$ の範囲にあれば、比の誤差は $2\eta/(1-\eta)\le4\eta$ です。

厚い点から生じる規格化後の式は

$$
4\sum_{h\in H}\frac{C_{u_0-h}}{N_T\delta_2}F_x(1,0,h).
$$

各 $h$ に対して厚い点に移る重みの個数が $C_{u_0-h}$、持上げ回数が $m$、各重みの係数が $2b$ であり、$2bm/Q=4/(N_T\delta_2)$ となるためです。比を1に変える誤差は $16\eta x\|K_x\|_1$ 以下です。$p_*N_2=x^{-\varepsilon/8}n\delta_2\ge x^{-\varepsilon/8}x^{2+8\varepsilon}x^{-\varepsilon}=x^{2+55\varepsilon/8}$ より

$$
\eta x\|K_x\|_1
=O\left(\sqrt{\log x}\,x^{-55\varepsilon/16+\varepsilon/3}\right)=o(1).
$$

こうして一つのシフトについての式が全シフトに一様な誤差で得られます。補助素数の選択と重み集合の存在の証明は [§4](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/Paper_1_Arithmetic_Criterion/sec4_auxiliary_field.tex) と [§5](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/Paper_1_Arithmetic_Criterion/sec5_weights.tex) に依存します。

<a id="prop-rhp50-one-shift-budget"></a>
<!-- formal-statement-start -->
> **命題（一シフト誤差の平方根尺度）**
>
> $x\ge1,0<\varepsilon<1/52$、$m,k,n,N_T,b,\delta_2>0$ とし、
>
$$
x^{1/2-\varepsilon}\le m\le x^{1/2+\varepsilon/2},\quad k\ge xm,\quad
\delta_2\ge x^{-\varepsilon},\quad n/N_T\le2x^{\varepsilon/8}
$$
>
> とする。$Q=N_Tmb\delta_2/2$、$\mathcal B=N_Txb(1+m^2/k)+2nm^2bx^\varepsilon$ とおく。このとき $x^{5\varepsilon}\mathcal B/Q\le12x^{1/2+8\varepsilon}$。
<!-- formal-statement-end -->

### 証明の見取り図

三項に分けて指数を個別に評価し、最大の指数へ吸収します。

<!-- proof-start -->
### 証明

正の $Q$ で割り、共通因子を消すと

$$
\frac{\mathcal B}{Q}
=\frac{2x}{m\delta_2}+\frac{2xm}{k\delta_2}+\frac{4nm x^\varepsilon}{N_T\delta_2}.
$$

第一項は $2x^{1/2+2\varepsilon}$ 以下、第二項は $2x^\varepsilon$ 以下です。第三項は

$$
4(2x^{\varepsilon/8})x^{1/2+\varepsilon/2}x^\varepsilon x^\varepsilon
=8x^{1/2+21\varepsilon/8}
$$

以下です。$21/8<3$、$x\ge1$ だから三項の和は $12x^{1/2+3\varepsilon}$ 以下です。$x^{5\varepsilon}$ を掛けると結論になります。
<!-- proof-end -->

<a id="thm-rhp50-conditional-rh"></a>
<!-- formal-statement-start -->
> **定理（一シフト算術上界からのRH）**
>
> 任意に小さな $\varepsilon\in(0,1/52)$ に対して、第4節の窓・素数対・メッシュ・許容データの算術仮定が成立し、第5節の一様な指標反転評価が成立すると仮定する。このときζの全非自明零点の実部は $1/2$ である。
<!-- formal-statement-end -->

### 証明の見取り図

誤差を平方根尺度へ移し、疎メッシュ上の零点排除を適用した後、関数等式で反対側も抑えます。

<!-- proof-start -->
### 証明

[一シフト誤差の平方根尺度](#prop-rhp50-one-shift-budget) より各メッシュ点で

$$
G(x)\le12x^{1/2+8\varepsilon}+3x^{1/2+\varepsilon}+o(1).
$$

$\theta=1/2+8\varepsilon<1$ とします。十分大きい窓では $|o(1)|\le1$ なので $G(x)\le16x^\theta$ です。一様性により同じ定数16を使用できます。[疎メッシュ上の零点排除](#thm-rhp50-sparse-window) を適用すると、任意の非自明零点 $\rho$ は $\operatorname{Re}\rho\le1/2+8\varepsilon$ です。

もし $\operatorname{Re}\rho>1/2$ なら、その差の $1/8$ より小さな許容 $\varepsilon$ を選んで矛盾します。従って $\operatorname{Re}\rho\le1/2$。[ζの関数等式](../../../解析系/CA/CA12/index.md#thm-ca12-functional-equation) により $1-\rho$ も非自明零点なので $1-\operatorname{Re}\rho\le1/2$ です。両方を合わせて $\operatorname{Re}\rho=1/2$ です。
<!-- proof-end -->

固定したLean版の [arithmetic_rh](https://github.com/jimjamzola/JustRH-Lean/blob/a2961ca27047a5af607afc42a85296b28f3496ce/JustRHLean/ArithmeticBound.lean#L309) も型は OneShiftArithmetic → RiemannHypothesis です。この仮定を算術的に供給する段階は、含意そのものとは区別します。

## 6. Holtz の第四冪標本との違い

[Holtz, arXiv:2612.03144v1](https://arxiv.org/html/2612.03144v1) では $Q_H=18480$、素数 $d\equiv9239\pmod{Q_H}$ を取り、$\chi_d$ を法 $d$ の二次指標として

$$
R_d(y)=\sum_{\substack{a\le y\\a\equiv1\bmod Q_H}}
\Lambda(a)(1-\chi_d(a))(1/a-1/y)
-\frac{\log y}{\varphi(Q_H)}-c_d
$$

を使います。$c_d$ は $R_d(y)\to0$ とする定数です。原稿の定理1.1の仮定は、すべての $\epsilon>0$ と許容 $d$ に対して

$$
\sum_{j\le T}4j^3R_d(j^4)\le C_{d,\epsilon}T^{2+\epsilon}
$$

となることです。十分多くの許容素数の集合を使う弱い形もあります。

なぜ $4j^3$ を掛けるかというと、$y=t^4$ は $t\ge1$ で微分可能、導関数 $4t^3>0$ の単調な置換だからです。$dy=4t^3dt$ は置換積分のJacobianを表す記法です。有限区間 $1\le y\le V$ で $1\le t\le V^{1/4}$ と置換し、まず絶対収束する $\operatorname{Re}s>1$ で $V\to\infty$ とします。

$$
\int_1^\infty R_d(y)y^{-s}\,dy
=\int_1^\infty 4t^{3-4s}R_d(t^4)\,dt .
$$

$R_d$ とその導関数の変動を使う第四冪求積補題により、右辺を整数標本の級数に変えても $\operatorname{Re}s>1/2$ の極が保存されます。ここで求積差が正則になる理由を確認します。$R=R_d$、$\Psi(y)=\sum_{a\le y,\ a\equiv1\bmod Q_H}\Lambda(a)(1-\chi_d(a))$ を対応する重み付き素数冪の累積和、$\phi=\varphi(Q_H)$ と書きます。整数点を除き、$d$ を固定して $y$ で微分すると

$$
R'(y)=\Psi(y)/y^2-1/(\phi y).
$$

$\Psi$ は非減少で $\Psi(y)=O_d(y)$ なので、$Y\le y\le16Y$ における $R'$ の上限ノルムと全変動は $O_d(Y^{-1})$ です。全変動は分割に沿う増分の絶対値の総和の上限です。積の全変動は、一方の上限ノルムと他方の全変動の積を二通り足せば評価できます。従って $\Psi$ の全変動 $O_d(Y)$ と $y^{-2}$ の上限・全変動 $O(Y^{-2})$ を掛けて上の評価になります。$R$ 自身は有界であり、この区間での全変動も $O_d(1)$ です。

$f_s(t)=4t^{3-4s}R(t^4)$ と書きます。$s,d$ を固定して実変数 $t$ で微分します。$t^4$ が整数でない点では連鎖律により $dR(t^4)/dt=4t^3R'(t^4)$ です。積の微分と合わせると

$$
f'_s(t)=4(3-4s)t^{2-4s}R(t^4)+16t^{6-4s}R'(t^4).
$$

$J\le t\le2J$ では $Y=J^4$ として両項の全変動は $O_{d,s}(J^{2-4\operatorname{Re}s})$ です。単位区間ごとに端点を結ぶ直線を引くと、残りの関数の導関数は $f_s'$ の全変動で抑えられます。従って積分と台形則の差を二進区間で合計した級数は $\operatorname{Re}s>1/2$ で局所一様収束します。実際、コンパクト集合上で $\operatorname{Re}s\ge1/2+\eta$ とすれば、$J=2^k$ の誤差は $O(2^{-4\eta k})$ です。端点補正 $f_s(1)/2$ は整関数なので、極の有無を変えません。

さらに二次大篩で候補零点 $\rho$（$\beta=\operatorname{Re}\rho>1/2$）を打ち消さない捻りを選ぶのが Holtz の補題3.1です。この補題を入力として、累積和 $B(y)=\sum_{j^4\le y}4j^3R_d(j^4)$ に対し $\theta=(2+\epsilon)/4<\beta$、$g(y)=Cy^\theta-B(y)\ge0$ と置きます。実部が1より大きいところでは

$$
\int_1^\infty g(y)y^{-s-1}\,dy
=\frac C{s-\theta}-\frac1s\sum_{j\ge1}4j^{3-4s}R_d(j^4).
$$

この等式は各段階の累積項を $y=j^4$ から無限大まで積分することで得られます。

求積差の正則性により候補零点の極が右辺に残り、[収束横座標](../RHP3/index.md#def-rhp3-abscissa) $v$ は $\beta\le v\le1$ になります。

原稿の式(4)はこの変換が $1$ で正則であり、選んだ捻りの非零性から $v\in[\beta,1)$ であり得る極の留数が

$$
-\frac{N}{\phi v^2(1-v)}<0
$$

になることを示します。$N>0$ は捻りなしの零点の重複度の合計です。

この符号では $s\downarrow v$ の実数上で変換が負になり、$g\ge0$ と矛盾します。

もし極がなければ [非負積分の収束境界の特異性](../RHP3/index.md#thm-rhp3-positive-integral) に反します。

これが第四冪標本からの零点排除の構造です。大篩による捻り選択は独立の入力であり、一シフト仮定から導かれるものではありません。

| 比較 | Adriazola | Holtz |
| --- | --- | --- |
| 対象 | $G(x)$ の各メッシュ点での値 | $R_d(j^4)$ の重み付き累積 |
| 標本 | 任意に大きい窓内の疎メッシュ | 正整数の第四冪 |
| 補間 | $\Theta$ に応じた増分評価 | Mellin積分と求積差の正則性 |
| 残る入力 | 一シフトの超過量上界 | 符号付き有限素点寄与の累積上界 |

第四冪は隣接差が $O(x^{3/4})$ なので疎メッシュ型の尺度も持ちますが、Holtzの仮定は各点の上界でなく累積上界です。一方の条件を他方の定理にそのまま代入することはできません。

## 7. 演習

<a id="ex-rhp50-a1"></a>
### RHP50-A1 メッシュの間隔
- Level: A

$Y=25,K=1,\kappa=1/2$ の定義例と同じ再帰で最初の2点と終点を求めよ。

<!-- solution-start -->
$x_0=25,x_1=25+5=30$ です。終点は $25^{3/2}=125$ です。$x_j<125$ なら次の点は $x_j$ より大きく125以下です。終点以外の増分は $\sqrt{x_j}\ge5$、最後の増分は $125-x_j\le\sqrt{x_j}$ です。従って有限回で終点に達し、[素数窓の疎メッシュ](#def-rhp50-window-mesh) の全条件を満たします。
<!-- solution-end -->

<a id="ex-rhp50-a2"></a>
### RHP50-A2 規格化因子
- Level: A

$N_T=20,m=5,b=2,\delta_2=1/2$ のとき $Q$ と $D_{u_0}=300$ に対する商を求めよ。

<!-- solution-start -->
$Q=20\cdot5\cdot2\cdot(1/2)/2=50$ なので $D_{u_0}/Q=6$ です。$Q>0$ なので上界を割っても向きは変わりません。
<!-- solution-end -->

<a id="ex-rhp50-a3"></a>
### RHP50-A3 七誤差の単位
- Level: A

$A=10$、すべての $e_i=2$ のとき会計上界を求めよ。

<!-- solution-start -->
[七条件の会計不等式](../RHP31/index.md#thm-rhp31-accounting) では $e_6$ 以外は6項なので12、$Ae_6=20$ です。合計32です。$e_6$ を他と同様に足した14では不足します。
<!-- solution-end -->

<a id="ex-rhp50-a4"></a>
### RHP50-A4 第四冪の間隔
- Level: A

$j\ge1,x=j^4$ のとき $(j+1)^4-j^4\le15x^{3/4}$ を示せ。

<!-- solution-start -->
二項展開で $4j^3+6j^2+4j+1$ です。$j\ge1$ より各 $j^2,j,1$ は $j^3$ 以下なので $15j^3=15x^{3/4}$ 以下です。
<!-- solution-end -->

<a id="ex-rhp50-b1"></a>
### RHP50-B1 指数の隙間
- Level: B

$\Theta=0.9,\theta=0.6,\kappa=0.2$ とする。疎標本の伝播後に区間版判定へ使える指数を二つ選び、矛盾の理由を示せ。

<!-- solution-start -->
$\Theta-\kappa=0.7$ です。$\max(0.6,0.7)=0.7<0.9$ なので $\theta'=0.75,\theta''=0.8$ が使えます。第二項 $y^{0.7}\log^2(2y)$ は $O(y^{0.75})$ です。第一項も同じ上界以下で、十分大きい窓で定数を $y^{0.05}$ に吸収すると $G(y)\le y^{0.8}$ です。[区間版の片側零点不存在判定](../RHP4/index.md#thm-rhp4-interval-landau) により $\Theta\le0.8$ となって仮定に反します。
<!-- solution-end -->

<a id="ex-rhp50-b2"></a>
### RHP50-B2 誤差の指数
- Level: B

$\varepsilon=1/100$ の場合、[一シフト誤差の平方根尺度](#prop-rhp50-one-shift-budget) の三項に $x^{5\varepsilon}$ を掛けた指数を求めよ。

<!-- solution-start -->
第一項は $1/2+7/100=0.57$、第二項は $6/100=0.06$、第三項は $1/2+(21/8+5)/100=0.57625$ です。どれも $1/2+8/100=0.58$ 以下です。$x\ge1$ なら係数の和 $2+2+8=12$ を用いて $12x^{0.58}$ に抑えられます。
<!-- solution-end -->

<a id="ex-rhp50-b3"></a>
### RHP50-B3 シフトの量化順
- Level: B

シフトが $0,1$ の二つ、七条件のうち第一条件は0だけ、第二条件は1だけで成立し、残り五条件は両方で成立するとする。会計不等式を適用できるか。

<!-- solution-start -->
[同一許容データと鎖のブロック長](../RHP35/index.md#prop-rhp35-uniform-conjunction) と同じ量化順で考えます。第一・第二条件の成立集合の共通部分は $\{0\}\cap\{1\}=\varnothing$ です。各条件について成立するシフトが存在することと、すべてを満たす一つのシフトが存在することは異なります。従ってこの情報だけでは適用できません。
<!-- solution-end -->

<a id="ex-rhp50-c1"></a>
### RHP50-C1 片側上界と疎標本を接続する
- Level: C

仮に各許容 $\varepsilon$ でメッシュ点に $D_{u_0}/Q\le7x^{1/2+6\varepsilon}$ があり、三つの中心化和がそれぞれ絶対値で $x^{1/2+\varepsilon}$ 以下、一様な反転誤差が $|r(x)|\le1$ とする。任意に小さい $\varepsilon$ に対して窓が任意に大きく取れるとき、零点排除の過程を再構成せよ。

<!-- solution-start -->
指標の射影式の三つの非主文字を右辺に移して絶対値を取ると

$$
G(x)\le7x^{1/2+6\varepsilon}+3x^{1/2+\varepsilon}+1
\le11x^{1/2+6\varepsilon}.
$$

$x\ge1$ と $\varepsilon>0$ を最後に使いました。$\theta=1/2+6\varepsilon<1$ なら [疎メッシュ上の零点排除](#thm-rhp50-sparse-window) により全非自明零点の実部は $\theta$ 以下です。もし実部 $\beta>1/2$ の零点があれば $\varepsilon<(\beta-1/2)/6$ を選べるため矛盾します。[ζの関数等式](../../../解析系/CA/CA12/index.md#thm-ca12-functional-equation) で $\operatorname{Re}(1-\rho)\le1/2$ も得られ、RHが従います。ただし最初の算術仮定を構成した証明はこの推論に含まれていません。
<!-- solution-end -->

## 8. 次講へ

次講では、二経路の外部定理の適用条件と測度・定数の規格化を総合的に照合します。
