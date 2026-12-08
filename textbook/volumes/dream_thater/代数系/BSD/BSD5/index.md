# BSD5 Néronモデル・成分群・Tamagawa数

## 1. 最小モデルから局所点全体を収容するモデルへ

[BSD4のKodaira型](../BSD4/index.md#def-bsd4-kodaira-type)では、同じ節点を持つ還元でも最小正則モデルの成分の配置が異なりました。[BSD1の局所Tamagawa数](../BSD1/index.md#def-bsd1-tamagawa)は、非特異点へ還元される部分群の指数でした。本講では、この指数がどの成分を数えているのかを説明し、分裂性で数が変わる仕組みを導きます。

素数 $p$ を固定し、$K=\mathbb Q_p$、$R=\mathbb Z_p$、$k=\mathbb F_p$ とします。

$v=v_p$ は $v(p)=1$ と規格化し、$\bar k$ は $k$ の代数閉包です。$E/K$ は原点 $O$ を持つ楕円曲線です。

[点上のファイバーと幾何学的ファイバー](../../AG/AG3-05/index.md#def-ag3-05-fiber)に従い、$R$ 上のスキーム $\mathcal X$ に対し、分数体・剰余体への基底変換をそれぞれ $\mathcal X_K,\mathcal X_k$ と書きます。

前者が一般ファイバー、後者が特殊ファイバーです。

$\mathcal X(\!R)$ は $R$ 上の切断、すなわち $\operatorname{Spec}R\to\mathcal X$ という $R$ 上の射の集合です。

一般に $\operatorname{Hom}_R(T,\mathcal X)$ は基底 $\operatorname{Spec}R$ への構造射と可換な射の集合を表します。$\operatorname{Hom}_K$ も同様に $K$ 上の射の集合です。

体拡大 $L/k$ に対して $\mathcal X_k(L)$ は $L$ に値を持つ点の集合とします。

群スキームは、群演算・逆元・単位元がそれぞれ積スキームからの射、自己射、基底からの切断として与えられ、群の公理が射の等式として成立するスキームです。従って任意の基底変換後にも群演算を使えます。

滑らかさは [有限表示代数の滑らかさ](../../AG/AG3-12/index.md#def-ag3-12-smooth-algebra) の局所条件であり、平方零イデアルによる点の持ち上げが可能であることを要求します。特に特殊ファイバーは幾何学的に滑らかです。

分離性は相対対角射が閉埋め込みであることをいい、異なる切断が一般ファイバー上で一致するような非分離的な貼り合わせを排除します。

最小Weierstrassモデル $\mathcal W$ は射影的なので、$K$ 上の点は整射影座標を選ぶことによって $R$ 上の切断になります。しかし特殊ファイバーに特異点があると、滑らかな部分 $\mathcal W^{\rm sm}$ にはその切断が入らないことがあります。

上付きの $\rm sm$ は、基底 $R$ への射が滑らかとなる点全体の開部分を表します。そこで、滑らかさを保ちながら、全ての局所点だけでなく滑らかな族からの射も収容するモデルを求めます。

<a id="def-bsd5-neron-model"></a>

<!-- formal-statement-start -->
> **定義（Néronモデル）**
> $E/K$ を楕円曲線とする。$R$ 上の滑らかで分離的な有限型の群スキーム $\mathcal N$ と同型 $\mathcal N_K\simeq E$ が、任意の滑らかな $R$ 上のスキーム $T$ について、制限写像

$$
\operatorname{Hom}_R(T,\mathcal N)
\longrightarrow \operatorname{Hom}_K(T_K,E)
$$

> が全単射となる条件を満たすとき、$\mathcal N$ を $E$ のNéronモデルという。この条件はNéron写像性質である。指定された同型は群スキームの同型とする。
<!-- formal-statement-end -->

右辺は一般ファイバー上の射、左辺はその整環上への延長です。全射性が延長の存在、単射性が延長の一意性を表します。単に全ての点が延長するという主張より強い条件です。

ここで固有モデルとは、基底上で分離的・有限型かつ任意の基底変換後に閉集合を閉集合へ写すモデルです。[BSD4のKodaira型](../BSD4/index.md#def-bsd4-kodaira-type) で扱った最小正則モデルはそのような曲面のモデルです。

連結成分は連結な部分のうち極大なものです。ここでは有限型のスキームなので連結成分は有限個で、それぞれ開かつ閉です。

特殊ファイバーを代数閉包へ移してから単位元を含む連結成分を選びます。この成分は単位元を固定するGalois作用で保たれるため $k$ 上に降り、その $k$ 上のモデルを $\mathcal N_k^0$ と書きます。以下ではこの恒等成分と一般ファイバー全体を合わせた開部分 $\mathcal N^0$ が重要です。

<a id="thm-bsd5-neron-existence"></a>

<!-- formal-statement-start -->
> **定理（楕円曲線のNéronモデルと正則モデル）**
> $E/K$ はNéronモデルを持つ。$E$ の最小正則固有モデルを $\mathcal C/R$、最小Weierstrassモデルを $\mathcal W/R$ とする。このとき $\mathcal N$ は $\mathcal C$ の $R$ 上で滑らかな開部分と同型である。
>
> 特殊ファイバーの単位元を含む幾何学的連結成分に対応する $k$ 上の部分を $\mathcal N_k^0$ と書く。一般ファイバー全体と $\mathcal N_k^0$ を持つ開部分群スキーム $\mathcal N^0$ は $\mathcal W^{\rm sm}$ と同型であり、同型は一般ファイバー上で恒等射となる。
<!-- formal-statement-end -->

存在・最小正則モデルの構成・滑らかな部分との同型は外部定理として用います。出典は Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves* (1994), Chapter IV, §§5–6（特に Theorem 6.1）、および [Snowden, Lecture 9: Néron models, Néron models of elliptic curves](https://public.websites.umich.edu/asnowden/teaching/2013/679/L09.html) です。ここでは特異点解消を最初から構成せず、得られたモデルの写像性質と成分から点の指数を導きます。

<!-- definition-example-start: def-bsd5-neron-model -->
**定義の確認**。$p=5$、$E:y^2=x^3+x+1$ を取ります。Néronモデルを直接構成する代わりに、まずこの方程式で定まる整射影三次曲線が最小であり、特殊ファイバーも滑らかであることを判定します。これは [楕円曲線のNéronモデルと正則モデル](#thm-bsd5-neron-existence) において滑らかな開部分がモデル全体になる場合を確認するためです。

短形 $y^2=x^3+Ax+B$ の [Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) の公式に $A=B=1$ を代入します。

$$
\Delta=-16(4A^3+27B^2)=-496\equiv4\pmod 5.
$$

係数は5進整数であり、$v_5(\Delta)=0$ です。[良い還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) の最小性条件 $0\le v_5(\Delta)<12$ を満たします。また還元した判別式が非零なので、[Weierstrass判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion) により、代数閉包上でも特殊ファイバーには特異点がありません。

従って良い還元です。引用した比較定理の良い還元の場合には最小Weierstrassモデル全体がNéronモデルとなるので、$\mathcal N=\mathcal W$ と取れます。射影方程式で定まるモデルは分離的・有限型であり、滑らかさと群構造、一般ファイバーの指定同型、任意の滑らかな $T/R$ に対する延長の存在一意性は比較定理が保証します。一つの整座標点の確認だけで写像性質を証明したわけではありません。

例えば $T=\operatorname{Spec}R$、$K$ 上の点 $(0,1)$ の延長は整座標 $(0,1)$ を持ち、還元は $(0,1)\in E(k)$ です。
<!-- definition-example-end -->

## 2. 延長の一意性から二つの点群を得る

Néronモデルを作る方法は深いのですが、作ったモデルが一意かどうか、どの点がそこへ延長するかは定義だけで判定できます。

<a id="prop-bsd5-neron-sections"></a>

<!-- formal-statement-start -->
> **命題（Néronモデルの一意性と切断）**
> $E/K$ のNéronモデルは一般ファイバーの指定同型を保つ一意の同型を除いて一意である。また制限により群同型

$$
\mathcal N(R)\simeq E(K)
$$

> が得られる。[局所Tamagawa数](../BSD1/index.md#def-bsd1-tamagawa) に現れる最小Weierstrassモデルの非特異還元部分群を $E_0(K)$ とすると、

$$
\mathcal N^0(R)\simeq E_0(K)
$$

> である。
<!-- formal-statement-end -->

### 証明の見取り図

[Néron写像性質](#def-bsd5-neron-model) により一般ファイバー上の恒等射を二つの方向に延長します。点の同型は試験スキームを基底自身に選び、非特異還元部分群の同定には [正則モデルとの比較定理](#thm-bsd5-neron-existence) を用います。

<!-- proof-start -->
### 証明

二つのモデル $\mathcal N,\mathcal N'$ を取ります。[Néron写像性質](#def-bsd5-neron-model)で $T=\mathcal N$ として、一般ファイバーの恒等射を $f:\mathcal N\to\mathcal N'$ へ延長します。

$T=\mathcal N'$ とすると逆方向の延長 $g$ を得ます。

$g\circ f$ と $\operatorname{id}_{\mathcal N}$ は一般ファイバー上でともに恒等射なので単射性により等しく、$f\circ g=\operatorname{id}_{\mathcal N'}$ も同じ単射性から従います。

群演算をそれぞれ $m_{\mathcal N},m_{\mathcal N'}$ と書きます。滑らかな $T=\mathcal N\times_R\mathcal N$ 上の二つの射

$$
f\circ m_{\mathcal N},\qquad
m_{\mathcal N'}\circ(f\times_R f)
$$

は一般ファイバー上で同じ楕円曲線の加法です。[Néron写像性質](#def-bsd5-neron-model) の単射性から両者は一致します。従って $f$ は加法を保ち、単位元と逆元も保つ群スキームの同型です。

$T=\operatorname{Spec}R$ は恒等射により滑らかな $R$ スキームで、$T_K=\operatorname{Spec}K$ です。従って写像性質の両辺は $\mathcal N(R)$ と $E(K)$ になります。群演算は制限と可換なのでこの全単射は群同型です。

[楕円曲線のNéronモデルと正則モデル](#thm-bsd5-neron-existence)より $\mathcal N^0=\mathcal W^{\rm sm}$ と同定できます。$\mathcal W$ の切断の一般点は既に滑らかなので、その切断が $\mathcal W^{\rm sm}$ へ入ることと特殊点で非特異部分へ入ることは同値です。後者が [局所Tamagawa数](../BSD1/index.md#def-bsd1-tamagawa) の $E_0(K)$ の条件であるため、第二の同型が従います。
<!-- proof-end -->

## 3. 成分の集合に群構造を入れる

$\mathcal N_k$ は滑らかな群スキームです。代数閉包上の単位元を含む連結成分を $H=(\mathcal N_k^0)_{\bar k}$ とします。

群の平行移動は同型射なので、ある点 $P\in\mathcal N_k(\bar k)$ を含む成分は $P+H$ です。

実際、$P+H$ は連結であり、$P$ を含む任意の連結部分を $-P$ だけ移すと単位元を含むので $H$ に入ります。

逆元写像は単位元を固定する同型なので $-H=H$。$Q\in H(\bar k)$ に対して $Q+H$ は $Q$ を含む成分、すなわち $H$ です。

従って $H(\bar k)$ は部分群です。群演算は一般ファイバー上で可換であり、[Néron写像性質](#def-bsd5-neron-model) の一意性を積スキームに適用すると $\mathcal N$ 上でも可換であるため、この部分群は正規です。

従って、点を一つずつ区別せずに「どの成分にいるか」だけを記録しても群演算ができます。連結成分の数は有限型性から有限です。

[体上の有限エタール被覆とGalois集合の対応](../../ETO/ETO2/index.md#thm-eto2-field-galois-sets)により、この有限集合とGalois作用は $k$ 上の有限エタールスキームに対応します。群演算もGalois作用と可換なので、その対応により群スキームになります。

<a id="def-bsd5-component-group"></a>

<!-- formal-statement-start -->
> **定義（Néron成分群）**
> $E/K$ のNéronモデルを $\mathcal N$ とする。特殊ファイバーの幾何学的連結成分を集めた有限エタール群スキームを

$$
\Phi=\mathcal N_k/\mathcal N_k^0
$$

> と書き、Néron成分群という。その $\bar k$ 上の点群は

$$
\Phi(\bar k)=\mathcal N_k(\bar k)/\mathcal N_k^0(\bar k)
$$

> であり、$k$ 上の点群はこの有限群のGalois固定部分である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd5-component-group -->
**定義の確認**。第1節の良い還元例では $\mathcal N_k$ は滑らかな楕円曲線で、代数閉包上でも連結です。従って $\mathcal N_k^0=\mathcal N_k$、幾何学的点群の商は一元群で、その唯一の元はGalois作用で固定されます。対応する有限エタール群スキームは $\operatorname{Spec}k$ であり、$\Phi(k)$ も一元群です。
<!-- definition-example-end -->

注意したいのは、一般の商について $k$ 上の点を取る操作が自動的に全射性を保存するわけではないことです。成分がGaloisで固定されても、その成分上の点が固定されるとはまだ限りません。ここでは有限体と連結群の性質を使って、この問題を解消します。

[有限体の算術・幾何Frobenius](../../ETO/ETO7/index.md#def-eto7-field-frobenii) のうち、$k=\mathbb F_p$ では $a\mapsto a^p$ の算術Frobeniusを用います。

以下、一般の有限体 $k=\mathbb F_q$ では $q=\#k$ とし、$a\mapsto a^q$ を用います。これが幾何学的点の集合に誘導する作用を $F$ と書きます。

[有限体上のFrobenius射](../../ETO/ETO7/index.md#def-eto7-scheme-frobenius) の幾何学的点への作用も同じであり、$k$ 上で定義された方程式の座標を $q$ 乗するものです。点の集合の作用と基底変換したスキーム上の射の区別には注意します。

固定部分の記号 $S^F$ は、作用する集合 $S$ のうち $F(s)=s$ となる元の集合を表します。

固定成分の中で点を探すには、Frobeniusによるずれを打ち消す方程式を解く必要があります。次の有限体上の定理がそのための道具です。

<a id="thm-bsd5-lang"></a>

<!-- formal-statement-start -->
> **定理（連結可換群に対するLangの定理）**
> $k=\mathbb F_q$ を有限体、$G/k$ を滑らかで幾何学的連結な有限型の可換群スキームとする。$a\mapsto a^q$ が幾何学的点に誘導する算術Frobeniusの作用を $F$ とすると、次の写像は全射である。

$$
G(\bar k)\longrightarrow G(\bar k),\qquad
Q\longmapsto F(Q)-Q.
$$
<!-- formal-statement-end -->

これは Lang の定理の可換群の場合を引用したものです。出典は S. Lang, *Algebraic Groups over Finite Fields*, American Journal of Mathematics 78 (1956), 555–563, Theorem 1 です。ここでは定理の証明ではなく、成分の代表元を固定点に補正する用途に集中します。例えば加法群（アフィン直線に通常の加法を入れた群）なら、$Q\in\bar k$ に対して $F(Q)-Q=Q^q-Q$ です。任意の $D\in\bar k$ に対して多項式

$$
X^q-X-D
$$

は次数 $q\ge2$ であり、代数閉包に根を持ちます。その根を $Q$ とすれば $Q^q-Q=D$ となるので、確かに全射です。

<a id="thm-bsd5-tamagawa-components"></a>

<!-- formal-statement-start -->
> **定理（成分群によるTamagawa数の表示）**
> $K=\mathbb Q_p$、$k=\mathbb F_p$ とし、$E/K$ のNéron成分群を $\Phi$ とする。このとき最小Weierstrassモデルの非特異還元部分群を $E_0(K)$ とする。還元と成分への写像の合成は群同型

$$
E(K)/E_0(K)\simeq\Phi(k)
$$

> を誘導する。従って $c_p=[E(K):E_0(K)]$ は

$$
c_p=\#\Phi(k)=\#\Phi(\bar k)^{F}
$$

> である。$F$ は $k$ の算術Frobenius、すなわち $\bar k$ 上の $a\mapsto a^p$ が誘導する作用とする。
<!-- formal-statement-end -->

### 証明の見取り図

滑らかさで剰余体上の点を整環上の点へ持ち上げ、[連結可換群に対するLangの定理](#thm-bsd5-lang) で固定成分内に有理点を見つけます。後者は、Frobeniusによる点のずれを恒等成分内で補正できるという定理です。この二つの全射性と、恒等成分に入ることの意味を合わせます。

<!-- proof-start -->
### 証明

まず $\mathcal N(R)\to\mathcal N_k(k)$ が全射であることを示します。

$P_1\in\mathcal N_k(k)$ を選び、その像の近傍のアフィンな滑らかな開集合 $U=\operatorname{Spec}B$ を取ります。$P_1$ は $R$ 代数準同型 $B\to R/pR$ に対応します。

整数 $m\ge1$ に対し、$R/p^{m+1}R$ から $R/p^mR$ への商写像の核は $p^mR/p^{m+1}R$ です。核の二つの元を代表 $p^ma,p^mb$ で表すと、$2m\ge m+1$ なので

$$
(p^ma)(p^mb)=p^{2m}ab\in p^{m+1}R.
$$

従って商環で核の元の積は零になり、この核は二乗零イデアルです。

[有限表示代数の滑らかさ](../../AG/AG3-12/index.md#def-ag3-12-smooth-algebra)の持ち上げ条件を順次適用して、互いに整合する $R$ 代数準同型 $B\to R/p^mR$ を構成できます。

$R$ は $p$ 進完備なので、整合する剰余類の列を一つの整元に戻せます。すなわち

$$
R=\varprojlim_{m\ge1}R/p^mR.
$$

逆極限の添字 $m$ は法 $p^m$ の精度です。各 $b\in B$ の像の列を取ると、この逆極限への準同型 $B\to R$ が得られ、和と積は各成分で保存されます。対応する $U(R)$ の点が $P_1$ を持ち上げます。

次に $\mathcal N_k(k)\to\Phi(k)$ の全射性を示します。[Frobeniusの固定点と有理点](../../ETO/ETO7/index.md#thm-eto7-rational-fixed)から $\Phi(k)=\Phi(\bar k)^F$ です。

$\phi\in\Phi(k)$ を取り、[Néron成分群](#def-bsd5-component-group) の商写像を $\pi:\mathcal N_k(\bar k)\to\Phi(\bar k)$ と書きます。

$\pi(P)=\phi$ となる代表 $P\in\mathcal N_k(\bar k)$ を一つ選びます。$\pi$ は $k$ 上の射から誘導され、$F$ と可換なので

$$
\pi(F(P)-P)=F(\phi)-\phi=0.
$$

従って

$$
D=F(P)-P\in H(\bar k).
$$

[連結可換群に対するLangの定理](#thm-bsd5-lang) を $G=\mathcal N_k^0$ に適用します。恒等成分は滑らかで幾何学的連結な有限型の可換群なので、その仮定を満たします。

従って $F(Q)-Q=D$ となる $Q\in H(\bar k)$ を選べます。すると

$$
F(P-Q)=F(P)-F(Q)=P+D-(Q+D)=P-Q.
$$

従って [Frobeniusの固定点と有理点](../../ETO/ETO7/index.md#thm-eto7-rational-fixed) により $P-Q$ は $k$ 上の点で、$\pi(Q)=0$ だから $\pi(P-Q)=\phi$ です。これで全射性が示されました。

二つの全射と [Néronモデルの一意性と切断](#prop-bsd5-neron-sections) の同型を合成すると、$E(K)\to\Phi(k)$ は全射です。その核は還元が $\mathcal N_k^0$ に入る点であり、一般ファイバーは全て $\mathcal N^0$ に入るので $\mathcal N^0(R)=E_0(K)$ と一致します。群の商同型を取れば結論を得ます。
<!-- proof-end -->

この公式によれば良い還元では $c_p=1$ です。しかし逆は成立しません。例えば次節の非分裂型 $I_3$ は幾何学的に三成分を持ちながら $c_p=1$ になります。

## 4. 乗法的還元の成分の数え方

[乗法的還元・加法的還元・分裂性](../../EC/EC9/index.md#def-ec9-reduction-types) では節点の二本の接線が $k$ で分かれるかを調べました。ここで $I_n$ は [Kodaira型](../BSD4/index.md#def-bsd4-kodaira-type) のうち乗法的還元を表します。最小正則モデルでは、節点の二つの枝が恒等成分の両端に対応し、幾何学的な成分が閉じた環を作ります。

<a id="thm-bsd5-multiplicative-components"></a>

<!-- formal-statement-start -->
> **定理（乗法的還元の幾何学的成分群）**
> $E/\mathbb Q_p$ がKodaira型 $I_n$（$n\ge1$）の乗法的還元を持つとする。Néron成分群の幾何学的点群は巡回群 $\mathbb Z/n\mathbb Z$ と同型である。
>
> $n\ge3$ では最小正則モデルの幾何学的成分を恒等成分から環状に $0,1,\ldots,n-1$ と番号付けすると、この番号付けは群同型を与える。恒等成分に隣接する二方向は、最小Weierstrassモデルの節点の二つの枝に対応する。
<!-- formal-statement-end -->

これはKodaira–Néron分類の乗法的還元部分の構造定理として引用します。Silverman, *Advanced Topics*, Chapter IV, §§6,9、および *The Arithmetic of Elliptic Curves*, 2nd ed., Chapter VII, Theorem 6.1 を参照してください。環の各成分は重複度1です。交点を除いた滑らかな部分がNéronモデルの各成分となります。$n=1$ は自己交差する一成分、$n=2$ は二成分が二点で交わる配置であり、単純な多角形の図は $n\ge3$ に限って読みます。

$n=5$ の隣接関係を文字で示すと次の閉路になります。

$$
0\ \longleftrightarrow\ 1\ \longleftrightarrow\ 2\
\longleftrightarrow\ 3\ \longleftrightarrow\ 4\
\longleftrightarrow\ 0
$$

$0$ が恒等成分です。番号は曲線上の点の座標ではなく成分の番号です。成分の環状順序を逆向きに選ぶと $i$ は $-i$ に替わります。

<a id="prop-bsd5-multiplicative-tamagawa"></a>

<!-- formal-statement-start -->
> **命題（乗法的還元のTamagawa数の計算）**
> $E/\mathbb Q_p$ が乗法的還元 $I_n$（$n\ge1$）を持つとする。算術Frobeniusを $F$ とする。分裂乗法的還元なら $F$ は幾何学的成分群上で恒等作用し、非分裂乗法的還元なら $i\mapsto-i$ と作用する。

$$
c_p=
\begin{cases}
n & \text{分裂},\\
\gcd(2,n) & \text{非分裂}.
\end{cases}
$$
<!-- formal-statement-end -->

### 証明の見取り図

Frobeniusは恒等成分を固定します。[乗法的還元の幾何学的成分群](#thm-bsd5-multiplicative-components) の環状配置において節点の二方向を保つか交換するかが閉路の向きを決定します。最後は [成分群によるTamagawa数の表示](#thm-bsd5-tamagawa-components) により巡回群の合同式の解を数えます。

<!-- proof-start -->
### 証明

[乗法的還元の幾何学的成分群](#thm-bsd5-multiplicative-components)を使います。$n\ge3$ とします。

原点 $O$ の整切断の還元は $k$ 上の点なので恒等成分 $0$ が固定されます。Frobeniusは成分の交差関係を保ちます。

[乗法的還元・加法的還元・分裂性](../../EC/EC9/index.md#def-ec9-reduction-types)より、分裂の場合は二方向がそれぞれ固定され、非分裂の場合は二方向が交換されます。従って $F(1)$ はそれぞれ $1$ と $n-1$ です。

$F$ は成分群の群自己同型であり、$1$ は加法群の生成元です。$i$ を $0,\ldots,n-1$ の整数で代表すると、$i$ は $1$ の $i$ 回の加法なので

$$
F(i)=iF(1)=
\begin{cases}
i & F(1)=1,\\
-i & F(1)=-1
\end{cases}
\pmod n.
$$

$n=1$ では唯一の元 $0$ が固定されます。$n=2$ では $0$ が固定され、全単射であることから残る唯一の元 $1$ も固定されます。いずれも $-i=i$ が全ての元について成り立つため、同じ式を使えます。

[成分群によるTamagawa数の表示](#thm-bsd5-tamagawa-components)より、分裂の場合は全ての $n$ 元が固定されます。非分裂の場合は

$$
i=-i\pmod n\quad\Longleftrightarrow\quad 2i=0\pmod n.
$$

$n$ が奇数なら2は法 $n$ で可逆なので $i=0$ のみです。

$n=2m$ が偶数なら $2m\mid 2i$ は $m\mid i$ と同値で、$0\le i<2m$ の中では $0,m$ の二つです。いずれも解の個数は $\gcd(2,n)$ となります。
<!-- proof-end -->

$n=5$ の非分裂の場合は $1\leftrightarrow4$、$2\leftrightarrow3$、$0\leftrightarrow0$ です。

$n=6$ なら $0$ と $3$ が固定されます。幾何学的成分の数 $n$ が大きくても、非分裂ならTamagawa数は1か2です。

### 4.1 同じ型でTamagawa数が異なる曲線

$p=5$、$r\in\{1,2\}$、$n\ge1$ とし、

$$
E_{r,n}:y^2=x^3-3r^2x+2r^3+5^n
$$

を取ります。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants)の短形公式で $A=-3r^2,\ B=2r^3+5^n$ を代入すると

$$
4A^3=-108r^6,
$$

$$
27B^2=108r^6+108r^3 5^n+27\cdot5^{2n},
$$

$$
\Delta=-16\cdot27\cdot5^n(4r^3+5^n).
$$

$4r^3$ は5の単元なので $v(\Delta)=n$ です。$A$ は単元だから[短い整モデルの最小性判定](../BSD4/index.md#prop-bsd4-short-minimality)より最小です。

還元の右辺は $(x-r)^2(x+2r)$ です。$X=x-r$ は逆変換 $x=X+r$ を持つ平行移動であり、節点候補 $(r,0)$ を $(0,0)$ に移します。還元した方程式を左辺に集めると

$$
y^2-X^2(X+3r)=y^2-3rX^2-X^3=0.
$$

定数項・一次項が消え、原点で特異となります。$3r\ne0$ が $k$ で成立するので、代数閉包上では二次部分が異なる二本の直線に分かれます。[分裂性の定義](../../EC/EC9/index.md#def-ec9-reduction-types) により、この二次部分の因子が $k$ 上で分かれるかを調べればよいのです。

$k^\times$ の平方は $1,4$ なので、$r=1$ なら $3r=3$ は非平方、$r=2$ なら $3r=6\equiv1$ は平方です。

[最小短形の還元判定](../BSD4/index.md#prop-bsd4-reduction-test)と[Tate algorithmの付値判定](../BSD4/index.md#thm-bsd4-tate-table)より、それぞれ非分裂・分裂の $I_n$ です。

[乗法的還元のTamagawa数の計算](#prop-bsd5-multiplicative-tamagawa)に代入します。

| $n$ | $r=1$ の $c_5$ | $r=2$ の $c_5$ | 幾何学的成分数 |
| --- | ---: | ---: | ---: |
| 1 | 1 | 1 | 1 |
| 3 | 1 | 3 | 3 |
| 4 | 2 | 4 | 4 |
| 5 | 1 | 5 | 5 |
| 6 | 2 | 6 | 6 |

### 4.2 加法的還元ではどうなるか

$p=5$ の $y^2=x^3+5$ を取ります。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) の短形公式に $A=0,B=5$ を代入します。

$$
\Delta=-16\cdot27\cdot25,\qquad c_4=-48A=0.
$$

従って $v_5(\Delta)=2$ です。$v_5(B)=1<6$ なので [短い整モデルの最小性判定](../BSD4/index.md#prop-bsd4-short-minimality) より最小です。

[Tate algorithmの付値判定](../BSD4/index.md#thm-bsd4-tate-table)によれば $II$ 型。最小正則モデルの特殊ファイバーは尖点を持つ一成分で、滑らかな開部分は幾何学的に連結です。

[楕円曲線のNéronモデルと正則モデル](#thm-bsd5-neron-existence)から成分群は一元群、[成分群によるTamagawa数の表示](#thm-bsd5-tamagawa-components)から $c_5=1$ です。

[乗法的還元のTamagawa数の計算](#prop-bsd5-multiplicative-tamagawa) の仮定は乗法的還元です。加法的還元はこの仮定を満たしません。星付き型では重複度もあり、単純な環状配置ではありません。一般の成分の分裂判定にはTate algorithmの成分構成が必要です。

## 5. 演習

### A1. 写像性質の強さ

$E/K$ の二つのNéronモデル $\mathcal N_1,\mathcal N_2$ が与えられたとする。一般ファイバーの恒等射から両者の同型を構成し、一意性を説明せよ。

- Level: A
- ID: BSD5-A1

<!-- solution-start -->
### 詳細解答

[Néron写像性質](#def-bsd5-neron-model)で $T=\mathcal N_1$ とし、$\mathcal N_2$ を延長先に選べば恒等射の延長 $f$ を得る。

逆に $T=\mathcal N_2$ とすれば $g$ を得る。

$g f$ は一般ファイバーで恒等射なので $g f=\operatorname{id}$、同様に $f g=\operatorname{id}$。いずれも試験スキームが滑らかなので写像性質が適用できる。

別の同型 $f'$ が恒等射を延長するなら単射性より $f'=f$ である。
<!-- solution-end -->

### A2. 良い還元の成分

$E/\mathbb Q_7:y^2=x^3-x$ の $c_7$ を求めよ。

- Level: A
- ID: BSD5-A2

<!-- solution-start -->
### 詳細解答

短形の係数は $A=-1,B=0$ である。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) より

$$
\Delta=-16(4(-1)^3)=64,\qquad v_7(\Delta)=0.
$$

[良い還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) から最小で良い還元である。[楕円曲線のNéronモデルと正則モデル](#thm-bsd5-neron-existence) により特殊ファイバーは滑らかな楕円曲線で幾何学的連結。よって [Néron成分群](#def-bsd5-component-group) は一元群であり、[成分群によるTamagawa数の表示](#thm-bsd5-tamagawa-components) から

$$
c_7=1.
$$
<!-- solution-end -->

### A3. 固定点の列挙

$\Phi(\bar k)=\mathbb Z/8\mathbb Z$ で $F(i)=-i$ とする。$\Phi(k)$ の元と位数を求めよ。

- Level: A
- ID: BSD5-A3

<!-- solution-start -->
### 詳細解答

[Néron成分群](#def-bsd5-component-group)より $k$ 上の点は $F$ 固定点。$8\mid2i$ と $4\mid i$ は同値なので、代表 $0,\ldots,7$ の中では $0,4$ だけが解。

$4+4=0$ であるため $\Phi(k)=\{0,4\}\simeq\mathbb Z/2\mathbb Z$ で位数2。
<!-- solution-end -->

### A4. 小さな環

乗法的還元 $I_1,I_2$ について、分裂・非分裂の各場合のTamagawa数を求めよ。幾何学的成分群への作用だけで分裂性を区別できるか。

- Level: A
- ID: BSD5-A4

<!-- solution-start -->
### 詳細解答

[乗法的還元のTamagawa数の計算](#prop-bsd5-multiplicative-tamagawa)より $I_1$ では分裂なら1、非分裂なら $\gcd(2,1)=1$。$I_2$ では分裂なら2、非分裂なら $\gcd(2,2)=2$。どちらも $i=-i$ が全ての元について成立する。従って成分群上の作用は両方とも恒等であり、接線が分裂するかどうかまでは判別できない。
<!-- solution-end -->

### B1. 曲線からTamagawa数まで

$p=5$、$y^2=x^3-12x+141$ の最小性・Kodaira型・分裂性・$c_5$ を求めよ。

- Level: B
- ID: BSD5-B1

<!-- solution-start -->
### 詳細解答

$A=-12$、$B=141=16+5^3$ である。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants)より

$$
4A^3=-6912=-27\cdot256,\qquad
27B^2=27(16+125)^2,
$$

$$
4A^3+27B^2
=27(2\cdot16\cdot125+125^2)
=27\cdot125\cdot157.
$$

$\Delta=-16(4A^3+27B^2)$ であり、$-16,27,157$ はいずれも5の単元であるから $v(\Delta)=3$。$A$ も単元なので[短い整モデルの最小性判定](../BSD4/index.md#prop-bsd4-short-minimality)より最小。

還元の多項式は $(x-2)^2(x+4)$ で、$X=x-2$ により $y^2=X^2(X+6)$。

二次部分は $y^2-X^2=(y-X)(y+X)$ となり、二方向は $k$ 上で異なる。

[最小短形の還元判定](../BSD4/index.md#prop-bsd4-reduction-test)と[Tate algorithmの付値判定](../BSD4/index.md#thm-bsd4-tate-table)により分裂 $I_3$。

[乗法的還元のTamagawa数の計算](#prop-bsd5-multiplicative-tamagawa)を適用すれば $c_5=3$。
<!-- solution-end -->

### B2. 固定成分と固定点

$P$ が特殊ファイバーのあるFrobenius固定成分上の幾何学的点とする。恒等成分を $H$ とし、Langの定理による $Q\in H(\bar k)$ を使って同じ成分内に $k$ 上の点を作れ。また連結性を外すとこの方法が破れる例を、定数群 $\mathbb Z/2\mathbb Z$（2元をそれぞれ $k$ 上の点とする群）で示せ。

- Level: B
- ID: BSD5-B2

<!-- solution-start -->
### 詳細解答

[Néron成分群](#def-bsd5-component-group) の商写像を $\pi$ とする。成分が固定されるので

$$
\pi(F(P)-P)=F(\pi(P))-\pi(P)=0.
$$

従って $D=F(P)-P\in H(\bar k)$。

[連結可換群に対するLangの定理](#thm-bsd5-lang) を適用する。恒等成分は滑らかで幾何学的連結な有限型の可換群である。$Q\in H(\bar k)$ を $F(Q)-Q=D$ が成立するように選べる。

すると

$$
F(P-Q)=F(P)-F(Q)=P+D-(Q+D)=P-Q.
$$

$P-Q$ の成分は $P$ と同じで、[Frobeniusの固定点と有理点](../../ETO/ETO7/index.md#thm-eto7-rational-fixed)より $k$ 上の点である。

二つの $k$ 上の点を離散的に並べて加法を法2で定めた定数群 $\mathbb Z/2\mathbb Z$ では $F$ は恒等だから $F(Q)-Q=0$ で、$D=1$ を作れない。この群は幾何学的に二成分を持ち、Langの定理の連結性を満たしていない。これは任意のずれを補正できるという全射性の反例である。この定数群自体でFrobenius固定成分に有理点がないと主張しているわけではない。
<!-- solution-end -->

### B3. 剰余体拡大と成分群

非分裂乗法的還元 $I_9$ の成分群 $\Phi/k$ について、$k_m=\mathbb F_{p^m}$ 上の点数を全ての $m\ge1$ について求めよ。ここでは同一の成分群の有限体拡大だけを考え、分岐した局所体拡大は扱わない。

- Level: B
- ID: BSD5-B3

<!-- solution-start -->
### 詳細解答

[乗法的還元のTamagawa数の計算](#prop-bsd5-multiplicative-tamagawa)により $F(i)=-i$。

[有限体拡大でのFrobeniusの冪](../../ETO/ETO7/index.md#prop-eto7-extension-power)から $k_m$ の算術Frobeniusは $F^m$ で、その作用は $i\mapsto(-1)^mi$。

[Frobeniusの固定点と有理点](../../ETO/ETO7/index.md#thm-eto7-rational-fixed) を $\Phi/k$ に適用する。$m$ 偶数なら全9元が固定される。$m$ 奇数なら $9\mid2i$ が必要で、2と9は互いに素なので $i=0$ のみ。従って

$$
\#\Phi(k_m)=
\begin{cases}
9 & m\text{ 偶数},\\
1 & m\text{ 奇数}.
\end{cases}
$$

これを分岐拡大後の曲線のTamagawa数にそのまま流用できない。分岐拡大では最小モデルや幾何学的成分群自体が変わり得るからである。
<!-- solution-end -->

### C1. 判別式指数・導手・Tamagawa数の区別

$p=5$ で $E:y^2=x^3-3x+627$、$E':y^2=x^3-12x+641$ を比較せよ。両者の最小判別式指数、Kodaira型、局所導手指数、Tamagawa数、およびそれぞれの成分群の $\mathbb F_{25}$ 上の点数を求めよ。

- Level: C
- ID: BSD5-C1

<!-- solution-start -->
### 詳細解答

$627=2+5^4$、$641=16+5^4$ なので $r=1,2$、$n=4$ の第4.1節の族に一致する。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants)を直接展開すると

$$
4(-3)^3+27(2+625)^2
=27\cdot625(4+625),
$$

$$
4(-12)^3+27(16+625)^2
=27\cdot625(32+625).
$$

629と657はいずれも5で割れない。$\Delta$ はそれぞれの式の $-16$ 倍であるから指数は両方4。$A=-3,-12$ は5の単元なので[短い整モデルの最小性判定](../BSD4/index.md#prop-bsd4-short-minimality)より最小。

還元式は順に $(x-1)^2(x+2)$、$(x-2)^2(x+4)$ である。第4.1節と同じ可逆な平行移動 $X=x-r$ を、それぞれ $r=1,2$ として行うと

$$
y^2-X^2(X+3)=0,\qquad
y^2-X^2(X+6)=0.
$$

節点における二次部分は $y^2-3X^2$ と $y^2-6X^2$ である。5で3は非平方、6は1に合同だから平方。

[最小短形の還元判定](../BSD4/index.md#prop-bsd4-reduction-test)と[Tate algorithmの付値判定](../BSD4/index.md#thm-bsd4-tate-table)から非分裂 $I_4$ と分裂 $I_4$ である。

[還元型と局所導手指数の対応](../../EC/EC9/index.md#thm-ec9-local-conductor-types)を適用すると、乗法的還元はいずれも導手指数1である。

[乗法的還元の幾何学的成分群](#thm-bsd5-multiplicative-components) から幾何学的成分群は両方 $\mathbb Z/4\mathbb Z$ である。[乗法的還元のTamagawa数の計算](#prop-bsd5-multiplicative-tamagawa) より非分裂では $F(i)=-i$、分裂では $F(i)=i$。

非分裂の固定条件は $4\mid2i$、すなわち $2\mid i$ なので固定点は $0,2$ である。分裂の固定点は全4元。[成分群によるTamagawa数の表示](#thm-bsd5-tamagawa-components) より

$$
c_5(E)=2,\qquad c_5(E')=4.
$$

$\mathbb F_{25}$ 上では [有限体拡大でのFrobeniusの冪](../../ETO/ETO7/index.md#prop-eto7-extension-power) により $F^2$ が作用する。負号も恒等も二乗すると恒等だから、[Frobeniusの固定点と有理点](../../ETO/ETO7/index.md#thm-eto7-rational-fixed) により

$$
\#\Phi_E(\mathbb F_{25})
=\#\Phi_{E'}(\mathbb F_{25})=4.
$$

ここでは添字 $E,E'$ でそれぞれの曲線の成分群を区別した。同じ判別式指数・導手指数でも局所Tamagawa数は異なり得る。
<!-- solution-end -->

## 6. 次講への接続

本講で得たのは、最小モデルの退化が成分群を作り、有限体上で固定された成分の個数が精密BSD式の局所因子になるという道筋です。次講では分裂乗法的還元を局所体の乗法群の商によって表示し、成分の番号を付値から直接計算します。
