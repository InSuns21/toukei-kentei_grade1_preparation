# RCG8 スケール変換・曲率導関数・pointed極限の例

## 1. 観察する長さを変える

[前講の幾何的コンパクト性](../RCG7/index.md#thm-rcg7-pointed-compactness) は曲率の全階導関数の上界と基点の単射半径の下界を要求しました。曲率が大きくなる列をそのまま観察すると、この仮定は壊れます。そこで、曲率の大きい点の周囲を拡大し、その点の曲率を一定に揃えてから比較します。拡大するときに曲率以外の条件までどう変わるかを調べるのが本講の目的です。

以下、連結完備な境界なしの滑らかな $n\ge2$ 次元 Riemann 多様体を扱い、$c>0$ は空間的に一定の計量の倍率とします。長さの倍率は $\sqrt c$ です。[計量の定数倍と球体積比](../RCG4/index.md#prop-rcg4-volume-scaling) に $\lambda=\sqrt c$ を代入すると

$$
h=cg,\qquad d_h=\sqrt c\,d_g,\qquad
B_h(p,r)=B_g(p,r/\sqrt c),
$$

$$
\operatorname{Vol}_h(A)=c^{n/2}\operatorname{Vol}_g(A),\qquad
V^h_p(r)=c^{n/2}V^g_p(r/\sqrt c).
$$

ここで $A$ は可測集合、$V^g_p(r)$ は開距離球の体積です。距離を正の定数倍しても Cauchy 列と収束列は変わらないので完備性も保たれます。半径1の新しい球は、元の計量で半径 $1/\sqrt c$ の球に相当します。

### 曲率の添字の数を区別する

[曲率作用素と Riemann 曲率テンソル](../../GEO/GEO16/index.md#def-geo16-curvature) に従い、$R_g(X,Y)Z$ は接ベクトルを返す作用素、$\operatorname{Rm}_g(X,Y,Z,W)=g(R_g(X,Y)Z,W)$ は4つの共変添字を持つテンソルとします。添字を下げるときには計量を1回掛けるので、両者の成分は同じ倍率では変わりません。

[テンソル場の共変微分](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative) を $m$ 回繰り返したものを $(\nabla^g)^m\operatorname{Rm}_g$ と書きます（$m=0$ は元のテンソル）。接続を省略して $\nabla^m\operatorname{Rm}_g$ とも書きます。各微分で方向を表す共変添字が一つ増えるため、共変添字は計 $4+m$ 個です。

点ごとに $g$ の正規直交基底 $e_1,\ldots,e_n$ を取り、共変 $r$ 階テンソル $T$ の成分を $T_{i_1\cdots i_r}=T(e_{i_1},\ldots,e_{i_r})$ とします。そのノルムは

$$
|T|_g^2=\sum_{i_1,\ldots,i_r=1}^{n}T_{i_1\cdots i_r}^2
$$

です。以後、$K_g$、$\operatorname{Ric}_g$、$\operatorname{Scal}_g$ はそれぞれ [断面曲率](../../GEO/GEO16/index.md#def-geo16-sectional-curvature)、[Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) を表します。従って曲率そのものだけでなく微分方向の長さの単位も考慮する必要があります。

<a id="prop-rcg8-curvature-derivative-scaling"></a>

<!-- formal-statement-start -->
> **命題（曲率と曲率導関数の定数倍変換）**
>
> 連結完備な境界なしの滑らかな $n\ge2$ 次元 Riemann 多様体 $(M,g)$ と定数 $c>0$ に対し $h=cg$ とする。$\operatorname{Rm}$ は4共変添字の曲率テンソル、$R$ は曲率作用素とする。任意の点、任意の二次元接平面 $\sigma$、非負整数 $m$ について
>
$$
\nabla^h=\nabla^g,\qquad R_h=R_g,\qquad
\operatorname{Rm}_h=c\operatorname{Rm}_g,
$$
$$
\operatorname{Ric}_h=\operatorname{Ric}_g,\qquad
K_h(\sigma)=c^{-1}K_g(\sigma),\qquad
\operatorname{Scal}_h=c^{-1}\operatorname{Scal}_g,
$$
$$
|(\nabla^h)^m\operatorname{Rm}_h|_h
=c^{-1-m/2}|(\nabla^g)^m\operatorname{Rm}_g|_g.
$$
<!-- formal-statement-end -->

曲率ノルムの倍率は $c^{-1}$、微分が1階増えるごとにさらに $c^{-1/2}$ が掛かります。

<!-- proof-start -->
### 証明

局所座標 $(x^1,\ldots,x^n)$ を固定します。$\partial_i=\partial/\partial x^i$ は他の座標を固定して微分する演算子です。

計量行列とその逆行列の成分を

$$
G=(g_{ij}),\qquad g_{ij}=g(\partial_i,\partial_j),\qquad G^{-1}=(g^{ij})
$$

とします。以下、繰り返す上下の添字は $1$ から $n$ まで和を取ります。

行列の積 $(cG)(c^{-1}G^{-1})=I$ と、倍率 $c$ が座標に依存しないことから

$$
h^{ij}=c^{-1}g^{ij},\qquad
\partial_i h_{jk}=c\partial_i g_{jk}
$$

となります。

[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) にこれらを入れます。

$$
\Gamma(h)^k_{ij}
=\frac12 c^{-1}g^{k\ell}
(c\partial_i g_{j\ell}+c\partial_j g_{i\ell}-c\partial_\ell g_{ij})
=\Gamma(g)^k_{ij}.
$$

従って接続が一致します。[曲率作用素の定義](../../GEO/GEO16/index.md#def-geo16-curvature) は接続と Lie 括弧のみで書かれるため $R_h=R_g$ です。最後の添字を下げると $h(R_h(X,Y)Z,W)=c\,g(R_g(X,Y)Z,W)$ となります。

[断面曲率](../../GEO/GEO16/index.md#def-geo16-sectional-curvature) の定義では独立な $X,Y$ に対し分子は $h(R(X,Y)Y,X)$、分母は $h(X,X)h(Y,Y)-h(X,Y)^2$ です。分子は $c$ 倍、正の分母は $c^2$ 倍なので商は $c^{-1}$ 倍です。[Ricci 曲率・スカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) で $\tilde e_i=c^{-1/2}e_i$ を新しい正規直交基底とすると

$$
\operatorname{Ric}_h(X,Y)
=\sum_i c\,g(R(c^{-1/2}e_i,X)Y,c^{-1/2}e_i)
=\operatorname{Ric}_g(X,Y).
$$

さらにスカラー曲率を計算すると、

$$
\sum_i\operatorname{Ric}_h(\tilde e_i,\tilde e_i)
=c^{-1}\sum_i\operatorname{Ric}_g(e_i,e_i)
$$

となります。

接続は共通で $c$ は定数なので、[テンソル場の共変微分](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative) の線形性を繰り返し使うと $(\nabla^h)^m\operatorname{Rm}_h=c(\nabla^g)^m\operatorname{Rm}_g$。$4+m$ 個の各引数に $\tilde e_i=c^{-1/2}e_i$ を入れると各成分の倍率は

$$
c(c^{-1/2})^{4+m}=c^{-1-m/2}.
$$

二乗和の平方根を取れば、正の倍率はそのまま外へ出るので主張のノルム公式が得られます。
<!-- proof-end -->

例えば $c=4$ なら曲率ノルムは $1/4$、1階導関数のノルムは $1/8$、2階は $1/16$ 倍です。Ricci テンソルの座標成分が不変でも、そのノルムや単位ベクトルへの値は不変ではありません。

## 2. 拡大しても短い周期が消えるとは限らない

曲率だけを正規化しても、座標を取れる範囲が小さければ滑らかな極限は得られません。[単射半径](../RCG5/index.md#def-rcg5-injectivity-radius) $i_g(p)$ は、点 $p$ での [指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) が像への微分同相になる接空間の $g$ 開球の半径の上限です。そこで単射半径の変換も調べます。

<a id="prop-rcg8-injectivity-scaling"></a>

<!-- formal-statement-start -->
> **命題（単射半径の定数倍変換）**
>
> 連結完備な境界なしの滑らかな Riemann 多様体 $(M,g)$ の任意の点 $p$ と定数 $c>0$ に対し $h=cg$ とすると
>
$$
i_h(p)=\sqrt c\,i_g(p)
$$
>
> が成り立つ。無限大の単射半径もこの式で扱う。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[曲率と曲率導関数の定数倍変換](#prop-rcg8-curvature-derivative-scaling) の接続の一致から、[測地線の方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation) は両計量で同一です。同じ初期点 $p$、同じ初期速度 $v\in T_pM$ の解が一致するので、時刻1の値を取る [指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) も同じ写像です。

$|v|_h=\sqrt c\,|v|_g$ から、接空間の $h$ 半径 $r$ の開球は $g$ 半径 $r/\sqrt c$ の開球と同じ集合です。[単射半径の定義](../RCG5/index.md#def-rcg5-injectivity-radius) における指数写像が微分同相となる半径の集合も $\sqrt c$ 倍され、その上限を取れば結論となります。
<!-- proof-end -->

円周 $L>0$ の平坦円柱 $(\mathbb R/L\mathbb Z)\times\mathbb R$ を考えます。基点を $([0],0)$ とすると指数写像は

$$
(u,v)\longmapsto([u],v)
$$

です。ここで $[u]$ は $u$ を周期 $L$ で同一視した点です。局所微分は恒等であり、二つの入力が同じ像を持つのは差が $(kL,0)$（整数 $k$）のときです。

半径 $L/2$ の開球内の二点の距離は $L$ 未満なので単射です。それより大きい球では二つの入力

$$
(L/2,0),\qquad (-L/2,0)
$$

が衝突します。[単射半径の定義](../RCG5/index.md#def-rcg5-injectivity-radius) から $i_g(p)=L/2$ です。

$c$ 倍した計量では周期の長さが $\sqrt c L$、単射半径が $\sqrt c L/2$ になります。

## 3. 曲率で観察尺度を決める

基点付き多様体 $(M,g,p)$ は多様体・計量と観察の中心となる点 $p\in M$ の組です。点 $p$ の曲率ノルムが $Q=|\operatorname{Rm}_g|_g(p)>0$ のとき、[曲率と曲率導関数の定数倍変換](#prop-rcg8-curvature-derivative-scaling) の $m=0$ に倍率 $c=Q$ を代入すれば、その点の曲率ノルムは1になります。この操作を曲率正規化と呼びます。$Q^{-1/2}$ は元の計量で曲率の大きさから決めた長さの尺度です。

<a id="def-rcg8-curvature-normalization"></a>

<!-- formal-statement-start -->
> **定義（基点での曲率正規化）**
>
> 基点付き Riemann 多様体 $(M,g,p)$ で $Q=|\operatorname{Rm}_g|_g(p)>0$ とする。基点での曲率正規化とは、同じ多様体と基点に計量 $h=Qg$ を入れた $(M,h,p)$ を取る操作である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rcg8-curvature-normalization -->
**定義の確認**：半径 $1/2$ の標準二次元球面では断面曲率は4です。基点 $p$ の接空間の正規直交基底 $e_1,e_2$ を取り、曲率ノルムを計算するために [定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) の各引数に基底を代入します。

$$
\operatorname{Rm}_{abcd}
=4(\delta_{bc}\delta_{ad}-\delta_{ac}\delta_{bd}),
\qquad a,b,c,d\in\{1,2\}.
$$

ここで $\delta_{ab}$ は $a=b$ のとき1、そうでなければ0です。$a=b$ または $c=d$ では差が0で、残る四成分は

$$
\operatorname{Rm}_{1221}=\operatorname{Rm}_{2112}=4,
\qquad
\operatorname{Rm}_{1212}=\operatorname{Rm}_{2121}=-4.
$$

したがって第1節で定めたノルムの二乗和から $Q=\sqrt{4\cdot4^2}=8>0$ です。任意の基点を保って $h=8g$ と取ると [曲率の変換式](#prop-rcg8-curvature-derivative-scaling) によりノルムは $8/8=1$ です。倍率8は正の定数なので計量の正定値性も完備性も保たれます。
<!-- definition-example-end -->

断面曲率を1にする倍率と曲率テンソル全体のノルムを1にする倍率は一般に異なります。曲率0の点では上の操作は定義できませんが、別の正の長さ尺度による拡大はできます。

以下で使う滑らかな収束とは [基点付き滑らかな Cheeger–Gromov 収束](../RCG7/index.md#def-rcg7-pointed-smooth-convergence) のことで、極限側の増大する開集合から各多様体へ基点を保つ埋込みを作り、引き戻し計量を局所的に全階微分まで収束させるものです。

<a id="cor-rcg8-normalized-compactness"></a>

<!-- formal-statement-start -->
> **系（曲率正規化列の滑らかな部分極限）**
>
> 連結完備な境界なしの滑らかな $n$ 次元基点付き Riemann 多様体の列 $(M_j,g_j,p_j)$ を取り、$Q_j=|\operatorname{Rm}_{g_j}|_{g_j}(p_j)>0$ とする。共通定数 $a>0$ と各非負整数 $m$ に対する有限定数 $C_m$ が存在して
>
$$
\sqrt{Q_j}\,i_{g_j}(p_j)\ge a,\qquad
\sup_{M_j}|(\nabla^{g_j})^m\operatorname{Rm}_{g_j}|_{g_j}
\le C_m Q_j^{1+m/2}
$$
>
> が全ての $j$ で成り立つとする。このとき $(M_j,Q_jg_j,p_j)$ は基点付き滑らかに収束する部分列を持ち、その極限 $(M_\infty,h_\infty,p_\infty)$ は $|\operatorname{Rm}_{h_\infty}|_{h_\infty}(p_\infty)=1$ を満たす。
<!-- formal-statement-end -->

見取り図は、正規化後に前講の仮定を一つずつ確認し、収束した計量から曲率ノルムの値を読み取ることです。$Q_j$ 自身が発散することは仮定していません。

<!-- proof-start -->
### 証明

$h_j=Q_jg_j$ と置きます。第1節から各 $h_j$ は完備で、次元・滑らかさ・境界の有無は変わりません。[単射半径の変換](#prop-rcg8-injectivity-scaling) により $i_{h_j}(p_j)=\sqrt{Q_j}i_{g_j}(p_j)\ge a$ です。[曲率導関数の変換](#prop-rcg8-curvature-derivative-scaling) により

$$
\sup_{M_j}|(\nabla^{h_j})^m\operatorname{Rm}_{h_j}|_{h_j}
\le Q_j^{-1-m/2} C_m Q_j^{1+m/2}=C_m.
$$

従って [基点付き滑らかな幾何的コンパクト性](../RCG7/index.md#thm-rcg7-pointed-compactness) を列 $(M_j,h_j,p_j)$ に適用できます。得られた部分列を添字 $j$ で付け直し、その比較写像を $\Phi_j$ とすると $\Phi_j(p_\infty)=p_j$ です。[引き戻し計量の収束と幾何量](../RCG7/index.md#prop-rcg7-local-geometric-convergence) から基点の曲率成分と逆計量が収束し、その有限回の縮約で作るノルムの二乗も収束します。

$$
|\operatorname{Rm}_{h_\infty}|_{h_\infty}(p_\infty)
=\lim_j|\operatorname{Rm}_{h_j}|_{h_j}(p_j)
=\lim_j Q_j^{-1}Q_j=1.
$$
<!-- proof-end -->

極限は少なくとも基点では平坦ではありません。曲率が1であるという事実だけから、極限の形や一意性までは決まりません。

## 4. 比較写像で極限を直接作る

### 球面を拡大する

半径 $j$ の標準球面 $S^n_j\subset\mathbb R^{n+1}$ の北極を $p_j=(0,\ldots,0,j)$ とします。これは単位球面を計量 $j^2g$ で拡大したものです。[曲率の変換](#prop-rcg8-curvature-derivative-scaling) から断面曲率は $j^{-2}$ です。

極限候補は Euclid 空間 $\mathbb R^n$、基点0、計量 $I$ とします。$U_j=B_e(0,j/2)$ から球面への写像

$$
\Phi_j(x)=(x,\sqrt{j^2-|x|^2})
$$

は北極を保ち、最初の $n$ 座標への射影が逆写像なので像への微分同相です。ここで $x_a$ は Euclid 座標の第 $a$ 成分です（この標準座標では上付き座標 $x^a$ と同じ値）。$j$ と他の座標を固定して最後の成分を微分すると

$$
\partial_a\sqrt{j^2-|x|^2}
=\frac{-2x_a}{2\sqrt{j^2-|x|^2}}.
$$

$\partial_a\Phi_j$ の最初の $n$ 成分は第 $a$ 標準基底ベクトルです。球面の誘導計量を引き戻すとは、これらの微分ベクトルの Euclid 内積を取ることです。従って

$$
(\Phi_j^*g_j)_{ab}=\delta_{ab}+
\frac{x_ax_b}{j^2-|x|^2}.
$$

任意のコンパクト集合を半径 $R$ の閉球に入れます。$j>2R$ とすれば分母は $3j^2/4$ 以上です。全階微分については $t=j^{-2}$ と置き、差を

$$
t F_{ab}(t,x),\qquad F_{ab}(t,x)=\frac{x_ax_b}{1-t|x|^2}
$$

と書きます。次のコンパクトな範囲では分母が正です。

$$
0\le t\le \frac{1}{4(R+1)^2},\qquad |x|\le R
$$

$t$ は固定し、任意の多重指数 $\beta=(\beta_1,\ldots,\beta_n)$（各成分は非負整数）を取ります。各 $x_a$ で $\beta_a$ 回微分した関数は連続かつ有界です。したがって差の各微分

$$
\partial_x^\beta(tF_{ab}(t,x))=t\partial_x^\beta F_{ab}(t,x)
$$

は $t$ と共に一様に0へ収束します。

$U_j$ は増大し任意のコンパクト集合を最終的に含み、両計量は完備です。[基点付き滑らかな Cheeger–Gromov 収束](../RCG7/index.md#def-rcg7-pointed-smooth-convergence) の全条件が満たされ、極限は $n$ 次元 Euclid 空間です。

### 円柱で周期を観察する

基点を $([0],0)$ とした固定の円周 $L>0$ の平坦円柱の計量を $c_jg$、$c_j\to\infty$ とすると、物理的な円周は $\sqrt{c_j}L$ です。$r_j=(L/4)\inf_{k\ge j}\sqrt{c_k}$ と置くと、$r_j$ は正で非減少、無限大へ向かいます。$U_j=B_e(0,r_j)$ 上で

$$
\Psi_j(x,y)=([x/\sqrt{c_j}],y/\sqrt{c_j})
$$

とすれば、同じ像となる二点は $y$ が等しく $x$ の差が $\sqrt{c_j}L$ の整数倍です。開球の直径は高々 $2r_j\le\sqrt{c_j}L/2$ なので差は0です。写像は局所微分同相で、引き戻しは $c_j(c_j^{-1}dx^2+c_j^{-1}dy^2)=dx^2+dy^2$。従って平面への滑らかな収束です。曲率は拡大前から0ですが、単射半径が無限大へ向かうことで有限範囲に周期が見えなくなります。

逆に、円周 $L_j=j^{-2}$、高さ方向が長さ1の円である平坦トーラスを $c_j=j^2$ 倍しても、短い円周は $j^{-1}$ にしかならず、単射半径は $1/(2j)\to0$ です。新しい全体積は $j^2\cdot j^{-2}=1$ ですが、固定半径 $R$ の球は短い円全体と長い円上の長さ高々 $2R$ の弧の積に含まれるため、面積は高々 $2R/j$ です。

仮に二次元の滑らかな極限があれば、基点の周囲の小さな閉座標球 $K$ の像は、引き戻し計量の一様な上界から基点を中心とする共通半径の球に含まれます。実際、座標の原点を基点とし、原点から各点への線分の速度の長さを共通定数で押さえれば、その像の曲線長が共通に有界です。ところが [幾何量の収束](../RCG7/index.md#prop-rcg7-local-geometric-convergence) により像の面積は正の $\operatorname{Vol}_{h_\infty}(K)$ に収束しなければならず、上の面積上界と矛盾します。全体積の下界だけでは基点の非崩壊を保証できません。

## 5. 演習

<a id="ex-rcg8-a01"></a>
### RCG8-A01 長さと体積の変換

- Level: A

三次元で $h=9g$ とする。$d_g(p,q)=2$、$V^g_p(2)=5$ のとき $d_h(p,q)$ と $V^h_p(6)$ を求めよ。

<!-- solution-start -->
[計量の定数倍と球体積比](../RCG4/index.md#prop-rcg4-volume-scaling) に $\lambda=3$ を入れると距離は $3\cdot2=6$ です。新半径6の球は元半径2の球と同じ集合で、体積密度は $3^3=27$ 倍です。従って $V^h_p(6)=27\cdot5=135$ です。
<!-- solution-end -->

<a id="ex-rcg8-a02"></a>
### RCG8-A02 微分階数ごとの倍率

- Level: A

ある点で曲率ノルム、1階、2階の導関数ノルムがそれぞれ $16,32,64$ とする。$h=4g$ ではどうなるか。

<!-- solution-start -->
[曲率導関数の変換](#prop-rcg8-curvature-derivative-scaling) で $c=4$ とします。微分階数0、1、2の倍率は順に

$$
4^{-1}=\frac14,\qquad
4^{-3/2}=\frac18,\qquad
4^{-2}=\frac1{16}
$$

です。従って新しいノルムは

$$
16/4=4,\qquad 32/8=4,\qquad 64/16=4
$$

です。
<!-- solution-end -->

<a id="ex-rcg8-a03"></a>
### RCG8-A03 単射半径の正規化

- Level: A

基点の単射半径が $1/5$ のとき、それを1にする計量倍率と、その倍率での断面曲率の変換を求めよ。

<!-- solution-start -->
[単射半径の変換](#prop-rcg8-injectivity-scaling) から $\sqrt c/5=1$。正の解は $\sqrt c=5$、従って $c=25$ です。[曲率の変換](#prop-rcg8-curvature-derivative-scaling) から任意の二次元接平面で $K_h=K_g/25$ になります。
<!-- solution-end -->

<a id="ex-rcg8-a04"></a>
### RCG8-A04 曲率正規化の倍率

- Level: A

断面曲率 $-3$ の二次元完備多様体で、曲率正規化後の断面曲率と曲率ノルムを求めよ。

<!-- solution-start -->
[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) から、第3節の定義例と同じく正規直交基底で

$$
\operatorname{Rm}_{abcd}=-3(\delta_{bc}\delta_{ad}-\delta_{ac}\delta_{bd})
$$

となります。非零成分は

$$
\operatorname{Rm}_{1221}=\operatorname{Rm}_{2112}=-3,\qquad
\operatorname{Rm}_{1212}=\operatorname{Rm}_{2121}=3
$$

の四つなので、二乗和から $Q=\sqrt{4\cdot9}=6>0$ です。[基点での曲率正規化](#def-rcg8-curvature-normalization) は $h=6g$ となります。

[曲率の変換](#prop-rcg8-curvature-derivative-scaling) から正規化後は

$$
K_h=-3/6=-1/2,\qquad |\operatorname{Rm}_h|_h=6/6=1
$$

です。
<!-- solution-end -->

<a id="ex-rcg8-b01"></a>
### RCG8-B01 任意の共変テンソルのノルム

- Level: B

$r$ 個の共変添字を持つテンソル場 $T$ を固定し、計量 $h=cg$ とする。$|(\nabla^h)^mT|_h$ を元のノルムで表せ。また曲率テンソルの場合との違いを述べよ。

<!-- solution-start -->
[接続の定数倍不変性](#prop-rcg8-curvature-derivative-scaling) により $(\nabla^h)^mT=(\nabla^g)^mT$ です。新しい正規直交基底は $\tilde e_i=e_i/\sqrt c$ で、引数の総数は $r+m$ 個なので、各成分は $c^{-(r+m)/2}$ 倍されます。二乗和の平方根も同じ正の倍率を持つので

$$
|(\nabla^h)^mT|_h=c^{-(r+m)/2}|(\nabla^g)^mT|_g.
$$

曲率ではテンソル自身が $\operatorname{Rm}_h=c\operatorname{Rm}_g$ に変わるので、$r=4$ を代入した倍率にさらに $c$ を掛け、$c^{-1-m/2}$ を得ます。
<!-- solution-end -->

<a id="ex-rcg8-b02"></a>
### RCG8-B02 単位球の体積から非崩壊へ

- Level: B

連結完備な境界なしの滑らかな $n\ge2$ 次元基点付き Riemann 多様体列で 正の尺度 $Q_j>0$、全点で $|\operatorname{Rm}_{g_j}|_{g_j}\le C Q_j$、$V^{g_j}_{p_j}(Q_j^{-1/2})\ge vQ_j^{-n/2}$（$C,v>0$）とする。$h_j=Q_jg_j$ の基点単射半径に一様な正の下界があることを示せ。

<!-- solution-start -->
[体積の変換](../RCG4/index.md#prop-rcg4-volume-scaling) に $\lambda=\sqrt{Q_j}$ を入れると

$$
V^{h_j}_{p_j}(1)=Q_j^{n/2}V^{g_j}_{p_j}(Q_j^{-1/2})\ge v.
$$

[曲率の変換](#prop-rcg8-curvature-derivative-scaling) から曲率ノルムは高々 $C$。任意の二次元接平面を正規直交基底の最初の二方向に取ると、その断面曲率はテンソルの一成分なので絶対値は $C$ 以下です。$h_j$ は完備で次元固定、単位球体積は $v$ 以上なので [体積下界から一様な単射半径下界](../RCG5/index.md#cor-rcg5-uniform-injectivity) を適用し、$i_{h_j}(p_j)\ge i_0(n,C,v)>0$ を得ます。これだけでは高階曲率導関数の評価は得られないため、滑らかな部分極限には別途その上界が必要です。
<!-- solution-end -->

<a id="ex-rcg8-b03"></a>
### RCG8-B03 拡大率と短い周期の競合

- Level: B

基点 $([0],0)$ を持つ円周 $j^{-2}$ の平坦円柱を $c_j=j^\alpha$ 倍する。$\alpha$ は実数とする。単射半径を求め、$\alpha=4$ と $\alpha>4$ の極限を具体的に構成せよ。

<!-- solution-start -->
[単射半径の変換](#prop-rcg8-injectivity-scaling) より新しい単射半径は $j^{\alpha/2-2}/2$ です。新しい円周 $L_j=j^{\alpha/2-2}$ の円柱へは

$$
([u],v)\longmapsto ([j^{\alpha/2}u],j^{\alpha/2}v)
$$

で等長な微分同相が得られます。周期 $j^{-2}$ はちょうど $L_j$ に移り、微分は $j^{\alpha/2}I$ なので標準積計量の引き戻しは $j^\alpha I$ です。

$\alpha=4$ なら $L_j=1$ です。全ての円柱は同じ長さ1の円と直線の積に等長であり、基点を原点に取れば定数列の極限です。

$\alpha>4$ なら $L_j\to\infty$ です。平面の開球 $B_e(0,L_j/4)$ から新円柱へ

$$
(x,y)\longmapsto([x],y)
$$

と写します。球内の横方向の差は $L_j/2$ 未満なので周期による衝突はなく、微分は恒等、引き戻し計量も恒等です。

領域は増大して全コンパクト集合を覆い、基点と完備性も保ちます。[基点付き滑らかな Cheeger–Gromov 収束](../RCG7/index.md#def-rcg7-pointed-smooth-convergence) の全条件が成立し、平面が極限となります。
<!-- solution-end -->

<a id="ex-rcg8-c01"></a>
### RCG8-C01 曲率正規化と崩壊

- Level: C

単位標準二次元球面 $S^2$ と円周 $j^{-1}$ の円の積に標準積計量 $k_j$ を入れ、$g_j=j^{-2}k_j$ とする。基点は任意に固定する。

1. $g_j$ の曲率ノルムと全ての正階曲率導関数を求めよ。
2. 曲率正規化を行い、正規化後の単射半径が0に近づくことを示せ。
3. 三次元の滑らかな極限がないことを示せ。

<!-- solution-start -->
(1) 積座標では計量行列は球面ブロックと円のブロックからなり、球面の成分は円の座標に依存せず、円の成分も球面座標に依存しません。[Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) に入れます。球面座標を $x^1,x^2$、円の局所弧長座標を $z$ とし、この段落では $g_{ab}$ を積計量 $k_j$ の座標成分（$g^{ab}$ は逆行列の成分）と書きます。計量行列と逆行列はいずれもブロック対角であり、例えば

$$
\Gamma^a_{bz}
=\frac12 g^{ad}(\partial_b g_{zd}+\partial_z g_{bd}-\partial_d g_{bz})
=0
$$

です（$a,b,d$ は球面添字）。同じ理由で $\Gamma^z_{ab}$ と $\Gamma^a_{zz}$ も0で、各ブロック内の係数はその因子の接続係数です。[曲率の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) の偏微分項は異なる因子の方向で微分すると0、二次積も異なる因子の係数を縮約すると0です。従って曲率の混合成分は0です。円には局所弧長座標を使えば計量係数1で接続係数0となり、円の曲率成分も0です。

球面の [定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) の公式は計量の二次積であり、断面曲率1は定数です。[Levi-Civita 接続の計量両立性](../../GEO/GEO13/index.md#def-geo13-levi-civita) により球面の計量の共変微分は0です。積の微分則で計量の二次積を微分すると各項が0になるため球面の曲率の共変微分も0です。積接続は各因子を保つため積の曲率も平行、全ての正階導関数が0です。積の正規直交基底の最初の二方向を球面、第三方向を円に取ると、$\operatorname{Rm}_{1221}=\operatorname{Rm}_{2112}=1$、$\operatorname{Rm}_{1212}=\operatorname{Rm}_{2121}=-1$、残りは0なので $|\operatorname{Rm}_{k_j}|_{k_j}=2$ です。

[曲率導関数の変換](#prop-rcg8-curvature-derivative-scaling) に $c=j^{-2}$ を入れると

$$
|\operatorname{Rm}_{g_j}|_{g_j}=2j^2,\qquad
|(\nabla^{g_j})^m\operatorname{Rm}_{g_j}|_{g_j}=0
\quad(m\ge1).
$$

(2) $Q_j=2j^2>0$ なので [基点での曲率正規化](#def-rcg8-curvature-normalization) による計量は $h_j=Q_jg_j=2k_j$ です。円の長さは $\sqrt2/j$ になります。

基点での円方向の $h_j$ 単位ベクトルを $u$ とすると、初速度

$$
\pm\frac{\sqrt2}{2j}u
$$

の二つの測地線は時刻1までに反対向きに半周進み、球面座標を変えず同じ終点に着きます。

積接続の分離からこれらは測地線なので、指数写像はその二つの速度を含む開球上では単射ではありません。[単射半径](../RCG5/index.md#def-rcg5-injectivity-radius) の定義から

$$
0\le i_{h_j}(p_j)\le\frac{\sqrt2}{2j}\longrightarrow0.
$$

(3) 球面の面積は $4\pi$、積計量では行列式が二つのブロックの行列式の積になるので元の積の体積は $4\pi/j$。[計量の定数倍と球体積比](../RCG4/index.md#prop-rcg4-volume-scaling) により新しい三次元の体積は

$$
\operatorname{Vol}_{h_j}(M_j)=2^{3/2}\frac{4\pi}{j}\to0.
$$

仮に三次元の滑らかな基点付き極限が存在すれば、小さな閉座標球 $K$ の極限体積は正です。[引き戻し計量の収束と幾何量](../RCG7/index.md#prop-rcg7-local-geometric-convergence) により比較写像の像の体積がその正の値に収束する必要があります。しかし像の体積は全体積以下で0に収束し、矛盾します。

曲率は1に正規化され全導関数上界も満たすのに、[曲率正規化列の滑らかな部分極限](#cor-rcg8-normalized-compactness) の単射半径下界が壊れています。曲率の制御と非崩壊は別々の条件であることが分かります。
<!-- solution-end -->

## 6. 系列のまとめ

曲率を測る尺度と局所座標を取れる尺度を切り分けて考えることが、幾何解析のコンパクト性の基本です。曲率が大きい領域を拡大したときは、曲率導関数と基点の単射半径を新しい単位で計算し、[基点付き滑らかな幾何的コンパクト性](../RCG7/index.md#thm-rcg7-pointed-compactness) の仮定を確認します。これが後の曲率発展方程式の拡大極限を調べる基盤となります。

## 参考文献

- P. Topping, [Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/), Cambridge University Press, 2006, §7.1（基点付き滑らかな収束とコンパクト性）。
