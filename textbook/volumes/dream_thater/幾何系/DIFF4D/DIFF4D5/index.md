# DIFF4D5 ASD方程式・Yang–Millsエネルギーと位相数（GBG27–28再利用）

## 1. 固定した束で何を最小化するのか

前講の[ゲージ作用の微分](../DIFF4D4/index.md#prop-diff4d4-gauge-derivative)で、接続を動かす方向とゲージによる見かけの変化を区別しました。今度は、同じ束の接続のうちどれが曲率のエネルギーを最小にするかを調べます。

以下、$M$ は連結な閉（コンパクトで境界のない）向き付き滑らかなRiemann 4多様体、$P\to M$ は滑らかな右主 $SU(2)$ 束とします。接続 $A$ は滑らかとします。局所行列は跡零反Hermite行列に値を持ち、係数内積は

$$
\langle X,Y\rangle=-\operatorname{tr}(XY)
$$

です。$X,Y$ はLie環 $\mathfrak{su}(2)$ の元、$X^\dagger$ は共役転置です。跡は基本2次元表現の跡で、$-\operatorname{tr}(X^2)=\operatorname{tr}(X^\dagger X)>0$（$X\ne0$）だから正定値です。$\Omega^j(\operatorname{ad}P)$ は随伴束値の滑らかな $j$ 形式の空間とし、$\|\cdot\|_2$ はこの内積と計量による積分ノルムとします。

[曲率の局所構造方程式](../../GBG/GBG10/index.md#thm-gbg10-local-formula) は $F_A=dA+A\wedge A$ です。積は形式の外積と行列積を組み合わせます。[2形式の自己双対直交分解](../DIFF4D1/index.md#prop-diff4d1-splitting) を係数ごとに適用すると、星の正負固有空間への射影は

$$
\pi_\pm=\tfrac12(I\pm *),\qquad F_A^\pm=\pi_\pm F_A.
$$

[自己双対・反自己双対曲率](../../GBG/GBG27/index.md#def-gbg27-self-duality) のうち反自己双対を ASD (anti-self-dual) と略します。すなわち解くべき条件は

$$
F_A^+=0 \quad\Longleftrightarrow\quad *F_A=-F_A.
$$

これは接続に対する一階の非線形微分方程式です。星は基底の2形式に作用し、係数の共役とは可換です。[曲率のゲージ共変性](../../GBG/GBG10/index.md#thm-gbg10-gauge-transform) から

$$
(F_{A^g})^+=g^{-1}F_A^+g
$$

となるので、ASD条件は局所枠の選び方に依存しません。また次節で定義する曲率ノルムの積分も、跡の循環性からゲージ不変になります。

以下で $dx^{ij}=dx^i\wedge dx^j$、一般の余接基底では $e^{ij}=e^i\wedge e^j$ と略記します。平坦トーラスは $\mathbb R^4/(2\pi\mathbb Z)^4$ に標準Euclid計量と座標順の向きを入れたものです。座標の微分 $dx^j$ は周期的な貼り合わせで一致し、正の正規直交余接基底を与えます。具体的に、平坦4トーラスの自明束で $A=0$ とすれば、局所構造方程式で曲率は零となりASDです。一方、同じ束で周期 $2\pi$ の座標を用い、$T=\operatorname{diag}(i,-i)$、$A=T\sin x^1dx^2$ とすれば、行列値1形式の外積 $A\wedge A$ は零です。

$$
F_A=T\cos x^1dx^{12},\qquad
F_A^+=\tfrac12 T\cos x^1(dx^{12}+dx^{34}).
$$

従ってこの接続はASDではありません。束が同じでも、方程式を満たすかは接続によって異なります。

## 2. 位相数からエネルギー差を読む

曲率の大きさを全体で積分した量をエネルギー $E$ と書きます。これは [4次元Riemann計量によるYang–Mills作用](../../GBG/GBG27/index.md#def-gbg27-yang-mills-action) と [SU(2)束の第二Chern数](../../GBG/GBG26/index.md#def-gbg26-chern-number) の規約を次のように再利用したものです。

$$
E(A)=\|F_A\|_2^2=-\int_M\operatorname{tr}(F_A\wedge *F_A),
$$

$$
k(P)=\frac{1}{8\pi^2}\int_M\operatorname{tr}(F_A\wedge F_A).
$$

$E$ には係数 $1/2$ を付けません。第二Chern数は同じ束の接続によらず、閉多様体であることがここで重要です（[第二Chern数の定義と接続非依存性](../../GBG/GBG26/index.md#def-gbg26-chern-number)）。一般の閉4多様体での整数性は、積分が整数係数の第二Chern類の基本類への評価と一致するというChern–Weil理論の一般定理を入力とします。局所曲率式だけから整数性を主張するわけではありません。

[曲率の直交分解](../../GBG/GBG27/index.md#prop-gbg27-orthogonal-splitting) により、$u=\|F_A^+\|_2^2$、$v=\|F_A^-\|_2^2$ とおくと $E=u+v$ です。また自己双対成分に星を作用させるとそのまま、反自己双対成分では負号が付きます。交差項は直交性で零なので

$$
8\pi^2k(P)=v-u.
$$

従って [Yang–Mills作用の位相的下界](../../GBG/GBG27/index.md#thm-gbg27-yang-mills-bound) は $E\ge8\pi^2|k(P)|$ です。正の $k$ で等号を実現するのはASD、負の $k$ では自己双対です。$k=0$ で等号なら平坦です。

ここでは特にASD解が一つ存在するとき、他の接続とのエネルギー差が何を測るかに注目します。

<a id="prop-diff4d5-energy-gap"></a>

<!-- formal-statement-start -->
> **命題（ASD接続の固定束エネルギー差）**  
> 閉向き付きRiemann 4多様体上の滑らかな右主 $SU(2)$ 束を固定する。滑らかなASD接続 $A$ が存在するとき、同じ束の任意の滑らかな接続 $B$ について

$$
E(B)-E(A)=2\|F_B^+\|_2^2
$$

> が成り立つ。従って等号 $E(B)=E(A)$ は $B$ がASDであることと同値である。
<!-- formal-statement-end -->

### 証明の見取り図

下界だけでなく、正負曲率のノルムの差が同じ束で一定ということを使います。

<!-- proof-start -->
### 証明

[Yang–Mills作用の位相的下界の平方完成](../../GBG/GBG27/index.md#thm-gbg27-yang-mills-bound) から、任意の滑らかな接続 $B$ について

$$
E(B)=8\pi^2k(P)+2\|F_B^+\|_2^2.
$$

ASD接続 $A$ には同じ式を適用して $E(A)=8\pi^2k(P)$ です。二式で同じ $k(P)$ を引けば結論を得ます。積分ノルムの二乗は非負で、滑らかな形式が一点で非零なら近傍でも曲率ノルムが正となるため、ノルム零と形式が恒等的に零であることは同値です。
<!-- proof-end -->

この命題は最小化の解を構成する定理ではありません。例えば $k>0$ から直ちにASD解の存在が従うわけではなく、指定の計量と束に対する方程式の可解性が別に必要です。またASD解は [Bianchi恒等式](../../GBG/GBG11/index.md#thm-gbg11-bianchi-local) を満たし、$d_A*F_A=-d_AF_A=0$ となるので [Yang–Mills方程式](../../GBG/GBG27/index.md#thm-gbg27-yang-mills-equation) の解です。逆は一般には従いません。

## 3. 最小点付近で接続を動かす

[接続全体のアフィン空間構造](../../GBG/GBG12/index.md#thm-gbg12-connections-affine) により、任意の $a\in\Omega^1(\operatorname{ad}P)$ を用いて $A+ta$ と動かせます。$t$ は実数で、接続の変化を指定するパラメータです。$d$ や $d_A$ は $t$ を固定して多様体の座標について微分し、$d/dt$ は $A,a$ を固定して接続の変化に沿った実関数を微分します。

[曲率の差の公式](../../GBG/GBG12/index.md#prop-gbg12-curvature-variation) に $ta$ を代入します。[局所共変外微分](../../GBG/GBG11/index.md#def-gbg11-local-covariant-exterior) は1形式に対し $d_Aa=da+A\wedge a+a\wedge A$ ですから、

$$
F_{A+ta}=F_A+t\,d_Aa+t^2 a\wedge a.
$$

次の講義で使うため、$d_A^+=\pi_+d_A$ を1形式から自己双対2形式への線形微分作用素とします。

$$
F_{A+ta}^+=F_A^++t\,d_A^+a+t^2\pi_+(a\wedge a).
$$

ASD接続の周囲では、エネルギーの二次の変化が $d_A^+a$ だけで決まります。

<a id="prop-diff4d5-second-variation"></a>

<!-- formal-statement-start -->
> **命題（ASD接続でのYang–Mills二次変分）**  
> 閉向き付きRiemann 4多様体上の滑らかな右主 $SU(2)$ 束の滑らかなASD接続 $A$ と任意の滑らかな随伴束値1形式 $a$ について、

$$
\left.\frac{d}{dt}E(A+ta)\right|_{t=0}=0,
$$

$$
\left.\frac{d^2}{dt^2}E(A+ta)\right|_{t=0}
=4\|d_A^+a\|_2^2.
$$

> 特に二次変分が零となる方向は $d_A^+a=0$ を満たす方向と一致する。
<!-- formal-statement-end -->

### 証明の見取り図

曲率の自己双対成分の一次と二次の変化を、エネルギー差の式へ代入します。

<!-- proof-start -->
### 証明

$b=d_A^+a$、$c=\pi_+(a\wedge a)$ と置きます。$F_A^+=0$ なので $F_{A+ta}^+=tb+t^2c$ です。[固定束エネルギー差](#prop-diff4d5-energy-gap) により、実 $L^2$ 内積を $(\cdot,\cdot)_2$ と書くと

$$
E(A+ta)-E(A)=2\|tb+t^2c\|_2^2
$$

$$
=2t^2\|b\|_2^2+4t^3(b,c)_2+2t^4\|c\|_2^2.
$$

係数は全て有限ですから、積分と微分の交換を別途仮定せず、この実数の多項式を微分できます。一次の係数は零、二次の係数は $2\|b\|_2^2$ です。二階微分は二次の係数の2倍となり結論を得ます。
<!-- proof-end -->

例えば前節の平坦な接続を基準に、$a=T\sin x^1dx^2$ と置くと $c=0$ で、$b\ne0$ なので二次変分は正です。これに対して定数係数の $a=Tdx^1$ は $da=0$、$a\wedge a=0$ であり、全ての $t$ で曲率零です。

二次変分が零だからといって、必ず $A+ta$ が解になるわけではありません。$d_A^+a=0$ でも $\pi_+(a\wedge a)$ が残る場合は四次のエネルギー差が生じます。この違いが次講の線形化と非線形方程式の区別になります。

## 4. BPST接続の向きとスケール

[GBG28のBPST曲率の明示式](../../GBG/GBG28/index.md#thm-gbg28-curvature) は、標準向きのEuclid 4空間で自己双対であり、[有限作用の計算](../../GBG/GBG28/index.md#thm-gbg28-action) により作用 $8\pi^2$、第二Chern積分 $-1$ を持ちます。従って同じ向きではASD解ではありません。

向きを反転すると、2形式の星は $*'=-*$、積分の向きも反転します。元の曲率が $*F=F$ なら $*'F=-F$ です。従って反転後はASDであり、第二Chern数は $+1$、正のエネルギーは変わりません。

この例は非コンパクト空間だけで終わりません。[無限遠の貼り合わせ](../../GBG/GBG28/index.md#prop-gbg28-patching) によって $S^4$ 上に滑らかに延長され、[束の非自明性](../../GBG/GBG28/index.md#thm-gbg28-nontrivial) から元の向きで $k=-1$ です。丸い計量は立体射影座標でEuclid計量の正の関数倍です。4次元の2形式に対し、計量を $\widetilde g=\lambda^2g$ とすると内積は $\lambda^{-4}$ 倍、体積形式は $\lambda^4$ 倍です。星を定める外積恒等式の右辺は変化しないので、星も作用密度 $|F|_g^2dV_g$ も不変です。従って丸い計量での双対性が無限遠を含め連続的に成立します。

次に曲率の集中の程度を測ります。$\rho>0$ はBPST接続のスケール、$r=|x|$ は中心からの距離です。[曲率ノルムの計算](../../GBG/GBG28/index.md#thm-gbg28-action) から

$$
|F|^2=\frac{48\rho^4}{(r^2+\rho^2)^4}.
$$

半径 $R>0$ の球のエネルギーを4次元極座標で計算します。3次元単位球面の面積は $2\pi^2$ です（[GBG28の有限作用の計算](../../GBG/GBG28/index.md#thm-gbg28-action)）。

$\rho$ を固定し、$u=r^2/\rho^2$ と置くと $r>0$ で次が成り立ちます。

$$
\frac{du}{dr}=\frac{2r}{\rho^2}>0.
$$

従って正の下端から置換積分を適用し、連続な被積分関数の積分で下端を零へ戻せます。

$$
r^2=\rho^2u,\qquad r\,dr=\frac{\rho^2}{2}\,du
$$

なので、

$$
r^3dr=\frac{\rho^4}{2}u\,du,\qquad (r^2+\rho^2)^4=\rho^8(1+u)^4.
$$

これを代入すると

$$
E_R=96\pi^2\rho^4\int_0^R
\frac{r^3}{(r^2+\rho^2)^4}\,dr
$$

$$
=48\pi^2\int_0^{R^2/\rho^2}\frac{u}{(1+u)^4}\,du.
$$

被積分関数の原始関数は $-1/(2(1+u)^2)+1/(3(1+u)^3)$ です。従って $R=\rho$ では上下端での値の差が $1/12$ となり $E_\rho=4\pi^2$ です。全エネルギーの半分が半径 $\rho$ の球に入ります。$\rho$ を小さくすると曲率が集中する一方で全エネルギーは不変です。この現象は後で解の列の極限を扱う際に重要になります。

## 5. 演習と詳細解答

<a id="ex-diff4d5-a1"></a>

### DIFF4D5-A1 曲率の射影
- Level: A

正の正規直交余接基底で $F=T(3e^{12}+e^{34})$、$-\operatorname{tr}(T^2)=1$ とする。正負成分と各ノルムの二乗を求めよ。

<!-- solution-start -->
**詳細解答**。[直交分解](../DIFF4D1/index.md#prop-diff4d1-splitting) では $*e^{12}=e^{34}$ です。従って

$$
F^+=2T(e^{12}+e^{34}),\quad F^-=T(e^{12}-e^{34}).
$$

2形式の基底と $T$ は単位ノルムなので、各成分の二乗は $4(1+1)=8$ と $1+1=2$ です。和10は元の $3^2+1^2$ に一致します。
<!-- solution-end -->

<a id="ex-diff4d5-a2"></a>

### DIFF4D5-A2 位相数とエネルギー
- Level: A

閉向き付きRiemann 4多様体上の滑らかな右主 $SU(2)$ 束の接続のエネルギーが $24\pi^2$、第二Chern数が $2$ である。正負成分の積分ノルムの二乗を求めよ。

<!-- solution-start -->
**詳細解答**。[GBG27の平方完成](../../GBG/GBG27/index.md#thm-gbg27-yang-mills-bound) の規約で、$u=\|F^+\|_2^2$、$v=\|F^-\|_2^2$ とします。

$$
u+v=24\pi^2,\quad v-u=16\pi^2.
$$

加えて $2v=40\pi^2$、差を取って $2u=8\pi^2$。従って $u=4\pi^2$、$v=20\pi^2$ です。$u>0$ なのでASDではありません。
<!-- solution-end -->

<a id="ex-diff4d5-a3"></a>

### DIFF4D5-A3 ゲージ変換と双対性
- Level: A

局所枠の変更で曲率が $F'=g^{-1}Fg$ となるとき、ASD条件と点ごとのノルムが保存されることを示せ。

<!-- solution-start -->
**詳細解答**。星は形式成分だけに作用するので $*F'=g^{-1}(*F)g$ です。よって $*F=-F$ なら $*F'=-F'$。逆は逆変換を適用します。点ごとの正規直交2形式基底で曲率係数を $X_I$ とすると、新係数は $g^{-1}X_Ig$ です。跡の循環性から

$$
-\operatorname{tr}((g^{-1}X_Ig)^2)
=-\operatorname{tr}(X_I^2).
$$

全ての基底成分で足すとノルムが保存されます。
<!-- solution-end -->

<a id="ex-diff4d5-a4"></a>

### DIFF4D5-A4 向きを反転する
- Level: A

標準向きと丸い計量の $S^4$ 上のBPST接続の第二Chern数が $-1$ であるとする。向きだけ反転したときの双対性と作用、第二Chern数を求めよ。

<!-- solution-start -->
**詳細解答**。[BPSTの有限作用](../../GBG/GBG28/index.md#thm-gbg28-action) で元の作用は $8\pi^2$、曲率は自己双対です。反転で星が負になるため $*'F=-*F=-F$、ASDとなります。第二Chern積分の向きが反転して $k'=1$。作用は体積密度で積分するノルムなので変わらず $8\pi^2$ です。
<!-- solution-end -->

<a id="ex-diff4d5-b1"></a>

### DIFF4D5-B1 平坦接続の周囲のエネルギー
- Level: B

周期 $2\pi$ の平坦4トーラスの自明接続を基準とする。$a=T\sin x^1dx^2$、$-\operatorname{tr}(T^2)=1$ とするとき、$E(ta)$ を求め、二次変分と照合せよ。

<!-- solution-start -->
**詳細解答**。[曲率の差の公式](../../GBG/GBG12/index.md#prop-gbg12-curvature-variation) を平坦接続に適用します。$a\wedge a=0$、$da=T\cos x^1dx^{12}$ なので $F_{ta}=tT\cos x^1dx^{12}$。他の3座標の積分は $(2\pi)^3$、$\cos^2 x^1$ の1周期の積分は $\pi$ です。

$$
E(ta)=8\pi^4 t^2.
$$

また $d^+a=T\cos x^1(dx^{12}+dx^{34})/2$ なので積分ノルムの二乗は $4\pi^4$。 [二次変分](#prop-diff4d5-second-variation) では $4\cdot4\pi^4=16\pi^4$、直接微分した二階微分とも一致します。
<!-- solution-end -->

<a id="ex-diff4d5-b2"></a>

### DIFF4D5-B2 二次変分の核と非線形項
- Level: B

平坦4トーラスの自明接続で、定数の跡零反Hermite行列 $X,Y$ が $[X,Y]\ne0$ を満たすとする。$a=Xdx^1+Ydx^2$ の一次変化と $E(ta)$ を計算せよ。体積を $V$ とする。

<!-- solution-start -->
**詳細解答**。係数が定数なので $da=0$、一次変化 $d^+a=0$。一方、交換子を $[X,Y]=XY-YX$ と書き、行列積の順序を保って外積を展開すると

$$
a\wedge a=XYdx^{12}+YXdx^{21}=[X,Y]dx^{12}.
$$

従って曲率は $t^2[X,Y]dx^{12}$ で、エネルギーは

$$
E(ta)=t^4 V(-\operatorname{tr}([X,Y]^2)).
$$

交換子は反Hermiteで非零なので係数は正です。$t=0$ で二次変分は零ですが、$t\ne0$ では自己双対射影も非零でASDではありません。
<!-- solution-end -->

<a id="ex-diff4d5-b3"></a>

### DIFF4D5-B3 計量の共形変化
- Level: B

向きを固定し計量を $\lambda^2g$（$\lambda$ は正の滑らかな関数）へ変える。2形式の星とASD方程式、作用が保存されることを導け。

<!-- solution-start -->
**詳細解答**。余接ベクトルの内積は $\lambda^{-2}$ 倍ですから、2形式の内積は $\lambda^{-4}$ 倍になります。一方4次元の体積形式は $\lambda^4$ 倍です。[Hodge星の定義](../../GBG/GBG27/index.md#def-gbg27-hodge-star) の右辺の積は不変であるため、星を定める外積条件は変わりません。その一意性から星が同じです。曲率は接続だけで決まるため、ASD条件は不変です。また点ごとの曲率ノルムの二乗と体積形式の係数が相殺されて、積分作用も不変です。
<!-- solution-end -->

<a id="ex-diff4d5-c1"></a>

### DIFF4D5-C1 BPSTの集中を定量化する
- Level: C

第4節のBPST接続について、半径 $R>0$ の球のエネルギーの全エネルギーに対する比を $q=R^2/\rho^2$ で表せ。$R$ を固定して $\rho\to0$ とした極限を求めよ。曲率が有界なまま集中するかも答えよ。

<!-- solution-start -->
**詳細解答**。[BPST曲率ノルム](../../GBG/GBG28/index.md#thm-gbg28-action) を用い、球上の積分を極座標で計算します。第4節と同じ置換 $u=r^2/\rho^2$ を用います。$\rho$ を固定した微分は $du/dr=2r/\rho^2>0$（$r>0$）であり、$r^3dr=\rho^4u\,du/2$ は置換積分の記法です。下端は正の値から零へ移せるので

$$
\frac{E_R}{8\pi^2}=6\int_0^q\frac{u}{(1+u)^4}du.
$$

$u=(1+u)-1$ と分ければ

$$
6\left[-\frac{1}{2(1+u)^2}+
\frac{1}{3(1+u)^3}\right]_0^q
$$

$$
=1-\frac{3}{(1+q)^2}+\frac{2}{(1+q)^3}.
$$

$R>0$ を固定すると $\rho\to0$ で $q\to\infty$ だから比は1となります。一方、中心の密度は $48/\rho^4$ で発散します。従って全エネルギーが固定でも曲率の一様有界性は得られません。向きの反転によるASD解でも同じ計算が成立します。
<!-- solution-end -->

## 6. 次の問い

ASD解の周囲ではエネルギーの二次変分が $d_A^+$ で記述されます。次講ではこの核からゲージ方向を除き、方程式の解が近傍で何次元の空間を持ち得るかを計算します。
