# RHP31 七つの会計条件とTheorem A

前提講座：[RHP30 体・素数・重み・節点の選択](../RHP30/index.md)、[RHP5 算術的Stepanov法の利得と損失](../RHP5/index.md)、[RHP18 Hermitian格子のArakelov次数と傾き](../RHP18/index.md)、[RHP19 平均傾き不等式と素数の利得](../RHP19/index.md)、[RHP3 Landauの符号定理と片側零点判定](../RHP3/index.md)、[RHP4 主不等式(M)と補助評価(B)/(C)](../RHP4/index.md)。

## 1. 二つの証明経路

前講までに体、重み、局所整除性、周期写像、格子の指数を扱った。これらの評価は個別には素数和の上界にならない。共通する大きな主項を相殺し、残った誤差を正の規格化因子で割る必要がある。

本講では [Adriazola再構成稿 §3](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec3_accounting.tex) と [§18](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec18_assembly.tex) の条件付き会計を導く。その後、[可読Lean版 MainInequality.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) の別の規格化を計算する。両者の A という文字は同じ命題を指さない。

## 2. 七条件の消去

[共通項を消去する会計模型](../RHP5/index.md#thm-rhp5-accounting-model) を実際の係数に戻す。以下では $\mu^N_u,\mu^M_u,\mu^C$ は [格子の傾き](../RHP18/index.md#def-rhp18-slope)、$h_u$ は [写像の高さ](../RHP19/index.md#def-rhp19-map-height) に対応する実数である。まず格子の存在を仮定せず、実数の不等式として計算する。

<a id="thm-rhp31-accounting"></a>

<!-- formal-statement-start -->
> **定理（七条件の会計不等式）**
>
> $m,f,N_T$ は正整数、$a_t,w_{j\rho},v$ は正実数とする。添字は $1\le t\le N_T,\ 1\le j\le m,\ 1\le\rho\le f$ を走る。$A=\sum_t a_t$、$\phi(z)=z\log z-z$ とし、

$$
\omega=\gamma+\log(\pi/v)-\lambda_1
$$

> と置く。$\gamma,\lambda_1,g,S,\Gamma,\mathcal L,\mu^C$ は実数とする。有限非空集合 $\mathcal W$ の各 $u$ について $d_u,T_u>0$ とし、$\mu^N_u,\mu^M_u,h_u,E_u$ は実数、$e_1,\ldots,e_7$ は非負実数とする。平均を

$$
\langle Z\rangle=\frac{\sum_{u\in\mathcal W}d_u Z_u}{\sum_{u\in\mathcal W}d_u}
$$

> とする。全ての $u$ で次の七条件が成立すると仮定する。

$$
\begin{aligned}
\mathrm{(A1)}\quad S&\le\Gamma+e_1,\\
\mathrm{(A2)}\quad \mu^M_u+\Gamma+\mathcal L-E_u-e_2
&\le\mu^N_u,\\
\mathrm{(A3)}\quad \langle\mu^N-h\rangle-e_3&\le\mu^C,\\
\mathrm{(A4)}\quad \mu^C+h_u-\mathcal L
&\le R_u,\\
R_u&=m\sum_t(\phi(a_t)-a_t\omega)-A\log T_u+e_4,\\
\mathrm{(A5)}\quad E_u&\le mAg+e_5,\\
\mathrm{(A6)}\quad \log T_u&\ge Q+mg-e_6,\\
Q&=\sum_j\frac1f\sum_\rho\log(w_{j\rho}v/\pi),\\
\mathrm{(A7)}\quad \mu^M_u&\ge-e_7 .
\end{aligned}
$$

> このとき

$$
\begin{aligned}
S&\le P+e_1+e_2+e_3+e_4+e_5+Ae_6+e_7,\\
P&=\sum_{j,t}a_t\left(\log a_t-1-\gamma+\lambda_1
-\frac1f\sum_\rho\log w_{j\rho}\right).
\end{aligned}
$$
<!-- formal-statement-end -->

### 証明の見取り図

正の重みで平均して高さを消し、次に局所項と補助素数の対数に含まれる $mg$ を消す。

<!-- proof-start -->
### 証明

A2 を $\Gamma$ について解く。A7 から $-\mu^M_u\le e_7$ なので

$$
\Gamma\le \mu^N_u-\mathcal L+E_u+e_2+e_7.
$$

全ての $d_u$ が正で分母も正だから、平均しても不等号は保存される。A3 を用いると

$$
\begin{aligned}
\Gamma&\le\langle\mu^N-h\rangle
+\langle h+E\rangle-\mathcal L+e_2+e_7\\
&\le\mu^C-\mathcal L+\langle h+E\rangle+e_2+e_3+e_7.
\end{aligned}
$$

A4 の平均は $\mu^C-\mathcal L\le\langle R-h\rangle$。代入して $\Gamma\le\langle R+E\rangle+e_2+e_3+e_7$ となる。高さ $h_u$ と共通の格子項 $\mathcal L$ は消えた。

次に A5、A6 を使う。$-A<0$ だから A6 の不等号が反転する。

$$
\begin{aligned}
R_u+E_u
&\le m\sum_t(\phi(a_t)-a_t\omega)
-A\log T_u+mAg+e_4+e_5\\
&\le m\sum_t(\phi(a_t)-a_t\omega)
-AQ+e_4+e_5+Ae_6 .
\end{aligned}
$$

$-Amg+mAg=0$ である。さらに

$$
-\omega-\log(v/\pi)=-\gamma+\lambda_1.
$$

$\phi(a_t)=a_t(\log a_t-1)$、$A=\sum_t a_t$ を代入し、同じ添字の和に展開する。

$$
\begin{aligned}
m\sum_t(\phi(a_t)-a_t\omega)-AQ
&=\sum_{j,t}a_t\left(\log a_t-1-\omega
-\frac1f\sum_\rho\log(w_{j\rho}v/\pi)\right)\\
&=\sum_{j,t}a_t\left(\log a_t-1-\gamma+\lambda_1
-\frac1f\sum_\rho\log w_{j\rho}\right)=P.
\end{aligned}
$$

この上界は $u$ に依存しないので平均しても成立し、A1 を使えば結論を得る。
<!-- proof-end -->

各条件の役割は、A1 が素数和と整除性の比較、A2 が格子の局所損失、A3 が周期写像の平均傾き、A4 が複素素点での大きさ、A5 が捻りの局所項、A6 が補助素数の下界、A7 が基礎格子の下界である。A6 の誤差だけは $A$ 倍される。この定理は七条件を満たす格子の存在定理ではない。

## 3. 余剰項の同定

素数和から予想される主項を引いた量を、有限可換群の文字の和として表す。$H$ を有限可換群（加法表記）とし、

$$
\mathcal G=(\mathbb Z/2\mathbb Z)^2\times H,\quad
\Phi=\{(0,e,h)\},\quad f=|\Phi|=2|H|
$$

とする。第一・第二座標は法2、$h,t\in H$ である。写像

$$
p_t(e_1,e_2,h)=(e_1+1,e_2+1,h+t)
$$

は補集合から $\Phi$ への全単射である。逆は二座標を反転し第三座標から $t$ を引く。以後、重みの添字 $t$ は有限集合 $T\subset H$ の元であり、第2節の整数添字と一対一に対応させる。

文字は群から複素単位円への準同型、すなわち $\psi(g+h)=\psi(g)\psi(h)$ を満たす写像とする。$\widehat{\mathcal G}$ は全ての文字の集合、$1$ は値が常に1の自明文字、上線は複素共役を表す。

素数 $p$ ごとに部分群 $I_p\subset\mathcal G$ と元 $\sigma_p\in\mathcal G$ を指定し、正整数 $i$ に対して

$$
\psi(p^i)=\frac1{|I_p|}\sum_{h\in I_p}\psi(i\sigma_p+h)
$$

とする。これは分岐した素数も扱うため、単一のFrobenius元ではなく剰余類全体の平均を使う規約である。素数冪以外ではvon Mangoldt関数が零となるので、その点の文字の値は和に影響しない。

有限の素数集合 $S_0$ に属する素数では $I_p\subset\Phi,\sigma_p\in\Phi$、特別な素数 $d\notin S_0$ では

$$
I_d=\{0,(1,0,0)\}
$$

とし、それ以外では $I_p=\{0\}$ とする。$g_i$ は $i\sigma_d+I_d$ の補集合に属する唯一の元（第一座標を反転する二元の一方）、$\chi_1(e_1,e_2,h)=(-1)^{e_1}$ と書く。

群の元と正整数は異なる対象であり、上の平均によって正整数上の文字の値を定義する。$G_\psi$ は文字ごとの中心化した素数冪和であり、$\Lambda$ は [von Mangoldt関数](../../NT/NT8/index.md#def-nt8-von-mangoldt) である。以下、和の添字は正整数を走り、$0<y<1$ では空和とする。[原始文字の中心化平滑和](../RHP4/index.md#def-rhp4-centered-sum) をこの有限群模型に拡張し、非自明文字ごとに複素定数 $\ell_\psi$ を指定する。非自明文字では

$$
G_\psi(y)=\sum_{n\le y}\Lambda(n)\psi(n)(y/n-1)+\ell_\psi y,
$$

自明文字では中心化の代わりに

$$
G_1(y)=\sum_{n\le y}\Lambda(n)(y/n-1)-y\log y+(1+\gamma)y
$$

とする。ここで $\gamma$ はEuler定数である。

<a id="def-rhp31-excess"></a>

<!-- formal-statement-start -->
> **定義（文字付き余剰項）**
>
> 上の有限群と関数族に対して $a>0,\ t\in H$、正値関数 $w:\Phi\to(0,\infty)$ を取る。文字付き余剰項を

$$
\mathrm{De}(a,t,w)=\frac1f\sum_{g\notin\Phi}
\sum_{\psi\in\widehat{\mathcal G}}
\overline{\psi(g)}\,w(p_tg)\,G_\psi(a/w(p_tg))
$$

> と定める。$\widehat{\mathcal G}$ は全ての文字の集合である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp31-excess -->
**定義の確認**

$H=\{0\}$、$a=1>0$、$t=0$、$w$ は定数2とする。第三座標を省くと $\Phi=\{(0,0),(0,1)\}$、補集合は $\{(1,0),(1,1)\}$。$p_0$ はそれぞれ $(0,1),(0,0)$ に写すので全単射であり、$w$ は両点で正である。文字は

$$
\psi_{r,s}(e_1,e_2)=(-1)^{re_1+se_2},
\qquad r,s\in\{0,1\}.
$$

座標の加法で指数が加算されるので準同型である。二つの生成元の像は二乗が1なので、この4個以外にはない。例えば $d=2$、$S_0=\varnothing$、全ての $\sigma_p=0$ として上の素数の規約を満たせる。評価点は全て $1/2$ なので素数冪和は空である。非自明文字の定数を $\ell_\psi=0$ とした模型では非自明文字の寄与は零で、自明文字の値は $G_1(1/2)=(\log2+1+\gamma)/2$。内側の和は各点で $\log2+1+\gamma$ であり、

$$
\mathrm{De}(1,0,w)=\frac12\cdot2\cdot2G_1(1/2)
=\log2+1+\gamma.
$$

分母2は $f$、二つの因子2は補集合の元の個数と重みである。空和だけでなく $a=6$、$\sigma_2=(0,1)$ に変更した場合を確認する。$I_2=\{(0,0),(1,0)\}$ だから

$$
\psi_{r,s}(2)=\frac{(-1)^s+(-1)^{r+s}}2
=\begin{cases}(-1)^s&r=0,\\0&r=1.\end{cases}
$$

引数3では素数3の重みは零、素数2の重みは $1/2$。補集合の $(1,1)$ では二つの $r=0$ の文字の寄与が加わり、$(1,0)$ では打ち消し合う。素数冪和の寄与は $(2/2)\cdot2\cdot(\log2)/2=\log2$。自明文字の中心化の寄与は $6(1+\gamma-\log3)$ なので、その和が $\mathrm{De}(6,0,w)$ となる。
<!-- definition-example-end -->

<a id="prop-rhp31-excess-identity"></a>

<!-- formal-statement-start -->
> **命題（素数和の余剰恒等式）**
>
> 上の群、素数ごとの部分群と元、関数の規格化を用いる。$a>0$ と正値関数 $w$、$t\in H$ に対し、$[z]_+=\max(z,0)$ と置くと

$$
\begin{aligned}
S(a,t,w)&=2\sum_{\substack{p\notin S_0\cup\{d\}\\\sigma_p\notin\Phi}}
\log p\sum_{i\text{ 奇数},\,i\ge1}[a/p^i-w(p_t(i\sigma_p))]_+\\
&\quad+\log d\sum_{i\ge1}[a/d^i-w(p_tg_i)]_+\\
&=a\left(\log a-1-\gamma+\ell_{\chi_1}
-\frac1f\sum_{\rho\in\Phi}\log w(\rho)\right)
+\mathrm{De}(a,t,w).
\end{aligned}
$$
<!-- formal-statement-end -->

### 証明の見取り図

文字の平均が剰余類の指示関数を作ることを確認して、中心化の定数項を分離する。

<!-- proof-start -->
### 証明

文字の直交性は、非零元 $z$ に対して $\psi_0(z)\ne1$ の文字を選び、全ての文字を $\psi_0$ 倍して和が不変であることから従う（有限可換群を巡回群の直積に分ければその文字を選べる）。文字の数は $|\mathcal G|=2f$ なので、$\sum_\psi\psi(z)$ は $z=0$ で $2f$、それ以外で0となる。整数上の文字の定義を代入すると

$$
\frac1{2f|I_p|}\sum_{h\in I_p}\sum_\psi\psi(i\sigma_p+h-g)
=\frac1{|I_p|}\sum_{h\in I_p}\mathbf1_{i\sigma_p+h=g}.
$$

$\mathbf1$ は条件が真なら1、偽なら0の指示関数である。該当する $h$ は高々一つなので、

$$
c_g(p^i)=\frac1{2f}\sum_\psi\overline{\psi(g)}\psi(p^i)
=\frac{\mathbf1_{g\in i\sigma_p+I_p}}{|I_p|}.
$$

$w_g=w(p_tg)$ と置いて $B_g=\sum_n\Lambda(n)c_g(n)[a/n-w_g]_+$ とする。全ての和は $n\le a/\min w$ に限られるので有限である。$S_0$ の素数は補集合に寄与しない。非分岐素数では第一成分が奇数倍でのみ1となる。特別な $d$ では補集合の一点に係数 $1/2$ が現れる。よって $S(a,t,w)=2\sum_{g\notin\Phi}B_g$。

$y_g=a/w_g$ とすると

$$
2B_g=\frac{w_g}{f}\sum_\psi\overline{\psi(g)}
\sum_{n\le y_g}\Lambda(n)\psi(n)(y_g/n-1).
$$

関数の定義を代入し $w_gy_g=a$ を使うと

$$
\begin{aligned}
2B_g&=\frac{w_g}{f}\sum_\psi\overline{\psi(g)}G_\psi(y_g)\\
&\quad+\frac af(\log(a/w_g)-1-\gamma)
-\frac af\sum_{\psi\ne1}\overline{\psi(g)}\ell_\psi .
\end{aligned}
$$

補集合は $\Phi$ の一つの剰余類である。$\Phi$ 上で非自明な文字の和は平行移動によって零になる。$\Phi$ 上で自明な文字は商の位数が2なので $1,\chi_1$ だけである。$\chi_1$ の補集合上の値は全て $-1$。従って最後の項の総和は $a\ell_{\chi_1}$。$p_t$ の全単射性で対数の和を $\Phi$ 上の和に戻すと結論を得る。
<!-- proof-end -->

実際の数体では $I_p$ は惰性群（慣性群、剰余体に自明に作用する部分群）、$\sigma_p$ は剰余体のFrobeniusの持ち上げである。

対応する [原始Dirichlet文字](../../ANT/ANT3/index.md#def-ant3-primitive) を $\chi_\psi$ とし、整数上の上の平均はその文字の素数冪での値に対応する。非自明文字について [Dirichlet L関数](../../ANT/ANT3/index.md#def-ant3-l-function) の対数微分を

$$
\ell_\psi=\frac{L'(1,\chi_\psi)}{L(1,\chi_\psi)}
$$

とする。プライムは文字を固定した複素変数 $s$ についての微分を表し、[境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary) によって分母は零でない。$\chi_1$ は実二次文字なので $\ell_{\chi_1}$ は実数である。

[七条件の会計不等式](#thm-rhp31-accounting) の $S$ に $S(a_t,t,w_j)$ の総和、$\lambda_1$ に $\ell_{\chi_1}$ を代入する。[素数和の余剰恒等式](#prop-rhp31-excess-identity) の実部を全ての $t,j$ で足せば

$$
\sum_{t,j}\operatorname{Re}\mathrm{De}(a_t,t,w_j)
\le e_1+e_2+e_3+e_4+e_5+Ae_6+e_7.
$$

## 4. 鎖の記録から七条件を得る

再構成稿 §18.3 の鎖の記録とは、各尺度 $x$ で構成すべき格子、補助素数とその数値評価 K1〜K8 をまとめたものである。ここではその存在を仮定して、七条件に必要な誤差の作り方を再現する。

記号を整理する。$x\ge1$ は尺度、$\varepsilon>0$ は固定した小さい実数、$m,k$ は正整数（liftの回数とレベルの大きさ）である。$T\subset H$ と $T_2\subset A_0\subset H$ は非空の選択集合、$A_0$ は [前講のhost fieldの構成](../RHP30/index.md#prop-rhp30-host) での固定文字の核である。

$$
\begin{aligned}
y&=x^\varepsilon,& b&=e^y,&a&=xb,\\
X'&=e^{x^{\varepsilon/3}},& b'&=a/X',\\
n&=|H|,& N_T&=|T|,&N_2&=|T_2|.
\end{aligned}
$$

この尺度で、

$$
\begin{aligned}
B_0&=2nmb\,y,\quad N_c=N_2kb\,y^2/n^2,\quad X''=xnX',\\
\Lambda_a&=\log(a\operatorname{rd}_E),\\
\mathcal B&=N_Ta(1+m^2/k)+m(B_0+N_c).
\end{aligned}
$$

$\operatorname{rd}_E$ は前講の根判別式である。$C_*\ge1,C_H\ge0,e_D,e_L\ge0$ を鎖の記録の定数・指数とする。

$\mathcal W$ は有限非空の添字集合、$N_u,M_u,R$ は正階数のHermitian格子とする。整数環を $\mathcal O_E$ とし、$R$ の代数的双対を

$$
R^\vee=\operatorname{Hom}_{\mathcal O_E}(R,\mathcal O_E)
$$

とする。これは整数環に値を取る $\mathcal O_E$ 線形写像の格子であり、各無限素点では双対ノルムを用いる。第2節の記号との対応は

$$
\mu^N_u=\mu(N_u),\qquad
\mu^M_u=\mu(M_u),\qquad
\mu^C=\mu(R^\vee).
$$

局所項 $E_{u,j}$ と傾きの広がりについて

$$
E_u=\sum_{j=1}^m E_{u,j},\qquad
s=\langle\mu^N-h\rangle,\qquad
u_F=\max_{u\in\mathcal W}(\mu_{\max}(N_u)-h_u)-s
$$

と置く。$d_u>0$ は第2節の平均の重みである。[極値傾き](../RHP19/index.md#def-rhp19-extreme-slopes) の最大傾きは全体の傾き以上なので、各 $u$ で

$$
\mu^N_u-h_u\le\max_{u'\in\mathcal W}(\mu_{\max}(N_{u'})-h_{u'}).
$$

正の重みで平均すると $s$ もこの最大値以下となり、$u_F\ge0$ である。

原稿 K1〜K8 の内容を以下に整理する。$\mu_{\min},\mu_{\max}$ は格子の最小・最大傾きである。$\mathcal I$ は指数損失、$g=\log(g_0g_1)$ は前講の二補助素数の対数である。

- K1: $S-\Gamma\le C_*N_Tmby^{e_L}$、$0\le\mathcal I\le C_*N_Tmby^{e_L}$。
- K2: 上側・下側の二つの傾き評価

$$
\begin{aligned}
\mu_{\max}(N_u)&\le\mu_{\max}(M_u)+\Gamma+\mathcal L-E_u+C_*mB_0,\\
\mu(M_u)+\Gamma+\mathcal L-E_u-\mathrm{Lo}_u&\le\mu(N_u),\\
\mathrm{Lo}_u&=C_*\mathcal I+C_*N_Tm(a/k+b')\log T_u+C_*X''+1.
\end{aligned}
$$

- K3: $0\le\delta\le1/2$、$\eta\ge0$、$0\le\epsilon\le1/4$、$(\eta+4\sqrt\epsilon)x^{C_H}\le6$ であり、$H_0>0,\ H_0\ge s-\mu_{\min}(R^\vee)$ のとき

$$
s-\log|\mathcal W|-
\frac{4u_F\log(1+H_0/u_F)+(\eta+4\sqrt\epsilon)H_0}{1-\delta}
\le\mu(R^\vee).
$$

$u_F=0$ の項は極限値0とする。

- K4: $\mu_{\min}(R^\vee)=-\mu_{\max}(R)$、$s+\mu_{\max}(R)\le x^{C_H}b$、A4 の形の上界が誤差 $C_*N_Ta\Lambda_a+C_*m(B_0+N_c)y^{e_D}$ で成立する。
- K5: $|E_{u,j}-Ag|\le C_*B_0$。
- K6: $|(h_u+A\log T_u)-(h_{u'}+A\log T_{u'})|\le C_*(N_Ta\Lambda_a+mB_0)$。
- K7: A6 の形の下界が誤差 $C_*\Lambda_a(1+m^2/k)$ で成立し、$\log T_u\le C_*my$、$|\log T_u-\log T_{u'}|\le C_*\log k$。
- K8: $\mu(M_u)\ge-C_*N_Ta\Lambda_a(1+m/k)$、$\mu_{\max}(M_u)\le C_*N_Ta\Lambda_a$、$\mu(N_u)\le\mu_{\max}(N_u)$。

これらは存在仮説の内容であり、独立な実数条件から新しく証明するものではない。

まず K1、K7 を $\mathrm{Lo}_u$ に代入すると

$$
\mathrm{Lo}_u\le e_2=C_*^2N_Tmby^{e_L}
+C_*^2N_Tm^2(a/k+b')y+C_*X''+1 .
$$

次に K2 の上側（$u$）から下側（$u'$）を引き、高さを引く。共通の $\Gamma+\mathcal L$ が消え、差は

$$
\mu_{\max}(M_u)-\mu(M_{u'})+C_*mB_0+\mathrm{Lo}_{u'}
+(E_{u'}-E_u)+(h_{u'}-h_u)
$$

以下である。K8 により最初の差は $C_*N_Ta\Lambda_a(2+m/k)$ 以下。K5 から $E_{u'}-E_u\le2C_*mB_0$。K6 と K7 を合わせると高さの差は $C_*(N_Ta\Lambda_a+mB_0)+C_*A\log k$ 以下。足して $u'$ について平均し、$u$ について最大を取ると

$$
\begin{aligned}
0\le u_F&\le U=K_F+e_2,\\
K_F&=C_*N_Ta\Lambda_a(3+m/k)+4C_*mB_0+C_*A\log k.
\end{aligned}
$$

<a id="lem-rhp31-spread"></a>

<!-- formal-statement-start -->
> **補題（傾きの広がりの対数評価）**
>
> $0\le u\le U,\ b,X>0,\ 0<H_0\le Xb$ なら

$$
u\log(1+H_0/u)\le (U+b)\log(1+X)
$$

> が成立する。$u=0$ では左辺を0とする。
<!-- formal-statement-end -->

### 証明の見取り図

対数の接線上界を利用し、小さい $u$ で発散する比を消す。

<!-- proof-start -->
### 証明

$u=0$ は右辺が非負なので成立する。$u>0$ では $\log z\le z-1$ に $z=(1+H_0/u)/(1+X)$ を入れて

$$
u\log(1+H_0/u)\le u\log(1+X)+\frac{H_0-uX}{1+X}.
$$

$-uX\le0$、$H_0\le Xb$ であり、$\log(1+X)=\int_0^X(1+t)^{-1}dt\ge X/(1+X)$。従って右辺は $U\log(1+X)+b\log(1+X)$ 以下である。
<!-- proof-end -->

K4 から $s-\mu_{\min}(R^\vee)=s+\mu_{\max}(R)\le x^{C_H}b$ であり、$x^{C_H}b>0$ なので K3 に $H_0=x^{C_H}b$ を入れられる。[傾きの広がりの対数評価](#lem-rhp31-spread) と $(1-\delta)^{-1}\le2$ から

$$
e_3=\log|\mathcal W|+8\log(1+x^{C_H})(U+b)+12b
$$

を得る。K1、K4、K5、K7、K8 から残る誤差をそれぞれ

$$
\begin{aligned}
e_1&=C_*N_Tmby^{e_L},\\
e_4&=C_*N_Ta\Lambda_a+C_*m(B_0+N_c)y^{e_D},\\
e_5&=C_*mB_0,\\
e_6&=C_*\Lambda_a(1+m^2/k),\\
e_7&=C_*N_Ta\Lambda_a(1+m/k)
\end{aligned}
$$

と取る。K5 では $m$ 個の誤差を足すため $mB_0$ が出る。これで七条件をすべて満たす。

## 5. 誤差の一様な吸収

十分大きい $x$ を取り、以下の尺度条件を用いる（外部文献：[原稿 §18.5](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec18_assembly.tex)）。

$$
\begin{gathered}
1\le b\le a,\quad mb\le a,\quad xm\le k\le x^5,\quad k\le a,\\
kb'\le a,\quad X''\le a,\quad 0\le\Lambda_a\le2y,\\
\log k\le5y,\quad\log(1+x^{C_H})\le(1+C_H)y,\\
N_T\ge1,\quad 0<A\le2N_Ta,\quad\log|\mathcal W|\le k .
\end{gathered}
$$

例えば $kb'\le a$ は $k\le X'$ に同値で、$x^5\le e^{x^{\varepsilon/3}}$ が十分大きい $x$ で成立する。$X''\le a$ は $nX'\le b$、すなわち $\log n+x^{\varepsilon/3}\le x^\varepsilon$ に同値である。$n\le2x^{2+8\varepsilon}$ ならこれも成立する。根判別式は円分体の導手の上界から $\log\operatorname{rd}_E=O(\log x+x^{\varepsilon/5}\log^2x)=o(y)$ なので $\Lambda_a=\log x+y+o(y)\le2y$。この導手評価では $Y_0\le x$ が必要である。

<a id="prop-rhp31-error"></a>

<!-- formal-statement-start -->
> **命題（七誤差の一様吸収）**
>
> 第4節の鎖の記録と上のサイズ条件を仮定する。$x\ge1,\ \varepsilon>0$ とし、$\kappa=\max(2,e_D,e_L+1)$ と置く。$y\ge260(1+C_H)C_*^2$ なら

$$
e_1+e_2+e_3+e_4+e_5+Ae_6+e_7
\le y^{\kappa+1}\mathcal B.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各誤差を $\mathcal B$ の非負な三項で支配し、広がりの評価に現れる追加の対数を一つの $y$ として数える。

<!-- proof-start -->
### 証明

$\mathcal B\ge N_Ta,\ mB_0,\ mN_c,\ a,\ k,\ b,\ 1$。$b'\le a/k$ と $mb\le a$ を用いると

$$
\begin{aligned}
e_1&\le C_*y^{e_L}\mathcal B,\\
e_2&\le C_*^2y^{e_L}\mathcal B
+2C_*^2yN_Ta\,m^2/k+(C_*+1)\mathcal B\\
&\le5C_*^2y^{\max(1,e_L)}\mathcal B.
\end{aligned}
$$

$m/k\le1$、$\Lambda_a\le2y$ を使って

$$
\begin{aligned}
e_4&\le3C_*y^{\max(1,e_D)}\mathcal B,\\
e_5&\le C_*\mathcal B,\\
Ae_6&\le 4C_*yN_Ta(1+m^2/k)\le4C_*y\mathcal B,\\
e_7&\le4C_*y\mathcal B .
\end{aligned}
$$

$K_F$ の三項は順に $8C_*yN_Ta,\ 4C_*\mathcal B,\ 10C_*yN_Ta$ 以下。従って $K_F\le22C_*y\mathcal B$ であり

$$
U+b\le28C_*^2y^{\max(1,e_L)}\mathcal B.
$$

$e_3$ の式に代入すれば

$$
\begin{aligned}
e_3&\le13\mathcal B+
224(1+C_H)C_*^2y^{1+\max(1,e_L)}\mathcal B\\
&\le237(1+C_H)C_*^2y^\kappa\mathcal B.
\end{aligned}
$$

最後の指数比較は $1+\max(1,e_L)=\max(2,e_L+1)\le\kappa$ による。$e_3$ 以外の係数和は $1+5+3+1+4+4=18$ だから、全体は $(18+237)(1+C_H)C_*^2y^\kappa\mathcal B$ 以下。仮定の260を使い $y^{\kappa+1}\mathcal B$ 以下になる。
<!-- proof-end -->

## 6. 平方根尺度とTheorem A

$\delta_2=N_2/n$、$D_0=N_Tmb\delta_2/2$ と置く。$D_0>0$ は余剰和から一つの点の評価へ移るための規格化因子である。原稿 §4 のサイズ条件を使う：

$$
\begin{gathered}
a\le2xb,\quad N_T\ge\tfrac12x^{-\varepsilon/8}n,\quad
x^{-\varepsilon}n\le N_2\le n,\\
x^{1/2-\varepsilon}\le m\le x^{1/2+\varepsilon/2},\quad
xm\le k\le n^2x^{1/2-\varepsilon},\quad x^{3\varepsilon/8}\ge26.
\end{gathered}
$$

<a id="prop-rhp31-normalization"></a>

<!-- formal-statement-start -->
> **命題（平方根尺度の規格化）**
>
> 上のサイズ条件を満たす正の $a,b,x,n,m,k,N_T,N_2,\varepsilon$ について

$$
\frac{\mathcal B}{D_0}\le\frac{10}{13}x^{1/2+3\varepsilon}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

$\mathcal B$ の各項を個別に $D_0$ で割り、最も大きい指数でまとめる。

<!-- proof-start -->
### 証明

$1/\delta_2\le x^\varepsilon$、$n/N_T\le2x^{\varepsilon/8}$ である。第一項は

$$
\frac{2a}{b\delta_2}(1/m+m/k)
\le4x^{1+\varepsilon}(x^{-1/2+\varepsilon}+1/x)
=4x^{1/2+2\varepsilon}+4x^\varepsilon .
$$

第二項は $4nm x^\varepsilon/(N_T\delta_2)\le8x^{1/2+21\varepsilon/8}$。第三項は $2k x^{2\varepsilon}/(nN_T)\le4x^{1/2+9\varepsilon/8}$ である。全て $x^{1/2+21\varepsilon/8}$ 以下の指数なので

$$
\mathcal B/D_0\le20x^{1/2+21\varepsilon/8}
\le(20/26)x^{1/2+3\varepsilon}.
$$
<!-- proof-end -->

中心となる二項は $x/m$ と $m$ である。$(m-\sqrt x)^2\ge0$ を $m>0$ で割ると $m+x/m\ge2\sqrt x$。従って $m=\sqrt x$ が釣合いの点になる。他の二項は $k$ の下界と上界で制御する。

Theorem A は、任意に大きい窓 $[Y,Y^{3/2}]$ の全ての $x$ で、前講の許容データを選び、各 $u_0\in A_0$ について

$$
\sum_{t,j}\operatorname{Re}\mathrm{De}(a_t,t,w_{u_0,j})
\le x^{C\varepsilon}\mathcal B
$$

を得る主張である（[原稿 §6](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec6_reduction.tex)）。$a\le a_t\le a+a/(kx^{13})$、節点は前講の厚い・薄い位置の条件を満たす。定数 $C$ は絶対定数である。

条件付きの導出は次の順序になる。Selmer窓の存在と鎖の記録の存在を仮定する。まず原始文字 $\psi_0$、許される $\varepsilon>0$ を固定し、窓に必要な $J$ を選ぶ。次いで $C_*,C_H$ と全てのサイズ条件に必要な下限 $x_0$ を定める。存在仮説で $Y\ge x_0$ の窓を得て、各 $x$ で鎖の記録を選ぶ。

第4節の七条件、[七条件の会計不等式](#thm-rhp31-accounting)、[素数和の余剰恒等式](#prop-rhp31-excess-identity)、[七誤差の一様吸収](#prop-rhp31-error) を順に使うと $C=\kappa+1$ が得られる。

原稿の想定 $e_D=2,e_L=0$ なら $C=3$ である。$C_*,C_H$ は $\varepsilon$ に依存してよいが、指数 $C$ を $\varepsilon$ に依存させてはならない。従って鎖の記録の指数 $e_D,e_L$ には $\varepsilon$ と尺度 $x$ に依存しない上界が必要である。

解析側への出口は [原稿 §4 の点評価](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec4_point.tex) である。ここで必要な三つの解析的評価を先に明記する。$x\ge3$、$|a_t/b-x|\le1$、$b'X'=xb$ とし、全ての文字について

$$
\begin{aligned}
|wG_\psi(A'/w)-w'G_\psi(A'/w')|
&\le3A'|w-w'|/\min(w,w'),\\
|G_\psi(z)-G_\psi(x)|&\le M_0\quad(|z-x|\le1),\\
|G_\psi(z)|&\le\omega' z\quad(z\ge X'/3)
\end{aligned}
$$

とする。第一式は $A'>0,\ 0<w,w'\le A'$ の範囲で用いる。第一、第二式は原稿の正則性補題、第三式は素数定理型の評価を入力とする。$M_0$ はここでの正則性定数で、主項の記号 $M$ と異なる。

厚い位置は $\rho=(0,1,h)$ で $h\in T_2+u_0$ となるものとする。他の位置は薄い位置とまとめて呼ぶ。厚い位置では $b\le w\le b+\eta'\le2b$、他では $w\le2b'$ とする。薄い位置では

$$
a_t/w\ge (x-1)b/(2b')\ge X'/3
$$

なので $|wG_\psi(a_t/w)|\le\omega'(x+1)b$。文字の数は $2f$、補集合の元は $f$ 個以下だから、余剰項の薄い部分の絶対値は $2f\omega'(x+1)b$ 以下である。厚い位置では $2b\le a_t$ なので第一の評価で節点を $b$ に置換できる。一項の差は $3(x+1)\eta'$ 以下、総誤差は $6f(x+1)\eta'$ 以下である。

次に $u_0$ について平均する。厚い位置へ移る元は $g=(1,0,s+u_0-t)$（$s\in T_2$）である。その文字の共役を足して平均すると

$$
\overline{\psi(1,0,0)}\,\psi(0,0,t)
\sum_{s\in T_2}\overline{\psi(0,0,s)}
\frac1{|A_0|}\sum_{u_0\in A_0}\overline{\psi(0,0,u_0)}.
$$

最後の平均は $\psi$ が $A_0$ 上で自明なら1、そうでなければ0である（平行移動による文字の直交性）。自明となる文字全体を $\Psi_0$ と書く。$T_2\subset A_0$ なので残った文字の $s$ の和は $N_2$。$\epsilon_\psi=\psi(1,0,0)=\pm1$ と置けば、節点を置換した厚い部分の平均は

$$
\frac{b\delta_2}{2}
\sum_{\psi\in\Psi_0}\epsilon_\psi\psi(0,0,t)G_\psi(a_t/b).
$$

第二の評価で引数を $x$ に戻すと、一つの $t,j$ での誤差は $(b\delta_2/2)|\Psi_0|M_0$ 以下。$K\subset\Psi_0$ は固定文字の冪の集合とし、$\epsilon_\psi=1$ とする。$c_\psi=1$（$H$ 上自明）または $1/(3o+1)$（それ以外）とし、$o$ は原始文字の位数とする。原稿の文字分布評価を入力として

$$
\left|\sum_{t\in T}\psi(0,0,t)-c_\psi N_T\right|
\le \nu N_T\qquad(\psi\in K)
$$

を使う。$K$ 以外では文字和の絶対値が $N_T$ 以下なので、実部の下界を取って

$$
\begin{aligned}
\sum_{\psi\in K}c_\psi\operatorname{Re}G_\psi(x)
&\le \frac{\mathrm{Err}}{D_0}
+\sum_{\psi\in\Psi_0\setminus K}|G_\psi(x)|\\
&\quad+\nu\sum_{\psi\in K}|G_\psi(x)|+|\Psi_0|M_0\\
&\quad+\frac{2f\omega'(x+1)b+6f(x+1)\eta'}{b\delta_2/2}
\end{aligned}
$$

となる。ここで $\mathrm{Err}=x^{C\varepsilon}\mathcal B$ は余剰項の総和の $u_0$ 平均の上界である。各 $u_0$ について Theorem A の上界が成り立つので平均してもよい。

前講の節点条件と補助素数評価により $2f(x+1)\omega'\le1/x$、$6f(x+1)\eta'\le b/x$ を満たすものを選ぶ。最後の行は $4/(x\delta_2)\le4x^{\varepsilon-1}$ 以下。$\nu=o x^{-1+\varepsilon}$、固定文字の $|G_\psi(x)|=O(x)$、$|\Psi_0|=4o$、$M_0=O(\log x)$ から文字分布誤差とこの損失の和は $O(x^\varepsilon+\log x)$ であり、十分大きい $x$ で $(3/13)x^{1/2+(C+3)\varepsilon}$ 以下となる。[平方根尺度の規格化](#prop-rhp31-normalization) の $10/13$ を加え、固定文字の冪から誘導される原始文字を $\chi^{(i)}$ として

$$
G(x)+\frac1{3o+1}\sum_{i=1}^{o-1}\operatorname{Re}G_{\chi^{(i)}}(x)
\le x^{1/2+(C+3)\varepsilon}+\sum_{\psi\in\Psi_0\setminus K}|G_\psi(x)|
$$

が得られる。ここで $K$ は固定文字の冪の集合、$\Psi_0\setminus K$ は二つの補助二次文字で捻った $3o$ 個の文字である。前講で扱った補助素数評価が窓全体で $|G_\psi(x)|\le x^{1/2+\varepsilon}$ を保証する。固定した $o,C,\varepsilon$ に対して $x^\varepsilon\to\infty$ かつ $C\ge0$ なので、右辺は十分大きい $x$ で $x^{1/2+(C+4)\varepsilon}$ 以下となる。

[区間上の片側判定](../RHP4/index.md#thm-rhp4-interval-landau) の零点の留数の符号に基づく議論を、原稿 §2 の正係数の文字付き版で適用する。係数 $1/(3o+1)>0$ である。各零点 $\rho$ における変換の留数は $-c_\rho/(\rho(\rho-1))$ で、$c_\rho$ は零点位数の非負線形結合である（実部を取る文字の項は共役文字と二等分する）。一つでも位数が正なら $c_\rho>0$ で相殺しない。

実零点 $0<\rho<1$ では分母が負なので留数は正である。区間版判定の証明では、実中心 $\sigma>2$ に最も近い極が実零点 $\rho$ で、$\sigma-\rho<\sigma-\theta$ の場合も扱う必要がある。ここで $\theta=1/2+(C+4)\varepsilon$ と置いた。

その極が一意に最も近ければ、[区間上の片側判定](../RHP4/index.md#thm-rhp4-interval-landau) の記号

$$
A_j(\sigma)=\frac{(-1)^j}{j!}F^{(j)}(\sigma)
$$

を用いる。直前の不等式の左辺を実関数 $V(x)$ とすると、ここでの $F$ は前講と同じ積分

$$
F(s)=\int_1^\infty V(x)x^{-s-1}\,dx
\qquad(\operatorname{Re}s>1)
$$

の有理型接続である。$F^{(j)}$ は複素変数 $s$ についての $j$ 階微分を表す。正の留数 $c$ により

$$
A_j(\sigma)=c(\sigma-\rho)^{-j-1}+O(r^{-j})
$$

は正の主項を持つ（$r>\sigma-\rho$ は次の極より手前の半径）。従って、十分大きい $j$ で

$$
2A_j(\sigma)=|A_j(\sigma)|+A_j(\sigma)
\ll(\sigma-\theta)^{-j}
$$

という前講の評価と矛盾する。両辺を $(\sigma-\rho)^{-j-1}$ で割ると左辺は $2c>0$、右辺は0に近づくためである。

同じ距離の非実極があれば、中心をその虚部側に移して距離を短くする前講の議論を使える。最短距離が $\sigma-\theta$ 以上なら、実部が $\theta$ より大きいと仮定した極の虚部側へ中心を移して距離を短くする。従って実零点の場合にも符号による打消しは起こらない。

$\varepsilon$ を $\theta<1$ となる範囲に制限して、原稿の区間版判定を適用すれば、$\operatorname{Re}s>\theta$ に零点がない。

仮に実部 $\beta>1/2$ の零点があれば $0<\varepsilon<(\beta-1/2)/(C+4)$ を許容範囲内で選び矛盾する。

$o=1$ はゼータ関数の場合で、$o>1$ は第一冪が目的の原始文字である。非原始文字への移行は [原始化と臨界帯の零点](../RHP1/index.md#prop-rhp1-imprimitive-strip)、対称性は [原始文字の零点反射](../RHP1/index.md#thm-rhp1-primitive-reflection) による。

この出口は原稿の Selmer窓・鎖の記録の存在を証明したものではない。また $Y$ を任意に大きく取れることと、全ての十分大きい $Y$ で窓を作れることは異なる。必要なのは前者である。

## 7. 可読Lean版の主不等式

ここから記号を切り替える。$D$ は固定法の許容データ、$a=xb$、$f$ は無限素点の数、$m$ はliftの回数、$M$ は mainAmount、$r_0$ は totalRemainder、$d_T$ は targetDim とする。$l=\log b$、$L=fa l^4$、$E_0=fa l^3$、$I_0=10\log(1+2b^2)E_0$ と置く。

Leanの Theorem A(a) は各複素素点で二乗ノルムが $\exp(M-mr_0+L)$ 以下となる短い整数形式が始域を張るという入力である。B は選んだ平行移動集合 $V$ について、始域次元 $d_S$ と像の張る次元が

$$
|V|d_S\le5d_T\log(1+2b^2),\qquad
\dim\sum_{g\in V}\operatorname{im}P_g\ge(1-4/b^2)d_T
$$

を満たすという入力である。短い形式の像はこの和を張るので、その中から独立な $n$ 個を選べる。従って $(1-4/b^2)d_T\le n\le d_T$。Hadamardの不等式（Gram行列式は対角成分の積以下）により、各素点での二乗共体積は $\exp(n(M-mr_0+L))$ 以下。対数を取ると $c\le n(M-mr_0+L)$ となる。A(b) の指数損失は $|V|d_S(2E_0)$ 以下で、B の個数上界により $\delta\le d_TI_0$。Theorem C はこの同じ独立族について $d_T(M-3L)\le c+2\delta$ を与える。[有理Gram行列式と局所損失の会計](../RHP18/index.md#prop-rhp18-determinant-budget) と同じく指数の係数は2である。

<a id="thm-rhp31-star"></a>

<!-- formal-statement-start -->
> **定理（共体積比較による主不等式）**
>
> $m,f,a>0,\ b>1$、$d_T>0$、$M,r_0,c,\delta$ は実数、$n$ は非負整数とする。上で定義した $l,L,E_0,I_0$ を用いる。$l\ge 100$ とし、

$$
\begin{gathered}
(1-4/b^2)d_T\le n\le d_T,\quad M+L\ge0,\\
c\le n(M-mr_0+L),\quad \delta\le d_TI_0,\\
d_T(M-3L)\le c+2\delta
\end{gathered}
$$

> を仮定する。このとき

$$
mr_0\le fa(\log b)^5 .
$$
<!-- formal-statement-end -->

### 証明の見取り図

次元の異なる主項を符号条件で比較し、残った誤差を独立族の個数で割る。

<!-- proof-start -->
### 証明

三つの共体積・指数の評価をつなぐと

$$
d_T(M-3L)\le n(M+L)-nmr_0+2d_TI_0.
$$

$n(M+L)\le d_T(M+L)$ であるから

$$
nmr_0\le d_T(4L+2I_0).
$$

$b=e^l$、$l\ge100$ なので $4/b^2\le1/2$。従って $n\ge d_T/2>0$。誤差は非負なので $d_T/n\le2$ を使い $mr_0\le8L+4I_0$ を得る。

$1+2b^2\le3b^2$ から $\log(1+2b^2)\le2l+\log3$。従って

$$
8L+4I_0\le fa l^3(88l+40\log3).
$$

$\log3<2$ であり、$l\ge100$ では $l^2-88l=l(l-88)\ge1200>80$。従って右辺は $fa l^5$ 以下である。
<!-- proof-end -->

実際の Lean の尺度は $(\log b)^{100}\le x$、$x^{10^6}\le x_1$、$x_1^{10^6}\le b$、$\log\log b\ge10^{12}P.\mathrm{constantBound}$ などであり、最後の比較は Data の HasLogBound によって証明されている。本講の $l\ge100$ は数値比較だけに十分な明示的条件であり、許容データの全条件を置き換えるものではない。Leanの $M$ は非負であるため $M+L\ge0$ も成立する。ここでの $r_0$ は前節の De の総和と同一の式ではない。

[可読版 OneSidedBound.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean) では次の評価を導いている。

$$
R(x)\le \varphi(q_0)(\log b)^6/m+|R(x_1)|+
(\log b)|R_1(x_1)|
$$

を得る別の解析的還元を使う。$R$ は [RHP2の余項](../RHP2/index.md#def-rhp2-remainder)（固定法 $q_0$）、$R_1$ は法1の場合。前講の尺度と短い余項の評価 $|R(x_1)|,|R_1(x_1)|\le x^{-2}$ を入れると

$$
R(x)\le64\varphi(q_0)x^{-1/2+6\varepsilon}+x^{-2}+2x^{\varepsilon-2}
\le(64\varphi(q_0)+3)x^{-1/2+6\varepsilon}.
$$

最後は $x\ge1$ で指数を比較した。整数から実数への移行は [整数評価の実数への拡張](../RHP3/index.md#prop-rhp3-discrete-extension)、零点の排除は [片側零点判定](../RHP3/index.md#thm-rhp3-one-sided-criterion) を用いる。この経路では $q_0,d$ を固定するので、変動する補助体のSelmer窓の存在を仮定する経路とは量化が異なる。

## 8. 演習と詳細解答

<a id="ex-rhp31-a1"></a>
### A1. 正の重み
- Level: A

$d_1=2,d_2=3$、$\mu^N=(7,10)$、$h=(1,4)$、$e_3=1$ のとき A3 が与える下界を求めよ。

<!-- solution-start -->
[七条件の会計不等式](#thm-rhp31-accounting) の平均は $(2(7-1)+3(10-4))/5=30/5=6$。A3 は $6-1\le\mu^C$、すなわち $\mu^C\ge5$。
<!-- solution-end -->

<a id="ex-rhp31-a2"></a>
### A2. 補助項の相殺
- Level: A

$m=3,A=4,g=2,Q=5,e_5=1,e_6=1/2$ とする。$E_u-A\log T_u$ の上界を求めよ。

<!-- solution-start -->
[七条件の会計不等式](#thm-rhp31-accounting) の A5 より $E_u\le3\cdot4\cdot2+1=25$。A6 より $\log T_u\ge5+6-1/2=10.5$。差は $25-4\cdot10.5=-17$ 以下。式で書けば $-AQ+e_5+Ae_6=-20+1+2=-17$ で一致する。
<!-- solution-end -->

<a id="ex-rhp31-a3"></a>
### A3. 分岐した素数
- Level: A

$H=\{0\}$、$I_d=\{(0,0),(1,0)\}$、$\sigma_d=(0,1)$ とする。$i=1,2$ の補集合の元と係数を求めよ。

<!-- solution-start -->
$i=1$ の剰余類は $\{(0,1),(1,1)\}$ で $g_1=(1,1)$、$i=2$ は $2\sigma_d=(0,0)$ なので $g_2=(1,0)$。[素数和の余剰恒等式](#prop-rhp31-excess-identity) の係数 $c_{g_i}(d^i)$ は両方 $1/2$。和 $S$ は2倍するので両者の最終係数は $\log d$ である。
<!-- solution-end -->

<a id="ex-rhp31-a4"></a>
### A4. 指数の二倍
- Level: A

二次元の整数格子で $F=3\mathbb Z\times2\mathbb Z$ と $\mathbb Z^2$ の指数と二乗共体積比を求めよ。

<!-- solution-start -->
商は $\mathbb Z/3\mathbb Z\times\mathbb Z/2\mathbb Z$ なので指数6。二乗共体積は基底ベクトルの内積を成分とするGram行列の行列式である。標準ユークリッド内積で基底 $v_1=(3,0),v_2=(0,2)$ とすると

$$
(\langle v_i,v_j\rangle)_{i,j=1}^2
=\begin{pmatrix}9&0\\0&4\end{pmatrix}.
$$

二乗共体積は $9\cdot4=36$、標準格子では基底が正規直交するので1である。対数比は $\log36=2\log6$ であり、[有理Gram行列式と局所損失の会計](../RHP18/index.md#prop-rhp18-determinant-budget) の指数の二倍と整合する。
<!-- solution-end -->

<a id="ex-rhp31-b1"></a>
### B1. 誤差指数の依存
- Level: B

$e_D=1,e_L=3/2$ と $e_D=2,e_L=0$ の場合の $\kappa,C$ を求め、追加の対数がどこに現れるか説明せよ。

<!-- solution-start -->
[七誤差の一様吸収](#prop-rhp31-error) より第一の場合は $\kappa=\max(2,1,5/2)=5/2$、$C=7/2$。第二の場合は $\kappa=2,C=3$。第一の場合の $e_2$ は $y^{3/2}$ を含む。その項を含む $U$ に $e_3$ の $\log(1+x^{C_H})=O(y)$ が掛かるので $y^{5/2}$ が必要になる。最後のもう一つの $y$ は固定係数を吸収するためである。
<!-- solution-end -->

<a id="ex-rhp31-b2"></a>
### B2. 規格化の再計算
- Level: B

$\mathcal B$ の第二項・第三項を $D_0$ で割り、指数 $21\varepsilon/8,9\varepsilon/8$ を再現せよ。

<!-- solution-start -->
[平方根尺度の規格化](#prop-rhp31-normalization) の条件から

$$
\frac{mB_0}{D_0}=\frac{4nm x^\varepsilon}{N_T\delta_2}
\le8x^{1/2+\varepsilon/8+\varepsilon/2+\varepsilon+\varepsilon}
=8x^{1/2+21\varepsilon/8}.
$$

また

$$
\frac{mN_c}{D_0}=\frac{2k x^{2\varepsilon}}{nN_T}
\le\frac{2n}{N_T}x^{1/2+\varepsilon}
\le4x^{1/2+9\varepsilon/8}.
$$

第三項では $N_2/\delta_2=n$ が効くので $x^\varepsilon$ の因子を別途足す必要はない。
<!-- solution-end -->

<a id="ex-rhp31-b3"></a>
### B3. 主項の符号
- Level: B

$n=5,d_T=10,M=-3,L=1$ のとき $n(M+L)\le d_T(M+L)$ が成立するか。何が問題か。

<!-- solution-start -->
$M+L=-2$ なので左辺は $-10$、右辺は $-20$ であり成立しない。[共体積比較による主不等式](#thm-rhp31-star) の比較は $n\le d_T$ に非負の $M+L$ を掛けるため、その符号条件を外せない。この模型は全許容データではなく、消去に使う一つの推論への反例である。
<!-- solution-end -->

<a id="ex-rhp31-b4"></a>
### B4. 対数評価の境界
- Level: B

$U=3,b=2,X=4,H_0=8,u=1$ と $u=0$ について対数評価を確認せよ。

<!-- solution-start -->
[傾きの広がりの対数評価](#lem-rhp31-spread) の条件 $H_0\le Xb=8$ と $0\le u\le3$ が成立する。$u=1$ なら左辺は $\log9$、右辺は $5\log5=\log3125$、$9\le3125$ なので成立する。$u\downarrow0$ では $u\log(u+8)-u\log u\to0$ なので $u=0$ の定義とも連続である。
<!-- solution-end -->

<a id="ex-rhp31-c1"></a>
### C1. 次元補正から主不等式へ
- Level: C

第7節の入力を用いて $mr_0$ の上界を導け。さらに $l=100$ で誤差を数値的に比較し、$r_0$ の非負性が必要か説明せよ。

<!-- solution-start -->
C の下界に A/B の上界を入れると

$$
d_T(M-3L)\le n(M+L)-nmr_0+2d_TI_0.
$$

$n\le d_T$ と $M+L\ge0$ から $nmr_0\le d_T(4L+2I_0)$。$4/b^2\le1/2$ だから $n\ge d_T/2>0$。除算し、$4L+2I_0\ge0$ を使うと $mr_0\le8L+4I_0$。$l=100$ ではこれを $fa l^3$ で割った値は高々 $88\cdot100+40\log3<8880$、目標値は $l^2=10000$ なので成立する。$r_0$ は負でもよい。次元比を掛けたのは非負の誤差であり、余項そのものではない。
<!-- solution-end -->

<a id="ex-rhp31-c2"></a>
### C2. 量化と零点の排除
- Level: C

$C=3$ で実部 $0.53$ の零点が存在すると仮定する。$\varepsilon$ の選択を示し、窓の一点でだけ評価を証明しても足りない理由を述べよ。

<!-- solution-start -->
$C+4=7$。許容上限を $\varepsilon_1>0$ として $\varepsilon=\min(\varepsilon_1/2,0.002)$ を選ぶと $1/2+7\varepsilon\le0.514<0.53$。[区間上の片側判定](../RHP4/index.md#thm-rhp4-interval-landau) の仮定に必要なのは任意に大きい $Y$ に対する全区間 $[Y,Y^{3/2}]$ の上界である。一点で小さくても他の点で大きい余項を排除できず、区間版の符号・零点の議論を適用できない。固定した $C$ だからこそこの $\varepsilon$ を先に選べる。
<!-- solution-end -->

## 9. 次講

本講の会計・余剰恒等式・誤差と規格化は条件を明記して再構成した。可読Lean版の主不等式と、再構成稿の条件付きTheorem Aは別の経路である。次講では Rubinstein v2 の13仮定と Adriazola再構成稿の最終証明責務を照合する。
