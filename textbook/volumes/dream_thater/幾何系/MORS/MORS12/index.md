# MORS12 Morse 複体・Morse–Smale 横断性・境界の二乗零

ハンドルの相殺では、隣接する指数の臨界点を結ぶ下降軌道の個数が重要でした。今回は、相殺できるかどうかだけでなく、すべての臨界点と軌道の情報を整数係数の鎖群にまとめます。[特異鎖の二重境界の消滅](../../ATOP/ATOP16/index.md#thm-atop16-singular-boundary-square)では面を二度取る順序が逆の符号を生みました。Morse 理論では、二つの軌道をつないだものが一次元の軌道空間の両端に現れることから、対応する消滅が起こります。

## 1. 下降軌道の出発点と到着点

以下、$M$ はコンパクトで境界のない滑らかな $n$ 次元多様体、$f:M\to\mathbb R$ は [Morse 関数](../MORS6/index.md#def-mors6-morse-function) とします。臨界点 $p$ の指数 $\lambda(p)$ は、[臨界点における Hessian](../MORS6/index.md#def-mors6-critical-hessian) が負定値になる線形部分空間の最大次元です。[非退化臨界点の孤立性](../MORS6/index.md#prop-mors6-isolated)と臨界点集合の閉性、コンパクト性により、臨界点は有限個です。

[Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) $g$ を選び、[勾配](../../GEO/GEO12/index.md#def-geo12-gradient)の逆向きの場を取ります。

$$
X=-\operatorname{grad}_g f,\qquad \phi_t(x)=\Phi(t,x).
$$

$\Phi$ は時刻と初期点を引数とする流れ、$\phi_t$ は時刻を固定した写像です。初期点 $x$ を固定したときの速度は

$$
\frac{d}{dt}\phi_t(x)=\frac{\partial\Phi}{\partial t}(t,x)=X_{\phi_t(x)}
$$

です。以下、軌道の座標に付けたプライムは時刻による常微分を表します。[最大流](../../GEO/GEO5/index.md#thm-geo5-maximal-flow)の局所存在時間をコンパクト性により一様に取って繰り返し合成すれば、すべての実数時刻で流れが定義されます。

臨界点を通らない軌道の関数値は減少します。実際、まず [多様体上の連鎖律](../../GEO/GEO2/index.md#thm-geo2-composition-differential) を曲線に適用し、次に [勾配の定義](../../GEO/GEO12/index.md#def-geo12-gradient) に代入します。

$$
\frac{d}{dt}f(\phi_t(x))=df_{\phi_t(x)}(X_{\phi_t(x)})
=-|\operatorname{grad}_g f(\phi_t(x))|_g^2<0.
$$

二つの異なる臨界点を結ぶ軌道があれば、出発点の値は到着点の値より大きくなります。

各臨界点に対して、未来にそこへ近づく点と過去にそこから出てきた点を集めます。

<a id="def-mors12-stable-unstable"></a>

<!-- formal-statement-start -->
> **定義（安定多様体と不安定多様体）**
> コンパクトな境界のない滑らかな多様体上の Morse 関数の負勾配流を $\phi_t$ とし、臨界点を $p$ とする。次の集合をそれぞれ安定多様体、不安定多様体とする。

$$
W^s(p)=\{x:\lim_{t\to+\infty}\phi_t(x)=p\},
$$

$$
W^u(p)=\{x:\lim_{t\to-\infty}\phi_t(x)=p\}.
$$

<!-- formal-statement-end -->

<!-- definition-example-start: def-mors12-stable-unstable -->
**定義の確認**

[Morse 補題](../MORS6/index.md#thm-mors6-morse-lemma) による座標 $u\in\mathbb R^{\lambda(p)}$、$v\in\mathbb R^{n-\lambda(p)}$ で、局所模型 $f=f(p)-|u|^2+|v|^2$ を考えます。ここでノルムは Euclid ノルムです。この例では座標上の計量行列を $G=2I_n$ と選びます。[Riemannian 勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate) により、座標偏微分を並べた列に $G^{-1}$ を掛けると勾配の成分になるので、

$$
X=-\frac12(-2u,2v)=(u,-v).
$$

従って積分曲線は $u'=u$、$v'=-v$ を満たします。積の微分から

$$
\frac{d}{dt}(e^{-t}u(t))=0,\qquad
\frac{d}{dt}(e^tv(t))=0.
$$

原点を中心とした座標近傍に留まる時刻では

$$
u(t)=e^t u(0),\qquad v(t)=e^{-t}v(0).
$$

原点を中心とする十分小さい積の開球を座標近傍に取ります。未来にこの近傍内に留まって原点に近づくには $u(0)=0$ が必要です。その条件なら $|v(t)|=e^{-t}|v(0)|$ は減少し、近傍内に留まって $v(t)\to0$ となります。

過去については $v(0)=0$ が必要で、その条件なら $|u(t)|=e^t|u(0)|$ は $t\to-\infty$ で減少して零に近づきます。

大域的に原点へ収束する軌道も、十分未来（または過去）にはこの近傍に留まるため、対応する局所円板を通ります。これらは局所的な安定・不安定円板で、次元はそれぞれ $n-\lambda(p)$ と $\lambda(p)$ です。大域的な集合ではこの円板の点を流れによって運びます。
<!-- definition-example-end -->

一般の計量でも同じ次元を持つ理由を調べます。平衡点とはベクトル場が零になる点です。平衡点での線形化 $L=dX_p$ は座標成分の一次微分が定める接空間の線形写像を指します。双曲型平衡点とは、線形化の固有値の実部がすべて非零の平衡点です。

座標で計量行列を $G(x)$、関数の一次偏微分を並べた列を $F(x)$ とすると、[勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate) から

$$
X(x)=-G(x)^{-1}F(x).
$$

$F(p)=0$ なので積の微分のうち $G^{-1}$ の微分を含む項は消えます。$H=(\partial_i\partial_j f(p))_{ij}$ を Hessian の行列として

$$
L=-G(p)^{-1}H,\qquad G(p)L=-H.
$$

任意の接ベクトル $a,b$ の座標成分に対して

$$
g_p(La,b)=-a^{\mathsf T}Hb=g_p(a,Lb)
$$

となるため、$L$ は計量に関して自己共役です（この等式が自己共役の条件です）。[非退化臨界点](../MORS6/index.md#def-mors6-nondegenerate) では $H$ は可逆で、$G(p)$ も正定値で可逆なので $L$ に零固有値はありません。

実内積に関する正規直交固有基底で $L$ の固有値を $\mu_i$、ベクトルの成分を $a_i$ とすると、Hessian の二次形式は

$$
B_p(a,a)=-g_p(La,a)=-\sum_{i=1}^n\mu_i a_i^2.
$$

負定値となる部分空間の最大次元は正の $\mu_i$ の個数です。実際、その固有空間上では負定値で、それより大きい部分空間は残りの固有空間と非零に交わります。従って指数が $\lambda$ なら $L$ の正固有値が $\lambda$ 個、負固有値が $n-\lambda$ 個です（重複度込み）。このような臨界点の近くでは、先ほどの局所模型と対応する滑らかな円板が存在します。

<a id="thm-mors12-stable-manifold"></a>

<!-- formal-statement-start -->
> **定理（Morse 負勾配流の安定多様体定理）**
> コンパクトな境界のない滑らかな $n$ 次元多様体の Morse 関数と滑らかな Riemann 計量を取る。負勾配流の臨界点 $p$ の指数を $\lambda$ とする。安定多様体と不安定多様体はそれぞれ次元 $n-\lambda$ と $\lambda$ の単射はめ込みの像であり、臨界点で負固有空間と正固有空間にそれぞれ接する。局所円板を流れで延長したものとして得られ、不安定多様体および安定多様体の法方向は向きを選べる。
<!-- formal-statement-end -->

双曲型平衡点の一般の安定多様体定理の負勾配流への適用です。安定・不安定の局所円板の存在と滑らかさには解析的な構成が必要なので本講では引用します（Schwarz, *Morse Homology* の安定・不安定多様体の議論）。向きについては、臨界点で不安定方向の向きを選び、局所円板の向きと安定円板の法方向の向きを決めます。流れは微分同相なのでこれらを延長できます。異なる時刻からの延長も、重なりでは[最大流の滑らかさと局所合成則](../../GEO/GEO5/index.md#thm-geo5-maximal-flow)と局所の向きの保存によって一致します。先ほどの線形模型では、局所円板は実際に座標軸の積として得られました。

## 2. 交叉を横断的にする

$p$ から $q$ へ向かう点は $W^u(p)\cap W^s(q)$ に入ります。ところが単に交わるだけでは、交叉がどの次元の空間になるか分かりません。[横断的な交叉](../MORS2/index.md#def-mors2-transverse-intersection)では二つの接空間の和が周囲の接空間全体になります。これをすべての臨界点の組に課します。

<a id="def-mors12-morse-smale"></a>

<!-- formal-statement-start -->
> **定義（Morse–Smale 条件）**
> コンパクトな境界のない滑らかな多様体 $M$ 上の Morse 関数 $f$ と Riemann 計量 $g$ の組が、すべての臨界点 $p,q$ と交点 $x\in W^u(p)\cap W^s(q)$ に対して

$$
T_xW^u(p)+T_xW^s(q)=T_xM
$$

> を満たすとき、この組は Morse–Smale 条件を満たすという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors12-morse-smale -->
**定義の確認**

円周を角度 $\theta$ で表し、関数と計量を次のように選びます。

$$
f(\theta)=\cos\theta,\qquad g=d\theta^2.
$$

一次微分 $df/d\theta=-\sin\theta$ が零になるのは最大点 $P=0$ と最小点 $Q=\pi$ だけです。[臨界点の Hessian](../MORS6/index.md#def-mors6-critical-hessian) は角度座標では二階微分を成分とする $1\times1$ 行列です。

$$
H_P=(-1),\qquad H_Q=(1).
$$

両方とも可逆で非退化、指数はそれぞれ1と0です。角度は $2\pi$ を法として扱い、各開弧では実数値の角度座標を選びます。[勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate) で計量行列が $(1)$ なので、負勾配方程式は

$$
\theta'=\frac{d\theta}{dt}=-\frac{df}{d\theta}=\sin\theta
$$

です。区間 $(0,\pi)$ では角度が増加し、$(\pi,2\pi)$ では減少します。単調性と有界性により両端の極限が存在し、極限で $\sin\theta$ が零でなければ速度が零から離れるので収束に反します。従って両区間の過去の極限は $P$、未来の極限は $Q$ です。

$W^u(P)=S^1\setminus\{Q\}$ と $W^s(Q)=S^1\setminus\{P\}$ は開集合です。両者の交点ではどちらの接空間も円周の接線全体です。$W^u(Q)=\{Q\}$ と $W^s(P)=\{P\}$ なので逆方向の交叉は空です。同一点の組では開集合の接空間と零空間との和が接線全体になります。これですべての組の条件が確認できました。
<!-- definition-example-end -->

一般の計量では横断性は自動的には成立しません。しかし固定した Morse 関数に対して計量を動かすことにより、横断性を実現できます。ここで一般的な選択とは、可算個の開稠密集合の共通部分を含む集合からの選択を指します。

<a id="thm-mors12-morse-smale-regularization"></a>

<!-- formal-statement-start -->
> **定理（Morse–Smale の正則化定理）**
> コンパクトな境界のない滑らかな多様体上の Morse 関数を固定する。滑らかな Riemann 計量の空間（滑らかな位相）において Morse–Smale 条件を満たす計量の集合は可算個の開稠密集合の共通部分を含む。特に条件を満たす計量が存在する。
<!-- formal-statement-end -->

滑らかな計量の空間は、コンパクトな $M$ 上の滑らかな対称二階共変テンソルの空間（全階の導関数の一様収束で定まる位相）の正定値な開部分集合です。この空間は Baire 空間なので可算個の開稠密集合の共通部分は稠密で、特に空ではありません。正則化の定理ではこの位相と流れの摂動を用います。

これは [パラメータ付き横断性](../MORS2/index.md#thm-mors2-parametric-transversality)の考えを流れの摂動へ拡張する結果で、有限次元の横断性を一度適用しただけでは証明できません。本講では正則化の解析的証明は引用し、以後は条件を満たす組を固定します（Schwarz, *Morse Homology* の Morse–Smale 条件の議論）。

## 3. 軌道の時刻の違いを取り除く

交点 $x$ と $\phi_s(x)$ は同じ道をたどります。出発時刻の選択だけが違う軌道を一つと数えるため、時間平行移動で同一視します。$p\ne q$ に対して次を定めます。

<a id="def-mors12-trajectory-space"></a>

<!-- formal-statement-start -->
> **定義（非パラメータ化下降軌道空間）**
> Morse–Smale 条件を満たす組の異なる臨界点 $p,q$ に対し、交叉内の点を同じ流れ上にあるとき同一視した集合

$$
\mathcal M(p,q)=(W^u(p)\cap W^s(q))/\mathbb R
$$

> を非パラメータ化下降軌道空間とする。ここで実数 $s$ の作用は $x\mapsto\phi_s(x)$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors12-trajectory-space -->
**定義の確認**

先ほどの円周では $W^u(P)\cap W^s(Q)$ は二つの開弧です。どちらの弧でも負勾配流は単調に進み、過去と未来で端点に近づきます。中間値の定理から各弧の任意の二点は有限の時間差で結ばれます。一方、臨界点を有限時間で通過することは解の一意性に反するので、異なる弧の点は同一視されません。従って $\mathcal M(P,Q)$ はちょうど二点です。
<!-- definition-example-end -->

<a id="thm-mors12-trajectory-dimension"></a>

<!-- formal-statement-start -->
> **定理（下降軌道空間の次元）**
> コンパクトな境界のない滑らかな $n$ 次元多様体上の Morse–Smale 組の異なる臨界点 $p,q$ について、$\mathcal M(p,q)$ が空でなければ滑らかな多様体であり、その次元は

$$
\dim\mathcal M(p,q)=\lambda(p)-\lambda(q)-1
$$

> である。従って指数の差が正でない場合は空である。
<!-- formal-statement-end -->

### 証明の見取り図

横断交叉の次元から、流れの方向に相当する一次元を引きます。商を抽象的に扱う代わりに、各軌道が一度だけ通過する等高線を使います。

<!-- proof-start -->
### 証明

交叉が空でなければ $f(p)>f(q)$ です。[Morse 負勾配流の安定多様体定理](#thm-mors12-stable-manifold) で両者の次元が決まります。[横断交叉の次元公式](../MORS2/index.md#thm-mors2-intersection-dimension)を適用すると、交叉 $I=W^u(p)\cap W^s(q)$ の局所次元は

$$
\lambda(p)+(n-\lambda(q))-n=\lambda(p)-\lambda(q)
$$

です。ここで安定・不安定多様体には単射はめ込みによる多様体構造を用います。交点の周りで両方のはめ込みの定義域を小さく取り、埋め込みとなる局所枝に上の公式を適用します。大域的には二つのはめ込みの直積から $M\times M$ への写像に対し、対角集合の逆像として交叉を扱います。各交点の二つの原像は単射性により一意であり、局所枝の交叉の座標がこの逆像の多様体構造を与えます。周囲の部分空間位相で大域的な埋め込みであるとは仮定しません。$I$ は流れで不変で、異なる臨界点間なので各点で $X\ne0$ です。従って $X_x\in T_xI$ は零でない方向を与えます。

臨界値は有限個なので $f(q)<a<f(p)$ を満たす正則値 $a$ を選べます。$f|_I$ の微分は $X$ 上で負なので全射です。[正則値定理](../../GEO/GEO3/index.md#thm-geo3-regular-value)を $f|_I$ に適用すると $I\cap f^{-1}(a)$ の次元は $\dim I-1$ です。

各軌道の関数値は連続で厳密に減少し、両端で $f(p)$ と $f(q)$ に収束します。従ってこのレベルをちょうど一度通ります。通過時刻は $F(t,x)=f(\phi_t(x))-a=0$ の解です。初期点 $x$ を固定して $t$ で偏微分すると

$$
\frac{\partial F}{\partial t}(t,x)
=-|\operatorname{grad}_g f(\phi_t(x))|_g^2<0.
$$

この非零性から [陰関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-implicit-function) により局所的に滑らかに決まり、レベルへの写像は流れの同値類にのみ依存します。逆にレベル上の点をその軌道の同値類へ写せば逆対応を得ます。この断面で商の滑らかな構造を与えられます。ゆえに主張の次元を得ます。空でない多様体の次元は非負なので $\lambda(p)-\lambda(q)\ge1$ です。$\square$
<!-- proof-end -->

## 4. 向きと有限個の軌道を数える準備

整数係数で数えるには、各軌道に $+1$ または $-1$ を付ける必要があります。各臨界点 $p$ で不安定多様体の向きを一つ選びます。実ベクトル空間の向きは、正とみなす順序付き基底の類を指定することです（基底変換の行列式が正なら同じ向き）。これを最高次の外積の一次元空間、すなわち行列式直線の正の半直線の選択として表すと、零次元でも $\bigwedge^0\{0\}=\mathbb R$ に正または負の向きを選べます。その局所円板の向きは流れで運ぶことができます。安定多様体の法方向にも、臨界点において不安定方向と一致するよう向きを選び、流れで運びます。ここで法方向とは商空間 $T_xM/T_xW^s(q)$ のことです。周囲の多様体全体の向きは必要ありません。

横断性により、$x\in I$ で包含から誘導される写像

$$
T_xW^u(p)\longrightarrow T_xM/T_xW^s(q)
$$

は $v\mapsto v+T_xW^s(q)$ という商への写像です。[Morse–Smale 条件](#def-mors12-morse-smale) から任意の $w\in T_xM$ は

$$
w=v+z,\qquad v\in T_xW^u(p),\quad z\in T_xW^s(q)
$$

と書けるので $[w]=[v]$ となり全射です。核は両接空間の共通部分で、[横断交叉の次元公式](../MORS2/index.md#thm-mors2-intersection-dimension) の接空間の等式から $T_xI$ です。

商側の向きと不安定多様体の向きから核の向きを決めます。具体的には、核の正の基底の後ろに商の正の基底の持ち上げを並べたものが $T_xW^u(p)$ の正の基底になるようにします。商の基底の持ち上げを変えても核のベクトルを加えるだけなので、この連結した基底の向きは変わりません。

商が零次元で負の向きの場合には、空の基底を並べる代わりに行列式直線の符号を反転させて核の向きを決めます。

さらに核の向きから、先頭を正の流れ方向 $X$ として取り除くことで軌道空間の向きを得ます。指数差1では、$X$ が交叉の正の向きなら符号 $+1$、逆なら $-1$ です。

<a id="def-mors12-trajectory-sign"></a>

<!-- formal-statement-start -->
> **定義（下降軌道の符号）**
> 不安定多様体の向きを選んだ Morse–Smale 組の臨界点 $p,q$ について、指数差を1とする。交叉の接空間の基底に、到着点の安定多様体の法方向の正の基底の持ち上げを続けて、出発点の不安定多様体の正の基底となる向きを交叉に入れる。法方向の向きは到着点の不安定多様体の向きから流れで運んだものとする。零次元の法方向の向きも行列式直線の符号としてこの規則に含める。
>
> 非パラメータ化下降軌道 $\gamma$ の符号を

$$
\epsilon(\gamma)=
\begin{cases}
1 & \text{交叉の向きと負勾配の向きが一致},\\
-1 & \text{両者が逆向き}
\end{cases}
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors12-trajectory-sign -->
**定義の確認**

円周の最大点の不安定方向を角度増加方向に、最小点の零次元の向きを正に選びます。最小点の安定多様体は開集合で、法方向は零次元です。従って交叉の向きは角度増加方向そのものです。第一の弧では $\sin\theta>0$、第二の弧では $\sin\theta<0$ なので軌道の符号は順に $+1,-1$ になります。
<!-- definition-example-end -->

次は解析上の重要な入力です。零次元であるだけでは有限性は従いません（無限離散集合も零次元です）。また一次元の軌道空間は端を持たないまま非コンパクトになり得ます。例えば中間の臨界点の近くで非常に長く留まる軌道の列は、極限で二本の軌道に分かれます。このような極限を追加してコンパクトな空間を作ることを考えます。

<a id="thm-mors12-compactification"></a>

<!-- formal-statement-start -->
> **定理（低次元下降軌道空間のコンパクト化）**
> $M$ はコンパクトで境界のない滑らかな多様体、$(f,g)$ は Morse–Smale 組とし、各不安定多様体の向きを選ぶ。
>
> 指数差1の下降軌道空間は有限集合である。指数差2の場合、下降軌道空間はコンパクトな向き付き一次元多様体の内部としてコンパクト化でき、その境界は集合として

$$
\partial\overline{\mathcal M}(p,q)
=\coprod_{\lambda(r)=\lambda(p)-1}
\mathcal M(p,r)\times\mathcal M(r,q)
$$

> と同定される。境界の向きから得られる符号は、核・商および流れの向きを一貫して選んだとき、二本の軌道の符号の積と一致する（全境界点に共通の符号を掛ける規約の違いは許す）。
<!-- formal-statement-end -->

この定理のコンパクト性、接着（gluing）、向きの整合性は Morse ホモロジーの解析定理として引用します。Schwarz の *Morse Homology*、Audin–Damian の *Morse Theory and Floer Homology* の軌道空間・コンパクト化と向きの議論が証明の参照先です。以下でそれらを使う理由を分解します。

まず各非定数軌道は [下降軌道空間の次元定理](#thm-mors12-trajectory-dimension) により指数を少なくとも1下げます。コンパクト性定理が与える極限は有限本の下降軌道の列で、指数差1なら二本以上へ分かれる余地がありません。従って零次元空間がコンパクトになり、各一点を開集合とした開被覆が有限部分被覆を持つので有限です。

指数差2なら、二本に分かれる場合の中間指数は必ず $\lambda(p)-1$ です。逆に二本の任意の組から、十分長い中間滞在時間を持つ軌道を構成するのが接着定理です。接着パラメータを端で零になる座標に取り直した半開区間が、付加された境界点の近傍を与えます。この近傍が一本の端であることと向きの積の公式は、単に指数差を計算しただけでは従わず、引用した接着・向きの定理を必要とします。

## 5. Morse 複体を作る

[特異鎖群](../../ATOP/ATOP16/index.md#def-atop16-singular-chains)では特異単体を生成元としました。ここでは指数 $k$ の臨界点を生成元にします。[自由加群の基底](../../../代数系/MOD/MOD1/index.md#def-mod1-free-module-basis) を使い、異なる臨界点を独立な基底記号として扱います。$\bigoplus$ は直和、すなわち有限個の基底の整数線形結合全体を表します。指数差1の軌道を符号付きで数えると、各生成元から指数を1下げる整数係数の写像ができます。

<a id="def-mors12-morse-chain"></a>

<!-- formal-statement-start -->
> **定義（Morse 鎖群と Morse 境界作用素）**
> コンパクトな境界のない滑らかな多様体上の Morse–Smale 組と不安定多様体の向きを固定する。指数 $k$ の臨界点の集合を $\operatorname{Crit}_k(f)$ とし、自由整数加群

$$
C_k^M(f,g)=\bigoplus_{p\in\operatorname{Crit}_k(f)}\mathbb Z p
$$

> を Morse 鎖群とする。$k$ が $0,\ldots,n$ の範囲外なら零加群とする。指数差1のとき符号付き軌道数を

$$
n(p,q)=\sum_{\gamma\in\mathcal M(p,q)}\epsilon(\gamma)
$$

> と置く。Morse 境界作用素は、生成元 $p$ に対し

$$
\partial_k p=\sum_{q\in\operatorname{Crit}_{k-1}(f)}n(p,q)q
$$

> と定め、整数線形に延長した写像 $\partial_k:C_k^M\to C_{k-1}^M$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors12-morse-chain -->
**定義の確認**

円周の例では $C_1^M=\mathbb Z P$、$C_0^M=\mathbb Z Q$、それ以外は零です。[軌道の符号](#def-mors12-trajectory-sign)を先ほど計算したので、

$$
n(P,Q)=1-1=0,\qquad \partial_1P=0Q=0.
$$

従って任意の整数 $m$ に対して $\partial_1(mP)=m\partial_1P=0$ です。$\partial_0$ の値域は零加群なので零写像です。二本の道があっても境界係数は零になり得ます。
<!-- definition-example-end -->

この定義では [低次元下降軌道空間のコンパクト化](#thm-mors12-compactification)により内側の軌道の和は有限で、臨界点の有限性により外側の和も有限です。[自由加群の普遍性](../../../代数系/MOD/MOD1/index.md#thm-mod1-free-universal-property) により基底上の値から線形写像が一意に定まるので良定義です。

<a id="thm-mors12-boundary-square"></a>

<!-- formal-statement-start -->
> **定理（Morse 境界の二乗零）**
> コンパクトで境界のない滑らかな多様体上の Morse–Smale 組について、不安定多様体の向きを選び、符号付き下降軌道数から Morse 境界作用素を作る。このときすべての整数 $k$ について

$$
\partial_{k-1}\circ\partial_k=0
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

指数を二つ下げる係数は、途中の臨界点で折れた二本の軌道の符号の総和です。[低次元下降軌道空間のコンパクト化](#thm-mors12-compactification)はこの集合を向き付き一次元多様体の境界に変えます。各区間は始点で負、終点で正なので合計が零になります。

<!-- proof-start -->
### 証明

$k<2$ または $k>n$ なら出発群か到着群が零なので結論は成立します。$2\le k\le n$ とし、指数 $k$ の臨界点 $p$ を一つ取ります。[Morse 境界作用素](#def-mors12-morse-chain)の定義を二度適用すると

$$
\partial_{k-1}\partial_k p
=\sum_{\lambda(r)=k-1}n(p,r)\partial_{k-1}r
$$

$$
=\sum_{\lambda(r)=k-1}
\sum_{\lambda(q)=k-2}n(p,r)n(r,q)q.
$$

すべて有限和なので、指数 $k-2$ の固定した $q$ の係数を取り出せます。

$$
a_q=\sum_{\lambda(r)=k-1}n(p,r)n(r,q).
$$

各積を軌道の有限和へ展開します。

$$
a_q=
\sum_{\lambda(r)=k-1}
\sum_{\alpha\in\mathcal M(p,r)}
\sum_{\beta\in\mathcal M(r,q)}
\epsilon(\alpha)\epsilon(\beta).
$$

指数差2であるから [低次元下降軌道空間のコンパクト化](#thm-mors12-compactification)を $p,q$ に適用できます。境界の点が上の三重和の項と一対一に対応し、向きの符号が積に一致します。共通符号の規約を選んだ場合にも、零になるかどうかは変わりません。

コンパクトな向き付き一次元多様体は有限個の円周と閉区間の非交和です。これは一次元多様体の分類を使っています。円周は境界を持たず、閉区間を向きに沿ってパラメータ化すると始点の外向きは負方向、終点の外向きは正方向です。従って一つの閉区間の境界符号の和は $-1+1=0$ です。有限個の成分の和も零なので $a_q=0$ です。

任意の $q$ の係数が零であるため $\partial_{k-1}\partial_k p=0$ です。生成元 $p$ は任意で、合成は線形写像なので鎖群全体で零となります。$\square$
<!-- proof-end -->

[Morse 境界の二乗零](#thm-mors12-boundary-square) により $\partial^2=0$ を満たす鎖群と境界作用素の組が得られました。ここで $\partial^2$ は次数ごとの合成 $\partial_{k-1}\circ\partial_k$ の略記です。[特異サイクルと特異境界鎖](../../ATOP/ATOP16/index.md#def-atop16-singular-cycles)と同じ代数的理由で、像が核に含まれます。実際、$z=\partial_{k+1}w$ なら $\partial_k z=0$ です。従って [商加群](../../../代数系/MOD/MOD1/index.md#def-mod1-quotient-module) が作れます。

<a id="def-mors12-morse-homology"></a>

<!-- formal-statement-start -->
> **定義（Morse 複体と Morse ホモロジー群）**
> コンパクトな境界のない滑らかな多様体上の Morse–Smale 組と不安定多様体の向きを固定する。Morse 鎖群と Morse 境界作用素の組 $(C_*^M,\partial_*)$ を Morse 複体とする。$k$ 次の Morse ホモロジー群は

$$
H_k^M(f,g)=\ker\partial_k/\operatorname{im}\partial_{k+1}
$$

> である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors12-morse-homology -->
**定義の確認**

円周の例では二つの境界写像が零なので、$\ker\partial_1=C_1^M$ かつ $\operatorname{im}\partial_2=0$、$\ker\partial_0=C_0^M$ かつ $\operatorname{im}\partial_1=0$ です。従って $H_1^M=\mathbb Z$ と $H_0^M=\mathbb Z$ を得ます。他の次数は零です。これが特異ホモロジーと一致する一般的な理由は次講で扱います。
<!-- definition-example-end -->

## 6. トーラスで軌道をすべて数える

積のトーラス $S^1\times S^1$ に積計量 $d\theta^2+d\varphi^2$ を入れ、

$$
f(\theta,\varphi)=\cos\theta+2\cos\varphi
$$

を考えます。偏微分は他方の角度を固定して計算し、$-\sin\theta,-2\sin\varphi$ なので、各座標が0か $\pi$ の四点だけが臨界点です。[臨界点における Hessian](../MORS6/index.md#def-mors6-critical-hessian) の座標行列は二階偏微分を並べた対角行列

$$
\begin{pmatrix}-\cos\theta&0\\0&-2\cos\varphi\end{pmatrix}
$$

です。臨界点では対角成分はそれぞれ $\pm1,\pm2$ なので可逆です。接ベクトルの成分を $(h,k)$ とすると二次形式は $-\cos\theta\,h^2-2\cos\varphi\,k^2$ であり、指数は負の対角成分の個数です。$P=0,Q=\pi$ と書き、二座標の組を使うと、指数は次の通りです。

| 臨界点 | 関数値 | 指数 |
| --- | ---: | ---: |
| $a=(P,P)$ | 3 | 2 |
| $b=(P,Q)$ | -1 | 1 |
| $c=(Q,P)$ | 1 | 1 |
| $d=(Q,Q)$ | -3 | 0 |

積計量の行列は $I_2$ なので [勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate) から負勾配方程式は

$$
\frac{d\theta}{dt}=\sin\theta,\qquad
\frac{d\varphi}{dt}=2\sin\varphi
$$

です。第二座標の時間を2倍すれば円周の方程式になります。従って両座標の安定・不安定集合は円周の対応する集合の直積です。交点で各因子の接空間の和がその円周の接線全体になることは第2節で確認しました。直積では接空間の和も因子ごとの和の直積なので、二次元の接空間全体を張り、Morse–Smale 条件を満たします。

指数差1の組は次の四つです。

$$
(a,b),\quad(a,c),\quad(b,d),\quad(c,d).
$$

それぞれ一方の座標のみが最大点から最小点へ動き、他方は固定されます。動く座標には二本の弧があります。

不安定方向を座標の増加方向に選び、$a$ では $\theta,\varphi$ の順に並べます。$b$ では $\theta$、$c$ では $\varphi$ が不安定方向です。$d$ の向きは正とします。

例えば $a$ から $b$ では第二座標が動き、商の向きは第一座標の増加方向です。核の向きは第二座標の減少方向になります。実際、

$$
(-\partial_\varphi,\partial_\theta)
$$

は出発点で選んだ $(\partial_\theta,\partial_\varphi)$ と同じ向きです。従って第二座標の増加側の弧は負、減少側は正となります。

$a$ から $c$ では核と商がそれぞれ第一座標、第二座標の増加方向なので、第一座標の増加側は正、減少側は負です。$b$ または $c$ から $d$ へ向かう場合、商が零次元なので動く座標の増加側が正、減少側が負です。どの組も二本の符号が相殺します。

$$
\partial_2a=0b+0c,\qquad
\partial_1b=0d,\qquad\partial_1c=0d.
$$

従って鎖群は次数2から順に $\mathbb Z,\mathbb Z^2,\mathbb Z$、すべての境界写像は零です。[Morse ホモロジー群](#def-mors12-morse-homology)の定義により核は各鎖群全体、像は零なので、次数2、1、0のホモロジー群もそれぞれ $\mathbb Z$、$\mathbb Z^2$、$\mathbb Z$ です。

指数差2の $a,d$ の軌道では、両座標が動きます。各座標の弧を固定し、中間角度を通過する時刻をそれぞれ $t_\theta,t_\varphi$ とします。時間平行移動で変わらない量は

$$
\tau=t_\theta-t_\varphi
$$

です。各因子の弧には中間点を一度通る解が時間移動を除いて一意に存在するので、任意の実数 $\tau$ が実現されます。従って四つの実直線が軌道空間をなします。

$\tau$ が正または負へ発散すると、一方の座標の遷移と他方の座標の遷移が時間的に離れます。時間原点を各遷移に合わせ直すと、中間点が $b$ または $c$ である二段の軌道への極限が得られます。

例えば両座標が増加する弧を選ぶと、$b$ 経由の符号の積は $(-1)(+1)=-1$、$c$ 経由では $(+1)(+1)=+1$ です。この二点が同じ区間の両端に対応し、互いに打ち消し合います。片方の弧の増減を反転しても対応する二つの積がともに反転するだけなので、打ち消しは四成分すべてで成立します。

## 7. 演習

<a id="ex-mors12-a01"></a>

### MORS12-A01 局所の安定・不安定方向

- Level: A

$f=-x^2-y^2+z^2$ の Euclid 負勾配流を解き、原点の指数と安定・不安定集合を求めよ。

<!-- solution-start -->
**詳細解答**

一次偏微分は $(-2x,-2y,2z)$ で、原点は臨界点です。[臨界点における Hessian](../MORS6/index.md#def-mors6-critical-hessian) の行列は対角成分が $-2,-2,2$ で可逆、負固有値が二つなので指数は2です。Euclid 計量では [勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate) により負勾配は一次偏微分の列の負です。従って時刻 $t$ による方程式は $x'=2x$、$y'=2y$、$z'=-2z$ となります。初期値を $(x_0,y_0,z_0)$ と書き、積の微分を各成分に適用すると

$$
\frac{d}{dt}(e^{-2t}x(t))=0,\quad
\frac{d}{dt}(e^{-2t}y(t))=0,\quad
\frac{d}{dt}(e^{2t}z(t))=0.
$$

時刻零での値を代入して

$$
(x(t),y(t),z(t))=(e^{2t}x_0,e^{2t}y_0,e^{-2t}z_0).
$$

未来で原点に収束するには $x_0=y_0=0$ が必要十分です。過去で原点に収束するには $z_0=0$ が必要十分です。従って安定集合は $z$ 軸、不安定集合は $xy$ 平面です。次元は1と2で指数と余指数に一致します。
<!-- solution-end -->

<a id="ex-mors12-a02"></a>

### MORS12-A02 指数差と次元

- Level: A

五次元のコンパクトな境界のない多様体上の Morse–Smale 組で、指数4の点 $p$ と指数2の点 $q$ を取る。交叉および非パラメータ化軌道空間の次元を、空でない場合に求めよ。逆方向に軌道が存在できるかも答えよ。

<!-- solution-start -->
**詳細解答**

[Morse 負勾配流の安定多様体定理](#thm-mors12-stable-manifold) から、不安定多様体の次元は4、安定多様体の次元は $5-2=3$ です。[横断交叉の次元公式](../MORS2/index.md#thm-mors2-intersection-dimension)に代入すると $4+3-5=2$ です。各軌道が一つの実数時刻方向を持つので、[下降軌道空間の次元定理](#thm-mors12-trajectory-dimension)から商の次元は $2-1=1$ です。

逆方向では指数差が $2-4=-2$ です。もし軌道があれば商の次元は $-3$ となり、空でない多様体の次元に反します。従って逆方向には存在しません。
<!-- solution-end -->

<a id="ex-mors12-a03"></a>

### MORS12-A03 円周の符号を反転する

- Level: A

第2節の円周で最大点の不安定方向の向きだけを逆転した場合、二本の軌道の符号と境界係数を求めよ。

<!-- solution-start -->
**詳細解答**

最小点の法方向は零次元で、その向きは変えません。核の向きは不安定方向の向きと一致するので、最大点の向きの反転で核の向きも反転します。[下降軌道の符号](#def-mors12-trajectory-sign)の定義により、角度増加の弧は $-1$、減少の弧は $+1$ となります。境界係数は $-1+1=0$ で、境界写像は依然として零です。
<!-- solution-end -->

<a id="ex-mors12-a04"></a>

### MORS12-A04 折れた軌道と指数

- Level: A

Morse–Smale 組で指数5の点から指数2の点へ三本の非定数下降軌道を順につないだとする。中間の指数は何か。四本につなげることは可能か。

<!-- solution-start -->
**詳細解答**

[下降軌道空間の次元定理](#thm-mors12-trajectory-dimension)により各軌道で指数は少なくとも1減少します。三本の場合、各指数差を $d_1,d_2,d_3$ とすると整数であり、

$$
d_1+d_2+d_3=5-2=3,\qquad d_i\ge1.
$$

従ってすべて1で、中間指数は4と3です。四本なら差の総和は少なくとも4になり、総差3に反します。
<!-- solution-end -->

<a id="ex-mors12-b01"></a>

### MORS12-B01 境界行列の係数を復元する

- Level: B

形式的な整数鎖群 $C_2=\mathbb Z p$、$C_1=\mathbb Z r\oplus\mathbb Z s$、$C_0=\mathbb Z q$ で、$\partial_2p=2r-s$、$\partial_1r=3q$ とする。$\partial^2=0$ となるよう $\partial_1s$ を決め、零次と一次のホモロジー群を求めよ。これらの整数が実際の Morse 関数で実現されるとは仮定しない。

<!-- solution-start -->
**詳細解答**

$\partial_1s=mq$ とすると線形性により

$$
\partial_1\partial_2p=2(3q)-mq=(6-m)q.
$$

$q$ は自由加群の基底なので零となる条件は $m=6$ です。$\partial_1(ar+bs)=(3a+6b)q$ となるので、核の条件は $a=-2b$ です。従って核は $\mathbb Z(2r-s)$、像 $\operatorname{im}\partial_2$ も $\mathbb Z(2r-s)$ なので一次ホモロジーは零です。

$\operatorname{im}\partial_1$ は $3q,6q$ の整数結合全体で、これは $3\mathbb Z q$ です。$\partial_0=0$ として、零次ホモロジーは $\mathbb Z/3\mathbb Z$ となります。この計算は二乗零だけから得たもので、多様体の零次ホモロジーとの一致を主張するものではありません。
<!-- solution-end -->

<a id="ex-mors12-b02"></a>

### MORS12-B02 横断性がないと何が壊れるか

- Level: B

三次元多様体の負勾配流で指数1の異なる臨界点 $p,q$ が一本の非定数下降軌道で結ばれたと仮定する。この組が Morse–Smale ではない理由を接空間で説明し、指数差1の軌道を有限個と数える議論が横断性を必要とする理由を述べよ。

<!-- solution-start -->
**詳細解答**

[Morse 負勾配流の安定多様体定理](#thm-mors12-stable-manifold) から、不安定側の次元は1、安定側の次元は $3-1=2$ です。交点 $x$ では両方の接空間が非零の流れ方向 $X_x$ を含みます。従って共通部分の次元は少なくとも1で、

$$
\dim(T_xW^u(p)+T_xW^s(q))
\le1+2-1=2<3.
$$

よって [Morse–Smale 条件](#def-mors12-morse-smale)を満たしません。もし横断していれば交叉次元は0なのに流れ方向を含む、という矛盾です。指数差1の場合にも横断性がなければ交叉次元が期待される1に確定せず、断面が離散であるという結論を得られません。コンパクト化の有限性の証明は零次元性を必要とするので、単にコンパクトな多様体上であるだけでは十分ではありません。
<!-- solution-end -->

<a id="ex-mors12-b03"></a>

### MORS12-B03 向きの取り替えと行列

- Level: B

有限個の生成元の向きを独立に反転する。次数 $k$ の符号変更を対角行列 $D_k$（各対角成分は $\pm1$）で表すとき、境界行列 $A_k$ がどう変わるか、二乗零が保存されるかを示せ。

<!-- solution-start -->
**詳細解答**

列が出発点、行が到着点です。各点の向き変更を $\delta(p)=\pm1$ とします。出発点の不安定多様体の向きが変わると核の向きが反転し、到着点の法方向の向きが変わっても核の向きが反転します。両方が変われば二度反転して元に戻ります。従って新しい符号付き軌道数は $\delta(q)\delta(p)n(p,q)$ です。

$$
A_k'=D_{k-1}A_kD_k.
$$

$D_j^2=I$ であるから

$$
A_{k-1}'A_k'
=D_{k-2}A_{k-1}D_{k-1}^2 A_kD_k
=D_{k-2}(A_{k-1}A_k)D_k.
$$

元の積が零なら新しい積も零です。さらに $D_k$ は自分自身を逆写像とするので、符号の選択は鎖群の基底の向きの変更に過ぎません。
<!-- solution-end -->

<a id="ex-mors12-b04"></a>

### MORS12-B04 円周上の四臨界点

- Level: B

円周の標準計量で $f(\theta)=\cos(2\theta)$ とする。最大点を $p_0=0,p_1=\pi$、最小点を $q_0=\pi/2,q_1=3\pi/2$ とする。不安定方向は角度増加、最小点の向きは正に選び、境界行列と各ホモロジー群を求めよ。

<!-- solution-start -->
**詳細解答**

ここで $f'=df/d\theta$、$f''=d^2f/d\theta^2$ は角度による微分であり、軌道 $\theta(t)$ の時刻微分 $\theta'$ とは区別します。[臨界点における Hessian](../MORS6/index.md#def-mors6-critical-hessian) に対応する二階微分を計算すると $f'=-2\sin(2\theta)$、$f''=-4\cos(2\theta)$ なので臨界点は指定の四点で、最大点の指数は1、最小点の指数は0です。負勾配の角度速度は $2\sin(2\theta)$ です。各最大点の両側の開弧はそれぞれ隣の最小点へ向かいます。安定・不安定集合の交叉は開弧、同一点の交叉では開集合と点、他は空です。従って接空間の和の条件が成立します。

$p_0$ の増加側は $q_0$ へ、減少側は $q_1$ へ向かいます。$p_1$ の増加側は $q_1$ へ、減少側は $q_0$ へ向かいます。[軌道の符号](#def-mors12-trajectory-sign)を適用すると

$$
\partial_1p_0=q_0-q_1,\qquad
\partial_1p_1=q_1-q_0.
$$

行の順を $q_0,q_1$、列の順を $p_0,p_1$ にすると

$$
A_1=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

$\partial_1(ap_0+bp_1)=(a-b)(q_0-q_1)$ なので核は $\mathbb Z(p_0+p_1)$ です。次数2の鎖群は零なので $H_1^M\simeq\mathbb Z$ です。像は $\mathbb Z(q_0-q_1)$ で、商では二つの生成元が等しくなります。係数の和を取る写像 $a q_0+b q_1\mapsto a+b$ は全射で、その核はこの像そのものです。よって $H_0^M\simeq\mathbb Z$、他の次数は零です。
<!-- solution-end -->

<a id="ex-mors12-c01"></a>

### MORS12-C01 トーラスの折れた軌道を分類する

- Level: C

第6節のトーラスで、第一座標と第二座標の弧の選択をそれぞれ固定する。中間角度を通過する時刻を $t_\theta,t_\varphi$ とし、$\tau=t_\theta-t_\varphi$ とする。$\tau\to+\infty$ と $\tau\to-\infty$ の折れた軌道の中間点を求めよ。さらに第一座標の増加弧の符号を $s=+1$、減少弧を $s=-1$、第二座標のそれを $t=\pm1$ として、両端の符号の積を計算し、二乗境界が零となることを説明せよ。

<!-- solution-start -->
**詳細解答**

符号 $t=\pm1$ と区別するため、この解答では時刻を $u$ とします。第一座標の増加弧 $0<\theta<\pi$ では $\theta'=d\theta/du=\sin\theta>0$ です。$h(\theta)=\log\tan(\theta/2)$ と置くと、この区間では対数の引数が正で、[連鎖律](../../../基礎科目/RA/RA6/index.md#thm-ra6-chain-rule) を適用し、最後に $\sin\theta=2\sin(\theta/2)\cos(\theta/2)$ を用いると

$$
\frac{dh}{d\theta}
=\frac{1}{2\tan(\theta/2)\cos^2(\theta/2)}
=\frac1{\sin\theta}.
$$

軌道に沿ってさらに[連鎖律](../../../基礎科目/RA/RA6/index.md#thm-ra6-chain-rule)を適用すると

$$
\frac{d}{du}h(\theta(u))
=\frac{1}{\sin\theta(u)}\frac{d\theta}{du}=1.
$$

ここでは $\sin\theta$ が零でない開弧に限定しています。時刻 $t_\theta$ で $\theta=\pi/2$ だから $h=0$ となり、$h(\theta(u))=u-t_\theta$ を得ます。指数関数を取り、$\theta/2\in(0,\pi/2)$ で逆正接を適用すると

$$
\theta(u)=2\arctan(e^{u-t_\theta}).
$$

減少弧ではこの角度を $2\pi-\theta(u)$ に変えればよく、微分すると $-\sin\theta(u)$ が新しい角度の正弦に一致します。第二座標の増加弧では $d\varphi/du=2\sin\varphi$ なので $d(h(\varphi(u)))/du=2$ です。中間角度を通る時刻 $t_\varphi$ で積分定数を決めると

$$
\varphi(u)=2\arctan(e^{2(u-t_\varphi)}).
$$

減少弧では $2\pi-\varphi(u)$ を取ります。このため通過時刻との差が負へ発散すると座標は最大点へ、正へ発散すると最小点へ近づきます。

時間移動して第二座標の通過時刻を零にそろえると、第一座標の通過時刻は $\tau$ です。

$\tau\to+\infty$ では第二座標の遷移を先に観察する時間帯で第一座標は最大点に近づきます。このため前半は $a$ から $b=(P,Q)$ へ進みます。第一座標の通過時刻を基準に時間を移せば第二座標は既に最小点に近く、後半は $b$ から $d$ へ進みます。

$\tau\to-\infty$ では第一座標が先なので、中間点は $c=(Q,P)$ です。従って固定した弧の組の軌道空間 $\mathbb R$ の二端は $b,c$ を経由する折れた軌道になります。

第6節で [下降軌道の符号](#def-mors12-trajectory-sign)を各核・商に適用した計算を使うと、$a,b$ の符号は $-t$、$b,d$ の符号は $s$ です。一方 $a,c$ の符号は $s$、$c,d$ の符号は $t$ です。二端の積は

$$
(-t)s=-st,\qquad st.
$$

その和は各弧の組で零です。弧の組は $2\times2=4$ 個あり、[Morse 境界の二乗零](#thm-mors12-boundary-square)の係数計算に従えば四組の端点の符号を足した値が $\partial_1\partial_2a$ の $d$ の係数です。各組の和が零なので係数も零です。この例では単に境界行列が零というだけでなく、その背後にある一次元軌道空間の両端の打ち消しまで確認できました。
<!-- solution-end -->

## 8. まとめと次講

指数差1の下降軌道は境界係数を与え、指数差2の下降軌道はその境界係数が二度作用したときの関係式を与えます。横断性で次元を確定し、コンパクト化と向きの積の公式で有限性と二乗零を得ました。次講ではこの鎖複体のホモロジーと空間のホモロジーを比較し、臨界点の数が空間の位相によってどう制約されるかを調べます。

## 参考文献

- M. Schwarz, *Morse Homology*, Birkhäuser, 1993. 安定・不安定多様体、Morse–Smale 正則化、軌道のコンパクト化と向き。
- M. Audin and M. Damian, *Morse Theory and Floer Homology*, Springer, 2014. Morse ホモロジーの構成、破断軌道と接着。
