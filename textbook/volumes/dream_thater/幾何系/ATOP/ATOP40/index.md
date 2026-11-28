# ATOP40 Brouwerの領域不変性

[Jordan–Brouwer分離定理](../ATOP39/index.md#thm-atop39-jordan-brouwer) によって、埋め込まれた球面は周囲の空間を二つに分けることが分かりました。では、境界だけでなく閉球全体を連続かつ重複なく変形したとき、その内部はどうなるでしょうか。微分可能性を仮定せずに、開集合の像が開集合になることを示します。

直接の前提は [ATOP39](../ATOP39/index.md)、[ATOP25](../ATOP25/index.md) です。ホモロジー・コホモロジーの係数は整数とします。

## 1. 連続単射と開集合

例えば $f:\mathbb R\to\mathbb R$ を $f(t)=t^3$ とすると、区間 $(-1,2)$ の像は $(-1,8)$ です。両端の値だけでなく、その間の値も全て取ります。逆写像 $s\mapsto\sqrt[3]{s}$ も連続です。導関数が原点で零でもこの結論は変わりません。

一方、$t\mapsto(t,0)$ を実数直線から平面への写像とすると、連続単射ですが像は平面の開集合ではありません。像のどの点の周囲にも、直線に属さない点があるからです。

開集合を開集合へ送る性質を、定義域と終域を固定して考えます。

[開写像の定義](../../../基礎科目/TOP/TOP1/index.md#def-top1-open-map) では、任意の定義域の開集合の像が終域で開であることを要求します。

**具体例**：平面の写像 $T:\mathbb R^2\to\mathbb R^2$ を $T(x,y)=(2x,y/2)$ と定めます。

以下、$B(p,\epsilon)$ は中心 $p$、半径 $\epsilon$ の開球、$\|\cdot\|$ は Euclid ノルムです。

開写像の条件を調べるため、像の任意の点の周りに像に含まれる開球を作ります。$G\subset\mathbb R^2$ を任意の開集合、$q=T(p)\in T(G)$ とします。

ある $\epsilon>0$ について $B(p,\epsilon)\subset G$ です。

出力を $(u,v)$ とすると $u=2x$、$v=y/2$ から逆写像は $T^{-1}(u,v)=(u/2,2v)$ です。

$p=(p_1,p_2)$、$h=(h_1,h_2)\in\mathbb R^2$ と書くと、$q=(2p_1,p_2/2)$ なので

$$
T^{-1}(q+h)-p=(h_1/2,2h_2).
$$

従ってノルムの二乗は

$$
\|T^{-1}(q+h)-p\|^2=h_1^2/4+4h_2^2\le4\|h\|^2.
$$

従って $\|h\|<\epsilon/2$ なら $T^{-1}(q+h)\in G$、すなわち $q+h\in T(G)$ です。全ての $q$ について小球が存在するため $T(G)$ は開です。空集合の像も空集合です。これで任意の開集合について確認できました。

一般の連続単射にはこのような逆写像の公式はありません。しかし開写像性さえ示せれば、像への逆写像の連続性も従います。実際、連続単射 $f:X\to Y$ の像に部分空間位相を入れ、$g:f(X)\to X$ を逆写像とします。

任意の開集合 $G\subset X$ に対して $g^{-1}(G)=f(G)$ です。

左辺の $g^{-1}(G)$ は集合の逆像であり、右辺は $f$ の像です。

$f$ が開写像なら右辺は $Y$ で開、従って $f(X)$ でも開なので、$g$ は連続です。

これは [同相写像の定義](../../../基礎科目/TOP/TOP2/index.md#def-top2-homeomorphism) の逆写像の連続性を確認する方法です。

## 2. 閉球の像の内部を取り出す

$n\ge2$ を整数、$a\in\mathbb R^n$、$r>0$ とします。開球、閉球、境界球面をそれぞれ

$$
\begin{gathered}
B=\{x:\|x-a\|<r\},\\
D=\{x:\|x-a\|\le r\},\\
S=\{x:\|x-a\|=r\}
\end{gathered}
$$

と書きます。中心と半径を明示するときは $B(a,r),D(a,r)$ と書き、$D^n=D(0,1)$、$S^{n-1}=\{x\in\mathbb R^n:\|x\|=1\}$ とします。

閉球上で連続単射 $f:D\to\mathbb R^n$ が定義されている場合、$D=B\sqcup S$ の像も交わらない二部分に分かれます。ここで $\sqcup$ は互いに素な集合の和です。

境界の像を $K=f(S)$ と置きます。先に知りたいのは、$f(B)$ が $K$ の補集合のどの部分を占めるかです。

![閉円板の内部 B と境界 S が、楕円の内部 I と境界 K に移り、外側 E が残る例](assets/ball-image.svg)

図は二次元の具体的なアフィン変形を模式化しています。左の $B$ は円の内部、$S$ は円周、右の $K$ は楕円周です。

右の $I$ は有界側、$E$ は非有界側です。一般の連続単射では境界が楕円のように滑らかとは限りません。[図を拡大](assets/ball-image.svg)できます。

<a id="lem-atop40-ball-image"></a>

<!-- formal-statement-start -->
> **補題（閉球像と有界成分）**
>
> $n\ge2$、$a\in\mathbb R^n$、$r>0$ とする。$D$ を中心 $a$、半径 $r$ の閉球、$B$ をその内部、$S$ を境界とする。連続単射 $f:D\to\mathbb R^n$ に対し、$\mathbb R^n\setminus f(S)$ の有界連結成分は $f(B)$、非有界連結成分は $\mathbb R^n\setminus f(D)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

境界球面の像は [Jordan–Brouwer分離定理](../ATOP39/index.md#thm-atop39-jordan-brouwer) により空間を二分します。ところが閉球像全体を除いた補集合は、[Alexander双対性](../ATOP38/index.md#thm-atop38-alexander-duality) により一成分しかありません。遠方の点は閉球像に入らないので、残る成分は外側です。内側は全て閉球像に入り、開球像の連結性によって余分な外側の点もないことが分かります。

<!-- proof-start -->
### 証明

閉球 $D$ は [Heine–Borelの定理](../../../基礎科目/F0/F0-00C1/index.md#thm-f0-00c1-02) によりコンパクトです。

任意の閉集合 $C$ を $D$ の部分集合として取ると、$C$ もコンパクト、連続像 $f(C)$ もコンパクトです。

Euclid 空間ではコンパクト集合は閉じているため、$f(C)$ は $f(D)$ の部分空間でも閉じています。

これは [コンパクト空間からHausdorff空間への連続全単射](../../../基礎科目/TOP/TOP2/index.md#thm-top2-compact-hausdorff-bijection) の論証です。

従って $f:D\to f(D)$ は全単射で逆写像も連続です。[位相的埋め込みの定義](../ATOP1/index.md#def-atop1-topological-embedding) を満たします。

制限 $f|_S$ も像への同相です。

$u\mapsto a+ru$ は単位球面から $S$ への同相で、逆は $x\mapsto(x-a)/r$ です。

従って $K=f(S)$ は埋め込まれた $(n-1)$ 次元球面です。

[Jordan–Brouwer分離定理](../ATOP39/index.md#thm-atop39-jordan-brouwer) を $\mathbb R^n$ と $K$ に適用すると

$$
\mathbb R^n\setminus K=I\sqcup E
$$

となり、$I,E$ は開な連結成分で、$I$ は有界、$E$ は非有界です。

次に $L=f(D)$ と $W=\mathbb R^n\setminus L$ を考えます。$L$ はコンパクトなので有界であり、$W$ は非空です。$D$ の各点 $x$ には任意に小さい相対開近傍 $D\cap B(x,\delta)$ があります。この集合は凸で、直線変形

$$
H(y,t)=(1-t)y+tx,\qquad 0\le t\le1
$$

によって $x$ へ縮められます。この性質は同相で移るため、$L$ は [局所可縮](../ATOP38/index.md#def-atop38-local-contractibility) です。閉球全体も同じ直線変形で一点へ縮められます。

[ATOP39の立体射影による球面との同一視](../ATOP39/index.md#thm-atop39-jordan-brouwer) を用いて $\mathbb R^n=S^n\setminus\{\infty\}$ とみなします。球面上で除く集合は

$$
L'=L\cup\{\infty\}
$$

です。$L$ はコンパクトなので無限遠点は $L'$ で孤立しています。

$L'$ は非空な真部分コンパクト集合です（$L$ の外の有限点が存在します）。各点の近傍は $L$ 内または孤立点内に選べるため局所可縮です。

以下、$\widetilde H_i$ と $\widetilde H^i$ はそれぞれ被約ホモロジーと被約コホモロジーを表し、係数は整数です。

[特異コホモロジーのホモトピー不変性](../ATOP28/index.md#thm-atop28-homotopy) により、閉球と同相な $L$ の正次数のコホモロジーは零です。特異単体は連結なので $L'$ の各単体は $L$ または孤立点に含まれ、鎖とコチェインは二部分に分かれます。

$n-1\ge1$ なので

$$
\widetilde H^{n-1}(L')
=H^{n-1}(L)\oplus H^{n-1}(\{\infty\})=0.
$$

ここで [Alexander双対性](../ATOP38/index.md#thm-atop38-alexander-duality) に球面次元 $n$、ホモロジー次数 $i=0$、除く集合 $L'$ を代入します。局所可縮性を確認済みなので右辺は特異コホモロジーで計算できます。

$$
\widetilde H_0(W)
=\widetilde H_0(S^n\setminus L')
\cong\widetilde H^{n-1}(L')=0.
$$

[0次特異ホモロジーと道連結成分](../ATOP16/index.md#thm-atop16-h0-path-components) では、道連結成分 $P$ ごとの点の類 $e_P$ が自由基底です。非空な空間の被約0次群は、係数和を取る写像の核です。

異なる道連結成分 $P,Q$ があれば $e_P-e_Q$ は係数和が零であり、基底の独立性から非零です。今は被約群が零で $W$ は非空なので、道連結成分はちょうど一つです。

[弧状連結なら連結](../../../基礎科目/TOP/TOP3/index.md#thm-top3-path-implies-connected) により $W$ は連結です。

集合の関係を確認します。$K\subset L$ より $W\subset I\sqcup E$ です。$W$ は連結なので、互いに素な開集合 $I,E$ の両方に交わることはできません。また $L$ と $I$ は有界なので、十分遠い点は $W\cap E$ に属します。よって $W\subset E$ であり、

$$
I\subset L\setminus K=f(B).
$$

最後の等号では $D=B\sqcup S$ と単射性を使っています。$B$ は凸で道連結なので、[連結空間の連続像は連結](../../../基礎科目/TOP/TOP3/index.md#thm-top3-continuous-image) により $f(B)$ も連結です。

$f(B)\subset I\sqcup E$ であり、非空な $I$ を含むため $f(B)\subset I$ です。

以上から $f(B)=I$ です。$L=K\sqcup I$ の補集合を取ると $W=E$ も従います。
<!-- proof-end -->

境界球面の像の補集合が二成分だという事実だけでは、開球像がどちらの成分を占めるかはまだ分かりません。閉球像の補集合の連結性を加えたことで、有界成分全体が開球像であることを確定できました。特に $f(B)$ は周囲の $\mathbb R^n$ で開です。

## 3. 開集合からの連続単射

任意の開集合には、各点を中心とする小さな閉球を入れられます。そこで前節の結果を点ごとに適用すれば、像全体が開であることが分かります。

<a id="thm-atop40-invariance-of-domain"></a>

<!-- formal-statement-start -->
> **定理（Brouwerの領域不変性）**
>
> $n\ge0$ を整数、$U\subset\mathbb R^n$ を開集合とする。連続単射 $f:U\to\mathbb R^n$ の像 $f(U)$ は開集合であり、$f:U\to f(U)$ は同相写像である。
<!-- formal-statement-end -->

### 証明の見取り図

$n\ge2$ では各点を中心とする閉球を $U$ に収め、[閉球像と有界成分の補題](#lem-atop40-ball-image) を使います。一次元では連続単射の区間上での狭義単調性から同じ結論が出ます。開集合の任意の開部分にも適用して、逆写像の連続性まで示します。

<!-- proof-start -->
### 証明

まず $U=\varnothing$ なら像も空集合で、結論を満たします。以下 $U$ は非空とします。

$n\ge2$ の場合、$a\in U$ を任意に取ります。$U$ は開なのである $\rho>0$ が存在し、$B(a,\rho)\subset U$ です。$r=\rho/2$ と選べば

$$
a\in B(a,r)\subset D(a,r)\subset B(a,\rho)\subset U.
$$

ここで $D(a,r)$ は閉球です。$f$ の閉球への制限は連続単射です。[閉球像と有界成分の補題](#lem-atop40-ball-image) により $f(B(a,r))$ は $\mathbb R^n$ の開集合であり、

$$
f(a)\in f(B(a,r))\subset f(U).
$$

従って $f(U)$ の任意の点はその中に含まれる開近傍を持ちます。

$n=1$ の場合は、[連結空間の連続像は連結](../../../基礎科目/TOP/TOP3/index.md#thm-top3-continuous-image) と [実数の連結部分集合は区間](../../../基礎科目/TOP/TOP3/index.md#thm-top3-connected-real-interval) を組み合わせ、区間の連続像が区間になること（中間の値を飛ばさない性質）を使います。

任意の $a\in U$ に対し $[a-r,a+r]\subset U$ を満たす $r>0$ を取ります。

閉区間上の連続単射は狭義単調です。その理由を確認します。

三点 $s<t<u$ に対し、$f(t)$ が $f(s),f(u)$ の両方より大きいと仮定します。

大きい方の端点値と $f(t)$ の間の値 $c$ を選ぶと、中間値の性質によって $[s,t]$ と $[t,u]$ の内部にそれぞれ値 $c$ を取る点が存在します。

これは単射性に反します。

両方より小さい場合も小さい方の端点値と $f(t)$ の間の値を選べば矛盾します。端点値と等しい場合も単射性に反します。

従って任意の三点について中間の点の値は両端の値の間にあります。

区間の左右端を $l,h$ とし、例えば $f(l)<f(h)$ なら全内点 $v$ について $f(l)<f(v)<f(h)$ です。

$l<s<t<h$ なら三点 $l,s,t$ にこの性質を用いて $f(s)<f(t)$ となります。$s=l$ または $t=h$ の場合は、内点の値が両端の値の間にあることから $f(s)<f(t)$ です。

$f(l)>f(h)$ の場合は $-f$ に同じ議論を適用すれば狭義減少です。

狭義単調性と中間値の性質から

$$
f((a-r,a+r))=(m,M),
$$

ただし $m=\min\{f(a-r),f(a+r)\}$、$M=\max\{f(a-r),f(a+r)\}$ です。端点値は単射性により内部では取らず、間の値は中間値の性質により内部で全て取ります。よって $f(a)$ は $f(U)$ の内部にあります。全ての $a$ に適用できます。

$n=0$ では $\mathbb R^0$ は一点空間です。非空な $U$ は一点全体であり、像も一点全体なので開です。

以上で全次元について像の開性が得られました。

さらに $G\subset U$ が $U$ で開なら、$U$ が $\mathbb R^n$ で開なので $G$ も $\mathbb R^n$ で開です。

制限 $f|_G$ は連続単射ですから今証明した像の開性により $f(G)$ は $\mathbb R^n$ で開で、特に $f(U)$ でも開です。

$g:f(U)\to U$ を $f$ の逆写像とすると

$$
g^{-1}(G)=f(G).
$$

右辺は $f(U)$ で開なので $g$ は連続です。$f$ は像への連続全単射で、その逆も連続であるため同相写像です。
<!-- proof-end -->

例えば $f(x,y)=(x^3,y+x)$ は平面全体で連続です。

$f(x,y)=f(x',y')$ なら $x^3=(x')^3$ より $x=x'$、第二成分の比較で $y=y'$ です。

[Brouwerの領域不変性](#thm-atop40-invariance-of-domain) から、任意の平面開集合を開集合へ送ります。この結論は微分可能性や微分の可逆性を仮定していません。

## 4. 次元と仮定の意味

[次元不変性](../ATOP25/index.md#thm-atop25-invariance-dimension) は、二つの非空開集合が同相なら周囲の Euclid 空間の次元が等しいという結果でした。[領域不変性](#thm-atop40-invariance-of-domain) は同じ次元の連続単射に対し、像の開性と逆写像の連続性を導きます。二つの命題は同じではありませんが、[領域不変性](#thm-atop40-invariance-of-domain) から異なる次元への単射についても制約が得られます。

<a id="cor-atop40-no-lower-dimension"></a>

<!-- formal-statement-start -->
> **系（低次元への連続単射の不存在）**
>
> $m>n\ge0$ を整数、$U\subset\mathbb R^m$ を非空開集合とする。このとき連続単射 $f:U\to\mathbb R^n$ は存在しない。
<!-- formal-statement-end -->

### 証明の見取り図

低次元の像を残りの座標を零にして元の次元の空間へ戻すと、[領域不変性](#thm-atop40-invariance-of-domain) を適用できます。しかし像は座標部分空間から出られないため開集合になれません。

<!-- proof-start -->
### 証明

そのような $f$ が存在すると仮定します。包含 $j:\mathbb R^n\to\mathbb R^m$ を

$$
j(y)=(y,0,\ldots,0)
$$

とします。$j$ は連続単射なので $j\circ f$ も連続単射です。

[Brouwerの領域不変性](#thm-atop40-invariance-of-domain) を次元 $m$、定義域 $U$ に適用すると、その非空な像 $A=j(f(U))$ は $\mathbb R^m$ で開です。

一方、$A$ の全ての点の第 $n+1$ 座標は零です。任意の $p\in A$ と $\epsilon>0$ に対し、第 $n+1$ 座標だけが1で残りの座標が0の標準基底ベクトル $e_{n+1}$ を使った点

$$
p+\frac{\epsilon}{2}e_{n+1}
$$

は $B(p,\epsilon)$ に属しますが第 $n+1$ 座標が非零なので $A$ に属しません。従って $p$ は内部点ではなく矛盾です。$n=0$ の場合も $j$ は一点を原点へ送る包含で、同じ議論が成立します。
<!-- proof-end -->

この系から、非空開集合間の同相 $U\subset\mathbb R^m$ と $V\subset\mathbb R^n$ が存在すれば、同相と逆同相はそれぞれ連続単射であるため $m\le n$ と $n\le m$ が必要です。従って $m=n$ となり、次元不変性の別の導き方になります。

仮定を外すと何が起きるか整理します。

- 定義域が開でない場合：包含 $[0,1]\to\mathbb R$ の像は開でありません。端点では定義域内に中心付きの開区間を選べません。
- 単射でない場合：$t\mapsto t^2$ の像は $[0,\infty)$ で開でありません。原点の両側が同じ値に重なり、一次元の単調性の議論が壊れます。
- 連続でない場合：$\mathbb R$ から $\mathbb R$ へ $f(t)=t$（$t<0$）、$f(t)=t+1$（$t\ge0$）とすると単射ですが像は $(-\infty,0)\cup[1,\infty)$ です。点1の開近傍を取れません。中間値の性質が失われています。
- 終域の次元が大きい場合：直線の平面への包含は連続単射でも開写像ではありません。

## 5. 演習

<a id="ex-atop40-a1"></a>

### A1. 開写像の定義

- Level: A
- ID: ATOP40-A1

平面の写像 $F(x,y)=(3x+1,2y-1)$ が開写像であることを、任意の開集合を使って直接確認せよ。

<!-- solution-start -->
**詳細解答**：任意の開集合 $G$ と $q=F(p)\in F(G)$ を取ります。空集合の場合は像も空です。ある $\epsilon>0$ に対し $B(p,\epsilon)\subset G$ です。出力 $(u,v)$ から $x=(u-1)/3$、$y=(v+1)/2$ を解いて逆写像を得ます。$h=(h_1,h_2)$ と書けば $F^{-1}(q+h)-p=(h_1/3,h_2/2)$ なので

$$
\|F^{-1}(q+h)-p\|^2=h_1^2/9+h_2^2/4
\le\|h\|^2/4.
$$

$\|h\|<2\epsilon$ なら逆像は $B(p,\epsilon)$ に入り、$q+h\in F(G)$ です。

従って $B(q,2\epsilon)\subset F(G)$ です。任意の $q$ で成立するので [開写像の定義](../../../基礎科目/TOP/TOP1/index.md#def-top1-open-map) を満たします。
<!-- solution-end -->

<a id="ex-atop40-a2"></a>

### A2. 一次元の像

- Level: A
- ID: ATOP40-A2

$f(t)=-t^3$ による開区間 $(-2,1)$ と閉区間 $[-2,1]$ の像を求めよ。

<!-- solution-start -->
**詳細解答**：$s<t$ なら

$$
t^3-s^3=(t-s)(t^2+ts+s^2)>0
$$

です。第二因子は $(t+s/2)^2+3s^2/4$ で、$s<t$ では零になりません。従って $f$ は狭義減少で連続です。

端点値は $f(-2)=8$、$f(1)=-1$。

中間値の性質から開区間では $(-1,8)$、閉区間では $[-1,8]$ です。後者で像が開でないことは [Brouwerの領域不変性](#thm-atop40-invariance-of-domain) の定義域の仮定と矛盾しません。
<!-- solution-end -->

<a id="ex-atop40-a3"></a>

### A3. 球面と閉球で変わる次数

- Level: A
- ID: ATOP40-A3

$\mathbb R^3$ に埋め込まれた閉球 $L$ とその境界球面像 $K$ を考える。球面上でそれぞれに無限遠点を加え、補集合の被約0次整数ホモロジーを計算せよ。

<!-- solution-start -->
**詳細解答**：$K$ は $S^2$ と同相、$L$ は $D^3$ と同相です。いずれもコンパクトで、球面の座標近傍と閉球の凸な相対近傍によって局所可縮です。

第2節と同じ立体射影による同一視を用います。$K,L$ は有界なので、いずれも無限遠点を加えた集合は真部分集合で、補集合は非空です。無限遠点は孤立点として加わるため局所可縮性を保ち、正次数のコホモロジーも変わりません。[Alexander双対性](../ATOP38/index.md#thm-atop38-alexander-duality) に $n=3,i=0$ を代入すると右辺の次数は $3-0-1=2$ です。

球面 $S^2$ は0胞体と2胞体一つずつなので [胞体ホモロジー定理](../ATOP22/index.md#thm-atop22-cellular-comparison) から $H_2=\mathbb Z, H_1=0$ です。[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) に $n=2,G=\mathbb Z$ を代入します。

$H_1=0$、$H_2=\mathbb Z$ なので

$$
\begin{gathered}
\operatorname{Ext}^1_{\mathbb Z}(0,\mathbb Z)=0,\\
\operatorname{Hom}_{\mathbb Z}(\mathbb Z,\mathbb Z)\cong\mathbb Z.
\end{gathered}
$$

短完全列から $H^2(S^2)\cong\mathbb Z$ です。

閉球は一点へ縮まるので [特異コホモロジーのホモトピー不変性](../ATOP28/index.md#thm-atop28-homotopy) により $H^2(D^3)=0$ です。

$$
\begin{gathered}
\widetilde H_0(S^3\setminus(K\cup\{\infty\}))
\cong\mathbb Z,\\
\widetilde H_0(S^3\setminus(L\cup\{\infty\}))
=0.
\end{gathered}
$$

[0次特異ホモロジーと道連結成分](../ATOP16/index.md#thm-atop16-h0-path-components) によれば、非空な補集合の道連結成分の一つを $P_0$ と固定すると、被約0次群の基底は他の各成分 $P$ に対する $e_P-e_{P_0}$ です。前者の群は階数1なので道連結成分は二つ、後者は階数0なので一つです。補集合は Euclid 空間の開集合で各点の周りに道連結な開球を持つため、道連結成分は開であり、連結成分とも一致します。
<!-- solution-end -->

<a id="ex-atop40-a4"></a>

### A4. 局所閉球の選択

- Level: A
- ID: ATOP40-A4

$U=\{(x,y):x^2+y^2<4\}$、$a=(1,0)$ とする。中心 $a$ の半径 $1/2$ の閉球が $U$ に含まれることを示し、連続単射 $f:U\to\mathbb R^2$ の像の $f(a)$ が内部点となる理由を述べよ。

<!-- solution-start -->
**詳細解答**：$\|z-a\|\le1/2$ なら

$$
\|z\|\le\|a\|+\|z-a\|\le3/2<2.
$$

従って閉球全体が $U$ に含まれます。制限 $f|_{D(a,1/2)}$ は連続単射で、次元は2です。

[閉球像と有界成分の補題](#lem-atop40-ball-image) により $f(B(a,1/2))$ は開集合で、$f(a)$ を含み $f(U)$ に含まれます。

よって $f(a)$ は内部点です。
<!-- solution-end -->

<a id="ex-atop40-b1"></a>

### B1. 非線形の連続単射

- Level: B
- ID: ATOP40-B1

$f(x,y)=(x^3,y+x^2)$ とする。平面全体で連続単射であることを示し、開集合の像の開性を導け。さらに逆写像の式を求めよ。

<!-- solution-start -->
**詳細解答**：成分は多項式なので連続です。

$f(x,y)=f(x',y')$ なら $x^3=(x')^3$ から $x=x'$、$y+x^2=y'+(x')^2$ から $y=y'$ です。

任意の平面開集合 $G$ への制限も連続単射で、[Brouwerの領域不変性](#thm-atop40-invariance-of-domain) を $n=2,U=G$ として適用すると $f(G)$ は開です。

出力を $(u,v)$ と置くと $x^3=u$ より $x=\sqrt[3]{u}$、$y+x^2=v$ より

$$
f^{-1}(u,v)=(\sqrt[3]{u},v-(\sqrt[3]{u})^2).
$$

全ての $(u,v)$ で実数の解があり、代入すると第一成分は $u$、第二成分は $v$ に戻ります。逆写像も連続です。
<!-- solution-end -->

<a id="ex-atop40-b2"></a>

### B2. 閉球像の内外

- Level: B
- ID: ATOP40-B2

連続単射 $f:D^2\to\mathbb R^2$ の像が原点を中心とする半径5の閉円板に含まれるとする。境界像の補集合の二成分のうち $(6,0)$ を含む成分を特定せよ。また、その成分に $f(0)$ が属し得ない理由を説明せよ。

<!-- solution-start -->
**詳細解答**：$K=f(S^1)$ は [位相的埋め込み](../ATOP1/index.md#def-atop1-topological-embedding) の像です。閉球はコンパクト、像は Hausdorff なので [コンパクト空間からHausdorff空間への連続全単射](../../../基礎科目/TOP/TOP2/index.md#thm-top2-compact-hausdorff-bijection) により像への逆写像は連続です。

[Jordan–Brouwer分離定理](../ATOP39/index.md#thm-atop39-jordan-brouwer) で有界成分 $I$ と非有界成分 $E$ が得られます。

半直線 $\gamma(t)=(6+t,0)$（$t\ge0$）の像は全ての点でノルムが6以上なので $K$ を避けます。

任意の有限な $t$ に対し $s\mapsto\gamma(st)$（$0\le s\le1$）は $(6,0)$ から $\gamma(t)$ への道です。

従って $(6,0)$ の連結成分は半直線全体を含み、非有界です。従って $(6,0)\in E$ です。

[閉球像と有界成分の補題](#lem-atop40-ball-image) により $f(B(0,1))=I$、$\mathbb R^2\setminus f(D^2)=E$ です。$0\in B(0,1)$ なので $f(0)\in I$ であり $E$ に属しません。
<!-- solution-end -->

<a id="ex-atop40-b3"></a>

### B3. 次元の異なる写像

- Level: B
- ID: ATOP40-B3

非空開集合 $U\subset\mathbb R^3$ から $\mathbb R^2$ への連続単射が存在しないことを、三次元への合成写像を使って示せ。一方、$\mathbb R^2$ から $\mathbb R^3$ への連続単射の例を挙げ、その像の内部を求めよ。

<!-- solution-start -->
**詳細解答**：前半の写像を $g=(g_1,g_2)$ と仮定して

$$
F(x)=(g_1(x),g_2(x),0)
$$

と定めます。連続で、$F(x)=F(y)$ なら最初の二成分の一致から $g(x)=g(y)$、単射性から $x=y$ です。

[Brouwerの領域不変性](#thm-atop40-invariance-of-domain) を三次元に適用すると $F(U)$ は開です。

しかし任意の $p\in F(U)$ と $\epsilon>0$ に対し $p+(0,0,\epsilon/2)$ は距離 $\epsilon/2$ にあるのに第3座標が非零なので像に入れません。

矛盾です。

逆方向では $h(u,v)=(u,v,0)$ が連続単射です。その像は平面 $\{(x,y,z):z=0\}$ で、同じ小球の議論から内部は空集合です。
<!-- solution-end -->

<a id="ex-atop40-b4"></a>

### B4. 像への同相と開写像を区別する

- Level: B
- ID: ATOP40-B4

閉円板 $D^2$ から平面への包含が、像への同相であるにもかかわらず開写像でないことを示せ。定義域と終域を明記せよ。

<!-- solution-start -->
**詳細解答**：包含 $j:D^2\to\mathbb R^2$ は連続単射で、像 $D^2$ に部分空間位相を入れれば恒等写像です。逆写像も連続なので [位相的埋め込みの定義](../ATOP1/index.md#def-atop1-topological-embedding) を満たします。

しかし $D^2$ 自身は定義域 $D^2$ における開集合です。

その像 $D^2$ は終域 $\mathbb R^2$ では開でありません。

例えば $p=(1,0)$ と任意の $\epsilon>0$ に対して $p+(\epsilon/2,0)$ は $B(p,\epsilon)$ に含まれますがノルムが1を超えるので $D^2$ の外です。

[開写像の定義](../../../基礎科目/TOP/TOP1/index.md#def-top1-open-map) に反します。像への同相と周囲の空間への開写像性は別の性質です。
<!-- solution-end -->

<a id="ex-atop40-c1"></a>

### C1. 境界のない空間への埋め込みの制約

- Level: C
- ID: ATOP40-C1

$n\ge1$ とする。

非空コンパクトな $n$ 次元 [位相多様体](../../GEO/GEO1/index.md#def-geo1-topological-manifold) $M$ は境界を持たず、各点に $\mathbb R^n$ の開集合と同相な開近傍があるとする。

連続単射 $f:M\to\mathbb R^n$ が存在しないことを示せ。さらに、閉球 $D^n$ の包含が反例にならない理由を述べよ。

<!-- solution-start -->
**詳細解答**：$f$ の存在を仮定し、任意の $p\in M$ を取ります。開近傍 $V$ と同相写像 $\phi:V\to O$（$O\subset\mathbb R^n$ は開）を選びます。合成

$$
F=f|_V\circ\phi^{-1}:O\to\mathbb R^n
$$

は連続で、二点の値が等しければ $f$ の単射性からその $\phi^{-1}$ による像が等しく、$\phi^{-1}$ の単射性から元の二点が等しくなります。従って連続単射です。

[Brouwerの領域不変性](#thm-atop40-invariance-of-domain) を次元 $n$ と開集合 $O$ に適用すると $F(O)=f(V)$ は開です。

この集合は $f(p)$ を含み $f(M)$ に含まれます。

$p$ は任意なので $f(M)$ は開です。

一方、$M$ はコンパクトなので $f(M)$ もコンパクトで、Euclid 空間の閉集合です。従って $f(M)$ は非空な開閉集合です。

$\mathbb R^n$ は任意の二点を線分で結べるので連結です。非空な真部分集合が開閉ならその補集合との分離になってしまいます。よって $f(M)=\mathbb R^n$ です。

しかし $n\ge1$ のとき $\mathbb R^n$ は非有界なのでコンパクトではありません。これは $f(M)$ のコンパクト性に反します。

閉球 $D^n$ では境界点に $\mathbb R^n$ の開集合と同相な開近傍がありません。[半空間の局所ホモロジー](../ATOP25/index.md#thm-atop25-halfspace) と [Euclid 空間の局所ホモロジー](../ATOP25/index.md#thm-atop25-euclidean) は、境界点の局所群が全て零で、開集合の点の $n$ 次局所群が整数群であるという違いを与えます。

任意の境界点は直交座標変換で北極へ移せます。閉球の境界付近は半空間の近傍と同相です。

具体的に北極付近で $x=(u,v)$（$u\in\mathbb R^{n-1}$、$v\in\mathbb R$ は最後の座標）と書き、$v>0$ とすると $D^n$ の条件は $\|u\|<1$ かつ $v\le\sqrt{1-\|u\|^2}$ です。

座標変換は

$$
(u,v)\longmapsto(u,\sqrt{1-\|u\|^2}-v)
$$

で、境界を最終座標0へ送ります。最終座標を $w$ とすると逆は

$$
(u,w)\longmapsto(u,\sqrt{1-\|u\|^2}-w)
$$

であり、双方とも連続です。

像は $\|u\|<1$ かつ $0\le w<\sqrt{1-\|u\|^2}$ を満たす閉半空間 $Q^n$ の相対開集合です。北極は $(0,0)$ に移ります。$n=1$ の場合も $u$ は一点空間 $\mathbb R^0$ の元で $\|u\|=0$ とすれば同じ式です。

[局所ホモロジーの定義](../ATOP25/index.md#def-atop25-local-homology) に従い $L_k(X,p)=H_k(X,X\setminus\{p\})$ と書きます。各点は閉集合であり、上の座標変換の定義域と像はそれぞれの空間の開近傍です。[局所ホモロジーの近傍不変性](../ATOP25/index.md#thm-atop25-neighborhood) と [局所群の同相不変性](../ATOP25/index.md#atop25-homeomorphism-invariance) により、境界点 $p$ の局所群は

$$
L_n(D^n,p)\cong L_n(Q^n,0)=0
$$

です。一方、$p$ が開集合 $O$ の点 $q$ と同相な開近傍を持つなら、同じ二結果により

$$
L_n(D^n,p)\cong L_n(\mathbb R^n,q)\cong\mathbb Z
$$

となり、矛盾します。

従って境界点で先の開集合 $O$ を選ぶことができず、[領域不変性](#thm-atop40-invariance-of-domain) による像の開性の論証は成立しません。閉球の包含とは矛盾しません。
<!-- solution-end -->

## 6. まとめ

境界球面の分離と閉球像の補集合の連結性によって、連続単射は局所的な開球の内部を周囲の空間の開集合へ送ることが分かりました。これを各点で用いると [Brouwerの領域不変性](#thm-atop40-invariance-of-domain) が得られます。次講では滑らかな多様体の微分形式のコホモロジーと特異コホモロジーを積分で結び付けます。
