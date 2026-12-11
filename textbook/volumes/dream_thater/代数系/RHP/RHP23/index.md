# RHP23 固有射影と合同欠陥

<!-- definition-example-audit: strict -->

## 1. 体の上で分けられても整数の上では分けられない

前講の[正規化局所和の恒等式](../RHP22/index.md#prop-rhp22-local-sums)では素点ごとの分母を大域的な対数の単位に直した。今回は捻り型の素点で、周期写像が見る固有成分と整数格子とのずれを測る。Adriazola の再構成原稿 §17.1, 17.5 の議論を、まず局所線形代数として再現する。

以下 $O$ は完備離散付値環、$K$ はその分数体、$\varpi$ は一様化元（極大イデアルの生成元）、$k=O/\varpi O$ は剰余体とする。

付値 $v$ は $v(\varpi)=1$ と正規化し $v(0)=+\infty$ とする。$K$ は標数0、$k$ は素数 $l$ を標数とする。

$e=v(l)>0$ と置く。非零整数 $A$ に対し $v_l(A)$ は通常の $l$ 進付値（$l$ の素因数指数）であり、$v(A)=e v_l(A)$ である。

格子とは有限次元 $K$ 空間を張る有限自由 $O$ 部分加群をいう。有限長の $O$ 加群 $N$ の長さを $\operatorname{len}_O N$ と書く。

これは単純商 $k$ の個数であり、[切断余長の層表示](../RHP15/index.md#prop-rhp15-length-layers)のように一様化元の冪による層を数えて計算できる。

長さは [短完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-short-exact) に対して加法的である。実際、$0\to N'\to N\to N''\to0$ で、$N'$ の組成列と $N''$ の組成列の逆像をつなげると $N$ の組成列になる。従って

$$
\operatorname{len}_O N=\operatorname{len}_O N'+\operatorname{len}_O N''.
$$

特に $O/\varpi^hO$ の組成列は一様化元の冪で作れ、各非零の連続商は $k$ なので長さは $h$ である。$k$ が無限でもこの議論は成り立つ。数体上の有限商の場合は [有限商の指数と局所長さ](../RHP18/index.md#prop-rhp18-index-length) と対応する。

例として $O=\mathbb Z_5$、$V=K^2$ を取り、座標基底を $u_1,u_2$ とする。格子

$$
M=O(u_1+u_2)+O\,5u_2
$$

の元を座標表示すると $(a,a+5c)$（$a,c\in O$）となる。逆に $(a,b)$ が $b-a\in5O$ を満たせば $c=(b-a)/5\in O$ とおける。二つの生成元は $K$ 上で一次独立（係数比較で $a=c=0$）で $K^2$ を張るため、これは格子であり、座標条件と生成元表示は同値である。体の上では第一座標を取り出せるが、$(1,1)$ を $(1,0)$ に移すと $0-1\notin5O$ であり格子の外へ出る。整数係数で作用する保型形式の演算子から固有成分を取り出すときにも、この問題が現れる。

## 2. 固有成分と二つの格子

有限集合 $X$ を固有値の組（同時固有系）のラベルとする。$T\subset O^X$ は対角的に作用する演算子の値を集めた $O$ 部分代数で、単位元を含む。$t(x)$ は $x$ 成分での値である。点分離とは、異なる $x,y$ に対し $t(x)\ne t(y)$ となる $t\in T$ が存在することをいう。

作用が単位的であるとは $1\in T$ が恒等写像として作用することをいう。$K\otimes_O M$ は $M$ の基底に $K$ の係数を許した空間であり、$O$ 線形作用を $K$ 線形に延長して考える。固有系 $x$ の同時固有空間とは、すべての $t\in T$ がスカラー $t(x)$ 倍として作用するベクトルの空間である。射影 $P_x$ はその空間の成分だけを取り出す線形写像で、$\operatorname{End}_O(M)$ は $M$ から自身への $O$ 線形写像全体を表す。

まず点分離だけから、分数体上では成分を分けられることを示す。整数の演算子だけで分けられるとは仮定しない。

<a id="lem-rhp23-splitting"></a>

<!-- formal-statement-start -->
> **補題（点分離からの固有射影）**
>
> $X$ を空でない有限集合、$T\subset O^X$ を点分離する単位的 $O$ 部分代数とする。
>
> $M$ を有限自由 $O$ 加群とし、$T$ が $M$ に単位的 $O$ 線形に作用するとする。
>
> $V=K\otimes_O M$ とおく。各 $x\in X$ の同時固有空間を

$$
V_x=\{u\in V:tu=t(x)u\ \text{for all }t\in T\}
$$

> とすると $V=\bigoplus_{x\in X}V_x$ である。ある $C\in O\setminus\{0\}$ に対し、各成分への射影 $P_x$ は $CP_x\in\operatorname{End}_O(M)$ を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

異なる点の値の差を使って、一点だけで非零となる演算子を作る。その値で割れば射影になる。

<!-- proof-start -->
### 証明

各 $y\ne x$ に対して $t_{xy}(x)\ne t_{xy}(y)$ となる $t_{xy}\in T$ を選ぶ。$s_{xy}=t_{xy}-t_{xy}(y)1$ は $y$ で零、$x$ で非零。

積 $h_x=\prod_{y\ne x}s_{xy}$ は $x$ だけで非零で、その値を $c_x=h_x(x)$ と書く（空積は1）。

$C=\prod_xc_x$ とすれば $C/c_x\in O$ なので $h'_x=(C/c_x)h_x\in T$。座標ごとに

$$
h'_xh'_y=0\ (x\ne y),\qquad (h'_x)^2=Ch'_x,\qquad \sum_x h'_x=C1
$$

である。$P_x=C^{-1}h'_x$ を $V$ 上の作用とすると $P_x^2=P_x$、異なる射影の積は零、和は恒等写像。任意の $u$ が $\sum_xP_xu$ と分解され、関係 $\sum_xu_x=0$（$u_x\in P_xV$）に $P_y$ を掛ければ $u_y=0$ なので直和である。

$t h'_x=t(x)h'_x$ より $P_xV\subset V_x$。逆に $u\in V_x$ なら $h'_xu=Cu$ だから $P_xu=u$。最後に $CP_x=h'_x$ は $M$ を保つ。
<!-- proof-end -->

$Y\subset X$ に対し $V_Y=\bigoplus_{x\in Y}V_x$、$P_Y=\sum_{x\in Y}P_x$ と書く。零個の成分の和は零空間。以下 $m_x=\dim_K V_x$ を成分の重複度とする。

格子から射影して得る整数構造と、元から固有空間の中にある整数構造は異なり得る。前者は取り出せる座標を全部集め、後者は他成分を零にしても整数条件を満たすものだけを集める。

<a id="def-rhp23-defect"></a>

<!-- formal-statement-start -->
> **定義（固有射影の合同欠陥）**
>
> [点分離からの固有射影](#lem-rhp23-splitting)の設定で、$Y\subset X$ に対して上側格子・下側格子を

$$
M_Y^{\rm up}=P_Y(M),\qquad M_Y^{\rm low}=M\cap V_Y
$$

> とする。合同欠陥を

$$
\eta(M,Y)=e^{-1}\operatorname{len}_O(M_Y^{\rm up}/M_Y^{\rm low})
$$

> と定める。
<!-- formal-statement-end -->

両者は $V_Y$ の格子である。上側は $M$ の基底の射影で生成され $V_Y$ を張る。下側は上側の部分加群であり、$CP_Y(M)\subset M\cap V_Y$ なので同じ空間を張る。離散付値環は非零イデアルが最小付値の元で生成される PID である。

[PID 上自由加群の部分加群は自由](../../MOD/MOD2/index.md#thm-mod2-submodule-free) を適用する。上側格子は非零元 $C$ による乗法で $M$ の部分加群 $CP_Y(M)$ と同型であり、下側格子も $M$ の部分加群である。

従って両者は有限自由であり、商は $C$ で消える有限長加群である。

<!-- definition-example-start: def-rhp23-defect -->
**定義の確認**

第1節の格子に $T=\{(a,b)\in O^2:a-b\in5O\}$ を作用させる。この集合は和と $O$ 倍で閉じ、積でも閉じる。実際、$(a,b),(c,d)\in T$ なら

$$
ac-bd=a(c-d)+(a-b)d\in5O.
$$

単位元 $(1,1)$ を含み、$(5,0)$ が点を分ける。$(x,y)\in M$ に対し

$$
by-ax=b(y-x)+(b-a)x\in5O
$$

なので $T$ は $M$ を保つ。[点分離からの固有射影](#lem-rhp23-splitting) の具体形を確認する。第一成分の同時固有ベクトル $(x,y)$ に $(5,0)$ を作用させると $(5x,0)=5(x,y)$ だから $y=0$（$5\ne0$ は $K$ で可逆）。逆に $(x,0)$ には任意の $(a,b)\in T$ が $a$ 倍として作用する。第二成分も $(0,5)$ で同じ判定を行うと $x=0$ であり、$(0,y)$ には $b$ 倍として作用する。従って固有空間は各座標軸である。

$Y=\{1\}$ とすると $P_Y(x,y)=(x,0)$ で、任意の $x\in O$ に $(x,x)\in M$ が対応する。従って上側は $Ou_1$。

下側は $-x\in5O$ を要求するため $5Ou_1$。商は $O/5O$、$e=v(5)=1$ なので $\eta(M,Y)=1$。
<!-- definition-example-end -->

<a id="prop-rhp23-quotient"></a>

<!-- formal-statement-start -->
> **命題（射影商の表示と対称性）**
>
> [固有射影の合同欠陥](#def-rhp23-defect)の設定で $Y^c=X\setminus Y$ とする。このとき

$$
M_Y^{\rm up}=V_Y\cap(M+V_{Y^c}),
$$

$$
M_Y^{\rm up}/M_Y^{\rm low}
\cong M/(M_Y^{\rm low}\oplus M_{Y^c}^{\rm low}).
$$

> 特に $\eta(M,Y)=\eta(M,Y^c)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

射影の核は捨てる成分である。商の核は、捨てる成分と残す成分が両方とも整数条件を満たす場合になる。

<!-- proof-start -->
### 証明

$u=m+b\in V_Y$（$m\in M,b\in V_{Y^c}$）なら $u=P_Yu=P_Ym$。逆に $P_Ym=m-P_{Y^c}m$ は右辺の交わりに属する。

写像 $M\to M_Y^{\rm up}/M_Y^{\rm low}$ を $m\mapsto P_Ym+M_Y^{\rm low}$ と定める。上側格子の定義より全射。核に入るなら $P_Ym\in M$ で、$P_{Y^c}m=m-P_Ym\in M$。従って核は二つの下側格子の直和に含まれる。逆包含は各成分の射影から従う。[加群の第一同型定理](../../MOD/MOD1/index.md#thm-mod1-first-isomorphism)で第二式を得る。同じ式を補集合にも適用すると右辺が一致するので長さも一致する。
<!-- proof-end -->

合同欠陥が零であることは、$M$ が二つの下側格子の直和に分解することと同値である。体の上の分解だけでは零とは限らない。

## 3. 分母をイデアルに集める

各成分だけを残す演算子の値は $O$ のイデアルをなす。評価写像とは $t$ から指定した座標の値 $t(x)$ を取り出す写像であり、$O^X$ の積は座標ごとに取る。集合 $Z$ の外で消える演算子を $I_Z$ に集め、その評価値のイデアルを $\mathfrak c_Z(x)$ と書く。小さな付値を持つ値が存在すれば、少ない分母で射影できる。さらに成分の集合をまとめて残す場合は、集合外だけで値を零にすればよい。

<a id="def-rhp23-ideal"></a>

<!-- formal-statement-start -->
> **定義（固有系の合同イデアル）**
>
> 点分離する単位的 $O$ 部分代数 $T\subset O^X$ に対し、$Z\subset X$ および $x\in Z$ について

$$
I_Z=\{t\in T:t(y)=0\ (y\notin Z)\},\qquad
\mathfrak c_Z(x)=\{t(x):t\in I_Z\},
$$

$$
\kappa_Z(x)=\min_{a\in\mathfrak c_Z(x)}v(a),\qquad
\delta_x=\kappa_{\{x\}}(x)
$$

> と定める。
<!-- formal-statement-end -->

$I_Z$ は $T$ のイデアルで、評価写像 $T\to O$ は定数を含むため全射。従って $\mathfrak c_Z(x)$ は $O$ のイデアルである。

前節の [点分離からの固有射影](#lem-rhp23-splitting) の構成で $h'_x\in I_{\{x\}}$、$h'_x(x)=C\ne0$ だから $\delta_x$ は有限。$I_{\{x\}}\subset I_Z$ より $0\le\kappa_Z(x)\le\delta_x$。

<!-- definition-example-start: def-rhp23-ideal -->
**定義の確認**

第2節の $T$ で $Z=\{1\}$ とすると、$(a,0)\in T$ の条件は $a\in5O$。

従って $I_Z=5O\times0$、$\mathfrak c_Z(1)=5O$、$\delta_1=1$。

$Z=X$ なら $I_X=T$、定数 $(1,1)$ の評価は1だから $\kappa_X(1)=0$。集合外を消す条件が少なければ必要な分母も減る。
<!-- definition-example-end -->

<a id="prop-rhp23-bound"></a>

<!-- formal-statement-start -->
> **命題（成分別合同指数による長さ上界）**
>
> [点分離からの固有射影](#lem-rhp23-splitting)の設定で任意の $Y\subset X$ について

$$
\operatorname{len}_O(M_Y^{\rm up}/M_Y^{\rm low})
\le \sum_{x\in Y}m_x\delta_x .
$$

<!-- formal-statement-end -->

### 証明の見取り図

各座標の上側格子に合同イデアルの生成元を掛けると、下側格子の中に戻る。座標ごとの指数を足す。

<!-- proof-start -->
### 証明

$x\in Y$ に対して $t_x\in I_{\{x\}}$ で $a_x=t_x(x)$、$v(a_x)=\delta_x$ となるものを取る。$L_x=P_x(M)$ と置く。$m\in M$ について $a_xP_xm=t_xm\in M\cap V_x$ なので

$$
\bigoplus_{x\in Y}a_xL_x
\subset M_Y^{\rm low}
\subset M_Y^{\rm up}
\subset\bigoplus_{x\in Y}L_x.
$$

$L_x$ は階数 $m_x$ の格子で、$a_x$ は $\varpi^{\delta_x}$ の単元倍。$L_x$ の $O$ 基底で係数を取ると

$$
L_x/a_xL_x\cong(O/\varpi^{\delta_x}O)^{m_x}.
$$

第1節の長さ計算より長さは $m_x\delta_x$。上の包含列で $D=\bigoplus_{x\in Y}a_xL_x$、$H=\bigoplus_{x\in Y}L_x$ と置く。長さの加法性を二回使うと

$$
\begin{aligned}
\operatorname{len}_O(H/D)
&=\operatorname{len}_O(H/M_Y^{\rm up})\\
&\quad+\operatorname{len}_O(M_Y^{\rm up}/M_Y^{\rm low})\\
&\quad+\operatorname{len}_O(M_Y^{\rm low}/D).
\end{aligned}
$$

左辺は $\sum_{x\in Y}m_x\delta_x$、右辺の各長さは非負なので目的の上界を得る。
<!-- proof-end -->

第2節の例は $m_1=\delta_1=1$ で等号になる。しかし $M=O^2$ に同じ $T$ を作用させれば欠陥は零で、同じ上界1は鋭くない。合同イデアルは演算子側の制約で、格子側の実際の欠陥とは違う。

## 4. 行列式から分母を評価する

### 4.1 長方形の関係式と有限長

加群準同型の像で終域を割った商を [加群準同型の余核](../../MOD/MOD2/index.md#def-mod2-presentation-cokernel) と呼ぶ。行列の行・列を入れ替えるときもこの商の同型型を保つ。整数係数の関係式 $Pz=0$ が分数体上では零解しか持たなくても、分母を許した商 $K/O$ では解が現れる。例えば $5^2z=0$ の $K/O$ における解は $5^{-2}O/O$ で、長さは2。これを [小行列式イデアル](../../MOD/MOD2/index.md#def-mod2-determinantal-ideal) の最大サイズの場合で測る。

<a id="lem-rhp23-minors"></a>

<!-- formal-statement-start -->
> **補題（関係行列の小行列式と捩れ長さ）**
>
> $P\in M_{a\times b}(O)$、$a\ge b\ge1$ とし、$K$ 上で列が一次独立とする。$J_b(P)$ を $b$ 行を選んだ正方部分行列の行列式が生成する $O$ イデアルとする。このとき

$$
v(J_b(P))
=\operatorname{len}_O((\operatorname{coker} P)_{\rm tors})
=\operatorname{len}_O\ker(P:(K/O)^b\to(K/O)^a).
$$

> ここで $v(J)$ は非零イデアルの生成元の付値、$\operatorname{coker}P=O^a/P O^b$、添字 $\rm tors$ は非零の $O$ の元で消える部分加群を表す。
<!-- formal-statement-end -->

この最大小行列式のイデアルは、余核の表示に付随する Fitting イデアルのうち階数 $a-b$ に対応するもの（余核の第 $a-b$ Fitting イデアル）である。ここで必要なのは表示に関する上の具体式であり、一般の Fitting イデアル理論を仮定しない。

### 証明の見取り図

基底変換で関係式を対角化し、各方向の分母指数を足す。余核の自由方向は有限長には寄与しない。

<!-- proof-start -->
### 証明

離散付値環は PID なので [Smith 標準形定理](../../MOD/MOD2/index.md#thm-mod2-smith-normal-form) を $P$ に適用する。$K$ 上で単射なので、可逆な $O$ 行列による行・列変換で $P$ は上 $b$ 行が $\operatorname{diag}(\varpi^{s_1},\ldots,\varpi^{s_b})$、残りが零の行列になる。各 $s_i\ge0$。

[小行列式イデアルの行列同値不変性](../../MOD/MOD2/index.md#prop-mod2-determinantal-invariance)の理由を、この最大サイズの場合に確認する。列変換は全 $b$ 列を使う各小行列式を単元倍する。行変換後の各小行列式は行の多重線形性で元の小行列式の $O$ 線形結合となり、逆変換もあるので生成イデアルは不変。対角表示の非零小行列式は $\varpi^{\sum_i s_i}$ だからその付値は $\sum_i s_i$。

余核は $O^{a-b}\oplus\bigoplus_i O/\varpi^{s_i}O$。捩れ部分の長さは $\sum_i s_i$ である。一方 $K/O$ 上では各対角成分の核が $\varpi^{-s_i}O/O$ となり、$\varpi^{s_i}$ 倍で $O/\varpi^{s_i}O$ と同型。従って核も同じ長さを持つ。可逆基底変換は $K/O$ 上でも逆を持つから元の行列に戻せる。
<!-- proof-end -->

### 4.2 他の固有系で消える行列式

原稿 §17.1 の Fitting 評価では一つの固有系だけで非零となる関数を行列式で作る。関係行列の係数が非可換な代数の元でも、各固有系で行列として評価できればよい。

$R$ を単位的 $O$ 代数、$\rho_x:R\to M_{d_x}(O)$ を単位的 $O$ 代数準同型とする（$d_x$ は正整数）。$P=(P_{ij})\in M_{a\times b}(R)$ の各成分を $\rho_x(P_{ij})$ に置き換えたブロック行列を $\rho_x(P)$ と書く。

これは $O^{bd_x}\to O^{ad_x}$ を表し、行列積と整合する。$x_0$ における表現がブロック上三角というのは、一つの $O$ 基底で各 $\rho_{x_0}(r)$ の対角ブロックが $\rho_i(r)$（大きさ $n_i$）となり下側ブロックが零という意味である。

剰余体への成分ごとの還元を上線で表す。

<a id="thm-rhp23-fitting"></a>

<!-- formal-statement-start -->
> **定理（行列式による合同指数の Fitting 評価）**
>
> $X$ は空でない有限集合、$T\subset O^X$ は点分離する単位的 $O$ 部分代数とする。$R$ を単位的 $O$ 代数、$\rho_x:R\to M_{d_x}(O)$ を単位的 $O$ 代数準同型とする（$d_x\ge1$）。
>
> $P\in M_{a\times b}(R)$、$a\ge b\ge1$、$x_0\in X$ とする。$\rho_x(P)$ は成分ごとに評価したブロック行列である。次を仮定する。
>
> **（1）** 任意の $Q\in M_b(R)$ で関数 $x\mapsto\det\rho_x(Q)$ が $T$ に属する。
> **（2）** $x\ne x_0$ では $\rho_x(P)$ の $K$ 上の核が非零。
> **（3）** $\rho_{x_0}$ が共通の基底でブロック上三角となり、対角ブロック $\rho_i:R\to M_{n_i}(O)$ に対する次の剰余写像が全射。

$$
R\longrightarrow\prod_i M_{n_i}(k),\qquad
r\longmapsto(\overline{\rho_i(r)})_i.
$$

> **（4）** 各 $\rho_i(P)$ は $K$ 上で単射。
>
> このとき

$$
\delta_{x_0}\le
\sum_i\operatorname{len}_O
\ker(\rho_i(P):(K/O)^{bn_i}\to(K/O)^{an_i}).
$$

<!-- formal-statement-end -->

### 証明の見取り図

各対角ブロックで関係行列の像が張る空間を整数格子に戻し、そこから必要な数の座標を取り出す。仮定3があるため、全ブロックに対して一つの行列 $C$ で同時にこれができる。$CP$ の行列式は仮定2により他の固有系で零になり、仮定1により合同イデアルの元になる。

<!-- proof-start -->
### 証明

各 $i$ について $\rho_i(P)O^{bn_i}$ の $K$ 線形包と $O^{an_i}$ の交わりを $W_i$ とする。すなわち

$$
W_i=\rho_i(P)K^{bn_i}\cap O^{an_i}.
$$

像そのものではなく、その像を含む $K$ 空間の整数点全体を使う。

[Smith 標準形定理](../../MOD/MOD2/index.md#thm-mod2-smith-normal-form) による対角表示では像の $K$ 線形包は最初の $bn_i$ 座標、$W_i$ はそれらの $O$ 線形包なので直和因子で階数 $bn_i$。

特に $\overline W_i=W_i/\varpi W_i$ は $k^{an_i}$ に埋め込まれる。

$\overline W_i$ の基底を $k^{an_i}$ の基底に延長し、最初の $bn_i$ 個を $k^{bn_i}$ の標準基底に、残りを零に送る行列 $D_i$ を選ぶ。

$D_i$ は $bn_i\times an_i$ 行列であり、行列の座標は $O^{an_i}$ の標準基底を還元した基底と $k^{bn_i}$ の標準基底に関するものとする。従って、$b\times a$ 個の $n_i\times n_i$ ブロックに区切れる。仮定3を各ブロック位置に適用し、すべての $i$ の所定のブロックを同時に持ち上げる $C\in M_{b\times a}(R)$ を作る。

すると $\rho_i(C)|_{W_i}:W_i\to O^{bn_i}$ は剰余体上で可逆。両者の $O$ 基底で表した正方行列の行列式は単元なので、余因子行列による逆が $O$ 上に存在する。この写像は同型である。

$Q=CP$ と置く。各 $x\ne x_0$ の非零核ベクトル $u$ について $\rho_x(Q)u=\rho_x(C)\rho_x(P)u=0$ だから $\det\rho_x(Q)=0$。

仮定1より $f:x\mapsto\det\rho_x(Q)$ は $T$ に属し、従って $f(x_0)\in\mathfrak c_{\{x_0\}}(x_0)$。

$x_0$ では基底をブロック順に並べ替えると $\rho_{x_0}(Q)$ の対角ブロックは $\rho_i(Q)$ である。行列式は対角ブロックの行列式の積。各 $i$ について先ほどの同型から

$$
O^{bn_i}/\rho_i(Q)O^{bn_i}
\cong W_i/\rho_i(P)O^{bn_i}.
$$

右辺は余核の捩れ部分である。実際、$O^{an_i}$ の元の剰余類が捩れとなることは、非零元を掛けて像に入ること、すなわち $K$ 上の像に属することと同値。従って [関係行列の小行列式と捩れ長さ](#lem-rhp23-minors) を正方行列 $\rho_i(Q)$ と長方形行列 $\rho_i(P)$ に適用すると

$$
v(\det\rho_i(Q))
=\operatorname{len}_O\ker(\rho_i(P):(K/O)^{bn_i}\to(K/O)^{an_i}).
$$

各行列式は非零であり、$\delta_{x_0}\le v(f(x_0))=\sum_i v(\det\rho_i(Q))$ から結論を得る。
<!-- proof-end -->

原稿の Fitting 評価には剰余体の大きさに関する条件もある。本講の証明では仮定3の全射性から各 $D_i$ を直接持ち上げるため、その条件を使わない。仮定4が破れると右辺は有限長でない。実際、非零の核ベクトルを一様化元の冪で調整して少なくとも一座標を単元としたベクトル $u\in O^{bn_i}$ を取れば、$z\mapsto zu$ により $K/O$ が核に埋め込まれる。

仮定2がなければ、行列式が他の成分で消えるという根拠がなくなる。仮定3がなければ、各ブロックで最適な座標選択が別々に存在しても一つの $C$ で同時に実現できるとは限らない。

### 4.3 複数の成分を同時に残す

集合 $Z$ をまとめて扱えば、個別に全成分を消すより少ない分母で済むことがある。$Y\subset Z$ とし、$Z$ の内部で不要な成分を消す別の整数作用素 $\alpha$ が既に得られている場合を考える。

<a id="prop-rhp23-group-bound"></a>

<!-- formal-statement-start -->
> **命題（集合別合同指数と局所比較）**
>
> [点分離からの固有射影](#lem-rhp23-splitting)の設定で $Y\subset Z\subset X$、$|k|>|Y|$ とする。$\alpha\in\operatorname{End}_O(M)$ は $V_Y$ 上で非零整数 $A$ 倍、$V_{Z\setminus Y}$ 上で零とする。このとき

$$
\eta(M,Y)\le\sum_{x\in Y}m_x\left(\frac{\kappa_Z(x)}e+v_l(A)\right).
$$

<!-- formal-statement-end -->

### 証明の見取り図

$Z$ の外で零になる演算子を線形結合し、$Y$ の全座標で最小付値を同時に達成する。次に $\alpha$ を合成し、射影した格子を元の格子へ戻す。

<!-- proof-start -->
### 証明

$Y=\emptyset$ なら両辺は零。以下 $Y\ne\emptyset$ とし、各 $y\in Y$ に対し $t_y\in I_Z$ を $v(t_y(y))=\kappa_Z(y)$ となるよう選ぶ。

$t_y(x)=\varpi^{\kappa_Z(x)}u_{yx}$ と書けば $u_{yx}\in O$ で $u_{xx}$ は単元である。$\lambda_y\in O$ に対して $t=\sum_{y\in Y}\lambda_y t_y$ とする。[固有系の合同イデアル](#def-rhp23-ideal) の定義により $t\in I_Z$ であり、$x\in Y$ に対して

$$
\varpi^{-\kappa_Z(x)}t(x)=\sum_{y\in Y}\lambda_yu_{yx}.
$$

剰余体上で右辺は $\lambda_x$ の係数が非零の線形形式。$k$ が有限で位数 $q$ ならその零点集合は $q^{|Y|-1}$ 個であり、全 $x$ の零点集合の和集合は高々 $|Y|q^{|Y|-1}<q^{|Y|}$ 個である。

$k$ が無限なら、有限個の係数からなる非零多項式 $\prod_x\sum_y\bar\lambda_y\bar u_{yx}$ はどこかで非零になる（変数の個数について帰納し、最後の変数について一変数多項式の根は有限個であることを使う）。いずれも全 $x$ で右辺が単元となる $\lambda$ を選べる。

$\beta=\alpha t$ とおく。$t$ は $Z$ 外で零であり、$V_Z$ 上の $\alpha$ の仮定により、任意の $m\in M$ について

$$
\beta m=A\sum_{x\in Y}t(x)P_xm\in M\cap V_Y.
$$

$\beta$ は $V_{X\setminus Y}$ 上で零なので $\beta P_Ym=\beta m$ である。従って $\beta M_Y^{\rm up}\subset M_Y^{\rm low}\subset M_Y^{\rm up}$。

$V_Y=0$ なら上側・下側とも零で、右辺も全 $m_x=0$ により零である。以下 $\dim_K V_Y>0$ とする。

$V_Y$ 上の $\beta$ は各 $V_x$ 上で非零の $At(x)$ 倍なので可逆。各 $V_x$ の基底を並べた $K$ 基底では対角ブロックが $At(x)I_{m_x}$ だから行列式は

$$
\det(\beta|_{V_Y})=\prod_{x\in Y}(At(x))^{m_x}.
$$

上側格子の $O$ 基底も $V_Y$ の $K$ 基底であり、基底変換で相似な行列になるので同じ行列式を持つ。さらに $\beta M_Y^{\rm up}\subset M_Y^{\rm up}$ なのでその行列の成分は $O$ に属する。[関係行列の小行列式と捩れ長さ](#lem-rhp23-minors)の正方行列の場合を使えば

$$
\operatorname{len}_O(M_Y^{\rm up}/\beta M_Y^{\rm up})
=\sum_{x\in Y}m_x(v(A)+\kappa_Z(x)).
$$

長さの加法性と $v(A)=e v_l(A)$ を使い、$e$ で割ると結論を得る。
<!-- proof-end -->

$\alpha=1,\ A=1,\ Y=Z$ なら集合全体の合同指数による上界となる。$Y=Z=X$ では $t=1$ が使え、全成分への射影は恒等写像なので欠陥も零となる。小さな剰余体での同時選択は上の数え上げだけでは保証されない。原稿では有限不分岐拡大によって剰余体を広げ、長さと付値が変わらないことを使う。本講はその拡大を必要としない場合の直接証明を示した。

## 5. 成分を除いた後の局所比較

集合 $G\subset S\subset X$ を考える。$G$ は残したい成分、$S$ は比較に必要な成分。$S$ の外を除いた格子 $\bar M=P_S(M)$（ここで上線は成分除去を表し、前節の剰余体への還元とは異なる）を使うと下側格子が拡大する可能性がある。その拡大を整数の作用素で抑える。

<a id="prop-rhp23-cut"></a>

<!-- formal-statement-start -->
> **命題（成分除去の合同欠陥比較）**
>
> [点分離からの固有射影](#lem-rhp23-splitting)の設定で $G\subset S\subset X$、$A\in\mathbb Z\setminus\{0\}$ とする。$\alpha\in\operatorname{End}_O(M)$ が $V_G$ 上で $A$ 倍、$V_{X\setminus S}$ 上で零として作用すると仮定する。$\bar M=P_S(M)$ とおく。このとき

$$
\eta(M,G)\le\eta(\bar M,G)+v_l(A)\dim_K V_G.
$$

<!-- formal-statement-end -->

### 証明の見取り図

上側格子は変わらない。増えた下側格子の元を $A$ 倍すれば、元の下側格子に戻る。

<!-- proof-start -->
### 証明

$\bar M$ は $S$ 上の $T$ の制限の作用を保つ。射影は可換で $P_GP_S=P_G$ なので上側格子はともに $U=P_G(M)$。$L=M\cap V_G$、$\bar L=\bar M\cap V_G$ と置くと、$u\in L$ なら $P_Su=u$ なので $u\in\bar L$ である。ここで $\bar M,\bar L$ の上線は剰余体への還元ではなく、成分を除いた後の格子を表す。$S=\emptyset$ の場合は $G=\emptyset$ であり、両欠陥は零（零空間の格子）とする。

$u\in\bar L$ を取る。ある $m\in M$ に対し $P_Sm=u$、従って $m=u+P_{X\setminus S}m$。仮定から $\alpha m=Au$ であり $Au\in M\cap V_G$。ゆえに

$$
A\bar L\subset L\subset\bar L\subset U .
$$

$\bar L$ は階数 $\dim_K V_G$ の格子なので $\operatorname{len}_O(\bar L/A\bar L)=v(A)\dim_K V_G$。第1節で確認した局所長さの加法性より

$$
\operatorname{len}_O(U/L)
=\operatorname{len}_O(U/\bar L)+\operatorname{len}_O(\bar L/L)
$$

で、末項は $v(A)\dim_K V_G$ 以下。$v(A)=e\,v_l(A)$（$l$ 以外の素因子は $O$ で単元）を使い $e$ で割る。
<!-- proof-end -->

第2節の例で $G=S=\{1\}$ とする。$\bar M=Ou_1$、$\eta(\bar M,G)=0$。$\alpha=5P_1$ は $M$ を保つので $A=5$ として比較を適用すると $\eta(M,G)\le1$、実際に等号である。$P_1$ 自身は $M$ を保たないので $A=1$ を用いることはできない。

### 5.1 係数の大きさを素点全体にわたって足す

捻り型の素点 $w$ ごとに、整数格子が有限個の互いに直交する整数的射影でブロックに分解されているとする（原稿では Hecke 代数の極大イデアルごとの分解）。各ブロックで第2節の合同欠陥を計算し、和を $\eta_j(w)$ と書く。$j$ は持ち上げの段数。原稿 §17.5 の比較では各ブロックの残したい成分を $G_i$ とし、成分除去後の和を $\eta_j^{\rm cut}(w)$ とする。

係数環の $e=v(l)$ と数体の分岐指数 $e_w$ は別の量である。前者で合同欠陥を正規化してから、後者を含む [正規化局所重み](../RHP22/index.md#def-rhp22-local-weight) で大域和を作る。

<a id="cor-rhp23-global"></a>

<!-- formal-statement-start -->
> **系（成分除去費用の大域和）**
>
> 数体 $L$ の有限個の素点 $w$ で上記の局所比較が成立し、各ブロックで共通の非零整数 $A$ が使えるとする。各素点 $w$ の係数環の剰余標数 $l$ は $w$ の下の有理素数 $p_w$ に等しいと仮定する。各素点で残したい成分の次元の合計は $d_j\ge0$ 以下と仮定する。$\ell_w$ は前講の正規化局所重み、$e_w$ は $L/\mathbb Q$ の分岐指数とする。このとき

$$
\sum_w\ell_we_w\eta_j(w)
\le\sum_w\ell_we_w\eta_j^{\rm cut}(w)+d_j\log|A|.
$$

<!-- formal-statement-end -->

### 証明の見取り図

一素点では次元と付値の積、同じ有理素数の上で重みを足すと対数になり、最後に整数 $A$ の素因数分解を使う。

<!-- proof-start -->
### 証明

[成分除去の合同欠陥比較](#prop-rhp23-cut)を各ブロックに適用して足すと、$\eta_j(w)-\eta_j^{\rm cut}(w)\le d_jv_{p_w}(A)$。重み $\ell_we_w\ge0$ を掛けて合計する。有理素数 $p$ の上で対象とする素点が一部しかなくても [正規化局所和の恒等式](../RHP22/index.md#prop-rhp22-local-sums) より

$$
\sum_{w\mid p,\ w\text{対象}}\ell_we_w\le\log p.
$$

従って追加分は $d_j\sum_p v_p(A)\log p=d_j\log|A|$ 以下である。
<!-- proof-end -->

### 5.2 合同イデアルを別の固有系の集合から比較する

固有系を細分した集合 $X'$ から $X$ への写像 $p:X'\to X$ があるとき、細かい側で得られた消去関数を粗い側へ戻せるかを確認する。ここでは $T'$ の元が指定した関数 $b_i$ によって粗い側から生成されるという明示的な仮定を置く。

<a id="lem-rhp23-descent"></a>

<!-- formal-statement-start -->
> **補題（合同イデアルの繊維比較）**
>
> $T\subset O^X,\ T'\subset O^{X'}$ を単位的 $O$ 部分代数とし、$X,X'$ は有限、$T$ は点分離する。$p:X'\to X$、$Z\subset X$、$b_1,\ldots,b_h:X'\to O$ とする。
>
> 任意の $t'\in T'$ が $\sum_i (a_i\circ p)b_i$（$a_i\in T$）と書け、$x\notin Z$ の各繊維 $p^{-1}(x)$ 上で $b_i$ の制限が $O$ 線形独立とする。$t'$ が $p^{-1}(X\setminus Z)$ で零なら、$p(x')\in Z$ となる各 $x'\in X'$ について

$$
t'(x')\in\mathfrak c_Z(p(x')),\qquad
v(t'(x'))\ge\kappa_Z(p(x')).
$$

<!-- formal-statement-end -->

### 証明の見取り図

各繊維で線形独立性を使って、展開の係数が集合外で零になることを示す。

<!-- proof-start -->
### 証明

ここで $a_i\circ p$ は $x'\mapsto a_i(p(x'))$ という合成関数である。$t'=\sum_i(a_i\circ p)b_i$ と書く。$x\notin Z$ を固定すると繊維上では $\sum_i a_i(x)b_i=0$ という関数の関係になる。線形独立性から全 $a_i(x)=0$。従って全 $a_i\in I_Z$ である。

$p(x')\in Z$ なら各 $a_i(p(x'))\in\mathfrak c_Z(p(x'))$。$b_i(x')\in O$ であり評価先はイデアルだから、積の和 $t'(x')$ もそこに属する。[固有系の合同イデアル](#def-rhp23-ideal)では $\kappa_Z(p(x'))$ をそのイデアルの元の付値の最小値とした。従って $v(t'(x'))\ge\kappa_Z(p(x'))$ である。
<!-- proof-end -->

## 6. 原稿の合同評価で残る入力

原稿 §17.1, 17.5 では、固有成分の合同欠陥を (A3) の周期の整除性に使う局所項と (A4) の高さの誤差へ入れる。前講の (A5) の分母会計には重複して加えない。

本講で証明したものは、点分離による射影、射影商の表示、合同イデアルからの長さ上界、関係行列による条件付き Fitting 評価、成分除去の局所・大域比較、繊維上の独立性を用いる合同イデアルの比較である。原稿の適用では、$R$ は Galois 作用から生成される代数、$P$ は余サイクル（群作用に対して加法的な関係を満たす写像）を記述する関係行列となる。各表現の剰余での同時全射性、他の固有系で非零の核を与える写像、Hecke 代数間の比較、実際に必要な長さの上界はこの線形代数だけでは出ない。

次講以降で扱う Galois 表現の捻り、Selmer 条件（各素点で課す局所条件）、結晶的な表現の持ち上げが、この残った入力に関係する。原稿の会計条件の成立と、本講の条件付き命題の成立を区別する。

### 6.1 可読版 Lean の読解入口

固定版の [FittingBlock.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/FittingBlock.lean#L137-L150) の `exists_mul_prod_X_mem_fittingIdeal` は、多項式環の関係部分加群 $N$ と、有限集合 $I$ の添字を持つ変数 $X_j$ を用いる。三角形の関係に対する長さの予算 $b$、分離に用いる係数 $C$、関係式の仮定のもと、多項式 $F$ が存在して

$$
F\prod_{j\in I}X_j\in\operatorname{Fitt}(N),\qquad
v(F(0))\le b+(|I|+|s|)v(C)
$$

となる。ここで $s$ は関係表示の有限添字集合、$\operatorname{Fitt}(N)$ は自由加群を $N$ で割った商の第零 Fitting イデアル。可読版は多項式の定数係数の付値と積による関係を扱い、第4.2節の単純な関係行列の合同指数の型そのものではない。

[RibetLemma.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/RibetLemma.lean#L551-L582) の `exists_isCommonRibetElement_addVal_le` では主ブロックと一次元の指標を同時に扱い、余サイクルの長さ、指標を区別するための係数、関係式などを入力とする。[DenominatorBound.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1156-L1170) の `exists_operator_ellVal_le_liftValuationBound` は補助捻りの条件、有限な Selmer 予算、指定された生成元による空間 $Z$ の生成を仮定する。結論は $Z$ の線形作用素 $\Lambda$ が存在し、Hecke 固有空間を保ち、その固有値の付値が予算以下であり、偽の持ち上げに直交する整数形式の $Z$ への直交射影に $\Lambda$ を作用させると再び整数形式になるというもの。

これは上側格子の元に作用素を掛けて整数格子に戻すという第3節・第5節と共通する構図を持つ。ただし直交条件、生成元、捻りの仮定を伴う可読版の作用素を、本講の合同イデアルの生成元と同一視してはならない。

## 7. 演習

座標で指定した格子には、断りがなければ各座標を固有成分とし、その格子を保つ対角演算子の $O$ 部分代数を作用させる。例えば法 $\varpi^h$ の合同条件で定まる格子なら、全成分が法 $\varpi^h$ で合同な対角演算子は格子を保ち、$\varpi^h$ 倍した各座標射影を含むので点分離する。したがって第2節の局所設定に入る。

### Level A

<a id="ex-rhp23-a1"></a>

#### A1. 射影と分母

- Level: A

$O=\mathbb Z_3$、$M=\{(x,y)\in O^2:x-y\in9O\}$ とする。第一座標の上側・下側格子、合同欠陥を求めよ。

<!-- solution-start -->
**詳細解答。** 任意の $x\in O$ に対し $(x,x)\in M$ なので上側は $O\times0$。$(x,0)\in M$ の条件は $x\in9O$ なので下側は $9O\times0$。

[固有射影の合同欠陥](#def-rhp23-defect)より商は $O/9O$。$9=3^2$、$e=v_3(3)=1$ より長さ2、合同欠陥2。
<!-- solution-end -->

<a id="ex-rhp23-a2"></a>

#### A2. 合同イデアルの比較

- Level: A

$O=\mathbb Z_7$、$T=\{(a,b,c)\in O^3:a-b\in7O\}$ とする。$\delta_1,\delta_3,\kappa_{\{1,2\}}(1)$ を求めよ。

<!-- solution-start -->
**詳細解答。** [固有系の合同イデアル](#def-rhp23-ideal)に従い、第一成分だけを残すと $(a,0,0)$ が $T$ に入る条件は $a\in7O$。従って $\delta_1=1$。

第三成分だけなら $(0,0,c)$ は任意の $c$ で条件を満たすので $\delta_3=0$。

集合 $\{1,2\}$ を残すなら $(1,1,0)$ が使えるため第一成分の評価イデアルは $O$、$\kappa_{\{1,2\}}(1)=0$。
<!-- solution-end -->

<a id="ex-rhp23-a3"></a>

#### A3. 長方形行列

- Level: A

$O=\mathbb Z_3$ で $P$ を次の行列とする。最大小行列式の生成するイデアルと $K/O$ 上の核の長さを求めよ。

$$
P=\begin{pmatrix}3&0\\0&9\\6&0\end{pmatrix}.
$$

<!-- solution-start -->
**詳細解答。** 行1,2の行列式は27、行1,3は0、行2,3は $-54$。$-54=-2\cdot27$ なのでイデアルは $27O$。第一行を2倍して第三行から引けば最後の行は零となり、核の条件は $3z_1=0$、$9z_2=0$。

解は $3^{-1}O/O$ と $9^{-1}O/O$ の直和で長さ $1+2=3$。[関係行列の小行列式と捩れ長さ](#lem-rhp23-minors)の値 $v(27)=3$ と一致する。
<!-- solution-end -->

<a id="ex-rhp23-a4"></a>

#### A4. 正規化の単位

- Level: A

係数環で $v(l)=3$、二つの射影商の長さが4と5である。合同欠陥の合計を求めよ。長さ9をそのまま正規化後の値に使えない理由を述べよ。

<!-- solution-start -->
**詳細解答。** $e=3$ なので [固有射影の合同欠陥](#def-rhp23-defect) から $4/3+5/3=3$。長さは一様化元を単位に数えるのに対し、$l$ は一様化元の3乗の単元倍である。従って9を用いると有理素数単位の指数を3倍過大評価する。
<!-- solution-end -->

### Level B

<a id="ex-rhp23-b1"></a>

#### B1. 直和を妨げる商

- Level: B

$O=\mathbb Z_5$、$M=\{(a,b,c)\in O^3:a-b\in25O,\ b-c\in5O\}$ とする。第一座標を残す場合と第二・第三座標を残す場合の合同欠陥を直接計算し、対称性を確認せよ。

<!-- solution-start -->
**詳細解答。** 第一座標への射影は $a=b=c$ とすれば任意の $a$ を取れる。下側は $b=c=0$ なので $a\in25O$、商は $O/25O$。

第二・第三座標への射影は $(b,c)$ で $b-c\in5O$ のもの全体（$a=b$ と選べる）。下側ではさらに $a=0$、従って $b\in25O$。

写像 $(b,c)\mapsto b\bmod25O$ は上側から $O/25O$ への全射（$b=c$ と置ける）で核は下側に等しい。[加群の第一同型定理](../../MOD/MOD1/index.md#thm-mod1-first-isomorphism) により第二の商も $O/25O$ と同型。両商とも長さ2、$e=1$ で合同欠陥2。[射影商の表示と対称性](#prop-rhp23-quotient)とも一致する。
<!-- solution-end -->

<a id="ex-rhp23-b2"></a>

#### B2. 二つの成分の分母上界

- Level: B

$O=\mathbb Z_3$、$X=\{1,2,3\}$ で $T$ は全成分が法9で合同な三つ組全体とする。$T$ が座標ごとに作用する格子 $M$ について $m_1=2,m_2=3,m_3=1$ とする。$Y=\{1,2\}$ の合同欠陥を成分別に評価し、補集合からの評価と比較せよ。

<!-- solution-start -->
**詳細解答。** 一成分だけの組が $T$ に入るにはその値が $9O$ に属する必要があり、逆も成立する。従って全 $\delta_x=2$。[成分別合同指数による長さ上界](#prop-rhp23-bound)から $Y$ では $2\cdot2+3\cdot2=10$ 以下。

$Y^c=\{3\}$ では $1\cdot2=2$ 以下。[射影商の表示と対称性](#prop-rhp23-quotient)で欠陥が等しいから、$e=1$ と合わせ $\eta(M,Y)\le2$ がより強い。重複度の小さい側を使う利点がある。
<!-- solution-end -->

<a id="ex-rhp23-b3"></a>

#### B3. 行列式から合同指数へ

- Level: B

$O=\mathbb Z_5$、$R=T=\{(a,b)\in O^2:a-b\in5O\}$、$\rho_1,\rho_2$ を各座標への評価とする。関係行列を

$$
P=\begin{pmatrix}(25,0)\\(5,0)\end{pmatrix}
$$

とする。$x_0=1$ における Fitting 評価の仮定を確認し、$C$ を具体的に選び上界を求めよ。

<!-- solution-start -->
**詳細解答。** $a=2,b=1,d_1=d_2=1$。第2節の定義例と同じ $T$ であり、$(5,0)$ が二点を分ける。各 $\rho_x$ は座標評価なので単位的 $O$ 代数準同型である。$Q\in M_1(R)$ の行列式評価関数は $Q$ 自身で $T$ に属する。$\rho_2(P)=0$ なので $K$ 上で非零核を持つ。

$\rho_1$ は一ブロックの評価で定数組を使うと剰余写像 $R\to\mathbb F_5$ は全射。$\rho_1(P)=(25,5)^{\mathsf T}$（上付き $\mathsf T$ は転置を表す） は非零なので $K$ 上で単射。

$C=((0,0),(1,1))$ とすれば $CP=(5,0)$、第一成分の付値は1。$\rho_1(P)$ の $K/O$ 上の核は $25z=5z=0$、すなわち $5^{-1}O/O$、長さ1。[行列式による合同指数の Fitting 評価](#thm-rhp23-fitting)の上界は1。実際 $\mathfrak c_{\{1\}}(1)=5O$ なので等号。
<!-- solution-end -->

<a id="ex-rhp23-b4"></a>

#### B4. 成分除去

- Level: B

$O=\mathbb Z_3$、$M=\{(a,b)\in O^2:a-b\in27O\}$、$G=S=\{1\}$ とする。$\bar M$ の合同欠陥と、$A=27$ を用いた局所比較を求めよ。$A=9$ が使えない理由も示せ。

<!-- solution-start -->
**詳細解答。** 上側格子は $Ou_1$、下側は $27Ou_1$。従って $\eta(M,G)=3$。$\bar M=P_G(M)=Ou_1$ では上側・下側が一致して欠陥零。

$\alpha=27P_G$ は $(a,b)\mapsto(27a,0)$ で $27a\in27O$ だから格子を保つ。[成分除去の合同欠陥比較](#prop-rhp23-cut) は $3\le0+v_3(27)\cdot1=3$ を与える。$9P_G(1,1)=(9,0)$ は格子に属さない。

$G=S$ では残す成分に9倍、外に零という条件から作用素は $9P_G$ に限られるので、$A=9$ で仮定を満たす作用素はない。
<!-- solution-end -->

<a id="ex-rhp23-b5"></a>

#### B5. 集合を残すときの分母

- Level: B

$O=\mathbb Z_5$、$X=\{1,2,3\}$、$T=\{(a,b,c)\in O^3:a-b\in25O,\ b-c\in5O\}$ とする。

$T$ が座標ごとに作用し保たれる格子 $M$ を取り、$Y=Z=\{1,2\}$、$m_1=m_2=1$ のとき $\kappa_Z(1),\kappa_Z(2)$ を求め、集合別上界と成分別上界を比較せよ。

<!-- solution-start -->
**詳細解答。** $c=0$ なら $b\in5O$、$a-b\in25O$ から $a\in5O$。$(5,5,0)\in T$ なので両方で付値1を実現し、$\kappa_Z(1)=\kappa_Z(2)=1$。

第一成分のみ残すと $b=c=0$ から $a\in25O$、第二成分のみ残すと $a=c=0$ から $b\in25O$。従って $\delta_1=\delta_2=2$。

剰余体の位数5は $|Y|=2$ より大きく、$\alpha=1$ を使える。[集合別合同指数と局所比較](#prop-rhp23-group-bound)から $1+1=2$ 以下、[成分別合同指数による長さ上界](#prop-rhp23-bound)から $2+2=4$ 以下である。
<!-- solution-end -->

<a id="ex-rhp23-b6"></a>

#### B6. 繊維で係数を決定する

- Level: B

$O=\mathbb Z_5$、$T=\{(a,b)\in O^2:a-b\in5O\}$ とする。

$X=\{1,2\}$、$X'=X\times\{1,2\}$、$p$ は第一成分への射影、$T'$ は二つの $T$ の直積（第二成分ごとに $T$ が作用）とする。

$b_i$ は第二成分が $i$ のとき1、他は0の関数。$Z=\{1\}$ としたとき、$p^{-1}(\{2\})$ で零となる $t'\in T'$ の残りの値の付値下界を求めよ。

<!-- solution-start -->
**詳細解答。** 各 $t'$ は二つの $T$ の元 $a_1,a_2$ によって $\sum_i(a_i\circ p)b_i$ と表せる。$x=2$ の繊維の二点で $b_i$ の値は単位行列をなすので線形独立。

実際、$(2,1),(2,2)$ での評価を順に取ると

$$
\begin{pmatrix}t'(2,1)\\t'(2,2)\end{pmatrix}
=
\begin{pmatrix}1&0\\0&1\end{pmatrix}
\begin{pmatrix}a_1(2)\\a_2(2)\end{pmatrix}
=
\begin{pmatrix}0\\0\end{pmatrix}.
$$

従って $a_1(2)=a_2(2)=0$。$a_i\in T$ の合同条件 $a_i(1)-a_i(2)\in5O$ より $a_i(1)\in5O$。このため $t'(1,1),t'(1,2)$ はともに $5O$ に属して付値1以上となる。

[合同イデアルの繊維比較](#lem-rhp23-descent) でも $\kappa_{\{1\}}(1)=1$ を代入して同じ下界を得る。例えば $a_1=(5,0)$、$a_2=(0,0)$ で第一の値は付値1なので改善できない。
<!-- solution-end -->

### Level C

<a id="ex-rhp23-c1"></a>

#### C1. 局所長さから素点全体の費用へ

- Level: C

$L$ は二次数体で、素数5は二つの素点へ分裂し、素数3は惰性とする。対象は5の上の一素点と3の上の一素点のみ。各素点で成分除去の比較の仮定を満たす作用素が $A=45$ に対して存在し、残したい次元は2以下とする。成分除去後の合同欠陥がそれぞれ $1,4$ 以下と分かっているとき、大域和を各素点の付値から直接評価し、一般の大域比較と比べよ。

<!-- solution-start -->
**詳細解答。** 5の素点で $e_w=f_w=1$、3の素点で $e_w=1,f_w=2$。前講の [正規化局所重み](../RHP22/index.md#def-rhp22-local-weight) より $\ell_we_w$ はそれぞれ $(\log5)/2,\log3$。

各係数環の剰余標数は対応する有理素数とする。$45=3^2\cdot5$ なので $v_5(A)=1,v_3(A)=2$。[成分除去の合同欠陥比較](#prop-rhp23-cut) から元の欠陥は $1+2=3$、$4+4=8$ 以下。従って大域和は

$$
\frac32\log5+8\log3
$$

以下となる。[成分除去費用の大域和](#cor-rhp23-global) の一般上界は

$$
\frac12\log5+4\log3+2\log45
=\frac52\log5+8\log3 .
$$

差は $\log5$。5のもう一素点を対象としていないことを直接計算では使っているためである。どちらも成分除去後の欠陥と作用素の存在を入力とした上界であり、それらを自動的に証明するわけではない。
<!-- solution-end -->

## 8. 次講へ

合同欠陥の計算は、整数的な固有射影を作るための分母と、関係行列の核の長さに帰着した。次講では Galois 表現の捻りと局所・大域条件を調べ、関係行列の背後にある表現論を読む。

### 参考文献

- [J. Adriazola, The Alpöge Proof of the Riemann Hypothesis, §17（固定版 TeX）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex)：固有射影、合同イデアル、Fitting 評価、成分除去の比較。
