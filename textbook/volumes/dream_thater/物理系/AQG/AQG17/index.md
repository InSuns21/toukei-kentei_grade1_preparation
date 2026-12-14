# AQG17 光的境界項と変分原理

<!-- definition-example-audit: strict -->

[AQG16のPalatiniのシンプレクティックポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)を得たので、今度は作用を停留させるために何を境界で固定すればよいかを考えます。接続を固定する場合と四脚を固定する場合では、必要な作用が異なります。光的面ではさらに、同じ計量でも光線の速さの規格化を変更できます。角の項が現れる理由を、有限の光的面で計算します。

## 1. 作用と境界データを一緒に選ぶ

四次元の向き付き時空の一つの座標・四脚表示を取り、コンパクトな閉包を持つ領域を $U$ とします。場は閉包の近傍で滑らか、境界は区分的に滑らかとします。光的な境界片を $N$ とし、埋め込み $j:N\to M$ を固定します。以下では面の向きは領域の境界として誘導されるものとし、面の上の形式はすべて[微分形式の引き戻し](../../../幾何系/GEO/GEO7/index.md#def-geo7-pullback-form)で評価します。光的という条件は[AQG9の光的超曲面の定義](../AQG9/index.md#def-aqg9-null-induced-form)に従います。

[AQG6のPalatini作用](../AQG6/index.md#def-aqg6-palatini-action)と同じく、内部計量と定数の規約は

$$
\eta=\operatorname{diag}(-1,1,1,1),\qquad
\epsilon_{0123}=1,\qquad
\kappa=8\pi G_N>0
$$

です。宇宙定数 $\Lambda$ も固定します。

[非退化四脚場](../AQG4/index.md#def-aqg4-tetrad) $e$ と[内部計量保存接続](../AQG5/index.md#def-aqg5-spin-connection) $\omega$ を独立に変分し、内部添字は0から3まで総和します。接続行列は混合添字 $\omega^c{}_d$ で表します。内部計量で添字を上下させた成分

$$
\omega_{cd}=\eta_{cb}\omega^b{}_d,\qquad
\omega^{cd}=\omega^c{}_b\eta^{bd}
$$

は反対称です。混合添字の行列自体は通常の反対称行列とは限りません。

場の滑らかな族を $\phi_h=(e_h,\omega_h)$、$\phi=\phi_0$ とします。変分 $\delta$ は時空点を固定した $h=0$ での微分です。$d$ は逆に $h$ を固定した時空上の[外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)です。

$$
\delta e^a=\left.\frac{\partial e_h^a}{\partial h}\right|_{h=0},
\qquad
\delta\omega^{cd}=\left.\frac{\partial\omega_h^{cd}}{\partial h}\right|_{h=0}.
$$

$L_P$ は Palatini 作用の被積分4形式です。第一変分の内部項とは、四脚と接続の方程式にそれぞれの変分を掛けた項の積分を指します。

[Palatiniのシンプレクティックポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)の係数を $P$ と書きます。

$$
P_{cd}=\frac{1}{4\kappa}\epsilon_{abcd}e^a\wedge e^b.
$$

境界データを指定するとは、滑らかな場の族を選ぶ際、そのデータがパラメータに依存しないように制限することです。例えば面上の接続を指定すれば、その引き戻しの変分が零となります。場の方程式を満たすことと、この制限の下で作用が停留することは区別しておく必要があります。

<a id="def-aqg17-boundary-variation"></a>

<!-- formal-statement-start -->
> **定義（光的面に対する整合的な変分原理）**
> 固定埋め込みの光的境界片 $N$ を持つ四次元の向き付き領域 $U$ で、閉包はコンパクト、境界は区分的に滑らかとする。閉包近傍で滑らかな向き適合非退化四脚と内部計量保存接続の許容族（$N$ の光的性質を保つ族）、および場に滑らかに依存する境界3形式 $B$ を選ぶ。他の境界片では変分が零とする。作用

$$
S_B=\int_U L_P+\int_N B
$$

> の第一変分がすべての許容変分について内部の場の方程式の項だけとなるとき、この作用と境界条件の組は $N$ に対する整合的な変分原理を与えるという。ここで $L_P$ は Palatini 作用の密度である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg17-boundary-variation -->
### 固定接続の平坦光的面

**定義の確認**：固定埋め込み、許容変分、境界項の条件を順に確かめます。

標準向きの平坦四脚 $e=(dt,dx,dy,dz)$、零接続を背景に、面 $N$ を $t=x$ の有限部分とします。例えば $0\le t\le x\le1$、$0\le y,z\le1$ の領域のこの境界片を取れます。四脚は座標余標構そのもので、任意の接ベクトルをその座標成分へ写す向き適合の線形同型です。零接続は内部計量保存条件を満たします。

埋め込みは $j(s,y,z)=(s,s,y,z)$ で固定します。[光的超曲面の定義](../AQG9/index.md#def-aqg9-null-induced-form)に従って $F=x-t$ と置くと $dF=dx-dt\ne0$ です。[四脚からの計量の再構成](../AQG4/index.md#prop-aqg4-metric)より $g=-dt^2+dx^2+dy^2+dz^2$ なので、

$$
k=g^{-1}dF=\partial_t+\partial_x,\qquad g(k,k)=-1+1=0.
$$

従って $N$ は光的です。面上では $j^*dt=j^*dx=ds$ なので

$$
j^*g=-ds^2+ds^2+dy^2+dz^2=dy^2+dz^2.
$$

面上のベクトルを

$$
X=u\partial_s+v\partial_y+w\partial_z,\qquad
Y=\tilde u\partial_s+\tilde v\partial_y+\tilde w\partial_z
$$

とすると、誘導形式の評価は

$$
(j^*g)(X,Y)=v\tilde v+w\tilde w
$$

です。すべての $Y$ で零となるのは $v=w=0$ のときなので、核は光線方向 $\mathbb R\partial_s$ です。

許容族は面上の四脚の引き戻しと接続の引き戻しを固定する族とします。他の境界片では変分が零です。$B=0$ と選べば、[Palatiniのシンプレクティックポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)に現れる $j^*(P_{cd}\wedge\delta\omega^{cd})$ は接続の引き戻しの変分が零なので消えます。よって第一変分は内部項だけです。内部で小さな滑らかな変形を加える族も許容され、四脚の非退化性は十分小さい変形で保たれます。面上の四脚を固定したので光的性質も保たれます。
<!-- definition-example-end -->

## 2. 接続固定から四脚固定へ

同じバルク作用を使いたくても、実験で与える量が接続ではなく境界の四脚であれば、接続変分は一般に零ではありません。境界に積の形の項を引くと、変分する側を入れ替えられます。

<a id="prop-aqg17-fixed-tetrad"></a>

<!-- formal-statement-start -->
> **命題（Palatiniの四脚固定境界項）**
> 四次元の向き適合非退化四脚と独立な内部計量保存接続を一つの固定表示で扱い、固定埋め込みの光的境界片 $N$ 以外の境界では変分を零とする。境界作用を

$$
S_e=\int_U L_P-\int_N P_{cd}\wedge\omega^{cd}
$$

> と選ぶと第一変分の $N$ 上の項は

$$
-\int_N\delta P_{cd}\wedge\omega^{cd}
$$

> となる。従って面上の四脚の引き戻しを固定すれば整合的な変分原理が得られる。一方、元の作用は接続の引き戻しを固定すれば境界変分が消える。
<!-- formal-statement-end -->

### 証明の見取り図

積の変分で、元の作用から出た接続変分を相殺します。面が光的であることは逆計量を使わず、形式を引き戻すだけで処理できます。

<!-- proof-start -->
### 証明

[Palatiniのシンプレクティックポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)により、元の作用の第一変分は

$$
\delta\int_U L_P
=\int_U E(\phi)\cdot\delta\phi
+\int_N P_{cd}\wedge\delta\omega^{cd}.
$$

$E\cdot\delta\phi$ は内部の四脚・接続の方程式の項です。ここでは他の境界片で変分が零という仮定を使っています。固定埋め込みと固定領域なので変分は引き戻しおよび積分と交換します。変分は場のパラメータ微分であり、時空形式の次数を変えないので積の変分に符号は付きません。

$$
\delta(P_{cd}\wedge\omega^{cd})
=\delta P_{cd}\wedge\omega^{cd}
+P_{cd}\wedge\delta\omega^{cd}.
$$

引くと二つの接続変分が相殺します。四脚を固定する条件 $j^*\delta e^a=0$ の下では

$$
j^*\delta P_{cd}
=\frac{\epsilon_{abcd}}{4\kappa}
j^*(\delta e^a\wedge e^b+e^a\wedge\delta e^b)
=0.
$$

したがって境界項が消えます。元の作用についても $j^*\delta\omega^{cd}=0$ なら境界変分が零です。内部に台を持つ任意の許容変分が可能なら、停留条件は内部の場の方程式を与え、その方程式を満たす場は境界条件の下で停留します。
<!-- proof-end -->

四脚固定とは計量固定より強い条件です。例えば[AQG4の局所Lorentz変換](../AQG4/index.md#def-aqg4-local-lorentz)のうち0,1方向のブースト（時間方向と第1空間方向を混ぜる変換）は計量を不変に保ちますが四脚を変えます。具体的な行列は次節で求めます。この境界作用は固定した内部表示で使うものであり、任意の境界Lorentz変換に対して不変な作用とは主張していません。

平坦面で四脚を固定し、$j^*\delta\omega^{01}=f\,ds$、その反対称な10成分以外の接続変分は零とします。$s=t=x$、$j^*e^2=dy$、$j^*e^3=dz$ とします。$f$ は面の内部に台を持つ非負の滑らかな関数で、恒等的に零ではないとします。交代記号では $\epsilon_{2301}=1$、$\epsilon_{3201}=-1$ なので

$$
P_{01}=\frac{e^2\wedge e^3-e^3\wedge e^2}{4\kappa}
=\frac{e^2\wedge e^3}{2\kappa}.
$$

$P_{10}=-P_{01}$ かつ $\delta\omega^{10}=-\delta\omega^{01}$ なので、01・10の寄与は加わります。

$$
j^*(P_{cd}\wedge\delta\omega^{cd})
=2j^*P_{01}\wedge f\,ds
=\frac{f}{\kappa}ds\wedge dy\wedge dz.
$$

従って正向きの面上で積分は正です。この接続変分は、面の内部から周囲へ滑らかに延長し、他の境界から離れた所に台を持たせることで実現できます。四脚は変更しないため、光的性質は保たれます。四脚固定境界項を足せばこの変分は消えます。

## 3. 光線の規格化と接続

光的面の上で、滑らかな切断面を光線に沿って並べます。ここでは $N=[s_0,s_1]\times C$ の滑らかな積表示を仮定し、$C$ は境界のないコンパクトな向き付き二次元多様体とします。一つの滑らかな適合四脚表示がこの面の近傍で選べる場合を扱います。積座標 $s$ の増加方向を光線の未来方向に合わせ、各曲線 $s\mapsto(s,c)$ が光線となるように選びます。

四脚の双対ベクトルを $E_a$ と書き、$e^a(E_b)=\delta^a_b$ とします。$E_2,E_3$ は各切断面に接し、未来向きの光線方向と補助光的法線を

$$
\ell=\frac{E_0+E_1}{\sqrt{2}},\qquad
n=\frac{E_0-E_1}{\sqrt{2}}
$$

とします。このとき $g(\ell,n)=-1$ です。

[AQG9の横断切断面の正定値計量](../AQG9/index.md#prop-aqg9-cut-metric)により、適合四脚の $e^2,e^3$ は各切断面の正規直交余標構を与えます。面積2形式を $\varepsilon=j^*(e^2\wedge e^3)$ とします。これは光線方向に引数を入れると零です。向きは切断面と整合させます。$N$ の向きは $ds\wedge\varepsilon$ とします（逆向きなら以下の積分全体の符号を反転します）。

接続の01成分を $a=j^*\omega^{01}$ と書きます（この $a$ は内部添字ではなく面上の1形式です）。面の接ベクトル $X$ に対し $a(X)=\omega^{01}(dj(X))$ です。全添字の和のうち01・10の部分だけを抜き出すと、[前節の四脚固定境界項](#prop-aqg17-fixed-tetrad)は、$P_{10}=-P_{01}$ と $\omega^{10}=-\omega^{01}$ により次の部分を持ちます。

$$
B_{\perp}=-\frac{1}{\kappa}\varepsilon\wedge a.
$$

他の内部添字の寄与を一般に捨てることはできません。ここからはこの法線平面の寄与を取り出して計算します。

光線方向と補助光的法線を保ちながら倍率を逆向きに変えるLorentz変換を法線平面のブーストと呼びます。倍率の対数を滑らかな実関数 $\beta$ とします。面の近傍で計算するときは $\beta$ を滑らかに延長しますが、面に引き戻した $d\beta$ はその延長に依存しません。以下のプライムは微分ではなく変換後の量を表します。捩率零の接続では[光的法線の測地線性](../AQG9/index.md#prop-aqg9-generator-geodesic)により光線に沿う加速度は光線方向に比例し、その比例係数を非アフィン係数 $\nu$ と呼びます（AQG9の同じ係数 $\kappa$ と違い、この講の $\kappa$ は重力定数に用います）。$\ell(\beta)=d\beta(\ell)$ は光線方向の微分です。

<a id="prop-aqg17-boost-connection"></a>

<!-- formal-statement-start -->
> **命題（光的法線の規格化と法線接続）**
> 四次元の符号 $(-,+,+,+)$ の時空で固定光的面 $j:N\to M$ を取り、双対四脚の $E_2,E_3$ が切断面に接し、$\ell=(E_0+E_1)/\sqrt{2}$ が光線方向、$n=(E_0-E_1)/\sqrt{2}$ が補助光的法線であるとする。滑らかな内部計量保存接続に対し $a=j^*\omega^{01}$、面積形式を $\varepsilon=j^*(e^2\wedge e^3)$ とする。滑らかな実関数 $\beta$ で双対四脚の法線平面をブーストし、光的法線を

$$
\ell'=e^\beta\ell,\qquad n'=e^{-\beta}n
$$

> と取り直すと、変換後の接続と面積形式は

$$
a'=a+d\beta,\qquad\varepsilon'=\varepsilon
$$

> となる。接続が捩率零である場合、光線の非アフィン係数 $\nu$ を $\nabla_\ell\ell=\nu\ell$ で定めれば

$$
\nu=a(\ell),\qquad
\nu'=e^\beta(\nu+\ell(\beta)).
$$
<!-- formal-statement-end -->

### 証明の見取り図

法線ベクトルが変化した分は接続に関数の微分として現れます。係数 $\nu$ は光線に沿った自己の変化率なので、その方向も新しい光線へ変更する必要があります。

<!-- proof-start -->
### 証明

法線平面で $K$ を対角成分が零、非対角成分が1の2行2列行列とします。$K^2=I_2$ なので行列指数関数の偶数次と奇数次を分けると、法線平面で四脚を変換する行列は

$$
L=\exp(-\beta K)=
\begin{pmatrix}
\cosh\beta&-\sinh\beta\\
-\sinh\beta&\cosh\beta
\end{pmatrix}.
$$

全四脚ではこの行列と切断面上の単位行列 $I_2$ を対角ブロックに持つ4次行列を同じ $L$ で表します。$\cosh^2\beta-\sinh^2\beta=1$ により法線ブロックは $\operatorname{diag}(-1,1)$ を保存し、逆行列は $\exp(\beta K)$ です。$e'^a=L^a{}_b e^b$ と $e'^a(E'_b)=\delta^a_b$ を同時に満たすには $E'_b=E_c(L^{-1})^c{}_b$ でなければなりません。従って

$$
E'_0+E'_1=e^\beta(E_0+E_1),\qquad
E'_0-E'_1=e^{-\beta}(E_0-E_1).
$$

これから主張の光的法線を得ます。

[AQG5の四脚表示のスピン接続](../AQG5/index.md#def-aqg5-spin-connection)の変換則は

$$
\omega'=L\omega L^{-1}-dL\,L^{-1}.
$$

内部計量両立性 $\omega_{cd}=-\omega_{dc}$ と $\eta^{00}=-1,\eta^{11}=1$ によって、対角成分は零で

$$
\omega^0{}_1=\omega^{01},\qquad
\omega^1{}_0=-\omega^{10}=\omega^{01}.
$$

従って混合添字の接続行列の法線平面ブロックは $\omega^{01}K$ です。変換行列がこのブロックと交換し、他のブロックから法線ブロックへの混入がないので

$$
(L\omega L^{-1})_{\perp}=\omega^{01}K.
$$

法線ブロックを $\beta$ で微分すると $dL=-K L\,d\beta$ です。従って $-dL\,L^{-1}=K\,d\beta$ が法線ブロックに加わります。[引き戻しと外微分の交換](../../../幾何系/GEO/GEO7/index.md#thm-geo7-pullback-commutes-d)により、面上の01成分は $a'=a+d\beta$ です。切断面の二つの四脚は変えないため $\varepsilon'=\varepsilon$ です。

捩率零の場合、[AQG5の捩率零の接続](../AQG5/index.md#thm-aqg5-torsion-free-connection)により四脚表示の時空接続は計量のLevi-Civita接続です。従って[AQG9の光的法線の測地線性](../AQG9/index.md#prop-aqg9-generator-geodesic)により $\nabla_\ell\ell$ は $\ell$ の倍数です。法線平面への射影を $\operatorname{pr}_{\perp}$ とします。四脚表示では $e(E_b)$ が定数の標準基底列なので、その方向微分は零です。[四脚形式と時空接続の対応](../AQG5/index.md#prop-aqg5-geometric-identification)に代入すると

$$
\nabla_\ell E_b=E_c\,\omega^c{}_b(\ell).
$$

法線平面ブロックの二つの非対角成分はともに $a$ なので、

$$
\operatorname{pr}_{\perp}\nabla_\ell E_0=a(\ell)E_1,
\qquad
\operatorname{pr}_{\perp}\nabla_\ell E_1=a(\ell)E_0.
$$

二式を足して $\sqrt{2}$ で割ると $\operatorname{pr}_{\perp}\nabla_\ell\ell=a(\ell)\ell$ です。測地線性から射影前も法線平面内にあります。

従って $\nu=a(\ell)$。新しい光線では

$$
a'(\ell')=(a+d\beta)(e^\beta\ell)
=e^\beta(a(\ell)+\ell(\beta)).
$$

これで主張を得ます。
<!-- proof-end -->

例えば平坦四脚の適合面で $a=0$ とします。光線のパラメータを $\ell(s)=1$ となるよう選び、$\beta=s$ とすると $a'=ds$、$\nu'=e^s$ です。計量は同一でも光線の規格化が変わると非アフィン係数は変化します。捩率なしの接続を選んで初めて、この係数を計量の光線の変化率と同一視できます。

## 4. 面の積分を端の角へ分ける

$N$ の両端の切断面を $C_0,C_1$ とします。これらは時空で余次元2の面で、境界の面同士が交わる場所でもあります。光的面の接続の変更に全微分が含まれるため、面の積分の変更に端の積分が現れます。

<a id="prop-aqg17-corner-balance"></a>

<!-- formal-statement-start -->
> **命題（法線境界項の端と面積変化）**
> $N=[s_0,s_1]\times C$ は光的面とし、$s_0<s_1$、$C$ は境界のないコンパクトな向き付き二次元多様体とする。$\varepsilon$ は切断面の向きに適合する滑らかな面積2形式を光線方向に零となるように延長したもの、$a$ は法線接続1形式とする。向きは $ds\wedge\varepsilon$ とし、$\kappa>0$ は固定する。$I_\perp=-\kappa^{-1}\int_N\varepsilon\wedge a$ に対する滑らかな規格化変更 $a\mapsto a+d\beta$ の差は

$$
\Delta I_\perp
=-\frac{1}{\kappa}
\left(\int_{C_1}\beta\varepsilon-\int_{C_0}\beta\varepsilon\right)
+\frac{1}{\kappa}\int_N\beta\,d\varepsilon.
$$

> 特に $d\varepsilon=0$ なら端の差だけで決まる。
<!-- formal-statement-end -->

### 証明の見取り図

光線に沿って局所的な面積形式が変化しないなら、接続の微分分は端に集まります。面積形式が途中で変わると、積の微分のもう一方の項が残ります。切断面全体の面積が一定であることだけでは十分ではありません。積座標で局所的に $\varepsilon=\rho(s,y,z)dy\wedge dz$ と書くと

$$
d\varepsilon=(\partial_s\rho)ds\wedge dy\wedge dz
$$

です。$y,z$ に関する微分項は同じ1形式が二度外積されるため零です。従って $d\varepsilon=0$ は、各光線に沿う面積密度の不変性を表します。

<!-- proof-start -->
### 証明

[光的法線の規格化と法線接続](#prop-aqg17-boost-connection)によって $\varepsilon$ は不変です。[次数付きLeibniz則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)で $\beta$ の次数は0なので、積の外微分は

$$
d(\beta\varepsilon)
=d\beta\wedge\varepsilon+\beta\,d\varepsilon.
$$

1形式と2形式を交換する符号は $(-1)^2=1$ だから

$$
\varepsilon\wedge d\beta
=d(\beta\varepsilon)-\beta\,d\varepsilon.
$$

この式を $-\kappa^{-1}\int_N$ に代入します。$N$ はコンパクトな向き付き三次元多様体で、$\beta\varepsilon$ は滑らかな2形式なのでコンパクト台を持ちます。[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を適用できます。外向き先頭規約では上端の外向きは $+\partial_s$、下端は $-\partial_s$ です。$C$ 自体に境界がないので $\partial N=C_1-C_0$ となり、

$$
\int_N d(\beta\varepsilon)=
\int_{C_1}\beta\varepsilon-\int_{C_0}\beta\varepsilon.
$$

これを代入して主張の式を得ます。
<!-- proof-end -->

例えば周期1の二次元トーラスを切断面とし、$\varepsilon=(1+s)dy\wedge dz$、$0\le s\le1$、$\beta=s$ とします。この面積形式は、例えば計量 $-2du\,ds+(1+s)(dy^2+dz^2)$ の $u=0$ 面に由来します。交差項は $g_{us}=g_{su}=-1$ を意味します。$u,s$ ブロックの逆行列も同じなので $g^{-1}du=-\partial_s$ は非零かつ光的です。各切断面の正定値計量は $(1+s)(dy^2+dz^2)$ で、正規直交余標構は $\sqrt{1+s}\,dy,\sqrt{1+s}\,dz$ です。その外積が指定した面積形式となります。

直接計算すると $\varepsilon\wedge d\beta=(1+s)ds\wedge dy\wedge dz$ なので差は $-3/(2\kappa)$ です。一方、端の差は $-2/\kappa$、$d\varepsilon=ds\wedge dy\wedge dz$ から面の補正は $1/(2\kappa)$ です。二つを足すと一致します。端だけで補正できない原因は、面積が光線に沿って変わることにあります。

### 角の規格化を固定する場合

各端で比較用の同じ光線方向の非零未来向き光的法線を一つ選び、その法線に対する $\ell$ の正の倍率を $e^\chi$ とします。比較用の法線は固定するため、規格化変更で $\chi\mapsto\chi+\beta$ です。[法線境界項の端と面積変化](#prop-aqg17-corner-balance)の端の差を相殺するため、このとき端の項

$$
I_C=\frac{1}{\kappa}
\left(\int_{C_1}\chi\varepsilon-\int_{C_0}\chi\varepsilon\right)
$$

の変化は上の端の差を正確に打ち消します。$d\varepsilon=0$ の場合には $I_\perp+I_C$ はこの規格化変更に対して不変です。面積変化がある場合はなお $\kappa^{-1}\int_N\beta\,d\varepsilon$ が残ります。この規格化変更の比較は境界式の比較であり、第1節の許容変分とは区別します。他の面で四脚等を固定していれば、角で任意のブーストが許容されるとは限りません。変分すると角には $\chi\,\delta\varepsilon+\varepsilon\,\delta\chi$ の両方が現れます。どちらを固定するかが次講の問いになります。

ここでの角項は法線接続部分について導いたもので、すべての重力境界項を置き換える一般的な計量作用の公式ではありません。計量を境界データとする処方では光的生成子のパラメータの指定や角の規格化も必要です。比較文献の [Lehner–Myers–Poisson–Sorkin](https://arxiv.org/abs/1609.00207) は計量作用の光的境界と接合の処方を扱い、[Chandrasekaran–Flanagan](https://arxiv.org/abs/2309.03871) は交差光的面の位相空間を扱います。

## 5. 演習

<a id="ex-aqg17-a01"></a>

### 演習 AQG17-A1：接続固定

- Level: A

平坦四脚で面 $t=x=s$ を取る。面の内部に台を持つ滑らかな関数 $f$ に対し、接続の引き戻しの変分を零、四脚の変分を $j^*\delta e^2=f\,dy$ とする。他の境界の変分は零とする。元の作用の境界変分を求めよ。

<!-- solution-start -->
[Palatiniのシンプレクティックポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)は $j^*P_{cd}\wedge j^*\delta\omega^{cd}$ です。第2因子が全成分で零なので積は零です。四脚の変分は元の境界変分に直接現れません。例えば $f$ を他の境界から離れた近傍に滑らかに延長し、四脚の第2空間成分を

$$
e_h^2=(1+hf)dy
$$

にします。$f$ は有界なので $|h|\sup|f|<1$ なら $1+hf>0$ です。

四脚の係数行列は可逆で向きも変わらず、面の誘導計量は

$$
j^*g_h=(1+hf)^2dy^2+dz^2
$$

で核は光線方向のままです。従って光的性質と非退化性を保つ許容族になります。
<!-- solution-end -->

<a id="ex-aqg17-a02"></a>

### 演習 AQG17-A2：境界項の係数

- Level: A

平坦面 $t=x=s$ の[向き形式](../../../幾何系/GEO/GEO8/index.md#def-geo8-orientation-form)を $ds\wedge dy\wedge dz$ とし、$a=3ds$ とする。$0\le s\le2$、切断面は周期1の二次元トーラスで $\varepsilon=dy\wedge dz$ とする。$I_\perp$ を求めよ。

<!-- solution-start -->
[四脚固定境界項](#prop-aqg17-fixed-tetrad)の直後で求めた $P_{01}=dy\wedge dz/(2\kappa)$ を用います。10成分との縮約は同じ寄与を二回含みます。従って

$$
I_\perp=-\frac3\kappa\int_0^2ds\int_Cdy\wedge dz
=-\frac6\kappa.
$$

逆向きなら $6/\kappa$ です。
<!-- solution-end -->

<a id="ex-aqg17-a03"></a>

### 演習 AQG17-A3：四脚固定と計量固定

- Level: A

平坦面の局所的な四脚と計量を比較する。$e^0,e^1$ を第3節の法線ブロック $L_h=\exp(-hK)$ で変換する。$h=0$ での四脚変分を求め、誘導計量が固定されても四脚の引き戻しが固定されないことを確かめよ。

<!-- solution-start -->
[光的法線の規格化と法線接続](#prop-aqg17-boost-connection)の行列 $K$ は $K^2=I_2$ なので指数関数の偶数次と奇数次を分けると $L_h=\cosh(h)I_2-\sinh(h)K$ です。面では $j^*dt=j^*dx=ds$ なので、変換後の引き戻しは

$$
j^*e_h^0=j^*e_h^1=(\cosh h-\sinh h)ds=e^{-h}ds.
$$

これを $h=0$ で微分すれば両方の変分が $-ds$ となり、非零です。一方、変換後の誘導計量は二次形式の表示で

$$
-(e^{-h}ds)^2+(e^{-h}ds)^2+dy^2+dz^2
=dy^2+dz^2.
$$

全ての $h$ で同一です。従って計量固定だけでは[四脚固定境界項](#prop-aqg17-fixed-tetrad)の十分条件を満たさない例です。
<!-- solution-end -->

<a id="ex-aqg17-a04"></a>

### 演習 AQG17-A4：非アフィン係数

- Level: A

$\ell=\partial_s$、$a=2ds$、$\beta=-2s$ とする。捩率零で適合四脚の仮定を満たす場合の $\nu'$ を求めよ。

<!-- solution-start -->
[光的法線の規格化と法線接続](#prop-aqg17-boost-connection)によれば $\nu=a(\ell)=2ds(\partial_s)=2$ です。また $\ell(\beta)=\partial_s(-2s)=-2$ となります。従って

$$
\nu'=e^{-2s}(2-2)=0.
$$

新しい光線の接ベクトルは $e^{-2s}\partial_s$ であり、これがアフィン媒介の接ベクトルとなります。[光的法線の測地線性](../AQG9/index.md#prop-aqg9-generator-geodesic)の媒介変更を使うと、新しい媒介変数 $\lambda$ は $ds/d\lambda=e^{-2s}>0$ を満たすので、局所的に $\lambda=e^{2s}/2$ と取れます。実際 $d\lambda/ds=e^{2s}$ の逆数が $ds/d\lambda$ です。
<!-- solution-end -->

<a id="ex-aqg17-b01"></a>

### 演習 AQG17-B1：混合境界条件

- Level: B

光的面が二つの面片 $N_1,N_2$ に分かれているとする。面の向きは領域の境界から誘導する。$N_1$ で四脚を、$N_2$ で接続を固定し、他の面の変分を零とする。整合する作用を作れ。

<!-- solution-start -->
[Palatiniのシンプレクティックポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)により元の作用の境界項は各面の $P\wedge\delta\omega$ の積分です。$N_2$ では接続固定のため零ですが、$N_1$ では一般に零でありません。[四脚固定境界項](#prop-aqg17-fixed-tetrad)を $N_1$ のみに加えて

$$
S=\int_U L_P-\int_{N_1}P_{cd}\wedge\omega^{cd}
$$

とします。積の変分を展開すると $N_1$ の残りは $-\int_{N_1}\delta P_{cd}\wedge\omega^{cd}$ で、四脚固定から零です。$N_2$ の境界項も零です。面は固定され、追加項は場の変分の外微分を含まないのでこの操作から別の角変分は生じません。両面のデータは交わる端で滑らかな場の制限として両立するものとします。
<!-- solution-end -->

<a id="ex-aqg17-b02"></a>

### 演習 AQG17-B2：面積が変化する場合

- Level: B

$N=[0,2]\times T^2$ で周期1、$\varepsilon=(1+s^2)dy\wedge dz$、$\beta=s$ とする。$\Delta I_\perp$ を直接積分と端の公式で求めよ。

<!-- solution-start -->
直接には $d\beta=ds$ なので

$$
\Delta I_\perp=-\frac1\kappa\int_0^2(1+s^2)ds
=-\frac{14}{3\kappa}.
$$

[法線境界項の端と面積変化](#prop-aqg17-corner-balance)では $\beta\varepsilon$ の端の係数は10と0、$d\varepsilon=2s\,ds\wedge dy\wedge dz$ です。よって

$$
\Delta I_\perp=-\frac{10}{\kappa}
+\frac1\kappa\int_0^2 2s^2 ds
=-\frac{10}{\kappa}+\frac{16}{3\kappa}
=-\frac{14}{3\kappa}.
$$

端だけでは正しい値を得られません。
<!-- solution-end -->

<a id="ex-aqg17-b03"></a>

### 演習 AQG17-B3：端で消える規格化変更

- Level: B

周期1の切断面を持つ $N=[0,1]\times T^2$ 上で $\varepsilon=(1+s)dy\wedge dz$、$\beta=s(1-s)$ とする。端で $\beta=0$ でも $\Delta I_\perp$ が零でないことを示せ。

<!-- solution-start -->
[法線境界項の端と面積変化](#prop-aqg17-corner-balance)の端の寄与は零です。一方、$d\varepsilon=ds\wedge dy\wedge dz$ だから

$$
\Delta I_\perp=\frac1\kappa\int_0^1(s-s^2)ds
=\frac{1}{6\kappa}.
$$

直接にも $d\beta=(1-2s)ds$ なので

$$
-\frac1\kappa\int_0^1(1-s-2s^2)ds
=\frac1{6\kappa}.
$$

失われた仮定は $d\varepsilon=0$ であり、積の微分の面積変化項が残ったことが原因です。
<!-- solution-end -->

<a id="ex-aqg17-c01"></a>

### 演習 AQG17-C1：角の補正と変分

- Level: C

周期1の切断面を持つ $N=[0,1]\times T^2$ とし、$\varepsilon=A\,dy\wedge dz$、$A>0$ は定数、$a=F(s)ds$ とする。端の倍率の対数を $\chi_0,\chi_1$ とし、第4節の $I_C$ を加える。$F$ は滑らかとする。

1. 滑らかな関数 $\beta(s)$ による規格化変更に対して $I_\perp+I_C$ が不変であることを直接示せ。
2. 独立な変分 $\delta A,\delta F,\delta\chi_i$ に対する第一変分を求めよ。
3. 角で $\chi_i$ を固定する場合と $A$ を固定する場合の違いを説明せよ。

<!-- solution-start -->
積分すると

$$
I_\perp+I_C=\frac{A}{\kappa}
\left(-\int_0^1F(s)ds+\chi_1-\chi_0\right).
$$

この演習の $\beta'(s)=d\beta/ds$ は $s$ に関する通常の導関数です。$\beta$ は $s$ だけの関数なので外微分は $d\beta=\beta'(s)ds$ となります。第3節の $a'$（変換後の形式）とはプライムの意味が異なります。[光的法線の規格化と法線接続](#prop-aqg17-boost-connection)から $F\mapsto F+\beta'$、$\chi_i\mapsto\chi_i+\beta(i)$ です。括弧の変化は

$$
-\int_0^1\beta'(s)ds+\beta(1)-\beta(0)=0.
$$

次に括弧を $Q$ と置き、$A_h,F_h(s),\chi_{i,h}$ の滑らかな族を考えます。変分は $s$ を固定して $h=0$ で微分します。積分区間が固定でコンパクトなので、変分と積分を交換でき、

$$
\delta Q=-\int_0^1\delta F(s)ds+\delta\chi_1-\delta\chi_0.
$$

積の微分によって

$$
\delta(I_\perp+I_C)=\frac{Q}{\kappa}\delta A+
\frac{A}{\kappa}\delta Q.
$$

角の部分だけを見ると、$\chi_i$ 固定なら $(\chi_1-\chi_0)\delta A/\kappa$ が残り、$A$ 固定なら $A(\delta\chi_1-\delta\chi_0)/\kappa$ が残ります。両方を固定すれば角の変分は零になります。ここでの独立変分は境界式の代数的な模型の変分であり、重力の内部方程式を解いた上で独立に選べることを仮定していません。全作用の停留には内部と他の境界の寄与も確認する必要があります。
<!-- solution-end -->

境界条件は単に変分を零にする場所を指定するだけではなく、どの変数を独立に動かせるかを指定します。次講は角の変分を詳しく調べ、境界対称性に対応する表面電荷へ進みます。
