# TOP4D7 局所平坦埋込み・TOPとDIFF・wild embeddingの反例

4次元多様体の中に円板を置くとき、円板そのものが標準的な形であることと、周囲の4次元空間まで標準的な座標で記述できることは別の問題です。[MORS3の埋め込みの像](../../MORS/MORS3/index.md#prop-mors3-embedded-image) と [MORS4の管状近傍定理](../../MORS/MORS4/index.md#thm-mors4-tubular-neighborhood) は滑らかな埋込みに対してこの周囲の座標を与えました。位相的な円板を扱うには、微分を使わずに同じ問いを立て直す必要があります。

本講では [位相多様体](../../GEO/GEO1/index.md#def-geo1-topological-manifold) の Hausdorff・第二可算条件を保ち、境界を許す場合は内部の点が Euclid 空間の開集合、境界の点が閉半空間の境界上の点を含む相対開集合の座標近傍を持つものとします。TOP は同相写像を使う位相的な範疇、DIFF は微分同相写像を使う滑らかな範疇を表します。微分同相なら同相ですが、その逆は一般には成立しません。

## 1. 円板だけでなく周囲も平らにする

連続単射が部分空間位相を入れた像への同相写像になるとき、位相的埋込みと呼びます。[滑らかな埋め込み](../../GEO/GEO3/index.md#def-geo3-embedding) の条件から、微分が単射であるというはめ込み条件を除いたものです。例えば $x\mapsto(x,|x|)$ は平面内の曲線への位相的埋込みです。逆写像は第一座標への射影です。原点に角があっても、平面全体を

$$
(x,y)\longmapsto(x,y-|x|)
$$

で変形すれば曲線は直線になります。逆写像は $(u,v)\mapsto(u,v+|u|)$ ですから、周囲の変形も同相写像です。微分できることを要求せず、こうした周囲の座標の存在を条件にします。

<a id="def-top4d7-local-flat"></a>

<!-- formal-statement-start -->
> **定義（局所平坦埋込み）**
>
> 境界のない位相 $k$ 次元多様体 $N$ の境界のない位相 $n$ 次元多様体 $M$ への埋込みを $i$ とする。各 $p\in i(N)$ に対し、$M$ の開近傍 $U$ と原点を含む $\mathbb R^n$ の開集合 $V$ の間の同相写像 $h:U\to V$ が存在して

$$
h(p)=0,\qquad
h(U\cap i(N))=V\cap(\mathbb R^k\times\{0\})
$$

> を満たすとき、$i$ を局所平坦という。ただし $0$ は残りの $n-k$ 座標がすべて零であることを表す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-top4d7-local-flat -->
**直接例。** $i:\mathbb R^2\to\mathbb R^4$ を $i(x,y)=(x,y,|x|,0)$ とします。

**定義の確認**：連続で単射であり、像からの逆写像は最初の二座標への射影です。任意の像上の点 $p=i(a,b)$ に対して

$$
h(x,y,z,w)=(x-a,y-b,z-|x|,w)
$$

を取ります。逆写像は $(u,v,s,t)\mapsto(u+a,v+b,s+|u+a|,t)$ で連続です。従って $U=V=\mathbb R^4$ と取れ、$h(p)=0$ です。像の点では第三・第四座標が零になり、逆に第三・第四座標が零なら $z=|x|,w=0$ です。従って像との交わりの等号も成立します。
<!-- definition-example-end -->

局所平坦性の座標では、二つの接方向と二つの横方向が分離されます。以下は4次元の絵そのものではなく座標の対応図です。

~~~text
周囲 U                  座標 V
  U ∩ i(N)      ──h──>  V ∩ (R² × {0})
  U \ i(N)      ──h──>  V \ (R² × {0})
                           (x1,x2 | y1,y2)
                              像では y1=y2=0
~~~

$h$ は周囲の開集合で定義されているので、像の外側も対応します。像だけに座標がある場合には、この二行目を保証できません。

<a id="prop-top4d7-smooth-flat"></a>

<!-- formal-statement-start -->
> **命題（滑らかな埋込みの局所平坦性）**
>
> 境界のない滑らかな多様体間の滑らかな埋込みは、位相的埋込みとして局所平坦である。
<!-- formal-statement-end -->

### 証明の見取り図

滑らかな埋込みの像には、周囲の座標で標準的な部分空間になるという性質があります。その座標の滑らかさを忘れれば求める同相写像になります。

<!-- proof-start -->
### 証明

滑らかな埋込み $i:N^k\to M^n$ を取ります。[埋め込みの像](../../MORS/MORS3/index.md#prop-mors3-embedded-image) を適用すると、像は埋め込まれた部分多様体です。任意の像上の点 $p$ で部分多様体座標 $\phi:U\to V$ を取り、像との交わりが $V\cap(\mathbb R^k\times\{0\})$ になるようにします。$\phi(p)$ の最後の $n-k$ 座標は零なので、$\phi(p)$ を引く平行移動でこの部分空間は保たれます。

$h(q)=\phi(q)-\phi(p)$ とすれば、$h(p)=0$ であり、$h$ は開集合 $V-\phi(p)$ への微分同相、従って同相です。像との交わりも標準部分空間との交わりに一致します。各点で [局所平坦埋込み](#def-top4d7-local-flat) の条件が成立します。
<!-- proof-end -->

逆は、与えられた滑らかな構造に関しては成立しません。先の絶対値のグラフは $x=0$ で第三座標が微分不能です。像も滑らかな2次元部分多様体ではありません。原点を通る三つの片側の直線の方向を

$$
v_1=(1,0,1,0),\qquad v_2=(-1,0,1,0),\qquad v_3=(0,1,0,0)
$$

とします。線形結合 $c_1v_1+c_2v_2+c_3v_3=0$ の第一・第三座標から $c_1-c_2=c_1+c_2=0$、第二座標から $c_3=0$ となり、三つは線形独立です。滑らかな2次元部分多様体なら、その部分多様体座標（[埋め込み部分多様体](../../GEO/GEO3/index.md#def-geo3-embedded-submanifold)）で片側の曲線を微分すると最後の二座標の速度が零になります。座標の逆微分はこの二次元部分空間を接空間へ移すので、三つの片側速度を同時に含むことはできません。これは滑らかな構造を忘れる操作が情報を失う例です。

## 2. 境界のある円板と横方向の標構

$D^k$ は $\mathbb R^k$ の閉単位球、$S^{k-1}=\partial D^k$ はその境界とします。ここで $\partial$ は多様体の境界、$\operatorname{int}$ は多様体の内部を表します。$\mathbb R^k_+$ は最後の座標が非負の半空間です。

次講以降は円板 $D^2$ を境界付き4次元多様体 $W$ に入れ、円周を $\partial W$ に置きます。円板が境界に接するだけでなく、半空間の中へ標準的に入っていることを指定します。

二次元の座標は必要に応じて複素数と同一視し、$e^{i\theta}=\cos\theta+i\sin\theta$ と書きます（指数中の $i$ は虚数単位で、埋込み写像 $i$ とは別です）。

<a id="def-top4d7-relative-flat-disk"></a>

<!-- formal-statement-start -->
> **定義（境界付き局所平坦円板）**
>
> 位相4次元多様体 $W$ への埋込み $i:D^2\to W$ が $i^{-1}(\partial W)=S^1$ を満たすとする。円板の内部で [局所平坦埋込み](#def-top4d7-local-flat) の座標を持ち、各 $p\in i(S^1)$ で、周囲の相対開近傍 $U$ から原点を含む $\mathbb R^2_+\times\mathbb R^2$ の相対開集合 $V$ への同相写像 $h$ が存在して

$$
h(p)=0,\qquad
h(U\cap i(D^2))=V\cap(\mathbb R^2_+\times\{0\}),
$$

$$
h(U\cap\partial W)=V\cap(\partial\mathbb R^2_+\times\mathbb R^2)
$$

> となるとき、境界付き局所平坦円板という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-top4d7-relative-flat-disk -->
**直接例。** $W=D^2\times\mathbb R^2$ とし、$i(x)=(x,0)$ とします。

**定義の確認**：射影が連続な逆写像を与える埋込みです。$W$ の境界は $S^1\times\mathbb R^2$ なのでその逆像は $S^1$ です。内部では平行移動が座標模型を与えます。境界の点 $x_0=e^{i\theta_0}$ の近くでは、円周に沿う角度差を $t$、境界から内側への半径の減少量を $s=1-|x|$ とします。$0<\varepsilon<1$ として

$$
x=(1-s)e^{i(\theta_0+t)},\qquad |t|<\varepsilon,\quad 0\le s<\varepsilon
$$

の範囲を選ぶと、半径は正で、角度区間の長さは $2\pi$ 未満なので $t$ は一意です。この範囲の $x$ と任意の横方向 $y=(y_1,y_2)\in\mathbb R^2$ の組を近傍 $U$ とし、座標像を

$$
V=(-\varepsilon,\varepsilon)\times[0,\varepsilon)\times\mathbb R^2
$$

とします。いずれも対応する周囲の空間の相対開集合です。

$$
h(x,y)=(t,s,y_1,y_2)
$$

は逆写像

$$
(t,s,y_1,y_2)\longmapsto ((1-s)e^{i(\theta_0+t)},(y_1,y_2))
$$

を持つ同相写像です。角度差はこの開いた円弧上で連続に選べ、半径も連続なので、両方向の連続性が成立します。

円板の像は $y=0$、周囲の境界は $s=0$、点 $(x_0,0)$ は原点になるので三つの等式が成立します。
<!-- definition-example-end -->

境界の座標は次のように読みます。$t$ は円周に沿う方向、$s$ は円板の内部へ向かう方向、$y_1,y_2$ は円板の外へ離れる方向です。$s=0$ の3次元空間内でも $y_1,y_2$ を動かせます。後で円板の境界の周りに中実トーラスを考えるときにこの区別が働きます。

各点で横方向の二座標が取れることと、一枚の円板全体でその方向が揃うことも別です。滑らかな範疇では [法束](../../MORS/MORS4/index.md#def-mors4-normal-bundle) と [法束の標構](../../MORS/MORS4/index.md#def-mors4-framing) により横方向の基底を選びました。位相的範疇では微分や法ベクトルを仮定しないので、円板近傍そのものの積表示を指定する方法を用います。

<a id="def-top4d7-top-product-framing"></a>

<!-- formal-statement-start -->
> **定義（円板の位相的積標構）**
>
> 境界付き局所平坦円板 $i:D^2\to W$ に対し、埋込み $F:D^2\times D^2\to W$ が次を満たすとき、円板の位相的積標構と呼ぶ。

$$
F(x,0)=i(x),\qquad
F^{-1}(\partial W)=S^1\times D^2.
$$

> さらに $W$ の開集合 $O$ が存在し、$i(D^2)\subset O\subset F(D^2\times D^2)$ となることを要求する。ここでは積表示の存在と具体的な選択を扱い、標構の同値類による分類は行わない。
<!-- formal-statement-end -->

<!-- definition-example-start: def-top4d7-top-product-framing -->
**直接例。** 先の $W=D^2\times\mathbb R^2$ で $F(x,y)=(x,y)$ とします。

**定義の確認**：これは積部分集合への包含写像で、その逆写像は像上の恒等写像です。$y=0$ で $i(x)$ となり、$F(x,y)\in\partial W$ となるのは $x\in S^1$ のときに限ります。$D^2\times\operatorname{int}D^2$ は $W$ の相対開集合で円板全体を含むので、近傍条件も満たします。
<!-- definition-example-end -->

境界に制限した $F|_{S^1\times D^2}$ は $\partial W$ 内の円周の積近傍です。DIFF では滑らかな法束の標構から [法束の標構と積表示](../../MORS/MORS4/index.md#prop-mors4-framing-product) によって内部の積座標が得られます。境界付きの場合は境界を保つ条件も別途確認します。TOP の定義には微分可能性は含まれていません。また局所平坦性の定義だけから、指定された境界標構が延長できると結論してはいけません。

例えば上の積表示で境界の横座標を $\theta$ に応じて $e^{im\theta}$ 倍することを考えます。これはどの整数 $m$ でも境界上では積標構を変えます。円板全体で横座標の回転だけを使って延長できるかは、後の演習で円周ループの巻き数から判定します。

## 3. 周囲の補空間で局所平坦性を試す

局所平坦性を否定するには、どのような同相座標も存在しないことを示す必要があります。2次元円板を4次元空間に入れる場合、周囲と円板の次元差（余次元）は2です。標準模型の外側に残る横方向は原点を除いた2次元平面です。その周りのループを調べるため [基本群](../../ATOP/ATOP4/index.md#def-atop4-fundamental-group) を使います。道連結とは任意の二点を連続な道で結べることで、この場合は [基本群の基点変更](../../ATOP/ATOP4/index.md#thm-atop4-basepoint-change) により同型類は基点によらないので、基点を省略して $\pi_1(X)$ と書くことがあります。

<a id="prop-top4d7-flat-complement"></a>

<!-- formal-statement-start -->
> **命題（局所平坦な余次元2の補空間）**
>
> 境界のない位相4次元多様体 $M$ に埋め込まれた境界のない2次元多様体の像 $A$ を考える。点 $p\in A$ で局所平坦であると仮定する。その任意の開近傍 $O$ に対して、$p\in U\subset O$ となる開近傍 $U$ があり、$U\setminus A$ は道連結で、その基本群は無限巡回群 $\mathbb Z$ と同型になる。
<!-- formal-statement-end -->

### 証明の見取り図

局所座標を十分小さくして二つの開円板の積にします。像を除いた積から第一成分を縮め、残った第二成分を円周へ縮めます。

<!-- proof-start -->
### 証明

[局所平坦埋込み](#def-top4d7-local-flat) の座標 $h$ を $O$ に制限します。座標像は原点を含む開集合なので、ある $\varepsilon>0$ に対して $B_\varepsilon^2\times B_\varepsilon^2$ を含みます。$B_\varepsilon^2$ は原点中心の開円板です。その逆像を $U$ とすると

$$
U\setminus A\cong B_\varepsilon^2\times(B_\varepsilon^2\setminus\{0\}).
$$

右辺は道連結です（第一成分は直線で、第二成分は原点を避けて半径方向と円弧で結べます）。$a=\varepsilon/2$ と置き、$H_t(x,y)=H((x,y),t)$ は点 $(x,y)$ を固定して時刻 $0\le t\le1$ を動かす連続変形として

$$
H_t(x,y)=\left((1-t)x,\left(1-t+\frac{ta}{\|y\|}\right)y\right)
$$

と定義します。第二成分の長さは $(1-t)\|y\|+ta$ なので正かつ $\varepsilon$ 未満です。従って補空間の中に留まります。$H_0$ は恒等写像、$H_1$ の像は $\{0\}\times S^1_a$ であり、その円周の各点は全時刻で固定されます。これは [強変形レトラクト](../../ATOP/ATOP3/index.md#def-atop3-strong-deformation-retract) の条件を満たします。

[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) と [円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) を適用すると $\pi_1(U\setminus A)\cong\mathbb Z$ を得ます。
<!-- proof-end -->

ここで主張しているのは「十分小さく選んだ座標近傍」の補空間についてです。任意に選んだ開集合の補空間が $\mathbb Z$ になるわけではありません。局所平坦性の反例を作るには、近傍の選び方を変えても消えない障害を探します。

## 4. 結び目の円錐はなぜ平らにできないか

$S^3$ を $\mathbb C^2$ の単位球面とします。すなわち

$$
S^3=\{(z,w):|z|^2+|w|^2=1\}.
$$

ここでは $\mathbb C^2=\mathbb R^4$ とみなし、長さと内積は実 Euclid 空間のものを使います。$K\subset S^3$ が円周の滑らかな埋込みの像であるとき、これを結び目と呼びます。$K$ を半径方向に原点へ縮めてできる集合は円錐です。まず結び目を任意に取り、円錐の原点近くの補空間が結び目の補空間を記憶することを示します。

<a id="prop-top4d7-cone-obstruction"></a>

<!-- formal-statement-start -->
> **命題（結び目の円錐の非局所平坦性判定）**
>
> 円周の滑らかな埋込み $\gamma:S^1\to S^3$ の像を $K$ とする。$D^4\subset\mathbb R^4$ における円錐

$$
C(K)=\{ru:0\le r\le1,\ u\in K\}
$$

> は円板の位相的埋込みの像である。もし $\pi_1(S^3\setminus K)$ が非可換なら、その埋込みは原点で局所平坦ではない。
<!-- formal-statement-end -->

### 証明の見取り図

どの半径の原点中心開球を選んでも、補空間を半径と角度に分けると同じ基本群が得られます。二つの開球の間に局所平坦座標を挟めば、この非可換群の同型写像が可換群を経由することになり矛盾します。

<!-- proof-start -->
### 証明

円板を複素平面内の $D^2$ とみなし、$i(0)=0$、$i(ru)=r\gamma(u)$（$r>0,u\in S^1$）と定めます。原点以外で連続で、$\|i(ru)\|=r$ なので原点でも連続です。像の点の長さが半径を定め、非零なら正規化した方向から $\gamma$ の単射性により $u$ が一意に定まります。従って単射です。コンパクトな円板から Hausdorff 空間への連続単射なので像への同相写像です。

$0<s<1$ とし、原点中心の開球を $B_s^4$ と書きます。補空間には同相写像

$$
B_s^4\setminus C(K)\longrightarrow(0,s)\times(S^3\setminus K),
\qquad q\longmapsto(\|q\|,q/\|q\|)
$$

があります。逆は $(r,u)\mapsto ru$ です。

結び目の補空間は道連結です。滑らかな1次元部分多様体を3次元空間内で局所的に迂回できるためです。例えば [MORS3の埋め込みの像](../../MORS/MORS3/index.md#prop-mors3-embedded-image) の座標で、線分の両側を結ぶ道を横方向の円弧に置き換えられます。道連結な $S^3$ 内で両端を結ぶ道を取り、コンパクトなパラメータ区間を有限個の小区間に分け、各小区間の像を一つの座標球に入れます。結び目と交わる座標球は部分多様体座標で直線を除いた球に選べます。隣接する座標球の交わりは開集合で、結び目は内部を持たないので、交わりの中で結び目の外の接続点を選べます。各球の補空間内の道を連結すれば元の両端を結べます。

$(0,s)$ は任意の内部の半径へ線形に縮められるので、[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) により補空間の基本群は $G=\pi_1(S^3\setminus K)$ と同型です。

$0<a<b<1$ として共通基点 $q_0=r_0u_0$（$0<r_0<a,u_0\notin K$）を取ります。両開球の補空間から角度への射影を $p_a,p_b$ と書くと、包含 $j$ に対して $p_b\circ j=p_a$ です。両射影は半径を $r_0$ に縮めることで基点を保つホモトピー同値になり、[基本群の誘導準同型](../../ATOP/ATOP4/index.md#thm-atop4-induced-homomorphism) により

$$
j_*=(p_b)_*^{-1}(p_a)_*
$$

は同型です。

原点で局所平坦だと仮定します。周囲を $\operatorname{int}D^4$、像を円板の内部の像に限定します。[局所平坦な余次元2の補空間](#prop-top4d7-flat-complement) に $O=B_b^4$ を用いると、基本群が $\mathbb Z$ である補空間を持つ開近傍 $U\subset B_b^4$ が取れます。$U$ は原点の近傍なので、十分小さい $a>0$ に対して $B_a^4\subset U$ です。先ほどの $j_*$ は

$$
\pi_1(B_a^4\setminus C(K),q_0)
\longrightarrow\pi_1(U\setminus C(K),q_0)
\longrightarrow\pi_1(B_b^4\setminus C(K),q_0)
$$

と分解します。左端の群を角度射影により $G$ と同一視します。中央の群は可換なので、任意の $g,h\in G$ の交換子

$$
[g,h]=ghg^{-1}h^{-1}
$$

は中央へ送る段階で単位元になります。合成が単射であることから交換子自体が単位元でなければなりません。全ての $g,h$ が可換となり、仮定に反します。
<!-- proof-end -->

### 4.1 三葉結び目で非可換群を実際に得る

円周を $e^{it}$ と書き、次の曲線を取ります。

$$
\gamma(e^{it})=2^{-1/2}(e^{2it},e^{3it}).
$$

これは三葉結び目の一つの表示です。長さは1です。二点の像が一致すると、角度の差 $\delta$ に対して $e^{2i\delta}=e^{3i\delta}=1$ となります。二式を割れば $e^{i\delta}=1$ となるので円周上で同じ点です。角度 $t$ を局所座標とし、合成 $g(t)=\gamma(e^{it})$ を $t$ で微分すると

$$
g'(t)=\frac{dg}{dt}(t)=2^{-1/2}(2i e^{2it},3i e^{3it}),
$$

$$
\|g'(t)\|^2=\frac{4+9}{2}>0.
$$

一次元の接方向の微分が非零なので [はめ込み](../../GEO/GEO3/index.md#def-geo3-immersion-submersion) です。コンパクト性と [固有な単射はめ込みは埋め込み](../../MORS/MORS3/index.md#prop-mors3-proper-injective-immersion) から滑らかな埋込みです。

補空間を二つの中実トーラス側から調べます。中実トーラスとは $S^1\times D^2$ のことです。$s=|z|^2$ とすると、$0<s<1$ の範囲では

$$
(z,w)=(\sqrt s\,e^{i\alpha},\sqrt{1-s}\,e^{i\beta}).
$$

結び目は $s=1/2$ にあり、角度の組は $(\alpha,\beta)=(2t,3t)$ です。角度空間は二つの円周の積 [トーラス](../../GEO/GEO1/index.md#def-geo1-torus) $T^2$ です。この積の座標を

$$
(\alpha,\beta)=(2t+u,3t+u)
$$

に変えます。逆は $t=\beta-\alpha,\ u=3\alpha-2\beta$ で、すべての係数が整数なので $2\pi$ を法とする角度にも矛盾なく適用できます。結び目の角度部分は $u=0$（$2\pi$ を法とする等式）です。これを除いた角度空間 $A$ は $S^1\times(0,2\pi)$ と同相で、$t$ 方向を一周するループに縮められます。

<a id="prop-top4d7-trefoil-group"></a>

<!-- formal-statement-start -->
> **命題（三葉結び目の補空間の基本群）**
>
> $K=\{2^{-1/2}(e^{2it},e^{3it}):t\in\mathbb R\}\subset S^3$ の補空間の基本群は

$$
\pi_1(S^3\setminus K)\cong\langle a,b\mid a^3=b^2\rangle
$$

> であり、非可換である。
<!-- formal-statement-end -->

### 証明の見取り図

下側と上側はそれぞれ一つの円周に縮められます。その共通部分を一周すると、片側の円周を三周し、もう片側を二周します。van Kampen 定理でこれらを同一視します。

<!-- proof-start -->
### 証明

上の $s$ と角度空間 $A$ を使い、補空間内に二つの開集合を取ります。

$$
U=\{s<1/2\}\cup\{1/4<s<3/4,\ (\alpha,\beta)\in A\},
$$

$$
V=\{s>1/2\}\cup\{1/4<s<3/4,\ (\alpha,\beta)\in A\}.
$$

二つの集合は補空間を覆います。$s=1/2$ で残る点はすべて $A$ に対応するからです。交わりは $(1/4,3/4)\times A$ で道連結です。

$U$ では時刻 $\lambda\in[0,1]$ に $s$ を $(1-\lambda)s$ に減らします。角度は保ちます。点の式では

$$
(z,w)\longmapsto
\left(\sqrt{1-\lambda}\,z,\
\sqrt{\frac{1-(1-\lambda)s}{1-s}}\,w\right).
$$

分母 $1-s$ は $U$ で正です。$s<1/2$ の点はそこに留まり、それ以外の点は角度が $A$ にあるため $s=1/2$ を横切っても $K$ に触れません。終点は $\{z=0\}$ の円周で、その円周は固定されます。従って強変形レトラクトです。

$V$ では $1-s$ を $(1-\lambda)(1-s)$ に減らし、

$$
(z,w)\longmapsto
\left(\sqrt{\frac{1-(1-\lambda)(1-s)}s}\,z,\
\sqrt{1-\lambda}\,w\right).
$$

$s>0$ なので連続で、$s>1/2$ の点はそこに留まり、それ以外は角度が $A$ なので結び目に触れずに移動します。これは $\{w=0\}$ の円周への強変形レトラクトです。二つの円周はいずれも道連結で、これらの変形で任意の点を円周へ結べるので $U,V$ は道連結です。

共通部分も、$s=1/2,u=\pi$ に二つの区間座標を縮めることで $t$ 方向の円周へ強変形レトラクトされます。[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) と [円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) により、三つの群はいずれも $\mathbb Z$ です。

共通部分の基点を $s=1/2,t=0,u=\pi$ に取り、$s,u$ を固定して角度 $t$ を $0$ から $2\pi$ まで動かすループを生成元とします。各側のレトラクションでそのループは

$$
w=e^{i(3t+\pi)}\quad(U\text{ 側}),\qquad
z=e^{i(2t+\pi)}\quad(V\text{ 側})
$$

となり、正方向にそれぞれ三周、二周します。変形による基点移動後の円周の正方向の生成元をそれぞれ $a,b$ とします。

各側のレトラクションは元の共通基点をその側の円周上の点へ送ります。[基本群の基点変更](../../ATOP/ATOP4/index.md#thm-atop4-basepoint-change) でこの変形の基点移動に沿って同一視します。円周の生成元をその移動先から始める正方向一周としたので、[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) により包含の誘導準同型はそれぞれ $1\mapsto a^3$、$1\mapsto b^2$ です。

[van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) にこの開被覆を適用すると、自由積の二つの生成元に $a^3=b^2$ の関係が加わり、目的の群表示となります。

非可換性は集合 $\{1,2,3\}$ の全単射を合成で掛け合わせる置換群 $S_3$ への写像で確認できます（ここで $S_3$ は球面 $S^3$ とは別の記号です）。

生成元の像を

$$
a\longmapsto(123),\qquad b\longmapsto(12)
$$

と指定します。巡回置換 $(123)$ は $1\mapsto2\mapsto3\mapsto1$、$(12)$ は1と2の交換です。従って両辺の像は

$$
(123)^3=(12)^2=\mathrm{id}
$$

となり、[群の表示からの準同型](../../ATOP/ATOP7/index.md#prop-atop7-presentation-maps) により準同型が定まります。

積は写像の合成として右端の置換から先に適用します。すると

$$
(123)(12)(1)=3,\qquad (12)(123)(1)=1
$$

となります。従って二つの像は可換ではありません。可換群の準同型像は可換なので元の群も非可換です。
<!-- proof-end -->

従って [結び目の円錐の非局所平坦性判定](#prop-top4d7-cone-obstruction) が適用でき、三葉結び目の円錐の頂点は局所平坦ではありません。本講では局所平坦でない埋込みを wild embedding（野生的埋込み）と呼びます。円板の内部で原点を除いた部分は、半径方向と結び目の滑らかな方向を持ちます。円錐のパラメータ表示を $Q(r,t)=rg(t)$ と書くと、$0<r<1$ で一方の変数を固定した偏微分は

$$
\frac{\partial Q}{\partial r}=g(t),\qquad
\frac{\partial Q}{\partial t}=r g'(t)
$$

です。ここで $g'(t)$ は先ほどの一変数の導関数です。実 Euclid 内積を用いると $\|g(t)\|^2=1$ の微分から

$$
0=\frac{d}{dt}\langle g(t),g(t)\rangle
=2\langle g(t),g'(t)\rangle.
$$

両偏微分は直交し、長さはそれぞれ $1$ と $r\sqrt{13/2}>0$ なので線形独立です。従って [はめ込み](../../GEO/GEO3/index.md#def-geo3-immersion-submersion) であり、像への同相性は円錐全体の埋込みの証明で確認済みなので、[滑らかな埋込み](../../GEO/GEO3/index.md#def-geo3-embedding) です。[滑らかな埋込みの局所平坦性](#prop-top4d7-smooth-flat) によりこの部分は局所平坦です。原点では、円板自体の座標は存在しても、周囲の座標だけが存在しなくなります。

## 5. 演習

<a id="ex-top4d7-a1"></a>

### TOP4D7-A1 グラフの座標

- Level: A

連続関数 $f:\mathbb R^2\to\mathbb R^2$ のグラフが $\mathbb R^4$ に局所平坦に埋め込まれることを、逆写像を含む座標で示せ。

<!-- solution-start -->
**詳細解答**

グラフ写像 $i(x)=(x,f(x))$ は連続単射で、第一成分への射影が像からの連続な逆写像です。任意の点 $p=(a,f(a))$ に対して

$$
h(x,y)=(x-a,y-f(x))
$$

と置きます。逆は $(u,v)\mapsto(u+a,v+f(u+a))$ であり両写像は連続です。$h(p)=0$ で、第二成分が零となる条件は $y=f(x)$ と同値です。従って [局所平坦埋込み](#def-top4d7-local-flat) の全条件を満たします。
<!-- solution-end -->

<a id="ex-top4d7-a2"></a>

### TOP4D7-A2 境界の座標

- Level: A

$W=\mathbb R^2_+\times\mathbb R^2$ に半平面 $\mathbb R^2_+$ を $(t,s)\mapsto(t,s,0,0)$ で入れる。$s=0$ の点 $(c,0,0,0)$ の周囲で境界と像を同時に標準形にせよ。

<!-- solution-start -->
**詳細解答**

周囲の境界は $s=0$、像は最後の二座標が零の集合です。$h(t,s,y_1,y_2)=(t-c,s,y_1,y_2)$ は逆を $t$ 方向への $c$ の加算で与える半空間全体の同相写像です。点は原点に移り、境界条件 $s=0$ と像条件 $y=0$ はともに保存されます。[境界付き局所平坦円板](#def-top4d7-relative-flat-disk) の境界の局所模型そのものです。
<!-- solution-end -->

<a id="ex-top4d7-a3"></a>

### TOP4D7-A3 補空間のループ

- Level: A

標準模型 $U=B^2_1\times B^2_1$ から $A=B^2_1\times\{0\}$ を除く。横方向の円周半径を $1/3$ として強変形レトラクトを作り、$\pi_1(U\setminus A)$ を求めよ。

<!-- solution-start -->
**詳細解答**

$(x,y)\in U\setminus A$ では $0<\|y\|<1$ です。[局所平坦な余次元2の補空間](#prop-top4d7-flat-complement) の構成で半径を $1/3$ とすると

$$
H_t(x,y)=((1-t)x,(1-t+t/(3\|y\|))y).
$$

第二成分の長さは $(1-t)\|y\|+t/3$ で、全時刻で0より大きく1より小さいので定義域から出ません。始点は恒等写像、終点は第一成分が零で第二成分の長さが $1/3$ です。その円周の点は固定されます。[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) および [円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) から答えは $\mathbb Z$ です。
<!-- solution-end -->

<a id="ex-top4d7-a4"></a>

### TOP4D7-A4 ねじった積標構

- Level: A

$W=D^2\times\mathbb R^2$ で複素座標を用い、$F(x,y)=(x,e^{i\operatorname{Re} x}y)$ とする。ここで $\operatorname{Re}x$ は複素数 $x$ の実部とする。$F:D^2\times D^2\to W$ が標準円板の位相的積標構であることを示せ。

<!-- solution-start -->
**詳細解答**

回転は $|y|$ を保つので像は $D^2\times D^2$ です。逆は $(x,z)\mapsto(x,e^{-i\operatorname{Re} x}z)$ で両方向とも連続です。$F(x,0)=(x,0)$ であり、境界 $S^1\times\mathbb R^2$ の逆像は $S^1\times D^2$ です。$D^2\times\operatorname{int}D^2$ は $W$ 内の相対開集合で円板を含むので近傍条件も成立します。従って [円板の位相的積標構](#def-top4d7-top-product-framing) です。
<!-- solution-end -->

<a id="ex-top4d7-b1"></a>

### TOP4D7-B1 局所平坦性は同相変形で保存される

- Level: B

境界のない4次元多様体 $M,M'$ と同相写像 $g:M\to M'$ を考える。$A$ が $M$ 内の局所平坦な2次元多様体の像であるとき、$g(A)$ も局所平坦であることを示せ。逆の含意も示せ。

<!-- solution-start -->
**詳細解答**

$g(A)$ の任意の点 $q$ の逆像を $p=g^{-1}(q)$ とします。[局所平坦埋込み](#def-top4d7-local-flat) の座標 $h:U\to V$ を $p$ に対して取ります。$g(U)$ は開で、$h'=h\circ g^{-1}|_{g(U)}$ は逆が $g\circ h^{-1}$ の同相写像です。

$$
h'(q)=0,\qquad
h'(g(U)\cap g(A))=h(U\cap A)=V\cap(\mathbb R^2\times\{0\}).
$$

最初の交わりの等号には $g$ の単射性を使いました。従って局所平坦です。逆向きには同じ議論を同相写像 $g^{-1}$ と像 $g(A)$ に適用します。
<!-- solution-end -->

<a id="ex-top4d7-b2"></a>

### TOP4D7-B2 標準的な結び目の円錐

- Level: B

$K_0=\{(z,0):|z|=1\}\subset S^3$ とする。$S^3\setminus K_0$ の基本群を求め、$C(K_0)$ が原点で局所平坦であることを直接確認せよ。

<!-- solution-start -->
**詳細解答**

補空間では $w\ne0$ です。$0\le t\le1$ に対して

$$
H_t(z,w)=\left((1-t)z,\sqrt{1-(1-t)^2|z|^2}\,\frac{w}{|w|}\right)
$$

と置きます。二成分の長さの二乗の和は1であり、$|z|<1$ から第二成分は非零です。$H_0=(z,w)$、$H_1=(0,w/|w|)$ であり $\{z=0\}$ の円周を固定します。[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) と [円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) により基本群は $\mathbb Z$ です。

円錐は $\{(z,0):|z|\le1\}$ なので、原点中心で半径 $1/2$ の開球を周囲の座標近傍に取ると恒等座標で標準平面との交わりになります。[局所平坦埋込み](#def-top4d7-local-flat) の条件を直接満たします。基本群が可換であることだけを局所平坦性の十分条件として用いたのではありません。
<!-- solution-end -->

<a id="ex-top4d7-b3"></a>

### TOP4D7-B3 補空間の非可換性と近傍の選択

- Level: B

$G=\langle a,b\mid a^3=b^2\rangle$ の元 $aba^{-1}b^{-1}$ が非自明であることを $S_3$ で示せ。さらに三葉結び目の円錐の小さい開球の補空間から大きい開球の補空間への包含が、基本群 $\mathbb Z$ の近傍を経由できない理由を説明せよ。

<!-- solution-start -->
**詳細解答**

$a\mapsto(123),b\mapsto(12)$ は $a^3$ と $b^2$ をともに単位元へ送るので [群の表示からの準同型](../../ATOP/ATOP7/index.md#prop-atop7-presentation-maps) により準同型になります。右端から適用する合成順序で、共役は1と2の像である2と3の交換になります。従って

$$
(123)(12)(123)^{-1}=(23),\qquad
(23)(12)=(132).
$$

後者が $aba^{-1}b^{-1}$ の像です。単位元ではないので元の交換子も非自明です。

[三葉結び目の補空間の基本群](#prop-top4d7-trefoil-group) により円錐の各球補空間の群は $G$ です。[結び目の円錐の非局所平坦性判定](#prop-top4d7-cone-obstruction) の証明で、共通基点を小球の補空間に置くと半径射影は包含と可換であり、両方の角度射影が同型を誘導します。包含の誘導準同型は従って単射です。一方、$\mathbb Z$ を経由する準同型は交換子を単位元へ送るため非自明な交換子を持つ $G$ 上で単射になりません。従ってそのような近傍を二つの球の間に置くことはできません。
<!-- solution-end -->

<a id="ex-top4d7-c1"></a>

### TOP4D7-C1 境界の標構を延長する条件

- Level: C

標準円板 $D^2\times\{0\}\subset W=D^2\times\mathbb R^2$ に対し、境界で $F_\partial(e^{i\theta},y)=(e^{i\theta},e^{im\theta}y)$（$m\in\mathbb Z$）という積表示を指定する。円板全体で横方向を回転する形 $F(x,y)=(x,\rho(x)y)$、$\rho:D^2\to S^1$ 連続、によって延長できる必要十分条件を求めよ。局所平坦性との違いも述べよ。

<!-- solution-start -->
**詳細解答**

回転の形を保つ延長が存在すれば、$y=1$ を代入して境界では $\rho(e^{i\theta})=e^{im\theta}$ でなければなりません。$0\le t\le1$ に対して

$$
H(e^{i\theta},t)=\rho((1-t)e^{i\theta})
$$

と置けば、境界の回転写像と定値写像 $\rho(0)$ の間の自由ホモトピーです。基点を固定して比較するには

$$
\widetilde H(e^{i\theta},t)
=\rho((1-t)e^{i\theta})/\rho(1-t)
$$

とすればよく、$\theta=0$ で常に1です。$t=0$ の分母は $\rho(1)=1$、$t=1$ では分子と分母が等しいので定値1になります。[円周ループの巻き数の定義](../../ATOP/ATOP6/index.md#def-atop6-winding-number) に合わせ、ループの変数を $v=\theta/(2\pi)\in[0,1]$ と置きます。被覆写像 $u\mapsto e^{2\pi i u}$ に対して境界ループ $v\mapsto e^{2\pi i m v}$ の持上げは $u(v)=mv$ です。従って円周ループの巻き数は

$$
u(1)-u(0)=m
$$

であり、定値1の円周ループの巻き数は0です。[円周ループの巻き数の不変性](../../ATOP/ATOP6/index.md#prop-atop6-winding-invariance) より $m=0$ が必要です。

逆に $m=0$ なら $\rho(x)=1$ と取れます。$F(x,y)=(x,y)$ は逆写像を持つ標準包含で、円板を固定し、周囲の境界の逆像は $S^1\times D^2$ です。相対開集合 $D^2\times\operatorname{int}D^2$ が円板を含みます。従って [円板の位相的積標構](#def-top4d7-top-product-framing) の条件を満たし、指定された境界写像へ制限されます。

結論は $m=0$ のとき、かつそのときに限り、指定した回転の形で延長できるというものです。ここで円板そのものはすべての $m$ に対して [境界付き局所平坦円板](#def-top4d7-relative-flat-disk) です。局所平坦性は点ごとの周囲の座標の存在であり、特定の境界座標の延長可能性とは異なります。回転以外の一般のTOPの積表示の分類はこの計算からは結論しません。
<!-- solution-end -->

## 6. 次の問い

滑らかな埋込みなら局所平坦ですが、位相的埋込みだけでは局所平坦性は保証されません。さらに円板の局所模型と、円板全体や境界の積標構は別々に調べる必要があります。次講では、まず円板に自己交叉を許した場合を考え、交点を解消するための円板が4次元ではなぜ新しい問題を生むのかを調べます。
