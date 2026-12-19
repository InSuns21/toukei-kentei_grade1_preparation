# DIOG4 多項式の高さ・Mahler測度・結果式

前講では最小多項式の根の大きさの積から代数的数の高さを取り出しました。多項式を掛ける場合や共通根を調べる場合にも、根と係数を結ぶ評価が役立ちます。本講では非零の一変数整数係数多項式を中心に扱います。

## 1. 係数と根の二つの尺度

NDA7の[多項式の高さ](../../NDA/NDA7/index.md#def-nda7-polynomial-height) を一変数整数係数多項式に適用し、その記号 $H(F)$ を本講では $C(F)$ と書きます。この量は整数倍で変わります。一方、係数列を射影座標と見れば共通倍を変えても高さは変わりません。そこで共通因子を除いた尺度も導入します。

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

まず、多項式を掛けたときに測度がどのように変わるかを確認します。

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

整数係数なら先頭係数の絶対値が1以上なので $M(F)\ge1$ です。前講の [最小多項式の高さ公式と係数評価](../DIOG3/index.md#thm-diog3-minimal-height) は $M(F_\alpha)=H(\alpha)^d$ と書けます。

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

## 3. 共通根を一つの数で検出する

二つの非零多項式が共通根を持つかどうかを、根そのものを計算せず係数から判定したいとします。次数 $n,m\ge1$ の多項式 $F,G$ について、次数 $m$ 未満の $U$ と次数 $n$ 未満の $V$ を選び、$UF+VG$ を作ります。この線形写像の行列は係数だけで決まります。

<a id="def-diog4-resultant"></a>

<!-- formal-statement-start -->
> **定義（結果式）**
>
> $F,G\in\mathbb C[T]$ の次数をそれぞれ $n,m\ge1$ とする。線形写像

$$
(U,V)\longmapsto UF+VG
$$

> の定義域を次数 $m$ 未満および次数 $n$ 未満の多項式空間の直和、値域を次数 $n+m$ 未満の多項式空間とする（零多項式を含む）。各空間で高次から低次へ並べた単項式基底を用い、定義域は $U$ 側を先に置く。この正方行列の行列式を $\operatorname{Res}(F,G)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog4-resultant -->
**定義の確認**：$F=2T-1,G=T-3$ はともに次数1なので、$U,V$ は定数、$UF+VG=(2U+V)T-U-3V$ です。指定された基底順で係数行列は

$$
\begin{pmatrix}2&1\\-1&-3\end{pmatrix},
\qquad \operatorname{Res}(F,G)=-6+1=-5.
$$

定義域と値域はともに次元2です。
<!-- definition-example-end -->

## 4. 結果式の根による計算

<a id="thm-diog4-resultant-product"></a>

<!-- formal-statement-start -->
> **定理（結果式の根の積公式）**
>
> $F=a\prod_{i=1}^n(T-\alpha_i)$、$G=b\prod_{j=1}^m(T-\beta_j)$ を次数 $n,m\ge1$ の複素係数多項式とし、根は重複度込みで数える。このとき

$$
\operatorname{Res}(F,G)
=a^m\prod_iG(\alpha_i)
=a^mb^n\prod_{i,j}(\alpha_i-\beta_j).
$$

> 従って結果式が零であることと、両者が共通根を持つことは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

値域を $F$ による商と余りで分解します。余りに $G$ を掛ける作用は、根が相異なるとき各根での評価値の座標で対角化できます。重根の場合は極限を取ります。

<!-- proof-start -->
### 証明

まず $F$ の根は相異なるとします。[体上の多項式の除法](../../RNG/RNG4/index.md#thm-rng4-division-algorithm) により値域の元は一意に $FQ+R$（$\deg Q<m,\deg R<n$）と書けます。写像 $(Q,R)\mapsto FQ+R$ の行列は高次からの基底順で、左上の $m\times m$ ブロックは対角が $a$ の三角行列、右上は零、右下は単位行列です。従って行列式は $a^m$ です。

$VG=FQ_V+R_V$ と割り算します。$(U,V)\mapsto UF+VG$ は商・余り座標では $(U+Q_V,R_V)$ となり、その行列は左上が単位行列、左下が零、右下が $V\mapsto R_V$ の行列です。

次数 $n$ 未満の多項式を $(V(\alpha_1),\ldots,V(\alpha_n))$ に写すと線形同型になります。核の元は相異なる $n$ 個の根を持つ次数 $n$ 未満の多項式なので零であり、双方の次元が $n$ だからです。

$R_V(\alpha_i)=V(\alpha_i)G(\alpha_i)$ なので、この座標で右下の作用は対角成分 $G(\alpha_i)$ を持ちます。基底変換は行列式を変えないため、[結果式の定義](#def-diog4-resultant) より

$$
\operatorname{Res}(F,G)=a^m\prod_iG(\alpha_i).
$$

重根があるときは、根のリストを相異なる複素数のリストへ近づけた列を取り、先頭係数 $a$ を固定して対応する多項式を作ります。根から係数への写像も、係数行列の行列式も多項式で連続です。従って相異なる根の場合の等式の両辺の極限を取れば重根の場合も成立します。

最後に $G(\alpha_i)=b\prod_j(\alpha_i-\beta_j)$ を代入します。$a,b$ は非零なので積が零となる条件はある $\alpha_i=\beta_j$ が成立することです。
<!-- proof-end -->

## 5. 整数性から下界を得る

整数係数の場合は [結果式](#def-diog4-resultant) の行列が整数行列なので、行列式も整数です。共通根を持たなければ絶対値1以上となり、一方で根の大きさから上界も得られます。

<a id="thm-diog4-resultant-bound"></a>

<!-- formal-statement-start -->
> **定理（整数係数多項式の結果式評価）**
>
> 次数 $n,m\ge1$ の整数係数多項式 $F,G$ が共通複素根を持たないとする。このとき

$$
1\le|\operatorname{Res}(F,G)|
\le 2^{nm}M(F)^mM(G)^n.
$$
<!-- formal-statement-end -->

### 証明の見取り図

非零整数であることから下界を得ます。上界は根の差をそれぞれの根の大きさから抑え、全ての組について掛けます。

<!-- proof-start -->
### 証明

[結果式の根の積公式](#thm-diog4-resultant-product) により行列式は非零なので下界1を得ます。

各 $i,j$ に対して $A_i=\max(1,|\alpha_i|)$、$B_j=\max(1,|\beta_j|)$ とすると $A_i,B_j\ge1$ なので

$$
|\alpha_i-\beta_j|\le A_i+B_j\le2A_iB_j.
$$

これを [根の積公式](#thm-diog4-resultant-product) に代入します。$A_i$ は $j$ を動かすと $m$ 回、$B_j$ は $i$ を動かすと $n$ 回現れます。従って

$$
|\operatorname{Res}(F,G)|
\le2^{nm}|a|^m|b|^n
\prod_iA_i^m\prod_jB_j^n
=2^{nm}M(F)^mM(G)^n.
$$

共通根があれば結果式は零となり、上界は維持されますが下界1は失われます。
<!-- proof-end -->

[係数最大値との比較](#thm-diog4-coefficient-bounds) を代入すれば上界は係数だけで計算できます。$F,G$ がともに原始整数係数なら係数最大値は係数高さそのものです。一般の整数係数では共通因子も含めなければなりません。


## 6. 演習

<a id="ex-diog4-a01"></a>

### DIOG4-A01

- Level: A

$F=4T^2-10T+4$ の $C(F),H_{\rm coeff}(F),M(F)$ を求めてください。

<!-- solution-start -->
**詳細解答**

最大値10、最大公約数2なので [係数高さ](#def-diog4-polynomial-height) は5です。$F=4(T-2)(T-1/2)$ より [Mahler測度](#def-diog4-mahler) は $4\cdot2\cdot1=8$ です。
<!-- solution-end -->

<a id="ex-diog4-a02"></a>

### DIOG4-A02

- Level: A

$M((T-2)^3(T+1)^2)$ を求めてください。

<!-- solution-start -->
**詳細解答**

各一次因子の先頭係数は1、根の絶対値は2と1です。[Mahler測度の乗法性](#prop-diog4-mahler-product) により $2^3\cdot1^2=8$ です。
<!-- solution-end -->

<a id="ex-diog4-a03"></a>

### DIOG4-A03

- Level: A

$F=T^2+3T+2$ に対して係数比較の上下界を計算し、実際の値を確認してください。

<!-- solution-start -->
**詳細解答**

$C=3,n=2$、係数の二乗和は $1+9+4=14$。[係数比較](#thm-diog4-coefficient-bounds) により $3/4\le M\le\sqrt{14}$ です。因数分解 $(T+1)(T+2)$ から $M=2$ となり範囲内です。
<!-- solution-end -->

<a id="ex-diog4-a04"></a>

### DIOG4-A04

- Level: A

$F=3T-2,G=2T+1$ の結果式を行列式と根の積の両方から求めてください。

<!-- solution-start -->
**詳細解答**

[結果式](#def-diog4-resultant) の行列は $\begin{pmatrix}3&2\\-2&1\end{pmatrix}$ なので行列式は $3+4=7$。根は $2/3,-1/2$、[根の積公式](#thm-diog4-resultant-product) では $3\cdot2(2/3+1/2)=7$ です。
<!-- solution-end -->

<a id="ex-diog4-b01"></a>

### DIOG4-B01

- Level: B

$F=T^2-2,G=T-1$ の結果式を計算し、整数下界と上界を検算してください。

<!-- solution-start -->
**詳細解答**

[根の積公式](#thm-diog4-resultant-product) により $(\sqrt2-1)(-\sqrt2-1)=1-2=-1$。$M(F)=2,M(G)=1,n=2,m=1$ なので [結果式評価](#thm-diog4-resultant-bound) の上界は $2^2\cdot2^1\cdot1^2=8$、実際 $1\le1\le8$ です。
<!-- solution-end -->

<a id="ex-diog4-b02"></a>

### DIOG4-B02

- Level: B

$F=(T-1)^2,G=T+2$ の結果式を行列式と根の積で計算してください。

<!-- solution-start -->
**詳細解答**

$U$ は定数、$V=v_1T+v_0$ です。$UF+VG$ の係数列は $(U+v_1,-2U+2v_1+v_0,U+2v_0)$。 [結果式](#def-diog4-resultant) の行列は

$$
\begin{pmatrix}1&1&0\\-2&2&1\\1&0&2\end{pmatrix}
$$

で、行列式は $4-(-4-1)=9$ です。[根の積公式](#thm-diog4-resultant-product) でも $G(1)^2=3^2=9$。重根を一度しか数えないと3になり誤りです。
<!-- solution-end -->

<a id="ex-diog4-b03"></a>

### DIOG4-B03

- Level: B

次数 $n,m\ge1$ の非零整数係数多項式 $F,G$ と非零整数 $c,d$ について $\operatorname{Res}(cF,dG)$ を $\operatorname{Res}(F,G)$ で表してください。

<!-- solution-start -->
**詳細解答**

根は変わらず先頭係数だけが $ca,db$ になります。[根の積公式](#thm-diog4-resultant-product) に代入すると $(ca)^m(db)^n\prod_{i,j}(\alpha_i-\beta_j)=c^md^n\operatorname{Res}(F,G)$ です。共通根がある場合も両辺が零で成立します。係数高さの尺度不変性と結果式の尺度変化を区別します。
<!-- solution-end -->

<a id="ex-diog4-c01"></a>

### DIOG4-C01

- Level: C

$\alpha$ を次数 $n\ge2$ の代数的数、$F$ をその原始整数係数の最小多項式、$b$ を正整数、$a$ を整数とします。$G=bT-a$ を用いて

$$
|\alpha-a/b|\ge
\frac{1}{2^{n-1}b^nM(F)\max(1,|a/b|)^{n-1}}
$$

を示してください。

<!-- solution-start -->
**詳細解答**

$F$ は $\mathbb Q$ 上既約で次数2以上なので有理根を持たず、$G$ と共通根を持ちません。$F=A\prod_i(T-\alpha_i)$、$\alpha_1=\alpha$ とします。[根の積公式](#thm-diog4-resultant-product) と整数性により

$$
1\le|\operatorname{Res}(F,G)|
=|A|b^n|\alpha-a/b|\prod_{i=2}^n|\alpha_i-a/b|.
$$

$B=\max(1,|a/b|)$ とすれば各 $i\ge2$ について $|\alpha_i-a/b|\le2B\max(1,|\alpha_i|)$ です。従って残りの積は

$$
(2B)^{n-1}\prod_{i=2}^n\max(1,|\alpha_i|)
\le(2B)^{n-1}M(F)/|A|.
$$

これを代入すると $1\le b^n|\alpha-a/b|(2B)^{n-1}M(F)$。正の因子で割れば結論を得ます。[最小多項式の高さ公式と係数評価](../DIOG3/index.md#thm-diog3-minimal-height) により $M(F)=H(\alpha)^n$ とも書けます。分母の $n$ 乗は結果式が全共役での値の積だから現れます。
<!-- solution-end -->

次講では因子と有理関数を用いた局所Weil関数へ進みます。
