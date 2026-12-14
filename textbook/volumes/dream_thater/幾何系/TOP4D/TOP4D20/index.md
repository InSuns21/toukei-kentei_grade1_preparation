# TOP4D20 E8多様体・滑らかさの障害・高次元の手術との比較

[位相的4次元Poincaré定理](../TOP4D19/index.md#thm-top4d19-topological-poincare)では交叉形式が零の場合を扱いました。今回は正の階数を持つ形式から多様体を実現し、その上に滑らかな構造を入れられるか調べます。位相的な存在、滑らかな構造の存在、指定された滑らかな構造の一意性という三つの問いを区別するのが目標です。

## 1. E8形式から多様体を作る

以下、$E_8$ は[正定値E8形式](../TOP4D2/index.md#def-top4d2-e8) とし、$H$ は[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) とします。以下では、形式の名前をその指定された基底での行列にも用います。

[整数対称双線形形式](../TOP4D2/index.md#def-top4d2-integral-form)の行列表示を用います。整数基底における形式 $Q$ の行列を $P$ とすると、整数座標列 $x,y$ に対して（上付き $\mathsf T$ は転置）

$$
Q(x,y)=x^{\mathsf T}Py
$$

です。単模性は $\det P=\pm1$、[偶性](../TOP4D2/index.md#def-top4d2-parity)は全ての整数座標 $x$ について $Q(x,x)\in2\mathbb Z$ となることを意味します。

二つの形式 $Q_1,Q_2$ の直和 $Q_1\oplus Q_2$ は、異なる成分の間の交叉を零とした形式です。各成分の整数基底を並べると行列はブロック対角になり、それぞれの対角ブロックを $P_1,P_2$ と書きます。従って

$$
(Q_1\oplus Q_2)((x,y),(x,y))
=x^{\mathsf T}P_1x+y^{\mathsf T}P_2y.
$$

この式から偶性を調べ、行列式の積から単模性を調べます。正定値性は実数へ係数を拡張したときの全ての非零ベクトルの自己交叉が正となる条件です。[符号数](../TOP4D1/index.md#def-top4d1-signature) $\sigma$ は正方向数から負方向数を引いた値です。[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties)によれば $E_8$ は階数8、行列式1、正方向8、負方向0です。

この形式を持つ閉向き付き単連結位相4多様体を E8多様体と呼びます。名前を付けるだけでは存在は保証されないので、実現条件を検査します。[Kirby–Siebenmann不変量](../TOP4D3/index.md#def-top4d3-ks)（KS）を $\operatorname{ks}(M)$ と書きます。これは安定な位相的接束の区分線形（PL）構造への縮小障害を二元係数の基本類で評価した量で、値は $\mathbb Z/2$ の元です。滑らかな構造が存在すればKSは零になります。以下 $k$ は実現するKSの指定値であり、$\bmod 2$ は整数の2を法とする剰余を表します。

<a id="prop-top4d20-e8-manifold"></a>

<!-- formal-statement-start -->
> **命題（E8多様体の存在と非平滑化可能性）**
>
> 正定値の $E_8$ を整数交叉形式に持つ閉向き付き単連結位相4多様体が存在し、向き保存同相を除いて一意である。この多様体は滑らかな構造を持たない。
<!-- formal-statement-end -->

### 証明の見取り図

偶単模形式の実現には[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)に従い、符号数で決まるKSを指定します。今回はその値が1なので滑らかな構造の存在に必要な条件が破れます。

<!-- proof-start -->
### 証明

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties)から $E_8$ は偶単模で $\sigma(E_8)=8$ です。[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)に $Q=E_8$ を入力すると、許される値は

$$
k=\frac{\sigma(E_8)}8\bmod 2=1
$$

だけです。従ってその値を持つ閉向き付き単連結位相4多様体 $M$ が存在します。同じ形式を持つ別の閉向き付き単連結位相4多様体 $N$ も $k=1$ です。両者の第二ホモロジーと $\mathbb Z^8$ の間には交叉形式を保つ整数群同型がそれぞれ存在します。一方の同型と他方の逆同型を合成して $H_2(M;\mathbb Z)\to H_2(N;\mathbb Z)$ の等長を得ます。両者は閉・向き付き・単連結でKSも一致するため、[Freedmanの分類定理](../TOP4D18/index.md#thm-top4d18-freedman-classification)を適用すると向き保存同相が存在します。

仮に $M$ に滑らかな構造があれば、それが与える安定接束のPL（区分線形）構造によって[Kirby–Siebenmann不変量](../TOP4D3/index.md#def-top4d3-ks)は0となります。しかし実現条件から1と計算したので矛盾です。
<!-- proof-end -->

E8多様体の構成は整数格子を出発点とします。[Freedmanの存在定理](../TOP4D17/index.md#thm-top4d17-freedman-existence)の構成の見取り図では、絡み行列が $E_8$ の2ハンドル体を作り、[絡み行列による境界の第1ホモロジー群](../TOP4D6/index.md#thm-top4d6-boundary-cokernel)により境界の第1ホモロジーは $\mathbb Z^8/E_8\mathbb Z^8=0$ となります。行列式1なので逆行列も整数行列であり、像が $\mathbb Z^8$ 全体になるからです。その整数ホモロジー3球面を可縮位相多様体で充填しました。充填が滑らかであることは要求していません。

## 2. KSとRokhlinの符号数条件

閉向き付き滑らかな4多様体では、接束の向きとRiemann計量に適合する正規直交標構の構造群 $\operatorname{SO}(4)$ を二重被覆 $\operatorname{Spin}(4)$ へ持ち上げられる場合にスピン構造が存在します。単連結の場合、[スピン条件と偶形式](../TOP4D3/index.md#thm-top4d3-spin-even)が、この条件を交叉形式の偶性と結び付けます。

[位相スピン4多様体のKSと符号数](../TOP4D3/index.md#thm-top4d3-ks-signature)では、閉向き付きの位相スピン4多様体に対して

$$
\operatorname{ks}(M)=\frac{\sigma(M)}8\bmod2
$$

が成立します。滑らかなスピン4多様体ならKSは0なので、符号数は16の倍数になります。これは閉滑らかスピン4多様体に対するRokhlinの定理の結論です（TOP4D6の[スピン充填の符号数合同式](../TOP4D6/index.md#thm-top4d6-spin-filling-congruence)でも使う条件）。ここでは位相版合同式から結論を読み取っており、Rokhlinの原証明を再構成するわけではありません。

E8多様体について滑らかな構造があると仮定すると、[スピン条件と偶形式](../TOP4D3/index.md#thm-top4d3-spin-even)の仮定（閉、向き付き、単連結、滑らか）が揃い、偶形式なのでスピンです。すると $8$ が16の倍数であることを要求され、矛盾します。KSによる判定と符号数による判定が一致する理由は、位相スピンの合同式そのものにあります。

ただし符号数16の形式ではこの判定だけでは滑らかな構造を排除できません。

## 3. KSが消えても滑らかにできない例

そこで、実数上で全ての非零ベクトルの自己交叉が正、または全て負となる定値形式に対する別の制約を用います。[Donaldsonの対角化定理](../TOP4D17/index.md#thm-top4d17-donaldson-diagonalization)では、閉向き付き単連結滑らかな4多様体の定値整数交叉形式は、整数基底で単位行列またはその負になります。

<a id="prop-top4d20-even-definite"></a>

<!-- formal-statement-start -->
> **命題（正の階数の偶定値形式による障害）**
>
> 閉向き付き単連結位相4多様体 $M$ の整数交叉形式が正の階数を持ち、偶かつ定値であるとする。このとき $M$ は滑らかな構造を持たない。KSの値が0の場合にもこの結論が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

[偶形式](../TOP4D2/index.md#def-top4d2-parity)では全ての整数ベクトルの自己交叉が偶数ですが、単位行列の基底ベクトルは自己交叉が1です。[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence)により整数基底を取り替えてもこの差は消えません。

<!-- proof-start -->
### 証明

階数を $n>0$ とし、滑らかな構造の存在を仮定します。閉、向き付き、単連結、滑らか、定値という仮定が揃うので[Donaldsonの対角化定理](../TOP4D17/index.md#thm-top4d17-donaldson-diagonalization)が適用できます。ある整数基底で交叉行列は $I_n$ または $-I_n$ です。ここで $I_n$ は $n$ 次単位行列です。

$n>0$ なので第一基底ベクトル $e_1$ が存在し、

$$
e_1^{\mathsf T}(\pm I_n)e_1=\pm1
$$

となります。一方、[整数形式の偶奇](../TOP4D2/index.md#def-top4d2-parity)の定義では全ての整数ベクトルの自己交叉が偶数です。[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence)によって整数基底変更はこの性質を保存するため矛盾です。
<!-- proof-end -->

具体例は $E_8\oplus E_8$ です。[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties)を二つのブロックに適用します。第1節の直和の表示から行列式は $1\cdot1=1$、階数は16です。整数座標 $x,y\in\mathbb Z^8$ について

$$
x^{\mathsf T}E_8x+y^{\mathsf T}E_8y\in2\mathbb Z.
$$

零でない実ベクトル $(x,y)\in\mathbb R^{16}$ では少なくとも一成分が非零なので同じ和は正です。従って偶かつ正定値であり、正方向16、負方向0なので符号数16です。

[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)により

$$
\operatorname{ks}(M)=16/8\bmod2=0
$$

の位相多様体が存在します。それでも[偶定値形式による障害](#prop-top4d20-even-definite)によって滑らかな構造は存在しません。KSが零という必要条件が十分でないことを示す例です。

## 4. 滑らかなK3曲面との比較

K3曲面は[既習の複素曲面の一種](../../CYG/CYG1-05/index.md#def-cyg1-05-k3)で、実次元4、コンパクト、単連結であり、複素座標から滑らかな構造を持ちます。複素向きにおける整数交叉形式は TOP4D3 第4.3節で使用した次の形式です。格子の同定はそこで引用した[2サイクル基底の構成](https://arxiv.org/abs/1708.05967)を入力とします。

$$
Q_{K3}=(-E_8)^{\oplus2}\oplus H^{\oplus3}.
$$

この式で上付きの $\oplus r$ は同じ形式の $r$ 個の直和を表します。$b_2^+,b_2^-$ は実数へ拡張した交叉形式の正・負方向数であり、非退化なのでその和は第二Betti数 $b_2$ です。負のE8形式の各成分は負方向8個、双曲形式は正負各1個を持つので、全体の正負方向数は

$$
b_2^+=0+3=3,\qquad b_2^-=2\cdot8+3=19.
$$

従って第二Betti数（第二ホモロジーの階数）と符号数は

$$
b_2=3+19=22,\qquad \sigma=3-19=-16.
$$

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties)と[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic)から、行列式は $1^2(-1)^3=-1$ なので単模です。各ブロックの自己交叉が偶数なので全体も偶形式です。[閉向き付き4次元多様体のEuler標数](../TOP4D1/index.md#prop-top4d1-euler-duality)で単連結性から $b_1=0$ を入れれば $\chi=2+22=24$ です。

[スピン条件と偶形式](../TOP4D3/index.md#thm-top4d3-spin-even)により、閉向き付き単連結滑らかなK3は偶形式なのでスピンです。従って[位相スピン4多様体のKSと符号数](../TOP4D3/index.md#thm-top4d3-ks-signature)を適用でき、$-16/8=-2$ を2で割った剰余が0です。正方向も負方向もある不定値形式なので[Donaldsonの対角化定理](../TOP4D17/index.md#thm-top4d17-donaldson-diagonalization)の定値という仮定には入りません。

| 交叉形式 | 正・負方向数 | 符号数 | KS | 滑らかな実現 |
|---|---:|---:|---:|---|
| $E_8$ | 8, 0 | 8 | 1 | 不可能 |
| $E_8\oplus E_8$ | 16, 0 | 16 | 0 | 不可能 |
| $H$ | 1, 1 | 0 | 0 | $S^2\times S^2$ |
| $(-E_8)^{\oplus2}\oplus H^{\oplus3}$ | 3, 19 | -16 | 0 | K3 |

不定値であること自体は滑らかな実現の十分条件ではありません。K3の場合は複素曲面という実際の滑らかな実現があるから存在を結論できます。さらに閉向き付き単連結位相4多様体で、K3と等長な交叉形式を持ちKSが等しいものは、[Freedmanの分類定理](../TOP4D18/index.md#thm-top4d18-freedman-classification)によりK3と向き保存同相になります。ただし、滑らかな構造同士の微分同相までは分類していません。

## 5. なぜ高次元の手術をそのまま使えないか

[4次元の球面手術](../TOP4D16/index.md#def-top4d16-sphere-surgery)では標構付き2球面の近傍 $S^2\times D^2$ を取り除き、同じ境界を持つ $D^3\times S^1$ を貼ります。手術のためには自己交叉数が零という代数条件だけでなく、埋込みと積法近傍が必要でした。

例えば正定値 $E_8$ 上では零でない整数類 $x$ に対して $Q(x,x)>0$ です。従って自己交叉零の非零類を選べません。ここでの障害は幾何的操作以前に、消したい中間次元の類を選ぶ代数段階で生じています。

一方、自己交叉零の候補がある場合にも、4次元では幾何的障害が残ります。符号が逆の交点を結ぶ [Whitney 円](../TOP4D8/index.md#def-top4d8-whitney-circle)を境界とする Whitney 円板は2次元です。[次元による交叉の障害](../TOP4D8/index.md#prop-top4d8-dimension-obstruction)を使って比較します。円板の内部と別の2次元の面が横断的に交わるとき、交わりの期待次元は周囲の次元を $d$ として

$$
2+2-d=4-d
$$

です。$d=4$ なら0で、孤立交点が残り得ます。$d\ge5$ なら負であり、横断性を実現できる設定ではそのような交点は生じません。これは次元計算による比較であって、Whitney 円板の存在・標構・基本群の条件を全て証明したものではありません。

4次元位相理論では[円板埋込み定理](../TOP4D13/index.md#thm-top4d13-disk-embedding)が、good group と双対などの条件のもとでこの障害に対処します。滑らかな円板への置き換えを保証する定理ではありません。

[h-cobordism と入口捩率](../../CBO/CBO10/index.md#def-cbo10-h-cobordism-torsion)を復習します。h-cobordism は両端から全体への包含がホモトピー同値であるコボルディズムであり、Whitehead捩率はその包含が単純ホモトピー同値であるかを測る量です。[自明群のWhitehead群の消滅](../../CBO/CBO10/index.md#prop-cbo10-wh-trivial)により単連結なら捩率は零になりますが、滑らかな高次元定理の次元仮定が消えるわけではありません。

| 定理 | 多様体の次元 | 必要な入力 | 結論 |
|---|---|---|---|
| [高次元の滑らかな s-cobordism 定理](../../CBO/CBO10/index.md#thm-cbo10-s-cobordism) | コボルディズム6以上 | h-cobordism、入口のWhitehead捩率0 | 滑らかな積 |
| [5次元位相 s-cobordism 定理](../TOP4D16/index.md#thm-top4d16-top-s-cobordism) | コボルディズム5 | 位相h-cobordism、good group、入口の捩率0 | 位相的な積 |
| [位相的4次元Poincaré定理](../TOP4D19/index.md#thm-top4d19-topological-poincare) | 閉多様体4 | ホモトピー4球面 | 標準球面と同相 |

## 6. 演習

<a id="ex-top4d20-a1"></a>

### TOP4D20-A1 向きを逆にしたE8多様体

- Level: A

$-E_8$ を交叉形式に持つ閉向き付き単連結位相4多様体の実現可能性、KS、滑らかな構造の有無を調べよ。

<!-- solution-start -->
**詳細解答**

[E8の性質](../TOP4D2/index.md#prop-top4d2-e8-properties)から符号反転で全8方向が負になり、符号数は $-8$ です。行列式は $(-1)^8\cdot1=1$、自己交叉は偶数の負なので偶です。[実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)により $k=-8/8=-1\equiv1\pmod2$ の実現が存在します。[Kirby–Siebenmann不変量](../TOP4D3/index.md#def-top4d3-ks)が非零なので滑らかな構造はありません。
<!-- solution-end -->

<a id="ex-top4d20-a2"></a>

### TOP4D20-A2 単位行列と偶奇

- Level: A

正整数 $n$ に対して $I_n$ が偶形式でないことを示し、整数基底変更で偶形式にできない理由を述べよ。

<!-- solution-start -->
**詳細解答**

第一標準基底ベクトル $e_1$ の自己交叉は $e_1^{\mathsf T}I_ne_1=1$ です。[偶奇の定義](../TOP4D2/index.md#def-top4d2-parity)から奇形式です。行列成分が整数で $\det T=\pm1$ を満たす $T$ による[整数合同](../TOP4D2/index.md#prop-top4d2-congruence) $P'=T^{\mathsf T}I_nT$ では $x=T^{-1}e_1$ が整数ベクトルであり、

$$
x^{\mathsf T}P'x=(Tx)^{\mathsf T}I_n(Tx)=1.
$$

従って任意の整数基底でも奇形式です。
<!-- solution-end -->

<a id="ex-top4d20-a3"></a>

### TOP4D20-A3 K3の向き反転

- Level: A

複素向きのK3の交叉形式を $(-E_8)^{\oplus2}\oplus H^{\oplus3}$ とする。逆向きの正負方向数、符号数、Euler標数、KSを求めよ。

<!-- solution-start -->
**詳細解答**

[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity)に続く向き反転の計算により、基本類が負になるため交叉形式は符号反転します。$E_8$ が2個で正方向16、各 $-H$ は正負各1なので全体は正19、負3です。従って符号数は $19-3=16$、第二Betti数は22です。単連結なので[閉向き付き4次元多様体のEuler標数](../TOP4D1/index.md#prop-top4d1-euler-duality)から $2+22=24$ です。向きを反転しても閉・単連結・滑らかで、各ブロックが偶形式なので[スピン条件と偶形式](../TOP4D3/index.md#thm-top4d3-spin-even)と[KSと符号数](../TOP4D3/index.md#thm-top4d3-ks-signature)によりKSは $16/8\bmod2=0$ です。
<!-- solution-end -->

<a id="ex-top4d20-a4"></a>

### TOP4D20-A4 次元の比較

- Level: A

周囲の滑らかな多様体が次元4、5、6の場合に、横断的な二つの2次元面の交わりの期待次元を計算せよ。この計算だけで標構付きWhitney円板の存在を示せるか。

<!-- solution-start -->
**詳細解答**

[次元による交叉の障害](../TOP4D8/index.md#prop-top4d8-dimension-obstruction)の計算です。交点における二つの接平面を $U,V$ とすると、横断性は $U+V$ が周囲の接空間全体となることです。従って

$$
\dim(U\cap V)=\dim U+\dim V-\dim(U+V)=2+2-d.
$$

$d=4,5,6$ の順に $0,-1,-2$ です。負の次元の非空な多様体はないので横断的な交点は存在しません。次元4では点状の交わりが可能です。ただし境界となるWhitney円の充填や標構の条件、横断性の実現は別の問題です。次元の式だけでは円板の存在を証明していません。
<!-- solution-end -->

<a id="ex-top4d20-b1"></a>

### TOP4D20-B1 E8と双曲形式の混合

- Level: B

$Q=E_8\oplus H$ の行列式、偶奇、正負方向数、符号数、許されるKSを求めよ。閉向き付き単連結位相4多様体として実現するか、滑らかな構造は存在するか。

<!-- solution-start -->
**詳細解答**

[E8の性質](../TOP4D2/index.md#prop-top4d2-e8-properties)と[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic)のブロック対角行列なので行列式は $1\cdot(-1)=-1$ です。自己交叉は二つの偶数の和なので偶形式です。正方向は $8+1=9$、負方向は $0+1=1$、符号数は $9-1=8$ です。[実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)から $k=8/8\bmod2=1$ の実現が存在します。[KS不変量](../TOP4D3/index.md#def-top4d3-ks)が非零なので滑らかな構造はありません。正負の方向があるのでDonaldsonの定値形式の定理は使っていません。
<!-- solution-end -->

<a id="ex-top4d20-b2"></a>

### TOP4D20-B2 二つの障害を区別する

- Level: B

正整数 $r$ に対して $Q=E_8^{\oplus r}$ を考える。許されるKSを $r$ で表し、全ての $r$ について滑らかな実現を排除せよ。

<!-- solution-start -->
**詳細解答**

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties)から各ブロックは正定値、偶、行列式1です。直和では自己交叉値が和になるので正定値かつ偶、行列式は $1^r=1$ です。正方向 $8r$、負方向0です。[実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)により

$$
k=\frac{8r}{8}\bmod2=r\bmod2.
$$

奇数 $r$ ではKSが1なので[KS不変量](../TOP4D3/index.md#def-top4d3-ks)による障害で滑らかな構造を排除できます。偶数 $r$ ではKSが0ですが、階数 $8r>0$ で偶定値なので[偶定値形式による障害](#prop-top4d20-even-definite)を使えます。これにより全ての正整数 $r$ で滑らかな構造が排除されます。
<!-- solution-end -->

<a id="ex-top4d20-b3"></a>

### TOP4D20-B3 h-cobordismの仮定

- Level: B

閉連結単連結向き付き滑らかな4多様体の間にコンパクト向き付き滑らかな5次元h-cobordism $W$ が与えられたとする。位相的積と滑らかな積のどちらを既習定理で結論できるか。

<!-- solution-start -->
**詳細解答**

入口包含がホモトピー同値なので $\pi_1(W)=1$ です。自明群は[good group](../TOP4D13/index.md#def-top4d13-good-group)であり、[自明群のWhitehead群の消滅](../../CBO/CBO10/index.md#prop-cbo10-wh-trivial)により入口捩率は0です。滑らかな構造を忘れれば位相h-cobordismであるため[5次元位相s-cobordism定理](../TOP4D16/index.md#thm-top4d16-top-s-cobordism)が適用でき、入口に相対的な位相的積が得られます。一方、[高次元の滑らかなs-cobordism定理](../../CBO/CBO10/index.md#thm-cbo10-s-cobordism)はコボルディズム次元6以上を要求するため、この入力で滑らかな積は結論できません。
<!-- solution-end -->

<a id="ex-top4d20-c1"></a>

### TOP4D20-C1 格子の安定化と分類

- Level: C

閉向き付き単連結位相4多様体 $X$ の交叉形式を $(-E_8)^{\oplus2}$ とする。$X$ の実現可能性と滑らかな構造の有無を判定せよ。次に、三つの $S^2\times S^2$ との向き付き連結和 $Y$ を作る。連結和は小4円板を除いて境界を向きを反転させて貼る操作で、交叉形式は直和になることを用いてよい。$Y$ の交叉形式、KS、K3との同相、滑らかな構造の存在を判定せよ。

<!-- solution-start -->
**詳細解答**

$X$ の形式は負方向16、正方向0、偶、行列式 $1^2=1$ です。[実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)で $k=-16/8\bmod2=0$ の実現が存在します。しかし正の階数の偶負定値形式なので[偶定値形式による障害](#prop-top4d20-even-definite)によって滑らかな構造はありません。

連結和の貼合せに使う境界は $S^3$ です。円板を除いた各片の基本群は元の多様体と同じです。実際、円板を戻す開被覆で[van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen)を適用すると、円板と境界カラーはいずれも単連結なので基本群が変わりません。従って単連結な片同士の貼合せに再び [van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) を用いると $Y$ も単連結です。閉性と向きは連結和の構成で保たれます。

問題文の直和公式と[球面の積の交叉形式](../TOP4D1/index.md#def-top4d1-signature) $H$ を使うと

$$
Q_Y=(-E_8)^{\oplus2}\oplus H^{\oplus3}.
$$

正方向は3、負方向は $16+3=19$、符号数は $3-19=-16$ です。第4節と同じブロック表示なので各ブロックの偶性を足し合わせて偶性を得ます。行列式は $1^2(-1)^3=-1$ なので単模です。[実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)によりKSは $-16/8\bmod2=0$ です。複素向きのK3と同じ形式とKSを持ち、両方が閉向き付き単連結なので[Freedmanの分類定理](../TOP4D18/index.md#thm-top4d18-freedman-classification)により向き保存同相 $h:Y\to K3$ が存在します。

K3の滑らかな座標写像を $h$ と合成すれば $Y$ 上の座標写像が得られます。K3の座標を $\varphi_i:U_i\to\mathbb R^4$ とすると、$h^{-1}(U_i)$ 上の座標は $\psi_i=\varphi_i\circ h$ です。重なり上で

$$
\psi_j\circ\psi_i^{-1}
=\varphi_j\circ h\circ h^{-1}\circ\varphi_i^{-1}
=\varphi_j\circ\varphi_i^{-1}
$$

となるので座標変換は滑らかです。従って $Y$ は滑らかな構造を持ちます。これは $X$ 自身に滑らかな構造を与えたことにはなりません。
<!-- solution-end -->

## 7. まとめ

交叉形式の単模性、偶奇、符号数から位相的な実現条件を調べ、KSと [Donaldsonの対角化定理](../TOP4D17/index.md#thm-top4d17-donaldson-diagonalization) から滑らかな実現に対する異なる障害を得ました。K3との比較では、不定値形式の実現例と定値形式の反例を区別しました。高次元の手術理論との比較では、周囲の次元と定理が属する位相・滑らかという範疇を別々に確認する必要があります。

## 参考文献

- Freedman, [The topology of four-dimensional manifolds](https://doi.org/10.4310/jdg/1214437136), J. Differential Geom. 17 (1982), Theorem 1.5.
- Freedman–Quinn, [Topology of 4-Manifolds](https://www.jstor.org/stable/j.ctt7ztz2d), Princeton Mathematical Series 39 (1990), §7.1, §10.2, Theorem 10.1.
- Friedl–Nagel–Orson–Powell, [The foundations of four-manifold theory in the topological category](https://nyjm.albany.edu/m/2025/6.htm), NYJM Monographs 6 (2025), Theorems 8.11, 9.2, 12.2.
- Gompf–Stipsicz, [4-Manifolds and Kirby Calculus](https://doi.org/10.1090/gsm/020), AMS (1999).
