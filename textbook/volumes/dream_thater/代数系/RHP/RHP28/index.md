# RHP28 H²の位数・生成元数・指数

## 1. 位数を二つの費用に分ける

[局所消失群の有限集合による表示](../RHP24/index.md#prop-rhp24-sha-kernel)では局所制限の核を調べた。今度は別の経路で、大域の二次コホモロジー群の位数を上から抑える方法を学ぶ。RHP24の核は一次コホモロジー群の部分群であり、本講の二次群の部分群と直接同一視するわけではない。両者を結ぶには双対性と局所条件の照合が別に必要になる。有限群の位数を直接計算する代わりに、何個の元で生成できるかと、各元の位数がどこまで大きくなり得るかを別々に評価する。

Adriazola の[固定稿 §17.4.3](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex)は、この方法を偶数次の代数的K群に適用する代替論証を提案している。

以下では全虚数体（実数への体埋め込みがない数体）$L$、次数 $d=[L:\mathbb Q]$、判別式の絶対値 $D=|\Delta_L|$、素数 $p$、$p$ の上の全有限素点の集合 $S$ を用いる。

奇素数なら $\mu_p\subset L$、$p=2$ なら $\mu_4\subset L$ と仮定する。ここで $\mu_m$ は代数閉包内の1の $m$ 乗根の群である。

$G_{L,S}$ は $S$ の外で不分岐な最大Galois拡大のGalois群とする。$\mathbb Z_p=\varprojlim_{n\ge1}\mathbb Z/p^n$ は $p$ 進整数環で、元は還元と両立する剰余類の列である。円分指標 $\chi_p$ は各 $p^n$ 乗根へのGalois作用の指数を両立する単元として記録する。

正整数 $e$ に対し、[Tate twist](../RHP24/index.md#def-rhp24-tate-twist) の整数係数版 $\mathbb Z_p(e+1)$ は、$\mathbb Z_p$ の階数1の加群に $g\cdot x=\chi_p(g)^{e+1}x$ と作用させるものとする。$H^j(G_{L,S},-)$ は連続Galoisコホモロジー（$j$ はコチェイン次数）を表し、整数係数には $p$ 進位相を入れる。次の記号を用いる。

$$
A=H^2(G_{L,S},\mathbb Z_p(e+1)),\quad
u=2ed,\quad Y=\log(2D)
$$

対数は自然対数である。目標は絶対定数 $C_K$ による

$$
\log|A|\le \exp(u^{C_K}Y)
$$

という一様上界である。固定稿の後半では指数を整数ホモロジーから抑える。本講では前半の比較と生成元数の評価を組み立て、何を後半で示せばよいかを特定する。

## 2. 有限群の位数を指数から抑える

有限Abel $p$ 群とは位数が $p$ の冪である可換群である。一般の有限Abel $p$ 群をこの節では $B$ と書く。加法表記を使い、$pB=\{pb:b\in B\}$、$B[p]=\{b\in B:pb=0\}$ とする。$B/pB$ は $p$ 倍が零になるので、整数倍を $p$ で割った余りによって定めた $\mathbb F_p$ 上のベクトル空間である。指数とは全ての元を零にする最小の正整数をいう。有限Abel $p$ 群なら指数は $p^a$ の形をしている（自明群では1）。

例えば本節だけの模型 $B=\mathbb Z/9\oplus\mathbb Z/3$ を考える。$3B=\{(0,0),(3,0),(6,0)\}$ である。両成分を法3で還元する写像

$$
B\longrightarrow\mathbb F_3^2,\qquad
(x,y)\longmapsto(x\bmod3,y)
$$

は全射で、核はちょうど $3B$ である。従って商 $B/3B$ は $\mathbb F_3^2$ と同型になり、標準基底の持ち上げ二つで生成できる。二つの標準生成元のうち第1成分は9倍で初めて零となり、第2成分は3倍で零になるので指数は9である。位数は27であって指数9とは異なる。

<a id="prop-rhp28-generator-exponent"></a>

<!-- formal-statement-start -->
> **命題（生成元数と指数による位数評価）**
>
> 有限Abel $p$ 群 $B$ と整数 $a\ge0$ について $p^aB=0$ とする。$r=\dim_{\mathbb F_p}(B/pB)$ は $B$ の最小生成元数に等しく、
>
$$
|B|\le p^{ar}
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

商の基底を持ち上げる。持ち上げで生成できなかった部分はさらに $p$ で割り、それを $a$ 回繰り返せば零になる。

<!-- proof-start -->
### 証明

$B/pB$ の基底の持ち上げを $b_1,\ldots,b_r$ とし、その生成する部分群を $C$ とする。任意の $b\in B$ の商での像を基底表示すると、ある $0\le t_j<p$ と $b'\in B$ によって

$$
b=\sum_{j=1}^r t_jb_j+pb'
$$

と書ける。従って $B=C+pB$。商 $B/C$ では $B/C=p(B/C)$ なので、繰り返して $B/C=p^a(B/C)=0$。すなわち $C=B$ である。逆に $B$ を生成する任意の元の組は $B/pB$ を張るから、少なくとも $r$ 個必要である。

各 $b_j$ は $p^a$ 倍で零になるので、次の写像は剰余類の代表元によらず定まり、全射である。

$$
(\mathbb Z/p^a)^r\longrightarrow B,\qquad
(t_j)_j\longmapsto\sum_j t_jb_j.
$$

左辺の位数は $p^{ar}$ であり、全射から上界を得る。$a=0$ では $B=0$、$r=0$ で同じ式が成立する。
<!-- proof-end -->

先ほどの群では $r=2,a=2$ なので上界81を得る。一方、$\mathbb Z/p^a$ は生成元数が常に1でも $a$ とともに大きくなる。生成元数だけでは位数の上界にならない。

## 3. 整数係数の群とK群を比べる

$R=\mathcal O_L[1/p]$ は $p$ の冪を分母に許した整数環であり、$X=\operatorname{Spec}R$ は整数環のスペクトルから $S$ を取り除いたものに当たる。

各整数 $n\ge1$ に対し、

$$
M_n=(\mathbb Z/p^n)(e+1)
$$

は整数係数を $p^n$ で還元した有限離散加群とする。対応するエタール層は [有限係数のTate twist](../../ETO/ETO5/index.md#def-eto5-tate-twist) により

$$
\mu_{p^n}^{\otimes(e+1)}
$$

である（テンソル積は $\mathbb Z/p^n$ 上）。$H^j_{\mathrm{et}}$ はエタールコホモロジーを表す。

ここで算術的な $X$ に対する整数係数の記法 $H^j_{\mathrm{et}}(X,\mathbb Z_p(e+1))$ は、有限係数の導来大域切断 $R\Gamma_{\mathrm{et}}(X,M_n)$ の可算逆系に導来逆極限を取った複体の $j$ 次コホモロジーを指す。これは普通の層の逆極限のコホモロジーを取るという意味ではない。[導来逆極限のコホモロジー完全列](../../ETO/ETO8/index.md#thm-eto8-milnor) によって次数2で通常の群の逆極限と一致する条件をこれから確かめる。

比較の相手である代数的K理論は、環上の可逆行列の安定化などから得られる不変量である。正次数の群 $K_j(T)$ を得るためには、環 $T$ の一般線形群を $g\mapsto\operatorname{diag}(g,1)$ でつないだ安定群の分類空間に plus 構成（ホモロジーを保ちながら[基本群](../../../幾何系/ATOP/ATOP4/index.md#def-atop4-fundamental-group)を完全正規部分群で割る操作。完全とは、その部分群の元 $x,y$ から作る $xyx^{-1}y^{-1}$ 全体で生成される群が部分群自身に等しいことをいう）を施し、その $j$ 次ホモトピー群（基点を保つ $j$ 次元球面からの写像のホモトピー類の群）を取る。

詳しい構成は [Weibel, The K-book, Chapter IV](https://sites.math.rutgers.edu/~weibel/Kbook.html) を参照する。本講ではK群そのものを構成するのではなく、偶数次の群の $p$ 部分（$p$ の冪で零になる元の部分群）とコホモロジーをつなぐ外部定理を使う。指数を評価するために環を $\mathcal O_L$ に戻せることが重要である。

<a id="prop-rhp28-even-k-comparison"></a>

<!-- formal-statement-start -->
> **命題（有限係数比較と逆極限による偶数次K群との同定）**
>
> $L$ を全虚数体、$p$ を素数、$S$ を $p$ の上の全素点とする。奇 $p$ で $\mu_p\subset L$、$p=2$ で $\mu_4\subset L$ とする。$e\ge1$ とし、$R=\mathcal O_L[1/p]$、$X=\operatorname{Spec}R$ と置く。Schmidt の有限係数比較と Weibel の偶数次K群の比較を用いると、
>
$$
H^2(G_{L,S},\mathbb Z_p(e+1))
\simeq H^2_{\mathrm{et}}(X,\mathbb Z_p(e+1))
\simeq K_{2e}(\mathcal O_L)\{p\}
$$

> は有限Abel $p$ 群である。右端の $\{p\}$ は $p$ 部分を表す。
<!-- formal-statement-end -->

### 証明の見取り図

係数の比較を各 $n$ で行い、遷移写像との可換性を使って逆極限を取る。逆極限によって余分な項が生じないことを確認した後、K群との比較を適用する。

<!-- proof-start -->
### 証明

外部入力は [Schmidt, Rings of integers of type K(pi,1), Proposition 2.3 とその証明](https://www.mathi.uni-heidelberg.de/~schmidt/papers/kpi1.pdf) である。全 $p$ 上素点を除き、奇 $p$ または全虚数体である場合に、最大 pro-$p$ 商（有限 $p$ 群の逆極限として表される商）に作用が因子化する離散 $p$ 捩れ係数に対して、大域Galoisコホモロジーとエタールコホモロジーの自然な比較を与える。

$M_n$ の作用は円分指標を $(\mathbb Z/p^n)^\times$ に還元してから $(e+1)$ 乗したものである。

奇 $p$ なら $\mu_p\subset L$ からその還元は1を法 $p$ で満たす。核 $1+p\mathbb Z/p^n$ は位数 $p^{n-1}$ の群である。

$p=2$ なら全単元群自体の位数が $2^{n-1}$ であり、$\mu_4\subset L$ の仮定の下では $n\ge2$ で1を法4で満たす。

従っていずれも作用は有限 $p$ 群を通る。円分拡大は $p$ の上以外で不分岐なので、指定した $G_{L,S}$ 上の加群である。全虚数体なので実素点の追加修正は不要である。よって全 $n\ge1$ で自然な同型

$$
H^j(G_{L,S},M_n)\simeq H^j_{\mathrm{et}}(X,M_n)
$$

を得る。

次に次数1の有限性を示す。$M_1$ は自明な一次元 $\mathbb F_p$ 表現である。$\mu_p\subset L$ は $p=2$ でも成立する。原始 $p$ 乗根 $\zeta$ を選ぶと、$\bar a\mapsto\zeta^a$ は加法を乗法へ移す全単射で、両辺のGalois作用が自明だから $M_1\simeq\mu_p$ となる。

ここで $R^\times$ は $R$ の単元群、$(R^\times)^p$ はその $p$ 乗の像とする。

$\operatorname{Pic}(X)$ は可逆層の同型類をテンソル積で足す群であり、[Picard群とエタール1次コホモロジー](../../ETO/ETO5/index.md#thm-eto5-picard-comparison) で学んだ群である。アーベル群 $C$ の $C[p]$ は $p$ 倍写像の核を表す。

[Kummer列の低次コホモロジー](../../ETO/ETO5/index.md#thm-eto5-kummer-cohomology) の第一列をこの $X$ と可逆な整数 $p$ に適用すると

$$
0\to R^\times/(R^\times)^p
\to H^1_{\mathrm{et}}(X,\mu_p)
\to\operatorname{Pic}(X)[p]\to0.
$$

左端の有限性は単数群の有限生成性から確認できる。実際、$R^\times$ の各素点での付値の写像先は $\mathbb Z^{|S|}$、核は整数環の単数群であり、[Dirichletの単数定理](../../ANF/ANF7/index.md#thm-anf7-dirichlet-unit)によって後者は有限生成である。

像も有限生成なので $R^\times$ は有限生成となり、$p$ 乗による商は有限である。

右端は [Minkowskiの類群の有限性](../../ANF/ANF6/index.md#thm-anf6-minkowski-class-bound) により有限なイデアル類群の商の部分群であり有限である（次節で商の理由を説明する）。従って中間も有限。

$n>1$ では $0\to M_1\to M_n\to M_{n-1}\to0$ を用いる。左の写像は $p^{n-1}$ 倍の持ち上げ、右は還元である。

次数1の長完全列の中央の核は左の有限群の像で、像は右の有限群の部分群となる。帰納法により全 $n$ で次数1の群は有限となる。

固定した $n$ に対する後段からの像は有限群の降下列なので安定する。[Mittag–Leffler条件による一次導来逆極限の消滅](../../ETO/ETO8/index.md#thm-eto8-ml-vanishing) により、Galois側とエタール側のどちらでも $\varprojlim^1_n H^1(-,M_n)=0$ となる。

Galois側では $C^j_n=C^j_{\mathrm{cont}}(G_{L,S},M_n)$ とする。各還元 $M_{n+1}\to M_n$ の有限離散集合としての切断とコチェインを合成すれば連続な持ち上げになるので、各次数の $C^j_{n+1}\to C^j_n$ は全射である。従って [Mittag–Leffler条件による消滅](../../ETO/ETO8/index.md#thm-eto8-ml-vanishing) により各次数で導来逆極限の余分な項が消え、通常の極限複体が導来逆極限を表す。両立する連続な座標写像は逆極限への連続写像を定めるため、この通常の極限複体は整数係数の連続コチェイン複体である。

両側の複体をそれぞれ $C^\bullet_n$ と書けば、[導来逆極限のコホモロジー完全列](../../ETO/ETO8/index.md#thm-eto8-milnor) の次数2は

$$
0\to\varprojlim\nolimits^1_n H^1(C^\bullet_n)
\to H^2(R\varprojlim_n C^\bullet_n)
\to\varprojlim_n H^2(C^\bullet_n)\to0
$$

となる。左端が零なので右の写像は同型である。有限係数の比較は還元に関して自然であり、互換列同士を対応させる。従って

$$
H^2(G_{L,S},\mathbb Z_p(e+1))
\simeq\varprojlim_n H^2(G_{L,S},M_n)
\simeq\varprojlim_n H^2_{\mathrm{et}}(X,M_n)
\simeq H^2_{\mathrm{et}}(X,\mathbb Z_p(e+1)).
$$

最後に [Weibel, The K-book, VI.8, Theorem 8.2 および Theorem 8.4](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf) を引用する。数体の整数環に対し、奇素数、または全虚数体での素数2について、正偶数次数のK群を次のように同定する。

$$
K_{2e}(\mathcal O_L)_{(p)}
\simeq H^2_{\mathrm{et}}(X,\mathbb Z_p(e+1)).
$$

ここでは全虚数体、$e\ge1$ の仮定を満たす。引用元の添字 $(p)$ は素数 $p$ での局所化を表す。

正偶数次の整数環のK群は有限であるため、その局所化は $p$ 部分 $K_{2e}(\mathcal O_L)\{p\}$ と同型になる。実際、有限群を素数ごとの部分へ分けると、$p$ と異なる素数の部分はその素数を可逆にした時点で消え、$p$ 部分では $p$ と互いに素な整数倍はすでに可逆である。

従って右端は有限Abel $p$ 群となる。
<!-- proof-end -->

例として $L=\mathbb Q(i)$ で $p=2,e=1$ とすれば $\mu_4\subset L$、$S$ は2上の一素点、$X$ の環は $\mathbb Z[i,1/2]$ であり、比較相手は $K_2(\mathbb Z[i])\{2\}$ となる。$p=3$ の場合は同じ体が $\mu_3$ を含まないため、本講の自明な法3指標を使う議論をそのまま適用できない。$L=\mathbb Q(\sqrt{-3})$ なら $\mu_3$ を含み、$p=3,e=2$ で比較相手は $K_4(\mathcal O_L)\{3\}$ になる。

有限係数の群が各段で有限という事実だけでは、その逆極限が有限とは限らない。例えば $\mathbb Z/p^n$ の還元系の極限は $\mathbb Z_p$ で無限である。ここで有限性を保証しているのは最後のK群との比較である。

## 4. Kummer列から生成元数へ

前節の Picard 群を数体のイデアルで具体化しよう。$R$ は Dedekind環の局所化なので Dedekind環であり、可逆 $R$ 加群は分数イデアルで表せる。非零分数イデアルを主分数イデアルで割った [イデアル類群](../../ANF/ANF6/index.md#def-anf6-ideal-class-group) と同じ構成である。

$\mathcal O_L$ における [Dedekind整域の素イデアル分解](../../ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization) を分数イデアルへ拡張すると、任意の非零分数イデアルは $\mathfrak a=\prod_v\mathfrak p_v^{m_v}$（有限個を除き $m_v=0$）と書ける。$p$ を可逆にすると $v\in S$ で $\mathfrak p_vR=R$ となり、残りの素イデアルはそのまま残る。よって

$$
\mathfrak aR=\prod_{v\notin S}(\mathfrak p_vR)^{m_v}.
$$

逆に $R$ の分数イデアルはこのような積から得られるため、延長写像は類群の全射を誘導する。もし $\mathfrak aR=\alpha R$ なら $\alpha^{-1}\mathfrak a$ の素因数は $S$ の中にしかない。従って核は $S$ に属する素イデアルの類が生成する部分群である。すなわち

$$
\operatorname{Pic}(X)\simeq
\operatorname{Cl}(L)/\langle[\mathfrak p_v]:v\in S\rangle.
$$

$\operatorname{Cl}(L)$ の位数を類数 $h_L$ と書く。

[コホモロジー的Brauer群](../../ETO/ETO5/index.md#def-eto5-cohomological-brauer) は $H^2_{\mathrm{et}}(X,\mathbb G_m)$ の捩れ部分である。以下では [Weibel VI.8, (8.1.1)](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf) の算術Brauer群の局所完全列を外部入力とする。整数環で取り除かなかった素点では不変量が零であり、全虚数体では無限素点での項も零である。残った $S$ の各素点の [局所不変写像](../../GCO/GCO4/index.md#thm-gco4-local-invariant) で得る $\mathbb Q/\mathbb Z$ の元の和が零になる。従って $p$ で零になる部分については

$$
\operatorname{Br}'(X)[p]\simeq
\{(b_v)_{v\in S}\in(\tfrac1p\mathbb Z/\mathbb Z)^S:
\sum_{v\in S}b_v=0\}.
$$

この式で $b_v=k_v/p+\mathbb Z$ と書くと、$k_v$ は法 $p$ の剰余類である。局所不変量の加法と法 $p$ の加法はこの対応で一致し、

$$
\sum_{v\in S} b_v=0
\quad\Longleftrightarrow\quad
\sum_{v\in S}k_v=0\ \text{in }\mathbb F_p.
$$

$S=\{v_1,\ldots,v_s\}$（$s=|S|\ge1$）と番号を付ければ、$k_{v_s}=-\sum_{j=1}^{s-1}k_{v_j}$ で最後の座標を決められる。従ってこの群は $\mathbb F_p^{s-1}$ と同型であり、位数は $p^{s-1}$ である。

<a id="prop-rhp28-rank"></a>

<!-- formal-statement-start -->
> **命題（係数還元と局所不変量による生成元数評価）**
>
> 全虚数体 $L$、素数 $p$、$S$ を $p$ の上の全素点とし、奇 $p$ なら $\mu_p\subset L$、$p=2$ なら $\mu_4\subset L$ とする。$e\ge1$、$d=[L:\mathbb Q]$、$A=H^2(G_{L,S},\mathbb Z_p(e+1))$ と置く。$r=\dim_{\mathbb F_p}(A/pA)$ について
>
$$
r\log p\le\log h_L+(|S|-1)\log p
\le\log h_L+d\log p
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

係数還元で $A/pA$ を有限係数の二次群の中へ入れる。Kummer列の両端を類群と局所不変量で数える。

<!-- proof-start -->
### 証明

係数の短完全列 $0\to\mathbb Z_p(e+1)\xrightarrow{p}\mathbb Z_p(e+1)\to M_1\to0$ に連続コホモロジーの長完全列を適用する。各次数の連続コチェインで右の還元が全射になるのは、有限離散集合 $M_1$ からの連続な集合切断があるためである。該当部分は

$$
A\xrightarrow{p}A\longrightarrow H^2(G_{L,S},M_1)
\longrightarrow H^3(G_{L,S},\mathbb Z_p(e+1)).
$$

二つ目の $A$ から有限係数群への写像の核は $pA$ であり、従って $A/pA$ が有限係数の二次群に単射で入る。ここでは右端の三次群の消滅を仮定していない。

法 $p$ の指標は自明なので $M_1\simeq\mu_p$。前節の[有限係数比較](#prop-rhp28-even-k-comparison)から $H^2(G_{L,S},M_1)\simeq H^2_{\mathrm{et}}(X,\mu_p)$。$p$ は $R$ で可逆であるから [Kummer列の低次コホモロジー](../../ETO/ETO5/index.md#thm-eto5-kummer-cohomology) の第二列を使える。

$$
0\to\operatorname{Pic}(X)/p\operatorname{Pic}(X)
\to H^2_{\mathrm{et}}(X,\mu_p)
\to\operatorname{Br}'(X)[p]\to0.
$$

有限群の短完全列では中央の位数は両端の位数の積である。Picard 群は $\operatorname{Cl}(L)$ の商であり、その $p$ 倍による商はさらに商なので、位数は $h_L$ 以下である。局所不変量の式より Brauer 項の位数は $p^{|S|-1}$。よって

$$
p^r=|A/pA|
\le |H^2_{\mathrm{et}}(X,\mu_p)|
\le h_L p^{|S|-1}.
$$

[分岐指数・剰余次数の次数公式](../../ANF/ANF4/index.md#thm-anf4-fundamental-identity) により $\sum_{v\in S}e_vf_v=d$ であり、分岐指数 $e_v$ と剰余次数 $f_v$ は正整数なので $|S|\le d$。自然対数を取って $r\log p\le\log h_L+(|S|-1)\log p\le\log h_L+d\log p$ を得る。
<!-- proof-end -->

例えば $\operatorname{Pic}(X)=\mathbb Z/9$、$p=3$、$|S|=2$ という群の模型では、Picard 群の3倍による商は $\mathbb Z/3$、局所不変量の組は $(0,0),(1/3,2/3),(2/3,1/3)$ の3個なので、有限係数の二次群は位数9である。従って $r\le2$。この計算は群の模型であって特定数体の類数を主張していない。

## 5. 類数を判別式だけで抑える

類数そのものを調べると数体ごとの計算が必要になる。ここでは各イデアル類から小さいノルムを持つ整イデアルを一つ選び、その候補を全て数えることで一様な上界を作る。

<a id="prop-rhp28-class-bound"></a>

<!-- formal-statement-start -->
> **命題（判別式による類数の粗い上界）**
>
> 次数 $d$、判別式の絶対値 $D$ の任意の数体 $L$ の類数 $h_L$ は
>
$$
h_L\le 2^{3d}D
$$

> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

Minkowski の定理でノルムを $2^d\sqrt D$ 以下にできる。Dedekindゼータ関数の正の項を使って有界ノルムのイデアルを数える。

<!-- proof-start -->
### 証明

[Minkowskiの類数上界と類群の有限性](../../ANF/ANF6/index.md#thm-anf6-minkowski-class-bound) により各類はノルムが

$$
\frac{d!}{d^d}(4/\pi)^{r_2}\sqrt D
\le 2^d\sqrt D=:B
$$

以下の非零整イデアルで表される。ここで $r_2$ は複素埋め込みの共役対の個数であり $r_2\le d$、$d!\le d^d$、$4/\pi<2$ を使った。

[イデアルの絶対ノルム](../../ANF/ANF4/index.md#def-anf4-ideal-norm) $N(\mathfrak a)=|\mathcal O_L/\mathfrak a|$ を用いる。以下の和は非零整イデアルにわたる。$N(\mathfrak a)\le B$ なら $1\le B^2/N(\mathfrak a)^2$ なので

$$
h_L
\le\sum_{N(\mathfrak a)\le B}1
\le B^2\sum_{\mathfrak a\ne0}N(\mathfrak a)^{-2}
=B^2\zeta_L(2).
$$

[Dedekindゼータ関数のEuler積と絶対収束](../../ANF/ANF8/index.md#prop-anf8-euler-product) を実数2で適用する。各有理素数 $q$ の上の素イデアルのノルムは $q^f$（剰余次数 $f\ge1$）で、[次数公式](../../ANF/ANF4/index.md#thm-anf4-fundamental-identity) により個数は高々 $d$。従って

$$
\prod_{\mathfrak q\mid q}(1-N(\mathfrak q)^{-2})^{-1}
\le (1-q^{-2})^{-d}.
$$

全 $q$ で掛けると $\zeta_L(2)\le\zeta(2)^d$。また $x^{-2}$ は $x>0$ で減少するので、整数 $m\ge2$ について $m^{-2}\le\int_{m-1}^m x^{-2}dx$。従って

$$
\zeta(2)=1+\sum_{m\ge2}m^{-2}
\le1+\int_1^\infty x^{-2}dx=2.
$$

以上を代入すれば

$$
h_L\le (2^d\sqrt D)^2 2^d=2^{3d}D.
$$
<!-- proof-end -->

$L=\mathbb Q(i)$ なら $d=2,D=4$ なので上界は $2^6\cdot4=256$ である。実際の類数は [Minkowskiの類数上界](../../ANF/ANF6/index.md#thm-anf6-minkowski-class-bound) のより精密な上界 $2/\pi\cdot2=4/\pi<2$ から1となる。粗い上界の目的は個別の数体を精密に計算することではなく、次数と判別式が動いても同じ式を用いることである。

## 6. 生成元数の一様上界を組み立てる

全虚数体なので $d\ge2$。奇 $p$ で $\mu_p\subset L$ なら、円分体 $\mathbb Q(\mu_p)$ の次数 $p-1$ が $d$ を割るから $p\le d+1$。$p=2$ でも同じ不等式が成り立つ。よって $u=2ed\ge4$ および $p\le u$ である。正整数 $Q$ について $v_p(Q)$ は $Q$ を割り切る $p$ の冪の最大指数を表す。

<a id="prop-rhp28-uniform"></a>

<!-- formal-statement-start -->
> **命題（生成元数の一様評価と指数への帰着）**
>
> 全虚数体 $L$、素数 $p$、$S$ を $p$ 上の全素点とし、奇 $p$ では $\mu_p\subset L$、$p=2$ では $\mu_4\subset L$ とする。$e\ge1$、$d=[L:\mathbb Q]$、$D=|\Delta_L|$ と置く。$A=H^2(G_{L,S},\mathbb Z_p(e+1))$、$u=2ed$、$Y=\log(2D)$ とすると
>
$$
r=\dim_{\mathbb F_p}(A/pA)\le u^4Y.
$$

> さらに正整数 $Q$ が $QA=0$ を満たせば
>
$$
\log|A|\le u^4Y\,v_p(Q)\log p
\le u^4Y\log Q.
$$
<!-- formal-statement-end -->

### 証明の見取り図

類数の対数上界を生成元数の不等式へ代入する。$Q$ のうち $p$ と互いに素な部分は群に可逆に作用するので取り除く。

<!-- proof-start -->
### 証明

[係数還元と局所不変量による評価](#prop-rhp28-rank) と [類数の粗い上界](#prop-rhp28-class-bound) から

$$
r\log p\le 3d\log2+\log D+d\log p.
$$

$\log p\ge\log2$ および $\log D\le Y$ より

$$
r\le4d+Y/\log2.
$$

$d\le u/2$、$Y\ge\log2>1/2$ なので $4d\le 2u\le4uY$、また $Y/\log2\le2Y$ である。$u\ge4$ なら $4u+2\le u^4$ だから $r\le u^4Y$。

$Q=p^a m$、$a=v_p(Q)$、$\gcd(m,p)=1$ とする。有限 $p$ 群 $A$ にはある $b$ について $p^bA=0$ が成り立つ。Bézout の等式 $km+lp^b=1$ により $m$ 倍写像の逆は $k$ 倍写像である。$QA=0$ から $p^a A=0$ を得る。[生成元数と指数による位数評価](#prop-rhp28-generator-exponent) を適用して

$$
\log|A|\le ra\log p
\le u^4Y\,v_p(Q)\log p
\le u^4Y\log Q.
$$
<!-- proof-end -->

例えば仮に $r\le5$、$p=3$、消去整数 $Q=2^4\cdot3^6$ を得たなら、指数は $3^6$ 以下、位数は $3^{30}$ 以下となる。2の冪は位数の評価に不要である。

固定稿では $i=2e$ として、次の講義で整数ホモロジーの捩れの位数 $T$、有限指数 $I$（部分群の剰余類の個数）、Hurewicz 写像（ホモトピー群からホモロジー群への写像）の核の $p$ 冪による消去を組み合わせ、$Q=p^{i+4}IT$ を候補とする。これは本講ではまだ示していない消去整数である。$Q$ が本当に群を消去すること、$I,T$ の一様評価、小素数での適用条件を確かめて初めて目標の上界が得られる。

元の円分塔・Selmer群の評価とは別経路であり、ここでの偶数次K群との比較だけでVandiver予想（奇素数 $p$ に対し実円分体の類数が $p$ で割れないという予想）やRiemann予想の証明を得たことにはならない。固定稿のこの代替経路が別の形式証明に採用されているかも別の照合問題である。

## 7. 演習と詳細解答

<a id="ex-rhp28-a1"></a>
### A1. 位数と指数
- Level: A

$B=\mathbb Z/25\oplus\mathbb Z/5\oplus\mathbb Z/5$ の位数、最小生成元数、指数を求め、生成元数と指数による上界を計算せよ。

<!-- solution-start -->
位数は $25\cdot5\cdot5=5^4$。$5B$ は第1成分の5の倍数だけなので、3成分をそれぞれ法5で還元する全射の核は $5B$ である。商は $(\mathbb Z/5)^3$ と同型。 [生成元数と指数による位数評価](#prop-rhp28-generator-exponent) の最小生成元数の主張から $r=3$。第1標準生成元の位数が25で他の二つは5だから指数は25。 [生成元数と指数による位数評価](#prop-rhp28-generator-exponent) から $|B|\le5^{2\cdot3}=5^6$。実際の位数 $5^4$ はこれ以下である。
<!-- solution-end -->

<a id="ex-rhp28-a2"></a>
### A2. 比較の次数
- Level: A

$L=\mathbb Q(\sqrt{-3})$、$p=3$、$e=3$ とする。全虚数体と1の根の条件を確認し、整数係数の捩りと比較先のK群、$u$ を求めよ。

<!-- solution-start -->
平方根は純虚数なので二つの埋め込みはともに非実。$\omega=(-1+\sqrt{-3})/2$ とおくと $\omega^2=(-1-\sqrt{-3})/2$ であり、$\omega^2+\omega+1=0$。よって $(\omega-1)(\omega^2+\omega+1)=\omega^3-1=0$ かつ $\omega\ne1$ なので原始3乗根である。従って $\mu_3\subset L$。$d=2$、$e+1=4$ なので係数は $\mathbb Z_3(4)$。[偶数次K群との同定](#prop-rhp28-even-k-comparison) において次数は $2e=6$、比較先は $K_6(\mathcal O_L)\{3\}$。$u=2\cdot3\cdot2=12$ となる。
<!-- solution-end -->

<a id="ex-rhp28-a3"></a>
### A3. 局所不変量の数
- Level: A

$|S|=3$、$p=2$ の模型における Brauer 項の不変量の組を全て列挙せよ。$\operatorname{Pic}(X)/2\operatorname{Pic}(X)$ の位数が8なら有限係数の二次群の位数と $r$ の上界を求めよ。

<!-- solution-start -->
座標は0または $1/2$ で、和が整数の組を選ぶ。和が整数となるのは $1/2$ の個数が偶数のときである。従って

$$
(0,0,0),\quad (1/2,1/2,0),\quad
(1/2,0,1/2),\quad (0,1/2,1/2)
$$

の計4個である。

[Kummer列の低次コホモロジー](../../ETO/ETO5/index.md#thm-eto5-kummer-cohomology) の第二列により二次群の位数は $8\cdot4=32=2^5$。[係数還元の単射](#prop-rhp28-rank) から $2^r\le2^5$、従って $r\le5$。
<!-- solution-end -->

<a id="ex-rhp28-a4"></a>
### A4. 粗い類数評価
- Level: A

次数4、判別式の絶対値 $D=125$ の数体について、類数の粗い上界と $p=5$、$|S|=1$ のときの生成元数の上界を求めよ。ただし根と全虚性の条件を満たすとする。

<!-- solution-start -->
[類数の粗い上界](#prop-rhp28-class-bound) に代入すると $2^{12}\cdot125=512000$。Brauer 項は $|S|-1=0$ なので [生成元数評価](#prop-rhp28-rank) より $5^r\le512000$。$5^8=390625$、$5^9=1953125$ なので $r\le8$。この評価は類数の実値を求めていない。
<!-- solution-end -->

<a id="ex-rhp28-b1"></a>
### B1. 有限段から極限へ
- Level: B

逆系 $F_n=\mathbb Z/p^n$（還元写像）について、固定した段への像が安定することを示せ。極限が有限でないことを示し、RHP28の比較の有限性をどの段階で得たか説明せよ。

<!-- solution-start -->
任意の $m\ge n$ で $F_m\to F_n$ は全射なので像は最初から $F_n$ で一定。[Mittag–Leffler条件による消滅](../../ETO/ETO8/index.md#thm-eto8-ml-vanishing) を満たす。一方、各整数 $a$ から $(a\bmod p^n)_n$ が極限の元を与える。異なる整数の差 $a-b$ が全 $p^n$ で割れることはないのでこの写像は単射。極限は無限である。本講では [偶数次K群との同定](#prop-rhp28-even-k-comparison) の最後で有限K群に移すことにより、有限性を得た。
<!-- solution-end -->

<a id="ex-rhp28-b2"></a>
### B2. 局所化による類群の商
- Level: B

類群の模型 $C=\mathbb Z/12\oplus\mathbb Z/3$ で、取り除く素点の類が $(4,1)$ 一つで生成されるとする。局所化後の類群とその3倍による商の位数を求めよ。

<!-- solution-start -->
$(4,1)$ の位数は3であり、商の位数は $36/3=12$。関係式を加法で $12x=0,3y=0,4x+y=0$ と書く。$y=-4x$ を代入すると $3y=-12x=0$ なので残る関係は $12x=0$ だけ。従って商は $\mathbb Z/12$。その3倍による商は $\mathbb Z/3$ で位数3。元の類群の3倍による商の位数9より減少した。
<!-- solution-end -->

<a id="ex-rhp28-b3"></a>
### B3. 消去整数の余分な素因数
- Level: B

有限Abel 3群 $B$ の最小生成元数が4、$Q=2^5\cdot3^2\cdot7$ により $QB=0$ とする。$9B=0$ を示し位数の上界を求めよ。上界を達成する群も挙げよ。

<!-- solution-start -->
$Q=9m$ で $m=2^5\cdot7=224$ は3と互いに素である。ある $b$ で $3^bB=0$。Bézoutの等式 $km+l3^b=1$ から $m$ 倍の逆は $k$ 倍なので、$QB=0$ に $k$ を作用させて $9B=0$。 [生成元数と指数による位数評価](#prop-rhp28-generator-exponent) で $|B|\le3^{2\cdot4}=6561$。$(\mathbb Z/9)^4$ は生成元数4、指数9、位数 $9^4=6561$ であり $Q$ で消去される。
<!-- solution-end -->

<a id="ex-rhp28-b4"></a>
### B4. 根の条件を外した場合
- Level: B

$p=5$、$L=\mathbb Q(i)$ とする。法5円分指標が自明でないことを次数から示し、$e=1$ の係数 $M_1$ を $\mu_5$ と同一視できるか答えよ。

<!-- solution-start -->
$\mathbb Q(\mu_5)$ の次数は4、$L$ の次数は2なので包含は不可能であり、円分指標の像は自明でない。

$\chi$ を法5円分指標（$\chi_p$ の法5還元）と書く。$M_1$ の指標は $\chi^2$、$\mu_5$ の指標は $\chi$。

もし同型なら、その線形同型は基底を選ぶと非零スカラー $c$ 倍である。全群元 $g$ について

$$
c\chi(g)^2=\chi(g)c
$$

であり、$c$ と $\chi(g)$ は $\mathbb F_5$ の単元なので $\chi(g)=1$ となって矛盾する。

従ってこの捩りの係数に $\mu_5$ の Kummer列をそのまま使えない。根の仮定が重要なのは [生成元数評価](#prop-rhp28-rank) の係数の同定の段階である。
<!-- solution-end -->

<a id="ex-rhp28-c1"></a>
### C1. 二段階の一様評価
- Level: C

本講の全ての数体・素数の仮定の下で、さらに正整数 $Q$ が $QA=0$、$\log Q\le\exp(u^2Y)$ を満たすと仮定する。$\log|A|\le\exp(u^3Y)$ を示せ。追加仮定が必要な理由を群の反例で説明せよ。

<!-- solution-start -->
[生成元数の一様評価と指数への帰着](#prop-rhp28-uniform) から

$$
\log|A|\le u^4Y\log Q\le u^4Y\exp(u^2Y).
$$

右端は正なので、その対数は $4\log u+\log Y+u^2Y$。$u\ge4$、$Y\ge\log2>1/2$ より $4\log u\le4u\le8uY$、$\log Y\le Y$ である。従って

$$
4\log u+\log Y+u^2Y
\le (u^2+8u+1)Y.
$$

$u\ge4$ なら $u^2+8u+1\le u^3$ である。実際 $u^3-u^2=u^2(u-1)\ge3u^2\ge12u>8u+1$。指数関数を取れば所望の上界を得る。

一方で有限群 $B_m=\mathbb Z/p^m$ は $B_m/pB_m\simeq\mathbb F_p$ で生成元数が常に1にもかかわらず、$\log|B_m|=m\log p$ は無界である。従って生成元数の評価だけから位数の一様評価は得られない。本問の $Q$ のような消去整数の独立した上界が必要である。
<!-- solution-end -->
