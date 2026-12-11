# AQG3 有限時空領域・因果ダイヤモンド

<!-- definition-example-audit: strict -->

前講では[関係的計量の同時変換不変性](../AQG2/index.md#prop-aqg2-relational-metric-invariance)を学びました。今度は二つの事象を指定し、その間で光や物質が情報を伝えられる領域を選びます。座標の箱と異なり、その境界は計量によって決まります。重力を有限領域で扱う際には、この境界の形、二枚の境界の交わり、そして光線が集まるところで何が壊れるかを知る必要があります。

本講では符号 $(-,+,+,+)$、光速 $c=1$ を用います。まず4次元Minkowski時空で全てを計算し、最後に曲がった時空と空間の周期性による限界を確認します。

<a id="ref-aqg3-causal-covariance"></a>

## 1. 二つの事象から領域を選ぶ

[Lorentz計量](../../../幾何系/LORG/LORG2/index.md#def-lorg2-lorentz-metric)と[時間向き](../../../幾何系/LORG/LORG2/index.md#def-lorg2-time-orientation)を備えた時空 $(M,g)$ で、[時間的未来・過去と因果的未来・過去](../../../幾何系/LORG/LORG6/index.md#def-lorg6-chronological-causal-future)を使います。$J^+(p)$ は事象 $p$ 自身と、そこから[未来向きの因果曲線](../../../幾何系/LORG/LORG3/index.md#def-lorg3-causal-curve)（接ベクトルが未来向きで計量二乗が非正の曲線）で到達できる点の集合です。$J^-(q)$ は逆向きの集合です。時間的曲線で結ぶ場合には $I^\pm$ を用います。

[LORG16の因果ダイヤモンド](../../../幾何系/LORG/LORG16/index.md#def-lorg16-diamond)は

$$
K_g(p,q)=J_g^+(p)\cap J_g^-(q)
$$

です。つまり $p$ から出た信号が中継点を経て $q$ に届くための全ての中継点を集めます。開領域 $I^+(p)\cap I^-(q)$ と閉じた模型の $K_g(p,q)$ は、境界を含むかという点で区別します。一般の時空では $J^\pm$ が閉じていると無条件に仮定しません。[大域双曲的時空](../../../幾何系/LORG/LORG16/index.md#def-lorg16-global-hyperbolicity)では定義によりダイヤモンドがコンパクトです。

座標で領域を固定する場合と比較しましょう。微分同相 $\psi:M\to M$ を取り、時間向きも引き戻した計量と端点を

$$
g'=\psi^*g,\qquad p'=\psi^{-1}(p),\qquad q'=\psi^{-1}(q)
$$

とします。

曲線 $\gamma(s)$ の速度を $\dot\gamma=d\gamma/ds$、$d\psi$ を写像 $\psi$ の接ベクトルへの微分と書きます。[関係的計量の同時変換不変性](../AQG2/index.md#prop-aqg2-relational-metric-invariance)で用いた計量の変換式を、二つの引数に同じ曲線速度を入れて適用すると、各点で

$$
g'(\dot\gamma,\dot\gamma)
=g(d\psi\,\dot\gamma,d\psi\,\dot\gamma)
$$

が成立します。右辺のベクトルは連鎖律により合成曲線の速度

$$
\frac{d}{ds}(\psi\circ\gamma)(s)
=d\psi_{\gamma(s)}\frac{d\gamma}{ds}(s)
$$

です。時間向きも対応させたので未来因果曲線は未来因果曲線に移り、逆写像でも同じことが成り立ちます。従って

$$
J_{g'}^+(p')=\psi^{-1}(J_g^+(p)),
$$

$$
J_{g'}^-(q')=\psi^{-1}(J_g^-(q)).
$$

交わりを取れば $K_{g'}(p',q')=\psi^{-1}(K_g(p,q))$ です。端点を参照場の値で選ぶなら、[前講の逆写像の変換則](../AQG2/index.md#prop-aqg2-relational-scalar-invariance)がこの端点の移動を実現します。境界条件を保つ変換だけが同じ物理問題の許容変換になる点は前講と同じです。

## 2. 平坦時空で境界と切断面を計算する

時空を $\mathbb R^{1,3}$、計量を $\eta=-dt^2+dx^2+dy^2+dz^2$ とし、$t$ が増える向きを未来とします。ここで $dt^2$ などは対称双線形形式 $dt\otimes dt$ の略記です。空間点を $\mathbf x=(x,y,z)$、そのEuclidノルムを $r=|\mathbf x|$ と書きます。端点は $p=(-T,\mathbf0)$、$q=(T,\mathbf0)$、$T>0$ とします。

二つの光円錐を時間一定面で切ると、許される空間点は球になります。滑らかな超曲面とは局所的に $dF\ne0$ を満たす一つの方程式 $F=0$ で表される余次元1の部分多様体です。その接空間は $dF(v)=0$ を満たすベクトル $v$ からなります。

計量で $dF$ に対応する法線 $n$ を $\eta(n,v)=dF(v)$ で定めます。[光的ベクトル](../../../幾何系/LORG/LORG1/index.md#def-lorg1-causal-type)である非零の法線を持つ超曲面を光的超曲面と呼びます。このとき $n$ 自身も接空間に属するため、接空間に制限した計量は退化します。次の結果で半径と境界を求めます。

<a id="prop-aqg3-flat-diamond"></a>

<!-- formal-statement-start -->
> **命題（静止端点を持つ平坦ダイヤモンドの切断）**
> 4次元Minkowski時空 $(\mathbb R^{1,3},\eta)$（符号 $(-,+,+,+)$、$t$ 増加が未来）で $T>0$ とする。端点を $(-T,\mathbf0),(T,\mathbf0)$ とし、$|\mathbf x|$ を空間のEuclidノルムとする。因果ダイヤモンドは

$$
K=\{(t,\mathbf x): |t|+|\mathbf x|\le T\}.
$$

> 時刻 $s\in[-T,T]$ の切断は半径 $T-|s|$ の閉球である。境界は $|t|+|\mathbf x|=T$ であり、先端と $t=0$ の交差面を除いて滑らかな光的超曲面である。
<!-- formal-statement-end -->

### 証明の見取り図

到達条件を二つの距離不等式にして交わりを取ります。滑らかな部分では境界を表す関数の微分の計量二乗を調べます。

<!-- proof-start -->
### 証明

[LORG6のMinkowski因果錐公式](../../../幾何系/LORG/LORG6/index.md#thm-lorg6-minkowski-futures)を両端点に適用します。$(t,\mathbf x)\in J^+(p)$ は $t+T\ge r$、$(t,\mathbf x)\in J^-(q)$ は $T-t\ge r$ と同値です。従って

$$
r\le\min(T+t,T-t)=T-|t|.
$$

$r\ge0$ なので $-T\le t\le T$ です。これが集合と切断の公式を与えます。時刻と空間座標が有界で、不等式は閉条件なので、この集合はコンパクトです。

連続関数 $|t|+r$ の値が $T$ より小さい点は内部、大きい点は外部です。等号の点では原点を中心とする座標の倍率を $1-\epsilon$、$1+\epsilon$ に変えると、それぞれ内部と外部の点が任意に近く得られます（$0<\epsilon<1$）。従って等号集合が境界です。

下側 $-T<t<0$ では $r=t+T>0$、上側 $0<t<T$ では $r=T-t>0$ です。それぞれを $F_-=t+T-r=0$、$F_+=T-t-r=0$ と書けます。$r>0$ で $r^2=x^2+y^2+z^2$ を微分すると

$$
2r\,dr=2x\,dx+2y\,dy+2z\,dz.
$$

従って $dr=(x\,dx+y\,dy+z\,dz)/r$ です。両方とも時間成分が $\pm1$ の非零の微分を持つので滑らかな超曲面です。

計量によって微分形式 $dF$ を法線ベクトル $n$ に直すとは、任意のベクトル $v$ に対して $\eta(n,v)=dF(v)$ と置くことです。標準座標で $\eta(n,v)=-n^tv^t+n^xv^x+n^yv^y+n^zv^z$ です。$dF_-=dt-dr$、$dF_+=-dt-dr$ の係数と比較すれば

$$
n_-=(-1,-\mathbf x/r),\qquad
n_+=(1,-\mathbf x/r).
$$

法線の二乗は両側とも

$$
\eta(n,n)=-1+\frac{x^2+y^2+z^2}{r^2}=0.
$$

非零の法線 $n$ 自身も $dF(n)=0$ により接空間に属し、全ての接ベクトルに直交します。この意味で境界は光的です。先端では $r=0$ で $dr$ が定義できず、交差面では下側・上側の法線が異なるので、この滑らかな超曲面としての議論から除外します。
<!-- proof-end -->

## 3. 光円錐の切断面と面積

境界の二枚が交わるところは $t=0,r=T$ の球面です。下側境界を $\mathbf n\in S^2$（長さ1の空間ベクトル）と半径 $\lambda\in(0,T]$ で

$$
\gamma_{\mathbf n}(\lambda)=(-T+\lambda,\lambda\mathbf n)
$$

と表示します。$\lambda$ で微分すると接ベクトルは $(1,\mathbf n)$ で二乗は $-1+1=0$ です。[Lorentz測地線方程式](../../../幾何系/LORG/LORG4/index.md#prop-lorg4-geodesic-causal-type)では標準Minkowski座標の接続係数は全て零なので、各座標の二階微分が零であれば測地線です。この曲線の成分は $\lambda$ の一次式なので光的測地線です。上側は $q$ から過去向きに $(T-\lambda,\lambda\mathbf n)$ と表します。

先端を含むと全ての方向が一点に集まり、球面座標を境界上の座標として使えません。そこで $0<a<T$ を選び、両先端の近くを除きます。光的境界だけでなく、切り落とした箇所の空間的な球面も指定します。

<a id="def-aqg3-truncated-diamond"></a>

<!-- formal-statement-start -->
> **定義（先端を切断した平坦ダイヤモンド）**
> 4次元Minkowski時空の $K=K_\eta((-T,\mathbf0),(T,\mathbf0))$ について $T>0$、$0<a<T$ とする。先端を切断した領域を

$$
K_a=K\cap\{(t,\mathbf x):-T+a\le t\le T-a\}
$$

> とする。下側と上側の光的境界を時刻 $-T+a$ と $T-a$ で切った球面を先端側切断面とし、時刻零で二枚の光的境界が交わる球面を交差面とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg3-truncated-diamond -->
### 例：半径3のダイヤモンドを半径1で切る

$T=3,a=1$ とします。$0<1<3$ なので切断の条件を満たします。[平坦ダイヤモンドの切断](#prop-aqg3-flat-diamond)により、切断後の領域は

$$
-2\le t\le2,\qquad r\le3-|t|
$$

です。時刻 $\pm2$ の球面半径は1、時刻零の交差面の半径は3です。

**定義の確認**：時刻 $\pm2$ における領域の境界は球面だけではなく半径1の閉球全体を含み、球面はそれと光的境界の接合箇所です。二枚の光的境界はいずれも $r\ge1$ にあるので先端の座標退化を除けています。
<!-- definition-example-end -->

球面の面積は座標の面積ではなく、時空計量を球面の接ベクトルに制限した誘導計量から計算します。

境界のパラメータ表示を $X$、その微分を $dX$ とすると、パラメータ側の誘導計量は

$$
h(u,v)=\eta(dX(u),dX(v))
$$

です。これは[前講の計量の引き戻し](../AQG2/index.md#prop-aqg2-relational-metric-invariance)と同じ式ですが、ここでは全時空への微分同相ではないので非退化とは限りません。

双線形形式の核とは全ての相手ベクトルとの内積が零となるベクトルの集合です（[非退化性の定義](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form)ではこの集合が零ベクトルだけになることを要求します）。

$\mathbf n=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$ と置きます。$\theta$ は $0<\theta<\pi$、$\phi$ は $0<\phi<2\pi$ の範囲で計算し、極と経度の継ぎ目は別の座標で補います。

$\partial_\lambda$ は角度を固定して半径を動かす座標接ベクトル、$\partial_\theta$ と $\partial_\phi$ は他の二変数を固定して各角度を動かす座標接ベクトルです。

<a id="prop-aqg3-cut-area"></a>

<!-- formal-statement-start -->
> **命題（平坦ダイヤモンドの球面切断の面積）**
> 4次元Minkowski時空（符号 $(-,+,+,+)$）の端点 $(-T,\mathbf0),(T,\mathbf0)$、$T>0$ の因果ダイヤモンドで、下側または上側の先端からの半径を $\lambda\in(0,T]$ とする。時刻一定の球面切断の誘導計量と面積は

$$
h=\lambda^2(d\theta^2+\sin^2\theta\,d\phi^2),
\qquad A(\lambda)=4\pi\lambda^2.
$$

> 各光的境界の滑らかな部分で $\lambda$ を固定せず三つの座標 $(\lambda,\theta,\phi)$ を使うと、誘導計量は同じ角度部分を持ち、$\partial_\lambda$ がその核を張る。$\lambda=T$ では各側の光円錐を別々に延長した計量としてこの式を読む。
<!-- formal-statement-end -->

### 証明の見取り図

光的方向に沿う微分は零の二乗を持ち、角度方向に沿う微分はそれに直交します。角度方向だけの二次元行列の行列式を求めます。

<!-- proof-start -->
### 証明

下側の表示 $(-T+\lambda,\lambda\mathbf n)$ に対して、三つの微分ベクトルは

$$
v_\lambda=(1,\mathbf n),\quad
v_\theta=(0,\lambda\partial_\theta\mathbf n),
$$

$$
v_\phi=(0,\lambda\partial_\phi\mathbf n).
$$

方向ベクトルを角度で偏微分すると

$$
\partial_\theta\mathbf n=(\cos\theta\cos\phi,\cos\theta\sin\phi,-\sin\theta),
$$

$$
\partial_\phi\mathbf n=(-\sin\theta\sin\phi,\sin\theta\cos\phi,0).
$$

前者の二乗は $\cos^2\theta+\sin^2\theta=1$、後者は $\sin^2\theta$ です。内積は

$$
\partial_\theta\mathbf n\cdot\partial_\phi\mathbf n
=-\cos\theta\sin\theta\cos\phi\sin\phi
+\cos\theta\sin\theta\sin\phi\cos\phi=0.
$$

また $\mathbf n\cdot\mathbf n=1$ の角度微分から $\mathbf n\cdot\partial_\theta\mathbf n=\mathbf n\cdot\partial_\phi\mathbf n=0$ です。従って $v_\lambda$ の自己二乗も角度方向との内積も零です。座標基底を $e_i=\partial_i$（$i=\lambda,\theta,\phi$）、$v_i=dX(e_i)$ とします。任意の接ベクトルを $u=\sum_i u^i e_i$、$w=\sum_j w^j e_j$ と展開すると、双線形性から

$$
h(u,w)=\sum_{i,j}u^i w^j\eta(v_i,v_j).
$$

よって誘導計量の成分 $h_{ij}=\eta(v_i,v_j)$ を並べた行列 $H$ は

$$
\begin{pmatrix}
0&0&0\\
0&\lambda^2&0\\
0&0&\lambda^2\sin^2\theta
\end{pmatrix}.
$$

上側では $v_\lambda=(-1,\mathbf n)$ に替わりますが、内積行列は同じです。角度の座標が有効な範囲では二つの正の対角成分を持ちます。任意の $w$ に対して $h(u,w)=0$ であることは、各基底ベクトル $w=e_j$ に対して零であることと同値です。行列で書くと

$$
H\begin{pmatrix}u^\lambda\\u^\theta\\u^\phi\end{pmatrix}=0
\quad\Longleftrightarrow\quad u^\theta=u^\phi=0.
$$

従って核は $\partial_\lambda$ の一次元です。球面上では $\lambda$ を固定するため、残る二次元行列は正定値です。

球面上で正定値となった二次元計量に[GEO12のRiemann体積形式の座標表示](../../../幾何系/GEO/GEO12/index.md#prop-geo12-volume-coordinate)を適用します。面積密度は二次元計量行列の行列式の平方根 $\sqrt{\lambda^4\sin^2\theta}=\lambda^2\sin\theta$ です。従って

$$
A(\lambda)=\int_0^{2\pi}\int_0^\pi
\lambda^2\sin\theta\,d\theta\,d\phi
$$

$$
=2\pi\lambda^2[-\cos\theta]_0^\pi
=4\pi\lambda^2.
$$

極と経度の継ぎ目は滑らかな球面の面積零の部分なので積分値は変わりません。先端側切断面では $4\pi a^2$、交差面では $4\pi T^2$ になります。
<!-- proof-end -->

半径を増やすと面積は二乗で増えます。逆に未来向きに上側の先端へ向かう場合は $\lambda=T-t$ が減るので、面積を $t$ の関数として合成し、連鎖律を用いると

$$
\frac{d}{dt}A(T-t)
=\frac{dA}{d\lambda}\frac{d\lambda}{dt}
=8\pi\lambda\cdot(-1).
$$

下側では $\lambda=T+t$ なので時間微分は $+8\pi\lambda$ です。境界の光線が将来どちらへ向くかで符号が違う点を、後の膨張の計算で再利用します。

## 4. どこまで光線で境界を座標化できるか

一般の時空では、ある事象から出る光的測地線を初期方向とパラメータで表す方法が、ずっと一対一かつ滑らかに働くとは限りません。[測地線に沿う共役点](../../../幾何系/LORG/LORG18/index.md#def-lorg18-conjugate)は指数写像（初速度から測地線の終点を求める写像）の微分が非単射になる点でした。

例えば単位球面と直線の積空間を持つ時空 $\mathbb R_t\times S^2\times\mathbb R_z$、計量 $-dt^2+h_{S^2}+dz^2$ を考えます。ここで $h_{S^2}$ は単位球面の通常の計量です。北極から出る球面の単位速さの大円は

$$
u_\alpha(s)=(\sin s\cos\alpha,\sin s\sin\alpha,\cos s).
$$

ここでプライムは $\alpha$ を固定した $s$ による常微分です。

$$
u_\alpha'(s)=(\cos s\cos\alpha,\cos s\sin\alpha,-\sin s),
\qquad u_\alpha''(s)=-u_\alpha(s).
$$

$|u_\alpha|=|u_\alpha'|=1$ で、球面の法線方向は $u_\alpha$ です。[超曲面の Gauss 公式と Christoffel 係数](../../../幾何系/GEO/GEO11/index.md#prop-geo11-gauss-formula)によれば球面の共変加速度は周囲の加速度の接成分なので零となり、[測地線の定義](../../../幾何系/GEO/GEO14/index.md#def-geo14-geodesic)を満たします。積計量では各成分の測地線方程式が分離します。[Lorentz計量のLevi-Civita接続](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)の座標公式で、計量の混合成分が零で各ブロックが他の因子の座標に依存しないため、混合した接続係数が全て零になるからです。時間と $z$ の座標も一次式です。よって $(s,u_\alpha(s),0)$ は光的測地線です。速度二乗も $-1+|u_\alpha'|^2=0$ となります。

$s=\pi$ では全ての $\alpha$ が南極に達します。方向の変化による微分は

$$
\partial_\alpha u_\alpha(s)
=(-\sin s\sin\alpha,\sin s\cos\alpha,0)
$$

で、$s=\pi$ で零です。一方、北極での初速度の方向微分は $(-\sin\alpha,\cos\alpha,0)$ で非零です。$p$ を北極・時刻零・$z=0$ の事象、$v_\alpha=(1,u_\alpha'(0),0)$ と置きます。$s$ はアフィンパラメータであって光的曲線の固有時ではありません。指数写像の入力を $\pi v_\alpha$ とすると、連鎖律により

$$
(d\exp_p)_{\pi v_\alpha}\bigl(\pi\partial_\alpha v_\alpha\bigr)
=\partial_\alpha\bigl(\pi,u_\alpha(\pi),0\bigr)=0.
$$

入力の方向微分 $\pi\partial_\alpha v_\alpha$ は非零なので、[共役点の定義](../../../幾何系/LORG/LORG18/index.md#def-lorg18-conjugate)を満たし、方向を境界座標にする方法が破綻します。

さらに $\pi<s<2\pi$ なら北極から $u_\alpha(s)$ まで逆方向に長さ $2\pi-s$ の大円弧を通れます。時刻を $0$ から $s$ まで増やす間にその弧を一定速さ $(2\pi-s)/s<1$ で進めば、速度二乗は負です。従ってこの光線上の事象はもはや時間的未来の境界ではありません。[時間的未来の境界の光的生成子](../../../幾何系/LORG/LORG12/index.md#thm-lorg12-null-generators)が存在することと、選んだ光線が任意の長さまで境界に残ることは異なります。

共役点がなくても、別方向の光線と出会うことで一意性が失われます。例えば $\mathbb R_t\times S^1_\theta\times\mathbb R^2$ に次の計量を入れ、円周を $2\pi$ とします。

$$
-dt^2+d\theta^2+dy^2+dz^2
$$

$[\theta]$ は $2\pi$ の整数倍だけ異なる実数を同一視した円周上の点です。$(s,[s],0,0)$ と $(s,[-s],0,0)$ は初速度が異なる光線ですが $s=\pi$ で一致します。[LORG18の平坦円筒の例](../../../幾何系/LORG/LORG18/index.md#def-lorg18-conjugate)と同じく、出発点 $(0,[0],0,0)$ からの指数写像は

$$
(v^t,v^\theta,v^y,v^z)\longmapsto
(v^t,[v^\theta],v^y,v^z).
$$

円周の局所座標を選べば微分は恒等で核が零なので共役点はありません。

$\pi<s<2\pi$ では反対回りの弧の方が短く、上の球面と同じ速度比較によって元の光線の終点は時間的未来に入ります。

有限の光的境界を滑らかな二枚として扱うには、先端を切断するだけでなく、このような微分の退化や大域的な重複を避けた範囲を指定する必要があります。これは後の特性初期値問題を局所的に設定する理由です。

## 5. 演習

<a id="ex-aqg3-a01"></a>

### 演習 AQG3-A1：到達条件

$T=4$ の平坦ダイヤモンドで $(t,x,y,z)=(1,2,2,0)$ と $(3,2,0,0)$ が領域に属するか判定せよ。前者は内部か境界か。

- Level: A

<!-- solution-start -->
#### 詳細解答

[平坦ダイヤモンドの切断](#prop-aqg3-flat-diamond)により $|t|+r\le4$ が必要十分です。前者は $r=\sqrt{2^2+2^2}=\sqrt8$、$1+\sqrt8<4$ なので内部です。後者は $r=2$、$3+2=5>4$ なので領域外です。
<!-- solution-end -->

<a id="ex-aqg3-a02"></a>

### 演習 AQG3-A2：切断面の指定

$T=5,a=2$ の先端切断領域の時刻範囲、先端側切断面の半径と交差面の半径を求めよ。

- Level: A

<!-- solution-start -->
#### 詳細解答

$0<2<5$ なので[先端を切断した平坦ダイヤモンド](#def-aqg3-truncated-diamond)の条件を満たします。時刻は $-5+2=-3$ から $5-2=3$ です。[平坦ダイヤモンドの切断](#prop-aqg3-flat-diamond)により各時刻の境界半径は $5-|t|$ なので $t=\pm3$ で2、$t=0$ で5です。
<!-- solution-end -->

<a id="ex-aqg3-a03"></a>

### 演習 AQG3-A3：光的法線

下側境界 $t+T-r=0$ の点 $\mathbf x=(R,0,0)$、$t=R-T$、$0<R<T$ で法線ベクトルと二乗を求めよ。

- Level: A

<!-- solution-start -->
#### 詳細解答

[光的境界の法線の計算](#prop-aqg3-flat-diamond)で $r=R>0$、$x=R,y=z=0$ を代入すると $dr=dx$ です。従って $dF=dt-dx$ となります。

時間成分の符号だけを変えて法線 $n=(-1,-1,0,0)$ を得ます。任意の $v$ に対して

$$
\eta(n,v)=v^t-v^x=dF(v),\qquad
\eta(n,n)=-1+1=0.
$$

$n$ は非零で $dF(n)=-1-(-1)=0$ なので接ベクトルでもあります。
<!-- solution-end -->

<a id="ex-aqg3-a04"></a>

### 演習 AQG3-A4：面積比

$T=6,a=2$ とする。先端側の球面面積と交差面面積およびその比を求めよ。

- Level: A

<!-- solution-start -->
#### 詳細解答

[球面切断の面積](#prop-aqg3-cut-area)に半径 $a=2,T=6$ を代入すると $A(a)=16\pi$、$A(T)=144\pi$ です。先端側と交差面の面積比は $16/144=1/9$ です。半径比 $1/3$ ではなくその二乗になります。
<!-- solution-end -->

<a id="ex-aqg3-b01"></a>

### 演習 AQG3-B1：有限領域の四次元体積

平坦ダイヤモンド $K$ と先端切断領域 $K_a$ の時空体積を求めよ。標準座標の体積密度は1、半径 $R$ の球の体積は $4\pi R^3/3$ としてよい。

- Level: B

<!-- solution-start -->
#### 詳細解答

[静止端点を持つ平坦ダイヤモンドの切断](#prop-aqg3-flat-diamond)を用います。時刻 $t$ の閉球半径は $T-|t|$ です。体積密度が1なので時刻ごとの空間体積を積分します。被積分関数は偶関数ですから

$$
V(K)=\frac{8\pi}{3}\int_0^T(T-t)^3dt
=\frac{8\pi}{3}\frac{T^4}{4}
=\frac{2\pi T^4}{3}.
$$

[先端を切断した平坦ダイヤモンド](#def-aqg3-truncated-diamond)では積分上端が $T-a$ です。$u=T-t$ と置くと $du/dt=-1$、積分端点は $t=0$ で $u=T$、$t=T-a$ で $u=a$ です。置換積分で向きを反転して

$$
V(K_a)=\frac{8\pi}{3}\int_a^T u^3du
=\frac{2\pi}{3}(T^4-a^4).
$$

除いた二つの先端部分の合計は $2\pi a^4/3$ であり、$a\to0$ で零になります。
<!-- solution-end -->

<a id="ex-aqg3-b02"></a>

### 演習 AQG3-B2：光的境界の核

下側境界で $\lambda=2,\theta=\pi/3,\phi=\pi$ とする。座標 $(\lambda,\theta,\phi)$ の誘導計量行列、核、球面切断の面積密度を求めよ（$T>2$）。

- Level: B

<!-- solution-start -->
#### 詳細解答

[球面切断の面積の命題](#prop-aqg3-cut-area)の証明にある内積行列に代入します。$\lambda^2=4$、$\sin^2(\pi/3)=3/4$ なので

$$
(h_{ij})=\operatorname{diag}(0,4,3).
$$

$(h_{ij})(v^\lambda,v^\theta,v^\phi)^\mathsf T=0$ なら $v^\theta=v^\phi=0$、$v^\lambda$ は任意です。従って核は $\partial_\lambda$ の張る直線です。球面では $\lambda$ 固定なので行列は $\operatorname{diag}(4,3)$、面積密度は $\sqrt{12}=2\sqrt3$ です。三次元行列の行列式0を面積密度として使ってはいけません。
<!-- solution-end -->

<a id="ex-aqg3-b03"></a>

### 演習 AQG3-B3：参照座標による領域の移動

$\psi(t,x,y,z)=(2t,x+1,y,z)$、$g'=\psi^*\eta$ とする。元の端点 $p=(-2,0,0,0),q=(2,0,0,0)$ を引き戻した端点と、$g'$ のダイヤモンドの不等式を求めよ。時刻零の切断半径とその面積を求めよ。

- Level: B

<!-- solution-start -->
#### 詳細解答

$\psi$ は逆写像 $(t/2,x-1,y,z)$ を持つので微分同相です。端点は

$$
p'=(-1,-1,0,0),\qquad q'=(1,-1,0,0)
$$

です。引き戻しでは $d(2t)=2dt$、$d(x+1)=dx$ なので計量は

$$
g'=-4dt^2+dx^2+dy^2+dz^2
$$

となり、$\partial_t$ を未来向きと取ります。[因果曲線の同時変換による対応](#ref-aqg3-causal-covariance)と[平坦ダイヤモンドの切断](#prop-aqg3-flat-diamond)より、領域は

$$
2|t|+\sqrt{(x+1)^2+y^2+z^2}\le2
$$

となります。$t=0$ では中心 $(-1,0,0)$、半径2の閉球です。空間計量は変わっていないため、[球面切断の面積](#prop-aqg3-cut-area)により境界球面の面積は $4\pi\cdot2^2=16\pi$ です。座標上の時刻範囲は半分ですが、時刻零の面積は同時変換で保存されています。
<!-- solution-end -->

<a id="ex-aqg3-c01"></a>

### 演習 AQG3-C1：共役点と大域的な重複

第4節の単位球面模型で、$s=\pi/2,\pi,3\pi/2$ における方向微分のEuclidノルムを求めよ。最後の事象が時間的未来にあることを別の曲線で示せ。また円周模型の $s=\pi$ での重複と共役点を区別せよ。

- Level: C

<!-- solution-start -->
#### 詳細解答

第4節の方向微分（$s$ を固定した $\alpha$ による偏微分）の二乗は

$$
|\partial_\alpha u_\alpha(s)|^2
=\sin^2s(\sin^2\alpha+\cos^2\alpha)=\sin^2s
$$

なので、順に $1,0,1$ です。$s=\pi$ の初速度方向の変化は非零なのに終点の変化は零ですから、[共役点の定義](../../../幾何系/LORG/LORG18/index.md#def-lorg18-conjugate)を満たします。

$s=3\pi/2$ では

$$
u_\alpha(3\pi/2)=(-\cos\alpha,-\sin\alpha,0)
=u_{\alpha+\pi}(\pi/2)
$$

です。時刻を $\tau\in[0,3\pi/2]$ として曲線 $(\tau,u_{\alpha+\pi}(\tau/3),0)$ を考えます。合成曲線の空間速度は連鎖律から $u_{\alpha+\pi}'(\tau/3)/3$ で、$|u_{\alpha+\pi}'|=1$ なので速さは $1/3$ です。時間成分は1でLorentz二乗は $-1+1/9=-8/9<0$ です。

未来時間的曲線で同じ事象に到達できます。方向微分のノルムが再び正になっても、元の光線は既に因果境界から外れています。

円周模型では $[\pi]=[-\pi]$ により二つの初速度 $(1,1,0,0)$、$(1,-1,0,0)$ からの光線が同じ事象に達します。[平坦円筒の指数写像](../../../幾何系/LORG/LORG18/index.md#def-lorg18-conjugate)は局所的には初速度を座標に加える写像で、その微分は恒等です。核は零なので共役点ではありません。局所座標の非退化性だけでは、大域的な一対一性を保証できないことが分かります。
<!-- solution-end -->

## 6. 次講への接続

有限領域の定め方と、光的境界に付随する球面計量を得ました。次講では時空計量を四つの一次形式で表す四脚場を導入し、局所Lorentz変換によって同じ計量がどのように表現されるかを学びます。
