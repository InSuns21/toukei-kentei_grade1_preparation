# ATOP38 Alexander双対性

球面上に赤道を描くと、赤道を取り除いた空間は北半球と南半球に分かれます。球面から一点を除いた場合には、残りは平面と同相で、一つの成分しかありません。この違いを、除いた集合そのもののコホモロジーから説明できるでしょうか。

[ATOP36のPoincaré双対性](../ATOP36/index.md#thm-atop36-poincare-duality) は開多様体にも適用できます。そこで球面の補集合を開多様体として扱い、コンパクト支持コホモロジーを計算します。[ATOP37](../ATOP37/index.md) では境界の近くの細い帯を使いましたが、今回は除く集合が多様体とは限らず、帯の存在も仮定できません。

直接の前提は [ATOP36](../ATOP36/index.md)、[ATOP37](../ATOP37/index.md) です。$n\ge1$ とし、単位球面 $S^n\subset\mathbb R^{n+1}$ に標準の向きを固定します。

係数は $R=\mathbb Z$ または $\mathbb F_2$ とし、群の係数は省略することがあります。

$K$ は球面の非空な真部分コンパクト集合、$U=S^n\setminus K$ とします。球面は Hausdorff なので $K$ は閉集合、$U$ は非空な開集合です。

開部分空間 $U$ は Hausdorff、第二可算、境界のない $n$ 次元多様体で、球面の向きを制限できます。

## 1. 細くなる近傍に残る情報

$K$ を含む開集合 $N$ を近傍として選びます。ここで $H^p$ は [特異コホモロジー群](../ATOP28/index.md#def-atop28-cohomology)、上付きの $p$ は非負の次数です。

近傍が縮むと、[特異コホモロジーの誘導準同型](../ATOP28/index.md#thm-atop28-pullback) により包含 $j:N'\hookrightarrow N$ から引戻し

$$
j^*:H^p(N)\to H^p(N')
$$

が得られます。この写像を制限と呼び、$a\in H^p(N)$ に対して $a|_{N'}=j^*a$ と書きます。二つの近傍の共通部分も近傍ですから、両方をさらに縮めた先で一致するか比較できます。

![球面を赤道で切った二つの開半球と、赤道を囲む二重の環状近傍](assets/equator-neighborhoods.svg)

左は赤道 $K$ を横から見た球面の模式図です。黒い線は赤道、上下の内部はそれぞれ開半球 $U_+,U_-$ を表します。

右は赤道上にない点からの立体射影による平面模型で、黒い円が $K$、破線二本の間が $N_1$、点線二本の間が $N_2$ です。小さい環状領域 $N_2\subset N_1$ への制限を考えます。[図を拡大](assets/equator-neighborhoods.svg)できます。

このようなすべての近傍での情報をまとめると、境界の形に制約のないコンパクト集合にも適用できるコホモロジーが得られます。ここでは球面内のコンパクト集合に対する近傍による表示を採用します。前講までに使った [コンパクト支持コホモロジーの直極限](../ATOP36/index.md#def-atop36-compact-cohomology) と同様、共通の段階へ移して比較する操作です。ただし今回は近傍を縮める向きであり、$N\preceq N'$ は $N'\subset N$ を意味します。

<a id="def-atop38-neighborhood-cohomology"></a>

<!-- formal-statement-start -->
> **定義（近傍によるČechコホモロジー）**
>
> 球面内のコンパクト集合 $K$ と整数 $p\ge0$、係数 $R=\mathbb Z$ または $\mathbb F_2$ に対し、開近傍 $N$ を逆包含で順序付け、制限写像を用いて

$$
\check H^p(K;R)=\varinjlim_{N\supset K} H^p(N;R)
$$

> とする。元は組 $(N,a)$ の同値類であり、$a\in H^p(N;R)$ とする。二つの組が同値であるとは、両近傍に含まれるある開近傍への制限が一致することをいう。和は共通の近傍に制限して加える。
<!-- formal-statement-end -->

同値性の推移律も確認できます。$(N,a)$ と $(N',a')$ が $W$ で一致し、$(N',a')$ と $(N'',a'')$ が $V$ で一致するなら、$W\cap V$ への制限で三者が一致します。

反射律と対称律は制限の恒等性と等号の対称性から従います。和の代表を変えても、二つの等号が成立する近傍の共通部分で和が一致するので、和は代表の選択に依存しません。

零元は任意の近傍上の零類で代表でき、$(N,a)$ が零元を表すのはある開近傍 $W\subset N$ で $a|_W=0$ となるときです。

<!-- definition-example-start: def-atop38-neighborhood-cohomology -->
**定義の確認**：$S^2$ の赤道を $K$ とし、座標を $(x,y,z)$ とします。$0<\epsilon<1$ に対して $N_\epsilon=\{|z|<\epsilon\}\cap S^2$ を取ります。$x^2+y^2=1-z^2>0$ なので

$$
(x,y,z)\mapsto
\left(\frac{x}{\sqrt{1-z^2}},\frac{y}{\sqrt{1-z^2}},0\right)
$$

で赤道への写像が定まります。この写像が近傍のコホモロジーを赤道のものに置き換える根拠となるよう、[強変形レトラクト](../ATOP3/index.md#def-atop3-strong-deformation-retract) の条件を確認します。

変形時刻を $t\in[0,1]$ とし、高さを $z_t=(1-t)z$、水平座標の倍率を $\lambda_t=\sqrt{(1-z_t^2)/(1-z^2)}$ とします。添字 $t$ は時刻であり微分ではありません。連続写像

$$
F((x,y,z),t)=(\lambda_t x,\lambda_t y,z_t)
$$

は分母が正で、各座標が $(x,y,z,t)$ の連続関数です。また

$$
\lambda_t^2(x^2+y^2)+z_t^2
=1-z_t^2+z_t^2=1
$$

かつ $|z_t|\le |z|<\epsilon$ です。従って変形の全時刻で値は $N_\epsilon$ に入ります。

$t=0$ では $\lambda_0=1$ で恒等写像、$t=1$ では上の赤道への写像となり、$z=0$ の点は全時刻で固定されます。

終時刻の写像は連続で赤道を固定するのでレトラクションでもあります。従って赤道は各 $N_\epsilon$ の強変形レトラクトです。

任意の開近傍はある $N_\epsilon$ を含みます。実際、その閉補集合が空でなければコンパクトで赤道と交わらず、連続関数 $|z|$ の正の最小値を持ちます。この最小値より小さい $\epsilon$ を取ります。

[特異コホモロジーのホモトピー不変性](../ATOP28/index.md#thm-atop28-homotopy) から赤道からの包含 $i_\epsilon:K\hookrightarrow N_\epsilon$ の引戻し $i_\epsilon^*$ は同型です。

円周の胞体境界は零なので [胞体ホモロジー定理](../ATOP22/index.md#thm-atop22-cellular-comparison) と [コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) により $H^1(K;R)=R$ です。

$0<\delta<\epsilon$ に対する包含 $j:N_\delta\hookrightarrow N_\epsilon$ は $j\circ i_\delta=i_\epsilon$ を満たすため、

$$
i_\delta^*\circ j^*=i_\epsilon^*
$$

です。よって赤道の群で同一視すれば制限写像は恒等になります。従って $\check H^1(K;R)=R$ となります。
<!-- definition-example-end -->

この近傍による表示は、コンパクト集合の定数係数の [Čechコホモロジー](#def-atop38-neighborhood-cohomology) の標準的な表示です。一般の空間に対する開被覆とその神経を用いた構成との比較は本講の対象外とします。参考：A. Hatcher, [Algebraic Topology, §3.3](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html), Corollary 3.45 の直後の解説。

## 2. 特異コホモロジーとの比較

近傍から $K$ への制限は同値な組に対して同じ値を取るので、写像

$$
\rho:\check H^p(K;R)\longrightarrow H^p(K;R)
$$

が定まります。どんな集合でも同型になると仮定することはできません。小さくなる近傍の中で $K$ に向かって連続的に写せることが、比較に必要です。

各点の小さい近傍が、少し大きい近傍の中で一点に縮められるという性質を考えます。[ホモトピー](../ATOP2/index.md#def-atop2-homotopy) の終域は大きい近傍ですから、小さい近傍自体が [可縮](../ATOP3/index.md#def-atop3-contractible) であることまでは要求しません。

<a id="def-atop38-local-contractibility"></a>

<!-- formal-statement-start -->
> **定義（局所可縮性）**
>
> 空間 $X$ が局所可縮であるとは、各 $x\in X$ とその各開近傍 $V$ に対して、$x$ を含む開集合 $W\subset V$ が存在し、包含 $W\to V$ が定値写像とホモトピックであることをいう。
<!-- formal-statement-end -->

例えば球面では、点の任意の開近傍内に座標写像で開球へ写る近傍を選べます。座標内で線分に沿って中心へ縮め、逆写像で戻せば包含を定値写像へ変形できます。

一般に同相 $f:X\to Y$ では $y=f(x)$ の開近傍 $V$ を $f^{-1}(V)$ に戻して条件を適用します。

得られた近傍 $W$ とホモトピー $h$ は、$f(W)$ と次のホモトピーに移ります。

$$
(y',t)\mapsto f(h(f^{-1}(y'),t)).
$$

よって局所可縮性は同相で保存されます。

<!-- definition-example-start: def-atop38-local-contractibility -->
**定義の確認**：閉区間 $I=[0,1]$ の点 $x$ と相対開近傍 $V$ を取ります。ある $\epsilon>0$ で $W=I\cap(x-\epsilon,x+\epsilon)\subset V$ です。$h(y,t)=(1-t)y+tx$ は区間 $W$ の凸性から $W$ 内に留まります。$h(y,0)=y$、$h(y,1)=x$ であり連続なので、端点でも要求を満たします。
<!-- definition-example-end -->

次のレトラクションの存在を外部文献から引用します。Euclid空間の局所可縮なコンパクト部分集合には、それを含む開近傍からのレトラクションが存在します（近傍レトラクト定理、Hatcher, [Algebraic Topology, Appendix, Theorem A.7](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html)）。[レトラクション](../ATOP3/index.md#def-atop3-retraction) は $K$ の各点を固定する連続写像です。球面内の $K$ に適用すると、$\mathbb R^{n+1}$ の開近傍で得た写像を球面との共通部分へ制限できます。なお、近傍が滑らかな管状近傍であることや埋込みが局所平坦であることは必要ありません。

<a id="thm-atop38-neighborhood-comparison"></a>

<!-- formal-statement-start -->
> **定理（近傍コホモロジーと特異コホモロジーの比較）**
>
> 球面内の非空な真部分コンパクト集合 $K$ がある開近傍 $O$ のレトラクトなら、任意の $p\ge0$ について制限写像

$$
\rho:\check H^p(K;R)\longrightarrow H^p(K;R)
$$

> は同型である。特に $K$ が局所可縮なら、この結論が成り立つ。
<!-- formal-statement-end -->

見取り図：レトラクションで $K$ のコホモロジー類を近傍へ延ばせば全射になります。単射を示すには、元の近傍内で、十分小さい近傍の包含とレトラクションとをホモトピーで結ぶ必要があります。

<!-- proof-start -->
### 証明

$r:O\to K$ をレトラクション、$i:K\to O$ を包含とします。$ri=1_K$ なので [特異コホモロジーの誘導準同型](../ATOP28/index.md#thm-atop28-pullback) により $i^*r^*=1$ です。

従って $b\in H^p(K)$ は組 $(O,r^*b)$ の制限として得られ、$\rho$ は全射です。

単射について、$(N,a)$ が $K$ へ制限して零になるとします。球面上で $K$ の十分細い距離近傍を選び、その近傍が $N\cap O$ に含まれるようにします。これは $K$ と閉補集合との距離が正（補集合が空なら制約なし）であることによります。距離とノルムは球面を含む Euclid 空間のものです。

さらに $x$ が $K$ に近いとき $\|x-r(x)\|$ も一様に小さくできます。

そうでないとすると $K$ へ距離が零に近付く点列 $x_j\in O$ で、この差が正の下限を持ちます。

球面のコンパクト性で部分列が収束し、$K$ が閉で点列と $K$ の距離が零に近付くので極限 $k$ は $K$ に属します。

収束する部分列を改めて $x_j$ と書けば $r(x_j)\to r(k)=k$ となります。従って

$$
\|x_j-r(x_j)\|\le \|x_j-k\|+\|r(x_j)-k\|\to0
$$

となり矛盾です。

$K$ と $S^n\setminus N$ の距離が正であることを利用し、小さな開近傍 $W\subset N\cap O$ で、$\|x-r(x)\|<1/2$ かつその2倍がこの距離より小さくなるよう選びます（$N=S^n$ なら後者は不要です）。$x\in W$ に対し

$$
v_t=(1-t)r(x)+tx,\qquad
h(x,t)=\frac{v_t}{\|v_t\|}
$$

と置きます。$\|v_t-r(x)\|\le\|x-r(x)\|<1/2$ なので $v_t\ne0$ です。また逆三角不等式で

$$
\begin{gathered}
\|h(x,t)-r(x)\|\\
\le |1-\|v_t\||+\|v_t-r(x)\|\\
\le 2\|x-r(x)\|.
\end{gathered}
$$

よって $h(x,t)$ は $N$ 内に留まります。これは $r|_W$ を $K\hookrightarrow N$ と合成した写像と包含 $W\hookrightarrow N$ を結ぶホモトピーです。

時刻0では $r(x)$、時刻1では $x$ となり、正規化の分母が零にならないので $(x,t)$ に関して連続です。

[特異コホモロジーのホモトピー不変性](../ATOP28/index.md#thm-atop28-homotopy) により

$$
a|_W=(r|_W)^*(a|_K)=0.
$$

従って $(N,a)$ は直極限の零元です。局所可縮な場合の主張は上記の近傍レトラクト定理から従います。
<!-- proof-end -->

この比較は、任意の位相的な埋込みで得られる球面や閉球にも適用できます。埋込み像の近傍が見慣れた形であることを仮定しない点が重要です。

## 3. 補集合の相対群

開集合 $U=S^n\setminus K$ の [コンパクト支持コホモロジー](../ATOP36/index.md#def-atop36-compact-cohomology) は $U$ 内のコンパクト集合 $L$ に対する $H^q(U,U\setminus L)$ の直極限でした。

$L=S^n\setminus N$ と置けば、開近傍 $N\supset K$ とコンパクトな $L\subset U$ が一対一に対応します。$N$ を縮めることは $L$ を大きくすることです。

<a id="thm-atop38-support-relative"></a>

<!-- formal-statement-start -->
> **定理（補集合の支持と近傍の相対群）**
>
> $K$ を球面の非空な真部分コンパクト集合、$U=S^n\setminus K$ とすると、自然な同型

$$
H_c^q(U;R)\cong
\varinjlim_{N\supset K}H^q(S^n,N;R)
$$

> が成り立つ。さらに完全列

$$
\begin{gathered}
\cdots\to H_c^q(U;R)\to H^q(S^n;R)\\
\to\check H^q(K;R)\to H_c^{q+1}(U;R)
\to\cdots
\end{gathered}
$$

> が得られる。最初の写像は支持を保ったまま球面全体へ延長する写像である。
<!-- formal-statement-end -->

見取り図：[相対コホモロジー](../ATOP28/index.md#def-atop28-relative-cohomology) では $N$ 内の鎖を零とみなします。$K$ は $N$ の内部に入っているので [切除定理](../ATOP19/index.md#thm-atop19-excision) を使え、残りは $(U,U\setminus L)$ になります。

各近傍の [対のコホモロジー長完全列](../ATOP28/index.md#thm-atop28-relative-exact) を縮小の向きにそろえ、直極限で完全性を保ちます。

<!-- proof-start -->
### 証明

$N$ は開集合で $K=\overline K\subset N$ です。[切除定理](../ATOP19/index.md#thm-atop19-excision) を対 $(S^n,N)$ と除く集合 $K$ に適用すると、包含 $(U,N\setminus K)\to(S^n,N)$ は整数係数の相対ホモロジー同型を誘導します。

双方の相対整数鎖群は、特異単体の自由群を部分集合に対応する自由群で割ったものです。従って自由アーベル群の鎖複体であり、[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) の自然な短完全列の両端は同型になります。

短完全列の中央の写像も同型となります。実際、中央の核に入る元は右端で零なので左端から来ており、左端の単射性で零となります。

中央の任意の目標元は右端の全射性と可換性によって右端の像を合わせられ、残った差は左端からの像なので左端の全射性で持ち上がります。従って

$$
H^q(S^n,N;R)\xrightarrow{\cong}
H^q(U,U\setminus L;R)
$$

を得ます。$N\setminus K=U\setminus L$ を使いました。すべて包含による誘導写像なので、$N'\subset N$ への制限と可換です。従って直極限で同型となります。

各近傍について [対のコホモロジー長完全列](../ATOP28/index.md#thm-atop28-relative-exact) は

$$
\begin{gathered}
\cdots\to H^q(S^n,N)\to H^q(S^n)\\
\to H^q(N)\to H^{q+1}(S^n,N)\to\cdots
\end{gathered}
$$

です。包含 $(S^n,N')\to(S^n,N)$ でこの列は可換に写ります。直極限のある元が次の写像で零になるなら、その代表の像がある小さい近傍で零になります。その段階の完全性で一つ前の群の元に持ち上げれば、その代表が直極限での原像を与えます。逆に連続する写像の合成は各段階で零なので直極限でも零です。これで完全性が示されました。

$H^q(S^n)$ の系は恒等写像だけなのでそのままです。最初の写像は、切除による同型の逆と相対群から絶対群への写像の合成であり、[開包含に対する双対写像の自然性](../ATOP36/index.md#atop36-duality-construction) に現れる支持の延長そのものです。
<!-- proof-end -->

## 4. 次数を反転する

[0次特異ホモロジーと道連結成分](../ATOP16/index.md#thm-atop16-h0-path-components) により、0次ホモロジーは道連結成分ごとに係数群を一つ持つ直和であり、全係数の和を取る増大写像の核が [被約特異ホモロジー群](../ATOP17/index.md#def-atop17-reduced-homology) の0次です。

[0次特異コホモロジー](../ATOP28/index.md#def-atop28-cohomology) は各道連結成分上で一定の関数です。ここでは全成分に同じ値を取る定数類を除く必要があります。

非空な $K$ に対し、$\widetilde{\check H}^0(K)$ を $\check H^0(K)$ の定数類による商、正次数では $\widetilde{\check H}^p(K)=\check H^p(K)$ とします。非空空間の負次数の被約群は零と約束します。同じ方法で特異コホモロジーの被約群も定めます。

<a id="thm-atop38-alexander-duality"></a>

<!-- formal-statement-start -->
> **定理（Alexander双対性）**
>
> $n\ge1$、$K\subsetneq S^n$ を非空なコンパクト集合とする。係数 $R$ を整数環または二元体とすると、全ての整数 $i\ge0$ について

$$
\widetilde H_i(S^n\setminus K;R)
\cong \widetilde{\check H}^{n-i-1}(K;R).
$$

> さらに $K$ が局所可縮なら、右辺を被約特異コホモロジー群に置き換えられる。
<!-- formal-statement-end -->

証明の見取り図：$U$ は向き付きの開 $n$ 次元多様体です。[Poincaré双対性](../ATOP36/index.md#thm-atop36-poincare-duality) で $H_i(U)$ を $H_c^{n-i}(U)$ に変え、[前節の完全列](#thm-atop38-support-relative) で除いた集合の $n-i-1$ 次のコホモロジーに結び付けます。

球面には0次と $n$ 次に群があるため、その両端だけを別々に処理します。

<!-- proof-start -->
### 証明

[胞体ホモロジー定理](../ATOP22/index.md#thm-atop22-cellular-comparison) を0胞体と $n$ 胞体による球面の胞体分解に適用します。$n=1$ では1胞体の両端が同じ点に符号 $+1,-1$ で付着するので境界は零、$n>1$ では中間次元の胞体がないので境界は零です。

[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) の Ext 項は自由群に対して零なので、球面のコホモロジーは0次と $n$ 次で $R$、他の次数で零です。

[開多様体のPoincaré双対性](../ATOP36/index.md#thm-atop36-poincare-duality) により

$$
H_c^q(U;R)\cong H_{n-q}(U;R)
$$

です。

**中間次数。** $1\le i\le n-2$ とし $q=n-i$ と置くと $2\le q\le n-1$ です。[補集合の支持と近傍の相対群](#thm-atop38-support-relative) の完全列の該当部分は

$$
0\to\check H^{q-1}(K)
\to H_c^q(U)\to0.
$$

従って両中央項は同型であり、$q-1=n-i-1$ を代入すれば結論となります。

**$i=n-1>0$ の場合。** $n\ge2$ なら $q=1$ で、列は

$$
R\to\check H^0(K)\to H_c^1(U)\to0
$$

となります。第一の写像は球面上の定数 $a$ を各近傍上の定数 $a$ に制限する写像ですから、その余核である被約0次コホモロジーが $H_{n-1}(U)$ に同型です。

**$i=0$ の場合。** $q=n$ と置きます。支持延長 $H_c^n(U)\to H^n(S^n)$ は [開包含に対する双対写像の自然性](../ATOP36/index.md#atop36-duality-construction) によって $H_0(U)\to H_0(S^n)=R$ に対応します。

球面は道連結で、各成分の点の類は球面の点の類へ移ります。$U$ は非空なのでこの写像は全射、核は全係数の和が零になる部分、すなわち $\widetilde H_0(U)$ です。完全列

$$
\begin{gathered}
H^{n-1}(S^n)\to\check H^{n-1}(K)\\
\to H_c^n(U)\to H^n(S^n)
\end{gathered}
$$

でこの核を求めます。$n>1$ なら左端は零、$n=1$ なら左端は $R$ でその像は定数類です。よっていずれの場合にも核は $\widetilde{\check H}^{n-1}(K)$ と同型です。

**$i\ge n$ の場合。** $i=n$ では $q=0$ です。負次数のコホモロジーは零なので $H_c^0(U)$ は $H^0(S^n)=R$ から $\check H^0(K)$ への制限の核です。

$K$ が非空なので定数類への写像は単射、従って核は零です。

$i>n$ では $H_c^{n-i}(U)=0$ です。右辺も負次数で零です。

局所可縮性を仮定した場合は [近傍コホモロジーと特異コホモロジーの比較](#thm-atop38-neighborhood-comparison) を使います。この同型は0次の定数類を保つので被約群でも同型になります。以上です。
<!-- proof-end -->

### 具体例：赤道と補集合

$K=S^{n-1}$ を標準の赤道とし $n\ge2$ とします。その被約コホモロジーは $n-1$ 次だけ $R$ です。[Alexander双対性](#thm-atop38-alexander-duality) に代入すると

$$
\widetilde H_0(U)=R,\qquad
\widetilde H_i(U)=0\quad(i>0).
$$

整数係数の場合、[0次特異ホモロジーと道連結成分](../ATOP16/index.md#thm-atop16-h0-path-components) によって、基準成分以外の各成分と基準成分の差が被約0次の基底です。被約0次が階数1の自由群なので基準成分以外に一つだけ成分があり、全部で二つです。開多様体では各点に道連結な座標近傍があるため道連結成分は開集合です。従って連結成分と道連結成分は一致します。

実際には上下の開半球がこの二成分です。任意の埋込み球面でも同じ計算が可能ですが、補集合の各成分が開球と同相になるとはこの定理だけから言えません。

### 仮定が必要な理由

局所可縮性を外すと、近傍の情報と集合上の特異コホモロジーが異なることがあります。例えば $S^1$ の小さい座標弧の中に、$0$ と $1/j$（$j\ge1$）に対応する点を置いた集合 $K$ はコンパクトです。

各点が一つの道連結成分なので、[0次特異コホモロジー](../ATOP28/index.md#def-atop28-cohomology) により $H^0(K;\mathbb Z)$ は点ごとに任意の整数を割り当てた群です。

一方、近傍での0次コホモロジーは、0を含む小さい弧内の十分大きい $j$ に対し同じ値を取ります。制限が $K$ 上で零となる類は、各点を含む弧で零となり、それらの合併は $K$ の開近傍なので直極限でも零です。

各点 $1/j$ の値を $a_j$、集積点0の値を $a_0$ と書くと、$\check H^0(K;\mathbb Z)$ の像は

$$
\{(a_0,a_1,\ldots):\exists J,\ \forall j\ge J,\ a_j=a_0\}
$$

です。実際、必要条件は先ほどの弧上での定数性です。逆にこの条件を満たすなら、0と十分後方の点を含む弧を選び、有限個の残りの点をその弧とも互いにも交わらない弧に入れれば、それぞれの弧上に定数を割り当てて近傍に延長できます。交互に $0,1$ を割り当てる類は近傍から延長できません。$K$ は集積点0で局所可縮ではありません。0のどんな近傍にも他の点があり、異なる点の間に道がないためです。

また $K=\varnothing$ または $K=S^n$ を除いたのは、上の証明で定数類の単射と $H_0(U)\to R$ の全射を使ったためです。空集合を含める一般的な約束では負次数にも増大群を導入しますが、ここでは非空な真部分集合に限定します。

## 5. 演習

特に指定しない限り、係数は整数環とします。

<a id="ex-atop38-a1"></a>

### A1. 一点を除く

- Level: A
- ID: ATOP38-A1

$K=\{x\}\subset S^n$ とする。整数係数で補集合の全被約ホモロジー群を求めよ。

<!-- solution-start -->
**詳細解答**：一点はコンパクトで [可縮](../ATOP3/index.md#def-atop3-contractible)、[局所可縮](#def-atop38-local-contractibility) です。0胞体一つだけの空間なので [胞体ホモロジー定理](../ATOP22/index.md#thm-atop22-cellular-comparison) と [コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) から0次コホモロジーは $\mathbb Z$、正次数は零です。0次も定数類で割ると零になります。[Alexander双対性](#thm-atop38-alexander-duality) の右辺は全次数で零なので、左辺も零です。立体射影によって $S^n\setminus\{x\}\cong\mathbb R^n$ と分かることとも一致します。
<!-- solution-end -->

<a id="ex-atop38-a2"></a>

### A2. 二点を除く

- Level: A
- ID: ATOP38-A2

$n\ge2$ とし、$K$ を相異なる二点からなる集合とする。補集合の被約ホモロジーを求め、連結成分数も答えよ。

<!-- solution-start -->
**詳細解答**：有限離散集合は各点の一元集合が開近傍であり、その包含は定値写像なので [局所可縮](#def-atop38-local-contractibility) です。

$H^0(K)=\mathbb Z^2$、正次数は零です。差を取る写像

$$
\mathbb Z^2\to\mathbb Z,\qquad (a,b)\mapsto b-a
$$

は全射で核が定数類なので $\widetilde H^0(K)=\mathbb Z$ です。

[Alexander双対性](#thm-atop38-alexander-duality) で $n-i-1=0$ と解くと $i=n-1>0$ です。この次数のみ $\mathbb Z$、他は零です。

特に $\widetilde H_0(U)=0$ で、非空な $U$ は一道連結成分を持ちます。
<!-- solution-end -->

<a id="ex-atop38-a3"></a>

### A3. 赤道を除く

- Level: A
- ID: ATOP38-A3

$S^2$ の赤道を除いた補集合の通常ホモロジー群を求めよ。

<!-- solution-start -->
**詳細解答**：赤道は $S^1$ と同相で局所可縮です。[第1節の円周の計算](#def-atop38-neighborhood-cohomology) より、その被約コホモロジーは1次だけ $\mathbb Z$ です。

[Alexander双対性](#thm-atop38-alexander-duality) に $n=2$ を入れると $2-i-1=1$ の解は $i=0$ です。従って被約0次は $\mathbb Z$、正次数は零。

0次通常群は増大写像の核と、任意の点の類で与える分裂 $\mathbb Z$ の直和なので

$$
H_0(U)=\widetilde H_0(U)\oplus\mathbb Z\cong\mathbb Z^2
$$

です。
<!-- solution-end -->

<a id="ex-atop38-a4"></a>

### A4. 円周の三点

- Level: A
- ID: ATOP38-A4

$S^1$ から相異なる三点を除く。成分数を被約群の式から求めよ。

<!-- solution-start -->
**詳細解答**：三点の集合は有限離散なので局所可縮であり、[0次特異コホモロジー](../ATOP28/index.md#def-atop28-cohomology) により $H^0(K)=\mathbb Z^3$ です。

$(a,b,c)\mapsto(b-a,c-a)$ は全射、核は対角部分群なので $\widetilde H^0(K)=\mathbb Z^2$ です。

[Alexander双対性](#thm-atop38-alexander-duality) に $n=1,i=0$ を代入すると $\widetilde H_0(U)=\mathbb Z^2$。通常群は $\mathbb Z^3$ なので道連結成分は三つです。これは0次の左右双方で被約群を使う必要がある例です。
<!-- solution-end -->

<a id="ex-atop38-b1"></a>

### B1. 二つの円周を除く

- Level: B
- ID: ATOP38-B1

$K$ が $S^2$ 内の互いに交わらない二つの円周の合併であるとする。補集合の成分数と $H_1$ を計算せよ。

<!-- solution-start -->
**詳細解答**：各円周は局所可縮でコンパクト、二つの円周は正の距離だけ離れているので合併も局所可縮です。合併は非連結ですが球面は連結なので、合併は真部分集合です。各成分は円周であり、第1節と同じ [胞体ホモロジー定理](../ATOP22/index.md#thm-atop22-cellular-comparison) と [コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) の計算から0次と1次が $\mathbb Z$ です。特異単体の像は連結なので片方の成分に入り、鎖複体は直和、コチェイン複体は二つの双対の直積です。有限個なので $H^0(K)=H^1(K)=\mathbb Z^2$ となります。被約0次は定数類を除いた $\mathbb Z$ です。

[Alexander双対性](#thm-atop38-alexander-duality) で $i=0$ なら $n-i-1=1$ なので $\widetilde H_0(U)=\mathbb Z^2$、成分数は3。$i=1$ なら右辺は被約0次なので $H_1(U)=\mathbb Z$ です。$i\ge2$ では零です。
<!-- solution-end -->

<a id="ex-atop38-b2"></a>

### B2. 空間内の円周

- Level: B
- ID: ATOP38-B2

任意の位相的な埋込み $f:S^1\to S^3$ の像 $K$ の補集合のホモロジーを求めよ。この計算だけで埋込みの分類は可能か。

<!-- solution-start -->
**詳細解答**：埋込み像は円周と同相なのでコンパクト、局所可縮です。もし像が球面全体なら、次の二群が同型になるはずです。

$$
H_1(S^3)=0,\qquad H_1(S^1)=\mathbb Z.
$$

これは矛盾なので真部分集合です。[第1節の円周の計算](#def-atop38-neighborhood-cohomology) より被約コホモロジーは1次だけ $\mathbb Z$ です。[Alexander双対性](#thm-atop38-alexander-duality) の右辺の次数は $3-i-1=2-i$ です。これが1になるのは $i=1$ のときで、

$$
H_1(U)=\mathbb Z,\qquad
\widetilde H_0(U)=0,\qquad
H_i(U)=0\quad(i\ge2).
$$

従って $H_0(U)=\mathbb Z$ です。すべての埋込みに同じ群を割り当てる計算であり、例えば自明な結び目と非自明な結び目がこの計算では区別されません。補集合の基本群など、より細かい不変量が必要です。
<!-- solution-end -->

<a id="ex-atop38-b3"></a>

### B3. 近傍を縮める比較写像

- Level: B
- ID: ATOP38-B3

$S^2$ の赤道に対して $N_\epsilon$ を第1節と同じ開帯とする。$0<\delta<\epsilon<1$ に対し制限 $H^1(N_\epsilon)\to H^1(N_\delta)$ が同型であることを、赤道への写像を使って示せ。相対群 $H^2(S^2,N_\epsilon)$ の階数も求めよ。

<!-- solution-start -->
**詳細解答**：$i_\epsilon:K\to N_\epsilon$ と $i_\delta:K\to N_\delta$ を包含、$j:N_\delta\to N_\epsilon$ を包含とします。

$ji_\delta=i_\epsilon$ なので [引戻しの合成則](../ATOP28/index.md#thm-atop28-pullback) により $i_\delta^*j^*=i_\epsilon^*$ です。

[第1節で示した強変形レトラクション](#def-atop38-neighborhood-cohomology) と [特異コホモロジーのホモトピー不変性](../ATOP28/index.md#thm-atop28-homotopy) により両 $i^*$ は同型です。従って $j^*=(i_\delta^*)^{-1}i_\epsilon^*$ も同型です。

[対のコホモロジー長完全列](../ATOP28/index.md#thm-atop28-relative-exact) の該当部分は

$$
0\to\mathbb Z\to H^2(S^2,N_\epsilon)
\to\mathbb Z\to0.
$$

左の $\mathbb Z$ は $H^1(N_\epsilon)$、右は $H^2(S^2)$ です。前後の群が零なのは球面の1次群と円周の2次群が零だからです。

右端の生成元1の原像 $b$ を一つ選び $m\mapsto mb$ と置けば全射の右逆ができ、短完全列は分裂します。従って相対群は $\mathbb Z^2$ です。
<!-- solution-end -->

<a id="ex-atop38-b4"></a>

### B4. 閉球と局所可縮性

- Level: B
- ID: ATOP38-B4

$K$ が $S^n$ の真部分集合で閉球 $D^m$ と同相であるとする。補集合が道連結であることを示せ。埋込みに滑らかさを仮定する必要があるか。

<!-- solution-start -->
**詳細解答**：閉球は凸です。[局所可縮性](#def-atop38-local-contractibility) の条件を確かめるため、各点 $x$ の任意の相対開近傍 $V$ は十分小さい開球と閉球の共通部分 $W$ を含みます。凸性から

$$
h(y,t)=(1-t)y+tx
$$

は $W$ 内に留まり、包含を定値写像へ変形します。従って閉球は局所可縮であり、この性質は同相写像によって $K$ へ移ります。

閉球全体も可縮なので [特異コホモロジーのホモトピー不変性](../ATOP28/index.md#thm-atop28-homotopy) により全被約コホモロジーは零です。[Alexander双対性](#thm-atop38-alexander-duality) の $i=0$ により

$$
\widetilde H_0(U)=0.
$$

$U$ は非空なので一道連結成分となります。用いた条件はコンパクト性と局所可縮性だけであり、埋込みの滑らかさは不要です。
<!-- solution-end -->

<a id="ex-atop38-c1"></a>

### C1. 実射影平面の埋込みの障害

- Level: C
- ID: ATOP38-C1

実射影平面 $\mathbb{RP}^2$ は $S^3$ に位相的に埋め込めないことを、整数係数の双対性で示せ。

<!-- solution-start -->
**詳細解答**：[実射影空間の胞体境界](../ATOP22/index.md#prop-atop22-projective-boundary) を2次元の場合に適用します。整数胞体鎖群は次数0,1,2で各 $\mathbb Z$、境界は $\partial_2=2$、$\partial_1=0$ です。[胞体ホモロジー定理](../ATOP22/index.md#thm-atop22-cellular-comparison) から

$$
H_2=\ker(2)=0,\quad
H_1=\mathbb Z/2\mathbb Z,\quad
H_0=\mathbb Z
$$

です。[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) の2次の短完全列は

$$
0\to\operatorname{Ext}^1_{\mathbb Z}
(\mathbb Z/2\mathbb Z,\mathbb Z)
\to H^2\to0.
$$

自由分解

$$
0\to\mathbb Z\xrightarrow{2}\mathbb Z
\to\mathbb Z/2\mathbb Z\to0
$$

に $\operatorname{Hom}(-,\mathbb Z)$ を適用します。ここで $\operatorname{Hom}(\mathbb Z,\mathbb Z)\cong\mathbb Z$ は準同型を1での値へ送る同型です。2倍写像との合成は1での値を2倍するので、Ext は [普遍係数定理の証明](../ATOP29/index.md#thm-atop29-cohomology-uct) に現れる余核

$$
\operatorname{coker}(\mathbb Z\xrightarrow{2}\mathbb Z)
=\mathbb Z/2\mathbb Z
$$

となります。よって $H^2(\mathbb{RP}^2;\mathbb Z)=\mathbb Z/2\mathbb Z$ です。

埋込みが存在すると仮定し、その像を $K$ とします。$K$ はコンパクトで、実射影平面は局所座標を持つので局所可縮です。

また $K=S^3$ なら同相性から $H_1$ も同型になるはずですが、$H_1(S^3)=0$ と上の計算は矛盾します。従って真部分集合です。

[Alexander双対性](#thm-atop38-alexander-duality) に $n=3,i=0$ を代入すると

$$
\widetilde H_0(S^3\setminus K;\mathbb Z)
\cong\mathbb Z/2\mathbb Z.
$$

ところが [0次特異ホモロジーと道連結成分](../ATOP16/index.md#thm-atop16-h0-path-components) および [被約特異ホモロジー群](../ATOP17/index.md#def-atop17-reduced-homology) の定義から、被約0次整数ホモロジーは各道連結成分を基底に持つ自由アーベル群の増大写像の核です。

基準成分 $c_0$ を一つ選べば、他の成分 $c$ ごとの $[c]-[c_0]$ が基底になります。実際、有限和で係数和が零ならこの差の有限和に書き直せ、各 $c\ne c_0$ の係数を比較すれば一次独立です。

従ってこの群には非零のねじれ元がありません。右辺は非零の位数2の元を持つため矛盾です。埋込みは存在しません。
<!-- solution-end -->

## 6. 次講へ

[Alexander双対性](#thm-atop38-alexander-duality) により、除いた集合のコホモロジーから補集合のホモロジーが求まりました。次講では任意の位相的に埋め込まれた球面にこの定理を用いて、補集合の二成分とそれらの境界を調べます。
