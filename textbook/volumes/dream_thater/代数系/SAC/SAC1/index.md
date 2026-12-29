# SAC1 曲線・曲面のRiemann–Rochから算術版へ

整数の素点やゼータ関数の零点を、幾何学の交点・コホモロジーに対応させるには何を数えるのでしょうか。まず幾何学で実際に定義されている因子と切断を使い、曲線上のEuler標数と、曲面上で一つの消滅条件を加えたときの変化を計算します。切断の次元だけでなく一次の障害を引く理由が、後の算術版で重要になります。

本系列の研究対象は OpenAI の2026年12月25日版原稿 Synthetic arithmetic cohomology I–IV と正補間の原稿です。第1講は [原稿I §1.1・§1.3](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex) の古典幾何側の模型を扱います。古典的に証明された等式から、新しい算術的な空間や複体の存在が自動的に従うわけではありません。

## 1. 射影直線の因子を数える

以下、まず体を $k=\mathbb C$ とします。[Weil因子](../../AG/AG2-07/index.md#def-ag2-07-weil-divisor) は有限個の点に整数係数を付けた和です。座標 $t$ の有限点を $P_a$（$a\in k$）、無限遠点を $P_\infty$ とします。

点 $P$ における有理関数の零点の位数を正、極の位数を負として足し合わせた因子を $\operatorname{div}(f)$ と書きます（[位数・主因子](../../AG/AG2-07/index.md#def-ag2-07-order-principal)）。

この滑らかな曲線では [Weil因子とCartier因子の対応](../../AG/AG2-07/index.md#thm-ag2-07-weil-cartier-curve) により点の形式和から可逆層を作れます。[因子に付随する可逆層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle) の大域切断は、零でない有理関数 $f$ なら $\operatorname{div}(f)+D\ge0$ を満たすものと零からなります。

たとえば $D=2P_\infty-P_0$ は、無限遠で高々二位の極を許し、原点では少なくとも一位の零点を要求します。他の有限点で極を許さないため、多項式しか残らず、次数は高々2、定数項は0です。従って切断空間は $kt+kt^2$ です。

一般の $D=\sum_a n_aP_a+n_\infty P_\infty$ に対しては、[射影直線の因子類とPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard) により $D$ は $dP_\infty$ と線形同値であり、$d=\sum_a n_a+n_\infty$ です。

具体的には有限点の係数が非零であるものについて $r=\prod_a(t-a)^{n_a}$ と置きます。各 $t-a$ は $P_a$ で一位の零点、$P_\infty$ で一位の極を持つので、

$$
\operatorname{div}(r)=\sum_a n_aP_a-\left(\sum_a n_a\right)P_\infty,\qquad
D-\operatorname{div}(r)=dP_\infty.
$$

従って零でない切断 $f$ について

$$
\operatorname{div}(fr)+dP_\infty=\operatorname{div}(f)+D
$$

となり、有効性が保たれます。零切断は零に送り、逆は $r$ で割ることです。

## 2. 負の次数で失われた情報

ここで $H^i(X,\mathcal F)$ は層 $\mathcal F$ の次数 $i$ の[層コホモロジー](../../AG/AG3-08/index.md#def-ag3-08-sheaf-cohomology) を表します。その次元を

$$
h^i(X,\mathcal F)=\dim_k H^i(X,\mathcal F)
$$

と書きます。$i$ は微分回数ではなくコホモロジーの次数です。

因子 $D$ を次数 $d$ のねじれ層 $\mathcal O(d)$ に移した後、[射影直線の層コホモロジー](../../AG/AG3-08/index.md#thm-ag3-08-p1-cohomology) は

$$
h^0=\max(d+1,0),\qquad h^1=\max(-d-1,0)
$$

を与え、高次群は零です。ここでは $h^i=h^i(\mathbb P^1,\mathcal O(D))$ です。二つのアフィンチャートの重なりでは $\mathcal O(d)$ の一次群は Laurent 多項式環の商

$$
k[t,t^{-1}]/\bigl(k[t]+t^dk[t^{-1}]\bigr)
$$

で表されます。分母は指数 $j\ge0$ または $j\le d$ の単項式を消すので、一次には $d<j<0$ が残ります。零次は両チャートで表せる指数 $0\le j\le d$ に対応します。

[射影空間のO(d)のEuler標数](../../AG/AG3-10/index.md#cor-ag3-10-euler-characteristic) と同じく、有限次元のコホモロジー群の次元の交代和を $\chi$ と書きます。ここでは $\chi(D)=h^0-h^1$ です。$d=-3$ なら切断はありませんが一次群には $t^{-2},t^{-1}$ の類が残ります。

<a id="prop-sac1-rr-p1"></a>

<!-- formal-statement-start -->
> **命題（射影直線の任意因子のEuler標数）**  
> $D$ を複素射影直線上の因子、$d=\deg D$ とする。このとき

$$
\chi(\mathbb P^1,\mathcal O(D))=d+1.
$$
<!-- formal-statement-end -->

### 証明の見取り図

負の次数では切断の個数を増やせませんが、一次群の次元が負の寄与を補います。因子類を次数に変換して、二つの最大値の差を求めます。

<!-- proof-start -->
### 証明

[射影直線の因子類とPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard) から $\mathcal O(D)\simeq\mathcal O(d)$ です。[射影直線の層コホモロジー](../../AG/AG3-08/index.md#thm-ag3-08-p1-cohomology) に代入します。二つの場合に分けると

$$
(h^0,h^1)=
\begin{cases}
(d+1,0)&(d\ge-1),\\
(0,-d-1)&(d\le-2).
\end{cases}
$$

前者の差は $d+1$、後者の差も $0-(-d-1)=d+1$ です。二次以上は零なので全整数について結論が成立します。
<!-- proof-end -->

| $d$ | $h^0$ | $h^1$ | $\chi$ |
|---:|---:|---:|---:|
| 2 | 3 | 0 | 3 |
| 0 | 1 | 0 | 1 |
| -1 | 0 | 0 | 0 |
| -2 | 0 | 1 | -1 |
| -4 | 0 | 3 | -3 |

## 3. 曲面で二つの方向を別々に数える

$S=\mathbb P^1\times\mathbb P^1$ を取り、第一・第二射影を $p_1,p_2$ とします。この積の存在は[スキームのファイバー積の存在と一意性](../../AG/AG3-05/index.md#thm-ag3-05-scheme-product)を基礎とします。

二つの方向の点因子を

$$
V=\{P_\infty\}\times\mathbb P^1,\qquad
H=\mathbb P^1\times\{P_\infty\}
$$

と置きます。$p_j^*$ は第 $j$ 射影による層の引戻しです。整数 $a,b$ に対する因子 $aV+bH$ の可逆層を

$$
\mathcal O_S(a,b)=p_1^*\mathcal O(a)\otimes p_2^*\mathcal O(b)
$$

と略記します。

例えば $a=b=1$ の大域切断は、有限座標 $x,y$ で $1,x,y,xy$ に対応します。第一方向の無限遠では $x$ の次数が高々1、第二方向の無限遠では $y$ の次数が高々1であることが、それぞれの極条件に対応します。

一般に体上の射影スキームの外部テンソル積の層コホモロジーには、層のKünneth公式を使えます（Hartshorne, Algebraic Geometry, III §8, Exercise 8.3）。これは特異コホモロジーの公式ではありません。ここで使う形は、体上の二つの射影スキーム $X,Y$ と連接層 $\mathcal F,\mathcal G$ に対して

$$
H^n(X\times_kY,\mathcal F\boxtimes\mathcal G)
\simeq\bigoplus_{i+j=n}H^i(X,\mathcal F)\otimes_kH^j(Y,\mathcal G)
$$

です。$\mathcal F\boxtimes\mathcal G$ は二つの射影で引き戻した層のテンソル積を表します。体上なのでテンソル積は完全で、有限次元の場合はテンソル積の次元が積になります。以下ではこの古典定理を明示的な外部入力とし、射影直線について全次数を代入します。

<a id="prop-sac1-product-p1"></a>

<!-- formal-statement-start -->
> **命題（射影直線の積の二方向のEuler標数）**  
> $S=\mathbb P^1_k\times_k\mathbb P^1_k$ を体 $k$ 上の射影直線の積とし、$a,b\in\mathbb Z$ とする。このとき

$$
\chi(S,\mathcal O_S(a,b))=(a+1)(b+1).
$$

> ただし $p_1,p_2$ は二つの射影、$\mathcal O_S(a,b)=p_1^*\mathcal O(a)\otimes p_2^*\mathcal O(b)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

一方向に一次の障害があり、他方向に切断がある場合は一次群に入り、両方向に一次の障害があれば二次群に入ります。

<!-- proof-start -->
### 証明

$u_d=\max(d+1,0)$、$v_d=\max(-d-1,0)$ とおきます。[射影直線の層コホモロジー](../../AG/AG3-08/index.md#thm-ag3-08-p1-cohomology) によればこれらは零次・一次の次元です。

上の層のKünneth公式を $X=Y=\mathbb P^1_k$、$\mathcal F=\mathcal O(a)$、$\mathcal G=\mathcal O(b)$ に適用します。射影直線は体上射影で、両層は可逆層なので連接です。次数の和が0,1,2になる組をそれぞれ列挙すると、

$$
\begin{aligned}
h^0&=u_a u_b,\\
h^1&=v_a u_b+u_a v_b,\\
h^2&=v_a v_b.
\end{aligned}
$$

これより高次の群は零です。従って

$$
\begin{aligned}
\chi&=u_a u_b-v_a u_b-u_a v_b+v_a v_b\\
&=(u_a-v_a)(u_b-v_b)\\
&=(a+1)(b+1).
\end{aligned}
$$
<!-- proof-end -->

例えば $(a,b)=(-3,2)$ では $(u_a,v_a)=(0,2)$、$(u_b,v_b)=(3,0)$ なので $(h^0,h^1,h^2)=(0,6,0)$、$\chi=-6$ です。$(a,b)=(-3,-2)$ では $(0,0,2)$ となり、切断が全くないのにEuler標数は正になります。

## 4. 対角上で消える条件と曲線の種数

ここからは $k$ を任意の代数閉体とし、$C$ をその上の滑らかな射影整曲線とします。有限次元性を含む古典的な射影スキームの連接層コホモロジーの有限性定理（Hartshorne, Algebraic Geometry, III §5）を用い、[曲線の種数](../../AG/AG3-11/index.md#def-ag3-11-genus) を $g=h^1(C,\mathcal O_C)$ とします。

一般曲線では古典的Riemann–Roch（Hartshorne, Algebraic Geometry, IV §1, Theorem 1.3）とSerre双対性（同 IV §1 の双対性）から、任意の因子 $E$ について $\chi(C,\mathcal O_C(E))=\deg E+1-g$ です。AG3-11 の [超平面因子に対するRiemann–Roch等式](../../AG/AG3-11/index.md#thm-ag3-11-hyperplane-rr) はその特別な場合です。本講では一般曲線の定理を外部入力として用い、算術版の存在証明とは区別します。

$S=C\times C$ の点は $(x,y)$ です。二つの点が一致する部分 $\Delta=\{(x,x)\mid x\in C\}$ が対角です。

$C$ は体上有限型・分離・滑らかで純次元1です。[滑らかなスキームの対角の正則性](../../CYC/CYC9/index.md#prop-cyc9-regular-diagonal) を $n=1$ で適用すると、対角は局所的に一つの非零因子で切り出される有効Cartier因子になります。たとえば射影直線の座標 $x,y$ の近傍では方程式は $x-y=0$ です。

点 $P,Q\in C(k)$ を選び、二つの射影による点因子を

$$
V=\{P\}\times C,\qquad H=C\times\{Q\}
$$

とおきます。滑らかな曲線上の点因子は局所パラメータで定義される [Cartier因子](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor) です。

$D_0=aV+bH$ の切断に、対角上で零になる条件を加えると、制限写像の核として $\mathcal O_S(D_0-\Delta)$ が現れます。

ここで $\mathcal O_S(D_0)|_\Delta$ は対角上の可逆層です。点因子の引戻しを対角へ制限すれば $P,Q$ に戻るので、次数は $a+b$ です。

<a id="prop-sac1-diagonal-rr"></a>

<!-- formal-statement-start -->
> **命題（曲線の積で対角を引いたEuler標数）**  
> $C$ を代数閉体上の滑らかな射影整曲線、$g$ を種数とする。$S=C\times C$ 上で $P,Q\in C(k)$ に対して $V=\{P\}\times C$、$H=C\times\{Q\}$ とし、$\Delta$ を対角とする。任意の整数 $a,b$ について

$$
\chi(S,\mathcal O_S(aV+bH-\Delta))=(a-g)(b-g)-g.
$$
<!-- formal-statement-end -->

### 証明の見取り図

対角を引く前の積のEuler標数から、対角に制限した可逆層のEuler標数を引きます。ここで消えるのは零次群だけとは限りません。

<!-- proof-start -->
### 証明

対角の包含を $i:\Delta\hookrightarrow S$ とします。局所方程式を $f$ とすれば、$S$ の局所環 $A$ 上で $0\to A\xrightarrow{\cdot f}A\to A/(f)\to0$ は完全です。これを可逆層 $\mathcal O_S(D_0)$ の局所基底で書き直して貼り合わせると、

$$
0\to\mathcal O_S(D_0-\Delta)
\to\mathcal O_S(D_0)\to i_*(\mathcal O_S(D_0)|_\Delta)\to0
$$

を得ます。[層コホモロジーの長完全列](../../AG/AG3-08/index.md#thm-ag3-08-long-exact) の交代次元和は零です。実際、長完全列は有限次元で十分高い次数では零です。各項の次元は入る写像の像の次元と出る写像の像の次元の和なので、交代和では隣り合う項が相殺します。従って

$$
\chi(D_0-\Delta)=\chi(D_0)-\chi(\Delta,\mathcal O_S(D_0)|_\Delta).
$$

ここでは閉埋込みの直像のコホモロジーを $\Delta$ 上で計算できます。分離スキーム $S$ の有限アフィン被覆を選ぶと有限交叉もアフィンです。これを $\Delta$ に制限すると各交叉の閉部分もアフィンであり、直像のČech複体は制限した被覆のČech複体と一致するためです（[アフィン交叉を持つ被覆のČech比較](../../AG/AG3-08/index.md#thm-ag3-08-cech-comparison)）。

層のKünneth公式と古典的Riemann–Rochを $aP,bQ$ に使うと、$\chi(D_0)=(a+1-g)(b+1-g)$ です。対角は $C$ と同型で、制限は $\mathcal O_C(aP+bQ)$ なので、同じRiemann–Rochから $\chi(\Delta,\mathcal O_S(D_0)|_\Delta)=a+b+1-g$ です。差を展開すると

$$
\begin{aligned}
&(a+1-g)(b+1-g)-(a+b+1-g)\\
&=ab-g(a+b)+g^2-g\\
&=(a-g)(b-g)-g.
\end{aligned}
$$
<!-- proof-end -->

一方、$\Delta$ の代わりに $V+H$ を引けば、残る因子は $(a-1)V+(b-1)H$ です。層のKünneth公式と曲線のRiemann–RochからそのEuler標数は $(a-g)(b-g)$ です。二つの因子はどちらも一般の縦・横の繊維に一回ずつ交わりますが、結果は $g$ だけ違います。

$C=\mathbb P^1$ なら $g=0$ で、対角方程式 $X_0Y_1-X_1Y_0=0$ の二重次数は $(1,1)$ です。従って $\mathcal O(D_0-\Delta)\simeq\mathcal O(a-1,b-1)$ であり、[射影直線の積の計算](#prop-sac1-product-p1) から $\chi=ab$ と別の方法でも確かめられます。

## 5. 算術版に何を持ち込むか

原稿Iの第1.3節（Theorem 1.3）は、二つの実座標 $t_1,t_2$ の差 $t=t_1-t_2$ で指定される消滅条件の滑らかな非負・コンパクト台関数 $p$ を用います。複素変数 $s$ に対する変換を

$$
P(s)=\int_{\mathbb R}p(t)e^{st}\,dt
$$

と置きます。積分変数は $t$ で、$s$ は固定したパラメータです。ここでの $P(s)$ は前節の曲線上の点 $P$ とは別の記号です。

実数の極幅 $a,b$ からそれぞれ $P(0),P(1)$ を引いた積と、Riemannゼータ関数の非自明な零点 $\rho$ の寄与を組み合わせた主張は

$$
(a-P(0))(b-P(1))-\frac12\sum_\rho |P(\rho)|^2
$$

です（零点は重複度込み）。この式は原稿の新しいコホモロジーのEuler標数についての主張であり、上の曲面の計算そのものではありません。今回は次の対応だけを読み取ります。

| 古典的曲面 | 原稿Iで構成される対象 |
|---|---|
| 因子の次数・切断条件 | 極幅・消滅条件 |
| コホモロジーの次元 | 加法的な実数値の長さ |
| 対角による $-g$ の補正 | 零点ごとの重みの二乗の負の和 |

算術版で、長さを通常のベクトル空間次元に置き換えることはできません。たとえば原稿I §1.2 の零幅の例では、各整数尺度 $N\ge1$ に許される整数が $-1,0,1$ の3個でも、$N^{-1}\log 3\to0$ です。ここで整数を数えた結果は3、対数的成長率は0であり、どちらもベクトル空間の次元を計算した結果ではありません。後の講義で対象と長さを構成してから、原稿の定理の仮定・証明へ進みます。

## 6. 演習

### A1. 極と零点を指定する

$D=3P_\infty-2P_0$ に対し大域切断の基底と次数を求めよ。

- Level: A
- ID: SAC1-A1

<!-- solution-start -->
**詳細解答。** 有限点で極がないので多項式で、無限遠の極の位数はその次数です。次数3以下かつ $t=0$ で二位以上消える多項式は $c_2t^2+c_3t^3$ です。

基底は $t^2,t^3$、次数は $3-2=1$ です。[射影直線の層コホモロジー](../../AG/AG3-08/index.md#thm-ag3-08-p1-cohomology) の $d=1$ の $h^0=2$ と一致します。
<!-- solution-end -->

### A2. 負の次数

$D=-4P_\infty$ の $h^0,h^1,\chi$ を求めよ。一次群のLaurent指数も列挙せよ。

- Level: A
- ID: SAC1-A2

<!-- solution-start -->
**詳細解答。** [射影直線の層コホモロジー](../../AG/AG3-08/index.md#thm-ag3-08-p1-cohomology) で $d=-4$。$h^0=0$、$h^1=-(-4)-1=3$。範囲 $-4<j<0$ にある整数は $-3,-2,-1$ です。従って $\chi=0-3=-3=d+1$ です。
<!-- solution-end -->

### A3. 因子を一つの点に集める

$D=2P_1-P_2-P_\infty$ を次数で分類し、切断の基底を求めよ。

- Level: A
- ID: SAC1-A3

<!-- solution-start -->
**詳細解答。** [位数・主因子](../../AG/AG2-07/index.md#def-ag2-07-order-principal) に従い $r=(t-1)^2/(t-2)$ と置きます。有限点での位数は2と-1、無限遠では $1-2=-1$ です。

従って $D=\operatorname{div}(r)$、$\deg D=0$。切断 $f$ は $fr$ が全点で正則であることと同値です。全点で正則な有理関数は定数なので $f=c/r$、基底は $(t-2)/(t-1)^2$ です。
<!-- solution-end -->

### A4. 二方向の負次数

$\mathcal O_S(-2,-4)$ の全コホモロジーの次元とEuler標数を求めよ。

- Level: A
- ID: SAC1-A4

<!-- solution-start -->
**詳細解答。** [射影直線の積の計算](#prop-sac1-product-p1) で $(u_{-2},v_{-2})=(0,1)$、$(u_{-4},v_{-4})=(0,3)$。$h^0=0$、$h^1=1\cdot0+0\cdot3=0$、$h^2=1\cdot3=3$、高次は零です。$\chi=3$ は $(-2+1)(-4+1)=3$ に一致します。
<!-- solution-end -->

### B1. 切断と一次群を区別する

$S=\mathbb P^1\times\mathbb P^1$ で $(a,b)=(0,-2)$ とする。$h^0$ と $\chi$ が異なる理由を計算で示せ。

- Level: B
- ID: SAC1-B1

<!-- solution-start -->
**詳細解答。** 第一因子には定数切断が一つ、一次群は零。第二因子には零次切断がなく、一次群は $t^{-1}$ の類一つです。[積の命題](#prop-sac1-product-p1) の証明の式を用いれば 

$$
h^0=1\cdot0=0,\qquad
h^1=0\cdot0+1\cdot1=1,\qquad
h^2=0\cdot1=0.
$$

よって $\chi=-1$ です。一次の障害を数えないと、第二方向の負の次数の効果が見えなくなります。
<!-- solution-end -->

### B2. 対角制限の検算

$\mathbb P^1\times\mathbb P^1$ 上で $a=2,b=3$ とする。対角制限前後と対角上のEuler標数をそれぞれ求めよ。

- Level: B
- ID: SAC1-B2

<!-- solution-start -->
**詳細解答。** [積の命題](#prop-sac1-product-p1) より制限前は $(2+1)(3+1)=12$。対角上の可逆層は次数 $2+3=5$ なので [射影直線の任意因子のEuler標数](#prop-sac1-rr-p1) により6。従って [対角の短完全列の計算](#prop-sac1-diagonal-rr) により $12-6=6$。

別法では対角方程式の二重次数が $(1,1)$ なので残る層は $\mathcal O(1,2)$、そのEuler標数は $2\cdot3=6$ です。
<!-- solution-end -->

### B3. 種数が正の場合

種数 $g=2$ の滑らかな射影整曲線で $a=4,b=5$ とする。対角を引く場合と二つの繊維を引く場合を比較せよ。

- Level: B
- ID: SAC1-B3

<!-- solution-start -->
**詳細解答。** 第4節の層のKünneth公式と古典的Riemann–Rochを二方向に適用すると、制限前は $(4+1-2)(5+1-2)=3\cdot4=12$。対角上の次数は $4+5=9$ なので、同じ曲線のRiemann–RochからEuler標数は $9+1-2=8$。差は4です。

[対角の命題](#prop-sac1-diagonal-rr) でも $(4-2)(5-2)-2=4$。繊維を引く場合は $(4-2)(5-2)=6$。同じ一般繊維上の次数減少でもEuler標数の差は $6-4=2=g$ です。
<!-- solution-end -->

### C1. 四つのtwistと符号

$S=\mathbb P^1\times\mathbb P^1$、$D=aV+bH$ とする。$V,H$ は第3節の繊維である。任意の整数 $a,b$ に対して四つのEuler標数の差

$$
\chi(D)-\chi(D-V)-\chi(D-H)+\chi(D-V-H)
$$

が1であることを示せ。$a=-2,b=0$ で零次切断だけの差も計算し、両者の違いを説明せよ。

- Level: C
- ID: SAC1-C1

<!-- solution-start -->
**詳細解答。** [積の命題](#prop-sac1-product-p1) を各twistに使うと

$$
\begin{aligned}
& (a+1)(b+1)-a(b+1)-(a+1)b+ab\\
&=(b+1)-b=1.
\end{aligned}
$$

特に $a=-2,b=0$ では四項の値から

$$
-1-(-2)-0+0=1
$$

を得ます。

第一方向の次数が $-2$ 又は $-3$ のため、四つとも大域切断は零。零次切断だけの四項差は0です。Euler標数の差が正しく1になるのは、負次数の一次群の寄与も含めたからです。繊維の交点 $(P_\infty,P_\infty)$ は局所座標で二つの独立な一次方程式で切られ、重複度1です。次講ではこの四項差と局所交点を結ぶ複体を計算します。
<!-- solution-end -->

## 参考文献

- [OpenAI, Synthetic arithmetic cohomology I. Construction and Riemann–Roch（2026年12月25日版）](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex), §1.1–1.3.
- R. Hartshorne, Algebraic Geometry, Springer, 1977, III §8（層コホモロジーのKünneth公式）, IV §1（曲線のRiemann–Rochと双対性）。
