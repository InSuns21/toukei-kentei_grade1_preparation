# DIOG4 多項式の高さ・Mahler測度・結果式

前講では最小多項式の根の大きさの積から代数的数の高さを取り出しました。多項式を掛ける場合や共通根を調べる場合にも、根と係数を結ぶ評価が役立ちます。本講では非零の一変数整数係数多項式を中心に扱います。

## 1. 係数と根の二つの尺度

係数列を射影座標と見れば、共通倍を変えても高さは変わりません。一方、積を評価するときは共通倍を残した係数の最大値も使います。

<a id="def-diog4-polynomial-height"></a>

<!-- formal-statement-start -->
> **定義（多項式の係数高さ）**
>
> 非零多項式 $F=\sum_{j=0}^n a_jT^j\in\mathbb Z[T]$ に対し、係数最大値を $C(F)=\max_j|a_j|$ とする。$g=\gcd(|a_0|,\ldots,|a_n|)>0$ に対し係数高さを

$$
H_{\rm coeff}(F)=C(F)/g,\qquad
h_{\rm coeff}(F)=\log_2 H_{\rm coeff}(F)
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog4-polynomial-height -->
**定義の確認**：$F=6T^2-4T+2$ は非零で、整数係数の最大値は6、最大公約数は2です。従って $H_{\rm coeff}=3$。$F/2=3T^2-2T+1$ の最大係数も3です。定数多項式5なら $C=5,g=5,H_{\rm coeff}=1$ です。
<!-- definition-example-end -->

