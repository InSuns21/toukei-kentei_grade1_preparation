# ATX4 Newton切断付き高さ不等式

[係数抽出によるGauss拡張](../ATX3/index.md#prop-atx3-gauss-extension) によって、形式変数を含むテンソルでも各素点と幾何値を同時に測れるようになりました。次は、その差を全素点で足したときに何が上界になるかを調べます。係数の取り方を各素点で別々に工夫したい一方、大域の積公式は一つの同じ係数配列にしか適用できません。小さい幾何値の係数群を除き、局所的な除去結果を一つの配列にまとめることで解決します。

一次資料：[同時アデール比較 A5（Theorem A5, Lemma A-approx）](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1222-L1686)。対数は自然対数です。

## 1. 分母があるテンソルも比較する

数体 $K\subset\overline{\mathbb Q}$ の整数環を $\mathcal O_K$ とします。

$v$ は数体 $K$ の素点、$v_0$ はその下の有理素点、$K_v,\mathbb Q_{v_0}$ はそれぞれの完備化です。

局所次数を $[K_v:\mathbb Q_{v_0}]$ とし、$n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$ と書きます。

絶対値は下の有理素点 $v_0$ の標準絶対値を延長したものです。

係数のノルム $\|Y\|_v$ は有限素点で最大値、無限素点でFrobeniusノルムとします（[局所係数ノルムとテンソルの対数高さ](../../ATG/ATG33/index.md#def-atg33-height)）。

尺度 $\lambda>0$ を固定し、$v$ が $p$ の上の素点なら $\mathbb E_v$ は [同時アデール比較](../ATX1/index.md#thm-atx1-simultaneous) の $\mu_p$ において $K$ への制限が $v$ となる条件の下での期待値です。

その事象を $E_v$ と書くと、確率は $n_v>0$ です。[条件付き期待値](../../../解析系/F0/F0-00P3A/index.md#def-f0-00p3a-conditional-expectation) をこの有限分割に適用して、可積分な $Z$ について

$$
\mathbb E_v[Z]=\frac{1}{n_v}\int_{E_v}Z\,d\mu_p.
$$

$P$ はその標本の尺度 $\lambda$ の汎関数です。

整テンソルの場合は $P(Y)\le H(Y)$ でした。分母があるときは局所ノルムを加える必要があります。

<a id="prop-atx4-denominators"></a>

<!-- formal-statement-start -->
> **命題（分母付きテンソルの局所・大域比較）**
>
> 非零テンソル $Y$ の全係数が数体 $K$ に属するとする。[同時アデール比較](../ATX1/index.md#thm-atx1-simultaneous) の法則で、有限素点 $v$ に制限される支持点では

$$
P(Y)\le H(Y)+\lambda\ln\|Y\|_v.
$$

> また、全有限素点にわたって

$$
\sum_{v\nmid\infty}n_v\,\mathbb E_v[H(Y)-P(Y)]
\le\lambda\sum_{v\mid\infty}n_v\ln\|Y\|_v.
$$
<!-- formal-statement-end -->

### 証明の見取り図

一つの素点で比較する際は、その素点で最大係数ノルムがちょうど1になるよう分母を払います。全素点で足す際は任意の共通分母でよく、スカラーの寄与が積公式で打ち消されます。

<!-- proof-start -->
### 証明

非零係数が生成する分数イデアルを $\mathfrak a=\sum_I Y_I\mathcal O_K$ とします。[Dedekind環の分数イデアルの可逆性](../../../代数系/ANF/ANF3/index.md#prop-anf3-invertible-ideals) と [素イデアル分解](../../../代数系/ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization) により、$\mathfrak a^{-1}$ の局所指数は $\mathfrak a$ の指数の符号を変えたものです。

有限素点 $v$ の素イデアル $\mathfrak p$ について $\mathfrak p\mathfrak a^{-1}$ は真部分イデアルなので、$b\in\mathfrak a^{-1}\setminus\mathfrak p\mathfrak a^{-1}$ を選べます。

$r=\min_{I:Y_I\ne0}\operatorname{ord}_{\mathfrak p}(Y_I)$ と置けば、$\mathfrak a$ の局所指数は $r$ です。$b\in\mathfrak a^{-1}$ から全素点で $b\mathfrak a$ は整、また $b\notin\mathfrak p\mathfrak a^{-1}$ から $\operatorname{ord}_{\mathfrak p}(b)=-r$ です。$v$ の分岐指数を $e_v$ とすれば

$$
|b|_v\|Y\|_v=p^{r/e_v}\max_I |Y_I|_v=p^{r/e_v}p^{-r/e_v}=1.
$$

よって $bY$ は整で、指定素点では最大係数ノルムがちょうど1になります。

[同時アデール比較](../ATX1/index.md#thm-atx1-simultaneous) を $bY$ に適用すると

$$
P(Y)+\lambda\ln|b|_v=P(bY)\le H(bY)=H(Y).
$$

$\ln|b|_v=-\ln\|Y\|_v$ を代入すれば局所比較になります。

大域比較では任意の非零共通分母 $b$ を選びます。同定理の期待値上界を条件付き期待値に分けて

$$
\sum_{v\nmid\infty}n_v\mathbb E_v
[H(Y)-P(Y)-\lambda\ln|b|_v]
\le\lambda\sum_{v\mid\infty} n_v
(\ln\|Y\|_v+\ln|b|_v).
$$

[数体の大域積公式](../../../代数系/ANF/ANF19/index.md#thm-anf19-product-formula) では、有限素点における絶対値は $(N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}(b)}$、複素素点では通常の絶対値の二乗です。

本講の延長絶対値 $|\cdot|_v$ とは規格化が異なります。

有限素点で分岐指数を $e_v$、剰余次数を $f_v$ とすると、$|b|_v=p^{-\operatorname{ord}_{\mathfrak p}(b)/e_v}$、$N\mathfrak p=p^{f_v}$、局所次数は $e_vf_v$ です。

したがって ANF19 の絶対値は本講の $|b|_v^{[K_v:\mathbb Q_{v_0}]}$ に等しく、無限素点でも局所次数は実で1、複素で2です。

積公式の対数を $[K:\mathbb Q]$ で割って

$$
\sum_v n_v\ln|b|_v=0
$$

を得ます。これを代入すれば主張を得ます。スカラーの有限素点での寄与は有限個を除いて0で、元の整テンソルの非負損失和は収束するのでこの移項は正当です。
<!-- proof-end -->

例えば $K=\mathbb Q$、一地点の $Y=(3/2,1/2)$ なら $H(Y)=0$、2進最大ノルムは2なので $P(Y)=\lambda\ln2$。3の上では最大ノルムが1なので値0、他も0です。大域の損失は $-\lambda\ln2$ で、無限素点の上界 $\lambda\ln(\sqrt{10}/2)$ 以下です。

## 2. 多項式の幾何値と係数の選択

数体 $K$ の係数を持つ非零多項式テンソル $T(X)$ に実重み $t$ を指定します。$X=(X_1,\ldots,X_r)$ は形式変数、$t\in\mathbb R^r$ です。幾何値は整係数に限らず $K$ 係数にも定義でき、局所値との大小比較を行うときは整係数を仮定します。変数の重みは全素点で同じものを使います。幾何汎関数では定数スカラーの付値が自明で、変数の付値だけが残ります。

<a id="def-atx4-weighted-geometric"></a>

<!-- formal-statement-start -->
> **定義（重み付き幾何値）**
>
> $T(X)$ を数体 $K$ 上の非零多項式テンソルとし、変数の重みを実ベクトル $t\in\mathbb R^r$ とする（$r$ は $X$ の変数個数）。自明付値からの [Gauss拡張](../ATX3/index.md#def-atx3-extension) を用いた値 $C=H_t(T)$ を重み付き幾何値とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx4-weighted-geometric -->
**定義の確認**。$K=\mathbb Q$、距離1の二地点の $T(X)=\operatorname{diag}(1,X)$ は整数係数で非零、$t=\ln2$ は実重みです。自明付値で定数1の値は0、$X$ の値は $-\ln2$。幅1の直和なので $C=\ln(1+1/2)=\ln(3/2)$。局所素点を選ばずに値が決まっています。
<!-- definition-example-end -->

以下では $T$ の係数を $\mathcal O_K$ に属するものに限ります。同じ $t$ で局所拡張 $P_t$ を作れば、全支持点で $P_t(T)\le C$ です。実際、各冪の係数は整テンソルなので [同時アデール比較](../ATX1/index.md#thm-atx1-simultaneous) による係数の不等式を最大値に移し、[係数抽出によるGauss拡張](../ATX3/index.md#prop-atx3-gauss-extension) で極限を取ります。

非零係数 $A=[X^\alpha]T^{\otimes n}$ を、幾何値側の $f_n(H,t;T)$ を最大にするように選びます。全てのテンソル $Y$ を同じ指数 $\alpha$ で

$$
\bar\Pi(Y)=\frac{\Pi(Y)-t\cdot\alpha}{n}
$$

と規格化すると

$$
\bar H(A)=C+o(1),\qquad
\bar P(A)\le P_t(T)+o(1).
$$

ここで $o(1)$ は $n\to\infty$ で0に収束する量です。後者の誤差は幅と指数候補数だけに依存するため全局所汎関数で一様です。異なる $Y$ に異なる指数を使うと、後の和の評価でこの共通のシフトが消えなくなります。

## 3. 変形とNewton切断

例えば順序付きの追加変数 $U=(U_1,\ldots,U_l)$ を持つ $S(X,U)$ を用意し、$U=d$ と特殊化（形式変数を指定した数 $d_j\in K$ に置き換えること）して $T(X)$ に戻せるとします。

$U$ の先頭だけを残して残りを特殊化する操作を順に並べると、特殊化の鎖になります。

ここで $d=(d_1,\ldots,d_l)$ は特殊化先のベクトルです。

各状態には非負の重み係数である質量 $m_i$ と、保持変数を比較する追加重み $w_i$ を割り当てます。

実対数半径 $\rho_j$ は変数の絶対値の基準 $e^{\rho_j}$ の対数です。

冪の係数 $A$ は

$$
A=\sum_\beta d^\beta[X^\alpha U^\beta]S^{\otimes n}.
$$

各項を個別に捨てる代わりに、変数の一部を先に特殊化して残った指数だけでグループを作ります。各グループをまるごと扱えば、係数間の相殺も失わずに済みます。

<a id="def-atx4-deformation"></a>

<!-- formal-statement-start -->
> **定義（変形データと特殊化の鎖）**
>
> 数体 $K$ の全無限素点を含む有限集合 $\mathcal B$、非零整多項式テンソル $T(X)$、重み $t$、尺度 $\lambda>0$ を取る。各 $v\in\mathcal B$ で独立に次を選ぶ。
>
> - 順序付き追加変数 $U$、$K$ 係数の同じ形式の多項式テンソル $S(X,U)$、特殊化 $d\in K^{|U|}$ で $S(X,d)=T(X)$。ここで $|U|$ は追加変数の個数。
> - 有限個の状態 $i$。各状態では $U$ の先頭から $k_i$ 個だけを形式変数として残し、残りを $d$ で評価した $S_i$ を作る。質量 $m_i\ge0$、追加重み $w_i$ を指定し、評価済み座標で $w_i=0$ とする。
>
> $t$ を $U$ 上では0と延長し、$C_i=H_{t+w_i}(S_i)$ とする（[重み付き幾何値](#def-atx4-weighted-geometric) は $K$ 係数にも定義される）。評価済み変数を除いた重みで測る。実対数半径ベクトル $\rho$ は成分ごとに

$$
\rho\ge (0,\ln|d|_v)+\lambda^{-1}\sum_i m_iw_i
$$

> を満たす（$\ln0=-\infty$）。実数 $M$ は、無限素点では各変数の絶対値を $\exp\rho$ とした全ての点で $\|S\|_v\le e^M$、有限素点では全指数 $e$ に対して

$$
\|[(X,U)^e]S\|_v\le e^{M-\rho\cdot e}
$$

> を満たす。状態のリストは空でもよい。この素点の寄与を

$$
G_v=\lambda M+\sum_i m_i(C_i-C)
$$

> とする。ここで $C=H_t(T)$。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx4-deformation -->
**定義の確認**。$K=\mathbb Q$、$\mathcal B=\{\infty\}$、距離1で $S(X,U)=\operatorname{diag}(1,U)$、$d=1$、$T=I_2$ とし、$X$ は空、$\lambda=1$ とします。状態は $U$ を保持する一つ、$m_1=1,w_1=\ln2$。$C=\ln2,C_1=\ln(3/2)$。$\rho=\ln2$ とすれば下限 $\ln1+\ln2$ に一致し、円 $|U|=2$ のFrobeniusノルムは $\sqrt{1+4}=\sqrt5$。$M=\ln\sqrt5$ を選べます。従って $G_\infty=\ln(\sqrt5\cdot3/4)$ です。特殊化と重み・半径・ノルムの全条件を確認できました。
<!-- definition-example-end -->

$n$ は正整数で、$n$ 冪の指数を $n$ で割れば全次数が固定された範囲に入ります。$e=(\alpha,\beta)$ は $X$ と $U$ の非負整数指数を連結したものです。この指数のうち、各状態で残した変数の指数が一定の項は一つのグループとします。各状態の幾何値と線形重みを足して、その値が元の $C$ より一定量小さい側を取り除きます。

<a id="def-atx4-newton-cut"></a>

<!-- formal-statement-start -->
> **定義（Newton切断）**
>
> [変形データ](#def-atx4-deformation) の状態 $i$、冪の指数 $e=(\alpha,\beta)$、余裕 $\delta>0$ に対し、

$$
C_i+w_i\cdot(e/n)\le C-\delta
$$

> を満たす指数群をその状態のNewton切断とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx4-newton-cut -->
**定義の確認**。距離1に $S=\operatorname{diag}(1,U_1,U_2)$、$d=(1,1)$、$T=I_3$ を置きます。$C=\ln3$。第一状態では $U_1$ のみ保持して重み $\ln2$、第二状態では両変数を保持し $U_2$ のみに重み $\ln2$ を与えます。いずれも直和則で $C_i=\ln(5/2)$。質量各1、$\lambda=1$、$\rho=(\ln2,\ln2)$ なら $\ln|d|_\infty=(0,0)$ かつ $w_1+w_2=(\ln2,\ln2)$ なので半径条件が等号で成立し、無限素点では $M=\ln3$（Frobeniusノルム $\sqrt{1+4+4}=3$）を取れます。

$\delta=\ln(6/5)-(\ln2)/5>0$（$(6/5)^5=7776/3125>2$）を指定します。指数 $(a,b)$ に対し第一状態の切断は

$$
\ln(5/2)+(\ln2)a/n\le \ln3-\delta
$$

で、整理すると $a\le n/5$。第二状態では $b\le n/5$ です。第一状態では $U_2$ が評価済みなので、$b$ の全範囲を一つのグループとして捨てます。第二状態では各 $(a,b)$ を個別に扱います。$n=5$ なら第一状態は $a=0,1$ の行全体、次は $a\ge2,b\le1$ の項です。重複した部分を二度足さず、どの状態のグループも途中で分断しないようにしています。
<!-- definition-example-end -->

このグループの構造は、順序付き変数の先頭だけを保持したために生じます。例えば $U_1$ だけを保持する状態と $U_2$ だけを保持する状態を許すと、行と列が交差し、両方を丸ごと除くことも二重計上を避けることも同時にはできません。

## 4. 局所補正を同じ数体にまとめる

各素点で異なる切断を選んでも、一つの係数配列に対して大域比較を使う必要があります。そこで有限個の素点に対し、ある素点では1、他では0に非常に近い数を作ります。分母は指定した場所とは別の素数に分散させます。

<a id="lem-atx4-approximation"></a>

<!-- formal-statement-start -->
> **補題（分母分散付き同時近似）**
>
> 数体 $K$ の互いに素な有限の素点集合 $\mathcal B,\mathcal T$ を取り、$\mathcal B$ は全無限素点を含むとする。$R,\delta,\lambda>0$ とする。
>
> $\mathcal B\cup\mathcal T$ の有限素点の下にない有限個の有理素数集合 $\mathcal P$ が存在する。十分大きい正整数 $n$ ごとに、$\mathcal P$ の素数だけで割れる正整数 $m$ と $c_v=z_v/m$（$z_v\in\mathcal O_K,\ v\in\mathcal B$）を選べて、

$$
|c_v-\mathbf1_{\{v=w\}}|_w\le e^{-Rn}
\quad(w\in\mathcal B\cup\mathcal T),
$$

$$
\frac{\lambda}{n}\ln|1/m|_p\le\delta/2
\quad(p\in\mathcal P)
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

有限素点での近似は合同条件で作ります。その解全体に整数環の格子を足しても合同条件は保たれます。分母を大きくしてこの格子を縮めれば無限素点でも指定値へ近づきます。ただし一つの素数の冪を大きくし過ぎないようにします。

<!-- proof-start -->
### 証明

$\mathcal B\cup\mathcal T$ の有限素点で $|C_0|_w\le e^{-R}$ となる正整数 $C_0$ を取ります。例えば各下の素数 $p$ の指数を $\lceil R/\ln p\rceil$ 以上にします。$m$ はこれらの素数と互いに素なので各指定有限素点で単元です。

$z_v$ に、$w=v$ なら $m$、そうでなければ0と合同である条件を $\mathfrak p_w^{\,n\operatorname{ord}_{\mathfrak p_w}(C_0)}$ を法として課します。異なる素イデアルの正冪は互いに素です。二つの互いに素なイデアル $I,J$ に対して $a\in I,b\in J$ で $a+b=1$ を選べば、$br+as$ は $I$ で $r$、$J$ で $s$ に合同です。これを反復して全有限条件を満たす $z_v$ を一つ取れます。$C_0^n\mathcal O_K$ を足しても条件を保ちます。従って $c_v$ の候補に

$$
z_v/m+(C_0^n/m)\mathcal O_K
$$

が含まれます。有限素点では分母が単元なので、要求した誤差 $|C_0|_w^n\le e^{-Rn}$ 以下です。

全実・複素埋め込みを並べる [Minkowski埋め込み](../../../代数系/ANF/ANF5/index.md#def-anf5-minkowski-embedding) では $\mathcal O_K$ は実次元 $[K:\mathbb Q]$ の格子です（[イデアル格子の共体積](../../../代数系/ANF/ANF5/index.md#thm-anf5-ideal-covolume)）。

格子基底を $b_1,\ldots,b_N$（$N=[K:\mathbb Q]$）、目標点を $x=\sum_j s_j b_j$ と書きます。

実係数 $s_j$ の最近整数 $r_j$ を選ぶと、最大の局所絶対値で測るノルム $\|\cdot\|_{\max}$ について

$$
\left\|x-\sum_j r_j b_j\right\|_{\max}\le\sum_j|s_j-r_j|\,\|b_j\|_{\max}\le\frac12\sum_j\|b_j\|_{\max}.
$$

この右辺を $A_K$ とします。従って縮小した格子では誤差が $A_K C_0^n/m$ 以下となります。平行移動した格子にも、目標を同じだけ逆移動して丸めれば適用できます。

指定素点の下を避けた相異なる素数を十分多数選び、

$$
m=\prod_{p\in\mathcal P}
p^{\lfloor n\delta/(2\lambda\ln p)\rfloor}
$$

とします。ここで $n$ は近似精度を上げる整数であり、局所次数の比 $n_v$ とは別です。各 $p$ について $\ln|1/m|_p=\lfloor n\delta/(2\lambda\ln p)\rfloor\ln p$ なので第二条件を満たします。一方

$$
\lim_{n\to\infty}\frac{\ln m}{n}
=\frac{|\mathcal P|\delta}{2\lambda}.
$$

$|\mathcal P|$ を大きくして右辺を $R+\ln C_0$ より真に大きく取れば $A_K C_0^n/m=o(e^{-Rn})$。よって全無限素点でも第一条件を満たせます。$\mathcal P$ は $n$ とは独立に固定されています。
<!-- proof-end -->

## 5. 高さ不等式

<a id="thm-atx4-height-cuts"></a>

<!-- formal-statement-start -->
> **定理（Newton切断付き高さ不等式）**
>
> 数体 $K$、非零整多項式テンソル $T(X)$、実重み $t$、尺度 $\lambda>0$ を取る。[同時アデール比較](../ATX1/index.md#thm-atx1-simultaneous) の法則と [変形データ](#def-atx4-deformation) を用い、$C=H_t(T)$ とする。このとき

$$
\sum_{v\notin\mathcal B} n_v\,\mathbb E_v[C-P_t(T)]
\le \sum_{v\in\mathcal B}n_vG_v.
$$

> 特に全埋め込みで単位円上の $\|T\|_{\rm F}$ が $e^M$ 以下なら

$$
\sum_p\mathbb E_{\mu_p}[C-(P_\lambda)_t(T)]
\le\lambda M.
$$
<!-- formal-statement-end -->

### 証明の見取り図

幾何値を近似する冪係数 $A$ を一つ選びます。各変形素点で、切断が指示する低い幾何値のグループをまとめた $L_v$ を作ります。残った $A-L_v$ のノルムは半径条件で制御できます。[分母分散付き同時近似](#lem-atx4-approximation) で補正をまとめ、分母を払う必要のある素数でも幾何値の余裕が使い切られないことを示します。

<!-- proof-start -->
### 証明

**係数と誤差。** 第2節の最大化指数 $\alpha=\alpha(n)$、係数 $A$ と共通の規格化 $\bar\Pi$ を使います。また $r_v(Y)=(\lambda/n)\ln\|Y\|_v$ と置き、零には $-\infty$ を割り当てます。各冪は固定有限地点集合にあり、指数候補数は多項式的にしか増加しないので、[ATX3の和の上界](../ATX3/index.md#ref-atx3-sum-bound) の追加項は $O(\ln n)/n=o(1)$ です。有限個の変形と状態全体でもこの誤差は一様です。ノルムの和も、三角不等式により最大項の多項式倍以下となるので同じ誤差を持ちます。

**切断群の幾何値。** 各 $v$ の $S,d$ に対し

$$
D_e=d^\beta[X^\alpha U^\beta]S^{\otimes n},
\qquad e=(\alpha,\beta)
$$

と書きます。状態 $i$ で保持する先頭 $k_i$ 個の変数の指数を $\beta'$、その特定値を $\gamma$ とすると、同じ $\gamma$ を持つグループの和は

$$
Y_{i,\gamma}=\sum_{\beta'=\gamma}D_{(\alpha,\beta)}
=(d')^\gamma[X^\alpha (U')^\gamma]S_i^{\otimes n}.
$$

$S_i$ はさらに特殊化すれば非零の $T$ になるので非零です。$Y_{i,\gamma}$ が非零なら前のスカラーは幾何値に寄与しません。[係数抽出によるGauss拡張](../ATX3/index.md#prop-atx3-gauss-extension) の係数上界を重み $t+w_i$ で適用し、共通の $t\cdot\alpha$ を引くと

$$
\bar H(Y_{i,\gamma})\le C_i+w_i\cdot e/n+o(1).
$$

零グループでも不等式は成立します。評価済み座標に重みがないので右辺はグループ内で一定です。Newton切断に入るグループを全て選び、そのうち包含関係で極大なものだけを取ります。先頭指数が一致するグループは、一方が他方に含まれるか互いに素です。極大グループは互いに素で、捨てるべき指数全体を覆います。その和を $L_v$ とすると、各グループの上界は $C-\delta+o(1)$ で個数は多項式的です。従って

$$
\bar H(L_v)\le C-\delta+o(1).
$$

**残った項のノルム。** 有限素点では係数展開の各積のノルムは $e^{nM-\rho\cdot e}$ 以下です。実際、積を作る $n$ 個の指数 $e_j$ は $\sum_j e_j=e$ を満たすので指数の和は $nM-\rho\cdot e$。最大型の三角不等式で係数全体も同じ上界です。無限素点では、変数個数を $l$ として $z_j=\exp(\rho_j+i\theta_j)$ と置きます。多項式 $S(z)^{\otimes n}=\sum_a F_a z^a$ について

$$
F_e e^{\rho\cdot e}
=\frac{1}{(2\pi)^l}\int_{[0,2\pi]^l}
S(z)^{\otimes n}e^{-i e\cdot\theta}\,d\theta.
$$

この式は各単項式を代入すれば、$\int_0^{2\pi}e^{im\theta}d\theta$ が整数 $m=0$ で $2\pi$、それ以外で0になることから従います。[係数ノルムの乗法性](../../ATG/ATG33/index.md#def-atg33-height) から $\|S(z)^{\otimes n}\|_v=\|S(z)\|_v^n\le e^{nM}$ です。

積分をRiemann和で近似し、各和のノルムを項のノルムの和で抑えると

$$
\|F_e\|_v e^{\rho\cdot e}
\le\frac{1}{(2\pi)^l}\int_{[0,2\pi]^l}\|S(z)^{\otimes n}\|_v\,d\theta
\le e^{nM}.
$$

従って $\|F_e\|_v\le e^{nM-\rho\cdot e}$。これはベクトル値のCauchy係数評価です。

非零の生存項では $d^\beta\ne0$。$\beta_j=0$ の成分は積の因子1として扱います。[変形データ](#def-atx4-deformation) の半径条件を非負指数 $e$ と内積し、質量で重み付けした追加分を残すと次の評価を得ます。

$$
r_v(D_e)
\le\lambda M+\frac{\lambda}{n}
(\ln|d^\beta|_v-\rho\cdot e)
$$

$$
\le\lambda M-\sum_i m_i w_i\cdot e/n
\le G_v+\delta\sum_i m_i.
$$

最後の段では、どの [Newton切断](#def-atx4-newton-cut) にも入らないため $C_i+w_i\cdot e/n>C-\delta$ であることと、質量 $m_i\ge0$ を使いました。生存項の和を取れば

$$
r_v(A-L_v)\le G_v+\delta\sum_i m_i+o(1).
$$

**分母と他の素点での大きさ。** 全変形の有限個の特殊化済み単項式係数 $d^\eta[X^\xi U^\eta]S$ と元の係数の分母を払う正整数 $D$ を一つ選びます。$D^nL_v$ は整です。各 $D_e$ が $n$ 個の単項式係数テンソルの積の和だからです。また任意の固定素点 $w$ でそれらのノルムを $F\ge1$、各変形の単項式の個数を $J\ge1$ で抑えれば、全 $L_v$ は $J^n$ 個以下の積の和です。従って $\|L_v\|_w\le (JF)^n$、$r_w(L_v)\le\lambda\ln(JF)$ で $n$ に依存しません。

**一つの配列へまとめる。** 評価したい有限集合 $\mathcal T\subset\mathcal B^c$ を固定し、$D$ の上の有限素点で $\mathcal B$ にないものを加えます。

この有限集合と $\mathcal B$ の上で全 $r_w(L_v)$ の共通上界 $F_0$ を取ります。

$w\in\mathcal T$ で、$T$ の一つの非零成分多項式 $T_I(X)=\sum_a q_a X^a$ とその非零係数 $q_{a_0}$ を固定します。

$b_w=\lambda\ln|q_{a_0}|_w-t\cdot a_0$ とします。

各脚の基底成分を取り出す射影行列は成分が0または1なので整です。

[付値付きテンソル汎関数](../ATX1/index.md#def-atx1-valued-functional) の制限則と [多変数Gauss付値](../ATX3/index.md#def-atx3-gauss) により

$$
P_t(T)\ge -\nu_t(T_I)=\max_{a:q_a\ne0}(\lambda\ln|q_a|_w-t\cdot a)\ge b_w.
$$

$b_w$ は汎関数の選択ではなく素点の絶対値と重みだけに依存します。

$R$ を十分大きくし、

$$
F_0-\lambda R<G_w\quad(w\in\mathcal B),
$$

$$
C+F_0-\lambda R<b_w\quad(w\in\mathcal T)
$$

を同時に満たします。[分母分散付き同時近似](#lem-atx4-approximation) を使って $c_v$ を作り、

$$
B=A-\sum_{v\in\mathcal B}c_vL_v
$$

と置きます。幾何値は非零定数スカラーで変わらないので全補正の規格化値は $C-\delta+o(1)$ 以下。和の上界を $B=A-\sum c_vL_v$ と $A=B+\sum c_vL_v$ の両方に適用すると

$$
\bar H(B)\le\max(\bar H(A),C-\delta)+o(1),
$$

$$
\bar H(A)\le\max(\bar H(B),C-\delta)+o(1).
$$

$\bar H(A)=C+o(1)$、$\delta>0$ 固定なので $\bar H(B)=C+o(1)$。第二式により $B$ は十分大きな $n$ で非零です。

次に全素点を四群に分けます。[分母付きテンソルの局所比較](#prop-atx4-denominators) を規格化すれば $\bar P(Y)\le\bar H(Y)+r_w(Y)$ です。

- $w\in\mathcal T$ では $|c_v|_w\le e^{-Rn}$ なので $r_w(c_vL_v)\le F_0-\lambda R$。従って $\bar P(c_vL_v)\le C-\delta+F_0-\lambda R+o(1)\le P_t(T)$ が十分大きい $n$ で成立します。$\bar P(A)\le P_t(T)+o(1)$ と和の上界から $\bar P(B)\le P_t(T)+o(1)$。
- $w\in\mathcal B$ では $B=(A-L_w)+\sum_v(\mathbf1_{\{v=w\}}-c_v)L_v$。誤差項の $r_w$ は $F_0-\lambda R<G_w$ です。従って $r_w(B)\le G_w+\delta\sum_i m_{w,i}+o(1)$。
- 補助素数の上の素点では $D$ が単元なので $L_v$ は局所的に整です。$z_v$ も整で、分母 $m$ の寄与は $\delta/2$ 以下。従って $\bar P(c_vL_v)\le C-\delta/2+o(1)$。また $\bar P(A)\le P_t(T)+o(1)\le C+o(1)$ なので $\bar P(B)\le C+o(1)$。
- 残りの素点では $B$ が局所的に整です。従って $\bar P(B)\le\bar H(B)$。これらの素点では損失は非負です。

**大域比較と極限の順序。** [分母付きテンソルの大域比較](#prop-atx4-denominators) を $B$ に適用して $n$ で割ると

$$
\sum_{w\nmid\infty}n_w\mathbb E_w
[\bar H(B)-\bar P(B)]
\le\sum_{w\mid\infty} n_w r_w(B).
$$

共通シフト $t\cdot\alpha$ は差で消えています。有限の変形素点の損失は $-r_w(B)$ 以上なので、それらを右辺に移すと残りの全有限素点の損失和は $\sum_{w\in\mathcal B}n_w r_w(B)$ 以下です。$\mathcal B\cup\mathcal T$ の外では、補助素数以外の損失は非負です。補助素数は $n$ と独立に固定されており、上の一様誤差からその損失和の下界は $-o(1)$ です。

よって $\mathcal T$ に絞り、まず $n\to\infty$ を取れば

$$
\sum_{w\in\mathcal T} n_w\mathbb E_w[C-P_t(T)]
\le \sum_{w\in\mathcal B}n_w
(G_w+\delta\sum_i m_{w,i}).
$$

ここで $\delta\downarrow0$ とします。補助素数集合や $R$ は固定した $\delta,\mathcal T$ ごとに選ぶので、$n$ の極限を先に取っています。その後で $\mathcal T$ を全ての残りの素点へ広げます。$C-P_t(T)\ge0$ なので有限部分和から全和へ移れます。$\mathcal B$ を無限素点だけ、$S=T$、鎖を空、$\rho=0$ とすれば $G_v=\lambda M$、無限素点の重み和は1なので単位円の場合の主張も得られます。
<!-- proof-end -->

## 6. 一次損失に接続する

単位円上のノルムが全埋め込みで $e^M$ 以下だとします。$T,t$ と各素数の尺度1の標本（素点と汎関数）を固定します。動かすのは尺度 $\lambda$ だけです。各固定係数の $P_\lambda$ は [尺度の一次損失](../ATX2/index.md#cor-atx2-first-loss) の証明と同じ透視変換の凸性を持つので、係数の有限最大 $f_n(P_\lambda,t;T)$ も凸です。Gauss拡張の極限で $(P_\lambda)_t(T)$ は凸、$L(\lambda)=C-(P_\lambda)_t(T)$ は非負凹関数となります。

$0<\epsilon<a<b$ に対して $a=(1-\theta)\epsilon+\theta b$、$\theta=(a-\epsilon)/(b-\epsilon)$ です。凹性と $L(\epsilon)\ge0$ から

$$
L(a)\ge(1-\theta)L(\epsilon)+\theta L(b)\ge\frac{a-\epsilon}{b-\epsilon}L(b).
$$

$\epsilon\downarrow0$ から $L(a)/a\ge L(b)/b$ で、$\lambda\downarrow0$ の極限が存在します。定理の単位円の上界を $\lambda$ で割り、$\lambda=1/j$ の非負増加列に [単調収束定理](../../../解析系/F0/F0-00D2B/index.md#ref-limit-integral-exchange) を適用します。有限素数集合で極限を取った後に全素数へ広げれば

$$
\sum_p \mathbb E_{\mu_p}
\left[\lim_{\lambda\downarrow0}
\frac{C-(P_\lambda)_t(T)}{\lambda}\right]\le M.
$$

固定した $T,t$ について各素数で極限はほとんど確実に有限です。有限個の割当てを既に異なる基底添字で区別したテンソルでは、さらに割当ての値を別の脚へ記録しても非零係数の多重集合は変わりません。最大ノルムもFrobeniusノルムも変わらず、比較式中の $C-P_t(T)$ と $C_i-C$ は全ての値から同じ参照値を引いても不変です。次講ではこの性質を使って計算の記録を作り、この不等式を有限切断へ適用します。

## 7. 演習

<a id="ex-atx4-a01"></a>

### ATX4-A01

- Level: A

**問題**

$K=\mathbb Q$、一地点の $Y=(1/6,2/3)$ に対して有限素点2,3の $P(Y)$、大域損失和を求めてください。尺度は1とします。

<!-- solution-start -->
**詳細解答**

一地点で $H(Y)=0$、局所値は最大ノルムの対数です。2進では $|1/6|_2=2,|2/3|_2=1/2$ から $P_2=\ln2$。3進では両方3なので $P_3=\ln3$。$p\ne2,3$ では両成分が単元なので値0です。従って大域損失は $-\ln6$。無限ノルムは $\sqrt{1+16}/6=\sqrt{17}/6$、$-\ln6\le\ln(\sqrt{17}/6)$ で [大域比較](#prop-atx4-denominators) を確認できます。
<!-- solution-end -->

<a id="ex-atx4-a02"></a>

### ATX4-A02

- Level: A

**問題**

距離1に $T(X)=\operatorname{diag}(1,X^2)$ を置き、$t=\ln2$ の重み付き幾何値と単位円ノルム上界を求めてください。

<!-- solution-start -->
**詳細解答**

定数1の幾何値は0、$X^2$ の値は $-2\ln2$。直和則で $C=\ln(1+1/4)=\ln(5/4)$。$|X|=1$ ではFrobeniusノルム $\sqrt{1+|X|^4}=\sqrt2$、$M=(\ln2)/2$。従って [高さ不等式](#thm-atx4-height-cuts) の損失和上界は $\lambda(\ln2)/2$。
<!-- solution-end -->

<a id="ex-atx4-a03"></a>

### ATX4-A03

- Level: A

**問題**

第3節の二変数の例で $n=5$ とします。指数範囲 $a,b\ge0,\ a+b\le5$ について、捨てる指数数と残る指数数を求めてください。

<!-- solution-start -->
**詳細解答**

全指数数は $6+5+4+3+2+1=21$。$a\le1$ の行では $6+5=11$ 個。残りで $b\le1$ の項は $a=2,3,4$ で各2個、$a=5$ で1個、計7個。捨てる指数は18個、残り3個です。残る組は $(2,2),(2,3),(3,2)$。行と列の共通部分を再度数えていません。
<!-- solution-end -->

<a id="ex-atx4-a04"></a>

### ATX4-A04

- Level: A

**問題**

一変数多項式 $S=3+2U$ を2進絶対値で測ります。$\rho=\ln2$ に対し有限素点の係数条件を満たす最小の $M$ を求めてください。

<!-- solution-start -->
**詳細解答**

[変形データ](#def-atx4-deformation) の条件を対数にすると $M\ge\ln|S_e|_2+\rho e$。定数係数3では $0$、一次係数2では $-\ln2+\ln2=0$。従って最小値は0です。$S^2=9+12U+4U^2$ では重み付き係数対数は $0,-2\ln2+\ln2=-\ln2,-2\ln2+2\ln2=0$。冪でも上界 $2M=0$ が保たれます。
<!-- solution-end -->

<a id="ex-atx4-b01"></a>

### ATX4-B01

- Level: B

**問題**

$K=\mathbb Q$、$S=\operatorname{diag}(1,U)$、距離1、$d=1$、$\lambda=m_1=1$、$w_1=\ln3$、状態は変数保持とします。無限素点の最小半径で $G_v$ を求め、$G_v\ge0$ を確認してください。

<!-- solution-start -->
**詳細解答**

[変形データ](#def-atx4-deformation) の半径条件は $\rho\ge\ln1+\ln3=\ln3$。最小半径では $M=\ln\sqrt{10}$。$C=\ln2,C_1=\ln(1+1/3)=\ln(4/3)$。寄与は $G_v=\ln(\sqrt{10}\cdot2/3)$。$10\cdot4/9=40/9>1$ なので正です。$U$ は特殊化後の係数1と異なる値を持ち、円上のノルムとの両方を変化させます。
<!-- solution-end -->

<a id="ex-atx4-b02"></a>

### ATX4-B02

- Level: B

**問題**

[分母分散付き同時近似](#lem-atx4-approximation) の構成で $\lambda=1,\delta=1,R=1,C_0=3$、避ける素数を3とします。補助素数の必要個数の十分条件を求め、各素数の指数上界と全分母の成長を示してください。

<!-- solution-start -->
**詳細解答**

$|\mathcal P|/2>1+\ln3$ が十分条件です。$\ln3\approx1.099$ なので $|\mathcal P|=5$ で $5/2>1+\ln3$。例えば $2,5,7,11,13$ を使えます。$p$ の指数は $\lfloor n/(2\ln p)\rfloor$、従って $(1/n)\ln|1/m|_p\le1/2$。また各床関数と元の数の差は1未満なので $\ln m/n\to5/2$。縮小格子の幅の対数成長率は $\ln3-5/2<-1$。これで固定した各素数の負担を抑えつつ全分母を大きくできます。
<!-- solution-end -->

<a id="ex-atx4-b03"></a>

### ATX4-B03

- Level: B

**問題**

切断の余裕が $\delta=0$ では、幾何値を保ったまま除去できるとは限らないことを一地点・定数テンソルで示してください。

<!-- solution-start -->
**詳細解答**

自明付値で一地点の非零スカラー値は0です。$A=1,L=1$ なら $H(A)=H(L)=0$。しかし $B=A-L=0$ となり $H(B)=-\infty$。全ての冪の規格化を $\alpha=0$ で行っても同じです。$\delta>0$ なら $\bar H(L)\le C-\delta+o(1)$ と $\bar H(A)=C+o(1)$ は十分大きい $n$ で等しくなれず、このような完全な相殺は二方向の和の上界から排除されます。
<!-- solution-end -->

<a id="ex-atx4-c01"></a>

### ATX4-C01

- Level: C

**問題**

距離1の二地点の $T(X)=\operatorname{diag}(1,2X)$、$K=\mathbb Q$、$t=0$ を取ります。各素数での局所損失、尺度の一次損失、単位円ノルムによる大域上界を求めてください。

<!-- solution-start -->
**詳細解答**

[Gauss拡張のスカラー則](../ATX3/index.md#def-atx3-extension) と直和則から $C=\ln2$、$(P_\lambda)_t(T)=\ln(1+|2|_p^\lambda)$。$p\ne2$ では $|2|_p=1$ で損失0。$p=2$ では $L(\lambda)=\ln2-\ln(1+e^{-\lambda\ln2})$。この式を $\lambda=0$ に連続に延長すると $L(0)=0$ です。$p=2$ と $T,t$ を固定し、$\lambda$ のみで微分します。$L'(\lambda)=dL/d\lambda$ と書けば、対数の微分と連鎖律から

$$
L'(\lambda)=-\frac{1}{1+e^{-\lambda\ln2}}\frac{d}{d\lambda}e^{-\lambda\ln2}=\frac{(\ln2)e^{-\lambda\ln2}}{1+e^{-\lambda\ln2}}.
$$

$\lambda\ge0$ では $e^{-\lambda\ln2}\le1$ なので $0\le L'(\lambda)\le(\ln2)/2$ です。従って一次損失は $\lim_{\lambda\downarrow0}L(\lambda)/\lambda=(\ln2)/2$。単位円では $\|T\|_{\rm F}=\sqrt{1+4}=\sqrt5$、$M=(\ln5)/2$。一次損失和は $(\ln2)/2\le M$、有限尺度でも $L(\lambda)-L(0)=\int_0^\lambda L'(s)\,ds$（$s$ は尺度を表す積分変数）なので

$$
L(\lambda)\le\lambda(\ln2)/2\le\lambda M.
$$

同じ重みを各素点に用い、他の素数の寄与が0であるため全素点の和まで直接確認できています。
<!-- solution-end -->
