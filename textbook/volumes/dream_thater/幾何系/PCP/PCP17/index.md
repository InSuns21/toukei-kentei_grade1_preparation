# PCP17 標準解・capモデルの構成と存続

## 1. 切り口を閉じる計量を作りたい

[強い ε-neck](../PCP14/index.md#def-pcp14-strong-neck) は、時間方向も含めて縮小円柱に近い領域でした。首を切ったあとには球面状の境界が残ります。境界を閉じるには、端で円柱に一致し、反対側で滑らかに一点へ縮む計量が必要です。さらに、貼った直後の形だけでなく、その後どの時間までモデルが使えるかを調べます。

以下では[非規格化Ricciフロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow)を用い、単位2球面の計量を $\sigma$、スカラー曲率を $R$ とします。$s$ は原点からの半径方向の長さ座標であり、プライムはこの一変数についての常微分（$f'=df/ds,\ f''=d^2f/ds^2$）です。$\partial_s$ は球面座標を固定して $s$ 方向に微分する座標ベクトル場です。

## 2. 回転対称な計量と曲率

半径座標 $s>0$ と球面座標を使って、球面の半径を正の滑らかな関数 $f(s)$ で変えます。このように球面方向だけを位置に応じて拡大する計量をwarped product計量と呼びます。

<a id="def-pcp17-warped-cap"></a>

<!-- formal-statement-start -->
> **定義（回転対称cap計量）**
>
> $\mathbb R^3\setminus\{0\}$ 上の計量

$$
g=ds^2+f(s)^2\sigma
$$

> が原点へ滑らかに延長され、ある $S>0,\ a>0$ に対し $f(s)=a$ ($s\ge S$) であるとき、これを回転対称cap計量と呼びます。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp17-warped-cap -->
**定義の確認**：滑らかな関数 $\eta(u)=e^{-1/u}$ ($u>0$)、$\eta(u)=0$ ($u\le0$) を使って

$$
\chi(u)=\frac{\eta(1-u)}{\eta(u)+\eta(1-u)}
$$

と置きます。分母は正で、$\chi$ は $u\le0$ で1、$u\ge1$ で0、途中で正です。$f(s)=\int_0^s\chi(v-1)dv$ とすれば $s\le1$ で $f=s$ なので原点近くはEuclid計量です。$s\ge2$ では $f'=0$ なので半径 $a=f(2)>0$ の円柱となります。$s>0$ では $f>0$ なので途中でも退化しません。次節では、さらに曲率の条件を満たすよう先端の形を調整します。
<!-- definition-example-end -->

曲率を計算するには、半径方向と球面方向を分けると便利です。球面上のベクトル場 $U,V,W$ を $s$ に依存しないよう持ち上げ、$S_0=\partial_s$ とします。

ここでは [RCG1 の曲率行列](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix) と同じ規約で、第二外積空間 $\Lambda^2 T_pM$ 上の曲率作用素を実対称行列で表します。正規直交な $e_i,e_j$ に対応する外積基底の対角成分は断面曲率 $K(e_i,e_j)$ です。この行列の半正定値性が非負曲率作用素の条件です。以下の証明では非対角成分も確認して、固有値による判定を正当化します。

<a id="thm-pcp17-warped-curvature"></a>

<!-- formal-statement-start -->
> **定理（回転対称計量の断面曲率）**
>
> $g=ds^2+f^2\sigma$、$f>0$ とすると、半径方向を含む平面と球面に接する平面の断面曲率はそれぞれ

$$
K_{\mathrm{rad}}=-\frac{f''}{f},\qquad
K_{\mathrm{tan}}=\frac{1-(f')^2}{f^2}.
$$

> 3次元では曲率作用素の固有値は $K_{\mathrm{rad}},K_{\mathrm{rad}},K_{\mathrm{tan}}$ であり、

$$
R=-4\frac{f''}{f}+2\frac{1-(f')^2}{f^2}.
$$
<!-- formal-statement-end -->

球面方向の曲率は単位球面の曲率から、半径が変化する効果を引いたものです。半径方向の曲率は半径関数の凹凸によって決まります。この2種類を分ければ、非負曲率を作るために制御するべき導関数が分かります。

<!-- proof-start -->
### 証明

接続は [Koszul公式](../../GEO/GEO13/index.md#thm-geo13-koszul) に $g(U,V)=f^2\sigma(U,V)$、$[S_0,U]=0$ を入れて求めます。例えば

$$
2g(\nabla_U V,S_0)=-S_0g(U,V)=-2ff'\sigma(U,V)
$$

です。球面方向への射影では $f^2$ が球面座標について一定なので、球面の接続が残ります。また

$$
2g(\nabla_U S_0,V)=S_0g(U,V)=2ff'\sigma(U,V).
$$

したがって

$$
\begin{gathered}
\nabla_{S_0}S_0=0,\quad
\nabla_U S_0=\nabla_{S_0}U=(f'/f)U,\\
\nabla_U V=\nabla^\sigma_U V-ff'\sigma(U,V)S_0 .
\end{gathered}
$$

曲率テンソルの符号を $\mathcal R(X,Y)Z=\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z$ とします。半径方向について

$$
\mathcal R(U,S_0)S_0
=-\nabla_{S_0}((f'/f)U)
=-\left(\frac{f''f-(f')^2}{f^2}+\frac{(f')^2}{f^2}\right)U
=-\frac{f''}{f}U .
$$

球面方向については $\nabla_U\nabla_V W$ の球面成分が

$$
\nabla^\sigma_U\nabla^\sigma_VW-(f')^2\sigma(V,W)U
$$

となります。$U,V$ を交換して引き、$\nabla_{[U,V]}W$ の球面成分を引くと

$$
\begin{aligned}
(\mathcal R(U,V)W)_{\mathrm{tan}}
&=\mathcal R^\sigma(U,V)W\\
&\quad -(f')^2(\sigma(V,W)U-\sigma(U,W)V).
\end{aligned}
$$

単位球面の曲率は1なので、第1項は括弧内の式です。半径成分についても、$\nabla_U\nabla_VW$ の係数は

$$
-ff'\{\sigma(U,\nabla_V^\sigma W)+U(\sigma(V,W))\}
$$

です。$U,V$ を交換して引き、$\nabla_{[U,V]}W$ の半径成分を引くと、括弧内の差は

$$
\begin{aligned}
&\sigma(U,\nabla_V^\sigma W)+U(\sigma(V,W))\\
&\quad-\sigma(V,\nabla_U^\sigma W)-V(\sigma(U,W))\\
&\quad-\sigma([U,V],W)\\
&=\sigma(\nabla_U^\sigma V-\nabla_V^\sigma U-[U,V],W)=0 .
\end{aligned}
$$

最後は[計量との両立性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility)で球面内積の微分を展開し、[捩れが零であること](../../GEO/GEO13/index.md#def-geo13-torsion)を使いました。さらに $\mathcal R(U,V)S_0=0$ は $\nabla_U((f'/f)V)-\nabla_V((f'/f)U)-\nabla_{[U,V]}S_0=0$ から従います。よって半径平面と球面平面の間の曲率作用素の非対角成分は零です。

$\sigma$ に関して単位直交な $U,V$ を選ぶと $g(U,U)=g(V,V)=f^2$。球面平面の断面曲率は分子 $(1-(f')^2)f^2$ を分母 $f^4$ で割ったものです。ここで $e_0=S_0,\ e_1=U/f,\ e_2=V/f$ は $g$ に関する正規直交基底です。半径方向の式から、$i,j\in\{1,2\}$ について

$$
g(\mathcal R(e_i,e_0)e_0,e_j)
=-\frac{f''}{f}\delta_{ij}
$$

となります。$\delta_{ij}$ は $i=j$ なら1、異なれば0です。球面平面との混合成分も上で零と確認したので、外積基底 $(e_0\wedge e_1,e_0\wedge e_2,e_1\wedge e_2)$ で曲率作用素は

$$
\begin{pmatrix}
K_{\rm rad}&0&0\\
0&K_{\rm rad}&0\\
0&0&K_{\rm tan}
\end{pmatrix}
$$

です。任意の係数 $v_1,v_2,v_3$ に対する二次形式は $K_{\rm rad}(v_1^2+v_2^2)+K_{\rm tan}v_3^2$ ですから、非負性は二種類の断面曲率がともに非負であることと同値です。スカラー曲率は直交2平面の断面曲率の和の2倍なので、主張が従います。
<!-- proof-end -->

## 3. 非負曲率を持つ初期モデルの構成

球面と円柱を区分的に貼るだけでは微分が一致するとは限りません。ここでは半径関数の導関数を滑らかに調整します。

$a=\sqrt2$ とし、[回転対称cap計量の定義例](#def-pcp17-warped-cap)の $\chi$ を再利用します。$\eta$ は滑らかで非減少なので、$\chi$ は滑らかで非増加、$0\le\chi\le1$、$u\le0$ で1、$u\ge1$ で0です。対称性 $\chi(1-u)=1-\chi(u)$ から $\int_0^1\chi(u)du=1/2$ です。

<a id="thm-pcp17-cap-construction"></a>

<!-- formal-statement-start -->
> **定理（円柱端を持つ非負曲率capの構成）**
>
> $0<w<a\pi$、$b=a\pi/2-w/2$ とし、

$$
\theta(s)=a^{-1}\int_0^s\chi((v-b)/w)\,dv,
\qquad f(s)=a\sin\theta(s).
$$

> この関数から得る回転対称cap計量は完備で曲率有界、非負曲率作用素を持ち、$R\ge1$ を満たします。遠方は $ds^2+2\sigma$ に一致します。
<!-- formal-statement-end -->

移行区間の幅を自由に選びつつ、導関数を減らして円柱に接続します。半径の二階微分が非正、一次微分の絶対値が1以下であることが曲率の非負性を与えます。

<!-- proof-start -->
### 証明

$b>0$ なので $s\le b$ では $\theta=s/a$。$s\ge b+w$ では積分が $b+w/2=a\pi/2$ で止まるので $\theta=\pi/2$。途中では $0<\theta\le\pi/2$ です。よって $f$ は正であり、原点近くは丸い極座標計量として滑らかです。

$$
f'=a\cos\theta\,\theta',\qquad
f''=a(-\sin\theta\,(\theta')^2+\cos\theta\,\theta'').
$$

$0\le\theta'\le1/a$、$\theta''\le0$ から $0\le f'\le\cos\theta$、$f''\le0$。[回転対称計量の断面曲率](#thm-pcp17-warped-curvature)より

$$
K_{\mathrm{rad}}\ge0,\qquad
K_{\mathrm{tan}}\ge\frac{\sin^2\theta}{a^2\sin^2\theta}=\frac12 .
$$

したがって $R=4K_{\mathrm{rad}}+2K_{\mathrm{tan}}\ge1$。原点でも連続性によって成立します。曲線長は半径座標の変化の絶対値以上なので、無限遠へ逃げる曲線は無限長です。有限半径領域は原点を含めコンパクトであり、計量は完備です。コンパクトな接続部分では滑らかさにより、円柱端では定数曲率により曲率有界です。
<!-- proof-end -->

| 領域 | 半径関数 | 幾何 |
|---|---|---|
| $0\le s\le b$ | $a\sin(s/a)$ | 丸い先端 |
| $b<s<b+w$ | $a\sin\theta(s)$ | 滑らかな移行 |
| $s\ge b+w$ | $a$ | 円柱端 |

![半径座標に沿って広がるcapと半径一定の円柱端、円柱上の接続断面](assets/cap-profile.svg)

図は $s$ に対する $\pm f(s)$ の模式図で、3次元計量のEuclid空間への等長埋め込みを表したものではありません。$s_c>b+w$ とすれば接続断面の両側で $f=a$ なので、同じ半径の厳密な円柱に滑らかに接続できます。実際の首は円柱に近いだけなので、切断部で計量を補間する操作が別に必要になります。

この例は手術用の初期モデルに必要な非負曲率と円柱端を具体的に備えています。手術で用いる特定の初期モデルはさらに切断部の曲率条件に合わせて選ぶ必要があり、その確認は次々講で行います。

## 4. 標準解の時間発展

初期値を上のcap計量 $g_0$ として一つ固定し、Ricciフローを解きます。閉多様体の[短時間存在定理](../../RFL/RFL6/index.md#thm-rfl6-existence)だけでは非コンパクトな空間での存在は保証されません。そこで Shi の完備有界曲率の場合の短時間存在定理と、そのクラスでの一意性（Kleiner–Lott §66）を入力にします。

<a id="def-pcp17-standard-solution"></a>

<!-- formal-statement-start -->
> **定義（標準解）**
>
> 完備な回転対称cap計量で、非負曲率作用素、$R\ge1$、円柱端 $ds^2+2\sigma$ を持つ初期計量 $g_0$ を一つ固定します。これを初期値とする、各コンパクト時間区間で曲率有界な完備Ricciフローを標準解と呼びます。時間区間はこのクラスで最大に取ります。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp17-standard-solution -->
**定義の確認**：第3節の計量は全ての初期値条件を満たします。下記の存在・一意性入力により対応する解が得られ、回転で引き戻しても同じ初期値なので回転対称性が保たれます。最大時間区間は、曲率有界な解として延長できる限り延ばすことで定めます。
<!-- definition-example-end -->

円柱だけなら[積計量のRicciフロー](../../RFL/RFL1/index.md#prop-rfl1-product-flow)により厳密解を計算できます。ここから $t$ はフローの時間であり、$B'=dB/dt$ と書きます。$\partial_tR(x,t)$ は空間点 $x$ を固定した時間偏微分です。$g_c(t)=dz^2+B(t)\sigma$ とすると球面方向のRicciテンソルは $(0,2)$ テンソルとして $\sigma$ です。よって $B'=-2$、$B(0)=2$ から

$$
g_c(t)=dz^2+2(1-t)\sigma,\qquad
R_c(t)=\frac1{1-t}\quad(0\le t<1).
$$

円柱端の時間発展はこの解に漸近します。

### 非コンパクト解析の入力

以下の入力は Kleiner–Lott, [Notes on Perelman's papers](https://math.berkeley.edu/~lott/gt-2008-12-059p.pdf), Geometry & Topology 12 (2008), §§60–66（特に Lemma 60.3、§61–63）に基づきます。初期モデルの曲率下限と円柱の規格化はここで固定したものです。

- 完備有界曲率の初期計量に対し短時間の完備有界曲率解が存在し、そのクラスで一意です。有限最大時間では曲率が非有界になります。非負曲率作用素は保たれます。
- 標準解の任意のコンパクト時間区間で、端へ向かう基点の時空間計量は縮小円柱へ滑らかに収束します。これは初期円柱端、[Shiの高階大域導関数評価](../../RFL/RFL12/index.md#cor-rfl12-shi-global-higher)、[Hamiltonのコンパクト性](../../RFL/RFL14/index.md#thm-rfl14-hamilton-compactness) と同じコンパクト性の仕組みを、固定初期計量の円柱端と初期時刻を含む導関数評価に合わせて使う結果です（同書 Lemma 61.1）。初期円柱の単射半径には正の下限があり、各有限時間区間の有界曲率から計量は初期計量と一様に比較できます。極限は両端を持つ完備非負曲率多様体で、直線分裂と球面因子の一意性により縮小円柱となります。
- 任意の正の経過時間下限を固定すると、標準解の高曲率点ではκ解による近似と [尺度不変な微分評価](../PCP12/index.md#thm-pcp12-derivatives) が成立します（Lemma 60.3 (4), (5) と Theorem 52.7）。初期時間の短区間では曲率が有界なので、閾値を十分大きくすれば以下の評価を全時間の高曲率点で使えます。特にある $A_0,C>0$ があり $R\ge A_0$ の点で $|\partial_tR|\le CR^2$ です。閉フローの定理を直接適用するのではなく、非コンパクト標準解用の結果です。
- 最大時間が1である標準解については、$t\uparrow1$ でスカラー曲率の全空間の下限が無限大に向かいます（同書 Lemma 62.2）。

この最後の入力の証明の核心は次の通りです。時刻列 $t_j\uparrow1$ で曲率が有界となる点列 $x_j$ があると仮定し、上界を十分大きい $B$ に取ります。

$$
R(x_j,t_j)\le B,\qquad B\ge A_0.
$$

もし $x_j$ が初期計量で無限遠に逃げるなら、時刻 $t_0<1$ を十分1に近くして

$$
\frac1{1-t_0}>4B,\qquad 1-t_0<\frac1{2CB}
$$

と取れます。円柱への漸近により、十分大きな $j$ では $R(x_j,t_0)>2B$。その点で時刻 $t_j$ までに曲率が $B$ に下がるなら、途中の最後の $2B$ から最初の $B$ までの区間で逆曲率の時間微分評価が使えます。必要な時間は

$$
\frac1C\left(\frac1B-\frac1{2B}\right)=\frac1{2CB}
$$

以上となり矛盾します。よって点列は初期計量のコンパクト部分に留まります。

原典がここで使う大域入力は、Theorem 52.7 Steps 2–3 の有界距離曲率評価・時空間コンパクト性の標準解版です。有界曲率点を基点として時刻1まで曲率有界な完備極限を取り、その初期計量は同じ $g_0$ になります。しかし円柱端は時刻1で発散するので矛盾します。非コンパクト極限に対するこの大域コンパクト性の適用は原典の Lemma 62.2 に依存します。

これらは非コンパクト解析の入力として区別し、以下の寿命と尺度の論証を行います。

<a id="thm-pcp17-standard-lifetime"></a>

<!-- formal-statement-start -->
> **定理（標準解の寿命と曲率下界）**
>
> 上の初期条件を持つ標準解の最大存在区間は $[0,1)$ です。また固定初期計量 $g_0$ に対してある $c>0$ が存在して

$$
R(x,t)\ge \frac{c}{1-t}\qquad(0\le t<1)
$$

> が全空間で成り立ちます。
<!-- formal-statement-end -->

寿命が1より短いと仮定すると、遠方の円柱では曲率がまだ有限なのに、先端付近で曲率が発散することになります。発散点から見た極限の体積比が零になる事実と、遠方の残存体積が正である事実を比較して矛盾を得ます。

<!-- proof-start -->
### 証明

最大時間を $T$ とします。$T>1$ なら時刻1を含むコンパクト時間区間で曲率有界ですが、円柱への漸近から $t<1$ で $\sup R(\cdot,t)\ge(1-t)^{-1}$ となり矛盾します。

$T<1$ と仮定します。$A>\max(A_0,2/(1-T))$ を固定し、$T-t_0<1/(2CA)$ となる $t_0<T$ を取ります。時刻 $t_0$ の十分遠方では円柱への漸近から $R<A$ です。遠方の固定点で後に $R=2A$ に達したなら、最後に $R=A$ であった時刻 $t_1$ から最初の $2A$ の時刻 $t_2$ までは高曲率微分評価が使えます。

$$
\frac1{2A}=\frac1A-\frac1{2A}
=-\int_{t_1}^{t_2}\partial_t(R^{-1})\,dt
\le C(t_2-t_1).
$$

これは $T-t_0<1/(2CA)$ に反します。したがって遠方では $R<2A$ が存続します。

非負曲率作用素の下では曲率テンソルのノルムは $R$ の定数倍以下なので、有限最大時間での発散点列 $(x_j,t_j)$、$t_j\uparrow T$、$Q_j=R(x_j,t_j)\to\infty$ は初期計量のコンパクト領域内に取れます。

遠方の固定小球を一つ選びます。そこで曲率は一様有界なので $\partial_t g=-2\operatorname{Ric}$ を積分すると、$t_0\le t<T$ で計量は時刻 $t_0$ の計量の一定正倍以上です。したがって小球の体積は $v>0$ 以上です。非負Ricci曲率により距離は増大しないので、ある固定 $D>0$ について、この小球は全ての $B_{g(t_j)}(x_j,D)$ に入ります。

高曲率点のκ解近似を使って部分列を取り、$Q_jg(t_j+u/Q_j)$ の基点付き極限を得ます。[非コンパクトκ解の漸近体積比零](../PCP13/index.md#thm-pcp13-avr-zero) により非コンパクトの場合の漸近体積比は零であり、コンパクト極限でも半径を無限大にした体積比は零です。よって十分大きな固定 $L$ を選ぶと極限で半径 $L$ の体積比は $v/(4D^3)$ より小さくなります。滑らかな収束と半径のわずかな余裕を使うと、十分大きな $j$ で

$$
\frac{\operatorname{Vol}_{g(t_j)} B(x_j,L/\sqrt{Q_j})}
{(L/\sqrt{Q_j})^3}<\frac{v}{2D^3}.
$$

一方、非負Ricci曲率の [Bishop–Gromov体積比較定理](../../RCG/RCG4/index.md#thm-rcg4-bishop-gromov) より、$L/\sqrt{Q_j}<D$ なら左辺は $\operatorname{Vol}B(x_j,D)/D^3\ge v/D^3$ 以上です。矛盾しました。よって $T=1$ です。

最後に非コンパクト解析の第4の入力より、ある $t_*<1$ 以降では全点で $R\ge A_0$ です。固定した $x$ で $|\partial_t R^{-1}|\le C$ を $t$ から $u<1$ まで積分して $u\uparrow1$ とすると

$$
R(x,t)^{-1}\le C(1-t)\quad(t\ge t_*).
$$

それ以前は[スカラー曲率発展式](../../RFL/RFL3/index.md#thm-rfl3-scalar-evolution)（同講のスカラー曲率 $S$ をここでは $R$ と表記）と完備有界曲率解の最大値原理によって $R\ge\inf R(\cdot,0)\ge1$ です。$c=\min(1-t_*,1/C)$ と取れば全時間で主張が成立します。
<!-- proof-end -->

## 5. 手術尺度で見た存続時間

標準解は時間1で終わりますが、元の多様体に貼るcapの半径は小さくなっています。そこで[Ricciフローの放物スケール変換](../../RFL/RFL1/index.md#prop-rfl1-parabolic-scaling)に従い、時刻 $T_0$ で尺度 $h>0$ に戻します。

<a id="prop-pcp17-scaled-persistence"></a>

<!-- formal-statement-start -->
> **命題（尺度付き標準解の存続と曲率）**
>
> 標準解 $g_{\rm std}$ に対し

$$
g_h(t)=h^2g_{\rm std}((t-T_0)/h^2)
$$

> は $T_0\le t<T_0+h^2$ 上のRicciフローです。任意の $0<\vartheta<1$ について、ある有限な $K_\vartheta$ があり、

$$
\begin{gathered}
|\mathrm{Rm}(g_h(t))|\le K_\vartheta h^{-2}
\quad(T_0\le t\le T_0+\vartheta h^2),\\
R(g_h(t))\ge\frac{c}{h^2-(t-T_0)}
\quad(T_0\le t<T_0+h^2).
\end{gathered}
$$
<!-- formal-statement-end -->

長さを $h$ 倍、時間を $h^2$ 倍、曲率を $h^{-2}$ 倍にすることで、標準解の寿命と評価をそのまま移せます。

<!-- proof-start -->
### 証明

$u=(t-T_0)/h^2$ とすると $\partial_t g_h=h^2\partial_u g_{\rm std}/h^2=-2\operatorname{Ric}(g_{\rm std})$。定数倍ではRicciテンソルは $(0,2)$ 型として変わらないのでフロー方程式が成り立ちます。

時間区間 $[0,\vartheta]$ の標準解には曲率上界 $K_\vartheta$ があり、曲率ノルムとスカラー曲率は計量の定数倍に反比例します（[放物スケール変換](../../RFL/RFL1/index.md#prop-rfl1-parabolic-scaling)）。[標準解の寿命と曲率下界](#thm-pcp17-standard-lifetime)より

$$
h^{-2}\frac{c}{1-u}=\frac{c}{h^2-(t-T_0)}
$$

です。時間1の極限では曲率が発散するため、尺度付き標準解の最大時間も $T_0+h^2$ です。
<!-- proof-end -->

標準解自身については Kleiner–Lott Lemma 63.1 により標準近傍の形も制御できます。規格化時刻 $u>3/4$ では各点に ε-cap または強い ε-neck があり、$u\le3/4$ では初期計量で先端に近い領域はcap、十分遠い領域は時刻0から $u$ までの発展する円柱に近い首です。後者に対しては、過去時間が時刻0を越えられないので強い首を常に要求しません。これは初期円柱端と高曲率近似を組み合わせた局所比較の入力です。

半径 $h$ の模型では時間 $h^2$ が自然な単位です。例えば $h=1/100$ なら模型の全寿命は $10^{-4}$ です。手術後に貼った実際のcapが同じ時間にわたって標準解に近いことは、この命題だけからは従いません。比較に使うには、初期の広い領域が標準モデルに高階で近いこと、比較する時空間が残っていること、曲率・非崩壊条件を確保することが必要です。Kleiner–Lott Lemma 74.1 は、標準近傍とピンチングを満たす手術付きフローにおいて、十分精密に貼ったcapの中心から規格化半径 $A$ の領域を任意の $0<\vartheta<1$ まで標準解に比較する結果です。途中で再手術が入る場合は、その時刻までの比較と消滅領域を別に扱います。初期の精密さは $A,\vartheta$ や標準近傍尺度の下限に依存します。この結果の詳細な仮定と局所比較の証明は PCP20 で扱います。

## 6. 演習

<a id="ex-pcp17-a01"></a>
### PCP17-A01 円柱の曲率

- Level: A

$f=a$ の場合の断面曲率とスカラー曲率を求め、$a=\sqrt2$ を代入してください。

<!-- solution-start -->
[断面曲率公式](#thm-pcp17-warped-curvature)に $f'=f''=0$ を代入すると $K_{\mathrm{rad}}=0$、$K_{\mathrm{tan}}=a^{-2}$。よって $R=2a^{-2}$ であり、$a=\sqrt2$ なら $R=1$ です。
<!-- solution-end -->

<a id="ex-pcp17-a02"></a>
### PCP17-A02 丸い先端

- Level: A

$f=a\sin(s/a)$ ($0<s<a\pi/2$) の曲率を求めてください。

<!-- solution-start -->
$f'=\cos(s/a)$、$f''=-a^{-1}\sin(s/a)=-f/a^2$ です。したがって [断面曲率公式](#thm-pcp17-warped-curvature)より $K_{\mathrm{rad}}=a^{-2}$、$K_{\mathrm{tan}}=\sin^2(s/a)/(a^2\sin^2(s/a))=a^{-2}$。$R=6/a^2$ です。
<!-- solution-end -->

<a id="ex-pcp17-a03"></a>
### PCP17-A03 円柱の縮小

- Level: A

$g_c(0)=dz^2+8\sigma$ の円柱解の球面半径と特異時間を求めてください。

<!-- solution-start -->
球面成分の係数を $B$ とすると [積計量のRicciフロー](../../RFL/RFL1/index.md#prop-rfl1-product-flow)から、球面因子のRicciテンソルは $\sigma$ なので $B'=dB/dt=-2$ です。初期値 $B(0)=8$ を使えば $B=8-2t$ です。半径は $\sqrt{8-2t}$、正である時間は $0\le t<4$。$R=2/(8-2t)=1/(4-t)$ から時刻4で曲率が発散します。
<!-- solution-end -->

<a id="ex-pcp17-a04"></a>
### PCP17-A04 尺度と時間

- Level: A

標準解を $h=1/20$、$T_0=3$ で貼るとき、規格化時刻 $u=3/4$ に対応する元の時刻と残り寿命を求めてください。

<!-- solution-start -->
[尺度付き標準解](#prop-pcp17-scaled-persistence)の時間変換は $t=T_0+h^2u$。よって $t=3+3/1600$、残り寿命は $h^2(1-u)=1/1600$ です。
<!-- solution-end -->

<a id="ex-pcp17-b01"></a>
### PCP17-B01 移行関数の面積

- Level: B

第3節の $\chi$ の対称性から $\theta(b+w)=\pi/2$ を示してください。さらに $w=a\pi/2$ の場合の $b$ を求めてください。

<!-- solution-start -->
[移行関数の定義](#def-pcp17-warped-cap)より $\chi(1-u)=1-\chi(u)$ です。$I=\int_0^1\chi(u)du$ とすると置換 $u=1-v$ で $I=\int_0^1(1-\chi(v))dv=1-I$、したがって $I=1/2$。積分区間 $[0,b]$ では被積分関数が1、$[b,b+w]$ では置換 $u=(v-b)/w$ により積分は $wI$ です。よって $\theta(b+w)=(b+w/2)/a=\pi/2$。$w=a\pi/2$ なら $b=a\pi/4$ です。
<!-- solution-end -->

<a id="ex-pcp17-b02"></a>
### PCP17-B02 円柱への接続での曲率

- Level: B

$f=a\sin\theta$、$0\le a\theta'\le1$、$\theta''\le0$、$0<\theta\le\pi/2$ のとき $K_{\rm rad}\ge0$、$K_{\rm tan}\ge a^{-2}$ を示してください。

<!-- solution-start -->
$f'=a\theta'\cos\theta$ なので $(f')^2\le\cos^2\theta$。また $f''=a\theta''\cos\theta-a(\theta')^2\sin\theta\le0$。$f>0$ を用い、[断面曲率公式](#thm-pcp17-warped-curvature)から $-f''/f\ge0$、$(1-(f')^2)/f^2\ge\sin^2\theta/(a^2\sin^2\theta)=a^{-2}$。したがって $R\ge2/a^2$ です。
<!-- solution-end -->

<a id="ex-pcp17-b03"></a>
### PCP17-B03 高曲率への到達時間

- Level: B

$R\ge10$ の範囲で $|\partial_tR|\le3R^2$ とします。ある点の曲率が10から40へ増加するとき、その間に必要な時間の下限を求めてください。

<!-- solution-start -->
最初に40へ達する時刻を終端とし、それより前で最後に10であった時刻を始端とします。その区間では $R\ge10$ が保たれるため評価が使えます。$|\partial_tR^{-1}|=R^{-2}|\partial_tR|\le3$ なので $1/10-1/40=3/40\le3\Delta t$。よって $\Delta t\ge1/40$ です。単調な増加を仮定する必要はありません。
<!-- solution-end -->

<a id="ex-pcp17-c01"></a>
### PCP17-C01 有限寿命の矛盾の再構成

- Level: C

$T<1$ と仮定し、高曲率点が遠方に逃げないこと、固定半径球の体積下界、拡大極限の体積比の順に、矛盾を導いてください。

<!-- solution-start -->
まず $A>\max(A_0,2/(1-T))$ とし、$T-t_0<1/(2CA)$ とします。遠方で $R(t_0)<A$ なので、もし $R=2A$ に達すれば $1/A-1/(2A)\le C(T-t_0)$ となって矛盾します。したがって発散点はコンパクト領域にあります。

固定した遠方の小球 $E$ では曲率有界性から $\operatorname{Ric}\le K g$ となる有限の $K>0$ を取れます。固定した接ベクトル $w$ に対し

$$
\partial_t g(t)(w,w)\ge-2K g(t)(w,w)
$$

を積分すると $g(t)\ge e^{-2K(T-t_0)}g(t_0)$ です。3次元の体積要素はその係数の $3/2$ 乗以上になるので、$\operatorname{Vol}_{g(t)}E\ge e^{-3K(T-t_0)}\operatorname{Vol}_{g(t_0)}E=:v>0$ です。非負Ricci曲率によって距離が増えないため、発散点を中心とする半径 $D$ の球にこの小球を収められます。

$Q_j=R(x_j,t_j)\to\infty$ とすると拡大後の体積比は拡大前の半径 $L/\sqrt{Q_j}$ での体積比に等しいです。[非コンパクトκ解の漸近体積比零](../PCP13/index.md#thm-pcp13-avr-zero)（コンパクトなら全体積が有限）から、極限で十分大きな $L$ を選んで体積比を $v/(4D^3)$ 未満にすると、有限段でも $v/(2D^3)$ 未満にできます。他方、[Bishop–Gromov体積比較定理](../../RCG/RCG4/index.md#thm-rcg4-bishop-gromov) では小球の体積比が大球の体積比 $v/D^3$ 以上です。矛盾により $T<1$ は不可能です。
<!-- solution-end -->

## 7. 次講への接続

円柱端を持つ非負曲率のモデルと、その自然な時間尺度を得ました。次は、元のフローのどこを切ればこの模型を使えるかを、複数の尺度を区別して決めます。
