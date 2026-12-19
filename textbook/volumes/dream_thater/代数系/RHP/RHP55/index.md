# RHP55 Paper 2と一シフト算術入力

## 1. 周期の情報を素数和へ戻す

[RHP50の一シフト判定](../RHP50/index.md#thm-rhp50-conditional-rh)では、各メッシュ点でただ一つの許容シフトについて算術的不等式を示せばよいことを学びました。残る問題は、その不等式を実際の周期からどう得るかです。[RHP53の整数像部分格子](../RHP53/index.md#def-rhp53-integral-source)と[RHP54の全区間の傾き欠損評価](../RHP54/index.md#thm-rhp54-full-interval)は、周期が終域全体を張らなくても損失を評価する方法でした。

Jimmie Adriazola, [From Automorphic Periods to an Arithmetic Criterion for the Riemann Hypothesis](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/Paper_2_Automorphic_Periods/Paper_2_Automorphic_Periods.pdf)（2026年12月17日版、以下 Paper 2）はこの問題を格子、スペクトル、局所行列式の三つの比較に分けます。本講では単位上限付き・非圧縮のスペクトル評価を導き、同じ格子上の行列式評価と結合します。実際のtheta族を供給する存在仮説は別に残ります。

## 2. 周期行列のスペクトルを切り詰める

実埋め込みを持たない総虚数体 $F$ 上の [Hermitian格子](../RHP18/index.md#def-rhp18-hermitian-lattice) を $N_u,C$、階数を $d_u,D>0$ とします。傾きと高さは [RHP19の倍化規約](../RHP19/index.md#def-rhp19-map-height) に従い、対数は自然対数とします。

添字 $u$ は有限非空な語の集合 $W$ を走り、$d_W=\sum_u d_u$ とします。

整数格子写像 $B_u:N_u\to C$ の高さの上界を $h_u$ とします。零写像の場合は高さの対数を取らず、任意の有限な $h_u$ を割り当てます（[写像の高さ](../RHP19/index.md#def-rhp19-map-height)）。

一つの複素埋め込みで、共通のHilbert空間 $\mathcal H$（次元 $D'\ge D$）を取ります。全射と線形写像

$$
\rho:\mathcal H\to C_{\mathbb C},\quad
A_u:\mathbb C^{d_u}\to\mathcal H,\quad
I_u:\mathbb C^{d_u}\to N_{u,\mathbb C}
$$

が

$$
\rho A_u=B_{u,\mathbb C} I_u
$$

を満たすと仮定します。ここでは $I_u$ が同型である必要はありません。$*$ は [随伴](../../../基礎科目/LA/LA5/index.md#def-la5-adjoint) で、正規直交基底では共役転置です。任意の $x\in\mathcal H$ に対して

$$
\langle x,A_uA_u^*x\rangle=\|A_u^*x\|^2\ge0
$$

なので $A_uA_u^*$ は [正半定値作用素](../../../基礎科目/LA/LA6/index.md#def-la6-psd) です。[複素正規作用素のスペクトル定理](../../../基礎科目/LA/LA5/index.md#thm-la5-normal-spectral) により正規直交固有基底が取れます。$\operatorname{tr}$ は跡、すなわち対角成分の和です。固有値が極端に大きいと少数方向が跡を支配するので、各固有値を1以下へ切り詰めます。作用素の不等式 $X\le Y$ は $Y-X$ が正半定値であることを表します。

<a id="def-rhp55-unit-cap"></a>

<!-- formal-statement-start -->
> **定義（単位上限付き周期作用素）**
>
> 有限次元複素Hilbert空間上の正半定値作用素 $A_u A_u^*$ を直交固有分解する。
> 各固有値 $\lambda$ を $\min(1,\lambda)$ で置き換えた作用素を $Z_u$ とする。
> 有限な語の集合 $W$ について

$$
Z=\sum_{u\in W}Z_u,\qquad T=\operatorname{tr} Z
$$

> と置く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp55-unit-cap -->
**定義の確認**

例えば $W=\{u\}$、$\mathcal H=\mathbb C^2$、$d_u=2$ とし、標準正規直交基底で $A_u=A=\operatorname{diag}(2,1/2)$ とします。対角行列の共役転置はここでは元の行列と等しく、

$$
AA^*=\operatorname{diag}(4,1/4)
$$

です。$x=(x_1,x_2)^t$ に対する二次形式は $4|x_1|^2+|x_2|^2\ge0$ で、標準基底の各ベクトルは固有ベクトルです。従って固有値 $4,1/4$ をそれぞれ $1,1/4$ に置き換えます。一語の場合は $Z=Z_u$ なので

$$
Z=\operatorname{diag}(1,1/4),\qquad T=1+1/4=5/4.
$$

$Z,I-Z,AA^*-Z$ の対角成分は順に $(1,1/4),(0,3/4),(3,0)$ です。どの二次形式も各 $|x_i|^2$ に非負係数を掛けた和となるので、$0\le Z\le I$ と $Z\le AA^*$ が確認できます。
<!-- definition-example-end -->

二つのモーメントの条件を

$$
T\ge\chi d_W,\qquad D'\operatorname{tr} Z^2\le(1+\eta)T^2
$$

とします。ただし $0<\chi\le1,\ \eta\ge0$ です。例えば次の二つのGram評価で十分です。

$$
\sum_u\operatorname{tr}(I-A_u^*A_u)_+
\le(1-\chi)d_W,
$$

$$
D'\left(\chi d_W+\sum_{u\ne v}\|A_u^*A_v\|_{\rm HS}^2\right)
\le(1+\eta)(\chi d_W)^2.
$$

ここで正部分は固有値を $\max(\lambda,0)$ に置き換える操作、Hilbert–Schmidtノルムの二乗は成分の絶対値の二乗和です。第二式の和は順序付きです。

非零固有値が $A_u^*A_u$ と $A_uA_u^*$ で一致するので

$$
T=d_W-\sum_u\operatorname{tr}(I-A_u^*A_u)_+\ge\chi d_W.
$$

また $Z_u^2\le Z_u$ であり、正半定値作用素 $X,Y$ について $\operatorname{tr}(XY)=\operatorname{tr}(Y^{1/2}XY^{1/2})\ge0$ です。従って

$$
\operatorname{tr} Z_u Z_v
\le\operatorname{tr}(A_uA_u^* A_vA_v^*)
=\|A_u^*A_v\|_{\rm HS}^2 .
$$

ゆえに $\operatorname{tr} Z^2\le T+c$、ただし $c$ は第二式の非対角和です。$t>0$ で $(t+c)/t^2=t^{-1}+ct^{-2}$ は減少するので、$t=T$ を $\chi d_W$ で下から置き換えれば二次モーメント条件が得られます。

## 3. 観測できない方向と傾きの積分

$h=\dim\sum_u\operatorname{im} B_{u,\mathbb C}$ とします。傾きの列を $\lambda_i(N_u),\lambda_i(C)$ とし、閾値以上の部分空間は[RHP19の最大・最小傾きとフィルトレーション](../RHP19/index.md#def-rhp19-extreme-slopes)に従います。

<a id="thm-rhp55-cap-transfer"></a>

<!-- formal-statement-start -->
> **定理（単位上限付き周期の傾き移送）**
>
> 上記の整数周期写像、共通の因子分解、二つのモーメント条件を仮定する。$s\in\mathbb R,L\ge0$ とし、$\lambda_i(C)\ge s-L$ が全ての $i$ で成り立つとする。
> $q=D'/D$、$T_0=\chi d_W$、$F_\eta:[0,1]\to[0,1]$ を
>
$$
F_\eta(j)=
\frac{2j+\eta+\sqrt{\eta^2+4\eta j(1-j)}}{2(1+\eta)}
$$
>
> と置く。$L>0$ のとき
>
$$
j_*=\min\left(1,\frac{\sum_{u,i}\min(L,(s+h_u-\lambda_i(N_u))_+)}{LT_0}\right)
$$
>
> とすれば
>
$$
D-h\le Dq\frac{\eta}{1+\eta},\qquad
s-\mu(C)\le L\min(1,qF_\eta(j_*)).
$$
>
> $L=0$ のとき第二の上界は0とする。
<!-- formal-statement-end -->

### 証明の見取り図

閾値未満の終域方向を射影で取り出します。失われた始域方向の数で射影上の跡を抑え、二次モーメントから射影の階数を評価します。その点ごとの評価を積分します。

<!-- proof-start -->
### 証明

$r\in[0,L]$ に対し $Y=C_{\ge s-r,\mathbb C}$、$k=\operatorname{codim}_C Y$ とします。$P$ を $(\rho^{-1}Y)^\perp$ への直交射影とすれば、全射性から $\operatorname{rk}P=k$ です。

$V_u=I_u^{-1}(N_{u,\ge s-r+h_u,\mathbb C})$ とします。ここで $I_u^{-1}$ は逆写像ではなく逆像です。商空間への合成 $\mathbb C^{d_u}\xrightarrow{I_u}N_{u,\mathbb C}\to N_{u,\mathbb C}/N_{u,\ge s-r+h_u,\mathbb C}$ の核が $V_u$ で、商の次元は始域の閾値未満の傾きの数 $m_u(r)$ です。従って階数・退化次数の関係から $\operatorname{codim}V_u\le m_u(r)$ です。

[像の最小傾き不等式](../RHP19/index.md#thm-rhp19-image-slope)と因子分解により $PA_u$ は $V_u$ 上で零です。従って $\operatorname{rk}(PA_u)\le m_u(r)$。さらに

$$
0\le PZ_uP\le PA_uA_u^*P,\qquad PZ_uP\le P .
$$

最初の比較から右辺の核は左辺の核に含まれ、第二の比較から左辺の固有値は1以下です。従って $\operatorname{tr}(PZ)=\sum_u\operatorname{tr}(PZ_uP)\le\sum_u m_u(r)$。

$z=k/D'$ と置きます。[中心化射影による階数欠損の証明](../RHP54/index.md#lem-rhp54-centered-projector)と同じく

$$
\operatorname{tr}(PZ)-zT
=\operatorname{tr}((P-zI)(Z-TI/D')).
$$

二つのHilbert–Schmidtノルムの二乗はそれぞれ $D'z(1-z)$ と $\operatorname{tr}Z^2-T^2/D'\le\eta T^2/D'$ です。Cauchy–Schwarz不等式で割れば

$$
z-\sqrt{\eta z(1-z)}\le\operatorname{tr}(PZ)/T
\le j(r),
$$

ただし $j(r)=\min(1,\sum_u m_u(r)/T_0)$ です（跡の比は1以下でもあります）。$z\le j(r)$ なら $F_\eta(j(r))\ge j(r)$ で結論です。そうでなければ非負の両辺を二乗し

$$
(1+\eta)z^2-(2j+\eta)z+j^2\le0
$$

を得ます。大きい根が $F_\eta(j)$ です。従って $k/D\le\min(1,qF_\eta(j(r)))$。$Y=\sum_u\operatorname{im} B_{u,\mathbb C}$ とすれば各 $PA_u=0$ なので $j=0$ の同じ計算から $D-h\le DqF_\eta(0)$ も得られます。

$\eta=0$ なら $F_0(j)=j$。$\eta>0$ のとき、プライムは $\eta$ を固定した $j$ による微分とします。$R=\sqrt{\eta^2+4\eta j(1-j)}$ と書くと

$$
F_\eta'(j)=\frac{1+\eta(1-2j)/R}{1+\eta}\ge0,\qquad
F_\eta''(j)=-\frac{2\eta^2}{R^3}\le0.
$$

実際、$R'=2\eta(1-2j)/R$ なので、商の微分から

$$
F_\eta''(j)=-\frac{2\eta R^2+2\eta^2(1-2j)^2}{(1+\eta)R^3}.
$$

$R^2+\eta(1-2j)^2=\eta^2+\eta$ を代入すると上の二階微分になります。一階微分の非負性には $R\ge\eta$ と $|1-2j|\le1$ を用いました。従って $t\mapsto\min(1,qF_\eta(\min(1,t)))$ は $t\ge0$ で凹かつ非減少です。実際、凹関数の上からの定数切断は凹性を保ち、非減少な凹関数への凹関数の合成も凹性を保ちます。

$L=0$ なら全ての終域傾きが $s$ 以上です。$L>0$ では下端条件から

$$
s-\mu(C)\le\frac1D\sum_i(s-\lambda_i(C))_+
=\frac1D\int_0^L k(r)\,dr .
$$

各始域傾きが数えられる区間長は $\min(L,(s+h_u-\lambda_i(N_u))_+)$ です。

上の凹関数を $f(t)=\min(1,qF_\eta(\min(1,t)))$ と書きます。階段関数 $t(r)=\sum_u m_u(r)/T_0$ の一定区間の値を $t_i$、区間長を $Lw_i$ とすれば $w_i>0,\sum_i w_i=1$ です。

凹性の定義（$0\le a\le1$）

$$
af(t)+(1-a)f(t')\le f(at+(1-a)t')
$$

を使います。二項を重み $w_1/(w_1+w_2)$ と $w_2/(w_1+w_2)$ で合成し、重み $w_1+w_2$ の一項に置き換えると左辺は増加します。残りの項も順に合成すると

$$
L^{-1}\int_0^L f(t(r))\,dr
=\sum_i w_i f(t_i)
\le f\left(\sum_i w_i t_i\right).
$$

$\sum_i w_i t_i$ は始域の切断区間長の総和を $LT_0$ で割った値です。これを代入すると主張の上界が得られます。
<!-- proof-end -->

Paper 2 の定理2.1・系2.2のうち、この非圧縮・単位上限の場合を再構成しました。一般の重み付き圧縮や下端条件を外す双対次数の評価とは区別します。

## 4. 同じ格子で局所行列式を評価する

この節の行列式会計では、複素共役に対応する体の対合（恒等写像も可）を指定した数体を扱います。対合は二回適用すると恒等写像となる体の自己同型です。CM体ではCM共役、後の有理数体の計算例では恒等写像を用います。有限素点の対応はこの対合によるものです。局所素点 $w$ の付値を $\operatorname{ord}_w$、一様化元を $\pi_w$、正の規格化重みを $\ell_w$ とします。

共役素点を $\bar w$ と書き、$\ell_{\bar w}=\ell_w$ とします。

固定した大域の有理基底に対する局所格子基底の座標を列に並べた可逆な $D\times D$ 行列を $P_w$ とします。局所非退化行列 $G_w$ と大域的な非退化基準行列 $G_0$ も $D\times D$ とし、ほとんど全ての $w$ で $G_w=G_0$、$P_w$ は整可逆とします。

分母を払う正整数 $Q_{\rm den}$ を選んで

$$
M_w=Q_{\rm den}P_w^tG_wP_{\bar w}
$$

を整行列とします。共役側の成分は $w$ の局所体へ移してから掛けます。無限素点の正定値Hermitian計量行列を同じ大域基底で $X_\sigma$ とし、$\mathbb E_\sigma$ は全埋め込み（共役も別々）についての平均です。[局所次数付き積公式](../RHP41/index.md#prop-rhp41-product-formula) を数体の次数で割った規格化

$$
\ell_w=\frac{f_w\log p}{[F:\mathbb Q]}\quad(w\mid p),\qquad
\sum_w\ell_w\operatorname{ord}_w b=\mathbb E_\sigma\log|\sigma b|
$$

を用います。$f_w$ は剰余体次数です。行列式が非零なので付値は有限であり、$X_\sigma$ は正定値なので $\log\det X_\sigma$ が定義されます。

<a id="prop-rhp55-signed-local"></a>

<!-- formal-statement-start -->
> **命題（符号付き局所行列式会計）**
>
> 上の非退化行列と階数 $D$ の格子について
>
$$
J_w=\operatorname{ord}_w\det M_w,\quad
c_w=\operatorname{ord}_w\det(G_0G_w^{-1}),
$$
>
$$
a_\infty=\frac1D\mathbb E_\sigma
\log\frac{\det X_\sigma}{|\sigma(\det G_0)|}
$$
>
> とする。観測部分空間の階数 $h$ の飽和格子を基底の最初の $h$ 行に対応させる。その行部分の $\pi_w^l$ を法とする生成元数が $m_{wl}$ 以下（$1\le l\le n_w$）、かつ $c_w$ の行ごとの付値下界の総和が $T_w$ であるとする。すると
>
$$
J_w+c_w\ge\sum_{l=1}^{n_w}(h-m_{wl})_++T_w,
$$
>
$$
\frac1D\sum_w\ell_w(J_w+c_w)
=\log Q_{\rm den}-a_\infty-\mu(C).
$$
<!-- formal-statement-end -->

### 証明の見取り図

行部分のSmith指数を層ごとに数え、全行列式へ移します。基準行列との差には負の付値も許し、積公式により無限素点と同じ格子の平均傾きへ結びます。

<!-- proof-start -->
### 証明

飽和部分格子の商は局所DVR上で捩れがなく自由なので、その基底は全格子の基底へ延長できます。

行部分は階数 $h$ を持ち、[切断余長の層表示](../RHP15/index.md#prop-rhp15-length-layers)と同じSmith指数 $\nu_i\ge0$ で、法 $\pi_w^l$ の像の最小生成元数は $\#\{i:\nu_i<l\}$ です。従って

$$
\sum_i\nu_i\ge\sum_{l=1}^{n_w}\#\{i:\nu_i\ge l\}
\ge\sum_{l=1}^{n_w}(h-m_{wl})_+.
$$

整可逆な行・列変換で最初の $h$ 行をSmith形にし、各行から $\pi_w^{\nu_i}$ を括り出すと残りの全行列は整です。変換の行列式は単元なので $J_w\ge\sum_i\nu_i$ です。

$G_0G_w^{-1}$ についても、整可逆変換の後に各行の付値下界を括り出すと残りは整行列となります。負の下界でも同じ計算が成立するため $c_w\ge T_w$ です。

[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative)から

$$
J_w+c_w=D\operatorname{ord}_w Q_{\rm den}
+\operatorname{ord}_w\det G_0
+\operatorname{ord}_w\det P_w+\operatorname{ord}_{\bar w}\det P_{\bar w}.
$$

規格化重みで和を取り、共役で添字を入れ替えると最後の二項の和は $2\sum_w\ell_w\operatorname{ord}_w\det P_w$。一方、[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) を2倍して数体の次数と階数の積で割る規約では

$$
\mu(C)=\frac{-2\sum_w\ell_w\operatorname{ord}_w\det P_w
-\mathbb E_\sigma\log\det X_\sigma}{D}.
$$

この式と積公式を代入すれば主張の等式が得られます。
<!-- proof-end -->

$J_w\ge0$ ですが $c_w$ は負にもなります。局所利得の絶対値を足すだけでは第二の等式が失われます。Paper 2 の式(2.14)–(2.21)、命題5.4・補題6.1の接続です。

## 5. 整数像を作る費用を計上する

整数像条件は局所包含の形で確認します。全ての格子に共通の無限素点計量を使い、有限素点の変更は有限個とします。基準格子 $M^0_u$、実数 $z_{uw}$ について

$$
N_{u,w}\subseteq \pi_w^{-\lfloor z_{uw}\rfloor}M^0_{u,w}
$$

とし、$I_u^{\rm len}$ を右辺から $N_{u,w}$ への制限の正規化指数費用とします。$I_u$ という複素写像とは別の量です。

$$
I_u^{\rm len}=\frac2{d_u}\sum_w\ell_w
\operatorname{length}
(\pi_w^{-\lfloor z_{uw}\rfloor}M^0_{u,w}/N_{u,w}).
$$

Paper 2 の命題2.4では、局所指数の総和を $\Gamma+\mathcal L-E_u-R_u$ と記録します。ここで $\Gamma$ は利得、$\mathcal L$ は共通の規格化項、$E_u,R_u$ は補正項です。

すなわち $2\sum_w\ell_w\lfloor z_{uw}\rfloor=\Gamma+\mathcal L-E_u-R_u$ です。[指数による平均傾きの変化](../RHP53/index.md#thm-rhp53-index-slope)から

$$
\mu(N_u)=\mu(M^0_u)+\Gamma+\mathcal L-E_u-R_u-I_u^{\rm len}.
$$

局所の候補 $\Xi_{uw}$ があっても、実際に使うのは $\Xi'_{uw}=\Xi_{uw}\cap B_u^{-1}(\pi_w^{\lfloor z_{uw}\rfloor}C_w)$ とそのスカラー倍です。$\Xi'_{uw}=\Xi_{uw}$ を主張するなら像の包含を証明する必要があります。これを省くと指数費用を過小評価します。

重みを $d_u/d_W$ とする平均を $\langle\cdot\rangle$、正の尺度を $\mathcal B$ とします。

$A,g,m,P_T,b_t$ はその点で選んだ会計パラメータ、$T_u>0$ とし、

$$
K_0=\Gamma+\mathcal L-mAg+AP_T,\quad
s=K_0-b_t,\quad h_u=b_t-A\log T_u,
$$

$$
b'_u=E_u-mAg+A(P_T-\log T_u)
$$

と置きます。$U_u\ge\mu_{\max}(M^0_u)$ なら、格子包含から $\lambda_i(N_u)+A\log T_u\le K_0+U_u-b'_u-R_u$ です。理由は、任意の部分格子の次数が同じ部分空間上の大きい格子の次数以下であり、スカラー倍で全傾きが同じ量だけ移動するためです。

ここでは $z_i=\lambda_i(N_u)+A\log T_u$、実数の上界を $V_u=K_0+U_u-b'_u-R_u$ と書きます（第3節の部分空間 $V_u$ とは別です）。$z_i\le V_u$ より $(K_0-z_i)_+\le\max(K_0,V_u)-z_i$。また $s+h_u=K_0-A\log T_u$ です。平均傾きの等式から

$$
\frac1{d_u}\sum_i z_i=K_0+\mu(M_u^0)-b'_u-R_u-I_u^{\rm len}.
$$

従って平均した欠損は

$$
\max(0,U_u-b'_u-R_u)-\mu(M_u^0)+b'_u+R_u+I_u^{\rm len}
$$

以下です。ここで $\max(0,a-b)+b=\max(a,b)$ を使うと

$$
\frac1{d_u}\sum_i(s+h_u-\lambda_i(N_u))_+
\le J_u,
$$

$$
J_u=I_u^{\rm len}-\mu(M^0_u)+\max(U_u,b'_u+R_u).
$$

従って次の尺度条件

$$
\langle J_u\rangle\le J\mathcal B,\quad
\mu_{\min}(C)\ge s-H\mathcal B,\quad
H>0,\quad q_{\rm dim}\ge D'/D
$$

が成り立つなら[傾き移送](#thm-rhp55-cap-transfer)を $L=H\mathcal B$ として適用でき、

$$
s-\mu(C)\le\mathcal B D_{\rm fil},\qquad
D_{\rm fil}=H\min(1,q_{\rm dim}F_\eta(\min(1,J/(\chi H)))).
$$

## 6. 七つの会計項を結ぶ

Paper 2 の命題7.8では、素数和を $S$、主項を $\mathcal M=H_\Omega+mAg-AP_T$、$Z_G=\langle\mu(N_u)+A\log T_u\rangle$ と置きます。$M_u$ は元の係数格子です。

| 項 | 式 |
| --- | --- |
| $E_1$ | $S-\Gamma$ |
| $E_2$ | $\langle\mu(M_u)-\mu(M_u^0)+I_u^{\rm len}+R_u\rangle$ |
| $E_3$ | $Z_G-b_t-\mu(C)$ |
| $E_4$ | $\mu(C)+b_t-H_\Omega-\mathcal L$ |
| $E_5$ | $\langle E_u\rangle-mAg$ |
| $E_6$ | $A(P_T-\langle\log T_u\rangle)$ |
| $E_7$ | $-\langle\mu(M_u)\rangle$ |

指数の等式から

$$
Z_G=\langle\mu(M_u^0)-E_u-R_u-I_u^{\rm len}+A\log T_u\rangle+\Gamma+\mathcal L.
$$

表の $E_2,E_7$ を足すと $\mu(M_u)$ が相殺され、さらに $E_5,E_6$ を足した結果は

$$
\langle-\mu(M_u^0)+I_u^{\rm len}+R_u+E_u-A\log T_u\rangle-mAg+AP_T
=K_0-Z_G.
$$

$E_3$ を足せば $s-\mu(C)$。さらに $E_1+E_4$ を足せば

$$
S-\mathcal M=E_1+(s-\mu(C))+E_4=\sum_{i=1}^7 E_i.
$$

特に七項が個々に非負であることは要求しません。必要なのは同じデータでの符号を保った会計です。

<a id="thm-rhp55-node-budget"></a>

<!-- formal-statement-start -->
> **定理（同一周期データによる一シフト予算）**
>
> 上の会計恒等式、[傾き移送](#thm-rhp55-cap-transfer)と[局所行列式会計](#prop-rhp55-signed-local)の仮定を同じ格子・写像・シフトで満たすとする。$\Delta=q_{\rm dim}\eta/(1+\eta)$ とし、有限な素数集合 $\mathcal P$ は $G_w\ne G_0$ となる素点の下の素数を全て含むとする。各 $p\in\mathcal P$ で
>
$$
\mathcal B l_p\le\sum_{w\mid p}\ell_w
\sum_{l=1}^{n_w}(1-\Delta-m_{wl}/D)_+,\qquad
\mathcal B t_p\le D^{-1}\sum_{w\mid p}\ell_wT_w
$$
>
> とする。さらに $E_1\le R\mathcal B$、
> $b_t\le H_\Omega+L_f+A_\infty\mathcal B$、
> $L_f-\mathcal L\le P_f\mathcal B$、
> $\log Q_{\rm den}\le Q_0\mathcal B$、
> $a_\infty\ge V_\infty\mathcal B$ なら
>
$$
\frac{S-\mathcal M}{\mathcal B}
\le R+D_{\rm fil}+A_\infty+P_f+Q_0
-V_\infty-\sum_{p\in\mathcal P}(l_p+t_p).
$$
<!-- formal-statement-end -->

### 証明の見取り図

観測階数の下界を局所の行数へ入れ、傾きと局所利得を別の格子へ取り替えずに代入します。

<!-- proof-start -->
### 証明

[傾き移送](#thm-rhp55-cap-transfer)で $h/D\ge1-\Delta$ です。[局所行列式会計](#prop-rhp55-signed-local)に入れて $D$ で割れば

$$
D^{-1}\sum_w\ell_w(J_w+c_w)
\ge\mathcal B\sum_{p\in\mathcal P}(l_p+t_p).
$$

集合外では $c_w=0,J_w\ge0$ なので和を落としても下界です。行列式会計の等式から $\mu(C)=\log Q_{\rm den}-a_\infty-D^{-1}\sum_w\ell_w(J_w+c_w)$。従って

$$
E_4\le (A_\infty+P_f+Q_0-V_\infty
-\sum_{p\in\mathcal P}(l_p+t_p))\mathcal B .
$$

$s-\mu(C)\le D_{\rm fil}\mathcal B$ と $E_1\le R\mathcal B$ を足し、正の $\mathcal B$ で割れば結論です。
<!-- proof-end -->

## 7. 一つの点から一様な算術仮説へ

Paper 2 の仮説7.9は、上の数値条件を満たす実際のtheta族を一様に供給する要求です。

任意に小さい $0<\varepsilon<1/52$ について、窓を選ぶ前に定数 $J_{\rm win}\ge3/2,K_{\rm mesh}>0,0<\kappa<1,x_*>1,0<\delta<1,C_0\ge1$ と $x\ge x_*$ の関数群を選びます。

式(7.54)は、予算右辺が $x^{5\varepsilon}$ 以下であることに加え、

$$
\delta\le\chi,\quad q_{\rm dim}\le C_0,\quad
\Delta\le1-\delta,\quad D_{\rm fil}\le(1-\delta)H,
$$

$$
R\le(1-\delta)x^{5\varepsilon},\quad
J\le C_0x^{5\varepsilon},\quad
\max(A_\infty,Q_0)\le C_0x^\varepsilon
$$

を要求します。$Y$ を任意に大きく取り、$[Y,Y^{3/2}]$ を含む許容窓 $[U,U^{J_{\rm win}}]$ で素数対 $q,d$ を一組選びます。

両端を含む疎メッシュの全点に対して、各点で同じ一シフト・非空な語族の実際のtheta liftを選びます。

必要な構成は、局所利得・補正係数、終端の整数像（指数の全費用を含む）、Bessel因子分解とGram評価、高さ、局所の符号付き行列式下界です。点ごとの異なるシフトは許されますが、同じ点のこれらの評価を異なるデータから集めることはできません。[同一許容データの結合](../RHP35/index.md#prop-rhp35-uniform-conjunction)が必要です。

定理7.10（pp.54–55）は仮説7.9から上の一シフト予算を全メッシュ点で供給し、Paper 1 の仮説6.1へ帰着します。従って[RHP50の一シフト判定](../RHP50/index.md#thm-rhp50-conditional-rh)で RH が従います。仮説7.9そのものはこの論文では未証明です。特に補正係数の構成、式(7.35)の像の利得、式(7.48)の終端包含と、全評価の同時性が必要です。

## 8. 原典の読み方

2026年12月17日固定版の番号付き結果の範囲です。一般形の全てを本講で再証明したという意味ではありません。

| 原典の番号 | 役割 |
| --- | --- |
| 2.1–2.6（pp.10–15） | 移送、モーメント、源格子、節点と算術判定 |
| 3.1–3.4、4.1–4.4（pp.16–24） | スペクトル・閾値・双対次数の比較 |
| 5.1–5.5、6.1、6.2、6.4（pp.26–34） | 局所行列式、生成元、符号付き会計（6.3は証明の節） |
| 7.1–7.8（pp.36–50） | パラメータ、周期、素数冪、源指数、七項 |
| 仮説7.9・定理7.10（pp.54–55） | 一様存在から算術判定への条件付き含意 |
| 例8.1–8.4、A.1–A.4、B.1–B.5 | 例、補足、形式化との対応 |

付録Bの形式化は単位上限・非圧縮の跡の評価と下端条件を持つ場合を扱います。そこで述べられる命題の型と実際のtheta族を作る証明は異なります。次講で会計の別経路と残る責務を比較します。

## 9. 演習

<a id="ex-rhp55-a1"></a>
### RHP55-A1 切断と二次モーメント
- Level: A

$A=\operatorname{diag}(2,1/2)$、$D'=2$ の $Z,T$ と最小の $\eta$ を求めてください。

<!-- solution-start -->
[単位上限付き周期作用素](#def-rhp55-unit-cap)より $Z=\operatorname{diag}(1,1/4),T=5/4$。$\operatorname{tr}Z^2=17/16$ なので $D'\operatorname{tr}Z^2/T^2=34/25$。必要な $\eta$ は $34/25-1=9/25$ 以上です。
<!-- solution-end -->

<a id="ex-rhp55-a2"></a>
### RHP55-A2 観測階数
- Level: A

$D=8,D'=10,\eta=1/4$ の観測階数下界を求めてください。

<!-- solution-start -->
[傾き移送](#thm-rhp55-cap-transfer)より $q=5/4,\ F_\eta(0)=1/5,\ \Delta=1/4$。従って $h\ge8(1-1/4)=6$ です。
<!-- solution-end -->

<a id="ex-rhp55-a3"></a>
### RHP55-A3 局所の層
- Level: A

$h=2$、Smith指数が $(1,3)$ のとき $n_w=3$ までの最小生成元数と付値下界を計算してください。

<!-- solution-start -->
指数が $l$ 未満である個数は $l=1,2,3$ の順に $0,1,1$。従って[局所行列式会計](#prop-rhp55-signed-local)の非負部分の和は $2+1+1=4$。指数の和も $1+3=4$ です。
<!-- solution-end -->

<a id="ex-rhp55-a4"></a>
### RHP55-A4 整数像
- Level: A

$O=\mathbb Z[i]$ として $O^2$ から $O^2$ への有理写像 $\operatorname{diag}(1/3,1)$ の全整数像部分格子と平均傾きの費用を標準計量で求めてください。

<!-- solution-start -->
第一座標が3の倍数である必要十分条件から $3O\oplus O$。整数格子としての指数は9で、数体次数2、階数2なので[RHP53の指数による平均傾きの変化](../RHP53/index.md#thm-rhp53-index-slope)より費用は $2\log9/(2\cdot2)=\log3$ です。
<!-- solution-end -->

<a id="ex-rhp55-b1"></a>
### RHP55-B1 切断積分
- Level: B

高さを引いた二つの始域傾き列が $(s-2,s+1),(s,s-1)$、$L=3,\chi=1,\eta=0,D'=D$ であるとします。移送の上界を求めてください。

<!-- solution-start -->
切断区間での各寄与は $2,0,0,1$、合計3。$d_W=4$ なので $j_*=3/(3\cdot4)=1/4$。[傾き移送](#thm-rhp55-cap-transfer)で $F_0(j_*)=1/4$、従って上界は $3/4$ です。
<!-- solution-end -->

<a id="ex-rhp55-b2"></a>
### RHP55-B2 負の局所補正
- Level: B

$\mathbb Q$ 上で $D=2,P_p=\operatorname{diag}(p,1),G_0=I,G_p=\operatorname{diag}(p^{-1},p^2),Q_{\rm den}=1,X_\infty=I$ とします。他の素点で $P_w=G_w=I$ として、符号付き会計を検算してください。

<!-- solution-start -->
共役は恒等、$M_p=P_p^tG_pP_p=\operatorname{diag}(p,p^2)$ なので $J_p=3$。

$G_0G_p^{-1}=\operatorname{diag}(p,p^{-2})$ なので $c_p=-1$。

$\ell_p=\log p$、$\mu(C)=-2\log p/2=-\log p$、$a_\infty=0$。よって左辺 $(3-1)\log p/2=\log p$ と右辺 $0-0-(-\log p)$ が一致します。絶対値に置換すると $2\log p$ となり誤りです。
<!-- solution-end -->

<a id="ex-rhp55-b3"></a>
### RHP55-B3 七項の相殺
- Level: B

$K_0=10,b_t=3,Z_G=9,\mu(C)=5,E_1=2,E_4=-1$ のとき、$E_3$、$E_2+E_5+E_6+E_7$、$S-\mathcal M$ を求めてください。

<!-- solution-start -->
$E_3=9-3-5=1$。指数等式から四項の和は $10-9=1$、五項の和は2。$s=10-3=7$ なので $s-\mu(C)=7-5=2$ と一致します。従って $S-\mathcal M=2+2-1=3$ です。
<!-- solution-end -->

<a id="ex-rhp55-c1"></a>
### RHP55-C1 同時予算の感度
- Level: C

$q_{\rm dim}=\chi=1,\eta=0,H=4,J=1$、$R=2,A_\infty=1,P_f=Q_0=1/2,V_\infty=1/4,\sum(l_p+t_p)=3/4$ とします。$x^{5\varepsilon}=5$ の点で予算を検算し、源指数費用が全ての語で $2\mathcal B$ 増えて $J=3$ となった場合と比較してください。他の数値は同じと仮定します。

<!-- solution-start -->
初めは $j=1/4,F_0(j)=j,D_{\rm fil}=4/4=1$。[一シフト予算](#thm-rhp55-node-budget)の右辺は $2+1+1+1/2+1/2-1/4-3/4=4$ で5以下です。指数費用増加後は $j=3/4,D_{\rm fil}=3$、右辺6となりこの上界では5を保証できません。これは数値予算の感度であり、実際に他の条件を固定して格子を変えられるという主張ではありません。また一つの点での成功は仮説7.9に必要な任意に大きい窓の全点での成功とは異なります。
<!-- solution-end -->

## 10. 次講

RHP56では、別の全区間評価を使う費用上界と量化順を検算し、条件付き経路が閉じることと残る算術的存在責務を区別します。
