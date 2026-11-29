# GCO4 Kummer理論・Brauer群・局所不変写像

前講では巡回群のノルム商が二次の障害を表すことを学んだ。今回は体の元のべき根から一次の類を作り、二次の類から体上の行列代数への分解障害を読み取る。局所体では後者の障害を一つの有理数の剰余類で測れる。次講の双対性では一次の類を組み合わせて、この二次の値を得る。

直接前提：[GCO3](../GCO3/index.md)、[ANF15](../../ANF/ANF15/index.md)。GCO3 を通じて GCO1・IWA18・ANF14 の結果を用いる。本講の体の乗法群は離散係数として扱い、コホモロジーは連続余鎖で計算する。係数の演算を積で書く場合、余境界の加法式は積と逆元に読み替える。

## 1. べき根の選択のずれ

体 $K$ の分離閉包を $K^s$、絶対 Galois 群を $G_K=\operatorname{Gal}(K^s/K)$ とする。整数 $n\ge 1$ が $K$ で可逆、すなわち標数が正ならその標数が $n$ を割らないと仮定する。

$a\in K^\times$ に対して $x^n=a$ の解は重根を持たず、$K^s$ に全て存在する。二つの解の比は $n$ 乗して1になる。そこでそのような比全体を係数加群にし、根の選択のずれだけを記録したい。

