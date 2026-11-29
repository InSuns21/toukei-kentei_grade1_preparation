# GCO5 局所Tate双対性と有限加群のpairing

前講では体の元を一次コホモロジーの類に変換し、二次の Brauer 類を局所不変量で測った。一つの一次の類だけからは、どの局所条件と両立するかを判定できない。二つの類を掛け合わせて二次の類にし、その不変量が零かどうかを調べよう。非零の類を必ず検出できる相手が存在すれば、局所条件の比較を有限群の計算へ帰着できる。

直接前提：[GCO4](../GCO4/index.md)、[CATB7-05](../../../基礎論系/CATB/CATB7-05/index.md)。GCO4 を通じて GCO1 の連続余鎖・同次表示と ANF15 の非分岐拡大を用いる。

## 1. 有限係数の双対を作る

体 $K$ の分離閉包を $K^s$、絶対 Galois 群を $G_K=\operatorname{Gal}(K^s/K)$ とする。

$g\in G_K$ による係数への作用は $gm$ と書き、$gh$ は先に $h$、次に $g$ を作用させる合成とする。

$H^i(K,M)$ は [連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の $H^i(G_K,M)$ の略記である。

$M$ は有限の [離散連続Galois加群](../GCO1/index.md#def-gco1-discrete-module) とし、その位数 $n=|M|$ は $K$ で可逆と仮定する。ここで可逆とは標数が正ならその標数が $n$ を割らないことであり、剰余標数に関する条件ではない。

$M$ の元 $m$ を数値で測るため、$M$ から $(K^s)^\times$ への群準同型を集める。

$nm=0$ なので、任意の準同型 $\phi$ について $\phi(m)^n=1$。$\operatorname{Hom}_{\mathbb Z}$ は可換群の準同型全体を表す。値は [1のn乗根のGalois加群](../GCO4/index.md#def-gco4-roots) $\mu_n$ に入る。測る対象と値の両方が Galois 作用で動くので、準同型自身にも両方を反映した作用を入れる必要がある。

<a id="def-gco5-cartier-dual"></a>

<!-- formal-statement-start -->
> **定義（有限Galois加群のCartier双対）**
>
> 体 $K$ 上の有限離散連続 $G_K$ 加群 $M$ で $n=|M|$ が $K$ で可逆とする。Cartier 双対を
>
$$
M^D=\operatorname{Hom}_{\mathbb Z}(M,(K^s)^\times)
=\operatorname{Hom}_{\mathbb Z}(M,\mu_n)
$$
>
> とし、積を点ごとの積、作用を
>
$$
(g\phi)(m)=g(\phi(g^{-1}m))
$$
>
> と定める。準同型は加法群から乗法群への準同型である。
<!-- formal-statement-end -->

$g^{-1}$ は $M$ の加法を、$g$ は値の乗法を保存するので、

$$
(g\phi)(m+m')=g(\phi(g^{-1}m)\phi(g^{-1}m'))
=(g\phi)(m)(g\phi)(m').
$$

点ごとの積も保存する。実際、$(g(\phi\psi))(m)=(g\phi)(m)(g\psi)(m)$ である。作用の合成については

$$
(g(h\phi))(m)=gh(\phi(h^{-1}g^{-1}m))
=((gh)\phi)(m).
$$

単位元について $1\phi=\phi$ だから、各 $g$ の作用は $g^{-1}$ を逆とする群自己同型である。

$\mu_n$ は $X^n-1$ の根の集合で高々 $n$ 元だから、$M^D$ は有限集合 $M$ から有限集合 $\mu_n$ への写像全体の部分集合として有限である。

[離散連続Galois加群](../GCO1/index.md#def-gco1-discrete-module) の条件を $M$ と $\mu_n$ に適用すると、各元の固定群の有限交叉は開なので、両方に自明に作用する開部分群が $M^D$ の全元を固定する。従って双対も有限離散連続加群である。

<!-- definition-example-start: def-gco5-cartier-dual -->
**定義の確認**：自明作用の $M=\mathbb Z/n\mathbb Z$ では $\phi_z([j])=z^j$ と置く。$z^n=1$ なので代表変更に依存せず、指数の加法則から準同型である。逆に準同型は生成元 $[1]$ の像 $z$ で一意に定まり、$n[1]=0$ から $z^n=1$。また
$$
(g\phi_z)([j])=g(z^j)=(gz)^j.
$$
従って $(\mathbb Z/n\mathbb Z)^D\simeq\mu_n$ は作用も保存する同型である。

例えば $K=\mathbb Q_3,n=4$ なら、[整数環と分岐指数の計算](../../ANF/ANF11/index.md#def-anf11-e-f) から $K(i)/K$ は非分岐二次拡大で、整数環は $\mathbb Z_3[i]$ である。

[非分岐局所拡大のFrobenius](../../ANF/ANF15/index.md#prop-anf15-frobenius-lift) の剰余体上の3乗写像は

$$
\bar i^3=\bar i\cdot\bar i^2=-\bar i
$$

を満たす。根 $i,-i$ の剰余は異なるので、その持ち上げは $i$ を $-i$ に移す。従って元の自明作用が双対の自明作用を意味するわけではない。
<!-- definition-example-end -->

評価写像 $e(m,\phi)=\phi(m)$ は各変数で準同型であり、

$$
e(gm,g\phi)=(g\phi)(gm)=g(\phi(m))
$$

を満たす。このように作用と両立する二変数の写像が次節の出発点になる。

## 2. 余鎖を掛け合わせる

$G$ を射有限群とし、$A,B,T$ を [離散連続Galois加群](../GCO1/index.md#def-gco1-discrete-module) と同じ条件を満たす離散連続 $G$ 加群とする。

[非斉次連続コチェインと微分](../GCO1/index.md#def-gco1-cochains) に従い $p\ge0$ に対して $C^p(G,A)$ は $G^p$ から $A$ への連続写像の群、$d:C^p\to C^{p+1}$ は余鎖微分（解析学の微分ではない）を表す。

各変数で加法的で、$P(ga,gb)=gP(a,b)$（同変性）を満たす写像 $P:A\times B\to T$ を考える。

Cartier 双対の評価では

$$
A=M,\quad B=M^D,\quad T=(K^s)^\times
$$

であり、$B,T$ の加法はそれぞれの乗法に、負号は逆元に、零は乗法単位元1に読み替える。余サイクルの類の群演算は引き続き加法で書く。

二つの余鎖を連結する際、後半の余鎖は前半の群元で運ばなければならない。この作用を含めた積を作る。

<a id="def-gco5-cup"></a>

<!-- formal-statement-start -->
> **定義（Galois余鎖のカップ積）**
>
> 射有限群 $G$、離散連続 $G$ 加群 $A,B,T$、同変な双加法写像 $P:A\times B\to T$ を取る。非負整数 $p,q$ と余鎖 $f\in C^p(G,A),h\in C^q(G,B)$ に対して、$f\smile h\in C^{p+q}(G,T)$ を
>
$$
\begin{aligned}
&(f\smile h)(g_1,\ldots,g_{p+q})\\
&=P(f(g_1,\ldots,g_p),
(g_1\cdots g_p)h(g_{p+1},\ldots,g_{p+q}))
\end{aligned}
$$
>
> と定める。空積は群の単位元、次数0の余鎖は係数の元とする。
<!-- formal-statement-end -->

群の積・作用・余鎖・離散係数の写像はいずれも連続なので、この積も連続である。

<!-- definition-example-start: def-gco5-cup -->
**定義の確認**： $G=C_2=\{1,s\}$、$A=\mathbb Z/2\mathbb Z$、$B=T=\mathbb Z/3\mathbb Z$ とすると非零の双加法写像は作れない（値は2倍でも3倍でも零になるため）。

非零の例として $A=\mathbb Z/3\mathbb Z$ を自明作用、$B=T=\mathbb Z/3\mathbb Z$ を符号反転作用とし、$P(a,b)=ab$ とする。これは剰余類上で定義され、両変数の加法性と $P(a,-b)=-P(a,b)$ を満たす。

一次余鎖 $f,h$ を $f(1)=h(1)=0,f(s)=h(s)=1$ とする。有限群なので連続であり、
$$
(f\smile h)(s,s)=P(1,s1)=P(1,-1)=2
$$
となる。他の組では少なくとも一方の値が零なので零。ここで $s1$ は $s$ を剰余類 $[1]$ に作用させた $[-1]$ であり、群の単位元との積ではない。作用項を落とすと値が1になってしまう。この例の $f$ は余サイクルである必要はなく、まず余鎖上の積を確認している。
<!-- definition-example-end -->

積が余サイクルの類だけから決まるには、微分との関係が必要となる。微分が積に対してどの符号で働くかを調べる。

<a id="thm-gco5-leibniz"></a>

<!-- formal-statement-start -->
> **定理（Galois余鎖のカップ積の微分則）**
>
> 射有限群 $G$、離散連続 $G$ 加群 $A,B,T$、同変双加法写像 $P:A\times B\to T$ を取る。非負次数 $p,q$ の余鎖 $f\in C^p(G,A),h\in C^q(G,B)$ は
>
$$
d(f\smile h)=df\smile h+(-1)^p f\smile dh
$$
>
> を満たす。従って双加法写像
>
$$
H^p(G,A)\times H^q(G,B)\longrightarrow H^{p+q}(G,T),
\quad ([f],[h])\longmapsto[f\smile h]
$$
>
> が定まる。
<!-- formal-statement-end -->

見取り図：同次表示では、二つの余鎖の入力が中央の一点だけを共有する。その一点の前後に現れる境界項が相殺する。

<!-- proof-start -->
### 証明

同次表示の余鎖微分を $\delta$ と書く。これは各引数を一つずつ削除する交代和であり、$d$ と $\delta$ は同じ微分の異なる表示である。

[GCO1の同次・非斉次表示の同型](../GCO1/index.md#thm-gco1-homogeneous-isomorphism) で $f,h$ に対応する同次余鎖を $F,H$ とする。$x_i=x_0g_1\cdots g_i$ と書けば、同次積は
$$
(F\smile H)(x_0,\ldots,x_{p+q})
=P(F(x_0,\ldots,x_p),H(x_p,\ldots,x_{p+q}))
$$
となる。実際、右辺は、$f_0=f(g_1,\ldots,g_p)$、$h_0=h(g_{p+1},\ldots,g_{p+q})$ と略記すると、

$$
P(x_0 f_0,x_p h_0)=x_0P(f_0,(g_1\cdots g_p)h_0)
$$

であり、非斉次式を同次化したものである。

微分を取るため $x_0,\ldots,x_{p+q+1}$ を用いる。帽子はその点を削除する記号とする。削除位置 $i\le p$ では積の共通点が $x_{p+1}$ に移る。従って対応する項は
$$
(-1)^i P(F(x_0,\ldots,\widehat{x_i},\ldots,x_{p+1}),
H(x_{p+1},\ldots,x_{p+q+1})).
$$
これらは $(\delta F)\smile H$ の $i=0,\ldots,p$ の項である。残る $i=p+1,\ldots,p+q+1$ では共通点は $x_p$ のままで、項は
$$
(-1)^i P(F(x_0,\ldots,x_p),
H(x_p,\ldots,\widehat{x_i},\ldots,x_{p+q+1})).
$$
$H$ 側の局所添字は $i-p$ なので、これは $(-1)^p F\smile\delta H$ の局所添字1以上の項に一致する。

右辺二つの微分には、まだ数えていない項が一つずつある。前者の $i=p+1$ と後者の局所添字0は共に
$$
P(F(x_0,\ldots,x_p),H(x_{p+1},\ldots,x_{p+q+1}))
$$
であり、係数はそれぞれ $(-1)^{p+1},(-1)^p$ なので消える。$p=0$ または $q=0$ でも、この削除位置の区分は変わらない。微分との可換性により非斉次表示の式を得る。

$df=dh=0$ なら $d(f\smile h)=0$。$p>0$ で $f$ を $f+du$ に変更すると差は
$$
(du)\smile h=d(u\smile h)
$$
となる。$q>0$ で $h$ を $h+dv$ に変更すると差は
$$
f\smile dv=(-1)^p d(f\smile v)
$$
となる。次数0には余境界がない。従って [連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の商で代表変更の影響が消える。両方を変える場合は一方ずつ変えればよく、双加法性も商に降りる。
<!-- proof-end -->

特に評価写像を用いた一次同士の積は乗法表記で
$$
(f\smile h)(g,k)=(g\cdot h(k))(f(g))
$$
である。右辺の $g\cdot h(k)$ は余鎖 $h$ の値 $h(k)$ に $g$ を作用させたもので、$gk$ での評価ではない。例えば $M=\mathbb Z/n\mathbb Z$ の自明作用なら、$\chi:G_K\to\mathbb Z/n\mathbb Z$ と $\mu_n$ 値余サイクル $z$ について
$$
(\chi\smile z)(g,k)=g(z(k))^{\chi(g)}.
$$
指数は任意の整数代表を取ってよい。値が $\mu_n$ に入るので代表を変えても値は変わらない。

## 3. 局所体で値を測る

$K$ を有限剰余体を持つ非 Archimedes 完備離散付値体（前講の局所体）とする。二つの有限加群の類から得た二次の類は [Brauer群と二次Galoisコホモロジーの同定](../GCO4/index.md#thm-gco4-brauer-cohomology) により Brauer 類となる。[局所不変写像](../GCO4/index.md#thm-gco4-local-invariant) を適用すると、有理数の整数を法とする剰余類として値が得られる。

有限可換群 $A$ に対して、指標とは $A$ から加法群 $\mathbb Q/\mathbb Z$ への群準同型をいう。指標全体の群を $A^*=\operatorname{Hom}(A,\mathbb Q/\mathbb Z)$ と書く。$M^D$ は Galois 作用を持つ係数群の双対であり、$A^*$ は普通の可換群の双対である。

二つの有限可換群 $A,B$ の双加法写像 $P:A\times B\to\mathbb Q/\mathbb Z$ をペアリングという。完全であるとは、片側の元を固定して他方の指標を作る二つの写像

$$
A\to B^*,\quad a\mapsto(b\mapsto P(a,b)),
\qquad
B\to A^*,\quad b\mapsto(a\mapsto P(a,b))
$$

がともに同型であることをいう。これは体上の双線形形式ではなく、有限可換群の加法を保存する写像についての条件である。

例えば $\mathbb Z/3\mathbb Z$ 同士の積 $([a],[b])\mapsto ab/3+\mathbb Z$ では、指標は生成元の像 $0,1/3,2/3$ で一意に定まるので、両側の対応は同型である。

<a id="thm-gco5-local-duality"></a>

<!-- formal-statement-start -->
> **定理（局所Tate双対性）**
>
> 有限剰余体を持つ非 Archimedes 完備離散付値体 $K$ と有限離散連続 $G_K$ 加群 $M$ を取る。位数 $|M|$ が $K$ で可逆とする。$i=0,1,2$ に対して $H^i(K,M)$ と $H^{2-i}(K,M^D)$ は有限群であり、評価写像によるカップ積と局所不変写像の合成
>
$$
\begin{aligned}
H^i(K,M)\times H^{2-i}(K,M^D)
&\longrightarrow\mathbb Q/\mathbb Z,\\
(x,y)&\longmapsto\langle x,y\rangle_K
=\operatorname{inv}_K(x\smile y)
\end{aligned}
$$
>
> は完全な双加法写像である。特に
>
$$
H^i(K,M)\simeq H^{2-i}(K,M^D)^*.
$$
<!-- formal-statement-end -->

この定理の有限性と完全性は外部入力とする。出典は Milne, *Arithmetic Duality Theorems*, 第2版 (2006), Chapter I §2, Theorem 2.1 および Corollary 2.3、ならびに Neukirch–Schmidt–Wingberg, *Cohomology of Number Fields*, 第2版, Theorem 7.2.6（標数0の場合）。前節で証明した微分則は写像が定まる理由であって、完全性を保証するものではない。ここからは外部定理を使って具体的な計算と帰結を導く。

標数0の $p$ 進体では $p$ べき位数の有限加群にも適用できる。標数 $p$ の体で位数が $p$ の加群にはこの定式化を適用しない。例えば $\mathbb F_p((t))$ では $\mu_p=\{1\}$ なので、自明作用の $\mathbb Z/p\mathbb Z$ の双対が零になり、次数0の非零群を検出できない。

例えば $M=\mathbb Z/n\mathbb Z$ の自明作用を取ると、[有限Galois加群のCartier双対](#def-gco5-cartier-dual) の例で双対は $\mu_n$ であることを確かめた。

[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の次数0は固定部分群だから $H^0(K,M)=\mathbb Z/n\mathbb Z$ である。[局所Tate双対性](#thm-gco5-local-duality) の $i=0$ の完全性により $H^2(K,\mu_n)\simeq\mathbb Z/n\mathbb Z$ となる。

指標の生成元での値は $j/n+\mathbb Z$（$0\le j<n$）である。

さらに [局所Tate双対性](#thm-gco5-local-duality) の $i=1$ では [乗法群のKummer同型](../GCO4/index.md#thm-gco4-kummer) と合わせて、$H^1(K,\mathbb Z/n\mathbb Z)$ が $K^\times/(K^\times)^n$ の指標群と同型になる。

## 4. 非分岐の指標で付値を読む

ここでは $K$ を $\mathbb Q_p$ の有限拡大とし、$n\ge1$ とする。

$K$ の非分岐 $n$ 次拡大 $E$ の Galois 群は算術的 Frobenius $F$ が生成する（[非分岐局所拡大のFrobenius](../../ANF/ANF15/index.md#prop-anf15-frobenius-lift)）。

$G_K$ からこの有限商を経由して $F$ を $1\bmod n$ へ送る連続準同型 $\chi$ を取る。このように非分岐拡大の Galois 群を経由する指標を非分岐指標という。

[非斉次連続コチェインと微分](../GCO1/index.md#def-gco1-cochains) によれば一次余サイクル条件と零次余鎖 $m$ の微分は、それぞれ

$$
\chi(gk)=\chi(g)+g\chi(k),\qquad (dm)(g)=gm-m
$$

である。自明作用では前者は準同型条件、後者は零になる。従って $\chi$ は $H^1(K,\mathbb Z/n\mathbb Z)$ の類を定める。

[乗法群のKummer同型](../GCO4/index.md#thm-gco4-kummer) による $a\in K^\times$ の像を $\kappa(a)$ と書く。

$v_K:K^\times\to\mathbb Z$ は正規化付値、一様化元 $\pi$ は $v_K(\pi)=1$、単元 $u$ は $v_K(u)=0$ を満たす。

<a id="thm-gco5-unramified-pairing"></a>

<!-- formal-statement-start -->
> **命題（非分岐指標とKummer類の局所ペアリング）**
>
> $K/\mathbb Q_p$ を有限拡大、$n\ge1$ とし、$\chi:G_K\to\mathbb Z/n\mathbb Z$ を非分岐 $n$ 次拡大の算術的 Frobenius を1へ送る指標とする。$\kappa(a)$ は $a\in K^\times$ の乗法群の Kummer 類、$v_K$ は正規化付値とする。このとき
>
$$
\langle\chi,\kappa(a)\rangle_K
=\frac{v_K(a)}{n}+\mathbb Z
$$
>
> が成立する。
<!-- formal-statement-end -->

見取り図：Kummer 余サイクルの値を直接掛けると根の選択に依存するように見えるが、余境界を掛けて根を消去すると、前講の巡回代数の桁上がり余サイクルになる。

<!-- proof-start -->
### 証明

$n=1$ のとき係数は零群で、右辺も整数の類なので零。$n>1$ とする。

[乗法群のKummer同型](../GCO4/index.md#thm-gco4-kummer) で $b^n=a$ となる $b\in K^s$ を選び、$z(g)=g(b)/b$ とする。

$\ell(g)$ を $\chi(g)$ の最小非負整数代表とする。$\lfloor x\rfloor$ は $x$ 以下の最大整数を表す。$\chi$ は準同型だから
$$
\ell(g)+\ell(k)-\ell(gk)=n c(g,k),\qquad
c(g,k)=\left\lfloor\frac{\ell(g)+\ell(k)}n\right\rfloor.
$$
$g,k$ の積に対する指標はその和の剰余なのでこの等式が従う。積の余鎖は [Galois余鎖のカップ積](#def-gco5-cup) により
$$
w(g,k)=g(z(k))^{\ell(g)}
=\left(\frac{gk(b)}{g(b)}\right)^{\ell(g)}.
$$

乗法群 $(K^s)^\times$ 値の連続一次余鎖 $t(g)=g(b)^{\ell(g)}$ を作る。$b$ は有限分離拡大に入り、$\ell$ も有限商に因子化するため連続である。[非斉次連続コチェインと微分](../GCO1/index.md#def-gco1-cochains) の乗法表記を使うと
$$
\begin{aligned}
(dt)(g,k)
&=g(t(k))t(gk)^{-1}t(g)\\
&=(gk(b))^{\ell(k)-\ell(gk)}(g(b))^{\ell(g)}\\
&=(gk(b))^{nc(g,k)}
 \left(\frac{g(b)}{gk(b)}\right)^{\ell(g)}\\
&=a^{c(g,k)}w(g,k)^{-1}.
\end{aligned}
$$
従って $w\,dt=a^c$（右辺は $(g,k)\mapsto a^{c(g,k)}$）である。[Galois余鎖のカップ積の微分則](#thm-gco5-leibniz) により $w$ は余サイクルで、$dt$ は余境界である。[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の商では $w$ と $a^c$ は同じ二次コホモロジー類を表す。

$a^c$ は非分岐拡大 $E/K$ の有限巡回群上の余サイクル
$$
(F^i,F^j)\longmapsto a^{\lfloor(i+j)/n\rfloor}
$$
を $G_K$ へ引き戻したものである。[巡回代数とノルム商](../GCO4/index.md#thm-gco4-cyclic-norm) および [Brauer群と二次Galoisコホモロジーの同定](../GCO4/index.md#thm-gco4-brauer-cohomology) から、この類は $(E/K,F,a)$ に対応する。

[局所不変写像](../GCO4/index.md#thm-gco4-local-invariant) に $d=n$、パラメータ $a$、算術的 Frobenius $F$ を代入すると $v_K(a)/n+\mathbb Z$ を得る。
<!-- proof-end -->

[非分岐指標とKummer類の局所ペアリング](#thm-gco5-unramified-pairing) において、一様化元 $\pi$ は $v_K(\pi)=1$ なので値は $1/n+\mathbb Z$、単元 $u$ は $v_K(u)=0$ なので値は零である。

従って $\chi$ が生成する巡回部分群と $\pi$ の Kummer 類が生成する巡回部分群の間の制限されたペアリングは完全である。実際、前者の位数は準同型の像が全体であることから $n$。

後者は [乗法群のKummer同型](../GCO4/index.md#thm-gco4-kummer) から $n\kappa(\pi)=0$ である。もし $j\kappa(\pi)=0$ なら $\pi^j=c^n$ となる元 $c\in K^\times$ が存在する。

付値を取ると

$$
j=v_K(\pi^j)=nv_K(c)
$$

なので $n\mid j$。よって位数は $n$ である。

任意の整数 $i,j$ について値は $ij/n+\mathbb Z$ となる。相手の生成元での値は $i/n+\mathbb Z$ または $j/n+\mathbb Z$ であり、これらは各指標群の全 $n$ 個の元を重複なく与える。従って両側の指標への写像は同型である。

これは全一次群が巡回であるという主張ではない。非分岐の指標は単元部分を検出しないため、他の指標が必要になる。

## 5. 局所条件を直交補で比較する

次講では局所で許される一次の類を部分群として指定する。その条件を満たす類すべてと値が零になる相手側の類を集めれば、双対側の局所条件が得られる。

<a id="def-gco5-annihilator"></a>

<!-- formal-statement-start -->
> **定義（有限群のペアリングに関する直交補）**
>
> 有限可換群 $A,B$ と双加法写像 $P:A\times B\to\mathbb Q/\mathbb Z$ に対し、部分群 $L\subseteq A$ の直交補を
>
$$
L^\perp=\{b\in B:P(l,b)=0\ \text{for all }l\in L\}
$$
>
> とする。部分群 $U\subseteq B$ に対しても $U^\perp=\{a\in A:P(a,u)=0\ \text{for all }u\in U\}$ と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco5-annihilator -->
**定義の確認**： $A=B=\mathbb Z/6\mathbb Z$、$P([a],[b])=ab/6+\mathbb Z$ とする。$a$ または $b$ を6だけ変えると値は整数だけ変わるので定義され、双加法性も満たす。

$L=\{0,3\}$ なら零元の条件は常に成立し、$3b/6$ が整数である条件は $b$ が偶数であること。従って $L^\perp=\{0,2,4\}$。これは加法と逆元で閉じている。

一般にも $P(l,b-b')=P(l,b)-P(l,b')$ なので直交補は部分群になる。
<!-- definition-example-end -->

<a id="thm-gco5-annihilator-size"></a>

<!-- formal-statement-start -->
> **定理（完全ペアリングの直交補の位数と二重直交補）**
>
> 有限可換群 $A,B$ の完全な双加法写像 $P:A\times B\to\mathbb Q/\mathbb Z$ と部分群 $L\subseteq A$ に対して
>
$$
|L^\perp|=\frac{|A|}{|L|},\qquad
(L^\perp)^\perp=L
$$
>
> が成立する。$L_1\subseteq L_2\subseteq A$ なら $L_2^\perp\subseteq L_1^\perp$ である。
<!-- formal-statement-end -->

見取り図：完全性を使って $B$ を $A$ の指標群と読み替える。$L$ 上で零になる指標は商 $A/L$ の指標であり、元の群と指標群の位数が同じであることが鍵となる。

<!-- proof-start -->
### 証明

まず任意の有限可換群 $C$ について $|C^*|=|C|$ を示す。$\mathbb Q/\mathbb Z$ は $m>0$ と $r\in\mathbb Q$ に対し $m(r/m+\mathbb Z)=r+\mathbb Z$ を満たすので可除である。[整数加群の可除性と入射性](../../../基礎論系/CATB/CATB7-05/index.md#prop-catb7-05-divisible-injective) により任意の部分群からの指標を全体に延長できる。

$C$ が零群なら指標は零写像だけで位数1。

非零群から非零元を一つ取り、その生成する巡回部分群 $D$ の位数を $d>1$ とする。$D$ の指標は生成元の像 $j/d+\mathbb Z$ によって決まり $d$ 個ある。制限写像 $C^*\to D^*$ は上の延長性で全射である。

その核は $D$ において零になる指標であり、商写像 $C\to C/D$ を経由する指標と一対一に対応する。

実際、$c+D\mapsto\phi(c)$ は $\phi|_D=0$ により定義され、逆に商の指標を引き戻せば元に戻る。各ファイバーは核の剰余類なので
$$
|C^*|=|(C/D)^*|\cdot d.
$$
$|C/D|=|C|/d<|C|$ だから位数に関する帰納法で $|C^*|=|C|$ を得る。

完全性から $B\simeq A^*$ であり、$L^\perp$ は $L$ 上で零になる指標に対応する。先の商の議論を $D=L,C=A$ に適用すると $L^\perp\simeq(A/L)^*$ なので
$$
|L^\perp|=|A/L|=|A|/|L|.
$$
また定義から $L\subseteq(L^\perp)^\perp$。同じ位数公式を両側を交換して $U=L^\perp\subseteq B$ に適用する。完全性から $|B|=|A^*|=|A|$ なので
$$
|(L^\perp)^\perp|=|B|/|L^\perp|=|L|.
$$
有限群の包含と位数の一致から等号が従う。包含の反転は、$L_2$ の全元と値が零ならその部分群 $L_1$ の全元とも零であることから従う。
<!-- proof-end -->

[局所Tate双対性](#thm-gco5-local-duality) によって $A=H^1(K,M)$、$B=H^1(K,M^D)$ とすれば、この位数公式が使える。局所条件を緩める（$L$ を大きくする）と双対側の条件は厳しくなる。

完全性がなければ例えば $A=B=\mathbb Z/3\mathbb Z$ の零ペアリングで $L=A$ とすると $L^\perp=B$ となり、位数公式は成立しない。

## 6. 演習と詳細解答

### GCO5-A01 双対の作用

- Level: A

$K=\mathbb Q_3$、自明作用の $M=\mathbb Z/4\mathbb Z$ とする。$\phi([1])=i$（$i^2=-1$）で定まる準同型について、$i$ を $-i$ に移す $g\in G_K$ による $g\phi$ の $[2],[3]$ での値を求めよ。

<!-- solution-start -->
**詳細解答。** [有限Galois加群のCartier双対](#def-gco5-cartier-dual) の作用により $g^{-1}[j]=[j]$ だから

$$
(g\phi)([j])=g(i^j)=(-i)^j.
$$

従って $[2]$ で $-1$、$[3]$ で $i$。$[1]$ の像は $-i$ なので $\phi$ とは異なる。$(-i)^4=1$ であり、剰余類を変えても値は変わらない。
<!-- solution-end -->

### GCO5-A02 零次と二次

- Level: A

$K/\mathbb Q_p$ を有限拡大、$M=\mathbb Z/5\mathbb Z$ を自明作用とする。$H^0(K,M)$ と $H^2(K,M^D)$ の位数を求めよ。

<!-- solution-start -->
**詳細解答。** [連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の次数0は固定元全体なので $H^0(K,M)=M$。$K$ は標数0で $|M|=5$ は可逆。

[局所Tate双対性](#thm-gco5-local-duality) の $i=0$ の完全性により、第二群は第一群の指標群と同型である。

生成元の像は $5r=0$ を満たす $j/5+\mathbb Z$（$j=0,\ldots,4$）に限られ、それぞれ一意な指標を定める。両群とも位数5。
<!-- solution-end -->

### GCO5-A03 付値と局所ペアリング

- Level: A

$K/\mathbb Q_p$ を有限拡大、$\chi$ を非分岐5次拡大の算術的 Frobenius を1へ送る指標、$\pi$ を一様化元、$u$ を単元とする。$\langle2\chi,\kappa(\pi^{-3}u)\rangle_K$ を求めよ。

<!-- solution-start -->
**詳細解答。** $v_K(\pi^{-3}u)=-3+0=-3$。[非分岐指標とKummer類の局所ペアリング](#thm-gco5-unramified-pairing) に $n=5$ を代入すると $-3/5+\mathbb Z$。双加法性から2倍して $-6/5+\mathbb Z=4/5+\mathbb Z$。
<!-- solution-end -->

### GCO5-A04 直交補の計算

- Level: A

$A=B=\mathbb Z/12\mathbb Z$、$P(a,b)=ab/12+\mathbb Z$、$L=\langle4\rangle$（4の生成する部分群）とする。$L^\perp$ と二重直交補を直接求めよ。

<!-- solution-start -->
**詳細解答。** $L=\{0,4,8\}$。[有限群のペアリングに関する直交補](#def-gco5-annihilator) の条件は生成元4に対する $4b/12\in\mathbb Z$ と同値である（他の元は4の倍数）。

従って $b$ は3の倍数で $L^\perp=\{0,3,6,9\}$。今度は生成元3について $3a/12$ が整数となる条件を解くと $4\mid a$、従って二重直交補は $\{0,4,8\}=L$。位数の積は $3\cdot4=12$ である。
<!-- solution-end -->

### GCO5-B01 一次同士の微分則

- Level: B

$A,B,T$ と $P$ を [Galois余鎖のカップ積](#def-gco5-cup) と同じ設定とする。一次余鎖 $f,h$ について三つの群元 $g,k,l$ で $d(f\smile h)=df\smile h-f\smile dh$ を非斉次表示から直接証明せよ。

<!-- solution-start -->
**詳細解答。** [非斉次連続コチェインと微分](../GCO1/index.md#def-gco1-cochains) の次数2の式に代入すると
$$
\begin{aligned}
d(f\smile h)(g,k,l)
={}&P(gf(k),gk h(l))\\
&-P(f(gk),gk h(l))\\
&+P(f(g),g h(kl))\\
&-P(f(g),g h(k)).
\end{aligned}
$$
第一項は $P$ の同変性による。一方、次数1の微分は $df(g,k)=gf(k)-f(gk)+f(g)$ だから
$$
(df\smile h)(g,k,l)
=P(gf(k)-f(gk)+f(g),gk h(l)).
$$
同様に $dh(k,l)=k h(l)-h(kl)+h(k)$ を代入すると
$$
(f\smile dh)(g,k,l)
=P(f(g),gk h(l)-g h(kl)+g h(k)).
$$
差を双加法性で展開する。$P(f(g),gk h(l))$ が正負一回ずつ現れて消え、残りの四項は最初の式に一致する。符号は次数 $p=1$ から負である。
<!-- solution-end -->

### GCO5-B02 余境界による代表変更

- Level: B

$f$ と $h$ をそれぞれ次数1の余サイクル、$u$ を第一係数加群の元、$v$ を第二係数加群の元とする。$(f+du)\smile(h+dv)-f\smile h$ を一つの余境界として表せ。

<!-- solution-start -->
**詳細解答。** 双加法性から差は
$$
du\smile h+f\smile dv+du\smile dv.
$$
[Galois余鎖のカップ積の微分則](#thm-gco5-leibniz) を $u,h$ に適用すると $d(u\smile h)=du\smile h$（$dh=0$）。

$f,v$ に適用すると $d(f\smile v)=-f\smile dv$（$df=0$、次数1）。

さらに [連続コチェイン微分の二乗零](../GCO1/index.md#thm-gco1-square-zero) により $d(dv)=0$ だから $d(u\smile dv)=du\smile dv$。従って差は
$$
d(u\smile h-f\smile v+u\smile dv).
$$
括弧内の各項は次数1、差は次数2なので次数も整合する。
<!-- solution-end -->

### GCO5-B03 正標数で失う仮定

- Level: B

$K=\mathbb F_p((t))$、自明作用の $M=\mathbb Z/p\mathbb Z$ に対し、同じ準同型群による双対を形式的に作る。$H^0(K,M)$ と $H^2(K,M^D)$ を求め、完全性を妨げる条件を説明せよ。

<!-- solution-start -->
**詳細解答。** 標数 $p$ では $X^p-1=(X-1)^p$ だから $(K^s)^\times$ の $p$ 乗して1になる元は1だけである。

任意の準同型 $\phi$ の生成元の像は $\phi([1])^p=1$ を満たすので $\phi([1])=1$、従って $M^D$ は零群。

零係数の余鎖は全次数で零なので $H^2(K,M^D)=0$。一方自明作用では $H^0(K,M)=M$ であり位数 $p$。

零群とのペアリングでは非零元が一つも検出できない。[局所Tate双対性](#thm-gco5-local-duality) の位数が体で可逆という仮定が失われたためである。剰余標数だけが $p$ である標数0の局所体とは区別する。
<!-- solution-end -->

### GCO5-B04 巡回部分群と単元条件

- Level: B

$K/\mathbb Q_p$ を有限拡大、$n=6$ とする。非分岐6次拡大の算術的 Frobenius を1へ送る指標 $\chi$ と一様化元 $\pi$ の Kummer 類 $\kappa(\pi)$ が生成する二つの巡回部分群の間のペアリングを考える。

第一群の部分群 $L=\langle2\chi\rangle$ の第二群内での直交補を求めよ。

<!-- solution-start -->
**詳細解答。** [非分岐指標とKummer類の局所ペアリング](#thm-gco5-unramified-pairing) から

$$
\langle2\chi,j\kappa(\pi)\rangle_K=2j/6+\mathbb Z.
$$

生成元 $2\chi$ で零ならその倍数全てで零であり、条件は $3\mid j$。$j$ は法6なので $j=0,3$。直交補は $\langle3\kappa(\pi)\rangle$ で位数2。

第一群の $L$ は位数3で、積 $3\cdot2=6$ は [完全ペアリングの直交補の位数と二重直交補](#thm-gco5-annihilator-size) と一致する。

ここで第二群全体を $H^1(K,\mu_6)$ に変えるなら単元の Kummer 類も直交補に入る。巡回部分群内での答えと区別する。
<!-- solution-end -->

### GCO5-C01 局所条件の比較

- Level: C

$K/\mathbb Q_p$ を有限拡大、$n\ge2$、$A=H^1(K,\mathbb Z/n\mathbb Z)$、$B=H^1(K,\mu_n)$ とする。$\chi$ は非分岐 $n$ 次拡大の算術的 Frobenius を1へ送る指標、$\pi$ は一様化元とする。$U\subseteq B$ を単元の Kummer 類全体とする。

1. 任意の $a\in K^\times$ の類を $j\kappa(\pi)+\kappa(u)$（$u$ は単元、$0\le j<n$）と表し、$B/U$ の位数を求めよ。
2. $\langle\chi\rangle\subseteq U^\perp$ を示し、実は等号が成立することを証明せよ。
3. $L=\langle\chi\rangle$ の直交補を求め、局所条件を $0$ から $L$ へ拡大した場合の双対側の指数を計算せよ。

<!-- solution-start -->
**詳細解答。** 第1問。$v_K(a)=m$ と置けば $u=a\pi^{-m}$ は付値0、従って単元である。整数の除法で $m=qn+j$ と書く。$a=\pi^j u(\pi^q)^n$ だから [乗法群のKummer同型](../GCO4/index.md#thm-gco4-kummer) により
$$
\kappa(a)=j\kappa(\pi)+\kappa(u).
$$
付値を法 $n$ で取る写像を $\bar v:B\to\mathbb Z/n\mathbb Z$ と書く。Kummer 同型により $\bar v(\kappa(a))=[v_K(a)]$ と定められる。代表を $ac^n$ に替えると

$$
v_K(ac^n)=v_K(a)+nv_K(c)
$$

となるので、法 $n$ の値は変わらない。

付値の加法性から準同型となり、$\bar v(\kappa(\pi))=[1]$ なので全射である。

核では $j=0$ で単元の類になり、単元の類は付値0なので逆の包含も成立する。従って核は $U$（特に $U$ は部分群）、商 $B/U$ は $\mathbb Z/n\mathbb Z$ と同型で位数 $n$。

第2問。[非分岐指標とKummer類の局所ペアリング](#thm-gco5-unramified-pairing) を単元 $u$ に適用すると

$$
\langle\chi,\kappa(u)\rangle_K=v_K(u)/n+\mathbb Z=0.
$$

双加法性により $\langle\chi\rangle\subseteq U^\perp$。指標 $\chi$ は生成元値が1であり、自明作用なので余境界は零。よって位数 $n$ の元である。

標数0かつ有限係数だから [局所Tate双対性](#thm-gco5-local-duality) を $i=1$ で適用できる。その完全性と [完全ペアリングの直交補の位数と二重直交補](#thm-gco5-annihilator-size) により
$$
|U^\perp|=|B|/|U|=|B/U|=n.
$$
包含と位数が一致するため $U^\perp=\langle\chi\rangle$。

第3問。[完全ペアリングの直交補の位数と二重直交補](#thm-gco5-annihilator-size) を用いて

$$
L^\perp=(U^\perp)^\perp=U.
$$

零部分群の直交補は $B$ 全体だから、双対条件は $B$ から $U$ に縮まり、その指数は $[B:U]=n$。第一群で増えた位数の因子 $|L|=n$ と一致する。この対応は単元群の具体的な構造を分類しなくても求められる。
<!-- solution-end -->

## 7. まとめと次講

有限加群の双対は Galois 作用を考慮した準同型群である。カップ積は余鎖を連結して次数を足し、微分則によりコホモロジー上の写像になる。局所Tate双対性はその値が各非零類を検出することを保証し、非分岐指標では付値が直接値になる。次講 GCO6 では各局所体の値を大域的に組み合わせ、直交補と局所化写像の核・像を比較する。

## 参考文献

- [J. S. Milne, Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/index.html), 第2版 (2006), Chapter I §2, Theorem 2.1, Corollary 2.3.
- J. Neukirch, A. Schmidt, K. Wingberg, *Cohomology of Number Fields*, 第2版 (2008), §7.2, Theorem 7.2.6.
- [K. S. Kedlaya, Class Field Theory, §4.3](https://kskedlaya.org/cft/sec_tatethm.html), カップ積の定義。
