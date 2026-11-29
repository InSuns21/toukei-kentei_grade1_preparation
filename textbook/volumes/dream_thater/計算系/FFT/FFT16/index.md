# FFT16 行列pencil・円分拡大と独立入力上の多項式評価

[整数カウントの補間](../FFT15/index.md#lem-fft15-integral-interpolation) によって、クエリの冪を表す変数の低次数多項式で、積の倍率を大多数の行について予測できました。しかし次数が小さくても単項式の数は多くなり得ます。一つずつ計算して加える代わりに、行列を同じ回数だけ繰り返し作用させて、多数の独立入力を同時に処理したいと思います。

例えば $p(x,y)=xy$ に対し、

$$
L=\begin{pmatrix}0&y\\x&0\end{pmatrix},
\qquad L^2=\begin{pmatrix}xy&0\\0&xy\end{pmatrix}
$$

となります。最初の二成分に無関係な入力を置いても、二段後にはそれぞれの入力に $xy$ が掛かります。複数の単項式の和についても、この形を実現するのが本講の目的です。

## 1. 行列を使ってクエリをまとめる

素数 $\ell$ と複素 [原始 $\ell$ 乗根](../FFT1/index.md#def-fft1-primitive-root) $\zeta$ を固定し、$R_\ell=\mathbb Z[1/\ell,\zeta]$ とします。[共通スペクトル座標を持つクエリ系](../FFT14/index.md#def-fft14-query-system) と同じ係数環を使います。可換 $R_\ell$ 代数 $A$ とは、単位元を保つ環準同型 $R_\ell\to A$ が指定された可換環です。係数の像も同じ記号で書きます。

有限非空添字集合 $E$ により添字付けられた配列を一行とし、$N=|E|$ と書きます。

[共通スペクトル座標を持つクエリ系](../FFT14/index.md#def-fft14-query-system) の設定を引き継ぎます。可逆な線形変換 $\mathcal S$ によって各 $Q_j$ が同時に対角表示され、周波数 $\nu$ における倍率が $q_j(\nu)=\zeta^{k_j(\nu)}$ であるとします。$W$ 行の入力を $X=(X_1,\ldots,X_W)$ とし、各 $X_i$ は $A^N$ の任意の元です。

各行にクエリを作用させ、それから行同士を固定係数で混ぜる一段の演算として扱います。行方向と配列方向の作用を分けて指定できる行列が必要です。原論文では、この一段を pencil stage と呼んでいます。$I_N$ は配列添字側の恒等行列です。

ここで行列のKronecker積を導入します。[テンソルのKronecker積](../../TSP/TSP5/index.md#def-tsp5-kronecker) では二つの基底番号を組にして係数を掛けました。本講の $\otimes$ は、その係数表示を可換環上の行列にも用いる記法です。$B$ が $W$ 次、$C$ が $N$ 次の正方行列なら、行・列をそれぞれ $(i,e),(r,f)$ と番号付けし、

$$
(B\otimes C)_{(i,e),(r,f)}=B_{ir}C_{ef}
$$

と定めます。従って $(i,r)$ ブロックは $B_{ir}C$ であり、全体は $WN$ 次です。体上のテンソルの定理を一般の環へ仮定なしに移すのではなく、この成分式を使います。

<a id="def-fft16-pencil"></a>

<!-- formal-statement-start -->
> **定義（クエリの行列pencil）**
>
> 単位元を持つ可換環 $A$、正整数 $N,m,W$、整数 $\ell\ge2$ をとり、$Q_1,\ldots,Q_m$ を $A$ 上の $N$ 次正方行列とする。
> 行係数行列 $A_0,A_{ja}$（$1\le j\le m,\ 1\le a<\ell$）を $A$ 上の $W$ 次正方行列とする。クエリの行列pencil は次の $WN$ 次正方行列である。

$$
M=A_0\otimes I_N+
\sum_{j=1}^m\sum_{a=1}^{\ell-1} A_{ja}\otimes Q_j^a.
$$
<!-- formal-statement-end -->

上の成分式により、第 $i$ 出力行は

$$
(MX)_i=\sum_{r=1}^W(A_0)_{ir}X_r
+\sum_{j,a}\sum_{r=1}^W(A_{ja})_{ir}Q_j^a X_r
$$

となります。行列の積の定義から得られるこの式は、配列の各位置に何を加えるかまで指定しています。

<!-- definition-example-start: def-fft16-pencil -->
**定義の確認**

例えば $\ell=2,m=2,W=2$ とし、

$$
A_1=\begin{pmatrix}0&0\\1&0\end{pmatrix},
\qquad A_2=\begin{pmatrix}0&1\\0&0\end{pmatrix}
$$

を $A_{11},A_{21}$ とし、$A_0=0$ とします。各係数は $A$ の元です。

$Q_1,Q_2$ は配列側の $N$ 次正方行列であり、上の行係数は両方とも2次正方行列です。$\ell=2$ なので和に現れる指数は $a=1$ だけです。実際、定義の式に代入すれば

$$
M=\begin{pmatrix}0&Q_2\\Q_1&0\end{pmatrix}
$$

となり、全体のサイズは $2N$ 次です。このブロック行列を入力に掛けると、

$$
MX=\begin{pmatrix}Q_2X_2\\Q_1X_1\end{pmatrix},
\qquad M^2X=\begin{pmatrix}Q_2Q_1X_1\\Q_1Q_2X_2\end{pmatrix}.
$$

さらに第1節の共通スペクトル座標の仮定の下では、[クエリ積のスペクトル表示](../FFT14/index.md#prop-fft14-product) により $Q_2Q_1=Q_1Q_2$ です。したがって両行が $Q_1Q_2$ を受け取ります。この可換性はpencilの定義そのものの条件ではありません。
<!-- definition-example-end -->

一般に $\widehat X_i=\mathcal SX_i$ と書き、$\widehat{(MX)_i}=\mathcal S((MX)_i)$ とします。[共通スペクトル座標を持つクエリ系](../FFT14/index.md#def-fft14-query-system) の定義を $a$ 回繰り返せば

$$
(\mathcal S Q_j^a X_r)_\nu=q_j(\nu)^a\widehat X_r(\nu).
$$

ここで $\nu$ を固定し、行番号 $r$ について和を取ると、線形性から

$$
\widehat{(MX)_i}(\nu)
=\sum_r\left((A_0)_{ir}
+\sum_{j,a}(A_{ja})_{ir}q_j(\nu)^a\right)\widehat X_r(\nu).
$$

FFT15の変数 $X_{j,a}$ を本講では $x_{ja}$ と書きます。行入力 $X_i$ との混同を避けるためです。これらの変数のアフィン一次式（定数項と一次項だけを持つ式）の行列

$$
L(x)=A_0+\sum_{j=1}^m\sum_{a=1}^{\ell-1}A_{ja}x_{ja}
$$

を作ります。$q(\nu)$ は $q_j(\nu)$ だけでなく、代入に使う全ての成分 $(q_j(\nu)^a)_{j,a}$ をまとめた記号とします。行方向の列ベクトルを $\widehat X(\nu)=(\widehat X_i(\nu))_{i=1}^W$ とすれば、上式は $\widehat{MX}(\nu)=L(q(\nu))\widehat X(\nu)$ を意味します。従って正整数 $b$ 回の繰返しは

$$
\widehat{M^bX}(\nu)=L(q(\nu))^b\widehat X(\nu)
$$

となります。

## 2. 必要な根を有限自由拡大で用意する

多項式の次数以上の整数 $b$ を $\ell$ の冪として選びます。後で $b$ 乗して混合項を消すため、位数がちょうど $b$ の根 $\xi$ が必要です。元の環にその根がなくても、有限個の座標を追加すれば扱えます。

環の拡大 $R\to R'$ を、$R'$ の各元が有限個の固定基底元の $R$ 係数の線形結合として一意に書けるとき、有限自由拡大とします。ここでは素数冪の位数を持つ根を追加して、この条件を満たす拡大を構成します。

<a id="def-fft16-cyclotomic-extension"></a>

<!-- formal-statement-start -->
> **定義（素数冪の有限自由円分拡大）**
>
> $\ell$ を素数、$\zeta$ を複素原始 $\ell$ 乗根とし、$t\ge1$ を整数とする。$d=\ell^{t-1}$、$R_\ell=\mathbb Z[1/\ell,\zeta]$ とおき、$\eta^d=\zeta$ を満たす複素原始 $\ell^t$ 乗根 $\eta$ を選ぶ。

$$
R'=\mathbb Z[1/\ell,\eta]=R_\ell[\eta].
$$

> この拡大を素数冪の円分拡大として用いる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-fft16-cyclotomic-extension -->
**定義の確認**

実際に有限自由であることを確かめます。例えば $\ell=2,t=2$ なら $\zeta=-1,\eta=i$ とでき、$i^2=-1$ から積は二つの座標に戻ります。$a+bi=0$ で $a,b\in\mathbb Z[1/2]$ なら実部・虚部が零なので両係数が零です。従って $1,i$ は基底です。

ここで $\ell=2$ は素数、$d=2$ であり、$\zeta=-1$ の位数は2です。$\eta=i$ は4乗で1となり、1乗・2乗・3乗では1になりません。さらに $\eta^d=-1=\zeta$ です。したがって根に関する全条件を満たし、拡大は $\mathbb Z[1/2,i]$ です。
<!-- definition-example-end -->

この根は一般にも選べます。$\zeta=\exp(2\pi i k/\ell)$（$1\le k<\ell$）と書き、$\eta=\exp(2\pi i k/\ell^t)$ とすれば $\eta^d=\zeta$ です。$\ell$ が素数なので $k$ と $\ell^t$ は互いに素であり、[原始根の位数の判定](../../../幾何系/SQC/SQC5/index.md#def-sqc5-primitive-root) から $\eta$ の位数は $\ell^t$ です。さらに $b=\ell^a$、$1\le a\le t$ なら $\xi=\eta^{\ell^{t-a}}$ の位数は $b$ です。

<a id="prop-fft16-cyclotomic-basis"></a>

<!-- formal-statement-start -->
> **命題（円分拡大の基底と根の差）**
>
> [素数冪の有限自由円分拡大](#def-fft16-cyclotomic-extension) では $R'$ は $R_\ell$ 上で基底 $1,\eta,\ldots,\eta^{d-1}$ を持つ。任意の異なる二つの $\ell^t$ 乗根 $\eta^u,\eta^v$ の差は $R'$ の単元（乗法逆元を持つ元）である。
<!-- formal-statement-end -->

基底が存在する理由は、$\eta^d=\zeta$ による次数の引下げと、[円分多項式](../../../幾何系/SQC/SQC5/index.md#def-sqc5-cyclotomic) の次数が拡大に必要な次元と一致することです。根の差については、それらの積が可逆な整数 $\ell$ になるという性質を利用します。

<!-- proof-start -->
### 証明

素数冪に対応する円分多項式は

$$
\Phi_{\ell^t}(Y)=\sum_{j=0}^{\ell-1}Y^{jd}
=\frac{Y^{\ell^t}-1}{Y^d-1}
$$

です。$Y^{\ell^t}-1$ の根のうち、位数が $\ell^t$ より小さいものは全て $Y^d-1$ の根です。全ての根は複素数上で相異なるので、その因子を取り除いた上式は位数 $\ell^t$ の根をちょうど一つずつ持ちます。

[円分多項式の既約性](../../../幾何系/SQC/SQC5/index.md#thm-sqc5-cyclotomic-irreducibility) を $n=\ell^t$ と $n=\ell$ に適用します。上式の次数は $d(\ell-1)$、$t=1$ の場合の次数は $\ell-1$ なので、

$$
[\mathbb Q(\eta):\mathbb Q]=d(\ell-1),
\qquad [\mathbb Q(\zeta):\mathbb Q]=\ell-1
$$

です。$\zeta=\eta^d$ より後者は前者の部分体です。[拡大次数の塔の公式](../../../代数系/FLD/FLD1/index.md#thm-fld1-tower-law) により前者の次数を後者の次数で割れば

$$
[\mathbb Q(\eta):\mathbb Q(\zeta)]=d.
$$

$\eta^d=\zeta$ で任意の冪を次数 $d-1$ 以下に落とせるので、$1,\ldots,\eta^{d-1}$ は $\mathbb Q(\zeta)$ 上で張り、次元が $d$ なので一次独立です。$R'$ の係数は $R_\ell$ までで足り、一次独立性はその部分環でも成立します。従って

$$
R'\simeq R_\ell[Y]/(Y^d-\zeta)
$$

です。

次に $\eta^u\ne\eta^v$ とし、$\rho=\eta^{u-v}$ とおきます。$\rho$ の位数はある $\ell^h$（$1\le h\le t$）です。$\rho^j$ を $1\le j<\ell^h$ かつ $\ell\nmid j$ について動かせば、位数 $\ell^h$ の根全体になります。従って円分多項式の根による積表示に $Y=1$ を代入して

$$
\prod_{\substack{1\le j<\ell^h\\\ell\nmid j}}(1-\rho^j)
=\Phi_{\ell^h}(1)=\ell
$$

を得ます。右辺は単元なので各因子も単元です。例えば $1-\rho$ の逆元は残りの因子の積に $1/\ell$ を掛けたものです。$\eta^u-\eta^v=-\eta^v(1-\rho)$ も単元となります。
<!-- proof-end -->

係数を別の可換 $R_\ell$ 代数 $A$ に移したい場合は

$$
A'=A[Y]/(Y^d-\zeta)
$$

を使います。右辺の多項式はモニック（最高次係数が1）です。次数 $d$ 以上の項は $Y^d=\zeta$ を使って順に下げられます。一方、次数が $d$ 未満の二つの余りの差が $(Y^d-\zeta)g(Y)$ だとすると、$g\ne0$ なら積の最高次係数は $g$ の最高次係数そのものであり、次数は $d+\deg g$ です。これは余りの差の次数に矛盾します。従って余りは一意で、$1,Y,\ldots,Y^{d-1}$（ここでは商環での像）が $A$ 上の基底になります。

$R'\to A'$ は係数を移して $\eta$ を $Y$ に送る環準同型です。この操作を係数環の変更（base change）といいます。恒等式と単元の逆元がそのまま移るので、標数の小さい環でも分母を新たに割る必要はありません。

例えば $\ell=2$ のとき $A=\mathbb F_5$ に移すと

$$
Y^2+1=(Y-2)(Y+2)
$$

となります。$A'$ は体ではありませんが、モニック性により二座標はなお一意です。

## 3. 非可換な二項展開の混合項を消す

通常は行列 $U,V$ の順番を交換できません。しかし交換時に一定の根 $\xi$ が掛かる関係があれば、すべての項を $U$ が左、$V$ が右の順に直せます。$VU=-UV$ のときは

$$
(U+V)^2=U^2+UV+VU+V^2=U^2+V^2
$$

です。これを任意の素数冪 $b$ に拡張します。

<a id="lem-fft16-potter"></a>

<!-- formal-statement-start -->
> **補題（根で交換する行列の冪）**
>
> 素数 $\ell$、整数 $a\ge1$ に対して $b=\ell^a$ とし、$\xi$ を複素原始 $b$ 乗根とする。可換 $R_\ell[\xi]$ 代数上の同じサイズの正方行列 $U,V$ が次を満たすとする。

$$
VU=\xi UV.
$$

> このとき

$$
(U+V)^b=U^b+V^b.
$$
<!-- formal-statement-end -->

証明の核心は、通常の二項係数の代わりに、交換による $\xi$ の冪を重みとした整数係数多項式が現れることです。その多項式を複素数で先に調べ、零という環の恒等式を係数環へ移します。

<!-- proof-start -->
### 証明

非負整数 $n$ と整数 $r$ に対し、$G_{n,r}(X)$ を不定元 $X$ の整数係数多項式とします。この $X$ は第1節の行入力とは別です。$G_{0,0}=1$、$r<0$ または $r>n$ では零とし、

$$
G_{n+1,r}(X)=X^r G_{n,r}(X)+G_{n,r-1}(X)
$$

で定めます。$V^r U=\xi^rUV^r$ は交換関係を $r$ 回使って得られるので、順序を固定した展開は

$$
(U+V)^n=\sum_{r=0}^n G_{n,r}(\xi)U^{n-r}V^r
$$

となります。実際、右から $U$ を掛けた項は $U^{n+1-r}V^r$ に $\xi^r$ が付き、$V$ を掛けた項は $U^{n-r}V^{r+1}$ になります。指数を揃えると漸化式の二項になります。

多項式の商を扱う体 $\mathbb Q(X)$（分母は零多項式でない）で、$1\le r\le n$ に対し

$$
G_{n,r}(X)=\prod_{j=1}^r\frac{1-X^{n-j+1}}{1-X^j}
$$

が成り立ちます。この多項式は Gauss の二項係数と呼ばれます。積の右辺を $H_{n,r}$ とすると、$1\le r\le n$ で

$$
\begin{aligned}
H_{n,r-1}&=H_{n,r}\frac{1-X^r}{1-X^{n-r+1}},\\
H_{n+1,r}&=H_{n,r}\frac{1-X^{n+1}}{1-X^{n-r+1}}.
\end{aligned}
$$

従って

$$
X^rH_{n,r}+H_{n,r-1}
=H_{n,r}\frac{1-X^{n+1}}{1-X^{n-r+1}}
=H_{n+1,r}.
$$

両端の係数は1で一致するので帰納的に積表示が従います。漸化式により $G_{n,r}$ は整数係数多項式であることに注意します。

$n=b$、$0<r<b$ の積表示を複素数の $\xi$ で評価します。各分母 $1-\xi^j$ は $1\le j\le r<b$ より非零、分子の $j=1$ の因子 $1-\xi^b$ は零です。よって $G_{b,r}(\xi)=0$ です。この等式は複素数の部分環 $R_\ell[\xi]$ で既に成立しており、任意のその代数でも保たれます。展開の両端だけが残るので結論を得ます。
<!-- proof-end -->

例えば $b=3$ のとき漸化式は $G_{2,1}=1+X$、$G_{3,1}=G_{3,2}=1+X+X^2$ を与えます。$\xi^2+\xi+1=0$ だから混合項は消えます。交換関係が $VU=UV$ なら一般には混合項が消えません。単に二つの行列が可換であることと、根で交換することは異なります。

## 4. 単項式の巡回行列から一般の多項式へ

前節の結果を使い、和を取っても冪の混合項が残らないように行列を作ります。まず一単項式を長さ $b$ の巡回路に載せ、各因子を一段ずつ掛けます。次に単項式ごとに独立した座標軸を用意して、先行する軸に位相を掛けます。

<a id="lem-fft16-matrix-evaluation"></a>

<!-- formal-statement-start -->
> **補題（行列冪による多項式評価）**
>
> 素数 $\ell$、整数 $a\ge1$ に対して $b=\ell^a$ とし、$p$ を $R_\ell$ 上の有限個の変数の全次数が高々 $b$ の多項式とする。$\xi$ は複素原始 $b$ 乗根とする。ある正整数 $n$ と、$R_\ell[\xi]$ 上のアフィン一次式を成分に持つ $n$ 次正方行列 $L$ が存在し、

$$
L^b=pI_n
$$

> が多項式環上で成立する。$p$ を $h\ge1$ 個の長さ $b$ の一次因子の積の和で表した場合、$n=b^h$ とできる。
<!-- formal-statement-end -->

原論文の Lemma 4.3 です。例えば $p=x+y$、$b=2$ の場合、各項を $x\cdot1$、$y\cdot1$ とします。二つの巡回行列 $S_x,S_y$ と符号行列 $Z$ を作り、

$$
S_x=\begin{pmatrix}0&1\\x&0\end{pmatrix},
\quad S_y=\begin{pmatrix}0&1\\y&0\end{pmatrix},
\quad Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}
$$

とすると、$S_x^2=xI_2,S_y^2=yI_2,ZS_x=-S_xZ$ です。$L=S_x\otimes I_2+Z\otimes S_y$ とすれば、二つの項の混合積が打ち消し合い $L^2=(x+y)I_4$ になります。以下の証明はこの仕組みを一般化します。

<!-- proof-start -->
### 証明

$p$ の各単項式の係数を含め、$b$ 個のアフィン一次式の積に書きます。例えば係数 $c$ の次数2の項 $cxy$ なら最初の因子を $cx$、次を $y$ とし、残りは1とします。定数項なら最初の因子をその定数、残りを1とします。零多項式も最初の因子0の一項で表せます。従って

$$
p=\sum_{i=1}^h\prod_{r=0}^{b-1}\lambda_{ir}
$$

と書けます。$\lambda_{ir}$ はアフィン一次式です。

多項式環 $R_\ell[\xi][x_{ja}]$（一般の変数の場合も同様）を係数とする自由加群の標準基底 $e_0,\ldots,e_{b-1}$ に対して、次の行列をその基底への作用で定めます。$r+1\bmod b$ は $r+1$ の $b$ を法とする最小非負剰余です。

$$
S_i e_r=\lambda_{ir}e_{r+1\bmod b},
\qquad Ze_r=\xi^r e_r
$$

と置きます。$1\le k\le b$ 回作用させると

$$
S_i^k e_r=
\left(\prod_{s=0}^{k-1}\lambda_{i,(r+s)\bmod b}\right)e_{(r+k)\bmod b}.
$$

$b$ 回の作用で全ての因子を一度ずつ通り、係数は可換であり、基底位置が元に戻るため

$$
S_i^b=\left(\prod_{r=0}^{b-1}\lambda_{ir}\right)I_b,
\qquad Z^b=I_b.
$$

交換関係は $ZS_ie_r=\lambda_{ir}\xi^{r+1\bmod b}e_{r+1\bmod b}$ と $\xi S_iZe_r=\lambda_{ir}\xi^{r+1}e_{r+1\bmod b}$ の比較で確認できます。$r=b-1$ でも $\xi^b=1$ なので一致します。

$b$ 個の座標を持つ軸を $h$ 個組み合わせます。第1節で定めた行列Kronecker積に対応する基底を $(r_1,\ldots,r_h)$ の $b^h$ 個の組で添字付け、行列

$$
T_i=Z^{\otimes(i-1)}\otimes S_i\otimes I_b^{\otimes(h-i)},
\qquad L=\sum_{i=1}^h T_i
$$

を作ります。ここで $Z^{\otimes 0}$ や $I_b^{\otimes 0}$ はその因子を省く意味です。第1節の行列Kronecker積の成分式により、組 $(r_1,\ldots,r_h)$ に対応する標準基底 $e_{\boldsymbol r}$ への作用は

$$
T_i e_{\boldsymbol r}=
\xi^{r_1+\cdots+r_{i-1}}\lambda_{ir_i}
e_{(r_1,\ldots,(r_i+1)\bmod b,\ldots,r_h)}.
$$

従って第 $i$ 軸だけが進み、成分はアフィン一次式のままです。

$i<j$ について $T_jT_i$ と $T_iT_j$ を比較します。上の基底作用から、両者とも第 $i,j$ 軸を一つずつ進め、係数に $\lambda_{ir_i}\lambda_{jr_j}$ が現れます。先に $T_i$ を作用させた場合は、$T_j$ の位相に使う第 $i$ 座標が一つ進んでいます。そのため $T_jT_i$ の位相は $T_iT_j$ の位相に $\xi$ を掛けたものです。端点でも $\xi^b=1$ なのでこの関係は成立します。係数を割らずに標準基底の各元で比較できるため、

$$
T_jT_i=\xi T_iT_j.
$$

$U_j=\sum_{i<j}T_i$ とおくと、$T_jU_j=\xi U_jT_j$ です。[根で交換する行列の冪](#lem-fft16-potter) を $U=U_j,V=T_j$ に適用して

$$
(U_j+T_j)^b=U_j^b+T_j^b.
$$

$j=2$ から $h$ まで帰納的に使うと $L^b=\sum_iT_i^b$ です。各軸の作用を $b$ 回繰り返すと、前の軸の座標は固定されたままで、位相の $b$ 乗は1です。第 $i$ 軸だけが一周し、$S_i^b=(\prod_r\lambda_{ir})I_b$ なので、

$$
T_i^b=\left(\prod_r\lambda_{ir}\right)I_{b^h}.
$$

従って $L^b=pI_{b^h}$ を得ます。ここまで多項式環での等式なので、任意の可換 $R_\ell[\xi]$ 代数へ係数を移し、変数を任意の元へ評価しても成り立ちます。
<!-- proof-end -->

行列のサイズ $b^h$ は大きくなり得ます。ここで節約しているのは pencil の段数であって、行列のサイズや準備時間ではありません。

## 5. 予測多項式を全行で評価する

[整数カウントの補間](../FFT15/index.md#lem-fft15-integral-interpolation) から、各シフト $\beta$ に対し次数高々 $D=v-u$ の多項式 $P_\beta(x)$ が得られます。$x_{ja}$ は $Q_j^a$ を表す変数でした。目標は、ある一行の予測だけでなく、均等なシフトを持つ多数の行の全てを予測多項式に通すことです。ここで独立な入力行とは、確率的独立ではなく、各行を他の行の値とは無関係に任意に選べることを意味します。

<a id="prop-fft16-full-rate-predictor"></a>

<!-- formal-statement-start -->
> **命題（独立入力を保持する一括予測）**
>
> 素数 $\ell$、整数 $m\ge2$ とし、係数環 $A$ 上の $m$ 個の [共通スペクトル座標を持つクエリ系](../FFT14/index.md#def-fft14-query-system) を取る。
> 整数 $u\le v$ に対し、区間幅を $D=v-u$ とする。各シフトの範囲は

$$
\beta\in\{0,\ldots,\ell-1\}^m
$$

> であり、[整数カウントの補間](../FFT15/index.md#lem-fft15-integral-interpolation) で得られる次数高々 $D$ の多項式を $P_\beta$ とする。
> $b$ を $\max(2,D)$ 以上の最小の $\ell$ の冪とする。
>
> ある [素数冪の有限自由円分拡大](#def-fft16-cyclotomic-extension) による係数拡大 $A'$ と正整数 $W$ が存在する。$A'$ 上の任意の $W$ 入力行に各シフトを均等に割り当て、対応する予測多項式を一つの pencil の $b$ 回の繰返しで作用させられる。
>
> 各周波数で真の積と異なる行は、[シフトカウントの集中区間](../FFT14/index.md#thm-fft14-count-window) の区間 $[u,v]$ を用いた場合、高々 $s=\lfloor W/(2m^3)\rfloor$ 行である。
<!-- formal-statement-end -->

例えば $L^b=pI_4$ なら入力を $(v_1,v_2,v_3,v_4)$ としたとき出力は $(pv_1,pv_2,pv_3,pv_4)$ です。最初の成分だけに入力を置く必要はありません。この性質が full-rate（全行を有効入力として使うこと）です。

<!-- proof-start -->
### 証明

全 $\ell^m$ 個のシフトに対して単項式の個数の最大を $h$（少なくとも1）とします。短いリストには積が零の項を追加し、全ての多項式を同じ項数にします。行列のサイズを $n=b^h$、全行数を $W=\ell^m n$ とします。$b=\ell^a$ と書き、整数 $t\ge a$ かつ $\ell^t\ge W$ を満たすように選びます。[円分拡大の基底と根の差](#prop-fft16-cyclotomic-basis) の $R'$ で $\xi=\eta^{\ell^{t-a}}$ を取ります。元の係数環 $A$ からは

$$
A'=A[Y]/(Y^{\ell^{t-1}}-\zeta)
$$

へ係数を移します。$R'\to A'$ で $\xi$ と根の差の逆元も移り、$A'$ は $A$ 上有限自由です。クエリと座標変換の行列、および逆行列も係数を移せば元の等式を保ちます。

この共通の根 $\xi$ を使い、[行列冪による多項式評価](#lem-fft16-matrix-evaluation) を各 $P_\beta$ に適用すると、全ての $L_\beta$ のサイズが $n$ になります。

シフトごとに $n$ 行を割り当てます。行列 $L_\beta$ を対角ブロックに並べた $L$ は、各成分がアフィン一次式の $W$ 次正方行列です。従って $L=A_0+\sum A_{ja}x_{ja}$ と書けます。[クエリの行列pencil](#def-fft16-pencil) により対応する $M$ を作ると、各周波数 $\nu$ では $L(q(\nu))$ が作用します。$b$ 回の作用後、

$$
L(q(\nu))^b
=\operatorname{diag}_{\beta}
  \left(P_\beta(q(\nu))I_n\right).
$$

各入力行のスペクトル座標に、割り当てられた倍率だけが掛かります。ブロックの各成分に任意の入力を置いてよいことがこの対角式から従います。

後の修復に必要な $W$ 個の根として $\eta^0,\ldots,\eta^{W-1}$ を使えます。異なる指数の差の絶対値は $\ell^t$ 未満なので、$R'$ では異なる根です。上の係数変換によって、それらの差の逆元も $A'$ に移ります。

固定した $\nu$ で [シフト付き整数カウント](../FFT14/index.md#def-fft14-shift-count) $c(k(\nu),\beta)$ が区間外となるシフトの割合は、[均等シフトによる独立一様な桁](../FFT14/index.md#prop-fft14-uniform-shift) と [シフトカウントの集中区間](../FFT14/index.md#thm-fft14-count-window) により高々 $1/(2m^3)$ です。各シフトに同数 $n$ の行があるので、区間外の行数は高々 $W/(2m^3)$、整数であることから高々 $s$ です。区間内なら [整数カウントの補間](../FFT15/index.md#lem-fft15-integral-interpolation) が真の倍率を返します。
<!-- proof-end -->

最小冪の選び方から $b<\ell\max(2,D)$（$\max(2,D)$ が冪そのものでも成立）です。[シフトカウントの集中区間](../FFT14/index.md#thm-fft14-count-window) の幅は $D=O_\ell(\sqrt{m\log(2m)})$ なので、この一括予測は $O_\ell(\sqrt{m\log(2m)})$ 段で実行できます。下付き $\ell$ は隠れた定数が $\ell$ に依存してよいことを表します。例外の位置は周波数によって変わるため、次講では少数の行にまとめた線形チェックから例外を取り出す方法を学びます。

## 6. 演習

### Level A

<a id="ex-fft16-a01"></a>

#### FFT16-A01 二段のpencil
- Level: A
- ID: FFT16-A01

$\ell=2,m=2$、$M(X_1,X_2)=(Q_2X_2,Q_1X_1)$ とする。$Q_1,Q_2$ が可換なら $M^2$ の行作用を求めよ。またある周波数で $q_1=-1,q_2=1$、入力が $(3,5)$ なら各段の出力を求めよ。

<!-- solution-start -->
##### 詳細解答

$M$ の行係数行列は第1クエリについて $(2,1)$ 成分1、第2クエリについて $(1,2)$ 成分1、それ以外は零である。[クエリの行列pencil](#def-fft16-pencil) の条件を満たす。二段目は $(Q_2Q_1X_1,Q_1Q_2X_2)$ なので、可換性により両行に $Q_1Q_2$ が作用する。指定周波数では一段目が $(5,-3)$、二段目が $(-3,-5)$。独立な両入力に倍率 $-1$ が掛かった。
<!-- solution-end -->

<a id="ex-fft16-a02"></a>

#### FFT16-A02 巡回路の端点
- Level: A
- ID: FFT16-A02

$b=3$、$S e_0=xe_1,S e_1=ye_2,S e_2=2e_0$、$Ze_r=\xi^r e_r$ とし $\xi^3=1$ とする。$S^3$ を求め、$e_2$ について $ZS=\xi SZ$ を確かめよ。

<!-- solution-start -->
##### 詳細解答

各標準基底の移動を順に追う。

$$
\begin{gathered}
e_0\longmapsto xe_1\longmapsto xye_2\longmapsto 2xye_0,\\
e_1\longmapsto ye_2\longmapsto 2ye_0\longmapsto 2xye_1,\\
e_2\longmapsto 2e_0\longmapsto 2xe_1\longmapsto 2xye_2.
\end{gathered}
$$

従って $S^3=2xyI_3$。端点では

$$
ZSe_2=2e_0,\qquad
\xi SZe_2=\xi^3 2e_0=2e_0.
$$

指数を法3で戻しても交換関係は壊れない。
<!-- solution-end -->

<a id="ex-fft16-a03"></a>

#### FFT16-A03 三乗の混合項
- Level: A
- ID: FFT16-A03

$VU=\xi UV$、$\xi$ は複素原始3乗根とする。$(U+V)^3$ を順序 $U,V$ に揃えて計算せよ。

<!-- solution-start -->
##### 詳細解答

まず $(U+V)^2=U^2+(1+\xi)UV+V^2$。右から $U+V$ を掛け、$UVU=\xi U^2V$、$V^2U=\xi^2 UV^2$ を使うと

$$
(U+V)^3=U^3+(1+\xi+\xi^2)U^2V
+(1+\xi+\xi^2)UV^2+V^3.
$$

$\xi\ne1$ と $\xi^3=1$ から $1+\xi+\xi^2=0$。従って $U^3+V^3$ となり、[根で交換する行列の冪](#lem-fft16-potter) の $b=3$ の場合を直接確認できた。
<!-- solution-end -->

<a id="ex-fft16-a04"></a>

#### FFT16-A04 体でない係数環
- Level: A
- ID: FFT16-A04

$A=\mathbb F_5$、$A'=A[Y]/(Y^2+1)$ とし、$\eta$ を $Y$ の像とする。$(1+2\eta)(3+\eta)$ を二座標で表せ。$A'$ に零因子が存在することも示せ。

<!-- solution-start -->
##### 詳細解答

$\eta^2=-1$ だから積は $3+7\eta+2\eta^2=1+7\eta=1+2\eta$ である（最後は法5）。[円分拡大の基底と根の差](#prop-fft16-cyclotomic-basis) の後の係数変換と同様に、モニック二次式による余りは一意なので $1,\eta$ は基底。$\eta-2$ と $\eta+2$ はいずれも $\eta$ の係数が1で非零だが、積は $\eta^2-4=-5=0$。体でなくても二座標の演算はできる。
<!-- solution-end -->

### Level B

<a id="ex-fft16-b01"></a>

#### FFT16-B01 四行の二次評価
- Level: B
- ID: FFT16-B01

$p=xy+z$ を $b=2$ の [行列冪による多項式評価](#lem-fft16-matrix-evaluation) の方法で表す。基底順 $(0,0),(0,1),(1,0),(1,1)$ の $4$ 次行列を明示し、二乗が $pI_4$ であることを示せ。

<!-- solution-start -->
##### 詳細解答

第1軸の因子を $x,y$、第2軸を $z,1$ とする。

$$
S_1=\begin{pmatrix}0&y\\x&0\end{pmatrix},
\quad S_2=\begin{pmatrix}0&1\\z&0\end{pmatrix},
\quad Z=\operatorname{diag}(1,-1).
$$

$L=S_1\otimes I_2+Z\otimes S_2$ をブロックで書くと

$$
L=\begin{pmatrix}S_2&yI_2\\xI_2&-S_2\end{pmatrix}
=\begin{pmatrix}
0&1&y&0\\
z&0&0&y\\
x&0&0&-1\\
0&x&-z&0
\end{pmatrix}.
$$

ブロック積の左上は $S_2^2+xyI_2=(z+xy)I_2$、右下は $xyI_2+(-S_2)^2=(xy+z)I_2$。右上は $yS_2-yS_2=0$、左下も $xS_2-xS_2=0$。従って $L^2=(xy+z)I_4$。
<!-- solution-end -->

<a id="ex-fft16-b02"></a>

#### FFT16-B02 標数2での三乗
- Level: B
- ID: FFT16-B02

$\ell=3,b=3$ とする。$A=\mathbb F_2[Y]/(Y^2+Y+1)$ で $\xi$ を $Y$ の像とし、$p=x^2+y$ の評価行列を九次のKronecker積表示で作れ。混合項が零となることを標数2で確かめよ。

<!-- solution-start -->
##### 詳細解答

$\xi^2+\xi+1=0$ より $\xi^3=1$ であり、$\xi\ne1$ は余りの一意性から従う。$R_3$ から $A$ への写像は $\zeta\mapsto\xi$、$1/3\mapsto1$ で定まる。第1軸の因子を $x,x,1$、第2軸を $y,1,1$ とする。

$$
S_1=\begin{pmatrix}0&0&1\\x&0&0\\0&x&0\end{pmatrix},
\quad S_2=\begin{pmatrix}0&0&1\\y&0&0\\0&1&0\end{pmatrix}.
$$

$Z=\operatorname{diag}(1,\xi,\xi^2)$ とおく。各標準基底での作用は

$$
\begin{gathered}
ZS_1e_0=\xi xe_1=\xi S_1Ze_0,\\
ZS_1e_1=\xi^2 xe_2=\xi S_1Ze_1,\\
ZS_1e_2=e_0=\xi^3 e_0=\xi S_1Ze_2.
\end{gathered}
$$

従って $ZS_1=\xi S_1Z$。変数 $x$ が零でも成立し、係数で割る必要はない。$U=S_1\otimes I_3,V=Z\otimes S_2$ なら $VU=\xi UV$。[根で交換する行列の冪](#lem-fft16-potter) の証明の順序付き展開（[A03](#ex-fft16-a03) の三乗計算）で、混合項の係数はともに $1+\xi+\xi^2=0$ となる。$S_1^3=x^2I_3,S_2^3=yI_3,Z^3=I_3$ だから $(U+V)^3=(x^2+y)I_9$。整数3を係数として割る操作は使っていない。
<!-- solution-end -->

<a id="ex-fft16-b03"></a>

#### FFT16-B03 根の差と座標数
- Level: B
- ID: FFT16-B03

$\ell=2,b=4,W=6$ とする。$b\mid2^t$、$2^t\ge W$ を満たす最小の $t$ と円分拡大の階数を求めよ。$\eta$ を原始8乗根として $1-\eta$ の逆元を $R'$ で具体的に表せ。

<!-- solution-start -->
##### 詳細解答

$t=2$ では $2^t=4<6$、$t=3$ では $8\ge6$ かつ $4\mid8$。従って $t=3$。[円分拡大の基底と根の差](#prop-fft16-cyclotomic-basis) より階数は $d=2^{t-1}=4$。$\eta^4=-1$ であるから

$$
(1-\eta)(1+\eta+\eta^2+\eta^3)=1-\eta^4=2.
$$

$2$ は $R_2$ で可逆なので、逆元は $(1+\eta+\eta^2+\eta^3)/2$。この環は必要な4乗根 $\xi=\eta^2$ を含む。
<!-- solution-end -->

### Level C

<a id="ex-fft16-c01"></a>

#### FFT16-C01 三クエリの全行予測
- Level: C
- ID: FFT16-C01

$\ell=2,m=3$ とし、観察用の区間 $[1,2]$ を用いる。シフト $\beta\in\{0,1\}^3$ とクエリの倍率 $x_j=(-1)^{k_j}$ に対し、次数1の予測多項式を求めよ。各シフトに $b=2$ の構成を適用するとき、三項を使った行列のサイズ、全行数、pencil 段数を求めよ。固定した $k=(0,0,0)$ での区間外の行数と、全行での入力の自由度も説明せよ。

<!-- solution-start -->
##### 詳細解答

[シフト付き整数カウント](../FFT14/index.md#def-fft14-shift-count) の $b_j$ は $k_j+\beta_j$ の法2の最小非負剰余である。$b_j$ が0または1なので $(-1)^{b_j}=1-2b_j$ であり、係数環 $R_2$ では2が可逆である。従って

$$
1-2b_j=(-1)^{\beta_j}x_j,\qquad
b_j=\frac{1-(-1)^{\beta_j}x_j}{2}
$$

と表せる。ここで左辺の桁やカウントは整数として選び、係数環の式ではその像を用いる。$c=\sum_j b_j$ とすると、

$$
2c-3=-\sum_{j=1}^3(-1)^{\beta_j}x_j.
$$

$c=1$ で $2c-3=-1$、$c=2$ で $2c-3=1$ なので、区間内で $(-1)^c=2c-3$ である。[整数カウントによる積の倍率](../FFT14/index.md#prop-fft14-shift-identity) により、真の倍率は $(-1)^{c-\sum_j\beta_j}$ となる。従って予測多項式は

$$
P_\beta(x)=(-1)^{\sum_j\beta_j}(2c-3)
=-\sum_{j=1}^3(-1)^{\sum_r\beta_r+\beta_j}x_j.
$$

係数を $\sigma_j=-(-1)^{\sum_r\beta_r+\beta_j}$ と書き、三項をそれぞれ $(\sigma_j x_j)\cdot1$ とする。[行列冪による多項式評価](#lem-fft16-matrix-evaluation) により $S_j e_0=\sigma_j x_j e_1,S_j e_1=e_0$、$Z=\operatorname{diag}(1,-1)$ を使った三軸の和 $L_\beta$ を作れば、

$$
L_\beta^2=P_\beta I_8
$$

となる。具体的に三つの項は $S_1\otimes I_2\otimes I_2$、$Z\otimes S_2\otimes I_2$、$Z\otimes Z\otimes S_3$ であり、各二乗の和は $P_\beta I_8$、異なる二項の混合積は符号が逆で消える。

全8シフトに8行ずつを割り当て、$W=64$。[独立入力を保持する一括予測](#prop-fft16-full-rate-predictor) のブロック対角構成により二段の pencil で予測できる。

固定 $k=000$ では $b_j=\beta_j$ であるから、区間外のシフトは $000,111$ の二つ。それぞれ8行なので例外候補は16行である。

$000$ での予測は $-3$、$111$ でも $-3$、真値はいずれも1である（例えば有理数上）。この小さい区間は集中定理の指定区間ではないので、例外率 $1/4$ と集中定理の上界を比較して矛盾と考えてはいけない。

各 $L_\beta^2$ がスカラー行列なので、各周波数で64個の入力座標を任意に選べる。途中で行を混ぜても、出力時に他の行の入力が加算されない。入力行を零で埋めて補助行として使う必要はない。
<!-- solution-end -->

## 参考文献

- OpenAI, *The logarithmic exponent of finite Fourier transforms* (2026-11-24), [原論文 §4.2, Lemma 4.3](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/repair.tex)。円分拡大の選択は Theorem 4.1 の証明も参照した。
