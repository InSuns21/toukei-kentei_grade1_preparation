# RHP24 Tate twistとGalois表現の局所大域問題

<!-- definition-example-audit: strict -->

## 1. 合同の背後にあるGalois作用

前講の[固有射影の合同欠陥](../RHP23/index.md#def-rhp23-defect)は、体の上で分離できる固有成分を整数格子で分離する費用を測った。ここからは合同を生む表現の拡大と変形を調べる。局所的に許される拡大が大域的にどれだけ残るかを群で測り、次講の一様評価につなげたい。

数体 $F$ の代数閉包を $\overline F$、絶対Galois群を $G_F=\operatorname{Gal}(\overline F/F)$ とする。有限Galois部分拡大への制限で得られる射有限位相を入れる。

素点 $v$ の上に延長した素点を選び、その安定化群を分解群 $D_v$ とする。有限素点の場合、剰余体への作用の核を惰性群 $I_v$ とする（[分解群と惰性群](../../ANF/ANF13/index.md#def-anf13-inertia)の逆極限）。無限素点では分解群だけを使う。

有限素点では有限Galois拡大での[惰性群と剰余体の作用の完全列](../../ANF/ANF13/index.md#thm-anf13-inertia-exact)を逆極限に取ると、$D_v/I_v$ は剰余体の絶対Galois群であり、算術的Frobenius（剰余体で $x\mapsto x^{q_v}$、$q_v$ は剰余体の位数）が位相的に生成する。

係数素数を $\ell$ とする。[円分指標](../../BSD/BSD8/index.md#def-bsd8-cyclotomic-character) $\chi:G_F\to\mathbb Z_\ell^\times$ は、各 $\ell^n$ 乗単位根 $\zeta$ への作用 $g\zeta=\zeta^{\chi(g)\bmod\ell^n}$ を集めた連続指標である。[円分Galois群の制限列](../../IWA/IWA2/index.md#prop-iwa2-cyclotomic-restriction)の整合性がここで必要となる。

[Tate加群のGalois表現](../../BSD/BSD8/index.md#def-bsd8-galois-representation)と同様に、位相を持つ有限自由 $\mathbb Z_\ell$ 加群 $T$ に対する連続な線形作用をGalois表現という。

階数 $d$ の基底を固定すると、各基底ベクトルの像の係数列を並べた可逆行列 $\rho(g)$ によって作用を表せる。作用の合成則は $\rho(gh)=\rho(g)\rho(h)$ となる。

円分指標の整数冪を掛けても同じ加群を使う。有限自由加群には $\ell$ 進位相、有限係数や $\mathbb Q_\ell/\mathbb Z_\ell$ には離散位相を入れる。後者は $\ell$ 進数体をその整数環で割った加法群である。

<a id="def-rhp24-tate-twist"></a>

<!-- formal-statement-start -->
> **定義（Tate twist）**
>
> $\ell$ を素数、$G_F$ を数体の絶対Galois群、$\chi$ をその $\ell$ 進円分指標とする。連続 $\mathbb Z_\ell$ 線形作用をもつ加群 $T$ と整数 $j$ に対し、同じ加群に次の作用を入れたものを $T(j)$ とする。

$$
g\cdot_j x=\chi(g)^j(g\cdot x).
$$

> 整数 $e$ に対し、自明作用の離散加群 $\mathbb Q_\ell/\mathbb Z_\ell$ の $(-e)$ twist を $M_e$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp24-tate-twist -->
**定義の確認**

$\ell=5$、$T=\mathbb Z/25\mathbb Z$ に自明作用を入れ、$j=-1$ とする。

円分指標が法25で3の元 $g$ は $x\mapsto17x$ と作用する。$3\cdot17=51\equiv1$ だからである。

指標が2の元 $h$ の作用は $x\mapsto13x$。積の作用は $17\cdot13\equiv21$ で、$(3\cdot2)21\equiv1$ と一致する。

逆元を使うので各作用は可逆であり、有限段の円分指標を経由するので連続である。

一般の指数 $j$ についても $\chi(gh)^j=\chi(g)^j\chi(h)^j$ なので二つの作用の合成は積の作用となり、各 $\chi(g)^j$ は単元だから可逆となる。
<!-- definition-example-end -->

twist を続けて行うと指数は加わる。実際 $T(i)(j)$ の作用は $\chi(g)^j\chi(g)^i\rho(g)=\chi(g)^{i+j}\rho(g)$。有限自由階数 $d$ の場合、作用行列の各列が $\chi(g)^j$ 倍されるので、行列式の列ごとの線形性から $\det(\chi(g)^j\rho(g))=\chi(g)^{jd}\det\rho(g)$ となる。

有限素点 $v\nmid\ell$ では円分指標は不分岐、すなわち惰性群上で1となる。実際、$\ell^n$ 乗単位根の剰余体への還元は単射である。還元が1になる根 $u$ について、$u\ne1$ なら

$$
1+u+\cdots+u^{\ell^n-1}=0
$$

となるが、剰余体では左辺が $\ell^n\ne0$ となり矛盾する。二つの根の還元が同じならその比にこの議論を適用する。惰性群は還元を固定するので根自身を固定する。[円分層におけるFrobenius判定](../../IWA/IWA2/index.md#prop-iwa2-frobenius-projection)の根への作用と同じく、算術的Frobeniusは還元を $q_v$ 乗するため、単射性から根自身も $q_v$ 乗する。全ての $n$ で円分指標の値は $q_v\bmod\ell^n$ となり、逆極限では $q_v$ である。幾何的Frobeniusはその逆元なので値は $q_v^{-1}$ である。

## 2. 局所で消えるとは何か

[連続1次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h1)では、連続写像 $c:G\to A$ が

$$
c(gh)=c(g)+g c(h)
$$

を満たすとき余サイクルと呼び、$g\mapsto ga-a$ の形（余境界）で割る。

以下 $A$ は離散Abel群で、$G$ の連続な作用を持つとする。$[c]$ は余サイクル $c$ の余境界を法とした類、$[c]|_H$ は部分群 $H$ への制限の類を表す。閉部分群 $H$ への制限はこの式も余境界も保つので $H^1(G,A)\to H^1(H,A)$ を与える。局所で零とは余境界になることであって、選んだ写像の値がすべて零とは限らない。

まず無限巡回型の群でこの違いを調べる。$\widehat{\mathbb Z}$ は有限巡回群の逆極限、$\phi$ はその位相的生成元（整数冪が稠密になる元）とする。ねじれ加群とは加法群の各元が有限位数を持つ加群をいう。作用差 $(\phi-1)$ は $a\mapsto\phi a-a$ を表す。

<a id="prop-rhp24-procyclic"></a>

<!-- formal-statement-start -->
> **命題（射有限巡回群の第1コホモロジー）**
>
> $G=\widehat{\mathbb Z}$、$\phi$ を位相的生成元とし、$A$ を連続な離散ねじれ $G$ 加群とする。評価 $c\mapsto c(\phi)$ は同型

$$
H^1(G,A)\simeq A/(\phi-1)A
$$

> を誘導する。
<!-- formal-statement-end -->

### 証明の見取り図

余サイクルの値は生成元で決まる。逆に任意の値が有限巡回商で実現できることを、ねじれ性と連続作用から示す。

<!-- proof-start -->
### 証明

$c(\phi)=a$ なら正整数 $m$ について帰納的に

$$
c(\phi^m)=\sum_{i=0}^{m-1}\phi^i a
$$

となる。$c(1)=0$ および $c(\phi^{-1})=-\phi^{-1}a$ から負の冪の値も決まる。冪全体は稠密で、連続写像の値域は離散Hausdorff空間なので評価は余サイクル上単射である。

逆に $a\in A$ を取る。安定化群は開だからある正整数 $d$ で $\phi^d a=a$。有限軌道の元が生成する部分群 $B$ は有限個の有限位数元で生成される可換群なので有限であり、$\phi^d$ は $B$ に自明に作用する。$B$ を消す正整数を $m$ とする。

$$
\sum_{i=0}^{dm-1}\phi^i a=m\sum_{i=0}^{d-1}\phi^i a=0.
$$

したがって法 $dm$ の指数 $r$ に対し $c(\phi^r)=\sum_{i=0}^{r-1}\phi^i a$ と置ける。$r+s$ の和を二分すると余サイクル条件が成り立ち、周期 $dm$ の和は零だから代表の選択に依存しない。有限巡回商から引き戻して連続余サイクルを得る。

余境界 $g\mapsto gb-b$ の評価は $(\phi-1)b$。評価の全単射をこの部分群で割れば主張が従う。
<!-- proof-end -->

係数 $M_e$ は $\ell$ べきねじれの可除群である。可除とは任意の正整数による乗法が全射であることをいう。$\mathbb Q_\ell/\mathbb Z_\ell$ では $y$ の代表 $\widetilde y$ を $\ell^k$ で割れば $\ell^k x=y$ の解が得られる。素数 $\ell$ と互いに素な整数は $\mathbb Z_\ell$ の単元なので、任意の正整数による乗法も全射となる。

<a id="prop-rhp24-unramified-zero"></a>

<!-- formal-statement-start -->
> **命題（非零twistの不分岐局所類の消失）**
>
> $F$ を数体、$v\nmid\ell$ を有限素点、$e\ge1$ とする。$M_e=(\mathbb Q_\ell/\mathbb Z_\ell)(-e)$ に対して

$$
\ker\bigl(H^1(D_v,M_e)\longrightarrow H^1(I_v,M_e)\bigr)=0.
$$
<!-- formal-statement-end -->

### 証明の見取り図

惰性群上で作用が自明だから局所での不分岐条件は余サイクルそのものを零にする。剰余の巡回群の計算では、可除性が決定的になる。

<!-- proof-start -->
### 証明

$I_v$ は $M_e$ に自明に作用するので、$I_v$ 上の余境界は零写像である。制限の類が零なら $c(i)=0$ ($i\in I_v$)。$c(gi)=c(g)+gc(i)=c(g)$ だから $c$ は商 $D_v/I_v$ 上の連続余サイクルを定める（商位相を用いる）。商から引き戻した余境界は元の群の余境界であり、逆も成り立つ。

[射有限巡回群の第1コホモロジー](#prop-rhp24-procyclic)を商に適用する。算術的Frobeniusの作用は $q_v^{-e}$ なので不分岐類は

$$
M_e/(q_v^{-e}-1)M_e
$$

で表される。$q_v>1$、$e\ge1$ より $q_v^{-e}-1\ne0$。しかも $\ell$ 進整数であり、$\ell^k u$ ($k\ge0$, $u\in\mathbb Z_\ell^\times$) と書ける。$u$ の乗法は可逆、$\ell^k$ の乗法は可除性により全射だから分母は $M_e$ 全体となる。
<!-- proof-end -->

有限係数では結論が違う。例えば $\ell=5$、$q_v=11$、$e=1$ とする。$11^{-1}-1=-10/11$ は5進付値1。$A=(\mathbb Z/25\mathbb Z)(-1)$ なら $(11^{-1}-1)A=5A$ であり、不分岐類は $A/5A\simeq\mathbb Z/5\mathbb Z$。

可除係数へ移すとこの類は消える。$e=0$ なら可除係数でも商は $M_0$ となる。有限段の局所核をそのまま無限係数の核と同一視してはいけない。

## 3. Tate twistに対する大域的な局所消失群

[IWA18の局所条件付きSelmer群](../../IWA/IWA18/index.md#def-iwa18-local-selmer)は局所条件を選んで大域の類を絞る。ここでは楕円曲線の点ではなく円分指標で捻った係数を使い、各 $\ell$ 上の素点では完全に消えることを要求する。

<a id="def-rhp24-sha-twist"></a>

<!-- formal-statement-start -->
> **定義（Tate twistの局所消失群）**
>
> 数体 $F$、素数 $\ell$、整数 $e$ に対し、[Tate twist](#def-rhp24-tate-twist)の係数 $M_e$ の大域第1コホモロジーの部分群を

$$
\begin{gathered}
\operatorname{Sha}_\ell(F,e)=\{[c]\in H^1(G_F,M_e):\\
[c]|_{D_v}=0\ (v\mid\ell),\
[c]|_{I_v}=0\ (\text{全有限素点 }v)\}
\end{gathered}
$$

> とする。
<!-- formal-statement-end -->

異なる素点の延長を選んでも条件は変わらない。実際 $s\in G_F$ で共役した部分群について、余サイクル条件を二度使えば

$$
c(shs^{-1})=s c(h)+(1-shs^{-1})c(s)
$$

となる。$c(h)=ha-a$ なら右辺は $(shs^{-1}-1)(sa-c(s))$ である。したがって制限が余境界になる条件は保存される。

<!-- definition-example-start: def-rhp24-sha-twist -->
**定義の確認**

任意の $a\in M_e$ に対する $c(g)=(\chi(g)^{-e}-1)a$ は、$\chi(gh)^{-e}=\chi(g)^{-e}\chi(h)^{-e}$ により余サイクルであり連続である。

各 $D_v$ と $I_v$ で同じ $a$ を使った余境界になるため、すべての条件を満たし零類を与える。さらに $v\nmid\ell$ では $\chi(i)=1$ ($i\in I_v$) なので写像そのものも零となる。非零類を得るには大域では余境界でない写像が必要であり、局所ごとの $a_v$ が存在することと共通の $a$ が存在することは別の問題である。
<!-- definition-example-end -->

有限集合 $S$ は $\ell$ 上の全素点と無限素点を含むとする。[局所条件付きSelmer群](../../IWA/IWA18/index.md#def-iwa18-local-selmer)と同じく、$F_S$ は $S$ の外で不分岐な最大Galois拡大、$G_{F,S}=\operatorname{Gal}(F_S/F)$ である。

第1節の不分岐性から $M_e$ の作用はこの商群を経由する。商群の余サイクルを $G_F$ へ引き戻してから $D_v$ に制限する写像を、以下では局所制限と呼ぶ。

<a id="prop-rhp24-sha-kernel"></a>

<!-- formal-statement-start -->
> **命題（局所消失群の有限集合による表示）**
>
> $\ell$ は奇素数、$F$ は数体、$e\ge1$ とする。有限集合 $S$ が $\ell$ 上の全素点と無限素点を含むとき、商からの引き戻しは同型

$$
\operatorname{Sha}_\ell(F,e)\simeq
\ker\left(H^1(G_{F,S},M_e)
\longrightarrow\prod_{v\in S}H^1(D_v,M_e)\right)
$$

> を与える。
<!-- formal-statement-end -->

### 証明の見取り図

外側の惰性群を殺すと商群を経由する。残った素点でも非零twistの不分岐類は消えるので、集合の選択は結果を変えない。

<!-- proof-start -->
### 証明

$N=\operatorname{Gal}(\overline F/F_S)$ は $S$ の外側の惰性群の閉正規生成群であり、$M_e$ に自明に作用する。$[c]\in\operatorname{Sha}_\ell(F,e)$ とすると、各外側の惰性群では作用が自明なので $c$ 自体が零である。

共役した惰性群でも直前の共役公式において $shs^{-1}$ が自明に作用するため $c(shs^{-1})=0$。積と逆元でも零となり、連続性により閉包で零となる。ゆえに $c$ は $G_{F,S}$ を経由する。引き戻しは余境界も正確に対応させるため単射である。

$\ell$ 上では定義から $D_v$ への制限が零。他の有限素点では[非零twistの不分岐局所類の消失](#prop-rhp24-unramified-zero)から $D_v$ への制限も零である。

実素点の群は位数2で、生成元 $s$ について $c(s)+sc(s)=0$。$a=-c(s)/2$ とすれば $(s-1)a=c(s)$ となる。ここでは2の乗法が $\ell$ べきねじれ群上可逆である。複素素点の群は自明である。

逆に右辺の類を引き戻すと $S$ 内では各分解群、外では商で消える各惰性群への制限が零。したがって定義の全条件が成り立つ。
<!-- proof-end -->

## 4. 双対係数と局所条件の代価

整数 $n\ge1$ に対し有限係数 $A_n=(\mathbb Z/\ell^n\mathbb Z)(-e)$ を取る。$\mu_{\ell^n}$ を $\ell^n$ 乗単位根全体の群とする。

双対係数（Cartier双対）は加法群から乗法群への準同型の群 $A_n^D=\operatorname{Hom}(A_n,\mu_{\ell^n})$ で、$(gf)(a)=g(f(g^{-1}a))$ と作用させる。これは[離散ねじれ群のPontryagin双対](../../IWA/IWA18/index.md#def-iwa18-pontryagin)の入力の逆作用に、値域の円分作用を加えたものである。

原始単位根 $\zeta$ を選べば、任意の準同型は一意な $b\bmod\ell^n$ によって $f_b(a)=\zeta^{ba}$ と書ける。指数はすべて法 $\ell^n$ で計算する。

$$
(gf_b)(a)=g(\zeta^{b\chi(g)^e a})
=\zeta^{\chi(g)^{1+e}ba}.
$$

したがって $gf_b=f_{\chi(g)^{1+e}b}$ となり、

$$
A_n^D\simeq(\mathbb Z/\ell^n\mathbb Z)(1+e).
$$

[IWA18の連続2次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h2)は2変数の余サイクルを余境界で割った群である。連続写像 $Y:G\to A$ に対して2次余境界は $dY(g,h)=gY(h)-Y(gh)+Y(g)$ と書く。

$K_S^i(F,A)$ を $H^i(G_{F,S},A)$ から $S$ の局所群への制限の核とする。

奇素数 $\ell$、有限係数、$S$ が分岐素点・$\ell$ 上の素点・無限素点を含む条件の下で、[Poitou–Tate双対の核の対応](../../IWA/IWA18/index.md#thm-iwa18-poitou-tate)を $A_n$ に適用すると

$$
K_S^1(F,A_n)\simeq K_S^2(F,A_n^D)^\vee
$$

となる。右辺は局所制限の核のPontryagin双対であって $H^2$ 全体ではない。従って両核の位数は等しい。$A_n$ の分岐は $\ell$ 上に限られるため、この適用では $S$ の条件が満たされる。

$A_n$ を $M_e$ の $\ell^n$ で消える部分群と同一視する写像は $a\mapsto a/\ell^n+\mathbb Z_\ell$ である。

従って $A_n\to A_{n+1}$ の包含は剰余類の表示では $a\mapsto\ell a$ であり、この遷移写像で $M_e=\varinjlim_n A_n$ となる。

ただし、有限係数の不分岐類の反例が示す通り、各段の核と最終的な係数の核には注意が要る。有限段の双対から $\ell$ 進係数の $H^2$ 全体の評価に移るには局所項と極限の比較が別途必要である。これを次講以降の評価の入力として区別する。

## 5. 合同を変形として読む

いま残余表現（係数を $\ell$ で割って得られる表現）$\bar\rho:G\to\operatorname{GL}_d(k)$ を固定する。$k=\mathbb F_\ell$、$G$ は射有限群で $\bar\rho$ は連続とする。

係数環 $k[\epsilon]/(\epsilon^2)$ は $\epsilon$ の二乗を零とした環であり、各元は一意に $a+b\epsilon$ と書ける。

法 $\epsilon$ の還元は $a+b\epsilon\mapsto a$ で、行列の場合は各成分に適用する。

$M_d(k)$ は $d$ 行 $d$ 列の行列全体、$\operatorname{GL}_d$ は可逆行列の群を表す。行列の式の $1$ は単位行列を意味する。

変形とは、残余表現に還元される新しい表現のことである。

還元で恒等になる行列は $1+\epsilon B$ と書け、逆は $1-\epsilon B$ だから、この共役は残余表現を変えない。これを厳密同値の判定に使う。

<a id="def-rhp24-first-order"></a>

<!-- formal-statement-start -->
> **定義（一次Galois変形）**
>
> 射有限群 $G$、有限体 $k$ と連続表現 $\bar\rho:G\to\operatorname{GL}_d(k)$ を固定する。
> 係数環を $R=k[\epsilon]/(\epsilon^2)$ とする。連続表現

$$
\rho:G\to\operatorname{GL}_d(R),\qquad
\rho\bmod\epsilon=\bar\rho
$$

> を一次変形とする。
> $1+\epsilon B$ ($B\in M_d(k)$) による共役で移る二つの変形を厳密同値とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp24-first-order -->
**定義の確認**

$G=C_5$、$k=\mathbb F_5$、$d=1$、残余表現は自明とする。生成元 $s$ に $\rho(s)=1+2\epsilon$ を対応させると、$(1+2\epsilon)^r=1+2r\epsilon$ であり5乗は1。

逆元は $1-2\epsilon$。よって群準同型で、有限群ゆえ連続、法 $\epsilon$ で1に還元される。

階数1では共役は作用しないから $1+\epsilon$ を送る変形とは厳密同値でない。
<!-- definition-example-end -->

<a id="thm-rhp24-tangent"></a>

<!-- formal-statement-start -->
> **定理（一次変形と随伴作用の第1コホモロジー）**
>
> [一次Galois変形](#def-rhp24-first-order)の設定で、$M_d(k)$ に随伴作用

$$
g\cdot X=\bar\rho(g)X\bar\rho(g)^{-1}
$$

> を入れた加群を $\operatorname{ad}\bar\rho$ とする。一次変形の厳密同値類は $H^1(G,\operatorname{ad}\bar\rho)$ と全単射で対応する。
<!-- formal-statement-end -->

### 証明の見取り図

群の積を一次まで展開すると余サイクル条件が出る。基底変更の一次項は余境界になる。

<!-- proof-start -->
### 証明

還元条件から $\rho(g)=\bar\rho(g)+\epsilon C(g)$ と一意に書ける。$\bar\rho(g)$ は可逆なので $X(g)=C(g)\bar\rho(g)^{-1}$ と置くと

$$
\rho(g)=(1+\epsilon X(g))\bar\rho(g)
$$

となり、$X(g)$ も一意である。$(1+\epsilon X)^{-1}=1-\epsilon X$ なので行列は可逆である。積を展開すると

$$
\rho(g)\rho(h)
=(1+\epsilon X(g))(1+\epsilon g\cdot X(h))\bar\rho(gh)
$$

$$
=(1+\epsilon(X(g)+g\cdot X(h)))\bar\rho(gh).
$$

従って準同型条件は $X(gh)=X(g)+g\cdot X(h)$ と同値。連続性も有限係数での積・射影により両方向で保たれる。任意の連続余サイクルから逆に変形を作れる。

共役を $(1+\epsilon B)\rho(g)(1-\epsilon B)$ とすると

$$
(1+\epsilon(B+X(g)-g\cdot B))\bar\rho(g)
$$

を得る。従って $X$ は余境界 $g\cdot(-B)-(-B)$ を加えたものに移る。逆に任意の余境界はこの共役で実現される。第1コホモロジーの商が厳密同値類そのものである。
<!-- proof-end -->

例えば $\bar\rho(g)=\operatorname{diag}(\alpha(g),\beta(g))$ が二つの指標からなるとする。$E_{ij}$ は第 $i$ 行第 $j$ 列だけが1で他が0の行列単位である。

左から対角行列を掛けると第1行が $\alpha(g)$ 倍、右から逆行列を掛けると第2列が $\beta(g)^{-1}$ 倍になる。よって $E_{12}$ への随伴作用は

$$
\bar\rho(g)E_{12}\bar\rho(g)^{-1}
=\alpha(g)\beta(g)^{-1}E_{12}.
$$

上三角の一次拡大は係数指標 $\alpha\beta^{-1}$ の余サイクルを与える。$\alpha=\chi^{-e}\bmod\ell$、$\beta=1$ のとき、この成分は $A_1$ になる。合同を検出する行列からTate twistのコホモロジーが現れる最小模型である。

ここで $G=G_{F,S}$ とし、$S$ は $\ell$ 上の素点・無限素点・残余表現の分岐素点を含むとする。

局所変形の許容条件が一次では部分空間 $L_v\subset H^1(D_v,\operatorname{ad}\bar\rho)$ によって指定される場合、大域一次変形の許容類は $v\in S$ にわたる制限の逆像の共通部分、すなわち[局所条件付きSelmer群](../../IWA/IWA18/index.md#def-iwa18-local-selmer)になる。これは一次の分類である。

高次変形を表現する完備局所環を普遍変形環と呼ぶのは、その環から係数環への局所準同型と変形の同値類が自然に対応する場合である。普遍環の存在には表現可能性の条件が必要であり、一次の全単射は環の存在や保型性を証明しない。

一次変形をさらに持ち上げるには、二次の積から生じる障害を調べる。ここでは係数環を $k[\epsilon]/(\epsilon^3)$ に変えるという一つの問題に限る。この環の元は一意に $a+b\epsilon+c\epsilon^2$ と書け、法 $\epsilon^2$ の還元は最後の項を落とす写像である。

<a id="def-rhp24-deformation-lift"></a>

<!-- formal-statement-start -->
> **定義（変形の持上げ）**
>
> 射有限群 $G$ と有限体 $k$ 上の一次変形 $\rho$ を固定する。連続な群準同型

$$
\rho_2:G\to\operatorname{GL}_d(k[\epsilon]/(\epsilon^3)),
\qquad \rho_2\bmod\epsilon^2=\rho
$$

> を変形の持上げという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp24-deformation-lift -->
**定義の確認**

$G=C_2$、$k=\mathbb F_3$ とし、生成元を $s$ とする。一次変形 $\rho(s)=-1$ に対して $\rho_2(s)=-1$ とおけば二次の環でも $(-1)^2=1$ なので群準同型となる。有限群からの写像なので連続であり、法 $\epsilon^2$ で元の値 $-1$ に戻る。

従ってこれは変形の持上げである。
<!-- definition-example-end -->

<a id="prop-rhp24-second-order-obstruction"></a>

<!-- formal-statement-start -->
> **命題（二次変形の持上げ障害）**
>
> [一次Galois変形](#def-rhp24-first-order)の設定で、その余サイクルを $X$ とする。随伴作用を持つ行列加群 $\operatorname{ad}\bar\rho$ に値を取る連続写像

$$
z(g,h)=X(g)(g\cdot X(h))
$$

> は2次余サイクルである。一次変形が $k[\epsilon]/(\epsilon^3)$ 上の表現へ持ち上がる必要十分条件は $H^2(G,\operatorname{ad}\bar\rho)$ において $[z]=0$ となることである。
<!-- formal-statement-end -->

### 証明の見取り図

一次項同士の積が二次項に残る。その積を余境界で打ち消せるかを判定する。

<!-- proof-start -->
### 証明

随伴作用は行列の積を保つ。実際、逆行列と行列の積が1になるので $(g\cdot U)(g\cdot V)=g\cdot(UV)$ である。

[一次変形と随伴作用の第1コホモロジー](#thm-rhp24-tangent)の余サイクル式を用いる。

以下の $r$ は群 $G$ の第3の元（係数体 $k$ とは別）とする。2次余サイクル条件の各項は

$$
g z(h,r)= (g\cdot X(h))(gh\cdot X(r)),
$$

$$
z(gh,r)=(X(g)+g\cdot X(h))(gh\cdot X(r)),
$$

$$
z(g,hr)=X(g)(g\cdot X(h)+gh\cdot X(r)).
$$

これらを [連続2次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h2) の式に順に代入する。$P=X(g)$、$Q=g\cdot X(h)$、$U=gh\cdot X(r)$ と置けば

$$
(dz)(g,h,r)=QU-(P+Q)U+P(Q+U)-PQ=0.
$$

従って $z$ は2次余サイクルである。

[変形の持上げ](#def-rhp24-deformation-lift)の候補を $(1+\epsilon X(g)+\epsilon^2Y(g))\bar\rho(g)$ と書く。括弧内は還元が1であり、逆は $1-\epsilon X+\epsilon^2(X^2-Y)$。$\bar\rho(g)$ を右側へ移してから積を展開する。$g$ での一次・二次係数を $X(g),Y(g)$ とし、$h$ での係数には随伴作用を掛けると、法 $\epsilon^3$ で

$$
\begin{gathered}
\rho_2(g)\rho_2(h)\bar\rho(gh)^{-1}\\
=(1+\epsilon X(g)+\epsilon^2 Y(g))
(1+\epsilon g\cdot X(h)+\epsilon^2 g\cdot Y(h)).
\end{gathered}
$$

積の二次係数を比較すると

$$
Y(gh)=Y(g)+g\cdot Y(h)+X(g)(g\cdot X(h)).
$$

すなわち $dY=-z$ である。連続な $Y$ が存在することは $z$ が2次余境界であることと同値である。一次の条件は既に成立しており、これ以外に法 $\epsilon^3$ の積で比較する係数はない。
<!-- proof-end -->

これは特定の係数環に関する二次変形の持上げ障害である。各素点で変形の持上げを指定するときには $Y$ の制限も条件となるので、大域の $H^2$ が零というだけで任意の指定局所条件を満たせるとはいえない。

## 6. 形式証明の条件へ戻る

有限係数の余サイクルを評価する際には、余境界を一意に除けることが重要になる。元 $\gamma\in G$ に対する作用差 $\gamma-1$ は $a\mapsto\gamma a-a$ という加法群の自己準同型である。

<a id="prop-rhp24-normalization"></a>

<!-- formal-statement-start -->
> **命題（単位差による余サイクルの正規化）**
>
> $G$ を射有限群、$A$ を連続な離散 $G$ 加群とし、$\gamma\in G$ に対して $\gamma-1:A\to A$ が可逆とする。$H^1(G,A)$ の各類には $c(\gamma)=0$ を満たす余サイクルがただ一つある。
<!-- formal-statement-end -->

### 証明の見取り図

一点の値を消す余境界の係数は可逆な作用差から一意に決まる。

<!-- proof-start -->
### 証明

任意の代表 $c$ について $a=(\gamma-1)^{-1}c(\gamma)$ とおく。$c'(g)=c(g)-(ga-a)$ は同じ類の連続余サイクルであり、$c'(\gamma)=c(\gamma)-(\gamma-1)a=0$。別の正規化代表との差が $gb-b$ なら $(\gamma-1)b=0$ なので $b=0$。従って代表は一致する。
<!-- proof-end -->

$\ell=5$、$A=\mathbb Z/25\mathbb Z$ で $\gamma$ が3倍として作用するなら、$\gamma-1$ は2倍で逆は13倍。$c(\gamma)=7$ に対して $a=13\cdot7\equiv16$、$7-2\cdot16=-25\equiv0$。$\gamma-1$ が5倍なら値1を消すことはできず、可逆性の仮定が効く。

CM体 $E$（全実体の全虚二次拡大）を複素数体へ埋め込み、その代数閉包上の複素共役 $s$ を取る。$s$ は $E$ を保つので $G_E$ を共役で自身へ移す。$\chi(sgs^{-1})=\chi(g)$ なので、係数 $A_n$ の余サイクル $c$ を $c^s(g)=c(sgs^{-1})$ に移しても余サイクル条件が成り立つ。実際

$$
c^s(gh)=c^s(g)+\chi(g)^{-e}c^s(h).
$$

$s^2=1$ から $(c^s)^s=c$。$\ell$ が奇数なら $c=(c+c^s)/2+(c-c^s)/2$ と分けられる。惰性群や局所条件の集合が共役で安定なら、両成分ともその条件を保つ。自然なコホモロジー上の複素共役作用は値域への作用も含む。複素共役は単位根を逆元に移すので $\chi(s)=-1$、係数への作用は $(-1)^{-e}=(-1)^e$。従ってこの作用は $(-1)^e c^s$ である。偶・奇という呼び名だけで符号を決めず、どちらの作用を使うか確認する。

固定版の形式証明では次のように局所条件が使われる。ここで保型性とはGalois表現が指定された種類の保型表現に対応する性質、局所大域対応とはその対応が素点ごとの局所データと両立する性質である。ここで参照する Lean の結晶的余サイクルは、整数格子 $L$ の作用を周期環 $B_{\max}$ に係数拡大し、$B_{\max}\otimes L$ 上の余境界になる余サイクルを指す。すなわち拡大先である元 $b$ を選べて $c(g)=gb-b$ が成り立つという局所的な制約である。周期環の構成やこの制約の性質はここでは外部入力とし、惰性群への制限が零であることとは区別する。

| 固定版の実際の宣言 | この講義で再現した機構 | 追加で必要な入力 |
|---|---|---|
| [IsConjSelfDual](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean) | 双対とtwistの指数、共役による作用の比較 | 連続性、像の張る空間の跡形式の非退化性、全元での跡の共役自己双対条件 |
| 同ファイルの IsTwistedLattice, selmerCocycles | 一点での正規化、惰性群における作用条件 | 指定表現の整数模型、$\gamma$ の作用がスカラー $\zeta$ かつ $\zeta-1$ が単元、$\gamma$ は $\ell$ 上でない惰性群の元。さらに結晶的余サイクルの線形関係 |
| [add_conjGal_mem_evenClasses](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/TateTwistCocycles.lean) | $c+c^s$ が共役不変になる計算 | $e\ne0$、指定集合外で不分岐、shaLocalSet 上で写像が零。これは全分解群で類が零という定義と自動的には一致しない |
| [relLength_le_of_comesFromClass](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/LocalLoss/TateDualBound.lean) | 局所条件の損失を双対側の長さで測る考え方 | 局所絶対Galois群への開埋め込み、指定の潜在的結晶的格子のクラス、周期・Hodge–Tate跳躍・惰性作用の条件、同変写像と結晶的余サイクルからの実現 |

最初の宣言の跡条件では、自然数 $t$ に対して $\operatorname{tr}R(sgs^{-1})=\chi(g)^{-(t-1)}\operatorname{tr}R(g^{-1})$ と書かれる。Leanの自然数差は $t=0$ でも $t-1=0$ となるため、通常の整数指数 $1-t$ を無条件に使わない。

幾何的Frobeniusで逆円分指標が $q_v$ になることも第1節と整合する。

Adriazolaの固定稿 §17.2 の局所消失群と本講第3節は同じ定義と消失機構を持つ。§17.4 の変形と保型性の議論では、一次変形の分類に加えて、局所大域対応、指定の局所型を満たす整数表現の存在、保型点の供給が必要になる。本講の定理はそのうち線形化と不分岐局所消失を証明する。一般の結晶的拡大・保型性定理・円分塔の一様Selmer評価はそれぞれ別の数学的入力である。

固定稿 §17.4 の (OneChar) では、$\Psi=\chi^e\psi$（$\psi$ は指定された有限位数指標）とし、残余の三成分を $\Psi,1,\Psi^{-1}$ の還元で記述する。一次の上三角成分で行った比の計算から、例えば第2行第1列に対する作用は $\Psi^{-1}$ の還元である。対角行列の各成分に掛かる係数が、なぜSelmer群の指標成分を指定するかが分かる。

同稿の (G1) はこの機構を指定の通常変形問題（$\ell$ 上の素点で指定の旗とその指標条件を課す問題）の接空間（一次変形の空間）への単射にする主張である。(G2) は[次数付き代数](../../../基礎論系/CATB/CATB8-02/index.md#def-catb8-02-graded-algebra)の接余加群の長さ評価、(G3) は変形環の有限性と指定された点の保型性、(G4) は点での接空間の次元を制限する剛性条件である。四条件はいずれも同稿では未立証とされる。本講の一次計算は (G1) の背景であり、局所の旗の保存や単射を証明したことにはならない。

(G3) で同稿が比較する Allen–Newton–Thorne の定理には各残余成分の共役自己双対性や指定のSteinberg型（局所表現の特定の分岐型）の素点などの追加条件があると指摘される。この比較は同稿の記述によるもので、原典との全仮定照合はまだ別の仕事である。三成分が互いに双対を交換することだけから個別の自己双対性を結論しない。

## 7. 演習と詳細解答

<a id="ex-rhp24-a1"></a>
### A1. twistの符号
- Level: A

$\ell=7$、自明作用の係数を $\mathbb Z/49\mathbb Z$ とする。円分指標が法49で3である元の $(-2)$ twist の作用とその逆を求めよ。

<!-- solution-start -->
[Tate twist](#def-rhp24-tate-twist)の作用では、捻る前の自明作用に円分指標の $(-2)$ 乗を掛ける。3の二乗は9。$9\cdot11=99\equiv1\pmod{49}$ より作用は11倍。逆は9倍である。算術的Frobeniusを逆に取った場合にはこの逆の作用になる。
<!-- solution-end -->

<a id="ex-rhp24-a2"></a>
### A2. 巡回商の有限係数
- Level: A

$\widehat{\mathbb Z}$ の生成元が $A=\mathbb Z/27\mathbb Z$ 上で4倍として作用する。第1コホモロジーの位数を求めよ。

<!-- solution-start -->
[射有限巡回群の第1コホモロジー](#prop-rhp24-procyclic)の仮定は、有限ねじれ係数と連続作用で満たされる。作用差は $4-1=3$、その像は $3A$ で位数9。従って $A/3A$ の位数は $27/9=3$。
<!-- solution-end -->

<a id="ex-rhp24-a3"></a>
### A3. 双対twist
- Level: A

$A=(\mathbb Z/25\mathbb Z)(-3)$ の双対係数に円分指標2の元がどう作用するか。

<!-- solution-start -->
入力の逆作用は $2^3=8$ 倍、値域の単位根への作用は2倍。$g f(a)=g(f(g^{-1}a))$ に代入すると $2\cdot8=16$ 倍である。指数 $1+3=4$ と一致する。
<!-- solution-end -->

<a id="ex-rhp24-a4"></a>
### A4. 正規化の計算
- Level: A

$A=\mathbb Z/49\mathbb Z$、$\gamma$ が4倍として作用し $c(\gamma)=10$ とする。正規化に使う $a$ を求めよ。

<!-- solution-start -->
[単位差による余サイクルの正規化](#prop-rhp24-normalization)では $(4-1)a=10$ を解く。$3^{-1}\equiv33$ だから $a=330\equiv36$。$10-3\cdot36=-98$ は49の倍数。$a$ は一意である。
<!-- solution-end -->

<a id="ex-rhp24-b1"></a>
### B1. 係数の可除性の効果
- Level: B

$\ell=3$、$q_v=19$、$e=1$ とする。不分岐局所類を係数 $(\mathbb Z/3^n\mathbb Z)(-1)$ と $M_1$ の場合でそれぞれ求めよ ($n\ge1$)。

<!-- solution-start -->
惰性群の作用は自明なので不分岐類は巡回商の第1コホモロジーになる。[射有限巡回群の第1コホモロジー](#prop-rhp24-procyclic)で作用差を計算すると $19^{-1}-1=-18/19=3^2(-2/19)$。括弧内は3進単元である。有限係数の作用差の像は $9A$。従って商は $\mathbb Z/3^{\min(n,2)}\mathbb Z$ となる。可除係数では9倍が全射であり、商は零になる。この差が有限段の局所条件を移す際の注意点である。
<!-- solution-end -->

<a id="ex-rhp24-b2"></a>
### B2. 共役と局所制限
- Level: B

射有限群 $G$、連続な離散 $G$ 加群 $A$、閉部分群 $H$ と連続余サイクル $c:G\to A$ を取る。任意の元 $s,h\in G$ について $c(shs^{-1})$ の式を導き、$H$ への制限が余境界なら $sHs^{-1}$ への制限も余境界であることを示せ。

<!-- solution-start -->
$c(1)=0$ と $c(ss^{-1})=c(s)+s c(s^{-1})$ から $c(s^{-1})=-s^{-1}c(s)$。積を二度分けて

$$
c(shs^{-1})=c(s)+s c(h)+sh c(s^{-1})
$$

$$
=s c(h)+(1-shs^{-1})c(s).
$$

$h\in H$ について $c(h)=ha-a$ なら $s c(h)=(shs^{-1}-1)sa$。従って $c(shs^{-1})=(shs^{-1}-1)(sa-c(s))$。固定した $sa-c(s)$ がすべての $h$ に使えるので余境界である。
<!-- solution-end -->

<a id="ex-rhp24-b3"></a>
### B3. 二つの局所条件
- Level: B

$\ell$ が奇素数で $K_S^2(F,A_n^D)$ が位数 $\ell^4$、$H^2(G_{F,S},A_n^D)$ が位数 $\ell^7$ とする。$K_S^1(F,A_n)$ の位数と第2制限写像の像の位数を求めよ。$S$ は第4節の条件を満たす。

<!-- solution-start -->
[双対の核の対応](../../IWA/IWA18/index.md#thm-iwa18-poitou-tate)より $K_S^1(F,A_n)$ は $K_S^2(F,A_n^D)$ の有限Pontryagin双対である。

[Pontryagin双対](../../IWA/IWA18/index.md#def-iwa18-pontryagin)では、位数 $\ell^r$ の巡回因子の準同型は生成元の像を $\ell^{-r}\mathbb Z_\ell/\mathbb Z_\ell$ の $\ell^r$ 個の元から選ぶ。

有限可換 $\ell$ 群を巡回因子に分けて積を取れば、双対は元の群と同じ位数なので $\ell^4$。

第2制限写像は核が位数 $\ell^4$、始域が位数 $\ell^7$ の準同型だから像の位数は $\ell^7/\ell^4=\ell^3$。

$H^2$ 全体を双対に取れば $\ell^7$ と誤る。
<!-- solution-end -->

<a id="ex-rhp24-b4"></a>
### B4. 一次変形の非可換計算
- Level: B

$\bar\rho(g)=\operatorname{diag}(2,3)$、$k=\mathbb F_5$、$B=E_{12}$ とする。$g$ における一次項 $X(g)=E_{12}$ が $1+\epsilon B$ による共役でどう変わるか。

<!-- solution-start -->
$\bar\rho(g)^{-1}=\operatorname{diag}(3,2)$（法5で $2\cdot3=1$）。第1行が2倍、第2列が2倍になるため、随伴作用は $g\cdot E_{12}=4E_{12}$。 [一次変形と随伴作用の第1コホモロジー](#thm-rhp24-tangent)の共役計算に代入すると

$$
X'(g)=B+X(g)-g\cdot B=(1+1-4)E_{12}=3E_{12}.
$$

この変化は $g\cdot(-B)-(-B)=-4E_{12}+E_{12}=2E_{12}$ を加えたもので、元の類と同じである。
<!-- solution-end -->

<a id="ex-rhp24-b5"></a>
### B5. 二次の障害が実際に残る例
- Level: B

$G=C_2$、$k=\mathbb F_2$、階数1の自明残余表現とし、生成元 $s$ の一次変形を $1+\epsilon$ とする。法 $\epsilon^3$ へ持ち上がるか。二次の障害も計算せよ。

<!-- solution-start -->
一次では $(1+\epsilon)^2=1$ が $k[\epsilon]/(\epsilon^2)$ で成り立つので準同型である。二次の候補は $1+\epsilon+b\epsilon^2$ ($b\in k$)。二乗すると標数2のため交差項は零で、法 $\epsilon^3$ では $1+\epsilon^2\ne1$。よって変形の持上げはない。

[二次変形の持上げ障害](#prop-rhp24-second-order-obstruction)の $X(1)=0,X(s)=1$ から $z(s,s)=1$、他の組では零。

もし $z=dY$ なら $(1,1)$ で $Y(1)=0$、$(s,s)$ で $dY(s,s)=2Y(s)-Y(1)=0$ となり矛盾する。従って第2コホモロジーの非零類である。
<!-- solution-end -->

<a id="ex-rhp24-c1"></a>
### C1. 巡回群の上三角変形と局所条件
- Level: C

$G=C_6=\langle s\rangle$、$k=\mathbb F_7$、$\bar\rho(s)=\operatorname{diag}(3,1)$ とする。上三角の一次項 $X(s)=a E_{12}$ ($a\in k$) を考える。
1. 任意の $a$ が一次変形を定めることを確かめよ。
2. 厳密同値類を求めよ。
3. $H=\langle s^2\rangle$ に制限したときの余サイクルの値を求め、局所での零類と写像の零を比較せよ。

<!-- solution-start -->
1. 随伴作用は $E_{12}$ 上で3倍。$3^2=2,\ 3^3=6,\ 3^4=4,\ 3^5=5,\ 3^6=1$（すべて法7）。従って $\bar\rho(s)^6=1$ で、余サイクル条件による $s^6$ の値は

$$
(1+3+2+6+4+5)aE_{12}=21aE_{12}=0.
$$

よって有限巡回群の関係式を満たし、[一次変形と随伴作用の第1コホモロジー](#thm-rhp24-tangent)で示した積の計算を適用すると準同型となる。有限群なので連続である。

2. $B=bE_{12}$ から来る余境界の $s$ での値は $(3-1)bE_{12}=2bE_{12}$。2は法7で可逆なので $b=4a$ と取ればこの値は $aE_{12}$ になり、全余サイクルが余境界である。 [一次変形と随伴作用の第1コホモロジー](#thm-rhp24-tangent)から厳密同値類は自明な一つだけ。

3. $X(s^2)=X(s)+s\cdot X(s)=(1+3)aE_{12}=4aE_{12}$。$s^2$ の作用は2倍なので $H$ への余境界の評価は $(2-1)bE_{12}=bE_{12}$。$b=4a$ で一致するため制限した類は常に零。

一方 $a\ne0$ なら値 $4aE_{12}$ 自体は非零である。

[Tate twistの局所消失群](#def-rhp24-sha-twist)の定義で使うのは類の消失であり、代表の値を零にするには[単位差による余サイクルの正規化](#prop-rhp24-normalization)などの条件が必要になる。
<!-- solution-end -->

## 8. 次講へ

第1コホモロジーは一次変形を分類し、局所制限によって許される類を選べる。Tate twistの非零指数と可除性が不分岐局所類を消し、有限係数では双対の第2局所核から位数を読める。次講では円分塔の指標成分とSelmer窓に移り、これらの長さが指数・素数・係数段に関してどこまで一様に評価できるかを調べる。

### 参考文献

- [J. Adriazola, The Alpöge Proof of the Riemann Hypothesis, §17.2, §17.4（固定版TeX）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex)
- [Romyar Sharifi, Duality in Galois cohomology, Theorem A.0.6](https://math.ucla.edu/~sharifi/notes/iwasawa-app-a.html)
- 上記の固定版Lean三ファイル。
