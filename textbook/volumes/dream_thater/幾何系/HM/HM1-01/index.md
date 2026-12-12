# HM1-01 圏・関手・自然変換から導来の問いへ

## 1. 幾何の数値から、対象と射の比較へ

二つの幾何学的な世界を比較するとき、それぞれの対象を一つずつ対応させるだけでは、対象の間で何ができるかは分からない。例えば、同じ個数の対象があっても、一方にだけ二つの対象を結ぶ射が存在するなら、両者は異なる構造を持つ。

ホモロジカル・ミラー対称性では、対象の間の射、射の合成、さらにその背後のホモロジー的構造を比較したい。この講ではその準備として、既習の圏論を整数加群と複体の計算に結び付ける。幾何側の具体的な対象と射の構成は後の講義で扱う。

以下では合成を $gf=g\circ f$ と書く。$\operatorname{Hom}(A,B)$ は始域 $A$、終域 $B$ の射の集合、$1_A$ は恒等射である。可換群と加法を保つ写像の圏を $\mathsf{Ab}$ と書く。ここでは各二対象間の射が集合になる[局所小圏](../../../基礎論系/CAT/CAT1-02/index.md#def-cat1-02-size)を扱う。導来圏を構成する際には、扱う対象・射の全体が集合となる十分大きな集合論的宇宙を固定する。可換群は整数加群なので、[加群の圏はアーベル圏](../../../基礎論系/CATB/CATB1-04/index.md#thm-catb1-04-module-category)を適用できる。

## 2. 対象と射を運ぶ

### 2.1 圏と関手の復習

[圏](../../../基礎論系/CAT/CAT1-01/index.md#def-cat1-01-category)では、対象、射、合成、恒等射を指定し、合成の結合律と恒等射の単位律を要求する。[共変関手](../../../基礎論系/CAT/CAT1-06/index.md#def-cat1-06-functor) $F:\mathcal A\to\mathcal B$ は対象 $A$ を $F(A)$ へ、射 $f:A\to B$ を $F(f):F(A)\to F(B)$ へ移し、次を満たす。

$$
F(1_A)=1_{F(A)},\qquad F(gf)=F(g)F(f).
$$

例えば、任意の可換群 $A$ の倍元の部分群を $2A=\{2a:a\in A\}$ とする。商群 $A/2A$ の元 $[a]$ は、$a$ と $2A$ だけ異なるすべての元を一つの類として表す。この節の $[a]$ は $A/2A$ の類を表し、群が変われば商も変わる。加法を保つ写像 $f:A\to B$ に対し

$$
Q(A)=A/2A,\qquad Q(f)([a])=[f(a)]
$$

と置く。もし $[a]=[a']$ なら $a-a'=2u$ となる $u\in A$ があり、

$$
f(a)-f(a')=f(2u)=2f(u)\in2B.
$$

したがって $Q(f)$ は代表元によらない。また $Q(f)([a]+[a'])=[f(a)+f(a')]=[f(a)]+[f(a')]$ なので加法を保つ。

恒等射では $Q(1_A)([a])=[a]$。$g:B\to C$ に対しては

$$
Q(gf)([a])=[g(f(a))]=Q(g)Q(f)([a]).
$$

よって $Q:\mathsf{Ab}\to\mathsf{Ab}$ は関手である。対象だけの対応でなく、すべての射に対する二条件を確認したことが重要である。

### 2.2 自然変換はすべての射と両立する

元の群から偶奇を残す商へ移るには、各群で射 $\pi_A:A\to Q(A)$、$\pi_A(a)=[a]$ を選べばよい。これは加法を保つ射である。

[自然変換](../../../基礎論系/CAT/CAT1-07/index.md#def-cat1-07-natural-transformation) $\alpha:F\Rightarrow G$ では、各対象に射 $\alpha_A:F(A)\to G(A)$ を与え、任意の $f:A\to B$ について

$$
G(f)\alpha_A=\alpha_B F(f)
$$

を要求する。左辺はまず成分を適用し、右辺はまず関手で射を運ぶ。ともに $F(A)$ から $G(B)$ への射である。

ここで $F=1_{\mathsf{Ab}}$（恒等関手）、$G=Q$ とする。任意の $a\in A$ で

$$
Q(f)\pi_A(a)=[f(a)]=\pi_B f(a).
$$

よって $\pi:1_{\mathsf{Ab}}\Rightarrow Q$ は自然変換である。例えば $f:\mathbb Z\to\mathbb Z$ を3倍写像、$a=5$ とすると、先に3倍して剰余類を取っても、先に剰余類を取ってから3倍しても $[15]=[1]$ になる。

一方、$A=\mathbb Z$ では $\pi_A(0)=\pi_A(2)$ なので、この成分は逆射を持たない。[自然同型の成分判定](../../../基礎論系/CAT/CAT1-07/index.md#prop-cat1-07-componentwise-iso)より $\pi$ は自然同型ではない。自然性は可逆性と別の条件である。

### 2.3 圏を同値と呼ぶために必要な情報

[充満忠実関手](../../../基礎論系/CAT/CAT1-09/index.md#def-cat1-09-fully-faithful)は、どの二対象 $A,B$ でも射の対応

$$
\operatorname{Hom}_{\mathcal A}(A,B)
\longrightarrow\operatorname{Hom}_{\mathcal B}(F(A),F(B))
$$

が全単射になる関手である。さらに [本質的全射](../../../基礎論系/CAT/CAT1-09/index.md#def-cat1-09-essentially-surjective)は、終域圏の各対象がある像と同型であるという条件である。対象を文字通り等しく運ぶ必要はない。

[圏の同値](../../../基礎論系/CAT/CAT1-09/index.md#def-cat1-09-equivalence)では、反対向きの関手 $G$ と自然同型 $GF\cong1_{\mathcal A}$、$FG\cong1_{\mathcal B}$ を考える。[圏の同値の判定](../../../基礎論系/CAT/CAT1-09/index.md#thm-cat1-09-equivalence-criterion)により、[小さい圏](../../../基礎論系/CAT/CAT1-02/index.md#def-cat1-02-size)では充満忠実性と本質的全射性が同値の必要十分条件となる。局所小だが大きい圏（対象・射の全体が集合とは限らない圏）を扱う場合、十分性の証明には各対象の代表と同型を一斉に選ぶデータが必要になる。以下の例では準逆関手を直接構成する。

具体例として $\mathsf{Ab}$ の対象にラベル $i\in\{0,1\}$ を付けた圏 $\mathcal L$ を作る。対象は $(A,i)$、$(A,i)$ から $(B,j)$ への射は加法を保つ写像 $A\to B$ とし、始域・終域のラベルを含めて射を区別する。合成と恒等射は元の写像で定める。写像の結合律と単位律を満たすため圏になる。

ラベルを忘れる関手 $U:\mathcal L\to\mathsf{Ab}$ と、ラベル0を付ける関手 $V:\mathsf{Ab}\to\mathcal L$ を考える。どちらも写像をそのまま運ぶので恒等射と合成を保存する。各可換群 $A$ について $UV(A)=A$ で、射も元の写像に戻るから $UV=1_{\mathsf{Ab}}$ である。各 $(A,i)$ に対して $VU(A,i)=(A,0)$ から $(A,i)$ への恒等写像を成分とする。

任意の射 $f:(A,i)\to(B,j)$ について、二つの合成はともに元の写像 $f:A\to B$ である。逆成分も恒等写像であるから、[自然同型の成分判定](../../../基礎論系/CAT/CAT1-07/index.md#prop-cat1-07-componentwise-iso)により $VU\cong1_{\mathcal L}$。従って $U$ は圏の同値を与える。また $U$ が誘導する各 Hom の対応は、ラベル付きの射と元の写像との一対一対応なので全単射である。任意の可換群 $B$ は $U(B,0)=B$ として実際に像に現れる。従って[充満忠実性](../../../基礎論系/CAT/CAT1-09/index.md#def-cat1-09-fully-faithful)と[本質的全射性](../../../基礎論系/CAT/CAT1-09/index.md#def-cat1-09-essentially-surjective)も直接確認できた。ラベルは消えても射の情報は消えていない。

これに対し $Q$ では $\mathbb Z\to\mathbb Z$ の零写像と2倍写像がともに商上の零写像になる。異なる射が同じ射へ移るので忠実でない。対象の見かけを簡略化する操作がいつでも同値になるわけではない。

## 3. 射を足せる圏と複体

### 3.1 加法構造を保つ理由

[加法圏](../../../基礎論系/CATB/CATB1-03/index.md#def-catb1-03-additive-category)では平行な射の集合が可換群をなし、零射と加法逆元を取ることができる。合成は両側で加法を保つ。空の対象族も含めた有限個の対象については [有限双積](../../../基礎論系/CATB/CATB1-03/index.md#def-catb1-03-biproduct) がある。

例えば可換群 $A,B$ の組 $(a,b)$ 全体を $A\oplus B$ と書く。包含 $i_1(a)=(a,0)$、$i_2(b)=(0,b)$ と射影 $p_1(a,b)=a$、$p_2(a,b)=b$ はすべて加法を保つ。$p_1i_1=1_A$、$p_2i_2=1_B$ であり、$p_1i_2$ と $p_2i_1$ は零射である。さらに任意の $(a,b)$ について

$$
(i_1p_1+i_2p_2)(a,b)=(a,0)+(0,b)=(a,b).
$$

従って双積の条件をすべて確認できる。[双積の射の行列表示](../../../基礎論系/CATB/CATB1-03/index.md#thm-catb1-03-matrix)で用いる行列は、この包含と射影による成分の取り出しを表す。

例えば $\mathbb Z\oplus\mathbb Z$ の射 $T(a,b)=(2a+b,3a-b)$ の成分は

$$
p_1Ti_1=2,\quad p_1Ti_2=1,\quad
p_2Ti_1=3,\quad p_2Ti_2=-1.
$$

右辺の整数はそれぞれ倍写像を表す。成分 $p_rTi_s$ の添字 $s$ は入力側の列、$r$ は出力側の行で、ともに1,2を動く。整数の倍写像は $1$ の像で決まるので、行列の各列は入力 $(1,0)$、$(0,1)$ の像である。双積の恒等式を $T$ の両側に代入し、合成の分配律を使うと

$$
\begin{aligned}
T&=(i_1p_1+i_2p_2)T(i_1p_1+i_2p_2)\\
 &=\sum_{r,s=1}^2 i_r(p_rTi_s)p_s.
\end{aligned}
$$

従って入力 $(a,b)$ に対して

$$
T(a,b)=(2a,0)+(b,0)+(0,3a)+(0,-b).
$$

この和が $(2a+b,3a-b)$ に一致するので、四つの成分から元の射が復元できる。

関手で射の和も保てば、整数係数の線形結合を含む計算が移った先でも成立する。先ほどの $Q$ は平行な射 $f,g:A\to B$ について

$$
Q(f+g)([a])=[f(a)+g(a)]
=(Q(f)+Q(g))([a]).
$$

このように各射の集合の加法を保つ関手を考える（加法的な関手）。特に $F(0)=F(0)+F(0)$ の両辺から $F(0)$ を引けば、零射も保つことが分かる。また、[零対象の判定](../../../基礎論系/CATB/CATB1-03/index.md#prop-catb1-03-zero-object-criterion)により零対象 $O$ では恒等射と零射が一致するので、

$$
1_{F(O)}=F(1_O)=F(0_{O,O})=0_{F(O),F(O)}.
$$

[零対象の判定](../../../基礎論系/CATB/CATB1-03/index.md#prop-catb1-03-zero-object-criterion)から $F(O)$ も零対象である。これにより、零対象を並べた次数に関手を適用しても零のままと分かる。

### 3.2 複体へ関手を適用する

[余鎖複体](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-complex) $C$ では、整数の次数 $n$ に対象 $C^n$、隣の次数へ向かう微分を置く。ここで微分とは次数を1上げる射で、実変数の導関数ではない。上付きの $n$ はべきではなく整数の次数を示す。微分を二回合成すると零になる。

$$
d_C^n:C^n\to C^{n+1},\qquad d_C^{n+1}d_C^n=0.
$$

[余鎖写像](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-map) $u:C\to D$ は、各次数の射が微分と可換になるものである。

$$
u^n:C^n\to D^n,\qquad d_D^nu^n=u^{n+1}d_C^n.
$$

これらの射の恒等射・合成・和はすべて次数ごとに定める。例えば合成可能な $u,v$ について $(vu)^n=v^nu^n$ である。この構成で得られる[余鎖複体の加法圏](../../../基礎論系/CATB/CATB7-01/index.md#thm-catb7-01-complex-category)を $\operatorname{Ch}(\mathcal A)$ と書く。

関手を複体の対象に一つずつ適用したい。しかし元の零射が零射に移らなければ、微分を二回適用すると零という条件を引き継げない。ここで射の和を保つという仮定が役に立つ。

<a id="prop-hm1-01-degreewise-functor"></a>

<!-- formal-statement-start -->
> **命題（射の和を保つ関手の複体への延長）**
>
> 加法圏 $\mathcal A,\mathcal B$ の間の共変関手 $F:\mathcal A\to\mathcal B$ が、各射の集合の加法を保つとする。
> $\operatorname{Ch}(\mathcal A)$ と $\operatorname{Ch}(\mathcal B)$ をそれぞれの圏の余鎖複体と余鎖写像の圏とする。各余鎖複体 $C$ と余鎖写像 $u:C\to D$ に対する次の対応は、射の和を保つ関手を与える。

$$
\operatorname{Ch}(F):\operatorname{Ch}(\mathcal A)\to\operatorname{Ch}(\mathcal B).
$$

$$
\begin{aligned}
\operatorname{Ch}(F)(C)^n&=F(C^n),\\
d_{\operatorname{Ch}(F)(C)}^n&=F(d_C^n),\\
\operatorname{Ch}(F)(u)^n&=F(u^n).
\end{aligned}
$$
<!-- formal-statement-end -->

証明の核心は、微分の二乗が零という等式を関手の合成保存と零射の保存で運ぶことである。さらに、余鎖写像の条件も二経路の合成等式なので運ぶことができる。

<!-- proof-start -->
### 証明

任意の次数 $n$ で、[余鎖複体の条件](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-complex)と [共変関手の条件](../../../基礎論系/CAT/CAT1-06/index.md#def-cat1-06-functor)から

$$
F(d_C^{n+1})F(d_C^n)=F(d_C^{n+1}d_C^n)=F(0)=0.
$$

各射の始域と終域も $F(C^n)$、$F(C^{n+1})$ だから、像は余鎖複体である。

[余鎖写像の条件](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-map)を $F$ で運ぶと

$$
\begin{aligned}
F(d_D^n)F(u^n)&=F(d_D^nu^n)\\
&=F(u^{n+1}d_C^n)\\
&=F(u^{n+1})F(d_C^n).
\end{aligned}
$$

従って各成分 $F(u^n)$ は余鎖写像をなす。

恒等射では各成分が $F(1_{C^n})=1_{F(C^n)}$ である。合成可能な $u:C\to D$、$v:D\to E$ では $F(v^nu^n)=F(v^n)F(u^n)$ である。平行な $u,v:C\to D$ についても、仮定から $F(u^n+v^n)=F(u^n)+F(v^n)$。余鎖写像の等しさは全成分の等しさで判定できるため、関手性と加法の保存が成立する。
<!-- proof-end -->

これ以降、文脈が明らかなとき $\operatorname{Ch}(F)(C)$ を $F(C)$ と略す。

例えば次数0,1に $\mathbb Z$ を置き、微分を2倍写像とした二項複体に $Q$ を適用する。表示しない次数の対象と射は零である。$Q(\mathbb Z)=\mathbb Z/2\mathbb Z$ であり、$Q(2)([a])=[2a]=[0]$。元の非零微分が零に変わったが、依然として複体である。

## 4. 自然変換とコホモロジー

### 4.1 各次数の成分から複体全体の射を作る

二つの加法的関手 $F,G$ を複体へ適用したとき、その二つの結果を自然に比較できるだろうか。元の自然変換の成分を各次数に並べればよい。その成分が余鎖写像になる理由は、自然性を微分に適用することにある。

<a id="prop-hm1-01-degreewise-natural"></a>

<!-- formal-statement-start -->
> **命題（自然変換の複体への延長）**
>
> 加法圏 $\mathcal A,\mathcal B$ の間の、射の和を保つ共変関手 $F,G:\mathcal A\to\mathcal B$ と自然変換 $\alpha:F\Rightarrow G$ を取る。
> [複体への関手の延長](#prop-hm1-01-degreewise-functor)で得た関手を $\operatorname{Ch}(F)$ と $\operatorname{Ch}(G)$ とする。任意の余鎖複体 $C$ に対し、各次数の射 $\alpha_{C^n}$ は次の余鎖写像を与える（$\bullet$ は全次数の成分をまとめた記号である）。

$$
\alpha_C^\bullet:\operatorname{Ch}(F)(C)\to\operatorname{Ch}(G)(C).
$$

> この族は $\operatorname{Ch}(F)$ から $\operatorname{Ch}(G)$ への自然変換をなす。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[自然変換の定義](../../../基礎論系/CAT/CAT1-07/index.md#def-cat1-07-natural-transformation)を射 $d_C^n:C^n\to C^{n+1}$ に適用すると

$$
G(d_C^n)\alpha_{C^n}=\alpha_{C^{n+1}}F(d_C^n).
$$

[複体への関手の延長](#prop-hm1-01-degreewise-functor)で得た二つの微分は $F(d_C^n)$、$G(d_C^n)$ である。従って上の等式は [余鎖写像の条件](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-map)に一致する。

次に余鎖写像 $u:C\to D$ を任意に取る。各成分 $u^n:C^n\to D^n$ に自然性を適用する。

$$
G(u^n)\alpha_{C^n}=\alpha_{D^n}F(u^n).
$$

この等式が全次数で成り立つため、複体の射として

$$
\operatorname{Ch}(G)(u)\alpha_C^\bullet
=\alpha_D^\bullet\operatorname{Ch}(F)(u)
$$

を得る。これは求める自然性である。
<!-- proof-end -->

例えば $F=1_{\mathsf{Ab}}$、$G=Q$、$\alpha=\pi$ とすれば、各次数で剰余類を取る射は $C\to Q(C)$ の余鎖写像である。

### 4.2 射を移すこととコホモロジーを保つことは別

[アーベル圏](../../../基礎論系/CATB/CATB1-04/index.md#def-catb1-04-abelian-category)の複体では、[余鎖複体のコホモロジー](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cohomology)は微分の核を前の微分の像で割って得られる。可換群の場合、核 $\ker d_C^n$ は $d_C^n(x)=0$ となる元の部分群、像 $\operatorname{im}d_C^{n-1}$ は $d_C^{n-1}(y)$ と書ける元の部分群である。微分の二回合成が零なので後者は前者に含まれ、具体的に

$$
H^n(C)=\ker d_C^n/\operatorname{im}d_C^{n-1}.
$$

可換群の複体の余鎖写像 $u:C\to D$ について、$d_C^n(x)=0$ なら

$$
d_D^nu^n(x)=u^{n+1}d_C^n(x)=0.
$$

また $x-x'=d_C^{n-1}(y)$ なら $u^n(x)-u^n(x')=d_D^{n-1}u^{n-1}(y)$ となる。従って核の元は核へ、前の微分の像だけ異なる元は同じ類へ移り、$H^n(u)([x])=[u^n(x)]$ を定められる。[コホモロジーの関手性](../../../基礎論系/CATB/CATB7-01/index.md#thm-catb7-01-cohomology-functor)により、これは合成と恒等射を保存する。

前節の自然変換にもこの関手を適用できる。例えば $\mathcal B$ がアーベル圏であり、各複体の核・像・余核の選択を固定したとする。[コホモロジーの関手性](../../../基礎論系/CATB/CATB7-01/index.md#thm-catb7-01-cohomology-functor)に従い、固定した整数 $n$ について自然性の等式の両辺へ $H^n$ を適用し、

$$
H^n(G(u))H^n(\alpha_C^\bullet)
=H^n(\alpha_D^\bullet)H^n(F(u))
$$

を得る。つまり、複体の各次数で整合する比較はコホモロジーの段階でも整合する。

しかし比較の射が同型になるとは限らない。次数0,1に $\mathbb Z$ を置く複体 $C=(\mathbb Z\xrightarrow{2}\mathbb Z)$ では

$$
H^0(C)=0,\qquad H^1(C)=\mathbb Z/2\mathbb Z.
$$

次数0では2倍写像の核が零、次数1では微分が零なので核が全体、前の像が $2\mathbb Z$ であるためである。

一方、$Q(C)$ の両次数の対象は $\mathbb Z/2\mathbb Z$、微分は零なので

$$
H^0(Q(C))=H^1(Q(C))=\mathbb Z/2\mathbb Z.
$$

$\pi_C^\bullet$ が誘導する次数1の射は $[a]\mapsto[a]$ であり同型だが、次数0の射は零群から非零群への射であり同型でない。特に $Q(H^0(C))=0$ と $H^0(Q(C))\ne0$ は異なる。

射の和と合成を保つ仮定は複体の条件を保つには十分だが、微分の核と前次数の微分の像との関係をそのまま保つには足りない。この違いが次の問いの出発点になる。

## 5. なぜ導来の考え方が必要か

### 5.1 同じコホモロジーを持つ複体の比較

次数 $-1,0$ に $\mathbb Z$ を置き、微分を2倍とする複体 $P$ と、次数0だけに $\mathbb Z/2\mathbb Z$ を置く複体 $M$ を比較する。他の次数は零である。$p:P\to M$ を次数0では剰余類への射影、次数 $-1$ では零射とする。

$$
\begin{array}{ccccc}
P:&\mathbb Z&\xrightarrow{2}&\mathbb Z\\
&\downarrow&&\downarrow p^0\\
M:&0&\longrightarrow&\mathbb Z/2\mathbb Z
\end{array}
$$

次数 $-1$ の可換性は $p^0(2x)=[2x]=0$ による。他の次数でも零射を含むため両辺が零となる。

[余鎖複体のコホモロジー](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cohomology)に従って計算すると、$P$ の次数 $-1$ の核は零、次数0の核は整数全体であるから、

$$
H^{-1}(P)=0,\qquad H^0(P)=\mathbb Z/2\mathbb Z.
$$

$M$ でも同じ二つの群を得る。他の次数のコホモロジーは零。$H^0(p)$ は $[x]\mapsto[x]$ であり同型、他の次数では零群の恒等射となる。このような余鎖写像は [余鎖複体の擬同型](../../../基礎論系/CATB/CATB7-03/index.md#def-catb7-03-quasi-isomorphism) である。

$p$ は複体の同型ではない。もし複体の逆射があれば、次数 $-1$ の成分は $\mathbb Z\to0$ の逆射となるはずだが、そのような射は存在しない。

[余鎖複体のホモトピー圏](../../../基礎論系/CATB/CATB7-03/index.md#def-catb7-03-homotopy-category)では複体を対象とし、余鎖写像を余鎖ホモトピーによる同値類で扱う。[擬同型を逆にする局所化](../../../基礎論系/CATB/CATB7-03/index.md#thm-catb7-03-localization)を用いる [導来圏](../../../基礎論系/CATB/CATB7-04/index.md#def-catb7-04-derived-category)では、この $p$ の像は逆射を持つ。これは複体の成分を無理に等しくするのではなく、比較に使う射の種類を拡張することである。

### 5.2 どの関手でもそのまま導来圏に移るわけではない

先ほどの $Q$ を $P$ と $M$ に適用すると、

$$
\begin{aligned}
Q(P)&=(\mathbb Z/2\mathbb Z\xrightarrow{0}\mathbb Z/2\mathbb Z),\\
Q(M)^0&=\mathbb Z/2\mathbb Z.
\end{aligned}
$$

$Q(M)$ の他の次数は零である。よって $H^{-1}(Q(P))=\mathbb Z/2\mathbb Z$、$H^{-1}(Q(M))=0$。$Q(p)$ はその次数の同型を誘導しないので擬同型ではない。

この失敗は、局所化で逆にするべき射の像が、局所化後にも逆射を持つかという問題につながる。実際、複体から導来圏への関手を $L$ とし、仮に導来圏上の関手 $\widetilde Q$ と自然同型 $\widetilde Q L\cong L\operatorname{Ch}(Q)$ があれば、$L(p)$ が同型なので [関手による同型の保存](../../../基礎論系/CAT/CAT1-06/index.md#prop-cat1-06-preservation)から $\widetilde Q(L(p))$ は同型である。自然同型の成分を $\beta_P,\beta_M$ とすれば[自然変換の条件](../../../基礎論系/CAT/CAT1-07/index.md#def-cat1-07-natural-transformation)により

$$
L(Q(p))=\beta_M\widetilde Q(L(p))\beta_P^{-1}.
$$

右辺は同型の合成なので $L(Q(p))$ も同型になるはずである。しかし [コホモロジーの関手性](../../../基礎論系/CATB/CATB7-01/index.md#thm-catb7-01-cohomology-functor)と [鎖ホモトピーによる誘導射の不変性](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-homotopy-invariance)により、コホモロジーはホモトピー圏上の関手となる。擬同型を同型へ送るので [擬同型を逆にする局所化](../../../基礎論系/CATB/CATB7-03/index.md#thm-catb7-03-localization) により導来圏上の関手となり、同型を同型へ送る。次数 $-1$ の計算がこれに反する。

この例で壊れたのは合成保存でも自然性でもなく、擬同型の保存である。複体を比較する前に、どの情報を残し、どの射を可逆とするかを指定する必要がある。

ホモロジカル・ミラー対称性で必要になるのも、幾何の数値だけでなく適切な圏を構成し、その射と合成を比較することである。次講では局所化の構成をより詳しく復習し、導来圏の射を実際に扱う。

## 6. 演習

以下では $\mathsf{Ab}$ を可換群の圏とし、整数 $m$ は整数加群の $m$ 倍写像を表す。複体で表示していない次数の対象および微分は零とする。

### HM1-01-A01 関手の条件

- Level: A

関手の候補 $S:\mathsf{Ab}\to\mathsf{Ab}$ を $S(A)=A\oplus A$、$S(f)(a,b)=(f(a),f(b))$ とする。関手の条件と射の和を保つ条件を確認せよ。

<!-- solution-start -->
$S(f)$ は成分ごとに加法を保つので、正しい型の射 $A\oplus A\to B\oplus B$ である。[共変関手の定義](../../../基礎論系/CAT/CAT1-06/index.md#def-cat1-06-functor)に従う。

恒等射では $S(1_A)(a,b)=(a,b)$。合成可能な $f:A\to B$、$g:B\to C$ に対して

$$
S(gf)(a,b)=(g(f(a)),g(f(b)))=S(g)S(f)(a,b).
$$

平行な $f,h:A\to B$ に対して

$$
\begin{aligned}
S(f+h)(a,b)&=(f(a)+h(a),f(b)+h(b))\\
&=S(f)(a,b)+S(h)(a,b).
\end{aligned}
$$

したがって関手であり、射の和を保つ。
<!-- solution-end -->

### HM1-01-A02 自然性と逆射

- Level: A

整数 $m$ に対して $\eta_A:A\to A$、$\eta_A(a)=ma$ とする。$\eta$ が恒等関手の自然変換であることを示し、すべての可換群で成分が同型になる $m$ を求めよ。

<!-- solution-start -->
整数倍は加法を保つので、各成分は射である。[自然変換の定義](../../../基礎論系/CAT/CAT1-07/index.md#def-cat1-07-natural-transformation)により任意の加法を保つ写像 $f:A\to B$ で調べる。$f(ma)=mf(a)$ だから $f\eta_A=\eta_Bf$。

$m=1$ なら各成分は恒等射、$m=-1$ なら各成分は自身を逆射とする。逆に $A=\mathbb Z$ の成分が全射なら $mn=1$ となる整数 $n$ が存在する。これは $m=1,-1$ の場合に限る。[自然同型の成分判定](../../../基礎論系/CAT/CAT1-07/index.md#prop-cat1-07-componentwise-iso)により、答えは $m=\pm1$ である。
<!-- solution-end -->

### HM1-01-A03 双積の成分

- Level: A

$\mathbb Z^2=\mathbb Z\oplus\mathbb Z$ で、$i_1(x)=(x,0)$、$i_2(x)=(0,x)$、$p_1(a,b)=a$、$p_2(a,b)=b$ とする。$T(a,b)=(a-2b,4a+3b)$ の成分 $p_rTi_s$ を求め、成分から $T$ を復元せよ。

<!-- solution-start -->
[双積の射の行列表示](../../../基礎論系/CATB/CATB1-03/index.md#thm-catb1-03-matrix)に従い、まず $Ti_1(x)=(x,4x)$、$Ti_2(x)=(-2x,3x)$ と計算する。よって

$$
(p_rTi_s)_{r,s=1}^2=
\begin{pmatrix}1&-2\\4&3\end{pmatrix}.
$$

入力 $(a,b)=i_1(a)+i_2(b)$ なので、$T$ の加法性から

$$
T(a,b)=Ti_1(a)+Ti_2(b)=(a,4a)+(-2b,3b).
$$

これを足すと $(a-2b,4a+3b)$ となり、元の射が復元された。
<!-- solution-end -->

### HM1-01-A04 関手の充満性と忠実性

- Level: A

$Q(A)=A/2A$ とする。$\mathbb Z\to\mathbb Z$ の1倍写像と3倍写像に $Q$ を適用し、$Q$ が忠実か判定せよ。さらに $\mathbb Z/2\mathbb Z$ から $\mathbb Z$ への射の像を調べ、$Q$ が充満か判定せよ。

<!-- solution-start -->
入力 $1$ の像が1と3なので、元の二つの射は異なる。しかし任意の $[a]\in\mathbb Z/2\mathbb Z$ に対し $[3a]-[a]=[2a]=0$ である。従って商上では二つの射は同一となる。[忠実関手の定義](../../../基礎論系/CAT/CAT1-09/index.md#def-cat1-09-fully-faithful)が要求する射集合上の単射性が失われているので、$Q$ は忠実でない。

次に $f:\mathbb Z/2\mathbb Z\to\mathbb Z$ を加法を保つ写像とすると、$2f([1])=f(2[1])=f([0])=0$。整数の2倍写像は単射なので $f([1])=0$ であり、$f$ は零射しかない。

一方、$Q(\mathbb Z/2\mathbb Z)$ と $Q(\mathbb Z)$ はともに $\mathbb Z/2\mathbb Z$ と同型である。両者の間には零射以外に同型射が存在するが、元の射は零射だけで、その像も零射である。したがって射集合上の全射性も失われ、$Q$ は充満でない。
<!-- solution-end -->

### HM1-01-B01 充満忠実でも同値とは限らない

- Level: B

有限可換群の圏 $\mathcal F$（対象は元の個数が有限の可換群、射はすべての加法を保つ写像）から $\mathsf{Ab}$ への包含 $I$ を考える。関手性、充満忠実性、本質的全射性をそれぞれ判定せよ。

<!-- solution-start -->
$I$ は対象と射をそのまま運ぶので、$I(1_A)=1_A$、$I(gf)=gf=I(g)I(f)$。関手の条件を満たす。

任意の有限可換群 $A,B$ に対して、$\mathcal F$ の射の集合と $\mathsf{Ab}$ の射の集合は定義から同じである。包含による対応はその集合の恒等写像だから全単射であり、[充満忠実性](../../../基礎論系/CAT/CAT1-09/index.md#def-cat1-09-fully-faithful)を満たす。

一方、$\mathbb Z$ は無限集合である。有限可換群と $\mathbb Z$ が同型なら、逆写像が存在して元の集合が全単射になるはずだが、有限集合から無限集合への全単射はない。従って [本質的全射](../../../基礎論系/CAT/CAT1-09/index.md#def-cat1-09-essentially-surjective)ではない。もし $I$ に準逆関手があれば、同値を与える自然同型の各成分によって任意の可換群がある有限可換群と同型になるはずである。この必要性は対象全体の集合性を仮定せず成立する。よって $I$ は同値ではない。
<!-- solution-end -->

### HM1-01-B02 複体への自然変換

- Level: B

次数0,1に $\mathbb Z$ を置き微分を6倍とする複体 $C$ を取る。$S$ は A01 の関手とし、各群で $\delta_A(a)=(a,a)$ と置く。$\delta:1_{\mathsf{Ab}}\Rightarrow S$ の自然性を示し、余鎖写像 $C\to S(C)$ と誘導射 $H^1(C)\to H^1(S(C))$ を求めよ。

<!-- solution-start -->
$\delta_A$ は加法を保つ。任意の $f:A\to B$ で

$$
S(f)\delta_A(a)=(f(a),f(a))=\delta_Bf(a)
$$

となり、[自然変換](../../../基礎論系/CAT/CAT1-07/index.md#def-cat1-07-natural-transformation)である。

[複体への関手の延長](#prop-hm1-01-degreewise-functor)により $S(C)$ の微分は $(a,b)\mapsto(6a,6b)$ である。[自然変換の複体への延長](#prop-hm1-01-degreewise-natural)の成分は両次数で $a\mapsto(a,a)$。実際 $S(6)\delta(a)=(6a,6a)=\delta(6a)$ なので余鎖写像の条件を確認できる。

次数1では微分が零であり、前の像はそれぞれ $6\mathbb Z$、$6\mathbb Z\oplus6\mathbb Z$。従って

$$
H^1(C)=\mathbb Z/6\mathbb Z,\qquad
H^1(S(C))=(\mathbb Z/6\mathbb Z)^2.
$$

[コホモロジーの関手性](../../../基礎論系/CATB/CATB7-01/index.md#thm-catb7-01-cohomology-functor)による誘導射は $[a]\mapsto([a],[a])$。$a-a'=6t$ なら両成分の差が6の倍数なので代表元に依存しない。
<!-- solution-end -->

### HM1-01-B03 完全性が失われる仕組み

- Level: B

次数 $-1,0,1$ の複体 $E$ を

$$
\mathbb Z\xrightarrow{2}\mathbb Z
\xrightarrow{\bmod 2}\mathbb Z/2\mathbb Z
$$

とする。全次数のコホモロジーを求めよ。次に $Q(E)$ の微分と全次数のコホモロジーを求め、差が生じた理由を説明せよ。

<!-- solution-start -->
最初の二射の合成は $[2x]=0$、他の合成も零射を含むので複体である。[余鎖複体のコホモロジー](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cohomology)から次数 $-1$ の核は零、次数0の核は $2\mathbb Z$ で前の像も $2\mathbb Z$、次数1の核と前の像はともに $\mathbb Z/2\mathbb Z$。従ってすべてのコホモロジーは零である。

$Q(\mathbb Z)=\mathbb Z/2\mathbb Z$ である。また $\mathbb Z/2\mathbb Z$ の任意の元を2倍すると零だから $Q(\mathbb Z/2\mathbb Z)$ は元の群と同型である。これらの同型で対象を表示すると $Q(E)$ は

$$
\mathbb Z/2\mathbb Z\xrightarrow{0}\mathbb Z/2\mathbb Z
\xrightarrow{1}\mathbb Z/2\mathbb Z
$$

となる。第一射は $[x]\mapsto[2x]=0$、第二射は $[x]\mapsto[x]$ である。

次数 $-1$ の核は全体で前の像は零なので $H^{-1}(Q(E))=\mathbb Z/2\mathbb Z$。次数0の核は零、次数1の核と前の像はともに全体であるから $H^0=H^1=0$。他の次数も零である。

元の複体では第一射が単射だったが、$Q$ はこれを零射へ送った。従って最初の核が増え、前の微分の像（零部分群）と一致しなくなる。[完全列の条件](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-exact)が次数 $-1$ で壊れ、元の完全性が失われた。
<!-- solution-end -->

### HM1-01-C01 擬同型と関手の限界

- Level: C

次数 $-1,0$ に置く複体 $P_4=(\mathbb Z\xrightarrow{4}\mathbb Z)$ と、次数0だけに $\mathbb Z/4\mathbb Z$ を置く複体 $M_4$ を取る。$p:P_4\to M_4$ は次数0で剰余類への射影、他は零射とする。

1. $p$ が擬同型であるが複体の同型ではないことを示せ。
2. $Q(P_4)$ と $Q(M_4)$ のコホモロジーを計算し、$H^0(Q(p))$ および $H^{-1}(Q(p))$ を求めよ。
3. 次数ごとの $Q$ が、局所化と可換な形で導来圏の関手に延長できるか判定せよ。
4. 4を一般の正整数 $m$ に置き換えた射 $p_m:P_m\to M_m$ について、$Q(p_m)$ が擬同型になる条件を求めよ。

<!-- solution-start -->
第1問。ここで $[x]_m$ は整数を $m$ で割った剰余類である。次数 $-1$ の余鎖写像条件は $p^0(4x)=[4x]_4=0$ であり、その他は零射を含む等式なので成り立つ。

[余鎖複体のコホモロジー](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cohomology)から

$$
H^{-1}(P_4)=0,\qquad H^0(P_4)=\mathbb Z/4\mathbb Z.
$$

$M_4$ のコホモロジーも同じで、他の次数は双方とも零である。$H^0(p)$ は剰余類 $[x]_4$ を同じ剰余類へ送る恒等射なので同型、他も零群間の同型。従って [余鎖複体の擬同型](../../../基礎論系/CATB/CATB7-03/index.md#def-catb7-03-quasi-isomorphism)である。しかし次数 $-1$ では $\mathbb Z\to0$ であり、複体の逆射が存在するならその成分の逆射が必要になる。これは不可能なので複体の同型ではない。

第2問。$Q(4)([x]_2)=[4x]_2=0$ なので

$$
Q(P_4)=(\mathbb Z/2\mathbb Z\xrightarrow{0}\mathbb Z/2\mathbb Z).
$$

$\mathbb Z/4\mathbb Z$ の倍元の部分群は $\{[0]_4,[2]_4\}$ である。商の二つの類をそれぞれ $[0]_2,[1]_2$ へ送れば加法を保つ全単射になる（整数代表元の差が偶数であることが、両方の商での等しさの条件である）。従って $Q(M_4)^0\cong\mathbb Z/2\mathbb Z$。

微分は零なので

$$
\begin{aligned}
H^{-1}(Q(P_4))&=\mathbb Z/2\mathbb Z,\\
H^0(Q(P_4))&=\mathbb Z/2\mathbb Z,\\
H^{-1}(Q(M_4))&=0,\\
H^0(Q(M_4))&=\mathbb Z/2\mathbb Z.
\end{aligned}
$$

他の次数は双方とも零。上の同型を用いると $H^0(Q(p))([x]_2)=[x]_2$ であり、次数 $-1$ は零射 $\mathbb Z/2\mathbb Z\to0$。前者は同型、後者は同型でない。

第3問。$L$ を複体から導来圏への関手とする（余鎖写像をホモトピー圏の射へ送り、さらに局所化する）。[擬同型を逆にする局所化](../../../基礎論系/CATB/CATB7-03/index.md#thm-catb7-03-localization)により $L(p)$ は同型である。

もし導来圏上の関手 $\widetilde Q$ が $\widetilde Q L\cong L\operatorname{Ch}(Q)$ を満たすなら、[自然性](../../../基礎論系/CAT/CAT1-07/index.md#def-cat1-07-natural-transformation)により、自然同型の成分を $\beta_{P_4}$、$\beta_{M_4}$ と書くと

$$
L(Q(p))=\beta_{M_4}\widetilde Q(L(p))\beta_{P_4}^{-1}.
$$

これは第5.2節と同じく、始域と終域をそれぞれ同型で移した射である。[関手による同型の保存](../../../基礎論系/CAT/CAT1-06/index.md#prop-cat1-06-preservation)から $\widetilde Q(L(p))$ は同型なので $L(Q(p))$ も同型となるはずである。

しかし [コホモロジーの関手性](../../../基礎論系/CATB/CATB7-01/index.md#thm-catb7-01-cohomology-functor)と [鎖ホモトピー不変性](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-homotopy-invariance)からコホモロジーはホモトピー圏上の関手となり、擬同型を同型へ送るので [擬同型を逆にする局所化](../../../基礎論系/CATB/CATB7-03/index.md#thm-catb7-03-localization)により導来圏上でも関手となる。従って $L(Q(p))$ が同型なら $H^{-1}(Q(p))$ も同型となるはずだが、第2問で非零群から零群への射と計算した。矛盾である。

よって次数ごとの $Q$ をこの意味でそのまま延長する関手は存在しない。複体に適用できることと、導来圏に降りることは異なる条件である。

第4問。$Q(P_m)$ の微分は $\mathbb Z/2\mathbb Z$ 上の $m$ 倍写像なので、$m$ が奇数なら恒等射、偶数なら零射になる。

奇数の場合、$m=2k+1$ と書ける。任意の $[x]_m$ に対して $2[(k+1)x]_m=[(m+1)x]_m=[x]_m$。したがって倍元の部分群は $\mathbb Z/m\mathbb Z$ 全体であり $Q(M_m)=0$。また $Q(P_m)$ は恒等射を微分とする二項複体なので、次数 $-1$ の核は零、次数0の前の像は全体である。両複体のコホモロジーは全次数で零になり、$Q(p_m)$ は擬同型である。

偶数の場合、$Q(P_m)$ の微分が零なので次数 $-1$ のコホモロジーは $\mathbb Z/2\mathbb Z$。$Q(M_m)$ は次数0以外で零であり、次数 $-1$ のコホモロジーは零。従って $Q(p_m)$ は擬同型でない。

よって求める条件は $m$ が奇数であること。関手によってすべての擬同型が保存されなくても、個別の擬同型は保存されうる。
<!-- solution-end -->

## 7. 次の講義へ

圏の同値では、対象の名前ではなく射の情報と合成が重要になる。加法的な関手は複体の微分条件を保つが、コホモロジーや擬同型まで保つとは限らない。次の HM1-02 では複体、鎖ホモトピー、擬同型と局所化を再構成し、導来圏で射を比較する方法を学ぶ。
