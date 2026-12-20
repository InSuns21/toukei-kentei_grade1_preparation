# PQC12 Ring-LWE・Module-LWE

[PQC11のRegev型暗号](../PQC11/index.md#def-pqc11-regev) では、$m\times n$ 行列の各成分を一様に選びました。大きな行列を公開すると、鍵の長さも大きくなります。今回は一つの多項式の積で多数の線形観測をまとめて表現します。公開データを減らす代わりに、観測方向の間に代数的な関係が生まれます。このため安全性を通常のLWEと区別して考えます。

## 1. 円分環での多項式演算

正整数 $M$ に対して $\zeta_M=\exp(2\pi i/M)$ とします。

$\zeta_M^j$ の位数とは、何乗すると初めて1になるかを表す正整数です。

$\gcd(j,M)=1$ のとき位数は $M$ になります。

これらの根をちょうど一度ずつ持つ[モニック多項式](../../../代数系/TRN/TRN1/index.md#def-trn1-monic-polynomial)（最高次係数が1）を [円分多項式](../../../幾何系/SQC/SQC5/index.md#def-sqc5-cyclotomic) $\Phi_M(X)$ とします。

[円分多項式の既約性](../../../幾何系/SQC/SQC5/index.md#thm-sqc5-cyclotomic-irreducibility) により、この多項式は整数係数で有理数体上既約です。

本講では $M=2N$、$N=2^\ell$ ($\ell$ は非負整数) の場合に限定します。

この場合、$X^N+1$ の根は $\zeta_{2N}^{2j+1}$ ($0\le j<N$) です。

指数がすべて奇数で $2N$ と互いに素なので $\Phi_{2N}(X)=X^N+1$ となります。

整数係数多項式で $X^N=-1$ という関係を課すと、次数 $N$ 以上の項を低い次数に戻せます。

ここで $(X^N+1)$ は $X^N+1$ の多項式倍全体からなる [単項イデアル](../../../代数系/RNG/RNG1/index.md#def-rng1-principal-ideal) です。[剰余環の定義](../../../代数系/RNG/RNG1/index.md#def-rng1-quotient-ring) により、二つの多項式 $f,g$ は、その差が $(X^N+1)$ に属するとき同じ剰余環の元を表します。

法 $q$ でも係数を $\mathbb Z_q=\mathbb Z/q\mathbb Z$ にすれば有限個の元だけを扱えます。

<a id="def-pqc12-cyclotomic"></a>

<!-- formal-statement-start -->
> **定義（2冪円分環とその有限剰余環）**
>
> $N=2^\ell$ ($\ell$ は非負整数)、整数 $q\ge2$ とする。次の多項式の剰余環を取る。

$$
R=\mathbb Z[X]/(X^N+1),\qquad
R_q=\mathbb Z_q[X]/(X^N+1).
$$

> 各元を次数 $N$ 未満の多項式で表し、加減乗算では $X^N=-1$ を用いる。$R_q$ では係数も法 $q$ で計算する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc12-cyclotomic -->
**定義の確認**：$N=2,q=7$ とすると $\Phi_4(X)=X^2+1$ です。$1+2X$ と $3+X$ の積は

$$
(1+2X)(3+X)=3+7X+2X^2=1+7X.
$$

従って $R$ では $1+7X$、$R_7$ では1です。次数2の項は $X^2=-1$ によって定数へ戻り、係数も法7で簡約されます。元の積と簡約後の差は $R$ では $2(X^2+1)$、$R_7$ ではさらに $7X=0$ を用いるので同じ剰余を表しています。
<!-- definition-example-end -->

表現の一意性は、モニックな $X^N+1$ で高次項を順次引けば次数が下がることと、非零多項式 $g$ に対し $(X^N+1)g$ の最高次係数が $g$ の最高次係数そのものであることから従います。

この論証は $q$ が合成数でも成立します。

よって $R$ の加法群は $\mathbb Z^N$、$R_q$ の元の数は $q^N$ です。

## 2. 係数と複素埋込み

同じ多項式を係数で表す方法と、複素数の根に代入した値で表す方法があります。係数は整数演算に便利で、根での値は乗算を成分ごとの積に変えます。

$K=\mathbb Q[X]/(\Phi_{2N})$ は上記の既約性により体です。

$R$ はその部分環として見られます。

$K$ の元は次数 $N$ 未満の有理係数多項式で表せます。$X$ を $X^N+1$ の根に写せば多項式倍の差が消え、剰余に対して評価が良定義となります。評価は1を1に写し、和と積を保ちます。

$K$ は体なので、非零元 $f$ が0に写ると $ff^{-1}=1$ の評価まで0になって矛盾します。このため各根への評価は [体の埋込み](../../../代数系/FLD/FLD2/index.md#def-fld2-f-map) です。

$N>1$ では複素共役の組を両方含めて、$N$ 個すべての埋込みを並べます。$N=1$ では根は $-1$ だけで、$K=\mathbb Q$ の実埋込み一つになります。

標準埋込みには共役対の片方を $\sqrt2$ 倍して実部・虚部に分ける実座標の規約もありますが、以下は全根を並べる規約です。

$f_k$ は $X^k$ の係数、$k$ は次数の添字、$j$ は評価する根の添字です。

$c$ は係数列、$\sigma$ は評価値の列を作る写像です。複素共役を $\overline z$ と書き、複素ベクトルの二乗ノルムは各成分の絶対値の二乗の和とします。

<a id="def-pqc12-embedding"></a>

<!-- formal-statement-start -->
> **定義（円分環の係数埋込みと標準埋込み）**
>
> $N=2^\ell$、$f=\sum_{k=0}^{N-1}f_kX^k\in R$ とする。係数埋込みと全複素根を使う標準埋込みをそれぞれ

$$
c(f)=(f_0,\ldots,f_{N-1})^{\mathsf T},
\qquad
\sigma(f)=(f(\omega_j))_{j=0}^{N-1},
\qquad
\omega_j=\exp(\pi i(2j+1)/N)
$$

> とする。標準埋込みは $K$ にも同じ式で拡張する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc12-embedding -->
**定義の確認**：$N=2$、$f=1+2X$ では係数は $(1,2)$、根は $i,-i$ なので標準埋込みは $(1+2i,1-2i)$ です。

根 $i,-i$ はどちらも $X^2+1$ を0にするため、$f$ に $(X^2+1)g$ を足しても評価は変わりません。係数表示から評価表示への変換は

$$
\begin{pmatrix}f(i)\\f(-i)\end{pmatrix}
=
\begin{pmatrix}1&i\\1&-i\end{pmatrix}
\begin{pmatrix}f_0\\f_1\end{pmatrix}
$$

です。各行は $1,X$ をそれぞれの根に代入した値であり、係数に掛けて足すことで評価になります。

逆に両評価が0の一次以下の多項式は、二式の差から $2if_1=0$、さらに $f_0=0$ となります。

二つの座標表現とも元を一意に区別します。
<!-- definition-example-end -->

2冪の場合は標準埋込みにおける Euclid ノルムと係数の Euclid ノルムが定数倍で一致します。これは誤差分布をどの空間で小さくするかを理解するうえで重要です。

<a id="thm-pqc12-isometry"></a>

<!-- formal-statement-start -->
> **定理（2冪円分環の埋込みの直交性）**
>
> [円分環の係数埋込みと標準埋込み](#def-pqc12-embedding) を実係数の次数 $N$ 未満の多項式へ拡張する。任意のそのような $f,g$ について

$$
\sum_{j=0}^{N-1} f(\omega_j)\overline{g(\omega_j)}
=N\sum_{k=0}^{N-1} f_k g_k.
$$

> 特に $\|\sigma(f)\|_2^2=N\|c(f)\|_2^2$ である。また $R$ 上の積に対して $\sigma(fg)_j=\sigma(f)_j\sigma(g)_j$ が成立し、$\sigma$ は単射である。
<!-- formal-statement-end -->

### 証明の見取り図

各根での評価を係数まで展開し、異なる次数の積が根全体にわたる和で相殺されることを確認します。

<!-- proof-start -->
### 証明

$0\le k,l<N$（$k,l$ は二つの多項式の次数の添字）に対し $t=k-l$ と置くと

$$
\sum_{j=0}^{N-1}\omega_j^k\overline{\omega_j^l}
=e^{\pi it/N}\sum_{j=0}^{N-1} e^{2\pi ijt/N}.
$$

$t=0$ なら右辺は $N$ です。$t\ne0$ なら $|t|<N$ なので $z=e^{2\pi it/N}\ne1$ かつ $z^N=1$ です。有限等比和に $1-z$ を掛けると $1-z^N=0$ となるため、和は0です。従って

$$
\sum_j f(\omega_j)\overline{g(\omega_j)}
=\sum_{k,l}f_k g_l \sum_j\omega_j^k\overline{\omega_j^l}
=N\sum_k f_k g_k.
$$

$g=f$ と置くとノルムの式を得ます。

$\sigma(f)=0$ なら係数の二乗和も0で、全係数が0です。

最後に $X^N+1$ はどの $\omega_j$ でも0なので、積を低次に簡約する前後で値は同じです。

通常の多項式の評価は積を保つので、各成分の積の式が成立します。
<!-- proof-end -->

例えば $N=2,f=1+2X$ の場合、複素評価の二乗ノルムの和は $5+5=10$、係数の二乗ノルムは5で、倍率2が確認できます。

[離散Gaussian分布](../PQC7/index.md#def-pqc7-discrete-gaussian) の重みを係数で $\exp(-\pi\|c(f)\|_2^2/s^2)$ とした場合、標準埋込みでの同じ重みは $\exp(-\pi\|\sigma(f)\|_2^2/(Ns^2))$ です。従って幅は $\sqrt N s$ になります。この一致は全根を使う規約と [2冪円分環の埋込みの直交性](#thm-pqc12-isometry) に依存します。任意の円分環で係数が独立な誤差を球状の標準埋込み誤差と同一視することはできません。

## 3. 環の積から線形観測へ

$R_q$ の元 $a$ を固定すると、$s\mapsto as$ は係数について線形です。実際、$s=\sum_{j=0}^{N-1}s_jX^j$ と展開すれば $as=\sum_{j=0}^{N-1}s_j(aX^j)$ となります。

基底 $1,X,\ldots,X^{N-1}$ の第 $j$ 要素への作用を列に並べれば、係数列に作用する行列が得られます。ここでは行と列の添字をともに0から数えます。$c$ は第2節では整数・有理数の係数列を表しましたが、この節では同じ並べ方で剰余係数の列を作ります。行列で表せば、通常のLWEとの違いを直接確認できます。

$X^N=-1$ で次数が折り返す際に符号が反転する乗算を負巡回乗算と呼びます。

<a id="thm-pqc12-multiplication"></a>

<!-- formal-statement-start -->
> **定理（負巡回乗算の係数行列）**
>
> [2冪円分環の有限剰余環](#def-pqc12-cyclotomic) $R_q$ で $a=\sum_{k=0}^{N-1}a_kX^k$ とする。$0\le i,j<N$ に対して

$$
M(a)_{ij}=
\begin{cases}
a_{i-j}&i\ge j,\\
-a_{N+i-j}&i<j
\end{cases}
$$

> と定めると、係数列について $c(as)=M(a)c(s)$ が成立する。ここで $c$ は $R_q$ の剰余係数を並べる写像である。
<!-- formal-statement-end -->

### 証明の見取り図

$X^j$ を掛けると係数が $j$ 個ずれ、次数 $N$ を超えた成分だけ符号が反転します。これが行列の第 $j$ 列になります。

<!-- proof-start -->
### 証明

$aX^j=\sum_k a_k X^{k+j}$ で $0\le k+j\le2N-2$ です。第 $i$ 係数になる項は二通りです。$k+j=i$ なら $k=i-j$ が非負なので $i\ge j$、係数は $a_{i-j}$ です。

一方 $k+j=N+i$ なら $k=N+i-j$ が $N$ 未満である条件は $i<j$ です。この場合 $X^{N+i}=-X^i$ なので係数は $-a_{N+i-j}$ です。これで第 $j$ 列が定まります。

$s=\sum_j s_jX^j$ を代入すると $as=\sum_j s_j(aX^j)$ です。第 $i$ 係数は $\sum_j M(a)_{ij}s_j$ であり、全係数を並べると主張の行列積になります。
<!-- proof-end -->

例えば $N=2$ では

$$
M(a)=\begin{pmatrix}a_0&-a_1\\a_1&a_0\end{pmatrix}.
$$

一様な $a$ を選んでもこの行列の対角成分は必ず等しくなります。

独立一様な $2\times2$ 行列になるわけではありません。

$q^N$ 通りの元から $N\times N$ の構造化行列が得られるので、保存する係数を $N^2$ 個から $N$ 個に減らせます。

## 4. Ring-LWEとModule-LWEの仮定

[通常のLWE標本](../PQC9/index.md#def-pqc9-sample) と同じく、環上で一様な観測方向と、それと独立な誤差を選び、環の積の結果を公開します。判定版とは秘密を復元する問題ではなく、誤差付きの標本群と一様な組の群を識別する問題です（[判定LWE](../PQC9/index.md#def-pqc9-decision)）。さらに秘密を環の元の列に拡張し、複数の積を足し合わせる方式を考えます。

<a id="def-pqc12-rlwe"></a>

<!-- formal-statement-start -->
> **定義（係数剰余環上のRing-LWE標本）**
>
> $R_q$ を [2冪円分環の有限剰余環](#def-pqc12-cyclotomic) とする。
>
> 秘密 $s\in R_q$ を固定し、一様な $a\in R_q$ と独立な $e\sim\chi_R$ を選ぶ。
>
> $\chi_R$ は $R$ 上の誤差分布を法 $q$ に落とした分布とする。
>
> 標本は $(a,b)$ であり

$$
b=as+e\in R_q.
$$

> 複数標本では同じ $s$ を使い、各 $a,e$ を独立に選ぶ。判定版では一様秘密の下のこの標本群と、独立一様な $R_q\times R_q$ の組の群を識別する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc12-rlwe -->
**定義の確認**：$N=2,q=7,s=1+2X,a=3+X,e=X$ とします。

$a$ は49通りから一様に選び、誤差が $X$ になる確率を $p$ とすれば、この抽出の確率は固定秘密の下で $p/49$ です。

[円分環の演算例](#def-pqc12-cyclotomic) で求めた積は1なので $b=1+X$ です。

差 $b-as=X$ が指定の誤差と一致します。
<!-- definition-example-end -->

ここで扱うのは整数係数の環を用いる剰余型の定式化です。Lyubashevsky–Peikert–Regev の原典では [数体](../../../代数系/ANF/ANF1/index.md#def-anf1-number-field) の標準埋込み、双対に対応する余不同イデアル、連続誤差と丸めなどを用いる定式化があります。余不同とは [数体の跡双線形形式](../../../代数系/ANF/ANF1/index.md#def-anf1-trace-pairing) で整数環のすべての元と組にしたとき、値が整数になる数体の元全体です。原典の帰着をこの剰余型の任意の $\chi_R$ に無条件で適用することはできません。本講は構造と分布の比較に集中し、イデアル格子の最悪時困難性からの帰着そのものは原典に委ねます。

環の元を成分に持つ $R_q^k$ は、成分ごとの加算と環の元によるスカラー倍が可能な [自由加群](../../../代数系/MOD/MOD1/index.md#def-mod1-free-module-basis) です。標準座標ベクトルを基底として、各元は成分を係数とする一意な線形結合になります。$k$ は環上の階数であり、係数に展開した長さ $kN$ と区別します。

<a id="def-pqc12-mlwe"></a>

<!-- formal-statement-start -->
> **定義（係数剰余環上のModule-LWE標本）**
>
> $k\ge1$、$R_q$ は [2冪円分環の有限剰余環](#def-pqc12-cyclotomic) とする。秘密 $s\in R_q^k$ を固定し、一様な $a\in R_q^k$ と独立な誤差 $e\sim\chi_R$ を選ぶ。標本は $(a,b)$ であり

$$
b=\sum_{j=1}^k a_js_j+e\in R_q.
$$

> 複数標本では秘密を共通とし、各 $a,e$ を独立に選ぶ。判定版では一様秘密を用いた標本群と、独立一様な $R_q^k\times R_q$ の組の群を識別する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc12-mlwe -->
**定義の確認**：$N=2,q=7,k=2$ とし、$s=(1,X)$、$a=(2+X,3X)$、$e=1$ とします。

観測方向は $7^4$ 通りから一様に選びます。

誤差が1となる確率を $p$ とすれば、固定秘密の下でこの抽出の確率は $p/7^4$ です。

内積は $(2+X)+3X^2=-1+X$、誤差を足すと $b=X$ です。

従って $b-\sum_j a_js_j=1$ となります。

秘密も観測方向も環上の長さ2、係数展開では長さ4です。さらに [負巡回乗算の係数行列](#thm-pqc12-multiplication) で各積を計算すると

$$
\begin{pmatrix}2&-1\\1&2\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}
+
\begin{pmatrix}0&-3\\3&0\end{pmatrix}
\begin{pmatrix}0\\1\end{pmatrix}
+
\begin{pmatrix}1\\0\end{pmatrix}
=
\begin{pmatrix}0\\1\end{pmatrix}.
$$

右辺は $b=X$ の係数列です。各行列は対応する $a_j$ を固定した乗算の表示なので、環での積の和と係数列での観測が一致します。
<!-- definition-example-end -->

<a id="thm-pqc12-blocks"></a>

<!-- formal-statement-start -->
> **定理（Module-LWEのブロック行列表現）**
>
> [Module-LWE標本](#def-pqc12-mlwe) を正整数 $m$ 個取り、観測方向を $a_{ij}\in R_q$ とする。

$$
1\le i\le m,\qquad 1\le j\le k.
$$

> 係数を元ごとに縦に並べれば、次の合同式になる。

$$
\begin{pmatrix}c(b_1)\\ \vdots\\ c(b_m)\end{pmatrix}
=
\bigl(M(a_{ij})\bigr)_{i,j}
\begin{pmatrix}c(s_1)\\ \vdots\\ c(s_k)\end{pmatrix}
+\begin{pmatrix}c(e_1)\\ \vdots\\ c(e_m)\end{pmatrix}.
$$

> ブロック行列の寸法は $mN\times kN$ である。ブロックは独立一様な環の元から生成されるが、$N>1$ なら各ブロックの成分は独立一様ではない。
<!-- formal-statement-end -->

### 証明の見取り図

各積を係数行列へ置き換えてから、観測方向の行番号を保ったまま縦に連結します。

<!-- proof-start -->
### 証明

第 $i$ 標本は $b_i=\sum_j a_{ij}s_j+e_i$ です。[負巡回乗算の係数行列](#thm-pqc12-multiplication) を各項へ適用すると

$$
c(b_i)=\sum_{j=1}^k M(a_{ij})c(s_j)+c(e_i).
$$

$k$ 個の係数列を縦に連結した秘密の長さは $kN$、同様に $m$ 個の観測と誤差の長さは $mN$ です。第 $i$ ブロック行に $M(a_{i1}),\ldots,M(a_{ik})$ を横に並べて全ブロック行を縦に連結すれば、目的の合同式が得られます。

各 $a_{ij}$ は独立一様であり、一つのブロックは $q^N$ 通りです。$N>1$ なら $q^N<q^{N^2}$ なので独立一様な全 $N\times N$ 行列とは分布が異なります。実際、すべての対角成分が $a_{ij}$ の定数係数と一致します。
<!-- proof-end -->

| 方式 | 秘密の係数数 | 観測1本の出力係数数 | 観測方向の独立一様な係数数 |
|---|---:|---:|---:|
| 通常のLWE（次元 $kN$） | $kN$ | 1 | $kN$ |
| Ring-LWE | $N$ | $N$ | $N$ |
| Module-LWE | $kN$ | $N$ | $kN$ |

$k=1$ はこの定義でRing-LWEに一致します。

$N=1$ では $R_q$ は定数の剰余と同一なので [通常のLWE標本](../PQC9/index.md#def-pqc9-sample) に戻ります。

$N>1$ の場合には、通常のLWEの仮定から同じ次元のModule-LWEの困難性が直接従うわけではありません。

Langlois–Stehlé の帰着では加群格子の構造を含む別の最悪時問題を扱います。

階数を増やすことで構造の度合いを変えられますが、安全性が階数だけで単調に決まるという定理ではありません。

## 5. 誤差を小さく保つ条件

剰余環で独立一様な誤差を加えれば、観測方向と秘密を固定しても $b$ は一様になります。これは $e\mapsto as+e$（加群の場合は $e\mapsto\sum_j a_js_j+e$）が剰余環の全単射だからです。観測の秘密は隠れますが、復号にも必要な情報が消えます。一方で誤差0なら、例えば観測方向が1である標本から秘密がそのまま得られます。構成では誤差の分布を指定し、乗算でどれほど大きくなるか調べます。

整数係数の $f,g\in R$ を考えます。係数の最大絶対値を $\|f\|_\infty$、絶対値の和を $\|f\|_1$ と書きます。ここでは法 $q$ に落とす前の整数係数について評価します。

<a id="thm-pqc12-error"></a>

<!-- formal-statement-start -->
> **定理（負巡回積の係数誤差上界）**
>
> [2冪円分環](#def-pqc12-cyclotomic) $R$ の任意の $f,g$ について

$$
\|fg\|_\infty\le \|f\|_1\|g\|_\infty
\le N\|f\|_\infty\|g\|_\infty.
$$

> 特に $k$ 個の積の和に、追加誤差 $e$ を加えたとき、各積の因子の最大絶対値が $B_f,B_g$ 以下、$\|e\|_\infty\le B_e$ なら全体の最大絶対値は $kNB_fB_g+B_e$ 以下である。
<!-- formal-statement-end -->

### 証明の見取り図

符号反転付きの行列の各行には、$f$ の係数が一度ずつ現れます。その絶対値を足せば上界になります。

<!-- proof-start -->
### 証明

[負巡回乗算の係数行列](#thm-pqc12-multiplication) の導出は整数係数にも成立します。

固定した行 $i$ について、各列 $j$ に対応する係数添字は $i-j\bmod N$ です。

この値は $0,\ldots,N-1$ を一度ずつ取ります。

符号が変わっても絶対値は変わりません。

したがって

$$
|(fg)_i|\le\sum_j |M(f)_{ij}|\,|g_j|
\le\|g\|_\infty\sum_t|f_t|.
$$

全行の最大値を取ると第一の不等式、各 $|f_t|\le\|f\|_\infty$ を使うと第二の不等式になります。$k$ 個の積の和と $e$ について各係数の絶対値を加え、最大値を取れば最後の上界が従います。
<!-- proof-end -->

例えば $N=4,k=2,B_f=B_g=1,B_e=1$ なら上界は9です。法 $q=41$ の中心代表の範囲は $[-20,20]$ なので、この上界の下では誤差係数の中心代表を取り直しても整数値は変わりません。ビット復号の場合は [PQC11の復号十分条件](../PQC11/index.md#thm-pqc11-correctness) のように、さらに符号化点間距離の半分より小さいことを調べます。

この上界は復号のための評価です。判定困難性に必要な誤差分布の条件は別に検証します。例えば特定の座標にだけ誤差を集中させた分布と、全係数に独立な小さな誤差を置く分布は、同じ最大ノルム上界を持っても同じ標本分布ではありません。標準埋込みでの球状のGaussianを使う帰着を引用する際は、幅の正規化・誤差の台・秘密分布・標本数・剰余や双対の取り方を対応付ける必要があります。

## 6. 演習

<a id="pqc12-a01"></a>
### PQC12-A01 負巡回積
- Level: A

$R_7=\mathbb Z_7[X]/(X^2+1)$ で $(2+X)(1+3X)$ を求めよ。

<!-- solution-start -->
**詳細解答**

展開すると $2+7X+3X^2$ です。[円分環の演算](#def-pqc12-cyclotomic) で $X^2=-1$ とすれば $-1+7X$、法7で6です。
<!-- solution-end -->

<a id="pqc12-a02"></a>
### PQC12-A02 複素評価
- Level: A

$N=2,f=2-X$ について係数埋込みと標準埋込み、および二つの二乗ノルムを求めよ。

<!-- solution-start -->
**詳細解答**

[埋込みの定義](#def-pqc12-embedding) により係数は $(2,-1)$、根 $i,-i$ における評価は $(2-i,2+i)$ です。

二乗ノルムはそれぞれ $4+1=5$、$(4+1)+(4+1)=10$ で [直交性](#thm-pqc12-isometry) の倍率2と一致します。
<!-- solution-end -->

<a id="pqc12-a03"></a>
### PQC12-A03 環上の観測
- Level: A

$N=2,q=11,s=2+X,a=1+3X,e=-1$ のRing-LWE標本の $b$ を求めよ。

<!-- solution-start -->
**詳細解答**

[Ring-LWE標本](#def-pqc12-rlwe) の式で $as=2+7X+3X^2=-1+7X$。誤差を足すと $b=-2+7X=9+7X\bmod11$ です。
<!-- solution-end -->

<a id="pqc12-a04"></a>
### PQC12-A04 次元の区別
- Level: A

$N=8,k=3,m=2$ のModule-LWEで係数展開した秘密、観測、行列の次元と独立一様な方向係数数を求めよ。

<!-- solution-start -->
**詳細解答**

[ブロック行列表現](#thm-pqc12-blocks) から秘密は $kN=24$、観測は $mN=16$、行列は $16\times24$ です。

独立一様な環の元は $mk=6$ 個で、それぞれ8係数を持つので方向係数は48個です。

独立な通常行列なら384個です。
<!-- solution-end -->

<a id="pqc12-b01"></a>
### PQC12-B01 乗算行列の符号
- Level: B

$N=4,a=1+2X+3X^2+4X^3$ とする。$M(a)$ を整数係数で求め、$s=X^3$ に作用させよ。

<!-- solution-start -->
**詳細解答**

[乗算行列](#thm-pqc12-multiplication) の列は $a,aX,aX^2,aX^3$ の係数です。$X^4=-1$ よりそれぞれ $(1,2,3,4)$、$(-4,1,2,3)$、$(-3,-4,1,2)$、$(-2,-3,-4,1)$ なので

$$
M(a)=\begin{pmatrix}
1&-4&-3&-2\\
2&1&-4&-3\\
3&2&1&-4\\
4&3&2&1
\end{pmatrix}.
$$

$c(s)=(0,0,0,1)^{\mathsf T}$ なので結果は第4列 $(-2,-3,-4,1)^{\mathsf T}$ です。直接 $aX^3=X^3+2X^4+3X^5+4X^6=X^3-2-3X-4X^2$ と計算しても一致します。
<!-- solution-end -->

<a id="pqc12-b02"></a>
### PQC12-B02 誤差の幅の変換
- Level: B

$N=8$ の係数格子上で重みが $\exp(-\pi\|c(f)\|_2^2/9)$ である離散Gaussianを考える。全根を並べた標準埋込みでの幅を求めよ。

<!-- solution-start -->
**詳細解答**

[直交性](#thm-pqc12-isometry) から $\|c(f)\|_2^2=\|\sigma(f)\|_2^2/8$ です。従って指数は $-\pi\|\sigma(f)\|_2^2/72$ となります。幅の二乗は72なので幅は $6\sqrt2$ です。埋込みは単射なので各格子点の重みの対応は一対一です。正規化定数も同じ和になります。
<!-- solution-end -->

<a id="pqc12-b03"></a>
### PQC12-B03 観測方向の分布
- Level: B

$N=2,q=5$ とする。$M(a)$ を一様な $a\in R_q$ から生成する場合と、完全一様な $2\times2$ 行列を生成する場合とで、対角成分が一致する確率を比較せよ。

<!-- solution-start -->
**詳細解答**

[乗算行列](#thm-pqc12-multiplication) では両方の対角成分が $a_0$ なので確率1です。完全一様な行列では第一対角成分を固定しても第二は5通りから一様で、一致する確率は $1/5$ です。差は $4/5$ で、行列の分布そのものは区別できます。ただし判定Ring-LWEの二世界はともに同じ環の観測方向を使うので、この判定だけでRing-LWEを解いたことにはなりません。
<!-- solution-end -->

<a id="pqc12-c01"></a>
### PQC12-C01 加群の観測と誤差
- Level: C

$N=2,q=31,k=2$ とする。

一つのModule-LWE標本で $a=(1+2X,3-X)$、$s=(2-X,1+X)$、$e=1-X$ とする。

環の積と係数行列の双方から $b$ を計算せよ。

また、前半とは別に整数係数の二つの積の各因子の係数最大絶対値が1以下であり、追加誤差の係数最大絶対値も1以下であるとする。二つの積と追加誤差の和の係数最大絶対値の上界を求め、係数ごとのビット復号の十分条件を確認せよ。

<!-- solution-start -->
**詳細解答**

[Module-LWE標本](#def-pqc12-mlwe) では第一の積は $2+3X-2X^2=4+3X$、第二の積は $3+2X-X^2=4+2X$ です。足して誤差を加えると $b=9+4X$ となります。

[ブロック行列表現](#thm-pqc12-blocks) から係数行列と秘密は

$$
\begin{pmatrix}1&-2&3&1\\2&1&-1&3\end{pmatrix}
\begin{pmatrix}2\\-1\\1\\1\end{pmatrix}
=\begin{pmatrix}8\\5\end{pmatrix}.
$$

誤差列 $(1,-1)^{\mathsf T}$ を加えると $(9,4)^{\mathsf T}$ で一致します。

後半は前半の秘密や観測の大きさとは独立した仮定です。各積の二つの因子と追加誤差について $B_f=B_g=B_e=1$ と置きます。[誤差上界](#thm-pqc12-error) により

$$
kNB_fB_g+B_e=2\cdot2+1=5
$$

です。法31では $h=15$、$5<15/2$ なので各係数で復号値が符号化点にこの誤差を加えたものなら [ビット復号の十分条件](../PQC11/index.md#thm-pqc11-correctness) により復号できます。

実際の暗号構成でこの形の誤差になることは、別途構成から導く必要があります。
<!-- solution-end -->

## 7. 参考文献

- Lawrence C. Washington, [Introduction to Cyclotomic Fields](https://doi.org/10.1007/978-1-4612-1934-7), §1.
- Vadim Lyubashevsky, Chris Peikert, Oded Regev, [On Ideal Lattices and Learning with Errors over Rings](https://doi.org/10.1145/2535925), JACM 2013.
- Adeline Langlois, Damien Stehlé, [Worst-Case to Average-Case Reductions for Module Lattices](https://eprint.iacr.org/2012/090).
- Chris Peikert, [A Decade of Lattice Cryptography](https://eprint.iacr.org/2015/939).

次講では環の短い係数と逆元を使うNTRUの構成を考えます。
