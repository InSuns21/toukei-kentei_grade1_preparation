# AQG18 余次元2の角と表面電荷

[AQG17の法線境界項の端と面積変化](../AQG17/index.md#prop-aqg17-corner-balance)では、光的面上の積分を端の二次元面に移しました。今度は作用の第一変分ではなく、二つの摂動を組にした流を調べます。内部Lorentz変換は計量を変えませんが、有限領域の端ではその変換に対する流の積分が零とは限りません。どの変換が零方向になり、どの変換に電荷を割り当てられるのかを、四脚と接続の表示のまま計算します。

## 1. 有限の切片とその角

四次元の向き付き時空の滑らかなPalatini真空解を考えます。内部計量と定数の規約は

$$
\eta=\operatorname{diag}(-1,1,1,1),\qquad
\epsilon_{0123}=1,\qquad\kappa=8\pi G_N>0
$$

です。$\epsilon$ は完全交代記号、$G_N$ はNewtonの重力定数です。

四脚 $e$ は[非退化四脚場](../AQG4/index.md#def-aqg4-tetrad)で向きに適合し、$\omega$ は[内部計量保存のスピン接続](../AQG5/index.md#def-aqg5-spin-connection)です。内部添字 $a,b,c,d$ は $0,1,2,3$ を走り、繰り返し現れる添字は総和します。

$\delta$ は時空点を固定して滑らかな場の族を変分する操作、$d$ は時空点に関する[外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)です。以下では一つの滑らかな内部表示が使える領域に限定します。

固定した向き付きコンパクトな三次元切片 $\Sigma$ の境界を $C=\partial\Sigma$ とします。$C$ は二次元なので時空での余次元（時空の次元から部分多様体の次元を引いた数）は2です。このような切片の端を角と呼びます。例えば $\Sigma=[0,1]\times T^2$ なら $C=C_1-C_0$ です。ここで $T^2=\mathbb R^2/\mathbb Z^2$ は二次元トーラス、負号は向きの反転を表します。境界の向きは[境界向きの定義](../../../幾何系/GEO/GEO8/index.md#def-geo8-boundary-orientation)に従います。切片と角への形式の制限は[引き戻し](../../../幾何系/GEO/GEO7/index.md#def-geo7-pullback-form)で行います。角公式自体は角の計量の符号を問いませんが、法線ブーストの面積公式では空間的な角を扱います。

[AQG16のPalatiniのシンプレクティック流の成分公式](../AQG16/index.md#prop-aqg16-palatini-current)を、四脚から作る反対称な内部添字付き2形式 $P$ で書き直します。

$$
P_{cd}=\frac{1}{4\kappa}\epsilon_{abcd}e^a\wedge e^b,
$$

$$
\mathcal J_P(\delta_1,\delta_2)
=\delta_1P_{cd}\wedge\delta_2\omega^{cd}
-\delta_2P_{cd}\wedge\delta_1\omega^{cd}.
$$

[切片積分の定義](../AQG16/index.md#def-aqg16-null-symplectic-flux)に従い、切片上の交代双線形形式は $\Omega_\Sigma(\delta_1,\delta_2)=\int_\Sigma\mathcal J_P(\delta_1,\delta_2)$ です。摂動は線形化方程式と、選んだ境界条件を満たすものに限定します。すべての許容摂動との組が零になる摂動をこの形式の零方向といいます。変換が場の表示を変えるだけという性質と、切片積分の零方向という性質は、角があると別の条件になります。

## 2. 内部Lorentz変換の流を角へ移す

混合添字の行列 $\lambda$ は滑らかで $\lambda^{\mathsf T}\eta+\eta\lambda=0$ を満たすとします。これは[AQG4の無限小Lorentz変換](../AQG4/index.md#prop-aqg4-infinitesimal)の条件です。

ここでは符号を前講の法線ブーストに合わせ、四脚を $L_h e$、$L_h=\exp(-h\lambda)$ と変換します。$\lambda$ は場によらず固定します。

二つの上付き添字の表示は $\lambda^{ab}=\lambda^a{}_c\eta^{cb}$ とし、$\omega$ にも同じ規則を使います。Lorentz条件から $\lambda^{ab}=-\lambda^{ba}$ ですが、混合添字の行列自体は通常の反対称行列とは限りません。

変換パラメータ $h$ は時空座標とは独立な実変数で、$\delta_\lambda$ は $h=0$ での微分です。[局所ゲージポテンシャルの変換則](../../../幾何系/GBG/GBG8/index.md#thm-gbg8-local-transform)に変換行列 $L_h^{-1}$ を入れると

$$
\omega_h=L_h\omega L_h^{-1}-(dL_h)L_h^{-1}
$$

です。初期値と微分は

$$
L_0=I,\qquad \left.\partial_hL_h\right|_0=-\lambda,\qquad
\left.\partial_hL_h^{-1}\right|_0=\lambda
$$

なので

$$
\left.\partial_h\omega_h\right|_0
=-\lambda\omega+\omega\lambda+d\lambda.
$$

ここで $d$ は $h$ でなく時空座標に作用します。従って

$$
\delta_\lambda e=-\lambda e,\qquad
\delta_\lambda\omega=d\lambda+[\omega,\lambda]=D\lambda.
$$

括弧は行列の交換子 $[\omega,\lambda]=\omega\lambda-\lambda\omega$ です。共変外微分 $D$ は内部添字に接続を作用させる外微分で、0形式の $\lambda$ では上式になります。2形式 $P$ には下付き添字ごとに逆行列に対応する接続が作用します。具体的には $(DP)_{cd}=dP_{cd}-\omega^a{}_c\wedge P_{ad}-\omega^a{}_d\wedge P_{ca}$ です。

縮約を $\langle P,\lambda\rangle=P_{cd}\lambda^{cd}$ と書き、全内部添字を総和します。$P$ と接続変分の縮約では外積も含めます。Lorentz変換で上下の内部添字の変換が打ち消し合うため、この縮約は不変です。ここで知りたいのは、$\delta_\lambda$ を第2引数に入れた流です。

<a id="prop-aqg18-lorentz-corner-current"></a>

<!-- formal-statement-start -->
> **命題（PalatiniのLorentz変換の角公式）**
> 四次元の滑らかなPalatini真空解 $(e,\omega)$ と滑らかな線形化解 $\delta$ を取り、$\lambda$ は場によらない滑らかな無限小Lorentz変換とする。固定埋め込みの向き付きコンパクトな三次元切片 $\Sigma$ の境界を $C$ とする。変換を $\delta_\lambda e=-\lambda e$、$\delta_\lambda\omega=D\lambda$ とする。このとき

$$
\mathcal J_P(\delta,\delta_\lambda)
=d\langle\delta P,\lambda\rangle,\qquad
\Omega_\Sigma(\delta,\delta_\lambda)
=\int_C\langle\delta P,\lambda\rangle.
$$

> 従って、変換が許容され、角で $\lambda=0$ なら、$\delta_\lambda$ は切片積分の零方向である。
<!-- formal-statement-end -->

### 証明の見取り図

接続変分 $D\lambda$ を部分積分すると、線形化した接続方程式に比例する項と全微分に分かれます。前者は場の方程式のため消え、後者だけが角に残ります。

<!-- proof-start -->
### 証明

[AQG6の独立変分](../AQG6/index.md#prop-aqg6-first-variation)では接続の方程式は $DP=0$ です。実際、接続変分 $v$ に対する内部項は $-\langle DP,v\rangle$ であり、内部に台を持つ任意の $v$ に対して停留する条件です。

$v=\delta\omega$ と書き、$DP=0$ を線形化します。下付き2添字の形式に対する行列 $v$ の作用を $v\cdot P$ とすれば

$$
D\delta P+v\cdot P=0.
$$

具体的には $(v\cdot P)_{cd}=-v^a{}_c\wedge P_{ad}-v^a{}_d\wedge P_{ca}$ です。縮約の不変性を無限小変換で微分すると、任意の内部反対称行列 $B$ に対し

$$
\langle \lambda\cdot P,B\rangle
+\langle P,[\lambda,B]\rangle=0.
$$

例えば $B$ が0形式の場合、上付き添字への作用は $[\lambda,B]^{cd}=\lambda^c{}_a B^{ad}+\lambda^d{}_a B^{ca}$ です。下付き添字への作用と縮約すると

$$
\begin{aligned}
\langle\lambda\cdot P,B\rangle
&=-\lambda^a{}_c P_{ad} B^{cd}
  -\lambda^a{}_d P_{ca} B^{cd},\\
\langle P,[\lambda,B]\rangle
&=P_{cd}\lambda^c{}_a B^{ad}
  +P_{cd}\lambda^d{}_a B^{ca}.
\end{aligned}
$$

第2式の各項で総和添字 $a,c$ または $a,d$ を交換すると第1式の対応項と相殺します。$\lambda$ は0形式で、$P$ は2形式なので、$B$ を1形式に替えても積の順序による負号は加わりません。

四脚の変換は $-\lambda$ の作用なので $\delta_\lambda P=-\lambda\cdot P$ です。従って

$$
\langle\delta_\lambda P,v\rangle
=\langle P,[\lambda,v]\rangle.
$$

一方、線形化した接続方程式を $\lambda$ と縮約すると、同じ不変性から

$$
\langle D\delta P,\lambda\rangle
=-\langle v\cdot P,\lambda\rangle
=\langle P,[v,\lambda]\rangle
=-\langle P,[\lambda,v]\rangle.
$$

[Palatiniのシンプレクティック流の成分公式](../AQG16/index.md#prop-aqg16-palatini-current)に代入すると

$$
\mathcal J_P(\delta,\delta_\lambda)
=\langle\delta P,D\lambda\rangle
-\langle P,[\lambda,v]\rangle
$$

$$
=\langle\delta P,D\lambda\rangle
+\langle D\delta P,\lambda\rangle.
$$

縮約では接続項が相殺し、$\delta P$ の次数が2なので[次数付きLeibniz則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)の符号は正です。最後の式は $d\langle\delta P,\lambda\rangle$ です。[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)をこの2形式の切片への引き戻しに適用すれば角公式が得られます。角で $\lambda=0$ なら任意の許容 $\delta$ について積分が零になります。
<!-- proof-end -->

重要なのは $\lambda=0$ を切片全体に課す必要はないことです。内部でいくら変換しても角で消えれば零方向です。逆に角で非零というだけで必ず非零方向になるわけでもありません。例えば角で $P$ の引き戻しを固定する境界条件では、許容変分の $\delta P$ が零になるからです。境界条件が変換そのものを許さない場合もあります。

## 3. 表面電荷を積分できる条件

角公式は、変換を一つ選んで各摂動に実数を割り当てます。この割り当てがある実数値関数 $Q$ の微分なら、$Q$ を変換に対応する電荷と解釈できます。すべての割り当てが微分になるわけではないので、まず意味をはっきりさせます。

解の滑らかな有限パラメータ族を取り、その開いたパラメータ領域を $V\subset\mathbb R^m$ とします。$\delta$ はこの族の接ベクトルです。変換 $\delta_\lambda$ は周囲の許容解空間の摂動として存在すればよく、族の接ベクトルそのものである必要はありません。

各点で $\delta$ に線形な量

$$
\alpha_\lambda(\delta)=\Omega_\Sigma(\delta,\delta_\lambda)
$$

を族の上の[1形式](../../../幾何系/GEO/GEO7/index.md#def-geo7-differential-form)とみなします。パラメータを $p^1,\ldots,p^m$ とし、各座標方向の値を $\alpha_i=\alpha_\lambda(\partial_{p^i})$ と書きます。

任意の接ベクトルに対して

$$
\delta=\sum_i u^i\partial_{p^i},\qquad
\alpha_\lambda(\delta)=\sum_i\alpha_i u^i
$$

です。一方、関数 $Q$ のパラメータに関する微分は

$$
d_VQ(\delta)=\sum_i(\partial_{p^i}Q)u^i
$$

です。すべての $\delta$ について一致することを積分可能性の条件にします。

<a id="def-aqg18-surface-charge-integrability"></a>

<!-- formal-statement-start -->
> **定義（表面電荷の積分可能性）**
> 固定切片 $\Sigma$ とその境界 $C$、滑らかな許容解族 $V$、許容変換を選ぶ。角で与えられる1形式 $\alpha_\lambda$ が、$V$ 上の滑らかな実数値関数 $Q_\lambda$ の微分

$$
d_V Q_\lambda=\alpha_\lambda
$$

> と書けるとき、この族の上で表面電荷は積分可能であるという。ここで $d_V$ は時空の外微分でなく解族のパラメータに関する微分である。$Q_\lambda$ は連結成分ごとの加法定数を除いて定まる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg18-surface-charge-integrability -->
### 平坦なトーラスの面積を変える例

**定義の確認**：解族、許容変換、角での1形式、原始関数を順に確かめます。

宇宙定数 $\Lambda=0$ とし、時空を局所的に $(t,x,y,z)$ で表し、$y,z$ は周期1とします。$A>0$ として

$$
e=(dt,dx,A\,dy,dz),\qquad\omega=0
$$

を取ります。[非退化四脚場の定義](../AQG4/index.md#def-aqg4-tetrad)に従い、座標基底 $(\partial_t,\partial_x,\partial_y,\partial_z)$ から内部成分へ移す行列は

$$
E=(e^a(\partial_\mu))=\operatorname{diag}(1,1,A,1).
$$

$\det E=A>0$ なので線形同型かつ向き適合です。各時空点で $\omega=0$ は内部計量保存条件を満たします。

$A$ は時空方向に一定なので $de^a=0$ です。接続が零であるため[捩率](../AQG5/index.md#def-aqg5-torsion-form)も

$$
T^a=de^a+\omega^a{}_b\wedge e^b=0
$$

となり、曲率も零です。[Palatiniの真空停留条件](../AQG6/index.md#thm-aqg6-vacuum-equivalence)を満たします。$V=(0,\infty)$ が解族のパラメータ領域です。

$\Sigma$ を $t=x=s$、$0\le s\le1$ の光的切片、向きを $ds\wedge dy\wedge dz$ とします。[四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric)から

$$
g=-dt^2+dx^2+A^2dy^2+dz^2
$$

です。切片上では $dt=dx=ds$ なので誘導計量は $A^2dy^2+dz^2$ となり、$\partial_s$ が核に入ります。

角では $e^2\wedge e^3=A\,dy\wedge dz$ が面積形式であり、周期1の各方向を積分すると $C_1,C_0$ の面積はともに $A$ です。

法線の混合添字の行列 $K$ を $K^0{}_1=K^1{}_0=1$、他の成分を零とします。時間・第1空間の2次元ブロックで

$$
\eta K=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad K^{\mathsf T}\eta=(\eta K)^{\mathsf T}.
$$

和は零で、他のブロックも零です。[無限小Lorentz変換の条件](../AQG4/index.md#prop-aqg4-infinitesimal)を満たします。$\lambda=sK$ を切片の近傍に滑らかに延長して使います。[光的法線の規格化と法線接続](../AQG17/index.md#prop-aqg17-boost-connection)の変換は計量を保存します。境界で内部四脚の表示を自由に変えられると仮定し、面積変化も許します。

角に引き戻すと $e^0=e^1=0$ です。$\epsilon_{2301}=1$、$\epsilon_{3201}=-1$ から

$$
P_{01}=\frac{e^2\wedge e^3-e^3\wedge e^2}{4\kappa}
=\frac{A}{2\kappa}dy\wedge dz.
$$

$\lambda^{01}=s$、$\lambda^{10}=-s$、$P_{10}=-P_{01}$ なので01・10成分の寄与を加えると

$$
\langle\delta P,\lambda\rangle=\frac{s\,\delta A}{\kappa}\,dy\wedge dz
$$

になります。$C_1$ では $s=1$、$C_0$ では $s=0$ であり、[角公式](#prop-aqg18-lorentz-corner-current)から

$$
\alpha_\lambda=\frac{1}{\kappa}d_V A.
$$

$Q_\lambda=A/\kappa$ は $V$ 全体で滑らかで、微分は上式です。これで定義の条件を満たします。二つの角で同じ定数のブーストをすれば、両端の寄与が打ち消し合うことにも注意してください。
<!-- definition-example-end -->

空間的な角では、その接平面に直交する法線平面は時間方向1本と空間方向1本を持ちます。$e^0,e^1$ の角への引き戻しが零となり、$e^2,e^3$ が角の正規直交余標構となる四脚を適合四脚と呼びます。法線平面のブーストは前例の $K$ に実関数 $\beta$ を掛けた $\lambda=\beta K$ で表します。

<a id="prop-aqg18-fixed-lorentz-charge"></a>

<!-- formal-statement-start -->
> **命題（固定Lorentzパラメータの表面電荷）**
> [角公式](#prop-aqg18-lorentz-corner-current)の仮定の下で、$\lambda$ と角の埋め込みを場によらず固定する。滑らかな許容解族上の表面電荷は

$$
Q_\lambda=\int_C P_{cd}\lambda^{cd}
$$

> と選べる。空間的な角に適合する四脚で法線ブースト $\lambda=\beta K$ を取ると、その角一枚の誘導向きにおける寄与は

$$
Q_\beta=\frac{1}{\kappa}\int_C\beta\varepsilon,
$$

> である。ここで $\varepsilon=e^2\wedge e^3$ は正向きの面積2形式とし、反対向きの角では寄与の符号を反転する。
<!-- formal-statement-end -->

### 証明の見取り図

固定パラメータでは変分が $P$ のみに作用します。法線の01成分と10成分を両方数えることで係数を確定します。

<!-- proof-start -->
### 証明

角は固定かつコンパクトで、場とパラメータの依存が滑らかなので微分と引き戻し・積分を交換できます。

$$
\delta Q_\lambda
=\int_C (\delta P_{cd})\lambda^{cd}
+\int_C P_{cd}\delta\lambda^{cd}.
$$

第2項は固定パラメータの仮定で零です。第1項は[角公式](#prop-aqg18-lorentz-corner-current)の右辺なので電荷の微分になります。

適合四脚では角の接ベクトルに $e^0,e^1$ を入れると零で、$e^2,e^3$ は角の正規直交余標構です。[法線接続の計算](../AQG17/index.md#prop-aqg17-boost-connection)と同じ向きで $\varepsilon=e^2\wedge e^3$ を取ります。$\epsilon_{2301}=1$、$\epsilon_{3201}=-1$ なので

$$
P_{01}=\frac{1}{4\kappa}
(e^2\wedge e^3-e^3\wedge e^2)
=\frac{\varepsilon}{2\kappa}.
$$

また $\lambda^{01}=\beta$、$\lambda^{10}=-\beta$、$P_{10}=-P_{01}$ だから縮約は

$$
P_{01}\beta+P_{10}(-\beta)
=\frac{\beta\varepsilon}{\kappa}.
$$

積分して主張を得ます。
<!-- proof-end -->

例えば一定の $\beta=1$ で面積 $A$ の角一枚に対して $Q=A/(8\pi G_N)$ です。これはこのポテンシャルの選択と符号の規約での古典電荷です。角項の変更が切片形式に及ぼす影響は[AQG16の光的流束の角における変化](../AQG16/index.md#prop-aqg16-corner-ambiguity)で見たとおりであり、ポテンシャルを変更した場合の電荷まで同じと仮定しません。

## 4. 積分可能性と流束は別の問い

パラメータを場に応じて選び直す場合には、解族の各点でその値を固定した無限小変換を作ります。シンプレクティック流の成分公式は二つの接ベクトルについて双線形なので、その点の値を代入できます。従って、角公式の右辺は $\langle\delta P,\lambda\rangle$ です。$\delta\lambda$ を足した量ではありません。従って $\int_C P_{cd}\lambda^{cd}$ の微分とは一般に異なります。

<a id="prop-aqg18-charge-obstruction"></a>

<!-- formal-statement-start -->
> **命題（表面電荷の積分可能性の障害）**
> 固定角 $C$ と滑らかな解族 $V$ 上で、滑らかに場に依存する許容Lorentzパラメータ $\lambda$ を考える。1形式を $\alpha_\lambda(\delta)=\int_C\langle\delta P,\lambda\rangle$ とする。交換するパラメータ方向 $\delta_1,\delta_2$ について

$$
(d_V\alpha_\lambda)(\delta_1,\delta_2)
=\int_C\bigl(
\langle\delta_2P,\delta_1\lambda\rangle
-\langle\delta_1P,\delta_2\lambda\rangle
\bigr).
$$

> 右辺が非零となる点では、その近傍で表面電荷は積分可能でない。逆に開いた長方形状の2パラメータ領域で右辺が恒等的に零なら、その領域上で積分可能である。
<!-- formal-statement-end -->

### 証明の見取り図

1形式の二方向の微分の差を取ると $P$ の二階微分は相殺します。残るのは変換パラメータが場に依存することによる項です。

<!-- proof-start -->
### 証明

$d_V$ を1形式にも拡張し、[外微分の定義](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)を解族の座標に適用します。座標方向 $\delta_1=\partial_p,\delta_2=\partial_q$ では $d_V\alpha_\lambda(\delta_1,\delta_2)=\partial_p\alpha_q-\partial_q\alpha_p$ です。一般の交換する方向でも交換子の項が零なので、外微分は $\delta_1(\alpha_\lambda(\delta_2))-\delta_2(\alpha_\lambda(\delta_1))$ です。積の微分により

$$
\delta_1(\alpha_\lambda(\delta_2))
=\int_C\bigl(
\langle\delta_1\delta_2P,\lambda\rangle
+\langle\delta_2P,\delta_1\lambda\rangle
\bigr).
$$

添字を交換した式を引けば[混合偏微分の交換](../../../基礎科目/RA/RA6/index.md#thm-ra6-mixed-partials)により命題の式が残ります。もし $\alpha_\lambda=d_VQ$ なら[混合偏微分の交換](../../../基礎科目/RA/RA6/index.md#thm-ra6-mixed-partials)から $d_V\alpha_\lambda=0$ であるため、非零なら原始関数は存在しません。

逆に長方形領域を座標 $(p,q)$ で表し、$\alpha_\lambda=f(p,q)dp+g(p,q)dq$ とします。閉性は $\partial_p g=\partial_q f$ です。領域の一点 $(p_0,q_0)$ を固定して

$$
Q(p,q)=\int_{p_0}^p f(s,q_0)ds
+\int_{q_0}^q g(p,t)dt
$$

と置きます。長方形なので積分経路が領域内にあります。$\partial_q Q=g(p,q)$ であり、もう一方は

$$
\partial_pQ=f(p,q_0)+\int_{q_0}^q\partial_p g(p,t)dt
$$

$$
=f(p,q_0)+f(p,q)-f(p,q_0)=f(p,q).
$$

従って $d_VQ=\alpha_\lambda$ です。
<!-- proof-end -->

例として前節の平坦解族に一定の法線ブーストの規格化 $\chi\in\mathbb R$ を加えます。四脚を $\exp(-\chi K)e$ に変えれば計量と面積は不変、時空方向には定数なので接続は零のままです。角 $C_1$ では $\lambda=\chi K$、$C_0$ では零となるよう $\lambda=s\chi K$ とします。面積と規格化を独立に動かせる境界データの下で

$$
\alpha_\lambda=\frac{\chi}{\kappa}d_VA,\qquad
d_V\alpha_\lambda=\frac1\kappa d_V\chi\wedge d_VA.
$$

例えば $\delta_1=\partial_\chi,\delta_2=\partial_A$ なら右辺は $1/\kappa$ です。$A\chi/\kappa$ の微分には $A\,d_V\chi/\kappa$ が余計に含まれるため、電荷にはなりません。

### 二つの角で電荷を比較する

コンパクトな光的面 $N=[s_0,s_1]\times C_*$（$s_0<s_1$）を取り、向きを $ds\wedge\varepsilon$ とします。$C_*$ は閉じた二次元切断面で、$\partial N=C_1-C_0$ です。[光的シンプレクティック流束の定義](../AQG16/index.md#def-aqg16-null-symplectic-flux)に従って $F_N=\int_N\mathcal J_P$ と書きます。固定 $\lambda$ に対して[角公式](#prop-aqg18-lorentz-corner-current)を $N$ 自身に適用すると

$$
F_N(\delta,\delta_\lambda)
=\delta Q_{\lambda,C_1}-\delta Q_{\lambda,C_0}.
$$

ここでは各 $Q_{\lambda,C_i}$ を同じ切断面の向きで定義しています。例えば第3節の平坦解族で $\beta=s$、区間 $[0,1]$ なら、$F_N=\delta A/\kappa$ です。両端の電荷は個別に積分可能でも、流束は非零です。

逆に一枚の角での積分可能性は解族方向の微分の問題で、時空方向の二切断面の差とは異なります。[Palatiniの光的流束収支](../AQG16/index.md#thm-aqg16-null-balance)によれば $\partial U=\Sigma_2-\Sigma_1+N$ の場合に切片形式が保存される条件は $F_N=0$ です。これは電荷の積分可能性とは別に確認します。

ここでは固定埋め込み・内部Lorentz変換・指定ポテンシャルでの電荷を構成しました。任意の時空微分同相、動く角、異なる境界作用を含む一般の表面電荷の分類を行ったわけではありません。次講では境界の変換を扱うために、場の変数を追加する方法を学びます。

## 5. 演習

<a id="ex-aqg18-a01"></a>

### 演習 AQG18-A1：内部添字の縮約

- Level: A

正向きの角で $e^2=2dy,e^3=3dz$、$y,z$ は周期1とする。$\lambda^{01}=4,\lambda^{10}=-4$ で他の成分は零とする。$Q_\lambda$ を求めよ。

<!-- solution-start -->
[固定Lorentzパラメータの表面電荷](#prop-aqg18-fixed-lorentz-charge)で $\varepsilon=6dy\wedge dz$ です。$P_{01}=3dy\wedge dz/\kappa$、$P_{10}=-P_{01}$ なので

$$
Q_\lambda=\int_{T^2}(4P_{01}-4P_{10})
=\frac{24}{\kappa}.
$$

片方の添字だけを数えると半分になってしまいます。
<!-- solution-end -->

<a id="ex-aqg18-a02"></a>

### 演習 AQG18-A2：内部で非零の変換

- Level: A

$\Sigma=[0,1]\times T^2$ の滑らかな真空背景と許容線形化解を考える。$\lambda=s(1-s)K$ が許容変換であるとき、切片形式の零方向となることを示せ。

<!-- solution-start -->
角の $s=0,1$ では $\lambda=0$ です。[角公式](#prop-aqg18-lorentz-corner-current)を使うと

$$
\Omega_\Sigma(\delta,\delta_\lambda)
=\int_{C_1}\langle\delta P,0\rangle
-\int_{C_0}\langle\delta P,0\rangle=0.
$$

任意の許容 $\delta$ に対して零です。内部の $s=1/2$ では $\lambda=K/4$ ですが、それでも境界積分は零です。
<!-- solution-end -->

<a id="ex-aqg18-a03"></a>

### 演習 AQG18-A3：角の向き

- Level: A

前節の平坦トーラス解で、$\Sigma=[0,1]\times T^2$ に向き $ds\wedge dy\wedge dz$ を与える。面積は両端で $A>0$、固定 $\beta=2-3s$ とする。全角の電荷とその面積変分を求めよ。

<!-- solution-start -->
境界向きは $C_1-C_0$ です。[固定Lorentzパラメータの表面電荷](#prop-aqg18-fixed-lorentz-charge)を各角に適用すると $\beta(1)=-1,\beta(0)=2$ より

$$
Q=\frac{-A-2A}{\kappa}=-\frac{3A}{\kappa},
\qquad \delta Q=-\frac{3}{\kappa}\delta A.
$$

切片の向きを反転すれば両式の符号が反転します。
<!-- solution-end -->

<a id="ex-aqg18-a04"></a>

### 演習 AQG18-A4：面積固定

- Level: A

適合四脚を保つ許容摂動について、角上の面積形式の変分が各点で零とする。許容される固定法線ブースト $\beta$ に対し、角公式の値を求めよ。適合四脚を保つという仮定を外した場合、面積固定だけから全Lorentz変換について同じ結論を出せるか。

<!-- solution-start -->
[固定Lorentzパラメータの表面電荷](#prop-aqg18-fixed-lorentz-charge)を微分すれば

$$
\alpha_\beta(\delta)=\frac1\kappa\int_C\beta\,\delta\varepsilon=0.
$$

適合四脚を保つ摂動では角への引き戻しで $e^0=e^1=0$ が保たれ、$P$ の01・10成分以外も零のままなので、実際には全許容Lorentz変換との縮約が零です。

しかし適合四脚を保つ条件を外すと、一般のLorentz変換では[角公式](#prop-aqg18-lorentz-corner-current)が全成分の $\delta P_{cd}$ を縮約するので、面積形式の固定だけでそのすべてを固定したとは限りません。

具体的に、平坦トーラス解の正向きの角で、内部の1・2方向を回転させる摂動

$$
\delta e^1=-e^2,\quad \delta e^2=e^1,\quad
\delta e^0=\delta e^3=0
$$

を許すとします。これは計量を保つLorentz変換なので、角の誘導計量から定まる面積形式も不変です。しかし $P_{02}=-e^1\wedge e^3/(2\kappa)$ なので角への引き戻しで

$$
\delta P_{02}=\frac{e^2\wedge e^3}{2\kappa}
=\frac{\varepsilon}{2\kappa}.
$$

この角で02方向のブースト $\lambda^{02}=1,\lambda^{20}=-1$ を許すと、縮約の寄与は $\varepsilon/\kappa$ となります。二角の切片なら他方の角で $\lambda=0$ となるよう滑らかに延長すれば、全角でも $A/\kappa\ne0$ です。従って面積固定だけでは全Lorentz変換に対する零方向性は保証されません。全成分の引き戻しを固定するなら全許容変換について零となります。
<!-- solution-end -->

<a id="ex-aqg18-b01"></a>

### 演習 AQG18-B1：流を直接計算する

- Level: B

$\Lambda=0$ の解 $e=(dt,dx,A\,dy,dz)$、$\omega=0$、$A>0$ を取り、$t=x=s$、$0\le s\le2$、周期1のトーラスの光的面を考える。第1摂動は面積の変化 $\delta A=a$、第2摂動は $\lambda=s^2K$ の変換とする。流束を直接計算し、角公式と照合せよ。

<!-- solution-start -->
第1摂動では $\delta\omega=0$、$\delta P_{01}=a\,dy\wedge dz/(2\kappa)$ です。

第2摂動では $\omega=0$ なので $\delta_\lambda\omega=d\lambda=2sKds$ です。二つの上付き添字に直すと01成分は $2sds$、10成分はその負です。

[Palatiniのシンプレクティック流の成分公式](../AQG16/index.md#prop-aqg16-palatini-current)に代入すると、第2項は $\delta\omega=0$ により消え、残る01・10成分から

$$
\mathcal J_P
=2\frac{a}{2\kappa}dy\wedge dz\wedge 2sds
=\frac{2sa}{\kappa}ds\wedge dy\wedge dz.
$$

$ds$ を先頭に移すと二回の交換になるので符号は正です。

従って

$$
F_N=\frac{a}{\kappa}\int_0^2 2sds=\frac{4a}{\kappa}.
$$

両摂動は平坦解族とそのLorentz変換から作るため線形化解です。[角公式](#prop-aqg18-lorentz-corner-current)では端でのパラメータの差は $4-0$ であり、$\delta Q_{C_1}-\delta Q_{C_0}=4a/\kappa$ と一致します。
<!-- solution-end -->

<a id="ex-aqg18-b02"></a>

### 演習 AQG18-B2：場に依存しても積分できる場合

- Level: B

面積 $A>0$ と規格化 $\chi\in\mathbb R$ の平坦解族で、角の1形式を $\alpha=A^2d_VA/\kappa$ とする。表面電荷を構成し、$A^3/\kappa$ ではない理由を説明せよ。

<!-- solution-start -->
これは片端で $\beta=A^2$、他端で零とする変換の角公式です。$A^2$ は解族の値に依存しますが、$\chi$ に依存しません。微分すると

$$
d_V\alpha=\frac{2A}{\kappa}d_VA\wedge d_VA=0.
$$

直接積分して $Q=A^3/(3\kappa)$ を得ます。$\partial_AQ=A^2/\kappa$、$\partial_\chi Q=0$ なので全域で[表面電荷の積分可能性](#def-aqg18-surface-charge-integrability)を満たします。$A^3/\kappa$ を微分すると $3A^2d_VA/\kappa$ となり、パラメータの変分まで足してしまうため一致しません。
<!-- solution-end -->

<a id="ex-aqg18-b03"></a>

### 演習 AQG18-B3：経路依存性

- Level: B

$(A,\chi)\in(0,\infty)\times\mathbb R$ 上の角の1形式 $\alpha=\chi\,d_VA/\kappa$ を、$(1,0)$ から $(3,2)$ へ二通りの折れ線（先に $A$ を変える経路、先に $\chi$ を変える経路）で積分せよ。

<!-- solution-start -->
先に $A$ を変える区間では $\chi=0$ なので積分は零です。続く区間では $A=3$ 固定で $d_VA=0$、従って総和は零です。

逆順では最初の区間で $A=1$ 固定なので零です。次は $\chi=2$ なので

$$
\int_1^3\frac{2}{\kappa}dA=\frac4\kappa.
$$

始点・終点が同じでも値が異なります。もし $\alpha=d_VQ$ ならどちらも $Q(3,2)-Q(1,0)$ になるはずなので積分可能ではありません。[積分可能性の障害](#prop-aqg18-charge-obstruction)の $d_V\alpha=d_V\chi\wedge d_VA/\kappa$ が非零という判定とも一致します。
<!-- solution-end -->

<a id="ex-aqg18-c01"></a>

### 演習 AQG18-C1：電荷・縮退・流束の区別

- Level: C

平坦解族 $e=(dt,dx,A\,dy,dz)$、$\omega=0$、$\Lambda=0$ を、一定の法線ブースト $\exp(-\chi K)$ で変換した二パラメータ族を考える。$A>0,\chi\in\mathbb R$。光的切片は $t=x=s$、$0\le s\le1$、周期1のトーラスとし、面積と内部表示の変化を許す。変換パラメータ $\lambda=s(b+c\chi)K$ を考える。$b,c$ は実定数である。

1. 角の1形式を求めよ。
2. 全族で積分可能となる $b,c$ の条件と、電荷を求めよ。
3. $c=0$ で変換が全族の摂動との組について零となる条件を求めよ。
4. $c=0,b=2$ のとき、$\delta A=3$ に対する光的流束を求め、積分可能性と保存を区別せよ。

<!-- solution-start -->
一定の $\chi$ による変換は時空方向に定数なので接続は零のまま、四脚は非退化で曲率・捩率も零です。[光的法線の規格化と法線接続](../AQG17/index.md#prop-aqg17-boost-connection)から角の面積形式は $\varepsilon=A\,dy\wedge dz$ のままです。角での01成分は $P_{01}=\varepsilon/(2\kappa)$、10成分も縮約に同じ寄与をします。

1. 各点で $\lambda$ の値を固定して変換方向を作り、[角公式](#prop-aqg18-lorentz-corner-current)を適用します。$s=0$ の寄与は零、$s=1$ のパラメータは $b+c\chi$ なので

$$
\alpha_\lambda=\frac{b+c\chi}{\kappa}d_VA.
$$

2. [積分可能性の障害](#prop-aqg18-charge-obstruction)により

$$
d_V\alpha_\lambda=\frac{c}{\kappa}d_V\chi\wedge d_VA.
$$

二方向は独立だから $c\ne0$ では局所的にも原始関数は存在しません。$c=0$ なら $Q=bA/\kappa$ とすれば微分が一致します。

3. $c=0$ のとき、面積方向 $\partial_A$ との組は $b/\kappa$ です。全族の摂動について零となるのは $b=0$ の場合に限ります。$b=0$ なら変換自体が零なので、周囲の全許容摂動との組も零です。

4. $Q=2A/\kappa$ で積分可能ですが、[角公式](#prop-aqg18-lorentz-corner-current)を光的面に使うと

$$
F_N=\delta Q_{C_1}-\delta Q_{C_0}=\frac6\kappa.
$$

実際 $D\lambda=2Kds$、$\delta P_{01}=3dy\wedge dz/(2\kappa)$、$\delta\omega=0$ です。[Palatiniのシンプレクティック流の成分公式](../AQG16/index.md#prop-aqg16-palatini-current)に代入すると流は $6ds\wedge dy\wedge dz/\kappa$ となり、積分しても一致します。[Palatiniの光的流束収支](../AQG16/index.md#thm-aqg16-null-balance)で保存を判断する際には、この非零の流束を含めた全側面の寄与が必要です。原始関数の存在は流束の消滅を保証しません。
<!-- solution-end -->

境界があると、内部の変換を単に冗長な表示として除くことはできません。角の変分を許すかどうかが、切片形式の零方向と電荷を決めます。
