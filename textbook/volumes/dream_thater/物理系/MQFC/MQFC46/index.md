# MQFC46 量子Ward恒等式と異常

前提講座：[MQFC40 Epstein–Glaser帰納構成](../MQFC40/index.md)、[MQFC45 BV形式とゲージ不変観測量](../MQFC45/index.md)、[MQFC42 くりこみ処方の変更](../MQFC42/index.md)、[QFT39 軸性Ward恒等式](../../QFT/QFT39/index.md)、[QFT40 カイラルゲージ異常](../../QFT/QFT40/index.md)。

古典作用から作った微分は二回作用させると零になった。しかし量子論では積分測度の変化も考慮する必要がある。古典作用を保つ変換でも、量子測度を保つとは限らない。どの破れなら作用に反項を加えて取り除けるのか、どの破れは反項では取り除けないのかを区別したい。

本講では有限個の場・反場の多項式代数で量子補正の代数的機構を導く。最後に時空上の局所的な反項と既習の異常計算との対応を述べる。無限次元で同一点の二つの汎関数微分を無条件に取ることはしない。

## 1. 測度の変化を記録する二階微分

[前講のBV反場代数](../MQFC45/index.md#def-mqfc45-bv-algebra) を複素数上で取り、これを $\mathcal A$ と書く。場 $q^i$ の偶奇を $e_i$、反場の偶奇を $1-e_i$ とする。

斉次元 $F$ のghost数を $\operatorname{gh}(F)$、偶奇を $f=|F|$ と書く。偶奇はghost数を2で割った余りである。$i=1,\ldots,N$ は独立な生成元の組の番号であり、反場の星は複素共役ではない。

微分は [BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) の規約を用いる。生成元 $z$ について $\partial_z^L$ は他の生成元を固定する左微分であり、右微分との関係は

$$
\partial_z^RF=(-1)^{|z|(|F|+1)}\partial_z^LF
$$

である。作用素の積は右から作用させる。以下で右微分を明示しない偏微分は左微分とする。偶変数の微分は通常の多項式の偏微分と一致する。

そこで共役組ごとの二階微分を足し合わせる作用素を導入する。

例えば偶変数 $x$ と奇反場 $x^*$ の積 $xx^*$ を両方の変数で微分すると1になる。この操作は一階の微分では見えない積の交差項を取り出す。場が奇の場合も同じ反括弧と整合するよう符号を付ける。$\mathcal A[[\hbar]]$ は偶の形式変数 $\hbar$ の非負整数冪を並べた級数の代数で、各係数は $\mathcal A$ の多項式とする。級数の収束は要求しない。

<a id="def-mqfc46-bv-laplacian"></a>

<!-- formal-statement-start -->
> **定義（有限BVラプラシアン）**
> 有限個の共役な場・反場からなるBV反場代数 $\mathcal A$ を取り、$e_i$ を場 $q^i$ の偶奇とする。左微分を用いて奇の線形作用素を

$$
\Delta=\sum_i(-1)^{e_i}\partial_{q^i}^L\partial_{q_i^*}^L
$$

> と定める。形式変数 $\hbar$ は偶でghost数0とし、この作用素および反括弧を $\mathcal A[[\hbar]]$ へ係数ごとに延長する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mqfc46-bv-laplacian -->
### 直接例：偶の場と奇の場の違い

**定義の確認**：場 $x,c$ のghost数をそれぞれ0,1とする。[BV反場代数](../MQFC45/index.md#def-mqfc45-bv-algebra) の条件から反場 $x^*,c^*$ のghost数はそれぞれ $-1,-2$。共役組のghost数の和はどちらも $-1$ である。$x$ は偶、$c$ は奇なので定義の符号 $(-1)^{e_i}$ は順に $+1,-1$ となる。従って

$$
\Delta=\partial_x^L\partial_{x^*}^L
-\partial_c^L\partial_{c^*}^L.
$$

$F=x^*xc$ なら最初の反場微分は $xc$、続いて $x$ 微分は $c$、第二組の寄与は零である。従って

$$
\Delta F=c.
$$

$F$ はghost数0、像は1である。一方、$G=c^*c$ では第一組の寄与が零であり、第二組は

$$
\partial_{c^*}^LG=c,\qquad
\Delta G=-\partial_c^L c=-1.
$$

こちらでもghost数は $-1$ から0へ上がる。各組には奇微分が一つ含まれるため偶奇も反転する。

左微分は複素数上線形なので、その合成と和である $\Delta$ も線形である。例えば

$$
\Delta(F+\hbar G)=c-\hbar
$$

となり、形式変数は微分せず係数ごとに計算することも確認できる。
<!-- definition-example-end -->

この作用素は積を一階の導分として微分するのではない。積を微分して生じる余分な項が、古典論で既に使った反括弧と一致する。

<a id="thm-mqfc46-delta-identities"></a>

<!-- formal-statement-start -->
> **定理（有限BVラプラシアンの恒等式）**
> 有限BVラプラシアン $\Delta$ はghost数1を持ち、$\Delta^2=0$ を満たす。斉次多項式 $F,G$ に対し $f=|F|$ とすると

$$
\Delta(FG)=(\Delta F)G+(-1)^f F\Delta G+(-1)^f(F,G).
$$

$$
\Delta(F,G)=(\Delta F,G)+(-1)^{f+1}(F,\Delta G).
$$
<!-- formal-statement-end -->

### 証明の見取り図

二つの偏微分を積に順に作用させる。両方が同じ因子を微分する二項と、別々の因子を微分する二項が出る。後者を右微分の符号へ読み替えれば反括弧になる。最後の恒等式は、積に二回 $\Delta$ を作用させて零になることから取り出せる。

<!-- proof-start -->
### 証明

$q=q^i,\ p=q_i^*,\ e=e_i$ と略し、$\Delta_i=(-1)^e\partial_q^L\partial_p^L$ と置く。$\operatorname{gh}(q)+\operatorname{gh}(p)=-1$ より二階微分のghost数は1である。各組の二階微分の平方は零である。[左微分の順序を交換する計算](../MQFC45/index.md#prop-mqfc45-gauge-shift) により、生成元 $u,v$ の左微分は

$$
\partial_u^L\partial_v^L
=(-1)^{|u||v|}\partial_v^L\partial_u^L.
$$

各組では奇微分が一つ、偶微分が一つなので順序を交換でき、奇微分の平方は零になる。異なる組を交換する場合は奇微分同士だけが負号を作り、$\Delta_i\Delta_j=-\Delta_j\Delta_i$ となる。従って

$$
\Delta^2=\sum_i\Delta_i^2+
\sum_{i<j}(\Delta_i\Delta_j+\Delta_j\Delta_i)=0.
$$

以下では $F_q=\partial_q^LF$、$F_p=\partial_p^LF$ と書き、$G$ についても同じ略記を使う。添字は成分番号ではなく微分する生成元を表す。[BV反括弧の定義における左微分の積則](../MQFC45/index.md#def-mqfc45-antibracket) により、まず

$$
\partial_p^L(FG)=F_pG+(-1)^{(e+1)f}FG_p
$$

となる。さらに $(-1)^e\partial_q^L$ を作用させると

$$
\begin{aligned}
\Delta_i(FG)={}&(\Delta_i F)G+(-1)^f F\Delta_i G\\
&+(-1)^{ef+e}F_pG_q\\
&+(-1)^{e+(e+1)f}F_qG_p.
\end{aligned}
$$

第三項は $F_p$ の偶奇が $f+e+1$ なので、指数が $e+e(f+e+1)\equiv ef+e$ となる。第四項の指数は $f+e(f+1)$。一方、[BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) において右微分を左微分に直すと

$$
(-1)^f(F,G)_i=
(-1)^{f+e(f+1)}F_qG_p
-(-1)^{f+(e+1)(f+1)}F_pG_q.
$$

後者の負号込みの指数は $f+(e+1)(f+1)+1\equiv ef+e$。従って交差項は一致する。

全組の和を取れば第一の積の恒等式を得る。

次にこの積の恒等式の右辺へ再度 $\Delta$ を作用させる。$\Delta^2F=\Delta^2G=0$ なので

$$
\begin{aligned}
0={}&(-1)^{f+1}(\Delta F)(\Delta G)
+(-1)^{f+1}(\Delta F,G)\\
&+(-1)^f(\Delta F)(\Delta G)
+(F,\Delta G)+(-1)^f\Delta(F,G).
\end{aligned}
$$

最初と第三の項が相殺する。残りを $(-1)^f$ で割って移項すると第二の恒等式を得る。
<!-- proof-end -->

例えば $F=x,G=x^*$ とすれば両者の $\Delta$ は零なのに $\Delta(FG)=1$ であり、その差は $(x,x^*)=1$ そのものである。

## 2. 量子補正とWard作用素

[古典マスター方程式](../MQFC45/index.md#def-mqfc45-master-equation) を満たす作用 $S$ を取り、古典微分を $s=(S,\cdot)$ とする。古典論では [マスター方程式とBV冪零性](../MQFC45/index.md#thm-mqfc45-master-nilpotency) によって $s^2=0$ だった。

量子論では $\hbar$ を形式変数として、作用に高次の補正を加える。ここで形式級数は係数ごとの代数計算を表し、収束は仮定しない。補正を含めた形式作用を $W$ と書く。ここから添字のない $i$ は虚数単位を表し、実時間の指数 $e^{iW/\hbar}$ に対応する符号を使う。量子マスター方程式とは、古典の反括弧の条件に測度の変化を表す $\Delta$ の項を加え、その差が零となることを要求する条件である。その差を破れと呼び、古典微分にも同じ量子補正を加えて、作用に対する条件と多項式への作用を一緒に調べる。

<a id="def-mqfc46-qme"></a>

<!-- formal-statement-start -->
> **定義（有限模型の量子マスター方程式）**
> 古典マスター方程式を満たすghost数0の偶元 $S$ を固定する。各 $W_k$ がghost数0の偶多項式である形式作用

$$
W=S+\sum_{k\ge1}\hbar^k W_k
$$

> に対し、その破れ $A(W)$ と量子Ward作用素 $D_W$ を

$$
A(W)=\tfrac12(W,W)-i\hbar\Delta W,
\qquad D_W F=(W,F)-i\hbar\Delta F
$$

> と定める。$A(W)=0$ が量子マスター方程式である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mqfc46-qme -->
### 直接例：シフトと量子補正

**定義の確認**：場 $x,c$ を上と同じ次数で取り、$S=x^*c$ とする。$S$ は偶でghost数0。$x$ の微分と $c^*$ の微分が零なので、各共役組の反括弧の二項はともに零となり、$(S,S)=0$ を得る。$\Delta S=0$ なので $W=S$ なら $A(W)=0$。[BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) の定義と $\Delta x=\Delta c=0$ から

$$
D_Wx=-\partial_{x^*}^RS=c,\qquad
D_Wc=-\partial_{c^*}^RS=0.
$$

$W=S+\hbar x^2$ に変えても補正の係数 $x^2$ はghost数0の偶多項式なので、形式作用の条件を満たす。しかし $\Delta W=0$ であり、

$$
(S,x^2)=-(-c)2x=2xc,\qquad (x^2,x^2)=0.
$$

偶元同士の括弧は対称なので、[BV反括弧の交換則](../MQFC45/index.md#thm-mqfc45-antibracket-identities) により

$$
A(W)=\frac12(2\hbar(S,x^2))=2\hbar xc.
$$

$x,c$ は独立な生成元なので $xc\ne0$。補正を入れただけでは方程式は保たれない。
<!-- definition-example-end -->

なぜこの式をWard恒等式と結び付けるのか。指数を形式的に扱うため、一時的に独立な偶の変数 $t$ を導入する。[有限BVラプラシアンの恒等式](#thm-mqfc46-delta-identities) を繰り返すと、偶元 $W$ に対し

$$
\Delta(W^n)=nW^{n-1}\Delta W
+\frac{n(n-1)}2 W^{n-2}(W,W)
$$

を得る。帰納の一段を確認する。$W$ が偶なので、[BV反括弧の交換則と積則](../MQFC45/index.md#thm-mqfc45-antibracket-identities) から $(W^n,W)=(W,W^n)=nW^{n-1}(W,W)$ となる。積の恒等式へ帰納の仮定を入れると

$$
\begin{aligned}
\Delta(W^{n+1})
&=\Delta(W^n)W+W^n\Delta W+(W^n,W)\\
&=(n+1)W^n\Delta W\\
&\quad+\left(\frac{n(n-1)}2+n\right)W^{n-1}(W,W).
\end{aligned}
$$

係数は $n(n+1)/2$ となり、$n+1$ の式が得られる。$n=0,1$ では第二項を零とする。$t$ の形式級数として足すと

$$
\Delta(e^{tW})=e^{tW}(t\Delta W+t^2(W,W)/2).
$$

同じ積の恒等式をもう一度用いると

$$
\Delta(e^{tW}F)=e^{tW}
\left(\Delta F+t(W,F)+(t\Delta W+t^2(W,W)/2)F\right).
$$

括弧内だけに $t=i/\hbar$ を代入する。負の冪が有限個だけ現れる形式Laurent級数として、次の係数恒等式を得る。

$$
\begin{aligned}
t\Delta W+\tfrac{t^2}2(W,W)
&=-\hbar^{-2}A(W),\\
\Delta F+t(W,F)&=(i/\hbar)D_W F.
\end{aligned}
$$

量子マスター方程式が成立すれば第一式は零になる。指数自体を $\mathcal A[[\hbar]]$ の元と主張するのではなく、指数を除いた係数恒等式として理解する。

積分でこの関係を用いるには、指数を扱える別の設定と全微分の積分が消える境界条件が必要である。その条件があり、挿入を含む積分が存在すれば、左辺の積分が零となる。さらに挿入なしの指数の積分値が有限かつ非零で、それを分母として正規化できる場合には挿入 $D_WF$ の期待値が零になる。これが量子Ward恒等式の有限模型での動機である。本講の代数計算には積分の存在を仮定しない。

<a id="thm-mqfc46-consistency"></a>

<!-- formal-statement-start -->
> **定理（有限模型の量子整合条件）**
> 上の有限BV代数の形式作用 $W$ について、任意の多項式形式級数 $F$ に対し

$$
D_W^2 F=(A(W),F),\qquad D_W A(W)=0.
$$

> 特に量子マスター方程式が成立すれば $D_W^2=0$ である。
<!-- formal-statement-end -->

### 証明の見取り図

古典微分を二度作用させた項は前講の[BV反括弧の基本恒等式](../MQFC45/index.md#thm-mqfc45-antibracket-identities)で一つの括弧にまとめる。混合項を第1節の恒等式で整理すると $\Delta W$ の括弧が残る。さらに破れそのものに量子微分を作用させると、三重反括弧が消え、混合項も相殺される。

<!-- proof-start -->
### 証明

$W$ は偶なので [BV反括弧の基本恒等式](../MQFC45/index.md#thm-mqfc45-antibracket-identities) より

$$
(W,(W,F))=\tfrac12((W,W),F).
$$

[有限BVラプラシアンの恒等式](#thm-mqfc46-delta-identities) に $F=W$ を第一引数として入れると

$$
\Delta(W,F)=(\Delta W,F)-(W,\Delta F).
$$

従って

$$
\begin{aligned}
D_W^2 F={}&(W,(W,F))\\
&-i\hbar\{(W,\Delta F)+\Delta(W,F)\}\\
&-\hbar^2\Delta^2 F\\
={}&(\tfrac12(W,W)-i\hbar\Delta W,F).
\end{aligned}
$$

次に [BV反括弧のJacobi恒等式と交換則](../MQFC45/index.md#thm-mqfc45-antibracket-identities) へ三引数とも $W$ を代入すると $2(W,(W,W))=((W,W),W)$。交換則では $(W,W)$ が奇なので右辺は $-(W,(W,W))$。係数体は複素数だから3で割れて $(W,(W,W))=0$。

また、$\Delta(W,W)=(\Delta W,W)-(W,\Delta W)$ であり、交換則より $(\Delta W,W)=-(W,\Delta W)$。ゆえに

$$
\Delta(W,W)=-2(W,\Delta W).
$$

これらを $D_W A(W)$ の展開に入れると

$$
\begin{aligned}
D_W A(W)={}&\tfrac12(W,(W,W))-i\hbar(W,\Delta W)\\
&-\tfrac{i\hbar}2\Delta(W,W)-\hbar^2\Delta^2W\\
={}&0.
\end{aligned}
$$

これで二式が成立する。
<!-- proof-end -->

## 3. 最初の破れを反項で消せる条件

量子補正を低次から決め、初めて残った破れの $\hbar^n$ の係数を $A_n$ と書く。この係数は任意に選べるわけではない。直前の整合条件が、古典微分に関する閉性を要求する。

<a id="thm-mqfc46-obstruction"></a>

<!-- formal-statement-start -->
> **定理（最初の異常と反項の障害）**
> 有限BV代数の形式作用 $W$ の定数項 $S$ が古典マスター方程式を満たすとする。$n\ge1$ とし

$$
A(W)=\hbar^n A_n+O(\hbar^{n+1})
$$

> とする。ここで $O(\hbar^k)$ は次数 $k$ 未満の係数が零という意味である。$s=(S,\cdot)$ とすると $sA_n=0$。ghost数0の偶多項式 $B$ で $W'=W+\hbar^nB$ と変更すると

$$
A(W')=\hbar^n(A_n+sB)+O(\hbar^{n+1}).
$$

> 従って次数 $n$ の破れを消せる必要十分条件は、$A_n$ が $s$ の像に属することである。
<!-- formal-statement-end -->

### 証明の見取り図

量子整合条件の次数 $n$ を比較する。$\Delta$ の項には余分な $\hbar$ があるため、その次数では古典微分しか残らない。反項を加えたときは反括弧の交差項だけが同じ次数に寄与する。

<!-- proof-start -->
### 証明

[有限模型の量子整合条件](#thm-mqfc46-consistency) から $0=D_W A(W)$。$W=S+O(\hbar)$ を入れると、反括弧と $\Delta$ の係数比較は

$$
\begin{aligned}
(W,A(W))&=\hbar^n(S,A_n)+O(\hbar^{n+1}),\\
-i\hbar\Delta A(W)&=-i\hbar^{n+1}\Delta A_n+O(\hbar^{n+2})
\end{aligned}
$$

となるので

$$
0=\hbar^n(S,A_n)+O(\hbar^{n+1}).
$$

形式級数の係数比較で $sA_n=0$。次に $W,B$ がともに偶であるため [BV反括弧の交換則](../MQFC45/index.md#thm-mqfc45-antibracket-identities) から $(W,B)=(B,W)$。直接展開すると

$$
\begin{aligned}
A(W')-A(W)={}&\hbar^n(W,B)\\
&+\tfrac12\hbar^{2n}(B,B)-i\hbar^{n+1}\Delta B.
\end{aligned}
$$

$n\ge1$ より $2n\ge n+1$、また $(W,B)=(S,B)+O(\hbar)$。従って次数 $n$ の差は $sB$ である。$A_n+sB=0$ なら $A_n=s(-B)$。逆に $A_n=sU$ なら $B=-U$ を選べばよい。
<!-- proof-end -->

[前講のマスター方程式とBV冪零性](../MQFC45/index.md#thm-mqfc45-master-nilpotency) により $s^2=0$ だから、[BRSTコホモロジー](../../QFT/QFT29/index.md#def-qft29-brst-cohomology) と同じ構成でghost数1の閉元をghost数0の像で割った空間

$$
H^1(s)=\ker(s:\mathcal A^1\to\mathcal A^2)/
s(\mathcal A^0)
$$

で $[A_n]$ を考えられる。ここで $\mathcal A^k$ はghost数 $k$ の斉次部分空間、$[A_n]$ は $s$ の像を法とした同値類である。

次数 $n$ の破れ $A_n$ はghost数1であり、$sA_n=0$ なのでこの商の元を与える。同次数の反項を変えると $sB$ だけ変化するため、類が零かどうかはその選択によらない。ただし、許される反項の空間を狭く指定した場合には、その空間内に原始元が必要になる。一次の破れを消しても二次以降の破れが自動で消えるとは限らない。

例えば $W=S+\hbar W_1+\hbar^2W_2+O(\hbar^3)$ とすれば、各次数の係数は

$$
A_1=sW_1-i\Delta S,
$$

$$
A_2=sW_2+\tfrac12(W_1,W_1)-i\Delta W_1.
$$

一次では測度項を打ち消すが、二次ではすでに選んだ $W_1$ の括弧と微分も入る。

## 4. 消える破れと消えない破れを計算する

### シフト方向がある模型

場 $x,y,c$ のghost数を $0,0,1$ とし、対応する反場を取る。次の作用を使う。

$$
S=x^*c+y^*yc.
$$

各項はghost数0の偶元である。[BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) で $(S,S)$ の $x$ 組は $\partial_x S=0$、$c$ 組は $\partial_{c^*}S=0$ によって消える。$y$ 組の二つの微分の積は $c^2=0$ によって零。従って古典マスター方程式が成立する。

左反場微分から $\partial_{x^*}^L S=c,\ \partial_{y^*}^L S=yc$。右反場微分は $|S|=0$ かつ $|x^*|=|y^*|=1$ なのでそれぞれ負号が付く。[BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) の第二項から

$$
sx=-\partial_{x^*}^R S=c,\qquad
sy=-\partial_{y^*}^R S=yc
$$

を得る。さらに

$$
\Delta S=\partial_x c+\partial_y(yc)=c.
$$

$W=S$ の最初の破れは $A_1=-ic$ だが $A_1=s(-ix)$。[最初の異常と反項の障害](#thm-mqfc46-obstruction) により $W_1=ix$ と選べばよい。$W_1$ は反場を含まないので $\Delta W_1=0$、$(W_1,W_1)=0$。従って $W=S+i\hbar x$ は全次数で $A(W)=0$ を満たす。

### シフト方向を除くとどうなるか

今度は場を $y,c$ だけにして $S=y^*yc$ とする。先ほどと同じ理由で $(S,S)=0,\ \Delta S=c$。しかし $sy=yc$ であり、$sx=c$ に相当する生成元はもうない。

反括弧の定義から生成元での微分は

$$
sy=yc,\quad sc=0,\quad sy^*=y^*c,\quad sc^*=y^*y.
$$

実際、$y$ は偶なので $sy^*=\partial_y^R S=\partial_y^LS=y^*c$。$c$ は奇であり、左微分が奇の $y^*$ を越えると負号が付く。従って

$$
\partial_c^LS=-y^*y,\qquad
sc^*=\partial_c^RS=-\partial_c^LS=y^*y.
$$

[マスター方程式とBV冪零性](../MQFC45/index.md#thm-mqfc45-master-nilpotency) により $s$ は奇の導分なので、任意の多項式の像は $y,y^*$ が生成するイデアル $I$ に属する。各単項式の積を微分した項には上の生成元の像が一つ含まれるからである。

代入 $y=y^*=c^*=0$ は $I$ の全元を零へ送るが、$c$ は非零の奇生成元として残す。従って $c$ は $s$ の像に属さない。$sc=0$ なので $[c]\ne0$。この代数の範囲では $sW_1=ic$ を満たす多項式はなく、量子マスター方程式の一次補正が存在しない。

この反例で重要なのは許される関数の範囲である。例えば正の実数 $y$ 上の滑らかな関数に $s$ を連鎖律で延長する別の模型なら、

$$
s\log y=\frac{d\log y}{dy}\,sy=\frac1y\,yc=c
$$

となる。ここでは $y>0$ のため対数と $1/y$ が定義される。多項式の範囲における障害を、任意の関数の範囲の障害と取り違えてはいけない。

## 5. 時空上の量子場との接続

[Epstein–Glaser帰納構成の対角延長](../MQFC40/index.md#thm-mqfc40-diagonal-extension) では、全点が一致する部分で時間順序積の延長を選ぶ。さらに [処方変更の低次展開](../MQFC42/index.md#thm-mqfc42-low-order-change) によって、二次の局所変更は後の次数にも伝わることを学んだ。対称性を保つ処方を選ぶには、この局所変更の自由度を使う。

時空上では、まず[局所多項式上のBRST冪零性](../MQFC44/index.md#thm-mqfc44-jet-nilpotency) で得たような古典微分 $s$ と許される局所汎関数の空間を固定する。局所的な破れを積分密度で表すと、密度の全発散を加えてもコンパクト支持の下で積分値は変わらない。したがって密度による表現では $s$ の像だけでなく全発散による同値性も考える必要がある。具体的に、ghost数1の密度 $a$ をghost数0の反項密度 $b$ とghost数1の電流 $j^\mu$ を使って（$\mu$ は時空座標の番号で、同じ添字の和を取る。$\partial_\mu$ は時空座標による偏微分で、生成元の左微分とは異なる）

$$
a=sb+\partial_\mu j^\mu
$$

と書けるなら、積分した破れは $s\int b$ となる。ここでは $s$ が積分と交換し、境界項が零となる条件を仮定している。例えば $j^\mu$ がコンパクト支持の滑らかな密度なら、各座標方向の積分で $\int \partial_\mu j^\mu=0$。従って反項 $-\int b$ が許される場合は積分した破れを取り除ける。有限模型と同型の次数別整合条件が場の理論でも確立され、許される局所汎関数の空間が $s$ で保たれるなら、そこでの閉元と完全元の商が障害を表す。

実際の場の量子論では有限模型の $\Delta$ に対応する操作をそのまま適用すると、同一点の分布の積が現れ得る。整合条件を得るには、適切にくりこまれたWard恒等式、破れの局所性、許容反項の次数・対称性などの条件が必要である。本講の有限模型の定理はそれらの解析的存在を保証するものではない。

既習の二種類の異常を比べよう。[Euclid軸性Ward恒等式とABJ異常](../../QFT/QFT39/index.md#thm-qft39-axial-ward-anomaly) は、古典的な質量零の大域軸性対称性が測度の正則化によって破れる具体的計算である。ベクトル型ゲージ対称性が維持されていても軸性電流の発散は残り得る。

一方、[一ループ局所異常の群論係数](../../QFT/QFT40/index.md#prop-qft40-triangle-factor) はゲージ対称性に関する検査である。一つの $U(1)$ の場合、[左巻き場による数え方](../../QFT/QFT40/index.md#def-qft40-left-handed-list) に従い、$f$ 番目の一成分の左巻き場の電荷を $q_f$ とする。[三角異常の対称三次跡](../../QFT/QFT40/index.md#def-qft40-cubic-anomaly-tensor) で用いる $\{X,Y\}=XY+YX$ は反交換子、$\operatorname{tr}$ は跡である。生成子が一成分の数 $q_f$ なら

$$
\operatorname{tr}(q_f\{q_f,q_f\})=2q_f^3.
$$

独立な場の寄与を足せば対称三次跡は $2\sum_f q_f^3$ となる。例えば電荷 $1,1,-2$ では一次和が零でも、三次和と対称三次跡の和はそれぞれ

$$
\sum_f q_f^3=1+1-8=-6,\qquad
2\sum_f q_f^3=-12
$$

となる。ゲージ異常の局所的な相殺は電荷の一次和だけでは判定できない。[最小標準模型の一世代の摂動的ゲージ異常相殺](../../QFT/QFT40/index.md#thm-qft40-standard-model-cancellation) は実際の表現の組合せでこの種の係数が消えることを示した。

これらの場の計算と有限模型で共通する考え方は、古典対称性の確認、量子論での破れの計算、整合性と許容反項による除去の判定を分けることである。三角係数が消えることだけから全次数の異常消去や大域的な整合性を結論することはできない。

## 6. 演習

### 演習 MQFC46-A1：奇の場の符号
- Level: A

場 $x,c$ をghost数0,1とし、$F=x^*x^3c,\ G=c^*c$ とする。$\Delta F,\Delta G,\Delta^2F$ を求めよ。

<!-- solution-start -->
**詳細解答**

[有限BVラプラシアン](#def-mqfc46-bv-laplacian) の第一組では $\partial_{x^*}^LF=x^3c$、さらに $x$ 微分で $3x^2c$ となる。$F$ は $c^*$ を含まないので第二組は零。従って $\Delta F=3x^2c$。$G$ の第一組は零、第二組は $-\partial_c^L c=-1$ なので $\Delta G=-1$。$3x^2c$ は反場を含まないため $\Delta^2F=0$。
<!-- solution-end -->

### 演習 MQFC46-A2：積の交差項
- Level: A

偶の場 $x$、奇の反場 $x^*$ について $F=x^2,\ G=x^*x$ とする。$\Delta(FG)$ と $\Delta F,\Delta G,(F,G)$ をそれぞれ計算し積の恒等式を確かめよ。

<!-- solution-start -->
**詳細解答**

$FG=x^*x^3$ で $\partial_{x^*}^L(FG)=x^3$、従って $\Delta(FG)=3x^2$。一方 $\Delta F=0,\ \Delta G=\partial_x^L x=1$。[BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) の第一項は $2x\cdot x=2x^2$、第二項は反場微分が零である。$F$ は偶なので [有限BVラプラシアンの恒等式](#thm-mqfc46-delta-identities) の右辺は $0+x^2+2x^2=3x^2$ と一致する。
<!-- solution-end -->

### 演習 MQFC46-A3：一次係数
- Level: A

$S=x^*c,\ W=S+\hbar\lambda x$（$\lambda\in\mathbb C$）とする。$A(W)$ を全次数で計算し、方程式の成立条件を求めよ。

<!-- solution-start -->
**詳細解答**

第2節の直接例で確認したように、$S$ は [古典マスター方程式](../MQFC45/index.md#def-mqfc45-master-equation) を満たし $\Delta S=0$。$\lambda x$ も反場を含まないので $\Delta(\lambda x)=0,\ (\lambda x,\lambda x)=0$。[BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) の右反場微分は $\partial_{x^*}^R S=-c$ だから $(S,\lambda x)=\lambda c$。[有限模型の量子マスター方程式](#def-mqfc46-qme) に代入すると

$$
A(W)=\hbar\lambda c.
$$

$c$ は非零の生成元だから $\lambda=0$ が必要十分である。
<!-- solution-end -->

### 演習 MQFC46-A4：異常の閉性
- Level: A

$S=x^*c,\ W=S+\hbar x^3$ とする。$A_1$ と $sA_1$ を計算し、反項を一つ求めよ。

<!-- solution-start -->
**詳細解答**

$\Delta S=\Delta x^3=0$。$sx=c$ なので $(S,x^3)=3x^2c$、従って $A_1=3x^2c$。[BV微分の奇の積則](../MQFC45/index.md#thm-mqfc45-master-nilpotency) と $sc=0$ により

$$
sA_1=6xc^2+3x^2sc=0.
$$

$s(-x^3)=-3x^2c$ なので [最初の異常と反項の障害](#thm-mqfc46-obstruction) から $B=-x^3$ を加えればよい。この例では変更後は $W=S$ となり全次数の破れが消える。
<!-- solution-end -->

### 演習 MQFC46-B1：冪零性の破れを直接確認する
- Level: B

$W=x^*c+\hbar x^2$ として $D_W^2x^*$ を直接計算し、$(A(W),x^*)$ と比較せよ。

<!-- solution-start -->
**詳細解答**

$\Delta x^*=0$、[BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) から $(W,x^*)=\partial_x^R W=2\hbar x$ だから $D_Wx^*=2\hbar x$。$\Delta x=0$、$(W,x)=c$ なので

$$
D_W^2x^*=2\hbar c.
$$

一方 $A(W)=2\hbar xc$。$x$ は偶だから右微分は左微分と一致し、$(A(W),x^*)=\partial_x^R(2\hbar xc)=2\hbar c$。これは [有限模型の量子整合条件](#thm-mqfc46-consistency) と一致し、破れを残すと二回作用が零にならない実例である。
<!-- solution-end -->

### 演習 MQFC46-B2：二次に現れる新しい条件
- Level: B

古典マスター方程式を満たす $S$ とghost数0の偶多項式 $U,V$ を取り、形式作用 $W=S+\hbar U+\hbar^2 V$ に対して $A(W)$ の三次係数まで展開せよ。$sU=i\Delta S$ を満たすとき、二次の条件が一次の条件と異なる理由を説明せよ。

<!-- solution-start -->
**詳細解答**

各元が偶なので [BV反括弧の交換則](../MQFC45/index.md#thm-mqfc45-antibracket-identities) により反括弧は互いに対称である。$(S,S)=0$ を使うと

$$
\begin{aligned}
\tfrac12(W,W)={}&\hbar(S,U)+\hbar^2((S,V)+(U,U)/2)\\
&+\hbar^3(U,V)+\hbar^4(V,V)/2.
\end{aligned}
$$

また

$$
-i\hbar\Delta W=-i\hbar\Delta S-i\hbar^2\Delta U-i\hbar^3\Delta V.
$$

従って係数は

$$
\begin{aligned}
A_1&=sU-i\Delta S,\\
A_2&=sV+(U,U)/2-i\Delta U,\\
A_3&=(U,V)-i\Delta V.
\end{aligned}
$$

一次の条件は $A_1=0$ を与えるだけである。二次で必要なのは $sV=i\Delta U-(U,U)/2$。$V=0$ とした作用の一次の破れは零で、二次係数は $(U,U)/2-i\Delta U$ である。[最初の異常と反項の障害](#thm-mqfc46-obstruction) を $n=2$ で適用すると、この係数は $s$ で閉じている。その負号を取った右辺も閉じているが、像に属するかは別に判定する必要がある。
<!-- solution-end -->

### 演習 MQFC46-B3：多項式の障害
- Level: B

場 $y,c$ と作用 $S=2y^*yc$ について $\Delta S$ を求め、任意のghost数0の多項式 $U$ が $sU=i\Delta S$ を満たせないことを示せ。

<!-- solution-start -->
**詳細解答**

$\partial_{y^*}^L S=2yc$ なので $\Delta S=2c$。第4節の作用の二倍なので反括弧の双線形性により古典マスター方程式も保たれる。他方、古典微分は第4節の模型の二倍であり

$$
sy=2yc,\quad sy^*=2y^*c,\quad sc^*=2y^*y,\quad sc=0.
$$

どの生成元の像もイデアル $(y,y^*)$ に入る。[BV微分の積則](../MQFC45/index.md#thm-mqfc45-master-nilpotency) を各単項式に適用しても各項がこのイデアルに入るため $sU$ も入る。$y=y^*=c^*=0$ の代入では左辺 $sU$ は零、右辺 $2ic$ は非零。従ってそのような $U$ はない。$s(2c)=0$ なので整合条件を満たしていても除去できない。
<!-- solution-end -->

### 演習 MQFC46-B4：三次係数と一次係数を区別する
- Level: B

左巻き $U(1)$ 場の電荷が $(1,1,1,-3)$ であるとする。一次和、対称三次跡の和を求め、電荷 $3$ と $-1,-1,-1$ の場を追加した場合も計算せよ。

<!-- solution-start -->
**詳細解答**

最初の一次和は $3-3=0$。 [三角異常の対称三次跡](../../QFT/QFT40/index.md#def-qft40-cubic-anomaly-tensor) では一成分の生成子 $q$ に対し $q\{q,q\}=2q^3$ なので、三次跡の和は

$$
2(1+1+1-27)=-48.
$$

追加分の一次和は $3-1-1-1=0$、三次跡の和は $2(27-1-1-1)=48$。従って全体で両者とも零になる。これは局所一ループの群論係数の相殺であり、全次数や大域異常まで検証したわけではない。
<!-- solution-end -->

### 演習 MQFC46-C1：反項を選んで量子作用を構成する
- Level: C

第4節と同じghost数の場 $x,y,c$ と作用 $S=x^*c+\alpha y^*yc$（$\alpha\in\mathbb C$）を取る。古典マスター方程式、一次の破れ、全次数で量子マスター方程式を満たす補正を確認せよ。$x,x^*$ を最初から除いた模型では $\alpha\ne0$ のとき一次補正がないことも示せ。

<!-- solution-start -->
**詳細解答**

$S$ はghost数0で偶。$x$ 組では $\partial_x S=0$、$c$ 組では $\partial_{c^*}S=0$。$y$ 組では $\partial_y^RS=\alpha y^*c$、$\partial_{y^*}^LS=\alpha yc$ である。$y^*$ は奇、$S$ は偶なので右反場微分は $-\alpha yc$。[BV反括弧](../MQFC45/index.md#def-mqfc45-antibracket) に代入すると

$$
(S,S)=\alpha^2 y^*yc^2+\alpha^2 yc y^*c=0.
$$

第二項でも $cy^*=-y^*c$ から $c^2=0$ を使った。$\Delta S=\alpha c$ なので $W=S$ の破れは $-i\hbar\alpha c$。一方 $sx=c$ であるから $s(i\alpha x)=i\alpha c$。補正 $W=S+i\hbar\alpha x$ では

$$
\begin{aligned}
A(W)&=\hbar s(i\alpha x)-i\hbar\Delta S\\
&\quad+\hbar^2((i\alpha x,i\alpha x)/2-i\Delta(i\alpha x))\\
&=i\hbar\alpha c-i\hbar\alpha c=0.
\end{aligned}
$$

二次項は反場を含まないことによって零、高次項は存在しない。 [有限模型の量子整合条件](#thm-mqfc46-consistency) から $D_W^2=0$ も従う。

$x,x^*$ を除くと第4節の反括弧の計算から

$$
sy=\alpha yc,\quad sy^*=\alpha y^*c,\quad
sc^*=\alpha y^*y,\quad sc=0
$$

となる。[BV微分の積則](../MQFC45/index.md#thm-mqfc45-master-nilpotency) によって $s$ の像は $(y,y^*)$ に含まれる。しかし $i\alpha c$ は $\alpha\ne0$ なら $y=y^*=c^*=0$ の代入で消えない。従って $sU=i\alpha c$ を満たす多項式は存在しない。$\alpha=0$ ならもともと $\Delta S=0$ なので補正は不要である。
<!-- solution-end -->
