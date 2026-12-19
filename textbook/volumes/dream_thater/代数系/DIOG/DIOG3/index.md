# DIOG3 Northcottの有限性とKroneckerの定理

前講では有理点を原始整数座標で測りました。代数的数については整数係数の方程式を使い、高さで係数の大きさを、次数で係数の個数を制限します。

## 1. 有限素点での積

代数的数 $\alpha$ に対し [射影高さ](../DIOG2/index.md#def-diog2-projective-height) を $H(\alpha)=H([\alpha:1])$、$h(\alpha)=\log_2 H(\alpha)$ と書きます。

[代数的元の最小多項式](../../FLD/FLD1/index.md#def-fld1-minimal-polynomial) の分母を払い、係数の最大公約数で割り、先頭係数を正にして [原始多項式](../../RNG/RNG4/index.md#def-rng4-content-polynomial) $F_\alpha$ を得ます。例えば $1/\sqrt2$ に対しては $2T^2-1$ です。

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

$R=\{x\in L:|x|_v\le1\}$、$\mathfrak m=\{x\in L:|x|_v<1\}$ と置きます。非Archimedes三角不等式と乗法性から $R$ は環、$\mathfrak m$ はイデアルです。絶対値1の元の逆元も $R$ に属するので $R/\mathfrak m$ は体です。

係数を商体に移した $P',Q'$ はともに非零多項式であり、その積も非零です。従って $P'Q'$ の少なくとも一係数の絶対値は1です。他の係数は非Archimedes三角不等式により1以下なので $\|P'Q'\|_v=1$。元の尺度に戻すと結論を得ます。
<!-- proof-end -->

