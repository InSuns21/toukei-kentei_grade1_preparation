# GCO3 Tateコホモロジー・Herbrand商・局所例

前講までは群の作用と余サイクルから、固定元や延長の障害を調べた。局所体の乗法群では、固定元が分かっても、その元が拡大体からのノルムであるとは限らない。今回は固定元をノルムの像で割る操作と、ノルムが零になる元を群作用の差で割る操作を一緒に扱う。巡回群ではこの二種類の障害が交互に現れ、その位数の比が短完全列と相性よく振る舞う。

前提は GCO1 と ANF14（その前提である ANF12 を含む）。本講では群も係数群も離散位相で扱う。[離散連続Galois加群](../GCO1/index.md#def-gco1-discrete-module) の条件は有限群では自動的に満たされ、全ての作用・余鎖は連続である。係数は加法表記とし、体の乗法群へ適用するときだけ積に読み替える。

## 1. 固定元とノルムの像

有限群 $G$ が可換群 $M$ に加法自己同型として作用しているとする。[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の次数0は固定元全体 $M^G$ であった。ここで $gm$ は係数 $m$ に群元 $g$ を作用させた値、$M^G=\{m\in M:gm=m\ \text{（全ての }g\in G\text{）}\}$ である。全ての群作用を足し合わせると、どの群の元を左から掛けても和の項が並び替わるだけなので固定元が得られる。

<a id="def-gco3-norm"></a>

<!-- formal-statement-start -->
> **定義（有限群加群のノルムと余不変元）**
>
> 有限群 $G$ と $G$ 加群 $M$ に対し、ノルム $N_G$ と差で生成される部分群 $I_GM$ を
>
$$
N_Gm=\sum_{g\in G}gm,\qquad
I_GM=\langle gm-m:g\in G,\ m\in M\rangle
$$
>
> とする。余不変元の群は $M_G=M/I_GM$ である。
<!-- formal-statement-end -->

$hN_Gm=\sum_g hgm=N_Gm$ だから $N_GM\subset M^G$。また

$$
N_G(hm-m)=\sum_g ghm-\sum_g gm=0.
$$

よって $N_G$ は余不変元から固定元への準同型 $\overline N_G:M_G\to M^G$ を誘導する。

<!-- definition-example-start: def-gco3-norm -->
**定義の確認**。 $G=C_2=\langle s\rangle$、$M=\mathbb Z/8\mathbb Z$ に $sm=-m$ と作用させる。符号反転は加法自己同型で二乗が恒等写像なので群作用である。固定条件は $2m=0$、従って $M^G=\{0,4\}$。$N_Gm=m-m=0$、差は $sm-m=-2m$ なので $I_GM=2M=\{0,2,4,6\}$。余不変元は偶数類と奇数類の二つであり、どちらもノルムで零へ移る。
<!-- definition-example-end -->

ノルムの像にない固定元と、ノルムの核にあるが差として説明できない元を、それぞれ商で記録する。これが通常のコホモロジーの零次付近をつなぎ直す方法である。

<a id="def-gco3-tate-low"></a>

<!-- formal-statement-start -->
> **定義（Tateコホモロジーの次数0と負1）**
>
> 有限群 $G$ と $G$ 加群 $M$ に対し
>
$$
\widehat H^0(G,M)=M^G/N_GM,\qquad
\widehat H^{-1}(G,M)=\ker N_G/I_GM
$$
>
> と定める。これはそれぞれ $\overline N_G$ の余核と核である。
<!-- formal-statement-end -->

[有限群加群のノルムと余不変元](#def-gco3-norm) の二つの包含により、どちらの商も定義できる。実際、余不変元の類 $[m]=m+I_GM$ に対し $\overline N_G[m]=N_Gm$ だから、核は $N_Gm=0$ を満たす類全体、余核は固定元を像 $N_GM$ で割った群である。特に通常の $H^0$ と Tate の零次は異なる。

<!-- definition-example-start: def-gco3-tate-low -->
**定義の確認**。 $C_2$ が $\mathbb Z/8\mathbb Z$ に自明に作用すると、固定元は全体、ノルムは2倍、差は全て零である。従って
$$
\widehat H^0=M/2M\simeq\mathbb Z/2\mathbb Z,\qquad
\widehat H^{-1}=\{0,4\}\simeq\mathbb Z/2\mathbb Z.
$$
零次の非零類は1で表されるが、負1次の非零類は4で表される。抽象的な位数が同じでも役割は違う。
<!-- definition-example-end -->

有限群一般の高次 Tate 群は正次数を通常の群コホモロジー、負2次以下を群ホモロジーで接続する。本講では必要となる次数0と負1、および巡回群の全整数次数を構成する。一般有限群の負2次以下の構成はここでは使わない。

## 2. 巡回群では二つの写像だけになる

$G=C_n=\langle s\rangle$（$n\ge1$、$s$ は位数 $n$ の生成元）とする。$1$ を恒等作用、$s^j$ を $s$ の $j$ 回の作用と読んで、係数上の作用素を
$$
Dm=sm-m,\qquad Nm=\sum_{j=0}^{n-1}s^jm
$$
と置く。略記 $D=s-1$、$N=1+s+\cdots+s^{n-1}$ を用いる。ここで $N=N_G$、$DM=\{Dm:m\in M\}$、$NM=\{Nm:m\in M\}$ である。差は生成元だけで作れる。実際 $0\le k<n$ について

$$
(s^k-1)m=D(1+s+\cdots+s^{k-1})m
$$

である（$k=0$ の和は零）。従って $I_GM=DM$。また $M^G=\ker D$ であり、$DN=ND=s^n-1=0$ だから二つの作用素を交互に並べると複体になる。ここで各整数次数に $T^q=M$ を置く。微分 $d^q:T^q\to T^{q+1}$ は次数を1増やす準同型であり、解析の微分ではない。[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) と同じく、その核の元（余サイクル）を直前の微分の像（余境界）で割る。

<a id="def-gco3-periodic-complex"></a>

<!-- formal-statement-start -->
> **定義（巡回群の両側周期複体）**
>
> 有限巡回群 $G=C_n=\langle s\rangle$ と $G$ 加群 $M$ に対し、全整数 $q$ で $T^q(M)=M$ とし、微分を
>
$$
d^q=
\begin{cases}
s-1 & q\text{ が偶数},\\
1+s+\cdots+s^{n-1} & q\text{ が奇数}
\end{cases}
$$
>
> とする。巡回群の全整数次数の Tate コホモロジーを、この複体のコホモロジー $\widehat H^q(G,M)=\ker d^q/\operatorname{im}d^{q-1}$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco3-periodic-complex -->
**定義の確認**。 $C_3$ が $\mathbb Z/9\mathbb Z$ に自明に作用すると $D=0,N=3$ 倍である。隣接する写像の合成は両順序で零。偶数次数は $M/3M$、奇数次数は $\{0,3,6\}/0$ だから、各次数の群は位数3となる。次数0と負1は先ほどの一般有限群の定義と一致する。
<!-- definition-example-end -->

<a id="thm-gco3-periodicity"></a>

<!-- formal-statement-start -->
> **定理（巡回群のTateコホモロジーの周期性）**
>
> 有限巡回群 $G=C_n=\langle s\rangle$ と任意の $G$ 加群 $M$ に対し、整数 $k$ について
>
$$
\widehat H^{2k}(G,M)=\ker D/NM,\qquad
\widehat H^{2k+1}(G,M)=\ker N/DM.
$$
>
> 正次数 $q>0$ では、これらは通常の群コホモロジー $H^q(G,M)$ と自然に同型である。
<!-- formal-statement-end -->

[巡回群の両側周期複体](#def-gco3-periodic-complex) では $d^{2k}=D$、$d^{2k-1}=N$ だから偶数次数は $\ker D/NM$、$d^{2k+1}=N$、$d^{2k}=D$ だから奇数次数は $\ker N/DM$ となる。後半が重要である。通常の余鎖は多変数の関数だが、巡回群では自由加群の分解を取り替えることで一変数の係数計算へ縮められる。

<!-- proof-start -->
### 証明

群環 $R=\mathbb Z[G]$ は $1,s,\ldots,s^{n-1}$ を整数係数の基底とし、積は群の積を線形に拡張した環である。増大写像 $\epsilon:R\to\mathbb Z$ は係数の和を取る。$\mathbb Z$ には自明作用を入れる。

まず各非負整数 $j$ に $P_j=R$ を置く。鎖複体の境界 $\partial_j:P_j\to P_{j-1}$（$j\ge1$）は次数を1下げ、$j$ が奇数なら右から $D$、偶数なら右から $N$ を掛ける。$\partial_0=\epsilon:P_0\to\mathbb Z$ は増大写像である。

ここで群環内の $D,N$ は前節の作用素を与える元であり、例えば $Dm=(s-1)m$ は群環の左作用である。この境界は左 $R$ 線形である。

次の列が完全であることを確認する。

$$
\cdots\xrightarrow{D}R\xrightarrow{N}R
\xrightarrow{D}R\xrightarrow{\epsilon}\mathbb Z\to0.
$$

各 $R$ の写像は右から $D=s-1$ または $N$ を掛ける操作とする。$x=\sum_{i=0}^{n-1}a_i s^i$ について $xD$ の $s^i$ の係数は $a_{i-1}-a_i$（添字は法 $n$）。従って $xD=0$ なら全係数が同じで $x=a_0N$。逆に $ND=0$。また $xN=(\sum_i a_i)N$ だから $\ker N=\ker\epsilon$。

係数和零の元は

$$
x=\sum_{i=1}^{n-1}a_i(s^i-1)
=D\sum_{i=1}^{n-1}a_i(1+s+\cdots+s^{i-1})
$$

と書ける。逆に $xD$ の係数和は零。従って $\ker\epsilon=DR=\ker N$ であり、$\epsilon(1)=1$ なので増大写像も全射である。

この列を通常の余鎖と比較する。$B_j$ を $G^{j+1}$ の点列を基底とする自由可換群とし、$G$ は各座標を同時に左から掛ける。各軌道は先頭座標が1の元を唯一含むため、$B_j$ はその代表を基底とする自由 $R$ 加群である。境界 $\partial_j:B_j\to B_{j-1}$（$j\ge1$）は座標を一つずつ消した交代和
$$
\partial_j(x_0,\ldots,x_j)=\sum_{i=0}^{j}(-1)^i(x_0,\ldots,\widehat{x_i},\ldots,x_j)
$$
であり、帽子は座標の削除を表す。$\partial_0:B_0\to\mathbb Z$ は各点を1へ送る。二座標を削除する項は順序を逆にすると符号が反転するので $\partial_j\partial_{j+1}=0$（$j\ge1$）、$j=0$ でも $(x_1)-(x_0)$ の増大は零である。先頭に1を挿入する整数線形写像を $h_j$ とすれば、境界の最初の項は元の点列、残りは $h_{j-1}\partial_j$ と逆符号になる。

$$
\partial_{j+1}h_j+h_{j-1}\partial_j=\mathrm{id}.
$$

具体的には $j\ge1$ で
$$
\partial_{j+1}(1,x_0,\ldots,x_j)
=(x_0,\ldots,x_j)-h_{j-1}\partial_j(x_0,\ldots,x_j).
$$
次数0では $\partial_1(1,x_0)=(x_0)-(1)$、$h_{-1}(1)=(1)$ と置けば同式が成立する。従ってこの増大複体も完全である。挿入は $R$ 線形でなくても完全性の確認には十分である。

ここまでの二列は、各非負次数が自由 $R$ 加群で、増大先 $\mathbb Z$ まで完全な鎖複体である。このような列を自由分解と呼ぶ。

二つの自由分解 $P_\bullet,B_\bullet$ の間に、増大先の恒等写像と整合する鎖写像（境界と可換な次数ごとの $R$ 線形写像）を作れる理由を確認する。以下では $\partial$ は始域・終域それぞれの境界を型に応じて表す。

次数0では基底の像を増大写像で持ち上げる。次数 $j$ までの持ち上げが済んだとき、次数 $j+1$ の基底 $e$ を取る。鎖写像の条件から
$$
\partial_j f_j(\partial_{j+1}e)
=f_{j-1}(\partial_j\partial_{j+1}e)=0.
$$
従って境界の像はサイクルである（$j=0$ では増大写像との可換性を使う）。行き先の完全性から、その元を境界に持つ元を選び $f_{j+1}(e)$ と置き、$R$ 線形に延長する。逆方向も同じ手順で作る。

さらに同じ増大写像を持つ二つの鎖写像 $f,f'$ の差は鎖ホモトピーで消える。次数0の差は増大写像の核にあるので、基底ごとに境界で持ち上げて $H_0$ を選ぶ。増大先で $H_{-1}=0$ と置くと $f_0-f'_0=\partial_1H_0$ である。帰納的に $j\ge1$ で $H_{j-1}$ まで選んで

$$
u_j=f_j-f'_j-H_{j-1}\partial_j
$$

と置く。鎖写像性と一つ前のホモトピー等式から

$$
\partial_j u_j
=(f_{j-1}-f'_{j-1}-\partial_jH_{j-1})\partial_j
=H_{j-2}\partial_{j-1}\partial_j=0.
$$

完全性により各基底の $u_j$ を持ち上げて $H_j$ を選ぶと $f_j-f'_j=\partial_{j+1}H_j+H_{j-1}\partial_j$ となる。よって両方向の合成は恒等写像と鎖ホモトピー同値である。

$\operatorname{Hom}_R(X,M)$ は $R$ 線形写像 $X\to M$ 全体の加法群である。鎖複体の各次数 $X_j$ にこれを適用して余鎖複体を作る。余鎖微分は
$$
\varphi\longmapsto\varphi\circ\partial_{j+1}
$$
で、次数を1増やす。

$B_j$ は点列を基底とするため、$R$ 線形写像 $B_j\to M$ は基底上の同変な値の指定、すなわち [同次連続コチェイン](../GCO1/index.md#def-gco1-homogeneous) と一対一に対応する。削除の交代和との前合成はその余鎖微分に一致する。

鎖写像 $f,f':P_\bullet\to B_\bullet$ について、$B_j$ 上の余サイクル $\varphi$ は $\varphi\partial_{j+1}=0$ を満たすから
$$
\varphi f_j-\varphi f'_j
=\varphi\partial_{j+1}H_j+\varphi H_{j-1}\partial_j
=(\varphi H_{j-1})\partial_j.
$$
右辺は $P_\bullet$ の余鎖複体での余境界である。[余鎖ホモトピーのコホモロジー不変性](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-homotopy-invariance) の核・像の論法と同じであり、両方向の合成はコホモロジー上で恒等となる。

一方 $\operatorname{Hom}_R(R,M)\simeq M$ は $f\mapsto f(1)$ により得られ、逆は $m\mapsto(r\mapsto rm)$ である。右から $D$ を掛ける写像との前合成の1での値は $f(D)=Dm$。$N$ の場合は $f(N)=Nm$。従って次数0以降の余鎖複体は $M\xrightarrow{D}M\xrightarrow{N}M\xrightarrow{D}\cdots$ であり、正次数では両側周期複体と核・像が一致する。写像は係数準同型との後合成と可換なので同型は係数に関して自然である。
<!-- proof-end -->

例えば $C_2$ の自明作用の整数係数では $D=0,N=2$ 倍なので偶数次数は $\mathbb Z/2\mathbb Z$、奇数次数は零。符号作用の整数係数では $D=-2$ 倍、$N=0$ なので偶数次数は零、奇数次数は $\mathbb Z/2\mathbb Z$。同じ巡回群でも作用を変えれば障害の位置が逆転する。

## 3. 短完全列から接続写像を作る

$0\to A\xrightarrow{i}B\xrightarrow{p}C\to0$ が有限巡回群の加群の短完全列であるとする。すなわち $i$ は単射、$p$ は全射、$\ker p=i(A)$ で、両写像は群作用と可換である。各次数の[両側周期複体](#def-gco3-periodic-complex) で同じ短完全列が成立する。$d^q$ は各加群上の $D$ または $N$ であり、$i,p$ と可換である。個々のコホモロジー群の列が短完全になるとは限らないが、次の次数へ移る写像を加えると完全になる。

<a id="thm-gco3-six-term"></a>

<!-- formal-statement-start -->
> **定理（巡回群Tateコホモロジーの六項完全列）**
>
> 有限巡回群 $G$ の加群の短完全列 $0\to A\to B\to C\to0$ に対し、各 $\widehat H^q$ は $\widehat H^q(G,-)$ を表すものとして、次の列は周期的に続き完全である。
>
$$
\begin{gathered}
\widehat H^0(A)\to\widehat H^0(B)\to\widehat H^0(C)\\
\xrightarrow{\delta^0}\widehat H^1(A)\to\widehat H^1(B)
\to\widehat H^1(C)\xrightarrow{\delta^1}\widehat H^0(A).
\end{gathered}
$$
>
> 最後の群から最初の写像へ戻る。
<!-- formal-statement-end -->

接続写像は、商のサイクルを中央へ持ち上げ、微分を取って核の加群へ戻す操作である。持ち上げ自体がサイクルでなくても、その失敗が次の次数の類になる。

<!-- proof-start -->
### 証明

任意の整数 $q$ と $c\in C$ で $d^q c=0$ とする。$p(b)=c$ となる $b$ を選ぶ。$p(d^q b)=d^q c=0$ だから一意に $a\in A$ があり $i(a)=d^q b$。$i(d^{q+1}a)=d^{q+1}d^q b=0$、単射性から $a$ はサイクルである。$\delta^q[c]=[a]$ と置く。

$b$ を別の持ち上げにすると差は $i(x)$、対応する $a$ の差は $d^q x$ だから類は同じ。代表 $c$ を $c+d^{q-1}c'$ に変えるなら $p(b')=c'$ を選んで $b+d^{q-1}b'$ と持ち上げれば、微分は二乗零により不変。和の持ち上げとして持ち上げの和を使えるので加法性も成立する。

完全性を各位置で確認する。

- $B$ の位置：$p_*[b]=0$ なら $p(b)=d^{q-1}c'$。$p(b')=c'$ と持ち上げ、$b-d^{q-1}b'$ は $\ker p$ に入る。従って $i(a)=b-d^{q-1}b'$ と書け、微分を取ると $i(d^q a)=0$。よって $[b]=i_*[a]$。逆包含は $pi=0$。
- $C$ の位置：$\delta^q[c]=0$ なら上の $a=d^q x$ と書けるので $b-i(x)$ はサイクルかつ $p(b-i(x))=c$。逆に $c$ にサイクルの持ち上げがあれば接続類は零。
- $A$ の位置：$i_*[a]=0$ なら $i(a)=d^{q-1}b'$ と書ける。$c'=p(b')$ は $d^{q-1}c'=p(i(a))=0$ を満たし、$\delta^{q-1}[c']=[a]$。逆に接続類は中央で余境界となるので $i_*$ で消える。

これで全整数次数の長完全列が得られた。[巡回群の両側周期複体](#def-gco3-periodic-complex) の微分と構成は2次数ごとに同じだから、六項にまとめられる。
<!-- proof-end -->

具体例として自明作用の $C_2$ に対する短完全列

$$
0\to\mathbb Z\xrightarrow{2}\mathbb Z
\to\mathbb Z/2\mathbb Z\to0
$$

を考える。奇数次数の商の非零類1を中央の整数1へ持ち上げると、奇数微分 $N$ は2倍なので2。包含は2倍だから左側では1となり、偶数次数の非零類へ移る。接続写像がなければ完全性が失われる具体例である。

## 4. Herbrand商はなぜ乗法的か

Tate 群が有限なら、偶数次数と奇数次数の障害の個数を比べられる。個々の群は短完全列で単純に位数を掛け合わせることができない。六項完全列の全体で比を取ると、接続写像を含む全ての像の位数が相殺される。

<a id="def-gco3-herbrand"></a>

<!-- formal-statement-start -->
> **定義（Herbrand商）**
>
> 有限巡回群 $G$ の加群 $M$ で $\widehat H^0(G,M)$ と $\widehat H^1(G,M)$ がともに有限であるとき、Herbrand商を
>
$$
h_G(M)=\frac{|\widehat H^0(G,M)|}{|\widehat H^1(G,M)|}
$$
>
> とする。零群の位数は1である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco3-herbrand -->
**定義の確認**。 $C_2$ の自明作用の $\mathbb Z$ では $D=0,N=2$ 倍。偶数群は $\mathbb Z/2\mathbb Z$、奇数群は零で、両群は有限。従って $h_G(\mathbb Z)=2/1=2$。

符号作用の $\mathbb Z$ では $D$ は $-2$ 倍、$N$ は零写像なので偶数群は零、奇数群は $\mathbb Z/2\mathbb Z$ となる。従って $h_G(\mathbb Z)=1/2$。係数群自体が無限でも商は定義できる。
<!-- definition-example-end -->

<a id="thm-gco3-herbrand-multiplicative"></a>

<!-- formal-statement-start -->
> **定理（Herbrand商の乗法性）**
>
> 有限巡回群 $G$ の加群の短完全列 $0\to A\to B\to C\to0$ を取る。三つの加群のうち二つについて次数0と1の Tate 群が有限なら、残りについても有限であり
>
$$
h_G(B)=h_G(A)h_G(C)
$$
>
> が成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[巡回群Tateコホモロジーの六項完全列](#thm-gco3-six-term) の群を順に $X_0,\ldots,X_5$ とし、$X_6=X_0$ と読む。写像の像を $J_j=\operatorname{im}(X_j\to X_{j+1})$ とする。ここで $X_0,X_1,X_2$ は順に $A,B,C$ の偶数次数群、$X_3,X_4,X_5$ は同じ順の奇数次数群である。完全性により

$$
0\to J_{j-1}\to X_j\to J_j\to0
$$

が短完全（添字は法6）である。二加群の Tate 群が有限なら、未知の加群の二群はいずれも前後の群が有限である。$J_{j-1}$ は前の群の商、$J_j$ は次の群の部分群として有限で、$X_j$ も有限になる。

全群が有限になったので、各 $j$ について $|X_j|=|J_{j-1}||J_j|$。偶数添字の積と奇数添字の積はいずれも $\prod_{j=0}^5|J_j|$ である。従って

$$
|\widehat H^0(A)|\,|\widehat H^0(C)|\,|\widehat H^1(B)|
=|\widehat H^0(B)|\,|\widehat H^1(A)|\,|\widehat H^1(C)|.
$$

両辺を $|\widehat H^1(A)|\,|\widehat H^1(B)|\,|\widehat H^1(C)|$ で割ると、[Herbrand商](#def-gco3-herbrand) の定義から
$$
\frac{|\widehat H^0(A)|}{|\widehat H^1(A)|}
\frac{|\widehat H^0(C)|}{|\widehat H^1(C)|}
=\frac{|\widehat H^0(B)|}{|\widehat H^1(B)|}
$$
となる。
<!-- proof-end -->

<a id="thm-gco3-finite-module"></a>

<!-- formal-statement-start -->
> **命題（有限加群のHerbrand商は1）**
>
> 有限巡回群 $G$ と有限 $G$ 加群 $M$ について $h_G(M)=1$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[巡回群のTateコホモロジーの周期性](#thm-gco3-periodicity) により

$$
h_G(M)=\frac{|\ker D|/|NM|}{|\ker N|/|DM|}.
$$

有限性から $|\ker D||DM|=|M|$、$|\ker N||NM|=|M|$。従って分子・分母の比を整理すると

$$
h_G(M)=\frac{|\ker D||DM|}{|\ker N||NM|}
=\frac{|M|}{|M|}=1.
$$
<!-- proof-end -->

例えば $C_2$ の符号作用の $M=\mathbb Z/8\mathbb Z$ では偶数群は $\{0,4\}$、奇数群は $M/2M$ で、両方とも位数2である。有限係数の商1は各群が零であるという意味ではない。また有限性を外した整数係数では前述のように1とは限らない。

## 5. 局所体のノルム障害

有限巡回 Galois 拡大 $L/K$ で $G=\operatorname{Gal}(L/K)$、係数 $M=L^\times$ とする。加法表記の $N$ は積 $\prod_{g\in G}g(x)=N_{L/K}(x)$ に、$D$ は $s(x)/x$ に対応する。ここでは加法の零元が乗法の単位元 $1$ に対応する。[Tateコホモロジーの次数0と負1](#def-gco3-tate-low) で固定元は $K^\times$ だから

$$
\widehat H^0(G,L^\times)=K^\times/N_{L/K}(L^\times).
$$

[巡回型 Hilbert の定理90](../../ANF/ANF14/index.md#thm-anf14-cyclic90) により、ノルム1の元は $s(b)/b$ の形で書ける（逆比の流儀なら $b$ を逆元に取り替える）。従って $\ker N=DM$ であり、[巡回群の周期性](#thm-gco3-periodicity) により $\widehat H^1(G,L^\times)=0$（自明群）となる。

$K=\mathbb Q_3$、$L=K(i)$、$i^2=-1$ の場合を見よう。法3で $x^2+1$ は根を持たない。

もし $\mathbb Q_3$ に根があれば、その二乗は単元 $-1$ なので根も単元であり、法3に還元して矛盾する。従って二次式は $\mathbb Q_3$ 上既約で $[L:K]=2$ である。

$i$ はモニックな整数係数多項式の根なので整数環 $\mathcal O_L$ に属する。その剰余 $\bar i$ は法3の既約式 $X^2+1$ を満たすから、剰余体は $\mathbb F_3(\bar i)\simeq\mathbb F_9$ を含む。従って剰余次数 $f\ge2$ であり、[局所拡大の次数公式](../../ANF/ANF11/index.md#thm-anf11-ef-degree) から
$$
ef=[L:K]=2,\qquad e=1,\quad f=2.
$$
ゆえに非分岐である。生成元 $s$ は $i\mapsto-i$。[非分岐局所拡大のノルム・跡](../../ANF/ANF12/index.md#thm-anf12-unramified-norm) をこの拡大に適用すると、全単元はノルムであり、ノルムの付値は2の倍数である。

$$
N_{L/K}(L^\times)=3^{2\mathbb Z}\mathbb Z_3^\times.
$$

任意の $K^\times$ の元は $3^k u$（$u$ は単元）と一意に書けるので、付値の偶奇を取る写像がこのノルム群を核に持つ全射となる。よって

$$
\widehat H^0(G,L^\times)\simeq\mathbb Z/2\mathbb Z,\qquad
h_G(L^\times)=2.
$$

有限なのは Galois 群であり、係数群 $L^\times$ は無限である。従って[有限加群のHerbrand商は1](#thm-gco3-finite-module) を適用することはできない。なお絶対Galois群 $\operatorname{Gal}(K^{\mathrm{sep}}/K)$ は一般に無限の射有限群であり、その全元を足すノルムは本講では定義していない。有限商へ移る際にも係数作用と対象のコホモロジーを確認する必要がある。

## 6. 演習

### GCO3-A01 自明作用の有限係数

- Level: A

$C_4$ が $M=\mathbb Z/6\mathbb Z$ に自明に作用する。$D,N$ の核・像と次数0、負1の Tate 群を求めよ。

<!-- solution-start -->
**詳細解答。** $D=0,N=4$ 倍なので
$$
\ker D=M,\qquad DM=0.
$$
$4m=0$（法6）は $6\mid4m$、すなわち $3\mid m$ と同値だから $\ker N=\{0,3\}$。$m=0,1,\ldots,5$ を $4m$ に代入した像は順に $0,4,2,0,4,2$ だから $NM=\{0,2,4\}$。

[Tateコホモロジーの次数0と負1](#def-gco3-tate-low) に代入すると $\widehat H^0=M/\{0,2,4\}$ は位数2、$\widehat H^{-1}=\{0,3\}$ も位数2である。
<!-- solution-end -->

### GCO3-A02 符号作用の整数係数

- Level: A

$C_2$ の生成元が $\mathbb Z$ に符号反転で作用する。次数 $-4,-3,0,1,2$ の Tate 群とHerbrand商を求めよ。

<!-- solution-start -->
**詳細解答。** 符号反転の二乗は恒等である。$D$ は $-2$ 倍、$N$ は零写像なので
$$
\ker D=0,\quad NM=0,\qquad \ker N=\mathbb Z,\quad DM=2\mathbb Z.
$$
[巡回群のTateコホモロジーの周期性](#thm-gco3-periodicity) から偶数の $-4,0,2$ は零、奇数の $-3,1$ は $\mathbb Z/2\mathbb Z$。両群は有限で $h_G(M)=1/2$ となる。
<!-- solution-end -->

### GCO3-A03 非自明な法8の作用

- Level: A

$C_2=\langle s\rangle$ が $\mathbb Z/8\mathbb Z$ に $sm=3m$ と作用する。これが群作用であることを確認し、Tate 群の全次数を求めよ。

<!-- solution-start -->
**詳細解答。** $3^2=9\equiv1$（法8）だから3倍は自己同型で二乗が恒等。$D=2$ 倍、$N=4$ 倍。法8で $2m=0$ は $4\mid m$、$4m=0$ は $2\mid m$ と同値である。像はそれぞれ2の倍数、4の倍数全体となる。従って
$$
\begin{aligned}
\ker D&=\{0,4\},&NM&=\{0,4\},\\
\ker N&=\{0,2,4,6\},&DM&=\{0,2,4,6\}.
\end{aligned}
$$
偶数次数と奇数次数の核がそれぞれ分母と一致するので、[巡回群のTateコホモロジーの周期性](#thm-gco3-periodicity) により全次数で零群になる。
<!-- solution-end -->

### GCO3-A04 有限群一般の差

- Level: A

$G=C_2\times C_2=\langle a,b\rangle$ が $\mathbb Z$ に $a m=-m,bm=m$ と作用する。$M^G,I_GM,N_G$ と次数0、負1の Tate 群を求めよ。

<!-- solution-start -->
**詳細解答。** 二つの作用は可換かつ二乗が恒等なので群作用。$a$ の固定元は $2m=0$ を満たす零元だけである。$a,b,ab,1$ の差は順に $-2m,0,-2m,0$、従って $I_GM=2\mathbb Z$。ノルムは $m-m+m-m=0$。[Tateコホモロジーの次数0と負1](#def-gco3-tate-low) を使えば、零次は零、負1次は $\mathbb Z/2\mathbb Z$。この群は位数4だが全ての非単位元の位数が2なので巡回群ではなく、巡回群の全次数公式は適用しない。
<!-- solution-end -->

### GCO3-B01 群環の完全性を手で確かめる

- Level: B

$R=\mathbb Z[C_3]$ とし $x=a+bs+cs^2$ とする。ここで $D=s-1,N=1+s+s^2$ は群環の元、核は右乗法写像の核とする。$xD,xN$ を計算し、$\ker D=RN,\ker N=RD$ を示せ。

<!-- solution-start -->
**詳細解答。** $s^3=1$ より
$$
xD=(c-a)+(a-b)s+(b-c)s^2,
\qquad xN=(a+b+c)(1+s+s^2).
$$
前者が零なら $c=a,a=b,b=c$ なので $x=aN$。逆に $ND=0$。後者が零なら $a=-b-c$ なので
$$
x=b(s-1)+c(s^2-1)=D(b+c(1+s)).
$$
逆に $DN=0$ だから $RD$ はノルムの核に含まれる。両包含が成立し [巡回群のTateコホモロジーの周期性](#thm-gco3-periodicity) の自由分解の完全性を具体的に確認できた。
<!-- solution-end -->

### GCO3-B02 接続写像を計算する

- Level: B

$C_3$ の自明作用の短完全列 $0\to\mathbb Z\xrightarrow{3}\mathbb Z\to\mathbb Z/3\mathbb Z\to0$ で、$\delta^1$ を計算せよ。なぜ $\delta^0$ は零か。

<!-- solution-start -->
**詳細解答。** $D=0,N=3$ 倍なので、商の奇数群は $\mathbb Z/3\mathbb Z$。類 $[k]$ を中央の整数 $k$ に持ち上げると $d^1 k=3k$。左の包含は3倍だから $i^{-1}(3k)=k$。左の偶数群は $\mathbb Z/3\mathbb Z$ なので
$$
\delta^1[k]=[k].
$$
持ち上げを $k+3t$ に変えても左の類は $[k+3t]=[k]$ で同じ。
$\delta^0$ では微分 $D=0$ なのでどの持ち上げでも左の元は零。これは [巡回群Tateコホモロジーの六項完全列](#thm-gco3-six-term) の接続の構成そのものである。
<!-- solution-end -->

### GCO3-B03 有限商を除いても変わらない量

- Level: B

有限巡回群 $G$ の加群の短完全列 $0\to A\to B\to F\to0$ で $F$ が有限、$A$ のHerbrand商が定義できるとする。$B$ のHerbrand商が定義でき、$h_G(B)=h_G(A)$ であることを示せ。

<!-- solution-start -->
**詳細解答。** $F$ は有限なのでその Tate 群も有限。[有限加群のHerbrand商は1](#thm-gco3-finite-module) の計算により $|\ker D_F||D_FF|=|F|=|\ker N_F||N_FF|$ だから $h_G(F)=1$。仮定で $A$ の偶奇の群も有限である。[Herbrand商の乗法性](#thm-gco3-herbrand-multiplicative) により残る $B$ の偶奇の群が有限となり $h_G(B)=h_G(A)h_G(F)=h_G(A)$。係数が有限指数で変わっても比が保たれる理由は個々の群が同型だからではなく、完全列で位数の比が相殺されるからである。
<!-- solution-end -->

### GCO3-B04 正則作用で障害が消える

- Level: B

$C_n$ が群環 $R=\mathbb Z[C_n]$ に左乗法で作用するとき、全次数の Tate 群が零であることを示せ。

<!-- solution-start -->
**詳細解答。** $x=\sum_i a_i s^i$ とすると、$Dx=0$ は $a_{i-1}=a_i$ と同値だから $x=a_0N$。また $Nx=(\sum_i a_i)N$ で、任意の整数 $a$ に対し $N(a\cdot1)=aN$。よって $\ker D=NR$。
$Nx=0$ なら係数和が零なので
$$
x=\sum_{i=1}^{n-1}a_i(s^i-1)
=D\sum_{i=1}^{n-1}a_i\sum_{j=0}^{i-1}s^j.
$$
逆に $ND=0$。従って $\ker N=DR$。[巡回群のTateコホモロジーの周期性](#thm-gco3-periodicity) から両方の商が零、全次数で零となる。
<!-- solution-end -->

### GCO3-C01 局所体の付値と単元の障害

- Level: C

$L/K$ を $\mathbb Q_3$ 上の非分岐二次拡大（$K=\mathbb Q_3$）とし、$G=C_2$ とする。$U_L$ は整数環の単元群、$v_L$ は $v_L(3)=1$ と規格化した付値である。

1. $0\to U_L\to L^\times\xrightarrow{v_L}\mathbb Z\to0$ が $G$ 加群の短完全列であり、分裂することを示せ。
2. $L^\times$ の次数0と1の Tate 群を求め、Herbrand商を計算せよ。
3. $U_L$ の次数0と1の Tate 群を直接求め、乗法性と照合せよ。

<!-- solution-start -->
**詳細解答。** (1) 付値は積を和へ移す準同型で、付値0の元が単元なので核は $U_L$。$v_L(3^k)=k$ だから全射。任意の元は $x=3^ku$ と一意に書ける。Galois 自己同型は整数環と単元を保ち、3を固定するので $v_L(sx)=v_L(x)$。よって右側は自明作用とし、$k\mapsto3^k$ は $G$ 同変な右逆である。

(2) 固定元は $K^\times$。[非分岐局所拡大のノルム・跡](../../ANF/ANF12/index.md#thm-anf12-unramified-norm) によりノルム群は $3^{2\mathbb Z}\mathbb Z_3^\times$。付値の偶奇で割ると $\widehat H^0(G,L^\times)\simeq\mathbb Z/2\mathbb Z$。
[巡回型 Hilbert の定理90](../../ANF/ANF14/index.md#thm-anf14-cyclic90) によりノルム1の元は全て $s(b)/b$ の形であり、奇数群は零。従って $h_G(L^\times)=2$。

(3) $U_K=\mathbb Z_3^\times$ とする。非分岐なので $v_L$ の $K$ への制限は $v_3$ であり、
$$
U_L^G=U_L\cap K^\times=U_K.
$$
[非分岐局所拡大のノルム・跡](../../ANF/ANF12/index.md#thm-anf12-unramified-norm) は単元のノルムが $U_K$ 全体になることも与えるので零次は零。

$u\in U_L$ で $N(u)=1$ なら [巡回型 Hilbert の定理90](../../ANF/ANF14/index.md#thm-anf14-cyclic90) により $u=s(b)/b$。$b=3^k w$（$w\in U_L$）と分解すれば
$$
u=\frac{s(3^k)s(w)}{3^k w}=\frac{s(w)}{w}.
$$
従って単元の中でも差で表せるため奇数群も零で、$h_G(U_L)=1$。
自明作用の $\mathbb Z$ では偶数群は $\mathbb Z/2\mathbb Z$、奇数群は零だから $h_G(\mathbb Z)=2$。[Herbrand商の乗法性](#thm-gco3-herbrand-multiplicative) は $2=1\cdot2$ を与え、直接計算と一致する。ノルム障害はこの例では単元ではなく付値の偶奇にある。
<!-- solution-end -->

## 7. まとめ

有限群のノルムは余不変元から固定元への写像を与え、その核と余核が負1次と零次の Tate 群である。巡回群では差とノルムの二つの微分が交互に現れ、正次数の通常コホモロジーもこの複体で計算できる。Herbrand商は六項完全列から乗法性を持ち、有限係数では1になる。次講ではノルムや Hilbert 90 と関係する Kummer 理論および Brauer 群へ進む。

## 参考文献

- J. S. Milne, [Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf), Chapter II（群コホモロジー、Tate群とHerbrand商）。
