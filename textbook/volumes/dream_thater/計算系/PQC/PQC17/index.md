# PQC17 古典符号理論と復号困難性

格子暗号では小さな整数誤差が鍵を隠しました。本講では誤差の大きさを「何ビット反転したか」で測ります。通信のための誤り訂正では素早く誤差を取り除きたいのに対し、暗号では秘密情報なしに取り除くことを難しくしたいのです。この両者を同じ線形代数で記述します。

## 1. ビット列をベクトルとして扱う

二元体 $\mathbb F_2=\{0,1\}$ では加算・乗算を法2で行います。特に $1+1=0$ なので加算と減算は同じです。

ベクトルは列に統一し、ビット列 $101$ は $(1,0,1)^T$ の略記とします。$e_i$ は第 $i$ 座標だけが1の標準基底ベクトルとします。

標準基底と誤りベクトル $e$ の成分を区別したい箇所では、標準基底を $b_i$ と書きます。$x_i$ は第 $i$ 成分、$|I|$ は有限集合 $I$ の元の個数を表します。

$x+y$ の1の位置は $x,y$ が異なる位置です。非零成分の位置の集合を台といいます。

<a id="def-pqc17-hamming"></a>

<!-- formal-statement-start -->
> **定義（Hamming重みとHamming距離）**
>
> $n\ge1$ とし、$x,y\in\mathbb F_2^n$ に対し、

$$
\operatorname{wt}(x)=|\{i:x_i\ne0\}|,\qquad
d(x,y)=\operatorname{wt}(x+y)
$$

> をそれぞれHamming重み、Hamming距離とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc17-hamming -->
**定義の確認**：$x=(1,0,1,1)^T,y=(0,0,1,0)^T$ なら台はそれぞれ $\{1,3,4\},\{3\}$。重みは3と1で、差は $(1,0,0,1)^T$ なので距離は2です。
<!-- definition-example-end -->

<a id="thm-pqc17-triangle"></a>

<!-- formal-statement-start -->
> **定理（Hamming距離の三角不等式）**
>
> 任意の $x,y,z\in\mathbb F_2^n$ に対し $d(x,z)\le d(x,y)+d(y,z)$ が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

$x$ と $z$ が異なる各座標では、少なくとも一方の途中の比較が不一致になります。

<!-- proof-start -->
### 証明

$1_{\{A\}}$ は条件 $A$ が真なら1、偽なら0となる指示関数です。各 $i$ において $x_i\ne z_i$ なら $x_i\ne y_i$ または $y_i\ne z_i$ です。従って指示関数について

$$
1_{\{x_i\ne z_i\}}\le 1_{\{x_i\ne y_i\}}+1_{\{y_i\ne z_i\}}.
$$

