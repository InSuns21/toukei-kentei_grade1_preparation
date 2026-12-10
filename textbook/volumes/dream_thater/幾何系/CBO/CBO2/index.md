# CBO2 相対ハンドル分解とホモトピー同値の条件

## 1. 過程が積に近いとは何か

[向き付きコボルディズム](../CBO1/index.md#def-cbo1-oriented-cobordism) では入口と出口を区別しました。今回は両端から内部を見たときに、穴や高次元の球面写像に関する情報が変わるかを調べます。単に同じ次元の境界があるだけでは足りません。

以下 $d\ge2$ とし、$W$ はコンパクトな向き付き滑らかな $d$ 次元コボルディズム、$M,N$ はその入口と出口である空でない連結閉 $(d-1)$ 次元多様体とします。境界同定を通して $M,N$ を $W$ の部分空間とみなし、$W$ も連結とします。

多様体の向きと、連続写像としての位相的性質を区別します。

ホモロジーの係数は整数とし、$H_q(X,A)$ は $H_q(X,A;\mathbb Z)$ の略記、$H_q(X)$ は絶対ホモロジー群を表します。ホモトピーの時間区間は $I=[0,1]$ と書きます。

## 2. 入口を固定したハンドルの台帳

[MORS8 のハンドル](../../MORS/MORS8/index.md#def-mors8-handle) は二つの円板の積です。指数 $k$ は芯円板の次元であり、付着する側の球面の次元は $k-1$ です。[滑らかなカラー近傍定理](../../MORS/MORS4/index.md#thm-mors4-collar) により入口の近くに積領域を取れます。入口全体を含むこの初期領域から、この操作を有限回繰り返せば内部を組み立てる順番を記録できます。

付着面とは $S^{k-1}\times D^{d-k}$、芯とは $D^k\times\{0\}$ です。接合部に生じる角は [接合部の外向き平滑化](../../MORS/MORS8/index.md#prop-mors8-outward-rounding) に従って丸めます。

<a id="def-cbo2-relative-handle-decomposition"></a>

<!-- formal-statement-start -->
> **定義（相対ハンドル分解）**
> 滑らかなコンパクト $d$ 次元コボルディズム $W:M\rightsquigarrow N$ を取る。入口のカラー $W_0=M\times[0,\varepsilon]$ から始め、各段階で入口以外の現在の境界に滑らかな埋め込みで指数 $k_j$ のハンドルを一つ付け、角を丸めて $W_j$ を得る。

$$
H_j=D^{k_j}\times D^{d-k_j},
\qquad 0\le k_j\le d.
$$

> 最後の $W_r$ が出口カラーの付加を許して入口・出口を指定した $W$ と微分同相になるとき、この有限列を $M$ に相対的なハンドル分解とする。円板 $D^0$ は一点、$S^{-1}$ は空集合とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo2-relative-handle-decomposition -->
**定義の確認**

$M$ を向き付き円周、$W=M\times[0,1]$ を時間方向を先にした向きの円筒とします。[積コボルディズム](../CBO1/index.md#prop-cbo1-cylinder) により両端は入口と出口です。

入口カラーの積座標は $(x,t)$ の順に書き、向きは時間方向を先に取る約束です。$W_0=M\times[0,1/2]$ を入口カラーに取ります。

残りは $M\times[1/2,1]$ という出口カラーであり、ハンドル付着は0回です。区間の線形伸縮によりカラーを延長して $W$ を得るので、分解の全条件が成立します。
<!-- definition-example-end -->

一般に入口と出口で正則、内部で非退化な臨界点だけを持つ滑らかな高さ関数 $f:W\to[0,1]$ があり、端のカラーで高さが区間座標と一致し、内部の臨界値が相異なるなら、この関数から分解を読み取れます。[非退化臨界点の孤立性](../../MORS/MORS6/index.md#prop-mors6-isolated) により臨界点は孤立し、端近くにはないので、コンパクト性により有限個です。実際、無限個なら集積点も連続性から臨界点となり、その孤立性に反します。

正則な帯は [MORS7 の正則レベル間の積構造](../../MORS/MORS7/index.md#thm-mors7-regular-band-product) でカラーに吸収し、一つの臨界値を跨ぐ帯では [臨界値を跨ぐハンドル付着](../../MORS/MORS8/index.md#thm-mors8-handle-attachment) を使います。端のカラーを外側へ延ばせば境界のない近傍で同じ局所定理を適用できます。臨界点が指数 $k$ なら一つの $k$ ハンドルが現れます。本講ではこの条件を満たす高さ関数、または直接与えられた有限分解を扱います。

逆方向から読めば、もとの残る面が入口になります。[双対ハンドル](../../MORS/MORS9/index.md#prop-mors9-dual-handle) の因子交換により、指数列

$$
(k_1,\ldots,k_r)
$$

は出口から

$$
(d-k_r,\ldots,d-k_1)
$$

になります。たとえば $d=6$ で入口側が $(1,2,3)$ なら出口側は $(3,4,5)$ です。順序と指数の両方を反転させます。

## 3. 厚いハンドルを芯円板で読む

厚い円板の積をそのまま位相計算に使う必要はありません。ただし付着面も一緒に縮めると、既存の多様体に貼られた点が動いてしまいます。付着面を固定する変形を作ります。

部分空間を全時刻で固定し、最後に全体の像をその部分空間へ入れる変形が [強変形レトラクト](../../ATOP/ATOP3/index.md#def-atop3-strong-deformation-retract) の条件です。

<a id="prop-cbo2-core-reduction"></a>

<!-- formal-statement-start -->
> **命題（ハンドルの芯への相対縮約）**
> $d\ge2$、$0\le k\le d$ を整数とし、コンパクト Hausdorff 空間 $A$ を取る。ハンドルと付着面を

$$
H=D^k\times D^{d-k},\qquad E=S^{k-1}\times D^{d-k}
$$

> とする。埋め込み $\phi:E\to A$ によって貼り合わせた商空間 $B=A\cup_\phi H$ を考える。
> $A$ と芯円板 $D^k\times\{0\}$ の像の和は $B$ の強変形レトラクトである。従って一回の付着は、$A$ に $k$ 次円板を芯の境界で貼る操作と、$A$ を固定したホモトピー同値で結ばれる。
<!-- formal-statement-end -->

芯の境界と付着面全体を固定しながら、余分な厚みを外側または芯へ逃がします。

<!-- proof-start -->
### 証明

$m=d-k$、$u\in D^k$、$v\in D^m$ とします。$r=\|u\|$、$s=\|v\|$ と置きます。零次元の円板の座標ノルムは0です。次の倍率は [相対CW対のホモトピー拡張性](../../HTOP/HTOP4/index.md#thm-htop4-hep) の証明で使った底面・側面への射影と同じ発想です。

$$
\lambda=\frac{1}{\max\{r,(2-s)/2\}},
\qquad s'=2-\lambda(2-s).
$$

分母は $1/2$ 以上1以下なので $1\le\lambda\le2$ です。また $\lambda r\le1$、$\lambda(2-s)\le2$ より $s'\ge0$ で、$\lambda\ge1$ より $s'\le s$ です。

$$
R(u,v)=
\begin{cases}
(\lambda u,(s'/s)v)&s>0,\\
(u,0)&s=0.
\end{cases}
$$

$s=0$ では $\lambda=1$ です。$s$ が0に近づくと第二成分のノルムは $s'\le s$ なので0に近づき、第一成分も $u$ に近づきます。従って $R$ は連続です。

最大値が $r$ なら $\|\lambda u\|=1$、そうでなければ $s'=0$ です。従って像は $E\cup(D^k\times\{0\})$ に入ります。

$r=1$ または $s=0$ なら $\lambda=1$ であり、$R(u,v)=(u,v)$ です。

積円板は凸集合なので

$$
F((u,v),t)=(1-t)(u,v)+tR(u,v)
$$

は全時刻で積円板に入ります。$E$ と芯の上では恒等です。$A$ 上では恒等として貼り合わせると、$E$ 上で値が一致するため商空間上で連続になります。具体的には、付着面はコンパクトなのでその埋め込みの像は閉集合です。非交和上の同値関係は対角集合と付着写像のグラフおよびその逆グラフの和で閉じています。コンパクト Hausdorff 空間の閉同値関係による商は Hausdorff です。従って商写像と区間の積もコンパクトから Hausdorff への連続全射で商写像です。

よって $F$ は $B$ 上の [強変形レトラクト](../../ATOP/ATOP3/index.md#def-atop3-strong-deformation-retract) を与えます。$k=0$ では付着面が空で、別成分の円板を一点へ縮めるだけです。$m=0$ では全ハンドルが芯です。角の丸めは付着模型の位相型を保つので同じ結論が適用できます。以後の有限列は各段階の角の丸めによる同相を通して付着写像を運んだ商空間の列として扱い、最初の入口を固定します。
<!-- proof-end -->

この命題から、各段階の位相的な新規情報は一枚の円板とその境界の付着写像で表せます。次の付着写像も前段の変形に合わせて運ぶ必要があり、元の芯の和を無条件に部分CW複体とみなすことはできません。指数順の分解と相対鎖群の対応は次講で扱います。

具体的に $d=3,k=1$ のハンドルでは、芯は線分です。両端の円板を既存の同じ連結成分に貼ると、この線分は新たな閉じた道を作る候補になります。付着先が異なる成分なら、むしろ成分を結ぶ働きをします。

[相対ホモロジー群](../../ATOP/ATOP18/index.md#def-atop18-relative-homology) は、空間の対の第二成分に含まれる鎖を零としたホモロジーです。一枚の芯から得られる整数係数の相対群も計算できます。新しいセルを一つ加えた段階の群と、分解全体の相対群を区別することが重要です。

<a id="prop-cbo2-one-handle-homology"></a>

<!-- formal-statement-start -->
> **命題（一回のハンドル付着の相対ホモロジー）**
> コンパクト Hausdorff 空間 $A$ に $d$ 次元指数 $k$ のハンドル $D^k\times D^{d-k}$ を付着面から埋め込みで貼った空間を $B$ とする。$0\le k\le d$ とする。各非負整数 $q$ について次が成立する。

$$
H_q(B,A;\mathbb Z)\cong
\begin{cases}
\mathbb Z&q=k,\\
0&q\ne k.
\end{cases}
$$

<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

先に示した [ハンドルの芯への相対縮約](#prop-cbo2-core-reduction) を使います。付着写像を $\phi:E\to A$ と書き、芯の境界を $u\mapsto\phi(u,0)$ で貼った空間を $Y=A\cup_{\phi|_{S^{k-1}\times\{0\}}} D^k$ とします。

先の縮約は $A$ 上恒等なので対の写像と対を保つホモトピーを与えます。特異鎖の [プリズム作用素](../../ATOP/ATOP17/index.md#def-atop17-prism) は $A$ 内の鎖を $A$ 内の鎖へ送るため、商鎖に降り、[プリズム恒等式](../../ATOP/ATOP17/index.md#thm-atop17-prism-identity) も商鎖で成立します。

縮約の終点を $r:B\to Y$、包含を $\ell:Y\to B$ とすると、$r\ell=\mathrm{id}_Y$、$\ell r$ は $A$ を固定して $\mathrm{id}_B$ とホモトピックです。商鎖上でも誘導写像の合成はホモロジー上の恒等写像となるので、

$$
r_*\ell_*=\mathrm{id}_{H_q(Y,A)},
\qquad \ell_*r_*=\mathrm{id}_{H_q(B,A)}.
$$

従って $H_q(B,A)\cong H_q(Y,A)$ です。

$k\ge1$ とします。$Y$ 内で $A$ と、芯のノルムが $1/2$ より大きい部分の和を $U$ とします。商位相により $U$ は開で $A$ を含みます。芯の外側部分は各点 $z$ を

$$
z\longmapsto ((1-t)+t/\|z\|)z
$$

で境界へ移せるので、$U$ は $A$ へ強変形します。従って $H_q(Y,A)\to H_q(Y,U)$ は同型です。これは [長完全列の自然性](../../ATOP/ATOP18/index.md#thm-atop18-naturality) の二つの列を比較すると、$H_j(A)\to H_j(U)$ と $H_j(Y)\to H_j(Y)$ が全次数で同型だからです（[完全列の比較補題](../../ATOP/ATOP21/index.md#lem-atop21-exact-comparison)）。

$A$ は閉で $U$ の内部に含まれるので、[切除定理](../../ATOP/ATOP19/index.md#thm-atop19-excision) で $A$ を除けます。残った対は

$$
(\operatorname{int}D^k,\{z:1/2<\|z\|<1\}).
$$

元の円板対 $(D^k,S^{k-1})$ でも同じ半径 $1/2$ より大きい近傍へ第二項を広げ、境界を切除すると全く同じ対になります。従って $H_q(Y,A)\cong H_q(D^k,S^{k-1})$ です。$k=0$ では $Y=A\sqcup D^0$ なので相対鎖は一点の特異鎖になり、同じ式が成立します。

最後に [円板と境界の相対群](../../ATOP/ATOP22/index.md#lem-atop22-disk-relative) を適用します。向きを選べば芯の基本的な相対類が次数 $k$ の生成元となります。
<!-- proof-end -->

例えば指数2のハンドルを一つ貼ると、その段階の相対二次ホモロジーは整数群です。後に指数3のハンドルを貼ると、その相対三次類の境界が先の相対二次類を消す可能性があります。従って各段階の整数群をそのまま全体の群として足し合わせることはできません。

## 4. 両方の包含を調べる

[ホモトピー同値](../../ATOP/ATOP2/index.md#def-atop2-homotopy-equivalence) は、連続な逆向き写像を選んで両方の合成を恒等写像に連続変形できることです。ここで調べたいのは単に空間同士が同じ型を持つかではなく、指定した境界から内部への包含そのものがその条件を満たすかです。

<a id="def-cbo2-h-cobordism"></a>

<!-- formal-statement-start -->
> **定義（h-cobordism）**
> コンパクトな滑らかなコボルディズム $W:M\rightsquigarrow N$ において、境界同定による二つの包含

$$
i_M:M\longrightarrow W,\qquad i_N:N\longrightarrow W
$$

> がともにホモトピー同値であるとき、$W$ を h-cobordism という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo2-h-cobordism -->
**定義の確認**

$W=[0,1]\times M$ とします（ここでは時間座標を先に書きます）。入口・出口への逆向き写像はどちらも $p(t,x)=x$ です。各端 $e=0,1$ への包含は $i_e(x)=(e,x)$ なので $p i_e=\mathrm{id}_M$ です。もう一方の合成は $i_e p(t,x)=(e,x)$ であり、

$$
G_e((t,x),s)=((1-s)t+se,x)
$$

が恒等写像から $i_e p$ へのホモトピーです。区間は凸であるため全時刻で $W$ に留まり、$t=e$ の点は固定されます。両端について同じ式が成立するので、積は h-cobordism です。
<!-- definition-example-end -->

一方、両端を連結とする本講冒頭の制約を外した例として、円板から小円板二つを除いたズボン型曲面を二つの円周から一つへの過程とすると、入口は非連結で全体は連結です。包含は道連結成分の全単射を誘導しないので、この過程は h-cobordism ではありません。

## 5. 相対ホモトピーによる判定

[相対ホモトピー群](../../HTOP/HTOP1/index.md#def-htop1-relative) は境界の一部を指定部分空間に置いた円板写像の変形を記録します。記号 $\pi_q(W,M,a)$ の $q$ は円板の次元、$a\in M$ は基点です。一次は一般に群ではなく基点付き集合です。「自明」とは群なら単位元だけ、基点付き集合なら基点だけからなることです。全体へ入る新しい円板写像を境界側へ押し戻せるか、という問いに直結します。

<a id="thm-cbo2-relative-homotopy-criterion"></a>

<!-- formal-statement-start -->
> **定理（相対ホモトピーによる境界包含の判定）**
> 空でない連結な入口 $M$ と連結な $W$ を持ち、$M$ に相対的な有限ハンドル分解を持つ滑らかなコンパクトコボルディズムを考える。基点 $a\in M$ を取る。次の三条件は同値である。
>
> 1. 包含 $i_M$ はホモトピー同値である。
> 2. 全ての整数 $q\ge1$ で $\pi_q(W,M,a)$ は自明である。
> 3. $M$ は $W$ の強変形レトラクトである。
>
> 出口に相対的な有限分解がある場合、$N$ についても同じ判定が成立する。
<!-- formal-statement-end -->

必要性は既習の長完全列から出ます。十分性ではハンドルを一個ずつ処理し、すでに処理した部分の終点を入口に入れ、次の芯を境界固定で入口へ押し込みます。

<!-- proof-start -->
### 証明

1から2： [ホモトピー同値から弱ホモトピー同値](../../HTOP/HTOP5/index.md#prop-htop5-homotopy-implies-weak) と [弱同値な包含の相対類](../../HTOP/HTOP5/index.md#lem-htop5-relative-trivial) を $M\subset W$ に適用します。すべての相対類は自明です。

2から3：連結な多様体は局所道連結なので道連結です。[基点変更](../../HTOP/HTOP1/index.md#thm-htop1-action) により $M$ 内のどの基点でも相対類は自明になります。

入口カラーを入口へ押し戻すホモトピーを出発点とします。以下では各段階の変形の値域を常に $W$ とし、その段階の部分空間内に留まることは要求しません。$A$ が既に処理済みで、$h:A\times I\to W$ が包含から始まり、$M$ を固定し、終点の像が $M$ に入るとします。

次の付着を $B=A\cup_\phi H$ とします。ここで $\phi:S^{k-1}\times D^{d-k}\to A$ は付着写像、$u,v$ は二つの円板の座標、$t\in I$ は変形の時間です。

$H$ の底面（時刻0）では包含、付着面の全時刻では $h(\phi(u,v),t)$ を指定します。時刻0と付着面の交わりで両者は一致します。

この部分から $H\times I$ への拡張は、$D^k\times I$ に対する [ホモトピー拡張性の証明の射影](../../HTOP/HTOP4/index.md#thm-htop4-hep) を使い、$v$ は動かさずに作ります。

$$
L=\frac1{\max\{\|u\|,(2-t)/2\}},
\qquad (u,v,t)\mapsto(Lu,v,2-L(2-t)).
$$

像は時刻0または付着面に入り、そこで恒等です。これと指定した写像の合成を $H$ 側のホモトピーとすれば、$A$ 側との貼り合わせができます。従って $B$ の包含から写像 $g:B\to W$ への変形が得られ、$g(A)\subset M$ です。

次に [ハンドルの芯への相対縮約](#prop-cbo2-core-reduction) の変形を $F_B:B\times I\to B$、終点を $r_B:B\to Y$（$Y$ は $A$ と芯の和）、$Y$ の包含を $\ell_B:Y\to B$ と書きます。

第二のホモトピーは

$$
(b,t)\longmapsto g(F_B(b,t))
$$

であり、 $g(b)$ から $g(\ell_B(r_B(b)))$ への変形です。$F_B$ は $A$ 上で恒等なので、この間 $g|_A$ は動きません。

芯への $g$ の制限を $u_0:D^k\to W$ と書くと、その境界は

$$
u_0(u)=g(\phi(u,0))\in M
\qquad (u\in S^{k-1})
$$

を満たします。

$k\ge1$ では [円板の境界固定変形](../../HTOP/HTOP5/index.md#lem-htop5-disk-relative-boundary) を $(W,M)$ に適用します。相対類が全基点で自明なので、$u_0$ を境界固定で像が $M$ に入る写像へ変形できます。

$k=0$ では一点の像から $M$ 内の点への道を $W$ の道連結性で選びます。

どちらの場合も $g|_A$ は固定し、芯の境界で値が一致するので $A$ と芯の和上で連続な変形になります。

この $Y$ 上の変形を $K:Y\times I\to W$ とすれば $K(y,0)=g(\ell_B(y))$、$K(y,1)\in M$ です。

$B$ 上では $K(r_B(b),t)$ と定めます。初期値は第二の変形の終点 $g(\ell_B(r_B(b)))$ と一致します。

この三つの変形を時間区間を三等分して連結すると、$B$ の包含から始まって終点が $M$ に入り、$M$ 上で恒等となるホモトピーを得ます。各段階は有限個のコンパクトな閉部分空間からの貼り合わせなので連続です。有限個のハンドルについて帰納し、最後の出口カラーもその根元へ縮めると、求める $W$ の変形が得られます。その終点を値域 $M$ に制限すればレトラクションです。

3から1：レトラクションを逆向き写像に選び、強変形の端点の等式を使えば [変形レトラクトによるホモトピー同値](../../ATOP/ATOP3/index.md#thm-atop3-deformation-equivalence) が成立します。

出口側は [双対ハンドル](../../MORS/MORS9/index.md#prop-mors9-dual-handle) で読み直して同じ帰納を行います。
<!-- proof-end -->

判定は両端で別々に行います。相対類が自明なことは指数が一つもないことを意味しません。後のハンドルによって先の芯から生じた障害が消えることがあるからです。

## 6. 相対ホモロジーはどこまで判定できるか

[相対ホモロジー群](../../ATOP/ATOP18/index.md#def-atop18-relative-homology) は、部分空間内の鎖を零とみなして計算します。相対ホモトピーのすべての写像を直接調べるより計算しやすい一方、一般には基本群の非可換な情報を失います。

逆向きの判定では [単連結性](../../ATOP/ATOP4/index.md#def-atop4-simply-connected)（道連結で基本群が自明）と [CW複体](../../HTOP/HTOP4/index.md#def-htop4-cw)（円板を次元ごとに境界で貼った空間）の仮定を使います。CW型とは CW複体とホモトピー同値であることです。

<a id="prop-cbo2-relative-homology-criterion"></a>

<!-- formal-statement-start -->
> **命題（境界包含と相対ホモロジーの判定）**
> 空間の対 $(X,A)$ に対して包含 $i:A\to X$ がホモトピー同値なら、全非負次数で $H_q(X,A;\mathbb Z)=0$ である。
> 逆に $A,X$ が空でない単連結CW複体、またはそれぞれそのホモトピー型を持つ空間であり、全非負次数で相対ホモロジー群が零なら、包含はホモトピー同値である。
<!-- formal-statement-end -->

前半には単連結性は要りません。後半では [単連結CW複体のホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead) が追加の橋渡しになります。

<!-- proof-start -->
### 証明

[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の一部分は

$$
H_q(A)\xrightarrow{i_*} H_q(X)
\xrightarrow{j_*} H_q(X,A)
\xrightarrow{\delta} H_{q-1}(A)
\xrightarrow{i_*} H_{q-1}(X)
$$

です。$i_*$ は包含、$j_*$ は絶対鎖を相対鎖へ移す写像から誘導され、$\delta$ は相対サイクルの境界を $A$ のホモロジー類として読む接続準同型です。$q=0$ では負次数を零とします。

包含がホモトピー同値なら [ホモトピー同値と特異ホモロジー群](../../ATOP/ATOP17/index.md#cor-atop17-equivalence) により両方の $i_*$ が同型です。

左の全射性より $j_*=0$、完全性より $\ker\delta=0$。右の単射性より $\operatorname{im}\delta=0$ なので、$H_q(X,A)=0$ です。

逆に相対群が全次数で零なら、列の

$$
H_{q+1}(X,A)\longrightarrow H_q(A)
\xrightarrow{i_*}H_q(X)\longrightarrow H_q(X,A)
$$

の両端が零なので $i_*$ は同型です。$A,X$ が単連結CW複体なら上記の [ホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead) をそのまま適用できます。

CW複体とホモトピー同値な空間の場合はホモトピー同値 $e_A:K_A\to A$ と $e_X:K_X\to X$ を選び、$e_X$ のホモトピー逆写像を $r_X:X\to K_X$ とします。合成

$$
f=r_X i e_A:K_A\longrightarrow K_X
$$

は全次数でホモロジー同型を誘導します。両CW複体は元の空間とホモトピー同値なので単連結です。従って $f$ はホモトピー同値です。

$e_X f$ は $i e_A$ とホモトピックです。$e_A$ のホモトピー逆を $r_A$、$f$ のホモトピー逆を $g:K_X\to K_A$ とすると、

$$
i\simeq e_X f r_A,\qquad h=e_A g r_X:X\to A.
$$

[ホモトピーと合成の両立](../../ATOP/ATOP2/index.md#prop-atop2-homotopy-composition) により

$$
hi\simeq e_A g f r_A\simeq e_A r_A\simeq\mathrm{id}_A,
$$

$$
ih\simeq e_X f g r_X\simeq e_X r_X\simeq\mathrm{id}_X.
$$

従って $h$ が $i$ のホモトピー逆です。
<!-- proof-end -->

従って、単連結でCW複体のホモトピー型を持つ $W,M,N$ については、両対の相対ホモロジーの消滅を確認することで h-cobordism と判定できます。ここではCW型を仮定に明示しておきます。滑らかなコンパクト多様体に対するこの仮定の確認については、三角形分割を扱う外部文献 J. R. Munkres, *Elementary Differential Topology*, Annals of Mathematics Studies 54, Princeton University Press, 1966 を参照できます。

単連結性を省く危険を、CW模型で見ます。$A$ を円周の一つのループ $a$ とし、同じ頂点にループ $b$ を追加し、語 $aba^{-1}b^{-2}$ に沿って二次円板を貼った有限CW複体 $X$ を取ります。$A$ は部分複体です。

[胞体境界の係数公式](../../ATOP/ATOP22/index.md#thm-atop22-incidence) では、$b$ 以外を一点に潰した円周への写像度を取ります。$b$ は正向きに1回、負向きに2回通るので $1-2=-1$ です。$a$ の係数は $1-1=0$。

[胞体鎖群と胞体境界](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) を、頂点一個と向き付きの辺 $a,b$、二次胞体一枚を基底として書きます。$C_j(X)$ はここから胞体鎖群を表し、$d_j:C_j(X)\to C_{j-1}(X)$ はその境界写像です。二つの辺は始点と終点が同じ頂点なので $d_1=0$ です。従って

$$
\begin{aligned}
C_2(X)&=\mathbb Z,\\
C_1(X)&=\mathbb Z a\oplus\mathbb Z b,\\
C_0(X)&=\mathbb Z,\\
d_2(1)&=-b,\qquad d_1=0
\end{aligned}
$$

です。

[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) により $H_2(X)=0$、$H_1(X)=\mathbb Z a$、$H_0(X)=\mathbb Z$ です。他の次数は零です。

包含 $A\to X$ は $H_1$ で $a$ を $a$ に送り、$H_0$ で連結成分の生成元を送るので同型です。

[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) では $H_q(A)\to H_q(X)$ が全次数で同型なので、$H_q(X)\to H_q(X,A)$ は零、接続準同型は単射かつ像が零となり、全相対群は零になります。

しかし基本群は異なります。貼った二次円板の中心を除いた開集合 $U$ は外側へ放射状に縮めれば二つのループの和へ変形レトラクトし、円板の内部 $V$ は可縮です。$U\cap V$ は穴あき開円板で、円周へ変形レトラクトします。

三つとも道連結であり、$U\cap V$ の一周は $U$ の中で付着語 $aba^{-1}b^{-2}$ に、$V$ の中で単位元に移ります（基点は交わりに選び、ループの頂点へ道で移します）。

[花束の基本群](../../ATOP/ATOP8/index.md#thm-atop8-bouquet-group) と [van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) により、自由群にこの語を単位元とする関係を課した群、すなわち基本群の表示は

$$
\pi_1(X)=\langle a,b\mid aba^{-1}=b^2\rangle
$$

です。関係式は付着円周の語を単位元にすることから出ます。実直線上の可逆な写像に $a(x)=2x$、$b(x)=x+1$ を対応させると、

$$
a b a^{-1}(x)=2(x/2+1)=x+2=b^2(x).
$$

[群の表示からの準同型](../../ATOP/ATOP7/index.md#prop-atop7-presentation-maps) が得られます。$a$ のどの整数冪も0を固定しますが、$b$ は0を1へ送ります。よって $b$ は $a$ の冪ではなく、包含は基本群上全射ではありません。従ってホモトピー同値ではありません。これは一般のCW対での反例であり、この二次元複体自体を滑らかなコボルディズムとは主張していません。

## 7. 積に相殺対を入れる

$d=6$ の積 $W=M\times I$ を考えます。内部の小さい座標領域で [臨界点対の生成の局所模型](../../MORS/MORS11/index.md#prop-mors11-birth-model) の形

$$
f_a(s,u,v)=s^3/3-as-\|u\|^2+\|v\|^2
$$

を見ます。$u\in\mathbb R^2$、$v\in\mathbb R^3$ なので次元は $1+2+3=6$。

パラメータ $a>0$ を固定し、座標 $(s,u_1,u_2,v_1,v_2,v_3)$ について微分します。臨界点はすべての一次偏導関数が零になる点なので、

$$
\frac{\partial f_a}{\partial s}=s^2-a,\qquad
\frac{\partial f_a}{\partial u_i}=-2u_i,\qquad
\frac{\partial f_a}{\partial v_j}=2v_j
$$

より $(\pm\sqrt a,0,0)$ です。交差偏微分は零なので、[臨界点における Hessian](../../MORS/MORS6/index.md#def-mors6-critical-hessian) の座標行列は

$$
\operatorname{diag}(2s,-2,-2,2,2,2)
$$

です。両根で全対角成分が非零なので非退化です。[非退化臨界点と Morse 指数](../../MORS/MORS6/index.md#def-mors6-nondegenerate) により負の固有値の個数を数えると、正の根では2、負の根ではさらに $s$ 方向の1本が加わり3です。

臨界値は $s^2=a$ と $u=v=0$ を使うと

$$
f_a(s,0,0)=s(s^2/3-a)=-2as/3
$$

なので、正の根で $-2a^{3/2}/3$、負の根で $2a^{3/2}/3$ です。よって高さの順に指数2、3の対です。

実際のハンドル分解で、この二つが [幾何的相殺対](../../MORS/MORS11/index.md#def-mors11-cancelling-pair) として積の出口カラーに挿入された場合、[ハンドル相殺定理](../../MORS/MORS11/index.md#thm-mors11-handle-cancellation) により付着領域の近傍に局在した変形で元の積に戻ります。入口には触れず、出口も残った境界として対応します。従って両端の包含はホモトピー同値です。局所多項式の臨界点数だけから任意の大域的な二つのハンドルが相殺できるとは結論しません。幾何的条件が必要です。

## 8. 演習

<a id="ex-cbo2-a01"></a>
### CBO2-A01 付着面と芯
- Level: A

$d=7,k=3$ のハンドルの二因子、付着面、芯、双対指数を求めよ。

<!-- solution-start -->
**詳細解答**

[ハンドル](../../MORS/MORS8/index.md#def-mors8-handle) の第二因子の次元は $7-3=4$。従って $H=D^3\times D^4$、付着面は $S^2\times D^4$（次元6）、芯は $D^3\times\{0\}$（次元3）。[双対ハンドル](../../MORS/MORS9/index.md#prop-mors9-dual-handle) で因子を交換すると指数4となる。
<!-- solution-end -->

<a id="ex-cbo2-a02"></a>
### CBO2-A02 台帳の反転
- Level: A

$d=8$ で入口からの指数列が $(0,2,2,5,8)$ のとき、出口からの列を求めよ。

<!-- solution-start -->
**詳細解答**

最後のハンドルから逆順に読み、各指数を8から引く。

$$
(8-8,8-5,8-2,8-2,8-0)=(0,3,6,6,8).
$$

0と8も [双対ハンドル](../../MORS/MORS9/index.md#prop-mors9-dual-handle) の規約に従い交換される。
<!-- solution-end -->

<a id="ex-cbo2-a03"></a>
### CBO2-A03 芯に縮む点
- Level: A

芯への縮約で $r=1/4,s=1/2$ の場合の $\lambda,s'$ と縮約後の第一因子のノルムを求めよ。$r=3/4,s=3/4$ の場合も求めよ。

<!-- solution-start -->
**詳細解答**

[芯への相対縮約](#prop-cbo2-core-reduction) の式に代入する。最初は $(2-s)/2=3/4$ が $r=1/4$ より大きいので

$$
\lambda=4/3,\quad s'=2-(4/3)(3/2)=0,\quad
\lambda r=1/3.
$$

芯に到達する。二番目では $(2-s)/2=5/8<3/4$ なので

$$
\lambda=4/3,\quad s'=2-(4/3)(5/4)=1/3,\quad
\lambda r=1.
$$

付着面に到達する。第二因子のノルムは元の $3/4$ から $1/3$ に減る。
<!-- solution-end -->

<a id="ex-cbo2-a04"></a>
### CBO2-A04 積の出口
- Level: A

$W=M\times[2,5]$ の出口への包含がホモトピー同値であることを明示的な写像と変形で確認せよ。

<!-- solution-start -->
**詳細解答**

出口包含は $i(x)=(x,5)$、射影は $p(x,t)=x$。よって $pi=\mathrm{id}_M$。もう一方は $ip(x,t)=(x,5)$ である。

$$
F((x,t),s)=(x,(1-s)t+5s)
$$

は $0\le s\le1$ で区間 $[2,5]$ に留まり、時刻0で恒等、時刻1で $ip$ である。$t=5$ なら全時刻で5なので出口を固定する。[ホモトピー同値](../../ATOP/ATOP2/index.md#def-atop2-homotopy-equivalence) の両条件が成り立つ。
<!-- solution-end -->

<a id="ex-cbo2-b01"></a>
### CBO2-B01 長完全列の逆向き
- Level: B

$H_{q+1}(X,A)=H_q(X,A)=0$ のとき $H_q(A)\to H_q(X)$ が同型となることを、核と像を使って説明せよ。$q=0$ も含める。

<!-- solution-start -->
**詳細解答**

[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の該当部分を抜くと

$$
0\longrightarrow H_q(A)\xrightarrow{i_*}H_q(X)
\longrightarrow0.
$$

左の写像の像は零群なので $\ker i_*=0$、右の写像は零写像なのでその核は $H_q(X)$ 全体であり $\operatorname{im}i_*=H_q(X)$。従って単射かつ全射である。$q=0$ でも列は $H_1(X,A)$ から始まるこの部分を含むため同じ論証が成立する。単連結性などを追加しない限り、ここで得たのはホモロジー上の同型までである。
<!-- solution-end -->

<a id="ex-cbo2-b02"></a>
### CBO2-B02 二つの相対群を区別する
- Level: B

$A$ を一点、$X=S^1$ とする。包含がホモトピー同値でないことを相対一次類と相対一次ホモロジーの両方で確かめよ。

<!-- solution-start -->
**詳細解答**

[対のホモトピー長完全列](../../HTOP/HTOP1/index.md#thm-htop1-exact) で $\pi_1(A)=1$、$\pi_0(A)$ は一点だから、$\pi_1(X)$ から相対一次類への写像は基点の逆像が単位元だけであり、特に非自明な元が基点に移らない。[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) は $\mathbb Z$ なので円周を正向きに一周する生成元の類が相対一次類でも非自明である。

ホモロジーでは [長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) により

$$
0\longrightarrow H_1(S^1)\longrightarrow H_1(X,A)
\longrightarrow\mathbb Z\xrightarrow{\mathrm{id}}\mathbb Z.
$$

円周のCW模型は頂点一つと辺一つで辺の両端が同じ頂点、従って境界は零である。[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) より $H_1(S^1)=\mathbb Z$。完全性から相対一次群も $\mathbb Z$ である。[境界包含と相対ホモロジーの判定](#prop-cbo2-relative-homology-criterion) の必要条件が破れる。
<!-- solution-end -->

<a id="ex-cbo2-b03"></a>
### CBO2-B03 途中段階と最終段階
- Level: B

$W$ を $S^2\times[0,1]$ に指数0の三次元ハンドルを別成分として付け、その成分と元の出口の間に指数1のハンドルを付けたものとする。二つのハンドルが幾何的相殺対なら、入口と出口の包含を判定せよ。指数0だけを付けた途中段階では入口包含が同値でない理由も述べよ。

<!-- solution-start -->
**詳細解答**

指数0だけの段階は元の積と別の三次元円板の非交和なので、入口の一つの成分から全体の二成分への写像は全射でない。ホモトピー同値なら [弱ホモトピー同値](../../HTOP/HTOP5/index.md#prop-htop5-homotopy-implies-weak) でなければならず、ここでは成立しない。

指数1を加えると二成分は結ばれる。さらに仮定された幾何的相殺条件により [ハンドル相殺定理](../../MORS/MORS11/index.md#thm-mors11-handle-cancellation) を $S^2\times I$ の出口近傍に適用でき、入口を固定した積へ戻る。出口も微分同相により積の出口へ送られる。[積の両端の判定](#def-cbo2-h-cobordism) の射影と区間方向の変形をこの微分同相で運べば、両包含ともホモトピー同値である。成分が一つになったことだけでは高次の同値は保証されず、ここでは相殺条件まで使っている。
<!-- solution-end -->

<a id="ex-cbo2-b04"></a>
### CBO2-B04 一段階と全体
- Level: B

六次元の積に指数2、3の幾何的相殺対を順に付ける。入口カラーを $A$、第一段階を $B$、第二段階を $C$ とする。各一段階の相対ホモロジー群と $H_q(C,A)$ を求め、結果が矛盾しない理由を説明せよ。

<!-- solution-start -->
**詳細解答**

[一回のハンドル付着の相対ホモロジー](#prop-cbo2-one-handle-homology) を $k=2$ と $k=3$ に適用する。

$$
H_q(B,A)=
\begin{cases}\mathbb Z&q=2,\\0&q\ne2,\end{cases}
\qquad
H_q(C,B)=
\begin{cases}\mathbb Z&q=3,\\0&q\ne3.\end{cases}
$$

[ハンドル相殺定理](../../MORS/MORS11/index.md#thm-mors11-handle-cancellation) で $C$ は入口を保った積と微分同相になる。入口は $A$ にも $C$ にもホモトピー同値に入る。

入口から $A,C$ への包含を $i:M\to A$、$k:M\to C$、$A\to C$ を $j$ と書くと $ji=k$ である。

$i,k$ のホモトピー逆を $r:A\to M$、$p:C\to M$ とすると、$j\simeq jir=kr$ だから、$ip:C\to A$ は

$$
(ip)j\simeq ipkr\simeq ir\simeq\mathrm{id}_A,
\qquad j(ip)=kp\simeq\mathrm{id}_C
$$

を満たす。従って $j$ はホモトピー同値である。[境界包含と相対ホモロジーの判定](#prop-cbo2-relative-homology-criterion) から $H_q(C,A)=0$ が全次数で成立する。一段階の相対群と初期領域からの相対群は異なる対の群なので矛盾しない。
<!-- solution-end -->

<a id="ex-cbo2-c01"></a>
### CBO2-C01 相対ホモロジーが消えても残る道
- Level: C

$A=S^1$ のループを $a$ とする。新しいループ $b$ と、語 $aba^{-1}b^{-1}b^{-1}b^{-1}$ に沿う二次胞体を加えて $X$ を作る。相対ホモロジーを求め、包含がホモトピー同値か判定せよ。次に $b$ の指数和が $-1$ になるよう語を変えた場合も、基本群を調べる必要があることを本文の例で説明せよ。

<!-- solution-start -->
**詳細解答**

一次胞体は $a,b$、二次胞体は一枚である。[胞体鎖群と胞体境界](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) を使う。頂点一つなので $d_1=0$。$a$ の指数和は0、$b$ の指数和は $1-3=-2$ であり、[胞体境界の係数公式](../../ATOP/ATOP22/index.md#thm-atop22-incidence) から

$$
d_2(1)=-2b.
$$

$d_2:\mathbb Z\to\mathbb Za\oplus\mathbb Zb$ は $m\mapsto-2mb$ なので単射である。[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) より $H_2(X)=0$。一次群は

$$
H_1(X)=(\mathbb Za\oplus\mathbb Zb)/(2\mathbb Zb)
\cong\mathbb Z\oplus\mathbb Z/2\mathbb Z.
$$

包含の $H_1$ 上の像は自由成分 $\mathbb Za$、核は零である。$H_0$ 上の写像は両空間が連結なので同型である。

[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の二次部分では $H_2(X)=0$ と $H_1(A)\to H_1(X)$ の単射性から $H_2(X,A)=0$。一次部分では $H_0(A)\to H_0(X)$ の単射性から $H_1(X)\to H_1(X,A)$ が全射、その核は $\mathbb Za$ である。

$$
H_1(X,A)\cong\mathbb Z/2\mathbb Z.
$$

零次は $H_0(A)\to H_0(X)$ の全射性により零、高次も絶対群が零なので零である。従って包含はホモトピー同値でない。

語を $aba^{-1}b^{-2}$ に変えると $d_2(1)=-b$ となり、同じ計算で $H_1(X,A)=0$、他の相対群も零になる。

しかし第6節の開集合 $U,V$ による [van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) の計算では、基本群の表示は $\langle a,b\mid aba^{-1}=b^2\rangle$ である。

$a(x)=2x$、$b(x)=x+1$ は $aba^{-1}(x)=2(x/2+1)=x+2=b^2(x)$ を満たす。[群の表示からの準同型](../../ATOP/ATOP7/index.md#prop-atop7-presentation-maps) により実直線の可逆写像の群への準同型が得られる。

$b$ の像は0を動かすのに $a$ のどの冪も0を固定する。よって $b$ は $a$ の冪でなく包含は基本群上全射でない。この場合もホモトピー同値ではない。相対ホモロジーだけでは二番目の失敗を検出できない。
<!-- solution-end -->

## 9. まとめ

入口と出口でハンドルを読み直すと指数が補数に変わり、各付着の位相的な新規情報は芯円板に集約できる。両境界の包含のホモトピー同値が h-cobordism の条件であり、相対ホモトピーの消滅はこの条件を捉える。相対ホモロジーは必要条件で、単連結CW型では十分条件にもなる。次講では指数順の相対鎖複体を作り、そのホモロジーが零となることを計算可能な条件に翻訳する。
