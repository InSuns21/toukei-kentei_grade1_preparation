# SAC2 Koszul複体と交点の長さ

[前講の対角条件の計算](../SAC1/index.md#prop-sac1-diagonal-rr) では、切断に一つの消滅条件を加えるとEuler標数の差が現れました。今回は二つの消滅条件を同時に加えます。二つの値を自由に指定できない点を見つける評価写像と、二つの方程式の関係まで記録するKoszul複体を比較します。

[原稿I §1.1](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex) は曲線の二つのグラフの交点を、このような評価写像と四項差で調べています。以下は古典的な加群・層の計算であり、原稿が構成する算術切断の複体そのものではありません。

## 1. 二つの評価の差を取る

体 $k$ 上の局所環 $R=k[t]_{(t)}$ を考えます（[局所化](../../AG/AG1-04/index.md#def-ag1-04-localization)）。下付きの $(t)$ は、定数項が非零の多項式を分母に許すことを表します。従って $u\in R$ の原点での値 $u(0)$ が定まります。

第一の座標を $x$ とし、二つのグラフを $x=u(t)$、$x=v(t)$ で表します。$u,v\in R$ とします。一次式 $a+bx$ の係数対を二つの値に送ると、

$$
E_{u,v}:R^2\longrightarrow R^2,\qquad
(a,b)\longmapsto(a+bu,a+bv)
$$

となります。二つの値 $(c,d)$ が指定可能であるためには、差 $d-c$ が $(v-u)$ の倍数でなければなりません。逆に $d-c=b(v-u)$ なら $a=c-bu$ とおけば両方の値を実現できます。

グラフの交点の長さを数えるには、局所環で方程式を二つとも零にした商を使います。[孤立交点の局所交叉重複度](../../AG/AG3-13/index.md#def-ag3-13-local-intersection) と [一次元Noether局所整域の商の長さ](../../CYC/CYC1/index.md#lem-cyc1-length) がこの数え方の基礎です。

$u(0)=v(0)=0$ とし、$v-u=t^m w$（$m\ge1$、$w$ は単元）と書ける場合は

$$
R/(v-u)=R/(t^m)
$$

です。

後者の加群の長さ（組成列の単純商の個数）は $m$ です。実際、$q(t)$ の定数項 $q_0$ が非零なら $q=q_0(1+h)$ と書け、$h$ は $t$ の倍数です。商 $k[t]/(t^m)$ では $h^m=0$ なので

$$
q^{-1}=q_0^{-1}\sum_{j=0}^{m-1}(-h)^j
$$

が成り立ち、局所化で新たな元を加える必要はありません。よって $R/(t^m)\simeq k[t]/(t^m)$ の $k$-基底は $1,t,\ldots,t^{m-1}$ の剰余類です。さらに $0\le j<m$ の各段の商 $t^jR/t^{j+1}R\simeq k$ は剰余体の単純加群なので、長さも次元も $m$ になります。

一般の $R$ 上でも $\ker E_{u,v}$ は二つの値がともに零となる係数対の加群、$\operatorname{coker} E_{u,v}=R^2/\operatorname{im}E_{u,v}$ は指定した値の対を実現可能な値の対で割った商加群です。剰余類であることと、個々の座標の値とは区別します。

<a id="prop-sac2-evaluation-cokernel"></a>

<!-- formal-statement-start -->
> **命題（二点評価の余核）**  
> $R$ を単位元を持つ可換環、$u,v\in R$ とする。$E_{u,v}:R^2\to R^2$ を $(a,b)\mapsto(a+bu,a+bv)$ とすると

$$
\operatorname{coker}E_{u,v}\simeq R/(v-u),\qquad
\ker E_{u,v}\simeq\operatorname{Ann}_R(v-u).
$$

> ここで $\operatorname{Ann}_R(w)=\{b\in R\mid bw=0\}$ は $w$ を零化する元の集合である。
<!-- formal-statement-end -->

### 証明の見取り図

係数を $(a+bu,b)$ に変え、値を $(c,d-c)$ に変えると、評価写像の第一成分は恒等写像になり、第二成分だけが残ります。

<!-- proof-start -->
### 証明

始域の変換 $T(a,b)=(a+bu,b)$ の逆は $(s,b)\mapsto(s-bu,b)$ です。終域の変換 $U(c,d)=(c,d-c)$ の逆は $(c,e)\mapsto(c,c+e)$ です。従って両者は任意の可換環上で可逆です。

$$
UE_{u,v}T^{-1}(s,b)=(s,b(v-u)).
$$

第一成分は恒等写像で、第二成分は $v-u$ による乗法です。その核は $(0,b)$ で $b(v-u)=0$ を満たすもの、余核は第二成分の商 $R/(v-u)$ です。変換を戻すと、元の係数座標と値の座標での同型はそれぞれ

$$
\begin{aligned}
\operatorname{Ann}_R(v-u)&\longrightarrow\ker E_{u,v},& b&\longmapsto(-bu,b),\\
\operatorname{coker}E_{u,v}&\longrightarrow R/(v-u),& [(c,d)]&\longmapsto[d-c].
\end{aligned}
$$

です。後者は実現可能な値の差が $(v-u)$ の倍数であることから代表元の選択によらず、逆は $[e]\mapsto[(0,e)]$ です。
<!-- proof-end -->

$R=k[t]_{(t)}$、$u=0,v=t^2$ の例では $E(a,b)=(a,a+bt^2)$ で、余核を $R/(t^2)$ と同一視したときの $k$-基底は $[1],[t]$ で、元の値の対では $[(0,1)],[(0,t)]$ に対応します。

$R$ は整域で $t^2\ne0$ なので核は零です。

グラフ $x=0,x=t^2$ は原点で接しており、[局所交叉重複度](../../AG/AG3-13/index.md#def-ag3-13-local-intersection) は

$$
\dim_k k[x,t]_{(x,t)}/(x,x-t^2)
=\dim_k R/(t^2)=2
$$

です。$v=t$ なら長さ1で横断的な交点、$v=0$ なら二つのグラフが一致して余核は有限長になりません。

## 2. 二つの方程式の関係を複体にする

評価写像の余核は指定できない値の情報を残します。今度は局所環 $A$ 上で二つの方程式 $f,g$ を同時に課す商 $A/(f,g)$ を調べます。写像 $(a,b)\mapsto fa+gb$ の核には $(-g,f)$ が入ります。この関係とそれ以外の関係を区別するために、一つ前の項を付けます。

ここでは次数が $-2,-1,0$ と増える [余鎖複体](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-complex) として書きます。$d^i$ は次数 $i$ の加群から次数 $i+1$ の加群への $A$-線形写像であり、上付きの整数はべき乗でも通常の微分の回数でもありません。余鎖複体の条件はすべての次数で $d^{i+1}\circ d^i=0$ となることです。

<a id="def-sac2-two-element-koszul"></a>

<!-- formal-statement-start -->
> **定義（二元Koszul複体）**  
> 単位元を持つ可換環 $A$ と $f,g\in A$ に対し、次数 $-2,-1,0$ にそれぞれ $A,A^2,A$ を置き、微分を

$$
K_A(f,g):\quad A\xrightarrow{d^{-2}}A^2
\xrightarrow{d^{-1}}A
$$

$$
d^{-2}(c)=(-gc,fc),\qquad d^{-1}(a,b)=fa+gb
$$

> とする。他の次数は零とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-sac2-two-element-koszul -->
**定義の確認**。 $A=k[x,t]$（$k$ は体）、$f=x,g=t$ とします。自由加群 $A^2$ の標準基底を $e_1,e_2$ とします。基底の像を $d^{-1}(e_1)=x$、$d^{-1}(e_2)=t$ と定めると、$A$-線形性から

$$
d^{-1}(ae_1+be_2)=xa+tb
$$

です。前の写像は

$$
d^{-2}(c)=-tc\,e_1+xc\,e_2
$$

となります。どちらも指定された始域・終域を持ち、係数倍と和を保つ $A$-線形写像です。合成は

$$
d^{-1}(d^{-2}(c))=x(-tc)+t(xc)=0.
$$

一般の可換環でも $-fgc+gfc=0$ であり、他の次数では一方の写像が零なので合成は零です。これで余鎖複体の全条件を確認できました。末尾の像は $xA+tA=(x,t)$、商は $A/(x,t)\simeq k$ です。
<!-- definition-example-end -->

[コホモロジーの定義](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cohomology) に従うと、

$$
\begin{aligned}
H^0(K)&=A/(f,g),\\
H^{-1}(K)&=\ker d^{-1}/\operatorname{im}d^{-2},\\
H^{-2}(K)&=\{c\mid fc=gc=0\}.
\end{aligned}
$$

ここで $(f,g)$ が商環の分母に現れるときは生成イデアルを指します。負次数のコホモロジーを零にするには、追加の条件が必要です。

[正則列](../../CYC/CYC7/index.md#def-cyc7-regular-sequence) の長さ2の場合は、$(f,g)$ が真のイデアルで、$f$ が $A$ 上の非零因子、$g$ が $A/(f)$ 上の非零因子であることです。

<a id="thm-sac2-regular-koszul"></a>

<!-- formal-statement-start -->
> **定理（二元正則列のKoszul分解）**  
> $A$ を単位元を持つ可換環とし、$(f,g)$ を正則列とする。二元Koszul複体の負次数のコホモロジーは零であり、零次は $A/(f,g)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

$fa+gb=0$ をまず $f$ で割った商で見ます。商で $g$ が非零因子なので、$b$ 自体が $f$ の倍数になります。その後で $f$ の非零因子性を使います。

<!-- proof-start -->
### 証明

$d^{-2}(c)=0$ なら $fc=0$。$f$ は非零因子なので $c=0$、従って $H^{-2}=0$ です。

$(a,b)\in\ker d^{-1}$ なら $fa+gb=0$。$A/(f)$ で読むと $\bar g\bar b=0$ です。正則列の条件から $\bar b=0$、従って $b=fc$ となる $c\in A$ があります。元の式へ戻せば

$$
f(a+gc)=0.
$$

$f$ の非零因子性から $a=-gc$。よって $(a,b)=(-gc,fc)=d^{-2}(c)$ です。逆包含は微分の合成が零であることから従います。これで $H^{-1}=0$ です。末尾の像は $(f,g)$ なので $H^0=A/(f,g)$ です。
<!-- proof-end -->

たとえば $A=k[x,t]_{(x,t)}$、$f=x,g=x-t^3$ とします。ここで下付きの $(x,t)$ は原点の極大イデアルでの局所化です。

$A$ は整域なので $x$ は非零因子。$A/(x)\simeq k[t]_{(t)}$ で $g$ の像は $-t^3$ という非零元なので非零因子です。

商は $k[t]_{(t)}/(t^3)$ で零環でなく、正則列の全条件が成立します。従って [二元正則列のKoszul分解](#thm-sac2-regular-koszul) により複体の零次だけに長さ3が残ります。

## 3. Torで失敗した単射を記録する

整数加群のTorは [ATOP29のTorの定義](../../../幾何系/ATOP/ATOP29/index.md#def-atop29-tor) で学びました。ここでは係数環を一般の可換環 $A$ に変えます。固定した $A$ 加群 $N$ に対し $M\mapsto M\otimes_A N$ は加法的右完全関手です。

実際、

$$
M'\to M\to M''\to0
$$

が完全なら、$M''$ は像で割った商です。テンソル積の双線形関係により

$$
M''\otimes_A N\simeq
(M\otimes_A N)/\operatorname{im}(M'\otimes_A N\to M\otimes_A N).
$$

これが右完全性を表します。

すべての加群には自由加群からの全射が存在するため、核に対してもこれを繰り返せば [射影分解](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-projective-resolution) の特別な場合である自由分解を作れます。

この関手の [左導来関手](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-derived-functor) が $\operatorname{Tor}_i^A(M,N)$ です。すなわち $M$ の自由分解 $P^\bullet$ を非正次数に置いて $H^{-i}(P^\bullet\otimes_A N)$ を取ります。[導来関手の選択独立性](../../../基礎論系/CATB/CATB7-05/index.md#thm-catb7-05-derived-well-defined) により、自由分解の選択によらない同型類が定まります。

<a id="prop-sac2-principal-tor"></a>

<!-- formal-statement-start -->
> **命題（主イデアル商のTor計算）**  
> $A$ を単位元を持つ可換環、$f$ を $A$ 上の非零因子、$N$ を $A$ 加群とする。このとき

$$
\begin{aligned}
\operatorname{Tor}^A_0(A/(f),N)&\simeq N/fN,\\
\operatorname{Tor}^A_1(A/(f),N)&\simeq\{n\in N\mid fn=0\},
\end{aligned}
$$

> かつ $i\ge2$ のTorは零である。
<!-- formal-statement-end -->

### 証明の見取り図

$A/(f)$ の二項自由分解にテンソル積を適用します。もともと単射だった乗法が $N$ 上で単射でなくなる可能性を、一次のTorが測ります。

<!-- proof-start -->
### 証明

$f$ は非零因子なので $0\to A\xrightarrow{\cdot f}A\to A/(f)\to0$ は完全です。左二項は自由加群ですから、次数 $-1,0$ の自由分解として使えます。$A\otimes_A N\simeq N$ の同型 $a\otimes n\mapsto an$ で書けば、テンソル後の複体は

$$
N\xrightarrow{\cdot f}N
$$

です。零次コホモロジーは余核 $N/fN$、負一次は核 $\{n\mid fn=0\}$、他の項は零です。[左導来関手の定義](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-derived-functor) に従って添字の符号を反転させれば主張になります。
<!-- proof-end -->

整数 $m\ge1$ に対し

$$
A=k[x,t]_{(x,t)},\qquad f=x,\qquad
g=x-t^m,\qquad N=A/(g)
$$

とします。$N\simeq k[t]_{(t)}$ では $x$ の作用は $t^m$ です。これは非零因子なので一次のTorは零、零次は $k[t]/(t^m)$ です。

[二元正則列のKoszul分解](#thm-sac2-regular-koszul) でも同じ結果を得ます。$f=x$ は非零因子で、商 $A/(x)\simeq k[t]_{(t)}$ で $g$ は $-t^m$ という非零因子です。二つの元で割った商は非零なので正則列になり、負次数は消え、長さ $m$ の同じ商を得ます。

対照的に $g=x$ とすれば $N=A/(x)$ で $x$ は零として作用します。零次・一次のTorがともに $N$ となり、有限の孤立交点長は得られません。

## 4. 有限環へ移したとき

切断や合同条件の有限段階では、環そのものが整域でない場合もあります。整数 $n\ge1$ と体 $k$ を取り $B_n=k[t]/(t^n)$ とします。

$0\le m\le n$ のとき、乗法 $\mu_m:b\mapsto t^mb$ を考えます。その像と核は

$$
\begin{aligned}
\operatorname{im}\mu_m&=\operatorname{span}_k\{t^m,\ldots,t^{n-1}\},\\
\ker\mu_m&=\operatorname{span}_k\{t^{n-m},\ldots,t^{n-1}\}
\end{aligned}
$$

です（空の範囲は零空間）。実際 $b=\sum_{j=0}^{n-1}b_jt^j$ に $t^m$ を掛けると、$j+m\ge n$ の項だけが零になるためです。

従って [二点評価の余核](#prop-sac2-evaluation-cokernel) で $u=0,v=t^m$ とした場合、$B_n^2$ 上の評価の核と余核は共に $k$-次元 $m$ です。

例えば $n=5,m=2$ なら核は $b\in kt^3+kt^4$ に対応し、余核は $1,t$ に対応します。

同じ現象を、非零因子 $t^m$（$m\ge1$）を持つ $A=k[t]$ の上のTorとして読むと、[主イデアル商のTor計算](#prop-sac2-principal-tor) により $\operatorname{Tor}^A_0(A/(t^m),B_n)$ と $\operatorname{Tor}^A_1(A/(t^m),B_n)$ は共に次元 $m$ です。

$A$ 上のTorと $B_n$ 上のTorは異なる関手です。特に $t^m$ が $B_n$ 上の零因子なら、$0\to B_n\xrightarrow{\cdot t^m} B_n$ は完全ではないため、これを自由分解とは呼べません。

有限環の加群の次元には、もう一つ重要な検算があります。有限次元の複体 $C^{-2}\to C^{-1}\to C^0$ の次元の交代和は、そのコホモロジーの交代次元和と等しいことです。

$d^i:C^i\to C^{i+1}$ を微分とし、$Z^i=\ker d^i$、$B^i=\operatorname{im}d^{i-1}$ と置きます。既習の [余鎖複体のコホモロジー](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cohomology) により $H^i=Z^i/B^i$ なので、

$$
\dim C^i=\dim Z^i+\dim B^{i+1}
=\dim H^i+\dim B^i+\dim B^{i+1}.
$$

隣接する次数の $B^i$ が交代和で打ち消し合います。

例として [二元Koszul複体](#def-sac2-two-element-koszul) $K_{B_n}(t^m,0)$（$1\le m\le n$）を計算します。微分とその核・像は

$$
\begin{aligned}
d^{-2}(c)&=(0,t^mc),& d^{-1}(a,b)&=t^ma,\\
\ker d^{-1}&=\operatorname{Ann}_{B_n}(t^m)\oplus B_n,&
\operatorname{im}d^{-2}&=0\oplus t^mB_n.
\end{aligned}
$$

第一成分は商を取っても変わらず、第二成分だけを $t^mB_n$ で割ります。よって

$$
\begin{aligned}
H^{-2}&=\operatorname{Ann}_{B_n}(t^m),\\
H^{-1}&\simeq\operatorname{Ann}_{B_n}(t^m)\oplus B_n/t^mB_n,\\
H^0&=B_n/t^mB_n.
\end{aligned}
$$

次元は順に $m,2m,m$。交代和は $m-2m+m=0$ で、項の交代和 $n-2n+n=0$ と一致します。零次の商だけを取り出すと長さ $m$ ですが、それを複体全体のEuler標数と同一視できません。

## 5. 二つの消滅条件の四項差

滑らかな射影曲面 $S$ 上の二つの有効Cartier因子 $P,Q$（[Cartier因子](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor) の局所方程式が正則な非零因子であるもの）を取り、交点が有限で共通成分を持たず、交点でその局所方程式が正則列になると仮定します。交点スキーム $Z=P\cap Q$ は局所方程式二つで切った閉部分を表します。二つの方程式で割った局所商環の長さを数えます。一方の因子が整曲線である場合は、[有効Cartier因子との交叉の局所長表示](../../CYC/CYC5/index.md#prop-cyc5-local-length) でも同じ局所長が交点の係数になります。代数閉体上なら各閉点の剰余体は $k$ なので、その和は有限次元の切断の次元になります。

<a id="prop-sac2-four-term"></a>

<!-- formal-statement-start -->
> **命題（二つの正則な消滅条件の四項差）**  
> $k$ を代数閉体、$S$ を $k$ 上の滑らかな射影整曲面、$P,Q$ を有効Cartier因子とする。$Z=P\cap Q$ は有限スキームで、各交点で両因子の局所方程式は正則列とする。任意のCartier因子 $D$ について

$$
\chi(D)-\chi(D-P)-\chi(D-Q)+\chi(D-P-Q)
=\sum_{z\in Z}\ell_{\mathcal O_{S,z}}(\mathcal O_{Z,z}).
$$

> ただし $\chi(E)=\chi(S,\mathcal O_S(E))$、$\ell$ は加群の組成長であり、右辺の和は $Z$ の閉点について取る。
<!-- formal-statement-end -->

### 証明の見取り図

一つの消滅条件を引く操作を二回行い、二つの条件の重複を足し戻します。この加減が成り立つ理由は、局所Koszul複体が正則列の仮定により余分な負次数のコホモロジーを持たないことです。

<!-- proof-start -->
### 証明

$P,Q$ の局所方程式 $f,g$ を選びます。$D$ による可逆層の局所基底で書くと、次の列の非自明な三項は [二元正則列のKoszul分解](#thm-sac2-regular-koszul) です。

$$
\begin{gathered}
0\to\mathcal O_S(D-P-Q)
\xrightarrow{(-g,f)}
\mathcal O_S(D-P)\oplus\mathcal O_S(D-Q)\\
\xrightarrow{(f,g)}
\mathcal O_S(D)\to\mathcal O_Z(D)\to0.
\end{gathered}
$$

ここで写像の $f,g$ はそれぞれ因子の標準切断による乗法を局所基底で表示したものです。$\mathcal O_Z(D)$ は $\mathcal O_S(D)$ の $Z$ への制限を閉埋込みで直像した層として書いています。

交点以外では少なくとも一つが単元です。$fa+gb=0$ を満たす係数対を考えます。$f$ が単元なら

$$
c=f^{-1}b,\qquad a=-f^{-1}gb=-gc
$$

と取れます。また $g$ が単元なら

$$
c=-g^{-1}a,\qquad b=-g^{-1}fa=fc
$$

と取れます。いずれも $(a,b)=d^{-2}(c)$ です。どちらの場合も一方の成分が単元による乗法なので $d^{-2}$ は単射で、生成イデアルは環全体となるため末尾の商も零です。

よって全ての点の茎で完全であり、[茎による完全性の判定](../../AG/AG3-07/index.md#thm-ag3-07-exact-stalks) から層として完全です。

中央の写像の像を $\mathcal I$ とおき、二つの短完全列へ分けます。[層コホモロジーの長完全列](../../AG/AG3-08/index.md#thm-ag3-08-long-exact) によるEuler標数の加法性から、

$$
\begin{aligned}
\chi(D-P)+\chi(D-Q)&=\chi(D-P-Q)+\chi(\mathcal I),\\
\chi(D)&=\chi(\mathcal I)+\chi(\mathcal O_Z(D)).
\end{aligned}
$$

第一式で $\chi(\mathcal I)$ を消去すると、四項差は $\chi(\mathcal O_Z(D))$ です。

前講の [閉埋込みの直像のコホモロジーの計算](../SAC1/index.md#prop-sac1-diagonal-rr) と同じく、分離スキーム $S$ の有限アフィン被覆を $Z$ へ制限したČech複体で、このEuler標数は $Z$ 上の制限層のものと一致します。

$Z$ は $k$ 上の有限スキームなのでアフィンで、[準連接層のアフィン消滅](../../AG/AG3-08/index.md#thm-ag3-08-affine-vanishing) により $Z$ 上の高次群は零です。

有限個の閉点の局所Artin環の積として $Z$ の座標環を分解できます。可逆層は各局所環上で階数1の自由加群であるため、その切断の次元は局所環の次元の和です。剰余体は $k$ なので各次元は組成長に等しく、右辺が得られます。
<!-- proof-end -->

[前講の射影直線の積のEuler標数](../SAC1/index.md#prop-sac1-product-p1) により、$S=\mathbb P^1\times\mathbb P^1$、$P=V$、$Q=H$ の場合は四項差が1でした。局所座標では二つの方程式が $x,y$ となり、商は $k[x,y]_{(x,y)}/(x,y)\simeq k$。局所長も1です。交点で一方がもう一方と一致するなど正則列の条件が壊れた場合、負次数のコホモロジーが残り得ます。第4節の有限環はこの失敗の具体例です。

原稿Iの Corollary 13.10（Length of the double slot）は、二軸上の二つの所定の消滅条件に対応する複体の長さを扱います。古典的な四項差と発想は共通しますが、原稿では算術的な長さ、許される消滅条件と接触の仮定、次数の消滅を別途構成・証明します。本講のKoszul分解はその準備であり、原稿の系を証明したものではありません。

## 6. 演習

### A1. 評価の可逆変換

$R=k[t]_{(t)}$、$u=t,v=t+t^3$ とする。評価写像の核・余核と余核の長さを求めよ。

- Level: A
- ID: SAC2-A1

<!-- solution-start -->
**詳細解答。** [二点評価の余核](#prop-sac2-evaluation-cokernel) で $v-u=t^3$ です。$(c,d)\mapsto d-c$ を取れば第二成分は $bt^3$ となるため余核は $R/(t^3)$ です。

値の対の剰余類 $[(0,1)],[(0,t)],[(0,t^2)]$ が $k$-基底で、長さ3。

$R$ は整域で $t^3\ne0$ なので $bt^3=0$ は $b=0$、第一成分から $a=0$、核は零です。
<!-- solution-end -->

### A2. 局所交点の計算

$A=k[x,t]_{(x,t)}$ で $(f,g)=(x-t,x-t-t^2)$ が正則列であることを確かめ、$H^i(K_A(f,g))$ を求めよ。

- Level: A
- ID: SAC2-A2

<!-- solution-start -->
**詳細解答。** $f=x-t$ は整域 $A$ の非零元です。$A/(f)\simeq k[t]_{(t)}$ では $g=-t^2$ となり非零因子。商 $A/(f,g)\simeq k[t]_{(t)}/(t^2)$ は零でないので生成イデアルは真です。

従って [二元正則列のKoszul分解](#thm-sac2-regular-koszul) から $H^0=k[t]_{(t)}/(t^2)$、他の次数は零。長さは2です。
<!-- solution-end -->

### A3. Torの添字

$A=k[t]$、$M=A/(t^2)$、$N=A/(t^5)$ とする。$\operatorname{Tor}_i^A(M,N)$ の次元と代表元を求めよ。

- Level: A
- ID: SAC2-A3

<!-- solution-start -->
**詳細解答。** $t^2$ は $A$ の非零因子なので [主イデアル商のTor計算](#prop-sac2-principal-tor) が適用できます。

$N$ の基底 $1,t,t^2,t^3,t^4$ へ $t^2$ を掛けると $t^2,t^3,t^4,0,0$。零次の商の基底は $1,t$、一次の核の基底は $t^3,t^4$ で両次元は2。

他の次数は分解に項がないため零です。
<!-- solution-end -->

### A4. 整数の合同条件

$R=\mathbb Z$ で $u=1,v=13$ とする。評価写像の余核を求め、位数と素数2での組成長を区別せよ。

- Level: A
- ID: SAC2-A4

<!-- solution-start -->
**詳細解答。** [二点評価の余核](#prop-sac2-evaluation-cokernel) から $R/(v-u)=\mathbb Z/12\mathbb Z$。位数は12です。素数2で局所化すると3は単元なので $12$ と4は同じイデアルを生成し、商は $\mathbb Z_{(2)}/4\mathbb Z_{(2)}$。部分加群 $2\mathbb Z_{(2)}/4\mathbb Z_{(2)}$ とその商はそれぞれ $\mathbb F_2$ なので組成長は2です。位数12を長さ12と読んではいけません。
<!-- solution-end -->

### B1. 同じ方程式を二度課す

$A=k[t]$、$f=g=t$ とする。Koszul複体の全コホモロジーを求め、正則列の定義にある二つの単射条件のうち、どちらが破れるか説明せよ。

- Level: B
- ID: SAC2-B1

<!-- solution-start -->
**詳細解答。** [二元Koszul複体](#def-sac2-two-element-koszul) の $f=g=t$ では $d^{-2}(c)=(-tc,tc)$ は $A$ が整域なので単射です。従って負二次は零です。

$d^{-1}(a,b)=t(a+b)$ の核と前の微分の像は

$$
\begin{aligned}
\ker d^{-1}&=\{(a,-a):a\in A\},\\
\operatorname{im}d^{-2}&=\{(-tc,tc):c\in A\}.
\end{aligned}
$$

核を $A$ と同一視する写像 $(a,-a)\mapsto a$ の下で像は $tA$ に対応します。従って

$$
H^{-1}\simeq A/(t),\qquad H^0=A/(t,t)=A/(t).
$$

$A/(f)=A/(t)$ 上で $g$ は零として作用するため、[正則列](../../CYC/CYC7/index.md#def-cyc7-regular-sequence) の第二の単射性が失われました。
<!-- solution-end -->

### B2. 有限環の全次数

$B_6=k[t]/(t^6)$ 上で $K_{B_6}(t^4,0)$ の全コホモロジーの基底または代表元を示し、交代次元和を計算せよ。

- Level: B
- ID: SAC2-B2

<!-- solution-start -->
**詳細解答。** [二元Koszul複体](#def-sac2-two-element-koszul) で $f=t^4,g=0$ と置きます。微分は

$$
d^{-2}(c)=(0,t^4c),\qquad d^{-1}(a,b)=t^4a
$$

です。$t^4$ の乗法は $1,t$ を $t^4,t^5$ へ送り、それ以外を零にします。

負二次は核で基底 $t^2,t^3,t^4,t^5$。負一次の第一成分はこの核、第二成分は像 $kt^4+kt^5$ で割った商なので、基底の代表元は

$$
(t^j,0)\ (j=2,3,4,5),\qquad
(0,t^j)\ (j=0,1,2,3)
$$

です。零次の代表元は $1,t,t^2,t^3$。次元は4,8,4、交代和は $4-8+4=0$。項の次元も $6-12+6=0$ です。
<!-- solution-end -->

### B3. 四項差と負のtwist

$S=\mathbb P^1\times\mathbb P^1$、$D=-3V+2H$、$P=V,Q=H$ とする。四項のEuler標数を個別に求め、その差を局所長と照合せよ。

- Level: B
- ID: SAC2-B3

<!-- solution-start -->
**詳細解答。** [射影直線の積のEuler標数](../SAC1/index.md#prop-sac1-product-p1) によると

$$
\begin{aligned}
\chi(D)&=(-2)(3)=-6,\\
\chi(D-P)&=(-3)(3)=-9,\\
\chi(D-Q)&=(-2)(2)=-4,\\
\chi(D-P-Q)&=(-3)(2)=-6.
\end{aligned}
$$

よって四項差は $-6-(-9)-(-4)+(-6)=1$ です。

交点の局所座標を $x,y$ とすれば商環は $k[x,y]_{(x,y)}/(x,y)=k$、長さは1です。$x$ は整域上の非零因子で、商 $k[y]_{(y)}$ で $y$ も非零因子。従って [四項差の命題](#prop-sac2-four-term) の仮定を満たします。
<!-- solution-end -->

### C1. 同じ接触を三つの方法で測る

$A=k[x,t]_{(x,t)}$ で二つのグラフ $x=t,x=t+t^3$ を考える。評価の余核、局所Koszul複体、二つの主イデアル商のTorから接触の長さをそれぞれ求めよ。さらに基礎の $t$ の環を $B_5=k[t]/(t^5)$ に変えた評価では、核と余核がどう変わるか説明せよ。

- Level: C
- ID: SAC2-C1

<!-- solution-start -->
**詳細解答。** 第一に $R=k[t]_{(t)}$ で二つの評価点の差は $t^3$ なので [二点評価の余核](#prop-sac2-evaluation-cokernel) は $R/(t^3)$。基底 $1,t,t^2$ により長さ3です。核は $R$ が整域なので零です。

第二に $f=x-t,g=x-t-t^3$ と置きます。$f$ は $A$ の非零因子で $A/(f)\simeq R$ における $g$ の像は $-t^3$、非零因子です。商は零でないので正則列です。[二元正則列のKoszul分解](#thm-sac2-regular-koszul) より $H^0=A/(f,g)\simeq R/(t^3)$、負次数は零。従って長さ3です。

第三に $N=A/(g)\simeq R$ では $x=t+t^3$ なので $f=x-t$ は $t^3$ として作用します。[主イデアル商のTor計算](#prop-sac2-principal-tor) で、$\operatorname{Tor}_1^A(A/(f),N)=0$、$\operatorname{Tor}_0^A(A/(f),N)=R/(t^3)$。高次も零です。三つとも長さ3を与えます。

最後に $B_5$ では $t^3$ の乗法の像は $kt^3+kt^4$、核は $kt^2+kt^3+kt^4$ です。[二点評価の余核](#prop-sac2-evaluation-cokernel) の可逆変換は有限環上でも成立します。

元の係数対では $(-tb,b)$ が核をなし、$b=t^2,t^3,t^4$ に対応する三つの対が基底です。

余核は $B_5/(t^3)$ と同型で $1,t,t^2$ の類が基底です。よって核も余核も次元3です。

余核の長さは同じでも、新たに核が現れました。整域上の単射性を有限環へ無条件に移してはいけません。
<!-- solution-end -->

## 参考文献

- [OpenAI, Synthetic arithmetic cohomology I. Construction and Riemann–Roch（2026年12月25日版）](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex), §1.1, Corollary 13.10.
- J.-P. Serre, Local Algebra, Chapter V, Part C, §1（交叉重複度とTor）。
- C. A. Weibel, An Introduction to Homological Algebra, Cambridge University Press, 1994, Chapter 3（Torと導来関手）。
