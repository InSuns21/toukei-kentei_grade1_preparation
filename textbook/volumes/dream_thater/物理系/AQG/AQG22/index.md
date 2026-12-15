# AQG22 光的初期データのPoisson括弧

[AQG21の零方向簡約](../AQG21/index.md#prop-aqg21-product-reduction)では、制約を解いたデータの閉2形式から余分な表示方向を取り除きました。今度は観測量を一つ指定し、その変化がどの方向の変分を生むかを逆に求めます。二つの観測量の関係を測るPoisson括弧は、この反転から得られます。

有限モードでは連立一次方程式ですが、光線に沿って連続な形状を扱うと微分方程式になります。微分方程式には境界条件が必要です。この違いを、前講の放射形式から具体的に追います。

## 1. 2形式を反転する

前講と同じく計量符号は $(-,+,+,+)$、$\kappa_G=8\pi G_N>0$ とします。$G_N$ はNewtonの重力定数です。場の外微分 $\mathbb d$ は有限パラメータ族では[GEO7の外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)と同じ操作であり、光線座標についての微分とは区別します。

有限次元の簡約座標を $x^1,\ldots,x^{2n}$（$n\ge1$）とし、1形式のポテンシャルを $\Theta$、その外微分を $\Omega=\mathbb d\Theta$ とします。$\partial_i=\partial/\partial x^i$ は他の座標を固定した座標方向です。接方向 $W=\sum_i W^i\partial_i$ を成分の列でも表します。

[SYM2のシンプレクティック多様体の定義](../../../幾何系/SYM/SYM2/index.md#def-sym2-symplectic-manifold)で閉性は $\mathbb d\Omega=0$、非退化性は $\Omega(U,W)=0$ が全ての $W$ で成立するなら $U=0$ となることです。後者は[LA3Eの双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form)を各実接空間に適用した条件です。交代形式では $\Omega(U,U)=0$ が常に成立するので、同じ方向との組だけでは判定できません。

[SYM4のHamiltonベクトル場](../../../幾何系/SYM/SYM4/index.md#def-sym4-hamiltonian-vector-field)は正準形式 $dq\wedge dp$ に対して内部積を $+dH$ とする規約です。ここではポテンシャルとその外微分が

$$
\Theta=p\mathbb dq,\qquad \Omega=\mathbb dp\wedge\mathbb dq
$$

となるため、SYM4の形式を $\omega=-\Omega$ と対応させ、[Poisson括弧の定義](../../../幾何系/SYM/SYM4/index.md#def-sym4-poisson-bracket)と整合する次の規約を採用します。

$$
\Omega(X_F,W)=-\mathbb d F(W),
\qquad
\{F,G\}=\mathbb d F(X_G).
$$

$F,G$ は滑らかな実数値観測量、$W$ は任意の許容接方向、$X_F$ は $F$ が定めるHamilton方向です。有限次元では各点で求めた $X_F$ が滑らかならHamiltonベクトル場になります。

例えば $(q,p)$ 座標で $\Theta=p\mathbb dq$ とします。[外積の定義](../../../幾何系/GEO/GEO7/index.md#def-geo7-form-wedge)により、$X=a\partial_q+b\partial_p$ と $W=W_q\partial_q+W_p\partial_p$ に対して

$$
\Omega(X,W)=bW_q-aW_p.
$$

これが全ての $W$ について零なら、$W=\partial_q,\partial_p$ を順に入れて $b=a=0$ となり非退化です。閉性は[外微分の二乗が零](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero)となることから従います。$F=p$ では右辺が $-\mathbb dp(W)=-W_p$ なので $b=0,a=1$。よって $X_p=\partial_q$、$\{q,p\}=\mathbb dq(\partial_q)=1$ です。

<a id="prop-aqg22-matrix-inverse"></a>

<!-- formal-statement-start -->
> **命題（簡約2形式の行列反転）**
> $\mathbb R^{2n}$（$n\ge1$）の開座標領域上の滑らかな閉2形式 $\Omega$ が非退化であるとする。係数行列を $M_{ij}=\Omega(\partial_i,\partial_j)$、滑らかな実数値関数 $F,G$ の偏微分の列をそれぞれ $\nabla F,\nabla G$ とする。$\Omega(X_F,W)=-\mathbb dF(W)$ を満たす方向は一意であり、括弧は

$$
X_F=M^{-1}\nabla F,\qquad
\{F,G\}=(\nabla F)^{\mathsf T}M^{-1}\nabla G
$$

> である。これは反対称性・積の法則・Jacobi恒等式を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

2形式の第1引数を列ベクトルとして取り出すと転置が生じます。反対称性の負号と内部積の負号が相殺します。Jacobi恒等式には閉性も使います。

<!-- proof-start -->
### 証明

[双線形形式の行列表示と非退化性](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)を各点の座標基底に適用します。$X_F=\sum_i X_F^i\partial_i$ と展開すれば

$$
\Omega(X_F,W)=\sum_{i,j}X_F^i M_{ij}W^j.
$$

ここで $M$ は $2n$ 行 $2n$ 列、$\nabla F$ は成分 $\partial_i F$ の列です（計量を用いた勾配ベクトルではありません）。任意の列 $W$ について

$$
X_F^{\mathsf T}MW=-(\nabla F)^{\mathsf T}W
$$

なので $M^{\mathsf T}X_F=-\nabla F$ です。$M^{\mathsf T}=-M$ より $MX_F=\nabla F$。全ての $W$ に対して $\Omega(X,W)=0$ となる条件は $M^{\mathsf T}X=0$ です。反対称性から $M^{\mathsf T}=-M$ なので、非退化性は $\ker M=\{0\}$ と同値です。有限次元の正方行列ゆえ逆行列が存在します。逆行列は余因子と非零の行列式の商であり滑らかです。

$\mathbb d F(X_G)=(\nabla F)^{\mathsf T}X_G$ に代入すれば括弧の式を得ます。$(M^{-1})^{\mathsf T}=-M^{-1}$ から反対称性が従います。

また $\nabla(GH)=G\nabla H+H\nabla G$ から積の法則が従います。$\omega=-\Omega$ は閉かつ非退化であり、

$$
\omega(X_F,W)=\mathbb d F(W),\qquad
\omega(X_F,X_G)=\mathbb d F(X_G)
$$

なので[SYM4のJacobi恒等式](../../../幾何系/SYM/SYM4/index.md#thm-sym4-jacobi)をこの $\omega$ に適用できます。従って三重の括弧の巡回和は零です。
<!-- proof-end -->

まだ零方向が残っているなら、例えば $\Omega=\mathbb dp\wedge\mathbb dq$ に余分な座標 $y$ があるとき、$W=\partial_y$ を入れると $0=-\partial_y F$ が必要です。

$F=y$ に対して解はありません。$F=q$ なら

$$
X_q=-\partial_p+c\partial_y
$$

と一意でないものの、$y$ に依存しない観測量の微分を作用させる値は $c$ に依存しません。これが商を取ってから反転する理由です。

## 2. 光的放射モードと角の反転

固定した光線のラベルと向き、光線に沿う媒介変数 $V\in[0,1]$、一方向の形状座標 $Z$、その方向の形状計量 $g_{zz}=1$ を取ります。$R>0$ は基準面積要素で割った面積密度です。この節以降、プライムは $d/dV$（AQG21のドットと同じ微分）を表し、$\mathbb d$ は形状・角のデータを動かす微分のままです。

[AQG21の面積応答](../AQG21/index.md#prop-aqg21-area-response)により、背景 $Z=0,R=A>0$ では初期面積と勾配を固定した形状変分による一次面積変分が零です。実際、制約係数 $a=(Z')^2/2$ の変分は $\delta a=Z'(\delta Z)'=0$ となり、面積応答方程式の右辺と二つの初期値がともに零です。ここで形状を二つの実係数 $s,t$ で表します。$t$ は時間ではなく形状モードの係数です。

$$
Z=sf+th,\quad f(V)=V(1-V),\quad h(V)=Vf(V).
$$

[AQG21の放射2形式](../AQG21/index.md#prop-aqg21-radiative-pullback)の背景評価は

$$
\Omega_{\rm rad}(\partial_s,\partial_t)
=\frac A{2\kappa_G}\int_0^1(f'h-h'f)dV.
$$

$s,t$ を独立に動かすと $\partial_s Z=f,\partial_t Z=h$ です。$h'=f+Vf'$ を代入して

$$
\begin{aligned}
f'h-h'f&=Vf'f-(f+Vf')f=-f^2,\\
\int_0^1-f^2\,dV&=-\int_0^1(V^2-2V^3+V^4)\,dV\\
&=-(1/3-1/2+1/5)=-1/30.
\end{aligned}
$$

基準角面積を1とし、正向きの角面積 $A$ と相対ブースト $\chi$ を独立座標とします。[AQG20の一定ブーストと面積の共役性](../AQG20/index.md#prop-aqg20-area-boost-pair)の向きの符号を $+1$ とし、他の端点寄与を固定した前講の有限模型の背景点では

$$
\Omega_*=\frac1{\kappa_G}\mathbb d A\wedge\mathbb d\chi
-\frac A{60\kappa_G}\mathbb ds\wedge\mathbb dt.
$$

座標の順序を $(A,\chi,s,t)$ とすると、二つのブロックは

$$
M_*=\frac1{\kappa_G}
\begin{pmatrix}
0&1&0&0\\-1&0&0&0\\
0&0&0&-A/60\\0&0&A/60&0
\end{pmatrix}.
$$

[AQG22の行列反転](#prop-aqg22-matrix-inverse)を用いるため、各ブロックの積を確認します。一般に $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ は $J^2=-I$ なので $(cJ)^{-1}=-J/c$ です。従って

$$
\{A,\chi\}_*=-\kappa_G,\qquad
\{s,t\}_*=\frac{60\kappa_G}{A}
$$

であり、他のブロック間の括弧は背景点では零です。$A$ の正値が反転に必要です。

### 面積が変わるときにJacobi恒等式を守る

背景点の式を近傍全体の式だと思って延長すると失敗します。例えば全近傍で $\{\chi,s\}=\{\chi,t\}=0$ と仮定すると

$$
\{\chi,\{s,t\}\}
=\kappa_G\partial_A(60\kappa_G/A)
=-60\kappa_G^2/A^2
$$

となり、他の二項が零なのでJacobi恒等式に反します。これは背景点の逆行列が間違いなのではなく、その係数だけを近傍に延長したことが原因です。

<a id="prop-aqg22-closed-mode-model"></a>

<!-- formal-statement-start -->
> **命題（面積依存二モードの閉形式模型）**
> $A>0$、$\chi,s,t\in\mathbb R$、$\kappa_G>0$ とする。ポテンシャルを

$$
\Theta=\frac A{\kappa_G}\mathbb d\chi
-\frac {As}{60\kappa_G}\mathbb dt
$$

> と置く。この外微分は閉かつ非退化である。独立な非零基本括弧は

$$
\{A,\chi\}=-\kappa_G,\quad
\{s,t\}=60\kappa_G/A,\quad
\{\chi,s\}=-\kappa_G s/A
$$

> であり、Jacobi恒等式が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

面積依存係数の微分から混合項が生まれます。積 $As$ を独立な運動量に取り直すと正準座標で反転でき、元の座標での混合括弧も計算できます。

<!-- proof-start -->
### 証明

外微分は

$$
\Omega=\frac{\mathbb dA\wedge\mathbb d\chi}{\kappa_G}
-\frac{A\,\mathbb ds\wedge\mathbb dt+s\,\mathbb dA\wedge\mathbb dt}{60\kappa_G}.
$$

閉性は[外微分の二乗が零](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero)となることから従います。新しい運動量を

$$
p=A/\kappa_G,\qquad P=-As/(60\kappa_G)
$$

とすると逆変換は $A=\kappa_G p,\ s=-60P/p$ です。$p>0$ で双方滑らかなので $(\chi,p,t,P)$ は座標になります。この座標では

$$
\Theta=p\mathbb d\chi+P\mathbb dt,\qquad
\Omega=\mathbb dp\wedge\mathbb d\chi+\mathbb dP\wedge\mathbb dt.
$$

座標順 $(\chi,p,t,P)$ で係数行列は $-J$ を二つ並べたブロック対角行列であり、各ブロックの二乗が $-I$（$I$ は2次の単位行列）なので可逆です。従って[行列による非退化性の判定](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)により非退化です。

[SYM4の正準座標の括弧](../../../幾何系/SYM/SYM4/index.md#prop-sym4-coordinate-bracket)を $\omega=-\Omega$ に適用すると $\{\chi,p\}=\{t,P\}=1$ です。よって

$$
\begin{aligned}
\{A,\chi\}&=\kappa_G\{p,\chi\}=-\kappa_G,\\
\{s,t\}&=(-60/p)\{P,t\}=60/p,\\
\{\chi,s\}&=\partial_p(-60P/p)=60P/p^2=-s/p.
\end{aligned}
$$

$\{A,s\},\{A,t\},\{\chi,t\}$ は正準座標式から零です。Jacobi恒等式は[行列反転の命題](#prop-aqg22-matrix-inverse)で保証されます。特に先ほど失敗した三つ組について、$\{\chi,\{s,t\}\}=-60\kappa_G^2/A^2$、$\{s,\{t,\chi\}\}=0$、

$$
\{t,\{\chi,s\}\}
=-\kappa_G\{t,s/A\}
=60\kappa_G^2/A^2
$$

なので相殺します。
<!-- proof-end -->

これは背景点の値を持つ閉形式の有限模型であり、非零せん断での重力の全形式を特定したものではありません。実際には[面積応答を含む放射2形式](../AQG21/index.md#prop-aqg21-radiative-pullback)と角・端点の全項を合わせて反転します。

## 3. 光線上で連続な変分を扱う

有限モードの反転を連続関数へ移すには、まず許容関数を決めます。背景 $Z=0$、一定面積密度 $R_0>0$、形状一方向とします。

固定区間 $[0,L]$（$L>0$）で角を固定した放射部分を考えます。滑らかな形状変分 $U,W$ に対し[AQG21の放射2形式](../AQG21/index.md#prop-aqg21-radiative-pullback)は

$$
\Omega_0(U,W)=\frac{R_0}{2\kappa_G}\int_0^L(U'W-W'U)dV.
$$

積 $UW$ の微分 $(UW)'=U'W+UW'$ を[微積分学の基本定理II](../../../基礎科目/RA/RA4/index.md#thm-ra4-ftc2)で積分して部分積分すると

$$
\Omega_0(U,W)=\frac{R_0}{\kappa_G}\int_0^L U'W\,dV
-\frac{R_0}{2\kappa_G}[UW]_0^L.
$$

ここで $[UW]_0^L=U(L)W(L)-U(0)W(0)$ です。両端零の空間は $U(0)=U(L)=0$、符号反転条件の空間は $U(L)=-U(0)$ を満たす端点まで滑らかな実関数全体です。後者でも $U(L)W(L)=U(0)W(0)$ となります。どちらも関数値の条件であり、導関数には端点条件を追加しません。

核とは $\Omega_0(U,W)=0$ が全ての許容 $W$ について成立する $U$ の集合です。端点項が消えると、反転は微分作用素 $D_0U=(R_0/\kappa_G)U'$ の方程式に帰着します。微分作用素の像とは、許容 $U$ を動かして得られる $D_0U$ 全体です。核が零でも、指定した右辺が像に入るとは限りません。

点ごとの形状を直接扱う代わりに、滑らかな重み関数 $f$ で形状 $Z$ を積分して観測量を作ります。この操作を平滑化（smearing）と呼びます。観測量とその変分は

$$
F_f(Z)=\int_0^L fZ\,dV,\qquad
\mathbb dF_f(W)=\int_0^L fW\,dV
$$

となります。実際、形状 $Z$ と変分 $W$ は同じ端点条件を満たすとし、実数 $\epsilon$ に対して $Z+\epsilon W$ も許容空間に属します。$\mathbb dF_f(W)$ は $\epsilon=0$ における $F_f(Z+\epsilon W)$ の微分です。$X_f$ はこの $F_f$ に対するHamilton方向 $X_{F_f}$ の略記です。点評価に対応するデルタ関数を直接接ベクトルとみなす必要がなくなります。

<a id="prop-aqg22-boundary-inverse"></a>

<!-- formal-statement-start -->
> **命題（光線微分作用素の境界条件付き反転）**
> $L,R_0,\kappa_G>0$ とし、$[0,L]$ 上の滑らかな実関数（端点まで滑らか）に対する放射形式を
>
$$
\Omega_0(U,W)=\frac{R_0}{2\kappa_G}\int_0^L(U'W-W'U)\,dV
$$
>
> とする。プライムは $d/dV$、$F_f(Z)=\int_0^L fZ\,dV$、$f$ は滑らかな実関数とする。形状 $Z$ と全ての許容方向は各項で同じ端点条件を満たすものとする。
> 
> 1. $U(0)=U(L)=0$ を満たす空間では核は零だが、$\Omega_0(X_f,W)=-\mathbb dF_f(W)$ が解を持つ必要十分条件は $\int_0^L f\,dV=0$ である。
> 2. $U(L)=-U(0)$ を満たす空間では任意の $f$ に対して同じ反転方程式の解 $X_f$ が一意に存在し、

$$
X_f(V)=-\frac{\kappa_G}{2R_0}\int_0^L
\operatorname{sgn}(V-u)f(u)\,du.
$$

> ここで符号関数は正の引数で1、負の引数で$-1$、零で0とする。
<!-- formal-statement-end -->

### 証明の見取り図

積分の内側に台を持つ試験関数を入れると微分方程式を得ます。その積分定数と端点条件を突き合わせて、解の存在と一意性を別々に判定します。

<!-- proof-start -->
### 証明

どちらの空間でも $[X_f W]_0^L=0$ です。従って方程式は

$$
\int_0^L (R_0 X_f'/\kappa_G+f)W\,dV=0
$$

となります。もし括弧内の連続関数が内点で正なら、その点の周りの正の区間だけに台を持つ非負の滑らかな $W$ を取ると積分は正になります。負の場合も同じ議論で排除できます。よって内点で零、連続性から端点でも零です。したがって

$$
X_f(V)=C-\frac{\kappa_G}{R_0}\int_0^V f(u)du.
$$

両端零では $C=0$、さらに $X_f(L)=0$ が重みの積分零を要求します。逆にこの条件なら上式は両端条件を満たし、元の積分式にも代入できます。$f=0$ の場合に $X_f=0$ だけが可能なので核は零です。

符号反転条件では $X_f(L)=-X_f(0)$、すなわち

$$
C-\frac{\kappa_G}{R_0}\int_0^L f(u)\,du=-C
$$

なので $C$ が一意に決まります。代入して

$$
X_f(V)=\frac{\kappa_G}{2R_0}
\left(\int_V^L f(u)\,du-\int_0^V f(u)\,du\right).
$$

符号関数の正負で積分を分けると命題の核表示です。$f$ は連続なので[微積分学の基本定理I](../../../基礎科目/RA/RA4/index.md#thm-ra4-ftc1)から $X_f'=-\kappa_G f/R_0$、また $X_f(0)=\kappa_G\int_0^L f(u)\,du/(2R_0)$、$X_f(L)=-X_f(0)$ です。従って端点項が消え、元の反転方程式を満たします。特に $f=0$ のときは $X_f=0$ だけなので核は零です。両端零の場合の微分作用素の像は積分零の滑らかな関数、符号反転条件の場合の像は滑らかな関数全体です。
<!-- proof-end -->

例えば $f=1$ では両端零の場合、$X_f'=-\kappa_G/R_0$ という非零の一定傾きを両端零で実現できません。符号反転条件なら $X_f=\kappa_G(L/2-V)/R_0$ です。これは補助的な境界条件の模型で、重力の交差面でこの条件が物理的に強制されるという主張ではありません。符号反転条件は関数値だけに課し、導関数の端点一致は要求していません。

線形観測量を有限個選び、その値を変数とする滑らかな実関数も観測量にできます。例えば $F_f^2+F_g$ です。こうした観測量全体は、和や積を取っても有限個の線形観測量の滑らかな関数に書けるので代数をなします。

<a id="prop-aqg22-smeared-brackets"></a>

<!-- formal-statement-start -->
> **命題（固定背景の平滑化括弧）**
> $R_0,\kappa_G,L>0$ を固定する。$[0,L]$ 上の端点まで滑らかな実関数 $Z,U,W$ に $Z(L)=-Z(0)$ と同様の関数値の端点条件を課し、[境界条件付き反転](#prop-aqg22-boundary-inverse)の放射形式 $\Omega_0$ を用いる。滑らかな重み $f,g$ に対する観測量 $F_f(Z)=\int_0^L fZ\,dV$ と $F_g(Z)=\int_0^L gZ\,dV$ の括弧は

$$
\{F_f,F_g\}
=-\frac{\kappa_G}{2R_0}
\int_0^L\int_0^L f(V)\operatorname{sgn}(V-u)g(u)\,du\,dV.
$$

> 有限個のこうした線形観測量の滑らかな関数からなる代数では、この括弧は閉じ、Jacobi恒等式を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

求めた逆作用素を重みで再び積分します。背景が固定されているので重み同士の括弧は定数です。有限個の観測量を座標のように扱い、連鎖律で多項式だけでなく滑らかな関数にも拡張できます。

<!-- proof-start -->
### 証明

[境界条件付き反転](#prop-aqg22-boundary-inverse)を $\mathbb dF_f(X_g)=\int f X_g$ に代入すると表示式になります。核は引数交換で符号が反転し、固定有限区間の有界な被積分関数の積分順序を交換できるため、括弧は反対称です。

有限個（$m$ 個）の線形観測量を $y_i=F_{f_i}$、$C_{ij}=\{y_i,y_j\}$（$1\le i,j\le m$）とします。$C_{ij}$ は固定背景では $Z$ に依存しない実定数です。滑らかな $h:\mathbb R^m\to\mathbb R$ に対し $H=h(y)$ とし、$h_i=\partial h/\partial y_i$、$h_{ia}=\partial_a\partial_i h$ と書きます。微分は他の $y$ の成分を固定して行い、$k,l$ にも同じ記法を使います。[多変数関数の連鎖律](../../../基礎科目/RA/RA6/index.md#thm-ra6-chain-rule)により、$Z+\epsilon W$ に沿って微分すると

$$
\mathbb d H=\sum_i h_i\mathbb d y_i,\qquad
X_H=\sum_i h_i X_{f_i}
$$

です。後者について、各点 $Z$ で係数 $h_i(y(Z))$ は $V$ に依存しないので許容端点条件を保ち、

$$
\Omega_0(X_H,W)=\sum_i h_i\Omega_0(X_{f_i},W)
=-\sum_i h_i\mathbb dy_i(W)=-\mathbb dH(W)
$$

となります。解の差は核に属し、[境界条件付き反転](#prop-aqg22-boundary-inverse)で核は零と確認したので一意です。従って $K=k(y)$ に対して

$$
\{H,K\}=\mathbb dH(X_K)=\sum_{i,j}h_i C_{ij}k_j.
$$

これは同じ有限個の観測量の滑らかな関数です。異なる有限集合を使う場合は両方の集合を合わせます。$y_i$ が独立な座標である必要はありません。もし $H$ に二通りの表示があっても、全許容方向への微分 $\mathbb dH$ は同じなので一意な $X_H$ と括弧は表示に依存しません。

以下では $h,k,l$ をそれぞれ観測量 $h(y),k(y),l(y)$ の略記としてJacobi恒等式を検算します。$C_{ij}$ は定数なので、固定した $i,j$ に対する積の微分は $\partial_a(h_i C_{ij}k_j)=C_{ij}(h_{ia}k_j+h_i k_{ja})$ です。総和を明示すると $\{\{h,k\},l\}$ は

$$
\sum_{a,b,i,j} C_{ab}C_{ij}
(h_{ia}k_j+h_i k_{ja})l_b.
$$

巡回和の中で $h$ の二階微分を含むもう一つの項は、$\{\{l,h\},k\}$ から出ます。二階微分の対称性を使えるよう、総和の添字を順に付け替えると

$$
\begin{aligned}
\sum_{a,b,i,j} C_{ab}C_{ij}l_i h_{ja}k_b
&=\sum_{a,b,i,j} C_{aj}C_{bi}h_{ia}k_j l_b\\
&=\sum_{a,b,i,j} C_{ij}C_{ba}h_{ai}k_j l_b\\
&=-\sum_{a,b,i,j} C_{ab}C_{ij}h_{ia}k_j l_b.
\end{aligned}
$$

一つ目の等号では元の添字 $(a,b,i,j)$ を $(a,j,b,i)$ に付け替え、次に $i,a$ を交換しました。

最後の等号では行列の反対称性と[混合偏微分の交換](../../../基礎科目/RA/RA6/index.md#thm-ra6-mixed-partials)を使っています。従って二項は相殺します。$k,l$ の二階微分も巡回的に同じ組合せで消えるので巡回和は零です。
<!-- proof-end -->

$R_0$ を固定したことが重要です。面積や非零せん断も変化する模型では括弧係数の微分が現れます。また[面積応答を含む放射2形式](../AQG21/index.md#prop-aqg21-radiative-pullback)では、内側の作用素は単なる一階微分ではなく面積応答と終端条件付き補助方程式を含みます。全重力データでは、許容変分、角との整合、核、右辺の像を指定して反転方程式を解く必要があります。有限行列の逆が存在しても、その逆の連続極限や全ての観測量への作用は自動的には保証されません。

### 面積が光線上で変わる固定面積模型

論文の式(A.34)–(A.36)と定数背景の核を対応させます。形状を一方向に制限し、指定した滑らかな正値面積 $R(V)$ を変分しない放射模型では、部分積分によって

$$
2\kappa_G\Omega_R(U,W)=
\int_0^L(2RU'+R'U)W\,dV-[RUW]_0^L.
$$

$\rho=\sqrt R>0$ とおきます。$R'=2\rho\rho'$ なので

$$
2RU'+R'U=2\rho(\rho U'+\rho' U)=2\rho(\rho U)'.
$$

全ての許容方向に $(\rho U)(L)=-(\rho U)(0)$ と同じ条件を課せば、端点積 $RUW=(\rho U)(\rho W)$ の差は零です。反転方程式 $\Omega_R(X_f,W)=-\int_0^L fW\,dV$ に代入すると

$$
\int_0^L\left(\frac{\rho}{\kappa_G}(\rho X_f)'+f\right)W\,dV=0.
$$

内点に台を持つ試験関数を選べるので、[境界条件付き反転](#prop-aqg22-boundary-inverse)の証明と同じ局所化から括弧内は零です。$\rho>0$ で割ると

$$
(\rho X_f)'=-\frac{\kappa_G f}{\rho}.
$$

$Y=\rho X_f$、重みを $f/\rho$ に取り直し、[境界条件付き反転](#prop-aqg22-boundary-inverse)の積分定数の決定を適用すれば

$$
X_f(V)=-\frac{\kappa_G}{2\rho(V)}
\int_0^L\operatorname{sgn}(V-u)\frac{f(u)}{\rho(u)}\,du.
$$

両辺に $\rho(V)$ を掛けて $Y=\rho X_f$ としてから積分を二つに分け、[微積分学の基本定理I](../../../基礎科目/RA/RA4/index.md#thm-ra4-ftc1)で微分すると $Y'=-\kappa_G f/\rho$ となります。$Y(0)=\frac{\kappa_G}{2}\int_0^L f(u)/\rho(u)\,du$、$Y(L)=-Y(0)$ なので端点条件も成立します。$\rho=\sqrt{R_0}$ なら分母は $R_0$ に戻ります。

これは式(A.36)の符号関数と二点の面積因子に対応します。同式の一般の形状空間には二点間の平行移動と境界条件に依存する追加核も現れます。固定面積の模型で得た式を、面積の制約応答がある全変分へそのまま適用することはできません。

文献として、Reisenberger [The Poisson bracket on free null initial data for gravity](https://arxiv.org/abs/0712.2541) は交差する光的初期面の自由データの括弧を扱います。Chandrasekaran [An algebraic quantization of gravity from the null cone, v1](https://arxiv.org/html/2611.34924v1) の付録A.3は制約を解いた放射形式とその反転を扱います。本講の定数背景・符号反転端点の核は、一般の曲がった光円錐の核そのものではなく、反転の条件を手計算で調べる模型です。

## 4. 演習

<a id="ex-aqg22-a01"></a>

### 演習 AQG22-A1：符号と逆行列

- Level: A

$\Omega=3\mathbb dp\wedge\mathbb dq$、座標順序 $(q,p)$ とする。係数行列と $\{q,p\}$ を求め、$X_p$ を元の方程式に代入せよ。

<!-- solution-start -->
座標基底 $\partial_q,\partial_p$ に2形式を評価すると $\Omega(\partial_q,\partial_p)=-3$、逆順は3、同じ方向同士は零です。従って

$$
M=\begin{pmatrix}0&-3\\3&0\end{pmatrix},\qquad
M^{-1}=\begin{pmatrix}0&1/3\\-1/3&0\end{pmatrix}.
$$

両行列を掛けると単位行列です。[行列反転](#prop-aqg22-matrix-inverse)により

$$
X_p=M^{-1}\begin{pmatrix}0\\1\end{pmatrix}
=\begin{pmatrix}1/3\\0\end{pmatrix},\qquad
\{q,p\}=\mathbb dq(X_p)=1/3.
$$

任意の $W=W_q\partial_q+W_p\partial_p$ について元の方程式を検算すると

$$
\Omega(X_p,W)=3(0\cdot W_q-(1/3)W_p)
=-W_p=-\mathbb dp(W).
$$
<!-- solution-end -->

<a id="ex-aqg22-a02"></a>

### 演習 AQG22-A2：零方向と観測量

- Level: A

$(q,p,y)$ 上で $\Omega=\mathbb dp\wedge\mathbb dq$ とする。$F=q+y$ と $G=qp$ それぞれのHamilton方向の存在を判定せよ。

<!-- solution-start -->
$W=\partial_y$ に対して左辺は零ですが $-\mathbb dF(W)=-1$。従って $F$ の方向は存在しません。$G$ について $X=a\partial_q+b\partial_p+c\partial_y$ とおくと $bW_q-aW_p=-pW_q-qW_p$ なので $a=q,b=-p$、$c$ は任意です。$y$ を除いた商では $c$ の曖昧さは消えます。
<!-- solution-end -->

<a id="ex-aqg22-a03"></a>

### 演習 AQG22-A3：両端零の反転

- Level: A

$L=1$、$R_0,\kappa_G>0$ とし、両端零の放射模型で重み $f(V)=2V-1$ のHamilton方向を求めよ。

<!-- solution-start -->
$\int_0^1(2V-1)dV=[V^2-V]_0^1=0$ なので[境界条件付き反転](#prop-aqg22-boundary-inverse)の存在条件を満たします。$X_f=-\kappa_G(V^2-V)/R_0$。両端で零であり、$R_0 X_f'/\kappa_G=-(2V-1)$ なので積分方程式も成立します。
<!-- solution-end -->

<a id="ex-aqg22-a04"></a>

### 演習 AQG22-A4：平滑化括弧の符号

- Level: A

$L=1$、$R_0,\kappa_G>0$、符号反転端点条件で $f=1,g(V)=V$ とする。$\{F_f,F_g\}$ を求めよ。

<!-- solution-start -->
[境界条件付き反転](#prop-aqg22-boundary-inverse)より $X_g=\kappa_G(1/4-V^2/2)/R_0$。$\mathbb dF_f(X_g)=\int_0^1 X_g\,dV$ なので $\kappa_G(1/4-1/6)/R_0=\kappa_G/(12R_0)$。逆順では $X_f=\kappa_G(1/2-V)/R_0$ なので $\int_0^1 V X_f\,dV=\kappa_G(1/4-1/3)/R_0=-\kappa_G/(12R_0)$ です。
<!-- solution-end -->

<a id="ex-aqg22-b01"></a>

### 演習 AQG22-B1：周期端点と核

- Level: B

同じ定数背景の放射形式を $U(L)=U(0)$ の滑らかな関数空間へ制限する。核、$F_f$ の方向の存在条件、存在する場合の全解を求めよ。

<!-- solution-start -->
端点の積の差は零なので、[境界条件付き反転](#prop-aqg22-boundary-inverse)の証明と同じく内点の試験関数から $X_f'=-\kappa_G f/R_0$ を得ます。積分して

$$
X_f(V)=C-\frac{\kappa_G}{R_0}\int_0^V f(u)\,du.
$$

周期端点条件は $\int_0^L f\,dV=0$ と同値で $C$ は自由です。$f=0$ なら定数関数がすべて核で、逆に微分零なら定数なので核は定数方向だけです。

積分零の重み $g$ では $\mathbb dF_g(C)=C\int_0^L g\,dV=0$ なので括弧は定数の選択に依存しません。
<!-- solution-end -->

<a id="ex-aqg22-b02"></a>

### 演習 AQG22-B2：別の二モード

- Level: B

$L=1$、固定面積 $R_0>0$、$Z=su+tv$、$u(V)=V(1-V)$、$v(V)=V^2u(V)$ とする。零形状背景で2形式の係数と括弧 $\{s,t\}$ を求めよ。

<!-- solution-start -->
$v'=2Vu+V^2u'$ なので、$u'v-v'u=V^2u'u-(2Vu+V^2u')u=-2Vu^2$ です。従って

$$
\int_0^1 (u'v-v'u)dV
=-2(1/4-2/5+1/6)=-1/30.
$$

[AQG21の放射2形式](../AQG21/index.md#prop-aqg21-radiative-pullback)に代入すると $\Omega_{st}=-R_0/(60\kappa_G)$ です。行列は $(-R_0/(60\kappa_G))J$ なので[行列反転](#prop-aqg22-matrix-inverse)から $\{s,t\}=60\kappa_G/R_0$。両モードは両端零であり、係数が非零なので二モード内で非退化です。連続空間全体の反転とは別の主張です。
<!-- solution-end -->

<a id="ex-aqg22-b03"></a>

### 演習 AQG22-B3：線形観測量から非線形観測量へ

- Level: B

固定背景の符号反転模型で $L=1$、$y=F_1,z=F_V$、$c=\kappa_G/(12R_0)$ とする。$\{y,z\}=c$ を用いて $\{y^2,z^2\}$ と三つ組 $(y^2,z^2,y)$ のJacobi巡回和を求めよ。

<!-- solution-start -->
[平滑化括弧](#prop-aqg22-smeared-brackets)の連鎖律から $\{y^2,z^2\}=4cyz$ です。巡回和の各項は

$$
\begin{aligned}
\{\{y^2,z^2\},y\}&=4c y\{z,y\}=-4c^2 y,\\
\{\{z^2,y\},y^2\}&=\{-2cz,y^2\}=4c^2y,\\
\{\{y,y^2\},z^2\}&=0.
\end{aligned}
$$

和は零です。$c$ が固定されているので、その微分による追加項はありません。
<!-- solution-end -->

<a id="ex-aqg22-c01"></a>

### 演習 AQG22-C1：面積依存の混合とJacobi

- Level: C

$A>0$、$\chi,s,t\in\mathbb R$、$\kappa_G>0$ とする。ポテンシャルを $\Theta=A\mathbb d\chi/\kappa_G-A^2s\mathbb dt/(60\kappa_G)$ とする。外微分を求め、閉性と非退化性を確認せよ。さらに $\{A,\chi\},\{s,t\},\{\chi,s\}$ を求め、三つ組 $(\chi,s,t)$ のJacobi恒等式を検算せよ。

<!-- solution-start -->
積を微分して

$$
\Omega=\frac1{\kappa_G}\mathbb dA\wedge\mathbb d\chi
-\frac{A^2\mathbb ds\wedge\mathbb dt+2As\mathbb dA\wedge\mathbb dt}{60\kappa_G}.
$$

$A^2$ の微分は $2A\mathbb dA$ なので混合項が不可欠です。外微分を取ると、角項は零となり、残る二項は

$$
\begin{aligned}
\mathbb d\Omega
&=-\frac{2A}{60\kappa_G}\mathbb dA\wedge\mathbb ds\wedge\mathbb dt
-\frac{2A}{60\kappa_G}\mathbb ds\wedge\mathbb dA\wedge\mathbb dt\\
&=0.
\end{aligned}
$$

ここで $\mathbb dA\wedge\mathbb dA=0$ と外積の反対称性を使いました。

[面積依存二モードの閉形式模型](#prop-aqg22-closed-mode-model)と同じ方法で座標を取り直します。

$$
p=A/\kappa_G,\qquad P=-A^2s/(60\kappa_G).
$$

逆変換は $A=\kappa_G p,\ s=-60P/(\kappa_G p^2)$。$p>0$ で順変換・逆変換がともに滑らかです。ポテンシャルは $\Theta=p\mathbb d\chi+P\mathbb dt$、外微分は $\mathbb dp\wedge\mathbb d\chi+\mathbb dP\wedge\mathbb dt$ となり、命題と同じ可逆な二つの正準ブロックを持つので非退化です。

[SYM4の正準座標の括弧](../../../幾何系/SYM/SYM4/index.md#prop-sym4-coordinate-bracket)を $\omega=-\Omega$ に適用し、

$$
\begin{aligned}
\{A,\chi\}&=-\kappa_G,\\
\{s,t\}&=60/(\kappa_G p^2)=60\kappa_G/A^2,\\
\{\chi,s\}&=120P/(\kappa_G p^3)=-2\kappa_G s/A.
\end{aligned}
$$

$\{\chi,t\}=\{A,t\}=0$ も正準式から従います。巡回和の第1項は

$$
\{\chi,\{s,t\}\}
=\kappa_G\partial_A(60\kappa_G/A^2)
=-120\kappa_G^2/A^3.
$$

第2項 $\{s,\{t,\chi\}\}$ は零、第3項は

$$
\{t,\{\chi,s\}\}
=-2\kappa_G\{t,s/A\}
=120\kappa_G^2/A^3.
$$

従って和は零です。混合括弧を零に置き換えると第1項が残ります。
<!-- solution-end -->

## 5. まとめ

光的初期データの括弧は、許容方向に制限した2形式の反転から得られます。有限モードでは逆行列を、連続な放射部分では境界条件を含む逆作用素を求めました。核が零であっても逆の定義域は別に確かめる必要があります。面積を可変にすると混合項が生じ、Jacobi恒等式にはそれが不可欠です。次講では、復元した境界電荷をHamiltonianとして観測量の変化を考えます。
