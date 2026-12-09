# RFL7 スカラー最大値原理・曲率下限

前提：[RFL3 曲率テンソル・Ricci・スカラー曲率の発展](../RFL3/index.md)、[RFL6 短時間存在と一意性：準線形放物系の入力と復元](../RFL6/index.md)、[PDE3 熱方程式](../../../解析系/PDE/PDE3/index.md)。

## 1. 曲率の最小値をどう追うか

滑らかな閉多様体（コンパクトかつ境界なし）上の計量を考えます。[閉多様体上のRicciフローの短時間存在](../RFL6/index.md#thm-rfl6-existence)により、滑らかな初期計量から少なくとも短時間の解を得られます。ここから先は解が存在する区間で曲率を評価します。計量の方程式を直接解くのではなく、[非正規化 Ricci フローのスカラー曲率発展式](../RFL3/index.md#thm-rfl3-scalar-evolution)を使います。RFL3の記号 $S,H$ をここではそれぞれ [スカラー曲率と Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) $R,\operatorname{Ric}$ と書きます。$\Delta_{g(t)}$ は時刻 $t$ の計量に関する空間 Laplace 作用素であり、その座標表示を第2節で確認します。$\partial_t=\partial/\partial t$ は空間点を固定した時間微分です。

$$
\partial_t R=\Delta_{g(t)}R+2|\operatorname{Ric}|_{g(t)}^2.
$$

右辺の二乗項は非負ですが、拡散項は一般の点では負にもなります。したがって各点の曲率の単調増加は結論できません。一方、空間最小点なら拡散項は非負です。最小点そのものは時刻とともに移り、最小値の関数も微分可能とは限りません。そこで滑らかな比較関数を用いて、最小値を直接微分せず下限を追跡します。

以下、$M$ は空でない滑らかな閉多様体（コンパクトかつ境界なし）、$g(t)$ は $[0,T]$ 上の滑らかな [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) の族とします。各計量は接空間上の正定値対称双線形形式です。$T>0$ とします。

関数 $u=u(x,t)$ の時間微分は空間点 $x$ を固定して行います。

$$
\partial_tu=\frac{\partial u}{\partial t}=u_t.
$$

時間だけに依存する関数 $y(t)$ では

$$
y'=\frac{dy}{dt}=\partial_t y
$$

と書きます。端点では片側微分を使います。$\Delta$ と略記するときも、その時刻の計量 $g(t)$ を用います。

## 2. 動く計量上での最大値原理

時間に依存しない局所座標 $(x^1,\ldots,x^n)$ を取り、$\partial_i=\partial/\partial x^i$ とします。計量行列の成分とその逆行列の成分を

$$
g_{ij}=g(t)(\partial_i,\partial_j),\qquad (g^{ij})=(g_{ij})^{-1}
$$

と書きます。添字は1から $n$ を走り、上下に繰り返す添字は和を取ります。

各時刻の [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) の [Christoffel 係数](../../GEO/GEO13/index.md#def-geo13-christoffel) を $\Gamma^k_{ij}$ とします。関数 $u$ の微分 $du$ は成分 $\partial_j u$ の1形式です。

[テンソル場の共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate) を $du$ に適用すると、二階共変微分の成分は

$$
(\nabla^2u)_{ij}=\partial_i\partial_j u-\Gamma^k_{ij}\partial_k u.
$$

Laplace 作用素はこの計量によるトレースです。

$$
\Delta_{g(t)}u=g^{ij}(t)(\nabla^2u)_{ij}.
$$

空間最大点 $p$ では、時刻 $t$ を固定して $\partial_k u(p,t)=0$ なので接続項が消えます。

座標表示で $p$ の座標を $q$ とし、接ベクトル $v=v^i\partial_i$ を取ります。座標内の直線

$$
q+s(v^1,\ldots,v^n)
$$

を以下では $q+sv$ と略記します。十分小さい $s$ でこの直線上の関数は $s=0$ に最大値を持ち、一変数の二階微分が非正です。座標内の直線に沿って空間変数を微分すると

$$
\left.\frac{d^2}{ds^2}u(q+sv,t)\right|_{s=0}
=v^iv^j\partial_i\partial_j u(p,t)
=(\nabla^2u)_p(v,v)\le0.
$$

ここで $u(q+sv,t)$ は座標で表示した関数です。$g(t)$ の正定値性により接空間に正規直交基底 $e_1,\ldots,e_n$ を取れます。この基底では計量と逆計量の成分はいずれも単位行列なので、二階共変微分の計量トレースは

$$
\Delta_{g(t)}u(p,t)=\sum_{\alpha=1}^n(\nabla^2u)_p(e_\alpha,e_\alpha)\le0.
$$

各項が非正であることが、計量トレースの符号を保証します。最小点では逆の符号になります。

[PDE3の熱方程式の最大原理](../../../解析系/PDE/PDE3/index.md#thm-pde3-maximum-principle)で使った微小な時間傾斜を、時刻ごとに計量が変わる状況へ拡張します。空間最大点での符号判定に必要なのはその時刻の正定値性だけです。

<a id="thm-rfl7-scalar-maximum"></a>

<!-- formal-statement-start -->
> **定理（時間依存計量上のスカラー最大値原理）**
>
> $M$ を閉多様体、$g(t)$ を $[0,T]$ 上の滑らかな Riemann 計量族とする。実関数 $u$ は空間二階・時間一階の連続微分を持ち、連続関数 $a$ に対し

$$
(\partial_t-\Delta_{g(t)})u\le a(x,t)u
$$

> を満たすとする。初期値が $u(x,0)\le0$ なら、全区間で $u\le0$ である。
<!-- formal-statement-end -->

この形は単なる熱方程式に加えて、未知量に比例する項があるときも符号を保存します。指数因子で比例項を制御し、微小な摂動で厳密な矛盾を作ります。

<!-- proof-start -->
### 証明

コンパクトな $M\times[0,T]$ 上で $a$ は上に有界です。$A=\max(0,\max a)$ とし、$v=e^{-At}u$ とおきます。指数因子は空間的に一定なので

$$
(\partial_t-\Delta)v
=e^{-At}((\partial_t-\Delta)u-Au)
\le(a-A)v.
$$

$\varepsilon>0$ に対して $w=v-\varepsilon(1+t)$ と置くと

$$
(\partial_t-\Delta)w
\le(a-A)w+(a-A)\varepsilon(1+t)-\varepsilon
\le(a-A)w-\varepsilon.
$$

$w$ が正値を取ると仮定します。コンパクト性により正の時空最大値を取る点 $(p,s)$ が存在します。初期時刻では $w\le-\varepsilon$ なので $s>0$ です。時刻 $s$ での空間最大性から $\Delta w(p,s)\le0$。時間方向では左からの差分

$$
\frac{w(p,s)-w(p,s-h)}{h}\ge0
\qquad (0<h\le s)
$$

を $h\downarrow0$ として $\partial_t w(p,s)\ge0$ を得ます。これは $s=T$ でも成立します。ゆえに

$$
0\le(\partial_t-\Delta)w(p,s)
\le(a(p,s)-A)w(p,s)-\varepsilon<0.
$$

矛盾したので $w\le0$ です。各点で $\varepsilon\downarrow0$ とすると $v\le0$、正の指数因子を掛け戻すと $u\le0$ です。
<!-- proof-end -->

例えば周期 $2\pi$ の円周で $g(t)=c(t)dx^2$、$c(t)>0$ とし、$u(x,t)=-e^{2t}$ とします。空間微分は0で、$a=2$ なら $\partial_tu=2u$。初期値は $-1$ なので符号保存の条件を実際に満たします。空間的に一様でない例は演習 A01 で確認します。

特に $a=0$ の場合、$u(x,t)-\max_M u(\cdot,0)$ に[上の原理](#thm-rfl7-scalar-maximum)を適用すれば最大値が初期最大値を超えないことが分かります。逆に $u_t-\Delta u\ge0$ の場合は $-u$ に同じ議論を適用して、最小値が初期最小値を下回らないことが分かります。

## 3. PDE と時間だけの ODE を比較する

曲率の反応項を空間微分なしの常微分方程式で置き換えたいとします。比較関数 $y(t)$ が満たす式が $y'=f(y)$ で、未知関数 $u$ が満たす式が $\partial_tu-\Delta u\ge f(u)$ なら、初期状態で $y(0)\le u(x,0)$ であることから同じ順序を保ちたいのです。

ここで $f$ が単調増加である必要はありません。差 $f(y)-f(u)$ を差 $y-u$ に比例する項として正確に表せば、第2節を使えます。

<a id="thm-rfl7-ode-comparison"></a>

<!-- formal-statement-start -->
> **定理（時間依存計量上のスカラー ODE 比較）**
>
> 閉多様体上の滑らかな計量族 $g(t)$ と空間二階・時間一階の連続微分を持つ実関数 $u$ を $[0,T]$ 上で考える。$f$ は開区間 $J$ 上の $C^1$ 関数とする。$u$ と $C^1$ 関数 $y(t)$ の値はすべて $J$ に属し、

$$
(\partial_t-\Delta_{g(t)})u\ge f(u),
\qquad y'=f(y)
$$

> を満たすとする。$u(x,0)\ge y(0)$ なら、全区間で $u(x,t)\ge y(t)$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$d=y-u$ と置きます。$y$ は空間的に一定なので $\Delta y=0$ であり、

$$
(\partial_t-\Delta)d
\le f(y)-f(u).
$$

固定した $(x,t)$ で $s\in[0,1]$ に対し $z(s)=u+s(y-u)$ と置くと、区間 $J$ の凸性により $z(s)\in J$。[連鎖律](../../../基礎科目/RA/RA3/index.md#prop-ra3-chain-rule)を $f\circ z$ に適用すると

$$
(f\circ z)'(s)=\frac{d}{ds}f(z(s))=f'(z(s))(y-u).
$$

ここで左辺のプライムは補間変数 $s$ に関する微分、$f'$ は $f$ の実数引数に関する導関数です。$x,t$ は固定しています。この導関数は連続であるため、[微積分学の基本定理II](../../../基礎科目/RA/RA4/index.md#thm-ra4-ftc2)を区間 $[0,1]$ に適用すると

$$
f(y)-f(u)
=\int_0^1 f'(z(s))(y-u)\,ds
=b(x,t)d,
$$

$$
b(x,t)=\int_0^1 f'(u+s(y-u))\,ds.
$$

この表示は $d=0$ でも有効です。$u,y$ の値の範囲を含む閉区間はコンパクトで $J$ 内にあるため $f'$ はその上で有界です。さらに連続性と一様連続性から $b$ は連続です。

$d(x,0)\le0$ なので [時間依存計量上のスカラー最大値原理](#thm-rfl7-scalar-maximum) を係数 $a=b$ として適用し $d\le0$ を得ます。すなわち $u\ge y$ です。
<!-- proof-end -->

例えば $f(z)=-z$、$u(x,t)=2e^{-t}+1$、$y(t)=2e^{-t}$ なら $\partial_tu-\Delta u=-2e^{-t}\ge-u$、$y'=-y$、初期差は1です。$f$ が減少関数でも比較できます。

ODE 解の存在区間を越えてこの定理を適用することはできません。以下では各有限の共通閉時間区間で適用してから、必要に応じてその区間を延ばします。

## 4. Ricci 曲率の二乗和からスカラー曲率の二乗へ

[Ricci 曲率・スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) の定義では、スカラー曲率は Ricci 曲率の計量トレースです。Ricci 曲率は対称双線形形式であり、曲率発展式に出るのはその計量ノルムの二乗です。RFL3の発展式における座標表示は $|\operatorname{Ric}|_g^2=g^{ia}g^{jb}\operatorname{Ric}_{ij}\operatorname{Ric}_{ab}$ です。トレースだけからこの二乗和を評価できれば、スカラー曲率だけの比較が閉じます。

<a id="lem-rfl7-trace-bound"></a>

<!-- formal-statement-start -->
> **補題（Ricci 曲率のトレース二乗評価）**
>
> $n$ 次元 Riemann 多様体（$n\ge2$）の任意の点でスカラー曲率 $R$ と Ricci 曲率について

$$
|\operatorname{Ric}|_g^2\ge\frac{R^2}{n}.
$$

> 等号はその点で $\operatorname{Ric}=(R/n)g$ である場合とその場合に限る。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Ricci 曲率・スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)の定義を、その点の正規直交基底 $e_1,\ldots,e_n$ に適用します。成分を $h_{ij}=\operatorname{Ric}(e_i,e_j)$ とすると、計量成分は $\delta_{ij}$（Kronecker のデルタ、$i=j$ で1、それ以外で0）なので

$$
R=\sum_i h_{ii},\qquad
|\operatorname{Ric}|_g^2=\sum_{i,j}h_{ij}^2.
$$

対角項と非対角項を分けると

$$
\begin{aligned}
\sum_{i,j}(h_{ij}-\tfrac Rn\delta_{ij})^2
&=\sum_{i,j}h_{ij}^2-\frac{2R}{n}\sum_i h_{ii}
+\frac{R^2}{n^2}n\\
&=|\operatorname{Ric}|_g^2-\frac{R^2}{n}.
\end{aligned}
$$

左辺は非負です。左辺が0であるのは全成分が0の場合に限ります。従って等号条件は、基底上で $h_{ij}=(R/n)\delta_{ij}$ が成り立つことです。任意の接ベクトル $v=\sum_i v^ie_i$、$w=\sum_j w^je_j$ に対して双線形性から

$$
\operatorname{Ric}(v,w)
=\sum_{i,j}v^iw^jh_{ij}
=\frac Rn\sum_i v^iw^i
=\frac Rn g(v,w).
$$

逆にこの形式の等式が成立すれば、$v=e_i,w=e_j$ を代入して各成分の等式が得られます。
<!-- proof-end -->

例えば $n=3$ で正規直交基底における Ricci 成分が対角に $2,2,-1$、非対角が0なら

$$
R=2+2-1=3,\qquad
|\operatorname{Ric}|_g^2=4+4+1=9,\qquad
R^2/n=3.
$$

このとき $\operatorname{Ric}-(R/n)g$ の対角成分は $1,1,-2$、非対角成分は0で、その二乗和は $1+1+4=6=9-3$ です。曲率の不均一な成分が大きいほど、この評価には余裕が生じます。

## 5. スカラー曲率の下限

ここでは $g(t)$ を閉多様体上の滑らかな [非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow)とします。初期スカラー曲率の任意の一様下限を $r_0$ とします。最も強い初期下限として $\min_M R(\cdot,0)$ を選べます。

[スカラー曲率発展式](../RFL3/index.md#thm-rfl3-scalar-evolution)と[トレース二乗評価](#lem-rfl7-trace-bound)から

$$
(\partial_t-\Delta)R=2|\operatorname{Ric}|_g^2
\ge \frac2n R^2.
$$

空間拡散を持たない比較方程式は

$$
y'=\frac2n y^2,\qquad y(0)=r_0.
$$

$r_0=0$ なら $y=0$ は解です。$r_0\ne0$ では、初期値から連続性により少なくとも初期時刻の近くで $y\ne0$ です。この範囲で [連鎖律](../../../基礎科目/RA/RA3/index.md#prop-ra3-chain-rule) を実数引数の関数 $z\mapsto 1/z$ と時間だけに依存する関数 $y(t)$ の合成に適用すると

$$
(1/y)'=-y'/y^2=-2/n.
$$

非零性が保たれる区間で [微積分学の基本定理II](../../../基礎科目/RA/RA4/index.md#thm-ra4-ftc2) を用いると

$$
\frac1{y(t)}-\frac1{r_0}=\int_0^t-\frac2n\,d\tau=-\frac{2t}{n}.
$$

したがって

$$
y(t)=\frac{r_0}{1-2r_0t/n}.
$$

この候補は $r_0=0$ の場合も含みます。分母が正である区間では滑らかで、$y(0)=r_0$ を満たします。直接微分すると

$$
\frac{dy}{dt}=\frac{2r_0^2/n}{(1-2r_0t/n)^2}=\frac2n y(t)^2.
$$

従って、導出時に仮定した非零区間を越えて解であると推測するのではなく、この式が分母の正の区間全体で比較方程式を満たすことを確認できました。

<a id="thm-rfl7-scalar-lower-bound"></a>

<!-- formal-statement-start -->
> **定理（Ricci フローのスカラー曲率下限）**
>
> $M$ を閉 $n$ 次元多様体（$n\ge2$）とし、$g(t)$ を $[0,T]$ 上の滑らかな非正規化 Ricci フローとする。初期スカラー曲率が全点で $R(x,0)\ge r_0$ なら、$0\le t\le T$ かつ $1-2r_0t/n>0$ において

$$
R(x,t)\ge \frac{r_0}{1-2r_0t/n}
$$

> が全点で成り立つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

任意の $s\le T$ で $1-2r_0s/n>0$ を満たすものを取ります。$r_0\le0$ なら分母は常に1以上、$r_0>0$ なら分母は減少するので $[0,s]$ 全体で正です。

$u=R$、$f(z)=2z^2/n$、$J=\mathbb R$ とし、上で得た $y(t)$ を使います。

[スカラー曲率発展式](../RFL3/index.md#thm-rfl3-scalar-evolution)と[トレース二乗評価](#lem-rfl7-trace-bound)により、比較に必要な不等式が得られます。

$$
u_t-\Delta u\ge f(u),\qquad y'=f(y).
$$

初期値 $u(x,0)\ge y(0)$、滑らかさ、閉多様体という条件も満たします。

[時間依存計量上のスカラー ODE 比較](#thm-rfl7-ode-comparison)を $[0,s]$ に適用すると $R\ge y$。$s$ は任意なので結論を得ます。
<!-- proof-end -->

### 下限の符号による違い

- $r_0<0$：分母は $1+2|r_0|t/n$。下限は負のまま0へ向かって上がります。任意の正時刻では $R(x,t)>-n/(2t)$ です。実際、$a=|r_0|>0$ とおくと $a/(1+2at/n)<n/(2t)$ です。
- $r_0=0$：非負のスカラー曲率は保存されます。
- $r_0>0$：$t_*=n/(2r_0)$ に向けて下限は発散します。もし滑らかな流れが $[0,t_*]$ に存在すれば、連続関数 $R$ はこのコンパクトな時空上で有界になるため矛盾です。従って滑らかな存在区間はこの時刻を越えられません。下限だけから、それより前に別の特異性が生じないとは言えません。

任意の初期時刻を取り直して同じ議論を使えば、$m(t)=\min_M R(\cdot,t)$ が非減少であることも分かります。実際、時間変数を $\tau\in[s,t]$ とすると、$m(s)-R(x,\tau)$ は発展式から $(\partial_\tau-\Delta)(m(s)-R)\le0$ を満たします。初期値も非正なので、この関数に $a=0$ として[時間依存計量上のスカラー最大値原理](#thm-rfl7-scalar-maximum)を $[s,t]$ で適用できます。最小点が移動しても $m$ を微分する必要はありません。

### 定曲率で等号を確認する

断面曲率 $K_0$ が一定の連結な閉多様体を考えます。閉多様体上の計量は完備です。[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) より $\operatorname{Ric}(g_0)=(n-1)K_0g_0$、$R_0=n(n-1)K_0$ です。[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow)から

$$
g(t)=c(t)g_0,\qquad c(t)=1-2(n-1)K_0t>0.
$$

各時刻で倍率は空間的に一定です。[曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により Ricci 曲率の二共変成分は不変、逆計量は $c^{-1}g_0^{-1}$ なので、トレースは

$$
R(t)=\frac{n(n-1)K_0}{1-2(n-1)K_0t}
=\frac{R_0}{1-2R_0t/n}.
$$

これは[曲率下限](#thm-rfl7-scalar-lower-bound)の等号例です。空間微分が0であり、各時刻で $\operatorname{Ric}=(R/n)g$ となるため、二つの不等式のどちらにも余裕がありません。$K_0>0$ の丸い球面では縮小、$K_0<0$ の閉定曲率空間では拡大となります。

## 6. 仮定と次講への接続

コンパクト性は時空最大点の存在に使いました。例えば境界を持つ区間 $[0,1]$ の熱方程式で $u(x,t)=t+x^2/2$ は $u_t-u_{xx}=0$ ですが、最大値は $t+1/2$ です。初期最大値 $1/2$ を超えるのは空間境界 $x=1$ であり、そこで二階微分が非正だとは言えません。境界のデータを追加する必要があります。

非コンパクト空間では空間境界がなくても極値の達成を保証できません。例えば実直線上の $\arctan x$ の上限 $\pi/2$ はどこでも達成されません。これは最大値原理そのものの反例ではなく、ここで用いた証明手順がそのまま適用できない例です。完全性だけで上の証明を適用せず、無限遠での成長や幾何の制御、適切な補助関数などを別に確かめます。

また、スカラー曲率が非負でも Ricci 曲率の全方向が非負とは限りません。第4節の対角成分 $2,2,-1$ はトレース3に対して第三方向の値が負であり、この推論が成分の情報を失う理由を示しています。次講ではテンソルや曲率作用素に対して、どの集合に値が留まるかという問題を扱います。今回の極値での符号判定と ODE の比較がその基礎になります。

## 7. 演習

<a id="ex-rfl7-a01"></a>

### RFL7-A01 時間依存計量での熱拡散
- Level: A

円周 $\mathbb R/(2\pi\mathbb Z)$ 上で $g(t)=(1+t)dx^2$ とする。$u(x,t)=-1+(1+t)^{-1}\cos x$ が $\partial_tu=\Delta_{g(t)}u$ を満たし、$u\le0$ であることを示せ。

<!-- solution-start -->
円周の局所角度座標 $x$ で計量成分は $g_{xx}=1+t$ です。$t\ge0$ なら正であり、逆行列の成分は $g^{xx}=(1+t)^{-1}$ です。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) を適用すると

$$
\Gamma^x_{xx}=\frac12 g^{xx}\partial_xg_{xx}=0
$$

となります。$u$ の空間二階微分は $-(1+t)^{-1}\cos x$ なので、第2節の Laplace 作用素の表示から

$$
\Delta_g u=(1+t)^{-1}\partial_x^2u
=-(1+t)^{-2}\cos x.
$$

時間微分も $\partial_tu=-(1+t)^{-2}\cos x$ なので方程式を満たします。初期値は $-1+\cos x\le0$。円周は閉多様体で計量は $t\ge0$ で正定値、係数 $a=0$ として [時間依存計量上のスカラー最大値原理](#thm-rfl7-scalar-maximum) を適用すれば $u\le0$。直接にも $\cos x\le1$ から $u\le-1+(1+t)^{-1}\le0$ です。
<!-- solution-end -->

<a id="ex-rfl7-a02"></a>

### RFL7-A02 非対角成分も含む評価
- Level: A

2次元の正規直交基底で Ricci 成分の代わりに対称双線形形式の成分行列 $\begin{pmatrix}3&1\\1&-1\end{pmatrix}$ を考える。トレース、二乗和、トレース二乗の半分を計算し、その差を成分の平方和で確認せよ。

<!-- solution-start -->
トレースは $3-1=2$。二乗和は $9+1+1+1=12$、トレース二乗の半分は $4/2=2$。差は10です。トレースの半分は1なので、単位行列を1倍して引くと $\begin{pmatrix}2&1\\1&-2\end{pmatrix}$ です。その成分二乗和は $4+1+1+4=10$。[トレース二乗評価](#lem-rfl7-trace-bound)の証明と一致します。この行列は正規直交基底に関する対称双線形形式の成分表示であり、実際の2次元 Ricci 曲率と仮定してはいません。
<!-- solution-end -->

<a id="ex-rfl7-a03"></a>

### RFL7-A03 負の初期下限
- Level: A

閉3次元多様体上の滑らかな非正規化 Ricci フローで、初期スカラー曲率が全点で $-6$ 以上とする。$t=1/4$ と $t=1$ における保証下限を求め、下限関数の微分を計算せよ。流れは各時刻まで滑らかに存在するとする。

<!-- solution-start -->
[スカラー曲率下限](#thm-rfl7-scalar-lower-bound)で $r_0=-6$、$n=3$ とすると

$$
y(t)=\frac{-6}{1+4t}.
$$

従って $y(1/4)=-6/2=-3$、$y(1)=-6/5$ です。微分は

$$
y'(t)=\frac{24}{(1+4t)^2}=\frac23 y(t)^2.
$$

分母は全正時刻で正であり、$y$ は0へ下から増加します。
<!-- solution-end -->

<a id="ex-rfl7-a04"></a>

### RFL7-A04 正の下限と存在時刻
- Level: A

閉4次元多様体上の非正規化 Ricci フローについて $R(x,0)\ge8$ とする。下限関数と、滑らかな流れがその時刻まで存在できないと保証される時刻を求めよ。

<!-- solution-start -->
[スカラー曲率下限](#thm-rfl7-scalar-lower-bound)より

$$
R(x,t)\ge\frac8{1-4t},\qquad 0\le t<1/4
$$

です。$t\uparrow1/4$ で右辺は正の無限大に発散します。もし $[0,1/4]$ に滑らかに存在するなら、固定点 $x$ でも $R(x,t)$ は連続で有界となり矛盾します。したがって時刻 $1/4$ を含む滑らかな存在は不可能です。それより前の存在を保証する主張ではありません。
<!-- solution-end -->

<a id="ex-rfl7-b01"></a>

### RFL7-B01 二次反応の比較を直接行う
- Level: B

閉 $n$ 次元多様体（$n\ge2$）上の滑らかな計量族に対し、空間二階・時間一階の連続微分を持つ $u$ と時間一階の連続微分を持つ $y(t)$ が $u_t-\Delta u\ge2u^2/n$、$y'=2y^2/n$、$u(x,0)\ge y(0)$ を満たすとする。共通の有限閉時間区間で $u\ge y$ を、一般の ODE 比較を引用せず第2節から示せ。

<!-- solution-start -->
$d=y-u$ と置けば $\Delta y=0$ です。従って

$$
(\partial_t-\Delta)d
\le\frac2n(y^2-u^2)
=\frac2n(y+u)d.
$$

係数 $a=2(y+u)/n$ は共通閉区間と閉多様体の積上で連続・有界です。初期には $d\le0$。 [時間依存計量上のスカラー最大値原理](#thm-rfl7-scalar-maximum) にこの $a,d$ を入れると $d\le0$、つまり $u\ge y$ が得られます。$u,y$ が負でも因数分解は有効で、二次関数の単調性を仮定していません。
<!-- solution-end -->

<a id="ex-rfl7-b02"></a>

### RFL7-B02 球面と平坦円周の直積
- Level: B

単位2次元球面と平坦円周の直積計量から始まる3次元の Ricci フローを考える。スカラー曲率とその比較下限を計算し、発展式の反応項の差を求めよ。

<!-- solution-start -->
[Ricci フローの直積解](../RFL1/index.md#prop-rfl1-product-flow)と[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow)により球面因子は $c(t)=1-2t$ 倍、円周因子は不変です。$0\le t<1/2$ では $c>0$ です。球面の初期正規直交基底を $E_1,E_2$ とすると、倍率 $c$ の計量で $e_i=c^{-1/2}E_i$ が正規直交基底になります。[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と [曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) から

$$
\operatorname{Ric}_{c g_0}(e_i,e_j)
=g_0(c^{-1/2}E_i,c^{-1/2}E_j)
=c^{-1}\delta_{ij}.
$$

直積解の証明にある Ricci 曲率の因子分解により、平坦円周の単位接方向と混合成分は0です。従って積の正規直交基底で対角成分は $1/c,1/c,0$ となり、

$$
R=2/c,\qquad |\operatorname{Ric}|_g^2=2/c^2.
$$

この解では $R$ は空間的に一定なので $\Delta R=0$ です。$c'=dc/dt=-2$ を用いて時間微分すると

$$
R'=\frac{dR}{dt}=-\frac{2c'}{c^2}=\frac4{c^2}.
$$

反応項と比較反応との差は

$$
2|\operatorname{Ric}|_g^2-\frac23 R^2
=\frac4{c^2}-\frac8{3c^2}
=\frac4{3c^2}>0.
$$

$n=3,r_0=2$ を[スカラー曲率下限](#thm-rfl7-scalar-lower-bound)に代入すると $y(t)=2/(1-4t/3)$。$0<t<1/2$ では $1-2t<1-4t/3$ で両者正なので $R>y$ です。比較下限の発散時刻 $3/4$ より前に球面因子が縮み切ります。
<!-- solution-end -->

<a id="ex-rfl7-b03"></a>

### RFL7-B03 境界データを加えた比較
- Level: B

区間 $[0,1]$ と $t\in[0,T]$ で $u_t-u_{xx}\le a(x,t)u$、$a$ は連続とする。初期値と両端点の値がすべて非正なら $u\le0$ を示せ。$u$ は空間二階・時間一階の連続微分を持つとする。

<!-- solution-start -->
係数 $a$ はコンパクトな $[0,1]\times[0,T]$ 上で連続なので $A=\max(0,\max a)$ は有限です。$\varepsilon>0$ を取り、$v=e^{-At}u$、$w=v-\varepsilon(1+t)$ とします。第2節の [スカラー最大値原理](#thm-rfl7-scalar-maximum) の証明と同様に、時間微分では指数因子も微分し、空間微分では一定として扱います。

$$
v_t-v_{xx}=e^{-At}(u_t-u_{xx}-Au)\le(a-A)v.
$$

従って $v=w+\varepsilon(1+t)$ を代入すると

$$
\begin{aligned}
w_t-w_{xx}
&\le(a-A)v-\varepsilon\\
&=(a-A)w+(a-A)\varepsilon(1+t)-\varepsilon\\
&\le(a-A)w-\varepsilon.
\end{aligned}
$$

最後の不等式は $a-A\le0$ と $\varepsilon(1+t)>0$ によります。

初期時刻と空間端点では $u\le0$ なので $w<0$。もし $w$ の正の時空最大値があれば、その点 $(p,s)$ は $0<p<1$、$0<s\le T$ にあります。空間内部最大性で $w_{xx}\le0$、左時間差分で $w_t\ge0$。従って

$$
0\le w_t-w_{xx}\le(a-A)w-\varepsilon<0
$$

となり矛盾します。$\varepsilon\downarrow0$ として $v\le0$、従って $u\le0$。境界条件は正の最大点を空間内部に限定するために使われました。
<!-- solution-end -->

<a id="ex-rfl7-c01"></a>

### RFL7-C01 負の下限を時間スケールで読む
- Level: C

閉 $n$ 次元多様体（$n\ge2$）上の滑らかな非正規化 Ricci フローについて、任意の初期スカラー曲率を許す。

1. 流れが滑らかに存在する任意の正時刻 $t$ で $R(x,t)>-n/(2t)$ を示せ。
2. 初期断面曲率 $-1$ の連結な閉定曲率空間で解を求め、$tR(t)$ の長時間極限を求めよ。
3. この極限から一様下限の係数 $n/2$ が一般に小さくできないことを説明せよ。

<!-- solution-start -->
**（1）** コンパクト性と初期曲率の連続性から $m_0=\min_M R(\cdot,0)$ が有限です。$m_0\ge0$ なら初期下限として $r_0=0$ を選べるので、[スカラー曲率下限](#thm-rfl7-scalar-lower-bound) により全存在区間で $R\ge0$。$m_0<0$ なら $a=-m_0>0$ として

$$
R(x,t)\ge-\frac{a}{1+2at/n}.
$$

分母を通分すると

$$
-\frac{a}{1+2at/n}+\frac n{2t}
=\frac{n}{2t(1+2at/n)}>0.
$$

よって主張が成り立ちます。

**（2）** [定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から $\operatorname{Ric}(g_0)=-(n-1)g_0$ なので [Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow) により $g(t)=(1+2(n-1)t)g_0$。係数は全 $t\ge0$ で正です。[曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により二共変 Ricci 成分は固定され、逆計量は係数の逆数倍となるため

$$
R(t)=\frac{-n(n-1)}{1+2(n-1)t}.
$$

$t>0$ で分子・分母を $t$ で割れば

$$
tR(t)=\frac{-n(n-1)}{t^{-1}+2(n-1)}
\longrightarrow-\frac n2.
$$

**（3）** 仮に一般の下限が $R(x,t)\ge-C/t$、$C<n/2$ であれば、この例でも $tR(t)\ge-C$ が全正時刻で成立するはずです。極限を取ると $-n/2\ge-C$、すなわち $C\ge n/2$ となり矛盾です。有限時刻で等号を取る必要はなく、長時間極限で係数の最良性が確定します。
<!-- solution-end -->

## 8. まとめ

時間依存計量上でも空間極値での Laplace 作用素の符号は保たれます。時間の微小摂動で符号保存を証明し、差の方程式によって反応 ODE との比較へ移れます。Ricci 曲率の二乗和をトレースで評価すると、閉多様体上の非正規化 Ricci フローに対するスカラー曲率下限が得られます。これらは後の曲率条件の保存や導関数評価で使う基本的な方法です。
