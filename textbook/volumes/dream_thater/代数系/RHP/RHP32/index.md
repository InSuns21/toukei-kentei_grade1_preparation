# RHP32 13仮定と最終証明責務

前提講座：[RHP31 七つの会計条件とTheorem A](../RHP31/index.md)、[RHP4 主不等式(M)と補助評価(B)/(C)](../RHP4/index.md)、[RHP30 体・素数・重み・節点の選択](../RHP30/index.md)、[RHP18](../RHP18/index.md)、[RHP19](../RHP19/index.md)。

## 1. 一点の不等式と窓全体の存在

前講では七条件を使って共通の主項を消去した。今回は同じ目的を別の記法で実現する。重要なのは、各不等式を証明することと、全ての不等式を同時に満たすデータを必要な尺度で供給することが別の問題だという点である。

資料は [Rubinstein主導の解説 v2（2026年11月22日、12月9日改訂）§III.11](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=193) と [Adriazola §18.7（11月24日固定版）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec18_assembly.tex#L1) である。前者はζに特化した条件付き再構成であり、13条件の全てを無条件に証明した解説ではない。後者の七条件も番号だけでは対応しない。

例えば、各整数尺度で適切な値が存在するという命題と、一つの値が全尺度で適切であるという命題は異なる。前者から後者を導くには追加の論証が要る。この区別を素数の選択、重みの構成、誤差定数に適用する。

## 2. 一つの平行移動での入力

$x\ge1$ を尺度、$0<\varepsilon\le1$ を小さい指数、$b\ge1$、$a=xb$ とする。

$H$ は位数 $n$ の有限可換群、$T,T_2\subset H$ はラベル集合と選択列集合、$m$ は反復回数、$k$ は補助的な整数パラメータである。

$u\in H$ は左乗法による平行移動 $s\mapsto us$ を指定する。以下、対数は自然対数とする。

重み $w_{u,j}(v,s)>0$ は $v\in\{1,-1\},s\in H,1\le j\le m$ に対応する。

$\langle\log w_{u,j}\rangle$ は $2n$ 個の値の算術平均とする。

$a_t$ はラベル $t\in T$ ごとの非負の次数パラメータであり、$A=\sum_{t\in T} a_t$ と置く。

$P_{u,t,j}$ は [二次文字付き重み表](../RHP4/index.md#def-rhp4-weight-table) の $P(a_t,w_{u,j},t)$、$M_{u,t,j}$ はその主項である。本講の行 $v=-1,1$ は RHP4 の行 $(1+v)/2=0,1$ に対応する。算術的な表を使う第6節では $H,q,d$ を RHP4 の条件に合わせる。第4節の実数計算では H0〜H11 を入力とする。

H0 は $a_t=0$ も許す。この場合は正の部分 $(a_t/r-w)_+$ が全て0になるので $P_{u,t,j}=0$ とし、$a_t\log a_t$ の右極限0によって主項も0と定める。

$$
P_u=\sum_{t\in T}\sum_{j=1}^m P_{u,t,j},
\qquad M_u=\sum_{t\in T}\sum_{j=1}^m M_{u,t,j}.
$$

各 $u$ について有限非空集合 $W_u$ を用意する。

その要素（word）は鎖の選択を指定するラベルである。

原典の係数体 $L_0$ は総虚数体、$\mathcal O_{L_0}$ はその整数環である。補助素数で構成する体 $E$ と係数体 $L_0$ を区別する。各 $w$ の初段格子と貼り合わせた格子を $\Lambda_w^0,\Lambda_w^{\rm gl}$ とする。いずれも正階数の [Hermitian格子](../RHP18/index.md#def-rhp18-hermitian-lattice) で、後者が張る $L_0$ ベクトル空間を $U_w$、その次元を $d_w$ とする。

傾きは [格子の傾き](../RHP18/index.md#def-rhp18-slope) を数体次数で割り、さらに2倍する RHP19 と同じ規格化である。$r=\operatorname{rk}L>0$、$n_0=[L_0:\mathbb Q]$ として

$$
\mu(L)=\frac{2\widehat{\deg}(L)}{n_0r},
\qquad
\mu_{\max}(L)=\sup_{0\ne P\subseteq L}\mu(P).
$$

上限は非零飽和部分格子 $P$ に限って取る。後者と $\mu_{\min}$ は [極値傾き](../RHP19/index.md#def-rhp19-extreme-slopes) の定義に従う。最大を取る部分格子には $L$ 自身も含まれるので $\mu(L)\le\mu_{\max}(L)$ である。

$R$ を正階数の Hermitian 格子、それが張る $L_0$ 空間を $U'$ とする。原典 (III.303) の整数環上の代数的双対は

$$
R^\vee=\operatorname{Hom}_{\mathcal O_{L_0}}(R,\mathcal O_{L_0})
=\{\lambda\in\operatorname{Hom}_{L_0}(U',L_0):\lambda(R)\subseteq\mathcal O_{L_0}\}.
$$

左辺の整数環上の線形写像は係数体に拡張して右辺の写像と同一視している。これは Euclid 内積によるベクトルとの同一視ではない。無限素点では双対ノルムを用い、$\mu_C=\mu(R^\vee)$、$\mu_-=\mu_{\min}(R^\vee)$ とする。

周期写像 $\beta_w:U_w\to\operatorname{Hom}_{L_0}(U',L_0)$ は $L_0$ 線形である。$h_w$ は非零の $\beta_w$ に対する [写像の高さ](../RHP19/index.md#def-rhp19-map-height) の上界となる実数で、零写像に対し対数ノルムを定義する必要はない。H1、H3、H8、H9 では同じ $h_w$ を使う。

以下の略記を用いる。$L_v(w)$ は word に付随するレベル素数（従ってその対数は正）、添字 $w$ は $W_u$ を走る。

$$
\begin{aligned}
\mu_w&=\mu(\Lambda_w^{\rm gl}), & v_w&=\mu_{\max}(\Lambda_w^{\rm gl}),\\
p_w&=\mu(\Lambda_w^0), & q_w&=\mu_{\max}(\Lambda_w^0),\\
\ell_w&=\log L_v(w).
\end{aligned}
$$

階数で重み付けした平均と広がりを次で定める。

$$
\langle Z_w\rangle_d=\frac{\sum_{w\in W_u}d_w Z_w}{\sum_{w\in W_u}d_w},
\quad
s=\langle\mu_w-h_w\rangle_d,
\quad
U=\max_{w\in W_u}(v_w-h_w)-s.
$$

H0、H11 で分母が正である。各 $\mu_w-h_w\le v_w-h_w\le\max_{w'}(v_{w'}-h_{w'})$ を正の階数で平均すれば $U\ge0$ が従う。ここからの $s$ は平均傾きであり、重み表の列添字 $s\in H$ とは別である。$G_*$ は共通の整除利得、$F_0$ は共通の格子補正、$E_w=\sum_j E_{w,j}$ は局所補正、$I_u\ge0$ は指数損失である。

$\ell_g=\log(g_0g_1)$ は二つのレベル補助素数の対数和とする。根判別式は体 $E$ の判別式 $\Delta_E$ から $\operatorname{rd}_E=|\Delta_E|^{1/[E:\mathbb Q]}$ と定め、$\rho=\operatorname{rd}_E/2>0$ とする。

$\chi_d$ は素数 $d$ の二次文字、$c_d=L'(1,\chi_d)/L(1,\chi_d)$ は [原始文字の中心化平滑和](../RHP4/index.md#def-rhp4-centered-sum) の $c_{\chi_d}$ である。ダッシュは $\chi_d$ を固定して $L(\sigma,\chi_d)$ の複素変数 $\sigma$ を微分し $\sigma=1$ で評価する記号であり、分母は境界非零性により非零である。$\gamma$ は Euler 定数とする。次の記号は消去計算のために導入する。

$$
\begin{aligned}
\log\Omega&=\gamma+\log(\pi/\rho)-c_d,\\
S&=m\sum_t(a_t\log a_t-a_t-a_t\log\Omega),\\
C&=\sum_j(\langle\log w_{u,j}\rangle+\log(\rho/\pi))+m\ell_g.
\end{aligned}
$$

$0\log0=0$ と約束する。以下の主項の和では $a_t=0$ の項全体を0と読む。主項を展開すれば

$$
M_u=\sum_{t,j}a_t(\log a_t-1-\gamma+c_d-\langle\log w_{u,j}\rangle)
=S-AC+mA\ell_g.
$$

最後の等式は $\log(\pi/\rho)+\log(\rho/\pi)=0$ と、$\ell_g$ の項の相殺による。$L_a=\log(a\operatorname{rd}_E)$、$b',X''$ は補助尺度、$B_0,N_c$ は誤差単位である。

## 3. H0〜H11：必要な入力

原典 §III.11 §4 の入力を、この講の略記で書く。$c_i\ (1\le i\le7),C_{\rm abs},e_L,C_H,e_K$ は非負定数とする。$z=x^\varepsilon$、$D=|T|$ と置く。

**H0（尺度）**：$m,n$ は正整数、$D>0$、$\log x\le z$。さらに

$$
\begin{gathered}
m\le x^{1/2+\varepsilon/2},\quad xm\le k,\quad 3\le k\le a,\quad k\le x^{e_K},\\
0\le a_t\le2a,\quad 0\le L_a\le2z,\quad 0\le kb'\le a,\quad 0\le X''\le a,\\
B_0=2nmbz,\quad N_c=|T_2|kbz^2/n^2,\\
1\le|W_u|\le2^{k-3},\quad |T_2|\ge n/z,\quad D\ge n/(2z^{1/8}).
\end{gathered}
$$

重みと根判別式は正である。**H1（高さ）** と **H2（局所補正）** は各 $w$ について

$$
\begin{aligned}
\mu_C+h_w-F_0&\le S-A\ell_w+c_1DaL_a+c_1m(B_0+N_c)z^{C_{\rm abs}},\\
|E_{w,j}-A\ell_g|&\le c_2B_0.
\end{aligned}
$$

H2 を $j$ で足すと $|E_w-mA\ell_g|\le c_2mB_0$。**H3（高さの変動）** と **H4（レベルと個数）** は全ての $w,w'$ に対し

$$
\begin{aligned}
|(h_w+A\ell_w)-(h_{w'}+A\ell_{w'})|&\le c_3(DaL_a+mB_0),\\
C-c_4L_a(1+m^2/k)&\le\ell_w\le c_4mz,\\
|\ell_w-\ell_{w'}|&\le c_4\log k .
\end{aligned}
$$

**H5（初段格子）** と **H6（貼り合わせた格子）** は

$$
\begin{aligned}
p_w&\ge-c_5DaL_a(1+m/k),\quad q_w\le c_5DaL_a,\\
\beta_w(\Lambda_w^{\rm gl})&\subset R^\vee,\\
\mu_w&\ge p_w+G_*+F_0-E_w-L_w,\\
v_w&\le q_w+G_*+F_0-E_w+c_6mB_0,\\
L_w&=c_6I_u+c_6Dm(a/k+b')\ell_w+c_6X''+1.
\end{aligned}
$$

**H7（利得との比較）** は $P_u-G_*\le L_P$、$I_u\le L_P$、$L_P=c_7Dmbz^{e_L}$。**H8（平均傾き）** は、ある $\eta_u,e_u\ge0$（平行移動ごとの誤差パラメータ）で $(\eta_u+4\sqrt{e_u})x^{C_H}\le6$ が成立し、任意の $R>0$ で $s-\mu_-\le R$ なら

$$
s\le\mu_C+\log|W_u|+
\frac{4U\log(1+R/U)+(\eta_u+4\sqrt{e_u})R}{1-\delta_p}.
$$

この不等式の $R>0$ は傾きの範囲を覆う実数で、前節の格子 $R$ とは別の記号である。$\delta_p$ は欠損率で H10 にその範囲を課す。$U=0$ の項は、固定した $R>0$ について $U\log(1+R/U)\to0$（$U\downarrow0$）なので連続延長で0とする。**H9（傾きの範囲）** は $s-\mu_-\le x^{C_H}b$、**H10（欠損率）** は $0\le\delta_p\le1/2$、**H11（正の階数）** は $d_w\ge1$ である。

H6 の包含は H8 を作る段階で必要になるが、H8 を入力として受け取った後の実数計算では使わない。この区別により、証明を読んでいる途中で不要な循環を作らずに済む。

## 4. Theorem M の再構成

まず誤差の大きさを統一する。次の定理は上の入力についての実数計算であり、格子の構成そのものは仮定である。

<a id="thm-rhp32-single-translate"></a>

<!-- formal-statement-start -->
> **定理（一平行移動の主不等式還元）**
>
> 第2・3節のデータが一つの $u$ で H0〜H11 を満たし、$c_i\le K$ とする。$z=x^\varepsilon$ が

$$
z\ge79(1+K)^2(1+C_H)(1+e_K)
$$

> を満たすなら、誤差単位

$$
\mathcal E=Da(1+m^2/k)+m(B_0+N_c)
$$

> に対して

$$
P_u-M_u\le z^{C_{\rm abs}+e_L+3}\mathcal E.
$$
<!-- formal-statement-end -->

### 証明の見取り図

H1 と H6 を組み合わせて $s$ を下から評価する。H8 は同じ $s$ を上から評価するので、$\mu_C$ が消える。H3 は上側評価に必要な $U$ を制御する。最後に H7 を適用する。

<!-- proof-start -->
### 証明

H1 を $-h_w$ について解き、H6 の下側に代入する。

$$
\mu_w-h_w\ge p_w+G_*+\mu_C-E_w-L_w-S+A\ell_w
-c_1DaL_a-c_1m(B_0+N_c)z^{C_{\rm abs}}.
$$

$F_0$ は消えている。H2、H4、H5 を適用する。$A\ge0$ なので $\ell_w$ の下界をそのまま使える。ここで

$$
\begin{aligned}
K_0={}&c_4AL_a(1+m^2/k)+c_1DaL_a\\
&+c_1m(B_0+N_c)z^{C_{\rm abs}}+c_2mB_0\\
&+c_5DaL_a(1+m/k)
\end{aligned}
$$

と置く。第2節で展開した主項 $M_u=S-AC+mA\ell_g$ を代入すると

$$
\mu_w-h_w\ge G_*+\mu_C-M_u-K_0-L_w .
$$

H0 と H11 により平均の分母は正である。$\bar L=\langle L_w\rangle_d$ とすれば $s\ge G_*+\mu_C-M_u-K_0-\bar L$。

次に H6 の上側を $w$、下側を $w'$ に適用して引く。

$$
(v_w-h_w)-(\mu_{w'}-h_{w'})
\le q_w-p_{w'}+c_6mB_0+L_{w'}+E_{w'}-E_w+h_{w'}-h_w .
$$

H5 から $q_w-p_{w'}\le c_5DaL_a(2+m/k)$。H2 で局所項の差は $2c_2mB_0$ 以下。H3 の差から $A(\ell_{w'}-\ell_w)$ を引き、H4 を使えば

$$
h_{w'}-h_w\le c_3(DaL_a+mB_0)+c_4A\log k.
$$

$w'$ について平均を取り $w$ について最大を取る。次の量を置く。

$$
\begin{aligned}
V&=2c_2mB_0+c_3(DaL_a+mB_0)+c_4A\log k,\\
L_*&=c_6L_P+c_6c_4Dm^2(a/k+b')z+c_6X''+1,\\
U_*&=c_5DaL_a(2+m/k)+V+c_6mB_0+L_*.
\end{aligned}
$$

H4 の上側と H7 より $L_w\le L_*$。従って $\bar L\le L_*$、$U\le U_*$。

H9 により $R=x^{C_H}b$ を H8 に代入できる。

$X=x^{C_H}\ge1$ とする。[傾きの広がりの対数評価](../RHP31/index.md#lem-rhp31-spread) に、同補題の変数 $(u,U,H_0)$ として本講の $(U,U_*,R)$ を入れる。$0\le U\le U_*$、$R=Xb>0$ が成立している。

実際、$U>0$ のとき $\log y\le y-1$ を $y=(1+R/U)/(1+X)$ に適用すると

$$
U\log(1+R/U)\le U\log(1+X)+Xb/(1+X).
$$

$X/(1+X)\le\log(1+X)$ より右辺は $(U_*+b)\log(1+X)$ 以下である。$U=0$ でも成立する。H10 の逆数上界2と H8 の条件 $(\eta_u+4\sqrt{e_u})R\le6b$ から

$$
s\le\mu_C+\log|W_u|+8(U_*+b)\log(1+X)+12b.
$$

下界と合わせて $\mu_C$ を消去し、H7 の $P_u\le G_*+L_P$ を使えば

$$
P_u-M_u\le K_0+\log|W_u|+L_P+L_*+
8(U_*+b)\log(1+X)+12b.
$$

誤差を評価する。$\mathcal E\ge Da\ge a\ge b\ge1$、$mB_0,mN_c\le\mathcal E$。H0 より $m\le x$、$m/k\le1$、$A\le2Da$、$Dm^2(a/k+b')\le2\mathcal E$、$\log |W_u|\le k\le a$。また $\log k\le(1+e_K)z$、$\log(1+X)\le(1+C_H)z$ である。$z_D=z^{C_{\rm abs}},z_L=z^{e_L}$、$\kappa_1=(1+K)^2,\kappa_2=1+C_H,\kappa_3=1+e_K$ と置く。

$$
\begin{aligned}
K_0/\mathcal E&\le10Kzz_D+K,\\
L_P/\mathcal E&\le Kz_L,\\
L_*/\mathcal E&\le K^2z_L+2K^2z+K+1,\\
(U_*-L_*)/\mathcal E&\le8Kz+4K+2K\kappa_3z.
\end{aligned}
$$

例えば第一式の五項は順に $4Kz,2Kz,Kz_D,K,4Kz$ 以下であり、$z_D\ge1$ から表示の上界を得る。第四式は $6Kz+2K+K(2z+1)+2K\kappa_3z+K$ をまとめたもの。従って

$$
\begin{aligned}
(K_0+\log|W_u|+L_P+L_*)/\mathcal E&\le(14K+3K^2+2)zz_Dz_L\\
&\le7\kappa_1zz_Dz_L,\\
(U_*+b)/\mathcal E&\le(15K+3K^2+2)\kappa_3zz_L\\
&\le\tfrac{15}{2}\kappa_1\kappa_3zz_L .
\end{aligned}
$$

後者の最後の差は $(9/2)K^2+11/2\ge0$。前者の最後の差は $4K^2+5\ge0$。以上を代入すると

$$
\frac{P_u-M_u}{\mathcal E}
\le79\kappa_1\kappa_2\kappa_3z^2z_Dz_L
\le z^3z_Dz_L.
$$

係数79は $7+8(15/2)+12$ であり、各省略因子は1以上。これが結論である。
<!-- proof-end -->

## 5. 規格化と二つの平均

一平行移動の定理を全 $u$ で使う。内側の平均は階数で重み付けした平均、外側は位数 $n$ の群上の一様平均である。これらは同じ操作ではない。

<a id="prop-rhp32-normalized-mean"></a>

<!-- formal-statement-start -->
> **命題（主不等式還元の規格化平均）**
>
> 全 $u\in H$ で [一平行移動の主不等式還元](#thm-rhp32-single-translate) の仮定が成立し、$x,b,m,k,T,T_2$ と定数が共通とする。$\delta=|T_2|/n$、$B=Dmb\delta/2$ と置く。このとき

$$
\frac{1}{nB}\sum_{u\in H}(P_u-M_u)
\le x^{(C_{\rm abs}+e_L+6)\varepsilon}
(x/m+xm/k+m+k/n^2).
$$
<!-- formal-statement-end -->

### 証明の見取り図

正の $B$ で割ると四種類の費用が見える。密度の逆数を評価し、共通上界を平均する。

<!-- proof-start -->
### 証明

H0 から $\delta>0$ で $B>0$。$N_c=\delta kbz^2/n$ を代入する。

$$
\frac{\mathcal E}{B}=
\frac{2}{\delta}(x/m+xm/k)+
\frac{4n}{D\delta}mz+\frac{2n}{D}z^2 k/n^2.
$$

第一項は $Da(1+m^2/k)$、第二項は $mB_0$、第三項は $mN_c$ から生じる。$1/\delta\le z$、$n/D\le2z^{1/8}$ なので三つの係数はそれぞれ $2z,8z^{17/8},4z^{17/8}$ 以下である。従って

$$
\mathcal E/B\le8z^{17/8}(x/m+xm/k+m+k/n^2).
$$

[一平行移動の主不等式還元](#thm-rhp32-single-translate) と合わせると指数は $C_{\rm abs}+e_L+3+17/8$ になる。$z\ge79$ なので $8\le z^{7/8}$（例えば $79>16$ かつ $16^{7/8}>8$）。これを吸収して指数 $C_{\rm abs}+e_L+6$ を得る。右辺は全 $u$ に共通だから $n$ 個足して $n$ で割ればよい。
<!-- proof-end -->

これは原典の Corollary M9 に対応する。例えば $x/m$ と $m$ は逆方向に変化するので $m$ を平方根付近に選ぶ意味がある。$xm/k$ は $k\ge xm$ で1以下になるが、$k/n^2$ を抑えるには別の上限が必要である。

## 6. H12：必要な尺度の全てで供給する

窓を $[Z,Z^{3/2}]$ とする。一つの $x$ における上界では零点を排除できない。原典 H12 の量化順は次の通りである。

$$
\exists C_{\rm abs},e_L,\varepsilon_1\
\forall\varepsilon\in(0,\varepsilon_1)\
\exists K,C_H,e_K,J\
\forall y\ \exists Z\ge y\
\forall x\in[Z,Z^{3/2}]\ \exists\mathcal D_x .
$$

ここで $C_{\rm abs},e_L,K,C_H,e_K\ge0$、$0<\varepsilon_1\le1/52$、$J\ge1$。窓は $Z\ge1$ としてよい（任意の下限を $\max(y,1)$ に置き換える）。$\mathcal D_x$ とはその尺度の構成一式であり、次の条件を同時に満たす。

- $x^{1/J}\le Y\le x$。

補助素数 $q,d$ は原典 Theorem III.1.1 の $M=1$ における (a),(b),(c),(e) をこの $Y$ で満たす（[短いスケールの補助素数評価 B](../RHP4/index.md#thm-rhp4-estimate-b) の素数条件）。特に異なる奇素数で $q\equiv3\pmod8$、$d\equiv7\pmod{16}$、$q\mid d+1$ である。

さらに $Y\le y'\le x$ で三文字 $\chi_q,\chi_d,\chi_q\chi_d$ の中心化和は絶対値 $y'^{1/2+\varepsilon/2}$ 以下、対数微分の絶対値は $4\log y'$ 以下。
- $n=2^e,\ e\ge2$、$x^{2+8\varepsilon}\le n\le2x^{2+8\varepsilon}$。この $n,q,d$ の体 $E$ と群 $H=(\mathbb Z/4n\mathbb Z)^\times/\{1,-1\}$、および全 $u$ について同じ $b,m,k,T,T_2,a_t$ を持つ構成を選ぶ。群と表は [二次文字付き重み表](../RHP4/index.md#def-rhp4-weight-table) の設定である。
- H0〜H11 が全 $u$ で同じ定数の上界 $K$ のもとで成り立つ。
- $b=\exp(x^\varepsilon)$、$a_t>0$、$|a_t/b-x|\le1$、$m\ge x^{1/2-\varepsilon}$、$k\le n^2x^{1/2-\varepsilon}$。
- 選択セル $(1,s)$、$s\in uT_2$ の重みは $b\le w\le b(1+1/(nx^2))$。その他のセルでは $a_t/w\ge\exp(x^{\varepsilon/3})/3$。

素数選択条件のうち大尺度評価に使う内容は、$q\equiv3,d\equiv7\pmod8$、$\log q\le Y^{\varepsilon/5}$、$\log d\le Y^{\varepsilon/5}(\log Y)^2$、$q,d$ を含む所定の実文字の $1-1/400$ より右の実零点排除である。詳細は原典 §III.1 に戻る。

データが $x$ に依存してよい一方、閾値の計算に使う定数は窓内の $x$ に依存してはならない。例えば $F(x)=1$ でも各 $x$ に対し $C_x=x$ を選べば $F(x)\le C_x/x$ となる。これは一定の $C$ で $F(x)\le C/x$ が成立することを意味しない。

<a id="thm-rhp32-window-rh"></a>

<!-- formal-statement-start -->
> **定理（H12からζの臨界線への帰着）**
>
> 第6節の H12 が成立し、[補助評価 C](../RHP4/index.md#thm-rhp4-estimate-c) と [区間版の片側零点不存在判定](../RHP4/index.md#thm-rhp4-interval-landau) に用いる解析的定理を認める。このとき Riemann ζ関数の非自明零点は全て実部 $1/2$ を持つ。
<!-- formal-statement-end -->

### 証明の見取り図

H12 で共通閾値を先に固定し、第5節の主不等式を各点で使う。補助評価 C は H12 の素数と導手の条件から従う。選択セルの平均と非選択セルの減衰を組み合わせて、窓全体に一つの指数を得る。

<!-- proof-start -->
### 証明

$\varepsilon$ を固定する。十分大きな $x$ では第4節の閾値は $K,C_H,e_K$ だけで確定する。[主不等式還元の規格化平均](#prop-rhp32-normalized-mean) の右辺の四項は H0、H12 により

$$
x/m\le x^{1/2+\varepsilon},\quad xm/k\le1,\quad
m\le x^{1/2+\varepsilon/2},\quad k/n^2\le x^{1/2-\varepsilon}.
$$

従って平均を $B$ で割った値は $4x^{1/2+(C_{\rm abs}+e_L+7)\varepsilon}$ 以下。三文字の短尺度評価は H12 を $y'=x$ に適用すればよい。

大尺度評価について $N_0=4n=2^{e+2}$ とする。これは8の倍数、奇数部分1、$q,d$ と互いに素である。$Y\le x$ と $n\le2x^{2+8\varepsilon}$ から

$$
\log(N_0qd)\le\log8+(2+8\varepsilon)\log x+
x^{\varepsilon/5}(1+(\log x)^2)
\le2x^{\varepsilon/5}(\log x)^2
$$

が十分大な $x$ で成立する。

実原始文字で導手が $N_0qd$ を割り、$q$ または $d$ を含むものは、2部分の導手が1,4,8の文字と $\chi_q,\chi_d$ の積である。

Theorem III.1.1 の (e) に相当する素数条件がその実零点を排除する。

従って [大きなスケールの一様余項評価 C](../RHP4/index.md#thm-rhp4-estimate-c) を奇数部分上界1、$\kappa=1$ で適用できる。

[主不等式から片側余項評価への還元](../RHP4/index.md#thm-rhp4-main-to-remainder) の証明前半だけを再利用する。定理全体の仮定には $k$ の特定の漸近形があるが、以下の計算には不要である。

セル $i$ の余項を $R_i(y)$ と書く。RHP4 の文字展開によると各表で $P_{u,t,j}-M_{u,t,j}=\sum_i w_iR_i(a_t/w_i)$ であり、$R_i$ は [原始文字の中心化平滑和](../RHP4/index.md#def-rhp4-centered-sum) $G_\chi$ の線形結合（係数絶対値の和は2以下）である。ここで $w_i=w_{u,j}(v,s)$。

まず選択セルの重みを一律 $b$ にすると、固定した列 $s$ に対し $s=u\tau$ を満たす $u$ は各 $\tau\in T_2$ に対して $s\tau^{-1}$ の一つである。よって列の出現割合は $\delta=|T_2|/n$。行1の指示関数 $(1+\chi_q)/2$ と係数 $1-\chi_d$ を使うと、選択セルの添字集合を $I_u$ と書けば、主項を除いた後も

$$
\frac1n\sum_{u\in H}\sum_{i\in I_u}bR_i(a_t/b)
=\frac{\delta b}{2}R_{q,d}(a_t/b).
$$

次に実際の重みに戻す。重み差 $\Delta=w_i-b$ は $0\le\Delta\le b/(nx^2)$ であり、正の部分関数の Lipschitz 上界1と RHP4 の Chebyshev 評価から一セルの余項差は $O(x\Delta)$。一表の選択セルは $n\delta$ 個だから全 $Dm$ 表の平均誤差を $B=Dmb\delta/2$ で割ると

$$
O\left(\frac{Dm\cdot n\delta\cdot b/(nx)}{Dmb\delta/2}\right)=O(1/x).
$$

非選択セルは補助評価 C を $y=a_t/w_i$ で使い、$|w_iR_i(y)|\le2a_t\exp(-x^{\varepsilon/8})$。一表に高々 $2n$ 個、$a_t\le b(x+1)$ なので規格化後の誤差は

$$
O\left(n(x+1)\delta^{-1}\exp(-x^{\varepsilon/8})\right)=o(1).
$$

最後の極限は $n\le2x^{2+8\varepsilon}$、$\delta^{-1}\le x^\varepsilon$ による。固定した $\varepsilon>0$ では指数減衰が任意の固定冪に勝る。

評価点については $|a_t/b-x|\le1$。RHP4 の同じ証明の区分線形和の傾きの上界 $O(1+\log x)$ と、中心化項の導関数の上界（$|c_\chi|\le4\log x$）から $R_{q,d}(a_t/b)=R_{q,d}(x)+O(1+\log x)$ となる。従って $t,j$ で和を取れば

$$
\frac{1}{nB}\sum_u(P_u-M_u)
=R_{q,d}(x)+O_\varepsilon(1+\log x).
$$

$O_\varepsilon$ は固定した $\varepsilon$ に依存してよいが、選んだ $x,q,d,u$ に依存しない上界定数を表す。

よって

$$
R_{q,d}(x)\le4x^{1/2+(C_{\rm abs}+e_L+7)\varepsilon}+C_\varepsilon(1+\log x).
$$

[二つの二次文字による素数冪余項](../RHP4/index.md#def-rhp4-two-twist-remainder) の恒等式から

$$
G(x)=R_{q,d}(x)-G_{\chi_q}(x)+G_{\chi_d}(x)+G_{\chi_q\chi_d}(x).
$$

三文字の絶対値を足すと高々 $3x^{1/2+\varepsilon/2}$。$x^\varepsilon$ は対数より速く増えるため、十分大きな $x$ で

$$
G(x)\le x^{1/2+(C_{\rm abs}+e_L+8)\varepsilon}.
$$

全ての閾値は固定した $\varepsilon$ と定数だけから選べる。任意の下限 $y$ をその閾値以上に引き上げて H12 を適用すれば、得られた窓の全点で同じ不等式が成立する。

任意の $1/2<\theta<1$ に対して $\varepsilon<\varepsilon_1$ かつ $(C_{\rm abs}+e_L+8)\varepsilon\le\theta-1/2$ と選ぶ。

[区間版の片側零点不存在判定](../RHP4/index.md#thm-rhp4-interval-landau) により実部 $\theta$ より右には零点がない。

もし実部 $1/2$ より右に非自明零点があれば、その実部より小さく $1/2$ より大きい $\theta$ を選べて矛盾する。

[ゼータ関数の零点の対称性](../../ANT/ANT7/index.md#thm-ant7-zero-symmetry) で左側も排除する。
<!-- proof-end -->

## 7. 対応関係を読む

前講の [七条件の会計不等式](../RHP31/index.md#thm-rhp31-accounting) と比較すると、次の表のように**役割**を対応させられる。これは同一の格子・ノルム・定数であることを主張する表ではない。

| Rubinstein v2 | 七条件での役割 | Adriazola §18.7 の必要事項 | v2での状態 |
| --- | --- | --- | --- |
| H0 | 尺度・非空性・密度 | 体・節点の選択、行の個数 | O23等を入力とする |
| H1 | A4、写像の上界 | Weber値、周期、分岐写像、分母 | 指名された入力から |
| H2 | A2/A5 の局所補正 | 補助素点・局所指数 | 仮定 |
| H3 | A3 の誤差制御 | 高さの比較 | 仮定 |
| H4 | A6、レベル下界 | 重複度、質量公式、個数 | 一部導出、一部仮定 |
| H5 | A7、初段格子 | 共体積・整数構造 | 仮定 |
| H6 | A2 の格子比較 | 奇数位置・核・Hecke share・レベル比較 | 指名された入力から |
| H7 | A1、利得と損失 | 鎖の整除性・局所余長 | 引用 |
| H8 | A3、平均傾き | seesaw、非零周期、行の評価と階数 | 指名された入力から |
| H9 | A3 の誤差幅 | 局所補正・捻りの分母 | 仮定 |
| H10 | A3 の欠損率 | pre-trace と重複度 | 指名された入力から |
| H11 | 平均の定義域 | 非零階数の確保 | 指名された入力から |
| H12 | 全体の存在・解析還元 | 補助素数、選択順、捻り、統合 | 仮定 |

例えば H8 の導出に現れる三つの写像（§III.6 の pairing、§III.7 の $\Phi$、§III.8 の代数的 pairing）が同一の $\beta_w$ であることは v2 の記述上も追加の照合事項である。

三つの別々の写像に対して整除性・小さい高さ・大きい階数が成立しても、それらを一つの写像の三性質として使うことはできない。

整数格子上の例として、標準基底 $e_1,e_2$ の像を列に並べた行列が $\operatorname{diag}(2,0)$ と単位行列 $I_2$ になる二写像を考える。前者は $(x,y)\mapsto(2x,0)$ なので像が $2\mathbb Z e_1$、階数1で像は $2\mathbb Z^2$ に含まれる。後者は $(x,y)\mapsto(x,y)$ なので像が $\mathbb Z^2$、階数2だが $e_1$ の像は $2\mathbb Z^2$ に入らない。全成分が偶数という行列条件は、基底の像がいずれも $2\mathbb Z^2$ に入ることと同値であり、整数係数の線形結合で任意の入力についても判定できる。

この二例だけから階数2かつ全成分偶数という性質を同じ写像について結論できない。

Adriazola の捻りに関する OneChar、Count、階数4の保型性の伝播と剛性、Wach lifting、整数theta比較は H1/H9 の分母評価と H2/H6 の局所補正に関連するが、一対一対応は未確定である。外部定理の測度や局所規格化も各写像の同定を確かめてから使う必要がある。特に H6(i) は第4節の代数計算に不要でも、H8 の証明の入力である。これを取り除いて全体の存在まで証明したことにはならない。

### 可読Lean版の別経路

[OneSidedBound.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean) の `Data.primeRemainder_le` は、固定した法 $q_0$ と素数 $d$ の規格化済み余項 $R_q(x)$（重み $1/r-1/x$ で中心化したもの）を使う。

ここでは $R_q$ は [RHP2 の余項](../RHP2/index.md#def-rhp2-remainder) の固定法 $q_0$ での規格化を指す。Rubinstein の $R_{q,d}(x)$ とは規格化も文字条件も違う。以下 $m,a,b$ も可読Lean版のデータを指し、H12 の記号とは切り替える。

前講の [共体積比較による主不等式](../RHP31/index.md#thm-rhp31-star) を使い、総余項を $D_{\rm tot}$（同定理の $r_0$）と書く。

$l=\log b>0$、$A_0,B_0'$ は二つの素点集合の個数、$\varphi$ は Euler のトーシェント関数、$f=\varphi(q_0)A_0$、$A_0/B_0'\le l$ とする。$x_1$ は補助尺度で、$R_1$ は法1での余項である。

両個数は正。

主不等式と余項の分解は

$$
mD_{\rm tot}\le fa l^5,\quad
R_{q_0}(x)=D_{\rm tot}/(aB_0')+R_{q_0}(x_1)-(A_0/B_0')R_1(x_1).
$$

$m,a,B_0'>0$ で割り、右辺の補助余項を絶対値で上から抑えると

$$
R_{q_0}(x)\le\varphi(q_0)l^6/m+|R_{q_0}(x_1)|+l|R_1(x_1)|.
$$

`eventually_exists_data_scales` は固定した許容パラメータと $0<\varepsilon<1/100$ に対し、十分大きな整数 $x$ ごとに $l\le2x^\varepsilon$、$m\ge\sqrt x$、$\log x_1\ge x^{\varepsilon/12}$ のデータを供給する。

固定法の素数定理による任意冪対数減衰を用いる。暗黙の定数も吸収するため、整数指数 $N>24/\varepsilon$ を選べば

$$
(\log x_1)^{-N}\le x^{-N\varepsilon/12}=o(x^{-2}).
$$

固定法での定数を掛けても $o(x^{-2})$ なので、十分大きな $x$ で二つの補助余項はそれぞれ $x^{-2}$ 以下となる。これを使うと

$$
R_{q_0}(x)\le64\varphi(q_0)x^{-1/2+6\varepsilon}
+x^{-2}+2x^{-2+\varepsilon}
\le(64\varphi(q_0)+3)x^{-1/2+6\varepsilon}.
$$

この式は `eventually_primeRemainder_natCast_le` の尺度である。ここでは整数全体の十分大きな部分でデータを供給する。Rubinstein の H12 は変動する素数を伴う実数窓についての供給条件であり、両者が文字通り同一の命題ということではない。どちらも、個々の不等式に存在と一様性を加えて解析的判定へ渡すという構造を持つ。

## 8. 演習と詳細解答

<a id="ex-rhp32-a1"></a>

### A1. 主項の相殺
- Level: A

$m=2,A=3,\ell_g=5,S=40,C=14$ とする。$S-AC+mA\ell_g$ を求め、$\ell_g$ が1増え $C$ が2増えるとき値が変化するか確認せよ。

<!-- solution-start -->
$40-3\cdot14+2\cdot3\cdot5=28$。増分は $-3\cdot2+2\cdot3\cdot1=0$ なので値は28のままである。H2 と H4 で同じ補助素数の対数を使うことが、この相殺の根拠である。
<!-- solution-end -->

<a id="ex-rhp32-a2"></a>

### A2. 二種類の平均
- Level: A

二つの word の階数が1,3、$\mu_w-h_w$ が2,6である。階数平均と一様平均を比較せよ。$v_w-h_w$ の最大値が7のとき広がりも求めよ。

<!-- solution-start -->
階数平均は $(1\cdot2+3\cdot6)/(1+3)=5$。一様平均は $(2+6)/2=4$。広がりは $7-5=2$。階数平均を用いる H8 に一様平均4を代入する根拠はない。
<!-- solution-end -->

<a id="ex-rhp32-a3"></a>

### A3. 局所項の総和
- Level: A

$m=3,A\ell_g=10,c_2B_0=2$ とする。局所補正の値が $9,12,8$ であるとき H2 と総和の上界を確認せよ。

<!-- solution-start -->
差の絶対値は順に $1,2,2$ であり全て2以下。総和は29で基準値30との差は $|29-30|=1\le3\cdot2=6$。総和条件だけなら例えば $0,10,20$ も満たすので、各項の条件の逆は成立しない。
<!-- solution-end -->

<a id="ex-rhp32-a4"></a>

### A4. 欠損率の役割
- Level: A

$\delta_p=1/2$、$U\log(1+R/U)=3$、$(\eta_u+4\sqrt{e_u})R=6$ なら H8 の分数項はいくらか。$\delta_p=3/4$ ではどうか。

<!-- solution-start -->
分子は $4\cdot3+6=18$。前者は $18/(1-1/2)=36$。後者は $18/(1-3/4)=72$。H10 がなければ第4節で用いた逆数上界2は成立しない。
<!-- solution-end -->

<a id="ex-rhp32-b1"></a>

### B1. 誤差の四項
- Level: B

$x=16,b=2,m=4,k=64,n=16,D=8,|T_2|=4,z=2$ とする。密度、$B,B_0,N_c,\mathcal E$ を計算し、第5節の分解式を数値で確認せよ。この値は分解式だけを調べる模型である。

<!-- solution-start -->
$\delta=4/16=1/4$、$a=32$、$B=8\cdot4\cdot2/(2\cdot4)=8$。$B_0=2\cdot16\cdot4\cdot2\cdot2=512$、$N_c=4\cdot64\cdot2\cdot4/256=8$。従って $\mathcal E=8\cdot32(1+16/64)+4(512+8)=320+2080=2400$、比は300。

[主不等式還元の規格化平均](#prop-rhp32-normalized-mean) の分解式の各項は $8(4+1)=40$、$4\cdot16/(8/4)\cdot4\cdot2=256$、$2\cdot16/8\cdot4\cdot64/256=4$。合計300で一致する。H0 全体の実在例とは主張していない。
<!-- solution-end -->

<a id="ex-rhp32-b2"></a>

### B2. 定数の一様吸収
- Level: B

$K=1,C_H=2,e_K=3$ のとき [一平行移動の主不等式還元](#thm-rhp32-single-translate) の $z$ の閾値を求めよ。$\varepsilon=1/10$ とした模型では $x$ のどの条件で満たすか。

<!-- solution-start -->
$79(1+1)^2(1+2)(1+3)=79\cdot4\cdot3\cdot4=3792$。$z=x^{1/10}$ だから単調性より $x\ge3792^{10}$。$K,C_H,e_K$ を各 $x$ で選び直すとこの一つの閾値が使えるとは限らない。なおこの $\varepsilon$ は第4節の模型用で H12 の範囲ではない。
<!-- solution-end -->

<a id="ex-rhp32-b3"></a>

### B3. 量化の反例
- Level: B

$W(x,d)$ を「$d=x$」とし、$x,d$ は正整数とする。$\forall x\,\exists d\, W(x,d)$ は成り立つが $\exists d\,\forall x\,W(x,d)$ は成り立たないことを示せ。さらに、素数の存在と適切な格子の存在が別々に示されたときの問題を述べよ。

<!-- solution-start -->
各 $x$ で $d=x$ と選べるので前者は真。

後者を仮定すれば $x=d+1$ で $d=d+1$ となり矛盾。

二つの存在命題 $\exists d\,P(d)$ と $\exists d\,Q(d)$ も $\exists d(P(d)\land Q(d))$ を含意しない。

例えば $P(d)$ を $d=3$、$Q(d)$ を $d=7$ とすればそれぞれ真だが共通の $d$ はない。

H12 では同じ素数で全ての構成条件を要求する。
<!-- solution-end -->

<a id="ex-rhp32-b4"></a>

### B4. 可読版の誤差
- Level: B

$\varepsilon=1/200$ とすると、固定法の対数減衰の指数 $N$ をいくらに取れば $x^{-2}$ 以下になるか。$m\ge\sqrt x,\ l\le2x^\varepsilon$ から第一誤差の指数も求めよ。

<!-- solution-start -->
対数冪そのものについては $N\varepsilon/12\ge2$ より $N\ge24/\varepsilon=4800$。素数定理の暗黙定数も吸収するには $N=4801$ と取る。$l^6/m\le 2^6 x^{6/200-1/2}=64x^{-47/100}$。補助誤差は $x^{-2}$ と $2x^{-399/200}$ 以下で、両指数は $-47/100$ より小さい。従って補助余項の評価が成立する十分大きな $x\ge1$ では、本文の係数 $64\varphi(q_0)+3$ の上界となる。
<!-- solution-end -->

<a id="ex-rhp32-c1"></a>

### C1. 一点から臨界線への帰着
- Level: C

$C_{\rm abs}=3,e_L=1,\varepsilon_1=1/52$ とする。

実部 $0.53$ の非自明零点を排除するため、H12 の $\varepsilon$ と $\theta$ を具体的に選び、第5節の四項から始めて窓判定まで導け。

また、H12 が各窓の一つの点でしか成立しない場合にどの段階が壊れるか述べよ。

<!-- solution-start -->
$\theta=0.52,\ \varepsilon=1/1000$ とする。

$\varepsilon<1/52$ で、$(3+1+8)\varepsilon=0.012<0.02$。

H0 と H12 から四項は $x^{1/2+\varepsilon},1,x^{1/2+\varepsilon/2},x^{1/2-\varepsilon}$ 以下なので、和は $4x^{1/2+\varepsilon}$ 以下。

[主不等式還元の規格化平均](#prop-rhp32-normalized-mean) から平均の上界は $4x^{1/2+11\varepsilon}$。

三文字と重みの誤差は第6節の計算により $C_\varepsilon(1+\log x)+3x^{1/2+\varepsilon/2}$ 以下である。

十分大きな $x$ では $x^\varepsilon$ に係数と対数を吸収できるので

$$
G(x)\le x^{1/2+12\varepsilon}=x^{0.512}\le x^{0.52}.
$$

閾値は共通定数だけから決まるので、H12 により任意に大きい窓全体で成立する。[区間版の片側零点不存在判定](../RHP4/index.md#thm-rhp4-interval-landau) により実部 $0.52$ より右は非零、従って実部 $0.53$ の零点は存在しない。窓に一点しかなければ区間内の積分を全体として制御できず、判定の仮定が成立しない。
<!-- solution-end -->

## 9. 次講

RHP33 では、引用された外部定理が実際の構成に適用できるか、定理の対象・仮定・結論・局所規格化を原典と照合する。