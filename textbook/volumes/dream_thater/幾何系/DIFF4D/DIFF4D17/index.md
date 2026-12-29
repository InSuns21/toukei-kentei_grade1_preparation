# DIFF4D17 adjunction inequality・埋込み曲面の種数下界

前講では非零のSW不変量が正スカラー曲率計量や連結和分解を制約することを学びました。今回は同じ非零性を使い、4次元多様体の内部に埋め込む曲面の形を制約します。曲面が表すホモロジー類を固定しても、その曲面の種数（取っ手の数）は一意とは限りません。どれだけ取っ手を減らせるでしょうか。

## 1. 曲面と基本類を結び付ける整数

以下、$X$ は閉連結向き付き滑らかな4多様体、$b^+=b_2^+(X)>1$ とします。$b_2^+$ は実二次コホモロジーの交叉形式の正の慣性指数です（[符号数の定義](../../TOP4D/TOP4D1/index.md#def-top4d1-signature)）。$\Sigma$ は閉連結向き付き滑らかな埋込み曲面、$A=[\Sigma]\in H_2(X;\mathbb Z)$ はその基本類の像です。曲面のEuler標数は $\chi(\Sigma)=2-2g(\Sigma)$ です。$A$ が非ねじれとは、どの正整数倍も零にならないことをいいます。

[4次元の交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form)では、ホモロジー類 $A$ の平方を Poincaré 双対 $\operatorname{PD}(A)\in H^2(X;\mathbb Z)$ の cup 積で計算します。

$$
A^2=\langle\operatorname{PD}(A)\smile\operatorname{PD}(A),[X]\rangle.
$$

[幾何的交叉と双対類の評価](../../ATOP/ATOP42/index.md#thm-atop42-geometric-intersection)により、これは $X$ 内で $\Sigma$ を微小にずらした曲面との符号付き交点数です。具体的には向きを持つ実階数2の法束 $\nu_\Sigma$ の横断切断を取り、そのグラフを微小変位とすると、交点は切断の零点です。符号付き零点数はEuler数なので

$$
A^2=\langle e(\nu_\Sigma),[\Sigma]\rangle.
$$

自己交叉が零なら法束は自明です（閉向き付き曲面上の向き付き実2平面束はEuler類で分類されます）。従って管状近傍は $\Sigma\times D^2$ となり、境界は $\Sigma\times S^1$ です。例えば積 $S\times T$ の $S\times\{p\}$ は法束が固定ベクトル空間 $T_pT$ の自明束なので自己交叉0です。一方、別の因子 $\{q\}\times T$ とは正の交点が1個あるため、$[S\times\{p\}]$ は非ねじれです。

SW方程式を解いたとき、どの[Spinᶜ構造](../DIFF4D2/index.md#def-diff4d2-spinc-structure)が非零の不変量を与えるかを整理します。その構造に伴う複素線束を[行列式線束](../DIFF4D2/index.md#def-diff4d2-det-line) $L$ と呼びます。第一Chern類 $c_1(L)$ はその線束の整数係数二次コホモロジー類です。

[SW不変量](../DIFF4D15/index.md#def-diff4d15-invariant) は期待次元に応じた挿入の評価であり、モジュライ空間が空なら零です。[SW期待次元公式](../DIFF4D13/index.md#thm-diff4d13-index)の実指数を $d$ とすると、挿入とは次数 $d$ のコホモロジー類をモジュライ空間の基本類に評価することです。

点挿入の次数は2であり、一般挿入では一次ホモロジー由来の次数1の類も用います。$b_1=\dim H^1(X;\mathbb R)=0$ なら次数1の挿入はなく、$d=2k\ge0$ のとき点挿入の $k$ 乗を用います。$d=0$ なら符号付き解数そのものです。

$b^+>1$ のときは [SWコボルディズム不変性](../DIFF4D15/index.md#thm-diff4d15-invariance) により一般の計量・摂動の選択に依存しません。

<a id="def-diff4d17-basic-class"></a>

<!-- formal-statement-start -->
> **定義（SW基本類）**  
> $X$ を閉連結向き付き滑らかな4多様体とし、$b_2^+(X)>1$ とする。あるSpinᶜ構造 $\mathfrak s$ の行列式線束 $L$ について

$$
K=c_1(L)\in H^2(X;\mathbb Z)
$$

> であり、その構造の通常のSW不変量が少なくとも一つの許される挿入で非零であるとき、$K$ をSW基本類という。
> $b_1=0$ の場合には非負偶数期待次元の点挿入の値で判定する。負次元または正の奇数次元の構造はこの場合には基本類を与えない。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d17-basic-class -->
**定義の確認**。例えば閉連結向き付き滑らかな4多様体 $X$ が $b^+=3$ を持ち、ホモロジー向きを固定した上であるSpinᶜ構造の $c_1(L)=0$、期待次元0で、一般の摂動による既約正則な解の符号が $+1,+1,-1$ であったとします。値を計算すると

$$
1+1-1=1\ne0
$$

なので $K=0$ は基本類です。これは計数の仕組みを確認する仮想例です。

実例としてK3曲面では、$b^+=3$、自明な行列式線束を持つ構造の期待次元0、SW不変量の絶対値1が知られています（[Fintushel, Lecture 2, §4, p.13](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf)）。従って零類が実際に基本類になります。単に $c_1(L)=0$、期待次元0というだけでは非零性は従いません。
<!-- definition-example-end -->

基本類は曲面に制限できます。$K(A)=\langle K,A\rangle$ は整数であり、線束を曲面に制限した第一Chern数です。曲面の向きを反転すると $A$ は $-A$ になり、$(-A)^2=A^2$、$K(-A)=-K(A)$ です。種数は向き反転で不変です。従って絶対値 $|K(A)|$ が自然に現れます。

## 2. 随伴不等式

<a id="thm-diff4d17-adjunction"></a>

<!-- formal-statement-start -->
> **定理（SW随伴不等式）**  
> $X$ を閉連結向き付き滑らかな4多様体、$b_2^+(X)>1$、$K$ をSW基本類とする。$\Sigma\subset X$ は閉連結向き付き滑らかな埋込み曲面で、種数 $g\ge1$、$A=[\Sigma]$ は非ねじれ、$A^2\ge0$ とする。このとき

$$
2g-2\ge A^2+|\langle K,A\rangle|.
$$
<!-- formal-statement-end -->

これはKronheimer–Mrowkaらの随伴不等式を外部定理として用いたものです。[Stipsicz, Symplectic 4–manifolds, Stein domains, Seiberg–Witten theory and mapping class groups, Theorem 2.2, p.176](https://msp.org/gtm/2015/19-1/gtm-v19-n1-p07-s.pdf) および [Fintushel, A Course on Smooth 4-Manifolds, Lecture 2, §3, p.12](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf) を参照します。ここでは仮定を上記の範囲に絞ります。

### 証明機構：自己交叉が零のとき

非零SW不変量は任意の一般的な計量・摂動で解の存在を保証します。さらに固定計量で[正則な摂動](../DIFF4D14/index.md#thm-diff4d14-regular)を滑らかに零へ近づけると、[SWコンパクト性](../DIFF4D14/index.md#thm-diff4d14-compact) により非摂動解が得られます。この解が、曲面の近くに長い領域を入れた計量にも存在する点が重要です。

$A^2=0$ とします。自明な法束を使って $\Sigma\times S^1$ に沿い長さ $T$ の首を入れ、積領域 $\Sigma\times S^1\times[0,T]$ を作ります。$\Sigma$ には面積1の定曲率計量、円周には長さ1の計量を入れます。種数1では平坦計量、種数2以上では一様化定理による負の定曲率計量を面積1に規格化します（定曲率計量の存在はここでは入力とします）。残部の計量は $T$ に依らないように選びます。[閉曲面の Gauss--Bonnet の定理](../../GEO/GEO19/index.md#thm-geo19-gauss-bonnet-closed) から、Gauss曲率を $k_\Sigma$ と書けば、定数であるため

$$
k_\Sigma\cdot1=\int_\Sigma k_\Sigma\,dA_\Sigma
=2\pi\chi(\Sigma).
$$

2次元のスカラー曲率はGauss曲率の2倍であり、円周と区間の積方向は平坦なので、首のスカラー曲率は

$$
s=2k_\Sigma=4\pi(2-2g).
$$

[SWスピノルのスカラー恒等式](../DIFF4D12/index.md#prop-diff4d12-scalar-identity) の積分形を用います。ここから接続を $B$、その曲率を $F_B$ と書き、ホモロジー類 $A$ と区別します。$\nabla^B$ は行列式接続 $B$ から誘導されるスピノル接続です。$\psi$ はスピノル、$u=|\psi|^2$、$s_-=\max(-s,0)$、$dV$ は4次元の体積形式です。閉多様体ではLaplacianの積分が零なので

$$
0=\int_X\left(|\nabla^B\psi|^2+\frac{s u}{4}+\frac{u^2}{4}\right)dV.
$$

です。非負の微分項を捨てると $\int u^2\le\int s_-u$、[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)を実関数の $L^2(X,dV)$ 内積に適用すると

$$
\int_Xu^2\,dV
\le\int_Xs_-u\,dV
\le\left(\int_Xs_-^2\,dV\right)^{1/2}
\left(\int_Xu^2\,dV\right)^{1/2}.
$$

右端の最後の因子が正ならそれで割って二乗し、$\int_Xu^2\,dV\le\int_Xs_-^2\,dV$ を得ます。因子が零なら同じ不等式は成立します。[SW二次写像の固有値とノルム](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) の規格化 $|F_B^+|^2=u^2/8$ と合わせて

$$
\int_X|F_B^+|^2\le\frac18\int_Xs_-^2.
$$

[SW曲率のL²評価](../DIFF4D12/index.md#prop-diff4d12-curvature-bound) を再現すると、虚数値曲率では実2形式 $F_B/i$ を用いると $(F_B/i)\wedge(F_B/i)=(|F_B^+|^2-|F_B^-|^2)dV$ です。従ってChern数に対応する定数 $C_X=\int_X(F_B/i)\wedge(F_B/i)$ は計量によらず、

$$
\int_X|F_B|^2=2\int_X|F_B^+|^2-C_X
\le \frac14\int_X s_-^2-C_X.
$$

他方、首の各切片 $\Sigma_{(\theta,t)}=\Sigma\times\{\theta\}\times\{t\}$ は元の曲面と同じホモロジー類 $A$ を表します。行列式線束のChern–Weil表示により、曲率積分の絶対値は

$$
\left|\int_{\Sigma_{(\theta,t)}}F_B/i\right|
=2\pi|K(A)|.
$$

切片上では $F_B/i$ の制限を実関数 $f_{\theta,t}$ と面積形式の積 $f_{\theta,t}\,dA_\Sigma$ と書けます。面積が1なので[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) により

$$
4\pi^2K(A)^2
=\left(\int_\Sigma f_{\theta,t}\,dA_\Sigma\right)^2
\le\int_\Sigma f_{\theta,t}^2\,dA_\Sigma.
$$

全曲率のノルムは切片への制限のノルム以上で、円周長1、区間長 $T$ について積分して

$$
4\pi^2 K(A)^2T\le \int_X |F_B|^2.
$$

首の $s_-$ は $8\pi(g-1)$、残部の積分は $T$ に依らない定数です。以上の上下界を合わせると、ある定数 $C$ について

$$
4\pi^2 K(A)^2T\le16\pi^2(g-1)^2T+C.
$$

$4\pi^2T$ で割ると

$$
K(A)^2\le4(g-1)^2+\frac{C}{4\pi^2T}.
$$

左辺は計量や $T$ に依らない整数の平方です。$T\to\infty$ で最後の項が零に収束し、$K(A)^2\le4(g-1)^2$ となります。$g\ge1$ より $|K(A)|\le2g-2$ となります。

ここでは固定計量での摂動極限と、異なる計量での数値不等式の極限を区別しました。$T\to\infty$ で解自体の収束を仮定する必要はありません。法束自明性、首の計量構成および基本類の非零性がそれぞれ使われています。

### 正の自己交叉で増える項

$q=A^2>0$ の場合、ここでは特に単連結で全基本類の期待次元が0のケースについて、曲面上の $q$ 点をブローアップして自己交叉を下げる方法があります。これは曲面を局所的に複素座標の一方の軸と見なす向き付き座標を選び、各点を自己交叉 $-1$ の例外球面に置き換える操作です。

ブローアップ後の多様体を $\widetilde X$、例外球面を元の点に縮める写像を $\pi:\widetilde X\to X$ とします。$e_j\in H_2(\widetilde X;\mathbb Z)$ は例外球面の類、ここでの $A$ は元のホモロジー直和成分への包含とします。新しい曲面の類は

$$
A'=A-\sum_{j=1}^q e_j
$$

です。元の類は各 $e_j$ と直交し、$e_i\cdot e_j=-\delta_{ij}$ なので

$$
(A')^2=q+\sum_{j=1}^q(-1)=0.
$$

局所円板は新しい局所円板へ置き換わるため曲面の種数は同じです。例外方向は負定値なので $b^+$ は不変で、縮約写像が $A'$ を $A$ に送るため非ねじれ性も保たれます。

[SWのブローアップ公式（Fintushel, Lecture 2, §5）](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf) は元の基本類から新たな基本類

$$
K'=\pi^*K+\sum_j\epsilon_j E_j
$$

を与えます。ここで $\epsilon_j=\pm1$、$E_j$ は $e_j$ のPoincaré双対、$\pi^*K$ はコホモロジーの引戻しです。

交叉形式から

$$
E_i(e_j)=e_i\cdot e_j=-\delta_{ij},\qquad E_i(A)=0,\qquad \pi^*K(e_j)=0
$$

なので $E_i(A')=1$ です。その曲面上の評価は

$$
K'(A')=K(A)+\sum_{j=1}^q\epsilon_j.
$$

全符号を $K(A)$ の符号に合わせる（$K(A)=0$ なら全て正にする）と絶対値は $|K(A)|+q$ です。新しい曲面に自己交叉0の場合の評価を適用して随伴不等式の右辺を得ます。この部分はブローアップによる基本類非零性の保存という外部入力を使う見取り図です。この計算は上記の単連結かつ全基本類の期待次元が0の場合の証明機構です。一般の場合の随伴不等式は引用した外部定理を用います。

## 3. 種数の整数下界

$\lceil x\rceil$ は実数 $x$ 以上の最小の整数（天井関数）です。種数が整数であることを利用します。

<a id="prop-diff4d17-genus-bound"></a>

<!-- formal-statement-start -->
> **命題（SW種数下界）**  
> [SW随伴不等式](#thm-diff4d17-adjunction) の仮定を満たす曲面について

$$
g(\Sigma)\ge 1+\left\lceil \frac{A^2+|K(A)|}{2}\right\rceil.
$$

> 同じ $X,A$ に複数のSW基本類 $K_i$ がある場合、右辺の最大値も種数の下界である。
<!-- formal-statement-end -->

### 証明の見取り図

不等式を種数について解き、整数であることを使います。

<!-- proof-start -->
### 証明

[SW随伴不等式](#thm-diff4d17-adjunction)を2で割ると $g-1\ge(A^2+|K(A)|)/2$。$g-1$ は整数なので右辺以上の最小整数である天井関数で置き換えられます。複数の基本類がある場合、同じ曲面について各不等式が成立します。従ってそれらの右辺の最大値以上です。
<!-- proof-end -->

例えば $A^2=6$、$K(A)=-4$ なら $2g-2\ge6+4=10$、よって $g\ge6$。この下界は存在定理ではありません。実際に種数6の曲面があるかは別途構成が必要です。

種数0の曲面に定理を直接適用することはできません。ただし局所的に取っ手を一つ追加すれば種数1で同じ類を表せます。4球内の円板を境界が同じ取っ手付き曲面に置き換えると、差の2サイクルは4球内で境界となるためホモロジー類は変わりません。従って $A^2+|K(A)|>0$ なら種数0も排除できます。$A^2=K(A)=0$ の場合、この方法では種数0を排除しません。

## 4. K3曲面での読み方

K3曲面の標準的な滑らかな構造では $b^+=3$ で、零類がSW基本類であることが知られています（[Fintushel, 同講義 §4, p.13](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf)）。この非零性を入力すると、例えば自己交叉4の非ねじれ類を表す曲面は $2g-2\ge4$、従って $g\ge3$ です。種数0についても取っ手追加で排除できます。次講で具体的なKähler曲面の基本類の計算を学びます。

仮定を落とすとどうなるでしょうか。小さい4球内の標準的な2球面は零ホモロジー類を表し、自己交叉も零です。種数条件も非ねじれ条件も満たさないので、これに形式的に $-2\ge0$ を要求してはなりません。例外球面では自己交叉が負であり、同じ定理の適用外です。また $b^+=1$ のときは [SWコボルディズム不変性](../DIFF4D15/index.md#thm-diff4d15-invariance) がchamberをまたいで成立しないため、同じ非零性から任意の長い首の計量へ解を運ぶことはできません。

## 5. 演習と詳細解答

<a id="ex-diff4d17-a1"></a>

### DIFF4D17-A1 向き反転
- Level: A

$A^2=8$、$K(A)=-2$ とする。$-A$ の自己交叉と評価を求めよ。

<!-- solution-start -->
**詳細解答**。双線形性により $(-A)^2=(-1)^2 A^2=8$、線形性により $K(-A)=-K(A)=2$。絶対値は両方2なので種数下界は変わりません。
<!-- solution-end -->

<a id="ex-diff4d17-a2"></a>

### DIFF4D17-A2 零次元の計数
- Level: A

$b^+=3$、あるSpinᶜ構造の期待次元0の解の符号が $+,+,-,-$ であった。その計数は基本類の非零性を示すか。

<!-- solution-start -->
**詳細解答**。[SW不変量](../DIFF4D15/index.md#def-diff4d15-invariant) は $1+1-1-1=0$。従ってこの構造の値は零です。この構造以外の値や、同じ第一Chern類の別の構造の可能性まではこの計算だけで否定できません。
<!-- solution-end -->

<a id="ex-diff4d17-a3"></a>

### DIFF4D17-A3 種数下界
- Level: A

随伴不等式の仮定の下で $A^2=10$、$K(A)=2$ とする。種数下界を求めよ。

<!-- solution-start -->
**詳細解答**。[SW種数下界](#prop-diff4d17-genus-bound) に代入して $g\ge1+(10+2)/2=7$。
<!-- solution-end -->

<a id="ex-diff4d17-a4"></a>

### DIFF4D17-A4 トーラスの制約
- Level: A

随伴不等式の仮定を満たすトーラスの自己交叉と基本類の評価を求めよ。

<!-- solution-start -->
**詳細解答**。$g=1$ なので [SW随伴不等式](#thm-diff4d17-adjunction) は $0\ge A^2+|K(A)|$。両項が非負のため $A^2=0$、$K(A)=0$ です。
<!-- solution-end -->

<a id="ex-diff4d17-b1"></a>

### DIFF4D17-B1 二つの基本類
- Level: B

同一の非ねじれ類 $A$ に $A^2=4$、基本類 $K_1,K_2$ に $K_1(A)=2,K_2(A)=-6$ が成り立つとする。$b^+>1$ として種数2〜5の代表を排除できるか。

<!-- solution-start -->
**詳細解答**。[SW種数下界](#prop-diff4d17-genus-bound) により $K_1$ から $g\ge1+(4+2)/2=4$、$K_2$ から $g\ge1+(4+6)/2=6$。両方成立する必要があるので2〜5は全て排除されます。種数6の存在までは従いません。
<!-- solution-end -->

<a id="ex-diff4d17-b2"></a>

### DIFF4D17-B2 自己交叉を下げる計算
- Level: B

閉連結単連結向き付き滑らかな4多様体で $b^+>1$、全基本類の期待次元が0であるとする。$K$ は基本類、$A$ は種数1以上の埋込み曲面の類とし、$A^2=3,K(A)=-5$ とする。曲面の3点をブローアップした類を $A'=A-e_1-e_2-e_3$ とする。$e_j$ は互いに直交して平方 $-1$、元の類と直交する。$K'=\pi^*K+\sum_j\epsilon_j E_j$（$E_j=\operatorname{PD}(e_j)$、$\epsilon_j=\pm1$）の評価の絶対値を最大にする符号と下界を求めよ。

<!-- solution-start -->
**詳細解答**。$(A')^2=3-1-1-1=0$。$E_j(A')=-E_j(e_j)=1$ なので $K'(A')=-5+\epsilon_1+\epsilon_2+\epsilon_3$。全て $-1$ なら $-8$ で絶対値8となり、三角不等式からこれが最大。§2で引用した [SWのブローアップ公式（Fintushel, Lecture 2, §5）](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf) は、この仮定で選んだ符号の基本類の存在を保証し、元の類の正の平方から非ねじれ性も従うので、自己交叉0の [SW随伴不等式](#thm-diff4d17-adjunction) は $2g-2\ge8$、$g\ge5$ を与えます。
<!-- solution-end -->

<a id="ex-diff4d17-b3"></a>

### DIFF4D17-B3 首の長さを無限にする
- Level: B

面積1、円周長1の積領域で $g=3$ とする。$4\pi^2 K(A)^2 T\le\frac14\int_X s_-^2-C_X$ が全ての $T>1$ で成立し、残部の寄与は有界とする。ここで $O(1)$ は $T\to\infty$ で有界な量を表す。$|K(A)|$ の上界を求めよ。

<!-- solution-start -->
**詳細解答**。首の $s_-=8\pi(3-1)=16\pi$。従って $\int_Xs_-^2=(16\pi)^2T+O(1)$ であり、$4\pi^2 K(A)^2T\le64\pi^2T+O(1)$。$4\pi^2T$ で割り極限を取ると $K(A)^2\le16$、$|K(A)|\le4$。有限の $T$ の端部の寄与を零と置いていないことが重要です。
<!-- solution-end -->

<a id="ex-diff4d17-c1"></a>

### DIFF4D17-C1 埋込みの可否と仮定
- Level: C

$b^+=3$ の閉連結向き付き滑らかな4多様体で $K=0$ がSW基本類とする。非ねじれ類 $A$ は $A^2=4$、非ねじれ類 $B$ は $B^2=-2$ とする。$A$ の種数0,1,2の代表と、$B$ の種数0の代表を随伴不等式だけで排除できるか。$A$ に種数3の代表が見つかったとき何が言えるか。

<!-- solution-start -->
**詳細解答**。$A$ に種数1以上の代表があれば [SW随伴不等式](#thm-diff4d17-adjunction) は $2g-2\ge4$、$g\ge3$ を要求するので1,2は不可能です。種数0の代表があるなら4球内で取っ手を一つ追加した種数1の同じ類の代表が存在するため矛盾します。$B$ は自己交叉が負で種数0も仮定外なので、この定理だけでは排除できません。$A$ の種数3の代表が実際に見つかれば、下界と実現が一致するため最小種数は3です。
<!-- solution-end -->

## 6. 次の問い

随伴不等式の計算にはSW基本類が必要です。次は複素幾何から基本類を具体的に得て、ブローアップでそれがどう変化するかを調べます。