$i=1,\ldots,n$ で和を取れば、[Hamming重みとHamming距離](#def-pqc17-hamming) の定義から結論が従います。非負性・対称性と距離0が一致を意味することも座標ごとに確認できます。
<!-- proof-end -->

## 2. 冗長なビットを追加する

例えば1ビットを3回繰り返せば、1ビットだけ反転しても多数決で元を復元できます。一般には許される送信語の集合を線形部分空間として設計します。長さを $n$、情報語の長さを $k$ とします。次元 $k$ の部分空間には基底が $k$ 本あり、各基底の係数を0または1から独立に選べるため $2^k$ 語があります。

<a id="def-pqc17-linear-code"></a>

<!-- formal-statement-start -->
> **定義（二元線形符号と生成行列）**
>
> $1\le k\le n$ とする。二元線形符号 $C$ は $\mathbb F_2^n$ の $k$ 次元部分空間である。符号語とは $C$ の元をいう。列が $C$ の基底となる $G\in\mathbb F_2^{n\times k}$ を生成行列とし、情報語 $m\in\mathbb F_2^k$ を $Gm$ に符号化する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc17-linear-code -->
**定義の確認**：$G=((1,1,1)^T)$ とすると列は非零なので独立です。情報語の係数を $m\in\mathbb F_2$ とすると $Gm=m(1,1,1)^T$ なので $G0=000,G1=111$ であり、$C=\{000,111\}$ は零を含み、和と二元体のスカラー倍で閉じています。従って次元1の符号です。
<!-- definition-example-end -->

受信語が許された語かどうかを調べるために、符号語全体を零に写す線形写像を使います。行列 $A$ の像 $\operatorname{im}A$ は出力全体の集合、ランクはその次元、核 $\ker A$ は零に写るベクトルの集合です。

<a id="def-pqc17-check"></a>

<!-- formal-statement-start -->
> **定義（線形符号の検査行列とシンドローム）**
>
> $C\subset\mathbb F_2^n$ を $k$ 次元線形符号とする。$H\in\mathbb F_2^{(n-k)\times n}$ がランク $n-k$ かつ $\ker H=C$ を満たすとき、$H$ を検査行列とする。任意の $r\in\mathbb F_2^n$ に対する $Hr$ をシンドロームという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc17-check -->
**定義の確認**：反復符号に対し

$$
H=\begin{pmatrix}1&1&0\\0&1&1\end{pmatrix}
$$

とします。各行は受信語の隣接2成分の和を取り出します。二行は非零かつ異なるので二元体上で独立です。実際、

$$
Hr=(r_1+r_2,r_2+r_3)^T.
$$

$Hr=0$ は $r_1+r_2=r_2+r_3=0$、すなわち全座標が等しいことと同値なので核はちょうど反復符号です。$r=(1,0,1)^T$ のシンドロームは $(1,1)^T$ になります。
<!-- definition-example-end -->

<a id="thm-pqc17-orthogonality"></a>

<!-- formal-statement-start -->
> **定理（生成行列と検査行列の判定）**
>
> $G\in\mathbb F_2^{n\times k}$ の列が独立、$H\in\mathbb F_2^{(n-k)\times n}$ の行が独立とする。$C=\operatorname{im}G$ の検査行列が $H$ であることと $HG=0$ は同値である。
<!-- formal-statement-end -->

### 証明の見取り図

零積から包含を得て、次元の一致から等号を得ます。

<!-- proof-start -->
### 証明

$H$ が検査行列なら各 $G$ の列は核に属するので $HG=0$ です。逆に $HG=0$ なら任意の $m$ について $H(Gm)=(HG)m=0$ であり $C\subseteq\ker H$ です。$G$ の列独立性から $\dim C=k$。$H$ の行独立性からランクは $n-k$ です。行基本変形で $n-k$ 個の主変数が決まり、自由変数が $k$ 個残るので $\dim\ker H=k$。同次元の部分空間の包含から等号となり、[検査行列](#def-pqc17-check) の条件を満たします。

存在についても、$G$ の列を基底へ拡張し、追加した $n-k$ 本の座標だけを取り出す線形写像を行列にすれば、その核は $C$、像は $\mathbb F_2^{n-k}$ になります。
<!-- proof-end -->

## 3. 何個の誤りまで保証できるか

符号語の周りに一定半径の球（その符号語からの距離が半径以下の受信語の集合）を置き、球が重ならないようにすれば復号結果が一意になります。$k\ge1$ なので異なる符号語の組が存在し、その距離の最小値を次で定義します。

<a id="def-pqc17-minimum-distance"></a>

<!-- formal-statement-start -->
> **定義（線形符号の最小距離）**
>
> $1\le k\le n$ の二元線形符号 $C$ の最小距離を

$$
d_{\min}(C)=\min_{\substack{c,c'\in C\\c\ne c'}}d(c,c')
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc17-minimum-distance -->
**定義の確認**：反復符号の異なる語は $000,111$ の一組だけで距離3です。従って最小距離は3です。
<!-- definition-example-end -->

<a id="thm-pqc17-minimum-weight"></a>

<!-- formal-statement-start -->
> **定理（最小距離と非零符号語の重み）**
>
> $C$ を正の次元を持つ二元線形符号とすると、

$$
d_{\min}(C)=\min_{c\in C\setminus\{0\}}\operatorname{wt}(c).
$$
<!-- formal-statement-end -->

### 証明の見取り図

二つの符号語の差が再び符号語になります。

<!-- proof-start -->
### 証明

異なる $c,c'\in C$ の和は非零で、線形性から $c+c'\in C$ です。[Hamming距離](#def-pqc17-hamming) により $d(c,c')=\operatorname{wt}(c+c')$ なので左辺は右辺以上です。一方任意の非零 $u\in C$ は $u=u+0$ と書け、$d(u,0)=\operatorname{wt}(u)$。この組も最小距離を取る候補なので左辺は右辺以下です。
<!-- proof-end -->

<a id="thm-pqc17-unique-decoding"></a>

<!-- formal-statement-start -->
> **定理（最小距離による一意訂正半径）**
>
> 最小距離 $d$ の二元線形符号 $C$ と整数 $t\ge0$ について、すべての $r\in\mathbb F_2^n$ が距離 $t$ 以下に高々一つの符号語を持つための必要十分条件は $2t<d$ である。従って最大保証訂正半径は $\lfloor(d-1)/2\rfloor$ である。
<!-- formal-statement-end -->

### 証明の見取り図

球の重なりがあるなら二つの中心の距離は半径の和以下です。逆には最短距離の二語の不一致座標を二分します。

<!-- proof-start -->
### 証明

$d(r,c),d(r,c')\le t$ とすると、[三角不等式](#thm-pqc17-triangle) から

$$
d(c,c')\le d(c,r)+d(r,c')\le2t.
$$

$c\ne c'$ なら $d(c,c')\ge d$ なので $2t<d$ と矛盾します。

逆に $2t\ge d$ とし、距離が $d$ の二つの符号語 $c,c'$ を選びます。不一致座標のうち $\lfloor d/2\rfloor$ 個で $r$ を $c'$ と等しくし、それ以外では $c$ と等しくします。すると

$$
d(r,c)=\lfloor d/2\rfloor,\qquad
d(r,c')=\lceil d/2\rceil.
$$

両者は $t$ 以下であり、一意性は失われます。最大の整数 $t$ は $2t\le d-1$ を満たす $\lfloor(d-1)/2\rfloor$ です。
<!-- proof-end -->

反復符号では $t=1$。$r=101$ は $111$ から距離1、$000$ から距離2です。半径を2にすると同じ受信語に両候補が入ります。なお一意性は復号算法の効率を意味しません。

## 4. 誤りをシンドロームから求める

送信語 $c=Gm$ に誤り $e$ が加わると受信語は $r=c+e$ です。[検査行列](#def-pqc17-check) の核条件を使えば

$$
Hr=H(c+e)=Hc+He=He.
$$

受信語から送信語を消して誤りに関する式だけを得ました。これを解くことが次講の暗号の基礎になります。

<a id="def-pqc17-syndrome-decoding"></a>

<!-- formal-statement-start -->
> **定義（シンドローム復号問題）**
>
> 整数 $1\le k\le n$ とし、ランク $n-k$ の $H\in\mathbb F_2^{(n-k)\times n}$、$s\in\mathbb F_2^{n-k}$ および整数 $0\le t\le n$ を与えられて、

$$
He=s,\qquad \operatorname{wt}(e)\le t
$$

> を満たす $e\in\mathbb F_2^n$ を求める探索問題をシンドローム復号問題とする。解が存在するかを問う版と、重みちょうど $t$ を要求する版も区別する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc17-syndrome-decoding -->
**定義の確認**：上の反復符号の $H$ で $s=(1,1)^T,t=1$ とします。零ベクトルはシンドローム0。重み1の候補は標準基底 $e_i$ で、$He_i$ は $H$ の第 $i$ 列を取り出します。従って三候補のシンドロームは行列の三列 $(1,0)^T,(1,1)^T,(0,1)^T$ なので $e=(0,1,0)^T$ が唯一の解です。受信語 $101$ を $e$ で訂正すれば $111$ です。
<!-- definition-example-end -->

<a id="thm-pqc17-syndrome-unique"></a>

<!-- formal-statement-start -->
> **定理（低重みシンドロームの単射性）**
>
> 長さ $n$、次元 $k$、最小距離 $d$ の二元線形符号 $C$ の検査行列を $H$ とする。整数 $0\le t\le n$ が $2t<d$ を満たすなら $\operatorname{wt}(e)\le t$ の集合上で $e\mapsto He$ は単射であり、

$$
\sum_{j=0}^t\binom nj\le 2^{n-k}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

同じシンドロームを持つ二つの誤りの和が短い非零符号語になると矛盾します。

<!-- proof-start -->
### 証明

$He=He'$ とすれば二元体上で $H(e+e')=0$ です。[検査行列の核条件](#def-pqc17-check) により $e+e'\in C$。異なる誤りならこれは非零であり、[最小距離と非零符号語の重み](#thm-pqc17-minimum-weight) により重みは $d$ 以上です。しかし台の包含から

$$
\operatorname{wt}(e+e')\le\operatorname{wt}(e)+\operatorname{wt}(e')\le2t.
$$

仮定と矛盾するので $e=e'$ です。重み $j$ のベクトルは1となる $j$ 座標の選択に対応し、$\binom nj$ 個あります。単射の像は $2^{n-k}$ 個のシンドローム全体の部分集合なので数え上げの不等式が得られます。
<!-- proof-end -->

## 5. 解の存在と計算時間

任意のシンドロームに対して解を一つ求めるだけなら行基本変形で足ります。しかし重みを制限すると自由変数の選択が問題になります。例えば全候補を試す算法は重み $0,\ldots,t$ の台を列挙して各 $He$ を計算します。候補数は $\sum_{j=0}^t\binom nj$ であり、行列積一回には高々 $n(n-k)$ 回の二元体演算（定数倍を除く）が必要です。

別の探索の考え方が情報集合復号です。$n-k$ 本の独立な列を選んだ添字集合 $J$ に誤りの台が全て含まれていると仮定します。

$H_J$ はその列だけを並べた正方行列、$e_J$ は対応する成分を同じ順に並べた列ベクトルです。$e_i$ を誤りの第 $i$ 成分、$b_i$ を標準基底とすると、座標展開により

$$
He=\sum_{i\in J}e_i H b_i=H_J e_J.
$$

部分行列 $H_J$ は可逆なので $H_J e_J=s$ を解き、他の座標を0にして重みを検査できます。

固定した重み $t\le n-k$ の誤りに対して、サイズ $n-k$ の集合を一様に選ぶと台を含む確率は

$$
\frac{\binom{n-t}{n-k-t}}{\binom n{n-k}}
=\frac{\binom{n-k}{t}}{\binom nt}.
$$

ただし選んだ列が独立である必要があり、この比をそのまま成功確率とはみなせません。前に学んだ[PQC9の雑音付き線形観測](../PQC9/index.md#def-pqc9-sample) の法2の場合では、誤差を確率的に生成して秘密を推定します。本講の固定重み制約とは入力分布も求める対象も異なります。

一般の判定版の最悪時NP完全性は Berlekamp–McEliece–van Tilborg (1978) の結果です。本講ではその帰着は外部結果とし、暗号に必要なランダムまたは構造化された入力分布上の探索困難性は別の仮定として扱います。最悪時困難性も、ここで数えた素朴な探索時間も、安全性の下界ではありません。

## 演習

<a id="pqc17-a01"></a>
### PQC17-A01 重みと距離
- Level: A

$x=11001,y=01010$ の重みと距離を求めよ。

<!-- solution-start -->
**詳細解答**

[Hamming重みとHamming距離](#def-pqc17-hamming) により重みは3と2。和は $10011$ なので距離は3です。
<!-- solution-end -->

<a id="pqc17-a02"></a>
### PQC17-A02 生成行列
- Level: A

$G$ の列を $1100,0011$ とする。全符号語と次元を求めよ。

<!-- solution-start -->
**詳細解答**

[二元線形符号と生成行列](#def-pqc17-linear-code) により二列の係数を0または1から選びます。$00\mapsto0000,10\mapsto1100,01\mapsto0011,11\mapsto1111$。四つは相異なるので次元2です。
<!-- solution-end -->

<a id="pqc17-a03"></a>
### PQC17-A03 検査行列
- Level: A

$H$ の行を $1100,0011$ とする。$r=1011$ のシンドロームを求め、核を記述せよ。

<!-- solution-start -->
**詳細解答**

[線形符号の検査行列とシンドローム](#def-pqc17-check) により $Hr=(1+0,1+1)^T=(1,0)^T$。核は $r_1=r_2,r_3=r_4$ を満たすので $\{0000,1100,0011,1111\}$ です。二行は独立なので [検査行列](#def-pqc17-check) の条件を満たします。
<!-- solution-end -->

<a id="pqc17-a04"></a>
### PQC17-A04 訂正半径
- Level: A

最小距離7の符号で4誤りを常に一意訂正できるか。

<!-- solution-start -->
**詳細解答**

[一意訂正半径](#thm-pqc17-unique-decoding) は $\lfloor(7-1)/2\rfloor=3$。4では距離7の二語の不一致座標を3個と4個に分割すると両語が候補となるため、保証できません。
<!-- solution-end -->

<a id="pqc17-b01"></a>
### PQC17-B01 列から復号
- Level: B

$H$ の列が順に $100,010,001,110,101,011,111$ である。$s=101,t=1$ の解を求め、核の最小距離を求めよ。

<!-- solution-start -->
**詳細解答**

[シンドローム復号問題](#def-pqc17-syndrome-decoding) の重み1候補の像は各列なので $e=e_5$。最初の三列は標準基底なのでランク3です。零列も重複列もないため重み1,2の非零核ベクトルはありません。一方第1,2,4列の和は $100+010+110=000$。従って [最小距離と非零符号語の重み](#thm-pqc17-minimum-weight) から $d=3$ です。
<!-- solution-end -->

<a id="pqc17-b02"></a>
### PQC17-B02 球の大きさ
- Level: B

長さ7、次元4の二元線形符号が2誤りを全て一意訂正できないことを数え上げで示せ。

<!-- solution-start -->
**詳細解答**

[低重みシンドロームの単射性](#thm-pqc17-syndrome-unique) の必要条件を調べます。重み0,1,2の候補数は

$$
1+7+\binom72=1+7+21=29.
$$

シンドロームは $2^{7-4}=8$ 個しかなく、29個を単射で写せません。従って保証訂正半径2は不可能です。
<!-- solution-end -->

<a id="pqc17-b03"></a>
### PQC17-B03 列選択による復号の成功条件
- Level: B

$n=8,n-k=4,t=2$ とする。ランダムに4列を選んだとき固定の誤りの台を含む確率を計算し、独立性が必要な理由を述べよ。

<!-- solution-start -->
**詳細解答**

全選択数は $\binom84=70$、指定の2列以外の6列から2列を選ぶので $\binom62=15$。確率は $15/70=3/14$。選んだ行列 $H_J$ が可逆なら $H_J e_J=s$ の解が一意に決まります。列が従属ならこの逆行列による手順は成立せず、台を含むことだけでは成功を保証しません。
<!-- solution-end -->

<a id="pqc17-c01"></a>
### PQC17-C01 一意性と復号困難性
- Level: C

列が順に $100,010,001,110,101,011,111$ である検査行列を使う。重み2の異なる誤りでシンドロームが一致する例を作り、1誤りの一意性と矛盾しない理由を述べよ。さらにこの符号が暗号に不適な理由を説明せよ。

<!-- solution-start -->
**詳細解答**

$e=e_1+e_2$ と $e'=e_3+e_7$ を取ります。[シンドロームの定義](#def-pqc17-check) に従い列の和を計算します。シンドロームはそれぞれ $100+010=110$ と $001+111=110$。両誤りは重み2で異なります。零列・重複列がない一方、第1,2,4列の和は零なので最小距離は3です。従って $2t=4\ge3$ であり、[低重みシンドロームの単射性](#thm-pqc17-syndrome-unique) の仮定を満たしません。重み1なら $2<3$ で単射です。さらにこの行列では全ての非零シンドロームが一列に対応し、重み1の解は列を走査するだけで回復できます。正当性に必要な一意性と秘密なしの復号困難性は別条件です。
<!-- solution-end -->

## 参考文献

- Berlekamp, McEliece and van Tilborg, [On the inherent intractability of certain coding problems (1978)](https://doi.org/10.1109/TIT.1978.1055873).
- Huffman and Pless, Fundamentals of Error-Correcting Codes, Cambridge University Press, 2003.
- [Classic McEliece](https://classic.mceliece.org/).

次講では公開鍵と秘密の復号算法を組み合わせます。
