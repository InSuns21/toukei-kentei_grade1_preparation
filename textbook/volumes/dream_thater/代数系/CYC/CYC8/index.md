# CYC8 変形による法錐とGysin写像の構成

曲線と曲面を交わらせるとき、交叉が予想より大きくなることがあります。例えば曲面上の曲線を自分自身と交わらせても、点の集合にはなりません。本講の題名の法錐は代数幾何の正規錐を指します。前講の[正則埋込みの正規錐と法束](../CYC7/index.md#thm-cyc7-normal-bundle)によって、部分スキームの近くの方向をベクトル束で記述できました。本講ではサイクルをその方向の空間へ移し、束のChow群を基底のChow群に戻します。

直接前提：[CYC4](../CYC4/index.md)、[CYC7](../CYC7/index.md)、[AG3-09](../../AG/AG3-09/index.md)。

以下は体 $k$ 上有限型の分離スキームとその間の $k$-射を扱います。$CH_d(X)$ は[有理同値で割ったChow群](../CYC1/index.md#def-cyc1-rational-equivalence)で、負次元では零です。$[V]$ は整閉部分スキームのサイクルまたはその類です。非被約スキームのサイクルには[基本サイクルの定義](../CYC3/index.md#def-cyc3-fundamental-cycle)に従って生成点の局所環の長さを係数に付けます。

## 1. 方程式を拡大して方向を取り出す

平面の原点を中心に、座標 $x,y$ を $x=tu,\ y=tv$ と置きます。$t\ne0$ なら $u=x/t,\ v=y/t$ なので元の平面と同じです。しかし $t=0$ では $x=y=0$ となり、$u,v$ は残ります。点を拡大した方向の平面を得たいのです。ここで $t=0$ を先に代入してから $x/t$ を考えるのではなく、分数を新しい環の生成元として扱います。

一般に、[閉部分スキームの商環表示](../../AG/AG3-03/index.md#prop-ag3-03-quotient-image)に従ってアフィン開上で

$$
X=\operatorname{Spec}A,\qquad Z=\operatorname{Spec}(A/I)
$$

とします。有限型の座標環 $A$ はNoether環なのでイデアル $I$ は有限生成です。

$t$ は独立変数であり、$A[t,t^{-1}]$ は $t$ の負の冪も許した多項式環です。$I/t$ はこの環の中の元 $a/t$（$a\in I$）全体を表し、環そのものを $t$ で割るという意味ではありません。

この分数を含む部分環を各アフィン開上で作り、重なりでは局所化によって同一視します。[スキームの貼り合わせ定理](../../AG/AG3-04/index.md#thm-ag3-04-gluing)を利用して、元の空間と法方向の空間をつなぐ一つの空間を作ります。

<a id="def-cyc8-deformation"></a>

<!-- formal-statement-start -->
> **定義（正規錐への変形空間）**
> 閉埋込み $Z\hookrightarrow X$ に対し、アフィン開上で次の部分環を用いる。

$$
R_I=A[t,I/t]\subset A[t,t^{-1}].
$$

> これは $A$、$t$ および全ての $a/t$（$a\in I$）が生成する環である。これらのスペクトルを貼り合わせた空間を $M_{Z/X}$ とする。変数 $t$ が定める射は $M_{Z/X}\to\mathbb A^1_k$ である。
<!-- formal-statement-end -->

貼り合わせの意味を確認します。基底の主開集合 $D(f)\subset X$ では、環とイデアルをそれぞれ $A_f$ と $IA_f$ に置き換えます。

$R_I$ を $f$ で局所化すると、分数生成元の積から

$$
(a/t) f^{-n}=(a/f^n)/t
$$

が得られます。逆に局所化後の全ての分数生成元はこの形です。従って

$$
(R_I)_f=A_f[t,IA_f/t].
$$

この同一視は二重の局所化の順序と無関係なので、[スキームの貼り合わせ](../../AG/AG3-04/index.md#thm-ag3-04-gluing)が適用できます。

有限個の $I$ の生成元と $t$ で有限型の代数になり、$X$ 上アフィンなので分離性も保たれます。

<!-- definition-example-start: def-cyc8-deformation -->
**定義の確認**。$A=k[x,y]$、$I=(x,y)$ では $u=x/t,\ v=y/t$ と置いて

$$
R_I=k[t,u,v],\qquad x=tu,\quad y=tv.
$$

右辺が生成する環は $x,y,t,x/t,y/t$ を全て含みます。逆に $t,u,v$ は左辺の元です。独立性は、単項式 $t^a u^b v^c$ が $t^{a-b-c}x^by^c$ に写り、異なる三つ組が異なるLaurent単項式になることから従います。したがって単なる全射でなく多項式環との同型です。射の座標は $t$ です。
<!-- definition-example-end -->

### 1.1 二つのファイバーを計算する

射 $M_{Z/X}\to\mathbb A^1_k$ の $t=a$ におけるファイバーは、環の側では

$$
R_I/(t-a)R_I
$$

です。これは [閉部分の基底変換](../../AG/AG3-05/index.md#prop-ag3-05-open-closed-change)で $k[t]\to k$（$t\mapsto a$）を使った商環です。

特に、特殊な値 $t=0$ で何が残るのかは、[イデアルの随伴次数環](../CYC7/index.md#def-cyc7-associated-graded)で記述できます。負の指数 $-n$ の係数が $I^n$ に属するという条件が重要です。

<a id="thm-cyc8-fibers"></a>

<!-- formal-statement-start -->
> **定理（変形空間の開部分と特殊ファイバー）**
> 閉埋込み $Z\hookrightarrow X$ に対する $M_{Z/X}$ で $t$ は非零因子である。$t\ne0$ の開部分と $t=0$ の閉部分は、それぞれ次のスキームに自然に同型である。

$$
M_{Z/X}|_{t\ne0}\simeq X\times\mathbb G_m,
\qquad
M_{Z/X}|_{t=0}\simeq C_{Z/X}.
$$

> ここで $\mathbb G_m=\operatorname{Spec}k[t,t^{-1}]$、$C_{Z/X}$ は[正規錐](../CYC7/index.md#def-cyc7-normal-cone)である。
<!-- formal-statement-end -->

### 証明の見取り図

$t$ を可逆にすると分数の制約が消えます。$t$ で割った商を取る場合には、各負次数の係数に一段深いイデアルの冪から来る関係が入ります。

<!-- proof-start -->
### 証明

$R_I$ はLaurent多項式環の部分環であり、そこで $t$ の乗法は可逆です。したがって $R_I$ 上でも単射です。

$t^{-1}$ を加えれば $A,t,t^{-1}$ が揃い、$a/t$ は既にこの環の元なので

$$
R_I[t^{-1}]=A[t,t^{-1}].
$$

次に $R_I$ の加群としての直和分解は

$$
R_I=\bigoplus_{j\in\mathbb Z} I^{\max(0,-j)}t^j,
\qquad I^0=A.
$$

実際、負次数 $-n$ の単項式は少なくとも $n$ 個の分数生成元を含むため係数が $I^n$ に属します。逆に $I^n$ の元は $n$ 個の $I$ の元の積の和として書けるので、$a t^{-n}$ は $R_I$ に属します。Laurent多項式の係数は一意です。

$tR_I$ の次数 $j$ の部分は $R_I$ の次数 $j-1$ の部分に $t$ を掛けたもので、係数は $I^{\max(0,1-j)}$ です。$j>0$ では両方の係数が $A$ なので商は零です。$j=-n\le0$ では係数の商は $I^n/I^{n+1}$ です。従って

$$
R_I/tR_I\simeq\bigoplus_{n\ge0}I^n/I^{n+1}.
$$

対応は $a t^{-n}\mapsto a+I^{n+1}$ です。積は $a b t^{-(n+m)}$ に対応し、右辺の随伴次数環の積と一致します。各対応は $A$ の局所化と可換なので大域的に貼り合わされます。
<!-- proof-end -->

平面の例では $k[t,u,v]/(t-a)=k[u,v]$ です。$a\ne0$ なら $x=au,\ y=av$ で元の座標に戻れます。$a=0$ では原点の法方向 $u,v$ が残ります。

さらに $t$ を非零多項式 $h(t)\in k[t]$ に置き換えてもLaurent多項式環上の乗法は単射です。最高次数の非零係数に $h$ の最高次係数（体の非零元）を掛ければ非零になるからです。従って $R_I$ は $k[t]$ 上ねじれなしで、主イデアル整域上のねじれなし加群の平坦性（[Stacks Project, Lemma 15.22.11](https://stacks.math.columbia.edu/tag/0AUW)）により変形は平坦です。

### 1.2 射影的な構成との関係

$B=A[t]$、$J=IB+(t)$ とします。中心を $Z\times\{0\}$ として、変形空間を射影的な構成から取り出せます。

新しい次数変数 $s$ を導入します。次数は $t$ ではなく $s$ に関するものです。イデアルの冪を $J^ns^n$ としてまとめた次数付き環をRees環と呼び、その [Proj](../../AG/AG3-09/index.md#def-ag3-09-proj-points) が中心 $J$ のブローアップです。

$D_+(ts)$ は斉次元 $ts$ が消えない標準開集合で、[次数零の局所化](../../AG/AG3-09/index.md#def-ag3-09-degree-zero-localization)によってその座標環を計算します。

<a id="prop-cyc8-blowup-chart"></a>

<!-- formal-statement-start -->
> **命題（ブローアップの変形チャート）**
> $X=\operatorname{Spec}A$、$Z=V(I)$ とする。$J=IA[t]+(t)$ とし、次の次数付き環から作る射影スキームを考える。

$$
S=\bigoplus_{n\ge0}J^n s^n\subset A[t,s].
$$

> $\operatorname{Proj}S$ の標準開集合 $D_+(ts)$ は $\operatorname{Spec}A[t,I/t]$ に同型である。
<!-- formal-statement-end -->

ブローアップの射影座標には $J$ の各生成元の比が現れ、$D_+(ts)$ はそのうち $t$ に対応する座標を選んだ開集合です。

<!-- proof-start -->
### 証明

[Projの標準開集合はアフィン](../../AG/AG3-09/index.md#thm-ag3-09-standard-open-affine)により、チャートの環は $S[(ts)^{-1}]_0$ です。次数零の分数は

$$
\frac{b s^n}{(ts)^n}=\frac b{t^n},
\qquad b\in J^n.
$$

イデアルの積を展開すると

$$
J^n=\sum_{i=0}^n t^{n-i}I^iB.
$$

従って $b=\sum_{i=0}^n t^{n-i}b_i$（$b_i\in I^iB$）と書けば

$$
\frac{b}{t^n}=\sum_{i=0}^n\frac{b_i}{t^i}.
$$

各 $b_i$ は $B$ の係数と $i$ 個の $I$ の元の積の和なので、各項は $B$ の元と $I/t$ の積の和です。

逆に $B$ は次数零にあり、$a s/(ts)=a/t$ も次数零にあります。$t$ は $B$ で非零因子なのでこれらの分数の同一視に余分な核はありません。従ってチャートの環は $R_I$ です。

$D_+(ts)$ の補閉部分は、$X\times\{0\}$ の $Z$ 外での逆像の閉包（狭義変換）です。

局所的に他のチャート $D_+(as)$（$a\in I$ の生成元）では、$w=t/a$ と置きます。チャート環は

$$
A[I/a][w]\subset A[a^{-1}][t]
$$

です。ここで $A[I/a]$ は局所化 $A[a^{-1}]$ 内の部分環です（$a$ が零因子でも局所化を使います）。

次数零の元は $b/a^n$（$b\in J^n$）であり、$J$ の生成元の比 $I/a$ と $t/a$ で生成されます。

Rees環は $A[t,s]$ の部分環なので、$as$ で局所化した後も

$$
S[(as)^{-1}]\hookrightarrow A[a^{-1}][t,s,s^{-1}]
$$

を得ます。その次数零部分の中で $t=aw$ と回収でき、$a$ は可逆なので $w$ は $A[a^{-1}]$ 上の独立変数です。

$w=0$ の商は $A[I/a]$ です。$a$ はこの環上で非零因子なので、$a\ne0$ はこの商でスキーム論的に稠密です。従ってこの商が狭義変換を与えます。

一方、$D_+(ts)$ にはこの閉包は現れません。局所化と両立するので、一般の $X$ でもブローアップから狭義変換を除いた開部分が得られます。
<!-- proof-end -->

原点の例ではブローアップの射影座標が $[x:y:t]$ の方向に対応し、最後の座標を1としたチャートが $(u,v,t)$ です。元の平面を $t=0$ で単純に切るだけでは得られない法方向が、このチャートに残ります。

## 2. サイクルを特殊ファイバーへ移す

$M=M_{Z/X}$、$C=C_{Z/X}$ と略記します。$j:X\times\mathbb G_m\hookrightarrow M$ は開埋込み、$e:C\hookrightarrow M$ は $t=0$ の閉埋込みです。特殊ファイバーは [変形空間のファイバーの定理](#thm-cyc8-fibers)により $t$ が非零因子で切り出す閉部分です。このように局所的に一つの非零因子で定義される閉部分スキームを有効Cartier因子と呼びます。ここでは大域方程式 $t$ を持つので、自明線束の切断 $t$ の零スキームです。

ここで必要なのは交叉の結果を $M$ 上でなく $C$ 上の類として保持することです。[有効Cartier因子との交叉の局所長表示](../CYC5/index.md#prop-cyc5-local-length)の係数を使いつつ、次の外部結果を利用します。

**外部入力（主因子の台上への交叉）**。[Stacks Project, Definition 42.29.1](https://stacks.math.columbia.edu/tag/02T8) と [Lemma 42.30.2](https://stacks.math.columbia.edu/tag/02TO) を $M$ 上の自明線束と切断 $t$ に適用します。有限型分離 $k$-スキーム上で非零因子 $t$ が切り出す $C$ に対して、準同型

$$
e^!:CH_{d+1}(M)\longrightarrow CH_d(C)
$$

が存在します。整閉部分 $W$ が $C$ に含まれなければ $[V(t)\cap W]_d$、含まれれば自明線束の第一Chern演算が零なので $0$ を返します。前者の係数は生成点での商環の長さです。

ここで $e^!$ の上付き $!$ はこの台上への交叉演算を表し、開部分への制限 $j^*$ とは別の演算です。この演算が有理同値を保つという点が外部入力であり、単に $e_*e^!$ が零であることからは導けません。次元関数は体上の超越次数を使用します。

次に、元のサイクルを $t\ne0$ の部分へ引き戻し、その類を変形空間全体に延ばしてから $e^!$ で切ります。

$p:X\times\mathbb G_m\to X$ を射影とすると、$p^*$ は [平坦pullback](../CYC3/index.md#thm-cyc3-pull-rational)（相対次元1）、$j^*$ は開部分への制限です。[Chow群の局所化完全列](../CYC4/index.md#thm-cyc4-localization)で $j^*$ が全射なので、延ばした類 $\beta$ を選べます。この操作を特殊化と呼び、選択によらないことを次の定理で証明します。

<a id="def-cyc8-specialization"></a>

<!-- formal-statement-start -->
> **定義（Chow群の特殊化写像）**
> 閉埋込み $Z\hookrightarrow X$ に対する変形空間で、$p:X\times\mathbb G_m\to X$ を射影とする。$\alpha\in CH_d(X)$ について、$j^*\beta=p^*\alpha$ となる $\beta\in CH_{d+1}(M)$ を選び、

$$
\sigma_{Z/X}(\alpha)=e^!\beta\in CH_d(C_{Z/X})
$$

> と定める。
<!-- formal-statement-end -->

<a id="thm-cyc8-specialization"></a>

<!-- formal-statement-start -->
> **定理（特殊化写像の代表元独立性）**
> 任意の閉埋込み $Z\hookrightarrow X$ と整数 $d$ に対し、上の構成は持ち上げの選択に依存せず、群準同型を与える。整閉部分スキーム $V\subset X$ の次元が $d$ のとき、$\sigma_{Z/X}([V])$ は $C_{(Z\times_X V)/V}$ の $d$ 次元基本サイクルを自然な閉埋込みで $C_{Z/X}$ に押し出した類である。
<!-- formal-statement-end -->

### 証明の見取り図

持ち上げの存在と差は局所化完全列で制御できます。差は全て特殊ファイバー上にあり、その成分は $e^!$ で零になります。また整サイクルの場合は開部分での積の閉包を直接計算できます。

<!-- proof-start -->
### 証明

射影 $p$ は相対次元1の平坦射なので[平坦pullbackと有理同値](../CYC3/index.md#thm-cyc3-pull-rational)により $p^*$ が定義されます。[Chow群の局所化完全列](../CYC4/index.md#thm-cyc4-localization)を閉部分 $C$ と補開部分に適用すると

$$
CH_{d+1}(C)\xrightarrow{e_*}CH_{d+1}(M)
\xrightarrow{j^*}CH_{d+1}(X\times\mathbb G_m)\to0.
$$

従って持ち上げ $\beta$ が存在します。二つの持ち上げ $\beta,\beta'$ について

$$
j^*(\beta-\beta')=p^*\alpha-p^*\alpha=0.
$$

完全性から $\gamma\in CH_{d+1}(C)$ が存在して $\beta-\beta'=e_*\gamma$ と書けます。$e_*\gamma$ の代表は $C$ 内の整閉部分の和であり、外部入力の包含される場合の規則から $e^!e_*\gamma=0$ です。ゆえに $e^!\beta=e^!\beta'$ です。加法については $\beta_1+\beta_2$ が $\alpha_1+\alpha_2$ の持ち上げになるので、$e^!$ の加法性から従います。

整閉部分 $V$ をアフィン開上で $A/K$ と書き、$I_V=(I+K)/K$ とします。環の写像

$$
A[t,I/t]\twoheadrightarrow
(A/K)[t,I_V/t]
$$

は生成元の像が右辺の全生成元を含むので全射です。右辺は $(A/K)[t,t^{-1}]$ に含まれる整域で、$t$ は非零です。そのスペクトルは $M$ の閉部分で、$t\ne0$ の部分が $V\times\mathbb G_m$ です。非零元 $t$ の主開集合は整スキームで稠密なので、この閉部分が求める被約閉包です。次元は $d+1$ です。

[変形空間の開部分と特殊ファイバー](#thm-cyc8-fibers)を $V$ と $I_V$ に適用します。閉包を $t=0$ で切った環は

$$
\operatorname{gr}_{I_V}(A/K)
$$

です。$t$ の非零性により、特殊ファイバーの空でない成分は次元 $d$（主イデアル定理と有限型整 $k$-スキームの次元公式）です。

環の写像を $t$ で割ると全射が保たれ、正規錐間の閉埋込みが得られます。外部入力の交叉係数はこのファイバーの基本サイクルの係数です。以上は局所化と可換であり、所望の式が得られます。
<!-- proof-end -->

<!-- definition-example-start: def-cyc8-specialization -->
**定義の確認**。平面の原点の変形 $x=tu,\ y=tv$ で、曲線 $V=V(y-x^2)$ を取ります。$t\ne0$ では

$$
tv-t^2u^2=0
\quad\Longleftrightarrow\quad
v=tu^2
$$

です。この方程式で定まる環は

$$
k[t,u,v]/(v-tu^2)\simeq k[t,u]
$$

で整域なので、$t\ne0$ は稠密です。従って閉包の方程式は $v-tu^2=0$ です。

閉包を $W$ と書くと

$$
j^*[W]=[V\times\mathbb G_m]=p^*[V]
$$

なので、その類を持ち上げ $\beta$ として選べます。特殊ファイバーは $v=0$、環は $k[u]$ で、生成点の局所環は体 $k(u)$ です。

長さは1なので、$e^![W]$ は法方向の直線 $[V(v)]$ の類です。ここで $[V]$ の $V$ は元の曲線、$V(v)$ は方程式 $v=0$ の零スキームを表します。

ただし [アフィン空間のChow群](../CYC4/index.md#cor-cyc4-affine-chow)により $CH_1(\mathbb A^2)=0$ なので、そのChow類は零です。サイクルの形とその有理同値類は区別します。
<!-- definition-example-end -->

## 3. 任意の基底変換を伴う引き戻し

[正則埋込み](../CYC7/index.md#def-cyc7-regular-immersion) $i:Z\hookrightarrow X$ の長さを $r$ とします。別のスキーム $Y$ から $X$ への射 $f:Y\to X$ を取り、[ファイバー積による引き戻し](../../AG/AG3-05/index.md#def-ag3-05-base-change)を作ります。

$$
T=Z\times_XY.
$$

$T\hookrightarrow Y$ が正則であるとは限りません。例えば $Y=Z$、$f=i$ なら $T=Y$ となり、引き戻した方程式は全て零です。それでも元の長さ $r$ だけサイクルの次元を下げたいのです。

[正則埋込みの正規錐と法束](../CYC7/index.md#thm-cyc7-normal-bundle)により $N=N_{Z/X}$ は階数 $r$ の束です。$T$ から $Z$ への射に沿った束の引き戻しを

$$
E=N|_T=N\times_ZT,\qquad q:E\to T
$$

と書きます。これは $T$ が $Z$ の部分スキームであるという意味の制限ではありません。まず $T$ の正規錐が $E$ の中に入ることを確かめます。

<a id="prop-cyc8-cone-embedding"></a>

<!-- formal-statement-start -->
> **命題（基底変換後の正規錐の埋込み）**
> $i:Z\hookrightarrow X$ を長さ $r$ の正則埋込み、$f:Y\to X$ を射、$T=Z\times_XY$ とする。$E$ を $N_{Z/X}$ の $T$ への引き戻しとすると、自然な閉埋込み

$$
h:C_{T/Y}\hookrightarrow E
$$

> が存在する。
<!-- formal-statement-end -->

### 証明の見取り図

引き戻した方程式は関係が増えることがあります。座標環の側では、元の法方向の自由な変数から新しい関係を課した商環への全射になります。

<!-- proof-start -->
### 証明

アフィン局所で $f^\#:A\to B$ を $f$ に対応する環準同型、$I\subset A$ を $Z$ のイデアルとします。$J=IB$ は $f^\#(I)$ の生成する $B$ のイデアルです。

[閉部分の基底変換](../../AG/AG3-05/index.md#prop-ag3-05-open-closed-change)から $T=\operatorname{Spec}(B/J)$ です。各 $n\ge0$ で

$$
(I^n/I^{n+1})\otimes_{A/I}B/J
\longrightarrow J^n/J^{n+1}
$$

を $(a+I^{n+1})\otimes(b+J)\mapsto f^\#(a)b+J^{n+1}$ と定めます。$I^{n+1}$ や $J$ の元による代表の変更は $J^{n+1}$ に入るため良定義です。テンソル積の釣り合い関係も乗法の結合性から保たれます。$J^n=I^nB$ なので全射です。積は両辺で次数を足すので、これらを合わせると次数付き環の全射になります。

[正則列の随伴次数環](../CYC7/index.md#thm-cyc7-regular-graded)によって左辺の直和は、局所的に $B/J$ 上の $r$ 変数多項式環です。[正則埋込みの正規錐と法束](../CYC7/index.md#thm-cyc7-normal-bundle)と基底変換のテンソル積表示によって、これは $E$ の座標環です。右辺は $C_{T/Y}$ の座標環です。全射は閉埋込みを与え、構成が $I$ の生成列によらず局所化と可換なので貼り合わされます。
<!-- proof-end -->

例えば $Z$ を平面の原点、$Y=Z$ とすると $B=k$、$J=0$ です。左辺は $k[u,v]$、右辺は $k$ で、全射は $u,v\mapsto0$ です。従って正規錐は引き戻された平面の零点に入ります。

任意の $Y$ に対する交叉では、特殊化 $\sigma_{T/Y}$ で正規錐へ移し、閉埋込み $h$ で階数 $r$ の束 $E$ へ送ります。

最後に [Chow群のホモトピー不変性](../CYC4/index.md#thm-cyc4-homotopy)による平坦pullback $q^*$ の逆で束から基底に戻します。この3段階を合わせた演算を定義します。

<a id="def-cyc8-refined-gysin"></a>

<!-- formal-statement-start -->
> **定義（refined Gysin写像）**
> $i:Z\hookrightarrow X$ を長さ $r$ の正則埋込み、$f:Y\to X$ を射とし、$T=Z\times_XY$、$E=N_{Z/X}|_T$ とする。$h:C_{T/Y}\hookrightarrow E$ を[基底変換後の正規錐の埋込み](#prop-cyc8-cone-embedding)、$q:E\to T$ を束の射影とする。次の合成を定める。

$$
i_f^!:CH_d(Y)\longrightarrow CH_{d-r}(T),
$$

$$
i_f^!=(q^*)^{-1}\circ h_*\circ\sigma_{T/Y}.
$$

> $f=\operatorname{id}_X$ の場合は $i^!$ と略す。
<!-- formal-statement-end -->

ここで $\sigma_{T/Y}$ は[特殊化写像の代表元独立性](#thm-cyc8-specialization)により準同型です。$h$ は閉埋込みなので固有であり、[固有pushforwardと有理同値](../CYC3/index.md#thm-cyc3-push-rational)が使えます。階数 $r$ の束には[Chow群のホモトピー不変性](../CYC4/index.md#thm-cyc4-homotopy)を $d-r$ 次に適用でき、

$$
q^*:CH_{d-r}(T)\xrightarrow{\simeq}CH_d(E)
$$

を得ます。この逆写像があることが最後の段階の根拠です。特殊化と押し出しは次元 $d$ のまま、逆写像だけが次元を $r$ 下げます。$T$ 自身の余次元を機械的に代入してはいけません。

<!-- definition-example-start: def-cyc8-refined-gysin -->
**定義の確認**。原点 $i:\operatorname{Spec}k\hookrightarrow\mathbb A^2$ のイデアルは $(x,y)$ です。[正則列の定義](../CYC7/index.md#def-cyc7-regular-sequence)に照らすと、商は $k$ で非零、$x$ は $k[x,y]$ 上で非零因子です。次に $y$ は $k[x,y]/(x)=k[y]$ 上で非零因子です。よって [正則埋込み](../CYC7/index.md#def-cyc7-regular-immersion)の長さは2です。

$Y=X=\mathbb A^2$ とし $[X]$ を入力にします。閉包は変形空間全体で、特殊ファイバーは被約平面 $E=\mathbb A^2$ です。

$h$ は恒等写像であり、束の平坦pullback は

$$
q^*[\operatorname{Spec}k]=[\mathbb A^2]
$$

です。よって $i^![X]=[\operatorname{Spec}k]$ となります。入力の次元は2、出力は0です。

一方 $Y=Z$ とすると $T=Z$、$C_{T/Y}=Z$ で、$h$ は平面への原点の包含です。特殊化は点を点に送りますが、その押し出しは $CH_0(\mathbb A^2)=0$ に入るため、逆写像の結果は $CH_{-2}(Z)=0$ です。元の正則埋込みの長さ2が保持されています。
<!-- definition-example-end -->

## 4. 零切断を自身と交わらせる

$L$ を $X$ 上の線束、$p:L\to X$ をその全空間の射影、$s:X\hookrightarrow L$ を零切断とします。

局所的に束の座標を $v$ とすると、零切断のイデアルは $(v)$ です。任意の基底環上で $v$ は多項式環の非零因子なので長さ1の正則埋込みです。

法束を確認します。二つの局所基底が $e_j=g_{ij}e_i$ と変換するとき、同じ束の点の座標は

$$
v_i e_i=v_j e_j,\qquad v_i=g_{ij}v_j
$$

を満たします。余法層 $(v_i)/(v_i^2)$ の生成元もこの式で変換します。その双対である法束のベクトルは元の束の基底と同じ変換則を持ちます。従って [正則埋込みの正規錐と法束](../CYC7/index.md#thm-cyc7-normal-bundle)の同一視で法束は $L$ です。

<a id="prop-cyc8-line-self-intersection"></a>

<!-- formal-statement-start -->
> **命題（線束の零切断の自己交叉）**
> 有限型分離 $k$-スキーム $X$ 上の線束 $L$ の零切断を $s$ とする。任意の $\alpha\in CH_d(X)$ について

$$
s^!s_*\alpha=c_1(L)\alpha\in CH_{d-1}(X).
$$
<!-- formal-statement-end -->

### 証明の見取り図

零切断上のサイクルは変形しても零方向に留まります。束の中でその零方向の類を、線束の切断の零点として計算します。

<!-- proof-start -->
### 証明

整閉部分 $V\subset X$ を入力とします。$s(V)$ 上に零切断のイデアルを制限すると零イデアルになります。従ってその随伴次数環は次数0の $\mathcal O_V$ だけです。[特殊化写像の代表元独立性](#thm-cyc8-specialization)の整サイクルの場合の式から、特殊化して法束へ押し出したサイクルは $V$ の零切断です。

法束を $L$ と同一視したので

$$
s^!s_*[V]=(p^*)^{-1}s_*[V].
$$

$p^*L$ 上には点 $(x,v)$ で値 $v\in L_x$ を取る切断があります。これを $p^{-1}(V)$ に制限すると、局所自明化で切断の方程式は束座標 $v=0$ です。

$p^{-1}(V)$ は局所的に整域上の多項式環で、零切断の生成点での局所環は $k(V)[v]_{(v)}$、切断の方程式 $v=0$ による商は体 $k(V)$ なので長さは1です。[有効Cartier因子との交叉の局所長表示](../CYC5/index.md#prop-cyc5-local-length)により、零点のサイクルは $s_*[V]$ です。

[ChowのChern類の作用](../CYC6/index.md#def-cyc6-chow-chern)の階数1の場合は線束との交叉演算そのものです。従って

$$
s_*[V]=c_1(p^*L)p^*[V].
$$

[ChowのChern演算と平坦pullback](../CYC6/index.md#prop-cyc6-chern-naturality)を相対次元1の $p$ に適用すると、右辺は $p^*(c_1(L)[V])$ です。$p^*$ は[ホモトピー不変性](../CYC4/index.md#thm-cyc4-homotopy)により同型なので逆を適用します。整サイクルは群を生成し全ての演算がChow群上で加法的なので、任意の $\alpha$ について成立します。
<!-- proof-end -->

例えば $X=\mathbb P^1$、$L=\mathcal O(2)$ とします。座標切断を二乗すると零点は一つの $k$ 有理点 $P$ に長さ2で現れます。

[有効Cartier因子との交叉の局所長表示](../CYC5/index.md#prop-cyc5-local-length)により $c_1(L)[X]=2[P]$ です。従って

$$
s^!s_*[X]=2[P].
$$

自明束なら非零定数切断の因子が零なので零です。$\mathcal O(-1)$ なら $\mathcal O(1)$ の座標切断の双対を有理切断に選びます。局所係数が $z$ から $z^{-1}$ に変わって位数は $-1$ となるため、[線束との交叉演算](../CYC5/index.md#def-cyc5-line-intersection)により $-[P]$ です。単なる集合の交叉では負の係数を説明できません。

一般階数での自己交叉公式は最高次Chern演算 $c_r$ を用います（Fulton, *Intersection Theory*, 2nd ed., §6.3）。本節では線束の場合を構成から証明しました。次講では滑らかなスキームの対角を使い、外積を取ってから次元を下げる交叉積を構成します。

## 5. 演習

### A1. 座標部分空間の変形

$A=k[x,y,z]$、$I=(x,y)$ とする。変形空間の環と $t=a$ のファイバー（$a\in k$）を求めよ。

- Level: A
- ID: CYC8-A1

<!-- solution-start -->
### 詳細解答

[変形空間の定義](#def-cyc8-deformation)から $u=x/t,v=y/t$ を導入すると、生成元 $x,y,z,t,u,v$ は $x=tu,y=tv$ により $t,u,v,z$ で表せます。ここではファイバーの値 $a$ と区別するため、単項式の指数を $m,b,c,d\ge0$ とします。

$$
t^m u^b v^c z^d\longmapsto t^{m-b-c}x^by^cz^d.
$$

右辺の指数の組から $b,c,d$、次いで $m$ が一意に復元できるので独立です。環は $k[t,u,v,z]$ です。

$t=a$ で商を取ると $k[u,v,z]$ です。$a\ne0$ では $x=au,y=av$ で元の空間と同型、$a=0$ では $z$ 軸を基底とし $u,v$ をファイバー座標とする階数2の束です。
<!-- solution-end -->

### A2. イデアルの冪と特殊ファイバー

$A=k[x]$、$I=(x^2)$ とする。変形環の表示と特殊ファイバーの環を求めよ。

- Level: A
- ID: CYC8-A2

<!-- solution-start -->
### 詳細解答

$u=x^2/t$ とすると $tu=x^2$ です。環の候補は $k[t,x,u]/(tu-x^2)$ です。

各単項式を関係式で簡約して $x$ の指数を0または1にすると、次の単項式が残ります。その像は

$$
t^a x^\epsilon u^b\longmapsto t^{a-b}x^{2b+\epsilon},
\qquad \epsilon=0,1.
$$

$x$ の指数から $b,\epsilon$、$t$ の指数から $a$ が一意に決まるので独立です。従って候補は実際の環です。

$t=0$ を課すと $k[x,u]/(x^2)$ です。これは $k[x]/(x^2)$ 上の自由な一変数多項式環であり、非被約な基底上の階数1の束です。[特殊ファイバーの定理](#thm-cyc8-fibers)とも一致します。
<!-- solution-end -->

### A3. ブローアップのチャート

$A=k[x]$、$J=(x,t)\subset k[x,t]$ とする。$D_+(ts)$ の次数零の環を求め、$D_+(xs)$ では狭義変換の方程式が何になるか示せ。

- Level: A
- ID: CYC8-A3

<!-- solution-start -->
### 詳細解答

[ブローアップの変形チャート](#prop-cyc8-blowup-chart)で次数零の生成元は $x,t,xs/(ts)$ です。$u=x/t$ と書けば $x=tu$ で、$t,u$ の単項式の像は $t^{a-b}x^b$ だから独立です。環は $k[t,u]$ です。

他方 $D_+(xs)$ の生成元は $x,t,ts/(xs)$ です。$w=t/x$ とすれば $t=xw$ です。単項式の像は

$$
x^m w^n\longmapsto x^{m-n}t^n
$$

であり、指数から $m,n$ を復元できるので環は $k[x,w]$ です。

$x\ne0$ 上の $t=0$ は $w=0$ となり、その閉包は $V(w)$ です。実際、商 $k[x]$ の $x\ne0$ は稠密です。従って狭義変換を除く操作はこのチャートでは $w$ を可逆にすることです。
<!-- solution-end -->

### A4. 次元を追跡する

長さ3の正則埋込み $i:Z\hookrightarrow X$ と射 $f:Y\to X$ に対し、$CH_5(Y)$ と $CH_2(Y)$ の入力はそれぞれどの群へ写るか。途中の群も書け。

- Level: A
- ID: CYC8-A4

<!-- solution-start -->
### 詳細解答

[refined Gysin写像の定義](#def-cyc8-refined-gysin)で $r=3$ です。第一の入力では

$$
CH_5(Y)\to CH_5(C_{T/Y})\to CH_5(E)
\to CH_2(T).
$$

最後は [ホモトピー不変性](../CYC4/index.md#thm-cyc4-homotopy)による $q^*:CH_2(T)\simeq CH_5(E)$ の逆です。第二の入力は

$$
CH_2(Y)\to CH_2(C_{T/Y})\to CH_2(E)
\to CH_{-1}(T)=0.
$$

束の階数3だけ次元が下がり、第二の出力は必ず零です。
<!-- solution-end -->

### B1. 特殊化の重複度

平面の原点に関する変形で $V=V(y^2-x^3)$ を取る。閉包と特殊ファイバーのサイクルを求め、Chow類との違いを述べよ。

- Level: B
- ID: CYC8-B1

<!-- solution-start -->
### 詳細解答

$x=tu,y=tv$ を代入すると

$$
t^2(v^2-tu^3)=0
$$

です。$t\ne0$ では $v^2-tu^3=0$ が方程式です。

$t\ne0$ 上での方程式を全空間に延ばすには、$t$ の冪で消える余分な成分がないことを確認します。環 $k[t,u,v]/(v^2-tu^3)$ は $k[t,u]$ 上で $1,v$ を基底とする自由加群です（$v$ に関するモニック二次式での割り算）。従って $t$ による乗法は単射で、$t$ を可逆にしてから戻しても核が増えません。これが開部分の閉包の環です。

開部分は元の曲線の積で整です。実際、$y^2-x^3$ の商は $k[x]$ 上の基底 $1,y$ の元を

$$
x=z^2,\qquad y=z^3
$$

に代入すれば、偶数冪と3以上の奇数冪が重ならないため $k[z]$ に単射します。

特殊ファイバーの環は $k[u,v]/(v^2)$ です。唯一の既約成分 $v=0$ の生成点では $k(u)[v]/(v^2)$ となり、濾過 $0\subset(v)\subset k(u)[v]/(v^2)$ の各商は $k(u)$ です。長さは2なのでサイクルは $2[V(v)]$ です。[特殊化写像の代表元独立性](#thm-cyc8-specialization)からこれが特殊化の代表です。しかし $CH_1(\mathbb A^2)=0$（[アフィン空間のChow群](../CYC4/index.md#cor-cyc4-affine-chow)）なので類は零です。
<!-- solution-end -->

### B2. 二つの持ち上げ

$\alpha\in CH_d(X)$ の持ち上げ $\beta,\beta'$ があり、$\beta-\beta'$ が特殊ファイバー上の $(d+1)$ 次元整閉部分 $W$ の類の押し出しであるとする。両者の特殊化が等しい理由を示し、なぜ $e_*e^!=0$ だけでは十分でないか説明せよ。

- Level: B
- ID: CYC8-B2

<!-- solution-start -->
### 詳細解答

[特殊化写像の定義](#def-cyc8-specialization)で差を取ると $e^!(\beta-\beta')=e^!e_*[W]$ です。$W\subset C$ では切断 $t$ は零ですが、台上への交叉の規則では自明線束の第一Chern演算を作用させます。自明線束はどこでも非零な切断を持つので因子は零です。従って $e^!e_*[W]=0$ が $CH_d(C)$ 自体で成立します。

$e_*e^!=0$ だけなら $e^!$ の像が $e_*$ の核に入ることしか言えません。[局所化完全列](../CYC4/index.md#thm-cyc4-localization)は $e_*$ の単射性を主張していないため、核の元が零だと結論できません。
<!-- solution-end -->

### B3. 引き戻しで変わる正則列の長さ

$i$ を $\mathbb A^2$ の原点の包含とし、$f:Y=\operatorname{Spec}k[z]\to\mathbb A^2$ を $x=z^2,y=0$ で定める。$T$、$C_{T/Y}$ の環と $E$ への写像を求め、$i_f^![Y]$ を計算せよ。

- Level: B
- ID: CYC8-B3

<!-- solution-start -->
### 詳細解答

引き戻したイデアルは $J=(z^2,0)=(z^2)$ です。$T=\operatorname{Spec}D$、$D=k[z]/(z^2)$ となります。$z^2$ は整域で非零因子なので $T\hookrightarrow Y$ 自体は長さ1の正則埋込みです。元の長さ2とは違います。

[正則列の随伴次数環](../CYC7/index.md#thm-cyc7-regular-graded)から $\operatorname{gr}_J k[z]=D[w]$ で $w$ は $z^2+J^2$ に対応します。元の法束は階数2の自明束なので $E=\operatorname{Spec}D[u,v]$ です。[基底変換後の正規錐の埋込み](#prop-cyc8-cone-embedding)は環の全射 $D[u,v]\to D[w]$、$u\mapsto w,v\mapsto0$ に対応します。

[refined Gysin写像](#def-cyc8-refined-gysin)の出力は $CH_{1-2}(T)=0$ なので $i_f^![Y]=0$ です。

[特殊化写像の代表元独立性](#thm-cyc8-specialization)から、特殊化の代表は $C_{T/Y}$ の基本サイクルです。$D[w]=k[z,w]/(z^2)$ の唯一の既約成分の生成点では局所環は $k(w)[z]/(z^2)$ です。$(z)$ と商の双方が $k(w)$ なので長さは2です。

従って代表は被約直線の2倍ですが、その押し出しは [ホモトピー不変性](../CYC4/index.md#thm-cyc4-homotopy)により

$$
CH_1(E)\simeq CH_{-1}(T)=0
$$

で消えます。
<!-- solution-end -->

### C1. 零切断と非横断な多重度

$X=\mathbb P^1_k$、$L=\mathcal O(3)$ とし、$s:X\hookrightarrow L$ を零切断とする。$s^!s_*[X]$ を求めよ。また $L$ の切断が一つの $k$ 有理点 $P$ に位数3の零点を持つとき、そのグラフ $G\subset L$ の類に対する $s^![G]$ を変形の特殊ファイバーから直接求め、両者を比較せよ。

- Level: C
- ID: CYC8-C1

<!-- solution-start -->
### 詳細解答

[線束の零切断の自己交叉](#prop-cyc8-line-self-intersection)により $s^!s_*[X]=c_1(L)[X]$ です。座標切断の三乗は局所座標 $z$ で $z^3$ となり、その零点での商 $k[z]_{(z)}/(z^3)$ の長さは3です。従って[有効Cartier因子との交叉の局所長表示](../CYC5/index.md#prop-cyc5-local-length)により $s^!s_*[X]=3[P]$ です。

次に $G$ を整スキーム $X$ と同一視して、零切断のイデアルを引き戻します。$P$ 以外では切断が非零なのでイデアルは単位イデアルです。

$P$ の近傍では局所束座標 $v$ についてグラフの式は $v=z^3$ です。変形空間では $v=tu$ なので、グラフの閉包の候補は

$$
tu-z^3=0
$$

で記述されます。商環 $k[t,u,z]/(z^3-tu)$ は $k[t,u]$ 上で $1,z,z^2$ を基底とする自由加群であり、$t$ の乗法は単射です。よって $t\ne0$ で得た方程式の閉包には余分な成分が入りません。

$t=0$ で $k[u,z]/(z^3)$ が得られます。台は $P$ 上の法方向のアフィン直線 $F$ で、生成点の局所環は $k(u)[z]/(z^3)$ です。その長さは3なので特殊化のサイクルは $3[F]$ です。

[refined Gysin写像](#def-cyc8-refined-gysin)ではここで

$$
Y=L,\qquad f=\operatorname{id}_L,\qquad T=X,\qquad E=N_{X/L}\simeq L
$$

なので $h$ は恒等写像です。束射影 $p:L\to X$ の [平坦pullback](../CYC3/index.md#def-cyc3-pull)は、被約なファイバー $F$ の基本サイクル $p^*[P]=[F]$ です。[ホモトピー不変性](../CYC4/index.md#thm-cyc4-homotopy)による逆を適用すると

$$
s^![G]=(p^*)^{-1}(3[F])=3[P].
$$

グラフの場合は交点の局所長が法方向のサイクルの係数になり、自己交叉の場合は線束の第一Chern演算として同じ類が得られました。
<!-- solution-end -->

## 6. まとめ

- $A[t,I/t]$ の $t\ne0$ 部分は元の空間の積、$t=0$ 部分は随伴次数環のスペクトル。
- 局所化完全列で持ち上げ、主因子の台上への交叉で特殊化する。差は特殊ファイバーに載り、そこでの自明線束の作用は零。
- 基底変換後の正規錐を元の法束の引き戻しへ埋め、束の平坦pullbackの逆で次元を下げる。
- 線束の零切断の自己交叉は第一Chern演算で与えられる。

参考：W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, §5.1–5.2, §6.1, §6.3。台上への因子交叉の有理同値との両立性は Stacks Project, §42.29–42.30 を入力とし、変形の環・ファイバー、特殊化の持ち上げ独立性、基底変換の全射、線束の自己交叉を本文で論証しました。
