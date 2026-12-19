# AQG46 重力子揺らぎと1ループ逆反応

## 1. 平均が零でも重力源になる

[AQG45の局在した初期データの位相評価](../AQG45/index.md#prop-aqg45-local-source)では、初期状態の中心が古典解を選ぶ条件を調べました。今度は中心だけでは消えてしまう揺らぎの二次効果を求めます。平均が零の変数 $Y$ でも $\mathbb E Y^2$ は一般に正です。同様に、計量の一次摂動の平均が零でも Einstein 方程式の二次項が残ります。

[Chandrasekaran v1, §6.2](https://arxiv.org/html/2611.34924v1#S6.SS2) の式(6.6)–(6.16)と[付録D.2](https://arxiv.org/html/2611.34924v1#A4.SS2)を対象とします。計量符号は $(-+++)$、$c=1$、$G_N,\hbar>0$ です。以下の厳密な有限モード計算と、場の理論で正則化・繰り込みを必要とする式を区別します。

## 2. 初期データの共分散を内部へ運ぶ

有限個の実座標 $\phi^I$（$I=1,\ldots,d$）で初期データを表します。中心 $\phi_0$ と揺らぎ $\Delta\phi=\phi-\phi_0$ の二次モーメント行列を考えます。量子状態では積の順序によって異なる値を取るので対称化します。

ここで有限モードとは正準変数の個数が有限であることで、Hilbert空間の次元が有限という意味ではありません。各正準変数は[自己共役作用素](../../../解析系/QM/QM5/index.md#def-qm5-self-adjoint)（作用素とその随伴が定義域も含めて一致する作用素）です。状態は単位ベクトル $\psi$ とし、期待値 $\langle A\rangle=\langle\psi,A\psi\rangle$ を用います。

中心を引いた作用素を $Y^I$ と書きます。二重積の共通定義域とは、全ての順序 $I,J$ について $Y^J\psi$ に $Y^I$ を作用させられる領域です。対称化した期待値を成分として並べた行列を共分散とします。

<a id="def-aqg46-covariance"></a>

<!-- formal-statement-start -->
> **定義（対称化した初期揺らぎの共分散）**
> 有限個の自己共役な正準変数 $\widehat\phi^I$（$I=1,\ldots,d$）について全ての二重積の共通定義域に属する単位ベクトルを状態として取り、$\phi_0^I=\langle\widehat\phi^I\rangle$、$Y^I=\widehat\phi^I-\phi_0^I$ とする。実対称行列 $\Sigma$ の成分を

$$
\Sigma^{IJ}=\tfrac12\langle Y^IY^J+Y^JY^I\rangle
$$

> とする。
<!-- formal-statement-end -->

### 定義の具体例

<!-- definition-example-start: def-aqg46-covariance -->

[AQG29の一正準対のGaussian波動関数のモーメント](../AQG29/index.md#prop-aqg29-mode-moments)で、位置分散 $s^2=\hbar/2$ の波動関数を選びます。Schwartz空間に属するので位置・運動量の積の期待値が存在します。中心を零とした規格化波動関数を

$$
\psi(x)=(\pi\hbar)^{-1/4}e^{-x^2/(2\hbar)}
$$

とします。成分の順序は $(Y^1,Y^2)=(q,p)$ です。ここで $q$ は位置 $x$ の乗算、$p=-i\hbar\,d/dx$ は位置変数 $x$ の微分作用素です。微分を実行すると

$$
\psi'(x)=\frac{d\psi}{dx}=-\frac{x}{\hbar}\psi(x),
\qquad p\psi=ix\psi.
$$

積の微分から

$$
qp\psi=ix^2\psi,\qquad
pq\psi=-i\hbar(\psi+x\psi')
=i(x^2-\hbar)\psi.
$$

位置の二次モーメントが $\hbar/2$ なので、$\langle qp\rangle=i\hbar/2$、$\langle pq\rangle=-i\hbar/2$ です。また $\langle p^2\rangle=\|p\psi\|^2=\langle q^2\rangle=\hbar/2$ です。定義の対角成分は二次モーメント、非対角成分は二つの順序の平均です。従って

$$
\Sigma=\frac{\hbar}{2}\begin{pmatrix}1&0\\0&1\end{pmatrix}.
$$

**定義の確認**。 $\|\psi\|^2=(\pi\hbar)^{-1/2}\int_{\mathbb R}e^{-x^2/\hbar}dx=1$ です。$q,p$ の自己共役実現は[位置作用素](../../../解析系/QM/QM5/index.md#thm-qm5-position-self-adjoint)と[運動量のFourier表示](../../../解析系/QM/QM5/index.md#thm-qm5-momentum-fourier)によります。$\psi$ は[Schwartz空間](../../MQFC/MQFC1/index.md#def-mqfc1-schwartz)に属し、乗算と微分でこの空間が保たれるため二重積の共通定義域に入ります。平均は奇関数の積分から $\langle q\rangle=\langle p\rangle=0$。上の行列は実対称で、各成分は対称化積の期待値です。

実係数 $v=(v_1,\ldots,v_d)^T$ による線形結合 $A_v=\sum_I v_IY^I$ の二次モーメントを求めます。共通定義域上の対称性から $\langle A_v^2\rangle=\|A_v\psi\|^2$ であり、添字を入れ替えて二つの順序を平均すると

$$
\|A_v\psi\|^2
=\sum_{I,J}v_Iv_J\Sigma^{IJ}
=v^T\Sigma v\ge0.
$$

この行列は実係数による線形結合の分散を表します。半正定値性はこの二次形式の非負性であり、全ての非零 $v$ に対する厳密な正値性を仮定しているわけではありません。この例では $\hbar\|v\|^2/2$ であり、揺らぎの分散が $\hbar$ に比例します。

<!-- definition-example-end -->

一般の観測量 $F$ が滑らかな初期データの関数なら、その一次微分は揺らぎを内部へ伝えます。以下で有限次元の確率模型を厳密に計算します。量子側では対称化した積に同じ縮約が現れます。確率模型の中心化したGaussianベクトルとは平均零の多変量正規変数であり、共分散は $C^{IJ}=\mathbb E Z^IZ^J$ です。以後、重複した初期データ添字 $I,J,K$ は $1,\ldots,d$ の和を表します。$F_I=\partial F/\partial\phi^I$ は他の初期データ座標を固定した偏微分、$F_{IJ}=\partial_J\partial_I F$ です。

<a id="prop-aqg46-pushforward"></a>

<!-- formal-statement-start -->
> **命題（Gaussian揺らぎの平均と共分散の伝播）**
> $\hbar>0$、$\phi_0\in\mathbb R^d$ を固定し（極限では $\hbar$ のみ変える）、$Y=\sqrt{\hbar}Z$、$Z$ は中心化した有限次元実Gaussianベクトルで共分散 $C$ とする。実関数 $F,G:\mathbb R^d\to\mathbb R$ は四回連続微分可能で、1〜4階の微分が有界とする。$\Sigma=\hbar C$、$F_I,F_{IJ}$ は $\phi_0$ での偏微分とする。

$$
\mathbb EF(\phi_0+Y)
=F(\phi_0)+\tfrac12 F_{IJ}\Sigma^{IJ}+O(\hbar^2),
$$

$$
\operatorname{Cov}(F(\phi_0+Y),G(\phi_0+Y))
=F_I\Sigma^{IJ}G_J+O(\hbar^2).
$$

> 重複添字は $1,\dots,d$ で和を取る。
<!-- formal-statement-end -->

### 証明の見取り図

Gaussianの奇数次モーメントは対称性により零です。四次のモーメントは $\hbar^2$ の次数なので、平均に残る二次項と、二点関数に残る一次項同士の積を分離できます。

<!-- proof-start -->
### 証明

$F_0=F(\phi_0)$ とし、各実現 $Y$ を固定した直線 $t\mapsto\phi_0+tY$ で $b(t)=F(\phi_0+tY)$ と置きます。$b'(t)=\partial_I F(\phi_0+tY)Y^I$、$b''(t)=\partial_J\partial_I F(\phi_0+tY)Y^IY^J$ です。さらに微分して三階項を求め、$t=0$ から $1$ へのTaylor展開を使うと

$$
F(\phi_0+Y)=F_0+F_IY^I+
\tfrac12F_{IJ}Y^IY^J+
\tfrac16F_{IJK}Y^IY^JY^K+R_F.
$$

四階微分が有界なので $|R_F|\le M\|Y\|^4/24$ と評価できます。$Y$ の分布は $-Y$ と同じで一次・三次の平均は零です。$\mathbb E\|Y\|^4=\hbar^2\mathbb E\|Z\|^4$ なので平均の式が従います。

共分散については $A=F-F_0$、$B=G-G_0$ と置き、二次まで展開します。一次項・二次項・剰余に分けます。

$$
A=L_F+Q_F+r_F,\qquad B=L_G+Q_G+r_G,
$$

$$
L_F=F_IY^I,\quad Q_F=F_{IJ}Y^IY^J/2,
\quad |r_F|\le M'\|Y\|^3/6.
$$

$G$ についても同じ分解を用います。$L_FQ_G$ と $Q_FL_G$ は三次なので平均零です。

残りの $Q_FQ_G$、$L_Fr_G$、$r_FL_G$ は四次のモーメントで $O(\hbar^2)$。$Q_Fr_G$、$r_FQ_G$、$r_Fr_G$ もそれぞれ五次・五次・六次の絶対モーメントで抑えられます。$\mathbb E\|Y\|^k=\hbar^{k/2}\mathbb E\|Z\|^k$ なので、$0<\hbar\le1$ でこれらは $O(\hbar^2)$ です。従って

$$
\mathbb EAB=F_IG_J\mathbb E(Y^IY^J)+O(\hbar^2).
$$

$\mathbb EA,\mathbb EB=O(\hbar)$ の積を引くと、共分散の式を得ます。
<!-- proof-end -->

具体例として $F(x)=\cos x$、$G(x)=\sin x$、$\phi_0=0$、$\Sigma=\hbar$ とします。平均は $\mathbb E\cos Y=e^{-\hbar/2}=1-\hbar/2+O(\hbar^2)$、$\mathbb E\sin Y=0$。$\operatorname{Var}(\sin Y)=(1-e^{-2\hbar})/2=\hbar+O(\hbar^2)$ であり、$G'(0)=1$ を代入した結果と一致します。

量子側では交換子 $[Y^I,Y^J]=Y^IY^J-Y^JY^I=i\hbar J^{IJ}I$ が恒等作用素 $I$ の定数倍となる有限正準モードを考えます。$J^{IJ}$ は実反対称な交換関係の係数です。積を対称部分と反対称部分に分ければ

$$
\langle Y^IY^J\rangle=\Sigma^{IJ}+i\hbar J^{IJ}/2.
$$

従って一次摂動の非対称な二点関数には $i\hbar J/2$ が加わります。対称化した二点関数は $\Sigma$ だけを含みます。これが式(6.9)と(6.10)の違いです。

## 3. 参照写像と観測点の移動

古典解の族 $g(\phi)$ を取り、$g_0=g(\phi_0)$、$h_I=\partial_Ig(\phi_0)$、$k_{IJ}=\partial_I\partial_Jg(\phi_0)$ とします。これらは境界に結び付けた参照点で読む計量の微分です。以下の変分式では区別のため、参照点へ引き戻す前の計量も $g$ と書き、参照写像 $X$ による引き戻しを $X^*g$ と明記します。参照写像 $X$ も変わるので、固定した座標点の計量だけを微分してはいけません。

[AQG23の動く参照写像での計量変分](../AQG23/index.md#prop-aqg23-dressed-variation)によると、$\chi=\delta X\circ X^{-1}$ に対して

$$
\delta(X^*g)=X^*(\delta g+\mathcal L_\chi g).
$$

ここで $\delta$ は初期データの一方向のパラメータ微分、$\mathcal L_\chi$ はベクトル場 $\chi$ に沿うLie微分です。もう一つのパラメータ方向の変分を $\delta'$、対応するベクトル場を $\chi'=\delta'X\circ X^{-1}$ とします。このプライムは $x$ 微分ではなく、もう一つの変分方向を区別する印です。変分が可換と仮定して右辺を再び微分すると

$$
\delta'\delta(X^*g)
=X^*(\delta' B+\mathcal L_{\chi'} B),
\qquad B=\delta g+\mathcal L_\chi g.
$$

$\delta' B=\delta'\delta g+\mathcal L_{\delta'\chi}g+\mathcal L_\chi\delta'g$ です。これを代入すると

$$
\begin{aligned}
\delta'\delta(X^*g)=X^*(&\delta'\delta g+
\mathcal L_{\chi'}\delta g+\mathcal L_\chi\delta'g\\
&+\mathcal L_{\delta'\chi}g+
\mathcal L_{\chi'}\mathcal L_\chi g).
\end{aligned}
$$

これが式(6.8)の五項です。例えば一次元で $X_\lambda(x)=e^\lambda x$、$g=dx^2$ なら $X_\lambda^*g=e^{2\lambda}dx^2$。$g$ 自体は固定でも一階変分は $2dx^2$、二階変分は $4dx^2$ です。固定点での変分だけでは両方を失います。

## 4. 二次のEinstein方程式

[Einsteinテンソルの定義](../../GR/GR7/index.md#def-gr7-einstein-tensor)に従い $G_{ab}=R_{ab}-Rg_{ab}/2$、$E[g]=G[g]+\Lambda g$ とします。背景 $g_0$ は $E[g_0]=0$ を満たすとします。$D$ は計量を変数とする全微分（ノルム空間ではFréchet微分）です。一次の線形作用素と二次のTaylor係数をそれぞれ

$$
L=DE[g_0],\qquad B=\tfrac12D^2E[g_0]
$$

とします。$B[h,k]$ は二つの摂動に線形で、引数交換に対して対称です。ここでの $B$ は前節の一時的なテンソル記号とは別です。

<a id="prop-aqg46-backreaction"></a>

<!-- formal-statement-start -->
> **命題（解の族の二階変分と逆反応）**
> 実ノルム空間 $V,W$、開集合 $U\subset V$、$\Omega\subset\mathbb R^d$ と $\phi_0\in\Omega$ を取る。写像 $E:U\to W$ と解の族 $g:\Omega\to U$ が二回連続Fréchet微分可能で、$\phi_0$ の近傍の全ての $\phi$ で $E[g(\phi)]=0$ とする。$g_0=g(\phi_0)$ とする。$L=DE[g_0]$、$B=\tfrac12D^2E[g_0]$、$h_I=\partial_Ig$、$k_{IJ}=\partial_I\partial_Jg$ を $\phi_0$ で評価すると、

$$
Lh_I=0,\qquad Lk_{IJ}=-2B[h_I,h_J].
$$

> 任意の実対称 $d\times d$ 行列 $\Sigma$ に対し、$u=\tfrac12 k_{IJ}\Sigma^{IJ}$ と置けば

$$
Lu=-\Sigma^{IJ}B[h_I,h_J].
$$
<!-- formal-statement-end -->

### 証明の見取り図

解の族に沿って恒等的に零となる方程式を、初期データについて二回微分します。二階微分には方程式自身の曲率と解の族の曲率が両方現れます。

<!-- proof-start -->
### 証明

一階微分は

$$
0=\partial_I E[g(\phi)]
=DE[g(\phi)](\partial_Ig(\phi)).
$$

$\phi=\phi_0$ で $Lh_I=0$ です。さらに $\partial_J$ を作用させると

$$
0=D^2E[g_0][h_J,h_I]+DE[g_0](k_{IJ})
=2B[h_I,h_J]+Lk_{IJ}.
$$

$L$ の線形性を使ってこの式に $\Sigma^{IJ}/2$ を掛けて和を取れば

$$
L(\tfrac12 k_{IJ}\Sigma^{IJ})
=-\Sigma^{IJ}B[h_I,h_J].
$$

これで係数2と負号が確定します。
<!-- proof-end -->

具体的な代数模型として $E(x,y)=y-x^2$、解の族 $g(\phi)=(\phi,\phi^2)$、中心を零とします。$E(\phi,\phi^2)=0$ です。$E(\epsilon h_x,\epsilon h_y)=\epsilon h_y-\epsilon^2h_x^2$ から $L(h_x,h_y)=h_y$、$B[h,h]=-h_x^2$ です。解の族を微分し、中心で評価します。

$$
g'(\phi)=(1,2\phi),\quad g''(\phi)=(0,2),
\qquad h_1=(1,0),\quad k_{11}=(0,2).
$$

$\Sigma=\hbar$ を代入すると

$$
u=(0,\hbar),\qquad Lu=\hbar=-\Sigma B[h_1,h_1].
$$

各実現は $E=0$ ですが平均 $(0,\hbar)$ は $E=\hbar$ です。非線形方程式は平均と可換ではありません。

重力で有限モードのGaussian展開が適用でき、微分の剰余も $O(\hbar^2)$ に制御される範囲で、平均計量は $\bar g=g_0+u+O(\hbar^2)$。$u=O(\hbar)$ なので

$$
E[\bar g]=Lu+O(\hbar^2).
$$

一次揺らぎを $h(x)=\sum_I h_I(x)Y^I$ とします。時空座標の添字 $a,b$ は点 $x$、プライム付きの $c',d'$ は独立な点 $x'$ での成分を表します。初期データ添字 $I,J$ とは区別します。[対称化した初期揺らぎの共分散](#def-aqg46-covariance)を線形結合の積に代入した二点関数を

$$
\mathcal G_{abc'd'}(x,x')
=h_{I,ab}(x)\Sigma^{IJ}h_{J,c'd'}(x')
$$

とすると、双線形性から有限モードの逆反応源は

$$
\langle B[h,h]\rangle_{\mathcal G}
=\sum_{I,J}\Sigma^{IJ}B[h_I,h_J].
$$

微分を含む各項では次節以降のように二点を分けて微分してから一致させます。式(6.13)に対応する方程式は

$$
E[\bar g]+\langle B[h,h]\rangle_{\mathcal G}
=O(\hbar^2).
$$

これは $\langle h\rangle=0$ だから $B$ も零になる、という推論が誤りである理由です。

## 5. 保存則と遅延解

背景の共変微分を $\nabla_0$ とします。[共変発散の定義](../../GR/GR7/index.md#def-gr7-covariant-divergence)に従い $\nabla_0^a T_{ab}=g_0^{ac}\nabla_{0,c}T_{ab}$ です。Einsteinテンソルは[GR7のEinsteinテンソルの発散零](../../GR/GR7/index.md#thm-gr7-einstein-divergence-free)と計量両立性により $\nabla_g^a E_{ab}[g]=0$ を満たします。微分作用素 $D_g T=\nabla_g^aT_{ab}$ 自身も計量に依存します。

<a id="prop-aqg46-conservation"></a>

<!-- formal-statement-start -->
> **命題（一次解から作る二次源の保存）**
> 滑らかなLorentz計量 $g_0$ が $E[g_0]=0$ を満たし、滑らかな対称二階共変テンソル $h$ が一次方程式 $Lh=0$ を満たすとする。$E[g]=\operatorname{Ric}(g)-R(g)g/2+\Lambda g$（$\Lambda$ は定数）、$L=DE[g_0]$、$B=\tfrac12 D^2E[g_0]$ とすると、

$$
\nabla_0^a B_{ab}[h,h]=0.
$$

> 有限個の一次解 $h_I$ と定数の対称行列 $\Sigma^{IJ}$ による縮約 $\Sigma^{IJ}B[h_I,h_J]$ も保存される。
<!-- formal-statement-end -->

### 証明の見取り図

Bianchi恒等式全体を展開し、背景と一次方程式が零になることを使います。発散演算子の変化を最初から無視してはいけません。

<!-- proof-start -->
### 証明

$g_\epsilon=g_0+\epsilon h$ が小さい $\epsilon$ で非退化である局所領域を取ります。

$$
D_{g_\epsilon}=D_0+\epsilon D_1+\epsilon^2D_2+O(\epsilon^3),
$$

$$
E[g_\epsilon]=E[g_0]+\epsilon Lh+
\epsilon^2 B[h,h]+O(\epsilon^3).
$$

積の二次係数は

$$
D_0 B[h,h]+D_1 Lh+D_2 E[g_0].
$$

恒等式により零であり、後二項は仮定で消えます。これが第一式です。$h_I+h_J$ も一次解なので、二次形式の展開から

$$
2B[h_I,h_J]=B[h_I+h_J,h_I+h_J]
-B[h_I,h_I]-B[h_J,h_J].
$$

各項の発散が零であるため混合項も保存されます。$\Sigma^{IJ}$ は時空に依存しない定数なので和の外に出せます。
<!-- proof-end -->

保存則は、逆反応源が線形化された制約と両立するための条件です。適切なゲージと境界条件で遅延Green作用素 $G_R$ が構成され、対象の源 $J$ に対し $LG_RJ=J$ となると仮定します。初期データを満たす同次解を $u_0$ とすれば

$$
u=u_0-G_R\langle B[h,h]\rangle_{\mathcal G}
$$

が逆反応方程式を満たします。$L$ を作用させると $Lu_0=0$ から右辺は $-\langle B[h,h]\rangle_{\mathcal G}$ です。遅延という条件は源の未来からの影響を排除します。保存則だけからGreen作用素の存在を主張してはいません。

## 6. 点を分けてから微分する

二点関数を同じ点で評価する前に、それぞれの点について微分します。$\nabla_e$ は第一点 $x$ の共変微分、$\nabla_{f'}$ は第二点 $x'$ の共変微分で、それぞれの点の他方は固定します。滑らかな有限モードでは $\nabla_e\nabla_{f'}\mathcal G$ の各項は $(\nabla_e h_{I,ab})(x)\Sigma^{IJ}(\nabla_{f'}h_{J,c'd'})(x')$ です。例えば

$$
\langle\nabla_e h_{ab}\nabla_f h_{cd}\rangle
=[\nabla_e\nabla_{f'}\mathcal G_{abc'd'}(x,x')]_{x'=x}
$$

は滑らかな有限モードなら文字通り計算できます。一般の量子場では二点関数は分布であり、対角線への制限は発散し得ます。[QCURV15の二状態の局所観測量差](../../QCURV/QCURV15/index.md#def-qcurv15-observable-difference)と[QCURV17の半古典方程式の保存整合性](../../QCURV/QCURV17/index.md#prop-qcurv17-conservation)を比較すると、局所差引きと保存的な繰り込みの両方が必要だと分かります。重力ではゲージ・ghost・角の寄与と局所曲率項の規格化も指定します。

付録D.2では光的なせん断の二点関数を比較します。平坦な光的近似で 跡零の放射摂動を $h_{AB}$ とすれば一次せん断は $\sigma_{AB}=\partial_u h_{AB}/2$。対称化した二点関数の係数は $1/2$ と各微分の $1/2$ の積で $1/8$ です。離れたアフィン座標の差を $s=u-u'\ne0$、減衰パラメータを $\tau>0$ とすると

$$
\int_0^\infty\omega e^{-\tau\omega}\cos(s\omega)d\omega
=\operatorname{Re}\frac{1}{(\tau-is)^2}
=\frac{\tau^2-s^2}{(\tau^2+s^2)^2}.
$$

第一の等号は $\int_0^\infty e^{-z\omega}d\omega=1/z$ に $-\partial_z$ を作用させ、$z=\tau-is$ と置いて実部を取ったものです。$\operatorname{Re}z>0$ の近傍では $\omega e^{-\omega\operatorname{Re}z}$ を可積分な指数減衰で一様に抑えられるため積分内微分ができます。$\tau\downarrow0$ では $-1/s^2$、$s=0$ では $1/\tau^2$ です。離れた点での極限が存在しても同一点の値にはなりません。

式(5.29)と(D.21)に対応する比較を、正の規格化定数 $C$ を残して行います。二点を $u=-d,\ u'=e^\eta d$（$d>0$）に選び、第二点の微分にブーストの倍率 $e^\eta$ を含めると、上の逆二乗の核は

$$
-\frac{Ce^\eta}{d^2(1+e^\eta)^2}
=-\frac{C}{4d^2\cosh^2(\eta/2)}.
$$

$\eta=0$ の値を引いた差は

$$
\frac{C}{4d^2}\tanh^2(\eta/2)
$$

です。分母を $e^\eta$ で割れば $e^{-\eta}+2+e^\eta=4\cosh^2(\eta/2)$ となることが係数の検算です。

これは離れた二点での模型であり、同一点における繰り込み済み期待値とは区別します。原論文では、真空差引き後の二点関数が有限の一致極限を持つと仮定しています。

ブーストで全二点関数が不変なら、差引き後の二点関数の差に上の $d^{-2}$ の項が残るはずです。しかしその差に $d^2$ を掛けると $d\to0$ で零になります。一方、逆二乗の核からは $C\tanh^2(\eta/2)/4$ が残るため、固定した $\eta\ne0$ では矛盾します。

[AQG42の二次揺らぎと測度付き行列式](../AQG42/index.md#prop-aqg42-gaussian-measure)で扱ったGaussian積分を振幅に適用します。実対称可逆な有限行列 $K$ と二つの実挿入ベクトル $l,r$ に対し、$j=j_Ll+j_Rr$ として振動積分を減衰正則化した上で平方完成すると

$$
\tfrac{i}{2\hbar}x^TKx+ij^Tx
=\tfrac{i}{2\hbar}(x+\hbar K^{-1}j)^TK(x+\hbar K^{-1}j)
-\tfrac{i\hbar}{2}j^TK^{-1}j.
$$

正則化は $e^{-\epsilon x^Tx/2}$（$\epsilon>0$）を掛けるものとします。$A_\epsilon=\epsilon I-iK/\hbar$ は実部が正で、Gaussian積分の比は $\exp(-j^TA_\epsilon^{-1}j/2)$ です。$K$ が可逆なので $A_\epsilon^{-1}\to i\hbar K^{-1}$。従って

$$
\log\frac{Z(j)}{Z(0)}
=-\frac{i\hbar}{2}
(j_L^2 l^TK^{-1}l+2j_Lj_R l^TK^{-1}r
+j_R^2r^TK^{-1}r).
$$

対数は $j=0$ で零となる局所的な枝です。$j_L,j_R$ の各偏微分では他方を固定します。混合項の係数から $-\partial_{j_L}\partial_{j_R}\log Z|_0=i\hbar l^TK^{-1}r$ です。実際のLorentz型の境界状態では処方を含む逆作用素が必要で、二つの順序の平均を取ると対称化相関になります。単なる実行列のFresnel積分は正の状態の共分散を構成しません。付録の式(D.17)–(D.19)の係数の検算と、場の理論の存在・繰り込みの問題は分離します。

## 7. 演習

<a id="ex-aqg46-a01"></a>

### 演習 AQG46-A1：共分散の正値性
- Level: A
- 問題: $\Sigma=\hbar\begin{pmatrix}2&1\\1&3\end{pmatrix}$ とする。$Y^1-2Y^2$ の分散を求めよ。

<!-- solution-start -->
**詳細解答。** [対称化した初期揺らぎの共分散](#def-aqg46-covariance)を $v=(1,-2)$ に適用し、$v^T\Sigma v=\hbar(2-4+12)=10\hbar$ です。
<!-- solution-end -->


<a id="ex-aqg46-a02"></a>

### 演習 AQG46-A2：平均の二次項
- Level: A
- 問題: $Y\sim N(0,\hbar)$、$F(y)=y^2$ とする。平均と分散を求めよ。

<!-- solution-start -->
**詳細解答。** $\mathbb EY^2=\hbar$。標準正規変数 $Z$ の四次モーメントは部分積分で $\mathbb EZ^4=3\mathbb EZ^2=3$。よって $\mathbb EY^4=3\hbar^2$、分散は $3\hbar^2-\hbar^2=2\hbar^2$。一次微分が零なので分散の $\hbar$ の一次係数も零です。ただし $F(y)=y^2$ の一階微分は全実数上では有界でないため、[Gaussian揺らぎの平均と共分散の伝播](#prop-aqg46-pushforward)を直接適用したのではなく、有限なGaussianモーメントを直接計算しました。
<!-- solution-end -->


<a id="ex-aqg46-a03"></a>

### 演習 AQG46-A3：積の順序
- Level: A
- 問題: 一正準対の共分散が $\Sigma=(\hbar/2)I_2$ で $[q,p]=i\hbar$ のとき $\langle\Delta p\Delta q\rangle$ を求めよ。

<!-- solution-start -->
**詳細解答。** 対称化した交差項は零、$[\Delta p,\Delta q]=-i\hbar$ です。和と差を半分ずつ足すと $\langle\Delta p\Delta q\rangle=-i\hbar/2$ となります。
<!-- solution-end -->


<a id="ex-aqg46-a04"></a>

### 演習 AQG46-A4：離れた点
- Level: A
- 問題: $s=2$ として $\int_0^\infty\omega e^{-\tau\omega}\cos(s\omega)d\omega$ の $\tau\downarrow0$ の極限を求めよ。$s=0$ と比較せよ。

<!-- solution-start -->
**詳細解答。** 第6節の積分は $(\tau^2-4)/(\tau^2+4)^2$。極限は $-4/16=-1/4$。$s=0$ では $1/\tau^2$ となって発散するので、同一点を先に代入できません。
<!-- solution-end -->


<a id="ex-aqg46-b01"></a>

### 演習 AQG46-B1：二点関数の伝播
- Level: B
- 問題: $\Sigma=\hbar\begin{pmatrix}1&1/2\\1/2&2\end{pmatrix}$、$F=2Y^1+Y^2$、$G=Y^1-Y^2$ とする。共分散を求めよ。

<!-- solution-start -->
**詳細解答。** [Gaussian揺らぎの平均と共分散の伝播](#prop-aqg46-pushforward)の一次微分は $(2,1)$ と $(1,-1)$。線形なので剰余なしです。$\Sigma(1,-1)^T=\hbar(1/2,-3/2)^T$。左から $(2,1)$ を掛けると $\hbar(1-3/2)=-\hbar/2$ です。
<!-- solution-end -->


<a id="ex-aqg46-b02"></a>

### 演習 AQG46-B2：参照写像の移動
- Level: B
- 問題: $\lambda=0$ の近傍で $X_\lambda(x)=(1+\lambda)x$、$g_\lambda=(1+2\lambda)dx^2$ とする。$\lambda=0$ の引き戻しの二階微分を求めよ。

<!-- solution-start -->
**詳細解答。** $dX_\lambda=(1+\lambda)dx$ なので $X_\lambda^*g_\lambda=(1+2\lambda)(1+\lambda)^2dx^2$。展開すると $(1+4\lambda+5\lambda^2+2\lambda^3)dx^2$ で二階微分は $10dx^2$。計量の二階微分は零ですが、参照写像の二次効果と交差項が残ります。
<!-- solution-end -->


<a id="ex-aqg46-b03"></a>

### 演習 AQG46-B3：二次源と保存
- Level: B
- 問題: 線形化解 $h_1,h_2$ に対して $J=3B[h_1,h_1]-2B[h_1,h_2]+B[h_2,h_2]$ とする。背景が真空解なら $\nabla_0^aJ_{ab}=0$ を示せ。

<!-- solution-start -->
**詳細解答。** [一次解から作る二次源の保存](#prop-aqg46-conservation)により二つの対角項の発散は零です。$h_1+h_2$ も一次解で、$2B[h_1,h_2]=B[h_1+h_2,h_1+h_2]-B[h_1,h_1]-B[h_2,h_2]$。右辺の各発散が零なので混合項も零です。定数係数を発散の外に出すと結論を得ます。
<!-- solution-end -->


<a id="ex-aqg46-b04"></a>

### 演習 AQG46-B4：Lorentz型の平方完成
- Level: B
- 問題: $K=\begin{pmatrix}2&1\\1&2\end{pmatrix}$、$l=(1,0)^T,r=(0,1)^T$ とする。第6節の正則化した振動積分について、$j_L=j_R=0$ での $-\partial_{j_L}\partial_{j_R}\log Z$ を求めよ。

<!-- solution-start -->
**詳細解答。** $\det K=3$、$K^{-1}=\frac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$。第6節の平方完成（[測度付きGaussian積分](../AQG42/index.md#prop-aqg42-gaussian-measure)の振動積分への適用）により $\log(Z/Z(0))=-i\hbar(2j_L^2-2j_Lj_R+2j_R^2)/6$。混合微分の負号を取ると $-i\hbar/3$ です。これは正の確率分布の共分散ではありません。
<!-- solution-end -->


<a id="ex-aqg46-c01"></a>

### 演習 AQG46-C1：解の族と逆反応
- Level: C
- 問題: $E(x,y)=y-x^2$、$g(\phi)=(\phi,\phi^2)$、$\phi_0=1$、$Y\sim N(0,2\hbar)$ とする。平均、一次摂動、二次源、補正後の残差を計算し、同じ議論を無限自由度へ適用する際の追加条件を挙げよ。

<!-- solution-start -->
**詳細解答。** $g_0=(1,1)$、$h_1=(1,2)$、$k_{11}=(0,2)$。平均は $(1,1+2\hbar)$ なので $u=(0,2\hbar)$ です。$L(a,b)=b-2a$、$B[(a,b),(a,b)]=-a^2$ なので $Lh_1=2-2=0$、$Lu=2\hbar$。二次源は $2\hbar B[h_1,h_1]=-2\hbar$ です。[解の族の二階変分と逆反応](#prop-aqg46-backreaction)の符号と係数が一致し、$E[\bar g]+2\hbar B[h_1,h_1]=2\hbar-2\hbar=0$ が厳密に成り立ちます。場の理論では平滑化した二点関数の極限、局所差引き・保存的な繰り込み、ゲージと境界条件、展開誤差の一様評価が追加で必要です。
<!-- solution-end -->

## 8. 次に学ぶこと

有限モードの古典極限と逆反応の計算から、公理が保証すべき合成・正値性・境界状態の条件を整理できます。次はLorentz型公理とEuclid型再構成を比較します。
