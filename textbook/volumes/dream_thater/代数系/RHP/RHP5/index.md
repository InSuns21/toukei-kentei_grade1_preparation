# RHP5 算術的Stepanov法の利得と損失

[主不等式から片側余項評価への還元](../RHP4/index.md#thm-rhp4-main-to-remainder)では、非負の素数冪重みの総和を上から評価することが残りました。解析的な評価だけでその上界を得るのではなく、整数の整除性や多項式の消失条件に翻訳してみましょう。

例えば $72$ は $2^3$ と $3^2$ の両方で割れます。個々の整除条件を合わせると、$72$ より小さい正整数では両方の条件を満たせません。この「下からの整除条件」と「上からの大きさ」の比較が本講の出発点です。有限体では大きさの代わりに次数を使えます。最後に、実際の算術的Stepanov法の会計を実数の小模型に縮約し、何を構成する必要があるのかを見通します。

## 1. 二項係数から整除性を取り出す

[ANF9のp進付値](../../ANF/ANF9/index.md#def-anf9-p-adic-valuation) $v_p(n)$ は、素数 $p$ に対して非零整数 $n$ を割る最大の素数冪 $p^e$ の指数 $e$ です。$p^0=1$ とし、$p\nmid n$ なら $v_p(n)=0$ です。

単に $p\mid n$ かどうかではなく、指数まで記録することで繰り返しの利得が足し算になります。

ここでは整数の付値を扱い、階乗は $0!=1$ とします。床関数 $\lfloor t\rfloor$ は $t$ 以下の最大の整数です。

[二項係数](../../../計算系/COMB/COMB2/index.md#def-comb2-binomial) $\binom nk$ は、$n$ 元集合から $k$ 元の部分集合を選ぶ個数（$n,k$ は整数で $0\le k\le n$）であり、正整数の整除性を調べられます。

例えば $10!$ に含まれる $3$ の因子は、$3,6,9$ から各1個、さらに $9$ から1個の合計4個です。階乗の商では分母に含まれる因子を引く必要があります。

<a id="thm-rhp5-binomial-valuation"></a>

<!-- formal-statement-start -->
> **定理（二項係数の素数付値公式）**
>
> 素数 $p$、整数 $n,k$（$n\ge0,\ 0\le k\le n$）に対し、

$$
v_p(n!)=\sum_{i\ge1}\left\lfloor\frac{n}{p^i}\right\rfloor,
$$

$$
v_p\binom nk=\sum_{i\ge1}
\left(\left\lfloor\frac n{p^i}\right\rfloor
-\left\lfloor\frac k{p^i}\right\rfloor
-\left\lfloor\frac{n-k}{p^i}\right\rfloor\right).
$$

> いずれも有限和であり、後者の各括弧は $0$ または $1$ である。
<!-- formal-statement-end -->

### 証明の見取り図

各整数 $j$ に含まれる $p$ の指数を、$p,p^2,\ldots$ の倍数になっている回数で数え直します。二項係数では階乗の商を使い、床関数の差を計算します。

<!-- proof-start -->
### 証明

[付値の積の公式](../../ANF/ANF9/index.md#prop-anf9-valuation-rules)を $n!$ の各因子に適用します。各 $1\le j\le n$ は $v_p(j)$ 個の条件 $p^i\mid j$（$i\ge1$）を満たします。$\mathbf 1_{\{p^i\mid j\}}$ はこの整除条件が成立するとき1、成立しないとき0を表します。したがって、

$$
\begin{aligned}
v_p(n!)&=\sum_{j=1}^n v_p(j)\\
&=\sum_{i\ge1}\sum_{j=1}^n\mathbf 1_{\{p^i\mid j\}}\\
&=\sum_{i\ge1}\left\lfloor n/p^i\right\rfloor .
\end{aligned}
$$

$p^i>n$ で内側の和が零なので交換は有限和の交換です。$n=0$ でも両辺は零です。[二項係数の計数公式](../../../計算系/COMB/COMB2/index.md#thm-comb2-binomial-count)より、二項係数は $n!/(k!(n-k)!)$ なので、付値の積の公式から分母の付値を引くと第二式を得ます。

$q=p^i$ と置き、$k=aq+r$、$n-k=bq+s$（$0\le r,s<q$）と整数の除法を行います。すると

$$
\left\lfloor n/q\right\rfloor-a-b
=\left\lfloor(r+s)/q\right\rfloor.
$$

$0\le r+s<2q$ だから右辺は $0$ または $1$ です。
<!-- proof-end -->

例えば $\binom{10}{4}=210$ について $p=3$ では $i=1$ の項は $3-1-2=0$、$i=2$ の項は $1-0-0=1$ です。$i\ge3$ は零なので $v_3(210)=1$。階乗自体の付値4を、そのまま二項係数の利得とするのは誤りです。

後続講では係数に現れる整除性をもっと精密に評価します。上の公式はその模型ですが、後続の形式群やtheta写像の係数についてこの公式だけで評価できるわけではありません。

## 2. 有限体では消失条件を次数で数える

$\mathbb F_p=\mathbb Z/p\mathbb Z$ は [ANF9の剰余環](../../ANF/ANF9/index.md#prop-anf9-local-ring)として現れる $p$ 元の体です。[多項式環・次数・先頭係数](../../RNG/RNG4/index.md#def-rng4-polynomial-ring-degree)を使います。次数は非零係数を持つ最大の指数、先頭係数が1の多項式をモニックと呼びます。非零多項式 $F(X)$ が点 $a$ で何回因子 $X-a$ を持つかは [根の重複度](../../FLD/FLD2/index.md#def-fld2-formal-diff-multiplicity) で測れます。$F(a+T)$ の低次係数が零であれば、その回数を読み取れます。

例えば $F(X)=(X-1)^2(X+1)$ を $\mathbb F_5$ 上で考えると、$F(1+T)=T^2(2+T)$ です。定数項と一次項が零で二次項が非零なので、点1での重複度は2です。

<a id="thm-rhp5-finite-field-vanishing-budget"></a>

<!-- formal-statement-start -->
> **定理（有限体の重複度による点数上界）**
>
> 素数 $p$、非零多項式 $F\in\mathbb F_p[X]$（次数 $D\ge0$）、部分集合 $U\subseteq\mathbb F_p$、整数 $M\ge1$ とする。各 $a\in U$ で $F(a+T)$ の $0$ 次から $M-1$ 次までの係数がすべて零なら、

$$
M|U|\le D.
$$

> さらに $U=\mathbb F_p$ なら $(X^p-X)^M$ が $F(X)$ を割り、逆も成立する。
<!-- formal-statement-end -->

### 証明の見取り図

係数の消失条件を因子 $(X-a)^M$ に翻訳し、異なる点の因子を掛け合わせます。次数が有限なので、零でない多項式が満たせる条件の総数には限界があります。

<!-- proof-start -->
### 証明

展開を $F(a+T)=\sum_{j=0}^D c_jT^j$ と書き、$j>D$ なら $c_j=0$ とします。低次係数が零なら $F(a+T)=T^M Q(T)$ です。$T=X-a$ を代入すれば

$$
F(X)=(X-a)^M Q(X-a).
$$

逆にこの形なら $T=X-a$ の置換を戻すと $M$ 次未満の係数はすべて零です。

異なる $a,b\in U$ について、$X-a$ と $X-b$ は一次式です。[積の次数公式](../../RNG/RNG4/index.md#prop-rng4-degree-product-units)により一次式は二つの正次数の多項式の積に分解できず、[既約元](../../RNG/RNG3/index.md#def-rng3-irreducible-prime)です。また、同伴なら一方が他方の非零定数倍になりますが、先頭係数がともに1なのでその定数は1となり、$a=b$ が必要です。

[体上の多項式環はEuclid整域であることの系](../../RNG/RNG4/index.md#cor-rng4-fx-euclidean)から $\mathbb F_p[X]$ は一意分解整域です。従って [一意分解整域の定義](../../RNG/RNG3/index.md#def-rng3-ufd)に照らすと、$F$ の既約因子分解では異なる各 $X-a$ が少なくとも $M$ 回ずつ現れ、積も $F$ を割ります。[整域上の次数と単元](../../RNG/RNG4/index.md#prop-rng4-degree-product-units)により

$$
F(X)=Q_0(X)\prod_{a\in U}(X-a)^M,\qquad
D=\deg Q_0+M|U|\ge M|U|.
$$

$F$ が非零なので $Q_0$ も非零です。空集合の積は1とします。

[Fermatの小定理](../../NT/NT2/index.md#cor-nt2-fermat)を非零の剰余類に適用すると $a^{p-1}=1$、従って $a^p=a$ です。$a=0$ でも成立します。

よって [多項式の除法](../../RNG/RNG4/index.md#thm-rng4-division-algorithm)で $X^p-X$ を $X-a$ で割ると、定数の余りは $a^p-a=0$ です。

したがって各 $X-a$ で割れ、積 $\prod_{a\in\mathbb F_p}(X-a)$ がこれを割ります。

どちらも先頭係数が1の（モニックな）$p$ 次多項式なので等しくなります。これを $M$ 乗して上の因子条件に代入すると、全点での主張と逆が従います。
<!-- proof-end -->

$F(X)=(X^5-X)^2$ は次数10です。[有限体の重複度による点数上界](#thm-rhp5-finite-field-vanishing-budget)の全点での因子条件を $p=5,M=2$ に適用すると、全5点で少なくとも2重に消えることが分かります。従って $2\cdot5=10$ と上界が等号になります。一方、零多項式はどの消失条件も満たしてしまいます。非零性を確保せずに点数を評価することはできません。

また、$p$ 個の1の和が零になる体 $\mathbb F_p$（標数 $p$）では、[形式微分](../../FLD/FLD2/index.md#def-fld2-formal-diff-multiplicity)を繰り返すだけでは高次係数を回収できません。

ここで $F'(X)$ は変数 $X$ の形式微分で、単項式 $b_iX^i$ を $i b_iX^{i-1}$（$i\ge1$）に、定数項を零に写します。

係数の整数 $i$ は $\mathbb F_p$ の元として扱います。

例えば $F(X)=X^p$ なら $F'(X)=pX^{p-1}=0$ ですが、$F(0+T)=T^p$ なので点0の重複度はちょうど $p$ です。

$p!$ は体の中で零になり、$p$ 階の微分を $p!$ で割る操作はできません。ここでは展開係数そのものを使っています。

### 条件を課しても非零解が残るか

次数 $D$ 以下の多項式の係数を未知数 $D+1$ 個とみなします。各 $a\in U$ と $0\le j<M$ に対して $F(a+T)$ の $j$ 次係数を零にする条件は、未知係数の一次式が零という条件です。

$[T^j]G(T)$ は、多項式 $G(T)$ の変数 $T$ に関する $j$ 次係数を取り出す記号です。

点 $a$ を固定し、$F(X)=\sum_{i=0}^D b_i X^i$ に [二項定理](../../../計算系/COMB/COMB2/index.md#thm-comb2-binomial-theorem)を適用すると、

$$
F(a+T)=\sum_{i=0}^D b_i\sum_{j=0}^i\binom ij a^{i-j}T^j.
$$

有限和の中から $T^j$ の係数を集めると、

$$
[T^j]F(a+T)=\sum_{i=j}^D b_i\binom ij a^{i-j}.
$$

$j>D$ の場合は空和を零とするので、係数が零であることとも一致します。ここで $a^0=1$ は $a=0$ の場合も含めた定数項の約束です。二項係数は整数として計算した後に法 $p$ で剰余を取ります。

係数ベクトル $b=(b_0,\ldots,b_D)$ を入力とし、各組 $(a,j)$（$a\in U,\ 0\le j<M$）に対応する係数を一つずつ並べる写像を $\mathcal L$ とします。すべての成分が $b$ の一次式なので、[体上の線形写像](../../FLD/FLD0/index.md#def-fld0-linear-map-over-field)です。

$$
\mathcal L(b)=\bigl([T^j]F(a+T)\bigr)_{(a,j)}.
$$

次数 $D$ 以下の多項式は基底 $1,X,\ldots,X^D$ の係数によって一意に表されます。したがって $F\ne0$ と $b\ne0$ は同値であり、すべての消失条件は $\mathcal L(b)=0$ と同値です。例えば $p=5,D=2,U=\{1\},M=2$ なら

$$
\mathcal L(b_0,b_1,b_2)=(b_0+b_1+b_2,\ b_1+2b_2).
$$

$b=(1,-2,1)$ は零でなく、両成分は $1-2+1=0$ と $-2+2=0$ です。対応する $F(X)=(X-1)^2$ は確かに $F(1+T)=T^2$ を満たします。

線形写像の定義域は $\mathbb F_p^{D+1}$、値域は $\mathbb F_p^{M|U|}$ です。[一般の体上の階数・退化次数の定理](../../FLD/FLD0/index.md#thm-fld0-rank-nullity-over-field)から、像の次元が値域の次元以下であることを使うと

$$
\dim\ker\mathcal L=D+1-\dim\operatorname{Im}\mathcal L
\ge D+1-M|U|.
$$

$D+1>M|U|$ なら非零解が存在します。この単純な設定では次数の上界と一致するだけで、新しい点数評価を得たわけではありません。Stepanov法の本質は、特別な補助関数の構成によって、消失条件の数に比べて大きさの費用を小さくすることにあります。

## 3. 整数の整除性を対数で会計する

多項式の次数に相当する量として、非零整数の通常の大きさの対数を使います。例えば $p^e\mid N$ なら $|N|\ge p^e$ です。複数の素数の条件を同時に使うため、各指数に $\log p$ を掛けた量を足します。ここで $\log$ は自然対数です。

<a id="thm-rhp5-log-divisibility-budget"></a>

<!-- formal-statement-start -->
> **定理（整除性の対数会計）**
>
> 非零整数 $N$、有限な素数集合 $P$、非負整数 $g_p,l_p$（$p\in P$）、実数 $H\ge0$ とする。各 $p\in P$ に対して

$$
v_p(N)\ge g_p-l_p,\qquad \log|N|\le H
$$

> が成立するなら、

$$
\sum_{p\in P}g_p\log p
\le H+\sum_{p\in P}l_p\log p.
$$
<!-- formal-statement-end -->

### 証明の見取り図

$g_p$ は構成から期待する指数、$l_p$ はそのうち失われてもよい指数です。残る指数の下界が負になる場合も、整数の実際の付値は非負です。すべての素数の指数を対数で足せば、通常の大きさが上限になります。

<!-- proof-start -->
### 証明

各 $p$ について $v_p(N)\ge0$ なので、仮定と合わせると

$$
v_p(N)\ge e_p:=\max(g_p-l_p,0).
$$

整数の素因数分解の一意性（$\mathbb Z$ はEuclid整域なので、[Euclid整域は単項イデアル整域](../../RNG/RNG3/index.md#thm-rng3-ed-implies-pid) と [単項イデアル整域は一意分解整域](../../RNG/RNG3/index.md#thm-rng3-pid-implies-ufd) を適用）により $\prod_{p\in P}p^{e_p}$ は $|N|$ を割ります。$N\ne0$ だから商は正整数であり、

$$
\prod_{p\in P}p^{e_p}\le |N|.
$$

対数の単調性と $\log p>0$ から

$$
\sum_{p\in P}(g_p-l_p)\log p
\le\sum_{p\in P}e_p\log p
\le\log|N|\le H.
$$

損失の和を右辺へ移して結論を得ます。
<!-- proof-end -->

例えば $N=72$、$P=\{2,3\}$、$(g_2,g_3)=(4,2)$、$(l_2,l_3)=(1,0)$ とします。

$72=2^3\cdot3^2$ なので $v_2(N)=3$、$v_3(N)=2$ です。これはそれぞれ $g_2-l_2=3$、$g_3-l_3=2$ と一致します。

$H=\log72$ とすると大きさの仮定も等号で、[整除性の対数会計](#thm-rhp5-log-divisibility-budget)の結論は

$$
4\log2+2\log3=\log72+\log2.
$$

この例では損失を正しく加えると等号です。$l_2=0$ としてしまうと下界の仮定自体が成立しません。非零性、実際に保証された指数、上界の三つが必要です。

素数冪の重みとの接続を見ます。実数 $a,w>0$ を固定し、$\max(a/p^i-w,0)$ が正になる $i$ だけを取ると有限個です。例えば $a=20,w=2,p=3$ なら $i=1,2$ のみ正です。奇数指数だけを選ぶなら $i=1$ のみが寄与し、

$$
\log3\sum_{\substack{i\ge1\\i\text{ 奇数}}}
\max(20/3^i-2,0)=\frac{14}{3}\log3.
$$

この量は一般に整数の付値ではありません。例えば $14/3$ 回という整除性は整数一個については意味を持ちません。

整数係数への読み替えの模型として、$w$ が正整数の場合に限り、奇数 $i$ に対して次の整数を考えます。

$$
c_i=\max(\lfloor a/p^i\rfloor-w,0).
$$

上の例では $c_1=4$、$c_3,c_5,\ldots$ は零です。$N=3^4$ なら $v_3(N)=4$ であり、目標の $14/3$ との差は $2/3$ です。

整数化に伴う誤差をどの範囲で足す必要があるかはB4で計算します。整数の付値を集積し、規格化して実数の重みへ結び付ける構成が必要です。RHP4で扱った [二次文字付き重み表](../RHP4/index.md#def-rhp4-weight-table) も素数冪の選択と重み付けを行いますが、個別の模型がその表全体の主不等式を証明するわけではありません。

## 4. 会計の小模型：共通項を消去する

ここからは固定版のAdriazola §3.1に現れる七条件のうち、共通項の消去という構造だけを実数で再現します。実際には整数一個の大きさではなく、格子の平均的な大きさを測る量や写像の大きさの評価が使われます。それらの定義・構成は後続講で学びます。

まず正の重み $d_u$ で有限個の実数 $X_u$ を平均する操作を

$$
\langle X\rangle=\frac{\sum_{u\in U}d_u X_u}{\sum_{u\in U}d_u}
$$

と書きます。$U$ は空でない有限集合です。重みが正なので、不等式を各 $d_u$ 倍して足しても向きは変わりません。例えば $d_1=1,d_2=2$、$X_1=2,X_2=5$ なら平均は4です。

目的の非負の和を $S$、構成で得た整除性の総利得を $\Gamma$ とします。$L$ は共通損失、$E_u$ は補助項、$h_u$ は比較で現れる量、$N_u,C$ は途中の評価量、$R_u$ は最後に残したい上界です。すべて実数として扱います。実際の七条件での役割に似せた記号ですが、ここでは幾何的な対象を仮定しません。

<a id="thm-rhp5-accounting-model"></a>

<!-- formal-statement-start -->
> **定理（共通項を消去する会計模型）**
>
> 空でない有限集合 $U$ と正の重み $d_u$ を取り、$\langle X\rangle$ は重み $d_u/\sum_{v\in U}d_v$ による平均とする。実数 $S,\Gamma,L,C$、各 $u$ の実数 $N_u,h_u,E_u,R_u$、非負実数 $\varepsilon_1,\ldots,\varepsilon_4$ が次を満たすとする。

$$
\begin{aligned}
S&\le\Gamma+\varepsilon_1,\\
\Gamma+L-E_u&\le N_u+\varepsilon_2,\\
\langle N-h\rangle&\le C+\varepsilon_3,\\
C+h_u-L&\le R_u+\varepsilon_4
\end{aligned}
$$

> （添字付きの条件は全 $u\in U$ で成立）。このとき

$$
S\le\langle R+E\rangle+
\varepsilon_1+\varepsilon_2+\varepsilon_3+\varepsilon_4.
$$
<!-- formal-statement-end -->

### 証明の見取り図

$\Gamma$ を上から評価するために第二式を平均します。第三式で $N-h$ を置き換え、第四式で $C-L$ を置き換えます。$h$ が一度足され、一度引かれるため、途中の量が消えます。

<!-- proof-start -->
### 証明

第二式を $\Gamma\le N_u-L+E_u+\varepsilon_2$ と変形し、正の重みで平均すると

$$
\Gamma\le\langle N-h\rangle+\langle h+E\rangle-L+\varepsilon_2.
$$

第三式から

$$
\Gamma\le C-L+\langle h+E\rangle+
\varepsilon_2+\varepsilon_3.
$$

第四式を平均して

$$
C-L\le\langle R-h\rangle+\varepsilon_4.
$$

これを直前の式に代入すると

$$
\Gamma\le\langle R-h\rangle+\langle h+E\rangle+
\varepsilon_2+\varepsilon_3+\varepsilon_4.
$$

平均は線形なので二つの平均の和は $\langle R+E\rangle$。第一式を適用して結論を得ます。
<!-- proof-end -->

小例として $U=\{1,2\}$、$(d_1,d_2)=(1,2)$、$(h_1,h_2)=(2,5)$、$(E_1,E_2)=(1,4)$、$(N_1,N_2)=(7,10)$、$(R_1,R_2)=(4,7)$ とします。$L=3,C=5,\Gamma=5,S=5$、誤差はすべて零とします。

第二式の左辺は $(7,4)$、右辺は $(7,10)$ です。$\langle N-h\rangle=5=C$。

第四式の左辺は $(4,7)$ で右辺に一致します。第一式も等号です。[共通項を消去する会計模型](#thm-rhp5-accounting-model)の結論は

$$
S\le\frac{(4+1)+2(7+4)}{1+2}=9
$$

となります。途中の $L,h,C$ を個別に抑えなくても上界が得られます。

### 実際の七条件への対応

[Adriazola §3.1の固定版](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec3_accounting.tex)では、上の第一式にA1、第二式にA2とA7の合成、第三式にA3、第四式にA4が対応します。元のA2には基礎となる格子の傾きを表す $\mu^M_u$ が加わるので、その下界A7が必要です。模型の $\varepsilon_2$ は二つの誤差をまとめたものです。残るA5とA6は $\langle R+E\rangle$ を具体的な主項と誤差へ変換します。

特に元の会計では $A=\sum_t a_t>0$（$a_t>0$）と反復回数 $m\ge1$ に対し、補助項を表す実数 $g$ と正の量 $T_u$ について、A5の上界に $mAg$ が現れ、A6の $\log T_u$ の下界に $mg$ が現れます。

A4の項 $-A\log T_u$ にA6を代入すると $-mAg$ が生じます。両者は相殺されます。ただしA6の誤差は $A$ 倍して残るため、誤差そのものが消えるわけではありません。これは定数や規格化を追跡する必要性を示す例です。

有限体のStepanov法では、多数の点での消失度と補助関数の次数（より一般には極の量）を比較します。算術的な方法では素数での整除性の増加と、大域的な大きさの上界を比較します。上の整数模型はその最小例、会計模型は複数の評価の消去を説明する例です。実際の証明ではA1〜A7を満たす格子と写像を構成し、誤差をスケールに対して一様に評価する必要があります。

例えば二つの誤差が $m$ と $x/m$ に比例すると仮定した模型では、実数 $x\ge1,m>0$ に対して

$$
m+x/m-2\sqrt x=(m-\sqrt x)^2/m\ge0.
$$

天井関数 $\lceil t\rceil$ は $t$ 以上の最小の整数です。整数 $m=\lceil\sqrt x\rceil$ なら $m\le\sqrt x+1$ かつ $x/m\le\sqrt x$ なので和は $2\sqrt x+1$ 以下です。これが反復回数を平方根の規模で選ぶ理由の一つです。実際の各誤差がこの形に収まるかどうかは別途証明する必要があり、七条件とその誤差の完全な組立てはRHP31で扱います。

## 5. 演習

### Level A：基本計算

<a id="ex-rhp5-a1"></a>

#### A1. 階乗と商の付値

$v_2(12!)$ と $v_2\binom{12}{5}$ を求めよ。

- Level: A
- ID: RHP5-A1

<!-- solution-start -->
**詳細解答。** [二項係数の素数付値公式](#thm-rhp5-binomial-valuation)で $12!=12\cdot11\cdots1$ を数えると、$2,4,8$ の倍数はそれぞれ6,3,1個なので $v_2(12!)=10$。$5!$ は2,4の倍数が2,1個で合計3、$7!$ は3,1個で合計4です。従って $v_2\binom{12}{5}=10-3-4=3$。実際 $\binom{12}{5}=792=8\cdot99$ です。
<!-- solution-end -->

<a id="ex-rhp5-a2"></a>

#### A2. 展開係数による重複度

$\mathbb F_3$ 上の $F(X)=X^3-1$ について点1での重複度を求め、形式微分だけで重複度を確定できない理由を述べよ。

- Level: A
- ID: RHP5-A2

<!-- solution-start -->
**詳細解答。** [二項定理](../../../計算系/COMB/COMB2/index.md#thm-comb2-binomial-theorem)で展開すると

$$
F(1+T)=1+3T+3T^2+T^3-1=T^3.
$$

係数を法3で計算しているので $3T,3T^2$ は零になります。[根の重複度](../../FLD/FLD2/index.md#def-fld2-formal-diff-multiplicity)から $(X-1)^3$ が因子であり、次数3なので重複度はちょうど3です。点1が根であることは $F(1)=0$ から分かっています。[形式微分](../../FLD/FLD2/index.md#def-fld2-formal-diff-multiplicity)は $F'(X)=3X^2=0$ なので、この根が重根であることは分かっても、何重かまでは決まりません。例えば $(X-1)^6$ でも微分は零ですが重複度は6です。
<!-- solution-end -->

<a id="ex-rhp5-a3"></a>

#### A3. 整除性と損失

$N=360$、$P=\{2,3,5\}$、$g=(4,2,1)$、$l=(1,0,0)$ について対数会計の下界条件を確認し、$H=\log360$ のとき結論の両辺を求めよ。

- Level: A
- ID: RHP5-A3

<!-- solution-start -->
**詳細解答。** $360=2^3\cdot3^2\cdot5$ なので付値は $(3,2,1)$ であり $g-l=(3,2,1)$ に一致します。大きさの仮定も等号です。[整除性の対数会計](#thm-rhp5-log-divisibility-budget)の左辺は $4\log2+2\log3+\log5=\log720$。右辺は $\log360+\log2=\log720$ です。損失を右辺に足す符号に注意します。
<!-- solution-end -->

<a id="ex-rhp5-a4"></a>

#### A4. 奇数の素数冪だけを残す

$a=100,w=1,p=3$ に対して $\sum_{i\ge1,\ i\text{ 奇数}}\max(a/p^i-w,0)$ を求めよ。

- Level: A
- ID: RHP5-A4

<!-- solution-start -->
**詳細解答。** $3<100$、$3^3=27<100$、$3^5=243>100$ です。以降の奇数指数はさらに大きな分母になるので寄与は零。従って和は

$$
(100/3-1)+(100/27-1)=946/27.
$$

偶数指数 $2,4$ は値が正でも対象に含めません。
<!-- solution-end -->

### Level B：条件と上界の関係

<a id="ex-rhp5-b1"></a>

#### B1. 条件を満たす多項式の最小次数

$\mathbb F_7$ の3点 $0,1,3$ で少なくとも2重に消える非零多項式の最小次数と、次数が最小のモニックな例を求めよ。次数5以下に制限した場合に何が起きるか説明せよ。

- Level: B
- ID: RHP5-B1

<!-- solution-start -->
**詳細解答。** [有限体の重複度による点数上界](#thm-rhp5-finite-field-vanishing-budget)で $M=2$、$|U|=3$ と取れば $D\ge6$。積

$$
F(X)=X^2(X-1)^2(X-3)^2
$$

はモニックで次数6です。各点で対応する因子は二乗であり、残る二つの因子はその点で非零なので重複度はちょうど2です。従って最小次数は6です。次数5以下の係数空間は次元6、消失条件は6個ですが、非零多項式が存在しないことを次数上界が示しています。単に未知数と条件が同数というだけでは、一般の線形方程式の非零解の不存在は言えません。この場合は核が零なので、[一般の体上の階数・退化次数の定理](../../FLD/FLD0/index.md#thm-fld0-rank-nullity-over-field)により階数は6です。次数6以下の空間に広げると、上で得た次数6の積の定数倍だけが解なので核の次元は1、階数は $7-1=6$ です。
<!-- solution-end -->

<a id="ex-rhp5-b2"></a>

#### B2. 付値の上界から矛盾を作る

$0<|N|\le100$ の整数が $v_2(N)\ge4$ かつ $v_3(N)\ge2$ を満たさないことを示せ。$2$ の条件を3へ緩めれば実例があることも示せ。

- Level: B
- ID: RHP5-B2

<!-- solution-start -->
**詳細解答。** [整除性の対数会計](#thm-rhp5-log-divisibility-budget)で $g=(4,2)$、$l=(0,0)$、$H=\log100$ と置くと $4\log2+2\log3\le\log100$ が必要です。左辺は $\log144>\log100$ で矛盾します。

$g_2=3$ にすると必要な下界は $\log72$ となり矛盾がなくなります。実際 $N=72=2^3\cdot3^2$ なら $0<72\le100$ かつ両方の付値条件を満たします。

$N=0$ を許すとすべての整除条件が成立してしまい、$\log|N|$ を実数として取れません。
<!-- solution-end -->

<a id="ex-rhp5-b3"></a>

#### B3. 二つの誤差の釣合い

$x\ge1$、$c,d>0$ とし、$m>0$ に対する $cm+dx/m$ の最小値を求めよ。$m$ を正整数へ切り上げた場合の上界も示せ。

- Level: B
- ID: RHP5-B3

<!-- solution-start -->
**詳細解答。** $m_0=\sqrt{dx/c}>0$ と置くと

$$
cm+dx/m-2\sqrt{cdx}
=c(m-m_0)^2/m\ge0.
$$

等号は $m=m_0$ のときなので最小値は $2\sqrt{cdx}$。正整数 $m=\lceil m_0\rceil$ を選ぶと $m_0\le m<m_0+1$ だから $cm<cm_0+c$、$dx/m\le dx/m_0$。従って

$$
cm+dx/m<2\sqrt{cdx}+c.
$$

係数 $c,d$ が $x$ に依存する場合には $m$ が常に $\sqrt x$ と同じ規模になるとは限りません。
<!-- solution-end -->

<a id="ex-rhp5-b4"></a>

#### B4. 素数冪重みの整数化に伴う損失

素数 $p$、実数 $a>0$、整数 $w\ge1$ に対し、奇数 $i\ge1$ について $z_i=\max(a/p^i-w,0)$、$c_i=\max(\lfloor a/p^i\rfloor-w,0)$ と置く。$J$ を $p^i<a/w$ を満たす正の奇数 $i$ の個数とする。$N=p^{\sum_i c_i}$ と置いたとき、

$$
0\le\log p\sum_i z_i-\log N\le J\log p
$$

を示せ（和は奇数 $i\ge1$）。また $a=100,p=3,w=1$ で差を計算せよ。

- Level: B
- ID: RHP5-B4

<!-- solution-start -->
**詳細解答。** $w$ は整数だから $\lfloor a/p^i\rfloor-w=\lfloor a/p^i-w\rfloor$ です。$a/p^i\le w$ では $z_i=c_i=0$、それ以外では $z_i=a/p^i-w>0$ かつ $c_i=\lfloor z_i\rfloor$。従って $0\le z_i-c_i<1$ です。非零になり得る項は $J$ 個だけなので和は有限であり、

$$
0\le\sum_i z_i-\sum_i c_i\le J.
$$

ここで $N=p^{\sum_i c_i}$ は正整数であり $\log N=(\sum_i c_i)\log p$。両辺を正の $\log p$ 倍すれば主張を得ます。$J=0$ でもすべて零で成立します。

数値例では [A4](#ex-rhp5-a4) で計算した奇数指数1,3だけが対象です。$c_1=33-1=32$、$c_3=3-1=2$ なので $N=3^{34}$ です。差は

$$
(946/27-34)\log3=(28/27)\log3<2\log3.
$$

各素数冪で小さな端数でも、全体では足し合わせた誤差の評価が必要になります。この構成は一つの素数の模型であり、同じ補助対象で多数の素数の利得と大きさの上界を同時に実現するという本来の問題とは区別します。
<!-- solution-end -->

### Level C：会計と誤差の追跡

<a id="ex-rhp5-c1"></a>

#### C1. 平均と補助項の相殺

[共通項を消去する会計模型](#thm-rhp5-accounting-model) の仮定に加え、$A>0,m\ge1$、$g,K_u,b$ を実数、$r,s\ge0$ として

$$
E_u\le mAg+r,\quad R_u\le K_u-A b-mAg+As
$$

が全 $u$ で成立するとする。$S$ の上界を求めよ。具体的に $U=\{1,2\}$、$d=(1,3)$、$K=(10,14)$、$A=4,b=1,r=2,s=1/2$、四つの $\varepsilon_i$ がすべて $1/4$ の場合に数値を求めよ。また、$s$ の項を単に $s$ としてしまう誤りを説明せよ。

- Level: C
- ID: RHP5-C1

<!-- solution-start -->
**詳細解答。** 二つの仮定を足すと各 $u$ について

$$
R_u+E_u\le K_u-Ab+r+As.
$$

$mAg$ の符号が反対であるため相殺されます。正の重みで平均し、[共通項を消去する会計模型](#thm-rhp5-accounting-model)を適用すると

$$
S\le\langle K\rangle-Ab+r+As+
\sum_{i=1}^4\varepsilon_i.
$$

数値例では $\langle K\rangle=(10+3\cdot14)/4=13$、$Ab=4$、$As=2$、誤差の総和は1です。よって $S\le13-4+2+2+1=14$ となります。

例えば元の下界が $\log T_u\ge b+mg-s$ なら、$-A<0$ を掛けることで向きが反転し

$$
-A\log T_u\le-Ab-mAg+As.
$$

ここから得られる誤差は $As$ であり、$s$ だけに置き換える根拠はありません。$A=4$ の例では $2$ を $1/2$ に誤って縮めることになります。実際の会計のA6でもこの係数を保持する必要があります。
<!-- solution-end -->

## 6. 参照資料と次講

- [J. Adriazola, The Alpöge Proof of the Riemann Hypothesis, §3.1–3.2（2026-11-24固定版）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec3_accounting.tex)：七条件の消去、有限体のStepanov法との比較、素数冪の余項恒等式。
- [Rubinstein v2（2026-11-22）](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)：(M) に向けた算術的構成と仮定の枠組み。

次講では補助CM数体と素数の分解を扱い、どの素数で整除性の利得が生じるのかを学びます。
