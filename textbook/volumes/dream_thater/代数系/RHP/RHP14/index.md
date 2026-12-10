# RHP14 非退化性の三つの評価機構

<!-- definition-example-audit: strict -->

## 1. 一辺で多数の方向を見つけるには

前講の[局所Hecke検出条件 LP](../RHP13/index.md#def-rhp13-lp) では、次の二つを同時に要求した。入力が他の辺に漏れないことと、指定の辺の上で多くの入力方向を十分小さい付値で検出できることである。[単元係数の検出から対角テストへ](../RHP13/index.md#prop-rhp13-primitive-detection) により、どの単元係数の結合も深さ $D$ 以下で検出できれば、その族を対角テストへ変換できた。

本講は Adriazola の再構成 §12 の仮説 (A), (B), (C) を読む。小さい素数では (A) が入力の数、(B) がテストの精度を支え、中程度の素数では (C) が重みの窓（有限個の許容重みの集合）にわたる平均の悪い方向の割合を抑える。三つが同じ種類の不等式を述べているわけではない。原資料では大きい尺度 $x$ と表現の変数数 $k$ による閾値 $p_*=k^2x^{26}$ で区別する。小さい素数は $13\le p<p_*$、中程度の素数は $p_*\le p<X'$（$X'$ は補助素数の上端）であり、後者ではさらに $X'$ に近い素数冪を持つ素数を除く。

ここで $p$ は奇素数、$v=v_p$ は $v(p)=1$ と規格化した付値、$v(0)=+\infty$ とする。必要に応じて有限拡大体 $K/\mathbb Q_p$ に付値を延長し、その整数環を $\mathcal O$、一様化元を $\pi$、剰余体を $\mathbb F$ とする。従って $v(\pi)=1/e$（$e$ は分岐指数）である。前講の $v_\pi$ と混同しない。

## 2. 機構 A：多くの独立な入力を作る

斉次多項式（各単項式の全次数が等しい多項式）の単項式を整数係数で扱うとき、係数を $\pi$ で割った余りだけを見ても、独立性を保証できることがある。例えば整数行列の小行列式が剰余体で非零なら、元の整数環では単元である。これが symbol space（ここでは構成された入力多項式を剰余体上で張った空間）の階数を数える入口になる。

<a id="lem-rhp14-symbol-rank"></a>

<!-- formal-statement-start -->
> **補題（剰余体上の独立性からの持ち上げ）**
>
> $\mathcal O$ を一様化元 $\pi$ を持つ離散付値環、$\mathcal M$ を有限自由 $\mathcal O$ 加群とする。$g_1,\ldots,g_m\in\mathcal M$ の $\mathcal M/\pi\mathcal M$ における像が一次独立なら、$g_1,\ldots,g_m$ は $\mathcal M$ のある基底の一部である。
<!-- formal-statement-end -->

### 証明の見取り図

剰余体で非零の小行列式を選び、その行に対応しない標準基底を補う。

<!-- proof-start -->
### 証明

$\mathcal M$ の階数を $n$ とし、基底 $b_1,\ldots,b_n$ に対する $g_i$ の係数を第 $i$ 列に並べた $n\times m$ 行列を $G$ とする。剰余体で列階数が $m$ だから、$m$ 行からなる小行列の行列式が剰余体で非零である。その行を先頭へ移して $G=\binom{A}{B}$ と書く。ここで $A$ は $m\times m$ の整数可逆行列である。

残りの $n-m$ 個の標準基底を列に追加すると、全係数行列は

$$
\begin{pmatrix}A&0\\B&I_{n-m}\end{pmatrix}
$$

になる。行列式は $\det A$ で単元である。余因子行列を行列式で割れば逆行列も整数係数なので、この列族は基底である。特に任意の整数生成族の階数は、その剰余体での線形包の次元以上である。
<!-- proof-end -->

例えば $\mathbb Z_5^3$ の列 $(1,0,5)^{\mathsf T},(0,2,5)^{\mathsf T}$ は先頭二行の行列式が $2$ であるため、第三標準基底を補えば基底になる。対して $(5,0,0)^{\mathsf T}$ は体上では非零だが、剰余体では零になる。この判定は十分条件である。

### 2.1 Frobenius と桁による独立性

原資料では異なる位置に現れる多項式の指数を大きく離す。指数が重なると、別々の位置で独立な族を作っても積の独立性を失うからである。

<a id="lem-rhp14-digit-products"></a>

<!-- formal-statement-start -->
> **補題（桁分離された多項式積の独立性）**
>
> $\mathbb F$ を標数 $p$ の体とする。$P_1<\cdots<P_J$ は $p$ の正の整数冪とし、$X$ は有限個の変数の組とする。各 $j$ で一次独立な有限個の多項式 $(u_{j,i})_i$ を取る。$j<J$ の各多項式の各変数の指数は $P_{j+1}/P_j$ 未満とする。
>
> 各成分が $0\le\ell_t<P_1$ の指数ベクトル $\ell$ に対し、全ての添字の組からなる次の族は一次独立である。

$$
X^\ell\prod_{j=1}^J u_{j,i_j}(X^{P_j}).
$$
<!-- formal-statement-end -->

### 証明の見取り図

積の指数から下位の桁を順に剥がすと、元の各位置の指数が一意に復元できる。

<!-- proof-start -->
### 証明

積を展開した指数は

$$
a=\ell+\sum_{j=1}^JP_jm_j
$$

である。各座標を $P_1$ で割った余りが $\ell$ である。次に $(a-\ell)/P_1$ を $P_2/P_1$ で割った余りは $m_1$。その余りを引いて再び商を取ると $m_2$ が復元される。この操作を繰り返せば最後の商が $m_J$ となる。

従って各位置の単項式の形式的な直積を、上式の単項式へ送る線形写像は単射である。各位置の一次独立な有限個の多項式を、その位置で使う単項式の有限次元空間の基底に拡張する。拡張した基底の直積はテンソル積空間の基底をなす（各基底の座標を取り出す線形汎関数の積で一つの係数を取り出せる）。元の族の直積も独立なので、単射で送った表示の族は独立である。
<!-- proof-end -->

例えば $p=3$、$P_1=3,P_2=9$、一変数で各位置の族を $(1,1+X)$ とする。$\ell=0,1,2$ から得る12個の積は、基底を $(1,X)$ に変えると指数 $0,1,2,3,4,5,9,10,11,12,13,14$ の単項式になる。桁の範囲を外し、第1位置に $X^3$、第2位置に $X$ を許すと、$u_1(X^3)=X^9$ と $u_2(X^9)=X^9$ が衝突する（他方の位置には定数1を選ぶ）。

さらに $f\in\mathbb F_p[X]$ なら $f(X^{p^R})=f(X)^{p^R}$ である。実際、標数 $p$ では二項係数 $\binom pj$ が $0<j<p$ で零となり、係数の $p$ 乗も元の係数に等しい。この操作を $R$ 回繰り返す。係数が一般の $\mathbb F$ にある場合は係数にも Frobenius が作用するので、同じ等式を無条件には使えない。

辺を選別する判別式多項式 $D_\ell$ を掛ける段階では、その剰余 $\overline D_\ell\ne0$ が必要である。多項式環は整域だから $\sum_i c_i\overline D_\ell u_i=0$ なら $\sum_i c_i u_i=0$。従って積で次元は変わらない。ただしこの積が本当に許容入力の剰余になることは別の主張である。

### 2.2 数え上げから階数下界へ

位置 $s$ の次数 $d_s$、変数数 $k$ なら全単項式数は $\binom{d_s+k-1}{k-1}$ である（$d_s$ 個の印を $k-1$ 個の仕切りで分ける）。複数位置の積の全次元はその積である。原資料 (A) は型 $r$ の辺に対し、許容される入力の剰余の次元が、原資料の大きさの条件の下で次を下回らないと要求する。

$$
q^{-r(k-r)}
\left(1-\frac{N(t_0)r^2k}{Y}\right)
\prod_s\binom{d_s+k-1}{k-1}.
$$

ここで $q=p^{n'}$ は局所剰余体の大きさ（$n'$ は偶数の局所 Frobenius 周期）、$N(t_0)$ は軌道 $t_0$ に含まれる top（選定された位置）の個数、$Y=x^{13}$ は損失の尺度、$r$ は枠の次元である。式の前の因子は一辺あたりに割り振る量であり、[終点を固定した辺の個数](../RHP13/index.md#prop-rhp13-edge-count) が $q^{r(k-r)}$ 以上であることと対応する。

なぜ一部の例外を除外できるのか。標準単項式に付随する次数分配の重みを比較するため、組合せ数の対数を連続変数へ拡張する。$h$ を正整数、$y\ge0$ とし

$$
f_h(y)=\sum_{i=1}^h\log(y+i)-\log(h!).
$$

整数 $y$ なら $f_h(y)=\log\binom{y+h}{h}$ である。ここで $h$ を固定し、実変数 $y$ で微分する。プライムはこの常微分を表す。

$$
f'_h(y)=\frac{d f_h}{dy}(y)=\sum_{i=1}^h\frac1{y+i},
\qquad
f''_h(y)=-\sum_{i=1}^h\frac1{(y+i)^2}<0.
$$

従って $f_h$ は増加かつ凹で、$h/(y+h)\le f'_h(y)\le h/(y+1)$ が成り立つ。

<a id="lem-rhp14-tail-deficit"></a>

<!-- formal-statement-start -->
> **補題（次数の尾部不足による重みの減少）**
>
> $h,L$ は正整数、$B_0,\ldots,B_{L-1}\ge h$ は実数で $B_{i-1}\ge4B_i$（$1\le i<L$）とする。非負実数 $\alpha_0,\ldots,\alpha_{L-1}$ は全ての尾部について
>
$$
\sum_{i=u}^{L-1}(\alpha_i-B_i)\le0
\quad (0\le u<L)
$$
>
> を満たすとする。ある $u_0$ でこの和が $-X$ 以下（$X\ge0$）なら、関数 $f_h(y)=\log(\prod_{i=1}^h(y+i)/h!)$ に対し

$$
\sum_{i=0}^{L-1}(f_h(\alpha_i)-f_h(B_i))
\le-\frac{Xh}{4B_{u_0}}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

凹性で各項を接線により抑え、接線の傾きを尾部和の係数へ変える。

<!-- proof-start -->
### 証明

$b_i=f'_h(B_i)$、$b_{-1}=0$、$\delta_i=b_i-b_{i-1}$ と置く。$i>0$ のとき

$$
b_{i-1}\le\frac h{4B_i}
\le\frac12\frac h{B_i+h}\le\frac{b_i}2
$$

であり、$i=0$ でも $\delta_0=b_0\ge b_0/2$。従って $\delta_i\ge h/(4B_i)>0$ である。凹性から $f_h(\alpha_i)-f_h(B_i)\le b_i(\alpha_i-B_i)$。有限和の順番を変えて

$$
\sum_i b_i(\alpha_i-B_i)
=\sum_{u=0}^{L-1}\delta_u\sum_{i=u}^{L-1}(\alpha_i-B_i).
$$

全ての尾部和は非正なので、$u_0$ 以外の項を落としても上界になる。残る項は $-\delta_{u_0}X\le-Xh/(4B_{u_0})$ である。
<!-- proof-end -->

指数を取ると、対応する積の比は $\exp(-Xh/(4B_{u_0}))$ 以下となる。これは次数分配の例外の重みを小さくする機構である。原資料の Pieri 経路（対称冪を一つずつテンソル積し、各段階で許される最高重みの列）への適用には、実際の表現次元とこの重みの比較、経路の計数が必要になる。

## 3. 機構 B：入力を付値の小さいペアリングで検出する

多項式の係数をそのまま掛ける内積では、微分と掛け算の間に階乗のずれが生じる。単項式に階乗を重み付けすれば、微分と変数の掛け算が双対になる。ここで扱う形式は体上の[双線形形式](../../../基礎科目/LA/LA3E/index.md#def-la3e-bilinear-form)（各引数を別々に固定すると他方に線形な写像）であり、複素共役は取らない。LA3E では実数・複素数を係数体としたが、ここでは同じ二つの線形性の条件を標数0の体に対して用いる。変数の組を $X=(X_1,\ldots,X_k)$、非負整数の指数の組を $\alpha=(\alpha_1,\ldots,\alpha_k)$ とし、$X^\alpha=\prod_i X_i^{\alpha_i}$ と書く。多項式なので非零係数は有限個である。

<a id="def-rhp14-fock"></a>

<!-- formal-statement-start -->
> **定義（階乗重み付きFock形式）**
>
> 標数0の体 $K$ 上の有限個の変数の多項式 $F=\sum_\alpha F_\alpha X^\alpha$、$G=\sum_\alpha G_\alpha X^\alpha$ に対し、$\alpha!=\prod_i\alpha_i!$ と置き、

$$
\langle F,G\rangle=\sum_\alpha F_\alpha G_\alpha\alpha!
$$

> を Fock 形式とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp14-fock -->
**定義の確認**

一変数で $F=2+3X^2$、$G=1+X+4X^2$ とすれば、係数が一致する次数だけが寄与する。

$$
\langle F,G\rangle=2+3\cdot4\cdot2!=26.
$$

各引数の係数について線形なので双線形である。単項式 $X^j$ との評価は $j!F_j$ となる。

全ての評価が零なら、全ての $j$ について $j!F_j=0$。標数0では $j!\ne0$ だから全係数が零となる。多変数でも $G=X^\alpha$ を一つずつ取れば同じ結論を得る。

これは [双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form) の条件そのものである（非零ベクトルの自己評価が非零という条件ではない）。
<!-- definition-example-end -->

偏微分 $\partial_i=\partial/\partial X_i$ は他の変数を固定して $X_i$ だけを微分する。一変数では $\partial_X=d/dX$ である。一変数の単項式で $\langle X X^a,X^b\rangle$ と $\langle X^a,\partial_X X^b\rangle$ は $b=a+1$ のときだけ非零で、双方 $(a+1)!$。他変数は同じ指数の場合に同じ階乗が掛かる。線形性により一般の多項式でも

$$
\langle X_i F,G\rangle=\langle F,\partial_iG\rangle
$$

が成り立つ。これが Fock 形式の随伴関係である。

### 3.1 桁分解で現れるねじれ

指数を低位の桁 $\rho$ と高位の桁 $\beta$ に分けても、階乗の重みは単純な積にはならない。その誤差は付値が零の単元として取り出せる。

<a id="prop-rhp14-factorial-split"></a>

<!-- formal-statement-start -->
> **命題（階乗の桁分解と単元補正）**
>
> $P=p^g$、$g\ge1$、$\beta\ge0$、$0\le\rho<P$ を整数とする。次の積を定める（空積は1）。

$$
c_P(\beta)=\prod_{i=0}^{\beta-1}\prod_{y=1}^{P-1}(1+Pi/y),
$$

$$
d_P(\beta,\rho)=\prod_{y=1}^{\rho}(1+P\beta/y).
$$

> このとき

$$
(\rho+P\beta)!=\rho!(P!)^\beta\beta!c_P(\beta)d_P(\beta,\rho).
$$

> また $v(c_P(\beta)-1),v(d_P(\beta,\rho)-1)\ge1$ である。
<!-- formal-statement-end -->

### 証明の見取り図

長さ $P$ のブロックを分け、各ブロックの最後の整数と残りの整数を別に掛ける。

<!-- proof-start -->
### 証明

まず末尾 $\rho$ 個の積は

$$
\prod_{y=1}^\rho(P\beta+y)=\rho!d_P(\beta,\rho).
$$

また $1$ から $P\beta$ の各整数を $Pi+y$（$0\le i<\beta,1\le y\le P$）と表す。$y=P$ の積は $P^\beta\beta!$。残りは各 $Pi+y=y(1+Pi/y)$ だから、全体で $((P-1)!)^\beta c_P(\beta)$ となる。両者と末尾を掛けると式が得られる。

$1\le y<P$ なら $v(y)\le g-1$、従って $v(Pi/y)\ge1$（$i=0$ も含む）。同じ評価が $P\beta/y$ に成り立つ。各因子は $1+p\mathbb Z_p$ に属し、この集合は積で閉じている。よって両方の補正は $1$ と法 $p$ で合同である。
<!-- proof-end -->

例えば $P=p=3,\rho=1,\beta=2$ なら $c_3(2)=4(5/2)=10$、$d_3(2,1)=7$。右辺は $1!\,6^2\,2!\,10\cdot7=5040=7!$。両単元は $1$ と法3で合同である。付値は変わらないが、和で打ち消しが起こる可能性があるので、ペアリングから補正を捨ててよいわけではない。

原資料の (B) は、補正を指数の二項式で近似し、微分作用素へ置き換える。整数 $a,m\ge0$ について $\partial^{(m)}=\partial^m/m!$ とすれば

$$
X^m\partial^{(m)}X^a=\binom am X^a
$$

である。従って指数の係数に $\sum_{m\le M} b_m\binom am$ を掛けることは、作用素 $\sum_{m\le M}b_m X^m\partial^{(m)}$ を適用することと同じである。多変数でも座標ごとに同じ計算が成り立つ。

有限差分を $\Delta f(n)=f(n+1)-f(n)$ と置く。任意の非負整数 $n$ で

$$
f(n)=\sum_{j=0}^n\binom nj\Delta^jf(0)
$$

が成立する。シフト作用素 $S$ は $I+\Delta$ なので $(S^nf)(0)$ を二項展開すればよい。原資料では $p\ge5$ のとき階乗補正の正負の冪の有限差分に $v(\Delta^jf(0))\ge j/4$ を示す。したがって $c$ が正整数なら $j>4c$ の各項は $p^c$ の倍数であり、次数 $4c$ までの二項式で法 $p^c$ の近似ができる。ここで有限差分の評価そのものには $p$ 進対数の級数と付値の比較が必要で、階乗分解だけからは従わない。

### 3.2 格子に適合する射影の損失

Fock 形式の対角重みの半分を各係数の付値に加えると、二つの入力の重みの和がペアリングの付値に対応する。これを利用して整数性を保つ格子を選ぶ。

<a id="def-rhp14-balanced"></a>

<!-- formal-statement-start -->
> **定義（Fock形式の平衡格子）**
>
> $K/\mathbb Q_p$ を有限拡大とし、固定された多重次数を持つ多項式の有限次元空間を $V$ とする。$F=\sum_\alpha F_\alpha X^\alpha$ に対し

$$
w(F)=\min_\alpha\left(v(F_\alpha)+\frac12v(\alpha!)\right),
\quad w(0)=+\infty
$$

> と置く。$\mathcal B=\{F\in V:w(F)\ge0\}$ を平衡格子とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp14-balanced -->
**定義の確認**

$p=3$、$V$ を $X,Y$ の斉次3次式、$K=\mathbb Q_3(\pi)$、$\pi^2=3$ とする。$X^3$ の重みの半分は $v(3!)/2=1/2$、$X^2Y$ と $XY^2$ では $v(2!)/2=0$。従って

$$
\pi^{-1}X^3,\ X^2Y,\ XY^2,\ \pi^{-1}Y^3
$$

は $\mathcal B$ の基底である。各係数に課される下限がちょうどこれらの整数倍を許すからである。例えば $\pi^{-1}X^3+X^2Y$ の二つの重みは $-1/2+1/2=0$ と $0$ なので格子内にあるが、$\pi^{-2}X^3$ は $-1+1/2<0$ で格子外にある。一般の分岐指数 $e$ でも、単項式基底の各座標の条件は $v(F_\alpha)\ge-v(\alpha!)/2$ である。$v(K^\times)=\frac1e\mathbb Z$ だから $v_\pi(F_\alpha)=ev(F_\alpha)$ は整数（零係数では無限大）であり、各座標の許容係数は $\pi^{\lceil-e\,v(\alpha!)/2\rceil}\mathcal O$ であり有限自由な格子になる。
<!-- definition-example-end -->

<a id="lem-rhp14-balanced-powers"></a>

<!-- formal-statement-start -->
> **補題（平衡格子を保つ割冪作用）**
>
> 二つの異なる変数 $X,Y$ に対して $T=X\partial_Y$ とする。上の平衡格子で $T$ が多重次数を保つ同じ変数群内に作用するとき、任意の整数 $k\ge0$ について $T^k/k!$ は $\mathcal B$ を保つ。異なる変数群で同様の作用をする互いに可換な作用素 $T_i$ の符号付き和についても、その割冪は $\mathcal B$ を保つ。
<!-- formal-statement-end -->

### 証明の見取り図

単項式の移動で増減する階乗と、割冪の二項係数の付値を一緒に計算する。

<!-- proof-start -->
### 証明

$k>m$ なら $T^k(X^nY^m)=0$。$0\le k\le m$ なら

$$
(T^k/k!)(X^nY^m)=\binom mk X^{n+k}Y^{m-k}.
$$

係数 $a$ を含む単項式の重みの差は

$$
v\binom mk+\tfrac12v((n+k)!(m-k)!)
-\tfrac12v(n!m!)
$$

であり、二項係数の階乗表示を入れると

$$
\frac12v\frac{m!}{(m-k)!}
+\frac12v\frac{(n+k)!}{n!}-v(k!)
$$

となる。最初の商は $k!\binom mk$、次は $k!\binom{n+k}{k}$ だから差は非負である。他変数の階乗は変わらない。同じ単項式 $X^\alpha$ に集まる係数を $c_1,\ldots,c_h$、その単項式の階乗重みを $w_\alpha=\frac12v(\alpha!)$ とする。各項について $v(c_i)+w_\alpha\ge0$ なら

$$
v\left(\sum_{i=1}^h c_i\right)+w_\alpha
\ge \min_i v(c_i)+w_\alpha\ge0
$$
である。最初の不等式は付値の公理 $v(a+b)\ge\min(v(a),v(b))$ を有限回適用した結果である。

可換な $T_i$ に対し多項展開して

$$
(\sum_i\epsilon_iT_i)^k/k!
=\sum_{\sum k_i=k}\prod_i\epsilon_i^{k_i}T_i^{k_i}/k_i!
$$

を得る。ここで $\epsilon_i=\pm1$ である。右辺の各合成も和も格子を保つ。
<!-- proof-end -->

ここからは表現論の入力を用いる。表現とは作用素がベクトル空間に作用する仕組みであり、部分表現とは全作用素で不変な部分空間、既約とは零と全空間以外の部分表現がないことをいう。同じ型（作用を保つ同型で結ばれる型）の既約表現を全て集めた部分を等型成分とする。原資料は有理係数で定義された多重次数の空間に、各変数群の $\mathfrak{gl}_r$ の作用を入れる（ベクトル変数では $X_a\partial_b$、双対変数では $-X_b\partial_a$）。有理数上の Fock 形式は正定値であり、転置作用が随伴となる。ある部分表現 $U$ が全作用素で不変なら、$u\in U$、$w\in U^\perp$ に対して $\langle Tw,u\rangle=\langle w,T^{\mathsf T}u\rangle=0$。従って直交補空間も不変である。

同じ既約型の成分への射影はこのような分解を利用して得られるが、体上で射影が存在しても整数格子を保つとは限らない。例えば $\mathbb Q_3^2$ で標準内積を用い、$(1,1)$ への直交射影は $1/2$ を含むが単元である。一方 $p=5$、$(1,2)$ への射影の行列は

$$
\frac15\begin{pmatrix}1&2\\2&4\end{pmatrix}.
$$

これは整数格子を1段失う。射影が存在することと、分母の評価を得ることを区別する。

原資料の B7 では、行列単位 $E_{ab}$（第 $a$ 行第 $b$ 列だけが1の行列）の作用を用いる。対角作用 $E_{aa}$ の同時固有値の組を重みという。

$$
\mu=(\mu_1,\ldots,\mu_r).
$$

$\mu_1\ge\cdots\ge\mu_r$ のとき支配的という。座標単位ベクトルを $\varepsilon_a$ とすると、$a<b$ に対応する正根は

$$
\alpha=\varepsilon_a-\varepsilon_b.
$$

根作用素 $e_\alpha=E_{ab}$ は重みを $\alpha$ だけ上げ、$f_\alpha=E_{ba}$ は下げる。

全ての $e_\alpha$ で零になる重みベクトルを最高重みベクトルという。例えば通常の二変数の次数 $d$ の斉次式では $X_1^d$ は $X_1\partial_2$ で零となり、重みは $(d,0)$ である。

原資料は最高重みベクトルへの射影を極値射影子（Asherova–Smirnov–Tolstoy の公式）で表し、さらに等型成分全体へ戻す。公式の各正根の因子は、支配的な重み $\mu$ の空間上で

$$
\sum_{j\ge0}(-1)^j\binom{N_\alpha+j}{j}^{-1}
 f_\alpha^{(j)}e_\alpha^{(j)}
$$

となる。ここで $\rho$ は正根の半和、$\alpha^\vee$ は余根（この場合は第 $a$ 成分と第 $b$ 成分の差を取る汎関数）である。従って

$$
N_\alpha=\langle\mu+\rho,\alpha^\vee\rangle
=\mu_a-\mu_b+b-a\ge1.
$$

$e_\alpha^{(j)}=e_\alpha^j/j!$、$f_\alpha^{(j)}=f_\alpha^j/j!$ は根方向の作用の割冪である。$\mathrm{GL}_r$ の正根は添字 $a<b$ に対応して $\binom r2$ 本。重みの差の範囲が有限なので和も有限である。

二項係数の付値の上界を確認する。非負整数 $n$ について $v(n!)=\sum_{i\ge1}\lfloor n/p^i\rfloor$ である（各整数の $p$ の倍数、$p^2$ の倍数等を重複して数える）。従って

$$
v\binom Nj=\sum_{i\ge1}
(\lfloor N/p^i\rfloor-\lfloor j/p^i\rfloor
-\lfloor(N-j)/p^i\rfloor)
\le\lfloor\log_pN\rfloor
$$

となる。各括弧は0または1で、$p^i>N$ の項は零だからである。$N\ge1$ とした。

もし $N_\alpha+j\le M+r$ が非零の項に対して保証されれば、[平衡格子を保つ割冪作用](#lem-rhp14-balanced-powers) とこの付値評価により、各根の因子は高々 $\lfloor\log_p(M+r)\rfloor$ の損失となる。積全体で高々 $\binom r2\lfloor\log_p(M+r)\rfloor$ である。

等型射影の損失を得る仕組みも確認しておく。既約表現 $W$ の型を選び、$d=\dim W$ とする。表現 $V$ は既約表現の直和と仮定する。$\operatorname{Hom}(W,V)$ 上の作用は $X\cdot A=XA-AX$ であり、不変元は表現の作用を保つ写像である。不変部分への等変射影 $P_0$ を取り、分裂体上で $\operatorname{End}(W)$ の不変部分がスカラー写像のみであるとする。$W$ の基底 $b_i$ と双対 $b_i^*$ に対し、等型射影 $e_W$ は

$$
e_W(m)=d\sum_i P_0(b_i^*\otimes m)(b_i)
$$

となる。実際、$V$ の既約直和成分 $U$ が $W$ と異型なら表現の作用と可換な線形写像は零。$U$ が同型で同型写像 $\psi:W\to U$ を選べば、$\operatorname{Hom}(W,U)$ は $\operatorname{End}(W)$ と同一視され、その不変射影は $A\mapsto(\operatorname{tr}A/d)I$ となる。後者は等変で不変部分上の恒等写像であり、他の既約成分上では零だからである。$b_i^*\otimes m$ の像は $b_i^*(\psi^{-1}m)\psi/d$。上式に代入すれば $d$ が消え、$\sum_i b_i^*(\psi^{-1}m)\psi(b_i)=m$ を得る。従って全成分で式が成立する。

この公式を格子に適用するため、変数群の集合 $S$ を固定し、そこに含まれる多重次数の総和を $D_S$ とする。対角作用 $E_{aa}$ の固有値を重みの第 $a$ 成分とする。ベクトル変数の指数は正、双対変数の指数は負として加えるため、どの重みの第 $a$ 成分も $[-D_-,D_+]$ にある。ここで $D_-,D_+$ は双対群とベクトル群の総次数であり、$D_-+D_+=D_S$ である。よって二つの重みの各成分の差の絶対値は $D_S$ 以下である。

平衡格子は単項式の直和であり、単項式は重みベクトルなので重み空間への射影で保たれる。

既約部分表現 $W$ に対し $\Lambda_W=\mathcal B\cap W$ とする。[体部分空間に適合する格子基底](../RHP13/index.md#lem-rhp13-saturated-basis) により、この交わりは $W$ を張る自由格子である。

$W$ の不変性と[平衡格子を保つ割冪作用](#lem-rhp14-balanced-powers) により、$\Lambda_W$ も割冪で保たれる。$W$ の重み成分も $W$ に留まるので、$\Lambda_W$ は重み空間への射影でも保たれる。

写像の格子を $H=\operatorname{Hom}_{\mathcal O}(\Lambda_W,\mathcal B)$ とする。体上の写像を重みごとに分けるとき、$\omega$ の入力成分を $\omega+\nu$ の出力成分へ送る写像を足したものが重み $\nu$ の成分になる。

入力と出力の各重み射影は格子を保つから、$H$ も重みごとに分解できる。

ここで $X$ は変数名ではなく根作用素を表す。写像 $A:W\to V$ に対する作用は

$$
X\cdot A=X_V A-A X_W
$$

であり、$X_V,X_W$ はそれぞれ $V,W$ における同じ根方向の作用である。左から $X_V$ を掛ける作用と右から $X_W$ を掛ける作用は可換なので、割冪を二項展開すると

$$
\frac{(X\cdot)^k}{k!}A
=\sum_{i+j=k}(-1)^j X_V^{(i)} A X_W^{(j)}.
$$

各項は $\Lambda_W$ を $\mathcal B$ へ送るから $H$ に属する。

不変射影 $P_0$ は自明な既約成分への射影であり、非零重みを消す。重み0の空間で極値射影子を適用する。重み0の最高重みベクトルは自明な成分に属し、非自明な既約成分の重み0は負根作用で生成された部分に属するため、この射影子で消える。ここで等型成分への射影は他の型を核とするものを選ぶ。以上では極値射影子が支配的な重み空間上で最高重みベクトルへの射影を与える定理と、標数0の分裂した半単純表現における最高重み0の既約表現が自明表現であることを入力にしている。原資料の (B7) はこの二つの表現論の結果を利用する。

$H$ の重みは $V$ の重みと $W$ の重みとの差である。根 $\alpha$ に対し、重み0から $j\alpha$ へ上げる作用が非零なら、その重みの座標に $j$ が現れるので $j\le D_S$。

また、重み0では根の高さについて

$$
1\le N_\alpha=\langle\rho,\alpha^\vee\rangle\le r-1
$$

である。

従って非零項の二項係数の上の数は $D_S+r-1$ 以下であり、直前の付値評価によって

$$
N_S=\binom r2\lfloor\log_p(D_S+r-1)\rfloor
$$

と置くと $p^{N_S}P_0H\subset H$ が従う（$r\ge2$）。$\Lambda_W$ の整数基底 $b_i$ を先の跡公式の基底として選ぶ。$m\in\mathcal B$ なら $b_i^*\otimes m$ は $H$ に属する。従って $p^{N_S}P_0(b_i^*\otimes m)(b_i)$ は $\mathcal B$ に属し、整数 $d$ 倍と和を取っても留まる。よって等型射影 $e_W$ は

$$
p^{N_S}e_W\mathcal B\subset\mathcal B
$$

を満たす。等型成分の有限個の和への射影も同じ包含を満たす。値群が $\frac12\mathbb Z$ を含むとき（例えば $\pi^2=p$ の場合）は、任意の非零 $F$ を適切な付値を持つ体の元で倍して $w(F)=0$ にできるので、射影後の重みは $w(F)-N_S$ 以上となる。これが B7 の評価の機構である。跡公式には整数 $d$ の掛け算しか残らず、追加の分母を発生させない。

ただし B8 の実際の鎖・枠・Frobenius 置換を満たすテストの構成には、この射影評価だけでは足りない。

## 4. 機構 C：窓の中で悪い方向を平均する

ここでは $\mathcal O=\mathbb Z_p$ とし、必要なときは有限拡大の整数環へ移る。入力を固定してテストの候補を変えても、ある重みで全てのペアリングが深い付値を持つことがある。重み $z$ の窓全体を使えば、この例外を平均で抑えられる。

[双線形形式の行列表示と非退化性](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix) の基底展開を、ここでは $\mathbb Z_p$ 上の自由加群と $\mathbb Q_p$ 値の形式に用いる。基底 $e_1,\ldots,e_n$ における双線形形式 $\Psi$ の係数行列を $M_{ab}=\Psi(e_a,e_b)$ とする。$x=\sum_a x_a e_a$、$y=\sum_b y_b e_b$ に双線形性を適用すると、座標列を用いて

$$
\Psi(x,y)=\sum_{a,b}x_aM_{ab}y_b=x^{\mathsf T}My
$$

となる。複数のテストの座標列を並べた $n\times g$ 行列を $X,Y$ とすれば、全評価を並べた行列は $X^{\mathsf T}MY$ であり、以下の対角テスト条件と直接対応する。

行列の整数可逆な行・列操作により対角形に変換できることは[単元係数の検出から対角テストへ](../RHP13/index.md#prop-rhp13-primitive-detection) の証明で用いた。ここでは対角成分を $\pi$ の冪に揃え、その $v$ による指数を $s_i$（零成分では $+\infty$）と書く。最小付値の非零成分を選んで行と列を消すため、次の小行列の成分はその成分の倍数となる。反復により指数を非減少に並べられる。これが Smith 指数である。一般の PID についての [Smith標準形定理](../../MOD/MOD2/index.md#thm-mod2-smith-normal-form) を、ここでは離散付値環に適用している。

<a id="def-rhp14-bad-share"></a>

<!-- formal-statement-start -->
> **定義（深さに対する悪い方向の割合）**
>
> $L$ を階数 $n\ge1$ の自由 $\mathbb Z_p$ 加群とする。
> 双線形形式 $\Psi:L\times L\to\mathbb Q_p$ と非負整数 $D$ を固定する。
> 次の条件を満たす二組の元 $x_1,\ldots,x_g$ と $y_1,\ldots,y_g$ の最大個数を $g_D$ とする（空の組も許す）。

$$
x_i,y_j\in L,\qquad \Psi(x_i,y_j)=p^D\delta_{ij}
\quad(1\le i,j\le g).
$$

>
> 悪い方向の個数は $b_D=n-g_D$、悪い方向の割合は $b_D/n$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp14-bad-share -->
**定義の確認**

$L=\mathbb Z_5^2$、形式の行列を $\operatorname{diag}(1,5^3)$、深さ $D=1$ とする。$x_1=5e_1,y_1=e_1$ で評価は5。二組作れるなら二つの整数係数行列 $X,Y$ に対し $X^{\mathsf T}\operatorname{diag}(1,5^3)Y=5I_2$。行列式を取ると左辺の付値は3以上、右辺は2で矛盾する。従って $g_D=1,b_D=1$、割合は $1/2$ である。一般にも非零対角評価を持つ族は体上一次独立なので最大個数は $n$ 以下である。
<!-- definition-example-end -->

<a id="lem-rhp14-smith-bad"></a>

<!-- formal-statement-start -->
> **補題（Smith指数による悪い方向数の上界）**
>
> $L,\Psi,D$ は上の設定とする。$a\in\mathbb Z_p\setminus\{0\}$ を取り、$A=a(\Psi(e_i,e_j))_{ij}$ が整数行列であるとする。$A$ の Smith 指数を $s_i$ とすれば

$$
b_D\le\#\{i:s_i\ge D+1\}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

指数が $D$ 以下の各対角成分を、整数係数の拡大だけでちょうど $p^D$ に揃える。

<!-- proof-start -->
### 証明

整数可逆行列 $U,V$ により $UAV=\operatorname{diag}(p^{s_i}u_i)$ とする（非零成分の $u_i$ は単元）。$s_i\le D$ の添字を $I$ とする。$x_i=\sum_k U_{ik}e_k$、$y_j=a p^{D-s_j}u_j^{-1}\sum_k V_{kj}e_k$ とすれば全て整数格子内で、

$$
\Psi(x_i,y_j)
=p^{D-s_j}u_j^{-1}(UAV)_{ij}
=p^D\delta_{ij}
$$

となる。従って $g_D\ge|I|$。整数行列上では有限の指数は非負整数なので、その補集合が $s_i\ge D+1$ の添字集合である。係数 $a$ の掛け戻しが必要なのは元の形式 $\Psi$ に戻るためである。
<!-- proof-end -->

### 4.1 指数を切断すると零点も扱える

行列式の付値は指数の和である。しかし行列式が零の点では無限大になり、平均が無意味になる。指数を有限の深さ $E$ で止めれば、零成分も一つの悪い方向として数えられる。

<a id="lem-rhp14-smith-truncation"></a>

<!-- formal-statement-start -->
> **補題（合同行列の切断Smith指数）**
>
> $\mathcal O$ を有限拡大 $K/\mathbb Q_p$ の整数環、$E>0$ を $eE$ が整数となる数とする。$A,A'\in M_n(\mathcal O)$ が成分ごとに $v(A_{ij}-A'_{ij})\ge E$ を満たすとき、その $v(p)=1$ で規格化した非減少順の Smith 指数 $s_i,s'_i$ は

$$
\min(s_i,E)=\min(s'_i,E)
$$

> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

法 $\pi^{eE}$ の像の商は両方で同じであり、各層の次元で対角成分の切断値を復元する。

<!-- proof-start -->
### 証明

$T=eE$ と置く。合同条件より

$$
Q=\mathcal O^n/(A\mathcal O^n+\pi^T\mathcal O^n)
=\mathcal O^n/(A'\mathcal O^n+\pi^T\mathcal O^n).
$$

整数可逆な行列は $\pi^T\mathcal O^n$ を保つため、対角化した $Q$ は $\bigoplus_i\mathcal O/\pi^{t_i}\mathcal O$、$t_i=\min(es_i,T)$ である。各 $j=1,\ldots,T$ に対して $\pi^{j-1}Q/\pi^jQ$ の剰余体次元は $t_i\ge j$ の個数である。これらの個数から、$t_i=j$ の個数は隣接する個数の差、$t_i=0$ の個数は $n$ から最初の個数を引いて得られる。$A'$ でも商は同じなので切断値の多重集合は一致し、順に並べれば各 $i$ で一致する。
<!-- proof-end -->

### 4.2 等差数列上で根への近さを数える

二項式 $\binom zi=z(z-1)\cdots(z-i+1)/i!$ を多項式として扱う。有限拡大体の整数環の元 $y$ で $v(y)\ge H\ge h$、$0<l<p^h$ のとき

$$
\binom yl=\frac yl\prod_{i=1}^{l-1}\frac{y-i}{i}
$$

であり、$v(i)<h\le H$ なので $v(y-i)=v(i)$。よって $v(\binom yl)\ge H-h+1$。Vandermonde の恒等式 $\binom{z+y}k=\sum_{l=0}^k\binom z{k-l}\binom yl$ は、非負整数の場合の二項展開から多項式恒等式としても成り立つ。$z\ge0$ が整数、$k<p^h$ なら

$$
v\left(\binom{z+y}k-\binom zk\right)\ge H-h+1
$$

である。

次に $z_j=t+dj$（$0\le j<W$、$p\nmid d$）とし、ある根 $\zeta$ への付値が最大となる点を $j_*$ とする。$j\ne j_*$ で $v(z_j-\zeta)>v(z_j-z_{j_*})$ なら、非Archimedes三角不等式の等号条件から $v(z_{j_*}-\zeta)=v(z_j-z_{j_*})<v(z_j-\zeta)$ となり矛盾する。従って

$$
v(z_j-\zeta)\le v_p(j-j_*).
$$

$j\ne j_*$ の右辺の総和は $v(j_* !)+v((W-1-j_*)!)\le(W-1)/(p-1)$。最後は階乗の付値を各 $\lfloor m/p^a\rfloor\le m/p^a$ で抑えた。

<a id="thm-rhp14-window"></a>

<!-- formal-statement-start -->
> **定理（重みの窓におけるSmith指数の平均上界）**
>
> $p$ を素数、$K/\mathbb Q_p$ を有限拡大とする。正整数 $n,\Delta,h,W,E$ が $\Delta+1\le p^h,\ W\le p^h$ を満たすとする。行列多項式

$$
A(z)=\sum_{i=0}^{\Delta} C_i\binom zi,\qquad C_i\in M_n(\mathcal O)
$$

> の行列式は非零多項式で、次数 $m$、最高次係数 $\ell$ とする。実数 $\Lambda$ は

$$
v(\ell)+\frac m{p-1}\le n\Lambda
$$

> を満たすとする。$z_j=t+dj\ge0$（$0\le j<W$）は整数、$p\nmid d$ とする。$A(z_j)$ の Smith 指数を $s_i(j)$ とすると

$$
\frac1W\sum_{j=0}^{W-1}\#\{i:s_i(j)\ge E\}
\le n\left(\frac{\Delta}{W}+
\frac{\Lambda+\Delta(h-1)/W}{E}\right).
$$
<!-- formal-statement-end -->

### 証明の見取り図

各点を十分小さく摂動して切断指数を保ちつつ行列式の零点を避け、各根の寄与を最も近い一点と残りの点に分ける。

<!-- proof-start -->
### 証明

行列式を有限拡大で $\det A(z)=\ell\prod_{\nu=1}^m(z-\zeta_\nu)$ と分解する。整数行列の対角化は拡大後も整数可逆なので、規格化した指数は変わらない。$m\le n\Delta$ である。

固定した $z=z_j$ に対し $H=E+h-1$、$y=p^Hu$ と置く。$u$ は単元で、必要なら非分岐拡大により剰余体を十分大きくして選ぶ。$v(z-\zeta_\nu)\ne H$ のときは和の付値が二つの小さい方に等しい。等しいとき、$u$ の剰余が $-(z-\zeta_\nu)/p^H$ の剰余と一致しなければ同じ結論となる。除くべき剰余は高々 $m$ 個と零だけである。従って全根に対して同時に

$$
v(z+y-\zeta_\nu)=\min(v(z-\zeta_\nu),H)
$$

とできる。特に行列式は摂動後に非零である。

直前の二項式の評価を $k=i$ に適用すると $v(\binom{z+y}i-\binom zi)\ge E$ なので、$A(z+y)$ は整数行列で、$A(z)$ と法付値 $E$ で合同である。[合同行列の切断Smith指数](#lem-rhp14-smith-truncation) より、摂動後の指数を $s'_i$ とすれば

$$
E\,\#\{i:s_i(j)\ge E\}
\le\sum_i\min(s_i(j),E)
=\sum_i\min(s'_i,E)
$$

であり、最後は $\sum_i s'_i=v(\det A(z+y))$ 以下である。従って

$$
E\,\#\{i:s_i(j)\ge E\}
\le v(\ell)+\sum_\nu\min(v(z_j-\zeta_\nu),H).
$$

これを $j$ で足す。各根について最も近い点の寄与は $H$ 以下、残りの総和は直前の等差数列の評価から $W/(p-1)$ 以下。ゆえに

$$
E\sum_j\#\{i:s_i(j)\ge E\}
\le Wv(\ell)+m(H+W/(p-1))
$$

$$
\le Wn\Lambda+n\Delta(E+h-1).
$$

両辺を $EW$ で割ると所望の不等式となる。
<!-- proof-end -->

例えば $p=5$、$A(z)=\operatorname{diag}(z,1)$、$z=0,1,2,3,4$、$E=1$ とする。$\Delta=h=1,W=5$、$n=2,m=1,\ell=1$ だから $\Lambda=1/8$ を選べる。悪い指数は $z=0$ で一つ、それ以外では零なので平均は $1/5$。定理の右辺は $2(1/5+1/8)=13/20$。根の点を除外せず有限の評価を与える。

### 4.3 何が行列多項式を生むか

二組の変数 $w_1,\dots,w_r$、$u_1,\dots,u_r$ に対し、$Q=\sum_c w_cu_c$ を掛ける作用を $\mathsf E$、$\sum_c\partial_{w_c}\partial_{u_c}$ を $\mathsf F$ とする。[階乗重み付きFock形式](#def-rhp14-fock) の直後で示した随伴関係を二回使えば $\langle\mathsf E F,G\rangle=\langle F,\mathsf F G\rangle$。$w$ 群と $u$ 群それぞれの全次数が $o,n$ の多項式では $\mathsf F^j$ は各次数を $j$ 下げるので、$j>\min(o,n)$ で零になる。

原資料の結合作用素（tie operator）は非負整数の重みパラメータ $z$ に依存する。ここで $o,n$ は非負整数、$r$ は正整数である。$A_z=o+n+r+z-1$、$J=\min(o,n)$ と置くと、作用素の非零項は次の範囲にある。

$$
\Phi_z=\sum_{l=0}^J
\frac{(-1)^l\mathsf E^l\mathsf F^l}{(l!)^2\binom{A_z}l}.
$$

$A_z\ge J$ なので分母は非零である。例えば $r=o=n=1$、$F=wu$ とすると $\mathsf F F=1$、$\mathsf E\mathsf F F=wu$ だから $\Phi_z F=(1-1/(2+z))wu$。これを $2+z$ で掛けてペアリングを取ると $z+1$ となり、最高次係数は元の Fock 形式の評価1である。

<a id="prop-rhp14-tie-gram"></a>

<!-- formal-statement-start -->
> **命題（結合形式のGram多項式）**
>
> 標数0の体上で、二組の変数に関して $F,G$ をともに二重斉次次数 $(o,n)$ の多項式とする。$r\ge1$ は各組の変数数、$J=\min(o,n)$、$A_z=o+n+r+z-1$、$z\ge0$ は整数とする。前述の結合作用素と Fock 形式を使い
>
$$
m_l(F,G)=\frac{\langle\mathsf E^l\mathsf F^l F,G\rangle}
{(l!)^2\binom Jl}\quad(0\le l\le J)
$$
>
> と置く。このとき

$$
\binom{A_z}J\langle\Phi_z F,G\rangle
=\sum_{i=0}^J c_i(F,G)\binom zi,
$$

$$
c_i(F,G)=\sum_{l=0}^{J-i}(-1)^l
\binom{A_0-l}{J-l-i}m_l(F,G).
$$

> 特に $c_J(F,G)=\langle F,G\rangle$ である。
<!-- formal-statement-end -->

### 証明の見取り図

分母を共通の二項係数で消し、Vandermonde の恒等式で $z$ を分離する。

<!-- proof-start -->
### 証明

$\binom{A_z}J\binom Jl=\binom{A_z}l\binom{A_z-l}{J-l}$ は階乗表示で双方 $A_z!/(l!(J-l)!(A_z-J)!)$ となる。従って定義を展開すると

$$
\binom{A_z}J\langle\Phi_z F,G\rangle
=\sum_{l=0}^J(-1)^l\binom{A_z-l}{J-l}m_l(F,G).
$$

$A_z=A_0+z$ より、$\binom{A_z-l}{J-l}=\sum_{i=0}^{J-l}\binom zi\binom{A_0-l}{J-l-i}$。有限和の順を交換すると式を得る。$i=J$ では $l=0$ の項だけで係数は $\binom{A_0}{0}=1$、$m_0(F,G)=\langle F,G\rangle$ である。
<!-- proof-end -->

固定した $n_1$ 個の格子基底 $f_a$ に対してこの形式を行列化する。$J\ge1$ とし、ある整数 $x_0\ge0$ と非零規格化因子 $d_F\in\mathbb Q_p$ を選ぶ。原資料の一つのレベルでは他の結合作用を合成した $T$ が同じ二重次数を保つとし、全ての $p^{x_0}m_l(Tf_a,f_b)/d_F$ が整数と仮定する。さらに $c_J$ に対応する行列 $B=(p^{x_0}\langle Tf_a,f_b\rangle/d_F)$ が非零対角成分を持つ対角行列で、各対角成分の付値が $x_0+D_1$ 以下とする。

ここで $L=\sum_a\mathbb Z_p f_a$ とし、$f_a$ は $L$ の基底とする。[結合形式のGram多項式](#prop-rhp14-tie-gram) により係数行列

$$
C_i=(p^{x_0}c_i(Tf_a,f_b)/d_F)_{a,b}
$$

を得る。各 $c_i$ は $m_l$ の整数係数線形結合なので仮定から $C_i$ は整数行列である。

特に $C_J=B$ であり、$\binom zJ=z^J/J!+\text{低次項}$ から、行列多項式の最高次数の係数行列は $B/J!$。

行列式の各項は $n_1$ 個の成分の積なので次数は高々 $n_1J$。その次数の係数は全ての成分で最高次項を取った和、すなわち

$$
\ell=\det(B/J!)=\frac{\det B}{(J!)^{n_1}}
$$

である。対角成分が非零なのでこの係数も非零、次数はちょうど $n_1J$ となる。従ってその付値と次数を合わせると

$$
v(\ell)+\frac{n_1J}{p-1}
\le n_1\left(x_0+D_1+\frac J{p-1}-v(J!)\right).
$$

$J/(p-1)-v(J!)\le\Lambda_1$ と仮定し、$D\ge0$、$W,h\ge1$ を整数で $J+1\le p^h, W\le p^h$ と選べば、[重みの窓におけるSmith指数の平均上界](#thm-rhp14-window) を $\Delta=J,E=D+1$、$\Lambda=x_0+D_1+\Lambda_1$、連続する $W$ 個の非負整数の重み $z=z_0,\ldots,z_0+W-1$（公差1）に適用できる。各評価行列は元の形式 $\Psi_z(F,G)=\langle\Phi_z TF,G\rangle/d_F$ に非零整数 $p^{x_0}\binom{A_z}J$ を掛けたものなので、[Smith指数による悪い方向数の上界](#lem-rhp14-smith-bad) から

$$
\frac1W\sum_z b_D(\Psi_z,L)
\le n_1\left(\frac JW+
\frac{x_0+D_1+\Lambda_1+J(h-1)/W}{D+1}\right).
$$

これが原資料の一レベルの評価である。$J/W$ は窓に対する多項式次数の比、残りは付値の損失を許容深さで割った量である。$J=0$ のときは行列が定数なので、行列式の付値を直接使えばよい。実際のレベルの格子分解や整数性、異なる結合座標での平均化はさらに必要となる。

## 5. 三つを接続する際に残る仮定

原資料 §12 の証明責務を分けると、以下のようになる。ここで A/B/C の記号は RHP4 の主不等式の補助評価の名称とは別である。

| 機構 | 得られるもの | 原資料で残る接続 |
|---|---|---|
| A（入力） | 剰余の独立性、桁分離、尾部不足による次数重みの減少 | A2 の粗い生成元から真の生成元への移行、A5 の prefix 型との両立、A6–7 の経路集中、A9 の個別損失率 |
| B（検出） | 階乗単元、割冪、射影の分母の制御 | B8 の三段階から実際のテストへの合成、B9 の辺格子への移送 |
| C（平均） | 切断指数、窓平均、一レベルの評価 | C6 の係数整数性、C8–11 のレベル分解・平均・区間の合成・LPへの移行 |

固定版の B7 には不変射影と跡を用いた証明が追加されている。先行する未記述との記載だけで B7 を未証明と判定しない。一方、B7 の証明があっても B8, B9 が自動で成立するわけではない。

(A) の最終計数で、例えば $N$ 個の位置ごとの三つの保持率 $1-5/Y,1-1/Y,1-r/(2Y)$ と、$J\le N$ 個の区間ごとの保持率 $1-1/(32Y)$ がそれぞれ成立したと仮定する。$r\ge2,k\ge5,Nr^2k<Y$ なら全ての保持率が $[0,1]$ に属し、積は少なくとも

$$
1-\frac{J/32+N(6+r/2)}Y
\ge1-\frac{Nr^2k}Y.
$$

<!-- proof-start -->
### 証明（保持率の積の評価）

各損失率を $a_i$ とする。全て $0\le a_i\le1$ だから、保持率の積に対して

$$
(1-a)(1-b)=1-a-b+ab\ge1-a-b
$$

を繰り返し適用できる。位置ごとの損失率の和は $(6+r/2)/Y$、区間ごとの損失率は $1/(32Y)$ である。従って保持率全体の積は $1-(J/32+N(6+r/2))/Y$ 以上になる。

次に $J\le N$ を使い、$r\ge2,k\ge5$ の下で

$$
6+\frac r2+\frac1{32}\le r^2k
$$

を適用すると、掲げた下界を得る。
<!-- proof-end -->

この計算に先立つ各保持率そのものの保証は別途必要である。

(B) では鎖と枠を満たす平衡格子の重みが0である各入力に対し、Frobenius 置換を施した許容テストがあり、原資料の深さ $n_0+D_m+D_l+3\kappa_p$ 以下で検出できることが必要である。$n_0=\frac12v(\prod_s d_s!)$ は階乗の基準、$D_m,D_l$ は鎖・枠での損失、$\kappa_p$ は基底選択の損失である。上限の足し算自体と、それぞれのテストの構成を分ける。

(C) は位置の区間で悪い方向の割合の平均を $C(s-\sigma+1)\nu_1/Y$ 以下にする主張である。$s$ は位置数、$\sigma$ は分割位置、$\nu_1$ は原資料の重み窓に関するパラメータ、$C$ は定数である。一レベルの結果をこの形にするには、全レベルの次元で重み付けして足し、各区間の損失を辺のテストへ移す必要がある。特に割合の単純平均と、悪い方向の総数を全次元で割る平均は異なる。

三つの仮説を使う原資料の LP 定理は条件付きである。前講の [良い方向による切断余長の上界](../RHP13/index.md#prop-rhp13-truncated-loss) と接続すると、入力数の不足が $\kappa$、深さの損失が $D$ に現れる。原資料の自然言語再構成と、別経路を用いる短縮 Lean 版を同じ論証とみなさない。

## 6. 演習

### Level A

<a id="ex-rhp14-a1"></a>

#### A1. 剰余での独立性

$\mathbb Z_7^3$ で $g_1=(2,1,7)^{\mathsf T}$、$g_2=(1,3,0)^{\mathsf T}$ を第三標準基底で補えるか判定せよ。

- Level: A
- ID: RHP14-A1

<!-- solution-start -->
**詳細解答。** [剰余体上の独立性からの持ち上げ](#lem-rhp14-symbol-rank) の判定に従う。係数行列は

$$
\begin{pmatrix}2&1&0\\1&3&0\\7&0&1\end{pmatrix}.
$$

第三列で展開して行列式は $2\cdot3-1\cdot1=5$。7で割り切れないので単元であり、整数可逆である。従って三列は基底をなす。
<!-- solution-end -->

<a id="ex-rhp14-a2"></a>

#### A2. 指数の桁を戻す

$P_1=5,P_2=25$ のとき $a=93$ を $\ell+5m_1+25m_2$ と表せ。ただし $0\le\ell,m_1<5$、$m_2\ge0$。

- Level: A
- ID: RHP14-A2

<!-- solution-start -->
**詳細解答。** [桁分離された多項式積の独立性](#lem-rhp14-digit-products) の復元法を使う。$93=5\cdot18+3$ なので $\ell=3$。$18=5\cdot3+3$ なので $m_1=3,m_2=3$。実際 $3+15+75=93$。余りを取るごとに下位桁が一意なので他の解はない。
<!-- solution-end -->

<a id="ex-rhp14-a3"></a>

#### A3. 階乗の補正

$p=P=5,\beta=1,\rho=2$ で $c_P(\beta)$ と $d_P(\beta,\rho)$ を求め、階乗の分解と付値を確かめよ。

- Level: A
- ID: RHP14-A3

<!-- solution-start -->
**詳細解答。** [階乗の桁分解と単元補正](#prop-rhp14-factorial-split) では $i=0$ の項だけなので $c_5(1)=1$。$d_5(1,2)=(1+5)(1+5/2)=6\cdot7/2=21$。従って右辺は $2!\,5!\,1!\cdot21=5040=7!$。$v_5(c_5(1)-1)=+\infty$、$v_5(21-1)=v_5(20)=1$ であり、$v_5(7!)=v_5(5!)=1$ である。
<!-- solution-end -->

<a id="ex-rhp14-a4"></a>

#### A4. 平衡格子と割冪

$p=3$、$K=\mathbb Q_3(\pi)$、$\pi^2=3$ とする。$F=\pi^{-1}Y^3$ の平衡格子に関する重みと $(X\partial_Y)^2 F/2!$ の同じ重みを求めよ。

- Level: A
- ID: RHP14-A4

<!-- solution-start -->
**詳細解答。** [Fock形式の平衡格子](#def-rhp14-balanced) により $w(F)=-1/2+v_3(3!)/2=0$。[平衡格子を保つ割冪作用](#lem-rhp14-balanced-powers) の単項式式から像は $3\pi^{-1}X^2Y$。係数の付値は $1-1/2=1/2$、階乗 $2!1!=2$ の付値は0なので重みは $1/2$。像は平衡格子に留まる。
<!-- solution-end -->

<a id="ex-rhp14-a5"></a>

#### A5. 切断と悪い方向

$A=\operatorname{diag}(1,7^2,7^5,0)$ を $\mathbb Z_7$ 上の形式の行列とする。$D=2$ で悪い方向数の上界、深さ $E=3$ の切断指数を求めよ。

- Level: A
- ID: RHP14-A5

<!-- solution-start -->
**詳細解答。** [Smith指数による悪い方向数の上界](#lem-rhp14-smith-bad) の指数は $0,2,5,+\infty$。$D+1=3$ 以上は後ろの二つであるから $b_D\le2$。実際 $x_1=7^2 e_1,y_1=e_1$、$x_2=e_2,y_2=e_2$ が二つのテストを作る。[合同行列の切断Smith指数](#lem-rhp14-smith-truncation) の切断値はそれぞれ $0,2,3,3$（その和は8）。零成分も有限の深さに切断される。
<!-- solution-end -->

### Level B

<a id="ex-rhp14-b1"></a>

#### B1. 尾部不足と次元比

$h=2$、$B=(20,5)$、$\alpha=(21,3)$ で尾部条件を確認し、重み積の比を求めて尾部不足の上界と比較せよ。

- Level: B
- ID: RHP14-B1

<!-- solution-start -->
**詳細解答。** [次数の尾部不足による重みの減少](#lem-rhp14-tail-deficit) の仮定は $20=4\cdot5$、$5\ge2$。尾部差は $u=0$ で $1-2=-1$、$u=1$ で $-2$。$u_0=1,X=2$ を取ると上界の指数は $-2\cdot2/(4\cdot5)=-1/5$。実際の比は

$$
\frac{\binom{23}{2}\binom52}
{\binom{22}{2}\binom72}
=\frac{2530}{4851}<\frac35.
$$

一方 $e^{-1/5}\ge1-1/5=4/5$（指数関数は接線以上）だから、得た比は確かに定理の上界以下である。
<!-- solution-end -->

<a id="ex-rhp14-b2"></a>

#### B2. 直交射影の分母

$\mathbb Q_5^2$ に通常の双線形形式を置く。$U$ を $(2,1)^{\mathsf T}$ が張る直線とし、これへの直交射影 $P$ を求め、$5P$ は整数格子を保つが $P$ は保たないことを示せ。

- Level: B
- ID: RHP14-B2

<!-- solution-start -->
**詳細解答。** $u=(2,1)^{\mathsf T}$ とすると $u^{\mathsf T}u=5$。$x-Px$ が $u$ と直交する条件は $u^{\mathsf T}x-5c=0$（$Px=cu$）である。従って

$$
P=\frac15\begin{pmatrix}4&2\\2&1\end{pmatrix}.
$$

分子の行列を $M$ とすると $M^2=\begin{pmatrix}20&10\\10&5\end{pmatrix}=5M$ なので $P^2=P$。対称で像は $U$、従って直交射影である。$5P=M$ は整数係数だが $Pe_2=(2/5,1/5)^{\mathsf T}$ は両座標の付値が $-1$ なので整数格子の外に出る。体上での射影の存在だけでは付値損失を消せない。
<!-- solution-end -->

<a id="ex-rhp14-b3"></a>

#### B3. 二項式の小摂動

$p=5,z=4,y=25,k=4$ とする。$\binom{z+y}k-\binom zk$ の付値を計算し、$h=1,H=2$ の評価と比較せよ。

- Level: B
- ID: RHP14-B3

<!-- solution-start -->
**詳細解答。** $\binom{29}4=29\cdot28\cdot27\cdot26/24=23751$、$\binom44=1$ なので差は $23750=5^4\cdot38$。付値は4である。本文の二項式の摂動評価では $k=4<5^h=5$、$v(y)=2=H\ge h$ なので下界は $H-h+1=2$。実際はそれより強い。Vandermonde の各項の下界は保たれるが、和ではさらに相殺が起き得る。
<!-- solution-end -->

<a id="ex-rhp14-b4"></a>

#### B4. 重み付き平均の違い

二つのレベルの次元が $10,90$、悪い方向がそれぞれ $5,9$ である。レベルごとの割合の単純平均と、全方向に対する割合を比較せよ。さらに全方向を深さ $D$ 以下で検出できる方向と悪い方向に分ける場合、切断深さ $m$ の余長の上界（$v_\pi(p)=2$）を求めよ。ただし階数100の自由格子 $H$ の基底 $b_1,\ldots,b_{100}$ と部分加群 $J\subset H$ があり、良い86方向について $p^D b_i\in J$（$1\le i\le86$）と仮定する。余長は $H/(J+p^mH)$ の長さとする。

- Level: B
- ID: RHP14-B4

<!-- solution-start -->
**詳細解答。** 単純平均は $(5/10+9/90)/2=(1/2+1/10)/2=3/10$。全体では悪い方向は14、全方向は100なので割合は $14/100=7/50$。よい方向は86。仮定した基底について[良い方向による切断余長の上界](../RHP13/index.md#prop-rhp13-truncated-loss) を $n=86,d=100$ として適用すれば

$$
\operatorname{length}\le172\min(D,m)+28m.
$$

特に $m\ge D$ なら $172D+28m$。この格子の基底の存在は割合の計算からは従わず、LP の検出を通じて別途示す必要がある。
<!-- solution-end -->

### Level C

<a id="ex-rhp14-c1"></a>

#### C1. 結合形式から窓平均へ

$p=5$、$r=1$、$o=n=2$、$F=w^2u^2$ とする。一変数群ずつの結合作用素 $\Phi_z$ について次を求めよ。

1. $m_0,m_1,m_2$ と $G(z)=\binom{A_z}2\langle\Phi_zF,F\rangle$ を求める。
2. $G(z)$ の因数分解を求め、$z=0,1,2,3,4$ において深さ $D=0$ の悪い方向数の平均の上界を窓定理から得る。
3. 元の形式 $\Psi_z=\langle\Phi_z\cdot,\cdot\rangle$ の格子 $\mathbb Z_5 F$ で実際の悪い方向を求め、上界と比較する。

- Level: C
- ID: RHP14-C1

<!-- solution-start -->
**詳細解答。** $A_z=o+n+r+z-1=4+z,J=2$。$\mathsf F F=4wu$、$\mathsf F^2 F=4$。従って $\mathsf E\mathsf F F=4F$、$\mathsf E^2\mathsf F^2 F=4F$。[階乗重み付きFock形式](#def-rhp14-fock) により $\langle F,F\rangle=2!2!=4$ であり、[結合形式のGram多項式](#prop-rhp14-tie-gram) の係数は

$$
m_0=4,\qquad m_1=16/2=8,\qquad m_2=16/4=4.
$$

従って

$$
G(z)=4\binom{z+4}2-8(z+3)+4
$$

$$
=2(z+4)(z+3)-8(z+3)+4
=2(z+1)(z+2).
$$

二項式基底では $G(z)=4\binom z2+8z+4$ なので係数は整数である。行列式は一行一列なので $m=2$、最高次係数は2、$v_5(2)=0$。[重みの窓におけるSmith指数の平均上界](#thm-rhp14-window) に $n=1,\Delta=2,h=1,W=5,E=1,\Lambda=2/(5-1)=1/2$ を代入すると右辺は $2/5+1/2=9/10$。$G(z)$ の値は $4,12,24,40,60$。$z=3,4$ の2点だけ付値が1なので、この行列の悪い指数の平均は $2/5$ である。

元の形式の評価は $G(z)/\binom{z+4}2$ である。分母の値と、元の評価の付値は、窓の順番に並べるとそれぞれ

$$
(6,10,15,21,28),\qquad (0,-1,-1,1,1)
$$

となる。

階数1では付値が0以下であれば整数倍して1に揃えられる。実際評価 $a$ が非零で $v(a)\le0$ なら $a^{-1}\in\mathbb Z_5$ で、$x=F,y=a^{-1}F$ がテストになる。逆に付値が正なら整数係数の掛け算で0まで下げることはできない。

よって元の形式の悪い方向の平均も $2/5$ で、[Smith指数による悪い方向数の上界](#lem-rhp14-smith-bad) および窓の上界と整合する。分母の消去で指数が増える場合はこの上界は真に片側であり、一般には等号を保証しない。
<!-- solution-end -->

## 7. 次講へ

本講では入力の階数、評価の深さ、悪い方向の割合の三つを分けた。次講では、これらを用いて複数の格子・軌道での Hecke 損失を余長へ変換する。

### 参考文献

- J. Adriazola, *The Alpöge proof of the Riemann hypothesis*, [2026-11-24 固定版 §12 TeX](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec12_loss.tex)。特に r2:engines, w1:lem:nakayama, w1:lem:digits, w1:lem:deficit, w1:prop:digitsplit, w1:lem:divpow, w1:thm:B7, w1:thm:window, w1:prop:tie, w1:thm:level および残存ステップ。
- R. M. Asherova, Yu. F. Smirnov, V. N. Tolstoy, Projection operators for simple Lie groups, Theoretical and Mathematical Physics 8 (1971), 813–825. 極値射影子の公式はこの定理を入力として用いる。
