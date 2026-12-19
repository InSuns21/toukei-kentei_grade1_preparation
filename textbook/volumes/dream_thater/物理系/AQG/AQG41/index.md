# AQG41 Lorentz型トレースと面積則

## 1. どの面をブラックホールの境界に選ぶか

[AQG40の有限次元の面積分解と熱的重み](../AQG40/index.md#prop-aqg40-area-spectrum)は、有限な物理空間で面積の指数が状態の重みになることを示しました。本講では [原論文 §5.3](https://arxiv.org/html/2611.34924v1#S5.SS3) の式(5.50)–(5.65)を、局所幾何、有限次元の代数、時計切断の漸近評価に分けます。$c=k_B=1$、$G_N,\hbar>0$、計量符号 $(-+++)$ とします。

事象地平線は未来の無限遠へ信号を送れない領域の境界です。将来物質が落下するかどうかによって変わるため、内部のデータだけでは一般に決まりません。一方、閉じた空間的二次元面 $C$ から出る二つの未来向き光的法線 $l,n$ を $g(l,n)=-1$ に規格化すると、面積の相対変化率 $\theta_l,\theta_n$ を測れます。空間的とは面に制限した計量が正定値であること、閉じた面とはコンパクトで境界がないことです。光的法線は面の接ベクトルすべてに直交し、自身の計量による二乗が零になるベクトルです。[AQG10の平均重力時計と面積の下界](../AQG10/index.md#prop-aqg10-average-bound)と同じ光線の面積変化を用います。外向きの膨張が零、内向きが負である面を、本講での限界捕捉面と呼びます。

<a id="def-aqg41-marginal-surface"></a>

<!-- formal-statement-start -->
> **定義（未来外向き限界捕捉面）**
> 閉じた滑らかな空間的二次元面 $C$ と、外向き・内向きの未来光的法線 $l,n$（$g(l,n)=-1$）を取る。それぞれの光線に沿う面積要素の対数微分を $\theta_l,\theta_n$ とするとき、面の全点で

$$
\theta_l=0,\qquad \theta_n<0
$$

> が成立する面を未来外向き限界捕捉面と呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg41-marginal-surface -->
例えば質量 $M>0$ の Schwarzschild 計量を、地平線でも正則な入射座標 $(v,r)$ で書きます。

$$
g=-f(r)dv^2+2dv\,dr+r^2d\Omega^2,\qquad f(r)=1-\frac{2G_NM}{r}.
$$

$d\Omega^2=d\vartheta^2+\sin^2\vartheta\,d\varphi^2$ は単位球面計量です。$C$ は $v,r$ を固定した球面で、$\partial_v,\partial_r$ は他の座標を固定してそれぞれ $v,r$ で偏微分する座標ベクトルです。径方向の計量成分は $g_{vv}=-f,\ g_{vr}=g_{rv}=1,\ g_{rr}=0$ です。角方向との混合成分は零なので、この二つの座標ベクトルは $C$ に直交します。

$r>0$ に対し $l=\partial_v+(f/2)\partial_r$、$n=-\partial_r$ を選びます。計量の双線形性で

$$
g(l,l)=-f+2(f/2)\cdot1+(f/2)^2\cdot0=0,
$$

$$
g(n,n)=0,\qquad g(l,n)=-1-(f/2)\cdot0=-1.
$$

両者は角方向に直交し、外部で未来向きに選んだ向きを地平線まで連続に保ちます。球面上の計量は $r^2d\Omega^2$ なので面積密度は $\sqrt{r^4\sin^2\vartheta}=r^2\sin\vartheta$（極を除いた角座標）です。径方向の微分では角座標を固定します。径方向法線 $X$ に対し、連鎖律から

$$
\theta_X=X(\log(r^2\sin\vartheta))
=\frac{X(r^2)}{r^2}=\frac{2X(r)}r.
$$

角座標の特異点でも面積の相対変化率はこの滑らかな式で与えられます。従って

$$
\theta_l=\frac{f}{r},\qquad
\theta_n=-\frac2r .
$$

$r_h=2G_NM$ なら第一式は零、第二式は負です。

**定義の確認**：誘導計量は半径 $r_h>0$ の球面計量なので空間的で閉じており、定義を全て満たします。$r>r_h$ では外向き膨張は正です。$l\mapsto e^\gamma l,\ n\mapsto e^{-\gamma}n$ でも膨張はそれぞれ正の倍率を受けるだけなので符号条件は保存されます。

<!-- definition-example-end -->

この静的な例では限界捕捉面と事象地平線の球面切断は一致します。一般の時空での一致は仮定しません。[BHT12の非極限静的地平線のEuclid正則周期](../../BHT/BHT12/index.md#thm-bht12-nonextremal-period)は静的背景全体の時間の周期を決める別の議論です。

## 2. 時間発展を閉じると面積が重みになる

以下、非零有限次元の内部 Hilbert 空間 $H$ と非負自己共役面積作用素 $\widehat A$ を仮定します。$S=\widehat A/(4G_N\hbar)$ と置きます。[AQG33の面積による一定ブーストの量子表現](../AQG33/index.md#prop-aqg33-boost-representation)で向き $\sigma=-1$ を選ぶと、実ブーストは

$$
U(\eta)=\exp(i\eta S/(2\pi))
$$

です。有限次元なので固有値ごとの指数を複素 $\eta$ に拡張できます。半回転に対応する $\eta=i\pi$ では

$$
U(i\pi)=e^{-S/2}
$$

となります。

時間発展 $V:H\to K$ が等長なら、切断面 $K$ で状態を完全に足すことは $V^\dagger V=I$ を挿入することです。ここで $\dagger$ は Hilbert 空間の随伴で、等長性とは内積を保存することです。

[AQG34の切断面の恒等分解による振幅合成](../AQG34/index.md#prop-aqg34-identity-composition)を用いて、準備作用素 $C=Ve^{-S/2}$ を閉じると

$$
C^\dagger C=e^{-S/2}V^\dagger Ve^{-S/2}=e^{-S}.
$$

例えば $S=\operatorname{diag}(0,\log 4)$ なら半回転は $\operatorname{diag}(1,1/2)$、閉じた重みは $\operatorname{diag}(1,1/4)$ です。符号を逆にした複素回転では増大する重みになるので、向きの規約と回転の選択を同時に指定します。非等長の時間発展なら途中に $V^\dagger V$ が残ります。ここでの有限次元計算は原論文の貼り合わせと角の解析接続が実現された場合の代数的帰結です。

## 3. 面積項と残りのエントロピー

$Z=\operatorname{Tr}e^{-S}$、$\rho=e^{-S}/Z$ とします。$\operatorname{Tr}$ は正規直交基底での対角成分の和で、$\rho$ は正でトレース1の密度作用素です。密度作用素のエントロピーはその固有確率 $p_i$ の $-\sum_i p_i\log p_i$ です。これは一つの面積固有値の確率だけでなく、その重複度を含む全状態の不確かさを表します。

<a id="prop-aqg41-entropy-split"></a>

<!-- formal-statement-start -->
> **命題（面積重みのエントロピー分解）**
> 非零有限次元Hilbert空間で $S=\widehat A/(4G_N\hbar)$ を非負自己共役作用素、$Z=\operatorname{Tr}e^{-S}$、$\rho=e^{-S}/Z$ とする。自然対数で測った von Neumann エントロピーは

$$
\mathcal S(\rho)=-\operatorname{Tr}(\rho\log\rho)
=\frac{\operatorname{Tr}(\rho\widehat A)}{4G_N\hbar}+\log Z.
$$
<!-- formal-statement-end -->

### 証明の見取り図

固有状態ごとの確率の対数を取り、その確率で平均します。

<!-- proof-start -->
### 証明

[AQG40の有限次元の面積分解と熱的重み](../AQG40/index.md#prop-aqg40-area-spectrum)により、重複を含む面積の無次元固有値を $s_i$ とすると $Z=\sum_i e^{-s_i}>0$、$p_i=e^{-s_i}/Z>0$ です。従って $\log p_i=-s_i-\log Z$。これを代入すれば

$$
-\sum_i p_i\log p_i
=\sum_i p_i s_i+(\log Z)\sum_i p_i
=\operatorname{Tr}(\rho S)+\log Z.
$$

最後に $S$ の定義を戻します。
<!-- proof-end -->

例えば $s_1=s_2=\log 4$ なら $Z=1/2$、確率は双方 $1/2$ です。面積項 $\log 4$ に $\log(1/2)$ を加えて $\log 2$ になります。補正は常に正とは限りません。[BHT9のBekenstein–Hawking面積規格化](../../BHT/BHT9/index.md#def-bht9-area-normalization)と第一項は一致しますが、この等式だけでは $\log Z$ が小さいことは分かりません。

## 4. 時計の切断を動かす

固定された同じ状態族を、許容時計の上限 $L$ だけ変えて数えます。時計と面積は[AQG37で導入した強可換性](../AQG37/index.md#prop-aqg37-area-cap)（全てのスペクトル射影が可換）を満たし、各有限上限で許容空間は有限次元、切断間の埋め込みは両作用素を保存すると仮定します。従って同時固有状態を通し番号 $i$ で数えられます。時計固有値 $t_i\ge0$、無次元面積 $s_i\ge0$、重み $w_i=e^{-s_i}$ とします。

$$
Z(L)=\sum_{t_i\le L}w_i,\qquad
m(L)=\frac{\sum_{t_i\le L} t_iw_i}{Z(L)}
$$

です。$Z(L)>0$ の範囲で $m(L)$ は平均時計です。$F(L)=\int_0^L Z(x)dx$ は切断を連続に動かしたときの積算重みです。

<a id="prop-aqg41-clock-growth"></a>

<!-- formal-statement-start -->
> **命題（時計切断の成長指数）**
> 各有限 $L$ で $\{i:t_i\le L\}$ が有限、$t_i\ge0$、$w_i>0$ とする。ある $L_0>0$ で $F(L_0)>0$ とし、$m(L)/L\to q$（$0\le q<1$）と仮定する。このとき

$$
F(L)=Z(L)(L-m(L))\quad (L\ge L_0),\qquad
\log Z(L)=\left(\frac{q}{1-q}+o(1)\right)\log(L/L_0).
$$

> 任意の固定 $a>0$ に対し $Z(aL)/Z(L)\to a^{q/(1-q)}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

一個の状態が積分に寄与する区間の長さは $L-t_i$ です。その積算重みを微分することで、階段関数の $Z$ を直接微分せずに成長率を計算します。

<!-- proof-start -->
### 証明

各有限区間で和は有限なので項別積分できます。

$$
F(L)=\sum_{t_i\le L}w_i\int_{t_i}^L dx
=L Z(L)-\sum_{t_i\le L}t_i w_i.
$$

$F$ は連続な区分線形関数で、各時計固有値を除いて $F'(L)=dF/dL=Z(L)$ です。$F(L_0)>0$ なので $L\ge L_0$ では $Z(L)>0$ となり、平均 $m(L)$ も定義できます。$L\ge L_0$ では $F>0$ なので $Y(L)=F(L)/L>0$ と置くと

$$
L\frac{d}{dL}\log Y(L)=\frac{L Z(L)}{F(L)}-1
=\frac{m(L)/L}{1-m(L)/L}.
$$

固有値の点では微分を要しません。有限区間ごとに区分して積分できます。右辺を $h(L)$ とすると $h(L)\to p=q/(1-q)$ です。任意の $\delta>0$ に対し十分大きな $R$ 以後では $|h(L)-p|\le\delta$。従って

$$
\left|\int_R^L (h(x)-p)\frac{dx}{x}\right|
\le\delta\log(L/R).
$$

固定区間の積分を加えて $\log Y(L)/\log(L/L_0)\to p$ です。さらに $Y(L)/Z(L)=1-m(L)/L\to 1-q>0$ なので $\log Z-\log Y$ は有界で、第一の漸近結論を得ます。

比の結論では、$a>1$ の場合

$$
\log\frac{Y(aL)}{Y(L)}
=\int_L^{aL}h(x)\frac{dx}{x}\longrightarrow p\log a .
$$

$0<a<1$ なら積分の向きを反転して同じ結果です。$Y/Z$ の比は1へ収束するので $Z(aL)/Z(L)\to a^p$ です。$a=1$ は恒等式です。
<!-- proof-end -->

例えば $t_i=i$（$i=1,2,\ldots$）、$w_i=1$ なら $N=\lfloor L\rfloor$ として $Z(L)=N$、$m(L)=(N+1)/2$ です。従って $q=1/2$、$p=1$ で実際に $Z(aL)/Z(L)\to a$ です。これは時計の模型であって、重力の集束条件を課した面積模型ではありません。

反対に $t_i=i$、時刻 $i$ に $2^i$ 個の状態（各重み1）を持たせると $Z(N)=2^{N+1}-2$ です。差を $j=N-i$ で数え直すと

$$
N-m(N)=\frac{\sum_{j=0}^{N-1}j2^{-j}}{\sum_{j=0}^{N-1}2^{-j}}\le2.
$$

分母は1以上、分子は無限和 $\sum_{j\ge0}j2^{-j}=2$ 以下です。非整数の $L$ についても $N=\lfloor L\rfloor$ との差は1未満なので $q=1$ となり、対数成長の仮定が壊れます。

## 5. Schwarzschild の面積へ戻す

固定 $0<\epsilon<1$ で内向き光円錐を半径 $\epsilon r_h$ において切り、アフィン媒介をそこで規格化します。球対称でせん断がない背景では半径のアフィン変化は一定です。実際、入射座標の $v$ 一定の光線について $g_{rr}=0$、$g_{rv}=1$ は定数で、$\Gamma^a_{rr}=0$ なので $r$ はアフィン媒介になります。その長さは $(1-\epsilon)r_h$ です。

量子状態では [AQG37の許容時計からの面積スペクトル上限](../AQG37/index.md#prop-aqg37-area-cap) の仮定のもとで、同時測定値は

$$
(1-\epsilon)\sqrt{A_i/(4\pi)}\le t_i\le L
$$

を満たします。平均面積から $r_h^2=\langle A\rangle_L/(4\pi)$ を定め、$x=(1-\epsilon)r_h/L$ と置きます。$t_i^2\le Lt_i$ と下界を二乗した式を平均すれば

$$
x^2\le\frac{\langle t^2\rangle_L}{L^2}\le\frac{m(L)}{L}.
$$

一方、原論文(5.53)の半古典的仮定は

$$
\langle t-(1-\epsilon)\sqrt{A/(4\pi)}\rangle_L=o(r_h)
$$

です。確率重み付きの Cauchy–Schwarz により $\langle\sqrt A\rangle_L\le\sqrt{\langle A\rangle_L}$ なので

$$
\frac{m(L)}L\le x+o(1).
$$

$x$ が一定の $0<x<1$ に近づき、平均時計比の極限 $q$ が存在すれば $x^2\le q\le x<1$ です。極限の存在と半古典的仮定は別個の要請であり、集束だけからは従いません。

[時計切断の成長指数](#prop-aqg41-clock-growth)に $\ell_P=\sqrt{G_N\hbar}$、$\bar s=\pi r_h^2/\ell_P^2$ を代入します。$L/r_h$ が一定の正数に近づくので

$$
\log(L/L_0)=\frac12\log\bar s+O(1).
$$

よって [面積重みのエントロピー分解](#prop-aqg41-entropy-split) は

$$
\mathcal S(\rho_L)=\bar s+\frac{q}{2(1-q)}\log\bar s+o(\log\bar s)
$$

になります。これが式(5.65)の条件付き導出です。$q$ の数値を幾何だけから確定してはいません。

面積帯の状態数も確認できます。$s_*=\pi L^2/((1-\epsilon)^2\ell_P^2)$ とすると $\sqrt{s_i/s_*}\le t_i/L$ です。上記の平均遅延の仮定は両者の差の平均が $o(1)$ であることを意味します。差が $\delta>0$ を超える確率は平均差を $\delta$ で割った値以下なので零に近づきます。[時計切断の成長指数](#prop-aqg41-clock-growth) から $\Pr(t/L\le b)=Z(bL)/Z(L)\to b^p$（$0<b<1$）。$\sqrt{s/s_*}\le t/L$ と差の確率評価で挟めば、$p>0$ のとき

$$
\Pr(s/s_*\le a)\longrightarrow a^{p/2},\qquad 0<a<1.
$$

実際、上側は $\Pr(t/L\le\sqrt a+\delta)+\Pr(t/L-\sqrt{s/s_*}>\delta)$、下側は $\Pr(t/L\le\sqrt a)$ で、最後に $\delta\downarrow0$ とします。$a=1$ では全状態が入ります。従って $0<d<a\le1$ の帯 $(a-d)s_*<s_i\le as_*$ の確率は正の定数へ近づきます。$N_a$ を $s_i\le as_*$ の状態数とすると

$$
Z(L)e^{(a-d)s_*}\Pr((a-d)s_*<s\le as_*)\le N_a\le e^{as_*}Z(L).
$$

両辺の対数を $s_*$ で割ると $\log Z(L)/s_*\to0$ です。$d\downarrow0$ として $\log N_a/s_*\to a$ が従います。式(5.63)–(5.64)もこの追加の平均遅延条件を使います。

## 6. 演習

<a id="ex-aqg41-a01"></a>

### 演習 AQG41-A1：膨張の符号
- Level: A
- 問題: $G_NM=2$ の Schwarzschild 球面 $r=4,8$ における二つの膨張を求めよ。

<!-- solution-start -->
**詳細解答。** $f=1-4/r$ です。$r=4$ なら $f=0$、$\theta_l=0$、$\theta_n=-2/4=-1/2$。従って [未来外向き限界捕捉面](#def-aqg41-marginal-surface) です。$r=8$ なら $f=1/2$、$\theta_l=1/16$、$\theta_n=-1/4$ なので限界ではありません。
<!-- solution-end -->

<a id="ex-aqg41-a02"></a>

### 演習 AQG41-A2：角の半回転
- Level: A
- 問題: $S=\operatorname{diag}(\log2,\log8)$ とする。$U(i\pi)$ と $C^\dagger C$（$V$ 等長）を求めよ。

<!-- solution-start -->
**詳細解答。** [AQG33の面積による一定ブーストの量子表現](../AQG33/index.md#prop-aqg33-boost-representation) の符号を本講と同じに取ると $U(i\pi)=e^{-S/2}=\operatorname{diag}(1/\sqrt2,1/\sqrt8)$。$V^\dagger V=I$ なので $C^\dagger C=e^{-S}=\operatorname{diag}(1/2,1/8)$ です。
<!-- solution-end -->

<a id="ex-aqg41-a03"></a>

### 演習 AQG41-A3：面積と確率
- Level: A
- 問題: $S=\operatorname{diag}(0,\log3)$ の $Z,\rho,\mathcal S$ を求めよ。

<!-- solution-start -->
**詳細解答。** $Z=1+1/3=4/3$、$\rho=\operatorname{diag}(3/4,1/4)$ です。平均無次元面積は $(\log3)/4$。 [面積重みのエントロピー分解](#prop-aqg41-entropy-split) より $\mathcal S=(\log3)/4+\log(4/3)=\log4-(3/4)\log3$ です。
<!-- solution-end -->

<a id="ex-aqg41-a04"></a>

### 演習 AQG41-A4：時計の積算
- Level: A
- 問題: $t=(1,3)$、$w=(1,1/2)$、$L=4$ とする。$Z,m,F$ を計算せよ。

<!-- solution-start -->
**詳細解答。** $Z=3/2$、重み付き時計和は $1+3/2=5/2$ なので $m=5/3$。 [時計切断の成長指数](#prop-aqg41-clock-growth) の積算恒等式を適用します（この恒等式自体には漸近仮定は不要で、ここでは $Z(4)>0$）。$F=(3/2)(4-5/3)=7/2$。直接積分でも $(4-1)+(4-3)/2=7/2$ です。
<!-- solution-end -->

<a id="ex-aqg41-b01"></a>

### 演習 AQG41-B1：二次成長する時計模型
- Level: B
- 問題: $t=i$ に $i$ 個の重み1の状態がある模型で $q,p$ を求めよ。

<!-- solution-start -->
**詳細解答。** $N=\lfloor L\rfloor$ とすると $Z=N(N+1)/2$。重み付き時計和は $\sum_{i=1}^N i^2=N(N+1)(2N+1)/6$ です。従って $m=(2N+1)/3$、$m/L\to2/3$。 [時計切断の成長指数](#prop-aqg41-clock-growth) の $p=q/(1-q)=2$ は直接の $Z\sim L^2/2$ と一致します。
<!-- solution-end -->

<a id="ex-aqg41-b02"></a>

### 演習 AQG41-B2：集束からの範囲
- Level: B
- 問題: $\epsilon=1/4$、$L=3r_h/2$ で本文の半古典的平均遅延条件と極限の存在を仮定する。$q$ と対数係数の範囲を求めよ。

<!-- solution-start -->
**詳細解答。** $x=(3/4)/(3/2)=1/2$ なので $x^2=1/4$、$x=1/2$。 [AQG37の許容時計からの面積スペクトル上限](../AQG37/index.md#prop-aqg37-area-cap) の支持条件と平均遅延の評価を用いると $1/4\le q\le1/2$ です。関数 $q/(2(1-q))$ の微分は $1/(2(1-q)^2)>0$ なので係数は $1/6$ 以上 $1/2$ 以下です。
<!-- solution-end -->

<a id="ex-aqg41-b03"></a>

### 演習 AQG41-B3：時間発展の仮定
- Level: B
- 問題: $S=\operatorname{diag}(0,\log2)$、$V=\operatorname{diag}(1,1/2)$ とする。閉じた重みを計算し、なぜ面積だけで決まらないか説明せよ。

<!-- solution-start -->
**詳細解答。** $V^\dagger V=\operatorname{diag}(1,1/4)$。$C=Ve^{-S/2}=\operatorname{diag}(1,1/(2\sqrt2))$ ですから $C^\dagger C=\operatorname{diag}(1,1/8)$ です。本来の $e^{-S}=\operatorname{diag}(1,1/2)$ とは異なります。 [AQG34の切断面の恒等分解による振幅合成](../AQG34/index.md#prop-aqg34-identity-composition) 自体は成り立ちますが、時間発展が等長でないため $V^\dagger V$ を恒等作用素に置けません。
<!-- solution-end -->

<a id="ex-aqg41-c01"></a>

### 演習 AQG41-C1：時計分布から状態数まで
- Level: C
- 問題: 本文の仮定のもと $q=2/3$ とする。面積帯 $s_*/4<s\le s_*/2$ の極限確率、面積則の対数係数、$N_{1/2}$ の対数成長率を求めよ。

<!-- solution-start -->
**詳細解答。** [時計切断の成長指数](#prop-aqg41-clock-growth) より $p=2$ です。平均遅延条件を使った面積比の累積確率は $a^{p/2}=a$ へ収束するので指定帯の確率は $1/2-1/4=1/4$。対数係数は $p/2=1$ です。

任意の $0<d<1/2$ について、帯 $((1/2-d)s_*,s_*/2]$ の確率は $d$ に近づきます。その帯の各状態の重みは高々 $e^{-(1/2-d)s_*}$ です。従って本文の上下界から

$$
\frac12-d\le\liminf\frac{\log N_{1/2}}{s_*}
\le\limsup\frac{\log N_{1/2}}{s_*}\le\frac12 .
$$

ここで $\log Z/s_*\to0$ と、帯の確率の対数を $s_*$ で割ると零になることを使いました。$d\downarrow0$ により極限は $1/2$ です。これは全状態が面積上限付近に集中するという主張ではありません。熱的重みと重複度を両方使った結論です。
<!-- solution-end -->

## 7. 次の講義へ

時計の成長指数が分かれば面積則の補正が求まります。次講では、背景の周囲の二次揺らぎが与える行列式とその正則化を学び、係数の計算に必要な条件を整理します。
