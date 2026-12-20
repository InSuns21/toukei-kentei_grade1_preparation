# PQC3 格子の幾何

[PQC2の格子の余体積](../PQC2/index.md#def-pqc2-covolume)は、一つの基本領域の体積を表しました。しかし、同じ余体積の格子でも短いベクトルの長さは異なります。例えば $\mathbb Z^2$ と $\operatorname{diag}(1/4,4)\mathbb Z^2$ の余体積はともに1ですが、後者には長さ $1/4$ の非零ベクトルがあります。どの程度の長さなら格子点の存在を保証できるでしょうか。さらに、互いに独立な短いベクトルを何本取れるでしょうか。

## 1. 体積による存在保証

本講では $n\ge1$ とし、[全階数格子と格子基底](../PQC2/index.md#def-pqc2-lattice)に従って、可逆な実 $n$ 次正方行列 $B$ の列を基底とする $L=B\mathbb Z^n$ を考えます。[余体積の定義](../PQC2/index.md#def-pqc2-covolume)により $D=|\det B|>0$ です。長さは標準Euclidノルムで測り、$\operatorname{vol}_n$ は $n$ 次元のJordan体積を表します。

例えば $L=2\mathbb Z\times3\mathbb Z$ の基本領域は $[0,2)\times[0,3)$、面積は6です。長方形 $E=[0,5/2]\times[0,3]$ を基本領域に平行移動で折り返すと、点 $(0,0)$ と $(2,0)$ が同じ点に移ります。その差 $(2,0)$ は非零格子点です。

一般に有界な[Jordan可測集合](../../../基礎科目/RA/RA7/index.md#def-ra7-jordan-measurable) $E$ の体積が $D$ を超えるなら、[Blichfeldt補題](../../../代数系/NDA/NDA3/index.md#lem-nda3-blichfeldt)が異なる二点の差として非零格子点の存在を保証します。理由は次の通りです。[基本平行多面体による一意分割](../PQC2/index.md#thm-pqc2-tiling)で $F=B[0,1)^n$ とし、各部分を $F$ へ戻します。

$$
E_\ell=(E\cap(F+\ell))-\ell,\quad \ell\in L.
$$

$E_\ell$ が空でないなら、ある $e\in E$ と $p\in F$ が $e=p+\ell$ を満たします。従って $\ell=e-p$ は有界な差集合 $E-F=\{e-p:e\in E,\ p\in F\}$ に属します。[格子の有界集合内での有限性](../PQC2/index.md#thm-pqc2-discrete)により考える部分は有限個です。半開基本領域の境界は有限個の面から成り体積が零です。交わりの境界は元の二集合の境界の和集合に含まれるため、Jordan可測な $E$ を切った各部分もJordan可測です。分割の加法性と平行移動の体積不変性により

$$
\sum_{\ell\in L}\operatorname{vol}_n(E_\ell)=\operatorname{vol}_n(E)>D.
$$

全ての部分が互いに素なら、和の体積は $F$ の体積 $D$ 以下となります。従って二つが重なり、共通点 $u$ に対し $u+\ell,u+\ell'$ は $E$ に属します。その差 $\ell-\ell'$ は非零格子点です。

ここで欲しいのは差ではなく、指定した領域そのものの中にある格子点です。[原点対称な凸体](../../../代数系/NDA/NDA3/index.md#def-nda3-symmetric-convex-body) $K$（コンパクト、内部非空、凸、$K=-K$）を半分に縮めます。

[**Minkowskiの凸体定理**](../../../代数系/NDA/NDA3/index.md#thm-nda3-minkowski)は、$\operatorname{vol}_n(K)\ge2^nD$ なら $K$ に非零格子点が存在するという定理です。凸体のJordan可測性を含む完全証明はリンク先で確認できます。暗号で使う体積条件を再構成しましょう。

厳密不等号の場合、[線形写像の体積倍率](../../../基礎科目/RA/RA7/index.md#thm-ra7-linear-volume)を $A=I_n/2$ に適用すると

$$
\operatorname{vol}_n(K/2)=2^{-n}\operatorname{vol}_n(K)>D.
$$

[Blichfeldt補題](../../../代数系/NDA/NDA3/index.md#lem-nda3-blichfeldt)から異なる $x,y\in K/2$ を選び、$x-y\in L$ とできます。$2x,2y\in K$、原点対称性から $-2y\in K$ です。凸性をこの二点の中点に適用して

$$
x-y=\tfrac12(2x)+\tfrac12(-2y)\in K.
$$

等号なら $K_m=(1+1/m)K$ と置きます。各整数 $m\ge1$ で $K_m$ は原点対称な凸体であり、

$$
\operatorname{vol}_n(K_m)=(1+1/m)^n2^nD>2^nD
$$

なので厳密不等号の場合から非零 $v_m\in L\cap K_m$ を得ます。原点対称性と凸性から $0\in K$ です。$x\in K$ に対して $(1+1/m)x/2$ は $0$ と $x$ の間の点なので $K$ に属し、$K_m\subset2K$ となります。[格子点の有限性](../PQC2/index.md#thm-pqc2-discrete)により、同じ非零 $v$ が無限個の $m$ で現れます。$v/(1+1/m)\in K$ はその部分列で $v$ へ収束し、閉性から $v\in K$ です。

例えば $L=\mathbb Z^2$ と $K=[-1,1]^2$ なら面積4で閾値と一致し、$(1,0)$ が境界にあります。開正方形 $(-1,1)^2$ も面積4ですが非零整数点を含みません。等号の場合に閉性を使った箇所が不可欠です。

凸性・対称性を落とすと差を元の集合へ戻す式が使えません。例えば $[1/4,3/4]\times[-10,10]$ は面積10の凸体ですが、第一座標が整数にならないため $\mathbb Z^2$ の点を含みません。対称性がない例です。また $L=\mathbb Z$ に対して

$$
K=[0.1,0.9]\cup[1.1,1.9]
\cup[-0.9,-0.1]\cup[-1.9,-1.1]
$$

を取ると、原点対称でコンパクト、内部も非空です。長さは $4\times0.8=3.2>2$ ですが整数点を一つも含みません。これは凸性がない例です。

## 2. 球を広げて独立な方向を数える

半径 $r\ge0$ の閉球を $C_r=\{x:\|x\|\le r\}$ とします。最初の非零点が入る半径だけでなく、独立な二本目、三本目が入る半径も測ります。同一直線上の整数倍を何本数えても新しい方向にはならないため、実線形独立性を条件にします。$\operatorname{span}_{\mathbb R}(L\cap C_r)$ は球内の格子点の実線形結合全体です。その次元が $i$ 以上であることは、球内から実線形独立なベクトルを $i$ 本選べることと同値です。条件を満たす半径 $r$ 全体の下限（$\inf$）を取ります。

<a id="def-pqc3-successive-minima"></a>

<!-- formal-statement-start -->
> **定義（格子の逐次最小値）**
>
> 全階数格子 $L\subset\mathbb R^n$ と $1\le i\le n$ に対し、Euclidノルムに関する第 $i$ 逐次最小値を

$$
\lambda_i(L)=\inf\{r\ge0:\dim\operatorname{span}_{\mathbb R}(L\cap C_r)\ge i\}
$$

> とする。ここで $C_r=\{x\in\mathbb R^n:\|x\|\le r\}$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc3-successive-minima -->
**定義の確認**：[格子基底の定義](../PQC2/index.md#def-pqc2-lattice)に従い、$L=\operatorname{diag}(2,3)\mathbb Z^2$ の点を整数 $u,v$ で表すと

$$
x=u(2,0)+v(0,3)=(2u,3v),\qquad
\|x\|^2=4u^2+9v^2.
$$

基底の二列が実線形独立なので、非零点なら $u\ne0$ または $v\ne0$ です。長さは2以上で、$(2,0)$ が長さ2を実現します。半径2未満では張る空間は零空間、半径2では横軸です。半径3未満では $v\ne0$ の点は長さ3以上のため入らず、全ての点は横軸上です。半径3で $(0,3)$ が入り、$(2,0),(0,3)$ は独立です。よって次元が1以上となる最初の半径は2、次元が2となる最初の半径は3で、$\lambda_1=2,\lambda_2=3$ です。
<!-- definition-example-end -->

定義では下限を使いましたが、実際にその長さを持つ独立ベクトルを選べます。まず最短の非零ベクトルを選び、次に既に選んだベクトルの実線形結合で表せない点のうち最短のものを選ぶ操作を繰り返します。

<a id="thm-pqc3-greedy"></a>

<!-- formal-statement-start -->
> **定理（逐次最小値を実現する独立ベクトル）**
>
> 全階数格子 $L\subset\mathbb R^n$ に対し

$$
0<\lambda_1(L)\le\cdots\le\lambda_n(L)<\infty
$$

> であり、実線形独立な $v_1,\ldots,v_n\in L$ を $\|v_i\|=\lambda_i(L)$ となるように選べる。さらに $V_0=\{0\}$、$V_i=\operatorname{span}_{\mathbb R}(v_1,\ldots,v_i)$ とすると、$x\in L\setminus V_{i-1}$ なら $\|x\|\ge\lambda_i(L)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

既に選んだ方向を除いて最短点を選びます。有限性によって最短点が存在し、定義の下限と一致することを両方向から示します。

<!-- proof-start -->
### 証明

$V_0=\{0\}$ とします。$i-1<n$ 本まで選んだとき、格子基底の少なくとも一本 $b$ は $V_{i-1}$ の外にあります。半径 $\|b\|$ の球にある格子点は[有限性の定理](../PQC2/index.md#thm-pqc2-discrete)から有限個で、$b$ が候補なので空ではありません。この中で $V_{i-1}$ の外にある最短点 $v_i$ を選びます。球の外の点はそれより長いため全候補の最短点です。$v_i\ne0$ なので $r_i=\|v_i\|>0$。

$V_{i-1}\subset V_i$ なので候補集合は縮小し、$r_i\le r_{i+1}$ です。$v_1,\ldots,v_i$ は独立で全て長さ $r_i$ 以下ですから、[格子の逐次最小値の定義](#def-pqc3-successive-minima)より $\lambda_i\le r_i$ です。

逆に半径 $r$ の球が $i$ 本の独立な格子ベクトルを含むなら、次元 $i-1$ の $V_{i-1}$ に全ては入りません。その外にある一本 $x$ に対して、$v_i$ の選び方より $r_i\le\|x\|\le r$。すべてのそのような $r$ について成立するので $r_i\le\lambda_i$ です。よって $r_i=\lambda_i$。最後の主張も最短点の選び方そのものです。
<!-- proof-end -->

この選択は実線形独立な点を作るもので、整数係数で格子全体を生成するとは主張していません。例えば $\mathbb Z^2$ の独立な $(1,0),(0,2)$ は格子全体の基底ではありません。独立性と整数基底条件は[PQC2の整数変換判定](../PQC2/index.md#thm-pqc2-basis-change)で区別します。

## 3. 最短ベクトルと体積の積

単位閉球 $C_1$ の体積を $\kappa_n$ と書きます。これは正の有限値です。線形拡大 $rI_n$ により $r>0$ で体積は $\kappa_n r^n$ になります。半径を

$$
r_0=2(D/\kappa_n)^{1/n}
$$

にすると $\kappa_n r_0^n=2^nD$ なので、[Minkowskiの凸体定理](../../../代数系/NDA/NDA3/index.md#thm-nda3-minkowski)から $\lambda_1\le r_0$ です。平面では $\kappa_2=\pi$ です。余体積6なら $\lambda_1\le2\sqrt{6/\pi}$ であり、これは約2.76です。

さらに全ての逐次最小値の積を評価できます。Euclid球の対称性を使って、短い方向と長い方向を別々の倍率で変換します。

<a id="thm-pqc3-volume"></a>

<!-- formal-statement-start -->
> **定理（Euclid球に対する逐次最小値の体積評価）**
>
> 全階数格子 $L\subset\mathbb R^n$ の余体積を $D$、単位Euclid閉球の体積を $\kappa_n$ とすると、

$$
D\le\prod_{i=1}^n\lambda_i(L)\le\frac{2^n}{\kappa_n}D.
$$

> 特に $\lambda_1(L)\le2(D/\kappa_n)^{1/n}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

逐次最小値を実現するベクトルを直交化し、行列式から下界を得ます。上界では、その直交方向を $1/\lambda_i$ 倍する線形写像を作り、変換後の格子に長さ1未満の非零点がないことを示します。

<!-- proof-start -->
### 証明

[逐次最小値を実現する独立ベクトル](#thm-pqc3-greedy) $v_i$ を選び、$M=(v_1\ \cdots\ v_n)$ と置きます。各列は $L=B\mathbb Z^n$ の点なので $M=BZ$ と書ける整数行列 $Z$ が存在します。$M$ は可逆なので $\det Z$ は非零整数です。[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative)から

$$
|\det M|=D|\det Z|\ge D.
$$

[Gram--SchmidtによるQR分解](../../../基礎科目/F0/F0-00E1/index.md#thm-f0-00e1-qr-existence)を $M$ に適用し、$M=QR$ とします。$Q$ は直交行列、$R$ は上三角です。

対角成分 $R_{ii}$ は $v_i$ から以前の方向への射影を除いたベクトルの長さです。直交分解の二乗ノルムの和から、

$$
0<R_{ii}\le\|v_i\|=\lambda_i.
$$

また $Q^{\mathsf T}Q=I_n$ から $|\det Q|=1$ です。[三角行列の行列式](../../../基礎科目/LA/LA3C/index.md#thm-la3c-triangular-determinant)を $R$ に適用して

$$
D\le|\det M|=\prod_{i=1}^n R_{ii}
\le\prod_{i=1}^n\lambda_i.
$$

上界を示します。$Q$ の列を $q_i$ とすると、$q_1,\ldots,q_i$ は $V_i$ の正規直交基底です。線形写像 $T$ を

$$
Tq_i=\lambda_i^{-1}q_i
$$

で定めます。正の $\lambda_i$ で割っているので可逆です。行列表現は $T=Q\operatorname{diag}(\lambda_i^{-1})Q^{\mathsf T}$ であり、

$$
\operatorname{covol}(TL)=|\det(TB)|
=\frac{D}{\prod_i\lambda_i}.
$$

任意の非零 $x\in L$ を取り、$x=\sum_{i=1}^n a_iq_i$ と展開し、$a_j\ne0$ となる最大の添字を $j$ とします。すると $x\notin V_{j-1}$ なので $\|x\|\ge\lambda_j$ です。また $i\le j$ なら $\lambda_i\le\lambda_j$。従って

$$
\|Tx\|^2=\sum_{i=1}^j\frac{a_i^2}{\lambda_i^2}
\ge\frac{\sum_{i=1}^j a_i^2}{\lambda_j^2}
=\frac{\|x\|^2}{\lambda_j^2}\ge1.
$$

よって $TL$ に長さ1未満の非零点はありません。もし $\kappa_n>2^n\operatorname{covol}(TL)$ なら、1より小さく十分1に近い $r>0$ を選んで $\kappa_nr^n>2^n\operatorname{covol}(TL)$ とできます。閉球 $C_r$ は原点対称な凸体なので [Minkowskiの凸体定理](../../../代数系/NDA/NDA3/index.md#thm-nda3-minkowski)を $TL,C_r$ に適用すると長さ $r<1$ の非零点を得て矛盾します。従って

$$
\kappa_n\le2^n\operatorname{covol}(TL)
=\frac{2^nD}{\prod_i\lambda_i}.
$$

全ての因子が正なので整理して積の上界が得られます。最後に $\lambda_1^n\le\prod_i\lambda_i$ を使い、正の $n$ 乗根を取れば最短長の上界が従います。
<!-- proof-end -->

平面では $D\le\lambda_1\lambda_2\le4D/\pi$ です。長方形格子では積はちょうど $D$ になりますが、斜めに並ぶ格子では大きくなる場合があります。例えば $b_1=(1,0),b_2=(1/2,\sqrt3/2)$ を基底に取ると余体積は $\sqrt3/2$ です。整数 $u,v$ に対し、点 $ub_1+vb_2$ の標準座標は $(u+v/2,\sqrt3 v/2)$ なので、長さの二乗は

$$
(u+v/2)^2+3v^2/4.
$$

$v=0$ で非零点なら $u^2\ge1$、$|v|\ge2$ なら第二項だけで3以上です。$v=\pm1$ なら第一項は半整数の二乗なので $1/4$ 以上、第二項は $3/4$ です。従って全ての非零点の長さは1以上です。長さ1の独立な $b_1,b_2$ があるので $\lambda_1=\lambda_2=1$、積は $1>\sqrt3/2=D$ です。この評価は存在の制約であり、短い点を効率的に見つけるアルゴリズムではありません。次講で探索問題として定式化します。

## 4. 演習

<a id="pqc3-a01"></a>
### PQC3-A01 長方形格子の逐次最小値
- Level: A

$L=\operatorname{diag}(1,4)\mathbb Z^2$ の余体積と $\lambda_1,\lambda_2$ を求めよ。

<!-- solution-start -->
**詳細解答**

[余体積の定義](../PQC2/index.md#def-pqc2-covolume)から $D=4$。点 $(u,4v)$ は非零なら長さ1以上で $(1,0)$ が実現します。半径4未満では $v=0$ なので独立な二本はなく、半径4で $(0,4)$ が入ります。[逐次最小値](#def-pqc3-successive-minima)は $1,4$ です。
<!-- solution-end -->

<a id="pqc3-a02"></a>
### PQC3-A02 折り返しの衝突
- Level: A

$L=3\mathbb Z$、$E=[1,5]$ とする。基本領域へ戻すと同一点になる異なる二点を求め、補題の体積条件も確かめよ。

<!-- solution-start -->
**詳細解答**

基本領域は $[0,3)$、余体積3です。$E$ の長さ4は3より大きいので[Blichfeldt補題](../../../代数系/NDA/NDA3/index.md#lem-nda3-blichfeldt)の条件を満たします。$x=4,y=1$ はともに $E$ にあり、$4=3+1$ と $1=0+1$ なので同じ代表元1へ移ります。差は3で非零格子点です。
<!-- solution-end -->

<a id="pqc3-a03"></a>
### PQC3-A03 球の半径の上界
- Level: A

平面で余体積 $\pi$ の格子の最短長を Minkowskiの凸体定理で上から評価せよ。

<!-- solution-start -->
**詳細解答**

閉円板の面積は $\pi r^2$ です。閾値 $2^2 D=4\pi$ 以上とするには $r^2\ge4$、従って $r=2$ で十分です。[Minkowskiの凸体定理](../../../代数系/NDA/NDA3/index.md#thm-nda3-minkowski)から長さ2以下の非零点が存在し $\lambda_1\le2$ です。
<!-- solution-end -->

<a id="pqc3-a04"></a>
### PQC3-A04 相似拡大
- Level: A

$a>0$ とする。$\lambda_i(aL)=a\lambda_i(L)$ と $\operatorname{covol}(aL)=a^nD$ を示せ。

<!-- solution-start -->
**詳細解答**

写像 $x\mapsto ax$ は全単射で、長さを $a$ 倍し独立性を保存します。$aL\cap C_r=a(L\cap C_{r/a})$ なので[格子の逐次最小値の定義](#def-pqc3-successive-minima)で半径の候補集合を $a$ 倍すると下限も $a$ 倍になります。基底は $aB$ で、行列式は各列から $a$ を出して $a^n\det B$。余体積は $a^nD$ です。
<!-- solution-end -->

<a id="pqc3-b01"></a>
### PQC3-B01 等号での閉性
- Level: B

$L=2\mathbb Z$、$K=(-2,2)$ について体積条件と結論を調べ、閉区間に替えた場合も説明せよ。

<!-- solution-start -->
**詳細解答**

余体積2、$n=1$ なので閾値4です。開区間の長さは4ですが非零点 $\pm2$ を含みません。従って閉性を外した等号版は偽です。閉区間 $[-2,2]$ ならコンパクトで内部非空、凸かつ原点対称で、$\pm2$ が入ります。[Minkowskiの凸体定理](../../../代数系/NDA/NDA3/index.md#thm-nda3-minkowski)の等号証明で極限が $K$ に入るために閉性が必要です。
<!-- solution-end -->

<a id="pqc3-b02"></a>
### PQC3-B02 斜めの格子
- Level: B

$L=\{(2u+v,v):u,v\in\mathbb Z\}$ の逐次最小値とその積を求めよ。

<!-- solution-start -->
**詳細解答**

基底は $b_1=(2,0),b_2=(1,1)$ なので、[余体積の定義](../PQC2/index.md#def-pqc2-covolume)から

$$
D=|2\cdot1-0\cdot1|=2.
$$

点の長さの二乗は $(2u+v)^2+v^2$ です。

- $v=0$ なら非零点の長さは2以上です。
- $|v|\ge2$ でも長さは2以上です。
- $v=\pm1$ のとき $2u+v$ は奇数なので絶対値1以上、長さは $\sqrt2$ 以上です。

$(u,v)=(0,1),(-1,1)$ から得られる $(1,1),(-1,1)$ はともに長さ $\sqrt2$ です。二点を列とする行列の行列式は

$$
1\cdot1-(-1)\cdot1=2
$$

なので、[行列式による可逆性判定](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible)より実線形独立です。従って $\lambda_1=\lambda_2=\sqrt2$、積は2です。[体積評価](#thm-pqc3-volume)の $2\le2\le8/\pi$ を満たします。
<!-- solution-end -->

<a id="pqc3-b03"></a>
### PQC3-B03 等体積でも最短長が異なる
- Level: B

$0<a\le1$、$L_a=\operatorname{diag}(a,1/a)\mathbb Z^2$ とする。逐次最小値を求め、余体積だけから $\lambda_1$ の正の一様下界は得られないことを示せ。

<!-- solution-start -->
**詳細解答**

点 $(au,v/a)$ の長さは、$u\ne0$ なら $a$ 以上、$v\ne0$ なら $1/a\ge a$ 以上です。$(a,0)$ が最短長 $a$ を実現します。半径 $1/a$ 未満では $v=0$ の点だけで、半径 $1/a$ で $(0,1/a)$ が入ります。よって $\lambda_2=1/a$。余体積は $a/a=1$、積も1ですが $a\downarrow0$ で $\lambda_1\to0$ です。
<!-- solution-end -->

<a id="pqc3-c01"></a>
### PQC3-C01 積の評価と独立方向
- Level: C

平面格子で余体積 $D=3$、$\lambda_1=1$ と分かっている。$\lambda_2$ の上下界を導き、下界が実現可能であることを示せ。さらに $\lambda_2$ より短い格子点が最短ベクトルの張る直線上にあることを証明せよ。

<!-- solution-start -->
**詳細解答**

[Euclid球に対する体積評価](#thm-pqc3-volume)に $n=2,\kappa_2=\pi$ を入れると

$$
3\le 1\cdot\lambda_2\le12/\pi.
$$

$L=\operatorname{diag}(1,3)\mathbb Z^2$ では余体積3です。非零点の長さは1以上で $(1,0)$ が実現し、縦座標が非零なら長さ3以上です。$(0,3)$ が独立な二本目なので $\lambda_2=3$ で下界を実現します。

一般の格子で長さ1の最短点 $v_1$ を選びます。もし直線 $\mathbb Rv_1$ の外に長さ $\lambda_2$ 未満の点 $x$ があるなら、$v_1,x$ は独立です。上で $\lambda_2\ge3>1$ と分かったので半径 $\max(1,\|x\|)<\lambda_2$ に独立な二本が入ることになり、[格子の逐次最小値の定義](#def-pqc3-successive-minima)に矛盾します。
<!-- solution-end -->

## 5. 参考文献

- Chris Peikert, [A Decade of Lattice Cryptography](https://eprint.iacr.org/2015/939)：格子の幾何と計算問題。
- Jeffrey Hoffstein, Jill Pipher, Joseph H. Silverman, [An Introduction to Mathematical Cryptography](https://link.springer.com/book/10.1007/978-1-4939-1711-2)：格子と暗号の基礎。
