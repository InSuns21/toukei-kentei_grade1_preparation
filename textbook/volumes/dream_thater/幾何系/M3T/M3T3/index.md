# M3T3 連結和・分離2球面・prime／irreducibleの違い

<!-- definition-example-audit: strict -->

前講では [Heegaard分解からの群表示](../M3T2/index.md#thm-m3t2-heegaard-presentation) により、一つの3多様体を二つのハンドル体に分けました。今度は二つの閉3多様体を球面でつなぎ、逆に球面で切って元の多様体を取り出します。球面を一枚見つけたからといって、必ず二つの多様体に分かれるわけではありません。この違いから、二つの閉多様体に分解できるかどうかと、任意の球面が球体の境界になるかどうかを区別します。

## 1. 球体を除いてつなぐ

本講では連結な [閉3多様体](../M3T1/index.md#def-m3t1-closed-three-manifold) に [多様体の向き](../../GEO/GEO8/index.md#def-geo8-oriented-atlas) を選びます。$\operatorname{int}$ は内部、$\partial$ は境界を表します。$\cong$ は文脈に応じて微分同相（向き付き多様体の比較では向きを保つもの）、位相同相、または群同型を表します。球体は滑らかに埋め込まれた閉球体 $D^3$、球面は滑らかに埋め込まれた $S^2$ とします。滑らかさを指定するのは、任意の位相的埋め込みでは球面の近くが積になるとは限らないからです。

境界の近くでは、境界上の点 $s$ と内側へ向かう座標 $t\ge0$ を使える積近傍（境界のカラー）を取ります。球面の両側では $t$ を正負に延ばします。滑らかな管状近傍の存在は [Hatcher, Notes on Basic 3-Manifold Topology, Chapter 1, p.1](https://pi.math.cornell.edu/~hatcher/3M/3Mfds.pdf#page=2) の微分位相の入力を用います。向き付き3多様体内の向き付き球面では、球面の向きと周囲の向きから法線の正方向を連続的に選べるので、法線の一次元の束は積になります。

二つの多様体 $M,N$ の内部から小さな球体 $B_M,B_N$ を取り除きます。ただし球体の表面は残します。残った空間は [境界付き多様体](../../GEO/GEO8/index.md#def-geo8-manifold-with-boundary) で、球面がその境界です。残った二つの境界球面を貼る際、両側で誘導される [境界向き](../../GEO/GEO8/index.md#def-geo8-boundary-orientation) が逆になるようにします。すなわち貼付写像は一方の境界の正の接基底を他方の負の接基底へ写します。$\cup_\varphi$ は、境界点 $s$ とその像 $\varphi(s)$ を同一視して得る貼付空間を表します。

<a id="def-m3t3-connected-sum"></a>

<!-- formal-statement-start -->
> **定義（連結和）**
> $M,N$ を連結閉向き付き滑らかな3多様体、$B_M\subset M,B_N\subset N$ を内部の滑らかな閉3球体とする。
> $P=M\setminus\operatorname{int}B_M$、$Q=N\setminus\operatorname{int}B_N$ と置き、境界向きを反転する微分同相 $\varphi:\partial P\to\partial Q$ により
$$
M\#N=P\cup_{\varphi}Q
$$
> と貼り合わせる。これを連結和という。向き付き微分同相型として扱う。
<!-- formal-statement-end -->

貼付点の近くでは $P$ の内側の座標を $-t$、$Q$ の内側の座標を $t$ とすれば、貼付後の近傍は $S^2\times(-\epsilon,\epsilon)$ です。

従って境界は消えます。[境界向き](../../GEO/GEO8/index.md#def-geo8-boundary-orientation) の外向き先頭規約で確認します。貼付後の符号付き座標 $t$ を用いると、$P$ 側の外向き法線は正の $t$ 方向、$Q$ 側の外向き法線は負の $t$ 方向です。

$\partial_t$ は球面上の点を固定して $t$ だけを増やす座標接ベクトル、$d\varphi$ は貼付写像の微分（接ベクトルを送る写像）です。境界の正の接基底を $(v_1,v_2)$ とすると、$P$ 側では

$$
(\partial_t,v_1,v_2)
$$

が正です。境界写像による像 $(d\varphi(v_1),d\varphi(v_2))$ は $Q$ 側の負の接基底です。外向き法線の符号も反対なので、$Q$ 側でも

$$
(\partial_t,d\varphi(v_1),d\varphi(v_2))
$$

が正となり、3次元の向きは一致します。

商はコンパクトな二つの空間を閉部分集合上の同相で貼った Hausdorff 空間であり、積座標で滑らかな多様体になります。

球体を除いても連結性は失われません。例えば除去後の空間の各連結成分は局所弧状連結性により開いており、連結な境界球面は一つの成分に含まれます。別の成分があれば、それは境界球面と交わらず除去後の空間の内部に含まれるため、元の多様体でも開集合です。また除去後の空間は閉であり、その成分も閉なので元の多様体で閉です。これは元の連結性に反します。

<!-- definition-example-start: def-m3t3-connected-sum -->
**定義の確認**

$M=N=S^3$ として、それぞれの下半球を除きます。

残った二つの閉上半球は $D^3$ と微分同相です。

一方の上半球を標準球面の上半球、もう一方を向きを保つ微分同相で下半球に配置します。標準球面の赤道では上下の外向き法線が逆なので、赤道の同じ点を対応させる貼付は、[境界向き](../../GEO/GEO8/index.md#def-geo8-boundary-orientation) を反転します。赤道の両側は緯度の正負で表されます。二つの半球の和は $S^3$ そのものです。閉性・連結性・向きの整合を確認でき、$S^3\#S^3\cong S^3$ となります。
<!-- definition-example-end -->

より一般に $S^3$ から半球を除いた残りも球体なので、$M\#S^3$ は取り除いた球体を戻す操作です。境界写像が違っても、球面の同相写像 $f:S^2\to S^2$ は

$$
F(0)=0,\qquad F(ru)=r f(u)\quad(0<r\le1,\ u\in S^2)
$$

で球体に延長できます。逆は $f^{-1}$ を使う同じ式です。原点での連続性は $\|F(ru)\|=r$ から従います。ただしこの式は原点で滑らかとは限りません。滑らかな場合には、球面の微分同相が球体の微分同相に延長できる事実と、連結多様体内の球体の選択を移す同位変形の事実を引用します（Hatcher, 同書 §1.1, pp.5–6）。これにより球体と貼付写像の選択によらず、向き付き微分同相型が定まります。特に $M\#S^3\cong M$ です。

## 2. 球面で切るときの二通り

貼付で生じた中央の球面を $S$ とします。その球面を取り除くと左右の二つの内部が残ります。一方、積 $S^2\times S^1$ の円周方向を一か所切っても、円周が一本の区間になるだけです。

<a id="def-m3t3-separating-sphere"></a>

<!-- formal-statement-start -->
> **定義（分離2球面・非分離2球面）**
> 連結閉向き付き滑らかな3多様体 $M$ 内の滑らかな埋め込み球面 $S\cong S^2$ に対し、$M\setminus S$ が非連結なら $S$ を分離2球面、連結なら非分離2球面という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-m3t3-separating-sphere -->
**定義の確認**

$S^3=\{(x,t)\in\mathbb R^3\times\mathbb R:\|x\|^2+t^2=1\}$ の赤道 $t=0$ は $S^2$ です。補集合は $t>0$ と $t<0$ に分かれ、各々は $x$ 座標で開球体に写るので連結です。具体的に $x$ の範囲は $\|x\|<1$ で、逆写像は各側で $x\mapsto (x,\pm\sqrt{1-\|x\|^2})$ です。従って赤道は [分離2球面](#def-m3t3-separating-sphere) です。

$S^2\times S^1$ では $S=S^2\times\{1\}$ とします。補集合は

$$
(S^2\times S^1)\setminus S
=S^2\times(S^1\setminus\{1\})
\cong S^2\times(0,1).
$$

ここで円周の一点を除いた部分と区間の同相は [円周の実直線による被覆](../../ATOP/ATOP5/index.md#prop-atop5-circle-cover) を $0<t<1$ に制限した $t\mapsto e^{2\pi it}$ です。球面内の道と区間内の道を組み合わせれば任意の二点を結べるので連結です。従ってこちらは非分離2球面です。
<!-- definition-example-end -->

切断とは、積近傍の中央 $S\times\{0\}$ を負側と正側に一枚ずつ複製して、それぞれを境界とする操作です。切断後の各成分は、積近傍の少なくとも片側と接しています。もしどちらの側にも接しない成分があれば、元の $M$ においても開かつ閉となるからです。左右の近傍はそれぞれ連結なので、成分は高々二つです。

| 球面 | 切断後の形 | 境界球面に球体を付ける操作 |
|---|---|---|
| 分離2球面 | 二成分、各成分に境界球面一枚 | 各成分を閉多様体に戻す |
| 非分離2球面 | 一成分に境界球面二枚 | 一つの閉多様体を作る |

分離の場合、切断後の成分を $P,Q$、球体を付けたものを $\widehat P,\widehat Q$ とします。

付けた球体をもう一度取り除くと $P,Q$ に戻り、もとの境界同一視で貼れば $M$ になります。

この貼付は [連結和](#def-m3t3-connected-sum) そのものです。従って $M\cong\widehat P\#\widehat Q$ です。非分離の場合はこの二成分への分解が起きません。例えば上の積の切断結果は $S^2\times[0,1]$ で、両端に球体を付ければ $S^3$ の二つの極の近傍とその間の球殻を復元できます。

## 3. 基本群はどう変わるか

[基本群](../../ATOP/ATOP4/index.md#def-atop4-fundamental-group) を $\pi_1$、[自由積](../../ATOP/ATOP7/index.md#def-atop7-free-product) を $*$、一元群を $1$ と書きます。球面上のループはすべて縮められます。実際、北極を除いた開集合と南極を除いた開集合は平面と同相で可縮、交わりは赤道に厚みを付けた弧状連結な円筒です。[van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) では二つの群がともに一元群なので、交わりの群がどう写っても商は一元群です。従って $\pi_1(S^2)=1$ です。

球体を取り除く前後の群を比較し、次に貼付に定理を適用します。

<a id="thm-m3t3-puncture-group"></a>

<!-- formal-statement-start -->
> **定理（球体除去による基本群の不変性）**
> 連結閉滑らかな3多様体 $M$、滑らかな閉3球体 $B\subset M$ と $P=M\setminus\operatorname{int}B$ に対し、任意の基点 $b\in P$ で包含 $P\hookrightarrow M$ は同型
$$
\pi_1(P,b)\cong\pi_1(M,b)
$$
> を誘導する。
<!-- formal-statement-end -->

### 証明の見取り図

球体の表面に厚みを持たせると、球体を戻す操作を二つの開集合の和として書けます。交わりの球殻の群も球体の群も自明なので、新たな生成元や関係式は加わりません。

<!-- proof-start -->
### 証明

$B$ の境界に積近傍 $S^2\times(-\epsilon,\epsilon)$ を取り、負側を $B$ の内部、正側を $P$ の内部とする。$U=\operatorname{int}_M P\cup(S^2\times(-\epsilon,\epsilon))$、$V=\operatorname{int}_M B\cup(S^2\times(-\epsilon,\epsilon))$ と置く。$U,V$ は開集合で $M=U\cup V$、$U\cap V=S^2\times(-\epsilon,\epsilon)$ である。

$U$ の負座標を $t\mapsto(1-u)t$（$0\le u\le1$）で0へ押し、その他を固定すれば $P$ への強変形レトラクトとなる。$V$ も正座標を0へ押して $B$ に変形できる。

交わりは両側を0へ押して $S^2$ に変形できる。

$P$ は第1節の連結性の議論と局所弧状連結性から弧状連結であり、$B,S^2$ も弧状連結なので各開集合と交わりは弧状連結である。

まず $b\in S^2$ を選ぶ。[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) で各基本群を同定し、[van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) を適用すると

$$
\pi_1(M,b)\cong
\bigl(\pi_1(P,b)*\pi_1(B,b)\bigr)/
\langle\!\langle i(\ell)j(\ell)^{-1}:\ell\in\pi_1(S^2,b)\rangle\!\rangle .
$$

ここで $i,j$ は両側への包含が誘導する準同型であり、$\langle\!\langle\cdots\rangle\!\rangle$ は [群の正規閉包](../M3T2/index.md#def-m3t2-group-normal-closure) を表す。

球体は可縮なので [可縮空間は単連結](../../ATOP/ATOP4/index.md#prop-atop4-contractible-simply-connected) により $\pi_1(B,b)=1$、また上で示したように $\pi_1(S^2,b)=1$ である。

従って関係式は自明元のみで、右辺は $\pi_1(P,b)*1\cong\pi_1(P,b)$ となる。第一因子 $\pi_1(P,b)$ からこの商への自然な写像はもとの包含が誘導する写像なので、この同型は包含によるものである。一般の $b\in P$ には $P$ 内の道で [基本群の基点変更](../../ATOP/ATOP4/index.md#thm-atop4-basepoint-change) を適用する。包含はその道も保つので結論が成立する。
<!-- proof-end -->

<a id="thm-m3t3-sum-group"></a>

<!-- formal-statement-start -->
> **定理（連結和の基本群）**
> 連結閉向き付き滑らかな3多様体 $M,N$ に対し、連結和の基本群は両因子の基本群の自由積と同型である。
$$
\pi_1(M\#N)\cong\pi_1(M)*\pi_1(N).
$$
> 基点は貼付球面上に取り、各因子の基点は対応する境界点とする。
<!-- formal-statement-end -->

### 証明の見取り図

貼付球面の積近傍で両側を開集合へ拡げます。交わりの基本群が自明なので、両側を結ぶ関係式が一つも生じないことが核心です。

<!-- proof-start -->
### 証明

第1節の $P,Q$ を使う。貼付球面の座標 $t$ の負側を $P$、正側を $Q$ とする。

$P$ の内部と積近傍の和を $U$、$Q$ の内部と積近傍の和を $V$ とすれば、二つの開集合は連結和を覆い、交わりは積近傍である。

正座標だけを0へ押す変形で $U$ は $P$ に、負座標だけを0へ押す変形で $V$ は $Q$ に、両側を押す変形で交わりは $S^2$ に強変形レトラクトする。

三集合の弧状連結性と共通基点を確認し、[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) で各群を同定したので [van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) を適用できる。$G=\pi_1(P)$、$K=\pi_1(Q)$ と書くと、$\pi_1(S^2)=1$ により

$$
\pi_1(M\#N)\cong (G*K)/\langle\!\langle 1\rangle\!\rangle=G*K .
$$

[球体除去による基本群の不変性](#thm-m3t3-puncture-group) を $M,B_M$ と $N,B_N$ に適用して $G\cong\pi_1(M)$、$K\cong\pi_1(N)$ を代入する。

[自由積の普遍性](../../ATOP/ATOP7/index.md#prop-atop7-free-product-property) により因子の同型は自由積の同型を誘導し、目的の式を得る。
<!-- proof-end -->

具体的に $X=S^2\times S^1$ と置きます。[Heegaard分解からの群表示](../M3T2/index.md#thm-m3t2-heegaard-presentation) の前講の計算で $\pi_1(X)\cong\mathbb Z$ でした。従って [連結和の基本群](#thm-m3t3-sum-group) により

$$
\pi_1(X\#X)\cong\mathbb Z*\mathbb Z
=\langle a,b\mid\ \rangle=F_2 .
$$

ここでは $ab=ba$ という関係式はありません。[自由群の既約語の一意性](../../ATOP/ATOP8/index.md#prop-atop8-reduced-word) により $ab$ と $ba$ は異なる元です。連結和は積空間のように二つのループを可換にする操作ではありません。

## 4. これ以上分解できないとは何か

球体の境界は必ず [分離2球面](#def-m3t3-separating-sphere) になります。実際、境界を除くと球体内部と球体の外側が互いに素な非空開集合になり、両方の間を移る道は境界を通る必要があります。しかし分離する球面がすべて球体の境界であるとは限りません。

この違いを記述するため、連結和としての分解可能性と、球面そのものが球体を囲むかどうかを別々に定めます。

<a id="def-m3t3-prime"></a>

<!-- formal-statement-start -->
> **定義（素多様体）**
> 連結閉向き付き滑らかな3多様体 $M$ が素多様体（prime）であるとは、連結閉向き付き滑らかな3多様体 $P,Q$ による $M\cong P\#Q$ が成立するたび、$P\cong S^3$ または $Q\cong S^3$ が成り立つことをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-m3t3-prime -->
**定義の確認**

素でない例から確認します。

$X=S^2\times S^1$ とする。

$X\#X$ は連結閉向き付き滑らかな3多様体であり、各因子 $X$ は $\pi_1(X)\cong\mathbb Z$ を持つ。一方 $S^3$ の群は前講の [Heegaard分解からの群表示](../M3T2/index.md#thm-m3t2-heegaard-presentation) の計算で一元群だった。

[基本群の誘導準同型](../../ATOP/ATOP4/index.md#thm-atop4-induced-homomorphism) により微分同相とその逆は互いに逆の準同型を誘導するので $X$ は $S^3$ ではない。従って両因子とも $S^3$ でない分解が実際に存在し、$X\#X$ は素でない。素である例は第5節で全分解について検証する。
<!-- definition-example-end -->

本講は Hatcher の規約に従い $S^3$ 自身も素と呼びます。素因子の一覧では連結和の単位元なので通常は省きます。

<a id="def-m3t3-irreducible"></a>

<!-- formal-statement-start -->
> **定義（既約多様体）**
> 連結閉向き付き滑らかな3多様体 $M$ が既約多様体（irreducible）であるとは、任意の滑らかな埋め込み2球面 $S\subset M$ に対し、滑らかに埋め込まれた閉3球体 $B\subset M$ で $\partial B=S$ となるものが存在することをいう。


<!-- formal-statement-end -->

<!-- definition-example-start: def-m3t3-irreducible -->
**定義の確認**

既約でない例から確認します。

$X=S^2\times S^1$ は連結閉向き付き滑らかな3多様体です。

第2節で確認したように球面 $S^2\times\{1\}$ は [非分離2球面](#def-m3t3-separating-sphere) です。球体の境界なら補集合は非連結になるため、この球面はどの球体の境界でもありません。一つの球面で全称条件が破れるので $X$ は既約でありません。既約である例 $S^3$ は第5節で任意の滑らかな球面について確認します。
<!-- definition-example-end -->

<a id="prop-m3t3-irreducible-prime"></a>

<!-- formal-statement-start -->
> **命題（既約なら素）**
> 連結閉向き付き滑らかな3多様体 $M$ が既約なら、$M$ は素である。
<!-- formal-statement-end -->

### 証明の見取り図

連結和の分解を一つ任意に取り、貼付球面が球体を囲むことを使います。球体となった側にもう一つ球体を戻せば $S^3$ になります。

<!-- proof-start -->
### 証明

$M\cong P\#Q$ を任意の分解とし、その貼付球面を $S$ とする。

[既約多様体](#def-m3t3-irreducible) の条件から $\partial B=S$ となる球体 $B$ が存在する。$S$ の補集合にはちょうど二つの成分がある。

$B$ の内部はそのうち一つに含まれ、補集合内で開かつ閉なのでその成分全体である。従ってその成分の閉包 $B$ は切断後の $P\setminus\operatorname{int}B_P$ または $Q\setminus\operatorname{int}B_Q$ と微分同相である。

前者なら $P$ は二つの閉3球体を境界で貼った空間となる。第1節の球面微分同相の延長により貼付写像を半球の標準貼付に取り替えられるので $P\cong S^3$ となる。後者なら同じ理由で $Q\cong S^3$ となる。分解は任意だったため [素多様体](#def-m3t3-prime) の条件が成立する。
<!-- proof-end -->

逆向きの主張が成り立たない理由は、素の条件が分離球面による分解だけを検査する点にあります。次節で $X$ が本当に素であることを確認します。

## 5. $S^3$ と $S^2\times S^1$ を判定する

ここでは滑らかな球面が Euclid 空間で球体を囲むという3次元特有の定理を入力にします。単に球面が補集合を分離するだけでは、内側が球体であるとは結論できない点に注意しましょう。

<a id="thm-m3t3-alexander-sphere"></a>

<!-- formal-statement-start -->
> **定理（Alexander の定理：引用）**
> $\mathbb R^3$ 内の任意の滑らかに埋め込まれた2球面は、滑らかに埋め込まれた閉3球体の境界である。
<!-- formal-statement-end -->

出典：[Hatcher, Notes on Basic 3-Manifold Topology, Chapter 1, §1.1, Theorem 1.1](https://pi.math.cornell.edu/~hatcher/3M/3Mfds.pdf#page=2)。同書 pp.2–5 の証明を引用し、本講では証明しません。この定理は滑らかな埋め込みに対する主張です。

$S^3$ 内の任意の滑らかな球面 $S$ について、球面外の点 $p$ を選びます。[Jordan–Brouwer分離定理の証明に現れる立体射影](../../ATOP/ATOP39/index.md#thm-atop39-jordan-brouwer) の式を $n=3$ に適用すると、

$$
S^3\setminus\{p\}\cong\mathbb R^3
$$

となります。射影と逆射影の式は分母が零でない領域で滑らかです。

射影先で [Alexander の定理](#thm-m3t3-alexander-sphere) を適用して球体を得て、逆射影で $S^3$ 内へ戻せば $S$ を境界とする球体が得られます。

よって $S^3$ は既約で、[既約なら素](#prop-m3t3-irreducible-prime) により素です。

<a id="prop-m3t3-product-prime"></a>

<!-- formal-statement-start -->
> **命題（球面と円周の積の素性と非既約性）**
> 積の向きを持つ連結閉滑らかな3多様体 $X=S^2\times S^1$ は素多様体であり、既約多様体ではない。
<!-- formal-statement-end -->

### 証明の見取り図

分離球面で切った両側の群の自由積が $\mathbb Z$ になることから、一方の群は一元群だと分かります。ただし単連結だから球体だと結論することはできません。単連結な側を $\mathbb R^3\setminus\{0\}$ に持ち上げ、そこで [Alexander の定理](#thm-m3t3-alexander-sphere) を使って実際に球体であることを示します。

<!-- proof-start -->
### 証明

既約でないことは第4節で確認した。任意の連結和表示 $X\cong M\#N$ を取り、貼付球面で切断した成分を $P,Q$ とする。$b$ を共通球面上の基点とする。[連結和の基本群](#thm-m3t3-sum-group) と [球体除去による基本群の不変性](#thm-m3t3-puncture-group) から

$$
\mathbb Z\cong\pi_1(X,b)\cong A*C,\qquad
A=\pi_1(P,b),\quad C=\pi_1(Q,b).
$$

各因子の自然な写像は単射である。実際、[自由積の普遍性](../../ATOP/ATOP7/index.md#prop-atop7-free-product-property) で $A$ 上の恒等写像と $C$ 上の自明写像を延長すれば $A*C\to A$ を得て、その $A$ への制限は恒等である。

$C$ にも同じ構成がある。従って両因子は $\mathbb Z$ の部分群と同型である。

非自明な部分群は最小の正の整数 $d$ を取り、任意の元を $d$ で割った余りが部分群に属することから $d\mathbb Z$ であり、$\mathbb Z$ と同型である。

もし両因子が非自明なら $A*C\cong\mathbb Z*\mathbb Z=F_2$ である。

[自由群の既約語の一意性](../../ATOP/ATOP8/index.md#prop-atop8-reduced-word) により $aba^{-1}b^{-1}$ は空語でないため $F_2$ は非可換であり、$\mathbb Z$ と同型になれない。よって少なくとも一方は一元群である。以下 $A=1$ とする（$C=1$ なら役割を交換する）。

被覆写像

$$
p:S^2\times\mathbb R\to S^2\times S^1,\qquad
p(u,t)=(u,e^{2\pi it})
$$

を使う。円周の長さ1未満の角度区間を使う [円周の実直線による被覆](../../ATOP/ATOP5/index.md#prop-atop5-circle-cover) に球面の恒等写像を掛ければ局所逆写像が得られる。$S^2$ は単連結で $\mathbb R$ は可縮なので、積内の任意のループを両座標で同時に縮められる。従ってこれは [普遍被覆](../../ATOP/ATOP9/index.md#def-atop9-universal-cover) である。さらに

$$
(u,t)\longmapsto e^t u,\qquad
y\longmapsto (y/\|y\|,\log\|y\|)
$$

は互いに逆の微分同相であり、被覆空間を $\mathbb R^3\setminus\{0\}$ と同定できる。

$P$ の基点 $b$ の上の一点 $\widetilde b$ を選ぶ。

各 $x\in P$ へ $P$ 内の道を取り、$\widetilde b$ からの持上げの終点を $s(x)$ と定める。[閉じた持上げの判定](../../ATOP/ATOP9/index.md#thm-atop9-closed-lift) により、二つの道の一方を他方の逆走と連結したループは $\pi_1(P)=1$ なのでその持上げは閉じる。

[道の持上げの一意性](../../ATOP/ATOP5/index.md#thm-atop5-path-lifting) から両道の持上げの終点は一致し、$s$ は良定義である。

各 $x$ の近くで $P$ の小さな球または半球座標近傍を取り、それを被覆の一つの局所逆写像が定義される開集合に含める。

$x$ から近傍内の点 $y$ まで道を延ばすと、その持上げは $s(x)$ を含むシートの局所逆写像による道である。

従って近傍で $s$ はその局所逆写像の制限に一致し、滑らかである。

$p\circ s$ は $P$ の包含である。

従って $s$ は単射であり、コンパクトな $P$ から Hausdorff 空間への埋め込みで、局所的には境界も含め微分同相の制限である。

こうして $\widetilde P=s(P)\subset\mathbb R^3\setminus\{0\}$ は境界が滑らかな球面であるコンパクトな3次元の領域となった。

$\partial\widetilde P$ に [Alexander の定理](#thm-m3t3-alexander-sphere) を適用し、境界が一致する球体 $D$ を $\mathbb R^3$ 内に得る。[Jordan–Brouwer分離定理](../../ATOP/ATOP39/index.md#thm-atop39-jordan-brouwer) により補集合には二つの成分があり、一方は $\operatorname{int}D$、他方は非有界である。

$\operatorname{int}\widetilde P$ は弧状連結で、球面を除いた空間で開かつ閉である。コンパクト性により非有界な成分ではありえず、$\operatorname{int}\widetilde P=\operatorname{int}D$ となる。

境界も等しいため $\widetilde P=D$ である。

従って $P$ は球体であり、球体を付け戻した $M$ は第1節の半球の貼付と境界写像の延長によって $S^3$ と微分同相である。任意の分解で少なくとも一方が $S^3$ なので $X$ は素である。
<!-- proof-end -->

この証明で用いたのは Alexander の定理であって、単連結な閉3多様体を分類する定理ではありません。向き付け可能な場合、素だが既約でないものは実はこの積だけです（[Hatcher, 同書 Proposition 1.4, p.6](https://pi.math.cornell.edu/~hatcher/3M/3Mfds.pdf#page=7)）。その一般的な逆向きの議論に必要な非分離球面の切断と復元は後の講義で扱います。ここで引用する Alexander の定理は、次講の球面定理（sphere theorem）とは別の定理です。

| 多様体 | 素 | 既約 | 判定の根拠 |
|---|---|---|---|
| $S^3$ | はい | はい | 任意の球面が球体を囲む |
| $X=S^2\times S^1$ | はい | いいえ | 分離球面による分解は自明、非分離球面が存在 |
| $X\#X$ | いいえ | いいえ | 両因子が非自明な分解と「既約なら素」の対偶 |

## 6. 演習

### 演習 M3T3-A1：球体を戻す

- Level: A

$M\#S^3\cong M$ を、除去した球体と境界貼付に着目して説明せよ。放射方向の延長写像が滑らかな場合にもそのまま使えるか述べよ。

<!-- solution-start -->
**詳細解答**

[連結和](#def-m3t3-connected-sum) では $M$ の球体を除き、$S^3$ からも半球を除く。後者の残りは閉3球体である。従って元の穴に球体を貼るだけである。元の貼付と新しい貼付の差は球面の微分同相であり、第1節の球体への微分同相としての延長を使って差を吸収すれば元の $M$ に戻る。

放射方向の延長 $ru\mapsto rf(u)$ は逆写像も持つ同相だが、原点での微分可能性には方向 $u$ に依存しない線形近似が必要であり、一般の $f$ では保証されない。滑らかな結論には引用した微分同相の延長を使う。
<!-- solution-end -->

### 演習 M3T3-A2：非分離球面

- Level: A

$X=S^2\times S^1$ の $S=S^2\times\{-1\}$ が球体の境界にならないことを示せ。

<!-- solution-start -->
**詳細解答**

$S^1\setminus\{-1\}$ は $\theta\mapsto e^{i\theta}$（$-\pi<\theta<\pi$）により開区間と同相である。従って $X\setminus S\cong S^2\times(-\pi,\pi)$ は弧状連結で、[分離2球面・非分離2球面](#def-m3t3-separating-sphere) の定義から非分離である。

もし $S=\partial B$ なら補集合は $\operatorname{int}B$ と $X\setminus B$ に分かれる。球体内部は非空で、外側も球面の両側の局所座標から非空であり、双方が開集合である。これは補集合の連結性に反する。
<!-- solution-end -->

### 演習 M3T3-A3：球体除去と群

- Level: A

$S^2\times S^1$ から球体の内部を一つ除いた空間の基本群を求めよ。

<!-- solution-start -->
**詳細解答**

$X$ は連結閉滑らかな3多様体である。

除去する球体は滑らかな閉球体なので [球体除去による基本群の不変性](#thm-m3t3-puncture-group) の仮定を満たす。残った空間を $P$ とすれば $\pi_1(P)\cong\pi_1(X)$ である。前講の [Heegaard分解からの群表示](../M3T2/index.md#thm-m3t2-heegaard-presentation) では $X$ は生成元一個、非自明な関係語なしであった。従って $\pi_1(P)\cong\langle x\mid\ \rangle\cong\mathbb Z$ である。
<!-- solution-end -->

### 演習 M3T3-A4：定義を区別する

- Level: A

素でない多様体は既約でありうるか。また、既約でないことから素でないといえるか。

<!-- solution-start -->
**詳細解答**

[既約なら素](#prop-m3t3-irreducible-prime) の対偶は「素でなければ既約でない」である。従って前者はありえない。後者は元の命題の裏（逆の対偶）であり、元の命題からは従わない。一般に偽である。[球面と円周の積の素性と非既約性](#prop-m3t3-product-prime) により $S^2\times S^1$ が反例となる。非分離球面は球体を囲まないが、二つの因子を分ける球面でもないことが、逆が失敗する幾何学的な理由である。
<!-- solution-end -->

### 演習 M3T3-B1：三つの因子

- Level: B

$X=S^2\times S^1$ として $(X\#X)\#X$ の基本群を表示し、$aba^{-1}b^{-1}$ が自明でないことを示せ。

<!-- solution-start -->
**詳細解答**

[連結和の基本群](#thm-m3t3-sum-group) を内側の連結和へ適用すると $\pi_1(X\#X)\cong\mathbb Z*\mathbb Z$ である。さらに閉向き付き連結3多様体 $X\#X$ と $X$ に適用すると

$$
\pi_1((X\#X)\#X)\cong
(\mathbb Z*\mathbb Z)*\mathbb Z
=\langle a,b,c\mid\ \rangle .
$$

$a,b,c$ は三つの整数加法群の生成元である。最後の表示は [自由積の普遍性](../../ATOP/ATOP7/index.md#prop-atop7-free-product-property) による。$a,b,c$ に任意の群の元を割り当てると各 $\mathbb Z$ からの準同型が定まり、それらが一意に延長されるからである。語 $aba^{-1}b^{-1}$ では隣り合う文字に逆元の組がない。[自由群の既約語の一意性](../../ATOP/ATOP8/index.md#prop-atop8-reduced-word) により長さ4のこの語は長さ0の単位元と異なる。
<!-- solution-end -->

### 演習 M3T3-B2：単連結な連結和

- Level: B

$M\#N$ が単連結なら $M,N$ も単連結であることを示せ。これだけで両者が球面といえるか。

<!-- solution-start -->
**詳細解答**

[連結和の基本群](#thm-m3t3-sum-group) により $G*K=1$ と書ける。

ここで $G=\pi_1(M)$、$K=\pi_1(N)$ である。[自由積の普遍性](../../ATOP/ATOP7/index.md#prop-atop7-free-product-property) により $G*K\to G$ で $G$ の自然な写像との合成が恒等になるものを作れる。

ところが $G*K=1$ なのでこの合成は自明写像でもある。任意の元 $g\in G$ は単位元に一致する。よって $G=1$ である。

$K$ についても因子を交換して同じ議論を行うと $K=1$ である。

$M,N$ は弧状連結なので両者は単連結である。ここで得たのは群が自明という条件だけであり、閉3多様体が $S^3$ と同相だという結論には別の定理が要る。連結和の基本群の公式だけでその分類を証明したことにはならない。
<!-- solution-end -->

### 演習 M3T3-B3：分離球面の切断と球体

- Level: B

$S\subset M$ を分離2球面とする。切断後の二成分 $P,Q$ にそれぞれ球体を付けた閉多様体を $\widehat P,\widehat Q$ とする。$P$ が球体なら $\widehat P\cong S^3$ となることを示し、$M\cong\widehat Q$ を導け。

<!-- solution-start -->
**詳細解答**

切断面は各成分の境界一枚となる。$P\cong D^3$ なら $\widehat P$ は二つの球体を境界で貼った空間である。境界の貼付写像と標準半球の貼付写像の差を球体へ微分同相として延長すれば、標準の二半球の貼付と微分同相になり $\widehat P\cong S^3$ である。

第2節で確認した [連結和](#def-m3t3-connected-sum) と切断の逆操作を使うと $M\cong\widehat P\#\widehat Q\cong S^3\#\widehat Q$ となる。A1で確認したように単位元 $S^3$ を除けるので $M\cong\widehat Q$ である。切断した球面が分離するという仮定は、$P,Q$ が別々の成分であるために必要である。
<!-- solution-end -->

### 演習 M3T3-C1：円周方向への持上げ

- Level: C

$P$ を $X=S^2\times S^1$ 内のコンパクト連結滑らかな3次元部分多様体とし、境界が一枚の滑らかな球面、$\pi_1(P)=1$ とする。

(1) $p(u,t)=(u,e^{2\pi it})$ の下で $P$ が $S^2\times\mathbb R$ に埋め込める理由を示せ。

(2) $\mathbb R^3$ の球面についての外部定理を適用して $P\cong D^3$ を示せ。

(3) $\pi_1(P)=1$ の仮定なしで (1) を同じ方法により導けないことを、円周方向のループの持上げで説明せよ。

<!-- solution-start -->
**詳細解答**

(1) $x_0\in P$ とその上の点 $\widetilde x_0$ を固定する。

$x_0$ から $x$ までの二つの道 $\alpha,\beta$ を $P$ 内に取ると、$\alpha*\beta^{-1}$ は $P$ 内で自明なループである。[閉じた持上げの判定](../../ATOP/ATOP9/index.md#thm-atop9-closed-lift) からその持上げは閉じる。

[道の持上げの一意性](../../ATOP/ATOP5/index.md#thm-atop5-path-lifting) により $\alpha,\beta$ の持上げは同じ終点を持つ。その終点を $s(x)$ とする。第5節の [球面と円周の積の素性と非既約性](#prop-m3t3-product-prime) の証明と同じく、$x$ の小さな球または半球座標近傍で $x$ からの道を延ばせば、$s$ は $s(x)$ を含むシートの局所逆写像の制限になる。従って連続かつ滑らかである。

$p(s(x))=x$ なので単射であり、コンパクト性から像への同相、局所逆写像の制限なので滑らかな埋め込みである。

(2) $(u,t)\mapsto e^t u$ で $\mathbb R^3\setminus\{0\}$ に移す。

像 $K$ はコンパクトで境界が滑らかな球面である。[Alexander の定理](#thm-m3t3-alexander-sphere) で同じ境界を持つ球体 $D$ が存在する。

[Jordan–Brouwer分離定理](../../ATOP/ATOP39/index.md#thm-atop39-jordan-brouwer) で境界の補集合は二成分となる。

$K$ の内部は補集合内で開かつ閉、連結かつ有界なので、有界成分 $\operatorname{int}D$ と一致する。両者の境界が一致するから $K=D$ であり、$P$ も球体である。

(3) $u_0\in S^2$ とし、円周方向のループ $\gamma(v)=(u_0,e^{2\pi iv})$（$0\le v\le1$）を考える。

基点 $\gamma(0)=(u_0,1)$ の逆像は $(u_0,k)$（$k\in\mathbb Z$）である。任意のその初期点からの持上げは、$e^{2\pi i(k+v)}=e^{2\pi iv}$ と [道の持上げの一意性](../../ATOP/ATOP5/index.md#thm-atop5-path-lifting) により

$$
\widetilde\gamma_k(v)=(u_0,k+v).
$$

従って両端は

$$
\widetilde\gamma_k(0)=(u_0,k),\qquad
\widetilde\gamma_k(1)=(u_0,k+1).
$$

どの初期点からでも終点は出発点と異なる。

例えばこのループと交わらない小球体を $X$ から除いた空間 $P$ は境界が球面であり、このループを含む。もしその包含を持ち上げる写像 $s$ が存在するなら、$s\circ\gamma$ は $s(\gamma(0))=(u_0,k)$ から始まる持上げであり、$\gamma(0)=\gamma(1)$ なので閉じるはずである。ところが上の計算により閉じない。これは矛盾である。

従って (1) の道に依らない終点の構成は一般の $P$ には使えない。単連結性は持上げの良定義性に効いている。
<!-- solution-end -->

## 7. まとめ

連結和の貼付球面は分離し、球面の基本群が自明であるため基本群は自由積になります。既約性はすべての埋め込み球面を検査するのに対し、素性は連結和としての分解を検査します。$S^2\times S^1$ は両者の差を具体的に示します。次講では球面や円板が存在すること自体を、ホモトピー群や境界の基本群から導く定理を学びます。
