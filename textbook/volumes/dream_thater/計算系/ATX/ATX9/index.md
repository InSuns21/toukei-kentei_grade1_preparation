# ATX9 証人とmodular格子

前講では二つの読み出しを同時に要求する結合と、その比較費用を得ました。しかし二つのうちどちらからも得られる最大の読み出しは何でしょうか。例えば低温と高温のtapの共通部分は低温のtapですが、一般のプローブは一つの地点では表せません。そこでportを二つの値の和として分解し、それぞれを別のプローブで読みます。この分解に使う補助変数が証人です。

一次資料：[同時アデール比較 C6–C7](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3180-L3505)。[付値付きテンソル汎関数](../ATX1/index.md#def-atx1-valued-functional) と縦方向の単位ベクトル $e$ を固定します。

[錐値](../ATX6/index.md#def-atx6-cone)を $\Pi$、[補助変数の基準値](../ATX7/index.md#def-atx7-probe-seed-value)を $s$、[長さ](../ATX8/index.md#def-atx8-probe-length)を $\ell=\Pi-s$、[有向欠損](../ATX8/index.md#def-atx8-probe-joint-defect)を $D$ と書きます。

群は有限可換群、対数は自然対数です。数値例では $e=(0,1)$、$n(\theta)=(\cos\theta,\sin\theta)$ とします。地点はベクトル、scalar温度 $a$ は地点 $ae$ の実数係数です。

## 1. 証人を使う二方向の推論

例えば $X=\mathbb Z/3\mathbb Z$ の値 $x$ を $y+(x-y)$ に分けると、二つの記録から $x$ を復元できます。一般に複数の準同型でportと補助変数を記録する場合も、記録全体から元の割当てを復元できることを要求します。

各入力変数の[sector](../ATX5/index.md#def-atx5-sector)は、その変数に依存する出力のsectorに含まれていなければなりません。これが[値の型](../ATX5/index.md#def-atx5-type)の条件です。既習の[プローブ](../ATX7/index.md#def-atx7-probe)では本体の非零性・分離tapと三つの整操作を要求しました。以下の構成でもそれらを確認します。

<a id="def-atx9-compound-probe"></a>

<!-- formal-statement-start -->
> **定義（証人付き複合プローブ）**
>
> port $x$ と有限個の証人変数 $y$ に、それぞれ有限可換群とsectorを指定する。有限非空の族の各プローブ $F_i$ のport群への準同型 $\phi_i$ は、組写像 $(x,y)\mapsto(\phi_i(x,y))_i$ として単射であり、各出力は $F_i$ のportの型を持つとする。複合プローブ $H$ は

$$
H(x):\quad \exists y,\quad (F_i(\phi_i(x,y)))_i
$$

> と表し、本体を全ての読み出しの因子の積、補助変数を $y$ と各 $F_i$ の互いに独立な補助変数とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx9-compound-probe -->
**定義の確認**。二つの単一tapを $F_1=T_a,F_2=T_b$ とし、$x,y$ の型を同じ $I$ とします。写像

$$
\phi_1(x,y)=y,\qquad \phi_2(x,y)=x-y
$$

は加法を保ち、結合写像の逆は $(u,v)\mapsto(u+v,u)$ です。従って単射です。どちらの出力も型 $I$ です。tapのラベルから両引数が復元できるので本体 $[y]_a[x-y]_b$ は分離条件を満たします。

全割当ての平行移動 $(x,y)\mapsto(x+d,y+c)$ は二つのラベルに $c,d-c$ を加える操作であり、符号反転は各ラベルを負にする操作です。二コピーを加える操作は

$$
((u,v),(u',v'))\mapsto((u,v),(u'+u,v'+v))
$$

というラベルの置換です。各地点の基底置換で実現できます。例えば第一の地点では $[u]_a[u']_a\mapsto[u]_a[u'+u]_a$ とし、逆は第二添字から第一添字を引く写像です。各列に1が一つだけある行列なので [同時整制限](../ATX5/index.md#def-atx5-restriction) の条件を満たします。各項は非零の基底テンソルの積です。

一般の場合も各プローブの分離性と結合写像の単射性から元の全変数を復元できます。全割当ての平行移動、符号反転、二コピーの加算は準同型性により各構成プローブの対応する操作に分解でき、別々の脚に作用する整制限を合わせれば実現できます。[プローブの条件](../ATX7/index.md#def-atx7-probe)を満たします。
<!-- definition-example-end -->

複合プローブの存在記号は、元の[context](../ATX5/index.md#def-atx5-context)で実際に証人を選べるという意味ではありません。[付着](../ATX7/index.md#def-atx7-probe-attachment)は新しい独立変数を導入する操作で、[供給](../ATX7/index.md#def-atx7-reading-supply)は全拡張で増分が0となる条件です。次の二つの操作を区別します。

<a id="prop-atx9-witness-rules"></a>

<!-- formal-statement-start -->
> **命題（証人による供給の推論則）**
>
> 型の合う読み出し $H(f)$ を考える。context内に証人値があり、全ての構成読み出しが供給されるなら $H(f)$ も供給される。逆に $H(f)$ が供給されるなら、その付着による拡張内に証人と構成読み出しの出現が得られ、そこから元の値について導いた供給は元のcontextへ戻せる。
<!-- formal-statement-end -->

### 証明の見取り図

構成読み出しを付着して出現を作る方向と、複合プローブ自体を付着して証人を取り出す方向です。

<!-- proof-start -->
### 証明

証人値を選んだ場合は、全構成読み出しを別々の新補助変数で付着します。供給は拡張で持続するので各段の増分は0です。付着後は複合プローブの本体が出現し、[出現による供給](../ATX7/index.md#prop-atx7-reading-nonnegativity)を得ます。[cut rule](../ATX7/index.md#lem-atx7-reading-cut)を最後の付着から逆順に適用すると元のcontextで供給されます。

逆方向は $H(f)$ を付着すればよく、その新変数が証人です。各構成読み出しは出現するので供給されます。元の値に対する結論の読み出しは、もとの供給された $H(f)$ を [cut rule](../ATX7/index.md#lem-atx7-reading-cut) で除いても供給されます。証人自身の値についての結論を元のcontextへ戻すことは主張していません。
<!-- proof-end -->

## 2. 共通部分と長さの加法則

[比較順序](../ATX8/index.md#prop-atx8-probe-order-metric)では $G\le F$ は $F$ が供給されれば $G$ も供給されることです。結合 $\vee$ は最小上界でした。最大下界を $\wedge$ と書き、両方が存在する半順序集合を格子といいます。格子で $A\le C$ のとき

$$
A\vee(B\wedge C)=(A\vee B)\wedge C
$$

が成り立つ性質がモジュラー律です。

<a id="prop-atx9-probe-modular-lattice"></a>

<!-- formal-statement-start -->
> **命題（プローブのモジュラー格子）**
>
> 固定したport群 $X$ とsector $I$ におけるプローブの同値類はモジュラー格子をなす。最大下界は同じ群・sectorの証人 $y$ による

$$
(F\wedge G)(x):\quad \exists y,\ F(y),\ G(x-y)
$$

> で表される。長さは次の等式を満たす。

$$
\ell(F\vee G)+\ell(F\wedge G)=\ell(F)+\ell(G).
$$
<!-- formal-statement-end -->

### 証明の見取り図

二つの証人読み出しが与える任意の共通下界を加算で回収します。長さはport自由時とport固定時を別々に計算します。

<!-- proof-start -->
### 証明

$M$ を表示の複合プローブとします。$F(x)$ が供給されれば $y=x$、$G(x)$ が供給されれば $y=0$ を選びます。

残りの読み出しは定数なので供給され、[証人の推論則](#prop-atx9-witness-rules)より $M\le F,G$ です。

任意の下界 $J\le F,G$ について、$M(x)$ の付着で $F(y),G(x-y)$ が供給され、従って $J(y),J(x-y)$ が供給されます。

[読み出しの加算則](../ATX7/index.md#prop-atx7-supplied-reading-addition)から $J(x)$ が供給されます。[cut rule](../ATX7/index.md#lem-atx7-reading-cut)で元のcontextに戻ると $J\le M$ です。

長さを計算するため自由portを $x=z+y$ と置きます。逆は $z=x-y$ で、同じsectorの三角変換なので[三角変換不変性](../ATX6/index.md#lem-atx6-reindex)が使えます。本体は $F(y),G(z)$ の独立積となり、[錐値の加法性](../ATX6/index.md#prop-atx6-existence)から

$$
\Pi(M)=\Pi(F)+\Pi(G).
$$

一方、portを0に固定すると $F(y),G(-y)$ です。$G$ の補助変数を $w$ とすると、[プローブの符号操作](../ATX7/index.md#def-atx7-probe) は $T_G(-y,w)$ を $T_G(y,-w)$ に移します。

$w'=-w$ は各sector内の全単射であり、[三角変換不変性](../ATX6/index.md#lem-atx6-reindex) により $G(y)$ の本体に戻せます。$F$ の因子は変えないので

$$
s(M)=\Pi(F\vee G).
$$

[結合の基準値](../ATX8/index.md#def-atx8-probe-joint-defect)は $s(F)+s(G)$ です。従って

$$
\ell(M)=\Pi(F)+\Pi(G)-\Pi(F\vee G)
$$

$$
=\ell(F)+\ell(G)-\ell(F\vee G).
$$

最後に $A\le C$ とすると、$U=A\vee(B\wedge C)$ は $A\vee B$ と $C$ の下界なので $U\le V=(A\vee B)\wedge C$ です。$A\wedge(B\wedge C)=A\wedge B$、$(A\vee B)\vee C=B\vee C$ を使い、得た長さ等式を二度ずつ適用します。

$$
\ell(U)=\ell(A)+\ell(B)+\ell(C)
-\ell(B\vee C)-\ell(A\wedge B).
$$

$$
\ell(V)=\ell(A\vee B)+\ell(C)-\ell(B\vee C)
$$

$$
=\ell(A)+\ell(B)+\ell(C)
-\ell(A\wedge B)-\ell(B\vee C).
$$

[比較可能な異なる類での長さの狭義増加](../ATX8/index.md#prop-atx8-probe-order-metric)により $U=V$ です。
<!-- proof-end -->

単一tap二つの結合の長さは [結合の欠損の計算](../ATX8/index.md#def-atx8-probe-joint-defect) により方向ごとの最大値を積分したものです。長さの等式に代入し、実数 $p,q$ について $p+q-\max(p,q)=\min(p,q)$ を用いると最大値が最小値に置き換わります。

$$
\ell(T_a\wedge T_b)=\frac{\ln|X|}{2}\int_I\min(n\cdot a,n\cdot b)\,d\theta.
$$

例えば温度 $1,3$、$I=[\pi/3,2\pi/3]$ では最大下界の長さは $\ln|X|/2$ です。二方向の欠損の和は $\ell(F\vee G)-\ell(F\wedge G)$ とも書けます。

<a id="cor-atx9-probe-lattice-contraction"></a>

<!-- formal-statement-start -->
> **系（結合と最大下界の欠損収縮）**
>
> 同じport群・sectorの任意の $A,B,C$ について

$$
D(B\vee A\mid C\vee A)\le D(B\mid C),
$$

$$
D(B\wedge A\mid C\wedge A)\le D(B\mid C).
$$
<!-- formal-statement-end -->

### 証明の見取り図

一つの長さ増加を、結合と最大下界の非負な増加に分配します。

<!-- proof-start -->
### 証明

$U\le V$ とします。格子演算の単調性から、$U$ を $V$ に置き換えると結合・最大下界の長さ増加は共に非負です。[長さの等式](#prop-atx9-probe-modular-lattice)を引くとその和は $\ell(V)-\ell(U)$ です。従って各増加はこの値以下です。

$P$ を $Z\mapsto Z\vee A$ または $Z\mapsto Z\wedge A$ とします。単調性により $P(B)\vee P(C)\le P(B\vee C)$。従って

$$
D(P(B)\mid P(C))
=\ell(P(B)\vee P(C))-\ell(P(C))
$$

$$
\le\ell(P(B\vee C))-\ell(P(C))
\le\ell(B\vee C)-\ell(C).
$$

最後の値は $D(B\mid C)$ です。
<!-- proof-end -->

## 3. 群を変えるときの読み出し

群準同型 $\alpha:X\to Y$ で剰余などを計算したいとします。$\alpha$ が単射でない場合、像のtapだけでは $x$ を復元できません。

そこで共通sector $I$ と床点 $a$ を固定し、各群上で床以上のプローブだけを比較します。[床と容量](../ATX8/index.md#def-atx8-probe-floor-capacity) のscalar床を一般の地点に広げ、$T_a\le F$ のとき容量を

$$
|F|_a=\ell(F)-\ell(T_a)
$$

とします。scalar床の計算では $|F|_a$ を地点 $ae$ に対する略記として使います。$T_a$ の群は比較するプローブのport群に合わせます。

<a id="def-atx9-probe-pull"></a>

<!-- formal-statement-start -->
> **定義（床付き引き戻し）**
>
> 準同型 $\alpha:X\to Y$ と $Y$ 上の床 $T_a$ 以上のプローブ $F$ に対し、$X$ 上の引き戻しを

$$
(\alpha^*F)(x):\quad T_a(x),\ F(\alpha x)
$$

> と定める。両portのsectorは共通とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx9-probe-pull -->
**定義の確認**。$X=\mathbb Z/6\mathbb Z$、$Y=\mathbb Z/3\mathbb Z$ とし、$\alpha(x)=x\bmod 3$ とします。目標は温度 $b$ の単一tapとし、$b\ge a$ を仮定します。

引き戻しの本体は

$$
[x]_{ae}[\alpha x]_{be}
$$

です。$\alpha(0)=\alpha(3)$ ですが床tapは両者を区別し、本体の分離条件が保たれます。型は共通で、平行移動・符号反転・二コピーの加算は準同型性と[複合プローブの構成](#def-atx9-compound-probe)で保証されます。

一般の $F$ でも、零portでは $\alpha(0)=0$ であり、追加床tap $[0]_{ae}$ は固定基底ベクトルです。固定ベクトルの追加と削除は相互に整なので [錐値の非増加性](../ATX6/index.md#prop-atx6-existence) を両方向に適用でき、

$$
s(\alpha^*F)=s(F)
$$

です。
<!-- definition-example-end -->

<a id="prop-atx9-probe-pull-contraction"></a>

<!-- formal-statement-start -->
> **命題（引き戻しの順序と欠損評価）**
>
> 同じ床・sectorを用いる引き戻しは順序、結合、床を保ち、合成の順序を逆転する。床以上の $F,G$ に対し

$$
D(\alpha^*G\mid\alpha^*F)\le D(G\mid F),
$$

$$
|\alpha^*F|_a\le |F|_a.
$$
<!-- formal-statement-end -->

### 証明の見取り図

床でtap済みの引数なら追加床の費用は0です。像での比較をそのまま適用できます。

<!-- proof-start -->
### 証明

床でtapされた $x$ について $F(\alpha x)$ と $(\alpha^*F)(x)$ は互いの付着後に供給されます。追加床は既に供給されているからです。[リスト比較](../ATX8/index.md#prop-atx8-probe-list-comparison)で増分も等しくなります。引き戻しは床を含むため、比較を床でtap済みの引数に限ってよいことに注意します。

$G\le F$ なら像の読み出しでの含意が元の群でも成立します。結合の供給は二読み出しの供給と同値なので結合も保ちます。床の像は [同地点での局所計算](../ATX7/index.md#ref-atx7-local-tap-supply) で得られ、床の引き戻しは床そのものです。

$\beta:Y\to Z$ との合成では中間床 $T_a(\alpha x)$ は $T_a(x)$ から局所計算できるので、$\alpha^*(\beta^*F)=(\beta\alpha)^*F$。恒等写像では床は $F$ により供給されるので恒等です。

$\alpha^*F$ 自身のport $x$ を試験に取ると、$F(\alpha x)$ は出現しています。[有向欠損による増分上界](../ATX8/index.md#prop-atx8-probe-defect-bound)により $G(\alpha x)$ の増分は $D(G\mid F)$ 以下です。床の追加費用は0なので左辺の欠損と同じ増分です。

ここで $F$ を床、$G$ を元の $F$ とすれば、[容量の定義](../ATX8/index.md#def-atx8-probe-floor-capacity) により各欠損は対応する容量に等しく、容量不等式を得ます。

また床を $b$ に上げ、$n\cdot(b-a)\ge0$ が全sectorで成立するとします。$b$ でtap済みの引数では、像も $b$ でtap済みです。従って $\alpha_b^*(F\vee T_b)=\alpha_a^*F\vee T_b$ が供給の相互含意から従います。
<!-- proof-end -->

scalar床 $ae$ と温度 $be$ の場合、引き戻しの容量は像の大きさだけで決まります。$\alpha(X)$ の各元 $u$ に代表元 $\sigma(u)$ を一つ選ぶと

$$
x=\sigma(u)+v,\qquad v\in\ker\alpha
$$

と一意に書けます。逆写像は

$$
u=\alpha x,\qquad v=x-\sigma(u)
$$

です。同一sector内のアルファベットの全単射なので[三角変換不変性](../ATX6/index.md#lem-atx6-reindex)を適用できます。

床で $u,v$ を記録することと $x$ を記録することは、上の互いに逆な写像を [同地点の基底写像](../ATX7/index.md#ref-atx7-local-tap-supply) として使えば同値です。

高いtapは $u$ だけを記録します。$b\ge a$ なので $u$ の二地点のtapの長さは高い方で決まり、$v$ のtapは床だけです。[錐値の加法性](../ATX6/index.md#prop-atx6-existence)と [単一tapの長さ](../ATX8/index.md#def-atx8-probe-length) から

$$
\ell(\alpha^*T_{be})=W_I(e)(b\ln|\alpha(X)|+a\ln|\ker\alpha|).
$$

床の長さは $aW_I(e)\ln|X|$ であり、全単射より $|X|=|\alpha(X)||\ker\alpha|$ です。[容量の定義](../ATX8/index.md#def-atx8-probe-floor-capacity) に代入して核の項を相殺すると

$$
|\alpha^*T_{be}|_a=(b-a)W_I(e)\ln|\alpha(X)|.
$$

像が自明なら0、全射なら $Y$ 上のtapの容量を保ちます。

## 4. 像で利用可能な最大の読み出し

逆に $X$ 上の読み出し $B$ が与えられ、$Y$ 上の目標 $F$ のどこまで利用できるかを求めます。$y$ を $\alpha x$ と残りに分けると、$B$ と $F$ を使う証人構成が得られます。

<a id="def-atx9-probe-transfer"></a>

<!-- formal-statement-start -->
> **定義（準同型によるプローブ移送）**
>
> 共通sector・床を持つ準同型 $\alpha:X\to Y$、床以上の $B$（$X$ 上）、$F$（$Y$ 上）に対して、同じsectorの証人 $x\in X$ による移送 $C$ を

$$
C(y):\quad \exists x,\ B(x),\ F(y-\alpha x)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx9-probe-transfer -->
**定義の確認**。先の剰余写像なら $(x,y-\alpha x)$ から $y=(y-\alpha x)+\alpha x$ を復元でき、結合写像は単射です。全変数のsectorは同じで、両出力は準同型なので[複合プローブ](#def-atx9-compound-probe)の条件を満たします。恒等写像なら最大下界の構成になります。
<!-- definition-example-end -->

<a id="prop-atx9-probe-transfer-maximal"></a>

<!-- formal-statement-start -->
> **命題（移送の最大性と長さ）**
>
> 移送 $C$ は床以上で、$G\le F$ かつ $\alpha^*G\le B$ を満たす床以上のプローブ $G$ のうち最大である。また

$$
\alpha^*C=B\wedge\alpha^*F,
$$

$$
\ell(C)=\ell(F)-D(\alpha^*F\mid B).
$$
<!-- formal-statement-end -->

### 証明の見取り図

証人の読み出しを像側から元の群に戻すと最大下界になります。長さは自由portと零portで別々に計算します。

<!-- proof-start -->
### 証明

証人から床での $x,y-\alpha x$ が供給され、局所計算で $y$ が供給されるので $C$ は床以上です。$F(y)$ の供給からは $x=0$ を選んで $C(y)$ を供給できます。従って $C\le F$。

床でtapされた $z\in X$ に対する $\alpha^*C$ の証人条件は $B(x),F(\alpha(z-x))$ です。$B(x)$ は床を供給するので $z-x$ も床で計算できます。このとき第二条件は $(\alpha^*F)(z-x)$ と同値です。

逆に最大下界の証人は $B(x),(\alpha^*F)(z-x)$ を与えるので $C(\alpha z)$ を供給します。[証人の推論則](#prop-atx9-witness-rules)で両方向を元のcontextへ戻せば第一の等式が成立します。特に $\alpha^*C\le B$ です。

$G\le F$ かつ $\alpha^*G\le B$ なら、$C(y)$ の証人から $G(\alpha x),G(y-\alpha x)$ を供給できます。[加算則](../ATX7/index.md#prop-atx7-supplied-reading-addition)から $G(y)$ を供給し、[cut rule](../ATX7/index.md#lem-atx7-reading-cut) で戻すと $G\le C$。これで最大性が示されました。

自由portでは $y=z+\alpha x$ と置換します。同じsectorの三角変換なので[錐値の不変性](../ATX6/index.md#lem-atx6-reindex)と[錐値の加法性](../ATX6/index.md#prop-atx6-existence)から $\Pi(C)=\Pi(B)+\Pi(F)$ です。

零portでは $B(x),F(-\alpha x)$ が残ります。[プローブの符号操作](../ATX7/index.md#def-atx7-probe) と補助変数の符号反転による [三角変換不変性](../ATX6/index.md#lem-atx6-reindex) で $F(\alpha x)$ にできます。

$B$ が床を供給するので、床tapの基準値が0であることと [読み出し増分](../ATX7/index.md#def-atx7-reading-increment) の定義から、床を挿入しても錐値は変わりません。よって

$$
s(C)=\Pi(B\vee\alpha^*F)
$$

$$
=\Pi(B)+s(F)+D(\alpha^*F\mid B).
$$

第二式では [有向欠損の定義](../ATX8/index.md#def-atx8-probe-joint-defect) により $D(\alpha^*F\mid B)=\Pi(B\vee\alpha^*F)-\Pi(B)-s(\alpha^*F)$、また $s(\alpha^*F)=s(F)$ であることを使いました。自由portの値から引くと

$$
\ell(C)=\Pi(F)-s(F)-D(\alpha^*F\mid B).
$$
<!-- proof-end -->

<a id="lem-atx9-probe-pull-interval"></a>

<!-- formal-statement-start -->
> **補題（引き戻しの区間同型）**
>
> 床以上の $F_0\le F_1$ に対して

$$
\ell(\alpha^*F_1)-\ell(\alpha^*F_0)
=\ell(F_1)-\ell(F_0)
$$

> ならば、引き戻しは区間 $[F_0,F_1]$ から $[\alpha^*F_0,\alpha^*F_1]$ への格子同型であり、長さ差と有向欠損を保つ。
<!-- formal-statement-end -->

### 証明の見取り図

端点間の増加に損失がなければ、途中の非負の損失も全て0です。移送で全射性を示します。

<!-- proof-start -->
### 証明

任意の $F_0\le U\le V\le F_1$ で区間を三つに分けます。[引き戻しの欠損評価](#prop-atx9-probe-pull-contraction)により各長さ増加は減少するか不変です。三つの損失の和は仮定で0なので各損失は0です。従って任意の中間比較で長さ差が保たれます。任意の二元の結合も区間内にあり、引き戻しは結合を保つので有向欠損も保たれます。[供給による順序と距離](../ATX8/index.md#prop-atx8-probe-order-metric) により欠損0で比較できるため順序を反映し、特に単射です。

対象区間の $B$ に対し [移送の最大性](#prop-atx9-probe-transfer-maximal) を上界 $F_1$ に適用します。$F_0$ は条件 $\alpha^*F_0\le B$ を満たすので $F_0\le C\le F_1$。

さらに $\alpha^*C=B\wedge\alpha^*F_1=B$ です。全射な順序同型は最小上界・最大下界を保つので格子同型です。
<!-- proof-end -->

例えば全射 $\alpha$ では scalar温度の二tapの間の区間は、引き戻しによってその像区間と同型になります。次講では群を固定したままsectorを分割します。

## 演習

<a id="ex-atx9-a01"></a>

### ATX9-A01

- Level: A

**問題**

$X=\mathbb Z/5\mathbb Z$ で $(x,y)\mapsto(y,x-y)$ が複合プローブの単射条件を満たすことを示してください。

<!-- solution-start -->
**詳細解答**

出力を $(u,v)$ とすると $y=u,x=v+u$ が唯一の逆です。各成分は群の加減算なので準同型です。同じsectorなら型条件も成立し、[複合プローブ](#def-atx9-compound-probe)を作れます。
<!-- solution-end -->

<a id="ex-atx9-a02"></a>

### ATX9-A02

- Level: A

**問題**

$\ell(F)=3,\ell(G)=5,\ell(F\vee G)=7$ のとき最大下界の長さと距離を求めてください。

<!-- solution-start -->
**詳細解答**

[長さの等式](#prop-atx9-probe-modular-lattice)から

$$
\ell(F\wedge G)=3+5-7=1.
$$

[有向欠損](../ATX8/index.md#def-atx8-probe-joint-defect) は

$$
D(G\mid F)=7-3=4,\qquad D(F\mid G)=7-5=2
$$

なので、[距離](../ATX8/index.md#prop-atx8-probe-order-metric) は $6$ です。最大下界との差 $7-1=6$ とも一致します。
<!-- solution-end -->

<a id="ex-atx9-a03"></a>

### ATX9-A03

- Level: A

**問題**

$X=\mathbb Z/12\mathbb Z$ から $Y=\mathbb Z/4\mathbb Z$ への剰余写像で、$I=[\pi/3,2\pi/3]$、床温度1、目標温度5の引き戻しの容量を求めてください。

<!-- solution-start -->
**詳細解答**

像は4元、核は $0,4,8$ の3元で $12=4\cdot3$ です。床の記録は全12元を区別し、温度5で追加するのは4元の像だけです。$W_I(e)=1/2$ なので容量は $(5-1)\ln4/2=2\ln4$。$Y$ 上の容量と一致します。
<!-- solution-end -->

<a id="ex-atx9-a04"></a>

### ATX9-A04

- Level: A

**問題**

恒等準同型での移送が最大下界と一致することを、証人表示で確認してください。

<!-- solution-start -->
**詳細解答**

$\alpha x=x$ なので [移送](#def-atx9-probe-transfer) は $\exists x,\ B(x),F(y-x)$ となり、[最大下界](#prop-atx9-probe-modular-lattice)の式と同じです。[有向欠損の定義](../ATX8/index.md#def-atx8-probe-joint-defect) により、$\ell(F)-D(F\mid B)=\ell(F)+\ell(B)-\ell(F\vee B)$ となり、長さも一致します。
<!-- solution-end -->

<a id="ex-atx9-b01"></a>

### ATX9-B01

- Level: B

**問題**

$U\le V$ で $\ell(V)-\ell(U)=4$、固定した $A$ との結合の長さ増加が1であるとき、最大下界の増加を求め、負にならない理由を示してください。

<!-- solution-start -->
**詳細解答**

[長さの等式](#prop-atx9-probe-modular-lattice)を $V,A$ と $U,A$ に適用し引きます。二つの増加の和は4なので最大下界の増加は $4-1=3$ です。$U\wedge A\le V\wedge A$ は格子の単調性であり、比較可能な類の長さの単調性により非負です。
<!-- solution-end -->

<a id="ex-atx9-b02"></a>

### ATX9-B02

- Level: B

**問題**

$\alpha:X\to Y$ が零写像であるとき、任意の床以上の $F$ に対して $\alpha^*F$ が床と同値であることを示し、$B$ からの移送を求めてください。

<!-- solution-start -->
**詳細解答**

[床付き引き戻し](#def-atx9-probe-pull)の第二読み出しは $F(0)$ で、定数読み出しは供給されます。床だけで全体を供給し、逆に全体は床を含むので同値です。$T_a\le B$ から $\alpha^*F\le B$。従って $F$ 自身が最大性の条件を満たすので [移送の最大性](#prop-atx9-probe-transfer-maximal) より $C=F$。長さ公式でも欠損0です。
<!-- solution-end -->

<a id="ex-atx9-b03"></a>

### ATX9-B03

- Level: B

**問題**

区間の端点の長さ増加が6で引き戻し後も6であるとします。途中の二つの元で分けた三増加が $2,1,3$ なら、引き戻し後の三増加を決定してください。

<!-- solution-start -->
**詳細解答**

[欠損評価](#prop-atx9-probe-pull-contraction)から引き戻し後の増加を $p,q,r$ とすると

$$
0\le p\le2,\quad 0\le q\le1,\quad 0\le r\le3.
$$

また $p+q+r=6$ です。非負な損失の和は

$$
(2-p)+(1-q)+(3-r)=0
$$

なので全て0です。従って $p=2,q=1,r=3$ です。端点の等式が区間全体を制御する理由です。
<!-- solution-end -->

<a id="ex-atx9-c01"></a>

### ATX9-C01

- Level: C

**問題**

$X=\mathbb Z/6\mathbb Z$、$Y=\mathbb Z/3\mathbb Z$、剰余準同型 $\alpha$ とし、床温度0、目標 $F=T_{4e}$、$B=\alpha^*T_{2e}$ とします。$I=[\pi/3,2\pi/3]$ のとき移送 $C$ とその長さ、元の群に戻した類を求めてください。

<!-- solution-start -->
**詳細解答**

全射なので、$Y$ 上の温度4のtapの容量と、その $X$ 上への引き戻しの容量はともに $2\ln3$ です。$X$ 上の温度4の単一tapそのものの容量 $2\ln6$ とは区別します。

[区間同型](#lem-atx9-probe-pull-interval)が適用でき、$B$ は温度2のtapの像です。引き戻しは順序を保つので $B\le\alpha^*F$。従って欠損は両容量の差

$$
D(\alpha^*F\mid B)=2\ln3-\ln3=\ln3.
$$

[移送の最大性](#prop-atx9-probe-transfer-maximal)により $\ell(C)=2\ln3-\ln3=\ln3$、$\alpha^*C=B\wedge\alpha^*F=B$ です。

$C$ は床と $F$ の間にあるので区間同型の単射性から $C=T_{2e}$。長さの一致だけでは比較不能な類の同一性を示せませんが、ここでは引き戻しが順序を反映するため特定できます。
<!-- solution-end -->

