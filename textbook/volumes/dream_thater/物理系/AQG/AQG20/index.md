# AQG20 面積とLorentzブーストの共役性

[AQG19の参照枠の右作用と表面電荷](../AQG19/index.md#prop-aqg19-right-charge)では、角の参照枠を相対的に動かすと面積に比例する電荷が現れました。今回は電荷の値だけでなく、二つの独立な変分を組にしたときの角の2形式を求めます。面積を変える方向と法線のブーストを変える方向が、力学の運動量と位置のように組になる仕組みです。

## 1. 光的法線の尺度を変える座標

空間的な二次元の固定角 $C$ を考えます。四脚が角に適合するとは、時間方向と第1空間方向の余標構 $e^0,e^1$ の角への引き戻しが零で、残りの $e^2,e^3$ が角上の正規直交余標構になることです。

正向きの面積2形式を $\varepsilon=e^2\wedge e^3$、面積を $A=\int_C\varepsilon>0$ とします。

内部計量は $(-,+,+,+)$、$\epsilon_{0123}=1$、$\kappa=8\pi G_N>0$ です。

[AQG18の固定Lorentzパラメータの表面電荷](../AQG18/index.md#prop-aqg18-fixed-lorentz-charge)と同じ混合添字の生成元 $K$（$K^0{}_1=K^1{}_0=1$、他は零）を使います。

法線平面の内部正規直交基底を $n_0,n_1$（時間方向、空間方向の順）とすると、$K(n_0+n_1)=n_0+n_1$、$K(n_0-n_1)=-(n_0-n_1)$ です。

二つの光的方向の一方を正の定数倍し、他方を逆数倍すれば相互の内積を保存します。倍率そのものより、その対数を座標にすると、連続する変換は足し算になります。

<a id="def-aqg20-normal-boost-coordinate"></a>

<!-- formal-statement-start -->
> **定義（角の法線ブースト座標）**
> 空間的な固定角に適合する内部四脚の表示で、法線平面の生成元を $K^0{}_1=K^1{}_0=1$（他成分は零）とする。参照枠を滑らかな実関数 $\chi$ により

$$
u=\exp(\chi K)
$$

> と制限したとき、$\chi$ をこの表示での角の法線ブースト座標とする。これは前講の $u=\exp(-bK)$ に対して $\chi=-b$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg20-normal-boost-coordinate -->
### 光的方向の倍率を確かめる

**定義の確認**：正向きの適合角に $\chi=\log 2$ を一定に置きます。法線ブロックでは $K^2=I$ なので、指数級数の偶数次と奇数次を分けると

$$
u=\cosh\chi\,I+\sinh\chi\,K
=\begin{pmatrix}5/4&3/4\\3/4&5/4\end{pmatrix}.
$$

角の接平面では恒等行列です。法線計量 $\eta_N=\operatorname{diag}(-1,1)$ に対して

$$
u^{\mathsf T}\eta_Nu
=\begin{pmatrix}-25/16+9/16&0\\0&25/16-9/16\end{pmatrix}
=\eta_N.
$$

行列式は $25/16-9/16=1$、時間成分 $u^0{}_0=5/4>0$ なので正時向きの固有Lorentz群に属します。

$k=(n_0+n_1)/\sqrt 2$、$\ell=(n_0-n_1)/\sqrt 2$ とすれば、$uk=2k$、$u\ell=\ell/2$ です。法線内積 $g(k,\ell)=-1$ は変化しません。

角上の定数関数は滑らかで、指定した一パラメータの参照枠を与えています。逆に $uk=2k$ から $e^\chi=2$ となり、実数の座標は $\chi=\log 2$ に一意に定まります。
<!-- definition-example-end -->

$\chi$ は選んだバルクの表示に依存します。バルクも参照枠も動かす左の同時変換と、参照枠だけを動かす右作用は区別します。前者は[AQG19のLorentzエッジ項による角電荷の相殺](../AQG19/index.md#prop-aqg19-edge-cancellation)によって拡張形式の零方向になります。

## 2. 角ポテンシャルの係数を四脚から求める

前講の[拡張ポテンシャル](../AQG19/index.md#def-aqg19-extended-potential)の角部分を法線ブーストに制限します。場の族を微分する記号を $\mathbb d$ とし、時空の外微分と区別します。角は固定かつコンパクトとし、正向きの面積形式を基準にした境界向きの符号を $\sigma\in\{1,-1\}$ とします。

<a id="prop-aqg20-area-boost-form"></a>

<!-- formal-statement-start -->
> **命題（面積密度とブーストの角形式）**
> 四次元Palatini理論の滑らかな許容解族について、固定したコンパクトな空間的角の四脚を適合表示に保ち、角の参照枠を[法線ブースト座標](#def-aqg20-normal-boost-coordinate)で制限する。$\varepsilon$ は正向きの面積形式、$\sigma$ は境界向きの符号、$\kappa=8\pi G_N>0$ とする。角の寄与の引き戻しは

$$
\Theta_C=\frac{\sigma}{\kappa}\int_C\varepsilon\,\mathbb d\chi,
$$

$$
\Omega_C(\delta_1,\delta_2)=
\frac{\sigma}{\kappa}\int_C
\bigl(\delta_1\varepsilon\,\delta_2\chi
-\delta_2\varepsilon\,\delta_1\chi\bigr)
$$

> となる。積分は正向きを基準とし、$\Omega_C=\mathbb d\Theta_C$ である。
<!-- formal-statement-end -->

### 証明の見取り図

四脚の外積から面積形式が現れ、内部反対称添字の二つの順序が同じ寄与を与えます。さらに、ブースト生成元が固定されているため参照枠の微分は $\mathbb d\chi$ の一倍になります。

<!-- proof-start -->
### 証明

前講の[拡張ポテンシャル](../AQG19/index.md#def-aqg19-extended-potential)に現れる形式は

$$
P_{cd}=\frac{1}{4\kappa}\epsilon_{abcd}e^a\wedge e^b.
$$

角に引き戻すと $e^0=e^1=0$ です。$\epsilon_{2301}=1$、$\epsilon_{3201}=-1$ から

$$
P_{01}=\frac{e^2\wedge e^3-e^3\wedge e^2}{4\kappa}
=\frac{\varepsilon}{2\kappa},
\qquad P_{10}=-P_{01}.
$$

混合添字から $K^{ab}=K^a{}_c\eta^{cb}$ と変換すると、$K^{01}=K^0{}_1\eta^{11}=1$、$K^{10}=K^1{}_0\eta^{00}=-1$ です。従って全添字の縮約は

$$
\langle P,K\rangle=P_{01}-P_{10}=\frac{\varepsilon}{\kappa}.
$$

指数級数を $\chi$ で微分すると、固定行列 $K$ は $u$ と可換なので

$$
\delta u=K u\,\delta\chi,
\qquad
(\delta u)u^{-1}=K\,\delta\chi.
$$

角ポテンシャルの積分に代入し、境界向きの符号 $\sigma$ を掛けると命題の第1式を得ます。

滑らかな有限パラメータ族上で交換する二つの座標方向 $\delta_1,\delta_2$ を取り、固定されたコンパクトな角上で微分と積分を交換します。二つの座標を $s,t$ とすると、その平面への1形式の引き戻しは $\Theta_C(\partial_s)\,ds+\Theta_C(\partial_t)\,dt$ です。[外微分の定義](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)で二つの係数を微分し、$dt\wedge ds=-ds\wedge dt$ を使うと

$$
\Omega_C(\delta_1,\delta_2)
=\delta_1[\Theta_C(\delta_2)]-\delta_2[\Theta_C(\delta_1)].
$$

積の微分により、面積形式の微分を含む二項と、$\varepsilon(\delta_1\delta_2\chi-\delta_2\delta_1\chi)$ に比例する項が現れます。後者は交換する方向なので零です。残りの二項が命題の第2式です。2形式は接ベクトルの値だけに依存するので任意の接方向に成立します。
<!-- proof-end -->

この計算では全内部添字を総和しました。01成分だけを取り出して $1/(2\kappa)$ とすると、10成分を落としたことになります。また $\chi$ を前講の $b$ に戻せば符号は負です。

## 3. 一定ブーストと面積の共役性

角の各点で異なる $\chi$ を許す場合には面積の分布が効きますが、$\chi$ が角上で一定なら積分をまとめられます。まずこの二変数の場合を調べます。

<a id="prop-aqg20-area-boost-pair"></a>

<!-- formal-statement-start -->
> **命題（一定ブーストと面積の共役性）**
> [面積密度とブーストの角形式](#prop-aqg20-area-boost-form)を $\chi$ が角上で一定な許容族に制限する。面積 $A=\int_C\varepsilon$ と $\chi$ が独立に変化する二次元のパラメータ領域では

$$
\Theta_C=\frac{\sigma A}{\kappa}\mathbb d\chi,
\qquad
\Omega_C=\frac{\sigma}{\kappa}\mathbb d A\wedge\mathbb d\chi
$$

> である。この2形式は非退化であり、座標 $\chi$ に共役な運動量は $p=\sigma A/\kappa$ である。第2引数に生成方向を挿入する規約では

$$
\Omega_C(W,\partial_\chi)=W(p)
$$

> が任意の接ベクトル $W$ に対して成立する。
<!-- formal-statement-end -->

### 証明の見取り図

面積を一つの変数に集約し、角形式の二つの独立な座標方向を順に試します。非退化性と並進を生成する電荷を同じ式で確かめられます。

<!-- proof-start -->
### 証明

[面積密度とブーストの角形式](#prop-aqg20-area-boost-form)で $\delta_i\chi$ が角上で一定であることを使います。固定角なので $\int_C\delta_i\varepsilon=\delta_i A$ です。

座標 $(A,\chi)$ における接ベクトルの成分を $W=(w_A,w_\chi)$、$V=(v_A,v_\chi)$ と書くと

$$
\Omega_C(W,V)
=\frac{\sigma}{\kappa}(w_Av_\chi-v_Aw_\chi).
$$

すべての $W$ に対してこれが零なら、$(w_A,w_\chi)=(1,0)$ から $v_\chi=0$、$(0,1)$ から $v_A=0$ です。逆に $V=0$ なら零となるので核は零です。

$p=\sigma A/\kappa$ は $A>0$ 上で微分が零にならず、逆変換 $A=\sigma\kappa p$ を持ちます。従って $(\chi,p)$ は座標であり $\Omega_C=\mathbb dp\wedge\mathbb d\chi$ です。

$V=\partial_\chi$ を入れれば $v_\chi=1,v_p=0$ なので $\Omega_C(W,V)=w_p=W(p)$ です。これは[AQG19の可換エッジ模型の簡約](../AQG19/index.md#prop-aqg19-finite-quotient)の商形式と同じ形です。
<!-- proof-end -->

### 許容解族で独立性を確認する

[AQG19の拡張ポテンシャル](../AQG19/index.md#def-aqg19-extended-potential)の例と同じく、$y,z$ を周期1の座標とした平坦なトーラス模型で

$$
e=(dt,dx,A\,dy,dz),\qquad \omega=0
$$

を使います。$A>0$ では四脚の行列式は $A$、時空方向の外微分と接続はともに零です。従って捩率・曲率は零で、[Palatiniの真空停留条件](../AQG6/index.md#thm-aqg6-vacuum-equivalence)を宇宙定数零で満たします。

$t=x=s$、$0\le s\le1$ の切片を向き $ds\wedge dy\wedge dz$ で取ります。$s=1$ の角では $e^0,e^1$ の引き戻しは零、面積形式は $A\,dy\wedge dz$ なので面積は $A$ です。

この角の参照枠だけを $u=\exp(\chi K)$ とし、他端の参照枠を固定します。$\chi$ を変えてもバルクの解は変わりません。$A,\chi$ はそれぞれ独立に動き、接続変分が零なのでバルクポテンシャルのこの族への引き戻しも零です。

従って正向きの端の拡張形式の引き戻しは $\Omega_C=\mathbb d A\wedge\mathbb d\chi/\kappa$ そのものです。この実例は二変数の独立性を示しますが、重力の全解空間でこの二変数だけが自由度を尽くすことまでは示しません。

### 電荷との対応と固定面積の限界

右作用 $u\mapsto u\exp(tK)$ では $\chi\mapsto\chi+t$ となります。[参照枠の右作用と表面電荷](../AQG19/index.md#prop-aqg19-right-charge)の $B=K$ では $uKu^{-1}=K$ なので $H_K=p$ です。これは角形式の計算で得た $W(p)$ と一致します。

前講の $b=-\chi$ では同じ右作用の生成子が $-\partial_b$ であり、電荷の符号を勝手に反転する必要はありません。

面積を固定する条件 $A=A_*$ を課すと許容方向は $w_A=v_A=0$ です。角形式はその部分空間への制限で零になります。これは面積の独立な変分を許す場合の非退化性と矛盾しません。

## 4. 面積の分布と境界向き

一定でないブーストに対して、面積密度の分布を変える変分を区別するには、重み付きの面積が必要です。以下では $f$ を角上の場に依存しない滑らかな実関数とし、参照枠だけを $\chi\mapsto\chi+tf$ と動かします。その生成方向を $R_f$ と書きます。

<a id="prop-aqg20-weighted-boost-charge"></a>

<!-- formal-statement-start -->
> **命題（重み付き面積による法線ブースト電荷）**
> [面積密度とブーストの角形式](#prop-aqg20-area-boost-form)の仮定の下で、固定関数 $f$ による参照枠の右作用 $R_f$ が許容されるとする。電荷を

$$
H_f=\frac{\sigma}{\kappa}\int_C f\varepsilon
$$

> とすると、任意の許容変分 $\delta$ に対し

$$
\Omega_C(\delta,R_f)=\delta H_f
$$

> が成り立つ。またこの角形式について $\Omega_C(R_f,R_h)=0$ が右作用がともに許容される任意の固定関数 $f,h$ に対して成立する。
<!-- formal-statement-end -->

### 証明の見取り図

参照枠だけを動かす右作用では、面積形式は動かず、ブースト座標の変化が重み関数そのものになります。

<!-- proof-start -->
### 証明

$R_f\varepsilon=0$、$R_f\chi=f$ です。[角形式の成分公式](#prop-aqg20-area-boost-form)に代入して

$$
\Omega_C(\delta,R_f)=\frac{\sigma}{\kappa}\int_C f\,\delta\varepsilon.
$$

角の埋め込みは固定され、$f$ は場に依存しないので微分と積分の交換によって右辺は $\delta H_f$ です。$\delta=R_h$ なら $R_h\varepsilon=0$ なので零になります。反対称性により引数の順を交換しても零です。
<!-- proof-end -->

例えば面積形式の変分が $\delta\varepsilon=\cos(2\pi y)\,dy\wedge dz$ であれば、周期1のトーラスで全体の面積変化は零です。しかし $f=\cos(2\pi y)$ なら積分は

$$
\int_0^1\cos^2(2\pi y)\,dy
=\frac12\int_0^1(1+\cos(4\pi y))\,dy=\frac12.
$$

従ってこの変分が許容されるとき $\delta H_f=\sigma/(2\kappa)$ です。これは角データの変分の計算であり、この形の任意の角データが全バルク制約を満たすことを仮定していません。

二つの角 $C_1-C_0$ が境界なら、両方を正向きに測った面積を $A_1,A_0$ として、一定ブーストの角寄与の和は

$$
\Omega_{\partial\Sigma}
=\frac1\kappa(\mathbb d A_1\wedge\mathbb d\chi_1
-\mathbb d A_0\wedge\mathbb d\chi_0).
$$

二つの面積が一致する制約を課した場合、共通面積 $A$ と相対角 $\chi_1-\chi_0$ の組が残ります。この操作は[AQG19の可換エッジ模型の簡約](../AQG19/index.md#prop-aqg19-finite-quotient)と同じ核の計算で確認できます（総合演習）。

ここまでの結果はPalatiniのポテンシャルの選択と固定角の法線ブースト部分に関する古典的な結果です。[AQG16の光的流束の角における変化](../AQG16/index.md#prop-aqg16-corner-ambiguity)のようにポテンシャルを変える場合には角項を再計算する必要があります。次講では光的制約を解いた変数に形式を引き戻し、残る核と商を調べます。

## 5. 演習

<a id="ex-aqg20-a01"></a>

### 演習 AQG20-A1：光的尺度

- Level: A

法線の二つの光的ベクトル $k,\ell$ が $g(k,\ell)=-1$ を満たし、$Kk=k$、$K\ell=-\ell$ とする。$\chi=-\log 3$ のブースト後の両ベクトルと相互内積を求めよ。

<!-- solution-start -->
[角の法線ブースト座標](#def-aqg20-normal-boost-coordinate)で $Kk=k,K\ell=-\ell$ なので、指数級数に代入すれば $uk=e^\chi k=k/3$、$u\ell=e^{-\chi}\ell=3\ell$ です。双線形性から $g(k/3,3\ell)=(1/3)3g(k,\ell)=-1$ です。両ベクトルの倍率は逆数です。
<!-- solution-end -->

<a id="ex-aqg20-a02"></a>

### 演習 AQG20-A2：内部添字の二重寄与

- Level: A

適合角で $e^2=2dy,e^3=3dz$ とし、$y,z$ は周期1とする。$P_{01},P_{10}$ と $K$ との縮約を求め、正向きの角で $H_K$ を計算せよ。

<!-- solution-start -->
$\varepsilon=6dy\wedge dz$ です。[面積密度とブーストの角形式](#prop-aqg20-area-boost-form)の縮約計算を適用すると

$$
P_{01}=\frac{6}{2\kappa}dy\wedge dz,\qquad
P_{10}=-\frac{6}{2\kappa}dy\wedge dz.
$$

$K^{01}=1,K^{10}=-1$ なので和は $6dy\wedge dz/\kappa$ です。[重み付き面積による法線ブースト電荷](#prop-aqg20-weighted-boost-charge)で $f=1,\sigma=1$ とし、周期1の二方向を積分すると $H_K=6/\kappa$ になります。
<!-- solution-end -->

<a id="ex-aqg20-a03"></a>

### 演習 AQG20-A3：向きと2形式

- Level: A

負向きの角で、一定ブーストの二変分を $(w_A,w_\chi)=(2,3)$、$(v_A,v_\chi)=(5,-1)$ とする。$\Omega_C(W,V)$ を求めよ。

<!-- solution-start -->
[一定ブーストと面積の共役性](#prop-aqg20-area-boost-pair)で $\sigma=-1$ を入れます。

$$
\Omega_C(W,V)=-\frac{2(-1)-5\cdot3}{\kappa}
=\frac{17}{\kappa}.
$$

正向きなら $-17/\kappa$ です。引数の交換と境界向きの反転はいずれも符号を反転させますが、別の操作です。
<!-- solution-end -->

<a id="ex-aqg20-a04"></a>

### 演習 AQG20-A4：固定面積

- Level: A

正向きの角で $A=7$ を固定し、$\chi$ だけが変化できる族を考える。ポテンシャルの引き戻しとその外微分を求め、右ブーストの電荷の微分を確かめよ。

<!-- solution-start -->
[一定ブーストと面積の共役性](#prop-aqg20-area-boost-pair)のポテンシャルは $7\mathbb d\chi/\kappa$ です。係数が定数で $\mathbb d^2\chi=0$ なので外微分は零です。電荷 $p=7/\kappa$ も定数なので $\mathbb dp=0$ です。面積を固定した族では右ブーストが角形式の零方向になります。
<!-- solution-end -->

<a id="ex-aqg20-b01"></a>

### 演習 AQG20-B1：ブースト座標の再パラメータ化

- Level: B

正向きの角で $r=e^\chi>0$ を座標にする。角ポテンシャルを $P_r\mathbb dr$ と書くとき $P_r$ を求め、外微分を計算して元の2形式と一致することを示せ。

<!-- solution-start -->
$\chi=\log r$ から $\mathbb d\chi=\mathbb dr/r$ です。[一定ブーストと面積の共役性](#prop-aqg20-area-boost-pair)の第1式に代入して

$$
P_r=\frac{A}{\kappa r},\qquad
\mathbb dP_r=\frac{\mathbb d A}{\kappa r}
-\frac{A}{\kappa r^2}\mathbb dr.
$$

外積を取ると $\mathbb dr\wedge\mathbb dr=0$ なので

$$
\mathbb dP_r\wedge\mathbb dr
=\frac{1}{\kappa r}\mathbb d A\wedge\mathbb dr
=\frac{1}{\kappa}\mathbb d A\wedge\mathbb d\chi.
$$

逆変換は $A=\kappa r P_r$、$\chi=\log r$ で、$r,P_r>0$ 上で滑らかです。従ってこの変換では共役な運動量も変わります。
<!-- solution-end -->

<a id="ex-aqg20-b02"></a>

### 演習 AQG20-B2：一定モードで消える変分

- Level: B

周期1の正向きトーラスで、$\varepsilon=(a+c\cos(2\pi y))dy\wedge dz$、$a>|c|$ とする。$\chi=x+z_1\cos(2\pi y)$ とする角データ模型に角ポテンシャルと2形式を引き戻し、核を求めよ。

<!-- solution-start -->
$a>|c|$ は面積密度が正である条件です。[面積密度とブーストの角形式](#prop-aqg20-area-boost-form)に代入し、$\int_0^1\cos(2\pi y)dy=0$、$\int_0^1\cos^2(2\pi y)dy=1/2$ を使うと

$$
\Theta_C=\frac1\kappa(a\,\mathbb dx+\tfrac c2\,\mathbb dz_1).
$$

よって

$$
\Omega_C=\frac1\kappa(\mathbb da\wedge\mathbb dx+\tfrac12\mathbb dc\wedge\mathbb dz_1).
$$

任意の $W$ との組が零になる $V$ を求めます。$W=\partial_a,\partial_x,\partial_c,\partial_{z_1}$ を順に入れると $v_x=0,v_a=0,v_{z_1}=0,v_c=0$ が得られるので核は零です。全体の面積は $a$ であり、一定モードだけでは $c$ の変化は見えません。これは角データ模型での独立性であって、全制約の解族の構成ではありません。
<!-- solution-end -->

<a id="ex-aqg20-b03"></a>

### 演習 AQG20-B3：場に依存する重みの障害

- Level: B

正向きの一定ブーストの二変数模型 $(A,\chi)$、$A>0$ で、右変換の方向を $V=\chi\partial_\chi$ と場に依存させる。1形式 $\alpha(W)=\Omega_C(W,V)$ とその外微分を求め、電荷の積分可能性を判定せよ。

<!-- solution-start -->
[一定ブーストと面積の共役性](#prop-aqg20-area-boost-pair)の成分式から $v_A=0,v_\chi=\chi$ なので

$$
\alpha=\frac{\chi}{\kappa}\mathbb d A,\qquad
\mathbb d\alpha=\frac1\kappa\mathbb d\chi\wedge\mathbb d A.
$$

第2式を $(\partial_\chi,\partial_A)$ に評価すると $1/\kappa\ne0$ です。もし $\alpha=\mathbb dH$ と書ければ $\mathbb d\alpha=\mathbb d^2H=0$ となるため矛盾です（[表面電荷の積分可能性の障害](../AQG18/index.md#prop-aqg18-charge-obstruction)）。

候補 $A\chi/\kappa$ の微分には余分な $A\mathbb d\chi/\kappa$ が現れます。固定重みという仮定を失うと、前節の電荷の導出が成立しないことが分かります。
<!-- solution-end -->

<a id="ex-aqg20-c01"></a>

### 演習 AQG20-C1：二つの角と相対ブースト

- Level: C

独立な四変数 $(A_1,A_0,\chi_1,\chi_0)$、$A_i>0$ の模型で、境界向きを $C_1-C_0$ とする。面積を整合させる制約 $A_1=A_0$ を課す。

1. 制約面への2形式の引き戻しを求めよ。
2. 核を求め、同時ブーストを同一視した商の座標と形式を求めよ。
3. 第2引数に $\chi_1$ の単独並進を入れた場合の電荷を求めよ。両角を正向きに足してしまった場合と比較せよ。

<!-- solution-start -->
(1) [一定ブーストと面積の共役性](#prop-aqg20-area-boost-pair)を各角に適用すると元の形式は

$$
\Omega=\frac{1}{\kappa}(\mathbb d A_1\wedge\mathbb d\chi_1
-\mathbb d A_0\wedge\mathbb d\chi_0).
$$

制約面は $(A,\chi_1,\chi_0)\mapsto(A,A,\chi_1,\chi_0)$ で滑らかに表示されるので $\mathbb d A_1,\mathbb d A_0$ をともに $\mathbb d A$ に置き換えます。

$$
\Omega_{\rm rest}=\frac1\kappa\mathbb d A\wedge(\mathbb d\chi_1-\mathbb d\chi_0).
$$

(2) 任意の接方向 $W,V$ に評価すると

$$
\Omega_{\rm rest}(W,V)=
\frac{w_A(v_1-v_0)-v_A(w_1-w_0)}{\kappa}.
$$

すべての $W$ に対して零なら $W=\partial_A$ により $v_1=v_0$、$W=\partial_{\chi_1}$ により $v_A=0$ です。逆にこの二条件を入れれば零です。従って核は $\partial_{\chi_1}+\partial_{\chi_0}$ の張る直線です。

[AQG19の可換エッジ模型の簡約](../AQG19/index.md#prop-aqg19-finite-quotient)と同じく、$x=\chi_1-\chi_0$ と置きます。各軌道は $A,x$ を固定した集合で、代表 $(\chi_1,\chi_0)=(x,0)$ が取れます。商形式は

$$
\bar\Omega=\mathbb dp\wedge\mathbb dx,\qquad p=A/\kappa>0.
$$

引き戻しが $\Omega_{\rm rest}$ に一致し、座標方向 $\partial_p,\partial_x$ を試すと核は零です。

(3) $V=\partial_{\chi_1}$ では $v_1=1,v_0=v_A=0$ なので $\Omega_{\rm rest}(W,V)=w_A/\kappa$ です。電荷は $A/\kappa$ と選べます。$\chi_0$ の単独並進なら負の電荷になります。

両角を正向きに足すと制約上で $\mathbb d A\wedge(\mathbb d\chi_1+\mathbb d\chi_0)/\kappa$ となります。同時並進に評価すれば $2w_A/\kappa$ であり、$A$ が変化できる限り零方向ではありません。核は逆向きの並進に変わります。この有限模型では正しい境界向きが相対ブーストの構成に不可欠です。
<!-- solution-end -->
