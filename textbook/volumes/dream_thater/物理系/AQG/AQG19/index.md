# AQG19 重力のエッジモード

[AQG18の角公式](../AQG18/index.md#prop-aqg18-lorentz-corner-current)では、同じ計量を表す内部Lorentz変換でも、有限の切片の端に電荷を持ちうることが分かりました。角で四脚の表示を固定すれば変換の自由を制限できます。しかし、二つの領域を別々に記述してから貼り合わせたいときには、各領域の内部表示を自由に選べる方が便利です。

そこで角に参照枠を追加します。内部表示と参照枠を同時に変える操作では電荷の変分が打ち消され、参照枠だけを相対的に変える操作には電荷が残ります。この違いをまずPalatini理論で導き、次に有限個の変数を持つ模型で商空間を具体的に作ります。

## 1. 角に参照枠を置く

四次元の滑らかなPalatini真空解のうち、[非退化四脚](../AQG4/index.md#def-aqg4-tetrad) $e$ と[内部計量を保存するスピン接続](../AQG5/index.md#def-aqg5-spin-connection) $\omega$ を一つの表示で書ける領域を考えます。内部計量は $\eta=\operatorname{diag}(-1,1,1,1)$、$\epsilon_{0123}=1$、$\kappa=8\pi G_N>0$ です。向き付きコンパクトな固定三次元切片 $\Sigma$ とその境界 $C=\partial\Sigma$ を取り、二次元の角の向きは[AQG18と同じ境界向き](../../../幾何系/GEO/GEO8/index.md#def-geo8-boundary-orientation)に従います。以下、切片・角への形式の制限は引き戻しを意味します。

[AQG18の角公式](../AQG18/index.md#prop-aqg18-lorentz-corner-current)で用いた2形式と切片ポテンシャルを

$$
P_{cd}=\frac{1}{4\kappa}\epsilon_{abcd}e^a\wedge e^b,
\qquad
\Theta_\Sigma(\delta)=\int_\Sigma P_{cd}\wedge\delta\omega^{cd}
$$

とします。以下、$\langle P,B\rangle=P_{cd}B^{cd}$ と書き、$B$ が時空の形式の場合は外積も含めます。内部添字は $0,1,2,3$ を走り、反復添字をすべて総和します。$B$ を内部ベクトルに作用する混合添字の行列とすると、縮約には $B^{cd}=B^c{}_a\eta^{ad}$ を使います。$\eta^{ad}$ は逆計量の成分です。例えばブースト行列では $B^0{}_1=B^1{}_0=1$ でも $B^{01}=1,\ B^{10}=-1$ になります。

$\delta$ は時空点を固定した滑らかな場の族の接方向です。例えば四脚の族 $e(s)$ のパラメータ $s$ に沿うなら

$$
\delta e=\left.\partial_s e\right|_{s=0}
$$

です。場の変化に関する[外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)は $\mathbb d$、時空の外微分は $d$ と区別します。

滑らかな有限パラメータ族に引き戻せば、$\mathbb d$ はその座標に関する通常の外微分です。切片形式は $\Omega_\Sigma=\mathbb d\Theta_\Sigma$ とし、前講と同じく第2引数に変換を入れます。境界条件は以下の変換と角の変分を許すものに限ります。

[AQG4の局所Lorentz変換](../AQG4/index.md#def-aqg4-local-lorentz)で扱った群を $G=SO^+(1,3)$ とし、角の各点に別の内部参照枠を表す実4次正方行列 $u$ を置きます。$G$ の条件は $u^{\mathsf T}\eta u=\eta$、$\det u=1$、$u^0{}_0>0$ です。第1条件は任意の内部成分列 $v,w$ について $(uv)^{\mathsf T}\eta(uw)=v^{\mathsf T}\eta w$ を要求するものです。第2、第3条件はそれぞれ空間時間全体の向きと時間向きを保つ条件です。

例えば角に住む観測者が自分の基底でベクトル $v$ を記述するとき、バルクの内部表示を $uv$ とします。バルクの表示変更 $g$ に合わせて参照枠も $gu$ に変えることで、観測者の成分は同じままです。

Lorentz Lie代数は [無限小Lorentz変換](../AQG4/index.md#prop-aqg4-infinitesimal) の行列条件

$$
B^{\mathsf T}\eta+\eta B=0
$$

を満たす行列全体です。これは恒等行列を通る群内の曲線の速度の空間です。任意の参照枠の変化を右から逆行列で移せば、恒等行列での速度として表せます。

<a id="def-aqg19-edge-frame"></a>

<!-- formal-statement-start -->
> **定義（角のLorentzエッジモード）**
> 固定角 $C$ 上の滑らかな写像 $u:C\to G$ を追加変数とし、滑らかな内部Lorentz変換 $g:\Sigma\to G$ の下で $u\mapsto g|_C u$ と変換させる。この角の参照枠変数を本章のエッジモードとする。任意の変分に対し

$$
r(\delta)=\delta u\,u^{-1}
$$

> とおく。これは角上のLorentz Lie代数値関数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg19-edge-frame -->
### 法線ブーストによる直接例

**定義の確認**：群への所属、滑らかさ、変換則、変分の値域を順に確かめます。

角を二次元トーラス $T^2=\mathbb R^2/\mathbb Z^2$ とし、$K^0{}_1=K^1{}_0=1$、他の成分が零の行列 $K$ を取ります。$K$ は時間方向と第1空間方向を交換し、残る二方向を零に移す生成元です。定数 $b\in\mathbb R$ に対し $u=\exp(-bK)$ と置きます。$K_{01}$ を $K$ の01平面への制限とすると $K_{01}^2=I_2$ です。[行列指数関数の級数](../AQG4/index.md#prop-aqg4-infinitesimal)を偶数次と奇数次に分けると

$$
\exp(-bK_{01})=\cosh b\,I_2-\sinh b\,K_{01}.
$$

従って01平面の成分は

$$
u_{01\text{ block}}=
\begin{pmatrix}\cosh b&-\sinh b\\-\sinh b&\cosh b\end{pmatrix}.
$$

残りの二方向は恒等変換です。$c=\cosh b=(e^b+e^{-b})/2$、$s=\sinh b=(e^b-e^{-b})/2$ と略記すると

$$
c^2-s^2=\frac{(e^b+e^{-b})^2-(e^b-e^{-b})^2}{4}=1.
$$

01平面の計量との積を取ると

$$
\begin{pmatrix}c&-s\\-s&c\end{pmatrix}
\begin{pmatrix}-1&0\\0&1\end{pmatrix}
\begin{pmatrix}c&-s\\-s&c\end{pmatrix}
=\begin{pmatrix}-c^2+s^2&0\\0&c^2-s^2\end{pmatrix}.
$$

従って $u^{\mathsf T}\eta u=\eta$ です。さらに $\det u=c^2-s^2=1$ で、$u^0{}_0=c>0$ です。角上で定数なので滑らかです。これで群への所属を判定する三条件がすべて成立しました。$g=\exp(-aK)$ なら

$$
gu=\exp(-(a+b)K),\qquad r(\delta)=-K\,\delta b.
$$

$g,u$ は同じ生成元の指数行列なので上の積の式が成り立ちます。また、角の点を固定して $b$ だけを変分すれば $\delta u=-K\exp(-bK)\delta b$ となり、右から $u^{-1}$ を掛けると上の $r(\delta)$ を得ます。$K^{\mathsf T}\eta+\eta K=0$ なので最後の式はLie代数に値を持ちます。一般の $u$ についても群の条件を変分します。

$$
(\delta u)^{\mathsf T}\eta u+u^{\mathsf T}\eta\delta u=0.
$$

左から $u^{-\mathsf T}=(u^{-1})^{\mathsf T}$、右から $u^{-1}$ を掛ければ

$$
(\delta u\,u^{-1})^{\mathsf T}\eta
+\eta(\delta u\,u^{-1})=r^{\mathsf T}\eta+\eta r=0
$$

です。
<!-- definition-example-end -->

## 2. 拡張した切片形式はどの方向を消すか

[前講の角公式](../AQG18/index.md#prop-aqg18-lorentz-corner-current)の右辺を打ち消すには、角に $P$ と $r$ の縮約を追加します。切片近傍の場によらない滑らかなLie代数値関数 $\lambda$ に対し、$g(t)=\exp(-t\lambda)$ の $t=0$ の速度で同時変換を定め、$\delta_\lambda$ と書きます。

参照枠では次のように変化します。

$$
\delta_\lambda u=-\lambda u,\qquad
r(\delta_\lambda)=-\lambda.
$$

この符号に合わせて角項を選びます。$\mathbb d u\,u^{-1}$ は接方向 $\delta$ に対して $r(\delta)$ を返す1形式です。$\langle P,r(\delta)\rangle$ は角上の2形式であり、その積分が場の変分に関する1形式を与えます。

<a id="def-aqg19-extended-potential"></a>

<!-- formal-statement-start -->
> **定義（Lorentzエッジ拡張ポテンシャル）**
> 上記の固定切片、角、Palatini解と角のLorentzエッジモードに対して、拡張した場の変分に関する1形式と2形式を

$$
\Theta_{\rm ext}=\Theta_\Sigma+\int_C\langle P,\mathbb d u\,u^{-1}\rangle,
\qquad
\Omega_{\rm ext}=\mathbb d\Theta_{\rm ext}
$$

> と定める。角の積分には切片から誘導された向きを用いる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg19-extended-potential -->
### 一枚の角への寄与

**定義の確認**：前節の定数ブースト参照枠を正向きの適合四脚の角一枚に置きます。面積を $A>0$ とします。具体的には [AQG18の平坦トーラス模型](../AQG18/index.md#def-aqg18-surface-charge-integrability)と同じ四脚と接続

$$
e=(dt,dx,A\,dy,dz),\qquad \omega=0
$$

を取り、$y,z$ は周期1とします。座標基底で四脚の係数行列は $\operatorname{diag}(1,1,A,1)$ です。$A>0$ なので逆行列が存在し、向きに適合します。

$A$ は各解で時空に関して定数なので $de^a=0$、$\omega=0$ から捩率と曲率も零です。[Palatini真空方程式](../AQG6/index.md#thm-aqg6-vacuum-equivalence)を宇宙定数零で満たします。

固定した $t,x$ の角では面積形式は

$$
e^2\wedge e^3=A\,dy\wedge dz
$$

で、周期1の座標にわたる積分は $A$ です。

面積 $A$ と角の参照枠 $b$ は独立に変えられます。接続の変分は零なのでこの族へのバルクポテンシャルの引き戻しは零です。他の角がある場合はそこで参照枠を固定します。

[固定Lorentzパラメータの表面電荷](../AQG18/index.md#prop-aqg18-fixed-lorentz-charge)の01・10両成分の縮約から

$$
\int_C\langle P,K\rangle=A/\kappa
$$

です。

$$
\Theta_{\rm edge}=-\frac A\kappa\mathbb d b,\qquad
\mathbb d\Theta_{\rm edge}=-\frac1\kappa\mathbb d A\wedge\mathbb d b.
$$

例えば $\delta_A=\partial/\partial A$、$\delta_b=\partial/\partial b$ とすると、$\mathbb d A(\delta_A)=\mathbb d b(\delta_b)=1$、交差する評価は零です。[外積の定義](../../../幾何系/GEO/GEO7/index.md#def-geo7-form-wedge)により $(\mathbb d A\wedge\mathbb d b)(\delta_A,\delta_b)=1$ なので、この順序での値は $-1/\kappa$ です。この族への拡張ポテンシャルと2形式の引き戻しはこの角の寄与そのものです。ただし族への制限と、全許容解空間の商とは異なります。
<!-- definition-example-end -->

行列の交換子を $[X,Y]=XY-YX$ と書きます。[スピン接続](../AQG5/index.md#def-aqg5-spin-connection)による共変外微分は、行列値0形式 $\lambda$ に対して $D\lambda=d\lambda+[\omega,\lambda]$ です。非可換なLorentz変換では、$r$ 自身が $u$ に依存するため、$\mathbb d P$ だけでなく $r$ の変分も計算する必要があります。

<a id="prop-aqg19-edge-cancellation"></a>

<!-- formal-statement-start -->
> **命題（Lorentzエッジ項による角電荷の相殺）**
> 固定角を持つ滑らかなPalatini真空解と許容線形化解、滑らかな角の参照枠を考える。場に依存しない滑らかなLorentzパラメータ $\lambda$ に対し、許容同時変換を

$$
\delta_\lambda e=-\lambda e,\qquad
\delta_\lambda\omega=D\lambda,\qquad
\delta_\lambda u=-\lambda u
$$

> とする。任意の許容拡張変分 $\delta$ に対して

$$
\Omega_{\rm ext}(\delta,\delta_\lambda)=0
$$

> が成り立つ。また境界条件を保つ、場によらない有限Lorentz変換の同時作用は拡張ポテンシャルを保つ。
<!-- formal-statement-end -->

### 証明の見取り図

バルク項からは前講の角電荷の微分が生じます。角の項では参照枠の変化と $P$ の変化の両方が現れます。非可換な行列の交換子を残して計算すると、余計な二項が相殺し、バルク電荷の微分の負号だけが残ります。

<!-- proof-start -->
### 証明

$u u^{-1}=I$ を変分すれば

$$
\delta u^{-1}=-u^{-1}(\delta u)u^{-1}.
$$

滑らかな二パラメータ族 $u(s,t)$ 上で $\delta_1=\partial_s,\ \delta_2=\partial_t$ と置き（他方のパラメータと時空点を固定する）、$r_i=\delta_i u\,u^{-1}$ と書きます。積の微分によって

$$
\delta_1 r_2=(\delta_1\delta_2u)u^{-1}-r_2 r_1,
$$

$$
\delta_2 r_1=(\delta_2\delta_1u)u^{-1}-r_1 r_2.
$$

[外微分の公式](../../../幾何系/GEO/GEO7/index.md#thm-geo7-exterior-invariant-formula)では、交換する座標方向に対して $(\mathbb d r)(\delta_1,\delta_2)=\delta_1r_2-\delta_2r_1$ です。上の差を取ると混合微分が消え、

$$
(\mathbb d r)(\delta_1,\delta_2)=[r_1,r_2].
$$

これは右側に逆行列を掛ける記法での符号です。外微分の結果は2形式なので、得られた式は任意の接方向に評価できます。角の追加ポテンシャルの外微分を $\Omega_{\rm edge}$ と書きます。[積の外微分則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)を場の変分について適用すると

$$
\Omega_{\rm edge}(\delta_1,\delta_2)=
\int_C\bigl(
\langle\delta_1P,r_2\rangle
-\langle\delta_2P,r_1\rangle
+\langle P,[r_1,r_2]\rangle
\bigr).
$$

[AQG18の角公式の証明](../AQG18/index.md#prop-aqg18-lorentz-corner-current)で示した縮約の無限小不変性は

$$
\langle\lambda\cdot P,B\rangle
=-\langle P,[\lambda,B]\rangle
$$

です。ここで $\lambda\cdot P$ は下付き内部添字に作用する変換の微分です。同時変換では $\delta_\lambda P=-\lambda\cdot P$、$r_\lambda=-\lambda$ なので

$$
\langle\delta_\lambda P,r\rangle
=\langle P,[\lambda,r]\rangle.
$$

角の2形式の第2引数に同時変換を入れると

$$
\Omega_{\rm edge}(\delta,\delta_\lambda)
=\int_C\bigl(
-\langle\delta P,\lambda\rangle
-\langle P,[\lambda,r]\rangle
+\langle P,[r,-\lambda]\rangle
\bigr).
$$

交換子の反対称性から $[r,-\lambda]=[\lambda,r]$ です。従って

$$
\Omega_{\rm edge}(\delta,\delta_\lambda)
=-\int_C\langle\delta P,\lambda\rangle.
$$

[角公式](../AQG18/index.md#prop-aqg18-lorentz-corner-current)を同じ切片・同じ境界向きで用いるとバルク項は正の同じ積分です。和が零になり、同時変換が零方向になります。

有限変換について、場によらない $g$ では $\delta(gu)(gu)^{-1}=g r g^{-1}$ です。接続変換は $D'(gv)=gDv$ を要求して得られます。内部成分列 $v$ に対し $D=d+\omega$ と書けば

$$
(dg)v+g\,dv+\omega'gv=g\,dv+g\omega v.
$$

任意の $v$ について成り立つため $\omega'=g\omega g^{-1}-dg\,g^{-1}$ です。$g$ は場によらず、$d$ は時空微分なので $\delta(dg)=0$ です。従ってこの接続変換を変分すると $\delta\omega'=g\delta\omega g^{-1}$ です。$P$ の下付き添字の変換と上付き添字の変換を縮約すると元に戻るので、バルク・角双方のポテンシャルが不変です。
<!-- proof-end -->

これで不変性だけでなく、群軌道方向を2形式に入れて零になる水平性も得られました。GMECH5で扱った群作用に関する[不変性と水平性の二条件](../../../幾何系/GMECH/GMECH5/index.md#def-gmech5-basic-form)に対応します。ただし同講の滑らかな商の定理は有限次元の自由・固有作用等を仮定します。ここで無限次元の解空間にその定理を直接適用したわけではありません。

## 3. 角の参照枠だけを変えると電荷が残る

バルクの表示変更が左からの作用であったのに対し、参照枠の内部での基底変更は右から作用させられます。バルクの場 $e,\omega$ は固定したまま、滑らかな $h:C\to G$ を使い $u\mapsto uh$ とします。固定したLie代数値関数 $B$ に対して $h(t)=\exp(tB)$ とすれば、その曲線の $t=0$ の速度は $uB$ です。左作用と右作用は $(gu)h=g(uh)$ によって可換です。

<a id="prop-aqg19-right-charge"></a>

<!-- formal-statement-start -->
> **命題（参照枠の右作用と表面電荷）**
> 固定角のLorentzエッジ拡張ポテンシャルを取り、場によらない滑らかな角上のLie代数値関数 $B$ を選ぶ。右作用の無限小変換 $R_B$ を

$$
R_B e=0,\qquad R_B\omega=0,\qquad R_B u=u B
$$

> とし、この変換が許容されると仮定する。このとき左の同時変換に不変な電荷

$$
H_B=\int_C\langle P,uBu^{-1}\rangle
$$

> が存在して、任意の許容拡張変分について $\Omega_{\rm ext}(\delta,R_B)=\delta H_B$ を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

右作用は $P$ を変えませんが、参照枠に移した生成元 $uBu^{-1}$ は一般の変分で動きます。その微分を交換子で表すと、角の2形式の二つの項がちょうど電荷の微分になります。

<!-- proof-start -->
### 証明

$L=uBu^{-1}$ と書けば $r(R_B)=L$ です。固定した $B$ に対し、前節で $uu^{-1}=I$ を微分して得た $\delta u^{-1}=-u^{-1}(\delta u)u^{-1}$ を積の微分に代入します。

$$
\delta L=(\delta u)Bu^{-1}-uBu^{-1}(\delta u)u^{-1}
=[r,L].
$$

[角の2形式の公式](#prop-aqg19-edge-cancellation)に $R_BP=0$ を代入すると

$$
\Omega_{\rm ext}(\delta,R_B)=
\int_C\bigl(\langle\delta P,L\rangle+\langle P,[r,L]\rangle\bigr).
$$

バルク項は零です。一方 $C$ は固定かつコンパクトで、滑らかな変分のもとで積分と微分を交換できるため

$$
\delta H_B=\int_C\bigl(\langle\delta P,L\rangle+\langle P,\delta L\rangle\bigr).
$$

二式は一致します。左作用 $u\mapsto gu$ では $L\mapsto gLg^{-1}$、$P$ は下付き添字で変換するため縮約は不変です。
<!-- proof-end -->

法線ブーストの可換な部分群に制限し、$u=\exp(-bK)$、$B=K$ とすれば $L=K$ です。正向きの一枚の角では $H_K=A/\kappa$ となり、面積が動くなら $\delta H_K=\delta A/\kappa$ は一般に非零です。同時変換が零方向になったことと、右作用も零方向になることは異なります。面積を固定する境界条件ならこの電荷の微分は零になるので、境界条件も欠かせません。

## 4. 有限模型で商を作る

同時変換の零方向を消す操作を、法線ブーストの可換な部分だけを模した模型で実行します。バルク側の表示を実数 $q$、角の表示を実数 $b$、電荷に対応する量を $p$ とします。

模型の切片ポテンシャルを $p\,dq$、角の追加項を $-p\,db$ とします。ここでは時空の座標を扱わないので、模型内の外微分（前節の $\mathbb d$ に対応）を $d$ で表します。例えば $dq(V)$ は接方向 $V$ の $q$ 成分です。

[非退化な交代形式](../../../幾何系/SYM/SYM1/index.md#def-sym1-nondegenerate-form)の条件に従い、すべての $W$ に対して $\Omega(W,V)=0$ となる $V$ を核と呼びます。$p$ は自由な実数とし、重力の正面積に対応する場合は $p>0$ に制限します。

<a id="prop-aqg19-finite-quotient"></a>

<!-- formal-statement-start -->
> **命題（可換エッジ模型の簡約）**
> $M=\mathbb R^3$ の座標を $(q,b,p)$ とし、1形式 $\vartheta=p(dq-db)$ と2形式 $\Omega=d\vartheta$ を置く。任意の実数 $a$ による同時並進

$$
(q,b,p)\mapsto(q+a,b+a,p)
$$

> を同一視する。商は座標 $(x,p)=(q-b,p)$ を持つ $\mathbb R^2$ であり、その非退化な2形式は

$$
\bar\Omega=dp\wedge dx
$$

> である。$\Omega$ の核は同時並進の方向だけである。
<!-- formal-statement-end -->

### 証明の見取り図

共通に移動する座標と差の座標に分ければ、形式には差だけが残ります。核を成分で求めると同時並進以外の方向は消えていないことが確かめられます。

<!-- proof-start -->
### 証明

[外微分の積の規則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)から

$$
\Omega=dp\wedge dq-dp\wedge db.
$$

$V=(v_q,v_b,v_p)$、$W=(w_q,w_b,w_p)$ とすると

$$
\Omega(W,V)=w_p(v_q-v_b)-v_p(w_q-w_b).
$$

すべての $W$ に対して零と仮定し、$W=(0,0,1)$ を選べば $v_q-v_b=0$、$W=(1,0,0)$ を選べば $v_p=0$ です。逆にこの二条件で式は零になります。従って核は $\partial_q+\partial_b$ の張る直線です。

射影 $\pi(q,b,p)=(q-b,p)$ は全射で、任意の $(x,p)$ の逆像は $(x+b,b,p)$（$b\in\mathbb R$）です。これはちょうど一つの同時並進軌道です。各軌道の代表 $(x,0,p)$ は滑らかに選べるので商を $\mathbb R^2$ と同一視できます。

$$
\pi^*(dp\wedge dx)=dp\wedge d(q-b)=\Omega.
$$

商では $\bar\Omega(W,V)=w_pv_x-v_pw_x$ です。商の接ベクトル $(v_x,v_p)$ をすべての $(w_x,w_p)$ と組にして零なら、$w_p=1,w_x=0$ および $w_p=0,w_x=1$ を順に選べば $v_x=v_p=0$ です。従って商の形式は非退化です。
<!-- proof-end -->

これを制約から作ることもできます。四変数 $(q,b,p_q,p_b)$ とポテンシャル

$$
\vartheta_0=p_qdq+p_bdb
$$

を取り、同時並進の電荷 $J=p_q+p_b$ を零にします。微分は

$$
dJ=dp_q+dp_b
$$

で全射（例えば $p_q$ 方向だけで任意の実数を得る）なので零レベルは正則です（[正則値と接空間](../../../幾何系/GMECH/GMECH4/index.md#prop-gmech4-tangent-regular)）。制約上では $p_q=p,p_b=-p$ なので

$$
\vartheta_0|_{J=0}=\vartheta
$$

です。

同時並進 $(q,b,p_q,p_b)\mapsto(q+a,b+a,p_q,p_b)$ で点が固定されれば $q+a=q$ なので $a=0$ です。従って作用は自由です。作用写像のコンパクト集合の逆像では始点・終点が有界であり、移動量 $a$ は二つの点の位置座標の差なので有界です。この逆像は連続性により閉じてもいるため、有限次元Euclid空間内でコンパクトです。従って [自由作用と固有作用](../../../幾何系/GMECH/GMECH4/index.md#def-gmech4-free-proper) の両条件を満たします。

[Hamilton作用の定義](../../../幾何系/GMECH/GMECH2/index.md#def-gmech2-hamiltonian-action)の条件も確認します。$\omega=-d\vartheta_0$ は[標準余接束のシンプレクティック形式](../../../幾何系/SYM/SYM3/index.md#thm-sym3-cotangent-symplectic)であり、並進で不変です。生成子 $X=\partial_q+\partial_b$ について

$$
\omega(X,W)=dp_q(W)+dp_b(W)=dJ(W).
$$

また並進では $p_q,p_b$ は不変なので $J$ も不変です。可換群 $\mathbb R$ の余随伴作用は恒等作用であるため、[同変性の定義](../../../幾何系/GMECH/GMECH2/index.md#def-gmech2-coadjoint-equivariance)を満たし、零レベルを保ちます。零レベルは例えば $p_q=p_b=0$ を含むので空ではありません。これは [Marsden–Weinstein簡約](../../../幾何系/GMECH/GMECH5/index.md#thm-gmech5-marsden-weinstein)の有限次元版を符号の規約を変えて実行した例です。GMECHでは $\omega=-d\vartheta_0$ と第1引数への挿入を採用するので、ここでの電荷の微分と一致します。

反対に、角項を $+p\,db$ と誤って選ぶと、同時並進 $V=(1,1,0)$ に対し $\Omega(W,V)=2w_p$ となります。$p$ を変えられる限り零方向にはなりません。補償項の符号は商の存在に直接関わっています。

Donnelly–Freidelの [Local subsystems in gauge theory and gravity](https://doi.org/10.1007/JHEP09%282016%29102)（2016）は境界変数を導入する一般的な動機を与えています。本講では固定埋め込みの内部Lorentz変換と有限模型を扱いました。動く角の埋め込み変数、時空微分同相の全表面対称性、無限次元商の滑らかさは別の問題です。次講では法線ブーストに対する角項の係数を面積と結び付けます。

## 5. 演習

<a id="ex-aqg19-a01"></a>

### 演習 AQG19-A1：参照枠の逆行列

- Level: A

$u=\exp(-bK)$ とし、$K$ は第1節のブースト生成元とする。$b=2$、$\delta b=3$ のとき $r(\delta)$ と $\delta u^{-1}$ を求めよ。

<!-- solution-start -->
[行列指数関数の微分](../AQG4/index.md#prop-aqg4-infinitesimal)では $K$ はその指数行列と可換なので $\delta u=-3K\exp(-2K)$ です。$u^{-1}=\exp(2K)$ を右から掛けて $r=-3K$ を得ます。一方 $\delta u^{-1}=3K\exp(2K)$ です。積の変分を確認すると

$$
(-3K e^{-2K})e^{2K}+e^{-2K}(3K e^{2K})=-3K+3K=0.
$$

したがって[逆行列の変分公式](#prop-aqg19-edge-cancellation)とも一致します。
<!-- solution-end -->

<a id="ex-aqg19-a02"></a>

### 演習 AQG19-A2：角の向き

- Level: A

適合四脚の二つの角が同じ正向きでそれぞれ面積 $A_1=5,A_0=2$ を持ち、境界向きは $C_1-C_0$ とする。両方の参照枠を $u_i=\exp(-b_i K)$ とする。$\kappa>0$ として $b_1,b_0$ がそれぞれ $3,4$ だけ変化する変分に対する角ポテンシャルを計算せよ。

<!-- solution-start -->
[拡張ポテンシャル](#def-aqg19-extended-potential)と[固定Lorentzパラメータの表面電荷](../AQG18/index.md#prop-aqg18-fixed-lorentz-charge)から

$$
\Theta_{\rm edge}=-\frac{A_1}{\kappa}\mathbb d b_1+\frac{A_0}{\kappa}\mathbb d b_0.
$$

二つ目の正号は境界向きの反転です。指定された変分に評価して $(-5\cdot3+2\cdot4)/\kappa=-7/\kappa$ を得ます。
<!-- solution-end -->

<a id="ex-aqg19-a03"></a>

### 演習 AQG19-A3：相対座標と核

- Level: A

有限模型で $(q,b,p)=(5,2,4)$ とする。同時並進 $a=-2$ の代表点と商座標を求め、$V=(2,2,0)$ が零方向であることを確認せよ。

<!-- solution-start -->
並進後の点は $(3,0,4)$ で、商座標は元の点でも移動後でも $(q-b,p)=(3,4)$ です。[可換エッジ模型の簡約](#prop-aqg19-finite-quotient)の成分式に $v_q=v_b=2,v_p=0$ を代入すると、任意の $W$ について $\Omega(W,V)=w_p(2-2)-0=0$ です。
<!-- solution-end -->

<a id="ex-aqg19-a04"></a>

### 演習 AQG19-A4：右作用の符号

- Level: A

正向きの一枚の適合角で $u=\exp(-bK)$、$B=2K$ とする。面積が $A=6$、変分が $\delta A=-1$ のとき $H_B$ と $\delta H_B$ を求めよ。右作用が $b$ をどの向きに動かすかも答えよ。

<!-- solution-start -->
$u$ は $K$ と可換なので $uBu^{-1}=2K$ です。[参照枠の右作用の電荷](#prop-aqg19-right-charge)に代入し、$H_B=2A/\kappa=12/\kappa$、$\delta H_B=2\delta A/\kappa=-2/\kappa$ です。

$$
u\exp(tB)=\exp(-(b-2t)K).
$$

よって $R_Bb=-2$ です。角の2形式 $-\mathbb d A\wedge\mathbb d b/\kappa$ に第2引数として入れても $2\delta A/\kappa$ となります。
<!-- solution-end -->

<a id="ex-aqg19-b01"></a>

### 演習 AQG19-B1：交換子の符号を独立に検算する

- Level: B

$K_1,K_2$ をそれぞれ01、02平面のブースト行列（該当する二つの非対角成分が1）とし、$u(s,t)=\exp(sK_1)\exp(tK_2)$ を考える。$r_s=r(\partial_s),\ r_t=r(\partial_t)$ と書く。原点で $r_s,r_t$ および $\partial_s r_t-\partial_t r_s$ を求めよ。

<!-- solution-start -->
$r_s=r(\partial_s)$、$r_t=r(\partial_t)$ とします。逆行列は $u^{-1}=e^{-tK_2}e^{-sK_1}$ です。$t$ を固定して $s$ で微分すると

$$
(\partial_s u)u^{-1}=K_1 e^{sK_1}e^{tK_2}e^{-tK_2}e^{-sK_1}=K_1.
$$

$s$ を固定して $t$ で微分すれば

$$
(\partial_t u)u^{-1}=e^{sK_1}K_2e^{tK_2}e^{-tK_2}e^{-sK_1}.
$$

従って

$$
r_s=K_1,\qquad
r_t=e^{sK_1}K_2e^{-sK_1}.
$$

原点では $r_s=K_1,r_t=K_2$ です。$r_s$ は $t$ に依存しないので $\partial_t r_s=0$、もう一方は積を微分して

$$
\left.\partial_s r_t\right|_{s=0}=K_1K_2-K_2K_1
$$

です。$E_{ij}$ を第 $i$ 行第 $j$ 列だけが1の行列とすると、$K_1=E_{01}+E_{10}$、$K_2=E_{02}+E_{20}$ です。

標準基底を $v_m$（$m=0,1,2,3$）とします。$E_{kl}$ は $v_l$ を $v_k$ に移し、他の基底ベクトルを零に移します。次に $E_{ij}$ を作用させると、$k=j$ の場合だけ $v_k$ が $v_i$ に移ります。従って

$$
E_{ij}E_{kl}=\begin{cases}E_{il}&(j=k),\\0&(j\ne k).\end{cases}
$$

これを二つのブースト行列の積に代入すると

$$
K_1K_2=E_{12},\qquad K_2K_1=E_{21}.
$$

差は $E_{12}-E_{21}$ で非零です。[角電荷相殺の証明](#prop-aqg19-edge-cancellation)の正の交換子の符号と一致し、可換な場合のようにこの項を落とせないことが分かります。
<!-- solution-end -->

<a id="ex-aqg19-b02"></a>

### 演習 AQG19-B2：制約からの簡約

- Level: B

四変数模型のポテンシャルを $p_qdq+p_bdb$ とする。同時並進の生成子を $X=\partial_q+\partial_b$ とし、電荷を求めよ。電荷を零に制限した場合に2形式の核が増える理由を計算せよ。

<!-- solution-start -->
元の2形式は $dp_q\wedge dq+dp_b\wedge db$ です。第2引数に $X$ を入れると任意の $W$ に対し $W(p_q)+W(p_b)$ なので電荷は $J=p_q+p_b$ です。元の形式で $\Omega(W,V)=0$ を仮定し、$W$ を $p_q,p_b,q,b$ の各座標方向に順に選ぶと、$v_q=v_b=v_{p_q}=v_{p_b}=0$ です。従って核は零です。

$J=0$ 上では $p_q=p,p_b=-p$、従って制限した形式は

$$
dp\wedge dq-dp\wedge db.
$$

[可換エッジ模型の簡約](#prop-aqg19-finite-quotient)の核計算により $v_q=v_b,v_p=0$ が必要十分です。制約上で $W(J)=0$ となるため、元は電荷を変える変分と組にすれば非零だった $X$ が、今度はすべての接方向との組で零になります。
<!-- solution-end -->

<a id="ex-aqg19-b03"></a>

### 演習 AQG19-B3：電荷の左不変性

- Level: B

任意の固定角の右作用パラメータ $B$ に対し、$L=uBu^{-1}$ の同時左変換による変分を求めよ。電荷 $H_B$ が変化しないことを無限小の式で示せ。

<!-- solution-start -->
$\delta_\lambda u=-\lambda u$ なので $r=-\lambda$ です。[右作用の電荷の証明](#prop-aqg19-right-charge)の逆行列微分から

$$
\delta_\lambda L=[-\lambda,L]=-[\lambda,L].
$$

同時変換では $\delta_\lambda P=-\lambda\cdot P$ です。[AQG18の縮約不変性](../AQG18/index.md#prop-aqg18-lorentz-corner-current)を $L$ に適用すると

$$
\langle\delta_\lambda P,L\rangle
=\langle P,[\lambda,L]\rangle.
$$

従って電荷の微分の二項の和は $\langle P,[\lambda,L]\rangle-\langle P,[\lambda,L]\rangle=0$ です。角上で積分して $\delta_\lambda H_B=0$ を得ます。
<!-- solution-end -->

<a id="ex-aqg19-c01"></a>

### 演習 AQG19-C1：補償係数と貼り合わせの模型

- Level: C

$p$ を自由な実数、$c$ を実定数として $\vartheta_c=p(dq-c\,db)$ を考える。

1. 同時並進が $d\vartheta_c$ の零方向となるための $c$ の条件を求めよ。
2. その条件のもとで二領域の商を $(x_1,p_1),(x_0,p_0)$ とし、全形式を $dp_1\wedge dx_1-dp_0\wedge dx_0$ とする。電荷を整合させる制約 $p_1=p_0$ を課したときの制限形式とその核を求めよ。
3. その核を商にした形式を求め、符号を反転しない場合に何が変わるかを示せ。

<!-- solution-start -->
(1) $d\vartheta_c=dp\wedge dq-c\,dp\wedge db$ です。同時並進の生成子 $V=(1,1,0)$ を第2引数に入れると $\Omega(W,V)=(1-c)w_p$ です。$w_p$ は任意なので $c=1$ が必要で、$c=1$ ならすべての $W$ で零となり十分です。

(2) 制約は $p_1-p_0=0$ です。その微分 $dp_1-dp_0$ は全射なので滑らかな三次元のレベル集合です（[正則レベル集合の接空間](../../../幾何系/GMECH/GMECH4/index.md#prop-gmech4-tangent-regular)）。共通値を $p$ として引き戻すと

$$
\Omega_{\rm rest}=dp\wedge(dx_1-dx_0).
$$

任意の接方向 $W$ に対し、第2引数 $V=(v_1,v_0,v_p)$ との組は（$W=(w_1,w_0,w_p)$ という座標順序で）

$$
w_p(v_1-v_0)-v_p(w_1-w_0).
$$

$W$ の $p$ 成分だけを1にすれば $v_1=v_0$、$x_1$ 成分だけを1にすれば $v_p=0$ が必要です。逆にこの条件なら全方向で零なので、核は $\partial_{x_1}+\partial_{x_0}$ の張る直線です。

(3) $y=x_1-x_0$ とすると、同時並進の軌道は $y,p$ を固定した集合です。[有限模型の商の証明](#prop-aqg19-finite-quotient)と同じく代表 $(x_1,x_0,p)=(y,0,p)$ が取れ、商射影 $(x_1,x_0,p)\mapsto(y,p)$ による引き戻しは $dp\wedge d(x_1-x_0)=\Omega_{\rm rest}$ なので、商形式は $dp\wedge dy$ です。任意の方向との組を零にする接ベクトルは、$p$ 方向と $y$ 方向を順に試せば両成分が零となるので非退化です。

一方、二領域の符号をともに正にすると制限形式は $dp\wedge(dx_1+dx_0)$ になり、核は $\partial_{x_1}-\partial_{x_0}$ になります。同じ向きの並進を消そうとしても、その方向との組は $2w_p$ です。境界向きに基づく負号が、どの同時変換を消せるかを決定します。この計算は有限模型の整合であり、重力の全制約を貼り合わせたことを意味しません。
<!-- solution-end -->
