# TOP4D18 Freedmanの分類・一意性：単連結閉位相4多様体

前講の[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)によって、指定された整数形式とKirby–Siebenmann不変量を持つ多様体が存在することが分かりました。今度は二つの多様体が既に与えられています。同じデータを計算したとき、それらは本当に同じ位相空間なのでしょうか。

本講では閉（コンパクトで境界なし）、向き付き、単連結（道連結で、どの閉路も基点を固定して縮められる）の位相4次元多様体だけを分類します。同相とは連続な逆写像を持つ連続全単射です。分類では行列の成分の一致ではなく、整数格子の間に形式の値を保つ同型があるかを調べます。これを等長と呼びます。

## 1. 同相が保存するデータ

$M$ を上の条件を満たす多様体とします。[単連結4次元多様体の係数還元](../TOP4D3/index.md#prop-top4d3-integral-reduction)で用いた普遍係数とPoincaré双対の議論から、$H_2(M;\mathbb Z)$ は有限階数自由アーベル群です。コホモロジー上の[中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form)を、Poincaré双対で第二ホモロジーに移して $Q_M$ と書きます。以下では係数を特記しない $H_j,H^j$ は整数係数です。[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity)により、基底を選んだ行列の行列式は $\pm1$ です。

[整数対称双線形形式](../TOP4D2/index.md#def-top4d2-integral-form)の等長とは、群同型 $\phi:H_2(M)\to H_2(N)$ が全ての $x,y$ について

$$
Q_N(\phi x,\phi y)=Q_M(x,y)
$$

を満たすことです。まず階数が一致しなければ群同型はありません。共通の階数を $n$ とし、$H_2(M)$ の整数基底を $e_1,\ldots,e_n$、$H_2(N)$ の整数基底を $g_1,\ldots,g_n$ とします。交叉値を並べた行列を $A_{ij}=Q_M(e_i,e_j)$、$B_{ij}=Q_N(g_i,g_j)$ とし、$\phi(e_j)=\sum_i U_{ij}g_i$ によって整数行列 $U$ を定めます。格子の元とその座標列を同じ文字で表し、上付き $\mathsf T$ は転置です。双線形性で

$$
Q_M(x,y)=x^\mathsf T A y,\qquad
Q_N(\phi x,\phi y)=(Ux)^\mathsf T B(Uy).
$$

従って値が全ての整数座標列 $x,y$ について一致することは、特に各基底元の組で一致することと同値です。群同型であるための整数可逆性も合わせると、判定式は

$$
U^\mathsf TBU=A,\qquad U\in GL_n(\mathbb Z)
$$

です。ここで $GL_n(\mathbb Z)$ は整数の逆行列を持つ $n$ 次整数正方行列全体です。階数0の場合は零群の唯一の自己同型を考え、空行列の行列式を1とします。階数が正の場合、整数行列の逆が整数であることと行列式が $\pm1$ であることは、行列式の積の性質と余因子による逆行列の公式から同値です。[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence)は、この条件の下で形式の偶奇や符号数も保存されることを示しています。実数上で合同になるだけでは、整数ホモロジーの情報を保存できません。

例えば両方の格子を $\mathbb Z$、形式を $Q(x,y)=xy$ とすると、$\phi(x)=-x$ は整数群の準同型で、自身が逆写像です。任意の整数 $x,y$ に対し $Q(-x,-y)=xy$ なので等長です。行列で表すと $A=B=(1)$、$U=(-1)$ であり、$U^\mathsf T B U=(1)=A$ かつ $\det U=-1$ となります。

第二のデータは[Kirby–Siebenmann不変量](../TOP4D3/index.md#def-top4d3-ks) $\operatorname{ks}(M)\in\mathbb Z/2$ です。前講までと同じく、安定な位相的接束をPLへ縮小する障害類を $\kappa(M)\in H^4(M;\mathbb Z/2)$、二元係数の基本類を $[M]_2\in H_4(M;\mathbb Z/2)$ とします。山括弧はコホモロジー類をホモロジー類で評価する操作です。

$$
\operatorname{ks}(M)=\langle\kappa(M),[M]_2\rangle.
$$

障害類 $\kappa(M)$ とその評価値 $\operatorname{ks}(M)$ は区別します。整数の[基本類](../../ATOP/ATOP34/index.md#def-atop34-fundamental-class)を $[M]$ と書くと、向き保存同相 $f:M\to N$ は $f_*[M]=[N]$ を満たします。ここで $f_*$ はホモロジーの誘導写像、$f^*$ はコホモロジーの引戻しで、後者は $N$ の類を $M$ の類へ移します。

<a id="prop-top4d18-necessity"></a>

<!-- formal-statement-start -->
> **命題（向き保存同相による分類データの保存）**
>
> $M,N$ を閉向き付き単連結位相4次元多様体とし、$f:M\to N$ を向き保存同相とする。このとき $f_*:H_2(M;\mathbb Z)\to H_2(N;\mathbb Z)$ は交叉形式の等長であり、$\operatorname{ks}(M)=\operatorname{ks}(N)$ が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

向きを保つとは整数基本類を保つことです。交叉形式はカップ積の基本類での評価なので、引戻しの自然性を使えば保存されます。KSでは位相接束の自然性と二元係数基本類を使います。

<!-- proof-start -->
### 証明

[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality)を閉向き付き4次元多様体の次数2に適用します。基本類とのキャップ積（記号 $\frown$）による同型を

$$
D_M:H^2(M)\to H_2(M),\qquad D_M(c)=c\frown[M]
$$

と書き、$D_N$ も同様に定めます。任意の $x,y\in H_2(M)$ に対して $a=D_N^{-1}(f_*x)$、$b=D_N^{-1}(f_*y)$ と置きます。ここで $a,b\in H^2(N)$ です。同相 $f$ の逆写像も連続なので、ホモロジーの誘導写像 $f_*$ は同型です。[cap積の自然性](../../ATOP/ATOP35/index.md#thm-atop35-naturality)と $f_*[M]=[N]$ から

$$
f_*D_M(f^*a)=a\frown f_*[M]=D_N(a)=f_*x.
$$

$f_*$ が同型なので $D_M(f^*a)=x$ です。同じ議論を $b$ に適用すると $D_M(f^*b)=y$ です。[中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form)を使うと

$$
Q_M(x,y)=\langle f^*a\smile f^*b,[M]\rangle
$$

であり、$\smile$ はカップ積です。[cup積の自然性](../../ATOP/ATOP31/index.md#thm-atop31-naturality)で $f^*a\smile f^*b=f^*(a\smile b)$ とし、[コホモロジーの引戻し](../../ATOP/ATOP28/index.md#thm-atop28-pullback)の評価関係を使うと

$$
Q_M(x,y)=\langle f^*(a\smile b),[M]\rangle
=\langle a\smile b,f_*[M]\rangle
=\langle a\smile b,[N]\rangle
=Q_N(f_*x,f_*y).
$$

一方、同相は位相接束の対角近傍の構造を保存するため、安定な位相的接束の障害類の自然性により $\kappa(M)=f^*\kappa(N)$ です（[Kirby–Siebenmann不変量](../TOP4D3/index.md#def-top4d3-ks)）。二元係数では $f_*[M]_2=[N]_2$ なので、

$$
\operatorname{ks}(M)=\langle f^*\kappa(N),[M]_2\rangle
=\langle\kappa(N),f_*[M]_2\rangle
=\langle\kappa(N),[N]_2\rangle=\operatorname{ks}(N).
$$

従って両方のデータが保存されます。
<!-- proof-end -->

[整数形式の偶奇](../TOP4D2/index.md#def-top4d2-parity)では、全ての元の自己交叉が偶数なら偶形式、そうでなければ奇形式といいます。例えば $A=(1)$ と $B=(-1)$ は同じ階数で、どちらも奇形式ですが、整数基底の変換は $U=(1)$ または $(-1)$ しかありません。どちらを用いても $U^\mathsf TBU=(-1)$ なので等長ではありません。向きを忘れた同相については後で扱います。

## 2. データの一致から同相へ

必要条件は代数的な自然性から証明できました。しかし、その逆は自然性だけでは出ません。例えば交叉行列の等長はホモロジーの写像であり、まだ多様体の点を対応させる写像ではありません。この差を埋めるため、Freedmanによる分類結果を導入します。

<a id="thm-top4d18-freedman-classification"></a>

<!-- formal-statement-start -->
> **定理（Freedmanの分類定理）**
>
> $M,N$ を閉向き付き単連結位相4次元多様体とする。整数交叉形式の等長
>
$$
\phi:H_2(M;\mathbb Z)\longrightarrow H_2(N;\mathbb Z)
$$
>
> が与えられ、$\operatorname{ks}(M)=\operatorname{ks}(N)$ とする。このとき向き保存同相 $f:M\to N$ が存在し、第二ホモロジー上で $f_*=\phi$ となる。
<!-- formal-statement-end -->

外部入力は Freedman–Quinn, *Topology of 4-Manifolds* (1990), Theorem 10.1、および [Friedl–Nagel–Orson–Powell (2025), Theorem 12.2, pp.93–94](https://nyjm.albany.edu/m/2025/6.htm) です。Freedman (1982), Theorem 1.5 の現代の位相多様体に対する定式化を用います。ここでは同相の存在と指定したホモロジー写像の実現を使い、同相写像自体のアイソトピー分類には立ち入りません。

### 核心の見取り図

分類の深い部分は、代数的な等長を幾何学的な同相へ持ち上げるところです。Friedl–Nagel–Orson–Powell (2025) の §12.1 は、同じ交叉形式を持つ閉向き付き単連結4多様体がホモトピー同値であること（Theorem 12.1）と、KSまで一致すると同相が得られること（Theorem 12.2）を区別しています。

手術理論とのつながりを整理しましょう。

1. 交叉形式を一致させることは、中間次元の整数ホモロジーとその交叉を一致させることです。これだけではKSを一致させません。
2. [good group に対する4次元位相手術](../TOP4D16/index.md#thm-top4d16-top-surgery)では、次数1正規写像から手術障害を検査し、[円板埋込み定理](../TOP4D13/index.md#thm-top4d13-disk-embedding)を使って代数的な消去を幾何的な消去へ移します。単連結の場合は基本群が自明群であり、この群は有限群なので[good group](../TOP4D13/index.md#def-top4d13-good-group)です。
3. もし両端からの包含写像がともにホモトピー同値となる5次元の単連結位相コボルディズムが得られれば、[単連結5次元位相 h-cobordism の積性](../TOP4D16/index.md#cor-top4d16-simply-connected)によって積構造、従って両端の同相が得られます。

第2段階に必要な正規データや第3段階に必要なコボルディズムを、等長だけから直ちに作れるわけではありません。分類定理の証明はこれらの位相手術理論と円板埋込みを組み合わせる大規模な論証です。本講では原典の分類定理を入力とし、この三段階を完全証明とはみなしません。

## 3. 形式ごとにいくつの同相型があるか

存在を前講で、一意性を本講で得たので、両者を組み合わせて個数まで確定できます。[符号数](../TOP4D1/index.md#def-top4d1-signature) $\sigma(Q)$ は実数に拡張した対称形式の正固有値の個数から負固有値の個数を引いた数です。前講の[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)で使ったように、偶単模形式では $\sigma(Q)$ は8の倍数なので、$\sigma(Q)/8$ の2を法とする剰余が定まります。

<a id="cor-top4d18-classification-count"></a>

<!-- formal-statement-start -->
> **系（偶形式と奇形式の実現同相型の個数）**
>
> $Q$ を有限階数自由アーベル群上の整数対称単模双線形形式とする。交叉形式が $Q$ と等長な閉向き付き単連結位相4次元多様体を、向き保存同相で分類する。
>
> 1. $Q$ が偶形式なら同相型はちょうど一つであり、KSは符号数を8で割った整数の2を法とする剰余である。
> 2. $Q$ が奇形式なら同相型はちょうど二つであり、それぞれKSが0と1である。
<!-- formal-statement-end -->

### 証明の見取り図

指定できるKSの数を存在定理で数え、それぞれについて分類定理で同相型を一つに絞ります。異なるKSが同相型を分けることも必要です。

<!-- proof-start -->
### 証明

$Q$ が偶なら[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)により実現可能な値は

$$
k=\sigma(Q)/8\bmod 2
$$

の一つだけです。同命題はその組の実現も保証します。奇なら $k=0,1$ の両方が実現します。

固定した $k$ に対し二つの実現 $M,N$ を取り、形式の等長 $\alpha:H_2(M)\to L$ と $\beta:H_2(N)\to L$ を選びます。ここで $L$ は $Q$ の定義域の格子です。

$$
\phi=\beta^{-1}\circ\alpha
$$

とすれば、任意の $x,y$ に対し

$$
Q_N(\phi x,\phi y)=Q(\beta\phi x,\beta\phi y)
=Q(\alpha x,\alpha y)=Q_M(x,y).
$$

従って $\phi$ は等長です。両者のKSは $k$ なので[Freedmanの分類定理](#thm-top4d18-freedman-classification)で向き保存同相が存在します。異なる $k$ の実現の間には[向き保存同相による分類データの保存](#prop-top4d18-necessity)により向き保存同相が存在しません。ゆえに許容される $k$ の個数がそのまま同相型の個数になります。
<!-- proof-end -->

標準的な複素向きの $\mathbb{CP}^2$ は複素射影平面で、交叉形式 $(1)$ を持ちます。[Kirby–Siebenmann不変量](../TOP4D3/index.md#def-top4d3-ks)の性質より滑らかな多様体のKSは0です。この標準例の交叉形式は[複素射影空間の整数係数コホモロジー環](../../ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)から得られます。整数二次類の生成元 $h$ は $h^2=h\smile h$ と書くと $\langle h^2,[\mathbb{CP}^2]\rangle=1$ を満たすので、Poincaré双対で対応する第二ホモロジーの基底元の自己交叉は1です。$\mathbb{CP}^2$ は閉実4次元多様体で、0、2、4次元のセルからなるため基本群は自明です。したがって $(1),0$ の実現は $\mathbb{CP}^2$ の向き保存同相型だけです。しかし $(1),1$ の実現もあり、KSが異なるので前者とは同相でなく、滑らかな構造を持ちません。

対照的に積の向きの $S^2\times S^2$ は閉単連結で、[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) $H$ を持ちます。行列は

$$
H=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

この行列は二つの球面因子に対応する整数基底に関する表示です。任意の整数座標列 $z=(a,b)^\mathsf T$ の自己交叉は

$$
z^\mathsf T H z=(a,b)(b,a)^\mathsf T=2ab
$$

で偶数です。行列式は $-1$ で単模、特性多項式は $\lambda^2-1$ なので固有値は $1,-1$、[符号数](../TOP4D1/index.md#def-top4d1-signature)は0です。[偶形式と奇形式の実現同相型の個数](#cor-top4d18-classification-count)によりKSは0に固定され、交叉形式が $H$ と等長な実現は全て $S^2\times S^2$ と向き保存同相になります。

## 4. 向きを忘れる場合と粗い不変量の限界

$-N$ は $N$ の向きだけを逆にした多様体を表します。整数基本類は $[-N]=-[N]$ です。第二ホモロジーとコホモロジーの群は同じですが、双対写像は $D_{-N}=-D_N$ になります。したがって任意の $x,y\in H_2(N)$ に対し $a=D_N^{-1}(x)$、$b=D_N^{-1}(y)$ と置くと、逆向きの双対類は $-a,-b$ です。[中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form)の定義から

$$
Q_{-N}(x,y)=\langle(-a)\smile(-b),-[N]\rangle
=-\langle a\smile b,[N]\rangle=-Q_N(x,y).
$$

二元係数の基本類は変わらず、安定な位相的接束も同じなのでKSの値は変わりません。

<a id="cor-top4d18-unoriented"></a>

<!-- formal-statement-start -->
> **系（向きを指定しない同相の判定）**
>
> $M,N$ を閉向き付き単連結位相4次元多様体とする。向きを指定しない同相が存在するための必要十分条件は、KSが一致し、かつ $Q_M$ が $Q_N$ または $-Q_N$ と等長になることである。
<!-- formal-statement-end -->

### 証明の見取り図

向きを反転する同相は、到着側の向きの指定を反転すれば向き保存同相になります。

<!-- proof-start -->
### 証明

連結な向き付き多様体間の同相は全点で向きを保つか全点で反転するかのどちらかです。前者なら[向き保存同相による分類データの保存](#prop-top4d18-necessity)により $Q_M$ と $Q_N$ が等長でKSも一致します。後者なら同じ写像を $M\to -N$ と見て命題を適用します。$Q_{-N}=-Q_N$ なので $Q_M$ は $-Q_N$ と等長です。$\operatorname{ks}(-N)=\operatorname{ks}(N)$ も使います。

逆にKSが一致し $Q_M$ と $Q_N$ が等長なら[Freedmanの分類定理](#thm-top4d18-freedman-classification)を $M,N$ に適用します。$Q_M$ と $-Q_N$ が等長なら同定理を $M,-N$ に適用します。後者で得られた同相は元の向きでは反転しますが、向きを指定しない同相としてはどちらの場合も条件を満たします。
<!-- proof-end -->

階数と符号数だけでは分類できません。$\operatorname{diag}(1,-1)$ は対角成分が順に $1,-1$、非対角成分が零の行列を表します。$H$ と $J=\operatorname{diag}(1,-1)$ は階数2、符号数0、行列式 $-1$ が一致しますが、前者は偶形式、後者は奇形式です。[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence)により偶奇は保存されるので、両者は等長でありません。符号を反転しても偶奇は変わらないため、KSが一致していても向きを指定しない同相さえ存在しません。

最後に、分類定理は位相同相を与える定理です。滑らかな構造を持つ実現どうしでも、得られる同相が微分同相になるという保証はありません。KSが0であっても滑らかさの十分条件ではないことは前講の[Donaldsonの対角化定理](../TOP4D17/index.md#thm-top4d17-donaldson-diagonalization)との比較で確認しました。

## 5. 演習

<a id="ex-top4d18-a1"></a>

### TOP4D18-A1 階数で区別する

- Level: A

標準向きの $\mathbb{CP}^2$ と積の向きの $S^2\times S^2$ の交叉形式はそれぞれ $(1)$ と $H$ である。向きを指定しない同相は存在するか。

<!-- solution-start -->
**詳細解答**

第二ホモロジー群の階数はそれぞれ1、2です。同相なら第二ホモロジー群の同型を誘導しますが、整数自由群の階数が違うので同型はありません。あるいは[向きを指定しない同相の判定](#cor-top4d18-unoriented)で、$H$ と $-H$ のどちらも階数2なので $(1)$ と等長でないことから否定できます。
<!-- solution-end -->

<a id="ex-top4d18-a2"></a>

### TOP4D18-A2 偶形式の個数

- Level: A

$Q=-E_8\oplus H$（交叉を零とした直和）のKSの許容値と、閉向き付き単連結位相4多様体としての実現同相型の個数を求めよ。

<!-- solution-start -->
**詳細解答**

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties)によれば $E_8$ は階数8、行列式1、符号数8の偶形式です。負号を付けると負定値になり、行列式は $(-1)^8=1$ 倍、偶奇は不変です。[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) $H$ は階数2、行列式 $-1$、符号数0の偶形式です。$\oplus$ は直和で、二つの格子の間の交叉を零とするので、行列はブロック対角になります。自己交叉は各ブロックの値の和で偶数、行列式は $1\cdot(-1)=-1$ です。固有値も二つのブロックの固有値を合わせたものになるため、

$$
\sigma(Q)=-8+0=-8,\qquad k=-1\bmod2=1.
$$

[偶形式と奇形式の実現同相型の個数](#cor-top4d18-classification-count)によりKSが1の実現同相型がちょうど一つ存在します。
<!-- solution-end -->

<a id="ex-top4d18-a3"></a>

### TOP4D18-A3 奇形式のKS

- Level: A

二つの閉向き付き単連結位相4多様体が同じ交叉形式 $\operatorname{diag}(1,-1)$ を持ち、KSがそれぞれ0と1である。向きを指定しない同相は存在するか。

<!-- solution-start -->
**詳細解答**

行列式は $-1$、第一基底元の自己交叉は1なので奇単模です。[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)により両者は実現可能です。しかしKSは向きの反転でも不変です。[向きを指定しない同相の判定](#cor-top4d18-unoriented)の必要条件であるKSの一致を満たさないため、向きの指定によらず同相はありません。
<!-- solution-end -->

<a id="ex-top4d18-a4"></a>

### TOP4D18-A4 指定された等長

- Level: A

$M=S^2\times S^2$ の交叉形式 $H$ に対し、二つの基底元を交換する整数行列 $U=H$ が等長を与えるか検査し、それを誘導する向き保存自己同相の存在を判定せよ。

<!-- solution-start -->
**詳細解答**

$\det U=-1$ なので整数群の自己同型です。また $I_2$ を2次単位行列とすると $H^\mathsf T=H$、$H^2=I_2$ より

$$
U^\mathsf THU=H^3=H.
$$

従って等長です。$M$ は閉向き付き単連結で、同じ多様体を両側に置くためKSの一致は自動的です。[Freedmanの分類定理](#thm-top4d18-freedman-classification)に $\phi$ としてこの等長を入れると、それを誘導する向き保存自己同相が存在します。実際に因子交換 $(x,y)\mapsto(y,x)$ が一例です。二次元の向き付き座標ブロックを交換する符号は $(-1)^{2\cdot2}=1$ なので向きも保存します。
<!-- solution-end -->

<a id="ex-top4d18-b1"></a>

### TOP4D18-B1 行列が違っても同相になる

- Level: B

閉向き付き単連結位相4多様体 $M,N$ の交叉行列がそれぞれ

$$
A=\begin{pmatrix}1&1\\1&0\end{pmatrix},
\qquad B=\begin{pmatrix}1&0\\0&-1\end{pmatrix}
$$

であり、KSは両者とも0とする。整数合同を具体的に作り、向き保存同相の存在を判定せよ。

<!-- solution-start -->
**詳細解答**

$M$ の基底を $e_1,e_2$ とすると、$Q_M(e_1,e_1)=1$、$Q_M(e_2,e_2)=0$、$Q_M(e_1,e_2)=1$ です。第一基底元と直交する元を作るため $v=e_2-e_1$ とすると

$$
Q_M(e_1,v)=1-1=0,
$$

$$
Q_M(v,v)=0-2\cdot1+1=-1.
$$

基底 $(e_1,v)$ の旧基底での列行列は

$$
P=\begin{pmatrix}1&-1\\0&1\end{pmatrix},
\qquad \det P=1.
$$

従って整数基底であり、

$$
P^\mathsf TAP=\begin{pmatrix}1&0\\0&-1\end{pmatrix}=B.
$$

$N$ の整数基底を $g_1,g_2$ とし、$e_1\mapsto g_1$、$v\mapsto g_2$ と定めます。$e_2=e_1+v$ なので $e_2\mapsto g_1+g_2$ です。旧基底から見た写像の行列は $P$ ではなく、その逆行列

$$
U=P^{-1}=\begin{pmatrix}1&1\\0&1\end{pmatrix}
$$

です。実際 $\det U=1$ で、

$$
BU=\begin{pmatrix}1&1\\0&-1\end{pmatrix},\qquad
U^\mathsf T BU=\begin{pmatrix}1&1\\1&0\end{pmatrix}=A.
$$

第1節の等長の判定式を満たします。KSも一致するので[Freedmanの分類定理](#thm-top4d18-freedman-classification)により向き保存同相が存在します。
<!-- solution-end -->

<a id="ex-top4d18-b2"></a>

### TOP4D18-B2 向きの反転

- Level: B

$Q=E_8\oplus H$ を交叉形式に持つ閉向き付き単連結位相4多様体 $M$ を取る。$M$ と $-M$ のKSを計算し、向き保存同相と向きを指定しない同相の存在を別々に判定せよ。

<!-- solution-start -->
**詳細解答**

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties)と[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic)から $Q$ は偶単模で、符号数は $8+0=8$ です。向きを逆にすると交叉形式は $-Q$、符号数は $-8$ になります。[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)により

$$
\operatorname{ks}(M)=1\bmod2,\qquad
\operatorname{ks}(-M)=-1\bmod2=1.
$$

KSは一致しますが、[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence)により等長は実数上の符号数を保存するので $8\ne-8$ から $Q$ と $-Q$ は等長ではありません。[向き保存同相による分類データの保存](#prop-top4d18-necessity)により向き保存同相はありません。一方、基礎の位相空間は同じであり恒等写像が向きを反転する同相です。
<!-- solution-end -->

<a id="ex-top4d18-b3"></a>

### TOP4D18-B3 Euler標数と符号数だけでは足りない

- Level: B

$M$ の交叉形式を $H$、$N$ の交叉形式を $\operatorname{diag}(1,-1)$ とし、両者は閉向き付き単連結位相4多様体でKSは0とする。Euler標数と符号数を求め、同相の有無を判定せよ。

<!-- solution-start -->
**詳細解答**

両者の階数は2です。$b_j$ は第 $j$ Betti数、$\chi$ はEuler標数とします。[閉向き付き4次元多様体のEuler標数](../TOP4D1/index.md#prop-top4d1-euler-duality)によれば単連結の場合 $b_1=b_3=0$、$b_0=b_4=1$ なので

$$
\chi=1-0+2-0+1=4.
$$

$J=\operatorname{diag}(1,-1)$ と置きます。$H$ の固有値は $1,-1$、対角形式の固有値も $1,-1$ なので、[符号数](../TOP4D1/index.md#def-top4d1-signature)は双方とも0です。しかし任意の整数座標列 $z=(a,b)^\mathsf T$ に対し

$$
z^\mathsf T H z=2ab,\qquad z^\mathsf T J z=a^2-b^2
$$

です。前者は常に偶数ですが、後者で $(a,b)=(1,0)$ を選ぶと1になります。[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence)による偶奇保存に反するため、行列は整数合同でありません。負号を付けても偶奇は変わらず、[向きを指定しない同相の判定](#cor-top4d18-unoriented)から向きを指定しない同相もありません。
<!-- solution-end -->

<a id="ex-top4d18-c1"></a>

### TOP4D18-C1 分類データの全判定

- Level: C

次の組を考える。全て閉向き付き単連結位相4多様体の交叉形式とKSの候補である。

1. $(H,0)$
2. $(H,1)$
3. $(\operatorname{diag}(1,-1),0)$
4. $(\begin{pmatrix}1&1\\1&0\end{pmatrix},0)$
5. $(\operatorname{diag}(1,-1),1)$
6. $(-H,0)$

実現可能な組を選び、向き保存同相で分類したときの同相型の個数と、同じ型を表す番号の集合を求めよ。向きを指定しない分類でも個数は同じか。

<!-- solution-start -->
**詳細解答**

$H$ と $-H$ は階数2、行列式 $-1$、偶形式、符号数0です。[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)よりKSは0に固定されるため、1と6は実現可能、2は不可能です。

3と5の行列は行列式 $-1$ の奇形式です。4の行列も行列式 $1\cdot0-1=-1$、第一基底元の自己交叉1なので奇形式です。従って3、4、5はすべて実現可能です。

1と6について $D=\operatorname{diag}(1,-1)$ と置きます。積を取ると

$$
HD=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad D^\mathsf THD=-H.
$$

$\det D=-1$ なので整数合同です。KSも0で一致し、[Freedmanの分類定理](#thm-top4d18-freedman-classification)から1と6は同じ同相型です。

3と4の形式は[演習 B1](#ex-top4d18-b1) の $P$ によって整数合同となり、KSも0なので[Freedmanの分類定理](#thm-top4d18-freedman-classification)から同じ同相型です。一方、5のKSは1なので、[向き保存同相による分類データの保存](#prop-top4d18-necessity)により3や4とは同相ではありません。偶形式の1、6と奇形式の3、4、5も[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence)により整数合同ではなく、向き保存同相にはなりません。以上から同相型は3つであり、番号の集合は

$$
\{1,6\},\quad \{3,4\},\quad \{5\}
$$

です。

向きを指定しない場合も、符号を反転して偶奇が変わることはなく、KSも変わりません。[向きを指定しない同相の判定](#cor-top4d18-unoriented)からこの三つの集合の間に新しい同相は生じません。従って個数も3のままです。
<!-- solution-end -->

## 参考文献

- Freedman, [The topology of four-dimensional manifolds](https://doi.org/10.4310/jdg/1214437136), J. Differential Geom. 17 (1982), Theorem 1.5.
- Freedman–Quinn, [Topology of 4-Manifolds](https://www.jstor.org/stable/j.ctt7ztz2d), Princeton Mathematical Series 39 (1990), Theorem 10.1.
- Friedl–Nagel–Orson–Powell, [The foundations of four-manifold theory in the topological category](https://nyjm.albany.edu/m/2025/6.htm), NYJM Monographs 6 (2025), §12.1, Theorems 12.1–12.2.

次講では第二ホモロジーが零のホモトピー4球面にこの分類を適用します。
