# PCP25 球面積の変分・Gauss–Bonnet・幅の微分不等式

前講で、球面掃引の幅が正であり、幅に近い断面を極小球面の集まりで近似できることを学びました。今度は掃引を固定したまま計量をRicciフローで動かします。球面の位相が面積の減少率に現れることを示し、最後に幅の変化へ移します。

前提講座：[PCP24](../PCP24/index.md)、[RFL2](../../RFL/RFL2/index.md)、[RFL7](../../RFL/RFL7/index.md)、[GEO19](../../GEO/GEO19/index.md)。

## 1. 写像を固定した面積の変分

半径の二乗が $r^2-4t$ となる丸い3球面の赤道は、面積が $4\pi(r^2-4t)$ です。赤道を動かしていないのに面積が減ります。このような変化を任意の球面写像について計算します。

$g(t)$ は閉3多様体 $M$ 上の非規格化Ricciフローとし、$\partial_tg=-2\operatorname{Ric}$ とします。$R$ はスカラー曲率です。[球面写像のエネルギーと面積](../PCP24/index.md#def-pcp24-sphere-energy) における面積を $A_t(u)$ と書きます。微分の階数が2の点で、その像の平面を $P$ とします。$P$ の正規直交基底を $e_1,e_2$ とすれば、$\operatorname{tr}_P\operatorname{Ric}$ は $\operatorname{Ric}(e_1,e_1)+\operatorname{Ric}(e_2,e_2)$ です。

<a id="prop-pcp25-fixed-area"></a>

<!-- formal-statement-start -->
> **命題（固定球面写像の面積変分）**
>
> 閉3多様体上の滑らかなRicciフロー $g(t)$ と固定した連続な $W^{1,2}$ 球面写像 $u$ を考える。写像の面積要素を $dA_t$ とすると

$$
\frac{d}{dt}A_t(u)=-\int_{S^2}\operatorname{tr}_P\operatorname{Ric}_{g(t)}\,dA_t.
$$

> 階数が2未満の点は積分に寄与しない。任意の滑らかな時間区間内の時刻 $\tau$ に対し、近傍の全ての $u$ に共通な定数 $C_0$ を用いて

$$
\left|A_{\tau+h}(u)-A_\tau(u)-h A'_\tau(u)\right|
\le C_0 h^2 A_\tau(u)
$$

> と評価できる。
<!-- formal-statement-end -->

### 証明の見取り図

2次元の引き戻し計量に対して体積要素の変分を計算します。誤差を写像の微分の大きさでなく、面積そのものに比例させると掃引全体に使えます。

<!-- proof-start -->
### 証明

階数2の点で、固定した球面の正規直交基底 $v_1,v_2$ に対して $G_{ij}(t)=g(t)(du(v_i),du(v_j))$ と置きます。面積密度は $J(t)=\sqrt{\det G(t)}$ です。[Riemann 体積要素の時間微分](../../RFL/RFL2/index.md#prop-rfl2-volume-variation) をこの正定値2行2列行列に適用すると

$$
J'(t)=\frac12 J(t)\operatorname{tr}(G^{-1}G').
$$

Ricciフローでは $G'_{ij}=-2\operatorname{Ric}(du(v_i),du(v_j))$ です。$P$ の $g(t)$-正規直交基底に取り替えると、縮約 $\operatorname{tr}(G^{-1}G')$ は $-2\operatorname{tr}_P\operatorname{Ric}$ になります。したがって $J'=-J\operatorname{tr}_P\operatorname{Ric}$ です。

階数が2未満ならどの正定値計量についても $J=0$ です。固定時刻 $\tau$ の計量に関して正規直交な $P$ の基底で、計量 $g(\tau+h)$ の制限を表す2行2列行列を $B(h)$ とすれば $B(0)=I$ です。面積密度の比は $\sqrt{\det B(h)}$ になります。この比は点と平面について滑らかであり、閉多様体上の2平面全体の空間はコンパクトです。よって小さな $|h|$ では二階時間微分に一様上界が存在します。Taylor展開から

$$
J(\tau+h)=J(\tau)\left(1-h\operatorname{tr}_P\operatorname{Ric}_{g(\tau)}+O(h^2)\right)
$$

です。誤差の絶対値は全ての点と平面で $C_0h^2J(\tau)$ 以下です。$A_\tau(u)$ は有限なので積分により誤差評価を得ます。さらに $h$ で割って $h\to0$ とすれば微分公式が成立します。
<!-- proof-end -->