$n\ge1$ では [原始整数座標による射影高さの計算](../DIOG2/index.md#thm-diog2-rational-height) を係数列に適用したものです。非零有理係数多項式にも分母を払って拡張できます。

複素数上で $F$ を一次因子へ分解します。単位円内の根の大きさは1に切り上げ、外側の根の大きさを掛けます。先頭係数の絶対値を残すことで積の計算が容易になります。

<a id="def-diog4-mahler"></a>

<!-- formal-statement-start -->
> **定義（Mahler測度）**
>
> 非零複素係数多項式 $F=a_n\prod_{i=1}^n(T-\alpha_i)$（$a_n\ne0$、根は重複度込み）について

$$
M(F)=|a_n|\prod_{i=1}^n\max(1,|\alpha_i|),
\qquad m(F)=\log_2 M(F)
$$

> とする。$n=0$ の空積は1とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog4-mahler -->
**定義の確認**：$F=2(T-3)(T-1/2)=2T^2-7T+3$ は先頭係数2、根 $3,1/2$ を持つので $M(F)=2\cdot3\cdot1=6$、$m(F)=\log_2 6$ です。定数 $-2$ なら $M=2$ です。
<!-- definition-example-end -->

## 2. 積と係数の評価

<a id="prop-diog4-mahler-product"></a>

<!-- formal-statement-start -->
> **命題（Mahler測度の乗法性）**
>
> 非零複素係数多項式 $F,G$ について

$$
M(FG)=M(F)M(G),\qquad m(FG)=m(F)+m(G).
$$
<!-- formal-statement-end -->

### 証明の見取り図

積では根のリストを連結し、先頭係数を掛けます。

<!-- proof-start -->
### 証明

$F=a\prod_i(T-\alpha_i)$、$G=b\prod_j(T-\beta_j)$ なら $FG=ab\prod_i(T-\alpha_i)\prod_j(T-\beta_j)$ です。根が重なるときも重複度を足して数えます。[Mahler測度](#def-diog4-mahler) に代入すると

$$
M(FG)=|ab|\prod_i\max(1,|\alpha_i|)
\prod_j\max(1,|\beta_j|)=M(F)M(G).
$$

全て正なので対数を取れます。
<!-- proof-end -->

整数係数なら先頭係数の絶対値が1以上なので $M(F)\ge1$ です。前講の [最小多項式の高さ公式](../DIOG3/index.md#thm-diog3-minimal-height) は $M(F_\alpha)=H(\alpha)^d$ と書けます。

逆に係数だけから $M(F)$ を抑えることもできます。複素円周上の平均対数を利用します。根が円周に乗ると対数が発散する点が生じるため、半径 $r>1$ で計算してから1へ近づけます。

<a id="thm-diog4-coefficient-bounds"></a>

<!-- formal-statement-start -->
> **定理（Mahler測度と係数最大値の比較）**
>
> 非零複素係数多項式 $F=\sum_{j=0}^na_jT^j$ に対し $C(F)=\max_j|a_j|$ と書く。このとき

$$
2^{-n}C(F)\le M(F)\le
\left(\sum_{j=0}^n|a_j|^2\right)^{1/2}
\le\sqrt{n+1}\,C(F).
$$
<!-- formal-statement-end -->

### 証明の見取り図

下界は根から係数を展開して得ます。上界は平均対数を平均二乗で抑え、半径を1へ近づけます。

<!-- proof-start -->
### 証明

根から展開すると $a_{n-k}$ は $(-1)^ka_n$ と $k$ 個の根の積の和です。各積に $|a_n|$ を掛けた絶対値は $M(F)$ 以下なので

$$
|a_{n-k}|\le \binom{n}{k}M(F)\le2^nM(F).
$$

最大を取ると下界が従います。

上界のため、$r>1$ を全根の絶対値と異なるように選びます。まず $|z|<1$ について

$$
\log_2|1-z|=-\frac1{\ln2}
\operatorname{Re}\sum_{\ell=1}^{\infty}\frac{z^\ell}{\ell}.
$$

これは幾何級数から導けます。実際、$s\in[0,1]$ で $\ln|1-sz|$ を微分すると $\operatorname{Re}(-z/(1-sz))$ となり、幾何級数は一様収束するので項別積分で上式になります。

$|\alpha|<r$ なら $re^{it}-\alpha=re^{it}(1-(\alpha/r)e^{-it})$ と分解します。上の級数の各非定数項は $0\le t\le2\pi$ で平均0です。一様絶対収束により項別積分できるので、対数絶対値の平均は $\log_2 r$ です。

$|\alpha|>r$ なら $re^{it}-\alpha=-\alpha(1-(r/\alpha)e^{it})$ と分解し、同じ積分で平均 $\log_2|\alpha|$ を得ます。全根について足すと

$$
\frac1{2\pi}\int_0^{2\pi}\log_2|F(re^{it})|\,dt
=\log_2\left(|a_n|\prod_i\max(r,|\alpha_i|)\right).
$$

$A=(2\pi)^{-1}\int_0^{2\pi}|F(re^{it})|^2dt>0$ とします。$\ln u\le u-1$（$u>0$、両辺の差は $u=1$ で最小）を $u=|F(re^{it})|^2/A$ に適用して平均すると、$\ln u$ の平均は0以下です。よって上の平均対数は $(1/2)\log_2 A$ 以下です。

$F(re^{it})=\sum_j a_jr^je^{ijt}$ の絶対値を二乗して展開すると

$$
A=\sum_{j,k=0}^n a_j\overline{a_k}r^{j+k}
\frac1{2\pi}\int_0^{2\pi}e^{i(j-k)t}\,dt
=\sum_{j=0}^n|a_j|^2r^{2j}.
$$

積分は $j=k$ なら1、それ以外なら0だからです。従って

$$
|a_n|\prod_i\max(r,|\alpha_i|)
\le\left(\sum_{j=0}^n|a_j|^2r^{2j}\right)^{1/2}.
$$

有限個の根の絶対値を避けて $r$ を1へ近づけると両辺は連続なので所望の上界を得ます。最後の評価は $|a_j|^2\le C(F)^2$ から従います。
<!-- proof-end -->

例えば $F=(T+1)^2=T^2+2T+1$ は $M(F)=1,C(F)=2$ であり、$1/2\le1\le\sqrt6$ です。係数の増大と根の大きさの増大は同じではありません。

