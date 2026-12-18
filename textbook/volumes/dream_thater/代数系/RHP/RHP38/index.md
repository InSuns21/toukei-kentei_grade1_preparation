# RHP38 seesawと測度付き周期写像

前提講座：[RHP10 Weil表現とtheta核の整数構造](../RHP10/index.md)、[RHP16 Bessel–Poincaré級数と周期写像](../RHP16/index.md)、[RHP33 外部定理と原典の仮定](../RHP33/index.md)、[RHP37 Hecke射影・局所分母と短形式の生成](../RHP37/index.md)。

## 1. 整な写像を内積で測るには

RHP37では短い源形式の族とその像を扱った。次に必要なのは、有限群による平行移動で像がどれだけ広がるかを測ることである。整数係数の写像を構成できたとしても、その列の長さや列同士の内積は別の問題である。

[RHP16の条件付きBesselId](../RHP16/index.md#thm-rhp16-bessel-id) は周期と内積を結び付ける。今回は、そこで同定した写像を**どの測度、どの座標、どの倍率で測るか**を追う。定数倍は像の次元を変えないが、内積の二乗和を変える。この違いが Theorem B の二つの評価に直結する。

Adriazola の固定稿 canonical §B の記号に合わせ、源空間を $X$、標的を $Y$、周期から構成する写像を $\Pi:X\to Y$ とする。まず有限模型で測度を確認し、次いで共通の積分核から得られる周期関係、規格化した写像のブロック、絶対収束の順に進む。

## 2. 安定化群を含む商の重み

有限群 $H$ が有限集合 $D$ に作用するとき、点 $d$ を動かして得られる集合 $Hd$ を軌道といい、

$$
H_d=\{h\in H:hd=d\}
$$

を安定化群という。作用で不変な関数は軌道上で一定である。全点の計数測度を $|H|$ で割って軌道へ押し出すと、軌道ごとの重みが異なる。

$|H|$ や $|H_d|$ は群の元の個数を表す。点 $d'=hd$ の安定化群は $hH_dh^{-1}$ であり、共役による全単射で位数が等しいため、代表点によらず軌道に重みを与えられる。

<a id="def-rhp38-orbit-weight"></a>

<!-- formal-statement-start -->
> **定義（安定化群付き軌道重み）**
>
> 有限群 $H$ が有限集合 $D$ に作用する。軌道の集合 $H\backslash D$ 上で、軌道 $Hd$ の測度を

$$
w(Hd)=\frac1{|H_d|}
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp38-orbit-weight -->
**定義の確認**

位数2の群が集合 $\{a,b,c\}$ に作用し、非単位元が $a,b$ を交換し $c$ を固定する。単位元を $1$ と書く。

交換する元は $a,b$ のどちらも固定しないため $H_a=H_b=\{1\}$ である。したがって軌道 $\{a,b\}$ の重みは1である。

点 $c$ は両方の群元が固定するので $H_c=H$。したがって軌道 $\{c\}$ の重みは $1/2$。代表を替えても重みは同じであり、全体積は $3/2$ となる。確率測度ではない。
<!-- definition-example-end -->

<a id="prop-rhp38-orbit-integration"></a>

<!-- formal-statement-start -->
> **命題（有限商の積分と安定化群）**
>
> 有限群 $H$ が有限集合 $D$ に作用し、$F:D\to\mathbb C$ が $H$ 不変なら

$$
\frac1{|H|}\sum_{d\in D}F(d)
=\sum_{Hd\in H\backslash D}\frac{F(d)}{|H_d|}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各軌道に何点含まれるかを数え、全点の和を軌道の和に分ける。

<!-- proof-start -->
### 証明

$h_1d=h_2d$ と $h_2^{-1}h_1\in H_d$ は同値である。したがって写像 $h\mapsto hd$ の各逆像は $|H_d|$ 元を持つ。

よって $|Hd|=|H|/|H_d|$。また $d'=hd$ なら $H_{d'}=hH_dh^{-1}$ であり、安定化群の位数は代表に依存しない。$F$ は軌道上一定だから

$$
\frac1{|H|}\sum_{z\in Hd}F(z)
=\frac{|Hd|}{|H|}F(d)
=\frac{F(d)}{|H_d|}.
$$

全軌道は互いに交わらず $D$ を覆うので加えればよい。
<!-- proof-end -->

上の例で $F(a)=F(b)=2,\ F(c)=6$ とすると、全点の和を2で割った値は5である。軌道を単に一回ずつ数えると8になり、正しい値を得られない。

