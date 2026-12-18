# AQG29 Gaussian状態と無限自由度

前講では[有限正準モードの交換子](../AQG28/index.md#prop-aqg28-finite-ccr)を求めました。しかし交換関係は平均値や揺らぎの大きさを指定しません。固定角面積の独立な正準対に基準状態を選び、その状態から有限個の励起を作って重ね合わせる方法を学びます。[Chandrasekaran, §4.2, 式(4.7)–(4.10)](https://arxiv.org/html/2611.34924v1#S4.SS2) の構成に対応します。以下では $\hbar>0$ とし、内積は第1引数について共役線形とします。

## 1. 一対の正準変数の平均と揺らぎ

位置の中心を $q_0$、運動量の中心を $p_0$、位置の標準偏差を $s>0$ と指定します。位置表示での確率密度を中心 $q_0$ の正規密度とし、運動量の中心を位相で調整します。

$L^2(\mathbb R,dx)$ の内積は

$$
\langle f,g\rangle=\int_{\mathbb R}\bar f(x)g(x)\,dx
$$

です。$Q=x$ は座標乗算を表し、$(Q\psi)(x)=x\psi(x)$ です。$P$ は位置変数 $x$ による微分作用素です。前講の[共通定義域の交換子](../AQG28/index.md#prop-aqg28-finite-ccr)と同じ積の微分を、ここでは滑らかで全ての導関数が急減少するSchwartz関数上で使います。Gaussian波動関数はこの領域に属します。

<a id="prop-aqg29-mode-moments"></a>

<!-- formal-statement-start -->
> **命題（一正準対のGaussian波動関数のモーメント）**
> 実数 $q_0,p_0$ と $s>0$ を取り、$L^2(\mathbb R,dx)$ において

$$
\Omega(x)=(2\pi s^2)^{-1/4}
\exp\left(-\frac{(x-q_0)^2}{4s^2}
+\frac{ip_0(x-q_0)}{\hbar}\right)
$$

> とする。$Q=x$、$P=-i\hbar\,d/dx$ を滑らかで急減少する関数上で作用させる。$\Omega$ は単位ベクトルであり、中心化作用素 $X=Q-q_0$、$Y=P-p_0$ について

$$
\langle X\rangle=\langle Y\rangle=0,\quad
\langle X^2\rangle=s^2,\quad
\langle Y^2\rangle=\frac{\hbar^2}{4s^2},
$$

$$
\langle XY\rangle=\frac{i\hbar}{2},
\qquad \langle YX\rangle=-\frac{i\hbar}{2}.
$$

> ここで $\langle B\rangle=\langle\Omega,B\Omega\rangle$ とする。
<!-- formal-statement-end -->

### 証明の見取り図

絶対値の二乗は正規密度です。微分で $Y\Omega$ を $X\Omega$ に置き換えれば、運動量の積分も位置の二次モーメントに帰着します。

<!-- proof-start -->
### 証明

$z=(x-q_0)/s$ と置くと $|\Omega|^2dx=e^{-z^2/2}dz/\sqrt{2\pi}$ です。Gaussian積分で全積分は1、奇関数の積分で $\langle X\rangle=0$、部分積分では $(e^{-z^2/2})'=-ze^{-z^2/2}$（ここでのプライムは $z$ 微分）なので、

$$
\int_{\mathbb R}z^2e^{-z^2/2}\,dz
=[-ze^{-z^2/2}]_{-\infty}^{\infty}
+\int_{\mathbb R}e^{-z^2/2}\,dz.
$$

境界項は零です。$x-q_0=sz$ を戻すと $\langle X^2\rangle=s^2$ です。以下の $\Omega'$ は位置変数 $x$ による $d\Omega/dx$ を表します。

$$
\Omega'=\left(-\frac{x-q_0}{2s^2}
+\frac{ip_0}{\hbar}\right)\Omega,\qquad
Y\Omega=\frac{i\hbar}{2s^2}X\Omega.
$$

従って $\langle Y\rangle=0$ であり、部分積分で境界項が消えるため $Y$ はこの共通定義域上で対称です。

$$
\langle Y^2\rangle=\|Y\Omega\|^2
=\frac{\hbar^2}{4s^4}s^2.
$$

$\langle XY\rangle=\langle X\Omega,Y\Omega\rangle=i\hbar/2$ です。順序を逆にした値は内積の共役対称性により $-i\hbar/2$ です。微分と座標乗算でGaussianに多項式を掛けた関数の空間が保たれるので、以上の積は定義できます。
<!-- proof-end -->

例えば $\hbar=1,s=2$ なら位置の分散は4、運動量の分散は $1/16$ です。標準偏差の積は $1/2$ となります。左右対称化した混合積の平均は零ですが、順序を付けた積の平均は零ではありません。

## 2. 共分散とWeyl演算子の期待値

前講のラベル $u=(a,b)$ に対し、$aQ+bP$ の平均と分散は

$$
m(u)=aq_0+bp_0,\qquad
V(u,u)=a^2s^2+\frac{b^2\hbar^2}{4s^2}
$$

です。実双線形形式 $V(u,v)$ は対称化した中心化積の期待値です。$v=(c,d)$ とすると、交代形式は $C(u,v)=ad-bc$ です。ラベルは実二次元ベクトルで、$C(u,u)=0$ です。

Weyl演算子は[AQFT6のWeyl関係](../../../解析系/AQFT/AQFT6/index.md#def-aqft6-weyl-ccr)を満たす有界ユニタリであり、本講では前講の位置表示を使います。[実共分散と不確定性条件](../../../解析系/AQFT/AQFT7/index.md#def-aqft7-covariance)の規約では Weyl ラベルを無次元化するため、$\mu=V/\hbar^2$、$\sigma=C/\hbar$ と対応させます。

<a id="prop-aqg29-weyl-expectation"></a>

<!-- formal-statement-start -->
> **命題（Gaussian波動関数のWeyl期待値）**
> 第1節の単位ベクトルと実数 $a,b$ に対し

$$
(W(a,b)\psi)(x)=e^{ia(x+b/2)/\hbar}\psi(x+b)
$$

> と置けば、

$$
\langle W(a,b)\rangle
=\exp\left(\frac{im(u)}{\hbar}
-\frac{V(u,u)}{2\hbar^2}\right).
$$

> ここで $m(u)=aq_0+bp_0$ かつ $V(u,u)=a^2s^2+b^2\hbar^2/(4s^2)$ とする。
<!-- formal-statement-end -->

### 証明の見取り図

二つのGaussianの積の中心を $x+b/2$ に移します。残る積分は正規密度のFourier変換です。

<!-- proof-start -->
### 証明

$y=x+b/2-q_0$ と置くと $(x-q_0)^2+(x+b-q_0)^2=2y^2+b^2/2$ です。位相は $a(y+q_0)+p_0b$ となるため、

$$
\langle W(a,b)\rangle
=e^{i(aq_0+bp_0)/\hbar-b^2/(8s^2)}
\int_{\mathbb R}\frac{e^{-y^2/(2s^2)}}{\sqrt{2\pi s^2}}
e^{iay/\hbar}\,dy.
$$

積分を $F(t)$（$t=a/\hbar$）とすると $F(0)=1$ です。正規密度を

$$
g_s(y)=\frac{e^{-y^2/(2s^2)}}{\sqrt{2\pi s^2}}
$$

とします。$F'(t)=dF/dt$ は Fourier 変数 $t$ の微分で、積分変数 $y$ は固定して被積分関数を微分します。微分の定義に現れる商の絶対値は $|y|g_s(y)$ 以下です。実際、実数 $h\ne0$ について

$$
\left|\frac{e^{i(t+h)y}-e^{ity}}{h}\right|
=\left|\frac{e^{ihy}-1}{h}\right|\le |y|
$$

です。この可積分な上界と点ごとの微分可能性から、[Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)により微分と積分を交換できます。一方 $dg_s/dy=-yg_s/s^2$ ですから、

$$
\begin{aligned}
F'(t)&=i\int_{\mathbb R}yg_s(y)e^{ity}\,dy\\
&=-is^2\int_{\mathbb R}g_s'(y)e^{ity}\,dy\\
&=-s^2tF(t).
\end{aligned}
$$

最後の等号は部分積分で境界項 $[g_s(y)e^{ity}]_{-\infty}^{\infty}=0$ を用いました。積の微分により

$$
\frac{d}{dt}\bigl(e^{s^2t^2/2}F(t)\bigr)
=e^{s^2t^2/2}(s^2tF(t)+F'(t))=0.
$$

$t=0$ での値が1なので $F(t)=e^{-s^2t^2/2}$ です。$t=a/\hbar$ を戻し、$b^2/(8s^2)$ を共分散の項にまとめれば主張を得ます。
<!-- proof-end -->

この式を単に任意の正の幅へ一般化してよいわけではありません。実共分散に必要な条件を確認します。$V(u,v)=s^2ac+\hbar^2bd/(4s^2)$ とし、$z(u)=sa+i\hbar b/(2s)$ と置くと

$$
\overline{z(u)}z(v)=V(u,v)+i\hbar C(u,v)/2.
$$

従って二点形式の任意の有限Gram行列は正半定値です。具体的には複素係数 $\lambda_j$ を掛けた二重和は $\left|\sum_j\lambda_j z(u_j)\right|^2$ です。[不確定性条件と二点形式の同値](../../../解析系/AQFT/AQFT7/index.md#prop-aqft7-uncertainty-equivalence)により

$$
V(u,u)V(v,v)\ge\frac{\hbar^2 C(u,v)^2}{4}
$$

も得られます。例えば位置・運動量のラベルを $e_Q=(1,0)$、$e_P=(0,1)$ とし、

$$
V(e_Q,e_Q)=V(e_P,e_P)=\hbar/4
$$

で混合項零と仮定します。分散の積は $\hbar^2/16$ しかなく、$C(e_Q,e_P)=1$ に対する下限を破ります。正の分散を二つ用意するだけでは状態を作れません。

## 3. 有限モードから無限個の正準対へ

各モードに独立の中心 $q_j^0,p_j^0$ と幅 $s_j>0$ を与えます。まず有限支持のラベル（非零成分が有限個の列）だけを考えます。有限集合 $J$ の波動関数は独立した変数 $x_j$ の積 $\Omega_J=\prod_{j\in J}\Omega_j(x_j)$ です。各因子のノルムが1なので、積分を順に行ってもノルムは1です。

[AQFT10の有限支持CCR代数](../../../解析系/AQFT/AQFT10/index.md#def-aqft10-finite-mode-algebra)を使い、有限集合の外に単位演算子を置いて代数を拡張します。このとき状態も整合しなければなりません。

<a id="prop-aqg29-consistent-product"></a>

<!-- formal-statement-start -->
> **命題（有限モードGaussian状態の整合と正値性）**
> 可算個の独立な正準対と各対の単位Gaussianベクトル $\Omega_j$ を取る。有限集合 $J$ のWeyl代数に積ベクトル状態 $\omega_J$ を与える。$J\subset K$ の埋め込みを $A\mapsto A\otimes1$ とすると、有限モード状態は整合し、有限支持Weyl代数のノルム閉包に正規化された正の線形汎関数を定める。
<!-- formal-statement-end -->

### 証明の見取り図

有限個の項は一つの十分大きな有限モード空間で同時に計算できます。そこで二乗ノルムとして正値性を確認し、作用素ノルムの評価で閉包へ移します。

<!-- proof-start -->
### 証明

$J\subset K$ なら $\Omega_K=\Omega_J\otimes\Omega_{K\setminus J}$ なので

$$
\omega_K(A\otimes1)
=\langle\Omega_J,A\Omega_J\rangle
\|\Omega_{K\setminus J}\|^2=\omega_J(A).
$$

Weyl代数の有限モード表現は第2節のユニタリで実現します。[AQFT7のWeyl表現のノルム評価](../../../解析系/AQFT/AQFT7/index.md#thm-aqft7-quasifree-state)によって、この表現の作用素ノルムは有限支持CCR代数のC*ノルム以下です。単位ベクトルでの[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)を使うと $|\omega_J(A)|\le\|A\|$ です。有限和 $B=\sum_r\lambda_r W(u_r)$ のラベルの支持の合併を $J$ とすれば

$$
\omega(B^*B)=
\left\|\sum_r\lambda_r W(u_r)\Omega_J\right\|^2\ge0.
$$

整合性から線形性も同じ有限集合で確かめられ、$\omega(1)=1$ です。ノルム評価で閉包へ一意に連続延長できます。$B_n\to B$ なら $B_n^*B_n\to B^*B$ となるので正値性も残ります。よって [C*-代数上の状態](../../../解析系/OA/OA5/index.md#def-oa5-state)になります。
<!-- proof-end -->

有限支持では中心と共分散は和です。

$$
m(u)=\sum_j(a_jq_j^0+b_jp_j^0),\qquad
V(u,u)=\sum_j\left(s_j^2a_j^2+
\frac{\hbar^2 b_j^2}{4s_j^2}\right).
$$

無限支持のラベルに対して同じ有限の平均・共分散を持つGaussian状態へ拡張するときは、これらの和の存在が追加条件です。特に[AQFT6の規則的表現](../../../解析系/AQFT/AQFT6/index.md#def-aqft6-regular-representation)では、各実ラベル方向のWeyl演算子が強連続なので状態の期待値も連続になります。例えば中心零で

$$
s_j=1/j,\qquad a_j=0,\qquad b_j=1/j
$$

とすると、$b\in\ell^2$ でも

$$
V(u,u)=\sum_j\hbar^2/4=\infty
$$

です。このラベルの実数倍 $tu$ を第 $N$ モードまで切断すると、[Weyl期待値](#prop-aqg29-weyl-expectation)の積は $e^{-Nt^2/8}$ です。極限を取ると

$$
\lim_{N\to\infty} e^{-Nt^2/8}
=\begin{cases}1&t=0,\\0&t\ne0.\end{cases}
$$

となるため、原点で連続な特性関数は得られません。

一般には $s_ja_j$ と $b_j/s_j$ が二乗総和可能で、中心の線形和も定義できるラベルを選びます。その空間では二点形式の正値性は有限和の極限から保たれ、[許容共分散からのGaussian Weyl状態](../../../解析系/AQFT/AQFT7/index.md#thm-aqft7-quasifree-state)（中心零の場合）を適用できます。中心の位相を掛ける場合も、線形性によりWeyl関係を保つ変換になります。

## 4. 基準状態に対する励起と完備化

[AQG28の共通定義域での正準交換関係](../AQG28/index.md#prop-aqg28-finite-ccr)の計算はGaussianに多項式を掛けた関数でも成立します。この空間は微分・乗算で保たれ、境界項が消えます。第1節の $X_j,Y_j$ で

$$
A_j=\frac{X_j}{2s_j}+\frac{is_j}{\hbar}Y_j,\qquad
A_j^\dagger=\frac{X_j}{2s_j}-\frac{is_j}{\hbar}Y_j
$$

と置きます。$\dagger$ はこの共通定義域上での形式的随伴を表し、閉作用素の最大定義域についての主張ではありません。[モーメントの証明](#prop-aqg29-mode-moments)で得た $Y_j\Omega_j=i\hbar X_j\Omega_j/(2s_j^2)$ を代入すると

$$
A_j\Omega_j
=\left(\frac{X_j}{2s_j}-\frac{X_j}{2s_j}\right)\Omega_j=0.
$$

これは [Fock生成・消滅演算子](../../QFT/QFT4/index.md#def-qft4-ladder-operators) をこの波動関数で実現したものです。

<a id="prop-aqg29-excitation-inner-product"></a>

<!-- formal-statement-start -->
> **命題（固定面積Gaussian励起の内積）**
> 可算個の独立な正準対に対し、上の消滅・生成演算子を用いる。非負整数列 $n=(n_j)$ で有限個の成分だけが非零のものに対して、有限個の励起を施した積ベクトルを

$$
|n\rangle=\prod_j\frac{(A_j^\dagger)^{n_j}}{\sqrt{n_j!}}|\Omega\rangle
$$

> と記す。有限モード積内積を単位Gaussian因子で整合させると、これらは正規直交系となる。その有限線形包の完備化は有限支持の占有数列を添字とする二乗総和可能列のHilbert空間である。
<!-- formal-statement-end -->

### 証明の見取り図

一モードで交換子を使って消滅演算子を右へ動かすと階乗が現れます。異なるモードの内積は積になるので、一つでも占有数が異なれば直交します。

<!-- proof-start -->
### 証明

$[X_j,Y_k]=i\hbar\delta_{jk}$ で、$\delta_{jk}$ は $j=k$ なら1、それ以外なら0です。異なるモードの作用は可換です。同一モードでは $[X,Y]=i\hbar1$、$[Y,X]=-i\hbar1$ なので、

$$
[A,A^\dagger]=-\frac{i}{2\hbar}[X,Y]
+\frac{i}{2\hbar}[Y,X]=1.
$$

従って全てのモードについて

$$
[A_j,A_k^\dagger]=\delta_{jk}1.
$$

一モードでは $n\ge1$ とし、$B=A^\dagger$ と略記します。$AB=BA+1$ から出発すると、$AB^n=B^nA+nB^{n-1}$ を仮定した次の段は

$$
AB^{n+1}=(B^nA+nB^{n-1})B
=B^{n+1}A+(n+1)B^n
$$

となります。よって帰納法で $A(A^\dagger)^n=(A^\dagger)^nA+n(A^\dagger)^{n-1}$ です。$A\Omega=0$ なので

$$
\|(A^\dagger)^n\Omega\|^2
=n\|(A^\dagger)^{n-1}\Omega\|^2=n!.
$$

また $A^\dagger A(A^\dagger)^n\Omega=n(A^\dagger)^n\Omega$ です。$A^\dagger A$ は共通定義域上で対称なので、異なる固有値 $m,n$ に対し $(m-n)\langle m|n\rangle=0$ となります。積内積では $\langle m|n\rangle=\prod_j\delta_{m_j n_j}$ です。有限和のノルム二乗は $\sum_n|c_n|^2$ となり、有限支持係数列は二乗総和可能列に稠密です。これが完備化です。
<!-- proof-end -->

任意の一モード波動関数まで含めるには、[MQ3のHermite関数の完全性](../../MQ/MQ3/index.md#thm-mq3-hermite-complete)を使います。まず位置の平行移動、幅の変換、運動量の位相除去を一つのユニタリ写像にまとめます。$\ell=\sqrt2s$、$y=(x-q_0)/\ell$ とし、

$$
(U\psi)(y)=\sqrt{\ell}\,e^{-ip_0\ell y/\hbar}\psi(q_0+\ell y)
$$

と置きます。位相の絶対値が1で、変数変換のJacobianが $\ell$ なのでノルムを保ちます。逆変換も存在します。逆写像は $(U^{-1}f)(x)=\ell^{-1/2}e^{ip_0(x-q_0)/\hbar}f((x-q_0)/\ell)$ です。$y=(x-q_0)/\ell$ に対して $dy/dx=1/\ell$ であるため、積の微分と連鎖律を用いると

$$
(YU^{-1}f)(x)
=\ell^{-1/2}e^{ip_0(x-q_0)/\hbar}
\left(-\frac{i\hbar}{\ell}\frac{df}{dy}\right).
$$

$U$ を作用させると位相と係数が相殺されます。Gaussianと座標乗算も直接代入すれば

$$
U\Omega(y)=\pi^{-1/4}e^{-y^2/2},
\quad UXU^{-1}=\ell y,
\quad UYU^{-1}=-\frac{i\hbar}{\ell}\frac{d}{dy}.
$$

従って

$$
UAU^{-1}=\frac{y+d/dy}{\sqrt2},
\quad UA^\dagger U^{-1}=\frac{y-d/dy}{\sqrt2}
$$

です。これは[MQ3の生成・消滅演算子](../../MQ/MQ3/index.md#def-mq3-ladder-operators)と一致します。完全性の定理を規格化された励起に適用でき、一モードの励起の線形包は全空間に稠密です（内積の共役線形側の規約の違いは直交性・完全性に影響しません）。

有限個の波動関数のテンソル積でも、各因子を有限線形和で近似することで積ベクトルが近似できます。例えば二因子では

$$
f_1\otimes f_2-g_1\otimes g_2
=(f_1-g_1)\otimes f_2+g_1\otimes(f_2-g_2)
$$

なので、そのノルムは

$$
\|f_1-g_1\|\|f_2\|+\|g_1\|\|f_2-g_2\|
$$

以下です。他の有限個の因子も一つずつ置換します。従って有限モードの全Hilbert空間は占有数ベクトルの完備化の中に等長に入ります。

有限モードのWeylユニタリはそのモードを含む任意の有限モード空間で作用させ、残りには単位作用をさせることで全体に延長できます。有限モードの埋め込みと整合し、作用前後のノルムが等しいので稠密な和集合から完備化へユニタリに延長されます。

さらに有界なWeyl演算子で準備したベクトルも稠密です。一モードの $\Omega$ に $W(a,0)$ を作用させると $e^{iax/\hbar}\Omega$ です。これを $a=0$ で $k$ 回微分すると $(ix/\hbar)^k\Omega$ になります。具体的には $t\ne0$ で $k$ 階の前進差分商を作ると

$$
t^{-k}(W(t,0)-1)^k\Omega
=\left(\frac{e^{itx/\hbar}-1}{t}\right)^k\Omega.
$$

これは有限個の準備ベクトルの線形和です。$t\to0$ で点ごとに $(ix/\hbar)^k\Omega$ へ収束し、絶対値は $(|x|/\hbar)^k|\Omega|$ 以下です。差の絶対値の二乗は $4(|x|/\hbar)^{2k}|\Omega|^2$ 以下で可積分です。[Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)を差の絶対値の二乗に適用すると、$L^2$ ノルムでも収束します。従って多項式を掛けたGaussianは準備ベクトルの閉線形包に属します。実際、生成演算子を多項式 $f(x)$ とGaussianの積に適用すると（$f'=df/dx$）、

$$
A^\dagger(f\Omega)=(Xf/s-s f')\Omega
$$

であり、全励起がこの閉線形包に入ります。有限個のモードを組み合わせても同じ近似ができるため、全占有数基底を含みます。第3節の状態のGNS表現はこの完備化と同一視できます。[GNS巡回表現の一意性](../../../解析系/OA/OA5/index.md#thm-oa5-gns-uniqueness)の適用では、ここで確かめた稠密性が必要です。

占有数の総和 $m=\sum_jn_j$ で直交分解すると、[ボースFock空間](../../QFT/QFT4/index.md#def-qft4-fock-space)の $m$ 粒子部分（対称化された $\ell^2(\mathbb N)$ の $m$ 重テンソル積）と対応します。真空の外で一モードだけ励起したベクトルが一粒子空間の正規直交基底です。これは無限個の座標に対するLebesgue測度を仮定する構成ではありません。

## 5. 基準状態を変えると何が変わるか

同じ幅 $s$、運動量中心零で位置中心を $d_j$ だけ動かすと、一モードの重なりは平方完成により $e^{-d_j^2/(8s^2)}$ です。有限個のモードの重なりは各因子の積であり、$\sum_jd_j^2=\infty$ なら零へ近づきます。ただし重なりが零というだけでは表現の非同値性を証明できません。

[AQFT10の変位状態の定義](../../../解析系/AQFT/AQFT10/index.md#def-aqft10-coherent-shift-state)の複素Weylラベルに合わせるには、本講の実ラベル $(a,b)$ を $z=-b/(2s)+isa/\hbar$ に移します。第二ラベル $(c,d)$ の像を $w=-d/(2s)+isc/\hbar$ とすれば

$$
2\operatorname{Im}(\bar z w)=(ad-bc)/\hbar.
$$

この実線形な座標変換は可逆であり、Weyl関係の交代形式を保ちます。中心零の期待値は $e^{-|z|^2/2}$ となることを、$|z|^2=b^2/(4s^2)+s^2a^2/\hbar^2$ から確認できます。

位置変位量を $d_j$ とすれば $\alpha_j=d_j/(2s)$ は実数で、

$$
z_j\bar\alpha_j-\bar z_j\alpha_j=ia_jd_j/\hbar
$$

が中心移動の位相に一致します。[AQFT10の非二乗可和変位状態のGNS非同値性](../../../解析系/AQFT/AQFT10/index.md#thm-aqft10-inequivalent-gns)では、同じ有限支持CCR上の二状態を比較し、基準真空への有限モード射影の極限によって非同値性まで示しています。二乗可和な無次元変位の場合は [Fockユニタリによる実装](../../../解析系/AQFT/AQFT10/index.md#prop-aqft10-square-summable) が可能です。

固定面積で得た表現から、面積を変える観測量まで含む全代数の状態が一意に決まるわけではありません。次講ではその追加選択を内積の構成と区別します。

## 6. 演習

<a id="ex-aqg29-a01"></a>
### 演習 AQG29-A1：平均と分散
- Level: A
- 問題: $\hbar=2,s=3,q_0=4,p_0=-1$ の平均と分散を求めよ。

<!-- solution-start -->
**詳細解答。** [一正準対のモーメント](#prop-aqg29-mode-moments)より平均は $4,-1$、分散は $9,4/(4\cdot9)=1/9$ です。標準偏差の積は $3\cdot(1/3)=1=\hbar/2$ です。
<!-- solution-end -->

<a id="ex-aqg29-a02"></a>
### 演習 AQG29-A2：順序付きの期待値
- Level: A
- 問題: $\hbar=2$ で中心化した $XY,YX,(XY+YX)/2$ の期待値を求めよ。

<!-- solution-start -->
**詳細解答。** [モーメント](#prop-aqg29-mode-moments)よりそれぞれ $i,-i,0$。差は $2i=i\hbar$ となり交換子と整合します。
<!-- solution-end -->

<a id="ex-aqg29-a03"></a>
### 演習 AQG29-A3：Weyl期待値
- Level: A
- 問題: $\hbar=s=1,q_0=p_0=0,a=2,b=2$ の期待値を求めよ。

<!-- solution-start -->
**詳細解答。** [Weyl期待値](#prop-aqg29-weyl-expectation)で $V=4+4/4=5$、平均零なので $e^{-5/2}$ です。
<!-- solution-end -->

<a id="ex-aqg29-a04"></a>
### 演習 AQG29-A4：励起の規格化
- Level: A
- 問題: $(A^\dagger)^3\Omega$ のノルム二乗と規格化係数を求めよ。

<!-- solution-start -->
**詳細解答。** [励起の内積](#prop-aqg29-excitation-inner-product)の帰納式で $3\cdot2\cdot1=6$。従って係数は $1/\sqrt6$ です。
<!-- solution-end -->

<a id="ex-aqg29-b01"></a>
### 演習 AQG29-B1：不確定性条件の判定
- Level: B
- 問題: $\hbar=2$ で実共分散行列が $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ の場合、二点形式の正半定値性を確認せよ。

<!-- solution-start -->
**詳細解答。** 第2節の実ラベルの基底 $e_Q,e_P$ を用います。実共分散の行列成分は $V(e_i,e_j)$ であり、$C(e_Q,e_P)=1$、$C(e_P,e_Q)=-1$、$C(e_Q,e_Q)=C(e_P,e_P)=0$ です。従って $\hbar=2$ での二点形式 $V+i\hbar C/2$ の行列は

$$
M=\begin{pmatrix}2&1+i\\1-i&1\end{pmatrix}.
$$

任意の複素座標 $\xi=(z,w)^{\mathsf T}$ について、共役線形性と線形性で展開した二点形式は $\xi^*M\xi$ です。平方完成すると

$$
\begin{aligned}
\xi^*M\xi
&=2|z|^2+(1+i)\bar zw+(1-i)\bar wz+|w|^2\\
&=2\left|z+\frac{1+i}{2}w\right|^2
+\left(1-\frac{|1+i|^2}{2}\right)|w|^2\\
&=2\left|z+\frac{1+i}{2}w\right|^2\ge0.
\end{aligned}
$$

全ての複素座標で非負なので二点形式は正半定値です。[不確定性条件と二点形式の同値](../../../解析系/AQFT/AQFT7/index.md#prop-aqft7-uncertainty-equivalence)を適用する条件も満たします。
<!-- solution-end -->

<a id="ex-aqg29-b02"></a>
### 演習 AQG29-B2：有限切断の極限
- Level: B
- 問題: 中心零、$\hbar=1,s_j=1/j,a_j=1/j,b_j=0$ とする。切断の期待値の極限を式で表し、$a$ が二乗総和可能であることとの関係を述べよ。

<!-- solution-start -->
**詳細解答。** [積状態の整合](#prop-aqg29-consistent-product)と[Weyl期待値](#prop-aqg29-weyl-expectation)より $V_N=\sum_{j=1}^N j^{-4}$。級数は収束するため期待値は $\exp(-\frac12\sum_{j=1}^\infty j^{-4})$ に収束します。$\sum j^{-2}<\infty$ ですが、本当に必要だったのは重み付きの $\sum s_j^2a_j^2<\infty$ です。本文の $b_j=1/j$ の例では同じ二乗総和可能性があっても失敗します。
<!-- solution-end -->

<a id="ex-aqg29-b03"></a>
### 演習 AQG29-B3：二モードの重ね合わせ
- Level: B
- 問題: $\psi=2|2,0\rangle+i|0,1\rangle-|0,0\rangle$ を規格化し、第一モードの粒子数の期待値を求めよ。

<!-- solution-start -->
**詳細解答。** [励起の内積](#prop-aqg29-excitation-inner-product)より異なる占有数列は直交し、ノルム二乗は $4+1+1=6$ です。規格化は $\psi/\sqrt6$。第一モードの $A_1^\dagger A_1$ の固有値は順に $2,0,0$ なので平均は $(4\cdot2)/6=4/3$ です。
<!-- solution-end -->

<a id="ex-aqg29-c01"></a>
### 演習 AQG29-C1：変位と無限自由度
- Level: C
- 問題: $s_j=1,p_j^0=0$ の基準状態から位置中心だけを $d_j=1/\sqrt j$ または $d_j=1/j$ だけ変える。有限モードでの重なりと極限を比較し、表現の同値性を判定せよ。

<!-- solution-start -->
**詳細解答。** 一モードの積分で $(x-d)^2+x^2=2(x-d/2)^2+d^2/2$ だから重なりは $e^{-d^2/8}$。$N$ モードでは $e^{-\sum_{j=1}^N d_j^2/8}$ です。前者は調和級数が発散するので零へ収束し、後者は $\sum j^{-2}<\infty$ なので正の極限です。無次元変位は $d_j/2$ です。[非二乗可和変位状態のGNS非同値性](../../../解析系/AQFT/AQFT10/index.md#thm-aqft10-inequivalent-gns)を前者に適用すると非同値、[二乗可和変位の実装](../../../解析系/AQFT/AQFT10/index.md#prop-aqft10-square-summable)を後者に適用すると同値です。重なりの極限そのものを非同値性の定理の代わりにはしていません。
<!-- solution-end -->
