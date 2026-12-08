# BSD7 Néron微分・実周期・複素周期・積分の規格化

## 1. 同じ曲線なのに周期が変わる理由

[BSDの実周期](../BSD1/index.md#def-bsd1-real-period) は全実点上の積分です。複素一様化で曲線をトーラスにしても、トーラスの尺度を指定しなければ積分の数値は決まりません。BSD4–5で整モデルとNéronモデルを整備した理由がここで効きます。有限素点で微分の尺度を固定し、その微分を実数・複素数へ移して積分します。

非特異な有理係数のWeierstrass方程式を

$$
E:y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6
$$

とし、左辺から右辺を引いた多項式を $F(x,y)$ とします。$F_x=\partial F/\partial x$ は $y$ を固定して、$F_y=\partial F/\partial y$ は $x$ を固定して微分したものです。曲線に沿う局所変数を $q$ とすれば $F(x(q),y(q))=0$ なので、連鎖律により

$$
F_x\frac{dx}{dq}+F_y\frac{dy}{dq}=0.
$$

これは曲線上の微分形式の等式 $F_xdx+F_ydy=0$ を意味します。従って有限点で

$$
\omega=\frac{dx}{F_y}=-\frac{dy}{F_x}
$$

と置けます。二つの表示は両分母が非零の部分で一致し、非特異性により少なくとも片方が使えます。

$F_y=2y+a_1x+a_3$ です。

[短いWeierstrass形への変換](../../EC/EC1/index.md#thm-ec1-short-form)では $Y=y+(a_1x+a_3)/2$ とし、さらに $x$ を定数だけ平行移動します。従って $\omega$ は短形の $dX/(2Y)$ になります。

[逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization)の積分座標 $z$ においてこれは $dz$ なので、複素曲線全体で零を持ちません。[群としての一様化](../../EC/EC3/index.md#thm-ec3-group-uniformization)では曲線の加法がトーラスの加法に対応します。定数 $z_0$ による平行移動の引き戻しは $d(z+z_0)=dz$ です。このように全ての点による平行移動で保存される微分を不変微分と呼びます。有理係数の微分と加法についてのこの等式は複素数への拡大で成立するので、元の有理数体上でも成立します。

## 2. 整モデルが微分の尺度を固定する

素数 $p$ に対し $R=\mathbb Z_p$、$K=\mathbb Q_p$ とします。

[Néronモデル](../BSD5/index.md#def-bsd5-neron-model)を $\mathcal N/R$ とし、単位元の切断を $e$ と書きます。

相対微分形式の単位元での値 $e^*\Omega^1_{\mathcal N/R}$ は、相対微分形式を単位元の切断に沿って引き戻した加群です。

基底環の元の微分は零とし、曲線方向の微分だけを残します。滑らかな相対次元1の群なので、この単位元での余接加群（微分の値が属する加群）は階数1の自由 $R$ 加群になります。平行移動によって単位元での値から曲線上の不変微分を復元できます。

局所座標 $t$ に対して $dt$ が余接加群の基底なら、次の同値性が成り立ちます。

$$
a\,dt\text{ が生成元}\quad\Longleftrightarrow\quad a\in R^\times.
$$

実際、生成元であることは、ある $b\in R$ が存在して

$$
dt=b(a\,dt),\qquad ba=1
$$

と書けること、すなわち係数が単元であることです。

<a id="def-bsd7-neron-differential"></a>

<!-- formal-statement-start -->
> **定義（Néron微分）**
> $E/K$ 上の零でない不変微分で、Néronモデル $\mathcal N/R$ の単位元における余接加群の生成元から得られるものを局所Néron微分という。
> $E/\mathbb Q$ 上の不変微分が全ての有限素点で局所Néron微分となるとき、大域Néron微分という。
<!-- formal-statement-end -->

局所的には単元倍の自由度が残ります。大域的には全素数で単元となる有理数は $\pm1$ だけなので、存在すれば符号だけが残ります。

<a id="prop-bsd7-minimal-differential"></a>

<!-- formal-statement-start -->
> **命題（最小モデルからのNéron微分）**
> $E/\mathbb Q$ の全ての素数で最小な整Weierstrass方程式を取る。この方程式に付随する微分

$$
\omega_E=\frac{dx}{2y+a_1x+a_3}
$$

> は大域Néron微分であり、符号を除き一意である。
<!-- formal-statement-end -->

### 証明の見取り図

最小モデルの無限遠点は剰余標数2や3でも滑らかです。[Néronモデルと正則モデルの比較](../BSD5/index.md#thm-bsd5-neron-existence)を用い、その点で微分が整環上の生成元であることを局所座標で示します。

<!-- proof-start -->
### 証明

$p$ を任意に固定します。射影座標で $Y\ne0$ の領域を取り、$t=-X/Y$、$w=-Z/Y$ と置きます。無限遠点は $(t,w)=(0,0)$、アフィン座標は $x=t/w,\ y=-1/w$ です。方程式に代入して $w^3$ を掛けると

$$
w=t^3+a_1tw+a_2t^2w+a_3w^2+a_4tw^2+a_6w^3.
$$

右辺を左辺へ移した式の $w$ 微分は原点で1です。従って単位元の近くでは $t$ が相対局所座標です。

$R[[t]]$ は $t$ の形式的冪級数の環です。$w(0)=0$ として係数を比較します。

$$
w=c_1t+c_2t^2+c_3t^3+c_4t^4+\cdots
$$

と置けば、次数1と2では右辺に寄与する項がなく（次数2では $c_1=0$ を使用）、次に次数3では $t^3$、次数4では $a_1tw$ が寄与します。

$$
c_1=c_2=0,\qquad c_3=1,\qquad c_4=a_1.
$$

以後も左辺の一次係数が1なので順次一意に決まります。従って $w=t^3v(t)$、$v(0)=1$ と書け、特に

$$
v(t)=1+a_1t+O(t^2).
$$

ここで $O(t^2)$ は $t^2R[[t]]$ に属する項を表します。剰余標数2でも微分の生成元を確認するため、2で割らずに計算します。右辺を移した方程式を $G(t,w)=0$ と書き、$G_w=\partial G/\partial w$（$t$ を固定）とすると、

$$
G_w=1-a_1t-a_2t^2-2a_3w-2a_4tw-3a_6w^2.
$$

曲線上では $w$ は $t$ の関数です。$w'=dw/dt$ と書き、$G_t=\partial G/\partial t$（$w$ を固定）とします。$G_w(0,0)=1$ なので原点の近傍では $G_w$ は単元です。$G(t,w(t))=0$ を $t$ で微分すると

$$
0=G_t+G_w\,w',\qquad w'=-\frac{G_t}{G_w}.
$$

商の微分を用いると

$$
dx=\frac{w-tw'}{w^2}\,dt,
\qquad
2y+a_1x+a_3=\frac{-2+a_1t+a_3w}{w}.
$$

ここで $G=0$ を使うと

$$
wG_w+tG_t=w(-2+a_1t+a_3w).
$$

実際、左辺を展開すると

$$
\begin{aligned}
wG_w+tG_t={}&w-3t^3-2a_1tw-3a_2t^2w\\
&-2a_3w^2-3a_4tw^2-3a_6w^3.
\end{aligned}
$$

ここから $3G=0$ を引けば右辺になります。従って一般ファイバーの $w\ne0$ かつ $-2+a_1t+a_3w\ne0$ の領域では

$$
\begin{aligned}
\omega_E
&=\frac{w-tw'}{w(-2+a_1t+a_3w)}\,dt\\
&=\frac{wG_w+tG_t}{G_w\,w(-2+a_1t+a_3w)}\,dt\\
&=\frac{dt}{G_w}.
\end{aligned}
$$

この等式により、元の分母が定義されない単位元にも右辺で正則に延長できます。

右辺は $G_w(0,0)=1$ より単位元で整かつ生成元です。[Néronモデルと正則モデルの比較](../BSD5/index.md#thm-bsd5-neron-existence)によって最小Weierstrassモデルの滑らかな開部分は $\mathcal N^0$ と一致します。単位元はそこに属するので、この生成元は局所Néron微分を与えます。

$p$ は任意でした。別の大域Néron微分は不変微分の一次元性により $c\omega_E$ と書けます。各 $p$ で生成元であるため $v_p(c)=0$。有理数を既約分数で書くと分子・分母とも絶対値1です。従って $c=\pm1$ です。
<!-- proof-end -->

<!-- definition-example-start: def-bsd7-neron-differential -->
**定義の確認**。 $E:y^2=x^3-x$ では [Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) に $A=-1,B=0$ を代入すると

$$
\Delta=-16(4A^3+27B^2)=64=2^6.
$$

[判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion)より楕円曲線です。$v_p(\Delta)$ は判別式に含まれる素数 $p$ の指数で、2では6、他では0です。全素数で判別式指数が12未満なので [最小モデルの判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) によって全素数で最小です。

[最小モデルからのNéron微分](#prop-bsd7-minimal-differential)の証明で用いた座標に係数を代入すると $G=w-t^3+tw^2$ なので $G_w=1+2tw$。単位元で $dt/G_w$ の係数は1です。これは $R$ の単元なので余接加群の生成元であり、第1節の議論により曲線上では非零不変微分です。

従って $\omega_E=dx/(2y)$ は全ての素点で生成元を与え、定義を満たします。$2\omega_E$ は2進単位元での係数が2となり生成元ではありません。
<!-- definition-example-end -->

### 座標変換で何が変わるか

<a id="prop-bsd7-differential-scaling"></a>

<!-- formal-statement-start -->
> **命題（Weierstrass微分の尺度変換）**
> 標数0の体 $k$ 上で、二つの非特異なWeierstrass方程式が次の変換で結ばれるとする。$u,r,s,t\in k$ は定数とし、プライムは微分ではなく新座標・新方程式の印とする。

$$
x=u^2x'+r,\qquad y=u^3y'+su^2x'+t,\quad u\ne0.
$$

> 旧方程式の微分を $\omega$、新方程式の微分を $\omega'$、新座標から旧座標への同型を $\phi$ とすると、

$$
\phi^*\omega=u^{-1}\omega'.
$$
<!-- formal-statement-end -->

### 証明の見取り図

$x$ の微分は $u^2$ 倍、$y$ を含む分母は $u^3$ 倍です。一般形でも交差項の係数が打ち消し合います。

<!-- proof-start -->
### 証明

[許されるWeierstrass座標変換](../../EC/EC1/index.md#prop-ec1-admissible-change)に従い、旧式へ代入して $u^6$ で割ると新しい交差項と一次の $y'$ 項の係数は

$$
a_1'=\frac{a_1+2s}{u},
\qquad
a_3'=\frac{a_3+a_1r+2t}{u^3}.
$$

従って分母は

$$
2y+a_1x+a_3=u^3(2y'+a_1'x'+a_3').
$$

一方 $dx=u^2dx'$ です。商を取れば主張を得ます。正則微分の等式なので分母が零の点にも延長されます。
<!-- proof-end -->

例えば最小方程式 $y'^2=x'^3-x'$ から $x=4x',y=8y'$ と置けば $y^2=x^3-16x$ になります。この式の微分は最小式の半分です。同型であっても整モデルを変えてしまえば周期の数値は変わります。

## 3. 実根の個数と周期

短形 $Y^2=f(X)=X^3+AX+B$ に移し、微分を $dX/(2Y)$ とします。短形の係数が有理数でも整である必要はありません。ここでは元の最小式から $u=1$ の変換で得た短形を使えば微分の尺度が保存されます。

実点では $f(X)\ge0$ の区間に上下の二枝があり、各有限単根で接続します。無限遠の二枝も無限遠点で接続します。従って実根が一個なら一成分、三個なら二成分です。

<a id="prop-bsd7-real-period-integral"></a>

<!-- formal-statement-start -->
> **命題（実周期の根による積分表示）**
> 非特異な実短形曲線 $E:Y^2=f(X)$ の微分を $dX/(2Y)$ とする。$f$ の実根が一個 $e$ なら全実点上の絶対値積分は

$$
I=\int_e^\infty\frac{dX}{\sqrt{f(X)}}.
$$

> 相異なる三実根 $e_1<e_2<e_3$ があるなら

$$
I=\int_{e_3}^\infty\frac{dX}{\sqrt{f(X)}}
+\int_{e_1}^{e_2}\frac{dX}{\sqrt{f(X)}}.
$$

> 三実根の場合、二つの積分は等しく、全ての積分は有限かつ正である。
<!-- formal-statement-end -->

### 証明の見取り図

各枝の微分の絶対値を加えます。二成分の場合は群の平行移動が成分を交換し、微分が保存されるので積分が等しくなります。

<!-- proof-start -->
### 証明

三次式は首係数が正で、単根で符号を変えます。一根の場合は $[e,\infty)$、三根の場合は $[e_1,e_2]$ と $[e_3,\infty)$ で非負です。区間の内部では $Y=\pm\sqrt{f(X)}$。どちらの枝の絶対値微分も

$$
\frac{|dX|}{2\sqrt{f(X)}}
$$

となるので、二枝を足せば主張の積分式になります。

単根 $e_i$ の近傍では $f(X)=(X-e_i)g(X)$、$g(e_i)\ne0$ です。非負となる側から近づくと $1/\sqrt{f(X)}$ は定数倍の $|X-e_i|^{-1/2}$ で上から抑えられます。この関数は有限区間で積分可能です。

無限遠では $f(X)/X^3\to1$ なので十分大きい $X$ に対して $f(X)\ge X^3/2$。従って被積分関数は $\sqrt2 X^{-3/2}$ 以下で、尾部も収束します。区間内部では正なので積分は正です。

三根の場合、無限遠点を含む成分を $H$ とし、有限な閉曲線の成分から点 $P$ を選びます。平行移動 $Q\mapsto P+Q$ は連続な逆写像 $Q\mapsto Q-P$ を持つ同型です。

従って $H$ を $P$ を含む連結成分へ全単射で写します。第1節で示した微分の平行移動不変性により絶対値積分も保存されます。よって二つの積分は等しいです。
<!-- proof-end -->

$y^2=x^3-x$ なら $e_1=-1,e_2=0,e_3=1$ です。正の実数

$$
J=\int_1^\infty\frac{dx}{\sqrt{x^3-x}}
$$

に対し全実周期は $2J$ です。直接にも $x=-1/v$ を有限区間 $[-1,0)$ に代入すると $dx=dv/v^2$、$x^3-x=(v^2-1)/v^3$ なので

$$
\int_{-1}^0\frac{dx}{\sqrt{x^3-x}}
=\int_1^\infty\frac{dv}{\sqrt{v^3-v}}.
$$

符号も端点も整合しています。一方 $y^2=x^3+x$ は実根0だけなので全実周期は一つの積分です。

## 4. 複素格子から同じ係数を読む

[楕円曲線の周期格子](../../EC/EC3/index.md#def-ec3-period-lattice)を $\Lambda$ とし、実係数の微分 $\omega$ を使います。閉路を共役にすると積分も共役になるので $\bar\Lambda=\Lambda$ です。

[逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization)で原点から積分した座標では $\omega$ が $dz$ に対応します。EC3の短形の微分と異なる非零不変微分でも、定数倍だけの違いなので積分座標と格子を同じ定数倍にすれば成り立ちます。実係数の微分では共役経路の積分が元の積分の共役となるため、複素共役は格子で割った点 $[z]\mapsto[\bar z]$ に対応します。

<a id="prop-bsd7-real-lattice"></a>

<!-- formal-statement-start -->
> **命題（実成分数と格子の基本周期）**
> 実楕円曲線上の実係数の非零不変微分 $\omega$ による周期格子を $\Lambda$ とする。$\Lambda\cap\mathbb R=\mathbb Z\alpha$ を満たす $\alpha>0$ が存在する。
> 格子は基底 $\alpha,\beta$ を持ち、$\beta$ を適切に選ぶと

$$
\beta=ib\quad\text{または}\quad\beta=\alpha/2+ib,\qquad b>0.
$$

> 前者の実点は二成分、後者は一成分である。実成分数を $c_\infty$ とすると

$$
\int_{E(\mathbb R)}|\omega|=c_\infty\alpha.
$$
<!-- formal-statement-end -->

### 証明の見取り図

共役で閉じた格子から実方向の最小周期を選びます。共役固定点の条件 $z-\bar z\in\Lambda$ を解けば、実点がどの水平線にあるか分かります。

<!-- proof-start -->
### 証明

格子は実平面を張るので実部が非零の格子点 $\lambda$ が存在します。$\lambda+\bar\lambda$ は非零の実格子点です。離散性により正の実格子点には最小値 $\alpha$ が存在し、整数除法により全ての実格子点は $\alpha$ の整数倍です。

任意の格子基底における $\alpha$ の整数係数は互いに素です。共通因子 $d>1$ があれば $\alpha/d$ がより小さい正の実格子点になってしまうためです。

元の基底を $\lambda_1,\lambda_2$ とし、$\alpha=a\lambda_1+d\lambda_2$ と書きます。

互いに素な $a,d$ について整数 $h,k$ を $ah+dk=1$ となるよう選び、$\beta=-k\lambda_1+h\lambda_2$ とします。$\alpha,\beta$ が格子の基底となるには、元の基底を整数結合で復元できることも必要です。新旧の座標の関係は

$$
(\alpha,\beta)=(\lambda_1,\lambda_2)
\begin{pmatrix}a&-k\\d&h\end{pmatrix}.
$$

右の行列は行列式 $ah+dk=1$ を持ち、逆行列は

$$
\begin{pmatrix}h&k\\-d&a\end{pmatrix}.
$$

従って $\lambda_1=h\alpha-d\beta$、$\lambda_2=k\alpha+a\beta$ も整数結合です。両者は同じ格子を生成し、行列が可逆なので実線形独立でもあります。これで $\alpha,\beta$ は格子の基底になります。符号を変えて $\operatorname{Im}\beta=b>0$ とします。

$\beta+\bar\beta$ は実格子点なので $\beta+\bar\beta=m\alpha$。従って $\operatorname{Re}\beta=m\alpha/2$。$\beta$ に $\alpha$ の整数倍を加減すれば実部は0または $\alpha/2$ になります。

実点に対応する固定点は $2i\operatorname{Im}z\in\Lambda$ を満たします。

長方形の場合、$2i\operatorname{Im}z=m\alpha+nib$ なので $m=0$、$\operatorname{Im}z=nb/2$。格子で割ると高さ0と $b/2$ の二本の水平線が残ります。

斜めの場合、$2i\operatorname{Im}z=m\alpha+n(\alpha/2+ib)$ なので $m+n/2=0$。従って $n$ は偶数で、$\operatorname{Im}z$ は $b$ の整数倍です。格子で割ると高さ0の一本に帰着します。

各水平線では $dz=dx$ であり、一周の最小正の長さは $\alpha$。従って一成分の積分は $\alpha$ で、成分数を掛ければ全実点の積分になります。
<!-- proof-end -->

例えば $\Lambda=\mathbb Z+2i\mathbb Z$ なら $\alpha=1$ で実点の水平線は高さ0と1、全実周期は2です。$\Lambda=\mathbb Z+(1/2+2i)\mathbb Z$ では高さ0だけが残り、全実周期は1です。

複素側には面積による規格化もあります。ここで $z=x+iy$ の $x,y$ は積分座標の実部・虚部であって、Weierstrass方程式の座標ではありません。向きは $(x,y)$ の順とします。$\bar\omega$ は微分形式の複素共役、$\wedge$ は外積（1形式を入れ替えると符号が反転し、同じ1形式の外積は零）です。[逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization)の積分座標で $\omega=dz=dx+i\,dy$ とすると

$$
\begin{aligned}
dz\wedge d\bar z
&=(dx+i\,dy)\wedge(dx-i\,dy)\\
&=-i\,dx\wedge dy+i\,dy\wedge dx\\
&=-2i\,dx\wedge dy.
\end{aligned}
$$

従って $i/2$ を掛ければ通常の正の面積形式になります。これを曲線全体で積分した量を定義します。

<a id="def-bsd7-complex-period-area"></a>

<!-- formal-statement-start -->
> **定義（複素周期面積）**
> 複素楕円曲線 $E$ と非零不変微分 $\omega$ に対し、

$$
A_{\mathbb C}(E,\omega)=\frac{i}{2}\int_{E(\mathbb C)}
\omega\wedge\bar\omega
$$

> を複素周期面積とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd7-complex-period-area -->
**定義の確認**。$\omega=dz$ とすれば $(i/2)dz\wedge d\bar z=dx\wedge dy$。例えば基底 $1,2i$ の基本領域は幅1、高さ2なので積分値は2です。座標 $(x,y)$ の順で積分した正の面積となります。
<!-- definition-example-end -->

<a id="prop-bsd7-complex-area"></a>

<!-- formal-statement-start -->
> **命題（複素周期面積の格子表示）**
> $\omega$ の周期格子の任意の基底を $\lambda_1,\lambda_2$ とすると

$$
A_{\mathbb C}(E,\omega)=
|\operatorname{Im}(\bar\lambda_1\lambda_2)|.
$$

> 微分を $c\omega$ に替えると、$c\in\mathbb C^\times$ に対して面積は $|c|^2$ 倍となる。
<!-- formal-statement-end -->

### 証明の見取り図

格子の平行四辺形を単位正方形でパラメータ化し、面積のJacobianを計算します。

<!-- proof-start -->
### 証明

[逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization)により、基本領域上で $\omega=dz$ として積分できます。基本領域のパラメータを

$$
z=s\lambda_1+t\lambda_2,\qquad 0\le s,t<1
$$

と置きます。格子基底を $\lambda_j=a_j+ib_j$（実係数）と書けば、

$$
x=a_1s+a_2t,\qquad y=b_1s+b_2t
$$

です。この座標変換の面積倍率を求めるため、$(s,t)$ による $(x,y)$ の偏微分を並べたJacobian行列を作ります。行列は

$$
\begin{pmatrix}
\operatorname{Re}\lambda_1&\operatorname{Re}\lambda_2\\
\operatorname{Im}\lambda_1&\operatorname{Im}\lambda_2
\end{pmatrix}.
$$

その行列式は $a_1b_2-a_2b_1$ です。一方

$$
\bar\lambda_1\lambda_2
=(a_1a_2+b_1b_2)+i(a_1b_2-b_1a_2).
$$

従って行列式は $\operatorname{Im}(\bar\lambda_1\lambda_2)$。格子基底は実線形独立なので行列式は非零です。面積は向きによらないため、絶対値を取って単位正方形上で積分すれば公式を得ます。境界は面積0なので重複は積分に寄与しません。

微分を替えれば

$$
(c\omega)\wedge\overline{c\omega}=|c|^2\omega\wedge\bar\omega
$$

なので尺度変換の式も従います。
<!-- proof-end -->

実格子の表示では面積は $\alpha b$ です。実周期 $c_\infty\alpha$ とは次元も異なります。文献が $i\int\omega\wedge\bar\omega$ を複素周期と書く場合は、本講の面積の2倍です。名前だけでなく積分の係数を確認します。

## 5. モジュラー形式との接続に向けて

後のBSD12ではモジュラー曲線から $E$ への写像 $\pi$ と、正規化されたモジュラー形式に対応する微分 $\eta$ が登場します。

その際、引き戻し $\pi^*\omega_E=c_M\eta$ に現れる係数 $c_M$ がManin定数です。今はその存在や整数性を証明に使いません。

この係数は写像と二つの微分の規格化に依存します。例えば閉路 $\gamma$ に対して、この等式が与えられているなら積分の引き戻しにより

$$
\int_{\pi\circ\gamma}\omega_E=c_M\int_\gamma\eta.
$$

しかし左辺は格子の一周期とは限らず、整数倍や複数周期の和かもしれません。Manin定数と基本周期を同一視できない理由です。

## 6. 演習

<a id="bsd7-a1"></a>

### A1. 一般形の微分

- Level: A

$y^2+xy+y=x^3-x+1$ の微分を $dx$ と $dy$ の二通りで表せ。分母が零になる場合にどう読むかも述べよ。

<!-- solution-start -->
### 詳細解答

$F=y^2+xy+y-x^3+x-1$ なので $F_y=2y+x+1$、$F_x=y-3x^2+1$。曲線に沿って $F_xdx+F_ydy=0$ から

$$
\omega=\frac{dx}{2y+x+1}
=\frac{dy}{3x^2-y-1}.
$$

非特異点では両偏微分が同時に零にはならないので、片方の分母が零ならもう一方の表示を使います。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants)を計算すると

$$
b_2=1,\quad b_4=-1,\quad b_6=5,\quad b_8=1.
$$

従って

$$
\Delta=-1+8-675-45=-713\ne0.
$$

よって[判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion)から曲線は非特異です。
<!-- solution-end -->

<a id="bsd7-a2"></a>

### A2. 最小性と微分

- Level: A

$y^2=x^3+x$ の判別式を求め、$dx/(2y)$ と $3dx/(2y)$ のどちらが大域Néron微分か判定せよ。

<!-- solution-start -->
### 詳細解答

[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) に $A=1,B=0$ を代入すると $\Delta=-16\cdot4=-64$。全素数で判別式指数は6または0で12未満です。[最小モデルの判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion)により大域最小です。

[最小モデルからのNéron微分](#prop-bsd7-minimal-differential)より $\omega=dx/(2y)$ は大域Néron微分。$3\omega$ は3進余接加群の生成元を3倍したものなので3進単元倍ではなく、生成元ではありません。
<!-- solution-end -->

<a id="bsd7-a3"></a>

### A3. 一成分の積分

- Level: A

$y^2=x^3+1$ に対する $dx/(2y)$ の全実点上の絶対値積分を表示し、有限である理由を説明せよ。

<!-- solution-start -->
### 詳細解答

$x^3+1=(x+1)(x^2-x+1)$ で後者は全実数で正なので実根は $-1$ だけです。[実周期の積分表示](#prop-bsd7-real-period-integral) を適用すると

$$
I=\int_{-1}^\infty\frac{dx}{\sqrt{x^3+1}}.
$$

根 $-1$ の近くでは $x^2-x+1\to3$ なので被積分関数は定数倍の $(x+1)^{-1/2}$ 以下です。無限遠では $x\ge1$ で $x^3+1\ge x^3$ なので $x^{-3/2}$ 以下です。両端とも積分可能です。
<!-- solution-end -->

<a id="bsd7-a4"></a>

### A4. 格子から面積

- Level: A

実微分の周期格子が $3\mathbb Z+(3/2+4i)\mathbb Z$ とする。全実周期と複素周期面積を求めよ。

<!-- solution-start -->
### 詳細解答

[実成分数と格子の基本周期](#prop-bsd7-real-lattice)において $\alpha=3,b=4$ の斜めの型なので実点は一成分です。全実周期は3。[複素周期面積の格子表示](#prop-bsd7-complex-area)から

$$
A_{\mathbb C}=|\operatorname{Im}(3(3/2+4i))|=12.
$$

微分を2倍すれば全実周期は6、面積は48となります。
<!-- solution-end -->

<a id="bsd7-b1"></a>

### B1. 非最小モデルの周期

- Level: B

$E':y'^2=x'^3-x'$ と $E:y^2=x^3-81x$ を $x=9x',y=27y'$ で結ぶ。各方程式の微分による実周期と複素周期面積の比（$E/E'$）を求め、BSD式に使うべき方程式を判定せよ。

<!-- solution-start -->
### 詳細解答

変換により $y^2=729y'^2=729(x'^3-x')=x^3-81x$。尺度は $u=3$ です。

[Weierstrass微分の尺度変換](#prop-bsd7-differential-scaling)より引き戻しは $\omega'/3$ です。

よって全実点の積分比は $1/3$、[複素周期面積の尺度変換](#prop-bsd7-complex-area)より面積比は $1/9$。

[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants)と[座標変換による判別式の変換則](../../EC/EC1/index.md#prop-ec1-admissible-change)から

$$
\Delta(E')=64,\qquad \Delta(E)=3^{12}\cdot64
$$

です。ここでは判別式は各方程式のものです。

$E'$ は3で指数0の整モデルなので $E$ は3で最小ではありません。さらに $E'$ は全素数で指数12未満なので[最小モデルの判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion)より大域最小です。BSD式には $E'$ の微分による全実周期を用います。
<!-- solution-end -->

<a id="bsd7-b2"></a>

### B2. 二成分の積分を置換で照合

- Level: B

$y^2=x(x-a)(x+a)$、$a>0$ の二成分の絶対値積分が等しいことを、$x=-a^2/v$ を使って確かめよ。

<!-- solution-start -->
### 詳細解答

根は $-a,0,a$ で、[実周期の積分表示](#prop-bsd7-real-period-integral)により有限成分の積分は $[-a,0]$、無限遠成分は $[a,\infty)$ 上の積分です。

有限成分で $x=-a^2/v$ と置くと $v$ は $a$ から $\infty$ へ増え、

$$
dx=\frac{a^2}{v^2}dv,\qquad
x(x^2-a^2)=\frac{a^4(v^2-a^2)}{v^3}.
$$

$a>0$ なので平方根は $a^2\sqrt{v^2-a^2}/v^{3/2}$。従って

$$
\frac{dx}{\sqrt{x(x^2-a^2)}}=
\frac{dv}{\sqrt{v(v^2-a^2)}}.
$$

積分区間も一致し、両積分が等しいことが分かります。
<!-- solution-end -->

<a id="bsd7-b3"></a>

### B3. 基底を変えても実成分は変わらない

- Level: B

$\Lambda=2\mathbb Z+(3+5i)\mathbb Z$ について、共役不変性、実格子、固定点の水平線、面積を求めよ。

<!-- solution-start -->
### 詳細解答

$\overline{3+5i}=6-(3+5i)$ は格子に属し、共役は逆写像が自分自身なので格子を保ちます。虚部が零になるには第二基底の係数が0なので、実格子は $2\mathbb Z$。第二基底から2を引けば $1+5i$ となります。

固定点条件は $2i\operatorname{Im}z=2m+n(1+5i)$。実部から $2m+n=0$ なので $n$ は偶数です。虚部から $\operatorname{Im}z=5n/2$ となり、高さは5の整数倍。格子で移せば高さ0だけが残ります。

[実成分数と格子の基本周期](#prop-bsd7-real-lattice)に従い全実周期は2、[面積公式](#prop-bsd7-complex-area)により面積は $2\cdot5=10$ です。元の基底でも虚部は同じ5なので面積は10です。
<!-- solution-end -->

<a id="bsd7-c1"></a>

### C1. 三種類の係数を区別する

- Level: C

$E:y^2=x^3-x$ の最小式の基本正実周期を $\alpha$、複素周期面積を $A$ とする。$x=4x',y=8y'$ により同型な非最小式 $y^2=x^3-16x$ を作る（ここでは $x',y'$ は最小式の座標）。次を求めよ。

1. 最小式と非最小式の全実周期。
2. 両方の複素周期面積。
3. 別の曲線からの写像で $\pi^*\omega_E=3\eta$ と与えられ、ある閉路の像の周期が $2\alpha$ だったときの $\eta$ の積分。これを基本周期と断定できるか。

<!-- solution-start -->
### 詳細解答

1. 最小式は三実根 $-1,0,1$ を持ち、[実周期の積分表示](#prop-bsd7-real-period-integral)より二成分です。

   [格子の基本周期](#prop-bsd7-real-lattice)により全実周期は $2\alpha$。

   非最小式の微分を最小式へ引き戻すと [尺度変換](#prop-bsd7-differential-scaling) で $u=2$ なので半分となります。全実周期は $\alpha$ です。
2. 最小式の面積は $A$ です。非最小式では微分が半分なので [面積の尺度変換](#prop-bsd7-complex-area) により $A/4$ です。
3. 閉路を $\gamma$ とすると、引き戻しの積分により

$$
2\alpha=\int_{\pi\circ\gamma}\omega_E
=3\int_\gamma\eta.
$$

従って $\eta$ の積分は $2\alpha/3$ です。これは一つの閉路についての値であり、全閉路の周期群を計算していないため基本周期とは断定できません。

成分数2、座標尺度2、引き戻し係数3は別の由来を持ち、相互に置き換えられません。
<!-- solution-end -->

## 7. 次講への接続

有限素点で生成元を固定することで、実・複素積分を曲線の算術と整合する尺度で読めました。次は点の有限位数部分を素数の冪ごとに調べ、その逆極限とGalois作用を扱います。

## 参考文献

- J. H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Springer, 1994, Chapter IV, §§5–6（最小モデルとNéronモデルの比較はBSD5で引用）。
- J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Springer, 2009, Chapter III, §1（Weierstrass方程式と不変微分）、Chapter VI, §5（複素一様化）。
