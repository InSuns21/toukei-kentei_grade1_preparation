# RHP26 階数4の例外的Galois表現

<!-- definition-example-audit: strict -->

## 1. 一般位置から外れたとき

前講の[二補助素数による付値の総和評価](../RHP25/index.md#prop-rhp25-two-primes)では、非零の整数の付値を集計して局所消失群の費用を抑えた。Adriazolaの固定稿 §17.4.1 では正符号側の例外 (II), (III) に階数4のシンプレクティック表現が現れる。一般位置の階数3の表現や、階数2の古典的保型形式の個数だけでは、これらを数えたことにならない。

本講は四つの作業を分離する。まず交代形式が変形の一次係数を制限する仕組みを確認する。次に変形環の成分を渡って保型性を伝える論理を調べる。その上で随伴表現の剛性に使う跡の条件、整数の付値を集めるための跡の分離を証明する。成分間の伝播を成立させる保型性定理自体は、線形代数や有限性だけからは出ない。

## 2. 相似因子と一次変形

係数体を標数が2でない体 $K$ とし、列ベクトル空間 $V=K^4$ の標準基底を $e_1,\ldots,e_4$ とする。

[双線形形式](../../../基礎科目/LA/LA3E/index.md#def-la3e-bilinear-form)は二つの引数それぞれについて線形な写像である。同じ定義を一般の体 $K$ に用い、$B(v,v)=0$ が全ての $v$ で成り立つものを交代形式という。

$I_m$ は $m$ 次単位行列、上付き $\mathsf T$ は転置（複素共役は取らない）とする。次の行列で形式を指定する。

$$
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},
\qquad B(u,v)=u^{\mathsf T}Jv.
$$

$J_{ij}=B(e_i,e_j)$ であり、基底展開は

$$
B(u,v)=\sum_{i,j=1}^4u_i v_jJ_{ij}=u^{\mathsf T}Jv.
$$

$J^{\mathsf T}=-J$ なのでスカラー $v^{\mathsf T}Jv$ は自身の負に等しく、標数が2でないことから零である。

[双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form)の条件は、全ての $v$ で $B(u,v)=0$ なら $u=0$ となることである。

実際、$v=e_j$ を順に代入すれば $u^{\mathsf T}J=0$、$J^2=-I_4$ から $J^{-1}=-J$ なので $u=0$。

これは[双線形形式の行列表示と非退化性](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)と同じ有限次元の議論を一般の体で実行したものである。

可逆行列 $g$ が全ての $u,v$ に対して $B(gu,gv)=\nu B(u,v)$ を満たすとき、$g$ を相似変換、非零スカラー $\nu$ を相似因子と呼ぶ。実際、

$$
B(gu,gv)-\nu B(u,v)=u^{\mathsf T}(g^{\mathsf T}Jg-\nu J)v.
$$

右辺が全ての $u,v$ で零である条件は $u=e_i,v=e_j$ を代入すれば行列の全成分が零になる条件と同値である。

数体 $F$ の絶対Galois群 $G_F=\operatorname{Gal}(\overline F/F)$ にはRHP24第1節と同じ射有限位相を入れる。[Tate加群のGalois表現](../../BSD/BSD8/index.md#def-bsd8-galois-representation)と同様、有限次元の位相体上の連続線形作用を基底で行列に直す。$\operatorname{GL}_4(K)$ は可逆行列全体、$K^\times$ は非零元の乗法群である。指標とはここでは乗法群への連続群準同型をいう。

<a id="def-rhp26-similitude"></a>

<!-- formal-statement-start -->
> **定義（階数4の相似因子つきGalois表現）**
>
> 数体 $F$ の絶対Galois群 $G_F$ と、標数が2でない位相体 $K$ を取る。連続準同型 $\rho:G_F\to\operatorname{GL}_4(K)$ が、連続な指標 $\nu:G_F\to K^\times$ に対して

$$
\rho(g)^{\mathsf T}J\rho(g)=\nu(g)J\quad(g\in G_F)
$$

> を満たすとき、相似因子 $\nu$ をもつ階数4のシンプレクティックGalois表現とする。ここで $J$ は上記の非退化交代形式の行列である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp26-similitude -->
**定義の確認**

$K=\mathbb Q_\ell$（$\ell$ は奇素数）、$\chi:G_{\mathbb Q}\to\mathbb Z_\ell^\times$ を[円分指標](../../BSD/BSD8/index.md#def-bsd8-cyclotomic-character)とする。$\operatorname{diag}$ は指定した対角成分以外を零とする行列を表す。指標は群の積を体の乗法に移すので

$$
\rho(g)=\operatorname{diag}(\chi(g),1,\chi(g)^{-1},1)
$$

は $\rho(gh)=\rho(g)\rho(h)$ を成分ごとに満たし、$\chi$ とその逆数の連続性から連続である。各対角成分は非零なので可逆である。対角行列 $D=\operatorname{diag}(d_1,\ldots,d_4)$ では

$$
(D^{\mathsf T}JD)_{ij}=d_iJ_{ij}d_j
$$

となる。$J$ の非零成分は $(1,3),(3,1),(2,4),(4,2)$ に限られるから、$\rho(g)$ の場合は $\chi(g)\chi(g)^{-1}=1$ と $1\cdot1=1$ がそれぞれの組に掛かる。よって $\rho(g)^{\mathsf T}J\rho(g)=J$、恒等的に1の連続指標 $\nu$ が[定義](#def-rhp26-similitude)の条件を満たす。この表現は四つの座標直線を保存するので可約であり、定義には既約性が含まれない。
<!-- definition-example-end -->

この行列条件を満たす行列群が $\operatorname{GSp}_4(K)$、倍率1の部分群が $\operatorname{Sp}_4(K)$ である。倍率の一意性は $J$ が可逆であることから従い、積の倍率は二つの倍率の積になる。係数が整数環 $\mathcal O$ なら、格子 $\mathcal O^4$ を保存する表現をその極大イデアルで還元して残余表現を得る。元の表現が既約でも残余表現が既約とは限らないので、残余既約性を要求する持上げ定理の仮定を省いてはいけない。

次に $M_4(K)$ を全 $4\times4$ 行列の空間とし、交代形式に関する随伴を $X^\dagger=J^{-1}X^{\mathsf T}J$ と置く。$JX^\dagger=X^{\mathsf T}J$ なので

$$
B(Xu,v)=u^{\mathsf T}X^{\mathsf T}Jv
=u^{\mathsf T}JX^\dagger v=B(u,X^\dagger v).
$$

これは Hermitian 随伴とは異なる。線形射影とは二度作用させても一度と同じ線形写像である。一次変形には[一次Galois変形](../RHP24/index.md#def-rhp24-first-order)と同じ二重数環 $K[\epsilon]/(\epsilon^2)$ を使う。$\epsilon$ は微分演算子ではなく平方が零の形式変数で、各元は一意に $a+\epsilon b$ と書ける。ここでは $K$ に還元すると元の表現になる変形を考える。

<a id="prop-rhp26-adjoint-projection"></a>

<!-- formal-statement-start -->
> **命題（交代形式に関する随伴射影）**
>
> 標数が2でない体 $K$、上記の行列 $J$ に対し

$$
P(X)=\frac{X-X^\dagger}{2}
$$

> は $M_4(K)$ から部分空間 $\mathfrak{sp}_4(K)=\{X:X^\dagger=-X\}$ への線形射影である。相似変換による共役と可換であり、この部分空間の次元は10である。さらに相似因子を固定した一次変形の行列係数はこの部分空間に属する。
<!-- formal-statement-end -->

### 証明の見取り図

随伴を2回取ると元へ戻る。負符号の部分だけを取り出す射影を作り、交代形式の保存条件を一次まで展開する。

<!-- proof-start -->
### 証明

$J^{\mathsf T}=-J$ から $(J^{-1})^{\mathsf T}=-J^{-1}$ であるので

$$
(X^\dagger)^\dagger
=J^{-1}J^{\mathsf T}X(J^{-1})^{\mathsf T}J=X.
$$

随伴は $K$ 線形なので $P$ も線形である。

$$
P(X)^\dagger=(X^\dagger-X)/2=-P(X).
$$

逆に $Y^\dagger=-Y$ なら $P(Y)=(Y+Y)/2=Y$ である。従って像は指定の部分空間そのもので、$P^2=P$。

$g^{\mathsf T}Jg=\nu J$ なら $g^\dagger g=\nu I_4$、$g^\dagger=\nu g^{-1}$。積の随伴は積の順序を逆にするので

$$
(gXg^{-1})^\dagger
=(g^\dagger)^{-1}X^\dagger g^\dagger
=gX^\dagger g^{-1}.
$$

従って $P(gXg^{-1})=gP(X)g^{-1}$ である。

負符号の随伴条件は左から $J$ を掛けると $X^{\mathsf T}J+JX=0$ と同値になる。各ブロックを $2\times2$ として

$$
X=\begin{pmatrix}A&B\\ C&D\end{pmatrix}
$$

と書くと

$$
X^{\mathsf T}J=\begin{pmatrix}-C^{\mathsf T}&A^{\mathsf T}\\-D^{\mathsf T}&B^{\mathsf T}\end{pmatrix},
\quad JX=\begin{pmatrix}C&D\\-A&-B\end{pmatrix}
$$

である。従って

$$
X^{\mathsf T}J+JX
=\begin{pmatrix}
C-C^{\mathsf T}&D+A^{\mathsf T}\\
-D^{\mathsf T}-A&B^{\mathsf T}-B
\end{pmatrix}.
$$

したがって零になる条件は $C=C^{\mathsf T}$、$B=B^{\mathsf T}$、$D=-A^{\mathsf T}$。$A$ に4、対称行列 $B,C$ に各3個の独立成分があり次元は $4+3+3=10$ である。

最後に固定した相似因子 $\nu$ をもつ表現 $\rho$ の一次変形を

$$
\widetilde\rho(h)=(I_4+\epsilon X(h))\rho(h)
$$

と書く。[一次変形と随伴作用の第1コホモロジー](../RHP24/index.md#thm-rhp24-tangent)と同じ展開を用いると、相似条件の左辺は

$$
\rho(h)^{\mathsf T}
\bigl(J+\epsilon(X(h)^{\mathsf T}J+JX(h))\bigr)\rho(h).
$$

定数項は $\nu(h)J$ であり、相似因子を変えない条件は一次項が零であること。$\rho(h)$ は可逆なので $X(h)^{\mathsf T}J+JX(h)=0$ と同値である。これが $X(h)^\dagger=-X(h)$ である。
<!-- proof-end -->

例えば $X=\operatorname{diag}(1,2,3,4)$ の随伴は $\operatorname{diag}(3,4,1,2)$ なので $P(X)=\operatorname{diag}(-1,-1,1,1)$。一方、$X=I_4$ なら射影は零である。倍率も一次に動かすときは $X^\dagger+X=cI_4$ となる。このとき $X=P(X)+(c/2)I_4$ であり、次元は11になる。倍率を固定するか否かで一つ自由度が異なる。

## 3. 保型性はどの成分に成立するのか

RHP24の[一次Galois変形](../RHP24/index.md#def-rhp24-first-order)では一つの表現の近くにある変形を扱った。高次の変形を一括して記述する変形環 $A$ が存在すると仮定すると、係数体への準同型の核として素イデアル $\mathfrak p$ が現れる。以下では $A$ を可換Noether環（イデアルが有限生成である環）とする。

素イデアルとは商環が整域となる真のイデアルである。素スペクトル $\operatorname{Spec}A$ は素イデアルの集合であり、イデアル $I$ を含む素イデアル全体を閉集合 $V(I)$ とする。

ここでの $V(I)$ は第2節のベクトル空間 $V$ ではない。素イデアル $\mathfrak q$ に対する閉集合 $V(\mathfrak q)$ は $\mathfrak q$ を含む素イデアル全体である。

最小素イデアルとは他の素イデアルを真に含まない素イデアルであり、$V(\mathfrak q)$ は環の素スペクトルの既約成分を表す。点 $\mathfrak p$ を通る成分は $\mathfrak q\subseteq\mathfrak p$ のものになる。

保型点を切り出すイデアルを $J_{\mathrm{aut}}$ とする。成分全体がこの閉集合に含まれる条件は $J_{\mathrm{aut}}\subseteq\mathfrak q$ である。実際、成分の一般点 $\mathfrak q$ がその閉集合に含まれることと同値である。

異なる二成分が交わることと、片方が保型ならもう片方も保型になることは違う。後者には交差で保型性を移す数学的な主張が必要である。成分を頂点とし、両方向の伝播が証明された組だけを辺として結んだ有限無向グラフを考える。

<a id="prop-rhp26-component-chain"></a>

<!-- formal-statement-start -->
> **命題（成分鎖による保型性の伝播）**
>
> 可換Noether環 $A$、イデアル $J_{\mathrm{aut}}$、素イデアル $\mathfrak p$ を取る。$\mathfrak p$ に含まれる最小素イデアルを頂点とする有限無向グラフが連結と仮定する。各辺 $(\mathfrak q,\mathfrak q')$ で

$$
J_{\mathrm{aut}}\subseteq\mathfrak q
\ \Longleftrightarrow\
J_{\mathrm{aut}}\subseteq\mathfrak q'
$$

> が成り立ち、少なくとも一つの頂点 $\mathfrak q_0$ が $J_{\mathrm{aut}}\subseteq\mathfrak q_0$ を満たすとき、全頂点でこの包含が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

連結性が鎖を供給し、各辺での包含の伝播が帰納法を可能にする。二つの仮定の役割は別である。

<!-- proof-start -->
### 証明

任意の頂点 $\mathfrak q$ を取る。連結性から有限列 $\mathfrak q_0,\ldots,\mathfrak q_m=\mathfrak q$ があり、各連続二頂点は辺で結ばれている。$i=0$ の包含は仮定。$J_{\mathrm{aut}}\subseteq\mathfrak q_i$ が成り立つとすると、辺に課した含意の一方向により $J_{\mathrm{aut}}\subseteq\mathfrak q_{i+1}$。帰納法で $i=m$ に達する。$\mathfrak q$ は任意である。
<!-- proof-end -->

反例を具体的に見る。$A=K[x,y]/(xy)$、$\mathfrak p=(x,y)$、$\mathfrak q_1=(x)$、$\mathfrak q_2=(y)$、$J_{\mathrm{aut}}=(x)$ とする。

二つの商はそれぞれ $K[y]$ と $K[x]$ で整域だから $\mathfrak q_1,\mathfrak q_2$ は素イデアルである。$xy=0$ により任意の素イデアルは $x$ または $y$ を含むので、これらは最小素イデアルの全てである。

両成分は原点 $\mathfrak p$ で交わる。

ところが $J_{\mathrm{aut}}\subseteq\mathfrak q_1$ でありながら $x$ は $A/(y)=K[x]$ で非零だから $J_{\mathrm{aut}}\not\subseteq\mathfrak q_2$。交差点が保型であっても伝播の辺にはならない。

さらに $A$ は $K[t]$ 上 $t=x+y$ で有限加群である。実際 $y=t-x$、$x^2=tx$ から $A$ は $1,x$ で生成される。従って重みを表す環に有限であることを追加しても、この反例は消えない。

Taylor–Wiles型のパッチングでは、補助レベルの変形環とHecke作用を持つ加群を共通の環で比較し、変形環の各成分における保型加群の非零性を調べる。ここでいうパッチングとは、補助素数を導入した有限段階の変形問題と加群を整合的に組み合わせる方法である。加群の非零性を一つの点で知るだけでは、別の点の加群や別の変形条件に移せない。共通の基底環・局所型・支持（局所化が非零となる素イデアルの集合）と交差の論証を要する。

## 4. 随伴表現の跡の検出

階数4の変形の剛性には、許容された一次変形が零かを調べることが必要になる。[交代形式に関する随伴射影](#prop-rhp26-adjoint-projection)により固定倍率の場合は随伴作用を $M_4(K)$ から $\mathfrak{sp}_4(K)$ に制限できる。随伴作用は $X$ を $gXg^{-1}$ に移す共役作用であり、行列の随伴 $X^\dagger$ とは区別する。保型な点での随伴Selmer群の消失を使う定理には、表現の像に関する条件もある。その一部に現れる跡の検出機構を証明する。

$K$ はここでは代数閉体、標数0とし、$n\ge1$、$H$ を $\operatorname{GL}_n(K)$ の部分群とする。

$M_n(K)$ は全 $n\times n$ 行列の空間、$\operatorname{tr}$ は対角成分の和、$E_{ij}$ は第 $i$ 行第 $j$ 列だけが1の行列単位である。

線形包とは有限個の $K$ 線形結合で得られる空間を指す。正則半単純な元とはここでは $n$ 個の相異なる固有値を持つ元を指す。

Zariski閉集合とは多項式方程式で定まる集合で、稠密とは閉包が全体になることである。

共役作用の下で保たれる部分空間 $U\subset M_n(K)$ が非零なら、何らかの固有空間への射影によってその元を検出したい。

<a id="prop-rhp26-trace-detection"></a>

<!-- formal-statement-start -->
> **命題（正則半単純元による跡の検出）**
>
> 標数0の代数閉体 $K$ と部分群 $H\subset\operatorname{GL}_n(K)$ を取る。$H$ の線形包が $M_n(K)$ であり、$H$ の正則半単純元の集合が $H$ のZariski閉包で稠密と仮定する。
>
> 任意の非零部分空間 $U\subset M_n(K)$ に対して、ある正則半単純元 $h\in H$、その固有値 $\alpha$、ある $u\in U$ が存在して

$$
\operatorname{tr}(e_{h,\alpha}u)\ne0
$$

> となる。ここで $e_{h,\alpha}$ は $h$ の $\alpha$ 固有空間への、他の固有空間に沿った射影である。
<!-- formal-statement-end -->

### 証明の見取り図

全ての固有空間射影との跡が零なら、その線形結合である $h$ との跡も零になる。稠密性と線形包の仮定で全行列へ広げると、元自身が零になってしまう。

<!-- proof-start -->
### 証明

RHP23の[点分離からの固有射影](../RHP23/index.md#lem-rhp23-splitting)と同じく、他の固有値で零となる多項式を作る。ここでは整数格子への作用ではなく体上の行列を扱う。相異なる $n$ 個の固有値を持つため固有ベクトルの基底が取れる。正則半単純元 $h$ の各固有値 $\alpha$ に対して、積は $\alpha$ 以外の全固有値 $\beta$ を動かし、$h$ と $\alpha$ は固定する。

$$
e_{h,\alpha}=\prod_{\beta\ne\alpha}
\frac{h-\beta I_n}{\alpha-\beta}
$$

である。分母は非零であり、$\gamma$ 固有ベクトルに作用させると $\gamma=\alpha$ の場合1、それ以外では因子 $\beta=\gamma$ が零となる。よってこれは所望の射影である。固有ベクトルの基底上で確認すると

$$
h=\sum_\alpha\alpha e_{h,\alpha}.
$$

反対に全ての $h,\alpha,u$ で $\operatorname{tr}(e_{h,\alpha}u)=0$ と仮定する。

$u\in U$ を固定し、上の分解と線形性から $\operatorname{tr}(hu)=0$ を得る。

行列 $h$ の成分の一次多項式 $h\mapsto\operatorname{tr}(hu)$ の零集合は閉集合であり、稠密性により $H$ 全体を含む。

線形包の仮定から任意の $X\in M_n(K)$ で $\operatorname{tr}(Xu)=0$ である。

行列単位 $E_{ij}$ を入れる。$(E_{ij}u)_{ab}=\delta_{ai}u_{jb}$（$\delta_{ai}$ は $a=i$ のとき1、他は0）なので

$$
\operatorname{tr}(E_{ij}u)
=\sum_{a=1}^n\delta_{ai}u_{ja}=u_{ji}.
$$

これは全ての $i,j$ で零だから全成分が零である。$u$ は任意であり $U=0$ となって矛盾する。
<!-- proof-end -->

例えば $n=4$、$h=\operatorname{diag}(2,3,1/2,1/3)$ は倍率1で、四固有値は相異なる。$\alpha=2$ に対して $e_{h,2}=E_{11}$ である。$u=\operatorname{diag}(1,0,-1,0)$ は前節のブロック条件を満たすので固定倍率の一次係数に属し、$\operatorname{tr}(e_{h,2}u)=1$。一方 $U=K E_{12}$ と対角行列のみの群を取ると全射影との跡は零になる。後者では群の線形包が対角行列に限られるため、命題を適用できない。

固定稿 §17.4.1 では、円分指標の核への制限像 $H$ に対してこの検出を行い、共役作用の非零単純部分空間（非自明な真の不変部分空間を持たない部分空間）に適用する。Newton–Thorneの随伴Selmer消失に関する定理で現れる像の条件のうち跡の部分を確認する論法である。線形包と稠密性は入力であり、残余可約な表現の全てに自動成立するものではない。

Newton–Thorne の[出版版](https://ems.press/content/serial-article-files/32858)（JEMS 25, 1920, 1940）の Definition 2.23 では、$\ell$ 進係数体 $E$ の整数環を $\mathcal O$ とし、部分群 $H\subset\operatorname{GL}_n(\mathcal O)$ の enormous 性を考える。

随伴作用を持つ $M_n(E)$ の各非零単純部分加群 $U$ に対し、相異なる $n$ 個の固有値を $E$ 内に持つ元 $h\in H$ と、その固有値 $\alpha$ が存在して、次を満たすことが条件である。

$$
\operatorname{tr}(e_{h,\alpha}U)\ne0.
$$

係数体で固有値が分解する条件は Lemma 2.22 とその前提を参照する。本講の命題は係数を分解する体へ拡大して用いる十分条件であり、必要条件と主張するものではない。

同論文の Theorem A の適用対象は CM体 $F$ 上の $\operatorname{GL}_n$ の正則代数的・尖点的・ユニタリ型の保型表現 $\pi$ に付随する $\ell$ 進表現 $r_{\pi,\iota}$ である。

$\iota$ は $\overline{\mathbb Q}_\ell$ と $\mathbb C$ の体同型、$F^+$ は $F$ の最大全実部分体、$F(\mu_{\ell^\infty})$ は全ての $\ell$ 冪根を加えた体である。

その絶対Galois群に制限した像が enormous であれば

$$
H^1_f(F^+,\operatorname{ad}r_{\pi,\iota})=0
$$

を得る。下付き $f$ は次段落で述べる有限局所条件を課した群を意味する。ここで随伴作用は $F^+$ 上へ延長したもので、複素共役 $c$ は原典の共役自己双対ペアリングに関する随伴 $X^*$ を用いて $c\cdot X=-X^*$ と作用する。これは第2節の交代形式に関する随伴をそのまま用いるという意味ではない。この結論を指定された階数4の変形問題に移すには、適切な保型表現への対応とその随伴係数・局所条件の比較が必要である。Theorem A 自体を任意の $\operatorname{GSp}_4$ 表現についての主張と読み替えてはいけない。また同論文の Theorem B は全実体上の階数2の結果であり、この比較を省略できる理由にはならない。

局所条件も別に必要になる。係数 $W=\operatorname{ad}r_{\pi,\iota}$、$v$ を $F^+$ の有限素点とする。原典の有限局所条件は次の核で与えられる。

$$
H_f^1(F_v^+,W)=
\ker\bigl(H^1(F_v^+,W)\to H^1(I_v,W)\bigr)
\quad(v\nmid\ell),
$$

$$
H_f^1(F_v^+,W)=
\ker\bigl(H^1(F_v^+,W)\to
H^1(F_v^+,W\otimes_{\mathbb Q_\ell}B_{\mathrm{crys}})\bigr)
\quad(v\mid\ell).
$$

$H^1(F_v^+,W)$ は局所絶対Galois群の連続コホモロジー、$I_v$ は惰性群、$B_{\mathrm{crys}}$ は結晶的周期環である。後者の矢印は係数拡大による写像である。RHP24第6節で扱ったLeanの格子上の $B_{\max}$ 条件とこの特性零の条件が一致することは別途確認する。随伴Selmer群の消失は、指定された局所条件を満たす一次変形類を零にするという主張である。絶対既約性、保型性、局所条件、像の条件など、適用する定理の実際の仮定を全て確かめる必要がある。

ここで一次変形が零になる意味を環で確認する。点の係数体を $K$ とし、その点での変形問題を表す Noether 局所 $K$ 代数を $R$ とする。極大イデアルを $\mathfrak m$、剰余体を $K$ とする。

剰余写像を固定した二重数環への代数準同型は、一次係数を取ることで $\mathfrak m/\mathfrak m^2$ の線形汎関数に対応する。実際、元を $a+b$（$a\in K$、$b\in\mathfrak m$）と書けば、対応する写像は

$$
a+b\longmapsto a+\epsilon L(b\bmod\mathfrak m^2)
$$

である。積では二つの極大イデアルの元の積が一次係数に寄与しないため、乗法が保存される。逆に準同型の一次係数は $\mathfrak m^2$ 上で零になる。

ここで自明な準同型とは剰余写像 $R\to K$ の後に $K\hookrightarrow K[\epsilon]/(\epsilon^2)$ を合成したものを指す。このような準同型が全て自明なら、有限次元空間 $\mathfrak m/\mathfrak m^2$ の双対が零である。従って $\mathfrak m=\mathfrak m^2$ である。

有限生成の極大イデアルの生成元を列ベクトル $b=(b_1,\dots,b_d)^{\mathsf T}$ に並べる。等式 $\mathfrak m=\mathfrak m^2$ から、成分が全て極大イデアルに属する行列 $C$ を用いて

$$
b=Cb,\qquad (I_d-C)b=0
$$

と書ける。余因子行列を掛けると

$$
\det(I_d-C)b=0.
$$

この行列式は法 $\mathfrak m$ で1なので局所環の単元である。従って $b=0$、すなわち $\mathfrak m=0$ を得る。これがここで必要な Nakayama の補題の議論であり、この場合 $R=K$ である（構造写像が剰余体との同一視を与えると仮定している）。

ただし、この結論は指定の点と指定の変形条件についてであって、他の点や残余表現の環全体が同じになるわけではない。

## 5. 跡の分離と根の同時共役

固定稿 §17.4.1 の二つの階数4の数え上げには、同じ跡の剛性評価が使われる。まず例外 (III) では係数素数 $\ell$ は2,3以外、かつ $\ell-1$ が $2e$ を割る。よって $2e\ge4$ で $e\ge2$。補助素数 $p\ge5$ に対して $y=p^e$ と置く。ここで $p$ と $\ell$ は別の役割を持つ。

<a id="prop-rhp26-separation"></a>

<!-- formal-statement-start -->
> **命題（階数4の跡分離に用いる数値評価）**
>
> 整数 $p\ge5$、整数 $e\ge2$、$y=p^e$ に対して

$$
\frac72 y+y+p+1<py.
$$

> 従って複素数 $a,b$ が $|a|\le (7/2)y+y+p+1$ と $|b|\ge py$ を満たせば $a\ne b$ である。
<!-- formal-statement-end -->

### 証明の見取り図

差を取って $y\ge p^2$ を用いる。境界 $p=5$ で既に正になる。

<!-- proof-start -->
### 証明

右辺から左辺を引くと

$$
\left(p-\frac92\right)y-p-1.
$$

$p\ge5$ から係数は $1/2$ 以上、$y\ge p^2$ なので差は $p^2/2-p-1$ 以上である。$p^2/2-p-1=((p-1)^2-3)/2>0$ だから厳密な不等式になる。後半は $|a-b|\ge |b|-|a|>0$ による。
<!-- proof-end -->

最小の $p=5,e=2$ では左辺は $118.5$、右辺は $125$ である。$e=1$ なら左辺が $28.5$、右辺は $25$ となり、同じ評価は成り立たない。例外 (III) の合同条件を使う意味はここにある。実際のFrobenius跡が前半の上界・下界を満たすことは別の表現論的入力であり、数値不等式そのものがそれを供給するわけではない。

次に跡差を整数にまとめるときの共役の数を調べる。$k\ge1$、原始 $k$ 乗根 $\zeta$ を取り、根の組 $(z_1,z_2,z_3)=(\zeta^{a_1},\zeta^{a_2},\zeta^{a_3})$ を考える。

$k\ge3$ では[円分体のGalois群](../../../幾何系/SQC/SQC5/index.md#prop-sqc5-cyclotomic-galois)により自己同型は $\zeta\mapsto\zeta^u$（$u$ は法 $k$ の単元）で指定される。

$k=1,2$ では円分体は有理数体で、軌道は1点、$\varphi(k)=1$ である。

ここで $\varphi(k)$ は法 $k$ の単元の個数（$\varphi(1)=1$）を表す。同じ自己同型は三成分に同時に作用する。

<a id="prop-rhp26-orbit"></a>

<!-- formal-statement-start -->
> **命題（三つの根の同時共役の軌道と整数積）**
>
> 正整数 $k$、原始 $k$ 乗根 $\zeta$、整数 $a_1,a_2,a_3$ に対し、組 $(\zeta^{a_1},\zeta^{a_2},\zeta^{a_3})$ の円分体のGalois群による軌道の大きさは高々 $\varphi(k)$ である。$\varphi(k)$ は法 $k$ の単元の個数とする。
>
> さらに $D\in\mathbb Z[X_1,X_2,X_3]$ とし、軌道上の全ての値 $D(z_1,z_2,z_3)$ が非零で絶対値が $M\ge1$ 以下なら、軌道を通じた積 $N$ は非零整数であり

$$
\log|N|\le \varphi(k)\log M.
$$
<!-- formal-statement-end -->

### 証明の見取り図

単元 $u$ を一つ選ぶと三つの根の行き先は全て決まる。軌道の積は共役で置換され、整数係数の多項式値は代数的整数なので、積は有理整数になる。

<!-- proof-start -->
### 証明

任意の自己同型は組を $(\zeta^{ua_1},\zeta^{ua_2},\zeta^{ua_3})$ に移す。単元の個数は $\varphi(k)$ だから像の個数はこれ以下である。三成分に独立な単元を割り当てた $\varphi(k)^3$ はこの軌道を数えた値ではない。

軌道を $\mathcal T$ とし

$$
N=\prod_{(z_1,z_2,z_3)\in\mathcal T}D(z_1,z_2,z_3)
$$

とする。各根はモニック多項式 $X^k-1$ の根だから代数的整数であり、それらの整数係数多項式値も代数的整数である。よって積も代数的整数である。

任意の Galois 自己同型は軌道 $\mathcal T$ を置換し、多項式 $D$ の係数を固定する。従って積 $N$ を固定する。円分体の Galois 群の固定体は $\mathbb Q$ だから、$N$ は有理数である。

有理数 $a/b$（互いに素、$b>0$）が次数 $m$ のモニック整数係数多項式を満たすなら、分母を払った式から $b\mid a^m$ となる。従って $b=1$ であり、$N\in\mathbb Z$ を得る。

全因子が非零なので積も非零である。また積の絶対値は $M^{|\mathcal T|}$ 以下であり、対数を取って結論を得る。
<!-- proof-end -->

$k=4$、$\zeta=i$、組 $(i,i,-1)$ の軌道は $(i,i,-1),(-i,-i,-1)$ の2個である。$D=X_1+X_2+X_3$ なら値は $-1+2i,-1-2i$、積は5。同一の根が二度出るときは加算でも積でも二度数える。組から重複成分を取り除く操作は、共役の重複した組を一度だけ数える操作とは異なる。

実際の階数4の評価では、軌道のほかに保型表現の個数、跡差の代数的整数性（必要なら分母を払う係数）、全ての複素共役の絶対値の上界が必要である。命題はこのうち根の組の共役数を抑える機構であり、跡の全候補がこの多項式の形に入ることを主張していない。

## 6. 原稿と形式証明で残る条件

固定稿 §17.4.1 の記述を次のように分ける。

| 条件 | 本講で再現した部分 | 別に必要な入力 |
|---|---|---|
| (II), (III) の保型性 | 成分鎖の帰納法、有限性だけでは不十分な反例 | 共通変形環、初期成分の保型性、交差を越える定理、連結性 |
| 随伴表現の剛性 | 固定倍率の一次係数、跡の検出、接空間消失の局所的意味 | 円分核の像が必要な線形包・稠密性を持つこと、Newton–Thorneの適用条件、局所条件の一致 |
| 跡の分離と候補数 | 数値評価と根の同時共役 | 階数4の局所パラメータ、純性・規格化、跡の上界と下界、個数評価 |

固定稿の [STATUS](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/docs/STATUS.md) は、階数4の議論に加え、形式証明中の RegDet、異なる点をまたぐパッチング、AdjointLiftingTheorem の役割を追加の人間向け証明責務として挙げている。ただしこの記録には三者の完全な型と仮定は掲載されていない。ここでは次の照合条件を明確にしておく。

- RegDet：どの環・表現・行列の行列式条件か、非消失を要求する点はどこか、他の点へ移す際にその条件が保存されるかを、実際の宣言から確認する。行列式が一つの点で非零であることは一般に別の点での非零性を与えない。例えば行列 $(t)$ の行列式は $t=1$ で1、$t=0$ で0である。
- パッチング：初期点と移動先が同じ基底環・局所条件に属するか、保型加群の支持と成分の関係、交差で伝播できる仮定を確認する。第3節の反例はこの確認を省けない理由である。
- AdjointLiftingTheorem：対象の表現の階数、残余像、随伴係数（固定倍率か否か）、許容された局所条件、残余表現から特性零の表現への変形に関する結論を実際の型で照合する。第4節の跡の検出はその全仮定の証明ではない。

可読版Sernau固定版の [Selmer/Count.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/Count.lean) には補助素点で局所条件を課した加群の長さを評価する宣言 exists_length_tiedSelmer_le がある。これは旧稿の Count と同じ名前を含むファイルでも、階数4の成分間伝播の定理と同一ではない。固定稿の RegDet と AdjointLiftingTheorem の完全な型への対応はここでは確定していない。新しい経路が旧経路の特定の中間命題を必要としない可能性もあるため、仮定と結論を比較するまで同値としない。

階数4の跡差をすべて整数にまとめ、局所群の長さをその付値で抑える入力が確立すれば、前講の[二補助素数による付値の総和評価](../RHP25/index.md#prop-rhp25-two-primes)を使用できる。非零性と長さの評価の両方が必要である。第5節で非零性を判定する不等式を学んだが、実際の表現の候補数と局所長さの評価が未照合のままでは階数4の Selmer 評価を無条件に主張できない。

## 7. 演習と詳細解答

<a id="ex-rhp26-a1"></a>
### A1. 相似因子の確認
- Level: A

$K=\mathbb Q$ とし $D=\operatorname{diag}(2,3,5,10/3)$ とする。上記の $J$ に対して $D$ は相似変換か。倍率1か。

<!-- solution-start -->
$D$ の対角成分は全て非零なので可逆。$J$ の第1・第3成分の組は $2\cdot5=10$ 倍、第2・第4成分は $3\cdot(10/3)=10$ 倍される。他の成分は零のままである。従って $D^{\mathsf T}JD=10J$ なので相似変換で、倍率は10である。$10\ne1$ より倍率1ではない。
<!-- solution-end -->

<a id="ex-rhp26-a2"></a>
### A2. 固定倍率の一次係数
- Level: A

$K=\mathbb Q$、$X=\operatorname{diag}(2,5,-2,-5)$、$\epsilon^2=0$ とする。$I_4+\epsilon X$ が可逆で、倍率1であることを確かめよ。

<!-- solution-start -->
積 $(I_4+\epsilon X)(I_4-\epsilon X)=I_4-\epsilon^2X^2=I_4$ なので可逆。

第1・第3成分の積は $(1+2\epsilon)(1-2\epsilon)=1-4\epsilon^2=1$。第2・第4成分の積は $(1+5\epsilon)(1-5\epsilon)=1$。

よって $J$ の非零成分は保存される。[交代形式に関する随伴射影](#prop-rhp26-adjoint-projection)の条件でも $X^\dagger=-X$ なので同じ判定となる。
<!-- solution-end -->

<a id="ex-rhp26-a3"></a>
### A3. 跡を検出する射影
- Level: A

$K=\mathbb C$、$h=\operatorname{diag}(2,3,1/2,1/3)$、$u=\operatorname{diag}(0,4,0,-4)$ とする。$e_{h,3}$ と $\operatorname{tr}(e_{h,3}u)$ を求めよ。

<!-- solution-start -->
[正則半単純元による跡の検出](#prop-rhp26-trace-detection)の証明の多項式を用いる。$\alpha=3$ に対し他の固有値は $2,1/2,1/3$ である。各対角成分の値にこの多項式を代入すると、第2成分は分子と分母が等しいため1、残りは分子に零因子があるので0。従って $e_{h,3}=\operatorname{diag}(0,1,0,0)$。積は $\operatorname{diag}(0,4,0,0)$ で跡は4となる。
<!-- solution-end -->

<a id="ex-rhp26-a4"></a>
### A4. 例外の合同条件
- Level: A

$(\ell,e)=(5,2),(7,2),(7,3),(3,1)$ のうち $\ell$ が2,3以外かつ $\ell-1\mid2e$ を満たすものを選べ。

<!-- solution-start -->
$(5,2)$ は $4\mid4$ で適合。$(7,2)$ は $6\nmid4$ で不適合。

$(7,3)$ は $6\mid6$ で適合。$(3,1)$ は $2\mid2$ だが $\ell=3$ が除外される。

適合した二つはいずれも $e\ge2$ であるから補助素数 $p\ge5$ に対し[階数4の跡分離に用いる数値評価](#prop-rhp26-separation)が使える。
<!-- solution-end -->

<a id="ex-rhp26-a5"></a>
### A5. 根の組と共役
- Level: A

$\zeta=i$ とし、組 $(\zeta,\zeta^{-1},\zeta)$ の軌道を列挙し $D=2+X_1+X_2+X_3$ の値の積を求めよ。

<!-- solution-start -->
[三つの根の同時共役の軌道と整数積](#prop-rhp26-orbit)と同じく、法4の単元1,3を全成分に同時に作用させる。従って軌道は $(i,-i,i),(-i,i,-i)$ である。多項式値はそれぞれ $2+i,2-i$。積は $4-i^2=5$。第1成分と第3成分の根が等しくても二つの成分は別々に加える。
<!-- solution-end -->

<a id="ex-rhp26-b1"></a>
### B1. 倍率を変える自由度
- Level: B

標数が2でない体 $K$ で、$\epsilon^2=0$ とする。$I_4+\epsilon X$ が倍率 $1+\epsilon c$ をもつための条件を求め、$X$ の空間の次元を求めよ。

<!-- solution-start -->
一次まで積を展開すると

$$
(I_4+\epsilon X)^{\mathsf T}J(I_4+\epsilon X)
=J+\epsilon(X^{\mathsf T}J+JX).
$$

従って条件は $X^{\mathsf T}J+JX=cJ$、左から $J^{-1}$ を掛けて $X^\dagger+X=cI_4$。すると $(X-(c/2)I_4)^\dagger=-(X-(c/2)I_4)$ である。[交代形式に関する随伴射影](#prop-rhp26-adjoint-projection)から

$$
X=Y+(c/2)I_4,\qquad Y\in\mathfrak{sp}_4(K).
$$

この分解は一意である。実際、スカラー行列 $dI_4$ が負符号の随伴条件を満たすなら $2d=0$、よって $d=0$。$Y$ の自由度は10、$c$ の自由度は1なので合計11となる。標数2では2で割れないため同じ分解はできない。
<!-- solution-end -->

<a id="ex-rhp26-b2"></a>
### B2. 成分間の伝播の反例
- Level: B

$A=K[x,y]/(xy)$、$t=x+y$、$J_{\mathrm{aut}}=(y)$ とする。$A$ は $K[t]$ 上有限であること、二成分が原点で交わること、しかし $J_{\mathrm{aut}}$ の包含は一方に限られることを示せ。

<!-- solution-start -->
$y=t-x$ と $xy=0$ から

$$
x(t-x)=0,\qquad x^2=tx.
$$

従って任意の多項式を $t,x$ の多項式に直し、二次以上の $x$ を順に減らせば $a(t)+b(t)x$ と書ける。よって有限生成である。

二つの素イデアル $(x),(y)$ の和は $(x,y)$ で、商は $K$ なので原点は両成分に属する。

一方、$J_{\mathrm{aut}}\subseteq(y)$ だが、$A/(x)=K[y]$ において $y\ne0$ である。従って $(x)$ には含まれない。[成分鎖による保型性の伝播](#prop-rhp26-component-chain)の辺の仮定が失われている。有限性や交差だけではその仮定を回復できない。
<!-- solution-end -->

<a id="ex-rhp26-b3"></a>
### B3. 随伴射影と共役
- Level: B

$g^{\mathsf T}Jg=\nu J$、$\nu\ne0$ とする。$X^\dagger=-X$ なら $gXg^{-1}$ も同じ条件を満たすことを、積の随伴を計算して証明せよ。

<!-- solution-start -->
$g^\dagger g=\nu I_4$ から $g^\dagger=\nu g^{-1}$、$(g^{-1})^\dagger=(g^\dagger)^{-1}=\nu^{-1}g$。従って

$$
(gXg^{-1})^\dagger
=(\nu^{-1}g)(-X)(\nu g^{-1})
=-gXg^{-1}.
$$

ゆえに負符号部分空間は共役で保たれる。この計算が[交代形式に関する随伴射影](#prop-rhp26-adjoint-projection)の共役同変性の基礎となる。$g^\dagger=g^{-1}$ と置くのは $\nu=1$ の場合に限る。
<!-- solution-end -->

<a id="ex-rhp26-b4"></a>
### B4. 跡検出の二つの仮定
- Level: B

$H$ を $\operatorname{GL}_4(\mathbb C)$ の対角行列の群とする。$U=\mathbb C E_{12}$ は共役で不変であり、正則半単純元の全固有空間射影との跡が零であることを示せ。[正則半単純元による跡の検出](#prop-rhp26-trace-detection)に矛盾しない理由も述べよ。

<!-- solution-start -->
$g=\operatorname{diag}(a_1,a_2,a_3,a_4)$ とすれば、左からの積は第1行を $a_1$ 倍、右からの逆行列は第2列を $a_2^{-1}$ 倍する。

従って $gE_{12}g^{-1}=a_1a_2^{-1}E_{12}$ で $U$ は不変である。

正則半単純元では座標直線が固有空間なので射影は $E_{ii}$。$E_{ii}E_{12}$ は $i=1$ の場合 $E_{12}$、それ以外は零、どの場合も跡は零となる。

$H$ の線形包は対角行列のみで $E_{12}$ を含まない。従って全行列を張るという仮定が満たされていない。
<!-- solution-end -->

<a id="ex-rhp26-c1"></a>
### C1. 非零整数から局所長さへ
- Level: C

$\zeta=i$、組 $(i,i,-1)$ とし、軌道上で $D=3+X_1+X_2+X_3$ を取る。

次に別の非零整数 $N'=15$ が補助素数を変えた評価から得られたと仮定する。

非負の局所長さ $L_\ell$ は素数 $\ell$ ごとに与えられ、$\ell\ne5$ では $L_\ell\le2v_\ell(N)$、$\ell=5$ では $L_5\le2v_5(N')$ とする。

$N$ は最初の軌道上の積である。

1. $N$ を計算し、$N\ne0$ と $N\in\mathbb Z$ を確かめよ。
2. $\sum_\ell L_\ell\log\ell$ を具体的に抑えよ。
3. この計算で階数4の保型性が証明されていない理由を述べよ。

<!-- solution-start -->
1. 法4の単元は1,3なので共役の組は $(i,i,-1),(-i,-i,-1)$。従って多項式値は $2+2i,2-2i$ であり

$$
N=(2+2i)(2-2i)=4+4=8.
$$

これは[三つの根の同時共役の軌道と整数積](#prop-rhp26-orbit)の例で、非零整数である。

2. $v_\ell(m)$ は非零整数 $m$ の素因数 $\ell$ の指数である。$8=2^3$、$15=3\cdot5$ である。$\ell\ne5$ では最初の整数を使うので $L_2\le6$、$\ell\ne2,5$ では $L_\ell\le0$、つまり零である。$\ell=5$ では $L_5\le2$。従って

$$
\sum_\ell L_\ell\log\ell\le6\log2+2\log5=2\log40.
$$

これは[二補助素数による付値の総和評価](../RHP25/index.md#prop-rhp25-two-primes)を具体的に展開したものでもある。二つの整数の全素数での付値を足せば $2(\log8+\log15)$ という少し粗い上界を得るが、ここでは実際に使った付値だけを足した。

3. 整数積の非零性は具体的に計算できたが、局所長さを跡差の付値で抑える二つの入力は問題で仮定した。実際の変形環の成分鎖、各辺の保型性伝播、局所条件の一致、随伴剛性の定理の仮定がこれらの数値から従うわけではない。従って本問は入力が成立した後の会計を再現している。
<!-- solution-end -->

## 8. 次講へ

階数4では成分の伝播、随伴の剛性、跡の分離を区別する必要があった。次講は基底変換によって古典的保型点を供給し、その局所型と大域表現がどの仮定で一致するかを学ぶ。階数2の結果を階数4の交差定理の代わりにしない。

### 参考文献

- J. Adriazola, [固定稿の §17.4.1, The rank-four counts](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex)（2026-11-24版）。成分鎖、跡検出、数値不等式の出典。
- J. Adriazola, [固定版 STATUS](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/docs/STATUS.md)。人間向け再構成の残課題。
- J. Newton and J. A. Thorne, [Adjoint Selmer groups of automorphic Galois representations of unitary type](https://arxiv.org/abs/1912.11265)。随伴Selmer消失の背景。固定稿の参照と実際の仮定の照合が必要。
- L. Sernau, [可読版 Selmer/Count.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/Count.lean)（固定版）。旧稿と異なる経路を比較する入口。
