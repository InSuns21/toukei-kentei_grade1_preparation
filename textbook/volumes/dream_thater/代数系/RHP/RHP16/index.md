# RHP16 Bessel–Poincaré級数と周期写像

前提講座：[RHP15 Hecke損失と格子の余長](../RHP15/index.md)、[RHP12 局所鎖と保型周期による評価の整除性](../RHP12/index.md)、[AFR18 Rankin–Selberg積分と積L関数](../../AFR/AFR18/index.md)、[AFR21 周期積分・seesaw identity](../../AFR/AFR21/index.md)。

## 1. 整除性を持つ写像を複素内積で測りたい

前講までの格子の余長と局所利得は有限素点での情報だった。[局所鎖の周期付値への移送](../RHP12/index.md#prop-rhp12-period-transfer)では、周期を返す写像に整除性を運んだ。今度は無限素点で、その写像がどれだけ多くの独立な方向を測るかを知りたい。周期の値を共通の内積空間での内積へ翻訳できれば、次講で行列の大きさや階数を調べられる。

一つの群の部分群に沿う周期積分を、群全体の関数と試験関数の積分へ書き直す道具が Poincaré 級数である。さらに二種類の theta 持ち上げの間で積分を移すことで、別の群で定義した周期の関係式をこの内積へ運ぶ。Adriazola の再構成 §14（末尾に掲げる固定版） のうち、級数の展開、二段ずつの seesaw 移送、周期と内積の比例を順に扱う。実際の保型空間に属すること、局所核の恒等式、非零性および体上の構成は、明示する入力とする。

## 2. 周期を組み込んだ級数

$F$ を総実数体、$E/F$ を [CM拡大](../RHP6/index.md#def-rhp6-cm-field)（総実数体の総虚二次拡大）とし、$V$ を [CM数体上のHermitian空間](../RHP7/index.md#def-rhp7-cm-hermitian) とする。

形式は第二変数線形、第一変数共役線形で、全ての相手との値が零になるベクトルは零に限られる。$G=\mathrm U(V)$ はその形式を保つ $E$ 線形可逆変換の群である。正定値性は非退化性より強く、$V$ には要求しない。

$\mathbb A$ は $F$ のアデール、$\mathbb A_f$ はその有限素点部分で、$G(\mathbb A)=G_\infty\times G(\mathbb A_f)$ と書く。

$[G]=G(F)\backslash G(\mathbb A)$ とする。左商は左からの群作用の軌道の集合であり、関数を商上で積分するには代表元を変えても値が変わらないことが必要である。

ここで使う Bessel 部分群は $S=N\rtimes H$。$N$ はユニポテント群（線形表示で全固有値が1となる群）、$H=\mathrm U(W)$ は全実素点で正定値の Hermitian 空間 $W$ のユニタリ群とする。

半直積では各元を一意に $na$ と書け、$H$ は $N$ に共役で作用する。積は $(n,a)(n',a')=(na n'a^{-1},aa')$。

$\psi:N(\mathbb A)\to\mathbb C^\times$ は絶対値1の連続群準同型（指標）で、$N(F)$ 上1、$H(\mathbb A)$ の共役で不変とする。

部分群 $L=N,H,S$ について $[L]=L(F)\backslash L(\mathbb A)$、$L_\infty$ をその無限素点成分と書く。

まず $[N]$ と $[H]$ を有限体積とする。測度は Haar 測度（群の左平行移動に不変な測度）から作り、$S$ 上では $ds=dn\,da$ と規格化する。

Adriazola の設定でこれが可能な理由は次の通りである。$H$ は非自明な $F$ 有理指標を持たない（指標は行列式を経由してノルム1トーラスの指標となる）。従って $N$ の Lie 代数への共役作用の行列式は1であり、$dn$ を保存する。

$N$ と $H$ の左右 Haar 測度が一致することから $S$ も同じ性質を持つ。この性質をユニモジュラーという。$G$ もユニモジュラーである。

ユニポテント群のアデール商のコンパクト性と、異方的ユニタリ群のアデール商のコンパクト性はここでは外部定理として使う。$W$ が正定値であるから、$F$ 上の非零等方ベクトルは存在しない。この仮定が後者の適用に必要である。

$N(F)$, $H(F)$ の基本領域をそれぞれ選ぶと、$na$ の形で $[S]$ の代表を選べる。まず $a$ を $H(F)$ の左作用で基本領域へ移し、その際 $n$ は共役される。次に $n$ を $N(F)$ の左作用で基本領域へ移す。共役が $dn$ を保存するので、$[S]$ 上の積分はこの順に $[N]$ と $[H]$ で積分できる。

既習の[周期積分](../../AFR/AFR21/index.md#def-afr21-period)と同様に、部分群に沿って関数を測る。ただしここでは共役を明示するため、次の周期は両入力に線形な規約を採る。$\theta$ は有界可測な左 $G(F)$ 不変関数、$\Psi$ は有界可測な左 $H(F)$ 不変関数とする。

<a id="def-rhp16-bessel-period"></a>

<!-- formal-statement-start -->
> **定義（Bessel周期）**
>
> 上記の $N,H,\psi,\theta,\Psi$ に対して

$$
\mathfrak b(\Psi,\theta)=
\int_{[H]}\int_{[N]}
\theta(na)\psi(n)\Psi(a)\,dn\,da
$$

> を Bessel周期とする。
<!-- formal-statement-end -->

$n$ の代表元を左から $n_0\in N(F)$ で変えても $\theta,\psi$ は不変である。$a$ を $h_0a$ に変えると $nh_0a=h_0(h_0^{-1}nh_0)a$ となる。$h_0$ は $G(F)$ に属し、$n'=h_0^{-1}nh_0$ は $N(F)$ を保つ共役による商の変数変換である。測度と指標が保存されるので

$$
\int_{[N]}\theta(nh_0a)\psi(n)\,dn
=\int_{[N]}\theta(n'a)\psi(n')\,dn'.
$$

$\Psi(h_0a)=\Psi(a)$ も使えば外側の被積分関数は $[H]$ 上で定まる。周期の絶対値は $\operatorname{vol}[N]\operatorname{vol}[H]\|\theta\|_\infty\|\Psi\|_\infty$ 以下である。ここで $\|\cdot\|_\infty$ は有界な代表関数の絶対値の上限を表す。

<!-- definition-example-start: def-rhp16-bessel-period -->
**定義の確認**

有限模型で $G=N=\mathbb Z/3\mathbb Z$、$H=\{0\}$、有理点に相当する部分群を $\{0\}$ とし、測度を確率測度とする。

$\psi(n)=e^{2\pi i n/3}$、$\theta(n)=\overline{\psi(n)}$、$\Psi=2$ とすれば $\psi$ の絶対値は1、共役不変性は群が可換なので成立し、指標の積は $\psi(n+n')=\psi(n)\psi(n')$ であり、各項は $\theta(n)\psi(n)\Psi=2|\psi(n)|^2=2$。確率測度では積分は三点の平均なので周期は2である。

$\theta=1$ では $\omega=e^{2\pi i/3}$ とすると $(1-\omega)(1+\omega+\omega^2)=1-\omega^3=0$ かつ $\omega\ne1$ なので、周期は $2(1+\omega+\omega^2)/3=0$ になる。正しい指標成分を選ぶ機能が見える。

有理点に対応する部分群が自明なので、$\theta,\Psi$ の左不変性と $\psi$ の自明性は成立する。有限群の全関数は有界可測で、$[N]$ と $[H]$ の体積はともに1である。従って定義のすべての条件を確認してから周期を計算できている。
<!-- definition-example-end -->

級数の各項の元になる可測関数を種関数と呼ぶ。有限素点ではコンパクト開部分群 $K_2\subset G(\mathbb A_f)$ とそのユニタリ指標 $\chi$、点 $x\in G(\mathbb A_f)$ を選ぶ。

無限素点では $H_\infty$ の有限次元ユニタリ表現 $\sigma$ を持つ空間 $V_\sigma$ と、可測関数 $W_0:G_\infty\to V_\sigma$ を用意する。

$\psi_\infty$ は $\psi$ の無限素点成分への制限である。同じ記号 $\sigma$ で $S_\infty$ への拡張を表し、$\sigma(nh)=\psi_\infty(n)\sigma(h)$ と置く。半直積の積と指標の共役不変性により

$$
\begin{aligned}
\sigma((n,h)(n',h'))
&=\psi_\infty(nhn'h^{-1})\sigma(hh')\\
&=\psi_\infty(n)\psi_\infty(n')\sigma(h)\sigma(h')\\
&=\sigma(nh)\sigma(n'h')
\end{aligned}
$$

となり、絶対値1のスカラーとユニタリ写像の積なのでこの拡張もユニタリである。$W_0(sy)=\sigma(s)W_0(y)$ と仮定すれば $\|W_0(sy)\|=\|W_0(y)\|$ で、そのノルムは $S_\infty\backslash G_\infty$ 上の関数となる。

列形式 $T$ は $V_\sigma$ から $[H]$ 上の可測関数への線形写像で、$T(\sigma(h)\xi)(a)=T(\xi)(ah)$（$h\in H_\infty$、$a\in H(\mathbb A)$）と $\lvert T(\xi)(a)\rvert\le C_T\|\xi\|$ を満たす。可測な種関数 $\Phi_T$ は $G_\infty\times S(\mathbb A_f)xK_2$ に台を持ち、右から $K_2$ を作用させると $\chi(k)$ 倍され、次式を満たすものとする。

$$
\Phi_T(na(y,x))=\psi(n)T(W_0(y))(a).
$$

この式で矛盾なく定まる種関数の存在を入力とする。例えば有限模型で $G=N=\mathbb Z/3\mathbb Z$、$H$ と有限部分を自明、$W_0(y)=\psi(y)$、$V_\sigma=\mathbb C$、$T(\xi)=2\xi$ と置けば、$\Phi_T(n+y)=2\psi(n+y)$ が全条件を満たす。

一般の場合も $n_0a_0\in S(F)$ による左移動では、$n_0a_0na=(n_0a_0na_0^{-1})(a_0a)$ となる。種関数の式を使うと

$$
\Phi_T(n_0a_0na(y,x))
=\psi(n_0)\psi(a_0na_0^{-1})T(W_0(y))(a_0a)
=\Phi_T(na(y,x)).
$$

最後は指標の自明性・共役不変性と $T$ の値が $[H]$ 上の関数であることによる。台を含む集合 $G_\infty\times S(\mathbb A_f)xK_2$ は左 $S(\mathbb A)$ 不変で、右 $K_2$ 同変性もあるので、この集合の外も含め $\Phi_T$ は左 $S(F)$ 不変である。

<a id="def-rhp16-bessel-poincare"></a>

<!-- formal-statement-start -->
> **定義（Bessel–Poincaré級数）**
>
> 上の種関数 $\Phi_T$ について、各剰余類の代表に右から $g\in G(\mathbb A)$ を作用させた値を左剰余類ごとに加える。絶対収束する点で

$$
P_T(g)=\sum_{\gamma\in S(F)\backslash G(F)}
\Phi_T(\gamma g)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp16-bessel-poincare -->
**定義の確認**

例として $G=\mathbb Z/6\mathbb Z$、$\Gamma=\{0,2,4\}$、$\Delta=\{0\}$ を $G(F),S(F)$ の代わりに使う。

$N,H$ を自明、無限部分を $G$ として種関数 $\Phi(g)$ を $g=0$ のとき2、$g=1$ のとき1、その他0と置く。

$P(g)=\Phi(g)+\Phi(g+2)+\Phi(g+4)$ は偶数類で2、奇数類で1となる。$\Gamma$ の左移動は和の添字を並べ替え、商上の関数になっている。有限模型なので絶対収束も成り立つ。

$\Phi$ は $\Delta$ に関して左不変で、有限部分とその指標は自明である。$V_\sigma=\mathbb C$ とし、無限部分の $W_0=\Phi$、$T(\xi)=\xi$（一点上の定数関数）と取る。

$H,N$ が自明なので $W_0$ の同変条件と $T$ の移動条件は恒等式となり、$C_T=1$ とできる。よって種関数の条件を満たし、三項の和で定義した級数は全点で絶対収束する。
<!-- definition-example-end -->

## 3. 展開を正当化する

[正則カスプ形式のRankin–Selberg展開](../../AFR/AFR18/index.md#thm-afr18-unfolding)でも、和の添字に合わせて基本領域を移し、一つの広い領域で積分した。今回もまず絶対値を積分する。$\nu$ を $S_\infty\backslash G_\infty$ の商測度、$c$ を $S(\mathbb A_f)\backslash S(\mathbb A_f)xK_2$ の商測度とする。後者は $K_2$ の連続像なのでコンパクトであり、開集合でもあるから $0<c<\infty$。

以下では、各商について Haar 測度の商積分公式が成立するように測度を選ぶ。すなわち部分群方向の積分を先にし、残りの商方向で積分すると元の積分に一致する（Weil の商積分公式）。離散群については計数測度を用いる。群がユニモジュラーであることは、この不変商測度を使うための仮定である。ここでは商は標準的な局所コンパクト第二可算群とその閉部分群から作る。

<a id="thm-rhp16-unfold"></a>

<!-- formal-statement-start -->
> **定理（Bessel級数の絶対収束と展開）**
>
> 第2節の種関数の条件、上記の商積分公式と有限体積条件に加えて

$$
I_W=\int_{S_\infty\backslash G_\infty}\|W_0(y)\|\,d\nu(y)<\infty
$$

> とする。すると $P_T$ はほとんど至る所絶対収束し、$[G]$ 上可積分で右 $(K_2,\chi)$ 同変である。有界な左 $G(F)$ 不変関数 $\theta$ が $\theta(gk)=\overline{\chi(k)}\theta(g)$ を満たすなら、$R_h\theta(g)=\theta(gh)$ として

$$
\int_{[G]}\theta(g)P_T(g)\,dg
=c\int_{S_\infty\backslash G_\infty}
\mathfrak b(T(W_0(y)),R_{(y,x)}\theta)\,d\nu(y).
$$

> 両側は絶対収束する。
<!-- formal-statement-end -->

### 証明の見取り図

基本領域の和を広い商に変え、さらに部分群方向と残りの方向に分ける。有限素点の積分は正の定数 $c$ となる。無限素点の積分には $I_W$ を使う。

<!-- proof-start -->
### 証明

$G(F)$ の可測基本領域を $\mathcal D$ とする。左剰余類の代表の集合を $D$ とすると $\bigcup_{\gamma\in D}\gamma\mathcal D$ は $S(F)$ の基本領域である。実際、任意の点は $\delta\gamma g$（$\delta\in S(F),g\in\mathcal D$）と書ける。異なる代表で同じ左軌道になるなら基本領域の一意性から同じ $g$、さらに同じ左剰余類となる。

非負の左 $S(F)$ 不変可測関数 $f$ に対して [Tonelliの定理](../../../解析系/F0/F0-00D2C/index.md#thm-tonelli)と左不変性を使うと

$$
\int_{[G]}\sum_{\gamma\in D} f(\gamma g)\,dg
=\sum_{\gamma\in D}\int_{\gamma\mathcal D}f(h)\,dh
=\int_{S(F)\backslash G(\mathbb A)}f.
$$

最後の商を $[S]$ と $S(\mathbb A)\backslash G(\mathbb A)$ に沿って積分する。$f=|\Phi_T|$ とすると右 $K_2$ 不変である。

$F_f(g)=\int_{[S]}f(sg)\,ds$ と書けば、$s_0\in S(\mathbb A)$ に対して $s'=ss_0$ と変数を移せる。$S$ はユニモジュラーなので右移動は商測度を保存し、$F_f(s_0g)=F_f(g)$ である。

有限部分の台の商は $xK_2$ の像であり、右 $K_2$ 不変性から各無限素点代表 $y$ について $F_f((y,xk))=F_f((y,x))$。そこで第2節の種関数の式を代入すると、

$$
\begin{aligned}
\int_{[G]}\sum_\gamma|\Phi_T(\gamma g)|\,dg
&=c\int_{S_\infty\backslash G_\infty}
\int_{[H]}\int_{[N]}|T(W_0(y))(a)|\,dn\,da\,d\nu(y)\\
&\le c\,\operatorname{vol}[N]\,\operatorname{vol}[H]\,C_T I_W.
\end{aligned}
$$

右辺が有限だから、非負の和はほとんど至る所有限であり、$P_T$ の絶対値もその和以下である。

右から $\gamma_0\in G(F)$ を剰余類の添字に掛ける操作は全単射なので、$g\mapsto\gamma_0g$ で非負和と級数の値は変わらない。$g\mapsto gk$（$k\in K_2$）でも非負和は変わらず、級数は各項の $\chi(k)$ 倍となる。

従って発散点集合は両移動で不変な零測度集合であり、そこで $P_T=0$ と定めれば左不変性・右同変性を保った可積分な代表関数が得られる。代表元を変えても $\Phi_T$ の左 $S(F)$ 不変性により各項は同じである。

次に $f=\theta\Phi_T$ を考える。絶対値の積分は上の評価の $\|\theta\|_\infty$ 倍以下である。$\theta$ の右指標と $\Phi_T$ の右指標の積は1なので、積を $[S]$ に沿って積分した関数も有限部分の商上で一定となる。実部と虚部の正部分・負部分はいずれも可積分である。各非負部分に上の基本領域の分割と商方向への積分を適用する。[Fubiniの定理](../../../解析系/F0/F0-00D2C/index.md#thm-f0-00d2c-02) で積分を交換すれば

$$
\begin{aligned}
\int_{[G]}\theta P_T
&=\int_{S(F)\backslash G(\mathbb A)}\theta\Phi_T\\
&=c\int_{S_\infty\backslash G_\infty}\int_{[H]}\int_{[N]}
\theta(na(y,x))\psi(n)T(W_0(y))(a)\,dn\,da\,d\nu(y).
\end{aligned}
$$

$\theta(na(y,x))$ は $R_{(y,x)}\theta(na)$ であるから、[Bessel周期](#def-rhp16-bessel-period) の定義を代入すれば主張の右辺となる。
<!-- proof-end -->

この証明が与えるのは $L^1([G])$ までである。例えば $0<t<1$ 上の $t^{-2/3}$ は積分が3だが、二乗の積分は発散する。従って保型形式の Hilbert 空間に $P_T$ が属することは別に確かめる必要がある。

<a id="prop-rhp16-period-relations"></a>

<!-- formal-statement-start -->
> **命題（局所周期の関係式の移送）**
>
> 同じ群、指標、種関数の設定と $W_0,x,c$ を持つ有限個の $T_i,\theta_i$ が [Bessel級数の絶対収束と展開](#thm-rhp16-unfold) の仮定を満たすとする。複素係数 $\alpha_i$ について、全ての $\xi\in V_\sigma$ と $y\in G_\infty$ で

$$
\sum_i\alpha_i\mathfrak b(T_i(\xi),R_{(y,x)}\theta_i)=0
$$

> なら $\sum_i\alpha_i\int_{[G]}\theta_iP_{T_i}=0$。$\xi$ については張る集合上で確認すれば十分である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

各 $T_i$ と周期は $\xi$ に線形なので、張る集合上の関係は全空間で成立する。特に $\xi=W_0(y)$ を代入できる。[Bessel級数の絶対収束と展開](#thm-rhp16-unfold) を各項に適用し、有限和を積分内へ入れると、共通定数 $c$ を掛けた零関数の積分となる。
<!-- proof-end -->

## 4. 二段ずつの seesaw による関係式の移送

[seesaw identity](../../AFR/AFR21/index.md#thm-afr21-seesaw-identity) は、整合する核を使った二重積分の順序交換により、持ち上げを周期の反対側へ移せることを示す。今回の鎖では二段を一組として扱う。この節の $n$ は群元ではなく非負整数で、段数を $m=2n+2$ とする。下から数えたレベル $j=2k$ と Bessel 周期の階数 $\rho$ は $j+2\rho+2=m$ を満たす。二段上へ移ると $j$ は2増え、$\rho$ は1減る。

原資料では各組 $s$（局所指標・基点等の選択の一組）に対して、レベル $j$ の列 $\psi'$ と行関数の族 $G$ の周期を

$$
p_j^\rho(\psi',G;y,v)=
\sum_{\alpha\in \mathrm{Ch}_j}
\mathcal B_j^\rho
\bigl(\mathrm{rd}_j(\alpha,\psi',y),
\mathrm{tr}(e_{j,\alpha})G(v)\bigr)
$$

と書く。ここで $\mathrm{Ch}_j$ は有限なラベル集合、$\mathrm{rd}_j$ は列と枠の選択 $y$ から得る試験関数、$v$ は無限素点の表現ベクトル、$\mathcal B_j^\rho$ は第2節の形の周期である。$\mathrm{tr}(e)f=\sum_g e(g)R_gf$ は有限和の平行移動であり、$G(v)$ は $v$ に線形に依存する保型関数とする。

二段の計算には次のデータを使う。$\iota_j$ は上のレベルから下への theta 持ち上げ、$S_j,K_j$ は許された列の範囲を保って列を移す写像であり、二段上への列は $K_{j+1}K_jS_j\psi'$ となる。$\Theta_j$ は核を積分して得る持ち上げで、$\mathrm{It}_j$ は無限素点の[Fock模型](../RHP10/index.md#def-rhp10-fock-translation) の多項式ベクトル $P$ と上段の表現ベクトル $v$ のテンソル積を下段の表現ベクトルに移す写像である。原資料の T1 は

$$
\Theta_j(G(v);P)=c_I(j)(\iota_jG)(\mathrm{It}_j(P\otimes v))
$$

という規格化であり、$c_I(j)\ne0$ とする。

二段の局所積分 T2 は、二つの商（Jacobi 部分群と Bessel 部分群による商）での反復積分を共通の核 $C$ で書き直す。原資料では $C=\mathrm{op}_j\mathrm{ctr}(\Psi_1,\Psi_2)$、つまり二つの共通核を縮約して作用素を施したものを使う。局所計算と核の一致を入力として、その絶対収束と値を確認する仕組みは次の通り。

有限素点のうち非自明なねじれのある集合を $Q$ とする。外側と内側の積分で $Q$ 以外の方向の台がコンパクト開部分群の像に含まれ、その方向で被積分関数が一定とする。コンパクト開部分群 $K_\ell$ と対応する部分群 $R_\ell$ の交わりの Haar 測度を使うと、商の体積は

$$
\nu_\ell=\frac{\operatorname{vol}K_\ell}
{\operatorname{vol}(K_\ell\cap R_\ell)}.
$$

これは $K_\ell$ 上で商積分公式を使ったとき、各ファイバーの体積が分母になるからである。

局所積分が絶対収束し、積分の台・不変性が両方の方向で成り立つ場合、内側を積分して $\nu_{j+2}$ 倍、外側を積分して $\nu_{j+1}$ 倍を得る。従って体積係数は $\kappa_j=\nu_{j+1}\nu_{j+2}>0$。

局所核の基点移動の係数を $\mathrm{sc}_j,\mathrm{sc}_{j+1}$、ねじれ素点・レベル・残る局所核の係数を $c_Q,c_G,c_T$ とすると（この節の $c_T$ は局所核の係数で、第2節の大文字 $C_T$ とは異なる）、T2 の全係数は

$$
c_V(j)=\kappa_j\,\mathrm{sc}_j\,\mathrm{sc}_{j+1}\,c_Q\,c_G\,c_T.
$$

正の $\kappa_j$ 以外の各係数が全て非零のときに限り $c_V(j)$ は非零になる。具体的に $\nu_{j+1}=4/2,\nu_{j+2}=9/3$、$\mathrm{sc}_j=2,\mathrm{sc}_{j+1}=-1,c_Q=3,c_G=c_T=1$ なら $c_V(j)=6\cdot2\cdot(-1)\cdot3=-36$ である。絶対収束は局所積分の絶対値に同じ有限体積を掛けて確認する。ここでの体積計算だけから局所核の一致や無限素点での収束が従うわけではない。

T3 は共通核 $C$ を読み出し関数へ作用させたとき、上段の枠 $y'$ ごとの有限和になるという入力である。この有限和の係数 $a(y')$ は $s$ に依存しない一方、前に掛かる $c_K(j)c_K(j+1)$ は $s$ に依存してよい。T2 と T3 の結合では、上段と下段の周期をそれぞれ

$$
\begin{aligned}
A_i(y',w)&=p_{j+2}^{\rho-1}(K_{j+1}K_jS_j\psi'_i,G_i;y',w),\\
D_i(y,v)&=p_j^\rho(\psi'_i,\iota_j\iota_{j+1}G_i;y,v)
\end{aligned}
$$

と置く（各周期は組 $s_i$ のデータで計算する）。以下ではこの関係を抽象化する。

<a id="prop-rhp16-double-step"></a>

<!-- formal-statement-start -->
> **命題（二段周期関係の移送）**
>
> 有限個の組 $s_i$ とレベル $j+2$ の周期関数 $A_i(y',w)$ を取る。$D_i(y,v)$ はレベル $j$ の二段持ち上げ後の周期とし、係数を次のように置く。

$$
\begin{aligned}
b_i&=c_I(j;s_i)c_I(j+1;s_i),\\
d_i&=c_V(j;s_i)c_K(j;s_i)c_K(j+1;s_i)
\end{aligned}
$$
>
> 二段局所積分の値が任意の無限素点データ $(a,a',P_1,P_2,y,w)$（$a,a'$ は群方向のパラメータ、$P_1,P_2$ は二段の多項式ベクトル、$y$ は枠、$w$ は上段の表現ベクトル）に対して

$$
J_i=d_i\sum_{y'}a(y')A_i(y',\tau_{a'}w)
$$

> と書け、有限和の係数 $a(y')$ とベクトル変換 $\tau_{a'}$ が全ての $i$ で共通とする。さらに次を仮定する。
>
> - 全無限素点データで $\sum_i\alpha_i J_i=0$ なら、絶対収束する残りの積分と T1 の二段適用により $\sum_i\alpha_i b_iD_i(y,v)=0$ が $v=\mathrm{It}_j(P_1\otimes\mathrm{It}_{j+1}(P_2\otimes w))$ で成立する。
> - これらの $v$ 上で周期の有限線形関係を確認すれば全 $v$ で成立する。
>
> このとき全 $y',w$ で $\sum_i\alpha_i d_i A_i(y',w)=0$ なら全 $y,v$ で $\sum_i\alpha_i b_i D_i(y,v)=0$。
<!-- formal-statement-end -->

### 証明の見取り図

組ごとに異なる係数を含んだまま、共通の核の展開係数だけを和の外に出す。

<!-- proof-start -->
### 証明

固定した無限素点データについて

$$
\sum_i\alpha_i J_i
=\sum_{y'}a(y')\sum_i\alpha_i d_i A_i(y',\tau_{a'}w)=0.
$$

最後の等号は上段の仮定を $w$ の代わりに $\tau_{a'}w$ で用いた。第一の仮定の T1 は具体的に

$$
\Theta_j(\Theta_{j+1}(G_i(w);P_2);P_1)
=b_i(\iota_j\iota_{j+1}G_i)
(\mathrm{It}_j(P_1\otimes\mathrm{It}_{j+1}(P_2\otimes w)))
$$

なので、局所積分の関係を残りの積分へ移すと、下段で係数 $b_i$ の付いた周期の和が消える。第二の仮定を使って全ベクトルに拡張する。
<!-- proof-end -->

例えば $d_1=2,d_2=3$、$A_1(y')=3y',A_2(y')=2y'$、$\alpha=(1,-1)$ とすると、上段の関係は $6y'-6y'=0$。$y'=1,2$、共通の係数 $a(1)=1,a(2)=4$ では $J_1=2(3+4\cdot6)=54$、$J_2=3(2+4\cdot4)=54$。第二の組だけ $a(2)=5$ に変えると $J_2=66$ となり、移送は破れる。

最上段にはもう一つの群 $\mathrm U(T)$ 上の周期が現れる。原資料 T4–T5 では最上段の有限和が、組に依存しない枠とベクトルの係数を掛けたスカラー $\mathrm{tail}_i$ へ還元される。従って最後の二段も同じ移送を行える。

<a id="prop-rhp16-chain"></a>

<!-- formal-statement-start -->
> **命題（seesaw鎖の係数会計）**
>
> $m=2n+2$ とし、各組 $s_i$ で $b_{ik}=c_I(2k)c_I(2k+1)$、$d_{ik}=c_V(2k)c_K(2k)c_K(2k+1)$（$0\le k\le n$）とする。全 $b_{ik}$ は非零とする。各段で [二段周期関係の移送](#prop-rhp16-double-step) が成立し、最上段では $c_{Pi}\mathrm{tail}_i$ が上段周期の代わりに同じ移送条件を満たすとする。
>
> 次の定数を置く。

$$
c_{\mathrm{top},i}=c_{Pi}\prod_{k=0}^n d_{ik},
\qquad
c_{\mathrm{bot},i}=\prod_{k=0}^n b_{ik}.
$$

> $\sum_i\alpha_i c_{\mathrm{top},i}\mathrm{tail}_i=0$ なら、最下段の鎖全体の周期 $D_{i0}$ について全ての枠・ベクトルで $\sum_i\alpha_i c_{\mathrm{bot},i}D_{i0}=0$ が成り立つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$D_{ik}$ をレベル $2k$ から上の持ち上げを全て行った周期とする。$D_{i,n+1}=c_{Pi}\mathrm{tail}_i$ と形式的に置く。レベル $2k$ の直上で

$$
\sum_i\alpha_i
\left(\prod_{\ell<k}d_{i\ell}\right)
d_{ik}
\left(\prod_{\ell>k}b_{i\ell}\right)D_{i,k+1}=0
$$

とする。空積は1である。最初 $k=n$ ではこれは仮定である。[二段周期関係の移送](#prop-rhp16-double-step) における係数を $\alpha_i(\prod_{\ell<k}d_{i\ell})(\prod_{\ell>k}b_{i\ell})$ と選ぶと

$$
\sum_i\alpha_i
\left(\prod_{\ell<k}d_{i\ell}\right)
\left(\prod_{\ell\ge k}b_{i\ell}\right)D_{ik}=0.
$$

これは $k-1$ における上段の関係そのものとなる。$k=n,n-1,\ldots,0$ と繰り返すと $k=0$ で全ての $d$ が $b$ へ置き換わり、結論となる。
<!-- proof-end -->

例えば $m=4$ では $k=0,1$、下段から見た階数は1と0である。その直上の尾は形式的な上端であって、負の階数のBessel周期を定義するわけではない。$d=(2,3)$、$b=(5,7)$、$c_P=11$ なら $c_{\mathrm{top}}=66,c_{\mathrm{bot}}=35$。一つの項の係数は移送の順に $2\cdot3\cdot11$（尾の係数）、$2\cdot7$（レベル2の係数）、$5\cdot7$（レベル0の係数）となる。

### 正定値側の周期との比較

原資料の D1–D6 を用いて、鎖の尾のスカラーから正定値側の周期へ移る。$t$ を局所データの組、$\mu_0$ を基準の組とする。$\mathrm{perCol}_t(\varphi,F)$ は正定値側の鎖の周期、$\mathcal R_F$ は $F$ に対応する不定値側の行形式、$\mathfrak b_u(\varphi,\mathcal R;y,v)$ は不定値側の下段の周期である。ここで $\varphi$ は列ベクトルである。

列を二段上へ送る操作を $\mathrm{up}_{k+1}=K_{2k+1}K_{2k}S_{2k}\mathrm{up}_k$、$\mathrm{up}_0$ を恒等写像とし、$\mathrm{col}_0(t,\varphi)$ を最下段の列、$\mathrm{col}_m$ を最上段の列への対応とする。以下の条件は実際の保型形式についての入力である。

- D1：$\mathrm{col}_0(t,\varphi)$ は許された列で、下段の $p_0^n$ は $\mathfrak b_u(\varphi,\mathcal R;y,v)$ と一致する。
- D2：$F$ を表す上段の関数 $G_F$ について、$\mathrm{tail}(\mathrm{col}_m\mathrm{col}_0(t,\varphi),G_F)=\mathrm{perCol}_t(\varphi,F)$。
- D3：$G_F$ を鎖に沿って持ち上げた値が $\mathcal R_F$ となる。
- D4：基準の組 $\mu_0$ で、許された任意の行 $\mathcal R$ を鎖の持ち上げで表せる。対応する上段の関数を $G_{\mathcal R}$ とする。
- D5：列空間上の線形全単射 $S_{\mathrm{col}}$ がノルムを $r>0$ 倍し、共通の非零定数 $\varsigma$ で

$$
\mathrm{tail}(\mathrm{up}_{n+1}\mathrm{col}_0(t,\varphi),G)
=\varsigma\,\mathrm{tail}(\mathrm{col}_m\mathrm{col}_0(t,S_{\mathrm{col}}\varphi),G).
$$

- D6：各組で $c_{\mathrm{top}}(t)\ne0$。

$U_u=S_{\mathrm{col}}^{-1}$ と置く。$S_{\mathrm{col}}U_u\varphi=\varphi$ なので $\|\varphi\|=r\|U_u\varphi\|$、従って $\|U_u\varphi\|=\|\varphi\|/r$。T1 と D6 によって次の $c(t)$ は非零である。

$$
c(t)=\frac{c_{\mathrm{top}}(t)\varsigma}{c_{\mathrm{bot}}(t)}.
$$

任意の行 $\mathcal R$ に対する補助周期を

$$
p_{\mathcal R}(\varphi)=
\frac{c_{\mathrm{top}}(\mu_0)}{c_{\mathrm{bot}}(\mu_0)}
\mathrm{tail}(\mathrm{up}_{n+1}\mathrm{col}_0(\mu_0,U_u\varphi),G_{\mathcal R})
$$

とする。D5 に $U_u\varphi$ を代入し、D2 を使うと

$$
\begin{aligned}
&\frac{c_{\mathrm{top}}(t)}{c_{\mathrm{bot}}(t)}
\mathrm{tail}(\mathrm{up}_{n+1}\mathrm{col}_0(t,U_u\varphi),G_F)\\
&=\frac{c_{\mathrm{top}}(t)\varsigma}{c_{\mathrm{bot}}(t)}
\mathrm{tail}(\mathrm{col}_m\mathrm{col}_0(t,\varphi),G_F)\\
&=c(t)\mathrm{perCol}_t(\varphi,F).
\end{aligned}
$$

従って、有限個の組と列・行について

$$
\sum_i\alpha_i p_{\mathcal R_i}(\varphi_i)
+\sum_k\beta_k c(t_k)\mathrm{perCol}_{t_k}(\varphi'_k,F_k)=0
$$

が成り立てば、[seesaw鎖の係数会計](#prop-rhp16-chain) において係数をそれぞれ $\alpha_i/c_{\mathrm{bot}}(\mu_0)$、$\beta_k/c_{\mathrm{bot}}(t_k)$ と選べる。上段の仮定は直前の関係そのもので、下段では $c_{\mathrm{bot}}$ が消え、D1、D3、D4 により

$$
\sum_i\alpha_i\mathfrak b_u(U_u\varphi_i,\mathcal R_i;y,v)
+\sum_k\beta_k\mathfrak b_u(U_u\varphi'_k,\mathcal R_{F_k};y,v)=0.
$$

BesselId のためには $t=\mu_0$ の比較で足りる。$\lambda$ を正定値周期の値と補助周期 $p_{\mathcal R}/c(\mu_0)$ の値として定めれば、$\lambda$ の関係式を $c(\mu_0)$ 倍して上の仮定にできる。複素行ベクトルについても、基準の係数体の基底で展開すれば双線形性によりこの関係は移る。残る入力は下段の平行移動と行・列の対応（第6節で使う $z,x$ と $\theta_x,T_x$ への同定）である。

Siegel–Weil 公式と doubling identity の役割は D4 の供給側にあり、有限和の帰納法だけからは導けない。さらに組によって異なる $c(t)$ を有限素点で使うには、$c(t)/c(\mu_0)$ の対応する代数的規格化が単元であることが必要である。例えば $P_t=\zeta_t b_t$ かつ $\rho_t P_t=b_t$ という二つの規格化を比較するなら、$b_t\ne0$ で $\rho_t\zeta_t=1$ であり、規格化の向きを取り違えない。

## 5. 関係式が一致すると比例する

周期と内積の対応を直接全点で計算しようとすると、複雑な規格化を追う必要がある。関係式だけを移すことができれば、非零の値を一つ使って比例係数を求められる。

<a id="lem-rhp16-proportionality"></a>

<!-- formal-statement-start -->
> **補題（関係式移送による比例）**
>
> 集合 $X$ 上の二つの複素数値関数 $\lambda,\mu$ について、任意の有限族 $x_i\in X,\alpha_i\in\mathbb C$ に対し

$$
\sum_i\alpha_i\lambda(x_i)=0
\Longrightarrow
\sum_i\alpha_i\mu(x_i)=0
$$

> とする。ある $x_0$ で $\mu(x_0)\ne0$ なら、$\lambda(x_0)\ne0$ であり、全ての $x\in X$ に対して $\mu(x)=\kappa\lambda(x)$、ただし $\kappa=\mu(x_0)/\lambda(x_0)\ne0$。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

一点だけの関係式に係数1を使うと $\lambda(x_0)=0$ は $\mu(x_0)=0$ を意味する。矛盾なので分母は非零である。二点 $x_0,x$ に係数 $\lambda(x),-\lambda(x_0)$ を付けた和は零であるから

$$
\lambda(x)\mu(x_0)-\lambda(x_0)\mu(x)=0.
$$

$\lambda(x_0)$ で割ると結論を得る。
<!-- proof-end -->

例えば $\lambda(x_0)=2,\mu(x_0)=6$ なら $\kappa=3$。$\lambda(x)=5$ に対して $5\lambda(x_0)-2\lambda(x)=0$ を移すと $30-2\mu(x)=0$、従って $\mu(x)=15$ となる。

## 6. BesselId：周期写像の内積表示

係数体 $K$ の複素埋め込み $\sigma_v$ を固定し、有限次元 $K$ 空間 $V_u,Y$ を複素化したものを $V_{u,v},Y_v$ とする。

$Y^*$ は $Y$ 上の $K$ 線形汎関数の空間、$Y_v^*$ は複素線形汎関数の空間である。

正定値側の鎖の $K$ 値双線形周期 $p$ を使い、各 $\varphi\in V_u$ に汎関数 $y\mapsto p(\varphi,y)$ を対応させる保型周期写像 $B_u:V_u\to Y^*$ を作る。変形理論で Hodge 構造の変化を記述する周期写像とは、定義域も値域も異なる。

複素側の周期を $B_{u,v}:V_{u,v}\to Y_v^*$ と書くが、これが $B_u$ の基底拡大と一致することは別に確認する。

共通の保型形式空間 $\mathcal H$ は左 $G(F)$ 不変かつ右 $(K_2,\chi)$ 同変な関数からなる $L^2([G])$ の有限次元部分空間で、内積を第一変数反線形とする。

$$
\langle f,g\rangle=\int_{[G]}\overline{f(h)}g(h)\,dh.
$$

列空間 $\mathcal C_u$ は、第2節の種関数の条件を共通の $W_0,x,K_2,\chi$ で満たす $T$ からなる複素内積空間とする。

$V_{u,v},Y_v$ にも正定値Hermitian内積を入れる。台を含む集合の各元は $na(y,x)k$ と書けるので、種関数の式と右同変性によって値が決まる。従って

$$
\Phi_{aT+bT'}=a\Phi_T+b\Phi_{T'}.
$$

両級数が絶対収束する共通の全測度集合では

$$
P_{aT+bT'}=aP_T+bP_{T'}.
$$

従って $\mathcal P_u:T\mapsto P_T$ は関数のほとんど至る所の一致を同一視した空間への線形写像であり、さらに値が $\mathcal H$ へ入ることを仮定する。

行埋め込み $\mathbf s:Y_v\to\mathcal H$ は反線形等長、列埋め込み $\iota_u:V_{u,v}\to\mathcal C_u$ は線形等長とする。

第一変数の反線形性と $\mathbf s$ の反線形性が打ち消し合うので、$\langle\mathbf s(F),\mathcal P_u\iota_u\varphi\rangle$ は $F,\varphi$ に線形である。

$z\in G(\mathbb A_f)$ を中心元とし、$R_zf(g)=f(gz)$ と置く。$G$ のユニモジュラー性から $[G]$ の測度は右移動で保存される。

従って $\|R_zf\|_2=\|f\|_2$、逆は $R_{z^{-1}}$ であり、$R_z$ は $L^2([G])$ 上のユニタリ作用素である（$\mathcal H$ 全体を保存するとは仮定していない）。

中心元であることから $R_zR_h=R_hR_z$、特に右 $K_2$ の同変性を保つ。$R_z$ が行の像をそれ自身へ全射的に写すことを追加の入力とする。

<a id="thm-rhp16-bessel-id"></a>

<!-- formal-statement-start -->
> **定理（条件付きBesselId）**
>
> 上記の複素空間、埋め込み、級数写像、中心移動を仮定する。$U_u$ を $V_{u,v}$ 上の線形写像で $\|U_u\varphi\|=r_u\|\varphi\|$、$r_u>0$ とする。
>
> 集合 $X$ は $V_{u,v}\times Y_v$ を含み、関数 $\lambda:X\to\mathbb C$ はその部分で $\lambda(\varphi,F)=(B_{u,v}\varphi)(F)$ とする。各 $x\in X$ に列 $T_x$ と有界な $\theta_x\in\mathcal H$ が対応し、対 $(\varphi,F)$ では $T_x=\iota_uU_u\varphi,\theta_x=\mathbf s(F)$ とする。次を仮定する。
>
> - [局所周期の関係式の移送](#prop-rhp16-period-relations) の条件が $T_x,R_z\overline{\theta_x}$ について成立し、$\sum_i\alpha_i\lambda(x_i)=0$ ならその命題の局所周期の関係式が成立する。
> - ある $x_0$ で $\mu(x_0)\ne0$。ここで $\mu(x)=\int_{[G]}R_z\overline{\theta_x}\,P_{T_x}$ とする。
>
> このときユニタリ作用素 $\mathcal U_u$（列側）、$\mathcal V$（行側）と非零複素数 $a_u$ が存在し

$$
(B_{u,v}\varphi)(F)
=a_u\langle\mathbf s(\mathcal VF),\mathcal P_u\iota_u\mathcal U_u\varphi\rangle.
$$

> 同じ $z$ と $\mathbf s$ が全ての列ラベル $u$ で使えるなら $\mathcal V$ は共通である。
<!-- formal-statement-end -->

### 証明の見取り図

seesaw で移した関係を級数展開で内積の関係にする。一つの非零値から比例係数を確定し、規格化のスカラーを取り出す。

<!-- proof-start -->
### 証明

$U_u/r_u$ は線形等長であり、有限次元の同じ空間の自己写像なので単射から全射が従う。$\mathcal U_u=U_u/r_u$ はユニタリである。$\mathcal V=\mathbf s^{-1}R_z\mathbf s$ と置く。ここで $\mathbf s^{-1}$ は $\mathbf s(Y_v)$ 上の反線形逆写像である。$R_z$ がその像を全射的に保存する仮定により合成が定義できる。任意の複素数 $a,b$ と $F,F'\in Y_v$ に対して

$$
\begin{aligned}
\mathcal V(aF+bF')
&=\mathbf s^{-1}(\bar a R_z\mathbf s(F)+\bar b R_z\mathbf s(F'))\\
&=a\mathcal V F+b\mathcal V F'.
\end{aligned}
$$

各写像が等長かつ像上全射なので $\mathcal V$ は線形全射等長、すなわちユニタリである。

$R_z$ は右指標を保ち、共役により $\overline\chi$ の同変性になる。[局所周期の関係式の移送](#prop-rhp16-period-relations) を適用すると、$\lambda$ の全ての有限関係式は $\mu$ の関係式となる。[関係式移送による比例](#lem-rhp16-proportionality) から $\mu=\kappa\lambda$ で $\kappa=\mu(x_0)/\lambda(x_0)\ne0$。

対 $(\varphi,F)$ について $R_z\overline{\theta_x}=\overline{R_z\mathbf s(F)}$ なので

$$
\begin{aligned}
\kappa(B_{u,v}\varphi)(F)
&=\langle R_z\mathbf s(F),\mathcal P_u\iota_u U_u\varphi\rangle\\
&=\langle\mathbf s(\mathcal VF),\mathcal P_u\iota_u(r_u\mathcal U_u\varphi)\rangle\\
&=r_u\langle\mathbf s(\mathcal VF),\mathcal P_u\iota_u\mathcal U_u\varphi\rangle.
\end{aligned}
$$

従って $a_u=r_u/\kappa$ とすればよい。$\mathcal V$ の定義は $z,\mathbf s$ にしか依存しない。
<!-- proof-end -->

ここで非零入力を明確にする。$P_T\ne0$ であれば $\theta_x=P_T$ が許された組で $z=1$ なら $\mu(x)=\|P_T\|^2>0$ となる。しかし行の像が $P_T$ と直交する場合、行の像だけでは非零性を示せない。原資料では許される組の集合を広げ、全射的な行の供給と対応を使う。次講で扱うほぼ直交性から列の非零性を導くが、今講の定理では非零のペアリングを仮定するので逆向きの依存はない。

また、有理性は内積表示とは別の主張である。$K$ 上の双線形周期 $p:V_u\times Y\to K$ から $B_u(\varphi)(y)=p(\varphi,y)$ と定め、複素周期がこの値の $\sigma_v$ による像と一致するとする。$K$ 基底 $\varphi_j,y_k$ を取って $b_{kj}=p(\varphi_j,y_k)$ と書けば、複素係数 $a_j,f_k$ に対して

$$
B_{u,v}\left(\sum_j a_j\varphi_j\right)
\left(\sum_k f_k y_k\right)
=\sum_{k,j} f_k a_j\sigma_v(b_{kj}).
$$

従って $K$ 基底上の比較と双線形性により複素空間全体で基底拡大が一致する。非零の複素比例定数 $a_u$ の存在だけから $a_u\in K$ や整数性が従うことはない。

### 行の核を除く操作と有理性

実際の構成では行ベクトルを表す関数が一意でないこともある。有限次元の複素の度数0の空間（Hermitian 内積付き）を $D$、行の射影を全射複素線形写像 $\pi:D\to Y_v$、核を $U=\ker\pi$ とする。正定値側の周期が複素線形汎関数 $\ell:D\to\mathbb C$ を与える。係数体上の比較から $\ell=\Lambda\pi$ が得られるなら、$\Lambda:Y_v\to\mathbb C$ は有理基底上で $\sigma_v(B_u(\varphi)(y))$ の値を持つ。これは射影の前の、行を表すすべての関数に対する一致であり、特に $\ell|_U=0$ である。

直交補空間 $Q=U^\perp\cap D$ から行を持ち上げるとする。任意の $A\in D$ で $\pi A=F$ なら $q=A-\operatorname{proj}_U A$ は $Q$ に属し、$\pi q=F$ である。$Q\cap U=0$ よりこの $q$ は唯一で、

$$
\ell(q)=\ell(A)-\ell(\operatorname{proj}_U A)=\ell(A)=\Lambda(F).
$$

直交射影そのものが係数体 $K$ 上で定義される必要はない。例えば $D=\mathbb C^2$、$\pi(a,b)=a$、$\ell(a,b)=2a$ なら $U=\{(0,b)\}$。持ち上げ $(1,i)$ と核に直交する持ち上げ $(1,0)$ の値は共に2である。逆に $\ell(a,b)=2a+b$ なら二つの値は $2+i$ と2で異なり、核消失が必要であることが分かる。この降下と基底上の比較を与える保型形式の実現が有理性の入力である。

## 7. 依存の順序と次の問い

原資料 §14 の自然言語での構成を整理すると、商積分の絶対収束から周期関係の移送、二段 seesaw と係数会計から正定値側の周期の関係の移送、非零 pairing から比例が得られる。実際の群についての T2 の局所恒等式、T3 の共通核、最上段の対応と全射性、保型空間への所属、有理性の比較はそれぞれ異なる入力である。

非零 pairing の供給には LinkS（ほぼ直交性）、PuNZ（列の非零性）、MIstar2（theta 積分の対応）の順が必要で、その後に BesselId を用いて LinkDIV と FrameF へ進む。今講はこのうち周期の対応の論理を証明した。次講では級数の Gram 行列と次元の評価を扱う。

参照：[Adriazola, The Alpöge Proof of the Riemann Hypothesis, §14 の TeX 原稿](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/e6117e63b2b08c14dfad9c31aa9a39a539aeaa68/manuscript/sec14_bessel.tex)、[証明依存地図](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/e6117e63b2b08c14dfad9c31aa9a39a539aeaa68/docs/PROOF_DEPENDENCY_MAP.md)。

## 8. 演習

### Level A

<a id="ex-rhp16-a1"></a>

#### A1. 有限群の展開
- Level: A
- ID: RHP16-A1

$G=\mathbb Z/6\mathbb Z$、$\Gamma=\{0,2,4\}$、$\Delta=\{0\}$。種関数 $\Phi$ の値を順に $(1,3,2,4,5,6)$ とする。$P$ の偶数類・奇数類の値を求めよ。両商に計数測度を使い、$\theta$ の値が偶数類で2、奇数類で $-1$ のとき $\sum_{\Gamma\backslash G}\theta P=\sum_{\Delta\backslash G}\theta\Phi$ を確認せよ。

<!-- solution-start -->
**詳細解答。** [Bessel–Poincaré級数](#def-rhp16-bessel-poincare) の有限模型で、$\Delta$ が自明なので $\Gamma$ の三元を足す。偶数類は $1+2+5=8$、奇数類は $3+4+6=13$。左辺は $2\cdot8-13=3$。右辺は $2(1+2+5)-(3+4+6)=16-13=3$。$\Gamma$ の左移動が各三項を置換すること、各 $\Delta$ の剰余類が一度だけ数えられることを確認できた。
<!-- solution-end -->

<a id="ex-rhp16-a2"></a>

#### A2. Bessel周期の指標選択
- Level: A
- ID: RHP16-A2

$N=\mathbb Z/4\mathbb Z,H=\{0\}$、確率測度を用い、$\psi(n)=i^n$、$\theta(n)=2i^{-n}+3i^n$、$\Psi=1$ とする。[Bessel周期](#def-rhp16-bessel-period) を計算せよ。

<!-- solution-start -->
**詳細解答。** $\theta(n)\psi(n)=2+3i^{2n}=2+3(-1)^n$。平均は $2+3(1-1+1-1)/4=2$。各指標の絶対値は1で、有限群なので全項の絶対値の和も有限である。
<!-- solution-end -->

<a id="ex-rhp16-a3"></a>

#### A3. 収束の評価
- Level: A
- ID: RHP16-A3

$c=3,\operatorname{vol}[N]=2,\operatorname{vol}[H]=4,C_T=5,\|\theta\|_\infty=2$ とする。無限素点の商の模型を $(0,\infty)$、$\|W_0(t)\|=e^{-2t}$ として、級数と積の絶対値の積分の上界を求めよ。

<!-- solution-start -->
**詳細解答。** この模型の積分変数は $t$ で、上限 $R$ を動かすと

$$
I_W=\lim_{R\to\infty}\int_0^R e^{-2t}\,dt
=\lim_{R\to\infty}\frac{1-e^{-2R}}2=\frac12.
$$

[Bessel級数の絶対収束と展開](#thm-rhp16-unfold) の証明の評価は $3\cdot2\cdot4\cdot5/2=60$。$\theta$ を掛けた積分は $2\cdot60=120$ 以下。$I_W$ が有限なので [Tonelliの定理](../../../解析系/F0/F0-00D2C/index.md#thm-tonelli) による非負和から絶対収束を結論できる。
<!-- solution-end -->

<a id="ex-rhp16-a4"></a>

#### A4. 比例係数
- Level: A
- ID: RHP16-A4

[関係式移送による比例](#lem-rhp16-proportionality) の条件下で $\lambda(x_0)=1+i,\mu(x_0)=2$、$\lambda(x)=3-i$ とする。$\mu(x)$ を求めよ。

<!-- solution-start -->
**詳細解答。** $\kappa=2/(1+i)=1-i$。二点の関係は $(3-i)(1+i)-(1+i)(3-i)=0$ であり、移送後は $2(3-i)-(1+i)\mu(x)=0$。従って $\mu(x)=(1-i)(3-i)=2-4i$。
<!-- solution-end -->

### Level B

<a id="ex-rhp16-b1"></a>

#### B1. 収束仮定を外した場合
- Level: B
- ID: RHP16-B1

$G=\mathbb R,\Gamma=\mathbb Z,\Delta=\{0\}$、加法 Haar 測度を使い、種関数 $\Phi(t)=(1+|t|)^{-1}$ とする。$\Gamma\backslash G$ の代表 $0\le t<1$ について級数が絶対収束しないことを示せ。

<!-- solution-start -->
**詳細解答。** 正の整数 $n$ に対し $0\le t<1$ なので $1+|n+t|\le n+2$。従って $\Phi(n+t)\ge 1/(n+2)$。正の方向だけで調和級数が発散し、全項も非負なので級数は発散する。種関数の積分も $\int_0^\infty(1+t)^{-1}dt=\infty$。失ったのは [Bessel級数の絶対収束と展開](#thm-rhp16-unfold) の絶対可積分性であり、剰余類の並べ替えだけではこれを補えない。
<!-- solution-end -->

<a id="ex-rhp16-b2"></a>

#### B2. 二段の共通核と体積
- Level: B
- ID: RHP16-B2

$d_1=3,d_2=2$、$A_1(y')=2y',A_2(y')=3y'$、$\alpha=(1,-1)$ とする。$a(1)=2,a(3)=-1$ のとき $J_1,J_2$ を求めよ。第二の組だけ $a(3)=1$ にするとどうなるか。また $\nu_{j+1}=8/2,\nu_{j+2}=6/3$、$\mathrm{sc}_j=2,\mathrm{sc}_{j+1}=1/2,c_Q=-3,c_G=2,c_T=1$ の $c_V$ を求めよ。

<!-- solution-start -->
**詳細解答。** 上段は $3\cdot2y'-2\cdot3y'=0$。共通の係数なら $J_1=3(2\cdot2-6)=-6$、$J_2=2(2\cdot3-9)=-6$。第二組だけ変えると $J_2=2(6+9)=30$、差は $-36$。従って [二段周期関係の移送](#prop-rhp16-double-step) の共通性は不可欠である。
体積は $\kappa_j=4\cdot2=8$、係数は $8\cdot2\cdot(1/2)\cdot(-3)\cdot2\cdot1=-48$。体積の正値と係数の非零性は成立するが、積分の値が正とは限らない。
<!-- solution-end -->

<a id="ex-rhp16-b3"></a>

#### B3. 二つの反線形性と有理性
- Level: B
- ID: RHP16-B3

$K=\mathbb Q$、$Y_v=V_{u,v}=\mathbb C^2$、$\mathbf s(F)=\overline F$（成分ごと）、$\mathcal P_u\iota_u=\begin{pmatrix}1&2\\0&3\end{pmatrix}$、$R_z=\operatorname{diag}(i,-i)$、$\mathcal U_u=1$（恒等作用素）とする。$\mathcal V$ を求め、$a_u=i$ とした内積表示の行列を $F^{\mathsf T}M\varphi$ の形で求めよ。$M$ が有理数行列か判定せよ。

<!-- solution-start -->
**詳細解答。** [条件付きBesselId](#thm-rhp16-bessel-id) の証明で定めた $\mathcal V=\mathbf s^{-1}R_z\mathbf s$ を標準基底の列ベクトル $F=(F_1,F_2)^{\mathsf T}$ に適用する。$\mathbf s^{-1}$ も成分共役なので

$$
\mathcal V(F)=\overline{R_z\overline F}
=(-iF_1,iF_2)^{\mathsf T}.
$$

従って標準基底での行列は $\operatorname{diag}(-i,i)$ であり、$\|\mathcal VF\|^2=|F_1|^2+|F_2|^2=\|F\|^2$。各対角成分が非零なので全射でもあり、ユニタリである。ここで上付き $\mathsf T$ は共役を含まない転置であり、第一変数に反線形な内積では共役転置を使う。$\mathbf s(\mathcal VF)=R_z\overline F$ なのでその共役転置は $F^{\mathsf T}\operatorname{diag}(-i,i)$ になる。これを内積表示に代入すると

$$
M=i\operatorname{diag}(-i,i)
\begin{pmatrix}1&2\\0&3\end{pmatrix}
=\begin{pmatrix}1&2\\0&-3\end{pmatrix}.
$$

全成分は有理数なので、この模型では基底上で有理性を確認できる。一方 $a_u=i$ 自体は $\mathbb Q$ に属さない。複素比例係数の有理性と写像の有理性は異なる。
<!-- solution-end -->

<a id="ex-rhp16-b4"></a>

#### B4. 行の降下と規格化

$D=\mathbb C^3$ に標準 Hermitian 内積を入れ、$\pi(a,b,c)=(a+b,c)$ とする。$\ell(a,b,c)=2a+2b-3c$ と $\ell'(a,b,c)=2a+b-3c$ を比較する。

(1) $\ker\pi$ とその直交補空間を求め、行 $F=(4,1)$ を表す直交補空間の元 $q$ と、別の持ち上げ $A=(1,3,1)$ を求めて各周期を比較せよ。

(2) 正定値側の周期 $P_t$ と代数的ペアリング $b_t$ が $P_t=\zeta_t b_t$、$\rho_t P_t=b_t$ を満たすとする。$b_t=3,\zeta_t=2/5$ で $P_t,\rho_t$ を求めよ。また素数5での付値が保存されるか判定せよ。

- Level: B
- ID: RHP16-B4

<!-- solution-start -->
**詳細解答。** (1) $\pi(a,b,c)=0$ は $b=-a,c=0$ と同値だから核は $(1,-1,0)$ が張る直線である。

第一変数を反線形とする標準内積で $\langle(1,-1,0),(a,b,c)\rangle=a-b$。核の任意の元は $t(1,-1,0)$ であり、その元との内積は $\bar t(a-b)$ なので、全ての核の元に直交することと $a=b$ は同値である。

$2a=4,c=1$ から $q=(2,2,1)$ を得る。$\pi A=(1+3,1)=(4,1)$ であり、$\ell(q)=4+4-3=5,\ell(A)=2+6-3=5$。核上で $\ell(a,-a,0)=0$ だから全ての持ち上げで同じ値になる。

これに対して $\ell'(q)=4+2-3=3,\ell'(A)=2+3-3=2$。$\ell'(1,-1,0)=1$ なので核が消えず、行の値だけでは周期が決まらない。

(2) $P_t=(2/5)\cdot3=6/5$。$b_t\ne0$ なので $\rho_t=1/\zeta_t=5/2$。5進付値を $v_5(5)=1$ と規格化すると $v_5(b_t)=0,v_5(P_t)=-1,v_5(\rho_t)=1$。従って非零であるだけでは付値を保存しない。$\rho_t$ が単元なら $v_5(\rho_t)=0$ となり、積 $\rho_t P_t$ と $P_t$ の付値は等しくなる。
<!-- solution-end -->

### Level C

<a id="ex-rhp16-c1"></a>

#### C1. 鎖の規格化から周期の比例へ
- Level: C
- ID: RHP16-C1

$m=4$、二つの組の係数を $d_1=(2,3),b_1=(1,5),c_{P1}=1$ と $d_2=(4,3),b_2=(2,5),c_{P2}=1$ とする。尾の値を $t_1=2,t_2=1$ とし、全ての移送仮定を満たすものとする。

(1) $\alpha=(1,-1)$ が最上段の関係を与えることと、最下段で成立する関係を求めよ。

(2) 最下段で $D_{10}=4$ なら $D_{20}$ を求めよ。

(3) 別に $\lambda(x_0)=2,\mu(x_0)=6$ の非零対があり、全ての関係が移送されるとする。$U_u$ のノルム倍率 $r_u=2$ の場合の $a_u$ を求めよ。

(4) $\mathcal P_u\iota_u$ が非零でも行の像に直交する例を挙げ、非零対の仮定を省けるか述べよ。

<!-- solution-start -->
**詳細解答。** (1) [seesaw鎖の係数会計](#prop-rhp16-chain) の定数は $c_{\mathrm{top},1}=2\cdot3=6$、$c_{\mathrm{top},2}=4\cdot3=12$。上段は $6\cdot2-12\cdot1=0$。最上の二段を移すと係数は $d_{10}b_{11}=2\cdot5=10$ と $d_{20}b_{21}=4\cdot5=20$ だから $10D_{11}-20D_{21}=0$。残りの二段を移すと $c_{\mathrm{bot},1}=1\cdot5=5,c_{\mathrm{bot},2}=2\cdot5=10$ で $5D_{10}-10D_{20}=0$ となる。

(2) $5\cdot4-10D_{20}=0$ より $D_{20}=2$。

(3) [関係式移送による比例](#lem-rhp16-proportionality) から $\kappa=6/2=3$。[条件付きBesselId](#thm-rhp16-bessel-id) の証明で $a_u=r_u/\kappa=2/3$。内積を周期へ直す係数は $\kappa$ そのものではない。

(4) $\mathcal H=\mathbb C^2$ とし、$\mathcal P_u\iota_u(\varphi)=(\varphi,0)$、$\mathbf s(F)=(0,\overline F)$（$\varphi,F\in\mathbb C$）とする。$R_z=1$、列のノルム倍率1なら、全 $\varphi,F$ で内積は $(0,F)(\varphi,0)^{\mathsf T}=0$。列写像は $\varphi=1$ で非零なのに、この対の集合では非零 pairing が存在しない。よって列の非零性だけでは比例定数の非零性を保証できず、許される行の供給か非零対の条件が要る。
<!-- solution-end -->
