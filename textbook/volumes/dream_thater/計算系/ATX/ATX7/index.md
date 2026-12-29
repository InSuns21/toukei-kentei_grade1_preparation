# ATX7 プローブの付着と供給

前講の[tap](../ATX5/index.md#def-atx5-tap)は値をそのまま一地点に記録しました。二地点に値を分割して記録すると、一地点だけでは元の値を復元できないことがあります。例えば有限加法群 $X=\mathbb Z/3\mathbb Z$ で $x=2$ を記録するため、$X$ 上の一様な補助変数 $y$ を取り、左に $y$、右に $2-y$ を置きます。各地点の記録は単独では一様ですが、和は必ず2です。今回はこうした記録を比較するための費用と、別の記録が既にあるときに無料で付けられる条件を導きます。

一次資料：[同時アデール比較 C1–C3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L2519-L2854)。以下では[付値付きテンソル汎関数](../ATX1/index.md#def-atx1-valued-functional) $\Pi$ と[sector](../ATX5/index.md#def-atx5-sector)を定める縦方向の単位ベクトル $e$ を固定し、contextの値は[錐値](../ATX6/index.md#def-atx6-cone)とします。対数は自然対数です。数値例では $e=(0,1)$、$n(\theta)=(\cos\theta,\sin\theta)$ とします。

## 1. 記録を作る装置

入力のほかに独立な補助変数を持つ装置を考えます。入力をportと呼び、他の変数を補助変数とします。全変数を有限可換群の元で表します。群の演算は加法記法で、割当ての組の加算・符号反転は成分ごとに行います。必要な操作は定数の加算、符号反転、二つの入力を使って第二の入力に第一を加える操作（shear）です。これらが各地点の整写像で実現できれば、地点間の情報を追加移送せずに記録を変換できます。

<a id="def-atx7-probe"></a>

<!-- formal-statement-start -->
> **定義（プローブ）**
>
> 有限可換群 $X$ とsector $I$ を固定する。[context](../ATX5/index.md#def-atx5-context) $F$ の一変数 $x$ がアルファベット $X$、sector $I$ を持つとき、これをportとし、他の変数を補助変数とする。
>
> 各補助変数も有限可換群をアルファベットに持ち、そのsectorはportのsectorと同じである必要はない。全割当てを $z=(x,y)$（$y$ は補助変数の組）、本体項を $T(z)$ と書く。積は別々の脚を持つテンソル積とする。
>
> 次の三操作を、それぞれ有限個の固定地点で作用する[同時整制限](../ATX5/index.md#def-atx5-restriction)により全割当て（第三式では全割当ての組）に対して実現できるとき、$F$ をプローブと呼ぶ。第一式の $d$ は任意の固定割当てである。

$$
T(z)\mapsto T(z+d),\qquad T(z)\mapsto T(-z),
$$

$$
T(z)T(z')\mapsto T(z)T(z'+z).
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx7-probe -->
**定義の確認**。同じsector $I$ に属する変数 $x,y\in X$ に対して、次の二地点の記録を考えます。

$$
T(x,y)=[y]_a[x-y]_b.
$$

ここで $[j]_a$ は地点 $a$ のtapの基底ベクトルです。全 $|X|^2$ 割当ての項は非零です。添字の組 $(u,v)=(y,x-y)$ から

$$
y=u,\qquad x=u+v
$$

と逆算できるので、[contextの分離tap条件](../ATX5/index.md#def-atx5-context)を満たします。

割当てのshift $d=(u,v)$ では（地点は動かしません）、地点 $a$ の添字に $v$、地点 $b$ の添字に $u-v$ を加えます。符号反転では両地点で添字を負にします。

二コピーに対するshearは、地点ごとに次の写像で実現されます。

$$
(y,y')\mapsto(y,y'+y)
$$

$$
(x-y,x'-y')\mapsto(x-y,x'-y'+x-y)
$$

例えば地点 $a$ のshearでは、次の基底の対応を使います。

$$
[u]_a[v]_a\longmapsto [u]_a[v+u]_a.
$$

逆は $(u,w)\mapsto(u,w-u)$ です。従って入力基底 $(u,v)$ に対応する行列の列には、出力基底 $(u,v+u)$ の行にだけ1が立ちます。地点 $b$ のshearも同じ基底写像です。

shiftの逆は定数の減算、符号反転の逆はそれ自身です。いずれも全割当てに共通な0,1行列であり、[同時整制限](../ATX5/index.md#def-atx5-restriction)の整性と有限地点の条件を満たします。補助変数なしの $[x]_a$ も、単一添字のshift・符号反転と二コピーのshearが同じ基底写像で実現できるプローブであり $T_a$ と書きます。
<!-- definition-example-end -->

これらの操作は割当ての有限集合を置換します。置換の位数を $m$ とすれば、その $m-1$ 回反復で逆操作が実現します。無限脚では目標の切断を固定してから必要な入力切断を逆順に選ぶと、有限回の合成でも[同時整制限](../ATX5/index.md#def-atx5-restriction)を満たします。追加因子をそのまま残せば、[錐値の基本性質](../ATX6/index.md#prop-atx6-existence)を両方向に適用でき、値は一致します。

複数のプローブの割当てを新しい変数の組からそれぞれ群準同型で指定し、それらを合わせた写像が単射なら、全因子を保った積もプローブです。実際、各成分の分離tapの集合は元の割当てを識別し、全体の単射性が新しい割当ての識別を保証します。加算・符号・shearは準同型と交換するため、各成分の操作を別々の脚に作用させればよいのです。全地点を共通に平行移動しても操作の整性は変わりません。

## 2. 補助変数の費用を差し引く

元のcontextで計算された関数 $f$ をportに代入し、新しい補助変数だけを追加します。$f$ が型 $I$ を持つという条件は、依存する変数のsectorが $I$ に含まれることです（[値の型](../ATX5/index.md#def-atx5-type)）。新しい補助変数が元の割当てから独立に走ることに注意してください。

<a id="def-atx7-probe-attachment"></a>

<!-- formal-statement-start -->
> **定義（読み出しと付着）**
>
> $\mathcal C$ の本体を $S(z)$、$F$ のport群を $X$、port sectorを $I$ とする。$f$ は $\mathcal C$ の型 $I$ の $X$ 値とする。portを $f$ に置き換え、補助変数 $y$ を新しい独立変数として元のsectorとともに導入する操作を付着とし、結果を $\mathcal C[F(f)]$ と書く。その本体は

$$
(z,y)\longmapsto S(z)T(f(z),y).
$$

> $F(f)$ を読み出しという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx7-probe-attachment -->
**定義の確認**。$S(x)=[x]_0$、$f(x)=2x$、$X=\mathbb Z/3\mathbb Z$ とすると、先のプローブの付着は $[x]_0[y]_a[2x-y]_b$ です。各 $x,y$ の9項は非零で、最初の二つのtapから $x,y$ を一意に復元でき、元の因子も保持します。一般にも元の分離tapから $z$、従って $f(z)$ が決まり、プローブの分離tapから $y$ が決まります。よって[contextの拡張](../ATX6/index.md#def-atx6-extension)です。
<!-- definition-example-end -->

portを0にしても補助変数を記録する費用は残ります。これを基準にして元の値の寄与だけを取り出します。

<a id="def-atx7-probe-seed-value"></a>

<!-- formal-statement-start -->
> **定義（補助変数の基準値）**
>
> プローブ $F$ のportを群の零元に固定し、補助変数のみを元のアルファベット・sectorで走らせたcontextの錐値を $s(F)$ とする。portを固定しても元の各項は非零で、分離tapの組は補助変数の割当てを区別する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx7-probe-seed-value -->
**定義の確認**。$T(x,y)=[y]_a[x-y]_b$ のportを0にすると $[y]_a[-y]_b$ です。$b$ の置換で符号を戻せるので、共有ラベルの[錐値の計算](../ATX6/index.md#def-atx6-cone)から $s(F)=W_I(\{a,b\})\ln|X|$ です。例えば $I=[\pi/3,2\pi/3]$、$a=-4e,b=-2e$ なら $W_I(e)=1/2$、$s(F)=-\ln|X|$ です。定数portを別の群元にしてもshiftの逆操作があるので値は変わりません。補助変数なしでは固定項の通常値となり、単一tapなら0です。
<!-- definition-example-end -->

<a id="def-atx7-reading-increment"></a>

<!-- formal-statement-start -->
> **定義（読み出し増分）**
>
> $\mathcal C$ の値 $f$ の群・型が $F$ のport群・sectorに適合する読み出し $F(f)$ の増分を

$$
c_{\mathcal C}(F(f))=\Pi(\mathcal C[F(f)])-\Pi(\mathcal C)-s(F)
$$

> と定める。増分が0のとき、このcontextで無料という。contextが固定されている場合には $c(F(f))$ と略記する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx7-reading-increment -->
**定義の確認**。$f$ が定数なら元のcontextと新しい補助変数のcontextが独立です。[錐値の加法性](../ATX6/index.md#prop-atx6-existence)から $\Pi(\mathcal C[F(f)])=\Pi(\mathcal C)+s(F)$、従って増分は0です。先の負の補助変数の基準値の例では付着後の錐値そのものは $\ln|X|$ だけ下がります。無料とは錐値自体が不変という意味ではありません。
<!-- definition-example-end -->

## 3. 既にある記録を利用する

新しい補助変数を付けなくても、既存の因子があるプローブの形をしていることがあります。ここではその因子を操作の第一コピーとして利用します。

<a id="def-atx7-reading-occurrence"></a>

<!-- formal-statement-start -->
> **定義（読み出しの出現）**
>
> $\mathcal C$ の本体因子の部分リストが、$F$ のportを $f$、補助変数を既存値の組 $h$ に置換した因子と、並べ替えを除き割当てごとに一致するとき、$F(f)$ が出現するという。$h$ の各成分は対応する補助変数の群と型を持つ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx7-reading-occurrence -->
**定義の確認**。本体 $[x]_0[y]_a[x-y]_b$ では、後二因子が $F(x)$ の出現です。$x$ と $y$ が型 $I$ なら $h=y$ は補助変数の型を満たします。単に二つの因子の和が等しいだけではなく、各割当ての各因子が一致する必要があります。
<!-- definition-example-end -->

<a id="prop-atx7-reading-nonnegativity"></a>

<!-- formal-statement-start -->
> **命題（読み出し増分の非負性と出現による加算）**
>
> 任意の適合する読み出し $F(f)$ に対し $c_{\mathcal C}(F(f))\ge0$ である。$F(f)$ が $\mathcal C$ に出現し、$g$ が同じ群と型を持つなら

$$
c_{\mathcal C}(F(g+f))=c_{\mathcal C}(F(g)).
$$

> 特に $F(f)$ を再度付着する増分は0である。
<!-- formal-statement-end -->

### 証明の見取り図

非負性では、低い位置で付着を無料にしてから凸性で全位置へ下界を延ばします。加算則では第一の記録を残したまま第二の記録だけを変更します。補助変数の添字も同時に変えるところが核心です。

<!-- proof-start -->
### 証明

**非負性。** プローブの全地点を $te$ だけ動かしたものを $F_t$ とし、$q(t)=c_{\mathcal C}(F_t(f))$ とします。付着後の値は[錐値の同時凸性](../ATX6/index.md#prop-atx6-existence)から $t$ の凸関数です。[錐値の平行移動則](../ATX6/index.md#prop-atx6-existence)により補助変数の基準値は $s(F)$ に補助変数の各sectorの一次の移動項を加えたものです。元の値は一定なので $q$ は凸です。

portだけのshift（補助変数のshiftは0）に使う地点の集合を、全ての定数shiftについて合わせた有限集合を $P$ とします。元のcontextの全変数のsectorを含む一つのsector $J$ を取ります。有限個の閉円弧はすべて同じ開半円に入るので、それらの両端の最小角・最大角を含む閉円弧を取れます。変数がなければ任意のsectorを取ります。分離tapは個々の変数のtapとは限りませんが、その各ラベルは旧変数の関数なので型 $J$ を持ちます。

分離tapの地点を $a_1,\ldots,a_m$ とします。$m>0$ かつ $P\ne\varnothing$ なら、$J$ 上で $n\cdot e$ の最小値が正であることから、十分負の $t$ を選ぶと全ての $j,p,n$（$1\le j\le m,\ p\in P,\ n\in J$）について

$$
t\le \frac{n\cdot(a_j-p)}{n\cdot e},
\qquad n\cdot(p+te-a_j)\le0
$$

となります。[エントロピーtap上界](../ATX6/index.md#prop-atx6-entropy-copy)を各分離ラベルの型 $J$ で適用すると、$p+te$ へのコピーは幅差0なので無料です。各地点に集めた全ラベルから旧割当てが一意に復元でき、従って $f$ を計算できます。計算したtapは型 $I$ です。分離tapが空の場合は分離条件から旧割当てが一つだけなので $f$ は定数であり、制御を直接追加できます。$P$ が空なら制御は不要です。

この構成は元の分離tapだけを使うので、portが $f$ の付着にも0の付着にも使えます。各制御ラベル $r$ に対してportを $-r$ だけshiftする局所整写像を選び、制御基底 $[r]$ を保持するブロック対角写像にします。制御は有限集合を走るので、無限脚でも指定した出力切断に対して全 $r$ に共通する十分大きな入力切断を選べます。逆向きには $+r$ のshiftを使います。補助変数は変えません。制御を両側で無料に追加・削除できるので、[錐値の整制限による非増加性](../ATX6/index.md#prop-atx6-existence)を両方向に適用して、十分負の $t$ で

$$
\Pi(\mathcal C[F_t(f)])=\Pi(\mathcal C[F_t(0)])
=\Pi(\mathcal C)+s(F_t).
$$

したがって $q(t)=0$ は左半直線上で成立します。任意の $t$ に対して $t_1<t_2<t$ をこの半直線から取ると、凸性の割線傾きの単調性から

$$
0=\frac{q(t_2)-q(t_1)}{t_2-t_1}
\le\frac{q(t)-q(t_2)}{t-t_2}.
$$

ゆえに $q(t)\ge0$、特に $t=0$ で結論が成立します。

**出現の利用。** 出現の補助変数に代入された旧変数の関数の組を $h$、新しい補助変数の組を $y$ とすると、shearは

$$
T(f,h)T(g,y)\mapsto T(f,h)T(g+f,y+h)
$$

を実現し、他の因子は保持します。$y+h$ の各成分は同じ補助変数 sector内またはより小さいsectorの旧変数だけに依存して補正されます。同一sectorのブロックでも旧変数を固定して新しい補助変数に平行移動する写像は全単射です。逆は $y'=y+h$ から $y=y'-h$ ですから、[三角変換不変性](../ATX6/index.md#lem-atx6-reindex)で第二の付着を $T(g+f,y')$ として値を保てます。両付着で同じ $s(F)$ と $\Pi(\mathcal C)$ を引くので増分は等しく、$g=0$ なら定数の増分は0です。
<!-- proof-end -->

分割記録 $[y]_a[x-y]_b$ は $x$ の明示tap（既に本体にある因子 $[x]_b$）が $b$ にあるなら、そこで $[x-y]_b$ を $[-y]_b$ に変換できるので無料です。$a$ にある場合は先に $y'=x-y$ と[三角変換](../ATX6/index.md#lem-atx6-reindex)すると $[x-y']_a[y']_b$ となり、$a$ で同じ操作を使えます。

## 4. 他の因子を追加しても無料か

あるcontextで偶然増分が0であっても、後で別の因子を足した場合に使えるとは限りません。後続の推論では全拡張に対して成立する条件を採用します。

<a id="def-atx7-reading-supply"></a>

<!-- formal-statement-start -->
> **定義（読み出しの供給）**
>
> $\mathcal C$ の読み出し $F(f)$ について、$\mathcal C$ 自身を含む全ての拡張 $\mathcal E$ で

$$
c_{\mathcal E}(F(f))=0
$$

> が成り立つとき、$\mathcal C$ はその読み出しを供給するという。
>
> $T_a(f)$ が供給されるとき、$f$ は地点 $a$ でtapされているという。因子 $[f]_a$ が実在するときは明示tapと区別する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx7-reading-supply -->
**定義の確認**。定数のtapはどの拡張でも独立に付けられるので供給されます。明示tapがなくても供給は成立します。また[出現による加算則](#prop-atx7-reading-nonnegativity)は拡張後も同じ部分リストに適用できるので、出現は供給を保証します。供給が成立すれば、任意の拡張のさらに任意の拡張も元のcontextの拡張ですから供給は持続します。
<!-- definition-example-end -->

<a id="lem-atx7-reading-cut"></a>

<!-- formal-statement-start -->
> **補題（供給のcut rule）**
>
> $\mathcal C$ が $F(f)$ を供給し、$\mathcal C[F(f)]$ が $G(g)$ を供給するとする。ただし $g$ は $\mathcal C$ の元の変数だけの値とする。このとき $\mathcal C$ は $G(g)$ を供給する。
<!-- formal-statement-end -->

### 証明の見取り図

二つの付着の総費用を順序を逆にして計算します。増分が負にならないので、無料の総費用を分解しても各項は無料です。

<!-- proof-start -->
### 証明

任意の拡張 $\mathcal E$ を取り、二つの読み出しの補助変数を互いに別の新変数にします。仮定から

$$
c_{\mathcal E}(F(f))+c_{\mathcal E[F(f)]}(G(g))=0.
$$

左辺を展開すると $\Pi(\mathcal E[F(f)][G(g)])-\Pi(\mathcal E)-s(F)-s(G)$ です。$f,g$ が元の値なので逆順に付着しても本体の積と変数・sectorは同じです。よって

$$
0=c_{\mathcal E}(G(g))+c_{\mathcal E[G(g)]}(F(f)).
$$

[非負性](#prop-atx7-reading-nonnegativity)で両項は0以上なので第一項は0です。$\mathcal E$ は任意であり供給を得ます。
<!-- proof-end -->

供給は[三角変換](../ATX6/index.md#def-atx6-triangular)でも保たれます。旧変数の変換とその逆を、拡張で新しく加えた変数には恒等写像として延長できます。読み出しの値も同じ添字変換に従わせれば、付着前後の錐値は[三角変換不変性](../ATX6/index.md#lem-atx6-reindex)によりそれぞれ一致します。補助変数の基準値は変わらないので全拡張で増分が一致します。

contextとプローブの全地点を共通に $v$ 移動する場合も供給は保存されます。[錐値の平行移動則](../ATX6/index.md#prop-atx6-existence)で付着後の移動項は旧変数の移動項と補助変数の移動項の和です。増分では前者が $\Pi(\mathcal C)$ の移動分、後者が $s(F)$ の移動分と相殺されます。移動後の任意の拡張を $-v$ だけ戻せば元のcontextの拡張になるため、全拡張での供給も同値です。特に単一tapでは実際の付着が同じなら、アルファベット上の群構造や値に適合する型の選択によって供給は変わりません。

<a id="ref-atx7-local-tap-supply"></a>

### 地点での計算と十分高いtap

供給されているtapを制御に使うには、まず付着して明示tapにします。複数のtapを同一地点で保持したまま任意の関数のtapを足す写像は基底を基底に写し、追加tapを忘れる逆向きの整写像もあります。任意の拡張で使えるので、その関数のtapは供給されます。[cut rule](#lem-atx7-reading-cut)を繰り返せば、途中の明示tapを取り除いても元の値の供給が残ります。

同じ理由で、[エントロピーtap上界](../ATX6/index.md#prop-atx6-entropy-copy)は明示tapでなく供給されたtapにも使えます。元の値の分布は新しい独立変数の追加で変わらず、制御の付着はどちらの順序でも無料だからです。特に型 $I$ の値について $n\cdot(b-a)\le0$ が全 $n\in I$ で成立するなら $a$ から $b$ へのコピーは無料です。さらに、非負性の証明で行ったように、元の全分離tapを全変数のsectorを含む共通sectorで十分低い地点へコピーし、旧割当てを復元すれば、任意の適合する値をそこで計算できます。この地点は元の分離tapだけから選べるため全拡張で同じ構成が働き、十分低い地点でのtapは供給されます。

<a id="prop-atx7-high-tap-supply"></a>

<!-- formal-statement-start -->
> **命題（高いtapによる供給）**
>
> プローブ $F$ のport shiftに用いる全地点の有限和集合を $P$ とする。scalar温度 $b$ が

$$
b\ge \max_{p\in P,\ n\in I}\frac{n\cdot p}{n\cdot e}
$$

> を満たし（$P$ が空なら任意の $b$）、$\mathcal C$ が $T_{be}(f)$ を供給するなら $\mathcal C$ は $F(f)$ を供給する。
<!-- formal-statement-end -->

### 証明の見取り図

一つの高い地点から全shift地点に無料で情報を届けます。例えば $I=[\pi/3,2\pi/3]$、$p=(1,0)$ では比は $\cot\theta$、最大は $1/\sqrt3$ なので温度1で十分です。

<!-- proof-start -->
### 証明

sectorはコンパクトで $n\cdot e>0$ なので比は有界です。各 $p\in P$ で $n\cdot(p-be)\le0$ が成立し、[供給されたtapの下向きコピー](#ref-atx7-local-tap-supply)で $T_p(f)$ は供給されます。これらを明示的に付着し、各地点で $-f$ を制御としてshiftすると $F(f)$ の付着と $F(0)$ の付着が相互に整制限できます。この操作はどの拡張でも成立し、補助変数の基準値は等しいので増分0です。最後に[cut rule](#lem-atx7-reading-cut)で付けた制御を順に除きます。
<!-- proof-end -->

<a id="prop-atx7-supplied-reading-addition"></a>

<!-- formal-statement-start -->
> **命題（供給された読み出しの加算則）**
>
> $\mathcal C$ が $F(f)$ を供給するとき、同じ群・型の任意の値 $g$ について

$$
c_{\mathcal C}(F(g+f))=c_{\mathcal C}(F(g)).
$$

> また $F(g)$ と $F(-g)$ の増分は常に等しい。固定したプローブが供給される値の集合は点ごとの加算について部分群である。
<!-- formal-statement-end -->

### 証明の見取り図

出現がない場合にも一度付着してから、その付着の費用を両順序で相殺します。

<!-- proof-start -->
### 証明

最初に $F(f)$ を付着したcontextでは[出現による加算則](#prop-atx7-reading-nonnegativity)を使えます。$k=g$ または $k=g+f$ とすれば、付着の総増分は順序を変えても一致します。[供給](#def-atx7-reading-supply)を両順序で使うと

$$
c_{\mathcal C}(F(f))+c_{\mathcal C[F(f)]}(F(k))
=c_{\mathcal C}(F(k))+c_{\mathcal C[F(k)]}(F(f)).
$$

供給により左辺の第一項と右辺の第二項が0です。従って $c_{\mathcal C[F(f)]}(F(k))=c_{\mathcal C}(F(k))$ であり、元のcontextでも二増分は等しくなります。[プローブ](#def-atx7-probe)の符号操作 $T(g,y)\mapsto T(-g,-y)$ は可逆な整操作です。補助変数の置換 $y'=-y$ も各sectorブロックの全単射なので、[三角変換不変性](../ATX6/index.md#lem-atx6-reindex)で値を保ちます。補助変数の基準値も同じです。よって負号で増分は変わりません。定数0は供給されます。$f,g$ が供給されるなら任意の拡張でも両方供給され、加算則から $g+f$ の増分0、符号則から $-f$ の増分0です。型 $I$ の値は加算・符号で型を保つので部分群の条件を満たします。
<!-- proof-end -->

次講では、供給の条件を全contextで調べる代わりに、一つのプローブを入力とした増分だけで比較できることを示します。

## 演習

<a id="ex-atx7-a01"></a>

### ATX7-A01

- Level: A

**問題**

$X=\mathbb Z/5\mathbb Z$、$T(x,y)=[y]_a[x-y]_b$ とします。$(x,y)=(4,2)$ を $(1,3)$ だけshiftしたときの二地点の添字を求め、逆操作を示してください。

<!-- solution-start -->
**詳細解答**

元の添字は $(2,2)$。shift後の割当ては $(0,0)$ なので添字は $(0,0)$ です。地点 $a$ で3、$b$ で $1-3=-2$ を加えると $(2+3,2-2)=(0,0)$ になります。逆はそれぞれ $-3,2$ を加える基底置換です。[プローブ](#def-atx7-probe)のshift条件を満たします。
<!-- solution-end -->

<a id="ex-atx7-a02"></a>

### ATX7-A02

- Level: A

**問題**

$I=[\pi/3,2\pi/3]$、$X=\mathbb Z/3\mathbb Z$、$a=-6e,b=-2e$ とします。分割記録の補助変数の基準値と定数portの増分を求めてください。

<!-- solution-start -->
**詳細解答**

零portでは二地点で $y,-y$ を記録します。符号を戻して共有ラベルにすると、$n\cdot e>0$ なので最大射影は $-2n\cdot e$ です。[sector幅](../ATX5/index.md#def-atx5-sector)を積分すると

$$
W_I(\{a,b\})=-2W_I(e),\qquad
W_I(e)=\frac12[-\cos\theta]_{\pi/3}^{2\pi/3}=\frac12.
$$

[補助変数の基準値](#def-atx7-probe-seed-value)は $-2W_I(e)\ln3=-\ln3$ です。定数portでは[錐値の加法性](../ATX6/index.md#prop-atx6-existence)から付着後の値は $\Pi(\mathcal C)+s(F)$ なので、[読み出し増分](#def-atx7-reading-increment)は $s(F)-s(F)=0$ です。
<!-- solution-end -->

<a id="ex-atx7-a03"></a>

### ATX7-A03

- Level: A

**問題**

$X=\mathbb Z/5\mathbb Z$ で二コピーの割当て $(x,y)=(3,1),(x',y')=(2,4)$ にshearを施し、地点ごとの添字を求めてください。

<!-- solution-start -->
**詳細解答**

第一の添字は $(1,2)$、第二は $(4,3)$。shearは各地点で第一を第二へ加えるので第二は $(4+1,3+2)=(0,0)$。新割当て $(x'+x,y'+y)=(0,0)$ の記録と一致します。第一は不変です。これは[プローブのshear条件](#def-atx7-probe)を地点ごとに実現しています。
<!-- solution-end -->

<a id="ex-atx7-a04"></a>

### ATX7-A04

- Level: A

**問題**

$I=[\pi/3,2\pi/3]$、shift地点が $(2,1),(-1,2)$ のとき、[高いtapによる供給](#prop-atx7-high-tap-supply)の条件を満たす最小のscalar温度を求めてください。

<!-- solution-start -->
**詳細解答**

$n=(\cos\theta,\sin\theta)$、$n\cdot e=\sin\theta>0$ なので、高さ条件の比は順に

$$
\frac{2\cos\theta+\sin\theta}{\sin\theta}=2\cot\theta+1,
\qquad
\frac{-\cos\theta+2\sin\theta}{\sin\theta}=-\cot\theta+2.
$$

$\cot\theta$ の範囲は $[-1/\sqrt3,1/\sqrt3]$ なので最大は順に $1+2/\sqrt3$、$2+1/\sqrt3$。後者から前者を引くと $1-1/\sqrt3>0$ なので $b=2+1/\sqrt3$ が最小です。
<!-- solution-end -->

<a id="ex-atx7-b01"></a>

### ATX7-B01

- Level: B

**問題**

有限可換群 $X$ の分割記録に対し、$f$ の明示tapが地点 $a$ にだけ存在するとします。任意の拡張で分割記録を付着した増分が0であることを、補助変数の変更と局所写像で示してください。

<!-- solution-start -->
**詳細解答**

新補助変数を $y$ とすると、本体に次の因子が現れます。

$$
[f]_a[y]_a[f-y]_b
$$

$y'=f-y$ は同じ型の旧変数を固定した全単射です。[三角変換不変性](../ATX6/index.md#lem-atx6-reindex)により、次の形に変えても値は同じです。

$$
[f]_a[f-y']_a[y']_b
$$

地点 $a$ では制御 $f$ を保持しながら、第二添字を $u=f-y'$ から $u-f=-y'$ へ変換します。これは各制御で基底置換です。

新因子 $[-y']_a[y']_b$ は旧変数から独立で、両地点の符号反転により零portの本体と同じ値を持ちます。[錐値の加法性](../ATX6/index.md#prop-atx6-existence)で付着後の値は $\Pi(\mathcal E)+s(F)$ です（$\mathcal E$ は任意の拡張）。任意の拡張に明示tapが残るので増分0、[供給](#def-atx7-reading-supply)です。
<!-- solution-end -->

<a id="ex-atx7-b02"></a>

### ATX7-B02

- Level: B

**問題**

$\mathcal C$ が同じ群・型の値 $f,g$ の $T_a(f),T_a(g)$ を供給するとします。$X=\mathbb Z/7\mathbb Z$ とし、$\mathcal C$ が $T_a(2f-3g)$ を供給することを制御tapとcutから示してください。

<!-- solution-start -->
**詳細解答**

任意の拡張で二つを無料で付着して明示tapにします。地点 $a$ の[局所計算則](#ref-atx7-local-tap-supply)を使います。基底 $(u,v)$ を $(u,v,2u-3v)$ へ写す整写像は逆向きに第三添字を忘れる整写像を持ちます。従って $2f-3g$ のtapの追加は値を保ちます。この操作はさらに任意の拡張でも可能です。結論は元の変数だけの値なので[cut rule](#lem-atx7-reading-cut)で $g$、次に $f$ の制御を除けます。
<!-- solution-end -->

<a id="ex-atx7-b03"></a>

### ATX7-B03

- Level: B

**問題**

cut ruleの証明で $g$ が新しい補助変数 $y$ に依存してよいと仮定すると、どの等式が成立しなくなるか説明してください。

<!-- solution-start -->
**詳細解答**

例えば $F$ の付着で初めて $y$ が導入され、$G=T_a,g=y$ なら $\mathcal E[G(g)]$ は定義できません。従って二つの順序で同じ本体を得るという[cut rule](#lem-atx7-reading-cut)の等式を作れません。増分の非負性自体の失敗ではなく、比較する逆順のcontextが存在しないことが問題です。途中で補助変数を利用することは可能ですが、除去する付着より前から存在する値について結論を取ります。
<!-- solution-end -->

<a id="ex-atx7-c01"></a>

### ATX7-C01

- Level: C

**問題**

$X=\mathbb Z/5\mathbb Z$ とし、同じ型 $I$ の三値 $f,g,h$ があるcontextで $F(f),F(g)$ が供給されるとします。$c(F(h+2f-3g))=c(F(h))$ を示し、$F$ の補助変数が多くても成立する理由を説明してください。

<!-- solution-start -->
**詳細解答**

[供給された読み出しの加算則](#prop-atx7-supplied-reading-addition)を任意の拡張で使うと、$F(f+f)$ は供給されます。$F(-g)$ も供給され、これを三回加えた $F(-3g)$ も供給されます。

さらに両者の和から $F(2f-3g)$ が供給されます。元のcontextで同じ加算則の入力を $h$、供給された値を $2f-3g$ とすると、所望の等式です。

証明で使用するshearはportだけでなく補助変数全体にも作用します。各新補助変数を $y_i+h_i$ に置換する三角変換が可逆です。各 $h_i$ の型が補助変数のsectorに適合することにより変換は錐値を保ち、補助変数の基準値を同じだけ差し引くので補助変数の個数には依存しません。
<!-- solution-end -->
