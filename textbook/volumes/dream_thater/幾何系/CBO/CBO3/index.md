# CBO3 単連結h-cobordismの相対鎖複体・acyclic性

## 1. ハンドルの個数から境界行列へ

前講の [一回のハンドル付着の相対ホモロジー](../CBO2/index.md#prop-cbo2-one-handle-homology) では、指数 $k$ のハンドル一個が次数 $k$ に整数の生成元一個を作りました。しかし指数2と3の[幾何的相殺対](../../MORS/MORS11/index.md#def-mors11-cancelling-pair)を付けた積では、入口に対する相対ホモロジーはすべて零です。個数を数えるだけでは、この違いを説明できません。

今回は低指数から順にハンドルを付ける分解が与えられたとき、前の層に向かう整数行列を作り、相対ホモロジーを計算します。係数は全て整数です。以下、$H_q(X,A)$ は [整数係数の相対特異ホモロジー](../../ATOP/ATOP18/index.md#def-atop18-relative-homology) $H_q(X,A;\mathbb Z)$ の略記とします。ハンドルを指数順に配置する幾何的操作とは区別し、同じ指数のハンドルが互いに交わらない付着面で直前の層に付く分解を入力とします。

## 2. 三つの空間の間で境界を取る

[相対特異鎖群](../../ATOP/ATOP18/index.md#def-atop18-relative-chain) では部分空間に入る鎖を零とみなしました。三つの空間が入れ子になる場合、どの段階までを零とみなすかを変えられます。例えば $A\subset B\subset X$ とすると、$X$ で作った鎖の境界が $B$ に入っていても、$A$ ではまだ零でないことがあります。この境界の類を一つ下の次数へ送るのが接続写像です。

[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) と同じ意味で、完全とは各群で入ってくる写像の像が出ていく写像の核に一致することです。

<a id="lem-cbo3-triple-exact"></a>

<!-- formal-statement-start -->
> **補題（三つ組の相対ホモロジー完全列）**
> 空間の包含 $A\subset B\subset X$ に対して、次の列が完全である。

$$
\cdots\to H_q(B,A)\xrightarrow{i}H_q(X,A)
\xrightarrow{j}H_q(X,B)
\xrightarrow{\delta}H_{q-1}(B,A)\to\cdots .
$$

> $i$ は包含、$j$ は商から誘導され、接続写像 $\delta$ は相対サイクルの代表鎖の境界を取る。負次数の群は零とする。
<!-- formal-statement-end -->

見取り図：[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) と同じく、代表鎖を持ち上げて境界を取ります。ただし今回は全ての鎖を最初から $A$ の鎖で割っています。

<!-- proof-start -->
### 証明

[特異鎖群](../../ATOP/ATOP16/index.md#def-atop16-singular-chains) を、後で定義するハンドル鎖群 $C_k$ と区別するため $S_q$ と記します。$q$ は鎖の次数、$\partial$ は [特異境界作用素](../../ATOP/ATOP16/index.md#def-atop16-singular-boundary) です。包含で同一視した部分群について

$$
S_q(A)\subset S_q(B)\subset S_q(X)
$$

です。従って商群の列

$$
0\to S_q(B)/S_q(A)\to S_q(X)/S_q(A)
\to S_q(X)/S_q(B)\to0
$$

は完全です。最初の写像は単射、次の写像は全射であり、その核はちょうど $B$ に含まれる鎖の類です。境界は各部分群を保つため、これは鎖の列でもあります。

$H_q(X,B)$ の元を代表する鎖 $z$ は $\partial z\in S_{q-1}(B)$ を満たします。

$\delta[z]=[\partial z]$ と置きます。

[特異鎖の二重境界の消滅](../../ATOP/ATOP16/index.md#thm-atop16-singular-boundary-square) により $\partial(\partial z)=0$ なので右辺はサイクルです。ここで左の $[z]$ は $(X,B)$ の相対ホモロジー類、右の $[\partial z]$ は $(B,A)$ の相対ホモロジー類です。

別の代表は $z+\partial u+b$ の形であり、$b\in S_q(B)$ です。

境界の差は $\partial b$ となるため、$H_{q-1}(B,A)$ の同じ元を表します。

$H_q(X,A)$ で $j[z]=0$ なら、$z=\partial u+b$ と書けます。

$\partial z$ は $A$ に入るので $\partial b=\partial z$ も $A$ に入り、$[b]\in H_q(B,A)$ が $[z]$ の原像になります。

逆に $B$ の鎖は $X$ を $B$ で割れば零なので、$\ker j=\operatorname{im}i$ です。

$H_q(X,B)$ で $\delta[z]=0$ なら、$\partial z=\partial b+a$ と書けます。

ここで $b\in S_q(B)$、$a\in S_{q-1}(A)$ です。

すると $\partial(z-b)=a$ なので $z-b$ は $(X,A)$ の相対サイクルであり、$j[z-b]=[z]$ です。

逆に $(X,A)$ のサイクルの境界は $A$ にあるので接続で零になります。

よって $\ker\delta=\operatorname{im}j$ です。

最後に $[b]\in H_{q-1}(B,A)$ が包含で零なら、$b=\partial z+a$ と書けます。

ここで $z\in S_q(X)$、$a\in S_{q-1}(A)$ です。

$\partial z=b-a$ は $B$ の鎖なので $\delta[z]=[b]$ となります。

逆に接続から来た類は $X$ では境界なので零です。

従って $\ker i=\operatorname{im}\delta$ です。

零次では負次数を零とし、同じ代表鎖の論証が成立します。
<!-- proof-end -->

例えば入口を $A$、指数2を付けた空間を $B$、指数3も付けた空間を $X$ とすると、$H_3(X,B)$ の生成元の境界を $H_2(B,A)$ で読むことができます。

両方が整数群なら、この操作はある整数を掛ける写像です。

## 3. 指数ごとの層を作る

$W$ をコンパクトな滑らかな $d$ 次元 [コボルディズム](../CBO1/index.md#def-cbo1-oriented-cobordism) とし、入口を $M$、出口を $N$ とします。[ハンドル](../../MORS/MORS8/index.md#def-mors8-handle) の指数 $k$ は芯円板 $D^k\times\{0\}$ の次元です。

[相対ハンドル分解](../CBO2/index.md#def-cbo2-relative-handle-decomposition) が指数順に与えられているとします。

$F_{-1}$ を入口カラー（入口から内側への積領域）とし、$F_k$ を指数 $k$ 以下を付け終えた部分とします。指数 $k$ の各付着面は $F_{k-1}$ の境界内にあり、互いに交わらないものとします。角の丸めは前講と同じく入口を固定する付着模型の同一視を通じて扱います。

出口カラーは最後の層に吸収せず、$F_d$ から $W$ へ付け加えるものとします。

指数 $k$ の個数を $h_k$ とします。

<a id="prop-cbo3-layer-groups"></a>

<!-- formal-statement-start -->
> **命題（ハンドル層の相対群）**
> コンパクトな滑らかな $d$ 次元多様体 $F_{k-1}$ の境界に、指数 $k$ のハンドル $h_k$ 個を互いに交わらない付着面で付けた空間を $F_k$ とする。
> 各ハンドルの芯に向きを選ぶと、相対群は

$$
H_q(F_k,F_{k-1})\cong
\begin{cases}
\mathbb Z^{h_k}&q=k,\\
0&q\ne k
\end{cases}
$$

> であり、次数 $k$ の基底は各芯円板の相対類で与えられる。$0\le k\le d$ とする。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$E_0=F_{k-1}$ とし、同じ層のハンドルを一個ずつ付けた段階を $E_j$ とします。

帰納的に $H_q(E_{j-1},E_0)$ が次数 $k$ 以外で零であり、次数 $k$ で最初の $j-1$ 個の芯の類を基底に持つと仮定します。

$j=1$ の出発点では $H_q(E_0,E_0)=0$ です。

[一回のハンドル付着の相対ホモロジー](../CBO2/index.md#prop-cbo2-one-handle-homology) より $H_q(E_j,E_{j-1})$ は次数 $k$ で整数群、それ以外で零です。

[三つ組の相対ホモロジー完全列](#lem-cbo3-triple-exact) を $(E_j,E_{j-1},E_0)$ に使うと、$q\ne k$ では両端が零の列

$$
H_q(E_{j-1},E_0)\to H_q(E_j,E_0)\to H_q(E_j,E_{j-1})
$$

が得られ、中央も零です。次数 $k$ では前後の群の消滅から

$$
0\to H_k(E_{j-1},E_0)\to H_k(E_j,E_0)
\to\mathbb Z\to0
$$

となります。新しい芯の境界はもともとの $E_0$ にあります。従って芯の相対類 $e_j$ は中央の群に属し、右の整数群の生成元に写ります。

中央の任意の元 $x$ が右で $m$ に写るなら、$x-me_j$ は左の群の像です。

左の群は帰納仮定により最初の $j-1$ 個の芯で生成されます。

また芯の一次結合が零なら、右に送って $e_j$ の係数が零と分かり、左の単射性から残りの係数も零です。

よって $j$ 個の芯が基底になります。

これを $j=h_k$ まで繰り返します。

$h_k=0$ の場合は同じ空間の対なので全群が零です。
<!-- proof-end -->

## 4. 相対ハンドル鎖複体

[胞体鎖群と胞体境界](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) の考え方を、入口を零とした層へ移します。新しい芯から境界を取り、直前の層よりさらに古い部分を無視します。具体的には [三つ組の相対ホモロジー完全列](#lem-cbo3-triple-exact) の接続で芯の境界を古い層全体の相対類にし、さらに商で一つ前の指数の成分だけを読みます。

<a id="def-cbo3-handle-chain"></a>

<!-- formal-statement-start -->
> **定義（相対ハンドル鎖群と境界）**
> コンパクトな滑らかなコボルディズム $W$ の入口カラーを $F_{-1}$ とする。指数順の有限相対ハンドル分解で各層の付着面は互いに交わらないとし、指数 $k$ 以下の付着後を $F_k$ とする。鎖群を次のように定める。

$$
C_k=H_k(F_k,F_{k-1};\mathbb Z).
$$

> 次数 $k\ge1$ の境界 $d_k$ を次の合成とする。

$$
C_k\xrightarrow{\delta_k}H_{k-1}(F_{k-1},F_{-1})
\xrightarrow{j_{k-1}}C_{k-1}.
$$

> $\delta_k$ は三つ組 $F_{-1}\subset F_{k-1}\subset F_k$ の接続である。$j_{k-1}$ は第二項を $F_{k-2}$ へ広げる商誘導写像である。
> $d_0=0$ とし、範囲外の鎖群は零とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo3-handle-chain -->
**定義の確認**：入口カラーの外に0ハンドルを一個付け、続いてその成分から入口の成分へ1ハンドルを付けます。新しい0ハンドルの中心を $v$、入口側の付着点を $w$ とします。

1ハンドルの芯 $e$ は新しい0ハンドルの境界にある付着点 $u$ から $w$ へ向けます。

[ハンドル層の相対群](#prop-cbo3-layer-groups) により $C_0=\mathbb Z v$、$C_1=\mathbb Z e$ です。

[三つ組の相対ホモロジー完全列](#lem-cbo3-triple-exact) の接続で、芯の特異境界 $\partial e=w-u$ を取り出します。$w$ は入口カラーにあるため相対鎖で零です。

中心 $v$ から付着点 $u$ への道 $\gamma$ は0ハンドル内にあり、$\partial\gamma=u-v$ です。従って $[u]=[v]$ が $H_0(F_0,F_{-1})$ で成立し、

$$
\delta_1[e]=[w-u]=-[v]
$$

となります。

次に $j_0$ は第二項がもともと $F_{-1}$ なので恒等写像です。これで $C_0$ へ送ると

$$
d_1(e)=-v,\qquad d_0(v)=0
$$

となります。従って $d_0d_1(e)=0$ も成り立ちます。入口の成分をもう一個の生成元として数えないのが相対鎖の要点です。
<!-- definition-example-end -->

[ハンドル層の相対群](#prop-cbo3-layer-groups) により、次数 $k$ の芯の類を $e^{(k)}_\alpha$（$1\le\alpha\le h_k$）、直前の層の芯の類を $e^{(k-1)}_\beta$（$1\le\beta\le h_{k-1}$）と書くと、それぞれ整数基底になります。境界の展開

$$
d_k e^{(k)}_\alpha=\sum_{\beta=1}^{h_{k-1}}m_{\beta\alpha}e^{(k-1)}_\beta
$$

から整数行列 $D_k=(m_{\beta\alpha})$ が得られます。行は終域、列は始域なのでサイズは $h_{k-1}\times h_k$ です。鎖 $c=\sum_\alpha z_\alpha e^{(k)}_\alpha$ に準同型 $d_k$ を作用させると、

$$
d_k c=\sum_{\beta=1}^{h_{k-1}}
\left(\sum_{\alpha=1}^{h_k}m_{\beta\alpha}z_\alpha\right)e^{(k-1)}_\beta.
$$

従って係数の列ベクトルを $z$ とすれば、境界の係数は $D_kz$ です。核を調べるには $D_kz=0$ の整数解を求め、像を調べるには $D_k$ の列の整数一次結合全体を求めます。この行列の幾何的な交叉による読み方は後の講義で扱います。

[相対特異鎖群](../../ATOP/ATOP18/index.md#def-atop18-relative-chain) と同じく、連続する境界の合成が零であれば鎖複体になります。そのとき一つ上の境界の像は現在の境界の核に含まれ、両者の商が鎖のホモロジー群です。次にハンドル鎖でもこの条件が成り立ち、入口に対する相対特異ホモロジーと一致することを示します。

<a id="thm-cbo3-handle-homology"></a>

<!-- formal-statement-start -->
> **定理（相対ハンドル鎖のホモロジー比較）**
> コンパクトな滑らかなコボルディズム $W:M\rightsquigarrow N$ が入口カラーからの指数順の有限相対ハンドル分解を持つとする。各指数の付着面は互いに交わらないとする。
> 相対ハンドル鎖群と境界は $d_kd_{k+1}=0$ を満たす。全ての非負次数で

$$
\ker d_k/\operatorname{im}d_{k+1}\cong H_k(W,M;\mathbb Z)
$$

> が成立する。
<!-- formal-statement-end -->

見取り図：指数 $k$ の層までで $k$ 次のサイクルが作られ、次の層でその一部が境界になります。それより高い層は $k$ 次群を変えません。[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) の証明を入口付きの層に適用し直します。

<!-- proof-start -->
### 証明

$G_q^m=H_q(F_m,F_{-1})$ と記します。下付き $q$ はホモロジー次数、上付き $m$ は層の指数（べき乗ではありません）です。

$m>d$ では $F_m=F_d$ と置き、対応する相対群と鎖群は零として写像を延長します。

[三つ組の相対ホモロジー完全列](#lem-cbo3-triple-exact) を $F_{-1}\subset F_{k-1}\subset F_k$ に適用すると、$k\ge1$ で商 $j_k:G_k^k\to C_k$ の後の接続 $\delta_k:C_k\to G_{k-1}^{k-1}$ は零です。

$$
\delta_k j_k=0,\qquad
d_kd_{k+1}=j_{k-1}\delta_k j_k\delta_{k+1}=0.
$$

$k=0$ では $d_0=0$ から成立します。

まず $q>m$ なら $G_q^m=0$ を示します。$m=-1$ では同じ空間の対なので全群が零です。帰納段階では [ハンドル層の相対群](#prop-cbo3-layer-groups) と三つ組の列

$$
G_q^{m-1}\to G_q^m\to H_q(F_m,F_{m-1})
$$

の両端が零です。従って中央も零となります。

次に $j_k:G_k^k\to C_k$ は、その前の群 $G_k^{k-1}=0$ より単射です。

その像は完全性から $\ker\delta_k$ です。

$k\ge1$ なら $j_{k-1}:G_{k-1}^{k-1}\to C_{k-1}$ も同じ理由（$G_{k-1}^{k-2}=0$）で単射なので

$$
\ker d_k=\ker\delta_k=j_k(G_k^k).
$$

$k=0$ では $j_0$ は恒等であり、$d_0=0$ なので同じ最後の等式が成立します。

次の層に進む三つ組の列は

$$
C_{k+1}\xrightarrow{\delta_{k+1}}
G_k^k\longrightarrow G_k^{k+1}\longrightarrow0
$$

です。右端が零なのは $H_k(F_{k+1},F_k)=0$ によります。中央の写像は全射で核は $\operatorname{im}\delta_{k+1}$ です。単射 $j_k$ で移すと、$j_k\delta_{k+1}=d_{k+1}$ から

$$
G_k^{k+1}\cong G_k^k/\operatorname{im}\delta_{k+1}
\cong \ker d_k/\operatorname{im}d_{k+1}.
$$

$m\ge k+2$ では層の $k+1$ 次と $k$ 次の相対群がともに零なので、[三つ組の相対ホモロジー完全列](#lem-cbo3-triple-exact) は

$$
0\to G_k^{m-1}\to G_k^m\to0
$$

となり、中央の写像は同型です。従って $k<d$ なら有限段の最後まで進めば $G_k^d$ が鎖のホモロジーと同型です。$k=d$ では $F_{d+1}=F_d$、$C_{d+1}=0$ と置いたので $G_d^{d+1}=G_d^d$ であり、同じ結論になります。

$k>d$ の場合は鎖群も $G_k^d$ も零です。

出口カラーを根元に縮める変形は $F_{-1}$ を固定するので、$H_k(F_d,F_{-1})\to H_k(W,F_{-1})$ は同型です。これは [プリズム恒等式](../../ATOP/ATOP17/index.md#thm-atop17-prism-identity) が部分空間を保つホモトピーでは商鎖にも降りるためです。

入口カラーは入口 $M$ へ区間方向に縮められます。商鎖に降りる [プリズム恒等式](../../ATOP/ATOP17/index.md#thm-atop17-prism-identity) により $H_q(F_{-1},M)\cong H_q(M,M)=0$ です。[三つ組の相対ホモロジー完全列](#lem-cbo3-triple-exact) を $M\subset F_{-1}\subset W$ に適用した列の

$$
0\to H_k(W,M)\to H_k(W,F_{-1})\to0
$$

から最後の同型が得られます。
<!-- proof-end -->

## 5. 全てのサイクルが境界になるとは

[相対ハンドル鎖のホモロジー比較](#thm-cbo3-handle-homology) に現れた商 $\ker d_k/\operatorname{im}d_{k+1}$ を、幾何的な由来を問わず整数係数の鎖複体について調べます。鎖複体のホモロジーが全次数で零になる状態を非輪状（acyclic）と呼びます。ここでは零次も含めます。つまり閉じた鎖が存在しても、それが一つ上の次数の境界として書けるなら障害は残りません。

<a id="def-cbo3-acyclic"></a>

<!-- formal-statement-start -->
> **定義（非輪状性）**
> 整数係数の鎖複体 $(C_k,d_k)$ が全次数で次を満たすとき、非輪状であるという。

$$
\ker d_k=\operatorname{im}d_{k+1}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo3-acyclic -->
**定義の確認**：$C_3=C_2=\mathbb Z$、それ以外は零で、$d_3(t)=-t$ とします。$d_2,d_4$ は零写像です。ここでは整数群の基底 $1$ を選んでおり、境界の係数は $-1$ です。まず $d_2d_3=d_3d_4=0$ なので鎖複体の条件を満たします。

次数3では $\ker d_3=0$ と $\operatorname{im}d_4=0$ が一致します。次数2では $\ker d_2=\mathbb Z$ で、$d_3(-m)=m$ なので像も整数群全体です。他の次数は鎖群が零です。境界の合成は零であり、全次数で定義を満たします。
<!-- definition-example-end -->

一方、同じ個数で $d_3$ を2倍写像にすると、次数3の核は零でも、次数2のホモロジーは $\mathbb Z/2\mathbb Z$ になります。実数係数で2を割れるという理由で整数係数でも消えるとは考えられません。

入口包含のホモトピー同値を回復するためには、入口と全体が道連結で基本群が自明（単連結）であり、CW複体のホモトピー型を持つことを仮定します。これらは前講の [境界包含と相対ホモロジーの判定](../CBO2/index.md#prop-cbo2-relative-homology-criterion) で使った条件です。

<a id="cor-cbo3-acyclic-criterion"></a>

<!-- formal-statement-start -->
> **系（単連結性と相対ハンドル鎖の判定）**
> コンパクトな滑らかなコボルディズム $W:M\rightsquigarrow N$ と入口からの指数順の有限相対ハンドル分解を取る。各指数の付着面は互いに交わらないとする。
> $M\to W$ がホモトピー同値なら、その相対ハンドル鎖複体は非輪状である。
>
> 逆に $M,W$ が空でない単連結なCW複体のホモトピー型を持つと仮定する。このとき相対ハンドル鎖複体が非輪状なら $M\to W$ はホモトピー同値である。出口からも同じ仮定で判定でき、両包含が同値なら h-cobordism となる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

包含がホモトピー同値なら [境界包含と相対ホモロジーの判定](../CBO2/index.md#prop-cbo2-relative-homology-criterion) により全ての $H_k(W,M)$ は零です。[相対ハンドル鎖のホモロジー比較](#thm-cbo3-handle-homology) に代入すると $\ker d_k/\operatorname{im}d_{k+1}=0$ となり、両部分群は一致します。

逆に非輪状なら比較定理から全相対群が零です。[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の

$$
0\to H_q(M)\xrightarrow{i_*}H_q(W)\to0
$$

により全次数で $i_*$ は単射かつ全射です。

$i:M\to W$ を入口包含とします。仮定により CW 模型 $K_M,K_W$ とホモトピー同値 $e_M:K_M\to M$、$r_W:W\to K_W$ を選べます。

両模型は単連結な空間とホモトピー同値なので単連結です。合成 $f=r_W\circ i\circ e_M$ の誘導写像は

$$
H_q(f)=H_q(r_W)\circ i_*\circ H_q(e_M)
$$

であり、三つとも同型なので全次数で同型です。

[単連結CW複体のホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead) により合成はホモトピー同値です。

$e_M,r_W$ のホモトピー逆写像をそれぞれ $\bar e_M:M\to K_M$、$\bar r_W:K_W\to W$ とすれば、$\bar r_W\circ f\circ\bar e_M$ は $i$ とホモトピックです。これはホモトピー同値の合成なので $i$ もホモトピー同値です。

出口についても入口を $N$ と読み替えて同じ論証を適用します。[h-cobordism の定義](../CBO2/index.md#def-cbo2-h-cobordism) は両包含の同値を要求するので、二つの判定が必要です。
<!-- proof-end -->

前講の非単連結CW対の反例（[境界包含と相対ホモロジーの判定](../CBO2/index.md#prop-cbo2-relative-homology-criterion) の直後）では、新しい1胞体と2胞体の相対境界が $-1$ 倍となっても基本群上の全射性が失敗しました。単連結性はこの情報の欠落を補うために使われます。

## 6. 三つの次数を使った整数計算

二項だけではなく、隣り合う境界がどのように助け合うかを見ます。抽象的な自由整数鎖として

$$
0\to\mathbb Z\xrightarrow{d_3}\mathbb Z^2
\xrightarrow{d_2}\mathbb Z\to0
$$

を取り、右端を次数1とします。境界行列を

$$
D_3=\begin{pmatrix}2\\-3\end{pmatrix},
\qquad D_2=\begin{pmatrix}3&2\end{pmatrix}
$$

とします。$D_2D_3=6-6=0$ なので鎖複体です。$D_3t=0$ なら $2t=0$ より $t=0$ です。中央では

$$
3x+2y=0\ \Longrightarrow\ x=2s,\quad y=-3s
\quad(s\in\mathbb Z).
$$

実際、$3x$ が偶数なので $x$ は偶数、代入して $y=-3s$ です。

この核は $D_3$ の像そのものです。

最後に $D_2(1,-1)=1$ なので $D_2$ は全射です。

全次数で非輪状性が成立します。

$D_3$ だけを二倍にすると、合成は依然零ですが中央の像は $\mathbb Z(4,-6)$ に変わります。核は同じ $\mathbb Z(2,-3)$ なので、中央のホモロジーが $\mathbb Z/2\mathbb Z$ になります。整数格子の像を調べる必要があります。この例は鎖複体の計算模型であり、任意の整数行列がハンドル分解として実現されるとは主張していません。

## 7. 演習

<a id="ex-cbo3-a01"></a>
### CBO3-A01 鎖群の台帳
- Level: A

六次元の指数順の分解で、指数2が3個、指数3が5個、指数4が2個、他の指数は零とする。非零の鎖群と、$D_3,D_4$ のサイズを求めよ。

<!-- solution-start -->
**詳細解答**

[ハンドル層の相対群](#prop-cbo3-layer-groups) に各個数を代入する。

$$
C_2=\mathbb Z^3,\qquad C_3=\mathbb Z^5,\qquad C_4=\mathbb Z^2.
$$

境界は次数を一つ下げ、行が終域、列が始域である。

従って $D_3$ は $3\times5$、$D_4$ は $5\times2$。

合成の行列は $3\times2$ の零行列である。
<!-- solution-end -->

<a id="ex-cbo3-a02"></a>
### CBO3-A02 端点の向き
- Level: A

入口カラーの外に0ハンドル一個を付け、その中心側へ入口から1ハンドルの芯を向ける。相対境界を求め、その鎖複体が非輪状か判定せよ。他のハンドルはないとする。

<!-- solution-start -->
**詳細解答**

[相対ハンドル鎖群と境界](#def-cbo3-handle-chain) により芯の終点から始点を引き、入口の鎖は零にする。

新しい0ハンドルの類を $v$ とすると、芯 $e$ の境界は $v$ である。

従って $d_1:\mathbb Z e\to\mathbb Z v$ は1倍写像である。

核が零、像が全体なので $H_1=0$、$H_0=0$。

他の鎖群は零であり、[非輪状性](#def-cbo3-acyclic) が成立する。
<!-- solution-end -->

<a id="ex-cbo3-a03"></a>
### CBO3-A03 二項の整数係数
- Level: A

次数4から3への境界が整数 $m$ 倍で、両鎖群は整数群、他は零とする。$m=0,1,-3$ それぞれのホモロジーを求めよ。

<!-- solution-start -->
**詳細解答**

次数4は $m$ 倍写像の核、次数3は整数群をその像で割った群である。

$m=0$ では核も次数3の商も整数群である。$m=1$ では核は零、像は整数群全体なので両群が零となる。

$m=-3$ では $-3t=0$ より核は零、像は $3\mathbb Z$ である。

従って $H_4=0$、$H_3=\mathbb Z/3\mathbb Z$。

他の次数は全て零である。
<!-- solution-end -->

<a id="ex-cbo3-a04"></a>
### CBO3-A04 合成が零か
- Level: A

次数3から2への行列が列 $(1,2)^{\mathsf T}$、次数2から1への行列が行 $(2,-1)$ のとき、鎖複体の条件を確認せよ。後者を $(2,1)$ に変えるとどうなるか。

<!-- solution-start -->
**詳細解答**

二つの行列を順に掛けると

$$
\begin{pmatrix}2&-1\end{pmatrix}
\begin{pmatrix}1\\2\end{pmatrix}=2-2=0.
$$

他の境界を零とすれば連続する境界の合成は全て零である。変更後は

$$
\begin{pmatrix}2&1\end{pmatrix}
\begin{pmatrix}1\\2\end{pmatrix}=4
$$

で零でない。上の境界の像が下の境界の核に入らず、ホモロジーの商群を作れない。
<!-- solution-end -->

<a id="ex-cbo3-b01"></a>
### CBO3-B01 完全列で境界を読む
- Level: B

$A\subset B\subset X$ とし、$H_q(B,A)$ は次数2だけで整数群、$H_q(X,B)$ は次数3だけで整数群とする。接続が4倍のとき $H_q(X,A)$ を全次数で求めよ。

<!-- solution-start -->
**詳細解答**

[三つ組の相対ホモロジー完全列](#lem-cbo3-triple-exact) の非零部分は

$$
0\to H_3(X,A)\to\mathbb Z
\xrightarrow{\times4}\mathbb Z\to H_2(X,A)\to0.
$$

4倍の核は零なので $H_3(X,A)=0$。

右の整数群から $H_2(X,A)$ への全射の核は $4\mathbb Z$ なので $H_2(X,A)=\mathbb Z/4\mathbb Z$。

他の次数では $H_q(B,A)$ と $H_q(X,B)$ がともに零なので $H_q(X,A)=0$ である。
<!-- solution-end -->

<a id="ex-cbo3-b02"></a>
### CBO3-B02 三項の鎖の検算
- Level: B

次数3、2、1の鎖群が順に $\mathbb Z,\mathbb Z^2,\mathbb Z$ で、行列が

$$
D_3=\begin{pmatrix}3\\5\end{pmatrix},
\qquad D_2=\begin{pmatrix}5&-3\end{pmatrix}
$$

のとき、非輪状であることを示せ。

<!-- solution-start -->
**詳細解答**

合成は $15-15=0$ なので鎖複体である。

$D_3t=0$ なら $3t=0$ より $t=0$ である。

中央の核の条件は $5x=3y$。

3と5は互いに素なので $x=3s$ と書け、代入して $y=5s$ となる。

$$
\ker D_2=\{(3s,5s)^{\mathsf T}:s\in\mathbb Z\}
=\operatorname{im}D_3.
$$

最後に $D_2(2,3)^{\mathsf T}=10-9=1$ なので全射である。次数3、2、1で核と像が一致し、他の次数は零群なので [非輪状性](#def-cbo3-acyclic) が成立する。
<!-- solution-end -->

<a id="ex-cbo3-b03"></a>
### CBO3-B03 単連結性をどこで使うか
- Level: B

指数順の有限分解を持つコボルディズムで、各指数の付着面は互いに交わらず、入口と全体が空でない単連結CW型を持つとする。相対鎖群は次数3、2だけが整数群で境界は $-1$ 倍とする。入口包含について何が言えるか。出口も同値と即断できるか。

<!-- solution-start -->
**詳細解答**

$-1$ 倍写像は核が零、像が整数群全体なので相対鎖は非輪状である。[相対ハンドル鎖のホモロジー比較](#thm-cbo3-handle-homology) により全ての入口に対する相対群は零である。

[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) で包含の誘導写像は全次数で同型になる。ここまでには単連結性を使わない。次に [単連結性と相対ハンドル鎖の判定](#cor-cbo3-acyclic-criterion) の逆向きを適用し、入口包含がホモトピー同値と結論する。出口についてはこの入口側の計算だけで判定の仮定を確認したことにはならない。出口側の相対群・単連結性などを別途確認するか、それらを導く別の定理が必要である。
<!-- solution-end -->

<a id="ex-cbo3-b04"></a>
### CBO3-B04 芯の向きを反転する
- Level: B

第6節の三項複体で次数2の第一基底だけを負に取り直す。新しい境界行列を求め、非輪状性が変わらないことを確かめよ。

<!-- solution-start -->
**詳細解答**

次数2の旧基底を $(e_1,e_2)$、新基底を $(-e_1,e_2)$ とする。新座標 $(x,y)^{\mathsf T}$ の表す鎖は $-xe_1+ye_2$ なので、旧座標と新座標の関係は

$$
z_{\rm old}=Pz_{\rm new},\qquad
P=\begin{pmatrix}-1&0\\0&1\end{pmatrix}.
$$

$P^2=I$ より $P^{-1}=P$ である。次数3と1の基底は変えない。次数3の入力 $t$ に対して次数2の旧出力は $D_3t$、新出力は $P^{-1}D_3t$ である。一方、次数2の新入力 $z_{\rm new}$ に対する次数1の出力は $D_2Pz_{\rm new}$ である。従って新しい行列は

$$
D'_3=P^{-1}D_3=\begin{pmatrix}-2\\-3\end{pmatrix},
\qquad D'_2=D_2P=\begin{pmatrix}-3&2\end{pmatrix}.
$$

合成は $6-6=0$ である。

$-3x+2y=0$ の整数解は $x=2s,y=3s$ なので核は $\mathbb Z(2,3)^{\mathsf T}$。

これは新しい $D'_3$ の像に等しい。

$D'_3$ は単射で、$D'_2(-1,-1)^{\mathsf T}=3-2=1$ より全射。

従って全次数で非輪状性は変わらない。
<!-- solution-end -->

<a id="ex-cbo3-c01"></a>
### CBO3-C01 整数での完全性と二項の場合の制約
- Level: C

整数係数の鎖複体の非零部分が $0\to\mathbb Z^r\xrightarrow{D}\mathbb Z^s\to0$ だけであるとする。非輪状なら $r=s$ かつ $D$ は整数行列の逆行列を持つことを示せ。逆も示せ。次に $D=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ を判定せよ。

<!-- solution-start -->
**詳細解答**

上の次数のホモロジーは $\ker D$、下の次数では $\mathbb Z^s/\operatorname{im}D$ である。非輪状なら核が零かつ像が全体なので $D$ は単射かつ全射である。

同じ整数行列 $D$ を有理ベクトル空間の線形写像 $\mathbb Q^r\to\mathbb Q^s$ としても考える。有理数の核の元 $u$ に非零の共通分母 $m$ を掛けると、$D(mu)=mDu=0$ で $mu\in\mathbb Z^r$ となる。整数で単射だから $mu=0$、従って $u=0$ である。有理数上で単射なので $r\le s$。整数で全射なら標準基底の全てに整数の原像があるため、その有理一次結合も原像を持つ。従って有理数上で全射であり $s\le r$。従って $r=s$ である。

各標準基底 $e_j$ の整数の原像 $v_j$ を選び、これを列に並べた整数行列を $E$ とする。

$DE=I$ が成立する。

また任意の整数ベクトル $u$ について

$$
D(EDu-u)=DEDu-Du=0.
$$

単射性より $EDu=u$、すなわち $ED=I$。従って $E$ は整数の逆行列である。逆に整数の逆行列を持てば核は零で像は全体だから非輪状である。$r=s=0$ も零群間の同型として成立する。

与えられた二次行列では、核の条件が $2x+y=0$、$x+2y=0$ である。

前者から $y=-2x$、後者に代入すると $-3x=0$ なので核は零。

しかし $D(x,y)^{\mathsf T}=(1,0)^{\mathsf T}$ と仮定すると $x=-2y$ から $-3y=1$ となり、整数解はない。

従って全射でなく非輪状ではない。

さらに像の各元 $(a,b)=(2x+y,x+2y)$ は $a+b=3(x+y)$ を満たす。逆に $a+b$ が3の倍数なら

$$
x=(2a-b)/3,\qquad y=(2b-a)/3
$$

は整数となる。実際、$2a-b=3a-(a+b)$、$2b-a=3b-(a+b)$ はともに3の倍数である。さらに

$$
2x+y=\frac{4a-2b+2b-a}{3}=a,\qquad
x+2y=\frac{2a-b+4b-2a}{3}=b.
$$

従って $D(x,y)^{\mathsf T}=(a,b)^{\mathsf T}$ である。よって像は和が3の倍数の格子で、商は和を3で割った余りにより $\mathbb Z/3\mathbb Z$ と同型である。
<!-- solution-end -->

## 8. まとめ

指数順の分解を層に分けると、各指数の芯が整数鎖群の基底になります。接続と商の合成で境界を定義すると、境界の合成は零となり、鎖のホモロジーは入口に対する相対ホモロジーに一致します。単連結CW型では、その消滅から包含のホモトピー同値へ戻れます。次講では低指数のハンドルを幾何的に消去できる条件を調べます。
