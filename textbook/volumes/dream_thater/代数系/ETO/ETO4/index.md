# ETO4 導来大域切断・有限係数の計算・長完全列

前講では根の層を作り、局所切断を貼り合わせました。局所では解が存在するのに大域では解がない場合、その障害を群の元として記録できれば、別の層の計算にも利用できます。本講ではまず切断を取ると完全性のどこまでが残るかを確認し、導来関手で障害を測ります。その後、被覆の重なりと有限体の Galois 作用という二つの計算法を比較します。

## 1. 大域切断と左完全性

[小エタールsite](../ETO3/index.md#def-eto3-small-etale-site) 上で、各対象 $U$ にアーベル群 $F(U)$ を対応させ、制限写像が群準同型であり、[エタール被覆による層条件](../ETO3/index.md#thm-eto3-cover-sheaf-test) を満たす層を扱います。零切断、和、差を取れるので、局所解同士の違いを測れます。これをアーベル群の層とし、その圏を $\operatorname{Ab}(X_{\mathrm{et}})$ と書きます。

小エタールsite の終対象（各対象から一意な射がある対象）$X\to X$ で評価すれば全体で定義された切断が得られます。この評価を、層の射についても行う関手を考えます。

<a id="def-eto4-global-sections"></a>

<!-- formal-statement-start -->
> **定義（エタール大域切断関手）**
>
> スキーム $X$ に対し、アーベル群の層 $F$ を $F(X)$ に、層の射を $X$ での準同型に送る関手を $\Gamma(X,-)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto4-global-sections -->

**定義の確認**。$X=\operatorname{Spec}k$ とし、有限アーベル群 $M=\mathbb Z/3\mathbb Z$ の[エタール定数層](../ETO3/index.md#def-eto3-constant-sheaf) を考えます。$X$ は連結なので局所定数ラベルは一つの値で決まり、$\Gamma(X,\underline M)=M$ です。

倍写像は各対象で $m\mapsto 2m$ を施し、制限と交換します。$X$ での評価も $m\mapsto 2m$ であり、恒等射と合成が保たれることは評価した準同型の恒等射・合成そのものから分かります。

<!-- definition-example-end -->

層の圏はアーベル圏で十分な入射対象を持ちます（引用：Stacks Project, [§59.14](https://stacks.math.columbia.edu/tag/03NT), [§19.7](https://stacks.math.columbia.edu/tag/01DL)）。ここで短完全な層の列とは、層の圏で像と核が一致し、左端が単射、右端が全射となる列です。[幾何点での茎](../ETO3/index.md#def-eto3-geometric-stalk) を取ると各幾何点で短完全になることと同値です。茎はフィルター付き余極限で作られ、その余極限はアーベル群の完全列を保ちます。核は対象ごとに計算でき、余核は対象ごとの余核を層化して作るため、茎は層化で変わらず、[幾何点の茎による層の同型判定](../ETO3/index.md#thm-eto3-geometric-stalk-detection) を像から核への射に適用できるため、この完全性判定が成立します（同書 §59.29）。特に層の全射は局所的に切断を持ち上げられることを意味しますが、固定した対象での全射までは要求しません。

<a id="prop-eto4-left-exact"></a>

<!-- formal-statement-start -->
> **命題（エタール大域切断の左完全性）**
>
> スキーム $X$ 上のアーベル群のエタール層の短完全列 $0\to A\xrightarrow{i}B\xrightarrow{p}C\to0$ に対し、次の列は完全である。
 
$$
0\to A(X)\xrightarrow{i_X}B(X)\xrightarrow{p_X}C(X).
$$

> さらに $\Gamma(X,-)$ は加法的である。
<!-- formal-statement-end -->

核は層のまま対象ごとに計算できるので、最初の二箇所の完全性が残ります。

<!-- proof-start -->
### 証明

各対象 $U$ で $K(U)=\ker p_U$ と置きます。制限と $p$ は交換するため、$K$ は前層です。

整合する $K$ の局所切断は $B$ の切断 $b$ に貼り合わさります。$p(b)$ の制限はすべて零なので、$C$ の層条件の一意性から $p(b)=0$。従って貼り合わされた $b$ も $K$ に属し、$K$ は層です。

短完全性から $i$ はこの核を表し、$A\simeq K$ です。$X$ で評価すると $i_X$ は単射で、像はちょうど $\ker p_X$ です。

加法は層の射の対象ごとの和なので、$X$ での評価は和と零射を保ちます。
<!-- proof-end -->

## 2. 入射分解からコホモロジーを作る

切断の全射性が失われる量を調べるため、[入射分解](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-injective-resolution) を取ります。十分な入射対象があることは上で確認したので、[分解の存在と擬同型](../../../基礎論系/CATB/CATB7-05/index.md#thm-catb7-05-resolution-existence) を適用できます。係数が有限であっても、分解の各項を有限な層に限定しません。[右導来関手](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-derived-functor) の構成を使い、切断複体の各次数で核と像の差を測ります。入射分解の微分を $d_I^j:I^j\to I^{j+1}$ とし、切断に誘導される微分を $d^j=\Gamma(X,d_I^j)$ と書きます。$j$ は余鎖複体の次数で、解析学の微分ではありません。[導来圏](../../../基礎論系/CATB/CATB7-04/index.md#def-catb7-04-derived-category) では擬同型を同型として扱うので、分解から得た複体をその同型の範囲で考えます。

<a id="def-eto4-etale-cohomology"></a>

<!-- formal-statement-start -->
> **定義（エタールコホモロジー）**
>
> スキーム $X$ 上のアーベル群のエタール層 $F$ に入射分解 $0\to F\to I^0\to I^1\to\cdots$ を取る。導来大域切断 $R\Gamma(X,F)$ は導来圏における複体 $\Gamma(X,I^\bullet)$ で表される。その次数 $j\geq0$ のコホモロジーを

$$
H^j_{\mathrm{et}}(X,F)=R^j\Gamma(X,F)
=H^j(\Gamma(X,I^\bullet))
$$

> とする。次数 $j$ の群は切断複体の微分の核を一つ前の微分の像で割った群である。負次数の項は零とし、特に $j=0$ では分母は零である。
<!-- formal-statement-end -->

[導来関手の選択独立性と0次](../../../基礎論系/CATB/CATB7-05/index.md#thm-catb7-05-derived-well-defined) を、上の加法的左完全関手に適用すると、選んだ分解によらず自然な同型が得られ、$H^0_{\mathrm{et}}(X,F)=F(X)$ です。複体そのものではなく、導来圏での同型を考えるのが重要です。

<!-- definition-example-start: def-eto4-etale-cohomology -->

**定義の確認**。$X=\operatorname{Spec}k$、$k$ を代数閉体とします。エタール射の局所標準形（Stacks Project, [Lemma 29.37.14](https://stacks.math.columbia.edu/tag/02GH)）と [標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale) を使うと、各点は有限エタール $k$-代数のスペクトルの開近傍に入ります。[体上の有限エタール代数の分類](../ETO2/index.md#thm-eto2-field-algebra) により、その近傍は $\operatorname{Spec}k$ の有限個のコピーです。従って各点は開で、任意のエタール対象 $U$ は点の直和（無限個でもよい）です。[層条件](../ETO3/index.md#thm-eto3-cover-sheaf-test) では異なる点の交差が空なので、切断は各点の値の直積になります。

$$
F(U)\simeq\prod_{u\in U}F(X).
$$

射に対する制限は点の写像に沿ったラベルの引き戻しです。これにより $F$ は $F(X)$ で決まります。この対応と定数層を取る操作は互いに逆で、群準同型にも適用できます。従って $\Gamma$ はアーベル群の圏との同値で完全です。

例えば $F=\underline{\mathbb Z}$ には [整数加群の可除性と入射性](../../../基礎論系/CATB/CATB7-05/index.md#prop-catb7-05-divisible-injective) によって

$$
0\to\underline{\mathbb Z}\to\underline{\mathbb Q}
\to\underline{\mathbb Q/\mathbb Z}\to0
$$

という入射分解があります。実際、任意の正整数 $n$ について $q\in\mathbb Q$ の $n$ 倍の逆像は $q/n$、$q+\mathbb Z$ の逆像は $q/n+\mathbb Z$ ですから両群は可除で入射的です。包含は単射、剰余射は全射でその核は $\mathbb Z$。圏同値はモノ射と延長条件を保つので、この列は層の入射分解です。切断複体は $\mathbb Q\to\mathbb Q/\mathbb Z$ なので、核は $\mathbb Z$、余核は零です。従って $H^0=\mathbb Z$、$H^j=0$（$j>0$）となります。

<!-- definition-example-end -->

## 3. 長完全列と接続写像

局所的な全射が大域で全射でない場合、持ち上げられない切断を一つ高い次数で記録できます。

<a id="thm-eto4-long-exact"></a>

<!-- formal-statement-start -->
> **定理（エタールコホモロジーの長完全列）**
>
> スキーム $X$ 上のアーベル群のエタール層の短完全列 $0\to A\to B\to C\to0$ から自然な長完全列が得られる。以下では $H^j(F)=H^j_{\mathrm{et}}(X,F)$ と略記する。

$$
0\to H^0(A)\to H^0(B)\to H^0(C)
\xrightarrow{\delta^0} H^1(A)\to\cdots
$$

$$
H^j(B)\to H^j(C)\xrightarrow{\delta^j}
H^{j+1}(A)\to H^{j+1}(B)\to\cdots
$$
<!-- formal-statement-end -->

見取り図：三つの層の入射分解を、各次数で分裂する短完全列になるよう同時に作ります。分裂は大域切断で保たれるため、切断複体の長完全列を適用できます。

<!-- proof-start -->
### 証明

まず $A,C$ を入射層 $I_A^0,I_C^0$ に埋め込みます。$I_A^0$ の[入射性](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-injective) により $A\to I_A^0$ は $u:B\to I_A^0$ に延長されます。

$B\to C\to I_C^0$ を $v$ とし、$(u,v)$ で $B$ を $I_B^0=I_A^0\oplus I_C^0$ に送ります。

$v(b)=0$ なら茎で $b$ は $A$ から来ており、さらに $u(b)=0$ なら $A$ の埋め込みの単射性から $b=0$。従ってこの射はモノ射です。

二つの入射層の直和は、射の延長を成分ごとに行えるので入射層です。

この埋め込みの三つの余核を取ります。茎で $I_A^0\oplus I_C^0$ の元を第2成分に射影する操作は余核上でも全射です。

第2成分が $C$ の像に入る元については、その $C$ の元を $B$ の元へ持ち上げ、対応する $(u,v)$ の像を引けば、第2成分を零にできます。

さらに $(a,0)$ が $B$ の像なら元の $B$ の元は $A$ から来るので、左の余核からの射は単射です。従って三余核も短完全列を作ります。

この操作を繰り返し、各段の余核への射と次の埋め込みを合成して微分を作れば、三本の入射分解となります。各次数で $I_B^j=I_A^j\oplus I_C^j$ であり、包含と射影は微分と交換します。切断を取っても有限直和は保たれるので、切断複体の列は次数ごとに短完全です。

ここで [余鎖複体のコホモロジー長完全列](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-long-exact) を適用します。$C$ 側の閉じた次数 $j$ の元 $c$ を $B$ 側の元 $b$ に持ち上げると、$p(db)=dc=0$ です。

従って $db=i(a)$ を満たす $a$ が一意に存在し、$i(da)=d^2b=0$ より $da=0$。接続写像は $[c]\mapsto[a]$ です。

持ち上げを $b+i(t)$ に変えると $a$ は $a+dt$ に変わり、類は同じです。

$c$ を境界だけ変える場合はその境界の元を持ち上げて $b$ にその微分を足せば $db$ が変わりません。

よって写像は類の選び方によらず、既習定理により全次数で完全です。[分解の比較定理](../../../基礎論系/CATB/CATB7-05/index.md#thm-catb7-05-comparison) と右導来関手の長完全列の自然性（Stacks Project, [§21.2](https://stacks.math.columbia.edu/tag/01FT)）により、分解によらず自然な列となります。
<!-- proof-end -->

特に $\delta^0(c)=0$ と $c$ が $B(X)$ から来ることは同値です。後で根を取る操作の障害をこの接続写像で測ります。

## 4. Čech 複体で重なりを計算する

[エタール被覆による層条件](../ETO3/index.md#thm-eto3-cover-sheaf-test) は二重の重なりで差が零となることを要求します。三重、四重の重なりでも差を交代符号で取ると[余鎖複体](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-complex) を作れます。重なりとは [ファイバー積](../../AG/AG3-05/index.md#def-ag3-05-fiber-product) であり、$p+1$ 個の対象を $X$ 上で積にしたものが次数 $p$ の成分です。$d^p$ は次数 $p$ から $p+1$ への写像で、次数が分かる場合には $d$ と略します。

<a id="def-eto4-cech-complex"></a>

<!-- formal-statement-start -->
> **定義（エタール被覆のČech複体）**
>
> スキーム $X$ のエタール被覆 $\mathcal U=(U_i\to X)_{i\in I}$ とアーベル群のエタール層 $F$ を取る。$U_{i_0\ldots i_p}$ を $X$ 上の指定順序のファイバー積とし、次数 $p\geq0$ の群と微分を

$$
\check C^p(\mathcal U,F)=
\prod_{i_0,\ldots,i_p}F(U_{i_0\ldots i_p}),
$$

$$
(dc)_{i_0\ldots i_{p+1}}=
\sum_{r=0}^{p+1}(-1)^r
c_{i_0\ldots\widehat{i_r}\ldots i_{p+1}}|
_{U_{i_0\ldots i_{p+1}}}
$$

> とする。添字の帽子はその因子を省いた射影での制限を表す。繰り返し添字も含める。この複体のコホモロジーを $\check H^p(\mathcal U,F)$ と書く。
<!-- formal-statement-end -->

二つの添字 $r<s$ を落とす項は、最初に $r$ を落とす場合には次の位置が $s-1$ となり、符号は $(-1)^{r+s-1}$、最初に $s$ を落とす場合は $(-1)^{r+s}$ です。制限写像は合成が一致するため項は相殺し、$d^2=0$ です。

<!-- definition-example-start: def-eto4-cech-complex -->

**定義の確認**。$X=\operatorname{Spec}k$ を $U_1=U_2=X$ の二つの恒等射で覆い、$F=\underline{\mathbb Z/5\mathbb Z}$ とします。すべての重なりが $X$ で制限は恒等写像です。次数0の元を $(1,4)$ とすると

$$
(dc)_{11}=0,\quad (dc)_{12}=3,\quad
(dc)_{21}=2,\quad (dc)_{22}=0.
$$

三重の重なり $(1,2,1)$ では $2-0+3=0$（法5）です。一般の添字でも $(c_k-c_j)-(c_k-c_i)+(c_j-c_i)=0$。核は $(a,a)$ であり、層の大域切断と一致します。

<!-- definition-example-end -->

固定した被覆だけで全エタールコホモロジーを得られるとは限りません。重なり $V\to X$ もエタールなので、$V$ 上のエタール対象を $X$ 上の対象とみなして $F$ を評価できます。この制限層を $F|_V$ と書きます。どの重なりにも高次の障害が残っていない場合には計算が一致します。

<a id="thm-eto4-cech-comparison"></a>

<!-- formal-statement-start -->
> **定理（Čechコホモロジーとエタールコホモロジーの比較）**
>
> スキーム $X$ のエタール被覆 $\mathcal U$ とアーベル群のエタール層 $F$ を取る。すべての有限の順序付き重なり $V=U_{i_0\ldots i_p}$ で、制限層に対し $H^j_{\mathrm{et}}(V,F|_V)=0$ がすべての $j>0$ で成り立つなら、自然な比較写像は全次数で同型となる。

$$
\check H^p(\mathcal U,F)\simeq H^p_{\mathrm{et}}(X,F).
$$
<!-- formal-statement-end -->

証明の機構を示します。一般の比較定理の証明は Stacks Project, [§21.10, Lemmas 21.10.2–3, 21.10.7](https://stacks.math.columbia.edu/tag/03AV) を用います。

入射分解 $F\to I^\bullet$ を取り、二つの非負整数 $p,q$ に対して群

$$
K^{p,q}=\prod_{i_0,\ldots,i_p} I^q(U_{i_0\ldots i_p})
$$

を並べます。横の写像 $d_{\mathrm h}$ は Čech 微分、縦の写像 $d_{\mathrm v}$ は入射分解の微分です。層の射は制限と可換なので $d_{\mathrm h}d_{\mathrm v}=d_{\mathrm v}d_{\mathrm h}$。次数 $n=p+q$ の全複体を

$$
\operatorname{Tot}^n K=\bigoplus_{p+q=n}K^{p,q},
\qquad D|_{K^{p,q}}=d_{\mathrm h}+(-1)^p d_{\mathrm v}
$$

とします。横に一段進むと縦の符号が逆になるため、二つの混合項が相殺して $D^2=0$ です。

横に先に計算すると、各 $I^q$ は入射層なので上記 Lemma 21.10.2 により横のコホモロジーは $p=0$ の $I^q(X)$ のみです。

縦に先に計算すると、エタール対象 $V$ 上の小エタールsite は $X_{\mathrm{et}}$ の $V$ 上のスライスsite に一致します。

アーベル群の層を定数環層 $\underline{\mathbb Z}$ の加群とみなし、Stacks Project の [Lemma 21.7.1](https://stacks.math.columbia.edu/tag/03F3) を適用すると、制限は完全で入射性を保つので、次の同型が得られます。

$$
H^q(I^\bullet(V))\simeq H^q_{\mathrm{et}}(V,F|_V).
$$

アーベル群の直積は核と像を成分ごとに取れるため、仮定により縦の正次数は零、次数0は $\check C^p(\mathcal U,F)$ です。

従って増大射による二つの複体の写像

$$
\Gamma(X,I^\bullet)\longrightarrow\operatorname{Tot}^\bullet K
\longleftarrow\check C^\bullet(\mathcal U,F)
$$

がともに擬同型となります。この最後の比較（非負二重複体を一方向ずつ計算する根拠）は引用した一般定理によります。左の複体はエタールコホモロジー、右の複体は固定被覆の Čech コホモロジーを計算します。単なる被覆条件だけでは縦方向の消滅は保証されません。後の有限体の例でこの限界を確認します。

## 5. 体の上では Galois 作用に翻訳できる

$X=\operatorname{Spec}k$ の幾何点を分離閉包 $k^{\mathrm{sep}}$ から取ります。その点での[茎](../ETO3/index.md#def-eto3-geometric-stalk) は近傍の切断を細分による一致で同一視した群です。[絶対 Galois 群](../ETO2/index.md#def-eto2-absolute-galois) を $G_k$ と書きます。根の置換だけでなく、層の茎に加法がある場合は [離散連続Galois加群](../../GCO/GCO1/index.md#def-gco1-discrete-module) が得られます。

<a id="thm-eto4-field-comparison"></a>

<!-- formal-statement-start -->
> **定理（体のエタールコホモロジーとGaloisコホモロジー）**
>
> 体 $k$ と $X=\operatorname{Spec}k$、アーベル群のエタール層 $F$ を取る。分離閉包の幾何点での茎 $M$ は離散連続 $G_k$ 加群となる。茎を取る関手はこれらの圏の完全な同値であり、全次数 $j\geq0$ で自然な同型

$$
H^j_{\mathrm{et}}(X,F)\simeq H^j(G_k,M)
$$

> が成立する。右辺は連続群コホモロジーである。
<!-- formal-statement-end -->

一般の圏同値と固定元による切断の記述は Stacks Project [Lemmas 59.59.1–2](https://stacks.math.columbia.edu/tag/03QQ) を引用します。茎の同値のもとで大域切断は $M^{G_k}$ に対応します。

同値は核・余核と入射性を保つので、$F$ の入射分解は $M$ の入射分解に移り、切断複体と固定元複体が同型になります。固定元関手の右導来関手を連続コチェインで計算できることは同書 §59.58 の定理を用います。

これは長完全列の接続写像とも整合します。実際、短完全列 $0\to A\to B\to C\to0$ から連続コチェインの短完全列が得られます。任意の連続写像 $G_k^n\to C$ はコンパクトな定義域から離散群への写像なので有限個の値しか取りません。それぞれの値に $B$ の逆像を一つ選べば、各開閉な逆像上で一定の連続な持ち上げが得られます。[余鎖複体の長完全列](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-long-exact) の接続写像を使えます。

特に固定元 $c\in C^{G_k}$ の持ち上げ $b\in B$ では、[0次のコチェイン微分](../../GCO/GCO1/index.md#def-gco1-cochains) によって得られる写像

$$
g\longmapsto gb-b
$$

は $A$ に値を持ち、この類が $\delta^0(c)$ です。

このようにして [連続群コホモロジー](../../GCO/GCO1/index.md#def-gco1-cohomology) との一致が得られます。単に有限集合の分類を導来関手に適用したわけではなく、全アーベル群の層と全離散連続加群の同値が必要です。

## 6. 有限体上の0次と1次

$k=\mathbb F_q$ とします。[有限体の Frobenius の軌道](../ETO2/index.md#eto2-frobenius-fixed-points) で見たように、次数 $n$ の拡大の Galois 群は算術 Frobenius $\phi:a\mapsto a^q$ が生成する位数 $n$ の巡回群です。

すべての有限拡大の逆極限を取ると $G_k=\widehat{\mathbb Z}$ となり、$\phi$ の整数冪は稠密です。係数 $M$ が有限なら各元の固定群は開であり、有限個の固定群の共通部分も開です。この共通部分は作用の核なので正規で、作用は有限商を経由します。$T$ は $\phi$ による群自己同型、$T-1$ は恒等写像との差 $m\mapsto Tm-m$ を表します。

<a id="thm-eto4-finite-field-low"></a>

<!-- formal-statement-start -->
> **定理（有限体の有限係数の低次コホモロジー）**
>
> $k=\mathbb F_q$、$F$ を $\operatorname{Spec}k$ 上のアーベル群のエタール層で幾何点の茎 $M$ が有限なものとする。算術 Frobenius の $M$ 上の作用を $T$ とする。このとき

$$
H^0_{\mathrm{et}}(\operatorname{Spec}k,F)\simeq\ker(T-1),
$$

$$
H^1_{\mathrm{et}}(\operatorname{Spec}k,F)\simeq M/(T-1)M.
$$
<!-- formal-statement-end -->

見取り図：連続1次コサイクルは $\phi$ での値一つから復元できます。有限係数なら十分大きい有限商を選ぶことで、どの値も連続コサイクルに延長できます。

<!-- proof-start -->
### 証明

[体のエタールコホモロジーとGaloisコホモロジー](#thm-eto4-field-comparison) と [非斉次連続コチェインと微分](../../GCO/GCO1/index.md#def-gco1-cochains) を使います。0次の微分は $dm(g)=gm-m$。従って0次は固定元で、$\phi$ の冪の稠密性と作用の連続性から $Tm=m$ と同値です。

[連続群コホモロジーの定義](../../GCO/GCO1/index.md#def-gco1-cohomology) により、1次コサイクルとは連続写像 $f:G_k\to M$ で $d^1f=0$ を満たすものです。すなわち

$$
f(gh)=f(g)+gf(h).
$$$f(\phi)=a$ と置くと、帰納的に

$$
f(\phi^r)=a+Ta+\cdots+T^{r-1}a\qquad(r\geq1).
$$

$f(1)=0$ と $f(\phi^{-r})=-T^{-r}f(\phi^r)$ から負の冪も決まります。連続写像は稠密部分での値から一意なので $f\mapsto a$ は単射です。

逆に $a\in M$ を任意に選び、$T$ の位数を $d$、有限群 $M$ の指数（全元を零にする正整数）を $e$ とします。$N=de$ なら $T^N=1$ かつ

$$
\sum_{h=0}^{N-1}T^ha
=e\sum_{h=0}^{d-1}T^ha=0.
$$

従って巡回商 $\mathbb Z/N\mathbb Z$ 上で $r$ の値を $\sum_{h=0}^{r-1}T^ha$（$r=0$ では零）と置いても $r$ を $N$ 増やしたときに変化しません。

和を最初の $r$ 項と次の $s$ 項に分ければ $f(r+s)=f(r)+T^rf(s)$。有限商を経由するので連続です。これで任意の $a$ が実現しました。

最後に0次の境界は $\phi$ で $(T-1)m$ となるので、1次コサイクルを境界で割ると所望の余核となります。
<!-- proof-end -->

例えば $M=\mathbb Z/8\mathbb Z$ に $T=-1$ を作用させると、$T-1=-2$。核は $\{0,4\}$、像は $\{0,2,4,6\}$ です。0次と1次はともに $\mathbb Z/2\mathbb Z$ と同型ですが、前者は部分群、後者は商群です。

定数層 $\underline{\mathbb Z/n\mathbb Z}$ なら $T=1$ なので0次・1次とも $\mathbb Z/n\mathbb Z$ となります。

この結果から固定被覆による計算の限界も分かります。$X=\operatorname{Spec}\mathbb F_q$ の恒等射だけの被覆では、定数層 $M=\mathbb Z/2\mathbb Z$ に対し $\check C^p=M$、$d^0=0$、$d^1=1$ なので $\check H^1=0$。

しかし [有限体の有限係数の低次コホモロジー](#thm-eto4-finite-field-low) では $H^1_{\mathrm{et}}=M$ です。重なり $X$ 自身で高次消滅の仮定が壊れています。

## 7. 演習

### ETO4-A1 大域切断

- Level: A

$X$ を体のスペクトルとする。定数層 $\underline{\mathbb Z/6\mathbb Z}$ の倍写像 $m\mapsto 2m$ の大域切断での核と像を求めよ。

<!-- solution-start -->
**詳細解答**

[エタール定数層](../ETO3/index.md#def-eto3-constant-sheaf) の切断は連結な $X$ では一つのラベルなので $\Gamma(X,\underline{\mathbb Z/6\mathbb Z})=\mathbb Z/6\mathbb Z$。

$2m=0$ は $m=0,3$。$m=0,1,2,3,4,5$ の像は順に $0,2,4,0,2,4$ であり、核は $\{0,3\}$、像は $\{0,2,4\}$ である。
<!-- solution-end -->

### ETO4-A2 代数閉体上の有限係数

- Level: A

$k$ が代数閉体であるとき、$\operatorname{Spec}k$ 上の定数層 $\underline{\mathbb Z/4\mathbb Z}$ の全次数のコホモロジーを求めよ。

<!-- solution-start -->
**詳細解答**

[第2節の定義例](#def-eto4-etale-cohomology) で確認した圏同値により切断関手は完全である。任意の入射分解に切断を施した増大列も完全なので、正次数の微分の核と一つ前の像が一致する。[エタールコホモロジーの定義](#def-eto4-etale-cohomology) より $H^j=0$（$j>0$）。0次は連結な $X$ の大域切断だから $\mathbb Z/4\mathbb Z$。
<!-- solution-end -->

### ETO4-A3 Čech の差

- Level: A

$U_1=U_2=X=\operatorname{Spec}k$ とし、係数を $\mathbb Z/7\mathbb Z$ の定数層とする。次数0の元 $(6,2)$ の微分と、添字 $(2,1,2)$ の二重微分を計算せよ。

<!-- solution-start -->
**詳細解答**

[エタール被覆のČech複体](#def-eto4-cech-complex) はこの場合 $c_j-c_i$ である。従って $dc_{11}=dc_{22}=0$、$dc_{12}=2-6=3$、$dc_{21}=6-2=4$（法7）。$(d^2c)_{212}=dc_{12}-dc_{22}+dc_{21}=3-0+4=0$。
<!-- solution-end -->

### ETO4-A4 有限体と定数層

- Level: A

$\mathbb F_{11}$ 上の定数層 $\underline{\mathbb Z/5\mathbb Z}$ の $H^0,H^1$ を求め、1次コサイクルの一例を与えよ。

<!-- solution-start -->
**詳細解答**

作用は $T=1$ なので [有限体の有限係数の低次コホモロジー](#thm-eto4-finite-field-low) の $T-1$ は零。核は全群、余核も全群で、ともに $\mathbb Z/5\mathbb Z$。

例えば有限商 $\mathbb Z/5\mathbb Z$ への射影 $\phi^r\mapsto r\bmod5$ は連続であり、加法を保つので自明作用の1次コサイクルである。$\phi$ での値は1で、境界は零だから非零類である。
<!-- solution-end -->

### ETO4-A5 比較の仮定

- Level: A

$\mathbb F_q$ 上の恒等射一つの被覆と非零有限定数係数 $M$ について、Čech の1次群とエタールの1次群を比較せよ。

<!-- solution-start -->
**詳細解答**

各重なりは $X$ で、制限は恒等写像。[エタール被覆のČech複体](#def-eto4-cech-complex) から $d^0=1-1=0$、$d^1=1-1+1=1$。よって $\check H^1=\ker1/\operatorname{im}0=0$。

[有限体の有限係数の低次コホモロジー](#thm-eto4-finite-field-low) では $T=1$ から $H^1=M$。[Čechコホモロジーとエタールコホモロジーの比較](#thm-eto4-cech-comparison) の正次数消滅条件は重なり $X$ で成立していない。
<!-- solution-end -->

### ETO4-B1 非自明な作用

- Level: B

$M=\mathbb Z/12\mathbb Z$ に算術 Frobenius が $T=5$ 倍で作用するとする。有限連続作用であることを確認し、$H^0,H^1$ と $\phi$ に値1を与えるコサイクルが経由できる有限商を求めよ。

<!-- solution-start -->
**詳細解答**

$5^2=25\equiv1\bmod12$ なので作用は位数2の巡回商で定まり、連続である。[有限体の有限係数の低次コホモロジー](#thm-eto4-finite-field-low) により $T-1=4$。

$4m=0$ は $m=0,3,6,9$、像は $\{0,4,8\}$。従って核と余核はともに $\mathbb Z/4\mathbb Z$ と同型。

コサイクルを作るには $N=24$ で十分である。実際、二項の和は $1+5=6$、24項の和は $12\cdot6=72=0$。$T^{24}=1$ なので第6節の構成で巡回商上のコサイクルを得る。より小さい $N=4$ でも二組の和 $12=0$ となるので可能である。
<!-- solution-end -->

### ETO4-B2 一つの有限エタール被覆

- Level: B

$X=\operatorname{Spec}\mathbb F_q$、$U=\operatorname{Spec}\mathbb F_{q^2}$、係数 $M=\mathbb Z/2\mathbb Z$ の定数層を取る。Čech の0次・1次を計算せよ。

<!-- solution-start -->
**詳細解答**

二次拡大を $L/k$、その群を $\{1,\sigma\}$ とする。[アフィンファイバー積の構成](../../AG/AG3-05/index.md#thm-ag3-05-affine-product) により $U\times_X U$ の環は $L\otimes_k L$。

$L=k[t]/(P)$ と書けば $L[t]/(P)$ は相異なる二根への評価で $L\times L$ に分解する。三重の重なりではこれを繰り返し $L^4$ を得る。

分離閉包への $k$-埋め込み $x:L\to k^{\mathrm{sep}}$ を一つ固定すると、もう一つの埋め込みは $xg=x\circ g$ と一意に書ける。二重の幾何点を $(x,xg)$、三重を $(x,xg,xgh)$ と表す（$g,h\in\{1,\sigma\}$、積は自己同型の合成）。最初の埋め込み $x$ を変更しても相対的な $g,h$ は変わらないので、これらが上で分解した二成分・四成分のラベルになる。従って次数0は $M$、次数1は二成分の関数 $c(g)$ であり、微分 $d^0$ は零。

三重の重なりで最初、中央、最後を落とすと順に $h,gh,g$ の成分になる。[エタール被覆のČech複体](#def-eto4-cech-complex) から

$$
(dc)(g,h)=c(h)-c(gh)+c(g).
$$

$(g,h)=(1,1)$ では $c(1)=0$ が必要、$(\sigma,\sigma)$ では $2c(\sigma)-c(1)=0$。後者は法2で自動的に満たされ、残り二組も $c(1)=0$ で成立する。

よって $H^0=M$、$\check H^1=M$。1次では有限体の公式と一致するが、全次数の比較定理の仮定はこの被覆でも満たされない（$U$ 上の1次群が非零）。
<!-- solution-end -->

### ETO4-B3 長完全列の障害

- Level: B

$\mathbb F_q$ 上で $\phi$ が $B=(\mathbb Z/2\mathbb Z)^2$ に $T(x,y)=(x+y,y)$ と作用する。$A$ を第1成分、$C$ を第2成分の商として得られる層の短完全列について、$H^0(B)\to H^0(C)$ の像と $\delta^0$ を求めよ。

<!-- solution-start -->
**詳細解答**

$T^2=1$ なので有限連続作用である。包含 $a\mapsto(a,0)$ と射影 $(x,y)\mapsto y$ は作用と可換で、加群の列は短完全。[体のエタールコホモロジーとGaloisコホモロジー](#thm-eto4-field-comparison) の完全な同値で層の短完全列を得る。

$A,C$ の作用は自明。$T-1$ は $(x,y)\mapsto(y,0)$ だから $B$ の固定元は $(x,0)$ で、その射影は零。

$H^0(C)=\mathbb Z/2\mathbb Z$、$H^1(A)=\mathbb Z/2\mathbb Z$ であり、[エタールコホモロジーの長完全列](#thm-eto4-long-exact) の完全性により $\delta^0$ は単射、従って同型である。

具体的に $1\in C$ を $b=(0,1)$ に持ち上げる。[体の上での比較と接続写像](#thm-eto4-field-comparison) により連続コチェインで計算できる。[0次微分](../../GCO/GCO1/index.md#def-gco1-cochains) を $\phi$ で評価すると

$$
(d^0b)(\phi)=Tb-b=(1,0).
$$

これは $A$ の値1に対応し、$A$ の作用は自明なので境界ではない。従って $\delta^0(1)=1$ である。
<!-- solution-end -->

### ETO4-C1 低次完全列をすべて復元する

- Level: C

$A=\mathbb Z/3\mathbb Z$、$B=(\mathbb Z/3\mathbb Z)^2$、$C=\mathbb Z/3\mathbb Z$ とし、$\mathbb F_q$ 上で $T_B(x,y)=(x+y,y)$、$T_A=T_C=1$ とする。包含と射影で短完全列を作る。

1. 有限連続作用と層の短完全性を確認せよ。
2. 0次群、1次群と両次数の包含・射影による写像を求めよ。
3. 接続写像をコチェインで計算し、$H^0(A)$ から $H^1(C)$ までの完全性を確認せよ。

<!-- solution-start -->
**詳細解答**

設問1。帰納的に $T_B^r(x,y)=(x+ry,y)$ なので $T_B^3=1$。有限商 $\mathbb Z/3\mathbb Z$ を経由する作用である。

包含は $(a,0)$ に送り、作用はその点を固定する。射影は $y$ を取り $T_B$ で変わらない。

核は $\{(x,0)\}$、射影は全射だから加群の列は短完全。[体のエタールコホモロジーとGaloisコホモロジー](#thm-eto4-field-comparison) の同値で層の短完全列を得る。

設問2。[有限体の有限係数の低次コホモロジー](#thm-eto4-finite-field-low) を適用する。$A,C$ では両次数とも $\mathbb Z/3\mathbb Z$。

$B$ の $T_B-1$ は $(y,0)$ を返すので、核は第1成分、像も第1成分。従って $H^0(B)$ は $x$ で、$H^1(B)$ は剰余類の $y$ で座標化できる。

0次の包含は恒等写像、射影は零写像。1次の包含は $(a,0)$ の類を取るので零写像、射影は $[(x,y)]\mapsto y$ で恒等写像である。

設問3。$c\in C$ を $(0,c)$ に持ち上げる。[体の上での比較と接続写像](#thm-eto4-field-comparison) と [0次微分](../../GCO/GCO1/index.md#def-gco1-cochains) により、$\phi$ で評価すると

$$
T_B(0,c)-(0,c)=(c,0).
$$

従って接続写像は $c\mapsto c$。全体は $M=\mathbb Z/3\mathbb Z$ として

$$
0\to M\xrightarrow{1}M\xrightarrow{0}M
\xrightarrow{1}M\xrightarrow{0}M\xrightarrow{1}M
$$

となる。恒等写像の像は全群で次の零写像の核と一致し、零写像の像は零で次の恒等写像の核と一致する。最後の1次射影は全射なので、次の接続写像の核も全群でなければならず、[エタールコホモロジーの長完全列](#thm-eto4-long-exact) により次の接続写像は零である。

短完全列を大域切断しただけでは全射が失われるが、1次群を加えるとその障害が正確に記録される。
<!-- solution-end -->

## 8. 次講への接続

大域切断は左完全で、失われた全射性は接続写像に現れます。体の上では Galois 作用から低次群を具体的に計算できます。次講では単元の冪を取る写像の核と局所全射性を調べ、長完全列を使って Kummer 理論へ進みます。

参考文献：Stacks Project, [§59.14 Cohomology](https://stacks.math.columbia.edu/tag/03NT)、[§21.2 Cohomology of sheaves](https://stacks.math.columbia.edu/tag/01FT)、[§21.10 Čech cohomology and cohomology](https://stacks.math.columbia.edu/tag/03AV)、[§59.59 Cohomology of a point](https://stacks.math.columbia.edu/tag/03QQ)。
