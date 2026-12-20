# DIFF4D7 Uhlenbeck局所ゲージ・エネルギー集中・bubbling

## 1. 解の列はどこまで収束するか

[ASD接続の固定束エネルギー差](../DIFF4D5/index.md#prop-diff4d5-energy-gap) から、固定した束上のASD解はすべて同じエネルギーを持ちます。しかし第5講のBPST接続ではスケールを零へ近づけると曲率の最大値が発散しました。そこで解の列から、ゲージの選び方に起因する振動と、曲率そのものの集中を分けて取り出します。

以下、$M$ は連結な閉向き付き滑らかなRiemann 4多様体、$P$ は滑らかな右主 $SU(2)$ 束とします。係数内積は $-\operatorname{tr}(XY)$、エネルギーは $E(A)=\int_M|F_A|^2dV$、第二Chern数は $k(P)$ とし、ASDでは $E(A)=8\pi^2k(P)$ です。球内では局所枠を選び、接続をLie環値1形式 $a$ で表します。

## 2. 4次元で曲率の積分が尺度を失う理由

単位Euclid球 $B_1(0)$ から元の球 $B_r(x_0)$ への座標変換を $s(y)=x_0+ry$ とします。接続はこれと逆の向きに、引き戻しによって単位球へ移します。半径 $r>0$ は固定し、$x=(x^1,\ldots,x^4)$ と $y=(y^1,\ldots,y^4)$ をそれぞれ元の球と単位球の座標とします。1形式の引き戻しでは微分 $dx^i=r\,dy^i$ が入るため、

$$
a_r(y)=\sum_i r a_i(x_0+ry)dy^i.
$$

<a id="prop-diff4d7-scaling"></a>

<!-- formal-statement-start -->
> **命題（4次元曲率の尺度不変性）**  
> Euclid 4次元の球 $B_r(x_0)$ 上の滑らかな接続 $a$ を $s$ で引き戻した接続 $a_r$ について、

$$
\int_{B_1}|F_{a_r}|^2dy=\int_{B_r(x_0)}|F_a|^2dx.
$$

> さらに $a$ がASDなら $a_r$ もASDである。
<!-- formal-statement-end -->

引き戻しで曲率の各係数は2個の微分の係数を受け取り、体積は4個の係数を受け取ります。

<!-- proof-start -->
### 証明

[局所曲率式](../../GBG/GBG10/index.md#thm-gbg10-local-formula) $F_a=da+a\wedge a$ に引き戻しを適用します。外微分と外積が引き戻しと可換なので $F_{a_r}=s^*F_a$ です。具体的に $F_a=\sum_{i<j}F_{ij}(x)\,dx^i\wedge dx^j$ と書けば、

$$
F_{a_r}=\sum_{i<j}r^2 F_{ij}(s(y))\,dy^i\wedge dy^j.
$$

Euclid計量の正規直交余標構では係数のノルムの二乗和が2形式のノルムの二乗です。従って $|F_{a_r}(y)|^2=r^4|F_a(s(y))|^2$ です。行列 $Ds=rI_4$ の行列式は $r^4>0$ なので、置換積分で

$$
\int_{B_1}r^4|F_a(s(y))|^2dy
=\int_{B_r(x_0)}|F_a(x)|^2dx.
$$

[2形式の自己双対・反自己双対分解](../DIFF4D1/index.md#prop-diff4d1-splitting) における星の作用は、対応する向き付き正規直交余標構で同じ係数を持ちます。全係数に同じ $r^2$ を掛けるので、星の正負の固有空間は保たれます。よって反自己双対成分だけからなる曲率は引き戻しても反自己双対です。
<!-- proof-end -->

一般のRiemann計量でも、座標で引き戻した計量を $r^{-2}$ 倍すれば、4次元の2形式の作用積分は不変です。小さな球を拡大したとき、この計量は中心のEuclid計量に近づきます。

## 3. 小エネルギーなら局所枠を選び直せる

[DIFF4D4のCoulomb切片](../DIFF4D4/index.md#def-diff4d4-coulomb-slice) は基準接続の近傍でゲージ方向を分離しました。今度は接続形式自体が小さいとは仮定せず、ゲージ不変な曲率の量から良い局所枠を選びます。

単位Euclid球 $B_1$ で $d^*$ は通常の外微分の形式随伴、$\nu$ は境界の外向き単位法線です。$a(\nu)=0$ は接続形式の法線成分が消える条件です。$W^{1,2}$ は係数とその一階弱微分が二乗可積分の空間です。

<a id="thm-diff4d7-local-gauge"></a>

<!-- formal-statement-start -->
> **定理（Uhlenbeck小エネルギーゲージ）**  
> 単位Euclid 4球の自明な右主 $SU(2)$ 束上の滑らかな接続について、正定数 $\epsilon,C$ が存在し、

$$
\|F\|_{L^2(B_1)}<\epsilon
$$

> ならば、ゲージ変換後の接続形式 $a$ を次の条件と評価を満たすように取れる。

$$
d^*a=0,\qquad a(\nu)|_{\partial B_1}=0,
$$

$$
\|a\|_{W^{1,2}(B_1)}\le C\|F\|_{L^2(B_1)}.
$$
<!-- formal-statement-end -->

これは外部定理です。出典は K. Uhlenbeck, [Connections with L^p bounds on curvature](https://doi.org/10.1007/BF01947069), Commun. Math. Phys. 83 (1982), 31–42, Theorem 1.3 です。ここでは滑らかな接続と球の場合を使います。局所定理の存在証明そのものは引用します。以下では、なぜ小ささが評価に効くのかを計算します。

例えば定数の反Hermite跡零行列 $T$ と滑らかな実関数 $f$ に対し $a=Tdf$ とします。$da=0$ かつ $a\wedge a=0$ なので曲率は零です。

$g=\exp(-Tf)$ とすれば、$T$ は反Hermiteかつ跡零なので $g$ は特殊ユニタリ行列です。[接続のゲージ変換式](../../GBG/GBG10/index.md#thm-gbg10-gauge-transform) により

$$
a^g=g^{-1}ag+g^{-1}dg.
$$

$T$ とその指数は可換で、空間座標について指数を微分すると $dg=-Tg\,df$ です。従って

$$
g^{-1}ag=a,\qquad g^{-1}dg=-Tdf.
$$

変換後は零の1形式です。発散条件・境界条件・評価をすべて満たします。元の $df$ が大きくても曲率が小さい場合の典型です。
 

球上の1形式に対するHodge型評価（外部の境界付き楕円評価）を用います。法線成分零の条件下で、球には非零の調和1形式がないため、ある定数 $C_0$ で

$$
\|a\|_{W^{1,2}}\le C_0(\|da\|_2+\|d^*a\|_2)
$$

となります。曲率式と $d^*a=0$ を使い、$t=\|a\|_{W^{1,2}}$ と置きます。4次元のSobolev評価 $W^{1,2}\hookrightarrow L^4$ と行列積の有限次元評価により、ある $C_1$ が存在して

$$
\|a\wedge a\|_2\le C_1\|a\|_4^2
\le C_2 t^2.
$$

したがって

$$
t\le C_0\|F\|_2+C_0C_2t^2.
$$

もし既に $C_0C_2t\le 1/2$ の枝にいれば、右辺の二次項を左へ移して $t\le2C_0\|F\|_2$ です。この計算だけでは小さい枝に入れるゲージの存在を証明できません。例えば $t\ge 1/(C_0C_2)$ でもこの不等式は満たされます。存在を保証するのが引用定理です。

ASD方程式をこの局所枠で書くと

$$
d^*a=0,\qquad d^+a=-\pi_+(a\wedge a).
$$

[ゲージ固定ASD作用素の核・余核](../DIFF4D6/index.md#thm-diff4d6-fredholm) で扱った $d^*\oplus d^+$ の主記号は可逆です。小さい曲率のもとでこの楕円系に内部正則性を適用することで、より小さな球の高階微分を制御します。一般の計量での局所評価とこの非線形の正則性は、次節のコンパクト性定理の解析的入力です。

## 4. 集中点と失われるエネルギー

接続列 $A_n$ について、非負のエネルギー密度を測度 $\mu_n=|F_{A_n}|^2dV$ として扱います。弱収束とは任意の連続関数 $\varphi$ に対して $\int\varphi\,d\mu_n\to\int\varphi\,d\mu$ となることです。固定束上のASD列なら総質量は一定です。コンパクトな $M$ 上で有界な非負有限測度列は部分列を弱収束させられます（有限測度の弱コンパクト性を引用）。

<a id="def-diff4d7-concentration"></a>

<!-- formal-statement-start -->
> **定義（閾値付き曲率集中点）**  
> コンパクトなRiemann 4多様体上でエネルギー測度列が有限測度 $\mu$ へ弱収束したとき、閾値 $\delta>0$ に対し、$\mu(\{x\})\ge\delta$ を満たす点 $x$ を閾値 $\delta$ の集中点とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d7-concentration -->
**定義の確認**。点 $p\in M$ に対して $\mu=8\pi^2\delta_p$ とします。$\delta_p$ は点 $p$ に質量1を置くDirac測度です。閾値 $\delta=4\pi^2$ なら $\mu(\{p\})=8\pi^2$、他の点の単点質量は0なので、集中点はちょうど $p$ です。
<!-- definition-example-end -->

<a id="prop-diff4d7-finite"></a>

<!-- formal-statement-start -->
> **命題（集中点数の上界）**  
> 有限非負測度 $\mu$ の全質量を $E$ とする。閾値 $\delta>0$ の集中点集合 $S$ は有限で、

$$
\#S\le \lfloor E/\delta\rfloor
$$

> が成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

相異なる集中点を $x_1,\ldots,x_N$ と取ると、単点集合は互いに素です。有限加法性と非負性から

$$
N\delta\le\sum_{i=1}^N\mu(\{x_i\})
=\mu(\{x_1,\ldots,x_N\})\le E.
$$

任意の有限部分集合について成立するので、無限個の点は存在できません。整数 $N$ に対する主張が従います。
<!-- proof-end -->

集中点でないところでは、十分小さな球の閉包の質量が閾値未満になります。実際、閉球の半径を零へ減らしたとき[測度の上からの連続性](../../../解析系/MT/MT1/index.md#thm-mt1-continuity-from-above-finite)により質量は単点質量へ近づきます。閉集合 $K$ に対して連続関数 $h_j(y)=\max(0,1-j\,\operatorname{dist}(y,K))$ を取ると、$1_K\le h_j\le1$ で $h_j$ は $1_K$ へ点ごとに収束します。弱収束から各 $j$ について

$$
\limsup_n\mu_n(K)\le\int h_j\,d\mu.
$$

右辺に [Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01) を適用すると、$j\to\infty$ で $\mu(K)$ へ収束します。この閉集合の上極限評価により、十分大きい $n$ でもこの球のエネルギーは小さくなります。

ここで閾値 $\delta$ はエネルギー（ノルムの二乗）の閾値です。Euclid球では [小エネルギーゲージ](#thm-diff4d7-local-gauge) の $\epsilon$ に対して $\delta=\epsilon^2$ とすれば、

$$
\|F_{A_n}\|_{L^2(B_r(x))}^2
\le\mu_n(\overline B_r(x))<\epsilon^2.
$$

従って曲率のノルムは $\epsilon$ 未満です。一般のRiemann計量では対応する局所定理の閾値を用います。

<a id="thm-diff4d7-compactness"></a>

<!-- formal-statement-start -->
> **定理（ASD列のUhlenbeckコンパクト性）**  
> 連結な閉向き付き滑らかなRiemann 4多様体上の固定した滑らかな右主 $SU(2)$ 束 $P$ に、滑らかなASD接続列 $A_n$ があるとする。部分列、有限個の相異なる点 $x_i$、正整数 $m_i$、滑らかな右主 $SU(2)$ 束 $P_\infty$ 上の滑らかなASD接続 $A_\infty$ が存在する。点を除いた領域では束の同型を選ぶことで局所滑らか収束が成立し、測度として

$$
|F_{A_n}|^2dV\rightharpoonup
|F_{A_\infty}|^2dV+8\pi^2\sum_i m_i\delta_{x_i}
$$

> となる。点がない場合は和を零とする。
<!-- formal-statement-end -->

外部定理として Donaldson–Kronheimer, [The Geometry of Four-Manifolds](https://academic.oup.com/book/52942), §4.4 のASDコンパクト性、および Uhlenbeck, [Removable singularities in Yang–Mills fields](https://doi.org/10.1007/BF01947068), Commun. Math. Phys. 83 (1982), 11–29 を用います。前者のコンパクト性・エネルギーの整数性と後者の特異点除去は本講で全証明しません。

機構は次の通りです。集中点を避けて小球を選び、局所ゲージと内部楕円評価で滑らかな極限を作ります。重なりでのゲージ変換も制御して極限束を貼り合わせます。点を除いた球で有限エネルギーを持つASD極限は特異点除去定理により、適切な枠で点を越えて延長できます。集中点を拡大した際に得られる非平坦な有限エネルギーASD解は無限遠も除去して $S^4$ の解として扱えます。残りの尺度や環状領域に説明されないエネルギーが残らないことも解析的な定理の内容であり、単に測度を弱収束させただけでは従いません。

<a id="prop-diff4d7-charge"></a>

<!-- formal-statement-start -->
> **命題（ASD極限の位相数の収支）**  
> 上のコンパクト性定理の記号のもとで、

$$
k(P)-k(P_\infty)=\sum_i m_i
$$

> が成り立つ。従って集中点数は $k(P)$ 以下である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Uhlenbeckコンパクト性](#thm-diff4d7-compactness) のエネルギー測度の弱収束に連続関数 $\varphi=1$ を入れると

$$
E(A_n)=E(A_\infty)+8\pi^2\sum_i m_i
$$

を得ます（左辺はすべて同じ値）。ASDの[エネルギーと位相数の関係](../DIFF4D5/index.md#prop-diff4d5-energy-gap) を両方の束で適用して $8\pi^2$ で割ります。極限のエネルギーが非負なので $k(P_\infty)\ge0$、各 $m_i\ge1$ より主張が従います。
<!-- proof-end -->

## 5. BPSTで集中を目に見える計算にする

曲率の集中に伴い、点の付近を拡大すると非自明なASD解が現れることがあります。この現象が bubbling です。次の計算では [BPSTの曲率ノルム](../../GBG/GBG28/index.md#thm-gbg28-action) の向きを反転してASDとしたものを用います。中心を原点、尺度を $\rho>0$ とするとエネルギー密度は

$$
f_\rho(x)=\frac{48\rho^4}{(|x|^2+\rho^2)^4}.
$$

$r=|x|$、$q=R^2/\rho^2$ と置きます。4次元の極座標では単位3球面の面積が $2\pi^2$ なので、半径方向の体積要素は $2\pi^2r^3dr$ です。尺度 $\rho>0$ を固定して $u=r^2/\rho^2$ と置換すると $du=2r\,dr/\rho^2$ であり、$r^3dr=\rho^4u\,du/2$、$(r^2+\rho^2)^4=\rho^8(1+u)^4$ です。従って

$$
\int_{|x|\le R}f_\rho(x)dx
=48\pi^2\int_0^q\frac{u}{(1+u)^4}du.
$$

積分の原始関数は $-1/(2(1+u)^2)+1/(3(1+u)^3)$ なので、全積分は $8\pi^2$、外側のエネルギーは

$$
8\pi^2\left(\frac{3}{(1+q)^2}-\frac{2}{(1+q)^3}\right).
$$

$\rho\to0$ で固定した $R>0$ の外側の量は零へ行きます。任意の連続有界関数 $\varphi$ について、積分の差を球内と球外に分けると

$$
\left|\int \varphi f_\rho dx-8\pi^2\varphi(0)\right|
\le \int |\varphi(x)-\varphi(0)|f_\rho dx.
$$

球内は連続性から任意に小さくでき、球外は $2\sup|\varphi|$ と外側の質量の積で抑えられます。従って弱収束先は $8\pi^2\delta_0$ です。一方、$x=\rho y$ と拡大すると

$$
\rho^4 f_\rho(\rho y)=48/(1+|y|^2)^4
$$

となり、元の非平坦な密度が回復します。元の座標では消えたように見える解が、拡大座標では有限エネルギーの解として残るのです。

## 6. 演習と詳細解答

<a id="ex-diff4d7-a1"></a>

### DIFF4D7-A1 曲率の尺度
- Level: A

$n$ 次元Euclid球 $B_r(0)$ 上の1形式を単位球へ引き戻し、係数表示を $a_r(y)=r a(ry)$ とする（$r>0$）。曲率の $L^2$ ノルムの二乗の倍率を求めよ。

<!-- solution-start -->
**詳細解答**。 [尺度不変性の証明](#prop-diff4d7-scaling) と同じく曲率係数は $r^2F(ry)$ となります。積分で $dx=r^n dy$ を使うと

$$
\int_{B_1}|F_{a_r}(y)|^2dy
=r^{4-n}\int_{B_r(0)}|F_a(x)|^2dx.
$$

従って元の球での積分に対する倍率は $r^{4-n}$ です。すべての $r>0$ で倍率1となるのは $n=4$ です。
<!-- solution-end -->

<a id="ex-diff4d7-a2"></a>

### DIFF4D7-A2 純ゲージの曲率
- Level: A

球で $T$ を定数Lie環元、$a=Tdf$ とする。$g=\exp(-Tf)$ による変換後の形式を計算せよ。

<!-- solution-start -->
**詳細解答**。$da=T d^2 f=0$、$a\wedge a=T^2df\wedge df=0$ なので $F=0$ です。$T$ はその指数と可換なので $g^{-1}ag=a$、$g^{-1}dg=-Tdf$ です。よって $a^g=0$ となり境界法線成分も発散も零です。
<!-- solution-end -->

<a id="ex-diff4d7-a3"></a>

### DIFF4D7-A3 閾値と点数
- Level: A

総質量 $20$ の有限非負測度に対し、閾値 $6$ の集中点は最大何個か。

<!-- solution-start -->
**詳細解答**。[集中点数の上界](#prop-diff4d7-finite) から $6N\le20$ なので $N\le3$。例えば異なる3点に質量 $6,6,8$ を置くと3個を実現します。
<!-- solution-end -->

<a id="ex-diff4d7-a4"></a>

### DIFF4D7-A4 位相数
- Level: A

第二Chern数5の固定束のASD列で、相異なる2点に重複度2と1の集中が生じたとする。極限束の第二Chern数とエネルギーは何か。

<!-- solution-start -->
**詳細解答**。[位相数の収支](#prop-diff4d7-charge) から $k_\infty=5-2-1=2$。ASDなので極限のエネルギーは $8\pi^2\cdot2=16\pi^2$、失われた量は $24\pi^2$ です。元の $40\pi^2$ と一致します。
<!-- solution-end -->

<a id="ex-diff4d7-b1"></a>

### DIFF4D7-B1 二次項を吸収できる条件
- Level: B

$e,t\ge0$、$t\le 2e+3t^2$ とする。$t\le1/6$ なら $t\le4e$ を示し、小ささの条件を外すと結論が壊れる例を示せ。

<!-- solution-start -->
**詳細解答**。$3t^2\le t/2$ を右辺に入れると $t/2\le2e$ なので $t\le4e$。$e=0,t=1$ なら元の不等式 $1\le3$ は成立しますが $t\le0$ は不成立です。局所ゲージの存在と吸収計算を区別する必要があります。
<!-- solution-end -->

<a id="ex-diff4d7-b2"></a>

### DIFF4D7-B2 弱収束だけでは滑らか収束しない
- Level: B

$\rho\to0$ とするとき、前節の $f_\rho(0)$ と任意の固定 $x\ne0$ での極限を求めよ。点ごとの極限を積分して全エネルギーを得られない理由を述べよ。

<!-- solution-start -->
**詳細解答**。$f_\rho(0)=48/\rho^4\to\infty$ です。固定した $x\ne0$ では $0\le f_\rho(x)\le48\rho^4/|x|^8\to0$。点を除く極限は零で、その積分も零です。しかし各積分は $8\pi^2$。一様な可積分支配関数は存在しません。もしあれば[Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)で積分も零へ行き矛盾します。
<!-- solution-end -->

<a id="ex-diff4d7-b3"></a>

### DIFF4D7-B3 集中点を避けた球
- Level: B

$\mu_n$ がコンパクトな計量空間上で有限非負測度 $\mu$ へ弱収束し、$\mu(\{x\})<\delta$ とする。ある閉球 $\overline B_r(x)$ と $N$ が存在し、$n\ge N$ で $\mu_n(\overline B_r(x))<\delta$ となることを示せ。閉集合の上極限評価は使ってよい。

<!-- solution-start -->
**詳細解答**。閉球 $\overline B_{1/j}(x)$ は減少し共通部分は $\{x\}$ です。全質量が有限なので[測度の上からの連続性](../../../解析系/MT/MT1/index.md#thm-mt1-continuity-from-above-finite)により、

$$
\lim_{j\to\infty}\mu(\overline B_{1/j}(x))=\mu(\{x\})<\delta.
$$

よってある正整数 $j$ で閉球の質量が閾値未満になります。$r=1/j$ とし、閉集合の上極限評価を適用すると、

$$
\limsup_{n\to\infty}\mu_n(\overline B_r(x))
\le\mu(\overline B_r(x))<\delta.
$$

上極限と閾値の間に正の差があるため、十分大きなすべての $n$ で質量が閾値未満となります。これが要求の $N$ の存在です。
<!-- solution-end -->

<a id="ex-diff4d7-c1"></a>

### DIFF4D7-C1 尺度とエネルギーの割合
- Level: C

前節のBPST密度で半径 $2\rho$ の球に入るエネルギーの割合を求めよ。さらに固定した半径 $R>0$ の外側のエネルギーが $O(\rho^4)$ となることを示せ。

<!-- solution-start -->
**詳細解答**。$u=r^2/\rho^2$ と置くと、球内の比は $6\int_0^q u/(1+u)^4du$ です。原始関数に上下端を入れ、

$$
6\left[-\frac{1}{2(1+u)^2}
+\frac{1}{3(1+u)^3}\right]_0^q
=1-\frac{3}{(1+q)^2}+\frac{2}{(1+q)^3}.
$$

$R=2\rho$ なら $q=4$ なので $1-3/25+2/125=112/125$。固定した $R$ に対し外側のエネルギーは非負で、

$$
E_{\rm out}\le\frac{24\pi^2}{(1+q)^2}
\le\frac{24\pi^2\rho^4}{R^4}.
$$

従って指定の次数で零へ行きます。全エネルギーは変化せず、半径が尺度に比例する球には一定の割合が残ります。
<!-- solution-end -->

## 7. 次の問い

集中後も滑らかな極限接続と点ごとの整数を同時に記録すれば、エネルギーの収支を失わずに極限を扱えます。次講はこの記録をモジュライ空間のコンパクト化に組み込みます。
