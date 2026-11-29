# HTOP7 ホモトピー余ファイブレーション・写像錐・懸垂

[写像円柱](../HTOP5/index.md#def-htop5-mapping-cylinder) は写像を包含に置き換え、[相対CW対のホモトピー拡張性](../HTOP4/index.md#thm-htop4-hep) は部分空間上の変形を全体へ延長します。今回は部分空間を一点に潰す操作を写像一般へ広げます。写像が基点を保つ変形で定値写像になる（零ホモトピックになる）条件を、別の空間からの写像に因数分解できる条件へ翻訳することが中心です。球面の写像度が整数 $m$ の写像に適用すると、整数群を $m$ 倍で割った群が実際の空間のホモロジーとして現れます。

## 1. 変形を延長できる包含

区間 $I=[0,1]$ とします。基点付き空間は指定した点 $*$ を持ち、写像もホモトピーも基点を保つものを扱います。基点固定ホモトピーは [相対ホモトピー](../../ATOP/ATOP2/index.md#def-atop2-relative-homotopy) の固定集合を基点一つにしたものです。[CW複体](../HTOP4/index.md#def-htop4-cw) の基点は0胞体に取ります。$[X,Z]_*$ は基点付き連続写像 $X\to Z$ の基点固定ホモトピー類の集合で、定値写像の類を $0$ と書きます。一般には群とは限りません。

部分空間上の写像を変形したとき、その変形を全体へ拡張できれば、部分空間を潰す準備ができます。例えば [CW部分複体](../HTOP4/index.md#def-htop4-subcomplex) は、選んだ胞体とその閉包を全て含む部分空間です。この性質を包含そのものの性質として取り出します。

<a id="def-htop7-cofibration"></a>

<!-- formal-statement-start -->
> **定義（余ファイブレーション）**
> 基点を含む閉部分空間 $A\subset X$ の包含 $i:A\hookrightarrow X$ が余ファイブレーションであるとは、任意の基点付き空間 $Z$、基点付き連続写像 $g:X\to Z$ および基点固定ホモトピー $h:A\times I\to Z$ で $h(a,0)=g(a)$ を満たすものに対し、連続写像 $H:X\times I\to Z$ が存在して次を満たすことである。

$$
H(x,0)=g(x),\qquad H(a,t)=h(a,t).
$$

> 特に $H(*,t)=*$ となる。本講では閉包含の場合を扱う。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop7-cofibration -->
**定義の確認**：$X=I$、$A=\{0\}$、基点を0とします。任意の $Z,g,h$ に対して $h(0,t)=*$ が基点固定条件です。$H(x,t)=g(x)$ とすれば連続で、初期値を保ち、$H(0,t)=*=h(0,t)$ です。$A$ は閉集合なので定義の全条件が成立します。基点以外の点も動かせる例として $A=\{0,1\}$ を次に扱います。
<!-- definition-example-end -->

<a id="thm-htop7-cw-cofibration"></a>

<!-- formal-statement-start -->
> **定理（CW部分複体の包含は余ファイブレーション）**
> 基点付きCW複体 $X$ と基点を含むCW部分複体 $A$ に対して、包含 $i:A\hookrightarrow X$ は余ファイブレーションである。
<!-- formal-statement-end -->

CW部分複体を指定すると、残りの胞体ごとに延長する既習の方法がそのまま使えます。

<!-- proof-start -->
### 証明

[CW部分複体](../HTOP4/index.md#def-htop4-subcomplex) の条件により $(X,A)$ は [相対CW対](../HTOP4/index.md#def-htop4-relative-cw) です。部分複体の閉性は、0次骨格から帰納して確認できます。特性円板が $A$ の胞体なら逆像は円板全体です。そうでなければ開胞体は $A$ と交わらず、逆像は境界への付着写像による $A$ と低次骨格との交わりの逆像です。帰納法でそれは閉であり、弱位相から $A$ は閉集合です。

[相対CW対のホモトピー拡張性](../HTOP4/index.md#thm-htop4-hep) に対象 $(X,A)$、終域 $Z$、初期写像 $g$、部分ホモトピー $h$ を入力すると

$$
H|_{X\times\{0\}}=g,\qquad H|_{A\times I}=h
$$

が得られます。基点は $A$ に属するので $H(*,t)=h(*,t)=*$ です。これが [余ファイブレーション](#def-htop7-cofibration) の要求そのものです。
<!-- proof-end -->

例えば $(I,\{0,1\})$ から $\mathbb R$ への写像 $g(x)=x$ と $h(0,t)=0,\ h(1,t)=1+t$ に対しては、実際に $H(x,t)=x(1+t)$ が三つの境界条件を満たします。一般の終域では線形補間ができないため、胞体ごとの拡張性が必要です。

## 2. 写像の上に錐を付ける

包含 $A\subset X$ なら $X/A$ で $A$ を一点へ潰せます。しかし一般の写像 $f:A\to B$ には、$A$ が $B$ の部分空間であるとは限らないという問題があります。そこで $A$ の各点から伸びる区間を $f(a)$ に接続し、全区間の終点を一つにまとめます。基点の区間も一点に潰すことで、基点固定の変形に適した空間を得ます。

以下、商写像と $I$ の積が商写像であることを使います。理由を確認します。商写像 $p:E\to Y$ に対し、

$$
(p\times\mathrm{id})^{-1}(V)=W
$$

が開とします。$(y,t)\in V$ の代表 $e$ の近傍で小さい閉区間 $J$ を選び、$\{e\}\times J\subset W$ とできます（端点では相対的な区間）。

$W$ は各ファイバーで飽和しているので

$$
U=\{e'\mid \{e'\}\times J\subset W\}
$$

も飽和しています。$J$ のコンパクト性によって $U$ は開であり、商位相の定義から $p(U)$ も開です。

$$
(y,t)\in p(U)\times\operatorname{int}_I J\subset V
$$

となるので $V$ は開です。この事実により、商空間上のホモトピーの連続性は元の積空間上で検査できます。

<a id="def-htop7-reduced-cone"></a>

<!-- formal-statement-start -->
> **定義（被約錐）**
> 基点付き空間 $A$ に対し、被約錐 $CA$ は次の商空間である。

$$
CA=(A\times I)/(A\times\{1\}\cup\{*\}\times I).
$$

> 潰した集合の像を基点とし、$(a,t)$ の類を $[a,t]$ と書く。底面 $A$ は $a\mapsto[a,0]$ で入る。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop7-reduced-cone -->
**定義の確認**：$A=S^0=\{*,a\}$ とすると、基点側の区間全体ともう一方の区間の終点を一点にします。残る $[a,t]$ を $1-t$ に送り、潰した点を0へ送ると $I$ への同相を得ます。逆写像は $s\mapsto[a,1-s]$ で、両写像が連続、合成は恒等です。底面の非基点は1、基点は0となります。
<!-- definition-example-end -->

<a id="def-htop7-mapping-cone"></a>

<!-- formal-statement-start -->
> **定義（基点付き写像錐）**
> 基点付き連続写像 $f:A\to B$ に対し、写像錐 $C_f$ は非交和 $B\sqcup CA$ の商であり、全ての $a\in A$ について $[a,0]\sim f(a)$ と同一視する。

$$
C_f=B\cup_f CA.
$$

> $B$ の基点を商の基点とし、自然な包含を $j:B\to C_f$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop7-mapping-cone -->
**定義の確認**：$A=B=S^0$、$f=\mathrm{id}$ とします。$CA\cong I$ の端点0,1に $B$ の二点が貼られます。商から $I$ へ、錐側では上の同相、$B$ 側では $*\mapsto0,\ a\mapsto1$ を使うと底面の同一視と両立します。逆は錐側の自然写像との合成です。従って $C_{\mathrm{id}}\cong I$ で、$j$ は端点の包含に対応します。
<!-- definition-example-end -->

[可縮性](../../ATOP/ATOP3/index.md#def-atop3-contractible) は恒等写像が定値写像にホモトピックであることです。$CA$ はさらに、その変形中も基点を固定したまま可縮です。ホモトピーは $[a,t]\mapsto[a,t+u(1-t)]$ で、$u=0$ で恒等、$u=1$ で基点へ収縮します。$t=1$ と $a=*$ の同一視を保つため連続な商写像上の変形です。$jf$ もこの錐方向に沿って零ホモトピックになります。

<a id="def-htop7-suspension"></a>

<!-- formal-statement-start -->
> **定義（被約懸垂）**
> 基点付き空間 $A$ の被約懸垂 $\Sigma A$ は次の商空間である。

$$
\Sigma A=(A\times I)/
(A\times\{0,1\}\cup\{*\}\times I).
$$

> 潰した集合の像を基点とする。基点付き写像 $f:A\to B$ の懸垂 $\Sigma f$ は $[a,t]\mapsto[f(a),t]$ で定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop7-suspension -->
**定義の確認**：$A=S^0=\{*,a\}$ なら、残った区間の両端が同じ基点になります。$[a,t]\mapsto e^{2\pi it}$ と基点を1へ送る写像は同一視と両立し、連続全単射です。商はコンパクト、円周はHausdorffなので同相です。$S^0$ 上の恒等写像を懸垂すれば $[a,t]\mapsto[a,t]$ となり、基点も保つ恒等写像です。
<!-- definition-example-end -->

一般に $\Sigma A=CA/A$ です。以下の式では同じ記号 $[a,t]$ を使いますが、左辺の錐内の類と右辺の懸垂内の類は異なります。後者では底面 $t=0$ も基点です。$C_f$ で $B$ を潰しても底面の全点が基点へ移るため、自然な商写像が得られます。

$$
q:C_f\to\Sigma A,\qquad
q(b)=*,\quad q([a,t])=[a,t].
$$

$S^n$ を $I^n/\partial I^n$ で表示すると、$\Sigma S^n$ の同一視は新しい立方体 $I^{n+1}$ の境界全体を潰すことに対応します。よって $\Sigma S^n\cong S^{n+1}$（$n\ge1$）です。$n=0$ は上で確かめました。

## 3. CW複体で錐と商を比較する

基点付きCW複体の胞体写像 $f:A\to B$ を考えます。[胞体写像](../HTOP4/index.md#def-htop4-cellular-map) は各 $A^n$ を $B^n$ に移す写像です。

錐の中では $A$ の開 $n$ 胞体 $e^n$ ごとに $e^n\times(0,1)$ が開 $(n+1)$ 胞体になります。特性写像は $D^n\times I$ から得られ、底面は $B^n$、側面は低次胞体、上面は基点に移ります。これで次元順の付着ができます。基点の柱は潰すため追加しません。

閉包有限性は $A,B$ のものと、底面像が有限部分複体に含まれること（[CW複体のコンパクト部分集合](../HTOP4/index.md#lem-htop4-compact)）から従います。商位相は各柱の特性写像と $B$ の特性写像での閉集合判定を与えます（積と商の両立は前節の区間の議論）。

Hausdorff性も胞体ごとに確認できます。異なる二点を分離するには、それらで値0と1を取る連続な $[0,1]$ 値関数を作れば十分です。0次骨格から順に、円板境界に指定された値 $v$ を半径 $r$ の点で

$$
rv+(1-r)/2
$$

として延長します。指定した点が新しい胞体の内部にある場合は、その点の周囲の小円板内で、中心で1、周縁で0となる連続関数 $\eta$ を選びます。小円板の外では零とします。既に延長した関数 $F$ を

$$
(1-\eta)F+\eta c
$$

に置き換えます。$c$ はその点で指定する0または1です。同じ胞体に二点ある場合は互いに交わらない小円板を選べます。円板境界では値が変わらないので付着と両立し、弱位相により全骨格で連続です。異なる値の開近傍の逆像で二点を分離できます。

従って $B\subset C_f$ はCW部分複体です。$CA$、$\Sigma A$ もこの構成でそれぞれ恒等写像、底面を一点に貼る場合としてCW構造を持ちます。

基点固定の [ホモトピー同値](../../ATOP/ATOP2/index.md#def-atop2-homotopy-equivalence) とは、基点を保つ逆向きの写像が存在し、両合成がそれぞれの恒等写像に基点固定でホモトピックになることです。次の補題では収縮を延長してこの逆向きの写像を作ります。

<a id="lem-htop7-collapse"></a>

<!-- formal-statement-start -->
> **補題（可縮なCW部分複体の商）**
> 基点付きCW複体 $X$ の基点を含むCW部分複体 $K$ が基点固定で可縮なら、商写像 $p:X\to X/K$ は基点付きホモトピー同値である。
<!-- formal-statement-end -->

見取り図：まず $K$ を基点へ収縮し、その変形を $X$ に延長します。終点の写像は $K$ 上で定値なので、商を経由して逆向きの写像になります。

<!-- proof-start -->
### 証明

$K$ 上の収縮を $h(k,u)$ とし、$h(k,0)=k,\ h(k,1)=*,\ h(*,u)=*$ とします。[CW部分複体の包含は余ファイブレーション](#thm-htop7-cw-cofibration) に $g=\mathrm{id}_X$、終域 $X$、部分ホモトピー $h$ を入力し、拡張 $H:X\times I\to X$ を得ます。

時刻 $u$ での写像を $H_u(x)=H(x,u)$ と書きます。$H_1$ は $K$ 上で定値なので、商の定義から $r:X/K\to X$ が存在して $rp=H_1$ です。$H$ 自身が $\mathrm{id}_X\simeq rp$ を与えます。

一方、$pH(k,u)=*$ は全 $k\in K$、全 $u$ で成立するので、$pH$ は $(X/K)\times I$ 上の写像 $\bar H([x],u)=pH(x,u)$ へ降ります。区間との積が商写像であるため連続です。$\bar H([x],0)=[x]$、$\bar H([x],1)=pr([x])$ なので $\mathrm{id}_{X/K}\simeq pr$ です。どちらも基点固定であり $r$ はホモトピー逆です。
<!-- proof-end -->

<a id="thm-htop7-inclusion-cone"></a>

<!-- formal-statement-start -->
> **定理（包含の写像錐と商の比較）**
> 基点付きCW複体 $X$ と基点を含むCW部分複体 $A$ の包含 $i:A\hookrightarrow X$ に対し、自然な写像 $C_i\to X/A$ は基点付きホモトピー同値である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$i$ は胞体写像なので $C_i=X\cup_i CA$ は上記の胞体構造を持ち、$CA$ は底面 $A$ と追加した柱の全てからなる部分複体です。$CA$ は錐方向の収縮で基点固定可縮です。

[可縮なCW部分複体の商](#lem-htop7-collapse) に $X$ の代わりに $C_i$、$K=CA$ を代入すると $C_i\to C_i/CA$ が基点付きホモトピー同値です。

$C_i/CA$ では $X$ 内の $A$ のみが一点へ同一視されます。商位相の合成によって $C_i/CA\cong X/A$ です。これが求める写像です。
<!-- proof-end -->

例えば境界の包含 $S^{n-1}\hookrightarrow D^n$ の写像錐は $D^n/S^{n-1}\cong S^n$ とホモトピー同値です（基点は境界の0胞体、円板には境界を部分複体とするCW構造を取る）。一般の写像についても、[写像円柱](../HTOP5/index.md#def-htop5-mapping-cylinder) の底面の反対側の $A$ を包含と見れば、その商で錐を作るという発想になります。基点の柱も潰す被約版を使う点に注意します。

## 4. 写像を逆向きに並べる

写像 $f:A\to B$ から前合成による写像 $f^*:[B,Z]_*\to[A,Z]_*$、$f^*[g]=[gf]$ が得られます。ホモトピーを合成すれば代表元によらないことが分かります。基点付き集合の列が中央で完全とは、前の写像の像が後の写像で $0$ に移る元の集合に一致することです。群の準同型の完全性を集合へ広げたものです。

<a id="thm-htop7-cone-exact"></a>

<!-- formal-statement-start -->
> **定理（写像錐による完全性）**
> 基点付きCW複体間の胞体写像 $f:A\to B$ と任意の基点付き空間 $Z$ に対し、包含 $j:B\to C_f$ と商写像 $q:C_f\to\Sigma A$ からなる列

$$
[\Sigma A,Z]_*\xrightarrow{q^*}[C_f,Z]_*
\xrightarrow{j^*}[B,Z]_*\xrightarrow{f^*}[A,Z]_*
$$

> は $[C_f,Z]_*$ と $[B,Z]_*$ で完全である。
<!-- formal-statement-end -->

見取り図：$gf$ の零ホモトピーは錐の中身を埋める写像です。$j^*[v]=0$ なら $v$ を $B$ 上で定値になるよう変形し、その写像を商へ降ろします。二つの完全性は異なる延長操作です。

<!-- proof-start -->
### 証明

まず $[B,Z]_*$ で示します。$v:C_f\to Z$ があれば $v j f$ の零ホモトピーは $L(a,t)=v([a,t])$ です。$L(a,0)=vjf(a)$、$L(a,1)=*$、$L(*,t)=*$ ですから $f^*j^*[v]=0$ です。

逆に $f^*[g]=0$ なら $L:A\times I\to Z$ が存在して $L(a,0)=gf(a)$、$L(a,1)=*$、$L(*,t)=*$ です。$L$ は被約錐へ降り、底面上で $g$ と一致するため

$$
v(b)=g(b),\qquad v([a,t])=L(a,t)
$$

で $v:C_f\to Z$ を定めます。非交和上で連続で貼り合わせの同一視を保つので商上でも連続です。$j^*[v]=[g]$ が成立し、像と零へ移る元の集合が一致します。

次に $[C_f,Z]_*$ で示します。$qj$ は定値なので $j^*q^*=0$ です。逆に $j^*[v]=0$ とします。$v|_B$ から定値への基点固定ホモトピー $L:B\times I\to Z$ を取ります。

$B\subset C_f$ はCW部分複体なので [CW部分複体の包含は余ファイブレーション](#thm-htop7-cw-cofibration) に $g=v,\ h=L$ を入力します。得られた拡張 $H$ の終点 $H_1$ は $B$ 上で定値です。

よって $C_f/B\cong\Sigma A$ への商により $H_1=wq$ となる基点付き連続写像 $w:\Sigma A\to Z$ が存在します。$H$ によって

$$
[v]=[wq]=q^*[w]
$$

です。
<!-- proof-end -->

この列はホモトピー群の長完全列とは矢印の向きも意味も違います。$[S^k,-]_*$ ではなく $[-,Z]_*$ を取るためです。

## 5. Puppe列：錐をもう一度付ける

$j:B\to C_f$ の写像錐は $C_j=C_f\cup_j CB$ です。新しい錐 $CB$ の中には底面 $B$ も含まれます。これを潰すと、残りの $CA$ の底面が潰されて $\Sigma A$ になります。今度は次の錐を付けることで、懸垂の後に来る写像も決まります。

<a id="prop-htop7-second-cone"></a>

<!-- formal-statement-start -->
> **命題（二重写像錐の比較）**
> 基点付きCW複体間の胞体写像 $f:A\to B$ について、$C_j=C_f\cup_j CB$ から $CB$ を潰す写像 $p:C_j\to\Sigma A$ は基点付きホモトピー同値である。$k:C_f\to C_j$ を包含、$q_j:C_j\to\Sigma B$ を $C_f$ を潰す商とする。このとき $pk=q$ であり、$p$ のあるホモトピー逆 $s:\Sigma A\to C_j$ に対して

$$
q_js\simeq(\Sigma f)\rho_A,\qquad
\rho_A([a,t])=[a,1-t].
$$
<!-- formal-statement-end -->

見取り図：$s$ は一つの錐の頂点から底面へ降り、もう一つの錐の頂点へ上る経路を表します。この前半を残すか後半を残すかによって、懸垂方向の反転が現れます。

<!-- proof-start -->
### 証明

$CB$ は $C_j$ のCW部分複体で、錐方向の収縮が基点を固定します。[可縮なCW部分複体の商](#lem-htop7-collapse) を適用すると $p$ がホモトピー同値です。$C_j/CB$ は $CA/A=\Sigma A$ で、$p$ を $C_f$ に制限すると $q$ なので $pk=q$ です。

逆向きの写像を具体的に作ります。$[b,t]_B$ を新しい錐 $CB$ の点、$[a,t]_A$ を古い錐 $CA$ の点と書き、

$$
s([a,t])=
\begin{cases}
[f(a),1-2t]_B&0\le t\le1/2,\\
[a,2t-1]_A&1/2\le t\le1
\end{cases}
$$

と置きます。$t=1/2$ では両者が $f(a)\in B$ を表し、$t=0,1$ と $a=*$ では基点なので、貼り合わせと商によって連続です。

$p s([a,t])$ は前半が基点、後半が $[a,2t-1]$ です。これは $[a,\max(0,2t-1)]$ と書けます。$\max(0,2t-1)$ と $t$ の線形補間は端点を保つので $ps\simeq\mathrm{id}$ です。すでに $p$ にホモトピー逆 $r$ が存在することから、$s\simeq rps\simeq r$ となり $s$ もホモトピー逆です。

他方 $q_js([a,t])$ は前半で $[f(a),1-2t]$、後半で基点です。従って $[f(a),\max(0,1-2t)]$ と書けます。この区間座標と $1-t$ を線形補間すると端点の値1,0を保ち、$q_js\simeq(\Sigma f)\rho_A$ が成立します。
<!-- proof-end -->

懸垂を繰り返す記号を $\Sigma^0 A=A$、$\Sigma^{r+1}A=\Sigma(\Sigma^r A)$ とします。懸垂と写像錐は $\Sigma C_f\cong C_{\Sigma f}$ という自然な同相で交換します。実際、両辺を $B\times I$ と $A\times I\times I$ の非交和から作ると、$A$ の一方の区間を錐の方向 $t$、他方を懸垂の方向 $u$ として、$t=0$ を $f(a)$ に貼り、$t=1$、$u=0,1$、基点の柱を潰します。両辺は同じ同値関係と商位相を持ちます。$j,q$ も各座標を保つ対応で一致します。

<a id="thm-htop7-puppe"></a>

<!-- formal-statement-start -->
> **定理（Puppe列）**
> 基点付きCW複体間の胞体写像 $f:A\to B$ に対し、次の写像列（懸垂の反転を除いた符号規約）を考える。

$$
A\xrightarrow{f}B\xrightarrow{j}C_f
\xrightarrow{q}\Sigma A\xrightarrow{\Sigma f}\Sigma B
\xrightarrow{\Sigma j}\Sigma C_f\xrightarrow{\Sigma q}\cdots
$$

> 任意の基点付き空間 $Z$ に対して前合成で矢印を逆向きにすると、両側に矢印のある全ての項で基点付き集合として完全である。二重錐の構成そのものでは $q$ の次に懸垂方向の反転が入るが、反転を除いた上の列も完全である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[写像錐による完全性](#thm-htop7-cone-exact) によって $[B,Z]_*$、$[C_f,Z]_*$ では完全です。残る $[\Sigma A,Z]_*$ に注目します。

同じ定理を $j:B\to C_f$ に適用すると

$$
[\Sigma B,Z]_*\xrightarrow{q_j^*}[C_j,Z]_*
\xrightarrow{k^*}[C_f,Z]_*
$$

は中央で完全です。[二重写像錐の比較](#prop-htop7-second-cone) により $p^*:[\Sigma A,Z]_*\to[C_j,Z]_*$ は全単射で、逆写像は $s^*$ です。$k^*p^*=q^*$ であるため、中央で完全ということは

$$
\{[v]\mid q^*[v]=0\}=\operatorname{im}(s^*q_j^*)
$$

を意味します。$q_js\simeq(\Sigma f)\rho_A$ なので右辺は $\rho_A^*(\operatorname{im}(\Sigma f)^*)$ です。

反転は像の集合を変えません。$\rho_B([b,t])=[b,1-t]$ を $B$ の懸垂方向の反転とします。実際、両合成は $[a,t]$ を $[f(a),1-t]$ に送るので $\rho_B\Sigma f=\Sigma f\rho_A$ であり、$\rho_B^*$ は自分自身が逆の全単射です。従って

$$
\rho_A^*(\Sigma f)^*=(\Sigma f)^*\rho_B^*,\qquad
\operatorname{im}(s^*q_j^*)=\operatorname{im}(\Sigma f)^*.
$$

これで $[\Sigma A,Z]_*$ での完全性が示されました。$\Sigma f$ は胞体写像です。前節の錐との交換を使って、今示した三箇所の完全性を $\Sigma^r f$ に対して各 $r\ge1$ で適用すれば、列の任意の後続項で完全性が得られます。
<!-- proof-end -->

<a id="thm-htop7-suspension-group"></a>

<!-- formal-statement-start -->
> **定理（懸垂からの写像類の群構造）**
> 任意の基点付きCW複体 $A$ と基点付き空間 $Z$ について、$[\Sigma^r A,Z]_*$ は $r\ge1$ で群、$r\ge2$ で可換群となる。懸垂した基点付き写像による前合成は群準同型である。
<!-- formal-statement-end -->

見取り図：懸垂方向に区間を二分して二つの写像を連結します。二つの独立した区間方向がある場合は、四分割をどちらの順で読むかを比較します。

<!-- proof-start -->
### 証明

代表写像 $u,v:\Sigma A\to Z$ の積を区間方向の連結

$$
(u\cdot v)([a,t])=
\begin{cases}
u([a,2t])&t\le1/2,\\
v([a,2t-1])&t\ge1/2
\end{cases}
$$

で定めます。境目は両者とも基点であり、商の同一視を保ちます。代表元のホモトピーもこの二分割で連結できるので積は類の上で定まります。

三つの写像 $u,v,w$ の連結について、$\lambda\in I$ を変形の時刻として分割点を

$$
p_\lambda=(1+\lambda)/4,\qquad q_\lambda=(2+\lambda)/4
$$

と置きます。各区間でそれぞれ $u,v,w$ を評価する区間座標を $t/p_\lambda$、$(t-p_\lambda)/(q_\lambda-p_\lambda)$、$(t-q_\lambda)/(1-q_\lambda)$ とします。三つの分母は全時刻で正です。継ぎ目と両端は基点なので連続な基点固定ホモトピーとなり、$\lambda=0$ で $(u\cdot v)\cdot w$、$\lambda=1$ で $u\cdot(v\cdot w)$ です。

定値写像を右に連結した写像は $u([a,\min(2t,1)])$ です。区間座標 $\min(2t,1)$ と $t$ の線形補間は端点を固定するので $u$ に変形できます。

左に連結した写像も $u([a,\max(0,2t-1)])$ と表し、$t$ との線形補間を使えば $u$ になります。これで両側の単位元の性質が成立します。

逆元は $u\rho_A$ です。$u\cdot(u\rho_A)$ では区間座標が $b(t)=\min(2t,2-2t)$ となり、$u([a,(1-s)b(t)])$ で基点へ収縮します。逆順の積も座標 $1-b(t)$ を1へ変形すると定値になります。よって群です。

$r\ge2$ では最後の二つの懸垂座標を $t,s$ とし、各方向に連結を定めます。二つの積を $\cdot,\star$ とすると、四つの写像 $u,v,w,z$ に対し

$$
(u\cdot v)\star(w\cdot z)=(u\star w)\cdot(v\star z)
$$

が代表元の四領域で成立します。両方の単位元が定値 $e$ なので

$$
u\star v=(u\cdot e)\star(e\cdot v)=u\cdot v,
$$

$$
u\star v=(e\cdot u)\star(v\cdot e)=v\cdot u.
$$

二つの積は一致して可換です。最後の懸垂方向を保持する $\Sigma g$ で前合成することは、区間の再パラメータ化と可換なので積と単位元を保ちます。
<!-- proof-end -->

したがってPuppe列のうち $[\Sigma^r A,Z]_*$、$[\Sigma^r B,Z]_*$、$[\Sigma^r C_f,Z]_*$ が並ぶ部分は $r\ge1$ で群の列、$r\ge2$ では可換群の列です。ただし $q^*:[\Sigma A,Z]_*\to[C_f,Z]_*$ の終域は一般には集合です。また $\rho_A^*$ は逆元を取る操作であり、非可換群では一般に準同型ではありません。このため上の定理では反転を除いた列を選び、完全性が保たれることを別に証明しました。

写像錐と基点付きホモトピー同値な別の空間を使っても、制限写像との関係が保たれれば同じ完全性が得られます。そこで [ホモトピー同値](../../ATOP/ATOP2/index.md#def-atop2-homotopy-equivalence) の写像と逆向きの写像を基点固定で取ることに加え、$B$ からの写像がホモトピーまで一致する条件を課します。

<a id="def-htop7-homotopy-cofibration"></a>

<!-- formal-statement-start -->
> **定義（ホモトピー余ファイブレーション）**
> 基点付きCW複体間の胞体写像 $f:A\to B$ に対し、$A\xrightarrow{f}B\xrightarrow{g}C$ がホモトピー余ファイブレーションであるとは、基点付きホモトピー同値 $h:C_f\to C$ が存在して $hj\simeq g$（基点固定）となることである。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop7-homotopy-cofibration -->
**定義の確認**：$A=S^{n-1}$、$B=D^n$（$n\ge1$）、$f=i$ を境界包含、$g:D^n\to D^n/S^{n-1}$ を商とします。境界をCW部分複体に選べるので $f$ は胞体写像です。[包含の写像錐と商の比較](#thm-htop7-inclusion-cone) で構成した $h:C_i\to D^n/S^{n-1}$ は基点付きホモトピー同値であり、$D^n$ 上の制限がちょうど商写像なので $hj=g$ です。従って全条件を満たします。
<!-- definition-example-end -->

写像錐は一つの具体的模型です。ホモトピー余ファイブレーションでは、この模型を別のホモトピー同値な空間に置き換えても、$[-,Z]_*$ の完全性が保たれます。実際 $h^*$ はホモトピー逆の前合成を逆写像とする全単射で、$j^*h^*=g^*$ です。

## 6. 写像度から整数の剰余群を作る

球面 $S^n$ の基点付き自己写像 $f_m$ で [球面の写像度](../../ATOP/ATOP23/index.md#def-atop23-degree) が $m\in\mathbb Z$ のものを考えます。$n\ge2$ とします。

[高次の連結性](../HTOP6/index.md#def-htop6-connectivity) の意味で $(n-1)$ 連結とは、道連結で、次数 $1$ から $n-1$ までのホモトピー群が自明であることです。

以下の $\widetilde H_k(-;\mathbb Z)$ は [被約特異ホモロジー群](../../ATOP/ATOP17/index.md#def-atop17-reduced-homology) を表し、正次数では通常のホモロジー、道連結空間の0次では零です。

存在は [絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) から確認できます。[相対胞体の次元と相対群の消滅](../HTOP4/index.md#thm-htop4-relative-vanishing) を一点と一枚の $n$ 胞体からなる $S^n$ に適用すれば、$S^n$ は $(n-1)$ 連結です。

従って [絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) の写像は同型

$$
\pi_n(S^n)\cong H_n(S^n)=\mathbb Z
$$

であり、$m$ 倍の生成元を逆に移せば基点付き写像 $f_m$ を得ます。球面のホモロジーの生成元を $u_n$ とすれば、[Hurewicz準同型](../HTOP6/index.md#def-htop6-hurewicz-map) の定義で $H_n(f_m)(u_n)=mu_n$ となるので、写像度は $m$ です。このCW構造では基点が0胞体、残りが $n$ 胞体なので $f_m$ は胞体写像です。

<a id="thm-htop7-degree-cone"></a>

<!-- formal-statement-start -->
> **定理（次数写像の錐のホモロジー）**
> $n\ge2$、$m\in\mathbb Z$ とし、基点付き写像 $f_m:S^n\to S^n$ の写像度を $m$ とする。被約写像錐 $C_{f_m}$ の整数係数被約ホモロジーは

$$
\widetilde H_k(C_{f_m};\mathbb Z)=
\begin{cases}
\mathbb Z/m\mathbb Z& k=n,\\
\ker(m:\mathbb Z\to\mathbb Z)& k=n+1,\\
0& k\ne n,n+1.
\end{cases}
$$

> ここで $m=0$ のとき $\mathbb Z/0\mathbb Z=\mathbb Z$ とする。また $C_{f_m}$ は $(n-1)$ 連結で、$\pi_n(C_{f_m})\cong\mathbb Z/m\mathbb Z$ である。
<!-- formal-statement-end -->

見取り図：追加される錐の胞体は一枚だけです。その境界は球面へ写像度 $m$ で貼られます。従って鎖群の間に現れる境界準同型が整数の $m$ 倍になります。

<!-- proof-start -->
### 証明

$S^n$ は一点と $n$ 胞体 $e$ からなります。写像錐には錐方向の $(n+1)$ 胞体 $E$ が一枚追加されます。

その特性円板は $D^n\times I$ であり、側面 $\partial D^n\times I$ と上面 $D^n\times\{1\}$ は基点へ、底面は

$$
D^n\to D^n/\partial D^n\cong S^n
\xrightarrow{f_m}S^n
$$

で貼られます。

境界全体から $S^n$ への付着写像は、側面と上面を潰して底面の境界を一点にした球面を経由します。この潰す写像の写像度を $+1$ とする向きで $E$ を選びます。底面の内部の点の近傍では向きを保つ同相であり、その点の逆像は一つなので [局所度の加法性](../../ATOP/ATOP23/index.md#thm-atop23-local-sum) により次数は $+1$ です。

[写像度の基本性質](../../ATOP/ATOP23/index.md#thm-atop23-degree-properties) から合成の次数は $m$ です。

この有限CW複体の $n$ 次胞体は一枚だけであり、その基底を $e$、新しい $(n+1)$ 次胞体の基底を $E$ とします。

$d_k$ は [胞体境界](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) の次数 $k$ から $k-1$ への準同型です。[胞体境界の係数公式](../../ATOP/ATOP22/index.md#thm-atop22-incidence) に付着写像を代入すると

$$
d_{n+1}(E)=me.
$$

$n\ge2$ なので $n-1$ 次の胞体はなく $d_n=0$ です。基点の0次成分を除くと、非零の胞体鎖群は

$$
0\longrightarrow \mathbb ZE
\xrightarrow{d_{n+1}}\mathbb Ze\longrightarrow0.
$$

[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) から

$$
\widetilde H_n=\ker(d_n)/\operatorname{im}(d_{n+1})
=\mathbb Z/m\mathbb Z,
$$

$$
\widetilde H_{n+1}=\ker(d_{n+1})/\operatorname{im}(d_{n+2})
=\{x\in\mathbb Z:mx=0\}.
$$

他の正次数の鎖群は零で、空間は道連結なので被約0次群も零です。

さらに $C_{f_m}$ は基点から $n,n+1$ 次の胞体のみを付けたCW複体です。[相対胞体の次元と相対群の消滅](../HTOP4/index.md#thm-htop4-relative-vanishing) または [胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) により、$1\le k<n$ の球面写像は基点へ変形できます。従って $(n-1)$ 連結です。[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) の次数 $n$ の同型に今得たホモロジー群を入れると $\pi_n\cong\mathbb Z/m\mathbb Z$ です。
<!-- proof-end -->

この構成では、$m\ne0$ なら整数の $m$ 倍写像の核が零になるため、被約ホモロジーは次数 $n$ 以外では全て零になります。このような空間を一般の可換群について考えます。被約ホモロジーは [被約特異ホモロジー群](../../ATOP/ATOP17/index.md#def-atop17-reduced-homology) の意味であり、単連結性は道連結かつ基本群が自明であることです。

<a id="def-htop7-moore-space"></a>

<!-- formal-statement-start -->
> **定義（Moore空間）**
> 可換群 $G$ と整数 $n\ge2$ に対し、単連結CW複体 $M$ が $\widetilde H_n(M;\mathbb Z)\cong G$ を満たし、他の全次数の整数係数被約ホモロジーが零であるとき、本講では $M$ を $M(G,n)$ 型の Moore空間という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop7-moore-space -->
**定義の確認**：$n=2,\ m=3$ の写像錐では胞体境界が $3:\mathbb Z\to\mathbb Z$ です。[次数写像の錐のホモロジー](#thm-htop7-degree-cone) により $\widetilde H_2=\mathbb Z/3\mathbb Z$、$\widetilde H_3=\ker(3)=0$、残りの被約ホモロジーも零です。同じ定理の $(n-1)$ 連結性に $n=2$ を入れると道連結で $\pi_1=0$ です。従って単連結であり、Moore空間の全条件を満たします。
<!-- definition-example-end -->

一般に $|m|\ge2$ なら $C_{f_m}$ は $M(\mathbb Z/|m|\mathbb Z,n)$ の模型です。$m=\pm1$ の場合は全被約ホモロジーが零であり、単連結CW複体なので [単連結CW複体のホモロジー同値判定](../HTOP6/index.md#cor-htop6-homological-whitehead) を一点の包含に適用すれば可縮です。$m=0$ の場合には $n+1$ 次にも整数群が残るため、この錐は $M(\mathbb Z,n)$ の条件を満たしません。ホモロジーの計算は高次ホモトピー群全体を決定するわけではないことにも注意します。

## 7. 演習

### 演習 HTOP7-A1：延長条件を確認する

- Level: A

$X=I$、$A=\{0,1\}$、基点0、終域 $\mathbb R$ とする。$g(x)=2x$、$h(0,t)=0$、$h(1,t)=2-t$ を延長せよ。$h(1,0)=3$ に変更すると何が壊れるか。

<!-- solution-start -->
**詳細解答**

$H(x,t)=x(2-t)$ は積と差の連続関数です。$H(x,0)=2x=g(x)$、$H(0,t)=0$、$H(1,t)=2-t$ となるため [余ファイブレーション](#def-htop7-cofibration) の延長条件を満たします。変更後は $H(1,0)=g(1)=2$ と $H(1,0)=h(1,0)=3$ が同時に要求されます。初期値の両立条件が壊れ、余ファイブレーションであっても延長はできません。
<!-- solution-end -->

### 演習 HTOP7-A2：懸垂と錐の違い

- Level: A

$A=S^0=\{*,a\}$ とする。$CA$ と $\Sigma A$ を同相な身近な空間で表し、$A\to\{*\}$ の定値写像の写像錐を求めよ。

<!-- solution-start -->
**詳細解答**

[被約錐](#def-htop7-reduced-cone) では残った区間の終点だけが基点なので、$[a,t]\mapsto1-t$ により $I$ と同相です。[被約懸垂](#def-htop7-suspension) では両端を同じ点にするので $[a,t]\mapsto e^{2\pi it}$ により $S^1$ と同相です。どちらも連続全単射で、コンパクト空間からHausdorff空間への写像なので同相です。定値写像 $f:A\to\{*\}$ について [基点付き写像錐](#def-htop7-mapping-cone) の底面の全点を基点に貼る条件は $CA/A$ を作る条件です。従って $C_f\cong\Sigma A\cong S^1$ です。
<!-- solution-end -->

### 演習 HTOP7-A3：包含と商

- Level: A

$X=D^3$、$A=S^2$ の境界包含 $i$ に対して $C_i$ のホモトピー型を求めよ。基点は境界の0胞体とする。

<!-- solution-start -->
**詳細解答**

$D^3$ は境界のCW構造に3胞体を貼ったものとして扱え、$A$ はCW部分複体です。[包含の写像錐と商の比較](#thm-htop7-inclusion-cone) に $X=D^3,A=S^2$ を代入すると $C_i\simeq D^3/S^2$ です。

円板の内部は $\mathbb R^3$ と同相で、境界を一点にするとその一点コンパクト化になります。具体的には円板内部の半径 $r$ を $r/(1-r)$ に伸ばし、立体射影の逆で $S^3$ の一点を除く部分へ送ります。

$r\to1$ で除いた点へ収束するため境界をその一点に送って連続に延長でき、商からの全単射となります。コンパクト性とHausdorff性から同相です。従って $C_i\simeq S^3$ です。
<!-- solution-end -->

### 演習 HTOP7-A4：群になる項

- Level: A

任意の基点付きCW複体 $A,B$ とその間の胞体写像 $f$ について、$[C_f,Z]_*$、$[\Sigma A,Z]_*$、$[\Sigma^2 B,Z]_*$ のうち、本文の懸垂の構成で群・可換群と保証される項を区別せよ。

<!-- solution-start -->
**詳細解答**

[懸垂からの写像類の群構造](#thm-htop7-suspension-group) の懸垂回数 $r$ を比較します。$[C_f,Z]_*$ は $r=0$ であり、この定理では群の保証はありません。

$[\Sigma A,Z]_*$ は $r=1$ なので群ですが可換とは限りません。例えば $A=S^0$ なら $\Sigma A=S^1$ です。$Z=S^1\vee S^1$ への基点付き写像類はループの積を持ち、[花束の基本群](../../ATOP/ATOP8/index.md#thm-atop8-bouquet-group) によって二生成元の自由群です。異なる生成元 $x,y$ について $xy$ と $yx$ は異なる簡約語なので可換ではありません。

$[\Sigma^2 B,Z]_*$ は二方向の連結が可能で、交換則により可換群です。特定の空間で偶然群構造を持つことと、任意の入力に対し保証されることを区別します。
<!-- solution-end -->

### 演習 HTOP7-B1：錐への延長を構成する

- Level: B

$f:A\to B$ を基点付き胞体写像、$g:B\to\mathbb R$ を基点付き連続写像（終域の基点は0）とする。$g$ を $C_f$ 上の写像に延長せよ。一般の基点付き終域 $Z$ に対して、制限 $j^*:[C_f,Z]_*\to[B,Z]_*$ が全射になるための必要十分条件を述べよ。

<!-- solution-start -->
**詳細解答**

$L(a,t)=(1-t)g(f(a))$ と置きます。$L(a,0)=gf(a)$、$L(a,1)=0$、$L(*,t)=0$ です。従って [写像錐による完全性](#thm-htop7-cone-exact) の証明の貼り合わせを使って

$$
v(b)=g(b),\qquad v([a,t])=(1-t)g(f(a))
$$

と定められます。底面で二つの式が一致し、錐の基点の同一視も保つので連続です。$vj=g$ です。

一般の終域 $Z$ では、[写像錐による完全性](#thm-htop7-cone-exact) は

$$
\operatorname{im}j^*=(f^*)^{-1}(0)
$$

を与えます。従って全射の必要十分条件は全ての $[g]\in[B,Z]_*$ に対し $[gf]=0$ となることです。

例えば $f$ 自体が基点固定で零ホモトピックなら、その零ホモトピーに $g$ を合成すれば条件が成立します。

反対に $A=B=Z=S^1$、$f=\mathrm{id}$ では $f^*$ は恒等であり、恒等写像の類は零でありません（[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle)）。従って $j^*$ の像は定値写像の類だけで、全射ではありません。
<!-- solution-end -->

### 演習 HTOP7-B2：二重錐の符号

- Level: B

本文の $s:\Sigma A\to C_j$ について、$ps$ と $q_js$ の区間座標を求め、前者が恒等写像に、後者が $(\Sigma f)\rho_A$ にホモトピックであることを確かめよ。

<!-- solution-start -->
**詳細解答**

[二重写像錐の比較](#prop-htop7-second-cone) の $s$ の前半は $CB$、後半は $CA$ に入ります。$p$ は $CB$ を潰すので $ps([a,t])=[a,\max(0,2t-1)]$ です。$q_j$ は $C_f$ を潰すので $q_js([a,t])=[f(a),\max(0,1-2t)]$ です。

前者の区間座標を $\alpha_u(t)=(1-u)\max(0,2t-1)+ut$、後者を $\beta_u(t)=(1-u)\max(0,1-2t)+u(1-t)$ とします。$u\in I$ で値は $I$ にあり、$\alpha_u(0)=0,\alpha_u(1)=1$、$\beta_u(0)=1,\beta_u(1)=0$ です。基点の柱も全時刻で基点に移るので、この線形補間は商上で基点固定の連続ホモトピーを与えます。$u=1$ で前者は恒等、後者は $[a,t]\mapsto[f(a),1-t]$ です。
<!-- solution-end -->

### 演習 HTOP7-B3：写像錐の境界行列

- Level: B

$S^4$ の自己写像の写像度を $-6$ とする。その写像錐 $C$ の全ての被約整数ホモロジー群と $\pi_4(C)$ を求めよ。

<!-- solution-start -->
**詳細解答**

[次数写像の錐のホモロジー](#thm-htop7-degree-cone) の構成では $n=4,\ m=-6$ です。$C$ の非零の被約胞体鎖群は次数5と4に一つずつあります。第6節で付着写像の写像度が $-6$ となるよう選んだ胞体鎖群の生成元 $E,e$ を使います。従って

$$
d_5(xE)=-6xe
$$

であり、整数係数の座標 $x$ による境界の1行1列の行列は $(-6)$ です。従って

$$
d_5(x)=-6x,\qquad d_4=0.
$$

よって $\ker d_5=\{0\}$、$\operatorname{im}d_5=6\mathbb Z$ です。[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) により $\widetilde H_5=0$、$\widetilde H_4=\mathbb Z/6\mathbb Z$、それ以外は零です。$C$ は一点と4胞体からなる骨格に5胞体を次数 $-6$ の写像で貼っているので [相対胞体の次元と相対群の消滅](../HTOP4/index.md#thm-htop4-relative-vanishing) から3連結です。[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) の次数4の同型により $\pi_4(C)\cong\mathbb Z/6\mathbb Z$ です。負号は整数倍写像の像を変えません。
<!-- solution-end -->

### 演習 HTOP7-B4：懸垂方向の逆元

- Level: B

$u:\Sigma A\to Z$ を基点付き写像とする。$u\cdot (u\rho_A)$ の零ホモトピーを区間座標の式で構成せよ。$r=1$ の場合に $\rho_A^*$ を一般に群準同型と呼べない理由を示せ。

<!-- solution-start -->
**詳細解答**

[懸垂からの写像類の群構造](#thm-htop7-suspension-group) の積で、前半は $u([a,2t])$、後半は $u([a,2-2t])$ です。従って $b(t)=\min(2t,2-2t)$ とすれば

$$
H([a,t],s)=u([a,(1-s)b(t)])
$$

で零ホモトピーを構成できます。$b(0)=b(1)=0$、$0\le b\le1$ で、全時刻で基点を保ちます。$s=0$ で積、$s=1$ で定値です。従って $\rho_A^*$ は逆元を取る写像です。群で $(xy)^{-1}=y^{-1}x^{-1}$ なので、もし全ての $x,y$ に対し $(xy)^{-1}=x^{-1}y^{-1}$ なら逆元を取り直して $xy=yx$ が従います。非可換群では準同型になりません。
<!-- solution-end -->

### 演習 HTOP7-C1：三種類の次数を比較する

- Level: C

$n\ge2$、$m\in\{0,1,5\}$ とし、写像度 $m$ の自己写像 $f_m:S^n\to S^n$ の写像錐を $C_m$ とする。

(1) $C_m$ の $\widetilde H_n,\widetilde H_{n+1},\pi_n$ をそれぞれ求めよ。

(2) どれが可縮か、どれが $M(\mathbb Z/5\mathbb Z,n)$ 型かを示せ。

(3) $m=5$ について、任意の基点付き空間 $Z$ に対して $g:S^n\to Z$ の類が $C_5$ 上の写像の制限として表される必要十分条件を $\pi_n(Z)$ の演算で述べよ。

<!-- solution-start -->
**詳細解答**

(1) [次数写像の錐のホモロジー](#thm-htop7-degree-cone) により境界は $d_{n+1}(x)=mx$ で、$d_n=d_{n+2}=0$ です。$m=0$ のとき像は零、核は $\mathbb Z$ なので $\widetilde H_n=\mathbb Z,\ \widetilde H_{n+1}=\mathbb Z$。$m=1$ のとき像は全体、核は零なので両群は零です。$m=5$ のとき像は $5\mathbb Z$、核は零なので $\widetilde H_n=\mathbb Z/5\mathbb Z,\ \widetilde H_{n+1}=0$ です。いずれも $(n-1)$ 連結なので $\pi_n$ は対応する $\widetilde H_n$ と同型です。

(2) $C_1$ は単連結で全被約ホモロジーが零です。一点の包含に [単連結CW複体のホモロジー同値判定](../HTOP6/index.md#cor-htop6-homological-whitehead) を適用すれば可縮です。$C_0,C_5$ は正次数の非零ホモロジーを持つため [特異ホモロジーのホモトピー不変性](../../ATOP/ATOP17/index.md#thm-atop17-homotopy-invariance) により可縮ではありません。$C_5$ は単連結で、次数 $n$ のみに $\mathbb Z/5\mathbb Z$ があるため [Moore空間](#def-htop7-moore-space) の条件を満たします。

(3) [写像錐による完全性](#thm-htop7-cone-exact) によれば、$[g]$ が制限として表される条件は $[gf_5]=0$ です。

$S^n$ は $(n-1)$ 連結なので [絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) により $\pi_n(S^n)\cong\mathbb Z$、恒等写像が生成元です。[Hurewicz準同型](../HTOP6/index.md#def-htop6-hurewicz-map) は $[f_5]$ を球面の生成元の5倍へ移します。従って $[f_5]=5[\mathrm{id}]$ です。

[ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group) の連結に $g$ を後合成すれば $g_*$ は群準同型なので

$$
[gf_5]=g_*[f_5]=5g_*[\mathrm{id}]=5[g].
$$

従って必要十分条件は $5[g]=0$ です。これは $[g]=0$ より弱い条件であり、例えば $Z=C_5$ では $\pi_n(Z)\cong\mathbb Z/5\mathbb Z$ の全元がこの条件を満たします。
<!-- solution-end -->

## 8. 次講への接続

写像錐は、写像を零にするための空間を作ります。懸垂は球面の次元を一つ上げ、Puppe列はその操作を繰り返したときの写像類の完全性を与えます。次講では懸垂がホモトピー群をどの次数まで保つかを、Blakers–MasseyとFreudenthalの定理の連結性条件から調べます。本講の完全性は終域を固定して写像を前合成したものなので、そこから直ちに懸垂によるホモトピー群の同型を結論することはできません。

## 参考文献

- J. P. May, *A Concise Course in Algebraic Topology*, Chapter 6, Cofibrations.
- A. Hatcher, [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html), Chapter 4, §4.1（CW complexes）、§4.2（Hurewicz theorem）。
