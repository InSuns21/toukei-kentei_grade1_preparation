# AQG23 簡約Hamiltonianとdressed観測量

[AQG22の簡約2形式の行列反転](../AQG22/index.md#prop-aqg22-matrix-inverse)では、観測量を指定してその生成する変化を計算しました。今回は実際に時間発展を生成する関数を求めます。重力では内部の制約を解くとHamiltonianの境界項が残ります。しかも境界の位置や法線の規格化も動くので、固定した切断面の電荷だけでは時間発展を決められません。

もう一つの問題は、復元した計量をどこで読むかです。座標値が同じでも、異なる重力場における同じ物理的測定とは限りません。そこで境界から出発する光線の向きと時計の読みを測定の入力にします。

計量符号は $(-,+,+,+)$、結合定数は $\kappa_G=8\pi G_N>0$ とし、時空の外微分を $d$、時間を固定した場・簡約座標上の外微分を $\mathbb d$ とします。有限次元では[GEO7の外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)と同じ操作です。

## 1. 制約を解いた後に残る電荷

[四脚表示のスピン接続](../AQG5/index.md#def-aqg5-spin-connection)を時間成分と空間成分に分けます。$t$ は選んだ葉の時間ラベル、$\Sigma$ は向き付き三次元の葉です。[Plebański作用](../AQG8/index.md#def-aqg8-plebanski-action)で $B$ は独立に変分する2形式で、単純性制約を解く重力部門では四脚から構成されます。

ここでは原論文の規格化（作用の外に $1/(2\kappa_G)$ を出す）を用います。$B_t$ は葉上の1形式、$B_\Sigma$ は2形式、$\omega_t$ は0形式、$\omega_\Sigma$ は1形式です。

内部Lorentz添字は $0,1,2,3$ を走り、上下の反復は全添字について和を取ります。$\partial_t$ は葉の座標を固定した偏微分です。

$$
B=dt\wedge B_t+B_\Sigma,\qquad
\omega=\omega_t dt+\omega_\Sigma.
$$

$D_\Sigma$ は $\omega_\Sigma$ による共変外微分、$F_\Sigma$ はその曲率です。曲率の時間方向成分は $\partial_t\omega_\Sigma-D_\Sigma\omega_t$ なので、作用の $B\wedge F$ の時間成分には

$$
B_\Sigma\wedge\partial_t\omega_\Sigma
-B_\Sigma\wedge D_\Sigma\omega_t
+B_t\wedge F_\Sigma
$$

が現れます。第2項で積を微分します。縮約によって接続の交換子が打ち消されるので、

$$
d(B_{\Sigma\mu\nu}\omega_t^{\mu\nu})
=(D_\Sigma B_{\Sigma\mu\nu})\omega_t^{\mu\nu}
+B_{\Sigma\mu\nu}\wedge D_\Sigma\omega_t^{\mu\nu}.
$$

この全微分を積分した項を捨てないことが重要です。[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)により、向き付きコンパクトな葉では $\int_\Sigma d(B_{\Sigma\mu\nu}\omega_t^{\mu\nu})=\int_{\partial\Sigma}B_{\Sigma\mu\nu}\omega_t^{\mu\nu}$ です。作用の速度項を除いた残りは $-H_\Sigma$ なので、作用の境界項の負号がHamiltonianでは正号になります。原論文 v1 (3.47)–(3.48) では、作用の境界・角項を含む規約のもと、制約を課す前のHamiltonianを次の形に整理します。

$$
\begin{aligned}
H_\Sigma={}&-\frac1{2\kappa_G}\int_\Sigma
 B_{t\mu\nu}\wedge(F_\Sigma^{\mu\nu}
 -\Phi^{\mu\nu}{}_{\rho\sigma}B_\Sigma^{\rho\sigma})\\
&-\frac1{2\kappa_G}\int_\Sigma
 \omega_t^{\mu\nu}D_\Sigma B_{\Sigma\mu\nu}\\
&+\frac1{2\kappa_G}\int_{\partial\Sigma}
 B_{\Sigma\mu\nu}\omega_t^{\mu\nu}.
\end{aligned}
$$

$\Phi$ は原論文での単純性制約の乗数を宇宙定数の寄与と合わせた記号です。第1行と第2行はそれぞれ $B_t,\omega_t$ の変分が課す制約に比例します。制約を満たすデータでは両行が零なので、第3行だけが残ります。全ての変分に対して境界項が零という意味ではありません。

例えば葉の境界が内側と外側の閉切断面 $C_-,C_+$ からなり、同じ角座標の向きで両者を積分するなら、誘導された向きの差により積分は外側から内側を引いたものになります。固定Lorentz変換の電荷の符号についても[AQG18の表面電荷](../AQG18/index.md#prop-aqg18-fixed-lorentz-charge)と同じく境界の向きが必要です。

場に依存する時空の変位ベクトル $\xi$ について、v1 (3.50) は捩率零のもとで電荷2形式とそのHamiltonian変分を与えます。

$\epsilon_g$ は時空体積4形式、$\theta$ は[Palatiniのシンプレクティックポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)のように、作用密度の変分を方程式の項と全微分に分けたときの3形式です。ここでは原論文の境界作用と整合する代表を使います。

$a,b,c,d$ は時空添字、$\nabla$ は時空計量のLevi-Civita接続、$\nabla^c=g^{ce}\nabla_e$、

$i_\xi$ は形式の第一引数に $\xi$ を入れる[内部積](../../../幾何系/GEO/GEO7/index.md#def-geo7-interior-product)です。

$$
(Q_\xi)_{ab}=-\frac1{2\kappa_G}
 (\epsilon_g)_{abcd}\nabla^c\xi^d,
$$

$$
\mathbb d H_\xi=\int_{\partial\Sigma}
 (\mathbb dQ_\xi-Q_{\mathbb d\xi}-i_\xi\theta).
$$

第2項は $\xi$ 自体の変化を差し引く項です。

例えば $Q_\xi$ がパラメータ $\lambda$ に線形で $\lambda K$ と書けるなら $\mathbb dQ_\xi=K\mathbb d\lambda+\lambda\mathbb d K$、$Q_{\mathbb d\xi}=K\mathbb d\lambda$ なので差は $\lambda\mathbb dK$ です。

ただしこれだけでは電荷の積分可能性は決まりません。[表面電荷の積分可能性の障害](../AQG18/index.md#prop-aqg18-charge-obstruction)と同様、許容変分と流束を調べる必要があります。

## 2. 動く境界と時間発展

制約を解いたデータを $\iota_t(z)$ と書きます。$z=(q^i,p_i)$ は簡約座標、$\iota_t$ はその座標から境界を含む元のデータへの写像です。時間が変わると、同じ $z$ でも境界が移動して元のデータが変わることがあります。

$\Theta_t$ は各時刻の元のデータ空間上の1形式で、$\iota_t^*\Theta_t$ は固定時刻の引き戻しです。

$\dot q^i=dq^i/dt$ のようなドットと時間だけの関数のプライム $a'(t)=da/dt$ は軌道に沿う全微分です。

$\partial_t\iota_t(z)$ や $\partial_t S_t(z)$ は $z$ を固定した偏微分であり、軌道の速度とは区別します。

例えば元の位置 $Q=q+a(t)$ に運動量 $P=p$ を対応させれば、$q$ を固定しても $Q$ は速度 $a'(t)$ で動きます。作用の速度項は $P\dot Q=p\dot q+pa'$ なので、Hamiltonianには $-pa'$ が加わります。この現象を一般に整理します。

<a id="prop-aqg23-moving-reduction"></a>

<!-- formal-statement-start -->
> **命題（時間依存の簡約Hamiltonian）**
> 有限次元の滑らかな簡約座標領域で、滑らかな写像族 $\iota_t$ と1形式 $\Theta_t$、関数 $H(h,t)$ を用いる。元の作用を $\int(\Theta_t(\dot h)-H(h,t))dt$ とし、各時刻に

$$
h=\iota_t(z),\qquad
\iota_t^*\Theta_t=\sum_i p_i\,\mathbb dq^i+\mathbb d S_t
$$

> が成り立つとする。$S_t$ は滑らかな実関数、$\mathbb d$ は時間を固定した微分である。簡約作用は

$$
I=\int_{t_i}^{t_f}
 \left(\sum_i p_i\dot q^i-H_c(z,t)\right)dt
 +[S_t(z(t))]_{t_i}^{t_f},
$$

$$
H_c=H(\iota_t(z),t)-\Theta_t(\partial_t\iota_t(z))
 +\partial_t S_t(z).
$$

> ここで偏微分は $z$ を固定して行う。端点の $z$ を固定した変分では、簡約座標上の運動は $\dot q^i=\partial_{p_i}H_c$、$\dot p_i=-\partial_{q^i}H_c$ を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

元のデータの速度を、簡約座標の変化と写像そのものの変化に分けます。完全微分の時間依存を取り出せば、正準作用の形になり、端点固定の変分ができます。

<!-- proof-start -->
### 証明

連鎖律から

$$
\dot h=d\iota_t(\dot z)+\partial_t\iota_t(z).
$$

これを1形式に入れ、引き戻しの仮定を適用すると

$$
\Theta_t(\dot h)=
\sum_i p_i\dot q^i+\mathbb d S_t(\dot z)
+\Theta_t(\partial_t\iota_t).
$$

さらに $dS_t(z(t))/dt=\mathbb d S_t(\dot z)+\partial_t S_t$ です。従って完全時間微分を積分すれば端点項になり、残りは表示した $H_c$ を持つ作用になります。端点固定なので端点項の変分は零です。速度項の変分は

$$
\delta(p_i\dot q^i)=\delta p_i\,\dot q^i+
\frac{d}{dt}(p_i\delta q^i)-\dot p_i\,\delta q^i.
$$

全微分の端点項も $\delta q^i(t_i)=\delta q^i(t_f)=0$ により消えます。従って

$$
\delta I=\int_{t_i}^{t_f}\sum_i
 \left[(\dot q^i-\partial_{p_i}H_c)\delta p_i
 +(-\dot p_i-\partial_{q^i}H_c)\delta q^i\right]dt.
$$

内部に台を持つ任意の変分に対してこれが零なので、それぞれの係数が零です。従って結論を得ます。[AQG22の行列反転](../AQG22/index.md#prop-aqg22-matrix-inverse)の規約 $\Omega(X_H,W)=-\mathbb dH(W)$ とも一致します。実際 $\Omega=\sum_i\mathbb dp_i\wedge\mathbb dq^i$ なので、上の速度を代入すると $-\mathbb dH_c(W)$ となります。
<!-- proof-end -->

例えば $H=P^2/2$、$Q=q+at$、$P=p$、$a$ は定数とします。$\Theta=P\mathbb dQ$ の各時刻の引き戻しは $p\mathbb dq$ です。$\Theta(\partial_t\iota_t)=ap$、$S_t=0$ なので

$$
H_c=p^2/2-ap,\qquad \dot q=p-a,\qquad \dot p=0.
$$

元の位置の速度は $\dot Q=\dot q+a=p$ です。補正項を落とすと $\dot Q=p+a$ となり、元の運動と一致しません。

元の重力作用では v1 (B.21) によって、動く埋め込み $X_t:\Sigma\to M$ の速度 $\xi_t=\partial_t X_t\circ X_t^{-1}$ がポテンシャルに入ります。ここで逆写像は像上で取り、速度を像の近傍に滑らかに延長します。

原論文の拡張ポテンシャルは、内部の $\theta$ と 作用の被積分4形式 $L$ の寄与に加え、境界の $\int_{\partial\Sigma_t}Q_{\xi_t}$ を含みます。

従って[時間依存の簡約Hamiltonian](#prop-aqg23-moving-reduction)の負号により、移動に伴う電荷は $-\int_{\partial\Sigma_t}Q_{\xi_t}$ として入ります。これは v1 (B.19)、(3.53b) の対応です。境界・角作用を二重に加えないよう、同じ作用のポテンシャルと $H$ を組にして使います。

切断面の端点が動くときの符号は一次元積分でも確認できます。$J(t)=\int_{a(t)}^{b(t)} j(u,t)\,du$ とおけば、

$$
\frac{dJ}{dt}=\int_{a(t)}^{b(t)}\partial_tj\,du
 +j(b(t),t)\dot b-j(a(t),t)\dot a.
$$

これは固定した基準端点からの二つの積分の差に、微積分の基本定理を適用したものです。速度に由来する端点項をポテンシャルからHamiltonianへ移すと負号が付きます。v1 (B.22b) では、光的面の各部分の元の媒介 $u$ とその法線の規格化を表す関数 $f$ に対して端点密度が

$$
(2\partial_u\rho^2-\rho^2\partial_u f)/(2\kappa_G)
$$

となります。角の積分と向きの符号も伴います。内部切断面で両側の密度と変位が一致すれば、一方の上端と他方の下端の寄与が相殺されます。空間的な蓋と角からの寄与も別に保持します。

## 3. せん断から計量と境界電荷を復元する

光線が交差せず、面積半径が増加する区間を考えます。時間座標 $t$、光線方向の面積座標 $v>0$、角座標 $y^A$ ($A=1,2$) を用い、v1 (B.1) に従って局所計量を

$$
g=-Fdt^2-2Ndt\,dv+
 q_{AB}(dy^A+V^A dt)(dy^B+V^B dt)
$$

と書きます。$N>0$ は時間変位の光的法線方向の係数、$V^A$ は角方向のずれ、$F$ は残りの時間成分です。

$q_{AB}=g(\partial_A,\partial_B)$ は切断面の計量成分、$\partial_A=\partial/\partial y^A$ です。角添字の上下の反復は $1,2$ について足し、$q^{AB}$ は逆行列の成分です。

偏微分 $\partial_v$ は $t,y$ を、$\partial_t$ は $v,y$ を固定し、成分の偏微分と共変微分を区別します。

[AQG10の面積・形状分解](../AQG10/index.md#def-aqg10-area-shape)を用い、正定値の $q$ を面積尺度と形状計量に分けます。

$$
q=\rho^2h,\qquad \rho(t,v,y)=v\rho_S(t,y)>0.
$$

角の基準面積要素を $\epsilon_0=b_0(y)dy^1\wedge dy^2$ と選ぶと、

$$
\det h=b_0^2,\qquad \sqrt{\det q}=\rho^2 b_0
$$

です。$h^{AB}$ は形状計量の逆行列の成分です。

光的法線とは切断面に直交し、自分自身との計量の値が零になる非零ベクトルです。$\ell=\partial_v$ に沿った第二基本形式 $K$ は計量の変化の半分で、[AQG10の光学分解](../AQG10/index.md#prop-aqg10-radius-equation)と同じく膨張はその $q$ による跡、せん断は跡零部分です。

ただし $v$ はまだアフィン媒介ではありません。アフィン媒介 $u$ は接ベクトル $k=\partial_u$ が $\nabla_k k=0$ を満たす媒介です。

$\operatorname{Ric}(\ell,\ell)$ はRicciテンソルを $\ell$ 二本で縮約した値で、$D_v$ は形状計量の $v$ 微分を逆計量で二回縮約した二乗量です。

<a id="prop-aqg23-null-coordinate-reconstruction"></a>

<!-- formal-statement-start -->
> **命題（面積座標の光的法線と時計）**
> 座標 $(t,v,y^1,y^2)$ における滑らかな計量

$$
g=-Fdt^2-2Ndt\,dv+q_{AB}(dy^A+V^A dt)(dy^B+V^B dt)
$$

> を考える。$N>0$、$q$ は正定値、$q=\rho^2h$、$\rho=v\rho_S(t,y)>0$、$\partial_v\det h=0$ とする。$\ell=\partial_v$ とし、$K_{AB}=\partial_vq_{AB}/2$、$\Theta_{(\ell)}=q^{AB}K_{AB}$、$\sigma=K-\Theta_{(\ell)}q/2$ とする。切断面に直交して $g(\ell,n)=-1$ となる反対向きの光的法線は

$$
n=N^{-1}\left(\partial_t-V^A\partial_A
 -\frac F{2N}\partial_v\right).
$$

> さらに $\operatorname{Ric}(\ell,\ell)=0$ なら、固定した時刻と光線ラベルで

$$
D_v=h^{AC}h^{BD}(\partial_v h_{AB})(\partial_v h_{CD}),
\qquad
\partial_v\log N=\frac{vD_v}{8}.
$$

> $0<v_-<v_+$、$v_0$ はこの区間内の基準点とする。$N(v_0)>0$ を与えれば

$$
N(v)=N(v_0)\exp\left(\frac18\int_{v_0}^v wD_w\,dw\right)
$$

> と一意に決まる。$v_-$ で $du/dv=1$ と規格化したアフィン媒介 $u$ の増分は

$$
u(v_+)-u(v_-)=\frac1{N(v_-)}\int_{v_-}^{v_+}N(v)\,dv.
$$
<!-- formal-statement-end -->

### 証明の見取り図

まず計量から光的法線を構成します。次に面積座標での膨張とせん断を求め、アフィン媒介に直して[AQG10の面積半径密度の発展式](../AQG10/index.md#prop-aqg10-radius-equation)を使います。

<!-- proof-start -->
### 証明

$T=\partial_t-V^A\partial_A$ とすれば $dy^A(T)+V^Adt(T)=0$ です。この基底と $\ell$ に対して

$$
g(T,T)=-F,\quad g(T,\ell)=-N,\quad
g(\ell,\ell)=0,\quad g(T,\partial_A)=0.
$$

$q$ が正定値なので、角方向に直交する任意のベクトルは $aT+b\ell$ と一意に書けます。規格化と光的条件を順に課すと

$$
g(\ell,aT+b\ell)=-Na=-1,
\qquad a=1/N,
$$

$$
g(aT+b\ell,aT+b\ell)=-Fa^2-2Nab=0,
\qquad b=-F/(2N^2).
$$

よって命題の $n$ が一意に得られます。法線平面の基底 $(T,\ell)$ における対称な計量行列は

$$
M=\begin{pmatrix}-F&-N\\-N&0\end{pmatrix},
\qquad \det M=-N^2<0.
$$

これは上で計算した四つの内積を並べたものです。実対称行列の二つの実固有値の積が負なので、一方が正、一方が負です。角ブロックは正定値で、法線平面と直交するため、全計量は非退化でLorentz符号 $(-,+,+,+)$ を持ちます。

時空の座標接続係数は $\nabla_{\partial_b}\partial_c=\Gamma^a_{bc}\partial_a$ で定まります。$g_{vv}=g_{vA}=0$、$g_{vt}=-N$ なので、Levi-Civita接続の座標式を使うと

$$
\Gamma^a_{vv}=g^{at}(-\partial_v N)
=\frac{\partial_v N}{N}\delta^a_v.
$$

ここで $g^{at}=-\delta^a_v/N$ は $g_{bv}=-N\delta_b^t$ と逆行列の積から従います。従って $\nabla_\ell\ell=(\partial_v\log N)\ell$。$du/dv=cN$ と置くと $k=\ell/(cN)$ は

$$
\nabla_k k=(cN)^{-2}
 \bigl(\nabla_\ell\ell-(\partial_v\log N)\ell\bigr)=0.
$$

よって $u$ はアフィン媒介です。

面積・形状分解から

$$
K_{AB}=\frac{q_{AB}}v+\frac{\rho^2}{2}\partial_v h_{AB}.
$$

$\partial_v\log\det h=h^{AB}\partial_vh_{AB}=0$ を使えば $\Theta_{(\ell)}=2/v$、$\sigma_{AB}=\rho^2\partial_vh_{AB}/2$ です。逆計量 $q^{AB}=\rho^{-2}h^{AB}$ で二回縮約すると $\sigma_{AB}\sigma^{AB}=D_v/4$ となります。

アフィン方向 $k$ についても $\operatorname{Ric}(k,k)=(cN)^{-2}\operatorname{Ric}(\ell,\ell)=0$ です。[AQG10の面積半径密度の発展式](../AQG10/index.md#prop-aqg10-radius-equation)により

$$
\frac{d^2\rho}{du^2}=-\frac{\rho}{8}D_u.
$$

$p=d\rho/du=\rho_S/(cN)>0$ と置きます。$dv/du=p/\rho_S$ なので、連鎖律から

$$
D_u=(p/\rho_S)^2D_v,\qquad
\frac{d^2\rho}{du^2}=\frac p{\rho_S}\frac{dp}{dv}.
$$

発展式に代入し、$\rho=v\rho_S$ と $p>0$ を使って整理すると

$$
\frac{1}{p}\frac{dp}{dv}=-\frac v8D_v.
$$

$p=\rho_S/(cN)$ の対数微分は $-\partial_v\log N$ なので、目的の式を得ます。積分して初期値を入れれば $N$ が一意に決まります。最後に $c=1/N(v_-)$ と選べば規格化条件を満たすので、$du/dv=cN$ を積分してアフィン媒介の増分を得ます。
<!-- proof-end -->

[AQG10の重力時計](../AQG10/index.md#def-aqg10-clock)の読み $U$ は、アフィン媒介の増分に始点での面積半径密度の増加率 $p_0$ を掛けたものです。今回の規格化では $p_0=\rho_S$ なので

$$
U=\rho_S\bigl(u(v_+)-u(v_-)\bigr).
$$

この積はアフィン媒介の正の定数倍による規格化の変更に依存しません。$\rho_S=1$ の場合に限り、今回の増分と数値が一致します。

例えば $v\in[1/2,1]$、$\rho_S=1$、$h=\operatorname{diag}(v^2,v^{-2})$ とします。

正定値で行列式は1です。$h$ の二つの対角成分が正なので任意の非零角ベクトル $x$ に対し $x^{\mathsf T}hx>0$ です。

形状変化の二乗は、対称な $\partial_v h$ の添字を逆計量で上げて縮約した量で、行列積の跡に直すと

$$
D_v=\operatorname{tr}\bigl((h^{-1}\partial_vh)^2\bigr).
$$

実際、行列積の跡を成分で展開すると $h^{AC}(\partial_v h_{CB})h^{BD}(\partial_v h_{DA})$ となり、対称性と総和添字の付け替えにより命題の縮約と一致します。この例では

$$
h^{-1}\partial_vh=\operatorname{diag}(2/v,-2/v),
\qquad D_v=8/v^2.
$$

$N(1)=2$ とすれば $\partial_v\log N=1/v$ なので、積分して $N(v)=2v$ です。時計の読みの増分は

$$
\int_{1/2}^1 2v\,dv=3/4.
$$

せん断零で $N$ 一定なら同じ規格化で増分は $1/2$ です。終点の $N$ が同じでも、途中のせん断が時計を変えています。

### 残りの成分と電荷

ここからは真空方程式 $\operatorname{Ric}=\Lambda g$（$\Lambda$ は宇宙定数）の残りの投影も課します。

$D_A$ は固定した $(t,v)$ の切断面計量 $q$ の共変微分で、任意のスカラー関数 $r$ に対し $D_A r=\partial_A r$ です。

$w_A$ は角方向のずれ $V$ の光線方向の変化を測る1形式、$\Pi_A$ はそれを面積で重み付けした角方向の運動量です。

$$
f=-\log N,\qquad w_A=-\frac{q_{AB}\partial_v V^B}{2N},
\qquad \Pi_A=-2\rho^2w_A.
$$

$q^{AC}q_{CB}=\delta^A_B$ と $N,\rho>0$ を用いて最後の二式を解くと

$$
\partial_v V^A=\frac{N}{\rho^2}q^{AB}\Pi_B.
$$

[AQG13の光的法線接続](../AQG13/index.md#prop-aqg13-normal-transport)に対応する面積座標の成分を $\varpi_A=-g(\nabla_{\partial_A}\ell,n)$ とします。座標接続の式で

$$
\begin{aligned}
g(\nabla_{\partial_A}\ell,\partial_t)
 &=\tfrac12[-\partial_A N+\partial_v(q_{AB}V^B)],\\
g(\nabla_{\partial_A}\ell,\partial_B)
 &=\tfrac12\partial_v q_{AB},\\
g(\nabla_{\partial_A}\ell,\ell)&=0.
\end{aligned}
$$

$n$ の表示を代入すると $V^B\partial_v q_{AB}$ の項が相殺されるので

$$
\varpi_A=\frac{\partial_A N-q_{AB}\partial_v V^B}{2N}
=w_A-\frac12D_Af.
$$

反対方向の第二基本形式 $K^{(n)}_{AB}=g(\nabla_{\partial_A}n,\partial_B)$ は[AQG13の反対側光的第二基本形式](../AQG13/index.md#prop-aqg13-transverse-transport)の $C_{AB}$ に対応します。その $N$ 倍を跡と跡零部分に分けます。

$$
\vartheta=Nq^{AB}K^{(n)}_{AB},
\qquad \eta_{AB}=NK^{(n)}_{AB}-\frac{\vartheta}{2}q_{AB}.
$$

$q^{AB}\eta_{AB}=\vartheta-(\vartheta/2)2=0$ です。さらに横断方向の接続成分を

$$
\mu_c=(\partial_t-V^AD_A)f+\frac{\partial_v F}{2N}
$$

とします。

[AQG13の接続制約の逐次積分](../AQG13/index.md#thm-aqg13-connection-ivp)で行ったアフィン座標の輸送を面積座標で行う式が v1 (B.4)–(B.6) です。ここでは原典の輸送式を入力として、復元順と電荷に必要な発散項を確認します。$\Lambda$ は宇宙定数、$R[q]$ は切断面のスカラー曲率です。

$$
\partial_v\Pi_A=\rho^2
 (2D_B\sigma^B{}_A+D_A\partial_vf-D_A\Theta_{(\ell)}
 -\Theta_{(\ell)}D_Af).
$$

右辺は $q,N$ から既知です。角の値 $\Pi_A(v_0)$ から積分し、その後に $V^A(v_0)$ とともに $\partial_vV^A$ を積分します。例えば $\Pi_A=0$ なら $V^A$ は $v$ に依存しません。次に、交差するもう一枚の光的境界から与える初期値を使い、

$$
\partial_v(\rho^2\vartheta)=
-N\rho^2(R[q]/2-D_A\varpi^A-\varpi_A\varpi^A-\Lambda)
$$

を積分します。例えば $\vartheta$ の解は初期点 $v_0$ から

$$
\begin{aligned}
\rho^2(v)\vartheta(v)={}&\rho^2(v_0)\vartheta(v_0)\\
&-\int_{v_0}^v N\rho^2
 (R[q]/2-D_A\varpi^A-|\varpi|_q^2-\Lambda)\,ds.
\end{aligned}
$$

右辺の被積分量は $s$ で評価します。次に v1 (B.5b,c) の残りの二式は

$$
\begin{aligned}
(\partial_v\eta_{AB})^{\rm TF}={}&
 \frac{\Theta_{(\ell)}}2\eta_{AB}
 -\frac{\vartheta}2\sigma_{AB}\\
 &+N(D_{(A}\varpi_{B)}+\varpi_A\varpi_B)^{\rm TF},
\end{aligned}
$$

$$
\begin{aligned}
\partial_v\mu_c={}&\sigma^{AB}\eta_{AB}
-\Theta_{(\ell)}\vartheta/2\\
&+N(-R[q]/2-|Df|_q^2/4
 +3|w|_q^2+w^AD_Af).
\end{aligned}
$$

丸括弧の添字は対称化（2項の平均）、TF は $q$ による跡を除く操作です。$\eta$ は跡零ですが、その成分の微分は一般には跡零ではありません。$q^{AB}\eta_{AB}=0$ を微分し、$\partial_v q^{AB}=-2K^{AB}$ を代入すると

$$
q^{AB}\partial_v\eta_{AB}=2K^{AB}\eta_{AB}.
$$

したがって第一式の右辺を $J_{AB}$ と書けば、全成分を運ぶ式は

$$
\partial_v\eta_{AB}=J_{AB}+q_{AB}K^{CD}\eta_{CD}.
$$

これは既知の滑らかな係数を持つ線形の常微分方程式です。実際、この全成分の方程式から $\partial_v(q^{AB}\eta_{AB})=q^{AB}J_{AB}=\Theta_{(\ell)}q^{AB}\eta_{AB}/2$ です。跡についての斉次一次方程式で初期値が零なので、跡零条件が維持されます。$\eta$ を求めれば第二式は右辺が既知の積分になります。最後に葉の選択に伴う $\partial_t\log\rho_S^2$ を指定すると、

$$
F=Nv(\partial_t\log\rho_S^2-D_AV^A-\vartheta)
$$

と復元できます。根拠を確認します。

$\mathcal L_V q$ は角方向のLie微分で、計量両立性と捩率零により $(\mathcal L_V q)_{AB}=D_AV_B+D_BV_A$ です。

$\mathcal L_n g$ を角方向の二本の基底に評価した値は $2K^{(n)}_{AB}$ です。$n=N^{-1}(T-F\ell/(2N))$ の係数を微分して生じる項は、$T,\ell$ が角方向に直交するので消えます。従って

$$
2NK^{(n)}=(\partial_t-\mathcal L_V)q-\frac{F}{N}K.
$$

面積・形状分解で $\det h$ は時間に依存しないので

$$
q^{AB}\partial_t q_{AB}=2\partial_t\log\rho_S^2,
\qquad q^{AB}(\mathcal L_Vq)_{AB}=2D_AV^A.
$$

これらと $q^{AB}K_{AB}=2/v$ を使い、両辺の跡を取ると

$$
2\vartheta=2\partial_t\log\rho_S^2-2D_AV^A-\frac{2F}{Nv}.
$$

$N,v>0$ なので $F$ について解けます。

電荷が内部積分から角の差になる仕組みを、上の $\vartheta$ の式で確認します。

<a id="prop-aqg23-cut-divergence"></a>

<!-- formal-statement-start -->
> **命題（閉切断面での発散項の還元）**
> 境界を持たないコンパクトな向き付き2次元切断面 $C$ と区間 $[v_-,v_+]$ 上で、滑らかな正定値計量 $q$ の面積要素を $dA=\rho^2\epsilon_0$ とする。$\rho>0$、$\epsilon_0$ は $v$ に依存しない正の基準面積要素である。$D$ は $q$ の共変微分、$R[q]$ はスカラー曲率、$\Lambda$ は定数、$w$ は角方向の1形式とする。滑らかな $N>0$、$f=-\log N$、$\varpi=w-Df/2$、実関数 $\vartheta$ が

$$
\partial_v(\rho^2\vartheta)=
-N\rho^2(R[q]/2-D_A\varpi^A-|\varpi|_q^2-\Lambda)
$$

> を満たすとする。添字の上げ下げとノルムには $q$ を用いる。このとき

$$
\begin{aligned}
&N\rho^2(-R[q]-|Df|_q^2/2+2|w|_q^2+2\Lambda)\\
&\qquad=2\partial_v(\rho^2\vartheta)-2\rho^2 D_A(N\varpi^A).
\end{aligned}
$$

> 従って左辺を $\epsilon_0\,dv$ で $C\times[v_-,v_+]$ 上積分した値は

$$
2\left[\int_C \rho^2\vartheta\,\epsilon_0\right]_{v_-}^{v_+}
$$

> である。
<!-- formal-statement-end -->

### 証明の見取り図

輸送式を2倍し、$D_AN=-ND_A f$ を使って角方向の発散を引きます。閉切断面なので角発散は積分すると消えます。

<!-- proof-start -->
### 証明

輸送式の2倍から

$$
2\partial_v(\rho^2\vartheta)
=N\rho^2(-R[q]+2D_A\varpi^A+2|\varpi|_q^2+2\Lambda).
$$

積の微分と $D_AN=-ND_Af$ から

$$
2\rho^2 D_A(N\varpi^A)
=2N\rho^2(D_A\varpi^A-D_A f\,\varpi^A).
$$

差を取ると $2|\varpi|_q^2+2Df\cdot\varpi$ が残ります。$\varpi=w-Df/2$ を代入すると

$$
2(|w|_q^2-w\cdot Df+|Df|_q^2/4)
+2(w\cdot Df-|Df|_q^2/2)
=2|w|_q^2-|Df|_q^2/2.
$$

従って点ごとの恒等式が得られます。角積分では $\rho^2\epsilon_0=dA$ です。

$\varpi^\sharp$ は $q$ で添字を上げたベクトルです。[発散の定義](../../../幾何系/GEO/GEO12/index.md#def-geo12-div-laplacian)により、

$$
D_A(N\varpi^A)dA=d(i_{N\varpi^\sharp}dA)
$$

と書けます。[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)により境界のない $C$ 上の発散積分は零です。

残る $v$ 微分を積分し、$\epsilon_0$ が $v$ に依存しないことを用いれば切断面の差になります。
<!-- proof-end -->

これは v1 (B.7) の座標密度に依存しない書き方です。角に境界がある場合には角発散の境界積分も残ります。全作用の境界・角項を合わせた v1 (3.54) の固定切断面の電荷は

$$
H_\Sigma=\frac1{2\kappa_G}\left[
\int_C\bigl(\rho^2(\mu_c+\partial_vF/(2N))
 -V^A\Pi_A\bigr)\epsilon_0\right]_{v_-}^{v_+}.
$$

ここで上の発散恒等式は全電荷のうち曲率・法線接続を含む内部積分の還元を検算するものです。$\mu_c$、角方向の運動量項、動く埋め込みの補正を落とさず、同じ境界作用の規約で評価します。

例えば局所角座標の Minkowski計量 $g=-dt^2-2dt\,dv+v^2\gamma_{AB}dy^A dy^B$（$v>0$、$\gamma$ は単位球面計量）は、通常の時刻 $T=t+v$ と半径 $v$ によって $-dT^2+dv^2+v^2\gamma$ となります。

$N=F=1,V=0,\rho=v$ なので $\Pi=0,\mu_c=0$。

$n=\partial_t-\partial_v/2$ から $K^{(n)}=-v\gamma/2$、$\vartheta=-1/v$ です。

$R[q]=2/v^2$、$\Lambda=0$ で $\partial_v(v^2\vartheta)=-1=-v^2R[q]/2$。

固定切断面の上の電荷は零です。一方、切断面が動く場合は第2節の補正を別途評価します。

## 4. 境界を基準にして測定点を決める

[AQG2の関係的計量](../AQG2/index.md#def-aqg2-relational-metric)では、物理的な標識を指定して計量を読みました。光的境界では、角の位置・法線の規格化・局所Lorentz枠を使って測定点を決められます。指定した向きで測地線を出し、決めたアフィン媒介の値まで進みます。そこで枠を平行移動してテンソルの成分を読めば、偏極方向も指定できます。このように場を境界参照枠に結び付けたものを dressed 観測量（境界参照枠で指定した観測量）と呼びます。

測地線の交差や座標の退化がない局所領域では、参照ラベルから測定事象への写像 $X$ を取れます。AQG2の参照場は時空からラベルへの写像でしたが、ここでの $X$ はその逆向きです。引き戻し $X^*g$ は参照側の二つの接ベクトルを写像の微分で時空側に送り、そこで $g$ を評価したものです。

計量族と写像族の変分パラメータを $\lambda$ とし、$\delta$ はラベルまたは時空座標を固定した $\lambda=0$ での微分です。

$\mathcal L_\zeta g$ は変位ベクトル $\zeta$ が生成する流れによる計量のLie微分です。

光的境界上の計量だけなら退化した引き戻しになります。時空の非退化計量を復元するには、二枚の特性面の整合データを用いて[AQG14のRendallの特性初期値局所存在定理](../AQG14/index.md#thm-aqg14-rendall)の適用範囲で局所解を構成してから、4次元の局所参照写像を使います。

<a id="prop-aqg23-dressed-variation"></a>

<!-- formal-statement-start -->
> **命題（動く参照写像での計量変分）**
> 滑らかなLorentz計量の族 $g_\lambda$ と、固定した4次元開領域 $U$ から時空内への滑らかな局所座標写像族 $X_\lambda$ を考える。各写像は像上への微分同相とし、$\lambda=0$ で $g=g_0,X=X_0$、変位ベクトル $\zeta=(\partial_\lambda X_\lambda|_0)\circ X^{-1}$ とする。$\delta=\partial_\lambda|_0$ に対し、

$$
\delta(X_\lambda^*g_\lambda)=X^*(\delta g+\mathcal L_\zeta g)
$$

> が成立する。特に $\delta g=\mathcal L_\xi g$、$\zeta=-\xi$ という同時変換では変分が零となる。
<!-- formal-statement-end -->

### 証明の見取り図

引き戻しの成分には測定点と二本の座標基底が入ります。三つの場所をそれぞれ微分すると、Lie微分の三項が現れます。

<!-- proof-start -->
### 証明

参照座標 $u^i$、時空座標 $x^a$ とし、$X^a_i=\partial X^a/\partial u^i$ と書きます。$i,j$ は参照座標、$a,b,c$ は時空座標の添字で、$\partial_i$ は参照座標、$\partial_c$ は時空座標の偏微分です。引き戻しは $g_{ab}(X)X^a_i X^b_j$ です。積と合成を微分すると

$$
\begin{aligned}
\delta(X^*g)_{ij}={}&(\delta g_{ab})(X)X^a_iX^b_j\\
 &+(\partial_cg_{ab})(X)\delta X^c X^a_iX^b_j\\
 &+g_{ab}(X)(\partial_i\delta X^a)X^b_j\\
 &+g_{ab}(X)X^a_i(\partial_j\delta X^b).
\end{aligned}
$$

$\delta X^a=\zeta^a(X)$ より $\partial_i\delta X^a=(\partial_c\zeta^a)(X)X_i^c$。これを代入し、最後の二項の総和添字を付け替えると、$X_i^a X_j^b$ の係数は

$$
\delta g_{ab}+\zeta^c\partial_cg_{ab}
+g_{cb}\partial_a\zeta^c+g_{ac}\partial_b\zeta^c.
$$

後ろ三項が $\mathcal L_\zeta g$ の成分です。従って表示式を得ます。$\zeta=-\xi$ ならLie微分の線形性によって二つの変分が相殺します。有限変換についても、[関係的計量の同時変換不変性](../AQG2/index.md#prop-aqg2-relational-metric-invariance)を参照写像の逆向きの変換に適用でき、$(\psi^{-1}\circ X)^*(\psi^*g)=X^*g$ です。
<!-- proof-end -->

具体例として $g=-dt^2+dx^2+dy^2+dz^2$、$\psi_\lambda(t,x,y,z)=(t,e^\lambda x,y,z)$ とします。

変換した計量は $-dt^2+e^{2\lambda}dx^2+dy^2+dz^2$。

参照写像を $X_\lambda(t,a,b,c)=(t,e^{-\lambda}a,b,c)$ とすると $dx=e^{-\lambda}da$ なので引き戻された計量は元の Minkowski計量です。

測定点を固定したままでは $xx$ 成分の変分は $2$ ですが、参照写像も動かした場合は $-2$ が加わり零になります。

観測点と枠の両方が幾何学的に定まる区間なら、せん断をその枠で測り、参照ラベル上の滑らかな重みで積分できます。重みは参照側で固定し、面積要素も引き戻します。すると同時変換によって被積分量が変わらず、測定値も変わりません。境界枠だけを場に対して相対的に動かす変換はこの相殺を持たず、表面電荷による物理的な作用になり得ます。次講ではこの参照枠を二つの領域の間で一致させます。

参照文献：Chandrasekaran, [An algebraic quantization of gravity from the null cone, v1](https://arxiv.org/html/2611.34924v1), §3.4–3.5, Appendix B. 本講では制約還元・時間依存座標・計量復元・引き戻しの局所計算を扱いました。一般の非線形制約面での正準座標の大域存在、全境界変位の積分可能性、測地線の交差を越えた参照写像の一意性は追加の条件を要します。

## 5. 演習

<a id="ex-aqg23-a01"></a>

### 演習 AQG23-A1：移動座標の補正

- Level: A

元の作用は $\int(P\dot Q-P^2/(2m))dt$、$m>0$ とする。$Q=q+bt^2$、$P=p$ のとき $H_c$ と $\dot Q$ を求めよ。$b$ は定数。

<!-- solution-start -->
[時間依存の簡約Hamiltonian](#prop-aqg23-moving-reduction)を使います。固定時刻では $P\mathbb dQ=p\mathbb dq$ なので $S_t=0$。写像の時間微分は $\partial_tQ=2bt$、$\partial_tP=0$ なので $\Theta(\partial_t\iota_t)=2btp$。

$$
H_c=p^2/(2m)-2btp,\qquad
\dot q=p/m-2bt,\quad \dot p=0.
$$

$\dot Q=\dot q+2bt=p/m$ となり、元の運動を回復します。
<!-- solution-end -->

<a id="ex-aqg23-a02"></a>

### 演習 AQG23-A2：向きと電荷変分

- Level: A

同じ向きで積分した外側の電荷を $Q_+=7$、内側を $Q_-=3$ とする。境界全体の積分と葉の向きを反転した場合の積分を求めよ。別に $Q_\xi=\lambda A/\kappa_G$、$Q_{\mathbb d\xi}=A\mathbb d\lambda/\kappa_G$ としたとき、その差 $\mathbb dQ_\xi-Q_{\mathbb d\xi}$ を求めよ。

<!-- solution-start -->
誘導境界の向きは外側が正、内側が負なので $7-3=4$、葉の向きを反転すると $-4$ です。積の微分から

$$
\mathbb dQ_\xi-Q_{\mathbb d\xi}
=\frac{\lambda\mathbb d A+A\mathbb d\lambda-A\mathbb d\lambda}{\kappa_G}
=\frac{\lambda}{\kappa_G}\mathbb d A.
$$

$\lambda$ の変分を二重に数えません。流束項を別に確認しない限り、これが積分可能とは限りません。
<!-- solution-end -->

<a id="ex-aqg23-a03"></a>

### 演習 AQG23-A3：法線の確認

- Level: A

第3節の計量で $N=2,F=4,q=I_2,V=(1,0)$ とする。$\ell=\partial_v$ に対する $n$ を求め、光的・角方向直交・規格化の三条件を確認せよ。

<!-- solution-start -->
[面積座標の光的法線](#prop-aqg23-null-coordinate-reconstruction)の法線の計算は面積条件によらず適用できます。$T=\partial_t-\partial_1$ とおくと $g(T,T)=-4$、$g(T,\ell)=-2$、$g(\ell,\ell)=0$。

$$
n=(T-\ell)/2.
$$

$g(n,n)=(-4-2(-2))/4=0$、$g(\ell,n)=-2/2=-1$ です。$dy^A(T)+V^Adt(T)=0$ であり $\ell$ に対しても零なので $g(n,\partial_A)=0$ です。
<!-- solution-end -->

<a id="ex-aqg23-a04"></a>

### 演習 AQG23-A4：同時変換

- Level: A

平坦計量 $g=-dt^2+dx^2+dy^2+dz^2$ と写像 $\psi_\lambda(t,x,y,z)=(t,x+\lambda t,y,z)$ を考える。$\psi_\lambda^*g$ と $X_\lambda=\psi_\lambda^{-1}$ の引き戻しによる計量を求めよ。

<!-- solution-start -->
$dx$ が $dx+\lambda dt$ に変わるので

$$
\psi_\lambda^*g=-dt^2+(dx+\lambda dt)^2+dy^2+dz^2.
$$

逆写像は $X_\lambda(t,a,b,c)=(t,a-\lambda t,b,c)$。これを代入すれば $dx+\lambda dt=da$ なので

$$
X_\lambda^*(\psi_\lambda^*g)=-dt^2+da^2+db^2+dc^2.
$$

[動く参照写像での計量変分](#prop-aqg23-dressed-variation)の有限変換の例です。二つの写像は全空間上で互いに滑らかな逆になっています。
<!-- solution-end -->

<a id="ex-aqg23-b01"></a>

### 演習 AQG23-B1：時間依存の完全微分

- Level: B

$\Theta_t=P\mathbb dQ$、$H=P^2/2$、$Q=q,P=p+ct$ とする。定数 $c$ に対し $S_t$ と $H_c$ を求め、元の $\dot P=0$ を確認せよ。

<!-- solution-start -->
固定時刻の引き戻しは $(p+ct)\mathbb dq=p\mathbb dq+\mathbb d(ctq)$ なので $S_t=ctq$。$\partial_tQ=0$ なので $\Theta_t(\partial_t\iota_t)=0$ です。[時間依存の簡約Hamiltonian](#prop-aqg23-moving-reduction)から

$$
H_c=(p+ct)^2/2+cq.
$$

$\dot q=p+ct$、$\dot p=-c$。従って $\dot Q=P$、$\dot P=\dot p+c=0$ です。$\partial_tS_t=cq$ を落とすと $\dot P=c$ となるので補正が不可欠です。
<!-- solution-end -->

<a id="ex-aqg23-b02"></a>

### 演習 AQG23-B2：時計の復元

- Level: B

$v\in[1/2,1]$、$\rho_S=2$、$h=\operatorname{diag}(v^4,v^{-4})$、$N(1)=1$ とする。真空の光的集束制約を仮定し、$D_v,N$、始点で $du/dv=1$ としたアフィン媒介の増分と、AQG10の重力時計の読みを求めよ。

<!-- solution-start -->
$v>0$ なので $h$ は正定値で行列式1。第3節で導いた $D_v=\operatorname{tr}((h^{-1}\partial_vh)^2)$ を使います。

$$
h^{-1}\partial_vh=\operatorname{diag}(4/v,-4/v),
\qquad D_v=(4/v)^2+(-4/v)^2=32/v^2.
$$

[面積座標の光的法線と時計](#prop-aqg23-null-coordinate-reconstruction)から

$$
\log N(v)=\int_1^v 4/w\,dw=4\log v,\quad N(v)=v^4.
$$

$N(1/2)=1/16$ なので

$$
u(1)-u(1/2)=16\int_{1/2}^1 v^4dv
=\frac{16}{5}(1-1/32)=31/10.
$$

$\rho_S$ は今回の規格化におけるアフィン媒介の増分には残りません。一方、[AQG10の重力時計](../AQG10/index.md#def-aqg10-clock)の読みは始点の増加率 $p_0=\rho_S=2$ を掛けるので

$$
U=2\cdot31/10=31/5.
$$
<!-- solution-end -->

<a id="ex-aqg23-b03"></a>

### 演習 AQG23-B3：発散項の還元

- Level: B

単位球面の計量を $\gamma$ とし、$q=v^2\gamma$、$N=2$、$w=0,\Lambda=0$ とする。$1\le v\le2$。$\vartheta(1)=-2$ の輸送解を求め、[閉切断面での発散項の還元](#prop-aqg23-cut-divergence)の両辺の積分を比較せよ。

<!-- solution-start -->
$R[q]=2/v^2$、$f=-\log2$ は定数なので $\varpi=0$。$\rho=v$、$\epsilon_0$ は単位球面の面積要素です。輸送式は

$$
\partial_v(v^2\vartheta)=-2v^2(1/v^2)=-2.
$$

初期値から $v^2\vartheta=-2-2(v-1)=-2v$、従って $\vartheta=-2/v$。左辺の密度は $2v^2(-2/v^2)=-4$ で、球面の面積 $4\pi$ と区間長1を掛けると $-16\pi$。右辺は

$$
2[4\pi v^2\vartheta]_1^2=8\pi(-4+2)=-16\pi.
$$

閉球面なので角発散の境界項はありません。
<!-- solution-end -->

<a id="ex-aqg23-b04"></a>

### 演習 AQG23-B4：面積とブーストの時間発展

- Level: B

[AQG22の閉形式の二モード模型](../AQG22/index.md#prop-aqg22-closed-mode-model)の $(A,\chi,s,t)$ を使う。物理時間を $\tau$ とし、$H_c=\lambda A/\kappa_G$、$\lambda$ は定数とする。

四つの座標の $\tau$ 微分を求めよ。また $H_c=\beta\chi$ とした場合の $s$ の微分を求めよ。

<!-- solution-start -->
[AQG22の行列反転](../AQG22/index.md#prop-aqg22-matrix-inverse)の括弧では、時間に陽に依存しない座標関数 $F$ に対し $\dot F=dF/d\tau=\{F,H_c\}$ です。

ここで模型の座標 $t$ と物理時間 $\tau$ は別物です。

$\{A,\chi\}=-\kappa_G$ なので $\{\chi,A\}=\kappa_G$、$\{s,A\}=\{t,A\}=0$。従って

$$
\dot A=0,\quad\dot\chi=\lambda,\quad\dot s=0,\quad\dot t=0.
$$

第2の場合は $\{\chi,s\}=-\kappa_Gs/A$ なので

$$
\dot s=\beta\{s,\chi\}=\beta\kappa_Gs/A.
$$

$A>0$ の範囲での式です。面積依存の混合括弧を落とすとこの変化を失います。
<!-- solution-end -->

<a id="ex-aqg23-c01"></a>

### 演習 AQG23-C1：移動・完全微分・関係的読み取り

- Level: C

元の一次元作用は $\int(P\dot Q-P^2/2)dt$ とする。$Q=q+a(t),P=p+b(t)$、$a,b$ は滑らかな実関数とする。

$S_t,H_c$ を計算し、元の運動方程式を回復せよ。

さらに時刻 $t$ における測定値 $F(Q,R)=Q-R$ を考え、参照位置 $R$ と $Q$ を同時に $a(t)$ だけずらす場合と $R$ のみをずらす場合を比較せよ。

<!-- solution-start -->
固定時刻のポテンシャルは

$$
\iota_t^*\Theta=(p+b)\mathbb dq
=p\mathbb dq+\mathbb d(bq).
$$

従って $S_t=bq$、$\partial_tS_t=b'q$。写像の速度は $(a',b')$ であり $\Theta(\partial_t\iota_t)=(p+b)a'$ です。[時間依存の簡約Hamiltonian](#prop-aqg23-moving-reduction)を適用して

$$
H_c=\frac{(p+b)^2}{2}-(p+b)a'+b'q.
$$

偏微分すると

$$
\dot q=p+b-a',\qquad \dot p=-b'.
$$

従って $\dot Q=\dot q+a'=p+b=P$、$\dot P=\dot p+b'=0$ で元の運動に一致します。

測定値は $(Q+a)-(R+a)=Q-R$ なので同時変換では不変です。一方、参照位置のみを動かすと $Q-(R+a)=Q-R-a$ となり、一般には変化します。[動く参照写像での計量変分](#prop-aqg23-dressed-variation)に続く同時変換と参照枠の相対変換の違いを表す有限模型です。
<!-- solution-end -->

## 6. まとめ

制約を解いた後の境界電荷に、時間依存の埋め込みと完全微分の補正を加えて簡約Hamiltonianを求めました。光的制約は、せん断と角のデータから計量・時計・境界電荷に必要な成分を復元する方程式を与えます。観測量は境界の参照枠を使って測定点と向きを指定し、場との同時変換に不変なものとして構成します。次講では二領域で同じ測定を表せるように、重複領域と境界のデータを貼り合わせます。
