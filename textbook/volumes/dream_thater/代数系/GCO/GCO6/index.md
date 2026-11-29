# GCO6 大域Poitou–Tate完全列・局所条件・直交補空間

前講では、一つの局所体の二つの一次類から有理数の整数剰余類を作った。今度は数体の複数の完備化で同時に条件を指定したい。各局所条件を満たす元を自由に選べても、その組が一つの大域類から来るとは限らない。局所値の総和を用いて、この障害を検出しよう。

直接前提：[GCO2](../GCO2/index.md)、[GCO5](../GCO5/index.md)、[IWA18](../../IWA/IWA18/index.md)、[ANF20](../../ANF/ANF20/index.md)。以下では有限係数・数体の場合を扱う。

## 1. 有限個の素点を残す

数体 $F$ の代数閉包を $\overline F$、絶対 Galois 群を $G_F=\operatorname{Gal}(\overline F/F)$ とする。素点 $v$ における完備化を $F_v$ と書く。

$H^i(G,M)$ は [連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) であり、$H^i(F_v,M)$ は $H^i(G_{F_v},M)$ の略記である。

有限素点では、局所絶対 Galois 群 $G_v=G_{F_v}$ から剰余体の絶対 Galois 群への写像の核 $I_v$ が惰性群である。惰性群が自明に作用する係数を非分岐係数という。

