# AQG13 光的制約方程式 II

[前講の面積制約](../AQG12/index.md#thm-aqg12-radius-integral)で、形状と交差面の面積・膨張を与えれば切断面計量を復元できました。しかし、切断面の物差しを知っても、時空の中で二本の光的法線がどう変化するかは分かりません。今回は真空方程式の残りの投影を使って接続を光線に沿って運び、二枚の面が同じ交差面のデータを共有する条件を調べます。

## 1. 切断面上の接続を分解する

滑らかな四次元時空で符号 $(-,+,+,+)$ を用います。$g$ は時空計量、$\Lambda$ は宇宙定数、$\nabla$ は時空計量の[Levi-Civita接続](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)です。

[曲率作用素](../../../幾何系/GEO/GEO16/index.md#def-geo16-curvature)は

$$
R(X,Y)Z=\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z
$$

とし、$\operatorname{Ric}(Y,Z)$ は $X\mapsto R(X,Y)Z$ の跡とします。[GR6のLorentz時空のRicci曲率](../../GR/GR6/index.md#def-gr6-ricci-scalar)と自由添字の順序が逆です。[Ricci曲率の対称性](../../../幾何系/GEO/GEO16/index.md#prop-geo16-ricci-symmetric)をLorentz直交枠の符号付き縮約に拡張した[GR6の命題](../../GR/GR6/index.md#prop-gr6-orthonormal-contraction)により、同じテンソルになります。

[Einstein方程式とRicci集束条件](../../GR/GR35/index.md#prop-gr35-ricci-convergence)で物質テンソルを零とした真空方程式 $\operatorname{Ric}=\Lambda g$ を用います。

光的初期面 $H$ 上で、交差面 $S$ からのアフィン媒介を $s$、光線ラベルを $y^A$（$A=1,2$）とします。光線が交差せず、切断面計量が正定値である区間だけを扱います。

[横断切断面の正定値計量](../AQG9/index.md#prop-aqg9-cut-metric)を用い、接ベクトルと計量を次のように表します。

$$
k=\partial_s,\qquad E_A=\partial_{y^A},\qquad q_{AB}=g(E_A,E_B).
$$

座標基底なので $[k,E_A]=0$、アフィン媒介なので $\nabla_k k=0$ です。光線ラベル $y$ を固定した成分の微分を、前講と同じく

$$
F'=\partial_s F=\frac{d}{ds}F(s,y)
$$

と書きます。テンソルに対する $\partial_s$ はこの座標基底での成分微分であり、共変微分 $\nabla_k$ とは区別します。$I$ は二次の単位行列、$\operatorname{diag}(a,b)$ は対角行列です。$dy^A$ は $dy^A(E_B)=\delta^A_B$ を満たす双対基底です。

補助光的法線 $\ell$ は各切断面に直交し、$g(k,\ell)=-1$ です。$\ell$ は $H$ から出る向きであって、ここではその方向への座標微分を指定していません。

[AQG11の法線接続1形式](../AQG11/index.md#def-aqg11-normal-connection)は $\zeta_A=g(\nabla_{E_A}k,\ell)$ でした。本講では論文の $\varpi$ と同符号になるよう $\omega_A=-\zeta_A$ と書きます。$\omega_A$ は法線の規格化の角方向の変化を測る成分です（[光学分解](../../GR/GR34/index.md#def-gr34-null-optics)の反対称な回転テンソルとは別物です）。

[AQG10の光学分解](../AQG10/index.md#prop-aqg10-radius-equation)で扱った光線方向の変化を $\chi_{AB}=g(\nabla_{E_A}k,E_B)=\partial_s q_{AB}/2$、反対方向の変化を $C_{AB}=g(\nabla_{E_A}\ell,E_B)$ と書きます。後者も対称です。実際、計量両立性から $C_{AB}-C_{BA}=-g(\ell,[E_A,E_B])=0$ です。

$D$ は各切断面の計量 $q$ のLevi-Civita接続であり、$D_A=D_{E_A}$ は $s$ を固定した角方向の共変微分です。スカラーには $D_A f=\partial_{y^A}f$ となります。角添字 $A,B,C,D$ は $1,2$ を動き、上下の反復添字は和を取ります。逆行列の成分を $q^{AB}$ とし、例えば $U_A{}^B=q^{BC}U_{AC}$ と添字を上げます。上付き二添字は両方を上げた成分です。

[面積・形状分解](../AQG10/index.md#def-aqg10-area-shape)を使い、$s$ に依存しない基準密度 $b_0(y)>0$ に対して

$$
q=\rho^2h,\qquad \rho>0,\qquad \det h=b_0^2
$$

とします。すると $\sqrt{\det q}=\rho^2 b_0$ です。二つの方向の膨張と跡零成分をそれぞれ

$$
\begin{aligned}
\theta&=q^{AB}\chi_{AB}, & \tau&=q^{AB}C_{AB},\\
\sigma&=\chi-\frac{\theta}{2}q, & T&=C-\frac{\tau}{2}q
\end{aligned}
$$

と表します。一般の対称二階テンソル $U$ の跡零部分は

$$
U^{\rm TF}=U-\frac{q^{AB}U_{AB}}{2}q
$$

です。二次元では $q^{AB}q_{AB}=2$ なので、確かに $q^{AB}U^{\rm TF}_{AB}=0$ です。正規直交基底では $q_{AB}=\delta_{AB}$ なのでこの縮約は行列の対角成分の和になりますが、一般座標での行列の跡とは異なります。

時空接続を基底 $k,\ell,E_1,E_2$ で展開すると

$$
\nabla_{E_A}k=\chi_A{}^B E_B+\omega_A k,\qquad
\nabla_{E_A}\ell=C_A{}^B E_B-\omega_A\ell.
$$

例えば第一式では $g(\nabla_{E_A}k,k)=0$ が $\ell$ 成分を消し、$\ell$ との内積 $-\omega_A$ が $k$ 成分の係数を定めます。第二式の係数は $E_A(g(k,\ell))=0$ から逆符号になります。さらに

$$
\nabla_{E_A}E_B=D_{E_A}E_B+C_{AB}k+\chi_{AB}\ell,
$$

$$
\nabla_k E_A=\chi_A{}^B E_B+\omega_A k,\qquad
\nabla_k\ell=\omega^B E_B.
$$

第一式は $k,\ell$ との内積がそれぞれ $-\chi_{AB},-C_{AB}$ であり、切断面成分は計量両立かつ捩率零なので $D$ となることから従います。第二式は捩率零と $[k,E_A]=0$、第三式は $k,\ell$ との内積が零で、$g(\nabla_k\ell,E_A)=-g(\ell,\nabla_k E_A)=\omega_A$ となることから従います。従って $q,\chi,\omega,C$ が分かれば、$H$ に接する方向での接続の全成分が分かります。

## 2. 法線接続を運ぶ

$\operatorname{Ric}(k,E_A)=0$ は、角方向への光線の変化を制約します。面積制約を解いて $q$ が分かれば、$\theta,\sigma$ とそれらの角微分も計算できます。するとこの方程式は未知の $\omega$ の一次方程式になります。

<a id="prop-aqg13-normal-transport"></a>

<!-- formal-statement-start -->
> **命題（光的法線接続の輸送式）**
> 滑らかな四次元Lorentz時空の光的超曲面で、アフィン媒介 $s$ の接ベクトル $k$ と可換な切断面座標基底 $E_A$ を用いる。$q$ を正定値切断面計量、$D$ をそのLevi-Civita接続、$\ell$ を $g(k,\ell)=-1$ の補助光的法線とする。曲率とRicciの符号は第1節の規約とする。$\omega_A=-g(\nabla_{E_A}k,\ell)$、$\chi_{AB}=\partial_s q_{AB}/2$、$\theta=\operatorname{tr}_q\chi$、$\sigma=\chi-\theta q/2$ とすると、

$$
\operatorname{Ric}(k,E_A)
=\partial_s\omega_A+\theta\omega_A+D_B\chi_A{}^B-D_A\theta.
$$

> 真空では、面積・形状分解 $q=\rho^2 h$ の正値区間上で

$$
\omega_A(s)=\frac{\rho(0)^2\omega_A(0)}{\rho(s)^2}
+\frac{1}{\rho(s)^2}\int_0^s \rho(t)^2
\left(\frac12 D_A\theta-D_B\sigma_A{}^B\right)(t)\,dt.
$$

> 各光線ラベルを固定したとき、これは任意の初期1形式に対する唯一の解である。
<!-- formal-statement-end -->

見取り図：Ricci縮約を角方向の跡と二つの光的方向の項に分けます。接続の分解を代入すると混合積が相殺し、残る一次式に面積倍率 $\rho^2$ を掛けると積の微分になります。

<!-- proof-start -->
### 証明

光的基底の逆計量は光的ブロックの非対角成分が $-1$、角ブロックが $q^{-1}$ です。よって

$$
\operatorname{Ric}(k,E_A)
=q^{BC}g(R(E_B,E_A)k,E_C)
-g(R(k,E_A)k,\ell).
$$

[Ricci曲率の対称性](../../../幾何系/GEO/GEO16/index.md#prop-geo16-ricci-symmetric)のLorentz版（[GR6の符号付き縮約と対称性](../../GR/GR6/index.md#prop-gr6-orthonormal-contraction)）により、ここでは $\operatorname{Ric}(E_A,k)$ の跡を計算しています。省いたもう一項 $-g(R(\ell,E_A)k,k)$ は、[曲率テンソルの対称性](../../../幾何系/GEO/GEO16/index.md#thm-geo16-curvature-symmetries)の後二変数の反対称性により零です。この代数的対称性は計量両立性・捩率零から従います。

角方向の項を計算するため $\nabla_{E_A}k=\chi_A{}^D E_D+\omega_A k$ を微分します。切断面成分を取って添字 $A,B$ を反対称化すると

$$
(R(E_B,E_A)k)^{\rm tan}
=(D_B\chi_A{}^C-D_A\chi_B{}^C
+\omega_A\chi_B{}^C-\omega_B\chi_A{}^C)E_C.
$$

ここで $D_B\chi_A{}^C$ の下付き添字への接続項は、$D$ の捩率零により反対称化で相殺します。角方向の跡は $D_B\chi_A{}^B-D_A\theta+\theta\omega_A-\omega_B\chi_A{}^B$ です。

一方 $R(k,E_A)k=\nabla_k(\nabla_{E_A}k)$ です。$\nabla_k E_B=\chi_B{}^C E_C+\omega_B k$ を用いると $k$ 成分は $\partial_s\omega_A+\chi_A{}^B\omega_B$ となります。$\ell$ との内積に負号を付けたものはこの係数なので、角方向の跡と足せば混合積が消えて第一式を得ます。

真空では $g(k,E_A)=0$ より左辺が零です。$D_B q_{AC}=0$ と $\chi=\sigma+\theta q/2$ から

$$
\partial_s\omega_A+\theta\omega_A
=\frac12 D_A\theta-D_B\sigma_A{}^B.
$$

[面積半径密度の発展式](../AQG10/index.md#prop-aqg10-radius-equation)で $\theta=2\rho'/\rho$ でした。従って $\partial_s(\rho^2)=\theta\rho^2$、両辺に $\rho^2$ を掛けると左辺が $\partial_s(\rho^2\omega_A)$ になります。積分して $\rho^2>0$ で割れば主張の式です。逆にこれを微分すれば方程式と初期条件を満たします。二解の差について $\partial_s(\rho^2\Delta\omega_A)=0$、初期差は零なので一意です。
<!-- proof-end -->

例えば $q=(1+s)^2I$、$s\ge0$ の平面ラベル模型では、計量成分は座標基底の内積の行列です。非零の $X=x^AE_A$ に対し

$$
q(X,X)=(1+s)^2((x^1)^2+(x^2)^2)>0.
$$

したがって正定値であり、切断面の変形と逆計量は

$$
\chi=(1+s)I,\qquad q^{-1}=(1+s)^{-2}I.
$$

縮約と跡零射影から

$$
\theta=\frac{2}{1+s},\qquad \sigma=\chi-\frac{\theta}{2}q=0
$$

となり、いずれも角方向に一定です。従って源が零で、$\omega(0)=dy^1$ なら $\omega(s)=(1+s)^{-2}dy^1$ です。直接微分して

$$
\partial_s\omega_1=-2(1+s)^{-3},\qquad
\theta\omega_1=2(1+s)^{-3}
$$

と相殺することも確かめられます。面積が増すと源のない接続成分は薄まります。この例は輸送方程式の解で、時空全体の解を指定したものではありません。

## 3. 反対方向の膨張とせん断を運ぶ

切断面に固有の曲率も接続を決めます。$R[q]$ を二次元計量のスカラー曲率、$K=R[q]/2$ をGauss曲率とします。[断面曲率によるRiemann曲率テンソルの決定](../../../幾何系/GEO/GEO16/index.md#thm-geo16-sectional-determines-riemann)に従い二次元の曲率は $K$ 一つで決まり、正規直交基底で曲率の反対称性から独立成分は $g(R^q(e_1,e_2)e_2,e_1)=K$ だけなので、切断面固有のRicciテンソルは $Kq$ です。

$\omega^A=q^{AB}\omega_B$、$|\omega|_q^2=q^{AB}\omega_A\omega_B$、$D_{(A}\omega_{B)}=(D_A\omega_B+D_B\omega_A)/2$ とします。

<a id="prop-aqg13-transverse-transport"></a>

<!-- formal-statement-start -->
> **命題（反対側光的第二基本形式の輸送式）**
> [法線接続の輸送式](#prop-aqg13-normal-transport)の仮定のもと、真空方程式 $\operatorname{Ric}=\Lambda g$ が成り立つとする。$C_{AB}=g(\nabla_{E_A}\ell,E_B)$、$\tau=\operatorname{tr}_q C$、$T=C-\tau q/2$ とする。このとき

$$
\partial_s\tau+\theta\tau
=\Lambda-\frac12 R[q]+D_A\omega^A+|\omega|_q^2,
$$

$$
(\partial_s T)^{\rm TF}
=\frac{\theta}{2}T-\frac{\tau}{2}\sigma
+(D_{(A}\omega_{B)}+\omega_A\omega_B)^{\rm TF}.
$$

> 微分 $\partial_s T$ は固定した光線ラベルで共変成分を微分する。跡零射影はその時点の $q$ で行う。
<!-- formal-statement-end -->

見取り図：角方向のRicciテンソルを切断面固有の曲率と法線方向への曲率に分けます。その跡から $\tau$ の式、跡零部分から $T$ の式を取り出します。

<!-- proof-start -->
### 証明

まず $\nabla_{E_A}E_B=D_{E_A}E_B+C_{AB}k+\chi_{AB}\ell$ を角方向に微分し、切断面成分を反対称化します。曲率の角方向の跡を $P_{AB}=q^{CD}g(R(E_C,E_A)E_B,E_D)$ と置くと、固有接続から $Kq_{AB}$ が生じ、法線成分から

$$
P_{AB}=Kq_{AB}+\theta C_{AB}+\tau\chi_{AB}
-\chi_A{}^D C_{DB}-C_A{}^D\chi_{DB}
$$

が得られます。例えば $\nabla_{E_C}(C_{AB}k+\chi_{AB}\ell)$ の接成分は $C_{AB}\chi_C{}^D E_D+\chi_{AB}C_C{}^D E_D$。跡を取ると $\theta C_{AB}+\tau\chi_{AB}$ となり、$C,A$ を交換した項が最後の二項を与えます。

混合項を $M_{AB}=g(R(k,E_A)\ell,E_B)$ とします。$\nabla_k\ell=\omega^D E_D$ と $\nabla_{E_A}\ell=C_A{}^D E_D-\omega_A\ell$ から

$$
M_{AB}=q_{BD}\partial_s C_A{}^D
+C_A{}^D\chi_{DB}-\omega_A\omega_B-D_A\omega_B.
$$

逆計量の微分を避けるため $C_{AB}=q_{BD}C_A{}^D$ を微分すると $q_{BD}\partial_s C_A{}^D=\partial_s C_{AB}-2\chi_{BD}C_A{}^D$ です。よって

$$
M_{AB}=\partial_s C_{AB}-C_A{}^D\chi_{DB}
-\omega_A\omega_B-D_A\omega_B.
$$

[曲率テンソルの対称性](../../../幾何系/GEO/GEO16/index.md#thm-geo16-curvature-symmetries)を用います。$\operatorname{Rm}(X,Y,Z,W)=g(R(X,Y)Z,W)$ と書くと、後二変数の反対称性により第一の混合項は

$$
-\operatorname{Rm}(k,E_A,E_B,\ell)
=\operatorname{Rm}(k,E_A,\ell,E_B)=M_{AB}.
$$

第二の混合項には対交換と前二変数の反対称性を順に用い、

$$
-\operatorname{Rm}(\ell,E_A,E_B,k)
=-\operatorname{Rm}(E_B,k,\ell,E_A)
=\operatorname{Rm}(k,E_B,\ell,E_A)=M_{BA}
$$

となります。したがって

$$
\operatorname{Ric}(E_A,E_B)=P_{AB}+M_{AB}+M_{BA}.
$$

ここで逆計量と跡の微分を区別します。$q^{AB}q_{BC}=\delta^A_C$ を微分し、$\partial_s q_{BC}=2\chi_{BC}$ を代入すると

$$
(\partial_s q^{AB})q_{BC}+2q^{AB}\chi_{BC}=0.
$$

$q^{CD}$ を掛ければ $\partial_s q^{AD}=-2\chi^{AD}$ です。従って $\tau=q^{AB}C_{AB}$ の積の微分則は

$$
\partial_s\tau=-2\chi^{AB}C_{AB}+q^{AB}\partial_s C_{AB}
$$

となります。$J=\chi^{AB}C_{AB}$ と略記すると

$$
q^{AB}P_{AB}=R[q]+2\theta\tau-2J,
$$

$$
q^{AB}M_{AB}=\partial_s\tau+J-|\omega|_q^2-D_A\omega^A.
$$

真空方程式の跡は $2\Lambda$ なので、$J$ が相殺して第一式を得ます。

跡零部分について、二次元では

$$
(\chi_A{}^D C_{DB}+C_A{}^D\chi_{DB})^{\rm TF}
=\theta T_{AB}+\tau\sigma_{AB}.
$$

実際、一点の正規直交基底では添字を上げても成分が変わらないため、縮約 $\sigma_A{}^D T_{DB}$ は通常の行列積です。対称性から非対角成分は等しく、跡零条件から二つの対角成分は互いに逆符号なので、

$$
\sigma=\begin{pmatrix}a&b\\b&-a\end{pmatrix},\qquad
T=\begin{pmatrix}c&d\\d&-c\end{pmatrix}
$$

と表せます。逆にこの形の行列は対称かつ跡零です。行と列を交換する転置を $\mathsf T$ で表すと、積は

$$
\sigma T=\begin{pmatrix}ac+bd&ad-bc\\bc-ad&ac+bd\end{pmatrix},
\qquad T\sigma=(\sigma T)^{\mathsf T}.
$$

従って積の和は $2(ac+bd)I$ です。$\chi=\theta I/2+\sigma$、$C=\tau I/2+T$ の積の和を展開すると、跡零部分には $\theta T+\tau\sigma$ だけが残ります。

$P+M+M^{\mathsf T}=\Lambda q$ の跡零部分を取り、上の積の和を代入すると

$$
0=2(\partial_s C)^{\rm TF}-\theta T-\tau\sigma
-2(D_{(A}\omega_{B)}+\omega_A\omega_B)^{\rm TF}.
$$

また $C=T+\tau q/2$ と $\partial_s q=2\chi$ から $(\partial_s C)^{\rm TF}=(\partial_s T)^{\rm TF}+\tau\sigma$。代入して第二式を得ます。
<!-- proof-end -->

初期面 $H$ と区別して既知の源を

$$
\mathcal H=\Lambda-R[q]/2+D_A\omega^A+|\omega|_q^2
$$

とします。$\rho^2$ を積分因子にすると、膨張の解は

$$
\tau(s)=\frac{\rho(0)^2\tau(0)+\int_0^s \rho(t)^2 \mathcal H(t)\,dt}{\rho(s)^2},
$$

$\omega$ は先に求めたので右辺は既知です。

例えば平坦時空の外向き光円錐を考えます。極座標で時空計量は $g=-dt^2+dr^2+r^2\gamma$、$\gamma$ は単位球面計量であり、$R>0$ を始点の半径として $r=R+s>0$ とします。$s$ はアフィン媒介、$t$ は時空の時間座標です。

$$
q=r^2\gamma,\qquad k=\partial_t+\partial_r,\qquad
\ell=(\partial_t-\partial_r)/2.
$$

この規格化では $g(k,k)=g(\ell,\ell)=0$、$g(k,\ell)=(-1-1)/2=-1$ です。角基底 $E_A$ との内積も零で、$q=r^2\gamma$ は $r>0$ で正定値です。$k(r)=1$、$\ell(r)=-1/2$ で、$t,r$ 方向の計量成分が一定で角との混合成分も零なので $\nabla_k k=0$ です。

座標基底で $\partial_t,\partial_r$ と $E_A$ が可換であることと、[Lorentz計量のKoszul表示](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)を使うと、$U=\partial_t,\partial_r$ に対して

$$
2g(\nabla_{E_A}U,E_B)=U(q_{AB}),
\qquad
g(\nabla_{E_A}U,\partial_t)=g(\nabla_{E_A}U,\partial_r)=0
$$

となります。第一式は角と $U$ の混合計量成分が零であること、第二式は $t,r$ ブロックが角方向に一定であることからです。従って $\omega=0$ であり、$k(q_{AB})=2r\gamma_{AB}$、$\ell(q_{AB})=-r\gamma_{AB}$ より $\chi=q/r$、$\theta=2/r$ です。第二基本形式とその跡は

$$
C=-\frac{q}{2r},\qquad \tau=-\frac1r,\qquad T=\sigma=0.
$$

[球面の曲率の計算例](../../../幾何系/GEO/GEO16/index.md#ex-geo16-a04)から $R[q]=2/r^2$ です。第一式の左辺は

$$
\partial_s\tau+\theta\tau=\frac{1}{r^2}-\frac{2}{r^2}=-\frac{1}{r^2}
$$

となり、右辺も $-1/r^2$ です。第二式は両辺零です。反対方向への膨張は、角方向の曲率によっても変わります。

## 4. 順に解けば接続が定まる

跡零の式は未知量 $T$ の全成分を微分する式ではないように見えます。しかし $q^{AB}T_{AB}=0$ を微分すれば $q^{AB}\partial_s T_{AB}=2\chi^{AB}T_{AB}$ です。そのため不足した跡の成分も定まり、通常の線形常微分方程式に戻せます。

<a id="thm-aqg13-connection-ivp"></a>

<!-- formal-statement-start -->
> **定理（光的接続制約の逐次積分）**
> 正値区間 $[0,L]$ 上の滑らかな切断面計量 $q=\rho^2 h$ が面積制約を満たすとする。交差面で滑らかな1形式 $\omega(0)$ と対称テンソル $C(0)$、宇宙定数 $\Lambda$ を与える。
>
> 各光線上で[法線接続の輸送式](#prop-aqg13-normal-transport)と[反対側光的第二基本形式の輸送式](#prop-aqg13-transverse-transport)を順に解くと、唯一の $\omega,\tau,T$ が得られる。
> $T$ は全区間で対称かつ跡零であり、第二基本形式は $C=T+\tau q/2$ と復元される。
<!-- formal-statement-end -->

見取り図：$\omega,\tau$ は積分式で解きます。次に跡零条件の微分を使って $T$ の三つの対称成分を解く一次系を作り、その解が跡零条件を保つことを確かめます。

<!-- proof-start -->
### 証明

[法線接続の積分式](#prop-aqg13-normal-transport)と[反対方向の膨張の輸送式](#prop-aqg13-transverse-transport)を順に使います。最初の二つの積分式は正の $\rho^2$ で割るため連続で一意な解を与えます。角微分を行う場合、滑らかな入力と正値性により各コンパクトな角近傍で積分の被積分関数およびその角微分は連続で有界です。従って角微分は積分の中に入れられます。

[反対側光的第二基本形式の輸送式](#prop-aqg13-transverse-transport)の既知の跡零源を、交差面 $S$ とは区別して

$$
F_{AB}=(D_{(A}\omega_{B)}+\omega_A\omega_B)^{\rm TF}-\tau\sigma_{AB}/2
$$

とします。$T$ の方程式を

$$
\partial_s T=\frac{\theta}{2}T+F+(\chi^{AB}T_{AB})q
$$

と書けます。初期値は $T(0)=C(0)-\operatorname{tr}_{q(0)}(C(0))q(0)/2$ です。この式は対称成分 $(T_{11},T_{12},T_{22})$ の実三次元の一次系 $x'=B(s)x+f(s)$ です。$B,f$ は連続で、$F,q,\chi,\theta$ は既知です。

存在と一意性を確かめます。$g(s)=x(0)+\int_0^s f(t)dt$、$(Jz)(s)=\int_0^s B(t)z(t)dt$ と置けば $x=g+Jx$ です。区間上の行列作用素ノルムの最大値を $M$ とし、$|z|\le N$ なら

$$
|(J^n z)(s)|\le N M^n s^n/n!
$$

です。$n=0$ は仮定で、$n$ から $n+1$ は $M\int_0^s NM^nt^n/n!\,dt=NM^{n+1}s^{n+1}/(n+1)!$ によります。従って $\sum_{n\ge0}J^ng$ は一様収束し、$J$ は一様ノルムで連続なので和が積分式を満たします。差 $d=Jd$ は $d=J^nd$ と上の評価から零です。積分式を微分して一次系を得ます。

最後に $z=q^{AB}T_{AB}$ と置きます。$\partial_s q^{AB}=-2\chi^{AB}$、$\operatorname{tr}_q F=0$ なので

$$
z'=-2\chi^{AB}T_{AB}+\frac{\theta}{2}z
+2\chi^{AB}T_{AB}=\frac{\theta}{2}z.
$$

初期値 $z(0)=0$ から $(z/\rho)'=0$、よって $z=0$。このとき全成分の方程式を跡零射影すれば元の式が戻ります。対称成分だけを解いたので対称性も保たれます。以上より $C$ が一意に決まります。
<!-- proof-end -->

ここで復元したのは $H$ に沿う方向の接続です。$\nabla_\ell k$ のように面を出る方向の微分や時空内部の全方程式は指定していません。正値性が失われれば逆計量も積分因子も使えなくなります。

## 5. 交差面で二つの解を接続する

ここでは $d_S f(X)=X(f)$ を切断面上の関数の微分とします。角座標では $d_S f=(\partial_{y^A} f)dy^A$ です。角ラベルが異なる二枚の切断面の表示を比較するため、角ラベルを対応させる微分同相（滑らかで逆写像も滑らかな写像）$Y:S_+\to S_-$ による1形式の引き戻しを $(Y^*\alpha)(X)=\alpha(dY(X))$ とします。ここで $dY$ は写像 $Y$ の微分です。

二枚の面 $H_+,H_-$ の交差面で、片側の光線方向は他方の補助法線方向に当たります。共通角ラベルで $k_+=k,\ k_-=\ell$、$g(k,\ell)=-1$ とします。[形状データと交差面整合](../AQG11/index.md#prop-aqg11-shape-data)により $q_+(0)=q_-(0)$ を課し、残りの初期値を決めます。

<a id="prop-aqg13-corner-matching"></a>

<!-- formal-statement-start -->
> **命題（交差面の法線接続の整合条件）**
> 横断する二枚の光的初期面の共通切断面 $S$ 上で、規格化された法線を互いに交換して用いるとき、両面から計算した法線接続は

$$
\omega_+(0)+\omega_-(0)=0,
\qquad C_+(0)=\chi_-(0),\quad C_-(0)=\chi_+(0)
$$

> を満たす。角ラベルが異なるときは同じ切断面へ引き戻して比較する。
>
> より一般に、光的法線 $L,N$ が $g(L,N)=-m$、$m>0$ を満たすとし、それぞれの補助法線を $N/m,L/m$ とする。このとき $\omega_L=-g(\nabla L,N/m)$、$\omega_N=-g(\nabla N,L/m)$ の切断面への制限は

$$
\omega_L+\omega_N=d_S\log m
$$

> を満たす。
<!-- formal-statement-end -->

見取り図：共通の規格化された法線を交換すれば、同じ接続の二つの成分が現れます。規格化が異なる場合の差は、法線の内積を角方向に微分して得られます。

<!-- proof-start -->
### 証明

任意の $X\in TS$ について計量両立性から

$$
X(g(L,N))=g(\nabla_XL,N)+g(L,\nabla_XN).
$$

両辺に $-1/m$ を掛ければ左辺は $X(m)/m=X(\log m)$、右辺は $\omega_L(X)+\omega_N(X)$ です。$m=1$ なら零になります。規格化された法線の交換では $H_+$ の補助法線は $H_-$ の光線方向、従って同じ $E_A,E_B$ で計算する $C_+(0)$ は $\chi_-(0)$ と一致します。逆側も同じ内積の等式です。
<!-- proof-end -->

例えば共通角座標で $\omega_+(0)=dy^1$、$\omega_-(0)=-dy^1$ なら整合します。非規格化の $L=k,\ N=e^{y^2}\ell$ なら $m=e^{y^2}$。$\omega_L=\omega_+$、$\omega_N=\omega_-+dy^2$ となり和は $dy^2=d_S\log m$ です。[規格化変換](../AQG11/index.md#prop-aqg11-boost)の $\zeta$ と本講の $\omega=-\zeta$ の符号の違いに注意します。

交差面で指定する法線接続は1形式一つで足り、二方向の $\chi$ はそれぞれの形状と面積勾配から得られます。この値を使って両面で[逐次積分](#thm-aqg13-connection-ivp)を実行します。角ラベルを対応させる上記の写像 $Y$ を用いると、論文の (A.29) は面積要素の引き戻しと $\omega_L+Y^*\omega_N=d_S\log m$ に当たります。面積要素の一致だけでは計量全体の一致は保証されないので、ここでは $q$ 自体の一致も課しています。

## 6. 論文の面積変数との対応

[Chandrasekaranの論文 v1](https://arxiv.org/html/2611.34924v1) の付録A.3では、面積倍率 $A=\rho^2$ と任意の媒介 $v$ を用います。本講のアフィン媒介 $s$ から $ds/dv>0$ の変換をすると $L=\partial_v=(ds/dv)k$ となります。光線ラベルを固定し、正の倍率 $a=ds/dv$ とすると、

$$
\nabla_L L=a k(a)k+a^2\nabla_k k
=\frac{\partial_v a}{a}L=\kappa L,
\qquad \kappa=\partial_v\log a.
$$

この節だけプライムを $v$ 微分（$F'=\partial_v F$）に切り替えます。演習では別途指定しない限り各面のアフィン媒介での微分に戻します。

下付き $ss$ は $\partial_s^2$ を表します。$h^{AB}$ を $h$ の逆計量成分とし、媒介 $w$ による形状変化の二乗を

$$
D_w=h^{AC}h^{BD}(\partial_w h_{AB})(\partial_w h_{CD})
$$

と書きます（角共変微分 $D_A$ とは別の記号です）。[面積制約](../AQG12/index.md#thm-aqg12-radius-integral)は $\rho_{ss}=-D_s\rho/8$ です。連鎖律から

$$
\rho'=a\partial_s\rho,\qquad
\rho''=a^2\rho_{ss}+(\partial_v a)\partial_s\rho,\qquad
D_v=a^2D_s.
$$

従って $\rho''-\kappa\rho'=-D_v\rho/8$ となります。$A'=2\rho\rho'$、$A''=2(\rho')^2+2\rho\rho''$ を代入し、

$$
A''-\left(\kappa+\frac{A'}{2A}\right)A'+\frac14 AD_v=0
$$

を得ます。具体的には $2\rho(\rho''-\kappa\rho')=-AD_v/4$ と $2(\rho')^2=(A')^2/(2A)$ を使いました。論文の形状速度の二乗は $D_v/2$ に当たり、$\mu=\kappa+A'/(2A)$ と書くと (A.30b) に対応します。

$\mu=\partial_v\log(dV/dv)$ となる新しい媒介 $V$ は、$c>0$ として

$$
\frac{dV}{dv}=c\,\rho\frac{ds}{dv},\qquad
\frac{dV}{ds}=c\rho
$$

と選べば得られます。実際に対数を微分すると $\kappa+\rho'/\rho=\mu$ です。さらに $A_V=\partial_V A$、$A_{VV}=\partial_V^2 A$ と書くと、

$$
A'=V'A_V,\qquad A''=(V')^2 A_{VV}+V'' A_V
$$

なので $V''=\mu V'$ を用いれば一次微分項が消えます。形状の微分も $\partial_v h=V'\partial_V h$ なので $D_v=(V')^2D_V$ です。$V'=ca\rho>0$ であるため $(V')^2$ で割ると、(A.31) の式

$$
A_{VV}+\frac14 D_V A=0
$$

となります。これは $\rho>0$ で媒介変換が可能な区間での同じ面積制約です。変換は光線ごとに行い、ここでは角方向の接続の変換までは行っていません。論文の付録B.1の式 (B.2)–(B.5) は非アフィンな面積座標でシフトや接続をさらに成分表示しています。本講はそれらのうち切断面に沿う法線接続と反対側の第二基本形式をアフィン媒介で復元したものです。切断面の移動を含む変分、境界でのシンプレクティック形式の反転 (A.32–A.42) は後続講義で扱います。

## 7. 演習

<a id="ex-aqg13-a01"></a>

### 演習 AQG13-A1：接続成分の符号
- Level: A
- 狙い: 法線の内積から接続成分を読む

規格化した光的法線 $k,\ell$ と切断面基底 $E_A$ がある。$\nabla_{E_1}k=2E_1+3k$ のとき $\omega_1,\zeta_1$ を求め、$\nabla_{E_1}\ell$ の $\ell$ 成分を求めよ。

<!-- solution-start -->
$g(E_1,\ell)=0,\ g(k,\ell)=-1$ より $\zeta_1=g(\nabla_{E_1}k,\ell)=-3$、本講の $\omega_1=3$。$E_1(g(k,\ell))=0$ から $g(k,\nabla_{E_1}\ell)=3$。$\nabla_{E_1}\ell$ の $\ell$ 成分を $a$ と置くと内積は $-a$ だから $a=-3$ である。$\ell$ が光的なので $k$ 成分は零である。
<!-- solution-end -->

<a id="ex-aqg13-a02"></a>

### 演習 AQG13-A2：接続の減衰
- Level: A
- 狙い: 面積積分因子を使う

$q=(2+s)^2 I$、$s\ge0$、$\omega(0)=3dy^2$ とする。$\omega(s)$ を求めよ。

<!-- solution-start -->
$\chi=(2+s)I$、$\theta=2/(2+s)$、$\sigma=0$。$\theta$ の角微分も零なので[法線接続の輸送式](#prop-aqg13-normal-transport)の源は零。$\rho=2+s$、$\rho(0)^2=4$ を積分式に代入し $\omega(s)=12(2+s)^{-2}dy^2$。微分は $-24(2+s)^{-3}dy^2$ で、$\theta\omega=24(2+s)^{-3}dy^2$ と相殺する。始点値は $12/4=3$ である。
<!-- solution-end -->

<a id="ex-aqg13-a03"></a>

### 演習 AQG13-A3：非規格化の角の接続
- Level: A
- 狙い: 法線交換と内積の規格化を区別する

$m=e^{2y^1-y^2}$、$\omega_L=dy^1+dy^2$ とする。整合する $\omega_N$ を求めよ。

<!-- solution-start -->
[交差面の法線接続の整合条件](#prop-aqg13-corner-matching)により $d_S\log m=2dy^1-dy^2$。$\omega_N=d_S\log m-\omega_L=dy^1-2dy^2$。足すと $2dy^1-dy^2$ となる。$m$ が定数のときだけ和は零になる（連結な角領域を考える）。
<!-- solution-end -->

<a id="ex-aqg13-a04"></a>

### 演習 AQG13-A4：跡零条件の微分
- Level: A
- 狙い: 時間で変化する計量を固定計量と区別する

$q=\operatorname{diag}(e^{2s},e^{-2s})$、$T=\operatorname{diag}(e^{2s},-e^{-2s})$ とする。$\operatorname{tr}_q T$ と $\operatorname{tr}_q(\partial_s T)$ を求め、$\operatorname{tr}_q(\partial_s T)=2\chi^{AB}T_{AB}$ を確認せよ。

<!-- solution-start -->
$q^{-1}=\operatorname{diag}(e^{-2s},e^{2s})$ より $\operatorname{tr}_q T=1-1=0$。$\partial_s T=\operatorname{diag}(2e^{2s},2e^{-2s})$ の跡は $2+2=4$。$\chi=\partial_s q/2=\operatorname{diag}(e^{2s},-e^{-2s})$ だから $\chi^{11}=e^{-2s},\chi^{22}=-e^{2s}$、縮約 $\chi^{AB}T_{AB}=1+1=2$ となり二倍すると4。跡零の微分が跡零とは限らない。この例は跡の代数的確認であり、面積制約を仮定していない。
<!-- solution-end -->

<a id="ex-aqg13-b01"></a>

### 演習 AQG13-B1：球面曲率による反対方向の膨張
- Level: B
- 狙い: 曲率項の積分を行う

$\Lambda=0$、$q=(R+s)^2\gamma$（単位球面計量 $\gamma$、$R>0$）、$\omega=0$、$\tau(0)=t_0$ とする。$\tau(s)$ を求め、$t_0=-1/R$ の場合を確認せよ。

<!-- solution-start -->
$r=R+s$、$\theta=2/r$ とする。[球面の曲率の計算例](../../../幾何系/GEO/GEO16/index.md#ex-geo16-a04)より $R[q]=2/r^2$ なので、[反対側光的第二基本形式の輸送式](#prop-aqg13-transverse-transport)から

$$
\tau'+\frac{2}{r}\tau=-\frac{1}{r^2}
$$

を得る。両辺に $r^2$ を掛け、$r'=1$ を用いると

$$
(r^2\tau)'=2r\tau+r^2\tau'=-1.
$$

初期条件を用いて積分すると

$$
r^2\tau=R^2t_0-s,\qquad
\tau=\frac{R^2t_0-s}{(R+s)^2}.
$$

$t_0=-1/R$ なら分子は $-R-s=-r$ となり、$\tau=-1/r$ で平坦光円錐の値と一致する。逆に初期値を変えた解はこの輸送制約を満たしても平坦時空と結論できない。
<!-- solution-end -->

<a id="ex-aqg13-b02"></a>

### 演習 AQG13-B2：面積が一定のときのせん断源
- Level: B
- 狙い: 反対方向の跡零成分を復元する

$q=I,\ \Lambda=0,\ \omega=a\,dy^1$（$a$ は実定数）、$\tau(0)=0,T(0)=0$ とする。$\tau,T,C$ を求めよ。

<!-- solution-start -->
$\chi=\sigma=0,\theta=0$、$q$ は一定で平坦なので $D\omega=0,R[q]=0$、$|\omega|^2=a^2$。[反対側光的第二基本形式の輸送式](#prop-aqg13-transverse-transport)の第一式より $\tau'=a^2$ で $\tau=a^2s$。第二式では $\omega\otimes\omega$ は成分 $\omega_A\omega_B$ を持つ対称テンソルです。$q=I$ でその跡は $a^2$ なので、

$$
T'=(\omega\otimes\omega)^{\rm TF}
=\frac{a^2}{2}\operatorname{diag}(1,-1).
$$

$q$ が一定なので $T'$ は跡零であり、このまま積分して $T=(a^2s/2)\operatorname{diag}(1,-1)$。従って $C=T+\tau I/2=\operatorname{diag}(a^2s,0)$。初期値は零で、$C$ の跡も $a^2s$ と一致する。法線接続が零でなければ、面積が一定でも反対方向の変化は生じる。
<!-- solution-end -->

<a id="ex-aqg13-b03"></a>

### 演習 AQG13-B3：非アフィン面積変数
- Level: B
- 狙い: 論文の面積変数とアフィン媒介の対応を計算する

無せん断で $\rho=1+s$、$s\ge0$、$v=\log(1+s)$ とする。$\kappa,\mu$ を求め、$V(0)=0,c=1$ として $V,A(V)$ を求めよ。

<!-- solution-start -->
ここでは第6節と同じくプライムは $v$ 微分である。媒介変換とその微分から

$$
s=e^v-1,\qquad \frac{ds}{dv}=e^v,\qquad \kappa=\partial_v\log(e^v)=1
$$

を得る。面積変数について

$$
\rho=e^v,\qquad A=e^{2v},\qquad
\frac{A'}{2A}=1,\qquad \mu=2
$$

なので、第6節の変換式から

$$
V'=e^{2v},\qquad V=\frac{e^{2v}-1}{2}.
$$

従って $A(V)=1+2V$ で $A_{VV}=0$、無せん断の方程式を満たす。直接アフィン媒介から計算しても $dV/ds=1+s$、$V=s+s^2/2$ と一致する。
<!-- solution-end -->

<a id="ex-aqg13-b04"></a>

### 演習 AQG13-B4：角微分が接続を生成する
- Level: B
- 狙い: 角方向の源を計量から計算する

$b_0=1$、$q=(1+sy^1)^2 I$、$y^1>0,s\ge0$、$\omega(0)=0$ とする。面積制約を確認し、$\omega(s)$ を求めよ。

<!-- solution-start -->
$h=I,\rho=1+sy^1>0$、$D_s=0,\partial_s^2\rho=0$ なので[面積制約](../AQG12/index.md#thm-aqg12-radius-integral)を満たす。$\sigma=0,\theta=2y^1/(1+sy^1)$。スカラーの角微分は通常の偏微分であり、$D_1\theta=2/(1+sy^1)^2,\ D_2\theta=0$。[法線接続の輸送式](#prop-aqg13-normal-transport)で $\rho^2 D_1\theta/2=1$、第二成分の源は零。積分すると

$$
\omega(s)=\frac{s}{(1+sy^1)^2}dy^1.
$$

$\partial_s(\rho^2\omega_1)=1$ で積分後の方程式を満たし、始点値も零である。無せん断でも膨張が角方向で異なれば接続の源となる。
<!-- solution-end -->

<a id="ex-aqg13-c01"></a>

### 演習 AQG13-C1：二枚の面の接続制約
- Level: C
- 狙い: 面積・角の整合・接続・反対側の曲率を一つの計算にする

共通角ラベルで $q_+(s)=(1+s)^2I,\ q_-(r)=I$、$s,r\ge0$、$\Lambda=0$、規格化した法線を考える。$\omega_+(0)=a\,dy^1$ とする。両面の面積制約と角の整合を確認し、$\omega_\pm,\tau_\pm$ を求めよ。さらに $H_-$ 上で $C_-$ を復元せよ。時空全体の解が得られたか説明せよ。

<!-- solution-start -->
両面の形状は $I$、$\rho_+=1+s,\rho_-=1$ は正で二階微分が零なので[面積制約](../AQG12/index.md#thm-aqg12-radius-integral)を満たす。始点で共通計量は $I$、$\chi_+(0)=I,\chi_-(0)=0$。[交差面の法線接続の整合条件](#prop-aqg13-corner-matching)により $\omega_-(0)=-a\,dy^1$、$C_+(0)=0,C_-(0)=I$、従って $\tau_+(0)=0,\tau_-(0)=2,T_-(0)=0$。

両面とも $\sigma=0$、膨張は角方向に一定である。[法線接続の輸送式](#prop-aqg13-normal-transport)より

$$
\omega_+=\frac{a}{(1+s)^2}dy^1,\qquad
\omega_-=-a\,dy^1.
$$

両面の切断面計量は角方向に一定で平坦、$\omega$ も角方向に一定なので $R[q]=0,D_A\omega^A=0$。$H_+$ では $q_+^{-1}=(1+s)^{-2}I$ だから $|\omega_+|^2=a^2/(1+s)^6$、$H_-$ では $a^2$ である。[反対側光的第二基本形式の輸送式](#prop-aqg13-transverse-transport)から

$$
\partial_s((1+s)^2\tau_+)=\frac{a^2}{(1+s)^4},\qquad
\partial_r\tau_-=a^2.
$$

初期値を使い積分すると

$$
\tau_+=\frac{a^2}{3(1+s)^2}(1-(1+s)^{-3}),
\qquad \tau_-=2+a^2r.
$$

$H_-$ では $\theta_-=\sigma_-=0$、$q_-=I$ であり $D\omega_-=0$ なので $\partial_r T_-=(a^2/2)\operatorname{diag}(1,-1)$。従って $T_-=(a^2r/2)\operatorname{diag}(1,-1)$、$C_-=T_-+\tau_-I/2=\operatorname{diag}(1+a^2r,1)$ となる。$C_-(0)=I$、跡は $2+a^2r$。$H_+$ 側の $T_+$ も[逐次積分](#thm-aqg13-connection-ivp)で決まる。

この結果は二枚の初期面での制約と交差面での整合を計算したもの。内部のEinstein方程式を解いたわけではない。次講の特性初期値問題では、その局所存在に必要な条件と解の意味を区別して扱う。
<!-- solution-end -->

## 8. まとめ

面積制約で得た正定値計量から、まず法線接続、次に反対方向の膨張、最後にその跡零成分を解き、光的初期面に沿う接続を復元しました。交差面では法線交換と内積の規格化が整合条件を決めます。次講では、これらのデータを用いる特性初期値問題で時空内部を復元できる条件へ進みます。
