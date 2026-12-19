# ATG28 Archimedes移送：共役の寄与を制御して比較不等式を導く

[多項式証明書の二誤差障壁](../ATG27/index.md#lem-atg27-obstruction) は、共有ラベル積を価格の低い積の和、整除される成分、小さな誤差に分けると矛盾することを示しました。今回は数体の異なる埋め込みでの近似から、まさにその分解を作ります。無限素点を実または複素埋め込みに対応するArchimedes素点と呼びます。特別な埋め込みでは目標テンソルに近く、他のいくつかの埋め込みでは価格の低いテンソルに近いという状況を比較します。

一次資料：[Arithmetic tensor geometry, §16.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5915-L6115)。対数は底2。前講の記号と条件を引き継ぎます。$\mathcal P$ は複素テンソルの [平面スペクトル価格の上限](../ATG3/index.md#def-atg3-envelope)、$D_X$ は零成分も含む固定積基底での全成分数です。$\mathrm{poly}$ は $J$ の多項式上界、$J^{-\omega(1)}$ は任意の固定逆冪より小さくなる上界を表します。

数体 $K$ は $J$ とともに変化してよく、次数 $r=[K:\mathbb Q]$ について

$$
\log r,\quad \log|\mathrm{disc}(K)|^{1/r}\le\mathrm{poly}
$$

とします。$H$ は [係数列の共同サイズ](../ATG27/index.md#def-atg27-joint-size) の上限（対数尺度）で $P\le H\le 2^{\mathrm{poly}}$ です。

無限素点の重み $d_v$ は前講と同じく局所次数を $r$ で割ったもの（実素点は $1/r$、複素素点は $2/r$）です。複素素点の二つの埋め込みは同じ一素点として扱い、跡では両方の値を数えます。

## 1. 何を同時には達成できないか

$q=\lfloor P^{1/10}\rfloor$ とします。目標 $X$ 自体への近似に加え、$X$ と成分ごとに $2^q$ を法として合同な巨大な整数テンソル $Y$ への近似も扱います。合同とは、固定した同じ積基底で対応する全成分の差が $2^q$ の整数倍であることです。$Y$ はその大きさのため、$Y^{\otimes t}$ と $T^{\otimes t}$ の単純な比較では誤差が増幅される可能性があります。そこで少数の差の因子を補正として残します。

<a id="thm-atg28-transfer"></a>

<!-- formal-statement-start -->
> **定理（Archimedes移送）**
>
> $J\to\infty$、非空の共有ラベル積 $X$ の地点集合 $S$ と価格 $w=\mathcal P(X)$ に対し

$$
1\le\Delta(S)\le3,\qquad \log D_X\le\mathrm{poly}
$$

> とする。$P$ は超多項式的に増大し、

$$
\log P\le\mathrm{poly},\quad
1/\mathrm{poly}\le g=o(1),\quad q=\lfloor P^{1/10}\rfloor
$$

> とする。数体 $K$ の次数 $r$ と判別式、サイズ上限は

$$
\log r,\ \log|\mathrm{disc}(K)|^{1/r}\le\mathrm{poly},
$$

$$
P\le H\le2^{\mathrm{poly}}
$$

> を満たすとする。次の全てを満たす $K$ 係数テンソル $T$（$X$ と同形状、係数列の共同サイズは $H$ 以下）の列は存在しない。
>
> (i) 全ての埋め込み $\sigma:K\hookrightarrow\mathbb C$ で $\sigma(T)$ は上界 $w+1$ の多項式証明書を持つ。
>
> (ii) 特別な埋め込み $\iota$ で $\|\iota(T)-X\|_F\le 2^{-P^{1/5}}$。
>
> (iii) 特別な素点を除いた無限素点の集合で、総重みを $\rho>0$ とする。各素点で $T$ は上界 $w-g$ の多項式証明書を持つテンソルへ Frobenius 誤差 $2^{-Q}$ 以下で近似でき、$Q\le2^{\mathrm{poly}}$、$\rho Q\ge H/g^4$ を満たす。
>
> また (ii) を次に置き換えても同じ排除が成立する。$P\le H_0\le H$ を満たす $H_0$ と、上界 $w+1$ の多項式証明書を持つ同形状の整数テンソル $Y$ があり、

$$
Y\equiv X\pmod{2^q},\qquad \|Y\|_F\le 2^{H_0},
$$

$$
\|\iota(T)-Y\|_F\le2^{-H_0/g^4}
$$

> とする。
>
> 証明書の大きさの条件は [多項式証明書](../ATG27/index.md#def-atg27-certificate) に従い、一つの適用では全ての埋め込み・近似に関して一様とする。
<!-- formal-statement-end -->

例えば実二次体では二つの実素点が各重み $1/2$ を持ちます。一方を特別、他方を価格の低い近似を持つ素点とすれば $\rho=1/2$ なので $Q\ge 2H/g^4$ が排除の閾値です。単に他の埋め込みで値が小さいという条件ではなく、低い価格の証明書を持つ近似が存在するという条件であることが重要です。

### 証明の見取り図

前講の二誤差障壁に合わせ、まず任意の固定正整数 $B$ を取り $t=\lceil J^B\rceil$ とします。$t$ コピーのうち高い価格を持つ因子を高々 $2\lfloor g^2t\rfloor$ 個に抑えます。最後に $B$ に依存しない損失の上界を確認してから、矛盾を得るのに十分大きい $B$ を選びます。特別な素点で目標に近い $K$ 係数のテンソル冪の補正を作り、低価格の近似を持つ素点では大部分の因子をその近似にします。その上で特別な素点を残し、不要な素点を消す乗数を選びます。跡の有限素点での整除性と、無限素点での価格評価を合わせれば前講の障壁に到達します。

## 2. 二段階の切断

$n$ 個のテンソル積に対する Frobenius ノルムは各ノルムの積です。各因子を $A_i$、その成分を $a_{i,\nu_i}$ とすると、固定積基底では

$$
\|A_1\otimes\cdots\otimes A_n\|_F^2
=\sum_{\nu_1,\ldots,\nu_n}\prod_i|a_{i,\nu_i}|^2
=\prod_i\sum_{\nu_i}|a_{i,\nu_i}|^2.
$$

両辺の非負平方根を取れば積の公式になります。以下 $k=\lfloor g^2t\rfloor$ とします。各コピーの位置は区別し、集合 $A\subset\{1,\ldots,t\}$ に対して位置 $i\in A$ の因子だけを差 $Y-T$ にします。$z$ は各位置の差を選んだ回数を記録する形式変数で、$[z^j]$ はその指数 $j$ の係数テンソルを取り出す記法です。例えば二位置なら $[z^1](T+zD)^{\otimes2}=T\otimes D+D\otimes T$（$D=Y-T$）となります。

<a id="lem-atg28-truncation"></a>

<!-- formal-statement-start -->
> **補題（特別な素点での冪の補正）**
>
> [Archimedes移送](#thm-atg28-transfer) の条件 (i) と (ii)（またはその合同版）を仮定する。直接近似の場合は $Y=X$、$U=T^{\otimes t}$ とし、合同版の場合は
>
$$
U=\sum_{j=0}^{k}[z^j](T+z(Y-T))^{\otimes t}
$$
>
> とする。ここで $[z^j]$ は $z^j$ の係数を表す。すると固定 $B$ に対して $U$ は $K$ 係数で、

$$
\|\iota(U)-Y^{\otimes t}\|_F=J^{-\omega(1)},
\qquad
\|\sigma(U)\|_F\le2^{2tH}\quad(\forall\sigma)
$$

> が成立し、共同サイズの有限素点項は高々 $tH$ である（十分大きい $J$）。
<!-- formal-statement-end -->

### 証明の見取り図

合同版の全展開で $z=1$ を代入すれば $Y^{\otimes t}$ です。省いた項には $k+1$ 個以上の小さい差があるため、巨大な他因子を掛けても誤差が抑えられます。

<!-- proof-start -->
### 証明

直接版では $A=\iota(T)$ と置き、積の因子を順に取り替えると

$$
A^{\otimes t}-X^{\otimes t}
=\sum_{j=1}^t A^{\otimes(j-1)}\otimes(A-X)\otimes X^{\otimes(t-j)}.
$$

零個の冪はスカラーの単位1です。従って差の和は $t$ 項です。$\|X\|_F\ge1$、$\log\|X\|_F\le(\log D_X)/2$ であり、両方の因子のノルムは $\|X\|_F+1$ 以下なので

$$
\|\iota(U)-X^{\otimes t}\|_F
\le t(\|X\|_F+1)^{t-1}2^{-P^{1/5}} .
$$

右辺の対数は $\log t+(t-1)\log(\|X\|_F+1)-P^{1/5}$。固定 $B$ で最初の二項は多項式、最後の負項の絶対値はそれを任意の多項式倍率で上回るので誤差は $J^{-\omega(1)}$ です。

合同版では省いた各項に $j\ge k+1>g^2t$ 個の差があり、残りの因子は $\|\iota(T)\|_F\le2^{H_0}+1\le2^{H_0+1}$。各差は $2^{-H_0/g^4}$ 以下なので、項数高々 $2^t$ から

$$
\|\iota(U)-Y^{\otimes t}\|_F
\le 2^{t+t(H_0+1)-g^2tH_0/g^4}
=2^{2t+tH_0(1-g^{-2})}.
$$

$g\to0$、$H_0\ge P$ なのでこれも $J^{-\omega(1)}$ です。

各埋め込みでは $T$ の成分絶対値は $2^H$ 以下なので $\|\sigma(T)\|_F\le2^H\sqrt{D_X}$、$Y$ のノルムは合同版で $2^{H_0}\le2^H$、直接版でも $\sqrt{D_X}\le2^H$ です。従って $\|Y-\sigma(T)\|_F\le 2^H(1+\sqrt{D_X})$。どの項も高々この上界の $t$ 冪、項数は高々 $2^t$。対数は高々 $t(H+1+\log(1+\sqrt{D_X}))$ で、$H\ge P$ が $\log D_X$ より十分大きいので $2tH$ 以下になります。

有限素点では $Y$ は整数係数です。各成分は $T$ の成分について整数係数の全次数 $t$ 以下の多項式であるため、[係数列の共同サイズ](../ATG27/index.md#def-atg27-joint-size) の有限項の評価を適用すると $h_v(U)\le t h_v(T)$。重み付きで足して高々 $tH$ です。
<!-- proof-end -->

例えば $t=3,k=1$ で $D=Y-T$ と書くと

$$
\begin{aligned}
U={}&T\otimes T\otimes T+D\otimes T\otimes T\\
&+T\otimes D\otimes T+T\otimes T\otimes D.
\end{aligned}
$$省略部分は二個または三個の $D$ を持ちます。一項ずつの位置を区別しているので、異なる位置の差を一つにまとめてはなりません。

次に (iii) の素点を選択素点とします。複素素点なら、整数係数の証明書に共役のパラメータを代入して他方の埋め込みにも同じ上界の証明書を得ます。このため選択素点上の全埋め込みで $\sigma(T)=V_\sigma+E_\sigma$、$\|E_\sigma\|_F\le2^{-Q}$ とできます。

<a id="lem-atg28-selected"></a>

<!-- formal-statement-start -->
> **補題（選択埋め込みでの低価格積）**
>
> [Archimedes移送](#thm-atg28-transfer) の条件 (i)–(iii)（(ii) は合同版でもよい）と [特別な素点での冪の補正](#lem-atg28-truncation) の $U,k$ を用いる。選択素点上の各埋め込み $\sigma$ で、符号付き積の和 $Z_\sigma$ が存在して
>
$$
\|\sigma(U)-Z_\sigma\|_F\le2^{3tH-g^2tQ}
$$
>
> を満たす。各積の $t$ 因子の証明書上界の和は $t(w-g/2)$ 以下であり、積の数は高々 $2^{2k}(\sum_{j=0}^k\binom tj)^2$、その対数は $O(tg^2\log(1/g))=o(tg)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

第一段階で残した $Y-\sigma(T)$ の位置を固定し、他の位置だけ $V_\sigma+E_\sigma$ に展開します。小さい $E_\sigma$ が多すぎる項は捨て、残した差を最後に高価格因子と低価格因子の和に戻します。

<!-- proof-start -->
### 証明

合同版では $Y-\sigma(T)$ の位置集合 $A$ は $|A|\le k$、直接版では $A=\varnothing$ だけです。その補集合で $\sigma(T)=V_\sigma+E_\sigma$ を展開し、$E_\sigma$ の位置集合 $C\subset\{1,\ldots,t\}\setminus A$ が $|C|\le k$ の項だけ残します。省いた項には $g^2t$ 個より多い誤差因子があり、他の全ての因子は十分大きい $J$ でノルム $2^{2H}$ 以下です。これは $\|\sigma(T)\|_F,\|Y-\sigma(T)\|_F$ の前節の評価と $\|V_\sigma\|_F\le\|\sigma(T)\|_F+2^{-Q}$ から従います。各位置の選択肢は差・$V_\sigma$・$E_\sigma$ の三種類なので項数は $3^t$ 以下。従って

$$
\|\sigma(U)-Z_\sigma\|_F\le 3^t\,2^{2tH-g^2tQ}\le 2^{3tH-g^2tQ}.
$$

最後の不等式は $\log3\le H$ で成立します。

残した項で $Y-\sigma(T)$ と $E_\sigma=\sigma(T)-V_\sigma$ をそれぞれ二項に戻します。符号はスカラーに吸収し、$A\cup C$ の外の少なくとも $t-2k$ 個の因子は $V_\sigma$ のままです。$Y$（合同版だけ）と $\sigma(T)$ の証明書の上界は $w+1$ なので各積の上界の和は

$$
(t-2k)(w-g)+2k(w+1)=t(w-g)+2k(1+g).
$$

$k\le g^2t$ で $2g(1+g)\le1/2$ が十分大きい $J$ で成立し、この上界は $t(w-g/2)$ 以下です。

集合 $A,C$ の選び方の数は高々 $(\sum_{j=0}^k\binom tj)^2$、各組の展開は高々 $2^{|A|+|C|}\le2^{2k}$ 項です。$k=0$ のときは項数1。それ以外では $p=g^2<1/2$ とし、$j\le k\le pt$ に対して

$$
p^j(1-p)^{t-j}\ge p^{pt}(1-p)^{(1-p)t}
$$

です（比 $p/(1-p)<1$）。二項定理で $\sum_{j=0}^k\binom tj p^j(1-p)^{t-j}\le1$ だから、$\sum_{j=0}^k\binom tj\le2^{t h_2(p)}$、ただし $h_2(p)=-p\log p-(1-p)\log(1-p)$。$-(1-p)\ln(1-p)\le p$ より $h_2(g^2)\le2g^2\log(1/g)+g^2/\ln2$。対数項数は高々 $2k+2t h_2(g^2)=O(tg^2\log(1/g))$、$tg$ で割ると $O(g\log(1/g))\to0$ です。
<!-- proof-end -->

## 3. 乗数と跡

特別な素点では $\iota(U)$ を残す必要があります。実素点なら一つの埋め込みが寄与し、複素素点なら二つの共役が寄与するので、実目標 $Y^{\otimes t}$ を取り出すため乗数の中心は $1/e_\iota$（$e_\iota=1$ または2）です。ここで $e_\iota$ は無限素点に属する埋め込みの個数であり、前講の有限素点の分岐指数とは異なります。他方、選択素点では乗数が大きくても低価格の積の和として回収できます。

<!-- proof-start -->
### 証明（Archimedes移送定理の完結）

[局所球の同時被覆](../ATG27/index.md#lem-atg27-cover) を適用して、次の条件を満たす $\xi\in K$ を求めます。

- 全ての有限素点：$\xi\in 2^q\mathfrak a(U)$ の局所化（$\mathfrak a(U)$ は共同分母イデアル）。
- 選択素点：$|\xi|_v\le2^{g^2tQ/3}$。
- 特別な素点：$|\iota(\xi)-1/e_\iota|\le2^{-4tH}$。
- その他の無限素点：$|\xi|_v\le2^{-4tH}$。

有限球の重み付き半径対数和を計算します。素イデアル $\mathfrak p_v$ に対する $\mathfrak a(U)$ の指数を $n_v$ とすれば、$2^q\mathfrak a(U)$ の局所指数は $n_v+q\operatorname{ord}_{\mathfrak p_v}(2)$ です。従って各有限球の半径は $|2|_v^q p^{-n_v/e_v}$ で、値群に属します。2の上の有限素点では $|2|_v=1/2$、[次数の基本等式](../../../代数系/ANF/ANF4/index.md#thm-anf4-fundamental-identity) により重みの総和は $\sum_{v\mid2}e_vf_v/r=1$ です。他の有限素点では $|2|_v=1$ です。これと前講の分母ノルムの計算を足すと、有限球の重み付き半径対数和は

$$
-q-\frac{\log N\mathfrak a(U)}r\ge-q-tH.
$$これは [係数列の共同サイズ](../ATG27/index.md#def-atg27-joint-size) と [特別な素点での冪の補正](#lem-atg28-truncation) の有限項を用いました。無限素点での選択集合の総重みは $\rho$、残りは $1-\rho$。従って全体の半径対数和は

$$
\begin{aligned}
&-q-tH-4(1-\rho)tH+\rho g^2tQ/3\\
&\ge -q-5tH+\rho g^2tQ/3\\
&\ge -q-5tH+tH/(3g^2).
\end{aligned}
$$

最後の行では $\rho Q\ge H/g^4$ を使いました。$g\to0$、$q\le P^{1/10}\le H$、$t\ge1$ なのでこれは $tH$ を上回り、$\log r+\log|\mathrm{disc}(K)|^{1/r}\le\mathrm{poly}$ を超えます。被覆補題の仮定が全て成立します。

[係数列の共同サイズ](../ATG27/index.md#def-atg27-joint-size) で共同分母イデアルを定めました。乗数の有限条件は、各成分 $u$ に対して $\xi u/2^q$ が全有限素点で整であることを保証します。従って大域の整数環に属し、$\xi U$ の全成分は $2^q\mathcal O_K$ に属します。[跡・ノルムの演算則と整性](../../../代数系/ANF/ANF2/index.md#prop-anf2-trace-norm-properties) から $F=\operatorname{Tr}_{K/\mathbb Q}(\xi U)$ は成分ごとに $2^q\mathbb Z$ に属します。

[埋め込みによる跡・ノルムの公式](../../../代数系/ANF/ANF2/index.md#thm-anf2-embedding-formulas) を成分ごとに使って $F=\sum_{\sigma}\sigma(\xi)\sigma(U)$ と分けます。

**特別な素点の寄与。** 一つの埋め込みで $\sigma(U)$ を $Y^{\otimes t}+L_\sigma$ と書くと $\|L_\sigma\|_F=J^{-\omega(1)}$ です。複素素点なら他方も同じ誤差ノルムで、$\sigma(\xi)$ は $1/e_\iota+\delta_\sigma$、$|\delta_\sigma|\le2^{-4tH}$。従って各寄与と $Y^{\otimes t}/e_\iota$ の差は

$$
\delta_\sigma\sigma(U)+L_\sigma/e_\iota
$$

であり、そのノルムは $2^{-4tH}2^{2tH}+\|L_\sigma\|_F/e_\iota$ 以下。$e_\iota$ 個を足すと $Y^{\otimes t}$ との差は $J^{-\omega(1)}$ になります。

**その他の無限素点。** 選択素点でも特別な素点でもない各埋め込みの寄与は $2^{-4tH}2^{2tH}=2^{-2tH}$ 以下。高々 $r$ 個なので合計ノルムは $r2^{-2tH}=J^{-\omega(1)}$ です。

**選択素点。** [選択埋め込みでの低価格積](#lem-atg28-selected) により、乗数を掛けた誤差は

$$
\|\sigma(\xi)(\sigma(U)-Z_\sigma)\|_F
\le2^{g^2tQ/3}\,2^{3tH-g^2tQ}
=2^{3tH-2g^2tQ/3}.
$$

$\rho\le1$ なので $g^2Q\ge H/(\rho g^2)\ge H/g^2$。指数は高々 $tH(3-2/(3g^2))$ で負の大きさが $tH$ を上回ります。$\log r\le\mathrm{poly}$ により合計誤差も $J^{-\omega(1)}$ です。

以上を足して移項すると

$$
Y^{\otimes t}=F-\sum_{\sigma\ \mathrm{selected}}\sigma(\xi) Z_\sigma+L,\qquad
\|L\|_F=J^{-\omega(1)} .
$$

直接版では $Y=X$。合同版では $Y\equiv X\pmod{2^q}$ であり、各成分の積の差は少なくとも一因子が $2^q$ の整数倍の和となるので $Y^{\otimes t}-X^{\otimes t}\in2^q\mathbb Z$。そこで

$$
G=F-(Y^{\otimes t}-X^{\otimes t}),\qquad
Z=-\sum_{\sigma\ \mathrm{selected}}\sigma(\xi)Z_\sigma
$$

と置けば $X^{\otimes t}=Z+G+L$、$G\in2^q\mathbb Z$ です。

各積の価格上界の和は $t(w-g/2)$ 以下です。全積数 $m$ の対数は $\log r+O(tg^2\log(1/g))$ 以下。十分大きい $J$ では後者は $tg/100$ 以下で、前者は $B$ に依存しない多項式上界です。乗数の対数は $\log^+|\sigma(\xi)|\le g^2tQ/3\le t\,2^{\mathrm{poly}}$。すべての証明書の条件は仮定通りで、各固定 $B$ に対してこの分解が構成できました。従って [多項式証明書の二誤差障壁](../ATG27/index.md#lem-atg27-obstruction) に矛盾します。
<!-- proof-end -->

ここで大きい乗数そのものを価格の高いテンソルとして数える必要はありません。非零スカラー倍は価格不変であり、その大きさが問題になるのは誤差と二進丸めの側です。また、$F$ の各共役寄与は別々には整数ではありません。全共役を足した跡で初めて整除性を使います。

## 4. 一つの切断階数だけを用いる場合

価格の代わりに一つの切断による平坦化行列の階数を測ると、平面の平坦空間を使わずに同じ排除を得られます。切断 $S=S_1\sqcup S_2$ とは地点を二つの非空集合に分けることです。各側の積基底をそれぞれ $e_\alpha,f_\beta$ とすると、$A=\sum_{\alpha,\beta}a_{\alpha\beta}e_\alpha\otimes f_\beta$ を行列 $M(A)=(a_{\alpha\beta})$ に並べます。これが切断による平坦化であり、[単位行列ブロック表示](../ATG7/index.md#prop-atg7-identity-blocks) と同じ行列を使います。

<a id="thm-atg28-cut-transfer"></a>

<!-- formal-statement-start -->
> **定理（切断階数によるArchimedes移送）**
>
> 各目標 $X$ に両側非空の一つの地点切断を固定し、[Archimedes移送](#thm-atg28-transfer) の $\mathcal P$ を全てこの切断での平坦化行列の階数の底2対数に置き換える。$w$ もその対数階数、証明書の上界 $u$ は全複素代入で階数が $2^u$ 以下である条件とする。その他の精度・サイズ・形状・素点の条件はそのままとする。この場合は平坦空間の存在定理なしに同じ排除が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

跡や丸めの代数操作は変えず、価格の加法性・和の上界・二誤差下界の三点だけを行列階数の結果に交換します。

<!-- proof-start -->
### 証明

切断平坦化を $M(A)$ とし $p(A)=\log\operatorname{rank}M(A)$（零なら $-\infty$）とします。積の平坦化では、各側の二つの因子の添字を組にすると

$$
M(A\otimes B)_{(\alpha,\gamma),(\beta,\delta)}
=M(A)_{\alpha\beta}M(B)_{\gamma\delta}.
$$

これは行・列の順序を除けば Kronecker 積です。階数 $a,b$ の各行列を可逆な行列で $I_a,I_b$ と零のブロックへ変形すると、積には $ab$ 個の単位対角成分だけが残り、階数は $ab$ です。和の階数は列空間が各列空間の和に含まれるため階数の和以下。従って

$$
p(A\otimes B)=p(A)+p(B),\qquad
p\left(\sum_{j=1}^m A_j\right)\le\max_j p(A_j)+\log m.
$$

非零スカラー倍と複素共役は階数を変えません。前節までの $U,Z_\sigma,\xi,G,Z,L$ の構成はこれらの演算則以外に価格の特殊な性質を使っていません。共有ラベル積は成分が0または1なのでノルムの見積もりもそのまま成立します。

[多項式証明書の二誤差障壁](../ATG27/index.md#lem-atg27-obstruction) の実部・丸め・Laurent係数切断・補間の操作をそのまま適用します。整数係数と共役対があるので $Z_0$ は実二進有理数、$G$ は整除された整数のまま。上側の和の係数だけが1になり

$$
p(Z_0)\le tw-tg/2+\log m+\log(4ds+2).
$$

ここで $b=\lceil P^{1/20}\rceil$ は切断後の二進分母指数、$d$ は丸める全多項式の次数上界、$s$ は丸めの二進桁数です。$b/q$ と $\epsilon=\|L_0\|_F/\|X^{\otimes t}\|_F$ は固定 $B$ で $J^{-\omega(1)}$ です。[二誤差のもとでの切断階数の下界](../ATG8/index.md#thm-atg8-robust-cut-rank) を目標 $X^{\otimes t}$、近似 $Z_0$ に適用します。切断階数は $2^{tw}$ なので

$$
\operatorname{rank}M(Z_0)\ge
2^{tw}(1-\epsilon^2)
\frac{1-\log(1+\epsilon/\sqrt{1-\epsilon^2})/q}{1+b/q}.
$$

右辺の倍率は $1-o(1)>0$。対数を取って $p(Z_0)\ge tw-o(1)$ です。一方、上側は $\log m\le tg/100+\mathrm{poly}+O(\log t)$ を代入して $tw-49tg/100+\mathrm{poly}+O(\log t)$ 以下になります。$g$ の逆多項式下界と一様な多項式指数に対して $B$ を十分大きく固定すると、$tg$ が損失を上回り矛盾します。平坦空間の定理は使っていません。
<!-- proof-end -->

この版が扱うのは固定切断です。全ての切断の階数が一致しても幾何価格が一致するとは限らないので、一般の平面価格版の代用とはなりません。

## 5. 演習

<a id="ex-atg28-a01"></a>

### ATG28-A01

- Level: A

$K$ が実二次体で一方を特別、他方を選択素点とし、$H=100,g=1/10$ とします。$\rho$ と $Q$ の必要下界を求めてください。

<!-- solution-start -->
各実素点の局所次数1、体の次数2なので $\rho=1/2$。$g^4=10^{-4}$、$\rho Q\ge H/g^4=10^6$ より $Q\ge2\cdot10^6$ bit です。この計算は有限パラメータでの必要精度の読み取りであり、漸近定理の全仮定の確認ではありません。
<!-- solution-end -->

<a id="ex-atg28-a02"></a>

### ATG28-A02

- Level: A

$t=4,k=1$ とし、合同版の $U$ の項数と省く項数を数えてください。

<!-- solution-start -->
差を選ばない項は1個、一個選ぶ項は $\binom41=4$ 個。従って $U$ は5項、全展開は $2^4=16$ 項なので省くのは11項です。内訳は $\binom42+\binom43+\binom44=6+4+1=11$ で、どの項にも差が二個以上あります。
<!-- solution-end -->

<a id="ex-atg28-a03"></a>

### ATG28-A03

- Level: A

$K=\mathbb Q(i)$、$\iota(U)=6+4i$、$\iota(\xi)=1/2$ とします。跡と、乗数を1にした場合の跡を求めてください。

<!-- solution-start -->
共役の寄与は $3-2i$、特別側は $3+2i$ なので跡は6。乗数1なら $(6+4i)+(6-4i)=12$ です。実目標6を取り出す中心が $1/2$ になる理由です。
<!-- solution-end -->

<a id="ex-atg28-a04"></a>

### ATG28-A04

- Level: A

整数 $Y=17,X=1,q=4$ とします。$Y^3-X^3$ が $2^q$ の倍数か確認してください。

<!-- solution-start -->
$Y-X=16$ で $Y^3-X^3=(Y-X)(Y^2+YX+X^2)=16(289+17+1)=16\cdot307=4912$。従って合同は冪でも保存されます。テンソル冪でも成分ごとの積の差を同じく分解します。
<!-- solution-end -->

<a id="ex-atg28-b01"></a>

### ATG28-B01

- Level: B

合同版の切断で $t=3,k=1$、$\|\iota(T)\|_F\le M$、$\|Y-\iota(T)\|_F\le\delta$ とします。省略誤差の上界を具体的に出し、$M=16,\delta=1/32$ の値を求めてください。

<!-- solution-start -->
二個の差を持つ項は $\binom32=3$ 個で各ノルム $\delta^2M$ 以下、三個の差を持つ項は1個で $\delta^3$ 以下です。三角不等式から $3M\delta^2+\delta^3=48/1024+1/32768=1537/32768$ です。一次の差の項は全て補正に残っているので $M^2\delta$ の項はありません。
<!-- solution-end -->

<a id="ex-atg28-b02"></a>

### ATG28-B02

- Level: B

$t=100,k=2,w=5,g=1/10$ とします。高価格因子を最大 $2k$ 個としたときの価格上界の和と $t(w-g/2)$ を比較してください。次に $g=1/20$、$t=400,k=\lfloor g^2t\rfloor$ でも比較してください。

<!-- solution-start -->
第一設定の上側は $96(5-0.1)+4(5+1)=494.4$、目標上側 $100(5-0.05)=495$ 以下です（この設定では $k$ を別途2と指定しています）。第二設定では $k=\lfloor400/400\rfloor=1$、上側は $398(4.95)+2(6)=1982.1$、目標は $400(4.975)=1990$ 以下。式 $t(w-g)+2k(1+g)$ に代入しても $1980+2.1=1982.1$ です。
<!-- solution-end -->

<a id="ex-atg28-b03"></a>

### ATG28-B03

- Level: B

$K$ が実二次体、$\rho=1/2$、$H=100,q=3,t=10,g=1/10,Q=2\cdot10^6$ とします。有限項が $-q-tH$ 以上の場合、乗数の全半径対数和の下界を求め、選択側の乗数を掛けた誤差の指数も計算してください。

<!-- solution-start -->
$\rho g^2tQ/3=(1/2)(1/100)10(2\cdot10^6)/3=100000/3$。全半径対数和について、非選択側の重み $1-\rho=1/2$ を使うと $-3-1000-2000+100000/3=90991/3$ 以上です。証明で用いた粗い下界 $-3-5000+100000/3=84991/3$ でも十分です。誤差の指数は $3tH-2g^2tQ/3=3000-400000/3=-391000/3$。正の半径余裕と負の誤差指数の両方を確認でき、乗数を許すことが誤差を大きくしすぎないと分かります。
<!-- solution-end -->

<a id="ex-atg28-c01"></a>

### ATG28-C01

- Level: C

仮に二次体で特別側の跡の寄与が $Y^{\otimes t}+L_1$、選択側の寄与が $cZ_\sigma+L_2$、跡 $F$ が $2^q$ の整数倍、$Y\equiv X\bmod 2^q$ とします。$\|L_1\|_F,\|L_2\|_F\le J^{-a}$ が全固定 $a$ で十分大きい $J$ に成立し、$cZ_\sigma$ は価格上界 $t(w-g/2)$ の積の和で項数条件も満たすとします。前講の障壁に代入する三成分を作り、選択側の符号と合同条件を確認してください。

<!-- solution-start -->
跡の式は

$$
F=Y^{\otimes t}+L_1+cZ_\sigma+L_2.
$$

移項して

$$
Y^{\otimes t}=F-cZ_\sigma-L_1-L_2
$$

となります。各成分では対応する整数因子を $y_i,x_i$ と書きます。一因子ずつ取り替えると

$$
\prod_{i=1}^t y_i-\prod_{i=1}^t x_i
=\sum_{j=1}^t\left(\prod_{i<j}y_i\right)(y_j-x_j)\left(\prod_{i>j}x_i\right).
$$

各項は $y_j-x_j$ を含み、他は整数ですから $2^q$ の倍数です。従って $D=Y^{\otimes t}-X^{\otimes t}$ は成分ごとに $2^q\mathbb Z$ に入ります。

従って $X^{\otimes t}=Z+G+L$ とするには

$$
Z=-cZ_\sigma,\quad G=F-D,\quad L=-L_1-L_2
$$

と置けばよく、$G\in2^q\mathbb Z$、$\|L\|_F\le2J^{-a}$ です。任意の固定指数を選べるので $J^{-\omega(1)}$ です。

負号はスカラーに吸収でき、積数と価格上界を変えません。前講の証明書と係数の大きさの条件も一様に満たし、全固定 $B$ でこの分解が構成できるなら [多項式証明書の二誤差障壁](../ATG27/index.md#lem-atg27-obstruction) に矛盾します。合同を確認せず $G=F-D$ としては整除性が失われます。
<!-- solution-end -->

## 6. 次講へ

有限素点での近似値は複素埋め込みの跡に直接現れません。次講では多項式族の係数を補間で取り出し、有限素点の合同を保つ補正を構成します。
