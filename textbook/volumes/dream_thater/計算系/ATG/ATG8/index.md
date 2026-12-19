# ATG8 特異値による上界とrank安定性：相対誤差、閾値、分母の台帳


[前講の小行列式の整除下界](../ATG7/index.md#lem-atg7-minor-divisibility) は、近似行列の階数が低いほど非零小行列式が大きくなることを示しました。今回は逆に、小さいノルム誤差から小行列式の上界を作ります。二つの評価が両立する条件を解けば、近似テンソルの切断階数が元の切断階数から大きく落ちないことが分かります。

一次資料：[Arithmetic tensor geometry, §2, Theorem (Rank under a norm error and a divisible error)](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L522)。

## 1. 消せる独立方向の数

[前講の単位行列ブロック表示](../ATG7/index.md#prop-atg7-identity-blocks) と [誤差の小さいブロックの選択](../ATG7/index.md#atg7-small-error-block) から、あるブロックで $B=Z_0+G_0=I_r-E_0$、$\|E_0\|_F\le\epsilon\sqrt r$ となりました。ここで $I_r$ は $r$ 次単位行列、$\operatorname{diag}$ は対角行列を表します。[核](../../../基礎科目/F0/F0-00F/index.md#def-f0-00f-kernel-image) とは $Bx=0$ となるベクトル全体の空間です。

例えば $r=4$ で $E_0=\operatorname{diag}(1,0,0,0)$ とすると $B=\operatorname{diag}(0,1,1,1)$ です。第1座標だけが核の自由変数となり、残る3列は独立なので $B$ の階数は3です。独立な方向を一つ消すだけで誤差の二乗ノルムを1使っています。任意の実正方行列に対しても、消える方向の数をこのように評価できます。


<a id="lem-atg8-kernel-error"></a>

<!-- formal-statement-start -->
> **補題（単位行列の近似と核の次元）**
>
> $r\ge1$ を整数、$E$ を実 $r\times r$ 行列、$B=I_r-E$ とする。$s=\operatorname{rank}B$ なら

$$
r-s\le\|E\|_F^2.
$$

> 特に $0\le\epsilon<1$ かつ $\|E\|_F\le\epsilon\sqrt r$ なら $s\ge (1-\epsilon^2)r>0$ である。
<!-- formal-statement-end -->

### 証明の見取り図

核に属する単位ベクトルは $E$ によって自分自身に写ります。直交基底ごとの像の長さの二乗を足します。

<!-- proof-start -->
### 証明

核とは $Bx=0$ となるベクトルの空間です。[階数・退化次数の定理](../../../基礎科目/F0/F0-00F/index.md#thm-f0-00f-01) からその次元は $r-s$ です。

[正規直交系の延長](../../../基礎科目/LA/LA5/index.md#thm-la5-orthonormal-extension) の Gram–Schmidt による実数の場合の構成で、核の正規直交基底を全空間の正規直交基底 $v_1,\ldots,v_r$ に延長します。最初の $r-s$ 本について $Bv_j=0$、従って $Ev_j=v_j$ です。

$E$ の第 $i$ 行を $e_i^{\mathsf T}$ と書きます（$e_i$ はその転置であって標準基底ベクトルではありません）。ここで $\mathsf T$ は実行列の転置を表します。正規直交基底に展開すると $e_i=\sum_j (e_i^{\mathsf T}v_j)v_j$ です。内積を取ると交差項が零なので

$$
\sum_{j=1}^r |e_i^{\mathsf T}v_j|^2=\|e_i\|^2.
$$

行について和を取り、有限和の順序を交換すれば

$$
\|E\|_F^2=\sum_{j=1}^r\|Ev_j\|^2
\ge\sum_{j=1}^{r-s}\|v_j\|^2=r-s.
$$

仮定の上界を代入すると $r-s\le\epsilon^2r$、移項して結論を得ます。
<!-- proof-end -->


## 2. 小行列式の上界を作る

階数 $s>0$ の行列には非零な位数 $s$ の小行列式があります。実際、独立な $s$ 列を取り出して行列 $C$ を作ります。

元の行列の行数を $m$ とすると $C$ は $m\times s$ 行列です。ここで位数 $s$ の [小行列式](../ATG7/index.md#atg7-minor-definition) とは、$s$ 行と $s$ 列を選んだ正方部分行列の行列式を指します。

$C$ の行ベクトルが $\mathbb R^s$ を張らないと仮定します。行空間の基底に [Gram–Schmidt直交化法](../../../基礎科目/F0/F0-00E1/index.md#thm-f0-00e1-gram-schmidt) を適用し、その正規直交基底を得ます。行空間が全空間ではないので、[正規直交系の延長](../../../基礎科目/LA/LA5/index.md#thm-la5-orthonormal-extension) の実数の場合の構成で少なくとも一本の単位ベクトルを追加できます。その一本を $x$ とすれば、すべての行ベクトルと直交し、$x\ne0$ です。このとき

$$
Cx=0
$$

となりますが、これは列の独立性に反します。従って独立な $s$ 行を選べます。この正方行列は可逆なので [行列式による可逆性判定](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible) により行列式は非零です。

小行列式を作った正方行列 $M$ の [特異値](../../../基礎科目/F0/F0-00F2/index.md#def-f0-00f2-singular-values-right-vectors) は、$M^{\mathsf T}M$ の固有値の非負平方根です。

例えば $M=\operatorname{diag}(3,4)$ では

$$
M^{\mathsf T}M=\operatorname{diag}(9,16).
$$

標準基底の二方向がそれぞれ固有値9、16に対応します。非負平方根を取ると特異値は3と4です。[三角行列の行列式](../../../基礎科目/LA/LA3C/index.md#thm-la3c-triangular-determinant) より行列式の絶対値は12、Frobenius ノルムは $\sqrt{3^2+4^2}=5$ です。特異値の積は、二乗平均の冪で上から抑えられます。


<a id="lem-atg8-determinant-upper"></a>

<!-- formal-statement-start -->
> **補題（Frobeniusノルムによる行列式の上界）**
>
> 正整数 $s$ と実 $s\times s$ 行列 $M$ に対し、

$$
|\det M|\le
\left(\frac{\|M\|_F}{\sqrt s}\right)^s.
$$
<!-- formal-statement-end -->

### 証明の見取り図

特異値分解で行列式の絶対値を積に、Frobeniusノルムの二乗を二乗和に変換します。

<!-- proof-start -->
### 証明

[特異値分解](../../../基礎科目/F0/F0-00F2/index.md#thm-f0-00f2-svd) では正の特異値に対応する左右の正規直交系が得られます。右側は $M^{\mathsf T}M$ の正規直交固有基底を用い、零特異値の方向では $\|Mv_i\|^2=0$ です。

左側の正規直交系も [正規直交系の延長](../../../基礎科目/LA/LA5/index.md#thm-la5-orthonormal-extension) の実数の場合の構成で全空間の基底へ延長します。これにより零特異値も含む $s$ 本の左右の基底 $u_i,v_i$ が揃い、

$$
Mv_i=\sigma_i u_i
$$

が成り立ちます。$u_i,v_i$ をそれぞれ第 $i$ 列に並べた $s\times s$ 行列を $U,V$ とし、$\Sigma=\operatorname{diag}(\sigma_1,\ldots,\sigma_s)$ とすれば、各列の等式をまとめて

$$
MV=U\Sigma
$$

です。$V$ の列は正規直交基底なので $V^{\mathsf T}V=VV^{\mathsf T}=I_s$ です。右から $V^{\mathsf T}$ を掛けると

$$
M=U\Sigma V^{\mathsf T}
$$

となります。$U,V$ は直交行列なので、[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative) と [転置不変性](../../../基礎科目/LA/LA3B/index.md#thm-la3b-det-transpose) により

$$
\det(U^{\mathsf T}U)=(\det U)^2=1,
\qquad
\det(V^{\mathsf T}V)=(\det V)^2=1
$$

です。従って

$$
|\det M|=\prod_{i=1}^s\sigma_i.
$$

また第1節の正規直交基底での二乗和の計算を $M,v_i$ に適用すると、$Mv_i=\sigma_i u_i$ だから

$$
\|M\|_F^2=\sum_{i=1}^s\|Mv_i\|^2
=\sum_{i=1}^s\sigma_i^2.
$$

非負数 $\sigma_i^2$ の相加相乗平均の不等式は

$$
\left(\prod_{i=1}^s\sigma_i^2\right)^{1/s}
\le\frac1s\sum_{i=1}^s\sigma_i^2
$$

です。両辺を $s/2$ 乗し、上の二式を代入して結論を得ます。零の特異値があっても左辺が零になるので成立します。
<!-- proof-end -->


$\operatorname{diag}(3,4)$ では上界が $(5/\sqrt2)^2=25/2$、実際の絶対値は12です。$\operatorname{diag}(3,3)$ なら二乗平均と相乗平均が一致し、上界9を達成します。

## 3. 二誤差のもとでの切断階数

ここで $q$ は合同精度、$b$ は近似行列の分母の指数です。合同誤差が大きくても、分母指数が合同精度より十分小さく、相対ノルム誤差も小さければ切断階数の大部分が保存されます。


<a id="thm-atg8-robust-cut-rank"></a>

<!-- formal-statement-start -->
> **定理（二誤差のもとでの切断階数の下界）**
>
> 有限地点上の共有添字テンソルの積 $Y$ と同じ形状の実係数テンソル $Z,G,E$ が次を満たすとする。整数 $b\ge0,q\ge1$、実数 $0\le\epsilon<1$ に対し

$$
Y=Z+G+E,\quad Z\in 2^{-b}\mathbb Z,\quad
G\in2^q\mathbb Z,\quad \|E\|_F\le\epsilon\|Y\|_F.
$$

> 格子条件は成分ごとに課す。地点集合を両側非空の二集合に分ける任意の切断による平坦化を $F$ とし、$r=\operatorname{rank}F(Y)$、$R=\operatorname{rank}F(Z)$ とする。このとき

$$
R\ge (1-\epsilon^2)r\,
\frac{q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})}{q+b}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

小さい誤差を持つ単位行列ブロックを選び、その階数の下界を求めます。非零小行列式に対する合同由来の下界とノルム由来の上界を比較します。

<!-- proof-start -->
### 証明

[単位行列ブロック表示](../ATG7/index.md#prop-atg7-identity-blocks) と [誤差の小さいブロックの選択](../ATG7/index.md#atg7-small-error-block) によって、$r\times r$ の部分行列で

$$
B=Z_0+G_0=I_r-E_0,\qquad
\|E_0\|_F\le\epsilon\sqrt r
$$

を満たすものが存在します。[核の次元の評価](#lem-atg8-kernel-error) により $s=\operatorname{rank}B\ge(1-\epsilon^2)r>0$。第2節で示した小行列式の存在から、$B$ の非零な位数 $s$ の小行列式 $D=\det M$ を選びます。

$M$ に対応する $I_r$ の部分行列は各行に1を高々一個だけ含むため、その二乗ノルムは $s$ 以下です。同じ位置に制限した $E_0$ のノルムは $\|E_0\|_F$ 以下です。従って三角不等式から

$$
\|M\|_F\le\sqrt s+\epsilon\sqrt r.
$$

[行列式の上界](#lem-atg8-determinant-upper) に代入すると

$$
|D|\le(1+\epsilon\sqrt{r/s})^s.
$$

一方 $Z_0$ の階数は $R$ 以下です。$R\le s$ なら [整除下界](../ATG7/index.md#lem-atg7-minor-divisibility) で $k\le R$ なので

$$
|D|\ge 2^{qs-(q+b)R}.
$$

正の両辺を比較し、底2の対数を取ります。

$$
qs-(q+b)R\le s\log_2(1+\epsilon\sqrt{r/s}).
$$

$q+b>0$ なので移項して割れば

$$
R\ge\frac{s}{q+b}
\left(q-\log_2(1+\epsilon\sqrt{r/s})\right).
$$

$s\ge(1-\epsilon^2)r$ より $\sqrt{r/s}\le 1/\sqrt{1-\epsilon^2}$ です。括弧は少なくとも $c=q-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})$ です。$c>0$ なら $R\ge sc/(q+b)\ge (1-\epsilon^2)rc/(q+b)$。$c\le0$ なら目標の右辺は非正なので $R\ge0$ から従います。

最後に $R>s$ の場合は、$c\le q\le q+b$ なので目標の右辺が $(1-\epsilon^2)r$ 以下です。$R>s\ge(1-\epsilon^2)r$ から結論を得ます。
<!-- proof-end -->


## 4. 精度の閾値と分母を読む

例えば $\epsilon=1/2,q=4,b=1$ なら $\epsilon/\sqrt{1-\epsilon^2}=1/\sqrt3$ です。$\log_2(1+1/\sqrt3)\simeq0.658$ なので、下界は約 $0.501r$ です。階数は整数なので端数は切り上げます。

有効な正の下界になる条件は

$$
q>\log_2(1+\epsilon/\sqrt{1-\epsilon^2}).
$$

両辺の底2の指数を取り、$2^q-1>0$ と $\sqrt{1-\epsilon^2}>0$ を使うと、これは

$$
\frac{\epsilon}{\sqrt{1-\epsilon^2}}<2^q-1
$$

と同値です。両辺は非負で分母は正なので、二乗して整理すると

$$
\epsilon^2<(2^q-1)^2(1-\epsilon^2)
$$

すなわち

$$
\epsilon^2<\frac{(2^q-1)^2}{1+(2^q-1)^2}
$$

と同値です。条件が外れれば定理が偽になるのではなく、非自明な正の下界を出せなくなります。

複数の二進近似を足し合わせた行列の分母は、各成分の共通分母の最大指数で管理できます。例えば $3/8+1/4=5/8$ では指数3、積 $3/8\cdot1/4=3/32$ では指数5です。一般に加算は最大、乗算は指数の和が上界です。約分で小さくなることはありますが、根拠なく小さく見積もることはできません。

列 $Y_n$ に対し $\epsilon_n\to0$、整数 $q_n\ge1$、$b_n/q_n\to0$ とすると、[二誤差の下界](#thm-atg8-robust-cut-rank) を $r_n>0$ で割った右辺は

$$
(1-\epsilon_n^2)
\frac{1-\log_2(1+\epsilon_n/\sqrt{1-\epsilon_n^2})/q_n}
{1+b_n/q_n}\longrightarrow1.
$$

対数の引数は1へ近づき、$q_n\ge1$ なので対数を $q_n$ で割った項も零へ近づきます。従って $\liminf R_n/r_n\ge1$。これは下からの評価であり、近似側が元より大きい階数を持つ可能性は残ります。

分母を制御しないと、例えば $b=q$、$\epsilon=0$ の下界は $r/2$ まで弱まります。合同成分を単独で階数の小さいものと仮定する必要はありませんが、分母指数と合同精度の比が重要です。また切断ごとの下界は、和に対して必要な幾何スペクトル汎関数の演算則を自動的に与えるものではありません。

## 5. 演習


<a id="ex-atg8-a01"></a>

### ATG8-A01

- Level: A

$E=\operatorname{diag}(1,1,0,0,0)$ について $B=I_5-E$ の階数と誤差の二乗を計算してください。

<!-- solution-start -->
**詳細解答**

$B=\operatorname{diag}(0,0,1,1,1)$ なので階数3です。誤差の二乗ノルムは $1^2+1^2=2$。$5-3=2$ で [核の次元の評価](#lem-atg8-kernel-error) の等号です。
<!-- solution-end -->

<a id="ex-atg8-a02"></a>

### ATG8-A02

- Level: A

$M=\operatorname{diag}(2,6)$ の行列式と Frobenius ノルムによる上界を求めてください。

<!-- solution-start -->
**詳細解答**

行列式は $2\cdot6=12$、二乗ノルムは $4+36=40$。[行列式の上界](#lem-atg8-determinant-upper) は $(\sqrt{40}/\sqrt2)^2=20$ です。$12\le20$ を確認できます。
<!-- solution-end -->

<a id="ex-atg8-a03"></a>

### ATG8-A03

- Level: A

$r=12,\epsilon=0,q=3,b=1$ なら定理が保証する最低階数は何ですか。

<!-- solution-start -->
**詳細解答**

[二誤差の下界](#thm-atg8-robust-cut-rank) に代入すると対数は $\log_2 1=0$ です。右辺は $12\cdot3/(3+1)=9$。従って $R\ge9$ です。
<!-- solution-end -->

<a id="ex-atg8-a04"></a>

### ATG8-A04

- Level: A

$q=1$ で正の下界となる $\epsilon$ の範囲を求めてください。

<!-- solution-start -->
**詳細解答**

$1>\log_2(1+\epsilon/\sqrt{1-\epsilon^2})$ は $2>1+\epsilon/\sqrt{1-\epsilon^2}$ と同値です。両辺から1を引くと $1>\epsilon/\sqrt{1-\epsilon^2}$ です。$0\le\epsilon<1$ なので分母は正であり、両辺に分母を掛けてから非負の両辺を二乗すると $1-\epsilon^2>\epsilon^2$ です。従って $0\le\epsilon<1/\sqrt2$ です。境界では下界は零です。
<!-- solution-end -->

<a id="ex-atg8-b01"></a>

### ATG8-B01

- Level: B

$B=I_9-E$、$\|E\|_F\le1$ とします。$B$ の階数の下界と、その任意の非零な位数8の小行列式 $D$ の絶対値の上界を求めてください。

<!-- solution-start -->
**詳細解答**

[核の次元の評価](#lem-atg8-kernel-error) より $9-\operatorname{rank}B\le1$、従って階数は8以上です（8または9）。選んだ8行8列の単位行列部分は高々8個の1を含み、ノルムは $\sqrt8$ 以下です。誤差部分は1以下なので部分行列 $M$ のノルムは $\sqrt8+1$ 以下です。[行列式の上界](#lem-atg8-determinant-upper) から

$$
|D|\le\left(1+\frac1{\sqrt8}\right)^8.
$$
<!-- solution-end -->

<a id="ex-atg8-b02"></a>

### ATG8-B02

- Level: B

二誤差分解の分母を評価します。$Z=AB+C$ の行列積の内側の次元を $d\ge1$ とし、$A,B,C$ の成分の分母指数がそれぞれ $a,b,c\ge0$ 以下なら $Z$ の分母指数の上界を求めてください。

<!-- solution-start -->
**詳細解答**

$A$ を $m\times d$、$B$ を $d\times n$、$C$ を $m\times n$ とします。$i=1,\ldots,m$ は出力の行、$k=1,\ldots,n$ は列、$j=1,\ldots,d$ は積で和を取る添字です。

二進格子の条件により $A_{ij}=2^{-a}u_{ij}$、$B_{jk}=2^{-b}v_{jk}$、$C_{ik}=2^{-c}w_{ik}$ と整数 $u_{ij},v_{jk},w_{ik}$ で表します。すると

$$
Z_{ik}=2^{-(a+b)}\sum_{j=1}^d u_{ij}v_{jk}
       +2^{-c}w_{ik}.
$$

$h=\max(a+b,c)$ と置けば

$$
2^h Z_{ik}=2^{h-a-b}\sum_j u_{ij}v_{jk}
+2^{h-c}w_{ik}\in\mathbb Z.
$$

従って分母指数は $h$ 以下です。項数 $d$ は整数の分子の大きさに影響しますが、この共通分母の指数には現れません。
<!-- solution-end -->

<a id="ex-atg8-b03"></a>

### ATG8-B03

- Level: B

$r_n=2^n,\epsilon_n=1/n,q_n=n^2,b_n=n$（$n\ge2$）で二誤差条件を満たすとします。$\liminf R_n/2^n\ge1$ を導いてください。

<!-- solution-start -->
**詳細解答**

[二誤差の下界](#thm-atg8-robust-cut-rank) を $2^n$ で割ります。

$$
\frac{R_n}{2^n}\ge
(1-n^{-2})\frac{1-n^{-2}\log_2(1+1/\sqrt{n^2-1})}{1+1/n}.
$$

$n\to\infty$ で $\sqrt{n^2-1}\to\infty$、対数は0に収束します。従って分子の各因子は1に収束し、分母も1です。右辺が1へ収束するので左辺の下極限は1以上です。階数の上界はこの計算からは得られません。
<!-- solution-end -->

<a id="ex-atg8-c01"></a>

### ATG8-C01

- Level: C

$Y=D_{ab}(16)\boxtimes D_a(2)$ を $a|b$ で切ります。同じ形状のテンソルについて $Y=Z+G+E$、$\|E\|_F\le\|Y\|_F/2$ とし、$Z$ の各成分は $1/2$ の整数倍、$G$ の各成分は16の整数倍とします。定理の下界を計算し、さらに選んだブロックで $s\ge12$ を使って $R\le8$ が矛盾することを示してください。

<!-- solution-start -->
**詳細解答**

[単位行列ブロック表示](../ATG7/index.md#prop-atg7-identity-blocks) によれば $r=16,u=2,v=1$、二乗ノルムは32です。平均により一ブロックで誤差の二乗は $32/(4\cdot2)=4$ 以下です。[核の次元の評価](#lem-atg8-kernel-error) により $s\ge16-4=12$。

[二誤差の下界](#thm-atg8-robust-cut-rank) へ $q=4,b=1,\epsilon=1/2$ を代入すると

$$
R\ge \frac{12}{5}\left(4-\log_2(1+1/\sqrt3)\right).
$$

この右辺は約8.022です。厳密には $1+1/\sqrt3<2^{2/3}$ です。両辺を三乗すると左辺は $2+10/(3\sqrt3)<4$（$100<108$ より $10<6\sqrt3$）、右辺は4です。従って対数は $2/3$ より小さく、右辺は $12(4-2/3)/5=8$ より大きいので $R\ge9$ です。

直接比較も行います。$R\le8$ と仮定すると $R<s$ であり、[整除下界](../ATG7/index.md#lem-atg7-minor-divisibility) により非零な位数 $s$ の小行列式 $D$ は

$$
|D|\ge2^{4s-5R}\ge2^{4s-40}.
$$

一方 [行列式の上界](#lem-atg8-determinant-upper) を単位行列と誤差の部分に適用すると

$$
|D|\le(1+2/\sqrt s)^s
\le(1+1/\sqrt3)^s<2^{2s/3}.
$$

$s\ge12$ なら $4s-40\ge 2s/3$ なので下界と上界は矛盾します。従って $R\ge9$ です。
<!-- solution-end -->


## 6. 次講への接続

この定理は固定された切断での階数に対する評価です。次講は、近似に使える局所写像の精度や分母の成長を指定し、漸近的な比較を定義します。