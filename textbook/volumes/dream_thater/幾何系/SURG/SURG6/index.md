# SURG6 安定法束・法写像・normal invariant

## 1. 埋め込みに依存しない法データ

前講の [Pontryagin–Thom対応](../SURG5/index.md#thm-surg5-pt) では周囲の次元を大きくしても同じ安定類を扱いました。一般の閉滑らかな多様体では法束が自明とは限りません。そこで法束そのものの安定類を記録し、異なる多様体の間で比較します。

以下では $M^n$ を閉滑らかな多様体とし、$\varepsilon^k$ を階数 $k$ の自明実束とします。埋め込み $i:M\hookrightarrow\mathbb R^{n+k}$ を取ると、Euclid 計量によって接空間の直交補として[法束](../../MORS/MORS4/index.md#def-mors4-normal-bundle)が得られます。$i$ に対応する法束を $\nu_i$ と書きます。[ベクトル束の安定同値](../../HTOP/HTOP13/index.md#def-htop13-stable)では、階数の違いを自明束の直和で補って比較します。埋め込みの存在には Whitney の埋め込み定理（Hirsch, *Differential Topology*, 1976, Chapter 2）を用います。

<a id="def-surg6-stable-normal"></a>

<!-- formal-statement-start -->
> **定義（安定法束）**
> 閉滑らかな $n$ 次元多様体 $M$ の Euclid 空間への埋め込み $i:M\hookrightarrow\mathbb R^{n+k}$ の法束 $\nu_i$ の安定同値類を安定法束 $\nu_M$ とする。安定同値とは自明束を両辺に適宜足した同型が存在することである。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg6-stable-normal -->
**定義の確認**：単位球面 $S^n\subset\mathbb R^{n+1}$ では球面を定義する関数を $g(x)=x\cdot x$ とします。点 $x$ での微分は

$$
dg_x(v)=2x\cdot v.
$$

$x$ は単位ベクトルなので微分は全射です。[横断的な逆像](../../MORS/MORS2/index.md#thm-mors2-transverse-preimage)により接空間は

$$
T_xS^n=\ker dg_x=\{v:x\cdot v=0\}
$$

です。法空間はその直交補 $\mathbb R x$ であり、$x$ 自身が全点で長さ1の滑らかな標構です。従って法束は $\varepsilon^1$、安定法束は自明です。

さらに周囲に二座標を追加しても法束は $\varepsilon^3$ となり、元の束に $\varepsilon^2$ を足したものと同型です。
<!-- definition-example-end -->

実際の法束の階数は代表により変わります。連結な閉滑らかな多様体は有限CW複体の型を持つため、[安定束と被約群の対応](../../HTOP/HTOP13/index.md#thm-htop13-reduced)を利用できます。$[E]$ を実束 $E$ のKO群での類、$\widetilde{KO}^0(M)$ を階数写像の核（被約KO群）とし、整数 $k$ は階数 $k$ の自明束の類 $[\varepsilon^k]$ の略記とします。

<a id="thm-surg6-normal-unique"></a>

<!-- formal-statement-start -->
> **定理（安定法束の一意性）**
> 閉滑らかな $n$ 次元多様体 $M$ の二つの Euclid 埋め込みの法束は安定同値である。任意の代表 $\nu_i$ に対して

$$
TM\oplus\nu_i\cong\varepsilon^{n+k},
\qquad [\nu_i]-k=-([TM]-n)
$$

> が成立する。第二式は連結な $M$ の被約KO群での等式で、整数は自明束の階数を表す。
<!-- formal-statement-end -->

法束は接束を自明束へ補う役割を持っています。二つの埋め込みを比較するには、接束を消去する代わりに両方の補束を加えます。

<!-- proof-start -->
### 証明

接束と法束の直和から周囲の自明束への写像 $(u,v)\mapsto di(u)+v$ は各点で線形同型です。逆は接空間と法空間への直交射影なので滑らかです。従って第一式が成立します。別の余次元 $\ell$ の埋め込みの法束を $\nu_j$ とすると、

$$
\nu_i\oplus\varepsilon^{n+\ell}
\cong\nu_i\oplus TM\oplus\nu_j
\cong\varepsilon^{n+k}\oplus\nu_j.
$$

よって安定同値です。これは [ベクトル束の安定同値](../../HTOP/HTOP13/index.md#def-htop13-stable) の条件そのものです。

連結な $M$ について [安定束と被約群の対応](../../HTOP/HTOP13/index.md#thm-htop13-reduced) により、$\nu_i$ の安定類は $[\nu_i]-[\varepsilon^k]$ に対応します。この直和同型をKO群に移して

$$
[TM]+[\nu_i]=[\varepsilon^{n+k}]
$$

を得ます。直和の階数が $n+k$ なので
$$
([TM]-n)+([\nu_i]-k)=0
$$
となり、第二項を孤立させれば主張の第二式です。
<!-- proof-end -->

例えば $S^2$ の接束は非自明ですが、$TS^2\oplus\varepsilon^1\cong\varepsilon^3$ です。[球面上の法束の貼付判定](../SURG3/index.md#prop-surg3-clutching) の直後で見た $TS^2$ の回転ループの[円周ループの巻き数](../../ATOP/ATOP6/index.md#def-atop6-winding-number)は絶対値2でした。接束の非自明性と安定自明性は両立します。

## 2. 多様体の写像に束の情報を付ける

手術によって写像を変更するとき、連続写像だけではどの法方向を保存するかが分かりません。標的 $X$ 上の実束 $\xi$ と、源の安定法束をその引戻しに同一視する情報を追加します。$f^*\xi$ は点 $x\in M$ の上に $\xi_{f(x)}$ を置く束であり、$f^*\xi=\{(x,v):v\in\xi_{f(x)}\}$ です。ここで $\xi$ を最初から $X$ 自身の法束に固定しないのが重要です。

以後 $M,X$ は閉向き付き連結滑らかな $n$ 次元多様体とします。基本類 $[M],[X]$ は向きを表す最上次ホモロジーの生成元です。写像 $f:M\to X$ の次数は $f_*[M]=m[X]$ の整数 $m$ であり、手術問題では $m=1$ を要求します。この条件が [次数1写像の中間ホモロジー核の直交分解](../SURG4/index.md#thm-surg4-degree-one-kernel) の出発点でした。

<a id="def-surg6-normal-map"></a>

<!-- formal-statement-start -->
> **定義（次数1法写像）**
> 閉向き付き連結滑らかな $n$ 次元多様体 $M,X$ の次数1法写像は、滑らかな写像 $f:M\to X$、$X$ 上の実ベクトル束 $\xi$、および安定束同型 $b$ の組である。

$$
f_*[M]=[X],\qquad
b:\nu_i\oplus\varepsilon^a
\xrightarrow{\cong} f^*\xi\oplus\varepsilon^c.
$$

> ここで $\nu_i$ は $M$ の Euclid 埋め込みの法束、$a,c$ は非負整数である。法束には接束の向きと周囲の向きから向きを与え、$\xi$ は向き付きとし、同型は向きを保つものとする。自明方向は標準向きを持ち、両辺に同じ自明束を追加して $b$ をその恒等同型との直和にする操作を許す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg6-normal-map -->
**定義の確認**：$M=X=S^n$、$f=\operatorname{id}$、$\xi=\varepsilon^1$ を取ります。恒等写像は基本類を保存します。

前節の標構 $x$ により $\nu_i\cong\varepsilon^1$ なので、標構 $x$ の向きを法束と標的自明束でそろえ、$b_x(tx)=(x,t)$ と置きます。

逆は $(x,t)\mapsto tx$ なので滑らかな束同型で、向き付き基底の座標表示は $1$ となり向きを保ちます。階数は両辺1、$a=c=0$ です。従って三つのデータを満たします。
<!-- definition-example-end -->

$b$ を $X$ 上の束への写像と見る場合、引戻し束の射影を合成して、基底写像 $f$ を覆うファイバーごとの線形同型を得ます。逆にそのような束写像 $\widehat b$ から $v\mapsto(x,\widehat b(v))$ によって引戻しへの同型を得ます。この二つの表現は同じデータです。$df$ の法方向版を自動的に得たわけではありません。

## 3. 法データと特性類

$E$ の階数を除いたKO類を $\overline E=[E]-\operatorname{rank}E$ と記します。法同型を取ると、接束の差を標的上の束の差から計算できます。

<a id="prop-surg6-tangent"></a>

<!-- formal-statement-start -->
> **命題（法写像の安定接束差）**
> 次数1法写像 $(f,b,\xi)$ に対して、$X$ の安定法束の代表を $\nu_X$ と書くと

$$
\overline{TM}-f^*\overline{TX}
=f^*(\overline{\nu_X}-\overline\xi)
$$

> が $M$ の被約KO群で成立する。特に $\xi$ が $\nu_X$ と安定同値なら $TM$ と $f^*TX$ は安定同値である。
<!-- formal-statement-end -->

この命題は束同型から得られる必要な等式を与えます。次数1の条件と束の条件は別々に確かめます。

<!-- proof-start -->
### 証明

[次数1法写像](#def-surg6-normal-map) の同型の両辺で階数を引けば $\overline{\nu_M}=f^*\overline\xi$ です。[安定法束の一意性](#thm-surg6-normal-unique) より

$$
\overline{TM}=-\overline{\nu_M}=-f^*\overline\xi,
\qquad
\overline{TX}=-\overline{\nu_X}.
$$

第二式を $f$ で引き戻し、第一式から引くと
$$
\overline{TM}-f^*\overline{TX}
=-f^*\overline\xi+f^*\overline{\nu_X}
=f^*(\overline{\nu_X}-\overline\xi)
$$
となります。$\xi$ と $\nu_X$ が安定同値なら右辺は零です。[安定束と被約群の対応](../../HTOP/HTOP13/index.md#thm-htop13-reduced) の単射性を使うと接束の安定同値が得られます。次数1はこの束の計算には不要ですが、手術理論の対象を指定する条件として残ります。
<!-- proof-end -->

例えば [実束の Pontryagin・Euler 直和公式](../../GBG/GBG24/index.md#prop-gbg24-sum) を用いると、実数係数の全Pontryagin類は自明束を足しても変わりません。自明束には平坦接続を取り、その全類は1だからです。$p(E)=1+p_1(E)+p_2(E)+\cdots$ と書き、$p_j(E)$ の次数は $4j$ です。[安定法束の一意性](#thm-surg6-normal-unique) により接束と法束の直和は自明束です。その直和と法同型に、先ほどの [実束の Pontryagin・Euler 直和公式](../../GBG/GBG24/index.md#prop-gbg24-sum) を適用すると
$$
1=p(TM)p(\nu_i)=p(TM)f^*p(\xi)
$$
が得られます。積はコホモロジーのカップ積です。次数4の項はどちらか一方の次数4の項と他方の定数項の積だけなので

$$
p_1(TM)+f^*p_1(\xi)=0.
$$

これに対し Euler 類は自明な正階数束を足すと零になり得るので、一般には安定類の不変量ではありません。$TS^2$ の Euler 数が2であることと $TS^2\oplus\varepsilon^1$ が自明であることは矛盾しません。

## 4. 法写像を変形しても残るもの

積 $M\times I$ の向きは時間方向を先に置く規約にします。すなわち $I\times M$ の積の向きを因子の交換で移します。これにより境界の向きは $-M$ と $M$ になります。相対基本類の積表示も時間因子を先に取ります。

通常のホモトピーでは法同型を保持する条件がありません。手術跡は境界付き多様体なので、一つ上の次元で法データを持つ写像を考えるのが自然です。$I=[0,1]$ とします。カラーとは境界の内側の近傍を境界と半区間との積で表したものです。$W$ の安定法束は境界を含む多様体の Euclid 空間への埋め込みから得ます。境界上では $TW|_{\partial W}\cong T\partial W\oplus\varepsilon^1$ なので、[安定法束の一意性](#thm-surg6-normal-unique) と同じ補束の計算により境界の安定法束へ制限できます。端の法同型を比較する際にはカラーに沿った積の安定法束の同一視を用います。相対基本類 $[W,\partial W]$ は境界を法として向きを表す最上次の相対ホモロジー類です。

<a id="def-surg6-invariant"></a>

<!-- formal-statement-start -->
> **定義（法不変量）**
> 固定した閉向き付き連結滑らかな多様体 $X$ への二つの次数1法写像が法コボルディックであるとは、コンパクトな向き付き $(n+1)$ 次元多様体 $W$、滑らかな対の写像 $F:(W,\partial W)\to(X\times I,X\times\partial I)$、標的上の向き付き実束 $\Xi$ と向きを保つ安定法同型 $B:\nu_W\simeq F^*\Xi$ が存在し、次の条件を満たすことをいう。ここで $\simeq$ は自明束を補った束同型を表す。
>
> - 境界は $-M_0\sqcup M_1$ であり、$-M_0$ は向きを反転した $M_0$ を表す。端のカラー上で写像は $(x,t)\mapsto(f_i(x),t)$、標的束と法同型は安定化と積の同一視の下で与えられた組の積に一致する。
> - 相対基本類は $F_*[W,\partial W]=[X\times I,X\times\partial I]$ を満たす。
>
> 安定化と法コボルディズムによる同値類を法不変量（normal invariant）とする。標的 $X$ への法不変量の集合の基点は恒等法写像の類とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg6-invariant -->
**定義の確認**：$W=M\times I$、$F=f\times\operatorname{id}_I$、$\Xi=\operatorname{pr}_X^*\xi$ とします。$\operatorname{pr}_M,\operatorname{pr}_X$ はそれぞれ時間因子を忘れる射影です。

積埋め込み $(x,t)\mapsto(i(x),t)$ の微分は $(u,s)\mapsto(di_xu,s)$ なので法空間は $\nu_{i,x}\oplus0$ です。周囲の向きも時間方向を先に取ると法束の向きは元の法束の向きと一致します。

従って法束は $\operatorname{pr}_M^*\nu_i$ であり、$B$ は $b$ の引戻しです。境界の向きは始端で負、終端で正です。両端でデータが積になり、積基本類の自然性から

$$
F_*([I,\partial I]\times[M])
=[I,\partial I]\times[X].
$$

従って自己法コボルディズムの全条件が成立します。
<!-- definition-example-end -->

時間反転を $r(t)=1-t$ とすると、逆向きの法コボルディズムの写像は $(\operatorname{id}_X\times r)\circ F$、標的束は $(\operatorname{id}_X\times r)^*\Xi$ です。$W$ とその周囲の向きをともに反転して法束の向きを保ちます。元の $B$ は引戻しの同一視により使えます。$[{-W},\partial W]=-[W,\partial W]$ であり、時間反転も標的の相対基本類の符号を反転するため、二つの負号が消えて相対次数1が保たれます。

二つの法コボルディズムは共通端で束の代表を安定化してそろえ、カラー上の積同型を使って貼り合わせます。相対基本類は二片の基本鎖の和で、共通端の境界鎖は逆符号なので消えます。両片の像が各半分の標的の基本類であることから、全体の像も標的の相対基本類です。これで同値関係となります。

法不変量は法写像の組全体の同値類であり、単なる $\overline\xi$ の記録ではありません。滑らかな手術理論で使う分類空間 $G/O$（安定球面ファイブレーションの自明化データを含む空間）による記述は、ここで証明した束の等式だけからは導けません。後の構造集合の講で、分類定理の入力を区別して扱います。

## 演習

<a id="ex-surg6-a01"></a>

### SURG6-A01 球面の法束

- Level: A

$S^4\subset\mathbb R^5$ の法束の階数と $TS^4\oplus\varepsilon^1$ を求めてください。

<!-- solution-start -->
**詳細解答**

法空間は各点で $\mathbb R x$ なので階数1、単位法線 $x$ が標構です。[安定法束の一意性](#thm-surg6-normal-unique) の接束と法束の直和同型により $TS^4\oplus\varepsilon^1\cong\varepsilon^5$ です。
<!-- solution-end -->

<a id="ex-surg6-a02"></a>

### SURG6-A02 階数を合わせる

- Level: A

階数3の法束と階数5の束を安定同型で比較する場合、法束側に最低何本の自明方向が必要ですか。

<!-- solution-start -->
**詳細解答**

両辺の階数が等しいため $3+a=5+c$、すなわち $a=2+c$。$c\ge0$ より最低は $a=2$ です。これは必要条件であり、同型の存在自体は別に調べます。
<!-- solution-end -->

<a id="ex-surg6-a03"></a>

### SURG6-A03 恒等法写像

- Level: A

任意の閉向き付き連結 $M$ に対し恒等写像から法写像を作ってください。

<!-- solution-start -->
**詳細解答**

標的を $M$、束を埋め込みの法束 $\nu_i$ とします。$f=\operatorname{id}_M$ は $f_*[M]=[M]$ を満たします。引戻しは自然に $\nu_i$ そのもので、$b$ を恒等同型とすると向きも保ちます。[次数1法写像](#def-surg6-normal-map) の全条件を満たします。
<!-- solution-end -->

<a id="ex-surg6-a04"></a>

### SURG6-A04 次数の符号

- Level: A

$n\ge1$ とします。球面の一座標反射 $f:S^n\to S^n$ は標構付き自明法束の同型を持つとしても次数1法写像になりますか。

<!-- solution-start -->
**詳細解答**

球面は外向き法線と周囲の標準向きで向き付けます。反射の周囲での線形写像を $R=\operatorname{diag}(-1,1,\ldots,1)$ とすると $\det R=-1$ です。$R x=f(x)$ なので、正向きの接基底を $(e_1,\ldots,e_n)$ とします。外向き法線を先にした周囲の基底は、反射により

$$
(x,e_1,\ldots,e_n)\longmapsto
(Rx,Re_1,\ldots,Re_n)
$$

と移り、負向きになります。第一成分は像の外向き法線そのものなので接方向の向きが反転します。

反射は微分同相で各点の逆像は一点だから、[正則値による写像度の計算](../../ATOP/ATOP23/index.md#thm-atop23-regular-value-degree) により $f_*[S^n]=-[S^n]$。束同型とは独立に次数条件が失敗するのでなりません。
<!-- solution-end -->

<a id="ex-surg6-b01"></a>

### SURG6-B01 二つの埋め込み

- Level: B

同じ $M^6$ を余次元4と7で埋め込んだ法束を $E,F$ とします。接束と法束の直和が自明束となることから安定同型を構成してください。

<!-- solution-start -->
**詳細解答**

$TM\oplus E\cong\varepsilon^{10}$、$TM\oplus F\cong\varepsilon^{13}$ です。従って $E\oplus\varepsilon^{13}\cong E\oplus TM\oplus F\cong F\oplus\varepsilon^{10}$。階数は両辺17で一致します。これは [安定法束の一意性](#thm-surg6-normal-unique) の計算です。
<!-- solution-end -->

<a id="ex-surg6-b02"></a>

### SURG6-B02 第一Pontryagin類

- Level: B

法写像の標的束 $\xi$ が $p_1(\xi)=2u$ を満たすとき $p_1(TM)$ を求めてください。$u\in H^4(X;\mathbb R)$ とします。

<!-- solution-start -->
**詳細解答**

[安定法束の一意性](#thm-surg6-normal-unique) の接束と法束の直和同型から $p(TM)p(\nu_M)=1$ です。法同型は安定同型なので[実束の Pontryagin・Euler 直和公式](../../GBG/GBG24/index.md#prop-gbg24-sum) により $p(\nu_M)=f^*p(\xi)$。次数4の部分は $p_1(TM)+f^*(2u)=0$ です。よって $p_1(TM)=-2f^*u$ です。
<!-- solution-end -->

<a id="ex-surg6-b03"></a>

### SURG6-B03 法コボルディズムの境界

- Level: B

次数1法写像 $(f,b,\xi)$ を取り、$W=M\times I$ と $F=f\times\operatorname{id}_I$ を考えます。$W$ の安定法束が両端で $\nu_M$ に制限される理由と、$F$ の相対次数を説明してください。

<!-- solution-start -->
**詳細解答**

埋め込み $(x,t)\mapsto(i(x),t)$ の接空間は $di(T_xM)\oplus\mathbb R$、直交補は $\nu_{i,x}\oplus0$ です。各端の制限は $\nu_i$ となります。$F=f\times\operatorname{id}$ なら相対基本類の像は $[I,\partial I]\times f_*[M]=[I,\partial I]\times[X]$ なので相対次数1です。
<!-- solution-end -->

<a id="ex-surg6-c01"></a>

### SURG6-C01 接束の比較と限界

- Level: C

次数1法写像 $(f,b,\xi)$ で $\xi\oplus\varepsilon^2\cong\nu_X\oplus\varepsilon^5$ とします。$TM$ と $f^*TX$ の安定同値を導き、それだけで法不変量が基点か判定できるか述べてください。

<!-- solution-start -->
**詳細解答**

仮定から $\overline\xi=\overline{\nu_X}$ です。[法写像の安定接束差](#prop-surg6-tangent) の右辺は $f^*0=0$ なので $\overline{TM}=f^*\overline{TX}$。両束は階数 $n$ であり、[安定束と被約群の対応](../../HTOP/HTOP13/index.md#thm-htop13-reduced) によりある $k$ で $TM\oplus\varepsilon^k\cong f^*TX\oplus\varepsilon^k$ が得られます。一方、[法不変量](#def-surg6-invariant) が基点であるには恒等法写像へ至る法コボルディズムが必要です。計算したのは束の類の等号であり、そのような $W,F,B$ の存在や法同型の適合性を示していません。従ってこの計算だけでは判定できません。
<!-- solution-end -->

## まとめ

安定法束は接束の安定的な逆であり、次数1法写像では法束を標的上の束と比較します。次講ではこのデータを保持したままホモトピー群を手術で変更する仕組みを考えます。

## 参考文献

- A. Ranicki, *Algebraic and Geometric Surgery*, Oxford University Press, 2002, normal maps and normal bordism.
- M. W. Hirsch, *Differential Topology*, Springer, 1976, Chapter 2.