これは [楕円曲線の Kummer 写像](../../IWA/IWA18/index.md#def-iwa18-kummer) と同じ「等分点のずれ」を乗法群で実現する方法である。

<a id="def-gco4-roots"></a>

<!-- formal-statement-start -->
> **定義（1のn乗根のGalois加群）**
>
> 体 $K$ と $K$ で可逆な正整数 $n$ に対し、
>
$$
\mu_n=\{z\in(K^s)^\times:z^n=1\}
$$
>
> に積と $G_K$ の自然な作用を入れた離散連続加群を考える。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco4-roots -->
**定義の確認**： $K=\mathbb Q$、$n=4$ なら $\mu_4=\{1,i,-1,-i\}$。積と逆元で閉じ、各元を固定する部分群は有限拡大 $\mathbb Q(i)$ の固定群を含むので開である。複素共役は $i\mapsto-i$ と作用する。従って係数群は巡回群だが作用は自明とは限らない。
<!-- definition-example-end -->

$a\in K^\times$ の $n$ 乗根 $b$ を選ぶ。$g(a)=a$ だから $g(b)/b$ は $\mu_n$ に属する。これを一次の類へ送ると、$b$ の選び方も $a$ に $n$ 乗元を掛けた違いも忘れることができる。

<a id="thm-gco4-kummer"></a>

<!-- formal-statement-start -->
> **定理（乗法群のKummer同型）**
>
> 体 $K$ と $K$ で可逆な正整数 $n$ に対し、写像
>
$$
K^\times/(K^\times)^n\longrightarrow H^1(G_K,\mu_n),
\quad [a]\longmapsto[g\mapsto g(b)/b],\quad b^n=a
$$
>
> は群同型である。有限分離拡大への制限と可換である。
<!-- formal-statement-end -->

証明の要点は、任意の $\mu_n$ 値の余サイクルを大きな係数群 $(K^s)^\times$ に移すと一つの元の比になることである。これは [乗法的 Hilbert の定理90](../../ANF/ANF14/index.md#thm-anf14-hilbert90) の役割である。

<!-- proof-start -->
### 証明

$g,h\in G_K$ に対し $c(g)=g(b)/b$ とおくと

$$
c(g)g(c(h))=\frac{g(b)}b\frac{gh(b)}{g(b)}
=\frac{gh(b)}b=c(gh).
$$

$b$ は有限分離拡大に属し、その固定群が開なので $c$ は連続である。$b'=bz$、$z\in\mu_n$ なら

$$
c'(g)=c(g)\frac{g(z)}z.
$$

[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の一次では同じ類を与える。

$a$ を $at^n$（$t\in K^\times$）へ変えれば $b$ を $bt$ にして $c$ は変わらない。また $a_1a_2$ の根に $b_1b_2$ を選べば対応する余サイクルは積なので準同型である。

核を調べる。$[c]=0$ ならある $z\in\mu_n$ が存在して $g(b)/b=g(z)/z$。従って $g(b/z)=b/z$ が全ての $g$ で成立し、$b/z\in K^\times$。よって $a=(b/z)^n$。逆に $a=t^n$ なら $b=t\in K^\times$ を選び $c=1$ となる。

全射性では連続余サイクル $c:G_K\to\mu_n$ を取る。[連続コチェインの有限商への因子化](../GCO1/index.md#thm-gco1-finite-factor) を使い、全ての値を含み、作用と余鎖が有限商に因子化するよう有限 Galois 拡大 $E/K$ を選ぶ。

$c$ は $\operatorname{Gal}(E/K)$ の $E^\times$ 値の余サイクルでもある。[乗法的 Hilbert の定理90](../../ANF/ANF14/index.md#thm-anf14-hilbert90) をこの有限拡大に適用すると $b\in E^\times$ があり、$c(g)=g(b)/b$ と書ける。

$c(g)^n=1$ より $g(b^n)=b^n$、従って $a=b^n\in K^\times$。これが求める原像である。

有限分離拡大 $L/K$ を $K^s$ 内に取り、同じ $b$ を使えば $G_L$ での余サイクルは $c$ の制限そのものである。従って制限との可換性も従う。
<!-- proof-end -->

例えば $K=\mathbb Q$、$n=2$、$a=2$ では $b=\sqrt2$。$\sqrt2$ を符号反転する自己同型で $c=-1$ となる。$2$ は有理数の平方ではないから非零類であり、$\mathbb Q(\sqrt2)$ へ制限すると零になる。$\mu_2$ の作用は自明なので余境界は常に1である。

標数 $p$ で $n=p$ とすると、例えば $K=\mathbb F_p(t)$ では $X^p-t$ が非分離であり、その根は分離閉包にない。$\mu_p=\{1\}$ だが $t$ は $t$ 進付値が1なので $p$ 乗元ではない。同型の仮定を外すと、根を選ぶ最初の操作が壊れる。

## 2. 二次の類を代数として読む

行列代数は非可換でも、中心（全ての元と可換な元の集合）はスカラー行列だけであり、零と全体以外の両側イデアルを持たない。体を拡大すると行列代数になるが、元の体上ではそうとは限らない代数を比較したい。そこで中心と両側イデアルについて行列代数と同じ二条件を課す。

<a id="def-gco4-central-simple"></a>

<!-- formal-statement-start -->
> **定義（中心単純代数）**
>
> 体 $K$ 上の有限次元の単位元付き結合的代数 $A$ が、中心 $Z(A)=K1$ を持ち、両側イデアルが $0,A$ のみであるとき、中心単純代数とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco4-central-simple -->
**定義の確認**： $A=M_2(K)$ は次元4で、行列積は結合的、単位元は $I_2$。$E_{ij}$ を位置 $(i,j)$ だけ1の行列とする。

$E_{11}$ と可換なら非対角成分が零、さらに $E_{12}$ と可換なら対角成分が等しいので中心は $KI_2$。

非零両側イデアルの元 $X$ に非零成分 $x_{ij}$ があれば

$$
E_{ki}XE_{jl}=x_{ij}E_{kl}.
$$

スカラーで割って全ての $E_{kl}$ が入るのでイデアルは全体である。
<!-- definition-example-end -->

行列のサイズの違いを忘れるため、中心単純代数 $A,B$ についてある正整数 $r,s$ で $M_r(A)\simeq M_s(B)$ となるとき同じ類とする。これらの類を集め、体上のテンソル積を演算とする群を作る。

<a id="def-gco4-brauer"></a>

<!-- formal-statement-start -->
> **定義（Brauer群）**
>
> 体 $K$ 上の中心単純代数の、行列代数を取ることによる同値類全体を $\operatorname{Br}(K)$ とする。同値条件は、ある正整数 $r,s$ に対し $M_r(A)\simeq M_s(B)$ が $K$ 代数として成立すること。群演算は
>
$$
[A]+[B]=[A\otimes_K B],\qquad
0=[K],\qquad -[A]=[A^{\mathrm{op}}].
$$
>
> $A^{\mathrm{op}}$ は積の順序を反転した代数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco4-brauer -->
**定義の確認**： $M_2(K)$ と $K$ は $r=1,s=2$ で同値なので同じ零類である。

$M_2(K)\otimes_K M_3(K)\simeq M_6(K)$ は基底 $E_{ij}\otimes E_{kl}$ を行列単位 $E_{(i,k),(j,l)}$ に送る同型であり、積の添字条件も一致する。よって零類同士の和も零類。

逆代数 $M_2(K)^{\mathrm{op}}$ は転置により $M_2(K)$ と同型で、逆元も零類である。
<!-- definition-example-end -->

一般にこの同値関係と群演算が成立すること、および次の同定は中心単純代数の構造理論を使う。ここでは The Stacks Project, §59.61, Definition 59.61.3–4, Lemma 59.61.2, Theorem 59.61.6 と、Milne, *Class Field Theory*, Chapter IV §3, Theorem 3.14 を外部入力とする。次の定理により、代数を直接分類する代わりに余サイクルを扱える。

<a id="thm-gco4-brauer-cohomology"></a>

<!-- formal-statement-start -->
> **定理（Brauer群と二次Galoisコホモロジーの同定）**
>
> 任意の体 $K$ について、中心単純代数の Brauer 群と連続二次群コホモロジーの間に自然な群同型がある。
>
$$
\operatorname{Br}(K)\simeq H^2(G_K,(K^s)^\times).
$$
>
> 有限 Galois 拡大 $E/K$ で分解する類の部分群は、インフレーションを通じて $H^2(\operatorname{Gal}(E/K),E^\times)$ と同型である。
<!-- formal-statement-end -->

外部定理の対応の向きを具体化する。有限 Galois 群 $G$ と正規化された二次余サイクル $c:G^2\to E^\times$（$c(1,g)=c(g,1)=1$）に対し、$E$ 上の基底 $u_g$ を取って

$$
(xu_g)(yu_h)=xg(y)c(g,h)u_{gh}
$$

とした交叉積代数の類が対応する。二次の余サイクル条件

$$
g(c(h,k))c(g,hk)=c(g,h)c(gh,k)
$$

は三つの基底元を掛けるときの結合則そのものである。$u'_g=t_g u_g$ と基底を変えると新しい係数は $t_g g(t_h)c(g,h)/t_{gh}$ となる。これは余境界を掛ける操作であり、同じ類を表す理由が見える。一般の同定の全証明は上記文献に委ね、次節で巡回の場合を具体的に計算する。

## 3. 巡回代数とノルム商

$E/K$ を有限巡回 Galois 拡大、$s$ を生成元、$d=[E:K]$ とする。生成元に対応する記号 $u$ を用い、$u$ が係数を通過するとき $s$ が作用し、$d$ 回掛けると $a\in K^\times$ に戻る代数を作る。

<a id="def-gco4-cyclic-algebra"></a>

<!-- formal-statement-start -->
> **定義（巡回代数）**
>
> 次数 $d$ の巡回 Galois 拡大 $E/K$、生成元 $s$、$a\in K^\times$ に対し、巡回代数 $(E/K,s,a)$ は左 $E$ ベクトル空間
>
$$
A=\bigoplus_{j=0}^{d-1}Eu^j
$$
>
> に積 $ux=s(x)u$（$x\in E$）および $u^d=a$ を入れた代数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco4-cyclic-algebra -->
**定義の確認**： $E=\mathbb Q_3(i)$、$i^2=-1$、$s(i)=-i$、$a=3$ とする。$E\oplus Eu$ に $u^2=3,ui=-iu$ を入れる。積は
$$
(x+yu)(z+wu)=xz+3y s(w)+(xw+y s(z))u.
$$
係数は全て $E$ にあり閉じている。$u^2i=3i$ と $u(ui)=u(-iu)=iu^2=3i$ が一致する。一般の結合則は直後の定理の証明で、全基底元について確かめる。この代数の $K$ 次元は4である。
<!-- definition-example-end -->

<a id="thm-gco4-cyclic-norm"></a>

<!-- formal-statement-start -->
> **定理（巡回代数とノルム商）**
>
> 有限巡回 Galois 拡大 $E/K$、生成元 $s$ に対し、対応
>
$$
K^\times/N_{E/K}(E^\times)\longrightarrow
\ker(\operatorname{Br}(K)\to\operatorname{Br}(E)),
\quad [a]\longmapsto[(E/K,s,a)]
$$
>
> は群同型である。特に巡回代数の類が零であることと $a$ がノルムであることは同値である。
<!-- formal-statement-end -->

$u^d=a$ による桁上がりが二次余サイクルを作る。$u$ を $bu$ へ取り替えると $a$ がノルム倍される。この二つを用いて、[巡回群のTateコホモロジーの周期性](../GCO3/index.md#thm-gco3-periodicity) で現れた抽象的な商を具体的な代数として実現する。

<!-- proof-start -->
### 証明

$0\le i,j<d$ とし、$[i+j]_d$ を法 $d$ の最小非負剰余とする。基底積は
$$
u^iu^j=c_a(s^i,s^j)u^{[i+j]_d},\qquad
c_a(s^i,s^j)=a^{\lfloor(i+j)/d\rfloor}.
$$

$a$ は固定元なので作用で変わらない。整数 $i,j,k$ がいずれも $0,\ldots,d-1$ にあるとき

$$
\left\lfloor\frac{i+j}{d}\right\rfloor+
\left\lfloor\frac{[i+j]_d+k}{d}\right\rfloor
=\left\lfloor\frac{i+j+k}{d}\right\rfloor
$$

であり、$j+k$ から先に計算しても同じ右辺になる。よって $c_a$ は二次余サイクルで、正規化条件も満たす。前節の交叉積の式から結合則が従い、$u^0$ が単位元となる。外部入力である [Brauer群と二次Galoisコホモロジーの同定](#thm-gco4-brauer-cohomology) の交叉積構成により、これは $E$ で分解する中心単純代数である。

$c_{ab}=c_ac_b$ より対応は準同型。$u'=bu$ と変えると $u'x=s(x)u'$ が保たれ、

$$
(u')^d=b\,s(b)\cdots s^{d-1}(b)u^d
=N_{E/K}(b)a
$$

となる。特に $a=N(b)$ の場合はパラメータ1の代数で $u$ を $bu$ へ変えればよいので $[c_a]=0$。

次数 $d=1$ ならノルムは恒等、相対群は零なので結論は成立する。以下 $d\ge2$ とする。逆に $[c_a]=0$ とする。ある正規化一次余鎖 $t_i\in E^\times$（$t_0=1$）により
$$
c_a(s^i,s^j)=t_i s^i(t_j)/t_{[i+j]_d}
$$
となる。$j=1$ として $i=0,\ldots,d-1$ の式を全て掛けると、左辺は最後の項だけが $a$、右辺の $t_i$ の比は添字が一巡して相殺される。従って $a=\prod_{i=0}^{d-1}s^i(t_1)=N(t_1)$。

全射性も確認する。任意の正規化二次余サイクル $c$ の交叉積で $u=u_s$ と置く。$u^j$ は $u_{s^j}$ の非零 $E$ 倍だから新しい基底になる。

$u^d=a\in E^\times$ であり、$u^d$ は $u$ と可換なので $s(a)=a$。従って $a\in K^\times$。新基底での積は上記の桁上がりの式となり、基底変更は余境界を掛けるだけなので $[c]=[c_a]$。

任意の二次余サイクルは正規化できる。余サイクル条件に単位元を代入すると

$$
c(1,g)=c(1,1),\qquad c(g,1)=g(c(1,1)).
$$

従って $t_0=c(1,1)^{-1}$ の一次余鎖の余境界を掛ければ両者が1になる。

以上と [二次Galoisコホモロジーとの同定](#thm-gco4-brauer-cohomology) により結論を得る。
<!-- proof-end -->

$K=\mathbb Q_3$、$E=K(i)$ は [非分岐局所拡大の Frobenius](../../ANF/ANF15/index.md#prop-anf15-frobenius-lift) の例にある非分岐二次拡大である。[非分岐ノルム商](../../ANF/ANF15/index.md#prop-anf15-unramified-norm-quotient) から $N(E^\times)=3^{2\mathbb Z}\mathbb Z_3^\times$。従って $a=3$ の代数の類は非零、$a=9$ の類は零、$a=2$ の類も零である。一次の Hilbert 90 の消滅と二次の非零類は矛盾しない。

## 4. 局所体で二次の障害を一つの数にする

以下、局所体は有限剰余体を持つ非 Archimedes 完備離散付値体とする。付値 $v_K:K^\times\to\mathbb Z$ は一様化元 $\pi_K$ に対し $v_K(\pi_K)=1$ と正規化する。有理数を整数の差で同一視した加法群 $\mathbb Q/\mathbb Z$ では、例えば $1/3$ と $4/3$ は同じ元であり、$1/3$ の位数は3である。

$K/\mathbb Q_p$ が有限拡大なら、[非分岐局所拡大の Frobenius](../../ANF/ANF15/index.md#prop-anf15-frobenius-lift) により非分岐 $d$ 次拡大には標準の生成元がある。[非分岐ノルム商](../../ANF/ANF15/index.md#prop-anf15-unramified-norm-quotient) では付値を $d$ で割った余りが障害を表した。

従って巡回代数の類に $v_K(a)/d$ を対応させたい。次の外部定理は正標数の局所体も含み、この対応を Brauer 群全体へ拡張する。

<a id="thm-gco4-local-invariant"></a>

<!-- formal-statement-start -->
> **定理（局所不変写像）**
>
> 非 Archimedes 局所体 $K$ には群同型
>
$$
\operatorname{inv}_K:\operatorname{Br}(K)\longrightarrow\mathbb Q/\mathbb Z
$$
>
> がある。$E/K$ が非分岐 $d$ 次拡大、$F$ が算術的 Frobenius なら、巡回代数の類に対して
>
$$
\operatorname{inv}_K([(E/K,F,a)])=
\frac{v_K(a)}d+\mathbb Z
$$
>
> と正規化される。有限分離拡大 $L/K$ に対し
>
$$
\operatorname{inv}_L(\operatorname{res}_{L/K}\alpha)
=[L:K]\operatorname{inv}_K(\alpha)
$$
>
> が成立する。
<!-- formal-statement-end -->

局所不変写像の存在・同型性と一般の制限公式は外部定理とする。出典は Kedlaya, *Class Field Theory*, online notes, Theorem 4.1.12, §4.2 Remark 4.2.8, Lemma 4.2.20, Proposition 4.2.22、および Sharifi, *Algebraic Number Theory*, §9.1, Proposition 9.1.7, Theorem 9.1.13, Proposition 9.1.10。前二節の交叉積の規約と算術的 Frobenius を採用するので、非分岐の式の符号は正である。

規格化を余サイクルから確認する。非分岐拡大では $v_E(a)=v_K(a)$。桁上がり余サイクル $c_a$ に付値を適用すると整数値の余サイクル $v_K(a)\lfloor(i+j)/d\rfloor$ となる。$\mathbb Z$ への接続写像（$0\to\mathbb Z\to\mathbb Q\to\mathbb Q/\mathbb Z\to0$）で、$F^i$ を $i v_K(a)/d+\mathbb Z$ に送る準同型を持ち上げると、微分は

$$
\frac{jv_K(a)}d-\frac{[i+j]_d v_K(a)}d+
\frac{i v_K(a)}d
=v_K(a)\left\lfloor\frac{i+j}d\right\rfloor.
$$

従って $F$ での値は $v_K(a)/d+\mathbb Z$ になる。非分岐拡大では $v_E|_K=v_K$ であり、$b\in E^\times$ の各共役の付値は等しい。従って

$$
v_K(N_{E/K}(b))=\sum_{j=0}^{d-1}v_E(F^j(b))=d\,v_E(b).
$$

よって $a$ をノルム倍しても値は変わらない。逆に値が零なら、引用した同型の単射性により Brauer 類は零であり、[巡回代数とノルム商](#thm-gco4-cyclic-norm) により $a$ はノルムである。

一般の局所体上の全 Brauer 類が非分岐層から来ることは引用定理の深い部分であり、有限巡回群の周期性だけからは従わない。

<a id="thm-gco4-corestriction"></a>

<!-- formal-statement-start -->
> **命題（局所不変写像と余制限）**
>
> 非 Archimedes 局所体の有限分離拡大 $L/K$ と $\beta\in\operatorname{Br}(L)$ に対し、余制限は
>
$$
\operatorname{inv}_K(\operatorname{cor}_{L/K}\beta)
=\operatorname{inv}_L(\beta)
$$
>
> を満たす。
<!-- formal-statement-end -->

余制限では次数をさらに掛けない。制限と余制限の合成が次数倍になることを、制限の全射性と組み合わせれば確認できる。

<!-- proof-start -->
### 証明

$m=[L:K]$ とする。$\mathbb Q/\mathbb Z$ での $m$ 倍写像は全射である。実際 $r+\mathbb Z$ の原像に $r/m+\mathbb Z$ を取れる。

[局所不変写像](#thm-gco4-local-invariant) を適用すると、制限はこの全射と対応するので $\operatorname{res}_{L/K}$ も全射。従って $\beta=\operatorname{res}_{L/K}\alpha$ となる $\alpha$ を選ぶ。

[GCO1の制限と余制限の合成](../GCO1/index.md#thm-gco1-transfer-composition) を $G_L\subset G_K$、係数 $(K^s)^\times$、次数2に適用する。開部分群の指数は $m$ なので $\operatorname{cor}\operatorname{res}\alpha=m\alpha$。従って

$$
\operatorname{inv}_K(\operatorname{cor}\beta)
=m\operatorname{inv}_K(\alpha)
=\operatorname{inv}_L(\operatorname{res}\alpha)
=\operatorname{inv}_L(\beta).
$$
<!-- proof-end -->

例えば $\operatorname{inv}_K(\alpha)=1/6+\mathbb Z$、$[L:K]=4$ なら制限は $4/6=2/3+\mathbb Z$、その余制限も $2/3+\mathbb Z$。合成は確かに元の4倍である。分解条件は $m/6$ が整数となることであり、制限が零になる最小の拡大次数は6である（非分岐6次拡大が存在する）。

## 5. 演習と詳細解答

### GCO4-A01 べき根の変更

- Level: A

$a\in K^\times$、$b^n=a$ とする。$z\in\mu_n$ を用いて根を $bz$ に変えるとき、余サイクルの比を求めよ。

<!-- solution-start -->
**詳細解答。** $g(bz)/(bz)=(g(b)/b)(g(z)/z)$ だから比は $g(z)/z$。これは係数 $\mu_n$ の一次余境界である。[乗法群のKummer同型](#thm-gco4-kummer) の類は変わらない。
<!-- solution-end -->

### GCO4-A02 有理数の平方類

- Level: A

$\mathbb Q^\times/(\mathbb Q^\times)^2$ で $18$ と $2$ の類を比較し、$\mathbb Q(\sqrt2)$ への制限を求めよ。

<!-- solution-start -->
**詳細解答。** $18=2\cdot3^2$ だから両者の類は同じ。$2$ 進付値が1なので $2$ は有理数の平方ではなく、類は非零である。

$L=\mathbb Q(\sqrt2)$ では $\sqrt{18}=3\sqrt2\in L$。従って [乗法群のKummer同型](#thm-gco4-kummer) の余サイクルは $G_L$ 上で $g(3\sqrt2)/(3\sqrt2)=1$ となる。
<!-- solution-end -->

### GCO4-A03 行列代数の類

- Level: A

$M_2(K)$ と $M_3(K)$ が同じ Brauer 類を持つことを具体的な行列サイズから確認せよ。

<!-- solution-start -->
**詳細解答。** $M_3(M_2(K))\simeq M_6(K)\simeq M_2(M_3(K))$。ブロック行列の各成分を通常の6行6列の行列に並べれば、ブロック積は通常の行列積と一致する。[Brauer群](#def-gco4-brauer) の同値条件に $r=3,s=2$ を代入できる。両方とも $K$ と同値なので零類である。
<!-- solution-end -->

### GCO4-A04 非分岐の局所不変量

- Level: A

$E/K$ を非分岐5次拡大、$F$ を算術的 Frobenius とする。$a=\pi_K^{-2}u$、$u\in\mathcal O_K^\times$ の巡回代数の局所不変量と類の位数を求めよ。

<!-- solution-start -->
**詳細解答。** $v_K(u)=0$ なので $v_K(a)=-2$。[局所不変写像](#thm-gco4-local-invariant) で $d=5$ として $-2/5+\mathbb Z=3/5+\mathbb Z$。整数 $k>0$ について $3k/5$ が整数となる最小の $k$ は5なので類の位数も5である。
<!-- solution-end -->

### GCO4-B01 標数の仮定が必要な理由

- Level: B

$K=\mathbb F_3(t)$、$n=3$ で、乗法群のKummer同型の結論が成立しないことを示せ。

<!-- solution-start -->
**詳細解答。** 標数3で $X^3-1=(X-1)^3$ だから $\mu_3=\{1\}$、従って $H^1(G_K,\mu_3)=0$。

一方、任意の $b\in K^\times$ について $v_t(b^3)=3v_t(b)$ だが $v_t(t)=1$。よって $t$ の類は非零で、左辺は零群ではない。

$X^3-t$ は導関数が零で、根は純非分離拡大を作る。分離閉包から根を選ぶという [乗法群のKummer同型](#thm-gco4-kummer) の出発点が成り立たない。
<!-- solution-end -->

### GCO4-B02 巡回代数のパラメータ変更

- Level: B

次数3の巡回拡大 $E/K$ の生成元を $s$ とし、$(E/K,s,a)$ の生成記号を $u$ とする。$b\in E^\times$ に対し $(bu)^3$ を求め、ノルム倍したパラメータとの関係を説明せよ。

<!-- solution-start -->
**詳細解答。** $ub=s(b)u$ より
$$
(bu)^2=bs(b)u^2,\qquad
(bu)^3=bs(b)s^2(b)u^3=N_{E/K}(b)a.
$$
また $(bu)x=bs(x)u=s(x)(bu)$。$1,bu,(bu)^2$ は $1,u,u^2$ のそれぞれ非零 $E$ 倍だから基底になる。従って $(E/K,s,aN(b))$ から元の代数への写像で生成記号を $bu$ に送ると、積の関係を保存し全単射となる。[巡回代数とノルム商](#thm-gco4-cyclic-norm) の具体的な代表変更である。
<!-- solution-end -->

### GCO4-B03 桁上がり余サイクルの検算

- Level: B

$d=4$、$i=3,j=2,k=3$ に対し $c_a$ の二次余サイクル条件の両辺を計算せよ。

<!-- solution-start -->
**詳細解答。** $[i+j]_4=1$、$[j+k]_4=1$。$a$ は固定元なので
$$
c_a(s^i,s^j)c_a(s^{[i+j]_4},s^k)
=a^1 a^1=a^2.
$$
他方
$$
s^i(c_a(s^j,s^k))c_a(s^i,s^{[j+k]_4})
=a^1a^1=a^2.
$$
両辺の指数は $\lfloor(3+2+3)/4\rfloor=2$ と一致する。これは [巡回代数とノルム商](#thm-gco4-cyclic-norm) の証明の結合則の具体例である。
<!-- solution-end -->

### GCO4-B04 制限と余制限の違い

- Level: B

$L/K$ が次数6の有限分離局所拡大で、$\operatorname{inv}_K(\alpha)=5/12+\mathbb Z$ とする。制限とその余制限を求めよ。また制限の核の位数を求めよ。

<!-- solution-start -->
**詳細解答。** [局所不変写像](#thm-gco4-local-invariant) より制限は $6\cdot5/12=5/2=1/2+\mathbb Z$。[局所不変写像と余制限](#thm-gco4-corestriction) より余制限も $1/2+\mathbb Z$。

制限の核は $6r\in\mathbb Z$ となる剰余類全体、すなわち $j/6+\mathbb Z$（$j=0,\ldots,5$）の6元である。余制限は [局所不変写像](#thm-gco4-local-invariant) による座標表示では恒等写像なので、単射かつ全射である。
<!-- solution-end -->

### GCO4-C01 ノルム商・局所不変量・塔の整合性

- Level: C

$K/\mathbb Q_p$ を有限拡大、$E/K$ を非分岐12次拡大、$F$ を算術的 Frobenius とし、$a=\pi_K^8u$（$u$ は単元）とする。$\alpha=[(E/K,F,a)]$ とおく。

1. $\alpha$ の局所不変量と位数を求め、$a$ がノルムか判定せよ。
2. $L/K$ を非分岐4次拡大、$T/L$ を非分岐3次拡大とするとき、各制限の不変量を求めよ。
3. $\operatorname{res}_{L/K}\alpha$ を余制限して $\alpha$ と比較せよ。
4. $L$ における制限類の巡回代数表示を、$E/L$ の Frobenius と付値を用いて直接確認せよ。

<!-- solution-start -->
**詳細解答。**

第1問。[非分岐ノルム商](../../ANF/ANF15/index.md#prop-anf15-unramified-norm-quotient) によればノルムの付値は12の倍数であり、8は該当しない。[局所不変写像](#thm-gco4-local-invariant) から $\operatorname{inv}_K(\alpha)=8/12=2/3+\mathbb Z$。$k(2/3)$ が整数になる最小の正整数は3なので位数3。

第2問。制限公式の次数に4、次に3を代入する。
$$
\operatorname{inv}_L(\operatorname{res}\alpha)=
4\cdot 2/3=2/3+\mathbb Z,\qquad
\operatorname{inv}_T(\operatorname{res}\operatorname{res}\alpha)=
3\cdot 2/3=0+\mathbb Z.
$$
同型性から $T$ で零類となる。

第3問。[局所不変写像と余制限](#thm-gco4-corestriction) より余制限の不変量は $2/3+\mathbb Z$。これは元の不変量と等しいが、一般に合成は恒等ではない。本例では $4\alpha-\alpha=3\alpha=0$ だから一致する。

第4問。非分岐拡大の一意性から $L\subset E$ と取れる。$E/L$ の次数は3で、Frobenius は $F^4$ である。$G_{E/L}$ への桁上がり余サイクルの制限では $i=4i',j=4j'$（$0\le i',j'<3$）だから
$$
\left\lfloor\frac{4i'+4j'}{12}\right\rfloor
=\left\lfloor\frac{i'+j'}3\right\rfloor.
$$
従って制限類は [巡回代数とノルム商](#thm-gco4-cyclic-norm) の $(E/L,F^4,a)$ に対応する。$L/K$ が非分岐なので $v_L(a)=v_K(a)=8$。不変量は $8/3=2/3+\mathbb Z$ で第2問と一致する。この計算では非分岐性を使ったが、一般の分岐拡大でも次数倍になることは [局所不変写像](#thm-gco4-local-invariant) の引用定理で保証される。
<!-- solution-end -->

## 6. まとめと次講

乗法群の Kummer 類はべき根のずれを記録する。Brauer 類は二次の余サイクルを代数の積の障害として読む方法を与え、局所体ではその値が $\mathbb Q/\mathbb Z$ に落ちる。制限は拡大次数倍、余制限は値を保存する。次講 GCO5 では有限加群とその双対のコホモロジーを組み合わせて、この局所不変量へ送る。

## 参考文献

- [The Stacks Project, §59.61 Brauer groups](https://stacks.math.columbia.edu/tag/03R1), Theorem 59.61.6（同定）および Definition 59.61.3–4。
- [J. S. Milne, Class Field Theory](https://www.jmilne.org/math/CourseNotes/cft.html), v4.03 (2020), Chapter IV §3, Theorem 3.14（交叉積と有限相対 Brauer 群）。
- [K. S. Kedlaya, Class Field Theory, §4.1](https://kskedlaya.org/cft/sec_localrecip.html), Theorem 4.1.12、および [§4.2](https://kskedlaya.org/cft/sec_localcomp.html), Remark 4.2.8, Lemma 4.2.20, Proposition 4.2.22。
- [R. Sharifi, Algebraic Number Theory, Chapter 9](https://www.math.ucla.edu/~sharifi/notes/algnum-ch09.html), §9.1（局所不変量の構成と基礎体変更）。
