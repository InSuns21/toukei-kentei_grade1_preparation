# ATG16 跡に使う二誤差定理：subexponential項数、精度と分母の比、例外条件の照合

[共有添字積の二誤差定理](../ATG15/index.md#thm-atg15-two-error) は、小さいFrobenius相対誤差と大きい整除指数を持つ合同誤差を同時に許しながら共有ラベルの幾何費用を下から評価しました。数体の跡から得る近似には、補正テンソルの構造が分からず、分母も成長する場合があります。この講では形状だけで補正の費用を抑え、テンソル冪のコピー当たりの評価へ移ります。最後に、対向座標のwireでは分母に対するより鋭い評価ができる理由を説明します。

一次資料：[Arithmetic tensor geometry, §1.3, §8.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L225-L306)、[対向座標の評価](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2467-L2528)。以下 $\log$ は底2、$k\ge1$ とし、[modularスペクトル平坦空間](../ATG11/index.md#def-atg11-modular-space) の $k$ 次元版が存在すると仮定します。係数体 $F$ は $\mathbb R$ または $\mathbb C$ とします。前講と同じく、通常価格系の上限を $\mathcal P_k$、共有添字積の幾何費用を $w(Y)$、[Gaussian正規化平均幅](../../MMX/MMX9/index.md#def-mmx9-mean-width) を $\Delta(S)$ とします。平面の場合は $F=\mathbb C,k=2$ を代入します。存在証明は後続の課題です。

## 1. 形状だけで補正費用を評価する

共有添字積 $Y=\bigotimes_\nu D_{P_\nu}(q_\nu)$ の各因子は、地点集合 $S$ の非空部分集合 $P_\nu$ で次元 $q_\nu$ の [共通ラベル](../../MMX/MMX8/index.md#def-mmx8-shared-label) を共有します。全成分数は、零も含めて

$$
D_Y=\prod_\nu q_\nu^{|P_\nu|}
$$

です。各ラベル $\nu$ は地点 $x\in P_\nu$ ごとに $q_\nu$ 次元の脚を一つ持つためです。一方、非零成分数は $\prod_\nu q_\nu$ です。この二つは別の量です。例えば三地点で二値ラベルを共有すると全成分数8、非零成分数2、Frobeniusノルム $\sqrt2$ になります。

地点集合 $S$ の直径を $\operatorname{diam}(S)=\max_{x,y\in S}\|x-y\|_2$ とします。任意の一点 $o\in S$ から全脚を元の地点へ輸送すると、[wire距離と脚の輸送](../../MMX/MMX8/index.md#thm-mmx8-wire-distance) より各 $q_\nu$ 次元脚に距離と $\log_2 q_\nu$ の積を払えばよいです。したがって前講の補正費用 $\chi$ は

$$
\begin{aligned}
\chi&\le\sum_\nu \log_2 q_\nu\sum_{x\in P_\nu}\|x-o\|_2-w(Y)\\
&\le\operatorname{diam}(S)\log_2 D_Y.
\end{aligned}
$$

最後の不等式では $w(Y)\ge0$ を使いました。この上界は補正係数の大きさを要求しません。

<a id="thm-atg16-trace-bound"></a>

<!-- formal-statement-start -->
> **定理（跡への二誤差上界の形状版）**
>
> modularスペクトル $k$ 次元平坦空間が存在するとする。有限非空地点集合 $S$ 上の共有添字積 $Y$ と同形状のテンソル $Z,L,G$ が成分ごとに

$$
Y=Z+L+G,\qquad Z\in 2^{-B}\mathbb Z,\quad G\in2^Q\mathbb Z
$$

> を満たすとする。$B\ge0,Q\ge1$ は整数であり、

$$
\alpha=\log_2(1+3\|L\|_F/\|Y\|_F),\qquad
\beta=B/(B+Q),\qquad \alpha+\beta<1
$$

> とする。このとき

$$
\begin{aligned}
&(1-\alpha-\beta)(w(Y)-\mathcal P_k(Z))\\
&\le(\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y
+\Delta(S)\log_2 3.
\end{aligned}
$$
<!-- formal-statement-end -->

### 証明の見取り図

個別の補正価格を形状の輸送上界に置き換え、位置の選択費用を三値エントロピーの最大値で評価します。

<!-- proof-start -->
### 証明

[共有添字積の二誤差定理](../ATG15/index.md#thm-atg15-two-error) に $D=2$、$\theta=1-\alpha-\beta$ を代入します。上で計算した輸送費用により $K_L,K_G\le\operatorname{diam}(S)\log_2 D_Y$ です。従って

$$
\alpha K_L+\beta K_G\le(\alpha+\beta)
\operatorname{diam}(S)\log_2 D_Y.
$$

前講第1節で導入した三割合のエントロピー $\mathsf h$ は凹性により $\log_2 3$ 以下なので、残りの項は $\Delta(S)\log_2 3$ 以下です。これらを足すと主張になります。
<!-- proof-end -->

例えば距離2の二地点に二値ラベルを $n$ 本置いた場合、$w=2n$、$D_Y=4^n$ なので形状項は $4n(\alpha+\beta)$。この例では実は前講の $\chi=0$ が使えます。形状版は便利ですが、幾何配置による改善を捨てていることに注意します。

## 2. コピー当たりの下界と項数

固定した共有添字積を $n$ 個掛ける場合、各地点で冪をまとめても地点集合 $S$ は増えません。従って幅と直径は固定されます。正整数の項数 $m_n$ が劣指数的（subexponential）とは、$\log_2 m_n=o(n)$、つまり $\log_2 m_n/n\to0$ となることです。この条件を使うと、和の費用がコピー当たりでは消えます。例えば $m_n=n^5$ なら $\log_2 m_n/n=5\log_2 n/n\to0$。$m_n=2^{\sqrt n}$ でも $\log_2 m_n/n=1/\sqrt n\to0$ です。

<a id="cor-atg16-per-copy"></a>

<!-- formal-statement-start -->
> **系（コピー当たりの幾何費用下界）**
>
> modularスペクトル $k$ 次元平坦空間が存在し、有限非空固定地点集合 $S$ 上の共有添字積 $Y$ を固定する。各正整数 $n$ に対し

$$
Y^{\otimes n}=Z_n+L_n+G_n,\qquad
Z_n\in2^{-B_n}\mathbb Z,\quad G_n\in2^{Q_n}\mathbb Z
$$

> が成分ごとに成立し、整数 $B_n\ge0,Q_n\ge1$ は

$$
B_n/Q_n\longrightarrow0,\qquad
\|L_n\|_F/\|Y\|_F^n\longrightarrow0
$$

> を満たすとする。このとき

$$
\liminf_{n\to\infty}\frac{\mathcal P_k(Z_n)}n\ge w(Y).
$$

> さらに $Z_n$ が $m_n\ge1$ 個のwire積の局所制限の和で、$\log_2 m_n=o(n)$ なら、それらの最大重み付きwire長 $C_n$ は $C_n\ge nw(Y)-o(n)$ を満たす。重み付きwire長は各wireのEuclid長にその次元の底2対数を掛けて足したものである。
<!-- formal-statement-end -->

### 証明の見取り図

形状版の全成分数は $n$ に比例する対数を持ちますが、相対誤差と分母の比が0へ向かうので右辺を $n$ で割れば消えます。和を作る費用は共有選択番号のbit数で評価します。

<!-- proof-start -->
### 証明

$Y^{\otimes n}$ では $\log_2 D_{Y^{\otimes n}}=n\log_2 D_Y$、$w(Y^{\otimes n})=nw(Y)$、$\|Y^{\otimes n}\|_F=\|Y\|_F^n$ です。条件から $\alpha_n\to0$ かつ

$$
0\le\beta_n=\frac{B_n/Q_n}{1+B_n/Q_n}\to0.
$$

従って十分大きい $n$ で $\theta_n=1-\alpha_n-\beta_n>0$ です。[形状版](#thm-atg16-trace-bound) の目標を $Y^{\otimes n}$ に置き換え、両辺を $n\theta_n$ で割ると

$$
\begin{aligned}
\frac{\mathcal P_k(Z_n)}n\ge w(Y)
&-\frac{\alpha_n+\beta_n}{\theta_n}
 \operatorname{diam}(S)\log_2 D_Y\\
&-\frac{\Delta(S)\log_2 3}{n\theta_n}.
\end{aligned}
$$

右辺の減少分は0に収束し、第一の主張が従います。

第二の主張では各wire積の局所制限を $T_{n,i}$ とします。[整合的スペクトル価格系](../../MMX/MMX9/index.md#def-mmx9-compatible) の単調性・加法性から各 $H(T_{n,i})\le C_n$ です。和は全地点で各ブロックを別々にした直和から、各ブロックの基底を共通の出力へ写す局所制限で作れます。$\Delta(S)>0$ の場合、$\varphi_S(T)=2^{H(T)/\Delta(S)}$ とすれば直和の加法性から

$$
\varphi_S(Z_n)\le\sum_{i=1}^{m_n}\varphi_S(T_{n,i})
\le m_n2^{C_n/\Delta(S)}.
$$

対数を取って $\mathcal P_k(Z_n)\le C_n+\Delta(S)\log_2 m_n$。この上界は全ての $H$ に共通です。この計算は [スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules) の和の評価を底2に直したものです。第一の主張から $\max(0,w(Y)-\mathcal P_k(Z_n)/n)\to0$ なので、項数の条件を合わせると $C_n\ge nw(Y)-o(n)$ です。地点が一点だけなら $w=0$ かつwire長も非負なので同じ結論が成立します。
<!-- proof-end -->

正三角形（辺長1）の全頂点で二値ラベルを共有すると、[平坦空間の共有ラベル公式](../../MMX/MMX9/index.md#thm-mmx9-flat-law) の幅は半周長 $3/2$ です。二値wireをこの三角形の辺に沿ってだけ使うなら、各wireの重み付き長は $1\cdot\log_2 2=1$ です。この制約の下で上の系は少なくとも一つの項で $3n/2-o(n)$ 本のwireを要求します。任意の中継点を許す場合は本数ではなく重み付き長の総和についての下界です。切断階数だけの評価では一頂点と残り二頂点を分ける度に $n$ bit しか読み取れず、三地点の幾何費用の全体が見えません。

## 3. 跡の近似から必要な条件を取り出す

[跡から二誤差への分解](../ATG6/index.md#prop-atg6-trace-two-errors) では、数体の各複素埋め込みでの値の和が有理数となることを利用しました。その和を二進格子に載せ、合同の補正と小さい実数誤差を分離するのが次の目標です。ここではそのような補正を構成できた場合に必要な条件を点検します。

<a id="prop-atg16-error-ledger"></a>

<!-- formal-statement-start -->
> **命題（コピー尺度での二誤差条件）**
>
> modularスペクトル $k$ 次元平坦空間が存在するとする。有限非空固定地点集合 $S$ 上の共有添字積 $Y$ の非零成分数を $s$、全成分数を $D_Y$ とする。各 $n$ で $Y^{\otimes n}=Z_n+L_n+G_n$ が成分ごとに成立し、$Z_n\in2^{-B_n}\mathbb Z$、$G_n\in2^{Q_n}\mathbb Z$、$\|L_n\|_\infty\le2^{-a_n}$ とする。ここで $B_n\ge0,Q_n\ge1$ は整数、$a_n$ は実数であり、$\|L_n\|_\infty$ は固定基底における成分の絶対値の最大である。
>
> 次の二条件が成立すれば、コピー当たりの幾何費用下界の仮定を満たす。

$$
a_n-\tfrac n2\log_2(D_Y/s)\to+\infty,\qquad
B_n/Q_n\to0.
$$
<!-- formal-statement-end -->

### 証明の見取り図

成分ごとの誤差をFrobeniusノルムへ変換すると全成分数の平方根が掛かります。目標自身のノルムは非零成分数の平方根です。

<!-- proof-start -->
### 証明

$Y$ は各成分が0または1なので $\|Y\|_F=\sqrt s$、$Y^{\otimes n}$ の全成分数は $D_Y^n$ です。従って

$$
\begin{aligned}
\|L_n\|_F^2
&=\sum_{\mathbf i}|(L_n)_{\mathbf i}|^2
\le D_Y^n2^{-2a_n},\\
\frac{\|L_n\|_F}{\|Y\|_F^n}
&\le2^{-a_n+(n/2)\log_2(D_Y/s)}.
\end{aligned}
$$

第一条件から右辺は0へ収束します。第二条件と格子条件はそのまま [コピー当たりの幾何費用下界](#cor-atg16-per-copy) の仮定です。
<!-- proof-end -->

例えば $Y=D_S(2)$ が三地点を共有すると $s=2,D_Y=8$ なので必要な余裕は $a_n-n\to+\infty$ です。成分誤差が単に $2^{-n}$ 以下というだけでは比の上界は1のままです。$a_n=n+\sqrt n$ とすれば $2^{-\sqrt n}\to0$ となります。

跡を使う際には次の区別が重要です。

- 埋め込みでの近似を足した後の小さい誤差 $L$ のノルムと、有限素点の合同を保証する $G$ の整除指数を別々に確認します。
- 分母を払う指数 $B$ と合同指数 $Q$ は同じ底2で比較します。大きい $Q$ だけでは $\beta$ が小さいとはいえません。
- $L$ の格子条件は $L=Y-Z-G$ から従います。任意の複素近似値をそのまま二進有理数とみなすことはできません。
- 跡の乗数の存在、各素点での近似、補正の価格を保つ構成は別の責務です。本講の定理はそれらの存在を保証するものではありません。

## 4. 対向座標のwireでは分母の損失が対数にとどまる

形状版でエントロピーを $\log_2 3$ に置き換えると、$\theta$ が小さい場合に右辺を $\theta$ で割る損失が大きくなります。しかし原点を通るwireでは、補正価格の幾何的余剰 $\chi$ が0です。エントロピーをそのまま計算すればより鋭い評価ができます。

<a id="cor-atg16-coordinate"></a>

<!-- formal-statement-start -->
> **系（対向座標wireの分母障壁）**
>
> modularスペクトル $k$ 次元平坦空間が存在するとする。$E\ge1,B\ge0$ を整数とし、標準基底 $e_j$ に対して $-e_j,e_j$ を結ぶ二値wireを合計 $E$ 本掛けたテンソルを $W_E$ とする。
>
> 同形状のテンソル $Z_E,L_E,G_E$ が

$$
W_E=Z_E+L_E+G_E,\qquad
Z_E\in2^{-B}\mathbb Z,\quad G_E\in2^{4E}\mathbb Z,
\qquad \|L_E\|_\infty\le2^{-4E}
$$

> を満たすとする。$k$ を固定し、$E\to\infty$ で $\log_2(B+1)=o(E)$ なら

$$
\mathcal P_k(Z_E)\ge 2E-O_k(1+\log_2(1+B/E)).
$$

> 特に $B\le E^{1+o(1)}$ なら、価格不足は $E^{1-o(1)}$ の大きさにはなれない。
<!-- formal-statement-end -->

### 証明の見取り図

幾何的余剰を消したうえで、$\alpha$ が指数的に小さいことと、$\theta$ が分母比によって小さくなり得ることを別々に評価します。エントロピーの三項を $\theta$ で割った形で直接抑えます。

<!-- proof-start -->
### 証明

各wireの距離は2、次元2なので $w(W_E)=2E$ です。原点を中継点に取れば各wireの両脚の輸送距離の和は $1+1=2$。従って前講の $\chi=0$（非負性は [二誤差定理](../ATG15/index.md#thm-atg15-two-error) による）であり、$K_L=K_G=0$ です。全地点は固定有限集合 $\{\pm e_j:1\le j\le k\}$ の部分集合なので $\Delta(S)=O_k(1)$ です。

全成分数は $2^{2E}$、非零成分数は $2^E$。成分誤差から

$$
\epsilon=\frac{\|L_E\|_F}{\|W_E\|_F}
\le \frac{2^E2^{-4E}}{2^{E/2}}=2^{-7E/2}.
$$

$\ln(1+x)\le x$ を使うと $\alpha\le(3/\ln2)2^{-7E/2}$ です。$\beta=B/(B+4E)$ とおき、$v=1-\beta=4E/(B+4E)$ とすると

$$
\frac{\alpha}{v}
\le\frac3{\ln2}2^{-7E/2}(1+B/(4E))\to0
$$

です。実際 $\log_2(B+1)=o(E)$ なので $B+1=2^{o(E)}$ です。従って $\theta=v-\alpha>0$ が十分大きい $E$ で成立し、$\theta/v\to1$ です。

[二誤差定理](../ATG15/index.md#thm-atg15-two-error) の右辺にはエントロピー項だけが残ります。その $\theta$ で割った値は

$$
\frac{\mathsf h(\theta,\alpha,\beta)}{\theta}
=\log_2(1/\theta)
+\frac{\alpha\log_2(1/\alpha)}{\theta}
+\frac{\beta\log_2(1/\beta)}{\theta}.
$$

第一項は $\log_2(1+B/(4E))+o(1)$ です。第二項は $\alpha=0$ なら0。そうでなければ $x\log_2(1/x)$ の $x$ による導関数は $(\ln(1/x)-1)/\ln 2$ であり、$0<x<e^{-1}$ で正なので、$\alpha\le C2^{-7E/2}$ から分子は $O(E2^{-7E/2})$。$1/\theta=(1+o(1))(1+B/(4E))=2^{o(E)}$ 以下の成長なので第二項は $o(1)$ です。第三項では $0<\beta\le1$ に対して

$$
-\beta\ln\beta\le1-\beta=v
$$

が成立します。これは $\ln x\le x-1$ に $x=1/\beta$ を代入して $\beta$ を掛けた式です。$\beta=0$ も連続延長で成立します。従って第三項は $v/(\theta\ln2)=O(1)$ です。

全項を合わせると $\mathsf h/\theta=O(1+\log_2(1+B/E))$。幅が $O_k(1)$ なので第一の結論が従います。さらに $B\le E^{1+o(1)}$ なら $\log_2(1+B/E)=O(1)+o(\log E)$ で、例えば価格不足を任意固定 $0<\delta<1$ に対し $E^{1-\delta}$ で割れば0へ収束します。より強く、任意の実数列 $\delta_E\to0$ に対して $E^{1-\delta_E}$ で割っても0に収束します。例えば十分大きい $E$ で $1-\delta_E\ge1/2$ となり、$O(1+\log E)/\sqrt E\to0$ だからです。
<!-- proof-end -->

$B=E^2$ であれば一般の形状版を $\theta$ で割ったエントロピー項の損失は $O(E)$ にもなりますが、対向座標では $O_k(\log E)$ で済みます。ただし $B$ が指数的に大きい場合にこの証明がそのまま成立するとは限りません。例えば $B\sim2^{4E}$ で誤差上界が等号程度なら $\alpha/v$ が小さくなる保証が失われます。

## 5. 演習

<a id="ex-atg16-a01"></a>

### ATG16-A01

- Level: A

三地点で次元4のラベルを一つ、別の二地点で次元2のラベルを一つ共有する積について、全成分数、非零成分数、Frobeniusノルムを求めてください。

<!-- solution-start -->
**詳細解答**

全成分数は $4^3\cdot2^2=256$、非零成分数は $4\cdot2=8$。非零成分は全て1なのでノルムは $\sqrt8=2\sqrt2$ です。地点が重なっても同一地点の脚をまとめるだけで全成分数は変わりません。
<!-- solution-end -->

<a id="ex-atg16-a02"></a>

### ATG16-A02

- Level: A

$B_n=n,Q_n=n^2$ と $B_n=n^2,Q_n=n^2$ の二例で $\beta_n$ の極限を計算してください。

<!-- solution-start -->
**詳細解答**

前者は $\beta_n=n/(n+n^2)=1/(1+n)\to0$、後者は $\beta_n=n^2/(2n^2)=1/2$ です。どちらも合同指数 $Q_n$ は発散しますが、[コピー当たりの幾何費用下界](#cor-atg16-per-copy) の分母条件を満たすのは前者です。
<!-- solution-end -->

<a id="ex-atg16-a03"></a>

### ATG16-A03

- Level: A

$m_n=2^{\sqrt n},2^{n/3},n^4$ の三例をコピー当たりの選択費用で分類してください。

<!-- solution-start -->
**詳細解答**

順に $\log_2 m_n/n=1/\sqrt n,1/3,4\log_2 n/n$ です。第一と第三は0へ行き、第二は正定数なので選択費用を消せません。項数が発散するかどうかではなく、その対数の成長を比較します。
<!-- solution-end -->

<a id="ex-atg16-a04"></a>

### ATG16-A04

- Level: A

対向座標wireを $E$ 本置いたとき、全成分数、非零成分数、目標ノルム、幾何費用を求めてください。

<!-- solution-start -->
**詳細解答**

一本は2脚の各次元が2なので全成分4、非零成分2、費用2です。積を取ると全成分 $4^E=2^{2E}$、非零成分 $2^E$、ノルム $2^{E/2}$、費用 $2E$ となります。全成分数の平方根 $2^E$ と目標ノルム $2^{E/2}$ は区別します。
<!-- solution-end -->

<a id="ex-atg16-b01"></a>

### ATG16-B01

- Level: B

距離3の二地点に次元4の共有ラベル $Y$ を置きます。$Y^{\otimes n}$ への相対誤差が $1/n$、分母指数 $B_n=n$、合同指数 $Q_n=n^2$ とします。$n$ 当たりの形状版の下界を求めて極限を確認してください。

<!-- solution-start -->
**詳細解答**

$w(Y)=3\log_2 4=6$、全成分数 $D_Y=16$、幅と直径はともに3です。$\alpha_n=\log_2(1+3/n)$、$\beta_n=1/(1+n)$ と置けば $\theta_n=1-\alpha_n-\beta_n\to1$ です。[形状版](#thm-atg16-trace-bound) の両辺を $n\theta_n$ で割り

$$
\frac{\mathcal P_k(Z_n)}n
\ge6-\frac{12(\alpha_n+\beta_n)}{\theta_n}
-\frac{3\log_2 3}{n\theta_n}
$$

です。十分大きい $n$ では $\theta_n>0$ で、右辺は6に収束します。
<!-- solution-end -->

<a id="ex-atg16-b02"></a>

### ATG16-B02

- Level: B

三地点の次元4共有ラベルで成分誤差を $2^{-a_n}$ 以下とします。$a_n=2n$ と $a_n=2n+\log_2 n$ の場合の相対誤差上界を計算してください。

<!-- solution-start -->
**詳細解答**

$s=4,D_Y=64$ なので $\tfrac12\log_2(D_Y/s)=\tfrac12\log_2 16=2$ です。[コピー尺度での二誤差条件](#prop-atg16-error-ledger) のノルム評価から相対誤差は $2^{-a_n+2n}$ 以下。前者は1、後者は $2^{-\log_2 n}=1/n$ です。前者では実際の誤差が小さくなる可能性は残りますが、この成分上界だけでは相対誤差の収束を保証できません。
<!-- solution-end -->

<a id="ex-atg16-b03"></a>

### ATG16-B03

- Level: B

対向座標wireの評価で $B=E^3$ とし、$v=1-\beta$ の次数、$\alpha/v$ の上界、$\log_2(1/\theta)$ の主要項を求めてください。

<!-- solution-start -->
**詳細解答**

$v=4E/(E^3+4E)=4/(E^2+4)$ なので $v\sim4/E^2$。$\alpha\le C2^{-7E/2}$ より

$$
\alpha/v\le C(1+E^2/4)2^{-7E/2}\to0.
$$

従って $\theta=v(1-o(1))$ で

$$
\log_2(1/\theta)=\log_2((E^2+4)/4)+o(1)
=2\log_2 E-2+o(1).
$$

[対向座標wireの分母障壁](#cor-atg16-coordinate) での価格不足は $O_k(\log E)$ です。
<!-- solution-end -->

<a id="ex-atg16-c01"></a>

### ATG16-C01

- Level: C

辺長1の正三角形の全頂点で二値ラベルを共有した目標 $Y$ について、各 $n$ で $Z_n$ を $2^{\sqrt n}$ 以下の項の和として準備するとします。平面modularスペクトル空間が存在すると仮定します。各項は辺に沿う二値wire積の局所制限であり、近似が $Y^{\otimes n}=Z_n+L_n+G_n$、$Z_n\in2^{-n}\mathbb Z$、$G_n\in2^{n^2}\mathbb Z$、$\|L_n\|_\infty\le2^{-n-\sqrt n}$ を満たすとします。最大wire本数が $1.4n$ 以下であることが十分大きい $n$ で不可能と示してください。

<!-- solution-start -->
**詳細解答**

[平坦空間の共有ラベル公式](../../MMX/MMX9/index.md#thm-mmx9-flat-law) による辺長1の正三角形の幅は $3/2$ なので $w(Y)=3/2$。全成分数8、非零成分数2より [コピー尺度での二誤差条件](#prop-atg16-error-ledger) の閾値は $n\log_2(8/2)/2=n$ です。$a_n=n+\sqrt n$ で余裕 $\sqrt n\to+\infty$、相対誤差は $2^{-\sqrt n}$ 以下です。また $B_n/Q_n=n/n^2=1/n\to0$。従って [コピー当たりの幾何費用下界](#cor-atg16-per-copy) が適用でき

$$
\mathcal P_2(Z_n)\ge\tfrac32 n-o(n).
$$

各項のwireは距離1、二値なので価格上界は本数です。項数を $m_n$ とすれば $\Delta(S)\log_2 m_n\le(3/2)\sqrt n$。仮に各項のwire本数が $1.4n$ 以下なら

$$
\mathcal P_2(Z_n)\le1.4n+\tfrac32\sqrt n.
$$

二つを比較すると $0.1n\le o(n)+(3/2)\sqrt n$ となり、$n$ で割れば左辺0.1に対し右辺は0へ収束して矛盾します。ただしこれは平面modularスペクトル空間の存在を仮定した結論です。また、項数が $2^{cn}$（$c>0$）なら選択費用が線形なので、この矛盾が必ず得られるとは限りません。
<!-- solution-end -->

ここまでで平坦空間が存在する場合の幾何費用下界を、跡の近似で使える形にできました。次講からはその仮定自体を次元についての帰納で確保するための構成を学びます。
