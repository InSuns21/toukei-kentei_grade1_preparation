# AQG28 正準交換関係・smearing・定義域

[前講の源変形演算子](../AQG27/index.md#def-aqg27-source-unitary)は有界なユニタリであり、積を任意の状態に作用させられます。しかし微分で得られる位置や運動量は一般には非有界です。古典括弧を量子の交換子へ移すとき、どの状態に積を作用させてよいかを確認しましょう。

本講は [Chandrasekaran, arXiv:2611.34924v1, §4.2](https://arxiv.org/html/2611.34924v1#S4.SS2) の固定角面積でのモード表示（式(4.7)の直前）を準備します。$\hbar>0$ とします。面積を固定したセクター内の独立な正準対を入力とし、重力の全簡約空間に一つの大域正準座標が存在するとは仮定しません。

## 1. 有限個の正準対を量子化する

[AQG22の簡約2形式の行列反転](../AQG22/index.md#prop-aqg22-matrix-inverse)で $\Omega=\sum_j dp_j\wedge dq_j$ の場合、座標の順序を $(q_1,p_1,\ldots,q_N,p_N)$ とすると、各対の係数行列と逆行列は

$$
M_j=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad M_j^{-1}=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

異なる対の成分は零です。座標関数の勾配は対応する標準基底ベクトルなので、逆行列の成分を取り出すと $\{q_j,p_k\}=\delta_{jk}$、同種同士は零です。$\delta_{jk}$ は $j=k$ なら1、それ以外なら0です。量子化ではこの定数括弧に $i\hbar$ を掛けた交換子を課します。

$N$ 個のモードについて空間を $L^2(\mathbb R^N,d^Nx)$ とします。$x=(x_1,\ldots,x_N)$ は位置座標、$d^Nx$ は $N$ 次元Lebesgue測度（以下 $dx$ とも書きます）です。内積は第1引数を共役線形とします。

$$
\langle\phi,\psi\rangle=\int\bar\phi\psi\,dx
$$

です。$\partial_k=\partial/\partial x_k$ は他の座標を固定して $x_k$ を微分する記法です。

$\mathcal D_N=C_c^\infty(\mathbb R^N,\mathbb C)$ は滑らかでコンパクトな支持を持つ複素関数全体で、$L^2$ に稠密です。コンパクト支持の滑らかな関数に微分や座標の乗算を行っても再び同じ空間に入ります。従ってこれらの演算子の積を任意の有限回数作用させられます。

稠密な定義域 $\mathcal D_N$ 上で、全ての $\phi,\psi\in\mathcal D_N$ に対して

$$
\langle\phi,A\psi\rangle=\langle A\phi,\psi\rangle
$$

が成立することを、作用素 $A$ が対称であるといいます。交換子 $[A,B]=AB-BA$ は両方の積が定義できるベクトルに作用させます。

<a id="prop-aqg28-finite-ccr"></a>

<!-- formal-statement-start -->
> **命題（有限正準モードの共通定義域での交換子）**
> 正整数 $N\ge1$、$1\le j,k\le N$、$\hbar>0$ とし、$\mathcal D_N=C_c^\infty(\mathbb R^N,\mathbb C)$ 上で

$$
(Q_j\psi)(x)=x_j\psi(x),\qquad
(P_k\psi)(x)=-i\hbar\partial_k\psi(x)
$$

> と置く。$Q_j,P_k$ は $\mathcal D_N$ を保つ対称作用素であり、交換子 $[A,B]=AB-BA$ について、$\mathcal D_N$ 上で

$$
[Q_j,P_k]=i\hbar\delta_{jk}1,\qquad
[Q_j,Q_k]=[P_j,P_k]=0
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

積の微分で座標の微分だけが残ります。対称性は部分積分の境界項が零になることから従います。

<!-- proof-start -->
### 証明

$Q_jP_k\psi=-i\hbar x_j\partial_k\psi$。一方

$$
P_kQ_j\psi=-i\hbar(\delta_{jk}\psi+x_j\partial_k\psi).
$$

差は $i\hbar\delta_{jk}\psi$ です。座標の積は可換で、滑らかな関数の混合偏微分の順序は交換できるため同種同士の交換子は零です。$Q_j$ については座標 $x_j$ が実数なので

$$
\langle\phi,Q_j\psi\rangle
=\int\bar\phi x_j\psi\,dx
=\int\overline{x_j\phi}\psi\,dx
=\langle Q_j\phi,\psi\rangle.
$$
$P_k$ について

$$
\langle\phi,P_k\psi\rangle
=-i\hbar\int\bar\phi\,\partial_k\psi\,dx
=i\hbar\int(\partial_k\bar\phi)\psi\,dx
=\langle P_k\phi,\psi\rangle.
$$

境界項が零なのは両関数がコンパクト支持だからです。積・微分で支持は拡大せず、滑らかさも保つので各積の定義域は $\mathcal D_N$ を含みます。
<!-- proof-end -->

この対称性は指定した狭い定義域での性質です。自己共役性は随伴作用素と作用も定義域も一致するという、別の条件です。対称性だけからその条件を結論することはできません。例えば $L^2(\mathbb R)$ の関数 $\psi(x)=1/(1+|x|)$ は二乗可積分ですが、$x\psi(x)$ の絶対値は無限遠で1に近づくため二乗可積分ではありません。$Q$ の最大乗算定義域は $x\psi\in L^2$ を満たす $\psi\in L^2$ の集合であり、全Hilbert空間ではありません。

有界な演算子は直接作れます。有限モードの実ベクトル $a,b\in\mathbb R^N$ に対し、

$$
(M(a)\psi)(x)=e^{ia\cdot x/\hbar}\psi(x),\qquad
(T(b)\psi)(x)=\psi(x+b)
$$

と置くと、位相の絶対値が1であり、Lebesgue測度は平行移動不変なので両者ともユニタリです。逆写像はそれぞれ $M(-a),T(-b)$ です。内積の保存と逆写像の存在から [Weylの正準交換関係のユニタリ性の条件](../../../解析系/AQFT/AQFT6/index.md#def-aqft6-weyl-ccr) を満たします。積の順序を変えると

$$
(T(b)M(a)\psi)(x)
=e^{ia\cdot(x+b)/\hbar}\psi(x+b)
=e^{ia\cdot b/\hbar}(M(a)T(b)\psi)(x)
$$

となります。対称な順序で

$$
W(a,b)=e^{ia\cdot b/(2\hbar)}M(a)T(b)
$$

と置けば、有界なユニタリになります。実数 $t$ に対する $W(ta,tb)$ は後述の積公式で1パラメータ群になります。試験関数上では平行移動と位相因子の微分により

$$
\left.\frac{d}{dt}W(ta,tb)\psi\right|_{t=0}
=\frac{i}{\hbar}(a\cdot Q+b\cdot P)\psi.
$$

ここで微分変数は群の実パラメータ $t$ であり、$a,b,x$ は固定します。実際、$W(ta,tb)\psi(x)$ は

$$
e^{it^2a\cdot b/(2\hbar)}e^{it a\cdot x/\hbar}\psi(x+tb)
$$

なので、原点では第1因子の微分が零、第2因子の微分が $ia\cdot x/\hbar$、第3因子の微分が $\sum_j b_j\partial_j\psi(x)$ です。[有限正準モードの作用素](#prop-aqg28-finite-ccr)により後者は $(i/\hbar)b\cdot P\psi$ です。微分は $L^2$ ノルムでも成立します。

実際、十分小さい非零の $t$ について、微分を定義する次の商を考えます。

$$
\frac{W(ta,tb)\psi-\psi}{t}.
$$

共通のコンパクト集合の外ではこの関数は零です。その集合上で一様に有界であり、点ごとに収束するので、二乗積分でも収束します。従ってこの群は試験関数上で強連続です。一般の $\xi\in L^2$ に対して試験関数 $\psi$ を近似に使えば、ユニタリ性から

$$
\|(W(ta,tb)-1)\xi\|
\le 2\|\xi-\psi\|+\|(W(ta,tb)-1)\psi\|.
$$

先に $\|\xi-\psi\|$ を任意に小さくし、次に $t\to0$ とすることで強連続性が全空間に及びます。群の積によって原点以外の連続性も従います。この意味で正準対の指数形を実現します。積の位相は

$$
W(a,b)W(c,d)
=e^{-i(a\cdot d-b\cdot c)/(2\hbar)}W(a+c,b+d).
$$

実際、$T(b)M(c)=e^{ic\cdot b/\hbar}M(c)T(b)$ を使い、左の位相の指数の実係数から、合成後の位相の実係数を引くと

$$
\frac{a\cdot b+c\cdot d+2b\cdot c-(a+c)\cdot(b+d)}{2\hbar}
=\frac{b\cdot c-a\cdot d}{2\hbar}
$$

となります。[AQFT6のWeylの正準交換関係](../../../解析系/AQFT/AQFT6/index.md#def-aqft6-weyl-ccr) の交代形式を $\sigma((a,b),(c,d))=(a\cdot d-b\cdot c)/\hbar$ としたものです。$W(0,0)=1$、逆ラベルを掛ければ位相が零なので $W(a,b)^*=W(-a,-b)$ です。

## 2. 平滑化と無限モードの入口

点の場を直接演算子とするのでなく、試験関数と積分して観測します。[AQG22の固定背景の平滑化括弧](../AQG22/index.md#prop-aqg22-smeared-brackets) は古典側でも境界条件を選んだ上で平滑化する必要性を示しました。ここでは正準対に展開できる実試験関数の係数列を考えます。

例えば光線ラベルの有限測度領域に実正規直交基底 $(e_j)$ を選び、$f,g$ を二乗可積分な実関数とします。基底関数の内積は $\langle e_j,e_k\rangle=\delta_{jk}$ です。係数を $a_j=\int f e_j$、$b_j=\int g e_j$ とします。有限射影の残差を二乗展開すると、交差項と射影のノルム二乗はそれぞれ

$$
-2\sum_{j=1}^N a_j\langle f,e_j\rangle,\qquad
\sum_{j=1}^N a_j^2
$$

です。有限直交射影の残差について

$$
0\le\left\|f-\sum_{j=1}^N a_je_j\right\|_2^2
=\|f\|_2^2-\sum_{j=1}^N a_j^2
$$

となるので、部分和は単調かつ有界であり、$a$ は二乗総和可能です。実際 $g$ についても $\sum_{j=1}^N b_j^2\le\|g\|_2^2$ です。

このように $\sum_{j=1}^\infty a_j^2<\infty$ となる実数列全体を $\ell^2$ と書きます。内積とノルムは

$$
\langle a,d\rangle=\sum_j a_jd_j,\qquad
\|a\|_2=\left(\sum_j a_j^2\right)^{1/2}
$$

です。内積の収束は次の命題で確認します。

正準モードの線形観測量を

$$
X_N(a,b)=\sum_{j=1}^N(a_jQ_j+b_jP_j)
$$

と置きます。異なる正準座標の単位を係数に吸収し、各項は同じ作用の単位になるよう選びます。基底の存在は論文の固定面積の可分なモード空間を入力としており、重力の制約の反転を省略して全場へ適用するものではありません。

<a id="prop-aqg28-cutoff-bracket"></a>

<!-- formal-statement-start -->
> **命題（二乗総和可能な源の括弧の極限）**
> 実二乗総和可能列 $a,b,c,d$ と正整数 $N$ を取る。第1節の乗算作用素 $Q_j$ と微分作用素 $P_j$ を用いて

$$
X_N(a,b)=\sum_{j=1}^N(a_jQ_j+b_jP_j)
$$

> とする。共通定義域 $\mathcal D_N=C_c^\infty(\mathbb R^N,\mathbb C)$ 上で

$$
[X_N(a,b),X_N(c,d)]
=i\hbar C_N(a,b;c,d)1,\quad
C_N=\sum_{j=1}^N(a_jd_j-b_jc_j).
$$

> 係数 $C_N$ は絶対収束する級数の極限 $C=\langle a,d\rangle-\langle b,c\rangle$ に収束し、

$$
|C-C_N|\le
\|a_{>N}\|_2\|d_{>N}\|_2+
\|b_{>N}\|_2\|c_{>N}\|_2.
$$

> ここで下添字 $>N$ は第 $N+1$ 項以後の列を表す。これは交換子のスカラー係数の極限であり、作用素列の収束を主張しない。
<!-- formal-statement-end -->

### 証明の見取り図

有限和の交換子を展開して、Kroneckerのデルタで二重和を一重和にします。残りは列の内積の評価です。

<!-- proof-start -->
### 証明

[有限正準モードの交換子](#prop-aqg28-finite-ccr)を使えば、$[a_jQ_j,d_kP_k]=i\hbar a_jd_k\delta_{jk}1$、$[b_jP_j,c_kQ_k]=-i\hbar b_jc_k\delta_{jk}1$ です。同種の項は零です。二重和の全ての項をまとめると

$$
[X_N(a,b),X_N(c,d)]
=i\hbar\sum_{j,k=1}^N(a_jd_k-b_jc_k)\delta_{jk}1
=i\hbar C_N1.
$$


[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)から

$$
\sum_{j>N}|a_jd_j|
\le \left(\sum_{j>N}a_j^2\right)^{1/2}
\left(\sum_{j>N}d_j^2\right)^{1/2}
$$

です。もう一方の積も $\sum_{j>N}|b_jc_j|\le\|b_{>N}\|_2\|c_{>N}\|_2$ です。まず有限尾部に不等式を適用し、上端を無限大に移すと絶対値の部分和は有界かつ単調なので収束します。両方を足して $|C-C_N|$ を評価すれば誤差式を得ます。二乗総和可能性から各尾部ノルムが零に近づくので結論です。
<!-- proof-end -->

例えば $a_j=d_j=2^{-j}$、$b=c=0$ とすると $C_N=(1-4^{-N})/3$ なので $C=1/3$、誤差は $4^{-N}/3$ です。一方 $a_j=d_j=1$ なら $C_N=N$ となり、点的な指定を無制限に足せばよいという推論は失敗します。

## 3. 連続極限で何を保証したか

[前節の括弧の極限](#prop-aqg28-cutoff-bracket)で得た $C$ は、実ベクトルの対 $u=(a,b),v=(c,d)$ に対して各引数で線形、かつ $C(u;u)=0$ となる実交代双線形形式です。双線形性は級数の絶対収束から、交代性は

$$
C(a,b;a,b)=\langle a,b\rangle-\langle b,a\rangle=0
$$

から確認できます。

従って [AQFT6のWeyl関係を満たす有界な模型](../../../解析系/AQFT/AQFT6/index.md#prop-aqft6-twisted-translation) を実空間 $\ell^2\oplus\ell^2$ と交代形式 $C/\hbar$ に適用できます。ラベル $u=(a,b)$ に対する有界な $W(u)$ の積は

$$
W(u)W(v)=e^{-iC(u;v)/(2\hbar)}W(u+v)
$$

です。有限切断の位相は前節の評価により収束します。

ただしこの関係だけでは $t\mapsto W(tu)$ の強連続性は従いません。[AQFT6の離散表示の非規則性](../../../解析系/AQFT/AQFT6/index.md#prop-aqft6-nonregular-discrete)と同じ模型で、$\delta_0$ はラベル零の単位ベクトル、$W(u)\delta_0=\delta_u$ です。無限個の非零係数を持つ $u$ の切断を $u_N$ とすれば $u_N\ne u$ なので

$$
\|(W(u_N)-W(u))\delta_0\|^2
=\|\delta_{u_N}-\delta_u\|^2=2.
$$

係数列はノルムで収束しても、作用素は強収束しません。非零 $u$ に対して $W(tu)\delta_0$ も $t\ne0$ なら $\delta_0$ と直交します。従って源微分の存在を Weyl の代数関係だけから推論することはできません。[AQFT6の規則的表現](../../../解析系/AQFT/AQFT6/index.md#def-aqft6-regular-representation) の強連続性は表現の追加条件です。次講で状態を選ぶ理由がここにあります。

## 4. 順序付けと等時刻の項

古典変数の積 $qp=pq$ を量子の積へ移す際には一つの選択が必要です。例えば二次の混合積を左右対称に取ると、片側だけの積との違いが定数になります。これは後続の場の積の規格化を調べるための有限モード模型です。

<a id="prop-aqg28-ordering"></a>

<!-- formal-statement-start -->
> **命題（二次混合積の対称化と接触項）**
> $\mathcal D_1=C_c^\infty(\mathbb R,\mathbb C)$ 上の $Q,P$ を第1節の作用素とする。対称化した積 $D=(QP+PQ)/2$ は $\mathcal D_1$ 上で対称で、

$$
D=QP-\frac{i\hbar}{2}1
=PQ+\frac{i\hbar}{2}1,\qquad
(D\psi)(x)=-i\hbar(x\psi'(x)+\psi(x)/2).
$$

> また $\mathcal D_1$ 上で $[D,Q]=-i\hbar Q$、$[D,P]=i\hbar P$ となる。
<!-- formal-statement-end -->

### 証明の見取り図

交換子の定数項を使って両順序の平均を計算します。次に三つの積の差を共通定義域上で取ります。

<!-- proof-start -->
### 証明

[有限正準モードの交換子](#prop-aqg28-finite-ccr)より $PQ=QP-i\hbar1$。代入して第一の式、$QP\psi=-i\hbar x\psi'$ から微分表示を得ます。ここでは空間座標が1個なので $\psi'(x)=d\psi/dx$ は第1節の $\partial_1\psi$ と同じです。共通定義域が保存されるので

$$
\langle\phi,QP\psi\rangle=\langle Q\phi,P\psi\rangle
=\langle PQ\phi,\psi\rangle
$$

となります。$PQ$ についても $QP$ と入れ替えた式が成立し、両式の平均で対称性が従います。積の交換子の恒等式 $[XY,Z]=X[Y,Z]+[X,Z]Y$ は、右辺を展開して中間の $XZY$ を相殺すれば得られます。これを共通定義域上で使うと

$$
[QP,Q]=Q[P,Q]=-i\hbar Q,\quad
[QP,P]=[Q,P]P=i\hbar P.
$$

定数項は可換なので $D$ でも同じです。
<!-- proof-end -->

実関数の試験ベクトル $\psi$ で $\|\psi\|=1$ なら $\int x\psi\psi'\,dx=-1/2$（$(x\psi^2)'=\psi^2+2x\psi\psi'$ を積分）です。従って $\langle\psi,QP\psi\rangle=i\hbar/2$、$\langle\psi,D\psi\rangle=0$ です。非対称な順序の期待値を実数と仮定してはいけません。

[源微分による挿入](../AQG27/index.md#prop-aqg27-source-derivative)の二次微分は通常の時間順序積です。一方、同時刻の二つの変形を一つの指数として扱う場合、$\exp(i(aQ+bP)/\hbar)$ の二次係数では $QP+PQ$ が現れます。この差を具体的に見るため、上の $W$ の関数表示

$$
W(a,b)\psi(x)=e^{iab/(2\hbar)}e^{iax/\hbar}\psi(x+b)
$$

を使います。$x,a$ を固定して $b$ を微分すると

$$
\partial_b W(a,b)\psi(x)
=e^{iab/(2\hbar)}e^{iax/\hbar}
\left(\frac{ia}{2\hbar}\psi(x+b)+\psi'(x+b)\right).
$$

続いて $x,b$ を固定して $a$ を微分し、原点 $(a,b)=(0,0)$ を代入すると

$$
\partial_a\partial_b W(0,0)\psi
=\frac{i}{2\hbar}\psi+\frac{ix}{\hbar}\psi'
=-\frac{1}{\hbar^2}D\psi.
$$

これに対し $M(a)T(b)$ の混合微分は $(ix/\hbar)\psi'=-QP\psi/\hbar^2$。差は $i\psi/(2\hbar)$ です。試験関数の支持と滑らかさによりこれらの微分は $L^2$ でも成立します。場の理論で点の積に現れる分布的接触項をこの定数だけで全て決定したとは言えません。論文付録C.2の処方は後続講で扱います。

## 5. なぜ全てを有界にできないか

有界な演算子だけで位置と運動量を直接実現できれば定義域は気にせず済みます。しかし非零の定数交換子はそれを許しません。

<a id="prop-aqg28-no-bounded-ccr"></a>

<!-- formal-statement-start -->
> **命題（有界な正準対の不可能性）**
> 非零Hilbert空間上の有界作用素 $A,B$ が $[A,B]=i\hbar1$（$\hbar>0$）を満たすことはない。
<!-- formal-statement-end -->

### 証明の見取り図

高い冪との交換子を計算すると、左辺は作用素ノルムで評価でき、右辺には次数が現れます。

<!-- proof-start -->
### 証明

積の交換子 $[A,XY]=[A,X]Y+X[A,Y]$ は展開により成立します。帰納法で

$$
[A,B^n]=ni\hbar B^{n-1}
$$

を得ます。実際 $n=1$ が仮定、$[A,B^{n+1}]=[A,B^n]B+B^n[A,B]=(n+1)i\hbar B^n$。もし $B^n=0$ となる正整数があれば最小の $n$ を取り、左辺が零なのに $ni\hbar B^{n-1}\ne0$ となって矛盾します。従って全ての $B^{n-1}$ は非零です。ノルムを取ると

$$
n\hbar\|B^{n-1}\|\le2\|A\|\|B^n\|
\le2\|A\|\|B\|\|B^{n-1}\|.
$$

正のノルムで割ると $n\hbar\le2\|A\|\|B\|$。右辺は固定値、左辺は任意に大きくなり矛盾します。
<!-- proof-end -->

従って有界な Weyl 演算子の代数を先に作り、規則的表現の上で必要な非有界作用素を扱うという順序には数学的な意味があります。有限次元の行列でも交換子の跡が零なので、非零の定数交換子を厳密に実現することはできません。

## 6. 演習

<a id="ex-aqg28-a01"></a>
### 演習 AQG28-A1：二つの添字
- Level: A
- 問題: $N=2$、$\psi\in\mathcal D_2$ とする。$[Q_1,P_2]\psi$ と $[Q_2,P_2]\psi$ を求めよ。

<!-- solution-start -->
**詳細解答。** $\partial_2(x_1\psi)=x_1\partial_2\psi$ なので前者は零。$\partial_2(x_2\psi)=\psi+x_2\partial_2\psi$ なので後者は $-i\hbar x_2\partial_2\psi+i\hbar(\psi+x_2\partial_2\psi)=i\hbar\psi$。
<!-- solution-end -->

<a id="ex-aqg28-a02"></a>
### 演習 AQG28-A2：Weyl位相
- Level: A
- 問題: $N=1,\hbar=1$、$a=2,b=3$ とする。$T(3)M(2)$ と $M(2)T(3)$ の比を計算せよ。

<!-- solution-start -->
**詳細解答。** 前者を $\psi$ に作用させると $e^{2i(x+3)}\psi(x+3)$、後者は $e^{2ix}\psi(x+3)$。位相の比は $e^{6i}$ です。
<!-- solution-end -->

<a id="ex-aqg28-a03"></a>
### 演習 AQG28-A3：乗算の定義域
- Level: A
- 問題: 最大乗算定義域で考える。$\psi(x)=(1+|x|)^{-2}$ が $L^2(\mathbb R)$ に属し、$Q\psi$ も $L^2$ に属することを確かめよ。$Q^2\psi$ はどうか。

<!-- solution-start -->
**詳細解答。** $\int_0^\infty (1+x)^{-4}dx=1/3$、左右を合わせて $2/3$。$x^2(1+x)^{-4}\le(1+x)^{-2}$ なので $Q\psi$ のノルム二乗は有限です。一方 $x^4(1+x)^{-4}$ は無限遠で1に収束し、その積分は発散するので $Q^2\psi\notin L^2$。一回の作用が可能でも二回可能とは限りません。
<!-- solution-end -->

<a id="ex-aqg28-a04"></a>
### 演習 AQG28-A4：有限モード係数
- Level: A
- 問題: $a=(1,2),b=(0,1),c=(3,0),d=(2,-1)$ とする。$C_2$ と交換子を求めよ。

<!-- solution-start -->
**詳細解答。** $a\cdot d=2-2=0$、$b\cdot c=0$。従って $C_2=0$、[有限切断の交換子](#prop-aqg28-cutoff-bracket)から交換子は共通定義域上で零です。
<!-- solution-end -->

<a id="ex-aqg28-b01"></a>
### 演習 AQG28-B1：尾部の評価
- Level: B
- 問題: $a_j=2^{-j},d_j=3^{-j},b=c=0$ とする。$C,C-C_N$ を求め、尾部評価と比較せよ。

<!-- solution-start -->
**詳細解答。** $a_jd_j=6^{-j}$ なので $C=(1/6)/(1-1/6)=1/5$、尾部は $6^{-N}/5$。$\|a_{>N}\|_2=2^{-N}/\sqrt3$、$\|d_{>N}\|_2=3^{-N}/\sqrt8$ なので積は $6^{-N}/\sqrt{24}$。$1/5\le1/\sqrt{24}$ だから [括弧の極限](#prop-aqg28-cutoff-bracket)の評価を満たします。
<!-- solution-end -->

<a id="ex-aqg28-b02"></a>
### 演習 AQG28-B2：交換子の帰納法
- Level: B
- 問題: $\mathcal D_1$ 上で $[Q,P^3]$ を展開せよ。有限行列で同じ定数交換子を実現できない理由も述べよ。

<!-- solution-start -->
**詳細解答。** [有限正準モードの交換子](#prop-aqg28-finite-ccr)と [積の交換子の法則](#prop-aqg28-no-bounded-ccr) の証明にある展開を共通定義域上で使います。

$$
[Q,P^2]=[Q,P]P+P[Q,P]=2i\hbar P.
$$

従って

$$
[Q,P^3]=[Q,P^2]P+P^2[Q,P]=3i\hbar P^2.
$$
有限行列では $\operatorname{Tr}(AB)=\sum_{j,k}A_{jk}B_{kj}=\operatorname{Tr}(BA)$ なので交換子の跡は零です。しかし非零の $N$ 次元行列では $i\hbar1$ の跡は $i\hbar N\ne0$ です（この $N$ は行列の次元です）。
<!-- solution-end -->

<a id="ex-aqg28-b03"></a>
### 演習 AQG28-B3：順序の違い
- Level: B
- 問題: $\mathcal D_1$ 上で $[D,Q^2]$ と $[D,P^2]$ を求めよ。ここで $D=(QP+PQ)/2$ とする。

<!-- solution-start -->
**詳細解答。** [対称化と接触項](#prop-aqg28-ordering)から $[D,Q]=-i\hbar Q,[D,P]=i\hbar P$。[積の交換子の法則](#prop-aqg28-no-bounded-ccr)の展開により

$$
[D,Q^2]=[D,Q]Q+Q[D,Q]=-2i\hbar Q^2,
$$

$$
[D,P^2]=[D,P]P+P[D,P]=2i\hbar P^2
$$

です。全作用素が $\mathcal D_1$ を保つので三重積も定義できます。
<!-- solution-end -->

<a id="ex-aqg28-c01"></a>
### 演習 AQG28-C1：位相極限と作用素極限
- Level: C
- 問題: $u=(a,0),v=(0,a)$、$a_j=2^{-j}$ とする。有限切断でのWeyl積の位相の極限を計算し、離散模型では $W(u_N)$ が $W(u)$ に強収束しないことを示せ。さらに非零 $u$ で源微分が $\delta_0$ 上に存在しないことを示せ。

<!-- solution-start -->
**詳細解答。** [二乗総和可能な源の括弧の極限](#prop-aqg28-cutoff-bracket)により

$$
C_N=\sum_{j=1}^N4^{-j}=\frac{1-4^{-N}}{3}.
$$

従って位相は $e^{-i(1-4^{-N})/(6\hbar)}$ から $e^{-i/(6\hbar)}$ へ収束します。

[AQFT6の有界な模型](../../../解析系/AQFT/AQFT6/index.md#prop-aqft6-twisted-translation)では

$$
W(u_N)\delta_0=\delta_{u_N},\qquad W(u)\delta_0=\delta_u.
$$

$u_N\ne u$ なので差のノルムは $\sqrt2$ のままです。さらに非零の実数 $t$ では $tu\ne0$ なので

$$
\left\|\frac{(W(tu)-1)\delta_0}{t}\right\|
=\frac{\sqrt2}{|t|}\longrightarrow\infty
\quad(t\to0).
$$

位相の極限だけでは強連続性も微分も保証しません。
<!-- solution-end -->

次講では、どの状態を選べば有限モードの内積が整合し、無限自由度の表現を組み立てられるかをGaussian状態で調べます。
