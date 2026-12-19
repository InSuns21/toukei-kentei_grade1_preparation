# RHP53 正規化格子指数と有理周期写像

## 1. 周期写像の分母をどこで払うか

[RHP38の体積規格化周期写像](../RHP38/index.md#def-rhp38-scaled-map) では周期の規格化が重要でした。複素数上で良い写像を構成しても、整数格子を整数格子へ移すとは限りません。例えば標準格子上で座標を $1/3$ 倍すれば、像に分母3が現れます。全座標を3倍して分母を消す代わりに、必要な方向だけ整数格子を小さくすれば、より正確な費用が得られます。

一次資料は [JustRH §13、12月17日固定版](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/JustRH/sec13_period_slopes.tex) の period-index-mean です。以下では [RHP19の写像の高さ](../RHP19/index.md#def-rhp19-map-height) と同じ高さの規約を使います。傾きは [RHP19の第1節](../RHP19/index.md) の倍化傾きです。対数は自然対数です。

## 2. 整数像を持つ最大の部分格子

実数体への埋め込みを持たない数体を総虚数体といいます。総虚数体 $F$ の [整数環](../../ANF/ANF1/index.md#def-anf1-ring-of-integers) を $O$、次数を $n=[F:\mathbb Q]$ とします。

$N,C$ は [Hermitian格子](../RHP18/index.md#def-rhp18-hermitian-lattice) で、$N_F,C_F$ はそれぞれが張る $F$ ベクトル空間です。階数は

$$
d=\operatorname{rk}N=\dim_F N_F>0
$$

とします。ここで有理写像とは $F$ 線形写像 $B:N_F\to C_F$ を指し、整数係数であることは要求しません。

$B$ の像が $C$ に属する元だけを集めます。

元の格子のうちこの条件を満たす最大の部分格子です。$[N:N^{\mathrm{int}}]$ は加法群としての商 $N/N^{\mathrm{int}}$ の位数（指数）です。次の定理で有限性を証明します。その対数を階数と数体の次数で割り、倍化傾きに合わせて2倍することで、一方向当たりの費用を定めます。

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
**定義の確認**：$F=\mathbb Q(i)$ は二つの複素埋め込み $i\mapsto\pm i$ を持つ総虚数体です。

[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) により $O=\mathbb Z[i]$ です。$N=C=O^2$ とし、両埋め込みで標準内積を入れます。二つの標準基底が $F^2$ を張り、内積は正定値で共役埋め込みとも整合するので、Hermitian格子の条件を満たします。

$B(x,y)=(x/3,y)$ は $F$ 線形です。$x,y\in O$ のうち $B(x,y)\in O^2$ となるのは、第二座標には制限がなく、第一座標について $x/3\in O$、すなわち $x\in3O$ となる場合です。従って $N^{\mathrm{int}}=3O\oplus O$ です。制限計量での基底 $(3,0),(0,1)$ の長さは3,1です。

$N/N^{\mathrm{int}}$ は第一座標の剰余で $O/3O$ と同型です。実部・虚部の剰余が独立に3通りずつあるため指数は9です。$n=d=2$ なので

$$
\ell^{\mathrm{int}}=\frac{2\log9}{2\cdot2}=\log3.
$$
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

$N$ は加法群として階数 $nd$ の自由整数格子です。

従って $[N:mN]=m^{nd}$ で、$[N:N^{\mathrm{int}}]$ は有限です。$B$ の整数像条件を満たす任意の部分格子の各元は定義により $N^{\mathrm{int}}$ に属します。これで最大性も示せました。さらに整数像の条件は加法と $O$ 倍で閉じ、有限指数の加法部分群なので有限生成です。$mN$ を含むため元と同じ $F$ 空間を張り、制限計量を入れれば再びHermitian格子です。

有限指数包含は $F$ 上で同じ空間を張り、複素化した空間の計量は制限計量から同じになります。[写像の高さ](../RHP19/index.md#def-rhp19-map-height) は各複素埋め込みでの作用素ノルムから決まります。同じ計量の全ベクトル空間で長さの比を取るので、非零 $B$ の高さも同一です。

指数を $I$ とします。実Minkowski空間の基本領域は $I$ 個の元の基本領域の体積を持つので、共体積は $I$ 倍です。[RHP18のArakelov次数の共体積表示](../RHP18/index.md#def-rhp18-arakelov-degree) を2倍した正規化傾きでは同一数体、同一階数なら共体積以外の項が相殺されます。

$$
\mu(N^{\mathrm{int}})-\mu(N)
=-\frac{2}{nd}\log I=-\ell^{\mathrm{int}}.
$$

最後に [最大傾きの定義](../RHP19/index.md#def-rhp19-extreme-slopes) に従い、非零飽和部分格子 $P\subset N^{\mathrm{int}}$ を取ります。$FP$ は $P$ の張る $F$ 部分空間です。飽和性と比較対象を次の式で表します。

$$
P=N^{\mathrm{int}}\cap FP,\qquad Q=N\cap FP.
$$

包含 $P\subset Q$ は同階数の有限指数包含で、計量は同じです。直前の共体積計算と [最大傾きの定義](../RHP19/index.md#def-rhp19-extreme-slopes) を順に使うと

$$
\mu(P)\le\mu(Q)\le\mu_{\max}(N).
$$

全ての $P$ について上限を取れば結論が従います。
<!-- proof-end -->

## 3. 傾きの費用は各方向に均等ではない

標準計量の $O^2$ を $qO\oplus O$ に縮めます（$q\ge2$ は整数）。二方向の長さは $q,1$ なので傾きは $-2\log q,0$ です。

この二つが実際に傾きの列となることを [Hermitian格子の半安定性とHarder–Narasimhan型フィルトレーション](../RHP18/index.md#def-rhp18-hn) から確認します。

第二座標の部分格子 $0\oplus O$ はその張る直線と全格子の共通部分なので飽和です。商は第一座標 $qO$ と同一視でき、直交性により商計量での基底の長さは $q$ です。両方が階数1なので非零飽和部分格子は自身のみであり、半安定です。[階数1の傾きの計算](../RHP19/index.md#def-rhp19-extreme-slopes) により商までの傾きは順に $0,-2\log q$ で厳密に減少します。よってこの列はフィルトレーションの条件を全て満たします。

平均は $-\log q$ ですが、第一方向だけに $2\log q$ の減少が生じます。

各方向に平均値 $\log q$ を配る推論は成立しません。逆に一括分母 $q$ で全格子を $qN$ に縮めると指数は $q^4$ で費用は $2\log q$ となり、必要な費用の2倍を支払います。

## 4. 元の中心を保つ切断積分

有限非空の添字集合 $W$（周期の族を指定する語の集合）に対し、$u\in W$ ごとのHermitian格子を $N_u$、共通の終域格子を $C$、有理写像を $B_u:(N_u)_F\to C_F$ とします。

各 $N_u$ の階数を $d_u>0$、全階数を $\Delta=\sum_{u\in W}d_u$ とします。$B_u\ne0$ なら高さの上界を $h_u$ とし、零写像の場合は任意の実数 $h_u$ を指定します。元の平均を

$$
s=\frac{1}{\Delta}\sum_u d_u(\mu(N_u)-h_u),\qquad
U=\max_u(\mu_{\max}(N_u)-h_u)-s
$$

とします。平均は最大値以下なので $U\ge0$ です。平均指数費用は $\ell=\Delta^{-1}\sum_u d_u\ell_u^{\mathrm{int}}$ です。

[指数による平均傾きの変化](#thm-rhp53-index-slope) と [RHP19の傾きの列](../RHP19/index.md#def-rhp19-extreme-slopes) より、補助格子の傾きから $h_u$ を引いた全 $\Delta$ 個の数 $z_j$ は平均 $s-\ell$、上界 $s+U$ を持ちます。

元の中心 $s$ を保ったまま、$H$ だけ下の閾値まで積分する場合の費用を求めます。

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

複素埋め込みで行列 $A_u:\mathbb C^{d_u}\to\mathbb C^{D'}$、全射 $\rho:\mathbb C^{D'}\to C_v$、同型 $J_u:\mathbb C^{d_u}\to(N_u)_v$ が $\rho A_u=B_{u,v}J_u$ を満たすとします。

整数像部分格子に替えても、複素化した包含の逆で $J_u$ を運べます。$A_u$ と $\rho$ 自体は変わらないため [RHP39で扱ったモーメント](../RHP39/index.md#thm-rhp39-global-moment) の行列量も変わりません。

終域の次元と保持率を

$$
D=\dim C_v>0,\qquad D'\ge D,\qquad a=D/D'\in(0,1]
$$

とします。ここで $v$ は複素埋め込み、$p(t)$ の $t$ は中心 $s$ から下げる距離です。

$C$ の最小傾きが $s-H$ 以上であり、閾値 $s-t$ 未満の終域傾きの割合が

$$
\frac{\eta+4\sqrt e+4p(t)}{a}
$$

以下だとします。ここで $0\le e\le1/4,\eta\ge0$ は [RHP19のframe条件](../RHP19/index.md#def-rhp19-frame) における誤差です。この比較は周期のGram評価と整数写像による傾きの移送を要する仮定です。次講で導きます。

[切断欠損積分](#prop-rhp53-truncated-index) を代入すれば

$$
s-\mu(C)\le
\frac{(\eta+4\sqrt e)H+4M_{\mathrm{int}}}{a}.
$$

$H=0$ では $M_{\mathrm{int}}=0$ とします。

実際、左辺は終域の $(s-\lambda)_+$ の平均以下であり、最小傾きの仮定によりその平均は $0$ から $H$ の閾値計数の積分です。この計算は規格化された有理周期写像の存在や一様な指数上界を自動的に保証するものではありません。

## 6. 演習

<a id="ex-rhp53-a1"></a>
### RHP53-A1 一座標の分母
- Level: A

$F=\mathbb Q(i)$、$O=\mathbb Z[i]$、$N=C=O^2$ とし、標準基底における写像を $B=\operatorname{diag}(1/5,1)$ とします。[整数像部分格子](#def-rhp53-integral-source) の指数と費用を求めてください。

<!-- solution-start -->
$B(x,y)=(x/5,y)$ なので $B(x,y)\in O^2$ となる条件は $x\in5O$ です。第一座標のみ $5O$ に制限されます。$O/5O$ の位数は $5^2=25$ です。$nd=4$ なので費用は $2\log25/4=\log5$ です。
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

$O=\mathbb Z[i]$ とし、$B(x,y)=((x+y)/3,y)$ を標準 $O^2$ 上で考えます。整数像部分格子の基底と指数を求めてください。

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

$O=\mathbb Z[i]$、標準格子 $N=C=O^2$ を用い、標準基底で $B=\operatorname{diag}(1/2,1)$、$J=\operatorname{diag}(2,1)$、$A=\rho=I_2$ とします。整数像部分格子に替えても行列恒等式が成立することを座標で確認してください。

<!-- solution-start -->
新格子の基底は $(2,0),(0,1)$ です。新基底の係数から元の標準座標への行列が $S=\operatorname{diag}(2,1)$ なので、新座標では

$$
B'=BS=I_2,\qquad J'=S^{-1}J=I_2.
$$

従って $B'J'=I_2=\rho A$ です。ただし $B'=I_2$ は座標行列の等式です。新基底の係数 $(u,w)$ に対して始域の長さは $\sqrt{4|u|^2+|w|^2}$、像の長さは $\sqrt{|u|^2+|w|^2}$ です。

長さの比は1以下で、$u=0,w\ne0$ で1となるため、[指数による平均傾きの変化](#thm-rhp53-index-slope) のノルム不変性を直接確認できます。
<!-- solution-end -->

<a id="ex-rhp53-c1"></a>
### RHP53-C1 指数を平均化する危険
- Level: C

$O=\mathbb Z[i]$、標準格子 $N=C=O^2$ とし、$B=\operatorname{diag}(1/q,1)$、整数 $q\ge2$ とします。指数費用、二方向の傾き、閾値 $-\log q$ 未満の方向数を求め、両方向に同じ費用を配る方法の誤りを説明してください。

<!-- solution-start -->
整数像条件は $x/q\in O$ なので $N^{\mathrm{int}}=qO\oplus O$ です。商 $O/qO$ は整数座標二つの法 $q$ の剰余であり、指数は $q^2$、費用は $\log q$ です。

標準格子の平均傾きは0なので [指数による平均傾きの変化](#thm-rhp53-index-slope) から新しい平均は $-\log q$ です。第3節の直交直和計算では

$$
-2\log q<-\log q<0.
$$

二方向のうち閾値未満は1方向です。均等配分なら両方向が $-\log q$ となり、厳密に未満の方向は0と誤って数えます。したがって平均だけでなく閾値ごとの計数が必要です。
<!-- solution-end -->

## 7. 次講

[RHP54](../RHP54/index.md) では中心の上下を含む全区間の積分を使って、指数費用をより鋭く評価します。
