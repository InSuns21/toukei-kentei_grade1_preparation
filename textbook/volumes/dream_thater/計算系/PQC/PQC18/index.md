# PQC18 符号ベース暗号

前講では、誤りの重みを制限すると線形方程式の解を一意にできることを学びました。しかし一般の行列に対してその低重み解を効率よく求められるとは限りません。ここでは秘密情報を持つ人だけが利用できる復号構造を公開鍵暗号へ組み込むMcEliece型と、公開の訂正符号を別に使うHQC型を比較します。

全ての二元ベクトルを列とし、加減算は法2です。重みは[PQC17のHamming重み](../PQC17/index.md#def-pqc17-hamming) を用います。

## 1. 秘密の復号算法を隠す

長さ $n$、次元 $k$、最小距離 $d$ の二元線形符号 $C$ を選びます。$2t<d$ とし、秘密の構造によって $t$ 誤り以下の受信語を効率的に復号できると仮定します。単に [一意訂正半径の定理](../PQC17/index.md#thm-pqc17-unique-decoding) が成立するだけでは効率は得られないことが重要です。

可逆な $k\times k$ 行列 $S$ は情報語の基底を混ぜ、[置換行列](../../DOPT/DOPT4/index.md#def-dopt4-permutation-matrix) $P$ は $n$ 個の座標を並べ替えます。各行・各列に1が一つだけある0–1行列を、ここでは成分を二元体の元とみなして使います。座標を並べ替えるだけなので重みを保存します。

<a id="def-pqc18-mceliece"></a>

<!-- formal-statement-start -->
> **定義（McEliece型公開鍵暗号の代数模型）**
>
> 長さ $n$、次元 $k$、最小距離 $d$ の二元線形符号 $C$ と整数 $t\ge0$ が $2t<d$ を満たすとする。重み $t$ 以下の誤りを訂正できる秘密算法があると仮定する。
>
> [生成行列](../PQC17/index.md#def-pqc17-linear-code) $G\in\mathbb F_2^{n\times k}$、可逆行列 $S\in\mathbb F_2^{k\times k}$、置換行列 $P\in\mathbb F_2^{n\times n}$ を用いる。公開鍵を $G_{\rm pub}=PGS$、秘密鍵を $S,P$ と $C$ の効率的な訂正算法とする。
>
> 情報語 $m\in\mathbb F_2^k$ に対し重み $t$ 以下の誤り $e$ を選び、暗号文を

$$
r=G_{\rm pub}m+e
$$

> とする。受信側は $P^{-1}r$ を $C$ の算法で訂正し、得られた符号語から $Sm$ を求め、最後に $S^{-1}$ を掛ける。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc18-mceliece -->
**定義の確認**：反復符号 $G=(1,1,1)^T$、$S=(1)$、$P$ は第1・第2座標を交換する行列、$t=1$ とします。$G_{\rm pub}=111$ で $m=1,e=100$ を選ぶと $r=011$。$P^{-1}r=101$ となり多数決で $111$ に訂正し、唯一の情報語1を得ます。これは復号の例であって秘密構造が隠れる例ではありません。
<!-- definition-example-end -->

<a id="thm-pqc18-mceliece-correctness"></a>

<!-- formal-statement-start -->
> **定理（McEliece型暗号の正当性）**
>
> [McEliece型暗号](#def-pqc18-mceliece) の条件のもと、任意の $m$ と重み $t$ 以下の誤り $e$ に対して、指定された訂正算法が正しく動作するなら復号出力は $m$ となる。
<!-- formal-statement-end -->

### 証明の見取り図

置換を戻しても誤りの重みは増えず、秘密の算法を適用できます。

<!-- proof-start -->
### 証明

公開鍵を代入し、

$$
P^{-1}r=GS m+P^{-1}e
$$

を得ます。$GS m$ は $C$ の符号語で、置換により $\operatorname{wt}(P^{-1}e)=\operatorname{wt}(e)\le t$ です。[一意訂正半径](../PQC17/index.md#thm-pqc17-unique-decoding) から距離 $t$ 以下の符号語はこの一語だけです。仮定した秘密算法がそれを出力します。$G$ の列は独立なので $Gm'=GS m$ の解は唯一で $m'=Sm$。可逆性から $S^{-1}m'=m$ です。
<!-- proof-end -->

公開鍵がランダムな行列に見えるか、秘密の復号構造が復元されにくいか、ランダムに加えた誤りを公開鍵から除去できないかは、上の正当性とは別の安全性の問題です。固定の玩具符号では公開復号できるので、この構成だけから安全性は従いません。

## 2. 誤りそのものを暗号化する

符号語でなく誤りのシンドロームを送るNiederreiter型を考えます。$H$ は $C$ の検査行列とし、$U$ は可逆な $(n-k)\times(n-k)$ 行列です。McEliece型と同じ座標変換 $P$ を使うと公開符号は $PC$ になります。

<a id="def-pqc18-niederreiter"></a>

<!-- formal-statement-start -->
> **定義（Niederreiter型暗号の代数模型）**
>
> 長さ $n$、次元 $k$、最小距離 $d$ の二元線形符号 $C$ と整数 $t\ge0$ が $2t<d$ を満たすとする。$H$ はその検査行列、$P$ は $n$ 次の置換行列、$U$ は $n-k$ 次の可逆行列とする。
>
> $H_{\rm pub}=UHP^{-1}$ を公開する。入力は重み $t$ 以下のベクトル $e$、暗号文は

$$
s=H_{\rm pub}e
$$

> である。秘密鍵は $U,P$ と、$C$ の重み $t$ 以下の誤りをシンドロームから回復する算法を持つ。復号では $U^{-1}s$ から低重み解 $e'$ を求め、$Pe'$ を返す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc18-niederreiter -->
**定義の確認**：$C$ を反復符号、$H$ の列を $10,11,01$、$P$ を第1・第2座標交換、$U$ を第1・第2行交換とします。公開行列の列は $11,01,10$。入力 $e=100$ は重み1、$s=11$ です。$U^{-1}s=11$ は秘密行列の第2列に対応するので $e'=010$。$Pe'=100$ が入力に戻ります。実方式では通常、誤りの重みをちょうど $t$ に固定します。
<!-- definition-example-end -->

<a id="thm-pqc18-niederreiter-correctness"></a>

<!-- formal-statement-start -->
> **定理（Niederreiter型暗号の正当性）**
>
> [Niederreiter型暗号](#def-pqc18-niederreiter) で $2t<d_{\min}(C)$ とし、秘密算法が重み $t$ 以下の解を返すものとする。任意の重み $t$ 以下の入力 $e$ について復号は $e$ を返す。
<!-- formal-statement-end -->

### 証明の見取り図

公開シンドロームの行変換を戻すと、秘密符号の低重み復号問題になります。

<!-- proof-start -->
### 証明

暗号文の定義より

$$
U^{-1}s=HP^{-1}e.
$$

$P^{-1}e$ は重み $t$ 以下です。[低重みシンドロームの単射性](../PQC17/index.md#thm-pqc17-syndrome-unique) により、これが同じシンドロームを持つ唯一の重み $t$ 以下のベクトルです。秘密算法の出力 $e'$ は従って $P^{-1}e$ で、$Pe'=e$ です。
<!-- proof-end -->

秘密側に受信語を訂正する算法だけがある場合でも、$H$ は全行ランクなので $Hr=s'$ の解 $r$ を行基本変形で一つ選べます。低重み誤り $e'$ が存在すれば $H(r+e')=0$ なので $r+e'$ は符号語です。$r$ を訂正して得た符号語を $c'$ とすると $r+c'=e'$ で、シンドロームからの復号が実現します。

公開行列についても $H_{\rm pub}G_{\rm pub}=UHG S=0$。両行列のランクは可逆変換で保存されます。従って [生成行列と検査行列の判定](../PQC17/index.md#thm-pqc17-orthogonality) により、二つは同じ公開符号の生成行列と検査行列です。McEliece暗号文のシンドロームは

$$
H_{\rm pub}r=H_{\rm pub}e
$$

となり、暗号文の復号を低重み解の探索に帰着できます。逆に任意の有効なシンドロームについて公開方程式を解いて受信語を作り、公開符号の訂正算法が使えれば誤りも得られます。この対応は探索問題の関係であり、それだけでは選択暗号文安全性の証明ではありません。

## 3. 二元Goppa符号の代数的構造

秘密の効率的な復号を可能にする符号を、有限体上の多項式を使って構成します。ここでは二元体を含む有限体 $F=\mathbb F_{2^m}$ を使います。標数2なので全ての元 $a$ について $a+a=0$ です。$g(z)\in F[z]$ を多項式とし、$F[z]/(g)$ は多項式を $g$ で割った余りを元とする環です。$g(\alpha)\ne0$ なら $z-\alpha$ と $g$ は互いに素であり、Euclidの算法によるBézout等式から $z-\alpha$ の逆元がこの環に存在します。

<a id="def-pqc18-goppa"></a>

<!-- formal-statement-start -->
> **定義（二元Goppa符号）**
>
> $F=\mathbb F_{2^m}$、相異なる $\alpha_1,\ldots,\alpha_n\in F$、次数 $t\ge1$ の多項式 $g\in F[z]$ を取り、全ての $i$ で $g(\alpha_i)\ne0$ とする。二元Goppa符号は

$$
\Gamma(L,g)=
\left\{c\in\mathbb F_2^n:
\sum_{i=1}^n\frac{c_i}{z-\alpha_i}=0
\ \text{in }F[z]/(g)\right\},
$$

> ただし $L=(\alpha_1,\ldots,\alpha_n)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc18-goppa -->
**定義の確認**：$F=\mathbb F_2[a]/(a^2+a+1)$ とします。二次式は0と1でともに値1なので既約で、この商は4元の体です。$a^2=a+1,a(a+1)=1$。$L=(1,a,a+1),g(z)=z$ とすれば各点で $g$ は非零です。商 $F[z]/(z)$ では $z=0$ なので検査式は $c_1+(a+1)c_2+ac_3=0$。基底 $1,a$ で展開すると $c_1+c_2=0,c_2+c_3=0$ で、符号は $000,111$ の二語です。
<!-- definition-example-end -->

検査式は二元体上の線形写像です。各逆元の余りは次数 $t$ 未満で、係数一つは $F$ の元、すなわち $m$ 個のビットで表せます。従って検査式は最大 $mt$ 本の二元線形方程式になり、次元は少なくとも $n-mt$ です。冗長な行を除けば [検査行列](../PQC17/index.md#def-pqc17-check) を得ます。

Goppa多項式が重複因子を持たないという条件には大きな意味があります。重複因子を持たない（平方因子を持たない）とは、既約多項式の二乗で割り切れないことです。この条件で訂正能力が上がります。

<a id="thm-pqc18-goppa-distance"></a>

<!-- formal-statement-start -->
> **定理（平方因子を持たない二元Goppa符号の距離下界）**
>
> [二元Goppa符号](#def-pqc18-goppa) で $g$ が平方因子を持たず、次数 $t$ であるとする。任意の非零符号語の重みは $2t+1$ 以上である。符号が正の次元を持つ場合、最小距離も $2t+1$ 以上となる。
<!-- formal-statement-end -->

### 証明の見取り図

非零座標に対応する一次因子を掛けた多項式の導関数が検査式に現れます。標数2で導関数が平方になるため、$g$ の一倍の条件から二倍の次数が必要になります。

<!-- proof-start -->
### 証明

非零符号語 $c$ の台を $I$、重みを $w=|I|\ge1$ とします。誤り位置を根に持つ多項式

$$
\Lambda(z)=\prod_{i\in I}(z-\alpha_i)
$$

を作ります。形式微分は $z^j$ を $jz^{j-1}$ に写し、係数の整数 $j$ は体の標数で解釈します。積の法則は単項式で $(z^{a+b})'=(a+b)z^{a+b-1}$ となることを確認し、線形性で一般の多項式に拡張できます。これを繰り返し適用すると

$$
\Lambda'(z)=\sum_{i\in I}\prod_{j\in I,\ j\ne i}(z-\alpha_j).
$$

各一次因子は $g$ と互いに素なので商環で可逆です。従って

$$
\Lambda'\Lambda^{-1}
=\sum_{i\in I}(z-\alpha_i)^{-1}=0
\quad\text{in }F[z]/(g).
$$

最後の等号は符号の定義です。$\Lambda$ を掛ければ $g\mid\Lambda'$ です。また任意の $i\in I$ で

$$
\Lambda'(\alpha_i)=\prod_{j\in I,\ j\ne i}(\alpha_i-\alpha_j)\ne0
$$

なので $\Lambda'$ は零多項式ではありません。

標数2では偶数次数の項の微分は0、奇数次数の項の微分は偶数次数になります。有限体 $F$ の二乗写像は単射です。実際 $u^2=v^2$ なら $(u-v)^2=0$ で、体では $u=v$。有限集合の単射は全射なので、$\Lambda'$ の各係数の平方根が存在します。標数2で二乗の交差項は消えるため、ある $B\in F[z]$ について $\Lambda'=B^2$ です。

$g$ は平方因子を持たず、$g\mid B^2$ なので、$g$ の各既約因子は $B$ を割ります。従って $g\mid B$、さらに $g^2\mid B^2=\Lambda'$。$\Lambda'$ は非零なので

$$
2t\le\deg\Lambda'\le w-1.
$$

従って $w\ge2t+1$。最小距離については [最小距離と非零符号語の重み](../PQC17/index.md#thm-pqc17-minimum-weight) を適用します。
<!-- proof-end -->

[一意訂正半径](../PQC17/index.md#thm-pqc17-unique-decoding) により少なくとも $t$ 個の誤りを一意訂正できます。ただしこの距離証明だけでは効率的な算法は得られません。Pattersonの代数的復号算法（1975）は、既約Goppa多項式など指定の条件のもとでシンドロームから誤り位置の多項式を求めて根を調べます。ここではその算法自体の導出を外部文献に委ね、秘密の効率的な訂正算法を利用できるという前節の仮定と距離下界の証明を分離します。Classic McElieceの仕様は独自の鍵生成・系統形の検査行列・復号算法を規定し、上の一般的な $U,P$ 模型をそのまま実装するわけではありません。

例えば系統形の検査行列 $H_{\rm pub}=(I_{n-k}\mid T)$ では単位行列は保存不要なので $T$ の $(n-k)k$ ビットが公開鍵の主成分になります。誤りを固定重みで表し、シンドロームを送る方式は鍵共有のための構成へ利用できますが、鍵導出・無効暗号文の処理も必要です。

## 4. HQC：公開符号を利用した訂正

Hamming Quasi-Cyclic（HQC）では、秘密の符号構造に頼るのではなく、秘密の低重みベクトルから生じる誤差を公開の訂正符号で除去します。長さ $n$ の二元ベクトルを多項式に見立て、環 $R=\mathbb F_2[X]/(X^n-1)$ を使います。$X^n=1$ なので積は添字を法 $n$ で戻す巡回積です。$h$ の乗算を行列で表すと第 $i$ 列は $X^{i-1}h$ の係数ベクトルで、巡回シフトの列が並びます。

公開の長さ $N\le n$ の二元訂正符号に対し、情報語を符号語へ写す算法を $\operatorname{Enc}_C$、訂正算法を $\operatorname{Dec}_C$ とし、後者が半径 $T$ 以内で正しく動作すると仮定します。$\iota$ は末尾に零を足して長さ $n$ にする写像、$\pi$ は先頭 $N$ 成分を取り出す写像です。従って $\pi\iota$ は恒等写像です。

<a id="def-pqc18-hqc"></a>

<!-- formal-statement-start -->
> **定義（HQC公開鍵暗号の係数模型）**
>
> 整数 $1\le N\le n$ に対し $R=\mathbb F_2[X]/(X^n-1)$ とする。長さ $N$ の二元符号 $C$ の符号化算法を $\operatorname{Enc}_C$、整数半径 $T\ge0$ 以内の誤りを訂正して情報語を返す算法を $\operatorname{Dec}_C$ とする。$\iota$ は長さ $N$ から $n$ への零埋め込み、$\pi$ は先頭 $N$ 係数への切り詰めとする。
>
>$h\in R$ を一様に、$x,y\in R$ を指定された小さい重みの集合から選び、$s=x+hy$ とする。公開鍵は $(h,s)$、秘密情報は $y$ を含む。
>
> 情報語 $m$ の暗号化では指定された小さい重みの $r_1,r_2,e\in R$ を生成して

$$
u=r_1+hr_2,\qquad
v=\pi(\iota(\operatorname{Enc}_C(m))+sr_2+e)
$$

> を送る。復号出力は $\operatorname{Dec}_C(v+\pi(uy))$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc18-hqc -->
**定義の確認**：$n=7,N=3,C$ を3回反復符号、$T=1$ とし、$m=1$、$h=1+X,x=1,y=X,r_1=X,r_2=X^2,e=1$ を取ります。秘密・暗号化用ベクトルは全て重み1です。$s=1+X+X^2$、$u=X+X^2+X^3$。$\iota(\operatorname{Enc}_C(1))=1+X+X^2$ なので $v=X$ となります（$sr_2=X^2+X^3+X^4$ を加え、さらに1を加えて先頭3係数を取ります）。$uy=X^2+X^3+X^4$ より $\pi(uy)=X^2$。訂正入力は $X+X^2$、すなわち $011$ であり、1誤りを訂正して1を得ます。これは規格パラメータではありません。
<!-- definition-example-end -->

<a id="thm-pqc18-hqc-correctness"></a>

<!-- formal-statement-start -->
> **定理（HQC係数模型の条件付き正当性）**
>
> [HQC係数模型](#def-pqc18-hqc) で残留誤り

$$
E=\pi(xr_2+yr_1+e)
$$

> が $\operatorname{wt}(E)\le T$ を満たすなら、復号は元の情報語 $m$ を返す。
<!-- formal-statement-end -->

### 証明の見取り図

共通の巡回積 $hyr_2$ が二回現れて消え、公開符号が扱うべき誤差だけが残ります。

<!-- proof-start -->
### 証明

$\pi$ の線形性と公開鍵・暗号文の式を使うと

$$
v+\pi(uy)
=\pi(\iota(\operatorname{Enc}_C(m))+(x+hy)r_2+e+(r_1+hr_2)y).
$$

環 $R$ の可換性から $(hy)r_2=(hr_2)y$、標数2からこの二項の和は0です。従って

$$
v+\pi(uy)=\operatorname{Enc}_C(m)+\pi(xr_2+r_1y+e)
=\operatorname{Enc}_C(m)+E.
$$

$\operatorname{wt}(E)\le T$ なので、仮定した公開訂正算法により $m$ が得られます。
<!-- proof-end -->

巡回積の重みについて、$a,b$ の台の各組から高々一つの単項式が生じます。同じ次数への寄与が偶数回なら消えるので、

$$
\operatorname{wt}(ab)\le\operatorname{wt}(a)\operatorname{wt}(b).
$$

従って残留誤りの重みは切り詰め前でも $\operatorname{wt}(x)\operatorname{wt}(r_2)+\operatorname{wt}(y)\operatorname{wt}(r_1)+\operatorname{wt}(e)$ 以下です。ただしこの粗い上界が訂正能力より大きくても実際に復号が失敗するとは限りません。実方式では誤差分布と連接符号（Reed–Solomon符号とReed–Muller符号を組み合わせた符号）の復号能力から復号失敗確率を解析します。各係数を独立とみなすだけでは厳密な評価になりません。

HQCの公開情報 $s=x+hy$ は、二つの低重みベクトルを連結したもののシンドロームとして解釈できます。行列表示を $M_h$ とすると $x,y$ を列の係数ベクトルとみなすと、

$$
s=(I\mid M_h)(x^T,y^T)^T.
$$

縦に連結した列は長さ $2n$ です。これは任意のランダムな検査行列ではなく巡回構造を持つ行列なので、必要な困難性仮定も構造化シンドローム復号に関するものです。単に一般問題が最悪時NP完全というだけでは足りません。

## 5. 構文と標準化の区別

Niederreiter型を基礎とするClassic McEliece KEMと、HQCのKEMはそれぞれ鍵導出・暗号文検査などを含む完全な仕様であり、本講の公開鍵暗号の模型はKEMそのものではありません。[PQC14の暗黙的棄却を用いるFO型KEM](../PQC14/index.md#def-pqc14-fo-kem) では無効な暗号文に対して別の鍵を導出する考え方を学びました。実方式では各方式の規定する変換と安全性解析に従い、完全正当性を仮定した模型を復号失敗のあるHQCへ無条件に適用しません。

2026年12月29日の確認では、[NISTの標準化状況](https://csrc.nist.gov/Projects/post-quantum-cryptography/post-quantum-cryptography-standardization) はHQCを2025年3月11日に標準化対象に選定したと記載しています。選定はFIPSの最終公表とは異なります。Classic McElieceは同選定の対象ではありません。本講のHQC代数模型は2024年10月30日版提案仕様に基づき、規格のバイト列・乱数展開・連接符号の復号実装・安全性帰着の全体を再現するものではありません。運用時は現行の公式仕様、正誤表、適合性確認済み実装を参照してください。

## 演習

<a id="pqc18-a01"></a>
### PQC18-A01 置換と重み
- Level: A

$P$ を第1・第3座標交換とする。$e=(1,1,0)^T$ に $P$ と $P^{-1}$ を順に作用させ、重みを確認せよ。

<!-- solution-start -->
**詳細解答**

$Pe=(0,1,1)^T$。交換の逆操作も同じ交換なので $P^{-1}Pe=(1,1,0)^T$。どちらのベクトルも1が二つで重み2です。
<!-- solution-end -->

<a id="pqc18-a02"></a>
### PQC18-A02 Niederreiter型暗号文
- Level: A

秘密検査行列の列を $10,11,01$、$P=I$、$U$ を二行交換とする。$e=e_1$ の暗号文と復号結果を求めよ。

<!-- solution-start -->
**詳細解答**

[Niederreiter型暗号](#def-pqc18-niederreiter) の公開列は $01,11,10$ です。$s=01$、$U^{-1}s=10$ は秘密行列の第1列に一致します。重み1の唯一の解は $e_1$。$P=I$ なので出力も $e_1$ です。
<!-- solution-end -->

<a id="pqc18-a03"></a>
### PQC18-A03 公開鍵の長さ
- Level: A

系統形検査行列で $n=1024,k=512$ とした玩具模型の非自明な部分のバイト数を求めよ。

<!-- solution-start -->
**詳細解答**

単位行列の残りは $(n-k)\times k=512\times512$。1成分1ビットなので $262144$ ビット、8で割って $32768$ バイトです。実方式の付加情報はこの計算に含めていません。
<!-- solution-end -->

<a id="pqc18-a04"></a>
### PQC18-A04 巡回積
- Level: A

$R=\mathbb F_2[X]/(X^5-1)$ で $(1+X^4)(X+X^2)$ を求めよ。

<!-- solution-start -->
**詳細解答**

展開すると $X+X^2+X^5+X^6$。$X^5=1,X^6=X$ なので $1+X^2$ です。$X$ の項が二回現れ消え、重みは2です。
<!-- solution-end -->

<a id="pqc18-b01"></a>
### PQC18-B01 McEliece型暗号の復号
- Level: B

$G$ の列を $111000,000111$、$S$ を情報語の2座標交換、$P$ を符号語の第1・第4座標交換とする。$m=10,e=100000$ の暗号文と復号を求めよ。

<!-- solution-start -->
**詳細解答**

$Sm=01$ なので $GSm=000111$。$P$ で第1と第4を交換して $100011$、誤りを加えて $r=000011$ です。秘密側で交換を戻しても $P^{-1}r=000011$ で、これは $000111$ に第4座標の誤りが加わった語です。三つずつの多数決で $000111$ に訂正し、$G$ の係数は $01$、$S^{-1}$ で $10$ に戻ります。[McEliece型暗号の正当性](#thm-pqc18-mceliece-correctness) の誤り重み保存を実際に確認できました。
<!-- solution-end -->

<a id="pqc18-b02"></a>
### PQC18-B02 Goppa符号の検査
- Level: B

$F=\mathbb F_2[a]/(a^2+a+1)$、$g=z+1$、$L=(0,a,a+1)$ とする。検査式を二元方程式に直して符号と最小距離を求めよ。

<!-- solution-start -->
**詳細解答**

$g$ の根1は $L$ に含まれません。商環で $z=1$ なので三つの分母は $1,a+1,a$、逆元は $1,a,a+1$ です。[二元Goppa符号](#def-pqc18-goppa) の検査式は

$$
c_1+ac_2+(a+1)c_3=(c_1+c_3)+a(c_2+c_3)=0.
$$

$1,a$ は基底なので $c_1=c_2=c_3$。符号は $000,111$ で距離3です。$g$ は一次なので平方因子がなく、[距離下界](#thm-pqc18-goppa-distance) の $2t+1=3$ と一致します。
<!-- solution-end -->

<a id="pqc18-b03"></a>
### PQC18-B03 HQCの誤差打ち消し
- Level: B

$n=5,N=3$、3回反復符号を用いる。$m=0,h=1+X,x=X,y=1,r_1=X^2,r_2=X,e=1$ とする。暗号文と訂正入力を計算せよ。

<!-- solution-start -->
**詳細解答**

$s=X+1+X=1$。$u=X^2+(1+X)X=X$。符号語は零なので $v=\pi(sX+1)=1+X$。$uy=X$ より訂正入力は $(1+X)+X=1$、すなわち $100$。多数決で0を得ます。[HQC係数模型の条件付き正当性](#thm-pqc18-hqc-correctness) の残留誤りでも $xr_2+yr_1+e=X^2+X^2+1=1$ となり一致します。
<!-- solution-end -->

<a id="pqc18-c01"></a>
### PQC18-C01 正当性と安全性を分離する
- Level: C

HQC模型で $n=7,N=3$、3回反復符号、$m=0,x=y=1,r_1=X,r_2=X^2,e=1$ とする。任意の $h$ について残留誤りと復号結果を求めよ。またGoppa型との正当性の違いと、どちらも一意訂正の証明だけで安全性を主張できない理由を説明せよ。

<!-- solution-start -->
**詳細解答**

[HQC係数模型の条件付き正当性](#thm-pqc18-hqc-correctness) の展開式は任意の $h$ に対して成立し、残留誤りは

$$
E=\pi(X^2+X+1)=111.
$$

重み3は訂正半径1を超えます。元の符号語は $000$ ですが、訂正入力は $111$ なので多数決は1を返し誤復号します。HQCでは生成された残留誤りの分布と失敗確率を解析する必要があります。一方、平方因子を持たない二元Goppa符号を使い、重みを $t$ に固定したNiederreiter模型では [距離下界](#thm-pqc18-goppa-distance) と [Niederreiter型暗号の正当性](#thm-pqc18-niederreiter-correctness) により秘密の正しい復号算法を仮定すると全ての有効入力を訂正できます。

どちらも公開情報だけで低重みの未知量を求める問題の困難性が必要です。一意に求まることは効率的に求まらないことを意味しません。さらにKEMの安全性には鍵導出・暗号文検査を含む敵対者モデルに対する帰着が必要です。
<!-- solution-end -->

## 参考文献

- McEliece, A public-key cryptosystem based on algebraic coding theory, 1978.
- Patterson, [The algebraic decoding of Goppa codes](https://doi.org/10.1109/TIT.1975.1055350), 1975.
- [Classic McEliece project](https://classic.mceliece.org/).
- [HQC specification, 2024-10-30](https://pqc-hqc.org/doc/hqc-specification_2024-10-30.pdf).
- [NIST PQC standardization process](https://csrc.nist.gov/Projects/post-quantum-cryptography/post-quantum-cryptography-standardization).

次講ではハッシュ関数を利用する署名方式へ進みます。
