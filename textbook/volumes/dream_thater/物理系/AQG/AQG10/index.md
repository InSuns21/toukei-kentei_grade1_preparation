# AQG10 膨張・せん断と重力時計

<!-- definition-example-audit: strict -->

[AQG9の横断切断面](../AQG9/index.md#prop-aqg9-cut-metric)では、光線方向を除いた二次元の物差しを得ました。今度は同じ光線を追って切断面を移動させます。光線束は面積を増やすだけでなく形を変えます。形の変化が面積の増え方を遅らせるなら、一定の面積に達するまでのアフィン媒介の長さも変わるはずです。これを重力場自身から作る時計として定量化します。

以下、滑らかな4次元Lorentz時空 $(M,g)$、符号 $(-,+,+,+)$、$c=1$ を用います。[光的超曲面](../AQG9/index.md#def-aqg9-null-induced-form) $N$ 上で、[光的法線の測地線性](../AQG9/index.md#prop-aqg9-generator-geodesic)により未来向きの非零法線場をアフィン媒介の接ベクトル $k$ に取り直します。

局所的に光線を $y=(y^1,y^2)$ で区別し、各光線に沿うアフィンパラメータを $u$ とします。光線が交差せず $(u,y^1,y^2)$ が滑らかな座標になる区間だけを扱い、$k=\partial_u$ と書きます。

プライムは $y$ を固定した $u$ 微分、すなわち任意の滑らかな関数 $f(u,y)$ について

$$
f'=\partial_u f=\frac{\partial f}{\partial u}
$$

を表します。一つの光線に固定すれば $df/du$ と同じです。

以下、添字 $A,B,C,D$ は $1,2$ を動き、同じ上下添字の反復は和を表します。$\nabla$ は計量両立かつ捩率零のLevi-Civita接続です。

## 1. 切断面の面積と形を分ける

$u$ 一定の切断面の接基底を $E_A=\partial_{y^A}$（$A=1,2$）とすると、$[k,E_A]=0$ です。[横断切断面の正定値計量](../AQG9/index.md#prop-aqg9-cut-metric)により $q_{AB}=g(E_A,E_B)$ は正定値です。

成分を並べた行列も $q$ と略記し、$\operatorname{diag}(a,b)$ は対角成分 $a,b$ の対角行列です。切断面のベクトル $X=x^AE_A$ に対し

$$
g(X,X)=x^Aq_{AB}x^B
$$

なので、正定値性は全ての非零の実座標ベクトルについてこの二次形式が正になることです。逆行列の成分を $q^{AB}$ と書きます。これは三次元の退化した誘導形式の逆ではありません。

切断面を $u=w(y)$ と選び直します。$\partial_Aw=\partial w/\partial y^A$ と書くと、連鎖律によりその接基底は $E_A+(\partial_A w)k$ となります。[光的超曲面の商計量の定理](../AQG9/index.md#thm-aqg9-quotient-metric)によれば、退化した誘導形式の核が $\mathbb R k$ です（商計量自体は正定値です）。$g(k,E_A)=g(k,k)=0$ なので

$$
g(E_A+(\partial_Aw)k,E_B+(\partial_Bw)k)=g(E_A,E_B).
$$

従って計量成分は $q_{AB}(w(y),y)$ です。光線ごとに異なる切断点を選んでも同じ式で面積を評価できます。

[光的スクリーンと光学分解](../../GR/GR34/index.md#def-gr34-null-optics)を、この切断面をスクリーンとして適用します。[横断切断面の正定値計量](../AQG9/index.md#prop-aqg9-cut-metric)により切断面に直交する補助光的法線 $\ell$ を $g(k,\ell)=-1$ と選べます。スクリーンへの射影は $E_A$ に恒等的に作用するので、光学テンソルの成分は $B_{AB}=g(E_A,\nabla_{E_B}k)$ で、その跡が膨張 $\theta=q^{AB}B_{AB}$、対称部分の跡零部分がせん断、反対称部分が回転です。GR34の $\hat\theta,\hat\sigma,\hat\omega$ をここではハットなしで書きます。

$$
\sigma_{AB}=\frac{B_{AB}+B_{BA}}2-\frac{\theta}{2}q_{AB},
\qquad \omega_{AB}=\frac{B_{AB}-B_{BA}}2.
$$

$q^{AB}q_{AB}=2$ なので、せん断は実際に $q^{AB}\sigma_{AB}=0$ を満たします。

ここでは法線場なので回転は消えます。実際、[光的超曲面の誘導形式](../AQG9/index.md#def-aqg9-null-induced-form)に従い、局所定義関数 $F$ に対し $k=f g^{-1}dF$ と書きます。$g^{-1}dF$ は $g(g^{-1}dF,X)=X(F)$ を満たすベクトルで、$f$ は非零の滑らかな倍率です。積の微分で生じる $E_B(f)E_A(F)$ は $E_A(F)=0$ により消えるため

$$
B_{AB}=f\{E_B(E_AF)-(\nabla_{E_B}E_A)F\}.
$$

二添字を交換して差を取ると、Levi-Civita接続の捩率零条件から $f([E_B,E_A]-\nabla_{E_B}E_A+\nabla_{E_A}E_B)F=0$ です。従って $B$ は対称です。

また捩率零条件 $\nabla_kE_A-\nabla_{E_A}k=[k,E_A]=0$ と計量両立性から

$$
q'_{AB}=g(\nabla_{E_A}k,E_B)+g(E_A,\nabla_{E_B}k)=2B_{AB}.
$$

従って $q'=\theta q+2\sigma$。一様に拡大する成分と形だけを変える成分が、この一つの式に現れます。

切断面の座標面積要素を $dy^1dy^2$ とします。基底 $E_1,E_2$ の張る平行四辺形の面積の二乗は、底辺の長さの二乗と高さの二乗の積です。$q_{11}>0$ なので高さの二乗は $q_{22}-q_{12}^2/q_{11}$、従って面積の二乗は $q_{11}q_{22}-q_{12}^2=\det q$ です。この Gram 行列の計算から、実際の面積要素は $\sqrt{\det q}\,dy^1dy^2$ です。

光線のラベル空間に、$u$ に依存しない正の基準面積要素 $\epsilon_0=b(y)\,dy^1dy^2$ を固定します（$b>0$）。面積の倍率の平方根を面積半径密度 $\rho$ と呼びます。計量からこの長さの二乗を除いた正定値計量 $h$ を形状計量と呼びます。二次元では $\det(\rho^{-2}q)=\rho^{-4}\det q$ なので、$h$ の面積要素は基準面積要素と一致します。

<a id="def-aqg10-area-shape"></a>

<!-- formal-statement-start -->
> **定義（光的切断面の面積・形状分解）**
> 光的超曲面の正定値切断面計量 $q_{AB}(u,y)$ と固定された正の基準面積要素 $\epsilon_0=b(y)\,dy^1dy^2$ に対し、面積半径密度 $\rho$ と形状計量 $h_{AB}$ を

$$
\rho=\left(\frac{\sqrt{\det q}}{b}\right)^{1/2}>0,
\qquad h_{AB}=\rho^{-2}q_{AB}
$$

> と定める。従って $\det h=b^2$、面積要素は $dA=\rho^2\epsilon_0$ である。
<!-- formal-statement-end -->

ここで $\rho$ は球対称でなくても使える、基準面積当たりの局所的な長さです。球全体の面積から作る単一の半径とは区別します。例えば角度によって異なる切断点を選ぶと、この密度は光線ごとに異なります。

<!-- definition-example-start: def-aqg10-area-shape -->
### 例：平坦な光円錐

[AQG9の光円錐の切断面計量](../AQG9/index.md#prop-aqg9-cut-metric)の具体例と同じく、未来光円錐 $t=r=u>0$ の角度座標 $(\vartheta,\varphi)$ で

$$
q=\operatorname{diag}(u^2,u^2\sin^2\vartheta).
$$

**定義の確認**：$0<\vartheta<\pi$ では非零の座標ベクトル $(x,z)$ に対して $u^2x^2+u^2\sin^2\vartheta\,z^2>0$ なので正定値です。基準を単位球面の面積要素 $b=\sin\vartheta$ とします。行列式は $u^4\sin^2\vartheta$、平方根は $u^2\sin\vartheta$ です。定義に代入すると $\rho=u>0$、$h=\operatorname{diag}(1,\sin^2\vartheta)$。$h$ の二次形式も非零の $(x,z)$ について $x^2+\sin^2\vartheta\,z^2>0$ です。$\det h=\sin^2\vartheta=b^2$ であり、面積は $\rho^2\epsilon_0=u^2\sin\vartheta\,d\vartheta d\varphi$ です。極では別の角度座標を使えば同じ面積要素になります。
<!-- definition-example-end -->

## 2. 面積半径密度の微分方程式

[GR34の体積と面積の対数微分](../../GR/GR34/index.md#prop-gr34-volume-area)によれば膨張は面積の相対変化率です。ここでは切断面上の面積密度でその関係を具体的に使い、さらに形状計量の微分と結び付けます。

GR34では光線に沿うアフィンパラメータを $\lambda$ と書きましたが、本講の $u$ がそれに当たります。曲率符号はGR34と同じです。Ricciテンソルの光的方向への縮約は（時空添字 $a,b$ は $0,1,2,3$）

$$
\operatorname{Ric}(k,k)=\operatorname{Ric}_{ab}k^ak^b
$$

です。形状変化の二乗 $D_u$ は $h$ の $u$ 微分を $h$ の二つの逆計量で縮約した量で、下付きの $u$ は微分に用いる座標を示します。

<a id="prop-aqg10-radius-equation"></a>

<!-- formal-statement-start -->
> **命題（光的面積半径密度の発展式）**
> 滑らかな4次元Lorentz時空で、光的超曲面を交差のないアフィン媒介の光的法線 $k=\partial_u$ と光線ラベル $y$ で座標表示する。[面積・形状分解](#def-aqg10-area-shape)を用いると

$$
\theta=2\rho'/\rho,\qquad
\sigma_{AB}=\tfrac12\rho^2 h'_{AB}.
$$

> $h^{AB}$ を $h$ の逆行列成分とし、$\sigma^{AB}=q^{AC}q^{BD}\sigma_{CD}$ とする。形状の変化の二乗を

$$
D_u=h^{AC}h^{BD}h'_{AB}h'_{CD}
$$

> と書く。このとき $D_u\ge0$、$\sigma_{AB}\sigma^{AB}=D_u/4$ であり、

$$
\rho''=-\frac{\rho}{8}D_u-\frac{\rho}{2}\operatorname{Ric}(k,k)
$$

> が成り立つ。せん断の添字を上げる計量は $q$ である。
<!-- formal-statement-end -->

見取り図：行列式の変化から膨張を取り出し、残りの形の変化をせん断にします。[光的Raychaudhuri方程式](../../GR/GR34/index.md#thm-gr34-null-raychaudhuri)へ代入すると膨張の二乗が消え、$\rho$ の二階微分が残ります。

<!-- proof-start -->
### 証明

二次元の行列式を $q_{11}q_{22}-q_{12}^2$ と展開して微分すると

$$
(\det q)'=q'_{11}q_{22}+q_{11}q'_{22}-2q_{12}q'_{12}
=(\det q)q^{AB}q'_{AB}.
$$

最後の等式は

$$
(q^{AB})=\frac1{\det q}
\begin{pmatrix}q_{22}&-q_{12}\\-q_{12}&q_{11}\end{pmatrix}
$$

を縮約に代入した結果です。$q'=2B$ だから $(\log\sqrt{\det q})'=\theta$。$b$ は一定なので $\sqrt{\det q}=b\rho^2$ を対数微分すると $\theta=2\rho'/\rho$ です。

$q=\rho^2 h$ を微分して

$$
B_{AB}=\rho\rho' h_{AB}+\tfrac12\rho^2 h'_{AB}.
$$

$\sigma=B-(\theta/2)q$ に代入すると最初の項が消えます。$\det h=b^2$ を同じ行列式公式で微分すると $h^{AB}h'_{AB}=0$ で、残った項は実際に跡零です。

$q^{AB}=\rho^{-2}h^{AB}$ なので、二つの逆計量と二つの $\sigma$ を縮約すると

$$
q^{AC}q^{BD}\sigma_{AB}\sigma_{CD}
=\tfrac14 h^{AC}h^{BD}h'_{AB}h'_{CD}.
$$

一点で $h$ に関する正規直交基底を選びます。微分済みの双線形形式 $h'$ の成分をその基底で $T_{AB}$ とすれば、逆計量が単位行列となるので

$$
D_u=\sum_{A,B=1}^2 T_{AB}^2=T_{11}^2+2T_{12}^2+T_{22}^2\ge0.
$$

ここでは微分後に一点の基底を変えており、$u$ に依存する基底を微分しているのではありません。これは逆行列自体を微分したものとの積ではありません。

第1節で回転が零であることを示しました。[GR34の光的Raychaudhuri方程式](../../GR/GR34/index.md#thm-gr34-null-raychaudhuri)のアフィン媒介の式を用いると

$$
\theta'=-\tfrac12\theta^2-\tfrac14 D_u-\operatorname{Ric}(k,k).
$$

$\theta=2\rho'/\rho$ の微分は $2\rho''/\rho-2(\rho'/\rho)^2$ です。右辺の第1項も $-2(\rho'/\rho)^2$ なので相殺し、

$$
2\rho''/\rho=-D_u/4-\operatorname{Ric}(k,k)
$$

となります。$\rho>0$ のもとで両辺に $\rho/2$ を掛けて主張を得ます。
<!-- proof-end -->

物質のエネルギー運動量テンソルが零の場合を真空と呼びます。[Einstein方程式とRicci集束条件](../../GR/GR35/index.md#prop-gr35-ricci-convergence)で用いた四次元の跡反転形から、真空Einstein方程式 $\operatorname{Ric}=\Lambda g$（$\Lambda$ は宇宙定数） では $g(k,k)=0$ なので曲率の縮約は零です。

物質がある場合も [Einstein方程式とRicci集束条件](../../GR/GR35/index.md#prop-gr35-ricci-convergence) により[零エネルギー条件](../../GR/GR35/index.md#def-gr35-nec)があれば $\operatorname{Ric}(k,k)\ge0$ となります。従ってどちらの場合も $\rho''\le0$。同じ初期 $\rho_0>0$、$p_0=\rho'_0>0$ から未来向きに出発し、条件が $[u_0,u]$ 全体で成り立つなら

$$
\rho(u)\le \rho_0+p_0(u-u_0).
$$

この不等式は $\rho'\le p_0$ を積分して得られます。真空ではせん断が零のとき右辺が厳密解です。真空でもせん断が非零の区間では $\rho'$ が減少し、同じ初期条件の無せん断解より $\rho$ の増加が抑えられます。

## 3. 重力時計：同じ面積にいつ達するか

光的曲線の固有時は零です。代わりにアフィンパラメータを使えますが、そのままでは任意の正の定数倍と原点の移動が残ります。始点での $\rho$ の増加率を掛ければ、この任意性を打ち消せます。この積を重力時計の読みと呼びます。二つの切断点は同じ光線上の同じ幾何学的な点として固定し、読みは固有時とは異なる量です。

<a id="def-aqg10-clock"></a>

<!-- formal-statement-start -->
> **定義（光的境界の重力時計）**
> 光的超曲面のアフィン媒介の光線上で、[面積・形状分解](#def-aqg10-area-shape)による面積半径密度を $\rho$ とする。二つの指定された切断点 $u_0<u_1$ に対し、$\rho>0$、初期勾配 $p_0=\rho'(u_0)>0$ とする。基準面積要素を固定したとき、重力時計の読みを

$$
U(y)=p_0(y)(u_1(y)-u_0(y))
$$

> と定める。光線ごとのアフィンパラメータの取り直し $\tilde u=a(y)u+c(y)$、$a(y)>0$ に対してこの読みは不変である。
<!-- formal-statement-end -->

実際、固定した $y$ で $a,c$ は定数です。逆変換 $u=(\tilde u-c)/a$ に連鎖律を適用すると

$$
\frac{d\rho}{d\tilde u}=\frac{d\rho}{du}\frac1a,
\qquad \tilde p_0=\frac{p_0}{a}.
$$

同じ切断点で $\tilde u_1-\tilde u_0=a(u_1-u_0)$ なので積が変わりません。基準面積要素そのものを変更すれば一般に $\rho$ と読みは変わります。比較では同じ基準を用います。

<!-- definition-example-start: def-aqg10-clock -->
### 例：先端を除いた平坦光円錐の時計

**定義の確認**：第1節の $\rho=u$ で $0<u_0=\epsilon R<u_1=R$、$R>0$、$0<\epsilon<1$ とします。$\rho>0$、$p_0=1>0$ であるから定義を適用でき、$U=(1-\epsilon)R$ です。例えば $\tilde u=3u+5$ なら $\rho=(\tilde u-5)/3$、$\tilde p_0=1/3$、$\tilde u_1-\tilde u_0=3(1-\epsilon)R$ なので同じ読みを得ます。
<!-- definition-example-end -->

ここから真空で、面積半径密度が区間全体で厳密に増える場合を考えます。終点の値を $R(y)=\rho(u_1,y)>0$ とし、始点が $\rho(u_0,y)=\epsilon R(y)$ となるように切断点を選びます。$0<\epsilon<1$ は全光線で共通とします。

$v=\rho/R$ と置くと、始点は $v=\epsilon$、終点は $v=1$。$\rho'>0$ なら $v$ は光線に沿う座標として使えます。ここで必要なのは単なる狭義単調性ではなく、導関数が零にならないことです。以後、各光線では $y,R$ を固定します。$\partial_v h_{AB}$ はこの固定のもとでの $v$ 微分（光線上では $dh_{AB}/dv$）です。$D_v$ は $D_u$ と同じ縮約で微分だけを $v$ に変えた量、$\Xi$ はその非負の変化を積み上げる積分です。

<a id="thm-aqg10-clock-integral"></a>

<!-- formal-statement-start -->
> **定理（真空でのせん断と時計の積分表示）**
> 4次元の真空Einstein時空の滑らかな光的超曲面で、光線が交差しないアフィン媒介区間 $[u_0,u_1]$ を考える。区間全体で

$$
\rho>0,\quad \rho'>0,\qquad R=\rho(u_1),\quad
\rho(u_0)=\epsilon R,\quad 0<\epsilon<1
$$

> を仮定する。$v=\rho/R$ による[面積・形状分解](#def-aqg10-area-shape)の形状計量を $h(v)$、逆行列を $h^{AB}$ と書く。
>
> [重力時計](#def-aqg10-clock)の初期勾配を $p_0=\rho'(u_0)$、読みを $U=p_0(u_1-u_0)$ とし、

$$
D_v=h^{AC}h^{BD}\partial_v h_{AB}\partial_v h_{CD},
\qquad
\Xi(v)=\frac18\int_\epsilon^v sD_s\,ds
$$

> と置く（$D_s$ は $v=s$ で評価）。すると

$$
\rho'(u(v))=p_0 e^{-\Xi(v)},\qquad
U=R\int_\epsilon^1 e^{\Xi(v)}\,dv
\ge (1-\epsilon)R.
$$

> 等号は区間で形状計量が一定、すなわちせん断が零である場合に限り成り立つ。
<!-- formal-statement-end -->

見取り図：[面積半径密度の発展式](#prop-aqg10-radius-equation)の独立変数を $u$ から $v$ へ変えます。勾配 $\rho'$ の対数の微分が形の変化の二乗になるため、積分してから逆数を取れば必要なアフィン長が得られます。

<!-- proof-start -->
### 証明

$p(v)=\rho'(u(v))>0$ とします。$dv/du=p/R>0$ なので逆関数 $u(v)$ が滑らかに存在します。各成分について $h'_{AB}=(\partial_v h_{AB})(p/R)$ であり、連鎖律から

$$
D_u=(p/R)^2D_v,\qquad
\rho''=\frac{dp}{dv}\frac{p}{R}.
$$

真空のため [面積半径密度の発展式](#prop-aqg10-radius-equation) のRicci項は零です。$\rho=Rv$ を代入すると

$$
\frac{dp}{dv}\frac{p}{R}
=-\frac{Rv}{8}\frac{p^2}{R^2}D_v.
$$

$p/R>0$ で割り、さらに $p$ で割ると

$$
\frac{d\log p}{dv}=-\frac{v}{8}D_v.
$$

$p>0$ なので対数の微分を積分できます。

$$
\log p(v)-\log p_0=-\frac18\int_\epsilon^v sD_s\,ds=-\Xi(v).
$$

従って $p=p_0 e^{-\Xi(v)}$。[重力時計の定義](#def-aqg10-clock)に現れるアフィン長を計算するため、逆関数の微分 $du/dv=R/p$ を $v$ について積分すると

$$
p_0(u_1-u_0)=p_0\int_\epsilon^1\frac{R}{p(v)}\,dv
=R\int_\epsilon^1 e^{\Xi(v)}\,dv.
$$

$D_v\ge0$ と $v>0$ より $\Xi\ge0$、従って積分は $1-\epsilon$ 以上です。

等号なら連続な非負関数 $e^\Xi-1$ の積分が零なので全区間で $\Xi=0$。微分すると $vD_v=0$、$D_v=0$。正定値計量による平方和なので $\partial_v h=0$ です。

逆に形状一定なら $\Xi=0$ となり等号です。$p/R>0$ のもとで $\partial_v h=0$ と $h'=0$ は同値で、せん断零とも同値です。
<!-- proof-end -->

例えば局所座標で $b=1$、$h(v)=\operatorname{diag}(v^{2m},v^{-2m})$（$m$ は実定数）を考えます。$v\ge\epsilon>0$ で正定値、行列式は1です。逆行列は $\operatorname{diag}(v^{-2m},v^{2m})$ です。対角行列なので $D_v$ には $(h^{11}\partial_v h_{11})^2$ と $(h^{22}\partial_v h_{22})^2$ だけが残ります。二つの括弧の値は $2m/v,-2m/v$ なので

$$
D_v=8m^2/v^2,\quad \Xi(v)=m^2\log(v/\epsilon).
$$

[時計積分表示](#thm-aqg10-clock-integral)に代入し、$e^{\Xi(v)}=(v/\epsilon)^{m^2}$ を積分すると時計の読みは

$$
U=R\epsilon^{-m^2}\frac{1-\epsilon^{1+m^2}}{1+m^2}.
$$

$m=0$ で $(1-\epsilon)R$ に戻り、$m=1,\epsilon=1/2$ では $U=3R/4$ となります。

無せん断時の $R/2$ より長くなりました。この例は一つの光線に沿う真空の光的制約の解であり、他の場の方程式や境界条件を含めた四次元解の存在をこの計算だけで保証するものではありません。

## 4. 全切断面の時計と面積

光線ごとの読みが異なるときは、どのように集約するかを明示する必要があります。以下では研究論文に合わせ、終点面積半径密度 $R$ を重みに使います。基準面積要素を全ラベル空間で積分して $4\pi$ に規格化し、終点の切断面がコンパクトで全光線が第3節の仮定を満たすとします。全切断面の面積を $\mathcal A$ とします。[面積・形状分解](#def-aqg10-area-shape)により終点の面積要素は $R^2\epsilon_0$ です。重み付き平均では $RU$ の積分を重み $R$ の積分で割ります。以下の下界は時計に対する下界であり、時計の上限を課すと面積の上限に読み替えられます。

<a id="prop-aqg10-average-bound"></a>

<!-- formal-statement-start -->
> **命題（平均重力時計と面積の下界）**
> コンパクトな光線ラベル面に正の基準面積要素 $\epsilon_0$ を取り $\int\epsilon_0=4\pi$ とする。全光線が[真空での時計積分表示](#thm-aqg10-clock-integral)の仮定を共通の $0<\epsilon<1$ について満たすとする。滑らかな正の終点面積半径密度 $R$ と時計 $U$ から

$$
\mathcal A=\int R^2\epsilon_0,\qquad
\bar U=\frac{\int RU\epsilon_0}{\int R\epsilon_0}
$$

> を定めると、

$$
\bar U\ge(1-\epsilon)\sqrt{\mathcal A/(4\pi)}.
$$

> 等号には全光線でせん断が零かつ $R$ がラベル面全体で同じ定数であることが必要十分である。
<!-- formal-statement-end -->

見取り図：点ごとの時計の下界を正の重みで積分し、残る一次と二次の面積積分を平方の非負性で比較します。

<!-- proof-start -->
### 証明

[時計の積分表示](#thm-aqg10-clock-integral)より $RU\ge(1-\epsilon)R^2$ なので

$$
\bar U\ge(1-\epsilon)\frac{\mathcal A}{I},\qquad
I=\int R\epsilon_0>0.
$$

平均 $I/(4\pi)$ を引いた平方を積分すると

$$
0\le\int(R-I/(4\pi))^2\epsilon_0
=\mathcal A-I^2/(4\pi).
$$

従って $I\le\sqrt{4\pi\mathcal A}$、ゆえに $\mathcal A/I\ge\sqrt{\mathcal A/(4\pi)}$ です。

等号なら第1の不等式では連続な非負の差 $R(U-(1-\epsilon)R)$ が全点で零、第2の不等式では $R-I/(4\pi)$ が全点で零です。前者は[時計積分表示の等号条件](#thm-aqg10-clock-integral)により各光線でせん断零を意味します。逆に二条件が成立すれば両不等式とも等号になります。
<!-- proof-end -->

従って古典的な時計の上限 $\bar U\le L$（$L>0$）を課すなら、$\mathcal A\le 4\pi L^2/(1-\epsilon)^2$ が必要です。これは古典的な幾何の制約で、量子状態の個数に関する結論はまだ得ていません。

## 5. どこで時計の座標表示が壊れるか

面積が正であることと、面積が増え続けることは別です。例えば局所的な真空の光的制約で、$b=1$、$h(u)=\operatorname{diag}(e^{2au},e^{-2au})$、$a>0$ とします。

$h^{-1}h'=\operatorname{diag}(2a,-2a)$ なので、対角成分の二乗和は $D_u=8a^2$ です。第2節の[発展式](#prop-aqg10-radius-equation)に代入すると $\rho''=-a^2\rho$ です。初期条件 $\rho(0)=r_0>0,\rho'(0)=p_0>0$ では

$$
\rho=r_0\cos(au)+(p_0/a)\sin(au),\qquad
\rho'=p_0\cos(au)-ar_0\sin(au).
$$

最初に $\rho'=0$ になるのは $au=\arctan(p_0/(ar_0))$ で、このとき $\rho=\sqrt{r_0^2+(p_0/a)^2}>0$。

切断面計量はまだ正定値ですが、$dv/du=0$ なので第3節の変数変換で $p$ を割れなくなります。これが増加枝に限定した理由です。この制約模型は完全な時空解の構成ではありません。

さらに面積自体が零になる場合があります。[GR34の入射光線の例](../../GR/GR34/index.md#ex-gr34-radial-null-expansion)では平坦時空でも $\rho=R-u$（$0\le u<R$）、$\theta=-2/(R-u)$ であり、初期値は $-2/R$ です。

[GR34の集束評価](../../GR/GR34/index.md#prop-gr34-focusing)の上限 $2/|\theta(0)|=R$ に達すると光線が交わります。この点に近づくと切断面の面積密度は零に収束しますが、時空曲率は零のままです。面積座標の転回、光線束の焦点、時空そのものの特異性を区別してください。

## 6. 演習

<a id="ex-aqg10-a01"></a>

### 演習 AQG10-A1：面積と形を分解する

- Level: A
- 狙い: 面積半径密度を取り出す

$b=1$、$q=\operatorname{diag}(9,4)$ について $\rho,h$ を求めよ。

<!-- solution-start -->
#### 詳細解答

非零の座標ベクトル $(x,z)$ について $9x^2+4z^2>0$ なので正定値である。行列式は36、平方根は6である。[面積・形状分解](#def-aqg10-area-shape)により $\rho=\sqrt6$、$h=q/6=\operatorname{diag}(3/2,2/3)$。行列式は $(3/2)(2/3)=1=b^2$、面積密度は $\rho^2=6$ である。
<!-- solution-end -->

<a id="ex-aqg10-a02"></a>

### 演習 AQG10-A2：膨張とせん断

- Level: A
- 狙い: 跡と跡零成分を計算する

$b=1$、$q(u)=\operatorname{diag}(u^4,1)$（$u>0$）という切断面データ（$u$ はアフィン媒介）から、$\rho,h,\theta,\sigma$ と $\sigma_{AB}\sigma^{AB}$ を求めよ。

<!-- solution-start -->
#### 詳細解答

[面積・形状分解](#def-aqg10-area-shape)により $\sqrt{\det q}=u^2$ だから $\rho=u$、$h=\operatorname{diag}(u^2,u^{-2})$。[面積半径密度の発展式](#prop-aqg10-radius-equation)の運動学的部分より $\theta=2/u$、$h'=\operatorname{diag}(2u,-2u^{-3})$ なので

$$
\sigma=\operatorname{diag}(u^3,-u^{-1}).
$$

逆計量は $\operatorname{diag}(u^{-4},1)$ だから跡は $u^{-1}-u^{-1}=0$。[発展式のせん断二乗](#prop-aqg10-radius-equation)と同じ縮約を計算すると

$$
\sigma_{AB}\sigma^{AB}=(u^{-4})^2u^6+1^2u^{-2}=2/u^2.
$$

この切断面データは真空を仮定していない。
<!-- solution-end -->

<a id="ex-aqg10-a03"></a>

### 演習 AQG10-A3：時計の規格化

- Level: A
- 狙い: アフィン変換に対する不変性

$u_0=1,u_1=5,p_0=2$ とする。$U$ と $\tilde u=4u-3$ での読みを求めよ。

<!-- solution-start -->
#### 詳細解答

[重力時計の定義](#def-aqg10-clock)に従うと $U=2(5-1)=8$。新しい始点と終点は1,17、勾配は $\tilde p_0=p_0/4=1/2$。積は $(1/2)(17-1)=8$ となる。
<!-- solution-end -->

<a id="ex-aqg10-a04"></a>

### 演習 AQG10-A4：真空の無せん断解

- Level: A
- 狙い: 初期値から到達時刻を求める

真空で形状一定、$\rho(0)=2,\rho'(0)=3$ とする。$\rho=8$ に達する $u$ と時計 $U$ を求めよ。

<!-- solution-start -->
#### 詳細解答

[面積半径密度の発展式](#prop-aqg10-radius-equation)で $D_u=0,\operatorname{Ric}(k,k)=0$ だから $\rho''=0$。初期値を積分定数に入れ $\rho=2+3u$。$2+3u=8$ の解は $u=2$、この区間で $\rho>0,\rho'=3>0$。

従って[重力時計](#def-aqg10-clock)は $3\cdot2=6$。初期と終点の比 $\epsilon=1/4$ に対し $(1-\epsilon)8=6$ とも一致する。
<!-- solution-end -->

<a id="ex-aqg10-b01"></a>

### 演習 AQG10-B1：形の変化を検出する

- Level: B
- 狙い: 行列式一定でもせん断があることを示す

$b=1$、$h(v)=\begin{pmatrix}1&v\\v&1+v^2\end{pmatrix}$、$1/2\le v\le1$ とする。正定値・行列式を確認し、$D_v$ と $\Xi(v)$ を求めよ。

<!-- solution-start -->
#### 詳細解答

任意の非零 $(x,z)$ に対し二次形式は $(x+vz)^2+z^2>0$、行列式は $1+v^2-v^2=1$。逆行列と微分は

$$
h^{-1}=\begin{pmatrix}1+v^2&-v\\-v&1\end{pmatrix},
\quad
\partial_v h=\begin{pmatrix}0&1\\1&2v\end{pmatrix}.
$$

積は $H=h^{-1}\partial_v h=\begin{pmatrix}-v&1-v^2\\1&v\end{pmatrix}$。

成分の縮約 $D_v$ は $\operatorname{tr}(H^2)$ に等しい。実際 $H^A{}_B=h^{AC}\partial_v h_{CB}$ として $\operatorname{tr}(H^2)=H^A{}_BH^B{}_A$ を展開すると

$$
H^A{}_BH^B{}_A=h^{AC}h^{BD}(\partial_v h_{CB})(\partial_v h_{DA}).
$$

和の添字 $B,D$ を交換すると $h^{AC}h^{DB}(\partial_v h_{CD})(\partial_v h_{BA})$ になる。$h$ の逆行列と $\partial_v h$ の対称性を使えば、[時計積分表示で定めた二乗](#thm-aqg10-clock-integral) $D_v$ の式になる。

直接積を取ると対角は $v^2+(1-v^2)=1$ と $(1-v^2)+v^2=1$、非対角は0。従って $D_v=2$。[時計積分表示](#thm-aqg10-clock-integral)の $\Xi$ に代入すると

$$
\Xi(v)=\frac14\int_{1/2}^v s\,ds
=\frac{v^2-1/4}{8}.
$$

終点では $\Xi(1)=3/32>0$ であり、行列式が一定でも形の変化により時計が遅れる。
<!-- solution-end -->

<a id="ex-aqg10-b02"></a>

### 演習 AQG10-B2：面積座標の転回

- Level: B
- 狙い: 面積座標の適用条件を確認する

真空の光的制約で $D_u=8$、$\rho(0)=1,\rho'(0)=1$ とする。$\rho$ を求め、最初の転回点とその面積密度、最初の正の零点を求めよ。

<!-- solution-start -->
#### 詳細解答

[面積半径密度の発展式](#prop-aqg10-radius-equation)より $\rho''=-\rho$。$\rho=A\cos u+B\sin u$ と書けば初期値から $A=B=1$、従って $\rho=\cos u+\sin u=\sqrt2\cos(u-\pi/4)$。

$\rho'=-\sin u+\cos u$ が最初に零となるのは $u=\pi/4$ で、$\rho=\sqrt2>0$、基準面積当たりの面積密度は2。

最初の正の零点は $u-\pi/4=\pi/2$、すなわち $3\pi/4$ である。正の面積を保つ区間でも $\pi/4$ で $v=\rho/R$ の正則な座標表示が失われる。零点は制約解を形式的に延長して得た値であり、その点では切断面の非退化性が失われる。
<!-- solution-end -->

<a id="ex-aqg10-b03"></a>

### 演習 AQG10-B3：集束の上限

- Level: B
- 狙い: 曲率条件と集束評価の関係を確かめる

アフィン媒介の光的法線合同がEinstein方程式と零エネルギー条件を満たし、$\theta(0)=-4$ とする。滑らかな非焦点表示が続くアフィン長の上限を求めよ。条件が初期点だけ成立する場合にも同じ結論を言えるか。

<!-- solution-start -->
#### 詳細解答

[Einstein方程式とRicci集束条件](../../GR/GR35/index.md#prop-gr35-ricci-convergence)より $\operatorname{Ric}(k,k)\ge0$。法線合同なので回転零、せん断二乗は非負。[光的Raychaudhuri方程式](../../GR/GR34/index.md#thm-gr34-null-raychaudhuri)から $\theta'\le-\theta^2/2$ である。

初期値が負で減少するから滑らかな間は $\theta<0$。$(1/\theta)'=-\theta'/\theta^2\ge1/2$ より

$$
1/\theta(u)\ge -1/4+u/2.
$$

$u=1/2$ では右辺が零となり左辺の負性と矛盾する。従って上限は $1/2$。[GR35の集束評価](../../GR/GR35/index.md#prop-gr35-energy-focusing)の $2/|\theta(0)|$ と一致する。途中でRicci条件が破れれば微分不等式を区間全体にわたり積分できないため、初期点だけの条件からはこの結論は出ない。
<!-- solution-end -->

<a id="ex-aqg10-b04"></a>

### 演習 AQG10-B4：逆行列の微分との違い

- Level: B
- 狙い: せん断二乗の符号を検算する

$h(v)=\operatorname{diag}(e^{2v},e^{-2v})$ とする。$D_v$ と $\sum_{AB}(\partial_v h^{AB})(\partial_v h_{AB})$ を計算し比較せよ。

<!-- solution-start -->
#### 詳細解答

$h^{-1}=\operatorname{diag}(e^{-2v},e^{2v})$、$\partial_v h=\operatorname{diag}(2e^{2v},-2e^{-2v})$ だから $h^{-1}\partial_v h=\operatorname{diag}(2,-2)$。従って $D_v=2^2+(-2)^2=8$。

逆行列を直接微分すると $\partial_v h^{-1}=\operatorname{diag}(-2e^{-2v},2e^{2v})$ なので、成分積の和は $-4-4=-8$ である。

単位行列 $I$ に対して $hh^{-1}=I$ を積の微分則で微分すると

$$
(\partial_v h)h^{-1}+h(\partial_v h^{-1})=0.
$$

左から $h^{-1}$ を掛けると $\partial_v(h^{-1})=-h^{-1}(\partial_v h)h^{-1}$ となり、符号が逆になる理由も分かる。[時計積分表示](#thm-aqg10-clock-integral)では正の $D_v$ を使う。
<!-- solution-end -->

<a id="ex-aqg10-c01"></a>

### 演習 AQG10-C1：時計と切断面面積の統合

- Level: C
- 狙い: せん断による遅延と面積上限を結び付ける

局所的な真空の光的制約で、$b=1$、$h(v)=\operatorname{diag}(v^2,v^{-2})$、$\epsilon=1/3$、$R=9$、$p_0=2$ とする。$D_v,\Xi(v),p(v),u_1-u_0,U$ を求め、無せん断の場合と比べよ。別途、全切断面に対する平均時計に $\bar U\le12$ という条件を課すとき、同じ $\epsilon$ で許される面積の上限を求めよ。

<!-- solution-start -->
#### 詳細解答

$v\in[1/3,1]$ で $h$ は正定値、行列式1。$h^{-1}\partial_v h=\operatorname{diag}(2/v,-2/v)$ なので $D_v=8/v^2$。[真空での時計積分表示](#thm-aqg10-clock-integral)の式から

$$
\Xi(v)=\int_{1/3}^v \frac{ds}{s}=\log(3v),
\qquad p(v)=2/(3v)>0.
$$

従って面積座標の増加条件が保たれる。$du/dv=R/p=(27/2)v$ より

$$
u_1-u_0=\int_{1/3}^1\frac{27}{2}v\,dv
=\frac{27}{4}(1-1/9)=6,\qquad U=2\cdot6=12.
$$

無せん断の場合は $p(v)=2$ のままなので $u_1-u_0=(9/2)(1-1/3)=3$、$U=6$ となり、形の変化により読みは2倍である。

全切断面については局所模型が大域的に実現するとは仮定せず、独立に[平均時計と面積の下界](#prop-aqg10-average-bound)を適用する。正規化 $\int\epsilon_0=4\pi$ と全光線の増加条件のもとで

$$
\frac23\sqrt{\mathcal A/(4\pi)}\le12
\quad\Longrightarrow\quad
\mathcal A\le4\pi\cdot18^2=1296\pi.
$$

等号には全光線でせん断零かつ $R$ 一定が必要である。局所模型の非零せん断が全切断面にあるならこの上限の等号は達成できない。
<!-- solution-end -->

## 7. 次講への接続

この講義では、一つの光的超曲面で計量を面積と形に分け、真空のRaychaudhuri方程式から時計の積分表示を得ました。次講では二つの光的超曲面が交わる切断面を基準に、どのデータを独立に指定し、どの量を制約から求めるかを考えます。

研究読解の対応箇所：Chandrasekaran, [An algebraic quantization of gravity from the null cone, v1, §3.2](https://arxiv.org/html/2611.34924v1) の式 (3.17c–d), (3.25), (3.26)–(3.28)。本講の $k,h,\rho,U$ は同論文の $\ell,\bar q,\varrho,u_*$ に対応します。
