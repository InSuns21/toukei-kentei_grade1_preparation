# HTOP13 ベクトル束の分類空間・安定束・KO理論の入口

[GBG4の結合束](../../GBG/GBG4/index.md#def-gbg4-associated-bundle)では、局所的に同じベクトル空間を持っていても貼り合わせによって大域的に異なる束ができました。今回は貼り合わせの違いを連続写像で分類します。さらに、各点に同じ余分な座標を加えても消えない違いを測ります。これが次講で[直交群](../../../代数系/LIE/LIE3/index.md#def-lie3-orthogonal-groups)の安定化を扱う準備になります。

以下、基底 $X$ は空でない連結な有限[CW複体](../HTOP4/index.md#def-htop4-cw)とします。特にコンパクトHausdorffです。係数体 $\mathbb F$ は実数体または複素数体です。滑らかな束ではなく、連続な局所自明化を持つ束を扱います。階数 $r$ は非負整数とし、$\varepsilon^r=X\times\mathbb F^r$ を自明束と書きます。

## 1. 束を動く部分空間として見る

[滑らかな実ベクトル束](../../GEO/GEO2/index.md#def-geo2-vector-bundle)の連続版として、ここでは次の条件を用います。ベクトル束の各ファイバー $E_x$ は $r$ 次元ベクトル空間で、各点の近傍 $U$ では射影 $E\to X$ が $U\times\mathbb F^r\to U$ と同じ形になります。ここで同じ形とは、基底を変えず各ファイバー上で線形同型となる同相写像があることです。この意味で束の同型を考えます。二つの束の直和 $E\oplus F$ は各点のファイバーの直和を取った束です。局所自明化を同時に取れば、局所的に階数の和の積束となります。

すべての $E_x$ を一つの大きな空間 $\mathbb F^N$ に埋め込めれば、基底の点を動かすと $r$ 次元部分空間が動くという見方ができます。その部分空間全体を集めた空間を用意します。

行列 $P^*$ は実の場合は転置、複素の場合は共役転置です（[随伴](../../../基礎科目/LA/LA5/index.md#def-la5-adjoint)の標準正規直交基底での表示）。標準内積に関して $V^\perp$ は $V$ のすべてのベクトルに直交する部分空間です。

直交射影 $P_V$ は、直交分解

$$
w=v+z,\qquad v\in V,\quad z\in V^\perp
$$

の第一成分を取り出す線形写像です。同じ記号でその標準基底での行列も表します。

$\operatorname{tr}$ は対角成分の和（跡）、$P^2$ は行列積 $PP$ です。

<a id="def-htop13-grassmannian"></a>

<!-- formal-statement-start -->
> **定義（Grassmann多様体）**
>
> 整数 $0\le r\le N$ と体 $\mathbb F=\mathbb R$ または $\mathbb C$ に対し、$G_r(\mathbb F^N)$ を $\mathbb F^N$ の $r$ 次元線形部分空間全体とする。各部分空間 $V$ をその直交射影 $P_V$ と同一視し、
$$
P_V^2=P_V,\qquad P_V^*=P_V,\qquad
\operatorname{tr}P_V=r
$$
> を満たす行列の集合から位相を移す。これをGrassmann多様体という。
<!-- formal-statement-end -->

射影は像上で恒等、直交補空間上で零です。逆に自己共役な冪等行列は像が核に直交し、像上で恒等なので、像への直交射影です。像の基底に核の基底を加えれば行列は対角成分が $1$ と $0$ の対角行列になります。正方行列 $M,N$ に対して

$$
\operatorname{tr}(MN)=\sum_{i,j}M_{ij}N_{ji}
=\operatorname{tr}(NM)
$$

なので、基底変換行列 $S$ による相似変換でも $\operatorname{tr}(S^{-1}PS)=\operatorname{tr}(P)$ です。従って標準基底での跡も像の次元となります。これが三つの条件を用いる理由です。

<!-- definition-example-start: def-htop13-grassmannian -->
**定義の確認**：$\mathbb R^2$ 内の直線 $V=\operatorname{span}((1,1)^T)$ を取ります。単位ベクトル $u=(1,1)^T/\sqrt2$ で直線を張ります。任意の列ベクトル $w$ を $w=(u^Tw)u+(w-(u^Tw)u)$ と分けると、第二項は $u$ と直交します。従って射影は $P_Vw=u(u^Tw)=(uu^T)w$ であり、標準基底での行列は

$$
P_V=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

二乗すると各成分が $2/4=1/2$ となり元に戻ります。転置も元に戻り、跡は $1/2+1/2=1$ です。像は実際に $V$ なので $G_1(\mathbb R^2)$ の点です。
<!-- definition-example-end -->

点 $V$ の上に、今度は $V$ 自身をファイバーとして載せます。底の点が部分空間であることを利用した束です。

<a id="def-htop13-tautological"></a>

<!-- formal-statement-start -->
> **定義（Grassmann多様体の同語反復束）**
>
> $0\le r\le N$ とし、$G=G_r(\mathbb F^N)$ とする。部分空間位相を入れた集合
$$
\gamma_{r,N}=\{(V,v)\in G\times\mathbb F^N:v\in V\}
$$
> と第一成分への射影を同語反復束と呼ぶ。ファイバーの線形構造は $V$ の線形構造とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop13-tautological -->
**定義の確認**：$r=N=1$ なら底は $\mathbb F$ というただ一つの部分空間からなる一点です。条件 $v\in\mathbb F$ はすべての $v$ で成立し、全空間は $\{\mathbb F\}\times\mathbb F$ です。射影は一点への写像で、ファイバーは一次元線形空間です。これは一点上の階数1の積束です。
<!-- definition-example-end -->

一般の場合に局所積となることも示します。$V_0$ の正規直交基底を列に並べた $N\times r$ 行列を $A$ とします。従って $A^*A=I_r$ です。近傍で $B(V)=P_VA$ と置けば $B(V_0)=A$ です。

$B(V)^*B(V)$ の行列式は連続で $V_0$ では1なので、ある開近傍で非零です。

[行列式による可逆性判定](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible)から $B(V)^*B(V)$ は可逆です。$B(V)w=0$ なら左から $B(V)^*$ を掛けて $w=0$ を得るので、列は一次独立です。しかもすべて $V$ に入るので $V$ の基底です。

$$
(V,w)\longmapsto(V,B(V)w)
$$

は局所積から束への連続写像です。逆写像は

$$
(V,v)\longmapsto
(V,(B(V)^*B(V))^{-1}B(V)^*v)
$$

となります。実際 $v=B(V)w$ を代入すれば第二成分は $w$ に戻ります。行列の逆は非零行列式の範囲で連続なので、逆も連続です。両写像はファイバー上で線形であり、局所自明化が得られました。$r=0$ ならすべてのファイバーは零空間です。

## 2. 分類空間への写像

連続写像 $f:X\to G_r(\mathbb F^N)$ が与えられると、各 $x$ の上に $f(x)$ を載せられます。これを引戻しと呼び、$f^*\gamma_{r,N}$ と書きます。その全空間は $\{(x,v):v\in f(x)\}$ です。前節の局所自明化を $f$ と合成すれば連続な局所自明化になります。

包含 $\mathbb F^N\subset\mathbb F^{N+1}$ を最後に零座標を付ける写像とし、$G_r(\mathbb F^\infty)$ をこれらのGrassmann多様体の増大和とします。集合が開であるとは各有限段との共通部分が開であることとします。対応する同語反復束を $\gamma_r$ と書きます。実の場合のこの空間を $BO(r)$、複素の場合を $BU(r)$ と書きます。$[X,Y]$ は基点を固定しない連続写像のホモトピー類の集合です。

<a id="thm-htop13-classification"></a>

<!-- formal-statement-start -->
> **定理（ベクトル束のGrassmann分類）**
>
> 有限CW複体 $X$ と非負整数 $r$ に対し、階数 $r$ の $\mathbb F$ ベクトル束の同型類の集合を $\operatorname{Vect}_r^{\mathbb F}(X)$ とする。引戻しは全単射
$$
[X,G_r(\mathbb F^\infty)]
\longrightarrow \operatorname{Vect}_r^{\mathbb F}(X),
\qquad [f]\longmapsto[f^*\gamma_r]
$$
> を与える。
<!-- formal-statement-end -->

一般分類は Hatcher, *Vector Bundles and K-Theory*, §1.2, Theorem 1.16（実の場合および直後の複素の場合）を用います。ここでは特に全射の構成を追います。コンパクトHausdorff基底上の有限開被覆に従属する1の分割（非負連続関数 $\phi_i$ で和が1、各台が対応する開集合内に入るもの）の存在を用います。同書 §1.1, Proposition 1.4 の構成です。

束 $E$ の局所自明化のファイバー座標を $t_i:E|_{U_i}\to\mathbb F^r$ と書き、有限個 $m$ の開集合を選びます。次の写像を作ります。

$$
j_x(v)=(\phi_1(x)t_1(v),\ldots,\phi_m(x)t_m(v))
\in\mathbb F^{mr}.
$$

$x\notin U_i$ の成分は零と定めます。台が $U_i$ 内にあるので、その外側の各点には関数が零である近傍があり、零延長も連続です。各点で少なくとも一つの $\phi_i(x)$ が正であり、対応する $t_i$ は線形同型なので、$j_x(v)=0$ なら $v=0$ です。

局所基底を用いて $j_x$ の列を並べた行列を $A(x)$ とします。列が一次独立なので、任意の非零列 $w\in\mathbb F^r$ に対し $w^*A^*Aw=\|Aw\|^2>0$ です。従って $A^*A$ の核は零で可逆です。像への射影は

$$
P(x)=A(x)(A(x)^*A(x))^{-1}A(x)^*.
$$

この行列は自己共役で、中央の積 $A^*A$ を消去すれば $P^2=P$ です。また $PA=A$ なので像はちょうど $j_x(E_x)$ です。[Grassmann多様体の定義](#def-htop13-grassmannian)により $x\mapsto j_x(E_x)$ は連続です。局所基底を変えても像は不変です。$f(x)=j_x(E_x)$ とすれば $v\mapsto (x,j_x(v))$ が $E$ から $f^*\gamma_{r,mr}$ への同型です。逆の局所座標は $(A^*A)^{-1}A^*v$ で連続となります。

ホモトピーが同型を与える方向は、同書 §1.1, Theorem 1.6 と Corollary 1.8 のホモトピー不変性を使います。逆方向の仕組みも見ます。同じ束の二つの有限次元埋込み $j_0,j_1$ は、直交する座標ブロックに移して

$$
v\longmapsto ((1-t)j_0(v),t j_1(v))
$$

で結べます。$0\le t\le1$ で係数は同時には零にならず、どの段でも単射です。この埋込みの局所基底行列を $A_t(x)$ とすると、各段で列が一次独立なので
$$
P_t(x)=A_t(x)(A_t(x)^*A_t(x))^{-1}A_t(x)^*
$$
は $(x,t)$ に連続です。従って像のホモトピーが得られます。ブロックの移動自体も、別の空き座標ブロックとの回転でホモトピーにできます。無限段の位相を含めた一般分類の厳密な証明は上記 Theorem 1.16 に委ねます。

自明束の分類写像は定値写像です。逆に分類写像が定値写像にホモトピックなら、[Grassmann分類](#thm-htop13-classification)の単射性によって束は自明です。

<a id="thm-htop13-complement"></a>

<!-- formal-statement-start -->
> **定理（ベクトル束の自明束内の補束）**
>
> 有限CW複体 $X$ 上の有限階数の $\mathbb F$ ベクトル束 $E$ に対し、ある束 $E^\perp$ と非負整数 $N$ が存在し、
$$
E\oplus E^\perp\cong\varepsilon^N
$$
> となる。
<!-- formal-statement-end -->

見取り図は、[分類写像の構成](#thm-htop13-classification)で得た埋込みの像を直交補空間で補うことです。

<!-- proof-start -->
### 証明

上で作った射影 $P(x)$ に対し $Q(x)=I_N-P(x)$ と置きます。

$$
Q^2=I_N-2P+P^2=I_N-P=Q,\qquad Q^*=Q.
$$

像は $\ker P(x)$ で、次元は $N-r$ です。$Q$ の連続性により $x\mapsto\ker P(x)$ は $G_{N-r}(\mathbb F^N)$ への連続写像です。従ってその引戻しが束 $E^\perp$ を与えます。

各 $w\in\mathbb F^N$ は $Pw+Qw=w$ と分解されます。$PQ=P-P^2=0$ なので二つの像の交わりは零です。直和から積束への写像は和、逆は $w\mapsto(Pw,Qw)$ であり、連続かつ各点で線形です。これで同型を得ます。
<!-- proof-end -->

## 3. 自明な座標を追加する

分類空間で階数を一つ上げる操作は、各部分空間に固定した直線を足すことです。例えば $V\subset\mathbb F^N$ を $\mathbb F\oplus V\subset\mathbb F^{N+1}$ に送ると、引戻した束は $\varepsilon^1\oplus E$ です。これを繰り返し、実の場合に $BO(r)$ を階数方向につないだ空間を $BO$、複素の場合を $BU$ と呼びます。階数を固定したまま周囲の空間を大きくする第2節とは別の操作です。

<a id="def-htop13-stable"></a>

<!-- formal-statement-start -->
> **定義（ベクトル束の安定同値）**
>
> 同じ基底 $X$ 上の有限階数の $\mathbb F$ ベクトル束 $E,F$ が安定同値であるとは、非負整数 $a,b$ が存在して
$$
E\oplus\varepsilon^a\cong F\oplus\varepsilon^b
$$
> となることをいう。ここでは階数の異なる束も比較する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop13-stable -->
**定義の確認**：$\varepsilon^2$ と $\varepsilon^5$ は階数が違うため同型ではありません。しかし $a=3,b=0$ と置けば両辺は $\varepsilon^5$ となります。従って安定同値です。同じ階数の場合には階数を比較すれば必ず $a=b$ になります。
<!-- definition-example-end -->

反射性は $a=b=0$、対称性は同型の逆を取ればよいことから成立します。$E\oplus\varepsilon^a\cong F\oplus\varepsilon^b$ と $F\oplus\varepsilon^c\cong G\oplus\varepsilon^d$ があれば、

$$
E\oplus\varepsilon^{a+c}
\cong F\oplus\varepsilon^{b+c}
\cong G\oplus\varepsilon^{b+d}.
$$

従って推移性も成立します。直和は安定同値を保ちます。[補束定理](#thm-htop13-complement)で $E$ の逆となる安定類が得られ、安定類全体は自明束を零元とする可換群になります。

## 4. 束の引き算

実際の束には負の階数はありません。ところが二つの束の差を形式的に作れば、階数も束のねじれも一緒に記録できます。組 $(E,F)$ を差 $E-F$ の代表として用います。$0$ は階数0の零束です。Grothendieck群とは、このように直和しかできなかった同型類に形式的な逆元を導入して作る群です。

<a id="def-htop13-ko"></a>

<!-- formal-statement-start -->
> **定義（ベクトル束のGrothendieck群とKO群）**
>
> $X$ を空でない連結な有限CW複体、係数体を $\mathbb F=\mathbb R$ または $\mathbb C$ とする。同じ $X$ 上の有限階数の $\mathbb F$ ベクトル束の同型類の組 $(E,F)$ と $(E',F')$ について
$$
(E,F)\sim(E',F')
\iff
\exists H:\ E\oplus F'\oplus H\cong E'\oplus F\oplus H
$$
> と定める。類を $[E]-[F]$ と書き、加法を
$$
([E]-[F])+([A]-[B])
=[E\oplus A]-[F\oplus B]
$$
> とする。実束から得る群を $KO^0(X)$、複素束から得る群を $K^0(X)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop13-ko -->
**定義の確認**：一点上の実束は次元で完全に分類されます。$(\mathbb R^3,\mathbb R^1)$ と $(\mathbb R^4,\mathbb R^2)$ は、$H=0$ とすれば左右の次元がともに5なので同じ類です。一方 $(\mathbb R^2,0)$ と $(\mathbb R^3,0)$ はどんな $H$ を足しても次元差1が残るため異なる類です。組 $(0,\mathbb R)$ は負の整数 $-1$ を表し、$(\mathbb R,0)$ と足すと $(\mathbb R,\mathbb R)\sim(0,0)$ です。
<!-- definition-example-end -->

<a id="thm-htop13-group"></a>

<!-- formal-statement-start -->
> **定理（束の差の群構造）**
>
> 空でない連結な有限CW複体 $X$ 上の有限階数の $\mathbb F$ ベクトル束（$\mathbb F=\mathbb R$ または $\mathbb C$）について、[Grothendieck群の定義](#def-htop13-ko)で指定した関係は同値関係であり、加法は代表によらず可換群を定める。零元は $[0]-[0]$、$[E]-[F]$ の逆元は $[F]-[E]$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

反射性は $H=0$、対称性は同型の逆です。推移性のため二つの同型を

$$
E\oplus F'\oplus H\cong E'\oplus F\oplus H,
$$

$$
E'\oplus F''\oplus L\cong E''\oplus F'\oplus L
$$

とします。第一式に $F''\oplus L$ を足し、右辺の $E'\oplus F''\oplus L$ を第二式で置き換えます。

$$
E\oplus F'\oplus H\oplus F''\oplus L
\cong E'\oplus F''\oplus L\oplus F\oplus H
\cong E''\oplus F'\oplus L\oplus F\oplus H.
$$

共通部分をまとめると

$$
E\oplus F''\oplus T\cong E''\oplus F\oplus T,
\qquad T=F'\oplus H\oplus L
$$

となります。従って推移性が成立します。

二つの組の代表をそれぞれ同値な組に変えたとき、それぞれの同値関係を与える同型を直和します。左右の項を並べ替えれば新しい補助束は二つの補助束の直和であり、加法後の同値条件が成立します。結合律と交換律は束の直和の自然な並べ替え同型から従います。零束との直和は元の束に同型です。逆元との和は $[E\oplus F]-[F\oplus E]$ となり、並べ替え同型があるため零です。
<!-- proof-end -->

この構成で補助束 $H$ を認めることが重要です。直和した束が同型でも、同じ束を左右から無条件に取り除くことはできません。[補束定理](#thm-htop13-complement)を $H$ に適用してその補束を加えると、$H$ の代わりに自明束だけを用いた同値条件にできます。

一点上の実束と複素束はどちらも階数で分類されるので、$KO^0(\mathrm{pt})=K^0(\mathrm{pt})=\mathbb Z$ です。連結な $X$ では各束の階数が一定であり、

$$
\rho([E]-[F])=\operatorname{rank}E-\operatorname{rank}F
$$

は同値条件の左右の階数を比較すれば代表に依存しない準同型です。その核を被約KO群 $\widetilde{KO}^0(X)$、複素の場合を $\widetilde K^0(X)$ と呼びます。

<a id="thm-htop13-reduced"></a>

<!-- formal-statement-start -->
> **定理（安定束と被約群の対応）**
>
> 空でない連結な有限CW複体 $X$ 上の実束について、安定同値類から被約KO群への写像
$$
[E]_{\mathrm{st}}\longmapsto[E]-[\varepsilon^{\operatorname{rank}E}]
$$
> は群同型である。さらに
$$
KO^0(X)\cong\mathbb Z\oplus\widetilde{KO}^0(X)
$$
> である。複素束でも $K$ に置き換えて同じ結論が成り立つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$r=\operatorname{rank}E,s=\operatorname{rank}F$ とします。安定同値なら $r+a=s+b$ です。[束の差の定義](#def-htop13-ko)から

$$
[E]-[F]=[\varepsilon^b]-[\varepsilon^a]
=[\varepsilon^r]-[\varepsilon^s].
$$

従って写像は代表に依存せず、直和を保ちます。逆に二つの像が等しいなら、ある $H$ について

$$
E\oplus\varepsilon^s\oplus H
\cong F\oplus\varepsilon^r\oplus H.
$$

[補束定理](#thm-htop13-complement)で $H\oplus H^\perp\cong\varepsilon^N$ とし、両辺に $H^\perp$ を足します。すると $E\oplus\varepsilon^{s+N}\cong F\oplus\varepsilon^{r+N}$ となり、安定同値です。これが単射性です。

被約群の元 $[E]-[F]$ では $r=s$ です。$F\oplus F^\perp\cong\varepsilon^M$ を取り、

$$
[E]-[F]=[E\oplus F^\perp]-[\varepsilon^M].
$$

$E\oplus F^\perp$ の階数は $r+M-s=M$ なのでこれは写像の像です。全射性も得られます。

最後に整数 $k$ を $k[\varepsilon^1]$ に送る準同型は $\rho$ の右逆です。任意の $z\in KO^0(X)$ は

$$
z=\rho(z)[\varepsilon^1]+(z-\rho(z)[\varepsilon^1])
$$

と書け、第二項の階数は零です。階数を取れば第一項の係数が一意に決まり、第二項も一意です。従って直和分解となります。複素の場合も補束と階数だけを使った同じ論証が成立します。
<!-- proof-end -->

## 5. 円周上で実束と複素束を比較する

円周を区間 $[0,1]$ の両端を同一視して作ります。円周上の束を区間に引き戻すと、区間が可縮なので自明になります（Hatcher, §1.1, Corollary 1.8）。端点のファイバーをつなぐ可逆行列 $A$ を選べば、束は

$$
E_A=([0,1]\times\mathbb F^r)/((1,v)\sim(0,Av))
$$

と表せます。端点の近くでも $A$ を座標変換に使えば局所積になります。$A$ は区間の座標で表した終点から始点への線形同型です。特に階数1で $A=(-1)$ とした実束を Möbius 直線束 $L$ と呼びます。階数1で $A=(1)$ なら積束です。$\operatorname{diag}$ は指定した成分・ブロックを対角に並べた行列を表します。

<a id="thm-htop13-circle"></a>

<!-- formal-statement-start -->
> **定理（円周上のベクトル束の分類）**
>
> $r\ge1$ とする。円周 $S^1$ 上の階数 $r$ の実束を、区間の端点を $(1,v)\sim(0,Av)$ で貼り合わせた束 $E_A$ と表す。$\det A>0$ なら自明束、$\det A<0$ なら Möbius 直線束 $L$ と自明束 $\varepsilon^{r-1}$ の直和に同型であり、両者は同型でない。階数 $r$ の複素束はすべて自明である。
<!-- formal-statement-end -->

見取り図は端点の貼り合わせ行列を連続な基底変更で変えることです。

<!-- proof-start -->
### 証明

$E_A$ から $E_B$ への束同型を区間に引き戻すと $(t,v)\mapsto(t,C(t)v)$ という形になり、$C(t)$ は連続な可逆行列です。ここで $t$ は区間の基底座標、$v$ はファイバーの列ベクトルです。$(1,v)$ を先に写してから $E_B$ の始点に移すと $(0,BC(1)v)$、先に $E_A$ の始点に移してから写すと $(0,C(0)Av)$ になります。任意の $v$ で一致する条件は

$$
BC(1)=C(0)A.
$$

実数体では $\det C(t)$ は零を通らないので端点の符号が一致します。[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative)から

$$
\det B\det C(1)=\det C(0)\det A
$$

です。$\det C(0)/\det C(1)>0$ なので $\det A$ と $\det B$ の符号は一致します。

逆に $B^{-1}A$ と恒等行列を結ぶ可逆行列の道 $C$ があれば $C(0)=I$、$C(1)=B^{-1}A$ なので端点条件を満たします。逆行列も連続であり、同型になります。

必要な道の存在を確かめます。可逆行列 $D$ の列を順に [Gram–Schmidt直交化](../../../基礎科目/LA/LA5/index.md#thm-la5-complex-gram-schmidt)（実列の場合は実数のまま）して正規直交列 $q_j$ を得ます。第 $j$ 列 $d_j$ は $q_1,\ldots,q_j$ の線形結合で、第 $j$ 係数は直交化で残ったベクトルの正のノルムです。

従って $D=QR$ と分解できます。$Q$ は $q_j$ を列に持つ[直交行列](../../../代数系/LIE/LIE3/index.md#def-lie3-orthogonal-groups)（複素なら[ユニタリ行列](../../../代数系/LIE/LIE3/index.md#def-lie3-unitary-groups)）、$R$ は対角成分が正実数の上三角行列です。そこで

$$
D_t=Q((1-t)R+tI)
$$

と置きます。括弧内の行列は上三角で、対角成分は $(1-t)R_{jj}+t>0$ です。従って可逆であり、$D_0=D$、$D_1=Q$ となります。

実で行列式が正なら $Q$ の行列式は1です。実直交行列を複素化するとユニタリ行列なので、[複素正規作用素のスペクトル定理](../../../基礎科目/LA/LA5/index.md#thm-la5-normal-spectral)で正規直交固有基底を持ちます。非実固有値 $\lambda=e^{i\theta}$ と $\bar\lambda$ は対になり、固有ベクトル $z=a+ib$ と $\bar z$ は直交します（$a,b$ は実列ベクトル）。

$$
0=z^*\bar z=a^Ta-b^Tb-2i\,a^Tb
$$

の実部と虚部を比較すると $a^Ta=b^Tb$、$a^Tb=0$ です。$Qz=\lambda z$ の実部と虚部を比較して

$$
Qa=\cos\theta\,a-\sin\theta\,b,\qquad
Qb=\sin\theta\,a+\cos\theta\,b
$$

を得ます。従って正規化した $a,-b$ の基底で回転ブロックを得ます。その実直交補空間は $Q$ で不変なので繰り返せます。実固有値は $1,-1$ のみで、実固有空間内で正規直交基底を取れます。こうして回転の二次元ブロックと $1,-1$ の一次元ブロックに分かれます。各回転ブロックの行列式は1なので、行列式1なら負の一次元ブロックは偶数個です。

二つの負の一次元ブロックは角度 $\pi$ の回転と見なせます。各回転ブロックを

$$
\begin{pmatrix}
\cos((1-t)\theta)&-\sin((1-t)\theta)\\
\sin((1-t)\theta)&\cos((1-t)\theta)
\end{pmatrix}
$$

に置き換え、正の一次元ブロックは固定します。固定した直交基底でこの道を元の座標に戻せば、$Q$ と恒等行列を結ぶ直交行列の道です。

複素の場合、[複素正規作用素のスペクトル定理](../../../基礎科目/LA/LA5/index.md#thm-la5-normal-spectral)によりユニタリ行列は正規直交基底で対角化でき、[ユニタリ作用素の固有値](../../../基礎科目/LA/LA5/index.md#thm-la5-unitary-eigenvalues)は絶対値1なので $e^{i\theta_j}$ と書けます。その基底で

$$
Q_t=\operatorname{diag}(e^{i(1-t)\theta_1},\ldots,e^{i(1-t)\theta_r})
$$

と置けば、対角成分はすべて絶対値1のままです。固定した基底から元の座標に戻すと、元のユニタリ行列と恒等行列を結ぶ道になります。

従って実では $B=I$ または $B=\operatorname{diag}(-1,1,\ldots,1)$ を符号に応じて選べば $B^{-1}A$ の行列式は正となります。後者の商は第一座標だけ符号が反転する Möbius 直線束と残りの積束の直和です。複素では常に $B=I$ を選べます。
<!-- proof-end -->

実直線束 $L$ の[分類写像](#thm-htop13-classification)の具体例は

$$
e^{2\pi it}\longmapsto
\operatorname{span}((\cos\pi t,\sin\pi t)^T).
$$

$t=0,1$ では直線を張るベクトルは逆向きですが、直線は一致します。よって円周上の連続写像です。直線を張るベクトルでファイバー座標を取ると端点の座標は符号反転し、引戻しは $L$ となります。

<a id="thm-htop13-circle-ko"></a>

<!-- formal-statement-start -->
> **定理（円周のKO群とK群）**
>
> 次の群同型が成立する。
$$
\widetilde{KO}^0(S^1)\cong\mathbb Z/2\mathbb Z,\qquad
KO^0(S^1)\cong\mathbb Z\oplus\mathbb Z/2\mathbb Z,
$$
$$
\widetilde K^0(S^1)=0,\qquad K^0(S^1)\cong\mathbb Z.
$$
> 実の場合の被約群の生成元は $[L]-[\varepsilon^1]$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[円周上の分類](#thm-htop13-circle)で、実束に自明束を足しても貼り合わせ行列の行列式の符号は変わりません。従って $L$ と自明束は安定同値ではなく、二つの安定類だけがあります。$L\oplus L$ の貼り合わせ行列は $\operatorname{diag}(-1,-1)$ で行列式は1ですから自明です。よって非零類の2倍は零です。[安定束と被約群の対応](#thm-htop13-reduced)により、これが被約群の位数2の生成元です。階数による直和分解で非被約群を得ます。

複素の場合はすべての束が自明なので安定類は零類のみです。従って被約群は零、階数による直和分解で非被約群は整数群となります。
<!-- proof-end -->

例えば実束の複素化（ファイバーを $\mathbb C\otimes_{\mathbb R}E_x$ に置き換える操作）は貼り合わせ行列を複素行列として読み替えます。$L$ の $-1$ は複素数の道 $e^{i\pi(1-t)}$ で1へ結べるため、複素化は自明です。実のねじれを複素化が見失う例です。

## 6. 安定ホモトピーへの接続

円周の例では貼り合わせ行列を可逆行列の道の成分で分類しました。より高い球面では赤道上の行列の連続写像が貼り合わせを指定します。実束に自明な直線を足すと、貼り合わせ行列 $g$ はブロック行列 $\operatorname{diag}(g,1)$ に変わります。直交行列の場合はこの操作で[直交群](../../../代数系/LIE/LIE3/index.md#def-lie3-orthogonal-groups) $O(r)$ から $O(r+1)$ に移ります。

[HTOP9の球面の安定ホモトピー群](../HTOP9/index.md#def-htop9-stable-sphere-group)は球面の懸垂による安定化でした。束の安定化はファイバーへの直線の追加であり、操作は異なります。次講では直交行列を球面に作用させることで、この二つの安定化を結び付けます。Bott周期性による全次数のKO群の計算はここでは前提にしません。

## 7. 演習

### 演習 HTOP13-A1：射影行列

- Level: A

$\mathbb R^3$ 内の直線 $\operatorname{span}((1,2,2)^T)$ の射影行列を求め、Grassmann多様体の条件を確認せよ。

<!-- solution-start -->
**詳細解答**

ベクトル $u=(1,2,2)^T$ の長さの二乗は9です。任意の $w$ について $w-cu$ が $u$ に直交する条件は $u^Tw-c\,u^Tu=0$ です。従って $c=u^Tw/9$ となり、射影は

$$
P=\frac{uu^T}{9}=\frac19
\begin{pmatrix}1&2&2\\2&4&4\\2&4&4\end{pmatrix}.
$$

$u^Tu=9$ なので $P^2=u(9)u^T/81=P$ です。転置で変化せず、跡は $(1+4+4)/9=1$。像は $u$ の張る直線です。従って [Grassmann多様体の定義](#def-htop13-grassmannian)の全条件を満たします。
<!-- solution-end -->

### 演習 HTOP13-A2：定値写像と束

- Level: A

$f:X\to G_2(\mathbb R^4)$ が常に最初の二つの座標軸の張る平面を値に取るとき、引戻し束を同定せよ。

<!-- solution-start -->
**詳細解答**

[同語反復束の定義](#def-htop13-tautological)を引き戻すので、ファイバーはすべて $\{(a,b,0,0):a,b\in\mathbb R\}$ です。引戻し束の全空間から $X\times\mathbb R^2$ への写像を $(x,(a,b,0,0))\mapsto(x,(a,b))$ とします。逆は零座標を二つ追加する写像です。両者は連続で各ファイバー上線形なので、引戻しは $\varepsilon^2$ です。
<!-- solution-end -->

### 演習 HTOP13-A3：一点の差

- Level: A

一点上の実束について $[\mathbb R^2]-[\mathbb R^5]$ の逆元と階数を求めよ。

<!-- solution-start -->
**詳細解答**

[束の差の群構造](#thm-htop13-group)で逆元は組を交換した $[\mathbb R^5]-[\mathbb R^2]$ です。元の階数は $2-5=-3$、逆元の階数は $5-2=3$ です。和は $(\mathbb R^7,\mathbb R^7)$ であり、両側は同型なので零類です。
<!-- solution-end -->

### 演習 HTOP13-A4：安定同値の条件

- Level: A

階数3の束 $E$ と階数5の束 $F$ が $E\oplus\varepsilon^a\cong F\oplus\varepsilon^b$ を満たすとき、$a-b$ を求めよ。$a=0$ は可能か。

<!-- solution-start -->
**詳細解答**

[安定同値の定義](#def-htop13-stable)にある同型の両辺で階数を比較すると $3+a=5+b$ です。従って $a-b=2$ です。$b\ge0$ なので $a=b+2\ge2$ となり、$a=0$ は不可能です。この階数条件だけでは同型の存在までは保証しません。
<!-- solution-end -->

### 演習 HTOP13-B1：補束を計算する

- Level: B

A1の射影を $P$ とする。$Q=I_3-P$ が階数2の射影であることを示し、像の基底を一組与えよ。

<!-- solution-start -->
**詳細解答**

A1で $P^2=P,P^T=P$ を示しました。[Grassmann多様体の定義](#def-htop13-grassmannian)に従って $Q$ の冪等性・自己共役性・跡を確認します。従って $Q^2=I_3-2P+P=Q$ で $Q^T=Q$、跡は $3-1=2$ です。$Qw=w$ である条件は $Pw=0$、つまり $u^Tw=0$ です。座標を $(a,b,c)$ とすれば $a+2b+2c=0$ なので

$$
w=b(-2,1,0)^T+c(-2,0,1)^T.
$$

二つの基底ベクトルは第二・第三座標を比較すれば一次独立です。[補束定理](#thm-htop13-complement)の分解を一点上で具体化できました。
<!-- solution-end -->

### 演習 HTOP13-B2：Möbius束の安定性

- Level: B

$L\oplus\varepsilon^2$ が自明でないこと、および $L\oplus L\oplus\varepsilon^1$ が自明であることを示せ。

<!-- solution-start -->
**詳細解答**

第一の束の貼り合わせ行列は $\operatorname{diag}(-1,1,1)$、行列式は $-1$ です。[円周上の分類](#thm-htop13-circle)で自明束は正の符号を持つため自明でありません。第二の束の貼り合わせ行列は $\operatorname{diag}(-1,-1,1)$、行列式は $+1$ です。具体的に最初の二座標の回転角を $\pi(1-t)$ とすれば、その行列を恒等行列に結べます。分類定理により階数3の自明束です。
<!-- solution-end -->

### 演習 HTOP13-B3：差の等式から安定同値へ

- Level: B

階数 $r$ の実束 $E$ について $[E]-[\varepsilon^r]=0$ が成立するなら、ある $n$ で $E\oplus\varepsilon^n$ が自明となることを示せ。

<!-- solution-start -->
**詳細解答**

[束の差の定義](#def-htop13-ko)で零類は $(0,0)$ です。従ってある $H$ について $E\oplus H\cong\varepsilon^r\oplus H$ が成立します。[補束定理](#thm-htop13-complement)によって $H\oplus H^\perp\cong\varepsilon^n$ を取ります。両辺に $H^\perp$ を加えると

$$
E\oplus\varepsilon^n
\cong \varepsilon^r\oplus\varepsilon^n
=\varepsilon^{r+n}.
$$

従って所望の安定自明性が得られます。$H$ を消去するのではなく、自明束に置き換えたことが核心です。
<!-- solution-end -->

### 演習 HTOP13-C1：円周上の仮想束と複素化

- Level: C

円周上の実束の差 $z=[L\oplus\varepsilon^3]-[L\oplus L]$ を、階数と被約群の成分で表せ。$2z$ と複素化の像も求めよ。

<!-- solution-start -->
**詳細解答**

差の第一項の階数は4、第二項の階数は2なので階数差は2です。[円周上の分類](#thm-htop13-circle)より $L\oplus L\cong\varepsilon^2$ です。そこで

$$
z=[L]+3[\varepsilon^1]-2[\varepsilon^1]
=[L]+[\varepsilon^1].
$$

$\ell=[L]-[\varepsilon^1]$ と置くと

$$
z=2[\varepsilon^1]+\ell.
$$

[円周のKO群とK群](#thm-htop13-circle-ko)で $\ell$ は位数2の非零元です。従って[被約群との直和分解](#thm-htop13-reduced)で $z=(2,\overline1)$ となり、$2z=(4,\overline0)$ です。ここで $\overline k$ は整数 $k$ の2を法とする剰余類です。

複素化は直和を保ち、同型を同型に送るため差の同値条件も保ちます。$L$ の貼り合わせは複素数 $-1$ であり、恒等元と連続な道で結べるため複素化は自明直線束です。従って複素化後の $\ell$ は零になり、$z$ の像は $2\in K^0(S^1)\cong\mathbb Z$ です。実の安定情報が複素化によって消える一方、階数は保たれると分かります。
<!-- solution-end -->

## 参考文献

- Allen Hatcher, [Vector Bundles and K-Theory](https://pi.math.cornell.edu/~hatcher/VBKT/VBKT-tc.html), §1.1（Proposition 1.4, Theorem 1.6, Corollary 1.8）、§1.2（Theorem 1.16）、§2.1（K群の構成）。
