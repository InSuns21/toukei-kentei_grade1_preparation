# RHP54 全区間傾き積分とGram欠損

## 1. 平均の上側も数える

[前講の切断欠損積分](../RHP53/index.md#prop-rhp53-truncated-index) は中心 $s$ より下の傾きを数えました。しかし平均より高い方向は低い方向を相殺します。中心の上側まで閾値を動かし、両者の情報を使えば、整数像の指数にかかる係数を改善できます。

一次資料：[JustRH §13 period-full](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/JustRH/sec13_period_slopes.tex)。倍化傾きと自然対数は [RHP53](../RHP53/index.md) と同じです。

## 2. Gram行列で部分空間の欠損を測る

有限非空集合 $W$ と正整数 $d_u$、全列数 $\Delta=\sum_u d_u$ を取ります。

標準内積を備えた複素空間の写像 $A_u:\mathbb C^{d_u}\to\mathbb C^{D'}$ を考えます。標準基底に関する行列を写像と同じ記号で書きます。$*$ は [随伴](../../../基礎科目/LA/LA5/index.md#def-la5-adjoint) の標準正規直交基底での表示である共役転置です。行列 $X$ のHilbert–Schmidtノルムの二乗は $\|X\|_{\rm HS}^2=\operatorname{tr}(X^*X)$、すなわち全成分の絶対値の二乗和です。

[RHP39のモーメント評価](../RHP39/index.md#thm-rhp39-global-moment) と [RHP40の次元増加](../RHP40/index.md#prop-rhp40-new-translate) に対応する行列量を使います。$Q=\sum_u A_uA_u^*$ と置きます。

$A_u$ の第 $j$ 列を $a_{uj}$ とすれば、Gram行列の成分は

$$
(A_u^*A_u)_{ij}=a_{ui}^*a_{uj}
$$

です。この行列が $d_u$ 次単位行列 $I_{d_u}$ であることと、列が正規直交していることは同値です。

$Q$ は $D'\times D'$ のHermitian行列で、任意のベクトル $x$ に対して

$$
x^*Qx=\sum_u\|A_u^*x\|^2\ge0
$$

です。$\operatorname{tr}$ は跡（対角成分の和）を表します。二つの誤差 $e,\eta$ は、各ブロック内のGram行列と単位行列の差、および全体の $Q$ の固有値のばらつきを測ります。

$$
\sum_u\|A_u^*A_u-I_{d_u}\|_{\rm HS}^2\le e\Delta,\qquad
\operatorname{tr}(Q^2)\le(1+\eta)\frac{(\operatorname{tr}Q)^2}{D'}.
$$

ここでは $0\le e\le1/4,\ \eta\ge0,\ D'\ge1$ とします。例えば $W=\{1\},d_1=D'=2,A_1=I_2$ なら、列のGram行列は $I_2$、$Q=I_2$ で $\operatorname{tr}(Q^2)=2=(\operatorname{tr}Q)^2/2$ なので両条件を $e=\eta=0$ で満たします。同じ次元で $A_1=\operatorname{diag}(1,0)$ なら第一の左辺は1であり $e\ge1/2$ が必要なので、今回の小誤差条件から外れます。

部分空間 $V$ の余次元は周囲の空間の次元から $\dim V$ を引いた数です。

捨てた方向の割合を $p$、像の張らない終域方向の割合を $z$ とします。どちらも $0$ 以上1以下です。以下の補題は [RHP19のframe条件による部分像の階数欠損評価](../RHP19/index.md#lem-rhp19-frame-corank) を、射影の平均成分も差し引いて精密化します。

<a id="lem-rhp54-centered-projector"></a>

<!-- formal-statement-start -->
> **補題（中心化射影による階数欠損）**
>
> $W$ を有限非空集合、$d_u,D'$ を正整数、$\Delta=\sum_u d_u$、$A_u:\mathbb C^{d_u}\to\mathbb C^{D'}$、$Q=\sum_u A_uA_u^*$ とする。$0\le e\le1/4,\eta\ge0$ のもとで
$$
\sum_u\|A_u^*A_u-I_{d_u}\|_{\rm HS}^2\le e\Delta,\qquad
\operatorname{tr}(Q^2)\le(1+\eta)(\operatorname{tr}Q)^2/D'.
$$
> この行列族と部分空間 $V_u\subseteq\mathbb C^{d_u}$ に対し、$p=\Delta^{-1}\sum_u\operatorname{codim}V_u$、$z=(D')^{-1}\operatorname{codim}\sum_u A_u V_u$、$v=\sqrt e$ とする。このとき

$$
z\le\frac{p+v\sqrt p}{1-v}+\sqrt{\eta z(1-z)}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

欠けた終域方向への射影を取り、そのエネルギーを捨てた始域方向から評価します。次に跡の平均成分を引き、Gram誤差から射影の階数を評価します。

<!-- proof-start -->
### 証明

$P$ を $\sum_u A_uV_u$ の直交補への [直交射影](../../../基礎科目/F0/F0-00E2/index.md#prop-f0-00e2-orthogonal-projection-coefficients) とし、$T=\operatorname{tr}Q$ とします。正規直交基底をこの直交補に沿って選ぶと、射影は恒等と零のブロックに分かれます。従って

$$
P^2=P=P^*,\qquad \operatorname{tr}P=\operatorname{rk}P=D'z.
$$

$E_u=A_u^*A_u-I_{d_u}$ とおきます。跡の巡回性から

$$
T=\sum_u\operatorname{tr}(A_u^*A_u),\qquad T-\Delta=\sum_u\operatorname{tr}E_u
$$

です。各ブロックの成分を一列に並べ、対角位置だけ1を取るベクトル（ノルム $\sqrt\Delta$）と内積を取れば、成分に対する [Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) により

$$
|T-\Delta|=\left|\sum_u\operatorname{tr}E_u\right|
\le\sqrt{\Delta}\sqrt{\sum_u\|E_u\|_{\rm HS}^2}
\le v\Delta.
$$

従って $T\ge(1-v)\Delta>0$ です。$R_u$ を $V_u^\perp$ への直交射影とします。任意の始域ベクトルは $(I_{d_u}-R_u)x+R_ux$ と分かれ、第一項は $V_u$ に属します。$PA_u$ は $V_u$ 上で零なので $PA_u=PA_uR_u$ です。射影 $P$ は長さを増やさず、$R_u^2=R_u=R_u^*$ であるため

$$
\operatorname{tr}(PQ)
=\sum_u\|PA_u\|_{\rm HS}^2
\le\sum_u\|A_uR_u\|_{\rm HS}^2
=\sum_u\operatorname{tr}(R_u A_u^*A_u)
=p\Delta+\sum_u\operatorname{tr}(R_u E_u).
$$

$\sum_u\|R_u\|_{\rm HS}^2=p\Delta$ なので最後の和は $\sqrt{p\Delta}\sqrt{e\Delta}=v\sqrt p\,\Delta$ 以下です。これを $T$ で割ると $(p+v\sqrt p)/(1-v)$ 以下になります。

一方、$\operatorname{tr}P=D'z$、$\operatorname{tr}(Q-TI/D')=0$ なので

$$
\operatorname{tr}(PQ)-zT
=\operatorname{tr}\big((P-zI)(Q-TI/D')\big).
$$

射影の固有値が0または1であることから

$$
\|P-zI\|_{\rm HS}^2
=D'z-2zD'z+z^2D'=D'z(1-z).
$$

第二のGram条件を使うと

$$
\|Q-TI/D'\|_{\rm HS}^2
=\operatorname{tr}(Q^2)-T^2/D'\le\eta T^2/D'.
$$

二行列の成分に[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)を適用して $\operatorname{tr}(PQ)/T\ge z-\sqrt{\eta z(1-z)}$ を得ます。上界と合わせて主張が従います。
<!-- proof-end -->

$e=\eta=0$ なら $z\le p$ です。捨てた方向の割合以上に終域の割合を失わないことを意味します。

## 3. 整数像と終域の傾きの比較

[整数像部分格子](../RHP53/index.md#def-rhp53-integral-source) に取り替えた格子を $N_u^{\mathrm{int}}$、共通の終域格子を $C$ とします。係数体は総虚数体 $F$、ある複素埋め込みで行列恒等式

$$
\rho A_u=B_{u,v_0}J_u
$$

が成り立つとします。

ここで $v_0$ は埋め込み、$\rho:\mathbb C^{D'}\to C_{v_0}$ は全射、$J_u$ は始域の複素化への同型です。$B_u$ は $N_u^{\mathrm{int}}$ を $C$ に移す $F$ 線形写像で、非零なら高さは $h_u$ 以下です。零写像では高さを定義せず、任意の実数 $h_u$ を指定します。

この節では閾値そのものを $x$ とし、前講で中心から下げる距離を表した $t$ と区別します。

前講の $p(t)$ と本講の $p(x)$ は $x=s-t$ で対応します。格子 $L$ の $L_{\ge x}$ は [RHP19の傾きのフィルトレーション](../RHP19/index.md#def-rhp19-extreme-slopes) の段を表し、階数は傾きが $x$ 以上の方向数です。

閾値 $x$ に対し、始域の段を $L=(N_u^{\mathrm{int}})_{\ge x+h_u}$ と書きます。この部分格子が非零なら最小傾きは $x+h_u$ 以上です。像も非零なら [RHP19の像の最小傾き不等式](../RHP19/index.md#thm-rhp19-image-slope) を適用して

$$
\mu_{\min}(B_u(L))\ge\mu_{\min}(L)-h(B_u)\ge x+h_u-h_u=x
$$

となります。[傾きのフィルトレーションの包含性](../RHP19/index.md#def-rhp19-extreme-slopes) から像は $C_{\ge x}$ に入ります。始域の段が零の場合や像が零の場合にも包含は成立します。

$J_u$ でこの始域の複素化を引き戻した部分空間を $V_u(x)$ とします。同型なので、その余次元は $N_u^{\mathrm{int}}$ の傾きから $h_u$ を引いた値が $x$ 未満である方向数です。

始域と中間空間の欠損割合を

$$
p(x)=\frac{\sum_u\operatorname{codim}V_u(x)}{\Delta},\qquad
z(x)=\frac{\operatorname{codim}(\sum_u A_uV_u(x))}{D'}
$$

と書きます。終域の階数は $D=\operatorname{rk}C>0$ で、保持率を $a=D/D'$ と置きます。

全射 $\rho$ の核の次元は $D'-D$ なので、任意の部分空間 $S$ について

$$
\dim\rho S=\dim S-\dim(S\cap\ker\rho)\ge\dim S-(D'-D).
$$

従って $\operatorname{codim}_D\rho S\le\operatorname{codim}_{D'}S$ です。行列恒等式と前述の像の包含より、$S=\sum_u A_u V_u(x)$ に対して $\rho S\subseteq (C_{\ge x})_{v_0}$ です。終域の傾きが $x$ 未満である割合を $q(x)=1-\operatorname{rk}(C_{\ge x})/D$ と書けば、$Dq(x)\le\operatorname{codim}_D\rho S\le D'z(x)$ となるので

$$
a q(x)\le z(x).
$$

この比較と [中心化射影による階数欠損](#lem-rhp54-centered-projector) が全区間積分の二つの入力です。まず $v=\sqrt e\le1/2$、$p,z\in[0,1]$ なので、同補題の右辺は

$$
z\le 2p+2v+\sqrt{\eta z}
\le 2p+2v+(\eta+z)/2.
$$

最後の不等式は $(\sqrt\eta-\sqrt z)^2\ge0$ によります。従って $aq(x)\le z(x)\le4p(x)+4v+\eta$ となり、前講で仮定した切断欠損の比較が $x=s-t$ で得られます。ここからはこの緩和前の補題を使います。

## 4. 全区間積分

元の始域平均を $s$、上側の広がりを $U$、指数費用の階数加重平均を $\ell$ とします（[RHP53の切断欠損積分](../RHP53/index.md#prop-rhp53-truncated-index) の設定）。

ここで $v=\sqrt e$ は複素埋め込み $v_0$ とは別の誤差パラメータです。$z(x)$ は傾きの有限個の跳びの間で一定なので可積分です。

次の定理ではこの有限模型を一般の可積分な $z$ に拡張し、$B$ は写像 $B_u$ ではなく実数の上界を表します。

[指数による平均傾きの変化](../RHP53/index.md#thm-rhp53-index-slope) により補助格子の高さを引いた傾きの平均は $s-\ell$、上界は $s+U$ です。終域の最小傾きは $s-H$ 以上とします。

<a id="thm-rhp54-full-interval"></a>

<!-- formal-statement-start -->
> **定理（全区間の傾き欠損評価）**
>
> $s\in\mathbb R,\ H,U,\ell,\eta\ge0,\ 0\le v<1,\ 0<a\le1$ とする。有限非空の実数列 $r_j$ の平均が $s-\ell$、各項が $s+U$ 以下で、有限非空の実数列 $t_i$ の各項が $s-H$ 以上とする。後者の平均を $\mu$ とする。区間 $I=[s-H,s+U]$ で $p(x),q(x)$ をそれぞれ $r_j,t_i$ が $x$ 未満である割合とする。可積分関数 $z:I\to[0,1]$ が全ての $x\in I$ で

$$
aq(x)\le z(x),\qquad
z(x)\le\frac{p(x)+v\sqrt{p(x)}}{1-v}+\sqrt{\eta z(x)(1-z(x))}
$$

> を満たすとする。$L=H+U,\ M=\min(L,U+\ell),\ B=(M+v\sqrt{LM})/(1-v)$ とおけば

$$
s-\mu\le\frac1a
\left(\frac{\sqrt{\eta L}+\sqrt{\eta L+4B}}2\right)^2-U.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各傾きが数えられる区間長を足し、二つの比較を積分します。最後に積分された欠損の平方根に関する二次不等式を解きます。

<!-- proof-start -->
### 証明

$L=0$ なら $H=U=0$、終域は全て $s$ 以上なので結論は $s-\mu\le0$ です。以下 $L>0$ とします。

$r_j\le s+U$ なので、$r_j$ が数えられる区間の長さは $\min(L,s+U-r_j)$ です。従って

$$
\int_I p(x)\,dx\le\min(L,s+U-(s-\ell))=M.
$$

終域の各傾き $t_i\ge s-H$ については、数えられる長さが $(s+U-t_i)_+$ です。その平均は $s+U-\mu$ 以上です。$Z=\int_I z(x)\,dx$ と置けば

$$
a(s+U-\mu)\le a\int_I q(x)\,dx\le Z,\qquad 0\le Z\le L.
$$

二乗可積分な実関数の内積 $\langle f,g\rangle=\int_I f(x)g(x)\,dx$ に [Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) を適用します。

有限区間上で $p,z$ は0以上1以下なので、$\sqrt p,1$ と $\sqrt z,\sqrt{1-z}$ はいずれも二乗可積分です。

$$
\int_I\sqrt{p(x)}\,dx\le\sqrt{L\int_I p(x)\,dx}\le\sqrt{LM},
$$

$$
\int_I\sqrt{z(x)(1-z(x))}\,dx
\le\sqrt{Z(L-Z)}\le\sqrt{LZ}.
$$

点ごとの第二の仮定を積分して $Z\le B+\sqrt{\eta LZ}$ を得ます。$y=\sqrt Z\ge0,\ c=\sqrt{\eta L}$ と置くと $y^2-cy-B\le0$、従って

$$
(y-c/2)^2\le c^2/4+B,\qquad
y\le(c+\sqrt{c^2+4B})/2.
$$

右辺は非負なので二乗して $Z$ の上界が得られます。最初の終域比較で $a>0$ を使って割り、$U$ を引けば主張です。
<!-- proof-end -->

実際の周期写像では $v=\sqrt e$ とし、前節の比較を用います。$e=\eta=0$ なら $B=M$ となるため

$$
s-\mu(C)\le M/a-U\le (a^{-1}-1)U+a^{-1}\ell.
$$

特に $a\ge1/2$ なら $s-\mu(C)\le U+2\ell$ です。$a$ は終域の保持率なので、指数費用が全方向に均等に分散すると仮定してはいません。

## 5. 係数2が必要な実例

$F=\mathbb Q(i)$、$O=\mathbb Z[i]$、整数 $m,q\ge2$ とします。$N=O^2$ の二つの直交基底の長さを $1,m$、終域 $C=O$ の基底の長さを1とします。$B(x,y)=y/q$ です。

$N^{\mathrm{int}}=O\oplus qO$、指数は $q^2$、[正規化指数費用](../RHP53/index.md#def-rhp53-integral-source) は $\ell=\log q$ です。

第一座標の格子は、その張る直線と全格子の共通部分なので飽和です。第一座標と直交商は階数1で半安定、基底の長さはそれぞれ1と $m$ です。[Hermitian格子の半安定性とHarder–Narasimhan型フィルトレーション](../RHP18/index.md#def-rhp18-hn) の条件を満たすため、厳密に減少する二つの傾きが列をなします。

元の格子の傾きの列は $(0,-2\log m)$ です。補助格子では商の基底 $(0,q)$ の長さが $mq$ になるため、同じ確認により $(0,-2\log(mq))$ となります。

作用素ノルムは

$$
\sup_{(x,y)\ne0}\frac{|y|/q}{\sqrt{|x|^2+m^2|y|^2}}=\frac1{mq}
$$

で、$x=0,y\ne0$ で達成します。

[写像の高さ](../RHP19/index.md#def-rhp19-map-height) は $F=\mathbb Q(i)$ で複素素点が一つ、$n=2$ なので $h=2\log(1/(mq))=-2\log(mq)$ です。元の平均傾きは $-\log m$、最大傾きは0なので

$$
s=\log m+2\log q,\quad U=\log m,\quad \mu(C)=0.
$$

$D'=2,D=1$ とし、$A=I_2,\rho(x,y)=y,\ J(x,y)=(x,qy)$ を取ります。$q\ge2$ なので $J$ は可逆で、$\rho$ は全射です。$BJ(x,y)=B(x,qy)=y=\rho A(x,y)$ となります。$A^*A=Q=I_2$ なので $e=\eta=0$、$a=1/2$ です。$H=s$ とすれば終域の下端条件も成立します。このとき

$$
s-\mu(C)=\log m+2\log q=U+2\ell.
$$

保持した第二方向に指数損失が全て集中します。このため平均指数に一律係数1を掛ける改善は一般には不可能です。

## 6. 有限形式化が証明している範囲

[FullInterval.lean の固定版](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/audit/full_interval_slopes/FullInterval.lean) では区間を傾きの跳びで分割します。セルの幅を $w_i$、その中での始域欠損割合とframe欠損割合をそれぞれ幅倍した量を $p_i,z_i$ とすれば、例えば $\sqrt{w_i p_i}$ は幅に平方根の割合を掛けた量になります。有限和で上の積分を表せます。

| Lean の命題 | 数学的内容 | 必要な入力 |
| --- | --- | --- |
| meanBound | Cauchy–Schwarzと二次不等式の処理 | 各セルの比較、非負性、総欠損の上界 |
| fullInterval | 傾き列をセルの長さに移す | 加重平均、端点、各セルのframeと終域の比較 |
| zeroDefect | 誤差0で保持率が半分以上の場合 | $U,\ell,L$ の非負性と全区間の上界 |

点ごとのframe比較やフィルトレーション比較が仮定です。これは任意の算術的周期族が実際にその仮定を一様に満たすという定理ではありません。[RHP44の一様高さ](../RHP44/index.md#def-rhp44-uniform-height) と同じく、尺度ごとに使う定数を制御する責務が残ります。

## 7. 演習

<a id="ex-rhp54-a1"></a>
### RHP54-A1 無欠損のframe
- Level: A

$A_1=I_3$ のGram条件で $e=\eta=0$ が許されることを確かめてください。

<!-- solution-start -->
$A_1^*A_1=I_3$ なので第一の差は0です。$Q=I_3$、$\operatorname{tr}Q=3$、$\operatorname{tr}Q^2=3$ で $3^2/3=3$。第二条件も等号です。
<!-- solution-end -->

<a id="ex-rhp54-a2"></a>
### RHP54-A2 全射の余次元
- Level: A

$D'=5,D=3$、部分空間 $S$ の次元が4なら $\dim\rho S$ の下界と規格化余次元の上界を求めてください。

<!-- solution-start -->
核の次元は2なので $\dim\rho S\ge4-2=2$。終域余次元は高々1で、割合は $1/3$ 以下です。元の余次元割合 $1/5$ を $a=3/5$ で割った値も $1/3$ です。
<!-- solution-end -->

<a id="ex-rhp54-a3"></a>
### RHP54-A3 全区間の幅
- Level: A

$s=0,H=2,U=3$、始域傾き $(-4,1,3)$ の計数積分と $\ell$ を求めてください。

<!-- solution-start -->
区間は $[-2,3]$、各寄与は5,2,0なので平均 $7/3$ です。傾きの平均は0、よって $\ell=0$。上界 $M=\min(5,3)=3$ 以下です。
<!-- solution-end -->

<a id="ex-rhp54-a4"></a>
### RHP54-A4 無誤差の係数
- Level: A

$U=2,\ell=3,a=1/2,e=\eta=0$ の場合の簡約上界を求めてください。

<!-- solution-start -->
$(a^{-1}-1)U+a^{-1}\ell=(2-1)2+2\cdot3=8$ です。
<!-- solution-end -->

<a id="ex-rhp54-b1"></a>
### RHP54-B1 中心化射影の計算
- Level: B

$D'=4,P=\operatorname{diag}(1,1,0,0)$、$Q=\operatorname{diag}(1,1,3,3)$ とします。$z,T$ と中心化した二つのノルムを計算してください。

<!-- solution-start -->
$z=2/4=1/2,T=8$。

$P-zI$ の対角は $(1/2,1/2,-1/2,-1/2)$ なので二乗和は1。$Q-TI/4$ の対角は $(-1,-1,1,1)$ なので二乗和は4です。内積は $-2$、実際 $\operatorname{tr}(PQ)-zT=2-4=-2$ で[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)の等号です。
<!-- solution-end -->

<a id="ex-rhp54-b2"></a>
### RHP54-B2 欠損上界の平方完成
- Level: B

$L=4,M=1,v=0,\eta=1,a=1,U=1$ の全区間上界を求めてください。

<!-- solution-start -->
[全区間の傾き欠損評価](#thm-rhp54-full-interval) で $B=1,\sqrt{\eta L}=2,\sqrt{\eta L+4B}=\sqrt8$ です。上界は $(1+\sqrt2)^2-1=2+2\sqrt2$。さらに $Z\le L$ を併用すれば $s-\mu\le4-1=3$ と改善できます。
<!-- solution-end -->

<a id="ex-rhp54-b3"></a>
### RHP54-B3 有限セルへの置換
- Level: B

幅 $w_1=1,w_2=2$ の二セルにおける始域欠損割合を $1/4,1$ とします。$p_i$ と $\sum_i\sqrt{w_ip_i}$ を求め、[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)の上界と比較してください。

<!-- solution-start -->
幅倍した欠損量は $p_1=1\cdot(1/4)=1/4,p_2=2\cdot1=2$、合計 $9/4$。平方根の和は $1/2+2=5/2$。幅の合計3より上界は $\sqrt{3\cdot9/4}=3\sqrt3/2$。二乗比較で $25/4\le27/4$ です。
<!-- solution-end -->

<a id="ex-rhp54-c1"></a>
### RHP54-C1 半階数の鋭さ
- Level: C

第5節の $m=2,q=3$ の模型で、元と補助格子の高さを引いた傾き列、$s,U,\ell,H$ と全区間積分を求めてください。

<!-- solution-start -->
高さは $-2\log6$ です。高さを引いた元の列は $(2\log6,2\log3)$、補助格子では $(2\log6,0)$ です。各パラメータは

$$
s=\log2+2\log3,\quad U=\log2,\quad \ell=\log3,\quad H=s.
$$

区間は $[0,2\log6]$ で、補助格子の欠損割合は内部で $1/2$ です。$A=I_2$ なので $z=p$ であり、積分すると

$$
Z=\tfrac12(2\log6)=\log6=U+\ell.
$$

終域傾きは0、保持率は $1/2$ なので

$$
Z/a-U=2\log6-\log2=s.
$$

従って [全区間の傾き欠損評価](#thm-rhp54-full-interval) は等号です。
<!-- solution-end -->

## 8. 次講

RHP55では一シフト算術入力に必要な同一データと一様な費用の供給を検討します。
