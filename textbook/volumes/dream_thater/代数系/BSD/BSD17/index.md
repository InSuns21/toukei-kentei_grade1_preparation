# BSD17 Kolyvagin類：補助素数・派生作用素・局所制限

## 1. 一つの点から多数の制約へ

以下、$E/\mathbb Q$ は導手 $N$ の楕円曲線、$\phi:X_0(N)\to E$ は無限遠カスプを原点へ送るモジュラー写像、$K=\mathbb Q(\sqrt d)$ は基本判別式 $d<-4$ の虚二次体で、[Heegner仮定](../BSD13/index.md#def-bsd13-heegner) を満たすとします。

$\mathcal O_K$ を $K$ の整数環とします。判別式の条件から $\mathcal O_K$ の単数は $\pm1$ だけです。

$p$ は奇素数で $p\nmid Nd$ とします。本講の係数 $E[p]$ は代数閉包上で $p$ 倍が原点 $O$ になる [ねじれ点](../../EC/EC4/index.md#def-ec4-torsion) 全体です。

標数0なので [ねじれ点の構造定理](../../EC/EC4/index.md#thm-ec4-torsion-structure) により二次元の $\mathbb F_p$ ベクトル空間です。

体 $F$ の絶対Galois群を $G_F$ とし、$H^1(F,E[p])$ はその [連続一次コホモロジー](../../GCO/GCO1/index.md#def-gco1-cohomology) とします。

[中心導関数によるHeegner点の無限位数判定](../BSD16/index.md#thm-bsd16-nontorsion) は $E(K)$ の階数の下界を与えました。しかし階数の上界には、別の独立な点が存在しないことを調べる必要があります。[楕円曲線の有限係数Selmer群](../../IWA/IWA18/index.md#def-iwa18-elliptic-selmer) は [Kummer写像](../../IWA/IWA18/index.md#def-iwa18-kummer) によって点の群を $p$ 倍の点で割った商 $E(K)/pE(K)$ を含む、局所条件付きの有限係数コホモロジー群です。そこで環類の導手を変えた点から、局所条件を制御できるコホモロジー類を多数作ります。

整数 $k\ge1$ に対して係数を $E[p^k]$ とする版では、少なくとも以下の合同条件を $p^k$ に強める必要があります。

## 2. 補助素数の選択

良還元素数 $\ell$（$\ell\nmid N$）では、還元曲線 $\widetilde E$ の [点数差](../../EC/EC7/index.md#def-ec7-trace) を

$$
a_\ell=\ell+1-\#\widetilde E(\mathbb F_\ell)
$$

と定めます。点数には原点も含めます。また $\ell$ が $K$ で [惰性](../../ANF/ANF4/index.md#def-anf4-splitting-types) であるとは、$\ell\mathcal O_K$ 自身が素イデアルになることです。このとき剰余体は $\mathbb F_{\ell^2}$ です。二つの整数 $\ell+1,a_\ell$ がともに $p$ の倍数であることが、後で群環の計算に効きます。

<a id="def-bsd17-prime"></a>

<!-- formal-statement-start -->
> **定義（Kolyvagin補助素数）**  
> 導手 $N$ の楕円曲線 $E/\mathbb Q$、判別式 $d$ の虚二次体 $K$、奇素数 $p\nmid Nd$ に対し、素数 $\ell$ が $\ell\nmid Ndp$、$K$ で惰性、かつ

$$
p\mid \ell+1,\qquad p\mid a_\ell
$$

> を満たすとき、$\ell$ をKolyvagin補助素数とする。その相異なる有限個の積を $n$ とし、空積 $n=1$ も許す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd17-prime -->
**定義の確認**。導手37の曲線 $E:y^2+y=x^3-x$、$d=-7,p=3,\ell=17$ を取ります。$3\nmid37\cdot7$ です。曲線の導手も確認しておきます。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) では $a_1=a_2=a_6=0,\ a_3=1,\ a_4=-1$ なので

$$
b_2=0,\quad b_4=-2,\quad b_6=1,\quad b_8=-1,
\qquad \Delta=-8(-2)^3-27=37.
$$

[判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion) により37以外では良還元です。37では判別式指数が1で最小です（[許される座標変換](../../EC/EC1/index.md#prop-ec1-admissible-change) で指数が減るなら12以上減るためです）。法37で $x=5+u,\ y=18+v$ と置くと、還元式は

$$
v^2=15u^2+u^3
$$

となります。接錐 $v^2-15u^2$ は代数閉包上で相異なる二直線に分かれるため節点です。[還元型と局所導手指数](../../EC/EC9/index.md#thm-ec9-local-conductor-types) により37の指数は1、他の指数は0で、導手は37です。

[二次体での分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) により、判別式が各奇素数で非零平方かどうかを調べます。

$$
-7\equiv30\equiv17^2\pmod{37}
$$

なので37は分裂し、Heegner仮定を満たします。一方、17における平方剰余は $0,1,2,4,8,9,13,15,16$ で、$-7\equiv10$ は含まれません。従って17は惰性です。$17$ は $37\cdot7\cdot3$ を割りません。

点数を数えるには各 $x\in\mathbb F_{17}$ について平方完成します。

$$
y^2+y=x^3-x
\quad\Longleftrightarrow\quad
(2y+1)^2=1+4(x^3-x).
$$

$2$ が $\mathbb F_{17}$ で可逆なので $y\mapsto2y+1$ は全単射です。右辺が零なら解は1個、非零平方なら2個、非平方なら0個です。例えば $x=2$ なら右辺は $25\equiv8$ で2個、$x=3$ なら $97\equiv12$ で0個です。$x=0,1,\ldots,16$ に対する解の個数は順に

$$
2,2,2,0,0,0,2,2,0,2,1,0,0,2,0,0,2
$$

です。2個の解を持つ $x$ が8個、1個の解を持つ $x$ が1個なので、無限遠点を足して

$$
\#\widetilde E(\mathbb F_{17})=2\cdot8+1+1=18,
\qquad a_{17}=18-18=0.
$$

$3\mid0$ と $3\mid18$ がともに成立し、補助素数の全条件を満たします。この例は補助素数の条件の確認であり、後述の大域的な固定点消滅条件まで保証するものではありません。
<!-- definition-example-end -->

[良還元Frobenius行列の特性多項式](../BSD8/index.md#thm-bsd8-frobenius-matrix) によると、$E[p]$ 上の算術的Frobenius $F_\ell$ の特性多項式は次の多項式を $p$ で還元したものです。

$$
X^2-a_\ell X+\ell
$$

BSD8では剰余標数と係数素数をそれぞれ $p,\ell$ と書いていましたが、本講では逆に $\ell,p$ と書きます。良還元かつ $\ell\ne p$ なので上の公式が適用でき、補助素数の合同条件を代入すると

$$
\chi_{F_\ell}(X)=X^2-1.
$$

ここで $F_\ell$ は二次元空間 $E[p]$ 上の線形自己写像です。[Cayley–Hamilton の定理](../../../基礎科目/LA/LA4/index.md#thm-la4-cayley-hamilton) をこの写像に適用すると $F_\ell^2-1=0$、すなわち $F_\ell^2=1$ です。右辺の $1$ は恒等写像です。$p$ は奇数なので固有値 $1,-1$ は異なり、それぞれ一次元の固有空間があります。

惰性素数上の $K$ の剰余体は $\mathbb F_{\ell^2}$ なので、その算術的Frobeniusは $F_\ell^2$。

従って $E[p]$ は $K$ の $\ell$ 上の完備化で自明なGalois加群になります。ここでは良還元・$\ell\ne p$ による[非分岐性](../BSD8/index.md#thm-bsd8-good-unramified) も使っています。

## 3. 環類体と点のトレース

$\mathcal O_n=\mathbb Z+n\mathcal O_K$ の [環類体](../BSD13/index.md#def-bsd13-ring-class-field) を $H_n$ と書き、$H_1$ は最大整環の環類体とします。$G_n=\operatorname{Gal}(H_n/K)$、$\Gamma_n=\operatorname{Gal}(H_n/H_1)$。互いに素な導手の局所因子を分離すると

$$
\Gamma_n\simeq\prod_{\ell\mid n}\Gamma_\ell,\qquad
\Gamma_\ell\simeq\mathbb F_{\ell^2}^{\times}/\mathbb F_\ell^\times
$$

となります。理由は [環類体のArtin対応](../BSD13/index.md#thm-bsd13-ring-class) によって $G_n\to G_1$ の制限写像の核 $\Gamma_n$ が

$$
(\mathcal O_K/n\mathcal O_K)^\times/(\mathbb Z/n\mathbb Z)^\times
$$

となり（単数 $\pm1$ は分母に既に入る）、中国剰余定理で素数ごとに分かれるからです。有限体の乗法群は巡回群で、商の位数は $(\ell^2-1)/(\ell-1)=\ell+1$。

各因子 $\Gamma_\ell=\operatorname{Gal}(H_\ell/H_1)$ を、他の素数成分がすべて単位元である部分群と同一視します。導手 $m$ が $n$ を割るときは環類体の単数部分群が大きくなるので $H_m\subseteq H_n$ となります。

[CM相互法則](../BSD13/index.md#thm-bsd13-reciprocity) で得る導手 $n$ のCM点のモジュラー写像による像を $y_n\in E(H_n)$ とします。各導手で向きを整合的に選びます。

$n=m\ell$、$\ell\nmid m$ なら $H_n/H_m$ の群は $\Gamma_\ell$。点は群法で加え、[楕円曲線点のトレース](../BSD14/index.md#def-bsd14-point-trace) を取ります。ここで必要な算術的入力は次の関係です。

<a id="thm-bsd17-norm"></a>

<!-- formal-statement-start -->
> **定理（Heegner点の導手間トレース関係：引用）**  
> 上記のHeegner仮定、単数条件、平方自由導手 $n=m\ell$（$m$ は補助素数の積または $1$、$\ell$ は $m$ を割らない補助素数）の下で、整合的に選んだ点 $y_n,y_m$ は

$$
\operatorname{Tr}_{H_n/H_m} y_n=a_\ell y_m
$$

> を満たす。
<!-- formal-statement-end -->

Gross [1] Proposition 3.7 のノルム関係を使います。Hecke対応（ここでは $\mathcal T_\ell$ と書く）は、モジュラー曲線上の点に次数 $\ell$ の巡回同種写像の行き先を足した因子を対応させます。$\ell$ が惰性で $\ell\nmid mN$ なら、その $\ell+1$ 個の行き先は導手 $m\ell$ の点のGalois共役です。

導手 $c$ のCM点を $x_c$、像を $y_c=\phi(x_c)$ と書くと、因子の等式は

$$
\mathcal T_\ell(x_m)=\sum_{\sigma\in\Gamma_\ell}\sigma x_n
$$

です。$\phi$ で因子の各点の像を群法で足すとHecke対応は $a_\ell$ 倍に対応します。従って

$$
\sum_{\sigma\in\Gamma_\ell}\sigma y_n=a_\ell y_m.
$$

このCM点の対応とHecke作用の両立は引用定理の算術的入力です。次節の群環の $T_\ell$ はHecke対応 $\mathcal T_\ell$ とは別の作用素です。

同じ命題は $\ell$ 上で $y_n$ の還元が $y_m$ の $\ell$ 乗Frobeniusによる像となる合同関係も与えます。本講の降下にはまずトレース関係だけを使います。

## 4. 群環の派生作用素

整数係数のGalois作用を形式的に加えたものを整数群環 $\mathbb Z[G_n]$ とし、積は群元の合成を分配して計算します。例えば $(2\sigma+\tau)P=2\sigma P+\tau P$ と作用させます。単位元 $1$ は恒等作用です。各巡回因子の生成元 $\sigma_\ell$ を一つずつ固定します。全共役を足すと固定点になりますが、その代わりに重みを付けた和を使うと、$p$ 倍を無視したときだけ固定される点を構成できます。

<a id="def-bsd17-derivative"></a>

<!-- formal-statement-start -->
> **定義（Kolyvagin派生作用素）**  
> 位数 $q=\ell+1$ の巡回群 $\Gamma_\ell=\langle\sigma_\ell\rangle$ に対し、整数群環の元

$$
T_\ell=\sum_{i=0}^{q-1}\sigma_\ell^i,\qquad
D_\ell=\sum_{i=1}^{q-1}i\sigma_\ell^i
$$

> をそれぞれトレース作用素、派生作用素とする。$D_n=\prod_{\ell\mid n}D_\ell$ とし、$D_1=1$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd17-derivative -->
**定義の確認**。$q=6$ の巡回群を取ると $\sigma^6=1$ で、$T=1+\sigma+\cdots+\sigma^5$、$D=\sigma+2\sigma^2+3\sigma^3+4\sigma^4+5\sigma^5$。整数の自由加群 $\mathbb Z^6$ の基底を $e_0,\ldots,e_5$ とし、$\sigma e_j=e_{j+1\bmod6}$ と定めると、$\sigma^6$ が恒等作用で、それより小さな正のべきは $e_0$ を固定しないため位数はちょうど6です。$\sigma^i e_0=e_i$（$0\le i<6$）なので、定義の係数を掛ければ

$$
Te_0=\sum_{i=0}^{5}e_i,\qquad
De_0=\sum_{i=1}^{5}i e_i.
$$

前者は等しい重み、後者は添字に応じた重みを付けた和です。$D$ の係数は整数であり、作用先の点や加群に実際に適用できます。
<!-- definition-example-end -->

<a id="thm-bsd17-identity"></a>

<!-- formal-statement-start -->
> **定理（派生作用素の恒等式）**  
> 位数 $q$ の巡回群の上記の作用素について

$$
(\sigma_\ell-1)D_\ell=q-T_\ell
$$

> が整数群環で成立する。
<!-- formal-statement-end -->

### 証明の見取り図

添字を1ずらすと、最後の $\sigma_\ell^q$ が単位元に戻ります。他の係数は1ずつ減ります。

<!-- proof-start -->
### 証明

$\sigma=\sigma_\ell$ と略記し、$\sigma^q=1$ を使います。

$$
\begin{aligned}
\sigma D_\ell&=\sum_{j=2}^{q}(j-1)\sigma^j\\
&=(q-1)1+\sum_{j=2}^{q-1}(j-1)\sigma^j,\\
D_\ell&=\sigma+\sum_{j=2}^{q-1}j\sigma^j.
\end{aligned}
$$

差を取ると定数係数は $q-1$、$\sigma^j$ の係数は $-1$（$1\le j\le q-1$）。

$$
(\sigma-1)D_\ell=(q-1)-\sum_{j=1}^{q-1}\sigma^j=q-T_\ell.
$$
<!-- proof-end -->

$q=6$ の例では $\sigma D-D=5-\sigma-\sigma^2-\sigma^3-\sigma^4-\sigma^5$。$p=3$ なら $q=0\bmod p$ ですが、$T_\ell$ が零作用素になるとは限りません。ここに算術的なトレース関係が必要になります。

## 5. 派生点を固定させる

$E(H_n)/pE(H_n)$ では、二点の差が $p$ 倍の点であれば同一視し、点 $P$ の剰余類を $[P]$ と書きます。Galois作用は $p$ 倍と可換なので、この商にも作用します。$S_n$ を $G_n/\Gamma_n$ の剰余類代表の集合とし、$J_n=\sum_{s\in S_n}s$ とします。一般に $S_n$ は部分群である必要はありません。$D_n y_n$ はまず $\Gamma_n$ の作用で固定される剰余類に変わり、その後 $J_n$ で全体の作用を吸収します。

<a id="thm-bsd17-invariance"></a>

<!-- formal-statement-start -->
> **定理（派生点の剰余類の不変性）**  
> 第1〜3節の仮定とHeegner点の導手間トレース関係の下で、派生点を

$$
P_n=J_nD_n y_n
$$

> と置く。このとき剰余類

$$
[P_n]\in E(H_n)/pE(H_n)
$$

> は $G_n$ によって固定され、剰余類代表集合 $S_n$ の選択に依存しない。
> また $n=1$ のとき

$$
P_1=\operatorname{Tr}_{H_1/K}y_1
$$

> である。
<!-- formal-statement-end -->

### 証明の見取り図

各補助素数の生成元について [派生作用素の恒等式](#thm-bsd17-identity) と [導手間トレース関係](#thm-bsd17-norm) を適用し、$\ell+1$ と $a_\ell$ の両方が $p$ の倍数であることを使います。

<!-- proof-start -->
### 証明

$\ell\mid n$ とし $m=n/\ell$。$G_n$ は可換であるから全作用素が可換です。$D_n=D_mD_\ell$ であり、$D_m$ は $H_n$ 上の群環の元として作用します。$y_m$ に作用させる場合は $H_m$ への制限を通じて同じ作用になります。[派生作用素の恒等式](#thm-bsd17-identity) と[トレース関係](#thm-bsd17-norm) より

$$
\begin{aligned}
(\sigma_\ell-1)D_n y_n
&=D_m((\ell+1)-T_\ell)y_n\\
&=(\ell+1)D_m y_n-a_\ell D_m y_m\\
&=p\left(\frac{\ell+1}{p}D_m y_n-\frac{a_\ell}{p}D_m y_m\right).
\end{aligned}
$$

括弧内は $E(H_n)$ の点です。よって $x=[D_n y_n]$ は各 $\sigma_\ell$ に固定されます。これらが $\Gamma_n$ を生成するので $x$ は $\Gamma_n$ 不変です。

任意の $g\in G_n$ に対し、$gs=s'h_s$ と書きます。ここで $s'$ は $gs$ の剰余類代表、$h_s\in\Gamma_n$。$s\mapsto s'$ は代表集合の置換であり、$h_s x=x$ なので

$$
g[P_n]=\sum_{s\in S_n}gsx=\sum_{s'\in S_n}s'x=[P_n].
$$

別の代表 $s h$ に替えても $shx=sx$ です。最後に $n=1$ なら $\Gamma_1$ は自明、$D_1=1$、$S_1=G_1$。従って [点のトレース](../BSD14/index.md#def-bsd14-point-trace) となります。
<!-- proof-end -->

ここで固定されたのは点そのものではなく $p$ 倍の点を同一視した剰余類です。すなわち各 $g\in G_n$ について $gP_n-P_n\in pE(H_n)$ ですが、$gP_n=P_n$ とは限りません。固定された剰余類が必ず $E(K)/pE(K)$ から来るわけではありません。これを扱うためにコホモロジーへ移ります。

## 6. Kummer写像と大域的な降下

$E(H_n)[p]=0$ を追加仮定とします。これは $H_n$ 上に原点以外の $p$ 倍で消える点が存在しないという大域的な条件で、補助素数の合同条件だけからは出ません。$p$ による割り算のずれを記録する [楕円曲線のKummer写像](../../IWA/IWA18/index.md#def-iwa18-kummer) を $\delta_F$ と書きます。

体 $F$ 上の点 $P$ に対し、代数閉包上で $pQ=P$ を満たす点 $Q$ を選ぶと

$$
\delta_F([P])=[g\mapsto gQ-Q],\qquad g\in G_F.
$$

右辺の角括弧は余サイクルのコホモロジー類です。$p(gQ-Q)=gP-P=O$ なので値は $E[p]$ に入ります。拡大 $H_n/K$ に対する [制限写像](../../GCO/GCO1/index.md#thm-gco1-restriction) を $\operatorname{res}_{H_n/K}$ と書きます。これは余サイクルの引数を $G_{H_n}\subseteq G_K$ に制限する写像です。

<a id="def-bsd17-class"></a>

<!-- formal-statement-start -->
> **定義（Kolyvagin類）**  
> 第5節の仮定に加えて $E(H_n)[p]=0$ とする。$\operatorname{res}_{H_n/K}$ による像が $\delta_{H_n}([P_n])$ となる一意の類

$$
\kappa_n\in H^1(K,E[p])
$$

> をKolyvagin類とする。
<!-- formal-statement-end -->

存在と一意性は次の定理で確認します。

<a id="thm-bsd17-descent"></a>

<!-- formal-statement-start -->
> **定理（Kolyvagin類の降下）**  
> 第5節の仮定と $E(H_n)[p]=0$ の下で上の類は存在し一意である。代表集合 $S_n$ を変えても同じ類であり、$n=1$ なら $\kappa_1=\delta_K([P_1])$ である。
<!-- formal-statement-end -->

### 証明の見取り図

不変な剰余類をKummer写像で不変なコホモロジー類へ送り、[Hochschild–Serre五項完全列](../../GCO/GCO2/index.md#thm-gco2-five-term) と固定係数加群の消滅によって制限写像を同型にします。

<!-- proof-start -->
### 証明

$pQ=P_n$ とし、$c(h)=hQ-Q$（$h\in G_{H_n}$）と書きます。$g\in G_n$ の $G_K$ への持ち上げを $\tilde g$ とすれば、[余サイクルへの共役作用](../../GCO/GCO2/index.md#def-gco2-conjugation) によって

$$
\begin{aligned}
(\tilde g\cdot c)(h)
&=\tilde g\,c(\tilde g^{-1}h\tilde g)\\
&=\tilde g(\tilde g^{-1}h\tilde g Q-Q)\\
&=h\tilde gQ-\tilde gQ.
\end{aligned}
$$

$p\tilde gQ=\tilde gP_n$ なので、これは $\tilde g P_n$ のKummer類を表します。共役作用はコホモロジー類の上で $G_n$ の作用を定めます。

従って [派生点の剰余類の不変性](#thm-bsd17-invariance) から $\delta_{H_n}([P_n])$ も不変です。

[Hochschild–Serre五項完全列](../../GCO/GCO2/index.md#thm-gco2-five-term) の前半に $M=E[p]$、$G=\operatorname{Gal}(\overline K/K)$、核 $\operatorname{Gal}(\overline K/H_n)$ を入れると

$$
\begin{aligned}
0\to H^1(G_n,E(H_n)[p])
&\to H^1(K,E[p])\\
&\to H^1(H_n,E[p])^{G_n}\\
&\to H^2(G_n,E(H_n)[p])
\end{aligned}
$$

を得ます。両端の係数加群は仮定により零なので、両端のコホモロジー群も零。中央の制限は同型です。不変Kummer類は一意に持ち上がります。代表集合を変えても制限先が同じなので一意性から元も同じです。

$n=1$ では $P_1\in E(K)$。同じ $p$ 分点を使えば $\delta_K([P_1])$ の制限は $\delta_{H_1}([P_1])$ と一致します。一意性から $\kappa_1=\delta_K([P_1])$。
<!-- proof-end -->

<!-- definition-example-start: def-bsd17-class -->
**定義の確認**。

例えば $n=1$ で $E(H_1)[p]=0$ とし、$P_1=pR$ ($R\in E(K)$) の場合、$Q=R$ と選ぶと全ての $g$ について $gQ-Q=0$。

制限先が零で、同型による逆像は一意に零です。逆に $P_1\notin pE(K)$ なら [Kummer完全列](../../IWA/IWA18/index.md#thm-iwa18-kummer-exact) の単射性から $\kappa_1\ne0$。無限位数でも $p$ で割り切れる場合はあるため、無限位数性と有限係数での非零性は別々に判定します。
<!-- definition-example-end -->

## 7. 局所制限：通常の素点と補助素点

各有限素点 $v$ について完備化 $K_v$ を取り、$\operatorname{loc}_v$ を大域コホモロジー類の局所体への制限とします。通常の [Selmer条件](../../IWA/IWA18/index.md#def-iwa18-elliptic-selmer) は局所Kummer写像の像です。良還元かつ剰余標数が $p$ と異なる場合、還元の核では $p$ 倍写像が可逆です。

局所体を $F$、その整数環・極大イデアル・剰余体を $\mathcal O_F,\mathfrak m_F,k_F$ と書きます。還元写像は群準同型であり、滑らかさとHenselの補題によって剰余体上の任意の点が持ち上がります。還元の核は原点に還元する点全体です。原点近傍の形式パラメータ $t$（Weierstrass座標では $-x/y$）はこの核を $\mathfrak m_F$ 上の形式群で表します。

$$
t([p]P)=p\,t(P)+\text{次数2以上の整数環係数の項}.
$$

右辺を $f(t)$ と書きます。形式群の群法の一次部分は二変数の和なので、$p$ 倍の一次係数は $p$ です。任意の目標値 $u\in\mathfrak m_F$ に対し $f(t)-u=0$ を解きます。$t=0$ は剰余体上の解で、$t$ に関する形式微分 $f'(0)=p$ は単元です。

[単純根のHenselの補題](../../ANF/ANF10/index.md#thm-anf10-hensel-simple) と同じ一桁補正を、完備な局所整数環の収束する級数に用います。$\pi$ を一様化元、$t_j$ を法 $\pi^j$ での解とすると

$$
f(t_j+\pi^j a)-u
\equiv f(t_j)-u+\pi^j a f'(t_j)
\pmod{\pi^{j+1}}.
$$

$f'(t_j)\equiv p\pmod\pi$ は可逆なので、剰余体で $a$ を一意に選べます。$t_1=0$ からこの操作を繰り返し、完備性により極限を取れば $f(t)=u$ を満たす一意の $t\in\mathfrak m_F$ が得られます。従って核の任意の点は核の中で一意に $p$ で割れます。

補助素点では、環類体の局所拡大に制限すると消える類を集めます。これが次の横断局所条件です。

<a id="def-bsd17-local"></a>

<!-- formal-statement-start -->
> **定義（補助素点の横断局所条件）**  
> $\ell\mid n$ を補助素数、$v=\ell\mathcal O_K$、$w$ を $H_n$ の $v$ 上の素点、$H_{n,w}$ をその完備化とする。矢印を局所拡大への制限写像として、横断局所条件を

$$
H^1_{\mathrm{tr}}(K_v,E[p])
=\ker\bigl(H^1(K_v,E[p])\to H^1(H_{n,w},E[p])\bigr)
$$

> とする。
<!-- formal-statement-end -->

ここで $v$ は $\ell\nmid m=n/\ell$ のとき $H_m/K$ で完全分裂します。

[環類体のArtin対応](../BSD13/index.md#thm-bsd13-ring-class) により、環類体での完全分裂はArtin像が自明であることと同値です。

[環類体の定義](../BSD13/index.md#def-bsd13-ring-class-field) に現れる局所単数部分群を調べます。$\ell\mathcal O_K$ は導手 $m$ と互いに素な主イデアルで、生成元 $\ell$ は導手を割る各素数で有理整数の単数です。従ってそのイデールを大域元 $\ell$ で割ったものは各局所orderの単数部分群に属し、Artin像が自明になります。

$H_n/H_m$ の $\ell$ 上の局所拡大では、局所Artin写像が単数群を慣性群（剰余体への作用が恒等である元の群）へ送ります。環類体を定義する単数部分群との商は、$\mathcal O_{K_v}^\times/(\mathbb Z_\ell+\ell\mathcal O_{K_v})^\times$ です。還元の核 $1+\ell\mathcal O_{K_v}$ は分母に含まれ、分母の剰余像は $\mathbb F_\ell^\times$ です。従って単数因子

$$
\mathbb F_{\ell^2}^{\times}/\mathbb F_\ell^\times
$$

が慣性群そのものになるため、次数 $\ell+1$ の完全分岐拡大です。さらに $H_n=H_mH_\ell$ です。

実際、$\Gamma_n$ 内で $H_m,H_\ell$ を固定する部分群はそれぞれ $\Gamma_\ell,\prod_{r\mid m}\Gamma_r$ で、共通部分は自明です。

$H_m$ の完備化は $K_v$ 自身なので $H_{n,w}/K_v$ は導手の他の素数に依存せず、$H_\ell$ の完備化で表せます。

<!-- definition-example-start: def-bsd17-local -->
**定義の確認**。この拡大の群は位数 $q=\ell+1$ の巡回群。第2節により係数 $M=E[p]$ 上の局所Galois作用は自明です。

[膨張制限完全列](../../GCO/GCO2/index.md#thm-gco2-inflation-restriction) によりこの核は $\operatorname{Hom}(\mathbb Z/q\mathbb Z,M)$ と同型です。自明作用では余サイクル条件が加法的な準同型条件となり、余境界は零です。

生成元を $t\in M$ に送る準同型は

$$
j\bmod q\longmapsto jt
$$

で与えられます。代表を $j+q$ に変えても値が変わらない条件が $qt=0$ です。

$p\mid q$ と $pt=0$ により常に成立し、生成元への値で一意です。例えば $\ell=17,p=3$ では $q=18$ で $M\simeq(\mathbb Z/3\mathbb Z)^2$、核には9個の元があります。
<!-- definition-example-end -->

<a id="thm-bsd17-local"></a>

<!-- formal-statement-start -->
> **定理（Kolyvagin類の局所制限）**  
> 第6節の降下の仮定の下で次が成立する。$v\mid npN$ は $v$ の下の有理素数が $npN$ を割ることを表す。
>
> 1. $v\nmid npN$ の有限素点では $\operatorname{loc}_v\kappa_n$ は非分岐で、局所Kummer像に属する。
> 2. $\ell\mid n$ の素点 $v$ では $\operatorname{loc}_v\kappa_n$ は横断局所条件に属する。
> 3. $K$ の無限素点では $\operatorname{loc}_v\kappa_n=0$。
<!-- formal-statement-end -->

### 証明の見取り図

良還元素点では還元の核の $p$ 可除性を使います。通常の素点では環類体が非分岐なので慣性群を変えずに制限を調べられます。補助素点では派生作用素の係数和そのものが $p$ の倍数です。

<!-- proof-start -->
### 証明

(1) $F=K_v,L=H_{n,w}$ と置きます（$w$ は $v$ の上の素点です）。$v\nmid n$ では [環類体の定義](../BSD13/index.md#def-bsd13-ring-class-field) の局所単数条件が最大整環のものに一致し、$L/F$ は非分岐です。従って最大非分岐拡大は共通、慣性群 $I_L=I_F$ です。

良還元で剰余標数と $p$ が異なる局所体 $L$ では、任意の $P\in E(L)$ の $p$ 分点を有限非分岐拡大で取れます。実際、剰余体の代数閉包上で $p$ 分点を選ぶと、それはある有限剰余体拡大上にあります。対応する有限非分岐拡大へその点を持ち上げて $Q_0$ とすれば、$P-pQ_0$ は還元の核に入ります。先ほど示した核の可除性により $P-pQ_0=pQ_1$ と書けるので、$P=p(Q_0+Q_1)$ です。

この議論を $P=P_n$ に適用します。

従って $\delta_L([P_n])$ の慣性群への制限は零です。$\kappa_n$ の $L$ への制限はこの類なので $I_F$ への制限も零です。

局所Kummer像が非分岐部分群と一致することを確認します。[良還元における非分岐性](../BSD8/index.md#thm-bsd8-good-unramified) により $I_F$ は $M=E[p]$ に自明に作用します。

[膨張制限完全列](../../GCO/GCO2/index.md#thm-gco2-inflation-restriction) から非分岐部分（[非分岐一次コホモロジー](../../GCO/GCO6/index.md#def-gco6-unramified)）は $H^1(\widehat{\mathbb Z},M)$。算術的Frobenius $F_v$ への余サイクルの値を取ると

$$
H^1(\widehat{\mathbb Z},M)\simeq M/(F_v-1)M
$$

となります。

実際、Frobeniusへの値を $z$ とすると余サイクル条件から正整数 $j$ について

$$
c(F_v^j)=\sum_{i=0}^{j-1}F_v^i z.
$$

$F_v$ の $M$ 上の作用の有限位数を $h$ とすれば

$$
c(F_v^{hp})=p\sum_{i=0}^{h-1}F_v^i z=0.
$$

$F_v^{hp}$ の作用も恒等なので、この公式は位数 $hp$ の巡回商上で余サイクルを定めます。これを引き戻せば連続で、任意の $z\in M$ を実現できます。一方、余境界のFrobeniusへの値は $(F_v-1)m$（$m\in M$）です。これが上の商による同型を与えます。

有限群上の自己準同型 $F_v-1$ に対し、余核と核の位数は等しく、非分岐部分の位数は $\#M^{F_v}$。

還元は全射で、還元の核は $p$ 可除です。もし $\bar P=p\bar R$ なら $\bar R$ を $R\in E(F)$ に持ち上げると $P-pR$ は核に入ります。核の中で $P-pR=pS$ と書けるため $P=p(R+S)$ です。従って還元は $p$ 倍で割った商でも全単射となり

$$
E(F)/pE(F)\simeq\widetilde E(k_v)/p\widetilde E(k_v).
$$

有限群上での $p$ 倍写像の核と余核は同じ位数です。また [良還元における非分岐性](../BSD8/index.md#thm-bsd8-good-unramified) を $v$ の局所体へ制限して用いると、$p$ ねじれの還元はFrobenius作用と両立する同型です。従って

$$
\#(\widetilde E(k_v)/p\widetilde E(k_v))
=\#\widetilde E(k_v)[p]=\#M^{F_v}.
$$

上の $p$ 分点の構成は $L=F$ に対しても使えるので、任意の $E(F)$ の点のKummer類が非分岐です。[Kummer完全列](../../IWA/IWA18/index.md#thm-iwa18-kummer-exact) による単射の像は非分岐部分に含まれ、位数が一致したので等しいです。

(2) $v=\ell\mathcal O_K$、$L=H_{n,w}$、$q=\ell+1$、$m=n/\ell$ と置きます。$\Gamma_\ell$ は $w$ における慣性群なので、任意の点 $R$ の還元について $\overline{\sigma_\ell^iR}=\bar R$。群法と還元が可換であり、$G_n$ が可換であることから $P_n=D_\ell R$、$R=J_nD_m y_n$ と書けます。従って

$$
\bar P_n=\sum_{i=1}^{q-1}i\bar R
=\frac{q(q-1)}2\bar R.
$$

$p\mid q$ かつ $p$ は奇数なので $q(q-1)/2$ は整数として $p$ で割れます。

滑らかな還元写像で $\bar R$ を持ち上げる必要すらなく、点

$$
P_n-p\frac{q(q-1)}{2p}R
$$

が還元の核に入ります。$\ell\ne p$ で良還元なので、核の点 $S$ を使いこの差を $pS$ と書けます。従って

$$
P_n=p\left(\frac{q(q-1)}{2p}R+S\right)
$$

となり $P_n\in pE(L)$。局所Kummer類は零です。

従って $\operatorname{loc}_v\kappa_n$ の $L$ への制限は零であり、[横断局所条件](#def-bsd17-local) に属します。

(3) $K$ は虚二次体なので完備化は $\mathbb C$。絶対Galois群は自明で、その一次コホモロジーは零です。
<!-- proof-end -->

$v\mid pN$ では上の証明の $p$ 倍写像のエタール性または良還元性が使えません。この場合の局所Kummer条件は別途確認します。例えば悪還元素点ではNéron成分群の $p$ 部分が障害となり得ます。$v\mid p$ では形式群上の微分係数 $p$ が単元でなく、Henselによる割り算の論証は適用できません。これらを含む一般のKolyvaginの局所定理および階数制御はBSD18で扱います。

また横断条件に属することだけでは $\kappa_n$ の非零性や、隣接する $\kappa_m$ との比較関係までは分かりません。

## 8. 演習

<a id="bsd17-a1"></a>
### BSD17-A1. 補助素数の合同条件
- Level: A

模型として $p=5,\ell=19,a_\ell=-5$ とする。良還元、惰性、除外素数でないと仮定して、補助素数か判定し、Frobeniusの特性多項式を還元せよ。

<!-- solution-start -->
### 詳細解答

[補助素数の定義](#def-bsd17-prime) の二つの合同は

$$
19+1=5\cdot4,\qquad -5=5(-1)
$$

なので成立する。他の条件は問題の仮定である。[Frobenius行列の特性多項式](../BSD8/index.md#thm-bsd8-frobenius-matrix) を係数5で還元すると

$$
X^2+5X+19\equiv X^2-1\pmod5.
$$

[Cayley–Hamilton の定理](../../../基礎科目/LA/LA4/index.md#thm-la4-cayley-hamilton) により $F_{19}^2-1=0$。数値は条件の模型である。
<!-- solution-end -->

<a id="bsd17-a2"></a>
### BSD17-A2. 位数4の群環
- Level: A

$\sigma^4=1$ とする。$D=\sigma+2\sigma^2+3\sigma^3$ に対し $(\sigma-1)D$ を計算せよ。

<!-- solution-start -->
### 詳細解答

$\sigma D=\sigma^2+2\sigma^3+3$ なので

$$
\sigma D-D=3-\sigma-\sigma^2-\sigma^3
=4-(1+\sigma+\sigma^2+\sigma^3).
$$

これは [派生作用素の恒等式](#thm-bsd17-identity) の $q=4$ の場合である。
<!-- solution-end -->

<a id="bsd17-a3"></a>
### BSD17-A3. トレース関係の代入
- Level: A

$q=18,a_\ell=-6,p=3$ の模型で $T_\ell y_n=-6y_m$ とする。$(\sigma_\ell-1)D_\ell y_n$ を3倍の点として書け。

<!-- solution-start -->
### 詳細解答

[恒等式](#thm-bsd17-identity) に指定の [トレース関係](#thm-bsd17-norm) を代入する。

$$
\begin{aligned}
(\sigma_\ell-1)D_\ell y_n
&=18y_n-T_\ell y_n\\
&=18y_n+6y_m\\
&=3(6y_n+2y_m).
\end{aligned}
$$

従って剰余類は $\sigma_\ell$ に固定される。符号が正に変わるのは $a_\ell=-6$ を引いたためである。
<!-- solution-end -->

<a id="bsd17-a4"></a>
### BSD17-A4. 横断局所条件の位数
- Level: A

$p=5,q=20,M=(\mathbb Z/5\mathbb Z)^2$ とする。自明作用の下で $\operatorname{Hom}(\mathbb Z/q\mathbb Z,M)$ の位数を求めよ。

<!-- solution-start -->
### 詳細解答

準同型は $1$ の像 $t$ で決まり、条件は $20t=0$。任意の $t$ は $5t=0$ なので条件を満たす。

従って $t$ は $5^2=25$ 通りである。[横断局所条件の定義](#def-bsd17-local) の局所群の計算に対応する。
<!-- solution-end -->

<a id="bsd17-b1"></a>
### BSD17-B1. 二つの導手因子
- Level: B

$n=\ell_1\ell_2$ とし $p=3,q_1=\ell_1+1=6,q_2=\ell_2+1=18,a_{\ell_1}=3,a_{\ell_2}=-6$ を模型として与える。$D_n y_n$ の二つの生成元による差を計算せよ。

<!-- solution-start -->
### 詳細解答

$\sigma_i=\sigma_{\ell_i}$、$D^{(i)}=D_{\ell_i}$ と略記する（本文の空積 $D_1$ と区別する）。[恒等式](#thm-bsd17-identity) と[導手間トレース関係](#thm-bsd17-norm) により

$$
\begin{aligned}
(\sigma_1-1)D^{(1)}D^{(2)} y_n
&=6D^{(2)} y_n-3D^{(2)} y_{\ell_2}\\
&=3(2D^{(2)} y_n-D^{(2)} y_{\ell_2}),\\
(\sigma_2-1)D^{(1)}D^{(2)} y_n
&=18D^{(1)} y_n+6D^{(1)} y_{\ell_1}\\
&=3(6D^{(1)} y_n+2D^{(1)} y_{\ell_1}).
\end{aligned}
$$

両方が3倍なので、積の群の任意の元が剰余類を固定する。
<!-- solution-end -->

<a id="bsd17-b2"></a>
### BSD17-B2. 固定係数を消せない場合
- Level: B

位数 $p$ の巡回群 $C_p$ が $M=\mathbb F_p$ に自明に作用する。$H^1(C_p,M)$ を計算し、固定係数加群の消滅を仮定しない降下で一意性が自明でない理由を述べよ。

<!-- solution-start -->
### 詳細解答

[連続群コホモロジーの定義](../../GCO/GCO1/index.md#def-gco1-cohomology) で自明作用を代入すると、余サイクル条件は $f(gh)=f(g)+f(h)$。余境界 $gm-m$ は常に零である。従って $H^1(C_p,M)=\operatorname{Hom}(C_p,M)$。

生成元への像 $t$ は $pt=0$ を満たせばよく全ての $t\in\mathbb F_p$ が可能なので、群は $\mathbb F_p$ と同型である。[膨張制限完全列](../../GCO/GCO2/index.md#thm-gco2-inflation-restriction) ではこの群が制限写像の核として現れ得る。そのとき制限像が同じでも元が一意とは言えない。
<!-- solution-end -->

<a id="bsd17-b3"></a>
### BSD17-B3. 局所条件の例外を特定する
- Level: B

$p=3,N=37,n=17$ の場合、剰余標数が2,3,17,37である素点を分類せよ。本講の局所定理のどの証明が使えるかを示せ。

<!-- solution-start -->
### 詳細解答

2は $npN=17\cdot3\cdot37$ を割らないので [局所制限定理](#thm-bsd17-local) (1) が適用できる。3は係数素数で、形式群上で3が単元でないため (1) の割り算の証明を使えない。17は補助素点なので (2) が適用でき、横断条件を得る。37は導手素数なので良還元を使う (1) は適用できない。3と37では別の局所条件の確認が必要であり、条件を満たさないことを証明したわけではない。
<!-- solution-end -->

<a id="bsd17-b4"></a>
### BSD17-B4. 奇素数の条件を外すと
- Level: B

$q=6,p=2$ の巡回群模型で係数和 $\sum_{i=1}^{q-1}i$ を求め、補助素点の局所制限の証明がなぜ停止するか説明せよ。

<!-- solution-start -->
### 詳細解答

$1+2+3+4+5=15$。$2\mid6$ だが $2\nmid15$ である。例えば還元群の位数2の元 $R$ に対して $15R=R\ne0$ で、2倍の点とは限らない（還元群を位数2の群とすれば2倍の像は零）。

従って [局所制限定理](#thm-bsd17-local) (2) の係数和が $p$ で割れるという段階が成立しない。これは実曲線における非成立の主張ではなく、その証明機構の反例である。
<!-- solution-end -->

<a id="bsd17-c1"></a>
### BSD17-C1. 非零性と降下と局所条件
- Level: C

$p=3$、補助素数 $\ell=17$、$E(H_\ell)[3]=0$ とする。$a_{17}=0$ で、$H_1=K$ と仮定する。また $P_1\notin3E(K)$ とする。

1. $P_\ell$ の定義と $\sigma_\ell$ による差を書け。
2. $\kappa_\ell$ の存在・一意性を説明せよ。
3. $\kappa_1$ の非零性と $\kappa_\ell$ の $\ell$ 上での制限について分かることを述べよ。

<!-- solution-start -->
### 詳細解答

$H_1=K$ なので $J_\ell=1$ と選べる。従って $P_\ell=D_\ell y_\ell$、$D_\ell=\sum_{i=1}^{17}i\sigma_\ell^i$。[派生作用素の恒等式](#thm-bsd17-identity) と[トレース関係](#thm-bsd17-norm) を使うと

$$
(\sigma_\ell-1)P_\ell=18y_\ell-0y_1=3(6y_\ell).
$$

従って $[P_\ell]$ は全群に固定される。[Kolyvagin類の降下](#thm-bsd17-descent) で固定係数 $E(H_\ell)[3]=0$ を使えば、制限は不変部分への同型となり、Kummer類の逆像は一意に存在する。

$H_1\subseteq H_\ell$ より $E(H_1)[3]=0$ でもある。[降下定理](#thm-bsd17-descent) の $n=1$ の場合から $\kappa_1=\delta_K([P_1])$。[Kummer完全列](../../IWA/IWA18/index.md#thm-iwa18-kummer-exact) による単射性と仮定 $P_1\notin3E(K)$ から $\kappa_1\ne0$ である。一方 $v=\ell\mathcal O_K$、$w$ を $H_\ell$ の $v$ 上の素点とすると、完全分岐性により派生点の還元は

$$
\bar P_\ell=\frac{18\cdot17}2\bar y_\ell
=153\bar y_\ell=3(51\bar y_\ell).
$$

従って $P_\ell-3(51y_\ell)$ は還元の核に入る。$\ell=17\ne3$ で良還元なので、核の中の点 $S$ によって

$$
P_\ell-3(51y_\ell)=3S
$$

と書ける。よって $P_\ell=3(51y_\ell+S)\in3E(H_{\ell,w})$。[局所制限定理](#thm-bsd17-local) (2) により $\operatorname{loc}_v\kappa_\ell$ は横断条件に属する。この条件は局所拡大への制限が零という意味であり、$\operatorname{loc}_v\kappa_\ell$ 自体の零も非零もまだ判定できない。

$\kappa_1\ne0$ だけから階数上界やTate–Shafarevich群の有限性を結論することもできない。
<!-- solution-end -->

## 9. 参考文献と次講への接続

- [1] B. Gross, [Kolyvagin's work on modular elliptic curves](https://wstein.org/papers/bib/gross-kolyvagins_work_on_modular_elliptic_curves.pdf), in *L-functions and Arithmetic*, London Mathematical Society Lecture Note Series 153 (1991), 235–256. 特に Proposition 3.7（導手間の関係）、§4（降下）、§6（局所制限）。
- [2] W. Stein, [Kolyvagin's Cohomology Classes](https://wstein.org/books/bsd/bsd/node44.html), *The Birch and Swinnerton-Dyer Conjecture, a Computational Approach*, §3.4, Propositions 3.24–3.27.
- [3] D. Jetchev, K. Lauter, W. Stein, [Explicit Heegner Points: Kolyvagin's Conjecture and Non-trivial Elements in the Tate–Shafarevich Group](https://arxiv.org/abs/0707.0032), J. Number Theory 129 (2009), 284–302.

本講では点のトレースから不変剰余類を作り、コホモロジーへ降下させました。BSD18では隣接する導手の局所類の比較と双対性によってSelmer群の階数を制御する段階へ進みます。