例えば丸い3球面で断面曲率が $1/r^2$ の時刻では、[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) より $\operatorname{Ric}=2g/r^2$ です。接平面の縮約は $4/r^2$、赤道の面積は $4\pi r^2$ なので面積変化率は $-16\pi$ になります。

## 2. 極小球面に位相を持ち込む

[極小曲面](../../../解析系/VAR/VAR7/index.md#def-var7-minimal-surface) では、二つの主曲率の和が零です。第二基本形式を $B$ と書き、その二乗ノルムを $|B|^2$ とします。正則点では $|B|^2=k_1^2+k_2^2$ です。ここから曲面の内在曲率 $K_\Sigma$ を取り出します。

前講の引き締め掃引には、微分が消える孤立点を持つ極小球面も現れます。これを分岐極小球面と呼びます。非定値の調和球面の正則性により、分岐点の局所等角座標 $z$ では誘導計量が $|z|^{2b}e^{2\phi}|dz|^2$ と書けます。$b$ は正整数（分岐の次数）、$\phi$ は滑らかな実関数です。この局所形は調和球面の分岐点解析の入力です（Colding–Minicozzi, [2008年論文](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf), Lemma 1.15 とそこで参照される文献）。次の証明では、その局所形から曲率積分の補正を計算します。

<a id="lem-pcp25-minimal-area"></a>

<!-- formal-statement-start -->
> **補題（極小球面の面積減少率）**
>
> 閉3多様体上の滑らかなRicciフロー $g(t)$ を考え、$\tau$ における非定値の分岐極小球面 $u$ を固定する。分岐次数を $b_i$、最小スカラー曲率を $m=\min_M R(\tau)$ とする。このとき

$$
A'_\tau(u)\le -4\pi-2\pi\sum_i b_i-\frac{m}{2}A_\tau(u).
$$

> 分岐がなければ和は0とする。
<!-- formal-statement-end -->

### 証明の見取り図

接平面上のRicci曲率の和から、Gauss方程式で内在曲率を取り出します。球面全体で積分するとGauss--Bonnetによって曲率項が定数になります。分岐はその定数をさらに大きくします。

<!-- proof-start -->
### 証明

正則点で $e_1,e_2$ を主方向の単位接ベクトル、$n$ を単位法線とします。[Ricci 曲率・スカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) により、$K_{ij}=K_M(e_i,e_j)$（$e_3=n$）と書けば

$$
\operatorname{tr}_P\operatorname{Ric}=2K_{12}+K_{13}+K_{23},
\qquad R=2(K_{12}+K_{13}+K_{23}).
$$

従って接平面の縮約は $K_{12}+R/2$ です。周囲の計量が平坦とは限らないので、[Euclid空間内の Gauss 方程式](../../GEO/GEO11/index.md#thm-geo11-gauss-codazzi) の平坦性の仮定を外し、周囲の曲率項を含む等式を導きます。

周囲の接続を $\overline\nabla$、曲面の接続を $\nabla^\Sigma$ とし、$B(X,Y)=\langle\overline\nabla_XY,n\rangle$ と置きます。

$\overline\nabla_XY=\nabla^\Sigma_XY+B(X,Y)n$ であり、法線と接ベクトル $W$ の内積を微分すると $\langle\overline\nabla_Xn,W\rangle=-B(X,W)$ です。周囲の曲率作用素の定義へこの分解を代入し、接ベクトル $W$ との内積を取ると

$$
\begin{aligned}
\langle\overline R(X,Y)Z,W\rangle
&=\langle R^\Sigma(X,Y)Z,W\rangle\\
&\quad-B(Y,Z)B(X,W)+B(X,Z)B(Y,W).
\end{aligned}
$$

実際、$\overline\nabla_X\overline\nabla_YZ$ の接成分は $\nabla^\Sigma_X\nabla^\Sigma_YZ+B(Y,Z)\overline\nabla_Xn$ であり、$X,Y$ を交換した項を引くと上の積の差が現れます。$X=W=e_1,\ Y=Z=e_2$ とすれば $B(e_i,e_j)=k_i\delta_{ij}$ なので、$K_{12}=K_\Sigma-k_1k_2$、すなわち $K_\Sigma=K_{12}+k_1k_2$ です。極小性 $k_1+k_2=0$ から $2k_1k_2=-(k_1^2+k_2^2)=-|B|^2$ なので

$$
\operatorname{tr}_P\operatorname{Ric}
=K_\Sigma+\tfrac12|B|^2+\tfrac12 R.
$$

[固定球面写像の面積変分](#prop-pcp25-fixed-area) へ代入します。

分岐のない場合には [閉曲面の Gauss--Bonnet の定理](../../GEO/GEO19/index.md#thm-geo19-gauss-bonnet-closed) から $\int K_\Sigma dA=2\pi\chi(S^2)=4\pi$ です。

分岐が $k$ 個ある場合は各分岐点の座標半径 $\varepsilon$ の円板を取り除きます。残った曲面のEuler標数は $2-k$ です。等角計量を $e^{2\psi}|dz|^2$、$\psi=b\log|z|+\phi$ と書きます。円の反時計回りの接ベクトルを選んだ場合、内向きの単位法線を使った測地曲率積分は

$$
\int_0^{2\pi}(1+\varepsilon\partial_r\psi)\,d\theta.
$$

実際、Euclid計量での単位接ベクトル $T$ と内向き単位法線 $N=-\partial_r$ に対し $\nabla_TT=N/\varepsilon$ です。共形計量の接続は、Euclid接続に $d\psi(X)Y+d\psi(Y)X-\langle X,Y\rangle\nabla\psi$ を加えたものです（[Koszul公式](../../GEO/GEO13/index.md#thm-geo13-koszul) に計量 $e^{2\psi}g_{\rm Euclid}$ を代入）。単位接ベクトルは $e^{-\psi}T$ となり、その共変微分の法線成分を共形計量で測ると

$$
k_g=e^{-\psi}(\varepsilon^{-1}-d\psi(N))
=e^{-\psi}(\varepsilon^{-1}+\partial_r\psi).
$$

線素は $e^\psi\varepsilon\,d\theta$ なので、積分の密度は上の式になります。穴の境界の正の向きは時計回りなので符号が反転します。$\varepsilon\partial_r\psi=b+\varepsilon\partial_r\phi$ より、境界積分は $-2\pi(1+b)$ に収束します。

[境界付き Gauss--Bonnet の定理](../../GEO/GEO19/index.md#thm-geo19-gauss-bonnet-boundary) に代入して円板を縮めると

$$
\int_{S^2\setminus\{p_i\}} K_\Sigma\,dA
=2\pi(2-k)+2\pi\sum_i(1+b_i)
=4\pi+2\pi\sum_i b_i.
$$

局所的に $K_\Sigma dA=-\Delta_{\mathbb R^2}\phi\,dx\,dy$（原点を除く）なので、この積分は収束します。面積密度は $|z|^{2b}e^{2\phi}$ で可積分、周囲の曲率は有界です。上で導いた周囲の曲率項を含む等式 $K_\Sigma=K_{12}-|B|^2/2$ から、$|B|^2dA$ の積分も有限になります。

以上から

$$
A'_\tau(u)
=-4\pi-2\pi\sum_i b_i
-\tfrac12\int |B|^2\,dA-\tfrac12\int R\,dA .
$$

$|B|^2\ge0$ と $R\ge m$ を用いれば主張を得ます。
<!-- proof-end -->

丸い3球面の赤道は全測地的で $B=0$、$m=6/r^2$ です。右辺は $-4\pi-12\pi=-16\pi$ となり、前節の直接計算と一致します。トーラスならEuler標数は0なので、同じ論証から球面に固有の $-4\pi$ は得られません。

## 3. 一枚の面積から幅へ

幅は最大値と下限を通して定めた量なので、通常の微分が存在するとは限りません。右からの差商の上極限を使います。

<a id="def-pcp25-upper-dini"></a>

<!-- formal-statement-start -->
> **定義（上右Dini導関数）**
>
> 実数値関数 $w$ が時刻 $\tau$ の右近傍で定義されているとき、その上右Dini導関数を

$$
D^+w(\tau)=\limsup_{h\downarrow0}\frac{w(\tau+h)-w(\tau)}{h}
$$

> と定める。値は拡張実数でもよい。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp25-upper-dini -->
**定義の確認**

$w(t)=|t|$ は0で通常の微分を持ちません。正の $h$ では $(|h|-0)/h=1$ なので $D^+w(0)=1$ です。左の差商は $-1$ ですから、右から評価する意味があります。
<!-- definition-example-end -->

ここでは固定した非零次数の掃引類 $\beta$ について [球面掃引の幅](../PCP24/index.md#def-pcp24-width) を $W(t)=W(\beta,g(t))$ と書きます。面積幅とエネルギー幅は前講の一致定理により同じ値です。幅に近い断面は極小球面の集まりで近似できますが、幅から遠い断面は近似できるとは限りません。そこでこの二種類を分けます。

<a id="thm-pcp25-width-dini"></a>

<!-- formal-statement-start -->
> **定理（球面掃引幅の上右微分不等式）**
>
> 閉向き付き3多様体上の滑らかなRicciフローと固定した非零次数の解析的球面掃引類 $\beta$ を考える。$W(t)$ をその幅とし、$m(t)=\min_M R(t)$ とする。$W$ は滑らかなフロー区間内で局所Lipschitz連続であり

$$
D^+W(t)\le -4\pi-\frac{m(t)}{2}W(t)
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

時刻 $\tau$ の引き締め掃引をそのまま後の時刻で比較に使います。最大値に近い断面だけは極小球面の評価で制御し、離れた断面は元々の余裕で制御します。掃引の最大面積と幅との差を時間差で割らないように、極限の順序にも注意します。

<!-- proof-start -->
### 証明

時刻 $\tau$ を固定して $w=W(\tau)>0$、$m=m(\tau)$ とします。正値性は [非零次数の掃引幅の正値性](../PCP24/index.md#thm-pcp24-positive-width) によります。

まずコンパクトな時間小区間では $g(t)$ の変分が計量そのもので有界なので、各点と2平面に対し面積密度の比は $1+O(|h|)$ です。具体的には前節の面積変分の一様評価を用い、$|A_{\tau+h}(u)-A_\tau(u)|\le C|h|A_\tau(u)$ とできます。全断面の最大を取り、全掃引の下限を取ると

$$
(1-C|h|)W(\tau)\le W(\tau+h)\le(1+C|h|)W(\tau)
$$

です。近傍で幅が有界であることもこの式から分かり、局所Lipschitz連続性を得ます。

[幅を実現する引き締め掃引族](../PCP24/index.md#thm-pcp24-tightened-sweepout) から、族 $F^j$ を取り、$a_j=\max_s A_\tau(F^j_s)$ と置きます。面積幅の定義と面積・エネルギーの比較から

$$
w\le a_j\le \max_s E_{g(\tau)}(F_s^j)\longrightarrow w.
$$

特に十分大きい $j$ で $a_j\le w+1$ です。接平面分布の測度を $\mathcal V_u$ と書きます。これは前講で定義した、位置と接平面を記録する測度です。試験関数 $1$ に対する値が面積、$\Psi(P)=-\operatorname{tr}_P\operatorname{Ric}_{g(\tau)}$ に対する値が $A'_\tau(u)$ です。

任意の誤差 $\epsilon>0$ を選びます。$\Psi$ はコンパクトな平面全体の空間上で連続です。引き締め定理の距離 $d_V$ は有界質量の測度上で弱収束を測るので、質量と $\Psi$ の積分の差をともに任意に小さくできます。この一様性は、有界質量の非負測度全体が弱位相でコンパクトであり、二つの積分が連続なことから従います。比較先の質量も有界です。試験関数の稠密列に一様に1に近い正の関数を選べば、距離が小さいときその積分は有界であり、正の下界を持つ関数なので総質量も有界になります。具体的には距離の定義に使う連続試験関数の稠密列から $1$ と $\Psi$ を一様近似し、試験関数の一様ノルムで測った差と質量上界の積で積分の差を抑えても示せます。

従って、十分小さい $\delta>0$ と十分大きな $j$ に対し、$A_\tau(F^j_s)>w-\delta$ の断面は非定値の極小球面の有限和 $V=\sum_i\mathcal V_{u_i}$ に近く、

$$
|\mathcal V_{F^j_s}(1)-V(1)|<\epsilon,\qquad
|\mathcal V_{F^j_s}(\Psi)-V(\Psi)|<\epsilon
$$

となります。ここで $\epsilon,\delta<w/4$ と選べば $V(1)>w/2$ なので非定値の球面が少なくとも一つあります。球面の数を $q\ge1$ とし、[極小球面の面積減少率](#lem-pcp25-minimal-area) を各項に適用して足します。

$$
V(\Psi)\le -4\pi q-\frac m2 V(1)
\le -4\pi-\frac m2 V(1).
$$

重なった球面も測度に重複して加えるため、この加算は像の集合を取る操作ではありません。$|A_\tau(F_s^j)-w|\le \delta+|a_j-w|$ を利用し、$\delta\le\epsilon$、$|a_j-w|\le\epsilon$ に狭めると

$$
A'_\tau(F_s^j)\le -4\pi-\frac m2w+C_1\epsilon
$$

です。$m$ の符号に依存しないように、差の評価には $|m|$ を使いました。$C_1$ は $\tau$ にのみ依存します。$b=-4\pi-mw/2+C_1\epsilon$ と置きます。一様Taylor評価からこれらの断面について

$$
A_{\tau+h}(F_s^j)\le a_j+hb+C_2h^2.
$$

ここで $a_j\le w+1$ を用いて誤差の係数を共通化しています。

残る断面は $A_\tau(F_s^j)\le w-\delta$ です。面積密度の比較から

$$
A_{\tau+h}(F_s^j)\le w-\delta+C_3h
$$

となります。$h>0$ を十分小さくして $(C_3+|b|)h<\delta$ とすれば、この右辺は $w+hb\le a_j+hb$ 以下です。こうして全断面に共通の上界が得られます。

同じ族を後の計量の比較対象にできるので

$$
W(\tau+h)\le \max_s A_{\tau+h}(F_s^j)
\le a_j+hb+C_2h^2.
$$

まず $h$ を固定して $j\to\infty$ とします。$a_j-w\to0$ なので

$$
\frac{W(\tau+h)-w}{h}\le b+C_2h.
$$

その後 $h\downarrow0$ の上極限、最後に $\epsilon\downarrow0$ を取ります。求める不等式が成立します。
<!-- proof-end -->

重要なのは、幅が非零であることから球面が少なくとも一つ存在し、$-4\pi$ が残る点です。一定の計量に対して最適な球面一枚を選び、その面積を微分するだけでは、族全体の最大値を制御できません。

[Ricci フローのスカラー曲率下限](../../RFL/RFL7/index.md#thm-rfl7-scalar-lower-bound) により、初期計量に応じて $C>0$ を選べば、3次元では $m(t)\ge-3/(2(t+C))$ です。よって幅は

$$
D^+W(t)\le -4\pi+\frac{3}{4(t+C)}W(t)
$$

を満たします。手術が入ると計量だけでなく空間も変わるため、この式をそのまま手術時刻に適用することはできません。次講では手術前後の比較を別に証明します。

## 4. 演習

<a id="ex-pcp25-a01"></a>
### PCP25-A01 接平面の縮約

- Level: A

点でのRicci曲率の対角成分が $2,3,5$ で、接平面が第1・第3方向で張られるとする。面積密度の対数微分を求めてください。

<!-- solution-start -->
**詳細解答**

[固定球面写像の面積変分](#prop-pcp25-fixed-area) の局所式では $J'/J=-\operatorname{tr}_P\operatorname{Ric}$ です。指定された方向の和は $2+5=7$ なので、正則点では対数微分は $-7$ です。
<!-- solution-end -->

<a id="ex-pcp25-a02"></a>
### PCP25-A02 Gauss方程式の符号

- Level: A

極小曲面の主曲率が $3,-3$、周囲の接断面曲率が $2$ である。$K_\Sigma$ と $|B|^2$ を求めてください。

<!-- solution-start -->
**詳細解答**

主曲率の和は0です。第2節で導いた等式 $K_\Sigma=K_{12}+k_1k_2$ に代入して $K_\Sigma=2+3(-3)=-7$ です。二乗ノルムは $9+9=18$ で、$2-|B|^2/2=2-9=-7$ と一致します。
<!-- solution-end -->

<a id="ex-pcp25-a03"></a>
### PCP25-A03 分岐の補正

- Level: A

分岐次数が1と2の二つの分岐点を持つ極小球面について、内在曲率の総積分を求めてください。

<!-- solution-start -->
**詳細解答**

[極小球面の面積減少率](#lem-pcp25-minimal-area) の導出で得た境界補正は各点 $2\pi b_i$ です。従って $4\pi+2\pi(1+2)=10\pi$ です。穴のEuler標数の減少と境界の向きの反転がともに入るので、分岐次数の項は正です。
<!-- solution-end -->

<a id="ex-pcp25-a04"></a>
### PCP25-A04 右からの差商

- Level: A

$w(t)=3-|t|$ の0での上右Dini導関数を求め、通常の微分と区別してください。

<!-- solution-start -->
**詳細解答**

$h>0$ で $(w(h)-w(0))/h=-h/h=-1$ です。[上右Dini導関数](#def-pcp25-upper-dini) は $-1$ となります。一方、負の $h$ で差商は1なので通常の微分は存在しません。
<!-- solution-end -->

<a id="ex-pcp25-b01"></a>
### PCP25-B01 丸い3球面の照合

- Level: B

初期半径 $r$ の丸い3球面のRicciフローで $g(t)=\lambda(t)g(0)$ とする。$\lambda(t)$ と赤道の面積変化率を求め、極小球面の評価と照合してください。

<!-- solution-start -->
**詳細解答**

初期のRicciテンソルは $2g(0)/r^2$ です。空間的定数倍では共変Ricciテンソルは不変なので $\lambda' g(0)=-4g(0)/r^2$。$\lambda(0)=1$ より $\lambda=1-4t/r^2$、$0\le t<r^2/4$ です。赤道面積は $4\pi(r^2-4t)$、変化率は $-16\pi$。スカラー曲率は $6/(r^2-4t)$ で、[極小球面の面積減少率](#lem-pcp25-minimal-area) の右辺は $-4\pi-12\pi=-16\pi$ です。全測地的赤道には分岐も第二基本形式もありません。
<!-- solution-end -->

<a id="ex-pcp25-b02"></a>
### PCP25-B02 複数の球面の評価

- Level: B

最小スカラー曲率が $-2$、二つの非定値極小球面の面積が $3,5$ のとき、面積の和の変化率の上界を求めてください。

<!-- solution-start -->
**詳細解答**

[極小球面の面積減少率](#lem-pcp25-minimal-area) から一つ目は $-4\pi+3$ 以下、二つ目は $-4\pi+5$ 以下です。合計は $-8\pi+8$ 以下です。幅の評価では球面数が未知でも少なくとも1なので、より弱い $-4\pi+8$ も使えます。像が重なっても各面積を足します。
<!-- solution-end -->

<a id="ex-pcp25-b03"></a>
### PCP25-B03 幅から遠い断面

- Level: B

幅 $w=10$、余裕 $\delta=1$、短時間の面積上界が $A_{\tau+h}\le9+2h$ である断面を考える。目標上界 $10-3h$ 以下となる正の $h$ の範囲を求めてください。

<!-- solution-start -->
**詳細解答**

比較すべき式は $9+2h\le10-3h$ です。移項して $5h\le1$、従って $0<h\le1/5$ です。面積の時間微分が正の断面であっても、幅から離れていれば小時間では最大値を押し上げません。
<!-- solution-end -->

<a id="ex-pcp25-c01"></a>
### PCP25-C01 極限の順序と曲率下限

- Level: C

$w>0$、$a_j\to w$ とする。ある $\epsilon>0$ について、十分大きな全ての $j$ と十分小さい全ての $h>0$ に対し

$$
W(\tau+h)\le a_j+h(-4\pi+c w+\epsilon)+Kh^2
$$

が成立する。$c=3/(4(\tau+C))$ として、上右Dini導関数の上界を得てください。また $h\downarrow0$ を先に取ると何が困るか説明してください。

<!-- solution-start -->
**詳細解答**

$h>0$ を固定して $j\to\infty$ とすると $W(\tau+h)\le w+h(-4\pi+cw+\epsilon)+Kh^2$。$w=W(\tau)$ のため $h$ で割ると差商は $-4\pi+cw+\epsilon+Kh$ 以下です。$h\downarrow0$ の上極限を取ってから $\epsilon\downarrow0$ とすれば

$$
D^+W(\tau)\le -4\pi+\frac{3w}{4(\tau+C)}
$$

です。固定した $j$ では余分な $(a_j-w)/h$ が残ります。$a_j>w$ なら $h\downarrow0$ で発散するため、その順序では評価できません。この順序の管理が [球面掃引幅の上右微分不等式](#thm-pcp25-width-dini) の証明で必要でした。
<!-- solution-end -->

## 5. 次の講義へ

球面の位相と曲率下限が幅の減少率を決めました。次講では、首を切断してcapを貼った後にも、掃引の非零次数を保ったまま幅を比較します。

参考：Colding–Minicozzi, [Width and finite extinction time of Ricci flow](https://msp.org/gt/2008/12-5/gt-v12-n5-p02-p.pdf), Theorem 1.4, §1.5, Lemma 1.15。
