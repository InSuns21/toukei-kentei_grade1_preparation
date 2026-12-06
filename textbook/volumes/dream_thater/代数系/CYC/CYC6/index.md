# CYC6 ベクトル束・射影束公式・ChowのChern類

前講の[線束との交叉のChow群への降下](../CYC5/index.md#thm-cyc5-rational)では、線束からサイクルの次元を一つ下げる演算を作りました。階数が二つ以上の束では、どの線を選べばよいかが点ごとに異なり、大域的な線束への分解が存在するとも限りません。そこで線を選ぶ空間そのものを新しく作り、その空間のChow群を調べます。これにより高次のChern類を一意に取り出し、短完全列に対する積の公式を証明します。

直接前提：[CYC5](../CYC5/index.md)、[GBG23](../../../幾何系/GBG/GBG23/index.md)（最後の比較）。

$X$ は体 $k$ 上有限型の分離スキームとし、束は一定の階数 $r$（ファイバーの次元）を持つ代数的ベクトル束です。特に断らない限り射の始域・終域も有限型分離 $k$-スキームとします。

$CH_d(X)$ は[Chow群](../CYC1/index.md#def-cyc1-rational-equivalence)で、負の次元では零です。

以後 $[V]$ は整閉部分スキームのChow類を表します。

線束 $L$ に対する $D_L$ は[前講の交叉演算](../CYC5/index.md#thm-cyc5-rational)です。

$D_L^j$ はその $j$ 回の合成（零回は恒等写像）を意味します。

積の記号を演算の合成に使いますが、一般のChow類同士の積はまだ使いません。

## 1. ファイバーの商直線を集める

[代数的ベクトル束](../CYC4/index.md#def-cyc4-algebraic-vector-bundle)の局所自明化は、重なり上で可逆な行列を用いて貼り合わされます。同じ行列を局所的な切断の列ベクトルに作用させると、各開集合上の正則な切断を集めた局所自由層 $E$ が得られます。局所自由とは、開集合ごとに正則関数の層の有限個の直和と同型であることです。束とこの層を同じ記号で書きます。

点 $x\in X$ の[剰余体](../../AG/AG3-01/index.md#def-ag3-01-residue-field)を $\kappa(x)$ と書きます。

$E_x$ はこの講では層の茎ではなく、その茎を $\kappa(x)$ 上へ移したファイバー（階数 $r$ のベクトル空間）を表します。

各点で $E_x$ から $\kappa(x)$ 上の一次元空間への全射を考えます。

商直線とはその全射の行き先であり、行き先の同型で移り合う全射は同じ選択です。ここではまず $\kappa(x)$ 有理点を説明しています。

射影空間をスキームとして作ると、任意の体拡大 $K/\kappa(x)$ 上でも、次のベクトル空間から $K$ 上の商直線への全射を同じ同次座標で表せます。

$$
E_x\otimes_{\kappa(x)}K.
$$

局所基底 $e_1,\ldots,e_r$ に対し、商直線の基底 $q$ を一つ選び、全射 $u$ の値を $u(e_j)=a_jq$ と書きます。ファイバーの元 $v=\sum_j v_je_j$ に対し
$$
u(v)=\left(\sum_{j=1}^r a_jv_j\right)q.
$$
従って少なくとも一つの $a_i$ が非零であることが全射の条件です。非零なら $a_i^{-1}e_i$ が $q$ に写り、全成分が零なら像は零です。このため商写像を零でない行ベクトル $(a_1,\ldots,a_r)$ で判定できます。

行き先の基底を変えると全成分が同じ非零スカラー倍になるため、選択全体は同次座標 $[a_1:\cdots:a_r]$ を持つ射影空間になります。基底が動く開集合ごとにこの空間を作ります。

射 $f$ に対する束の引き戻し $f^*E$ は局所自明化の貼り合わせ行列を $f$ で引き戻した束です（[線束の引き戻しと射影公式](../CYC3/index.md#thm-cyc3-projection)で使った線束の操作を階数 $r$ に拡張）。

後に使うChow群上の平坦引き戻し $f^*$ とは入力が異なります。

$f^*E$ の点 $y$ でのファイバーは $E_{f(y)}$ を $\kappa(y)$ に係数拡大したものです。

<a id="def-cyc6-quotient-projective-bundle"></a>

<!-- formal-statement-start -->
> **定義（商直線の射影束）**
> $X$ 上の階数 $r\ge1$ の代数的ベクトル束 $E$ を考える。
>
> 各局所自明化 $U$ の上で $U\times\mathbb P^{r-1}_k$ を取り、基底変換に対応する商直線の座標変換で貼り合わせた束を
$$
\pi:\mathbb P(E)\to X
$$
> と呼ぶ。点 $y\in\mathbb P(E)$ が選んだ $\kappa(y)$ 上の商直線をファイバーに持つ線束を $\mathcal O_{\mathbb P(E)}(1)$ とし、標準全射を
$$
\pi^*E\twoheadrightarrow\mathcal O_{\mathbb P(E)}(1)
$$
> と書く。
<!-- formal-statement-end -->

局所的に列ベクトルの座標が $v'=Mv$ へ変わるなら、同じ商を記述する行ベクトルは $a'=aM^{-1}$ です。実際 $a'v'=aM^{-1}Mv=av$ となります。可逆な行列なのでこの変換は射影座標でも定義され、三つの開集合の重なりでは元の束の座標変換の合成則が成り立ちます。従って貼り合わせが可能です。

商の局所表示は $a_i\ne0$ の開集合で、$e_j$ の像を $a_j/a_i$ とする全射です。$e_i$ の像が1なので全射であり、行き先の線束の基底はこの像によって選べます。重なりで基底の比は可逆です。これが $\mathcal O(1)$ の構成です。

<!-- definition-example-start: def-cyc6-quotient-projective-bundle -->
**定義の確認**。$E=\mathcal O_X^2$ では基底が大域的に選べるので $\mathbb P(E)=X\times\mathbb P^1$ です。

座標 $[s:t]$ の $s\ne0$ で商写像を

$$
(u,v)\longmapsto u+(t/s)v
$$

とし、$t\ne0$ では

$$
(u,v)\longmapsto(s/t)u+v
$$

とします。どちらも係数1の成分があって全射です。

重なりでは後者が前者の $s/t$ 倍なので、行き先が可逆な線形変換で貼り合わされます。ここで $s/t$ と $t/s$ は互いに逆であり、商写像も同じ商を記述します。[遷移関数による可逆層の構成](../../AG/AG2-06/index.md#prop-ag2-06-gluing-transitions)により行き先は線束です。全ての商直線はこの二つの開集合のいずれかに入ります。

階数1の $E=L$ なら非零な商は全て同型なので、$\mathbb P(L)=X$ です。標準全射は同じ階数1の束の間の全射であり、局所的な係数は単元です。従って $\mathcal O_{\mathbb P(L)}(1)\simeq L$ になります。
<!-- definition-example-end -->

本講は商の規約に統一します。$E^\vee$ は各ファイバー $E_x$ の双対空間

$$
\operatorname{Hom}_{\kappa(x)}(E_x,\kappa(x))
$$

をファイバーに持つ双対束です。商 $E_x\twoheadrightarrow Q$ の双対は部分直線

$$
Q^\vee\hookrightarrow E_x^\vee
$$

です。このため同じ射影束を $E^\vee$ の部分直線を集める規約でも記述できます。

部分直線そのものの束は商線束の双対 $\mathcal O(1)^\vee$ なので、線束との交叉演算の符号が反転します。[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)から $D_{L^\vee}=-D_L$ であるためです。

射 $\pi$ は局所的に射影空間の射影なので固有かつ平坦で相対次元 $r-1$ です（固有性は [Stacks Project, Lemma 29.44.5](https://stacks.math.columbia.edu/tag/01WC) の局所射影射の固有性による。平坦性は標準アフィンチャートの多項式環の自由性による）。したがって[固有pushforward](../CYC3/index.md#def-cyc3-push)と[平坦pullback](../CYC3/index.md#def-cyc3-pull)を使えます。

以下 $\mathcal O(1)$ は基底の射影空間のねじれ層ではなく、特に断らない限り $\mathcal O_{\mathbb P(E)}(1)$ を表します。

$$
\xi=D_{\mathcal O_{\mathbb P(E)}(1)}
$$

は射影束のChow群の次元を一つ下げる演算です。

局所的な商座標 $a_i$ は基底 $e_i$ の像として商線束の切断を与え、その零点は座標超平面です。従ってファイバー上での $\xi$ は超平面との交叉を表します。

## 2. 射影束公式

射影空間だけなら、各次元の線形部分空間がChow群を生成することを[前々講](../CYC4/index.md#thm-cyc4-projective-chow)で示しました。一般の束では、基底のサイクルを逆像に取り、その逆像に $\xi$ を繰り返し作用させます。

二つの基本的な両立性を使います。固有射 $f:Y\to X$ と平坦射 $g:X'\to X$（一定相対次元）のファイバー積 $Y'=Y\times_X X'$ で、誘導射を $f':Y'\to X'$、$g':Y'\to Y$ とすると、
$$
g^*f_*=f'_*g'^*.
$$
これは [Stacks Project, Lemma 42.15.1](https://stacks.math.columbia.edu/tag/02RG) を引用します。もう一つは同文献の [Lemma 42.26.2](https://stacks.math.columbia.edu/tag/02SS) で、同じ条件の平坦射 $g$ と $X$ 上の線束 $L$ に対し
$$
g^*D_L=D_{g^*L}g^*
$$
です。前者は逆像の重複度と体次数の両立性、後者は線束の有理切断の因子と平坦な逆像の両立性です。

平坦射の相対次元を $s$ とすると、次元 $d$ の入力に対する第一式の出力は $CH_{d+s}(X')$、第二式の出力は $CH_{d+s-1}(X')$ です。第二式では線束との交叉が次元をさらに一つ下げます。一般の交叉積の存在は仮定していません。

さらに一定相対次元の平坦射 $u:A\to B$、$v:B\to C$ について、[Stacks Project, Lemma 42.14.3](https://stacks.math.columbia.edu/tag/02RD) により

$$
(v\circ u)^*=u^*v^*
$$

であり、相対次元は加算されます。これらの等式は[固有pushforwardと有理同値](../CYC3/index.md#thm-cyc3-push-rational)および[平坦pullbackと有理同値](../CYC3/index.md#thm-cyc3-pull-rational)によりChow群でも使えます。

<a id="lem-cyc6-fiber-push"></a>

<!-- formal-statement-start -->
> **補題（射影束のファイバー次数）**
> 階数 $r\ge1$ の代数的ベクトル束の射影 $\pi:\mathbb P(E)\to X$ と $\xi=D_{\mathcal O(1)}$ に対し、任意の $\alpha\in CH_d(X)$ について
$$
\pi_*\xi^j\pi^*\alpha=
\begin{cases}
0 & 0\le j<r-1,\\
\alpha & j=r-1.
\end{cases}
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

サイクルの生成元 $[V]$ に対して示せば十分です。

$\pi^*[V]=[\mathbb P(E|_V)]$ です。

これは局所積が整であり、生成点の局所環が体なので自身の加群としての長さが1となるためです（[スキームの基本サイクル](../CYC3/index.md#def-cyc3-fundamental-cycle)）。

[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)で $V$ 上の束に制限して計算し、最後に $X$ へ押し出せます。

$j<r-1$ では交叉後の次元は $d+r-1-j>d$ です。像は $V$ に含まれるので、全成分が次元落ちします。[固有pushforwardの定義](../CYC3/index.md#def-cyc3-push)から零です。

$j=r-1$ では出力次元は $d$ です。

$V$ の非空な自明化開集合 $U$ に制限すると、$r-1$ 個の座標超平面を順に選べます。

各交叉ではまだ消していない座標が一つ以上残り、その座標が非零のチャートで次の超平面の方程式は多項式変数 $z$ 一つです。

超平面の生成点における局所環は、残りの座標の関数体を $K$ とすると $K[z]_{(z)}$ であり、商は

$$
K[z]_{(z)}/(z)=K
$$

です。

[局所長表示](../CYC5/index.md#prop-cyc5-local-length)により各係数は1で、最後に $U\times\{[1:0:\cdots:0]\}$ が残ります。

その射影は $U$ との同型で、関数体次数は1です。

第2節冒頭の[固有射と平坦射の両立性](https://stacks.math.columbia.edu/tag/02RG)および[線束演算と平坦射の両立性](https://stacks.math.columbia.edu/tag/02SS)を相対次元0の開埋込みに適用すると、$V$ 上の出力の制限は $[U]$ です。

$CH_d(V)$ は $[V]$ で生成され、$V\setminus U$ は次元が $d$ 未満なので、[Chow群の局所化完全列](../CYC4/index.md#thm-cyc4-localization)により $CH_d(V)\to CH_d(U)$ は単射です。

従って出力は $[V]$ であり、包含による押し出しで $X$ 上の主張を得ます。
<!-- proof-end -->

<a id="thm-cyc6-projective-bundle-formula"></a>

<!-- formal-statement-start -->
> **定理（Chow群の射影束公式）**
> 有限型分離 $k$-スキーム $X$ 上の階数 $r\ge1$ の代数的ベクトル束 $E$、商直線の射影束 $\pi:\mathbb P(E)\to X$ と $\xi=D_{\mathcal O(1)}$ に対して、任意の整数 $m$ で次の群準同型は同型である。
$$
\begin{aligned}
\bigoplus_{j=0}^{r-1}CH_{m-r+1+j}(X)&\longrightarrow CH_m(\mathbb P(E)),\\
(\alpha_0,\ldots,\alpha_{r-1})&\longmapsto
\sum_{j=0}^{r-1}\xi^j\pi^*\alpha_j .
\end{aligned}
$$
<!-- formal-statement-end -->

証明の見取り図：全射性は自明束の超平面と補開部分、続いて一般の束の自明化開集合とその補集合で示します。単射性は押し出しで最高冪の係数を検出し、順番に取り除きます。

<!-- proof-start -->
### 証明

まず自明束 $X\times\mathbb P^{r-1}$ の全射性を $r$ に関する帰納法で示します。$r=1$ は恒等写像です。$r>1$ で超平面 $H=X\times\mathbb P^{r-2}$ とその補開部分 $U=X\times\mathbb A^{r-1}$ を取ります。射影をそれぞれ $\pi_H,\pi_U$、包含を $i,j$ とします。

任意の $\beta\in CH_m(X\times\mathbb P^{r-1})$ に対して、[Chow群のホモトピー不変性](../CYC4/index.md#thm-cyc4-homotopy)から
$$
j^*\beta=\pi_U^*\alpha_0,\qquad
\alpha_0\in CH_{m-r+1}(X)
$$
となる元が存在します。$\beta-\pi^*\alpha_0$ の制限は零です。[Chow群の局所化完全列](../CYC4/index.md#thm-cyc4-localization)により $\beta-\pi^*\alpha_0=i_*\gamma$ です。帰納法の仮定で
$$
\gamma=\sum_{j=0}^{r-2}\xi_H^j\pi_H^*\delta_j,
\qquad \xi_H=D_{\mathcal O_H(1)},
$$
と書けます。$H$ は座標一つの零点で、$\pi^*\delta_j$ の各整生成元に対する[局所長表示](../CYC5/index.md#prop-cyc5-local-length)は係数1です。従って $i_*\pi_H^*\delta_j=\xi\pi^*\delta_j$。さらに[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)から
$$
i_*\gamma=\sum_{j=0}^{r-2}\xi^{j+1}\pi^*\delta_j.
$$
$\alpha_{j+1}=\delta_j$ とすれば必要な表示が得られます。

一般の束では基底 $X$ の次元に関する帰納法を使います。

空集合では主張は成立します。

各既約成分の生成点を含む自明化開集合を選び、他の既約成分との交わりを取り除けば、互いに素な開集合の有限和 $U$ が得られます。

各開集合上で束が自明であり、補集合 $Z$ は全ての既約成分の生成点を含まないので $\dim Z<\dim X$ です。

$Z$ には被約構造を入れます。

$X$ が零次元の場合は $Z$ は空です。

$U$ 上の全射性により $\beta$ の制限は $\sum_j\xi_U^j\pi_U^*a_j$ と書けます。

[局所化完全列](../CYC4/index.md#thm-cyc4-localization)で各 $a_j$ を $X$ 上の $\alpha_j$ へ持ち上げます。

$\beta-\sum_j\xi^j\pi^*\alpha_j$ は制限が零なので、同じ完全列を射影束上で使うと、$\mathbb P(E|_Z)$ 上の $\gamma$ の押し出しになります。

$\dim Z<\dim X$ だから帰納法で $\gamma=\sum_j\xi_Z^j\pi_Z^*b_j$ と書けます。

$i:Z\hookrightarrow X$、$I:\mathbb P(E|_Z)\hookrightarrow\mathbb P(E)$ とします。

前述の固有・平坦の両立性を適用し、次の等式では[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)から
$$
I_*(\xi_Z^j\pi_Z^*b_j)
=\xi^j I_*\pi_Z^*b_j
=\xi^j\pi^*i_*b_j.
$$
従って $\alpha_j$ を $\alpha_j+i_*b_j$ に置き換えれば $\beta$ 全体が表示されます。これで全射性が示されました。

単射性を示します。

$\sum_{j=0}^{r-1}\xi^j\pi^*\alpha_j=0$ と仮定し、両辺に $\pi_*$ を作用させると、[ファイバー次数](#lem-cyc6-fiber-push)により $\alpha_{r-1}=0$ です。

次に残りの等式に $\xi$ を作用させてから $\pi_*$ を作用させると、指数が $r-1$ に達する項だけが残り、$\alpha_{r-2}=0$ を得ます。

一般に $\alpha_{j+1},\ldots,\alpha_{r-1}$ が零なら、残る等式に $\pi_*\xi^{r-1-j}$ を作用させます。添字 $i<j$ の指数 $i+r-1-j$ は $r-1$ 未満であり、添字 $j$ の指数は $r-1$ なので $\alpha_j=0$ です。降順に全係数が消えます。以上から同型です。
<!-- proof-end -->

とくに $\pi^*$ は単射です。左逆写像は $\pi_*\xi^{r-1}$ です。この事実が、後で束を分解するために空間を拡大しても情報を失わない理由になります。

## 3. 最高冪を低い冪へ還元する

射影束公式の冪は $r-1$ までです。ところが線束演算はさらに繰り返せます。$\xi^r\pi^*\alpha$ を唯一の低い冪表示へ書き直し、その係数を基底上の演算とします。符号は商直線規約に合わせ交代符号を選びます。

各次元のChow群をまとめた

$$
CH_*(X)=\bigoplus_d CH_d(X)
$$

上では、次元を $i$ 下げる演算を $c_i(E)$ と書きます。

$t$ は形式変数であり、微分や数値代入を行う変数ではありません。演算係数の多項式の積は、係数の合成と $t$ の指数の加算で定めます。定数項の $1$ は恒等演算 $\mathrm{id}$ の略記です。

<a id="def-cyc6-chow-chern"></a>

<!-- formal-statement-start -->
> **定義（ChowのChern類の作用）**
> $X$ 上の階数 $r\ge1$ の代数的ベクトル束 $E$ に対して、$c_0(E)=\mathrm{id}$ と置く。$1\le i\le r$ の演算 $c_i(E):CH_d(X)\to CH_{d-i}(X)$ は、任意の $\alpha\in CH_d(X)$ について次の等式を満たす唯一の係数として定める。
$$
\sum_{i=0}^{r}(-1)^i\xi^{r-i}\pi^*(c_i(E)\alpha)=0.
$$
> $i>r$ では $c_i(E)=0$ とし、階数零の束では $c_0=\mathrm{id}$、$c_i=0$（$i>0$）とする。形式変数 $t$ に対する多項式
$$
c_t(E)=\sum_{i=0}^{r}c_i(E)t^i
$$
> を全Chern多項式とする。係数の積はChow群上の演算の合成を表す。
<!-- formal-statement-end -->

存在と一意性は[射影束公式](#thm-cyc6-projective-bundle-formula)を $m=d-1$ に適用した結果です。

$\xi^{r-i}$ の係数の次元は $m-r+1+(r-i)=d-i$ であり、符号を付け替えるだけです。

係数を取り出す写像は群準同型なので $c_i(E)$ も群準同型です。

<!-- definition-example-start: def-cyc6-chow-chern -->
**定義の確認**。$E=L$ を線束とすると、[商直線の射影束](#def-cyc6-quotient-projective-bundle)の階数1の確認から $\pi=\mathrm{id}$、$\xi=D_L$ です。定義式は
$$
D_L\alpha-c_1(L)\alpha=0
$$
となり、全ての入力に対し $c_1(L)=D_L$ が一意に決まります。

例えば $X=\mathbb P^1$、$L=\mathcal O(2)$ なら [ねじれ層のテンソル積と双対](../../AG/AG2-06/index.md#prop-ag2-06-tensor-dual) により $L=\mathcal O(1)^{\otimes2}$ です。[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations) と座標切断の零点の局所長1から
$$
c_1(L)[X]=2D_{\mathcal O(1)}[X]=2[p]
$$
です。ここで $p$ は座標で指定される $k$ 有理点です。

$c_2(L)$ は階数より大きいので零です。

階数2の自明束でも係数の判定を確認できます。$E=\mathcal O_X^2$ なら二つの座標切断の零点は互いに素な超平面です。

まず $a_2=0$ を選ぶと

$$
\xi\pi^*[V]=[V\times\{[1:0]\}]
$$

です（[局所長表示](../CYC5/index.md#prop-cyc5-local-length)で係数1）。

二番目の座標切断（$a_1$）はその上で消えず線束を自明化するので、[線束との交叉のChow群への降下](../CYC5/index.md#thm-cyc5-rational)の自明線束の零作用から

$$
\xi^2\pi^*[V]=0
$$

です。整数線形に拡張すれば任意の $\alpha$ について $\xi^2\pi^*\alpha=0$ です。定義式から
$$
\xi\pi^*(c_1(E)\alpha)-\pi^*(c_2(E)\alpha)=0.
$$
[射影束公式](#thm-cyc6-projective-bundle-formula)の単射性で両係数は零です。従って $c_t(\mathcal O_X^2)=1$ になります。
<!-- definition-example-end -->

射影束公式の単射性は、係数を取り違えていないか判定するためにも使えます。

<a id="prop-cyc6-chern-naturality"></a>

<!-- formal-statement-start -->
> **命題（ChowのChern演算と平坦pullback）**
> 一定相対次元 $s$ の平坦射 $f:Y\to X$ と $X$ 上の代数的ベクトル束 $E$ に対し、任意の $i\ge0$ について
$$
f^*c_i(E)\alpha=c_i(f^*E)f^*\alpha
\qquad(\alpha\in CH_d(X)).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

局所自明化で確認すると

$$
\mathbb P(f^*E)=Y\times_X\mathbb P(E)
$$

であり、商線束は元の商線束の引き戻しです。引き戻し先では同じ商座標を使い、貼り合わせ行列の係数のみを $f$ に沿って引き戻すためです。

誘導射を $F:\mathbb P(f^*E)\to\mathbb P(E)$、射影を $\pi'$、商線束演算を $\xi'$ とします。

[平坦引き戻しの合成](https://stacks.math.columbia.edu/tag/02RD)と[線束演算との両立性](https://stacks.math.columbia.edu/tag/02SS)により
$$
F^*\xi^{r-i}\pi^*(c_i(E)\alpha)
=(\xi')^{r-i}(\pi')^*(f^*c_i(E)\alpha).
$$
[ChowのChern類の作用](#def-cyc6-chow-chern)の定義式全体を引き戻すと右辺の交代和は零です。

一方、$f^*E$ と $f^*\alpha$ に同じ定義を適用しても交代和は零です。

先頭項が一致するので二つの等式の差は次数 $r-1$ 以下の冪の和です。

[射影束公式](#thm-cyc6-projective-bundle-formula)の単射性から各係数が一致します。

$i>r$ と階数零は定義から従います。
<!-- proof-end -->

## 4. 線束へ分解して計算する

束の短完全列とは、各点の近くで自由加群として
$$
0\longrightarrow E'\longrightarrow E\longrightarrow E''\longrightarrow0
$$
が完全で、三つの項が全てベクトル束となるものです。局所的には商束の基底を持ち上げることができるので、$E$ は $E'$ とその持ち上げの直和になります。大域的な持ち上げが存在するとは限りません。

まず $E$ の中に線束 $L$ が部分束として入っており、商 $Q=E/L$ も階数 $r-1$ の束であるとします。$\mathbb P(Q)$ は、$E$ の商直線のうち $L$ を零に送るものです。標準全射を $\pi^*L$ に制限すると線束の射
$$
\pi^*L\longrightarrow\mathcal O_{\mathbb P(E)}(1)
$$
ができます。

これは線束 $\mathcal O(1)\otimes\pi^*L^\vee$ の切断に相当します。

実際、$\pi^*L$ の局所基底 $e$ と $\mathcal O(1)$ の局所基底 $q$ に対して、線束の射と切断を

$$
(e\mapsto fq)\ \longleftrightarrow\ fq\otimes e^\vee
$$

と対応させます。基底を変えると $f$ の変化は $q\otimes e^\vee$ の変化と相殺し、この切断は貼り合わされます。

局所基底の最初の元が $L$ を生成するように選ぶと切断の零点は商座標 $a_1=0$ です。

$r\ge2$ ならこの零点は各チャートで[有効Cartier因子](../CYC5/index.md#prop-cyc5-local-length)の条件（正則な非零因子で定まること）を満たします。

例えば $a_j\ne0$（$j\ne1$）で方程式は自由な多項式座標 $a_1/a_j$ で、非零因子です。

$a_1\ne0$ では零点はありません。

これが階数を一つ下げる幾何学的操作です。

<a id="thm-cyc6-line-filtration"></a>

<!-- formal-statement-start -->
> **定理（線束の濾過によるChern多項式）**
> $X$ 上の階数 $r\ge1$ の代数的ベクトル束 $E$ に、部分束の列
$$
0=E_0\subset E_1\subset\cdots\subset E_r=E
$$
> があり、各商 $L_j=E_j/E_{j-1}$ が線束であるとする（このような列を線束の濾過という）。このときChow群上の演算として
$$
c_t(E)=\prod_{j=1}^{r}(1+D_{L_j}t).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$\ell_j=D_{L_j}$ と置きます。[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)によりこれらは可換です。$r=1$ の場合は[Chern類の定義の確認](#def-cyc6-chow-chern)で示しました。

$r\ge2$ とし、$L=L_1$、$Q=E/L$ とおきます。包含と射影をそれぞれ

$$
i:\mathbb P(Q)\hookrightarrow\mathbb P(E),\qquad
\rho:\mathbb P(Q)\to X
$$

とします。$\xi_Q=D_{\mathcal O_{\mathbb P(Q)}(1)}$ です。

前述の切断を $\pi^*[V]$ の台に制限すると、各自明化で座標一つの超平面を切り出し、局所長は1です。

[有効Cartier因子との交叉の局所長表示](../CYC5/index.md#prop-cyc5-local-length)と[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)により、任意の $\alpha$ について
$$
(\xi-D_{\pi^*L})\pi^*\alpha=i_*\rho^*\alpha.
$$
$\mathbb P(Q)$ 上への商線束の制限は $\mathcal O_{\mathbb P(Q)}(1)$ なので、[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)を各残りの線束に適用すると
$$
\prod_{j=2}^r(\xi-D_{\pi^*L_j})i_*\rho^*\alpha
=i_*\prod_{j=2}^r(\xi_Q-D_{\rho^*L_j})\rho^*\alpha.
$$
$Q$ は $L_2,\ldots,L_r$ を商とする濾過を持ちます。帰納法でそのChern多項式は対応する積です。

$L_2,\ldots,L_r$ から異なる $i$ 個を選んだ線束演算の積を全て足したものを $e_i^{Q}$（$e_0^Q=\mathrm{id}$）と書けば、帰納法により

$$
e_i^Q=c_i(Q)
$$

です。[線束演算と平坦引き戻しとの両立性](https://stacks.math.columbia.edu/tag/02SS)を使い、残りの積を展開すると
$$
\begin{aligned}
\prod_{j=2}^r(\xi_Q-D_{\rho^*L_j})\rho^*\alpha
&=\sum_{i=0}^{r-1}(-1)^i\xi_Q^{r-1-i}\rho^*(e_i^Q\alpha)\\
&=\sum_{i=0}^{r-1}(-1)^i\xi_Q^{r-1-i}\rho^*(c_i(Q)\alpha)\\
&=0.
\end{aligned}
$$
最後の等式は階数 $r-1$ の $Q$ に対する[ChowのChern類の作用の定義式](#def-cyc6-chow-chern)です。右辺の押し出しの中身が零になりました。従って
$$
\prod_{j=1}^r(\xi-D_{\pi^*L_j})\pi^*\alpha=0.
$$
積を展開します。$i$ 個の負の項を選ぶ場合の係数は $(-1)^i$ で、残りの $\xi$ は $r-i$ 個です。平坦引き戻しとの両立性から
$$
0=\sum_{i=0}^r(-1)^i\xi^{r-i}\pi^*(e_i\alpha),
$$
ただし $e_0=\mathrm{id}$ で
$$
e_i=\sum_{1\le j_1<\cdots<j_i\le r}
\ell_{j_1}\cdots\ell_{j_i}.
$$
[ChowのChern類の作用](#def-cyc6-chow-chern)の係数の一意性により $c_i(E)=e_i$ です。この係数を多項式にまとめると結論になります。
<!-- proof-end -->

例えば $E=L\oplus M$ の場合、$c_1(E)=D_L+D_M$、$c_2(E)=D_LD_M$ です。直和でなくても上の濾過があれば同じ式が成り立つのが重要です。

### 4.1 束を引き戻して濾過を作る

濾過がもともと存在しないとき、射影束上へ移ります。

$\pi^*E$ には標準商線束があり、その核は局所的に自由な階数 $r-1$ の束です。

実際、$a_i\ne0$ のチャートで標準全射を $u(e_i)=1$、$u(e_j)=a_j/a_i$ と正規化します。$u(\sum_j v_je_j)=0$ と同値な条件は
$$
v_i=-\sum_{j\ne i}(a_j/a_i)v_j.
$$
従って核の任意の元は
$$
\sum_{j\ne i}v_j\bigl(e_j-(a_j/a_i)e_i\bigr)
$$
と一意に書けます。係数 $v_j$ は $j\ne i$ の座標そのものなので、括弧内の $r-1$ 個の元は独立な生成元、すなわち局所基底です。

次はその核の射影束を作り、さらに階数を一つ減らします。

最後の核が階数1になるまで繰り返せば、合成射 $q:Y\to X$ 上の $q^*E$ に線束の濾過が得られます。

このような射影束の塔を旗束と呼びます。

例えば階数2では一段だけで、核 $K$ と商 $\mathcal O(1)$ が線束となり、$0\subset K\subset\pi^*E$ が求める濾過です。階数3では初段の核が階数2なので、その核の射影束をもう一段取ると階数1の核を得ます。

各段の引き戻しは[ファイバー次数](#lem-cyc6-fiber-push)により左逆を持ちます。従って合成 $q^*$ も単射です。線束への濾過を作った上で計算し、単射性によって元の空間の等式を確定する方法が分裂原理です。実際に大域的な直和へ分解されたと主張する必要はありません。

<a id="thm-cyc6-whitney"></a>

<!-- formal-statement-start -->
> **定理（Whitney和公式）**
> 有限型分離 $k$-スキーム $X$ 上の代数的ベクトル束の短完全列 $0\to E'\to E\to E''\to0$ に対し、Chow群上の演算として
$$
c_t(E)=c_t(E')c_t(E'').
$$
> 特に $c_n(E)=\sum_{a+b=n}c_a(E')c_b(E'')$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$E'$ と $E''$ の両方が濾過を持つように、まず $E'$ の旗束、次にその上へ引き戻した $E''$ の旗束を作ります。

階数0または1ならその段は不要です。階数0の束のChern多項式は定義により $1$ であり、濾過の積を空積とすれば同じ式が成り立ちます。

合成 $q:Y\to X$ は[平坦引き戻しの合成](https://stacks.math.columbia.edu/tag/02RD)により一定相対次元の平坦射であり、各段の[ファイバー次数](#lem-cyc6-fiber-push)が左逆を与えるので $q^*$ は単射です。

短完全列は局所的に分裂しているので引き戻しても完全です。

$q^*E'$ の濾過を先に取り、続いて $q^*E''$ の濾過の各部分束の逆像を $q^*E$ に取ります。

逆像は局所分裂によって部分束であり、隣接する商は $q^*E''$ の濾過の商です。

従って $q^*E$ は二つの濾過をつないだ濾過を持ちます。

正の階数の束には[線束の濾過による公式](#thm-cyc6-line-filtration)を適用し、階数0の束には上の空積の規約を使うと、$c_t(q^*E)$ は二つの濾過の線束演算を順に並べた積になり、
$$
c_t(q^*E)=c_t(q^*E')c_t(q^*E'')
$$
です。ここで任意の $\alpha\in CH_d(X)$ を取り、$t^n$ の係数を $q^*\alpha$ に作用させます。[平坦pullbackとの両立性](#prop-cyc6-chern-naturality)を各演算に順に適用すると
$$
q^*c_n(E)\alpha
=q^*\left(\sum_{a+b=n}c_a(E')c_b(E'')\alpha\right).
$$
両辺は $CH_{d-n+s}(Y)$ の元です（$s$ は $q$ の相対次元）。$q^*:CH_{d-n}(X)\to CH_{d-n+s}(Y)$ は単射なので元の空間で等式が成立します。全ての $n,\alpha$ で成り立つため、多項式の等式を得ます。
<!-- proof-end -->

## 5. 計算：符号と押し出し

$X=\mathbb P^2_k$、$h=D_{\mathcal O_X(1)}$、$E=\mathcal O_X(a)\oplus\mathcal O_X(b)$ とします。

整数 $a,b$ は負でも構いません。

[ねじれ層のテンソル積と双対](../../AG/AG2-06/index.md#prop-ag2-06-tensor-dual)により $\mathcal O(a)$ は $\mathcal O(1)$ の $a$ 乗（負の指数では双対の冪）です。

[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)から

$$
D_{\mathcal O(a)}=ah,\qquad D_{\mathcal O(b)}=bh
$$

です。

[Whitney和公式](#thm-cyc6-whitney)に代入して
$$
c_t(E)=1+(a+b)ht+ab h^2t^2.
$$
二つの異なる座標超平面で順に交叉すると、各零点の生成点で座標一つを商に取るので[局所長表示](../CYC5/index.md#prop-cyc5-local-length)の係数は1です。

従って

$$
h[X]=[H],\qquad h^2[X]=[p],\qquad h^3[X]=0
$$

です。$H$ は座標直線、$p$ はその上の $k$ 有理点であり、最後の式は負次元によります。

例えば $a=2,b=-1$ なら

$$
c_1(E)[X]=[H],\qquad c_2(E)[X]=-2[p]
$$

です。負の係数もChow群では許されます。

一般の階数2の束について、[ChowのChern類の作用](#def-cyc6-chow-chern)は
$$
\xi^2\pi^*\alpha
=\xi\pi^*(c_1(E)\alpha)-\pi^*(c_2(E)\alpha)
$$
です。[ファイバー次数](#lem-cyc6-fiber-push)で両辺を押し出すと
$$
\pi_*\xi^2\pi^*\alpha=c_1(E)\alpha.
$$
元の等式に $\xi$ を作用させてから押し出すと
$$
\begin{aligned}
\pi_*\xi^3\pi^*\alpha
&=\pi_*\xi^2\pi^*(c_1(E)\alpha)
-\pi_*\xi\pi^*(c_2(E)\alpha)\\
&=c_1(E)c_1(E)\alpha-c_2(E)\alpha.
\end{aligned}
$$
この導出はChern類同士の一般の交叉積を前提にせず、演算の合成だけで成立します。上の $a=2,b=-1$ の例なら、$\pi_*\xi^3\pi^*[X]=3[p]$ です。

複素数体の場合、[GBG23の全Chern形式](../../../幾何系/GBG/GBG23/index.md#def-gbg23-total-chern)は曲率の行列式から作り、[直和に対する公式](../../../幾何系/GBG/GBG23/index.md#prop-gbg23-direct-sum)も積の形になります。本講は代数的サイクルから類の作用を作るため、接続も曲率も不要です。二つの構成の比較にはサイクルをコホモロジーへ送る写像が必要で、その構成は後の講で扱います。

## 6. 演習

以下 $k=\mathbb C$ とし、$h=D_{\mathcal O_{\mathbb P^n}(1)}$ とする場合は基底の射影空間を明示します。$\xi$ は射影束上、$h$ は基底上の演算なので、例えば $\xi\pi^*(h\alpha)$ はまず基底上で $h$ を作用させてから引き戻すという順序です。

### A1. 商直線と階数1

線束 $L$ に対し $\mathbb P(L)$ と $\mathcal O_{\mathbb P(L)}(1)$ を求め、$c_1(L)$ の符号を確認せよ。

- Level: A
- ID: CYC6-A1

<!-- solution-start -->
### 詳細解答

各ファイバーが一次元なので、一次元への全射は同型です。[商直線の射影束](#def-cyc6-quotient-projective-bundle)では行き先の同型で割るため選択は一つです。従って $\pi=\mathrm{id}_X$ です。標準全射 $L\to\mathcal O(1)$ は局所的に単元倍であり同型です。

[ChowのChern類の作用](#def-cyc6-chow-chern)で $r=1$ とすると $\xi\alpha-c_1(L)\alpha=0$。$\xi=D_L$ なので $c_1(L)=D_L$ であり、負号は付きません。
<!-- solution-end -->

### A2. 射影平面ファイバー

階数3の束 $E$ の射影 $\pi$ と $\xi$ に対し、$\pi_*\pi^*\alpha$、$\pi_*\xi\pi^*\alpha$、$\pi_*\xi^2\pi^*\alpha$ を求めよ。

- Level: A
- ID: CYC6-A2

<!-- solution-start -->
### 詳細解答

$\alpha=[V]$ を次元 $d$ の整生成元とすると、$\pi^*\alpha$ は次元 $d+2$ であり、$\xi$ の作用後は順に $d+1,d$ です。

前二者は $V$ へ写ると次元落ちするので[固有pushforward](../CYC3/index.md#def-cyc3-push)で零です。

最後は[ファイバー次数](#lem-cyc6-fiber-push)で $\alpha$ です。

生成元に対する等式を整数線形に拡張して全ての $\alpha$ で成立します。
<!-- solution-end -->

### A3. 自明な射影直線束の群

$X=\mathbb P^1$、$E=\mathcal O_X^2$ とする。$CH_0(\mathbb P(E))$、$CH_1(\mathbb P(E))$、$CH_2(\mathbb P(E))$ を求めよ。

- Level: A
- ID: CYC6-A3

<!-- solution-start -->
### 詳細解答

[射影束公式](#thm-cyc6-projective-bundle-formula)に $r=2$ を代入すると
$$
CH_m(\mathbb P(E))\simeq CH_{m-1}(X)\oplus CH_m(X).
$$
[射影空間のChow群](../CYC4/index.md#thm-cyc4-projective-chow)より $CH_0(X)=CH_1(X)=\mathbb Z$、その他の次元は零です。

従って $m=0,1,2$ で順に $\mathbb Z,\mathbb Z^2,\mathbb Z$ です。

$m=1$ の二生成元は $\pi^*[p]$（ファイバー）と $\xi\pi^*[X]$（基底のコピー）です。
<!-- solution-end -->

### A4. 負のChern係数

$X=\mathbb P^2$、$E=\mathcal O(3)\oplus\mathcal O(-2)$ とする。$c_1(E)[X]$ と $c_2(E)[X]$ を求めよ。

- Level: A
- ID: CYC6-A4

<!-- solution-start -->
### 詳細解答

[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)で二つの第一Chern演算は $3h,-2h$ です。[Whitney和公式](#thm-cyc6-whitney)で
$$
(1+3ht)(1-2ht)=1+ht-6h^2t^2.
$$
座標超平面の交叉を順に取ると[局所長表示](../CYC5/index.md#prop-cyc5-local-length)で $h[X]=[H]$、$h^2[X]=[p]$（係数1）です。従って $c_1(E)[X]=[H]$、$c_2(E)[X]=-6[p]$ です。
<!-- solution-end -->

### B1. 三つの係数を押し出しで分離する

階数3の束で $\beta=\pi^*\alpha_0+\xi\pi^*\alpha_1+\xi^2\pi^*\alpha_2$ とする。$\beta$ から三係数を順に求める方法を示せ。

- Level: B
- ID: CYC6-B1

<!-- solution-start -->
### 詳細解答

[ファイバー次数](#lem-cyc6-fiber-push)を使うと $\alpha_2=\pi_*\beta$ です。$\beta_1=\beta-\xi^2\pi^*\alpha_2$ と置きます。$\xi\beta_1=\xi\pi^*\alpha_0+\xi^2\pi^*\alpha_1$ なので
$$
\alpha_1=\pi_*\xi\beta_1.
$$
次に $\beta_0=\beta_1-\xi\pi^*\alpha_1=\pi^*\alpha_0$ と置くと $\alpha_0=\pi_*\xi^2\beta_0$ です。最高冪から除くので未知の $\xi^3,\xi^4$ の押し出しを使わずに全ての係数を確定できます。
<!-- solution-end -->

### B2. 階数3の分解と関係式

$X=\mathbb P^3$、$E=\mathcal O(1)\oplus\mathcal O(2)\oplus\mathcal O(-1)$ とする。全Chern多項式と $\xi^3\pi^*[X]$ の低次冪表示を求めよ。

- Level: B
- ID: CYC6-B2

<!-- solution-start -->
### 詳細解答

[Whitney和公式](#thm-cyc6-whitney)を二回適用し、[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)で
$$
\begin{aligned}
c_t(E)&=(1+ht)(1+2ht)(1-ht)\\
&=(1+2ht)(1-h^2t^2)\\
&=1+2ht-h^2t^2-2h^3t^3.
\end{aligned}
$$
[ChowのChern類の作用](#def-cyc6-chow-chern)は $\xi^3\pi^*\alpha-\xi^2\pi^*(c_1\alpha)+\xi\pi^*(c_2\alpha)-\pi^*(c_3\alpha)=0$ です。従って $\alpha=[X]$ で
$$
\xi^3\pi^*[X]=2\xi^2\pi^*(h[X])+\xi\pi^*(h^2[X])-2\pi^*(h^3[X]).
$$
それぞれの項の次元は $2$（$\dim \mathbb P(E)=5$）です。
<!-- solution-end -->

### B3. 局所的な商と大域的な分解の区別

短完全列 $0\to L\to E\to M\to0$ で $L,M$ が線束とする。大域的な直和分解を仮定せず $\mathbb P(M)$ を切り出す線束と $c_2(E)$ を求めよ。

- Level: B
- ID: CYC6-B3

<!-- solution-start -->
### 詳細解答

$L$ の基底 $e_1$ と $M$ の基底の持ち上げ $e_2$ を局所的に選びます。商直線の座標は $[a_1:a_2]$ です。

$L$ が零へ写る条件は $a_1=0$ です。従って標準全射の $L$ への制限の零点が $\mathbb P(M)$ です。

その切断が属する線束は

$$
\mathcal O(1)\otimes\pi^*L^\vee
$$

です。$a_2\ne0$ 上の方程式 $z=a_1/a_2$ は多項式変数なので非零因子です。

任意の整生成元 $[V]$ の逆像に制限しても $z$ は多項式変数であり、零点の生成点では

$$
k(V)[z]_{(z)}/(z)=k(V)
$$

です。[局所長表示](../CYC5/index.md#prop-cyc5-local-length)で交叉係数が1になります。

$0\subset L\subset E$ は二つの線束 $L,M$ を商とする濾過です。

[線束の濾過による公式](#thm-cyc6-line-filtration)で $c_t(E)=(1+D_Lt)(1+D_Mt)$、従って $c_2(E)=D_LD_M$ です。

局所的な持ち上げは切断の零点を確認するためだけに使い、大域的な分解は不要です。
<!-- solution-end -->

### C1. 射影束上の最高次数を計算する

$X=\mathbb P^3$、$E=\mathcal O(2)\oplus\mathcal O(-1)$ とする。$\pi:\mathbb P(E)\to X$ と $\xi=D_{\mathcal O(1)}$ に対して $\pi_*\xi^j\pi^*[X]$ を $j=1,2,3,4$ で求め、$\xi^4\pi^*[X]$ の零次元サイクルの次数を計算せよ。

- Level: C
- ID: CYC6-C1

<!-- solution-start -->
### 詳細解答

[Whitney和公式](#thm-cyc6-whitney)と[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)から
$$
c_t(E)=(1+2ht)(1-ht)=1+ht-2h^2t^2.
$$
したがって $c_1(E)=h$、$c_2(E)=-2h^2$ です。任意の $\alpha$ を取ります。[ChowのChern類の作用](#def-cyc6-chow-chern)の定義から
$$
\xi^2\pi^*\alpha=\xi\pi^*(h\alpha)+2\pi^*(h^2\alpha).
$$
$S_j(\alpha)=\pi_*\xi^j\pi^*\alpha$ と書きます。[ファイバー次数](#lem-cyc6-fiber-push)で $S_0=0$、$S_1=\mathrm{id}$ です。上の関係式に $\pi_*\xi^{j-2}$ を作用させると $j\ge2$ で
$$
S_j(\alpha)=S_{j-1}(h\alpha)+2S_{j-2}(h^2\alpha).
$$
順に代入すると
$$
\begin{aligned}
S_2(\alpha)&=h\alpha,\\
S_3(\alpha)&=h^2\alpha+2h^2\alpha=3h^2\alpha,\\
S_4(\alpha)&=3h^3\alpha+2h^3\alpha=5h^3\alpha.
\end{aligned}
$$
従って入力 $[X]$ では $[X],[H],3[\mathbb P^1],5[p]$ です。

$\pi$ は固有で、$X$ も固有なので零次元サイクルの[次数](../CYC3/index.md#def-cyc3-degree)を取れます。

[固有pushforwardの合成](../CYC3/index.md#prop-cyc3-push-compose)により、求める次数は $5$ です。

ここでは部分直線の符号規約を混ぜていません。$\xi^2$ の関係式の第二項は $-c_2(E)=+2h^2$ であり、この符号が最後の係数5に反映されています。
<!-- solution-end -->

## 7. 次講への接続

射影束の引き戻しが単射であることと、Chern演算の関係式を得ました。次講では部分スキームの近くの方向を記録するために、定義イデアルの冪の列から新たな空間を構成します。後の交叉演算では、幾何学的な交わりが期待次元を超える場合にも、束の情報が補正項を与えます。
