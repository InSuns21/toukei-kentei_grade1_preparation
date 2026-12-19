# SURG4 中間次元の交叉形式・手術核と双対性

## 1. 中間次元では何が変わるか

$M^{2k}$ を閉連結向き付き滑らかな多様体、$k\ge2$ とします。[低次ホモトピー群の安定範囲](../SURG2/index.md#thm-surg2-stable-range) では $p<q-1$ が重要でした。ところが $p=q=k$ ではこの不等式は成立しません。中間次元の球面を消すと、相手の球面との交叉も変わります。

まず $H_k(M;\mathbb Z)$ を有限位数の元全体がなす部分群 $\operatorname{Tor}H_k(M;\mathbb Z)$（ねじれ部分群）で割った自由アーベル群を $L$ と書きます。滑らかな閉多様体ではホモロジーは有限生成です（[ATOP42 の有限生成性の説明](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity)）。[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) の同型を $D_M:H^k(M;\mathbb Z)\to H_k(M;\mathbb Z)$ と書きます。$a=D_M^{-1}x$ はホモロジー類 $x$ と双対なコホモロジー類です。

基本類を $[M]$、コホモロジー類のホモロジー類への評価を $\langle-,-\rangle$、コホモロジー類の積を $\smile$ と書きます。既習の [ホモロジー類の交叉対](../../ATOP/ATOP42/index.md#def-atop42-intersection-pairing) を二つの中間次元類に適用します。整数値なので、例えば $mx=0$ なら $mJ_M(x,y)=0$ から $J_M(x,y)=0$ となり、ねじれ元を加えても値は変わりません。二つの入力のそれぞれについて加法と整数倍を保つ整数値の写像を整数値双線形形式と呼びます。ここではこの交叉対を自由部分に降ろしたものがその形式です。

<a id="def-surg4-middle-pairing"></a>

<!-- formal-statement-start -->
> **定義（偶数次元の中間交叉格子）**
> 閉連結向き付き滑らかな $2k$ 次元多様体 $M$ の自由アーベル群 $L=H_k(M;\mathbb Z)/\operatorname{Tor}H_k(M;\mathbb Z)$ と、その上の整数値双線形形式
>
$$
\lambda(x,y)=\langle D_M^{-1}\tilde x\smile D_M^{-1}\tilde y,[M]\rangle
$$
>
> の組を中間交叉格子という。$\tilde x,\tilde y$ は商における任意の代表元とする。
<!-- formal-statement-end -->

## 2. 交叉の符号と整数双対

二つの向き付き $k$ 次元部分多様体が横断的に交われば、各交点では接空間の基底を二組並べた向きが周囲と一致するかを調べます。順番を入れ替えるには $k$ 本の基底ベクトルをもう一組の $k$ 本の向こう側まで動かすので、$k^2$ 回の交換が必要です。

形式の二つの入力を交換して値が等しいとき対称、全ての自己交叉が零のとき交代的といいます。自由アーベル群 $L$ の整数双対 $\operatorname{Hom}(L,\mathbb Z)$ は $L$ から整数への群準同型の全体です。各 $x$ に汎関数 $y\mapsto\lambda(x,y)$ を対応させる写像が同型であることを単模性といいます。4次元の場合は既習の [整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) で扱いました。

<a id="thm-surg4-parity-duality"></a>

<!-- formal-statement-start -->
> **定理（中間交叉格子の符号と単模性）**
> 閉連結向き付き滑らかな $2k$ 次元多様体の中間交叉格子 $(L,\lambda)$ は
>
$$
\lambda(y,x)=(-1)^k\lambda(x,y)
$$
>
> を満たす。$k$ が偶数なら対称、奇数なら交代的（全ての $x$ で $\lambda(x,x)=0$）である。写像 $x\mapsto\lambda(x,-)$ は $L$ から $\operatorname{Hom}(L,\mathbb Z)$ への同型である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[cup積の次数付き可換性](../../ATOP/ATOP31/index.md#thm-atop31-graded-commutativity) を次数 $k,k$ に適用すると、二つの因子の交換で符号 $(-1)^{k^2}=(-1)^k$ が掛かります。基本類で評価すれば最初の等式です。奇数なら $\lambda(x,x)=-\lambda(x,x)$ なので $2\lambda(x,x)=0$。値が整数であるため零となります。

単模性（整数双対への同型）は [整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) の証明を一般の次数で実行します。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) により

$$
0\to\operatorname{Ext}(H_{k-1}(M),\mathbb Z)
\to H^k(M;\mathbb Z)
\xrightarrow{\ e\ }\operatorname{Hom}(H_k(M),\mathbb Z)\to0.
$$

$H_{k-1}(M)$ は有限生成で、自由部分の $\operatorname{Ext}(-,\mathbb Z)=\operatorname{Ext}^1_{\mathbb Z}(-,\mathbb Z)$ は零、有限巡回成分 $\mathbb Z/m$ の Ext は $\mathbb Z/m$ です。後者は自由分解 $0\to\mathbb Z\xrightarrow{m}\mathbb Z\to\mathbb Z/m\to0$ を整数双対にした写像の余核です。整数双対を取っても中央の写像は $m$ 倍なので、余核は $\mathbb Z/m\mathbb Z$ となります。従って左端は有限群、右端は自由群なので、$e$ の核はちょうどねじれ部分です。

[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) はねじれ部分も同型に移すため、$D_M^{-1}$ と $e$ を合成して商へ降ろすと、$L\to\operatorname{Hom}(L,\mathbb Z)$ の同型が得られます。[cup積とcap積の評価関係](../../ATOP/ATOP35/index.md#thm-atop35-cup-evaluation) によれば、この同型は $x$ を $y\mapsto\lambda(y,x)$ に送ります。先の交換符号から $(-1)^k$ 倍すれば $x\mapsto\lambda(x,y)$ となり、これも同型です。
<!-- proof-end -->

<!-- definition-example-start: def-surg4-middle-pairing -->
**定義の確認**：球面の積。

直接例として $M=S^k\times S^k$ に積の向きを入れ、$a=[S^k\times\{v\}],b=[\{u\}\times S^k]$ を取ります。[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology) で $L=\mathbb Za\oplus\mathbb Zb$ です。異なる点を固定した平行な球面は元とホモロジー同値で交わらないため $\lambda(a,a)=\lambda(b,b)=0$。二つの因子は一点で横断的に交わり、接基底を積の順に並べると正です。[横断交叉とcup積の一致](../../ATOP/ATOP42/index.md#thm-atop42-geometric-intersection) から

$$
\lambda(a,b)=1,\qquad
\lambda(b,a)=(-1)^k.
$$

ここで交叉行列とは、順序付き基底 $(a,b)$ の第 $i$ 元と第 $j$ 元の交叉数を第 $(i,j)$ 成分とする行列 $G$ です。従って

$$
G=\begin{pmatrix}0&1\\(-1)^k&0\end{pmatrix}.
$$

任意の $x=ra+sb$ と $y=ua+vb$ に双線形性を適用すれば

$$
\begin{aligned}
\lambda(x,y)
&=ru\lambda(a,a)+rv\lambda(a,b)\\
&\quad+su\lambda(b,a)+sv\lambda(b,b)\\
&=rv+(-1)^ksu\\
&=\begin{pmatrix}r&s\end{pmatrix}G
\begin{pmatrix}u\\v\end{pmatrix}.
\end{aligned}
$$

つまり整数双対写像を双対基底で表す列は $G^{\mathsf T}(r,s)^{\mathsf T}$ です。行列式は $-(-1)^k=\pm1$ で、整数逆行列を持つのでこの写像は整数上でも同型になります。ここで $M$ は閉連結向き付き滑らかな偶数次元多様体であり、上の群はねじれを持ちません。整数係数の二つの類をこの基底で展開すれば、交叉数は上の基底展開のとおり整数値の双線形評価になります。従って中間交叉格子の定義の条件を満たしています。
<!-- definition-example-end -->

このように両方の自己交叉が零で相互交叉が単位となる組を双曲対と呼びます。

## 3. 標構付き球面を消すための直交補空間

[埋め込み球面の手術可能性](../SURG3/index.md#thm-surg3-framed-criterion) に従い、$e:S^k\hookrightarrow M$ が標構付きで、手術データを $\phi:S^k\times D^k\hookrightarrow M$ とします。$e_*$ はホモロジーの誘導写像、$x=e_*[S^k]$ は芯の類です。

管状近傍内で $S^k\times\{0\}$ を $S^k\times\{v\}$（$0<\|v\|<1$）へ平行移動すると、両者は交わりません。次の写像が両者を結ぶホモトピーです。

$$
(u,t)\mapsto\phi(u,tv),\qquad 0\le t\le1.
$$

[横断交叉とcup積の一致](../../ATOP/ATOP42/index.md#thm-atop42-geometric-intersection) により $\lambda(x,x)=0$ です。つまり標構付きの芯は自己交叉が零です。逆向きはこの議論からは従いません。

以下では有理係数を使います。整数係数からの変更は、整数の非零元で分母を払う操作です。特異鎖の境界は整数線形なので、有理サイクルは共通分母を掛けると整数サイクルになります。有理境界の関係も同様に分母を払えます。従ってホモロジーは整数ホモロジーを有理化したものです。

$$
H_j(X,A;\mathbb Q)\cong H_j(X,A;\mathbb Z)\otimes_{\mathbb Z}\mathbb Q.
$$

これによりねじれは消えます。コンパクトな滑らかな多様体とその境界対ではホモロジー群は有限生成です。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) でも、有理係数なら Ext が零になります（有限巡回成分では非零整数倍が $\mathbb Q$ 上で可逆であり、自由成分でも零）。整数係数の Ext は有限群で有理化により消えます。従ってコホモロジーも整数係数の有理化で得られます。これは境界対の相対鎖についても成り立ちます。

cup積、cap積、基本類による評価は鎖・コチェインの式を有理数へ拡張して得られるので、既習の整数係数の双対性と評価公式はここで使う有理係数でも成立します。例えば整数係数のcap積による同型を有理化すれば、[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) および [Poincaré–Lefschetz双対性](../../ATOP/ATOP37/index.md#thm-atop37-pl-duality) の有理係数での同型になります。

$V=H_k(M;\mathbb Q)$ とし、同じ記号 $\lambda$ で有理数へ拡張した交叉形式を表します。$x^\perp=\{y\in V:\lambda(x,y)=0\}$ と書きます。これは芯と代数的に交わらない類の空間です。

<a id="thm-surg4-middle-surgery"></a>

<!-- formal-statement-start -->
> **定理（中間次元手術の直交商）**
> $k\ge2$ とし、閉連結向き付き滑らかな $2k$ 次元多様体 $M$ に標構付き $k$ 球面の手術データを取る。$x\in H_k(M;\mathbb Q)$ を芯の類とし、$x\ne0$ とする。出口を $N$ とする。
> このとき $H_k(N;\mathbb Q)$ の交叉形式は、$x^\perp/\mathbb Qx$ に誘導される形式と同型である。従って中間次元の Betti 数（有理ホモロジーの次元）は2だけ減少する。
<!-- formal-statement-end -->

見取り図：芯の近傍を除いた共通部分 $C$ では、芯と交わらない類だけが残ります。貼り直した円板によって芯の平行コピーが境界になり、その1次元をさらに割ります。両者の交叉数が一致することは手術跡の双対性で確認します。

<!-- proof-start -->
### 証明

**1. 共通部分のホモロジー。** $T=\phi(S^k\times D^k)$、$C=M\setminus\operatorname{int}T$ とします。係数は全て $\mathbb Q$ とし、$H_j$ と略記します。

カラー近傍を使った [切除定理](../../ATOP/ATOP19/index.md#thm-atop19-excision) と、[相対双対類の構成](../../ATOP/ATOP42/index.md#thm-atop42-relative-dual) で確認した相対積の鎖同値（Eilenberg–Zilber の鎖写像を相対鎖の商に降ろす操作）、[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology) で

$$
H_j(M,C)\cong H_j(S^k\times D^k,S^k\times S^{k-1})
\cong H_{j-k}(S^k).
$$

相対積の鎖複体では円板対のホモロジーは次数 $k$ にだけ $\mathbb Q$ があるので、この次数移動が得られます。従って $H_{k+1}(M,C)=H_1(S^k)=0$、$H_k(M,C)=H_0(S^k)=\mathbb Q$ です。

この最後の群は、固定点の法円板の相対基本類で生成されます。[部分多様体の相対双対類](../../ATOP/ATOP42/index.md#def-atop42-relative-dual) をこの法円板に評価すると1です。[相対双対類の存在とcapによる復元](../../ATOP/ATOP42/index.md#thm-atop42-relative-dual) によりその絶対像は $D_M^{-1}x$ です。従って $H_k(M)\to H_k(M,C)$ の係数は $y$ をこの絶対像で評価した $\langle D_M^{-1}x,y\rangle=\lambda(y,x)$ です（法円板の向きを逆に取れば全体の符号が逆になります）。

この核は [中間交叉格子の符号と単模性](#thm-surg4-parity-duality) の交換符号により $x^\perp$ と一致します。[相対ホモロジーの長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact)

$$
0\to H_k(C)\xrightarrow{i_M} H_k(M)\to H_k(M,C)
$$

から $i_M$ は単射で像は $x^\perp$ です。

**2. 貼付による商。** 出口は $N=C\cup(D^{k+1}\times S^{k-1})$ です。再び切除し、円板対の次数が $k+1$ であることを使うと

$$
H_j(N,C)\cong H_{j-k-1}(S^{k-1}).
$$

従って $H_{k+1}(N,C)=\mathbb Q$、$H_k(N,C)=0$。対の長完全列は

$$
\mathbb Q\xrightarrow{\partial}H_k(C)
\xrightarrow{i_N}H_k(N)\to0.
$$

左端の生成元は $D^{k+1}\times\{v\}$ です。その境界は貼付面の $S^k\times\{v\}$ です。$M$ の中では元の芯と同じ類 $x$ なので、先の単射 $i_M$ により $\operatorname{im}\partial$ はちょうど $\mathbb Qx$ に対応します。$x\ne0$ によりこの像は1次元です。これで群の同型 $H_k(N)\cong x^\perp/\mathbb Qx$ が得られました。

**3. 交叉形式の一致。** [手術跡の境界と逆手術](../SURG1/index.md#thm-surg1-trace-boundary) により手術跡 $W$ は次元 $2k+1$、境界は $(-M)\sqcup N$ です。包含で誘導される写像 $H_k(\partial W)\to H_k(W)$ の核に注目します。この核は [相対ホモロジーの長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) により $H_{k+1}(W,\partial W)$ からの境界写像の像です。

[Poincaré–Lefschetz双対性](../../ATOP/ATOP37/index.md#thm-atop37-pl-duality) を次数 $k$ に適用すれば、各相対類は $\alpha\frown[W,\partial W]$ と書けます。ここで $\alpha\in H^k(W;\mathbb Q)$、$\frown$ はcap積で、次数は $(2k+1)-k=k+1$ です。[cap積の境界公式](../../ATOP/ATOP35/index.md#thm-atop35-boundary) により、その境界は符号を除いて $i^*\alpha\frown[\partial W]$ です。ここで $i:\partial W\to W$ は包含です。

従って核の二つの類の双対コホモロジー類は符号を除いて $i^*\alpha,i^*\beta$ と書けます。その交叉数は

$$
\langle i^*(\alpha\smile\beta),[\partial W]\rangle
=\langle\alpha\smile\beta,i_*[\partial W]\rangle=0.
$$

最後の等号は [相対基本類の存在一意性と境界の誘導向き](../../ATOP/ATOP37/index.md#thm-atop37-relative-fundamental) と長完全列により $i_*[\partial W]=0$ だからです。すなわち包含の核の任意の二類の交叉数は零です。

$u,v\in H_k(C)$ を取ります。共通部分は $W$ 内で円筒 $C\times[0,1]$ を持つので、境界上の組 $(i_Mu,-i_Nu)$ と $(i_Mv,-i_Nv)$ は $H_k(W)$ で零になります。境界の向きは $-M$ と $N$ なので、これら二類の交叉数は

$$
-\lambda_M(i_Mu,i_Mv)+\lambda_N(i_Nu,i_Nv)=0.
$$

この等式により先の商同型が交叉形式も保存します。$\lambda(x,x)=0$ と $x^\perp$ の定義から、代表に $x$ の倍数を加えても値は変わりません。

**4. 次元。** [中間交叉格子の符号と単模性](#thm-surg4-parity-duality) で有理係数の形式は非退化です。$x\ne0$ なら $\lambda(x,-)$ は非零の線形汎関数であり、核の次元は $\dim V-1$。さらに $\mathbb Qx$ を割るので $\dim H_k(N)=\dim V-2$ となります。
<!-- proof-end -->

この計算は手術が実行可能で芯の有理類が非零であることを仮定しています。零類を手術するときは長完全列の別の項が関係し、2減るとは言えません。また有理係数では整数ねじれを見ていません。

## 4. 次数1写像の核と双対性

同じ次元の閉向き付き連結多様体の間の連続写像 $f:M\to P$ が次数1であるとは、整数係数の基本類を $f_*[M]=[P]$ と送ることです。$f_*$ はホモロジーの誘導写像、$f^*$ はコホモロジーの引戻しです。前節で説明した有理係数への拡張で $D_P^{-1}$、$D_M$ も有理係数の双対同型として使います。ここでは有理係数で、写像によって消える中間類の核 $K=\ker(f_*:H_k(M;\mathbb Q)\to H_k(P;\mathbb Q))$ を考えます。法データの保存条件は後の講義で扱います。

<a id="thm-surg4-degree-one-kernel"></a>

<!-- formal-statement-start -->
> **定理（次数1写像の中間ホモロジー核の直交分解）**
> $M,P$ を閉連結向き付き滑らかな $2k$ 次元多様体、$f:M\to P$ を連続な次数1写像とする。有理係数で $s=D_M f^* D_P^{-1}$ と置くと $f_*s=1$ であり、
>
$$
H_k(M;\mathbb Q)=sH_k(P;\mathbb Q)\oplus\ker f_*
$$
>
> は交叉形式について直交分解である。第一因子の形式は $P$ の形式と同型であり、第二因子の制限形式は非退化である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$u\in H_k(P;\mathbb Q),v\in H_k(M;\mathbb Q)$ とし、$a=D_P^{-1}u$、$b=D_M^{-1}v$ とします。[cup積とcap積の評価関係](../../ATOP/ATOP35/index.md#thm-atop35-cup-evaluation) と評価の自然性から

$$
\begin{aligned}
\lambda_M(v,su)
&=\langle b\smile f^*a,[M]\rangle\\
&=\langle f^*a,v\rangle\\
&=\langle a,f_*v\rangle
=\lambda_P(f_*v,u).
\end{aligned}
$$

さらに $w\in H_k(P;\mathbb Q)$ とすると、[cup積の自然性](../../ATOP/ATOP31/index.md#thm-atop31-naturality) によって

$$
\lambda_M(sw,su)=\langle f^*(D_P^{-1}w\smile a),[M]\rangle
=\lambda_P(w,u)
$$

です。最後は $f_*[M]=[P]$ を使いました。二つの等式で $v=sw$ とすれば、全ての $u$ に対して $\lambda_P(f_*sw-w,u)=0$ です。[中間交叉格子の符号と単模性](#thm-surg4-parity-duality) の非退化性から $f_*sw=w$ です。

任意の $v$ は $s(f_*v)+(v-s(f_*v))$ と分解され、後者は $f_*$ で零に写ります。両空間の共通元 $su$ が核に属すなら $f_*su=u=0$ なので直和です。第一の等式から核と第一因子は直交します。核の元が核全体とも直交すれば直和の全体と直交するので、$M$ の形式の非退化性によりその元は零です。
<!-- proof-end -->

例えば $S^k\times S^k$ で向き付き座標円板の外部を一点に潰すと、商は $D^{2k}/S^{2k-1}\cong S^{2k}$ です。円板内部の局所基本類が標的の局所基本類に正の符号で移るので次数は1です。標的の中間ホモロジーは零で、核は積の中間ホモロジー全体です。その交叉行列は第2節で計算した双曲対の行列です。

## 5. 双曲対の消去

この核の中から幾何的に消せる組を探すため、代数的な消去の模型を考えます。$K$ を交叉形式が定義された自由アーベル群または有理ベクトル空間とし、$x,y$ を自己交叉零、$\lambda(x,y)=1$ の双曲対とします。$\varepsilon\in\{1,-1\}$ に対し $\lambda(v,u)=\varepsilon\lambda(u,v)$ を満たす形式を $\varepsilon$ 対称と呼びます。ここでは第2節の交換符号を抽象化した条件です。部分群 $U$ の直交補を $U^\perp=\{v\in K:\lambda(u,v)=0\text{ for all }u\in U\}$ と書きます。交換符号により入力を逆にしても零条件は同じです。

<a id="prop-surg4-hyperbolic-splitting"></a>

<!-- formal-statement-start -->
> **命題（双曲対の直交分解）**
> $\varepsilon\in\{1,-1\}$ とし、自由アーベル群 $K$ に整数値の $\varepsilon$ 対称双線形形式 $\lambda$ があるとする。$x,y\in K$ が $\lambda(x,x)=\lambda(y,y)=0$、$\lambda(x,y)=1$ を満たすなら
>
$$
K=(\mathbb Zx\oplus\mathbb Zy)\oplus(\mathbb Zx\oplus\mathbb Zy)^\perp.
$$
>
> また $x^\perp/\mathbb Zx$ は第二の直和因子と形式を保って同型である。有理係数でも同じ主張が成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

任意の $v\in K$ に対して

$$
v_0=v-\lambda(v,y)x-\varepsilon\lambda(v,x)y
$$

とします。$\lambda(y,x)=\varepsilon$ なので

$$
\lambda(v_0,x)=\lambda(v,x)-\varepsilon^2\lambda(v,x)=0,
$$

$$
\lambda(v_0,y)=\lambda(v,y)-\lambda(v,y)=0.
$$

従って $v_0$ は直交補空間に属し、任意の $v$ は双曲対の張る空間とその直交補空間の和に分解できます。もし $ax+by$ が直交補空間にも属するなら、$x$ との交叉は $b\varepsilon=0$、$y$ との交叉は $a=0$ となるので両係数は零です。この計算は $x,y$ の独立性も示し、和は直和です。

$x^\perp$ に属する $v$ では $\lambda(v,x)=0$ なので $y$ 成分が零です。よって $x^\perp=\mathbb Zx\oplus(\mathbb Zx\oplus\mathbb Zy)^\perp$。$\mathbb Zx$ で割れば直交補空間となり、互いに直交しているので形式も保存されます。有理数の場合も全ての式がそのまま成り立ちます。
<!-- proof-end -->

例として $S^k\times S^k$ の第一因子に手術を行います。第二因子の固定点の接空間が法空間なので法束は積束です。[埋め込み球面の手術可能性](../SURG3/index.md#thm-surg3-framed-criterion) により、第二因子の標準的な座標円板を用いた手術データを取れます。第一因子の類 $a$ は非零で、交叉対の行列より $a^\perp=\mathbb Qa$ なので [中間次元手術の直交商](#thm-surg4-middle-surgery) により出口の中間ホモロジーは零です。

実際、第二因子 $S^k$ の円板を除いた部分は $D^k$ なので出口は

$$
(S^k\times D^k)\cup_{S^k\times S^{k-1}}
(D^{k+1}\times S^{k-1})
=\partial(D^{k+1}\times D^k).
$$

角を丸めた積円板の境界は $S^{2k}$ です。ここでは幾何的な出口と代数的な消去が一致しました。

一般の格子では自己交叉が零の $x$ があっても、$\lambda(x,y)=1$ の相手や標構付き埋め込みが存在するとは限りません。例えば $x=2a$ とすると $\lambda(x,ra+sb)=2s$ は偶数で1になりません。代数的な直交分解と手術可能性を区別することが後の手術障害の入口です。

## 6. 演習

<a id="ex-surg4-a01"></a>

### SURG4-A01 符号の比較

- Level: A

$k=2,3,4$ で中間交叉形式の交換符号と奇数の場合の自己交叉を答えてください。

<!-- solution-start -->
**詳細解答**

[中間交叉格子の符号と単模性](#thm-surg4-parity-duality) より $(-1)^k$ です。順に $+1,-1,+1$。$k=3$ なら $\lambda(x,x)=-\lambda(x,x)$、従って整数値は零です。
<!-- solution-end -->


<a id="ex-surg4-a02"></a>

### SURG4-A02 積の交叉行列

- Level: A

$S^3\times S^3$ の二つの因子の類を $a,b$ とし、$v=2a+3b,w=-a+4b$ の交叉を求めてください。

<!-- solution-start -->
**詳細解答**

[中間交叉格子の符号と単模性](#thm-surg4-parity-duality) と第2節の積の例から、基底 $(a,b)$ の交叉行列は

$$
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
$$

です。自己交叉項は零なので

$$
\begin{aligned}
\lambda(v,w)
&=2(-1)\lambda(a,a)+2\cdot4\lambda(a,b)\\
&\quad+3(-1)\lambda(b,a)+3\cdot4\lambda(b,b)\\
&=0+8+3+0=11.
\end{aligned}
$$

逆順は $-11$ です。
<!-- solution-end -->


<a id="ex-surg4-a03"></a>

### SURG4-A03 直交補空間

- Level: A

$S^4\times S^4$ の $a$ に対する有理直交補空間とその商を求めてください。

<!-- solution-start -->
**詳細解答**

$v=ra+sb$ とすると $\lambda(a,v)=s$ なので $a^\perp=\mathbb Qa$。$a$ は非零で標構があるので [中間次元手術の直交商](#thm-surg4-middle-surgery) が適用でき、商は零です。
<!-- solution-end -->


<a id="ex-surg4-a04"></a>

### SURG4-A04 手術の指数

- Level: A

$M^8$ の4球面の手術で入口と出口のハンドル指数を答え、なぜ低次の商定理を直接使えないか説明してください。

<!-- solution-start -->
**詳細解答**

$p=q=4$。 [手術跡の境界と逆手術](../SURG1/index.md#thm-surg1-trace-boundary) から入口指数5、出口指数4です。[単連結低次手術の核](../SURG2/index.md#thm-surg2-kernel) には $p<q-1$ が必要ですが $4<3$ は偽です。したがって中間次元の交叉を含む別の計算が必要です。
<!-- solution-end -->


<a id="ex-surg4-b01"></a>

### SURG4-B01 共通部分の完全列

- Level: B

$k=3$ の中間次元手術で、$H_4(M,C),H_3(M,C),H_4(N,C),H_3(N,C)$ を有理係数で計算してください。

<!-- solution-start -->
**詳細解答**

[中間次元手術の直交商](#thm-surg4-middle-surgery) の相対積の計算を $k=3$ に適用します。入口側は円板対 $(D^3,S^2)$ を使い、次数が3移動します。

$$
H_4(M,C)=H_1(S^3)=0,\qquad H_3(M,C)=H_0(S^3)=\mathbb Q.
$$

出口側は $(D^4,S^3)$ と $S^2$ の積で次数4移動します（負次数のホモロジー群は零とします）。

$$
H_4(N,C)=H_0(S^2)=\mathbb Q,\qquad H_3(N,C)=H_{-1}(S^2)=0.
$$

[相対ホモロジーの長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) に入れると

$$
0\to H_3(C)\to H_3(M)\to\mathbb Q,
$$

$$
\mathbb Q\to H_3(C)\to H_3(N)\to0
$$

なので、$H_3(C)$ は入口の群に単射、出口の群に全射です。
<!-- solution-end -->


<a id="ex-surg4-b02"></a>

### SURG4-B02 整数の双曲対分解

- Level: B

対称双曲対 $x,y$ と、$v$ が $\lambda(v,x)=3,\lambda(v,y)=-2$ を満たすとき、双曲対に直交する成分を求めてください。

<!-- solution-start -->
**詳細解答**

[双曲対の直交分解](#prop-surg4-hyperbolic-splitting) で $\varepsilon=1$ とすると $v_0=v+2x-3y$。$x$ との交叉は $3+0-3=0$、$y$ との交叉は $-2+2-0=0$。従って両方に直交します。
<!-- solution-end -->


<a id="ex-surg4-b03"></a>

### SURG4-B03 双対性による境界の核

- Level: B

向き付き手術跡 $W$ の境界で、二つの中間類が $H_k(W;\mathbb Q)$ に写ると零になるとします。これらの境界上の交叉が零であることを示してください。

<!-- solution-start -->
**詳細解答**

[相対ホモロジーの長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) により両類は $H_{k+1}(W,\partial W;\mathbb Q)$ の境界です。[Poincaré–Lefschetz双対性](../../ATOP/ATOP37/index.md#thm-atop37-pl-duality) で相対類は $\alpha\frown[W,\partial W],\beta\frown[W,\partial W]$。[cap積の境界公式](../../ATOP/ATOP35/index.md#thm-atop35-boundary) により境界の双対類は符号を除いて $i^*\alpha,i^*\beta$ です。ここで $i:\partial W\to W$ は包含です。交叉数は符号を除き

$$
\begin{aligned}
\langle i^*(\alpha\smile\beta),[\partial W]\rangle
&=\langle\alpha\smile\beta,i_*[\partial W]\rangle\\
&=0
\end{aligned}
$$

です。最後は [相対基本類の存在一意性と境界の誘導向き](../../ATOP/ATOP37/index.md#thm-atop37-relative-fundamental) により境界基本類が相対基本類の境界であるため、長完全列で零に写るからです。
<!-- solution-end -->


<a id="ex-surg4-b04"></a>

### SURG4-B04 次数1写像の核

- Level: B

次数1写像 $f:M^8\to P^8$ について有理中間ホモロジーの次元がそれぞれ6と2であるとします。核の次元と、核上の形式の非退化性を説明してください。

<!-- solution-start -->
**詳細解答**

[次数1写像の中間ホモロジー核の直交分解](#thm-surg4-degree-one-kernel) で $s=D_M f^*D_P^{-1}$ は $f_*s=1$ を満たします。したがって $s$ は単射、$f_*$ は全射です。次元6の空間から次元2の空間への全射の核は $6-2=4$ 次元です。核の元が核の全元と直交すれば、$sH_4(P;\mathbb Q)$ とも直交するため $H_4(M;\mathbb Q)$ の全元と直交します。中間交叉形式は非退化なのでその元は零です。したがって核の制限形式も非退化です。
<!-- solution-end -->

<a id="ex-surg4-c01"></a>

### SURG4-C01 2組の双曲対から1組を消す

- Level: C

$k=4$、$M$ の有理中間交叉形式が直交する二組の双曲対 $(a,b),(c,d)$ を基底に持つとします。$a$ を表す標構付き球面が存在すると仮定し、出口の基底、交叉行列、次元を完全列による商を使って求めてください。さらに整数類 $2a$ に双曲対の相手があるか答えてください。最後の問いでは4元が整数格子の基底でもあると仮定します。

<!-- solution-start -->
**詳細解答**

$v=ra+sb+tc+ud$ と書くと $\lambda(a,v)=s$ です。従って共通部分から入口への像は [中間次元手術の直交商](#thm-surg4-middle-surgery) の完全列計算により

$$
a^\perp=\mathbb Qa\oplus\mathbb Qc\oplus\mathbb Qd
$$

となります。出口の円板境界は $a$ なので $\mathbb Qa$ で割り、$\bar c,\bar d$ が基底となります。

両自己交叉は零、交換符号は $+1$ なので交叉行列は

$$
\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

であり、次元は2です。

整数基底では $s$ は整数なので $\lambda(2a,v)=2s$ は1になりません。$2a$ は自己交叉零ですが双曲対の相手を持ちません。標構付き埋め込みの存在もこの代数計算とは別です。
<!-- solution-end -->

## 7. まとめ

中間次元では交叉形式の直交補空間を取って芯の類で割ることが必要です。有理係数で芯が非零なら二次元が消えます。整数格子の単模性と幾何的標構は、後の手術障害の理論につながります。

## 参考文献

- A. Ranicki, *Algebraic and Geometric Surgery*, Oxford University Press, 2002.
- A. Hatcher, *Algebraic Topology*, Cambridge University Press, 2002, Chapters 2–3.
