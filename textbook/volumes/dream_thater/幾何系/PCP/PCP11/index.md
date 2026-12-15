# PCP11 3次元kappa解の定義・pinching・非崩壊

## 1. 特異点の模型を一つのクラスにまとめる

[PCP10の有限時間閉フローの非平坦古代拡大極限](../PCP10/index.md#thm-pcp10-ancient-limit) では、曲率が発散する閉多様体から、過去へ無限に続く完備な非平坦フローを取り出しました。次に、この極限に共通する条件を整理し、元の閉多様体に依存せず模型そのものを調べます。

以下、$M$ は境界のない連結3次元滑らかな多様体、$g(t)$ は [非正規化 Ricci フロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) です。時間を平行移動して $-\infty<t\le0$ とします。これは [古代解（ancient 解）](../../RFL/RFL16/index.md#def-rfl16-ancient) の時間区間であり、0で必ず特異になるという意味ではありません。完備とは各時刻の距離について Cauchy 列が収束することです。

$B_t(x,r)$ は時刻 $t$ の距離による開球、$V_t(x,r)$ はその3次元体積、$q=|\mathrm{Rm}|$ は正規直交枠で測った曲率テンソルのノルム、$R$ はスカラー曲率です。

[曲率作用素の行列表現](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix) に従って、曲率を2次外積空間上の対称行列 $A$ として表します。時刻と点を固定し、接空間の正規直交基底 $e_1,e_2,e_3$ から、2次外積空間の正規直交基底 $e_2\wedge e_3,e_3\wedge e_1,e_1\wedge e_2$ を取ります。この順に添字対を $P_1,P_2,P_3$ とし、$P_a=(i,j)$、$P_b=(k,\ell)$ に対して

$$
A_{ab}=\operatorname{Rm}(e_i,e_j,e_\ell,e_k)
$$

です。対角成分は断面曲率です。曲率作用素の非負性とは、任意の2次外積の成分列 $v$ に対して二次形式 $v^{\mathsf T}Av\ge0$ となることです。[実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral) により固有値を $\lambda_1,\lambda_2,\lambda_3$ とし、固有ベクトル基底での成分を $z_i$ とすれば

$$
v^{\mathsf T}Av=\sum_{i=1}^3\lambda_i z_i^2.
$$

従って全ての固有値が0以上であることと非負性は同値です。正定値性では非零の成分列に対する厳密な正値を要求します。[Ricci・スカラー曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) と [曲率ノルム恒等式の証明](../../RCG/RCG1/index.md#prop-rcg1-curvature-norm) から

$$
R=2\sum_{i=1}^3\lambda_i,\qquad
q=2\sqrt{\sum_{i=1}^3\lambda_i^2}.
$$

したがって非負曲率作用素の下では

$$
q\le R\le\sqrt3\,q.
$$

左は $(\sum_i\lambda_i)^2-\sum_i\lambda_i^2=2\sum_{i<j}\lambda_i\lambda_j\ge0$、右は3成分の [Cauchy–Schwarz 不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) $(\sum_i\lambda_i)^2\le3\sum_i\lambda_i^2$ によります。このため $R=0$ と $q=0$ は同値です。しかし例えば固有値 $(0,0,1)$ では $R=2$ でも曲率作用素は正定値ではありません。

非崩壊とは、半径 $r$ に対して曲率が $r^{-2}$ 以下に抑えられた球で、体積が一定の正の比率で $r^3$ を下回らない性質です。この下界は、曲率の大小を問わず全ての球に要求するものではありません。特に同じ正定数を全時刻・全中心・全半径で使いたいのです。

<a id="def-pcp11-kappa-solution"></a>

<!-- formal-statement-start -->
> **定義（3次元κ解）**
>
> $\kappa>0$ とする。境界のない連結3次元多様体上の滑らかな Ricci フロー $g(t)$、$-\infty<t\le0$ が次を満たすとき、3次元κ解という。
>
> 1. 各時刻で完備である。
> 2. 任意の有限閉時間区間で全空間の曲率ノルムが一様有界である。
> 3. 全時空間で曲率作用素が非負で、スカラー曲率が正である。
> 4. 全ての時刻、点、半径 $r>0$ に対し、次の非崩壊条件を満たす。

$$
q\le r^{-2}\ \text{on }B_t(x,r)
\quad\Longrightarrow\quad
V_t(x,r)\ge\kappa r^3.
$$

<!-- formal-statement-end -->

ここでは終端時刻の空間球に曲率上界を課す形を採用します。過去の時空間近傍にも曲率条件を課す形の非崩壊を直ちに含みます。非負曲率の場合、スカラー曲率を使う定義とも定数を変更すれば同等です。例えば $q\le r^{-2}$ なら $R\le\sqrt3\,r^{-2}$ であり、半径 $r/3^{1/4}$ の内球には $R$ を用いた条件が成立します。スカラー曲率による非崩壊定数を $\kappa_R>0$ とすると、内球の包含により

$$
V_t(x,r)\ge V_t(x,r/3^{1/4})
\ge 3^{-3/4}\kappa_R r^3.
$$

逆に $R\le r^{-2}$ なら $q\le r^{-2}$ なので、曲率ノルムによる非崩壊定数をそのまま使えます。

## 2. 球と円柱で定義を確認する

<!-- definition-example-start: def-pcp11-kappa-solution -->

**定義の確認**

単位丸球面 $S^m$ の計量を $\sigma_m$、直線因子の座標を $y$ とします。$dy^2$ は直線上の標準計量 $dy\otimes dy$ です。[Einstein 計量からの定数倍解](../../RFL/RFL1/index.md#prop-rfl1-einstein-flow) と [Ricci フローの直積解](../../RFL/RFL1/index.md#prop-rfl1-product-flow) により、定数 $a,b>0$ について次の二つは Ricci フローです。

$$
g_S(t)=(a-4t)\sigma_3,\qquad
g_C(t)=(b-2t)\sigma_2+dy^2.
$$

後者は $S^2\times\mathbb R$ 上の計量です。球面因子の Ricci は単位計量の $m-1$ 倍、平坦な直線の Ricci は0なので、それぞれ計量の時間微分 $-4\sigma_3$ と $-2\sigma_2$ がフロー方程式の右辺に一致します。係数は全ての $t\le0$ で正です。球面は閉多様体なので [Hopf–Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により完備であり、積距離の Cauchy 列は各因子でも Cauchy 列になるため円柱も完備です。

[定断面曲率空間の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と [積の曲率](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) により、球の三固有値は全て $(a-4t)^{-1}$、円柱の三固有値は $((b-2t)^{-1},0,0)$ です。従って

$$
R_S=\frac{6}{a-4t},\qquad q_S=\frac{2\sqrt3}{a-4t},
$$

$$
R_C=q_C=\frac{2}{b-2t}.
$$

両方とも曲率作用素は非負、スカラー曲率は正であり、曲率ノルムは $t=0$ の値以下です。

残る非崩壊は体積を計算して確認します。丸球面の実半径を $h$ とし、中心を北極に取ります。北極からの測地距離を $u$、単位球面 $S^{m-1}$ の点を $\omega$ とすると、球面上の点は

$$
(h\cos(u/h),h\sin(u/h)\omega),\qquad 0<u<\pi h
$$

と書けます。角座標を固定して距離で微分すると

$$
(-\sin(u/h),\cos(u/h)\omega)
$$

となり、長さは1です。

逆に距離を固定し、単位球面の接ベクトル $\xi$ の方向に微分すると

$$
(0,h\sin(u/h)\xi)
$$

となります。$\omega$ と $\xi$ は直交するため、二つの微分の内積は0です。角方向の長さは $h\sin(u/h)$ 倍となり、独立な $m-1$ 方向の体積倍率はその $m-1$ 乗です。従って計量と体積要素は

$$
du^2+h^2\sin^2(u/h)\sigma_{m-1},
\qquad (h\sin(u/h))^{m-1}du\,dV_{\sigma_{m-1}}.
$$

$0\le u\le h$ なら $\sin(u/h)\ge u/(2h)$ です。実際 $0\le z\le1$ で $\cos z\ge 1-z^2/2\ge1/2$ を積分すると得られます。

球面モデルでは $h=\sqrt{a-4t}$ です。曲率条件 $q_S\le r^{-2}$ は $r\le h/\sqrt{2\sqrt3}<h$ を意味します。角方向の単位2球面の面積は $4\pi$ なので

$$
V_t(x,r)=4\pi\int_0^r h^2\sin^2(u/h)\,du
\ge \frac{\pi}{3}r^3.
$$

円柱モデルでは $h=\sqrt{b-2t}$ であり、曲率条件から $r\le h/\sqrt2$ です。中心 $(z,y)$ の球に

$$
B_{S^2(h)}(z,r/2)\times(y-r/2,y+r/2)
$$

が含まれます。二つの因子で順番に移動すれば曲線長の合計が $r$ 未満になるからです。球面の面積要素から

$$
\operatorname{Area}B_{S^2(h)}(z,r/2)
\ge 2\pi\int_0^{r/2}u/2\,du
=\frac{\pi r^2}{8}.
$$

直線区間の長さは $r$ なので、積領域の体積は $\pi r^3/8$ 以上です。以上により両方の模型が同じ $\kappa=\pi/8$ で定義を満たします。この値は最良定数である必要はありません。
<!-- definition-example-end -->

対照的に、静止した標準 $\mathbb R^3$ は曲率0で体積比 $4\pi/3$ を保ちますが、正スカラー曲率の条件を失います。平坦な積 $\mathbb R^2\times S^1$（円周長 $L$）は球体積が $\pi r^2L$ 以下となるため、曲率が0でも $r\to\infty$ で体積比が0になります。古代・完備という二条件だけでは模型の形を制御できません。

## 3. 非平坦ならなぜ全点でスカラー曲率が正になるか

非負曲率作用素から得られるのはまず $R\ge0$ です。非平坦性はある時空間点で $R>0$ を与えるだけなので、全点・全時刻への拡張には発展方程式が必要です。

<a id="thm-pcp11-positive-scalar"></a>

<!-- formal-statement-start -->
> **定理（非平坦古代解のスカラー曲率の正値性）**
>
> 境界のない連結3次元多様体上の古代 Ricci フロー $g(t)$、$-\infty<t\le0$ が各時刻完備で、各有限閉時間区間で曲率ノルムが全空間一様有界、曲率作用素が非負であるとする。ある時空間点で曲率テンソルが非零なら、全時空間で $R>0$ である。
<!-- formal-statement-end -->

まず、一つの時刻で全空間が平坦なら未来も平坦であることを示します。続いて Harnack 評価の連鎖律を、曲率が0でも意味を持つ形で使います。非コンパクトな空間では最大値が存在するとは限らないので、距離によって遠方を抑える補助関数を用意します。

<!-- proof-start -->
### 証明

任意の有限区間 $[a,b]\subset(-\infty,0]$ を取り、$R$ の上界を $H>0$ とします。[曲率作用素の行列表現](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix) で Ricci 行列は $(R/2)I-A$ です。第1節の固有値表示から、その固有値 $\mu_i$ は $\mu_i=\sum_{j\ne i}\lambda_j\ge0$ で、和は $R$ です。よって $\sum_i\mu_i^2\le(\sum_i\mu_i)^2$ から

$$
|\operatorname{Ric}|^2\le R^2\le HR.
$$

[スカラー曲率発展式](../../RFL/RFL3/index.md#thm-rfl3-scalar-evolution) により、$L=\partial_t-\Delta_{g(t)}$ と書くと $LR=2|\operatorname{Ric}|^2\le2HR$ です。ここで $\partial_t$ は空間点を固定した時刻微分、$\Delta_{g(t)}$ は時刻を固定した空間 Laplace 作用素です。$u=e^{-2H(t-a)}R$ と置きます。指数因子は空間に依存しないので

$$
Lu=e^{-2H(t-a)}(LR-2HR)\le0.
$$

また $t\ge a$ なので $0\le u\le H$ です。

全空間で $R(\cdot,a)=0$ と仮定します。中心 $p$ を固定し、$d_t$ を時刻 $t$ の距離とします。

[動く距離の滑らかな上側評価](../../RFL/RFL11/index.md#lem-rfl11-distance-support) の構成は [Shi の高階局所導関数評価の証明](../../RFL/RFL12/index.md#thm-rfl12-shi-local-higher) で完備非コンパクトの場合にも適用されています。各時刻の完備性と [Hopf–Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) から最短測地線が存在し、区間内で曲率ノルムの共通の有限上界 $K>0$ を取れます。

距離が正である点を取り、そこでの距離を $\ell=d_t(p,x)>0$ とします。通常の距離を近傍で上から評価する滑らかな関数 $\rho$ が得られ、接点では

$$
|\nabla\rho|=1,\qquad
L\rho\ge-3K\ell-2(1/\ell+K\ell/3).
$$

この $\rho$ は近傍で距離以上、接点で距離と等しくなります。接点で $\rho=\ell$ なので積の微分から

$$
L(\rho^2)=2\rho L\rho-2|\nabla\rho|^2
\ge-6-\frac{22}{3}K\ell^2.
$$

中心 $x=p$ では距離二乗が近傍で滑らかで、その点で時間微分0、Laplace 作用素は6です。これは [正規座標](../../GEO/GEO14/index.md#def-geo14-normal-coordinates) で距離二乗が座標の二乗和となり、中心で勾配が0、Hessian の対角成分が全て2となるためです。従ってそこでも同じ下界を使えます。

$C=7+8K$ と置き、$F=e^{C(t-a)}(1+d_t(p,x)^2)$ を考えます。$\rho$ を $d_t(p,x)$ の代わりに入れた滑らかな $F_{\rm loc}$ は接点で

$$
LF_{\rm loc}\ge e^{C(t-a)}
\left[C(1+\ell^2)-6-\frac{22}{3}K\ell^2\right]>0.
$$

任意の $\varepsilon>0$ で $w=u-\varepsilon F$ とします。初期時刻で $w<0$ です。正の値を取る点は $d_t(p,x)^2<H/\varepsilon$ の領域に限られ、[動く距離球のコンパクト包含](../../RFL/RFL12/index.md#lem-rfl12-compact-balls) によりこの領域は一つのコンパクト集合に含まれ、距離も連続です。もし $w$ がどこかで正なら、その集合と閉時間区間の積で連続関数 $w$ は正の最大値を達成します。集合の外では $w\le0$ なので、それは全時空間の最大値でもあります。

その接点で $w_{\rm loc}=u-\varepsilon F_{\rm loc}$ は $w$ 以下で等号となるので同じ点で最大です。初期時刻以外での左時間微分は非負、空間 Laplace 作用素は非正です。一方

$$
Lw_{\rm loc}\le-\varepsilon LF_{\rm loc}<0
$$

となり矛盾します。よって $u\le\varepsilon F$。各点で $\varepsilon\downarrow0$ とすれば $u=0$、従って $R=0$ が全区間で続きます。

次に、任意の $a<0$ で $R(\cdot,a)$ が恒等的に0でないことを示します。ある点で曲率が非零になる時刻を $t_*$ とします。

$a<t_*$ で全空間が平坦なら、今の議論を区間 $[a,t_*]$ に適用して矛盾します。

一方、$a\ge t_*$ の場合は [古代解の微分 Harnack 評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) に $V=0$ を代入します。固定点でスカラー曲率は時間に関して非減少なので、曲率が正であった点では、その後も正のままです。端点0の結論は滑らかな収束で得ます。

任意の時空点 $(x,t)$ に対して $a<t$ を取り、$R(y,a)>0$ の点 $y$ を選びます。連結多様体上の滑らかな経路

$$
\gamma:[a,t]\to M,\qquad \gamma(a)=y,\quad\gamma(t)=x
$$

を取ります。速度を $\dot\gamma(s)=d\gamma/ds$ とします。$dR$ は時刻を固定した空間微分、$d/ds$ は点と時刻をともに動かした合成関数の微分です。

[古代解の微分 Harnack 評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) の完備性・有界性・非負性の仮定は全て成立します。$s<0$ で $V=\dot\gamma/2$ を代入すれば

$$
\partial_s R+dR(\dot\gamma)+\tfrac12\operatorname{Ric}(\dot\gamma,\dot\gamma)\ge0.
$$

従って連鎖律により

$$
\frac{d}{ds}R(\gamma(s),s)
=\partial_s R+dR(\dot\gamma)
\ge-\frac12\operatorname{Ric}(\dot\gamma,\dot\gamma).
$$

非負な Ricci 固有値は各々 $R$ 以下なので、右辺は $-\tfrac12 R|\dot\gamma|_{g(s)}^2$ 以上です。$f(s)=R(\gamma(s),s)$、$c(s)=|\dot\gamma|_{g(s)}^2/2$ とすれば、プライムを $s$ による常微分として $f'=df/ds\ge-cf$ です。積分中の $v$ は時刻を走る積分変数です。よって

$$
\frac{d}{ds}\left(e^{\int_a^s c(v)\,dv}f(s)\right)
=e^{\int_a^s c(v)\,dv}(f'+cf)\ge0.
$$

経路上の速度ノルムは連続で有限区間上有界です。従って

$$
R(x,t)\ge R(y,a)
\exp\left(-\frac12\int_a^t|\dot\gamma|_{g(s)}^2ds\right)>0.
$$

終点が $t=0$ の場合も、負の時刻からの連続性により同じ下界が成立します。曲率が正と分かる前に対数を取る必要はありません。
<!-- proof-end -->

## 4. 特異点極限がκ解になる

高曲率の領域では負の固有値が曲率全体に比べて小さくなる性質を Hamilton–Ivey の曲率ピンチング（pinching）と呼びます。ここでは [高曲率における負曲率の相対消失](../../RFL/RFL10/index.md#cor-rfl10-nonnegative-limit) を使った PCP10 の極限に注目します。

<a id="cor-pcp11-kappa-limit"></a>

<!-- formal-statement-start -->
> **系（有限時間閉フローのκ解極限）**
>
> 連結な向き付き閉3次元多様体の非正規化 Ricci フローが有限最大存在時刻 $T>0$ を持つとする。[PCP10の有限時間閉フローの非平坦古代拡大極限](../PCP10/index.md#thm-pcp10-ancient-limit) として構成された極限は、元の初期計量と $T$ に依存するある $\kappa>0$ について3次元κ解である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[有限時間閉フローの非平坦古代拡大極限](../PCP10/index.md#thm-pcp10-ancient-limit) の点選択で得る $Q_j$ は曲率尺度、$t_j$ は元の観測時刻です。$Q_j\to\infty$ であり、

$$
g_j(s)=Q_jg(t_j+s/Q_j).
$$

ここで $s$ は拡大後の時刻です。同定された極限について、極限の各時刻は完備、全時空間の曲率ノルムは2以下です。基点時刻0でノルムは1なので非平坦です。

任意の極限時空間点で曲率ノルムが $c>0$ なら、元の対応点での曲率行列を $A_j$、その Frobenius ノルム（全成分の二乗和の平方根）を $N_j$ とします。第1節の $q=2N_j$ と放物スケールの曲率倍率から $N_j/Q_j\to c/2$ となります。従って $N_j\to\infty$ であり、初期計量は閉多様体上で滑らかなので最小断面曲率に共通の有限下界があります。最小固有値の負の部分を $w_j=\max(0,-\lambda_{\min}(A_j))$ と定め、これに [Hamilton–Ivey の相対消失](../../RFL/RFL10/index.md#cor-rfl10-nonnegative-limit) を適用できます。

$$
\frac{w_j}{Q_j}
=\frac{w_j}{N_j}\frac{N_j}{Q_j}\longrightarrow0.
$$

拡大計量の正規直交枠では曲率行列は $A_j/Q_j$ です。比較写像による滑らかな収束のもとでこれが極限行列 $A_\infty$ に収束するので、任意の単位成分列 $v$ に対して

$$
v^{\mathsf T}A_\infty v
=\lim_{j\to\infty}v^{\mathsf T}(A_j/Q_j)v
\ge-\lim_{j\to\infty}w_j/Q_j=0.
$$

従って極限の全固有値が非負です。曲率ノルムが0の点では行列自体が0です。これで [非平坦古代解のスカラー曲率の正値性](#thm-pcp11-positive-scalar) の仮定が揃い、$R>0$ を得ます。

最後に [拡大極限の全尺度体積下界](../PCP10/index.md#prop-pcp10-limit-volume) により、共通定数 $\kappa_*>0$ が存在して各時刻・各中心・任意の有限半径 $r>0$ で $q\le r^{-2}$ の球の体積は $\kappa_*r^3$ 以上です。ここで $\kappa_*$ は半径や時刻に依存しません。従って定義の全条件を満たします。
<!-- proof-end -->

例えば円柱は [3次元κ解](#def-pcp11-kappa-solution) ですが、曲率0の混合平面を持つ非コンパクトな多様体です。

## 5. 曲率を1に規格化してもクラスは変わらない

異なる曲率の模型を比較するため、観測点のスカラー曲率が1となるように長さと時間の尺度を合わせます。

<a id="prop-pcp11-scaling"></a>

<!-- formal-statement-start -->
> **命題（κ解の放物スケール不変性）**
>
> $g(t)$、$t\le0$ を3次元κ解とし、$t_0\le0$、$Q>0$ とする。次のフローは同じ $\kappa$ の3次元κ解である。

$$
\widehat g(s)=Q g(t_0+s/Q),\qquad s\le0.
$$

> 特に点 $p$ を固定し $Q=R(p,t_0)$ と取れば $\widehat R(p,0)=1$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[放物スケール変換](../../RFL/RFL1/index.md#prop-rfl1-parabolic-scaling) で時間区間は再び過去無限、Ricci フロー方程式も保存されます。距離は $\sqrt Q$ 倍なので完備性は保存されます。有限時間区間は有限時間区間に写り、曲率ノルムと曲率作用素の固有値は $Q^{-1}$ 倍なので、有界性・非負性・正スカラー曲率も保存されます。

拡大時刻 $s\le0$ を固定し、元の時刻を $t=t_0+s/Q$ とします。帽子付きの記号は拡大計量で測る量です。$\widehat q\le r^{-2}$ の拡大球を考えます。対応する元の半径を $\ell=r/\sqrt Q$ と置くと $q=Q\widehat q\le Qr^{-2}=\ell^{-2}$ です。[3次元κ解の非崩壊条件](#def-pcp11-kappa-solution) と体積要素の倍率から

$$
\widehat V(x,r)=Q^{3/2}V(x,\ell)
\ge Q^{3/2}\kappa\ell^3=\kappa r^3.
$$

スカラー曲率も $Q^{-1}$ 倍なので、$Q=R(p,t_0)>0$ を選べば結論を得ます。
<!-- proof-end -->

## 6. 演習

<a id="ex-pcp11-a01"></a>
### PCP11-A01 固有値と曲率

- Level: A

断面曲率尺度の曲率行列の固有値が $(0,2,3)$ の点で、$R,q$ を求め、曲率作用素の非負性と正定値性を判定せよ。

<!-- solution-start -->
第1節の縮約式から

$$
R=2(0+2+3)=10,\qquad q=2\sqrt{0^2+2^2+3^2}=2\sqrt{13}.
$$

全固有値が非負ですが、一つが0なので正定値ではありません。スカラー曲率は正です。
<!-- solution-end -->

<a id="ex-pcp11-a02"></a>
### PCP11-A02 球の曲率条件

- Level: A

$g(t)=(8-4t)\sigma_3$ の時刻 $t=-1$ で $R,q$ と、$q\le r^{-2}$ を満たす最大半径を求めよ。

<!-- solution-start -->
倍率は $8-4(-1)=12$。第2節の丸球の式から

$$
R=6/12=1/2,\qquad q=2\sqrt3/12=\sqrt3/6.
$$

$q$ は正なので $r^2\le1/q=6/\sqrt3=2\sqrt3$、従って最大半径は $\sqrt{2\sqrt3}$ です。
<!-- solution-end -->

<a id="ex-pcp11-a03"></a>
### PCP11-A03 円柱の規格化

- Level: A

$g(t)=(4-2t)\sigma_2+dy^2$ の時刻0でスカラー曲率を1とする放物スケールを求めよ。

<!-- solution-start -->
時刻0で $R=2/4=1/2$ なので [κ解の放物スケール不変性](#prop-pcp11-scaling) に $Q=1/2,t_0=0$ を入れます。

$$
\widehat g(s)=\tfrac12g(2s)
=(2-2s)\sigma_2+\tfrac12dy^2.
$$

時刻0の球面倍率が2になったため $\widehat R=2/2=1$ です。
<!-- solution-end -->

<a id="ex-pcp11-a04"></a>
### PCP11-A04 体積比

- Level: A

元の曲率条件を満たす半径 $1/3$ の球の体積が $1/100$ である。計量を9倍したときの半径、体積、体積比を求めよ。

<!-- solution-start -->
[放物スケール変換](../../RFL/RFL1/index.md#prop-rfl1-parabolic-scaling) の計量倍率 $Q=9$ に対して、長さは $\sqrt9=3$ 倍、3次元体積は $9^{3/2}=27$ 倍なので半径1、体積 $27/100$ となります。元の比も

$$
\frac{1/100}{(1/3)^3}=\frac{27}{100}
$$

であり、比は変化しません。
<!-- solution-end -->

<a id="ex-pcp11-b01"></a>
### PCP11-B01 平坦な円周因子と崩壊

- Level: B

静止した $\mathbb R^2\times S^1$ の積計量で円周長を2とする。任意の中心の半径 $r$ の球体積の上界を求め、全尺度非崩壊が成立しない理由を示せ。

<!-- solution-start -->
積計量で任意の曲線の長さは平面因子への射影の長さ以上です。従って球は平面半径 $r$ の円板と円周全体の積に含まれます。

$$
V(x,r)\le \pi r^2\cdot2,\qquad
V(x,r)/r^3\le 2\pi/r.
$$

曲率は全域で0なので任意の半径で曲率条件を満たします。しかし任意の $\kappa>0$ に対して $r>2\pi/\kappa$ とすれば体積条件を破ります。円周方向に体積が増えなくなることが崩壊の原因です。
<!-- solution-end -->

<a id="ex-pcp11-b02"></a>
### PCP11-B02 固有値の極限

- Level: B

曲率行列 $A_j=\operatorname{diag}(-j,2j^2,j^2)$ を曲率テンソルノルム $Q_j$ で割った極限を計算せよ。これは行列による尺度の例であり、Ricci フローの実現は仮定しない。

<!-- solution-start -->
[曲率ノルム恒等式の証明](../../RCG/RCG1/index.md#prop-rcg1-curvature-norm) から（$j$ は正整数）

$$
Q_j=2\sqrt{j^2+4j^4+j^4}=2j^2\sqrt{5+j^{-2}}.
$$

よって

$$
A_j/Q_j=\operatorname{diag}
\left(\frac{-1}{2j\sqrt{5+j^{-2}}},
\frac{1}{\sqrt{5+j^{-2}}},
\frac{1}{2\sqrt{5+j^{-2}}}\right).
$$

極限は $\operatorname{diag}(0,1/\sqrt5,1/(2\sqrt5))$ です。負の固有値は元の行列では発散しますが、尺度で割ると0に近づきます。極限は非負かつ非零で、正定値とは限りません。
<!-- solution-end -->

<a id="ex-pcp11-b03"></a>
### PCP11-B03 Harnack と正値伝播

- Level: B

第3節の経路について $R(y,a)=2$、経路上の速度ノルムが一定で3、時間幅が2とする。終点のスカラー曲率の下界を求めよ。またなぜ途中で $\log R$ を取らずに済むか説明せよ。

<!-- solution-start -->
[古代解の微分 Harnack 評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) に $V=\dot\gamma/2$ を代入します。第3節と同じく $f(s)=R(\gamma(s),s)$、$f'=df/ds$ です。速度ノルムは3なので、連鎖律と Ricci の上界 $\operatorname{Ric}(\dot\gamma,\dot\gamma)\le R|\dot\gamma|^2$ により $f'\ge-(9/2)f$ です。従って

$$
\frac{d}{ds}\left(e^{9(s-a)/2}f(s)\right)\ge0.
$$

両端を比較すれば $f(a+2)\ge2e^{-9}>0$ となります。この積分因子は $f=0$ の場合でも定義でき、先に正値性を仮定する循環を避けます。
<!-- solution-end -->

<a id="ex-pcp11-b04"></a>
### PCP11-B04 最大値を遠方から排除する

- Level: B

第3節で $K=3,H=4$ とし、$C=7+8K$ を選ぶ。$LF_{\rm loc}$ の下界の括弧内を計算し、$\varepsilon=1/10$ の場合に正の $w$ が存在できる距離の範囲を求めよ。

<!-- solution-start -->
$C=31$ なので括弧内は

$$
31(1+\ell^2)-6-22\ell^2=25+9\ell^2>0.
$$

$u\le4$、$F\ge1+d_t^2$ より $w>0$ なら $1+d_t^2<40$、従って $d_t<\sqrt{39}$ です。[動く距離球のコンパクト包含](../../RFL/RFL12/index.md#lem-rfl12-compact-balls) で全時刻のこの領域を一つのコンパクト集合に収められます。距離が大きい領域を捨てることで最大値の存在を正当化できます。
<!-- solution-end -->

<a id="ex-pcp11-c01"></a>
### PCP11-C01 拡大極限の条件をつなぐ

- Level: C

PCP10 の極限で曲率ノルムは2以下、基点時刻0で1、各時刻完備であるとする。負曲率の相対消失および全尺度体積下界も得られている。

1. 非負曲率作用素と正スカラー曲率を導く論理を述べよ。
2. 時刻0の基点のスカラー曲率 $Q$ の範囲を求めよ。
3. 基点でスカラー曲率を1に規格化した後、半径2の球で曲率条件が成立する場合の元の半径・曲率条件・拡大球体積下界を求めよ。

<!-- solution-start -->
1. [有限時間閉フローの非平坦古代拡大極限](../PCP10/index.md#thm-pcp10-ancient-limit) の比較写像と第4節の記法を使います。任意の極限点で $q=c>0$ なら元の曲率行列の Frobenius ノルムは $N_j/Q_j\to c/2$（ここで $Q_j$ は PCP10 の拡大尺度）。[高曲率における負曲率の相対消失](../../RFL/RFL10/index.md#cor-rfl10-nonnegative-limit) から $w_j/N_j\to0$ なので $w_j/Q_j\to0$ です。曲率ノルム0の点では作用素も0。従って極限は全点で非負曲率作用素です。非平坦性は基点ノルム1から得られ、完備・有限時間区間の有界性・古代性もあるため [非平坦古代解のスカラー曲率の正値性](#thm-pcp11-positive-scalar) により全点で $R>0$ です。
2. 第1節で示した非負固有値の不等式 $q\le R\le\sqrt3 q$ に基点の $q=1$ を代入します。

$$
1\le Q\le\sqrt3.
$$

3. [κ解の放物スケール不変性](#prop-pcp11-scaling) に $Q=R(p,0)$ を代入します。拡大球の曲率条件は $\widehat q\le1/4$、元の半径は $\ell=2/\sqrt Q$、元の曲率条件は $q=Q\widehat q\le Q/4=\ell^{-2}$ です。[拡大極限の全尺度体積下界](../PCP10/index.md#prop-pcp10-limit-volume) を元の極限計量に適用し、体積を拡大すると

$$
\widehat V\ge Q^{3/2}\kappa_*\ell^3=8\kappa_*.
$$

規格化の尺度が点ごとに変わっても非崩壊定数は同じです。
<!-- solution-end -->

## 7. 次講への接続

有限時間特異点の拡大極限は3次元κ解に属し、球と円柱がその具体例です。次の PCP12 では、規格化した模型の異なる点で曲率を比較し、曲率の空間・時間微分を評価します。

参考：Morgan–Tian, [Ricci Flow and the Poincaré Conjecture](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/) 第2部、Kleiner–Lott, [Notes on Perelman's Papers](https://math.berkeley.edu/~lott/ricciflow/perelman) の古代解・非崩壊の議論。
