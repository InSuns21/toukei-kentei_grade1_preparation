# RHP7 算術的対象と評価写像

[RHP6の補助円分 CM数体の埋め込み](../RHP6/index.md#thm-rhp6-cyclotomic-cm)により、素数冪の情報を埋め込みのラベルに結び付ける準備ができました。次に、素数で割り切れる数をどこから取り出すかを考えます。整数係数の行列であれば、各成分の整除性を合成に移せます。しかし保型形式の空間では、そもそもどの格子を整数構造とするか、どの関数をどこで測るかが問題です。本講では、そのための空間と写像を組み立てます。

## 1. 数体の各埋め込みで内積を測る

$E/F$ を [CM数体](../RHP6/index.md#def-rhp6-cm-field) とその総実部分体の二次拡大とし、非自明な共役を $z\mapsto\bar z$ と書きます。$\Phi$ は複素共役で対となる埋め込みから一つずつ取った集合です。複素数上の内積を各埋め込みで比較したいので、最初から値を $E$ に持つ形式を使います。第二変数で線形、二変数を交換すると共役になる形式を考えます。非退化とは、すべての相手との値が零になるベクトルが零ベクトルに限られることです。これは [双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form) と同じ零ベクトルの判定条件ですが、Hermitian 形式では第一変数が共役線形であり、双線形形式そのものではありません。正定値性は別の条件であり、非退化性だけからは従いません。

<a id="def-rhp7-cm-hermitian"></a>

<!-- formal-statement-start -->
> **定義（CM数体上のHermitian空間）**
> $E/F$ を CM 二次拡大とする。有限次元 $E$ ベクトル空間 $X$ と写像 $h:X\times X\to E$ が、第二変数で $E$ 線形であり、
$$
h(y,x)=\overline{h(x,y)}
$$
> を満たし、すべての $y\in X$ について $h(x,y)=0$ ならば $x=0$ であるとき、$(X,h)$ を CM数体上のHermitian空間とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp7-cm-hermitian -->
**定義の確認**。 $E=\mathbb Q(i)$、$X=E^2$、$h(x,y)=\bar x_1y_1+2\bar x_2y_2$ とします。第二変数について任意の $a,b\in E$ と $y,z\in X$ に対し
$$
h(x,ay+bz)=a(\bar x_1y_1+2\bar x_2y_2)+b(\bar x_1z_1+2\bar x_2z_2).
$$
右辺は $ah(x,y)+bh(x,z)$ です。共役を取ると $h(y,x)$ になり、すべての $y$ で零なら $y=(1,0),(0,1)$ を入れて $\bar x_1=2\bar x_2=0$、従って $x=0$ です。
<!-- definition-example-end -->

第一変数は共役線形です。実際、共役対称性と第二変数の線形性により

$$
h(ax+bz,y)=\overline{a h(y,x)+b h(y,z)}
=\bar a h(x,y)+\bar b h(z,y).
$$

$n=\dim_E X$ とし、基底 $e_1,\ldots,e_n$ で $x=\sum_i x_i e_i$、$y=\sum_j y_j e_j$ と書きます。以下、座標は列ベクトル、上付き $T$ は転置、行列やベクトルのバーは成分ごとの共役とします。$J_{ij}=h(e_i,e_j)$ と置けば、

$$
h(x,y)=\sum_{i,j}\bar x_iJ_{ij}y_j=\bar x^TJy.
$$

共役対称性は $\bar J^T=J$ と同値です。非退化性は $J$ が可逆であることと同値です。実際、$h(x,e_j)=0$ が全ての $j$ で成立することは $\bar x^TJ=0$ と同値であり、$J$ が可逆なら $x=0$、非可逆なら非零の左零ベクトルを共役転置して反例を得ます。

各 $\tau\in\Phi$ で $J$ の成分を $\tau$ により複素数へ送り、同じ基底に対応する複素座標空間 $X_\tau=\mathbb C^n$ 上で形式を

$$
h_\tau(v,w)=\bar v^T\tau(J)w
$$

と定めます。CM 共役は $\tau(\bar a)=\overline{\tau(a)}$ を満たすため、$\tau(J)$ は複素 Hermitian 行列です。$\det \tau(J)=\tau(\det J)\ne0$ なので零固有値はありません。正・負の固有値の個数を符号数 $(r_\tau^+,r_\tau^-)$ とし、全埋め込みで $r_\tau^-=0$ の場合を総正定値とします。例えば $J=\operatorname{diag}(1,\sqrt2)$ を $E=\mathbb Q(i,\sqrt2)$ で考えると、$i\mapsto i$ の二つの埋め込みで符号数は $(2,0),(1,1)$ です。ある埋め込みで正定値でも十分ではありません。

$h$ を保つ可逆 $E$ 線形写像の群を $U(X)$ と表します。基底で行列 $g$ を用いると

$$
h(gx,gy)=\bar x^T\bar g^TJgy.
$$

全ての基底ベクトルの組を代入すれば、保存条件は $\bar g^TJg=J$ と同値です。例えば標準形式で座標を交換する行列はこの条件を満たします。正定値の場合でも有理点と整数格子を保つ元は区別します。

## 2. 双対で整数条件を表す

$O=\mathcal O_E$ を [数体の整数環](../../ANF/ANF1/index.md#def-anf1-ring-of-integers) とします。共役はモニック整数多項式の根を根へ送るので $\bar O=O$ です。全空間を張る有限生成の $O$ 部分加群を使うと、内積が整数環に入るという条件を一度に表せます。

<a id="def-rhp7-integral-dual"></a>

<!-- formal-statement-start -->
> **定義（Hermitian格子とその双対）**
> CM数体 $E$ 上の非退化Hermitian空間 $(X,h)$ と整数環 $O$ を取る。$X$ を $E$ 上で張る有限生成 $O$ 部分加群 $L$ を格子とし、その双対を
$$
L^\#=\{y\in X:h(x,y)\in O\ \text{for all }x\in L\}
$$
> とする。$L\subset L^\#$ なら整、$L=L^\#$ なら自己双対という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp7-integral-dual -->
**定義の確認**。 $E=\mathbb Q(i)$ なら [二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) により $O=\mathbb Z[i]$。$X=E$、$h(x,y)=\bar xy$、$L=O$ は $1$ で生成され $E$ を張ります。$h(1,y)=y$ から双対の元は $O$ に属し、逆に $y\in O$ なら全 $x\in O$ で $\bar xy\in O$。従って $L=L^\#=O$ です。
<!-- definition-example-end -->

一般の格子は自由とは限りません。ここでは $X$ の $E$ 基底がそのまま $L$ の $O$ 基底にもなる場合（座標で $L=O^n$ となる自由格子）の判定法を確立します。$GL_n(O)$ は $O$ 成分の正方行列のうち、逆行列も $O$ 成分となるものの群です。

<a id="thm-rhp7-dual-matrix"></a>

<!-- formal-statement-start -->
> **命題（自由格子の双対の行列表示）**
> CM数体 $E$ の整数環を $O$ とし、非退化Hermitian空間の $E$ 基底で $L=O^n$、形式の行列を $J$ とする。このとき
$$
L^\#=J^{-1}O^n.
$$
> $L$ が整であることは $J$ の全成分が $O$ に属することと同値である。さらに自己双対であることは $J\in GL_n(O)$ と同値である。
<!-- formal-statement-end -->

### 証明の見取り図

すべての格子元との内積が整である条件を、基底との内積の条件に置き換えます。自己双対性には行列の成分だけでなく逆行列の成分の整性も必要です。

<!-- proof-start -->
### 証明

[Hermitian格子とその双対](#def-rhp7-integral-dual) の定義と第1節の基底表示から $h(e_i,y)=(Jy)_i$ なので、双対の条件から $Jy\in O^n$ が従います。逆に $Jy\in O^n$ なら任意の $x\in O^n$ について $\bar x^TJy$ は $O$ の元の積の和だから整です。$J$ は可逆なので結論の式を得ます。

$L\subset L^\#$ は $JO^n\subset O^n$ と同値で、これは各列が $O^n$ に入ることです。また $L=L^\#$ は $JO^n=O^n$ と同値です。等号なら各 $e_i$ の逆像 $J^{-1}e_i$ が $O^n$ に属するので $J^{-1}$ の成分も整です。逆に $J,J^{-1}$ が整なら二方向の包含が成立します。$GL_n(O)$ はちょうどこのような行列全体です。
<!-- proof-end -->

例えば [自由格子の双対の行列表示](#thm-rhp7-dual-matrix) を $J=\operatorname{diag}(1,2)$ に適用すると、双対は $O\oplus\frac12 O$。整ですが自己双対ではありません。$J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ は $J^{-1}=J$ なので自己双対ですが、固有値は $1,-1$ で正定値ではありません。この形式を持つ二次元空間を双曲平面と呼び、後で符号数を調節するために用います。

## 3. 格子を有限個の類として扱う

同じ空間に入る二つの格子が等長写像で移り合うなら、その格子から作った量を同一視できます。有限素点 $v$ では $E$ をその素点の付値で完備化した体 $E_v$、整数環を対応する局所整数環 $O_v$ とし、格子の係数を局所整数環へ広げたものを $L_v$ と書きます。共役が二素点を交換する場合は共役の対をまとめて扱います。すなわち $v,\bar v$ の組では係数を $E_v\times E_{\bar v}$ に広げ、共役は二因子を交換するものとして形式を比較します。全ての有限素点で等長な格子の集まりを同じ種（genus）とします。大域的な等長性まで従うとは限りません。

<a id="def-rhp7-class-set"></a>

<!-- formal-statement-start -->
> **定義（定値Hermitian格子の類集合）**
> 総正定値のHermitian空間 $X$ に自己双対格子の一つの種 $\mathcal G$ を選ぶ。等長群 $U(X)$ の作用による類集合（同じ軌道を一つの元とする集合）と格子の安定化群を
$$
Z(X)=U(X)\backslash\mathcal G,\qquad
\Gamma_L=\{g\in U(X):gL=L\}
$$
> とする。必要なら格子に標識を追加し、等長写像にもその標識の保存を要求する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp7-class-set -->
**定義の確認**。 $E=\mathbb Q(i)$、$X=E$、$h(x,y)=\bar xy$、$L=O$ を含む種を取ります。[Hermitian格子とその双対の定義例](#def-rhp7-integral-dual) で自己双対性を確認しました。唯一の共役対の代表埋め込みでは $h(x,x)=|x|^2$ が非零の $x$ に対して正なので総正定値です。

$U(X)$ の元は $u\in E^\times$ による倍写像です。格子を保つ等長写像であるための条件は

$$
u\bar u=1,\qquad u,u^{-1}\in O.
$$

従って整数 $a,b$ を使って $u=a+bi$ と書くと、

$$
a^2+b^2=1.
$$

整数の平方は非負なので、一方が1、他方が0です。逆に得られる四つの単元はすべて等長性と格子保存の条件を満たします。従って $[L]\in Z(X)$ で、

$$
\Gamma_L=\{1,-1,i,-i\},\qquad |\Gamma_L|=4.
$$
<!-- definition-example-end -->

レベルとはここでは合同条件を指定する追加データです。例えば $L/3L$ で $1$ の剰余類を標識にすると、保存条件は $u\equiv1\bmod3O$。上の四元でこれを満たすのは1だけです。格子は同じでも安定化群が変わります。これは保型形式で右不変性を指定する [レベル部分群](../../AFR/AFR15/index.md#def-afr15-level) と同じく、局所の合同情報を記録する仕組みです（群は異なります）。

<a id="thm-rhp7-finite-stabilizer"></a>

<!-- formal-statement-start -->
> **命題（総正定値格子の安定化群の有限性）**
> CM数体 $E$ 上の総正定値Hermitian空間の格子 $L$ に対し、$L$ を保つ等長写像の群 $\Gamma_L$ は有限である。標識も保つ部分群は有限である。
<!-- formal-statement-end -->

### 証明の見取り図

各埋め込みで同時に長さを測ると有界な整数ベクトルは有限個です。格子の基底の像の候補を数えます。

<!-- proof-start -->
### 証明

$[E:\mathbb Q]=2s$、$\dim_E X=n$ とします。[整数環の有限生成性と整数基底](../../ANF/ANF1/index.md#thm-anf1-integral-basis) により $O$ は有限生成自由 $\mathbb Z$ 加群です。

$L$ の有限個の $O$ 生成元の座標の分母を共通の正整数 $D$ で払えば、
$$
L\subset D^{-1}O^n.
$$
整数基底を $b_1,\ldots,b_{2s}$、全埋め込みを $\sigma_1,\ldots,\sigma_{2s}$ とし、$C_{ij}=\sigma_i(b_j)$ と置きます。[埋め込みによる跡・ノルムの公式](../../ANF/ANF2/index.md#thm-anf2-embedding-formulas)から
$$
(C^TC)_{ij}=\sum_{\ell=1}^{2s}\sigma_\ell(b_i b_j)
=\operatorname{Tr}_{E/\mathbb Q}(b_i b_j).
$$
右辺は [整数のトレースとトレース形式の非退化性](../../ANF/ANF1/index.md#lem-anf1-integral-trace) の跡双線形形式の行列です。整数基底は $\mathbb Q$ 基底でもあるので、もしこの有理行列の核に非零の有理列 $(q_j)_j$ があれば、$x=\sum_j q_j b_j\ne0$ に対して全ての $i$ で

$$
\operatorname{Tr}_{E/\mathbb Q}(b_i x)=0
$$

となります。線形性から全ての $y\in E$ に対しても跡が零となり、非退化性に反します。従って跡行列は可逆であり、

$$
0\ne\det(C^TC)=(\det C)^2
$$

から $C$ も可逆です。

各共役対の二行を和の半分と差の $2i$ 分の1に変える可逆な行操作で、実部・虚部からなる実正方行列を得ます。この行列も可逆なので、$O$ の埋め込み像は $\mathbb Z^{2s}$ の可逆実線形像となり離散です。

従って $L$ の埋め込み像は離散です。全埋め込みで正定値なので
$$
\|x\|^2=\sum_{\tau\in\Phi}h_\tau(x_\tau,x_\tau)
$$
は実 $2sn$ 次元空間の正定値ノルムの二乗です。埋め込みを実部・虚部に分けた可逆実行列を各座標に適用すると、$D^{-1}O^n$ は $\mathbb Z^{2sn}$ の可逆実線形像になります。正定値ノルムで有界な球の逆像も有界なので、その中の整数座標は各成分が有限個の整数に限られます。従って球内の格子点は有限個です。

$L$ の $O$ 生成元を $v_1,\ldots,v_\ell$ とします。等長写像 $g$ は各 $v_i$ を同じ長さの格子点に送るので、像の候補は有限個です。生成元は $X$ を張るため、その像で $g$ は一意に定まり、群は有限です。
<!-- proof-end -->

安定化群の有限性だけから類集合の有限性は従いません。Rubinstein v2 §III.10 の引用 C5 は、固定した種の類数が有限であるという大域的結果です。本講の以下では $Z(X)$ が有限である場合を入力とし、その上の計算を証明します。

幾何学的には、適切な CM アーベル多様体 $A_0$ が選ばれたとき、格子 $L$ に対応する $L\otimes_O A_0$ を用いて零次元の Shimura集合として読むことができます。テンソルによる多様体の構成・偏極の存在はここでは入力です。

## 4. 重み付き形式と有限核

格子の類だけに複素数を付けるのではなく、格子を変換したときに値も変換するようにします。各埋め込みのユニタリ群の積を $U_\infty=\prod_{\tau\in\Phi}U(X_\tau)$ とし、有限次元複素内積空間 $W$ 上のユニタリ表現 $\rho$（群の積を写像の合成へ送り、内積を保つ作用）を一つ取ります。この表現の選択が重みです。

<a id="def-rhp7-weighted-forms"></a>

<!-- formal-statement-start -->
> **定義（格子類上の重み付き形式）**
> 総正定値Hermitian空間の格子の種 $\mathcal G$ と $U_\infty$ のユニタリ表現 $\rho$ を取る。$g\in U(X)$ の無限成分を $g_\infty$ とする。写像 $\phi:\mathcal G\to W$ が
$$
\phi(gL)=\rho(g_\infty)\phi(L)
$$
> を満たすとき、重み $\rho$ の形式とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp7-weighted-forms -->
**定義の確認**。 前節の $L=O$ の一つの類に制限し、$W=\mathbb C$、$\rho(u)=u^4$ とします。これは積を保ち $|u|=1$ なら絶対値を保ちます。$\Gamma_L$ の全元で $u^4=1$ なので $\phi(gL)=g^4$ は代表元によらず定まります。実際、$g'L=gL$ なら $g^{-1}g'\in\Gamma_L$ で $(g')^4=g^4$。さらに $\phi(agL)=(ag)^4=a^4\phi(gL)$ です。
<!-- definition-example-end -->

<a id="thm-rhp7-class-values"></a>

<!-- formal-statement-start -->
> **命題（重み付き形式の固定部分空間表示）**
> 総正定値Hermitian空間の格子の種に有限個の類があるとし、代表を $L_1,\ldots,L_c$ とする。$U_\infty$ のユニタリ表現 $\rho$ の表現空間を $W$、[格子類上の重み付き形式](#def-rhp7-weighted-forms) の空間を $S_\rho$ とする。各安定化群の作用で固定される部分空間を $W^{\Gamma_{L_i}}$ とすると、次の写像は複素線形同型である。
$$
S_\rho\longrightarrow\bigoplus_{i=1}^c W^{\Gamma_{L_i}},
\qquad \phi\longmapsto(\phi(L_i))_i.
$$
<!-- formal-statement-end -->

### 証明の見取り図

代表格子での値は任意には選べず、その格子を動かさない変換で固定される必要があります。

<!-- proof-start -->
### 証明

$\gamma\in\Gamma_{L_i}$ なら $\phi(L_i)=\phi(\gamma L_i)=\rho(\gamma_\infty)\phi(L_i)$。よって写像の値は固定部分空間に入ります。また任意の格子は $gL_i$ と書けるため、代表での値がすべて零なら $\phi$ は零です。

逆に固定ベクトル $w_i$ を与え、$\phi(gL_i)=\rho(g_\infty)w_i$ と定めます。$gL_i=g'L_i$ なら $g^{-1}g'\in\Gamma_{L_i}$ なので
$$
\rho(g'_\infty)w_i
=\rho(g_\infty)\rho((g^{-1}g')_\infty)w_i
=\rho(g_\infty)w_i.
$$
従って定義は一意で、群の積を保つことから変換則も成立します。これで逆写像が得られました。
<!-- proof-end -->

表現空間 $W$ の内積を第一変数共役線形とします。[安定化群の有限性](#thm-rhp7-finite-stabilizer) により分母は有限な正整数です。次の式で定める形式
$$
\langle\phi,\psi\rangle
=\sum_i\frac{\langle\phi(L_i),\psi(L_i)\rangle_W}{|\Gamma_{L_i}|}
$$
は代表元に依存しない正定値内積です。実際、代表を $gL_i$ に変えると安定化群は共役群になり位数は等しく、分子は $\rho(g_\infty)$ のユニタリ性で不変です。各項は内積の共役対称性と線形性を保ち、$\phi=\psi$ の場合の各項は非負です。和が零なら各代表での値が零であり、[固定部分空間表示](#thm-rhp7-class-values) の単射性から $\phi=0$ です。例えば上の階数1の重み4の形式で値 $2$ なら、その一つの類からのノルム二乗への寄与は $|2|^2/4=1$。重み1なら $i$ が固定条件を破り、この類で値は零です。

一般の重みを指定する方法の一つは、各埋め込みに整数列 $\lambda_\tau=(\lambda_{\tau,1},\ldots,\lambda_{\tau,n})$ を対応させる既約表現（非零の真の不変部分空間を持たない表現）を選ぶことです。ここでは表現の存在・分類を用いず、次の具体例で重みの数と次数の関係を見ます。

$U(n)$ を標準複素内積の保存群とします。次数 $a\ge0$ の斉次多項式 $P$ に対し、変数 $z$ を行ベクトルとして作用を定めます。

$$
(\rho(g)P)(z)=P(zg).
$$

対角行列 $g=\operatorname{diag}(g_1,\ldots,g_n)$ の作用を単項式で計算すると、

$$
\prod_{i=1}^n(z_i g_i)^{d_i}
=\left(\prod_{i=1}^n g_i^{d_i}\right)\prod_{i=1}^n z_i^{d_i}.
$$

従って、各対角成分に対応する指数が $d_i$ であり、その和 $\sum_i d_i=a$ が次数です。研究資料の大きな重みはこのような高次数成分を選ぶ役割を持ちます。

二つの類集合を結ぶには、[重み付き形式の固定部分空間表示](#thm-rhp7-class-values) に従って、各代表の固定部分空間を入力・出力の成分とし、類の組ごとに線形作用素を配置します。核はここでは線形写像の成分を指し、線形写像の零点集合 $\ker$ とは別の意味です。

<a id="def-rhp7-finite-kernel"></a>

<!-- formal-statement-start -->
> **定義（有限類集合間の核写像）**
> 有限類集合の代表 $L_i$ と $L'_j$、それぞれの固定部分空間 $W_i,W'_j$ を取る。各組に線形写像 $K_{ji}:W_i\to W'_j$ を与える。核写像 $\Theta:\bigoplus_i W_i\to\bigoplus_j W'_j$ を
$$
(\Theta\phi)_j=\sum_i\frac{K_{ji}\phi_i}{|\Gamma_{L_i}|}
$$
> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp7-finite-kernel -->
**定義の確認**。 始域の二つの固定空間、終域の一つの固定空間を全て $\mathbb C$ とする有限集合の模型で、位数を $2,4$、核を $K_{11}=6,K_{12}=4$ とします。各核は複素数倍で線形で、終域の固定空間に入ります。

入力 $(2,3)$ に対して
$$
\Theta(2,3)=6\cdot2/2+4\cdot3/4=9.
$$
一般の入力に対して $\Theta(x,y)=3x+y$ です。従って
$$
\Theta(ax+bu,ay+bv)=a(3x+y)+b(3u+v).
$$
これで線形性も確認できます。
<!-- definition-example-end -->

実際の theta 核は任意の数ではなく、二格子の組から作った theta 関数の原点での高次係数に由来します。次節でその係数を読む操作を確認します。

## 5. 高次の係数を取り出す

変数 $z=(z_1,\ldots,z_d)$、非負整数の組 $\alpha=(\alpha_1,\ldots,\alpha_d)$ に対し $z^\alpha=\prod_i z_i^{\alpha_i}$、$|\alpha|=\sum_i\alpha_i$、$\alpha!=\prod_i\alpha_i!$ と書きます。原点の近くの関数の高次の消え方を扱うには、一定次数までの係数をまとめて保持します。形式的冪級数とは係数の族を記号的な和として扱うもので、ここでは収束を仮定しません。二つの級数の次数 $N$ 以下の係数がすべて一致するとき、同じジェットとみなします。

<a id="def-rhp7-jet"></a>

<!-- formal-statement-start -->
> **定義（形式的Taylorジェット）**
> 体 $k$ 上の $d$ 変数形式的冪級数 $f=\sum_\alpha c_\alpha z^\alpha$ と非負整数 $N$ に対し、次数 $N$ 以下のジェットを
$$
j^Nf=\sum_{|\alpha|\le N}c_\alpha z^\alpha
$$
> とする。差が次数 $N+1$ 以上の項だけからなる二つの級数を同一視した剰余類としても表せる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp7-jet -->
**定義の確認**。 $f=1+2z+3w+4zw+5z^3$ に $N=2$ を指定します。$1,z,w,zw$ の全次数は $0,1,1,2$、$z^3$ は3なので $j^2f=1+2z+3w+4zw$。差 $5z^3$ は次数3以上であり、定義の剰余類の条件も満たします。
<!-- definition-example-end -->

標数0では形式的偏微分（他の変数を固定し、単項式ごとに微分する操作）から係数を読み取れます。$\partial_{z_i}=\partial/\partial z_i$、$\partial^\alpha=\partial_{z_1}^{\alpha_1}\cdots\partial_{z_d}^{\alpha_d}$ とします。$0$ 回の微分は恒等操作、$f(0)$ は定数項を取る操作です。

$$
\partial^\alpha f(0)=\alpha!c_\alpha.
$$

各変数の微分を $\alpha_i$ 回施すと $z_i^{\beta_i}$ は $\beta_i<\alpha_i$ なら零、$\beta_i>\alpha_i$ なら原点で零、$\beta_i=\alpha_i$ なら $\alpha_i!$ になるためです。係数と微分値の整除性を混同できません。例えば $f(z)=z^p$ で素数 $p$ に対し係数は1、$p$ 階微分値は $p!$ で $p$ の倍数です。

原典の幾何的構成では格子 $L,L'$ の間の $O$ 線形写像の加群から CM アーベル多様体を作り、適切に正規化された theta 関数を選びます。Adriazola 固定版 §7.1 はこの加群に分数イデアルによる補正を施し、各複素埋め込みで行列空間へ移して theta 関数の周期格子を作ります。例えば自由標準格子 $L=O^n,L'=O^{n'}$ の間の写像は、基底の像が任意の $O$ 係数列となるので $n'\times n$ の $O$ 係数行列と同一視できます。実際の補正後の周期格子の自己双対性と核の変換則は別の証明責務です。そのジェットの重み成分を $K_{ji}$ に対応させます。重み成分への射影、正規化、整性は追加の数学的入力であり、ジェットを定義しただけでは成立しません。

## 6. 二つの空間鎖と周期

Rubinstein v2 §III.10 と Arakelov 補足 §3 の構成の階数を読みます。初期の正定値空間の階数を $k$、反復回数を偶数 $m\ge2$、各段の増分のための正の奇数を $t$、$r=k+m-1$ とします。以下で二種類の鎖の階数をそれぞれ計算します。

<a id="thm-rhp7-rank-chain"></a>

<!-- formal-statement-start -->
> **命題（二つの空間鎖の次元差）**
> 正整数 $k,t$ と偶数 $m\ge2$ に対し $r=k+m-1$ と置く。同じ CM数体上の Hermitian 空間 $X_j,Y_j$ の次元が、整数 $0\le j\le m$ でそれぞれ $k+j(t+1)$、$r+jt$ とする。このとき
$$
\dim Y_j-\dim X_j=m-1-j.
$$
> $Y_0$ が総正定値 $X_0$ と $m/2-1$ 個の双曲平面と全埋め込みで負定値の一次元空間の直交和なら、各無限素点での符号数は $(k+m/2-1,m/2)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

二つの増分の差は1です。初期には差が $m-1$ であり、一段進むごとに一つずつ縮みます。

<!-- proof-start -->
### 証明

$$
\begin{aligned}
\dim Y_j-\dim X_j
&=r+jt-k-j(t+1)\\
&=(k+m-1)-k-j\\
&=m-1-j.
\end{aligned}
$$

双曲平面の行列は $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ で固有値 $1,-1$、負の直線は負固有値一つです。直交和の行列はブロック対角なので正の個数は $k+(m/2-1)$、負の個数は $(m/2-1)+1=m/2$。合計は $k+m-1=r$ です。
<!-- proof-end -->

例えば $k=6,m=2,t=3$ なら $X_j$ の階数は $6,10,14$、$Y_j$ は $7,10,13$。$Y_0$ の符号数は $(6,1)$。最後は $Y_m$ が $X_m$ より1次元小さくなります。これらは次元の整合条件であって、等長埋め込みの存在までは示しません。

$X_j$ の側は定値の類集合上の形式の鎖で、核写像を合成します。一方、$Y_j$ の側では定値の最上段から非定値の $Y_0$ のカスプ形式空間へ theta 持ち上げを繰り返します。[大域theta持ち上げ](../../AFR/AFR20/index.md#def-afr20-global-theta-lift) の共役の取り方によって個々の写像は共役線形にもなるため、以下では必要な共役空間を取り、線形写像として記述します。

$U$ を平行移動の有限ラベル集合、$u\in U$ に対応する重み・レベルの試験形式の空間を $N_u$ とします。最上段の定値側の形式の空間を $M_{\mathbb K}$、カスプ形式の空間を $S$ とし、theta 鎖の合成を $D:M_{\mathbb K}\to S$ と書きます。$\mathbb K$ は共通の係数体です。

試験形式側では $N_u$ から最上段の試験形式空間 $V_u$ まで、[有限類集合間の核写像](#def-rhp7-finite-kernel) を順に合成します。右端の $\Theta_0$ から作用させます。

$$
T_u=\Theta_{m-1}\cdots\Theta_0:N_u\to V_u.
$$

ペアリングとは二つのベクトルからスカラーを作る写像です。最上段では双線形ペアリング $P:V_u\times M_{\mathbb K}\to\mathbb K$ を使います。ここでは第一・第二変数とも線形とし、Hermitian 内積を使う場合は第一変数を共役空間へ移します。類集合の模型では、$Y_m$ の格子 $L''$ に対応する $X_m$ の格子 $L''\perp Oz$ が与えられれば、試験形式の値をそこで評価して $F(L'')$ と組み合わせ、安定化群の逆位数を掛けて足します。これは [周期積分](../../AFR/AFR21/index.md#def-afr21-period) の有限和版です。

評価したいのは $f=D(F)$ であり、持ち上げ $F$ 自体ではありません。まず $N_u^\vee=\operatorname{Hom}_{\mathbb K}(N_u,\mathbb K)$ を試験形式に線形汎関数を対応させる双対空間として、
$$
\widetilde e_u(F)(\phi)=P(T_u\phi,F)
$$
と置きます。右辺は $\phi$ について線形なので $N_u^\vee$ の元です。次に、同じ $f$ を与える $F$ のどれを選んでも結果が等しいかを調べます。

<a id="thm-rhp7-descend"></a>

<!-- formal-statement-start -->
> **定理（評価の持ち上げ独立性）**
> 体 $\mathbb K$ 上の有限次元空間 $M_{\mathbb K},S,V$ と全射線形写像 $D:M_{\mathbb K}\to S$、線形写像 $A:M_{\mathbb K}\to V$ を取る。$A=e\circ D$ を満たす線形写像 $e:S\to V$ が存在するための必要十分条件は
$$
\ker D\subset\ker A
$$
> である。このとき $e$ は一意である。
<!-- formal-statement-end -->

### 証明の見取り図

同じ $f$ に写る二つの持ち上げの差は $D$ の核に属します。この差を $A$ が消すことが必要かつ十分です。

<!-- proof-start -->
### 証明

$A=eD$ が成立すれば $D(F)=0$ のとき $A(F)=e(0)=0$ です。逆に核の包含を仮定し、全射性から任意の $f\in S$ に対し $D(F)=f$ となる $F$ を取って $e(f)=A(F)$ とします。別の $F'$ でも $D(F-F')=0$ だから $A(F-F')=0$、従って $A(F)=A(F')$ です。

$f_1=D(F_1),f_2=D(F_2)$ と係数 $a,b\in\mathbb K$ を取れば $D(aF_1+bF_2)=af_1+bf_2$。持ち上げの独立性と $A$ の線形性から
$$
e(af_1+bf_2)=aA(F_1)+bA(F_2)
=ae(f_1)+be(f_2)
$$
となります。$eD=A$ は定義で成立し、全射性から他の候補も全ての $f$ で同じ値を取ります。
<!-- proof-end -->

たとえば $D(x,y)=x+y$、$A(x,y)=3x+3y$ なら $e(s)=3s$。$A(x,y)=3x$ に変えると $(1,-1)$ が $D$ の核にあるのに $A(1,-1)=3$ なので失敗します。

原典では $D$ の全射性（基底問題）と、周期の一致
$$
P(T_u\phi,F)=B_u(\phi,D(F))
$$
を入力にします。$B_u:N_u\times S\to\mathbb K$ は下段の Bessel 型周期を表す双線形ペアリングとして扱います。$D(F)=0$ なら右辺は零なので、任意の試験形式 $\phi$ について
$$
\widetilde e_u(F)(\phi)=0.
$$
従って [評価の持ち上げ独立性](#thm-rhp7-descend) により評価は
$$
e_u:S\to N_u^\vee
$$
に降ります。

[seesaw identity](../../AFR/AFR21/index.md#thm-afr21-seesaw-identity) は整合する核と絶対可積分性の下で二つの周期を比較する機構です。ただし今回の全鎖に必要な一致と全射性は別途確立すべき入力です。

$m=2$ の幾何的な点評価の解釈を、一般の $m$ で正則関数の値を取るだけの操作へ置き換えてはいけません。

## 7. 整数構造と評価の利得

$O'$ を共通の係数数体 $\mathbb K$ の整数環とし、$M\subset M_{\mathbb K}$ を全体を張る有限生成 $O'$ 加群とします。試験形式の整数格子（有限生成で $N_u$ を張る $O'$ 部分加群）を $N\subset N_u$ と置き、値の格子を $N^\vee_{O'}=\{\ell\in N_u^\vee:\ell(N)\subset O'\}$ とします。幾何側の整数構造は $M$ にあり、カスプ形式側の整数構造はその像 $R=D(M)$ として導入します。$D$ が $\mathbb K$ 線形かつ全射なので $R$ は有限生成で $S$ を張ります。

<a id="thm-rhp7-integrality"></a>

<!-- formal-statement-start -->
> **命題（評価像の整除性の合成）**
> 数体 $\mathbb K$ と整数環 $O'$、有限次元 $\mathbb K$ 空間 $M_{\mathbb K},S$ の間の全射線形写像 $D$ を取る。$M\subset M_{\mathbb K}$ を格子とする。有限次元 $\mathbb K$ 空間 $V_0,\ldots,V_m$ と線形写像 $T_j:V_j\to V_{j+1}$（$0\le j<m$）を取る。各 $V_j$ を張る有限生成 $O'$ 部分加群（格子）を $N_j$ とし、$N_0=N$、$T=T_{m-1}\cdots T_0$ とする。非零 $a_j\in O'$ について
$$
T_j(N_j)\subset a_jN_{j+1}
$$
> と仮定する。双線形ペアリング $P:V_m\times M_{\mathbb K}\to\mathbb K$ は $P(N_m,M)\subset O'$ を満たし、$F\mapsto P(T\,\cdot,F)$ が $D$ の核を消すとする。値の格子を
$$
N^\vee_{O'}=\{\ell\in V_0^\vee:\ell(N)\subset O'\}
$$
> とする。このとき $R=D(M)$ 上に誘導される評価 $e$ は
$$
e(R)\subset \left(\prod_{j=0}^{m-1}a_j\right)N^\vee_{O'}
$$
> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

各段で割れる因子を合成すると積になります。その後、整数値のペアリングによって試験形式上の整数値線形汎関数からなる値の格子へ移し、持ち上げ独立性を使います。ここでの双対は係数体上の線形汎関数で定義しており、実 Euclid 空間で内積により定義する双対とは設定が異なります。

<!-- proof-start -->
### 証明

$\phi\in N$ を取り、$T_0\phi=a_0\phi_1$ と書きます。$\phi_1\in N_1$ なので $T_1\phi_1=a_1\phi_2$、線形性により $T_1T_0\phi=a_0a_1\phi_2$ です。一般に $T_{j-1}\cdots T_0\phi=(\prod_{i=0}^{j-1}a_i)\phi_j$ なら、$T_j\phi_j=a_j\phi_{j+1}$ と線形性から次段でも同じ形になります。この帰納法により
$$
T\phi=c\phi_m,\qquad
c=\prod_{j=0}^{m-1}a_j,\quad \phi_m\in N_m
$$
を得ます。$f\in R$ なら $F\in M$ で $D(F)=f$ となるものを取れます。[評価の持ち上げ独立性](#thm-rhp7-descend) から $e(f)(\phi)=P(T\phi,F)$。双線形性と整数値の条件により
$$
c^{-1}e(f)(\phi)=P(\phi_m,F)\in O'.
$$
任意の $\phi\in N$ で成立するので $c^{-1}e(f)\in N^\vee_{O'}$。従って主張の包含が成立します。
<!-- proof-end -->

この論証は利得を足し合わせる仕組みです。例えば整数格子で各段の因子が $p^2,p^3$ なら合成は $p^5$ の倍数です。ただし有限類集合の核には $|\Gamma_L|^{-1}$ が現れます。例えば位数2の類で核の係数が2なら、実際の行列成分は1であり、2での整除性は残りません。正規化後の核写像について包含を証明する必要があります。

原典の役割を区別しておきます。

| データ | 構成での役割 | 本講で確立したこと |
| --- | --- | --- |
| CM体と埋め込み | 素点・重みのラベル | RHP6の結果を使用 |
| Hermitian空間・格子 | 局所の整性と無限素点の符号 | 自由格子の双対判定・安定化群有限性 |
| 重み・レベル・類集合 | 形式の始域と終域を指定 | 固定空間表示・有限核の計算 |
| 二つの鎖、平行移動 $u$ | 異なる試験形式と周期を選択 | 階数差・評価の降下条件 |
| theta 核の正規化と周期の一致 | 評価の実在と整除性 | 条件付きの合成則 |
| 全ラベル・全スケールでのデータ供給 | 主不等式への適用 | 後続で扱う入力 |

Arakelov 補足 §3 の基底問題・seesaw の仮定、Rubinstein v2 §III.10 の構成仮定は、表のデータが同時に選べることを要求しています。本講の小さい行列例はその仮定を証明するものではありません。RHP8以降で実際の局所係数の利得を調べ、後半で階数・高さ・分母の損失と組み合わせます。

## 8. 演習

### Level A：定義と計算

<a id="ex-rhp7-a1"></a>

#### A1. Hermitian格子の双対の計算

$E=\mathbb Q(i)$、$O=\mathbb Z[i]$、$L=O^2$、$J=\operatorname{diag}(2,3)$ とする。$L^\#$ を求め、$L$ が整か自己双対か判定せよ。

- Level: A
- ID: RHP7-A1

<!-- solution-start -->
**詳細解答。** [自由格子の双対の行列表示](#thm-rhp7-dual-matrix)で $J^{-1}=\operatorname{diag}(1/2,1/3)$。従って
$$
L^\#=(\tfrac12 O)\oplus(\tfrac13 O).
$$
任意の $a,b\in O$ で $J(a,b)^T=(2a,3b)^T\in O^2$ なので $L\subset L^\#$。しかし $(1/2,0)\in L^\#\setminus L$ であり自己双対ではありません。
<!-- solution-end -->

<a id="ex-rhp7-a2"></a>

#### A2. 埋め込みごとの符号

$E=\mathbb Q(i,\sqrt2)$、$J=\operatorname{diag}(1,\sqrt2)$ とする。$i$ を $i$ に送る二つの埋め込みで符号数を求め、総正定値か判定せよ。

- Level: A
- ID: RHP7-A2

<!-- solution-start -->
**詳細解答。** $\sqrt2$ の像は $\sqrt2,-\sqrt2$。それぞれ対角行列の固有値は $(1,\sqrt2)$ と $(1,-\sqrt2)$ です。符号数は $(2,0),(1,1)$。後者で第二基底ベクトルの値が負になるため総正定値ではありません。
<!-- solution-end -->

<a id="ex-rhp7-a3"></a>

#### A3. 重みとレベル

$E=\mathbb Q(i)$、$L=\mathbb Z[i]$、$h(x,y)=\bar xy$ とする。標識なしの場合と、法3で $1$ の剰余類を固定する標識付きの場合について、重み $\rho(u)=u^2$ の形式の次元を求めよ。ただしそれぞれ指定した一つの類だけを扱う。

- Level: A
- ID: RHP7-A3

<!-- solution-start -->
**詳細解答。** 等長写像は $z\mapsto uz$、$u\in O^\times$、$\bar uu=1$。$u=c+di$ と書くと $c^2+d^2=1$ なので $u\in\{1,-1,i,-i\}$。重み2では $i^2=-1$ だから固定ベクトルは0です。標識付きでは $u\equiv1\bmod 3O$ が必要。$-2,i-1,-i-1$ はどれも $3O$ に属さず、$u=1$ のみ。従って固定条件が消えて次元は1です（[重み付き形式の固定部分空間表示](#thm-rhp7-class-values)）。
<!-- solution-end -->

<a id="ex-rhp7-a4"></a>

#### A4. ジェットと核の成分

$F(z,w)=1+2z-3w+4z^2+5zw+6w^3$ の全次数2以下のジェットを求め、$\partial_z\partial_w F(0,0)$ と $\partial_z^2F(0,0)$ を求めよ。

- Level: A
- ID: RHP7-A4

<!-- solution-start -->
**詳細解答。** [形式的Taylorジェット](#def-rhp7-jet) の定義に従い、全次数3の項 $6w^3$ だけを捨てます。従って
$$
j^2F=1+2z-3w+4z^2+5zw.
$$
$\partial_z$ は $w$ を固定して $z$ で微分し、$\partial_w$ は $z$ を固定して $w$ で微分します。実際、

$$
\begin{aligned}
\partial_w F&=-3+5z+18w^2,\\
\partial_z\partial_w F&=5,\\
\partial_z F&=2+8z+5w,\\
\partial_z^2F&=8.
\end{aligned}
$$

原点での値は順に5と8です。$zw$ の係数5には $1!1!=1$、$z^2$ の係数4には $2!=2$ が掛かることも、第5節の係数と微分値の関係から確認できます。
<!-- solution-end -->

### Level B：論証を再構成する

<a id="ex-rhp7-b1"></a>

#### B1. 核の二段合成

重み0、各類の安定化群の位数1とする。核の行列 $A=\begin{pmatrix}1&2\\0&1\\3&0\end{pmatrix}$、$B=\begin{pmatrix}2&1&0\\0&1&1\end{pmatrix}$ により二段合成を求め、入力 $(1,-1)^T$ の像を計算せよ。

- Level: B
- ID: RHP7-B1

<!-- solution-start -->
**詳細解答。** [有限類集合間の核写像](#def-rhp7-finite-kernel) で分母がすべて1なので、各核の行列がそのまま線形写像の行列です。中間空間は3次元、始域と終域は2次元なので合成は $BA$ です。
$$
BA=\begin{pmatrix}2\cdot1+1\cdot0&2\cdot2+1\cdot1\\0+0+1\cdot3&0+1\cdot1+0\end{pmatrix}
=\begin{pmatrix}2&5\\3&1\end{pmatrix}.
$$
個別にも $A(1,-1)^T=(-1,-1,3)^T$ で、次に $B$ を掛けると $(-3,2)^T$。合成行列の結果 $(2-5,3-1)^T$ と一致します。
<!-- solution-end -->

<a id="ex-rhp7-b2"></a>

#### B2. 二つの鎖の階数

$k=4,m=4,t=3$ とし、$X_j,Y_j$ の次元を $j=0,\ldots,4$ について求める。第6節の直交和による $Y_0$ の符号数と、最上段で余次元1となる側を答えよ。

- Level: B
- ID: RHP7-B2

<!-- solution-start -->
**詳細解答。** $r=k+m-1=7$ で、[二つの空間鎖の次元差](#thm-rhp7-rank-chain)により $X_j$ は $4+4j$、$Y_j$ は $7+3j$。列はそれぞれ $(4,8,12,16,20)$ と $(7,10,13,16,19)$ です。$Y_0$ は正4次元、双曲平面1個、負の直線1本なので $(5,2)$。最上段は $Y_4$ が19次元で $X_4$ より1次元小さく、埋め込みが与えられれば余次元1です。次元計算だけでは埋め込みは構成できません。
<!-- solution-end -->

<a id="ex-rhp7-b3"></a>

#### B3. 持ち上げに依存する失敗例

$D:\mathbb Q^3\to\mathbb Q^2$、$D(x,y,z)=(x,y)$ とし、$\widetilde e(x,y,z)=2x-y+z$ とする。$D$ を通る評価が存在しないことを示し、$z$ の係数だけを変えて存在させよ。

- Level: B
- ID: RHP7-B3

<!-- solution-start -->
**詳細解答。** $D(0,0,1)=0$ なのに $\widetilde e(0,0,1)=1$。従って [評価の持ち上げ独立性](#thm-rhp7-descend)の必要条件が破れます。$z$ の係数を0にすると $\widetilde e(x,y,z)=2x-y$ となり、$\ker D=\{(0,0,z)\}$ 上で0。$e(u,v)=2u-v$ が唯一の評価です。
<!-- solution-end -->

### Level C：複数の構成の接続

<a id="ex-rhp7-c1"></a>

#### C1. 周期・双対・整除性の統合

整数係数の模型で $M=\mathbb Z^3$、$D(x,y,z)=(x+y,z)$、試験形式の格子 $N=\mathbb Z^2$ とする。二段の核の行列を $A=\operatorname{diag}(2,2)$、$B=\begin{pmatrix}3&0\\0&6\end{pmatrix}$ とする。終端の双線形ペアリングを $P(v,F)=v^T D(F)$ と置く。$\widetilde e(F)$ を $P(BA\phi,F)=\phi^T\widetilde e(F)$ で定め、$R=D(M)$ 上の評価と像の包含を求めよ。$\widetilde e$ が持ち上げに依存しない理由も示せ。

- Level: C
- ID: RHP7-C1

<!-- solution-start -->
**詳細解答。** 係数体を $\mathbb Q$ として、$D$ と核の行列を有理線形写像に拡張します。整数格子 $M,N$ はその部分加群です。まず

$$
BA=\operatorname{diag}(6,12).
$$

任意の $\phi=(s,t)^T$ について
$$
P(BA\phi,F)=6s(x+y)+12tz.
$$
よって標準基底 $(1,0)^T,(0,1)^T$ に対する値を並べた双対基底の座標で
$$
\widetilde e(F)=(6(x+y),12z)^T.
$$
$\ker D=\{(x,-x,0):x\in\mathbb Q\}$ でこのベクトルは0となるので、[評価の持ち上げ独立性](#thm-rhp7-descend)より
$$
e(u,v)=(6u,12v).
$$
任意の $(u,v)\in\mathbb Z^2$ は $D(u,0,v)$ なので $R=\mathbb Z^2$。

整数値の双対格子を $N^\vee=\{\ell\in(\mathbb Q^2)^\vee:\ell(N)\subset\mathbb Z\}$ と書きます。標準双対基底で $N^\vee=\mathbb Z^2$ です。像は

$$
e(R)=6\mathbb Z\oplus12\mathbb Z.
$$

これは $6N^\vee$ に含まれますが、$(6,0)^T=e(1,0)$ が $12N^\vee$ に入らないので $12N^\vee$ には含まれません。[評価像の整除性の合成](#thm-rhp7-integrality)による積の保証 $2\cdot3=6$ はここでは鋭いです。

また有理数上の $e$ は対角成分がともに非零なので同型ですが、制限 $e:R\to N^\vee$ は全射ではありません。整数構造の整除性と有理数上の階数は別の性質です。
<!-- solution-end -->

## 9. 次講への橋

評価がどの格子から整数値線形汎関数の格子へ向かうか、何を証明すれば整数係数を保てるかを整理しました。次講ではレムニスケートの具体例に移り、局所係数の計算を実際に行います。

### 参考文献

- [Rubinstein v2, §III.10（2026-11-22）](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)
- [Adriazola 11/24固定版 §7.1（sec7_chain.tex, sec:fock）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec7_chain.tex)
- [Arakelov-theoretic perspective, §3](https://hexagonmath.org/pdf/2611.00833v1)
- [Ye Yu, GRH Proof EN, 固定版 §3](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Proof_EN.md)