実際のアデール群の商では [Bessel級数の絶対収束と展開](../RHP16/index.md#thm-rhp16-unfold) で用いた Haar 測度と商積分公式に従う。有限模型の重みは、離散安定化群が有限である場合の体積計算の理由を示すものであり、一般の商に有限個の軌道しかないことを主張するものではない。

### 有限レベルの体積

コンパクト開部分群 $K$ とその有限指数部分群 $K_{\rm pr}$ を考える。$\operatorname{vol}$ は同じ Haar 測度による体積、$[K:K_{\rm pr}]$ は左剰余類の個数を表す。

Haar 測度の左不変性により各剰余類 $kK_{\rm pr}$ の体積は同じである。剰余類を $m=[K:K_{\rm pr}]$ 個に分割すれば

$$
\operatorname{vol}(K_{\rm pr})
=\frac{\operatorname{vol}(K)}{m}.
$$

一方、ユニポテント群の有理点による商の体積を $\nu>0$ とする。$\nu$ はここで使う Haar 測度に関する共体積である。有限レベルの体積と $\nu$ をともに1と置く理由はない。

## 3. 共通核から二方向の周期を得る

二つの群の商を $D_1,D_2$、それぞれの測度を $\mu_1,\mu_2$ とする。[seesaw identity](../../AFR/AFR21/index.md#thm-afr21-seesaw-identity) の積分交換を、測度の倍率も含めて追う。

theta 核を $K(x,y)$ とし、ここでは共通の可測関数として扱う。試験関数 $f(x),g(y)$ を選ぶ。

[RHP33の測度変更による内積と係数の変換](../RHP33/index.md#prop-rhp33-measure) と同じく、本講の内積は第1変数について線形、第2変数について共役線形とする。例えば

$$
\langle f,h\rangle_{\mu_1}=\int_{D_1}f\overline h\,d\mu_1,
\qquad
\|f\|_{\mu_1}^2=\langle f,f\rangle_{\mu_1}
$$

と書く。上線は複素共役、$d\mu_1(x)$ は変数 $x$ に関する測度積分を示す。核を用いた二方向の積分を

$$
Tg(x)=\int_{D_2}K(x,y)g(y)\,d\mu_2(y),
$$

$$
T^\dagger f(y)=\int_{D_1}\overline{K(x,y)}f(x)\,d\mu_1(x)
$$

と書く。ここでは各 $\mu_i$ を $\sigma$ 有限（有限測度の可測集合の可算和で全空間を覆える）とし、核は積測度、試験関数は各測度について二乗可積分とする。

$\|K\|_2$ は積測度 $\mu_1\times\mu_2$ でのノルムである。

$T$ は $y$ を積分して $x$ の関数を作り、$T^\dagger$ は共役核で逆方向の積分を行う。この仮定のもとで両写像は二乗可積分な関数を返す。一般の保型核についてこの仮定を自動的に満たすとはしない。

<a id="prop-rhp38-measured-adjoint"></a>

<!-- formal-statement-start -->
> **命題（共通核の測度付き随伴関係）**
>
> $\sigma$ 有限測度空間 $(D_1,\mu_1),(D_2,\mu_2)$ と積測度で二乗可積分な複素核 $K$ をとる。各空間で二乗可積分な複素関数 $f,g$ に対し、$Tg$ と $T^\dagger f$ を上の核積分で定め、第1変数線形の内積を用いると

$$
\langle Tg,f\rangle_{\mu_1}
=\langle g,T^\dagger f\rangle_{\mu_2}.
$$

> 測度を $\mu'_1=a\mu_1,\ \mu'_2=b\mu_2$（$a,b>0$）に変更し、核を固定するなら $T'=bT,\ (T')^\dagger=aT^\dagger$ となり、両側の内積は元の $ab$ 倍になる。
<!-- formal-statement-end -->

### 証明の見取り図

共通核と試験関数の積の絶対値が可積分であることを確かめてから順序を交換する。内積の測度と核の積分の測度は別々に倍率を与える。

<!-- proof-start -->
### 証明

積空間の関数 $|f(x)g(y)|$ の二乗積分は、非負関数に対する [Tonelliの定理](../../../解析系/F0/F0-00D2C/index.md#thm-tonelli) により $\|f\|_{\mu_1}^2\|g\|_{\mu_2}^2$。[二乗可積分関数のCauchy–Schwarz不等式](../../../解析系/F0/F0-00D2D/index.md#cor-f0-00d2d-01) を積空間で適用すると

$$
\int_{D_1\times D_2}|K(x,y)g(y)\overline{f(x)}|
\,d(\mu_1\times\mu_2)
\le\|K\|_2\|g\|_{\mu_2}\|f\|_{\mu_1}.
$$

またほとんどすべての $x$ で核の $y$ に関する二乗積分は有限である。各 $x$ で Cauchy–Schwarz を使うと

$$
|Tg(x)|^2\le
\left(\int_{D_2}|K(x,y)|^2\,d\mu_2(y)\right)\|g\|_{\mu_2}^2.
$$

これを $x$ に関して積分し、[Tonelli の定理](../../../解析系/F0/F0-00D2C/index.md#thm-tonelli) を使えば

$$
\|Tg\|_{\mu_1}^2
\le\|K\|_2^2\|g\|_{\mu_2}^2.
$$

$T^\dagger$ についても、各 $y$ を固定して $x$ に関して Cauchy–Schwarz を適用すると $\|T^\dagger f\|_{\mu_2}^2\le\|K\|_2^2\|f\|_{\mu_1}^2$。したがって両内積が定義できる。

[Fubiniの定理](../../../解析系/F0/F0-00D2C/index.md#thm-f0-00d2c-02) の絶対可積分性の仮定を満たしたので（複素関数には実部・虚部それぞれに適用する）、

$$
\begin{aligned}
\langle Tg,f\rangle_{\mu_1}
&=\int_{D_1}\int_{D_2}K(x,y)g(y)\overline{f(x)}\,d\mu_2\,d\mu_1\\
&=\int_{D_2}g(y)\overline{\int_{D_1}\overline{K(x,y)}f(x)\,d\mu_1}\,d\mu_2\\
&=\langle g,T^\dagger f\rangle_{\mu_2}.
\end{aligned}
$$

測度の倍率を積分に出すと $T'=bT$ と $(T')^\dagger=aT^\dagger$。さらに外側の内積の測度が $a$ または $b$ 倍になる。両倍率は正の実数なので共役による変化はなく、両辺とも $ab$ 倍になる。
<!-- proof-end -->

例えば各商が一点で重みが2と3、$K=1+i,\ f=1,\ g=2$ とする。$Tg=6(1+i)$、$T^\dagger f=2(1-i)$ で、両内積は $12(1+i)$ である。随伴の核に共役を入れないと右辺の虚部の符号が逆になる。

RHP16の [seesaw鎖の係数会計](../RHP16/index.md#prop-rhp16-chain) では、核の同定後に組ごとの係数を追った。本節の計算はその係数のうち、測度変更で生じる部分を特定する。実際の二段移送には、同じ theta 核を二つの商から得ること、試験関数の変換、指標、非零の比例係数、および積分交換が必要である。核の同一性は [Fubiniの定理](../../../解析系/F0/F0-00D2C/index.md#thm-f0-00d2c-02) からは得られない。

## 4. 同一の写像でPetersson内積を計算する

保型関数の二乗可積分空間では、商上で $F\overline G$ を積分する内積を Petersson 内積と呼ぶ。本講の内積は第1変数線形である。

$Y$ はこの内積を持つ有限次元部分空間とし、有限群 $G$ の作用 $\rho(g):Y\to Y$ が内積を保つとする。線形作用は

$$
\rho(1)=I_Y,\qquad \rho(gh)=\rho(g)\rho(h)
$$

を満たす。ここで $I_Y$ は恒等写像を表す。

$X$ の座標を源の類 $c$ と各類の Bessel 座標 $i$ の組 $(c,i)$ で添字づける。

標準基底 $e_{c,i}$ は直交規格化済みとする。$\Pi e_{c,i}$ は、周期で定めた写像と同じ規格化で作った Poincaré 級数であるという同定を入力 F1 とする。

$$
v=\operatorname{vol}(K_{\rm pr})
$$

とし、$\nu$ を前節の共体積とする。

<a id="def-rhp38-scaled-map"></a>

<!-- formal-statement-start -->
> **定義（体積規格化周期写像）**
>
> 有限次元複素内積空間 $X,Y$、線形写像 $\Pi:X\to Y$ と正の実数 $v,\nu$ に対し

$$
A=(v\nu)^{-1/2}\Pi
$$

> を体積規格化周期写像とする。$v$ は有限レベルの体積、$\nu$ はユニポテント共体積に対応する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp38-scaled-map -->
**定義の確認**

$X=Y=\mathbb C$ はともに複素1次元で、内積を $\langle z,w\rangle=z\overline w$ とする。$\Pi z=6z,\ v=2,\ \nu=8$ とおく。任意の複素数 $\alpha,\beta,z,w$ について $\Pi(\alpha z+\beta w)=\alpha\Pi z+\beta\Pi w$ なので複素線形であり、両体積は正である。正の平方根は $\sqrt{v\nu}=4$ だから

$$
Az=\frac{6z}{4}=\frac32z.
$$

単位ベクトル $1$ の像の長さを測ると、$\|A1\|^2=9/4$、$\|\Pi1\|^2=36$ である。倍率は $1/(v\nu)=1/16$ となる。
<!-- definition-example-end -->

[LA5の複素内積](../../../基礎科目/LA/LA5/index.md#def-la5-complex-inner-product) は第2変数線形であり、本講の内積はそれを複素共役したものに対応する。随伴を定める等式の両辺を共役しても等式は保たれる。

[有限次元随伴](../../../基礎科目/LA/LA5/index.md#def-la5-adjoint) $A^*:Y\to X$ は

$$
\langle Ax,y\rangle_Y=\langle x,A^*y\rangle_X
$$

で定まる。ここでは異なる有限次元内積空間間の写像を扱う。$\dim X=m,\dim Y=n$ とする。

[有限次元随伴の存在一意性](../../../基礎科目/LA/LA5/index.md#thm-la5-adjoint-existence) の構成を異なる空間間に拡張し、正規直交基底で $A$ を $n\times m$ 行列として表す。

列ベクトルの右肩の $*$ は共役転置であり、候補 $A^*$ は $m\times n$ 行列である。このとき

$$
\langle Ax,y\rangle=y^*Ax=(A^*y)^*x
$$

となるので、共役転置がこの条件を満たす。

一意性は二つの候補の差 $D$ に対し $x=Dy$ を入れて $\|Dy\|^2=0$ となることから従う。正の実数による倍率の随伴は同じ倍率である。

有限群作用に沿って列の内積を集めた行列を $q_g=A^*\rho(g)A$ と書く。Hilbert–Schmidt 二乗ノルムは、直交規格化基底における全行列要素の絶対値の二乗和である。

<a id="prop-rhp38-block-normalization"></a>

<!-- formal-statement-start -->
> **命題（周期ブロックの体積因子）**
>
> 上の $X,Y,\Pi,v,\nu,\rho$ を用いる。$X$ の直交規格化基底 $(e_{c,i})$ に対し、未規格化の内積が複素行列 $\mathcal A(g;c,c')$ を用いて

$$
\langle \rho(g)\Pi e_{c',j},\Pi e_{c,i}\rangle_Y
=v\mathcal A(g;c,c')_{ij}
$$

> と表されるとする。このとき $q_g$ の $(c,c')$ ブロックは $\mathcal A(g;c,c')/\nu$ であり、

$$
\|q_g\|_{\rm HS}^2
=\nu^{-2}\sum_{c,c'}\|\mathcal A(g;c,c')\|_{\rm HS}^2.
$$
<!-- formal-statement-end -->

### 証明の見取り図

二つの列の内積に同じ規格化係数を掛ける。係数は二乗され、有限レベルの体積と相殺する。

<!-- proof-start -->
### 証明

基底に沿って

$$
q_g e_{c',j}=\sum_{c,i}(q_g)_{(c,i),(c',j)}e_{c,i}
$$

と展開する。第1変数線形と正規直交性から、内積 $\langle q_g e_{c',j},e_{c,i}\rangle_X$ は行 $(c,i)$、列 $(c',j)$ の係数そのものである。随伴の定義と共役対称性を用いて

$$
\begin{aligned}
\langle q_g e_{c',j},e_{c,i}\rangle_X
&=\langle\rho(g)A e_{c',j},A e_{c,i}\rangle_Y\\
&=(v\nu)^{-1}v\mathcal A(g;c,c')_{ij}\\
&=\nu^{-1}\mathcal A(g;c,c')_{ij}.
\end{aligned}
$$

各成分の絶対値を二乗し、全ての基底添字を加えると

$$
\sum_{c,c'}\sum_{i,j}
|\nu^{-1}\mathcal A(g;c,c')_{ij}|^2
=\nu^{-2}\sum_{c,c'}\|\mathcal A(g;c,c')\|_{\rm HS}^2
$$

となる。
<!-- proof-end -->

固定稿の $\mathcal A$ は、類代表 $h_c,h_{c'}$ とレベル $K$ を使い、$h_c^{-1}\gamma h_{c'}\in K$ かつその有限剰余が $g$ となる有理点 $\gamma$ について

$$
\mathcal A(g;c,c')=
\sum_\gamma\int
\beta_c(x)\beta_{c'}(\gamma^{-1}x)
W(x)W(\gamma^{-1}x)^*\,dx
$$

と書く。$W$ は実素点でのベクトル値 Bessel 関数、$\beta$ は非負の切断・分割重みである。ここで $x$ は積分変数、$z=\gamma^{-1}x$ とする。

$W(x)W(z)^*$ は列と共役転置行の積であり、行 $i$、列 $j$ の成分は

$$
W_i(x)\overline{W_j(z)}
$$

である。固定稿は第1変数線形の規約でこのブロックを用い、第2変数線形なら成分ごとの共役を取ると指定している。本講では前者に合わせ、級数からこのブロックが得られる同定を F1 の入力とする。

なぜこの形が現れるか。[Bessel級数の絶対収束と展開](../RHP16/index.md#thm-rhp16-unfold) のように一方の級数を展開すると、その種関数にもう一方の級数を掛けた積分となる。有限部分の台によって上の合同条件が残り、$K_{\rm pr}$ 上の積分が体積 $v$ を与える。実部分の変数移動で二つの種関数の積が上式になる。ただし、実際にこの式が成り立つには F1 の種関数の同定、類座標、切断重み、測度の一致が必要である。

特に $\mathcal A(1;c,c)$ の Bessel 部分が $\nu I$ となるとき、正規化した Bessel 部分は $I$ となる。残る有理点の寄与まで零と仮定してはならない。

## 5. 切断を外すための絶対収束

実際の和は無限に多くの有理点を含む。項が点ごとに小さいだけでは収束は保証されない。重み付き個数の増大を減衰と比較する。

<a id="prop-rhp38-weighted-tail"></a>

<!-- formal-statement-start -->
> **命題（重み付き計数による減衰和）**
>
> 可算集合 $J$ に対し $u_j\ge1,\ \beta_j\ge0$ とする。$C(R)=\sum_{u_j\le R}\beta_j$ とし、全 $R\ge1$ について $C(R)\le C_0 R^d$（$C_0>0,\ d\ge0$）と仮定する。
>
> $s>d$ なら

$$
\sum_{j\in J}\beta_j u_j^{-s}
\le\frac{sC_0}{s-d}.
$$

> また任意の $L\ge1$ に対し

$$
\sum_{u_j>L}\beta_j u_j^{-s}
\le\frac{sC_0}{s-d}L^{d-s}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

一つの減衰因子を積分で表現し、非負の和と積分を交換する。計数の上界を代入して冪積分を計算する。

<!-- proof-start -->
### 証明

$s>d\ge0$ なので $s>0$ であり、

$$
u_j^{-s}=\int_{u_j}^{\infty}sR^{-s-1}\,dR.
$$

[Tonelliの定理](../../../解析系/F0/F0-00D2C/index.md#thm-tonelli) を非負関数に適用し、

$$
\sum_j\beta_j u_j^{-s}
=s\int_1^\infty C(R)R^{-s-1}\,dR
\le sC_0\int_1^\infty R^{d-s-1}\,dR.
$$

$d-s<0$ だから上端で $R^{d-s}$ は0に収束する。積分値は $1/(s-d)$ である。

尾部だけを数えると $C_L(R)=\sum_{L<u_j\le R}\beta_j$ は $R\le L$ で0、$R>L$ で $C_0R^d$ 以下である。したがって同じ積分の下端が $L$ に変わり、上界は $sC_0L^{d-s}/(s-d)$ となる。
<!-- proof-end -->

### 固定稿の枠の計数への適用

原稿の記号を用いる。以下では源の類 $c$、有限剰余 $g$、積分変数の値 $x$ を固定する。

和の添字は固定データに対して条件を満たす標的の類 $c'$ と有理点 $\gamma$ であり、$z=\gamma^{-1}x$ とする。

尺度を $b\ge8$、枠の長さに関する整数を $h\ge23$ とし、レベルを正整数 $N$ とする。レベルは次の条件を満たす。

$$
N\le b^{60h}.
$$

標的の階数 $r$ と実素点数 $f$ は正整数である。枠の実座標数と減衰指数は

$$
d_0=2hrf,\qquad i=r^3f>4d_0
$$

とする。この節の $i$ は正整数の指数であり、行列の添字や虚数単位ではない。

実素点 $v'$ ごとに $\ell(z_{v'})$ を Bessel 部分群による移動の下での $1+\|s z_{v'}\|$ の下限とし、

$$
u_{v'}(z_{v'})=\max\left(1,\frac{\ell(z_{v'})}{b^{6h}}\right),
\qquad
u(z)=\prod_{v'}u_{v'}(z_{v'})
$$

を高さとする。ここで $s$ は実素点の Bessel 部分群の元であり、下限はこの元について取る。枠は固定稿の充填データから得られる $d_0$ 個の実座標を持つ点として扱う。

高さ $u(z)\le R$ の項の枠は次の半径の球に入り、異なる枠の距離は次の下界を持つとする。

$$
\rho=b^{37h}R,\qquad \text{距離}\ge (N\rho)^{-1}.
$$

この節の $\rho$ は半径であり、群作用 $\rho(g)$ とは別の記号である。

同じ枠と固定した有限剰余 $g$ を持つ項の重み $\beta_{c'}(z)$ の和は1以下とする。$C(R)$ はこの固定データに関する重み付き計数である。これが F4 で用いる幾何学的条件である。

一つの枠を原点に移すと全ての枠は半径 $2\rho$ の球に入る。各枠の周りの半径 $1/(2N\rho)$ の開球は互いに交わらず、全体は半径 $2\rho+1/(2N\rho)$ の球に入る。体積比から枠の個数は

$$
(1+4N\rho^2)^{d_0}
$$

以下である。重みの和もこの個数以下である。$R\ge1$ と $b\ge8$ より

$$
1+4N\rho^2\le5b^{134h}R^2
\le b^{134h+1}R^2.
$$

$6h^2-134h-1=h(6h-134)-1\ge23\cdot4-1>0$ なので

$$
C(R)\le b^{6h^2d_0}R^{2d_0}
=b^{12h^3rf}R^{2d_0}.
$$

[重み付き計数による減衰和](#prop-rhp38-weighted-tail) に $s=i,\ d=2d_0$ を入れると $i/(i-2d_0)<2$ だから

$$
\sum_{c',\gamma}\beta_{c'}(z)u(z)^{-i}
\le 2b^{12h^3rf}.
$$

この評価が固定稿 §B:cutoff の和の上界である。この上界は $c,g,x$ に依存しない。異なる $g$ まで同時に加えた和の上界ではない。$x$ に関する一様性が次の積分評価で効く。

### 積分可能な優関数を作る

各実素点 $v'$ の非負関数 $w_{v'}$ と定数 $a_{v'}$ に対し、$x_{v'}$ を $x$ のその場所での成分とする。以下では $w_{v'}(x)$ を $w_{v'}(x_{v'})$ と読む。体積 $v$ とは別の添字である。これらについて、原稿 F0 の優関数条件を

$$
\|W_{v'}(x)\|u_{v'}(x)^{3i}
\le w_{v'}(x)\le a_{v'}
$$

とする。$u(x)=\prod_{v'}u_{v'}(x)$、各 $u_{v'}\ge1$ とする。$z=\gamma^{-1}x$ と書くと、積のノルムは

$$
\|W(x)W(z)^*\|_{\rm HS}
=\|W(x)\|\|W(z)\|
\le \prod_{v'}w_{v'}(x)a_{v'}\;u(z)^{-i}.
$$

最初の等式は各行列成分の二乗和が $\sum_{i,j}|W_i(x)|^2|W_j(z)|^2$ となるためである。最後の不等式では $u(x)^{-3i}\le1,\ u(z)^{-3i}\le u(z)^{-i}$ を使った。

$\int\beta_c(x)\prod_{v'}w_{v'}(x)\,dx<\infty$ とし、上で得た重み付き計数を代入すると、全 $\gamma,c'$ にわたる積分の絶対値の総和は有限となる。固定稿ではユニポテント方向を展開したこの積分に $\nu$ が現れ、局所積分の積から有限上界を得る。したがって F0 の優関数の積分可能性と F4 の計数条件が揃えば、和と積分の交換を正当化できる。

さらに全核と切断核の双方に同じ優関数があり、両者が異なる領域で $u(x)u(z)\ge b$ とする。この領域では $u(x),u(z)\ge1$ より

$$
\begin{aligned}
u(x)^{-3i}u(z)^{-3i}
&=(u(x)u(z))^{-2i}u(x)^{-i}u(z)^{-i}\\
&\le b^{-2i}u(z)^{-i}.
\end{aligned}
$$

二つの核の差には三角不等式により係数 $2b^{-2i}$ が付く。固定稿の局所積分上界 $a_{v'}\int w_{v'}\le b^{400r^2}\dim V_{v'}$ とユニポテント展開の倍率 $\nu$ を用いると、差の行和の上界は

$$
4\nu b^{-2r^3f+12h^3rf+400r^2f}
\prod_{v'}\dim V_{v'}.
$$

ここで行和とは、有限剰余 $g$ と源の類 $c$ を固定し、標的の類と該当有理点の寄与のノルムを加えた量である。係数4は核の差の三角不等式の2と計数評価の2の積である。この上界を次講の二乗和に変える際には類数と有限群の位数が追加で必要になる。絶対収束だけでは小さな二乗誤差を保証しない。

## 6. Bessel部分群の作用と周期写像

$R\subset G$ を有限群の部分群、$r_\psi$ を $X$ 上のユニタリ表現とする。つまり各表現作用素は内積を保ち、積を作用素の合成に移す。

[ユニタリ作用素](../../../基礎科目/LA/LA5/index.md#def-la5-unitary) の条件より $\rho(g)^{-1}=\rho(g)^*$ である。固定稿 F1 のブロック変数変換は

$$
q_{gs}=q_g r_\psi(s)
$$

を与える。これが行列の関係だけでなく写像自身の関係を与えることを示そう。

<a id="thm-rhp38-equivariance"></a>

<!-- formal-statement-start -->
> **定理（周期ブロックからの共変性）**
>
> 有限次元複素内積空間 $X,Y$、線形写像 $A:X\to Y$、有限群 $G$ の $Y$ 上のユニタリ表現 $\rho$、部分群 $R$ の $X$ 上のユニタリ表現 $r_\psi$ を考える。$q_g=A^*\rho(g)A$ と置き、全ての $g\in G,s\in R$ に対し $q_{gs}=q_gr_\psi(s)$ が成立するなら

$$
\rho(s)A=Ar_\psi(s)\qquad(s\in R).
$$
<!-- formal-statement-end -->

### 証明の見取り図

二つの写像の差は全ての平行移動された像に直交する。一方、その差は平行移動された像の張る空間の内部にある。したがって差は零である。

<!-- proof-start -->
### 証明

$x\in X,\ s\in R$ を固定し、$d=\rho(s)Ax-Ar_\psi(s)x$ とする。任意の $g\in G$ について

$$
A^*\rho(g)^{-1}d
=q_{g^{-1}s}x-q_{g^{-1}}r_\psi(s)x=0.
$$

最後は仮定を $g^{-1}$ に適用した結果である。$\rho(g)$ はユニタリだから、任意の $z\in X$ に対し

$$
\langle d,\rho(g)Az\rangle_Y
=\langle A^*\rho(g)^{-1}d,z\rangle_X=0.
$$

$V=\operatorname{span}\{\rho(g)Az:g\in G,z\in X\}$ とする。$d$ の第1項は $g=s$、第2項は $g=1$ の像に含まれるので $d\in V$ である。上の直交性から $d\perp V$、従って $\langle d,d\rangle_Y=0$ となる。正定値性より $d=0$。任意の $x,s$ に対して成立するので結論を得る。
<!-- proof-end -->

[周期ブロックからの共変性](#thm-rhp38-equivariance) の両辺に左から $A^*$ を合成すると、$R$ 上で

$$
q_s=A^*Ar_\psi(s),
\qquad
q_s-r_\psi(s)=(A^*A-I)r_\psi(s)
$$

となる。$r_\psi(s)$ はユニタリなので、右辺の Hilbert–Schmidt 二乗ノルムは $s$ に依存しない。

実際、直交規格化基底をユニタリ作用で移しても直交規格化基底である。このため $R$ 上の誤差の総和を $|R|$ で割れば単位元の誤差を取り出せる。

## 7. Theorem B に入る写像と算術的入力

固定稿 canonical §B では $Q$ を良い型への直交射影、$S\subset X$ を分岐部分とする。有限剰余群 $G$ の元 $g$ について、未規格化の写像は

$$
B_g=|G|Q\rho(g)\Pi.
$$

Theorem A の像を与える写像は

$$
P_g=(c_B/c_{\rm ss})B_g|_S
$$

で、係数は非零である。[RHP37の分母を払った中心射影](../RHP37/index.md#def-rhp37-projection) では群環の中心射影 $e$ に対し $|G|e$ を使った。

本講の $Q$ は未拡大の射影 $e$ の表現 $\rho(e)$ に相当するため、$|G|Q$ が RHP37 の分母を払った作用に対応する。

解析的評価では $A=(v\nu)^{-1/2}\Pi$ を用いるので

$$
P_g=|G|\frac{c_B}{c_{\rm ss}}\sqrt{v\nu}\; Q\rho(g)A|_S.
$$

従ってこの二つの写像の像は同じだが、その内積や二乗和は同じ数値ではない。これが周期からの写像と二つのモーメントを同一データ上で照合する理由である。

### 源座標の変更と seesaw 定数の相殺

Liu §8.4–8.5 では、源形式の値の座標を変換してから周期写像を測る。元の源空間を $X_{\rm old}$、類ごとの標準 Euclid 座標の空間を $X$ とし、$C:X_{\rm old}\to X$ を線形同型とする。

Liu の記法では

$$
C=C_XR_H(\eta^{-1})
$$

である。$C_X$ は Weyl 計量の座標を Bessel 座標に直す変換、$R_H(\eta^{-1})$ は有限中心の移動である。

元の周期写像を $\Pi_{\rm old}:X_{\rm old}\to Y$ とすれば、本講の $\Pi$ は $\Pi_{\rm old}C^{-1}$ であり、規格化は

$$
A=(v\nu)^{-1/2}\Pi_{\rm old}C^{-1}.
$$

これは Liu の $B$ に対応する。例えば $C=\operatorname{diag}(2,1)$ で $\Pi_{\rm old}=I$ とすれば、$v\nu=1$ でも

$$
A=\operatorname{diag}(1/2,1)
$$

になる。単なる体積補正だけでは元の座標で同じ内積を得られない。$C$ が源の計量を Euclid 計量に移すことを確かめる必要がある。

具体的には旧座標の内積を $\langle u,w\rangle_{\rm old}=w^*Hu$ と書くと、新座標での内積は

$$
\langle Cu,Cw\rangle_X=w^*C^*Cu.
$$

従って全ての $u,w$ で一致する条件は $H=C^*C$ である。例の $C$ では $C^*C=\operatorname{diag}(4,1)$ だから、旧座標にこの計量が入っていれば等長な座標変更になる。旧座標も標準内積なら等長ではない。

Rubinstein §11 式 (11.3) では、分岐条件を満たす源形式 $\phi$ と許容捻り $\xi$ に対し、非定値群から始まる持ち上げの合成 $\Theta_\xi$ と、正定値格子の有限和で表される合成 $L_\xi$ を比較する。そこで主張される関係は

$$
\Theta_\xi(\Pi\phi)=c_{\rm ss}L_\xi\phi
$$

であり、$c_{\rm ss}\ne0$ は $\phi,\xi$ に依存しない。ここで $\phi$ は源座標に移したものとして書いた。個々の持ち上げの共通核・測度の同定は前節の積分交換だけから従わない。

さらに $\Theta_\xi$ が有限群の作用と可換するという入力を用いる。$Q$ は群環の元による射影だから、各群元の移送を線形に加えれば

$$
\Theta_\xi Q=Q_{\rm end}\Theta_\xi
$$

となる。$Q_{\rm end}$ は終端空間における同じ群環元の作用である。$g$ の作用を終端で $\rho_{\rm end}(g)$ と書くと、

$$
\begin{aligned}
\Theta_\xi P_g\phi
&=|G|\frac{c_B}{c_{\rm ss}}
 Q_{\rm end}\rho_{\rm end}(g)\Theta_\xi(\Pi\phi)\\
&=|G|c_B Q_{\rm end}\rho_{\rm end}(g)L_\xi\phi.
\end{aligned}
$$

この計算によって $c_{\rm ss}$ が消える。非零性と捻りに依存しないことは別の条件である。Liu §17.3 では下段の各積分を源レベルの指数で重み付けした上で、Lemma 17.2 の有限群作用の移送を行う。異なるレベルの指数を省略した持ち上げに同じ比例定数を使うことはできない。

原稿が必要とする F0–F7 を役割別に並べる。

| 条件 | 内容 |
| --- | --- |
| F0 | 許容 filling、座標・階数、局所 formal degree（行列係数の直交積分に現れる定数）、尺度条件と優関数 |
| F1 | 周期から級数への同定、単位Besselブロックの規格化と類の変数変換 |
| F2 | 近い枠の対を数えたエネルギー上界 |
| F3 | 異なる link と零判別式項を含む交差項の評価 |
| F4 | 枠の分離、同一枠の重み、切断の分割条件 |
| F5 | 有限指標の共役平均の評価 |
| F6 | 開いた軌道の主項の鋭い係数付き評価 |
| F7 | 内形式の単位元での跡比較と formal degree の一致 |

本講で証明したのは F1 の規格化・共変性に必要な積分と線形代数の帰結、および F0/F4 の条件からの収束評価である。実際の保型核の同定、F0 の存在、F4 の幾何学的仮定そのものはここで証明したわけではない。固定稿の F4 は指定尺度の模型で導出されている一方、再構成全体は F0–F7 の残存入力を明記している。

次講では同じ $A$ を使い、射影後の下界と射影前の混合モーメントの上界を別々に導く。

### 原資料

- [Adriazola 固定稿 canonical/sections/b.tex](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/b.tex)：B:arithmetic、B:cutoff、B:frontier。
- [Rubinstein の資料ページ](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)：可読版 outline Step 11 の関連資料。
- [Liu, arXiv:2611.38136v2](https://arxiv.org/abs/2611.38136v2)：§8 の関連読解資料。

Liu §8.4–8.5 と §17.3 は源座標・測度付き周期およびレベル指数の比較、Rubinstein §11 は鎖の定数の相殺に対応する。枠の計数の定数は上の固定稿に従った。

## 8. 演習

### Level A

<a id="ex-rhp38-a1"></a>

#### A1. 軌道の重み
- Level: A
- ID: RHP38-A1

位数3の巡回群が4点に作用し、3点を巡回させ残る1点を固定する。全体積と、巡回する3点で2、固定点で9を取る不変関数の積分を求めよ。

<!-- solution-start -->
**詳細解答。** [有限商の積分と安定化群](#prop-rhp38-orbit-integration) によると、3点の軌道の安定化群は位数1、固定点は位数3である。全体積は $1+1/3=4/3$。積分は $2+9/3=5$。全点の和から計算しても $(2+2+2+9)/3=5$ である。
<!-- solution-end -->

<a id="ex-rhp38-a2"></a>

#### A2. レベル体積
- Level: A
- ID: RHP38-A2

$\operatorname{vol}(K)=6,\ [K:K_{\rm pr}]=24,\ \nu=4$ とする。$v$ と $A/\Pi$ に相当する倍率を求めよ。

<!-- solution-start -->
**詳細解答。** 24個の剰余類が同じ体積を持つので $v=6/24=1/4$。積 $v\nu=1$ だから [体積規格化周期写像](#def-rhp38-scaled-map) の係数は1、すなわち $A=\Pi$ である。
<!-- solution-end -->

<a id="ex-rhp38-a3"></a>

#### A3. 核の共役
- Level: A
- ID: RHP38-A3

一点ずつの測度空間で $\mu_1(D_1)=2,\ \mu_2(D_2)=5,\ K=2-i,\ f=i,\ g=1$ とする。二方向の内積を求めよ。

<!-- solution-start -->
**詳細解答。** [共通核の測度付き随伴関係](#prop-rhp38-measured-adjoint) の積分から $Tg=5(2-i)=10-5i$。$T^\dagger f=2(2+i)i=-2+4i$。第1変数線形なので、虚数単位 $i$ の共役は $-i$ である。

$$
\begin{aligned}
\langle Tg,f\rangle_{\mu_1}
&=2(10-5i)(-i)=-10-20i,\\
\langle g,T^\dagger f\rangle_{\mu_2}
&=5\overline{-2+4i}=-10-20i.
\end{aligned}
$$共役を取る位置が一致している。
<!-- solution-end -->

<a id="ex-rhp38-a4"></a>

#### A4. ブロックの二乗和
- Level: A
- ID: RHP38-A4

$v=1/4,\ \nu=2$ とし、一つの $2\times2$ ブロック $\mathcal A=\begin{pmatrix}2&i\\-i&4\end{pmatrix}$ を持つとする。$q_g$ とその Hilbert–Schmidt 二乗ノルムを求めよ。

<!-- solution-start -->
**詳細解答。** [周期ブロックの体積因子](#prop-rhp38-block-normalization) より $q_g=\mathcal A/2$、すなわち

$$
q_g=\begin{pmatrix}1&i/2\\-i/2&2\end{pmatrix}.
$$

二乗和は $(4+1+1+16)/4=11/2$ である。$v$ は既に相殺しており、さらに $v$ で割ってはならない。
<!-- solution-end -->

### Level B

<a id="ex-rhp38-b1"></a>

#### B1. 枠の分離
- Level: B
- ID: RHP38-B1

半径3の平面の円内に、互いに距離 $1/2$ 以上離れた有限個の点がある。各点の周りの半径 $1/4$ の円を使って個数の上界を求めよ。

<!-- solution-start -->
**詳細解答。** 開円は互いに交わらない。元の円の中心を固定しておけば、小円全体は半径 $3+1/4=13/4$ の円内にある。個数を $m$ とすると

$$
m\pi(1/4)^2\le\pi(13/4)^2.
$$

よって $m\le169$。もし一つの点を原点としてから数えるなら半径は6になり、上界は625になる。原点の情報によって使える上界が変わる。
<!-- solution-end -->

<a id="ex-rhp38-b2"></a>

#### B2. 切断誤差
- Level: B
- ID: RHP38-B2

$C(R)\le 3R^2$、$s=5$ とする。全減衰和と $u_j>10$ の尾の上界を求めよ。$s=2$ にすると同じ仮定で収束を保証できないことを例示せよ。

<!-- solution-start -->
**詳細解答。** [重み付き計数による減衰和](#prop-rhp38-weighted-tail) に $C_0=3,d=2,s=5$ を入れると、全和は $15/3=5$ 以下、尾は $5\cdot10^{-3}=1/200$ 以下となる。

$s=2$ では $u_j=j,\ \beta_j=j$（$j=1,2,\ldots$）とすると、$n=\lfloor R\rfloor$ に対し $C(R)=n(n+1)/2\le R^2$。しかし減衰和は $\sum_j1/j$ となる。各 $2^k\le j<2^{k+1}$ の和は $2^k/2^{k+1}=1/2$ 以上なので発散する。
<!-- solution-end -->

<a id="ex-rhp38-b3"></a>

#### B3. 共変性の検算
- Level: B
- ID: RHP38-B3

$G=R=\{1,t\},\ t^2=1$ とする。$X=\mathbb C,\ Y=\mathbb C^2$、$r_\psi(t)=-1$、$\rho(t)=\operatorname{diag}(1,-1)$ とし、$A z=(az,bz)$ とする。$q_t=q_1r_\psi(t)$ が成立する条件を求め、共変性を確認せよ。

<!-- solution-start -->
**詳細解答。** 標準内積と標準基底で、$A$ は列 $(a,b)^{\mathsf T}$、随伴は行 $(\overline a,\overline b)$ である。したがって

$$
\begin{aligned}
q_1&=(\overline a,\overline b)(a,b)^{\mathsf T}=|a|^2+|b|^2,\\
q_t&=(\overline a,\overline b)(a,-b)^{\mathsf T}=|a|^2-|b|^2.
\end{aligned}
$$仮定の等式は $|a|^2-|b|^2=-|a|^2-|b|^2$、すなわち $2|a|^2=0$ と同値なので $a=0$。このとき $q_{t^2}=q_1=q_tr_\psi(t)$ も成立する。

$\rho(t)Az=(0,-bz)=Ar_\psi(t)z$ であり、[周期ブロックからの共変性](#thm-rhp38-equivariance) の結論を直接確認できる。
<!-- solution-end -->

<a id="ex-rhp38-b4"></a>

#### B4. 規格化の違いと像
- Level: B
- ID: RHP38-B4

$v=1/8,\ \nu=2$、$|G|=6,\ c_B/c_{\rm ss}=3$ とする。$Q=I,\ S=X,\ \rho(g)=I$ の場合、$P_g$ を $A$ の倍数で表せ。$A^*A$ と $P_g^*P_g$ の倍率も求めよ。

<!-- solution-start -->
**詳細解答。** $v\nu=1/4$ なので [体積規格化周期写像](#def-rhp38-scaled-map) の定義を解くと

$$
\Pi=\sqrt{v\nu}A=A/2,\qquad P_g=6\cdot3\Pi=9A.
$$

9は非零だから像は一致する。一方 $P_g^*P_g=81 A^*A$ であり、両行列の Hilbert–Schmidt 二乗ノルムの倍率は $81^2=6561$。像の次元とモーメントの規格化は異なる。
<!-- solution-end -->

### Level C

<a id="ex-rhp38-c1"></a>

#### C1. 同じ写像で単位元と混合項を測る
- Level: C
- ID: RHP38-C1

$X=\mathbb C,\ Y=\mathbb C^2$、$G=\{1,t\}$、$\rho(t)=\operatorname{diag}(1,-1)$、$v=1/2,\nu=2$、$\Pi z=(z,z)$ とする。

(1) $A,q_1,q_t$ を求めよ。

(2) 別の内積を使わず $A'=A/\sqrt2$ と規格化する。$q'_1,q'_t$、それぞれの規格化における $\sum_{g\in G}\|q_g\|_{\rm HS}^2$ を求めよ。

(3) $R=G,\ r_\psi(t)=1$ としたとき、どちらの規格化についても F1 型の共変性が成立するか判定せよ。

(4) 二つの規格化の像を比較し、単位元の下界だけを $A$ で、混合項の上界だけを $A'$ で確認してよいか述べよ。

<!-- solution-start -->
**詳細解答。** (1) $v\nu=1$ だから [体積規格化周期写像](#def-rhp38-scaled-map) により $A=\Pi$。標準基底で $A=(1,1)^{\mathsf T}$、随伴は $A^*=(1,1)$ より

$$
q_1=1+1=2,\qquad q_t=1-1=0.
$$

(2) 同じ内積のまま $A'=A/\sqrt2$ としたので

$$
q'_g=(A')^*\rho(g)A'=\frac12 A^*\rho(g)A=\frac12q_g.
$$

従って $q'_1=1,\ q'_t=0$。全和は元の規格化で $4+0=4$、新しい規格化で $1+0=1$。両者の比は $1/4$ である。

(3) 必要な $q_t=q_1r_\psi(t)$ は $0=2$ となり不成立である。新しい規格化でも $0=1$ となる。

実際 $\rho(t)Az=(z,-z)$ は $Az=(z,z)$ と一般に一致しない。倍率だけで [周期ブロックからの共変性](#thm-rhp38-equivariance) の仮定を作ることはできない。

(4) $\operatorname{im}A=\operatorname{im}A'=\mathbb C(1,1)$。しかし二つのモーメントは同じ値ではない。異なる規格化で得た下界と上界を結合すると、例えば単位元の大きさを2としながら全二乗和を1とする矛盾を生じる。単位元は全和の一項なので、その二乗4は全和1以下になり得ない。従って同じ規格化で両方の評価を確認する必要がある。
<!-- solution-end -->
