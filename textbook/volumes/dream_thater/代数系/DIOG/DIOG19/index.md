# DIOG19 標準因子・対数標準因子と豊富性

[DIOG18の切断計数](../DIOG18/index.md#def-diog18-truncated-counting) は、因子との接触を重複なしに数えました。しかし、何点を除くと曲線自体が持つ幾何学的な量が正になるのでしょうか。射影直線では二点と三点の間に境界があります。その理由を微分形式の極と、因子に対応する線束の切断の増え方から調べます。

以下、幾何学の計算は代数閉体 $k$（標数0）上で行います。数体上の曲線や因子については代数閉包への基底変換後にこれらの幾何学的条件を判定します。先行AG講義の一部は複素数体や平面曲線に限定されています。本講では一般の滑らかな曲線の局所環が離散付値環、余接層が階数1の局所自由層となる事実と、射影曲線上の主因子の次数が0となる事実を標準結果として用います（Hartshorne, Algebraic Geometry, Chapter I, §6; Chapter II, §8）。射影空間のねじり層・微分・Veronese写像の局所計算は多項式と局所化だけを使うため、同じ計算が任意の代数閉体で成立します。

## 1. 微分形式の零点・極から境界を加える

滑らかな射影整曲線 $C$ の点 $P$ で [局所パラメータ](../../AG/AG2-07/index.md#def-ag2-07-local-parameter) $t$（局所環の極大イデアルの生成元）を取ります。

[有理微分形式・標準因子](../../AG/AG2-08/index.md#def-ag2-08-rational-differential) に従い、非零有理微分形式 $\omega=g(t)dt$ に対し、係数 $g$ の位数を $\operatorname{ord}_P(\omega)$ とします。

$dt$ は滑らかさにより局所基底です（平面曲線の場合は [微分の局所基底](../../AG/AG2-08/index.md#prop-ag2-08-local-basis)）。$d$ は [Kähler微分](../../AG/AG2-08/index.md#def-ag2-08-kahler) です。

別の局所パラメータ $t'=ut$（$u$ は正則単元）に対し $du=q\,dt$ と書くと

$$
dt'=d(ut)=(u+tq)\,dt.
$$

$t(P)=0$ なので $(u+tq)(P)=u(P)\ne0$。基底を単元倍で変えても係数の位数は変わりません（[局所パラメータによる微分基底の変換](../../AG/AG2-08/index.md#thm-ag2-08-parameter-change)）。標準因子の代表を

$$
K_C=\operatorname{div}(\omega)=\sum_P\operatorname{ord}_P(\omega)[P]
$$

とします。別の非零形式は $f\omega$ と書け、差は主因子 $\operatorname{div}(f)$ です。[標準因子と標準束](../../AG/AG2-08/index.md#thm-ag2-08-canonical-divisor) により $\mathcal O_C(K_C)\simeq\Omega_C^1$ となります。

一般に滑らかな $n$ 次元射影整多様体 $X$ では、局所的に自由な余接層の最高外冪 $\omega_X=\bigwedge^n\Omega_X^1$ が標準束です。非零有理最高次微分形式の因子 $K_X$ がこれに対応します。因子 $D$ は [Cartier因子](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor) で、局所的に一つの有理関数の方程式で記述するものです。

曲線の除去点で微分形式に単純極を許せば、例えば $dt/t$ も正則な局所生成元として扱えます。除去点をまとめた因子を足すことで、許される極の情報を標準束に反映します。有効被約とは各既約成分の係数が1であることです。[因子に付随する可逆層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle) は局所方程式の逆数を基底に取ります。境界点で方程式が $t$ ならテンソル積の基底は $dt/t$、境界外では $dt$ です。この可逆層の局所切断は、基底に局所環の元（代数的正則関数）を掛けた形です。従って許される極は境界点で高々1位です。

<a id="def-diog19-log-canonical"></a>

<!-- formal-statement-start -->
> **定義（対数標準因子）**
>
> 滑らかな射影整多様体 $X$ と有効被約Cartier因子 $D$（各既約成分の係数が1）に対し、標準因子 $K_X$ と $D$ の和 $K_X+D$ を対数標準因子とする。対応する線束は

$$
\omega_X(D)=\omega_X\otimes\mathcal O_X(D)
$$

> である。曲線では $D$ は相異なる有限個の点の和であり、切断は $D$ の各点で高々単純極、その他で極を持たない有理微分形式に対応する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog19-log-canonical -->
**定義の確認**：$C=\mathbb P^1$、$D=[0]+[\infty]$ とします。$x$ は有限チャートの座標、$t=1/x$ は無限遠で零になる座標です。重なりで $xt=1$、$t\ne0$ なので

$$
d(xt)=t\,dx+x\,dt=0,\qquad dx=-t^{-2}dt.
$$

無限遠での基底 $dt$ に対する係数の位数は $-2$、有限点では $dx$ 自身が基底なので位数0です。従って $K_C=-2[\infty]$ が取れます。境界は係数1の異なる二点で、有効Cartier因子です。

$$
K_C+D=[0]-[\infty]=\operatorname{div}(x).
$$

実際、微分形式 $dx/x$ は原点で $x^{-1}dx$、無限遠で $-t^{-1}dt$ です。その他の点では係数が単元なので、許した二点でのみ単純極を持ちます。

局所的には $\mathcal O_C(D)$ の生成元が局所パラメータの逆数となるため、極の許容条件と線束の式が一致します。
<!-- definition-example-end -->

## 2. 次数から曲線の切断の増え方を読む

$L$ を射影整多様体 $X$ 上の [可逆層](../../AG/AG2-06/index.md#def-ag2-06-invertible-sheaf) とし、$H^0(X,L)$ を大域切断のベクトル空間、$h^0(X,L)=\dim_k H^0(X,L)$ と書きます。

$L^{\otimes m}$ は $m$ 回のテンソル積です。

豊富（ample）とは、[DIOG6の豊富性の条件](../DIOG6/index.md#thm-diog6-ample-northcott) の通り、ある正整数 $m$ で $L^{\otimes m}$ が閉埋込みによる $\mathcal O(1)$ の引き戻しになることです。豊富なら点を区別する座標が作れます。一方、すべての点を区別することまでは求めず、切断の個数が十分速く増えることだけを測る条件も必要です。

<a id="def-diog19-big"></a>

<!-- formal-statement-start -->
> **定義（巨大な可逆層）**
>
> $X$ を $k$ 上の次元 $n\ge1$ の射影整多様体、$L$ を可逆層とする。ある実数 $c>0$ と無限個の正整数 $m$ について

$$
h^0(X,L^{\otimes m})\ge c m^n
$$

> が成り立つとき、$L$ を巨大（big）とする。Cartier因子 $E$ が巨大であるとは $\mathcal O_X(E)$ が巨大であることをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog19-big -->
**定義の確認**：$X=\mathbb P^2$、$L=\mathcal O(2)$ とします。[射影空間上の大域切断](../../AG/AG2-06/index.md#thm-ag2-06-pn-sections) は次数 $2m$ の斉次式です。

$L^{\otimes m}=\mathcal O(2m)$ の基底は $X_0^{a_0}X_1^{a_1}X_2^{a_2}$（各 $a_i\ge0$、$a_0+a_1+a_2=2m$）です。$a_0=j$ を固定すると残りは $2m-j+1$ 通りです。

$j=0,\ldots,2m$ について足すと

$$
h^0(X,L^{\otimes m})=\binom{2m+2}{2}
=2m^2+3m+1\ge2m^2.
$$

次元2、$c=2$ で全正整数 $m$ が条件を満たします。逆に $\mathcal O$ は切断が定数だけで次元1なので、$1\ge cm^2$ が無限個の $m$ で成立することはありません。
<!-- definition-example-end -->

曲線では一般因子に対するRiemann–Rochの定理を使います。[AG3-11の超平面因子に対する等式](../../AG/AG3-11/index.md#thm-ag3-11-hyperplane-rr) はその特別な場合でした。以下では一般版を外部定理として明示して使います（Hartshorne, Algebraic Geometry, Chapter IV, §1）。任意の滑らかな射影整曲線 $C$ と因子 $E$ について、[曲線の種数](../../AG/AG3-11/index.md#def-ag3-11-genus) $g=h^1(C,\mathcal O_C)=\dim_k H^1(C,\mathcal O_C)$、$\ell(E)=h^0(C,\mathcal O_C(E))$ とすると

$$
\ell(E)-\ell(K_C-E)=\deg E+1-g.
$$

ここで $\deg E$ は [因子の次数](../../AG/AG2-07/index.md#def-ag2-07-weil-divisor) です。一般版の証明には曲線上のSerre双対性が必要であり、本講ではその証明を前提とします。また、滑らかな射影曲線上で完全線形系が閉埋込みを与える標準判定（Hartshorne, Chapter II, §7）を使います。これは、大域切断が各点で非零となるものを持ち、相異なる二点を分離し、各点で局所パラメータの一次の項を分離するという条件です。以下ではこの三条件を次数から具体的に確認します。

射影整曲線上の正則関数は定数です（射影曲線から射影直線への射の像は閉であり、非定数なら全射になりますが、正則関数の像は無限遠点を含みません）。従って $\ell(0)=1$。主因子の次数は0であるため、負次数の因子 $E$ は非零切断を持ちません。実際、非零切断は [因子からの切断条件](../../AG/AG2-07/index.md#prop-ag2-07-associated-gluing) により $\operatorname{div}(f)+E\ge0$ を満たす非零有理関数 $f$ ですが、左辺の次数は $\deg E<0$ となり矛盾します。

<a id="thm-diog19-curve-positivity"></a>

<!-- formal-statement-start -->
> **定理（曲線の対数標準次数と正値性）**
>
> $C$ を代数閉体上の滑らかな射影整曲線、$g=h^1(C,\mathcal O_C)$、$D=\sum_{i=1}^s[P_i]$ を相異なる点の和（空和も可）とする。このとき

$$
\deg(K_C+D)=2g-2+s.
$$

> 任意の因子 $E$ に対し、$\mathcal O_C(E)$ が豊富であること、巨大であること、$\deg E>0$ であることは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

Riemann–Rochの式へ $E=0$ と $E=K_C$ を順に入れると標準因子の次数が出ます。正次数なら高いテンソル冪の切断が一次式で増え、二点分の条件を課しても切断数が正確に二つ減ります。この差が点と接方向を分離することを保証します。

<!-- proof-start -->
### 証明

$E=0$ を一般Riemann–Rochの式へ入れると $1-\ell(K_C)=1-g$、従って $\ell(K_C)=g$。次に $E=K_C$ を入れると

$$
g-1=\deg K_C+1-g.
$$

これを解いて $\deg K_C=2g-2$。各点は代数閉体上で次数1なので、$\deg D=s$ を足して最初の式を得ます。

$d=\deg E>0$ とします。$md>2g-2$ なら $\deg(K_C-mE)=2g-2-md<0$ なので $\ell(K_C-mE)=0$ です。Riemann–Rochから

$$
\ell(mE)=md+1-g.
$$

十分大きな $m$ で右辺は $md/2$ 以上です。次元1の [巨大性](#def-diog19-big) を $c=d/2$ で満たします。

さらに $md\ge2g+1$ となる $m$ を固定します。任意の点 $P,Q$（一致してもよい）で $mE-P,mE-P-Q$ の次数はそれぞれ $md-1,md-2$ で、どちらも $2g-2$ より大きいので、

$$
\ell(mE-P)=\ell(mE)-1,
$$

$$
\ell(mE-P-Q)=\ell(mE)-2.
$$

切断が $P$ で零になる部分空間は $H^0(C,\mathcal O_C(mE-P))$ です。最初の次元差1により、$P$ で非零の切断 $s_0$ を選べます。

相異なる二点の場合は、次の包含の次元差も1です。

$$
H^0(C,\mathcal O_C(mE-P-Q))
\subset H^0(C,\mathcal O_C(mE-P)).
$$

よって右の空間に属し左の空間には属さない切断は、$P$ で零かつ $Q$ で非零です。点を交換すれば逆向きにも分離できます。

$P=Q$ の場合は同じ包含で、$P$ で零だが二重には零でない切断 $s_1$ が得られます。局所表示で $s_1/s_0$ は位数1を持ち、接方向の一次の項を分離します。

上述の閉埋込み判定により $\mathcal O_C(mE)$ が閉埋込みを与えるため豊富です。

$d<0$ では全 $m>0$ について $\ell(mE)=0$。$d=0$ では非零切断が存在しても $\operatorname{div}(f)+mE$ は有効かつ次数0なので零因子です。したがって任意の二つの非零切断の比は零点も極も持たず定数です。ゆえに $\ell(mE)\le1$。いずれも巨大ではありません。

また豊富であればある正整数 $m$ の冪が閉埋込みを与えます。正次元の曲線の閉埋込みには少なくとも二つの線形独立な切断が必要ですが、$d\le0$ のとき上の計算は全 $m$ で $\ell(mE)\le1$ を与えます。従って豊富でもありません。三条件の同値が従います。
<!-- proof-end -->

| 種数 $g$ | 除去点数 $s$ | $2g-2+s>0$ の条件 |
|---|---:|---|
| 0 | $s$ | $s\ge3$ |
| 1 | $s$ | $s\ge1$ |
| $g\ge2$ | $s$ | $s\ge0$ |

例えば $\mathbb P^1$ の三点 $0,1,\infty$ では $K_C+D=[0]+[1]-[\infty]$ です。[射影直線の因子類とPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard) により次数1の因子は $\mathcal O(1)$ に対応します。二点の場合は次数0で、この正値性を失います。

## 3. 射影空間での計算

$H$ を射影空間の超平面（一次斉次式の零点）とします。[射影空間の標準束](../../AG/AG2-09/index.md#thm-ag2-09-canonical-projective) の式は $\omega_{\mathbb P^n}\simeq\mathcal O(-n-1)$ でした。境界が次数 $d$ の斉次多項式で与えられる場合、そこへ $d$ が加わります。

<a id="thm-diog19-projective-positivity"></a>

<!-- formal-statement-start -->
> **定理（射影空間の対数標準束と正値性）**
>
> $n\ge1$、$D\subset\mathbb P_k^n$ を非零の次数 $d\ge1$ の斉次式で定まる被約超曲面とする。このとき

$$
\mathcal O_{\mathbb P^n}(K_{\mathbb P^n}+D)
\simeq\mathcal O(d-n-1).
$$

> この可逆層が巨大であること、豊富であること、$d>n+1$ であることは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

標準束に境界の次数を足し、斉次多項式の単項式数を数えます。正次数ならVeronese埋込みで豊富性も確認できます。

<!-- proof-start -->
### 証明

$D$ の方程式 $F$ を標準開集合 $X_i\ne0$ で $F/X_i^d$ と表示すると、局所方程式を $f_i=F/X_i^d$ と書けば、重なりでは $f_i/f_j=(X_j/X_i)^d$ です。[因子に付随する可逆層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle) の基底を $e_i=1/f_i$ とすると

$$
e_j=\frac{f_i}{f_j}e_i
=\left(\frac{X_j}{X_i}\right)^d e_i.
$$

この基底変換は [ねじり層](../../AG/AG2-06/index.md#def-ag2-06-twisting-sheaf) の $X_i^d$ と同じ遷移を持ちます。従って $\mathcal O(D)\simeq\mathcal O(d)$。

[射影空間の標準束](../../AG/AG2-09/index.md#thm-ag2-09-canonical-projective) を適用して $\omega_{\mathbb P^n}\simeq\mathcal O(-n-1)$ を得ます。次に [ねじれ層のテンソル積と双対](../../AG/AG2-06/index.md#prop-ag2-06-tensor-dual) を指数 $-n-1,d$ に適用すると、$\omega_{\mathbb P^n}\otimes\mathcal O(d)\simeq\mathcal O(d-n-1)$ です。

$q=d-n-1>0$ とします。[大域切断の公式](../../AG/AG2-06/index.md#thm-ag2-06-pn-sections) を $\mathcal O(mq)$ に適用すると

$$
h^0(\mathbb P^n,\mathcal O(mq))
=\binom{mq+n}{n}
=\frac{(mq+1)\cdots(mq+n)}{n!}.
$$

各因子は $mq$ 以上なので $q^n m^n/n!$ 以上です。従って巨大です。また [Veronese写像の閉埋込み](../../AG/AG2-03/index.md#prop-ag2-03-veronese-embedding) で次数 $q$ の全単項式を使うと、引き戻した $\mathcal O(1)$ が $\mathcal O(q)$ になるので豊富です。

$q=0$ なら各冪の大域切断は定数のみ、$q<0$ なら零空間です。従って巨大ではなく、どの冪も正次元の射影空間を閉埋込みするだけの切断を持たないので豊富でもありません。
<!-- proof-end -->

例えば $\mathbb P^2$ で四本の相異なる直線を取れば $d=4$ で対数標準束は $\mathcal O(1)$ です。三本なら $\mathcal O$ です。直線の交点が三重交点になるかどうかはこの線束の計算には影響しませんが、後の予想で要求する境界の局所的な交差条件は別途確かめる必要があります。

曲線や射影空間では巨大と豊富が一致しましたが、一般の多様体でこの同値を仮定してはいけません。巨大性は切断数の成長であり、豊富性は閉埋込みを実現する条件だからです。

## 4. 高さへ戻す

数体上の射影直線で $D=[0]+[1]+[\infty]$ とし、$h$ を $\mathcal O(1)$ の射影高さとします。[Weil高さ機械](../DIOG6/index.md#thm-diog6-height-machine) の加法性と有界差により

$$
h_{K_C}=-2h+O(1),\qquad h_D=3h+O(1).
$$

ここで $O(1)$ は点によらない有界関数です。足せば $h_{K_C+D}=h+O(1)$ になります。二点だけなら $h_{K_C+D}=O(1)$ です。三点の切断計数と高さを比較する不等式では、なぜ高さの係数が正になるかがこの計算で分かります。次講では同様の分解を複素平面上の有理型関数で構成します。

## 演習

<a id="ex-diog19-a01"></a>

### DIOG19-A01

- Level: A

$C=\mathbb P^1$ で $x^3dx$ の因子を求めてください。

<!-- solution-start -->
**詳細解答**

$0$ では位数3、有限の非零点では位数0です。無限遠で $t=1/x$ とすると $x^3dx=-t^{-5}dt$ なので位数は $-5$。従って $3[0]-5[\infty]$、次数は $3-5=-2$ です。
<!-- solution-end -->

<a id="ex-diog19-a02"></a>

### DIOG19-A02

- Level: A

$\mathbb P^1$ の $D=[0]+[1]$ に対し $K_C+D$ の次数と豊富性を判定してください。

<!-- solution-start -->
**詳細解答**

[標準因子の計算](../../AG/AG2-08/index.md#thm-ag2-08-p1-canonical) から $K_C=-2[\infty]$。足すと $[0]+[1]-2[\infty]$、次数0です。[曲線の正値性](#thm-diog19-curve-positivity) により豊富でも巨大でもありません。実際 $\operatorname{div}(x(x-1))$ と一致します。
<!-- solution-end -->

<a id="ex-diog19-a03"></a>

### DIOG19-A03

- Level: A

$\mathbb P^3$ の被約五次超曲面 $D$ に対して対数標準束を求めてください。

<!-- solution-start -->
**詳細解答**

[射影空間の計算](#thm-diog19-projective-positivity) に $n=3,d=5$ を代入します。$q=5-3-1=1$ なので $\mathcal O(1)$。$q>0$ より豊富かつ巨大です。
<!-- solution-end -->

<a id="ex-diog19-a04"></a>

### DIOG19-A04

- Level: A

$\mathbb P^2$ の $L=\mathcal O(3)$ に対し $h^0(L^{\otimes 2})$ を求め、巨大性を示してください。

<!-- solution-start -->
**詳細解答**

[射影空間上の大域切断](../../AG/AG2-06/index.md#thm-ag2-06-pn-sections) を次数6に適用すると、三変数斉次式は $\binom{8}{2}=28$ 個の単項式を基底に持ちます。一般の冪では $\binom{3m+2}{2}=(3m+2)(3m+1)/2\ge9m^2/2$ なので [巨大性](#def-diog19-big) の $c=9/2$ が使えます。
<!-- solution-end -->

<a id="ex-diog19-b01"></a>

### DIOG19-B01

- Level: B

種数2の曲線で $\deg E=1$ とします。$m=5$ で $\ell(mE)$、$\ell(mE-P)$、$\ell(mE-2P)$ を求め、接方向の分離を説明してください。

<!-- solution-start -->
**詳細解答**

$2g-2=2$ で各次数は5,4,3とすべて2より大きいので、Riemann–Rochの補正項は零です。したがって

$$
\ell(5E)=5+1-2=4,
$$

$$
\ell(5E-P)=3,\qquad\ell(5E-2P)=2.
$$

差1から $P$ で非零の切断 $s_0$ と位数1の切断 $s_1$ を選べます。その比 $s_1/s_0$ が局所パラメータです。[曲線の対数標準次数と正値性](#thm-diog19-curve-positivity) の分離機構です。
<!-- solution-end -->

<a id="ex-diog19-b02"></a>

### DIOG19-B02

- Level: B

滑らかな射影平面四次曲線 $C$ で $H$ を超平面因子とします。$g$、$K_C$ の線束、$\deg K_C$ を二つの方法で求めてください。

<!-- solution-start -->
**詳細解答**

[平面曲線の種数公式](../../AG/AG3-11/index.md#cor-ag3-11-plane-genus) に $d=4$ を入れると $g=(4-1)(4-2)/2=3$。 [随伴公式](../../AG/AG2-10/index.md#thm-ag2-10-adjunction) から $\omega_C=\mathcal O_C(4-3)=\mathcal O_C(1)$。直線との交点を重複込みで数える [超平面因子](../../AG/AG3-11/index.md#def-ag3-11-hyperplane-divisor) の次数は4なので $\deg K_C=4$。また [曲線の正値性](#thm-diog19-curve-positivity) から $2g-2=6-2=4$ と一致します。
<!-- solution-end -->

<a id="ex-diog19-b03"></a>

### DIOG19-B03

- Level: B

$C$ を滑らかな射影整曲線、$E$ を次数0の因子とします。$\ell(2E)=1$ なら $2E$ が主因子であり、$\ell(2mE)=1$ が全 $m>0$ で成立することを示してください。$E$ は巨大でしょうか。

<!-- solution-start -->
**詳細解答**

[因子からの切断条件](../../AG/AG2-07/index.md#prop-ag2-07-associated-gluing) により非零切断 $f$ を取ると $\operatorname{div}(f)+2E\ge0$ で、その次数は0です。有効因子で次数0なら全係数が0なので $2E=-\operatorname{div}(f)$。よって $2mE=-\operatorname{div}(f^m)$、$f^m$ は非零切断です。他方、次数0のため切断の比は定数となり次元は高々1、従ってちょうど1です。[曲線の正値性](#thm-diog19-curve-positivity) により $E$ は巨大ではありません。
<!-- solution-end -->

<a id="ex-diog19-c01"></a>

### DIOG19-C01

- Level: C

数体上の $\mathbb P^1$ で相異なる有理点 $s$ 個の和 $D$ を取り、$h_{K_C+D}$ を $h$ で表してください。$s=2,3,4$ の豊富性と、有界次数・有界高さの点の有限性の違いを述べてください。

<!-- solution-start -->
**詳細解答**

代数閉包上で各点の次数は1、標準因子は次数 $-2$ です。[射影直線の因子類](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard) により $K_C+D$ は次数 $s-2$ のねじり層に対応します。数体上でも有理点の因子は一次式の零点なので同じ線形同値が成立します。

[Weil高さ機械](../DIOG6/index.md#thm-diog6-height-machine) により

$$
h_{K_C+D}=(s-2)h+e,\qquad |e|\le M
$$

と書けます。定数 $M$ は点によらない上界です。

$s=2$ は高さが有界で、豊富でも巨大でもありません。例えば有理点 $[n:1]$ は無限個あり、この高さの一様上界で排除できません。

$s=3,4$ は係数1,2が正なので豊富かつ巨大です。高さの上界を $B$ とすると

$$
(s-2)h=h_{K_C+D}-e\le B+M,
$$

$$
h\le\frac{B+M}{s-2}.
$$

次数も固定上界以下なら [豊富な高さの有限性](../DIOG6/index.md#thm-diog6-ample-northcott) により有限です。
<!-- solution-end -->
