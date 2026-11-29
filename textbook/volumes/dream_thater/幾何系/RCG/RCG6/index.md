# RCG6 局所Sobolev・等周・調和座標と正則性

## 1. 座標の大きさと解析定数

[RCG5の単射半径下界](../RCG5/index.md#cor-rcg5-uniform-injectivity)は、曲率の上下界と体積下界から、正規座標を使える大きさを保証しました。一方、方程式の解や計量の収束を調べるには、座標でのノルム比較と係数の微分の評価が必要です。例えば平面を激しく伸縮する座標で表すと、曲率は0のままなのに計量の座標成分の微分は大きくなります。

本講では、実数値関数を扱い、$(M,g)$ を滑らかな境界なしの $n\ge2$ 次元 Riemann 多様体とします。座標を

$$
x=(x^1,\ldots,x^n):U\to D\subset\mathbb R^n
$$

とします。[Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric)の座標基底 $e_i=\partial/\partial x^i$ における成分を $g_{ij}=g(e_i,e_j)$、計量行列を $G=(g_{ij})$、その逆行列を $(g^{ij})$ とします。

関数の座標表示の偏微分は $\partial_i=\partial/\partial x^i$ と略記し、他の座標変数を固定します。$\partial v=(\partial_1v,\ldots,\partial_nv)$ は Euclid 座標での偏微分の配列です。添字は1から $n$ まで、縮約する添字は和を取り、必要に応じて和を明記します。

接ベクトルの成分を $\xi=(\xi^i)$ とすると、その長さの二乗は $g_{ij}\xi^i\xi^j$ です。座標上の Euclid 長さとこの長さの比を両側から押さえる条件を

$$
Q^{-1}|\xi|^2\le g_{ij}(x)\xi^i\xi^j\le Q|\xi|^2
\qquad(Q\ge1)
$$

とします。これを $Q^{-1}I\le G\le QI$ と略記します。実際、正規直交固有基底において $\xi=\sum_a c_a v_a$ と展開すれば、

$$
|\xi|^2=\sum_a c_a^2,\qquad
\xi^{\mathsf T}G\xi=\sum_a\lambda_a c_a^2.
$$

したがって全ての $\xi$ に対する計量比較は各固有値 $\lambda_a\in[Q^{-1},Q]$ と同値です。逆行列は同じ固有基底で固有値 $1/\lambda_a$ を持つので同じ上下界を満たします。[勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate)と[体積の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate)から

$$
|\nabla_g u|_g^2=g^{ij}\partial_i u\partial_j u,\qquad
dV_g=\rho\,dx,\quad \rho=\sqrt{\det G}
$$

です。固有値の積が行列式だから

$$
Q^{-n/2}\le\rho\le Q^{n/2}.
$$

すなわち関数の積分と微分のノルムを同時に比較できます。以下の $L^p_g$ は体積 $dV_g$ によるノルム、添字 $e$ は Euclid の体積と長さによるノルムです。ベクトル場のノルムでは各点の計量による長さを積分します。

$C_c^\infty(U)$ は $U$ の内部にコンパクトな台を持つ滑らかな関数の空間、$p^*=np/(n-p)$ は [Sobolev 共役指数](../../../解析系/GPDE/GPDE5/index.md#def-gpde5-sobolev-conjugate)です。

<a id="thm-rcg6-local-sobolev"></a>

<!-- formal-statement-start -->
> **定理（計量比較による局所Sobolev不等式）**
>
> 滑らかな $n\ge2$ 次元 Riemann 多様体の座標近傍 $U$ を取り、計量行列 $G$ が $Q\ge1$ に対して $Q^{-1}I\le G\le QI$ を満たすとする。$1\le p<n$、$p^*=np/(n-p)$ とする。任意の $u\in C_c^\infty(U)$ に対し、次が成り立つ。

$$
\|u\|_{L^{p^*}_g(U)}
\le C_{n,p}Q^{n/p}\|\nabla_g u\|_{L^p_g(U)}.
$$

> ここで $C_{n,p}$ は Euclid 空間の Sobolev 不等式の定数であり、座標近傍の半径には依存しない。
<!-- formal-statement-end -->

半径の異なる球でも、同じ $Q$ が使えれば定数を共通にできます。鍵は関数を座標の外へ0で延長して、[R^d上のSobolev不等式](../../../解析系/GPDE/GPDE5/index.md#thm-gpde5-sobolev-rd)を適用することです。

<!-- proof-start -->
### 証明

座標表示した関数を $v=u\circ x^{-1}$ とし、$D$ 外で0とします。台が $D$ にコンパクトに含まれるためこの延長は滑らかです。体積密度の上界から

$$
\|u\|_{L^{p^*}_g}\le Q^{n/(2p^*)}\|v\|_{L^{p^*}_e}.
$$

逆計量の下界より $|\partial v|\le Q^{1/2}|\nabla_g u|_g$ で、体積密度の下界から $dx\le Q^{n/2}dV_g$ です。従って

$$
\|\partial v\|_{L^p_e}
\le Q^{1/2+n/(2p)}\|\nabla_g u\|_{L^p_g}.
$$

[Euclid 空間の Sobolev 不等式](../../../解析系/GPDE/GPDE5/index.md#thm-gpde5-sobolev-rd)を $v$ に適用して両評価を合成します。$1/p^*=1/p-1/n$ なので $Q$ の指数は

$$
\frac{n}{2p^*}+\frac12+\frac{n}{2p}=\frac np.
$$

これで結論を得ます。
<!-- proof-end -->

$n\ge3$ なら $p=2$ を選んで指数 $2n/(n-2)$ を得ます。$n=2$ ではこの代入は許されません。例えば $p=4/3$ なら $p^*=4$ です。いずれも台の条件が重要であり、有限体積の領域で定数関数まで許せば勾配だけによる評価は成立しません。

座標像が Euclid 球 $B_e(0,r)$ を含むとします。$B_e(0,r/2)$ 上で1、球 $B_e(0,r)$ にコンパクト台を持つ滑らかな関数 $0\le\chi\le1$ を、固定した単位球上の関数の拡大縮小で取ります。$|\partial\chi|\le c/r$ です。

$u$ が球全体で滑らかなら積 $\chi u$ に[局所Sobolev不等式](#thm-rcg6-local-sobolev)を適用でき、

$$
\|u\|_{L^{p^*}_g(B_e(0,r/2))}
\le C_{n,p}Q^{n/p}
\bigl(\|\nabla_g u\|_{L^p_g(B_e(0,r))}
+cQ^{1/2}r^{-1}\|u\|_{L^p_g(B_e(0,r))}\bigr)
$$

となります。ここでは座標像上で積分を記述しています。積の微分は $\nabla_g(\chi u)=\chi\nabla_g u+u\nabla_g\chi$ で、逆計量の上界から $|\nabla_g\chi|_g\le cQ^{1/2}/r$ です。したがって定数関数に対しても矛盾しません。

### スケールを確かめる

$v(y)=u(ry)$ とすると、変数変換 $x=ry$ により

$$
\|u\|_{L^{p^*}(B_e(0,r))}
=r^{n/p^*}\|v\|_{L^{p^*}(B_e(0,1))},
$$

$$
\|\partial u\|_{L^p(B_e(0,r))}
=r^{n/p-1}\|\partial v\|_{L^p(B_e(0,1))}.
$$

ここでは $r>0$ とし、$L^p$ と $\partial$ は Euclid のものです。次の連鎖律と体積変換を使いました。

$$
\partial_{y^i}v(y)=r(\partial_{x^i}u)(ry),
\qquad dx=r^n dy.
$$

二つの指数は一致します。切断で現れる $r^{-1}\|u\|_{L^p}$ も同じ指数を持ちます。半径が縮むとこの低階項が大きくなるのは、解析のスケールを揃えるためです。

## 2. 体積と境界面積

体積を持つ滑らかな領域の指示関数を、境界の近くだけ滑らかに変化する関数で近似すると、勾配の積分は境界面積へ近づきます。これが $p=1$ の不等式と等周評価の接点です。ここで $\operatorname{Area}_g$ は境界に制限した計量による $(n-1)$ 次元体積です。

<a id="cor-rcg6-local-isoperimetry"></a>

<!-- formal-statement-start -->
> **系（計量比較による局所等周不等式）**
>
> 滑らかな $n\ge2$ 次元 Riemann 多様体の、$Q\ge1$ に対して $Q^{-1}I\le G\le QI$ を満たす座標近傍 $U$ 内に、閉包がコンパクトに含まれる滑らかな境界を持つ開領域 $E$ を取る。このとき

$$
\operatorname{Vol}_g(E)^{(n-1)/n}
\le C_{n,1}Q^{n-1}\operatorname{Area}_g(\partial E).
$$
<!-- formal-statement-end -->

体積を境界の少ない形に詰め込めないという局所的な制約です。領域が座標の外へはみ出す場合には、同じ議論だけで面積を評価できません。

<!-- proof-start -->
### 証明

座標像 $F=x(E)$ の境界は滑らかでコンパクトです。Euclid の外向き単位法線を $\nu$ とします。境界の点 $z$ と距離パラメータ $t$ による写像を

$$
\Phi(z,t)=z+t\nu(z)
$$

と置きます。$t=0$ で接方向と法線方向を独立に写します。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)を境界を表す局所座標と $t$ に適用し、境界のコンパクト性を使うと、十分小さい共通の幅で一対一な境界近傍を与えます。

もし幅を0に近づけても衝突が続けば、二つの境界点は同一点へ近づき、その点の局所逆の一意性に反します。

体積要素は $J(z,t)dS_e(z)dt$ となり、$J(z,0)=1$ です。実際、$t=0$ では正規直交接基底の各ベクトルと単位法線がそのまま微分写像の列になるため、体積の倍率は1です。幅は $\overline F$ の外側への帯が $D$ に収まるようにも選びます。

滑らかな単調減少関数 $\eta$ を、$s\le0$ で1、$s\ge1$ で0となるよう選びます。$F$ 内で1、外側の幅 $\varepsilon$ の帯で $\eta(t/\varepsilon)$、それ以外で0となる $v_\varepsilon$ は滑らかなコンパクト台を持ちます。

逆写像の距離パラメータを $t=t(x)$ と書くと、$t$ の勾配は $\nu(z)$ です。実際、接ベクトル $w$ に対する微分は

$$
d_z\Phi(w)=w+t\,d\nu_z(w)
$$

であり、$|\nu|^2=1$ を微分すると $d\nu_z(w)$ も $\nu(z)$ と直交します。

一方、$z$ を固定した偏微分は $\partial_t\Phi=\nu(z)$ です。従って $dt$ は接方向の像で0、法線方向で1となります。

$\eta'$ は一変数関数 $\eta$ の通常の導関数です。連鎖律で

$$
\partial v_\varepsilon=\varepsilon^{-1}\eta'(t/\varepsilon)\nu(z)
$$

となり、$t=\varepsilon s$ の置換積分で $dt=\varepsilon ds$ となります。従って

$$
\int_{\mathbb R^n}|\partial v_\varepsilon|\,dx
=\int_{\partial F}\int_0^1|\eta'(s)|J(z,\varepsilon s)\,ds\,dS_e.
$$

$J(z,\varepsilon s)\to1$ はコンパクト性から一様で、単調性より $\int_0^1|\eta'(s)|\,ds=\eta(0)-\eta(1)=1$ です。この積分では $s$ を動かしています。よって右辺は $\operatorname{Area}_e(\partial F)$ へ収束します。

関数自身はほとんど至るところで指示関数へ収束し、共通の有界な台と上界1を持つので、$L^{n/(n-1)}$ ノルムは $\operatorname{Vol}_e(F)^{(n-1)/n}$ へ収束します。

[W11 Sobolev 不等式](../../../解析系/GPDE/GPDE5/index.md#thm-gpde5-w11-sobolev)を各 $v_\varepsilon$ に適用して極限を取ります。体積比較より

$$
\operatorname{Vol}_g(E)^{(n-1)/n}
\le Q^{(n-1)/2}\operatorname{Vol}_e(F)^{(n-1)/n}.
$$

境界の Euclid 正規直交接基底を $w_1,\ldots,w_{n-1}$ とし、列に並べた行列を $W$ とします。制限計量の行列は $W^{\mathsf T}GW$ です。任意の $c\in\mathbb R^{n-1}$ について $|Wc|=|c|$ であり、

$$
Q^{-1}|c|^2\le c^{\mathsf T}W^{\mathsf T}GWc\le Q|c|^2.
$$

従ってこの行列の固有値も $[Q^{-1},Q]$ に入ります。その行列式の平方根が面積密度なので

$$
\operatorname{Area}_e(\partial F)
\le Q^{(n-1)/2}\operatorname{Area}_g(\partial E).
$$

二つの比較と Euclid の評価を合わせれば結論です。
<!-- proof-end -->

例えば Euclid 球の体積は $\omega_n r^n$、面積は $n\omega_n r^{n-1}$ です（$\omega_n$ は単位球体積）。体積の $(n-1)/n$ 乗と面積の比は $1/(n\omega_n^{1/n})$ で、半径に依存しません。

## 3. 座標関数を方程式で選ぶ

局所座標は単に点へ番号を付ける道具ですが、その番号自身に方程式を課すと計量の方程式が簡単になります。[Laplace–Beltrami 作用素の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate)を使い、符号を $\Delta_g=\operatorname{div}_g\nabla_g$ とします。具体的には

$$
\Delta_g f=\rho^{-1}\partial_i(\rho g^{ij}\partial_j f).
$$

$\Gamma^k_{ij}$ は [Levi-Civita 接続の Christoffel 係数](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel)です。関数 $f$ の Hessian は二階の共変微分で、その成分は $\partial_i\partial_j f-\Gamma^k_{ij}\partial_k f$ です。

関数が調和であるとは $\Delta_g f=0$ を満たすことです。座標としての微分同相性に加え、各成分がこの方程式を満たすものを選びます。

<a id="def-rcg6-harmonic-coordinates"></a>

<!-- formal-statement-start -->
> **定義（調和座標）**
>
> Riemann 多様体の滑らかな座標写像 $x:U\to D\subset\mathbb R^n$ が、各座標関数について

$$
\Delta_g x^k=0\qquad(1\le k\le n)
$$

> を満たすとき、調和座標という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rcg6-harmonic-coordinates -->
**定義の確認**：Euclid 空間の標準座標 $x^k(y)=y^k$ は恒等写像なので開集合上の滑らかな微分同相です。

標準座標基底の内積は $g_{ij}=\delta_{ij}$（添字が等しいとき1、異なるとき0）なので $G=I$、$G^{-1}=I$、$\rho=1$ です。[Laplace–Beltrami の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate)に代入すると

$$
\Delta_g f=\sum_i\partial_i^2 f.
$$

全ての $i,k$ で $\partial_i x^k=\delta_i^k$ は定数であり、$\partial_i^2 x^k=0$ です。従って全座標関数が調和です。
<!-- definition-example-end -->

同じ Euclid 平面でも $y^1=x^1+(x^1)^3$、$y^j=x^j$（$j>1$）は調和座標ではありません。

第一成分の微分は $1+3(x^1)^2>0$、両端で無限大と負の無限大に向かうので[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)により滑らかな逆を持つ座標ですが、$\Delta_e y^1=6x^1$ です。曲率が0でも任意の座標が調和になるわけではありません。

<a id="prop-rcg6-harmonic-gauge"></a>

<!-- formal-statement-start -->
> **命題（調和座標条件の接続係数表示）**
>
> 滑らかな Riemann 多様体の座標 $x$ が調和座標であるための必要十分条件は、各 $k$ について次が成り立つことである。

$$
g^{ij}\Gamma^k_{ij}=0.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

座標関数 $x^k$ 自身を Hessian に代入すると $\partial_i x^k=\delta_i^k$、$\partial_i\partial_j x^k=0$ です。従って

$$
(\nabla^2 x^k)_{ij}=-\Gamma^k_{ij},\qquad
\Delta_g x^k=-g^{ij}\Gamma^k_{ij}.
$$

最後の等式は Hessian の計量による跡です。発散形からも確認できます。[計量整合性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility)により

$$
\partial_i g_{ab}=\Gamma^c_{ia}g_{cb}+\Gamma^c_{ib}g_{ac}.
$$

行列式を各列について微分すると $\partial_i(\det G)=(\det G)g^{ab}\partial_i g_{ab}$ なので、

$$
\partial_i\rho=\tfrac12\rho g^{ab}\partial_i g_{ab}
=\rho\Gamma^a_{ia}.
$$

逆計量についても [テンソルの共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate) と計量整合性から

$$
0=\nabla_i g^{ik}
=\partial_i g^{ik}+\Gamma^i_{ia}g^{ak}+\Gamma^k_{ia}g^{ia}.
$$

従って発散形の座標表示に現れる一次係数は

$$
\rho^{-1}\partial_i(\rho g^{ik})
=\Gamma^a_{ia}g^{ik}+\partial_i g^{ik}
=-g^{ia}\Gamma^k_{ia}.
$$

これでも同じ式を得ます。全ての $k$ で左辺が0であることと右辺が0であることは同値です。
<!-- proof-end -->

この条件は接続係数一つ一つが0という意味ではなく、計量で縮約した $n$ 個の条件です。

## 4. Ricci 曲率は計量の楕円型方程式になる

[Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)は Riemann 曲率の跡です。方程式のうち最高階の微分を含む部分を主部と呼びます。曲率を計量成分の二階微分から計算すると、一般座標では複数の方向の混合微分が残ります。調和座標では前節の条件を微分して、この混合項を取り除けます。

<a id="thm-rcg6-ricci-harmonic"></a>

<!-- formal-statement-start -->
> **定理（調和座標におけるRicci曲率の主部）**
>
> 滑らかな Riemann 多様体の調和座標で、正曲率球面の Ricci 曲率を正とする規約を用いる。このとき各計量成分は

$$
\operatorname{Ric}_{ij}
=-\tfrac12 g^{ab}\partial_a\partial_b g_{ij}
+P_{ij}(G^{-1},\partial G)
$$

> を満たす。$P_{ij}$ は計量と逆計量の成分を係数とし、計量の一階微分について二次の式である。
<!-- formal-statement-end -->

最高階微分を含む部分を主部といい、ここでは各成分に共通の係数行列 $(g^{ab})$ が現れます。

$Q^{-1}I\le G\le QI$ なら、主部を $-2$ 倍して係数行列を $(g^{ab})$ としたとき、共変成分を並べた実数列 $(\xi_a)$ に対する二次形式は

$$
Q^{-1}|\xi|^2\le g^{ab}\xi_a\xi_b\le Q|\xi|^2
$$

を満たします。このように正の共通定数で挟めることが [一様楕円性](../../../解析系/GPDE/GPDE8/index.md#def-gpde8-uniform-ellipticity)です。

<!-- proof-start -->
### 証明

[曲率の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate)と[Ricci縮約の規約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)を用います。添字を下げた接続係数を

$$
L_{bij}=g_{bk}\Gamma^k_{ij}
=\tfrac12(\partial_i g_{bj}+\partial_j g_{bi}-\partial_b g_{ij})
$$

と書きます。これは計量整合性と接続の対称性から得られる [Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel)です。曲率の座標成分を $R(\partial_a,\partial_j)\partial_i=R^b{}_{iaj}\partial_b$ と書くと、Ricci 成分はその線形写像の跡 $R^a{}_{iaj}$ です。従って

$$
\operatorname{Ric}_{ij}
=\partial_a\Gamma^a_{ij}-\partial_j\Gamma^a_{ia}
+\Gamma^a_{ab}\Gamma^b_{ij}-\Gamma^a_{jb}\Gamma^b_{ia}.
$$

ここで $\Gamma^a_{ij}=g^{ab}L_{bij}$ を代入して積の微分を行います。二階微分が出る部分は

$$
g^{ab}(\partial_a L_{bij}-\partial_j L_{bia}).
$$

$L$ の公式を代入し、混合偏微分の順序を交換します。$\partial_a\partial_j g_{bi}$ と $\partial_j\partial_a g_{bi}$ は相殺し、残る二階微分を対称な $g^{ab}$ の添字交換でまとめると

$$
\tfrac12 g^{ab}(\partial_a\partial_i g_{bj}
+\partial_a\partial_j g_{bi}
-\partial_a\partial_b g_{ij}-\partial_i\partial_j g_{ab})
$$

になります。残りの項を $T_{ij}$ とすると

$$
T_{ij}=(\partial_a g^{ab})L_{bij}
-(\partial_j g^{ab})L_{bia}
+\Gamma^a_{ab}\Gamma^b_{ij}-\Gamma^a_{jb}\Gamma^b_{ia}.
$$

$G^{-1}G=I$ を微分して右から $G^{-1}$ を掛ければ

$$
\partial_i G^{-1}=-G^{-1}(\partial_i G)G^{-1}
$$

です。従って $T$ は一階微分について二次です。

次に $H_j=g_{jk}g^{ab}\Gamma^k_{ab}$ と置きます。$L$ の公式と $g^{ab}$ の対称性より

$$
H_j=g^{ab}(\partial_a g_{bj}-\tfrac12\partial_j g_{ab}).
$$

調和座標では[接続係数による条件](#prop-rcg6-harmonic-gauge)により $H_j=0$ です。よって $\partial_i H_j+\partial_j H_i=0$ を展開すると

$$
g^{ab}(\partial_i\partial_a g_{bj}
+\partial_j\partial_a g_{bi}-\partial_i\partial_j g_{ab})
=-S_{ij},
$$

ただし

$$
S_{ij}=(\partial_i g^{ab})(\partial_a g_{bj}
-\tfrac12\partial_j g_{ab})
+(\partial_j g^{ab})(\partial_a g_{bi}
-\tfrac12\partial_i g_{ab}).
$$

これを二階微分の部分に代入すれば

$$
\operatorname{Ric}_{ij}
=-\tfrac12 g^{ab}\partial_a\partial_b g_{ij}
+T_{ij}-\tfrac12 S_{ij}.
$$

従って $P_{ij}=T_{ij}-S_{ij}/2$ と取れます。$\partial_i G^{-1}=-G^{-1}(\partial_i G)G^{-1}$ を代入すると、$S$ も一階微分について二次であり、これで全ての二階微分を分離できました。
<!-- proof-end -->

標準 Euclid 座標では $G=I$ は定数なので二階微分も $P$ も0、Ricci 曲率も0です。非調和座標では $H$ の微分を0にできず、同じ主部だけを残すことはできません。

## 5. どの大きさまで良い座標が使えるか

点ごとに調和座標があっても、その大きさが多様体の列に沿って0へ縮むと、共通の領域で計量を比較できません。そこで計量の正定値性だけでなく、一階微分の大きさと連続性も半径に合わせて測ります。

点 $p$ を中心とする開距離球

$$
B_g(p,r)=\{q:d_g(p,q)<r\}
$$

を考えます。$d_g$ は [Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance)です。[調和座標](#def-rcg6-harmonic-coordinates)をこの球全体で取れることに加え、計量成分とその一階微分を制御したいと考えます。

座標像 $D$ 上の関数 $f$ に対し、$\|f\|_\infty$ を絶対値の上限、$0<\alpha<1$ に対し Hölder 半ノルムを

$$
[f]_\alpha=\sup_{\substack{x,y\in D\\x\ne y}}\frac{|f(x)-f(y)|}{|x-y|^\alpha}
$$

とします。行列や一階微分の配列については各成分の最大を取ります。この半ノルムは、二点が近づくと値の差がどれだけ速く小さくなるかを測ります。

<a id="def-rcg6-harmonic-radius"></a>

<!-- formal-statement-start -->
> **定義（調和半径）**
>
> $Q>1$、$0<\alpha<1$ を固定する。滑らかな Riemann 多様体の点 $p$ における調和半径 $r_h(p)$ は、開距離球 $B_g(p,r)$ 全体に $x(p)=0$ の調和座標が存在し、その座標像上で次の条件を満たすような半径 $r>0$ の上限である。

$$
Q^{-1}I\le G\le QI,
$$

$$
r\|\partial G\|_\infty+r^{1+\alpha}[\partial G]_\alpha\le Q-1.
$$

> 候補が空の場合は0、上限が無限の場合は無限大とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rcg6-harmonic-radius -->
**定義の確認**：Euclid 空間で任意の $r>0$ に対して平行移動した標準座標 $x(y)=y-p$ は球全体を Euclid 球へ微分同相に写します。[調和座標の定義](#def-rcg6-harmonic-coordinates)の条件は全成分で満たされ、$x(p)=0$ です。

平行移動の座標微分は恒等行列なので、座標基底の内積は変わらず $G=I$ です。全ての $\xi$ で

$$
g_{ij}\xi^i\xi^j=|\xi|^2
$$

となり、$Q>1$ から両側の行列不等式が成立します。

各成分は定数なので $\partial G=0$、任意の異なる二点でその差も0です。したがって両微分項の和は $0\le Q-1$ です。よって全ての正の半径が候補となり、$r_h(p)=\infty$ です。
<!-- definition-example-end -->

一方、平坦円柱の薄い円周方向では、半径が大きくなると座標の位相的障害や微分の評価が問題になります。曲率の小ささだけから一様な調和半径を得るのは危険です。

### 幾何から調和半径への入力

ここで使用するのは Anderson の調和半径評価です。[M. T. Anderson, Convergence and rigidity of manifolds under Ricci curvature bounds, Invent. Math. 102 (1990), 429–445, Lemma 2.2](https://doi.org/10.1007/BF01233434) に基づく標準的な形を、上のノルム規約で述べます。ノルムの有限次元での選び方や許容定数の変更は、定理でより小さい許容誤差を選ぶことで吸収できます。

ここで $i(p)$ は[単射半径](../RCG5/index.md#def-rcg5-injectivity-radius)です。$|\operatorname{Ric}|_g$ は点ごとのテンソルノルム、すなわち任意の正規直交基底での Ricci 成分の二乗和の平方根です。

<a id="thm-rcg6-harmonic-radius-lower"></a>

<!-- formal-statement-start -->
> **定理（Ricci曲率と単射半径による調和半径下界）**
>
> $n\ge2$、$K_0\ge0$、$i_0>0$、$Q>1$、$0<\alpha<1$ を固定する。連結完備な滑らかな境界なしの $n$ 次元 Riemann 多様体で全点について

$$
|\operatorname{Ric}|_g\le K_0,\qquad i(p)\ge i_0
$$

> を仮定する。このときこれらの定数だけに依存する $r_0>0$ が存在し、全点で $r_h(p)\ge r_0$ となる。
<!-- formal-statement-end -->

この定理の完全証明には、調和座標の構成、半径を正規化した極限の解析と剛性論が必要です。本講では上記文献の定理を入力とし、単射半径から座標半径が得られる点と、その後の楕円評価を扱います。点での曲率評価だけでは仮定を満たしません。

例えば全点で $|K|\le K_*$、全ての単位球の体積が $v_*>0$ 以上の族なら、[RCG5の一様単射半径下界](../RCG5/index.md#cor-rcg5-uniform-injectivity)を全点へ適用して共通の $i_0>0$ を得ます。

任意の単位ベクトル $v$ に対し、$e_1=v$ を含む正規直交基底で [Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)を展開すると

$$
\operatorname{Ric}(v,v)=\sum_{a=2}^n K(e_a,v).
$$

ここで $K(e_a,v)$ はその二方向の [断面曲率](../../GEO/GEO16/index.md#def-geo16-sectional-curvature)です。よって

$$
|\operatorname{Ric}(v,v)|\le(n-1)K_*.
$$

Ricci を対角化すれば各固有値の絶対値は $(n-1)K_*$ 以下であるから、その計量ノルムは $\sqrt n(n-1)K_*$ 以下です。よって調和半径の定理に共通の $K_0=\sqrt n(n-1)K_*$ を代入できます。

### 座標球と距離球の関係

多様体が完備であり、上の条件を半径 $r$ で満たす座標を取ったとき、その像 $D$ は

$$
B_e(0,r/\sqrt Q)\subset D
$$

を満たします。実際、原点から長さ $r/\sqrt Q$ 未満の Euclid 線分を取ります。途中まで逆座標で持ち上げると、計量比較により曲線の長さは $\sqrt Q$ 倍以下、従って全体でも $r$ 未満です。

もし線分が途中で $D$ を出るなら、その直前までの持ち上げは長さの残りが0へ収束する Cauchy 曲線となります。完備性で得る極限の距離は $r$ 未満なのでまだ座標近傍内にあり、逆座標を続けられます。矛盾です。

この共通 Euclid 球の内部で、[局所Sobolev不等式](#thm-rcg6-local-sobolev)を同じ $Q$ で使えます。

## 6. 計量成分の内部二階微分評価

[調和座標でのRicci方程式](#thm-rcg6-ricci-harmonic)を、計量成分を未知関数とする楕円型方程式と見ます。計量を滑らかだと仮定していても、微分の一様な上界は別途必要です。ここではまず $L^2$ の二階微分を押さえます。$H^2$ は Euclid 座標で関数自身と一階・二階の弱微分が二乗可積分となる Sobolev 空間です。内部評価とは、大きい開球での方程式と係数の評価から、その閉包が大きい球に含まれる小球上でノルムを押さえることです。

<a id="prop-rcg6-metric-h2"></a>

<!-- formal-statement-start -->
> **命題（調和座標における計量の内部H2評価）**
>
> Euclid 球 $B_e(0,2s)$ 上の滑らかな調和座標で $Q^{-1}I\le G\le QI$、$\|\partial G\|_\infty\le L$、$|\operatorname{Ric}|_g\le K_0$ を仮定する。$s>0$ とする。このとき $n,Q,L,K_0,s$ のみに依存する定数 $C$ が存在して、各 $i,j$ について

$$
\|g_{ij}\|_{H^2(B_e(0,s))}\le C
$$

> が成り立つ。ここで $H^2$ は Euclid 座標での弱微分を二階まで二乗積分する Sobolev 空間である。
<!-- formal-statement-end -->

最高階の係数は逆計量です。係数の偏微分が $\partial_i G^{-1}=-G^{-1}(\partial_i G)G^{-1}$ と表されるので、その Lipschitz 定数を制御できます。右辺に二階微分は現れません。この構造が幾何と楕円正則性を結び付けます。

<!-- proof-start -->
### 証明

$u=g_{ij}$、$A^{ab}=g^{ab}$ とします。[Ricci曲率の主部](#thm-rcg6-ricci-harmonic)より

$$
A^{ab}\partial_a\partial_b u=2P_{ij}-2\operatorname{Ric}_{ij}.
$$

[内部 H2 正則性](../../../解析系/GPDE/GPDE9/index.md#thm-gpde9-lipschitz-coefficient-h2)は発散形の方程式に対して述べられています。積の微分を使うと

$$
-\partial_a(A^{ab}\partial_b u)
=-A^{ab}\partial_a\partial_b u-(\partial_a A^{ab})\partial_b u
$$

となるので、

$$
-\partial_a(A^{ab}\partial_b u)=f,
$$

$$
f=2\operatorname{Ric}_{ij}-2P_{ij}-(\partial_a A^{ab})\partial_b u
$$

とします。$\partial_a A=-A(\partial_a G)A$ と書けるため、$\partial A$ は $n,Q,L$ だけで有界です。また前節の二次式 $P_{ij}$ はこれらの定数だけで有界です。

座標基底の長さは $\sqrt Q$ 以下なので

$$
|\operatorname{Ric}_{ij}|\le QK_0.
$$

従って $f$ の $L^2(B_e(0,2s))$ ノルムは $n,Q,L,K_0,s$ のみに依存する上界を持ちます。

$A$ は対称で固有値が $[Q^{-1},Q]$ に入り、球が凸なので導関数の上界は Lipschitz 定数を与えます。

$u$ の $H^1$ ノルムも $|u|\le Q$ と $|\partial u|\le \sqrt n L$ から一様有界です。滑らかな関数なのでコンパクト台の試験関数との部分積分によって発散形の弱方程式を満たします。

そこで[局所 Lipschitz 係数の内部 H2 正則性](../../../解析系/GPDE/GPDE9/index.md#thm-gpde9-lipschitz-coefficient-h2)を上の $A,f,u$ と

$$
\Omega=B_e(0,2s),\quad V=B_e(0,3s/2),\quad U=B_e(0,s)
$$

に適用します。$\overline U\subset V$、$\overline V\subset\Omega$ であり、同定理の評価は

$$
\|u\|_{H^2(U)}\le C(\|u\|_{L^2(V)}+\|f\|_{L^2(V)})
$$

です。定数は次元、楕円性、係数の Lipschitz 上界と球の選び方に依存します。全ての量が指定の定数で制御されているため結論を得ます。
<!-- proof-end -->

調和半径の共通下界があれば、半径 $r<r_0$ の座標を取り、$s=r/(4\sqrt Q)$ とすれば上の命題を使えます。$L=(Q-1)/r$ とできるためです。

$H^2$ 評価だけで任意の次元の滑らかな収束は結論できません。より高階の評価には Ricci の微分の評価や高階の楕円正則性が必要です。例えば Einstein 計量の方程式 $\operatorname{Ric}=\lambda g$（$\lambda$ は定数）では右辺も計量から決まるため、追加の正則性を得るための方程式が閉じています。

## 7. 演習

<a id="ex-rcg6-a01"></a>

### RCG6-A01 計量と体積密度

- Level: A

三次元の座標計量 $G=\operatorname{diag}(4,1,1/4)$ に対し、$Q=4$ が使えること、体積密度と $u=x^1+2x^3$ の勾配の長さの二乗を計算せよ。

<!-- solution-start -->
**詳細解答**

座標ベクトル $\xi$ の長さの二乗は $4(\xi^1)^2+(\xi^2)^2+(\xi^3)^2/4$ である。各係数は $[1/4,4]$ にあるので必要な不等式が成立する。行列式は $4\cdot1\cdot1/4=1$、密度は1である。

逆計量は $\operatorname{diag}(1/4,1,4)$。偏微分の成分は $(1,0,2)$ なので[勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate)に代入して

$$
|\nabla_g u|_g^2=\tfrac14+4\cdot2^2=\tfrac{65}{4}.
$$
<!-- solution-end -->

<a id="ex-rcg6-a02"></a>

### RCG6-A02 臨界スケール

- Level: A

$n=4,p=2$ のときの Sobolev 共役指数を求め、$u_r(x)=v(x/r)$（$v$ は単位球にコンパクト台を持つ滑らかな関数）について $L^{p^*}$ と勾配の $L^2$ ノルムがどの倍率で変わるか求めよ。

<!-- solution-start -->
**詳細解答**

共役指数は $p^*=4\cdot2/(4-2)=4$。$x=ry$ では $dx=r^4dy$ なので

$$
\|u_r\|_{L^4}^4=r^4\|v\|_{L^4}^4.
$$

四乗根を取れば倍率は $r$ である。一方、$\partial_i u_r(x)=r^{-1}(\partial_i v)(x/r)$ なので

$$
\|\partial u_r\|_{L^2}^2=r^{-2}r^4\|\partial v\|_{L^2}^2.
$$

平方根を取るとこちらも倍率は $r$。二つの量が同じ次元を持つため [局所Sobolev不等式](#thm-rcg6-local-sobolev)の定数に半径を入れずに済む。
<!-- solution-end -->

<a id="ex-rcg6-a03"></a>

### RCG6-A03 調和な曲線座標

- Level: A

Euclid 平面で $y^1=x^1+(x^1)^2-(x^2)^2$、$y^2=x^2$ と置く。原点近くで調和座標になることを確認せよ。

<!-- solution-start -->
**詳細解答**

Jacobian 行列は

$$
\begin{pmatrix}1+2x^1&-2x^2\\0&1\end{pmatrix}
$$

である。この行列の $(i,j)$ 成分は $\partial y^i/\partial x^j$ であり、座標変換の微分を表す。原点で行列式は1、従って微分が可逆なので[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)により原点近傍で微分同相となる。Euclid Laplacian を各成分へ適用すると

$$
\Delta_e y^1=2-2=0,\qquad \Delta_e y^2=0.
$$

よって[調和座標の定義](#def-rcg6-harmonic-coordinates)を満たす。調和座標であっても非線形のものがある。
<!-- solution-end -->

<a id="ex-rcg6-a04"></a>

### RCG6-A04 調和半径の倍率

- Level: A

計量を $\widetilde g=a^2g$（$a>0$）へ変更し、座標も $\widetilde x=ax$ とする。調和半径の候補半径 $r$ が $ar$ へ移る理由を示せ。

<!-- solution-start -->
**詳細解答**

曲線長は $a$ 倍となるため距離球の半径も $a$ 倍になる。元の座標で $\widetilde g^{ij}=a^{-2}g^{ij}$、$\widetilde\rho=a^n\rho$ である。[Laplacian の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate)へ代入すると

$$
\Delta_{\widetilde g}v
=(a^n\rho)^{-1}\partial_i(a^{n-2}\rho g^{ij}\partial_jv)
=a^{-2}\Delta_gv.
$$

従って $\Delta_{\widetilde g}(ax^k)=a^{-1}\Delta_g x^k=0$。新座標の基底は連鎖律により $\partial/\partial\widetilde x^i=a^{-1}\partial/\partial x^i$ である。従って

$$
\widetilde g\left(\frac{\partial}{\partial\widetilde x^i},
\frac{\partial}{\partial\widetilde x^j}\right)
=a^2a^{-1}a^{-1}g_{ij}(x)=g_{ij}(x).
$$

成分は $\widetilde G(\widetilde x)=G(\widetilde x/a)$ である。よって行列比較は不変で

$$
\|\partial_{\widetilde x}\widetilde G\|_\infty
=a^{-1}\|\partial_xG\|_\infty,
$$

$$
[\partial_{\widetilde x}\widetilde G]_\alpha
=a^{-1-\alpha}[\partial_x G]_\alpha.
$$

後者では一階微分の倍率 $a^{-1}$ に加え、二点間の新座標での距離が $a$ 倍になるため、Hölder 半ノルムの分母が $a^\alpha$ 倍になる。

[調和半径の定義](#def-rcg6-harmonic-radius)の各重みを $ar$ で評価すると元の値に等しい。逆向きにも $1/a$ で同じ対応が成立するので $\widetilde r_h(p)=ar_h(p)$ である。
<!-- solution-end -->

<a id="ex-rcg6-b01"></a>

### RCG6-B01 薄い円柱の等周障害

- Level: B

平坦円柱 $(\mathbb R/\ell\mathbb Z)\times\mathbb R$ 上の領域 $E=(\mathbb R/\ell\mathbb Z)\times(0,1)$ の体積と境界面積を計算せよ。$\ell\downarrow0$ のとき、共通の $Q$ を持つ一枚の座標内に閉包をコンパクトに含められるか、局所等周不等式で判定せよ。

<!-- solution-start -->
**詳細解答**

積計量では弧長と直線長を掛けて $\operatorname{Vol}_g(E)=\ell$。二つの境界円はそれぞれ長さ $\ell$ なので $\operatorname{Area}_g(\partial E)=2\ell$。従って

$$
\frac{\operatorname{Vol}_g(E)^{1/2}}
{\operatorname{Area}_g(\partial E)}
=\frac1{2\sqrt\ell}\longrightarrow\infty.
$$

もし同一の $Q$ で閉包を含む一枚の座標が全ての $\ell$ に存在すれば、[局所等周不等式](#cor-rcg6-local-isoperimetry)を $n=2$ として適用でき、この比は $C_{2,1}Q$ 以下になる。矛盾である。曲率は0でも円周方向が崩壊し、領域全体を共通の比較定数で覆う座標という仮定が失われる。
<!-- solution-end -->

<a id="ex-rcg6-b02"></a>

### RCG6-B02 二次元の共形計量

- Level: B

二次元領域で $G=e^{2f}I$（$f$ は滑らか）とする。標準座標が調和であることを発散形 Laplacian から示せ。さらに Ricci 方程式の主部が $- (\Delta_e f+2|\partial f|^2)\delta_{ij}$ になることを確かめよ。

<!-- solution-start -->
**詳細解答**

逆計量は $e^{-2f}I$、体積密度は $e^{2f}$ だから[作用素の座標表示](../../GEO/GEO12/index.md#prop-geo12-div-laplacian-coordinate)より任意の滑らかな $u$ について

$$
\Delta_g u=e^{-2f}\partial_a(\delta^{ab}\partial_b u)
=e^{-2f}\Delta_e u.
$$

座標関数の Euclid Laplacian は0であり、標準座標は調和である。[Ricci曲率の主部](#thm-rcg6-ricci-harmonic)の式に代入するため

$$
\partial_b g_{ij}=2e^{2f}(\partial_b f)\delta_{ij},
$$

$$
\partial_a\partial_b g_{ij}
=2e^{2f}(\partial_a\partial_b f+2\partial_a f\partial_b f)\delta_{ij}
$$

と計算する。逆計量で縮約して $-1/2$ を掛けると

$$
-\tfrac12 g^{ab}\partial_a\partial_b g_{ij}
=-(\Delta_e f+2|\partial f|^2)\delta_{ij}.
$$

これは主部の値であり、Ricci 曲率全体を得るには二次項 $P_{ij}$ も加える必要がある。
<!-- solution-end -->

<a id="ex-rcg6-b03"></a>

### RCG6-B03 座標の伸縮と微分の失敗

- Level: B

Euclid 空間で $y^1=x^1+\varepsilon\sin(kx^1)/k$、$y^j=x^j$（$j>1$）とする。$0<\varepsilon<1$、$k$ は正整数とする。$y$ 座標での計量の第一成分とその第一微分を求め、計量比較定数は共通でも微分が発散し得ることを示せ。

<!-- solution-start -->
**詳細解答**

$d y^1/d x^1=b=1+\varepsilon\cos(kx^1)$ は正で、写像は両端で無限大と負の無限大へ向かうので滑らかな大域座標である。

$b>0$ なので、[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)を適用できる。逆写像の微分はもとの微分の逆数であり、$dx^1/dy^1=b^{-1}$ となる。座標変換の連鎖律により $dx^1=b^{-1}dy^1$ と書ける。これは微分形式の関係であって、微分記号を形式的に割ったものではない。Euclid 計量を新座標で表すと

$$
g=b^{-2}\,dy^1\otimes dy^1+\sum_{j=2}^n dy^j\otimes dy^j.
$$

従って計量の第一成分は $g_{11}=b^{-2}$、他の対角成分は1、非対角成分は0。$1-\varepsilon\le b\le1+\varepsilon$ より、$Q=\max\{(1-\varepsilon)^{-2},(1+\varepsilon)^2\}$ で全ての $k$ を比較できる。

ここで $b$ は旧座標 $x^1$ の関数で、$x^1$ は新座標 $y^1$ だけに依存する。他の $y^j$ を固定する偏微分はこの一変数の合成関数の通常の微分と一致する。連鎖律と $db/dx^1=-\varepsilon k\sin(kx^1)$ より

$$
\frac{\partial g_{11}}{\partial y^1}
=b^{-1}\frac{d}{dx^1}(b^{-2})
=\frac{2\varepsilon k\sin(kx^1)}{b^4}.
$$

$x^1=\pi/(2k)$ なら $b=1$、$\sin(kx^1)=1$ なので微分は $2\varepsilon k$ となり上界が発散する。

曲率は座標の変更では変わらず0である。第一座標関数の Euclid Laplacian は $-\varepsilon k\sin(kx^1)$ なので、この座標は[調和座標](#def-rcg6-harmonic-coordinates)ではない。計量の点ごとの比較だけでは微分の評価が得られない。
<!-- solution-end -->

<a id="ex-rcg6-c01"></a>

### RCG6-C01 幾何評価から共通解析領域へ

- Level: C

$n\ge3$ の連結完備な境界なしの滑らかな Riemann 多様体の族が、全点で共通の $|K|\le K_*$ と $\operatorname{Vol}_g(B_g(p,1))\ge v_*>0$ を満たすとする。

固定した $Q>1$、$0<\alpha<1$ に対し、各点の調和座標の共通半径、局所 $L^{2n/(n-2)}$ 評価、計量成分の内部 $H^2$ 評価を順に得よ。基点だけの体積下界を仮定した場合と区別せよ。

<!-- solution-start -->
**詳細解答**

まず [RCG5の体積下界から一様な単射半径下界](../RCG5/index.md#cor-rcg5-uniform-injectivity)を各点に適用する。

$K_*=0$ なら $t=1$、正なら $t=\min\{1,\pi/(16\sqrt{K_*})\}$ と選ぶ。模型球体積を $v_{-K_*}$ と書けば

$$
w=v_*\frac{v_{-K_*}(t)}{v_{-K_*}(1)},\qquad
i_0=\frac t2\frac{w}{w+v_{-K_*}(2t)}>0
$$

となり全点で $i(p)\ge i_0$。Ricci の固有値は断面曲率の和から絶対値が $(n-1)K_*$ 以下なので、$K_0=\sqrt n(n-1)K_*$ を共通のノルム上界にできる。

次に[調和半径下界](#thm-rcg6-harmonic-radius-lower)を共通定数 $n,K_0,i_0,Q,\alpha$ に適用して $r_0>0$ を得る。$r=r_0/2$ の距離球へ条件を満たす座標を制限できる。候補半径より小さい球への制限は、座標の一対一性を保ち、微分項の重みも小さくするからである。

座標像は半径 $r/\sqrt Q$ の Euclid 球を含む。$s=r/(4\sqrt Q)$ とすれば $B_e(0,2s)$ はこの像の内部にある。その球にコンパクト台を持つ関数に[局所Sobolev不等式](#thm-rcg6-local-sobolev)を $p=2$ で適用すると

$$
\|u\|_{L^{2n/(n-2)}_g}\le C_{n,2}Q^{n/2}\|\nabla_g u\|_{L^2_g}.
$$

最後に $\|\partial G\|_\infty\le(Q-1)/r$ があるので[内部H2評価](#prop-rcg6-metric-h2)を $s$ とこの微分上界で適用し、$B_e(0,s)$ 上の各計量成分の $H^2$ ノルムを共通定数で押さえる。

基点だけに体積下界がある場合、RCG5 の系から直ちに得るのは基点での単射半径下界であり、ここで引用した全点版調和半径定理の仮定には足りない。固定した有界距離球ごとの体積下界の伝播と局所版の調和半径評価などが別途必要になる。
<!-- solution-end -->

## 8. 次の講義へ

曲率と体積の評価から座標の大きさを確保し、調和座標によって計量の楕円型方程式を取り出しました。局所解析の定数を共通にできれば、座標上の計量の列から収束する部分列を選ぶ準備ができます。次講では、座標同士をつなぎ、基点を保つ写像で多様体の収束を定義します。
