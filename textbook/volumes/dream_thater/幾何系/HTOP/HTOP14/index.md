# HTOP14 J準同型・安定ホモトピーと球面の微分構造への接続

[HTOP13の安定束](../HTOP13/index.md#def-htop13-stable)では、自明な座標を加えても残る束の情報を調べました。[HTOP9の球面の安定ホモトピー群](../HTOP9/index.md#def-htop9-stable-sphere-group)では、始域と終域を一緒に懸垂しました。本講の問いは、座標の回転を球面写像に変換し、この二種類の安定化を結び付けられるか、です。さらに、この変換が球面の滑らかな構造を調べる際にどのような役割を持つかを見ます。

本講では MORS4 の法束・標構・管状近傍と、IWA14 の Bernoulli数の定義・係数計算だけを追加で用います。IWA14 の $p$ 進理論は必要ありません。

## 1. 直交行列を球面写像にする

整数 $n\ge2$ を固定します。[直交群・特殊直交群](../../../代数系/LIE/LIE3/index.md#def-lie3-orthogonal-groups)を $O(n),SO(n)$ と書き、基点は単位行列 $I_n$ とします。

直交行列 $A$ は $A^TA=I_n$ を満たし、$SO(n)$ ではさらに $\det A=1$ です。

ここで使う球面は単位球面 $S^{n-1}$ ではなく、$\mathbb R^n$ の一点コンパクト化 $S^n=\mathbb R^n\cup\{\infty\}$ です。有限点では通常の開集合を、$\infty$ の近傍ではコンパクト集合の補集合を用います。逆立体射影で通常の球面と同相で、$\infty$ を基点とします。

また $I=[0,1]$ として、[高次ホモトピー群の立方体表示](../HTOP1/index.md#def-htop1-absolute)と同じく $I^n/\partial I^n$ と同一視します。

内部の各座標 $t$ を $\tan(\pi(t-1/2))$ で実直線へ写し、境界を $\infty$ へ送ることで、この同一視を座標順序とともに固定できます。

例えば平面回転

$$
R_\theta=
\begin{pmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{pmatrix}
$$

は $x\in\mathbb R^2$ の長さを変えません。従って $x$ がどの方向から無限遠へ向かっても $R_\theta x$ は無限遠へ向かい、球面上でも連続な写像になります。回転角を変えると球面写像の族が得られます。

この族を一つの写像と見るため、$S^n$ から自分自身への基点付き連続写像全体を考えます。球面には通常の球面距離 $d$ を選び、写像の距離は $\max_{x\in S^n}d(f(x),g(x))$ とします。この距離の位相は一様収束の位相です。

$M_n$ はこの写像全体の空間、$e_n$ は恒等写像、$c_n$ は $\infty$ への定値写像です。

<a id="def-htop14-orthogonal-action"></a>

<!-- formal-statement-start -->
> **定義（直交作用の球面写像族）**
> 整数 $n\ge2$ に対し、基点付き写像空間 $M_n$ に次の写像を定める。

$$
a_n:SO(n)\longrightarrow M_n,\qquad
a_n(A)(x)=
\begin{cases}
Ax&x\in\mathbb R^n,\\
\infty&x=\infty.
\end{cases}
$$

> $M_n$ の基点には恒等写像 $e_n$ を取る。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop14-orthogonal-action -->
**定義の確認**：$A=R_{\pi/2}$ とします。列ベクトル $(1,0)^T$ は $(0,1)^T$ に写り、$\infty$ は $\infty$ に写ります。

標準基底に関する行列の第 $i$ 列は第 $i$ 基底ベクトルの像です。$(A^TA)_{ij}$ はその第 $i$ 列と第 $j$ 列の内積なので、二列の長さが1で内積が0であることは $A^TA=I_2$ を意味します。

$$
A=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad \det A=0\cdot0-(-1)\cdot1=1.
$$

よって[特殊直交群の定義](../../../代数系/LIE/LIE3/index.md#def-lie3-orthogonal-groups)の両条件を満たします。

有限点での連続性は行列積の連続性、無限遠での連続性は $|Ax|=|x|$ から得られます。

$A=I_2$ のとき全ての点が不変なので $a_2(I_2)=e_2$ です。

角度を変えても同じ長さの保存が成立するため、球面上の作用は角度と点について同時に連続です。コンパクトな球面上ではこの連続性から写像族の一様収束も従います。
<!-- definition-example-end -->

<a id="thm-htop14-action-continuity"></a>

<!-- formal-statement-start -->
> **命題（直交作用の連続性と安定化）**
> $n\ge2$ に対して $a_n$ は基点付き連続写像である。$s_n(A)=\operatorname{diag}(A,1)$ とし、$\Sigma f$ を最後の座標を加えた被約懸垂とする。このとき

$$
a_{n+1}(s_n(A))=\Sigma a_n(A)
$$

> が一点コンパクト化の標準同一視の下で成立する。
<!-- formal-statement-end -->

懸垂する座標を固定していることが重要です。作用を新しい座標でも回転させる操作とは違います。

<!-- proof-start -->
### 証明

有限点の近傍で $(A,x)\mapsto Ax$ は行列成分と座標の積和なので連続です。無限遠の任意の近傍はある閉球の外側を含みます。

$|Ax|=|x|$ により、入力がその球の外側なら全ての $A$ について出力も外側です。よって $(A,x)$ に関して無限遠でも連続です。

$SO(n)$ は行列空間内の閉有界集合です。閉性は $A^TA=I_n,\det A=1$ という連続な等式から、有界性は各列の長さ1から従います。

従って $SO(n)\times S^n$ はコンパクトであり、作用は一様連続です。

$A_j\to A$ なら同じ入力 $x$ について一様に $a_n(A_j)(x)\to a_n(A)(x)$ が成立します。これは $M_n$ への連続性そのものです。単位行列の作用は恒等写像です。

[被約懸垂](../HTOP7/index.md#def-htop7-suspension)の商を $I^n\times I$ で表すと、潰す部分は

$$
(\partial I^n\times I)\cup(I^n\times\partial I)
=\partial I^{n+1}.
$$

内部での最後の座標を $u\in\mathbb R$ と書けば、$\Sigma a_n(A)$ は $(x,u)\mapsto(Ax,u)$ です。一方

$$
s_n(A)\begin{pmatrix}x\\u\end{pmatrix}
=\begin{pmatrix}Ax\\u\end{pmatrix}.
$$

両写像は無限遠でも基点を保つので一致します。
<!-- proof-end -->

## 2. 恒等写像を基点とする族から球面写像へ

$k\ge1$ とします。[高次ホモトピー群](../HTOP1/index.md#def-htop1-absolute)の代表を使うと、$A:I^k\to SO(n)$ で境界では $A=I_n$ となるものは $\pi_k(SO(n),I_n)$ の元の代表です。

ここで $[A]$ は代表写像 $A$ のホモトピー類、$t\in I^k$ は族のパラメータ、$x\in S^n$ は各球面写像への入力です。作用で得る $F(t,x)=a_n(A(t))(x)$ は、$t\in\partial I^k$ では $F(t,x)=x$ です。ここを一点に潰してしまうことはできません。恒等写像と定値写像は異なるからです。

この問題を解くには、球面写像を立方体の第一座標について前後につなぎます。$f,g\in M_n$ を $I^n\to S^n$ として表し、$x=(v,y)$（$v\in I,y\in I^{n-1}$）と書きます。連結操作を

$$
(f*g)(v,y)=
\begin{cases}
f(2v,y)&0\le v\le 1/2,\\
g(2v-1,y)&1/2\le v\le1
\end{cases}
$$

とします。両側の接合面で値は $\infty$ なので連続で、境界全体も $\infty$ です。$e_n^{-}(v,y)=e_n(1-v,y)$ と書きます。これは行列の逆ではなく第一座標の反転です。ここで $e_n(v,y)$ のように書くときは、球面上の写像 $e_n$ と立方体から球面への商写像との合成を表します。

写像 $T_n(f)=f*e_n^{-}$ を考えると、$T_n(e_n)=h_n=e_n*e_n^{-}$ となります。これはまだ定値写像そのものではありませんが、往復の長さを縮めることで定値写像へ連続に変形できます。

$$
H_n(s)(v,y)=
\begin{cases}
e_n(2(1-s)v,y)&v\le1/2,\\
e_n(2(1-s)(1-v),y)&v\ge1/2 .
\end{cases}
$$

$s=0$ では $h_n$、$s=1$ では全ての値が $\infty$ です。$v=1/2$ で二つの式は $e_n(1-s,y)$ に一致し、$v=0,1$ では第一座標が0となります。$y$ の境界でも値は $\infty$ なので、各 $s$ で基点付き写像です。

<a id="thm-htop14-mapping-adjunction"></a>

<!-- formal-statement-start -->
> **命題（定値写像を基点とする写像族の球面表示）**
> $n\ge2,k\ge1$ とする。上の写像空間 $M_n$ の基点を $c_n$ とすると、評価によって自然な群同型が定まる。

$$
\pi_k(M_n,c_n)\cong\pi_{k+n}(S^n,\infty).
$$
<!-- formal-statement-end -->

核心は、パラメータ側の境界と入力側の境界をまとめて一つの立方体の境界にすることです。

<!-- proof-start -->
### 証明

代表 $G:I^k\to M_n$ を取り、$G(\partial I^k)=c_n$ とします。評価写像 $g(t,x)=G(t)(x)$ は連続です。実際、$(t,x)$ から $(t',x')$ へ動かしたときの距離は

$$
d(G(t)(x),G(t')(x'))
\le d(G(t)(x),G(t)(x'))
+\sup_z d(G(t)(z),G(t')(z))
$$

で抑えられます。第一項は固定した写像の連続性で、第二項は写像空間への連続性で0に近付きます。

立方体で表すと、$g$ は

$$
(\partial I^k\times I^n)\cup(I^k\times\partial I^n)
=\partial I^{k+n}
$$

を $\infty$ へ送るので、$I^{k+n}/\partial I^{k+n}=S^{k+n}$ からの基点付き写像になります。

逆にこの球面写像を商写像で引き戻せば $g$ を得ます。$I^{k+n}$ はコンパクトで $g$ は一様連続だから、$t\to t'$ に対する $g(t,x)$ と $g(t',x)$ の距離は $x$ に一様に0へ近付きます。

従って $t\mapsto g(t,-)$ は $M_n$ への連続写像で、境界では定値です。二つの操作は互いに逆です。

ホモトピーについても追加の区間パラメータを含むコンパクトな積で同じ議論が成立します。[ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group)の積はパラメータの第一座標で連結します。球面の表示ではその座標は $k+n$ 個の座標の最初のものなので、評価前後で連結が一致します。よって群同型です。
<!-- proof-end -->

<a id="def-htop14-finite-j"></a>

<!-- formal-statement-start -->
> **定義（有限段のJ準同型）**
> $n\ge2,k\ge1$ とする。[直交作用の球面写像族](#def-htop14-orthogonal-action)が誘導する写像、$T_n$ が誘導する写像、$H_n$ に沿う基点変更、[写像族の球面表示](#thm-htop14-mapping-adjunction)を順に合成して

$$
J_{k,n}:\pi_k(SO(n),I_n)\longrightarrow\pi_{k+n}(S^n,\infty)
$$

> を定める。ここで $T_n(f)=f*e_n^{-}$、$H_n$ は $e_n*e_n^{-}$ から $c_n$ への上記の道である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop14-finite-j -->
**定義の確認**：$k=1,n=2$ として定値の行列ループ $A(t)=I_2$ を取ります。境界で単位行列という条件を満たします。

作用の像は定値の写像族で、次の二段階で移ります。

$$
t\mapsto e_2,\qquad t\mapsto T_2(e_2)=h_2.
$$

$H_2$ による基点変更では、パラメータ立方体の中央に $h_2$ を置き、境界に向けて $H_2$ に沿わせます。この族全体は縮約可能です。

実際、中央の値と境界の間を $H_2(s+(1-s)u)$（$u$ は元の道のパラメータ）で変形すると、$s=1$ で全て $c_2$ になります。

従って評価後の $S^3\to S^2$ は零類です。始域の零類が終域の零類に対応することを直接確認できました。
<!-- definition-example-end -->

<a id="thm-htop14-j-compatibility"></a>

<!-- formal-statement-start -->
> **定理（J準同型の加法性と懸垂整合性）**
> $n\ge2,k\ge1$ に対し $J_{k,n}$ は群準同型であり、$s_n(A)=\operatorname{diag}(A,1)$ が誘導する写像 $(s_n)_*$ と懸垂準同型 $E_{k+n}$ について

$$
E_{k+n}\circ J_{k,n}
=J_{k,n+1}\circ(s_n)_*
$$

> が成立する。
<!-- formal-statement-end -->

写像族を連結する座標と、懸垂で追加する座標を別に取ったので、基点を変更する操作も懸垂と両立します。

なお $T_n$ は成分を移すホモトピー同値です。逆向きには $f\mapsto f*e_n$ を使います。

三つの写像を連結するとき、分割点を連続に動かして括弧の付け方を変えられます。すると往復部分 $e_n^{-}*e_n$ または $e_n*e_n^{-}$ を縮約できます。残る定値部分の長さを0にすれば元の $f$ に戻ります。これらの変形は写像とパラメータについて連続であり、写像空間上のホモトピーを与えます。

<!-- proof-start -->
### 証明

$a_n$ は[直交作用の連続性と安定化](#thm-htop14-action-continuity)により基点付き連続です。$T_n$ は一様距離について連続です。第一半分の評価は $f$ によって変わり、第二半分は固定写像なので、二つの像の距離は元の写像間の一様距離以下です。

基点付き写像はパラメータの連結と合成の順序を交換できるので、誘導写像は群準同型です。$T_n$ は基点を $e_n$ から $h_n$ へ写すので、この主張を適用できます。

さらに[ホモトピー類の基点変更](../HTOP1/index.md#def-htop1-transport)と[基点変更と基本群の作用](../HTOP1/index.md#thm-htop1-action)により、道 $H_n$ に沿う変更は群同型です。

最後に[写像族の球面表示](#thm-htop14-mapping-adjunction)は群同型です。従って合成 $J_{k,n}$ は群準同型になります。

整合性を調べます。$S^{n+1}$ の立方体表示の最後の座標を $w$ とします。[被約懸垂](../HTOP7/index.md#def-htop7-suspension)では内部の点を $[x,w]$ と書き、$(\Sigma f)([x,w])=[f(x),w]$ です。

この操作は写像空間上連続です。商への写像はコンパクトな積上で一様連続なので、$f$ の一様な変化が $\Sigma f$ の一様な変化を与えます。

直交作用の整合性は既に示しました。第一座標 $v$ の連結は $w$ を動かさないので

$$
\Sigma(f*e_n^{-})=(\Sigma f)*e_{n+1}^{-}.
$$

同じ理由で $\Sigma H_n(s)=H_{n+1}(s)$ です。従って基点変更も両立します。具体的には、代表の中央を縮小して配置し、その外側を $H_n$ で埋める操作を行ってから懸垂しても、先に懸垂して $H_{n+1}$ で埋めても各パラメータで同じ写像となります。

評価の段では $g(t,x)$ が $[g(t,x),w]$ に移り、立方体の座標順は $(t,x,w)$ です。これは [懸垂準同型](../HTOP8/index.md#def-htop8-suspension-map) の最後に座標を追加する表示そのものです。以上の四段の両立を順に合成すれば、主張の等式が得られます。
<!-- proof-end -->

## 3. 安定なJ準同型を作る

$k=1$ の場合も $SO(n)$ の基本群は可換です。単位行列を基点とする二つのループについて、連結と点ごとの行列積を直接比較します。単位元の定値ループを $1$ と書くと、ホモトピー類上で

$$
(a*1)\cdot(1*b)=a*b,\qquad
(1*a)\cdot(b*1)=b*a
$$

です。左辺はそれぞれ点ごとの積 $a\cdot b$ の類と同じになります。

第一式の左辺は前半で $a(2t)I_n$、後半で $I_nb(2t-1)$ となります。第二式の左辺は前半で $I_nb(2t)$、後半で $a(2t-1)I_n$ となります。

[ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group)により $a*1$ と $1*a$ はどちらも $a$ と基点固定でホモトピックで、$b$ についても同じです。二つのホモトピーを各時刻で行列積にすれば、両式の左辺はともに $a\cdot b$ と基点固定でホモトピックになります。従って $[a*b]=[b*a]$ であり、連結は可換です。

$k\ge2$ では [ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group)から可換性が従います。

これにより、行列のサイズを増やす準同型の列にも [可換群の列の直極限](../HTOP9/index.md#def-htop9-sequential-colimit) を使えます。

<a id="def-htop14-stable-j"></a>

<!-- formal-statement-start -->
> **定義（安定J準同型）**
> 整数 $k\ge1$ に対し、直交群の安定群を

$$
G_k=\varinjlim_{n\ge2}\pi_k(SO(n),I_n)
$$

> とする。構造写像は $A\mapsto\operatorname{diag}(A,1)$ が誘導する写像である。球面の安定ホモトピー群を $\pi_k^S$ とすると、安定J準同型 $J_k:G_k\to\pi_k^S$ は

$$
J_k([n,\alpha])=[n,J_{k,n}(\alpha)]
$$

> で定める。
<!-- formal-statement-end -->

通常の記法では $G_k=\pi_k(SO)$ と書きます。$k\ge1$ では $O(n)$ の単位元を含む連結成分に代表が留まるため、安定直交群を $O$ と書く文献でも同じ群を扱っています。

<!-- definition-example-start: def-htop14-stable-j -->
**定義の確認**：$k=1$ の行列ループ $A(t)=R_{2\pi t}$ を段2に取ります。$t=0,1$ では $I_2$、連続で各点で行列式1なので有効な代表です。

次の段3の代表は同じ安定類を表します。

$$
B(t)=\operatorname{diag}(A(t),1).
$$

[J準同型の加法性と懸垂整合性](#thm-htop14-j-compatibility)から $J_{1,3}([B])=E_3(J_{1,2}([A]))$ なので、定義による二つの像は段3で一致します。

ここで球面写像の次元は段2で $3\to2$、段3で $4\to3$ です。零類かどうかと、代表によらないことは別の問いです。
<!-- definition-example-end -->

<a id="thm-htop14-stable-j-well-defined"></a>

<!-- formal-statement-start -->
> **命題（安定J準同型の代表独立性）**
> 上の $J_k$ は代表によらず定まり、群準同型である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

二つの代表 $(n,\alpha),(m,\beta)$ が段 $l\ge\max(n,m)$ で一致したとします。

$s_{n,l}$ を直交群の段間写像の合成、$E_{n,l}$ を球面側の段間写像の合成と書きます。[J準同型の加法性と懸垂整合性](#thm-htop14-j-compatibility)を繰り返し用いると

$$
E_{n,l}J_{k,n}(\alpha)=J_{k,l}((s_{n,l})_*\alpha),
$$

$$
E_{m,l}J_{k,m}(\beta)=J_{k,l}((s_{m,l})_*\beta).
$$

右辺は仮定によって等しいので、[直極限の一致条件](../HTOP9/index.md#def-htop9-sequential-colimit)によって球面側の二つの類は等しくなります。

和を共通段 $l$ で計算します。$a=(s_{n,l})_*\alpha,b=(s_{m,l})_*\beta$ とすれば、有限段の加法性から

$$
J_k([l,a+b])=[l,J_{k,l}(a)+J_{k,l}(b)].
$$

右辺は直極限の和の定義によって $J_k([n,\alpha])+J_k([m,\beta])$ に等しいです。これで代表独立性と加法性が確認できました。
<!-- proof-end -->

一方、[安定球面群の計算範囲](../HTOP9/index.md#thm-htop9-stable-sphere-range)により球面側では $n\ge k+2$ の段だけで安定な値を判定できます。これは直交群側の安定範囲を保証する条件ではありません。

## 4. 像の計算：どのくらいの情報が直交群から来るか

準同型の像 $\operatorname{im}J_k$ は、直交行列の族から得られる安定な球面写像の類全体です。これを知ると、直交群から説明できる部分と、それ以外を区別できます。

ここで像の一般的な計算を外部定理として導入します。[Bernoulli数](../../../代数系/IWA/IWA14/index.md#def-iwa14-bernoulli) $B_j$ は形式的べき級数

$$
\frac{z}{e^z-1}=\sum_{j=0}^{\infty}B_j\frac{z^j}{j!}
$$

の係数です。右辺に $(e^z-1)/z=\sum_{h\ge0}z^h/(h+1)!$ を掛けると定数1になります。$z^j$ の係数を比較すると $B_0=1$、$j\ge1$ では

$$
0=\sum_{i=0}^j\frac{B_i}{i!(j-i+1)!}.
$$

両辺を $(j+1)!$ 倍すれば

$$
\sum_{i=0}^j\binom{j+1}{i}B_i=0
$$

を得ます。例えば $1+2B_1=0$、$1+3B_1+3B_2=0$ より $B_1=-1/2,B_2=1/6$ です。

<a id="thm-htop14-image-j"></a>

<!-- formal-statement-start -->
> **定理（安定J準同型の像の計算）**
> 正整数 $k$ について、$\operatorname{im}J_k$ は次の巡回群である。
>
> - $k=4r-1$、$r\ge1$ では位数は $B_{2r}/(4r)$ を既約分数にしたときの正の分母。
> - $k\equiv0,1\pmod8$ では位数2。
> - 残る $k\equiv2,4,5,6\pmod8$ では零群。
<!-- formal-statement-end -->

外部入力です。Adamsの計算とAdams予想の解決を用いた像の定理であり、証明は本講で扱う範囲を越えます。出典は Adams, *On the groups J(X). IV* (1966) と Quillen, *The Adams conjecture* (1971)、定理のまとめは Ji, *The J-homomorphism*, Theorem 2.1（そこでは偶数番のBernoulli数を番号付けし直しています）です。本講の定義は作用を恒等写像の成分から定値写像の成分へ移す表示です。QuickのLecture 30およびMathewのDefinition 1はこの写像空間による定義を採用しています。球面の座標順による全体の符号差は像を変えません。

例えば $k=3$ では $r=1$ なので $B_2/(4\cdot1)=1/24$、従って像は位数24です。

$k=7$ では $B_4=-1/30$ なので $B_4/8=-1/240$、位数240です。

$k=1$ では位数2であり、[最初の二つの安定球面群の計算](../HTOP9/index.md#ref-htop9-low-stems)による $\pi_1^S\cong\mathbb Z/2\mathbb Z$ と合わせれば、この次数では全射です。像の位数を知ることだけでは一般の終域の群全体は決まりません。

## 5. 球面の微分構造への接続

球面に似た空間を考えるとき、ホモトピー同値であることと微分同相であることを区別する必要があります。ここでは $k\ge5$ の閉（コンパクトで境界なし）向き付き滑らかな $k$ 次元多様体で、$S^k$ とホモトピー同値なものを考えます。このような多様体をホモトピー球面と呼びます。球面との微分同相が存在しないものは異種球面です。

滑らかな多様体 $M$ を大きな球面 $S^{k+n}$ に埋め込むと、各点の接空間の直交補空間が $n$ 次元の法空間になります。これを集めた[法束](../../MORS/MORS4/index.md#def-mors4-normal-bundle)を $\nu$ とします。

法束が滑らかな束として自明なら、その各ファイバーに滑らかに変化する順序付き基底を取れます。このような基底の族が[法束の標構](../../MORS/MORS4/index.md#def-mors4-framing)です。

以下では向きに適合する正規直交基底を用います。追加の自明な座標を許してこの基底を選ぶ操作が安定フレーム付けです。

<a id="def-htop14-framed-sphere"></a>

<!-- formal-statement-start -->
> **定義（法束の安定フレーム付け）**
> 向き付き閉滑らかな多様体 $M^k$ の埋込み $M\subset S^{k+n}$ に対し、法束 $\nu$ の自明な向き付き直線束との直和に、向きを保つ正規直交基底の滑らかな族を指定する。自明な標準基底を末尾に追加する操作を許したものを法束の安定フレーム付けとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop14-framed-sphere -->
**定義の確認**：標準球面 $S^k\subset\mathbb R^{k+1}$ を $\mathbb R^{k+1}\times\mathbb R^{n-1}$ の中に置きます。

点 $(p,0)$（$|p|=1$）における接空間は次の通りです。

$$
\{(v,0):v\in\mathbb R^{k+1},\ v\cdot p=0\}.
$$

法空間には $(p,0)$ と追加座標の標準基底 $e_{k+2},\ldots,e_{k+n}$ が入ります。

内積は異なる座標間で0、各長さは1です。これらは $n$ 本あり、$k+n$ 次元から接空間の $k$ 次元を除いた法空間の全体を張ります。

$p$ への依存は滑らかで、法空間の向きはこの順序に取ります。従って法束は自明でフレームを持ちます。

周囲のEuclid空間を一点コンパクト化すれば大きな球面での例にもなります。球面の丸い計量を用いる場合、立体射影は角度を保つので移された基底を正の長さで割れば正規直交フレームになります。

座標を一つ追加すると最後にその単位ベクトルを置くことで再び同じ条件を満たします。
<!-- definition-example-end -->

安定フレームを使うときは、必要な本数の自明な直線束を加えるため、周囲の球面を赤道としてより高次元の球面に埋め込みます。例えば $S^{k+n}\subset S^{k+n+1}$ の赤道では最後の座標方向が単位法ベクトルとなり、元の法束に自明な直線束が加わります。以後 $n$ はこの安定化後の法束の階数とします。

[管状近傍定理](../../MORS/MORS4/index.md#thm-mors4-tubular-neighborhood)を閉滑らかな部分多様体 $M$ に適用します。コンパクト性により正の一様な半径を取れます。

[法束の標構と積表示](../../MORS/MORS4/index.md#prop-mors4-framing-product)を使い、十分小さい半径の閉法円板束を半径で割って $M\times D^n$ と表示します。ここで $D^n$ は閉単位円板です。

近傍の外側を基点へ潰し、近傍の内部の $(p,v)$ を $[v]\in D^n/\partial D^n=S^n$ に送ります。

境界では $[v]$ が基点になるので、外側との貼り合わせは連続です。こうして写像 $S^{k+n}\to S^n$ を得ます。これがPontryagin–Thomの崩壊構成です。

二つのフレームが同じ向きと階数を持つとします。元の基底で新しい基底の成分を並べれば行列 $A(p)$ が得られます。

元の基底を $(b_i(p))_{i=1}^n$、新しい基底を $(b'_j(p))_{j=1}^n$ とすれば $b'_j(p)=\sum_i b_i(p)A_{ij}(p)$ です。正規直交性によって

$$
\delta_{jl}=\langle b'_j(p),b'_l(p)\rangle
=\sum_i A_{ij}(p)A_{il}(p)
=(A(p)^TA(p))_{jl}.
$$

従って $A(p)^TA(p)=I_n$ です。向きが同じなので $\det A(p)>0$ であり、直交性から $(\det A(p))^2=1$、よって $\det A(p)=1$ です。従って変換は $M\to SO(n)$ となります。法座標を回すために現れるのが、先ほどの球面への直交作用です。

<a id="thm-htop14-framing-change"></a>

<!-- formal-statement-start -->
> **定理（フレーム変更とJ準同型の像）**
> $k\ge5$ とし、向き付き滑らかなホモトピー $k$ 次元球面 $M$ に安定法フレームを取る。Pontryagin–Thomの崩壊構成が与える安定類を $u\in\pi_k^S$ とする。安定法フレームの選択を変えて得られる類全体は

$$
u+\operatorname{im}J_k
$$

> である。滑らかなホモトピー球面には安定法フレームが存在する。
<!-- formal-statement-end -->

これはKervaire–Milnor理論からの外部入力です（*Groups of Homotopy Spheres: I*, §3–4）。Pontryagin–Thomの同値の証明やホモトピー球面の安定平行化可能性の証明は本講の目的ではなく、後続のコボルディズム理論と手術理論で扱います。ここでは定理の結論がなぜ剰余群を要求するかを導きます。

ホモトピー球面では $M\simeq S^k$ なので、フレームの変更行列を球面上の写像のホモトピー類として捉えられます。基点で行列が $I_n$ になるよう、一定の回転によって正規化できます。フレーム行列を基底の列として取ると、新しい法座標は元の座標に $A(p)^{-1}$ を掛けたものです。この逆行列の選択によって差の符号は変わり得ますが、準同型の像は逆元を含むので上の剰余類は変わりません。

剰余群 $\pi_k^S/\operatorname{im}J_k$ を $\operatorname{coker}J_k$ と書きます。元 $u,v$ は $u-v\in\operatorname{im}J_k$ のとき同じ剰余類です。[フレーム変更とJ準同型の像](#thm-htop14-framing-change)からフレーム選択に依存しない類

$$
u+\operatorname{im}J_k\in\operatorname{coker}J_k
$$

が得られます。標準球面には円板の標準フレームから境界に誘導されるフレームがあり、その崩壊類は零です（Pontryagin–Thomの境界と零類の対応）。従って標準球面の剰余類は零です。

ただし剰余類が零だからといって、球面との微分同相が直ちに得られるわけではありません。Kervaire–Milnorの分類では、平行化可能な多様体の境界となるホモトピー球面の部分群が核に現れます。この部分群を調べるのが手術理論への接続です。SURG15で必要になるのは、フレームによる曖昧さを安定J準同型の像で除くという点です。

## 6. 演習

### 演習 HTOP14-A1：回転と球面作用

- Level: A

$A=R_\pi$ が特殊直交群に属することと、$a_2(A)$ が基点付き写像になることを示せ。

<!-- solution-start -->
**詳細解答**

$\cos\pi=-1,\sin\pi=0$ より $A=-I_2$ です。$A^TA=(-I_2)^2=I_2$、$\det A=(-1)^2=1$ なので [直交群の定義](../../../代数系/LIE/LIE3/index.md#def-lie3-orthogonal-groups)を満たします。

[直交作用の球面写像族](#def-htop14-orthogonal-action)では有限点 $x$ は $-x$ に、無限遠は無限遠に写ります。$|{-x}|=|x|$ なので無限遠でも連続、有限点では線形なので連続です。基点は無限遠のままです。
<!-- solution-end -->

### 演習 HTOP14-A2：座標を追加する

- Level: A

$A=R_{\pi/2}$、$x=(2,3)^T,u=4$ とする。$s_2(A)(x,u)^T$ を求め、追加した座標の役割を説明せよ。

<!-- solution-start -->
**詳細解答**

$Ax=(-3,2)^T$ なので

$$
\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}
\begin{pmatrix}2\\3\\4\end{pmatrix}
=\begin{pmatrix}-3\\2\\4\end{pmatrix}.
$$

転置との積は $I_3$、行列式は $\det A\cdot1=1$ です。$u$ は変化しません。[直交作用の連続性と安定化](#thm-htop14-action-continuity)の式は、この有限点での計算を全ての点へ拡張し無限遠も固定することで成立しています。
<!-- solution-end -->

### 演習 HTOP14-A3：安定範囲

- Level: A

$k=4$ のとき $J_{4,5}$ と $J_{4,6}$ の終域を示し、それぞれの終域から $\pi_4^S$ への写像が同型か全射かを、既習の安定範囲で判定せよ。

<!-- solution-start -->
**詳細解答**

[有限段のJ準同型](#def-htop14-finite-j)の終域は $\pi_{n+k}(S^n)$ です。段5では $\pi_9(S^5)$、段6では $\pi_{10}(S^6)$ になります。

[安定球面群の計算範囲](../HTOP9/index.md#thm-htop9-stable-sphere-range)に $k=4$ を入れると全射の境界は $n=k+1=5$、同型の範囲は $n\ge k+2=6$ です。

従って段5では全射が保証されますがこの定理だけでは単射性を判定できず、段6では同型です。この条件は終域に関するものであり、直交群の始域について同型を主張することはできません。
<!-- solution-end -->

### 演習 HTOP14-A4：像の計算

- Level: A

$J_2,J_3,J_9$ の像の位数を求めよ。像の位数1とは何を意味するか。

<!-- solution-start -->
**詳細解答**

[安定J準同型の像の計算](#thm-htop14-image-j)を使います。$2\equiv2\pmod8$ なので $\operatorname{im}J_2=0$、位数1です。

$3=4\cdot1-1$ なので $B_2/4=(1/6)/4=1/24$、位数24です。

$9\equiv1\pmod8$ なので位数2です。位数1とは像が零元だけを含むことで、準同型が零写像であることを意味します。終域全体が零であるという結論は得られません。
<!-- solution-end -->

### 演習 HTOP14-B1：基点を変更する理由

- Level: B

$A:I^k\to SO(n)$ が境界で単位行列となるとき、$F(t,x)=a_n(A(t))(x)$ がそのまま $I^{k+n}/\partial I^{k+n}$ に降りない理由を示せ。また $H_n(s)$ が基点付き写像の道であることを接合面と境界で確認せよ。

<!-- solution-start -->
**詳細解答**

$t\in\partial I^k$ なら $F(t,x)=x$ です。$x$ を有限点に取るとこれは $\infty$ でないので、積の境界全体が一点に送られるという商写像の条件が壊れます。

$H_n(s)$ の二つの式は $v=1/2$ でともに $e_n(1-s,y)$ です。

$v=0,1$ ではともに第一座標が0、$y\in\partial I^{n-1}$ では立方体の境界に入るので、いずれも $\infty$ へ写ります。

式の連続性と接合面での一致から $H_n(s)$ は各段で連続です。$s$ を含めてコンパクトな立方体上で連続なので一様距離でも連続な道です。

$s=0$ で $h_n$、$s=1$ で $c_n$ となるので、[有限段のJ準同型](#def-htop14-finite-j)の基点変更に使用できます。
<!-- solution-end -->

### 演習 HTOP14-B2：Bernoulli数と像の位数

- Level: B

本文の漸化式から $B_3,B_4$ を求め、$J_7$ の像の位数を計算せよ。

<!-- solution-start -->
**詳細解答**

$j=3$ を代入すると

$$
1+4(-1/2)+6(1/6)+4B_3=0.
$$

定数部分は $1-2+1=0$、従って $B_3=0$ です。$j=4$ では

$$
1+5(-1/2)+10(1/6)+10(0)+5B_4=0.
$$

定数部分は $(6-15+10)/6=1/6$ なので $5B_4=-1/6$、$B_4=-1/30$ です。[安定J準同型の像の計算](#thm-htop14-image-j)で $7=4\cdot2-1$ を用いると

$$
\frac{B_4}{8}=-\frac1{240}.
$$

分母は240であり、像は位数240の巡回群です。
<!-- solution-end -->

### 演習 HTOP14-B3：フレームの変更行列

- Level: B

同じ向きの正規直交フレーム $b=(b_1,\ldots,b_n)$ と $b'=bA$ を考える。$A\in SO(n)$ であることと、同一の法ベクトルの座標が $v'=A^{-1}v$ に変わることを示せ。

<!-- solution-start -->
**詳細解答**

ここで $b$ は $\mathbb R^n$ から法空間へ基底の線形結合を取る写像です。$b^Tb$ は法空間の内積によるGram行列、すなわち $(\langle b_i,b_j\rangle)_{ij}$ とします。各基底の内積を並べた行列は単位行列なので

$$
I_n=(b')^Tb'=A^Tb^TbA=A^TA.
$$

行列式を取ると $(\det A)^2=1$ です。二つの基底は同じ向きなので変換の行列式は正、従って $+1$ となり[特殊直交群の定義](../../../代数系/LIE/LIE3/index.md#def-lie3-orthogonal-groups)を満たします。

同一ベクトルは $bv=b'v'=bAv'$ と書けます。$b$ は一次独立な列からなるため $v=Av'$、さらに $A^{-1}=A^T$ なので $v'=A^Tv$ です。新しい基底と新しい座標が逆方向に変わることが重要です。
<!-- solution-end -->

### 演習 HTOP14-C1：代表とフレームに依存しない情報

- Level: C

二つの直交群側の代表 $(n,\alpha),(m,\beta)$ が段 $l$ で一致する場合、安定J準同型による像が等しいことを示せ。

次に、説明用の可換群 $P=\mathbb Z/12\mathbb Z$、$Q=\mathbb Z/3\mathbb Z$ と準同型 $j:Q\to P,\ \overline a\mapsto\overline{4a}$ を考える。$P/\operatorname{im}j$ と $\overline1,\overline5,\overline7$ の剰余類を求め、フレームの変更を取り除く仕組みを説明せよ。

<!-- solution-start -->
**詳細解答**

[J準同型の加法性と懸垂整合性](#thm-htop14-j-compatibility)を段 $l$ まで適用すると

$$
E_{n,l}J_{k,n}(\alpha)=J_{k,l}((s_{n,l})_*\alpha),
$$

$$
E_{m,l}J_{k,m}(\beta)=J_{k,l}((s_{m,l})_*\beta).
$$

右辺は段 $l$ での代表の一致により等しいです。従って [直極限の一致条件](../HTOP9/index.md#def-htop9-sequential-colimit)により安定類も等しいです。

後半では $a$ を $a+3$ に変えても $4(a+3)-4a=12$ なので $j$ はよく定まり、加法を保ちます。その像は $H=\{\overline0,\overline4,\overline8\}$ です。$P$ を4で割った剰余へ送る準同型は全射で、核は $H$ なので $P/H\cong\mathbb Z/4\mathbb Z$ です。

各剰余類を集合として計算すると

$$
\overline1+H=\overline5+H=\{\overline1,\overline5,\overline9\},
$$

$$
\overline7+H=\{\overline3,\overline7,\overline{11}\}.
$$

初めの二つは差が4なので一致し、最後のものは差が6で $H$ に入らないので一致しません。

[フレーム変更とJ準同型の像](#thm-htop14-framing-change)では $P$ の役割を $\pi_k^S$ が、$H$ の役割を $\operatorname{im}J_k$ が担います。

従ってフレームの変更で像の元が加わっても剰余類は変わりません。この計算は説明用の群であり、特定の次数の安定球面群を主張するものではありません。
<!-- solution-end -->

## 7. 系列のまとめ

本系列では相対ホモトピー群と長完全列から始め、CW近似、Whitehead定理、Hurewicz定理、懸垂、スペクトル系列、安定束を経て、直交群の情報を安定球面群へ移しました。球面の滑らかな構造を調べるにはさらにフレーム付きコボルディズムと手術理論が必要です。今回構成した安定J準同型とその余核が、その接続の一つを与えます。

## 参考文献

- J. F. Adams, [On the groups J(X). IV](https://doi.org/10.1016/0040-9383(66)90004-8), Topology 5 (1966), 21–71.
- D. Quillen, [The Adams conjecture](https://doi.org/10.1016/0040-9383(71)90018-8), Topology 10 (1971), 67–80.
- Gereon Quick, [The J-homomorphism and the e-invariant](https://ncatlab.org/nlab/files/QuickEInvariantAndJHomomorphism.pdf), Lecture 30.
- Akhil Mathew, [Notes on the J-homomorphism](https://math.uchicago.edu/~amathew/j.pdf), Definition 1.
- Caleb Ji, [The J-homomorphism](https://www.math.columbia.edu/~calebji/J-homomorphism.pdf), Theorem 2.1.
- M. A. Kervaire and J. W. Milnor, [Groups of Homotopy Spheres: I](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/kervaire-milnor.pdf), Annals of Mathematics 77 (1963), 504–537, §3–4.
- J. Milnor, *Topology from the Differentiable Viewpoint*, Princeton University Press, §7（フレーム付きコボルディズムと崩壊構成）。
