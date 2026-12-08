# CYC12 射影空間・積・曲面・blow-upのChowとコホモロジー比較

[CYC10のサイクル類写像](../CYC10/index.md#def-cyc10-cycle-class)は代数的な交叉を位相的な積へ移す道具でした。今回は両方の環を実際に計算して、どの情報が一致するかを確かめます。さらに、曲面の一点を方向全体に置き換えるブローアップ（blow-up）を行うと、新しい曲線が現れます。その曲線の自己交叉が負になる理由を調べます。

係数は整数、基礎体は $\mathbb C$ とします。多様体は特に断らない限り滑らかで連結な射影多様体です。$CH^p$ の次数は複素余次元で、$H^k$ は解析化の特異コホモロジーの実次数 $k$ です。範囲外のChow群は零とします。

## 1. 射影空間とその積

射影空間の超平面類 $h$ を掛ける操作は、独立な線形方程式を一つ増やす操作に対応します。射影 $m$ 次元空間に $m$ 本の独立な超平面を入れると一点になり、さらに一本入れると空になります。

二つの射影空間の積では、各因子から独立にこの操作ができます。二種類の超平面類で本当に全ての類を表せるかを確認します。

<a id="thm-cyc12-projective-product"></a>

<!-- formal-statement-start -->
> **定理（射影空間の積のChow環と比較）**
>
> 非負整数 $m,n$ に対し $X=\mathbb P^m\times\mathbb P^n$ とする。$a,b$ を各因子の超平面類の引き戻しとする（零次元因子では対応する類を零とする）。すると次数付き環として

$$
CH^*(X)=\mathbb Z[a,b]/(a^{m+1},b^{n+1}).
$$

> サイクル類写像は次の次数を2倍にする環同型を与える。

$$
CH^*(X)\xrightarrow{\ \operatorname{cl}_X\ }
H^{2*}(X^{an};\mathbb Z).
$$

> ここで右辺は偶数次数のコホモロジー環であり、奇数次数の群は全て零である。
<!-- formal-statement-end -->

見取り図：第一因子上の自明階数 $n+1$ の束の射影束として積を見ます。[射影束公式](../CYC6/index.md#thm-cyc6-projective-bundle-formula)が加法的基底を保証し、独立な超平面の交叉が積の関係を与えます。位相側でも同じ単項式が整数基底になることを確認します。

<!-- proof-start -->
### 証明

まず $\mathbb P^m$ だけを考えます。[射影空間のChow群](../CYC4/index.md#thm-cyc4-projective-chow)によると、$0\le i\le m$ で $CH^i$ は余次元 $i$ の線形部分空間の類が生成する自由階数1の群です。

$h^i$ は独立な座標超平面 $i$ 個で切り出す線形部分空間の類です。交叉の各段階で新しい独立な座標が局所方程式となるので、商局所環は一般点の剰余体で長さ1です。[Cartier因子と交叉積](../CYC9/index.md#prop-cyc9-divisor-product)と[正則な引き戻しにおける交叉の基本サイクル](../CYC9/index.md#prop-cyc9-regular-restriction)を使って、この係数を1と確定できます。$i=m+1$ では余次元が大きすぎて零です。従って

$$
CH^*(\mathbb P^m)=\mathbb Z[h]/(h^{m+1}).
$$

次に $\pi:X\to\mathbb P^m$ は自明束 $\mathcal O^{n+1}$ の商直線の射影束です。標準商線束は第二因子からの $\mathcal O(1)$ の引き戻しであり、その第一Chern演算は超平面類 $b$ との積です。[射影束公式](../CYC6/index.md#thm-cyc6-projective-bundle-formula)に階数 $r=n+1$、出力次元 $d=m+n-p$ を入れると

$$
CH^p(X)=\bigoplus_{j=0}^{n}
b^j\pi^*CH^{p-j}(\mathbb P^m).
$$

実際、基底側の次元添字は $d-r+1+j=m-p+j$ です。したがって全余次元を通じて、$0\le i\le m,\ 0\le j\le n$ の $a^ib^j$ が整数基底です。$a^{m+1}=0$ と $b^{n+1}=0$ は、それぞれの因子上で全座標超平面の共通部分が空であることから従います。零次元因子の場合は対応する類を零としたので同じ関係が成立します。[Chow環の構造](../CYC9/index.md#thm-cyc9-chow-ring)により積は結合的・可換なので、この二関係で単項式を基底の範囲に還元できます。基底の独立性からそれ以外の関係はありません。

位相側では、[複素射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)が正次元の各因子で超平面の双対類を生成元とし、全ての群は自由です。零次元因子は一点なので次数0の整数群だけを持ちます。[有限型コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)では両因子が有限CW複体を持ち、Tor項が零です。第一因子の次数 $2i$ の生成元と第二因子の次数 $2j$ の生成元の外積が、次数 $2(i+j)$ の整数基底を与えます。

各因子の超平面の双対類を $u,v$ とします（零次元因子では零とします）。超平面の逆像は一方の超平面と他方の全空間の直積です。[サイクル類写像の積との両立](../CYC10/index.md#thm-cyc10-ring-map)の証明で使った基本類の外積と双対性の両立を、二つの異なる因子にも適用できます。正次元の第一因子の超平面の基本類と第二因子の全空間の基本類を外積した類の双対は $\pi^*u$ です。正次元の第二因子の場合も、全空間の基本類と超平面の基本類を外積するので双対は第二射影による $v$ の引き戻しとなります。零次元因子からの零類は零へ移ります。全て複素向きなので符号は正です。従って同じ環準同型性によって、$a^ib^j$ はちょうど上の整数基底に移ります。各次数で基底から基底への写像なので同型です。
<!-- proof-end -->

### 曲面の場合：二種類の直線

$X=\mathbb P^1\times\mathbb P^1$ では二つのファイバーの類を $a,b$ と書くと

$$
a^2=b^2=0,\qquad ab=[(P,Q)].
$$

同じ方向のファイバーは別の点を選べば交わらず、異なる方向のファイバーは一点で横断します。曲面上の因子同士の交叉数は積の零サイクルの次数です。[零サイクルの次数](../CYC3/index.md#def-cyc3-degree)は複素数上では点の係数の総和です。[サイクル類写像の定義](../CYC10/index.md#def-cyc10-cycle-class)と[積との両立](../CYC10/index.md#thm-cyc10-ring-map)から、曲面の因子類 $D,F$ について

$$
\deg(DF)=\langle\operatorname{cl}_X(D)\smile
\operatorname{cl}_X(F),[X^{an}]\rangle.
$$

実際、点の基本類を押し出して得た零次ホモロジー類は複素向きで正の生成元であり、その双対類の基本類上の評価は1です。$\langle\ ,\ \rangle$ はコホモロジー類のホモロジー類上の評価を表します。

基底 $(a,b)$ で整数 $x,y,u,v$ を係数とする二つの因子 $D=xa+yb,\ D'=ua+vb$ の積は

$$
DD'=(xv+yu)ab.
$$

この双線形な交叉数を行列で表すと

$$
\deg(DD')=
\begin{pmatrix}x&y\end{pmatrix}
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\begin{pmatrix}u\\v\end{pmatrix}.
$$

例えば $(2a+3b)^2=12ab$ です。一般の滑らかな射影曲面でも因子の積の次数は定義でき、サイクル類写像を通じて中間次数の交叉を計算できます。ただし、任意の曲面でChow群とコホモロジー群の同型が得られるわけではありません。[CYC11の同値関係の含意](../CYC11/index.md#thm-cyc11-equivalence-chain)で、有理同値より弱い判定が存在したことを思い出してください。

## 2. ブローアップと例外因子

[CYC8のブローアップのチャート](../CYC8/index.md#prop-cyc8-blowup-chart)で、イデアルの生成元の比を射影座標として記録しました。今回は変形のパラメータを使わず、多様体 $X$ の滑らかな閉部分 $Z$ 自体を中心に取ります。$I$ を中心のイデアル層とすると、次の次数付き環の層をRees環と呼びます。

$$
\bigoplus_{d\ge0} I^d,\qquad I^0=\mathcal O_X.
$$

ブローアップはその相対Projで構成されます。各アフィン開集合で [Projの標準開集合](../../AG/AG3-09/index.md#thm-ag3-09-standard-open-affine)を使って構成し、重なりで貼り合わせるものです。これを $f:Y\to X$ と書きます。

局所的に中心のイデアルを生成する $z_1,\ldots,z_r$ の比を記録するので、射影空間内の閉部分として表されます。ブローアップの射は固有です。

中心の外ではイデアルが単位イデアルなので $f$ は同型です。中心上では法方向の情報が残ります。この逆像を一つの因子として扱うため、スキームとしての逆像を指定します。

<a id="def-cyc12-exceptional-divisor"></a>

<!-- formal-statement-start -->
> **定義（ブローアップの例外因子）**
>
> 滑らかな複素多様体 $X$ の滑らかな純余次元 $r\ge2$ の閉部分 $Z$ を中心とするブローアップ $f:Y\to X$ において、中心のイデアル層を $I$ とする。逆像イデアル $I\mathcal O_Y$ の定める閉部分スキーム $E$ を例外因子とする。
<!-- formal-statement-end -->

$j:E\hookrightarrow Y,\ q:E\to Z,\ i:Z\hookrightarrow X$ を自然な写像とします。中心が余次元1の滑らかな因子なら $I$ は既に可逆なので、局所的にRees環は一変数の多項式環となりProjは元の開集合に戻ります。この場合ブローアップは同型です。

<!-- definition-example-start: def-cyc12-exceptional-divisor -->

例えばアフィン平面の原点のブローアップは

$$
Y_0=\{((x,y),[u:v]):xv=yu\}
\subset\mathbb A^2\times\mathbb P^1
$$

です。原点以外では $[u:v]=[x:y]$ が唯一決まりますが、原点では全ての $[u:v]$ が条件を満たします。

$u\ne0$ のチャートで $t=v/u$ と置くと $y=xt$、座標は $(x,t)$、例外因子は $x=0$ です。$v\ne0$ では $s=u/v$ と置き、$x=ys$、座標は $(y,s)$、例外因子は $y=0$ です。重なりでは

$$
s=t^{-1},\qquad y=tx.
$$

**定義の確認**：中心は滑らかな点で余次元2です。逆像イデアル $(x,y)$ は第1チャートで $(x,xt)=(x)$、第2チャートで $(ys,y)=(y)$ となります。従ってスキームとしての逆像は各チャートで重複度1の因子であり、二つのアフィン直線を $s=t^{-1}$ で貼り合わせた射影直線です。
<!-- definition-example-end -->

この関係が例外因子の法方向をどのように貼り合わせるかを決めます。[正則埋込みの正規錐と法束](../CYC7/index.md#thm-cyc7-normal-bundle)によれば、中心の余法層 $I/I^2$ の双対が法束 $N_{Z/X}$ です。また [商直線の射影束](../CYC6/index.md#def-cyc6-quotient-projective-bundle)では $\mathbb P(N^\vee)$ の点は $N^\vee$ の一次元商、すなわち双対を取ると $N$ の一次元部分空間を選びます。

<a id="prop-cyc12-exceptional-normal"></a>

<!-- formal-statement-start -->
> **命題（例外因子の法束）**
>
> 滑らかな複素多様体 $X$ の滑らかな閉部分 $Z$ を中心とするブローアップ $f:Y\to X$ を取る。中心は純余次元 $r\ge2$ とし、$N=N_{Z/X}$ を法束、$E=f^{-1}(Z)$ を例外因子とする。
>
> 商直線の射影束規約のもとで $Y$ は滑らかであり、次が成り立つ。

$$
E=\mathbb P(N^\vee),\qquad
N_{E/Y}\simeq\mathcal O_E(-1).
$$

> ここで $\mathcal O_E(-1)$ は標準商線束 $\mathcal O_E(1)$ の双対である。
<!-- formal-statement-end -->

見取り図：例外因子の点は法ベクトルの直線を選ぶ点です。[商直線の射影束](../CYC6/index.md#def-cyc6-quotient-projective-bundle)では法束そのものではなく双対を射影化します。例外因子に垂直な変位は、その点が選んだ直線の中を動くため $\mathcal O(-1)$ になります。

<!-- proof-start -->
### 証明

滑らかな閉部分の余次元は $r$ なので、[正則埋込み](../CYC7/index.md#def-cyc7-regular-immersion)の局所方程式として正則列 $z_1,\ldots,z_r$ で切り出せます。複素局所座標ではこれらを最初の $r$ 個の座標に選べます（残りを $w$ とする）。ブローアップの第 $k$ チャートでは $t_l=z_l/z_k$（$l\ne k$）を加え、

$$
z_l=z_kt_l\quad(l\ne k)
$$

とします。[Projの標準開集合](../../AG/AG3-09/index.md#thm-ag3-09-standard-open-affine)でRees環の次数零の分数を取るとこのチャートが得られます。座標は $(z_k,(t_l)_{l\ne k},w)$ で、中心の外と合わせて滑らかです。例外因子の方程式は $z_k=0$ であるため有効Cartier因子です。

中心上のRees環は $\bigoplus_{d\ge0}I^d/I^{d+1}$ になります。[正則列の随伴次数環](../CYC7/index.md#thm-cyc7-regular-graded)によりこれは $\operatorname{Sym}(I/I^2)$ です。[正則埋込みの余法層と法束](../CYC7/index.md#thm-cyc7-normal-bundle) $I/I^2=N^\vee$ の射影束を取ると $E=\mathbb P(N^\vee)$ が得られます。

第 $k$ チャートでは例外因子のイデアルが $z_k$ で生成され、第 $l$ チャートでは $z_l=t_lz_k$ で生成されます。従って余法層の局所基底 $z_k+I_E^2$ の変換係数は $t_l$ です。射影座標で選んだ商直線への写像も、余法層 $N^\vee$ の基底の像の比が $t_l$ なので、これは標準商線束 $\mathcal O_E(1)$ の貼り合わせです。法束は余法層の双対なので、変換係数は $t_l^{-1}$ となり $\mathcal O_E(-1)$ です。
<!-- proof-end -->

この符号は平面の例でも確認できます。第1チャートの法方向のフレームを $\partial/\partial x$（$t$ を固定）、第2チャートのフレームを $\partial/\partial y$（$s$ を固定）とします。重なり $t\ne0$ で $(y,s)=(tx,t^{-1})$ なので、連鎖律により

$$
\left.\frac{\partial}{\partial x}\right|_t
=\left.\frac{\partial y}{\partial x}\right|_t
\left.\frac{\partial}{\partial y}\right|_s+
\left.\frac{\partial s}{\partial x}\right|_t
\left.\frac{\partial}{\partial s}\right|_y
=t\left.\frac{\partial}{\partial y}\right|_s.
$$

この等式を例外因子上で周囲の接空間を例外因子の接空間で割った商（法空間）に移しても、第1のフレームは第2の $t$ 倍です。方向 $[1:t]$ の直線のフレーム $(1,t)$ と $[s:1]$ のフレーム $(s,1)$ は $(1,t)=t(s,1)$ と変換します。両者の変換が一致するので、法束は方向直線そのものをファイバーとする線束です。

## 3. Chow群のブローアップ分解

例外因子には $Z$ の上に射影 $(r-1)$ 次元空間が載っています。[Chow群の射影束公式](../CYC6/index.md#thm-cyc6-projective-bundle-formula)を用いて例外因子上の類を展開し、どの項が $X$ の類とは独立かを調べます。

$\xi=c_1(\mathcal O_E(1))$ とします。この節の $f^*,i^*,j^*$ は滑らかな多様体間の余次元を保存する引き戻しです。平坦な射に限らないため、ここでは Fulton, *Intersection Theory*, 2nd ed., §8.1 のグラフによる引き戻しを使います。

滑らかな多様体間の射 $g:A\to B$ に対して、そのグラフを $\Gamma_g:A\hookrightarrow A\times B$ とします。第二因子から平坦に引き戻した類へ、グラフに沿う [refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin)を適用します。

グラフは第一射影の切断です。局所的に $B$ の座標関数を $b_1,\ldots,b_d$、積の点を $(a,b)$ とすると、グラフの式は

$$
b_k(b)-b_k(g(a))=0\qquad(1\le k\le d)
$$

です。$B$ が滑らかなので独立な方程式となり、余次元 $\dim B=d$ の正則埋込みです。

引き戻しは積と合成に両立し、平坦な場合は既習の引き戻しと一致します。

必要な一般論は Fulton, *Intersection Theory*, 2nd ed., Theorems 6.2(c), 6.3（自己交叉公式・超過交叉公式）および §8.1（滑らかな多様体の交叉積の射影公式）です。ここでは任意の正則埋込みの超過交叉公式そのものは証明せず、その入力をこのブローアップに具体化します。

まず、[例外因子の法束](#prop-cyc12-exceptional-normal)と[線束との交叉演算の加法性](../CYC5/index.md#prop-cyc5-operations)から法束の第一Chern類は $-\xi$ です。Cartier因子の自己交叉公式を $j$ に適用すると、任意の $\beta\in CH^*(E)$ について

$$
j^*j_*\beta=-\xi\beta.
$$

また $f_*f^*\alpha=\alpha$ です。射影公式を $\alpha$ と $[Y]$ に適用すると $f_*f^*\alpha=\alpha f_*[Y]$ となり、中心外で同型なため関数体拡大次数は1で、[固有pushforwardの定義](../CYC3/index.md#def-cyc3-push)から $f_*[Y]=[X]$ です。

中心の余次元は $r$ ですが、逆像の余次元は1です。その差 $r-1$ を補正する束を、法束の自然な包含から作ります。第 $k$ チャートで $t_l,w$ を固定して $z_k$ を変化させると、局所式 $z_l=z_kt_l$ から

$$
\frac{\partial z_k}{\partial z_k}=1,\qquad
\left.\frac{\partial z_l}{\partial z_k}\right|_{t,w}=t_l
\quad(l\ne k).
$$

従って例外因子上で法方向のベクトルは $(1,(t_l)_{l\ne k})$ に比例して元の法束へ写ります（第 $k$ 成分が1です）。このため法束の包含は点ごとに単射です。

$$
0\longrightarrow\mathcal O_E(-1)
\longrightarrow q^*N\longrightarrow Q\longrightarrow0.
$$

各点の $\mathcal O_E(-1)$ は $N$ のファイバーに選ばれた直線なので、左の写像は部分束の包含です。商束 $Q$ の階数は $r-1$ です。この余分な法方向を集めた商束を超過束と呼びます。超過交叉公式を正方形 $f\circ j=i\circ q$ に適用すると、任意の $\gamma\in CH^*(Z)$ に対して

$$
f^*i_*\gamma
=j_*\big(c_{r-1}(Q)\,q^*\gamma\big).
$$

これは一般の公式の具体的な適用です。両辺の余次元の増加は $r$ で、右辺では $c_{r-1}$ が $r-1$、$j_*$ が1を加えています。

[Whitney和公式](../CYC6/index.md#thm-cyc6-whitney)をこの完全列に適用し、形式変数 $T$ で全Chern多項式を書くと

$$
(1-\xi T)c_T(Q)=q^*c_T(N).
$$

$T^{r-1}$ の係数を求めるため、$(1-\xi T)^{-1}=\sum_{k\ge0}\xi^kT^k$ をその次数まで用います。

$$
c_{r-1}(Q)=
\sum_{k=0}^{r-1}\xi^{r-1-k}q^*c_k(N).
$$

ここで $c_0(N)=1$ です。最高の $\xi$ の冪の係数が1であることが以下の分解に効きます。

<a id="thm-cyc12-blowup-chow"></a>

<!-- formal-statement-start -->
> **定理（滑らかな中心のブローアップのChow分解）**
>
> 滑らかな連結複素射影多様体 $X$ の滑らかな純余次元 $r\ge2$ の閉部分 $Z$ を中心とするブローアップ $f:Y\to X$ を取る。例外因子を $j:E\hookrightarrow Y$、その中心への射影を $q:E\to Z$ とし、商直線の射影束 $E=\mathbb P(N_{Z/X}^\vee)$ 上で $\xi=c_1(\mathcal O_E(1))$ とする。
>
> 任意の整数 $p$ に対して次の加法群の写像は同型である。

$$
\bigoplus_{l=1}^{r-1}CH^{p-l}(Z)
\oplus CH^p(X)\longrightarrow CH^p(Y),
$$

$$
((\gamma_l)_{l=1}^{r-1},\alpha)
\longmapsto f^*\alpha+
\sum_{l=1}^{r-1}j_*(\xi^{l-1}q^*\gamma_l).
$$
<!-- formal-statement-end -->

見取り図：中心の外で一致する類の差は例外因子から来ます。射影束公式の最高冪の項を超過交叉公式によって $X$ から来る類に置き換えると、残る $r-1$ 個の項が必要な生成元になります。独立性は $f_*$ と $j^*$ により係数を順に読み取ります。

<!-- proof-start -->
### 証明

まず $\delta\in CH^p(Y)$ を取ります。開集合 $U=X\setminus Z$ と $Y\setminus E$ は同型です。[Chow群の局所化完全列](../CYC4/index.md#thm-cyc4-localization)を $Z\subset X$ に適用すると、$\delta|_{Y\setminus E}$ に対応する $U$ 上の類を $X$ 上の $\alpha$ に持ち上げられます。制限と引き戻しの両立により $\delta-f^*\alpha$ は $Y\setminus E$ で零です。

次に[局所化完全列](../CYC4/index.md#thm-cyc4-localization)を $E\subset Y$ に適用します。$E$ の余次元は1なので

$$
\delta-f^*\alpha=j_*\beta,\qquad
\beta\in CH^{p-1}(E)
$$

と書けます。[射影束公式](../CYC6/index.md#thm-cyc6-projective-bundle-formula)を階数 $r$ の束 $N^\vee$ に適用し、

$$
\beta=\sum_{k=0}^{r-1}\xi^kq^*b_k,
\qquad b_k\in CH^{p-1-k}(Z)
$$

を得ます。最高冪の係数 $b_{r-1}$ は $CH^{p-r}(Z)$ に属します。超過交叉公式で $\gamma=b_{r-1}$ とすると

$$
f^*i_*b_{r-1}
=j_*(\xi^{r-1}q^*b_{r-1})
+\sum_{k=0}^{r-2}
j_*(\xi^k q^*(c_{r-1-k}(N)b_{r-1})).
$$

左辺は $X$ からの引き戻しです。これを使って最高冪を消し、$\alpha$ を $\alpha+i_*b_{r-1}$ に変え、低い冪の係数を $b_k-c_{r-1-k}(N)b_{r-1}$ に変えます。$l=k+1$ と置けば定理の表示となるので全射です。

次にこの表示が零とします。固有押し出しを行うと、$f_*f^*\alpha=\alpha$ です。一方 $f\circ j=i\circ q$ と[固有pushforwardの合成](../CYC3/index.md#prop-cyc3-push-compose)から $f_*j_*=i_*q_*$ であり、[射影束のファイバー次数](../CYC6/index.md#lem-cyc6-fiber-push)により

$$
q_*(\xi^{l-1}q^*\gamma_l)=0
\quad(1\le l\le r-1).
$$

実際 $l-1\le r-2$ で、ファイバー次元 $r-1$ より小さいからです。従って $\alpha=0$ です。残りの零関係に $j^*$ を掛け、上で得た等式 $j^*j_*\beta=-\xi\beta$ を代入すると

$$
0=-\sum_{l=1}^{r-1}\xi^l q^*\gamma_l
\quad\text{in }CH^p(E).
$$

ここに現れる冪は1から $r-1$ までなので射影束公式の一意性をそのまま使えます。すべての $\gamma_l$ が零となり、単射です。
<!-- proof-end -->

この分解は加法群の直和であって、直積環の表示ではありません。例外因子同士の積は、法束のChern類と中心への制限に依存します。

例えば滑らかな曲面の一点をブローアップすると $r=2,\ Z=\{P\}$ です。点のChow群は余次元0で $\mathbb Z$、他では零です。上の定理で $l=1$ の項だけがあり、余次元1で新しい生成元 $j_*[\mathbb P^1]=[E]$ が一つ増えます。余次元0と2の加法群は変化しません。

## 4. 射影平面の一点ブローアップ

$X=\mathbb P^2,\ Z=\{P\}$ とし、$Y$ をそのブローアップとします。点 $P$ を通らない直線の逆像の類を $H$、例外因子の類も記号 $E$ で表します。$H$ は元の超平面類の引き戻しです。$o$ を $P$ 以外の点の逆像の零サイクル類とします。交叉行列とは、因子類の基底の各組について積の次数を成分に持つ行列です。

<a id="thm-cyc12-plane-blowup"></a>

<!-- formal-statement-start -->
> **定理（射影平面の一点ブローアップの交叉環）**
>
> 複素射影平面の一点のブローアップ $Y$ で、$H$ を超平面類の引き戻し、$E$ を例外因子の類とする。すると

$$
CH^*(Y)=\mathbb Z[H,E]/(HE,H^2+E^2).
$$

> $H^2$ は次数1の点類である。基底 $(H,E)$ における交叉数の行列は

$$
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

> サイクル類写像は次数を2倍にする環同型を $CH^*(Y)$ から $H^{2*}(Y^{an};\mathbb Z)$ へ与え、奇数次数のコホモロジーは零である。
<!-- formal-statement-end -->

見取り図：加法基底は[ブローアップのChow分解](#thm-cyc12-blowup-chow)から得ます。$H$ は例外因子から離れた直線、$E^2$ は法束の次数を使って求めます。位相側は中心の近傍と中心以外を分け、貼り合わせで群を計算します。

<!-- proof-start -->
### 証明

$CH^0(Y)=\mathbb Z[Y]$、$CH^1(Y)=\mathbb ZH\oplus\mathbb ZE$、$CH^2(Y)=\mathbb Zo$ は[ブローアップのChow分解](#thm-cyc12-blowup-chow)の $r=2$ の場合です。$P$ を通らない二本の異なる直線の逆像は、中心外で同型な一点で係数1で交わるので $H^2=o$。また、どちらの直線も例外因子と交わらず $HE=0$ です。

[例外因子の法束](#prop-cyc12-exceptional-normal)により $N_{E/Y}=\mathcal O_{\mathbb P^1}(-1)$ です。自己交叉公式と [Cartier因子と交叉積](../CYC9/index.md#prop-cyc9-divisor-product)から

$$
E^2=j_*c_1(\mathcal O_E(-1))[E].
$$

$\mathcal O(1)$ の第一Chern演算は一点を切り出すため、[線束との交叉演算の加法性](../CYC5/index.md#prop-cyc5-operations)を $\mathcal O(1)\otimes\mathcal O(-1)=\mathcal O$ に適用すると $c_1(\mathcal O(-1))=-c_1(\mathcal O(1))$ です。右辺は例外因子上の一点の負の類の押し出しになります。$f_*:CH^2(Y)\to CH^2(X)$ は分解と $f_*f^*=1$ によって同型です。例外因子上の一点は $P$ に次数1で写るので、その類は $o$ と一致します。従って $E^2=-o$ です。

環の表示では $H^3=-HE^2=0,\ E^3=-H^2E=0$ なので、全ての多項式は $1,H,E,H^2$ の整数線形結合へ還元されます。これらは上で得た加法基底なので、余分な関係はありません。

位相側を計算します。$P=[0:0:1]$ と座標を取り、$U=Y^{an}\setminus E^{an}$ とします。$U$ は $\mathbb P^2(\mathbb C)\setminus\{P\}$ と同相で、次の変形で直線 $z=0$ に変形レトラクトします。

$$
[x:y:z]\longmapsto[x:y:(1-t)z],
\qquad 0\le t\le1.
$$

$(x,y)$ は同時に零でないので全時刻で定義されます。直線上の点は固定されます。

$V$ を $P$ の座標近傍 $z\ne0$ にある小さな開球のブローアップとします。これは方向直線の中のベクトルのノルムが半径未満である集合で、ベクトルを $1-t$ 倍する変形によって $E^{an}\simeq\mathbb P^1(\mathbb C)$ に変形レトラクトします。$U\cap V$ は原点を除いた開球と同相で、半径を一定の正値に変形すると $S^3$ に変形レトラクトします。

[変形レトラクトのホモトピー同値](../../../幾何系/ATOP/ATOP3/index.md#thm-atop3-deformation-equivalence)により、$U,V$ はそれぞれ2次元球面のホモロジー、$U\cap V$ は3次元球面のホモロジーを持ちます。[Mayer–Vietoris完全列](../../../幾何系/ATOP/ATOP20/index.md#thm-atop20-mayer-vietoris)にこの開被覆を代入します。次数2では

$$
0=H_2(U\cap V)
\longrightarrow \mathbb Z^2
\longrightarrow H_2(Y^{an})
\longrightarrow H_1(U\cap V)=0.
$$

従って $H_2(Y^{an})$ は $\mathbb Z^2$ です。次数4と3の部分は

$$
0\longrightarrow H_4(Y^{an})
\longrightarrow\mathbb Z\longrightarrow0
\longrightarrow H_3(Y^{an})\longrightarrow0.
$$

従って $H_4=\mathbb Z,\ H_3=0$ です。次数1と0では

$$
0\longrightarrow H_1(Y^{an})
\longrightarrow\mathbb Z
\xrightarrow{(1,-1)}\mathbb Z^2
\longrightarrow H_0(Y^{an})\longrightarrow0.
$$

中央の写像は単射で余核は $\mathbb Z$ なので $H_1=0,H_0=\mathbb Z$ です。次数5以上では完全列の周囲の項がすべて零です。[コホモロジーの普遍係数定理](../../../幾何系/ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)ではホモロジーがすべて自由なのでExt項が消え、同じ階数を持つ自由コホモロジー群を得ます。

最後に整数係数で同型かを確認します。$\operatorname{cl}(H),\operatorname{cl}(E)$ を $u,v$ とすると、[サイクル類写像の積との両立](../CYC10/index.md#thm-cyc10-ring-map)からその交叉数は $1,0,-1$ です。任意の $w\in H^2(Y^{an};\mathbb Z)$ に対して

$$
w'=w-\langle wu,[Y^{an}]\rangle u
+\langle wv,[Y^{an}]\rangle v
$$

は $u,v$ の両方と交叉数零です。ここで $u,v$ の有理線形関係 $Au+Bv=0$ を $u,v$ とそれぞれ掛けて基本類上で評価すれば $A=0,-B=0$ です。従って階数2の有理化した群の基底となります。$w'=au+bv$ と有理係数で書き、その交叉数が両方零であることを使うと

$$
0=\langle w'u,[Y^{an}]\rangle=a,\qquad
0=\langle w'v,[Y^{an}]\rangle=-b.
$$

よって $w'$ は有理化した群で零であり、整数係数の群が自由なので整数係数でも零です。すなわち $u,v$ は整数基底です。

余次元0の単位元は位相の単位元へ移り、点類 $o$ は第1節で導いた次数の評価式により基本類上で1となる $H^4$ の生成元へ移ります。ここでは [Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)を閉じた複素向きの実4次元多様体に整数係数で適用しています。全次数で同型であり、積を保存するので環同型です。
<!-- proof-end -->

例えば $P$ を通る直線の全変換は、狭義変換（中心以外の逆像の閉包）と例外因子の和です。局所的に直線を $y=0$ とすれば第1チャートで $y=xt$ なので、因子として $x=0$ と $t=0$ がそれぞれ係数1で現れます。狭義変換の類は $H-E$ です。

$$
(H-E)^2=H^2-2HE+E^2=0,
$$

$$
(H-E)E=HE-E^2=o.
$$

つまり中心を通る異なる直線の狭義変換は交わらず、例外因子とは方向を表す一点で交わります。負の自己交叉は負の個数の点を数えたのではなく、曲線を自身と交叉させるとき法束の次数が $-1$ になった結果です。

## 5. 演習と詳細解答

<a id="ex-cyc12-a1"></a>

### CYC12-A1 射影空間の積の基底

- Level: A

$X=\mathbb P^2\times\mathbb P^1$ とし、各因子の超平面類の引き戻しを $a,b$ とする。$CH^2(X)$ の基底と $CH^3(X)$ の基底を求め、$(a+b)^3$ を計算せよ。

<!-- solution-start -->
### 詳細解答

[射影空間の積のChow環と比較](#thm-cyc12-projective-product)を $m=2,n=1$ に適用すると $a^3=b^2=0$ です。余次元2の単項式は $a^2,ab,b^2$ のうち最初の二つ、余次元3は $a^2b$ だけが基底となります。

$$
(a+b)^3=a^3+3a^2b+3ab^2+b^3=3a^2b.
$$

独立な超平面を第一因子で二つ、第二因子で一つ切るので $a^2b$ は一点の類で次数1です。
<!-- solution-end -->

<a id="ex-cyc12-a2"></a>

### CYC12-A2 積曲面の交叉数

- Level: A

$\mathbb P^1\times\mathbb P^1$ の二つのファイバー類を $a,b$ とする。$D=3a-2b,\ F=4a+b$ について $\deg(DF)$ と $\deg(D^2)$ を求めよ。

<!-- solution-start -->
### 詳細解答

[積のChow環](#thm-cyc12-projective-product)で $a^2=b^2=0,\ \deg(ab)=1$ です。分配法則を使うと

$$
DF=12a^2+3ab-8ab-2b^2=-5ab.
$$

$$
D^2=9a^2-12ab+4b^2=-12ab.
$$

よって交叉数はそれぞれ $-5,-12$ です。$D$ は形式的な因子類であり、有効因子であることは仮定していません。
<!-- solution-end -->

<a id="ex-cyc12-a3"></a>

### CYC12-A3 原点の方向

- Level: A

$\mathbb A^2$ の原点のブローアップで $(x,y)=(2,6)$ に対応する射影座標を求めよ。また $y=3x$ の狭義変換と例外因子の交叉を第1チャートで求めよ。

<!-- solution-start -->
### 詳細解答

原点以外では $[u:v]=[x:y]$ なので $[2:6]=[1:3]$ です。第1チャートでは $y=xt$ で、直線の方程式は $x(t-3)=0$ になります。中心外では $x\ne0$ だから $t=3$、閉包も $t=3$ です。

例外因子は $x=0$ なので交叉点は $(x,t)=(0,3)$。局所環で二つの方程式 $x,t-3$ による商は $\mathbb C$ で長さ1です。[正則な引き戻しにおける交叉の基本サイクル](../CYC9/index.md#prop-cyc9-regular-restriction)により係数は1です。
<!-- solution-end -->

<a id="ex-cyc12-a4"></a>

### CYC12-A4 余次元と例外項

- Level: A

滑らかな複素射影3次元多様体 $X$ の一点 $P$ をブローアップして $Y$ を得る。$CH^p(Y)$ の加法群で $X$ にない直和因子が増える余次元を全て求めよ。

<!-- solution-start -->
### 詳細解答

[ブローアップのChow分解](#thm-cyc12-blowup-chow)で $r=3$ とすると例外項は

$$
CH^{p-1}(P)\oplus CH^{p-2}(P).
$$

点のChow群は $CH^0(P)=\mathbb Z$ であり他の余次元では零です。従って $p=1$ で第一項、$p=2$ で第二項が $\mathbb Z$ になります。余次元0と3には追加されません。
<!-- solution-end -->

<a id="ex-cyc12-b1"></a>

### CYC12-B1 射影平面のブローアップの交叉

- Level: B

$\mathbb P^2$ の一点のブローアップで $D=4H-2E,\ F=3H-E$ とする。$\deg(D^2)$、$\deg(DF)$、$\deg(DE)$ を求めよ。

<!-- solution-start -->
### 詳細解答

[射影平面の一点ブローアップの交叉環](#thm-cyc12-plane-blowup)により $H^2=o,\ HE=0,\ E^2=-o$ です。展開すると

$$
D^2=16H^2-16HE+4E^2=12o,
$$

$$
DF=12H^2-10HE+2E^2=10o,
$$

$$
DE=4HE-2E^2=2o.
$$

$\deg o=1$ なので答えは $12,10,2$ です。例外因子の係数が負であっても、その法束の次数も負なので $DE$ の次数は正となります。
<!-- solution-end -->

<a id="ex-cyc12-b2"></a>

### CYC12-B2 曲線を中心とする場合

- Level: B

滑らかな複素射影3次元多様体 $X$ の滑らかな連結曲線 $C$ をブローアップする。$CH^1(Y),CH^2(Y)$ の分解を書き、例外因子を押し出す写像がその追加項を消すことを示せ。

<!-- solution-start -->
### 詳細解答

$C$ の余次元は2です。[ブローアップのChow分解](#thm-cyc12-blowup-chow)で $r=2$ とすると

$$
CH^1(Y)=f^*CH^1(X)\oplus j_*q^*CH^0(C),
$$

$$
CH^2(Y)=f^*CH^2(X)\oplus j_*q^*CH^1(C).
$$

$CH^0(C)=\mathbb Z[C]$ ですが $CH^1(C)$ は曲線の零サイクルのChow群で、一般には次数だけでは決まりません。

$E\to C$ のファイバーは射影直線で相対次元1です。[射影束のファイバー次数](../CYC6/index.md#lem-cyc6-fiber-push)の $r=2,j=0$ を使うと $q_*q^*\gamma=0$ です。よって

$$
f_*j_*q^*\gamma=i_*q_*q^*\gamma=0.
$$

$f_*f^*\alpha=\alpha$ なので、押し出しは基底側の項のみを取り出します。
<!-- solution-end -->

<a id="ex-cyc12-b3"></a>

### CYC12-B3 超過交叉の最高冪

- Level: B

中心の余次元が3の場合、超過束 $Q$ の $c_2(Q)$ を $\xi,c_1(N),c_2(N)$ で表し、$j_*(\xi^2q^*\gamma)$ を $X$ からの引き戻しと低い冪の和で表せ。

<!-- solution-start -->
### 詳細解答

第3節の法束の完全列に [Whitney和公式](../CYC6/index.md#thm-cyc6-whitney)を適用します。$T^2$ までで

$$
(1-\xi T)^{-1}=1+\xi T+\xi^2T^2\pmod{T^3}
$$

です。これは形式的な級数であり、解析的な極限は使っていません。$q^*c_T(N)$ を掛け、$T^2$ の係数を拾うと

$$
c_2(Q)=q^*c_2(N)+\xi q^*c_1(N)+\xi^2.
$$

超過交叉公式を $\gamma\in CH^d(Z)$ に適用し、両辺の余次元 $d+3$ を確認してから移項すると

$$
\begin{aligned}
j_*(\xi^2q^*\gamma)={}&f^*i_*\gamma\\
&-j_*(q^*(c_2(N)\gamma))\\
&-j_*(\xi q^*(c_1(N)\gamma)).
\end{aligned}
$$

最高冪が消え、低い冪だけが残りました。これが[ブローアップのChow分解](#thm-cyc12-blowup-chow)の全射性で用いた操作です。
<!-- solution-end -->

<a id="ex-cyc12-b4"></a>

### CYC12-B4 整数基底の検査

- Level: B

階数2の自由アーベル群 $L$ に整数値双線形形式があり、有理係数へ拡張すると非退化であるとする。$u,v\in L$ の交叉行列が $\operatorname{diag}(1,-1)$ なら $u,v$ が整数基底となることを示せ。交叉行列が $\operatorname{diag}(4,-1)$ なら結論は必ず成立するか。

<!-- solution-start -->
### 詳細解答

形式を $(\ ,\ )$ と書きます。最初の場合、$Au+Bv=0$（$A,B\in\mathbb Q$）を右から $u,v$ と組み合わせると $A=0,-B=0$ です。従って階数2の有理化 $L\otimes_{\mathbb Z}\mathbb Q$ の基底になります。$w\in L$ とすると

$$
w_0=w-(w,u)u+(w,v)v
$$

について

$$
(w_0,u)=(w,u)-(w,u)=0,
$$

$$
(w_0,v)=(w,v)-(w,v)=0.
$$

$w_0=au+bv$ と有理係数で展開すると $(w_0,u)=a$、$(w_0,v)=-b$ ですから $a=b=0$ です。$L$ は自由で有理化の写像が単射だから $w_0=0$ です。整数係数で $w$ が表せます。

後半は $L=\mathbb Z^2$ に標準行列 $\operatorname{diag}(1,-1)$ の形式を入れ、$u=(2,0),v=(0,1)$ を取ると、二元の交叉行列は $\operatorname{diag}(4,-1)$ です。しかし $(1,0)$ は整数線形結合で表せません。行列式が非零というだけでは有理基底しか保証されず、整数係数では指数2の部分群しか張らないことがあります。
<!-- solution-end -->

<a id="ex-cyc12-c1"></a>

### CYC12-C1 異なる二点をブローアップした曲面

- Level: C

$\mathbb P^2$ の異なる二点 $P_1,P_2$ を順にブローアップした曲面 $Y$ を考える。$H$ を元の直線類の引き戻し、$E_1,E_2$ を例外因子の類とする。余次元1の加法基底と交叉行列を求めよ。二点を結ぶ直線の狭義変換 $L$ の類と自己交叉数を求め、二つの例外因子との交叉数も求めよ。

<!-- solution-start -->
### 詳細解答

第1のブローアップ後、$P_2$ は第1の例外因子の外にある一点に対応します。従って第2のブローアップでも滑らかな一点が中心です。[ブローアップのChow分解](#thm-cyc12-blowup-chow)を二回適用すると余次元1の基底は $(H,E_1,E_2)$、余次元2の群は一点の類 $o$ が生成する $\mathbb Z$ です。

二つの中心を避ける直線の逆像は例外因子を避けます。また二つの例外因子は異なる点の逆像なので互いに交わりません。従って $HE_1=HE_2=E_1E_2=0$ です。二本の一般の直線の交叉は一点で、$H^2=o$ です。各中心近傍は一点ブローアップと同じチャートを持ち、[例外因子の法束](#prop-cyc12-exceptional-normal)は $\mathcal O(-1)$ です。各例外因子の包含に $j^*j_*\beta=-\xi\beta$ を適用します。ファイバー上の $\xi$ の次数は1なので $E_1^2=E_2^2=-o$ です。従って交叉数の行列は

$$
\begin{pmatrix}
1&0&0\\0&-1&0\\0&0&-1
\end{pmatrix}.
$$

二点を結ぶ直線は各点で位数1の局所方程式を持つので、全変換は狭義変換と各例外因子をそれぞれ一回ずつ含みます。第1チャートの式 $y=xt$ の二因子の係数がいずれも1であった計算を、各中心の座標に適用したものです。従って $L=H-E_1-E_2$ です。

$$
L^2=H^2+E_1^2+E_2^2=-o.
$$

$$
LE_1=-E_1^2=o,\qquad LE_2=-E_2^2=o.
$$

次数を取ると、自己交叉数は $-1$、各例外因子との交叉数は1です。
<!-- solution-end -->

## 6. まとめ

射影空間の積や射影平面の一点ブローアップでは、整数係数でもサイクル類写像は環同型になります。ブローアップで新しい因子が生じる理由は中心の法方向が射影空間として残るためであり、その自己交叉の符号は法束に由来します。

一般の多様体に戻ると、Chow類の全てをコホモロジーだけで区別できるとは限りません。今回の基底による比較は、サイクル類写像の像と核を考える際の具体的な出発点になります。

参考：W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, §6.3, §6.7, §8.1（超過交叉・ブローアップ・滑らかな多様体の交叉積）。
