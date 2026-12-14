# AQG21 簡約シンプレクティック形式

[AQG12の面積制約](../AQG12/index.md#thm-aqg12-radius-integral)と[AQG13の接続制約](../AQG13/index.md#thm-aqg13-connection-ivp)によって、形状と交差面データから光的初期面の面積・接続を順に復元できます。[AQG20の角形式](../AQG20/index.md#prop-aqg20-area-boost-form)では、面積と法線ブーストの共役性を求めました。今回はこれらを組み合わせます。

形状を変えると、制約を満たすため面積や接続も変わります。したがって形状だけを独立変数にしても、元の形式に現れる面積の変分を零にはできません。また制約を解いた後にも、同じ物理的データの異なる表示が残ることがあります。制約面への引き戻しと、零方向による商という二段階を区別することが本講の目的です。

## 1. 制約を解いた変数で変分する

時空の計量符号は $(-,+,+,+)$、光速は1、$\kappa_G=8\pi G_N>0$ とします。

以下では場の外微分を $\mathbb d$、時空の外微分を $d$ と区別します。有限パラメータ族上では $\mathbb d$ はパラメータ座標についての[外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)です。接方向 $\delta$ に対し $\delta f=\mathbb df(\delta)$ と書きます。

2形式は二つの接方向を取る交代的な[双線形形式](../../../基礎科目/LA/LA3E/index.md#def-la3e-bilinear-form)であり、外微分が零なら閉形式です。固定のコンパクトな光的切片 $H$ とその角を取り、滑らかな許容解族を考えます。

[AQG16のPalatiniポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)と[AQG19の拡張ポテンシャル](../AQG19/index.md#def-aqg19-extended-potential)で使った内部添字の縮約を採用します。独立な初期データを $x=(x^1,\ldots,x^m)$ とし、制約を解いて四脚・接続・角の参照枠を復元する滑らかな写像を $F(x)$ とします。有限次元の滑らかなパラメータ族で計算し、無限次元の全解空間の滑らかさは別に考えます。

場の1形式 $\Theta$ は各許容変分に線形に値を割り当てるポテンシャルです。復元写像の微分 $dF$ は、パラメータ方向 $W$ を復元した場の変分へ送ります（ここで $dF$ は写像の微分であり時空の外微分ではありません）。[形式の引き戻し](../../../幾何系/GEO/GEO7/index.md#def-geo7-pullback-form)とは、例えば $(F^*\Theta)(W)=\Theta(dF(W))$ として元の形式をパラメータ側の形式にする操作です。2形式にも両引数に同じ操作を行います。

例えば制約 $y=x^2$ があるとき、許容変分は $\delta y=2x\delta x$ です。$y$ が独立変数でなくなることと、$y$ の変分が零になることは別です。一般にもこの連鎖律が働きます。

<a id="prop-aqg21-constraint-pullback"></a>

<!-- formal-statement-start -->
> **命題（光的制約を解いた族への形式の引き戻し）**
> 固定の切片と角を持つ滑らかなPalatini許容解族を $F:U\to\mathcal F$ とし、$U$ は有限次元座標領域、$\mathcal F$ は許容場の集合とする。$\Theta$ は[AQG19のLorentzエッジ拡張ポテンシャル](../AQG19/index.md#def-aqg19-extended-potential)であり、$\Omega=\mathbb d\Theta$ とする。制約解の代入後のポテンシャルと2形式は

$$
\Theta_U=F^*\Theta,\qquad
\Omega_U=\mathbb d\Theta_U=F^*\Omega.
$$

> 接方向 $W,V$ に対して $\Omega_U(W,V)=\Omega(dF(W),dF(V))$ である。特に $\Omega_U$ は閉形式である。
<!-- formal-statement-end -->

### 証明の見取り図

復元した場の変分を連鎖律で求めます。ポテンシャルを微分すると復元写像の二階微分が二つ現れますが、反対称化で相殺します。

<!-- proof-start -->
### 証明

局所成分で $\Theta=\Theta_I(\phi)\mathbb d\phi^I$ と略記します。$\phi^I$ は復元前の場の成分、$I,J$ はその成分添字、$i,j$ はパラメータ座標の添字です。反復添字は和を表し、$\partial_i=\partial/\partial x^i$、$\partial_J$ は場の成分 $\phi^J$ に関する微分です。場の成分に連続添字がある場合は固定のコンパクト領域上の積分を含む記法とし、以下の微分は滑らかな有限パラメータ族に沿って実行します。引き戻しの係数は

$$
(\Theta_U)_i=\Theta_I(F)\partial_i F^I.
$$

よって

$$
\begin{aligned}
\partial_i(\Theta_U)_j-\partial_j(\Theta_U)_i
&=(\partial_J\Theta_I)(F)
  (\partial_i F^J\partial_j F^I-\partial_j F^J\partial_i F^I)\\
&\quad+\Theta_I(F)(\partial_i\partial_j F^I-\partial_j\partial_i F^I).
\end{aligned}
$$

第2行は滑らかさにより零です。第1行は $\Omega$ に $dF(\partial_i),dF(\partial_j)$ を入れた値です。双線形性によって任意の接方向にも成り立ちます。閉性は[外微分の二乗が零](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero)であること、すなわち $\mathbb d^2\Theta_U=0$ から従います。これは有限パラメータ領域での[引き戻しと外微分の可換性](../../../幾何系/GEO/GEO7/index.md#thm-geo7-pullback-commutes-d)の成分計算でもあります。
<!-- proof-end -->

例えば $\Theta=y\mathbb dz$、$F(x,z)=(x,x^2,z)$ なら $\Theta_U=x^2\mathbb dz$、$\Omega_U=2x\mathbb dx\wedge\mathbb dz$ です。元の $\Omega=\mathbb dy\wedge\mathbb dz$ に $\mathbb dy=2x\mathbb dx$ を入れても一致します。$x=0$ ではこの形式の階数が落ちるので、制約面が滑らかであることだけでは非退化性を保証できません。

実際の光的制約では[AQG12の面積・形状分解](../AQG12/index.md#thm-aqg12-radius-integral)で用いた切断面計量 $q=\rho^2h$ を使います。$\rho>0$ は面積半径密度、$h$ は形状計量、$\det h=b_0^2$、$b_0$ は固定基準密度です。積の微分から

$$
\delta q=2\rho\,\delta\rho\,h+\rho^2\delta h.
$$

[AQG12の面積制約の積分初期値解](../AQG12/index.md#thm-aqg12-radius-integral)を微分して $\delta\rho$ を求め、[AQG13の逐次積分](../AQG13/index.md#thm-aqg13-connection-ivp)で復元した接続も微分します。その結果を[AQG16の流の成分公式](../AQG16/index.md#prop-aqg16-palatini-current)に代入するのが四脚表示での計算手順です。

## 2. 光線のパラメータを変えると制約項が現れる

研究論文 Chandrasekaran, [An algebraic quantization of gravity from the null cone, v1](https://arxiv.org/html/2611.34924v1) の付録A.3、式(A.30)–(A.32)を、一つの光線について計算します。角座標を固定し、角の基準面積要素で割った密度を $r=\rho^2>0$ とします。全角積分では以下の式に基準面積要素と各面の向きを掛けます。

形状計量 $h$ は固定した角座標の接基底で表した2行2列の正定値対称行列です。行列式を $b_0^2$ に固定すると、$\sqrt{\det q}=\rho^2 b_0$ なので、面積を変えずに形状だけを動かす方向が残ります。

対称行列の独立成分は3個であり、正値領域では行列式の微分が零写像ではないため、固定行列式の条件は独立な1条件です。例えば $h_{11}>0$ なら $h_{22}=(b_0^2+h_{12}^2)/h_{11}$ と復元できます。

その局所座標を $z^\alpha$（$\alpha=1,2$）とし、形状の変化の内積を $g_{\alpha\beta}(z)$ と書きます。規格化は、$H_\alpha=\partial h/\partial z^\alpha$ として

$$
g_{\alpha\beta}=\tfrac12\operatorname{tr}(h^{-1}H_\alpha h^{-1}H_\beta)
$$

です。$\operatorname{tr}$ は行列の対角成分の和、上下の形状添字の反復は総和です。座標接方向 $w=(w^1,w^2)$ に対し $K=\sum_\alpha w^\alpha H_\alpha$ は形状行列の変分を表します。正定値行列 $h$ の正定値平方根の逆を $h^{-1/2}$ と書き、$S=h^{-1/2}Kh^{-1/2}$ とすると、$K$ が対称なので $S$ も対称です。跡の巡回性より

$$
g_{\alpha\beta}w^\alpha w^\beta
=\tfrac12\operatorname{tr}(S^2)
=\tfrac12\sum_{i,j=1}^2 S_{ij}^2.
$$

$w\ne0$ なら局所座標の微分の単射性から $K\ne0$ であり、$h^{-1/2}$ は可逆なので $S\ne0$ です。従ってこの内積は正定値です。例えば $b_0=1$ として $h=\operatorname{diag}(e^z,e^{-z})$ と置くと、対称性、正の対角成分、行列式1の三条件を満たします。$h^{-1}\partial_z h=\operatorname{diag}(1,-1)$ なので、この一方向への制限では $g_{zz}=(1^2+(-1)^2)/2=1$ です。

光線のパラメータを $v$ とし、この節のプライムは角ラベルを固定した $d/dv$ を表します。非アフィン性 $k_v$ は光線の接方向 $\partial_v$ が平行移動からずれる係数で、$\nabla_{\partial_v}\partial_v=k_v\partial_v$ と定めます。ここで $\nabla$ は時空計量のLevi-Civita接続です。$k_v=0$ ならアフィン媒介です。$\mu=k_v+r'/(2r)$ と置きます。論文の $8\pi G_N$ を本講の $\kappa_G$ と書けば、式(A.30)の内側のポテンシャルと制約は

$$
\Theta_0=\frac1{\kappa_G}\int
  \left(-\mu\,\mathbb dr+\frac r2 g_{\alpha\beta}z'^\alpha\mathbb dz^\beta\right)dv,
$$

$$
C_v=r''-\mu r'+\frac r2g_{\alpha\beta}z'^\alpha z'^\beta=0.
$$

ここではこの境界ポテンシャルを論文から引用し、固定した光線ラベル・向きでその後の変形を検算します。動く角と法線の全ポテンシャルは式(A.14)等の追加項を要します。$\Theta_\partial$ は別に保持する角寄与です。

特にアフィン媒介の場合を $v=u$ と書き直します。この段落のプライムは $d/du$ です。$k_u=0$ より $\mu=r'/(2r)$ であり、$r=\rho^2$ を微分すると

$$
r'=2\rho\rho',\qquad r''=2(\rho')^2+2\rho\rho'',
\qquad r''-\frac{(r')^2}{2r}=2\rho\rho''.
$$

また連鎖律で $h'=\sum_\alpha H_\alpha z'^\alpha$ となります。[AQG12の形状縮約](../AQG12/index.md#thm-aqg12-radius-integral)で用いた $D_u=h^{AC}h^{BD}h'_{AB}h'_{CD}$ は $h'$ の対称性により $\operatorname{tr}(h^{-1}h'h^{-1}h')$ に等しいので、

$$
g_{\alpha\beta}z'^\alpha z'^\beta=D_u/2.
$$

従って $C_u=2\rho\rho''+\rho^2D_u/4$ となり、$\rho>0$ なので $C_u=0$ を $2\rho$ で割ると $\rho''+D_u\rho/8=0$ に戻ります。以下では再び $v$ 微分をプライムとします。

<a id="prop-aqg21-reparametrized-potential"></a>

<!-- formal-statement-start -->
> **命題（光的制約項と再媒介後のポテンシャル）**
> 固定区間の滑らかなデータ $r>0,z,\mu$ について上記の $\Theta_0,C_v$ を取る。$V(v)$ は $V'>0$ かつ $\mu=(\log V')'$ を満たす滑らかなパラメータとし、$r(v)=R(V(v)),\,z(v)=Z(V(v))$ とする。ドットを $d/dV$ とし、$\mathbb d_V$ は新しい媒介 $V$ を固定した場の変分とする。$[f]_\partial=f(v_{\rm end})-f(v_{\rm start})$ は固定 $v$ 区間の終端値と始端値の差を表す。このとき

$$
C_v=(V')^2(\ddot R+\tfrac12 Rg_{\alpha\beta}\dot Z^\alpha\dot Z^\beta).
$$

> またポテンシャルは完全変分を除いて

$$
\begin{aligned}
\Theta_0
&=\frac1{\kappa_G}\int \frac{C_v}{V'}\mathbb d V\,dv\\
&\quad+\frac1{2\kappa_G}\int Rg_{\alpha\beta}\dot Z^\alpha\mathbb d_V Z^\beta\,dV\\
&\quad+\frac1{\kappa_G}
 [r\,\mathbb d\log V'-(r'/V')\mathbb d V]_{\partial}
\end{aligned}
$$

> となる。$C_v=0$ に制限すると第1項は消えるが、端点項は一般には残る。
<!-- formal-statement-end -->

### 証明の見取り図

$V$ を変える変分と、$V$ を固定して形状を変える変分を分けます。面積項を二回部分積分すると、$\mathbb dV$ の係数が制約そのものになります。

<!-- proof-start -->
### 証明

$\mu$ が滑らかなら $V'=c\exp(\int_{v_0}^v\mu(t)dt)>0$（$c>0$）を積分して $V$ を作れます。連鎖律から

$$
r'=V'\dot R,\qquad
r''=(V')^2\ddot R+V''\dot R,\qquad
z'^\alpha=V'\dot Z^\alpha.
$$

$\mu=V''/V'$ を代入すると $V''\dot R$ が相殺して制約の式を得ます。

ポテンシャルに加えても2形式を変えない項を完全変分と呼びます。[外微分の二乗が零](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero)なので、外微分をもう一度取れば消える完全変分 $-\mathbb d\int\mu r\,dv/\kappa_G$ を分離します。残る面積項は $r\mathbb d\mu$ であり、

$$
\mathbb d\mu=(\mathbb dV'/V')'
$$

です。固定 $v$ で微分を交換し、二回部分積分すると

$$
\begin{aligned}
\int r\mathbb d\mu\,dv
&=[r\mathbb d\log V']_\partial-\int(r'/V')(\mathbb dV)'\,dv\\
&=[r\mathbb d\log V'-(r'/V')\mathbb dV]_\partial
+\int (r'/V')'\mathbb dV\,dv.
\end{aligned}
$$

一方、$z(v)=Z(V(v))$ の変分は $\mathbb dz^\beta=\mathbb d_V Z^\beta+\dot Z^\beta\mathbb dV$ です。形状項のうち $\mathbb dV$ に比例する係数は $r V'g_{\alpha\beta}\dot Z^\alpha\dot Z^\beta/2$ になります。面積項の係数と合わせると

$$
(r'/V')'+\tfrac r2 V'g_{\alpha\beta}\dot Z^\alpha\dot Z^\beta
=\frac{C_v}{V'}.
$$

残る形状項を $dV=V'dv$ で積分変数変換すれば結論です。端点が場によって動く場合にもこの等式は各場で成立しますが、その外微分では動く積分端点の変分も必要です。
<!-- proof-end -->

例えば $v$ がアフィン媒介なら $\mu=\rho'/\rho$ です。従って $V'=c\rho$ であり、$\rho>0$ の区間に限ってこの媒介変換が正則です。$C_v=0$ は媒介変分の内側の係数を消します。しかし端点では $V$ と $V'$ の変分が電荷に寄与し得ます。端点変分を零にする条件を置く場合と、角の自由度として残す場合を混同しないことが重要です。

## 3. 面積の従属変分を求める

ここからは $V\in[0,L]$ の両端を固定し、$\mathbb d$ を固定 $V$ の変分とします。ドットは引き続き $V$ 微分です。

$$
a(V)=g_{\alpha\beta}\dot Z^\alpha\dot Z^\beta/2\ge0
$$

とおけば[再媒介後の制約](#prop-aqg21-reparametrized-potential)は $\ddot R+aR=0$ です。

変分方向 $U$ に対し $\delta_U R$ は固定 $V$ での方向微分です。

応答の積分核 $G(V,s)$ は時刻 $s$ の強制項が時刻 $V$ に及ぼす応答を表す関数で、後で扱う2形式の零方向の核とは別の概念です。形状を変えれば係数 $a$ が変わるので、面積の変分は非斉次方程式を満たします。

<a id="prop-aqg21-area-response"></a>

<!-- formal-statement-start -->
> **命題（光的面積制約の線形応答）**
> 固定区間 $[0,L]$ 上で滑らかな正値解 $R$ が $\ddot R+aR=0$ を満たすとする。滑らかな許容変分を $U$ とし、$X=\delta_U R$、$b=\delta_U a$、$X(0)=x_0$、$\dot X(0)=x_1$ と置く。このとき $\ddot X+aX=-Rb$ であり、

$$
\begin{aligned}
G(V,s)&=R(V)R(s)\int_s^V\frac{dt}{R(t)^2},\\
X(V)&=\frac{x_0}{R(0)}R(V)
+\left(x_1-\frac{x_0\dot R(0)}{R(0)}\right)G(V,0)\\
&\quad-\int_0^V G(V,s)R(s)b(s)\,ds
\end{aligned}
$$

> となる。特に初期面積とその勾配を固定すると積分項だけが残る。
<!-- formal-statement-end -->

### 証明の見取り図

面積方程式の正値解を一つ知っているので、それを使って初期値が零・初期勾配が1となる第二解を作れます。それを各時刻の強制項に重ね合わせます。

<!-- proof-start -->
### 証明

制約を微分して $\ddot X+aX=-Rb$ を得ます。積分の中を $I(V,s)=\int_s^V R(t)^{-2}dt$ と書くと

$$
\partial_V G=\dot R(V)R(s)I(V,s)+R(s)/R(V).
$$

再び微分すると $\dot R(V)R(s)/R(V)^2$ と $-R(s)\dot R(V)/R(V)^2$ が相殺し、$\partial_V^2G=-a(V)G$ です。また $G(s,s)=0,\partial_VG(s,s)=1$ です。

$Y=-\int_0^V G(V,s)R(s)b(s)ds$ と置きます。上端の $G(V,V)=0$ から一階微分は積分の内部微分のみです。二階微分では上端から $-R(V)b(V)$ が出るので

$$
\ddot Y=-R(V)b(V)-a(V)Y.
$$

$Y(0)=\dot Y(0)=0$ です。命題の最初の二項は斉次解で、$V=0$ の値は $x_0$、微分は $x_0\dot R(0)/R(0)+x_1-x_0\dot R(0)/R(0)=x_1$ になります。一意性も確かめます。二つの解の差 $E$ は $\ddot E+aE=0$、$E(0)=\dot E(0)=0$ を満たします。既知の正値解 $R$ を用いると

$$
\frac{d}{dV}(R\dot E-\dot R E)=R\ddot E-\ddot R E=0.
$$

初期値から括弧内は常に零であり、$d(E/R)/dV=(R\dot E-\dot R E)/R^2=0$ です。$E(0)/R(0)=0$ なので $E=0$。ここでは正値解 $R$ が区間全体にある仮定を使いました。
<!-- proof-end -->

式(A.33)の核は、ここで $R=\rho^2$ とした $G$ です。例として前節の一方向の形状 $Z=cV$、$g_{zz}=1$ を取ります。$R(0)=R_0>0,\dot R(0)=0$ なら

$$
R(V)=R_0\cos(cV/\sqrt2).
$$

$|c|L/\sqrt2<\pi/2$ で正値です。$c$ を変えると

$$
\partial_c R=-R_0(V/\sqrt2)\sin(cV/\sqrt2).
$$

一般に零ではありません。形状変分 $\delta Z=V\delta c$ は面積変分を誘起します。一方 $c=0$ では一次変分が零でも、二次変分は $-R_0 V^2/2$ です。背景で一次項が消えることと、面積を全ての場で固定することは異なります。

## 4. 放射部分と面積の混合項

前節で面積変分を計算できるようになりました。これをポテンシャルの外微分に戻します。[再媒介後のポテンシャル](#prop-aqg21-reparametrized-potential)から、固定端点での形状部分は

$$
\Theta_{\rm rad}(\delta)=\frac1{2\kappa_G}\int_0^L R\,g(\dot Z,\delta Z)dV.
$$

$g(X,Y)=g_{\alpha\beta}X^\alpha Y^\beta$ と略記します。ここで $\nabla$ は時空の接続ではなく、形状座標の正定値計量 $g$ に対応する[Levi-Civita接続](../../../幾何系/GEO/GEO13/index.md#def-geo13-levi-civita)です。曲線に沿う接ベクトル場 $U(V)$ の[共変微分](../../../幾何系/GEO/GEO13/index.md#def-geo13-curve-covariant-derivative)は

$$
\nabla_V U^\alpha=\dot U^\alpha+\Gamma^\alpha_{\beta\gamma}\dot Z^\beta U^\gamma
$$

と書きます。ここで $\Gamma$ は $g$ の接続係数であり、角のブースト角ではありません。計量両立性は内積の微分を二つの共変微分に分けられること、捩率零は交換するパラメータ方向で混合微分が交換することを意味します（[Levi-Civita接続の計量両立性と捩率零](../../../幾何系/GEO/GEO13/index.md#thm-geo13-levi-civita-existence)）。

<a id="prop-aqg21-radiative-pullback"></a>

<!-- formal-statement-start -->
> **命題（面積応答を含む放射2形式）**
> 固定 $V$ 区間の形状曲線 $Z$ と正値制約解 $R$ の滑らかな族について、二つの変分を次のように表す。

$$
U=\delta_1Z,\quad W=\delta_2Z,\quad
X_U=\delta_1 R,\quad X_W=\delta_2 R.
$$

> $\Theta_{\rm rad}$ の外微分は

$$
\begin{aligned}
2\kappa_G\Omega_{\rm rad}(\delta_1,\delta_2)
=\int_0^L\{&
X_U g(\dot Z,W)-X_W g(\dot Z,U)\\
&+R[g(\nabla_V U,W)-g(\nabla_V W,U)]\}\,dV.
\end{aligned}
$$

> $X_U,X_W$ は[面積制約の線形応答](#prop-aqg21-area-response)に従う。全体の2形式にはこれに角および残存端点項の外微分を加える。
<!-- formal-statement-end -->

### 証明の見取り図

積の微分では $R$ の変分と、形状の速度・内積の変分が現れます。面積の変分の二項が形状間の混合を作ります。

<!-- proof-start -->
### 証明

滑らかな二パラメータ族を取り、$V$ と二つのパラメータを座標とします。$\delta_1,\delta_2$ は交換します。計量両立性と接続の捩率零から

$$
\delta_1 g(\dot Z,W)
=g(\nabla_V U,W)+g(\dot Z,\nabla_1 W).
$$

ここで $\nabla_i$ は第 $i$ パラメータ方向の共変微分です。例えば $\nabla_1\dot Z$ の成分は $\delta_1\partial_V Z^\alpha+\Gamma^\alpha_{\beta\gamma}U^\beta\dot Z^\gamma$ です。混合偏微分が交換し、捩率零から $\Gamma^\alpha_{\beta\gamma}=\Gamma^\alpha_{\gamma\beta}$ なので $\nabla_1\dot Z=\nabla_V U$ となります。同じ理由で $\nabla_1 W=\nabla_2 U$ です。逆順の式は $U,W$ を交換するので、反対称化で最後の項が消えます。$\delta_i R$ の項を残し、固定積分区間で微分と積分を交換すると命題の式になります。

同じ計量両立性により $a=g(\dot Z,\dot Z)/2$ の変分は $\delta_1a=g(\dot Z,\nabla_V U)$ です。従って[面積応答の方程式](#prop-aqg21-area-response)の右辺は $-R g(\dot Z,\nabla_V U)$ であり、放射変分から面積の変分を実際に計算できます。
<!-- proof-end -->

### 積分作用素を一つにまとめる

初期面積とその勾配を固定した場合に限り、$X_U$ の初期値と初期勾配は零になります。論文の式(A.37)–(A.39)の構造を確認するため、$D=d^2/dV^2+a$ と書き、補助関数 $B$ を

$$
DB=g(\dot Z,U),\qquad B(L)=\dot B(L)=0
$$

で決めます。終端条件の線形方程式は時間を逆向きにした初期値問題です。$DX_W=-Rg(\dot Z,\nabla_V W)$ なので、二回部分積分すると

$$
-\int_0^L X_W DB\,dV
=-[X_W\dot B-\dot X_W B]_0^L-\int_0^L BDX_W\,dV.
$$

初端では $X_W,\dot X_W$ が零、終端では $B,\dot B$ が零なので境界項は消えます。残る積分は $\int_0^L BRg(\dot Z,\nabla_V W)dV$ です。[放射2形式](#prop-aqg21-radiative-pullback)に戻り、計量両立性を使って $W$ の共変微分を含む二項をまとめます。積の微分から

$$
\begin{aligned}
& BRg(\dot Z,\nabla_V W)-Rg(U,\nabla_V W)\\
&=\frac{d}{dV}g(BR\dot Z-RU,W)
-g(\nabla_V(BR\dot Z-RU),W).
\end{aligned}
$$

これを積分して境界項を取り出し、$\nabla_V(RU)=\dot R U+R\nabla_V U$ を代入すると

$$
\begin{aligned}
2\kappa_G\Omega_{\rm rad}(\delta_1,\delta_2)
&=\int_0^L g(W,\mathcal D U)dV\\
&\quad+[BRg(\dot Z,W)-Rg(U,W)]_0^L,\\
\mathcal D U&=2R\nabla_V U+\dot R U+X_U\dot Z
-\nabla_V(BR\dot Z).
\end{aligned}
$$

第1項の係数2は、$Rg(\nabla_V U,W)$ と部分積分で得た同じ項の和です。初期面積を動かす場合には消した境界項も復活します。従ってこの内側の作用素だけを逆にしても全角自由度の括弧は決まりません。次講では許容変分と境界条件を指定して反転を考えます。

## 5. 零方向を取り除いて商を作る

制約解への引き戻しは閉2形式を与えます。しかしそれが非退化とは限りません。[AQG19の可換エッジ模型の簡約](../AQG19/index.md#prop-aqg19-finite-quotient)では同時並進が零方向でした。ここでは、より一般の有限座標模型でその判定を確認します。

核とは、すべての許容方向 $W$ との組 $\Omega_U(W,V)$ が零となる方向 $V$ 全体です（ここで $V$ は接方向の名前であり、前節の光線媒介ではありません）。

[双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form)では第1引数の核を使いましたが、2形式の交代性により第2引数の核と一致します。核が零だけの2形式を非退化と呼びます。

[双線形形式の行列表示と非退化性](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)に従い、有限次元で基底 $e_1,\ldots,e_n$ を選び、$M_{ij}=\Omega_U(e_i,e_j)$ と置けば、$W=\sum_i w_i e_i$、$V=\sum_j v_j e_j$ に対し

$$
\Omega_U(W,V)=\sum_{i,j} w_i M_{ij}v_j=w^{\mathsf T}Mv.
$$

全ての $W$ を試すことは各基底方向を試すことと同値なので、核の条件は $Mv=0$ です。[行列式による可逆性判定](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible)より、正方行列 $M$ が可逆、すなわち $\det M\ne0$ であることが非退化性の判定になります。核が物理的に同じデータを表す座標だけから成るなら、それらを同一視できます。商が滑らかな座標領域を持つとき、商の非退化な閉2形式が簡約シンプレクティック形式です。一般の無限次元解空間では、商の存在・滑らかさと核の同定を別途示す必要があります。

<a id="prop-aqg21-product-reduction"></a>

<!-- formal-statement-start -->
> **命題（積座標での光的データの零方向簡約）**
> 有限次元の許容データ領域を $U=Q\times B$ とし、$Q,B$ は開座標領域、$B$ は連結とする。閉2形式 $\Omega_U$ の核が各点で $B$ の接方向と正確に一致すると仮定する。このとき射影 $\pi:U\to Q$ に対し、$\pi^*\bar\Omega=\Omega_U$ を満たす閉かつ非退化な2形式 $\bar\Omega$ が $Q$ 上に一意に存在する。
<!-- formal-statement-end -->

### 証明の見取り図

核方向の座標を含む係数がまず消えます。閉性によって残る係数が核方向の座標に依存しなくなり、商に移せます。

<!-- proof-start -->
### 証明

座標を $(x^i,y^a)$ とします。この証明では有限座標領域上の外微分 $\mathbb d$ を通常の $d$ で表します。$\partial_{y^a}$ が核に入るので、任意の $\partial_{x^i}$ または $\partial_{y^b}$ との組は零です。従って $dy^a$ を含む2形式の全係数は零です。従って

$$
\Omega_U=\tfrac12\sum_{i,j}A_{ij}(x,y)dx^i\wedge dx^j,\qquad A_{ij}=-A_{ji}.
$$

[外微分の座標に依らない表示](../../../幾何系/GEO/GEO7/index.md#thm-geo7-exterior-invariant-formula)を使います。座標ベクトルは交換し、$y$ 方向との組の値は恒等的に零なので、閉性を $(\partial_{y^a},\partial_{x^i},\partial_{x^j})$ に評価すると

$$
0=(d\Omega_U)(\partial_{y^a},\partial_{x^i},\partial_{x^j})
=\partial_{y^a} A_{ij}.
$$

$B$ が連結なので $A_{ij}$ は $y$ に依存しません。よって同じ係数で $Q$ 上の2形式を定めれば引き戻しが一致します。任意の $y_*$ に対する切断 $x\mapsto(x,y_*)$ で引き戻せば一意性と閉性も従います。

$Q$ の接方向 $v$ が商形式の核に入ると仮定します。任意の $(w,w_y)$ に対して $\Omega_U((w,w_y),(v,0))=\bar\Omega(w,v)=0$ です。従って $(v,0)$ は元の核に属しますが、仮定より $v=0$ です。これで非退化性が成立します。
<!-- proof-end -->

### 角と放射モードの有限例

固定角の正向きの面積を $A$、相対ブーストを $\chi$ とします。[AQG20の一定ブーストと面積の共役性](../AQG20/index.md#prop-aqg20-area-boost-pair)から角形式は $\mathbb d A\wedge\mathbb d\chi/\kappa_G$ です。基準角面積を1とし、形状を一方向に制限した模型で $V\in[0,1]$、$Z(V)=a_1 f(V)+a_2 g_1(V)$ と置きます。

$$
f(V)=V(1-V),\qquad g_1(V)=Vf(V).
$$

背景 $a_1=a_2=0$、$R(0)=A>0$、$\dot R(0)=0$ では $R=A$ です。形状変分で $\delta a(V)=\dot Z\,\delta\dot Z=0$ となるので、[面積応答](#prop-aqg21-area-response)からその一次面積変分は零です。[放射2形式](#prop-aqg21-radiative-pullback)を適用します。ここから $f',g_1'$ は $d/dV$（ドットと同じ微分）を表します。従って

$$
\begin{aligned}
\Omega_{\rm rad}(\partial_{a_1},\partial_{a_2})
&=\frac A{2\kappa_G}\int_0^1(f'g_1-g_1'f)\,dV\\
&=-\frac A{2\kappa_G}\int_0^1 V^2(1-V)^2dV
=-\frac A{60\kappa_G}.
\end{aligned}
$$

ここで $f'g_1-g_1'f=-f^2$、積分値は $1/3-1/2+1/5=1/30$ です。角形式以外の端点寄与を固定したこの模型では、背景点の2形式は

$$
\Omega_{\rm model}=\frac1{\kappa_G}\mathbb d A\wedge\mathbb d\chi
-\frac A{60\kappa_G}\mathbb da_1\wedge\mathbb da_2.
$$

座標順を $(A,\chi,a_1,a_2)$ として接方向の成分を $(v_A,v_\chi,v_1,v_2)$ とします。四つの基底方向を第1引数に入れた値はそれぞれ $v_\chi/\kappa_G,-v_A/\kappa_G,-Av_2/(60\kappa_G),Av_1/(60\kappa_G)$ です。$A>0$ なので全て零になるのは四成分が零のときだけです。余分な表示座標 $y$ を加えても形式がそれに依存せず、その方向だけが核なら、[積座標での簡約](#prop-aqg21-product-reduction)によって $y$ を除けます。この式は背景点の評価であり、$A$ を可変として近傍全体へ同じ係数だけを延長すると閉性が失われます。近傍では面積応答・混合項を含む元の外微分を使います。

この模型は光的面積制約と指定した角形式を組み合わせた計算であり、全ての四次元真空解の構成ではありません。実際の許容解では[AQG13の交差面整合条件](../AQG13/index.md#prop-aqg13-corner-matching)と残りの制約、端点条件も課します。[AQG19のLorentzエッジ項による角電荷の相殺](../AQG19/index.md#prop-aqg19-edge-cancellation)は同時Lorentz変換が零方向であることを示しますが、これだけで核全体の同定にはなりません。右作用の電荷は[AQG20の重み付き面積の命題](../AQG20/index.md#prop-aqg20-weighted-boost-charge)によって残り得ます。

## 6. 演習

<a id="ex-aqg21-a01"></a>

### 演習 AQG21-A1：制約への代入

- Level: A

$\Theta=y\mathbb dz$、制約 $y=x^3$ とする。制約面へのポテンシャルと2形式の引き戻しを求め、$x=2$ と $x=0$ で核を比較せよ。

<!-- solution-start -->
[制約を解いた族への引き戻し](#prop-aqg21-constraint-pullback)により $\Theta_U=x^3\mathbb dz$ です。外微分は

$$
\Omega_U=3x^2\mathbb dx\wedge\mathbb dz.
$$

$x=2$ では係数12で、$\Omega_U(\partial_x,V)=12v_z$、$\Omega_U(\partial_z,V)=-12v_x$。両方零なら $V=0$ です。$x=0$ では形式が零なので全接平面が核です。制約面自体はグラフで滑らかですが核の次元は一定ではありません。
<!-- solution-end -->

<a id="ex-aqg21-a02"></a>

### 演習 AQG21-A2：媒介変換

- Level: A

$v\in[0,1]$、$V=e^v-1$ とする。$\mu$ を求め、$r=R_0+PV$、$z$ 一定のとき $C_v=0$ を直接確認せよ。ただし $R_0>0,P\ge0$ とする。

<!-- solution-start -->
$V'=V''=e^v$ なので $\mu=V''/V'=1$ です。$r'=Pe^v,r''=Pe^v$、形状微分は零。従って $C_v=Pe^v-Pe^v=0$ です。[再媒介後の制約](#prop-aqg21-reparametrized-potential)でも $\ddot R=0,\dot Z=0$ なので一致します。$V'>0,r>0$ が全区間で成立します。
<!-- solution-end -->

<a id="ex-aqg21-a03"></a>

### 演習 AQG21-A3：核の直接計算

- Level: A

座標 $(p,x,y)$ で $\Omega=2\mathbb dp\wedge\mathbb dx$ とする。核と $y$ を除いた商形式を求めよ。

<!-- solution-start -->
$V=(v_p,v_x,v_y)$ に対し $\Omega(\partial_p,V)=2v_x$、$\Omega(\partial_x,V)=-2v_p$、$\Omega(\partial_y,V)=0$。核は $v_p=v_x=0$ の方向、すなわち $\partial_y$ の張る直線です。[積座標での簡約](#prop-aqg21-product-reduction)で $Q=\mathbb R^2,B=\mathbb R$ と取れば商は $(p,x)$、形式は $2\mathbb dp\wedge\mathbb dx$ です。係数は零でないので商形式は非退化です。
<!-- solution-end -->

<a id="ex-aqg21-a04"></a>

### 演習 AQG21-A4：面積の核

- Level: A

$R(V)=R_0>0$、$a=0$、$b(V)=b_*$ 一定のとき、初期値・初期勾配が零の面積変分を求めよ。

<!-- solution-start -->
[面積応答](#prop-aqg21-area-response)の核は

$$
G(V,s)=R_0^2(V-s)/R_0^2=V-s.
$$

従って $X(V)=-R_0b_*\int_0^V(V-s)ds=-R_0b_* V^2/2$。微分すると $\dot X=-R_0b_*V,\ddot X=-R_0b_*$ で、初期値も初期勾配も零です。これは線形方程式の応答の検算です。$b_*$ が実際の形状変分から実現できるかは別条件で、例えば零せん断背景では $\delta a=0$ です。
<!-- solution-end -->

<a id="ex-aqg21-b01"></a>

### 演習 AQG21-B1：媒介の端点項

- Level: B

$0\le v\le1$、$V=cv$、$c>0$、$r=R_0+PV$、$R_0>0,P\ge0$、形状一定とする。$R_0,P$ を固定して $c$ だけを変え、[再媒介後のポテンシャル](#prop-aqg21-reparametrized-potential)の端点項を計算せよ。

<!-- solution-start -->
$\mu=0$、$C_v=0$、$r'/V'=P$ です。固定 $v$ では $\mathbb d V=v\mathbb dc$、$\mathbb d\log V'=\mathbb dc/c$ です。端点の被評価式は

$$
(R_0+Pcv)\mathbb dc/c-Pv\mathbb dc=R_0\mathbb dc/c.
$$

両端で同じ値なので差は零です。元の $\Theta_0$ も $\mu=0$ で零です。ただし各端点の寄与は個別には零ではありません。片方だけを落とすと等式が壊れます。
<!-- solution-end -->

<a id="ex-aqg21-b02"></a>

### 演習 AQG21-B2：非零せん断での線形化

- Level: B

一方向の形状座標で $g_{zz}=1,Z=cV$、$c>0$ とする。$R(0)=R_0>0,\dot R(0)=0$、$cL/\sqrt2<\pi/2$ で $R=R_0\cos(cV/\sqrt2)$ とする。$c$ に関する変分 $X=\partial_c R$ が面積の線形化方程式を満たすことを直接示せ。

<!-- solution-start -->
$k=c/\sqrt2$ と置けば $a=k^2=c^2/2$、$\partial_c a=c$ です。

$$
X=-R_0V\sin(kV)/\sqrt2.
$$

$V$ に関する二回の微分は

$$
\begin{aligned}
\dot X&=-R_0(\sin(kV)+kV\cos(kV))/\sqrt2,\\
\ddot X&=-R_0(2k\cos(kV)-k^2V\sin(kV))/\sqrt2.
\end{aligned}
$$

$k^2 X$ を加えると $V\sin(kV)$ が相殺し、$-R_0\sqrt2 k\cos(kV)=-cR$ になります。$X(0)=\dot X(0)=0$ なので[面積応答](#prop-aqg21-area-response)に一致します。非零の $c$ では一般に $X\ne0$ です。
<!-- solution-end -->

<a id="ex-aqg21-b03"></a>

### 演習 AQG21-B3：放射2形式と端点

- Level: B

固定背景 $Z=0,R=R_0>0$、$g_{zz}=1$、$V\in[0,1]$ とする。形状変分 $U=1,W=V$ に対する放射2形式を計算し、$\mathcal D U=2R_0\dot U$ だけを使った値との違いを説明せよ。

<!-- solution-start -->
$\dot Z=0$ なので初期面積を固定した形状変分では $X_U=X_W=0$ です。[放射2形式](#prop-aqg21-radiative-pullback)から

$$
2\kappa_G\Omega_{\rm rad}(U,W)
=R_0\int_0^1(0\cdot V-1\cdot1)dV=-R_0.
$$

$\mathcal D U=0$ なので内側の積分は零です。しかし部分積分の端点は $-[R_0 UW]_0^1=-R_0$ で、元の値を再現します。両端で自由な変分を許したこの模型では、端点項を捨てると誤った核の判定になります。
<!-- solution-end -->

<a id="ex-aqg21-b04"></a>

### 演習 AQG21-B4：閉性の確認

- Level: B

四変数 $(A,\chi,a_1,a_2)$、$A>0$ で $\omega_0=\mathbb dA\wedge\mathbb d\chi-A\mathbb da_1\wedge\mathbb da_2/60$ とする。閉性を判定し、$a_1=0$ の点で同じ値を持つ閉2形式をポテンシャル $\theta=A\mathbb d\chi-Aa_1\mathbb da_2/60$ から求めよ。

<!-- solution-start -->
$\mathbb d\omega_0=-\mathbb dA\wedge\mathbb da_1\wedge\mathbb da_2/60$ で非零です。一方、

$$
\mathbb d\theta=\omega_0-\frac{a_1}{60}\mathbb dA\wedge\mathbb da_2.
$$

この追加項の外微分は $-\mathbb da_1\wedge\mathbb dA\wedge\mathbb da_2/60$ で、$\mathbb d\omega_0$ と符号が逆です。従って閉形式であり、$a_1=0$ の点では $\omega_0$ と一致します。これは混合項の必要性を示す有限模型で、重力の全ポテンシャルを特定したものではありません。
<!-- solution-end -->

<a id="ex-aqg21-c01"></a>

### 演習 AQG21-C1：制約・角・放射の統合

- Level: C

基準角面積1、正向き、$\kappa_G>0$ とする。$V\in[0,1]$、一方向の形状座標で $g_{zz}=1$ とし、$Z=s f+t g$、$f=V(1-V),g=Vf$ と置く。面積は $\ddot R+(\dot Z)^2R/2=0$、$R(0)=A>0,\dot R(0)=0$ で決める。角形式を $\mathbb dA\wedge\mathbb d(\chi_1-\chi_0)/\kappa_G$ とし、他の端点寄与は固定した模型を考える。

1. $s=t=0$ で $R$ と $s,t$ による一次面積変分を求めよ。
2. 同点で放射2形式の $s,t$ 成分と、$A$ との混合成分を求めよ。
3. 全形式の核と商の座標を求めよ。近傍で核が同じであることを結論するための条件も述べよ。

<!-- solution-start -->
(1) 背景で $\dot Z=0$ なので $\ddot R=0$、初期値から $R=A$ です。ここでは $f',g'$ は $V$ 微分を表し、$\partial_s,\partial_t$ はそれぞれモード係数だけを動かす偏微分です。係数 $a=(\dot Z)^2/2$ の $s$ 微分は $\dot Z f'$、$t$ 微分は $\dot Z g'$ で、ともに背景では零です。[面積応答](#prop-aqg21-area-response)に初期変分零を入れて $X_s=X_t=0$ を得ます。一方 $X_A=1$ です。

(2) [放射2形式](#prop-aqg21-radiative-pullback)に $U=f,W=g$ を入れると

$$
2\kappa_G\Omega_{\rm rad}(\partial_s,\partial_t)
=A\int_0^1(f'g-g'f)dV.
$$

$g'=f+Vf'$ なので $f'g-g'f=-f^2$。積分は $-(1/3-1/2+1/5)=-1/30$ です。係数は $-A/(60\kappa_G)$ になります。$A$ 方向の形状変分は零で、面積変分に掛かる $\dot Z$ も零なので $\Omega_{\rm rad}(\partial_A,\partial_s)=\Omega_{\rm rad}(\partial_A,\partial_t)=0$ です。

(3) 背景の全形式は

$$
\Omega=\frac1{\kappa_G}\mathbb dA\wedge(\mathbb d\chi_1-\mathbb d\chi_0)
-\frac{A}{60\kappa_G}\mathbb ds\wedge\mathbb dt.
$$

任意の核方向 $V_*$ について、$\partial_A,\partial_{\chi_1},\partial_s,\partial_t$ と順に組にすると $v_1-v_0=0,v_A=0,v_t=0,v_s=0$ です。逆にこの四条件なら全ての組が零です。核は同時ブースト $\partial_{\chi_1}+\partial_{\chi_0}$ の張る直線で、商座標は $(A,\chi_1-\chi_0,s,t)$ です。

近傍では背景の係数だけを延長せず、制約を解いて得たポテンシャルを外微分します。面積の正値が維持され、ポテンシャルが商座標 $(A,\chi,s,t)$（$\chi=\chi_1-\chi_0$）だけの1形式の引き戻しである模型を考えます。共通座標 $y=\chi_0$ を加えれば逆変換は $\chi_0=y,\chi_1=\chi+y$ なので積座標になります。係数が $y$ に依存しないだけではこの引き戻し条件には足りません。ここでは十分条件としてポテンシャルに $\mathbb dy$ の項がないことも課します。この仮定なら[引き戻しと外微分](#prop-aqg21-constraint-pullback)の可換性から同時ブーストは常に核に入ります。

商四座標の接基底 $(\partial_A,\partial_\chi,\partial_s,\partial_t)$ で、2形式の成分行列は背景において

$$
M=
\begin{pmatrix}
0 & 1/\kappa_G & 0 & 0\\
-1/\kappa_G & 0 & 0 & 0\\
0 & 0 & 0 & -A/(60\kappa_G)\\
0 & 0 & A/(60\kappa_G) & 0
\end{pmatrix}.
$$

各2行2列ブロックの行列式はそれぞれ $1/\kappa_G^2$ と $A^2/(3600\kappa_G^2)$ です。従って $\det M=(A/(60\kappa_G^2))^2>0$ です。第5節の核と行列の対応から背景で非退化であり、成分の滑らかさと行列式の連続性から十分小さい近傍でも非退化です。その近傍で[積座標での簡約](#prop-aqg21-product-reduction)を適用できます。一般の重力解空間ではこの有限模型と同じ座標・境界条件があることを別に証明する必要があります。
<!-- solution-end -->

## 7. まとめ

光的制約を解いた後の形式は、従属変数の変分を含む引き戻しです。媒介変換では制約項が内側から消えても端点項は残ります。面積応答の積分核を使うと、放射変分の間の混合を明示できます。最後に核を同定し、滑らかな商が作れる範囲で非退化な2形式を得ます。

次講では、許容変分の空間と境界条件を指定してこの2形式を反転し、Poisson括弧を構成します。
