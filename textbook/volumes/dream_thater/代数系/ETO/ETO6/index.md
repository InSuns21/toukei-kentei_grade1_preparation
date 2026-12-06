# ETO6 固有基底変換・滑らかな基底変換の主張と適用条件

前講までは一つのスキームのコホモロジーを計算しました。今度はパラメータ $s$ に応じてスキームが変わる族 $f:X\to S$ を考えます。例えば射影直線の族では、各点に直線が載っています。族全体を調べてから一つの点に制限する方法と、先にその点の図形を取り出して計算する方法は一致するでしょうか。本講では二種類の基底変換定理を用いて、その一致を保証する条件を区別します。

## 1. 族と係数を同時に移す

[スキームの基底変換](../../AG/AG3-05/index.md#def-ag3-05-base-change) を使い、射 $g:S'\to S$ に沿って $X'=X\times_S S'$ を作ります。射 $f':X'\to S'$ と $g':X'\to X$ はそれぞれ右側と左側への射影です。次の正方形はファイバー積を表す可換図式です。

$$
\begin{array}{ccc}
X'&\xrightarrow{g'}&X\\
{\scriptstyle f'}\downarrow&&\downarrow{\scriptstyle f}\\
S'&\xrightarrow{g}&S
\end{array}
$$

例えば $S=\operatorname{Spec}k[t]$、$X=\operatorname{Spec}k[t,x]/(x^2-t)$、$S'=\operatorname{Spec}k$、$g$ を $t\mapsto a$ から来る射とします。[ファイバーの計算法](../../AG/AG3-05/index.md#prop-ag3-05-fiber-coordinate) により

$$
k[t,x]/(x^2-t)\otimes_{k[t]}k
\simeq k[x]/(x^2-a).
$$

$a=0$ なら非被約な一点、$a=1$ かつ標数が2でなければ相異なる二点です。基底を変えることは、方程式の係数を変えることに対応します。

アーベル群のエタール層 $\mathcal F$ も移す必要があります。逆像層 $g'^{-1}\mathcal F$ は、元の層の局所切断を新しいスキームに制限して層化したものです。構造層加群のテンソル積を伴う引き戻しとは区別します。幾何点 $\bar x'$ の茎は $\mathcal F_{g'(\bar x')}$ と同型で、逆像は完全です（Stacks Project, [§59.29](https://stacks.math.columbia.edu/tag/03PN), [§59.36](https://stacks.math.columbia.edu/tag/03PZ)）。例えば定数層の逆像は同じ群の定数層です。茎での完全性を使うのは [幾何点の茎による層の同型判定](../ETO3/index.md#thm-eto3-geometric-stalk-detection) と整合します。

## 2. 族全体のコホモロジーを層にする

各エタール近傍 $U\to S$ について $X_U=X\times_S U$ を作ります。$X_U\to X$ は [エタール代数の基底変換](../ETO1/index.md#prop-eto1-base-change) によりエタールです。まず $X_U$ 上の切断を集めることで、基底の上に層を作ります。

<a id="def-eto6-direct-image"></a>

<!-- formal-statement-start -->
> **定義（エタール層の直像）**
>
> スキームの射 $f:X\to S$ と $X$ 上のアーベル群のエタール層 $\mathcal F$ に対し、直像 $f_*\mathcal F$ は $S$ の小エタールsite の対象 $U\to S$ に

$$
(f_*\mathcal F)(U)=\mathcal F(X_U)
$$

> を対応させ、制限をファイバー積の射による制限とする層である。
<!-- formal-statement-end -->

$U$ のエタール被覆を $X_U$ に引き戻すとエタール被覆になるので、[エタール被覆による層条件](../ETO3/index.md#thm-eto3-cover-sheaf-test) が直像にも成立します。

<!-- definition-example-start: def-eto6-direct-image -->
**定義の確認**。$X=S\amalg S$ とし、$f$ は各成分上で恒等射とします。群 $A$ の定数層を $\underline A$ と書きます。$X_U=U\amalg U$ なので

$$
(f_*\underline A)(U)=\underline A(U)\times\underline A(U).
$$

制限は成分ごとに行います。被覆上で整合する二組の切断はそれぞれ一意に貼り合わさるため、確かに層です。$S$ が代数閉体のスペクトルなら $S$ における値は $A^2$ です。
<!-- definition-example-end -->

[エタール大域切断の左完全性](../ETO4/index.md#prop-eto4-left-exact) と同じく、直像は左完全です。実際、層の核は各対象で核を取って作れるので、直像は核を保ちます。全射は局所での持ち上げを要求するため、一般には保たれません。そこで [エタールコホモロジー](../ETO4/index.md#def-eto4-etale-cohomology) と同じ入射分解の操作を、直像に適用します。

<a id="def-eto6-higher-direct-image"></a>

<!-- formal-statement-start -->
> **定義（エタール層の高次直像）**
>
> スキームの射 $f:X\to S$ とアーベル群のエタール層 $\mathcal F$ に対し、入射分解 $\mathcal F\to I^\bullet$ を取る。整数 $q\geq0$ について、層の複体のコホモロジーを

$$
R^qf_*\mathcal F=\mathcal H^q(f_*I^\bullet)
$$

> と定める。ここで層のコホモロジーとは微分の核を一つ前の微分の像で割った層である。
<!-- formal-statement-end -->

直像の左完全性により $R^0f_*\mathcal F=f_*\mathcal F$ です。入射分解の選択に依存しないことは導来関手の構成によります。

<!-- definition-example-start: def-eto6-higher-direct-image -->
**定義の確認**。$f=\operatorname{id}_S$ の場合は各次数で $f_*I^j=I^j$ です。入射分解の完全性から $q>0$ では $\ker d^q=\operatorname{im}d^{q-1}$。従って $R^qf_*\mathcal F=0$ となり、$q=0$ では $\ker d^0$ が $\mathcal F$ です。
<!-- definition-example-end -->

一般に $R^q f_*\mathcal F$ は、各エタール対象 $U\to S$ に群 $H^q_{\mathrm{et}}(X_U,\mathcal F|_{X_U})$ を対応させる前層の層化です（Stacks Project, [高次直像の茎に関する節](https://stacks.math.columbia.edu/tag/03Q7)）。$q=0$ では直像の定義に戻ります。高次では層化が必要であり、任意の $U$ で層の切断と元のコホモロジー群が等しいとは限りません。

幾何点での茎は層化によって変わらないため、[エタール層の幾何点での茎](../ETO3/index.md#def-eto3-geometric-stalk) の定義から

$$
(R^qf_*\mathcal F)_{\bar s}
=\varinjlim_{(U,\bar u)}H^q_{\mathrm{et}}(X_U,\mathcal F|_{X_U}).
$$

右辺では $\bar s$ を通るエタール近傍を縮めながら制限します。点での茎と、点の上の図形のコホモロジーは、まだ同一視していません。

## 3. 比較写像の向き

エタール対象を引き戻すとコホモロジー類も引き戻せます。例えば $U\to S$ の上の類は $U'=U\times_S S'$ の上に移り、さらに任意の $U'$ のエタール近傍に制限できます。この操作は近傍を縮める制限と可換です。逆像の層化と高次直像の層化により、自然な比較写像が得られます。

<a id="def-eto6-base-change-map"></a>

<!-- formal-statement-start -->
> **定義（エタールコホモロジーの基底変換写像）**
>
> 射 $f:X\to S$ と $g:S'\to S$ に対し、ファイバー積 $X'=X\times_S S'$ の射影を $f':X'\to S'$、$g':X'\to X$ とする。$X$ 上のアーベル群のエタール層 $\mathcal F$ と整数 $q\geq0$ に対し、局所コホモロジーの引き戻しから得られる自然な層の射

$$
b^q:g^{-1}R^qf_*\mathcal F
\longrightarrow R^qf'_*g'^{-1}\mathcal F
$$

> を基底変換写像と呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto6-base-change-map -->
**定義の確認**。$f$ が恒等射なら $f'$ も恒等射です。[エタール層の高次直像](#def-eto6-higher-direct-image) の計算を使うと、$q=0$ で両辺は $g^{-1}\mathcal F$、写像は恒等射です。$q>0$ で両辺は零層なので唯一の射です。いずれも引き戻しから得られ、同型です。
<!-- definition-example-end -->

自然性と一般の構成は Stacks Project, [§59.91, Remark 59.91.5](https://stacks.math.columbia.edu/tag/095S) に従います。比較写像は常に定義されますが、同型性は別の主張です。

## 4. 固有な族なら任意の基底へ移せる

[固有射](../../CYC/CYC3/index.md#def-cyc3-proper) とは、有限型、分離的、普遍閉であることです。有限型は局所的に有限個の代数生成元で記述でき、射が準コンパクトであること、分離的とは対角射が閉埋込みであること、普遍閉とは任意の基底への移し替えの後も閉集合を閉集合に写すことです。射影的な射、例えば $\mathbb P^1_S\to S$ や有限射は固有です（Stacks Project, [§29.42](https://stacks.math.columbia.edu/tag/01W0)）。普遍閉性の仮定は、点を取り出すときに族の一部が境界から逃げる現象を制御します。

係数の茎の各元がある正整数倍で零になるとき、アーベル群の層を捩れ層といいます。特に固定した整数 $n\geq1$ が層全体を零にするなら捩れ層です。

<a id="thm-eto6-proper-base-change"></a>

<!-- formal-statement-start -->
> **定理（固有基底変換定理）**
>
> $f:X\to S$ を固有射、$g:S'\to S$ を任意のスキームの射とする。$X'=X\times_S S'$ の射影を $f'$ と $g'$ とし、$\mathcal F$ を $X$ 上のアーベル群のエタール捩れ層とする。任意の整数 $q\geq0$ について自然な比較写像

$$
g^{-1}R^qf_*\mathcal F
\xrightarrow{\sim}R^qf'_*g'^{-1}\mathcal F
$$

> は同型である。
<!-- formal-statement-end -->

引用：Stacks Project, [Theorem 59.91.11 (095T)](https://stacks.math.columbia.edu/tag/095T)。一般証明には厳密Hensel局所環（分離的な根の持ち上げが可能で、剰余体が分離閉体である局所環）上への還元、射影直線上のコホモロジーの制御、一般の固有射への還元が必要です。本講では定理を入力として、その帰結と仮定を計算します。有限係数の位数が基底で可逆であるという条件は、この定理にはありません。

### 幾何ファイバーの計算へ

幾何点 $\bar s:\operatorname{Spec}\Omega\to S$ の上の図形 $X_{\bar s}=X\times_S\operatorname{Spec}\Omega$ を幾何ファイバーと呼びます。ここでは $\Omega$ を代数閉体とします。

<a id="prop-eto6-fiber-stalk"></a>

<!-- formal-statement-start -->
> **命題（固有射の幾何ファイバーと茎の同定）**
>
> $f:X\to S$ を固有射、$\mathcal F$ をアーベル群のエタール捩れ層、$\bar s:\operatorname{Spec}\Omega\to S$ を代数閉体からの幾何点とする。整数 $q\geq0$ に対し

$$
(R^qf_*\mathcal F)_{\bar s}
\simeq H^q_{\mathrm{et}}(X_{\bar s},\mathcal F|_{X_{\bar s}}).
$$
<!-- formal-statement-end -->

ポイントは、任意の幾何点への基底変換が許されるため、近傍の極限を図形一つの計算に置き換えられることです。

<!-- proof-start -->
### 証明

[固有基底変換定理](#thm-eto6-proper-base-change) に $S'=\operatorname{Spec}\Omega$、$g=\bar s$ を代入します。$g':X_{\bar s}\to X$ を射影、$f_{\bar s}:X_{\bar s}\to\operatorname{Spec}\Omega$ を構造射とすると

$$
\bar s^{-1}R^q f_*\mathcal F
\simeq R^q(f_{\bar s})_*g'^{-1}\mathcal F.
$$

代数閉体の小エタールsite 上のアーベル群の層はアーベル群に対応し、大域切断は完全です（[体のエタールコホモロジーとGaloisコホモロジー](../ETO4/index.md#thm-eto4-field-comparison) の背景にある体の層の同値で、Galois群は自明）。左辺の大域切断は元の層の $\bar s$ での茎です。

右辺の大域切断を計算するために $\mathcal F|_{X_{\bar s}}\to J^\bullet$ を入射分解とします。大域切断が完全なので層のコホモロジーと交換でき、

$$
\Gamma(\operatorname{Spec}\Omega,\mathcal H^q((f_{\bar s})_*J^\bullet))
=H^q(\Gamma(\operatorname{Spec}\Omega,(f_{\bar s})_*J^\bullet)).
$$

[エタール層の直像](#def-eto6-direct-image) により右辺は $H^q(\Gamma(X_{\bar s},J^\bullet))$ です。[エタールコホモロジー](../ETO4/index.md#def-eto4-etale-cohomology) の定義からこれが所望の群です。
<!-- proof-end -->

### 射影直線の族

$f:\mathbb P^1_S\to S$ とし、$n$ は $S$ で可逆、係数は [1のn乗根のエタール層](../ETO5/index.md#def-eto5-roots-of-unity) $\mu_n$ とします。これは $n$ で零になる捩れ層で、$f$ は射影的なので固有です。任意の $\bar s$ に対して幾何ファイバーは $\mathbb P^1_\Omega$ です。

[射影直線上のO(d)の大域切断](../../AG/AG2-06/index.md#thm-ag2-06-p1-sections) を $d=0$ に適用すると大域単元は $\Omega^\times$。[射影直線のPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard) は $\mathbb Z$ です。[Kummer列の低次コホモロジー](../ETO5/index.md#thm-eto5-kummer-cohomology) の第一列に代入すると

$$
0\to \Omega^\times/(\Omega^\times)^n
\to H^1_{\mathrm{et}}(\mathbb P^1_\Omega,\mu_n)
\to \mathbb Z[n]\to0.
$$

代数閉性から左端は零、整数群に非零の捩れ元はないので右端も零です。従って $H^1=0$。さらに滑らかな射影曲線の有限係数計算（Stacks Project, [Lemma 59.69.1 (03RQ)](https://stacks.math.columbia.edu/tag/03RQ)）から二次群は $\mathbb Z/n\mathbb Z$、三次以上は零です。二次群の生成元は [有限係数の第一Chern類](../ETO5/index.md#def-eto5-first-chern) の $c_{1,n}(\mathcal O(1))$ です。実際 Kummer列の第二列により $\mathbb Z/n\mathbb Z$ が二次群に単射となり、両群の位数が同じなので全射でもあります。

[固有射の幾何ファイバーと茎の同定](#prop-eto6-fiber-stalk) から

$$
(R^q f_*\mu_n)_{\bar s}\simeq
\begin{cases}
\mu_n(\Omega)&q=0,\\
\mathbb Z/n\mathbb Z&q=2,\\
0&q=1\ \text{または}\ q\geq3.
\end{cases}
$$

これは茎の計算です。茎の群が同型という情報だけでは一般に層の貼り合わせ方までは決まりません。ただし全ての茎が零なら [幾何点の茎による層の同型判定](../ETO3/index.md#thm-eto3-geometric-stalk-detection) により層も零です。よって $R^1f_*\mu_n=0$ であり、三次以上も零です。

## 5. 滑らかな基底側の射なら固有性を要求しない

射 $g:S'\to S$ が滑らかであるとは、局所的に有限表示の滑らかな代数に対応することです。[有限表示代数の滑らかさ](../../AG/AG3-12/index.md#def-ag3-12-smooth-algebra) の条件は平方零の誤差を持つ商環への写像を持ち上げられることでした。例えば $S'=\mathbb A^1_S$ の射影では変数の像を任意に持ち上げられます。

射が準コンパクトとは基底の準コンパクトな開集合の逆像が準コンパクトであること、準分離的とは対角射が準コンパクトであることです。ここでは例えば有限型の分離的射はこの両条件を満たします。

<a id="thm-eto6-smooth-base-change"></a>

<!-- formal-statement-start -->
> **定理（滑らかな基底変換定理）**
>
> $f:X\to S$ を準コンパクトかつ準分離的な射、$g:S'\to S$ を滑らかな射とする。$X'=X\times_S S'$ の射影を $f'$ と $g'$ とする。正整数 $n$ が $S$ 上で可逆であり、$\mathcal F$ が $X$ 上の $n$ で零になるアーベル群のエタール層なら、任意の整数 $q\geq0$ について自然な比較写像

$$
g^{-1}R^qf_*\mathcal F
\xrightarrow{\sim}R^qf'_*g'^{-1}\mathcal F
$$

> は同型である。
<!-- formal-statement-end -->

引用：Stacks Project, [Theorem 59.89.2 (0EYU)](https://stacks.math.columbia.edu/tag/0EYU) の固定 $n$ 版。一般証明では滑らかな射をエタール局所でアフィン空間への射に還元し、曲線方向のコホモロジーと逆像を取った入射層の高次直像の消滅を調べます。この理論の証明は原典に委ね、ここでは適用を学びます。

| 条件 | 固有基底変換 | 滑らかな基底変換 |
|---|---|---|
| 族の射 $f$ | 固有 | 準コンパクト・準分離的 |
| 基底を動かす射 $g$ | 任意 | 滑らか |
| 係数 | 捩れ層 | 本講では $n$ で零、$n$ 可逆 |

右列は $f$ が滑らかなら任意の $g$ に沿って交換できるという主張ではありません。滑らかさを要求する矢印の位置が重要です。

例えば $S=\mathbb A^1_k$、$X=D(t)$、$f$ を開埋込みとし、$S'=\mathbb A^1_S$、$g$ を射影とします。$f$ は主開埋込みなのでアフィンかつ分離的、従って準コンパクト・準分離的です。$g$ は上の持ち上げ条件を満たします。$\operatorname{char}k\nmid n$ なら $\underline{\mathbb Z/n\mathbb Z}$ を係数に取り、滑らかな基底変換定理を使えます。ここで $f$ は固有ではありません。

## 6. 条件を外すと何が壊れるか

### 固有でない族の退化

$k$ を代数閉体、$n>1$ を $k$ で可逆とします。$S=\operatorname{Spec}k[t]$、$X=D(t)\subset S$、$j:X\to S$ を開埋込みとします。原点 $\bar 0$ の幾何ファイバーは

$$
k[t,t^{-1}]\otimes_{k[t]} k
\simeq k[u]/(0u-1)=0
$$

のスペクトルなので空です。従って空の図形上の零次コホモロジーは零群です。

一方、$A=\mathbb Z/n\mathbb Z$ とし、$j_*\underline A$ の原点での茎を考えます。$1\in A$ による定数切断がどのエタール近傍でも零にならないことを確認します。

原点を通るエタール近傍 $U\to S$ は開写像です（Stacks Project, [エタール射の開性](https://stacks.math.columbia.edu/tag/02GH)）。その像は原点を含む開集合であり、$D(t)$ と交わります。

従って $U\times_S X$ は空でなく、定数切断 $1$ と $0$ は異なります。よって茎に非零元が残ります。

$$
(j_*\underline A)_{\bar 0}\ne0,\qquad
H^0_{\mathrm{et}}(X_{\bar 0},\underline A)=0.
$$

原点への射は滑らかでもありません。例えば $k[t]\to k$ の上で $t$ を $\epsilon$ に送る $k[\epsilon]/(\epsilon^2)$ を取ると、$t$ を零に送る商環への写像はその基底代数写像に沿って持ち上がりません。従って二つの定理のどちらも適用できません。開曲線の族では、近傍で存在する成分が特定の点で消えることがあるのです。

### 標数と係数の衝突

滑らかな基底変換の係数条件も実質的です。代数閉体 $k$ の標数を $p>0$ とし、$f:\mathbb A^1_k\to\operatorname{Spec}k$、$g:\mathbb A^1_k\to\operatorname{Spec}k$ を取ります。二つのアフィン直線の座標を $x,t$ とします。両射は滑らかでアフィンですが、係数を $\underline{\mathbb F_p}$ にすると比較写像は一次で全射とは限りません。

計算には Artin–Schreier 列を使います。標数 $p$ のスキーム上の正則関数の加法群の層を $\mathbb G_a$ とすると

$$
0\to\underline{\mathbb F_p}\to\mathbb G_a
\xrightarrow{z\mapsto z^p-z}\mathbb G_a\to0
$$

は完全です。核は $Z^p-Z=\prod_{a\in\mathbb F_p}(Z-a)$ の相異なる根からなり、局所定数です。全射性は任意の局所関数 $b$ に対して $Z^p-Z-b$ を根とする有限自由被覆を作れば分かります。導関数は $-1$ なので [標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale) が使えます。アフィン上の $\mathbb G_a$ の高次コホモロジーは零です（Stacks Project, [§59.63](https://stacks.math.columbia.edu/tag/0A3J)）。従って [エタールコホモロジーの長完全列](../ETO4/index.md#thm-eto4-long-exact) から任意の体 $L$（標数 $p$）について

$$
H^1_{\mathrm{et}}(\mathbb A^1_L,\underline{\mathbb F_p})
\simeq L[x]/\{h^p-h:h\in L[x]\}
$$

を得ます。右辺は加法群としての商です。

$S'=\mathbb A^1_k$ の幾何的生成点の体を $\Omega=\overline{k(t)}$ とします。左辺の直像を引き戻した層は定数層で、茎は $k[x]$ の上の商です。右辺の茎には族全体の方程式 $z^p-z=tx$ から来る類があります。もしその類が左辺の像なら、幾何ファイバーに制限したとき、ある $a(x)\in k[x]$ に対し

$$
tx-a(x)=h(x)^p-h(x),\qquad h(x)\in\Omega[x]
$$

となるはずです。$a(x)$ に含まれる項 $cx^{pm}$（$m>0$）に対して、次の多項式を引きます。

$$
(c^{1/p}x^m)^p-c^{1/p}x^m
=cx^{pm}-c^{1/p}x^m.
$$

$k$ は完全なので係数の根は $k$ にあります。消した項より低い次数の項だけが加わるため、最高次の該当項から順次消す操作は有限回で止まります。定数項も $k$ の Artin–Schreier 写像の像です。

こうして正の指数が全て $p$ の倍数でない代表元を取れます。左辺の一次の係数は $t-a_1\ne0$ なので非定数であり、最高次数は $p$ で割れません。

一方、$h$ が非定数なら右辺の最高次数は $p\deg h$、定数なら右辺も定数です。矛盾です。

ここでは $\Omega$ への制限を使っただけで、固有でない射の茎と幾何ファイバーを同定したわけではありません。係数の位数 $p$ が基底で可逆でないため滑らかな基底変換の仮定を失い、新しい Artin–Schreier 類が現れました。

## 7. 演習

<a id="eto6-a1"></a>

### ETO6-A1 係数と直像の零次

- Level: A

$S=\operatorname{Spec}\mathbb C$、$X=S\amalg S\amalg S$、$f$ を三成分の恒等射とする。$A=\mathbb Z/5\mathbb Z$ の定数層について $f_*\underline A$ の $S$ での切断とその元の個数を求めよ。

<!-- solution-start -->
**詳細解答**。[エタール層の直像](#def-eto6-direct-image) で $U=S$ とすると $X_U=X$。各成分は連結で、定数層の切断は $A$ である。三成分は互いに交わらないので任意の三つの値を独立に選べる。

$$
(f_*\underline A)(S)=A\times A\times A.
$$

元の個数は $5\cdot5\cdot5=125$。制限で三成分の順序は変わらない。
<!-- solution-end -->

<a id="eto6-a2"></a>

### ETO6-A2 二つの定理の仮定

- Level: A

標数3の代数閉体 $k$ と空でない $k$-スキーム $S$ を取り、係数を $\underline{\mathbb Z/3\mathbb Z}$ とする。族 $\mathbb P^1_S\to S$ の任意の基底への移し替えに固有基底変換を適用できるか。滑らかな基底変換の本講の条件は満たすか。

<!-- solution-start -->
**詳細解答**。射影直線の射は固有、係数は3倍で零となる捩れ層である。[固有基底変換定理](#thm-eto6-proper-base-change) は可逆性を要求しないため、任意の基底への移し替えに適用できる。一方 $3=0$ が $k$ で成立するので、3は非零の局所環で単元ではない。[滑らかな基底変換定理](#thm-eto6-smooth-base-change) の係数条件は満たさない。固有性による同型が失われるわけではない。
<!-- solution-end -->

<a id="eto6-a3"></a>

### ETO6-A3 幾何ファイバー

- Level: A

$k=\mathbb C$、$S=\operatorname{Spec}k[t]$、$X=\operatorname{Spec}k[t,x]/(x^2-t)$ とする。$t=4$ と $t=0$ のファイバーの環を求め、係数 $\underline{\mathbb Z/3\mathbb Z}$ の零次コホモロジーを比較せよ。

<!-- solution-start -->
**詳細解答**。[ファイバーの計算法](../../AG/AG3-05/index.md#prop-ag3-05-fiber-coordinate) で $t=a$ を代入すると環は $k[x]/(x^2-a)$。

$a=4$ では $x^2-4=(x-2)(x+2)$ であり、二因子は互いに素なので中国剰余定理から環は $k\times k$。スペクトルは二つの点である。

$a=0$ では環は $k[x]/(x^2)$。唯一の素イデアルは $(x)$ であり、スペクトルは連結である。定数層の大域切断は連結成分ごとに一定なので、零次群はそれぞれ

$$
(\mathbb Z/3\mathbb Z)^2,\qquad \mathbb Z/3\mathbb Z.
$$

固有性があっても異なる点での群が同型になるとは限らない。
<!-- solution-end -->

<a id="eto6-a4"></a>

### ETO6-A4 滑らかな矢印

- Level: A

$S=\mathbb A^1_{\mathbb C}$、$X=D(t)$、$f:X\to S$ を包含とする。$S'=\mathbb A^1_S$ とし、$g:S'\to S$ は射影とする。$X'$ を式で表し、5を係数の位数としてどの定理を使えるか判定せよ。

<!-- solution-start -->
**詳細解答**。$S'$ の環を $\mathbb C[t,u]$ とすると

$$
\mathbb C[t,t^{-1}]\otimes_{\mathbb C[t]}\mathbb C[t,u]
\simeq\mathbb C[t,t^{-1},u].
$$

したがって $X'=D(t)\times\mathbb A^1_{\mathbb C}$ である。$f$ はアフィンの開埋込みで準コンパクトかつ分離的。$g$ の環は多項式環で、平方零の商環における変数 $u$ の像は任意に持ち上げられる。有限表示でもあるので [有限表示代数の滑らかさ](../../AG/AG3-12/index.md#def-ag3-12-smooth-algebra) を満たす。5は $\mathbb C$ で可逆だから [滑らかな基底変換定理](#thm-eto6-smooth-base-change) を使える。$f(X)=D(t)$ は閉集合でないため $f$ は固有でない。
<!-- solution-end -->

<a id="eto6-b1"></a>

### ETO6-B1 射影直線の次数別の茎

- Level: B

$f:\mathbb P^1_{\mathbb C[t]}\to\operatorname{Spec}\mathbb C[t]$、係数 $\mu_6$ とする。任意の幾何点で $R^1 f_*\mu_6$ と $R^2 f_*\mu_6$ の茎を求め、$\mathcal O(4)$ の第一Chern類の位数を求めよ。

<!-- solution-start -->
**詳細解答**。射は射影的で固有、$\mu_6$ は6で零になる。[固有射の幾何ファイバーと茎の同定](#prop-eto6-fiber-stalk) により幾何ファイバー $\mathbb P^1_\Omega$ で計算する。

大域単元は $\Omega^\times$（[射影直線上のO(d)の大域切断](../../AG/AG2-06/index.md#thm-ag2-06-p1-sections)）、Picard群は $\mathbb Z$（[射影直線のPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard)）。[Kummer列の低次コホモロジー](../ETO5/index.md#thm-eto5-kummer-cohomology) から

$$
0\to \Omega^\times/(\Omega^\times)^6
\to H^1_{\mathrm{et}}(\mathbb P^1_\Omega,\mu_6)
\to\mathbb Z[6]\to0.
$$

両端が零なので一次の茎は零。二次は本文で用いた [滑らかな射影曲線の計算](https://stacks.math.columbia.edu/tag/03RQ) と Kummer列の単射を合わせて $\mathbb Z/6\mathbb Z$ であり、$\mathcal O(1)$ の類が生成元である。$\mathcal O(4)$ の類はその4倍。$4m=0\bmod6$ は $3\mid m$ と同値なので位数は3である。
<!-- solution-end -->

<a id="eto6-b2"></a>

### ETO6-B2 消える開集合

- Level: B

$S=\mathbb A^1_{\mathbb C}$、$X=D(t)$、$j:X\to S$、$A=\mathbb Z/2\mathbb Z$ とする。原点での比較写像 $b^0$ が単射でないことを、近傍の切断を使って示せ。

<!-- solution-start -->
**詳細解答**。原点へ制限すると $t=0$ と $t$ が単元である条件を同時に課すため環は零環。従ってファイバーは空で、比較写像の右辺は零群。

左辺は $(j_*\underline A)_{\bar0}$ である。[エタール層の直像](#def-eto6-direct-image) と [エタール層の幾何点での茎](../ETO3/index.md#def-eto3-geometric-stalk) によれば、定数切断 $1$ の類が零になるには原点を通るあるエタール近傍に制限したとき零にならなければならない。エタール射は開写像なので、その近傍の像は原点の開近傍であり、$D(t)$ と交わる。従って引き戻された開集合は空ではなく、定数切断 $1$ は非零である。どの近傍でも零にならず、非零の茎の元が零へ写る。よって単射でない。
<!-- solution-end -->

<a id="eto6-b3"></a>

### ETO6-B3 標数による新しい類

- Level: B

$k$ を標数2の代数閉体、$\Omega=\overline{k(t)}$ とする。Artin–Schreier 列から得た加法群の商を用いて、$\Omega[x]$ の類 $tx$ が $k[x]$ からの像に含まれないことを示せ。

<!-- solution-start -->
**詳細解答**。像に含まれれば $tx-a(x)=h(x)^2-h(x)$ となる $a\in k[x]$、$h\in\Omega[x]$ がある。

$a$ に偶数指数 $2m>0$ の項 $cx^{2m}$ があれば、$b^2=c$ となる $b\in k$ を選び、$(bx^m)^2-bx^m$ を引くとその項が消え、より低い次数の項だけが加わる。偶数指数の最大のものから繰り返せば有限回で正の偶数指数の項はなくなる。定数は $k$ の Artin–Schreier 写像の像なので消せる。

こうして $a$ を正の奇数指数だけの多項式としてよい。$tx-a$ の $x$ の係数は $t-a_1\ne0$（$t$ は $k$ 上超越的）なので非定数で、最高次数は奇数。一方 $h$ が非定数なら $h^2-h$ の最高次数は $2\deg h$ で偶数。$h$ が定数なら右辺も定数。どちらも矛盾する。このため標数2では滑らかな基底変換の位数条件を捨てられない。
<!-- solution-end -->

<a id="eto6-c1"></a>

### ETO6-C1 同じ固有な族でも茎が変わる

- Level: C

$S=\mathbb A^1_{\mathbb C}$、$X=\operatorname{Spec}\mathbb C[t,x]/(x^2-t)$、$f:X\to S$、$A=\mathbb Z/5\mathbb Z$ とする。

1. $f$ が有限射であることを示し、固有基底変換の仮定を確認せよ。
2. $t=0$ と任意の $t=a\ne0$ の幾何点で $f_*\underline A$ の茎を計算せよ。
3. $f_*\underline A$ が有限局所定数層ではないことを示せ。

<!-- solution-start -->
**詳細解答**。設問1。$x^2=t$ の関係を用いると各元を $b(t)+c(t)x$ の形にできる。モニック多項式による除法の余りが一意なので $1,x$ は $\mathbb C[t]$ 上の基底である。従って座標環は有限自由加群で $f$ は有限射、従って固有である。係数は5倍で零になるので [固有基底変換定理](#thm-eto6-proper-base-change) の仮定を満たす。

設問2。[固有射の幾何ファイバーと茎の同定](#prop-eto6-fiber-stalk) を $q=0$ に適用する。

$$
(f_*\underline A)_{\bar a}
\simeq H^0_{\mathrm{et}}(\operatorname{Spec}\mathbb C[x]/(x^2-a),\underline A).
$$

$a\ne0$ なら $\alpha^2=a$ となる $\alpha\ne0$ を選べ、因子 $x-\alpha,x+\alpha$ は互いに素である。環は $\mathbb C\times\mathbb C$、零次群は $A^2$。$a=0$ なら唯一の素点を持つ環 $\mathbb C[x]/(x^2)$ なので零次群は $A$。

設問3。[有限局所定数エタール層](../ETO3/index.md#def-eto3-locally-constant) なら原点のエタール近傍上で有限定数層となる。その近傍の原点を含む連結成分を取ってよい（ここでは有限型の複素曲線のエタール近傍を選べるので連結成分は開）。エタール射の像は開なので非零の閉点を含む。この成分上の定数層の茎は全て同じ位数を持つはずである。しかし原点上の茎は位数5、非零点上の茎は位数25で矛盾する。従って有限局所定数でない。

固有基底変換が保証したのは各点での二通りの計算の一致であり、点を変えても群が一定という性質ではない。
<!-- solution-end -->

## 8. 次講への接続

幾何ファイバーを取り出すことにより、元の体の上にあるGalois作用と、図形のコホモロジーを結び付けられます。次講は有限体の算術Frobeniusと幾何Frobeniusの区別を学びます。
