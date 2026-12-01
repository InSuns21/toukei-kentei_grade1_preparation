# ETO3 小エタールsite・層・構成可能層

前講の有限エタール被覆は、基底の上で根がどう置換されるかを記録しました。しかし、根の個数が場所によって変わる問題も扱いたい。そこで有限な被覆だけでなく、すべてのエタール近傍を使い、各近傍で得た解がどう制限・貼り合わせされるかを記録します。

## 1. 開集合の代わりにエタール近傍を使う

普通の開被覆では交差が重なりを表しました。[エタール射](../ETO1/index.md#def-eto1-etale)は単射とは限らないので、同じ基底点の上に異なる点が存在します。重なりには[スキームのファイバー積](../../AG/AG3-05/index.md#def-ag3-05-fiber-product)を使います。一般の site の考え方は[Grothendieck位相とsite](../../../基礎論系/CATB/CATB5-02/index.md#def-catb5-02-grothendieck-topology)で学びました。ここでは基底 $X$ を固定し、$X$ に向かうエタール射を近傍として集めます。[篩](../../../基礎論系/CATB/CATB5-02/index.md#def-catb5-02-sieve)とは、終域を固定した射の族で、前合成で閉じているものです。被覆族は集合 $I$ で添字付け、像が全体を覆うものを選びます。

<a id="def-eto3-small-etale-site"></a>

<!-- formal-statement-start -->
> **定義（小エタールsite）**
>
> スキーム $X$ に対し、小エタールsite $X_{\mathrm{et}}$ の対象はエタール射 $U\to X$、射は $X$ 上のスキームの射とする。
>
> 対象 $U$ の被覆族はエタール射の族 $(U_i\to U)_{i\in I}$ で、各像の合併が $U$ 全体となるものとする。被覆篩はそのような族を含む篩とする。
<!-- formal-statement-end -->

サイズの問題は固定した宇宙内のスキームを考えることで処理します。エタール射は合成で保存され、開埋込みはエタールであり、エタールな二対象間の基底上の射もエタールです（Stacks Project, [Étale morphisms §29.37](https://stacks.math.columbia.edu/tag/02GH)）。

<!-- definition-example-start: def-eto3-small-etale-site -->

**定義の確認**。 $X=\operatorname{Spec}\mathbb Q$、$L=\mathbb Q(\theta)$、$\theta=\sqrt2$、$U=\operatorname{Spec}L$ とします。環の包含 $\mathbb Q\to L$ に対応する射が $U\to X$ です。$L=\mathbb Q[T]/(T^2-2)$ で、$T$ の像は $\theta$ です。多項式 $T^2-2$ の最高次係数は $1$ です。$T$ で微分し、商環で評価すると

$$
(2\theta)(\theta/4)=1.
$$

従って導関数の像は単元であり、[標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale)から $U\to X$ はエタールです。両スキームの点は一つずつなので像は全体、従って一つの射だけで被覆になります。恒等射と $L$ の共役から得る自己射は、どちらの環準同型も有理数を固定するので $X$ 上の射です。

<!-- definition-example-end -->

被覆の公理を確認します。恒等射の像は全体です。被覆を $V\to U$ に沿って引き戻すと、[エタール射の引き戻しによる保存](../ETO1/index.md#prop-eto1-base-change)により $V\times_U U_i\to V$ はエタールです。

点 $v\in V$ の像を $u$ とし、その上の点 $u_i\in U_i$ を取ります。$\kappa(v),\kappa(u),\kappa(u_i)$ はそれぞれの点の[剰余体](../../AG/AG3-01/index.md#def-ag3-01-residue-field)です。点に対応する剰余体のスペクトルを $\operatorname{Spec}\kappa(u)$ 上でファイバー積にすると、[アフィンファイバー積の構成](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)により、この二点の上には次の環のスペクトルから得る点があります。

$$
\kappa(v)\otimes_{\kappa(u)}\kappa(u_i).
$$

このテンソル積は体上の非零ベクトル空間同士のテンソル積なので非零環です。極大イデアルを一つ取ればそのスペクトルに点があり、ファイバー積の普遍性による射を通じて $V\times_U U_i$ の点を与えます。その $V$ への像は $v$ です。従って $v$ も被覆されます。

また各 $U_i$ を被覆する族を合成すれば、各 $u\in U$ はまずある $U_i$、次にその被覆の点から来るため再び被覆になります。これら三条件から被覆篩は Grothendieck 位相をなします（[Grothendieck位相とsite](../../../基礎論系/CATB/CATB5-02/index.md#def-catb5-02-grothendieck-topology)の局所性は、被覆族の各射上で選んだ被覆を合成すれば従います）。

## 2. 局所切断を貼り合わせる

各対象 $U$ に集合 $F(U)$ を割り当て、射 $v:V\to U$ に制限 $F(v):F(U)\to F(V)$ を割り当てる反変関手が前層です。すでに学んだ[site上の層](../../../基礎論系/CATB/CATB5-03/index.md#def-catb5-03-site-sheaf)を小エタールsiteで使ったものがエタール層です。切断とは $F(U)$ の元です。

被覆の各射を $u_i:U_i\to U$ と書きます。被覆の重なりを $U_{ij}=U_i\times_U U_j$ と書き、射影を $p_1:U_{ij}\to U_i$、$p_2:U_{ij}\to U_j$ とします。

$$
\begin{array}{ccc}
U_{ij}&\xrightarrow{p_2}&U_j\\
{\scriptstyle p_1}\downarrow&&\downarrow\\
U_i&\longrightarrow&U
\end{array}
$$

局所切断 $s_i\in F(U_i)$ は二つの射影に沿って制限したとき同じ値になる必要があります。以下では $F(p_1)s_i$ を $F(p_1)(s_i)$ の略記とします。$i=j$ も必要なのが開被覆との重要な違いです。

<a id="thm-eto3-cover-sheaf-test"></a>

<!-- formal-statement-start -->
> **定理（エタール被覆による層条件）**
>
> $X$ をスキーム、$F$ を $X_{\mathrm{et}}$ 上の集合値前層とする。$F$ が層であることと、すべての被覆族 $(U_i\to U)$ について、制限写像が次の集合への全単射を与えることは同値である。

$$
F(U)\longrightarrow
\left\{(s_i)\in\prod_i F(U_i):
F(p_1)s_i=F(p_2)s_j\ (\forall i,j)\right\}.
$$

> 空スキームの空被覆も含む。
<!-- formal-statement-end -->

### 証明の見取り図

篩の整合条件には任意の共通始域が現れます。ファイバー積がそのすべてを受け止めるので、射影上での一致だけを確認すれば足ります。

<!-- proof-start -->
### 証明

被覆が生成する篩について[生成篩上の整合族の判定](../../../基礎論系/CATB/CATB5-03/index.md#prop-catb5-03-generator-test)を使います。整合族は $s_i\in F(U_i)$ で、$U$ 上の任意の $v:W\to U_i,w:W\to U_j$ に対して $F(v)s_i=F(w)s_j$ となる族です。

$W=U_{ij}$ とすると必要な射影上の等式が出ます。逆に、[ファイバー積の普遍性](../../AG/AG3-05/index.md#def-ag3-05-fiber-product)で $v=p_1h,w=p_2h$ となる $h:W\to U_{ij}$ が一意にあります。射影上で等しければ

$$
F(v)s_i=F(h)F(p_1)s_i
=F(h)F(p_2)s_j=F(w)s_j.
$$

従って生成篩の整合条件と同値です。層ならすべての被覆生成篩で一意に貼り合わせられます。

逆に表示した条件を仮定し、任意の被覆篩 $R$ とその[篩上の整合族](../../../基礎論系/CATB/CATB5-03/index.md#def-catb5-03-sieve-matching)を取ります。$R$ が含む被覆族で一意に貼り合わせて $s\in F(U)$ を得ます。

任意の $f:V\to U$ が $R$ に属するとき、$W_i=V\times_U U_i$ は $V$ の被覆です。射影を $q_i:W_i\to V$、$r_i:W_i\to U_i$ と書くと、$fq_i=u_ir_i$ です。

元の整合族を $(a_g)_{g\in R}$ とすれば

$$
F(q_i)a_f=a_{fq_i}=F(r_i)a_{u_i}.
$$

一方、反変性と貼り合わせの条件から

$$
F(q_i)F(f)s=F(r_i)F(u_i)s=F(r_i)a_{u_i}.
$$

従ってその射影に沿う制限では $F(f)s$ と元の整合族の $f$ 成分が一致します。仮定の単射性により $F(f)s=a_f$ です。よって $s$ は $R$ 全体を貼り合わせ、一意性も被覆族での一意性から従います。

空被覆では整合族は空の族一つだけなので $F(\varnothing)$ は一元集合となります。
<!-- proof-end -->

<a id="eto3-root-overlap"></a>

## 3. 根を集めた層と重なりの計算

$X$ 上のスキーム $Y$ を固定し、$h_Y(U)=\operatorname{Hom}_X(U,Y)$（$X$ 上の射 $U\to Y$ の集合）と置きます。

これを $Y$ が表す前層と呼びます。射 $v:V\to U$ に対して制限 $h_Y(v)$ は $s\mapsto s\circ v$ です。

任意の $Y$ に対してこれはエタール層になります。ここでは平坦な被覆上の射を貼り合わせる忠実平坦降下の一般結果を引用します（Stacks Project, [Lemma 59.15.8](https://stacks.math.columbia.edu/tag/03O3) と [Remark 59.15.9](https://stacks.math.columbia.edu/tag/03NV)）。

特に $Y\to X$ がエタールでなくてもこの主張は成立します。$Y$ が方程式で表されれば切断はその方程式の解です。

$X=\operatorname{Spec}\mathbb Q$、$Y=\operatorname{Spec}L$、$L=\mathbb Q(\theta)$、$\theta^2=2$ とします。アフィン対象 $\operatorname{Spec}B$ から $Y$ への射は、有理数を固定する環準同型 $L\to B$ に対応します。$L=\mathbb Q[T]/(T^2-2)$ なので、この準同型は $T$ の像 $b$ で一意に定まり、存在条件は $b^2=2$ です。従って

$$
h_Y(\operatorname{Spec}B)=\{b\in B:b^2=2\}.
$$

$X$ 上では解はありませんが、$U=Y$ 上では $\theta,-\theta$ の二つが得られます。前講で見た[有限エタール被覆と Galois 集合の対応](../ETO2/index.md#thm-eto2-field-galois-sets)では、この二根を共役が交換します。

実際、[アフィンファイバー積の構成](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)から重なりの環は

$$
L\otimes_{\mathbb Q}L
\simeq L[T]/((T-\theta)(T+\theta))
\simeq L\times L.
$$

ここで $T$ は右側の $L$ の $\theta$ に対応します。評価写像は $T\mapsto(\theta,-\theta)$ です。$2\theta\ne0$ なので、任意の $(a,b)\in L\times L$ を実現する多項式は

$$
\frac{a+b}{2}+\frac{a-b}{2\theta}T
$$

です。評価写像は全射で、両辺は左の $L$ 上二次元（商環の基底は $1,T$）なので同型です。共役 $\sigma$ を $\sigma(\theta)=-\theta$ とすると、テンソルでの同型は $a\otimes b\mapsto(ab,a\sigma(b))$ です。

射影 $p_j$ に沿う根の制限を $p_j^*=h_Y(p_j)$ と書きます。[アフィンファイバー積の構成](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)の二つの環準同型 $b\mapsto b\otimes1$ と $b\mapsto1\otimes b$ が、根 $b$ に作用するので、

$$
p_1^*\theta=(\theta,\theta),\qquad
p_2^*\theta=(\theta,-\theta).
$$

二番目の成分が異なるため $\theta$ は整合切断でありません。$-\theta$ についても二写像は $(-\theta,-\theta)$ と $(-\theta,\theta)$ になります。[エタール被覆による層条件](#thm-eto3-cover-sheaf-test)では整合族が存在せず、$X$ 上の解がないという計算と一致します。局所的に解が存在することと、大域的に貼り合わせられることは別問題なのです。

## 4. 幾何点での茎

Zariski の近傍では $\operatorname{Spec}\mathbb Q$ の一点を細かくできません。そこで[幾何点](../ETO2/index.md#def-eto2-geometric-point) $\bar x:\operatorname{Spec}\Omega\to X$（ここでは $\Omega$ を代数閉体とする）を持ち上げたエタール近傍を考えます。近傍 $(U,\bar u)$ とは $U\to X$ がエタールで、$\bar u:\operatorname{Spec}\Omega\to U$ の合成が $\bar x$ となるものです。近傍を細かくする射は持ち上げも保存します。

二つの近傍 $(U,\bar u),(V,\bar v)$ には、[ファイバー積の普遍性](../../AG/AG3-05/index.md#def-ag3-05-fiber-product)から共通の細分 $(U\times_X V,(\bar u,\bar v))$ があります。射影 $U\times_X V\to U$ は[引き戻しによるエタール性の保存](../ETO1/index.md#prop-eto1-base-change)によりエタールであり、$U\to X$ との合成もエタールです。二つの平行な近傍の射が持ち上げで一致するなら、その一致する場所へさらに制限できます。対象 $Y\to X$ の対角射とは、恒等射の組から得る $\Delta_Y:Y\to Y\times_X Y$ です。二射の一致を調べるには、それらの組からこの対角射を引き戻します。エタール射の対角射は開埋込みなので、その場所はエタール近傍です。この対角射の性質は Stacks Project [Étale morphisms §29.37](https://stacks.math.columbia.edu/tag/02GH) を参照してください。

切断の組を共通細分上で比較します。反射性・対称性は恒等射と二近傍の交換から従います。推移性について、第一・第二の代表が近傍 $W$ で一致し、第二・第三の代表が近傍 $W'$ で一致するとします。第二の近傍を $V$ とすれば、$W\times_V W'$ に両方の持ち上げが入り、その上で第二の切断への二つの制限は合成則によって一致します。従って第一・第三の切断もそこで一致します。このように共通細分での一致は同値関係になります。

近傍を細分する射 $a:W\to U$ は切断を $F(a):F(U)\to F(W)$ に送ります。この方向の直極限とは、各近傍の切断を集め、共通細分で一致するものを同一視した集合です。

<a id="def-eto3-geometric-stalk"></a>

<!-- formal-statement-start -->
> **定義（エタール層の幾何点での茎）**
>
> $F$ を $X_{\mathrm{et}}$ 上の層、$\bar x$ を $X$ の幾何点とする。$F_{\bar x}$ は近傍 $(U,\bar u)$ と切断 $s\in F(U)$ の組の同値類全体とする。
>
> 二組は持ち上げを保存する共通の細分上で切断が一致するとき同値とする。この集合は近傍を細かくする方向の直極限である。

$$
F_{\bar x}=\varinjlim_{(U,\bar u)}F(U).
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto3-geometric-stalk -->

**定義の確認**。 $X=\operatorname{Spec}\mathbb Q$、$\Omega=\overline{\mathbb Q}$ とし、上の根の層 $h_Y$ を考えます。$\theta\in\Omega$ を選んで $L\hookrightarrow\Omega$ を固定します。$(Y,\bar u)$ の恒等射は茎の元を与え、評価すると $\theta$ です。共役射を切断に選ぶと $-\theta$ です。どの共通の細分でも幾何点での評価は保存されるので、この二元は同値になりません。一方、別の近傍で同じ値 $\theta$ を取る根は、次の命題のように共通の細分で一致します。

<!-- definition-example-end -->

<a id="prop-eto3-representable-stalk"></a>

<!-- formal-statement-start -->
> **命題（エタール対象が表す層の茎）**
>
> $Y\to X$ がエタール射で、$\bar x:\operatorname{Spec}\Omega\to X$ が幾何点なら、幾何点で評価する写像は全単射を与える。

$$
(h_Y)_{\bar x}\simeq
\operatorname{Hom}_X(\operatorname{Spec}\Omega,Y).
$$
<!-- formal-statement-end -->

核心は、幾何点での値そのものを持ち上げとする近傍 $Y$ が使えることです。

<!-- proof-start -->
### 証明

代表 $(U,\bar u,s:U\to Y)$ を $s\bar u$ に送ります。共通細分で一致する二切断はその細分の幾何点で同じ値を取るので well-defined です。

任意の $\bar y:\operatorname{Spec}\Omega\to Y$ が $\bar x$ 上にあるとき、$(Y,\bar y,1_Y)$ がその逆像を与えます。従って全射です。

同じ値を取る代表 $(U,\bar u,s),(V,\bar v,t)$ を考えます。[ファイバー積](../../AG/AG3-05/index.md#def-ag3-05-fiber-product) $W=U\times_X V$ 上に $s p_1,t p_2:W\to Y$ があり、持ち上げ $(\bar u,\bar v)$ では等しい。二写像が一致する場所は対角射 $Y\to Y\times_X Y$ の引き戻しで、対角射が開埋込みなので $W$ の開部分です。この開部分は持ち上げを含むエタール近傍であり、そこでは二切断が一致します。[茎の定義](#def-eto3-geometric-stalk)から二代表は同値であり、単射性も成立します。
<!-- proof-end -->

特に上の根の層では茎は $\{\theta,-\theta\}$ です。大域切断は空でした。茎は大域切断よりも細かい情報を持つことが分かります。

層の射とは、各対象の写像がすべての制限と交換する自然変換です。従って茎の写像も切断の代表にこの写像を適用して定まります。次の一般定理を引用します。

<a id="thm-eto3-geometric-stalk-detection"></a>

<!-- formal-statement-start -->
> **定理（幾何点の茎による層の同型判定）**
>
> スキーム $X$ の小エタールsite上の集合値の層の射 $F\to G$ が同型であるための必要十分条件は、すべての幾何点 $\bar x$ で誘導される写像 $F_{\bar x}\to G_{\bar x}$ が全単射となることである。
<!-- formal-statement-end -->

引用：Stacks Project, [Theorem 59.29.10](https://stacks.math.columbia.edu/tag/03PU)。幾何点で層の射の同型を検出できる性質を保守性といいます。本講では一般の点の理論の証明を展開せず、この定理を使います。集合値の層の場合の論証は、茎での一致を共通細分での一致に直し、全ての点を覆う近傍で層条件を適用するというものです。全ての茎で全単射なら、まず茎での単射性と層条件で各対象上の単射性を得ます。次に各点の上で切断の局所的な逆像を取り、単射性を重なり上で使ってその逆像を貼り合わせます。これは茎の集合の濃度が一致するだけで同型だという主張ではありません。比較する層の射が必要です。

## 5. 定数層・局所定数層

集合 $M$ の値を各近傍に割り当てるだけでは、非連結な近傍の成分ごとに違う値を選べません。例えば二点の直和上では二つの値が独立です。定数前層に局所的な貼り合わせを加えて層にする操作が、[二重plusによる層の構成](../../../基礎論系/CATB/CATB5-04/index.md#thm-catb5-04-double-plus)で学んだ層化です。

<a id="def-eto3-constant-sheaf"></a>

<!-- formal-statement-start -->
> **定義（エタール定数層）**
>
> スキーム $X$ と集合 $M$ に対し、各対象に $M$、各射に恒等写像を割り当てる前層を層化したものをエタール定数層 $\underline M_X$ とする。
<!-- formal-statement-end -->

[二重plusによる層の構成](../../../基礎論系/CATB/CATB5-04/index.md#thm-catb5-04-double-plus)で層化できます。具体的に $\underline M_X$ は $X$ の $M$ 個のコピーの直和 $\coprod_{m\in M}X$ が表す層です。切断は $U$ を互いに素な開閉部分へ分け、各部分にラベル $m$ を付けることと同値です。各点の開近傍で一定となるラベル付けを、局所定数写像といいます。

この表現を確かめます。定数前層を $P$ とし、直和が表す層を $H$ とします。$P\to H$ はラベル $m$ を第 $m$ コピーへの写像に送ります。

任意の $H$ の切断は、コピーの逆像である開部分の被覆上で一定のラベルを持ちます。二つの異なるラベルが $H(U)$ で一致するのは $U$ が空の場合だけで、そのとき空被覆で一致します。

[標準写像の局所一致と局所表示](../../../基礎論系/CATB/CATB5-04/index.md#prop-catb5-04-local-representation)を二度使うと、$P^{++}$ の切断は局所的に $P$ のラベルから来ます。これらのラベルが $H$ で一致するなら空でない重なりで同じラベルとなり、空の重なりでは $P^{++}$ が層なので一致します。

具体的に、$H$ の切断からラベルを取る開被覆上では、各ラベルの $P^{++}$ への像が重なりで一致します。[エタール被覆による層条件](#thm-eto3-cover-sheaf-test)でこれらを貼り合わせると $P^{++}$ の切断を得ます。

逆に二つの $P^{++}$ の切断が同じ $H$ の切断に写るなら、両者をラベルで表示できる被覆の共通細分上で一致し、層条件の一意性から元の切断も一致します。

従って $P^{++}\to H$ は各対象で全単射です。これは空集合 $M$ の場合も含みます（Stacks Project, [Examples of sheaves §59.23](https://stacks.math.columbia.edu/tag/03YZ)）。

<!-- definition-example-start: def-eto3-constant-sheaf -->

**定義の確認**。 $M=\{0,1\}$、$U=X\amalg X$、$X=\operatorname{Spec}k$ とします。二成分上ではそれぞれ二通りで、交差は空です。[エタール被覆による層条件](#thm-eto3-cover-sheaf-test)により二成分の値が独立に貼り合わされ、切断は $(0,0),(0,1),(1,0),(1,1)$ の四つです。定数前層の $M$ からは対角の二つしか出ません。層化が不足する二つの切断を補います。

<!-- definition-example-end -->

あるエタール近傍に移ると定数層になる、という条件を考えます。$F$ のエタール対象 $V$ への制限は、$V$ 上のエタール対象 $W$ を $X$ 上の対象として $F(W)$ を取る操作です。

<a id="def-eto3-locally-constant"></a>

<!-- formal-statement-start -->
> **定義（有限局所定数エタール層）**
>
> $X_{\mathrm{et}}$ 上の集合値の層 $F$ が有限局所定数であるとは、エタール被覆 $(V_i\to X)$ が存在し、各 $V_i$ への制限がある有限集合 $M_i$ の定数層 $\underline{M_i}_{V_i}$ と同型となることをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto3-locally-constant -->

**定義の確認**。 $X=\operatorname{Spec}\mathbb Q$ の根の層 $h_Y$ では $V=Y=\operatorname{Spec}L$ がエタール被覆です。[第3節の環の分解](#eto3-root-overlap)から $Y\times_X V\simeq V\amalg V$ です。任意の $V$ 上の対象 $W$ で、[ファイバー積の普遍性](../../AG/AG3-05/index.md#def-ag3-05-fiber-product)により

$$
\operatorname{Hom}_X(W,Y)
\simeq\operatorname{Hom}_V(W,Y\times_X V)
$$

となります。右辺は二つのラベルへの局所定数写像の集合なので $h_Y|_V\simeq\underline{\{1,2\}}_V$ です。同型は前合成と交換するため層の同型です。これで有限性と局所定数性を確認できました。元の層が定数層であると仮定すると、[エタール対象が表す層の茎](#prop-eto3-representable-stalk)を $X$ のコピーの直和に適用して、そのラベル集合は二元でなければなりません。しかし $h_Y(X)$ は空であり、二元定数層は $X$ 上に二つの切断を持ちます。従って定数層ではありません。

<!-- definition-example-end -->

一般に有限エタール射が表す層は有限局所定数で、逆も成立します（Stacks Project, [Lemma 59.64.4](https://stacks.math.columbia.edu/tag/03RV)）。この一般の降下定理は引用し、前講の[有限エタール被覆のエタール基本群による分類](../ETO2/index.md#thm-eto2-galois-category)が、空でない連結スキーム $X$ と幾何点を選んだ場合には、有限局所定数層の分類にもなることを得ます。

## 6. 場所ごとに根の個数が変わるとき

例えば $X=\operatorname{Spec}k[t]$ では、$t=0$ の点と $t$ が単元となる開部分を分けられます。こうした有限個の部分ごとの振る舞いを記録するのが構成可能性です。ここでは Noetherian スキーム（有限個のアフィン開で覆え、それらの座標環が[Noether環](../../AG/AG1-05/index.md#def-ag1-05-noetherian-ring)、すなわち[任意のイデアルが有限生成](../../AG/AG1-05/index.md#prop-ag1-05-acc-finite-generation)であるもの）に限定します。

任意の部分スキーム $i:Z\to X$ に層を引き戻す操作を $i^{-1}F$ と書きます。これはスキームの射に付随する逆像層です。一般構成は Stacks Project, [Inverse image §59.36](https://stacks.math.columbia.edu/tag/03PZ) を引用し、本講で必要なのはエタール対象 $Y$ の場合です。[Lemma 59.36.2(4)](https://stacks.math.columbia.edu/tag/03Q1) を適用すると、表現対象は [スキームの引き戻し](../../AG/AG3-05/index.md#def-ag3-05-base-change) で与えられ、

$$
i^{-1}h_Y\simeq h_{Y\times_X Z}.
$$

という同型が得られます。右辺の $h$ は基底 $Z$ 上の表現可能層を意味します。$i^{-1}$ は層の逆像を表し、切断集合の単純な逆像ではありません。[Lemma 59.36.2(3)](https://stacks.math.columbia.edu/tag/03Q1) により、$Z$ の幾何点 $\bar z$ での茎は $(i^{-1}F)_{\bar z}\simeq F_{i\circ\bar z}$ となります。

局所閉部分とは開部分と閉部分の交差として表される部分です。そのような部分にスキーム構造を入れた局所閉部分スキームを使い、台空間を分割します。

<a id="def-eto3-constructible"></a>

<!-- formal-statement-start -->
> **定義（構成可能エタール層）**
>
> Noetherian スキーム $X$ 上の集合値エタール層 $F$ が構成可能であるとは、$X$ を有限個の互いに素な局所閉部分スキーム $X_i$ に分割でき、各 $X_i$ への逆像層が有限局所定数となることをいう。
>
> 局所閉とは開部分と閉部分の交差として表されることをいう。分割は台空間の分割であって、スキームが直和に分解されることまでは要求しない。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto3-constructible -->

**定義の確認**。 $X=\operatorname{Spec}k[t]$、$Y=D(t)$ とし、開埋込みが表す層 $h_Y$ を取ります。

[Hilbertの基底定理](../../AG/AG1-05/index.md#thm-ag1-05-hilbert-basis)により $k[t]$ は Noether 環なので $X$ は Noetherian です。

$D(t)$ は $t$ を含まない素イデアルの開部分、$V(t)$ は $t$ を含む素イデアルの閉部分です。

分割は $D(t)$ と閉点 $Z=V(t)=\operatorname{Spec}k$ の二つです。

前者への[スキームの引き戻し](../../AG/AG3-05/index.md#def-ag3-05-base-change)では $Y\times_X D(t)=D(t)$、後者では

$$
k[t,t^{-1}]\otimes_{k[t]}k
\simeq k[u]/(0u-1)=0.
$$

従って逆像層は前者で一元集合、後者で空集合の[定数層](#def-eto3-constant-sheaf)です。それぞれ恒等射による被覆を取れば有限局所定数性を満たします。二つの部分は局所閉で互いに素で、合併が全体、どちらの定数集合も有限です。構成可能性を満たします。

<!-- definition-example-end -->

この層は有限局所定数ではありません。もしそうなら原点を覆うエタール近傍 $V$ 上で定数層となるはずです。原点上の茎は空なのでその定数集合は空です。

しかしエタール射は開写像です（Stacks Project, [Étale morphisms §29.37](https://stacks.math.columbia.edu/tag/02GH)）。

原点 $(t)$ を含む開集合は零イデアル $(0)$ に対応する生成点も含みます。

実際、原点を含む基本開集合 $D(f)$ を取れば $f\notin(t)$、従って $f\ne0$ なので $(0)\in D(f)$ です。

よって $V$ の像には生成点が含まれます。その生成点の上の幾何点では[エタール対象が表す層の茎](#prop-eto3-representable-stalk)が一元集合です。

空集合の定数層の茎が一元集合になることはありません。従って局所定数性は成立しません。

構成可能性は、どの点でも茎が有限という条件に加えて、有限個の部分で局所的な振る舞いを制御する条件です。次講以降では集合に加法を入れて、各対象の切断がアーベル群となり、制限が群準同型である層を扱います。例えば有限アーベル群の定数層ではラベルの加法を各点で行います。貼り合わせ条件は台集合について確認できます。

## 7. 演習

### ETO3-A1 被覆と開集合

- Level: A

$X=\operatorname{Spec}\mathbb R$ に対し、$\operatorname{Spec}\mathbb C\to X$ はエタール被覆か。Zariski 開被覆で同じ近傍を取れるか。

<!-- solution-start -->
**詳細解答**

$\mathbb C=\mathbb R[T]/(T^2+1)$ と書ける。$T$ の像を $i$ とすれば

$$
(2i)(-i/2)=1.
$$

従って[標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale)によりエタール。両者は体のスペクトルで各一点、射の像が全体なので[小エタールsiteの定義](#def-eto3-small-etale-site)の被覆となる。

$X$ の非空開集合は $X$ 自身だけで、その構造環は $\mathbb R$ であり $\mathbb C$ にはならない。
<!-- solution-end -->

### ETO3-A2 空の対象

- Level: A

層 $F$ の空スキームでの値を求めよ。二元集合を常に割り当てる定数前層は層か。

<!-- solution-start -->
**詳細解答**

空スキームは空族で被覆できる。[エタール被覆による層条件](#thm-eto3-cover-sheaf-test)の右辺には成分が一つもなく、空の族ただ一つがある。従って $F(\varnothing)$ は一元集合でなければならない。二元集合を割り当てる前層はこの写像が単射でないため層ではない。
<!-- solution-end -->

### ETO3-A3 定数層の切断数

- Level: A

$X=\operatorname{Spec}k$、$U=X\amalg X\amalg X$ とする。三元集合 $M$ の定数層について $\underline M_X(U)$ とその濃度を求めよ。

<!-- solution-start -->
**詳細解答**

三成分はそれぞれ連結で一つのラベルしか選べない。[エタール定数層](#def-eto3-constant-sheaf)の直和表示により、切断は成分ごとのラベル $(m_1,m_2,m_3)$ と同値。交差は空なので整合条件は追加の制約を与えない。従って $M^3$ であり濃度は $3^3=27$。
<!-- solution-end -->

### ETO3-A4 茎の値

- Level: A

$X=\operatorname{Spec}\mathbb R$、$Y=\operatorname{Spec}\mathbb C$ とする。$\Omega=\mathbb C$ の幾何点で $(h_Y)_{\bar x}$ を計算せよ。

<!-- solution-start -->
**詳細解答**

演習 ETO3-A1 の計算 $(2i)(-i/2)=1$ より $Y\to X$ はエタールなので[エタール対象が表す層の茎](#prop-eto3-representable-stalk)が適用できる。右辺は $\mathbb R$-代数準同型 $\mathbb C\to\mathbb C$ の集合で、$i$ の像は $z^2+1=0$ を満たす。根は $i,-i$ だけで、両方が恒等写像と共役写像を定める。従って茎は二元集合である。
<!-- solution-end -->

### ETO3-A5 同型判定の誤用

- Level: A

$X=\operatorname{Spec}k$ 上の二元集合の定数層から自身への、常に同じラベルを返す射は同型か。

<!-- solution-start -->
**詳細解答**

[定数層](#def-eto3-constant-sheaf)は二つのコピーの直和が表す層であり、開埋込みの各コピー上でエタールです。幾何点での茎は[エタール対象が表す層の茎](#prop-eto3-representable-stalk)により二つのコピーへの持ち上げ二個である。誘導写像はその二元を一元に送るため単射でない。[幾何点の茎による層の同型判定](#thm-eto3-geometric-stalk-detection)により同型でない。両茎の濃度が同じでも射が全単射でなければならない。
<!-- solution-end -->

### ETO3-B1 自分自身との重なり

- Level: B

$L=\mathbb Q(\sqrt3)$、$\theta=\sqrt3$ とする。$X=\operatorname{Spec}\mathbb Q$、$U=\operatorname{Spec}L$ とし、$T^2=3$ の根の層の切断 $\theta$ が $U\to X$ で整合するか調べよ。

<!-- solution-start -->
**詳細解答**

$(2\theta)(\theta/6)=1$ なので [標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale)によりエタール、体のスペクトル間の射なので被覆である。

[アフィンファイバー積の構成](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)で環は $L[T]/(T^2-3)$。$T$ は右因子の $\theta$ の像である。評価 $T\mapsto(\theta,-\theta)$ によって $L\times L$ に写る。任意の $(a,b)$ は

$$
\frac{a+b}{2}+\frac{a-b}{2\theta}T
$$

の評価なので全射、両辺が左の $L$ 上二次元（商環の基底は $1,T$）のため同型である。左因子からの引き戻しは $(\theta,\theta)$、右因子からは $(\theta,-\theta)$ となり不一致。従って[エタール被覆による層条件](#thm-eto3-cover-sheaf-test)で整合しない。一つの射だけの被覆でも $i=j$ を省けない。
<!-- solution-end -->

### ETO3-B2 体上で局所定数になる三根

- Level: B

$k=\mathbb Q$、$X=\operatorname{Spec}k$、$L$ を $T^3-2$ の分裂体とする。$Y=\operatorname{Spec}(k[T]/(T^3-2))$ が表す層が有限局所定数であることを示し、大域切断数と幾何点での茎の濃度を求めよ。

<!-- solution-start -->
**詳細解答**

$T^3-2$ は重根を持たない。根 $a$ では $a^3=2$ より $a\ne0$、従って導関数 $3a^2\ne0$ である。環内でも $(3T^2)(T/6)=1$ なので[標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale)から $Y$ はエタールである。

分裂体 $L/k$ は有限分離拡大なので[体上の有限エタール代数の分類](../ETO2/index.md#thm-eto2-field-algebra)により $V=\operatorname{Spec}L\to X$ はエタール、非空なので被覆である。三根を $a_1,a_2,a_3$ とすれば[アフィンファイバー積の構成](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)で

$$
L[T]/(T^3-2)
=L[T]/\left(\prod_{j=1}^3(T-a_j)\right)
\simeq L^3.
$$

相異なる根の差 $a_j-a_h$ は $j\ne h$ のとき非零である。評価写像は多項式の類を三根で評価する写像であり、任意の $(b_1,b_2,b_3)\in L^3$ は次の多項式の評価で実現される。

$$
\sum_{j=1}^3 b_j\prod_{h\ne j}\frac{T-a_h}{a_j-a_h}.
$$

$T=a_i$ では $j=i$ の項だけが $b_i$ となり、他は零である。両辺が $L$ 上三次元なので評価写像は同型である。従って $Y\times_X V$ は $V$ 三個の直和で、任意の $V$ 上の対象の切断は三ラベルへの局所定数写像。有限局所定数である。

有理根 $a/b$ を既約分数（$a,b$ は非零整数）として取れば $a^3=2b^3$ となる。非零整数 $m$ に対して $v_2(m)$ を $|m|$ の素因数 $2$ の指数とする。両辺の指数を比較すると

$$
3v_2(a)=1+3v_2(b)
$$

となるが、左辺は $3$ の倍数、右辺は $3$ で割ると余り $1$ なので矛盾する。よって大域切断数は零。[エタール対象が表す層の茎](#prop-eto3-representable-stalk)から代数閉体上では三つの根があり茎は三元集合である。
<!-- solution-end -->

### ETO3-B3 茎の同値類

- Level: B

$Y\to X$ はエタールとする。同じ幾何点 $\bar x$ の二近傍で切断 $s:U\to Y,t:V\to Y$ が同じ幾何点への持ち上げを与えるとき、同値類が等しいことを共通細分で示せ。

<!-- solution-start -->
**詳細解答**

$W=U\times_X V$ とし、二近傍の持ち上げ $\bar u,\bar v$ から[ファイバー積の普遍性](../../AG/AG3-05/index.md#def-ag3-05-fiber-product)で得る幾何点 $(\bar u,\bar v)$ を取る。$p_1,p_2$ は $W$ の $U,V$ への射影である。$W$ は[エタール射の引き戻しによる保存](../ETO1/index.md#prop-eto1-base-change)と合成でエタール。

二写像 $s p_1,t p_2$ によって $W\to Y\times_X Y$ を作る。対角射はエタール射の性質から開埋込みであるため、その逆像 $W'$ は開部分である。

持ち上げでは二写像が同じなので $W'$ は指定幾何点を含む。$W'\to U,V$ は持ち上げを保存し、切断がそこで一致するため[茎の定義](#def-eto3-geometric-stalk)から同値である。
<!-- solution-end -->

### ETO3-C1 二つの部分での構成可能性

- Level: C

$k$ を標数 $2$ でない体、$X=\operatorname{Spec}k[t]$ とする。$Y=\operatorname{Spec}(k[t,t^{-1},T]/(T^2-t))$ を $X$ 上のスキームとする。

1. $Y\to X$ がエタールであることを確認せよ。
2. $D(t)$ と $V(t)$ 上で $h_Y$ が有限局所定数になることを示せ。
3. 各部分の幾何点で茎の濃度を求め、$h_Y$ が構成可能だが有限局所定数ではないことを示せ。

<!-- solution-start -->
**詳細解答**

設問1。$A=k[t,t^{-1}]$ とし、$B=A[T]/(T^2-t)$ の $T$ の像を $\theta$ とする。$(2\theta)\theta/(2t)=1$ であるから[標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale)で $B/A$ はエタール。$D(t)\to X$ も開埋込みなのでエタールであり、合成 $Y\to X$ がエタールである。

設問2。$Y\to D(t)$ の全射性を確認する。点 $x\in D(t)$ で $t$ の剰余体 $\kappa(x)$ における像を $c$ とする。[アフィンな族の点上のファイバー](../../AG/AG3-05/index.md#prop-ag3-05-fiber-coordinate)によりファイバーの環は

$$
B\otimes_A\kappa(x)\simeq\kappa(x)[T]/(T^2-c).
$$

二次式の最高次係数は $1$ なので、割り算により剰余の次数は $1$ 以下となる。非零の倍数の次数は $2$ 以上だから、基底 $1,T$ を持つ非零環であり、素点が存在する。各 $x$ に対してファイバーが非空なので全射、従ってエタール被覆である。この被覆に沿う[アフィンファイバー積の構成](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)から

$$
B\otimes_A B
\simeq B[S]/((S-\theta)(S+\theta))
\simeq B\times B.
$$

実際 $2\theta$ が単元なので二根は単元差を持ち、ここで $S$ は右因子の $\theta$ に対応する。任意の組 $(a,b)\in B\times B$ に対し

$$
\frac{a+b}{2}+\frac{a-b}{2\theta}S
$$

が $S=\theta,-\theta$ でそれぞれ $a,b$ を与える。評価の核は二つの互いに素な一次因子の積のイデアルなので同型。したがって $Y$ 上のファイバー積は $Y$ 二個の直和であり、[有限局所定数層の定義例](#def-eto3-locally-constant)と同じ普遍性によって $Y$ 上では二元定数層になる。

$V(t)$ では $t=0$ と $t^{-1}t=1$ が両立しないので[スキームの引き戻し](../../AG/AG3-05/index.md#def-ag3-05-base-change)を行った環は零環、従って空スキームを表す層、すなわち空集合の定数層になる。

設問3。[エタール対象が表す層の茎](#prop-eto3-representable-stalk)から $D(t)$ の幾何点では $t$ の値 $c\ne0$ に対し $T^2=c$ の二つの異なる根があり、茎は二元。$V(t)$ では空集合である。$k[t]$ は[Hilbertの基底定理](../../AG/AG1-05/index.md#thm-ag1-05-hilbert-basis)で Noether 環である。有限局所定数な二部分は互いに素で全体を覆い、局所閉であるから[構成可能エタール層](#def-eto3-constructible)である。

仮に有限局所定数なら原点を含むエタール近傍上で定数層になり、その定数集合は原点上の茎から空でなければならない。[第6節の開写像性と生成点の議論](#def-eto3-constructible)によりその像には生成点も含まれる。その上にある近傍の点の剰余体の代数閉包から幾何点を取ると、その茎は二元であり、空集合の定数層の茎と一致しない。これは矛盾である。従って有限局所定数ではない。
<!-- solution-end -->

## 8. 次講への接続

$F(X)$ は大域切断、$F_{\bar x}$ は幾何点の近くで見える値です。第3節では局所にある根が重なり上で一致しないため大域切断を得られませんでした。次講ではアーベル群の層について、大域切断を取る操作とその高次の障害を調べます。

参考文献：J. S. Milne, [Lectures on Étale Cohomology](https://www.jmilne.org/math/CourseNotes/lec.html), v2.21 (2013), sheaves on the étale site の節。Stacks Project, [Étale coverings](https://stacks.math.columbia.edu/tag/03PF)、[Neighborhoods, stalks and points](https://stacks.math.columbia.edu/tag/03PN)、[Locally constant sheaves](https://stacks.math.columbia.edu/tag/09Y8)、[Constructible sheaves on Noetherian schemes](https://stacks.math.columbia.edu/tag/03RY)。
