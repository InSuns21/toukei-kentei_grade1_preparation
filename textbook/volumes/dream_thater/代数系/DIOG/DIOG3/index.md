# DIOG3 Northcottの有限性とKroneckerの定理

前講では有理点を原始整数座標で測りました。代数的数については整数係数の方程式を使い、高さで係数の大きさを、次数で係数の個数を制限します。

## 1. 有限素点での積

代数的数 $\alpha$ に対し [射影高さ](../DIOG2/index.md#def-diog2-projective-height) を $H(\alpha)=H([\alpha:1])$、$h(\alpha)=\log_2 H(\alpha)$ と書きます。

[代数的元の最小多項式](../../FLD/FLD1/index.md#def-fld1-minimal-polynomial) の分母を払い、係数の最大公約数で割り、先頭係数を正にして [原始多項式](../../RNG/RNG4/index.md#def-rng4-content-polynomial) $F_\alpha$ を得ます。この原始整数係数の代表を以後も最小多項式と呼びますが、モニックな最小多項式とは定数倍だけ異なります。

[単純代数拡大の次数](../../FLD/FLD1/index.md#cor-fld1-simple-extension-degree) によりその次数は $[\mathbb Q(\alpha):\mathbb Q]$ です。

例えば $1/\sqrt2$ は $T^2-1/2$ の根で、有理数ではありません。したがってこの二次式がモニック最小多項式であり、原始整数係数の代表は $2T^2-1$ です。

[素点ごとの局所重み](../DIOG1/index.md#def-diog1-place-weight) の絶対値 $a_v(x)$ は有限素点では非Archimedes絶対値です。一般の体上の絶対値も含めて、ここでは $|\cdot|_v$ と書きます。非Archimedesとは通常の絶対値の公理に加え、$|x+y|_v\le\max(|x|_v,|y|_v)$ が成り立つことです（[非Archimedes三角不等式](../../ANF/ANF9/index.md#prop-anf9-ultrametric)）。係数の絶対値の最大を取ると、次のように多項式の積を扱えます。

<a id="lem-diog3-local-coefficient-product"></a>

<!-- formal-statement-start -->
> **補題（有限素点での係数最大値の乗法性）**
>
> 非Archimedes絶対値 $|\cdot|_v$ を持つ体 $L$ 上の非零多項式 $P=\sum_i p_iT^i$ に対し $\|P\|_v=\max_i|p_i|_v$ と置く。非零多項式 $P,Q$ について

$$
\|PQ\|_v=\|P\|_v\|Q\|_v.
$$
<!-- formal-statement-end -->

### 証明の見取り図

最大値を1に規格化し、剰余体で積が零にならないことを使います。

<!-- proof-start -->
### 証明

最大値を取る非零係数 $p_j,q_k$ で割り、$P'=P/p_j,Q'=Q/q_k$ とします。全係数の絶対値は1以下で、各々に絶対値1の係数があります。

$R=\{x\in L:|x|_v\le1\}$、$\mathfrak m=\{x\in L:|x|_v<1\}$ と置きます。

[非Archimedes三角不等式](../../ANF/ANF9/index.md#prop-anf9-ultrametric)と乗法性から $R$ は環、$\mathfrak m$ はイデアルです。$1\notin\mathfrak m$ なので真のイデアルです。

商環 $R/\mathfrak m$ で非零な剰余類の代表 $x$ は $x\in R\setminus\mathfrak m$、すなわち $|x|_v=1$ を満たします。

すると $|x^{-1}|_v=1$ なので $x^{-1}\in R$ であり、その剰余類が逆元になります。このように商環は体（剰余体）です。

係数を剰余体に移した $P',Q'$ はともに非零多項式であり、その積も非零です。従って $P'Q'$ の少なくとも一係数の絶対値は1です。他の係数は[非Archimedes三角不等式](../../ANF/ANF9/index.md#prop-anf9-ultrametric)により1以下なので $\|P'Q'\|_v=1$。元の尺度に戻すと

$$
\|PQ\|_v=|p_jq_k|_v\|P'Q'\|_v
=|p_j|_v|q_k|_v=\|P\|_v\|Q\|_v.
$$
<!-- proof-end -->

例えば2進絶対値で $P=2T+1,\ Q=T+2$ とすると、係数最大値はともに1です。積 $2T^2+5T+2$ の係数の絶対値は $1/2,1,1/2$ なので、その最大値も1です。

## 2. 高さと最小多項式

複素共役の絶対値は無限素点の寄与を表します。有限素点の寄与は原始性を使って先頭係数に集約できます。

<a id="thm-diog3-minimal-height"></a>

<!-- formal-statement-start -->
> **定理（最小多項式の高さ公式と係数評価）**
>
> 代数的数 $\alpha$ の次数を $d=[\mathbb Q(\alpha):\mathbb Q]$ とする。原始整数係数の最小多項式を $F_\alpha=\sum_{j=0}^d a_jT^j$（$a_d>0$）、その複素根を $\alpha_1,\ldots,\alpha_d$ とすると

$$
H(\alpha)^d=a_d\prod_{i=1}^d\max(1,|\alpha_i|).
$$

> また $0\le k\le d$ について

$$
|a_{d-k}|\le \binom{d}{k}H(\alpha)^d.
$$
<!-- formal-statement-end -->

### 証明の見取り図

高さの局所因子を埋め込みごとに数え、有限素点では係数最大値の乗法性を適用します。

<!-- proof-start -->
### 証明

$K=\mathbb Q(\alpha)$ とします。[局所重みの保存の証明](../DIOG1/index.md#thm-diog1-weight-refinement) により、基礎素点の上の素点 $v$ を誘導する埋め込みは $n_v$ 個です。

埋め込み先は無限素点なら $\mathbb C$、有限素点 $p$ なら $\mathbb Q_p$ の代数閉包です。

[標数0での分離性](../../FLD/FLD2/index.md#cor-fld2-char-zero-algebraic) により最小多項式は重根を持たず、[一段の埋め込み延長](../../FLD/FLD2/index.md#lem-fld2-one-step-field-map) により各根が $\mathbb Q$ 上の埋め込みを一つ定めます。

[射影高さ](../DIOG2/index.md#def-diog2-projective-height) の定義で $[\alpha:1]$ を代入し、$d$ 乗すると

$$
H(\alpha)^d=\prod_v\max(1,a_v(\alpha))^{n_v}.
$$

ここで $v$ は $K$ の素点、$n_v$ は [局所次数](../DIOG1/index.md#def-diog1-place-weight) です。

実埋め込みは一回、複素共役対は二回数えるので無限素点の寄与は $\prod_i\max(1,|\alpha_i|)$ です。ここで $|\cdot|$ は通常の複素絶対値です。

素数 $p$ を固定し、$\mathbb Q_p$ の代数閉包での根を $\beta_{p,i}$（$1\le i\le d$）とします。

$|\cdot|_p$ は [局所重みの保存](../DIOG1/index.md#thm-diog1-weight-refinement) の証明で構成した延長絶対値です。因数分解は

$$
F_\alpha(T)=a_d\prod_{i=1}^d(T-\beta_{p,i})
$$

です。[係数最大値の乗法性](#lem-diog3-local-coefficient-product) から

$$
\max_j|a_j|_p=|a_d|_p\prod_i\max(1,|\beta_{p,i}|_p).
$$

整数係数なので $|a_j|_p\le1$ です。原始性からすべての係数が $p$ で割れることはなく、少なくとも一つの $|a_j|_p$ が1です。従って左辺は1です。

各 $v\mid p$ を誘導する埋め込みでは $|\beta_{p,i}|_p=a_v(\alpha)$ であり、そのような埋め込みは $n_v$ 個あります。埋め込みを数えて有限素点の寄与をまとめると

$$
\prod_{v\mid p}\max(1,a_v(\alpha))^{n_v}=|a_d|_p^{-1}.
$$

全素数で掛ければ正整数 $a_d$ の素因数分解から $\prod_p|a_d|_p^{-1}=a_d$ となり、第一式を得ます。

根から係数を展開すると

$$
a_{d-k}=(-1)^ka_d\sum_{1\le i_1<\cdots<i_k\le d}
\alpha_{i_1}\cdots\alpha_{i_k}.
$$

$k=0$ の積は1です。各項の絶対値は $\prod_i\max(1,|\alpha_i|)$ 以下で、項数は $\binom{d}{k}$ です。三角不等式と第一式から係数評価が従います。
<!-- proof-end -->

例えば $2T^2-1$ の両根は絶対値 $1/\sqrt2$ なので、$H(1/\sqrt2)^2=2$、$h=1/2$ です。

## 3. 有限性

複素数のうち有理数体上代数的なもの全体を $\overline{\mathbb Q}$ と書きます。[射影高さの不変性と非負性](../DIOG2/index.md#thm-diog2-height-invariance) により各数の高さは数体の選択に依存しないので、この集合全体で高さを比較できます。

<a id="thm-diog3-northcott"></a>

<!-- formal-statement-start -->
> **定理（Northcottの有限性）**
>
> 整数 $D\ge1$ と実数 $B\ge1$ を固定すると、集合

$$
\{\alpha\in\overline{\mathbb Q}:
[\mathbb Q(\alpha):\mathbb Q]\le D,\ H(\alpha)\le B\}
$$

> は有限である。さらに固定した整数 $N\ge1$ について、高さ $B$ 以下、座標比の生成体の次数 $D$ 以下の代数的射影点も有限個である。座標比は一つの非零座標を分母として得られる全座標の比である。
<!-- formal-statement-end -->

### 証明の見取り図

係数の整数範囲を制限し、多項式の候補数を有限にします。射影点は座標比へ還元します。

<!-- proof-start -->
### 証明

[係数評価](#thm-diog3-minimal-height) により $d\le D$ の各係数について

$$
|a_{d-k}|\le \binom{d}{k}B^d\le2^DB^D.
$$

$C=\lfloor2^DB^D\rfloor$ と置けば、固定した次数 $d$ について係数列は $(2C+1)^{d+1}$ 通り以下です。各次数 $d$ の多項式の根は高々 $d$ 個なので、数の総数は

$$
\sum_{d=1}^D d(2C+1)^{d+1}
$$

以下です。

射影点 $P=[x_0:\cdots:x_N]$ の非零座標 $x_j$ で割って $y_i=x_i/x_j$ とします。別の非零座標で割った比は $y_i/y_k$ なので、生成する体は変わりません。

[拡大次数の塔の公式](../../FLD/FLD1/index.md#thm-fld1-tower-law) を次の包含関係に適用します。

$$
\mathbb Q\subset\mathbb Q(y_i)\subset\mathbb Q(P)
$$

ここで $\mathbb Q(P)=\mathbb Q(y_0,\ldots,y_N)$ です。塔の公式により

$$
[\mathbb Q(P):\mathbb Q]
=[\mathbb Q(P):\mathbb Q(y_i)][\mathbb Q(y_i):\mathbb Q].
$$

左辺は $D$ 以下、右辺の第一因子は正整数なので各座標比の次数は $D$ 以下です。

[射影高さの不変性と非負性](../DIOG2/index.md#thm-diog2-height-invariance) により、座標を $[y_0:\cdots:y_N]$ として高さを計算できます。$y_j=1$ なので各素点で

$$
\max(1,a_v(y_i))\le\max_k a_v(y_k)
$$

が成り立ちます。正の局所重みで積を取ると

$$
H(y_i)\le H(P)\le B
$$

を得ます。各座標比は第一部の有限集合に属し、非零座標の選択も有限なので結論が従います。
<!-- proof-end -->

次数だけを1に制限しても正整数 $n$ が無限個あり、高さは $n$ です。

高さだけを1に制限すると、全ての1の根 $\exp(2\pi i/m)$（$m\ge1$）が入ります。各素点でその $m$ 乗の絶対値が1だから元の絶対値も1です。両方の制限が必要です。

## 4. 高さ0の特徴付け

非零数のある正整数乗が1になるとき、その数は1の根です。

<a id="thm-diog3-kronecker"></a>

<!-- formal-statement-start -->
> **定理（Kroneckerの定理）**
>
> 代数的数 $\alpha$ について、$h(\alpha)=0$ であることと、$\alpha=0$ または $\alpha$ が1の根であることは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

高さ0の累乗列に有限性を適用して重複を得ます。

<!-- proof-start -->
### 証明

$H(0)=1$ です。また $\alpha^m=1$ なら各素点で $a_v(\alpha)^m=1$ なので $H(\alpha)=1$ です。

逆に $\alpha\ne0,H(\alpha)=1$ とします。$K=\mathbb Q(\alpha)$、$d=[K:\mathbb Q]$ と置きます。$K$ 上で

$$
\max(1,a_v(\alpha^n))=\max(1,a_v(\alpha))^n
$$

なので [射影高さ](../DIOG2/index.md#def-diog2-projective-height) により

$$
H(\alpha^n)=\prod_v\max(1,a_v(\alpha))^{nn_v/d}=H(\alpha)^n=1.
$$

また $\mathbb Q(\alpha^n)\subset K$ なので [塔の公式](../../FLD/FLD1/index.md#thm-fld1-tower-law) により次数は $[K:\mathbb Q]$ 以下です。

[Northcottの有限性](#thm-diog3-northcott) を $D=[K:\mathbb Q],B=1$ で適用すると累乗の集合は有限です。従って $1\le r<s$ で $\alpha^r=\alpha^s$ となり、非零なので $\alpha^{s-r}=1$ です。
<!-- proof-end -->

[代数的整数](../../ANF/ANF1/index.md#ref-anf1-algebraic-integer) の全複素共役の絶対値が1以下なら、[最小多項式による整性判定](../../ANF/ANF1/index.md#thm-anf1-minimal-polynomial) から $a_d=1$ です。[高さ公式](#thm-diog3-minimal-height) により高さ1なので零または1の根です。


## 5. 演習

<a id="ex-diog3-a01"></a>

### DIOG3-A01

- Level: A

$-3/5$ の原始整数係数の最小多項式と高さを求めてください。

<!-- solution-start -->
**詳細解答**

モニック式 $T+3/5$ の分母を払うと $5T+3$。最大公約数は1です。[高さ公式](#thm-diog3-minimal-height) で $H=5\max(1,3/5)=5$、$h=\log_2 5$ です。
<!-- solution-end -->

<a id="ex-diog3-a02"></a>

### DIOG3-A02

- Level: A

$\sqrt3$ の高さを求めてください。

<!-- solution-start -->
**詳細解答**

$T^2-3$ は [Eisensteinの既約判定](../../RNG/RNG4/index.md#thm-rng4-eisenstein) を $p=3$ で満たします。実際、先頭係数1は3で割れず、残りの係数0と−3は3で割れ、定数項−3は9で割れません。

両根は $\pm\sqrt3$、先頭係数1なので [高さ公式](#thm-diog3-minimal-height) で $H^2=3$、$H=\sqrt3$ です。
<!-- solution-end -->

<a id="ex-diog3-a03"></a>

### DIOG3-A03

- Level: A

次数2、高さ2以下の数の原始整数係数の最小多項式の係数範囲を求めてください。

<!-- solution-start -->
**詳細解答**

[係数評価](#thm-diog3-minimal-height) で $H^2\le4$、二項係数は1,2,1です。従って $1\le a_2\le4$、$|a_1|\le8$、$|a_0|\le4$ です。
<!-- solution-end -->

<a id="ex-diog3-a04"></a>

### DIOG3-A04

- Level: A

$i$ と $1/2$ の高さを求め、1の根か判定してください。

<!-- solution-start -->
**詳細解答**

$i$ の式は $T^2+1$ で、実根がないので有理根もありません。[次数2・3の既約判定](../../RNG/RNG4/index.md#prop-rng4-degree23-root) により既約です。

両根 $i,-i$ の絶対値は1です。[高さ公式](#thm-diog3-minimal-height) で $H(i)=1$、実際 $i^4=1$。

$1/2$ の式は $2T-1$ で $H=2$ なので [Kroneckerの定理](#thm-diog3-kronecker) により1の根ではありません。
<!-- solution-end -->

<a id="ex-diog3-b01"></a>

### DIOG3-B01

- Level: B

$2T^2-3$ の2進、3進での係数最大値と、各根の絶対値を1以上に切り上げた値の積を求めてください。

<!-- solution-start -->
**詳細解答**

2進で係数の値は $1/2,1$、3進で $1,1/3$ なので両方とも最大値1です。

[係数最大値の乗法性](#lem-diog3-local-coefficient-product) により根の切り上げ値の積は $1/|2|_p$。2進では2、3進では1です。

実際、根は $\beta^2=3/2$ を満たすので2進で各 $\sqrt2$、3進で各 $1/\sqrt3$ となります。
<!-- solution-end -->

<a id="ex-diog3-b02"></a>

### DIOG3-B02

- Level: B

次数1、高さ2以下の代数的数を列挙してください。

<!-- solution-start -->
**詳細解答**

[原始整数座標による射影高さの計算](../DIOG2/index.md#thm-diog2-rational-height) により既約分数 $a/b$（$b>0$）では高さ $\max(|a|,b)$。

$b=1$ なら $-2,-1,0,1,2$、$b=2$ なら互いに素で $a=-1,1$。合計7個です。
<!-- solution-end -->

<a id="ex-diog3-b03"></a>

### DIOG3-B03

- Level: B

$1-\sqrt2$ は絶対値1未満の代数的整数ですが、1の根ではないことを示してください。

<!-- solution-start -->
**詳細解答**

$\alpha=1-\sqrt2$ と置くと、$(\alpha-1)^2=2$ から式は $T^2-2T-1$ です。

[有理根の判定](../../RNG/RNG4/index.md#thm-rng4-rational-root) により有理根候補は $\pm1$ だけですが、代入値はそれぞれ $-2,2$ です。

[次数2・3の既約判定](../../RNG/RNG4/index.md#prop-rng4-degree23-root) により既約です。またモニック整数係数式なので代数的整数です。

共役 $1+\sqrt2$ は1より大きく、$|1-\sqrt2|=\sqrt2-1<1$。

[高さ公式](#thm-diog3-minimal-height) で $H^2=1+\sqrt2>1$ なので [Kroneckerの定理](#thm-diog3-kronecker) から1の根ではありません。
<!-- solution-end -->

<a id="ex-diog3-c01"></a>

### DIOG3-C01

- Level: C

固定した正整数 $D$ に対して、次数 $D$ 以下の非零代数的数で1の根でないものの対数高さには正の一様下界が存在することを示してください。

<!-- solution-start -->
**詳細解答**

[Kroneckerの定理](#thm-diog3-kronecker) により対数高さは正です。$0<h\le1$ の対象は $H\le2$ なので [Northcottの有限性](#thm-diog3-northcott) を $B=2$ で適用すると有限です。

空集合なら下界1を取れます。空でなければ有限個の正数の最小値 $\delta>0$ を取り、$h>1$ の対象も含めて $h\ge\min(1,\delta)>0$ です。次数に依存しない下界はこの証明では得られません。
<!-- solution-end -->

次講では最小多項式の根の積を一般の多項式に広げます。
