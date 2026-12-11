# AQG2 関係的観測量は何に対して不変か

<!-- definition-example-audit: strict -->

前講の[固定背景と力学的計量](../AQG1/index.md#def-aqg1-metric-role)の区別では、距離を決める計量も重力の力学変数でした。今度は、例えば「温度を時空座標の $(1,2,0,0)$ で読む」という測定を考えます。座標だけを指定しても、その点を識別する物理的な時計や物差しが一緒に指定されていません。

そこで、時計と三つの空間標識を場として用意し、標識の値が指定された事象で別の場を読みます。このような測定の記述は、点の名前が変わっても、標識と測定対象を一緒に動かせば同じ値になります。これは後に有限領域の境界を幾何学的に指定する際にも必要な考え方です。

本講では古典的な滑らかな4次元時空の開領域 $U$ を扱います。$U$ は[滑らかな多様体](../../../幾何系/GEO/GEO1/index.md#def-geo1-smooth-structure)の開部分です。[Lorentz計量](../../../幾何系/LORG/LORG2/index.md#def-lorg2-lorentz-metric) $g$ の符号は $(-,+,+,+)$、光速は $c=1$ とします。小文字の添字 $a,b,c,d$ は時空座標、大文字の添字 $A,B$ は参照値の座標で、いずれも0から3まで走り、上下に重複した添字を足し合わせます。時計場が実際の固有時を表示するには別の物理条件が必要なので、以下の標識場はまず滑らかな実数値の場として扱います。

## 1. 点を固定する測定では何が起こるか

[微分同相写像](../../../幾何系/GEO/GEO1/index.md#def-geo1-diffeomorphism)とは、滑らかな全単射で逆写像も滑らかな写像です。$\psi:U\to U$ を微分同相とし、点 $p$ から $\psi(p)$ へ値を取りに行く変換を使います。

実スカラー場とは、各点に実数を対応させる滑らかな関数 $f:U\to\mathbb R$ です。記号 $\psi^*$ は写像 $\psi$ による引き戻しを表します。

点 $p$ の[接空間](../../../幾何系/GEO/GEO2/index.md#def-geo2-tangent-derivation) $T_pU$ のベクトルを $v,w$ とします。[写像の微分](../../../幾何系/GEO/GEO2/index.md#def-geo2-differential)は

$$
d\psi_p:T_pU\to T_{\psi(p)}U
$$

です。これを使い、スカラー場と計量の引き戻しをそれぞれ

$$
\psi^*f(p)=f(\psi(p)),
$$

$$
(\psi^*g)_p(v,w)
=g_{\psi(p)}(d\psi_p v,d\psi_p w)
$$

と定めます。引き戻しは写像の始域上の場を作ります。後者の定義は、[座標変換に対する線素・固有時・因果型の不変性](../../GR/GR2/index.md#prop-gr2-coordinate-invariance)で使った成分変換と同じ微分の挿入を行っています。ただし今は座標を変えずに、場そのものを引き戻して比較します。

局所座標を $x^a$、像の近くの座標を $\tilde x^c$ とし、$\psi^c=\tilde x^c\circ\psi$ と書きます。$\partial_a$ は他の座標を固定して $x^a$ で偏微分する座標基底です。[微分の座標表示](../../../幾何系/GEO/GEO2/index.md#thm-geo2-differential-coordinate)から

$$
d\psi_p(\partial_a|_p)
=\frac{\partial\psi^c}{\partial x^a}(p)\,\tilde\partial_c|_{\psi(p)}.
$$

ここで $g_{cd}=g(\tilde\partial_c,\tilde\partial_d)$ は像側の基底での計量成分です。計量の双線形性から

$$
(\psi^*g)_{ab}(x)=
g_{cd}(\psi(x))\partial_a\psi^c(x)\partial_b\psi^d(x).
$$

[写像の微分の連鎖律](../../../幾何系/GEO/GEO2/index.md#thm-geo2-composition-differential)を $\psi^{-1}\circ\psi=\operatorname{id}_U$ に適用すると、$d(\psi^{-1})_{\psi(p)}d\psi_p=I$ となります。従って $d\psi_p$ は線形同型です。像側のLorentz直交基底の逆像を基底にすれば、引き戻された計量も行列が $\operatorname{diag}(-1,1,1,1)$ となり、非退化で同じLorentz符号を持ちます。対称性は $g$ の対称性から、滑らかさは上の成分式から従います。

例えば $U=\mathbb R^4$ の座標を $(t,x,y,z)$ とし、$f(t,x,y,z)=x^2$、$\psi(t,x,y,z)=(t,x+1,y,z)$ と置きます。原点 $o$ では

$$
f(o)=0,\qquad (\psi^*f)(o)=1.
$$

従って座標点を固定して評価するだけでは、場の引き戻しに対して不変ではありません。

ここで[ゲージ変換とゲージ群](../../../幾何系/GBG/GBG5/index.md#def-gbg5-gauge-automorphism)との違いを押さえます。GBG5 の主束のゲージ変換は基底点を固定してファイバーのデータを変えました。今回の $\psi$ は時空の点を動かす写像です。両者は同じ写像ではありませんが、複数のデータの変換を揃えて物理量を構成するという考え方を共有します。

## 2. 物理的な標識で事象を指定する

温度を測る例に戻ります。時計の表示 $X^0=T$ と位置を知らせる三つの標識 $X^1,X^2,X^3$ を一組にし、値 $(\tau,\xi^1,\xi^2,\xi^3)$ が指定された事象を探します。標識が重複せず、指定した値が実現される領域なら、一意に点が決まります。

<a id="def-aqg2-reference-fields"></a>

<!-- formal-statement-start -->
> **定義（可逆な参照場）**
> $U$ を4次元滑らかな開領域、$V$ を $\mathbb R^4$ の開集合とする。四つの滑らかな実スカラー場 $X^A$ をまとめた写像

$$
X:U\longrightarrow V,\qquad
p\longmapsto (X^0(p),X^1(p),X^2(p),X^3(p))
$$

> が微分同相であるとき、この組を $V$ 上の可逆な参照場と呼ぶ。参照値 $u\in V$ が指定する事象は $p_X(u)=X^{-1}(u)$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg2-reference-fields -->
### 例：速度の異なる時計と空間標識

$U=V=\mathbb R^4$、$X(t,x,y,z)=(2t,x+t,y,z)$ とします。第一成分は時計の読み、第二成分は時間とともにずれる空間標識です。$u=(\tau,\xi,\eta,\zeta)$ を与えると、$2t=\tau$ から $t=\tau/2$、$x+t=\xi$ から $x=\xi-\tau/2$、残りは $y=\eta,z=\zeta$ です。

$$
p_X(u)=(\tau/2,\xi-\tau/2,\eta,\zeta).
$$

**定義の確認**：任意の実数の組 $u$ について解が一意に存在します。$X$ と上の逆写像はいずれも一次式で滑らかであり、両方向の合成は恒等写像です。従って微分同相の条件を全て満たします。例えば $u=(4,3,0,0)$ は $p=(2,1,0,0)$ を指定します。
<!-- definition-example-end -->

[微分の座標表示](../../../幾何系/GEO/GEO2/index.md#thm-geo2-differential-coordinate)により、Jacobian行列 $DX$ の第 $A$ 行第 $a$ 列は $\partial X^A/\partial x^a$ です。これは $dX$ の座標基底での表現です。

逆向きの微分の行列を $Dp_X$ と書きます。その成分は

$$
(Dp_X)^a{}_A=\frac{\partial p_X^a}{\partial u^A}
$$

です。[連鎖律](../../../幾何系/GEO/GEO2/index.md#thm-geo2-composition-differential)を $X(p_X(u))=u$ に適用すると

$$
DX(p_X(u))Dp_X(u)=I_4
$$

が従います。$I_4$ は4次元の単位行列です。両行列は4次正方行列であり、$u$ が $V$ を動くと $p_X(u)$ は $U$ 全体を動くので $DX$ は各点で可逆です。

[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)を局所座標に適用すると、ある点で $DX$ が可逆ならその点の近くでは $C^1$ 級の逆写像を取れます。この局所逆を $P$ と書きます。逆写像の微分の公式は

$$
DP(u)=(DX(P(u)))^{-1}
$$

です。行列反転は余因子を行列式で割る公式で表され、行列式が非零の範囲では滑らかです。従って $P$ が $C^k$ 級なら右辺も $C^k$ 級です。従って $P$ は $C^{k+1}$ 級になります。

$k=1$ から帰納して局所逆は滑らかになります。ただし領域全体で一意とは限りません。

例えば

$$
X(t,x,y,z)=(t,e^x\cos y,e^x\sin y,z)
$$

を $\mathbb R^4$ 上で考えます。第二・第三成分の $(x,y)$ に関する微分は

$$
\begin{pmatrix}
e^x\cos y&-e^x\sin y\\
e^x\sin y&e^x\cos y
\end{pmatrix}
$$

です。第一・第四成分の微分は恒等なので、この2次ブロックの行列式が全体の $DX$ の行列式になります。

$$
\det DX=e^{2x}(\cos^2 y+\sin^2 y)=e^{2x}>0.
$$

従って各点で逆関数定理の仮定を満たします。しかし $y$ と $y+2\pi$ は同じ参照値を与えます。局所的には標識を使えても、この領域全体では事象の一意性を失います。例えば $-\pi<y<\pi$ に制限すれば、原点と負の実軸を除く平面に相当する第二・第三成分の範囲で一意な逆が取れます。範囲外の参照値を指定しても点は得られません。

## 3. スカラーの関係的観測量

参照場 $X$ で指定された事象でスカラー場 $f$ を読めば、固定した座標点ではなく標識の値を入力とする関数になります。これが最も単純な関係的測定です。

<a id="def-aqg2-relational-scalar"></a>

<!-- formal-statement-start -->
> **定義（スカラーの関係的観測量）**
> $X:U\to V$ を[可逆な参照場](#def-aqg2-reference-fields)、$f:U\to\mathbb R$ を滑らかなスカラー場とする。参照値 $u\in V$ におけるスカラーの関係的観測量を

$$
F_{f,X}(u)=f(p_X(u))=(f\circ X^{-1})(u)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg2-relational-scalar -->
### 例：時計を読んでから温度を読む

第2節の $X=(2t,x+t,y,z)$ に対して $f(t,x,y,z)=t+x^2$ とします。参照値を $(4,3,0,0)$ とすると $p_X(u)=(2,1,0,0)$ なので $F_{f,X}(u)=2+1^2=3$ です。

**定義の確認**：$X$ は先の例で可逆性を確認済みで、$f$ は全域で滑らかです。指定した値は $V=\mathbb R^4$ に属し、唯一の事象での評価が定まります。一般の参照値に対しても

$$
F_{f,X}(\tau,\xi,\eta,\zeta)
=\tau/2+(\xi-\tau/2)^2
$$

という滑らかな関数が得られます。
<!-- definition-example-end -->

点の名前を変えたときに値が保たれるかを調べます。$\psi:U\to U$ を微分同相とし、$f'=\psi^*f$、$X'^A=\psi^*X^A$ とします。ここでプライムは微分ではなく引き戻し後の場を示す印です。標識も測定対象も同じ $\psi$ で変換します。

<a id="prop-aqg2-relational-scalar-invariance"></a>

<!-- formal-statement-start -->
> **命題（スカラーの関係的観測量の同時変換不変性）**
> $X:U\to V$ を可逆な参照場、$f$ を滑らかな実スカラー場、$\psi:U\to U$ を微分同相とする。$X'=X\circ\psi$ および $f'=f\circ\psi$ と置くと、$X'$ も可逆な参照場であり、全ての $u\in V$ で

$$
F_{f',X'}(u)=F_{f,X}(u).
$$
<!-- formal-statement-end -->

### 証明の見取り図

同じ参照値を与える事象は変換前後で同じ座標点とは限りません。変換後の参照場を逆にたどると $\psi^{-1}$ が現れます。場の引き戻しに現れる $\psi$ と相殺することが核心です。

<!-- proof-start -->
### 証明

$X'$ は微分同相の合成なので滑らかです。$q=\psi^{-1}(p_X(u))$ と置くと

$$
X'(q)=X(\psi(\psi^{-1}(p_X(u))))=u.
$$

逆方向も、任意の $q\in U$ に対して

$$
\psi^{-1}(p_X(X'(q)))
=\psi^{-1}(X^{-1}(X(\psi(q))))=q.
$$

従って $p_{X'}=\psi^{-1}\circ p_X$ は両側逆で滑らかです。特に $X'$ の像は変換前と同じ $V$ です。

[スカラーの関係的観測量](#def-aqg2-relational-scalar)の定義に代入すると

$$
F_{f',X'}(u)
=f'(p_{X'}(u))
=f(\psi(\psi^{-1}(p_X(u))))
=f(p_X(u)).
$$

これが主張です。
<!-- proof-end -->

### 数値で確認する

第2節の $X$ と $f=t+x^2$ に $\psi(t,x,y,z)=(t,x+1,y,z)$ を適用します。$X'=(2t,x+1+t,y,z)$、$f'=t+(x+1)^2$ です。参照値 $u=(4,3,0,0)$ では $p_{X'}(u)=(2,0,0,0)$ なので

$$
f'(p_{X'}(u))=2+(0+1)^2=3.
$$

もし $f$ だけ変換して $X$ を固定すれば $f'(p_X(u))=2+(1+1)^2=6$ です。この場合には逆写像側の $\psi^{-1}$ が現れないため、証明での相殺が失われます。

ここで不変なのは同じ参照値で評価した関数です。参照値そのものの目盛りを変える操作は別です。$W\subset\mathbb R^4$ を開集合、$h:V\to W$ を微分同相として $Y=h\circ X$ とすれば、$Y^{-1}=X^{-1}\circ h^{-1}$ なので

$$
F_{f,Y}(v)=F_{f,X}(h^{-1}(v)).
$$

つまり $v=h(u)$ を指定すれば同じ測定を表しますが、数字だけを固定すると一般に別の測定です。

## 4. 計量も参照値の上で比較する

スカラーの値だけでなく、二つの標識が近いときの時空の距離や因果型も比較したいとします。参照値空間の点 $u$ における接ベクトル $v,w\in T_uV$ は、$dp_X{}_u:T_uV\to T_{p_X(u)}U$ で対応する時空の接ベクトルに送れます。その二つを時空の計量で測ります。第1節の引き戻しの定義を、始域 $V$、終域 $U$ の写像 $p_X$ に適用するわけです。

座標 $u^A$ で $e_A=\partial/\partial u^A$ とすると、[微分の座標表示](../../../幾何系/GEO/GEO2/index.md#thm-geo2-differential-coordinate)と双線形性によって、この測定で得る双線形形式を $G$、座標基底での成分を $G_{AB}=G(e_A,e_B)$ と書けば

$$
\begin{aligned}
dp_X{}_u e_A
&=\frac{\partial p_X^a}{\partial u^A}(u)\partial_a|_{p_X(u)},\\
G_{AB}(u)
&=g_{ab}(p_X(u))
\frac{\partial p_X^a}{\partial u^A}(u)
\frac{\partial p_X^b}{\partial u^B}(u).
\end{aligned}
$$

となります。行列の形では $G=(Dp_X)^{\mathsf T}g\,Dp_X$ です。ここでは $g,G$ をそれぞれの座標基底での行列として書き、転置は上付きの $\mathsf T$ で表します。

<a id="def-aqg2-relational-metric"></a>

<!-- formal-statement-start -->
> **定義（関係的計量）**
> $g$ を $U$ 上の滑らかなLorentz計量、$X:U\to V$ を[可逆な参照場](#def-aqg2-reference-fields)とする。$V$ 上の関係的計量を

$$
G_{g,X}=p_X^*g
$$

> と定める。具体的に $u\in V$ と $v,w\in T_uV$ に対して

$$
(G_{g,X})_u(v,w)=
g_{p_X(u)}(dp_X{}_u v,dp_X{}_u w)
$$

> である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg2-relational-metric -->
### 例：ずれる標識で平坦時空を測る

$g=-dt^2+dx^2+dy^2+dz^2$、$X=(2t,x+t,y,z)$ とします。線素の $dt,dx$ などは[実数値関数の微分](../../../幾何系/GEO/GEO2/index.md#def-geo2-function-differential)（余ベクトル）です。線素では、対称テンソルを次のように省略して書きます。

$$
dt^2=dt\otimes dt,\qquad
dt\,dx=\frac{dt\otimes dx+dx\otimes dt}{2}.
$$

参照値上では $dt$ を $d(t\circ p_X)$ の略記として使います。[余ベクトルの引き戻し](../../../幾何系/GEO/GEO2/index.md#def-geo2-covector-pullback)と連鎖律により

$$
\begin{aligned}
d(t\circ p_X)&=\tfrac12 d\tau,\\
d(x\circ p_X)&=d\xi-\tfrac12 d\tau,\\
d(y\circ p_X)&=d\eta,\qquad d(z\circ p_X)=d\zeta.
\end{aligned}
$$

この代入は計量の両引数に $dp_X$ を挿入することに対応します。参照値の座標基底と双対な余ベクトル $d\tau,d\xi,d\eta,d\zeta$ を使って

$$
\begin{aligned}
G_{g,X}
&=-d\tau^2/4+(d\xi-d\tau/2)^2+d\eta^2+d\zeta^2\\
&=d\xi^2-d\tau\,d\xi+d\eta^2+d\zeta^2
\end{aligned}
$$

を得ます。線素の交差項は $2G_{01}d\tau d\xi$ を意味するので、行列は

$$
(G_{AB})=
\begin{pmatrix}
0&-1/2&0&0\\
-1/2&1&0&0\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
$$

**定義の確認**：$g$ は定数係数で滑らか、対称で、標準基底で行列が $\operatorname{diag}(-1,1,1,1)$ となるLorentz計量です。$X$ は[可逆な参照場](#def-aqg2-reference-fields)の例で確認済みです。逆写像の微分の行列は

$$
J=Dp_X=
\begin{pmatrix}
1/2&0&0&0\\
-1/2&1&0&0\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
$$

三角行列なので $\det J=1/2$ です。上で導いた $J^{\mathsf T}gJ$ は先ほどの $G_{AB}$ と一致し、定義どおり両引数に微分が入っています。対称な定数行列なので対称性・滑らかさも満たします。

[Lorentz内積の定義](../../../幾何系/LORG/LORG1/index.md#def-lorg1-lorentz-inner-product)では非退化性と慣性指数を確認します。実対称行列の[慣性指数](../../../基礎科目/LA/LA6/index.md#def-la6-inertia-index)は正・負・零固有値の個数です。上左の2次ブロックは実対称で、固有値の積はその行列式 $-1/4$ です。従って正負各1個、残りは正の固有値 $1,1$ で、零固有値はありません。これでLorentz符号と非退化性を確認できました。

$G_{00}=G(e_0,e_0)=0$ でも $e_0$ は非零で、$G(e_0,e_1)=-1/2$ ですから退化を意味しません。[因果型の定義](../../../幾何系/LORG/LORG1/index.md#def-lorg1-causal-type)により、空間標識を固定した時計方向は光的です。時計の読みが固有時であるとは仮定していません。
<!-- definition-example-end -->

同じ参照値空間を比較すれば、計量の成分も同時変換で保たれるはずです。

<a id="prop-aqg2-relational-metric-invariance"></a>

<!-- formal-statement-start -->
> **命題（関係的計量の同時変換不変性）**
> $g$ を $U$ 上の滑らかなLorentz計量、$X:U\to V$ を可逆な参照場、$\psi:U\to U$ を微分同相とする。$g'=\psi^*g$ および $X'=X\circ\psi$ に対して、$G_{g,X}$ は $V$ 上の滑らかなLorentz計量であり

$$
G_{g',X'}=G_{g,X}
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

スカラーの場合は点の像で $\psi$ と $\psi^{-1}$ が相殺しました。計量の場合は点だけでなく、接ベクトルに作用する微分も相殺する必要があります。逆写像の微分と連鎖律がその役割を果たします。

<!-- proof-start -->
### 証明

$dp_X{}_u$ は各点で線形同型です。$p_X(u)$ でLorentz直交基底 $b_a$ を選び、$E_a=(dp_X{}_u)^{-1}b_a$ と置くと $E_a$ は $T_uV$ の基底です。[関係的計量](#def-aqg2-relational-metric)の定義から

$$
G_u(E_a,E_b)=g_{p_X(u)}(b_a,b_b).
$$

従って関係的計量の行列もこの基底で $\operatorname{diag}(-1,1,1,1)$ になります。対称性は $g$ の対称性から、滑らかさは $g,p_X$ の滑らかさから成分式で従います。

[スカラーの関係的観測量の同時変換不変性](#prop-aqg2-relational-scalar-invariance)の証明で確認した逆写像の関係から $q=p_{X'}(u)$ とすると $\psi(q)=p_X(u)$ です。さらに $\psi\circ p_{X'}=p_X$ に[写像の微分の連鎖律](../../../幾何系/GEO/GEO2/index.md#thm-geo2-composition-differential)を点 $u$ で適用して

$$
d\psi_q\circ dp_{X'}{}_u=dp_X{}_u
$$

を得ます。

[関係的計量](#def-aqg2-relational-metric)の定義を用いて、任意の $v,w\in T_uV$ に対し

$$
\begin{aligned}
(G_{g',X'})_u(v,w)
&=(\psi^*g)_q(dp_{X'}{}_u v,dp_{X'}{}_u w)\\
&=g_{\psi(q)}(d\psi_q dp_{X'}{}_u v,d\psi_q dp_{X'}{}_u w)\\
&=g_{p_X(u)}(dp_X{}_u v,dp_X{}_u w)\\
&=(G_{g,X})_u(v,w).
\end{aligned}
$$

任意の点と接ベクトルで一致するので、二つの計量は同一です。
<!-- proof-end -->

### 非線形の変換でも微分は相殺する

$g=-dt^2+dx^2+dy^2+dz^2$、$X(t,x,y,z)=(t,x,y,z)$ とし、

$$
\psi(t,x,y,z)=(t,x+t^2,y,z)
$$

を考えます。逆は $(t,x-t^2,y,z)$ なので全域で微分同相です。変換された計量は

$$
g'=-dt^2+(dx+2t\,dt)^2+dy^2+dz^2.
$$

一方 $X'=(t,x+t^2,y,z)$ の逆は $(\tau,\xi-\tau^2,\eta,\zeta)$ なので $dt=d\tau$、$dx=d\xi-2\tau d\tau$ です。ここでの $dt,dx$ は $p_{X'}$ による余ベクトルの引き戻しです。係数 $2t$ も逆写像で $2\tau$ と評価します。$g'$ の第二項では

$$
dx+2t\,dt=d\xi-2\tau d\tau+2\tau d\tau=d\xi.
$$

従って $G_{g',X'}=-d\tau^2+d\xi^2+d\eta^2+d\zeta^2=G_{g,X}$ です。計量成分は $x$ 座標の上では変化しましたが、参照値に基づく測定は保たれます。

## 5. 有限領域と境界を指定するとき

参照値空間で集合 $B\subset V$ を選ぶと、時空側の領域は

$$
D_X=X^{-1}(B)=\{p\in U:X(p)\in B\}.
$$

ここで $X^{-1}(B)$ は集合の逆像を表し、点ごとの逆写像 $p_X$ による $B$ の像とも一致します。例えば全座標が $-1$ 以上 $1$ 以下の箱を $B$ とすれば、時計と空間標識の読みで切り取った領域になります。この領域は次講で学ぶ因果ダイヤモンドとは限りませんが、座標点の集合を外部から固定するのとは異なる構成です。

変換後には $p\in D_{X'}$ と $X(\psi(p))\in B$ が同値であり、

$$
D_{X'}=\psi^{-1}(D_X)
$$

となります。微分同相は連続で逆も連続なので、$U$ 内で取った内部と閉包を保ちます。実際、開近傍の像も逆像も開近傍になるため、境界を特徴づける「どの近傍も集合とその補集合に交わる」という条件も保存されます。従って $U$ 内の相対境界について

$$
\partial D_{X'}=\psi^{-1}(\partial D_X)
$$

です。参照場を一緒に変換すれば、領域や境界も対応して動きます。

ただし物理的にどの微分同相をゲージの冗長性とみなすかは、許容する場の集合と境界条件によります。例えば境界の点とそこでの時計値を固定する条件を課した問題では、その条件を破る写像は同じ変分問題の対称性として扱えません。境界で非自明に作用する変換には、後に学ぶ表面電荷を伴う場合もあります。本講の二つの不変性は、全データを同時に引き戻したときの数学的恒等式であり、全ての境界対称性が物理的に自明だと主張するものではありません。

また参照場が力学的な物質場であれば、その運動方程式やエネルギーも考える必要があります。四つの可逆な参照場があらゆる重力解に大域的に存在するという仮定は置いていません。局所的な逆が取れる領域に限定した構成でも、物理的な測定を記述する出発点になります。

## 6. 演習

### 演習 AQG2-A1：固定点での評価

$\mathbb R^4$ 上で $f(t,x,y,z)=t+x$、$\psi(t,x,y,z)=(t+2,x-1,y,z)$ とする。$\psi^*f$ を求め、原点で変換前後の値を比較せよ。

- Level: A

<!-- solution-start -->
#### 詳細解答

第1節のスカラー場の引き戻しの定義では場の引数に $\psi$ を代入するので、

$$
(\psi^*f)(t,x,y,z)=(t+2)+(x-1)=t+x+1.
$$

原点では $f(0)=0$、$(\psi^*f)(0)=1$ です。同じ座標点を指定した評価は不変ではありません。
<!-- solution-end -->

### 演習 AQG2-A2：参照値から事象を求める

$U=V=\mathbb R^4$、$X=(3t,x-2t,y,z)$、$f=t^2+x$ とする。$X$ が可逆な参照場であることを確認し、$F_{f,X}(6,1,0,0)$ を求めよ。

- Level: A

<!-- solution-start -->
#### 詳細解答

$X(p)=(\tau,\xi,\eta,\zeta)$ を解きます。$3t=\tau$ より $t=\tau/3$、$x-2t=\xi$ より $x=\xi+2\tau/3$ です。残りは $y=\eta,z=\zeta$ なので

$$
p_X=(\tau/3,\xi+2\tau/3,\eta,\zeta).
$$

任意の参照値に対して一意で、$X$ と $p_X$ は一次式で滑らかです。[可逆な参照場](#def-aqg2-reference-fields)の条件を満たします。$u=(6,1,0,0)$ では $p_X(u)=(2,5,0,0)$ であり、[スカラーの関係的観測量](#def-aqg2-relational-scalar)は $2^2+5=9$ です。
<!-- solution-end -->

### 演習 AQG2-A3：目盛りの変更

$X=(t,x,y,z)$、$f=t+x$、$Y=(2t,x,y,z)$ を全て $\mathbb R^4$ 上で考える。$F_{f,X}(4,1,0,0)$ と $F_{f,Y}(4,1,0,0)$ を求めよ。前者と同じ事象を $Y$ で指定する値も求めよ。

- Level: A

<!-- solution-start -->
#### 詳細解答

$X^{-1}$ は恒等写像なので最初の値は $4+1=5$ です。$Y^{-1}(\tau,\xi,\eta,\zeta)=(\tau/2,\xi,\eta,\zeta)$ なので二番目は $2+1=3$ です。最初の事象は $(4,1,0,0)$ であり、その点で $Y$ を評価すると $(8,1,0,0)$ です。実際に $Y^{-1}(8,1,0,0)=(4,1,0,0)$ となり、測定値は5に戻ります。
<!-- solution-end -->

### 演習 AQG2-A4：局所逆と大域逆

$X(t,x,y,z)=(t,x^2,y,z)$ とする。$x>0$ の領域ではどの参照値の範囲で可逆か。$x<0$ も許すと何が壊れるか。

- Level: A

<!-- solution-start -->
#### 詳細解答

$x>0$ なら第二参照値 $\xi=x^2$ は正で、逆は $x=\sqrt{\xi}$ です。他の三成分は恒等であるため、$V=\{(\tau,\xi,\eta,\zeta):\xi>0\}$ に対して全単射です。逆写像も $\xi>0$ では滑らかです。

各成分を $(t,x,y,z)$ で偏微分すると、$x\ne0$ の領域では

$$
DX=\operatorname{diag}(1,2x,1,1),\qquad \det DX=2x\ne0.
$$

[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)で各点の近くの逆は取れますが、$(t,x,y,z)$ と $(t,-x,y,z)$ が同じ参照値を与えます。逆が一意でないので、[可逆な参照場](#def-aqg2-reference-fields)の条件は成立しません。さらに $x=0$ を含めれば、その点で微分も可逆でなくなります。
<!-- solution-end -->

### 演習 AQG2-B1：非線形の同時変換

$X=(t,x,y,z)$、$f=x^2+t$、$\psi=(t,x+t^2,y,z)$ を $\mathbb R^4$ 上で考える。$X',f',p_{X'}$ を計算し、一般の参照値 $u=(\tau,\xi,\eta,\zeta)$ で不変性を確認せよ。$X$ を固定したままではどうなるか。

- Level: B

<!-- solution-start -->
#### 詳細解答

$\psi$ の逆は $(t,x-t^2,y,z)$ で滑らかです。引き戻しから

$$
X'=(t,x+t^2,y,z),\qquad f'=(x+t^2)^2+t.
$$

$X'(p)=u$ を解くと $t=\tau$、$x=\xi-\tau^2$、$y=\eta,z=\zeta$ です。従って

$$
f'(p_{X'}(u))=(\xi-\tau^2+\tau^2)^2+\tau
=\xi^2+\tau.
$$

変換前の $p_X(u)=u$ での値と一致し、[同時変換不変性](#prop-aqg2-relational-scalar-invariance)を具体的に確認できました。

$X$ を固定すれば、$f'(p_X(u))=(\xi+\tau^2)^2+\tau$ です。差は $2\xi\tau^2+\tau^4$ となり、例えば $\tau=1,\xi=0$ では1です。逆写像による引数の補正がないことが差の原因です。
<!-- solution-end -->

### 演習 AQG2-B2：交差項を持つ関係的計量

$g=-dt^2+dx^2+dy^2+dz^2$、$X=(t,x-2t,y,z)$ を $\mathbb R^4$ 上で考える。関係的計量の行列と行列式を求め、$\xi,\eta,\zeta$ を固定した曲線の因果型を調べよ。

- Level: B

<!-- solution-start -->
#### 詳細解答

逆は $t=\tau,x=\xi+2\tau,y=\eta,z=\zeta$ です。微分は $dt=d\tau$、$dx=d\xi+2d\tau$ なので、[関係的計量](#def-aqg2-relational-metric)に従って

$$
G=-d\tau^2+(d\xi+2d\tau)^2+d\eta^2+d\zeta^2
$$

となります。展開すると $3d\tau^2+4d\tau d\xi+d\xi^2+d\eta^2+d\zeta^2$ なので

$$
(G_{AB})=
\begin{pmatrix}
3&2&0&0\\
2&1&0&0\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
$$

交差項は $2G_{01}d\tau\,d\xi$ なので $G_{01}=G_{10}=2$ です。行列式は

$$
\det G=(3\cdot1-2^2)\cdot1\cdot1=-1.
$$

実対称な2次ブロックの固有値の積が負なので正負各1個、残り二つは正です。[Lorentz内積の定義](../../../幾何系/LORG/LORG1/index.md#def-lorg1-lorentz-inner-product)の条件を満たします。固定標識の曲線の接ベクトルは $\partial/\partial\tau$、その計量で測った二乗は $G_{00}=3>0$ なので[因果型の定義](../../../幾何系/LORG/LORG1/index.md#def-lorg1-causal-type)により空間的です。時空側でも接ベクトルは $(1,2,0,0)$ であり、二乗は $-1+4=3$ です。参照値の第一成分を時計と名付けても、この固定標識の曲線が物理的な時計の軌跡になるとは限りません。
<!-- solution-end -->

### 演習 AQG2-B3：参照領域の変換

$U=V=\mathbb R^4$、$X=(t,x,y,z)$ とし、$B=\{u:|\tau|\le1,|\xi|\le2,|\eta|\le1,|\zeta|\le1\}$ とする。$\psi=(t,x+3,y,z)$ に対し $X'=X\circ\psi$ として $D_X,D_{X'}$ の $x$ の範囲を求めよ。$x=2$ の面はどこへ対応するか。$f=x$ の変換前後の関係的測定をこの面上で比較せよ。

- Level: B

<!-- solution-start -->
#### 詳細解答

$D_X$ では $-2\le x\le2$ です。$D_{X'}$ では $-2\le x+3\le2$ なので $-5\le x\le-1$ です。他の座標条件は変わりません。$x=2$ の面の逆像は $x+3=2$、すなわち $x=-1$ です。

対応する参照値は $\xi=2$ です。変換前の $f=x$ は2、変換後の $f'=x+3$ は $-1+3=2$ になります。[スカラーの関係的観測量の同時変換不変性](#prop-aqg2-relational-scalar-invariance)の結果は境界上でも成立します。時空側の元の面を固定したままではこの対応にはなりません。
<!-- solution-end -->

### 演習 AQG2-C1：スカラーと計量の同時比較

$U=V=\mathbb R^4$、$g=-dt^2+dx^2+dy^2+dz^2$、$f=t+x^2$、$X=(2t,x+t,y,z)$ とする。微分同相 $\psi(t,x,y,z)=(t,x+2t,y,z)$ で全てを引き戻す。

1. $X'$ と $p_{X'}$、$f'$ を求めよ。
2. $u=(4,3,0,0)$ における変換前後の関係的測定を求めよ。
3. $g'$ を求め、$G_{g',X'}$ の線素と $G_{g,X}$ が一致することを直接計算せよ。
4. $X$ だけ固定して $g'$ を評価した関係的計量は同じか。固定標識の曲線の因果型も比較せよ。

- Level: C

<!-- solution-start -->
#### 詳細解答

**(1)** $\psi^{-1}(t,x,y,z)=(t,x-2t,y,z)$ であり、逆も滑らかです。従って

$$
X'=(2t,x+3t,y,z),\qquad f'=t+(x+2t)^2.
$$

$2t=\tau$ と $x+3t=\xi$ を解くと

$$
p_{X'}(u)=(\tau/2,\xi-3\tau/2,\eta,\zeta).
$$

**(2)** 変換前は $p_X(4,3,0,0)=(2,1,0,0)$ で、$f=2+1=3$ です。変換後は $p_{X'}(4,3,0,0)=(2,-3,0,0)$ であり、

$$
f'(2,-3,0,0)=2+(-3+4)^2=3.
$$

**(3)** $\psi$ で第二座標は $x+2t$ に移るので

$$
g'=-dt^2+(dx+2dt)^2+dy^2+dz^2.
$$

$p_{X'}$ の微分は $dt=d\tau/2$、$dx=d\xi-3d\tau/2$ です。これを[関係的計量](#def-aqg2-relational-metric)に代入すると

$$
dx+2dt=d\xi-d\tau/2.
$$

従って

$$
G_{g',X'}=-d\tau^2/4+(d\xi-d\tau/2)^2+d\eta^2+d\zeta^2.
$$

変換前の逆写像 $p_X$ では $dt=d\tau/2$、$dx=d\xi-d\tau/2$ なので、$g$ に代入して全く同じ式を得ます。展開すればどちらも $d\xi^2-d\tau d\xi+d\eta^2+d\zeta^2$ となり、[関係的計量の同時変換不変性](#prop-aqg2-relational-metric-invariance)を直接確認できました。

**(4)** $X$ を固定したなら $p_X$ を $g'$ に代入します。このとき $dx+2dt=d\xi+d\tau/2$ ですから

$$
G_{g',X}=d\xi^2+d\tau d\xi+d\eta^2+d\zeta^2.
$$

交差項の符号が異なるので同じ計量ではありません。ただし固定標識の方向 $\partial/\partial\tau$ の二乗は両者とも0で、光的です。一つの方向の因果型が一致しても全ての成分が一致するわけではありません。例えば方向 $\partial/\partial\tau+\partial/\partial\xi$ の二乗は変換前の計量では $1-1=0$、$G_{g',X}$ では $1+1=2$ で空間的です（[因果型の定義](../../../幾何系/LORG/LORG1/index.md#def-lorg1-causal-type)）。同時変換の仮定を落とすと、接ベクトルの変換の相殺が失われます。
<!-- solution-end -->

## 7. 次の講義への接続

関係的な測定では、物理的に指定した参照値を保持し、場と参照枠を同じ写像で変換すると、スカラーの値も計量も保たれました。参照場の可逆性は測定事象の一意性を支える条件です。次講では、有限な時空領域を時計や物差しだけでなく、二つの事象から光で到達できる範囲によって指定し、因果ダイヤモンドの境界を調べます。

参考文献：C. Rovelli, *Quantum Gravity*（関係的な観測量と背景独立性）；R. M. Wald, *General Relativity*（微分同相と一般共変性）。本講は古典的な参照場の可逆性を仮定した構成です。
