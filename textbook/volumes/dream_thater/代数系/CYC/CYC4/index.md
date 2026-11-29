# CYC4 局所化完全列とホモトピー不変性の主張・計算

閉部分を取り除くと、どのサイクルの類が消えるのでしょうか。前講の [固有pushforward](../CYC3/index.md#def-cyc3-push) と [平坦pullback](../CYC3/index.md#def-cyc3-pull) を、閉部分の包含と開部分への制限に適用します。次にアフィン空間 $\mathbb A^r_k=\operatorname{Spec}k[t_1,\ldots,t_r]$ を掛ける操作がChow群に何をするかを調べ、射影空間の群を計算します。

直接前提：[CYC3](../CYC3/index.md)。

以下、空間は体 $k$ 上有限型の分離スキームとし、負の次元のサイクル群・Chow群は零とします。整部分スキームの閉包には被約構造を入れます。

$Z_d(X)$ は [サイクル群](../CYC1/index.md#def-cyc1-cycle)、$CH_d(X)$ は [有理同値で割ったChow群](../CYC1/index.md#def-cyc1-rational-equivalence) です。

$[V]$ はサイクルまたはそのChow類を表し、区別が必要な箇所ではサイクル $\alpha$ のChow類を $\bar\alpha=\overline{\alpha}$ と書きます。部分スキームの記号に付けた上線 $\bar T$ は被約閉包を意味し、サイクルの類とは区別します。$k(V)$ は整スキーム $V$ の [関数体](../CYC1/index.md#def-cyc1-rational-function) です。

## 1. 閉部分と開部分に分ける

閉部分スキーム $i:Z\hookrightarrow X$ と、その台の補開部分 $j:U\hookrightarrow X$ を取ります。閉埋込みは [固有射](../CYC3/index.md#def-cyc3-proper) で、整閉部分スキームの関数体を変えないので [固有pushforwardの定義](../CYC3/index.md#def-cyc3-push) から $i_*[V]=[V]$（右辺は $X$ のサイクル）です。開埋込みはアフィン局所で局所化により記述されるため [平坦射](../../AG/AG3-12/index.md#def-ag3-12-flat-morphism) で、空でないファイバーは剰余体のスペクトルです。相対次元は0です。

したがって [平坦pullbackの定義](../CYC3/index.md#def-cyc3-pull) から、整閉部分スキーム $V\subset X$ に対して

$$
j^*[V]=
\begin{cases}
[V\cap U]&V\cap U\ne\varnothing,\\
0&V\subset |Z|.
\end{cases}
$$

空でない開部分 $V\cap U$ は整で、$V$ と同じ関数体を持ち、生成点での長さは1です。次元は [次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg) により保たれます。

逆に $U$ の整閉部分スキーム $T$ の $X$ における被約閉包を $\bar T$ とすると、$\bar T$ は整であり、$\bar T\cap U=T$ です。$T$ が $\bar T$ の稠密開部分なので、関数体と次元は一致します。

ここで群の列がある群で完全であるとは、直前の写像の像と直後の写像の核が一致することです。像 $\operatorname{im}(f)$ は写像 $f$ が到達する元の全体、核 $\ker(f)$ は零に写る元の全体です。先頭に零群がある場合、その次の写像は単射、末尾に零群がある場合、直前の写像は全射です。三つの群を零群で挟んだ完全列を短完全列と呼びます。

<a id="thm-cyc4-cycle-localization"></a>

<!-- formal-statement-start -->
> **定理（サイクル群の局所化短完全列）**
> 有限型分離 $k$-スキーム $X$ の閉部分スキーム $i:Z\hookrightarrow X$ と補開部分 $j:U\hookrightarrow X$ に対し、任意の整数 $d$ について次は完全である。

$$
0\longrightarrow Z_d(Z)\xrightarrow{i_*}Z_d(X)
\xrightarrow{j^*} Z_d(U)\longrightarrow 0.
$$
<!-- formal-statement-end -->

### 証明の見取り図

サイクル群の基底を、閉部分に含まれるものと、開部分に残るものに分割します。後者と開部分の基底は閉包によって一対一に対応します。

<!-- proof-start -->
### 証明

[代数的サイクルとサイクル群](../CYC1/index.md#def-cyc1-cycle) により $Z_d(X)$ は $d$ 次元整閉部分スキームを基底とする自由アーベル群です。$Z$ の整閉部分スキームは台が $|Z|$ に含まれる $X$ の整閉部分スキームと一致します。実際、その被約座標環への写像は $Z$ の定義イデアルを零に送るため $Z$ を経由します。

$i_*$ はその基底を $X$ の同じ基底へ送るため単射です。$j^*$ はその基底を零へ送るので $j^*i_*=0$ です。一方、残りの基底は上の閉包対応によって $Z_d(U)$ の基底へ一対一に移ります。したがって $j^*$ は全射です。

$\alpha=\sum_V n_V[V]$ が $j^*\alpha=0$ を満たすとします。$U$ に残る基底の間に重複はないため、それらの係数はすべて零です。残りの項は $Z$ 上のサイクル $\beta$ と見なせて $\alpha=i_*\beta$ です。これで核と像の一致が示せました。
<!-- proof-end -->

例えば $X=\mathbb A^2_k$、$Z=V(x)$ とします。$Z$ の座標環は $k[y]$、直線 $L=V(y)$ の座標環は $k[x]$ です。$U$ では $x$ が可逆なので $Z$ は消え、$L$ は座標環 $k[x,x^{-1}]$ の整曲線として残ります。従って $2[Z]-3[L]$ の制限は $-3[L\cap U]$ です。

## 2. 有理同値を割ってもどこまで完全か

Chow群では異なる基底が同じ類になるため、先ほどの単射性まで残るとは限りません。そこで開部分で成立する有理同値を、閉包上の関数へ持ち上げます。

<a id="thm-cyc4-localization"></a>

<!-- formal-statement-start -->
> **定理（Chow群の局所化完全列）**
> 有限型分離 $k$-スキーム $X$ の閉部分スキーム $i:Z\hookrightarrow X$ と補開部分 $j:U\hookrightarrow X$ に対し、任意の整数 $d$ について次は完全である。

$$
CH_d(Z)\xrightarrow{i_*}CH_d(X)
\xrightarrow{j^*}CH_d(U)\longrightarrow0.
$$

> 特に右辺は中央の群を $\operatorname{im}(i_*)$ で割った商群と同型である。
<!-- formal-statement-end -->

### 証明の見取り図

開部分で零になる類の代表を選びます。その制限を因子の和として書き、各因子を閉包へ持ち上げます。持ち上げた因子を引くと、残りは閉部分だけに載ります。

<!-- proof-start -->
### 証明

$d<0$ の場合は三群とも零なので完全です。以下 $d\ge0$ とします。[固有pushforwardと有理同値](../CYC3/index.md#thm-cyc3-push-rational) と [平坦pullbackと有理同値](../CYC3/index.md#thm-cyc3-pull-rational) により両写像はChow群へ降ります。[サイクル群の局所化短完全列](#thm-cyc4-cycle-localization) により合成は零です。また開部分の任意のサイクルが持ち上がるため、Chow類も持ち上がります。

次に $\bar\alpha\in CH_d(X)$ が $j^*\bar\alpha=0$ を満たすとします。[有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence) に戻ると、代表 $\alpha\in Z_d(X)$ の制限は

$$
j^*\alpha=\sum_{\nu=1}^{m}
\operatorname{div}_{W_\nu}(f_\nu)
$$

と書けます。$W_\nu$ は $U$ 内の $(d+1)$ 次元整閉部分スキーム、$f_\nu\in k(W_\nu)^\times$ です。整数係数は [因子の加法性](../CYC1/index.md#prop-cyc1-divisor-finite) によって関数の冪へ吸収しました。例えば $a\operatorname{div}_W(f)=\operatorname{div}_W(f^a)$ で、負の整数 $a$ に対しても $f\ne0$ なので成立します。

$X$ における被約閉包 $\bar W_\nu$ は整で、$W_\nu$ と同じ次元・関数体を持ちます。従って $f_\nu$ を閉包上の有理関数として使えます。$W_\nu$ に含まれる余次元1の生成点では、開部分への移行で局所環は変わりません。[長さによる位数](../CYC1/index.md#def-cyc1-length-order) の分子・分母の商の長さはそれぞれ同じです。閉部分に載る項だけが制限で消えるので

$$
j^*\operatorname{div}_{\bar W_\nu}(f_\nu)
=\operatorname{div}_{W_\nu}(f_\nu).
$$

そこで $X$ 上で

$$
\alpha'=\alpha-
\sum_{\nu=1}^{m}\operatorname{div}_{\bar W_\nu}(f_\nu)
$$

と置くと、$j^*\alpha'=0$ であり、引いた項は有理同値の関係なので $\bar\alpha'=\bar\alpha$ です。[サイクル群の局所化短完全列](#thm-cyc4-cycle-localization) から $\alpha'=i_*\beta$ を満たす $\beta\in Z_d(Z)$ が存在します。従って

$$
\bar\alpha=i_*\bar\beta\in\operatorname{im}(i_*).
$$

逆包含は合成が零であることから従います。最後に、商群の元 $\gamma+\operatorname{im}(i_*)$ を $j^*\gamma$ に送ります。同じ剰余類の代表の差は $\operatorname{im}(i_*)=\ker(j^*)$ に属するので像は等しく、逆に像が等しければ代表の差がこの核に属するので同じ剰余類です。$j^*$ は全射なので、この写像は全単射な群準同型です。
<!-- proof-end -->

左端に零を付けられない例を見ます。$Z=\{0\}\subset X=\mathbb A^1_{\mathbb C}$ では $CH_0(Z)=\mathbb Z[0]$ です。ところが $X$ 上で $\operatorname{div}(t)=[0]$ なので $i_*[0]=0$ です。非零の元が消えました。これは閉埋込みが単射でないからではなく、外側の曲線上に新しい有理同値の関係があるからです。

対照的に $Z=\{\infty\}\subset X=\mathbb P^1_{\mathbb C}$ では [射影直線の零次元Chow群の計算](../CYC1/index.md#thm-cyc1-line-chow) により $i_*$ は同型です。同じ補開部分 $\mathbb A^1$ を持つ場合でも、閉部分からの写像の情報は重要です。

## 3. アフィン方向を付け加える

射影 $p:X\times\mathbb A^r_k\to X$ では、整部分スキーム $V$ の逆像は $V\times\mathbb A^r$ です。アフィン局所の環が $A[t_1,\ldots,t_r]$ なので $A$ 上自由であり、ファイバーは剰余体上の $r$ 変数多項式環です。従って平坦で相対次元 $r$ です。

一般にはこの積を [スキームの貼り合わせ](../../AG/AG3-04/index.md#thm-ag3-04-gluing) によって開集合ごとに組み合わせます。基底とは射 $p$ の行き先のスキーム $X$ のことで、ファイバー座標とは $X$ の点を固定したときに残る $r$ 個のアフィン座標です。各積表示を局所自明化と呼びます。

二つの局所自明化の重なりで基底の点を変えず、ファイバー座標の列ベクトル $u$ を $u'=M u$ に変えることを要求します。行列 $M$ の成分は重なりの正則関数で、逆行列もそこで正則関数を成分に持つことを可逆性の条件とします。これは各点で線形なだけでなく、逆変換もスキームの射になるための条件です。

<a id="def-cyc4-algebraic-vector-bundle"></a>

<!-- formal-statement-start -->
> **定義（代数的ベクトル束）**
> スキーム $X$ 上の階数 $r\ge0$ の代数的ベクトル束とは、射 $p:E\to X$ と開被覆 $X=\bigcup_i U_i$ 上の $X$ と両立する同型
$$
p^{-1}(U_i)\simeq U_i\times\mathbb A^r_k
$$
> を持ち、重なり $U_i\cap U_j$ 上の同型の間の座標変換がファイバー座標について線形で、可逆な $r$ 次行列（成分はその開部分上の正則関数）によって表されるものをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc4-algebraic-vector-bundle -->
**定義の確認**。$X=\mathbb P^1_k$ の座標 $[x_0:x_1]$ と、$E=\mathbb P^2_k\setminus\{[0:0:1]\}$ の座標 $[x_0:x_1:y]$ を取ります。射 $p([x_0:x_1:y])=[x_0:x_1]$ は除いた点以外で定義されます。

基底の $x_0\ne0$ 上では $t=x_1/x_0$ と $u=y/x_0$ が自由な座標で、逆写像は $(t,u)\mapsto[1:t:u]$ です。

$x_1\ne0$ 上では $s=x_0/x_1$ と $v=y/x_1$ が自由で、逆写像は $(s,v)\mapsto[s:1:v]$ です。どちらも基底への射影と両立します。二つの開集合は基底全体を覆います。重なりでは $t$ が可逆で、座標変換は

$$
s=\frac1t,\qquad v=\frac{y}{x_1}
=\frac{x_0}{x_1}\frac{y}{x_0}=\frac{u}{t}.
$$

逆変換は $t=1/s$、$u=v/s$ です。$t$ を固定するとファイバー座標 $u$ に作用する行列は $1\times1$ 行列 $(1/t)$ であり、逆行列 $(t)$ も重なり上の正則関数です。

基底チャートの座標変換 $s=1/t$ はファイバーの線形性を判定する対象ではありません。局所自明化・基底との両立・線形かつ可逆な変換の全条件を満たすので階数1の代数的ベクトル束です。
<!-- definition-example-end -->

以下、本講では[代数的ベクトル束](#def-cyc4-algebraic-vector-bundle)だけを扱います。射影は各開部分で上の多項式環の計算に帰着し、平坦で相対次元 $r$ です。

<a id="thm-cyc4-homotopy"></a>

<!-- formal-statement-start -->
> **定理（Chow群のホモトピー不変性）**
> 有限型分離 $k$-スキーム $X$ 上の階数 $r$ のベクトル束 $p:E\to X$ に対し、任意の整数 $d$ で平坦pullback

$$
p^*:CH_d(X)\xrightarrow{\ \simeq\ }CH_{d+r}(E)
$$

> は同型である。
<!-- formal-statement-end -->

この一般定理は外部入力として使います（[Stacks Project, Lemma 42.36.3, Tag 02TY](https://stacks.math.columbia.edu/tag/02TY)）。有限型 $k$-スキームの場合、同文献の次元関数は点の剰余体の $k$ 上の超越次数と取れば、本講の次元添字と一致します。

同型の意味は、アフィン方向に次元が $r$ 増えても、有理同値で割った情報の量は変わらないことです。ここでは一般の単射性を無理に局所化完全列から導かず、次のように必要な証明入力を切り分けます。

### 3.1 自明な一次元の束での全射性

$E=X\times\mathbb A^1$ の $(d+1)$ 次元整閉部分スキーム $W$ を取り、その基底への像の被約閉包を $V$ とします。$W$ の生成点での関数体は $k(V)$ 上高々1個の元 $t$ で生成されます。

$k(W)=k(V)(t)$ となるので、[次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg) から

$$
\dim W-\dim V
=\operatorname{trdeg}_{k(V)}k(W)\in\{0,1\}.
$$

$\dim V=d$ なら生成点上のファイバーはアフィン直線全体です。$W\subset V\times\mathbb A^1$ は同次元の整閉部分スキームなので等しく、$[W]=p^*[V]$ です。

$\dim V=d+1$ なら生成点上で $W$ は閉点であり、$K=k(V)$ とするとそのイデアルは $K[t]$ の既約モニック多項式 $F(t)$ で生成されます。$F$ を $V\times\mathbb A^1$ 上の非零有理関数として考えます。生成点ファイバーでは $K[t]_{(F)}$ の極大イデアルを $F$ が生成し、商は体なので長さ1です。他の閉点では $F$ は単元です。従って [長さによる位数](../CYC1/index.md#def-cyc1-length-order) による因子は

$$
\operatorname{div}_{V\times\mathbb A^1}(F)
=[W]+\sum_\mu a_\mu[D_\mu]
$$

となり、残りの成分 $D_\mu$ は $V$ の真の閉部分へ写ります。各 $D_\mu$ の次元は $d+1$、相対次元は高々1なので、その像の閉包 $B_\mu$ の次元はちょうど $d$ です。従って先の同次元の議論から $D_\mu=B_\mu\times\mathbb A^1$ です。

この因子は $X\times\mathbb A^1$ 上でも有理同値で零なので

$$
[W]=-\sum_\mu a_\mu p^*[B_\mu].
$$

以上で全ての生成元が引き戻しの像に入ります。$d=-1$ の場合も、支配的な零次元成分の因子には垂直成分が存在せず同じ議論で零になります。$d<-1$ は両群が零です。

### 3.2 一般の同型に必要なもの

一般の束の全射性は自明化できる稠密開部分とその補閉部分に分け、[局所化完全列](#thm-cyc4-localization) と次元に関する帰納法を使う方法があります（[Stacks Project, Lemma 42.32.1](https://stacks.math.columbia.edu/tag/02TT)）。

単射性については、束 $E$ をファイバーごとに $\mathbb P^r$ でコンパクト化した射影束 $P$ に入れ、無限遠の射影束 $D$ を取り除く方法があります。

射影束とは局所的に $U\times\mathbb P^r$ となる空間です。$E$ は $P$ の補開部分、$D$ は階数 $r$ の元の束から作る $\mathbb P^{r-1}$ の束です（$r=0$ は恒等写像）。

$\alpha\in CH_d(X)$ が $p^*\alpha=0$ を満たすとします。$P$ の射影を $\pi:P\to X$ とすると $E$ への制限は $p$ なので、[局所化完全列](#thm-cyc4-localization) により $\pi^*\alpha$ は $D$ に載る類の押し出しになります。

射影束公式は $P$ のChow群を基底上のChow群の直和として記述します。無限遠から押し出した項は全て超平面類の正の冪を含みますが、$\alpha$ の引き戻しは零次の項です。各成分の一意性から $\alpha=0$ となります。これが引用した Lemma 42.36.3 の単射性の論証です。

この最後の議論には、超平面類による交叉演算、その押し出しとの整合、射影束公式の直和分解が必要です。これらを本講で証明したとはしません。後の交叉演算と射影束公式の講で学びます。左端の単射が保証されない局所化列だけから単射性を主張することはできません。

## 4. アフィン空間と射影空間

<a id="cor-cyc4-affine-chow"></a>

<!-- formal-statement-start -->
> **系（アフィン空間のChow群）**
> 任意の体 $k$、整数 $n\ge0$、整数 $m$ について

$$
CH_m(\mathbb A^n_k)=
\begin{cases}
\mathbb Z[\mathbb A^n_k]&m=n,\\
0&m\ne n.
\end{cases}
$$
<!-- formal-statement-end -->

### 証明の見取り図

基底が一点のベクトル束として引き戻し、次元添字を $n$ だけずらします。

<!-- proof-start -->
### 証明

$\operatorname{Spec}k$ には次元0の整閉部分スキームが自身一つだけあり、次元1の整閉部分スキームはありません。従って [有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence) により $CH_0(\operatorname{Spec}k)=\mathbb Z$ で、その他の次元の群は零です。

階数 $n$ の自明束に [ホモトピー不変性](#thm-cyc4-homotopy) を $d=m-n$ として適用すると

$$
CH_m(\mathbb A^n_k)\simeq CH_{m-n}(\operatorname{Spec}k).
$$

生成元である基底の一点の引き戻しは、被約整スキーム $\mathbb A^n$ 全体のサイクルであり、係数は1です。
<!-- proof-end -->

射影空間では無限遠の超平面が残ります。次の計算では $k$ を任意の体としてよいです。

<a id="thm-cyc4-projective-chow"></a>

<!-- formal-statement-start -->
> **定理（射影空間のChow群）**
> 任意の体 $k$、整数 $n\ge0$ に対し

$$
CH_m(\mathbb P^n_k)=
\begin{cases}
\mathbb Z[\mathbb P^m_k]&0\le m\le n,\\
0&\text{その他}.
\end{cases}
$$

> ここで $\mathbb P^m_k$ は座標線形部分空間である。
<!-- formal-statement-end -->

### 証明の見取り図

超平面を一つずつ除くと、低次元の類は全て無限遠から来ることが分かります。生成元が無限位数であることは別に示します。次元 $m-1$ の座標部分空間を除いた開部分を、射影空間上の階数 $m$ のベクトル束として利用します。

<!-- proof-start -->
### 証明

$m$ が範囲外ならサイクル群自身が零です。$n=0$ は一点の計算です。$n>0$ では $H=\{X_n=0\}\simeq\mathbb P^{n-1}$、補開部分は $X_i/X_n$（$0\le i<n$）を座標とする $\mathbb A^n$ です。

[局所化完全列](#thm-cyc4-localization) と [アフィン空間のChow群](#cor-cyc4-affine-chow) より $m<n$ なら

$$
CH_m(\mathbb P^{n-1})\longrightarrow
CH_m(\mathbb P^n)\longrightarrow0.
$$

したがって $n$ に関する帰納法から $CH_m(\mathbb P^n)$ は座標 $\mathbb P^m$ の類で生成されます。$m=n$ では $CH_n(H)=0$ なので制限写像は同型で、全空間の類が無限巡回群の生成元です。

残りは $0\le m<n$ で生成元にねじれがないことです。まず $m=0$ は [零次元サイクルの次数](../CYC3/index.md#def-cyc3-degree) を使います。座標点は $k$ 有理点で次数1です。[固有pushforwardと有理同値](../CYC3/index.md#thm-cyc3-push-rational) によって次数はChow群上の準同型となるので、$a[\mathbb P^0]=0$ なら $a=0$ です。この議論は全ての $n$ に適用でき、$CH_0(\mathbb P^n)\simeq\mathbb Z$ が確定します。

$1\le m<n$ では $\mathbb P^n$ の座標を

$$
[x_0:\cdots:x_{n-m}:y_1:\cdots:y_m]
$$

と分けます。$Z=V(x_0,\ldots,x_{n-m})\simeq\mathbb P^{m-1}$ を除いた開部分 $U$ から

$$
p:U\to\mathbb P^{n-m},\qquad
[x:y]\mapsto[x]
$$

を考えます。$x_i\ne0$ の基底チャートでは $y_j/x_i$ が自由な $m$ 個のアフィン座標です。別のチャート $x_\ell\ne0$ への移行では

$$
\frac{y_j}{x_\ell}
=\frac{x_i}{x_\ell}\frac{y_j}{x_i}.
$$

ファイバー座標の列ベクトル全体には $(x_i/x_\ell)I_m$ が作用します。$I_m$ は $m$ 次単位行列で、逆変換の行列は $(x_\ell/x_i)I_m$ です。両係数は重なりで正則です。各基底チャート上の積表示は、$x_i=1$ として座標を戻す逆写像を持つので、[代数的ベクトル束の定義](#def-cyc4-algebraic-vector-bundle) の全条件を満たす階数 $m$ の束です。

座標線形部分空間 $L=\{x_1=\cdots=x_{n-m}=0\}$ は $\mathbb P^m$ です。基底の点 $Q=[1:0:\cdots:0]$ に対して $L\cap U=p^{-1}(Q)\simeq\mathbb A^m$ となります。この空間は被約整で生成点の長さは1なので

$$
j^*[L]=[p^{-1}(Q)]=p^*[Q].
$$

ここで $L$ の座標は通常の先頭 $m+1$ 個の座標と一致しない場合があります。座標を並べ替える射影空間の自己同型は、[固有pushforwardの合成](../CYC3/index.md#prop-cyc3-push-compose) を自己同型とその逆に適用するとChow群の自己同型を誘導するため、$[L]$ も生成元です。

もし $a[L]=0$ なら、制限によって $a p^*[Q]=0$ となります。[ホモトピー不変性](#thm-cyc4-homotopy) の $d=0,r=m$ の場合から $a[Q]=0$ です。上で示した次数による同型から $a=0$ です。従って生成元は無限位数であり、結論を得ます。
<!-- proof-end -->

例えば $\mathbb P^2$ の群は次元2,1,0のそれぞれで $\mathbb Z$、$\mathbb A^2$ では次元2だけが $\mathbb Z$ です。直線の類を開部分に制限しても零になり得ますが、元の射影空間では非零です。

## 5. 演習

### A1. 開部分への制限

$X=\mathbb A^2_k$、$Z=V(x)$、$U=X\setminus Z$ とする。$D=V(x-1)$、$L=V(y)$ に対して $j^*(2[Z]-[D]+3[L])$ をサイクル群で求めよ。

- Level: A
- ID: CYC4-A1

<!-- solution-start -->
### 詳細解答

$U$ の座標環は $k[x,x^{-1},y]$ です。$Z$ のイデアル $(x)$ はここで単位イデアルになるので逆像は空です。$D$ の逆像の環は $x=1$ を代入して $k[y]$、$L$ の逆像は $k[x,x^{-1}]$ です。両方とも整域なので生成点での長さは1です。[平坦pullbackの定義](../CYC3/index.md#def-cyc3-pull) から

$$
j^*(2[Z]-[D]+3[L])=-[D\cap U]+3[L\cap U].
$$

<!-- solution-end -->

### A2. 次元添字を動かす

$X$ 上の階数3のベクトル束 $p:E\to X$ を考える。$CH_2(X)\simeq\mathbb Z^2$、$CH_0(X)\simeq\mathbb Z$ のとき $CH_5(E)$、$CH_3(E)$、$CH_2(E)$ を求めよ。

- Level: A
- ID: CYC4-A2

<!-- solution-start -->
### 詳細解答

[ホモトピー不変性](#thm-cyc4-homotopy) において $r=3$、$d=5-3,3-3,2-3$ と選びます。

$$
CH_5(E)\simeq CH_2(X)\simeq\mathbb Z^2,\qquad
CH_3(E)\simeq CH_0(X)\simeq\mathbb Z.
$$

$CH_2(E)\simeq CH_{-1}(X)=0$ です。引き戻しは次元を増やすので、逆向きに群を求めるときは3を引きます。
<!-- solution-end -->

### A3. アフィン空間の部分空間

$X=\mathbb A^3_k$ の平面 $H=V(z)$ の類と全空間の類をそれぞれの次元のChow群で求めよ。平面の類が零であることを因子でも確認せよ。

- Level: A
- ID: CYC4-A3

<!-- solution-start -->
### 詳細解答

[アフィン空間のChow群](#cor-cyc4-affine-chow) に $n=3$ を代入すると $CH_2(X)=0$、$CH_3(X)=\mathbb Z[X]$ です。従って $[H]=0$、$[X]$ は生成元です。

$H$ の生成点では局所環は $k[x,y,z]_{(z)}$ で、$z$ で割った商は $k(x,y)$ という体です。従って [長さによる位数](../CYC1/index.md#def-cyc1-length-order) は1です。他の余次元1の点では $z$ は単元（$(z)$ を真に含む素イデアルは高さ2以上）なので位数は零です。よって $\operatorname{div}_X(z)=[H]$ であり、因子によっても零と確認できます。
<!-- solution-end -->

### A4. 射影空間から超平面を除く

$X=\mathbb P^3_k$、$H=\mathbb P^2_k$ を座標超平面、$U=X\setminus H$ とする。$m=1,3$ のそれぞれについて局所化列の三つの群と写像を求めよ。

- Level: A
- ID: CYC4-A4

<!-- solution-start -->
### 詳細解答

$U\simeq\mathbb A^3$ です。[射影空間のChow群](#thm-cyc4-projective-chow) と [アフィン空間のChow群](#cor-cyc4-affine-chow) に $m=1$ を代入すると、三群は $\mathbb Z,\mathbb Z,0$ です。第一写像は $H$ 内の座標直線を同じ座標直線へ送るので、両方の生成元に対して1を1へ送ります。第二写像は零です。

$m=3$ では $H$ の次元が2なので左は零、中央と右は全空間の類で生成される $\mathbb Z$ です。制限は $[X]\mapsto[U]$ なので恒等写像に対応します。
<!-- solution-end -->

### B1. 開部分の因子を閉包へ持ち上げる

$X=\mathbb A^2_{\mathbb C}$、$Z=V(x)$ とし、$U=X\setminus Z$ の曲線 $W=V(xy-1)$ 上で関数 $f=x-2$ の因子を求めよ。閉包上の因子との関係も求めよ。

- Level: B
- ID: CYC4-B1

<!-- solution-start -->
### 詳細解答

$W$ の座標環は $xy=1$ により $\mathbb C[x,x^{-1}]$ です。点 $P=(2,1/2)$ では $x-2$ が極大イデアルの生成元で、商は $\mathbb C$ なので [長さによる位数](../CYC1/index.md#def-cyc1-length-order) は1です。その他の点では単元です。従って $\operatorname{div}_W(f)=[P]$ です。

$X$ 内の閉集合 $V(xy-1)$ 自体が整であり、$x=0$ との共通部分は空です。従って $\bar W=W$ で、閉包上の因子も $[P]$ です。制限してもこの点は消えません。これは閉部分に新しい項が出ない場合の持ち上げです。対照的に $U$ の直線 $y=0$ 上の $x$ は単元で因子が零ですが、閉包 $V(y)\simeq\mathbb A^1$ 上の $x$ の因子は原点です。この原点は $Z$ に載るため制限で消えます。
<!-- solution-end -->

### B2. 自明束の垂直項

$X=\mathbb A^1_k$ とし、$p:\mathbb A^2_k\to X$ は $x$ 座標への射影とする。$W=V(x t-1)$ を考え、生成点ファイバーでの多項式 $F=t-1/x$ を用いて、$\operatorname{div}_{\mathbb A^2}(F)$ と $[W]$ の引き戻しによる表現を求めよ。

- Level: B
- ID: CYC4-B2

<!-- solution-start -->
### 詳細解答

関数体 $k(x)$ 上で $F$ はモニック一次式です。全空間では $F=(xt-1)/x$ と書けます。$W$ の環は $k[x,x^{-1}]$ なので整で、$xt-1$ はその生成点で局所環の極大イデアルを生成します。分母 $x$ は単元なので位数1です。

$D=V(x)$ の生成点では $xt-1$ が単元で、$x$ が局所パラメータなので位数 $-1$ です。他の余次元1の点では両者とも単元です。[長さによる位数](../CYC1/index.md#def-cyc1-length-order) から

$$
\operatorname{div}_{\mathbb A^2}(F)=[W]-[D].
$$

[有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence) により $[W]=[D]$ がChow群で成立します。$D$ は基底の原点の被約逆像なので [平坦pullbackの定義](../CYC3/index.md#def-cyc3-pull) から $[D]=p^*[0]$ です。基底の原点の類は $\operatorname{div}_{\mathbb A^1}(x)=[0]$ により零なので、$[W]$ も零です。
<!-- solution-end -->

### B3. 左端が単射でない例

$X=\mathbb P^1_{\mathbb C}$、$Z=\{0,\infty\}$（被約構造）、$U=X\setminus Z$ とする。次元0の局所化列の左端の写像の核を求め、$CH_0(U)$ を計算せよ。

- Level: B
- ID: CYC4-B3

<!-- solution-start -->
### 詳細解答

$Z$ は二つの点で一次元成分を持たないので $CH_0(Z)=\mathbb Z[0]\oplus\mathbb Z[\infty]$ です。[射影直線の零次元Chow群](../CYC1/index.md#thm-cyc1-line-chow) により中央の群は $\mathbb Z$ で、両点とも次数1の同じ生成元です。従って $i_*$ は $(a,b)\mapsto a+b$ に対応します。

核の条件は $a+b=0$、すなわち $(a,b)=a(1,-1)$ です。非零の生成元 $(1,-1)$ が消えるのは $\operatorname{div}_{X}(t)=[0]-[\infty]$ によります。

$i_*$ は全射なので [局所化完全列](#thm-cyc4-localization) から $CH_0(U)=0$ です。実際、$U$ の各閉点 $a\ne0$ は関数 $t-a$ の因子として表せます。
<!-- solution-end -->

### C1. 射影空間の直線の類を開部分で検出する

$X=\mathbb P^3_k$ の座標を $[x_0:x_1:x_2:y]$ とし、点 $Z=[0:0:0:1]$ を除いた $U$ を考える。

1. $p:U\to\mathbb P^2$、$[x_0:x_1:x_2:y]\mapsto[x_0:x_1:x_2]$ が階数1のベクトル束であることを示せ。
2. $L=V(x_1,x_2)$ とし、$j^*[L]$ を $p^*$ で表せ。
3. $CH_1(X)$ を計算し、$3[L]$ が零でないことを示せ。超平面を除く場合の制限との違いも述べよ。

- Level: C
- ID: CYC4-C1

<!-- solution-start -->
### 詳細解答

(1) $U$ では少なくとも一つの $x_i$ が非零なので $p$ は定義されます。$x_i\ne0$ の基底チャート上では残りの二つの比 $x_j/x_i$ が基底座標、$u_i=y/x_i$ が自由なファイバー座標です。逆写像は $x_i=1$ としてこれらの値を射影座標に戻す操作です。

チャート間では次の互いに逆な変換が成り立ちます。

$$
u_\ell=\frac{x_i}{x_\ell}u_i,\qquad
u_i=\frac{x_\ell}{x_i}u_\ell.
$$

両係数は重なりで正則で、基底座標を固定すると互いに逆な線形変換です。各チャートは基底を覆い、逆写像と射影が両立するため [代数的ベクトル束の定義](#def-cyc4-algebraic-vector-bundle) により階数1の束です。

(2) $Q=[1:0:0]$ と置きます。$p^{-1}(Q)$ は $x_1=x_2=0$、$x_0\ne0$ で記述され、$y/x_0$ が自由なアフィン直線です。よって $L\cap U=p^{-1}(Q)$ です。

座標環は $k[y/x_0]$ という整域で、生成点の局所環はその分数体（長さ1）です。

[平坦pullbackの定義](../CYC3/index.md#def-cyc3-pull) を開埋込み $j$（相対次元0）と束の射影 $p$（相対次元1）の両方に適用すると次の等式になります。

$$
j^*[L]=p^*[Q].
$$

(3) $CH_1(Z)=0$ です。[局所化完全列](#thm-cyc4-localization) から

$$
0\longrightarrow CH_1(X)
\xrightarrow{j^*}CH_1(U)\longrightarrow0.
$$

[ホモトピー不変性](#thm-cyc4-homotopy) を $d=0,r=1$ で適用し、[射影空間のChow群](#thm-cyc4-projective-chow) の次元0の計算を使うと

$$
CH_1(U)\simeq CH_0(\mathbb P^2_k)\simeq\mathbb Z.
$$

(2) によって $[L]$ はその生成元に対応します。$3[L]$ は整数3に対応するので零ではありません。一方で超平面を除くと補開部分は $\mathbb A^3$ となり、[アフィン空間のChow群](#cor-cyc4-affine-chow) より $CH_1(\mathbb A^3)=0$ です。この場合は直線の類の制限が零になります。除く閉部分の次元により、局所化列の左側から来る類が変わります。
<!-- solution-end -->

## 6. 次講への接続

閉部分の類を押し出す操作と、開部分への制限を組み合わせると、Chow群の計算を小さな空間に帰着できます。さらにベクトル束の射影は次元をずらす同型を与えます。次はCartier因子を用いて、サイクルの次元を一つ下げる交叉演算を構成します。

参考：William Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, Chapter 1, §1.8（局所化）、Chapter 3, §3.3（ベクトル束）。一般のホモトピー不変性の引用元は上記 Stacks Project Lemma 42.36.3。局所化、一次元自明束の全射性、アフィン空間と射影空間の計算は本文で論証しました。
