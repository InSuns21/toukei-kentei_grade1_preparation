# ETO5 Kummer列・Pic・Brauer・Tate twist

前講で、局所的には解ける方程式の大域的な障害が接続写像に現れることを学びました。今回は単元の $n$ 乗根を局所的に取ります。関数の根を取れない障害は1次、直線束の根を取れない障害は2次に現れます。同じ有限係数でも Galois 作用が違えば計算結果が変わることも確認します。

## 1. 単元と根の層

スキーム $X$ の [小エタールsite](../ETO3/index.md#def-eto3-small-etale-site) で、各対象 $U\to X$ の構造層の大域切断を $\Gamma(U,\mathcal O_U)$ と書きます。積で逆元を持つ切断（単元）は制限で単元に移ります。単元の群を係数に取れば、根の選択のずれを記録できます。群演算は積で書き、コホモロジー群の演算は加法で書きます。

<a id="def-eto5-multiplicative-group"></a>

<!-- formal-statement-start -->
> **定義（エタール乗法群の層）**
>
> スキーム $X$ の小エタールsite 上で、各対象 $U\to X$ にアーベル群

$$
\mathbb G_m(U)=\Gamma(U,\mathcal O_U)^\times
$$

> を対応させ、制限を正則関数の引き戻しとする層を $\mathbb G_m$ と書く。
<!-- formal-statement-end -->

正則関数がエタール被覆で一意に降下することは構造層の層条件です（Stacks Project, [Theorem 59.22.4](https://stacks.math.columbia.edu/tag/03P2) の証明の次数0の部分）。整合する単元族を貼るとき、逆元族も整合するため貼り合わされ、積は局所的に1、従って大域でも1となります。

<!-- definition-example-start: def-eto5-multiplicative-group -->
**定義の確認**。$k$ を体、$t$ を不定元として $U=\operatorname{Spec}k[t,t^{-1}]$ では単元は $ct^m$（$c\in k^\times,\ m\in\mathbb Z$）です。Laurent 多項式の積では最低指数と最高指数がそれぞれ足されるので、積が1なら両因子の最高指数と最低指数の差が0でなければなりません。積と逆元は

$$
ct^m\cdot dt^r=cdt^{m+r},\qquad (ct^m)^{-1}=c^{-1}t^{-m}
$$

です。

$s$ を別の不定元として、環準同型 $k[t,t^{-1}]\to k[s,s^{-1}]$、$t\mapsto s^2$ を考えます。対応するスキームの射は逆向きです。

小エタールsite 上の例として $X=U$ と置き、$U$ の恒等射を対象とします。さらに $\operatorname{char}k\ne2$ なら、新しい不定元 $S$ の多項式 $S^2-t$ を $S$ で形式微分した値 $2s$ が可逆なので、[標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale) により $\operatorname{Spec}k[s,s^{-1}]\to U$ も対象となります。

この引き戻しでは $ct^m\mapsto cs^{2m}$ となり、積と逆元を保ちます。
<!-- definition-example-end -->

$n\geq1$ とします。根同士の比は $n$ 乗すると1になります。このような単元だけを集めます。

<a id="def-eto5-roots-of-unity"></a>

<!-- formal-statement-start -->
> **定義（1のn乗根のエタール層）**
>
> スキーム $X$ と正整数 $n$ に対し、乗法群の層の $n$ 乗写像の核を $\mu_n$ とする。各エタール対象 $U$ で

$$
\mu_n(U)=\{z\in\mathbb G_m(U):z^n=1\}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto5-roots-of-unity -->
**定義の確認**。$X=\operatorname{Spec}\mathbb R$、$n=4$ とすると $X$ での値は $\{1,-1\}$、$U=\operatorname{Spec}\mathbb C$ では $\{1,i,-1,-i\}$。後者は

$$
i^a i^b=i^{a+b},\qquad (i^a)^{-1}=i^{-a}
$$

で積と逆元について閉じています。

$U$ は [体上の有限エタール代数の分類](../ETO2/index.md#thm-eto2-field-algebra) により有限分離拡大から来るエタール対象であり、複素共役の引き戻しで $i$ は $-i$ に移り、4乗して1という条件は保存されます。
<!-- definition-example-end -->

体のスペクトルでの [幾何点の茎](../ETO3/index.md#def-eto3-geometric-stalk) は、$n$ が体で可逆なら [1のn乗根のGalois加群](../../GCO/GCO4/index.md#def-gco4-roots) です。茎が巡回群であっても、元の体で全ての根が見えるとは限りません。

## 2. Kummer列の完全性

例えば $\mathbb R$ で $-1$ の平方根は取れません。しかし $\mathbb C$ への被覆で取れます。一般のスキームでも、単元 $a$ に対して $T^n=a$ を方程式とする被覆を作れば根が得られます。ここで必要なのは $n$ が各局所環で単元であることです。

<a id="thm-eto5-kummer-sequence"></a>

<!-- formal-statement-start -->
> **定理（エタールKummer完全列）**
>
> スキーム $X$ と、$\mathcal O_X$ で可逆な正整数 $n$ を取る。アーベル群のエタール層の列

$$
1\longrightarrow\mu_n\longrightarrow\mathbb G_m
\xrightarrow{(\cdot)^n}\mathbb G_m\longrightarrow1
$$

> は短完全である。
<!-- formal-statement-end -->

核は定義から分かります。全射性は固定した環での全射性ではなく、エタール局所で根を作れることです。

<!-- proof-start -->
### 証明

$\mu_n$ の包含は対象ごとに単射で、$n$ 乗写像の核に一致します。任意のエタール対象 $U$ と単元 $a$ を取ります。$U$ のアフィン開被覆上で $a$ を $A^\times$ の元と見なし、

$$
B=A[T]/(T^n-a),\qquad t=T\bmod(T^n-a)
$$

と置きます。多項式 $F(T)=T^n-a$ の形式微分では係数環 $A$ を固定して不定元 $T$ だけを微分します。$F'(T)=nT^{n-1}$ で、その $B$ における像が $nt^{n-1}$ です。$t^n=a$ から

$$
t(a^{-1}t^{n-1})=1,\qquad
(nt^{n-1})n^{-1}(t^{-1})^{n-1}=1
$$

となるので、$t$ と微分係数はいずれも単元です。従って [標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale) により $\operatorname{Spec}B\to\operatorname{Spec}A$ はエタールです。

[標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale) の証明と同じく、モニック多項式による除法で $B$ は $1,t,\ldots,t^{n-1}$ を基底とする自由加群です。各素点の剰余体 $\kappa$ 上で $B\otimes_A\kappa=\kappa[T]/(T^n-\bar a)$ は次元 $n$ の非零環で、極大イデアルを持ちます。従って各素点の上に点があり、射は全射です。

この被覆で $a$ の引き戻しは $t^n$ となります。各アフィン開に同じ操作を施せば $U$ のエタール被覆で根が得られます。層の全射性の局所判定（[大域切断の左完全性の前提](../ETO4/index.md#prop-eto4-left-exact)）から右端まで完全です。
<!-- proof-end -->

標数 $p>0$ で $n=p$ とした反例を見ます。$K=\mathbb F_p(t)$ で $t$ は $p$ 乗元ではありません。$t$ 進付値を使えば

$$
v_t(b^p)=p v_t(b),\qquad v_t(t)=1
$$

となるためです。

もし非空のエタール被覆で根が得られれば、その上の点の剰余体は $K$ の有限分離拡大であり、そこに $t$ の $p$ 乗根が存在することになります。しかし $T^p-t$ の根は純非分離であり、分離拡大には入りません。

導関数は0で、上の被覆構成もエタールではありません。$\mu_p$ はこの体のエタールsite 上では自明な層です。平坦な被覆を用いる別の位相では根を扱えますが、エタール位相ではこの仮定が必要です。

## 3. Picard群と低次の障害

[可逆層](../../AG/AG2-06/index.md#def-ag2-06-invertible-sheaf) は Zariski 局所で階数1の自由加群となる構造層加群でした。その同型類をテンソル積で足す群が Picard 群 $\operatorname{Pic}(X)$ です（[Cartier因子類と可逆層の同型類](../../AG/AG2-07/index.md#thm-ag2-07-cartier-picard)）。ここでは一般のスキームでもこの可逆層による意味で使います。単位元は $\mathcal O_X$、逆元は双対層です。

[エタールコホモロジー](../ETO4/index.md#def-eto4-etale-cohomology) の次数 $j$ の群を $H^j_{\mathrm{et}}(X,F)$ と書きます。

[遷移関数](../../AG/AG2-06/index.md#def-ag2-06-transition-functions) による可逆層の表示を思い出しましょう。可逆層の局所基底 $e_i$ を選ぶと、重なりで $e_j=g_{ij}e_i$ と書けます。三重の重なりでは

$$
e_k=g_{jk}e_j=g_{jk}g_{ij}e_i
$$

なので $g_{ik}=g_{ij}g_{jk}$ です。

基底を $e'_i=h_i e_i$ に変えると

$$
g'_{ij}=h_jh_i^{-1}g_{ij}.
$$

係数のずれ $g'_{ij}g_{ij}^{-1}=h_jh_i^{-1}$ は [Čech 複体](../ETO4/index.md#def-eto4-cech-complex) の0次微分 $h_j-h_i$ を乗法で書いたものです。従って可逆層は単元の1次コホモロジーに対応するはずです。

<a id="thm-eto5-picard-comparison"></a>

<!-- formal-statement-start -->
> **定理（Picard群とエタール1次コホモロジー）**
>
> 任意のスキーム $X$ について、可逆層の同型類の群とエタール乗法群の層の1次コホモロジーの間に自然な群同型がある。

$$
\operatorname{Pic}(X)\simeq H^1_{\mathrm{et}}(X,\mathbb G_m).
$$
<!-- formal-statement-end -->

引用：Stacks Project, [Theorem 59.24.1](https://stacks.math.columbia.edu/tag/03P7) および [Lemma 21.6.1](https://stacks.math.columbia.edu/tag/040D)。この同定の一般部分には、1次コホモロジーによる局所自明な主斉次空間（局所的に群自身と同じ形を持つ空間）の分類と、エタール被覆による準連接加群の有効降下が必要です。後者はエタール局所の階数1の自由加群と整合する遷移写像から、元のスキーム上の可逆層を復元する定理です。

具体的には、可逆層の局所基底全体を集めた層を考えます。局所基底 $e$ と別の局所基底 $e'$ に対し、一意の単元 $g$ があって $e'=ge$ となります。

従ってこれは $\mathbb G_m$ が自由かつ推移的に作用する局所非空の層（$\mathbb G_m$ 主斉次空間）です。引用した分類によりその同型類が1次の類を定めます。

逆に主斉次空間の局所切断 $e_i$ を選べば、重なりの一意な単元 $g_{ij}$ は $e_k=g_{jk}e_j=g_{jk}g_{ij}e_i$ からコサイクル条件を満たします。この単元倍で各局所自由階数1の加群を同一視し、引用した有効降下を適用して可逆層を得ます。元の主斉次空間の局所切断は復元した可逆層の局所基底に対応し、重なりの単元も一致するため二つの構成は互いに逆です。

[遷移関数による可逆層の構成](../../AG/AG2-06/index.md#prop-ag2-06-gluing-transitions) により Zariski 被覆での逆構成は既習です。テンソル積の基底 $e_i\otimes f_i$ は遷移関数 $g_{ij}k_{ij}$ を持つため、同定は群演算と両立します。任意の固定被覆の Čech コホモロジーが導来関手と全次数で一致すると仮定しているわけではありません。

## 4. 二次の障害と二つの短完全列

体の上では [Brauer群と二次Galoisコホモロジーの同定](../../GCO/GCO4/index.md#thm-gco4-brauer-cohomology) がありました。一般のスキームでも二次コホモロジーを使えます。アーベル群 $M$ に対して $M[n]=\ker(n:M\to M)$ と書き、有限の正整数倍で零になる元全体を $M_{\mathrm{tors}}$ と書きます。

<a id="def-eto5-cohomological-brauer"></a>

<!-- formal-statement-start -->
> **定義（コホモロジー的Brauer群）**
>
> スキーム $X$ のコホモロジー的Brauer群を

$$
\operatorname{Br}'(X)
=H^2_{\mathrm{et}}(X,\mathbb G_m)_{\mathrm{tors}}
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto5-cohomological-brauer -->
**定義の確認**。$X=\operatorname{Spec}\mathbb R$ では [体のエタールコホモロジーとGaloisコホモロジー](../ETO4/index.md#thm-eto4-field-comparison) と [巡回代数とノルム商](../../GCO/GCO4/index.md#thm-gco4-cyclic-norm) を適用します。

$\mathbb C/\mathbb R$ は複素共役が生成する次数2の巡回 Galois 拡大で、$\mathbb C$ は代数閉体なので絶対 Galois 群は自明です。[Brauer群と二次Galoisコホモロジーの同定](../../GCO/GCO4/index.md#thm-gco4-brauer-cohomology) により

$$
\operatorname{Br}(\mathbb C)=H^2(\{1\},\mathbb C^\times)=0.
$$

従って相対 Brauer 群は $\operatorname{Br}(\mathbb R)$ 全体に等しく、[Brauer群と二次Galoisコホモロジーの同定](../../GCO/GCO4/index.md#thm-gco4-brauer-cohomology) を通じて二次群は

$$
H^2_{\mathrm{et}}(X,\mathbb G_m)\simeq
\mathbb R^\times/N_{\mathbb C/\mathbb R}(\mathbb C^\times)
$$

となります。非零複素数 $z=a+bi$ のノルムは

$$
N_{\mathbb C/\mathbb R}(z)=z\bar z=a^2+b^2>0
$$

であり、任意の正実数 $r$ は $\sqrt r$ のノルムなので商は符号群 $\{1,-1\}$。

非自明な類は2倍で零となり、全群が捩れ部分です。従って $\operatorname{Br}'(X)\simeq\mathbb Z/2\mathbb Z$ です。
<!-- definition-example-end -->

可逆層の $n$ 重テンソル積に対応するのは Picard 群の $n$ 倍写像です。[Kummer完全列](#thm-eto5-kummer-sequence) の接続写像は、その $n$ 倍の像で割った群から二次群への写像を誘導します。この誘導写像を $c_{1,n}$ と書き、後で可逆層ごとの第一Chern類として定義します。

<a id="thm-eto5-kummer-cohomology"></a>

<!-- formal-statement-start -->
> **定理（Kummer列の低次コホモロジー）**
>
> スキーム $X$ 上で正整数 $n$ が可逆とする。次の自然な列は短完全である。

$$
0\to\mathbb G_m(X)/\mathbb G_m(X)^n
\to H^1_{\mathrm{et}}(X,\mu_n)
\to\operatorname{Pic}(X)[n]\to0,
$$

$$
0\to\operatorname{Pic}(X)/n\operatorname{Pic}(X)
\xrightarrow{c_{1,n}}H^2_{\mathrm{et}}(X,\mu_n)
\to\operatorname{Br}'(X)[n]\to0.
$$
<!-- formal-statement-end -->

第一の列は単元の根と $n$ 乗が自明な直線束を、第二の列は直線束の根と Brauer 類を結びます。一般にこれらの列が自然に分裂するとは限りません。

<!-- proof-start -->
### 証明

[エタールKummer完全列](#thm-eto5-kummer-sequence) に [エタールコホモロジーの長完全列](../ETO4/index.md#thm-eto4-long-exact) を適用します。$H^j(F)$ は $H^j_{\mathrm{et}}(X,F)$ の略です。次数0では乗法表示なので矢印の $n$ は $a\mapsto a^n$、正次数では同じ層準同型が誘導する加法表示の $n$ 倍です。得られる部分は

$$
\mathbb G_m(X)\xrightarrow{n}\mathbb G_m(X)
\xrightarrow{\delta^0}H^1(\mu_n)
\to H^1(\mathbb G_m)\xrightarrow{n}H^1(\mathbb G_m)
$$

$$
\xrightarrow{\delta^1}H^2(\mu_n)
\to H^2(\mathbb G_m)\xrightarrow{n}H^2(\mathbb G_m).
$$

完全性より $\ker\delta^0=\mathbb G_m(X)^n$ です。従って $\delta^0$ は単元商からの単射を誘導し、その像は次の写像の核に一致します。次の写像の像は $n$ 倍写像の核であり、[Picard群とエタール1次コホモロジー](#thm-eto5-picard-comparison) によって $\operatorname{Pic}(X)[n]$ です。

同じ長完全列の次の接続写像 $\delta^1$ の核は $nH^1(\mathbb G_m)$ です。従って $\delta^1$ は $\operatorname{Pic}(X)/n\operatorname{Pic}(X)$ からの単射を誘導します。像は $H^2(\mu_n)\to H^2(\mathbb G_m)$ の核であり、後者の像は $H^2(\mathbb G_m)[n]$。$n$ 倍で零になる元は捩れ元なので

$$
H^2(\mathbb G_m)[n]=\operatorname{Br}'(X)[n].
$$

これで第二の短完全列も得られます。自然性は長完全列の自然性から従います。
<!-- proof-end -->

接続写像の値は、可逆層のテンソル冪としての根が存在するかを測ります。この2次の値に名前を付けます。

<a id="def-eto5-first-chern"></a>

<!-- formal-statement-start -->
> **定義（有限係数の第一Chern類）**
>
> スキーム $X$ 上で正整数 $n$ が可逆とする。可逆層 $\mathcal L$ の有限係数の第一Chern類を Kummer列の接続写像で

$$
c_{1,n}(\mathcal L)=
\delta^1([\mathcal L])\in H^2_{\mathrm{et}}(X,\mu_n)
$$

> と定める。
<!-- formal-statement-end -->

[Kummer列の低次コホモロジー](#thm-eto5-kummer-cohomology) の第二列で $\delta^1$ の核は $n\operatorname{Pic}(X)$ でした。従って次の条件は同値です。

$$
c_{1,n}(\mathcal L)=0
\iff [\mathcal L]\in n\operatorname{Pic}(X).
$$

右辺はある可逆層 $\mathcal M$ が存在して $\mathcal L\simeq\mathcal M^{\otimes n}$ となることです。

局所遷移関数 $g_{ij}$ に局所的な根 $b_{ij}$ を選ぶと、三重の重なりで

$$
(b_{ij}b_{jk}b_{ik}^{-1})^n=g_{ij}g_{jk}g_{ik}^{-1}=1
$$

となります。このずれが接続写像の局所的な意味です。根の選択には重なりの追加のエタール被覆が必要なことがあり、固定被覆の Čech 2次群だけで一般の接続写像を計算できるとは限りません。

<!-- definition-example-start: def-eto5-first-chern -->
**定義の確認**。$X=\mathbb P^1_{\mathbb C}$、$n=3$ とします。[射影直線のPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard) は $\mathbb Z$ で $\mathcal O(1)$ が生成元です。従って

$$
\delta^1([\mathcal O(d)])=d\,\delta^1([\mathcal O(1)]).
$$

上の短完全列の単射から $\delta^1([\mathcal O(1)])$ は位数3です。$d=2$ なら非零、$d=6$ なら $\mathcal O(6)=\mathcal O(2)^{\otimes3}$ なので零となり、定義の障害の意味を確認できます。
<!-- definition-example-end -->

同じ射影直線で、[Kummer列の低次コホモロジー](#thm-eto5-kummer-cohomology) の第一列の両端は零です。大域単元は $\mathbb C^\times$（[射影直線上のO(d)の大域切断](../../AG/AG2-06/index.md#thm-ag2-06-p1-sections) に $d=0$ を適用）、全てに $n$ 乗根があり、$\mathbb Z[n]=0$ です。従って $H^1(\mu_n)=0$。

さらに Stacks Project [Lemma 59.69.1](https://stacks.math.columbia.edu/tag/03RQ) は代数閉体上の滑らかな射影連結曲線に対し、$n$ が可逆なら $H^2(\mu_n)\simeq\mathbb Z/n\mathbb Z$ を与えます。$\mathbb P^1_{\mathbb C}$ はこの条件を満たすため、第二列の左端も中央も位数 $n$、単射は同型であり $\operatorname{Br}'(X)[n]=0$。この最後の消滅には曲線の外部定理を使用しました。Picard 群の計算だけからは従いません。

## 5. Azumaya代数との比較

[体の中心単純代数](../../GCO/GCO4/index.md#def-gco4-central-simple) は有限分離拡大で行列代数になります。これをスキームに移すため、局所的に行列代数となる構造層代数を考えます。

$\mathcal O_X$ 代数は各開集合で $\mathcal O_X$ の切断を中心に持つ結合的な代数で、制限は積と単位元を保ちます。

射 $f:U\to X$ に沿った代数の引き戻しは

$$
f^*\mathcal A=\mathcal O_U\otimes_{f^{-1}\mathcal O_X} f^{-1}\mathcal A
$$

です。ここで逆像層の係数を引き戻し先の構造層へ拡大しています。

以下の $\operatorname{End}(\mathcal E)$ は局所的な構造層線形自己準同型の層で、積は写像の合成です。

<a id="def-eto5-azumaya"></a>

<!-- formal-statement-start -->
> **定義（Azumaya代数）**
>
> スキーム $X$ 上の単位元付き結合的 $\mathcal O_X$ 代数 $\mathcal A$ がエタール被覆 $(f_i:U_i\to X)$ 上で、ある正整数 $r_i$ に対して

$$
f_i^*\mathcal A\simeq M_{r_i}(\mathcal O_{U_i})
$$

> と代数として同型となるとき、Azumaya代数という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto5-azumaya -->
**定義の確認**。$\mathcal E=\mathcal O_X^{\oplus2}$ とし $\mathcal A=\operatorname{End}(\mathcal E)$ とします。

任意の開集合 $V$ で標準基底を $e_1,e_2$ とし、線形写像 $u$ に対して

$$
u(e_j)=\sum_{i=1}^2 a_{ij}e_i\qquad(j=1,2)
$$

と書きます。

係数 $a_{ij}\in\mathcal O_X(V)$ を第 $j$ 列に並べた行列は $u$ を一意に定め、逆に任意の行列から線形写像を作れます。別の写像 $v$ の係数を $b_{ij}$ とすれば

$$
(u\circ v)(e_j)=\sum_{i=1}^2\left(\sum_{k=1}^2 a_{ik}b_{kj}\right)e_i.
$$

従って合成は行列積、恒等写像は単位行列です。この表示は開集合への制限とも交換します。恒等射 $X\to X$ 自身がエタール被覆で、そこで $\mathcal A=M_2(\mathcal O_X)$ なので全条件を満たします。
<!-- definition-example-end -->

有限局所自由で各点の階数が正の構造層加群 $\mathcal E,\mathcal F$ による行列代数の付加を許し、$\mathcal A\otimes\operatorname{End}(\mathcal E)\simeq\mathcal B\otimes\operatorname{End}(\mathcal F)$ なら同じ類とします。

<a id="def-eto5-azumaya-brauer"></a>

<!-- formal-statement-start -->
> **定義（スキームのAzumaya Brauer群）**
>
> スキーム $X$ 上の Azumaya代数の同値類の群を $\operatorname{Br}_{\mathrm{Az}}(X)$ とする。同値とは、各点で正の階数を持つ有限局所自由層 $\mathcal E,\mathcal F$ が存在し、代数同型

$$
\mathcal A\otimes\operatorname{End}(\mathcal E)
\simeq\mathcal B\otimes\operatorname{End}(\mathcal F)
$$

> が成り立つこと。群演算はテンソル積、零元は $\mathcal O_X$ の類、逆元は積の順序を反転した代数の類である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto5-azumaya-brauer -->
**定義の確認**。$M_2(\mathcal O_X)$ と $\mathcal O_X$ は、前者に $\operatorname{End}(\mathcal O_X)$、後者に $\operatorname{End}(\mathcal O_X^{\oplus2})$ を掛ければ同型です。

両者は零類であり、$M_2(\mathcal O_X)\otimes M_3(\mathcal O_X)$ は行列単位（指定した行・列だけ1で他は0の行列）について

$$
E_{ij}\otimes E_{kl}\longmapsto E_{(i,k),(j,l)}
$$

と移すことで $M_6(\mathcal O_X)$ に同型になります。この対応は基底を一対一に移し、積の添字条件 $j=i',\,l=k'$ を保存するので代数同型です。転置により反対代数も行列代数となり逆元も零類です。
<!-- definition-example-end -->

群の構成と比較は Stacks Project [§59.62](https://stacks.math.columbia.edu/tag/0A2J) を引用します。

豊富な可逆層とは、その正のテンソル冪の大域切断が零でない開集合のうちアフィンなものが位相の基底をなす可逆層です。例えば体上の射影空間の $\mathcal O(1)$ では斉次多項式の非消滅開集合がこの役割を果たします。

<a id="thm-eto5-brauer-comparison"></a>

<!-- formal-statement-start -->
> **定理（Azumaya Brauer群の比較）**
>
> 準コンパクトなスキーム $X$ には自然な単射

$$
\operatorname{Br}_{\mathrm{Az}}(X)
\hookrightarrow\operatorname{Br}'(X)
$$

> がある。さらに $X$ が分離的で豊富な可逆層を持つなら、この単射は同型である。
<!-- formal-statement-end -->

引用：Stacks Project §59.62（単射と捩れ性）、Colliot-Thélène–Skorobogatov, *The Brauer–Grothendieck Group* (2021), Theorem 3.3.2（Gabber の定理）。比較の全射性の証明は本講では引用します。

準コンパクト性によって行列サイズが局所的に有限個の値しか取らず、各サイズでの捩れ性から全体の類も有限位数となります。

具体的には同じサイズ $r$ の局所行列代数を貼る際の自己同型を、必要ならさらに局所化して可逆行列 $P_{ij}$ による共役 $M\mapsto P_{ij}MP_{ij}^{-1}$ として表します（局所的な持ち上げの存在は引用定理の一部です）。ここで $I_r$ は単位行列です。三重の重なりで共役の合成が一致するので、持ち上げのずれはスカラー行列になります。

$$
P_{ij}P_{jk}P_{ik}^{-1}=\lambda_{ijk}I_r.
$$

行列式を取ると

$$
\lambda_{ijk}^r
=\det(P_{ij})\det(P_{jk})\det(P_{ik})^{-1}.
$$

右辺は行列式を並べた1次のデータの乗法的な余境界です。従ってスカラーのずれで表される二次類の $r$ 倍は零になります。これは局所データによる捩れ性の説明であり、任意の固定被覆で二次コホモロジーを計算できることを仮定していません。

体の場合は [GCO4のBrauer群](../../GCO/GCO4/index.md#def-gco4-brauer) に戻り、[二次Galoisコホモロジーとの同定](../../GCO/GCO4/index.md#thm-gco4-brauer-cohomology) と一致します。一般のスキームでは $H^2(\mathbb G_m)$ 全体、捩れ部分、Azumaya代数の群を区別します。比較定理の仮定を確認せずに三者を等号で結ぶことはできません。

## 6. 有限係数のTate twist

$n$ が $X$ 上で可逆なら、幾何点の上で $T^n-1$ は相異なる $n$ 個の根を持ちます。その根は乗法で巡回群をなし、エタール局所で原始根を選べます。実際、根の有限エタール被覆のうち原始根となる部分を取ればよく、原始根である条件は有限個の真の約数 $d\mid n$ に対する $z^d\ne1$ です。

各 $z^d=1$ の部分は有限エタール被覆の開かつ閉な部分です。実際、

$$
T^n-1=(T^d-1)Q(T)
$$

とすると、$T^d=1$ の商環で $Q(T)=n/d$ は単元なので二因子の生成するイデアルは全体です。中国剰余定理により対応する環は直積に分かれます。幾何ファイバーに原始根があるため、残りの部分は全射です。

このため $\mu_n$ は [エタール定数層](../ETO3/index.md#def-eto3-constant-sheaf) としての環 $R=\underline{\mathbb Z/n\mathbb Z}$ 上の局所自由階数1の加群の層です。

ここで加群の加法は根の積、スカラー $[a]$ の作用は $z\mapsto z^a$ です。$z^n=1$ なので $a$ を $n$ の倍数だけ変えても同じ作用になります。

原始根 $\zeta$ のある被覆では、局所定数ラベルから根への層の射

$$
[a]\longmapsto \zeta^a
$$

を考えると、各幾何点で全単射です。[幾何点の茎による層の同型判定](../ETO3/index.md#thm-eto3-geometric-stalk-detection) により、この射は $R$ 加群の層の同型です。ただし大域的に原始根が選べるとは限りません。

その作用を保ったままテンソル積を取ります。負の指数には双対、すなわち定数環への線形写像の層を使います。

<a id="def-eto5-tate-twist"></a>

<!-- formal-statement-start -->
> **定義（有限係数のTate twist）**
>
> スキーム $X$ 上で $n\geq2$ が可逆であるとし、$R=\underline{\mathbb Z/n\mathbb Z}$ とする。整数 $r$ に対して

$$
R(0)=R,\qquad R(1)=\mu_n,
$$

$$
R(r)=\mu_n^{\otimes_R r}\quad(r>0),\qquad
R(-r)=\operatorname{Hom}_R(R(r),R)\quad(r>0)
$$

> と定める。ここで Hom は線形写像の層、テンソル積は層のテンソル積である。
<!-- formal-statement-end -->

局所基底を一つ取ればテンソル積も双対も階数1です。積の指数を加えると作用の倍率が掛かり、双対では倍率が逆数になります。

有限体 $\mathbb F_q$ では [有限体の有限係数の低次コホモロジー](../ETO4/index.md#thm-eto4-finite-field-low) と同じく、算術 Frobenius $\phi$ は分離閉包の元を $x\mapsto x^q$ に送ります。各係数の茎で誘導される自己同型を $T$ と書きます。

<!-- definition-example-start: def-eto5-tate-twist -->
**定義の確認**。$X=\operatorname{Spec}\mathbb F_5$、$n=3$ とします。幾何点で原始3乗根 $\zeta$ を基底とすれば、$\zeta^a$ を $a\in\mathbb Z/3\mathbb Z$ と同一視できます。

算術 Frobenius は $\zeta\mapsto\zeta^5=\zeta^2$ なので倍率は2。二重テンソル積の基底 $\zeta\otimes\zeta$ の倍率は $2\cdot2=1\bmod3$ です。

双対の基底 $\lambda(\zeta)=1$ には逆作用 $\lambda\mapsto\lambda\circ T^{-1}$ が入り、倍率は $2^{-1}=2\bmod3$ です。0次 twist の倍率は1で、1次 twist と異なります。
<!-- definition-example-end -->

<a id="prop-eto5-frobenius-twist"></a>

<!-- formal-statement-start -->
> **命題（有限体上のTate twistの作用と低次群）**
>
> $X=\operatorname{Spec}\mathbb F_q$、$n\geq2$、$\gcd(q,n)=1$ とする。整数 $r$ に対し $R(r)$ の幾何点の茎で算術 Frobenius は $q^r$ 倍として作用する。従って原始根による座標を選び $M=\mathbb Z/n\mathbb Z$ とおくと（負の $r$ では法 $n$ の逆元の冪を取る）

$$
H^0_{\mathrm{et}}(X,R(r))\simeq\ker(q^r-1:M\to M),
$$

$$
H^1_{\mathrm{et}}(X,R(r))\simeq M/(q^r-1)M.
$$
<!-- formal-statement-end -->

見取り図：原始根で係数の茎を座標化し、テンソル積と双対で倍率を計算してから有限体の低次公式に代入します。

<!-- proof-start -->
### 証明

原始根 $\zeta$ を選ぶと $a\mapsto\zeta^a$ は群同型で、算術 Frobenius は $\zeta^a\mapsto\zeta^{qa}$。従って1次 twist の倍率は $q$。

純テンソルの各因子に $q$ を掛けるので正の $r$ では倍率は $q^r$ です。

双対作用は $\lambda\mapsto\lambda\circ T^{-1}$ なので負の $r$ では法 $n$ での逆数の冪となります。$q$ は法 $n$ で単元であり、この操作は可能です。0次では自明作用です。

茎は有限群であり、[有限体の有限係数の低次コホモロジー](../ETO4/index.md#thm-eto4-finite-field-low) に $T=q^r$ を代入して二式を得ます。原始根を変えると座標は単元倍で変わります。その座標変換は $q^r$ 倍写像と可換なので核・余核の同型型は変わりません。ただし一般の twist の茎から $M$ への同型自体が原始根の選択によらないという意味ではありません。
<!-- proof-end -->

例えば $q=7,n=4,r=1$ では $q-1=6\equiv2\bmod4$、核は $\{0,2\}$、像も $\{0,2\}$ で両次数は $\mathbb Z/2\mathbb Z$。

$r=2$ なら $49-1\equiv0\bmod4$ で両次数は $\mathbb Z/4\mathbb Z$ です。幾何的 Frobenius は算術的 Frobenius の逆なので倍率も逆になります。根の群を単に定数係数と置き換えると、この差が失われます。

## 7. 演習

### ETO5-A1 局所的な根の構成

- Level: A

$A=\mathbb F_5[t,t^{-1}]$、$n=3$ とする。$t$ の3乗根を与えるエタール被覆を構成し、微分係数の逆元を求めよ。

<!-- solution-start -->
**詳細解答**

新しい不定元を $S$ とし、$B=A[S]/(S^3-t)$、$s=S\bmod(S^3-t)$ と置く。

$t$ を係数として固定し $S$ で取る形式微分は $3S^2$、その $B$ での像は $3s^2$ である。

$s^3=t$ から $s^{-1}=t^{-1}s^2$、$3^{-1}=2$（法5）なので

$$
(3s^2)^{-1}=2s^{-2}=2t^{-1}s.
$$

実際 $3s^2\cdot2t^{-1}s=6t^{-1}t=1$。モニックな式なので $1,s,s^2$ が $A$ 基底であり、各剰余体上の代数も次元3の非零環となる。[エタールKummer完全列](#thm-eto5-kummer-sequence) の構成により全射エタール射となり、$s$ が求める根である。
<!-- solution-end -->

### ETO5-A2 実数の平方類

- Level: A

$X=\operatorname{Spec}\mathbb R$ で $H^1_{\mathrm{et}}(X,\mu_2)$ を求めよ。

<!-- solution-start -->
**詳細解答**

体上の階数1のベクトル空間は基底を選べば自明だから $\operatorname{Pic}(X)=0$。[Kummer列の低次コホモロジー](#thm-eto5-kummer-cohomology) の第一列から

$$
H^1_{\mathrm{et}}(X,\mu_2)\simeq
\mathbb R^\times/(\mathbb R^\times)^2.
$$

正実数は全て平方であり負実数は平方ではない。符号写像の核が平方群なので商は $\mathbb Z/2\mathbb Z$、非零類は $-1$ で代表される。
<!-- solution-end -->

### ETO5-A3 第一Chern類

- Level: A

$X=\mathbb P^1_{\mathbb C}$、$n=6$ とする。$c_{1,6}(\mathcal O(8))$ の位数と $c_{1,6}(\mathcal O(-12))$ を求めよ。

<!-- solution-start -->
**詳細解答**

[射影直線のPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard) と [Kummer列の低次コホモロジー](#thm-eto5-kummer-cohomology) の第二列より、$\mathbb Z/6\mathbb Z$ が単射で二次群に入る。

$8$ の類は2で、$2k=0\bmod6$ は $3\mid k$ と同値。従って位数3。

$-12=6(-2)$ なので $\mathcal O(-12)=\mathcal O(-2)^{\otimes6}$、その類は零である。
<!-- solution-end -->

### ETO5-A4 標数条件

- Level: A

$K=\mathbb F_3(u)$ のエタールsite で3乗写像が全射でない理由を示せ。

<!-- solution-start -->
**詳細解答**

$u$ の付値は1であるが $b^3$ の付値は $3v_u(b)$ なので $u$ は $K$ 内の3乗元ではない。

$T^3-u$ の導関数は0で、その唯一の幾何的な根は $K$ にない純非分離元である。有限分離拡大には入らないため非空のエタール対象の点でも根を持てない。[エタールKummer完全列](#thm-eto5-kummer-sequence) の可逆性の仮定が壊れている。
<!-- solution-end -->

### ETO5-A5 行列代数の類

- Level: A

$M_2(\mathcal O_X)$ と $M_5(\mathcal O_X)$ が同じ Azumaya Brauer 類になることを確認せよ。

<!-- solution-start -->
**詳細解答**

[スキームのAzumaya Brauer群](#def-eto5-azumaya-brauer) の同値関係で $\mathcal E=\mathcal O_X^{\oplus5}$、$\mathcal F=\mathcal O_X^{\oplus2}$ を選ぶ。行列単位のテンソル積を二組の添字の行列単位へ送れば両方とも $M_{10}(\mathcal O_X)$ と同型になる。積を取る際の二つの添字の一致条件も保存されるので代数同型である。従って同じ類であり、いずれも $\mathcal O_X$ と同値な零類である。
<!-- solution-end -->

### ETO5-B1 根の選択と接続写像

- Level: B

体 $K$ で正整数 $n$ が可逆とする。$a\in K^\times$、分離閉包 $K^s$ 内の根 $b^n=a$ を取り、$g$ を絶対 Galois 群 $G_K=\operatorname{Gal}(K^s/K)$ の元とする。

$g(b)/b$ が1次コサイクルを定めること、根の変更で類が変わらないことを示し、Kummer列の接続写像との関係を説明せよ。

<!-- solution-start -->
**詳細解答**

$(g(b)/b)^n=g(a)/a=1$ なので値は $\mu_n$ に属する。$c(g)=g(b)/b$ と置けば

$$
c(g)g(c(h))=\frac{g(b)}b\frac{gh(b)}{g(b)}
=c(gh).
$$

多項式 $T^n-a$（$T$ は不定元）は根で形式微分 $nT^{n-1}$ の値が非零なので分離多項式であり、その有限 Galois 分解体 $E/K$ を選べる。

$c(g)$ は $g$ の $E$ への制限だけで決まり、有限離散商 $\operatorname{Gal}(E/K)$ を経由するため連続である。別の根 $bz$（$z^n=1$）では

$$
c'(g)=c(g)g(z)/z,
$$

となる。[乗法群のKummer同型](../../GCO/GCO4/index.md#thm-gco4-kummer) の証明と同じく、比 $c'(g)c(g)^{-1}=g(z)/z$ は0次余鎖 $z$ の乗法的余境界なので1次の類は変わらない。

これは [体のエタールコホモロジーとGaloisコホモロジー](../ETO4/index.md#thm-eto4-field-comparison) の同定のもとで、$n$ 乗写像の持ち上げ $b$ に余鎖微分を取ったものである。

従って [エタールコホモロジーの長完全列](../ETO4/index.md#thm-eto4-long-exact) の接続写像 $\delta^0(a)$ に対応し、[乗法群のKummer同型](../../GCO/GCO4/index.md#thm-gco4-kummer) を回復する。
<!-- solution-end -->

### ETO5-B2 有限体とねじり

- Level: B

$\mathbb F_5$ 上の $R=\underline{\mathbb Z/8\mathbb Z}$ に対し、$r=-1,0,1,2$ の $H^0(R(r)),H^1(R(r))$ を求めよ。

<!-- solution-start -->
**詳細解答**

$\gcd(5,8)=1$ なので [有限体上のTate twistの作用と低次群](#prop-eto5-frobenius-twist) を使える。$5^2=25=1\bmod8$ より $5^{-1}=5$。

$r=-1,1$ では $T-1=4$ で核は $\{0,2,4,6\}$、像は $\{0,4\}$。核は2で生成される位数4の巡回群、余核も1の類で生成される位数4の巡回群である。

$r=0,2$ では $T=1$、従って核は全群、像は零。両次数とも $\mathbb Z/8\mathbb Z$ となる。作用の違いが群の位数に現れる。
<!-- solution-end -->

### ETO5-B3 完全列から読める範囲

- Level: B

$n=4$ が可逆なスキームで $\operatorname{Pic}(X)\simeq\mathbb Z\oplus\mathbb Z/2\mathbb Z$、$\operatorname{Br}'(X)[4]\simeq\mathbb Z/2\mathbb Z$ とする。$H^2_{\mathrm{et}}(X,\mu_4)$ の位数を求め、これらの情報だけで分裂を結論できるか考えよ。

<!-- solution-start -->
**詳細解答**

$A=\mathbb Z/4\mathbb Z\oplus\mathbb Z/2\mathbb Z$ と置く。$4\operatorname{Pic}(X)=4\mathbb Z\oplus0$ なので商は $\mathbb Z/4\mathbb Z\oplus\mathbb Z/2\mathbb Z$、位数8。[Kummer列の低次コホモロジー](#thm-eto5-kummer-cohomology) による短完全列の全射の各ファイバーは核の剰余類で8元を持つ。従って中央は $8\cdot2=16$ 元である。

係数 $\mu_4$ は4倍で零になるため、コホモロジーも4倍で零になる。この制約の下でも、抽象群の短完全列として分裂例 $A\oplus\mathbb Z/2\mathbb Z$ と、非分裂例 $\mathbb Z/4\mathbb Z\oplus\mathbb Z/4\mathbb Z$ がある。

後者では包含 $(a,b)\mapsto(a,2b)$、商写像 $(x,y)\mapsto y\bmod2$ とすれば完全である。実際、包含の像は第2成分が偶数の組全体で、これは商写像の核である。商写像は $(0,1)$ を非零類へ送るため全射である。

しかし商の生成元の持ち上げは第2成分が奇数なので位数4となり、位数2の持ち上げがない。従って与えられた群と位数だけでは分裂を結論できない（これらの抽象例のスキームによる実現は主張していない）。
<!-- solution-end -->

### ETO5-C1 二つの基底スキームでの障害

- Level: C

$n=2$ とする。以下 $H^j(Z,F)$ はスキーム $Z$ 上の $H^j_{\mathrm{et}}(Z,F)$ を表す。

1. $X=\operatorname{Spec}\mathbb R$ の Picard 群、$H^1(X,\mu_2)$、$H^2(X,\mu_2)$ を求めよ。
2. $Y=\mathbb P^1_{\mathbb C}$ で同じ三つの群を求めよ。ただし Stacks Project Lemma 59.69.1 の滑らかな射影連結曲線の2次群の定理を使用してよい。
3. それぞれの二次群で、第一Chern類の像とコホモロジー的Brauer群への写像を区別せよ。

<!-- solution-start -->
**詳細解答**

設問1。体上の階数1の加群は自由なので $\operatorname{Pic}(X)=0$。$2$ は可逆で、[Kummer列の低次コホモロジー](#thm-eto5-kummer-cohomology) の第一列より $H^1(X,\mu_2)\simeq\mathbb R^\times/(\mathbb R^\times)^2\simeq\mathbb Z/2\mathbb Z$。

[体のエタールコホモロジーとGaloisコホモロジー](../ETO4/index.md#thm-eto4-field-comparison) と [巡回代数とノルム商](../../GCO/GCO4/index.md#thm-gco4-cyclic-norm) を使う。$\mathbb C/\mathbb R$ は次数2の巡回拡大である。

第4節の [コホモロジー的Brauer群](#def-eto5-cohomological-brauer) の例で確認したように $\operatorname{Br}(\mathbb C)=0$ なので相対 Brauer 群は全体であり、[Brauer群と二次Galoisコホモロジーの同定](../../GCO/GCO4/index.md#thm-gco4-brauer-cohomology) により二次の乗法群係数は $\mathbb R^\times/N_{\mathbb C/\mathbb R}(\mathbb C^\times)$ となる。

ノルムは $z\bar z>0$ で、全ての正実数は平方根のノルムである。商は符号群で全元が2捩れなので $\operatorname{Br}'(X)[2]\simeq\mathbb Z/2\mathbb Z$。第二列は

$$
0\to0\to H^2(X,\mu_2)\to\mathbb Z/2\mathbb Z\to0.
$$

従って右の写像は同型。

設問2。[射影直線のPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard) から $\operatorname{Pic}(Y)=\mathbb Z$。

大域単元は $\mathbb C^\times$（[射影直線上のO(d)の大域切断](../../AG/AG2-06/index.md#thm-ag2-06-p1-sections) の $d=0$）。平方写像は全射、$\mathbb Z[2]=0$ なので第一列から $H^1(Y,\mu_2)=0$。

$Y$ は代数閉体上の滑らかな射影連結曲線で、2は可逆だから引用した定理で $H^2(Y,\mu_2)\simeq\mathbb Z/2\mathbb Z$。第二列は

$$
0\to\mathbb Z/2\mathbb Z\to\mathbb Z/2\mathbb Z
\to\operatorname{Br}'(Y)[2]\to0.
$$

左の写像は単射で両群の位数が等しいので同型、右端は零。

設問3。$X$ では第一Chern類の像は零で、非零の二次類は非零 Brauer 類を与える。$Y$ では $\mathcal O(1)$ の第一Chern類が二次群の生成元で、Brauer 群への像は零。同じ二次群の位数でも、その元が表す障害は異なる。
<!-- solution-end -->

## 8. 次講への接続

Kummer列から $\mu_n$ を係数とする低次群と直線束・Brauer 類が結び付きました。有限係数の twist は茎の群だけでなく Galois 作用を保持します。次講では係数層を保ったまま基底を変えたとき、幾何ファイバーのコホモロジーと高次順像がいつ一致するかを扱います。

参考文献：Stacks Project [§59.28 Kummer theory](https://stacks.math.columbia.edu/tag/03PK)、[§59.24 Picard groups](https://stacks.math.columbia.edu/tag/03P7)、[§59.62 The Brauer group of a scheme](https://stacks.math.columbia.edu/tag/0A2J)、[§59.69 Picard groups of curves](https://stacks.math.columbia.edu/tag/03RN)。Colliot-Thélène and Skorobogatov, *The Brauer–Grothendieck Group*, Springer, 2021, Theorem 3.3.2。
