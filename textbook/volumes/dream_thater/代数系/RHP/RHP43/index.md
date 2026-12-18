# RHP43 Fockのhook数・Hall代数とGiambelli再帰

前提：[RHP14 非退化性の三つの評価機構](../RHP14/index.md)、[RHP20 theta核と周期写像の高さ](../RHP20/index.md)、[RHP41 積公式と捻り付き格子の行列式比](../RHP41/index.md)。

## 1. 格子の計量に現れる整数

[RHP14の階乗重み付きFock形式](../RHP14/index.md#def-rhp14-fock) と [RHP20のGaussian単項式の階乗評価](../RHP20/index.md#prop-rhp20-factorial) により、単項式の二乗ノルムは階乗で書けます。しかし最高ウェイトを表す多項式は行列式の積なので、展開して係数を二乗する方法では項数が急増します。ここでは、そのノルムを分割の箱に付く整数の積で計算し、さらに対角線に沿った小さい行列式に変換します。有限素点では同じ形の行列式が、別の規格化を通じて現れます。

## 2. 分割の箱と腕・脚

非負整数の弱減少列を分割と呼び、末尾の零を許します。第 $i$ 行に左から $\lambda_i$ 個の箱を並べます（添字は1から）。第 $j$ 列の長さ $\lambda'_j=\#\{i:\lambda_i\ge j\}$ によって転置分割を定めます。箱 $(i,j)$ から右の箱の数を腕、下の箱の数を脚と呼びます。両者と箱自身を数えたものがhook長です。

<a id="def-rhp43-hook-product"></a>

<!-- formal-statement-start -->
> **定義（分割のhook積とFrobenius座標）**
>
> 分割 $\lambda=(\lambda_1,\ldots,\lambda_n)$ の箱 $(i,j)$ に対し $h_{ij}=\lambda_i-j+\lambda'_j-i+1$ とし、
>
$$
H(\lambda)=\prod_{i=1}^n\prod_{j=1}^{\lambda_i}h_{ij}
$$
>
> とする。対角箱の数 $d=\#\{i:\lambda_i\ge i\}$ をDurfee階数とし、各対角箱の腕 $s_i=\lambda_i-i$、脚 $t_i=\lambda'_i-i$（$1\le i\le d$）をFrobenius座標とする。空積は1である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp43-hook-product -->
**定義の確認**

$\lambda=(3,2)$ は非負整数の弱減少列です。列長は $(2,2,1)$ で、例えば箱 $(1,2)$ には右に1箱、下に1箱あるので

$$
h_{12}=(3-2)+(2-1)+1=3
$$

となります。同じ数え方で上段は $4,3,1$、下段は $2,1$ なので $H=4\cdot3\cdot1\cdot2\cdot1=24$ です。対角箱は $(1,1),(2,2)$ の二つなので $d=2$。腕と脚は

$$
(s_1,s_2)=(3-1,2-2)=(2,0),\qquad
(t_1,t_2)=(2-1,2-2)=(1,0)
$$

です。各座標は実際に右または下に残る箱数に一致します。
<!-- definition-example-end -->

hook積を階乗に変えるため、第 $i$ 行の右端を整数 $\beta_i=\lambda_i+n-i$ で表します。これは行が下がるごとに厳密に減少します。

<a id="prop-rhp43-beta"></a>

<!-- formal-statement-start -->
> **命題（hook積のbeta数表示）**
>
> 長さを $n$ に零で補った分割 $\lambda$ に対して $\beta_i=\lambda_i+n-i$ とする。
>
$$
H(\lambda)=\frac{\prod_{i=1}^n\beta_i!}{\prod_{1\le i<j\le n}(\beta_i-\beta_j)}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各行のhook長を、整数列から下の行に対応する値を取り除いた集合と同定します。

<!-- proof-start -->
### 証明

行 $i$ の箱 $(i,j)$ について $\beta_i-h_{ij}=n+j-1-\lambda'_j$ です。この数は $j$ とともに厳密に増え、$0$ 以上 $\beta_i-1$ 以下です。どの $\beta_k$ にも一致しません。$k\le\lambda'_j$ なら $\lambda_k\ge j$ なので $\beta_k\ge n+j-\lambda'_j$、$k>\lambda'_j$ なら $\lambda_k\le j-1$ なので $\beta_k\le n+j-2-\lambda'_j$ だからです。

$0,\ldots,\beta_i-1$ の中には下の行の $\beta_k$ がちょうど $n-i$ 個あり、残りは $\beta_i-(n-i)=\lambda_i$ 個です。上で得た $\lambda_i$ 個の相異なる数がこの残りを尽くします。従って行 $i$ のhook長の集合は $\{1,\ldots,\beta_i\}$ から $\{\beta_i-\beta_k:k>i\}$ を除いた集合です。行ごとの積をとり、全行について掛け合わせれば主張が従います。
<!-- proof-end -->

## 3. 行列式多項式のFockノルム

$X=(x_{ij})$ を $n$ 次正方行列の独立変数とし、$\Delta_h$ を左上 $h$ 次小行列式とします。$n$ は正整数です。行列式の各単項式は各行と各列から一つずつ変数を選ぶので、$\Delta_h$ は先頭 $h$ 行・列のそれぞれについて次数1です。多項式

$$
v_\lambda(X)=\prod_{h=1}^n\Delta_h(X)^{\lambda_h-\lambda_{h+1}},\qquad \lambda_{n+1}=0
$$

では高さ $h$ の列の本数が指数に一致します。例えば $\lambda=(2,1)$ なら $v_\lambda=x_{11}\det X$ です。ここで多重添字 $\alpha=(\alpha_{ij})$ は各変数の非負整数の指数を表し、$X^\alpha=\prod_{ij}x_{ij}^{\alpha_{ij}}$、$\alpha!=\prod_{ij}\alpha_{ij}!$ とします。[階乗重み付きFock形式](../RHP14/index.md#def-rhp14-fock) は双線形形式でした。本講では複素係数について第1引数を共役するFischer内積を使います。

$$
\left\langle\sum_\alpha a_\alpha X^\alpha,\sum_\alpha b_\alpha X^\alpha\right\rangle_F
=\sum_\alpha\overline{a_\alpha}b_\alpha\alpha!
$$

これは [Gaussian単項式の階乗評価](../RHP20/index.md#prop-rhp20-factorial) に対応する正定値Hermitian内積です。実係数ならFock形式と一致します。

<a id="thm-rhp43-fock-hook"></a>

<!-- formal-statement-start -->
> **定理（Fockのhook恒等式）**
>
> 分割 $\lambda$ の長さを $n$ 以下とし、上記の独立な $n^2$ 変数と階乗重みのFischer内積を用いる。すると
>
$$
\|v_\lambda\|_F^2=H(\lambda).
$$
>
> 互いに素な変数ブロックに属する複数の分割では、対応する多項式の積の二乗ノルムは各 $H(\lambda)$ の積である。
<!-- formal-statement-end -->

### 証明の見取り図

行列式を掛ける操作の随伴を微分で表し、一列追加する際の固有値を置換の巡回分解で数えます。

<!-- proof-start -->
### 証明

### 一列の追加

$\partial_{ij}=\partial/\partial x_{ij}$ は他の全変数を固定して $x_{ij}$ で偏微分する作用です。$e_{ij}$ は位置 $(i,j)$ の成分だけが1の多重添字です。偏微分は互いに可換なので、微分作用素の行列式を

$$
D=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\prod_{i=1}^n\partial_{i,\sigma(i)}
$$

と定められます。$S_n$ は $1,\ldots,n$ の置換全体です。単項式について $\langle x_{ij}X^\alpha,X^\beta\rangle_F$ と $\langle X^\alpha,\partial_{ij}X^\beta\rangle_F$ は $\beta=\alpha+e_{ij}$ のとき共に $\beta!$、それ以外は0です。実際、後者は $\partial_{ij}X^\beta=\beta_{ij}X^{\beta-e_{ij}}$ と $\beta_{ij}\alpha!=\beta!$ から従います。従って $D$ は $\det X$ を掛ける作用の随伴です。

$Q=D(v_\mu\det X)$ と置きます。行・列の次数を個別に数えると、$Q$ の各行・各列の次数は $\mu_i$ です。さらに $L_{ab}=\sum_j x_{aj}\partial_{bj}$（$a<b$）は、下の行 $b$ に上の行 $a$ を加える変形の微分です。先頭小行列式では両行が入っていれば重複行になり、行 $b$ が入らなければ微分は零です。従って $L_{ab}v_\mu=0$。列についても同じ議論が成り立ちます。随伴は $L_{ba}$ であり、$L_{ba}\det X=0$ なので

$$
\langle g,L_{ab}Q\rangle_F
=\langle \det X\,L_{ba}g,v_\mu\det X\rangle_F
=\langle g\det X,L_{ab}(v_\mu\det X)\rangle_F=0.
$$

任意の多項式 $g$ で成り立つから $L_{ab}Q=0$、列についても零です。従って $Q$ は下三角・上三角の単位対角行列による左・右変換で不変です（各一行・一列加算について、パラメータの微分が零なので一定）。

全ての先頭小行列式が非零なら行列は、単位下三角行列 $L$、可逆対角行列 $A$、単位上三角行列 $U$ による分解 $X=LAU$ を持ちます。最初のピボットで消去すると、残りの先頭小行列式は元の一つ大きい先頭小行列式をピボットで割った値になるので、帰納的に消去できます。ここで $A$ は対角行列であり、先ほどの微分作用素 $D$ とは異なります。

行・列加算で不変なので $Q(X)=Q(A)$ です。対角行列では非対角変数が零になり、各行の次数が $\mu_i$ であることから

$$
Q(A)=Q(I)\prod_i A_{ii}^{\mu_i}
$$

となります。

$v_\mu$ も同じ変換則を満たします。この開集合上で一致する多項式は全体で一致するので $Q=Q(I)v_\mu$ です。

### 固有値を数える

$P=v_\mu\det X$ を高さ $h_p$ の先頭小行列式の積とみなし、同じ高さの因子も区別します。$D P(I)$ は $P(I+X)$ の置換単項式の係数を符号付きで足した値です。

各 $\Delta_h(I+X)$ は $[1,h]$ の部分集合 $A$ 上の主小行列式の和です。置換 $\sigma$ の単項式を得るには、各因子へ $\sigma$ の巡回置換を丸ごと割り当てる必要があります。各因子で選ばれる行集合と列集合が同じだからです。

一つの巡回は最大添字が $h_p$ 以下の因子にだけ割り当てられます。

因子内の符号の積は $\operatorname{sgn}\sigma$ であり、微分行列式の符号と掛けると1です。従って $Q(I)$ はこの割当てを伴う置換の個数です。

添字を $n,n-1,\ldots,1$ の順に加えます。新しい最小添字 $i$ を単独巡回にする場合、因子の選択肢は $h_p\ge i$ である因子の数 $\mu_i+1$。既存の巡回に挿入する場合、既存の $n-i$ 個のどの添字の直後にも挿入でき、最大添字は変わらないので割当てはそのままです。逆に $i$ を除けば、単独巡回であったかどの添字の直後だったかが一意に復元できます。従って

$$
Q(I)=\prod_{i=1}^n(\mu_i+1+n-i).
$$

随伴性から $\|v_\mu\det X\|_F^2=Q(I)\|v_\mu\|_F^2$ です。

### 帰納法

$\lambda$ の正の行数を $n$ として $\mu_i=\lambda_i-1$ とします。先頭列を除くと $v_\lambda=v_\mu\det X$。旧箱のhook長は変わらず、追加された先頭列の長さは $\mu_i+n-i+1$ です。よってノルムとhook積は同じ比で増えます。正の行数が減れば使用変数も左上部分に限られ、ノルムは変わりません。空分割の多項式は1で、箱数について帰納法が閉じます。最後に異なるブロックでは係数と階乗重みが独立に積となるのでノルムも積となります。
<!-- proof-end -->

例えば $v_{(2,1)}=x_{11}^2x_{22}-x_{11}x_{12}x_{21}$ では二乗ノルムは $2!+1=3$ です。hook長は $3,1,1$ なので一致します。

無限素点では各複素座標 $z=x+iy$ に確率測度 $2e^{-2\pi|z|^2}dx\,dy$ を置きます。各座標の測度は確率測度なので有限であり、[σ有限測度の積測度](../../../解析系/F0/F0-00D2C/index.md#thm-f0-00d2c-01) によって構成される積測度を使います。

$w=\sqrt{2\pi}\,z$ と置くと一座標の面積要素は $dx\,dy=(2\pi)^{-1}d\operatorname{Re}w\,d\operatorname{Im}w$ です。

箱数 $|\lambda|=\sum_i\lambda_i$ が多項式の全次数なので、[Gaussian単項式の階乗評価](../RHP20/index.md#prop-rhp20-factorial) と合わせて

$$
\int |v_\lambda(z)|^2\,d\mu(z)
=(2\pi)^{-|\lambda|}H(\lambda)
$$

となります。ここで $\mu$ は上の積確率測度です。元の形式証明で使うhook数はこの規格化を除いた整数です。

## 4. 対角線に沿う行列式

行が長くても対角箱が少なければ、腕と脚だけで計算した方が行列式は小さくなります。

<a id="thm-rhp43-hook-giambelli"></a>

<!-- formal-statement-start -->
> **定理（hook積のGiambelli表示）**
>
> 非空分割 $\lambda$ のFrobenius座標を $(s_i,t_i)_{i=1}^d$ とすると
>
$$
\frac1{H(\lambda)}=\det\left[\frac1{s_i!\,t_j!\,(1+s_i+t_j)}\right]_{i,j=1}^d.
$$
>
> 空分割では右辺を空行列式1とする。
<!-- formal-statement-end -->

### 証明の見取り図

Durfee正方形、右側の図形、下側の図形の三つに分け、Cauchy行列式を展開します。

<!-- proof-start -->
### 証明

左上 $d$ 次正方形のhook長は $1+s_i+t_j$。その右の分割 $\mu_i=\lambda_i-d$ のhook長は元の図形のその部分と一致し、下の部分は転置して $\nu_j=\lambda'_j-d$ となります。$\mu,\nu$ のbeta数はそれぞれ $s_i,t_i$ です。[hook積のbeta数表示](#prop-rhp43-beta) より

$$
H(\lambda)=\frac{\prod_i s_i!t_i!\prod_{i,j}(1+s_i+t_j)}
{\prod_{i<j}(s_i-s_j)(t_i-t_j)}.
$$

Cauchy行列式 $\det[1/(u_i+v_j)]$ の各項を共通分母 $\prod_{ij}(u_i+v_j)$ にすると、分子は $u$ と $v$ のそれぞれについて交代的で次数 $d(d-1)$ の斉次多項式です。従って二つのVandermonde積で割り切れ、残りは定数です。$u_d=-v_d$ に代入すると行列式展開で $(d,d)$ 成分を選ぶ項だけが残り、残りの分子は $d-1$ 次の分子に $\prod_{i<d}(u_i+v_d)(v_i-v_d)$ を掛けたものです。これはVandermonde積の増分と同じなので定数は $d=1$ の1です。

$u_i=1+s_i$、$v_j=t_j$ を代入し、行ごとに $1/s_i!$、列ごとに $1/t_j!$ をくくり出せば上のhook積の逆数になります。
<!-- proof-end -->

例えば $\lambda=(2,2)$ では $s=t=(1,0)$ なので行列式は

$$
\det\begin{pmatrix}1/3&1/2\\1/2&1\end{pmatrix}=1/12.
$$

箱ごとの積 $3\cdot2\cdot2\cdot1=12$ と一致します。

## 5. 有限素点：Hall積の規格化

有限群では、$M$ を別の群元 $U$ で挟んだ $UMU^{-1}$ を共役元と呼びます。共役類はこの操作で互いに移り合う元の集合です。有限群の共役類ごとに値が一定な関数を使います。単位元だけを区別する関数は、この性質を満たします。

<a id="def-rhp43-class-function"></a>

<!-- formal-statement-start -->
> **定義（類関数）**
>
> 有限群 $G$ 上の複素値関数 $f:G\to\mathbb C$ が、任意の $M,U\in G$ に対し
>
$$
f(UMU^{-1})=f(M)
$$
>
> を満たすとき、類関数という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp43-class-function -->
**定義の確認**

$q$ は素数冪、$\mathbb F_q$ は位数 $q$ の有限体とし、$G_n=GL_n(\mathbb F_q)$ はその上の可逆 $n$ 次行列の群とします。$G_0$ は自明群です。

$G=G_2$ とします。単位行列を $I$ として、$f(I)=1$、それ以外の元で $f(M)=0$ と定めます。任意の $U\in G$ は可逆なので

$$
UMU^{-1}=I\quad\Longleftrightarrow\quad
M=U^{-1}IU=I
$$

です。従って $M=I$ なら両辺の関数値は1、それ以外ならともに0です。したがって $f$ は類関数です。
<!-- definition-example-end -->

ここでのHall代数はこれらの類関数の直和で、積は部分空間を固定する放物部分群からの誘導で作ります。具体的には $a+b=n$、$f$ は $G_a$、$g$ は $G_b$ の類関数として、$M\in G_n$ に対し、不変部分空間 $U$ への制限と商空間への誘導写像をそれぞれ $M|_U$、$M|_{\mathbb F_q^n/U}$ と書き、

$$
(f*g)(M)=\sum_{\substack{U\subset\mathbb F_q^n,\ \dim U=a\\M U=U}} f(M|_U)g(M|_{\mathbb F_q^n/U}).
$$

基底選択は共役にしか影響しません。三つの関数の積は $M$ 不変な旗 $U_1\subset U_2$ を二通りの順で数えるので結合的です。複素数上のこのHall代数の可換性はGreenの古典的結果として使います。以下の行列式恒等式に限れば可換性を仮定した任意の環で証明します。

<a id="prop-rhp43-hall-specialization"></a>

<!-- formal-statement-start -->
> **命題（有限Hall積のTate規格化）**
>
> $q$ を素数冪、$P_n=\prod_{h=1}^n(1-q^{-h})$、$P_0=1$ とする。$G_n$ の類関数 $f$ に対して
>
$$
\psi_n(f)=q^{-n(n-1)/2}\frac{f(I_n)}{P_n}
$$
>
> と置くと、上記のHall積について $\psi_{a+b}(f*g)=\psi_a(f)\psi_b(g)$ が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

単位元での誘導は全部分空間の数になり、有限一般線形群の位数でその数を評価します。

<!-- proof-start -->
### 証明

独立な $a$ 本の順序付き列の選択数は $\prod_{i=0}^{a-1}(q^{a+b}-q^i)$、各 $a$ 次元部分空間の基底数は $\prod_{i=0}^{a-1}(q^a-q^i)$ です。分子・分母から各 $q$ の冪を取り出すと部分空間数は

$$
\frac{\prod_{i=0}^{a-1}(q^{a+b}-q^i)}
{\prod_{i=0}^{a-1}(q^a-q^i)}
=q^{ab}\frac{\prod_{j=b+1}^{a+b}(1-q^{-j})}
{\prod_{j=1}^a(1-q^{-j})}
=q^{ab}\frac{P_{a+b}}{P_aP_b}
$$

となります。従って

$$
\psi_{a+b}(f*g)
=q^{-(a+b)(a+b-1)/2+ab}\frac{f(I_a)g(I_b)}{P_aP_b}.
$$

指数は $-a(a-1)/2-b(b-1)/2$ なので結論が得られます。
<!-- proof-end -->

Tateの加法測度で行列環の体積を1とすると、可逆行列の割合は $|G_n|/q^{n^2}=P_n$。これは $q^{-n(n-1)/2}$ とは別の因子です。$q=2,a=b=1$ なら誘導積の単位元値は3、$\psi_2(3)=4=\psi_1(1)^2$ です。

## 6. Giambelli恒等式を環の中で証明する

可換環の元の列 $h_j$ を取り、$h_0=1,h_j=0$（$j<0$）とします。Hall代数では $h_j$ を $G_j$ の自明指標と取ります。分割のSchur類を行ごとの行列式 $S_\lambda=\det[h_{\lambda_i-i+j}]_{i,j=1}^n$ で作ります（Jacobi–Trudi表示）。hook形 $(a\mid b)$ は分割 $(a+1,1,\ldots,1)$（1が $b$ 個）を表します。

<a id="thm-rhp43-ring-giambelli"></a>

<!-- formal-statement-start -->
> **定理（環上のGiambelli恒等式）**
>
> 単位元を持つ可換環で $h_0=1,h_j=0$（$j<0$）とし、任意の分割について上の行列式 $S_\lambda$ を定める。Frobenius座標を $(s_i,t_i)_{i=1}^d$ とすると
>
$$
S_\lambda=\det[S_{(s_i\mid t_j)}]_{i,j=1}^d .
$$
<!-- formal-statement-end -->

### 証明の見取り図

空分割の行列を単位行列に直し、負の添字の行を消去して正の添字の行だけを残します。

<!-- proof-start -->
### 証明

$n$ は分割の長さ以上とします。行ベクトル $R_k=(h_{k+j})_{j=1}^n$ を置くと、$R_{-1},\ldots,R_{-n}$ を順に並べた行列 $U$ は上三角で対角成分1です。$U^{-1}$ は環上存在して行列式1、$R_{-l}U^{-1}=e_l^{\mathsf T}$ です。よって全行を右から $U^{-1}$ 倍しても行列式は変わりません。

分割行列の行添字 $k_i=\lambda_i-i$ は厳密減少で、非負のものは $s_1,\ldots,s_d$ です。負の添字が抜けている位置は $-t_j-1$（$1\le j\le d$）です。実際 $l=\lambda'_j$ とすると $i\le l$ なら $\lambda_i-i\ge j-l=-t_j$、$i>l$ なら $\lambda_i-i\le j-1-(l+1)=-t_j-2$ なので $-t_j-1$ は現れません。これらは相異なる $d$ 個で、負の行が $n-d$ 本なので欠番を尽くします。

$G(a,b)$ を $R_aU^{-1}$ の第 $b+1$ 成分とします。hook形 $(a\mid b)$ の行は $R_a$ と $R_{-1},\ldots,R_{-n}$ から $R_{-b-1}$ を除いたものです。単位行を展開すると $S_{(a\mid b)}=(-1)^bG(a,b)$ です。末尾を零で増やしても行列式は変わりません（追加された下段は対角1の上三角ブロック）。

一般の分割では最初の $d$ 行で残す列番号を昇順に $c_1<\cdots<c_d$ とすると、Laplace展開の符号は $(-1)^{\sum c_j-d(d+1)/2}$。列を $t_1+1,\ldots,t_d+1$ の降順に戻す符号は $(-1)^{d(d-1)/2}$ です。$\sum c_j=\sum_j t_j+d$ なので合計の符号は $(-1)^{\sum_jt_j}$。hookの式を各列に代入すると同じ符号がもう一度現れ、相殺されます。従って主張の符号は正です。
<!-- proof-end -->

Hall代数でこの式を適用してから [有限Hall積のTate規格化](#prop-rhp43-hall-specialization) を使えば、類関数の行列式が数の行列式になります。$u=q^{-1}$ とし、整数 $a\ge0$ に対して $(u;u)_a=\prod_{j=1}^a(1-u^j)$（空積は1）と書きます。[分割のhook積とFrobenius座標](#def-rhp43-hook-product) の各箱のhook長を使い、$H_u(\lambda)=\prod_{(i,j)\in\lambda}(1-u^{h_{ij}})$ と定めます。自明指標は $\psi(h_n)=u^{n(n-1)/2}/(u;u)_n$ です。

<a id="prop-rhp43-q-hook"></a>

<!-- formal-statement-start -->
> **命題（有限素点のq-hook行列式）**
>
> $0<u<1$ とし、$h_n=u^{n(n-1)/2}/(u;u)_n$（$n\ge0$）とする。この数列から前節の $S_\lambda$ を作れば
>
$$
S_\lambda=\frac{u^{\sum_i\lambda_i(\lambda_i-1)/2}}{H_u(\lambda)}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

hook形の値を漸化式で決め、乗法的Cauchy行列式と箱の分解を用います。

<!-- proof-start -->
### 証明

hook形のJacobi–Trudi行列の第1行を展開すると

$$
S_{(a\mid b)}=\sum_{j=0}^{b}(-1)^j h_{a+1+j} E_{b-j},
$$

ここで $E_l=S_{(1^l)}$、$E_0=1$。下段の三角ブロックから $\sum_{j=0}^l(-1)^j h_j E_{l-j}=0$（$l>0$）です。$H(z)=\prod_{k\ge0}(1+u^k z)$ とすると $H(z)=(1+z)H(uz)$ なので係数は $h_n$。$1/H(-z)=\prod_{k\ge0}(1-u^kz)^{-1}$ の係数は同じ比較から $E_n=1/(u;u)_n$ です（級数は原点近傍で絶対収束）。

上の交代和は $S_{(a\mid b)}=h_{a+1}E_b-S_{(a+1\mid b-1)}$ を満たします。$b=0$ では $h_{a+1}$ であり、帰納法の候補

$$
S_{(a\mid b)}=\frac{u^{a(a+1)/2}}{(u;u)_a(u;u)_b(1-u^{a+b+1})}
$$

を漸化式右辺に入れると、共通分母の下で $1-u^{a+b+1}-u^{a+1}(1-u^b)=1-u^{a+1}$ が現れ、$(u;u)_{a+1}$ の最後の因子が消えます。

[環上のGiambelli恒等式](#thm-rhp43-ring-giambelli) に代入します。乗法的Cauchy行列式は

$$
\det[1/(1-A_iB_j)]
=\frac{\prod_{i<j}(A_i-A_j)(B_i-B_j)}{\prod_{ij}(1-A_iB_j)}.
$$

これは [hook積のGiambelli表示の証明](#thm-rhp43-hook-giambelli) のCauchy行列式に $u_i=1/A_i,v_j=-B_j$ を代入し行因子を戻して得られます。$A_i=u^{1+s_i},B_j=u^{t_j}$ とすると差の積は $u^{\sum_{i<j}(s_j+t_j+1)}\prod_{i<j}(1-u^{s_i-s_j})(1-u^{t_i-t_j})$ です。箱分解と [hook積のbeta数表示の証明](#prop-rhp43-beta) の行ごとの集合等式を用い、各整数 $h$ を $1-u^h$ に置き換えるとこの積を $H_u(\lambda)$ の逆数にまとめられます。

残る指数は $\sum_i s_i(s_i+1)/2+\sum_{i<j}(s_j+t_j+1)$。箱の列番号から1を引いた数の総和を対角hookごとに数えると、hook $j$ の横の $s_j+1$ 箱は $j-1,j,\ldots,j+s_j-1$、縦の $t_j$ 箱はすべて $j-1$ です。和は $s_j(s_j+1)/2+(j-1)(s_j+t_j+1)$ であり、全箱の行ごとの和 $\sum_i\lambda_i(\lambda_i-1)/2$ と一致します。
<!-- proof-end -->

## 7. GRHの計算に戻す

[Dehaye–Fröhlich §4.2–4.3・Appendices B,C](https://github.com/DataDotFoundation/Hook-RH/blob/4538757eb0ba0c5b9de6cdaca481639cc2c12858/paper/fock_hook_identity.tex) で無限素点のhook数に対応するのは有限素点の指標の単位元係数です。ただし選ばれた有限指標は一般のSchur類そのものではありません。平方因子を持たず定数項が非零のラベル多項式 $c$ の既約因子次数を $d_i$ とすると、Greenの次数公式（外部入力）は

$$
\Xi_c(1)q^{r(r-1)/2}\prod_i(q^{d_i}-1)=|G_r|,\qquad \sum_i d_i=r
$$

です。$|G_r|=q^{r^2}P_r$ を代入すれば [有限Hall積のTate規格化](#prop-rhp43-hall-specialization) で $\psi_r(\Xi_c)=\prod_i(1-q^{-d_i})^{-1}$ を得ます。ここで必要なのは指標値の次数公式であって、全類関数の同一性を数値の一致から逆に導くことはできません。

無限側のhook数が $h$ なら、論文の補助形式のフレーム作用素の係数には $h^2$ が現れます（Hook-RHの参照先 GluingMaps.lean）。$h$ と $h^2$ を混同しないことが格子の行列式比に重要です。有限側のラベル指標の正規化は独立の入力で、両者を同じ関数だと仮定する必要はありません。

## 8. 演習

<a id="ex-rhp43-a1"></a>

### RHP43-A1 箱の計数

- Level: A

$\lambda=(4,2,1)$ のhook積・Durfee階数・Frobenius座標を求めよ。

<!-- solution-start -->
**詳細解答**

列長は $(3,2,1,1)$。hook長を行ごとに並べると $(6,4,2,1),(3,1),(1)$ なので $H=144$。対角箱は2個、腕 $(3,0)$、脚 $(2,0)$。
<!-- solution-end -->
<a id="ex-rhp43-a2"></a>

### RHP43-A2 beta数

- Level: A

$\lambda=(3,1)$ を長さ3に補い、beta数表示で $H$ を求めよ。

<!-- solution-start -->
**詳細解答**

[hook積のbeta数表示](#prop-rhp43-beta) で $\beta=(5,2,0)$。分子 $5!2!0!=240$、差の積は $(5-2)(5-0)(2-0)=30$。従って $H=8$。箱を直接数えると $4,2,1,1$。
<!-- solution-end -->
<a id="ex-rhp43-a3"></a>

### RHP43-A3 Fockの階乗

- Level: A

$v_{(1,1)}=\det X$（$2$ 次）の二乗FischerノルムとGaussian積分を求めよ。

<!-- solution-start -->
**詳細解答**

[Fockのhook恒等式](#thm-rhp43-fock-hook) の設定では二項 $x_{11}x_{22},-x_{12}x_{21}$ は直交し、それぞれ二乗ノルム1。和は2。次数2なのでGaussian積分は $2/(2\pi)^2$。hook積 $2\cdot1$ に一致する。
<!-- solution-end -->
<a id="ex-rhp43-a4"></a>

### RHP43-A4 有限群の規格化

- Level: A

$q=3$、$a=b=1$、$f=g=1$ のとき $(f*g)(I_2)$ と $\psi_2(f*g)$ を求めよ。

<!-- solution-start -->
**詳細解答**

[有限Hall積のTate規格化](#prop-rhp43-hall-specialization) に従い、直線は $(3^2-1)/(3-1)=4$ 本。$P_2=(2/3)(8/9)=16/27$ なので $\psi_2=3^{-1}\cdot4/(16/27)=9/4$。各 $\psi_1=3/2$ の積にも等しい。
<!-- solution-end -->
<a id="ex-rhp43-b1"></a>

### RHP43-B1 一列追加

- Level: B

$\mu=(2,1)$ に全高の列を追加した $\lambda=(3,2)$ について、Fockノルムの比を巡回の挿入で数えよ。

<!-- solution-start -->
**詳細解答**

先頭行には $\mu_1+1=3$ 個の因子、下行には $\mu_2+1=2$ 個の因子がある。添字2を先に置くと2通り、添字1は単独3通りか2の直後1通り。従って比は $2(3+1)=8$。[Fockのhook恒等式](#thm-rhp43-fock-hook) により旧ノルム3、新ノルム24。
<!-- solution-end -->
<a id="ex-rhp43-b2"></a>

### RHP43-B2 行列式の符号

- Level: B

$\lambda=(3,3,1)$ の長さ3のJacobi–Trudi行列と、Frobenius座標による2次行列式を作り、一致を展開で確認せよ。

<!-- solution-start -->
**詳細解答**

[環上のGiambelli恒等式](#thm-rhp43-ring-giambelli) の設定で行添字は $2,1,-2$。行列は
$$
\begin{pmatrix}h_3&h_4&h_5\\h_2&h_3&h_4\\0&1&h_1\end{pmatrix}.
$$
$s=(2,1),t=(2,0)$ なのでhook行列は
$$
\begin{pmatrix}h_3(h_1^2-h_2)-h_4h_1+h_5&h_3\\h_2(h_1^2-h_2)-h_3h_1+h_4&h_2\end{pmatrix}.
$$
行列式は $-h_1h_2h_4+h_2h_5+h_1h_3^2-h_3h_4$。3次行列式も第1行で展開して $h_3(h_3h_1-h_4)-h_4h_2h_1+h_5h_2$。一致する。
<!-- solution-end -->
<a id="ex-rhp43-b3"></a>

### RHP43-B3 q-hook

- Level: B

$q=2$、$\lambda=(2,1)$ の $S_\lambda$ をJacobi–Trudi表示とq-hook表示の両方で求めよ。

<!-- solution-start -->
**詳細解答**

[有限素点のq-hook行列式](#prop-rhp43-q-hook) の設定で $u=1/2$。$h_1=2,h_2=4/3,h_3=8/21$。従って $S=h_2h_1-h_3=8/3-8/21=16/7$。指数は1で $H_u=(1-u^3)(1-u)^2=7/32$。$u/H_u=16/7$。
<!-- solution-end -->
<a id="ex-rhp43-b4"></a>

### RHP43-B4 ラベル次数

- Level: B

$q=3,r=3$ でラベルの既約因子次数が $1,2$ のとき $\psi_3(\Xi_c)$ を求め、指標の同一性が従わない理由を述べよ。

<!-- solution-start -->
**詳細解答**

$\psi_3=(1-1/3)^{-1}(1-1/9)^{-1}=27/16$。評価は単位元値だけを読む線形写像であり、他の共役類で異なる関数は同じ単位元値を持てる。例えば単位元で0、別の共役類で1となる類関数を加えても評価は変わらない。
<!-- solution-end -->
<a id="ex-rhp43-c1"></a>

### RHP43-C1 階段図形と評価

- Level: C

正整数 $B,g$、$n\ge1$ に対し $\lambda_i=B+(g-1)(n-i)$ とする。hook積を階乗比で示し、$B=2,g=3,n=2$ で計算せよ。また $f$ 個の同じ無限ブロックのフレーム係数 $H(\lambda)^{2f}$ を対数で書け。

<!-- solution-start -->
**詳細解答**

$\beta_i=B+g(n-i)$ で $\beta_i-\beta_j=g(j-i)$。従って [hook積のbeta数表示](#prop-rhp43-beta) から
$$
H(\lambda)=\frac{\prod_{v=0}^{n-1}(B+gv)!}{g^{n(n-1)/2}\prod_{v=0}^{n-1}v!}.
$$
例では $\lambda=(4,2)$、$H=2!5!/(3\cdot1!)=80$。ブロックごとに二乗ノルムを掛けた値は $H^f$ なのでフレーム係数の対数は $2f\log H$。例えば $f=2$ なら $4\log80$ となる。
<!-- solution-end -->

## 9. 参照資料と次講

- [Dehaye–Fröhlich, Normalizations and recursions in the Lean proof of GRH, §4.2–4.3, Appendices B,C](https://github.com/DataDotFoundation/Hook-RH/blob/4538757eb0ba0c5b9de6cdaca481639cc2c12858/paper/fock_hook_identity.tex)（固定版）。対応宣言は `HookRH.hookNumber_eq_prod_hookProd`、`HookRH.hookProd_mul_det_giambelli`、`HookRH.specializeT_mul`、`HookRH.schur_eq_det_giambelliMatrix`。
- Greenの指標の同定・次数公式は外部入力。Hook-RHの数値的特殊化と指標の同一性は区別する。

次講ではこの整数係数と深いレベルの補完費用を一様な高さ評価へ組み込みます。
