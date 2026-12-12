# AQG11 二重光的座標と自由初期データ

<!-- definition-example-audit: strict -->

前講では一枚の光的超曲面の上で[面積と形状の分解](../AQG10/index.md#def-aqg10-area-shape)を行い、光線に沿う面積の変化を調べました。時空の領域を復元するには、一本の光線に沿う発展だけでなく、そこを横切るもう一族の光線も扱いたくなります。今回は二枚の光的超曲面を交差させ、何を各面上に与え、何を交差面上に与えるのかを整理します。

滑らかな4次元Lorentz時空、符号 $(-,+,+,+)$、$c=1$ を用います。扱うのは光線が交差して座標が壊れる前の局所領域です。

## 1. 二つの光的な時刻

平坦時空の $(t,x,y^1,y^2)$ で $u=(t-x)/\sqrt2$、$v=(t+x)/\sqrt2$ と置くと、逆変換は $t=(v+u)/\sqrt2$、$x=(v-u)/\sqrt2$ です。従って $-dt^2+dx^2=-2du\,dv$。$u$ 一定の面と $v$ 一定の面は別の方向の光線でできています。曲がった時空でも、この性質を座標関数の勾配で表現できます。

座標の微分記号は $\partial_v=\partial/\partial v$、$\partial_u=\partial/\partial u$、$\partial_A=\partial/\partial y^A$ とし、それぞれ他の座標を固定します。角添字 $A,B,C,D$ は $1,2$ を走り、反復する上下添字は和を表します。$g_{\mu\nu}$ は座標基底の内積成分で、時空添字 $\mu,\nu$ は $u,v,1,2$ を走ります。

[AQG9の光的超曲面の誘導形式](../AQG9/index.md#def-aqg9-null-induced-form)で使ったように、非退化な計量で1形式 $du$ をベクトルに直したものを $\operatorname{grad}u$ と書きます。すなわち任意の $X$ に対して $g(\operatorname{grad}u,X)=du(X)$ です。逆計量は余ベクトル同士の内積であり、$g^{-1}(du,dv)=g(\operatorname{grad}u,\operatorname{grad}v)=dv(\operatorname{grad}u)$ です。二つの等位面が独立な法線を持ち、互いに横断することで、共通の二次元切断面が得られます。以下、時空には時間向きが選ばれているとします。

<a id="def-aqg11-double-null"></a>

<!-- formal-statement-start -->
> **定義（二重光的座標）**
> 4次元Lorentz時空の開集合上の滑らかな座標 $(u,v,y^1,y^2)$ が

$$
g^{-1}(du,du)=g^{-1}(dv,dv)=0,\qquad
g^{-1}(du,dv)<0
$$

> を満たし、$\operatorname{grad}u,\operatorname{grad}v$ がともに過去向きであるとき、未来向きの光線を扱う二重光的座標とする。$u,v$ の同時等位面を切断面とする。
<!-- formal-statement-end -->

$du,dv$ は座標の一部なので独立です。[横断的交差](../../../幾何系/MORS/MORS2/index.md#def-mors2-transverse-intersection)の条件は、二つの接超平面 $\ker du,\ker dv$ の和が四次元接空間となることです。共通部分は $y$ の二方向で二次元なので、この和の次元は $3+3-2=4$ となります。

[光的超曲面の退化誘導形式](../AQG9/index.md#def-aqg9-null-induced-form)により各等位超曲面は光的です。$K=\operatorname{grad}u$、$J=\operatorname{grad}v$ とすると $m=-g(K,J)>0$ なので、$k=-K,\ell=-J/m$ は未来向きで $g(k,\ell)=-1$ を満たします。

この二つを用いて[AQG9のスクリーンの実現](../AQG9/index.md#prop-aqg9-screen-realization)を適用すれば、両勾配に直交する切断面は二次元の正定値計量を持ちます。

<!-- definition-example-start: def-aqg11-double-null -->
### 例：平坦時空の二重光的座標

**定義の確認**：上の変換は逆変換があるので座標です。元の計量の行列は座標基底 $(\partial_t,\partial_x,\partial_1,\partial_2)$ の内積を並べた $G=\operatorname{diag}(-1,1,1,1)$ です。

[双線形形式の行列表示と非退化性](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)に従い、余ベクトルの係数列 $\alpha,\beta$ に対して $g^{-1}(\alpha,\beta)=\alpha^{\mathsf T}G^{-1}\beta$ と計算できます。実際、勾配の係数列は $G^{-1}\alpha$ なので、その内積を取ればこの式になります。

ここで $G^{-1}=G$、$du=(dt-dx)/\sqrt2$、$dv=(dt+dx)/\sqrt2$ だから

$$
g^{-1}(du,du)=(-1+1)/2=0,\qquad
g^{-1}(dv,dv)=(-1+1)/2=0,
$$

$$
g^{-1}(du,dv)=(-1-1)/2=-1.
$$

逆計量を係数列に掛けると

$$
\operatorname{grad}u=(-\partial_t-\partial_x)/\sqrt2,\qquad
\operatorname{grad}v=(-\partial_t+\partial_x)/\sqrt2.
$$

$\partial_t$ を未来向きとする時間向きでは、両勾配の $t$ 成分は $-1/\sqrt2$ で過去向きです。従って全条件を満たします。$u,v$ を固定すると $t,x$ も固定され、切断面計量は $q=(dy^1)^2+(dy^2)^2$ です。
<!-- definition-example-end -->

以下では初期面を $H_+=\{u=0,v\ge0\}$ と $H_-=\{v=0,u\ge0\}$、交差面を $S=\{u=v=0\}$ とします。各点には別に二つの角方向の座標 $y$ があります。

~~~text
 v
 ↑ H+ (u=0)
 │         復元したい領域
 │
 S────────────→ u
      H- (v=0)
~~~

図は $y$ を省略した座標断面です。$S$ は一点ではなく二次元面、両初期面は三次元、内部は四次元です。

## 2. 計量と光線方向を取り出す

$y$ をまず $H_-$ の光線に沿って一定にし、次に $u$ 一定の光線に沿って運ぶ座標を選びます。局所的に滑らかな非交差の光線を仮定します。

非零の滑らかな法線場を横断面から流す構成は、[ベクトル場の直線化定理](../../../幾何系/GEO/GEO5/index.md#thm-geo5-flow-box)に基づく局所座標化です。ここでは $v$（または $H_-$ 上で $u$）が光線に沿って厳密に増加するので、流れの媒介の代わりにその座標を使えます。

すると $\partial_v$ は $u$ 一定の光線方向です。一方、他方の光線では一般に $y$ が動くため、その速度を $b^A$ と書きます。$H_-$ 上ではラベルの選び方から $b^A(u,0,y)=0$ です。

切断面の接基底は $\partial_A$ で、$q_{AB}=g(\partial_A,\partial_B)$ はその内積行列です。任意の非零の切断面ベクトル $x^A\partial_A$ の二乗は $x^Aq_{AB}x^B>0$ となります。$q^{AB}$ はこの二次元行列の逆行列の成分です。

線素の積は対称積とし、例えば $-2F\,du\,dv$ は $-F(du\otimes dv+dv\otimes du)$ を表します。

<a id="prop-aqg11-metric"></a>

<!-- formal-statement-start -->
> **命題（二重光的計量の表示）**
> [二重光的座標](#def-aqg11-double-null)で $\partial_v$ が $u$ 一定面の光的法線方向であるとする。正定値対称行列 $q=(q_{AB})$ と正の関数 $F$、二成分 $b^A$ により計量を

$$
g=-2F\,du\,dv+
q_{AB}(dy^A-b^Adu)(dy^B-b^Bdu)
$$

> と一意に表せる。積は対称な線素の記法、添字 $A,B$ は1,2について和を取る。$L=\partial_v$、$N=\partial_u+b^A\partial_A$ は未来向き光的で、$g(L,N)=-F$、双方とも切断面に直交する。
<!-- formal-statement-end -->

見取り図：まず $\partial_v$ の法線性から三つの計量成分を零にし、次に $\partial_u$ に角方向の補正を加えて切断面への直交性を満たします。

<!-- proof-start -->
### 証明

$E_A=\partial_A$ と置きます。$g_{vv}=g_{vA}=0$、$q_{AB}=g(E_A,E_B)$ は切断面の正定値計量です。$\operatorname{grad}u=\lambda\partial_v$ と置くと、$dv(\operatorname{grad}u)=\lambda=g^{-1}(du,dv)<0$ です。従って $1=du(\partial_u)=\lambda g_{vu}$ から $g_{uv}=1/\lambda<0$。$F=-g_{uv}>0$ と置きます。

$g(N,E_A)=g_{uA}+q_{AB}b^B=0$ を解くと $b^B=-q^{BA}g_{uA}$ が一意に定まります。$N$ は $v$ 一定面に接しており、切断面にも直交します。$dv=0$ の接空間は $N,E_1,E_2$ で張られ、$g(N,E_A)=0$ かつ $q$ が正定値です。[光的超曲面の商計量](../AQG9/index.md#thm-aqg9-quotient-metric)の核が一次元であるため $g(N,N)=0$ でなければなりません。

$g_{uA}=-q_{AB}b^B$ を代入して展開すると

$$
g(N,N)=g_{uu}+2b^Ag_{uA}+b^Aq_{AB}b^B
=g_{uu}-q_{AB}b^Ab^B.
$$

従って $g_{uu}=q_{AB}b^Ab^B$。以上の成分を線素へ戻すと表示式になります。$g(L,N)=g_{vu}=-F$。$L=-F\operatorname{grad}u$、$N=-F\operatorname{grad}v$ は、基底 $L,N,E_A$ の各要素との内積が一致することから従います。よって両者は未来向きです。
<!-- proof-end -->

逆に任意の滑らかな $F>0$、正定値 $q$、$b$ からこの式で作る計量はLorentz計量です。基底 $L,N,E_1,E_2$ は座標基底から可逆な基底変換で得られ、内積行列は光線方向のブロックと正定値の $q$ に分かれます。光線方向のブロックとその逆行列は

$$
\begin{pmatrix}0&-F\\-F&0\end{pmatrix},
\qquad
\begin{pmatrix}0&-1/F\\-1/F&0\end{pmatrix}.
$$

$L+N,L-N$ の二乗はそれぞれ $-2F,2F$ で、互いに直交するので負方向は一つだけです。余ベクトルをこの基底の双対基底で表し、逆行列を使うと

$$
g^{-1}(du,du)=g^{-1}(dv,dv)=0,\qquad
g^{-1}(du,dv)=-1/F.
$$

ここで $du(N)=dv(L)=1$、$du(L)=dv(N)=du(E_A)=dv(E_A)=0$ を使いました。$L+N$ を未来向き時間方向に選べば二重光的座標の条件を満たします。この計量表示は運動学であって、任意の $F,q,b$ が真空Einstein方程式を満たすという意味ではありません。

## 3. 媒介変数と交差面での法線の規格化

[光的法線の測地線性](../AQG9/index.md#prop-aqg9-generator-geodesic)では、曲線の速度 $K=d/ds$ が $\nabla_KK=0$ を満たすとき $s$ をアフィン媒介変数と呼びました。本講では光的勾配が開集合全体で光的なので、勾配そのものはアフィン媒介の測地線を生成します。実際 $K=\operatorname{grad}u$ とすると、[Lorentz計量のLevi-Civita接続](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)の計量両立性と捩率零により

$$
g(\nabla_XK,Y)=X(Yu)-(\nabla_XY)u.
$$

$X,Y$ を交換した差は $([X,Y]-\nabla_XY+\nabla_YX)u=0$ です。この対称性を $Y=K$ に使うと

$$
g(\nabla_KK,X)=g(\nabla_XK,K)=\tfrac12 X(g(K,K))=0.
$$

任意の $X$ について零なので、計量の非退化性から $\nabla_KK=0$ です。

$L=-FK$ に積の微分則を適用すると

$$
\nabla_L L=-L(F)K+F^2\nabla_KK
=L(\log F)L.
$$

同じく $\operatorname{grad}v$ について $N=-F\operatorname{grad}v$ から $\nabla_NN=N(\log F)N$。従って $H_+$ では $\partial_vF=0$、$H_-$ では $\partial_uF=0$（ここで $b=0$）なら座標媒介はアフィンです。一般には各面上だけで $L/F$、$N/F$ を使ってアフィン媒介にできます。これは[AQG9の法線の測地線性](../AQG9/index.md#prop-aqg9-generator-geodesic)の具体化です。

例えば $u'=U(u),v'=V(v)$ と座標を取り直します。ここで $u',v'$ は新座標の名前ですが、$U'=dU/du,V'=dV/dv$ は一変数関数の導関数です。両導関数が正なら局所逆変換が存在し、 $F'=F/(U'V')$、$b'^A=b^A/U'$、$q'=q$（新座標で評価）です。これは $du=du'/U'$、$dv=dv'/V'$ の代入で得られます。二重光的性質を保ちますが、角方向に依存する自由なアフィン媒介変更を時空全体の光的座標変更と同一視してはいけません。平坦模型で $u'=u+y^1$ とすれば $g^{-1}(du',du')=1$ となって光的条件が壊れます。

[計量表示](#prop-aqg11-metric)により交差面で $k=L$、$\ell=N/F$ と取れば $g(k,\ell)=-1$ です。両者は各光的初期面の未来向き光的法線で、切断面に直交します。

規格化を保つ $k\mapsto fk$、$\ell\mapsto f^{-1}\ell$（$f>0$）を考えます。これは交差面での初期速度の選択であり、面上でアフィン媒介を使うときはその初期速度からアフィンな法線を延長します。

方向の取り直しと、切断面に沿うその方向の変化を区別するため、後者を測る1形式を用意します。

接続 $\nabla_X$ は $X$ 方向の共変微分です。$\zeta$ は法線 $k$ の微分を $\ell$ との内積で測り、$X$ に関して線形なので切断面上の1形式になります。

<a id="def-aqg11-normal-connection"></a>

<!-- formal-statement-start -->
> **定義（交差面の光的法線接続1形式）**
> 光的超曲面の横断的な交差面 $S$ 上で、未来向き光的法線場 $k,\ell$ が $g(k,\ell)=-1$ を満たすとする。$X\in TS$ に対し

$$
\zeta(X)=g(\nabla_X k,\ell)
$$

> と定める。$\nabla$ は時空計量のLevi-Civita接続である。
<!-- formal-statement-end -->

$X$ は接ベクトルなので、$k$ の面外への延長を変えても $\nabla_X k$ は変わりません。実際、二つの延長の差の座標成分は $S$ 上で零なので $X$ による微分も零であり、接続係数と差の成分の積も零になります。この1形式の符号は本講の定義に従います。

<!-- definition-example-start: def-aqg11-normal-connection -->
### 例：平坦時空の平面と規格化の変更

**定義の確認**：第1節の平坦座標で $S=\{u=v=0\}$、$k=\partial_v,\ell=\partial_u$ とすると、両者は一定で光的、内積は $-1$、切断面に直交します。[Lorentz計量のLevi-Civita接続とKoszul表示](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)では、座標基底が可換なので接続の内積成分は計量成分の一階微分だけで決まります。この例では全計量成分が一定でその微分は零、非退化性から全接続係数も零です。従って $\zeta(\partial_A)=0$、すなわち $\zeta=0$。

$k'=e^{y^1}k,\ell'=e^{-y^1}\ell$ とすると、正の倍率なので未来向き、光的条件と内積は保たれます。$\nabla_{\partial_1}k'=e^{y^1}k$、$\nabla_{\partial_2}k'=0$ なので $\zeta'(\partial_1)=-1$、$\zeta'(\partial_2)=0$。すなわち $\zeta'=-dy^1$ です。
<!-- definition-example-end -->

[面積・形状分解](../AQG10/index.md#def-aqg10-area-shape)に従い、両初期面の光線ラベルに共通の正の基準面積要素を固定して運びます。切断面計量の行列 $q$ と基準密度 $b_0(y)>0$ から $\rho=(\sqrt{\det q}/b_0)^{1/2}$ を各初期面上で定めます。

交差面で $k(\rho)$ は $H_+$ 上の $\rho$ の光線方向微分、$\ell(\rho)$ は $H_-$ 上のものです。共通の交差面での値を使いますが、二方向の微分は別々です。

$d_S f(X)=X(f)$ は切断面に沿う関数の微分です。

<a id="prop-aqg11-boost"></a>

<!-- formal-statement-start -->
> **命題（光的法線接続と面積勾配の規格化変換）**
> [交差面の光的法線接続1形式](#def-aqg11-normal-connection)の条件のもとで、固定基準面積要素に対する面積半径密度を $\rho$ とし、両初期面に沿う交差面での勾配を $p_+=k(\rho)$、$p_-=\ell(\rho)$ とする。滑らかな正関数 $f$ による規格化変更に対して

$$
\zeta'=\zeta-d_S\log f,\qquad
p'_+=fp_+,\qquad p'_-=f^{-1}p_-
$$

> が成り立つ。$d_S$ は交差面上の微分である。従って $p_+p_-$ は不変である。
<!-- formal-statement-end -->

見取り図：法線接続では法線そのものを微分するため倍率の微分が残り、面積勾配では方向だけが倍率分変化します。

<!-- proof-start -->
### 証明

$X\in TS$ について積の微分則と $g(k,\ell)=-1$ から

$$
g(\nabla_X(fk),f^{-1}\ell)
=f^{-1}X(f)g(k,\ell)+g(\nabla_Xk,\ell)
=\zeta(X)-X(\log f).
$$

面積の基準を変更しないので $\rho$ は同じ関数であり、$(fk)(\rho)=fp_+$、$(f^{-1}\ell)(\rho)=f^{-1}p_-$。二式を掛ければ不変性を得ます。
<!-- proof-end -->

例えば $p_+=2,p_-=-3,f=4$ なら新しい勾配は8と $-3/4$、積は元と同じ $-6$ です。規格化を固定せず二つの数値を比較することはできません。

## 4. 二枚の面に何を与えるか

交差面上で同じ角ラベル $y$ と正の基準面積要素 $b_0(y)dy^1dy^2$ を選び、両方の光線に沿って運びます。第2節のシフト $b^A$ と基準面積密度 $b_0$ は別物です。[面積・形状分解](../AQG10/index.md#def-aqg10-area-shape)により

$$
q_+(s,y)=\rho_+(s,y)^2h_+(s,y),\qquad
q_-(r,y)=\rho_-(r,y)^2h_-(r,y)
$$

と書けます。ここで $s,r$ は交差面から測るアフィン媒介（それぞれ初期接ベクトル $k,\ell$）、$h_\pm$ は正定値かつ $\det h_\pm=b_0^2$ です。$s,r$ はそれぞれの面上の座標であり、角ラベルを固定したとき $\partial_s=d/ds$、$\partial_r=d/dr$ です。以下、$\rho_+'$ や $\rho_+''$ は $s$ 微分、$\rho_-'$ や $\rho_-''$ は $r$ 微分を表します。

<a id="prop-aqg11-shape-data"></a>

<!-- formal-statement-start -->
> **命題（形状データの二関数表示と交差面整合）**
> 二次元の正定値対称行列 $h$ の行列式が固定された $b_0^2$（$b_0>0$）であるとする。このとき一意な実数 $a,c$ により

$$
h=b_0
\begin{pmatrix}
e^a & c\\
c & (1+c^2)e^{-a}
\end{pmatrix}
$$

> と表せる。逆に任意の実数 $a,c$ で右辺はこの条件を満たす。二枚の初期面の正の面積半径密度と形状計量が同じ切断面計量を与える条件は

$$
\rho_+(0,y)=\rho_-(0,y),\qquad
a_+(0,y)=a_-(0,y),\qquad
c_+(0,y)=c_-(0,y)
$$

> である（共通の角座標と基準面積要素を使用）。
<!-- formal-statement-end -->

見取り図：対称行列の三成分から行列式条件で一成分を消し、正定値性を指数関数で確保します。交差面では二つの分解の一意性を使います。

<!-- proof-start -->
### 証明

$h/b_0$ の左上成分を $d$、非対角成分を $c$、右下成分を $e$ と置きます。正定値だから $d>0$、行列式条件から $de-c^2=1$。従って $a=\log d$ が一意に存在し、$e=(1+c^2)/d$ となります。

逆に任意の $(a,c)$ について行列式は $b_0^2(e^a(1+c^2)e^{-a}-c^2)=b_0^2$。任意の非零ベクトル $(x,z)$ に対する二次形式は

$$
b_0\{e^a(x+ce^{-a}z)^2+e^{-a}z^2\}>0
$$

です。従って行列は正定値です。

交差面で $q_+(0)=q_-(0)$ なら行列式の正の平方根から $\rho_+^2 b_0=\rho_-^2 b_0$。正値性により $\rho_+=\rho_-$。両辺を共通の $\rho^2$ で割って $h_+=h_-$、表示の一意性から $a,c$ が一致します。逆向きは分解式への代入で従います。
<!-- proof-end -->

例えば $b_0=1$、$a_+(s)=2s$、$a_-(r)=-r$、$c_+(s)=s$、$c_-(r)=0$ は交差面でともに $h=I$ になります。両面の媒介微分は一致する必要がありません。前者は $k$ 方向、後者は $\ell$ 方向で別の微分だからです。同じ交差面の値を持つ滑らかなスカラー関数 $A(s,r,y)=a_+(s,y)+a_-(r,y)-a_+(0,y)$ は実際に両面へ指定通り制限されます。これは形状の滑らかな延長の例で、Einstein方程式の解を構成したわけではありません。

形状関数は各面で二つずつ、独立変数は媒介1個と角2個の計3個です。共通の交差面で与える値には角2個だけが現れます。内部の計量は4変数の関数です。この数え方と、座標変換による同値を取った後の物理的自由度の数は別です。

真空では[Einstein方程式とRicci集束条件](../../GR/GR35/index.md#prop-gr35-ricci-convergence)より $\operatorname{Ric}=\Lambda g$ なので、光的法線との縮約は零です。発展式では各面で正定値の形状計量の逆行列を用い、

$$
D_s=h_+^{AC}h_+^{BD}(\partial_s h_{+AB})(\partial_s h_{+CD}),
\qquad
D_r=h_-^{AC}h_-^{BD}(\partial_r h_{-AB})(\partial_r h_{-CD})
$$

とします。ここで $h_{\pm AB}$ は形状計量の成分、$h_\pm^{AB}$ は逆行列成分で、微分は形状計量に作用し逆行列には作用しません。角ラベル固定でアフィン媒介を用いるので前講の発展式の仮定に合います。従って[面積半径密度の発展式](../AQG10/index.md#prop-aqg10-radius-equation)は各初期面で

$$
\partial_s^2\rho_+=-\rho_+D_s/8,\qquad
\partial_r^2\rho_-=-\rho_-D_r/8
$$

となります。形状を与えたあとに面積を任意の三変数関数として追加指定することはできません。交差面の共通値 $\rho_0>0$ と二方向の初期勾配 $p_+,p_-$ がこの二階方程式の初期値になります。例えば形状一定なら $D_s=D_r=0$ なので積分により $\rho_+=\rho_0+p_+s$、$\rho_-=\rho_0+p_-r$ を得ます（正の区間だけを使う）。

法線接続1形式も交差面のデータです。切断面計量のみによって決まらないことを、次の運動学的模型で確かめます。第2節の計量で $F=1,q=I,b^A=v C^A$、$C^A$ は定数とします。

両初期面の切断面計量は常に $I$、面積勾配は零ですが、$g_{uA}=-v C^A$、$g_{vA}=0$、$g_{uv}=-1$。

交差面で $k=\partial_v,\ell=\partial_u$ なので、[Lorentz計量のKoszul表示](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)に可換な座標ベクトル $X=\partial_A,Y=\partial_v,Z=\partial_u$ を入れると、Lie括弧の項はすべて零になります。残る三つの計量微分の公式

$$
2g(\nabla_{\partial_A}\partial_v,\partial_u)
=\partial_Ag_{vu}+\partial_vg_{Au}-\partial_ug_{Av}
$$

へ代入すると、第一項と第三項は零、第二項は $-C^A$ です。従って $\zeta_A=\zeta(\partial_A)=-C^A/2$ となります（$q=I$ なので角添字の上下で数値が一致します）。$C$ を変えれば同じ切断面計量でも指定した規格化での法線接続が変化します。

ここまでのデータを整理すると次のようになります。

| 場所 | 指定または整合させる量 | 独立変数 |
|---|---|---|
| $H_+,H_-$ | 行列式固定の形状（各面2関数） | 各面3個 |
| $S$ | 共通の形状の値と面積半径密度、二方向の面積勾配 | 2個 |
| $S$ | 規格化した法線接続1形式（2成分） | 2個 |
| 両初期面 | アフィン媒介や角ラベルの選択 | 座標の規約 |

これは自由初期データを組み立てるための局所的な分類です。真空制約の残り、法線規格化に関する同値、全方程式を満たす解の存在と一意性を今の計算だけで結論しません。次の三講で制約の積分、残る整合条件、局所存在を順に扱います。

## 5. 演習

<a id="ex-aqg11-a01"></a>

### 演習 AQG11-A1：光的座標の確認

- Level: A
- 狙い: 逆計量による条件の判定

平坦時空で $u=t-x,v=(t+x)/2$ とし、残りの座標を $y^1,y^2$ とする。二重光的条件と $F$ を求めよ。

<!-- solution-start -->
#### 詳細解答

逆変換は $t=v+u/2,x=v-u/2$。従って座標である。元の逆計量で $g^{-1}(du,du)=-1+1=0$、$g^{-1}(dv,dv)=(-1+1)/4=0$、交差項は $-1/2-1/2=-1$。両勾配の時間成分は $-1,-1/2$ なので過去向きであり、[二重光的座標](#def-aqg11-double-null)の条件を満たす。線素は $-(dv+du/2)^2+(dv-du/2)^2=-2du\,dv$、[計量表示](#prop-aqg11-metric)より $F=1$。
<!-- solution-end -->

<a id="ex-aqg11-a02"></a>

### 演習 AQG11-A2：シフトの役割

- Level: A
- 狙い: 光線の方向を座標から読む

$g=-4du\,dv+(dy^1-3du)^2+(dy^2)^2$ とする。$L,N$ と $g(L,N),g(N,N)$ を求めよ。

<!-- solution-start -->
#### 詳細解答

[計量表示](#prop-aqg11-metric)より $F=2,q=I,b=(3,0)$。$L=\partial_v,N=\partial_u+3\partial_1$。$du(N)=1,dv(N)=0,(dy^1-3du)(N)=0,dy^2(N)=0$ なので $g(N,N)=0$。$g(L,N)=-2(du(L)dv(N)+dv(L)du(N))=-2$。$\partial_u$ 自体の二乗は9であり、他方の光線と異なる。
<!-- solution-end -->

<a id="ex-aqg11-a03"></a>

### 演習 AQG11-A3：形状を二関数へ直す

- Level: A
- 狙い: 行列式と正定値性を確認する

$b_0=2$、$h=\begin{pmatrix}4&2\\2&2\end{pmatrix}$ の正定値性と行列式を確かめ、形状のパラメータ $a,c$ を求めよ。

<!-- solution-start -->
#### 詳細解答

二次形式は $4x^2+4xz+2z^2=4(x+z/2)^2+z^2>0$（非零ベクトル）。行列式は $8-4=4=b_0^2$。[二関数表示](#prop-aqg11-shape-data)より $h/b_0$ の左上成分は2、非対角成分は1なので $a=\log2,c=1$。右下成分は $(1+1)/2=1$ で、元の行列を復元できる。
<!-- solution-end -->

<a id="ex-aqg11-a04"></a>

### 演習 AQG11-A4：規格化と法線接続

- Level: A
- 狙い: 1形式の変換を計算する

交差面で $\zeta=2dy^1$、$p_+=3,p_-=-2$ とする。$f=e^{2y^1}$ で法線を規格化変更した後の $\zeta',p'_+,p'_-$ と積を求めよ。

<!-- solution-start -->
#### 詳細解答

$f>0$ で $d_S\log f=2dy^1$。[規格化変換](#prop-aqg11-boost)により $\zeta'=2dy^1-2dy^1=0$、$p'_+=3e^{2y^1}$、$p'_-=-2e^{-2y^1}$。積は $-6$ で変わらない。面積勾配を変えずに接続だけを零にしたわけではない。
<!-- solution-end -->

<a id="ex-aqg11-b01"></a>

### 演習 AQG11-B1：光的座標とアフィン媒介

- Level: B
- 狙い: アフィン条件を確認し媒介を作る

$F=1+v>0$、$q=I,b=0$ の二重光的計量を考える。$u=0,v\ge0$ の光線で $L=\partial_v$ はアフィンか。$s(0)=0$、$d/ds=L/F$ を満たす媒介 $s$ を求めよ。

<!-- solution-start -->
#### 詳細解答

第3節で [光的法線の測地線性](../AQG9/index.md#prop-aqg9-generator-geodesic)を具体化した接続式から $\nabla_L L=L(\log F)L=L/(1+v)$。非零なので $v$ はアフィン媒介ではない。

一方 $L/F=-\operatorname{grad}u$ は光的勾配の定数倍で、同節の計算によりアフィンである。

固定した光線上で $d/ds=L/F$ を関数 $v$ に作用させると $dv/ds=1/(1+v)>0$ です。

[連鎖律](../../../幾何系/GEO/GEO2/index.md#thm-geo2-composition-differential)を逆関数の合成に用いれば $(ds/dv)(dv/ds)=1$ なので $ds/dv=1+v$。初期値 $s(0)=0$ から

$$
s(v)=\int_0^v(1+w)\,dw=v+v^2/2.
$$

$v\ge0$ で $ds/dv>0$ なので媒介の取り直しは正則である。逆に $v=\sqrt{1+2s}-1$ を微分すると $dv/ds=1/\sqrt{1+2s}=1/(1+v)$ と一致する。
<!-- solution-end -->

<a id="ex-aqg11-b02"></a>

### 演習 AQG11-B2：交差面の条件

- Level: B
- 狙い: 面積と形状の整合を区別する

共通基準 $b_0=1$ で、両側の交差面の計量を $q_+(0)=\operatorname{diag}(8,2)$、$q_-(0)=\operatorname{diag}(2,8)$ と指定した。面積半径密度と形状を求め、同じ切断面計量を与えるか判定せよ。同じ面積半径密度を保ち、後者を前者と整合させよ。

<!-- solution-start -->
#### 詳細解答

両方とも正定値で行列式16、平方根4。[面積・形状分解](../AQG10/index.md#def-aqg10-area-shape)より $\rho_\pm=2$、$h_+=\operatorname{diag}(2,1/2)$、$h_-=\operatorname{diag}(1/2,2)$。面積は一致するが[交差面整合の条件](#prop-aqg11-shape-data)の形状一致に反する（$a_+=\log2,a_-=-\log2,c_\pm=0$）。後者の形状を $h_-$ から $h_+$ へ変更すると $\rho_-^2h_+=4\operatorname{diag}(2,1/2)=\operatorname{diag}(8,2)$。行列式は16のままで整合する。角ラベルは共通と固定している。
<!-- solution-end -->

<a id="ex-aqg11-b03"></a>

### 演習 AQG11-B3：面積を自由に指定できない理由

- Level: B
- 狙い: 形状の変化を制約へ代入する

真空の一枚の光的初期面で、アフィン媒介 $s$、$b_0=1$、$h(s)=\operatorname{diag}(e^{2s},e^{-2s})$、$\rho(0)=2,\rho'(0)=0$ とする（プライムは角ラベル固定の $s$ 微分）。$D_s$ と $\rho$ の方程式を求め、$\rho=2$ が許されない理由を述べ、正の区間で解を求めよ。

<!-- solution-start -->
#### 詳細解答

形状は正定値で行列式1です。逆行列は $\operatorname{diag}(e^{-2s},e^{2s})$、$s$ 微分は $\operatorname{diag}(2e^{2s},-2e^{-2s})$ です。第4節の二重縮約では対角成分だけが残るため、形状の微分を逆行列と掛けてその対角成分の二乗和を取ると

$$
h^{-1}\partial_s h=\operatorname{diag}(2,-2),\qquad D_s=2^2+(-2)^2=8.
$$

[面積半径密度の発展式](../AQG10/index.md#prop-aqg10-radius-equation)で真空のRicci項は零なので、

$$
\rho''=-\rho
$$

となる。定数2は左辺0、右辺 $-2$ なので不適合。一般解 $\rho=A\cos s+B\sin s$ に初期値を代入すると $A=2,B=0$。

$$
\rho(s)=2\cos s,\qquad \rho''(s)=-2\cos s=-\rho(s).
$$

初期勾配は零で、$0\le s<\pi/2$ では正。これ以降に同じ正定値切断面の表示を延長できるとは限らない。
<!-- solution-end -->

<a id="ex-aqg11-b04"></a>

### 演習 AQG11-B4：法線接続とシフト

- Level: B
- 狙い: 面積データに含まれない微分を確認する

$F=1,q=I,b^1=2v,b^2=-4v$ の計量で、$S$ 上の $k=\partial_v,\ell=\partial_u$ に対する $\zeta$ を求めよ。

<!-- solution-start -->
#### 詳細解答

$S$ で $b=0$ だから [計量表示](#prop-aqg11-metric)により法線は光的で規格化される。計量成分は

$$
g_{u1}=-2v,\quad g_{u2}=4v,\quad
g_{uv}=-1,\quad g_{vA}=0.
$$

[Lorentz計量のKoszul表示](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)で $X=\partial_A,Y=\partial_v,Z=\partial_u$ と置く。座標ベクトルが可換なのでLie括弧の項は零で、三つの計量微分が残る。[交差面の光的法線接続1形式](#def-aqg11-normal-connection)の定義から

$$
2\zeta_A=\partial_Ag_{vu}+\partial_vg_{Au}-\partial_ug_{Av}
=\partial_v g_{Au}.
$$

従って $2\zeta_1=-2$、$2\zeta_2=4$、すなわち $\zeta=-dy^1+2dy^2$。面積勾配は零だが法線接続は零でない。
<!-- solution-end -->

<a id="ex-aqg11-c01"></a>

### 演習 AQG11-C1：二枚の初期面のデータを組み立てる

- Level: C
- 狙い: 形状の自由指定、交差面整合、面積制約、規格化を統合する

真空の光的制約模型で、共通基準 $b_0=1$、$h_+(s)=\operatorname{diag}(e^{2s},e^{-2s})$、$h_-(r)=I$、$\rho_0=3,p_+=1,p_-=-1$ とする。$s,r$ は交差面で規格化した法線に沿うアフィン媒介とする。両面の形状と面積を復元し、$0\le s,r\le1/2$ で正定値な計量を得ることを示せ。交差面で $f=2$ と規格化変更すると両初期勾配と媒介はどうなるか。また、この計算から真空時空全体の解が得られたと言えるか。

<!-- solution-start -->
#### 詳細解答

両形状の行列式は1、対角成分は正。交差面では $h_+(0)=h_-(0)=I$ なので、共通値 $\rho_0=3$ により [交差面整合](#prop-aqg11-shape-data)を満たし $q_+(0)=q_-(0)=9I$ である。

$h_+^{-1}\partial_s h_+=\operatorname{diag}(2,-2)$、$h_-^{-1}\partial_r h_-=0$ より $D_s=8,D_r=0$。[面積半径密度の発展式](../AQG10/index.md#prop-aqg10-radius-equation)にそれぞれ代入して

$$
\rho_+''=-\rho_+,\qquad \rho_-''=0.
$$

前者の一般解 $A\cos s+B\sin s$ へ $\rho_+(0)=3,\rho_+'(0)=1$ を代入すると $A=3,B=1$。後者を二回積分して $\rho_-=3-r$ を得る。従って

$$
q_+(s)=(3\cos s+\sin s)^2
\operatorname{diag}(e^{2s},e^{-2s}),\qquad
q_-(r)=(3-r)^2I.
$$

区間 $0\le s\le1/2<\pi/2$ では $\cos s>0,\sin s\ge0$、$0\le r\le1/2$ では $3-r\ge5/2>0$。面積半径密度が正で形状も正定値なので両計量は正定値。

[規格化変換](#prop-aqg11-boost)により $p'_+=2,p'_-=-1/2$。

新しい法線を各光線で定数倍して延長すれば[光的法線の測地線性](../AQG9/index.md#prop-aqg9-generator-geodesic)の積の微分則でアフィン性は保たれる。

新媒介を $s',r'$ と書く（ここでプライムは新しい媒介の名前）。原点を共通に取り、速度の倍率から

$$
\frac{d}{ds'}=2\frac{d}{ds},\qquad
\frac{d}{dr'}=\frac12\frac{d}{dr}
$$

となる。従って $ds/ds'=2$、$dr/dr'=1/2$。積分して $s'=s/2,r'=2r$ になる。

例えば $\rho_+(2s')=3\cos(2s')+\sin(2s')$ の初期微分は2、$\rho_-(r'/2)=3-r'/2$ の初期微分は $-1/2$ で確認できる。形状も対応する点で評価し直す。積は両方で $-1$。

計算は両面の面積制約と交差面計量を満たしたにすぎない。残る接続の制約、内部での場の方程式、滑らかな真空解の存在を別に確かめる必要がある。
<!-- solution-end -->

## 6. 次講への接続

二枚の光的超曲面を交差面から座標化し、光線方向と形状・面積を分けました。AQG12では各面上の真空の光的制約を初期値問題として解き、面積とせん断の積分表示を詳しく調べます。研究読解の背景として [Reisenberger (2008) の論文](https://arxiv.org/abs/0712.2541) が二枚の光的面上の初期データを扱います。
