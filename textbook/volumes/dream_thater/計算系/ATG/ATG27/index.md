# ATG27 多項式証明書とdyadic近似・跡乗数：非零性と分母を追跡

[全有限次元のmodular平坦空間の存在](../ATG26/index.md#thm-atg26-all-flats) により平面の二誤差評価を使えるようになりました。数体の各埋め込みから集めたテンソルは、まだ二進有理数の格子上にあるとは限りません。しかも単に成分を丸めると価格の上界を失います。ここでは価格の上界を全てのパラメータ値で保証し、分母を短くしてから跡に掛ける数を選びます。

一次資料：[Arithmetic tensor geometry, §16.1–16.2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5556-L5915)。対数は底2。

$J\to\infty$ とし、$\mathrm{poly}$ は固定データに依存してよい $J$ の多項式上界です。$J^{-\omega(1)}$ は任意固定 $a>0$ に対して $O(J^{-a})$ となる誤差を表します。

$P$ は任意固定 $a>0$ に対して $P/J^a\to\infty$ を満たし、$\log P\le\mathrm{poly}$ とします。

## 1. パラメータを変えても価格を保つ

地点集合 $S$ と各地点の有限次元複素ベクトル空間・基底を固定し、[平面スペクトル価格の上限](../ATG3/index.md#def-atg3-envelope) $\mathcal P(T)=\sup_{H\in\mathscr H}H(T)$ を使います。$\mathscr H$ は複素数体上で平面全体に定義された整合的な価格系の非空な族です。ここでのテンソル積は同じ地点の脚をまとめる積なので、冪を取っても $S$ は変わりません。[整合的スペクトル価格系](../../MMX/MMX9/index.md#def-mmx9-compatible) の各価格は、[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules) によりテンソル積に対して加法的、局所制限に対して単調です。従って $\mathcal P(A\otimes B)\le\mathcal P(A)+\mathcal P(B)$、同一テンソルの冪では $\mathcal P(A^{\otimes n})=n\mathcal P(A)$ です。非零スカラー倍は可逆な局所制限なので価格を変えません。零テンソルの価格は $-\infty$ とします。

[平坦空間の共有ラベル公式](../../MMX/MMX9/index.md#thm-mmx9-flat-law) から、[共通ラベルテンソルとwire](../../MMX/MMX8/index.md#def-mmx8-shared-label) を掛け合わせた $X=\bigotimes_j D_{R_j}(d_j)$（$R_j$ は共有する地点の集合、$d_j\ge1$ はラベル数、$S=\bigcup_jR_j$。ここで $D_{R_j}(d_j)$ は MMX8 の $\Delta_{R_j}(d_j)$ と同じテンソルです） の価格は

$$
w=\mathcal P(X)=\sum_j\Delta(R_j)\log d_j .
$$

ここで $\Delta$ は [Gaussian正規化平均幅](../../MMX/MMX9/index.md#def-mmx9-mean-width) です。以下 $X$ は非空の共有ラベル積、$1\le\Delta(S)\le3$、零成分も含む全成分数 $D_X$ は $\log D_X\le\mathrm{poly}$ とします。平面では直径は幅以下です（任意の二点を含む集合の幅はその二点の幅以上で、二点の幅は距離です）。

[和の平面価格上界](../ATG3/index.md#thm-atg3-sum) を、同形状の $V_j$ を直和して各地点でブロックを加算する局所制限から、対数を取る前の直和の加法性を使って強めます。各価格系 $H$ について

$$
2^{H(\sum_j V_j)/\Delta(S)}\le\sum_j2^{H(V_j)/\Delta(S)}
$$

なので、各項を共通上界で置き換えてから $H$ にわたる上限を取ると

$$
\mathcal P\left(\sum_{j=1}^m V_j\right)
\le\Delta(S)\log\sum_{j=1}^m2^{\mathcal P(V_j)/\Delta(S)}
\le\max_j\mathcal P(V_j)+3\log m
$$

となります。全て零なら左辺も $-\infty$ です。

近似値の一つだけに価格上界が分かっていても、丸めた値には適用できません。局所写像の成分などを変数として、整数係数の多項式でテンソルを記述し、どの値を代入しても同じ価格上界を保つようにします。多項式テンソルとは、固定した積基底における各成分が同じ有限個の変数の多項式であるテンソルです。全次数は一つの単項式に現れる指数の和の最大値、係数絶対値和はその成分の全単項式の係数の絶対値の総和です。

<a id="def-atg27-certificate"></a>

<!-- formal-statement-start -->
> **定義（多項式証明書）**
>
> 複素テンソル $V$ の上界 $u$ の多項式証明書とは、同形状の整数係数多項式テンソル $\Phi$ と複素パラメータ列 $z$ の組で、

$$
V=\Phi(z),\qquad
\mathcal P(\Phi(z'))\le u\quad(\forall z')
$$

> を満たすものをいう。ここで $z'$ は任意の複素代入である。
>
> 各成分の全次数そのもの、および係数絶対値和に1を足した数の対数は、それぞれ $\mathrm{poly}$ 以下、与えた代入の各パラメータは $\log^+|z_i|\le2^{\mathrm{poly}}$ とする。ここで $\log^+x=\log\max(1,x)$。一つの適用内ではこれらの上界は一様とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atg27-certificate -->
**定義の確認**：

二地点を距離1に置き、両地点の空間を $\mathbb C^2$ とします。標準基底をそれぞれ $e_1,e_2$ と $f_1,f_2$ とすれば、テンソル $\sum_{i,j}m_{ij}e_i\otimes f_j$ の係数を行列 $(m_{ij})$ に並べられます。単純テンソル $u\otimes v$ の成分は $u_i v_j$ なので行列は外積 $uv^\top$ になります。ここでは行列

$$
\Phi(a,b)=\begin{pmatrix}a&ab\\1&b\end{pmatrix}
=(a,1)^\top(1,b)
$$

を考えます。両ベクトルは任意の複素代入でそれぞれ成分1を持つので非零です。従って外積は常に非零の単純テンソル（階数1）です。[配線網と階数分解の価格評価](../../MMX/MMX8/index.md#thm-mmx8-network-rank) から価格は0以下で、非零成分を取り出す局所制限から0以上です。これが全代入での価格上界を保証します。

例えば $a=3/8,b=i$ を代入すると成分は $3/8,3i/8,1,i$ です。全次数は高々2、各成分の係数絶対値和は1（従って1を足した数の対数も1）、両パラメータの正の対数は0です。従って $u=0$ の条件を全て満たします。

これに対し $\operatorname{diag}(1,z)$ は $z=0$ で階数1でも、$z=1$ では二値wireになり価格1です。代入一点での価格だけでは上界0の証明書になりません。
<!-- definition-example-end -->

配線網を使う場合には局所写像の全成分を変数にして [配線網と階数分解の価格評価](../../MMX/MMX8/index.md#thm-mmx8-network-rank) を適用します。wireの長さ $\ell_e$ と次元 $d_e$ の積算 $\sum_e\ell_e\log d_e$ は変数値に依存しません。次数・係数絶対値和・指定代入の大きさは別に点検します。非零の単純テンソルの価格が0であるのは、全地点が1次元の積から局所制限で得られ、逆に非零の成分を一つずつ取り出せるためです。

## 2. Laurent多項式の最低次項を取り出す

負の指数を許す有限和 $\sum_{j=a}^b A_j z^j$ を考えます。$z\ne0$ で評価し、最初の非零係数を取り出すために冪と補間を組み合わせます。

<a id="lem-atg27-laurent"></a>

<!-- formal-statement-start -->
> **補題（Laurent族の最低次係数の価格）**
>
> 非零のLaurent多項式テンソル $V(z)=\sum_{j=a}^{b}V_jz^j$ で $V_a\ne0$ とする。全ての $z\in\mathbb C\setminus\{0\}$ で $\mathcal P(V(z))\le u$ ならば $\mathcal P(V_a)\le u$ である。
<!-- formal-statement-end -->

### 証明の見取り図

最低次係数の冪を補間で回収し、評価点数の対数を冪指数で割ります。

<!-- proof-start -->
### 証明

$D=b-a$ とおくと $z^{-a}V(z)$ は定数項 $V_a$ を持つ次数 $D$ 以下の多項式です。その $n$ 冪（テンソル積）の次数は高々 $nD$、定数項は $V_a^{\otimes n}$ です。相異なる非零点 $z_0,\dots,z_{nD}$ を選ぶと、Lagrange補間の基底 $\prod_{j\ne i}(z-z_j)/(z_i-z_j)$ を $z=0$ で評価した係数により定数項を各評価値の線形結合にできます。各評価の価格は非零スカラー不変性と冪の加法性により高々 $nu$。和の評価から

$$
n\mathcal P(V_a)\le nu+\Delta(S)\log(nD+1).
$$

$n$ で割り、族を固定して $n\to\infty$ とすると右辺第二項が0になります。
<!-- proof-end -->

例として $V(z)=z^{-1}A+B$ では $zV(z)=A+zB$。$z=1,2$ の値から $A=2(zV(z))|_{z=1}-(zV(z))|_{z=2}$ を回収できます。一般にはこの操作を冪の後に行うことで加算の価格を一コピー当たり消します。

## 3. 二進分母を短くする

$g$ は $1/\mathrm{poly}\le g=o(1)$ を満たす正数とします。$q=\lfloor P^{1/10}\rfloor$、任意固定正整数 $B$ について $t=\lceil J^B\rceil$ と置きます。価格不足 $g$ を冪で増幅したい一方、丸めた値の二進分母が $q$ より大きいと [跡への二誤差上界の形状版](../ATG16/index.md#thm-atg16-trace-bound) の $\beta$ が小さくなりません。

<a id="lem-atg27-obstruction"></a>

<!-- formal-statement-start -->
> **補題（多項式証明書の二誤差障壁）**
>
> 非空の共有ラベル積 $X$、その地点集合 $S$、価格 $w=\mathcal P(X)$ について

$$
1\le\Delta(S)\le3,\qquad \log D_X\le\mathrm{poly}
$$

> とする。$J\to\infty$ で $P$ は超多項式的に増大し、

$$
\log P\le\mathrm{poly},\qquad
1/\mathrm{poly}\le g=o(1)
$$

> とする。固定正整数 $B$ に対し

$$
q=\lfloor P^{1/10}\rfloor,\qquad t=\lceil J^B\rceil
$$

> とする。以下の条件を満たす分解が、上界を $B$ に関して一様に保ったまま、**任意の固定正整数 $B$ について、その $B$ に応じて十分大きい $J$ で存在する**ということはない。
>
> $X^{\otimes t}=Z+G+L$、$G\in 2^q\mathbb Z$ が成分ごとに成立し、$\|L\|_F=J^{-\omega(1)}$ とする。
>
> $m\ge1$ として

$$
Z=\sum_{j=1}^m c_j\bigotimes_{i=1}^t V_{ji},
\qquad
\log m\le tg/100+\mathrm{poly}+O(\log t)
$$

> とする。各 $V_{ji}$ は $X$ と同形状で上界 $u_{ji}$ の多項式証明書を持ち、各 $j$ で

$$
\sum_i u_{ji}\le t(w-g/2)
$$

> とする。
>
> 証明書の次数・係数の上界および項数の多項式上界は $B$ に関して一様とし、係数 $c_j$ と指定パラメータの正の対数には $(1+t)^{O(1)}2^{\mathrm{poly}}$ まで許す。その暗黙の指数も $B$ に依存しない。
<!-- formal-statement-end -->

### 証明の見取り図

実部を取る、各パラメータの二進数字を一つの変数に置く、負の指数の尾だけを捨てる、補間で価格を評価する、という順に進みます。

<!-- proof-start -->
### 証明

**実数化と精密丸め。** $X,G$ は実数なので実部を取れます。整数係数の証明書は共役代入で共役テンソルを表すので、

$$
\operatorname{Re}Z=(Z+\overline Z)/2
$$

は高々 $2m$ 項の形のままです。$c_j/2$ も独立変数にします。

成分を全てのパラメータの整数多項式とみなしたとき、その全次数 $d$ と係数絶対値和の対数 $h$ は $J,t$ の多項式で抑えられます。実際、各積では次数を足し、係数絶対値和は掛けるので対数は足し、和ではさらに $\log(2m)$ を足せばよいです。

変数の絶対値を $2^M$ 以下（$M\ge1$）とし、$s=\lceil2^{J^C}\rceil$ 桁まで実部と虚部を二進有理数に丸めます。共役対は共役のまま丸めます。変数一個の差は高々 $2^{1-s}$、丸め後も絶対値 $2^{M+1}$ 以下です。次数 $a\le d$ の単項式の差を、積の因子を一個ずつ取り替える $a$ 項に分けると $a2^{1-s}2^{(a-1)(M+1)}$ 以下。係数絶対値和 $2^h$ を掛け、成分誤差は

$$
2^{h+1-s}d\,2^{d(M+1)}
$$

以下です。全成分数は $D_X^t$ なので Frobenius 誤差にはさらに $D_X^{t/2}$ を掛けます。$M$ は $(1+t)^{O(1)}2^{\mathrm{poly}}$ 以下。$C$ を十分大きな固定整数に選べば、任意固定 $B$ について $s$ は $h+d(M+1)+t\log D_X+\log(d+1)$ を任意の多項式倍率で上回ります。この $C$ は $B$ ごとに選び直す必要がありません。従って丸め誤差は $J^{-\omega(1)}$ です。

**分母を短くする。** 丸めた数の符号付き二進展開における底2を共通変数 $z$ に置き換えます。各変数は指数が $[-s,s]$ に入るLaurent多項式で、係数は実部・虚部の数字からなるGaussian整数です。整数部も $M+1<s$ に収まります。共役の変数は係数ごとに共役にします。こうして得たテンソル $W(z)$ は $W(2)$ が丸めた実部に等しく、全指数が $[-ds,ds]$ に入ります。係数は整数です。実際、Gaussian整数係数の和で、全ての共役対を足したため係数が共役不変だからです。

以下 $[z^j]W(z)$ は Laurent 多項式の指数 $j$ の係数を成分ごとに取り出す記法です。各変数の係数絶対値和は $O(s)$。積と和の係数絶対値和を評価すると、任意の係数テンソル $W_j=[z^j]W(z)$ について

$$
\|W_j\|_F\le D_X^{t/2}2^h(O(s))^d=:A.
$$

$\log A\le(t/2)\log D_X+h+O(d\log s)$ は $J,t$ の多項式です。$b=\lceil P^{1/20}\rceil$ とし、$Z_0=\sum_{j\ge-b}2^jW_j$ と置きます。整数係数なので $Z_0\in 2^{-b}\mathbb Z$、捨てた尾は

$$
\left\|\sum_{j<-b}2^j W_j\right\|_F
\le A\sum_{j<-b}2^j=A2^{-b}=J^{-\omega(1)}.
$$

固定 $B$ で $b$ は $\log A$ を任意の多項式倍率で上回ります。よって $X^{\otimes t}=Z_0+G+L_0$、$\|L_0\|_F=J^{-\omega(1)}$ となり、$b/q=J^{-\omega(1)}$ です。

**価格を比較する。** 切断してから2を代入する操作はLaurent多項式上の線形汎関数です。$z^{ds}W(z)$ は次数 $2ds$ 以下です。[Laurent族の最低次係数の価格](#lem-atg27-laurent) の証明と同じ補間基底を使います。非零の相異なる点 $z_i$ に対応する基底を $\ell_i(z)$、切断して2を代入する線形汎関数を $\Lambda$ とすると

$$
Z_0=\sum_{i=0}^{2ds} z_i^{ds}W(z_i)\,\Lambda(z^{-ds}\ell_i(z)).
$$

従って高々 $2ds+1$ 個の評価値のスカラー線形結合です。任意の評価点で同じ証明書を別の値で評価しているだけなので、各評価は高々 $2m$ 個の価格上界 $t(w-g/2)$ の積の和。従って

$$
\mathcal P(Z_0)\le t(w-g/2)+3\log m+3\log(4ds+2).
$$

$\log(4ds+2)\le\mathrm{poly}+O(\log t)$（$C$ は固定）、項数条件を代入すると

$$
\mathcal P(Z_0)\le tw-47tg/100+\mathrm{poly}+O(\log t).
$$

一方 [ATG26の平面版](../ATG26/index.md#thm-atg26-all-flats) により [跡への二誤差上界の形状版](../ATG16/index.md#thm-atg16-trace-bound) を適用できます。$\|X^{\otimes t}\|_F\ge1$、$\alpha=\log(1+3\|L_0\|_F/\|X^{\otimes t}\|_F)$、$\beta=b/(b+q)$ は双方 $J^{-\omega(1)}$。$\operatorname{diam}(S)\log D_{X^{\otimes t}}\le3t\log D_X$ も固定 $B$ で多項式です。$\theta=1-\alpha-\beta>0$ として形状版を解くと

$$
\mathcal P(Z_0)\ge tw-
\frac{(\alpha+\beta)3t\log D_X+3\log 3}{\theta}
=tw-O(1).
$$

右辺は有限なので、これは $Z_0\ne0$ も保証します。ここでは ATG16 の $\mathcal P_2$ を複素数体上で取っており、本講の $\mathcal P$ と一致します。上側の多項式の指数を $A_0$、$g\ge J^{-a}/c$ とできる固定定数を $a,c>0$ とします。$B>A_0+a+1$ を選ぶと $tg\ge J^{B-a}/c$ が残りの損失を上回り矛盾します。先に一様な上界から $B$ を選び、その $B$ で $J\to\infty$ とする順序が重要です。あらかじめ任意に指定した小さい $B$ の分解まで排除する主張ではありません。
<!-- proof-end -->

## 4. 数体の分母と局所球

次は跡の前に掛ける数を選びます。$K$ を数体、$r=[K:\mathbb Q]$、$v$ をその素点（実・複素埋め込みに対応する無限素点、または素イデアルに対応する有限素点）とします。$K_v$ はその素点での完備化、$v_0$ は有理数体への制限、$\mathcal O_K$ は数体の整数環です。有限素点の $\mathcal O_{K_v}$ は [局所体の整数環](../../../代数系/ANF/ANF11/index.md#def-anf11-integer-ring) であり、大域の整数環と区別します。

局所絶対値は $\mathbb Q$ の標準絶対値を延長し、局所次数の比を

$$
d_v=[K_v:\mathbb Q_{v_0}]/r
$$

とします。[数体上のスカラーの対数高さ](../ATG5/index.md#def-atg5-scalar-height) と同じ重みで、無限素点の総重みは1です。

有限素点で素イデアル $\mathfrak p$ の分岐指数を $e$、剰余次数を $f$、下の有理素数を $p$ とします（[分岐指数・剰余次数](../../../代数系/ANF/ANF11/index.md#def-anf11-e-f)）。[局所拡大の次数公式](../../../代数系/ANF/ANF11/index.md#thm-anf11-ef-degree) より $d_v=ef/r$ です。

[一様化元と規格化付値](../../../代数系/ANF/ANF11/index.md#def-anf11-uniformizer-valuation) の一様化元 $\pi$ には $|\pi|_v=p^{-1/e}$ となる絶対値を使います。

整数にするため各成分に掛けられる整元をまとめたイデアルを共同分母イデアルと呼びます。共同サイズは、無限素点での最悪の大きさと有限素点での共同分母の寄与を足したものです。有限素点で分母が必要な回数を同じ係数列の中で重複して数えません。

<a id="def-atg27-joint-size"></a>

<!-- formal-statement-start -->
> **定義（係数列の共同サイズ）**
>
> 数体 $K$ の有限非空係数列 $A=(a_i)$ に対し $h_v(A)=\log\max(1,\max_i|a_i|_v)$ とし、
>
$$
\operatorname{size}(A)=\max_{v\mid\infty}h_v(A)+\sum_{v\nmid\infty}d_v h_v(A)
$$
>
> とする。共同分母イデアルは $\mathfrak a(A)=\{x\in\mathcal O_K:x a_i\in\mathcal O_K\ \text{for all }i\}$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atg27-joint-size -->
**定義の確認**：

$K=\mathbb Q$、$A=(3/4,5/6)$ なら無限素点の最大絶対値は1以下です。2進では $|3/4|_2=4, |5/6|_2=2$、3進では $|3/4|_3=1/3, |5/6|_3=3$ なので最大はそれぞれ4と3、他は高々1です。重みはいずれも1なのでサイズは $2+\log3=\log12$。$x$ が整数のとき $4\mid x$ かつ $6\mid x$ が整性の必要十分条件で、共同分母イデアルは $12\mathbb Z$ です。分母4と6を掛けて24と数える必要はありません。
<!-- definition-example-end -->

有限素点の $\operatorname{ord}_{\mathfrak p}$ は上の規格化付値で、一様化元の位数を1とします。まず

$$
n_{\mathfrak p}=\max(0,\max_{a_i\ne0}(-\operatorname{ord}_{\mathfrak p}a_i))
$$

とします（全て零なら0）。整性は全ての有限素点で位数が非負であることなので、整元 $x$ に対して全ての $xa_i$ が局所整数であることは $\operatorname{ord}_{\mathfrak p}x\ge n_{\mathfrak p}$ と同値です。よって共同分母イデアルは

$$
\mathfrak a(A)=\prod_{\mathfrak p}\mathfrak p^{n_{\mathfrak p}}
$$

です。$N\mathfrak a$ をこの [イデアルのノルム](../../../代数系/ANF/ANF4/index.md#def-anf4-ideal-norm) とし、[素イデアル冪のノルム](../../../代数系/ANF/ANF4/index.md#lem-anf4-prime-power-norm) より

$$
N\mathfrak a=\prod_{\mathfrak p}p^{f n_{\mathfrak p}}.
$$

各有限素点の寄与は

$$
d_vh_v=\frac{ef}{r}\frac{n_{\mathfrak p}}{e}\log p
=\frac{f n_{\mathfrak p}}r\log p.
$$

従って有限項は $(\log N\mathfrak a)/r$ となります。

積のサイズは各因子のサイズの和以下です。整数係数の多項式群の全次数が $D$ 以下、各係数絶対値和が $M_0\ge1$ 以下なら、無限素点で各値は $M_0 2^{Dh_v(A)}$ 以下、有限素点で[局所拡大の次数公式](../../../代数系/ANF/ANF11/index.md#thm-anf11-ef-degree) の絶対値は非Archimedes三角不等式を満たします。実際、共通の小さい位数を一様化元の冪としてくくれば、残りの和は局所整数です。整係数の局所絶対値は1以下なので、多項式の値は $2^{Dh_v(A)}$ 以下です。従って出力全体のサイズは $D\operatorname{size}(A)+\log M_0$ 以下です。

## 5. 跡乗数を局所球から選ぶ

有理数なら合同条件をまとめた等差数列の隣接間隔より長い区間には必ず候補が入ります。数体では有限素点の合同条件を一つの分数イデアルの剰余類にし、無限素点の制約を格子点探索にします。

ここで全階数格子（$\mathbb R^r$ の実基底の整数係数線形結合全体）$L\subset\mathbb R^r$ に対し、[双対格子](../../QMC/QMC3/index.md#def-qmc3-dual-lattice) の内積が整数になるという条件を一般の格子に適用します。

$$
L^*=\{y:\langle y,x\rangle\in\mathbb Z\ (\forall x\in L)\}.
$$

実際、QMC3 の格子 $L=\mathbb Z^s+\mathbb Z\,\boldsymbol z/N$ なら、標準基底との内積が整数なので $y\in\mathbb Z^s$、$\boldsymbol z/N$ との内積が整数なので $y\cdot\boldsymbol z\equiv0\pmod N$ となり、同講の定義に戻ります。$\lambda_1(L^*)$ は最短非零ベクトルの長さ、$\mu(L)=\sup_{z\in\mathbb R^r}\inf_{x\in L}\|z-x\|_2$ は被覆半径です。例えば $L=a\mathbb Z$（$a>0$）なら $L^*=a^{-1}\mathbb Z$、$\lambda_1(L^*)=1/a$、$\mu(L)=a/2$ です。

<a id="thm-atg27-banaszczyk"></a>

<!-- formal-statement-start -->
> **定理（Banaszczyk移送定理）**
>
> 全階数のEuclid格子 $L\subset\mathbb R^r$ に対して

$$
\mu(L)\lambda_1(L^*)\le r/2.
$$
<!-- formal-statement-end -->

この外部定理は W. Banaszczyk, *New bounds in some transference theorems in the geometry of numbers*, Math. Ann. 296 (1993), 625–635, (2.2) から引用します。定理自体の証明は幾何学的数論の独立した主題なので本講では扱わず、以下で適用条件と計算を示します。上の一次元格子では積が $1/2=r/2$ となります。

素点ごとに指定する閉球とは中心 $c_v\in K_v$ に対する $\{x\in K_v:|x-c_v|_v\le2^{R_v}\}$ です。有限素点で半径が値群に属するとは、ある非零元の絶対値として実現することです。無限素点では通常の実区間・複素円板になります。

<a id="lem-atg27-cover"></a>

<!-- formal-statement-start -->
> **補題（局所球の同時被覆）**
>
> 数体 $K$ の各素点 $v$ に半径 $2^{R_v}$ の閉球を一つずつ指定する。有限素点の半径は値群に属し、ほとんど全ての有限素点で球は $\mathcal O_{K_v}$ とする。$\mathrm{disc}(K)$ を数体の判別式とし、
>
$$
\sum_v d_vR_v\ge\log(r|\mathrm{disc}(K)|^{1/r})
$$
>
> ならば全ての球に同時に属する $x\in K$ が存在する。
<!-- formal-statement-end -->

### 証明の見取り図

有限球が定める格子を無限素点の半径で縮尺し、双対格子の最短非零ベクトルが長いことから [Banaszczyk移送定理](#thm-atg27-banaszczyk) を適用して元の格子の被覆半径を抑えます。

<!-- proof-start -->
### 証明

有限球の半径を $2^{R_v}=p^{-n_v/e_v}$ と表したときの指数 $n_v$ は整数（負でもよい）です。規格化付値による条件 $\operatorname{ord}_{\mathfrak p_v}(x-c_v)\ge n_v$ から、[一様化元と規格化付値](../../../代数系/ANF/ANF11/index.md#def-anf11-uniformizer-valuation) により有限球は

$$
c_v+\mathfrak p_v^{n_v}\mathcal O_{K_v},
\qquad 2^{R_v}=p^{-n_v/e_v}
$$

と書けます。共通の非零整数 $m_0$ で各球を掛け、全ての有限素点で中心が局所整数、指数が非負になるようにします。

非零の指数を持つ有限個の素イデアル冪は互いに素です。異なる極大イデアルから $a+b=1$ となる元を取れば、$(a+b)^{n+m-1}=1$ の各項が一方の冪イデアルに入るからです。[中国剰余定理：二つのイデアル](../../../代数系/RNG/RNG2/index.md#thm-rng2-crt-two) を有限個に反復して使います。局所中心は有限商の元で指定できます。局所化で加えた分母は $\mathfrak p^n$ を法として可逆で、完備化でも局所化の像が稠密なので、剰余類は既に $\mathcal O_K/\mathfrak p^n$ の元で表せます。従って整元 $a$ を同時に選べます。

$c=a/m_0$ とすると元の有限球に入ります。[Dedekind整域の素イデアル分解](../../../代数系/ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization) により、元の尺度に戻した解全体は $c+\mathfrak b$ です。ここで

$$
\mathfrak b=\prod_{v\nmid\infty}\mathfrak p_v^{n_v}.
$$

分数イデアルのノルムは素イデアル冪の積として負指数にも拡張でき、

$$
N\mathfrak b=\prod_{v\nmid\infty}p^{f_v n_v}
=2^{-r\sum_{v\nmid\infty}d_vR_v}.
$$

無限球の中心から $c$ の各像を引きます。[Minkowski埋め込み](../../../代数系/ANF/ANF5/index.md#def-anf5-minkowski-embedding) で実座標をそのまま、複素座標は実部と虚部をそれぞれ $\sqrt2$ 倍した $\mathbb R^r$ に置きます。各無限素点の座標（複素なら二座標）を $2^{R_v}$ で割る対角変換を $D^{-1}$ とし、$\mathfrak b$ の像を変換した格子を $L$ とします。

[整数環とイデアルの共体積](../../../代数系/ANF/ANF5/index.md#thm-anf5-ideal-covolume) の格子性は分数イデアルにも非零整数倍して適用できるため、$L$ は全階数の格子です。

変換前の像を $L_0$、複素座標を共役にする実線形写像を $C$、Minkowski埋め込みを $j$ とします。

$$
\langle j(x),Cj(y)\rangle=\operatorname{Tr}(xy).
$$

具体的に複素対の寄与は $2\operatorname{Re}(\sigma(x)\sigma(y))$ です。これは [埋め込みによる跡・ノルムの公式](../../../代数系/ANF/ANF2/index.md#thm-anf2-embedding-formulas) の二つの共役の和に一致します。

$\mathfrak b$ の整数基底 $\beta_1,\ldots,\beta_r$ に関する跡行列

$$
M_{\mathfrak b}=(\operatorname{Tr}(\beta_i\beta_j))_{ij}
$$

は有理係数です。跡双線形形式は、非零 $y\in K$ に対し $x=y^{-1}$ とすれば [跡・ノルムの演算則と整性](../../../代数系/ANF/ANF2/index.md#prop-anf2-trace-norm-properties) から $\operatorname{Tr}(xy)=r\ne0$ となるため非退化です。基底展開 $y=\sum_j a_j\beta_j$ を代入すると、条件 $\operatorname{Tr}(\beta_i y)=n_i$ は

$$
\sum_j(M_{\mathfrak b})_{ij}a_j=n_i
$$

になります。従って跡双線形形式の非退化性から $M_{\mathfrak b}$ は可逆で、任意の整数列 $(n_i)$ に対して逆行列を使い

$$
\operatorname{Tr}(\beta_i y)=n_i
$$

を解いた $y\in K$ を得ます。従って $L_0^*$ の全ての元はこの形の $Cj(y)$ です。

局所体の [余異なる](../../../代数系/ANF/ANF11/index.md#def-anf11-codifferent) と同様の跡の整性を、大域の整数環と有理数体への跡で測ります。大域的な余異なるを

$$
\mathfrak D_K^{-1}=\{y\in K:\operatorname{Tr}(y\mathcal O_K)\subset\mathbb Z\}
$$

と置きます。$\operatorname{Tr}(y\mathfrak b)\subset\mathbb Z$ なら、任意の $b\in\mathfrak b$ と $a\in\mathcal O_K$ について $ab\in\mathfrak b$ なので $\operatorname{Tr}((yb)a)\in\mathbb Z$、つまり $yb\in\mathfrak D_K^{-1}$ です。逆向きは $a=1$ とすれば成立します。

[非零分数イデアルの可逆性](../../../代数系/ANF/ANF3/index.md#prop-anf3-invertible-ideals) により $y\in\mathfrak b^{-1}\mathfrak D_K^{-1}$ と同値です。

整数基底の跡行列 $M$ の行列式は [数体の判別式](../../../代数系/ANF/ANF2/index.md#def-anf2-field-discriminant) です。余異なるの座標列 $a$ は $Ma\in\mathbb Z^r$ と同値なので、その基底の座標行列は $M^{-1}$ です。$\mathcal O_K$ の基底を座標の単位とした相対共体積は $|\det M|^{-1}$ となります。従って $N\mathfrak D_K=|\mathrm{disc}(K)|$ です。

$L=D^{-1}L_0$ なので、$\langle D^{-1}x,y\rangle=\langle x,D^{-1}y\rangle$ から $L^*=DL_0^*$ です。任意の非零 $y\in\mathfrak b^{-1}\mathfrak D_K^{-1}$ は $(y)\subset\mathfrak b^{-1}\mathfrak D_K^{-1}$ より、イデアルの包含と相対共体積の大小（必要なら両方に同じ整数を掛けて整イデアルにする）を比べます。主イデアルの相対共体積は、乗法写像 $x\mapsto yx$ の有理行列の行列式の絶対値です。[跡とノルム](../../../代数系/ANF/ANF2/index.md#def-anf2-field-norm) の定義によってこれは体ノルムの絶対値なので

$$
|N_{K/\mathbb Q}y|\ge (N\mathfrak b\,|\mathrm{disc}(K)|)^{-1}.
$$

実埋め込みでは一回、複素埋め込みでは二回数えた $r$ 個の $2^{R_v}|\sigma(y)|$ の二乗の相加相乗平均不等式と [埋め込みによる跡・ノルムの公式](../../../代数系/ANF/ANF2/index.md#thm-anf2-embedding-formulas) により、対応する双対ベクトルの長さは

$$
\begin{aligned}
\|D\,Cj(y)\|_2
&\ge\sqrt r\left(\prod_{\sigma}2^{R_{v(\sigma)}}|\sigma(y)|\right)^{1/r}\\
&\ge\sqrt r\,\frac{2^{\sum_{v\mid\infty}d_vR_v}}{(N\mathfrak b\,|\mathrm{disc}(K)|)^{1/r}}\\
&=\sqrt r\,\frac{2^{\sum_v d_vR_v}}{|\mathrm{disc}(K)|^{1/r}}.
\end{aligned}
$$

ここで $j(y)$ は上で定めた実座標表示です。$C$ は複素座標の虚部の符号だけを変え、$D$ と可換なので、二乗ノルムは

$$
\|DCj(y)\|_2^2=\sum_{\sigma}2^{2R_{v(\sigma)}}|\sigma(y)|^2
$$

になります。仮定を代入すると最短ベクトルの長さは

$$
\lambda_1(L^*)\ge r^{3/2}\ge r.
$$

[Banaszczyk移送定理](#thm-atg27-banaszczyk) から

$$
\mu(L)\le\frac{r}{2r^{3/2}}\le\frac12.
$$

縮尺した中心の Euclid 距離1以内に格子点があり、実座標の差は1以下、複素座標の差の絶対値は $1/\sqrt2$ 以下です。縮尺を戻せば各無限球の半径以内で、$c$ を戻せば有限球にも属します。
<!-- proof-end -->

$K=\mathbb Q$ で有限条件を $x\equiv1\pmod 8$、他の素数では整数とすると半径の対数和は $-3$。無限球の半径8なら和は0、$r=|\mathrm{disc}(K)|=1$ なので条件を満たします。中心20なら候補17または25があり、距離は3または5です。次講では中心1または $1/2$ の非常に小さな球と、別の埋め込みの大きな球を組み合わせます。

## 6. 演習

<a id="ex-atg27-a01"></a>

### ATG27-A01

- Level: A

$\Phi(a,b)=(a,1)^\top(1,b)$ で $a=1/2,b=-3$ の値、階数、次数、係数絶対値和を求め、上界0の多項式証明書か判定してください。

<!-- solution-start -->
値は

$$
\begin{pmatrix}1/2&-3/2\\1&-3\end{pmatrix}.
$$

二列目は一列目の $-3$ 倍で一列目は非零なので階数1です。任意の代入でも外積の両ベクトルは非零なので、[多項式証明書](#def-atg27-certificate) の定義例と同じ局所制限の理由により単純テンソルの価格0です。次数は最大2、各成分の係数絶対値和は1、指定代入の正の対数は最大 $\log3$。従って係数絶対値和に1を足した数の対数は1で、全ての条件を満たします。
<!-- solution-end -->

<a id="ex-atg27-a02"></a>

### ATG27-A02

- Level: A

$W(z)=3z^{-3}-z^{-1}+2$ を $z=2$ で評価し、指数 $-1$ 未満を除いた値と誤差を求めてください。

<!-- solution-start -->
$W(2)=3/8-1/2+2=15/8$。切断値は $-1/2+2=3/2$、分母指数1。差は $15/8-12/8=3/8$ です。係数の最大絶対値3を用いた尾の上界 $3\cdot2^{-1}=3/2$ 以下です。
<!-- solution-end -->

<a id="ex-atg27-a03"></a>

### ATG27-A03

- Level: A

$A=(5/12,7/18)$ の共同分母イデアルと共同サイズを計算してください。

<!-- solution-start -->
分母は既約で $12=2^2 3$、$18=2\cdot3^2$。2進最大絶対値は4、3進最大絶対値は9、他は1以下です。実絶対値も1以下なのでサイズは $2+\log9=\log36$、共同分母イデアルは $36\mathbb Z$ です。
<!-- solution-end -->

<a id="ex-atg27-a04"></a>

### ATG27-A04

- Level: A

$K=\mathbb Q$ で $x\equiv2\bmod 9$、他の有限素点では整数とします。無限球の半径9、中心 $24$ のとき被覆の条件と候補を確認してください。

<!-- solution-start -->
3進半径 $1/9$ の対数は $-\log9$、実半径9の対数は $\log9$。和0は $r=1$、判別式1の場合の閾値0に等しいです。$x=2+9\cdot2=20$ は全有限条件を満たし、$|20-24|=4\le9$。
<!-- solution-end -->

<a id="ex-atg27-b01"></a>

### ATG27-B01

- Level: B

$V(z)=z^{-2}A+z^{-1}B+C$、$A\ne0$ とします。$z^2V(z)$ の1,2,3での値から $A$ を取り出し、$n$ 冪の価格損失を見積もってください。

<!-- solution-start -->
$F(z)=A+zB+z^2C$ とおくと $3F(1)-3F(2)+F(3)$ の各係数は $3-3+1=1$、$3-6+3=0$、$3-12+9=0$ なので $A$ です。$F(z)^{\otimes n}$ の次数は $2n$ 以下、定数項は $A^{\otimes n}$。上界 $u$ が全非零点で成立すれば [Laurent族の最低次係数の価格](#lem-atg27-laurent) の補間と同様に $n\mathcal P(A)\le nu+\Delta(S)\log(2n+1)$。$n$ で割ると余分な費用は0へ収束します。
<!-- solution-end -->

<a id="ex-atg27-b02"></a>

### ATG27-B02

- Level: B

$F(x,y)=3x^2y-2y$ とし、$|x|,|y|\le2$、丸め後も絶対値3以下、各変数の誤差が $\delta$ 以下とします。$F$ の差の上界を導いてください。

<!-- solution-start -->
積の差は $x'^2y'-x^2y=(x'-x)x'y'+x(x'-x)y'+x^2(y'-y)$ です。三項はそれぞれ $9\delta,6\delta,4\delta$ 以下、従って $|F(x',y')-F(x,y)|\le3(9+6+4)\delta+2\delta=59\delta$。次数3と係数絶対値和5だけから得る粗い上界 $5\cdot3\cdot3^2\delta=135\delta$ も成立します。
<!-- solution-end -->

<a id="ex-atg27-b03"></a>

### ATG27-B03

- Level: B

$K=\mathbb Q(i)$、有限条件が $x\in2\mathbb Z[i]$ の場合、無限球の半径16で被覆条件を確認してください。中心 $1+i$ の場合の候補も示してください。

<!-- solution-start -->
$r=2$、判別式 $-4$、閾値 $\log(2\sqrt4)=2$。イデアル $(2)$ のノルムは4なので有限対数和は $-(\log4)/2=-1$。複素素点の重み1、無限対数半径4なので合計3、閾値2以上です。$x=0$ は有限条件を満たし $|0-(1+i)|=\sqrt2\le16$。複素素点を重み1/2と数えると誤ります。
<!-- solution-end -->

<a id="ex-atg27-c01"></a>

### ATG27-C01

- Level: C

二誤差障壁で $g=J^{-2}$、上側の追加多項式が $O(J^5)$、$B=8$ とします。分母切断後の $\alpha+\beta=O(J^{-20})$、$\log D_X=O(J^3)$ として上界と下界の矛盾を示してください。

<!-- solution-start -->
$t=\lceil J^8\rceil$ なので $tg\ge J^6$。補題の上側は $tw-(47/100)tg+O(J^5)+O(\log t)$。他方形状項は $(\alpha+\beta)3t\log D_X=O(J^{-20+8+3})=O(J^{-9})$、$\theta=1-O(J^{-20})$。従って [跡への二誤差上界の形状版](../ATG16/index.md#thm-atg16-trace-bound) の下側は $tw-O(1)$。合わせて $(47/100)J^6\le O(J^5)+O(\log J)+O(1)$ を得ますが $J^6$ で割ると右辺は0へ収束し矛盾します。$B=5$ では不足量 $J^3$ が追加損失 $O(J^5)$ より小さいため、この議論では矛盾を保証できません。
<!-- solution-end -->

## 7. 次講へ

二進分母の障壁と局所球の同時選択を組み合わせ、共役の寄与を抑えた跡からArchimedes移送定理を証明します。
