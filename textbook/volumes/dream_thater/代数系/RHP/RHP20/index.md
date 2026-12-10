# RHP20 theta核と周期写像の高さ

## 1. 整数性を保ちながら大きさを測る

[RHP12の周期への整除性の移送](../RHP12/index.md#prop-rhp12-period-transfer) では有限素点における利得を扱った。ところが整数であっても複素絶対値は巨大になり得る。[RHP19の像の最小傾き不等式](../RHP19/index.md#thm-rhp19-image-slope) に高さが現れるのはそのためである。今回は複素側で核の大きさを計算し、計量の違いを補正して周期写像の高さにまとめる。

総虚数体（実埋め込みを持たない数体）$F$ の次数を $2n$ とし、共役対から一つずつ選んだ $n$ 個の複素素点を $v$ とする。$V_v=V\otimes_{F,v}\mathbb C$ は係数を $v$ で複素数へ拡張した空間である。

計量は [Hermitian格子の計量](../RHP18/index.md#def-rhp18-hermitian-lattice) と同じ正定値Hermitian形式とし、共役埋め込みでは共役を通じて同じ長さになるように整合させる。

$\|B_v\|_{\mathrm{op}}$ は [作用素ノルム](../../../基礎科目/LA/LA6/index.md#def-la6-operator-norm)、すなわち非零入力についての像の長さと入力の長さの比の上限である。RHP19と同じく [無限素点での写像の高さ](../RHP19/index.md#def-rhp19-map-height) を用いる。

$$
h(B)=\frac1n\sum_v\log\|B_v\|_{\mathrm{op}}^2.
$$

長さの対数ではなく二乗長さの対数である。零写像にはこの実数値の高さを定めない。

## 2. 合成と双対計量

[RHP10の格子間theta移送](../RHP10/index.md#def-rhp10-lattice-intertwiner) のような写像を何段も通した後、[条件付きBesselId](../RHP16/index.md#thm-rhp16-bessel-id) に現れる周期との pairing によって線形汎関数を得る。高さの計算では、その出力が元の空間ではなく双対空間にあることが重要である。

$U^\vee$ は $U$ から係数体への線形汎関数の空間（双対空間）である。計量 $H$ に対する双対ノルムは

$$
\|\xi\|_{H^\vee}=\sup_{u\ne0}\frac{|\xi(u)|}{\sqrt{H(u,u)}}
$$

で定める。$H$ の正規直交基底 $e_i$ で $u=\sum_i u_i e_i$ と書くと、$\xi(u)=\sum_i u_i\xi(e_i)$ である。[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)でこの絶対値は $\sqrt{\sum_i|u_i|^2}\sqrt{\sum_i|\xi(e_i)|^2}$ 以下。$\xi\ne0$ なら $u_i=\overline{\xi(e_i)}$ で等号になり、零汎関数でも両辺は0なので

$$
\|\xi\|_{H^\vee}^2=\sum_i|\xi(e_i)|^2.
$$

従って元の空間の二乗長さを4倍すると、分母の長さが2倍になり、汎関数の二乗ノルムは4分の1になる。

<a id="thm-rhp20-chain-height"></a>

<!-- formal-statement-start -->
> **定理（双対計量補正付き合成高さ）**
>
> 次数 $2n$ の総虚数体 $F$ 上の、各複素素点で共役整合な正定値Hermitian計量を備えた有限次元ベクトル空間間の $F$ 線形写像 $K_j:V_{j-1}\to V_j$（$1\le j\le m$）と $P:V_m\to U^\vee$ を取り、合成 $B=PK_m\cdots K_1$ が非零とする。
> 各複素素点 $v$ で $U_v=\bigoplus_p U_{p,v}$ を二つの計量 $H_v,H'_v$ に共通する直交分解とし、非零成分上で
     
$$
H_v|_{U_{p,v}}=\kappa_v\prod_j\lambda_j(p,v)\,H'_v|_{U_{p,v}},
\qquad \kappa_v,\lambda_j(p,v)>0.
$$

> $P$ の出力計量を $(H'_v)^\vee$ としたときの対数二乗ノルムの上界を $b_v$、$K_j$ の対数二乗作用素ノルムの上界を $k_{jv}$ とする。各中間空間の計量は入出力で共通とする。全ての非零成分と素点で $\sum_j\log\lambda_j(p,v)\ge L$ とすれば、$H_v^\vee$ による高さは

$$
h(B)\le \frac1n\sum_v\left(b_v+\sum_j k_{jv}-\log\kappa_v\right)-L.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各写像での伸びを掛け合わせる。最後に双対の二乗長さは元の計量の倍率の逆数になるので、対数の和から計量補正を引く。

<!-- proof-start -->
### 証明

任意の $x\in V_{0,v}$ に対し、作用素ノルムの定義を段ごとに用いると

$$
\|K_j\cdots K_1x\|\le
\|K_j\|_{\mathrm{op}}\|K_{j-1}\cdots K_1x\|.
$$

これを $j=m$ から1まで繰り返し、さらに $P$ を作用させれば、$(H'_v)^\vee$ で測った合成のノルムは $\|P_v\|\prod_j\|K_{jv}\|$ 以下である。

次に $c_{p,v}=\kappa_v\prod_j\lambda_j(p,v)$ と置く。各成分で $H'_v$ の正規直交基底を $e_i$ とすれば、$H_v$ の正規直交基底は $c_{p,v}^{-1/2}e_i$ となる。汎関数 $\xi$ の成分への制限を $\xi_p=\xi|_{U_{p,v}}$ と書く。汎関数 $\xi$ の係数はこの基底で $c_{p,v}^{-1/2}\xi(e_i)$ だから

$$
\|\xi\|_{H_v^\vee}^2
=\sum_p c_{p,v}^{-1}\|\xi_p\|_{(H'_v)^\vee}^2
\le\kappa_v^{-1}e^{-L}\|\xi\|_{(H'_v)^\vee}^2.
$$

この評価を $\xi=P_vK_{mv}\cdots K_{1v}x$ に適用し、入力の二乗長さで割って上限を取る。対数を取ると

$$
\log\|B_v\|^2\le b_v+\sum_j k_{jv}-\log\kappa_v-L.
$$

$B$ が非零なら各埋め込みで非零なので対数は有限である。[無限素点での写像の高さ](../RHP19/index.md#def-rhp19-map-height) に従い平均して結論を得る。
<!-- proof-end -->

例えば $F=\mathbb Q(i)$、全空間が一次元で標準計量のもと $K_1=2,K_2=3,P=1$ とする。出力の元の空間の計量を $H'=1$ から $H=9$ へ変えると、双対ノルムは3分の1。合成のノルムは $6/3=2$、高さは $\log4$ であり、上界 $\log4+\log9-\log9$ と一致する。

## 3. CM周期を平均する

CM（虚二次体の整数環が楕円曲線に作用する場合）では、複素座標と代数的な座標の倍率を知る必要がある。複素平面の格子 $\Lambda=\mathbb Z\omega_1+\mathbb Z\omega_2$ を取り、$\tau=\omega_2/\omega_1$ の虚部を正にする。

面積 $A(\Lambda)$ は基本平行四辺形の実面積である。実座標の二列を $\omega_1,\omega_2$ の実部・虚部で作ると、行列式は $\operatorname{Im}(\overline{\omega_1}\omega_2)$ である。従って向きの仮定から

$$
A(\Lambda)=|\omega_1|^2\operatorname{Im}\tau>0.
$$

Weierstrass不変量を

$$
g_2=60\sum_{\omega\in\Lambda\setminus\{0\}}\omega^{-4},
\qquad
g_3=140\sum_{\omega\in\Lambda\setminus\{0\}}\omega^{-6}
$$

とし、判別式を $\Delta=g_2^3-27g_3^2$ とする。格子点の長さは整数座標のEuclid長さの正定数倍以上なので、二次元格子の指数4,6の級数は絶対収束する。$c\ne0$ に対して各項を $c\omega$ に置き換えると

$$
g_2(c\Lambda)=c^{-4}g_2(\Lambda),\qquad
g_3(c\Lambda)=c^{-6}g_3(\Lambda).
$$

従って $\Delta(c\Lambda)=c^{-12}\Delta(\Lambda)$。ここでの $\Delta$ は楕円曲線の判別式であり、後で使う [数体の判別式](../../ANF/ANF2/index.md#def-anf2-field-discriminant) とは別の量である。次に判別式の非零性を確認する。係数を代数的に正規化する際に、面積だけでは格子の拡大に依存してしまうため、判別式の倍率を組み合わせる。

Dedekindのeta関数は $q=e^{2\pi i\tau}$ として $\eta(\tau)=e^{\pi i\tau/12}\prod_{k\ge1}(1-q^k)$ である。

$|q|<1$ であり、$\sum_{k\ge1}|q|^k<\infty$。十分大きい $k$ では $\log(1-q^k)$ の冪級数の絶対値が $2|q|^k$ 以下なので対数の尾部が絶対収束する。先頭の有限個の因子も非零であり、積は収束し非零。

Jacobiの積公式による $\Delta(\mathbb Z+\mathbb Z\tau)=(2\pi)^{12}\eta(\tau)^{24}$ を古典的入力として使う。$\Delta(\Lambda)=\omega_1^{-12}\Delta(\mathbb Z+\mathbb Z\tau)$ なので、$\omega_1\ne0$ と $\eta(\tau)\ne0$ から $\Delta(\Lambda)\ne0$ である。

<a id="def-rhp20-invariant-area"></a>

<!-- formal-statement-start -->
> **定義（判別式正規化面積）**
>
> 複素平面の階数2格子 $\Lambda$ の面積 $A(\Lambda)$ と上記のWeierstrass判別式 $\Delta(\Lambda)\ne0$ に対し

$$
\mathcal A(\Lambda)=A(\Lambda)|\Delta(\Lambda)|^{1/6}
$$

> を判別式正規化面積とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp20-invariant-area -->
**定義の確認**

$\Lambda=\mathbb Z+i\mathbb Z$ は実線形独立な二基底を持ち、面積1である。$\tau=i$ で $q=e^{-2\pi}\in(0,1)$ であり、上の $\Delta(\mathbb Z+\mathbb Z\tau)=(2\pi)^{12}\eta(\tau)^{24}$ に代入すると $\Delta=(2\pi)^{12}\eta(i)^{24}\ne0$。

これで階数2・正面積・非零判別式の条件を確認した。

$c=2$ とすると各級数の項から $g_2(2\Lambda)=2^{-4}g_2(\Lambda)$、$g_3(2\Lambda)=2^{-6}g_3(\Lambda)$ なので $\Delta(2\Lambda)=2^{-12}\Delta(\Lambda)$。

面積は4倍であり、判別式の絶対値の六乗根は4分の1だから $\mathcal A(2\Lambda)=\mathcal A(\Lambda)$ である。

一般の $c\in\mathbb C^\times$ でも複素乗法 $z\mapsto cz$ の実座標の行列式は $|c|^2$、判別式の倍率は $c^{-12}$ なので打ち消し合う。
<!-- definition-example-end -->

上の積公式により $|\Delta(\Lambda)|^{1/6}=|\omega_1|^{-2}(2\pi)^2|\eta(\tau)|^4$。これと面積の式を [判別式正規化面積](#def-rhp20-invariant-area) の定義に代入すると

$$
\mathcal A(\Lambda)=4\pi^2\operatorname{Im}\tau\,|\eta(\tau)|^4.
$$

虚二次体 $K=\mathbb Q(\sqrt{-d})$、$d>3$ を $3\bmod4$ の素数とし、$\chi$ を判別式 $-d$ の二次Dirichlet指標、$h_K$ をイデアル類数とする。

イデアル類とは [非零分数イデアル](../../ANF/ANF3/index.md#def-anf3-fractional-ideal) を非零体元による倍率の違いを除いて分類したものである。$h_K$ はその有限個の類の個数。各類 $C$ の分数イデアルの複素像を $\Lambda_C$ とする。

$L(s,\chi)$ はDirichlet $L$ 関数で、プライムは複素変数 $s$ についての微分（$L'(1,\chi)=(dL(s,\chi)/ds)|_{s=1}$）を表す。$\gamma$ はEuler定数である。代表を変えても拡大・回転だけなので正規化面積は不変である。

<a id="prop-rhp20-cm-mean"></a>

<!-- formal-statement-start -->
> **命題（CM正規化面積の平均）**
>
> $d>3$ を $3\bmod4$ の素数、$K=\mathbb Q(\sqrt{-d})$、$\chi$ を判別式 $-d$ の二次指標とする。$h_K$ は類数、$\Lambda_C$ は各イデアル類 $C$ の分数イデアルの複素像とする。次の等式が成立する。証明で引用する古典的入力は下に明記する。

$$
\frac1{h_K}\sum_C\log\frac{\mathcal A(\Lambda_C)}{\pi}
=\gamma+\log\frac{2\pi}{\sqrt d}-\frac{L'(1,\chi)}{L(1,\chi)}.
$$

> ここで $\gamma$ はEuler定数、$L(1,\chi)>0$ である。
<!-- formal-statement-end -->

### 証明の見取り図

各イデアル類の部分ゼータを格子の級数に直す。$s=1$ の極と定数項を比較すると面積の対数の平均が得られる。

<!-- proof-start -->
### 証明

$\mathfrak b$ を類 $C^{-1}$ の分数イデアルとする。類 $C$ の整イデアルは $x\mathfrak b^{-1}$（$0\ne x\in\mathfrak b$）であり、同じイデアルを与える元の比は単元である。$d>3$ なので単元は $\pm1$ の2個。

向きを選んだ基底を $\beta_1,\beta_2$、$\tau=\beta_2/\beta_1$ とする。$N(\mathfrak b)$ は正の [イデアルノルム](../../ANF/ANF4/index.md#def-anf4-ideal-norm)（整イデアルの指数を分数イデアルへ乗法的に拡張したもの）である。

[イデアルの共体積公式](../../ANF/ANF5/index.md#thm-anf5-ideal-covolume) を虚二次体（非実埋め込みの対が1、判別式 $-d$）に適用すると面積は $N(\mathfrak b)\sqrt d/2$。これを $|\beta_1|^2\operatorname{Im}\tau$ と等置する。

主イデアル $(x)$ のノルムは $|x|^2$ だから、$x=\beta_1(m+n'\tau)$ に対し

$$
N(x\mathfrak b^{-1})
=\frac{|x|^2}{N(\mathfrak b)}
=\frac{\sqrt d}{2}\frac{|m+n'\tau|^2}{\operatorname{Im}\tau}.
$$

ここで部分ゼータ $\zeta_K(s,C)$ は類 $C$ に属する非零整イデアル $\mathfrak a$ について $N(\mathfrak a)^{-s}$ を足す級数である。各イデアルが二つの元 $x,-x$ に対応するので、$\operatorname{Re}s>1$ では

$$
\zeta_K(s,C)=\frac12(\sqrt d/2)^{-s}Z(\tau,s),
$$

$$
Z(\tau,s)=\sum_{(m,n')\ne(0,0)}
\frac{(\operatorname{Im}\tau)^s}{|m+n'\tau|^{2s}}.
$$

Kroneckerの第一極限公式を次の規格化で引用する。$y=\operatorname{Im}\tau$ とすると

$$
Z(\tau,s)=\frac{\pi}{s-1}
+2\pi\left(\gamma-\log2-\log(\sqrt y|\eta(\tau)|^2)\right)+O(s-1).
$$

$t=s-1$ と置くと $(\sqrt d/2)^{-s}=(2/\sqrt d)(1-t\log(\sqrt d/2)+O(t^2))$。積の定数項には極と一次項の積も寄与する。類ごとに

$$
\zeta_K(s,C)=\frac{\pi}{\sqrt d\,t}
+\frac{\pi}{\sqrt d}
\left(2\gamma-2\log2-\log(y|\eta(\tau)|^4)-\log(\sqrt d/2)\right)+O(t).
$$

全類を足す。他方、古典的分解 $\zeta_K(s)=\zeta(s)L(s,\chi)$ の右辺は

$$
\frac{L(1,\chi)}t+\gamma L(1,\chi)+L'(1,\chi)+O(t).
$$

留数から $L(1,\chi)=h_K\pi/\sqrt d$。定数項をこの正数で割り、$\ell=L'(1,\chi)/L(1,\chi)$ と置くと

$$
\gamma+\ell=2\gamma-2\log2-\log(\sqrt d/2)
-\frac1{h_K}\sum_C\log(y_C|\eta(\tau_C)|^4).
$$

よって最後の平均は $\gamma-\log2-\log\sqrt d-\ell$。逆類への置換は類集合の置換であり、[判別式正規化面積](#def-rhp20-invariant-area) のeta表示で $\log(4\pi)$ を足すと主張の式になる。
<!-- proof-end -->

原稿 §15 の座標直線の傾きは、さらに相対不同イデアルの寄与を含む。$E/K$ をCM体の拡大、$[E:K]=f$ とする。相対不同イデアル $\mathfrak d$ は、整数環のトレース双対 $\{y\in E:\operatorname{Tr}_{E/K}(yO_E)\subset O_K\}$ の逆イデアルである。

原稿と同じく、$\mathfrak d=\mathfrak b\overline{\mathfrak b}$ と分解できると仮定する。$\mathfrak A=\mathfrak b^{-1}$ とし、全ての $K$-埋め込み $\tau:E\hookrightarrow\mathbb C$（ここでは $K$ の固定した埋め込みを延長するもの）の像を含む数体 $M$ へ基底拡大する。

この座標直線の計算での $\tau$ は格子の周期比ではなく体の埋め込みを表し、$\rho$ は $M$ の全ての複素埋め込みを走る。

トレース双対の完全性とその基底拡大を入力とすると、$\mathfrak A^*=\mathfrak A^{-1}\mathfrak d^{-1}$ の各座標が $\tau(\mathfrak A^*)O_M$ を張る。

座標ベクトル $se_\tau$ が元の格子に入る条件は

$$
s\tau(\mathfrak A^*)O_M\subset O_M.
$$

従って座標イデアル $\ell_\tau$ は次の形になる。

$$
\ell_\tau=\tau(\mathfrak A\mathfrak d)O_M
=\tau(\overline{\mathfrak b})O_M.
$$

$M$ が判別式1のCM曲線の係数も含み、全埋め込みでのCMの $j$ 値が各類を同じ回数走るというCM定理を適用できるとする。$j$ は複素格子を相似（非零複素数倍）で分類する不変量であり、ここでは同じ $j$ 値を持つ格子が相似であるという古典的結果も用いる。

$A_\rho$ は $\rho$ で得られる判別式1の周期格子の面積である。従って $A_\rho$ はその類の正規化面積に等しい。

座標直線の計量を $\pi|\rho(s)|^2/A_\rho$ としたとき、非零 $s\in\ell_\tau$ が生成する自由部分格子の指数は $|N_{M/\mathbb Q}(s)|/N(\ell_\tau)$ である。

[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) に代入すれば次数は

$$
\log\frac{|N_{M/\mathbb Q}(s)|}{N(\ell_\tau)}
-\frac12\sum_\rho\log\frac{\pi|\rho(s)|^2}{A_\rho}.
$$

[ノルムの埋め込み表示](../../ANF/ANF2/index.md#thm-anf2-embedding-formulas) により $\sum_\rho\log|\rho(s)|= \log|N_{M/\mathbb Q}(s)|$ なので $s$ の項は相殺される。RHP19の規格化（次数を $[M:\mathbb Q]/2$ で割る）での傾きは

$$
\log\Omega=-\frac{2}{[M:\mathbb Q]}\log N(\ell_\tau)
+\frac1{[M:\mathbb Q]}\sum_\rho\log(A_\rho/\pi).
$$

この傾きは通常の次数を $[M:\mathbb Q]$ で割る規格化の2倍で、RHP19と同一である。イデアルの拡大でノルムは拡大次数乗になり、共役でノルムは保存されるので

$$
\frac{2}{[M:\mathbb Q]}\log N(\ell_\tau)
=\frac{2}{[E:\mathbb Q]}\log N(\mathfrak b)
=\frac{1}{2f}\log N(\mathfrak d).
$$

数体の塔については、原稿の r4:R4:period が引用する相対不同と絶対判別式の関係

$$
|\Delta_E|=d^f N(\mathfrak d)
$$

を外部入力とする。根判別式（絶対判別式の体の次数乗根）$\mathrm{rd}_E=|\Delta_E|^{1/(2f)}$ の対数を取れば

$$
\frac{1}{2f}\log N(\mathfrak d)
=\log\mathrm{rd}_E-\tfrac12\log d.
$$

[CM正規化面積の平均](#prop-rhp20-cm-mean) を第2項に適用すると

$$
\log\Omega=\gamma+\log\frac{2\pi}{\mathrm{rd}_E}-\ell.
$$

これは面積の平均だけではなく有限素点の座標イデアルの指数も取り込んだ量である。

## 4. 核の多項式のノルム

核の多項式を複素側で測る簡単な模型を作る。$N$ 変数、非負整数の多重添字 $\alpha=(\alpha_1,\ldots,\alpha_N)$ に対して $z^\alpha=\prod_i z_i^{\alpha_i}$ と書く。

$z_i=x_i+iy_i$ とし、$d^{2N}z$ は $dx_1\,dy_1\cdots dx_N\,dy_N$ を表す。積分にはこの実Lebesgue測度に $\pi^{-N}e^{-\sum_i|z_i|^2}$ を掛けた重み付き測度を用いる。

本節ではこの重み付き積分で内積を測ると異なる単項式が直交し、次数の増加に階乗が現れることを示す。

<a id="def-rhp20-polynomial-norm"></a>

<!-- formal-statement-start -->
> **定義（Gaussian多項式ノルム）**
>
> $N\ge1$、$f$ を $\mathbb C^N$ 上の複素係数多項式とする。その二乗ノルムを

$$
\|f\|_G^2=\pi^{-N}\int_{\mathbb C^N}|f(z)|^2
e^{-\sum_i|z_i|^2}\,d^{2N}z
$$

> とする。積分は各複素座標の実2次元Lebesgue測度について行う。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp20-polynomial-norm -->
**定義の確認**

$N=1,f(z)=1$ は複素係数多項式である。$z=r e^{i\theta}$（$r\ge0,0\le\theta<2\pi$）では実面積要素は $r\,dr\,d\theta$ になるので、定義の積分は

$$
\pi^{-1}\int_0^{2\pi}\int_0^\infty e^{-r^2}r\,dr\,d\theta
=2\int_0^\infty r e^{-r^2}dr=1.
$$

最後は $r$ の関数 $-e^{-r^2}$ の導関数が $2r e^{-r^2}$ であることと、無限遠で指数関数が0になることから従う。

零でない多項式は連続性から非零値の近くで絶対値が正の下界を持つので積分は正。

一般の多項式では有限個の単項式について $|f(z)|^2\le C(1+\sum_i |z_i|^{2D})$ となる正定数 $C$ と次数上界 $D$ が取れる。

各項はGaussianの減衰により積分可能（次の命題で半径積分を計算する）。この重み付き二乗積分の平方根は内積から誘導されるノルムである。
<!-- definition-example-end -->

<a id="prop-rhp20-factorial"></a>

<!-- formal-statement-start -->
> **命題（Gaussian単項式の階乗評価）**
>
> 有限和 $f(z)=\sum_\alpha a_\alpha z^\alpha$ に対し

$$
\|f\|_G^2=\sum_\alpha |a_\alpha|^2\prod_i\alpha_i!.
$$

> また $k\ge1$ を整数とすれば

$$
k\log k-k+1\le\log(k!)\le k\log k-k+1+\log k.
$$
<!-- formal-statement-end -->

### 証明の見取り図

角度の積分は指数が異なる項を消す。残る半径積分は部分積分で階乗になる。階乗の対数は単調関数の積分で挟む。

<!-- proof-start -->
### 証明

一変数で $z=re^{i\theta}$ とすると $z^a\overline{z^b}=r^{a+b}e^{i(a-b)\theta}$。角度積分は $a\ne b$ なら0、$a=b$ なら $2\pi$。後者で $t=r^2$ と変数変換する。$r>0$ で狭義増加、$dt/dr=2r$ なので[置換積分](../../../基礎科目/RA/RA4/index.md#thm-ra4-substitution)により $dt=2r\,dr$ と書ける。まず有限区間で変換し、端点を0と無限大へ取ると

$$
2\int_0^\infty r^{2a+1}e^{-r^2}dr
=\int_0^\infty t^ae^{-t}dt.
$$

$a=0$ では1。$a\ge1$ では部分積分で境界項 $-t^ae^{-t}$ が両端で0、残りは $a\int_0^\infty t^{a-1}e^{-t}dt$。帰納的に $a!$。変数ごとの積分は絶対収束するので積に分離できる。有限和を展開すると異なる多重添字の項が消え、最初の式を得る。

$\log t$ は $[1,k]$ で単調増加なので

$$
\sum_{j=1}^{k-1}\log j\le\int_1^k\log t\,dt
\le\sum_{j=2}^k\log j.
$$

積分は $k\log k-k+1$。左の和に $\log k$ を足したものが $\log(k!)$ であり、右の和も $\log(k!)$ なので所望の両側評価を得る。
<!-- proof-end -->

原稿の $\phi(w)=w\log w-w$（$w>0$）、$\phi(0)=0$ は階乗対数の主項である。

実際の核で一つの行の全次数が $\nu_i$ の場合、単項式の各指数の階乗の積は $\nu_i!$ 以下となる（多項係数が正整数）。等号は一つの変数に全次数を集中させた場合。全ての係数、項数、格子類の個数を別に制御する必要がある。

例えば $f$ の全単項式が同じ全次数 $w$ を持つ（斉次多項式）とする。$\Omega>0$ のもとで各変数を $\Omega^{-1/2}z_i$ に置き換えると $f(\Omega^{-1/2}z)=\Omega^{-w/2}f(z)$ なので、この重み付き測度は固定したまま二乗ノルムに $\Omega^{-w}$ が掛かり、対数は $-w\log\Omega$ だけ動く。

原稿の核の高さ条件 HK はこの種類の階乗・周期主項と、有限和や座標の比較の誤差を組み合わせたものである。平均周期の公式だけから個々の埋め込みの核のノルム上界は出ない。

具体的に §15 の HK では、$f=[E:K]$ 個のCMラベル $\rho$、$m$ 段、行数 $N$、非負の行重み $\nu_{j\rho i}$ を使う。

階乗計算を適用する実際の単項式の指数は非負整数であり、原稿のHKでは主項の関数 $\phi$ を非負実数の重みにも使っている。

$x>1,\varepsilon>0$ として $L_\varepsilon=x^\varepsilon$、$a=xe^{L_\varepsilon}$、$\Lambda_a=\log(a\mathrm{rd}_E)$ と置く。各段の平均対数二乗ノルムの上界は次の形を要求する。

$$
S_j=\sum_{\rho}\sum_{i=1}^N
\bigl(\phi(\nu_{j\rho i})-\nu_{j\rho i}\log\Omega\bigr)
+C_0(fN^2\Lambda_a+fm^3N^2 L_\varepsilon).
$$

ここで $C_0$ はパラメータに一様な正定数。階乗評価が与えるのは主項と各指数の対数程度の誤差であり、残りの誤差をこの形で抑えるには原稿の K3（積thetaの規格化と平行移動の係数）、K4（次節の平均ノルム）、K5（格子類と重みの計数）が要る。

例えば $q$ 個のブロック $B_i$ の各作用素ノルムが $C$ 以下なら、直和からの和写像について三角不等式と[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)から

$$
\left\|\sum_{i=1}^q B_i x_i\right\|
\le C\sum_{i=1}^q\|x_i\|
\le C\sqrt q\left(\sum_{i=1}^q\|x_i\|^2\right)^{1/2}.
$$

従って直和の標準計量では二乗作用素ノルムの上界は $C^2q$ となり、対数の上界には $\log q$ が加わる。実際の鎖では重み付きの直和で同様の計数が必要になる。

## 5. Weber値とフレームの補正

### 5.1 平均を使う理由

原稿の K4 は零点を指定したtheta関数のノルムの平均を扱う。数体 $M$ の全ての複素埋め込み（共役も別々に数える）$\rho$ で、$\tau_\rho$ はその埋め込みで得られる格子の周期比とする。

$y_\rho=\operatorname{Im}\tau_\rho>0$、$E_\rho=|\eta(\tau_\rho)|>0$、$\Theta_\rho>0$ を指定されたeven theta定数の絶対値、$R_\rho>0$ を核の二乗ノルムとする。

外部入力は次の二式と、全埋め込みで同一の非零代数的整数 $X$ が存在することである。$O_M$ は [整数環](../../ANF/ANF1/index.md#def-anf1-ring-of-integers) である。$X$ はWeberのモジュラー関数のCM値から作る。

$$
\log R_\rho=-\tfrac12\log2-\tfrac12\log y_\rho-2\log\Theta_\rho,
\qquad |\rho X|=(\Theta_\rho/E_\rho)^{12}.
$$

Weber値について原稿が使う多項式は $(T-16)^3-jT=0$ である。$j$ が代数的整数ならこのモニック式の根も代数的整数だが、各埋め込みで同じ $X$ の絶対値になることは別の変換則である。

<a id="prop-rhp20-weber-mean"></a>

<!-- formal-statement-start -->
> **命題（Weber値を用いた平均ノルム評価）**
>
> $M$ を数体、各埋め込み $\rho$ で $y_\rho,E_\rho,\Theta_\rho,R_\rho$ を正数とする。共通の $X\in O_M\setminus\{0\}$ が存在し、

$$
\log R_\rho=-\tfrac12\log2-\tfrac12\log y_\rho-2\log\Theta_\rho
$$

$$
|\rho X|=(\Theta_\rho/E_\rho)^{12}
$$

> を満たすとする。さらに $d>3$ を $3\bmod4$ の素数、$\chi$ を判別式 $-d$ の二次指標、$\ell=L'(1,\chi)/L(1,\chi)$ として

$$
\frac1{[M:\mathbb Q]}\sum_\rho\log(y_\rho E_\rho^4)
=\gamma-\log2-\log\sqrt d-\ell
$$

> が成り立つなら

$$
\frac1{[M:\mathbb Q]}\sum_\rho\log R_\rho
\le\tfrac12(\log\sqrt d-\gamma+\ell).
$$
<!-- formal-statement-end -->

### 証明の見取り図

非零代数的整数の絶対ノルムは1以上である。これは体の整数環上の乗法写像が整数行列で表され、その行列式が非零整数となるためである。そのため各埋め込みでの比の対数ではなく、その全体の和に符号が付く。

<!-- proof-start -->
### 証明

$N_M=[M:\mathbb Q]$ とする。全埋め込みについて積を取り、[ノルムの埋め込み表示](../../ANF/ANF2/index.md#thm-anf2-embedding-formulas) を用いると

$$
0\le\log|N_{M/\mathbb Q}(X)|
=12\sum_\rho(\log\Theta_\rho-\log E_\rho).
$$

従って $\sum_\rho\log\Theta_\rho\ge\sum_\rho\log E_\rho$。最初のノルム式を足し、負の係数に注意して代入すると

$$
\frac{\sum_\rho\log R_\rho}{N_M}
\le-\tfrac12\log2-\frac1{2N_M}\sum_\rho\log(y_\rho E_\rho^4).
$$

仮定の平均式を代入すれば $\log2$ が相殺され、結論になる。
<!-- proof-end -->

[CM正規化面積の平均](#prop-rhp20-cm-mean) の証明で得たeta平均がこの仮定に対応する。各点で $\Theta_\rho\ge E_\rho$ とする必要はない。

### 5.2 内積公式から倍率へ

原稿の HL では Rallis内積公式（theta liftの内積を部分 $L$ 値と局所積分の積で記述する公式）を用いる。抽象的な線形代数部分を確認する。

$T:U\to W$ は有限次元複素内積空間の写像で、ある非零成分 $U_p$ から $W_p$ へ同型に写し、随伴 $T^*:W\to U$ も $W_p$ から $U_p$ へ写すとする。

随伴は内積の等式 $\langle Tx,y\rangle=\langle x,T^*y\rangle$ を満たす写像である。

$TT^*|_{W_p}=a z I$、$az>0$ なら、$x\in U_p$ に対して $T(T^*Tx)=azTx$。制限の単射性から $T^*Tx=azx$ となる。随伴の定義で $y=Tx$ と置けば

$$
\|Tx\|^2=\langle x,T^*Tx\rangle=az\|x\|^2.
$$

従って計量倍率は $az$ である。

実際の Rallis公式の適用には、対象となる保型表現とtheta liftの同定、収束範囲、Petersson内積と測度の一致、局所データと非零性が必要である。

部分 $L$ 値を $z_j$、局所積分の積を $a_j$ として、hook積（表現の最高重みによる定数）の対数 $H_j$ と誤差 $E_j\ge0$ に対し $\log(a_jz_j)\ge H_j-E_j$ が全対象成分で成立するなら、和を取って $L=\sum_j(H_j-E_j)$ が第2節の下界になる。

零成分は最小値を取る対象から除く。

最終 pairing の HP も別の条件である。大きい群の表現を小さい群に制限する分岐写像について、最高重みの組が交錯条件を満たすこと、実際の分岐ベクトルと係数の規格化、局所レベル因子の評価が必要となる。

例えばレベル $T>0$ が次数 $a$ のベクトルの長さを $T^{-a/2}$ 倍する場合、二乗ノルムの対数は $-a\log T$ 動く。整数係数であることだけではこの倍率は従わない。

より具体的に、$GL_N$ の整数最高重み $\lambda_1\ge\cdots\ge\lambda_N$ と $GL_{N-1}$ の重み $\sigma$ を考える。交錯条件は

$$
\lambda_i\ge\sigma_i\ge\lambda_{i+1}\quad(1\le i<N).
$$

分岐則はこの成分の重複度が1で、最後の座標のスカラー作用の指数が

$$
b=\sum_{i=1}^N\lambda_i-\sum_{i=1}^{N-1}\sigma_i
$$

になることを与える。これを古典的入力とする。

分岐写像 $\mathrm{br}$ がその成分上でノルム比 $\beta>0$ の定数倍の等長写像、直交補上で零だと仮定する。

入力側 $V_\lambda$ の最後の座標の二乗長さを $g>0$ 倍すると、入力の該当成分の二乗長さは $g^b$ 倍になる。

これは最後の座標を $g^{1/2}$ 倍するスカラー作用がその成分を $g^{b/2}$ 倍するためである。出力側 $V_\sigma$ の計量は変えない。

$t\ne0$ に対して $t^{-b}\mathrm{br}$ の出力の二乗長さは $|t|^{-2b}$ 倍となる。旧入力計量での二乗長さを $\|x\|_0^2$ とすれば、非零の該当成分上では新しい計量のもとでの比は

$$
\frac{|t|^{-2b}\beta^2\|x\|_0^2}{g^b\|x\|_0^2}
=(g|t|^2)^{-b}\beta^2.
$$

直交補では写像が零であり、入力の二乗長さを加えても比は増えない（新計量でも直交分解を保つと仮定する）。ゆえに $T=g|t|^2$ と置けば二乗作用素ノルムは

$$
\|t^{-b}\mathrm{br}\|^2=T^{-b}\beta^2.
$$

原稿では $\beta^2=c_{\mathrm{Br}}^2\kappa_{\mathrm{Br}}$ とし、整数係数 $c_{\mathrm{Br}}$ と分岐ベクトルのFock二乗長さ比 $\kappa_{\mathrm{Br}}$ を別々に評価する。

各埋め込みでこれらの積の対数が $D_\rho$ 以下、最後の評価写像の対数二乗ノルムが $D_{\mathrm{ev}}$ 以下であれば、テンソル積のノルムが各ノルムの積となる計量のもとで

$$
\log\|P_u\|^2\le-\sum_\rho b_\rho\log T_u+\sum_\rho D_\rho+D_{\mathrm{ev}}.
$$

例えば $T_u\ge1$、頂点ラベル $t$ で $b_t\ge a_t-\delta_t$、他で $b_\rho\ge-\delta_\rho$ とすると、第1項は $-\sum_t a_t\log T_u+\sum_\rho\delta_\rho\log T_u$ 以下。

この正の誤差と係数の対数を抑えるのが HP の役割である。原稿の w3:W3:xi は分岐ベクトルのFockノルム比較を仮定しており、実際の pairing がこの分岐写像を経由することも入力である。

## 6. 高さを傾きに戻す

HK が $\frac1n\sum_v k_{jv}\le S_j$、HP が $\frac1n\sum_v b_v\le-\sum_t a_t\log T_u+E_P$、HL が $L\ge\sum_j H_j-E_\lambda$ を供給したとする。

$a_t$ は非負の重み、$T_u>0$ はレベル、$E_P,E_\lambda\ge0$ は誤差上界である。[双対計量補正付き合成高さ](#thm-rhp20-chain-height) に代入すると

$$
h(B_u)\le-\sum_t a_t\log T_u+\sum_j(S_j-H_j)
+E_P+E_\lambda-\frac1n\sum_v\log\kappa_v.
$$

この値を [像の最小傾き不等式](../RHP19/index.md#thm-rhp19-image-slope) の高さの上界として用いれば、像の最小傾きの下界を得る。

さらに元の出力空間の計量を一様に $\kappa_v$ 倍するだけなら、$O_F$ 線形汎関数の格子（双対計量付き）の傾きは [Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) のGram行列式が階数 $r$ で $\kappa_v^{-r}$ 倍になるため $\frac1n\sum_v\log\kappa_v$ 増え、上の高さは同量減る。

したがって出力の傾きと高さの和にこの共通倍率は残らない。

Adriazola §15 は HK、HP、HL の条件付き導出を行うが、鎖固有の核の係数・類数評価、Weber値の埋め込み整合性、Rallis公式と実際の写像の照合、分岐因子の比較を全て無条件に証明してはいない。次講では別の入力 HT、すなわち基底側の共体積のレベル一様評価を扱う。

## 7. 演習

### Level A

<a id="ex-rhp20-a1"></a>

#### A1. 双対の符号

- Level: A

$F=\mathbb Q(i)$、一次元の写像が標準座標で3倍、出力の元の空間の二乗長さが標準の4倍であるとき高さを求めよ。

<!-- solution-start -->
双対の二乗長さは4分の1なので、像の二乗長さと入力の二乗長さの比は $9/4$。複素素点は一つだから [無限素点での写像の高さ](../RHP19/index.md#def-rhp19-map-height) は $\log(9/4)$。元の計量の倍率を掛けるのではなく割る。
<!-- solution-end -->

<a id="ex-rhp20-a2"></a>

#### A2. 正規化面積

- Level: A

格子を $3i$ 倍したとき面積、判別式の絶対値、正規化面積の倍率を求めよ。

<!-- solution-start -->
実面積は $|3i|^2=9$ 倍。$g_2,g_3$ の級数の各項はそれぞれ $(3i)^{-4},(3i)^{-6}$ 倍なので判別式は $(3i)^{-12}$ 倍、絶対値は $3^{-12}$ 倍。[判別式正規化面積](#def-rhp20-invariant-area) の倍率は $9(3^{-12})^{1/6}=1$。
<!-- solution-end -->

<a id="ex-rhp20-a3"></a>

#### A3. 階乗と直交性

- Level: A

$f(z_1,z_2)=2z_1^2z_2+iz_2^3$ のGaussian二乗ノルムを求めよ。

<!-- solution-start -->
指数 $(2,1)$ と $(0,3)$ は異なり角度積分で交差項は0。[Gaussian単項式の階乗評価](#prop-rhp20-factorial) から

$$
\|f\|_G^2=4\cdot2!\,1!+1\cdot0!\,3!=8+6=14.
$$
<!-- solution-end -->

<a id="ex-rhp20-a4"></a>

#### A4. 周期主項

- Level: A

$\mathrm{rd}_E=2\pi$、$\ell=1$ の形式的な数値例で $\log\Omega$ と次数3の座標変換の対数二乗ノルムへの寄与を求めよ。

<!-- solution-start -->
第3節の座標直線の式（[CM正規化面積の平均](#prop-rhp20-cm-mean) と相対不同の寄与を合成したもの）に代入すると $\log\Omega=\gamma-1$。第4節の座標変換で次数3の二乗ノルムは $\Omega^{-3}$ 倍なので寄与は $-3(\gamma-1)=3(1-\gamma)$。これは数値会計の例であって、その判別式の数体の実在を主張していない。
<!-- solution-end -->

### Level B

<a id="ex-rhp20-b1"></a>

#### B1. 成分ごとの計量

- Level: B

入力・中間空間が標準計量の $\mathbb C^2$ で、出力を双対基底の係数で表示する。$K=\operatorname{diag}(2,1)$、$P=I$、$H'=I$、$H=\operatorname{diag}(9,4)$ とする。双対出力での正確な二乗作用素ノルムと第2節の上界を比較せよ。

<!-- solution-start -->
入力 $(x,y)$ の像は汎関数 $2x e_1^\vee+y e_2^\vee$。$e_i^\vee$ は標準基底の座標を取り出す双対基底である。

$H$ の正規直交基底は $e_1/3,e_2/2$ なので、その上での汎関数の値は $2x/3,y/2$。第2節の双対ノルムの式により像の二乗長さは $4|x|^2/9+|y|^2/4$。

入力の二乗長さで割ると二つの係数の加重平均となり、最大は $4/9$（$y=0$）。

[双対計量補正付き合成高さ](#thm-rhp20-chain-height) の素点ごとの評価では $\kappa=1$、$e^L=\min(9,4)=4$、$\|P\|^2=1,\|K\|^2=4$ なので上界は $4/4=1$。最大伸長方向と最小計量倍率の方向が異なるため等号にならない。
<!-- solution-end -->

<a id="ex-rhp20-b2"></a>

#### B2. 極と定数項

- Level: B

$(A/t+B+O(t))(1-ct+O(t^2))$ の定数項を求め、CM平均の証明でどの定数が生じるか答えよ。

<!-- solution-start -->
$A/t$ と $-ct$ の積が $-Ac$、$B$ と1の積が $B$。その他の積は極 $A/t$ または $O(t)$ なので定数は $B-Ac$。

[CM正規化面積の平均](#prop-rhp20-cm-mean) では $A=\pi,c=\log(\sqrt d/2)$ であり、外側の係数 $1/\sqrt d$ を掛けると $-\pi\log(\sqrt d/2)/\sqrt d$ が生じる。これを落とすと判別式の対数の係数が変わる。
<!-- solution-end -->

<a id="ex-rhp20-b3"></a>

#### B3. 全埋め込みと整数性

- Level: B

$M=\mathbb Q(\sqrt2)$ で $X=1+\sqrt2$ と $Y=1/2$ の絶対ノルムを求め、Weberの平均評価に必要な条件を説明せよ。

<!-- solution-start -->
$X$ はモニック整数係数式 $T^2-2T-1=0$ の根なので [代数的整数](../../ANF/ANF1/index.md#ref-anf1-algebraic-integer) である。共役は $1-\sqrt2$ で積は $-1$。絶対ノルム1なので全埋め込みの対数和は0であり、一方の絶対値は1未満でもよい。

$Y$ の二埋め込みは両方 $1/2$ なので絶対ノルム $1/4$、対数和は負。$Y$ は [有理数の整性判定](../../ANF/ANF1/index.md#prop-anf1-rational-integers) により代数的整数でない。

[Weber値を用いた平均ノルム評価](#prop-rhp20-weber-mean) の非零整数性がないと対数和の符号を確定できない。
<!-- solution-end -->

<a id="ex-rhp20-b4"></a>

#### B4. 随伴の核

- Level: B

$T:\mathbb C^2\to\mathbb C$ を $T(x,y)=2x$ とする。$TT^*,T^*T$ を求め、どの空間で計量倍率4となるか答えよ。

<!-- solution-start -->
随伴 $T^*$ はすべての $u=(x,y)$ と $z$ で $\langle Tu,z\rangle=\langle u,T^*z\rangle$ を満たす写像である。

標準計量（第2変数線形）なら $\overline{2x}z=\overline{x}(2z)+\overline y\,0$ なので $T^*z=(2z,0)$。

従って $TT^*z=4z$、$T^*T(x,y)=(4x,0)$。標準計量での随伴の行列が共役転置になることをこの等式で確認できる。

全入力では倍率4ではなく、第1座標の部分空間に制限すれば $T$ は同型で $\|T(x,0)\|^2=4\|(x,0)\|^2$。第2座標は核である。第5節の単射条件がなければ全入力の計量倍率を結論できない。
<!-- solution-end -->

### Level C

<a id="ex-rhp20-c1"></a>

#### C1. 条件付き高さ会計

- Level: C

$F=\mathbb Q(i)$、二段の写像で $S_1=\log9,S_2=\log16$、$H_1=\log2,H_2=\log3$、$E_\lambda=\log2$、$E_P=0$、唯一の重み $a=2$、レベル $T_u=5$、$\kappa=4$ とする。

HK、HP、HL が成立するという仮定の下で高さの上界と、入力のHermitian格子 $\mathcal L$ の最小傾きが0の場合の像の最小傾きの下界を求めよ。さらに $\kappa$ を2倍した効果を答えよ。

<!-- solution-start -->
HL の下界は $L=\log2+\log3-\log2=\log3$。HP は $-2\log5=-\log25$。HK の二段の和は $\log144$。[双対計量補正付き合成高さ](#thm-rhp20-chain-height) の式から

$$
h(B_u)\le\log144-\log25-\log3-\log4
=\log(12/25).
$$

高さは負にもなり得る。非零の合成と像格子の誘導計量を仮定すれば [像の最小傾き不等式](../RHP19/index.md#thm-rhp19-image-slope) から $\mu_{\min}(B_u(\mathcal L))\ge\log(25/12)$。

$\kappa$ を8に変えると高さの上界は $\log2$ 減少し、双対出力の傾きは $\log2$ 増加する。この二量の和は不変。仮定したHKなどの成立自体はこの数値計算からは出ない。
<!-- solution-end -->

## 8. 参照資料

- J. Adriazola, [The Alpöge Proof of the Riemann Hypothesis, §15](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec15_heights.tex), 2026-11-24固定版、ラベル r4:R4:period, r4:R4:ht, r4:R4:HK, r4:R4:HP, r4:R4:HL, w3:W3:HLprop。Kronecker極限公式・CM定理・Jacobi積公式・Weber値・Rallis公式の入力と、条件付きの会計を区別した。
- N. Yui and D. Zagier, *On the singular values of Weber modular functions*, Math. Comp. 66 (1997), 1645–1662, §1（原稿が参照するWeber値の変換則）。
