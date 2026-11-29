# GCO7 Selmer構造の比較・有限性・Euler特性

前講では大域類の局所化像と双対側の像が互いに直交補になることを学んだ。局所条件を一つ緩めたとき、新たに許される局所類がすべて大域類に持ち上がるのだろうか。持ち上がらない分を双対側の条件の変化として測り、さらに両側の群の位数の比を局所データで計算する。

直接前提：[GCO6](../GCO6/index.md)、[IWA18](../../IWA/IWA18/index.md)。以下の係数は有限とし、無限係数への極限は取らない。

## 1. 局所条件の強弱と有限性

数体 $F$ の代数閉包を $\overline F$、絶対Galois群を $G_F=\operatorname{Gal}(\overline F/F)$、素点 $v$ での完備化を $F_v$ と書く。位数 $n$ の有限の[離散連続Galois加群](../GCO1/index.md#def-gco1-discrete-module) $M$ を固定する。

[S外非分岐Galois群](../GCO6/index.md#def-gco6-s) の仮定を満たす有限集合 $S$ を選ぶ。

すなわち全無限素点、$n$ を割る素数の上の素点、係数の分岐素点、少なくとも一つの有限素点を含める。

$M^D$ は[有限Galois加群のCartier双対](../GCO5/index.md#def-gco5-cartier-dual) とする。

大域群は $H_S^i(M)=H^i(G_{F,S},M)$ と書く。ここで $H^i$ は[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の次数 $i$ の群である。普通の局所群は $H^i(F_v,M)=H^i(G_{F_v},M)$、次数0は固定元群である。[無限素点修正局所項](../GCO6/index.md#def-gco6-modified) を $\mathcal H_v^i(M)$、その有限直積を $P_S^i(M)$ と書く。

特に一次の局所項は普通の一次群に一致する。

一つの係数に対して複数の局所条件を使い分けるため、条件の組自体に名前を付ける。各 $v\in S$ で局所ペアリング $\langle-,-\rangle_v$ は前講の次数1の完全ペアリングである（有限素点では[局所Tate双対性](../GCO5/index.md#thm-gco5-local-duality)、無限素点では[無限素点修正局所項](../GCO6/index.md#def-gco6-modified) に続く構成）。

各 $v$ で部分群 $L_v\subseteq\mathcal H_v^1(M)$ を選ぶ。双対側には[有限群のペアリングに関する直交補](../GCO5/index.md#def-gco5-annihilator) を用いる。すなわち

$$
L_v^\perp=\{z\in\mathcal H_v^1(M^D):
 \langle l,z\rangle_v=0\ \text{for all }l\in L_v\}.
$$

$v\notin S$ では局所類が[非分岐一次コホモロジー](../GCO6/index.md#def-gco6-unramified) に属することを要求する。大域群 $H_S^1(M)$ から来る類はこの条件を自動的に満たす。

<a id="def-gco7-structure"></a>

<!-- formal-statement-start -->
> **定義（有限係数のSelmer構造）**
>
> 数体 $F$ と有限連続 $G_F$ 加群 $M$ を取る。[S外非分岐Galois群](../GCO6/index.md#def-gco6-s) の仮定を満たす有限集合 $S$ を選ぶ。
>
> 各素点で部分群を選んだ組
$$
\mathcal L=(L_v)_{v\in S},\qquad
L_v\subseteq\mathcal H_v^1(M)
$$
> をSelmer構造とする。S外では非分岐条件を課す。
>
> $\mathcal R=(R_v)_{v\in S}$ もSelmer構造とするとき、$\mathcal L\leq\mathcal R$ とは全素点 $v\in S$ で $L_v\subseteq R_v$ となることをいう。
>
> 双対構造 $\mathcal L^\perp$ は $M^D$ 上の局所ペアリングによる直交補 $L_v^\perp$ の組である。
<!-- formal-statement-end -->

IWA18の $p$ べきねじれ係数に対する[局所条件付きSelmer群](../../IWA/IWA18/index.md#def-iwa18-local-selmer) の核の構成を任意の有限係数に用いる。$L=\prod_{v\in S}L_v$、$\lambda=\lambda_M^1$（次数1の局所化、各素点への制限の組）、双対側の局所化を $\lambda_{M^D}^1$ と書く。各局所化の剰余類を取る写像の核を考えると、

$$
H_{\mathcal L}(M)=\ker\left(H_S^1(M)\to P_S^1(M)/L\right)
=\lambda^{-1}(L).
$$

双対側は $H_{\mathcal L^\perp}(M^D)$ と書く。[局所条件の直積の直交補](../GCO6/index.md#thm-gco6-product-annihilator) により $\prod L_v^\perp=L^\perp$ である。S外でも非分岐部分群は互いに直交補になる（[GCO6第2節](../GCO6/index.md) の局所双対の適用）。

<!-- definition-example-start: def-gco7-structure -->
**定義の確認**：一次局所群が二つとも $\mathbb F_3$ となる有限群模型で考える。各成分のペアリングを $ab/3+\mathbb Z$ とする。$a,b$ は $\mathbb F_3$ の元の整数代表で、代表を3の倍数だけ変えても値は整数だけ変わる。この写像は双加法的で、相手に1を取れば非零元を検出できるので完全である。$L_1=0,L_2=\mathbb F_3$、$R_1=R_2=\mathbb F_3$ とすれば零群と全体はいずれも部分群で、両成分で包含が成り立つ。

直交補は各条件の全元 $a$ に対し $ab/3$ が整数になるかを調べる。零条件では $a=0$ だけなので任意の $b$ が許される。全体条件では $a=1$ を取ると $3\mid b$ が必要であり、そのとき任意の $a$ で値が零になる。第1成分では $0^\perp=\mathbb F_3$、第2成分では $\mathbb F_3^\perp=0$ である。従って $L^\perp=\mathbb F_3\times0$、$R^\perp=0\times0$ である。元の条件の拡大は双対条件の縮小になる。
<!-- definition-example-end -->

[有限SのPoitou–Tate九項完全列](../GCO6/index.md#thm-gco6-poitou-tate) に含まれる有限性により $H_S^1(M)$ と $H_S^1(M^D)$ は有限である。従って任意のSelmer構造の群はこれらの部分群なので有限である。局所条件を課したこと自体が有限性を証明したのではなく、大域群の有限性を使っている。

また、$R=\prod_{v\in S}R_v$ と書く。$\mathcal L\leq\mathcal R$ なら $\lambda(x)\in L$ から $\lambda(x)\in R$ が従うため $H_{\mathcal L}(M)\subseteq H_{\mathcal R}(M)$ である。双対側では包含が逆になる。

## 2. 比較完全列

局所条件を緩めると、新たに許される条件を商群 $R/L$（$R$ の元を $L$ の分だけ同一視した群）で測れる。しかしすべての元が大域から来るわけではない。双対条件を満たす大域類に対して局所ペアリングを取れば、その障害を指標として記録できる。

有限可換群 $C$ の指標群を $C^*=\operatorname{Hom}(C,\mathbb Q/\mathbb Z)$ とする。これは [Pontryagin双対](../../IWA/IWA18/index.md#def-iwa18-pontryagin) の有限群の場合であり、係数のCartier双対とは区別する。$A=P_S^1(M), B=P_S^1(M^D)$ とし、局所ペアリングの総和を

$$
b(a,z)=\sum_{v\in S}\langle a_v,z_v\rangle_v
\qquad(a\in A,\ z\in B)
$$

と書く。前講の [局所条件の直積の直交補](../GCO6/index.md#thm-gco6-product-annihilator) と同じ完全ペアリング $B_1$ である。完全性とはここでは、$a\mapsto b(a,-)$ と $z\mapsto b(-,z)$ がそれぞれ同型 $A\simeq B^*$、$B\simeq A^*$ を与えることをいう。

<a id="thm-gco7-comparison"></a>

<!-- formal-statement-start -->
> **定理（Selmer構造の比較完全列）**
>
> [有限SのPoitou–Tate九項完全列](../GCO6/index.md#thm-gco6-poitou-tate) の仮定の下、$\mathcal L\leq\mathcal R$ を有限係数のSelmer構造とする。$L=\prod L_v,\ R=\prod R_v$ とすると次の列は完全である。
$$
0\to H_{\mathcal L}(M)\to H_{\mathcal R}(M)
 \xrightarrow{\alpha}R/L
$$
$$
\xrightarrow{\beta}H_{\mathcal L^\perp}(M^D)^*
 \xrightarrow{\rho}H_{\mathcal R^\perp}(M^D)^*\to0.
$$
> ここで $\alpha(x)=\lambda(x)+L$、$\beta(r+L)(z)=b(r,\lambda_{M^D}^1(z))$、$\rho$ は指標の制限である。
<!-- formal-statement-end -->

見取り図：局所化像を $U$、双対側を $V$ とすると [大域局所化像の相互直交性](../GCO6/index.md#thm-gco6-image) により $U^\perp=V$。双対側の条件を加えた像 $V\cap L^\perp$ の直交補は $U+L$ である。これを $R$ の中に制限すれば、障害が消える局所条件の組が求まる。

<!-- proof-start -->
### 証明

最初の包含は単射。$x\in H_{\mathcal R}(M)$ について $\alpha(x)=0$ は $\lambda(x)\in L$ と同値だから、その核は $H_{\mathcal L}(M)$ である。

$\beta$ の定義では代表を $r+l$ に変えると値の差は $b(l,\lambda_{M^D}^1(z))$ となる。$z$ の局所化は $L^\perp$ に入るので差は零。双加法性から $\beta$ は準同型である。

$U=\operatorname{im}\lambda$、$V=\operatorname{im}\lambda_{M^D}^1$ とおく。

[大域局所化像の相互直交性](../GCO6/index.md#thm-gco6-image) により $U=V^\perp$ である。

[局所条件群の核と像](../GCO6/index.md#thm-gco6-selmer-image) の像の等式を双対側に適用すると、$H_{\mathcal L^\perp}(M^D)$ の局所化像は $V\cap L^\perp$ である。

[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) によって

$$
(V\cap L^\perp)^\perp=U+L.
$$

実際 $(U+L)^\perp=U^\perp\cap L^\perp=V\cap L^\perp$ と計算し、再び直交補を取ればよい。

従って $\beta(r+L)=0$ は $r\in U+L$ と同値である。$r\in R$ でもあるから $r=u+l$ と書けば $u=r-l\in R\cap U$。ある大域類 $x$ が $\lambda(x)=u$ を満たし、$u\in R$ より $x\in H_{\mathcal R}(M)$ となる。$\alpha(x)=r+L$ である。逆に $\alpha$ の像の代表は $U$ に取れるので $\beta$ で消える。

次に $\rho$ の核を調べる。$z\in H_{\mathcal R^\perp}(M^D)$ の局所化は $R^\perp$ に入るため、すべての $r\in R$ について $b(r,\lambda_{M^D}^1(z))=0$。よって $\operatorname{im}\beta\subseteq\ker\rho$。

逆包含には写像

$$
t:H_{\mathcal L^\perp}(M^D)\to L^\perp/R^\perp,\quad
z\mapsto\lambda_{M^D}^1(z)+R^\perp
$$

を用いる。核はちょうど $H_{\mathcal R^\perp}(M^D)$ である。$\ker\rho$ の指標 $f$ は核で零だから $t$ の像上の指標 $\bar f(t(z))=f(z)$ に降りる。$t(z)=t(z')$ なら $z-z'$ が核に入るため、この定義は代表によらない。

有限群の指標の延長性（[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) の証明）により $\bar f$ を $L^\perp/R^\perp$ 全体へ延長する。

商写像で引き戻した指標は $L^\perp$ 上で定まり $R^\perp$ 上で零である。

さらに同じ指標の延長性を部分群 $L^\perp\subseteq B$ に適用し、$B$ 全体の指標 $g$ を取る。完全性による同型 $A\simeq B^*$ から、ある $r\in A$ に対して $g=b(r,-)$ となる。

$R^\perp$ 上で零であるから $r\in(R^\perp)^\perp=R$。従って $f(z)=b(r,\lambda_{M^D}^1(z))$、すなわち $f=\beta(r+L)$ である。

最後に $H_{\mathcal R^\perp}(M^D)\subseteq H_{\mathcal L^\perp}(M^D)$ に同じ指標の延長性を適用すると、任意の小さい側の指標は大きい側へ延長できるので制限 $\rho$ は全射。これで全位置の完全性を確認した。
<!-- proof-end -->

## 3. 条件を変えたときの位数

有限群の短完全列では中央群の位数は両端の位数の積である。比較完全列を像で切れば、局所の拡大分と二つの大域群の変化量を結び付けられる。

<a id="thm-gco7-relative"></a>

<!-- formal-statement-start -->
> **命題（Selmer構造の相対位数公式）**
>
> [Selmer構造の比較完全列](#thm-gco7-comparison) の仮定の下で
$$
\frac{|H_{\mathcal R}(M)|}{|H_{\mathcal L}(M)|}
\frac{|H_{\mathcal L^\perp}(M^D)|}{|H_{\mathcal R^\perp}(M^D)|}
=\prod_{v\in S}[R_v:L_v].
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$I=\operatorname{im}\alpha,\ J=\operatorname{im}\beta$ と置く。[Selmer構造の比較完全列](#thm-gco7-comparison) の完全性から、核と像の位数を掛ければ

$$
|H_{\mathcal R}(M)|=|H_{\mathcal L}(M)||I|,
\qquad |R/L|=|I||J|
$$

となる。

さらに $\rho$ は全射で核は $J$ だから、指標群と元の群の位数が等しいことを用いて

$$
|J|=\frac{|H_{\mathcal L^\perp}(M^D)|}{|H_{\mathcal R^\perp}(M^D)|}.
$$

$|R/L|=|R|/|L|=\prod_v |R_v|/|L_v|$ へ代入すると主張を得る。
<!-- proof-end -->

例えば一箇所の条件を指数5だけ拡大した場合、両方の位数比は正整数で積が5だから、$(5,1)$ または $(1,5)$ である。どちらかは局所化像に依存する。

模型として $A=B=\mathbb F_5^2$、内積を5で割るペアリング、$U=\langle(1,1)\rangle$ とする。

ここで $\langle u\rangle$ は $u$ の生成する部分群（この模型では一次元部分空間）である。$(t,t)$ と $(b_1,b_2)$ のペアリングは $t(b_1+b_2)/5+\mathbb Z$ だから、$t=1$ で $b_1+b_2=0$ が必要で、任意の $t$ について十分でもある。従って直交補は $V=\langle(1,-1)\rangle$。両方の大域局所化写像は単射とし、$L=0$、$R=\langle(1,0)\rangle$ とする。$U\cap R=0$ なので元の群は増えない。

$V\cap L^\perp=V$、$R^\perp=\langle(0,1)\rangle$ と $V$ の交差は零だから双対群は位数5から1に減る。

実際 $b((a,0),(t,-t))=at/5+\mathbb Z$ なので障害写像は同型である。これは算術上の実在例を仮定しない有限群模型である。

## 4. Euler特性の数値

大域群の絶対的な位数比にはもう一つの入力が必要である。次数0,1,2の位数を交互に掛けたり割ったりする量を使う。大域の三群の有限性は[有限SのPoitou–Tate九項完全列](../GCO6/index.md#thm-gco6-poitou-tate)、有限素点の三群の有限性は[局所Tate双対性](../GCO5/index.md#thm-gco5-local-duality) による。

<a id="def-gco7-euler"></a>

<!-- formal-statement-start -->
> **定義（有限係数の低次Euler特性）**
>
> 数体 $F$、有限連続 $G_F$ 加群 $M$、[S外非分岐Galois群](../GCO6/index.md#def-gco6-s) の仮定を満たす有限集合 $S$ に対し
$$
\chi_S(M)=\frac{|H_S^0(M)||H_S^2(M)|}{|H_S^1(M)|}
$$
> と定める。有限素点 $v$ における局所版 $\chi_v(M)$ は各大域群を $H^i(F_v,M)$ に置き換えて定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco7-euler -->
**定義の確認**： 局所体 $F_v=\mathbb Q_2$、自明作用の $M=\mathbb Z/2\mathbb Z$ では固定元が2個ある。[局所Tate双対性](../GCO5/index.md#thm-gco5-local-duality) の次数2を用いると双対係数も自明作用の位数2なので二次群の位数は2。

$\mu_2=\{1,-1\}$ と $M$ は $1\bmod 2\mapsto-1$ で同型である。一次群は[乗法群のKummer同型](../GCO4/index.md#thm-gco4-kummer) により $\mathbb Q_2^\times/(\mathbb Q_2^\times)^2$（平方類群）である。非零元を $2^j u$（$j$ は整数値の2進付値、$u\in\mathbb Z_2^\times$ は単元）と書く。平方で割ると $j$ は偶奇だけが残り、単元部分は単元の平方で割ればよい。

奇数の平方は法8で1となる。逆に $u\equiv1\bmod8$ の2進単元が平方であることを示そう。

まず $x=1$ は $x^2\equiv u\bmod8$ を満たす。奇数 $x$ が法 $2^k$ ($k\ge3$) で平方根を与えるとする。候補を $x$ と $x+2^{k-1}$ にすると、平方の差は

$$
(x+2^{k-1})^2-x^2
=2^kx+2^{2k-2}\equiv2^k\bmod 2^{k+1}.
$$

ここで $2k-2\ge k+1$ かつ $x$ は奇数である。両候補の平方は法 $2^k$ で $u$ に等しいが、法 $2^{k+1}$ では異なる。よって一方だけが $u$ と一致する。

この選択を繰り返すと各段の根の差は $2^{k-1}$ の倍数であり、奇数列は2進Cauchy列になる。完備性と乗法の連続性により極限は $u$ の平方根である。

従って二つの奇数単元 $u,u'$ が同じ平方類を表すのは $u/u'\equiv1\bmod8$、すなわち $u\equiv u'\bmod8$ のときに限る。単元部分は $1,3,5,7$ の4通りで、付値の偶奇とは独立である。よって一次群の位数は $2\cdot4=8$。

$$
\chi_v(M)=\frac{2\cdot2}{8}=\frac12.
$$
<!-- definition-example-end -->

実素点では高次群が無限に続く場合があるので、大域の定義は全次数の無限積ではなく低次の比に限定する。

$n=|M|$ とし、$|n|_v$ は [数体の大域積公式](../../ANF/ANF19/index.md#thm-anf19-product-formula) で規格化した絶対値とする。実素点なら $n$、複素素点なら $n^2$。有限素点なら剰余体の位数 $q_v$ と整数値の付値 $\operatorname{ord}_v$ を用いて $q_v^{-\operatorname{ord}_v(n)}$ となる。有限素点の整数環を $\mathcal O_v$ と書く。$[\mathcal O_v:n\mathcal O_v]$ はその加法群における部分群の指数、すなわち剰余類の個数である。

低次の三つのコホモロジー群を個別に求めなくても、交互の位数比は係数の位数と不変元から計算できる。次の二つの算術公式を入力とする。

<a id="thm-gco7-euler-formulas"></a>

<!-- formal-statement-start -->
> **定理（Tateの局所・大域Euler特性公式）**
>
> 数体 $F$ と有限連続 $G_F$ 加群 $M$ を取り、$n=|M|$ とする。[S外非分岐Galois群](../GCO6/index.md#def-gco6-s) の仮定を満たす有限集合 $S$ を選ぶ。
>
> 有限素点 $v$ では
$$
\chi_v(M)=[\mathcal O_v:n\mathcal O_v]^{-1}=|n|_v.
$$
> 大域では
$$
\chi_S(M)=\prod_{v\mid\infty}\frac{|H^0(F_v,M)|}{|n|_v}.
$$
<!-- formal-statement-end -->

出典は Milne, [*Arithmetic Duality Theorems*](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf), 第2版 (2006), Chapter I §2 Theorem 2.8 と §5 Theorem 5.1。前者は局所体の標数と位数が互いに素であることを要求し、ここでは標数0である。後者は前講と同じ有限S・有限係数の仮定で使う。この二定理の算術的証明は引用し、その帰結を以下で証明する。

有限素点で一様化元（付値1の元）を $\pi_v$、$k=\operatorname{ord}_v(n)\geq0$ とする。$n$ は $\pi_v^k$ と単元の積なので $n\mathcal O_v=\pi_v^k\mathcal O_v$。各 $j=0,\ldots,k-1$ について乗法写像

$$
\mathcal O_v/\pi_v\mathcal O_v
\longrightarrow \pi_v^j\mathcal O_v/\pi_v^{j+1}\mathcal O_v,
\qquad [x]\longmapsto[\pi_v^j x]
$$

は全射であり、$\pi_v^jx\in\pi_v^{j+1}\mathcal O_v$ なら $x\in\pi_v\mathcal O_v$ なので単射でもある。各段の指数は $q_v$。従って $[\mathcal O_v:n\mathcal O_v]=q_v^k$（$k=0$ なら1）で、逆数は $|n|_v$ と一致する。

S外では $n$ は単元であるから $|n|_v=1$。数体の次数を $d=[F:\mathbb Q]$ とすれば、各有理素数 $p$ の上で $\sum_{v\mid p}e_v f_v=d$（分岐指数 $e_v$ と剰余次数 $f_v$）なので

$$
\prod_{v\mid p}|n|_v=p^{-d\operatorname{ord}_p(n)}.
$$

有限素点の積は $n^{-d}$、無限素点の積は $n^{r_1+2r_2}=n^d$（実素点数 $r_1$、複素素点数 $r_2$）。これは [数体の大域積公式](../../ANF/ANF19/index.md#thm-anf19-product-formula) を $n$ に適用した関係でもある。従って上の大域公式は

$$
\chi_S(M)=
\prod_{v\in S,\ v\text{ finite}}\chi_v(M)
\prod_{v\mid\infty}|H^0(F_v,M)|.
$$

最後の固定元群は修正群ではない点が重要である。

## 5. Greenberg–Wiles公式

両側のSelmer群は個別には難しくても、その位数比には局所条件の大きさと不変元の大きさだけが現れる。

<a id="thm-gco7-wiles"></a>

<!-- formal-statement-start -->
> **定理（Greenberg–WilesのSelmer位数比公式）**
>
> [有限SのPoitou–Tate九項完全列](../GCO6/index.md#thm-gco6-poitou-tate) の仮定の下、任意の有限係数のSelmer構造 $\mathcal L$ に対し
$$
\frac{|H_{\mathcal L}(M)|}{|H_{\mathcal L^\perp}(M^D)|}
=\frac{|H_S^0(M)|}{|H_S^0(M^D)|}
 \prod_{v\in S}\frac{|L_v|}{|H^0(F_v,M)|}.
$$
> 右辺の次数0は全素点で通常の不変元群を用いる。
<!-- formal-statement-end -->

見取り図：局所化の核と像に分解し、像の比は完全ペアリングで消去する。核の比はPoitou–Tate完全列の二次部分で表し、最後にEuler特性を代入する。

<!-- proof-start -->
### 証明

$A,B,U,V,L$ は第2節の記法とし、$K_S^i(N)=\ker\lambda_N^i$（係数 $N$ の次数 $i$ の局所化の核）とし、$K_M=K_S^1(M), K_D=K_S^1(M^D)$ とする。

[局所条件群の核と像](../GCO6/index.md#thm-gco6-selmer-image) により

$$
|H_{\mathcal L}(M)|=|K_M||U\cap L|,\qquad
|H_{\mathcal L^\perp}(M^D)|=|K_D||V\cap L^\perp|.
$$

$V\cap L^\perp=(U+L)^\perp$ であり、[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) によりその位数は $|A|/|U+L|$ である。

加法写像 $U\times L\to U+L$ の核は $(u,-u)$ ($u\in U\cap L$) の組だから

$$
|U\cap L|=\frac{|U||L|}{|U+L|}.
$$

従って二つのSelmer群の位数比は

$$
\frac{|K_M||U||L|}{|K_D||A|}
=\frac{|H_S^1(M)||L|}{|K_D||P_S^1(M)|}.
$$

[有限SのPoitou–Tate九項完全列](../GCO6/index.md#thm-gco6-poitou-tate) の核の双対性から $|K_D|=|K_S^2(M)|$。同じ定理の二次部分は

$$
0\to K_S^2(M)\to H_S^2(M)\to P_S^2(M)
\to H_S^0(M^D)^*\to0.
$$

$T=\operatorname{im}\lambda_M^2$ と置けば、完全性によって $|H_S^2(M)|=|K_S^2(M)||T|$、$|P_S^2(M)|=|T||H_S^0(M^D)^*|$ である。指標群の位数が元の有限群の位数と等しいことを使い、$|T|$ を消去すると

$$
\frac{|H_S^2(M)|}{|K_D|}
=\frac{|P_S^2(M)|}{|H_S^0(M^D)|}.
$$

これを代入し、[有限係数の低次Euler特性](#def-gco7-euler) の定義を用いると

$$
\frac{|H_{\mathcal L}(M)|}{|H_{\mathcal L^\perp}(M^D)|}
=\frac{|H_S^0(M)|}{|H_S^0(M^D)|}
 \frac{1}{\chi_S(M)}
 \frac{|P_S^2(M)|}{|P_S^1(M)|}|L|.
$$

有限素点の二次と一次の位数比は [有限係数の低次Euler特性](#def-gco7-euler) の定義を変形すると $\chi_v(M)/|H^0(F_v,M)|$ である。

実素点では $G_v$ が位数2の巡回群なので[有限加群のHerbrand商は1](../GCO3/index.md#thm-gco3-finite-module) と[巡回群のTateコホモロジーの周期性](../GCO3/index.md#thm-gco3-periodicity) を用いる。

非自明元を $c$、ノルムを $N=1+c$、差を $D=c-1$ とすれば、

$$
\mathcal H_v^2(M)=\ker D/NM,\qquad
\mathcal H_v^1(M)=\ker N/DM.
$$

Herbrand商が1ということはこの二群の位数比が1という意味なので、両者は同じ位数を持つ。

複素素点では両者とも零群で位数1である。

[Tateの局所・大域Euler特性公式](#thm-gco7-euler-formulas) から第4節で得た $\chi_S(M)$ の積表示を分母へ入れると、各有限素点の $\chi_v(M)$ が打ち消される。

各無限素点では $1/|H^0(F_v,M)|$ が残る。実際、有限素点と無限素点の積に分けると

$$
\frac{1}{\chi_S(M)}
\frac{|P_S^2(M)|}{|P_S^1(M)|}
=\frac{\prod_{v\text{ finite},\,v\in S}
 \chi_v(M)/|H^0(F_v,M)|}
 {\prod_{v\text{ finite},\,v\in S}\chi_v(M)
  \prod_{v\mid\infty}|H^0(F_v,M)|}
=\prod_{v\in S}\frac1{|H^0(F_v,M)|}.
$$

最後に $|L|=\prod_v|L_v|$ を代入すると主張の式となる。
<!-- proof-end -->

特に $\mathbb F_p$ 線形の係数と局所条件の場合、位数は $p$ のべきなので底 $p$ の対数を取れば次元差の公式になる。ただし一般の有限加群では位数比を用い、次元は定義しない。

## 6. 実素点を含む算術例

$F=\mathbb Q$、$S=\{2,\infty\}$、$M=\mu_2$ とする。$M^D$ も自明作用の位数2の加群である。有限素点2の条件は全体、実素点の条件は零とする。

[乗法群のKummer同型](../GCO4/index.md#thm-gco4-kummer) によれば大域一次類は平方類である。[第一次のinflation–restriction完全列](../GCO2/index.md#thm-gco2-inflation-restriction) により $H_S^1(M)$ はS外の惰性群で消える指標と同定される。

奇素点 $p$ では非零元を $p^j u$（単元 $u$）と書く。

剰余標数は2でないから、$u$ の剰余類を $\bar u$ とし、有限剰余体拡大で $X^2-\bar u$ の根を取る。$\bar u\ne0$ なので根も非零である。

$X$ に関する導関数 $2X$ が根で非零であることから [単純根のHenselの補題](../../ANF/ANF10/index.md#thm-anf10-hensel-simple) で非分岐拡大へ持ち上げられる。

$j$ が偶数なら $p^{j/2}$ を掛ければ平方根も非分岐拡大に入る。逆に非分岐拡大の付値は整数値のままなので、平方根があれば $j$ は偶数でなければならない。

Kummer類の惰性群への制限が零であることと平方根が非分岐拡大に属することの対応は [非分岐一次コホモロジー](../GCO6/index.md#def-gco6-unramified) の後の議論による。

よってS外で非分岐という条件は奇素数の付値が偶数であることと同値である。素因数分解で平方を除けば代表は $1,-1,2,-2$ の四つ。実素点で平方となるのは正の $1,2$ だけなので元のSelmer群の位数は2である。

双対条件は2で零、実素点で全体である。$\mathbb Q_2$ では $2,-2$ は付値1なので平方でなく、$-1$ は法4で3なので平方でない。従って双対Selmer群は零群で位数1。

一方[Greenberg–WilesのSelmer位数比公式](#thm-gco7-wiles) の右辺は大域不変元の比が1、第4節の平方類計算で2の局所条件の位数が8、不変元が2、実素点では局所条件の位数が1、不変元が2だから

$$
1\cdot\frac82\cdot\frac12=2.
$$

直接計算と一致する。実素点で通常の不変元を修正次数0に機械的に置き換えてよいわけではない。例えば奇数位数の自明作用では修正次数0は零群だが不変元は係数全体である。

楕円曲線についての[IWA18の有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) は、素数 $p$ と整数 $m\geq1$ について、有理点群の商 $E(F)/p^m E(F)$ と Tate–Shafarevich群の $p^m$ 倍で零になる部分 $\operatorname{Sha}(E/F)[p^m]$ を結ぶ。本講の有限性や位数比はその有限係数の範囲の情報であり、$\operatorname{Sha}(E/F)$ 全体の有限性やBSD予想を証明するものではない。

## 7. 演習

### GCO7-A01 条件と双対条件

- Level: A

$A=B=\mathbb F_7^2$ とし、内積を7で割ったペアリングを使う。$L=0\times\mathbb F_7$、$R=A$ の双対条件と $[R:L]$ を求めよ。

<!-- solution-start -->
**詳細解答。** $(0,t)$ とのペアリングは $tb_2/7+\mathbb Z$。$t=1$ を代入すると $b_2=0$ が必要で、これで任意の $t$ について十分。従って $L^\perp=\mathbb F_7\times0$。$R$ の二つの標準基底と直交するには $b_1=b_2=0$ が必要なので $R^\perp=0$。指数は $49/7=7$ である。
<!-- solution-end -->

### GCO7-A02 有限性と核

- Level: A

有限の大域一次群の位数が81、局所化の像の位数が9とする。条件が零の場合と全局所群の場合のSelmer群の位数を求めよ。

<!-- solution-start -->
**詳細解答。** 零条件は局所化の核であり、像への全射の各ファイバーは核の剰余類だから核の位数は $81/9=9$。全局所群を条件とすれば大域一次群の全元が許されるので位数81。双方有限であり、条件を緩めたときの増加は9倍である。
<!-- solution-end -->

### GCO7-A03 局所Euler特性

- Level: A

位数9の係数、有限素点で $|H^0|=1, |H^2|=9$ とする。剰余体の位数3、整数付値 $\operatorname{ord}_v(3)=1$ とする。[Tateの局所・大域Euler特性公式](#thm-gco7-euler-formulas) を使って一次群の位数を求めよ。

<!-- solution-start -->
**詳細解答。** $n=9$ なので $\operatorname{ord}_v(n)=2$、[Tateの局所・大域Euler特性公式](#thm-gco7-euler-formulas) は $\chi_v=3^{-2}=1/9$ を与える。

[有限係数の低次Euler特性](#def-gco7-euler) の定義に代入すると $1\cdot9/|H^1|=1/9$、従って $|H^1|=9\cdot9=81$ である。
<!-- solution-end -->

### GCO7-A04 実素点の不変元

- Level: A

実素点で自明作用の $M=\mathbb Z/3\mathbb Z$ を取り、普通の次数0、修正次数0、一次群の位数を求めよ。零局所条件のGreenberg–Wiles公式の局所因子も求めよ。

<!-- solution-start -->
**詳細解答。** 固定元は全体なので普通の次数0は位数3。実素点のGalois群の非自明元を $c$ とすると、自明作用より $c-1=0$、[有限群加群のノルム](../GCO3/index.md#def-gco3-norm) は $1+c=2$ 倍で法3の全単射である。[無限素点修正局所項](../GCO6/index.md#def-gco6-modified) では修正次数0は $M/2M=0$、[巡回群のTateコホモロジーの周期性](../GCO3/index.md#thm-gco3-periodicity) から一次群も $\ker(2)/(c-1)M=0$。ここで $\ker(2)$ は2倍写像の核である。各位数は1である。[Greenberg–WilesのSelmer位数比公式](#thm-gco7-wiles) は通常の次数0を使うので局所因子は $1/3$ であり、1ではない。
<!-- solution-end -->

### GCO7-B01 障害のない拡大

- Level: B

$A=B=\mathbb F_5^2$ の標準内積ペアリング模型で、大域像 $U=\langle(1,0)\rangle$、$V=U^\perp$、双方の局所化は単射とする。$L=0$、$R=\langle(1,0)\rangle$ の比較完全列の各群の位数と $\beta$ を求めよ。

<!-- solution-start -->
**詳細解答。** $(a,0)$ と $(b_1,b_2)$ の値は $ab_1/5+\mathbb Z$ なので、$a=1$ から $b_1=0$ が必要十分。従って $V=\langle(0,1)\rangle$、$L^\perp=B$、$R^\perp=V$。元の群は $U\cap L=0$ から $U\cap R=U$ へ変わり位数1から5。

双対群は $V\cap B=V$ と $V\cap V=V$ なのでともに位数5。

[Selmer構造の比較完全列](#thm-gco7-comparison) の非端点の位数は順に $1,5,5,5,5$。

$\alpha$ は同型、$\beta((a,0)+L)((0,t))=0$、$\rho$ は恒等写像で完全性を直接確認できる。
<!-- solution-end -->

### GCO7-B02 相対位数から障害を数える

- Level: B

$\mathcal L\leq\mathcal R$ で二つの素点の指数がそれぞれ4と8、他は1とする。元のSelmer群は位数8から32へ増えた。双対群の縮小指数と比較完全列の $\beta$ の像の位数を求めよ。

<!-- solution-start -->
**詳細解答。** 局所商の位数は $4\cdot8=32$、元の群の拡大指数は $32/8=4$。

[Selmer構造の相対位数公式](#thm-gco7-relative) により双対側の縮小指数は $32/4=8$。

[Selmer構造の比較完全列](#thm-gco7-comparison) で $\ker\beta=\operatorname{im}\alpha$ の位数は4なので $\beta$ の像も $32/4=8$。32個の局所商の元のうち4個だけが持ち上がる。
<!-- solution-end -->

### GCO7-B03 大域Euler特性

- Level: B

$F$ が実二次体で自明作用の $M=\mathbb Z/5\mathbb Z$ を取り、$S$ は [S外非分岐Galois群](../GCO6/index.md#def-gco6-s) の仮定を満たすとする。大域Euler特性を求めよ。$H_S^2(M)$ の位数が25なら一次群の位数はいくつか。

<!-- solution-start -->
**詳細解答。** [Tateの局所・大域Euler特性公式](#thm-gco7-euler-formulas) で二つの実素点それぞれの通常の不変元の位数は5、規格化絶対値も5。よって $\chi_S=(5/5)^2=1$。大域の不変元の位数も5なので[有限係数の低次Euler特性](#def-gco7-euler) から $1=5\cdot25/|H_S^1(M)|$、一次群の位数は125となる。二次群の位数は問題の仮定であり、これを実二次体一般に主張しているわけではない。
<!-- solution-end -->

### GCO7-B04 有限係数と全体の有限性

- Level: B

すべての整数 $m\ge1$ について $D[3^m]=\{x\in D:3^mx=0\}$ が有限となる無限可換群 $D$ の例を挙げ、有限係数Selmer群の有限性だけから無限係数の有限性を導けない理由を説明せよ。

<!-- solution-start -->
**詳細解答。** $D=\mathbb Z[1/3]/\mathbb Z$ とする。ここで $\mathbb Z[1/3]=\{a/3^k:a\in\mathbb Z,\ k\geq0\}$ である。$a/3^k+\mathbb Z$ が $3^m$ 倍で零なら $3^m a/3^k$ が整数なので、分母を約分した表示で分母は $3^m$ の約数になる。

従って $D[3^m]=(3^{-m}\mathbb Z)/\mathbb Z$ で位数 $3^m$。

一方 $1/3^m+\mathbb Z$ は位数 $3^m$ を持つため $D$ は無限である。有限係数の各群が有限であっても、位数の一様な制御なしにその合併の有限性を結論できない。
<!-- solution-end -->

### GCO7-C01 実素点の条件を緩める

- Level: C

第6節の $F=\mathbb Q,S=\{2,\infty\},M=\mu_2$ を考える。今度は2の局所条件を零、実素点の条件を零とする構造 $\mathcal L$ から、実素点だけ全体に緩めた $\mathcal R$ へ移る。両側の四つのSelmer群の位数、比較完全列の障害写像の像の位数、および二つの位数比公式を確認せよ。

<!-- solution-start -->
**詳細解答。** 大域平方類は第6節の計算から $1,-1,2,-2$ の四つである。2で平方なのは1だけなので元の両構造はともに零群、位数1。

双対の $\mathcal L^\perp$ は両素点で全体なので位数4。$\mathcal R^\perp$ は2で全体、実素点で零なので正の平方類 $1,2$ が残り位数2。局所商は実素点の一次群全体で、実の平方類は正負の2通りだから位数2である。

[Selmer構造の比較完全列](#thm-gco7-comparison) では $\alpha$ の像は零群で、$\beta$ は単射。従って障害写像の像の位数は2であり、非零局所商の元は大域から持ち上がらない。[Selmer構造の相対位数公式](#thm-gco7-relative) は $1/1\cdot4/2=2$。

[Greenberg–WilesのSelmer位数比公式](#thm-gco7-wiles) では大域比は1、2の通常不変元の位数は2、実素点でも2。

$\mathcal L$ の右辺は $1\cdot(1/2)(1/2)=1/4$、$\mathcal R$ の右辺は $1\cdot(1/2)(2/2)=1/2$ で、直接計算の $1/4,1/2$ と一致する。
<!-- solution-end -->

## 8. 次講への接続

局所条件を変えたときの双対Selmer群との関係を、完全列と位数の双方から把握した。次講では局所条件から得られる有限係数の情報とTate–Shafarevich群のペアリングを区別し、どの有限性・非退化性の条件が必要になるかを考える。
