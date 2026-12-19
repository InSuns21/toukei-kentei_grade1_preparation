# RHP53 正規化格子指数と有理周期写像

## 1. 周期写像の分母をどこで払うか

[RHP38の体積規格化周期写像](../RHP38/index.md#def-rhp38-scaled-map) では周期の規格化が重要でした。複素数上で良い写像を構成しても、整数格子を整数格子へ移すとは限りません。例えば標準格子上で座標を $1/3$ 倍すれば、像に分母3が現れます。全座標を3倍して分母を消す代わりに、必要な方向だけ整数格子を小さくすれば、より正確な費用が得られます。

一次資料は [JustRH §13、12月17日固定版](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/JustRH/sec13_period_slopes.tex) の period-index-mean です。以下では [RHP19の写像の高さ](../RHP19/index.md#def-rhp19-map-height) と同じく、傾きを通常の正規化傾きの2倍にします。対数は自然対数です。

## 2. 整数像を持つ最大の部分格子

総虚数体 $F$ の整数環を $O$、次数を $n=[F:\mathbb Q]$ とします。$N,C$ は [Hermitian格子](../RHP18/index.md#def-rhp18-hermitian-lattice) で、$N_F,C_F$ はそれぞれが張る $F$ ベクトル空間です。$d=\operatorname{rk}N>0$ とします。ここで有理写像とは $F$ 線形写像 $B:N_F\to C_F$ を指し、整数係数であることは要求しません。

$B$ の像が $C$ に属する元だけを集めます。元の格子のうちこの条件を満たす最大の部分格子です。指数は加法群としての商の位数であり、階数と数体の次数で割ることで一方向当たりの傾きの費用にします。

<a id="def-rhp53-integral-source"></a>

<!-- formal-statement-start -->
> **定義（整数像部分格子と正規化指数費用）**
>
> 総虚数体 $F$（次数 $n=[F:\mathbb Q]$）上のHermitian格子 $N,C$、$d=\operatorname{rk}N>0$、$F$ 線形写像 $B:N_F\to C_F$ に対して、整数像部分格子 $N^{\mathrm{int}}$ と正規化指数費用 $\ell^{\mathrm{int}}$ を
 
$$
N^{\mathrm{int}}=\{x\in N:B(x)\in C\},\qquad
\ell^{\mathrm{int}}=\frac{2\log[N:N^{\mathrm{int}}]}{nd}
$$

> と定める。$N^{\mathrm{int}}$ には $N$ の制限計量を入れる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp53-integral-source -->
**定義の確認**：$F=\mathbb Q(i)$、$O=\mathbb Z[i]$、$N=C=O^2$ とし、標準計量のもとで $B(x,y)=(x/3,y)$ とします。$B$ は $F$ 線形であり、$y$ は常に整数環に属します。第一座標が整数環に属する条件は $x\in3O$ と同値です。従って $N^{\mathrm{int}}=3O\oplus O$ です。$O/3O$ は実部・虚部の剰余を独立に3通りずつ持つので指数9、$n=d=2$ より $\ell^{\mathrm{int}}=\log3$ です。
<!-- definition-example-end -->

<a id="thm-rhp53-index-slope"></a>

<!-- formal-statement-start -->
> **定理（指数による平均傾きの変化）**
>
> 総虚数体 $F$ 上のHermitian格子 $N,C$（$\operatorname{rk}N>0$）と $F$ 線形写像 $B:N_F\to C_F$ に対して、[整数像部分格子](#def-rhp53-integral-source) は有限指数で、$B$ が $C$ に値を取る $N$ の最大部分格子である。各埋め込みで複素化した包含は等長同型で、非零 $B$ の高さは変化しない。倍化した傾きでは

$$
\mu(N^{\mathrm{int}})=\mu(N)-\ell^{\mathrm{int}},
\qquad
\mu_{\max}(N^{\mathrm{int}})\le\mu_{\max}(N).
$$
<!-- formal-statement-end -->

### 証明の見取り図

分母を一括して消せば有限指数性が従います。共体積は指数倍となり、同じ部分空間で比較すると最大傾きは増えません。

<!-- proof-start -->
### 証明

$N$ の有限個の $O$ 生成元 $x_j$ を取ります。$C$ が $C_F$ を張るので、各 $B(x_j)$ は $C$ の元の $F$ 線形結合で表せます。全係数の分母を一つの正整数 $m$ で消せば $mB(x_j)\in C$ です。$B$ の線形性より

$$
mN\subseteq N^{\mathrm{int}}\subseteq N.
$$

$N$ は加法群として階数 $nd$ の自由整数格子です。従って $[N:mN]=m^{nd}$ で、$[N:N^{\mathrm{int}}]$ は有限です。$B$ の整数像条件を満たす任意の部分格子の各元は定義により $N^{\mathrm{int}}$ に属します。これで最大性も示せました。

有限指数包含は $F$ 上で同じ空間を張り、複素化した空間の計量は制限計量から同じになります。作用素ノルムは全ベクトル空間で測るので $B$ の高さも同一です。

指数を $I$ とします。実Minkowski空間の基本領域は $I$ 個の元の基本領域の体積を持つので、共体積は $I$ 倍です。[RHP18のArakelov次数の共体積表示](../RHP18/index.md#def-rhp18-arakelov-degree) を2倍した正規化傾きでは同一数体、同一階数なら共体積以外の項が相殺されます。

$$
\mu(N^{\mathrm{int}})-\mu(N)
=-\frac{2}{nd}\log I=-\ell^{\mathrm{int}}.
$$

最後に非零飽和部分格子 $P\subset N^{\mathrm{int}}$ を取り、$Q=N\cap FP$ とします。$FP$ は $P$ の張る部分空間です。$P\subset Q$ は同階数の有限指数包含で、計量は同じです。直前の共体積計算から $\mu(P)\le\mu(Q)$、[最大傾きの定義](../RHP19/index.md#def-rhp19-extreme-slopes) から $\mu(Q)\le\mu_{\max}(N)$ です。全ての $P$ について上限を取れば結論が従います。
<!-- proof-end -->

## 3. 傾きの費用は各方向に均等ではない

標準計量の $O^2$ を $qO\oplus O$ に縮めます（$q\ge2$ は整数）。二方向の長さは $q,1$ なので傾きは $-2\log q,0$ です。

この直交直和の傾きが実際にこの二つとなる理由は、短い方向 $O$ の傾きが0、商 $qO$ の傾きが $-2\log q$ です。

任意の非零元の長さは1以上、任意の階数1の部分格子の傾きは0以下となるからです（[RHP19の最大・最小傾き](../RHP19/index.md#def-rhp19-extreme-slopes)）。

平均は $-\log q$ ですが、第一方向だけに $2\log q$ の減少が生じます。各方向に平均値 $\log q$ を配る推論は成立しません。逆に一括分母 $q$ で全格子を $qN$ に縮めると指数は $q^4$ で費用は $2\log q$ となり、必要な費用の2倍を支払います。

## 4. 元の中心を保つ切断積分

有限非空の語集合 $W$ に対し、各 $N_u$ の階数を $d_u>0$、全階数を $\Delta=\sum_u d_u$ とします。$B_u$ の高さの上界を $h_u$ とし、元の平均を

$$
s=\frac{1}{\Delta}\sum_u d_u(\mu(N_u)-h_u),\qquad
U=\max_u(\mu_{\max}(N_u)-h_u)-s
$$

とします。平均は最大値以下なので $U\ge0$ です。平均指数費用は $\ell=\Delta^{-1}\sum_u d_u\ell_u^{\mathrm{int}}$ です。

[指数による平均傾きの変化](#thm-rhp53-index-slope) と [RHP19の傾きの列](../RHP19/index.md#def-rhp19-extreme-slopes) より、補助格子の傾きから $h_u$ を引いた全 $\Delta$ 個の数 $z_j$ は平均 $s-\ell$、上界 $s+U$ を持ちます。元の中心 $s$ を保ったまま、$H$ だけ下の閾値まで積分する場合の費用を求めます。

<a id="prop-rhp53-truncated-index"></a>

<!-- formal-statement-start -->
> **命題（指数費用を含む切断欠損積分）**
>
> 有限個の実数 $z_1,\ldots,z_\Delta$（$\Delta>0$）の平均が $s-\ell$、各上界が $s+U$ であり、$U,\ell,H\ge0$ とする。$p(t)=\Delta^{-1}\#\{j:z_j<s-t\}$ とおく。$H=0$ なら積分は0で、$H>0$ なら

$$
\int_0^H p(t)\,dt\le M_{\mathrm{int}}
=\min\left\{H,\frac{H(U+\ell)}{H+U}\right\}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各数が閾値を下回る区間の長さを求め、三つの場合に分けて一本の直線で上から抑えます。

<!-- proof-start -->
### 証明

$H>0$ とします。$x_+=\max(x,0)$ とおけば、一つの $z$ が数えられる区間の長さは $\min(H,(s-z)_+)$ です。端点の等号は積分に影響しません。有限和を積分と交換して

$$
\int_0^H p(t)\,dt=\frac1\Delta\sum_j\min(H,(s-z_j)_+).
$$

各 $z\le s+U$ について右の各項が $H(s+U-z)/(H+U)$ 以下であることを示します。$z\le s-H$ なら右辺は $H$ 以上です。$s-H\le z\le s$ なら右辺と $s-z$ の差は

$$
\frac{HU-U(s-z)}{H+U}=\frac{U(H-s+z)}{H+U}\ge0.
$$

$s\le z\le s+U$ なら左辺は0、右辺は非負です。よって平均を取ると

$$
\frac{H}{H+U}\left(s+U-\frac1\Delta\sum_j z_j\right)
=\frac{H(U+\ell)}{H+U}.
$$

各項は $H$ 以下でもあるので小さい方を取れます。$H=0$ のときは長さ0の区間です。
<!-- proof-end -->

## 5. 周期のframeを変えずに使う

複素埋め込みで行列 $A_u:\mathbb C^{d_u}\to\mathbb C^{D'}$、全射 $\rho:\mathbb C^{D'}\to C_v$、同型 $J_u:\mathbb C^{d_u}\to(N_u)_v$ が $\rho A_u=B_{u,v}J_u$ を満たすとします。整数像部分格子に替えても、複素化した包含の逆で $J_u$ を運べます。$A_u$ と $\rho$ 自体は変わらないため [RHP39で扱ったモーメント](../RHP39/index.md#thm-rhp39-global-moment) の行列量も変わりません。

$D=\dim C_v$、$a=D/D'>0$ とします。$C$ の最小傾きが $s-H$ 以上で、さらに閾値 $s-t$ 未満の終域傾きの割合が $(\eta+4\sqrt e+4p(t))/a$ 以下だとします。この比較は周期のGram評価と整数写像による傾きの移送を要する仮定です。次講で導きます。[切断欠損積分](#prop-rhp53-truncated-index) を代入すれば

$$
s-\mu(C)\le
\frac{(\eta+4\sqrt e)H+4M_{\mathrm{int}}}{a}.
$$

実際、左辺は終域の $(s-\lambda)_+$ の平均以下であり、最小傾きの仮定によりその平均は $0$ から $H$ の閾値計数の積分です。この計算は規格化された有理周期写像の存在や一様な指数上界を自動的に保証するものではありません。

## 6. 演習

<a id="ex-rhp53-a1"></a>
### RHP53-A1 一座標の分母
- Level: A

$F=\mathbb Q(i)$、$B=\operatorname{diag}(1/5,1)$、標準格子 $O^2$ の指数と費用を求めてください。

<!-- solution-start -->
第一座標のみ $5O$ に制限されます。$O/5O$ の位数は $5^2=25$ です。$nd=4$ なので費用は $2\log25/4=\log5$ です。
<!-- solution-end -->

<a id="ex-rhp53-a2"></a>
### RHP53-A2 共通分母との比較
- Level: A

A1で $5N$ に制限した場合の指数費用を求めてください。

<!-- solution-start -->
四つの整数座標を全て5倍するので指数 $5^4=625$、費用は $2\log625/4=2\log5$ です。必要な整数像部分格子の費用より $\log5$ 大きくなります。
<!-- solution-end -->

<a id="ex-rhp53-a3"></a>
### RHP53-A3 重み付き平均
- Level: A

二つの階数が2,3、指数費用が1,4のとき $\ell$ を求めてください。

<!-- solution-start -->
全階数は5、費用総和は $2\cdot1+3\cdot4=14$ なので $\ell=14/5$ です。語数でなく階数で重み付けします。
<!-- solution-end -->

<a id="ex-rhp53-a4"></a>
### RHP53-A4 切断の計算
- Level: A

$H=2,U=3,\ell=1$ のとき $M_{\mathrm{int}}$ を求めてください。

<!-- solution-start -->
$H+U=5$、$H(U+\ell)=8$ です。従って $\min(2,8/5)=8/5$ です。
<!-- solution-end -->

<a id="ex-rhp53-b1"></a>
### RHP53-B1 非対角の分母
- Level: B

$B(x,y)=((x+y)/3,y)$ を標準 $O^2$ 上で考えます。整数像部分格子の基底と指数を求めてください。

<!-- solution-start -->
整数像条件は $x+y=3z$（$z\in O$）です。従って $(x,y)=z(3,0)+y(-1,1)$ と一意に書けます。商は $x+y$ の法3による剰余と同型で、位数9です。費用は $\log3$ です。
<!-- solution-end -->

<a id="ex-rhp53-b2"></a>
### RHP53-B2 切断の鋭さ
- Level: B

$s=0,U=2,H=2$、傾き列 $(-2,-2,2)$ の $\ell$ と実積分を求め、[切断欠損積分](#prop-rhp53-truncated-index) と比較してください。

<!-- solution-start -->
平均は $-2/3$ なので $\ell=2/3$。負の二方向は長さ2、正の方向は0を寄与し、積分は $4/3$ です。上界は $2(2+2/3)/(2+2)=4/3$ で等号です。
<!-- solution-end -->

<a id="ex-rhp53-b3"></a>
### RHP53-B3 複素化した同型
- Level: B

$B=\operatorname{diag}(1/2,1)$、$J=\operatorname{diag}(2,1)$、$A=\rho=I_2$ とします。整数像部分格子に替えても行列恒等式が成立することを座標で確認してください。

<!-- solution-start -->
新格子の基底は $(2,0),(0,1)$ です。新基底の係数から元の標準座標への行列が $S=\operatorname{diag}(2,1)$ なので、新座標では $B'=BS=I_2$、$J'=S^{-1}J=I_2$。従って $B'J'=I_2=\rho A$ です。作用素ノルムは新基底の第一ベクトルの長さ2も考慮して測るため、元の計量上の値1から変わりません。
<!-- solution-end -->

<a id="ex-rhp53-c1"></a>
### RHP53-C1 指数を平均化する危険
- Level: C

$B=\operatorname{diag}(1/q,1)$、$q\ge2$、標準 $O^2$ とします。指数費用、二方向の傾き、閾値 $-\log q$ 未満の方向数を求め、両方向に同じ費用を配る方法の誤りを説明してください。

<!-- solution-start -->
[指数による平均傾きの変化](#thm-rhp53-index-slope) により指数 $q^2$、費用 $\log q$、平均 $-\log q$ です。第3節の直交直和計算で二方向は $-2\log q,0$ なので閾値未満は1方向です。均等配分なら両方向が $-\log q$ となり、厳密に未満の方向は0と誤って数えます。したがって平均だけでなく閾値ごとの計数が必要です。
<!-- solution-end -->

## 7. 次講

[RHP54](../RHP54/index.md) では中心の上下を含む全区間の積分を使って、指数費用をより鋭く評価します。
