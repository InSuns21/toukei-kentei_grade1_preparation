# CYC11 代数的／ホモロジー的／数値的同値と対応の合成

[CYC9のChow環](../CYC9/index.md#thm-cyc9-chow-ring)と[CYC10のサイクル類写像](../CYC10/index.md#def-cyc10-cycle-class)は同じ交叉を二つの言語で表します。今回は、サイクルの違いをどの程度まで忘れてよいかを整理し、積空間のサイクルを通じて異なる多様体を結びます。

直接前提：[CYC9](../CYC9/index.md)、[CYC10](../CYC10/index.md)。

以下、$X,Y,Z,W$ は滑らかな連結複素射影多様体、次元はそれぞれ $n,m,l,s$ とします。係数は整数です。

$CH^p(X)=0$ とするのは $p<0$ または $p>n$ の場合です。$CH^p(X)=CH_{n-p}(X)$ と書き、閉部分の基本サイクルの Chow 類を $[V]$ と表します（[有理同値と Chow 群](../CYC1/index.md#def-cyc1-rational-equivalence)）。$X^{an}$ は解析化した位相空間、$H^j(X^{an};\mathbb Z)$ はその [特異コホモロジー](../../../幾何系/ATOP/ATOP28/index.md#def-atop28-cohomology) です。

## 1. 何を同じとみなすか

二つの点が有理関数の零点と極にならなくても、一つの曲線に沿って連続的に動かせることがあります。曲線をパラメータに持つ族の端点を比較することで、有理関数より柔軟な関係を作れます。一方、位相に移した類の一致や、全ての補余次元のサイクルとの交叉数の一致だけを要求することもできます。

有理同値は [CYC1の定義](../CYC1/index.md#def-cyc1-rational-equivalence) のものです。次の三種類の関係は Chow 群上で定めます。元のサイクルについては Chow 類を取ってから判定します。

### 1.1 曲線をパラメータにする

滑らかな連結射影曲線 $B$ と点 $t\in B(\mathbb C)$ に対し、$i_t:X\to X\times B$ を $x\mapsto(x,t)$ とします。滑らかな曲線の点のイデアルは局所パラメータ1本で生成されます。積への引き戻しでも非零因子なので、像は Cartier 因子であり、[正則埋込み](../CYC7/index.md#def-cyc7-regular-immersion) の長さは1です。

[refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin) による制限 $i_t^!$ は次元を1下げますが、周囲の次元も1下がるため余次元は保存します。

例えば $X$ の点 $P$ を固定して $P\times B$ を制限すると $[P]$ に戻ります。

<a id="def-cyc11-algebraic-equivalence"></a>

<!-- formal-statement-start -->
> **定義（代数的同値）**
>
> 滑らかな連結複素射影多様体 $X$ と $0\le p\le\dim X$ に対し、$A^p(X)$ を次の元で生成される $CH^p(X)$ の部分群とする。$B$ は任意の滑らかな連結複素射影曲線、$t,u$ はその複素点、$\Gamma\in CH^p(X\times B)$ とする。

$$
i_t^!\Gamma-i_u^!\Gamma.
$$

> $a,b\in CH^p(X)$ が代数的同値であるとは $a-b\in A^p(X)$ が成立することをいう。
<!-- formal-statement-end -->

これは Fulton, *Intersection Theory*, 2nd ed., §10.3 の代数的同値を滑らかな射影多様体上で曲線の族により表したものです。平坦な純次元の閉部分を用いる場合は、各ファイバーの基本サイクルを取るという操作になります。部分群で定めているので、反射性は $0\in A^p$、対称性は負元、推移性は加法閉性から従います。

<!-- definition-example-start: def-cyc11-algebraic-equivalence -->
**定義の確認**。$X=B=C$ を滑らかな連結射影曲線とし、$\Gamma=[\Delta_C]$ を対角の類とします。$C\times C$ の対角は余次元1です。

第二因子を $t$ に固定すると $(t,t)$ だけが残ります。

$t$ の近傍で $t$ において零となる局所パラメータを選び、第一・第二因子でのその引き戻しを $x,y$ とします。対角への制限では $x=y$、ファイバーへの制限では $y=0$ です。従って対角の局所環 $\mathcal O_{C,t}$ でファイバーの方程式は局所パラメータ $y$ となり、

$$
\mathcal O_{C,t}/(y)\simeq\mathbb C
$$

です。$y$ は非零因子であり、商の長さは1です。[refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin) の法錐はこの正則な引き戻しでは階数1の法束になり、束の引き戻しの逆写像はこの長さ1の基本サイクルを返します。

$i_t^!\Gamma=[t]$、$i_u^!\Gamma=[u]$ なので任意の二点の差は $A^1(C)$ に属します。
<!-- definition-example-end -->

### 1.2 位相で判定する

前講の [サイクル類写像](../CYC10/index.md#def-cyc10-cycle-class) $\operatorname{cl}_X$ は複素余次元 $p$ の Chow 類を実次数 $2p$ のコホモロジー類に送る群準同型です。その差が零かを検査します。

<a id="def-cyc11-homological-equivalence"></a>

<!-- formal-statement-start -->
> **定義（ホモロジー的同値）**
>
> 滑らかな連結複素射影多様体 $X$ 上の $a,b\in CH^p(X)$ が整数係数のホモロジー的同値であるとは、

$$
\operatorname{cl}_X(a-b)=0
\quad\text{in }H^{2p}(X^{an};\mathbb Z)
$$

> が成立することをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc11-homological-equivalence -->
**定義の確認**。滑らかな連結射影曲線 $C$ では、[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality) によって $H^2(C^{an};\mathbb Z)$ は $H_0(C^{an};\mathbb Z)$ と同型です。連結な多様体は弧状連結なので後者は $\mathbb Z$ で、全ての点の基本類が同じ生成元です。

ゆえに $[P]-[Q]$ のサイクル類は零ですが、$[P]+[Q]$ のサイクル類は生成元の2倍で零ではありません。
<!-- definition-example-end -->

### 1.3 交叉数だけで判定する

余次元 $p$ の類と余次元 $n-p$ の類の積は零次元類になります。その [次数](../CYC3/index.md#def-cyc3-degree) は点の係数の総和です。相手を全て動かしても違いが検出できない場合を考えます。

<a id="def-cyc11-numerical-equivalence"></a>

<!-- formal-statement-start -->
> **定義（数値的同値）**
>
> 滑らかな連結複素射影 $n$ 次元多様体 $X$ の $a,b\in CH^p(X)$ が数値的同値であるとは、任意の $\gamma\in CH^{n-p}(X)$ に対して

$$
\deg((a-b)\cdot\gamma)=0
$$

> が成立することをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc11-numerical-equivalence -->
**定義の確認**。$X=C$ が滑らかな連結射影曲線で $p=1$ なら、余次元0のサイクルは $C$ の整数倍のみです。次元2の閉部分が存在しないので有理同値による関係もなく、$CH^0(C)=\mathbb Z[C]$ です。

[Chow環の単位元](../CYC9/index.md#thm-cyc9-chow-ring) により $a\cdot k[C]=ka$ です。従って $a=[P]-[Q]$ なら全ての $k$ で次数は $k(1-1)=0$ です。

$a=[P]+[Q]$ なら $k=1$ で次数2となり、数値的に零ではありません。
<!-- definition-example-end -->

## 2. 同値関係の含意

<a id="thm-cyc11-equivalence-chain"></a>

<!-- formal-statement-start -->
> **定理（サイクルの同値関係の含意）**
>
> 滑らかな連結複素射影多様体上の同じ余次元の整数係数サイクルについて、次の含意が成立する。

$$
\text{有理同値}\ \Longrightarrow\ \text{代数的同値}
$$

$$
\Longrightarrow\ \text{ホモロジー的同値}
\ \Longrightarrow\ \text{数値的同値}.
$$
<!-- formal-statement-end -->

見取り図：最初の関係は Chow 群に移した時点で消えます。曲線による制限は位相ではパラメータの点に依存しません。最後に積をコホモロジーへ移せば交叉数の差が消えます。

<!-- proof-start -->
### 証明

元のサイクルを $a_0,b_0$、その Chow 類を $a,b$ とします。有理同値なら $a-b=0$ です。零元は $A^p(X)$ に属するため最初の含意が成立します。定義を Chow 群上で与えたため、この段階は商写像の性質です。商を取る前のサイクルでも理由を確認します。

次元 $n-p+1$ の整閉部分 $V$ 上の非定数有理関数 $f$ に対し、[有理同値のファイバー表示](../CYC10/index.md#thm-cyc10-rational-descent) で使ったグラフ閉包 $T\subset V\times\mathbb P^1\subset X\times\mathbb P^1$ は余次元 $p$ です。

$T$ は射影直線を支配するので、零と無限遠のファイバーは $T$ 上の Cartier 因子です。各ファイバーを制限する Gysin 写像は、局所パラメータの商の長さを係数に持つ基本サイクルを $X$ へ押し出します。従って $X$ 上の Chow 類の等式を得ます。

$$
[\operatorname{div}_V(f)]=i_0^![T]-i_\infty^![T].
$$

定数の因子は零であり、主因子の和についても生成部分群の加法性で従います。

次に $a-b=i_t^!\Gamma-i_u^!\Gamma$ の場合を示せば加法性から十分です。$X\times B$ と $X$ は滑らかで射影的、$i_t,i_u$ は正則閉埋込みです。[代数的Gysin写像と位相的Gysin写像の比較](../CYC10/index.md#thm-cyc10-gysin-comparison) と同節の双対性による計算を適用すると

$$
\operatorname{cl}_X(i_t^!\Gamma)
=i_t^*\operatorname{cl}_{X\times B}(\Gamma).
$$

右の $i_t^*$ は位相的な引き戻しです。$B^{an}$ は連結な曲面で弧状連結だから、二点を結ぶ連続な道が存在します。

$$
\lambda:[0,1]\to B^{an},\qquad \lambda(0)=t,\quad\lambda(1)=u.
$$

$F(x,v)=(x,\lambda(v))$ は $i_t$ と $i_u$ のホモトピーです。[特異コホモロジーのホモトピー不変性](../../../幾何系/ATOP/ATOP28/index.md#thm-atop28-homotopy) により両引き戻しは等しく、差のサイクル類は零です。

最後に $\operatorname{cl}_X(a-b)=0$ とします。任意の $\gamma\in CH^{n-p}(X)$ に対し [サイクル類写像の積との両立](../CYC10/index.md#thm-cyc10-ring-map) から

$$
\operatorname{cl}_X((a-b)\cdot\gamma)
=\operatorname{cl}_X(a-b)\smile\operatorname{cl}_X(\gamma)=0.
$$

余次元は $p+n-p=n$ なので、CYC10 §5 の [次数の評価式](../CYC10/index.md#prop-cyc10-plane-degree) の直前で得た $\deg z=\langle\operatorname{cl}_X(z),[X]_{\mathrm{top}}\rangle$ を使えます。評価は零であるため数値的同値です。
<!-- proof-end -->

含意は逆向きには証明していません。特に有理係数のホモロジー的同値と数値的同値の一致は標準予想の一つであり、整数係数ではねじれも考慮が必要です。ここでは逆向きの一般論を用いません。

曲線上では次数0の任意の零サイクル $\sum_i n_i[P_i]$ は、点 $Q$ を固定すると $\sum_i n_i([P_i]-[Q])$ と書けます。これは $\sum_i n_i=0$ だからです。対角の族の例により各差は代数的に零です。従って曲線の零サイクルについては代数的・ホモロジー的・数値的同値はいずれも次数の一致を意味します。有理同値について同じ結論を出すわけではありません。

## 3. 積空間のサイクルで多様体を結ぶ

関数 $f:X\to Y$ のグラフは $X\times Y$ の閉部分です。グラフ以外のサイクルも使えば、各入力点に複数の出力点を対応させたり、整数係数で足し引きしたりできます。今回はグラフの余次元を一律に採用するのではなく、コホモロジー次数を変えない規約で対応を定めます。従って、次元の異なる多様体では一般のグラフがこの規約に入るとは限りません。

<a id="def-cyc11-correspondence"></a>

<!-- formal-statement-start -->
> **定義（次数零の代数的対応）**
>
> 滑らかな連結複素射影多様体 $X,Y$ に対し、$X$ から $Y$ への次数零の対応の群を

$$
\operatorname{Corr}(X,Y)=CH^{\dim X}(X\times Y)
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc11-correspondence -->
**定義の確認**。$X=Y=\mathbb P^1$ では積は次元2なので対応は余次元1の類です。点 $P,Q$ に対して $P\times Y$ と $X\times Q$ はいずれも次元1であり、その整数線形結合も対応です。

点 $(P,Q)$ の類は次元0、余次元2の成分に属するので、次数零の対応として使う類ではありません。
<!-- definition-example-end -->

以下で $\alpha:X\to Y$ と書くときは射そのものではなく $\alpha\in\operatorname{Corr}(X,Y)$ の型を表します。

二つの対応 $\alpha:X\to Y$、$\beta:Y\to Z$ をつなぐには、同じ中間点 $y$ を使います。三重積 $X\times Y\times Z$ に両方を [平坦pullback](../CYC3/index.md#def-cyc3-pull) で引き戻して [交叉積](../CYC9/index.md#def-cyc9-intersection-product) を取ります。

最後に中間座標を忘れる [固有pushforward](../CYC3/index.md#def-cyc3-push) を行います。上付きの $*$ は引き戻し、下付きの $*$ は押し出しを表します。

<a id="def-cyc11-composition"></a>

<!-- formal-statement-start -->
> **定義（対応の合成）**
>
> 滑らかな連結複素射影多様体 $X,Y,Z$ と $\alpha\in\operatorname{Corr}(X,Y)$、$\beta\in\operatorname{Corr}(Y,Z)$ を取る。$p_{ij}$ は三重積の第 $i,j$ 因子への射影とし、

$$
\beta\circ\alpha
=(p_{13})_*(p_{12}^*\alpha\cdot p_{23}^*\beta)
$$

> と定める。値は $\operatorname{Corr}(X,Z)$ に属する。
<!-- formal-statement-end -->

射影の [平坦pullback](../CYC3/index.md#def-cyc3-pull) は余次元を保存します。[交叉積](../CYC9/index.md#def-cyc9-intersection-product) は余次元を加えて $n+m$ とします。三重積の次元は $n+m+l$ なので積の次元は $l$ です。

$p_{13}$ は固有であり、[固有pushforward](../CYC3/index.md#def-cyc3-push) は次元 $l$ の類を次元 $l$ の類へ送ります（像の次元が下がる成分は零）。

$X\times Z$ の次元は $n+l$ だから余次元 $n$ です。三つの演算は Chow 類上で定義されており、代表元に依存しません。

<!-- definition-example-start: def-cyc11-composition -->
**定義の確認**。全因子を $\mathbb P^1$ とし、$\alpha=[P\times Y]$、$\beta=[Q\times Z]$ とします。

引き戻した台は $P\times Y\times Z$ と $X\times Q\times Z$ です。第一・第二因子の点で零になる局所パラメータをそれぞれ $x,y$ とすると、二つの台のイデアルは $(x),(y)$ です。

積空間の局所環を $R$ とすると、$R/(x)$ でも $y$ は非零因子であり、$R/(x,y)$ は第三因子の局所環です。

従って [正則な引き戻しにおける交叉の基本サイクル](../CYC9/index.md#prop-cyc9-regular-restriction) により交叉は $P\times Q\times Z$ の係数1の類になります。

$p_{13}$ はこの曲線を $P\times Z$ に同型で写すため、体拡大次数は1です。従って $\beta\circ\alpha=[P\times Z]$ は余次元1の対応です。
<!-- definition-example-end -->

## 4. 括弧と恒等操作

合成を繰り返す場合に必要な演算を先に確認します。以下の射影の公式は Fulton, *Intersection Theory*, 2nd ed., Proposition 1.7（固有押し出しと平坦引き戻しの交換公式）、Chapter 8 §8.1（滑らかな多様体の交叉積と射影公式）に基づきます。$M,N$ は滑らかな連結複素射影多様体、$q:M\times N\to M$ は射影とし、$u,v$ はそれぞれ $M\times N,M$ の Chow 類とします。$N$ は滑らかで射影的なので $q$ は固有かつ平坦です。

$$
q_*(u\cdot q^*v)=q_*u\cdot v.
$$

この式は [CYC9のGysinと固有射の整合性](../CYC9/index.md#thm-cyc9-gysin-compatibility) からも導けます。$u\times v$ を $(M\times N)\times M$ に置き、$M$ の二座標を一致させる正則閉埋込みを引き戻します。

引き戻した空間は $M\times N$ で、その Gysin は $u\cdot q^*v$ です（外積と Gysin の整合性および対角の合成則による）。

先に $q\times\mathrm{id}_M$ で押し出すと $q_*u\times v$ となり、対角の Gysin は $q_*u\cdot v$ です。固有射との整合性が両者を等しくします。

また積の射影同士で作る Cartesian 正方形では、固有 pushforward と平坦 pullback を交換できます。整部分 $V$ に対して、追加因子 $N$ を取ると $V\times N$ の像は $q(V)\times N$ となります。次元落ちの差は変わらず、等次元の場合は一般点の有限写像度が体拡大後も保たれるので係数も等しいです。加法性により一般の類に拡張できます。

射影の pullback が積を保つことも、対角による交叉の構成を追加因子の対角と分け、単位元 $[N]\cdot[N]=[N]$ を使うと従います。

<a id="thm-cyc11-associativity"></a>

<!-- formal-statement-start -->
> **定理（対応の合成の結合律）**
>
> 滑らかな連結複素射影多様体 $X,Y,Z,W$ の次数零の対応 $\alpha:X\to Y$、$\beta:Y\to Z$、$\gamma:Z\to W$ に対し

$$
\gamma\circ(\beta\circ\alpha)
=(\gamma\circ\beta)\circ\alpha
$$

> が $CH^{\dim X}(X\times W)$ で成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

四重積 $T=X\times Y\times Z\times W$ 上の射影を $q_I$ と書きます。添字集合 $I$ の順序で座標を残します。

三重積 $X\times Z\times W$ 上の射影を $r_{13},r_{14},r_{34}$ と書き（元の四重積の番号を使用）、$X\times Y\times Z$ 上の射影を $p_{ij}$ とします。

$$
r_{13}^*(\beta\circ\alpha)
=(q_{134})_*(q_{12}^*\alpha\cdot q_{23}^*\beta).
$$

これは $X\times Z$ を底として $X\times Y\times Z$ と $X\times Z\times W$ をファイバー積にした正方形で、$p_{13}$ の押し出しと $r_{13}$ の平坦引き戻しを交換した式です。

合成の定義に代入し、$q_{134}^*r_{34}^*\gamma=q_{34}^*\gamma$ と射影公式を使うと

$$
\gamma\circ(\beta\circ\alpha)
=(r_{14})_*\bigl((q_{134})_*
(q_{12}^*\alpha\cdot q_{23}^*\beta)\cdot r_{34}^*\gamma\bigr)
$$

$$
=(q_{14})_*(q_{12}^*\alpha\cdot q_{23}^*\beta\cdot q_{34}^*\gamma).
$$

最後は [固有pushforwardの合成](../CYC3/index.md#prop-cyc3-push-compose) を $r_{14}q_{134}=q_{14}$ に適用しました。

反対の括弧では $X\times Y\times W$ 上の射影を $h_{12},h_{24},h_{14}$ と書きます（添字は四重積の番号のままです）。今度は $Y\times W$ を底とする正方形から

$$
h_{24}^*(\gamma\circ\beta)
=(q_{124})_*(q_{23}^*\beta\cdot q_{34}^*\gamma).
$$

[対応の合成](#def-cyc11-composition) に代入して、射影公式を $q_{124}$ に適用します。

$$
(\gamma\circ\beta)\circ\alpha
=(h_{14})_*\bigl(h_{12}^*\alpha\cdot(q_{124})_*(q_{23}^*\beta\cdot q_{34}^*\gamma)\bigr)
$$

$$
=(h_{14})_*(q_{124})_*
(q_{12}^*\alpha\cdot q_{23}^*\beta\cdot q_{34}^*\gamma)
$$

ここで $q_{124}^*h_{12}^*\alpha=q_{12}^*\alpha$ です。$h_{14}q_{124}=q_{14}$ と [固有pushforwardの合成](../CYC3/index.md#prop-cyc3-push-compose) から

$$
(\gamma\circ\beta)\circ\alpha
=(q_{14})_*(q_{12}^*\alpha\cdot q_{23}^*\beta\cdot q_{34}^*\gamma).
$$

共通の積の余次元は $n+m+l$、四重積の次元は $n+m+l+s$ なので押し出す類の次元は $s$ です。出力の余次元は $n+s-s=n$ です。[Chow環の結合性](../CYC9/index.md#thm-cyc9-chow-ring) により共通式の括弧は不要です。
<!-- proof-end -->

<a id="thm-cyc11-diagonal-identity"></a>

<!-- formal-statement-start -->
> **定理（対角対応の恒等性）**
>
> 滑らかな連結複素射影多様体 $X,Y$ の次数零の対応 $\alpha:X\to Y$ に対して、対角の類は

$$
[\Delta_Y]\circ\alpha=\alpha=\alpha\circ[\Delta_X]
$$

> を満たす。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

右から対角を合成する場合を $X\times X\times Y$ で考えます。$j:X\times Y\to X\times X\times Y$ を $j(x,y)=(x,x,y)$ とします。$p_{12}^*[\Delta_X]=j_*[X\times Y]$ です。

[対角の正則性](../CYC9/index.md#prop-cyc9-regular-diagonal) から $j$ は余次元 $n$ の正則閉埋込みです。

$\alpha$ の整部分の代表 $V\subset X\times Y$ を取ります。

$p_{23}^{-1}V=X\times V$ への $j$ の引き戻しは $V\to X\times V$ のグラフです。

射影 $X\times V\to V$ は相対次元 $n$ の滑らかな射です。滑らかな射の切断は正則埋込みになります。具体的には $X$ の滑らかな局所座標を $x_1,\ldots,x_n$、$V$ の第一座標への射を $g$ とすると、グラフの近傍では方程式は

$$
x_i-x_i(g(v))=0\qquad(1\le i\le n)
$$

です。滑らかな射のエタール局所座標では、これらは相対座標の平行移動により座標変数そのものとなり、順に非零因子です。$V$ が特異でもこの議論は成立します。

従ってグラフは長さ $n$ の正則埋込みです。引き戻した対角の方程式の像はグラフのイデアル $J$ の $J/J^2$ の基底です。[正則埋込みの正規錐と法束](../CYC7/index.md#thm-cyc7-normal-bundle) により法束も一致します。従って [正則な引き戻しにおける交叉の基本サイクル](../CYC9/index.md#prop-cyc9-regular-restriction) を適用すると

$$
p_{12}^*[\Delta_X]\cdot p_{23}^*[V]=j_*[V].
$$

$p_{13}j=\mathrm{id}_{X\times Y}$ なので $p_{13*}j_*[V]=[V]$ です。加法性で $\alpha\circ[\Delta_X]=\alpha$ を得ます。

左から対角を合成するときは $X\times Y\times Y$ の $k(x,y)=(x,y,y)$ を使います。

$p_{23}^*[\Delta_Y]=k_*[X\times Y]$ であり、$p_{12}^{-1}V=V\times Y$ への引き戻しは $V$ の第二座標のグラフです。

$V$ の第二座標への射を $g_Y$ とすると、$Y$ の局所座標 $y_1,\ldots,y_m$ について方程式は $y_i-y_i(g_Y(v))=0$ です。先ほどと同じ相対座標の平行移動により長さ $m$ の正則列となり、法束の条件も満たされます。[正則な引き戻しにおける交叉の基本サイクル](../CYC9/index.md#prop-cyc9-regular-restriction) から交叉は $k_*[V]$ です。$p_{13}k=\mathrm{id}$ より

$$
(p_{13})_*k_*[V]=[V].
$$

加法性で $[\Delta_Y]\circ\alpha=\alpha$ です。
<!-- proof-end -->

## 5. 射影直線での計算

$X=Y=Z=\mathbb P^1$ とし、点の類を $h$ とします。[射影直線の零次元Chow群](../CYC1/index.md#thm-cyc1-line-chow) では点の類は全て同じです。$h_i$ を三重積の第 $i$ 因子からの引き戻しとします。

二重積では第一・第二因子からの点の引き戻しを $u,v$ と書きます。積空間を変えるときは $u,v$ はその空間の第一・第二因子を指します。

$h_i^2=0$ は $CH^2(\mathbb P^1)=0$ と第4節で確認した射影の積の両立から従います。中間の点を固定した二つの場合は

$$
(p_{13})_*(h_1h_2)=h_1,\qquad (p_{13})_*(h_2h_3)=h_3
$$

となります。それぞれ中間の点を固定した台が像に同型で写るためです。$h_1h_3$ の台は中間の射影直線全体を含み、像は点なので押し出しは零です。

<a id="prop-cyc11-line-composition"></a>

<!-- formal-statement-start -->
> **命題（射影直線の対応の合成計算）**
>
> $X=Y=Z=\mathbb P^1$ とする。二重積の第一、第二因子からの点の引き戻しをそれぞれ $u,v$ とし、整数 $a,b,c,d$ について $\alpha=au+bv$、$\beta=cu+dv$ と置く。このとき

$$
\beta\circ\alpha=ac\,u+bd\,v.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[対応の合成](#def-cyc11-composition) の積を三重積で展開します。

$$
(ah_1+bh_2)(ch_2+dh_3)
=ac h_1h_2+ad h_1h_3+bc h_2^2+bd h_2h_3.
$$

$h_2^2=0$、$p_{13*}(h_1h_3)=0$ であることに注意します。残りの二項を押し出して $ac\,u+bd\,v$ となります。
<!-- proof-end -->

対角は実際に $u+v$ です。二組の斉次座標 $(x_0:x_1),(y_0:y_1)$ に対して対角は $x_0y_1-x_1y_0=0$ で与えられます。この式を $x_0y_0$ で割ると、斉次座標の代表を別々に定数倍しても商は変わらないため、積空間の有理関数になります。その因子は対角から二つの座標ファイバーを引いたものです。

開集合 $x_0y_0\ne0$ で商は $y_1/y_0-x_1/x_0$ となり、対角の一般点で零の位数1です。$x_0=0$ または $y_0=0$ の各ファイバーの一般点では分子は零でなく、分母の位数は1です。従って主因子は $[\Delta]-u-v$ であり、[有理同値](../CYC1/index.md#def-cyc1-rational-equivalence) から対角は $u+v$ です。上の合成式でも係数 $(1,1)$ は恒等元になります。

## 6. 演習

<a id="ex-cyc11-a1"></a>

### CYC11-A1 余次元の確認

- Level: A

$\dim X=2,\dim Y=3,\dim Z=1$ とする。次数零の対応 $\alpha:X\to Y$、$\beta:Y\to Z$ の引き戻しの余次元、交叉の次元、押し出し後の余次元を求めよ。

<!-- solution-start -->
### 詳細解答

[次数零の代数的対応](#def-cyc11-correspondence) から余次元は順に2と3です。平坦射影は余次元を保存するので三重積の次元6において積の余次元は $2+3=5$、次元は $6-5=1$ です。押し出しは次元1の類を次元1の類へ送るため、$X\times Z$ の次元3から引いて余次元2です。
<!-- solution-end -->

<a id="ex-cyc11-a2"></a>

### CYC11-A2 曲線の次数

- Level: A

滑らかな連結複素射影曲線上の異なる点 $P,Q,R$ について $z=2[P]-[Q]-[R]$ が三種類の同値で零か判定せよ（有理同値を除く）。

<!-- solution-start -->
### 詳細解答

次数は $2-1-1=0$ です。$z=([P]-[Q])+([P]-[R])$ と分解でき、各差は [代数的同値の定義](#def-cyc11-algebraic-equivalence) の対角の族で得られます。部分群は和に閉じるので代数的に零です。[同値関係の含意](#thm-cyc11-equivalence-chain) よりホモロジー的・数値的にも零です。
<!-- solution-end -->

<a id="ex-cyc11-a3"></a>

### CYC11-A3 数値的同値の検査

- Level: A

$X=\mathbb P^2$ の直線類を $H$ とする。$2H$ と $3H$ は数値的同値か。

<!-- solution-start -->
### 詳細解答

補余次元1の類 $\gamma=H$ を選びます。[射影平面の曲線のサイクル類](../CYC10/index.md#prop-cyc10-plane-degree) の次数1同士の交叉数は1なので

$$
\deg((2H-3H)H)=-\deg(H^2)=-1.
$$

[数値的同値の定義](#def-cyc11-numerical-equivalence) は全ての相手に対し零を要求するため、一つの非零値で否定できます。
<!-- solution-end -->

<a id="ex-cyc11-a4"></a>

### CYC11-A4 中間の次元落ち

- Level: A

三つの因子を射影直線とする。対応 $\alpha=v$、$\beta=u$ の合成と、$\alpha=u$、$\beta=v$ の合成がどちらも零になる機構の違いを示せ。

<!-- solution-start -->
### 詳細解答

第一の場合、三重積への引き戻しはいずれも $h_2$ です。$h_2^2=0$ だから積の段階で零です。第二の場合は $h_1h_3$ となり、台 $P\times Y\times Q$ は曲線です。射影先の台は点で次元が1から0へ下がるため、[固有pushforward](../CYC3/index.md#def-cyc3-push) により零です。
<!-- solution-end -->

<a id="ex-cyc11-b1"></a>

### CYC11-B1 数値的に零な類の加法性

- Level: B

固定した $X,p$ に対して数値的に零な類全体が部分群であることを示せ。ホモロジー的に零な類も部分群であることを示せ。

<!-- solution-start -->
### 詳細解答

零元との積は零なので零元を含みます。数値的に零な $a,b$ に任意の補余次元の $\gamma$ を掛けると、[Chow環の構造](../CYC9/index.md#thm-cyc9-chow-ring) と次数の加法性から

$$
\deg((a-b)\gamma)=\deg(a\gamma)-\deg(b\gamma)=0-0=0.
$$

したがって差に閉じており部分群です。ホモロジー的に零な類については [サイクル類写像](../CYC10/index.md#def-cyc10-cycle-class) の加法性から

$$
\operatorname{cl}_X(a-b)=\operatorname{cl}_X(a)-\operatorname{cl}_X(b)=0
$$

となります。同じ部分群判定が適用できます。
<!-- solution-end -->

<a id="ex-cyc11-b2"></a>

### CYC11-B2 対応の係数

- Level: B

射影直線の対応 $\alpha=2u-3v$、$\beta=-4u+5v$ について三重積で展開し、合成を求めよ。

<!-- solution-start -->
### 詳細解答

[合成の定義](#def-cyc11-composition) の積を計算します。

$$
(2h_1-3h_2)(-4h_2+5h_3)
=-8h_1h_2+10h_1h_3+12h_2^2-15h_2h_3.
$$

中央の二項はそれぞれ次元落ちと $h_2^2=0$ により押し出し後に零です。残る二項は中間点を一つ固定した台の写像度1の押し出しなので

$$
\beta\circ\alpha=-8u-15v.
$$
<!-- solution-end -->

<a id="ex-cyc11-b3"></a>

### CYC11-B3 射影直線の対角

- Level: B

射影直線の対角の類が $u+v$ であることを、斉次式 $(x_0y_1-x_1y_0)/(x_1y_1)$ の因子を使って示せ。

<!-- solution-start -->
### 詳細解答

分子・分母は各変数組でともに一次なので商は積空間の有理関数です。分子の零点は二点の斉次座標が比例する条件、すなわち対角です。例えば $x_1y_1\ne0$ では分子を分母で割ると $x_0/x_1-y_0/y_1$ であり、対角の一般点で位数1です。分母は $x_1=0$ と $y_1=0$ のファイバーをそれぞれ位数1で与えます。分子は各ファイバーの一般点では零になりません。

従って主因子は $[\Delta]-u-v$ で、[有理同値](../CYC1/index.md#def-cyc1-rational-equivalence) により零です。
<!-- solution-end -->

<a id="ex-cyc11-c1"></a>

### CYC11-C1 二つの射影操作

- Level: C

射影直線の対応 $e=u,\ f=v$ に対して $e\circ e=e,\ f\circ f=f,\ e\circ f=f\circ e=0$ を示せ。

$\Delta=e+f$ とし、整数 $r\ge1$ について $(2e-3f)^{\circ r}$ を求め、$\Delta$ との合成を確認せよ。

<!-- solution-start -->
### 詳細解答

[射影直線の対応の合成計算](#prop-cyc11-line-composition) において $e$ の係数は $(1,0)$、$f$ は $(0,1)$ です。

ここで係数の組の積は対応の合成を表す成分ごとの積 $(a,b)(c,d)=(ac,bd)$ です。従って

$$
(1,0)(1,0)=(1,0),\qquad
(0,1)(0,1)=(0,1),
$$

$$
(1,0)(0,1)=(0,1)(1,0)=(0,0)
$$

となります。これが四つの等式です。

$r=1$ では $2e-3f$ です。$r$ で $2^re+(-3)^rf$ が成立すると仮定します。[対応の結合律](#thm-cyc11-associativity) と双線形性によって

$$
(2e-3f)\circ(2^re+(-3)^rf)
=2^{r+1}e+(-3)^{r+1}f
$$

となります。実際、混合項は $2(-3)^r(e\circ f)$ と $-3\cdot2^r(f\circ e)$ で、いずれも零です。帰納法より全ての $r\ge1$ でこの式を得ます。

$\Delta=e+f$ の係数は $(1,1)$ なので左右どちらから合成しても係数は $(2^r,(-3)^r)$ のままです。[対角対応の恒等性](#thm-cyc11-diagonal-identity) の具体例になっています。
<!-- solution-end -->

## 7. 次講への接続

同じサイクルでも、どの同値を採用するかによって保持される情報が変わります。次講では射影空間・積・曲面の例で Chow 環とコホモロジー環を比較し、blow-up の例外因子が交叉形式に何を付け加えるかを計算します。
