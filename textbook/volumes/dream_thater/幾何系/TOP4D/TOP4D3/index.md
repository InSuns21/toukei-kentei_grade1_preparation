# TOP4D3 spinと交叉形式・w2・Kirby–Siebenmann不変量の区別

前講の[偶形式と奇形式](../TOP4D2/index.md#def-top4d2-parity)は、自己交叉が全て偶数かどうかを区別しました。今度はその整数の偶奇から、接空間の回転を二重被覆へ持ち上げられるかを読み取ります。さらに、位相多様体が滑らかな構造を持てるかという別の問いを区別します。

以下、$M$ は連結・閉・向き付き4次元多様体とします（閉とはコンパクトかつ境界なし）。まず滑らかな場合を考え、最後に位相多様体へ広げます。

係数体を $A=\mathbb F_2=\mathbb Z/2$ とし、整数係数から二元係数への還元を $\rho$ と書きます。$H^i(M;G)$ と $H_i(M;G)$ は係数群 $G$ の特異コホモロジーと特異ホモロジーです。

$\langle a,z\rangle$ は同じ次数のコホモロジー類 $a$ のホモロジー類 $z$ への評価、$\smile$ は [cup積](../../ATOP/ATOP31/index.md#def-atop31-cup) を表します。

向きから定まる [基本類](../../ATOP/ATOP34/index.md#def-atop34-fundamental-class) とその還元は、それぞれ

$$
[M]\in H_4(M;\mathbb Z),\qquad
[M]_2=\rho[M]\in H_4(M;A)
$$

です。

## 1. 回転の持ち上げと自己交叉

滑らかな $M$ に Riemann 計量を一つ選びます。接束 $TM$ の [向き付き直交枠束](../../GBG/GBG29/index.md#def-gbg29-oriented-frame) の局所枠は、重なりで $SO(4)$ の遷移関数によって結ばれます。ここで $SO(4)$ は行列式1の実直交4次行列の群です。[スピン構造](../../GBG/GBG29/index.md#def-gbg29-spin-structure)とは、その枠束の遷移関数を二重被覆 $\operatorname{Spin}(4)\to SO(4)$ へ整合的に持ち上げる束です。例えば標準枠が大域的に存在すれば、全ての遷移関数を恒等元に選べるため持ち上げも恒等元で作れます。

各二重共通部分だけなら持ち上げを選べても、三重共通部分で積に符号 $-1$ が残ることがあります。その符号のコホモロジー類が [第二Stiefel–Whitney類](../../GBG/GBG29/index.md#def-gbg29-w2) $w_2(TM)$ です。GBG29での Čech コホモロジーとここでの特異コホモロジーは、多様体上では標準的に同一視できます（可縮な有限重共通部分を持つ良い被覆による比較定理を用います）。[スピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction) は

$$
M\text{ がスピン構造を持つ}
\quad\Longleftrightarrow\quad w_2(TM)=0
$$

という同値です。個々の三重共通部分で符号が $+1$ かどうか（加法的な二元係数では $0$ かどうか）ではなく、符号を表すコサイクルの類が零かを判定する点に注意します。

一方、[中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form) $Q_M$ は整数係数の $L=H^2(M;\mathbb Z)/\operatorname{Tor}$ 上に

$$
Q_M(x,y)=\langle x\smile y,[M]\rangle
$$

で定まりました（右辺では整数係数の代表を取ります）。$\operatorname{Tor}$ は有限位数の元からなる部分群です。ねじれ元 $t$ に対し $kt=0$ となる正整数 $k$ を取れば $k\langle t\smile y,[M]\rangle=0$、値は整数なので $\langle t\smile y,[M]\rangle=0$ です。従って代表の取り方は値に影響しません。

この整数形式の自己交叉を2で割った余りが、回転の持ち上げの障害とどのように結び付くのでしょうか。

## 2. Wu公式の次数2の形

$A$ 係数の二次の類 $a\in H^2(M;A)$ を取ります。四次の類 $a\smile a$ を基本類で評価すると0か1です。二つの類 $a,b$ に対して、[cup積の次数付き可換性](../../ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)と $1+1=0$ により

$$
(a+b)\smile(a+b)=a\smile a+b\smile b
$$

です。加法性が成立し、$A$ のスカラーは0と1だけなのでスカラー倍も保存します。従って $a\mapsto\langle a\smile a,[M]_2\rangle$ は $A$ 上の線形汎関数になります。この汎関数を $w_2$ との交叉で表現できるというのが次の外部定理です。

<a id="thm-top4d3-wu-degree-two"></a>

<!-- formal-statement-start -->
> **定理（Wu公式の次数2の形）**
>
> $M$ を連結閉向き付き滑らかな4次元多様体とし、$w_2(TM)$ を接束の第二Stiefel–Whitney類とする。任意の $a\in H^2(M;A)$ に対して

$$
\langle a\smile a,[M]_2\rangle
=\langle w_2(TM)\smile a,[M]_2\rangle
$$

> が成り立つ。
<!-- formal-statement-end -->

### 公式の根拠と使用範囲

一般の Wu 定理は、コホモロジー演算 Steenrod 平方

$$
Sq^i:H^p(M;A)\to H^{p+i}(M;A)
$$

で定まる Wu 類 $v_i\in H^i(M;A)$ と、接束の第 $k$ Stiefel–Whitney類 $w_k=w_k(TM)\in H^k(M;A)$ を結びます。

添字 $i,j,k,p$ は非負整数で、$\sum_{i+j=k}$ は次数の和が $k$ になる全ての組についての和です。ここでは演算の構成や一般定理の証明は扱わず、Milnor–Stasheff, *Characteristic Classes* (1974), §11, Theorem 11.14 と Corollary 11.15 の入力を用います。

必要な部分は $Sq^0a=a$、次数 $i$ の類 $a$ に対する $Sq^ia=a\smile a$、正次数の平方が単位元に作用すると零になること、および

$$
\langle v_i\smile b,[M]_2\rangle
=\langle Sq^i b,[M]_2\rangle,\quad
w_k=\sum_{i+j=k}Sq^i v_j
$$

です。ここで $b$ の次数は $4-i$、$v_0=1$ です。第一Stiefel–Whitney類 $w_1$ は向き付けの障害で、向き付きなので零です。次数1では $w_1=v_1+Sq^1(1)=v_1$ なので $v_1=0$ です。次数2では

$$
w_2=v_2+Sq^1v_1+Sq^2(1)=v_2.
$$

従って $i=2,b=a$ と代入すると $Sq^2a=a\smile a$ なので上の式になります。一般の Wu 定理の証明ではなく、向き付き4次元への特殊化をここで導きました。

[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) と $A$ 上の評価の完全性によって、任意の $a$ との交叉を知れば $w_2$ 自体が一意に決まります。具体的な完全性の使い方は次節で示します。

## 3. 整数形式から判定できる条件

整数係数の交叉形式を調べるときは、$A$ 係数の全ての類を整数係数から得られるかが鍵です。以下の命題は単連結な場合にその問題を解決します。単連結とは道連結で、任意の閉路を基点を固定したまま定値閉路へ連続変形できることです。また、二次のcup積の評価が非退化とは、任意の非零元 $u\in H^2(M;A)$ に対し、$\langle u\smile a,[M]_2\rangle\ne0$ となる $a\in H^2(M;A)$ が存在することです。これは整数形式の単模性とは区別します。

<a id="prop-top4d3-integral-reduction"></a>

<!-- formal-statement-start -->
> **命題（単連結4次元多様体の係数還元）**
>
> $M$ を連結閉向き付き単連結4次元多様体とする。$H^2(M;\mathbb Z)$ は有限階数の自由アーベル群であり、係数還元は同型

$$
H^2(M;\mathbb Z)/2H^2(M;\mathbb Z)
\ \cong\ H^2(M;A)
$$

> を誘導する。また $A$ 係数の二次のcup積の評価は非退化である。
<!-- formal-statement-end -->

### 証明の見取り図

単連結性で一次ホモロジーが消えるので、[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) に現れる [Ext](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-ext)（ここでは整数加群の圏での次数1）の項が消えます。整数係数と二元係数の評価を同じホモロジーの整数基底で比較します。

<!-- proof-start -->
### 証明

[一次ホモロジーと基本群の可換化](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one) により $H_1(M;\mathbb Z)=0$ です。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) を次数2、係数群 $G=\mathbb Z,A$ にそれぞれ適用します。$H_j(M;\mathbb Z)$ は整数係数の特異ホモロジー、$\operatorname{Hom}$ はアーベル群の準同型群、$\operatorname{Ext}$ は [Ext](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-ext) の次数1（整数加群の圏）を表します。

$$
0\to\operatorname{Ext}(H_1(M;\mathbb Z),G)
\to H^2(M;G)
\to\operatorname{Hom}(H_2(M;\mathbb Z),G)\to0.
$$

最初の $\operatorname{Ext}(0,G)$ は零なので中央から右への評価が同型です。整数値の準同型群はねじれを持たず、整数係数の[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) により $H_2(M;\mathbb Z)\cong H^2(M;\mathbb Z)$ もねじれを持ちません。[前々講の有限生成性の議論](../TOP4D1/index.md) によりコンパクト位相多様体の整数ホモロジーは有限生成なので $H_2(M;\mathbb Z)\cong\mathbb Z^r$ と書けます。よって整数評価の群は $\mathbb Z^r$、$A$ 評価の群は $A^r$ です。

[普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) の係数群に関する自然性から、$\rho$ は各整数基底への評価を2で還元する写像 $\mathbb Z^r\to A^r$ に対応します。任意の $A^r$ の座標を整数0または1として選べば原像があり、核は全ての座標が偶数の部分 $2\mathbb Z^r$ です。これで最初の同型が得られました。

最後に $H^2(M;A)$ の任意の非零元 $u$ を取ります。二元係数の[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) により $u\frown[M]_2$ は $H_2(M;A)$ の非零元です。[体係数での評価同型](../../ATOP/ATOP28/index.md#thm-atop28-field-duality) により、体 $A$ 上の鎖複体では評価 $H^2(M;A)\to\operatorname{Hom}_A(H_2(M;A),A)$ は同型です。実際、サイクル上で境界を零に送る線形汎関数を基底拡張で鎖全体へ延長でき、

逆にサイクル上で零のコサイクル $f:C_2(M;A)\to A$ は、境界写像 $\partial_2:C_2(M;A)\to C_1(M;A)$ の像上の汎関数 $g$ を経由します。その値を

$$
g(\partial_2 z)=f(z)
$$

と定めます。$\partial_2 z=\partial_2 z'$ なら $z-z'$ がサイクルとなるので、代表の選択に依存しません。

$g$ を $C_1(M;A)$ 全体へ線形に延長すれば $f=g\circ\partial_2$、すなわち余境界になります。非零元を1と評価する汎関数を基底拡張により選べますから、対応する類 $a$ について

$$
\langle u\smile a,[M]_2\rangle
=\langle a,u\frown[M]_2\rangle=1
$$

となります。最初の等号は [cap積とcup積の評価関係](../../ATOP/ATOP35/index.md#thm-atop35-cup-evaluation) です。従って評価は非退化です。
<!-- proof-end -->

以上を使えば、行列の対角成分の偶奇が接束の障害の判定になります。

<a id="thm-top4d3-spin-even"></a>

<!-- formal-statement-start -->
> **定理（単連結閉4次元多様体のスピン条件と偶形式）**
>
> $M$ を連結閉向き付き単連結滑らかな4次元多様体とし、$Q_M$ をその整数交叉形式とする。次の三条件は同値である。
>
> 1. $M$ はスピン構造を持つ。
> 2. $w_2(TM)=0$。
> 3. 全ての $x\in H^2(M;\mathbb Z)$ について $Q_M(x,x)$ は偶数である。
<!-- formal-statement-end -->

### 証明の見取り図

Wu公式で自己交叉の余りを $w_2$ との交叉に置き換えます。逆向きには整数係数からの還元の全射性が必要です。

<!-- proof-start -->
### 証明

1と2の同値性は [スピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction) です。

2を仮定します。整数の二次の類 $x$ を取り、$a=\rho x$ とします。係数還元は cup積と基本類の評価に可換です。実際、整数コチェインの [cup積の定義](../../ATOP/ATOP31/index.md#def-atop31-cup)は前面と後面の評価値の積であり、整数の積を2で還元することはそれぞれを還元してから積を取ることと一致します。整数基本サイクルへの評価は各単体への評価の整数線形結合なので、これも還元と可換です。[Wu公式の次数2の形](#thm-top4d3-wu-degree-two) から

$$
Q_M(x,x)\bmod 2
=\langle a\smile a,[M]_2\rangle
=\langle 0\smile a,[M]_2\rangle=0.
$$

よって3が従います。この向きには単連結性は不要です。

逆に3を仮定します。任意の $a\in H^2(M;A)$ に対し [係数還元の命題](#prop-top4d3-integral-reduction) で $a=\rho x$ となる整数の類 $x$ を取れます。再び [Wu公式の次数2の形](#thm-top4d3-wu-degree-two) から

$$
\langle w_2(TM)\smile a,[M]_2\rangle
=Q_M(x,x)\bmod 2=0.
$$

任意の $a$ について零なので、同じ命題の非退化性により $w_2(TM)=0$ です。従って2が従います。
<!-- proof-end -->

単連結でなければ逆向きの証明では還元の全射性を別途確かめる必要があります。整数形式が偶でも、整数から持ち上がらない二元係数の類に対する評価が残り得ます。

### 基底で計算する

この小節では単連結閉向き付き滑らかな4次元多様体を考えます。[係数還元の命題](#prop-top4d3-integral-reduction) により、$H^2(M;\mathbb Z)$ は有限階数の自由群です。その階数を $r$ とします。

整数基底 $e_1,\ldots,e_r$ を取ると、還元 $\bar e_i=\rho e_i$（$1\le i\le r$）は $H^2(M;A)$ の基底です。

$P$ はその整数基底での交叉行列、すなわち $P_{ij}=Q_M(e_i,e_j)$ とし、$\bar P$ は各成分の2での還元です。係数還元がcup積と評価を保存するので

$$
\bar P_{ij}=\langle\bar e_i\smile\bar e_j,[M]_2\rangle.
$$

求めたい $w_2$ の座標を $c=(c_1,\ldots,c_r)^\mathsf T\in A^r$ と書くと、$w_2=\sum_{j=1}^r c_j\bar e_j$ です。$a=\bar e_i$ を [Wu公式の次数2の形](#thm-top4d3-wu-degree-two) に代入し、双線形性と [cup積の次数付き可換性](../../ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)（双方の次数が2）を用いると

$$
\begin{aligned}
\bar P_{ii}
&=\langle w_2\smile\bar e_i,[M]_2\rangle\\
&=\sum_{j=1}^r c_j\langle\bar e_j\smile\bar e_i,[M]_2\rangle\\
&=\sum_{j=1}^r\bar P_{ij}c_j.
\end{aligned}
$$

右辺は $r$ 次正方行列 $\bar P$ と $r$ 次列 $c$ の積の第 $i$ 成分です。従って $\bar P c=d$（$d_i=\bar P_{ii}$）です。これは評価の列 $d$ と、基底に関する座標の列 $c$ を区別する方程式です。$r=0$ なら $H^2(M;A)=0$ なので $w_2=0$ と直ちに判定できます。

$r>0$ では [整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) から $\det P=\pm1$、よって $\det\bar P=1$ で逆行列が存在します。$c=0$ と $d=0$ は同値であり、[偶形式の対角判定](../TOP4D2/index.md#prop-top4d2-parity-test) に対応します。

## 4. 具体例：複素射影平面・球面の積・K3曲面

### 4.1 複素射影平面

複素射影平面 $\mathbb{CP}^2$ は閉単連結滑らかな4次元多様体です。[複素向き](../../../代数系/CYC/CYC10/index.md#def-cyc10-complex-orientation) を選びます。[複素射影空間のコホモロジー環](../../ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring) から二次の生成元 $h$ の自己交叉は1です。$P=(1)$ なので $c=1$、すなわち $w_2=\rho h\ne0$ です。[スピン条件と偶形式](#thm-top4d3-spin-even) によりスピン構造を持ちませんが、複素多様体として滑らかです。

### 4.2 二つの球面の積

$S^2\times S^2$ は閉向き付き単連結滑らかな4次元多様体です。[前々講の球面の積の例](../TOP4D1/index.md#def-top4d1-signature) と同じく、各球面の正の二次生成元の射影による引戻しを $a,b$ とします。この整数基底では $a\smile a=b\smile b=0$、$\langle a\smile b,[M]\rangle=1$ なので、交叉行列は [双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) の行列になります。

$$
P=H=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\bar P c=\begin{pmatrix}c_2\\c_1\end{pmatrix}
=\begin{pmatrix}0\\0\end{pmatrix}.
$$

従って $c=0$、すなわち $w_2=0$ です。[スピン条件と偶形式](#thm-top4d3-spin-even) によりスピン構造を持ちます。

### 4.3 K3曲面

[K3曲面](../../CYG/CYG1-05/index.md#def-cyg1-05-k3) は連結・コンパクトな単連結複素曲面で、どこでも零にならない正則2形式が存在するものです（複素次元2、実次元4）。[Fermat四次曲面](../../CYG/CYG1-05/index.md#prop-cyg1-05-k3) が具体例です。本講では K3 の構成・分類は行わず、[複素向き](../../../代数系/CYC/CYC10/index.md#def-cyc10-complex-orientation) での既知の交叉形式

$$
Q_{K3}=(-E_8)\oplus(-E_8)\oplus H\oplus H\oplus H
$$

を入力とします（[K3の2サイクル基底の構成](https://arxiv.org/abs/1708.05967)）。ここで $E_8$ は[前講で定めた正定値形式](../TOP4D2/index.md#def-top4d2-e8) です。[その偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) により $-E_8$ の自己交叉は全て偶数、負方向8個です。[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) $H$ は整数座標 $(a,b)$ の自己交叉 $2ab$ が偶数で、正負各1個です。直和の自己交叉は各成分の和なので偶です。[スピン条件と偶形式](#thm-top4d3-spin-even) より K3 はスピン構造を持ちます。

階数 $16+6=22$、正方向3、負方向19で、[符号数](../TOP4D1/index.md#def-top4d1-signature) は $3-19=-16$ です。[向きの反転と符号数の関係](../TOP4D1/index.md#prop-top4d1-signature-relations) により向きを逆にすれば符号数は16になりますが、自己交叉の符号を変えても偶奇は変わりません。

## 5. 位相多様体の別の障害

座標変換が連続な同相写像であるだけの位相多様体には、一般には微分によって接空間を貼り合わせることができません。代わりに対角写像 $x\mapsto(x,x)$ と第一射影 $M\times M\to M$ の対角近傍を用います。各座標近傍で点 $x,y$ を同じ局所座標の値で表せば $(x,y)\mapsto(x,y-x)$ という表示が可能で、第二座標の零が対角に対応します。このように零切断の近傍だけを局所的な $\mathbb R^4$ の束として扱うものを接マイクロ束といいます。

安定化とは自明な実方向を有限個加える操作です。安定な位相的接束にも特性類 $w_i$ があり、$w_2$ は滑らかな場合の $w_2(TM)$ と一致します。向き付き位相多様体の安定接束についても $w_2=0$ と位相的スピン構造の存在は同値です。ここで位相的スピン構造は向きを保つ位相的な枠の構造群の二重被覆への持ち上げであり、滑らかな直交枠束の構造を仮定するものではありません。位相的なスピン条件と Wu 定理の位相版（閉向き付き位相4多様体でも第2節の評価式が成立すること）は外部入力とします。[Friedl–Nagel–Orson–Powell, The foundations of four-manifold theory in the topological category (2025)](https://nyjm.albany.edu/m/2025/6.htm) の Proposition 7.14, 7.16（pp.56–57）を参照します。これを用いれば [係数還元](#prop-top4d3-integral-reduction) の証明は純粋に位相的なので、単連結閉向き付き位相4多様体についても $w_2=0$ と偶形式の同値性が従います。具体的には、全ての整数二次類 $x$ に対し、位相版の Wu 公式で

$$
\langle w_2\smile\rho x,[M]_2\rangle
=Q_M(x,x)\bmod 2
$$

となります。偶形式なら還元の全射性により左辺は全ての二元係数の二次類について零となり、非退化性で $w_2=0$ です。逆に $w_2=0$ なら右辺は全て零です。

しかし、スピン条件は微分構造の存在条件そのものではありません。区分的線形（PL）とは、局所的に単体へ分割した上で各単体上の写像がアフィン線形になることです。座標変換がPLであるような多様体構造を求める際、必要条件として、安定な位相的接束をPLの構造群へ縮小できるかという別の障害が現れます。構造群の縮小とは、より限定された種類の遷移関数によって同じ束を記述することです。安定接束の縮小と、多様体自体にPL座標を与えられるかは区別します。障害類とは、ここでは縮小が存在すれば必ず零となるコホモロジー類です。

<a id="def-top4d3-ks"></a>

<!-- formal-statement-start -->
> **定義（Kirby–Siebenmann不変量）**
>
> 閉連結位相4次元多様体 $M$ の安定な位相的接束をPLへ縮小する障害類を $\kappa(M)\in H^4(M;A)$ とする。$[M]_2\in H_4(M;A)$ を二元係数の基本類（整数の向き付けは不要）とする。その基本類での評価

$$
\operatorname{ks}(M)=\langle\kappa(M),[M]_2\rangle\in A
$$

> を Kirby–Siebenmann 不変量という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-top4d3-ks -->
**定義の確認**。$S^4=\{x\in\mathbb R^5:x\cdot x=1\}$ は閉連結滑らかな4次元多様体なので、定義の対象である位相多様体でもあります。点 $x$ での接空間は $x$ に垂直な4次元部分空間 $T_xS^4$ です。

実際、球面上の曲線 $\gamma(s)$ が $\gamma(0)=x$ を満たすとし、接ベクトルを $v=\gamma'(0)$ とします。恒等式 $\gamma(s)\cdot\gamma(s)=1$ を変数 $s$ で微分すると

$$
2\gamma(s)\cdot\gamma'(s)=0.
$$

$s=0$ を代入して $2x\cdot v=0$ を得ます。従って接空間と法方向 $\mathbb Rx$ は直和として $\mathbb R^5$ を与えます。

$v\in T_xS^4,t\in\mathbb R$ に対し、写像とその逆は

$$
\begin{aligned}
(v,t)&\longmapsto v+tx,\\
y&\longmapsto (y-(x\cdot y)x,x\cdot y)
\end{aligned}
$$

です。$x\cdot x=1$ により第一成分は $x$ と直交し、$x\cdot v=0$ により逆写像は元の $(v,t)$ を復元します。両式は $x$ に関して滑らかなので、点ごとの同型は束全体の同型になります。従って接束に自明な1次元束を加えると自明な5次元束です。安定な接束の遷移関数は恒等元に選べ、線形なのでPLへの縮小が存在します。従って障害類は零、基本類で評価して $\operatorname{ks}(S^4)=0$ です。
<!-- definition-example-end -->

この障害理論の構成と性質は Freedman–Quinn, *Topology of 4-Manifolds*, §10.2B、および [Friedl–Nagel–Orson–Powell の概説（2019年版）](https://arxiv.org/abs/1910.07372) §8 を参照します。特に滑らかな構造があれば安定接束はPLへ縮小できるため $\operatorname{ks}=0$ です。ただし4次元では $\operatorname{ks}=0$ から滑らかな構造の存在を一般に結論できません。

単連結性を仮定しない場合も、閉向き付き位相スピン4多様体については、整数交叉形式の正・負固有値の個数の差である [符号数](../TOP4D1/index.md#def-top4d1-signature) $\sigma(M)$ を用いる次の外部定理が使えます。

<a id="thm-top4d3-ks-signature"></a>

<!-- formal-statement-start -->
> **定理（位相スピン4多様体のKSと符号数）**
>
> $M$ を連結閉向き付き位相4次元多様体とし、安定接束の第二Stiefel–Whitney類が零とする。このとき符号数 $\sigma(M)$ は8の倍数であり、

$$
\operatorname{ks}(M)=\sigma(M)/8\bmod 2
$$

> が成り立つ。
<!-- formal-statement-end -->

これは [2025年公刊版の Theorem 9.2(4), p.69](https://nyjm.albany.edu/m/2025/6.htm) の位相スピンの場合であり、証明には4次元位相スピン・コボルディズム（多様体を境界とする一つ上の次元の多様体による関係）の理論を要します。ここでは引用して用い、Wu公式だけから導いたと考えないでください。

例えば K3 は滑らかなので $\operatorname{ks}=0$ であり、[KSと符号数](#thm-top4d3-ks-signature) の合同式でも $-16/8=-2\equiv0\pmod2$ と一致します。一方、もし単連結閉向き付き位相4多様体の形式が正定値 $E_8$ なら、[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) と本節で導いた位相版の同値性から位相スピンであり、$\sigma=8$ から $\operatorname{ks}=8/8\bmod2=1$ となります。この段階ではそのような多様体の存在は仮定しただけです。実現の問題は後で扱います。

| 対象 | $w_2=0$ | KSの値 |
|---|---|---|
| $\mathbb{CP}^2$ | いいえ | 0（滑らか） |
| $S^2\times S^2$ | はい | 0（滑らか） |
| K3 | はい | 0（滑らか） |
| $E_8$ を持つ単連結閉向き付き位相多様体（存在を仮定） | はい | 1（合同式） |

KSのもとになる障害類 $\kappa(M)$ は四次の類、$w_2$ は二次の類です。KS自体は $\kappa(M)$ の基本類での評価値です。[基本類による Poincaré 双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) により閉連結4多様体では $H^4(M;A)\cong H_0(M;A)\cong A$ なので、評価値の零性と $\kappa(M)$ の零性は同値です。KSの非零性は滑らかさを妨げ、$w_2$ の非零性はスピン構造を妨げます。この二つの判定を混同しないことが後の分類の準備になります。

## 6. 演習

<a id="ex-top4d3-a1"></a>
### TOP4D3-A1 二元係数での平方
- Level: A

閉向き付き4次元多様体の $A$ 係数の二次の類 $a,b$ に対して、$(a+b)\smile(a+b)=a\smile a+b\smile b$ を示せ。

<!-- solution-start -->
双線形性で四項に展開すると $a\smile a+a\smile b+b\smile a+b\smile b$ です。[cup積の次数付き可換性](../../ATOP/ATOP31/index.md#thm-atop31-graded-commutativity) では次数は双方2なので交換符号は $(-1)^{2\cdot2}=1$、中間二項は $2(a\smile b)=0$ となります。従って所望の式を得ます。
<!-- solution-end -->

<a id="ex-top4d3-a2"></a>
### TOP4D3-A2 交叉行列とスピン条件
- Level: A

連結閉向き付き単連結滑らかな4多様体の交叉行列が $\operatorname{diag}(1,-1)$ とする。還元した基底で $w_2$ の座標を求めよ。

<!-- solution-start -->
$-1\equiv1\pmod2$ なので $\bar P=I_2$、対角の列は $(1,1)^\mathsf T$ です。[Wu公式の次数2の形](#thm-top4d3-wu-degree-two) を二つの基底に適用すると $I_2c=(1,1)^\mathsf T$。従って $c=(1,1)^\mathsf T\ne0$ であり、[スピン条件と偶形式](#thm-top4d3-spin-even) によりスピン構造を持ちません。
<!-- solution-end -->

<a id="ex-top4d3-a3"></a>
### TOP4D3-A3 係数還元の核
- Level: A

単連結閉向き付き4多様体で $H_2(M;\mathbb Z)=\mathbb Z^3$ とする。整数係数の評価座標 $(3,-2,-5)$ の還元と、還元の核を求めよ。

<!-- solution-start -->
[係数還元の命題](#prop-top4d3-integral-reduction) の評価座標の対応では各成分を2で還元するため、$3\equiv1,-2\equiv0,-5\equiv1$ から $(1,0,1)$ です。全成分が偶数のときに限り零へ送られるので核は $2\mathbb Z^3$ です。
<!-- solution-end -->

<a id="ex-top4d3-a4"></a>
### TOP4D3-A4 向きとK3
- Level: A

複素向きの K3 の交叉形式が $(-E_8)^{\oplus2}\oplus H^{\oplus3}$ である。向きを逆転させた場合の正負の方向数、符号数、偶奇、KSを求めよ。

<!-- solution-start -->
[符号数とEuler標数の関係](../TOP4D1/index.md#prop-top4d1-signature-relations) の証明の通り、向きを反転すると基本類が $-[M]$ になるので交叉行列は $-P$ に変わります。[E8の性質](../TOP4D2/index.md#prop-top4d2-e8-properties) から正定値 $E_8$ が2個で正方向16個、$-H$ は固有値 $1,-1$ のままなので正負各3個を加え、正19、負3、符号数16です。全成分の自己交叉は符号を反転しても偶数です。単連結なので [スピン条件と偶形式](#thm-top4d3-spin-even) が使えます。[KSと符号数](#thm-top4d3-ks-signature) から $16/8=2\equiv0$。元から滑らかな構造があることとも整合します。
<!-- solution-end -->

<a id="ex-top4d3-b1"></a>
### TOP4D3-B1 基底を変えても同じ障害
- Level: B

単連結閉向き付き滑らかな4多様体の交叉行列が $P=\operatorname{diag}(1,-1)$ であるとする。整数格子の基底を行列 $T=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ で取り替えた後の行列 $P'=T^\mathsf T PT$ と、新基底での $w_2$ の座標を求め、旧基底の座標と照合せよ。

<!-- solution-start -->
$\det T=1$ なので整数格子の基底の取り替えです。[整数合同](../TOP4D2/index.md#prop-top4d2-congruence) の式から

$$
PT=\begin{pmatrix}1&1\\0&-1\end{pmatrix},\qquad
P'=\begin{pmatrix}1&1\\1&0\end{pmatrix}.
$$

[Wu公式の次数2の形](#thm-top4d3-wu-degree-two) より $\bar P'c'=(1,0)^\mathsf T$。従って $c'_1+c'_2=1,c'_1=0$ から $c'=(0,1)^\mathsf T$ です。新基底の第 $j$ 元は $\sum_i e_i T_{ij}$ なので、$w_2$ の旧基底での座標は $c=\bar T c'$ です。

$$
c=\begin{pmatrix}1&1\\0&1\end{pmatrix}
\begin{pmatrix}0\\1\end{pmatrix}
=\begin{pmatrix}1\\1\end{pmatrix}.
$$

[A2](#ex-top4d3-a2) の値と一致します。対角の列自体を $w_2$ の座標と取り違えず、行列の逆を用いることが必要です。
<!-- solution-end -->

<a id="ex-top4d3-b2"></a>
### TOP4D3-B2 還元の全射性が失われる場所
- Level: B

連結閉向き付き4多様体について $H_1(M;\mathbb Z)\cong\mathbb Z/2$ とする。$G=\mathbb Z,A$ のとき $\operatorname{Ext}(\mathbb Z/2,G)$ を計算せよ。さらに [Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality)を使って $H^3(M;\mathbb Z)$ を求め、係数還元 $H^2(M;\mathbb Z)\to H^2(M;A)$ が全射でないことを示せ。

<!-- solution-start -->
[巡回整数加群のExt](../../../基礎論系/CATB/CATB7-05/index.md#thm-catb7-05-cyclic-ext) の計算を $m=2$ で使います。自由分解

$$
0\to\mathbb Z\xrightarrow{2}\mathbb Z\to\mathbb Z/2\to0
$$

に $\operatorname{Hom}(-,G)$ を適用します。準同型 $\mathbb Z\to G$ は生成元1の像で決まるため、誘導される写像は $g\mapsto 2g$ に対応します。

従って $\operatorname{Ext}$ は $G\xrightarrow{2}G$ の余核であり、

$$
\operatorname{Ext}(\mathbb Z/2,G)=G/2G
$$

です。整数では $\mathbb Z/2$、$A$ では2倍が零なので $A$ です。従って第3節で使った評価の同型はそのままでは得られません。

さらに [Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) を整数係数・次数3に適用すると $H^3(M;\mathbb Z)\cong H_1(M;\mathbb Z)\cong\mathbb Z/2$ です。係数の短完全列 $0\to\mathbb Z\xrightarrow{2}\mathbb Z\to A\to0$ からコチェインの短完全列が得られます（整数鎖群は自由なので各基底で係数を持ち上げられる）。[対のコホモロジー長完全列](../../ATOP/ATOP28/index.md#thm-atop28-relative-exact) と同じ短完全列からの代数的構成により、ここでの長完全列の該当部分は

$$
H^2(M;\mathbb Z)\xrightarrow{\rho}H^2(M;A)
\xrightarrow{\beta} H^3(M;\mathbb Z)
\xrightarrow{2} H^3(M;\mathbb Z).
$$

ここで $\beta$ は接続準同型、$\delta$ は次数を1つ上げる [余境界写像](../../ATOP/ATOP28/index.md#def-atop28-coboundary) です。

二元係数の二次コサイクルを整数二次コチェイン $\tilde a$ へ持ち上げます。その余境界は二元係数で零なので、整数三次コチェイン $b$ を用いて

$$
\delta\tilde a=2b
$$

と書けます。二元係数コサイクルの類を $a$ とすると、その像は $\beta(a)=[b]$ です。

$\delta^2=0$ と整数鎖群の自由性から

$$
2\delta b=\delta^2\tilde a=0
\quad\Longrightarrow\quad
\delta b=0
$$

です。持ち上げを $2h$ だけ変えると、

$$
\delta(\tilde a+2h)=2(b+\delta h)
$$

となり、$b$ は余境界 $\delta h$ だけ変わります。

元のコサイクルを余境界だけ変えた場合も、その一つ下の次数のコチェインを整数へ持ち上げて余境界を加えれば $\delta^2=0$ により像の類は変わりません。

最後の写像は零なので完全性から $\operatorname{im}\beta=H^3(M;\mathbb Z)\ne0$。従って $\operatorname{im}\rho=\ker\beta$ は真部分群です。この場合、整数自己交叉だけでは全ての $A$ 係数の評価を調べたことにはなりません。
<!-- solution-end -->

<a id="ex-top4d3-b3"></a>
### TOP4D3-B3 位相的な候補の比較
- Level: B

連結閉向き付き単連結位相4多様体が存在すると仮定し、その形式が (i) $E_8\oplus H$、(ii) $E_8\oplus E_8\oplus H$ の場合の位相スピン条件とKSを判定せよ。KSだけで滑らかさについて何が言えるか。

<!-- solution-start -->
[E8の偶単模性](../TOP4D2/index.md#prop-top4d2-e8-properties) と [双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) より各直和は偶です。[単連結4次元多様体の係数還元](#prop-top4d3-integral-reduction) を使えば、任意の二元係数の二次の類を整数の類の還元として書けます。第5節で述べた位相版の [Wu公式の次数2の形](#thm-top4d3-wu-degree-two) を適用すると、$w_2$ と任意の二次の類との評価が零になります。[係数還元の命題](#prop-top4d3-integral-reduction) の非退化性から双方 $w_2=0$。

(i) 正9、負1、符号数8なので [KSと符号数](#thm-top4d3-ks-signature) から $8/8=1$。KSが非零なので滑らかな構造は存在しません。

(ii) 正17、負1、符号数16、KSは $16/8=2\equiv0$。KSという障害が消えただけで滑らかな構造の存在はこの計算からは結論できません。
<!-- solution-end -->

<a id="ex-top4d3-c1"></a>
### TOP4D3-C1 偶奇・スピン・KSを分離する
- Level: C

連結閉向き付き単連結位相4次元多様体の整数交叉形式が $E_8^{\oplus m}\oplus(-E_8)^{\oplus n}\oplus H^{\oplus k}$（$m,n,k$ は非負整数）であると仮定する。階数、単模性、偶奇、符号数、位相的スピン条件、KSを求めよ。滑らかな構造が存在するための必要条件を $m,n$ で表せ。

<!-- solution-start -->
[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) により正定値の各 $E_8$ の行列式1、負定値側も $(-1)^8=1$ 倍なので1です。[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) $H$ の行列式は $-1$。直和行列の行列式は積なので $(-1)^k$、単模です。全てのブロック数が0の場合も、零格子からその双対への写像は同型（空行列の行列式は1）なので単模です。

階数を $r$、正・負固有値の個数（重複度込み）を $b^+,b^-$ と書きます。ブロックごとの個数を加えると

$$
\begin{aligned}
r&=8m+8n+2k,\\
b^+&=8m+k,\\
b^-&=8n+k.
\end{aligned}
$$

よって符号数は $(8m+k)-(8n+k)=8(m-n)$。全てのブロックが偶なので任意の整数座標の自己交叉は偶数の和です。[単連結4次元多様体の係数還元](#prop-top4d3-integral-reduction) で任意の二元係数の二次の類を整数から還元できます。第5節で述べた位相版の [Wu公式の次数2の形](#thm-top4d3-wu-degree-two) を適用すれば全ての評価が零になり、[係数還元の命題](#prop-top4d3-integral-reduction) の非退化性で $w_2=0$。従って位相スピンです。

[KSと符号数](#thm-top4d3-ks-signature) を適用すると

$$
\operatorname{ks}(M)=\frac{8(m-n)}8\bmod2
=(m-n)\bmod2.
$$

滑らかならKSは零なので $m-n$ が偶数であることが必要です。例えば $m=1,n=0,k=1$ なら階数10、符号数8、KSは1なので滑らかさを排除できます。$m=n=1,k=0$ では階数16、符号数0、KSは0ですが、この条件だけでは滑らかさを保証しません。この議論は多様体の存在を仮定して行ったものであり、任意の整数の組に対する実現定理ではありません。
<!-- solution-end -->

## 7. 次の問い

交叉形式の偶奇はスピン条件へつながり、位相スピンの場合には符号数からKSが計算できます。次はこれらの形式を、4次元のハンドルを貼り合わせた具体的な図から求める方法を学びます。
