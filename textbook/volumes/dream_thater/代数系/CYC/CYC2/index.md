# CYC2 主因子とCH^1・Picの同一視・滑らかさの必要性

前講の[有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence)では、部分スキームを整数係数で数え、関数の因子を零とみなしました。一方、[Cartier因子類と可逆層の同型類](../../AG/AG2-07/index.md#thm-ag2-07-cartier-picard)では、局所方程式から線束を作りました。曲面では曲線を数える操作と線束を貼る操作がいつ同じ情報になるでしょうか。

以下、$X$ は複素数体 $k=\mathbb C$ 上の有限型の整多様体（分離的な整スキーム）とし、次元を $n\ge1$ とします。$K=k(X)$ は関数体、$K^\times=K\setminus\{0\}$ はその乗法群です。局所環や生成点は[スキーム](../../AG/AG3-04/index.md#def-ag3-04-scheme)の意味で用います。

## 1. 余次元1では関係式が単純になる

曲線上の[Weil因子](../../AG/AG2-07/index.md#def-ag2-07-weil-divisor)を高次元へ拡張し、余次元1の整閉部分スキームの有限整数和をWeil因子と呼びます。その群は[サイクル群の余次元表示](../CYC1/index.md#def-cyc1-cycle)で $Z^1(X)=Z_{n-1}(X)$ です。$CH^1(X)=CH_{n-1}(X)$ と書き、非零有理関数 $f$ の[長さによる因子](../CYC1/index.md#def-cyc1-cycle-divisor)を $\operatorname{div}_X(f)$ とします。曲面なら曲線の和です。前講の有理同値に使う一つ上の次元の整閉部分スキームは、この場合には $X$ 自身しかありません。

<a id="prop-cyc2-chow-divisor"></a>

<!-- formal-statement-start -->
> **命題（余次元1のChow群の因子表示）**
> $X$ を体 $k$ 上の有限型整多様体、$n=\dim X\ge1$、$K=k(X)$ とする。$Z^1(X)$ をWeil因子の群とし、$\operatorname{div}_X(f)$ を長さによる関数の因子とする。このとき
$$
CH^1(X)=Z^1(X)/\operatorname{div}_X(K^\times).
$$
<!-- formal-statement-end -->

### 証明の見取り図

有理同値の生成元を次元 $n-1$ の場合に書き出すだけです。関数の積が因子の加法に対応するため、生成する部分群は既に関数の因子の像です。

<!-- proof-start -->
### 証明

[アフィン整域の次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg)により有限型整多様体の真の整閉部分スキームは次元が下がります（部分スキームと交わるアフィン開集合に制限すると非零素イデアルで商を取ります。商の任意の素イデアル鎖の前に元の整域の零イデアルを付け加えられるので、次元が少なくとも1減ります）。従って $n$ 次元の整閉部分スキームは $X$ のみです。[有理同値の定義](../CYC1/index.md#def-cyc1-rational-equivalence)の $R_{n-1}(X)$ は $\operatorname{div}_X(f)$ 全体で生成されます。[因子の有限性と加法性](../CYC1/index.md#prop-cyc1-divisor-finite)により
$$
\operatorname{div}_X(fg^{-1})=\operatorname{div}_X(f)-\operatorname{div}_X(g).
$$
従って像は既に部分群であり、これで割ると結論を得ます。
<!-- proof-end -->

例えば $\mathbb A^2$ の座標軸 $V(x)$ は関数 $x$ の因子です。生成点 $(x)$ の局所環 $k[x,y]_{(x)}$ では $x$ が極大イデアルを生成し、商は剰余体 $k(y)$ なので長さ1です。

[長さによる位数](../CYC1/index.md#def-cyc1-length-order)は分母 $1$ の長さを引いて

$$
\operatorname{ord}_{k[x,y]_{(x)}}(x)=1-0=1
$$

となります。他の余次元1の点では $x$ は単元です。従って $[V(x)]$ はChow群では零になりますが、サイクルそのものは零ではありません。

## 2. 局所方程式と線束をつなぐ

[Cartier因子](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor)は開被覆 $(U_i)$ と非零有理関数 $(f_i)$ の組で、重なりで $f_i/f_j$ が正則単元となるものです。細分して単元倍しか違わない表示を同一視します。加法は局所方程式の積、逆元は逆数です。全体の一つの関数 $h\in K^\times$ で表す因子を主Cartier因子 $(h)$ とし、Cartier因子群を $\operatorname{CaDiv}(X)$、主Cartier因子の部分群を $\operatorname{Prin}(X)$ と書きます。

局所方程式を選ぶと、その零・極の重複度からWeil因子を作れます。$\eta_V$ は $V$ の生成点、$\mathcal O_{X,\eta_V}$ はその点の局所環です。有限型整多様体の余次元1ではこの環は一次元Noether局所整域なので、[長さによる位数](../CYC1/index.md#def-cyc1-length-order)が定義できます。特異点でも前講の長さによる位数を使えることがここで役立ちます。

<a id="prop-cyc2-cartier-cycle"></a>

<!-- formal-statement-start -->
> **命題（Cartier因子の余次元1サイクル）**
> $X$ を有限型整多様体とする。Cartier因子 $D=(U_i,f_i)$ に対し、余次元1の整閉部分スキーム $V$ の生成点 $\eta_V\in U_i$ における長さによる位数を係数とする。
$$
c(D)=\sum_V\operatorname{ord}_{\mathcal O_{X,\eta_V}}(f_i)[V].
$$
> これは表示によらない有限和であり、加法を保つ。主Cartier因子 $(h)$ は $\operatorname{div}_X(h)$ に写る。
<!-- formal-statement-end -->

### 証明の見取り図

局所単元の位数が零であることと、有限型スキームが有限個のチャートで覆えることを使います。

<!-- proof-start -->
### 証明

$\eta_V\in U_i\cap U_j$ では $f_i/f_j$ は局所環の単元です。分子・分母の商の長さがともに零となる表示を取れるので、[長さによる位数](../CYC1/index.md#def-cyc1-length-order)は零です。[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity)から二つの局所方程式の位数が等しくなります。細分表示の比較にも同じ議論を適用します。

有限個の非空アフィン開集合へ細分し、各開集合上の $f_i$ の因子が有限和であることを[因子の有限性](../CYC1/index.md#prop-cyc1-divisor-finite)から得ます。全ての $\eta_V$ は少なくとも一つの開集合に含まれ、そこで非零係数となる $V$ はその有限個の余次元1部分スキームの閉包のいずれかです。従って全体でも有限和です。積の位数が和になることから加法性が従い、全チャートで $h$ を選ぶと主因子の定義そのものになります。
<!-- proof-end -->

[因子に付随する可逆層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle)は、局所基底 $e_i=1/f_i$ で表されます。重なりでは
$$
e_j=(f_i/f_j)e_i.
$$
例えば $f_i=x$ が全体で使えるとき、$1/x$ は可逆層の大域基底です。$x=0$ に極を持つ有理関数表示でも、その層の中では正則な基底です。

[Cartier因子類と可逆層の同型類](../../AG/AG2-07/index.md#thm-ag2-07-cartier-picard)により、Cartier因子を主Cartier因子で割ると線束のテンソル積による群 $\operatorname{Pic}(X)$ になります。この既出の証明は整多様体の生成点の関数体上で非零基底を選ぶもので、高次元でも通用します。

具体的に線束の局所基底 $b_i$ と非零有理切断 $s=h_i b_i$ を取ります。各 $h_i\in K^\times$ はその基底に関する有理関数係数です。重なりでの基底変換から

$$
b_j=g_{ij}b_i,\qquad h_i/h_j=g_{ij}
$$

となります。従って $h_i$ を局所方程式とする因子が元の線束を復元します。

有理切断を $as$（$a\in K^\times$）に変えると局所方程式は $ah_i$ になり、主因子だけ変わります。

[余次元1のChow群の因子表示](#prop-cyc2-chow-divisor)と[Cartier因子の余次元1サイクル](#prop-cyc2-cartier-cycle)を合わせれば、線束の同型類からChow群への準同型が得られます。次の問いはこれが逆に戻れるかどうかです。

## 3. 滑らかさはどこで効くか

[一意分解整域（UFD）](../../RNG/RNG3/index.md#def-rng3-ufd)とは、どの非零非単元も素元の積に順序と単元倍を除いて一意に分解できる整域です。[素元](../../RNG/RNG3/index.md#def-rng3-irreducible-prime)は零でも単元でもなく、積を割ればその一方を割る元です。局所環でこの性質があれば、余次元1の部分空間を素元で表現できます。

ここでは二つの可換環論・代数幾何学の結果を証明入力として引用します。[正則局所環と埋め込み次元](../../AG/AG2-11/index.md#def-ag2-11-regular-local)の定義では、Noether局所環 $(A,\mathfrak m)$ が正則局所環であるとは、剰余体上の $\mathfrak m/\mathfrak m^2$ の次元がKrull次元 $\dim A$ と一致することです。

- 体上で滑らかなスキーム（[滑らかさ](../../AG/AG3-12/index.md#def-ag3-12-smooth-algebra)）の各局所環は正則局所環である（[Stacks Project, Lemma 33.25.3, Tag 056S](https://stacks.math.columbia.edu/tag/056S)）。
- 正則局所環はUFDである（[Stacks Project, Lemma 15.123.2, Tag 0AG0](https://stacks.math.columbia.edu/tag/0AG0)）。一般次元でのこの深い環論的結果は引用し、以下の因子とChow群の同型自体を証明する。

全体の座標環がUFDでなくても、各点の局所環だけで素元を選べれば因子を局所的に扱えます。

<a id="def-cyc2-locally-factorial"></a>

<!-- formal-statement-start -->
> **定義（局所階乗的整多様体）**
> 整多様体 $X$ の任意の点 $x$ における局所環 $\mathcal O_{X,x}$ が一意分解整域であるとき、$X$ を局所階乗的という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc2-locally-factorial -->
**定義の確認**。$B=k[x,y]$ とすると、アフィン平面の任意の点は素イデアル $\mathfrak p\subset B$ に対応します。[素スペクトルの局所環付き空間性](../../AG/AG3-03/index.md#thm-ag3-03-affine-lrs)により、調べるべき局所環は $B_{\mathfrak p}$ です。

体 $k$ はUFDなので、[一意分解整域上の多項式環](../../RNG/RNG4/index.md#thm-rng4-ufd-polynomial)を二度適用すると $B$ もUFDです。任意の非零元 $a/b\in B_{\mathfrak p}$（$b\notin\mathfrak p$）の分子を素元分解すると、$\mathfrak p$ に属さない素元と分母は局所化で単元になります。残る素元 $\pi\in\mathfrak p$ は局所化後も素元です。

実際、$(\pi)\subseteq\mathfrak p$ なので、その商 $B/(\pi)$ の局所化は非零の整域です。従って

$$
a/b=u\prod_{\pi\in\mathfrak p}\pi^{e_\pi},
\qquad u\in B_{\mathfrak p}^{\times},\quad e_\pi\ge0
$$

と有限積に分解できます。二つの表示の分母を払うと $B$ の等式となり、分母に $\mathfrak p$ 内の素元は現れないので、その指数は $B$ での一意分解により一致します。従って任意の $\mathfrak p$ で局所環がUFDです。閉点だけでなく生成点も含む全点で条件を確かめたので、アフィン平面は局所階乗的です。
<!-- definition-example-end -->

次の補題では、[素イデアル鎖とKrull次元](../../AG/AG1-09/index.md#def-ag1-09-krull-dimension)に従い、素イデアル $\mathfrak p$ の高さを $\dim A_{\mathfrak p}$ とします。高さ1ならその下の素イデアル鎖の最大の長さは1です。素元は同伴（単元倍）ごとに一つ代表を選んで数えます。

<a id="lem-cyc2-local-ufd"></a>

<!-- formal-statement-start -->
> **補題（局所UFDでの因子と素元の指数）**
> $A$ をNoether局所UFD、$K$ をその分数体とする。高さ1の素イデアルは素元 $\pi$ で生成される。非零分数を素元の整数冪と単元の積に分解すると、$(\pi)$ での長さによる位数は $\pi$ の指数である。全ての高さ1の位数が零なら分数は $A$ の単元である。
<!-- formal-statement-end -->

### 証明の見取り図

高さ1の素イデアルの中にある非零元を素元分解します。局所化では該当する素元以外を単元にするため、商の長さが指数を数えます。

<!-- proof-start -->
### 証明

高さ1の素イデアル $\mathfrak p$ に非零元を一つ取り、素元分解します。素イデアル性から一つの素元 $\pi$ が $\mathfrak p$ に属し、$(0)\subsetneq(\pi)\subseteq\mathfrak p$ です。高さ1なので後者は等号です。逆に素元の生成するイデアルの高さは1です。

もし $(0)\subsetneq\mathfrak q\subsetneq(\pi)$ なら、同じ分解で $\mathfrak q$ に入る素元が存在し、それは $\pi$ の倍数なので $\pi$ と同伴となり矛盾します。

任意の非零分数 $f$ は分子と分母の素元分解の差を取って
$$
f=u\prod_{\pi}\pi^{m_\pi}
$$
と書けます。$u$ は単元、$m_\pi$ は有限個を除き零の整数です。$A_{(\pi)}$ では他の素元は単元なので $f$ は $\pi^{m_\pi}$ の単元倍になります。

$A$ はNoether整域であり、高さ1の素イデアル $(\pi)$ における局所化 $A_{(\pi)}$ は一次元Noether局所整域です。$A_{(\pi)}/(\pi)$ は剰余体で長さ1です。[商の長さの補題](../CYC1/index.md#lem-cyc1-length)を繰り返して

$$
\ell(A_{(\pi)}/(\pi^a))=a\qquad(a\ge0)
$$

を得ます。負の指数も[長さによる位数](../CYC1/index.md#def-cyc1-length-order)で分母の長さを引けば $m_\pi$ となります。全て零なら $f=u$ です。
<!-- proof-end -->

例えば $A=k[x,y]_{(x,y)}$ の分数 $x^2/y$ は $(x)$ で位数2、$(y)$ で位数 $-1$ です。その他の高さ1の素イデアルで位数は零です。

<a id="thm-cyc2-cartier-weil"></a>

<!-- formal-statement-start -->
> **定理（局所階乗的整多様体のCartier因子とWeil因子）**
> $X$ を有限型の局所階乗的整多様体とする。Cartier因子群を $\operatorname{CaDiv}(X)$ とすると
$$
c:\operatorname{CaDiv}(X)\longrightarrow Z^1(X)
$$
> は群同型であり、主因子同士を対応させる。
<!-- formal-statement-end -->

### 証明の見取り図

各点の局所環で、与えられた因子の係数を素元の指数に翻訳します。近傍を狭めて余分な因子を消し、重なりでは差の位数が全て零なので局所方程式の比が単元になります。

<!-- proof-start -->
### 証明

まず任意の点 $x\in X$ を取り、$A=\mathcal O_{X,x}$ とします。$x$ を含む余次元1の整閉部分スキーム $V$ は $A$ の高さ1の素イデアル $\mathfrak p_V$ に対応します。これは $x$ のアフィン近傍で、$x$ の素イデアルに含まれる素イデアルを局所化する対応で、高さ1の鎖も保存します。その生成点での局所環は $A_{\mathfrak p_V}$ です。

Weil因子 $D=\sum_V n_V[V]$ を取ります。[局所UFDでの因子と素元の指数](#lem-cyc2-local-ufd)により、$x$ を含む台（非零係数を持つ成分の集合）の成分ごとに $\mathfrak p_V=(\pi_V)$ と書き、
$$
f_x=\prod_{\substack{V\ni x\\ n_V\ne0}}\pi_V^{n_V}\in K^\times
$$
と置きます。和の台は有限なので積も有限です。各 $x$ を含む成分で $f_x$ の位数は $n_V$ であり、台にない $x$ を含む成分では零です。

[因子の有限性](../CYC1/index.md#prop-cyc1-divisor-finite)により $\operatorname{div}_X(f_x)-D$ は有限台で、上の計算からその各成分は $x$ を含みません。それらの閉集合を全て除いた開近傍 $U_x$ では $\operatorname{div}(f_x)$ と $D$ の制限が一致します。

重なり $U_x\cap U_y$ の任意の点 $z$ について、比 $f_x/f_y$ は $\mathcal O_{X,z}$ の全高さ1の点で位数零です。[局所UFDでの因子と素元の指数](#lem-cyc2-local-ufd)よりこの比はその局所環の単元です。比と逆数が全点で正則なので重なり上の正則単元となり、Cartier因子の貼り合わせ条件を満たします。[Cartier因子の余次元1サイクル](#prop-cyc2-cartier-cycle)による像は $D$ です。これで全射性が示されました。

単射性では $c((U_i,f_i))=0$ とします。各 $z\in U_i$ について $\mathcal O_{X,z}$ の全高さ1で $f_i$ の位数は零です。[局所UFDでの因子と素元の指数](#lem-cyc2-local-ufd)により $f_i$ はその局所環で単元となります。各 $U_i$ 上で正則単元なので局所方程式を $1$ に置き換えられ、因子は零です。主因子の対応は[先の命題](#prop-cyc2-cartier-cycle)で示した通りです。
<!-- proof-end -->

<a id="thm-cyc2-chow-pic"></a>

<!-- formal-statement-start -->
> **定理（滑らかな整多様体の余次元1Chow群とPicard群）**
> $X$ を体 $k=\mathbb C$ 上の滑らかな有限型整多様体で $\dim X\ge1$ とする。線束の有理切断の因子の類を取る写像は同型
$$
\operatorname{Pic}(X)\simeq CH^1(X)
$$
> を与える。逆写像はWeil因子 $D$ をCartier因子として読んで $[\mathcal O_X(D)]$ に送る。
<!-- formal-statement-end -->

### 証明の見取り図

滑らかさから局所UFD性を得て、Cartier因子群とWeil因子群を同一視します。主因子を割る操作は両側で一致します。

<!-- proof-start -->
### 証明

上記二つの引用結果を $X$ の各点の局所環に順に適用すると局所階乗性が得られます。[Cartier因子とWeil因子の同型](#thm-cyc2-cartier-weil)で主因子の部分群も対応するので、商を取って
$$
\operatorname{CaDiv}(X)/\operatorname{Prin}(X)
\simeq Z^1(X)/\operatorname{div}_X(K^\times).
$$
左辺は[Cartier因子類と可逆層の同型類](../../AG/AG2-07/index.md#thm-ag2-07-cartier-picard)により $\operatorname{Pic}(X)$、右辺は[余次元1のChow群の因子表示](#prop-cyc2-chow-divisor)により $CH^1(X)$ です。局所基底から選ぶ非零有理切断を変更すると主因子だけ変わることは第2節で確認したので、写像は選択に依存しません。逆写像も主因子を加えて線束の同型類が変わらないため定義できます。
<!-- proof-end -->

滑らかさは十分条件であり、同型に必要な最小条件と主張しているのではありません。上の証明は局所階乗性だけでも通用します。

## 4. 射影直線で両側を同時に計算する

[射影空間の標準アフィンチャート](../../AG/AG2-01/index.md#def-ag2-01-standard-charts)に従い、$\mathbb P^1$ の斉次座標を $[S:T]$ とします。$U_S=\{S\ne0\}$、$U_T=\{T\ne0\}$ での座標とその関係は

$$
t=T/S,\qquad z=S/T,\qquad tz=1\quad\text{（重なり上）}
$$

です。二つの因子の差が主因子なら線形同値と呼びます。$P_a=[1:a]$、$P_\infty=[0:1]$ とします。

[前講の直線のChow群](../CYC1/index.md#thm-cyc1-line-chow)から $CH^1(\mathbb P^1)=CH_0(\mathbb P^1)\simeq\mathbb Z$ です。例えば
$$
D=2[P_1]-[P_0]+2[P_\infty].
$$
$f=(t-1)^2/t$ は有限点で位数 $2,-1$、無限遠では $t=1/z$ を代入すると

$$
f=\frac{(1/z-1)^2}{1/z}=\frac{(1-z)^2}{z}.
$$

$z=0$ で分子は単元なので、[局所UFDでの因子と素元の指数](#lem-cyc2-local-ufd)から位数は $-1$ です。従って
$$
D-\operatorname{div}(f)=3[P_\infty].
$$
$3[P_\infty]$ は $S\ne0$ 上で局所方程式 $1$、$T\ne0$ 上で $z^3$ です。重なりで比は $t^3$ となり正則単元です。

付随層の基底も $e_T=t^3e_S$ を満たします。[射影空間のO(d)](../../AG/AG2-06/index.md#def-ag2-06-twisting-sheaf)と照合して $\mathcal O(D)\simeq\mathcal O(3)$ と分かります。

## 5. 特異曲面で失敗する理由

[AG2-07](../../AG/AG2-07/index.md)の二次円錐の例では、被約な曲線のイデアルが原点で一元生成できない障害を見ました。ここではさらに、極を許す局所方程式を使っても、係数1のWeil因子に対応するCartier因子が存在しないことを示します。

$R=k[u,v,w]/(uw-v^2)$、$X=\operatorname{Spec}R$、$O=(0,0,0)$ とし、$L=V(u,v)$ とします。

$R$ を $k[s,t]$ の部分環 $k[s^2,st,t^2]$ と同一視します。実際、$u=s^2,v=st,w=t^2$ と代入すると関係式が成立します。

$v^2=uw$ で整理した単項式 $u^a w^b$ と $u^a v w^b$ は互いに異なる単項式 $s^{2a}t^{2b}$ と $s^{2a+1}t^{2b+1}$ に写るため、他の関係式はなく単射です。従って $R$ は整域です。

整域が正規であるとは、その分数体の中の[整元](../../AG/AG1-06/index.md#def-ag1-06-integral-element)が全て元の環に属することです。つまり $q$ が元の環の係数 $a_i$ に対して
$$
q^m+a_{m-1}q^{m-1}+\cdots+a_0=0,\qquad m\ge1
$$
を満たせば $q$ は元の環に属します。

この例の $R$ は正規です。$R$ は $(s,t)\mapsto(-s,-t)$ で不変な多項式の環です。なぜなら不変な単項式は全次数が偶数で、両指数が偶数または両方奇数の場合に限られるからです。

$q\in\operatorname{Frac}(R)$ が $R$ 上整なら、同じ整方程式を $k[s,t]$ 上で満たします。

[一意分解整域上の多項式環](../../RNG/RNG4/index.md#thm-rng4-ufd-polynomial)により $k[s,t]$ はUFDです。$q=a/b$ を共通の素元を持たない分数に直し、整方程式に $b^m$ を掛けると

$$
a^m=-b(c_{m-1}a^{m-1}+\cdots+c_0 b^{m-1})
$$

となります（$c_i\in k[s,t]$）。$b$ に素元があればそれは $a^m$、従って $a$ を割り、既約な分数表示に矛盾します。$b$ は単元なので $k[s,t]$ は正規です。

従って $q\in k[s,t]$ です。また分数表示が不変なので $q$ は不変多項式、ゆえに $q\in R$ です。

[正則局所環と埋め込み次元](../../AG/AG2-11/index.md#def-ag2-11-regular-local)の条件を調べるため、原点の剰余体上の次元とKrull次元を別々に計算します。極大イデアルを $\mathfrak m=(u,v,w)$ とします。

定義関係 $uw-v^2$ は次数2なので、$u,v,w$ の一次結合が $\mathfrak m^2$ に入るのは全係数が零の場合だけです。局所化後も分母は原点で非零の定数項を持つので、この一次の独立性は保たれます。従って $\mathfrak m A/\mathfrak m^2 A$ の剰余体上の次元は3です（ここで $A=R_{\mathfrak m}$）。

一方、$u,w$ は代数的独立で $v$ はその上代数的なので[次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg)により $\dim R=2$ です。素イデアル鎖

$$
(0)\subsetneq(u,v)\subsetneq\mathfrak m
$$

が原点の局所環にも残るので、$\dim A=2$ です。埋め込み次元3とKrull次元2が一致しないため、原点の局所環は正則でなく、従って滑らかではありません。

<a id="prop-cyc2-cone-obstruction"></a>

<!-- formal-statement-start -->
> **命題（二次円錐の非CartierなWeil因子）**
> $k=\mathbb C$ とし、二次円錐とその上の直線を
$$
X=\operatorname{Spec}(k[u,v,w]/(uw-v^2)),\qquad L=V(u,v)
$$
> とする。Weil因子 $[L]$ は原点の近傍でCartier因子のサイクルとして表せない。一方、
$$
2[L]=\operatorname{div}_X(u)
$$
> が成り立つ。特に $\operatorname{Pic}(X)\to CH^1(X)$ は全射でなく、$[L]$ のChow類は位数2の元である。
<!-- formal-statement-end -->

### 証明の見取り図

$L$ の生成点では $w$ が単元なので $u=v^2/w$ となり、$u$ は二重に消えます。

もし $[L]$ が一つの有理関数 $f$ で表せれば $f^2/u$ は全余次元1で位数零になります。正規性からそれは原点でも単元となり、$f^2$ と $u$ の消え方に矛盾が生じます。

<!-- proof-start -->
### 証明

$R/(u,v)=k[w]$ なので $L$ は次元1の整閉部分スキームです。$u=0$ なら $v^2=0$ となり、$u$ が消える余次元1の成分は $L$ のみです。

生成点 $(u,v)$ の局所環では $w$ は単元であり、$w$ を逆にした環は $k[w,w^{-1},v]$ です。この環を $(v)$ で局所化すると極大イデアルは $v$ で生成されます。

$u=v^2/w$ より位数は2、従って
$$
\operatorname{div}_X(u)=2[L].
$$

以下では正規Noether整域 $A$ はその分数体の中で全高さ1の局所環の共通部分に一致し、これらの高さ1局所環は離散付値環（非零分数が局所パラメータの整数冪と単元の積に一意分解される環）であるという結果を使います。[Stacks Project, Lemma 15.24.18, Tag 0AVB](https://stacks.math.columbia.edu/tag/0AVB) を $M=A$ に適用します。$A$ は自身の上で自由階数1なので、二重双対への自然写像が同型（反射的）という同補題の条件を満たします。その証明で用いる正規性の高さ1での性質により各高さ1局所環は離散付値環です。

特に全高さ1で位数零の分数 $b$ は $b$ と $1/b$ が各局所環に入るため $A^\times$ に属します。

$A=R_{\mathfrak m}$ とします。$R$ が正規であることは上で確認しました。局所化も正規です。実際、局所化環上の整方程式 $q^m+\sum_{i=0}^{m-1}c_iq^i=0$ の係数 $c_i\in A$ の共通分母を $d\notin\mathfrak m$ と取ります。すると

$$
(dq)^m+\sum_{i=0}^{m-1}(d^{m-i}c_i)(dq)^i=0
$$

で、$m-i\ge1$ のため全係数 $d^{m-i}c_i$ は $R$ に属します。$R$ の正規性により $dq\in R$、従って $q\in A$ です。

仮に原点を含む開集合上のCartier因子の局所方程式 $f$ が $[L]$ を与えるとします。$A$ の高さ1の点は原点を含む曲線の生成点に対応し、どれもその開集合に入ります。

各点で[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity)を使うと、$f^2/u$ の位数は $L$ で $2\cdot1-2=0$、他の点でも $0$ です。従って $a=f^2/u\in A^\times$ です。

$f$ は $T^2-au=0$ を満たすので正規性から $f\in A$ です。従って

$$
f^2=au\in\mathfrak m A
$$

なので $f\in\mathfrak m A$、ゆえに $f^2\in\mathfrak m^2 A$ です。

しかし $a$ は単元で、$u\notin\mathfrak m^2 A$（定義関係は次数2であり一次の関係はない）なので $au\notin\mathfrak m^2 A$ です。矛盾です。

もしChow類 $[L]$ が線束の像なら、[余次元1のChow群の因子表示](#prop-cyc2-chow-divisor)により、あるCartier因子 $D$ と $h\in K^\times$ が存在して
$$
[L]-c(D)=\operatorname{div}_X(h).
$$
よって $c(D+(h))=[L]$ となり、先ほどの矛盾に帰着します。特に零は自明な線束の像なので $[L]$ のChow類は非零です。$2[L]$ は主因子であるため、その類の位数は正確に2です。
<!-- proof-end -->

この例では正規性があっても局所階乗性が失われると全射性が壊れます。曲線の場所を整数で記録できることと、その曲線を係数1の局所方程式で表せることは別です。

## 6. 演習

以下では $k=\mathbb C$ とします。

### A1. 曲面の主因子

$\mathbb A^2$ 上の $f=x^3/y^2$ の因子とChow類を求めよ。

- Level: A
- ID: CYC2-A1

<!-- solution-start -->
### 詳細解答

$(x)$ の局所環で $y$ は単元、$(y)$ の局所環で $x$ は単元です。各生成点の局所環は第3節で確認した局所階乗性によりUFDです。[局所UFDでの因子と素元の指数](#lem-cyc2-local-ufd)よりそれぞれ位数 $3,-2$、他では零です。
$$
\operatorname{div}(f)=3[V(x)]-2[V(y)].
$$
[余次元1のChow群の因子表示](#prop-cyc2-chow-divisor)で主因子を割るので類は零です。
<!-- solution-end -->

### A2. 遷移関数の向き

$\mathbb P^1$ 上の $-2[P_\infty]$ を局所方程式で表し、付随層の基底変換を書け。

- Level: A
- ID: CYC2-A2

<!-- solution-start -->
### 詳細解答

$U_S$ 上では $1$、$U_T$ 上では $z^{-2}$ を選びます。重なりで $z$ は正則単元なので比 $z^2$ も単元です。

[因子に付随する可逆層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle)の局所基底とその変換は

$$
e_S=1,\qquad e_T=z^2=t^{-2}e_S.
$$

[射影空間のO(d)](../../AG/AG2-06/index.md#def-ag2-06-twisting-sheaf)の遷移関数と一致し $\mathcal O(-2)$ です。
<!-- solution-end -->

### A3. 局所分解

$A=k[x,y]_{(x,y)}$ で $f=x^2(1+y)/(x+y)^3$ の全高さ1の位数を求めよ。

- Level: A
- ID: CYC2-A3

<!-- solution-start -->
### 詳細解答

$1+y$ は原点で値1なので単元です。また商環

$$
k[x,y]/(x)=k[y],\qquad k[x,y]/(x+y)\simeq k[y]
$$

は整域です。[素元と素主イデアル](../../RNG/RNG3/index.md#prop-rng3-prime-element-ideal)より $x$ と $x+y$ は素元で、原点で局所化した後もそれぞれの商は $k[y]_{(y)}$ なので素元です。

同伴なら $(x)$ で $x+y$ の像が零になるはずですが、その像は $y\ne0$ です。[局所UFDでの因子と素元の指数](#lem-cyc2-local-ufd)から $(x)$ で2、$(x+y)$ で $-3$、それ以外で零です。
<!-- solution-end -->

### A4. 円錐上の別の曲線

第5節の円錐で $M=V(v,w)$ とする。$w$ と $v$ の因子を求めよ。

- Level: A
- ID: CYC2-A4

<!-- solution-start -->
### 詳細解答

$M$ の生成点では $u$ は単元なので

$$
R[u^{-1}]=k[u,u^{-1},v],\qquad w=v^2/u
$$

です。この環の $(v)$ での局所環では $v$ の位数は1、従って $w$ の位数は2です。$w=0$ の台は $M$ のみなので

$$
\operatorname{div}(w)=2[M].
$$

$v=0$ では $uw=0$ となり成分は $L,M$ の二つです。[二次円錐の非CartierなWeil因子](#prop-cyc2-cone-obstruction)の証明で $L$ の生成点の極大イデアルが $v$ で生成されることを確認したので、そこでも $v$ の位数は1です。従って

$$
\operatorname{div}(v)=[L]+[M].
$$
<!-- solution-end -->

### B1. アフィン平面の二つの群

任意のWeil因子が $\mathbb A^2$ で主因子となることを示し、$CH^1$ と $\operatorname{Pic}$ を計算せよ。

- Level: B
- ID: CYC2-B1

<!-- solution-start -->
### 詳細解答

[一意分解整域上の多項式環](../../RNG/RNG4/index.md#thm-rng4-ufd-polynomial)を二度適用すると $k[x,y]$ はUFDです。高さ1の素イデアル $\mathfrak p$ は非零元の素元分解からある素元 $p$ を含みます。高さ1なので $(0)\subsetneq(p)\subseteq\mathfrak p$ の最後は等号です。

従って任意の因子は $\sum_i n_i[V(p_i)]$ と書けます。ここで

$$
f=\prod_i p_i^{n_i}
$$

を取れば、各生成点で該当する $p_i$ のみが非単元となり、[局所UFDでの因子と素元の指数](#lem-cyc2-local-ufd)から位数は $n_i$ です。他の生成点では全て単元です。

よって任意の因子は $\operatorname{div}(f)$ であり、[余次元1のChow群の因子表示](#prop-cyc2-chow-divisor)から $CH^1(\mathbb A^2)=0$ です。

各局所環もUFDなので[Cartier因子とWeil因子の同型](#thm-cyc2-cartier-weil)と[Cartier因子類と可逆層](../../AG/AG2-07/index.md#thm-ag2-07-cartier-picard)により $\operatorname{Pic}(\mathbb A^2)=0$ です。
<!-- solution-end -->

### B2. 線形同値と局所基底

$D=3[P_2]-2[P_1]-2[P_\infty]$ を $d[P_\infty]$ と線形同値にする有理関数を求め、$\mathcal O(D)$ を同定せよ。

- Level: B
- ID: CYC2-B2

<!-- solution-start -->
### 詳細解答

$f=(t-2)^3/(t-1)^2$ は有限点で位数 $3,-2$、他の有限点では零です。無限遠では
$$
f=z^{-1}\frac{(1-2z)^3}{(1-z)^2}
$$
なので位数は $-1$ です。従って $D-\operatorname{div}(f)=-[P_\infty]$ です。[Cartier因子類と可逆層](../../AG/AG2-07/index.md#thm-ag2-07-cartier-picard)によって $\mathcal O(D)\simeq\mathcal O(-[P_\infty])$ です。

局所方程式 $1,z^{-1}$ の[付随層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle)の基底は $1,z$ であり $e_T=t^{-1}e_S$ なので、[射影空間のO(d)](../../AG/AG2-06/index.md#def-ag2-06-twisting-sheaf)により $\mathcal O(-1)$ となります。
<!-- solution-end -->

### B3. 円錐での主因子の関係

A4 と第5節の計算から、$[M]-[L]$ が主因子となる関数を求め、両曲線のChow類が等しいことを示せ。非零であるかも判定せよ。

- Level: B
- ID: CYC2-B3

<!-- solution-start -->
### 詳細解答

$v/u$ を取ります。[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity)より
$$
\operatorname{div}(v/u)=([L]+[M])-2[L]=[M]-[L].
$$
[余次元1のChow群の因子表示](#prop-cyc2-chow-divisor)により差は零類なので、類は等しいです。[二次円錐の非CartierなWeil因子](#prop-cyc2-cone-obstruction)で $[L]$ の類は非零と示したので、$[M]$ も非零で、両方とも位数2です。
<!-- solution-end -->

### C1. 線束の有理切断を変えても類が変わらない理由

$\mathbb P^1$ 上で局所基底 $e_T=t^2e_S$ を持つ線束を考える。非零有理切断 $s=e_S$ と $s'=t(t-1)s$ の局所係数を二つのチャートで求め、それぞれの因子とChow類を比較せよ。

- Level: C
- ID: CYC2-C1

<!-- solution-start -->
### 詳細解答

$s$ の $U_S$ 上の係数は1です。$U_T$ では $s=t^{-2}e_T=z^2e_T$ なので係数は $z^2$ です。比 $1/z^2=t^2$ は重なりで単元となり、Cartier因子を与えます。

[Cartier因子の余次元1サイクル](#prop-cyc2-cartier-cycle)を適用すると、無限遠で $z^2$ の位数は2、有限点では係数1の位数は零なので、対応するWeil因子は $2[P_\infty]$ です。

$s'$ の $U_S$ 上の係数は $t(t-1)$、$U_T$ 上では
$$
t(t-1)z^2=(1/z)(1/z-1)z^2=1-z
$$
です。有限点 $t=0,1$ でそれぞれ一次零点を持ち、無限遠 $z=0$ では単元です。従って因子は $[P_0]+[P_1]$ です。二つの因子の差は
$$
[P_0]+[P_1]-2[P_\infty]=\operatorname{div}(t(t-1)).
$$
[余次元1のChow群の因子表示](#prop-cyc2-chow-divisor)により差の類は零です。[射影直線のChow群](../CYC1/index.md#thm-cyc1-line-chow)により両方とも次数2の類で、[Chow群とPicard群の同型](#thm-cyc2-chow-pic)の逆写像では同じ $\mathcal O(2)$ に対応します。切断そのものの零・極は異なっても線束の類は変わりません。
<!-- solution-end -->

## 7. 次講への接続

余次元1では、局所方程式の貼り合わせとサイクルの有理同値が局所階乗性のもとで一致します。次は射によってサイクルを移す操作を作ります。像の次元や関数体の拡大次数が係数をどう変えるか、平坦な引戻しが重複度をどう保存するかを調べます。

参考：William Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, §§1.1–1.3, Chapter 2（Cartier因子と線束による交叉への接続）。一般次元での正則局所環のUFD性等の引用箇所は本文に明記しました。