有限の[離散連続Galois加群](../GCO1/index.md#def-gco1-discrete-module) $M$ を取り、$n=|M|$ とする。[有限作用の有限商への因子化](../GCO1/index.md#thm-gco1-finite-factor) により、$M$ の作用はある有限 Galois 拡大の Galois 群を経由する。その拡大の分岐素点は有限個である。

惰性群が $M$ に非自明に作用する有限素点を $M$ の分岐素点と呼び、これらと位数に関係する素点をまとめて次の有限集合を選ぶ。

<a id="def-gco6-s"></a>

<!-- formal-statement-start -->
> **定義（S外非分岐Galois群）**
>
> 数体 $F$ と有限の連続 $G_F$ 加群 $M$ に対して、有限素点を少なくとも一つ含み、全無限素点・$|M|$ を割る素数の上の素点・$M$ の分岐素点をすべて含む有限集合 $S$ を取る。
>
> $F_S$ は $S$ 外で非分岐な有限Galois拡大の合成体とし、
$$
G_{F,S}=\operatorname{Gal}(F_S/F)
$$
> とする。大域群を $H_S^i(M)=H^i(G_{F,S},M)$ と書く。
<!-- formal-statement-end -->

係数の作用を定める有限Galois拡大は $F_S$ に含まれるので、$M$ はこの商群の加群になる。[有限Galois加群のCartier双対](../GCO5/index.md#def-gco5-cartier-dual) $M^D$ もそうである。

実際、$v\notin S$ では剰余標数が $n$ を割らず、$n$ 乗単位根は非分岐拡大に入る。ここで $\mu_n$ は [1の $n$ 乗根](../GCO4/index.md#def-gco4-roots) の群である。

剰余体の有限拡大で $X^n-1$ を分解させると、各根 $\bar r$ は非零である。変数 $X$ に関する導関数も各根で

$$
n\bar r^{n-1}\ne 0
$$

を満たす。対応する非分岐局所拡大で [単純根のHenselの補題](../../ANF/ANF10/index.md#thm-anf10-hensel-simple) を適用すれば全根が持ち上がる。

従って惰性群は $M$ と $\mu_n$ の双方に自明に作用し、双対への作用は

$$
(g\phi)(m)=g(\phi(g^{-1}m))=\phi(m)
$$

となる。ここで $g\in I_v$ である。

<!-- definition-example-start: def-gco6-s -->
**定義の確認**： $F=\mathbb Q$、自明作用の $M=\mathbb Z/3\mathbb Z$、$S=\{3,\infty\}$ とする。位数を割る素数は3のみ、分岐する係数素点はなく、無限素点も含む。$M$ の作用は自明だから $G_{\mathbb Q,S}$ を経由する。

双対は $\phi\mapsto\phi(1)$ により $\mu_3$ と同一視できる。逆に $\zeta\in\mu_3$ から $\phi(k)=\zeta^k$ が定まり、自明作用の係数ではこの対応は Galois 作用とも両立する。

原始3乗根の最小多項式 $X^2+X+1$ の判別式は $1-4=-3$ で、上の単純根の議論により3以外の有限素点で非分岐である。

3では $\mathbb Q_3(\sqrt{-3})$ は分岐する。実際、正規化した3進付値を延長すると $\sqrt{-3}$ の付値は $1/2$ となり、非分岐拡大の整数値群には入らない。

$S=\{\infty\}$ では位数を割る素点3が欠け、双対の作用をこの商で扱えない。
<!-- definition-example-end -->

各 $v$ について $\overline F$ の素点の延長を選ぶと、局所群から大域群への準同型 $G_v\to G_{F,S}$ が得られる。これは局所群から分解群への写像と大域商への射影の合成である。[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の余鎖をこの写像で引き戻す。群準同型性と係数作用の両立により各微分項が一致するため、コホモロジー上の局所化が定まる。以後は素点の延長を固定して局所化を扱う。延長の選択を変えると局所群の写像は共役で移る。一次類での係数作用を伴う共役の式は [核の1次コホモロジーへの商作用](../GCO2/index.md#def-gco2-conjugation) と同じ形である。

## 2. S外の条件と制限付き直積

S外の素点では、局所化された大域類は惰性群を殺す商を経由する。任意の局所類がこの性質を持つわけではない。有限素点 $v$ で一次類を調べるとき、この差を部分群として表す。

<a id="def-gco6-unramified"></a>

<!-- formal-statement-start -->
> **定義（非分岐一次コホモロジー）**
>
> 非Archimedes局所体 $F_v$ の有限連続 $G_v$ 加群 $M$ と惰性群 $I_v$ に対して
$$
H^1_{\mathrm{ur}}(F_v,M)
=\operatorname{im}\bigl(H^1(G_v/I_v,M^{I_v})
 \xrightarrow{\mathrm{inf}}H^1(G_v,M)\bigr)
$$
> とする。ここで $M^{I_v}$ は惰性群の固定元全体、$\mathrm{inf}$ は商群からの引き戻しである。
<!-- formal-statement-end -->

[第一次のinflation–restriction完全列](../GCO2/index.md#thm-gco2-inflation-restriction) で閉正規部分群を $I_v$ に取れば、この像は $H^1(G_v,M)\to H^1(I_v,M)$ の核に等しく、最初の写像は単射である。

<!-- definition-example-start: def-gco6-unramified -->
**定義の確認**： $M=\mathbb Z/3\mathbb Z$ が自明作用、$F_v=\mathbb Q_7$ とする。一次余サイクルは連続準同型で余境界は零である。

$G_v/I_v$ は剰余体の絶対Galois群である。[非分岐局所拡大のFrobenius](../../ANF/ANF15/index.md#prop-anf15-frobenius-lift) により各次数 $d$ の有限非分岐拡大の群は $\mathbb Z/d\mathbb Z$ で、算術的 Frobenius が生成元になる。

これらを逆極限で合わせた群が $\widehat{\mathbb Z}$ であり、Frobenius が位相的生成元（その整数冪が稠密）となる。

生成元を1へ送る準同型は法3の有限商を経由して連続で、惰性群上では零。生成元の値は0,1,2の三通りで、それぞれ異なるため $H^1_{\mathrm{ur}}$ は位数3である。
<!-- definition-example-end -->

$v\notin S$ なら $G_v\to G_{F,S}$ は $I_v$ を殺す。従って大域一次類の局所化は上の非分岐部分群に入る。

全素点にわたる局所一次群を扱うには、ANF19で学んだ[制限付き直積](../../ANF/ANF19/index.md#def-anf19-restricted-product) を用いる。無限素点の一次群は通常の群コホモロジーでよい（次節で修正との一致を確認する）。局所群を $A_v=H^1(F_v,M)$ とすると、
$$
\prod_v' A_v=
\{(a_v)_v\in\prod_v A_v:
 a_v\in H^1_{\mathrm{ur}}(F_v,M)
 \text{ for almost all finite }v\}
$$
である。「ほとんどすべて」とは有限個を除くすべての意味である。位相は有限集合 $T\supseteq S$ ごとの開部分群
$$
\prod_{v\in T}A_v\times
\prod_{v\notin T}H^1_{\mathrm{ur}}(F_v,M)
$$
に積位相を入れて定める。すべての局所類が零であることは要求しない。例えば自明作用の $\mathbb Z/3\mathbb Z$ に対し、各有限素点で Frobenius の値が1の非分岐指標を選ぶ組は制限付き直積に入るが、無限個の成分が非零なので直和には入らない。

$S$ を固定した本講の完全列の局所項は $S$ 上の有限直積である。全素点の制限付き直積をこれと混同しない。

また $v\notin S$ では $M,M^D$ はともに非分岐で位数は剰余標数と素である。Milne, *Arithmetic Duality Theorems*, 第2版, I §2 Theorem 2.6 により、一次の非分岐部分群は[局所Tate双対性](../GCO5/index.md#thm-gco5-local-duality) のペアリングに関して互いの直交補である。この局所定理を外部入力とする。

例えば自明作用の $\mathbb Z/n\mathbb Z$ の非分岐指標と $\mu_n$ の単元Kummer類の対応は[非分岐指標とKummer類の局所ペアリング](../GCO5/index.md#thm-gco5-unramified-pairing) で付値0を代入して確認できる。

この対応の根拠は [乗法群のKummer同型](../GCO4/index.md#thm-gco4-kummer) である。$a\in F_v^\times$ に対し $\alpha^n=a$ となる根を選ぶと、Kummer 類は次の余サイクルの類である。

$$
\kappa(a)=[g\mapsto g(\alpha)/\alpha].
$$

$I_v$ は $\mu_n$ に自明に作用するので、惰性群上の余境界は自明である。従って [非分岐一次コホモロジー](#def-gco6-unramified) の核による判定は

$$
g(\alpha)=\alpha\qquad(g\in I_v)
$$

と同値である。つまり根 $\alpha$ が最大非分岐拡大に属するかを調べればよい。

単元 $a$ なら剰余体を有限拡大して $X^n-\bar a$ の根を取り、剰余標数が $n$ を割らないため単純根の Hensel の補題で非分岐拡大に根を持ち上げられる。

逆に非分岐拡大に根 $\alpha$ があると、正規化付値 $v_v$ の値群は $\mathbb Z$ のままなので

$$
v_v(a)=n v_v(\alpha)=nm,\qquad m\in\mathbb Z.
$$

一様化元 $\pi$ を取れば $a\pi^{-nm}$ は単元であり、$n$ 乗元で割っただけだから同じ Kummer 類を表す。

従って二つの制限付き直積の組を局所ごとにペアリングすると、有限個を除くすべての素点で両側が非分岐となり値は零になるので、値の総和は有限和となる。

## 3. 無限素点の修正

局所双対を次数0から2まで同じ形で並べたい。複素素点の絶対Galois群は自明だが、普通の次数0の群は係数そのものである。普通の次数2は零なので、これらをそのまま完全ペアリングで結ぶことはできない。

実素点では $G_v=\{1,c\}$、$c$ は複素共役である。[Tateコホモロジーの次数0と負1](../GCO3/index.md#def-gco3-tate-low) と[巡回群のTateコホモロジーの周期性](../GCO3/index.md#thm-gco3-periodicity) を用いる。$N=1+c$ とすれば
$$
\widehat H^0(G_v,M)=M^{G_v}/NM,\qquad
\widehat H^1(G_v,M)=\ker N/(c-1)M,
$$
$$
\widehat H^2(G_v,M)=\widehat H^0(G_v,M).
$$
正次数は通常の群コホモロジーと同じである。複素素点の自明群ではノルムが恒等写像なので修正次数0も零、正次数も零である。

<a id="def-gco6-modified"></a>

<!-- formal-statement-start -->
> **定義（無限素点修正局所項）**
>
> 数体 $F$、有限連続 $G_F$ 加群 $M$、$i=0,1,2$ に対し
$$
\mathcal H_v^i(M)=
\begin{cases}
 H^i(F_v,M)&v\text{ finite},\\
 \widehat H^i(G_v,M)&v\text{ real},\\
 0&v\text{ complex}
\end{cases}
$$
> とし、[S外非分岐Galois群](#def-gco6-s) の条件を満たす有限集合 $S$ に対し
$$
P_S^i(M)=\prod_{v\in S}\mathcal H_v^i(M)
$$
> と置く。局所化 $\lambda_M^i:H_S^i(M)\to P_S^i(M)$ は各局所制限を並べ、実素点の次数0ではさらにノルム像で割り、複素素点では零へ送る。$v\in S$ の成分を $\lambda_{M,v}^i$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco6-modified -->
**定義の確認**：実素点で自明作用の $M=\mathbb Z/4\mathbb Z$ を取る。$N$ は2倍、$(c-1)M=0$、固定元は全体である。従って

$$
\widehat H^0=M/2M\simeq\mathbb Z/2\mathbb Z,
$$
$$
\widehat H^1=\{0,2\}\simeq\mathbb Z/2\mathbb Z,
\qquad \widehat H^2=M/2M.
$$

次数0の局所化で固定元2を送るとノルム像に入るため零となる。複素素点なら修正前の次数0は位数4、修正後は零群である。
<!-- definition-example-end -->

実素点では Brauer 類の局所不変量を定めるために $H^2(\mathbb R,\mathbb C^\times)\simeq \frac12\mathbb Z/\mathbb Z$ を用いる。

[巡回群のTateコホモロジーの周期性](../GCO3/index.md#thm-gco3-periodicity) でこの群は次の商になる。

$$
\mathbb R^\times/N\mathbb C^\times=\mathbb R^\times/\mathbb R_{>0}.
$$

実素点の局所不変写像は $-1$ の類を $1/2+\mathbb Z$ に送る。

実素点の修正群のカップ積による完全性は Milne I §2 Theorem 2.13(a) を引用する。有限素点では[局所Tate双対性](../GCO5/index.md#thm-gco5-local-duality) を用い、複素素点では両群とも零である。

各素点のペアリングを $\langle a,b\rangle_v$ と書く。有限素点と実素点での値は、評価写像による [カップ積](../GCO5/index.md#def-gco5-cup) と [局所不変写像](../GCO4/index.md#thm-gco4-local-invariant)（実素点では上で定めた写像）の合成 $\operatorname{inv}_v(a\smile b)$ である。複素素点の値は零とする。すると
$$
B_i(a,b)=\sum_{v\in S}\langle a_v,b_v\rangle_v,
\qquad
a\in P_S^i(M),\ b\in P_S^{2-i}(M^D)
$$
は完全である。実際、非零の組 $a$ はある成分 $a_w\ne0$ を持つ。その成分の完全性により値が非零となる $b_w$ を選び、他の成分を零とすれば $B_i(a,b)\ne0$。逆の側についても同じ選択ができる。

有限群の指標群の位数は元の群と等しい（[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) の証明）。従って両側の指標群への単射はともに同型である。

## 4. 大域双対を完全列として読む

ここから $C^*=\operatorname{Hom}(C,\mathbb Q/\mathbb Z)$ は有限可換群 $C$ の指標群（[Pontryagin双対](../../IWA/IWA18/index.md#def-iwa18-pontryagin) の有限群の場合）を意味する。係数の Cartier 双対 $M^D$ と区別する。

Cartier 二重双対では次の評価写像によって同一視する。

$$
M\longrightarrow (M^D)^D,\qquad m\longmapsto(\phi\mapsto\phi(m)).
$$

非零の $m$ を検出する指標が有限可換群の巡回因子上に存在し、$\mu_n$ に値を取るため評価は単射である。両群の位数は等しいので同型になる。評価写像を $\operatorname{ev}$ と書く。[有限Galois加群のCartier双対](../GCO5/index.md#def-gco5-cartier-dual) の Galois 作用の式を代入すると

$$
(g\operatorname{ev}(m))(\phi)
=g((g^{-1}\phi)(m))=\phi(gm)=\operatorname{ev}(gm)(\phi)
$$

となるので、Galois 作用とも両立する。

IWA18の[Poitou–Tate双対の核の対応](../../IWA/IWA18/index.md#thm-iwa18-poitou-tate) では奇素数係数について、局所化の核と双対係数の核の関係を学んだ。ここでは偶数位数にも拡張し、局所化の像まで決定する。

局所類の組 $a$ から大域双対係数の類を測る指標を作る。
$$
\gamma_i(a)(z)=B_i(a,\lambda_{M^D}^{2-i}(z)).
$$
双加法性と局所化の準同型性により $\gamma_i$ は $P_S^i(M)$ から $H_S^{2-i}(M^D)^*$ への準同型である。

局所化の核を $K_S^i(M)=\ker\lambda_M^i$ と書く。次数1と2では無限素点を修正しても通常の局所化の核と変わらない。

<a id="thm-gco6-poitou-tate"></a>

<!-- formal-statement-start -->
> **定理（有限SのPoitou–Tate九項完全列）**
>
> 数体 $F$ と有限連続 $G_F$ 加群 $M$ を取る。有限集合 $S$ は全無限素点、係数の分岐素点、$|M|$ を割る素数の上の全素点、少なくとも一つの有限素点を含むとする。
>
> $i=0,1,2$ に対して大域群 $H_S^i(M)$ と無限素点修正局所項 $P_S^i(M)$ は有限であり、$i=1,2$ について完全な双対
$$
K_S^i(M)\simeq K_S^{3-i}(M^D)^*
$$
> がある。また次の三行を順につないだ列は完全である。
$$
0\to H_S^0(M)\xrightarrow{\lambda_M^0} P_S^0(M)
 \xrightarrow{\gamma_0}H_S^2(M^D)^*
$$
$$
\xrightarrow{\delta_0}H_S^1(M)\xrightarrow{\lambda_M^1}P_S^1(M)
 \xrightarrow{\gamma_1}H_S^1(M^D)^*
$$
$$
\xrightarrow{\delta_1}H_S^2(M)\xrightarrow{\lambda_M^2}P_S^2(M)
 \xrightarrow{\gamma_2}H_S^0(M^D)^*\to0.
$$
> ここで $\gamma_i(a)$ は $z\mapsto B_i(a,\lambda_{M^D}^{2-i}(z))$ で定める。
<!-- formal-statement-end -->

引用範囲は Milne, *Arithmetic Duality Theorems*, 第2版 (2006), Chapter I §4, Theorem 4.10(a),(b) および Corollary 4.15 である。原典の $S$ 上の制限付き直積は $S$ が有限なので有限直積に一致する。第2節で扱った全素点の制限付き直積とは添字集合が異なる。局所化の像が $\gamma_i$ の核に等しいことと核の大域双対性は深い外部入力である。以下ではそれらを用いて、残る矢印の意味と局所条件への帰結を再構成する。

見取り図：$\gamma_i$ は局所の組を大域類への指標にする。全大域類で零になる組は、ちょうど大域から来る。残った余核が次の次数の局所化の核となる。

<!-- proof-start -->
### 証明

完全列の連結写像を構成する。

有限可換群の指標は部分群から全体へ延長できることを[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) の証明で確認した。

$j=2-i$ と置き、$D=H_S^j(M^D)$、$K=\ker\lambda_{M^D}^j$ とする。制限 $D^*\to K^*$ は全射である。

その核は $K$ 上で零になる指標である。任意のそのような指標 $f$ について
$$
\bar f(\lambda_{M^D}^j(z))=f(z)
$$
と置く。もし二つの $z,z'$ の局所化が一致すれば $z-z'\in K$ だから $f(z)=f(z')$。従って $\bar f$ は像上の指標として定まり、延長性により $P_S^j(M^D)$ 全体の指標に延長できる。

前節の完全性によりその延長は $b\mapsto B_i(a,b)$ と書ける。よって $f=\gamma_i(a)$。逆に $\gamma_i(a)$ は $K$ 上では $B_i(a,0)=0$。これで
$$
\operatorname{coker}\gamma_i\simeq (K_S^{2-i}(M^D))^*
$$
が従う。

$i=0,1$ のとき、外部入力の核の双対性にこの式を適用する。$i=0$ なら右辺は $K_S^2(M^D)^*\simeq K_S^1(M)$、$i=1$ なら $K_S^1(M^D)^*\simeq K_S^2(M)$ である。従って $\delta_i$ を商への射影、この同型、核の包含の合成として作れば
$$
\ker\delta_i=\operatorname{im}\gamma_i,\qquad
\operatorname{im}\delta_i=\ker\lambda_M^{i+1}
$$
が成り立つ。

次数0の大域不変元は任意の有限素点でも不変元であり、その有限素点の次数0の局所化は元をそのまま送る。$S$ が有限素点を含むので $\lambda_M^0$ は単射。

$M^D$ でも同じ理由で $K_S^0(M^D)=0$ だから、上の余核公式を $i=2$ に適用すると $\gamma_2$ は全射である。

局所項での完全性は引用した定理4.10(b) であり、これで三行の接続を含む全位置の完全性が確認できた。
<!-- proof-end -->

この列は局所で消える類が必ず大域で零になると言っているのではない。例えば $K_S^1(M)\ne0$ なら局所化には核がある。局所類を一つの大域類へ持ち上げられるかという存在と、持ち上げが一意かという問題は別である。

## 5. 局所不変量の総和と直交性

<a id="thm-gco6-image"></a>

<!-- formal-statement-start -->
> **命題（大域局所化像の相互直交性）**
>
> [有限SのPoitou–Tate九項完全列](#thm-gco6-poitou-tate) の仮定の下、$i=0,1,2$ で
$$
\operatorname{im}\lambda_M^i
=(\operatorname{im}\lambda_{M^D}^{2-i})^\perp
$$
> が $P_S^i(M)$ の中で成り立つ。直交補は局所ペアリングの総和 $B_i$ に関して取る。
<!-- formal-statement-end -->

見取り図：$\gamma_i$ が零であるという条件を、すべての大域双対類に対する値の零条件へ展開する。

<!-- proof-start -->
### 証明

任意の $a\in P_S^i(M)$ について $\gamma_i(a)=0$ は指標が零であることだから、
$$
\forall z\in H_S^{2-i}(M^D),\quad
 B_i(a,\lambda_{M^D}^{2-i}(z))=0
$$
と同値である。$z$ を動かして得られる局所化全体は $\operatorname{im}\lambda_{M^D}^{2-i}$ だから、この条件は[有限群のペアリングに関する直交補](../GCO5/index.md#def-gco5-annihilator) の定義そのものである。従って $\ker\gamma_i=(\operatorname{im}\lambda_{M^D}^{2-i})^\perp$。 [有限SのPoitou–Tate九項完全列](#thm-gco6-poitou-tate) の局所項の完全性を代入すれば結論を得る。[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) により逆側の像も第一の像の直交補になる。
<!-- proof-end -->

特に $x\in H_S^1(M),z\in H_S^1(M^D)$ なら
$$
\sum_{v\in S}\operatorname{inv}_v
  (\lambda_{M,v}^1(x)\smile\lambda_{M^D,v}^1(z))=0.
$$
S外では双方の一次類は非分岐で互いに直交するため、全素点に和を広げても同じ零を得る。各成分が零である必要はなく、総和で打ち消し合う。これは[大域Artin相互法則](../../ANF/ANF20/index.md#thm-anf20-global-reciprocity) のように局所情報の間に大域的な整合条件が生じる現象である。

具体的に $F=\mathbb Q,M=\mu_3,S=\{3,7,\infty\}$ とする。双対は自明作用の $\mathbb Z/3\mathbb Z$ で、その大域次数0は $\mathbb Z/3\mathbb Z$。

有限素点3,7では [局所Tate双対性](../GCO5/index.md#thm-gco5-local-duality) の $i=2$ により $H^2(F_v,\mu_3)$ の位数は3であり、不変量で $0,1/3,2/3$ に同定できる。

実素点では奇数位数のため修正群は零。大域双対の生成元1に対して
$$
\gamma_2(a)(1)=\operatorname{inv}_3(a_3)+\operatorname{inv}_7(a_7).
$$
従って不変量が $(1/3,2/3)$ の組は和が1で整数剰余類として零だから、大域二次類から来る。一方 $(1/3,0)$ は生成元1で非零の値を取り、来ない。

## 6. 局所条件を課す

IWA18の[局所条件付きSelmer群](../../IWA/IWA18/index.md#def-iwa18-local-selmer) を再利用する。

$A=P_S^1(M),B=P_S^1(M^D)$ とし、各 $v\in S$ の部分群 $L_v\subseteq\mathcal H_v^1(M)$ を指定する。$L=\prod_{v\in S}L_v$ と置く。大域条件群は
$$
H_L=\{x\in H_S^1(M):\lambda_M^1(x)\in L\}
$$
である。S外は非分岐という条件がすでに大域群に組み込まれている。双対条件は各局所の [直交補](../GCO5/index.md#def-gco5-annihilator) $L_v^\perp$ とする。直交補はペアリングの反対側の群に属する。

<a id="thm-gco6-product-annihilator"></a>

<!-- formal-statement-start -->
> **命題（局所条件の直積の直交補）**
>
> [有限SのPoitou–Tate九項完全列](#thm-gco6-poitou-tate) の仮定の下、各 $v\in S$ で $L_v\subseteq\mathcal H_v^1(M)$ を部分群とし、$L=\prod_{v\in S}L_v$ と置く。このとき
$$
L^\perp=\prod_{v\in S}L_v^\perp,\qquad
|L|\cdot |L^\perp|=|P_S^1(M)|.
$$
<!-- formal-statement-end -->

見取り図：各成分を独立に選べるという直積の性質により、総和の零条件を一つずつ取り出せる。

<!-- proof-start -->
### 証明

$b\in L^\perp$ とし、素点 $w$ と任意の $l_w\in L_w$ を選ぶ。他の成分が零の組 $l$ は $L$ に入る。従って $0=B_1(l,b)=\langle l_w,b_w\rangle_w$。$l_w$ は任意なので $b_w\in L_w^\perp$。

逆に各成分がその直交補に入れば各項が零であり、任意の $l$ に対して総和も零になる。これで集合の等号を得た。第3節で確認した完全性と[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) により位数の式を得る。
<!-- proof-end -->

これは一般の部分群 $L\subseteq A$ が直積でないときには成分別に計算できないことも教える。

例えば $A=B=\mathbb F_3^2$、ペアリングを $(a_1b_1+a_2b_2)/3+\mathbb Z$ とすると対角線 $L=\{(t,t)\}$ の直交補は $b_1+b_2=0$ の直線である。

各成分への射影は全体なので、その射影の直交補の直積は零にしかならない。

<a id="thm-gco6-selmer-image"></a>

<!-- formal-statement-start -->
> **命題（局所条件群の核と像）**
>
> [有限SのPoitou–Tate九項完全列](#thm-gco6-poitou-tate) の仮定の下、$A=P_S^1(M)$、$B=P_S^1(M^D)$、部分群 $L\subseteq A$、$U=\operatorname{im}\lambda_M^1$、$V=\operatorname{im}\lambda_{M^D}^1$ とする。$H_L=(\lambda_M^1)^{-1}(L)$ なら
$$
0\to K_S^1(M)\to H_L\xrightarrow{\lambda_M^1} U\cap L\to0,
$$
$$
(U\cap L)^\perp=V+L^\perp,\qquad
|H_L|=|K_S^1(M)|\,\frac{|B|}{|V+L^\perp|}.
$$
<!-- formal-statement-end -->

見取り図：大域から来る組だけを $U$ として残し、指定条件 $L$ と交差させる。双対側では交差が和に変わる。

<!-- proof-start -->
### 証明

$K_S^1(M)$ の局所化は零だから $H_L$ に含まれる。$H_L$ 上での局所化の核はもとの核と同じである。

像が $U\cap L$ に含まれるのは定義から従う。逆に $a\in U\cap L$ は $U$ の元だからある $x$ の局所化であり、$a\in L$ なのでその $x$ は $H_L$ に入る。

従って短完全列を得て、像の各元の逆像が核の剰余類であることから
$$
|H_L|=|K_S^1(M)|\,|U\cap L|.
$$

[大域局所化像の相互直交性](#thm-gco6-image) により $U^\perp=V$。

任意の $a\in A$ について、$V+L^\perp$ のすべての元と直交することは $V$ と $L^\perp$ の各元と直交することと同値である。実際、一方の元を零に取れば必要性、双加法性で十分性が出る。

[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) を使うと
$$
(V+L^\perp)^\perp
=V^\perp\cap(L^\perp)^\perp=U\cap L.
$$
さらに両辺の直交補を取れば $(U\cap L)^\perp=V+L^\perp$。位数公式により
$$
|U\cap L|=\frac{|B|}{|V+L^\perp|}
$$
となり、先の位数の式に代入して結論を得る。
<!-- proof-end -->

例えば $A=B=\mathbb F_5^2$ とし、ペアリングは内積を5で割って整数剰余類を取る模型とする。$U=\langle(1,2)\rangle$ なら

$$
V=\{(b_1,b_2):b_1+2b_2=0\}=\langle(3,1)\rangle.
$$

局所条件を $L=\langle(1,0)\rangle$ とすると $U\cap L=0$ なので大域条件群は核だけである。

双対側でも $L^\perp=\langle(0,1)\rangle$、$V+L^\perp=B$ だから比は1。

$L=A$ に広げると $L^\perp=0$ となり、比は $25/5=5$ に増える。

ここで有限次元模型は実際の数体の局所化像を指定したものではなく、完全性から従う計算を切り出したものである。

## 7. 演習と詳細解答

### GCO6-A01 有限集合Sの選択

- Level: A

$F=\mathbb Q$、自明作用の $M=\mathbb Z/6\mathbb Z$ とする。$S=\{2,\infty\}$ は第1節の条件を満たすか。最小の集合を求め、双対の作用が非分岐となる範囲を説明せよ。

<!-- solution-start -->
**詳細解答。** [S外非分岐Galois群](#def-gco6-s) の条件では $6=2\cdot3$ の両素数と無限素点を含める必要がある。3が欠けるため指定の集合は不適。$M$ 自身の作用はどこでも自明なので最小集合は $\{2,3,\infty\}$。

双対は [有限Galois加群のCartier双対](../GCO5/index.md#def-gco5-cartier-dual) により $\mu_6$。2,3以外では $X^6-1$ の根は剰余体上で単根となり非分岐拡大に持ち上がるため、惰性群の作用は自明である。
<!-- solution-end -->

### GCO6-A02 非分岐指標

- Level: A

$F_v=\mathbb Q_{11}$、自明作用の $M=\mathbb Z/5\mathbb Z$ とする。非分岐一次コホモロジーの位数を求め、算術的 Frobenius の値2の指標の位数も求めよ。

<!-- solution-start -->
**詳細解答。** [非分岐一次コホモロジー](#def-gco6-unramified) における固定元は $M$ 全体。商群 $\widehat{\mathbb Z}$ の連続準同型は生成元の値で決まり、法5への射影を通じて任意の値が実現される。

余境界は自明作用のため零、引き戻しは [第一次のinflation–restriction完全列](../GCO2/index.md#thm-gco2-inflation-restriction) により単射だから位数5。

値2は $k\cdot2=0\bmod5$ となる最小正整数 $k=5$ を持つので、指標の位数も5である。
<!-- solution-end -->

### GCO6-A03 無限素点の補正

- Level: A

実素点と複素素点で、自明作用の $M=\mathbb Z/6\mathbb Z$ の $\mathcal H_v^0,\mathcal H_v^1,\mathcal H_v^2$ を求めよ。

<!-- solution-start -->
**詳細解答。** [無限素点修正局所項](#def-gco6-modified) で実素点のノルムは2倍だから、像は $\{0,2,4\}$、核は $\{0,3\}$。固定元全体が $M$、$(c-1)M=0$ なので
$$
\mathcal H_v^0=M/2M,\quad
\mathcal H_v^1=\{0,3\},\quad
\mathcal H_v^2=M/2M.
$$
三群とも位数2で $\mathbb Z/2\mathbb Z$ と同型。複素素点ではノルムが恒等写像で正次数も零なので全て零群。通常の複素素点の次数0は位数6であり、修正後の群とは異なる。
<!-- solution-end -->

### GCO6-A04 総和による判定

- Level: A

$F=\mathbb Q,M=\mu_5,S=\{5,11,19,\infty\}$ とする。有限素点の二次局所類の不変量が $(2/5,4/5,4/5)$ の場合と $(2/5,4/5,0)$ の場合に、大域から来るか判定せよ。

<!-- solution-start -->
**詳細解答。** 双対は自明作用の $\mathbb Z/5\mathbb Z$ だから $H_S^0(M^D)$ は位数5、生成元は1。実素点の修正二次群は奇数位数のため零。有限素点での不変量は[局所Tate双対性](../GCO5/index.md#thm-gco5-local-duality) で全て実現できる。

最初の和は $(2+4+4)/5=2$ で整数剰余類は零。第二の和は $6/5$ で整数剰余類は $1/5$。生成元上で零なら全元上でも零である。

[有限SのPoitou–Tate九項完全列](#thm-gco6-poitou-tate) の $\ker\gamma_2=\operatorname{im}\lambda_M^2$ により、最初は来るが第二は来ない。
<!-- solution-end -->

### GCO6-B01 局所条件と相互直交

- Level: B

$A=B=\mathbb F_7^3$、$B_1(a,b)=(a_1b_1+a_2b_2+a_3b_3)/7+\mathbb Z$ とする。大域像の模型 $U=\langle(1,2,0),(0,1,1)\rangle$ の直交補と、その直交補の直交補を求めよ。

<!-- solution-start -->
**詳細解答。** 標準基底を $e_1,e_2,e_3$ とすると

$$
B_1(e_j,b)=b_j/7+\mathbb Z
$$

である。ここでは有限体の元を整数代表で表しており、代表を7だけ変えても値は変わらない。従ってすべての $e_j$ との値が零なら $b=0$。反対側についても同様に座標を検出でき、有限群の指標群との対応は完全である。

[有限群のペアリングに関する直交補](../GCO5/index.md#def-gco5-annihilator) の条件は生成元二つに対する
$$
b_1+2b_2=0,\qquad b_2+b_3=0
$$
である。$b_2=t$ と置くと $b_1=-2t,b_3=-t$。従って $U^\perp=\langle(5,1,6)\rangle$。さらに $(U^\perp)^\perp$ は $-2a_1+a_2-a_3=0$ を満たす組であり、$a_2=2a_1+a_3$ なので $a=a_1(1,2,0)+a_3(0,1,1)$。従って $U$ に戻る。位数も $49\cdot7=343$ である。
<!-- solution-end -->

### GCO6-B02 局所条件の直積と斜め条件

- Level: B

$A=B=(\mathbb Z/8\mathbb Z)^2$、標準内積を8で割ったペアリングとする。$L=\langle2\rangle\times\langle4\rangle$ の直交補を求めよ。次に $D=\{(t,t):t\in\mathbb Z/8\mathbb Z\}$ でも成分別の方法が使えるか。

<!-- solution-start -->
**詳細解答。** 生成元 $(2,0),(0,4)$ に対する値が零である条件は $8\mid2b_1$ と $8\mid4b_2$。

従って $L^\perp=\{0,4\}\times\{0,2,4,6\}$、位数8。

$L$ の位数は $4\cdot2=8$ なので積は64となり[局所条件の直積の直交補](#thm-gco6-product-annihilator) と一致する。

$D$ では生成元 $(1,1)$ により条件は $b_1+b_2=0\bmod8$。従って $D^\perp=\{(u,-u):u\in\mathbb Z/8\mathbb Z\}$ で位数8。ところが両座標への射影は全群で、その直交補は零。成分別に零を要求すると真の直交補の非零元を失う。直積の仮定が必要である。
<!-- solution-end -->

### GCO6-B03 完全列の連結部分

- Level: B

[有限SのPoitou–Tate九項完全列](#thm-gco6-poitou-tate) の仮定の下、$|H_S^1(M^D)|=3^5$、$|\operatorname{im}\lambda_{M^D}^1|=3^3$、$|H_S^2(M)|=3^4$ とする。$|\operatorname{coker}\gamma_1|$ と $|\operatorname{im}\lambda_M^2|$ を求めよ。

<!-- solution-start -->
**詳細解答。** 局所化像の各元の逆像は核の剰余類なので $|K_S^1(M^D)|=3^5/3^3=3^2$。

[有限SのPoitou–Tate九項完全列](#thm-gco6-poitou-tate) の連結写像 $\delta_1$ は $\ker\delta_1=\operatorname{im}\gamma_1$、$\operatorname{im}\delta_1=K_S^2(M)$ を満たす。従って余核は $K_S^2(M)$ と同型である。

核の双対性により $K_S^2(M)\simeq K_S^1(M^D)^*$ なので位数 $3^2$。よって
$$
|\operatorname{im}\lambda_M^2|
=|H_S^2(M)|/|K_S^2(M)|=3^4/3^2=9.
$$
大域二次群の全体と局所化の核を取り違えないことが必要である。
<!-- solution-end -->

### GCO6-B04 S外での有限和

- Level: B

$M=\mathbb Z/3\mathbb Z$ を自明作用、$M^D=\mu_3$ とする。$v\notin S$ で局所類 $\chi_v$ が非分岐指標、$y_v$ が非分岐Kummer類であるとき、局所ペアリングは零となることを付値で説明せよ。制限付き直積上の総和が有限和となる理由も述べよ。

<!-- solution-start -->
**詳細解答。** S外では剰余標数は3以外。第2節の [非分岐一次コホモロジー](#def-gco6-unramified) の核による判定とKummer同型の対応により、非分岐Kummer類は非分岐拡大で立方根を持つ。付値群はその拡大で変わらないため、元 $a$ の付値は $3m$ と書ける。$a\pi^{-3m}$ は単元であり、同じKummer類を表す。

非分岐指標は Frobenius の値で決まり、値1の指標 $\chi$ の $j$ 倍である。[非分岐指標とKummer類の局所ペアリング](../GCO5/index.md#thm-gco5-unramified-pairing) により
$$
\langle j\chi,\kappa(a)\rangle_v=j(3m)/3+\mathbb Z=0.
$$
制限付き直積では各組で非分岐条件を外れる素点が有限個である。二つの例外集合の和集合と $S$ も有限であり、その外では上の計算が適用できるため総和は有限和となる。
<!-- solution-end -->

### GCO6-C01 大域条件群の二通りの計算

- Level: C

有限次元模型 $A=B=\mathbb F_5^3$ に標準内積を5で割った完全ペアリングを入れる。大域局所化像を $U=\langle(1,1,0),(0,1,1)\rangle$、双対像を $V=U^\perp$ とし、局所化の核の位数を $5^2$ とする。局所条件 $L=\mathbb F_5\times0\times\mathbb F_5$ を課す。

1. $V,L^\perp,U\cap L$ を求めよ。
2. 大域条件群 $H_L$ の位数を交差と双対の和の両方から求めよ。
3. 条件を $A$ 全体へ広げた場合の位数の変化を求めよ。局所化の持ち上げが一意でない理由を述べよ。

<!-- solution-start -->
**詳細解答。** 第1問。$b$ が $U$ と直交するには $b_1+b_2=0,b_2+b_3=0$ が必要十分。$b_2=t$ とすれば $b=(-t,t,-t)$ なので $V=\langle(4,1,4)\rangle$。

$L$ の生成元は $(1,0,0),(0,0,1)$ だから直交する条件は $b_1=b_3=0$、従って $L^\perp=\langle(0,1,0)\rangle$。

$U$ の任意の元は $(s,s+t,t)$ と書ける。$L$ に入る条件は $s+t=0$ なので $U\cap L=\{(s,0,-s)\}=\langle(1,0,4)\rangle$、位数5。

第2問。[局所条件群の核と像](#thm-gco6-selmer-image) の短完全列から $|H_L|=5^2\cdot5=125$。

双対の和は $V+L^\perp=\{(-t,t+u,-t):t,u\in\mathbb F_5\}$。第一座標から $t$、第二座標から $u$ が一意に復元できるため位数25。従って同じ命題の双対公式で
$$
|H_L|=5^2\frac{5^3}{5^2}=5^3=125.
$$
また $(s,0,-s)$ は $(-t,t+u,-t)$ と内積 $-st+st=0$ になり、交差と和が実際に直交している。

第3問。$L'=A$ なら $U\cap L'=U$ の位数は $5^2$、双対条件は $0$。従って

$$
|H_{L'}|=5^2\cdot5^2=625,
\qquad 625/125=5.
$$

拡大の指数は5である。双対公式でも $5^2\cdot125/5=625$。

核の位数は25であり、持ち上げ $x$ が一つあれば $x+k$（$k$ は核の元）は全て同じ局所化を持つ。任意の二つの持ち上げの差は核に入るので、ちょうど25個の持ち上げがある。
<!-- solution-end -->

## 8. まとめと次講

有限集合Sで分岐を管理すると、局所双対の総和は大域局所化像の直交補を決める。無限素点では次数0をノルムで割ることが完全列に必要となる。局所条件を課した大域群の位数は、局所化の核の位数と局所化像の交差の位数の積である。次講 GCO7 では二種類の局所条件を比較し、その差と双対条件、Euler特性の関係を調べる。

## 参考文献

- [J. S. Milne, Arithmetic Duality Theorems, 第2版 (2006)](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf), Chapter I §2 Theorems 2.6, 2.13(a); §4 Theorem 4.10, Corollary 4.15.
- [Romyar Sharifi, Iwasawa Theory, Appendix A](https://math.ucla.edu/~sharifi/notes/iwasawa-app-a.html), Theorems A.0.6, A.0.8.
