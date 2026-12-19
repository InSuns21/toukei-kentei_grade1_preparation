# AQG43 Schwarzschild固定質量の対数補正

## 1. 面積を数える場合と質量を固定する場合

[AQG42の熱積分](../AQG42/index.md#prop-aqg42-relative-logdet) では、四次元の純粋重力の計量揺らぎとghost（ゲージ自由度を除くための反可換補助変数）を合わせると、Ricci平坦な滑らかな背景で局所曲率係数 $53/45$ が現れました。今回はその係数がブラックホールの状態数にどう現れるかを追います。[Chandrasekaran, v1, §5.3, 式(5.66)–(5.69)](https://arxiv.org/html/2611.34924v1#S5.SS3) の計算を対象とします。

Lorentz計量は $(-+++)$、$c=k_B=1$、$G_N,\hbar>0$ とします。Schwarzschild質量 $M>0$ に対して地平線半径 $r_h=2G_NM$、地平線面積 $A=4\pi r_h^2$、無次元面積 $s=A/(4G_N\hbar)$ です。従って $s=4\pi G_NM^2/\hbar$ です。時計上限によって許される最大面積を動かしたトレースと、質量区間当たりの状態密度は異なる量です。まずトレースの積分に使われる測度を確認します。

## 2. 円錐角の変化を曲率へ換算する

滑らかな四次元背景で $R_{ab}=0$ とします。曲率二次式

$$
E_4=R_{abcd}R^{abcd}-4R_{ab}R^{ab}+R^2
$$

はその背景では $R_{abcd}R^{abcd}$ と等しくなります。ここで $R=g^{ab}R_{ab}$ です。ただし角のある背景を作った後も Ricci 平坦とは限りません。角を変える際に右辺の組合せを使うのは、四次元の Euler 曲率の角寄与が二次元の内在曲率に結び付くためです。

まず積型の近傍でその係数を直接求めます。角の法線面を回転角 $\varphi\in[0,2\pi)$ と半径 $\rho$ で記述し、Euclid型の計量を

$$
d\rho^2+f_n(\rho)^2d\varphi^2+q_{AB}dx^A dx^B
$$

とします。$q$ は閉じた向き付け可能な二次元断面 $S$ の Riemann 計量で、$\rho,\varphi$ に依存しません。

$n>0$ は固定した角倍率で、プライムは半径 $\rho$ による微分を表します。

$$
f_n'=\frac{df_n}{d\rho},\qquad
f_n''=\frac{d^2f_n}{d\rho^2}.
$$

$f_n$ は $\rho>0$ で正とし、原点では滑らかな極座標計量に延長できる正則化を取ります。$f_n(0)=0$、$f_n'(0)=1$ とし、小さな円板の外で $f_n'=n$ になるよう滑らかに接続します。外側の全角は $2\pi n$ です。

法線面の Christoffel 記号は $\Gamma^\rho_{\varphi\varphi}=-f_nf_n'$、$\Gamma^\varphi_{\rho\varphi}=f_n'/f_n$ であり、残りの法線面の成分は下付き添字の対称性によるもの以外は零です。曲率を計算すると

$$
R^\rho{}_{\varphi\rho\varphi}
=\partial_\rho(-f_nf_n')-(-f_nf_n')\frac{f_n'}{f_n}
=-f_nf_n''.
$$

逆計量は $g^{\rho\rho}=1$、$g^{\varphi\varphi}=1/f_n^2$ なので、二つの接方向の縮約を足すと

$$
R_\perp=2g^{\rho\rho}g^{\varphi\varphi}R_{\rho\varphi\rho\varphi}
=-2f_n''/f_n.
$$

体積要素は $dV_\perp=f_n\,d\rho\,d\varphi$ です。角の変化による積分は

$$
\int R_\perp\,dV_\perp
=-4\pi\int f_n''d\rho=4\pi(1-n).
$$

二次元ではスカラー曲率が $R_i$ のとき曲率テンソルの二乗は $R_i^2$、Ricciテンソルの二乗は $R_i^2/2$ です。実際、正規直交基底で独立な曲率成分は $K=R_i/2$ 一つで、符号を変えた4成分の二乗和は $4K^2$、Ricci行列は $KI_2$ です。積計量では混合曲率が零で $R=R_\perp+R[q]$ なので

$$
E_4=R_\perp^2+R[q]^2-2(R_\perp^2+R[q]^2)
+(R_\perp+R[q])^2=2R_\perp R[q].
$$

そのため積型角の局在積分は $8\pi(1-n)\int_S R[q]dA$ です。一般の非積型の角では外在曲率の寄与も計算する必要があります。[Fursaev–Patrushev–Solodukhin の円錐特異点の曲率公式](https://arxiv.org/abs/1306.4000) は、同じ滑らかな領域を $n$ 個貼り合わせたとき、一次の Euler 曲率差が

$$
I(n)-nI(1)=8\pi(1-n)\int_S R[q]dA+O((1-n)^2)
$$

となることを与えます。ここで $I(n)$ は正則化した $E_4$ の積分で、他の境界の寄与を共通に扱います。積型の計算は係数と符号の検算です。一般の角の公式自体は上の文献から入力します。

Lorentz型では二本の光的法線 $\ell,k$ を $g(\ell,k)=-1$ と規格化します。$k$ はここでは内向き光的法線で、角倍率 $n$ とは別です。断面の接基底を $e_A$（$A=1,2$）とします。それぞれの法線に沿う第二基本形式は

$$
K^{(\ell)}_{AB}=g(\nabla_{e_A}\ell,e_B),
\qquad
K^{(k)}_{AB}=g(\nabla_{e_A}k,e_B)
$$

です。$\Theta_{(\ell)},\Theta_{(k)}$ は $q$ によるそれぞれのトレースです。[未来外向き限界捕捉面](../AQG41/index.md#def-aqg41-marginal-surface) では $\Theta_{(\ell)}=0$ です。

Ricci 平坦性のもとで、$g^{ab}=q^{ab}-\ell^ak^b-k^a\ell^b$ を Ricci の $\ell,k$ 成分 $R_{\ell k}=g^{ab}R_{a\ell bk}=0$ に代入すると、$R_{\ell\ell kk}=0$、$R_{k\ell\ell k}=-R_{\ell k\ell k}$ より

$$
q^{AB}R_{A\ell Bk}=-R_{\ell k\ell k}.
$$

同様に $0=R_{AB}=q^{CD}R_{CADB}-R_{\ell AkB}-R_{kA\ell B}$ です。接方向の逆計量 $q^{AB}$ で縮約し、曲率テンソルの対称性を使うと $q^{AC}q^{BD}R_{ABCD}=2q^{AB}R_{A\ell Bk}$ です。第二基本形式のベクトル値表示は（$g(\nabla_{e_A}e_B,\ell)=-K^{(\ell)}_{AB}$ と $g(\nabla_{e_A}e_B,k)=-K^{(k)}_{AB}$ から） $K^{(k)}_{AB}\ell+K^{(\ell)}_{AB}k$ なので、Gauss 方程式の縮約における外在項は

$$
-2\Theta_{(\ell)}\Theta_{(k)}
+2K^{(\ell)}_{AB}K^{(k)AB}.
$$

従って $R[q]=-2R_{\ell k\ell k}-2\Theta_{(\ell)}\Theta_{(k)}+2K^{(\ell)}_{AB}K^{(k)AB}$ です。限界捕捉面では中央の積が消え、原論文(5.67b)の組合せが $R[q]$ になります。この導出は計量の符号と法線の規格化に依存します。

## 3. 球面と1ループの係数

二次元のスカラー曲率は Gauss 曲率 $K$ の2倍です。[閉曲面の Gauss–Bonnet の定理](../../../幾何系/GEO/GEO19/index.md#thm-geo19-gauss-bonnet-closed) を $S$ に適用すると

$$
\int_S R[q]dA=2\int_S KdA=4\pi\chi(S).
$$

球面では Euler 標数 $\chi(S)=2$ なので積分は $8\pi$ です。半径 $r_h$ の円い球面で直接確認すると $R[q]=2/r_h^2$、面積は $4\pi r_h^2$ なので積は確かに $8\pi$ です。

角を閉じるトレースと別々に閉じた振幅の比較の一次の係数を調べる際には、$1-n$ の係数を取り出す操作 $(1-n\partial_n)|_{n=1}$ が現れます。$\partial_n=\partial/\partial n$ は断面の計量や他の境界条件を固定して角倍率 $n$ だけを変える偏微分です。$nI(1)$ にはこの操作が零を与え、$8\pi(1-n)\int R[q]$ には $8\pi\int R[q]$ を与えます。これは角の寄与の符号を確認するための計算です。

[AQG42の熱トレース](../AQG42/index.md#def-aqg42-heat-trace) で、計量揺らぎの作用素を $D_2$、ghostの作用素を $D_1$ とした組合せ $H_{D_2}^+-2H_{D_1}^+$ を考えます。零モードの差引きとは区別したバルクの局所定数項は $53/[45(4\pi)^2]$ に曲率積分を掛けたものです。1ループ有効作用はその定数項に $-\log(r_h/r_0)$ を掛け、$\log Z_1$ では符号が反転します。$r_0>0$ は固定の基準長さです。角の寄与を代入すると

$$
b_{\log}=\frac{53}{45(4\pi)^2}\,8\pi\,8\pi
=\frac{212}{45}.
$$

$s=\pi r_h^2/(G_N\hbar)$ なので $\log(r_h/r_0)=\tfrac12\log s+O(1)$ です。原論文が比較する面積中心 $s_b$ の準備作用素 $C_b$ の重み付きトレースの対数は、同論文の角の解析接続と測度が成立すると仮定して

$$
\log\operatorname{Tr}(C_b^\dagger C_b)
=\frac{106}{45}\log s_b+O(1).
$$

$C_b$ は面積固有値 $s$ を $s_b$ の近くに選ぶ準備作用素です。この計算には [Bastianelli–Bonezzi–Melis の熱核係数](https://doi.org/10.1140/epjc/s10052-022-11119-w) と [Fursaev–Patrushev–Solodukhin の角の曲率積分](https://arxiv.org/abs/1306.4000) を入力しました。Lorentz型の縮約測度の等価性、角の解析接続、零モード・反項・他の境界の寄与が同じ比較で処理されることは別の仮定です。滑らかな背景の熱核公式だけでそれらは保証されません。

## 4. Gaussian窓で面積を積分する

原論文(5.66)では面積中心 $b>0$ に対して $f_b(s)=\exp(-(s-b)^2/(4b))$ とし、中心の測度を $db/\sqrt{4\pi b}$ とします。指数を通常の Gaussian 関数の形 $-(s-b)^2/(2\sigma^2)$ と比較すると、固定した中心 $b$ に対する幅は $\sigma=\sqrt{2b}$ で一定ではありません。これは個々の固有値を数える際に重みが二重に掛からないように選ばれています。

<a id="prop-aqg43-window"></a>

<!-- formal-statement-start -->
> **命題（面積窓の規格化）**
> 任意の実数 $s\ge0$ について

$$
\int_0^\infty \exp\left(-\frac{(s-b)^2}{4b}\right)
\frac{db}{\sqrt{4\pi b}}=1.
$$
<!-- formal-statement-end -->

### 証明の見取り図

指数を $b/4+s^2/(4b)-s/2$ に分けます。$b$ の平方根を変数にすると、平方完成した変数の置換で通常の Gaussian 積分に戻せます。

<!-- proof-start -->
### 証明

$s>0$ とします。$b=x^2$、$x>0$ と変換します。$db=2x\,dx$ は単調な置換積分の記法であり、$db/dx=2x>0$ です。$\sqrt{4\pi b}=2\sqrt\pi x$ なので左辺は

$$
\frac{1}{\sqrt\pi}\int_0^\infty
e^{-(x-s/x)^2/4}dx.
$$

前の式の積分（共通因子 $1/\sqrt\pi$ を除く）を $J$ とします。$x=s/y$ では $dx/dy=-s/y^2$ で積分端点が逆転するため、

$$
J=\int_0^\infty e^{-(y-s/y)^2/4}\frac{s}{y^2}dy.
$$

元の $J$ とこの表示を足し、ダミー変数を $x$ に統一すると

$$
2J=\int_0^\infty e^{-(x-s/x)^2/4}(1+s/x^2)dx.
$$

ここで $u=x-s/x$ と置きます。$du=(1+s/x^2)dx$、$x\downarrow0$ で $u\to-\infty$、$x\to\infty$ で $u\to\infty$ です。

$$
\frac{1}{2\sqrt\pi}\int_{-\infty}^{\infty}e^{-u^2/4}du=1.
$$

$s=0$ では $b=x^2$ の置換だけで半直線の Gaussian 積分 $\int_0^\infty e^{-x^2/4}dx/\sqrt\pi=1$ を得ます。
<!-- proof-end -->

例えば $s=0$ の状態でも全ての中心にわたって積分すると重みは1です。$s>0$ でも同じです。有限次元で面積固有値を $s_i$ とすると、各状態の重み $e^{-s_i}$ にこの恒等式を掛けて和を取れます。準備作用素が $\operatorname{Tr}(C_b^\dagger C_b)=\sum_i e^{-s_i}f_b(s_i)$ を満たせば、積分が元のトレース $Z$ になります。

## 5. 時計切断の指数を求める

[時計切断の成長指数](../AQG41/index.md#prop-aqg41-clock-growth) は、時計上限 $L$ と平均時計比 $q$ に対して $Z(aL)/Z(L)\to a^{q/(1-q)}$ を与えます（$a>0$、$0\le q<1$）。最大面積を $s_*=kL^2$（$k>0$ は固定）とします。面積の中央帯を $s_*/4<b<s_*/2$ とすると、上のトレースの対数補正と窓測度から、帯の積分は

$$
\int_{s_*/4}^{s_*/2} b^{106/45-1/2}e^{O(1)}db.
$$

ここで帯全体で $O(1)$ が一様に有界であると仮定します。$b=s_*u$ を代入すると $db=s_*du$ で

$$
\log(\text{帯の積分})=
\left(\frac{106}{45}+\frac12\right)\log s_*+O(1).
$$

この帯が全トレースの正の割合を占めるという原論文の半古典条件を使えば、全トレースも同じ対数成長率を持ちます。面積固有値の帯と中心の帯を同一視する際には Gaussian 窓の相対幅 $O(b^{-1/2})$ と境界付近の重みの制御が必要です。ここでは中心の帯での正の割合を仮定します。

[時計切断の成長指数](../AQG41/index.md#prop-aqg41-clock-growth) の有限切断・正の重み・平均時計比の極限の仮定も満たすとします。$s_*=kL^2$ より $\log s_*=2\log L+\log k$ です。従って $\log Z/\log L$ の極限は $2(106/45+1/2)=257/45$ です。したがって

$$
\frac{q}{1-q}=\frac{257}{45},
\qquad q=\frac{257}{302}.
$$

この値は時計の平均を幾何だけで決めたものではなく、重力子の行列式と面積窓の測度から条件付きで得たものです。

## 6. 質量を固定した状態密度

ある変数の単位区間当たりの状態数を密度で表すと、変数を変更したとき密度も変更します。例えば $s=M^2$ で面積変数の単位区間当たりの密度が1なら、質量変数の密度は $2M$ です。

<a id="prop-aqg43-mass-density"></a>

<!-- formal-statement-start -->
> **命題（面積密度から質量密度への変換）**
> $s=\kappa M^2$、$\kappa,M>0$、$\alpha\in\mathbb R$ とする。面積変数の状態密度が $D_s(s)=e^s s^{\alpha-1/2}h(s)$ であり、$h$ は $(0,\infty)$ 上の正の局所可積分関数、$s\to\infty$ で $\log h(s)=O(1)$ とする。質量変数の密度 $D_M$ の代表元を変数変換で選ぶと

$$
D_M(M)=2\sqrt\kappa\, e^s s^\alpha h(s),
\qquad
\log D_M(M)=s+\alpha\log s+O(1).
$$

> 最初の等式は密度としてほとんど至る所で成立し、対数の漸近式は $M\to\infty$（$\kappa$ 固定）でのものである。対数密度は固定の基準単位で表す。
<!-- formal-statement-end -->

### 証明の見取り図

同じ状態の総数を二つの座標で積分するので、Jacobian が一つ掛かります。面積の測度にあった $s^{-1/2}$ をその因子が打ち消します。

<!-- proof-start -->
### 証明

任意の $0<M_1<M_2$ について

$$
\int_{M_1}^{M_2}D_M(M)dM
=\int_{\kappa M_1^2}^{\kappa M_2^2}D_s(s)ds.
$$

$s=\kappa M^2$ は正の範囲で単調増加で、$ds/dM=2\kappa M=2\sqrt\kappa\sqrt{s}$ です。変数変換により密度はほとんど至る所で $D_s(\kappa M^2)2\kappa M$ です（連続な密度を選ぶ場合は各点で成立します）。従って変数変換で選んだ代表元では

$$
D_M(M)=e^s s^{\alpha-1/2}h(s)\,2\sqrt\kappa\sqrt{s}
=2\sqrt\kappa\, e^s s^\alpha h(s).
$$

$\log D_M=s+\alpha\log s+\log h(s)+\log(2\sqrt\kappa)$ となり、固定単位では最後の二項は $s\to\infty$ で有界です。
<!-- proof-end -->

本講で $\kappa=4\pi G_N/\hbar$、$\alpha=106/45$ です。重み $e^{-s}$ を外して状態密度に戻すと $e^s$ が現れます。窓によるトレースの漸近形を物理的な粗視化状態密度と対応させられること、角運動量を全て足し合わせることが原論文の固定質量比較の条件です。従って

$$
S_{\rm mixed}(M)=s+\frac{106}{45}\log s+O(1).
$$

これは単位質量当たりの密度の対数で、固定幅の有限区間で指数関数の変化を無視してよいという主張ではありません。状態数の厳密な離散スペクトルから滑らかな密度への移行も別に制御する必要があります。

時計切断のエントロピー係数 $q/[2(1-q)]=257/90$ から測度の $1/2$ を引くと $257/90-45/90=212/90=106/45$。二つの係数を区別できます。

[Sen, 式(1.1)–(1.5)](https://arxiv.org/abs/1205.0971v2) は四次元純粋重力で局所係数 $C_{\rm local}=424/90=212/45$ を得ています。

全角運動量を和に含める mixed ensemble では $D=4$ のため式(1.4)の追加項が零となり、長さ $a$ の対数の係数は $212/45$ です。$s\propto a^2$ により面積対数係数は $106/45$ で一致します。

角運動量の Cartan 成分（四次元では一成分）を固定した場合は長さの係数が $212/45-1$、回転群の一重項に限定した場合は $212/45-3$ です。

係数の一致は同じ ensemble で比較した場合の検証であり、量子重力の全構成の証明ではありません。

## 7. 演習


<a id="ex-aqg43-a01"></a>

### 演習 AQG43-A1：窓の端点
- Level: A
- 問題: $s=0$ の窓の積分を $b=x^2$ で求めよ。

<!-- solution-start -->
**詳細解答。** $db=2x\,dx$、$\sqrt{4\pi b}=2\sqrt\pi x$ なので $\int_0^\infty e^{-x^2/4}dx/\sqrt\pi$ です。$u=x/2$ と置けば $2\int_0^\infty e^{-u^2}du/\sqrt\pi=1$。
<!-- solution-end -->


<a id="ex-aqg43-a02"></a>

### 演習 AQG43-A2：球面の曲率
- Level: A
- 問題: 半径 $r=3$ の球面のスカラー曲率積分を求めよ。

<!-- solution-start -->
**詳細解答。** 半径 $r$ の円い球面では $K=1/r^2$ です。$r=3$ なら $K=1/9$ なので $R=2/9$。面積は $4\pi\cdot9=36\pi$。積分は $(2/9)36\pi=8\pi$ です。
<!-- solution-end -->


<a id="ex-aqg43-a03"></a>

### 演習 AQG43-A3：角の係数
- Level: A
- 問題: 角倍率 $n$ の局在項が $8\pi(1-n)\cdot8\pi$ のとき $(1-n\partial_n)|_{n=1}$ を作用させよ。

<!-- solution-start -->
**詳細解答。** 局在項は $64\pi^2(1-n)$、微分は $-64\pi^2$ です。$n=1$ で元の項は零なので $0-(-64\pi^2)=64\pi^2$。
<!-- solution-end -->


<a id="ex-aqg43-a04"></a>

### 演習 AQG43-A4：時計の指数
- Level: A
- 問題: $q=3/4$ の時計切断について $L$ の指数と $s_*\propto L^2$ の指数を求めよ。

<!-- solution-start -->
**詳細解答。** [時計切断の成長指数](../AQG41/index.md#prop-aqg41-clock-growth) より $p=(3/4)/(1/4)=3$。$\log L=\tfrac12\log s_*+O(1)$ なので面積の指数は $3/2$ です。
<!-- solution-end -->


<a id="ex-aqg43-b01"></a>

### 演習 AQG43-B1：一般の曲面の局在係数
- Level: B
- 問題: 閉じた向き付け可能な種数2の曲面で、同じ局所係数を形式的に用いた $\log(r/r_0)$ の係数を求めよ。

<!-- solution-start -->
**詳細解答。** Euler 標数は $2-2\cdot2=-2$ です。[閉曲面の Gauss–Bonnet の定理](../../../幾何系/GEO/GEO19/index.md#thm-geo19-gauss-bonnet-closed) より $\int R\,dA=4\pi(-2)=-8\pi$。従って $53\cdot 8\pi(-8\pi)/(45(4\pi)^2)=-212/45$。この形式計算はその曲面が Schwarzschild 地平線として存在するという意味ではありません。
<!-- solution-end -->


<a id="ex-aqg43-b02"></a>

### 演習 AQG43-B2：中央帯の成長
- Level: B
- 問題: 重み付き準備トレースが $b^3$ で測度が $db/\sqrt{4\pi b}$ の模型で、$b\in[s_*/4,s_*/2]$ の積分を求め、その帯が正の割合を占め、時計成長命題の仮定が成立する場合の $q$ を求めよ。

<!-- solution-start -->
**詳細解答。** 測度を掛けると $b^3/\sqrt{4\pi b}=b^{5/2}/\sqrt{4\pi}$ です。

$$
\frac1{\sqrt{4\pi}}\int_{s_*/4}^{s_*/2}b^{5/2}db
=\frac{2s_*^{7/2}}{7\sqrt{4\pi}}
(2^{-7/2}-4^{-7/2}).
$$

面積の指数は $7/2$、$s_*\propto L^2$ より $L$ の指数は7です。[時計切断の成長指数](../AQG41/index.md#prop-aqg41-clock-growth) より $q/(1-q)=7$、すなわち $8q=7$ なので $q=7/8$。
<!-- solution-end -->


<a id="ex-aqg43-b03"></a>

### 演習 AQG43-B3：密度の Jacobian
- Level: B
- 問題: $s=9M^2$、$D_s=e^s s^{-2}$ のとき $D_M$ を求めよ。

<!-- solution-start -->
**詳細解答。** [面積密度から質量密度への変換](#prop-aqg43-mass-density) に $\kappa=9$、$\alpha-1/2=-2$、$h=1$ を代入します。$\alpha=-3/2$、$ds/dM=18M=6\sqrt{s}$。従って $D_M=6e^s s^{-3/2}$ です。
<!-- solution-end -->


<a id="ex-aqg43-b04"></a>

### 演習 AQG43-B4：ensemble の差
- Level: B
- 問題: Sen の四次元純粋重力の係数から、全角運動量の和、Cartan 成分固定、一重項固定のそれぞれの $\log s$ の係数を求めよ。

<!-- solution-start -->
**詳細解答。** 長さの係数は順に $212/45$、$212/45-1=167/45$、$212/45-3=77/45$。面積は長さの二乗に比例するので順に $106/45,167/90,77/90$ です。
<!-- solution-end -->


<a id="ex-aqg43-c01"></a>

### 演習 AQG43-C1：曲率から固定質量へ
- Level: C
- 問題: 局所曲率係数を $53/[45(4\pi)^2]$ とし、球面の角の公式、中央帯での一様な漸近と正の割合、時計命題と密度への対応を仮定する。時計比と固定質量係数を求め、別途必要な物理仮定を述べよ。

<!-- solution-start -->
**詳細解答。** 球面の角積分と局所係数から長さ対数の係数は

$$
\frac{53}{45(4\pi)^2}8\pi\int_S R\,dA
=\frac{53\cdot64\pi^2}{45\cdot16\pi^2}
=\frac{212}{45}.
$$

面積への変換で半分となり $\alpha=106/45$ です。窓測度により中央帯は $s_*^{\alpha+1/2}$ に比例する対数成長率を持ちます。$s_*\propto L^2$ なので [時計切断の成長指数](../AQG41/index.md#prop-aqg41-clock-growth) より

$$
\frac{q}{1-q}=2\alpha+1=\frac{257}{45},
\qquad q=\frac{257}{302}.
$$

密度は有界な対数補正を除いて $e^s s^{\alpha-1/2}$ です。[面積密度から質量密度への変換](#prop-aqg43-mass-density) で $ds/dM=2\sqrt{\kappa s}$ を掛けると

$$
\log D_M=s+\alpha\log s+O(1).
$$

従って固定質量の対数補正係数は $106/45$ です。角の解析接続、ゲージ固定と縮約測度、零モード・境界項・反項の比較、粗視化密度の対応、全角運動量を足す ensemble が必要です。
<!-- solution-end -->

## 8. 次の講義へ

次講では異なる空間トポロジーの準備が独立な量子状態を与える条件を調べます。
