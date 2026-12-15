# PCP10 point picking・parabolic rescaling・特異点極限

## 1. 曲率の発散を幾何として観察する

有限時間で曲率が発散するとき、元の計量のままではその付近の形が見えません。曲率が1になるよう長さと時間の単位を変更し、その単位で一様に制御された時空間を取り出します。[RFL13の後方時間区間の点選択](../../RFL/RFL13/index.md#prop-rfl13-point-picking) は時間と曲率を制御し、[RFL14の非崩壊条件付きの特異点拡大極限](../../RFL/RFL14/index.md#cor-rfl14-blowup-limit) は単射半径の下界がある場合に極限を与えました。今回は [PCP6の有限時間閉Ricciフローの局所非崩壊](../PCP6/index.md#thm-pcp6-noncollapse) でその不足条件を満たします。

以下、$M$ は連結な向き付き滑らかな閉3次元多様体、$g(t)$ は [非正規化Ricciフロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) とします。時間区間は $0\le t<T$、有限最大存在時刻は $0<T<\infty$ です。閉多様体はコンパクトで境界がなく、各時刻の計量は [Hopf–Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により完備です。

曲率の大きさを測る記号を

$$
q(x,t)=|\mathrm{Rm}_{g(t)}|(x)
$$

と置きます。これは正規直交基底で曲率テンソルの全成分の二乗和の平方根を取ったもので、[断面曲率](../../GEO/GEO16/index.md#def-geo16-sectional-curvature) の最大値とは区別します。

$B_h(p,r)$ は計量 $h$ の距離で中心 $p$ から距離 $r$ 未満の開球、$\operatorname{Vol}_h$ はその計量による体積です。

## 2. 点選択と尺度の換算

[RFL13の有限時間特異点からの後方拡大列](../../RFL/RFL13/index.md#cor-rfl13-backward-rescaling) の構成を実際に追います。$b_j\uparrow T$ を選び、

$$
H_j=\max_{M\times[0,b_j]}tq(x,t)
$$

の最大点を $(p_j,t_j)$、$Q_j=q(p_j,t_j)$ と置きます。[有限最大存在時刻での曲率下界](../../RFL/RFL13/index.md#cor-rfl13-blowup-rate) により時刻 $b_j$ の最大曲率は発散するので、

$$
H_j\ge b_j\max_{x\in M}q(x,b_j)\longrightarrow\infty.
$$

以下では有限個の添字を除き、$H_j>0$ とします。従って $t_j>0$、$Q_j>0$ です。さらに

$$
H_j=t_jQ_j\le TQ_j
$$

なので $Q_j\to\infty$ です。任意の $0<\eta<T$ について $M\times[0,T-\eta]$ の曲率はコンパクト性により有界です。従って $t_j$ は最終的に $T-\eta$ より大きくなり、$t_j\to T$ が従います。

[後方時間区間の点選択](../../RFL/RFL13/index.md#prop-rfl13-point-picking) の最大性から、$t_j/2\le t\le t_j$ なら

$$
tq(x,t)\le t_jQ_j,\qquad q(x,t)\le 2Q_j.
$$

[放物スケール変換](../../RFL/RFL1/index.md#prop-rfl1-parabolic-scaling) に従い、

$$
g_j(s)=Q_j g(t_j+s/Q_j),\qquad s=Q_j(t-t_j)
$$

とします。$s\in[-L_j,0]$、$L_j=t_jQ_j/2=H_j/2\to\infty$ で、この変換後も Ricci フローです。$j$ を固定し、元の時刻を $t(s)=t_j+s/Q_j$ とします。$\partial_s$ は空間点と座標枠を固定した時間偏微分であり、$dt/ds=1/Q_j$ は時刻変換の常微分です。[放物スケール変換](../../RFL/RFL1/index.md#prop-rfl1-parabolic-scaling) で使う Ricci の共変2テンソルの定数倍不変性と連鎖律から

$$
\partial_s g_j(s)
=Q_j(\partial_t g)(t(s))\frac{dt}{ds}
=-2\mathrm{Ric}(g(t(s)))
=-2\mathrm{Ric}(g_j(s)).
$$

[曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により $q_j(x,s)=Q_j^{-1}q(x,t_j+s/Q_j)$。従って全空間・指定時間で $q_j\le2$、基点では $q_j(p_j,0)=1$ です。

[計量の定数倍と球体積比](../../RCG/RCG4/index.md#prop-rcg4-volume-scaling) に長さの倍率 $\sqrt{Q_j}$ を代入すると、長さは $\sqrt{Q_j}$ 倍、3次元体積は $Q_j^{3/2}$ 倍になります。元の計量の半径 $\rho/\sqrt{Q_j}$ の球は新しい計量の半径 $\rho$ の球と同じ点集合です。時間幅は $Q_j$ 倍。例えば $Q_j=100$、$t_j=4$ なら長さ $1/10$ が1、元の時間幅2が200となり、曲率200は2になります。

## 3. 非崩壊から単射半径へ

曲率が2以下でも短い周期を持つ平坦トーラスのような崩壊は排除できません。基点 $p$ の [単射半径](../../RCG/RCG5/index.md#def-rcg5-injectivity-radius) $i_h(p)$ は指数写像が接空間の開球上で像への微分同相となる半径の上限です。これを一様に正にするため、まず一定半径の体積を抑えます。

<a id="prop-pcp10-injectivity"></a>

<!-- formal-statement-start -->
> **命題（非崩壊から拡大列の単射半径下界）**
>
> 連結な向き付き閉3次元多様体の滑らかなRicciフローを有限時間区間 $[0,T)$ で考える。点 $p_j$、時刻 $t_j$、正数 $Q_j\to\infty$ に対し $h_j=Q_jg(t_j)$ とする。全空間で $|\mathrm{Rm}(h_j)|\le2$ と仮定する。
> このとき十分大きな $j$ に共通な $v_*>0$ と $i_*>0$ があり、

$$
\operatorname{Vol}_{h_j} B_{h_j}(p_j,1)\ge v_*,
\qquad i_{h_j}(p_j)\ge i_*.
$$

<!-- formal-statement-end -->

体積の下界は元のフローの固定された初期計量に依存しますが、添字には依存しません。これが異なる初期計量の平坦トーラス列との違いです。

<!-- proof-start -->
### 証明

$\rho=1/\sqrt2$、$r_j=\rho/\sqrt{Q_j}$ と置きます。十分大きな $j$ では $r_j\le1$ です。曲率の尺度変換から元の球上で

$$
q(x,t_j)\le2Q_j=r_j^{-2}.
$$

[空間曲率上界と放物近傍からの非崩壊](../PCP6/index.md#cor-pcp6-parabolic) に $r_0=1$、$r=r_j$、$t=t_j$ を代入します。終端球版を使うので過去の長さ $r_j^2$ はここでは要求しません。得られる $\kappa>0$ は $g(0),T,1$ にだけ依存し、

$$
\operatorname{Vol}_{g(t_j)} B_{g(t_j)}(p_j,r_j)
\ge\kappa r_j^3.
$$

[計量の定数倍と球体積比](../../RCG/RCG4/index.md#prop-rcg4-volume-scaling) により

$$
\operatorname{Vol}_{h_j}B_{h_j}(p_j,\rho)
\ge Q_j^{3/2}\kappa r_j^3
=\kappa\rho^3.
$$

$\rho<1$ なので単位球の体積も $v_*=\kappa/(2\sqrt2)$ 以上です。任意の断面曲率は曲率テンソルの正規直交成分の一つなので、その絶対値は2以下です。各 $h_j$ は閉多様体上の完備計量です。

[体積下界から一様な単射半径下界](../../RCG/RCG5/index.md#cor-rcg5-uniform-injectivity) に $K_0=2$、$n=3$ と上の $v_*$ を代入します。$a=\min(1,\pi/(16\sqrt2))$、$v_{-2}(u)$ を断面曲率 $-2$ の3次元模型球の半径 $u$ の体積と置くと、

$$
w=v_*\frac{v_{-2}(a)}{v_{-2}(1)},\qquad
i_*=\frac a2\frac{w}{w+v_{-2}(2a)}>0.
$$

$a>0$ と模型球体積の正値性によりこの定数は正で、添字には依存しません。
<!-- proof-end -->

## 4. 特異点を拡大した極限

基点付き滑らかな時空間収束とは、[RFL14の定義](../../RFL/RFL14/index.md#def-rfl14-spacetime-convergence) のように、極限多様体の増大する開集合から元の多様体への基点を保つ比較埋込みを取り、引き戻した計量が各コンパクト時空間領域で全階微分とともに収束することです。比較写像は時間に依存しません。過去へ無限に続く解を古代解（ancient solution）といいます。 [曲率作用素の行列表現](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix) では、曲率を有限次元の2次外積空間上の線形写像として扱います。3次元では正規直交枠 $e_1,e_2,e_3$ から次の外積基底を作ります。

$$
E_1=e_2\wedge e_3,\quad E_2=e_3\wedge e_1,\quad E_3=e_1\wedge e_2.
$$

曲率作用素を $\mathcal A$、この基底での行列を $A$ とすると、行列要素は

$$
A_{ab}=\langle E_a,\mathcal A E_b\rangle
$$

です。曲率テンソルの対交換対称性から $A^{\mathsf T}=A$（$\mathsf T$ は転置）となります。

非負性とは任意の $\omega=\sum_{a=1}^3 v_aE_a$ について $\langle\omega,\mathcal A\omega\rangle\ge0$ となることです。基底の正規直交性から

$$
\langle\omega,\mathcal A\omega\rangle
=\sum_{a,b=1}^3 v_a A_{ab}v_b=v^{\mathsf T}Av.
$$

[実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral) により、固有値 $\lambda_1,\lambda_2,\lambda_3$ を持つ正規直交固有基底に移れば、この値は $\sum_{a=1}^3\lambda_a z_a^2$ です。従って全固有値が非負であることと曲率作用素の非負性は同値です。逆向きは負の固有値に対応する単位固有ベクトルを代入すれば確認できます。例えば $A=\operatorname{diag}(0,1,1)$（指定した成分を対角に並べ、他を0とする行列）では $v^{\mathsf T}Av=v_2^2+v_3^2\ge0$ ですが、$E_1$ 方向では0なので正定値とは異なります。

<a id="thm-pcp10-ancient-limit"></a>

<!-- formal-statement-start -->
> **定理（有限時間閉フローの非平坦古代拡大極限）**
>
> 連結な向き付き滑らかな閉3次元多様体上の滑らかな非正規化Ricciフローが有限最大存在時刻 $T>0$ を持つとする。点 $p_j$、時刻 $t_j\to T$、曲率尺度 $Q_j\to\infty$ を選べて、フロー

$$
g_j(s)=Q_jg(t_j+s/Q_j)
$$

> の部分列は $(-\infty,0]$ 上で各時刻完備な非平坦Ricciフロー $(M_\infty,g_\infty(s),p_\infty)$ に基点付き滑らかな時空間収束をする。全時空間で曲率ノルムは2以下で、基点の時刻0で1である。また極限の曲率作用素は非負である。
<!-- formal-statement-end -->

鍵は、選択・体積・単射半径・コンパクト性という別々の条件が順に成立することです。最後に3次元の曲率の符号を調べます。

<!-- proof-start -->
### 証明

第2節で選んだ列は $[-L_j,0]$、$L_j\to\infty$ で全空間の曲率ノルムが2以下です。[非崩壊から拡大列の単射半径下界](#prop-pcp10-injectivity) により時刻0の基点単射半径が $i_*>0$ 以上になります。[単射半径の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-injectivity-scaling) により、これは元の単射半径に $\sqrt{Q_j}$ を掛けた量の下界です。

任意の固定した $A>0$ に対し $[-A,0]\subset[-L_j,0]$ が十分大きな $j$ で成立します。各時刻の完備性、全空間の曲率上界、基点単射半径、増大する時間区間を確認したので、[非崩壊条件付きの特異点拡大極限](../../RFL/RFL14/index.md#cor-rfl14-blowup-limit) を適用できます。これは Shi 評価と [Hamilton のコンパクト性定理](../../RFL/RFL14/index.md#thm-rfl14-hamilton-compactness) を用いる結果です。極限は完備で、曲率の収束により

$$
|\mathrm{Rm}(g_\infty)|\le2,\qquad
|\mathrm{Rm}(g_\infty(0))|(p_\infty)=1.
$$

従って非平坦です。

次に任意の極限時空間点 $(x,s)$ を固定します。時間に依存しない比較写像を $\Phi_j$ と書きます。元の点は $\Phi_j(x)$、時刻は $u_j=t_j+s/Q_j$ です。$u_j\in[0,T)$ が十分大きな $j$ で成立します。極限の曲率ノルムが0なら曲率作用素も0です。そうでなければ曲率の収束により

$$
Q_j^{-1}q(\Phi_j(x),u_j)\longrightarrow c>0.
$$

従って元の曲率ノルムは発散します。元の計量に関する断面曲率尺度の曲率行列を $A_j$、その Frobenius ノルム（行列成分の二乗和の平方根）を $N_j=\|A_j\|_F$ とします。曲率テンソルの二つの添字対はそれぞれ反対称なので、各独立成分は全成分和に4回現れます。[3次元の曲率ノルム恒等式](../../RCG/RCG1/index.md#prop-rcg1-curvature-norm) により $q=2N_j$、$N_j/Q_j\to c/2$ です。

初期計量は閉多様体上で滑らかなので初期の最小断面曲率には有限の下界 $-K$（$K>0$）があります。[高曲率における負曲率の相対消失](../../RFL/RFL10/index.md#cor-rfl10-nonnegative-limit) をこの時空間点列に適用します。最小固有値を $\lambda_{\min}(A_j)$、その負の部分を $w_j=\max(0,-\lambda_{\min}(A_j))$ と置くと $w_j/N_j\to0$。[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) では、拡大計量に関する正規直交枠は元の枠を $Q_j^{-1/2}$ 倍したものです。この枠に関する曲率行列は $Q_j^{-1}A_j$ となり、拡大後の最小固有値の負の部分は

$$
\frac{w_j}{Q_j}
=\frac{w_j}{N_j}\frac{N_j}{Q_j}\longrightarrow0.
$$

比較写像で引き戻した計量に正規直交枠を選ぶには、固定座標枠をその計量で順に直交化すればよく、正定値計量の滑らかな収束により枠も収束します。従って任意の固定した単位成分ベクトル $v$ について、曲率行列の収束と固有値による下界から

$$
v^{\mathsf T}A_\infty v
=\lim_{j\to\infty}v^{\mathsf T}(Q_j^{-1}A_j)v
\ge-\lim_{j\to\infty}w_j/Q_j=0
$$

となります。ここで $A_\infty$ は極限計量の正規直交枠での曲率行列です。任意の単位方向で非負となり、曲率作用素は非負です。
<!-- proof-end -->

[有限時間特異点の Type I と Type II](../../RFL/RFL13/index.md#def-rfl13-singularity-type) の区別は、残り時間と最大曲率ノルムの積が有界か否かでした。Type II の場合には [Type II の両側時間区間の点選択](../../RFL/RFL13/index.md#thm-rfl13-type-ii-picking) を使って $[-L_j,L_j]$ を得られます。第3節の単射半径の論証は時刻0だけを使うので変わりません。上と同じコンパクト性の入力が今度は任意の $[-A,A]$ で成立し、全実時間の解（永遠解）が得られます。一方 Type I では $Q_j(T-t_j)$ が有界であるため、同じ尺度のまま未来に無限の時間区間を確保することはできません。

## 5. 非崩壊を任意の固定尺度へ移す

第3節の体積下界は基点の固定半径に使いました。次講では極限の任意の点、時刻、尺度における体積下界が必要です。元のフローでの半径は $Q_j^{-1/2}$ 倍になるので、極限側でどれほど大きな固定半径でも元のフローの半径上限1に最終的に入ります。

<a id="prop-pcp10-limit-volume"></a>

<!-- formal-statement-start -->
> **命題（拡大極限の全尺度体積下界）**
>
> [有限時間閉フローの非平坦古代拡大極限](#thm-pcp10-ancient-limit) の極限について、元の初期計量と $T$ に依存する共通定数 $\kappa_*>0$ がある。
> 任意の極限時刻 $s$、点 $x$、有限半径 $r>0$ に対して球上で $|\mathrm{Rm}(g_\infty(s))|\le r^{-2}$ なら

$$
\operatorname{Vol}_{g_\infty(s)}B_{g_\infty(s)}(x,r)
\ge\kappa_* r^3.
$$

<!-- formal-statement-end -->

証明の核心は、計量が収束するコンパクト集合に元の球を収めてから体積を比較することです。球の境界そのものの滑らかさは仮定しません。

<!-- proof-start -->
### 証明

時刻 $s$ を固定し、極限計量と比較写像による引き戻しをそれぞれ

$$
h=g_\infty(s),\qquad h_j=\Phi_j^*g_j(s)
$$

と置きます。$\Phi_j^*$ は [計量の引き戻し](../../GEO/GEO12/index.md#def-geo12-isometry) を表し、極限側の接ベクトルを $d\Phi_j$ で移した先で $g_j(s)$ を評価する操作です。

任意の $0<\epsilon<1/2$ に対して、半径の異なる二つの球を用意します。

$$
r'=(1-\epsilon)r,\qquad R=(1-\epsilon/2)r.
$$

[Hopf–Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により閉球 $\overline B_h(x,R)$ はコンパクトで、十分大きな $j$ で比較写像の定義域に含まれます。この閉球上で $h_j\to h$ が滑らかに成立するため、任意の十分小さい $\delta>0$ に対して

$$
(1-\delta)^2 h\le h_j\le(1+\delta)^2 h
$$

が成り立ちます。これは任意の接ベクトルに対する二次形式の不等式なので、平方根を取り曲線に沿って積分すれば長さが $1-\delta$ 倍以上、$1+\delta$ 倍以下になることを意味します。[引き戻し計量の収束と幾何量](../../RCG/RCG7/index.md#prop-rcg7-local-geometric-convergence) により曲率ノルムも一様収束します。特に $|\mathrm{Rm}(h_j)|\le2r^{-2}$ です。$\delta$ は $(1-\delta)R>r'$ となるよう選びます。

元の拡大多様体で $y_j=\Phi_j(x)$ と置きます。$y_j$ から像 $\Phi_j(B_h(x,R))$ の外へ出る曲線は、その最初の退出点まで引き戻すと $h$ の長さが少なくとも $R$ です。上の計量比較で拡大計量の長さは少なくとも $(1-\delta)R>r'$ となります。従って

$$
B_{g_j(s)}(y_j,r')\subset \Phi_j(B_h(x,R)).
$$

この球に元の時刻 $u_j=t_j+s/Q_j$、元の半径 $\ell_j=r'/\sqrt{Q_j}$ を対応させます。十分大きな $j$ で $\ell_j\le1$。[スカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) に従い、$S_g$ を計量 $g$ のスカラー曲率（半径 $R$ とは別の量）と書きます。3次元の正規直交基底では $S_g=2(K_{12}+K_{23}+K_{31})$ であり、各断面曲率の絶対値はテンソルノルム以下なので $|S_g|\le6|\mathrm{Rm}|$ です。元の球では

$$
S_{g(u_j)}\le12 Q_j/r^2\le12/\ell_j^2.
$$

[有限時間閉Ricciフローの局所非崩壊](../PCP6/index.md#thm-pcp6-noncollapse) に $r_0=1$、$K=12$ を入れれば、$s,x,r,\epsilon,j$ に依存しない $\kappa_*>0$ を得ます。体積を拡大計量へ換算すると

$$
\operatorname{Vol}_{g_j(s)}B_{g_j(s)}(y_j,r')
\ge Q_j^{3/2}\kappa_*\ell_j^3
=\kappa_* (r')^3.
$$

球の包含と引き戻しによる体積の変数変換から $\operatorname{Vol}_{h_j}B_h(x,R)\ge\kappa_*(r')^3$ です。[Riemann 体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) によれば、局所座標での体積要素は計量行列の行列式の平方根を密度とします。上の二次形式比較を $h$ の正規直交枠で読むと $h_j$ の行列の各固有値は $(1-\delta)^2$ 以上、$(1+\delta)^2$ 以下です。従って3次元の体積要素の比は

$$
(1-\delta)^3\le \frac{dV_{h_j}}{dV_h}\le(1+\delta)^3.
$$

$h_j\to h$ により任意の小さい $\delta>0$ についてこの評価が最終的に成り立ち、固定球の体積は有限なので積分して $\operatorname{Vol}_{h_j}B_h(x,R)\to\operatorname{Vol}_hB_h(x,R)$ を得ます。従って

$$
\operatorname{Vol}_hB_h(x,r)
\ge\operatorname{Vol}_hB_h(x,R)
\ge\kappa_* (1-\epsilon)^3r^3.
$$

最後に $\epsilon\downarrow0$ として結論を得ます。この順序では $r$ を固定してから $j$ を大きくしています。全尺度で同じ定数が使えるのは、元の非崩壊定理の定数が半径に依存しないためです。
<!-- proof-end -->

## 6. 球と円柱で極限を計算する

単位丸球面 $S^m$ の計量を $\sigma_m$ とします。[Einstein 計量からの定数倍解](../../RFL/RFL1/index.md#prop-rfl1-einstein-flow) により $S^3$ の縮小解は

$$
g(t)=4(T-t)\sigma_3
$$

です。[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により断面曲率は $k=1/(4(T-t))$ です。[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) では、3つの座標平面それぞれについて絶対値 $k$ の成分が4個あり、他は0です。従って曲率テンソルのノルムは

$$
\sqrt{3\cdot4k^2}=\frac{\sqrt{12}}{4(T-t)}
$$

です。$\tau_j\uparrow T$ とし、曲率尺度を $Q_j=\sqrt{12}/(4(T-\tau_j))$ と選ぶと

$$
g_j(s)=(\sqrt{12}-4s)\sigma_3.
$$

各 $j$ で同じ式となり、$s\le0$ の曲率ノルムは $\sqrt{12}/(\sqrt{12}-4s)\le1$ です。

次に $S^2\times S^1$ を考え、円周の角度座標を $\theta$（周期 $2\pi$）とします。[積計量のRicciフロー](../../RFL/RFL1/index.md#prop-rfl1-product-flow) の機構により

$$
g(t)=2(T-t)\sigma_2+d\theta^2
$$

は解です。球面因子のみの非零曲率成分が4個なので曲率ノルムは $2/[2(T-t)]=1/(T-t)$。$Q_j=1/(T-\tau_j)$ と置くと

$$
g_j(s)=(2-2s)\sigma_2+Q_jd\theta^2.
$$

円周の長さは $2\pi\sqrt{Q_j}\to\infty$ です。比較写像を

$$
\Phi_j:S^2\times(-\pi\sqrt{Q_j},\pi\sqrt{Q_j})\longrightarrow S^2\times S^1,
\qquad (z,y)\longmapsto(z,y/\sqrt{Q_j})
$$

とします。円周座標 $\theta=y/\sqrt{Q_j}$ は $2\pi$ を法として読みます。指定区間内で $\theta$ は $(-\pi,\pi)$ に入り、逆写像は $y=\sqrt{Q_j}\theta$ なので像への微分同相です。

球面座標は固定し、円周座標だけを空間微分すると

$$
d\theta=Q_j^{-1/2}dy
$$

です。$d\theta^2$ と $dy^2$ はそれぞれ $d\theta\otimes d\theta$ と $dy\otimes dy$ を表します。よって時間に依存しない写像の引き戻しは

$$
\Phi_j^*g_j(s)=(2-2s)\sigma_2+dy^2.
$$

比較領域は $Q_j\to\infty$ により任意のコンパクト集合を最終的に含み、基点 $(z_0,0)$ は保存されます。式は各固定コンパクト時空間領域で最終的に一致するので、全混合偏微分も一致します。$s\le0$ で球面の係数は正、球面と実直線は完備であり積計量も完備です。従って [基点付き滑らかな時空間収束](../../RFL/RFL14/index.md#def-rfl14-spacetime-convergence) の条件を満たし、極限は縮小円柱 $S^2\times\mathbb R$ です。球面方向の断面曲率は $1/(2-2s)$、混合方向は0、時刻0の曲率ノルムは1です。球と円柱はどちらも古代解ですが、極限の位相やコンパクト性は異なります。

## 7. 演習

<a id="ex-pcp10-a01"></a>
### PCP10-A01 点選択の時間

- Level: A

第2節の最大点が $t_j=3$、$Q_j=40$ のとき、元の後方区間と拡大区間、拡大曲率上界を求めよ。

<!-- solution-start -->
最大性から $tq(x,t)\le120$。$t\ge3/2$ なら $q\le120/(3/2)=80$。元の区間は $[3/2,3]$、拡大時刻は $s=40(t-3)$ なので $[-60,0]$。[放物スケール変換](../../RFL/RFL1/index.md#prop-rfl1-parabolic-scaling) により拡大曲率は $q/40\le2$、基点で1です。
<!-- solution-end -->

<a id="ex-pcp10-a02"></a>
### PCP10-A02 球体積の尺度

- Level: A

3次元で計量を16倍する。拡大後半径2の球に対応する元の半径を求めよ。元の球体積が $1/10$ なら拡大後はいくらか。

<!-- solution-start -->
[計量の定数倍と球体積比](../../RCG/RCG4/index.md#prop-rcg4-volume-scaling) により曲線長は $\sqrt{16}=4$ 倍なので元の半径は $2/4=1/2$。体積要素は $16^{3/2}=64$ 倍なので球体積は $64/10=32/5$ です。
<!-- solution-end -->

<a id="ex-pcp10-a03"></a>
### PCP10-A03 非崩壊の半径選択

- Level: A

第1節の固定した閉フローについて、ある時刻の拡大曲率の上界が8、尺度が $Q=50$ とする。PCP6の終端球版の曲率条件を満たす拡大半径と元の半径を一つ選び、拡大球体積の下界を $\kappa$ で表せ。

<!-- solution-start -->
拡大半径を $\rho=1/\sqrt8$ とすれば $8=\rho^{-2}$。元の半径は $r=\rho/\sqrt{50}=1/20$ で、元の曲率上界は $8\cdot50=400=r^{-2}$ です。[空間曲率上界と放物近傍からの非崩壊](../PCP6/index.md#cor-pcp6-parabolic) で $r_0=1$ とすれば元の体積は $\kappa/8000$ 以上。拡大後は

$$
50^{3/2}\kappa/8000
=\kappa\rho^3=\frac{\kappa}{16\sqrt2}.
$$

<!-- solution-end -->

<a id="ex-pcp10-a04"></a>
### PCP10-A04 時間領域

- Level: A

$T=2$、$t_j=2-1/j$、$Q_j=j$ とする（$j\ge2$）。拡大フローの時間領域を求め、古代方向と永遠方向の違いを述べよ。

<!-- solution-start -->
$0\le t<2$ に $t=t_j+s/j$ を代入すると $-jt_j\le s<j(2-t_j)$。従って $-2j+1\le s<1$。任意の固定した後方時間区間は最終的に含まれるが $s=2$ は一度も含まれません。時間領域だけでは永遠解を抽出できず、古代解についても曲率と単射半径の制御が別途必要です。
<!-- solution-end -->

<a id="ex-pcp10-b01"></a>
### PCP10-B01 曲率行列と負曲率

- Level: B

3次元の断面曲率尺度の曲率行列が $\operatorname{diag}(-j,j^2,2j^2)$ であるとする。テンソルノルム $Q_j$ で正規化した行列の極限を求めよ。

<!-- solution-start -->
[3次元の曲率ノルム恒等式](../../RCG/RCG1/index.md#prop-rcg1-curvature-norm) から

$$
Q_j=2\sqrt{j^2+5j^4}
=2j^2\sqrt{5+j^{-2}}.
$$

従って正規化行列の対角成分は

$$
\frac{-1}{2j\sqrt{5+j^{-2}}},
\quad\frac{1}{2\sqrt{5+j^{-2}}},
\quad\frac{1}{\sqrt{5+j^{-2}}}.
$$

極限は $\operatorname{diag}(0,1/(2\sqrt5),1/\sqrt5)$。負の固有値は元の行列では発散するが、全体の曲率尺度で割ると消えます。この計算は行列の例であり、特定のフローがこの列を実現するという主張ではありません。
<!-- solution-end -->

<a id="ex-pcp10-b02"></a>
### PCP10-B02 局所曲率と単射半径

- Level: B

3次元の連結完備で境界のない平坦多様体の列で各基点の単位球体積が $v_*>0$ 以上とする。第3節で用いた体積から単射半径を得る定理により具体的な下界を求めよ。

<!-- solution-start -->
[体積下界から一様な単射半径下界](../../RCG/RCG5/index.md#cor-rcg5-uniform-injectivity) に $K_0=0$ を代入するので $a=1$、模型球体積は $v_0(u)=4\pi u^3/3$。$w=v_*v_0(1)/v_0(1)=v_*$、$v_0(2)=32\pi/3$ です。よって

$$
i(p)\ge\frac12\frac{v_*}{v_*+32\pi/3}>0.
$$

曲率0だけでなく共通体積下界が必要です。例えば周期 $\varepsilon,1,1$ の平坦トーラスは全体積 $\varepsilon$ なので $\varepsilon\downarrow0$ で仮定を失います。
<!-- solution-end -->

<a id="ex-pcp10-b03"></a>
### PCP10-B03 円柱の極限の時間と曲率

- Level: B

第6節の円柱モデルで $s=-2$ の球面因子の係数、曲率ノルム、混合断面曲率を計算せよ。また $s=1$ まで滑らかに延長できるか。

<!-- solution-start -->
係数は $2-2(-2)=6$、球面方向の断面曲率は $1/6$。非零成分は4個なのでノルムは $\sqrt{4(1/6)^2}=1/3$。[積計量のRicciフロー](../../RFL/RFL1/index.md#prop-rfl1-product-flow) で用いた積接続の分解により混合曲率は0。$s\uparrow1$ では係数が0へ向かい、曲率ノルム $2/(2-2s)=1/(1-s)$ が発散するのでこの解は $s=1$ へ滑らかな正定値計量として延長できません。
<!-- solution-end -->

<a id="ex-pcp10-b04"></a>
### PCP10-B04 球包含の余裕

- Level: B

極限球の半径を $r=10$、$\epsilon=1/5$ とする。第5節の $r',R$ を求め、$\delta=1/20$ で退出曲線の長さ下界が $r'$ より大きいことを確認せよ。

<!-- solution-start -->
$r'=8$、$R=9$。計量比較 $h_j\ge(1-\delta)^2h$ から長さ比較の係数は $1-\delta=19/20$。半径9の境界へ達する曲線の拡大計量での長さは $9\cdot19/20=171/20=8.55>8$。従って拡大半径8の球は比較写像の半径9の像の内部に収まります。曲率条件と体積下界はこの内部で適用できます。
<!-- solution-end -->

<a id="ex-pcp10-c01"></a>
### PCP10-C01 点選択から全尺度へ

- Level: C

第4節のフローに対し、$Q_j\to\infty$、$L_j\to\infty$、$q_j\le2$ の後方拡大列が得られているとする。時刻0の基点では $q_j(p_j,0)=1$ とする。

1. 曲率上界を満たす固定半径の体積から基点の単射半径下界を導け。
2. 古代極限が非平坦であることを示せ。
3. 極限時刻の半径 $r>0$ の球で曲率ノルムが $r^{-2}$ 以下なら全尺度の体積下界を得られる理由を述べよ。

<!-- solution-start -->
(1) 元の半径を $\ell_j=(2Q_j)^{-1/2}$ とする。$q(x,t_j)\le2Q_j=\ell_j^{-2}$ であり、$\ell_j\le1$ が最終的に成立する。 [空間曲率上界と放物近傍からの非崩壊](../PCP6/index.md#cor-pcp6-parabolic) の共通定数 $\kappa$ により元の体積は $\kappa\ell_j^3$ 以上。拡大半径は $1/\sqrt2$、拡大体積は

$$
Q_j^{3/2}\kappa\ell_j^3=\kappa/(2\sqrt2).
$$

単位球もこの体積以上で、断面曲率絶対値は2以下、完備であるから [体積下界から一様な単射半径下界](../../RCG/RCG5/index.md#cor-rcg5-uniform-injectivity) が適用できる。

(2) 任意の有限な $A>0$ に対し $L_j>A$ が最終的に成立し $[-A,0]$ で全空間曲率は2以下。基点単射半径の下界も得たので [非崩壊条件付きの特異点拡大極限](../../RFL/RFL14/index.md#cor-rfl14-blowup-limit) により $(-\infty,0]$ 上の完備極限が得られる。比較写像は基点を保存し、曲率ノルムは滑らかな収束から収束するので時刻0の基点で曲率ノルム1。従って非平坦である。

(3) $\epsilon\in(0,1/2)$ を固定します。第5節の [拡大極限の全尺度体積下界](#prop-pcp10-limit-volume) の退出曲線の長さ比較を使い、拡大球の半径と比較像の元となる極限球の半径をそれぞれ

$$
r'=(1-\epsilon)r,\qquad R=(1-\epsilon/2)r
$$

とします。コンパクトな閉球上の曲率収束から拡大球の曲率ノルムは $2r^{-2}$ 以下です。

元の時刻を $u_j=t_j+s/Q_j$、元の半径を $\ell=r'/\sqrt{Q_j}$ とします。十分大きな添字で $\ell\le1$ となります。第5節と同じスカラー曲率の縮約評価 $|S_g|\le6|\mathrm{Rm}|$ により元のスカラー曲率は

$$
S_{g(u_j)}\le12Q_j/r^2\le12/\ell^2.
$$

従って [有限時間閉Ricciフローの局所非崩壊](../PCP6/index.md#thm-pcp6-noncollapse) に $K=12$、$r_0=1$ を代入すると、共通定数 $\kappa_*$ で拡大球の体積は

$$
Q_j^{3/2}\kappa_*\ell^3
=\kappa_*(1-\epsilon)^3r^3
$$

以上となります。比較像内に拡大半径 $r'$ の球が収まるので、引き戻し計量 $h_j=\Phi_j^*g_j(s)$ に対して

$$
\operatorname{Vol}_{h_j} B_{g_\infty(s)}(x,R)
\ge \kappa_*(1-\epsilon)^3r^3
$$

です。第5節の体積要素の比較から $j\to\infty$ で左辺は極限計量による半径 $R$ の球の体積に収束します。$R<r$ なので半径 $r$ の球も同じ下界を持ちます。その後 $\epsilon\downarrow0$ とすれば

$$
\operatorname{Vol}_{g_\infty(s)}B_{g_\infty(s)}(x,r)\ge \kappa_*r^3
$$

を得ます。同じ定数は元の初期計量と最大存在時刻にだけ依存するので任意の固定半径に使えます。
<!-- solution-end -->

## 8. 次講への接続

高曲率の点を選んだだけでは極限は存在しません。今回は曲率上界と非崩壊を別々に確保し、古代極限の完備性、非平坦性、非負曲率、全尺度体積下界を得ました。次講 PCP11 で3次元の $\kappa$ 解の定義を導入し、スカラー曲率の正値性を含む残りの条件を調べます。極限の分類や標準近傍定理はまだ使っていません。

参考：Morgan–Tian, [Ricci Flow and the Poincaré Conjecture](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/) 第1–2部、Kleiner–Lott, [Notes on Perelman's Papers](https://math.berkeley.edu/~lott/ricciflow/perelman)。本講の主要論証は上記の既習結果を接続したものです。
