# AQG32 Type I因子の構成と限界

前講では、源の微分や境界演算子の正値性を定義域と分けて調べました。今度は個々の演算子ではなく、源変形から作れる有界作用素全体を調べます。固定面積のGaussian準備空間で任意の二つの状態ベクトルを結ぶ、像が一次元の階数1作用素が作れれば、任意の有界作用素を [強作用素位相](../../../解析系/VN/VN1/index.md#def-vn1-sot)（各入力ベクトルに対する作用のノルム収束）で近似できます。[Chandrasekaran, §4.2・付録C.3](https://arxiv.org/html/2611.34924v1#A3.SS3) の議論をこの順に再構成します。計量符号は $(-+++)$、$\hbar>0$ とします。

## 1. 状態を一つずつ選び出す作用素

Hilbert空間 $H$ の内積は第二変数について線形とします。二つのベクトル $u,v$ から

$$
R_{uv}\xi=u\langle v,\xi\rangle
$$

を作ります。$u,v$ が非零なら像は $u$ の張る一次元空間なので階数1です。[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) を複素内積に使います。既習の実内積での証明からは、$\langle v,\xi\rangle$ が非零なら $\xi$ に絶対値1の複素数を掛けて内積を非負実数にし、実内積 $\operatorname{Re}\langle\cdot,\cdot\rangle$ に不等式を適用すれば同じ評価が従います。したがって

$$
\|R_{uv}\xi\|\le\|u\|\|v\|\|\xi\|
$$

であり、$\xi=v/\|v\|$ を取ると等号になります。従って $\|R_{uv}\|=\|u\|\|v\|$ です（零ベクトルの場合も成立）。作用素の随伴 $R^*$ は $\langle R\xi,\eta\rangle=\langle\xi,R^*\eta\rangle$ を満たすものです。随伴と積は

$$
R_{uv}^*=R_{vu},\qquad R_{uv}R_{xy}
=\langle v,x\rangle R_{uy}.
$$

実際、内積の第一変数の共役線形性から

$$
\langle R_{uv}\xi,\eta\rangle
=\overline{\langle v,\xi\rangle}\langle u,\eta\rangle
=\langle\xi,R_{vu}\eta\rangle
$$

となるので随伴の式が従います。積を $\xi$ に作用させると

$$
u\langle v,x\langle y,\xi\rangle\rangle
=u\langle v,x\rangle\langle y,\xi\rangle
$$

となります。単位ベクトル $u$ では $R_{uu}^*=R_{uu}=R_{uu}^2$ なので [直交射影の判定条件](../../../解析系/OA/OA3/index.md#def-oa3-projection) を満たします。例えば $\mathbb C^2$ の標準基底 $e_1,e_2$ で、行列の第 $j$ 列は $R_{e_1e_2}e_j=e_1\langle e_2,e_j\rangle$ の座標です。従って第1列は零、第2列は $e_1$ となり、行列は

$$
R_{e_1e_2}=E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
$$

一般に $E_{ij}$ は標準基底の第 $j$ 成分だけを第 $i$ 成分に移す行列単位です。

## 2. 有限モードの源から階数1作用素へ

$n$ 正準対の位置表示を $L^2(\mathbb R^n)$ とします。$q,p\in\mathbb R^n$ は古典的な位置・運動量変数、$x,z\in\mathbb R^n$ は出力・入力の位置変数、$p\cdot(x-z)=\sum_{j=1}^n p_j(x_j-z_j)$ です。前講の [多項式のWeyl順序](../AQG31/index.md#def-aqg31-polynomial-weyl)に対応する、急減少する滑らかな記号 $f(q,p)$ の積分表示を使います。$\mathcal Q(f)$ の積分核は

$$
K_f(x,z)=\frac{1}{(2\pi\hbar)^n}
\int_{\mathbb R^n} e^{ip\cdot(x-z)/\hbar}
 f((x+z)/2,p)\,dp.
$$

作用は $(\mathcal Q(f)\xi)(x)=\int K_f(x,z)\xi(z)\,dz$ です。[Schwartz空間](../../MQFC/MQFC1/index.md#def-mqfc1-schwartz) の関数 $f$ に対し、[Schwartz空間のFourier変換による不変性](../../MQFC/MQFC1/index.md#thm-mqfc1-fourier) を運動量変数に適用し、中点と差から元の位置変数へ線形変換すれば核はSchwartz関数なので二乗可積分で、[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)を入力変数 $z$ に用いると

$$
\left|\int K_f(x,z)\xi(z)\,dz\right|^2
\le\left(\int |K_f(x,z)|^2\,dz\right)\|\xi\|^2.
$$

$x$ で積分して $\|\mathcal Q(f)\xi\|^2\le\|K_f\|_{L^2}^2\|\xi\|^2$ を得ます。従って有界作用素へ延長できます。$f$ が実なら $K_f(z,x)=\overline{K_f(x,z)}$ となるので自己共役です。ここで $f$ は源に結合する古典関数であり、単なる定数交換関係から全ての記号の源が許されるとはいえません。

<a id="prop-aqg32-rank-one-symbol"></a>

<!-- formal-statement-start -->
> **命題（階数1作用素を与える有限モード記号）**
> $n\ge1$、$\hbar>0$ とし、$u,v\in\mathcal S(\mathbb R^n)$ に対して

$$
f_{uv}(q,p)=\int_{\mathbb R^n} e^{-ip\cdot y/\hbar}
u(q+y/2)\overline{v(q-y/2)}\,dy
$$

> と置く。記号 $f$ の量子化を核

$$
K_f(x,z)=(2\pi\hbar)^{-n}
\int e^{ip\cdot(x-z)/\hbar}f((x+z)/2,p)\,dp
$$

> を持つ積分作用素とする。このとき $f_{uv}\in\mathcal S(\mathbb R^{2n})$ であり、すべての $\xi\in L^2(\mathbb R^n)$ に対して $\mathcal Q(f_{uv})\xi=u\langle v,\xi\rangle$、$\overline{f_{uv}}=f_{vu}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

位置の二変数を中点と差に変えます。差の変数だけをFourier変換したものを、量子化の積分核で逆変換します。

<!-- proof-start -->
### 証明

$(q,y)\mapsto(q+y/2,q-y/2)$ は可逆線形写像です。$u(x)\overline{v(z)}$ はSchwartz関数なのでこの変換後もSchwartz関数であり、$y$ についてのFourier変換もSchwartz関数です。[Fourier反転定理](../../../解析系/FOU/FOU3/index.md#thm-fou3-inversion) をこの関数の $y$ 変数に適用します。多変数では各座標について反転し、Schwartz関数の絶対可積分性から積分順序を交換できます。規格化は通常の周波数 $k=p/\hbar$、$dp=\hbar^n dk$ に対応します。従って

$$
\frac1{(2\pi\hbar)^n}
\int e^{ip\cdot w/\hbar}f_{uv}(q,p)\,dp
=u(q+w/2)\overline{v(q-w/2)}.
$$

$q=(x+z)/2,w=x-z$ を代入すると $q+w/2=x,q-w/2=z$ です。よって $K_{f_{uv}}(x,z)=u(x)\overline{v(z)}$、核を $\xi(z)$ に掛けて積分すれば $u(x)\langle v,\xi\rangle$ です。複素共役を取ると指数の符号が逆転しますが、$y\mapsto-y$ の置換によって $u,v$ が交換され、$\overline{f_{uv}}=f_{vu}$ となります。
<!-- proof-end -->

例えば $n=1$、幅 $s>0$ の単位ベクトル $u=v=(\pi s^2)^{-1/4}e^{-x^2/(2s^2)}$ なら

$$
u(q+y/2)u(q-y/2)
=(\pi s^2)^{-1/2}e^{-q^2/s^2-y^2/(4s^2)}.
$$

[GaussianのFourier変換](../../../解析系/FOU/FOU3/index.md#lem-fou3-gaussian-transform) を $a=1/(4s^2)$、周波数 $p/\hbar$ に適用すると

$$
\int e^{-y^2/(4s^2)-ipy/\hbar}\,dy
=2s\sqrt\pi\,e^{-s^2p^2/\hbar^2}.
$$

したがって $f_{uu}=2e^{-q^2/s^2-s^2p^2/\hbar^2}$ です。$\|u\|=1$ なのでこれは恒等作用素ではなく $u$ への直交射影を表す記号です。

次に原論文(C.18)–(C.19)に沿って、実記号 $f$ に対する源が利用可能と仮定します。$j(t)$ を積分1の実滑らかな時間関数とし、作用への変形を

$$
\lambda\int j(t) f(q(t),p(t))\,dt
$$

とします。基準作用での生成子が固定した量子化作用素に比例する場合、相異なる時刻の生成子が交換します。相互作用表示の生成子は

$$
K_\lambda(t)=-\lambda j(t)\mathcal Q(f)
$$

です。従って $n$ 回の時間順序付き積分の係数は $(\int j(t)dt)^n/n!=1/n!$ となります。積分方程式の反復展開は通常の指数にまとまり、源ユニタリは

$$
Y_f(\lambda)=e^{i\lambda\mathcal Q(f)/\hbar}
$$

です。[AQG27の基準作用の変更](../AQG27/index.md#prop-aqg27-relative-source)によってこの対応を別の基準作用に移すには、その同型が存在することが必要です。

単位ベクトル $u$ に対し $E=R_{uu}$ なら $E^k=E$ ($k\ge1$) より

$$
e^{i\pi E}=I+(e^{i\pi}-1)E=I-2E.
$$

従って $E=(I-Y_{f_{uu}}(\pi\hbar))/2$ が源代数に属します。さらに一般の $u,v$ について $u+v$、$u-v$、$u+iv$、$u-iv$ の射影を線形結合して $R_{uv}$ を得ます。具体的に $D(w)=R_{ww}$ と書くと

$$
D(u+v)-D(u-v)=2(R_{uv}+R_{vu}),
$$

$$
D(u+iv)-D(u-iv)=2i(R_{vu}-R_{uv}).
$$

第一式に第二式の $i$ 倍を加えて4で割ると $R_{uv}$ です。$D(w)$ は $w\ne0$ なら $\|w\|^2$ 倍の単位ベクトル射影、$w=0$ なら零です。したがって複素記号を直接物理的な源に使う必要はありません。

## 3. 無限モードでの強収束

[AQG29の固定面積Gaussian励起の内積](../AQG29/index.md#prop-aqg29-excitation-inner-product)により、基準ベクトル $\Omega_j$ と有限個だけ異なる積ベクトルから固定面積のHilbert空間 $K$ を完備化できます。全ての因子が基準ベクトルである積を真空ベクトル $\Omega$ と呼びます。最初の $N$ 因子だけを基準ベクトルに射影し、それより後は何もしない作用素を $E_N$ とします。テンソル積の内積は各因子の内積を掛け合わせた値です。この規則により各因子の射影は有限励起の線形包上で対称かつ二乗しても同じです。

従って

$$
\|E_N\xi\|^2=\langle\xi,E_N\xi\rangle\le\|\xi\|\|E_N\xi\|
$$

であり、ノルム1以下の有界作用素として完備化に延長できます。$E_N\Omega=\Omega$ なのでノルムは1です。

<a id="prop-aqg32-vacuum-projection"></a>

<!-- formal-statement-start -->
> **命題（有限モード射影の真空への強収束）**
> 可算個のHilbert空間 $H_j$ と単位基準ベクトル $\Omega_j\in H_j$ を取る。有限個の因子だけが基準ベクトルと異なる積ベクトルの線形包を積内積で完備化した空間を $K$、全因子が基準ベクトルの積を $\Omega$ とする。$R_{uv}\xi=u\langle v,\xi\rangle$ と置くと

$$
E_N=\bigotimes_{j=1}^{N}R_{\Omega_j\Omega_j}
\otimes I_{>N}
$$

> は $R_{\Omega\Omega}$ に強収束する。ここで $I_{>N}$ は第 $N+1$ 因子以降に何も作用させないことを表す。
<!-- formal-statement-end -->

### 証明の見取り図

有限個だけ励起されたベクトルでは、十分多くの因子を射影すると結果が最終的な真空射影と一致します。作用素のノルムが1であるため、稠密な集合から全空間へ収束が広がります。

<!-- proof-start -->
### 証明

有限個の因子だけ異なる積ベクトル $\xi$ の異なる因子の最大番号を $N_0$ とします。$N\ge N_0$ なら最初の $N$ 因子の内積の積は $\langle\Omega,\xi\rangle$ に一致し、残る因子は元から基準ベクトルです。従って $E_N\xi=R_{\Omega\Omega}\xi$ です。有限線形和にも十分大きな共通の $N_0$ を選べます。

一般の $\eta\in K$ について、そのような有限線形和 $\xi$ を $\|\eta-\xi\|<\delta$ となるように選びます。両作用素のノルムは1なので

$$
\|(E_N-R_{\Omega\Omega})\eta\|
\le2\delta+\|(E_N-R_{\Omega\Omega})\xi\|.
$$

第二項は十分大きな $N$ で零です。$\delta$ は任意なので全ての $\eta$ で収束します。これが [VN1の強作用素位相](../../../解析系/VN/VN1/index.md#def-vn1-sot)での収束です。
<!-- proof-end -->

各因子に基準ベクトルと直交する非零ベクトルがあれば、$N+1$ 番目だけを基準ベクトルに直交する単位ベクトルに替えた $\xi_N$ は $E_N\xi_N=\xi_N$、$R_{\Omega\Omega}\xi_N=0$ を満たします。従って $\|E_N-R_{\Omega\Omega}\|\ge1$ です。ベクトルごとの収束は作用素ノルム収束ではありません。

## 4. 全有界作用素の強閉包と純粋性

有限モードの実記号による源が許され、その作用素が前節までの表現で実現されると仮定します。$B(K)$ は $K$ 上の有界線形作用素全体です。

源の積・線形和・随伴・ノルム極限で作られる [単位的C*-部分代数](../../../解析系/OA/OA3/index.md#def-oa3-cstar-algebra) を $\mathcal B\subset B(K)$ とします。

$S'$ は集合 $S$ の全作用素と可換な有界作用素全体（[可換子](../../../解析系/VN/VN2/index.md#def-vn2-commutant)）、$S''=(S')'$ は二重可換子です。

[生成されたvon Neumann環](../../../解析系/VN/VN2/index.md#def-vn2-generated-von-neumann-algebra)を $\mathcal M=\mathcal B''$ とします。これは [二重可換子定理](../../../解析系/VN/VN2/index.md#thm-vn2-bicommutant) によって $\mathcal B$ の強閉包です。

ここで [C*-代数上の状態の定義](../../../解析系/OA/OA5/index.md#def-oa5-state) を思い出します。正で単位元での値が1の線形汎関数です。純粋状態とは、二つの状態を正の重みで平均して元の状態を表した場合、両方とも元の状態に一致するものです。単位ベクトル $\Omega$ のベクトル状態は $\omega(a)=\langle\Omega,a\Omega\rangle$ です。

<a id="prop-aqg32-source-factor"></a>

<!-- formal-statement-start -->
> **命題（固定面積の源による全有界作用素の生成）**
> 各因子 $H_j=L^2(\mathbb R)$ と単位Schwartz基準ベクトル $\Omega_j$ を取り、有限励起の積ベクトルから積Hilbert空間 $K$ を作る。全因子が基準の積を $\Omega$ とする。単位的C*-部分代数 $\mathcal B\subset B(K)$ が、各有限モードのSchwartzベクトル間の階数1作用素を残りの因子の恒等作用素とテンソル積にしたものを含むと仮定する。このとき

$$
\overline{\mathcal B}^{\mathrm{SOT}}=B(K).
$$

> また $\Omega$ のベクトル状態は $\mathcal B$ 上で純粋である。
<!-- formal-statement-end -->

### 証明の見取り図

真空射影を強極限で作り、その両側に源を作用させて任意の二つの準備を結びます。有限階数の近似で全作用素へ広げ、可換子がスカラーだけであることから純粋性を確認します。

<!-- proof-start -->
### 証明

仮定した各有限モードの単位基準ベクトルはSchwartz関数であり、$E_N\in\mathcal B$ です。[有限モード射影の強収束](#prop-aqg32-vacuum-projection)から $R_{\Omega\Omega}\in\mathcal M$。$a,b\in\mathcal B$ に対し

$$
aR_{\Omega\Omega}b^*=R_{a\Omega,b\Omega}\in\mathcal M.
$$

任意の有限個のSchwartz励起を持つ積ベクトルは、各因子の $R_{u_j\Omega_j}$ を作用させれば得られます。Schwartz関数は各 $L^2$ に稠密なので、そのような有限励起の線形包は $K$ に稠密です。従って $\mathcal B\Omega$ は稠密です。$u_k=a_k\Omega\to u$、$v_k=b_k\Omega\to v$ と選べば

$$
\|R_{u_kv_k}-R_{uv}\|
\le\|u_k-u\|\|v_k\|+\|u\|\|v_k-v\|\to0.
$$

$\mathcal M$ はノルム閉でもあるため任意の $R_{uv}\in\mathcal M$ です。各 $L^2(\mathbb R)$ の可算な正規直交基底を $\Omega_j$ を含むように選べば、有限個の基底ベクトルだけを変更した積は可算個で、その線形包は稠密です。従って $K$ は可分です。正規直交基底 $(e_j)$ を取り、$P_n=\sum_{j=1}^n R_{e_je_j}$ と置きます。任意の $T\in B(K)$ について

$$
TP_n=\sum_{j=1}^n R_{Te_j,e_j}\in\mathcal M.
$$

$\|(T-TP_n)\xi\|\le\|T\|\|(I-P_n)\xi\|\to0$ なので強閉性から $T\in\mathcal M$ です。有限次元の場合は全基底を取れば完了します。

純粋性も確認します。具体的に $\omega(a)=\langle\Omega,a\Omega\rangle$ を

$$
\omega=t\omega_1+(1-t)\omega_2,\qquad 0<t<1
$$

と分解したとします。正値性から

$$
\omega_1(a^*a)\le t^{-1}\|a\Omega\|^2.
$$

[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)の[正汎関数版](../../../解析系/OA/OA5/index.md#thm-oa5-positive-cauchy-schwarz)により

$$
|\omega_1(a^*b)|^2
\le \omega_1(a^*a)\omega_1(b^*b)
\le t^{-2}\|a\Omega\|^2\|b\Omega\|^2.
$$

従って $a\Omega=0$ または $b\Omega=0$ ならこの値は零となり、代表元を変えても値は変わりません。この式は稠密部分空間上の正の半双線形形式を定め、全空間へ有界に延長できます。

延長した形式を $h(\xi,\eta)$ と書きます。第一変数に共役線形、第二変数に線形で、$|h(\xi,\eta)|\le t^{-1}\|\xi\|\|\eta\|$ です。既習の [Riesz表現定理](../../../解析系/F0/F0-02C2/index.md#ref-riesz-representation) は実Hilbert空間版なので、$K$ を実内積 $\operatorname{Re}\langle\xi,\eta\rangle$ の空間と見て、$\eta$ を固定した実線形汎関数 $\operatorname{Re}h(\xi,\eta)$ に適用します。一意なベクトル $C\eta$ が存在して

$$
\operatorname{Re}h(\xi,\eta)=\operatorname{Re}\langle\xi,C\eta\rangle.
$$

第一変数を $i\xi$ に替えると共役線形性により両辺は元の複素数の虚部になります。実部・虚部を合わせて $h(\xi,\eta)=\langle\xi,C\eta\rangle$ です。第二変数の線形性と代表ベクトルの一意性から $C$ は複素線形、$\xi=C\eta$ を入れた評価から $\|C\eta\|\le t^{-1}\|\eta\|$ です。さらに $h(\eta,\eta)\ge0$ なので $C$ は正です。特に

$$
\omega_1(a^*b)=\langle a\Omega,Cb\Omega\rangle.
$$

任意の $x\in\mathcal B$ に対して

$$
\langle a\Omega,Cxb\Omega\rangle
=\omega_1(a^*xb)
=\langle x^*a\Omega,Cb\Omega\rangle.
$$

稠密性から $Cx=xC$。$x_\alpha\in\mathcal B$ が $T\in B(K)$ に強収束するとき、$Cx_\alpha\xi\to CT\xi$（$C$ は有界）、$x_\alpha C\xi\to TC\xi$ ですから $CT=TC$ です。従って $C$ は $B(K)$ の全作用素と可換です。$C\in B(K)$ なので中心に属し、[VN7の全有界作用素環はfactor](../../../解析系/VN/VN7/index.md#thm-vn7-bh-factor)より $C=cI$、$\omega_1(1)=1$ から $c=1$ です。従って $\omega_1=\omega$ であり、分解式から $\omega_2=\omega$。非自明な凸分解はありません。
<!-- proof-end -->

この結果と [AQG30の等長埋め込み](../AQG30/index.md#prop-aqg30-restriction-embedding) を組み合わせると、固定面積の準備を全代数の表現へ保つことができます。ただし純粋状態の延長の存在はC*-代数の別の定理を要し、延長が一意であることや、異なる選択で同じ重力理論を得ることまではここから分かりません。

## 5. 時計射影で制限した空間とType Iの意味

[VN7の因子の定義](../../../解析系/VN/VN7/index.md#def-vn7-factor) では、中心（代数の全元と可換する代数内の元）がスカラー倍の恒等作用素だけであるvon Neumann環を因子といいます。[型分類](../../../解析系/VN/VN7/index.md#def-vn7-factor-type-classification) でいうType Iは、非零の [最小射影](../../../解析系/VN/VN7/index.md#def-vn7-minimal-projection) を持つ因子です。非零の $K$ に対して [全有界作用素環が因子となる定理](../../../解析系/VN/VN7/index.md#thm-vn7-bh-factor) より $B(K)$ は因子で、単位ベクトルへの射影が最小です。実際、その射影以下の非零射影の像は同じ一次元空間になるため、元の射影と一致します。

時計読みを許容範囲に限定するため、直交射影 $P$ を導入します。$PK\ne\{0\}$ と仮定し、外部状態は $PK$ に置きます。

<a id="prop-aqg32-compressed-rank-one"></a>

<!-- formal-statement-start -->
> **命題（時計射影の圧縮と階数1作用素）**
> Hilbert空間 $K$ の非零直交射影 $P$ を取る。任意の $u,v\in K$ について、$R_{uv}\xi=u\langle v,\xi\rangle$ とすると

$$
PR_{uv}P=R_{Pu,Pv}.
$$

> 圧縮した作用素全体を $PK$ に制限すると

$$
\{(PXP)|_{PK}:X\in B(K)\}=B(PK).
$$
<!-- formal-statement-end -->

### 証明の見取り図

左側の射影は出力ベクトル、右側の射影は入力を選ぶベクトルに移せます。制限空間上の作用素は零で外側へ拡張できます。

<!-- proof-start -->
### 証明

$P=P^*$ より、任意の $\xi\in K$ について

$$
PR_{uv}P\xi=Pu\langle v,P\xi\rangle
=Pu\langle Pv,\xi\rangle.
$$

従って主張した形の作用素です。$Pu,Pv$ のどちらかが零なら階数0、両方とも非零なら階数1です。任意の $T\in B(PK)$ に対し、$\widetilde T\xi=T(P\xi)$ を $K$ の元として定めます。$\|\widetilde T\xi\|\le\|T\|\|\xi\|$、$P\widetilde TP=\widetilde T$ で、その $PK$ への制限は $T$ です。逆に $PXP$ は $PK$ へ有界に作用するので両集合が一致します。
<!-- proof-end -->

原論文(C.22)では $PaE_Nb^*P$ を強極限へ移します。実際、$\xi$ を固定して $b^*P\xi$ を強収束の入力にすると、差のノルムは次の式以下です。

$$
\|Pa\|\|(E_N-R_{\Omega\Omega})b^*P\xi\|\to0.
$$

像のベクトル $Pa\Omega$ は $PK$ に稠密です。従って上の階数1近似を制限空間でも使えます。一方、[AQG30で確認した外部射影と中間状態の区別](../AQG30/index.md#ex-aqg30-c01)を忘れてはいけません。恒等作用素を $I=P+(I-P)$ と分けて挿入すると

$$
PXYP-PXPYP=PX(I-P)YP
$$

です。右辺が非零なら、源の積の表現を単純な圧縮で置き換えることは一般にできません。

Type I というだけでは状態数が有限とはいえません。例えば $K=\ell^2(\mathbb N)$ なら $B(K)$ はType Iですが、正規直交基底は無限個です。[有界作用素環の標準トレース](../../../解析系/VN/VN5/index.md#thm-vn5-standard-bh-trace) による恒等作用素の跡は $\sum_{j\ge1}1=\infty$ です。一方、$\rho e_j=2^{-j}e_j$ ($j\ge1$) は跡1の正の [密度作用素](../../../解析系/VN/VN5/index.md#def-vn5-density-operator) です。跡1の状態が存在することと恒等作用素の跡が有限であることも異なります。また [AQFT15のType III因子のトレース障害](../../../解析系/AQFT/AQFT15/index.md#thm-aqft15-typeiii-no-nsf-trace) は固定背景の局所観測量のvon Neumann環がType IIIの場合との対照を与えます。ここでのType Iは特定の源と表現での強閉包についての結果であり、任意の局所部分代数がType Iになるという結論ではありません。有限次元性には後続の時計制限と面積の評価が必要です。

## 6. 演習

<a id="ex-aqg32-a01"></a>
### 演習 AQG32-A1：階数1の積
- Level: A
- 問題: $H=\mathbb C^2$、$u=e_1,v=e_2,x=e_2,y=e_1$ とし $R_{uv}R_{xy}$ を求めよ。

<!-- solution-start -->
**詳細解答。** $R_{xy}\xi=e_2\xi_1$、これに $R_{uv}$ を作用させると $e_1\xi_1$。よって $R_{e_1e_1}=E_{11}$ です。内積 $\langle v,x\rangle=1$ からも確認できます。
<!-- solution-end -->

<a id="ex-aqg32-a02"></a>
### 演習 AQG32-A2：射影の指数
- Level: A
- 問題: $E=\operatorname{diag}(1,0)$ として $e^{i\pi E}$ と $(I-e^{i\pi E})/2$ を求めよ。

<!-- solution-start -->
**詳細解答。** 対角成分に指数を作用させれば $\operatorname{diag}(-1,1)$。従って $(I-e^{i\pi E})/2=\operatorname{diag}(1,0)=E$ です。
<!-- solution-end -->

<a id="ex-aqg32-a03"></a>
### 演習 AQG32-A3：強収束の確認
- Level: A
- 問題: 各因子が二次元で基準を $e_1$ とし、第三因子だけ $e_2$ の積ベクトル $\xi$ に $E_1,E_2,E_3$ を作用させよ。

<!-- solution-start -->
**詳細解答。** 最初の二つの射影は第三因子に触れず $E_1\xi=E_2\xi=\xi$。第三因子の射影は $e_2$ を零にするため $E_3\xi=0$。真空との内積は零であり、[有限モード射影の強収束](#prop-aqg32-vacuum-projection)の具体例です。
<!-- solution-end -->

<a id="ex-aqg32-a04"></a>
### 演習 AQG32-A4：圧縮された階数1
- Level: A
- 問題: $P=\operatorname{diag}(1,0,1)$、$u=(1,2,0)^{\mathsf T}$、$v=(0,1,3)^{\mathsf T}$ とし $PR_{uv}P$ を行列で表せ。

<!-- solution-start -->
**詳細解答。** $Pu=e_1$、$Pv=3e_3$。 [圧縮の公式](#prop-aqg32-compressed-rank-one)より $PR_{uv}P=3E_{13}$。第二成分の寄与は両側で除かれます。
<!-- solution-end -->

<a id="ex-aqg32-b01"></a>
### 演習 AQG32-B1：Gaussian記号の正規化
- Level: B
- 問題: $\hbar=s=1$、$u=\pi^{-1/4}e^{-x^2/2}$ とする。$f_{uu}$ を計算し、$(2\pi)^{-1}\int_{\mathbb R^2}f_{uu}\,dq\,dp$ を求めよ。

<!-- solution-start -->
**詳細解答。** [階数1作用素の記号](#prop-aqg32-rank-one-symbol) に代入し、[GaussianのFourier変換](../../../解析系/FOU/FOU3/index.md#lem-fou3-gaussian-transform) を $a=1/4$、周波数 $p$ で用いると

$$
f_{uu}=\pi^{-1/2}e^{-q^2}\int e^{-ipy-y^2/4}dy
=2e^{-q^2-p^2}.
$$

二つのGaussian積分はともに $\sqrt\pi$ なので規格化積分は $2\pi/(2\pi)=1$ です。射影の跡1と整合します。
<!-- solution-end -->

<a id="ex-aqg32-b02"></a>
### 演習 AQG32-B2：実記号だけで非対角作用素
- Level: B
- 問題: $u=e_1,v=e_2$ として $D(w)=R_{ww}$ を使い、$E_{12}$ を四つの $D$ で表せ。

<!-- solution-start -->
**詳細解答。** $D(u+v)-D(u-v)=2(E_{12}+E_{21})$。$D(u+iv)-D(u-iv)=2i(E_{21}-E_{12})$ です。後者を $i$ 倍すると $2(E_{12}-E_{21})$、前者との和は $4E_{12}$。従って $E_{12}=(D(u+v)-D(u-v)+iD(u+iv)-iD(u-iv))/4$ です。各 $D$ はノルム二乗2を掛けた直交射影です。
<!-- solution-end -->

<a id="ex-aqg32-b03"></a>
### 演習 AQG32-B3：強近似とノルム近似
- Level: B
- 問題: $\ell^2(\mathbb N)$ で $P_N$ を最初の $N$ 基底への射影、$S e_j=e_{j+1}$ を片側シフトとする。$SP_N$ が $S$ に強収束するがノルム収束しないことを示せ。

<!-- solution-start -->
**詳細解答。** $\xi=(\xi_j)$ に対して $\|(S-SP_N)\xi\|^2=\sum_{j>N}|\xi_j|^2\to0$。これはシフトがノルムを保存するためです。一方 $e_{N+1}$ を入力にすると差は $e_{N+2}$ でノルム1。$\|S(I-P_N)\|\le1$ でもあるので差の作用素ノルムは常に1です。
<!-- solution-end -->

<a id="ex-aqg32-c01"></a>
### 演習 AQG32-C1：有限次元性と外部射影
- Level: C
- 問題: $K=\ell^2(\mathbb N)$、$P$ を偶数番目の基底への直交射影、$S e_j=e_{j+1}$ とする。$PSP$ と $PS^2P$ を $PK$ 上で比較し、$B(PK)$ の恒等作用素の跡と $\rho e_{2j}=2^{-j}e_{2j}$ の跡を求めよ。

<!-- solution-start -->
**詳細解答。** $PSPe_{2j}=Pe_{2j+1}=0$ なので圧縮は零。一方 $PS^2Pe_{2j}=e_{2j+2}$ であり非零です。中間の奇数成分を捨てると積が変わります。[圧縮と階数1作用素](#prop-aqg32-compressed-rank-one)によれば制限空間の作用素環は $B(PK)$ で、偶数番目の基底が無限個あるので [標準トレース](../../../解析系/VN/VN5/index.md#thm-vn5-standard-bh-trace) により恒等作用素の跡は $\sum_{j\ge1}1=\infty$。密度作用素の跡は $\sum_{j\ge1}2^{-j}=1$。従ってType I因子で正規化された密度作用素があっても、状態空間が有限次元とは限りません。
<!-- solution-end -->
