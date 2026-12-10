# RFL12 Shi導関数評価 II：高階帰納・完全性

## 1. 曲率の全ての空間微分を制御する

[前講の一次導関数評価](../RFL11/index.md#thm-rfl11-local-first) は曲率の上界だけから正時刻での一次導関数を抑えました。次の課題は、二階を評価するときに現れる一次導関数同士の積、さらに高階で現れる全ての積を扱うことです。もう一つの課題は、空間が非コンパクトでも最大値の議論を正当化することです。

以下、境界のない連結 $n$ 次元多様体 ($n\ge2$) 上の滑らかな [非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) $g(t)$ を考えます。曲率 $\mathrm{Rm}$ は前講と同じ4共変テンソルです。

$\nabla$ は各時刻の [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) による [テンソルの共変微分](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative) です。一回作用するごとに共変添字が一つ増えます。$\Delta=g^{ab}\nabla_a\nabla_b$ は二階共変微分の計量縮約で、繰り返す上下添字は $1,\ldots,n$ について和を取ります。

固定座標で $\partial_t=\partial/\partial t$ は空間点と座標基底を固定した時間偏微分です。一方、$D_t$ は [Ricci フローに沿う正規直交枠の輸送](../RFL3/index.md#prop-rfl3-moving-frame) によって動く枠で成分を時間微分する演算です。[Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) を $H$ と書くと、枠の輸送は $de_i/dt=H^\sharp e_i$ で、$H^\sharp$ は計量で一添字を上げた作用素です。スカラー関数には枠の補正がないので、熱演算を $L=\partial_t-\Delta$ とします。$C_{n,m}$ は次元と微分階数にのみ依存する正の定数で、評価の途中で大きくして構いません。

各階数の曲率微分とそのノルム二乗を

$$
B_j=\nabla^j\mathrm{Rm},\quad B_0=\mathrm{Rm},\qquad U_j=|B_j|^2
$$

と書きます。ノルムはその時刻の正規直交枠で全成分の二乗和の平方根です。

時刻 $t>0$ を固定し、整数 $m\ge1$ に対し、熱方程式の解 $e^{-N^2t}\sin(Nx)$ の $m$ 階微分の振幅は $N^m e^{-N^2t}$ です。$N>0$ を変数として、対数を微分します。

$$
\frac{d}{dN}\log(N^m e^{-N^2t})=\frac mN-2Nt.
$$

この導関数は $N^2=m/(2t)$ の前で正、後で負です。そこで振幅は最大値 $(m/(2et))^{m/2}$ 以下となります。Ricci フローにも同じ時間指数が現れますが、非線形な曲率の積も制御しなければなりません。

## 2. 高階曲率微分の発展

微分するたびに積の片側の階数が一つ増えます。微分順序を交換すると曲率との積も増えますが、両者の微分階数の和は変わりません。この構造を一般の階数で確かめます。

<a id="prop-rfl12-higher-evolution"></a>

<!-- formal-statement-start -->
> **命題（高階曲率微分の発展不等式）**
>
> 滑らかな非正規化 Ricci フロー上で整数 $m\ge0$ とし、$B_j=\nabla^j\mathrm{Rm}$、$U_j=|B_j|^2$ とする。各時刻の計量による熱演算を $L=\partial_t-\Delta$ とする。このとき次元と階数だけに依存する定数 $C_{n,m}$ により

$$
LU_m\le -2U_{m+1}
+C_{n,m}\sqrt{U_m}\sum_{i=0}^{m}\sqrt{U_iU_{m-i}}
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

動く枠でノルムの時間微分を取り、[曲率と一次導関数の発展不等式](../RFL11/index.md#prop-rfl11-norm-evolution) の証明にある二つの交換公式を任意の共変テンソルへ適用します。二次の縮約積が微分で閉じることが帰納法の核心です。

<!-- proof-start -->
### 証明

以下、任意の共変テンソル $A,B$ に対して $A*B$ は、テンソル積の添字の置換や計量による縮約の有限線形結合を表す略記です。式ごとに係数や縮約は異なります。

例えば $B$ の共変添字の組を $I=(i_1,\ldots,i_k)$ とし、$H_i{}^b=g^{ba}H_{ia}$ と書きます。$H_i{}^b\nabla_b B_I$ は [Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) によって $H$ が $\mathrm{Rm}$ の縮約であるため $\mathrm{Rm}*\nabla B$ の一項です。

正規直交枠では各成分が有限個の積の和であり、テンソルの階数と次元が固定なら $|A*B|\le C|A||B|$ です。計量と逆計量の共変微分は0なので、微分した縮約積は $\nabla A*B+A*\nabla B$ の形になります。

[曲率発展式](../RFL3/index.md#thm-rfl3-moving-curvature) より $(D_t-\Delta)B_0=B_0*B_0$ です。任意の $k$ 共変テンソル $B$ について、交換子を $[D_t,\nabla]B=D_t(\nabla B)-\nabla(D_tB)$ と書きます。[前講の交換計算](../RFL11/index.md#prop-rfl11-norm-evolution) は

$$
[D_t,\nabla]B=\mathrm{Rm}*\nabla B+\nabla\mathrm{Rm}*B,
$$

$$
(\nabla\Delta-\Delta\nabla)B
=\mathrm{Rm}*\nabla B+\nabla\mathrm{Rm}*B
$$

という構造を与えます。[Ricci フローにおける変分公式](../RFL2/index.md#cor-rfl2-flow-variations) により、第一式に現れる[Christoffel 係数](../../GEO/GEO13/index.md#def-geo13-christoffel) $\Gamma^b_{ij}$ の時間変分は

$$
\partial_t\Gamma^b_{ij}
=-g^{ba}(\nabla_i H_{ja}+\nabla_j H_{ia}-\nabla_a H_{ij}).
$$

従って $\partial_t\Gamma$ と $\nabla H$ は $\nabla\mathrm{Rm}$ の縮約の線形結合であり、動く枠の微分添字には $H$ が作用します。第二式では $\nabla\Delta B-\Delta\nabla B$ を二回の微分交換に分け、一方は $\nabla B$ への曲率の作用、他方は曲率と $B$ の積の微分になります。

帰納仮定を

$$
(D_t-\Delta)B_m=\sum_{i=0}^m B_i*B_{m-i}
$$

とします。左辺の次の階数は

$$
\begin{aligned}
(D_t-\Delta)B_{m+1}
={}&\nabla((D_t-\Delta)B_m)\\
&+[D_t,\nabla]B_m\\
&+(\nabla\Delta-\Delta\nabla)B_m .
\end{aligned}
$$

第一項を微分すると各 $i$ について $B_{i+1}*B_{m-i}$ と $B_i*B_{m-i+1}$ が出ます。第二・第三項は $B_0*B_{m+1}$ と $B_1*B_m$ の形です。いずれも階数の和は $m+1$ であり、有限線形結合をまとめれば帰納仮定の $m+1$ 版です。

従って $|(D_t-\Delta)B_m|\le C_{n,m}\sum_{i=0}^m|B_i||B_{m-i}|$ です。動く枠で $\partial_t|B_m|^2=2\langle D_t B_m,B_m\rangle$、計量両立性で $\Delta|B_m|^2=2\langle\Delta B_m,B_m\rangle+2|\nabla B_m|^2$ です。差を取り内積をノルムの積で抑えれば主張を得ます。
<!-- proof-end -->

$m=2$ を代入すると、定数を大きく取って

$$
LU_2\le-2U_3+C_{n,2}(|B_0|U_2+U_1\sqrt{U_2})
$$

となります。$i=0,2$ の項は曲率と二階微分の積、$i=1$ の項は一次微分同士の積です。$U_1\sqrt{U_2}$ を落としてはいけません。一次微分が抑えられる時空間領域を先に作れば、この項も制御できます。

## 3. 低階を既知として一階上へ進む

曲率上界を時空間で一定の定数 $0<k\le1$ とする領域で $u_j=U_j/k^2$ と置きます。これにより小さい曲率上界に比例する導関数評価を保持できます。低階の $u_j$ が一定の上界を持つ領域で、高階の $u_m$ を抑えます。

<a id="lem-rfl12-higher-product"></a>

<!-- formal-statement-start -->
> **補題（高階 Bernstein 積の不等式）**
>
> 滑らかな Ricci フローの領域で $0<k\le1$、整数 $m\ge1$、$u_j=|\nabla^j\mathrm{Rm}|^2/k^2$ とする。定数 $b\ge1$ があり、$0\le j<m$ について $u_j\le b$ と仮定する。
>
> $k,b$ は時空間で一定とする。$A=32b$、$F=(A+u_{m-1})u_m$ と置くと、$n,m,b$ のみで決まる正定数 $c,C$ が存在して

$$
LF\le -cF^2+C,\qquad
Au_m\le F\le(A+b)u_m
$$

> が成立する。ここで $L=\partial_t-\Delta$ である。
<!-- formal-statement-end -->

### 証明の見取り図

低階の発展式の $-2u_m$ を $u_m$ 倍して負の二次項を作ります。積の微分で現れる勾配の交差項は、次の階数の負の項と二次項に分配して吸収します。

<!-- proof-start -->
### 証明

[高階曲率微分の発展不等式](#prop-rfl12-higher-evolution) を $k^2$ で割ると

$$
Lu_j\le-2u_{j+1}
+C_{n,j}k\sqrt{u_j}\sum_{i=0}^j\sqrt{u_i u_{j-i}}.
$$

$j=m-1$ なら全ての $u_i$ が $b$ 以下であり、$k\le1$ なので $Lu_{m-1}\le-2u_m+C_0$ です。$j=m$ では両端の項が $2\sqrt{u_0}u_m$、内側の各項が高々 $b\sqrt{u_m}$ です。$\sqrt{x}\le(1+x)/2$ ($x\ge0$) を用いれば

$$
Lu_m\le-2u_{m+1}+C_1(1+u_m).
$$

$m=1$ では内側の和は空であり、同じ上界を使えます。

[計量両立性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility) から、各正規直交方向 $e_a$ で

$$
\nabla_a u_j=2k^{-2}\langle \nabla_a B_j,B_j\rangle.
$$

内積をノルムの積で抑えて $a$ について二乗和を取ると

$$
|\nabla u_j|^2\le4k^{-4}|B_j|^2|B_{j+1}|^2
=4u_j u_{j+1}.
$$

従って $|\nabla u_j|\le2\sqrt{u_j u_{j+1}}$ です。積の熱演算は

$$
LF=(A+u_{m-1})Lu_m+u_mLu_{m-1}
-2\langle\nabla u_{m-1},\nabla u_m\rangle.
$$

交差項の絶対値は $8\sqrt b\,u_m\sqrt{u_{m+1}}$ 以下です。平方の非負性

$$
(\sqrt A\sqrt{u_{m+1}}-4\sqrt b\,u_m/\sqrt A)^2\ge0
$$

から

$$
8\sqrt b\,u_m\sqrt{u_{m+1}}
\le A u_{m+1}+(16b/A)u_m^2
$$

を得ます。代入すると $A=32b$ より

$$
LF\le -A u_{m+1}-\tfrac32 u_m^2
+C_1(A+b)(1+u_m)+C_0u_m.
$$

$P=C_1(A+b)+C_0$ とし、$P u_m\le u_m^2/2+P^2/2$ を使うと

$$
LF\le-u_m^2+C_1(A+b)+P^2/2.
$$

$A\le A+u_{m-1}\le A+b$ なので $u_m^2\ge F^2/(A+b)^2$ です。従って $c=(A+b)^{-2}$ と取れます。
<!-- proof-end -->

例えば $b=4$ のとき $A=128$、$16b/A=1/2$ です。低階上界が大きくても $A$ を比例して選べば二次項は常に負のままです。

## 4. 完備な多様体で最大値を取る

各時刻の [Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance) を $d_t$ と書きます。ここで [距離完備性](../../GEO/GEO15/index.md#def-geo15-metric-complete) とは各時刻を固定した距離に関して Cauchy 列が多様体内の点へ収束することです。閉多様体での最大値の存在をそのまま非コンパクトな場合に使うことはできません。例えば実直線上の $x^2/(1+x^2)$ は上限1を持ちますが最大値を取りません。そこで距離球で空間を制限します。

<a id="lem-rfl12-compact-balls"></a>

<!-- formal-statement-start -->
> **補題（完備な計量族の動く距離球のコンパクト包含）**
>
> 境界のない連結多様体上の滑らかな計量族 $g(t)$ をコンパクト時間区間 $[a,b]$ で考え、各時刻の距離 $d_t$ に関して完備とする。点 $p$ と半径 $r>0$ を固定する。
>
> 全時刻の閉距離球 $\{x:d_t(p,x)\le r\}$ を含む一つのコンパクト集合が存在する。また $(x,t)\mapsto d_t(p,x)$ は連続である。
<!-- formal-statement-end -->

### 証明の見取り図

各時刻で半径の大きなコンパクト球を取り、近い時刻ではその球内の長さが急に縮まないことを使います。全多様体上で計量を一様比較する必要はありません。

<!-- proof-start -->
### 証明

時刻 $t_0$ を固定します。[Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により閉球 $Q=\{d_{t_0}(p,x)\le2r\}$ はコンパクトです。滑らかさとコンパクト性から近い時刻では $Q$ 上で

$$
g(t)\ge g(t_0)/2
$$

が成立します。この不等式は $Q$ 上の全ての接ベクトル $v$ について $g(t)(v,v)\ge g(t_0)(v,v)/2$ という意味です。実際、$g(t_0)$ で単位長の接ベクトル全体はコンパクトな $Q$ 上でコンパクトであり、そこで $g(t)(v,v)$ は $t=t_0$ で1です。連続性により一様に $1/2$ 以上となり、任意の $v$ へは二次の斉次性で戻せます。

中心から $Q$ の外へ至る曲線 $\gamma$ の最初の境界到達までの部分は $g(t_0)$ 長が $2r$ 以上です。曲線パラメータを $v$ として速度 $\gamma'(v)=d\gamma/dv$ に計量比較を適用します（計量の時刻 $t$ は固定）。[曲線長の定義](../../GEO/GEO12/index.md#def-geo12-length-energy) に従ってその部分の長さを積分すると

$$
\int|\gamma'(v)|_{g(t)}\,dv
\ge\frac1{\sqrt2}\int|\gamma'(v)|_{g(t_0)}\,dv
\ge\sqrt2 r.
$$

従って時刻 $t$ の距離が $r$ 以下の点は $Q$ に含まれます。

このような時刻近傍が $[a,b]$ を覆います。有限部分被覆に対応する有限個の $Q$ の和集合を取ればコンパクト包含が成立します。

距離の連続性には、点 $x_0$ を固定して $r$ を $d_{t_0}(p,x_0)+2$ より大きく取ります。$x_0$ の小さい座標近傍で $d_t(x,x_0)$ は座標直線の長さ以下であり、滑らかさから座標近傍の小さな閉球上で計量行列の二次形式は $C^2$ 倍の Euclid 計量以下です。座標直線の速度は一定の座標差なので、その長さを積分すれば一様に $C|x-x_0|$ 以下です。ここで右辺は座標差の Euclid ノルムです。

$t$ を $t_0$ に近付けると、上の $Q$ 上で任意の $0<\epsilon<1/2$ に対して

$$
(1-\epsilon)g(t_0)\le g(t)\le(1+\epsilon)g(t_0)
$$

が成立します。[Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) で得る時刻 $t_0$ の最短測地線を時刻 $t$ の計量で測れば、十分近い時刻では

$$
d_t(p,x_0)\le\sqrt{1+\epsilon}\,d_{t_0}(p,x_0)<r
$$

です。

時刻 $t$ の最短測地線は途中で $Q$ の外へ出ると長さが $\sqrt2 r>r$ となるため $Q$ 内にあります。その曲線を時刻 $t_0$ の計量で測れば

$$
d_t(p,x_0)\ge\sqrt{1-\epsilon}\,d_{t_0}(p,x_0)
$$

です。両側から挟み、三角不等式で $x$ の変化も合わせると連続性を得ます。
<!-- proof-end -->

例えば静止した Euclid 空間では $d_t(p,x)=|x-p|$ です。Cauchy 列は Euclid 空間内に収束するので各時刻で完備であり、全時刻の閉球は同じ閉有界球です。逆に開区間 $(0,1)$ の Euclid 計量では $1/(j+2)$（$j\ge1$）が Cauchy 列ですが、その極限0は区間に属しません。中心 $1/2$ の半径1の距離球が全区間となり、この列は区間内で収束する部分列を持たないので、空間内のコンパクト集合に含めることはできません。完備性を落とすとこの最大値確保の機構が失われます。

## 5. 時間と空間を狭める帰納法

各階数で一つ前の評価を使うには、空間の球を小さくし、時間の始点を遅らせます。各段で初期導関数の値を知らなくても済むように、経過時間を掛けます。

<a id="thm-rfl12-shi-local-higher"></a>

<!-- formal-statement-start -->
> **定理（Shi の高階局所導関数評価）**
>
> 境界のない連結 $n$ 次元多様体上の滑らかな非正規化 Ricci フロー $g(t)$ を $0\le t\le T$ で考え、各時刻の計量は完備とする。固定した点 $p$、半径 $r>0$、定数 $K>0$ について、全時刻の開球 $d_t(p,x)<r$ で $|\mathrm{Rm}|\le K$ と仮定する。
>
> 各整数 $m\ge1$ に対して次元と階数だけに依存する定数 $C_{n,m}$ が存在し、$0<t\le T$、$d_t(p,x)\le r/2$ で

$$
|\nabla^m\mathrm{Rm}(x,t)|
\le C_{n,m}K(1/t+K+r^{-2})^{m/2}
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

目標時刻付近を放物スケール変換して、時間区間と外側半径を1にします。正規化された曲率上界で微分量を割り、低階の上界が分かる領域にだけ切り落とし関数を置きます。各段で高階 Bernstein 積を最大点に適用します。

<!-- proof-start -->
### 証明

まず $s$ をフローの時刻とし、$0\le s\le1$、$d_s(p,x)<1$ で $|\mathrm{Rm}|\le k\le1$ ($k>0$) とします。$u_j=|\nabla^j\mathrm{Rm}|^2/k^2$ と置きます。整数 $j\ge0$ に対して

$$
a_j=1-2^{-j},\qquad R_j=\tfrac12+2^{-j-1}
$$

とします。$a_0=0$、$R_0=1$、$a_j$ は増加し、$R_j$ は減少します。

全ての $0\le i\le j$ に対して $s\in[a_j,1]$、$d_s(p,x)<R_j$ で $u_i\le b_j$ となる次元・階数定数 $b_j\ge1$ を帰納的に作ります。$j=0$ は $u_0\le1$ です。$j=m-1$ まで成立するとし、$a=a_{m-1}$、$R=R_{m-1}$、$R'=R_m$、$b=b_{m-1}$ とします。

まず [前講の切り落とし関数](../RFL11/index.md#def-rfl11-local-cutoff) を構成します。$\psi(z)$ を $z\le0$ で1、$z\ge1$ で0、その間で $1-10z^3+15z^4-6z^5$ とし、$\chi=\psi^2$ とします。プライムは引数 $z$ による常微分です。$0<z<1$ では

$$
\psi'=-30z^2(1-z)^2,\qquad
\psi''=-60z(1-z)(1-2z).
$$

端点で値はそれぞれ1と0、両方の導関数は0となるため、外側の定数関数と二階まで連続に接続します。$0\le\chi\le1$、$\chi'\le0$、$\chi''$ は有界で $\chi>0$ の所で $(\chi')^2/\chi=4(\psi')^2$ は有界です。

$$
\phi(x,s)=\chi\left(\frac{d_s(p,x)-R'}{R-R'}\right).
$$

距離球の内側 $d_s<R'$ では一定1、外側 $d_s\ge R$ では0です。[動く距離球のコンパクト包含](#lem-rfl12-compact-balls) により $\phi$ は連続で全時刻の台を一つのコンパクト集合に収められます。

$R'\le\ell=d_s(p,x)<R$ では完備性と [Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により最短測地線が存在し、途中も半径 $R$ の球内です。

[動く距離の滑らかな上側評価](../RFL11/index.md#lem-rfl11-distance-support) の証明は、一本の最短測地線の固定時刻での指数写像とエネルギー変分だけを使っています。閉多様体という前提のうち最短測地線の存在がここでも満たされるので、同じ曲線族を選べます。

接点の時刻を $s_0$、点を $q$ と書きます。長さ $\ell$ の単位速最短測地線 $\gamma:[0,\ell]\to M$ の速度を $\gamma'(v)=d\gamma/dv$ とし、曲線に沿い、$g(s_0)$ で $E_1=\gamma'$ とする [平行移動](../../GEO/GEO13/index.md#def-geo13-parallel-transport) の正規直交枠 $E_i$ を取ります。

終点は $g(s_0)$ の [正規座標](../../GEO/GEO14/index.md#def-geo14-normal-coordinates) で

$$
x=\exp_q\left(\sum_i z_i E_i(\ell)\right)
$$

と表示します。曲線パラメータ $v$ に対して曲線を

$$
\gamma_z(v)=\exp_{\gamma(v)}\left(\frac v\ell\sum_i z_i E_i(v)\right)
$$

と変形します。[指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) は $g(s_0)$ で固定し、$v$ による速度を使って

$$
\mathcal E(z,s)=\frac12\int_0^\ell|\partial_v\gamma_z(v)|_{g(s)}^2\,dv,
\qquad \rho(x,s)=\sqrt{2\ell\mathcal E(z,s)}
$$

と置きます。[前講のエネルギーによる距離上界](../RFL11/index.md#lem-rfl11-distance-support) と同じく、曲線長の二乗は $2\ell\mathcal E$ 以下であり、基準の単位速最短測地線では $\mathcal E(0,s_0)=\ell/2$ です。従って $\rho\ge d_s(p,x)$、接点では等号です。ここで $\partial_s$ は曲線を固定して計量を微分し、空間微分は $s=s_0$ を固定して終点座標 $z_i$ を動かします。

前講で行ったエネルギーの一階・二階微分の計算は曲線のコンパクトな像の近傍で成立し、

$$
|\nabla\rho|=1,\quad
\partial_s\rho\ge-nk\ell,\quad
\Delta\rho\le(n-1)(1/\ell+k\ell/3)
$$

を与えます。これは切断点でも成立する上側支持関数です。$R'\ge1/2$、$R\le1$、$k\le1$ より $L\rho\ge-C_n$ です。

$\phi_{\rm loc}=\chi((\rho-R')/(R-R'))$ は減少関数による合成なので下側支持関数です。$\delta=R-R'>0$、$\eta=(\rho-R')/\delta$ と書きます。連鎖律で $\partial_s\phi_{\rm loc}=\chi'(\eta)\partial_s\rho/\delta$ となり、空間勾配は $\chi'(\eta)\nabla\rho/\delta$ です。さらに空間微分をもう一度取って縮約すると

$$
\Delta\phi_{\rm loc}
=\frac{\chi''(\eta)}{\delta^2}|\nabla\rho|^2
+\frac{\chi'(\eta)}{\delta}\Delta\rho.
$$

従って接点で

$$
\frac{|\nabla\phi_{\rm loc}|^2}{\phi_{\rm loc}}
=\frac{(\chi')^2}{\delta^2\chi}\le C\delta^{-2},
$$

$$
L\phi_{\rm loc}
=\frac{\chi'}{\delta}L\rho
-\frac{\chi''}{\delta^2}|\nabla\rho|^2
\le C_n(\delta^{-1}+\delta^{-2}).
$$

内側の一定領域では微分は0です。これで [切り落とし関数の定義](../RFL11/index.md#def-rfl11-local-cutoff) の条件が全て確認できました。連続性と値域は $\phi$ の構成から従い、正の各点では近傍で元の関数以下かつ接点で等しい下側支持関数があり、空間二階・時間一階の微分条件を満たします。両上界を満たす定数 $D$ は $n,m$ のみから選べます。

[高階 Bernstein 積の不等式](#lem-rfl12-higher-product) を $u_0,\ldots,u_{m-1}\le b$ の領域 $\phi>0$ に適用します。関数

$$
F=(32b+u_{m-1})u_m
$$

は全多様体で定義され、ここでは $LF\le-cF^2+C$ です。

$J=(s-a)\phi F$ を $[a,1]$ 上で考えます。コンパクトな台の外では0なので、正の最大値が存在すれば $(q,\tau)$ に達します。その点では

$$
\tau>a,\qquad \phi>0,\qquad F>0
$$

です。下側支持関数に置き換えた $J_{\rm loc}$ も同じ点で局所最大値を取ります。

以下はその接点での計算で $\phi_{\rm loc}$ を $\phi$ と略記します。$h=\tau-a>0$ とすると、空間勾配は

$$
0=\nabla J_{\rm loc}=h(\phi\nabla F+F\nabla\phi)
$$

なので、$h,\phi>0$ を使って $\nabla F=-F\nabla\phi/\phi$ です。時間の左微分は非負、空間 Laplace 作用素は非正です。従って交差項は

$$
-2h\langle\nabla\phi,\nabla F\rangle
=2hF|\nabla\phi|^2/\phi\le2hDF
$$

となり、

$$
\begin{aligned}
0\le LJ_{\rm loc}
&=\phi F+h\phi LF+hF L\phi
-2h\langle\nabla\phi,\nabla F\rangle\\
&\le\phi F+h\phi(-cF^2+C)+3hDF .
\end{aligned}
$$

両辺に正の $h\phi$ を掛けると

$$
0\le J(\phi+3hD)-cJ^2+Ch^2\phi^2.
$$

$0<h\le1$、$0<\phi\le1$ なので

$$
cJ^2\le(1+3D)J+C.
$$

従って正の二次方程式の根から

$$
J\le H_*=\frac{1+3D+\sqrt{(1+3D)^2+4cC}}{2c}.
$$

最大値が0なら同じ上界が成立します。$s\ge a_m$、$d_s\le R'$ で $\phi=1$、$s-a\ge a_m-a=2^{-m}$ なので

$$
u_m\le F/(32b)\le 2^m H_* /(32b).
$$

$b_m=\max(b,2^mH_* /(32b))$ とすれば帰納が閉じます。特に $s=1$、距離 $1/2$ 以下で $|\nabla^m\mathrm{Rm}|\le\sqrt{b_m}k$ です。

一般の場合、評価したい時刻を $t>0$ として $\lambda=1/t+K+r^{-2}$ と置きます。$\lambda^{-1}\le t$ なので新しい流れ

$$
\widehat g(s)=\lambda g(t-\lambda^{-1}+s/\lambda),\quad 0\le s\le1
$$

が定義できます。ハットは新しい計量で測る量を表します。元の時刻を $t'=t-\lambda^{-1}+s/\lambda$ と書けば $dt'/ds=1/\lambda$ なので $\partial_s\widehat g=\partial_{t'}g$ です。

[放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) によりこれも Ricci フローで、距離は $\sqrt\lambda$ 倍、曲率ノルムは $\lambda^{-1}$ 倍です。元の半径 $r$ は $\sqrt\lambda r\ge1$ になるため半径1の球で上界 $k=K/\lambda\in(0,1]$ が成立します。

正規化後の計量は各時刻で完備です（距離が正の定数倍になるだけなので Cauchy 列と収束は変わりません）。ただし正規化評価の内球半径 $1/2$ が元の半径 $r/2$ を覆うとは限りません。

任意の目標点 $x$ ($d_t(p,x)\le r/2$) を評価するため、中心は $p$ のまま、正規化した半径 $\widehat r=\sqrt\lambda r\ge1$ に対して上の帰納を半径 $R_j\widehat r$ で実行します。

距離の上側評価での時間下界に $\ell$ が現れるので、切り落としの幅も $\delta\widehat r$ へ変えます。実際 $R'\widehat r\le\ell\le R\widehat r$ で

$$
L\rho\ge-C_n(\widehat r+\widehat r^{-1}),
$$

$$
L\phi_{\rm loc}\le C_n\delta^{-1}(1+\widehat r^{-2})
+C\delta^{-2}\widehat r^{-2}.
$$

勾配商も $C\delta^{-2}\widehat r^{-2}$ 以下です。従って $\widehat r\ge1$ から同じ $n,m$ のみの定数 $D$ が使えます。帰納はそのまま成立し、$\widehat d_1(p,x)\le\widehat r/2$ の全ての点で $|\widehat\nabla^m\widehat{\mathrm{Rm}}|\le C_{n,m}k$ です。

固定した元の時刻 $t$ で [曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) を適用します。正の定数倍は距離を一定倍率で変えるだけなので完備性を保ちます。定数倍計量では接続が不変であり、$4+m$ 共変テンソルの $\nabla^m\mathrm{Rm}$ の成分は $\lambda$ 倍です。ノルム二乗には逆計量が $4+m$ 個あるため倍率は $\lambda^2\lambda^{-(4+m)}=\lambda^{-2-m}$ です。よって

$$
|\nabla^m\mathrm{Rm}(x,t)|
\le \lambda^{1+m/2} C_{n,m}K/\lambda
=C_{n,m}K\lambda^{m/2}.
$$

これが結論です。
<!-- proof-end -->

例えば $K=2$、$r=1$、$t=1/4$ では $\lambda=7$ です。二階の上界は $14C_{n,2}$、三階は $2\cdot7^{3/2}C_{n,3}$ となります。階数が増えるたびに時間・空間尺度の負担が増えることが分かります。

## 6. 全空間に曲率上界がある場合

局所評価では曲率の上界を球の外に仮定しません。全空間で上界が分かるなら半径を無限に大きくできます。

<a id="cor-rfl12-shi-global-higher"></a>

<!-- formal-statement-start -->
> **系（Shi の高階大域導関数評価）**
>
> 境界のない連結多様体上の滑らかな Ricci フロー $g(t)$ を $[0,T]$ で考え、各時刻の計量が完備、全時空間で $|\mathrm{Rm}|\le K$ ($K>0$) とする。整数 $m\ge1$ に対し、全点かつ $0<t\le T$ で

$$
|\nabla^m\mathrm{Rm}|
\le C_{n,m}K(1/t+K)^{m/2}
$$

> が成立する。特に $Kt\le1$ では

$$
|\nabla^m\mathrm{Rm}|\le C'_{n,m}K t^{-m/2}.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

点 $x$ を中心に任意の半径 $r$ を選び、[Shi の高階局所導関数評価](#thm-rfl12-shi-local-higher) を適用します。曲率上界は球内で全時刻成立し、中心点は距離0なので評価対象です。定数は $r$ に依存しないため $r\to\infty$ とすると第一式です。$Kt\le1$ なら $K\le1/t$ なので $(1/t+K)^{m/2}\le 2^{m/2}t^{-m/2}$ です。定数に $2^{m/2}$ を吸収します。
<!-- proof-end -->

定曲率解では [定曲率空間の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) により $\mathrm{Rm}$ が空間的に一定の係数と計量の積で表され、$\nabla g=0$ なので全ての正階微分が0です。上界は等号を要求しません。曲率が全領域で0の場合も全導関数が0であり、$K>0$ として割る操作は必要ありません。

## 7. 演習

<a id="ex-rfl12-a01"></a>

### RFL12-A01 熱方程式の時間指数
- Level: A

$t>0$ で $N^4e^{-N^2t}$ ($N>0$) の最大値を求めよ。

<!-- solution-start -->
$t>0$ を固定して $N$ について微分します。対数を取ると $4\log N-N^2t$ であり、その導関数は $4/N-2Nt$ です。$N^2=2/t$ を境に正から負に変わり、両端では元の関数は0に収束するのでここが最大です。代入して $(2/t)^2e^{-2}=4/(e^2t^2)$。四階の時間指数は $-4/2=-2$ です。
<!-- solution-end -->

<a id="ex-rfl12-a02"></a>

### RFL12-A02 三階の積
- Level: A

[高階曲率微分の発展不等式](#prop-rfl12-higher-evolution) の $m=3$ の和を展開せよ。

<!-- solution-start -->
$i=0,1,2,3$ で順に $\sqrt{U_0U_3},\sqrt{U_1U_2},\sqrt{U_2U_1},\sqrt{U_3U_0}$ です。従って

$$
LU_3\le-2U_4+
2C_{n,3}(\sqrt{U_0}U_3+\sqrt{U_1U_2U_3}).
$$

一次と二次の積は低階の評価を使って抑えられます。
<!-- solution-end -->

<a id="ex-rfl12-a03"></a>

### RFL12-A03 放物スケールの四階
- Level: A

完備な Riemann 計量を4倍するとき四階曲率微分のノルムとノルム二乗は何倍か。

<!-- solution-start -->
固定時刻で [曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) を適用します。接続は不変、曲率の4共変成分は4倍なので四階微分も成分は4倍です。8共変テンソルのノルム二乗は逆計量8個で縮約するため $4^2 4^{-8}=4^{-6}=1/4096$ 倍。ノルムはその平方根 $1/64$ 倍です。
<!-- solution-end -->

<a id="ex-rfl12-a04"></a>

### RFL12-A04 帰納の領域
- Level: A

$a_j=1-2^{-j}$、$R_j=1/2+2^{-j-1}$ について $j=1,2,3$ の値を求め、各段の時間差と半径差を一般式で示せ。

<!-- solution-start -->
順に $(a_1,R_1)=(1/2,3/4)$、$(a_2,R_2)=(3/4,5/8)$、$(a_3,R_3)=(7/8,9/16)$ です。一般に

$$
a_j-a_{j-1}=2^{-(j-1)}-2^{-j}=2^{-j},
$$

$$
R_{j-1}-R_j=2^{-j}-2^{-j-1}=2^{-j-1}.
$$

どちらも正なので、時間重みは内側で正の下界を持ち、空間の切り落としにも正の幅があります。
<!-- solution-end -->

<a id="ex-rfl12-b01"></a>

### RFL12-B01 二階の交差項
- Level: B

$u_0,u_1\le3$、$F=(96+u_1)u_2$ とする。勾配交差項を $96u_3+u_2^2/2$ 以下に抑え、$u_3$ と $u_2^2$ の残る係数を求めよ。

<!-- solution-start -->
第3節の [高階 Bernstein 積の不等式](#lem-rfl12-higher-product) の証明と同じ計量両立性の計算から $|\nabla u_1|\le2\sqrt{u_1u_2}$、$|\nabla u_2|\le2\sqrt{u_2u_3}$ です。従って交差項は高々 $8\sqrt3 u_2\sqrt{u_3}$。非負な平方

$$
(\sqrt{96}\sqrt{u_3}-4\sqrt3 u_2/\sqrt{96})^2
$$

を展開すれば、交差項は $96u_3+(48/96)u_2^2$ 以下です。発展式の元の負の項は $-2(96+u_1)u_3-2u_2^2$ なので足すと $-(96+2u_1)u_3-3u_2^2/2$ となります。これが [高階 Bernstein 積の不等式](#lem-rfl12-higher-product) の負の二次項の起源です。
<!-- solution-end -->

<a id="ex-rfl12-b02"></a>

### RFL12-B02 最大点での二次不等式
- Level: B

$LF\le-2F^2+5$、切り落とし関数の二つの微分上界は $D=1$ とする。経過時間 $h\in[0,1]$ で $J=h\phi F$ の正の最大値の上界を求めよ。

<!-- solution-start -->
[Shi の高階局所導関数評価](#thm-rfl12-shi-local-higher) の証明と同じく、正の最大点では $h,\phi,F>0$ で、$0=h(\phi\nabla F+F\nabla\phi)$ です。よって $\nabla F=-F\nabla\phi/\phi$ なので交差項は $2hF|\nabla\phi|^2/\phi\le2hF$。$L\phi$ の項は $hF$ 以下です。よって

$$
0\le\phi F+h\phi(-2F^2+5)+3hF.
$$

正の $h\phi$ を掛け、$J=h\phi F$ を代入すると

$$
2J^2\le(\phi+3h)J+5h^2\phi^2\le4J+5.
$$

二次方程式 $2J^2-4J-5=0$ の正の根は $(4+\sqrt{56})/4=1+\sqrt{14}/2$ なので $J$ はこれ以下です。
<!-- solution-end -->

<a id="ex-rfl12-b03"></a>

### RFL12-B03 完備性と時間依存球
- Level: B

各時刻で完備な滑らかな計量族を考える。時刻 $t_0$ の閉球の半径が $3r$ で、その球内で $g(t)\ge g(t_0)/4$ が近い時刻に成立するとする。時刻 $t$ の半径 $r$ の閉球がこの集合に含まれる理由を述べよ。全空間で計量比較が必要か。

<!-- solution-start -->
[Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により $t_0$ の閉球はコンパクトです。中心から外へ至る任意の曲線は最初の境界到達まで $t_0$ で $3r$ 以上の長さを持ちます。計量の比較を速度ノルムへ適用すると $|\gamma'|_{g(t)}\ge|\gamma'|_{g(t_0)}/2$ なので、その部分の長さは $3r/2>r$ です。従って外側への距離も $3r/2$ 以上であり、半径 $r$ の閉球は内部にあります。比較が必要なのは最初の境界到達までなので全空間での比較は不要です。これが [コンパクト包含の補題](#lem-rfl12-compact-balls) の機構です。
<!-- solution-end -->

<a id="ex-rfl12-b04"></a>

### RFL12-B04 正規化した半径
- Level: B

$K=1$、$r=10$、$t=1$ とする。$\lambda=1/t+K+r^{-2}$ を求め、正規化した半径1の内球の評価だけで元の半径5を覆えるか検討せよ。

<!-- solution-start -->
$\lambda=1+1+0.01=2.01$ です。半径は $\sqrt{2.01}$ 倍なので元の半径5は正規化後 $5\sqrt{2.01}>5$ です。

正規化した半径1の内球は半径 $1/2$ しかなく、元の半径では $1/(2\sqrt{2.01})<1/2$ です。従って覆えません。

[Shi の高階局所導関数評価](#thm-rfl12-shi-local-higher) の証明のように正規化した外側半径を $\widehat r=10\sqrt{2.01}$ として、内側半径もその半分に取る必要があります。

切り落としの幅を $\delta\widehat r$ とすると勾配商は $\widehat r^{-2}$ 倍になり、距離の時間微分の $\widehat r$ の因子も相殺できます。
<!-- solution-end -->

<a id="ex-rfl12-c01"></a>

### RFL12-C01 正時刻以降の一様評価
- Level: C

完備 Ricci フロー $g(t)$ ($0\le t\le T$) で全空間・全時刻の曲率ノルムが $K>0$ 以下とする。$0<\epsilon<T$ を固定し、$t\in[\epsilon,T]$ における任意の高階曲率微分の一様上界を導け。さらに $\epsilon$ を0に送る操作が一般に初期導関数の上界を与えない理由を述べよ。

<!-- solution-start -->
点 $x$ と時刻 $t\in[\epsilon,T]$ を任意に選びます。[Shi の高階大域導関数評価](#cor-rfl12-shi-global-higher) の仮定は、各時刻の完備性と全時空間での上界 $K$ によって満たされます。整数 $m\ge1$ を固定すると

$$
|\nabla^m\mathrm{Rm}(x,t)|\le C_{n,m}K(1/t+K)^{m/2}.
$$

$t\ge\epsilon$ から $1/t\le1/\epsilon$ なので

$$
\sup_{x,\ \epsilon\le t\le T}|\nabla^m\mathrm{Rm}(x,t)|
\le C_{n,m}K(1/\epsilon+K)^{m/2}.
$$

この定数は点と時刻、初期導関数に依存しません。しかし $m\ge1$ では $\epsilon\downarrow0$ とともに右辺は発散します。時間重みは始点で0となって初期導関数を消す一方、正時刻で割ると時間の負のべきが生じます。従ってこの論証だけから時刻0の導関数を一様に評価することはできません。なお曲率上界を最終時刻だけに課しても途中の最大点での発展不等式を制御できないため、この定理の仮定を満たしません。
<!-- solution-end -->

## 8. 次講への接続

曲率が有界である限り、任意の正時刻以降で曲率の全ての空間微分が抑えられます。次講では、この正則性を計量の極限の構成にどう使うか、有限時間特異点に曲率の発散が必要となる理由を学びます。

参考文献：[Topping, Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/)、[Chow–Knopf, The Ricci Flow: An Introduction](https://doi.org/10.1090/surv/110)。本講の高階評価は[前講の交換計算](../RFL11/index.md#prop-rfl11-norm-evolution) と [動く距離の滑らかな上側評価](../RFL11/index.md#lem-rfl11-distance-support) から導出しました。
