# HCP4 Hard Lefschetzで複素次元3以下の全余次元を証明

## 1. 因子から曲線へ

前講の[余次元1の有理Hodge予想](../HCP3/index.md#thm-hcp3-rational-divisors)では、任意の有理 $(1,1)$ 類を因子の有理サイクル類として実現した。複素三次元の多様体では因子は曲面であり、曲線は余次元2である。曲線に対応する四次類を、二次類から作ることはできるだろうか。

以下、$X$ は空でない滑らかな連結複素射影多様体、$n=\dim_{\mathbb C}X$、$M=X^{\mathrm{an}}$ とする。

$H^k(X;K)$ は $M$ の係数体 $K$ の特異コホモロジーである。係数体 $K$ はここでは $\mathbb Q$ または $\mathbb C$ である。

$n\ge1$ の場合は射影埋込みから得られるKähler構造（[射影的複素多様体の整数型Kähler類](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)）の下で、複素係数群はde Rham比較を通して[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)を持つ。

$H^{a,b}(M)$ はその $a+b$ 次の $(a,b)$ 型部分空間であり、添字の範囲は

$$
0\le a,b\le n
$$

である。$n=0$ では連結な $M$ は一点であり、複素零次群は $(0,0)$ 型、他の次数は零である。

[有理コホモロジーの複素化](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-rational-complexification)により有理係数群をその中に埋め込む。[有理Hodge類](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-hodge-class)の空間を

$$
\operatorname{Hdg}^p(X)=H^{2p}(X;\mathbb Q)\cap H^{p,p}(M)
$$

と書く（$0\le p\le n$ は整数）。

また [Chow環](../../CYC/CYC9/index.md#thm-cyc9-chow-ring)の余次元 $p$ の部分を有理化して $CH^p(X)_{\mathbb Q}=CH_{n-p}(X)\otimes_{\mathbb Z}\mathbb Q$ とし、[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)を有理係数へ拡張したものを $\operatorname{cl}_{\mathbb Q}$ とする。積の記号はChow環では交叉積、コホモロジーでは [cup積](../../../幾何系/ATOP/ATOP31/index.md#def-atop31-cup)を表す。

[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)により $\operatorname{cl}_{\mathbb Q}$ の像は $\operatorname{Hdg}^p(X)$ に含まれる。[Hodge予想の同値定式化](../HCP1/index.md#prop-hcp1-equivalence)に従い、余次元 $p$ の有理Hodge予想が成立するとはこの写像が全射であることをいう。

$n\ge1$ のとき射影埋込み $i:X\hookrightarrow\mathbb P^N_{\mathbb C}$ を選び、超平面束の制限の第一Chern類の有理像を $h=c_1(i^*\mathcal O(1))_{\mathbb Q}$ とする。

$D\in CH^1(X)$ を、この束の因子の類とする。[因子のサイクル類と第一Chern類](../HCP3/index.md#prop-hcp3-divisor-chern)より $\operatorname{cl}_{\mathbb Q}(D)=h$ である。

[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)より $h$ は有理 $(1,1)$ 類である。以下、超平面類によるcup積を

$$
L(a)=h\smile a
$$

と書く。非負整数 $m$ に対して $L^m$ はこの写像の反復合成、$h^m$ は超平面類の反復cup積とする。零回の場合は $L^0$ が恒等写像、$h^0=1$ が単位元である。

従って

$$
L^m:H^k\longrightarrow H^{k+2m},
\qquad L^ma=h^m\smile a
$$

となる（[cup積の結合律と単位元](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-assoc-unit)）。係数を省いた $H^k$ は文脈で指定した係数体の群を表す。

例えば $X=\mathbb P^3$ では、二つの異なる座標超平面は横断して直線になる。[射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)では

$$
H^2=\mathbb Qh,\qquad H^4=\mathbb Qh^2
$$

だから、$L$ は基底 $h$ を基底 $h^2$ に写す。ここでは交叉という幾何的操作が二次から四次への同型を与えた。一般の三次元多様体でも同じ仕組みが成立することを証明する。

## 2. 有理係数で逆写像を取る

[Hard Lefschetz定理](../../../幾何系/HOD/HOD1-11/index.md#thm-hod1-11-hard-lefschetz)はKähler基本形式の類を使って複素係数上の同型を与える。しかし有理Hodge類を代数的サイクルへ戻すには、逆像も有理係数でなければならない。そこで積の類を射影埋込みから選ぶ。

<a id="prop-hcp4-rational-lefschetz"></a>

<!-- formal-statement-start -->
> **命題（超平面類による有理Lefschetz同型）**
> $X$ を複素次元 $n\ge1$ の滑らかな連結複素射影多様体とする。射影埋込みの超平面束の第一Chern類の有理像を $h$、そのcup積作用を $L$ とする。各整数 $0\le k\le n$ について

$$
L^{n-k}:H^k(X;\mathbb Q)
\xrightarrow{\ \cong\ } H^{2n-k}(X;\mathbb Q)
$$

> は有理線形同型である。さらに各整数 $0\le 2p\le n$ について

$$
L^{n-2p}:\operatorname{Hdg}^p(X)
\xrightarrow{\ \cong\ }\operatorname{Hdg}^{n-p}(X)
$$

> は有理線形同型である。
<!-- formal-statement-end -->

### 証明の見取り図

まず [射影的複素多様体の整数型Kähler類](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)で $h$ とKähler基本形式の類との規格化を確かめる。次に有理基底で行列を表し、複素化後の [Hard Lefschetz同型](../../../幾何系/HOD/HOD1-11/index.md#thm-hod1-11-hard-lefschetz)から有理係数上の同型を得る。最後に [型別Hard Lefschetz同型](../../../幾何系/HOD/HOD1-11/index.md#prop-hod1-11-type-refinement)を使い、有理逆像の型を確定する。

<!-- proof-start -->
### 証明

[射影的複素多様体の整数型Kähler類](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)により、$\omega=i^*\omega_{\mathrm{FS}}$ はKähler基本形式である。

ここで $a_{\mathbb C}$ は有理類 $a$ の複素係数像、$[\eta]_d$ は閉微分形式 $\eta$ のde Rham類を表す。比較同型の下で

$$
h_{\mathbb C}=[\omega/(2\pi)]_d.
$$

$m=n-k\ge0$ と置く。[Hard Lefschetz定理](../../../幾何系/HOD/HOD1-11/index.md#thm-hod1-11-hard-lefschetz)の写像を $T_\omega(a)=[\omega]_d\smile a$ と書くと

$$
(L^m)_{\mathbb C}=(2\pi)^{-m}T_\omega^m.
$$

$T_\omega^m$ は同型であり、係数 $(2\pi)^{-m}$ は非零なので、右辺も同型である。

$h$ が有理類なので $L^m$ 自身は有理線形である。両側の有限次元有理ベクトル空間の複素化は同次元であるから、もとの有理次元も等しい。両側が零空間の場合は唯一の写像が同型である。

それ以外では両側の共通次元を $r>0$ とし、定義域の有理基底を $e_1,\ldots,e_r$、到着空間の有理基底を $f_1,\ldots,f_r$ とする。

$$
L^me_j=\sum_{i=1}^r A_{ij}f_i
$$

で行列 $A$ を定めれば、$a=\sum_{j=1}^r x_je_j$ に対し

$$
L^ma=\sum_i\left(\sum_j A_{ij}x_j\right)f_i.
$$

到着空間の元を $b=\sum_i y_if_i$ と書く。従って逆像の存在と一意性は座標列の方程式 $Ax=y$ の可解性と一意性に一致する。複素化してもこれらは基底のままであり、行列は同じ $A$ である。

複素係数上で同型なので $\det A\ne0$ である。$\operatorname{adj}(A)$ を余因子行列の転置（随伴行列）とすれば

$$
A^{-1}=\frac{\operatorname{adj}(A)}{\det A}
$$

の成分はすべて有理数であり、$L^m$ は有理係数上でも同型となる。

次に $k=2p$、$m=n-2p$ とする。[型別Hard Lefschetz同型](../../../幾何系/HOD/HOD1-11/index.md#prop-hod1-11-type-refinement)を $(p,p)$ に適用する。非零定数による規格化は型を変えないので

$$
(L^m)_{\mathbb C}:H^{p,p}(M)
\xrightarrow{\ \cong\ }H^{n-p,n-p}(M).
$$

したがって $L^m$ は有理Hodge類を有理Hodge類に写し、単射である。逆に $\beta\in\operatorname{Hdg}^{n-p}(X)$ を取る。全次数の有理同型より一意な $\alpha\in H^{2p}(X;\mathbb Q)$ が存在し $L^m\alpha=\beta$ となる。

一方、型別複素同型より $\gamma\in H^{p,p}(M)$ で $(L^m)_{\mathbb C}\gamma=\beta_{\mathbb C}$ となるものが存在する。

全次数での複素単射性から $\alpha_{\mathbb C}=\gamma$ である。従って $\alpha$ は有理かつ $(p,p)$ 型であり、所望の全射性が従う。
<!-- proof-end -->

この議論では複素係数での逆写像を任意に選んだのではない。有理行列の逆を取ったうえで、その複素像の型を確認した。任意に選んだKähler類ではこの有理性は保証されない。

例えば射影直線上で規格化された $h$ の代わりに $\sqrt{2}h$ を使うと、正の定数倍なのでKähler性は保たれるが、$1$ の像は $\sqrt{2}h$ となる。

[射影空間のコホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)より $h$ は有理二次群の基底なので、この像は有理類ではない。

## 3. Hodge類を戻せたら、サイクルも前へ送る

有理同型が得られても、それだけでは逆像が代数的とは限らない。低い余次元のHodge予想が成立するという入力が必要になる。そこで低余次元のサイクルに超平面の交叉積を取って、高い余次元のサイクルを作る。

<a id="prop-hcp4-transfer"></a>

<!-- formal-statement-start -->
> **命題（余次元のLefschetz移送）**
> $X$ を複素次元 $n\ge1$ の滑らかな連結複素射影多様体とし、整数 $p$ は $0\le2p\le n$ を満たすとする。この $X$ について余次元 $p$ の有理Hodge予想が成立すれば、余次元 $n-p$ の有理Hodge予想も成立する。
<!-- formal-statement-end -->

### 証明の見取り図

$\beta$ を高余次元の有理Hodge類とする。[超平面類による有理Lefschetz同型](#prop-hcp4-rational-lefschetz)の逆で低余次元の類 $\alpha$ を求める。低余次元の予想で $\alpha$ を実現するサイクルを選び、[Chow環の積](../../CYC/CYC9/index.md#thm-cyc9-chow-ring)で超平面と必要回数だけ掛ける。

<!-- proof-start -->
### 証明

$m=n-2p$ と置き、$\beta\in\operatorname{Hdg}^{n-p}(X)$ を任意に取る。[超平面類による有理Lefschetz同型](#prop-hcp4-rational-lefschetz)で

$$
\alpha=(L^m)^{-1}\beta\in\operatorname{Hdg}^p(X)
$$

を得る。仮定より $z\in CH^p(X)_{\mathbb Q}$ で $\operatorname{cl}_{\mathbb Q}(z)=\alpha$ となるものを取れる。

[Chow環](../../CYC/CYC9/index.md#thm-cyc9-chow-ring)の積で $D^m z$ を作る。$m=0$ のとき $D^0=[X]$ とする。

余次元は $m+p=n-p$ である。[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)を有理係数へ拡張し繰り返し適用すると

$$
\begin{aligned}
\operatorname{cl}_{\mathbb Q}(D^m z)
&=\operatorname{cl}_{\mathbb Q}(D)^m
  \smile\operatorname{cl}_{\mathbb Q}(z)\\
&=h^m\smile\alpha\\
&=L^m\alpha=\beta.
\end{aligned}
$$

ゆえにすべての目標類が代数的サイクル類である。[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)により逆向きの包含も成立する。
<!-- proof-end -->

$D^m z$ はChow環での積であり、集合の共通部分を意味しない。成分が重なっていても交叉積が定義されていることが重要である。

## 4. 次元3以下で全余次元を閉じる

端の余次元0には全体 $X$ があり、最大余次元には点がある。中間に残る余次元の個数を数えると、三次元までなら余次元1とそのLefschetz移送だけで足りる。

<a id="thm-hcp4-low-dimension"></a>

<!-- formal-statement-start -->
> **定理（複素次元3以下の有理Hodge予想）**
> $X$ を滑らかな連結複素射影多様体とし、$0\le n=\dim_{\mathbb C}X\le3$ とする。任意の整数 $0\le p\le n$ に対して

$$
\operatorname{cl}_{\mathbb Q}:CH^p(X)_{\mathbb Q}
\longrightarrow\operatorname{Hdg}^p(X)
$$

> は全射である。
<!-- formal-statement-end -->

### 証明の見取り図

余次元0を全体の類で実現し、余次元 $n$ を点で実現する。余次元1は前講で解決済みである。唯一残る $(n,p)=(3,2)$ を、余次元1からの一回のLefschetz移送で証明する。

<!-- proof-start -->
### 証明

連結性から $H^0(X;\mathbb Q)=\mathbb Q\cdot1$ であり、その型は $(0,0)$ である。

[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)の単位元の主張より $\operatorname{cl}_{\mathbb Q}([X])=1$。従って任意の $q\cdot1$ は $q[X]$ で実現される。

$n=0$ ではこれで全余次元が終了する。

$n\ge1$ とする。$M$ は閉連結実 $2n$ 次元多様体であり、[複素向き](../../CYC/CYC10/index.md#def-cyc10-complex-orientation)を持つ。[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)をまず整数係数で適用する。

コンパクト滑らかな多様体は有限三角形分割を持ち、その有限自由鎖・余鎖複体を $\mathbb Q$ へ係数拡大できる。$\mathbb Q$ は $\mathbb Z$ の局所化なのでテンソル積は完全であり、ホモロジー・コホモロジーと可換である。cap積も係数拡大と両立するため、有理係数でも

$$
H^{2n}(X;\mathbb Q)\cong H_0(M;\mathbb Q)
=\mathbb Q[P]_{\mathrm{top}}
$$

となる。ここで $P$ は任意の複素点であり、$[P]_{\mathrm{top}}$ は零次ホモロジーの生成元である。

[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)はこの双対写像の逆で点の類を作るため、$\operatorname{cl}_{\mathbb Q}([P])$ が最上次数を生成する。

[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)によれば、最上次数では二つの型の添字がともに複素次元以下で、その和が実次元に等しい。よって $(n,n)$ 型のみである。従って余次元 $n$ も全射である。

余次元1は[余次元1の有理Hodge予想](../HCP3/index.md#thm-hcp3-rational-divisors)で成立する。

残りは $n=3,p=2$ だけである。$\beta\in\operatorname{Hdg}^2(X)$ に対して[余次元のLefschetz移送](#prop-hcp4-transfer)を出発余次元1に適用する。指数 $3-2\cdot1=1$ だから

$$
L:H^2(X;\mathbb Q)\xrightarrow{\ \cong\ }H^4(X;\mathbb Q).
$$

その逆像 $\alpha=L^{-1}\beta$ は有理 $(1,1)$ 類である。

[余次元1の有理Hodge予想](../HCP3/index.md#thm-hcp3-rational-divisors)で $z\in CH^1(X)_{\mathbb Q}$ を取り、$\operatorname{cl}_{\mathbb Q}(z)=\alpha$ とする。[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)で

$$
\operatorname{cl}_{\mathbb Q}(Dz)=h\smile\alpha=\beta.
$$

全余次元を列挙すると次の表のとおりであり、未処理の場合はない。

| 複素次元 | 余次元0 | 余次元1 | 余次元2 | 余次元3 |
| --- | --- | --- | --- | --- |
| 0 | 全体 | — | — | — |
| 1 | 全体 | 点 | — | — |
| 2 | 全体 | 因子 | 点 | — |
| 3 | 全体 | 因子 | Lefschetz移送 | 点 |

連結でない滑らかな複素射影多様体も、各連結成分が次元3以下なら、有限個の成分ごとに上の証明を適用できる。
<!-- proof-end -->

具体的に $\mathbb P^3$ の $\beta=-7h^2/3$ を考える。[射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)より $\alpha=-7h/3$ が一意な逆像である。

$z=-7D/3$ と選べば $Dz=-7D^2/3$ となる。

二つの異なる超平面は線形形式の比を主因子として同じChow類 $D$ を持つ。[Cartier因子と交叉積](../../CYC/CYC9/index.md#prop-cyc9-divisor-product)で、その二つの横断する座標超平面の交叉は直線となる。局所方程式は独立な座標であり、制限した方程式の零点の重複度は1だから $D^2$ は直線のChow類である。負の有理係数を認めることが、この例でも必要になる。

## 5. 次元4の中央に何が残るか

複素次元4で $k=2$ を選ぶと、Hard Lefschetzの指数は $4-2=2$ である。従って同型は $L^2:H^2\to H^6$ であり、$H^4$ への全射性を主張していない。$k=4$ なら指数は零なので $L^0:H^4\to H^4$ は恒等写像である。

[原始コホモロジー](../../../幾何系/HOD/HOD1-12/index.md#def-hod1-12-primitive-cohomology)は $k\le n$ のとき $L_H^{n-k+1}$ の核である。ここでは $n=k=4$ なので指数は1であり、有理係数版を

$$
P^4_{\mathbb Q}=\ker(L:H^4(X;\mathbb Q)\to H^6(X;\mathbb Q))
$$

と置く。規格化で非零定数を掛けても核は同じである。この場合には中央次数の分解を直接導ける。

<a id="prop-hcp4-middle-obstruction"></a>

<!-- formal-statement-start -->
> **命題（四次元の中央Hodge類の分解）**
> $X$ を滑らかな連結複素射影四次元多様体とし、$L$ を射影埋込みから得た超平面類のcup積作用とする。$M=X^{\mathrm{an}}$ とし、$P^4_{\mathbb Q}=\ker(L:H^4(X;\mathbb Q)\to H^6(X;\mathbb Q))$ とすると

$$
\operatorname{Hdg}^2(X)
=L\operatorname{Hdg}^1(X)
\oplus(P^4_{\mathbb Q}\cap H^{2,2}(M)).
$$

> 第一の直和成分の全ての元は代数的サイクル類である。従って余次元2の有理Hodge予想は、第二の原始成分のすべてが代数的サイクル類であることと同値である。
<!-- formal-statement-end -->

### 証明の見取り図

四次類 $\beta$ に $L$ を掛けて六次類を作り、$L^2$ の逆で二次類 $\alpha$ を得る。$\beta-L\alpha$ は $L$ の核に入る。

<!-- proof-start -->
### 証明

$\beta\in\operatorname{Hdg}^2(X)$ とする。$h$ は $(1,1)$ 型の有理類だから $L\beta\in\operatorname{Hdg}^3(X)$ である。[超平面類による有理Lefschetz同型](#prop-hcp4-rational-lefschetz)を $n=4,p=1$ に適用し

$$
\alpha=(L^2)^{-1}L\beta\in\operatorname{Hdg}^1(X)
$$

を得る。$\gamma=\beta-L\alpha$ とすれば $\gamma$ は有理 $(2,2)$ 類であり

$$
L\gamma=L\beta-L^2\alpha=0.
$$

従って $\beta=L\alpha+\gamma$ は右辺の和に属する。逆に右辺の二成分はどちらも有理 $(2,2)$ 類である。さらに $L\alpha$ が核に入るなら $L^2\alpha=0$ となる。同型の単射性から $\alpha=0$ である。ゆえに和は直和となる。

[余次元1の有理Hodge予想](../HCP3/index.md#thm-hcp3-rational-divisors)により $\alpha=\operatorname{cl}_{\mathbb Q}(z)$ と書け、[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)で $L\alpha=\operatorname{cl}_{\mathbb Q}(Dz)$。原始成分もすべて代数的なら両者の和は代数的である。逆に全Hodge類が代数的なら原始成分も当然代数的である。
<!-- proof-end -->

原始成分が存在すること自体は反例ではない。例えば $X=\mathbb P^2\times\mathbb P^2$ で二因子の超平面類を $u,v$ とする。

[射影空間のコホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)と[有限型コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)の有理係数版により $u^3=v^3=0$、四次群の基底は $u^2,uv,v^2$ となる。

Segre埋込みは二因子の斉次座標 $[x_i]$、$[y_j]$ から $[x_i y_j]$ を作る写像である。座標が非零の開集合の間で超平面束の局所枠を替えると、対応する比は

$$
\frac{x_{i'}y_{j'}}{x_i y_j}=\frac{x_{i'}}{x_i}\frac{y_{j'}}{y_j}
$$

となる。従って超平面束は両因子の超平面束の引き戻しのテンソル積である。[解析的指数完全列と第一Chern類](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)の群準同型性により $h=u+v$ となる。

$u,v$ はいずれも次数2なので [cup積の次数付き可換性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)の符号は $(-1)^{2\cdot2}=1$ である。以下の多項式計算ではこの可換性を使う。積を展開すると

$$
(u+v)(u^2-uv+v^2)=u^3+v^3=0.
$$

$\gamma=u^2-uv+v^2$ は基底係数から非零である。

二因子の超平面因子の引き戻しの類を $U,V$ とすれば

$$
u=\operatorname{cl}_{\mathbb Q}(U),\qquad v=\operatorname{cl}_{\mathbb Q}(V)
$$

である。[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)から

$$
\gamma=\operatorname{cl}_{\mathbb Q}(U^2-UV+V^2).
$$

[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)より有理 $(2,2)$ 型であり、上の $L\gamma=0$ と合わせて原始Hodge類の条件を満たす。従って原始類は実際に存在し、しかもこの例では代数的である。四次元一般についてこの命題が残したのは原始類の代数性という問いであって、原始類の非存在や非代数性という主張ではない。

## 6. 演習

### Level A

<a id="ex-hcp4-a1"></a>

#### HCP4-A1 次数と冪

- Level: A

滑らかな連結複素射影三次元多様体で、超平面類の積作用を $L$ とする。$k=0,1,2,3$ に対し、Hard Lefschetz同型の指数と到着次数を求めよ。

<!-- solution-start -->
### 詳細解答

[超平面類による有理Lefschetz同型](#prop-hcp4-rational-lefschetz)の指数は $3-k$、到着次数は $6-k$ である。代入すると次の表になる。

| $k$ | 写像 | 到着次数 |
| --- | --- | --- |
| 0 | $L^3$ | 6 |
| 1 | $L^2$ | 5 |
| 2 | $L$ | 4 |
| 3 | $L^0$ | 3 |

中央の $k=3$ では恒等写像であり、$H^3\to H^5$ の同型を述べているわけではない。
<!-- solution-end -->

<a id="ex-hcp4-a2"></a>

#### HCP4-A2 規格化

- Level: A

射影三次元多様体の埋込みから得たKähler形式を $\omega$、有理超平面類を $h$ とする。$h_{\mathbb C}=[\omega/(2\pi)]_d$ のとき、$L^3(1)$ と $L(\alpha)$（$\alpha\in H^2(X;\mathbb Q)$）の複素係数像を求めよ。

<!-- solution-start -->
### 詳細解答

第2節の [超平面類による有理Lefschetz同型](#prop-hcp4-rational-lefschetz)の規格化を使う。cup積は両線形なので係数を各因子から取り出せる。従って

$$
(L^3(1))_{\mathbb C}
=h_{\mathbb C}^3=(2\pi)^{-3}[\omega]_d^3,
$$

$$
(L\alpha)_{\mathbb C}
=(2\pi)^{-1}[\omega]_d\smile\alpha_{\mathbb C}.
$$

指数が異なるので規格化係数も異なる。非零係数であるため、いずれも対応する複素同型の可逆性は失われない。
<!-- solution-end -->

<a id="ex-hcp4-a3"></a>

#### HCP4-A3 端次数

- Level: A

滑らかな連結複素射影曲面 $X$ と点 $P$ を取る。$H^0(X;\mathbb Q)$ の $-2$ 倍の単位類と、最上次の点の双対類の $5/4$ 倍を実現する有理サイクルを挙げよ。

<!-- solution-start -->
### 詳細解答

[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)で $\operatorname{cl}_{\mathbb Q}([X])=1$。従って $-2[X]$ が前者を実現する。

[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)で点 $P$ の類を $\eta$ とすれば、線形性から

$$
\operatorname{cl}_{\mathbb Q}\bigl((5/4)[P]\bigr)=(5/4)\eta.
$$

前者の余次元は0、後者は2であり、コホモロジー次数はそれぞれ0と4である。
<!-- solution-end -->

<a id="ex-hcp4-a4"></a>

#### HCP4-A4 射影空間で逆像を計算する

- Level: A

$X=\mathbb P^3$、$h$ を超平面類とする。$\beta=11h^2/5$ の $L$ による逆像と、$\beta$ を実現する有理曲線サイクルを求めよ。

<!-- solution-start -->
### 詳細解答

[射影空間のコホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)から $H^2=\mathbb Qh$、$H^4=\mathbb Qh^2$ である。

$\alpha=ah$ と置くと $L\alpha=ah^2$。係数比較で $a=11/5$ を得る。

超平面のChow類を $D$ とすれば、[Cartier因子と交叉積](../../CYC/CYC9/index.md#prop-cyc9-divisor-product)により横断する二つの超平面の交叉である直線 $\ell$ の類が $D^2$ である。[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)から

$$
\operatorname{cl}_{\mathbb Q}((11/5)[\ell])=(11/5)h^2.
$$
<!-- solution-end -->

### Level B

<a id="ex-hcp4-b1"></a>

#### HCP4-B1 有理逆行列

- Level: B

三次元での $L:H^2(X;\mathbb Q)\to H^4(X;\mathbb Q)$ を模した有理線形写像を考える。有理基底 $e_1,e_2$ と $f_1,f_2$ に関して、$Le_1=2f_1+f_2$、$Le_2=f_1+2f_2$ とする。$f_1$ の逆像を求め、整数係数の逆像があるかも判定せよ。ただし $e_i$ は整数格子の基底と仮定する。

<!-- solution-start -->
### 詳細解答

入力を $ae_1+be_2$ と置くと、線形性により像は $(2a+b)f_1+(a+2b)f_2$ となる。従って入力と出力の座標列を結ぶ行列は

$$
A=\begin{pmatrix}2&1\\1&2\end{pmatrix},
\qquad \det A=4-1=3.
$$

逆行列は

$$
A^{-1}=\frac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$

$f_1$ の座標列 $(1,0)^t$（上付き $t$ は転置）を掛けると $\alpha=(2e_1-e_2)/3$ を得る。実際、

$$
L\alpha=\frac{2(2f_1+f_2)-(f_1+2f_2)}3=f_1
$$

である。逆像は一意で、その座標は整数でないため仮定した格子には逆像がない。これは複素同型を有理同型へ戻せても、一般に整数同型とはならないことを示す線形代数の模型である。
<!-- solution-end -->

<a id="ex-hcp4-b2"></a>

#### HCP4-B2 型を逆向きに読む

- Level: B

滑らかな連結複素射影三次元多様体で $\alpha\in H^2(X;\mathbb Q)$ が $L\alpha\in H^{2,2}(M)$ を満たすとする。型別同型を用いて $\alpha$ が有理Hodge類であることを示せ。

<!-- solution-start -->
### 詳細解答

[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)で

$$
\alpha_{\mathbb C}=\alpha^{2,0}+\alpha^{1,1}+\alpha^{0,2}
$$

と分ける。[型別Hard Lefschetz同型](../../../幾何系/HOD/HOD1-11/index.md#prop-hod1-11-type-refinement)を $n=3,k=2$ に適用すると、規格化された超平面類は $(1,1)$ 型なので像の型は順に $(3,1),(2,2),(1,3)$ である。

目標の型が $(2,2)$ だけであることと直和性から

$$
L\alpha^{2,0}=L\alpha^{0,2}=0.
$$

ここで [Hard Lefschetz定理](../../../幾何系/HOD/HOD1-11/index.md#thm-hod1-11-hard-lefschetz)を $n=3,k=2$ に適用し、規格化を掛けても単射性が保たれることを使う。

両非対角成分が零になり、$\alpha_{\mathbb C}=\alpha^{1,1}$ である。もとから $\alpha$ は有理なので $\alpha\in\operatorname{Hdg}^1(X)$ となる。
<!-- solution-end -->

<a id="ex-hcp4-b3"></a>

#### HCP4-B3 積空間の中央次数

- Level: B

$X=\mathbb P^2\times\mathbb P^2$ とし、二因子の超平面類を $u,v$、$h=u+v$ とする。四次群の基底を $u^2,uv,v^2$、六次群の基底を $u^2v,uv^2$ とする。$L:H^4\to H^6$ の行列、核の基底を求め、$L:H^2\to H^4$ が全射でないことも示せ。

<!-- solution-start -->
### 詳細解答

第5節と同じ積空間である。[射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)を各因子に適用すると、三乗は零になる。[有限型コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)の有理係数版は、各因子の基底の外積が積空間の基底になることを保証する。従って関係式 $u^3=v^3=0$ を使うと

$$
Lu^2=u^2v,\quad L(uv)=u^2v+uv^2,\quad Lv^2=uv^2.
$$

従って指定基底での行列は

$$
\begin{pmatrix}1&1&0\\0&1&1\end{pmatrix}.
$$

核の元 $au^2+buv+cv^2$ は $a+b=0$、$b+c=0$ を満たすので $(a,b,c)=(t,-t,t)$ となる。基底は $u^2-uv+v^2$ である。

一方 $Lu=u^2+uv$、$Lv=uv+v^2$ なので $H^2\to H^4$ の行列は

$$
\begin{pmatrix}1&0\\1&1\\0&1\end{pmatrix}.
$$

第一列と第二列は一次独立（第一・第三成分を見れば係数が両方零に限る）なので階数は2である。到着空間は3次元だから全射でない。実際、像の係数は $(a,a+b,b)$ であり、核の基底の係数 $(1,-1,1)$ はこの形ではない。
<!-- solution-end -->

<a id="ex-hcp4-b4"></a>

#### HCP4-B4 高い余次元への移送

- Level: B

滑らかな連結複素射影五次元多様体で余次元2の有理Hodge予想が成立すると仮定する。余次元3についてサイクルを構成する手順を示せ。余次元1から余次元3へ同じ同型を使えるかも判定せよ。

<!-- solution-start -->
### 詳細解答

$n=5,p=2$ なら $n-2p=1$ である。[超平面類による有理Lefschetz同型](#prop-hcp4-rational-lefschetz)により $L:\operatorname{Hdg}^2\to\operatorname{Hdg}^3$ は同型である。

任意の $\beta\in\operatorname{Hdg}^3$ に対し $\alpha=L^{-1}\beta$ を取り、仮定で $\operatorname{cl}_{\mathbb Q}(z)=\alpha$ となる余次元2のサイクルを選ぶ。

[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)で

$$
\operatorname{cl}_{\mathbb Q}(Dz)=h\smile\alpha=\beta.
$$

$Dz$ の余次元は3である。一方、$p=1$ では指数は $5-2=3$、到着余次元は4である。

$L^2$ で余次元3へ写すことはできても、その全射性は [超平面類による有理Lefschetz同型](#prop-hcp4-rational-lefschetz)の結論ではない。
<!-- solution-end -->

### Level C

<a id="ex-hcp4-c1"></a>

#### HCP4-C1 四次元で代数的部分と原始部分を分離する

- Level: C

$X=\mathbb P^2\times\mathbb P^2$ とし、超平面類 $u,v$ に対して $u^3=v^3=0$、$h=u+v$ とする。二次群の基底を $u,v$、四次群の基底を $u^2,uv,v^2$、六次群の基底を $u^2v,uv^2$ とする。$\beta=2u^2+uv-3v^2$ を考える。

1. $L\beta$ と $L^2:H^2\to H^6$ の行列を計算せよ。
2. $\alpha=(L^2)^{-1}L\beta$、$\gamma=\beta-L\alpha$ を求め、原始条件を確認せよ。
3. $\gamma$ を代数的サイクルで実現し、この計算が一般の四次元の予想を解かない理由を述べよ。

<!-- solution-start -->
### 詳細解答

1. 第5節と同じく [射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)を各因子に適用すると、三乗は零になる。[有限型コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)の有理係数版は、指定された積空間の基底を与える。$L$ は $u+v$ との積なので

$$
L\beta=(u+v)(2u^2+uv-3v^2)
=2u^3+3u^2v-2uv^2-3v^3
=3u^2v-2uv^2.
$$

また $h^2=u^2+2uv+v^2$ から

$$
L^2u=2u^2v+uv^2,\qquad L^2v=u^2v+2uv^2.
$$

基底 $u,v$ の像を指定された六次群の基底で座標化し、列に並べると

$$
A=\begin{pmatrix}2&1\\1&2\end{pmatrix},
\qquad \det A=4-1=3\ne0.
$$

2. $\alpha=au+bv$ と置く。係数比較で $2a+b=3$、$a+2b=-2$ を得る。第一式を2倍して第二式を引くと $3a=8$、従って $a=8/3$、$b=3-16/3=-7/3$ となる。

$$
L\alpha=\frac83u^2+\frac13uv-\frac73v^2,
$$

$$
\gamma=-\frac23u^2+\frac23uv-\frac23v^2.
$$

直接 $L\gamma=-(2/3)(u^3+v^3)=0$ となる。[四次元の中央Hodge類の分解](#prop-hcp4-middle-obstruction)の二成分が得られた。

3. 二因子の超平面因子の引き戻しをそれぞれ $U,V\in CH^1(X)$ とする。

$U^2$ は第一因子の点と第二因子全体の積、$UV$ は二つの直線の積、$V^2$ は第一因子全体と第二因子の点の積で表せる。

[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)で

$$
\operatorname{cl}_{\mathbb Q}\left(-\frac23(U^2-UV+V^2)\right)=\gamma.
$$

この例では四次群が超平面因子の積で生成されるため原始成分も代数的になる。一般の四次元多様体で原始 $(2,2)$ 有理類が因子の積で生成されるという仮定はない。従ってここでの成功を一般へ外挿できない。
<!-- solution-end -->

## 7. 次講への接続

三次元以下では、余次元1の定理、超平面類の有理性、Hard Lefschetzの次数と型、Chow環の積をつなげることで全余次元を扱えた。次講では射影空間・曲面・曲線の積に対して、具体的な代数的サイクルがどのHodge類を与えるかを計算する。