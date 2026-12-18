# RHP41 積公式と捻り付き格子の行列式比

前提：[RHP18 Hermitian格子の次数](../RHP18/index.md)、[RHP19 平均傾き不等式](../RHP19/index.md)、[RHP40 内形式の跡比較と貪欲な次元充填](../RHP40/index.md)。

## 1. 次元から体積へ

RHP40では多くのベクトルを得るための次元評価を学びました。しかし線形独立なベクトルが多いだけでは、その生成する格子の指数や体積は分かりません。例えば $\mathbb Z^2$ の $(1,0),(0,5)$ は基底をなす二方向ですが、整数格子では指数5、Gram行列式は25です。指数を対数で数えると係数2が現れます。

ここでは同じ代数的ベクトルを各素点で測り、積公式で有限素点の整除性と無限素点の長さを接続します。次に捻りによる内積の変化と、鎖の行列式比を分離します。

## 2. 各素点を同じ規約で測る

有限素点は数体の整数環の非零素イデアルに対応し、局所体とはその素点で完備化した体です。[ANF4の分岐指数と剰余次数](../../ANF/ANF4/index.md#def-anf4-ramification-residue) を用います。付値は一様化元（極大イデアルの生成元）の付値を1とする整数値で、非零元の積に対して加法的です。

数体 $K$ の有理素数 $p$ 上の有限素点 $\lambda$ を取り、局所体 $K_\lambda$ の離散付値を $v_\lambda$、分岐指数を $e_\lambda$、剰余体次数を $f_\lambda$ とします。すなわち $v_\lambda(p)=e_\lambda$ であり、剰余体の位数は $p^{f_\lambda}$ です。

<a id="def-rhp41-place-normalization"></a>

<!-- formal-statement-start -->
> **定義（素点の絶対値と局所次数）**
>
> 数体 $K$ の有限素点 $\lambda\mid p$ で絶対値と局所次数を

$$
|x|_\lambda=p^{-v_\lambda(x)/e_\lambda},\qquad
n_\lambda=[K_\lambda:\mathbb Q_p]=e_\lambda f_\lambda
$$

> と定める。$x=0$ の絶対値は0とする。無限素点は埋込み $\sigma:K\hookrightarrow\mathbb C$ を一つずつ数え、通常の絶対値 $|\sigma x|$ を用いる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp41-place-normalization -->
**定義の確認**

例えば $K=\mathbb Q(i)$、$p=2$ では $(2)=(1+i)^2$（単元を除く）なので $e_\lambda=2$ です。剰余環 $\mathbb Z[i]/(1+i)$ では $i=-1=1$、整数は法2で還元されるので $\mathbb F_2$ となり、$f_\lambda=1$ です。

$1+i$ 自身が一様化元なので $v_\lambda(1+i)=1$ です。$|1+i|_\lambda=2^{-1/2}$ で、局所次数2を掛けた対数は $-\log2$ です。

二つの複素埋込みの絶対値はともに $\sqrt2$ であり、無限側の対数和は $\log2$ です。有限と無限の寄与が打ち消し合います。
<!-- definition-example-end -->

<a id="prop-rhp41-product-formula"></a>

<!-- formal-statement-start -->
> **命題（局所次数付き積公式）**
>
> 数体 $K$ と $x\in K^\times$ を取り、[素点の絶対値と局所次数](#def-rhp41-place-normalization) の規約を用いる。このとき

$$
\sum_{\sigma:K\hookrightarrow\mathbb C}\log|\sigma x|
+\sum_p\sum_{\lambda\mid p} n_\lambda\log|x|_\lambda=0.
$$

> また各 $p$ について $\sum_{\lambda\mid p} n_\lambda=[K:\mathbb Q]$ である。
<!-- formal-statement-end -->

### 証明の見取り図

体ノルムを埋込みの積と主分数イデアルのノルムの両方で表します。

<!-- proof-start -->
### 証明

体ノルムは $N_{K/\mathbb Q}(x)=\prod_\sigma\sigma x$ なので、第一の和は $\log|N_{K/\mathbb Q}(x)|$ です。一方、主分数イデアル $(x)=\prod_\lambda\mathfrak p_\lambda^{v_\lambda(x)}$ のノルムは $\prod_{\lambda\mid p,\ p} p^{f_\lambda v_\lambda(x)}$ です。分数イデアルでも分子・分母に分けてこの等式が成立します。

$$
n_\lambda\log|x|_\lambda=-f_\lambda v_\lambda(x)\log p.
$$

これを全素点で足すと第一の和の負になります。局所次数の和は [ANF4の次数公式](../../ANF/ANF4/index.md#thm-anf4-fundamental-identity) に $n_\lambda=e_\lambda f_\lambda$ を代入して得られます。
<!-- proof-end -->

とくに $\log|x|_\lambda\le b_p\log p$ が全 $\lambda\mid p$ で成り立ち、無限素点で $\log|\sigma x|\le a$ で、$\sum_p b_p\log p$ が収束するなら、次数で割って $0\le a+\sum_p b_p\log p$ です。有限素点のうち一つだけを選ぶのではなく、全てに同じ上界が必要です。

## 3. 捻りと指数の係数2

[RHP18のHermitian格子](../RHP18/index.md#def-rhp18-hermitian-lattice) と同じく、有限次元複素内積空間で各基底ベクトルの内積を並べたGram行列を使います。捻りは指標に依存する線形写像で内積を運び直す操作です。添字 $\xi$ は捻りを選ぶラベル、$1$ は基準となる自明な捻りです。内積は第一変数について共役線形、第二変数について線形とし、$*$ は随伴（正規直交基底では共役転置）を表します。

定義の比を計算するには、元の空間の正規直交基底における $w_i$ の座標を第 $i$ 列に並べた可逆行列 $B$ と、像の座標を使います。$\Theta_\xi$ の行列を $T_\xi$ とすれば、任意の係数列 $u$ について

$$
\left\|\Theta_\xi\sum_i w_i u_i\right\|^2
=u^*B^*T_\xi^*T_\xi B u.
$$

従ってGram行列は $B^*T_\xi^*T_\xi B$ です。単射なら $u\ne0$ のときこの二乗ノルムは正であり、Gram行列式も正になります。

<a id="def-rhp41-twist-gram"></a>

<!-- formal-statement-start -->
> **定義（捻り付き格子のGram比）**
>
> 有限次元複素内積空間 $V,V_\xi,V_1$、$V$ の基底 $w=(w_1,\ldots,w_D)$ と複素線形単射 $\Theta_\xi:V\to V_\xi$、$\Theta_1:V\to V_1$ に対して
>
$$
G_\xi=\det(\langle\Theta_\xi w_i,\Theta_\xi w_j\rangle)_{ij},\quad
Z_\xi=\det(\Theta_\xi^*\Theta_\xi).
$$
>
> $Z_\xi/Z_1$ を捻り付き格子のGram比とする。添字1は自明な捻りを表す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp41-twist-gram -->
**定義の確認**

標準内積の $\mathbb C^2$ で $\Theta_1=I$、$\Theta_\xi=\operatorname{diag}(2,3)$、$w=(e_1,2e_2)$ とします。$e_1,e_2$ は標準基底です。$B=\operatorname{diag}(1,2)$ は行列式2なので可逆、二つの写像は行列式1,6なので単射です。基準側の像は $(e_1,2e_2)$、捻り側の像は $(2e_1,6e_2)$ で、いずれも直交します。従って

$$
G_1=1\cdot4=4,\quad G_\xi=4\cdot36=144,\quad
Z_1=1,\quad Z_\xi=4\cdot9=36.
$$

$G_\xi/G_1=Z_\xi/Z_1=36$ となり、基底の伸縮が比から消えます。
<!-- definition-example-end -->

正規直交基底に関する $w$ の座標行列を $B$ とすれば $G_\xi=\det(B^*\Theta_\xi^*\Theta_\xi B)=|\det B|^2 Z_\xi$ です。ゆえに $G_\xi/G_1=Z_\xi/Z_1$ です。

[Arakelov次数の基底独立性](../RHP18/index.md#thm-rhp18-degree-independence) の証明と同じく、部分格子の基底行列を右から $U$ 倍したときのGram行列式の変化も $|\det U|^2$ です。[RHP18の指数と局所長さ](../RHP18/index.md#prop-rhp18-index-length) と合わせると、指数の対数が二倍される理由が分かります。

複素共役を伴う場合、有限素点 $\lambda$ では $\overline{\lambda}$ における変換も確認します。片側だけ整除されても積の評価は保証されません。

## 4. 補完基底を含む積公式

$w=(y_1,\ldots,y_r,z_1,\ldots,z_s)$ を $D=r+s$ 本の基底とし、$y$ は既に得られた独立な列、$z$ は不足した方向を補う列とします。

以下では複素共役に閉じた数体 $K$ を採用し、代数的な座標で全てのGram行列が書ける場合を扱います。$\sigma^c(x)=\overline{\sigma(\bar x)}$ も埋込みです。

<a id="thm-rhp41-height-budget"></a>

<!-- formal-statement-start -->
> **定理（補完基底による積公式の会計）**
>
> 複素共役で閉じた数体 $K\subset\mathbb C$、正定値の有理対称 $n\times n$ 行列 $Q$ を取る。$K^n$ 内の独立な $D=r+s$ 列からなる行列を $B=(Y,Z)$ とする。
>
> $Y$ は $r$ 列、$Z$ は $s$ 列、$g=\det(B^*QB)\ne0$ とする。全埋込み $\sigma$ で次を仮定する。

$$
\det((\sigma Y)^*Q\sigma Y)\le e^c.
$$

> また各補完列の $Q$-二乗ノルムは $e^b$ 以下とする。
>
> 各 $p,\lambda\mid p$ に対応する捻りの非零Gram行列式を $g_\xi\in K_\lambda^\times$ とし、共通補助元 $H,J\in K^\times$、非負実数 $d_p,u_p,v_p$、実数 $h,j$ が次を満たすとする。
>
> - $|Hg_\xi|_\lambda\le p^{2d_p+su_p}$、$|Jg/g_\xi|_\lambda\le p^{v_p}$。
> - 全 $\sigma$ で $|\sigma(HJ)|\le e^{h+j}$。
> - $\sum_p(2d_p+su_p+v_p)\log p$ は有限である。
>
> このとき
>
$$
0\le c+sb+h+j+\sum_p(2d_p+su_p+v_p)\log p.
$$

<!-- formal-statement-end -->

### 証明の見取り図

無限側は外積のCauchy–Schwarz不等式と直交射影、有限側は同じ素点の捻りを相殺して積公式へ入れます。

<!-- proof-start -->
### 証明

[Hermitian半正定値平方根定理](../../../基礎科目/LA/LA6/index.md#thm-la6-psd-square-root) を正定値の $Q$ に適用し、$A_\sigma=Q^{1/2}\sigma B$ と置きます。$\sigma(B^*)=(\sigma^c B)^*$ なので

$$
|\sigma g|=|\det(A_{\sigma^c}^*A_\sigma)|
\le\sqrt{\det(A_{\sigma^c}^*A_{\sigma^c})\det(A_\sigma^*A_\sigma)}.
$$

ここで $\bigwedge^D A_\tau$ は $A_\tau$ の $D$ 本の列の外積です。外積同士の内積は列間の内積を並べた行列の行列式なので、その二乗ノルムは $\det(A_\tau^*A_\tau)$ です。この内積にCauchy–Schwarzを適用しています。

$Q^{1/2}\tau Y$ の列空間への直交射影を $P$ とすると、Gram–Schmidtの体積分解により

$$
\det(A_\tau^*A_\tau)
=\det((\tau Y)^*Q\tau Y)\det(((I-P)Q^{1/2}\tau Z)^*((I-P)Q^{1/2}\tau Z)).
$$

後半のGram行列式は各列を順に直交化した二乗ノルムの積です。各直交化では既出の列空間への射影を引くので、元の各列の二乗ノルムの積以下です。射影はノルムを増やさないため $\det(A_\tau^*A_\tau)\le e^{c+sb}$、従って $|\sigma g|\le e^{c+sb}$ です。階数0の部分の行列式は1とします。

有限側は同じ $\xi$ を用いて

$$
|HJg|_\lambda=|Hg_\xi|_\lambda|Jg/g_\xi|_\lambda
\le p^{2d_p+su_p+v_p}.
$$

無限側は $|\sigma(HJg)|\le e^{h+j+c+sb}$ です。[局所次数付き積公式](#prop-rhp41-product-formula) を非零の $HJg$ に適用し、$[K:\mathbb Q]$ で割ると結論を得ます。
<!-- proof-end -->

### 4.1 Liuの会計に現れる二つの行列

[Liu §23, Proposition 23.1](https://arxiv.org/abs/2611.38136v2) では素点ごとに $y$ の整数性を与える変換 $U_\lambda$ と、補完列の分母を払う $\gamma$ を使います。共役側の変換も含めて

$$
C_+=\operatorname{diag}(U_\lambda,\gamma I_s),\qquad
C_-=\operatorname{diag}(U_{\bar\lambda},\gamma I_s).
$$

ここでは $\bar\lambda$ は複素共役による素点の移動を表し、共役は $K_{\bar\lambda}$ から $K_\lambda$ への同型として用います。$U_\lambda,U_{\bar\lambda}$ は $r\times r$ の可逆行列、$\gamma$ は非零の補助元です。捻り後のGram行列を $M_\xi$（その行列式を $g_\xi$）とすると

$$
\det(C_-^* M_\xi C_+)
=\overline{\det U_{\bar\lambda}}\det U_\lambda
(\bar\gamma\gamma)^s g_\xi.
$$

左辺が局所整数、$|\det U_\lambda|_\lambda$ と $|\det U_{\bar\lambda}|_{\bar\lambda}=|\overline{\det U_{\bar\lambda}}|_\lambda$ がそれぞれ $p^{-d_p}$ 以上なら

$$
|(\bar\gamma\gamma)^s g_\xi|_\lambda\le p^{2d_p}.
$$

指数の係数2はこの二つの変換から生じます。分母の高さ $b_{\rm denom}$ は $(\bar\gamma\gamma)^{-1}$ を、体積比の高さ $b_{\rm vol}$ は $g/g_\xi$ を評価します。

具体的には、素点で異なる数の族 $(f_\lambda)_\lambda$ に対し、一つの非零 $H\in K$ が全埋込みと有限素点で

$$
|\sigma H|\le e^\alpha,\qquad
|Hf_\lambda|_\lambda\le p^{u_p}\quad(\lambda\mid p)
$$

を満たすなら、費用は $\alpha+\sum_p u_p\log p$ 以下です。二つの族には補助元の積を使え、費用は加算されます。

| 評価する族 | 費用の上界 |
| --- | --- |
| $(\bar\gamma\gamma)^s g_\xi$ | $2\delta$ |
| $(\bar\gamma\gamma)^{-s}$ | $s b_{\rm denom}$ |
| $g/g_\xi$ | $b_{\rm vol}$ |

三つの族の積は素点によらない $g$ になります。無限側の $\log|\sigma g|\le c+s b_{\rm short}$ を合わせると同節の会計式は

$$
0\le c+2\delta+s(b_{\rm short}+b_{\rm denom})+b_{\rm vol}
$$

となります。ここで $b_{\rm short}$ は補完列の無限側二乗ノルム上界です。任意の素点ごとに補助元を勝手に選ぶと、単一の非零数に積公式を使えなくなります。Liuの一般の設定は全埋込みに対する有界性から代数性を得る段階を含み、上の定理は数体内に入った後の計算を取り出したものです。

## 5. 鎖の行列式比の具体的な分解

[Dehaye–Fröhlich §4.1, Proposition 2 と Appendix D](https://arxiv.org/html/2612.04205v1) の記号で $m$ を鎖の長さ、$t$ を階数増分、$r$ を初期側の階数、$d$ を同時に作用する次元とします。

$Q$ は捻りが分岐する有限素点集合、$q_w$ は素点 $w$ の剰余体の位数、$N(Q)=\prod_{w\in Q}q_w$ です（前節の計量行列 $Q$ とは別記号）。

$e$ は固定稿のノルム指数を表す整数で、前節の分岐指数とは別です。固定稿の式を、非零の比が定義される場合に書くと

$$
\frac{Z(\vartheta)}{Z(1)}
=\left(N(Q)^{e/2}\prod_{i<j}\rho_{ij}(\vartheta)\right)^d
\prod_{j=1}^m c_Q(\vartheta^j,j)^d
\prod_{j=1}^m\frac{\det R_j(\vartheta^j)}{\det R_j(1)}.
$$

$R_j$ は各段のRallis作用素、$\rho_{ij}$ は対応するHecke $L$ 値の比の積で、同稿の規約では

$$
\rho_{ij}(\vartheta)=\prod_{z=1}^t
\left|\frac{L^{MQ}(z,(\nu\vartheta^{j-i})^{-1})}{L^M(z,\nu^{-1})}\right|.
$$

$\vartheta$ は捻り指標、$\nu$ は第 $j$ 段と第 $i$ 段の持ち上げに使う指標の商（組ごとに異なるHecke指標）、$i,j$ は鎖の段、$z$ は積を走る整数です。

$M$ は固定稿で除外する素点の集合で、上付き $MQ$ は $M\cup Q$ を意味します。上付きの集合は除外した局所因子を表します。分岐側の因子は

$$
c_Q(\vartheta^j,j)=N(Q)^{rt}
\prod_{w\in Q}\prod_{i=t+1}^{t+r}(1-q_w^{-i}).
$$

次の計算はこの分解式で大きなノルムの冪が消える理由です。

<a id="prop-rhp41-chain-cancellation"></a>

<!-- formal-statement-start -->
> **命題（鎖のノルム冪の相殺）**
>
> $m,t,r,d$ は正整数とし、段ごとの階数 $g_{n+1}=g_n+t$、$g_{n+2}=g_n+2t$ とする。各隣接段の随伴側の指数
>
$$
-g_ng_{n+1}-t(t+2g_n)+g_{n+1}g_{n+2}
$$
>
> は $t^2$ である。前方の合計が $-rtm-t^2m(m-1)/2$、随伴側の合計が $t^2m(m-1)/2$ なら $e/2=-rtm$ となり、上の分解式の $N(Q)$ の明示的な冪は0となる。
<!-- formal-statement-end -->

### 証明の見取り図

各隣接段を展開してから、組の個数を数えます。

<!-- proof-start -->
### 証明

$g_n=g$ とおくと第一項は $-g^2-gt$、第二項は $-t^2-2gt$、第三項は $g^2+3gt+2t^2$ です。和は $t^2$ です。$1\le i<j\le m$ の組は $m(m-1)/2$ 個なので、仮定の二合計を足せば $-rtm$ となります。最後に $c_Q$ は各 $j$ で $N(Q)^{rt}$ を含むので全指数は

$$
\frac e2d+mrt d=-rtmd+mrt d=0
$$

です。これが求める相殺です。
<!-- proof-end -->

従って残る比は局所Euler因子、$L$ 値比、Rallis行列式比です。例えば $m=3,r=2,t=1,d=4$ なら $e/2=-6$ で、前者は $N(Q)^{-24}$、後者は $N(Q)^{24}$ です。

この相殺はRallis行列式が1であることを意味しません。[RHP40の跡から行列式への比較](../RHP40/index.md#prop-rhp40-common-determinant) と接続するには、共通作用素の同定と非零性が必要です。固定稿は行列式比の残る因子を別に評価しており、すべての局所因子の厳密な因数分解を与えたとは限りません。

## 6. 演習

<a id="ex-rhp41-a1"></a>

### A1. 分岐素点
- Level: A
- ID: RHP41-A1

$K=\mathbb Q(i)$ で $x=2$ の積公式を確認してください。

<!-- solution-start -->
**詳細解答**

二埋込みの和は $2\log2$。2上の素点は一つで $e=2,f=1,v(2)=2$、従って $|2|_\lambda=1/2$、局所次数2より寄与は $-2\log2$。他の素点では単元なので寄与0です。和は0です。
<!-- solution-end -->

<a id="ex-rhp41-a2"></a>

### A2. 指数とGram行列式
- Level: A
- ID: RHP41-A2

$\mathbb Z^2$ の部分格子を列 $(2,0),(1,3)$ で生成します。指数とGram行列式を計算してください。

<!-- solution-start -->
**詳細解答**

列を並べた $U=\begin{pmatrix}2&1\\0&3\end{pmatrix}$ の行列式は6です。整数格子の基本平行四辺形の面積は $|\det U|=6$、元の格子の面積は1なので指数は6です。$U^TU=\begin{pmatrix}4&2\\2&10\end{pmatrix}$、行列式は $40-4=36=6^2$。対数は $2\log6$ です。
<!-- solution-end -->

<a id="ex-rhp41-a3"></a>

### A3. 基底に依存しない比
- Level: A
- ID: RHP41-A3

$\Theta_1=I,\Theta_\xi=\operatorname{diag}(1,4)$、$B=\begin{pmatrix}1&2\\0&3\end{pmatrix}$ のときGram比を計算してください。

<!-- solution-start -->
**詳細解答**

$\det B=3$。正規直交基底での [捻り付き格子のGram比](#def-rhp41-twist-gram) の計算から $G_1=|\det B|^2=9$、$Z_\xi=1^2\cdot4^2=16$。$G_\xi=9\cdot16=144$ より比16です。
<!-- solution-end -->

<a id="ex-rhp41-a4"></a>

### A4. 随伴側指数
- Level: A
- ID: RHP41-A4

$g=5,t=2$ で隣接段の指数を直接計算してください。

<!-- solution-start -->
**詳細解答**

次の階数は7,9です。$-5\cdot7-2(2+10)+7\cdot9=-35-24+63=4=t^2$。
<!-- solution-end -->

<a id="ex-rhp41-b1"></a>

### B1. 共役側の局所費用
- Level: B
- ID: RHP41-B1

$p=3,s=2$、両側の行列式の絶対値が $3^{-2},3^{-1}$、変換後のGram行列式の絶対値が1以下なら $|(\bar\gamma\gamma)^2g_\xi|_\lambda$ の上界を求めてください。

<!-- solution-start -->
**詳細解答**

変換後の絶対値は $3^{-3}|(\bar\gamma\gamma)^2g_\xi|_\lambda$。これが1以下なので $|(\bar\gamma\gamma)^2g_\xi|_\lambda\le27$。同じ上界 $d_p=2$ を両側に使えば81となり、こちらも正しいが緩い評価です。
<!-- solution-end -->

<a id="ex-rhp41-b2"></a>

### B2. 補完ベクトルの直交化
- Level: B
- ID: RHP41-B2

標準内積で $y=(2,0),z=(3,1)$ のGram行列式と、射影による上界を計算してください。

<!-- solution-start -->
**詳細解答**

Gram行列は $\begin{pmatrix}4&6\\6&10\end{pmatrix}$ なので行列式4です。$y$ の方向への射影を除いた $z$ は $(0,1)$、二乗ノルム1です。体積分解は $4\cdot1=4$、射影を使わない上界は $4\cdot10=40$ です。
<!-- solution-end -->

<a id="ex-rhp41-b3"></a>

### B3. ノルム冪と残るEuler因子
- Level: B
- ID: RHP41-B3

$m=2,r=1,t=2,d=3,Q=\{w\},q_w=5$ とし、$L$ 値比とRallis比を1と仮定します。最終比を求めてください。

<!-- solution-start -->
**詳細解答**

[鎖のノルム冪の相殺](#prop-rhp41-chain-cancellation) より $e/2=-rtm=-4$ なので前方は $5^{-12}$ です。各段の $c_Q$ を三乗して二段分を掛けると

$$
\left(5^2(1-5^{-3})\right)^6=5^{12}(1-5^{-3})^6.
$$

従って比は $(124/125)^6$。冪は消えますがEuler因子は残ります。
<!-- solution-end -->

<a id="ex-rhp41-c1"></a>

### C1. 共通補助元と会計
- Level: C
- ID: RHP41-C1

$K=\mathbb Q$、$g=1/36$、$g_\xi=1/4$、$H=4,J=9$ とする。有限側の二つの積、無限側の $HJg$ を計算し、積公式の会計を確認してください。さらに $H,J$ が素点ごとに異なるだけでは何が不足するか述べてください。

<!-- solution-start -->
**詳細解答**

[補完基底による積公式の会計](#thm-rhp41-height-budget) の有限側の積を確認します。

$$
Hg_\xi=1,\qquad Jg/g_\xi=\frac{9(1/36)}{1/4}=1.
$$

全有限素点の費用は0です。$HJg=36/36=1$ なので無限側も0です。

$g$ 自体では無限側 $-\log36$、有限側は $2\log2+2\log3=\log36$ です。共通補助元の無限側費用は $\log4+\log9=\log36$ で相殺されます。

素点別に異なる元を用いる場合、それらの有限上界が同一の $HJg$ の絶対値であることが証明されないため、積公式の入力が得られません。
<!-- solution-end -->

## 7. 参考文献と次講

- [Liu, Part V, §23](https://arxiv.org/abs/2611.38136v2)：積公式と補完基底。
- [Dehaye–Fröhlich, §4.1, Appendix D](https://arxiv.org/html/2612.04205v1)：鎖の行列式比とノルム指数。
- [Hook-RH, 固定コミット](https://github.com/DataDotFoundation/Hook-RH/tree/4538757eb0ba0c5b9de6cdaca481639cc2c12858)：ExactE、ExactFinal、GramPlaces の対応する等式。

次講では、ここで残った局所・無限側の積分因子について、塔の定数項と等階数の交換恒等式を学びます。
