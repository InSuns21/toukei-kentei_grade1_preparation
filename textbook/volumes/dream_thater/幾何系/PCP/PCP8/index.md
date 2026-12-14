# PCP8 L長さの第二変分とreduced distance不等式

## 1. 最小費用を二階微分する理由

[Perelmanの簡約距離](../PCP7/index.md#def-pcp7-reduced-distance) は、熱核の指数に似た量でした。次に必要なのは、曲線の最小化で定めた関数が熱方程式とどのような不等式で結ばれるかです。

[平坦 Euclid 空間の簡約距離](../PCP7/index.md#prop-pcp7-flat-distance) では、終点 $q$ に関して二階微分し、各座標方向の和（Laplace 作用素）を取ると

$$
l=\frac{|q-p|^2}{4T},\qquad \Delta l=\frac{n}{2T}
$$

となります。曲がった時空間でもこの値を基準に、曲率と速度による補正を求めます。

以下、連結な $n$ 次元閉多様体 $M$ 上で滑らかな後退 Ricci フロー $g_\tau$ が $[0,T_*]$ に与えられ、基点 $p$ と終端時刻 $0<T<T_*$ を固定します。

- [PCP7：L長さ・第一変分・L測地線](../PCP7/index.md)
- [RCG3：Jacobi場とRiccati方程式・Laplace比較](../../RCG/RCG3/index.md)
- [VAR2：第二変分と最小性](../../../解析系/VAR/VAR2/index.md)
- [RFL3：曲率テンソル・Ricci・スカラー曲率の発展](../../RFL/RFL3/index.md)

$\mathcal L$ は一本の曲線の [L長さ](../PCP7/index.md#def-pcp7-l-length)、$L(q,T)$ はその最小値、$l(q,T)=L(q,T)/(2\sqrt T)$ は簡約距離です。後退 Ricci フローでは $\partial_\tau g_\tau=2\operatorname{Ric}_\tau$ です。

$S=\sqrt T$、$c(s)=\gamma(s^2)$ と書きます。プライムは曲線の引数による微分で、連鎖律から

$$
U=c'=\frac{dc}{ds},\qquad X=\gamma'=\frac{d\gamma}{d\tau},\qquad U(s)=2sX(s^2)
$$

です。$X$ は $\tau>0$ で用います。

$D_s,D_\tau$ はそれぞれの時間での [曲線に沿う共変微分](../../GEO/GEO13/index.md#def-geo13-curve-covariant-derivative) で、同じ場を時間変更すると $D_s=2sD_\tau$ です。

$D_h$ は時刻を固定した変分パラメータ $h$ 方向の共変微分です。

内積・ノルムは評価時刻の計量によります。$\mathrm{Rm}(A,B)C$ は [曲率作用素](../../GEO/GEO16/index.md#def-geo16-curvature) の規約に従います。$\operatorname{Ric}$ と $R$ は [Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) です。

$\operatorname{Ric}^\sharp$ は

$$
\langle\operatorname{Ric}^\sharp V,W\rangle=\operatorname{Ric}(V,W)
$$

で定まる線形作用素です。スカラー曲率の Hessian と Laplace 作用素は、正規直交基底を $E_i$ として

$$
\nabla^2R(V,W)=\langle\nabla_V\nabla R,W\rangle,\qquad
\Delta R=\sum_i\nabla^2R(E_i,E_i)
$$

と表します。

## 2. 動く接続を交換する

[第二変分](../../../解析系/VAR/VAR2/index.md#def-var2-second-variation) は曲線族の費用を変分パラメータで二回微分する量です。固定計量の [エネルギーの第二変分公式](../../GEO/GEO17/index.md#thm-geo17-second-variation) と違い、接続自身が時間とともに動きます。その補正を先に取り出します。$A_s=\partial_s\nabla^{g_{s^2}}$ は空間点と入力を固定した接続の時間微分で、二つのベクトルを受け取って一つのベクトルを返す $(1,2)$ 型テンソルです。[接続変分公式](../../RFL/RFL2/index.md#prop-rfl2-connection-variation) に計量の微分 $4s\operatorname{Ric}$ を代入すると

$$
\begin{aligned}
\langle A_s(V,W),Z\rangle
=2s\{&(\nabla_V\operatorname{Ric})(W,Z)\\
+&(\nabla_W\operatorname{Ric})(V,Z)\\
-&(\nabla_Z\operatorname{Ric})(V,W)\}.
\end{aligned}
$$

各時刻の計量で縮約すると、[Ricci フローで用いる Bianchi 恒等式の縮約](../../RFL/RFL3/index.md#prop-rfl3-contracted-bianchi) により

$$
\sum_i A_s(E_i,E_i)=0
$$

です。実際、任意の $Z$ との内積は $2s(2\operatorname{div}\operatorname{Ric}-dR)(Z)=0$ となります。この消滅が後の跡計算で効きます。

<a id="lem-pcp8-moving-commutator"></a>

<!-- formal-statement-start -->
> **補題（時間依存接続の変分交換公式）**
>
> 滑らかな曲線族 $c_h(s)$ と、それに沿う滑らかなベクトル場 $W(h,s)$ を取る。接続は $g_{s^2}$ の Levi-Civita 接続とし、$Y=\partial_h c_h$、$U=\partial_s c_h$ とする。このとき

$$
D_hD_sW-D_sD_hW
=\mathrm{Rm}(Y,U)W-A_s(Y,W).
$$
<!-- formal-statement-end -->

固定時刻の曲率項と、接続が時間方向に変化する項を分けて計算します。

<!-- proof-start -->
### 証明

[共変微分の座標公式](../../GEO/GEO13/index.md#prop-geo13-coordinate-formula) に従い、固定した局所座標で成分を表します。$\Gamma^i_{jk}$ は時刻 $s^2$ の接続係数で、繰り返す添字は $1,\ldots,n$ で和を取ります。

$$
\begin{aligned}
(D_s W)^i&=\partial_s W^i+\Gamma^i_{jk}U^jW^k,\\
(D_h W)^i&=\partial_h W^i+\Gamma^i_{jk}Y^jW^k.
\end{aligned}
$$

$W^i(h,s)$ は曲線族上の成分です。$\partial_h U=\partial_sY$ なのでこれらの項は交換子で消え、$W$ の一階微分の項も相殺します。残る接続係数の微分は

$$
(\partial_a\Gamma^i_{bk}-\partial_b\Gamma^i_{ak})
Y^a U^b W^k-(\partial_s\Gamma^i_{ak})Y^a W^k.
$$

ここで $\partial_a,\partial_b$ は時刻を固定した座標微分、最後の $\partial_s$ は座標点を固定した時間微分です。曲線に沿う全微分は連鎖律から

$$
\frac{d}{ds}\Gamma^i_{ak}(s,c_h(s))
=\partial_s\Gamma^i_{ak}+U^b\partial_b\Gamma^i_{ak}
$$

となり、最初の項が交換子の時間補正になります。接続係数の積からは

$$
(\Gamma^i_{aj}\Gamma^j_{bk}
-\Gamma^i_{bj}\Gamma^j_{ak})Y^aU^bW^k
$$

が出ます。空間微分とこの積を合わせると [曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) の成分となり、時間微分が残りの $-A_s(Y,W)$ です。
<!-- proof-end -->

## 3. L長さの第二変分

[L測地線](../PCP7/index.md#def-pcp7-l-geodesic) は L長さの第一変分が固定端点で零になる曲線でした。ここでは最小曲線に沿って終点方向を指定し、曲線を少し曲げます。各固定時刻の [指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) を使って変分すれば、変分方向の加速度を零にできます。$\delta^2\mathcal L(Y)$ はその費用を変分パラメータ $h$ で二回微分して $h=0$ で評価した値です。真の最小費用は、このように作った試験曲線の費用以下です。そこで試験曲線を二回微分すれば、最小費用の二階微分の上界が得られます。

<a id="thm-pcp8-second-variation"></a>

<!-- formal-statement-start -->
> **定理（L長さの第二変分公式）**
>
> 滑らかな後退 Ricci フロー上の滑らかな L測地線 $c(s)$ を、$c_h(s)=\exp^{g_{s^2}}_{c(s)}(hY(s))$ で変分する。$Y$ は滑らかで $Y(0)=0$ とする。$U=c'$、$A_s=\partial_s\nabla^{g_{s^2}}$ とすると

$$
\begin{aligned}
\delta^2\mathcal L(Y)=\int_0^S\{&
|D_sY|^2+2s^2\nabla^2R(Y,Y)\\
&-\langle\mathrm{Rm}(Y,U)U,Y\rangle\\
&-\langle A_s(Y,Y),U\rangle\}\,ds.
\end{aligned}
$$

> 全ての空間的な量は時刻 $s^2$ で評価する。$c$ が最小曲線で $Y(S)=0$ なら右辺は非負である。
<!-- formal-statement-end -->

証明の核心は、各時刻で変分方向が測地線になるように選ぶことです。変分の加速度が消えるので、速度の微分と曲率だけを調べればよくなります。

<!-- proof-start -->
### 証明

[平方根時間による L長さの表示](../PCP7/index.md#prop-pcp7-root-time) を二回微分します。計算中は $U=\partial_s c_h,Y=\partial_h c_h$ を族全体で考え、最後に $h=0$ とします。

接続の捩率が零なので [変分の共変微分の交換](../../GEO/GEO17/index.md#lem-geo17-variation-commutation) と同じ座標計算で $D_hU=D_sY$ です。変分方向には計量が時間変化しないため、運動項の第一微分は

$$
\langle D_hU,U\rangle=\langle D_sY,U\rangle
$$

です。第二微分は

$$
|D_sY|^2+\langle D_hD_sY,U\rangle.
$$

各固定時刻で $h\mapsto c_h(s)$ は測地線なので $D_hY=0$ です。[時間依存接続の変分交換公式](#lem-pcp8-moving-commutator) に $W=Y$ を代入すると

$$
D_hD_sY=\mathrm{Rm}(Y,U)Y-A_s(Y,Y).
$$

[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) から $\langle\mathrm{Rm}(Y,U)Y,U\rangle=-\langle\mathrm{Rm}(Y,U)U,Y\rangle$ となります。曲率費用の第二微分は $2s^2\nabla^2R(Y,Y)$ です。これらを足して積分します。$s$ 表示の積分は滑らかな有限区間上なので微分との交換ができます。

固定端点なら $h=0$ は費用の最小点です。[局所最小性の第一・第二必要条件](../../../解析系/VAR/VAR2/index.md#thm-var2-necessary) の二階条件により非負となります。
<!-- proof-end -->

$Y(s)=sV/S$ とする平坦模型では、第二変分は $|V|^2/S$ です。これは $L(q,T)=|q-p|^2/(2S)$ の Hessian に一致します。

## 4. L測地線族のずれと切断点

固定計量では [Jacobi 場](../../GEO/GEO17/index.md#def-geo17-jacobi) が測地線の初期速度の変化を追跡しました。ここでも同じ発想で、[L測地線](../PCP7/index.md#def-pcp7-l-geodesic) の初期位置・初期速度を変えたときのずれを変分場で調べます。平方根時間では通常の滑らかな常微分方程式なので、初期値からの解の微分を取れます。

<a id="def-pcp8-l-jacobi"></a>

<!-- formal-statement-start -->
> **定義（L-Jacobi 場）**
>
> 滑らかな後退 Ricci フロー上の L測地線 $c$ に対し、L測地線の滑らかな族 $c_h$ で $c_0=c$ を満たすものから得られる変分場 $J=\partial_h c_h|_{h=0}$ を L-Jacobi 場という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp8-l-jacobi -->
**定義の確認**：平坦 Euclid 空間で $c_h(s)=p+s(v+hw)$ と置きます。[L測地線方程式](../PCP7/index.md#thm-pcp7-l-geodesic) は $c_h''=0$ に帰着し、全ての変分パラメータでこの式を満たします。

$h=0$ で $c$ に一致し、変分微分を取ると $J(s)=sw$ なので L-Jacobi 場です。
<!-- definition-example-end -->

<a id="thm-pcp8-jacobi-equation"></a>

<!-- formal-statement-start -->
> **定理（L-Jacobi 方程式）**
>
> 滑らかな後退 Ricci フローの L測地線 $c$ に沿う L-Jacobi 場 $J$ は、$U=c'$、$B=\operatorname{Ric}^\sharp$、$A_s=\partial_s\nabla^{g_{s^2}}$ とすると次の式を満たす。

$$
\begin{aligned}
0={}&D_s^2J+\mathrm{Rm}(J,U)U-A_s(J,U)\\
&+4s\{(\nabla_J B)U+B D_sJ\}\\
&-2s^2(\nabla^2R)^\sharp J.
\end{aligned}
$$

> 逆に、この線形方程式の解は局所的な L測地線族の変分場として実現できる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[L測地線方程式](../PCP7/index.md#thm-pcp7-l-geodesic) の $s$ 表示

$$
D_sU+4s B U-2s^2\nabla R=0
$$

を $h$ 方向に共変微分します。接続の捩率が零なので $D_hU=D_sJ$。よって [時間依存接続の変分交換公式](#lem-pcp8-moving-commutator) から

$$
D_hD_sU=D_s^2J+\mathrm{Rm}(J,U)U-A_s(J,U).
$$

積の微分で $D_h(BU)=(\nabla_J B)U+B D_sJ$、勾配の共変微分は Hessian を添字上げしたものです。代入すれば式が得られます。

逆に初期値 $J(0)=a,D_sJ(0)=b$ が与えられたとします。初期点を速度 $a$ で動かし、その曲線に沿う $g_0$ 平行輸送で初速度 $U(0)+hb$ を運びます。

この初期データを L測地線方程式へ入れ、常微分方程式の初期値に関する滑らかな依存性を使うと、もとの解が存在するコンパクト時間区間上で十分小さい $h$ に対し解の族が得られます。その変分場は初期値 $(a,b)$ を持ち、先ほどの線形方程式を満たします。線形常微分方程式の一意性により与えられた $J$ と一致します。
<!-- proof-end -->

基点を固定し初速度 $v=U(0)\in T_pM$ から時刻 $T$ の終点を返す写像を $F_T(v)$ とします。任意の初速度についてこの写像が定義できることを確認します。[L測地線方程式](../PCP7/index.md#thm-pcp7-l-geodesic) と [動く内積の微分](../PCP7/index.md#prop-pcp7-moving-product) によれば

$$
\begin{aligned}
\frac{d}{ds}|U|^2
&=2\langle D_sU,U\rangle+4s\operatorname{Ric}(U,U)\\
&=4s^2\langle\nabla R,U\rangle-4s\operatorname{Ric}(U,U).
\end{aligned}
$$

閉多様体上のコンパクトな時間区間で $\nabla R,\operatorname{Ric}$ は有界なので、ある $C$ について $|d(1+|U|^2)/ds|\le C(1+|U|^2)$ です。正の $1+|U|^2$ で割って対数の微分を積分すると

$$
1+|U(s)|^2\le(1+|v|^2)e^{Cs}.
$$

位置と速度が有限時間でコンパクト集合から逃げないため、滑らかな常微分方程式の解は $S$ まで延長でき、終点写像は初速度と正の終端時刻について滑らかです。

初速度を $v+hw$ とすると、[L-Jacobi 方程式](#thm-pcp8-jacobi-equation) を $J(0)=0,D_sJ(0)=w$ で解いた場について

$$
dF_T(v)w=\left.\frac{d}{dh}F_T(v+hw)\right|_{h=0}=J(S).
$$

$dF_T(v)$ は

$$
T_v(T_pM)\simeq T_pM\longrightarrow T_{F_T(v)}M
$$

という線形写像です。双方とも $n$ 次元なので可逆でないことは零でない $w$ が核に入ること、つまり零でない L-Jacobi 場が両端で消えることと同値です。

$J(0)=D_sJ(0)=0$ なら線形方程式の一意性により $J=0$ です。

固定計量での [切断点集合の外での距離の滑らかさ](../../RCG/RCG2/index.md#thm-rcg2-distance-regularity) と同様に、最小曲線が複数ある場合と終点写像の微分が可逆でない場合を区別します。

<a id="def-pcp8-l-cut"></a>

<!-- formal-statement-start -->
> **定義（L切断点集合）**
>
> 連結閉多様体 $M$ 上の $[0,T]$ で滑らかな後退 Ricci フローで基点 $p$ を固定し、$T>0$ とする。
>
> 初期条件

$$
c(0)=p,\qquad U(0)=v
$$

> を満たす L測地線の終点 $c(\sqrt T)$ を返す写像を $F_T:T_pM\to M$ とする。
>
> 時刻 $T$ の点 $q$ について、最小 L測地線が複数存在するか、最小 L測地線の初速度 $v$ において $dF_T(v)$ が可逆でないとき、その点を L切断点集合に含める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp8-l-cut -->
**定義の確認**：長さ $2\pi$ の平坦円で基点を角度零とします。角度 $\theta$ の点へ向かう曲線を実数直線へ持ち上げると、その終点は $\theta+2\pi k$（$k\in\mathbb Z$）です。

曲率は零なので [Cauchy–Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) を区間 $[0,S]$ の速度 $U$ と定数関数 $1$ に適用すると

$$
\frac12\int_0^S|U|^2ds
\ge\frac{(\int_0^S U\,ds)^2}{2S}
=\frac{(\theta+2\pi k)^2}{2S}.
$$

等号は一定速度 $v=(\theta+2\pi k)/S$ のときに限ります。対蹠点では

$$
\theta=\pi,\qquad k=0,-1,\qquad L=\frac{\pi^2}{2S}
$$

となる二本の最小曲線があります。

終点写像と局所角度座標での微分は

$$
F_T(v)=Sv\pmod{2\pi},\qquad dF_T(v)w=Sw.
$$

$S>0$ なので逆は $w\mapsto w/S$ です。従って対蹠点は第一の条件だけで L切断点集合に属します。

一方、$0<\theta<\pi$ では $k=0$ のみが最小費用を達成し、微分も可逆なので集合の外です。
<!-- definition-example-end -->

切断点集合の外では、終点と終端時刻を同時に動かす写像の微分が可逆です。実際、

$$
\begin{aligned}
(v,T')&\longmapsto(F_{T'}(v),T'),\\
(w,a)&\longmapsto(dF_T(v)w+a\partial_TF_T(v),a)
\end{aligned}
$$

なので、時間成分から $a$、空間成分から $w$ が一意に定まります。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) により終点と時刻の近傍で滑らかな L測地線の枝を選べます。

このとき「停留曲線の枝」が最小の枝のままであることも確認します。終点と終端時刻がコンパクトな近傍で動く場合、試験曲線による費用の一様上界と曲率の下界から最小曲線の $\int|U|^2 ds$ が一様有界です。先ほどの速度評価

$$
\left|\frac{d}{ds}(1+|U|^2)\right|\le C(1+|U|^2)
$$

は全最小曲線で共通の定数 $C$ により成立します。終端時刻が零から離れていれば、積分平均から速度が有界な時刻が一つ存在し、対数を積分して全区間の速度を一様に抑えられます。

初速度列は有界なので収束部分列を持ち、常微分方程式の連続依存性により極限曲線を得ます。試験曲線を端点・時刻とともに滑らかに調整すると費用の上極限はもとの最小費用以下であり、極限曲線も最小です。もとの最小曲線が一意なら全初速度列がその初速度へ収束します。従って逆関数定理で得た枝以外に近傍で最小曲線は現れません。

## 5. 終点の時刻微分と空間微分

切断点であっても、一本の最小曲線を選んで近傍の試験曲線を作れます。値が一致し、その近傍で上から押さえる滑らかな関数を使います。

<a id="def-pcp8-upper-support"></a>

<!-- formal-statement-start -->
> **定義（上側支持関数）**
>
> 関数 $f$ の定義域の内点 $z_0$ を取る。その近傍で滑らかな関数 $\phi$ が条件

$$
f(z)\le\phi(z),\qquad f(z_0)=\phi(z_0)
$$

> を満たすとき、$\phi$ を $z_0$ における上側支持関数という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp8-upper-support -->
**定義の確認**：$f(x)=-|x|$ では $\phi(x)=x$ と $\phi(x)=-x$ のいずれも零で値が一致します。

$$
|x|\ge x,\quad |x|\ge -x
\quad\Longrightarrow\quad
-|x|\le -x,\quad -|x|\le x.
$$

いずれの上側支持関数も滑らかで、定義の条件を満たします。一方 $f$ の左微分は $1$、右微分は $-1$ なので零で微分できません。
<!-- definition-example-end -->

時刻 $T$ の最小曲線 $c$ を [最小曲線の存在定理](../PCP7/index.md#thm-pcp7-minimizer) によって選びます。終点で正規直交基底 $e_i$ を取り、曲線に沿って

$$
D_sE_i=-2s\operatorname{Ric}^\sharp(E_i),
\qquad E_i(S)=e_i
$$

を解きます。[動く内積の微分](../PCP7/index.md#prop-pcp7-moving-product) に代入すると

$$
\begin{aligned}
\frac{d}{ds}\langle E_i,E_j\rangle
&=-2s\operatorname{Ric}(E_i,E_j)
-2s\operatorname{Ric}(E_j,E_i)\\
&\quad+4s\operatorname{Ric}(E_i,E_j)=0.
\end{aligned}
$$

終点で $\langle e_i,e_j\rangle=\delta_{ij}$ なので常に正規直交です。$Y_i(s)=sE_i(s)/S$ とします。

$z$ が $q$ の近傍なら、終端計量の [正規座標](../../GEO/GEO14/index.md#def-geo14-normal-coordinates) を使い

$$
z=\exp^{g_T}_q\left(\sum_i y_i e_i\right)
$$

と表せます。次の試験曲線を、元の区間 $[0,S]$ 上で作ります。

$$
c_y(s)=\exp^{g_{s^2}}_{c(s)}
\left(\sum_i y_i Y_i(s)\right).
$$

終端時刻を $T'$ に変える際は $S'=\sqrt{T'}$ として、区間 $[0,S']$ 上の曲線を $c_y(sS/S')$ とします。

この曲線の L長さを $\Phi(z,T')$ と書きます。積分変数を $r=sS/S'$ に置き換えると、$S'>0$ なので [平方根時間による L長さの表示](../PCP7/index.md#prop-pcp7-root-time) から

$$
\Phi(z,T')=\int_0^S
\left(\frac{S}{2S'}|c_y'(r)|^2_{(rS'/S)^2}
+\frac{2r^2 S'^3}{S^3}R_{(rS'/S)^2}(c_y(r))\right)dr.
$$

固定区間上の滑らかな被積分関数なので $\Phi$ は $(z,T')$ について滑らかです。端点条件を満たすため $\Phi\ge L$ で、$(q,T)$ では等号です。従って $\phi(z,T')=\Phi(z,T')/(2\sqrt{T'})$ は $l$ の滑らかな上側支持関数です。

<a id="prop-pcp8-support-derivatives"></a>

<!-- formal-statement-start -->
> **命題（上側支持関数の終点微分）**
>
> 連結閉多様体上の滑らかな後退 Ricci フローで基点を固定し、$(q,T)$ に至る最小 L測地線を一つ選ぶ。第5節で構成した滑らかな上側支持関数を $\phi$ とし、$X$ をその最小曲線の後退時間での速度とする。接点 $(q,T)$ で

$$
\nabla\phi=X(T),\qquad
\partial_T\phi=\frac{R_T-|X(T)|^2}{2}-\frac{l(q,T)}{2T}
$$

> が成立する。$l$ が滑らかな点では同じ式が $l$ に成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

空間方向の変分場は $Y_i(0)=0,Y_i(S)=e_i$ です。[第一変分公式](../PCP7/index.md#thm-pcp7-first-variation) の積分項は停留性から零なので、$d\Phi[e_i]=\langle U(S),e_i\rangle$。$2S$ で割って勾配の式が得られます。

時間方向は平方根時間 $S'$ を変数とします。上端が動く積分の微分は、上端の被積分関数

$$
\tfrac12|U(S)|^2+2S^2R_T
$$

と、区間内部の曲線変分の寄与の和です。$s$ を固定して $c(sS/S')$ を $S'$ で微分すると

$$
\left.\frac{\partial}{\partial S'}c(sS/S')\right|_{S'=S}
=-\frac{s}{S}U(s)=Y(s).
$$

第一変分公式により内部の寄与は境界項 $-|U(S)|^2$ です。端点での微分は左側から計算でき、滑らかな時間変更なので同じ導関数です。従って

$$
\frac{d\Phi}{dS'}\bigg|_{S'=S}
=2S^2R_T-\tfrac12|U(S)|^2.
$$

終点 $z=q$ を固定し、$\partial_T$ は $T'=T$ で評価した $T'$ の偏微分とします。$dS'/dT'=1/(2S')$ と $U(S)=2SX(T)$ を使えば

$$
\begin{aligned}
\partial_T\Phi&=\frac{2S^2R_T-\tfrac12|U(S)|^2}{2S}\\
&=S(R_T-|X(T)|^2),\\
\partial_T\phi&=\frac{\partial_T\Phi}{2S}-\frac{\Phi(q,T)}{4S^3}\\
&=\frac{R_T-|X(T)|^2}{2}-\frac{l(q,T)}{2T}.
\end{aligned}
$$

滑らかな $l$ と $\phi$ の差は接点で最小値零を持つため、一次微分は一致します。
<!-- proof-end -->

## 6. 第二変分の跡から微分不等式へ

Hessian の各方向を別々に評価するのではなく、正規直交基底で和を取ります。曲率項は Ricci 曲率へ、曲率の Hessian は Laplace 作用素へ変わり、接続の時間微分の項は消えます。

<a id="thm-pcp8-reduced-inequality"></a>

<!-- formal-statement-start -->
> **定理（簡約距離の微分不等式）**
>
> 滑らかな後退 Ricci フローを持つ連結閉多様体で、基点を固定して簡約距離 $l$ を定める。任意の $(q,T)$、$0<T<T_*$ において、上側支持関数 $\phi$ が存在し、接点で次の不等式を満たす。

$$
\partial_T\phi-\Delta\phi+|\nabla\phi|^2-R_T
+\frac{n}{2T}\ge0.
$$

> $l$ が滑らかな点では $\phi$ を $l$ に置き換えても成立する。
<!-- formal-statement-end -->

証明では、試験場 $Y_i$ の速度項を計算し、曲率発展式で空間 Laplace 作用素を時間微分へ変えます。最後に [L測地線方程式](../PCP7/index.md#thm-pcp7-l-geodesic)を使って積分を端点の量と最小費用へ還元します。

<!-- proof-start -->
### 証明

第5節の $\Phi$ を使います。終点での座標 $y$ は $g_T$ の正規座標です。[正規座標の性質](../../GEO/GEO14/index.md#thm-geo14-normal-coordinate-properties) から、原点で

$$
g_{ij}=\delta_{ij},\qquad \Gamma^k_{ij}=0
$$

です。従って時刻 $T$ を固定した Hessian の成分はそこで通常の二階偏微分と一致し、

$$
\Delta\Phi=\sum_i\frac{\partial^2\Phi}{\partial y_i^2}
$$

です。[第二変分公式](#thm-pcp8-second-variation) を $Y_i$ に適用します。後退時間表示では

$$
Y_i=\sqrt{\tau/T}E_i,\qquad
D_\tau E_i=-\operatorname{Ric}^\sharp E_i
$$

なので

$$
D_\tau Y_i=\sqrt{\tau/T}
\left(\frac{E_i}{2\tau}-\operatorname{Ric}^\sharp E_i\right).
$$

平方根時間の式から後退時間へ戻す際は

$$
D_sY_i=2\sqrt\tau D_\tau Y_i,\qquad
ds=\frac{d\tau}{2\sqrt\tau},\qquad
U=2\sqrt\tau X
$$

を用います。曲率項の係数は $-2\sqrt\tau$、速度項の係数は $2\sqrt\tau$、Hessian 項の係数は $\sqrt\tau$ となります。

各方向の二乗を展開します。正規直交基底では

$$
\begin{aligned}
\sum_i\langle E_i,\operatorname{Ric}^\sharp E_i\rangle&=R,\\
\sum_i|\operatorname{Ric}^\sharp E_i|^2&=|\operatorname{Ric}|^2
\end{aligned}
$$

なので、二乗和は

$$
\sum_i |D_\tau Y_i|^2
=\frac{\tau}{T}
\left(\frac{n}{4\tau^2}-\frac R\tau
+|\operatorname{Ric}|^2\right).
$$

曲率項の和は [Ricci 曲率の縮約の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) から

$$
-2\sqrt\tau\sum_i\langle\mathrm{Rm}(Y_i,X)X,Y_i\rangle
=-\frac{2\tau^{3/2}}T\operatorname{Ric}(X,X).
$$

第2節で示した接続変分の跡は零です。以上より

$$
\begin{aligned}
\Delta\Phi
=\frac1T\int_0^T\tau^{3/2}\bigg(
&\Delta R-2\operatorname{Ric}(X,X)\\
&+\frac{n}{2\tau^2}-\frac{2R}{\tau}
+2|\operatorname{Ric}|^2\bigg)d\tau.
\end{aligned}
$$

[スカラー曲率の発展式](../../RFL/RFL3/index.md#thm-rfl3-scalar-evolution) は前進時間で

$$
\partial_tR=\Delta R+2|\operatorname{Ric}|^2
$$

です。後退時間に直すと $\Delta R+2|\operatorname{Ric}|^2=-\partial_\tau R$ です。

$n$ の項は積分すると $n/\sqrt T$ となります。

残りを積分するため、曲線に沿う全微分と点を固定した偏微分を区別します。[L測地線方程式](../PCP7/index.md#thm-pcp7-l-geodesic) の後退時間表示と動く計量から

$$
\begin{aligned}
\frac{d}{d\tau}|X|^2
&=2\langle D_\tau X,X\rangle+2\operatorname{Ric}(X,X)\\
&=\langle\nabla R,X\rangle-2\operatorname{Ric}(X,X)
-\frac{|X|^2}{\tau}.
\end{aligned}
$$

曲線上の $R$ の全微分は $\partial_\tau R+\langle\nabla R,X\rangle$ です。差を取って $\tau^{3/2}$ を掛け、積の微分を行うと

$$
\begin{aligned}
\frac{d}{d\tau}[\tau^{3/2}(R-|X|^2)]
={}&\tau^{3/2}(\partial_\tau R+2\operatorname{Ric}(X,X))\\
&+\sqrt\tau\left(\tfrac32 R-\tfrac12|X|^2\right).
\end{aligned}
$$

この式を使うと、$n$ の項を除いた被積分関数は

$$
\begin{aligned}
&-\tau^{3/2}(\partial_\tau R+2\operatorname{Ric}(X,X))-2\sqrt\tau R\\
&=-\frac{d}{d\tau}[\tau^{3/2}(R-|X|^2)]
-\frac{\sqrt\tau}{2}(R+|X|^2).
\end{aligned}
$$

最後の項の積分は [L長さの定義](../PCP7/index.md#def-pcp7-l-length) により $-L(q,T)/2$ です。

$\tau\downarrow0$ で $X=U/(2\sqrt\tau)$ かつ $U$ は有界なので、境界項は

$$
\tau^{3/2}(R-|X|^2)=\tau^{3/2}R-\frac{\sqrt\tau}{4}|U|^2\longrightarrow0.
$$

全ての積分は $\tau=0$ 近傍で可積分です。従って

$$
\Delta\Phi=\frac{n}{\sqrt T}
+\sqrt T(|X(T)|^2-R_T)-\frac{L(q,T)}{2T}.
$$

$\Delta\phi=\Delta\Phi/(2\sqrt T)$ と [上側支持関数の終点微分](#prop-pcp8-support-derivatives) を使うと

$$
\Delta\phi=\frac{n}{2T}
+\frac{|X(T)|^2-R_T}{2}-\frac{l}{2T}.
$$

これを代入すると上側支持関数について不等式の左辺は零です。$l$ が滑らかなら接点で $\nabla l=\nabla\phi$、$\partial_T l=\partial_T\phi$、$\Delta l\le\Delta\phi$ なので不等式が得られます。
<!-- proof-end -->

この結果は、[上側支持関数の終点微分](#prop-pcp8-support-derivatives) と組み合わせると滑らかな点で次の二式にも整理できます。

$$
2\partial_T l+|\nabla l|^2-R+\frac lT=0,
$$

$$
2\Delta l-|\nabla l|^2+R+\frac{l-n}{T}\le0.
$$

第一式は第5節の時間微分に勾配の二乗を足したものです。第二式は第6節の Laplace 上界を二倍し、速度を勾配に置き換えたものです。

[平坦 Euclid 空間の簡約距離](../PCP7/index.md#prop-pcp7-flat-distance) から $\partial_T l=-|q-p|^2/(4T^2)$、$|\nabla l|^2=|q-p|^2/(4T^2)$、$\Delta l=n/(2T)$。曲率も零なので等号が成り立ちます。

## 7. 切断点を越えて積分する

次講では $l$ の指数から密度を作り、空間全体で積分します。切断点で微分できない場合を無視すると、二階微分の特異な寄与を失います。そこで上側支持関数の評価を試験関数との積分へ移します。

局所座標で局所可積分な関数 $f$ を分布として扱うとは、滑らかなコンパクト台付き試験関数 $\eta$ に $\int f\eta$ を対応させることです。分布微分は部分積分で定め、例えば

$$
\langle\partial_i f,\eta\rangle=-\int f\partial_i\eta
$$

です。この微分が局所可積分な関数で表されるならその関数を弱偏微分と呼びます。分布の不等式 $A\ge0$ は、任意の非負の試験関数 $\eta$ に対して $\langle A,\eta\rangle\ge0$ となることを意味します。

<a id="thm-pcp8-distribution"></a>

<!-- formal-statement-start -->
> **定理（簡約距離と簡約密度の分布不等式）**
>
> 前節と同じ閉多様体上の滑らかな後退 Ricci フローで、$0<\tau<T_*$ とする。$l$ は局所 Lipschitz であり、分布の意味で

$$
\partial_\tau l-\Delta l+|\nabla l|^2-R+\frac n{2\tau}\ge0
$$

> が成立する。さらに $u=(4\pi\tau)^{-n/2}e^{-l}$ に対して

$$
(\partial_\tau-\Delta+R)u\le0
$$

> が分布の意味で成立する。ここで勾配はほとんど至る所で存在する弱勾配を使い、分布不等式は非負の滑らかなコンパクト台付き試験関数との対が同じ符号を持つことを意味する。
<!-- formal-statement-end -->

滑らかな上側支持関数を用意できるだけでなく、それらの微分が局所的に一様に有界なことを使います。切断点の形や測度を前提にしない方法です。

<!-- proof-start -->
### 証明

**上側支持関数の一様性。** 時刻が零から離れたコンパクトな座標近傍を取ります。第4節の速度評価により、そこに終点を持つ全最小曲線の初速度は有界です。常微分方程式の係数と計量はコンパクトな時空間で滑らかです。第5節の試験場と指数写像は、初速度・終端時刻・終点での枠の選択がコンパクト集合内にあれば一様に滑らかです（枠は座標近傍で滑らかに選択できます）。指数写像とその逆は対角近傍で一様な半径で使えます。従って各接点で得られる上側支持関数は、一様な小さい座標球で三階までの微分が有界です。

接点 $a,b$ が十分近いとき、それぞれの上側支持関数を $\phi_a,\phi_b$ とすると

$$
l(b)-l(a)\le\phi_a(b)-\phi_a(a)\le C|b-a|
$$

であり、$a,b$ を交換して下界も得ます。従って $l$ は局所 Lipschitz です。各座標軸方向の制限は絶対連続なので、一変数の Lipschitz 関数のほとんど至る所での微分可能性と [Fubini](../../../解析系/F0/F0-00D2C/index.md#thm-f0-00d2c-02) の定理から、全座標偏微分が同時にほとんど至る所で存在します。その点では上側支持関数の偏微分と一致します。軸に沿う部分積分から、これらは弱偏微分でもあります。

**差分で二階微分を移す。** 局所座標 $x$ で $\partial_i=\partial/\partial x^i$ と書き、時刻を固定します。Hessian の成分は $\partial_i\partial_j f-\Gamma^m_{ij}\partial_m f$ なので

$$
\Delta f=a^{ij}\partial_i\partial_j f+b^m\partial_m f,\qquad
a^{ij}=g^{ij},\quad b^m=-g^{ij}\Gamma^m_{ij}.
$$

滑らかな局所正規直交枠を $v_k=v_k^i\partial_i$ とします。二つの共変ベクトル $\alpha,\beta$ の逆計量による内積は $\sum_k\alpha(v_k)\beta(v_k)$ です。

特に $\alpha=dx^i,\beta=dx^j$ とすれば

$$
a^{ij}=\sum_kv_k^iv_k^j
$$

となり、各枠方向での二階差分により Laplace 作用素の二階部分を近似できます。$h>0$ に対して

$$
\begin{aligned}
D_h f(x,\tau)={}&\sum_k
\frac{f(x+hv_k,\tau)+f(x-hv_k,\tau)-2f(x,\tau)}{h^2}\\
&+\frac{f(x+hb,\tau)-f(x,\tau)}h
\end{aligned}
$$

と置きます。この節の $D_h$ は第2節の共変微分とは別の空間差分演算子です。方向は中心 $(x,\tau)$ で評価し固定します。$B_h f=(f(x,\tau)-f(x,\tau-h))/h$ は空間点を固定した後退時間差分です。

上側支持関数に対して、接点で $D_h l\le D_h\phi$、$B_h l\ge B_h\phi$ です。Taylor 展開の剰余は上側支持関数の一様微分界から $O(h)$ です。偏微分が存在する点で勾配を一致させ、[微分不等式](#thm-pcp8-reduced-inequality) を使うと

$$
B_h l-D_h l+|\nabla l|^2-R+\frac n{2\tau}\ge-Ch
$$

がほとんど至る所で成立します。

これを非負の滑らかなコンパクト台付き試験関数 $\eta$ で積分します。座標 Lebesgue 測度を用い、時刻も積分します。

差分を試験関数へ移せることを確認します。滑らかなベクトル $v(x,\tau)$ に対し $x\mapsto x+hv(x,\tau)$ は小さい $h$ で台の近傍で可逆です。変数変換後の試験関数は、逆写像とその Jacobian を含めて

$$
\eta-h\partial_i(v^i\eta)
+\frac{h^2}{2}\partial_i\partial_j(v^iv^j\eta)+O(h^3)
$$

と展開されます。係数は滑らかな関数 $F$ に対する

$$
\int F(x+hv)\eta\,dx
$$

を $h$ で二回微分して、空間部分積分を一回・二回行えば確認できます。逆写像と Jacobian が滑らかなので剰余はコンパクト台上で一様です。

$-h$ の式も足せば一次項が消えます。これを各 $v_k$ と $b$ に適用して

$$
\int l\left\{\partial_i\partial_j(a^{ij}\eta)
-\partial_i(b^i\eta)\right\}dx\,d\tau
$$

が $\int D_h l\,\eta$ の極限となります。時間差分も変数変換によって

$$
\int B_h l\,\eta\longrightarrow-\int l\partial_\tau\eta
$$

です。局所有界な $l$ と一様剰余により極限交換が正当化されます。よって求める分布不等式が成立します。

座標での試験関数に正の滑らかな体積密度 $\rho=\sqrt{\det(g_{ij})}$ を掛ければ、Riemann 体積による表現にも変換できます。[体積要素の変分](../../RFL/RFL2/index.md#prop-rfl2-volume-variation) から後退時間で

$$
\partial_\tau\rho=R\rho
$$

なので、例えば $\partial_\tau l$ の分布と試験関数 $\zeta$ の対は

$$
-\int l(\partial_\tau\zeta+R\zeta)\,d\mu_{g_\tau}\,d\tau
$$

となります。空間方向は各時刻の体積で部分積分するため $\Delta$ は自己共役です。

**密度への変換。** 各接点の上側支持関数から $\psi=(4\pi\tau)^{-n/2}e^{-\phi}$ を作ると、これは $u$ の下から接する滑らかな関数です。微分して

$$
\begin{aligned}
\partial_\tau\psi&=\psi(-n/(2\tau)-\partial_\tau\phi),\\
\nabla\psi&=-\psi\nabla\phi,\\
\Delta\psi&=-\langle\nabla\psi,\nabla\phi\rangle-\psi\Delta\phi\\
&=\psi(-\Delta\phi+|\nabla\phi|^2).
\end{aligned}
$$

従って $(\partial_\tau-\Delta+R)\psi\le0$。この下から接する関数の微分界も局所的に一様です。下から接するため今度は

$$
B_h u\le B_h\psi,\qquad D_h u\ge D_h\psi
$$

となり、接点で $B_hu-D_hu+Ru\le Ch$ を得ます。先ほどと同じ試験関数への差分移動で極限を取れば密度の分布不等式が成立します。

[共役熱方程式](../PCP1/index.md#def-pcp1-conjugate-heat) と同じ作用素です。上の体積表示では時間微分の体積補正 $-Ru$ と作用素の $+Ru$ が相殺するため、

$$
\int u(-\partial_\tau\zeta-\Delta\zeta)\,d\mu_{g_\tau}\,d\tau\le0
$$

となります。ここで $\zeta\ge0$ は時間区間の内側にコンパクト台を持つ滑らかな試験関数です。
<!-- proof-end -->

例えば平坦円の対蹠点近傍で角度を $\pi+x$ と書くと

$$
l(x,T)=\frac{(\pi-|x|)^2}{4T}.
$$

右微分は $-\pi/(2T)$、左微分は $\pi/(2T)$ です。二階分布微分は通常の $1/(2T)$ に加え、差 $-\pi/T$ の Dirac 質量を持ちます。

したがって $-\Delta l$ の特異部分は正です。この例は上側支持関数の向きと分布不等式の符号が対応することを示します。

## 8. 演習

<a id="ex-pcp8-a01"></a>

### PCP8-A01 平坦な第二変分

- Level: A

平坦空間で $Y(s)=sV/S$ としたとき、第二変分を求めよ。

<!-- solution-start -->
[第二変分公式](#thm-pcp8-second-variation) では曲率・接続変分が零です。$D_sY=V/S$ なので

$$
\delta^2\mathcal L=\int_0^S |V|^2/S^2\,ds=|V|^2/S.
$$

これは $L=|q-p|^2/(2S)$ の $V$ 方向の二階微分です。
<!-- solution-end -->

<a id="ex-pcp8-a02"></a>

### PCP8-A02 L-Jacobi 場の初期値

- Level: A

平坦空間で $J(0)=0,D_sJ(0)=w$ を満たす L-Jacobi 場と、その終点写像の微分を求めよ。

<!-- solution-start -->
[L-Jacobi 方程式](#thm-pcp8-jacobi-equation) の曲率項が全て零なので $J''=0$。一回積分して $J'=w$、二回目で $J=sw$ です。従って $dF_T(v)w=Sw$。$S>0$ なのでこの微分は可逆です。
<!-- solution-end -->

<a id="ex-pcp8-a03"></a>

### PCP8-A03 動く正規直交枠

- Level: A

二次元の丸い球面で $g_\tau=(a+2\tau)g_{\rm unit}$、$a>0$ とする。定点曲線に沿って単位枠 $E_i$ を具体的に求めよ。

<!-- solution-start -->
[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から $\operatorname{Ric}=g_{\rm unit}$。固定点で $g_{\rm unit}$ の正規直交基底 $f_i$ を取り、

$$
E_i(s)=(a+2s^2)^{-1/2}f_i
$$

と置くと内積は $\delta_{ij}$ です。微分は $-2s(a+2s^2)^{-3/2}f_i$。一方 $\operatorname{Ric}^\sharp E_i=(a+2s^2)^{-1}E_i$ です。定点曲線では共変微分の接続速度項が零なので

$$
D_sE_i=\frac{dE_i}{ds}=-2s(a+2s^2)^{-3/2}f_i
=-2s\operatorname{Ric}^\sharp E_i.
$$
<!-- solution-end -->

<a id="ex-pcp8-a04"></a>

### PCP8-A04 時刻微分

- Level: A

平坦空間で $p=0$、$|q|=3$、$T=2$ のとき、$l,\partial_T l,|\nabla l|^2$ を求めよ。

<!-- solution-start -->
[平坦 Euclid 空間の簡約距離](../PCP7/index.md#prop-pcp7-flat-distance) は $l=|q|^2/(4T)$ です。

$$
l=9/8,\quad
\partial_T l=-9/(4T^2)=-9/16,\quad
|\nabla l|^2=|q|^2/(4T^2)=9/16.
$$

従って時刻微分と勾配の二乗は打ち消し合います。
<!-- solution-end -->

<a id="ex-pcp8-b01"></a>

### PCP8-B01 接続変分の跡

- Level: B

$A_s$ の第2節の式を縮約し、正規直交基底で跡が零になる理由を説明せよ。

<!-- solution-start -->
$V=W=E_i$ として和を取ると、最初の二項は各々 $(\operatorname{div}\operatorname{Ric})(Z)$、第三項は $-dR(Z)$ です。

$$
\left\langle\sum_i A_s(E_i,E_i),Z\right\rangle
=2s(2\operatorname{div}\operatorname{Ric}-dR)(Z).
$$

[Ricci フローで用いる Bianchi 恒等式の縮約](../../RFL/RFL3/index.md#prop-rfl3-contracted-bianchi) で $\operatorname{div}\operatorname{Ric}=dR/2$ なので、全ての $Z$ との内積が零となります。個々の $A_s(E_i,E_i)$ が零という意味ではありません。
<!-- solution-end -->

<a id="ex-pcp8-b02"></a>

### PCP8-B02 試験場の選択

- Level: B

平坦空間で $Y(s)=(s/S)^2 V$ を選んだ場合の第二変分を求め、A01 と比較せよ。

<!-- solution-start -->
$D_sY=2sV/S^2$ なので [第二変分公式](#thm-pcp8-second-variation) は

$$
\delta^2\mathcal L=\frac{4|V|^2}{S^4}\int_0^S s^2 ds
=\frac{4|V|^2}{3S}.
$$

A01 の $|V|^2/S$ の $4/3$ 倍です。両者の終点変分は同じですが、曲線の内部の選択で上界が変わります。$V\ne0$ なら二次の試験場は真の Hessian を過大評価します。
<!-- solution-end -->

<a id="ex-pcp8-b03"></a>

### PCP8-B03 対蹠点での分布微分

- Level: B

平坦円の対蹠点近傍で $l=(\pi-|x|)^2/(4T)$ とする。$l''$ の特異部分を部分積分で求めよ。

<!-- solution-start -->
プライムは時刻 $T$ を固定した $x$ 微分です。

$$
l'(x)=
\begin{cases}
(\pi+x)/(2T)&(x<0),\\
-(\pi-x)/(2T)&(x>0).
\end{cases}
$$

零を含む小区間に台を持つ滑らかな試験関数 $\eta$ に対して $-\int l'\eta'$ を両側に分割して部分積分します。通常の微分は両側で $1/(2T)$。

試験関数の台を含む区間を $(-\varepsilon,\varepsilon)$ とすれば

$$
\begin{aligned}
-\int_{-\varepsilon}^{\varepsilon}l'\eta'\,dx
={}&\int_{-\varepsilon}^0\frac{\eta}{2T}\,dx
+\int_0^\varepsilon\frac{\eta}{2T}\,dx\\
&-l'(0-)\eta(0)+l'(0+)\eta(0).
\end{aligned}
$$

零での境界項は

$$
(l'(0+)-l'(0-))\eta(0)=-\pi\eta(0)/T.
$$

従って $l''=1/(2T)-(\pi/T)\delta_0$ です。負の特異項は $\partial_T l-\Delta l$ に正の寄与を与えます。
<!-- solution-end -->

<a id="ex-pcp8-b04"></a>

### PCP8-B04 密度への変換

- Level: B

滑らかな $l$ について、$u=(4\pi\tau)^{-n/2}e^{-l}$ の共役熱作用素を $l$ で表示し、不等式の向きを確認せよ。

<!-- solution-start -->
$\partial_\tau u=u(-n/(2\tau)-\partial_\tau l)$、$\nabla u=-u\nabla l$ です。後者の発散を取ると $\Delta u=u(|\nabla l|^2-\Delta l)$。従って

$$
(\partial_\tau-\Delta+R)u
=-u\left(\partial_\tau l-\Delta l+|\nabla l|^2-R+\frac n{2\tau}\right).
$$

[簡約距離の微分不等式](#thm-pcp8-reduced-inequality) により括弧内は非負、$u>0$ なので全体は非正です。
<!-- solution-end -->

<a id="ex-pcp8-c01"></a>

### PCP8-C01 丸い球面の定点曲線で跡の上界を検算

- Level: C

二次元球面で $g_\tau=(a+2\tau)g_{\rm unit}$、$a>0$ とする。基点を終点にした定点曲線を選び、試験場の第二変分の跡を積分表示と端点表示で照合せよ。

<!-- solution-start -->
[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から曲率は空間的に一定で $R=2/(a+2\tau)$。運動項は非負なので定点曲線は最小です。

$X=0$、$n=2$ であり、$R$ の空間 Hessian と曲率速度項は零です。$b(\tau)=a+2\tau$ と置くと

$$
\operatorname{Ric}^\sharp=b^{-1}\mathrm{Id},\qquad
|\operatorname{Ric}|^2=\frac{2}{b^2}.
$$

[第二変分の跡の計算](#thm-pcp8-reduced-inequality) に代入すれば

$$
\Delta\Phi=\frac1T\int_0^T
\left(\tau^{-1/2}-4\sqrt\tau/b+4\tau^{3/2}/b^2\right)d\tau.
$$

一方、$d(2\tau^{3/2}/b)/d\tau=3\sqrt\tau/b-4\tau^{3/2}/b^2$ なので、被積分関数は

$$
\tau^{-1/2}-\sqrt\tau/b
-\frac{d}{d\tau}(2\tau^{3/2}/b).
$$

積分の第一項は $2\sqrt T$、第二項の積分は $-L/2$（$L=\int_0^T2\sqrt\tau/b\,d\tau$）、第三項は $-2T^{3/2}/b(T)$ です。下端は零です。従って

$$
\Delta\Phi=\frac2{\sqrt T}-\frac{L}{2T}-\sqrt T R_T.
$$

これは第6節の端点表示に $X=0,n=2$ を入れた値と一致します。真の $\Delta L$ とは上側支持関数を介した上界である点に注意します。
<!-- solution-end -->

## 9. 次の講義へ

この講義では、時間依存接続の交換補正から第二変分を求め、正規直交枠に沿う試験場の跡を計算しました。得られた密度の分布不等式を、次講では時間とともに変わる体積要素に対して積分します。

参考：Perelman, *The entropy formula for the Ricci flow and its geometric applications*, §7（arXiv:math/0211159）。固定計量の距離比較との対応は [RCG3 の Laplace 比較定理](../../RCG/RCG3/index.md#thm-rcg3-laplacian-comparison) を参照してください。
