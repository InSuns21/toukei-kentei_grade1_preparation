# RHP46 可約残余表現・階数3と階数4の保型性

前提：[RHP26 階数4の例外的Galois表現](../RHP26/index.md)、[RHP27 古典的保型点](../RHP27/index.md)、[RHP45 指標の分離とSelmer窓の局所条件](../RHP45/index.md)。

## 1. 保型点を見つけることと、その近傍を調べること

[前講の重複度を含む付値予算](../RHP45/index.md#prop-rhp45-multiplicity-budget) で扱った OneChar では跡の差による局所消失群の長さ評価が入力でした。その根拠には、指定された残余表現の変形を調べ、変形環の成分に保型形式から来る点を供給し、さらにそこで許容された一次変形が消えることを示す議論があります。

保型性は、Galois表現が適切な保型表現に付随するという性質です。尖点的とは保型形式の真の放物型部分群に沿う定数項が消える条件です。正則代数的とは無限素点の代数的重みが正則（対応するHodge次数が相異なる）である条件です。これらは単に行列の跡が一致するという条件より強いものです。

本講では、残余表現から特性零の点へ移る際の環の論理、階数の違い、有限個の跡による剛性の検出、二つの異なるSelmer消失入力を順に整理します。

## 2. 残余表現と一次変形の係数

[RHP24の一次変形と随伴作用の第1コホモロジー](../RHP24/index.md#thm-rhp24-tangent)では、表現の変形を行列値の余サイクルとして記述しました。残余表現は整数係数の表現を極大イデアルで還元した表現です。可約とは零と全体以外の不変部分空間が存在することです。ここでは可約な残余表現の特に単純な対角模型を使います。

$n$ 次元空間の基底を $e_1,\ldots,e_n$ とし、指標 $\alpha_i$ は各基底直線の作用を表す群準同型です。随伴作用とは表現 $r$ による線形作用素の共役作用です。

行列単位 $E_{ij}$ は $e_j$ を $e_i$ に送り、他の基底ベクトルを零に送る行列です。

<a id="prop-rhp46-adjoint-weights"></a>

<!-- formal-statement-start -->
> **命題（対角表現の随伴指標）**
>
> 体 $k$、群 $G$、指標 $\alpha_i:G\to k^\times$ ($1\le i\le n$) による対角表現 $r$ を取る。$n\times n$ 行列空間に共役作用 $X\mapsto r(g)Xr(g)^{-1}$ を入れると、行列単位 $E_{ij}$ が張る直線の指標は $\alpha_i\alpha_j^{-1}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

左右から対角行列を掛け、行と列の倍率を分けます。

<!-- proof-start -->
### 証明

$E_{ij}$ は $(i,j)$ 成分だけが1の行列です。左乗算 $r(g)E_{ij}$ は第 $i$ 行を $\alpha_i(g)$ 倍し、右乗算 $E_{ij}r(g)^{-1}$ は第 $j$ 列を $\alpha_j(g)^{-1}$ 倍します。従って

$$
r(g)E_{ij}r(g)^{-1}
=\alpha_i(g)\alpha_j(g)^{-1}E_{ij}.
$$

任意の行列 $X=(x_{ij})$ は $\sum_{i,j}x_{ij}E_{ij}$ と一意に展開できるので、各基底直線の指標を求めることで全行列空間の作用が分かります。
<!-- proof-end -->

階数3の $\Psi,1,\Psi^{-1}$ では、行 $i$・列 $j$ に対して $\alpha_i\alpha_j^{-1}$ を入れると、各行列単位の指標は次の表になります（1は自明指標）。

$$
\begin{pmatrix}
1&\Psi&\Psi^2\\
\Psi^{-1}&1&\Psi\\
\Psi^{-2}&\Psi^{-1}&1
\end{pmatrix}.
$$

対角成分3個の指標が1、非対角6個の内訳は $\Psi$ が2、$\Psi^{-1}$ が2、$\Psi^2,\Psi^{-2}$ が各1です。ここで冪が指標として一致する場合も、行列単位の個数は変わりません。実際の極性や局所旗（表現空間の入れ子の不変部分空間）を保つ変形では、この全随伴空間から条件に適合する部分だけを取ります。

階数4の相似因子付き表現では [交代形式に関する随伴射影](../RHP26/index.md#prop-rhp26-adjoint-projection) の制約が加わります。標数が2でない体で、標準交代形式の行列を

$$
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix}
$$

とします。ここで $I_2$ は2次単位行列、上付き $\mathsf T$ は転置です。[階数4の相似因子つきGalois表現](../RHP26/index.md#def-rhp26-similitude) の交代形式は基底座標 $u,v$ に対し $u^{\mathsf T}Jv$ です。

相似因子を固定して $I_4+\epsilon X$（$\epsilon^2=0$）で変形するには、形式を保つ必要があります。実際、

$$
(I_4+\epsilon X)^{\mathsf T}J(I_4+\epsilon X)
=J+\epsilon(X^{\mathsf T}J+JX).
$$

従って一次の条件は $X^{\mathsf T}J+JX=0$ です。$X$ を2次正方行列のブロック $A,B,C,D$ に分けると、

$$
X^{\mathsf T}J=
\begin{pmatrix}-C^{\mathsf T}&A^{\mathsf T}\\-D^{\mathsf T}&B^{\mathsf T}\end{pmatrix},
\qquad
JX=\begin{pmatrix}C&D\\-A&-B\end{pmatrix}.
$$

よって

$$
X^{\mathsf T}J+JX=
\begin{pmatrix}C-C^{\mathsf T}&A^{\mathsf T}+D\\-D^{\mathsf T}-A&B^{\mathsf T}-B\end{pmatrix}.
$$

従って $D=-A^{\mathsf T}$、$B=B^{\mathsf T}$、$C=C^{\mathsf T}$ です。$A$ は任意の2次正方行列、対称な $B,C$ は各々二つの対角成分と一つの非対角成分を自由に指定できます。自由成分は $4+3+3=10$ 個であり、階数3の全随伴空間の9次元と同一ではありません。

## 3. 変形環と成分伝播

変形環は指定された残余表現、局所条件などを満たす持上げを記録する環です。一方、行列式法則を記録する環は、必ずしも同じ表現の変形環と同一ではありません。Newton–Thorne [arXiv:1912.11265v3](https://arxiv.org/abs/1912.11265) の導入でも、残余表現が絶対既約の場合と可約の場合で擬変形との比較が異なることが説明されています。絶対既約とは係数体を代数閉包まで拡大しても既約であることです。

保型形式のHecke固有値を記録する環への写像の核を $J$ とします。点を表す体への準同型の核 $\mathfrak p$ が $J$ を含むだけでは、その点を含む全成分の一般点でも $J$ が消えるとは言えません。

ここで必要となる条件を局所環の言葉で表します。特に冪零元（ある正整数乗が零となる元）を集めた零根基と、零イデアルを区別します。ここでの可換環は単位元を持つとします。

素イデアルとは商が整域となる真のイデアルであり、点を含む成分は [RHP26の成分鎖による保型性の伝播](../RHP26/index.md#prop-rhp26-component-chain) で扱ったように最小素イデアルで表されます。

環 $B$ の素イデアル $\mathfrak p$ での局所化 $B_{\mathfrak p}$ は $\mathfrak p$ の外の元を可逆にした環です。

<a id="def-rhp46-component-condition"></a>

<!-- formal-statement-start -->
> **定義（点における成分消失条件）**
>
> 可換環 $B$、イデアル $J$、素イデアル $\mathfrak p$ を取り $J\subseteq\mathfrak p$ とする。$\mathfrak p$ に含まれる全ての素イデアル $\mathfrak q$ に対して $J\subseteq\mathfrak q$ となるとき、$J$ は $\mathfrak p$ で成分消失条件を満たすという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp46-component-condition -->
**定義の確認**

体 $k$ と $B=k[t]/(t^2)$ を取ります。以下では $t$ は多項式変数の剰余類も表し、$(t)$ はその生成するイデアルです。

唯一の素イデアルは $\mathfrak p=(t)$ です。実際、$t^2=0$ なので全素イデアルは $t$ を含み、$B/(t)=k$ より $(t)$ 自身が素イデアルです。

$J=(t)$ は $\mathfrak p$ に含まれ、$\mathfrak p$ 以下の素イデアルはそれ一つなので条件を満たします。しかし $J\ne0$ です。
<!-- definition-example-end -->

<a id="prop-rhp46-local-nilradical"></a>

<!-- formal-statement-start -->
> **命題（成分消失と局所零根基）**
>
> 可換環 $B$、$J\subseteq\mathfrak p$ を満たすイデアル $J$ と素イデアル $\mathfrak p$ に対し、$J$ が $\mathfrak p$ で成分消失条件を満たすことと、$JB_{\mathfrak p}$ が $B_{\mathfrak p}$ の零根基（冪零元全体）に含まれることは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

局所化の素イデアル対応で全素イデアルの共通部分を求めます。

<!-- proof-start -->
### 証明

[点における成分消失条件](#def-rhp46-component-condition) の量化を局所化で移します。$S=B\setminus\mathfrak p$ とします。$S$ と交わらない素イデアル $\mathfrak q$ はちょうど $\mathfrak q\subseteq\mathfrak p$ であり、その拡大 $S^{-1}\mathfrak q$ が局所環の素イデアルに対応します。

逆向きは縮約です。拡大は分数 $b/s$（$b\in\mathfrak q,s\in S$）全体、縮約は局所環の素イデアルの逆像です。元の環での素イデアルへの所属は、

$$
b/1\in S^{-1}\mathfrak q
\ \Longrightarrow\ \exists s\in S,\ sb\in\mathfrak q
\ \Longrightarrow\ b\in\mathfrak q
$$

と確かめられます。最後の含意は $s\notin\mathfrak q$ と素性によります。逆に局所環の素イデアルへの所属は、分母が単元なので分子の所属と同値です。これで互いに逆となることが確かめられます。

従って全ての $\mathfrak q\subseteq\mathfrak p$ に $J$ が含まれることは、全ての局所環の素イデアルに $JB_{\mathfrak p}$ が含まれることと同値です。

全素イデアルの共通部分は零根基です。実際、冪零元は素性から全素イデアルに入ります。冪零でない元 $x$ に対しては $1,x,x^2,\ldots$ を可逆にした環が非零なので、その極大イデアルを縮約すると $x$ を含まない素イデアルが得られます。これで両方向が従います。
<!-- proof-end -->

反例として

$$
B=k[x,y]/(xy),\quad \mathfrak p=(x,y),\quad J=(x)
$$

を取ります。$\mathfrak q=(y)\subset\mathfrak p$ は素ですが $x\notin\mathfrak q$ です。二つの成分が一点で交わるだけでは伝播しません。[RHP26の成分鎖による保型性の伝播](../RHP26/index.md#prop-rhp26-component-chain)は、各辺に必要な移行条件を仮定していました。

原版の [UniversalOrdinaryDeterminantRing.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/WeilGroupCharacters/UniversalOrdinaryDeterminantRing.lean#L284-L286) の P1core は、NiceI を満たす点 $x$、その点を表す写像 $f$ があり $J\subseteq\ker f$ のとき、$\ker f$ に含まれる全素イデアルに $J$ が入るという条件です。

NiceI は局所指標の不等式 N1、既約性 TypeI、正則半単純元の稠密性 N3、捻り付きの行列絡作用素の消失 N4 を含みます。NiceE は TypeI を二つの既約ブロックに関する TypeE に取り替えた条件で、別の P2core の仮定に現れます。

Allen–Newton–Thorne [Compositio Mathematica 156 (2020), Theorem 4.1](https://doi.org/10.1112/S0010437X20007484) は、表現変形環 $R$ の素点 $\mathfrak p$ で、商が標数 $\ell$ かつ次元1であるものを考えます。

指定されたHecke核の拡大 $J_{\mathcal S_1}R$ が $\mathfrak p$ 以下の全素イデアルに入ることを、次のような条件の下で示します。

| 確認対象 | 原典の条件と比較 |
|---|---|
| 点と環 | 表現変形環の標数 $\ell$、次元1の素点。P1core の行列式環との写像・素点対応が別途必要 |
| generic | Definition 3.7 の局所指標の相異性、同じ慣性元での関係の排除、分数体での絶対既約性 |
| 補助素点 | 指定された素点で自明な表現または不分岐でスカラーのFrobenius、位数の制約 |
| 残余像 | primitivity、Schur 条件、$\ell$ 次商を持たない条件、円分体の条件 |
| 階数 | $\ell>3$、$\ell\nmid n$。原典の設定・局所次数条件も確認する |

相異なる値という条件だけから、同じ元での関係がないことは従いません。例えば $2,4,8$ は相異なりますが $2\cdot4=8$。また剰余表現が三つあるいは四つの相異なる一次指標からなる場合、二つの絶対既約残余成分を仮定する Thorne 2015 の定理をそのまま適用できません。原典の仮定を満たす具体的な基礎体・点・局所変形型の構成が必要です。

## 4. 正則元で有限個の跡を検出する

正則半単純な行列とは、ここでは代数閉包上で相異なる固有値を持つ行列です。以下ではそのような行列を像に持つ群の元を正則元と呼びます。RegDet の役割は単一の行列式が非零だと主張することではありません。原版 [RegDet.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/TheoremsMuLinked/GaloisRepresentationTypes/RegDet.lean) の regDet は、有限次元の捻り付き行列余サイクル空間から、正則元 $\sigma$ での $\operatorname{tr}(z(\sigma)\rho(\sigma)^k)$ を線形汎関数として取り出します。有限個の正則元での全ての冪の跡条件から、全ての正則元の跡条件を復元するために有限次元性を使います。

[RHP26の正則半単純元による跡の検出](../RHP26/index.md#prop-rhp26-trace-detection)の機構を有限個の評価へ接続します。

<a id="prop-rhp46-finite-tests"></a>

<!-- formal-statement-start -->
> **命題（有限次元空間の有限跡検査）**
>
> 体 $k$ 上の有限次元ベクトル空間 $V$ と線形汎関数の族 $(f_\lambda)_{\lambda\in I}$ に対して、ある有限部分集合 $I_0\subseteq I$ が存在し、

$$
|I_0|\le\dim_k V,\qquad
\bigcap_{\lambda\in I_0}\ker f_\lambda
=\bigcap_{\lambda\in I}\ker f_\lambda
$$

> となる。
<!-- formal-statement-end -->

### 証明の見取り図

汎関数の張る部分空間の基底を元の族から選びます。

<!-- proof-start -->
### 証明

双対空間 $V^*$ の部分空間

$$
W=\operatorname{span}_k\{f_\lambda:\lambda\in I\}
$$

を取ります。零空間なら $I_0=\varnothing$ で成立します。そうでなければ非零な汎関数を一つ選び、張る空間が $W$ に一致するまで、まだ張られていない汎関数を追加します。

追加ごとに次元が1増え、$\dim W\le\dim V$ なので有限回で停止します。選んだ族の全てが $v$ で零なら任意の $f_\lambda$ はその線形結合なので $f_\lambda(v)=0$ です。逆向きは部分集合であることから従います。
<!-- proof-end -->

例えば $\rho(\sigma)=\operatorname{diag}(1,2,3)$、$z(\sigma)$ の対角成分を $u,v,w$ とすると跡条件の $k=0,1,2$ は

$$
u+v+w=0,\qquad u+2v+3w=0,\qquad u+4v+9w=0.
$$

ここで $\operatorname{tr}$ は対角成分の和です。$\rho(\sigma)^k$ は対角行列なので右乗算で第 $j$ 列が第 $j$ 固有値の $k$ 乗倍になります。従って上の三式が得られます。

第二式・第三式からそれぞれ第一式を引くと

$$
v+2w=0,\qquad 3v+8w=0
$$

です。後者から前者の3倍を引けば

$$
(3v+8w)-3(v+2w)=2w=0.
$$

標数0なら $w=0$、第二式との差から $v=0$、第一式から $u=0$ です。非対角成分はこれらの跡だけでは検出されません。全ての元での条件、共役作用、余サイクル条件をさらに使う必要があります。

regDet の実際の証明は PhiCond（余サイクル空間の有限次元性のための条件）、連続性、非自明な円分指標、TypeI、N3 を仮定し、有限個の試験元を選んでから稠密性を使い、正則元上の跡の消失を一般の元へ延長します。ここで再構成した線形代数は有限試験の部分です。余サイクルの残りの消失には同ファイルの Det.detG の仮定と結論が必要です。

## 5. 随伴消失と階数2の還元

Newton–Thorne Theorem A は、CM体上の正則代数的・尖点的・ユニタリ型（共役双対な）保型表現に付随する Galois 表現の、円分拡大上の像が同論文 Definition 2.23 の enormous 条件を満たすとき、随伴 Bloch–Kato Selmer 群の消失を示します。これは局所条件付きの一次変形を消す結果であり、まだ保型性が分からない任意の点を保型にする結果ではありません。固定稿の NiceI や N3 と enormous の条件を同一視せず、実際の像と局所条件を照合します。

原版 [AdjointLiftingOfCohomology.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/AdjointLiftingOfCohomology.lean) は HypothesesH' から AdjointLiftingTheorem を導き、CountII・CountIII を構成する経路でこれを使います。[AdjointVanishingGsp4RigidPoint.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/AdjointVanishingGsp4RigidPoint.lean) では階数4の連続表現、相似因子、制限の既約性、保型性、局所で自由加群からなる不変部分加群の旗を持つこと等から、所定の商群を通る表現と AdZero を得ます。階数4の剛性は階数2の消失の単純な繰り返しではありません。

可約な特性零の点では二次元の表現 $W$ とその二次指標捻りを扱う別経路があります。固定稿の [S4 Kato・Thorne 比較](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/literature/S4-kato-thorne.md) が参照する Kato Theorem 14.2(1) は、重み $k$ の正規化新形式、有限アーベル拡大 $F/\mathbb Q$、係数体の有限素点とGalois安定格子を取ります。

非中央の臨界捻り

$$
1\le r\le k-1,\qquad 2r\ne k
$$

に対する離散係数のSelmer群の有限性を与えます。局所条件は、係数素数の外で有理係数の不分岐類の像、係数素数の上で結晶的な類の像、無限素点で零です。これらの条件を満たす係数・格子・基礎体で適用する必要があります。

ここでは同台帳の規格化を採用し、$W\otimes\chi^{-e}$ が重み $2e+1$ の新形式に付随すると仮定します。正整数 $e\ge1$ に対し $r=e$ なら

$$
1\le e\le 2e,\qquad 2e\ne2e+1
$$

であり、整数条件を満たします。実際の係数環、局所条件、付随表現の同定は別に必要です。

有限性を有理係数の消失へ移すためには、どの写像の像が有限なのかを確かめます。次の補題はその線形代数的な部分です。

<a id="prop-rhp46-divisible-finite"></a>

<!-- formal-statement-start -->
> **命題（可除群から有限群への像）**
>
> 加法群 $D$ が可除群（任意の正整数倍写像が全射）であり、$C$ が有限アーベル群なら、任意の準同型 $h:D\to C$ は零である。
<!-- formal-statement-end -->

### 証明の見取り図

有限群の位数を倍数に選び、可除性で原像を取ります。ここで加法記法の $my$ は $y$ の $m$ 回の和です。

<!-- proof-start -->
### 証明

$m=|C|$ とすると全 $c\in C$ について $mc=0$ です。任意の $d\in D$ に対し $my=d$ となる $y\in D$ があるので、$h(d)=h(my)=mh(y)=0$ となります。
<!-- proof-end -->

有限拡大 $E/\mathbb Q_\ell$ 上の有限次元連続表現 $V$ と、Galois群の作用で保たれる整数環上の格子 $T$（$V$ を張る有限自由部分加群）を考えます。$H^1_f$ の添字 $f$ は指定した有限局所条件を課したコホモロジー群を表します。

局所条件を保つ係数の商写像から誘導された準同型

$$
H^1_f(F,V)\longrightarrow H^1_f(F,V/T)
$$

があるとします。前者は $E$ ベクトル空間なので可除です。後者が有限なら [可除群から有限群への像](#prop-rhp46-divisible-finite) により写像は零です。

ただしこの一回の零写像だけから前者の消失は従いません。余サイクル $c$ の $\ell^{-n}c$ をすべて写して零となるなら、各 $n$ である $v_n\in V$ により

$$
c(g)-(gv_n-v_n)\in\ell^nT
$$

を全 $g$ に対して満たすようにできます。実際、$\ell^{-n}c$ の還元が境界なら、その境界を $V$ に持ち上げて $\ell^n$ 倍します。

ここで $g$ は絶対Galois群 $G_F$ の元、$n$ は正整数、$v_n$ は $n$ に依存する一つのベクトルです。

$T$ の基底に関する最大値ノルムを使うと、上の差のノルムはすべての $g$ に対し $|\ell|_\ell^n$ 以下なので一様に零へ収束します。

境界全体

$$
U=\{g\mapsto gv-v:v\in V\}
$$

は $V$ からの線形写像の像なので有限次元です。$U$ において各 $g$ での各座標を取り出す線形汎関数の共通核は零です。[有限次元空間の有限跡検査](#prop-rhp46-finite-tests) の線形代数を使って、有限個の座標評価だけで単射な線形写像 $U\to E^m$ を選びます。

基底を固定すると、この写像は列独立な行列であり、可逆な正方小行列を選ぶことで評価値から基底係数を連続的に復元できます。従って境界列が一様収束すれば基底係数も収束し、その極限の線形結合が境界列の極限となります。

ゆえに $c$ は自身も境界となり、有理係数の類は零です。ここでは有限拡大係数で述べ、代数閉包係数への下降と局所条件の比較は個別に行います。

また二次指標 $\theta$ が切り出す二次体を含む円分体上では、$\theta$ が自明になります。そのような有限アーベル拡大で上記のKatoの条件を満たすことを確認できれば、両捻りの制限を同じ係数で比較できます。

特に二次指標 $\theta$ が切り出す二次体上で $W$ と $W\otimes\theta$ の制限は一致します。特性0の係数では制限と余制限の合成が拡大次数倍になるので、次数2が可逆なことから制限は単射です。具体的には二次拡大 $L/F$ への制限を $\operatorname{res}$、余制限を $\operatorname{cor}$ とすれば

$$
\operatorname{cor}\operatorname{res}(u)=2u
$$

です。制限先で類が零なら $2u=0$ となり、特性0なので $u=0$ です。

従って局所条件と制限の整合を確認した上で、拡大体上の消失から元の体上の消失を導けます。逆向き（元の体上の消失から拡大体上の全類の消失）はこの単射だけでは導けません。

## 6. 階数3・4で原典を取り違えない

| 経路 | 確認すべき対象 |
|---|---|
| 三成分残余表現 | 残余指標の相異性、一次変形の比、局所条件、P1core または実際の変形環の成分伝播 |
| 階数4 | 相似因子、極性、正則な重み、既約性・拡大体への制限・保型点、随伴消失 |
| RegDet | 有限試験の選択、稠密性、余サイクルの消失 |
| Kato | 階数2の新形式への同定、非中央捻り、局所条件と離散・有理係数の橋渡し |

Adriazola の固定稿、Liu v2 Part IV、Rubinstein Step14(f) はこれらの依存を比較する入口です。S4 台帳で未照合とされる変形環の比較、原典の局所条件やHecke射影、S3 の局所大域整合は、上の代数的補題だけで閉じません。特に付随 Galois 表現を得るには、尖点性・正則性と Frobenius の向きを確認し、[RHP27の不分岐拡大でのFrobenius多項式](../RHP27/index.md#prop-rhp27-frobenius) と同じ規格化で比較します。

## 7. 演習

<a id="ex-rhp46-a1"></a>

### RHP46-A1 随伴指標

- Level: A

階数3の対角指標 $(\Psi,1,\Psi^{-1})$ に対する $E_{13},E_{21},E_{32}$ の指標を求めよ。

<!-- solution-start -->
**詳細解答**

[対角表現の随伴指標](#prop-rhp46-adjoint-weights)で行の指標を列の指標で割ります。$E_{13}$ は $\Psi/\Psi^{-1}=\Psi^2$、$E_{21}$ は $1/\Psi=\Psi^{-1}$、$E_{32}$ は $\Psi^{-1}/1=\Psi^{-1}$ です。
<!-- solution-end -->

<a id="ex-rhp46-a2"></a>

### RHP46-A2 相似因子の固定

- Level: A

標準交代形式を保つ一次変形のブロック行列 $X$ の左上ブロック $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ に対し $D$ を求めよ。

<!-- solution-start -->
**詳細解答**

第2節の [交代形式に関する随伴射影](../RHP26/index.md#prop-rhp26-adjoint-projection) の一次条件をブロックで表した式の右上 $A^{\mathsf T}+D=0$ より $D=\begin{pmatrix}-1&-3\\-2&-4\end{pmatrix}$ です。左下ブロックの条件 $-D^{\mathsf T}-A=0$ もこの代入で成立します。
<!-- solution-end -->

<a id="ex-rhp46-a3"></a>

### RHP46-A3 成分消失の反例

- Level: A

$B=k[x,y]/(xy)$、$\mathfrak p=(x,y)$、$J=(y)$ とする。成分消失条件を判定せよ。

<!-- solution-start -->
**詳細解答**

[点における成分消失条件](#def-rhp46-component-condition) を使います。まず $J\subseteq\mathfrak p$ です。$\mathfrak q=(x)$ は $B/\mathfrak q=k[y]$ が整域なので素です。

$\mathfrak q\subset\mathfrak p$ ですが $y$ の像は $k[y]$ で非零なので $y\notin\mathfrak q$。条件は成立しません。
<!-- solution-end -->

<a id="ex-rhp46-a4"></a>

### RHP46-A4 非中央捻り

- Level: A

$e=3$ のとき $k=2e+1,r=e$ に対して Kato の非中央範囲を確認せよ。

<!-- solution-start -->
**詳細解答**

$k=7,r=3$ なので $1\le3\le6$、$2r=6\ne7$ です。重みと捻りの数値条件を満たしますが、新形式や局所条件の同定はこの計算からは従いません。
<!-- solution-end -->

<a id="ex-rhp46-b1"></a>

### RHP46-B1 有限試験の選択

- Level: B

$V=\mathbb Q^3$ に対して $f_1(x,y,z)=x+y$、$f_2=y+z$、$f_3=x+2y+z$ とする。共通核を求め、不要な試験を一つ示せ。

<!-- solution-start -->
**詳細解答**

[有限次元空間の有限跡検査](#prop-rhp46-finite-tests) の証明と同じく、$f_3=f_1+f_2$ なので最初の二つで十分です。$x=-y,z=-y$ から共通核は $\{(-t,t,-t):t\in\mathbb Q\}$ です。第三試験は独立な条件を増やしません。
<!-- solution-end -->

<a id="ex-rhp46-b2"></a>

### RHP46-B2 跡の検査の限界

- Level: B

標数0の体上で $\rho=\operatorname{diag}(1,2,4)$、$Z$ の対角成分 $(u,v,w)$ に対し $\operatorname{tr}(Z\rho^k)=0$ ($k=0,1,2$) から対角成分を求め、非対角成分の反例を与えよ。

<!-- solution-start -->
**詳細解答**

対角行列 $\rho^k$ を右から掛けると第 $j$ 列が第 $j$ 固有値の $k$ 乗倍になるため、跡の条件は

$$
u+v+w=0,\qquad
u+2v+4w=0,\qquad
u+4v+16w=0.
$$

第二式・第三式からそれぞれ第一式を引くと $v+3w=0$、$3v+15w=0$。後者から前者の3倍を引くと $6w=0$。標数0で $w=v=u=0$ です。$Z=E_{12}$ なら非零ですが $Z\rho^k$ は非対角成分のみなので全ての跡が零です。
<!-- solution-end -->

<a id="ex-rhp46-b3"></a>

### RHP46-B3 局所零根基

- Level: B

$B=k[t]/(t^3)$、$J=(t^2)$、$\mathfrak p=(t)$ について、成分消失条件と $J=0$ を判定せよ。

<!-- solution-start -->
**詳細解答**

$t^3=0$ なので全ての素イデアルは $t$ を含みます。$B/(t)=k$ より唯一の素イデアルは $(t)$ です。

従って [点における成分消失条件](#def-rhp46-component-condition) により $J$ は全ての該当素イデアルに入ります。

$t^2$ は $k[t]$ で $(t^3)$ に入らないので $J\ne0$。成分消失は環の非還元部分の消失とは異なります。
<!-- solution-end -->

<a id="ex-rhp46-b4"></a>

### RHP46-B4 制限と有限性

- Level: B

標数0の体上のSelmer群 $D$ から有限群 $C$（位数9）への準同型を考える。さらに二次拡大での制限が零となったクラス $u$ があるとき、余制限との合成が2倍なら $u$ はどうなるか。

<!-- solution-start -->
**詳細解答**

[可除群から有限群への像](#prop-rhp46-divisible-finite) の証明と同じく、$D$ は体上のベクトル空間なので $d=9(d/9)$。$C$ の任意の元の9倍は零であり、写像は零です。ただしそれだけでは $D=0$ とは言えません。

二次拡大では余制限を取ると $2u=0$、特性0なので $u=0$ です。
<!-- solution-end -->

<a id="ex-rhp46-c1"></a>

### RHP46-C1 適用仮定の総合照合

- Level: C

$k$ を標数0の体とする。残余表現が三つの相異なる指標で、ある特性零の点の局所環が $k[t]/(t^2)$ と同型、Hecke核が $(t)$ に対応する模型を考える。成分消失条件、環の同一性、随伴Selmer消失、Allen–Newton–Thorne Theorem 4.1 の適用可否を個別に判定せよ。

<!-- solution-start -->
**詳細解答**

$t^2=0$ から全素イデアルが $t$ を含み、$(k[t]/(t^2))/(t)=k$ なので唯一の素イデアルは $(t)$ です。[点における成分消失条件](#def-rhp46-component-condition) は成立します。

しかし $t\ne0$ のため核は零でなく、環とHecke商の同一性は得られません。さらに $k$ が特性0なら $k$ を固定する準同型

$$
k[t]/(t^2)\longrightarrow k[\epsilon]/(\epsilon^2),\qquad t\mapsto\epsilon
$$

が存在します。$t^2$ は $\epsilon^2=0$ に写り、剰余点 $t\mapsto0$ へ還元されるため一次変形であり、$\epsilon\ne0$ なので非自明です。

実際の局所条件付き随伴Selmerとの同定がない限り、その消失は結論できません。

Theorem 4.1 の指定する点は商が標数 $\ell$ で次元1であり、この模型の特性零点とは異なります。残余成分が三つというだけでは genericity、局所型、残余像条件も検証されません。従って原典の適用は未成立です。
<!-- solution-end -->

## 8. 次講へ

次はEuler系とStickelberger関係を用い、局所条件を揃えたまま同時捻りを供給するための入力を調べます。
