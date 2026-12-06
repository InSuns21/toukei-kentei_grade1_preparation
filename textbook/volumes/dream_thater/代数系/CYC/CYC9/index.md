# CYC9 対角埋込みによる滑らかな多様体の交叉積・余次元

二つの曲線を交わらせると、横断する場合には点が得られます。しかし同じ曲線を二度使うと、集合の交叉は曲線のままです。[refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin)は、実際の交叉の次元ではなく、元の正則埋込みの長さに従って次元を下げます。本講ではこの演算を対角埋込みに適用し、同じ空間のサイクルを掛ける方法を構成します。

直接前提：[CYC8](../CYC8/index.md)、[CAT2-02](../../../基礎論系/CAT/CAT2-02/index.md)。その先行講座であるCYC1–7、AG3-12の結果も以下で利用します。

以下、$k$ は任意の体、すべてのスキームは $k$ 上有限型かつ分離とします。

$X$ が滑らかというときは、構造射がアフィン開上で[有限表示代数の滑らかさ](../../AG/AG3-12/index.md#def-ag3-12-smooth-algebra)を満たすことを指します。特に $X$ が純次元 $n$ なら、全ての既約成分の次元が $n$ です。

$Z_d(X)$ は $d$ 次元の整閉部分スキームを生成元とする[サイクル群](../CYC1/index.md#def-cyc1-cycle)、$CH_d(X)$ は[有理同値で割ったChow群](../CYC1/index.md#def-cyc1-rational-equivalence)で、$d<0$ のとき零です。

$[V]$ はサイクルまたはそのChow類を表し、どちらの群で計算しているかを文脈で指定します。添字は次元です。積 $\times_k$ は体 $k$ 上のファイバー積であり、以下ではスキームの積の添字 $k$ を省くことがあります。

## 1. まず別々の空間で積を作る

$V\subset X$ と $W\subset Y$ を整閉部分スキームとします。$V\times_k W$ は点の組を記録する空間です。体が代数閉体でないとき、この積は整とは限りません。そこで既約成分ごとに生成点の局所環の長さを付ける[基本サイクル](../CYC3/index.md#def-cyc3-fundamental-cycle)を用います。

二つのサイクルを別の空間で掛けるこの演算を外積と呼びます。次元 $d,e$ のサイクルについて、まず $Z_d(X),Z_e(Y)$ 上で構成し、第1節の定理で商に降下することを示します。テンソル積 $\otimes_{\mathbb Z}$ は、両変数について整数線形な演算を一つの群準同型として表すためのものです。

<a id="def-cyc9-exterior-product"></a>

<!-- formal-statement-start -->
> **定義（Chow群の外積）**
> 有限型分離 $k$-スキーム $X,Y$ に対し、サイクルの外積は整閉部分 $V,W$ を生成元として次式で定め、両変数に加法的に延長する。

$$
[V]\times[W]=[V\times_k W]_{d+e},
\qquad d=\dim V,\quad e=\dim W.
$$

> この演算が有理同値の商に降下した写像を

$$
\times:CH_d(X)\otimes_{\mathbb Z}CH_e(Y)
\longrightarrow CH_{d+e}(X\times_kY)
$$

> と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc9-exterior-product -->
**定義の確認**。$X=Y=\mathbb P^1_k$ とし、$P$ を $k$ 有理点とします。$P\times_kY$ は $Y$ と同型なので整かつ次元1です。生成点の局所環は体で長さ1です。従って $[P]\times[Y]=[P\times Y]$ です。一方 $k=\mathbb R$、$V=W=\operatorname{Spec}\mathbb C$ なら

$$
\mathbb C\otimes_{\mathbb R}\mathbb C
\simeq \mathbb C[z]/(z^2+1)
\simeq \mathbb C\times\mathbb C.
$$

最初の同型では第二の因子の虚数単位を $z$ に対応させます。$z^2+1=(z-i)(z+i)$ の二因子は差 $2i$ が単元なので互いに素であり、二番目の同型が得られます。二つの成分の生成点の局所環はそれぞれ $\mathbb C$ で長さ1です。従って外積は二点の和です。整な積と決めつけてはいけません。
<!-- definition-example-end -->

<a id="thm-cyc9-exterior-descent"></a>

<!-- formal-statement-start -->
> **定理（外積の有理同値との両立）**
> 有限型分離 $k$-スキームのChow群の外積は良定義な双線形写像である。積の因子を並べ替える自然同型の下で対称であり、三つの因子の外積は括弧の付け方によらない。
<!-- formal-statement-end -->

### 証明の見取り図

一方の因子を固定すると、外積は平坦な射影による引き戻しと閉埋込みによる押し出しです。記号 $p^*$ は[平坦pullback](../CYC3/index.md#def-cyc3-pull)、$j_*$ は[固有pushforward](../CYC3/index.md#def-cyc3-push)を表します。この二つが有理同値を保つことを使います。

<!-- proof-start -->
### 証明

$W\subset Y$ を次元 $e$ の整閉部分とし、射影 $p:X\times W\to X$ と閉埋込み $j:X\times W\hookrightarrow X\times Y$ を取ります。体上の $W$ は平坦で純次元 $e$、射影は基底変換なので相対次元 $e$ の平坦射です。[平坦pullback](../CYC3/index.md#def-cyc3-pull)を整閉部分 $V$ に適用すると

$$
p^*[V]=[V\times_k W]_{d+e}.
$$

$j$ は固有で、閉埋込みなので各生成点の体拡大次数は1です。従って $j_*p^*[V]=[V]\times[W]$ です。[平坦pullbackと有理同値](../CYC3/index.md#thm-cyc3-pull-rational)および[固有pushforwardと有理同値](../CYC3/index.md#thm-cyc3-push-rational)により、第一変数の主因子を零へ送ります。交換同型 $X\times Y\simeq Y\times X$ は局所環を同型に移すので基本サイクルの係数も保ち、第二変数についても同じ論証が成立します。よって双方の商を取れます。

結合性について、$V,W,U$ をそれぞれ整な閉部分とします。$V\times W$ の基本サイクルを $U$ との積へ移す操作は平坦な射影によるpullbackです。この引き戻しは純次元スキームの基本サイクルを逆像の基本サイクルへ送ります。これは長さの濾過の考え方で、生成点の局所環の組成列を平坦にテンソルして各商の長さを加えることによります。具体的には元の成分の生成点で長さ $m$、その剰余体上の逆像の生成点で長さ $l$ なら、引き戻した生成点の長さは $ml$ です。従って両方の括弧で得るサイクルは、自然同型で同じ $[V\times W\times U]$ です。加法性から任意の類に成立します。
<!-- proof-end -->

## 2. 点の組が一致するという条件

同じ空間 $X$ の二つの点の組を作り、二つの座標が一致する部分を切り出します。この操作は集合だけでなくスキームの射として記述します。

[対角射](../../../基礎論系/CAT/CAT2-02/index.md#def-cat2-02-diagonal) を体上のスキームの圏で用います。二つの射影を $p_1,p_2:X\times_k X\to X$ とすると、積の普遍性によって

$$
p_1\circ\Delta=p_2\circ\Delta=\operatorname{id}_X
$$

を満たす射 $\Delta:X\to X\times_k X$ が一意に存在します。分離性によりこの射は閉埋込みです。さらに、その定義イデアルが各点の近傍で長さ $n$ の[正則列](../CYC7/index.md#def-cyc7-regular-sequence)で生成されるなら、[正則埋込み](../CYC7/index.md#def-cyc7-regular-immersion)となります。正則列かどうかは、各方程式を加える直前の商環上でその元による乗法が単射か、最後の商が零環でないかで判定します。

例えば $X=\mathbb A_k^2$ では積の座標を $(x_1,x_2,y_1,y_2)$ とします。環の写像は $x_i,y_i$ をともに $x_i$ に送るので、二つの射影との合成は恒等射です。

この環の写像は全射で、核は $(y_1-x_1,y_2-x_2)$ です。従ってこの場合も閉埋込みであることを直接確認できます。

<a id="prop-cyc9-regular-diagonal"></a>

<!-- formal-statement-start -->
> **命題（滑らかなスキームの対角の正則性）**
> $X$ を $k$ 上有限型分離で滑らかな純次元 $n$ のスキームとする。対角射は長さ $n$ の正則埋込みである。
<!-- formal-statement-end -->

### 証明の見取り図

アフィン空間では差を取る座標変換で対角を座標部分空間にできます。一般の場合は、滑らかな射の切断が相対次元だけの長さを持つ正則埋込みになるという事実を使います。

<!-- proof-start -->
### 証明

アフィン空間 $\mathbb A^n$ では $u_i=y_i-x_i$ と置きます。逆変換は $y_i=x_i+u_i$ ですから、積の環は $k[x_1,\ldots,x_n,u_1,\ldots,u_n]$ です。$u_1,\ldots,u_n$ を順に零とした商は残りの変数の多項式環で、次に割る変数は非零因子です。[正則埋込みの定義](../CYC7/index.md#def-cyc7-regular-immersion)を満たします。

一般の場合は滑らかな相対次元 $n$ の分離射の切断が長さ $n$ の正則埋込みであるという局所定理を用います（[Stacks Project, Lemma 31.23.8](https://stacks.math.columbia.edu/tag/067R)、[Lemma 37.62.18](https://stacks.math.columbia.edu/tag/0FDP)）。第一射影 $p_1:X\times X\to X$ は構造射 $X\to\operatorname{Spec}k$ の基底変換です。[滑らかさの基底変換による保存](../../AG/AG3-12/index.md#prop-ag3-12-smooth-base-change)により滑らかで、各幾何学的ファイバーは次元 $n$ です。$\Delta$ は $p_1$ の切断なので、上の局所定理が適用されます。
<!-- proof-end -->

滑らかさを失うとこの議論は使えません。例えば $X=V(xy)\subset\mathbb A^2$ の原点で、積の環は $k[x,y,u,v]/(xy,uv)$ です。

対角のイデアルは $(u-x,v-y)$ で、原点の極大イデアルを $\mathfrak m$、対角のイデアルを $I$ とします。

$I\subset\mathfrak m$ なので $\mathfrak m I\subset\mathfrak m^2$ です。$u-x,v-y$ の像は $\mathfrak m/\mathfrak m^2$ で一次独立です（環の関係式 $xy,uv$ はともに二次）。

従って $I/\mathfrak m I$ でも独立で、局所イデアルの最小生成元数は2です。

ところが対角の次元は1、積の次元は2です。余次元1の正則埋込みなら局所的に一本で生成されるので、ここでは対角は正則埋込みではありません。

### 2.1 Gysin写像を続けて使う条件

前講の構成は一つの正則埋込みに対するものでした。長さ $r$ の正則埋込み $i:S\hookrightarrow T$ と射 $f:Y\to T$ に対し、[refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin)を

$$
i_f^!:CH_d(Y)\longrightarrow CH_{d-r}(S\times_TY)
$$

と書きます。本講では基底の射 $f$ が文脈で指定されているとき、恒等射でない場合も $i^!$ と略します。右肩の $!$ は階数 $r$ の法束の逆pullbackを含む演算であり、通常の平坦pullbackの $*$ とは異なります。二つの埋込みを続けて使うには、変形して得た類を別のGysin写像に渡してよいことが必要です。ここでは次の一般定理を入力として使います。証明には二重の変形やブローアップによる因子への還元が必要であり、一つの変形空間だけを構成した前講から自動的に従うわけではありません。

<a id="thm-cyc9-gysin-compatibility"></a>

<!-- formal-statement-start -->
> **定理（refined Gysin写像の整合性）**
> 有限型分離 $k$-スキーム間の正則閉埋込みに対するrefined Gysin写像について、次が成立する。
>
> (i) 正則閉埋込み $i:S\hookrightarrow T$、射 $Y\to T$ と固有射 $g:Y'\to Y$ を取る。$g_S:S\times_TY'\to S\times_TY$ を誘導される固有射とすると、任意の $a\in CH_d(Y')$ に対し

$$
i^!g_*a=(g_S)_*i^!a.
$$

> 二つの $i^!$ はそれぞれ $Y$ と $Y'$ の上で構成する。
> (ii) 正則閉埋込み $i:S\hookrightarrow T$、$j:T\hookrightarrow U$ の合成は正則閉埋込みで、長さは二つの長さの和である。任意の $Y\to U$ の上で

$$
(j\circ i)^!=i^!\circ j^!
$$

> が成立する。$i,j$ の長さを $r,s$ とすると、右辺では $CH_d(Y)$ から $CH_{d-s}(T\times_UY)$ を経て $CH_{d-r-s}(S\times_UY)$ に移る。
>
> (iii) 正則閉埋込み $i:S\hookrightarrow T$、任意の $Y\to T$ と有限型分離 $k$-スキーム $Z$ に対して

$$
(i\times\operatorname{id}_Z)^!(a\times b)
=i^!a\times b
$$

> が成立する。ここで $a\in CH_d(Y)$、$b\in CH_e(Z)$ である。左辺は $Y\times Z\to T\times Z$ に沿う写像とし、値は $CH_{d+e-r}((S\times_TY)\times Z)$ に属する（$r$ は $i$ の長さ）。
<!-- formal-statement-end -->

出典は Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, Theorem 6.2(a), Theorem 6.5, Example 6.5.2 です。本講ではこの一般定理自体の証明を引用に留め、以下の環の公理の導出を証明します。固有押し出しとの整合性により、$V\times W$ のような閉部分上の変形で求めた局所的な類を $X$ の類へ押し出せます。

第三の式の機構を局所環で見ます。まず $a=[Y],b=[Z]$ が整スキームの基本サイクルのChow類の場合を考えます。一般のサイクルは整閉部分の類の和なので、各部分への制限と第一の式による押し出し、外積の加法性でこの場合に帰着します。

$Y=\operatorname{Spec}A$、引き戻したイデアルが $I$、$Z=\operatorname{Spec}B$ とします。$t$ は[法錐への変形](../CYC8/index.md#def-cyc8-deformation)のパラメータで、$A[t,I/t]$ は $A[t,t^{-1}]$ の中で $A,t$ と $a/t$（$a\in I$）が生成する部分環です。体上のテンソル積は完全なので

$$
(A\otimes_kB)[t,(I\otimes_kB)/t]
=A[t,I/t]\otimes_kB.
$$

各 $t$ の次数成分を比較しても一致します。従って $t=0$ の特殊ファイバーは元の正規錐の $Z$ との積です。特殊化した基本サイクルも積に対応します（純次元スキームへの特殊化は Fulton, Example 6.2.1、外積との整合性は同 Example 6.5.2）。法束 $E$ の射影を $q:E\to S\times_TY$ とすると、積側の束射影は $q\times\operatorname{id}_Z$ です。任意の $u\in CH_{d-r}(S\times_TY)$ に対し、[平坦pullback](../CYC3/index.md#def-cyc3-pull)で各サイクルの逆像とその生成点の長さを求め、[Chow群の外積](#def-cyc9-exterior-product)で積を取ると

$$
(q\times\operatorname{id}_Z)^*(u\times b)=q^*u\times b.
$$

[Chow群のホモトピー不変性](../CYC4/index.md#thm-cyc4-homotopy)により両方の束射影のpullbackは同型なので、逆写像も外積と両立します。これが第三の式の最後の段階です。

## 3. 交叉積を定める

$X$ の次元が $n$ のとき、次元 $d,e$ のサイクルを外積にすると次元 $d+e$ です。対角の長さは $n$ なので、そこから $n$ だけ下げます。$CH^p(X)$ は余次元で番号を付け直した $CH_{n-p}(X)$ です。

<a id="def-cyc9-intersection-product"></a>

<!-- formal-statement-start -->
> **定義（対角による交叉積）**
> $X$ を滑らかな純次元 $n$ の有限型分離 $k$-スキームとし、$\alpha\in CH_d(X)$、$\beta\in CH_e(X)$ とする。交叉積を

$$
\alpha\cdot\beta=\Delta^!(\alpha\times\beta)
\in CH_{d+e-n}(X)
$$

> とする。$\Delta^!$ は対角に対する[refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin)である。余次元の添字では

$$
CH^p(X)\times CH^q(X)\longrightarrow CH^{p+q}(X).
$$
<!-- formal-statement-end -->

[外積の有理同値との両立](#thm-cyc9-exterior-descent)と[滑らかなスキームの対角の正則性](#prop-cyc9-regular-diagonal)により、入力の類だけで出力が決まります。$d=n-p,e=n-q$ を代入すると出力の次元は $n-p-q$ で、余次元は $p+q$ です。

<!-- definition-example-start: def-cyc9-intersection-product -->
**定義の確認**。$X=\mathbb P^2$、$L=V(X_0)$、$M=V(X_1)$ とします。

交わる点 $P=[0:0:1]$ の近傍の座標は $x=X_0/X_2,y=X_1/X_2$ です。

積の第二因子の座標を $x',y'$ とします（プライムは第二因子の印で微分ではありません）。対角の方程式は $x'-x,y'-y$ です。$L$ では $x=0$、$M$ では $y'=0$ なので、$L\times M$ の座標環 $R=k[y,x']$ に制限すると $x',-y$ になります。

[正則列の定義](../CYC7/index.md#def-cyc7-regular-sequence)に従い、$x'$ は $R$ の非零因子、$-y$ は $R/(x')=k[y]$ の非零因子です。最後の商は $R/(x',-y)=k$ で零環ではありません。従って長さ2の正則列であり、交叉は長さ1の点 $P$ です。

$J=(x',-y)$ と置くと、[正則列の随伴次数環](../CYC7/index.md#thm-cyc7-regular-graded)から $J/J^2$ の基底は $x'+J^2,-y+J^2$ です。対角の余法層の基底 $x'-x,y'-y$ の類を制限するとこの基底に一致するので、余法層の写像は同型です。双対を取った法束の写像も同型で、正規錐は点上の二次元ベクトル空間になります。[正則埋込みの正規錐と法束](../CYC7/index.md#thm-cyc7-normal-bundle)および[特殊化の計算](../CYC8/index.md#thm-cyc8-specialization)から特殊化したサイクルは階数2の束の基本サイクルです。

この束の射影 $q$ では、点から階数2の束への[平坦pullback](../CYC3/index.md#def-cyc3-pull)により $q^*[P]=[\mathbb A^2_k]$ です。[refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin)の最後の段階で $(q^*)^{-1}$ を作用させると $[P]$ になります。[refined Gysin写像の整合性](#thm-cyc9-gysin-compatibility)の第一の式で閉埋込みによる押し出しを行い、 $[L]\cdot[M]=[P]$ と得ます。
<!-- definition-example-end -->

## 4. 三重積で括弧の違いを調べる

三重積を用いて、交叉積の結合性を確認します。

<a id="thm-cyc9-chow-ring"></a>

<!-- formal-statement-start -->
> **定理（Chow環の構造）**
> $X$ を滑らかな純次元 $n$ の有限型分離 $k$-スキームとする。余次元別Chow群の直和

$$
CH^*(X)=\bigoplus_{p=0}^n CH^p(X)
$$

> は対角による交叉積を乗法とし、基本サイクルのChow類 $[X]\in CH^0(X)$ を単位元とする可換結合的な次数付き環になる。可換性は符号なしの通常の可換性である。
<!-- formal-statement-end -->

### 証明の見取り図

交換は対角を変えません。括弧は三つの点をすべて同じ点にする条件の課し方の違いです。単位元については、片方の点を自由に取ってから同じ点に制限すると元のサイクルに戻ることを確認します。

<!-- proof-start -->
### 証明

双線形性と余次元の加法性は[交叉積の定義](#def-cyc9-intersection-product)で確認しました。

交換同型 $\tau:X\times X\to X\times X$ は対角を固定します。変形環、特殊化、法束の引き戻しは同型による座標の取り替えで一致します。従って $\Delta^!\tau_*=\Delta^!$ であり、

$$
\beta\cdot\alpha
=\Delta^!(\tau_*(\alpha\times\beta))
=\alpha\cdot\beta.
$$

次に $X^3=X\times X\times X$ で

$$
i_{12}(x,z)=(x,x,z),\qquad
i_{23}(x,z)=(x,z,z)
$$

と定めます。いずれも対角と恒等射の積（または交換）なので長さ $n$ の正則埋込みです。積の正則性は体上の平坦基底変換で正則列の各乗法単射が保たれることから従います。

小対角 $D:X\to X^3$ は $D(x)=(x,x,x)$ です。二つの因数分解

$$
D=i_{12}\circ\Delta=i_{23}\circ\Delta
$$

が成立し、両方とも長さ $2n$ の正則埋込みの合成です。$\alpha\in CH_d(X),\beta\in CH_e(X),\gamma\in CH_f(X)$ とし、[外積の有理同値との両立](#thm-cyc9-exterior-descent)から $A=(\alpha\times\beta)\times\gamma=\alpha\times(\beta\times\gamma)$ と置けます。

[refined Gysin写像の整合性](#thm-cyc9-gysin-compatibility)の第三の式を $i_{12}=\Delta\times\operatorname{id}_X$ に適用すると

$$
i_{12}^!A=(\alpha\cdot\beta)\times\gamma.
$$

同じ式を因子の順序を変えて $i_{23}$ に適用すると

$$
i_{23}^!A=\alpha\times(\beta\cdot\gamma).
$$

いずれも $CH_{d+e+f-n}(X\times X)$ に属します。さらに第二の式を二つの因数分解に適用して

$$
(\alpha\cdot\beta)\cdot\gamma
=\Delta^!i_{12}^!A
=D^!A,
$$

$$
\alpha\cdot(\beta\cdot\gamma)
=\Delta^!i_{23}^!A
=D^!A.
$$

よって結合則が $CH_{d+e+f-2n}(X)$ で成立します。

最後に $V\subset X$ を次元 $d$ の整閉部分とします。

$[V]\times[X]$ は $V\times X$ の基本サイクルの押し出しです（$V\times X$ は純次元 $d+n$）。

対角を $V\times X$ に引き戻した閉部分は、$V\hookrightarrow X$ のグラフ $V\hookrightarrow V\times X$ です。

第一射影 $V\times X\to V$ は滑らかな相対次元 $n$ の射なので、その切断であるグラフは長さ $n$ の正則埋込みです。

その余法層は対角の余法層を $V$ に引き戻したものと一致します。

実際、両方とも第二座標を第一座標に一致させる局所方程式で生成され、元の余法層からの全射（[基底変換後の正規錐の埋込み](../CYC8/index.md#prop-cyc8-cone-embedding)の証明の一次成分）は階数 $n$ の自由加群間の全射なので同型です。

従って正規錐は対角の引き戻し法束全体であり、その基本サイクルは $V$ の平坦pullbackです。特殊化が基本サイクルをこの錐の基本サイクルに移すことは、整成分ごとに[特殊化写像](../CYC8/index.md#thm-cyc8-specialization)を適用し、生成点の長さを加えることで得られます（一般の純次元スキームについて Fulton, Example 6.2.1）。束の逆pullbackを取ると $[V]$ に戻ります。整合性の第一の式で $V$ から $X$ へ押し出して

$$
[V]\cdot[X]=[V].
$$

整閉部分の類はChow群を生成するので、任意の $\alpha$ に対して $\alpha\cdot[X]=\alpha$ です。可換性から左単位元でもあります。
<!-- proof-end -->

## 5. 計算で使う二つの方法

### 5.1 交叉の局所方程式が正則列の場合

<a id="prop-cyc9-regular-restriction"></a>

<!-- formal-statement-start -->
> **命題（正則な引き戻しにおける交叉の基本サイクル）**
> $X$ を滑らかな純次元 $n$ の有限型分離 $k$-スキームとし、$V,W\subset X$ を整閉部分とする。$Y=V\times_kW$、$T=V\times_X W$ とする。$T$ が空でなく、対角を定める局所正則列が $Y$ の $T$ の近傍でも長さ $n$ の正則列で、$T$ が純次元 $\dim V+\dim W-n$ なら

$$
[V]\cdot[W]=j_*[T]_{\dim V+\dim W-n},
\qquad j:T\hookrightarrow X.
$$

> $T$ が空なら積は零である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

引き戻した対角のイデアルを $J$ とします。仮定により $T\hookrightarrow Y$ は長さ $n$ の正則埋込みです。[正則埋込みの正規錐と法束](../CYC7/index.md#thm-cyc7-normal-bundle)から正規錐は階数 $n$ の束になります。

対角のイデアルを $I$ とすると、[基底変換後の正規錐の埋込み](../CYC8/index.md#prop-cyc8-cone-embedding)の次数1の写像は

$$
(I/I^2)|_T\longrightarrow J/J^2
$$

です。双方の局所的な基底は同じ $n$ 本の方程式の像で与えられるので、この写像は同型です。双対を取って法束への閉埋込みも同型になります。従って $q:C_{T/Y}\to T$ を束の射影として

$$
[C_{T/Y}]=q^*[T].
$$

$Y$ は純次元であり、前節で引用した Fulton, Example 6.2.1 により特殊化は $[Y]$ を $[C_{T/Y}]$ に移します。refined Gysinの定義に従い、束のpullbackの逆を取ると $[T]$ です。外積 $[V]\times[W]$ は $[Y]$ の固有押し出しなので、[refined Gysin写像の整合性](#thm-cyc9-gysin-compatibility)の第一の式により $j_*[T]$ を得ます。空集合のChow群は零なので空の場合も従います。
<!-- proof-end -->

例えば平面内の $V=V(y)$ と $W=V(y-x^m)$ を考えます。$m\ge1$ とします。積の局所座標は $a,b$（それぞれの $x$ 座標）です。対角条件は

$$
b-a=0,\qquad b^m=0.
$$

一つ目の商は $k[b]$ で、二つ目はそこで非零因子です。商環 $k[b]/(b^m)$ は $1,b,\ldots,b^{m-1}$ を基底とする長さ $m$ の局所環です。従って交叉の点上の類は $m[P]$ です。周囲が $\mathbb A^2$ の場合、この類を押し出した $CH_0(\mathbb A^2)$ は[アフィン空間のChow群](../CYC4/index.md#cor-cyc4-affine-chow)により零です。局所的な重複度と周囲の空間でのChow類を区別します。

### 5.2 同じ因子を二度使う場合

二つの部分が一致すると、引き戻した方程式が正則列であるとは限りません。その場合も、Cartier因子なら以前の線束を用いる演算が使えます。有効Cartier因子 $D$ は局所的に一つの正則な非零因子で定義される閉部分であり、付随する線束は $\mathcal O_X(D)$ です（[線束との交叉演算](../CYC5/index.md#def-cyc5-line-intersection)の導入）。$c_1(L)\alpha$ はCYC5で $D_L(\alpha)$ と書いた演算、すなわち[Chowの第一Chern演算](../CYC6/index.md#def-cyc6-chow-chern)です。非被約な $D$ でも $[D]$ は長さを含む基本サイクルです。

<a id="prop-cyc9-divisor-product"></a>

<!-- formal-statement-start -->
> **命題（Cartier因子と交叉積）**
> $X$ を滑らかな純次元の有限型分離 $k$-スキーム、$D$ を有効Cartier因子、$L=\mathcal O_X(D)$ とする。任意の $\alpha\in CH_d(X)$ について

$$
[D]\cdot\alpha=c_1(L)\alpha\in CH_{d-1}(X).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$h:D\hookrightarrow X$ は長さ1の正則埋込みです。$h\times\operatorname{id}_X$ と $\Delta$ のファイバー積は $D$ であり、そこへの二つの順番のrefined Gysin写像は一致します。これは Fulton, *Intersection Theory*, Theorem 6.4（任意の二つの正則埋込みのrefined Gysin写像の可換性）を $X\times X$ 上のこの二つの埋込みに適用したものです。

[refined Gysin写像の整合性](#thm-cyc9-gysin-compatibility)の外積の式を $[X]\times\alpha$ に適用すると、最初に $h\times\operatorname{id}_X$ で引き戻した類は $[D]\times\alpha$（$D\times X$ 上）です。

ここで $h^![X]=[D]$ は、正則埋込み自身への特殊化で錐が法束全体となることから従います。次に対角で引き戻して $D$ 上の類を得ます。

逆の順番では先に $\Delta^!([X]\times\alpha)=\alpha$（[Chow環の単位元](#thm-cyc9-chow-ring)）、次に $h^!\alpha$ を得ます。固有押し出しとの整合性から

$$
[D]\cdot\alpha=h_*h^!\alpha.
$$

整閉部分 $V$ の類を入力にします。$d=0$ なら両辺は負の次元のChow群に属するので零です。以下 $d\ge1$ とします。$V$ が $D$ に含まれなければ $D$ の方程式の制限は非零因子です。引き戻しの錐は階数1の法束全体なので、Gysinの結果はその零スキームの基本サイクルです。[有効Cartier因子との交叉の局所長表示](../CYC5/index.md#prop-cyc5-local-length)が与える $c_1(L)[V]$ と一致します。

$V$ が $D$ に含まれるなら、制限されたイデアルは零なので錐は $V$ 自身です。$I$ を $D$ の定義イデアル層とします。

局所方程式 $g$ に対して、線束 $L$ の基底は $1/g$、余法層の基底は $g+I^2$ です。別の局所方程式を $\widetilde g=vg$（$v$ は単元）とすると、それぞれの基底の変換は

$$
\frac{1}{\widetilde g}=v^{-1}\frac{1}{g},
\qquad
\widetilde g+I^2=v(g+I^2)
$$

となります。変換係数が互いに逆なので、余法層の双対である法束 $N_{D/X}$ は $L|_D$ と一致します。錐 $V$ は $L|_V$ の零切断として入ります。

[線束の零切断の自己交叉](../CYC8/index.md#prop-cyc8-line-self-intersection)の計算で、束pullbackの逆を取ると $c_1(L|_V)[V]$ です。[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)を包含 $V\hookrightarrow X$ に適用して押し出すと $c_1(L)[V]$ になります。整サイクルの生成性と加法性で結論を得ます。
<!-- proof-end -->

## 6. 二つの射影曲面の環

### 6.1 射影平面

$H=[L]\in CH^1(\mathbb P^2)$ を直線の類とします。二つの直線は線形形式の比の主因子で有理同値なので、$H^2$ は異なる二直線で計算できます。[対角による交叉積の定義例](#def-cyc9-intersection-product)から $H^2=[P]$ です。同じ直線の集合の交叉は直線ですが、類の積は点になります。$H^3=0$ は余次元3の群が零だからです。

[射影空間のChow群](../CYC4/index.md#thm-cyc4-projective-chow)から余次元0,1,2の群はそれぞれ $[\mathbb P^2],H,[P]$ で生成される自由階数1の群です。したがって多項式を評価する準同型は

$$
\mathbb Z[h]/(h^3)\xrightarrow{\simeq}CH^*(\mathbb P^2),
\qquad h\mapsto H.
$$

次数0,1,2の基底がそれぞれ対応するので、全射だけでなく単射です。

### 6.2 射影直線の積

$X=\mathbb P^1\times\mathbb P^1$、$P,Q$ を $k$ 有理点とし、$A=[P\times\mathbb P^1]$、$B=[\mathbb P^1\times Q]$ とします。[射影空間のChow群](../CYC4/index.md#thm-cyc4-projective-chow)より、射影直線上の任意の二つの有理点は有理同値です。第一因子の点を別の有理点に移せば二つのファイバーは空の交叉となり、点の有理同値は[外積の有理同値との両立](#thm-cyc9-exterior-descent)で保たれるので $A^2=0$ です。第二因子でも同様に、異なる二点のファイバーが交わらず $B^2=0$ です。

$A,B$ の台の交叉は $(P,Q)$ だけです。$P,Q$ の近傍でそれぞれの点を零とするアフィン座標を $x,y$ とし、第二の $X$ の座標を $x',y'$ とします。

第一因子では $x=0$、第二因子では $y'=0$ なので、台の積の環は $R=k[y,x']$ です。対角条件は $x',-y$ となり、順に割った商は

$$
R/(x')=k[y],\qquad R/(x',-y)=k
$$

です。各元がその直前の整域で非零因子で、最後の商が零環でないため長さ2の正則列です。[正則な引き戻しにおける交叉の基本サイクル](#prop-cyc9-regular-restriction)により $AB=[(P,Q)]$ です。

$X$ は $\mathbb P^1$ 上の自明階数2の束の射影束でもあります。[Chow群の射影束公式](../CYC6/index.md#thm-cyc6-projective-bundle-formula)から基底の $[\mathbb P^1],[P]$ のpullbackと、それに商線束の第一Chern演算を一度作用させた類が加法群の基底になります。pullbackはそれぞれ $[X],A$ です。商線束は第二因子からの $\mathcal O(1)$ の引き戻しなので、第二因子の一点を切り出す切断を取り、[Cartier因子と交叉積](#prop-cyc9-divisor-product)から残る二類は $B,AB$ です。従って

$$
CH^*(X)\simeq\mathbb Z[a,b]/(a^2,b^2),
\qquad a\mapsto A,\quad b\mapsto B.
$$

特に任意の整数 $s,t,u,v$ について

$$
(sA+tB)(uA+vB)=(sv+tu)[(P,Q)].
$$

これは曲面で余次元1の類を二つ掛ける計算です。

## 7. 演習

### A1. 余次元の加法性

$X$ は滑らかな純次元5とする。$\alpha\in CH_4(X)$、$\beta\in CH_3(X)$、$\gamma\in CH_1(X)$ のとき $\alpha\beta$ と $\beta\gamma$ の出力の次元と余次元を求めよ。

- Level: A
- ID: CYC9-A1

<!-- solution-start -->
### 詳細解答

[対角による交叉積](#def-cyc9-intersection-product)で外積の次元はそれぞれ $4+3=7$ と $3+1=4$ です。対角は長さ5なので出力の次元は $7-5=2$ と $4-5=-1$ です。第一の余次元は $5-2=3$、第二の形式上の余次元は6です。$CH_{-1}(X)=0$ なので $\beta\gamma=0$ です。
<!-- solution-end -->

### A2. アフィン三次元空間の対角

$\mathbb A^3_k$ の対角のイデアルを求め、長さ3の正則列で生成されることを示せ。

- Level: A
- ID: CYC9-A2

<!-- solution-start -->
### 詳細解答

積の環は $k[x_1,x_2,x_3,y_1,y_2,y_3]$ です。[対角射の定義](../../../基礎論系/CAT/CAT2-02/index.md#def-cat2-02-diagonal)から $y_i$ は $x_i$ に写るので、核は $u_i=y_i-x_i$ の三つで生成されます。

実際、$y_i=x_i+u_i$ による逆変換で環は $k[x_1,x_2,x_3,u_1,u_2,u_3]$ です。

$u_1$ はこの整域の非零因子です。

$u_2$ は $u_1$ で割った商の多項式環の非零因子です。

$u_3$ は $u_1,u_2$ で割った商の多項式環の非零因子です。

最後の商は $k[x_1,x_2,x_3]$ なので零環ではありません。[正則埋込みの定義](../CYC7/index.md#def-cyc7-regular-immersion)が成立します。
<!-- solution-end -->

### A3. 射影平面での積

$\mathbb P^2_k$ の直線の類を $H$ とする。$(2+3H)(1-2H+H^2)$ を余次元別に展開せよ。

- Level: A
- ID: CYC9-A3

<!-- solution-start -->
### 詳細解答

第6.1節の環表示で $H^3=0$ です。ここで整数は単位元 $[X]$ の整数倍、$H^2$ は交叉積を表します。$X=\mathbb P^2_k$、$P$ は $k$ 有理点です。[Chow環の構造](#thm-cyc9-chow-ring)の双線形性から

$$
(2+3H)(1-2H+H^2)
=2-4H+2H^2+3H-6H^2+3H^3
$$

$$
=2-H-4H^2.
$$

次数0は $2[X]$、次数1は $-H$、次数2は $-4[P]$ です。
<!-- solution-end -->

### A4. 外積と射影

$P\in\mathbb P^2(k)$、$L\subset\mathbb P^2_k$ を直線とする。$[P]\times[L]$ の次元、台、係数を求めよ。また同じ $\mathbb P^2$ 内での $[P]\cdot[L]$ と比較せよ。

- Level: A
- ID: CYC9-A4

<!-- solution-start -->
### 詳細解答

[Chow群の外積](#def-cyc9-exterior-product)では台は $P\times L\simeq L$ です。これは被約整スキームなので生成点の局所環の長さは1です。次元は $0+1=1$ であり、係数1の曲線の類です。

同じ空間内の[対角による交叉積](#def-cyc9-intersection-product)では対角の長さ2だけさらに下げるので出力は $CH_{0+1-2}(\mathbb P^2)=0$ です。点が直線に載っている場合も結果は零であり、集合の交叉と次元が違います。
<!-- solution-end -->

### B1. 三重対角と次数

$X$ を滑らかな純次元3、$\alpha,\beta,\gamma\in CH^1(X)$ とする。三重対角への一度のGysin写像で $\alpha\beta\gamma$ を表し、中間群の次元を両方の括弧で追跡せよ。

- Level: B
- ID: CYC9-B1

<!-- solution-start -->
### 詳細解答

各入力は $CH_2(X)$ に属します。[外積の有理同値との両立](#thm-cyc9-exterior-descent)により、三重外積 $A=\alpha\times\beta\times\gamma$ は $CH_6(X^3)$ に属します。$i_{12},i_{23}:X^2\hookrightarrow X^3$ を第4節の写像とすると、いずれも長さ3です。

$$
CH_6(X^3)\xrightarrow{i_{12}^!}CH_3(X^2)
\xrightarrow{\Delta^!}CH_0(X).
$$

最初の類は[refined Gysin写像の整合性](#thm-cyc9-gysin-compatibility)の外積の式で $(\alpha\beta)\times\gamma$ です。実際 $\alpha\beta$ の次元は $2+2-3=1$、それに次元2を加えて3になります。もう一つの順番では中間類は $\alpha\times(\beta\gamma)$ で次元は $2+1=3$ です。両者とも合成が小対角 $D$ なので合成の整合性により $D^!A$ です。小対角の長さは6で $6-6=0$、出力は余次元3です。
<!-- solution-end -->

### B2. 接触する二曲線

平面の $y=0$ と $y=x^4$ の原点で、対角による交叉を計算せよ。引き戻した対角の正則性と局所環の長さを示し、原点上の類と $\mathbb A^2$ 上の類を区別せよ。

- Level: B
- ID: CYC9-B2

<!-- solution-start -->
### 詳細解答

曲線はそれぞれ $x=a$ と $x'=b$ でパラメータ付けられます。積の環は $k[a,b]$、対角の式は $b-a,b^4$ です。最初は整域の非零因子で、商は $k[b]$ です。次の $b^4$ も非零因子で、商は $k[b]/(b^4)$ になります。

この環は極大イデアル $(b)$ を持ち、濾過

$$
0\subset(b^3)\subset(b^2)\subset(b)\subset k[b]/(b^4)
$$

の四つの商がそれぞれ $k$ なので長さ4です。[正則な引き戻しにおける交叉の基本サイクル](#prop-cyc9-regular-restriction)の証明の通り、法束上のサイクルの係数も4となり、逆pullbackは原点上で $4[P]$ です。[アフィン空間のChow群](../CYC4/index.md#cor-cyc4-affine-chow)から $CH_0(\mathbb A^2)=0$ なので押し出した類は零です。
<!-- solution-end -->

### B3. ファイバー同士の積

$X=\mathbb P^1\times\mathbb P^1$ の第6節の $A,B$ について、$(2A+3B)^2$ と $(2A+3B)(A-2B)$ を計算せよ。また $A^2=0$ が集合の交叉からは得られない理由を述べよ。

- Level: B
- ID: CYC9-B3

<!-- solution-start -->
### 詳細解答

第6.2節で求めた積は $A^2=B^2=0$、$AB=BA=[(P,Q)]$ です。[Chow環の構造](#thm-cyc9-chow-ring)から

$$
(2A+3B)^2=4A^2+12AB+9B^2=12[(P,Q)],
$$

$$
(2A+3B)(A-2B)=2A^2-4AB+3BA-6B^2=-[(P,Q)].
$$

同じファイバーの集合としての交叉はファイバー自身です。しかし $A$ は別の点のファイバーと有理同値で、積は代表元に依存しません。異なる二ファイバーなら交叉は空なので、[正則な引き戻しにおける交叉の基本サイクル](#prop-cyc9-regular-restriction)の空の場合から $A^2=0$ です。
<!-- solution-end -->

### C1. 自己交叉を二通りで計算する

$X=\mathbb P^2_k$、$D=V(X_0)$、$H=[D]$ とする。$H^2$ を (i) 代表の直線を動かす方法、(ii) $D$ 上の線束の第一Chern演算を使う方法で計算し、なぜ対角を $D\times D$ に制限して二本の正則列とみなせないか説明せよ。

- Level: C
- ID: CYC9-C1

<!-- solution-start -->
### 詳細解答

(i) $M=V(X_1)$ とします。有理関数 $X_1/X_0$ の因子は $M-D$ なので、$[M]=[D]$ です。

[対角による交叉積](#def-cyc9-intersection-product)は類だけに依存するため $H^2=[D]\cdot[M]$ です。

点 $P=[0:0:1]$ のアフィン近傍では $D\times M$ の環が $k[y,x']$、対角の式が $x',-y$ です。

順次商は $k[y]$ と $k$ であり正則列です。最後の商の長さは1なので[正則な引き戻しにおける交叉の基本サイクル](#prop-cyc9-regular-restriction)から $H^2=[P]$ です。

(ii) $h:D\hookrightarrow X$ とします。$\mathcal O_X(D)=\mathcal O_X(1)$ なので、その制限は $\mathcal O_D(1)$ です。

[Cartier因子と交叉積](#prop-cyc9-divisor-product)を適用します。

[線束との交叉演算の加法性・可換性・射影公式](../CYC5/index.md#prop-cyc5-operations)から

$$
H^2=c_1(\mathcal O_X(1))h_*[D]
=h_*\big(c_1(\mathcal O_D(1))[D]\big).
$$

$D\simeq\mathbb P^1$ 上の座標切断 $X_1$ の零点は $P$ です。$X_2\ne0$ の開集合では $X_2$ が $\mathcal O_D(1)$ の局所基底となるので、切断の係数は局所座標 $X_1/X_2$ で位数1です。局所環をこの座標で割った商は $k$ です。[有効Cartier因子との交叉の局所長表示](../CYC5/index.md#prop-cyc5-local-length)から $c_1(\mathcal O_D(1))[D]=[P]$ となり、押し出して同じ結論を得ます。

一方 $D\times D$ の近傍では $x=x'=0$ です。対角の二本の式 $x'-x,y'-y$ は $0,y'-y$ へ制限されます。零は非零因子ではないので二本の正則列にはなりません。実際の交叉は次元1で、期待する次元0とは異なります。法束内の錐から束pullbackの逆を取る仕組みが必要であり、単に交叉スキームの基本サイクルを答えとすることはできません。
<!-- solution-end -->

## 8. 次講への接続

外積と対角のGysin写像で交叉積が定まり、余次元を次数とする可換環が得られました。積の値は有理同値で決まり、集合として交わる部分の次元や点数だけでは決まりません。次講では複素数体上で、交叉積とコホモロジーの積の関係を学びます。

参考：W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, §1.10, §6.2, §6.4–6.5, §8.1–8.3。一般のGysin写像の整合性は本文で番号を指定して引用した。[Stacks Project §42.61](https://stacks.math.columbia.edu/tag/0FBU)、[§42.62](https://stacks.math.columbia.edu/tag/0FC0) も外積・対角による構成を扱う。
