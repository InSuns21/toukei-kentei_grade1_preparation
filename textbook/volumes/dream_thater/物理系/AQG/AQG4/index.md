# AQG4 四脚場と局所Lorentz対称性

<!-- definition-example-audit: strict -->

前講では有限領域の光的境界と切断面を計量から計算しました。今度は同じ計量を、各点に置く四本の測定軸で表現します。[GR4の観測者に付随する局所直交枠](../../GR/GR4/index.md#def-gr4-observer-frame)では一点の時計と物差しを選びましたが、重力の一次形式では軸を近傍全体にわたって滑らかに選び、軸そのものを場の変数にします。軸の取り替えで計量が変わらないことを確かめ、次講で軸の変化を比較する準備をします。

## 1. 四本の1形式で計量を作る

光速を $c=1$ とします。$M$ は滑らかな四次元多様体、$U$ はその座標近傍です。座標を $x^\mu$、[接空間の座標基底](../../../幾何系/GEO/GEO2/index.md#def-geo2-coordinate-basis)を $\partial_\mu=\partial/\partial x^\mu$ とします。

座標1形式 $dx^\mu$ は [実数値関数の微分](../../../幾何系/GEO/GEO2/index.md#def-geo2-function-differential)であり、$dx^\mu(\partial_\nu)=\delta^\mu_\nu$（同じ添字なら1、異なれば0）です。

$a,b$ は内部の測定軸の番号、$\mu,\nu$ は座標添字で、ともに $0,1,2,3$ を走ります。上下に反復する添字は総和を表します。内部空間 $\mathbb R^4$ の固定された [Lorentz内積](../../../幾何系/LORG/LORG1/index.md#def-lorg1-lorentz-inner-product)の行列を $\eta=\operatorname{diag}(-1,1,1,1)$ とします。$\operatorname{diag}$ は指定した成分を対角に並べる記号です。

既習の[微分形式](../../../幾何系/GEO/GEO7/index.md#def-geo7-differential-form)のうち1形式を使い、各点でベクトル $v$ を入力して四つの実数を返す線形写像を作りましょう。成分は $e^a(v)$ という四本の1形式です。これらが接空間の全情報を保持するには、四つの値が分かれば元のベクトルが一意に戻る必要があります。

<a id="def-aqg4-tetrad"></a>

<!-- formal-statement-start -->
> **定義（非退化四脚場）**
> 滑らかな四次元多様体の開集合 $U$ 上の四本の滑らかな実1形式 $e^a$ が、各点 $p$ で線形同型

$$
e_p:T_pM\longrightarrow\mathbb R^4,\qquad
v\longmapsto(e^0_p(v),\ldots,e^3_p(v))
$$

> を与えるとき、これらを非退化四脚場（ここでは余枠としての四脚場）という。座標表示を $e^a=e^a{}_\mu dx^\mu$ とし、行列を $E=(e^a{}_\mu)$ とする。
<!-- formal-statement-end -->

行列 $E$ の行は内部添字、列は座標添字です。座標基底で評価すれば $e^a{}_\mu=e^a(\partial_\mu)$ であり、$v=v^\mu\partial_\mu$ に対して

$$
e^a(v)=e^a{}_\mu dx^\mu(v)=e^a{}_\mu v^\mu .
$$

従って $e_p$ は二つの4次元空間の間で行列 $E$ により表されます。定義の線形同型条件は、任意の内部成分列 $u$ に対して $Ev=u$ が唯一の座標成分列 $v$ を持つこと、すなわち $\det E\ne0$ と同値です。

逆行列 $F=E^{-1}$ は行が座標添字、列が内部添字です。その成分を $e_a{}^\mu=F^\mu{}_a$ と書き、逆四脚を $e_a=e_a{}^\mu\partial_\mu$ とします。

$$
e^a(e_b)=e^a{}_\mu e_b{}^\mu=\delta^a_b,\qquad
e_a{}^\mu e^a{}_\nu=\delta^\mu_\nu .
$$

<!-- definition-example-start: def-aqg4-tetrad -->
### 例：時計の係数が位置で変わる余枠

$U=\{(t,x,y,z):x>0\}$ 上で $e^0=x\,dt,\ e^1=dx,\ e^2=dy,\ e^3=dz$ とします。係数は滑らかで、座標基底の各ベクトルを評価すると $E=\operatorname{diag}(x,1,1,1)$ です。$\det E=x>0$ なので、すべての点で四つの成分から元のベクトルを一意に復元できます。逆四脚は $x^{-1}\partial_t,\partial_x,\partial_y,\partial_z$。例えば $e^0(x^{-1}\partial_t)=1$、$e^i(x^{-1}\partial_t)=0$ であり、残りの三本も座標基底なので上の双対性が成立します。

**定義の確認**：$U$ の全点で係数が滑らかであり、$\det E=x>0$ だから非退化性も満たします。
<!-- definition-example-end -->

四脚の値を使って、二つの接ベクトルの内積を測ります。[双線形形式](../../../基礎科目/LA/LA3E/index.md#def-la3e-bilinear-form)としての積 $e^a\otimes e^b$ は、$(v,w)$ に対して $e^a(v)e^b(w)$ を返します。以下の $g$ は [Lorentz計量](../../../幾何系/LORG/LORG2/index.md#def-lorg2-lorentz-metric)、つまり滑らかで対称・非退化、負方向1本・正方向3本の計量になります。

座標表示と逆計量の成分を次のように書きます。

$$
G=(g_{\mu\nu}),\qquad G^{-1}=(g^{\mu\nu}).
$$

上付きの $\mathsf T$ は行列の転置を表します。以下では対称テンソルの略記として

$$
dt^2=dt\otimes dt,\qquad
2\,dt\,dx=dt\otimes dx+dx\otimes dt
$$

を用います。

<a id="prop-aqg4-metric"></a>

<!-- formal-statement-start -->
> **命題（四脚場による計量復元）**
> 四次元多様体の開集合 $U$ に非退化四脚場 $e$ があるとする。内部計量を $\eta=\operatorname{diag}(-1,1,1,1)$ として

$$
g=\eta_{ab}e^a\otimes e^b,\qquad G=E^{\mathsf T}\eta E
$$

> と置くと $g$ は符号 $(-,+,+,+)$ の滑らかなLorentz計量であり、逆四脚はその直交枠となる。逆計量と行列式は

$$
g^{\mu\nu}=\eta^{ab}e_a{}^\mu e_b{}^\nu,\qquad
\det G=-(\det E)^2
$$

> である。ここで $(\eta^{ab})=\eta^{-1}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

$e$ は各接空間と内部空間の線形同型なので、内部の内積を接空間に引き戻せます。逆行列と行列式を取れば逆計量と体積係数が得られます。

<!-- proof-start -->
### 証明

任意の $v,w\in T_pM$ に対し $g(v,w)=e(v)^{\mathsf T}\eta e(w)$ は対称双線形です。[双線形形式の行列表示](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)に従い座標基底を代入すると、

$$
g_{\mu\nu}=g(\partial_\mu,\partial_\nu)
=\eta_{ab}e^a{}_\mu e^b{}_\nu,\qquad
G=E^{\mathsf T}\eta E.
$$

[双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form)を確認します。$g(v,w)=0$ がすべての $w$ に対して成立すれば、$e$ の全射性から $e(v)^{\mathsf T}\eta u=0$ が任意の $u\in\mathbb R^4$ に対して成立します。$\eta$ は可逆なので $e(v)=0$、単射性から $v=0$ です。逆四脚を代入すれば

$$
g(e_a,e_b)=\eta_{cd}\delta^c_a\delta^d_b=\eta_{ab}.
$$

この基底の表示が負一個・正三個なので [Lorentz計量](../../../幾何系/LORG/LORG2/index.md#def-lorg2-lorentz-metric) の符号条件を満たします。係数は滑らかな $e^a{}_\mu$ の積和なので滑らかです。

$G=E^{\mathsf T}\eta E$ の逆は $F\eta^{-1}F^{\mathsf T}$ です。実際、

$$
G(F\eta^{-1}F^{\mathsf T})
=E^{\mathsf T}\eta(EF)\eta^{-1}F^{\mathsf T}
=E^{\mathsf T}F^{\mathsf T}=I .
$$

その成分表示が逆計量の式です。行列式の積法則と $\det\eta=-1$ により $\det G=-(\det E)^2$ となります。
<!-- proof-end -->

先の例なら $g=-x^2dt^2+dx^2+dy^2+dz^2$、$G^{-1}=\operatorname{diag}(-x^{-2},1,1,1)$ です。$x=0$ を同じ座標近傍に含めると、四脚が非退化である条件を失います。そこで得られる行列は逆計量を持ちません。これは四脚表示が座標や領域に依存することの一例であって、別の座標で延長できないという主張ではありません。

## 2. 与えられた計量から局所的に四脚を選ぶ

計量を四脚から作るだけでなく、逆方向も必要です。ここで[多様体の向き](../../../幾何系/GEO/GEO8/index.md#def-geo8-oriented-atlas)とは順序付き基底のうち正とみなすクラスを選ぶことを指し、時間向きとは [時間向きの定義](../../../幾何系/LORG/LORG2/index.md#def-lorg2-time-orientation) の未来錐の選択です。

正の座標のもとで逆四脚の係数行列は $F=E^{-1}$ です。[ベクトル空間の向き](../../../幾何系/GEO/GEO8/index.md#def-geo8-vector-space-orientation)の判定に用いる基底変換の行列式は $\det F=1/\det E$ なので、$\det E>0$ と逆四脚が正の向きであることは同値です。時間向き付き計量に対し逆四脚の $e_0$ が未来向きなら時間軸も選択と整合します。

<a id="prop-aqg4-local-existence"></a>

<!-- formal-statement-start -->
> **命題（計量に適合する局所四脚の存在）**
> 滑らかな四次元Lorentz多様体 $(M,g)$（符号 $(-,+,+,+)$）の任意の点 $p$ に対し、その近傍に非退化四脚場が存在し、

$$
g=\eta_{ab}e^a\otimes e^b
$$

> が成り立つ。向きと時間向きが指定されている場合、逆四脚をその両方に適合させられる。
<!-- formal-statement-end -->

### 証明の見取り図

一点で直交基底を選び、近傍へ滑らかに延ばします。時間軸を規格化した後、時間方向に直交する三本を通常の正定値の直交化で作ります。

<!-- proof-start -->
### 証明

点 $p$ で $g_p$ の符号に適合する直交基底 $b_0,b_1,b_2,b_3$ を取ります。指定があれば時間軸を未来向きにし、必要なら空間軸一本の符号を反転して正の向きにします。座標基底に関する $b_a$ の係数を定数のまま延ばし、滑らかなベクトル場 $B_a$ を作ります。係数行列は定数可逆なので近傍で基底です。$g(B_0,B_0)$ は $p$ で負であり連続なので、近傍を縮めて負のままにできます。

$$
q_0=\frac{B_0}{\sqrt{-g(B_0,B_0)}},\qquad
W_i=B_i+g(B_i,q_0)q_0\quad(i=1,2,3).
$$

$g(q_0,q_0)=-1$ なので $g(W_i,q_0)=g(B_i,q_0)-g(B_i,q_0)=0$。$W_i$ の線形結合が零なら $B_i$ の同じ線形結合が $B_0$ の倍数となり、$B_a$ の一次独立性から全係数は零です。[時間的ベクトルの直交補空間は正定値](../../../幾何系/LORG/LORG1/index.md#lem-lorg1-timelike-orthogonal) を各点の $q_0$ に適用します。その三次元正定値空間で

$$
q_1=\frac{W_1}{\sqrt{g(W_1,W_1)}},\quad
Z_2=W_2-g(W_2,q_1)q_1,\quad
q_2=\frac{Z_2}{\sqrt{g(Z_2,Z_2)}},
$$

$$
Z_3=W_3-g(W_3,q_1)q_1-g(W_3,q_2)q_2,\quad
q_3=\frac{Z_3}{\sqrt{g(Z_3,Z_3)}} .
$$

$W_i$ の一次独立性から $Z_2,Z_3$ は非零です。正定値性から各分母は正であり、各式は滑らかです。$q_1,q_2$ は規格化されているので、

$$
g(q_1,Z_2)=g(q_1,W_2)-g(W_2,q_1)=0.
$$

これから $g(q_1,q_2)=0$ も従います。$Z_3$ の内積ではこの直交性を使い、

$$
\begin{aligned}
g(q_1,Z_3)&=g(q_1,W_3)-g(W_3,q_1)=0,\\
g(q_2,Z_3)&=g(q_2,W_3)-g(W_3,q_2)=0
\end{aligned}
$$

となります。規格化後は各空間軸の二乗が1です。こうして $g(q_a,q_b)=\eta_{ab}$ を得ます。

四本の $q_a$ はLorentz直交規格化されているので一次独立です。実際、$\sum_a c^a q_a=0$ に $g(q_b,\cdot)$ を作用させれば $\eta_{ba}c^a=0$ となり、$\eta$ の可逆性から全係数が零です。

従って $q_a$ の係数行列は可逆です。その逆を $E$ として $e^a(q_b)=\delta^a_b$ となる1形式を作ります。逆行列の成分は余因子を非零の行列式で割ったものなので滑らかです。

任意の $v,w$ を

$$
v=e^a(v)q_a,\qquad w=e^b(w)q_b
$$

と展開すると

$$
g(v,w)=\eta_{ab}e^a(v)e^b(w).
$$

$p$ で選んだ向きと時間向きは連続な非退化枠のもとで近傍を縮めれば保存されます。例えば未来向き時間的基準場 $T$ に対して $g(q_0,T)<0$ が $p$ で成立し、連続性により近傍で同じ不等式が成立します（[時間的基準ベクトルによる向きの判定](../../../幾何系/LORG/LORG2/index.md#lem-lorg2-timelike-sign)）。
<!-- proof-end -->

この構成は近傍での存在です。全時空に一組の四脚を取れるとは限りません。接束の正規直交枠を局所的に選び、重なりで取り替えることが次節の役割です。

## 3. 計量を変えずに測定軸を変える

同じ計量に対して、時計・物差しの組の選択は一意ではありません。ここで点は動かさず、各点の内部成分だけを変えることにします。実4次正方行列 $\Lambda$ による成分の取り替え $u\mapsto\Lambda u$ が内積を保つとは、任意の内部ベクトル $u,v$ に対し

$$
(\Lambda u)^{\mathsf T}\eta(\Lambda v)
=u^{\mathsf T}(\Lambda^{\mathsf T}\eta\Lambda)v
=u^{\mathsf T}\eta v
$$

となることです。標準基底の全ての組を $u,v$ に代入すれば、これは次の行列条件と同値です。行列式を取ると $(\det\Lambda)^2=1$ なので逆行列も存在します。こうした行列の集合は積と逆元で閉じ、恒等行列を含む群です。内部空間の未来を第0成分が正の時間的方向と選ぶと、$\det\Lambda=1$ が向き、$\Lambda^0{}_0>0$ が時間向きを保つ条件になります（後でその根拠も確認します）。時間軸と空間軸を混ぜる変換の例をブーストと呼びます。

<a id="def-aqg4-local-lorentz"></a>

<!-- formal-statement-start -->
> **定義（局所Lorentz変換）**
> 四次元多様体の開集合 $U$ から実4次正方行列への滑らかな写像 $\Lambda$ が各点で

$$
\Lambda^{\mathsf T}\eta\Lambda=\eta,\qquad
\eta=\operatorname{diag}(-1,1,1,1)
$$

> を満たすとき、四脚の内部添字に作用する局所Lorentz変換という。その作用を $\widetilde e^a=\Lambda^a{}_b e^b$ とする。これらの行列の群を $O(1,3)$ と書く。さらに $\det\Lambda=1$ かつ $\Lambda^0{}_0>0$ の部分群を $SO^+(1,3)$ と書き、向きと時間向きを保つ場合に用いる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg4-local-lorentz -->
### 例：位置依存のブースト

座標 $(t,x,y,z)$ の第1空間座標 $x$ に依存する滑らかな実関数 $\chi(x)$ を取り、$C=\cosh\chi,\ S=\sinh\chi$ として時間・第1空間成分に

$$
B=\begin{pmatrix}C&S\\S&C\end{pmatrix},\qquad
\Lambda=\operatorname{diag}(B,I_2)
$$

を作用させます。指数関数で書くと $C=(e^\chi+e^{-\chi})/2$、$S=(e^\chi-e^{-\chi})/2$ です。従って

$$
C^2-S^2=(C+S)(C-S)=e^\chi e^{-\chi}=1.
$$

これを行列積に代入すると

$$
B^{\mathsf T}\begin{pmatrix}-1&0\\0&1\end{pmatrix}B
=\begin{pmatrix}-C^2+S^2&-CS+SC\\-SC+CS&-S^2+C^2\end{pmatrix}
=\begin{pmatrix}-1&0\\0&1\end{pmatrix}.
$$

**定義の確認**：残る二方向は恒等変換で、混合項は零です。$\det\Lambda=C^2-S^2=1$、$\Lambda^0{}_0=C>0$ なので $SO^+(1,3)$ の条件をすべて満たします。$\chi$ が滑らかなので行列の各成分も滑らかです。
<!-- definition-example-end -->

<a id="thm-aqg4-same-metric"></a>

<!-- formal-statement-start -->
> **定理（同じ計量を与える四脚の局所Lorentz同値性）**
> 同じ開集合 $U$ 上の非退化四脚場 $e,\widetilde e$ に対し、両者が同じ計量を与えることと、唯一の滑らかな局所Lorentz変換 $\Lambda$ によって

$$
\widetilde E=\Lambda E,\qquad
\widetilde F=F\Lambda^{-1}
$$

> と関係することは同値である。両方の逆四脚が同じ向きと時間向きに適合していれば $\Lambda$ は $SO^+(1,3)$ に値を取る。
<!-- formal-statement-end -->

### 証明の見取り図

$E$ は可逆なので候補は $\widetilde E E^{-1}$ に決まります。計量の一致式の左右から逆行列を掛けるとLorentz条件が出ます。

<!-- proof-start -->
### 証明

[四脚場による計量復元](#prop-aqg4-metric) により一致条件は $\widetilde E^{\mathsf T}\eta\widetilde E=E^{\mathsf T}\eta E$ です。$\Lambda=\widetilde E E^{-1}$ は滑らかです。座標を変更しても両行列の右に同じ可逆な座標変換行列が掛かるため、この積は変わらず $U$ 上で定まります。$E^{-\mathsf T}$ は $(E^{-1})^{\mathsf T}$ を意味し、

$$
\Lambda^{\mathsf T}\eta\Lambda
=E^{-\mathsf T}\widetilde E^{\mathsf T}\eta\widetilde E E^{-1}
=E^{-\mathsf T}E^{\mathsf T}\eta EE^{-1}=\eta .
$$

逆にこの条件から

$$
(\Lambda E)^{\mathsf T}\eta(\Lambda E)
=E^{\mathsf T}\Lambda^{\mathsf T}\eta\Lambda E
=E^{\mathsf T}\eta E.
$$

$\Lambda^{\mathsf T}\eta\Lambda=\eta$ の行列式を取ると $(\det\Lambda)^2=1$ なので可逆です。逆は $\Lambda^{-1}=\eta^{-1}\Lambda^{\mathsf T}\eta$、従って $\widetilde F=(\Lambda E)^{-1}=F\Lambda^{-1}$。一意性は $\widetilde E=\Lambda E$ の右に $E^{-1}$ を掛ければ従います。

向きが同じなら $\det\widetilde E/\det E>0$ なので $\det\Lambda=1$。

逆四脚の時間軸は $\widetilde e_0=e_a(\Lambda^{-1})^a{}_0$。両時間軸は時間的単位ベクトルです。[時間的基準ベクトルによる向きの判定](../../../幾何系/LORG/LORG2/index.md#lem-lorg2-timelike-sign)により両者が未来向きなら内積は負です。直交性と逆行列の式により

$$
0>g(e_0,\widetilde e_0)=-(\Lambda^{-1})^0{}_0=-\Lambda^0{}_0.
$$

従って $\Lambda^0{}_0>0$ を得ます。逆にこの二条件を満たせば逆四脚の向きは保たれ、$\widetilde e_0$ は時間的で $g(e_0,\widetilde e_0)<0$ なので未来向きです。
<!-- proof-end -->

群としての条件も確認できます。二つのLorentz行列 $L,K$ の積は $(LK)^{\mathsf T}\eta LK=K^{\mathsf T}\eta K=\eta$ で、逆行列も同じ条件を満たします。未来向き時間的な内部ベクトルの像は時間的であり、未来向き時間錐の連結性から、$L^0{}_0>0$ なら未来錐全体を未来錐へ移します。実際、第0標準基底の像は時間成分が $L^0{}_0>0$ です。また時間的ベクトルの時間成分は零になれないため、連続な像が時間的錐の反対側に移ることはありません。逆も未来錐を保つことは $(L^{-1})^0{}_0=L^0{}_0$ から分かります。従って向きと時間向きを保つものも積・逆元で閉じています。

上のブーストを第1節の余枠へ適用すると $\widetilde e^0=Cx\,dt+S\,dx,\ \widetilde e^1=Sx\,dt+C\,dx$ です。二乗を展開すれば交差項 $-2CSx\,dt\,dx+2SCx\,dt\,dx=0$、時間係数 $-x^2(C^2-S^2)=-x^2$、空間係数 $C^2-S^2=1$ で、同じ計量を得ます。

これに対して新座標を $x'^\nu$ とします。新座標から旧座標への座標変換の Jacobi 行列を $J$ とすれば、[微分の座標表示](../../../幾何系/GEO/GEO2/index.md#thm-geo2-differential-coordinate)により接ベクトルの成分は $v=Jv'$ と変換されます。[実数値関数の微分](../../../幾何系/GEO/GEO2/index.md#def-geo2-function-differential)を任意の接ベクトルに作用させると、余枠の成分について

$$
dx^\mu=\frac{\partial x^\mu}{\partial x'^\nu}dx'^\nu,\qquad
E'=EJ,\quad J^\mu{}_\nu=\frac{\partial x^\mu}{\partial x'^\nu}.
$$

座標変更は $E$ の右に可逆なJacobi行列 $J$ を掛けます。内部軸の変更と座標の変更は別の操作です。局所Lorentz変換では同じ点・同じ座標で $E$ の左から $\Lambda$ を掛けます。

## 4. 向き、体積、六つの自由度

正の座標で[微分形式の外積](../../../幾何系/GEO/GEO7/index.md#def-geo7-form-wedge)を展開すると

$$
e^0\wedge e^1\wedge e^2\wedge e^3
=(\det E)\,dx^0\wedge dx^1\wedge dx^2\wedge dx^3 .
$$

これは [1次形式の外積の行列式表示](../../../基礎科目/LA/LA3E/index.md#prop-la3e-wedge-determinant-formula)を4本の座標基底に適用した結果です。重複する座標1形式の外積が零となり、残る項が置換の符号を伴う行列式の展開になります。[四脚場による計量復元](#prop-aqg4-metric) から $\sqrt{|\det G|}=|\det E|$。正の座標で計量の体積形式は $\sqrt{|\det G|}\,dx^0\wedge dx^1\wedge dx^2\wedge dx^3$ です。正の向きの四脚なら外積は計量の体積形式と一致します。$\det\Lambda=-1$ の変換は計量を保っても外積の符号を反転します。時間軸と第1空間軸を同時に反転する $\operatorname{diag}(-1,-1,1,1)$ は行列式が正でも時間向きを反転するため、二つの条件は別々に必要です。

四脚の16成分と対称な計量の10成分の差を調べます。時空の点を固定し、実パラメータ $s$ で変わる行列の曲線を考えます。$I$ は4次恒等行列です。恒等変換からの微小な変化を

$$
\Lambda(s)=I+sA+o(s)
$$

と書きます。$o(s)$ は各成分を $s$ で割ると $s\to0$ で零に近づく剰余です。

$$
A=\Lambda'(0)=\left.\frac{d\Lambda}{ds}\right|_{s=0}
$$

は行列の各成分の $s$ による微分で、時空座標での偏微分ではありません。$s=0$ でLorentz条件を微分します。

<a id="prop-aqg4-infinitesimal"></a>

<!-- formal-statement-start -->
> **命題（微小Lorentz変換の六自由度）**
> $\eta=\operatorname{diag}(-1,1,1,1)$ とする。恒等行列を通る滑らかなLorentz変換の曲線の速度 $A$ は

$$
A^{\mathsf T}\eta+\eta A=0
$$

> を満たす。逆にこの条件を満たす任意の実4次正方行列 $A$ は、恒等行列を通る $SO^+(1,3)$ 内の曲線の速度となる。そのような $A$ の実ベクトル空間は六次元である。
<!-- formal-statement-end -->

### 証明の見取り図

条件を微分して一次式を得ます。$\eta A$ が反対称行列になるので独立成分は6個です。逆方向は行列指数関数で確認します。

<!-- proof-start -->
### 証明

$\Lambda(0)=I,\ \Lambda'(0)=A$ を積の微分に代入すると

$$
0=\frac{d}{ds}\bigg|_{s=0}\Lambda(s)^{\mathsf T}\eta\Lambda(s)
=A^{\mathsf T}\eta+\eta A.
$$

$\eta$ は対称かつ可逆なので $H=\eta A$ とおけば条件は $H^{\mathsf T}+H=0$ です。対角成分4個は零、対角より上の $4\cdot3/2=6$ 個は任意、下の成分はその負で決まります。従って六次元です。

逆に $A$ が条件を満たすとき、行列指数関数で曲線を構成します。$A^0=I$ として

$$
\Lambda(s)=\exp(sA)=\sum_{n\ge0}\frac{s^n A^n}{n!}
$$

と置きます。任意の $R>0$ について $|s|\le R$ では、[行列の作用素ノルム](../../../基礎科目/LA/LA6/index.md#def-la6-operator-norm)の積に関する劣乗法性により

$$
\left\|\frac{s^n A^n}{n!}\right\|
\le \frac{R^n\|A\|^n}{n!},\qquad
\left\|\frac{s^{n-1}A^n}{(n-1)!}\right\|
\le \frac{R^{n-1}\|A\|^n}{(n-1)!}\quad(n\ge1).
$$

両方の上界の数値級数が収束するため、元の級数と微分級数は一様収束し、成分ごとに項別微分できます。

$$
\frac{d\Lambda}{ds}
=\sum_{n\ge1}\frac{s^{n-1}A^n}{(n-1)!}
=A\sum_{m\ge0}\frac{s^mA^m}{m!}
=A\Lambda(s).
$$

$\Lambda(0)=I$ も級数の定数項から分かります。さらに $d\Lambda/ds=A\Lambda$ の右辺が微分可能なので、繰り返し微分して $d^m\Lambda/ds^m=A^m\Lambda$ が得られ、曲線は滑らかです。ゆえに

$$
\frac{d}{ds}(\Lambda^{\mathsf T}\eta\Lambda)
=\Lambda^{\mathsf T}(A^{\mathsf T}\eta+\eta A)\Lambda=0.
$$

初期値から積は常に $\eta$。行列式は連続で値が $\pm1$ に限られ、$s=0$ で1なので常に1です。また第0列の内積が $-1$ だから $(\Lambda^0{}_0)^2=1+\sum_{i=1}^3(\Lambda^i{}_0)^2\ge1$。連続性と初期値1から $\Lambda^0{}_0>0$ です。微分の初期値は $A$ なので逆方向も成立します。
<!-- proof-end -->

$H=\eta A$ では第0行だけ符号が反転します。従って $H^{\mathsf T}=-H$ から

$$
A^0{}_0=0,\qquad A^0{}_i=A^i{}_0,\qquad A^i{}_j=-A^j{}_i
\quad(i,j=1,2,3)
$$

となり、時間・空間混合成分と空間内の成分の独立成分はそれぞれ三個です。これは三方向のブーストと三方向の回転に対応します。16−6=10は点ごとの計量の成分数に一致しますが、重力の運動方程式を課した後の伝播自由度の数ではありません。

## 5. 近傍の貼り合わせと次講への問い

[枠束の主束構造](../../../幾何系/GBG/GBG2/index.md#thm-gbg2-frame-principal) では基底の取り替えが右作用でした。ここでは余枠 $E$ に対する左作用を用いているため、逆四脚 $F$ は右から $\Lambda^{-1}$ を掛けて変換します。向き・時間向き付き時空では適合する逆四脚の集合が $SO^+(1,3)$ の枠束を作ります。

局所存在は [計量に適合する局所四脚の存在](#prop-aqg4-local-existence) で示しました。同じ点の二つの適合枠を結ぶ群要素が一意であることは [局所Lorentz同値性](#thm-aqg4-same-metric) から従い、局所四脚を選べば枠はその群要素で滑らかに表示できます。

近傍 $U_i,U_j$ で同じ計量の余枠を取り、重なりの一点で共通の座標基底に対する行列を $E_i,E_j$ とします（異なる座標表示を直接比較する場合は先に座標変換する必要があります）。重なりで $E_j=\Lambda_{ji}E_i$ です。三重の重なりでは

$$
E_k=\Lambda_{kj}E_j=\Lambda_{kj}\Lambda_{ji}E_i.
$$

一方 $E_k=\Lambda_{ki}E_i$ なので、右から $E_i^{-1}$ を掛けて

$$
\Lambda_{ki}=\Lambda_{kj}\Lambda_{ji}
$$

を得ます。これは [局所sectionと同変自明化の対応](../../../幾何系/GBG/GBG3/index.md#thm-gbg3-section-trivialization) で扱う局所的な枠選択の具体例です。

内部ベクトルの成分 $V_i=E_iv$ は $V_j=\Lambda_{ji}V_i$ と変わりますが、$\eta(V_i,V_i)=g(v,v)$ は変わりません。

[結合束の局所成分の変換則](../../../幾何系/GBG/GBG4/index.md#thm-gbg4-component-transformation) では右作用の群元を $g_{ij}$ と書いています。ここでは逆四脚が $F_j=F_i\Lambda_{ji}^{-1}$ と変わるので、$g_{ij}=\Lambda_{ji}^{-1}$ です。標準表現では

$$
g_{ij}^{-1}V_i=\Lambda_{ji}V_i=V_j
$$

と対応します。

ところが $\Lambda$ が位置依存なら、各成分の [外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)を $d\Lambda^a{}_b=(\partial_\mu\Lambda^a{}_b)dx^\mu$ と書きます。$d$ は時空座標についての微分であり、前節の曲線のパラメータ $s$ による微分とは区別します。

[外微分の次数付きLeibniz則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)を次数0の関数と1形式に適用すると

$$
d\widetilde e^a
=\Lambda^a{}_b\,de^b+d\Lambda^a{}_b\wedge e^b.
$$

余分な第二項があるので $de$ だけでは内部成分と同じ変換をしません。次講ではこの余分な項を補償する接続を導入し、曲率・捩率を調べます。

## 6. 演習

<a id="ex-aqg4-a01"></a>

### 演習 AQG4-A1：対角四脚と逆計量

- Level: A

座標 $(t,x,y,z)$ の領域 $U=\{(t,x,y,z):x>0\}$ 上の $E=\operatorname{diag}(2,x,3,1)$ について、非退化性、逆四脚、計量と逆計量を求めよ。

<!-- solution-start -->
**詳細解答**

$\det E=6x>0$ で係数は滑らかなので [非退化四脚場](#def-aqg4-tetrad) の条件を満たす。$F=\operatorname{diag}(1/2,1/x,1/3,1)$ から逆四脚は $\partial_t/2,\partial_x/x,\partial_y/3,\partial_z$。[計量復元](#prop-aqg4-metric) により

$$
G=\operatorname{diag}(-4,x^2,9,1),\quad
G^{-1}=\operatorname{diag}(-1/4,x^{-2},1/9,1).
$$

各対角積は1なので確かに逆である。
<!-- solution-end -->

<a id="ex-aqg4-a02"></a>

### 演習 AQG4-A2：非退化条件が壊れるとき

- Level: A

$E=\operatorname{diag}(1,x,1,1)$ を $\mathbb R^4$ 全体に置く。どこで非退化でなくなるか。そこで双線形形式 $G=E^{\mathsf T}\eta E$ の核を求めよ。

<!-- solution-start -->
**詳細解答**

[非退化四脚場](#def-aqg4-tetrad)の条件は $\det E=x$ が非零であることなので、$x=0$ でのみ非退化条件を失う。$G=E^{\mathsf T}\eta E=\operatorname{diag}(-1,x^2,1,1)$。$x=0$ で $Gv=(-v^0,0,v^2,v^3)^{\mathsf T}$ が零となる条件は $v^0=v^2=v^3=0$。従って核は $\mathbb R\partial_x$ であり、逆計量は存在しない。
<!-- solution-end -->

<a id="ex-aqg4-a03"></a>

### 演習 AQG4-A3：向きと時間向き

- Level: A

$D_1=\operatorname{diag}(1,-1,1,1)$、$D_2=\operatorname{diag}(-1,-1,1,1)$ はLorentz変換か。向きと時間向きの保存を判定せよ。

<!-- solution-start -->
**詳細解答**

対角成分はすべて $\pm1$ なので $D_i^{\mathsf T}\eta D_i=\eta$。一定行列だから滑らかであり、両者とも [局所Lorentz変換](#def-aqg4-local-lorentz) である。

- $D_1$ は行列式 $-1$、時間成分 $+1$ なので向きのみ反転する。
- $D_2$ は行列式 $+1$、時間成分 $-1$ なので時間向きのみ反転する。

どちらも $SO^+(1,3)$ に属さない。
<!-- solution-end -->

<a id="ex-aqg4-a04"></a>

### 演習 AQG4-A4：体積係数

- Level: A

$E=\operatorname{diag}(2,-3,1,4)$ の計量体積係数と余枠の外積係数を求め、異なる理由を説明せよ。

<!-- solution-start -->
**詳細解答**

$\det E=2(-3)1(4)=-24$。[計量復元](#prop-aqg4-metric) より $\det G=-576$ なので計量体積係数は $\sqrt{576}=24$。一方、[1次形式の外積の行列式表示](../../../基礎科目/LA/LA3E/index.md#prop-la3e-wedge-determinant-formula)より

$$
e^0\wedge e^1\wedge e^2\wedge e^3
=-24\,dt\wedge dx\wedge dy\wedge dz.
$$正の座標向きに対して余枠の向きが反転しているため符号が異なる。
<!-- solution-end -->

<a id="ex-aqg4-b01"></a>

### 演習 AQG4-B1：非対角四脚

- Level: B

定数 $k\in\mathbb R$ に対し $e^0=dt+k\,dx,\ e^1=dx,\ e^2=dy,\ e^3=dz$ とする。計量、逆四脚、逆計量を求めよ。$k=1$ でも四脚は非退化か。

<!-- solution-start -->
**詳細解答**

時間・第1空間ブロックは

$$
E_2=\begin{pmatrix}1&k\\0&1\end{pmatrix},\quad
F_2=\begin{pmatrix}1&-k\\0&1\end{pmatrix}.
$$

残りの二方向は恒等行列である。行列式は1なので任意の $k$ で非退化、逆四脚は $\partial_t,\partial_x-k\partial_t,\partial_y,\partial_z$。[計量復元](#prop-aqg4-metric) をブロックに適用すると

$$
G_2=\begin{pmatrix}-1&-k\\-k&1-k^2\end{pmatrix},\quad
G_2^{-1}=F_2\begin{pmatrix}-1&0\\0&1\end{pmatrix}F_2^{\mathsf T}
=\begin{pmatrix}k^2-1&-k\\-k&1\end{pmatrix}.
$$

逆行列の確認として積を計算すると

$$
G_2G_2^{-1}
=\begin{pmatrix}
1-k^2+k^2 & k-k\\
-k(k^2-1)-k(1-k^2) & k^2+1-k^2
\end{pmatrix}=I_2.
$$$k=1$ では $g_{11}=0$ だが $\det G_2=-1$ なので退化しない。単一の対角成分の零と行列の退化は異なる。
<!-- solution-end -->

<a id="ex-aqg4-b02"></a>

### 演習 AQG4-B2：微小変換の分類

- Level: B

実数 $a$、3次元実列ベクトル $b,c$、実3次正方行列 $D$ を用いて $A=\begin{pmatrix}a&b^{\mathsf T}\\c&D\end{pmatrix}$ と書く。微小Lorentz条件から $a,b,c,D$ の条件を導け。ここで $c$ は光速ではなく列ベクトルの名前である。

<!-- solution-start -->
**詳細解答**

[微小Lorentz変換](#prop-aqg4-infinitesimal) の条件を代入する。

$$
A^{\mathsf T}\eta+\eta A
=\begin{pmatrix}-2a&c^{\mathsf T}-b^{\mathsf T}\\c-b&D^{\mathsf T}+D\end{pmatrix}.
$$

従って $a=0,\ c=b,\ D^{\mathsf T}=-D$。$b$ は三成分任意、$D$ の対角は零で上三角の3成分を自由に選べる。合計6個である。時間・空間成分の条件は同符号であり、通常のEuclid反対称行列と異なる。
<!-- solution-end -->

<a id="ex-aqg4-b03"></a>

### 演習 AQG4-B3：重なりでの成分

- Level: B

三つの局所余枠が $E_j=\Lambda_{ji}E_i,\ E_k=\Lambda_{kj}E_j$ を満たす。$E_k$ と $E_i$ の変換を求め、逆四脚とベクトルの内部成分の変換を導け。

<!-- solution-start -->
**詳細解答**

代入すると $E_k=\Lambda_{kj}\Lambda_{ji}E_i$。$E_i$ は可逆なので [局所Lorentz同値性](#thm-aqg4-same-metric) の一意性より

$$
\Lambda_{ki}=\Lambda_{kj}\Lambda_{ji}.
$$

逆行列を取ると $F_k=F_i\Lambda_{ji}^{-1}\Lambda_{kj}^{-1}$ であり、順序が反転する。

座標成分 $v$ は固定して内部成分を $V_i=E_iv$ と書くと $V_k=\Lambda_{ki}V_i$。従って

$$
F_kV_k=F_i\Lambda_{ki}^{-1}\Lambda_{ki}V_i=F_iV_i=v.
$$

内部成分を変えても元のベクトルは同じである。
<!-- solution-end -->

<a id="ex-aqg4-b04"></a>

### 演習 AQG4-B4：計量から四脚を構成する

- Level: B

$U=\mathbb R^4$ 上で $g=-dt^2+2\,dt\,dx+3\,dx^2+dy^2+dz^2$ とする。$\partial_t$ を未来向きとして、$\partial_x$ から時間軸に直交する単位空間軸を構成し、四脚を復元せよ。交差項の係数2は $g_{01}=g_{10}=1$ を表す。

<!-- solution-start -->
**詳細解答**

$q_0=\partial_t$ は $g(q_0,q_0)=-1$ で規格化されている。[局所四脚の存在](#prop-aqg4-local-existence) の構成に従い、

$$
W_1=\partial_x+g(\partial_x,q_0)q_0
=\partial_x+\partial_t .
$$

$g(W_1,q_0)=1-1=0$、$g(W_1,W_1)=3+2-1=4$ なので $q_1=W_1/2$。$q_2=\partial_y,q_3=\partial_z$ は互いに直交し時間・第1空間軸とも直交する単位ベクトルである。逆四脚の時間・空間ブロックは

$$
F_2=\begin{pmatrix}1&1/2\\0&1/2\end{pmatrix},\qquad
E_2=F_2^{-1}=\begin{pmatrix}1&-1\\0&2\end{pmatrix}.
$$

従って $e^0=dt-dx,\ e^1=2dx,\ e^2=dy,\ e^3=dz$。係数は滑らかで $\det E=2$ だから非退化である。計量を復元すると

$$
-(dt-dx)^2+4dx^2+dy^2+dz^2
=-dt^2+2\,dt\,dx+3dx^2+dy^2+dz^2.
$$

元の計量に一致する。逆四脚の時間軸は指定した未来向きであり、正の座標向きに対して $\det F=1/2>0$ である。
<!-- solution-end -->

<a id="ex-aqg4-c01"></a>

### 演習 AQG4-C1：位置依存ブーストと外微分

- Level: C

Minkowski余枠 $(dt,dx,dy,dz)$ に $\chi(x)=kx$（$k\in\mathbb R\setminus\{0\}$ は定数）の第1空間方向ブーストを施す。

1. 計量が不変であることを示せ。
2. 逆四脚の時間・第1空間軸を求めよ。
3. $d\widetilde e^0,d\widetilde e^1$ を求めよ。
4. $de^a=0$ が局所Lorentz変換で保存される条件ではないことを説明せよ。

<!-- solution-start -->
**詳細解答**

$C=\cosh(kx),S=\sinh(kx)$ とすると $\widetilde e^0=Cdt+Sdx,\ \widetilde e^1=Sdt+Cdx$。滑らかで $C^2-S^2=1$、第3節の [局所Lorentz変換](#def-aqg4-local-lorentz) の条件を満たす。

(1) 時間・空間ブロックの二乗を展開する。$dt^2$ の係数は $-C^2+S^2=-1$、交差項は $-2CS+2SC=0$、$dx^2$ の係数は $-S^2+C^2=1$。残り二方向は変更していないので計量はMinkowski計量のままである。

(2) $B^{-1}=\begin{pmatrix}C&-S\\-S&C\end{pmatrix}$。初期の逆四脚は座標基底だから [局所Lorentz同値性](#thm-aqg4-same-metric) の逆四脚変換より

$$
\widetilde e_0=C\partial_t-S\partial_x,\qquad
\widetilde e_1=-S\partial_t+C\partial_x.
$$

例えば $\widetilde e^0(\widetilde e_0)=C^2-S^2=1$、$\widetilde e^1(\widetilde e_0)=SC-CS=0$。他の二軸は不変である。

(3) [外微分の次数付きLeibniz則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)を使う。$C,S$ は $x$ だけに依存するので、連鎖律から

$$
dC=\frac{d}{dx}\cosh(kx)\,dx=kS\,dx,\qquad
dS=\frac{d}{dx}\sinh(kx)\,dx=kC\,dx.
$$

[外微分の二乗は0](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero)により $d(dt)=d(dx)=0$ である。外積の交代性から $dx\wedge dx=0$ となるので、積の微分を各項に適用すると

$$
\begin{aligned}
d(Cdt+Sdx)&=dC\wedge dt+dS\wedge dx\\
&=kS\,dx\wedge dt+kC\,dx\wedge dx,\\
d(Sdt+Cdx)&=dS\wedge dt+dC\wedge dx\\
&=kC\,dx\wedge dt+kS\,dx\wedge dx
\end{aligned}
$$

を得る。従って

$$
d\widetilde e^0=kS\,dx\wedge dt,\qquad
d\widetilde e^1=kC\,dx\wedge dt.
$$

(4) $C>0$ かつ $k\ne0$ なので $d\widetilde e^1$ は全域で非零（$dx\wedge dt$ を $(\partial_x,\partial_t)$ に代入すると1）。

元の $de^a$ はすべて零だったにもかかわらず、位置依存の変換が $d\Lambda\wedge e$ を生んだためである。従って $de=0$ を局所Lorentz不変な無捩率条件とみなすことはできない。接続を加えてこの項を補償する必要がある。
<!-- solution-end -->

## 7. 到達点

四脚は計量を内部Minkowski内積から復元する滑らかな線形同型であり、同じ計量を表す選択は局所Lorentz変換だけ異なります。逆四脚、向き、時間向き、体積係数を区別して扱い、位置依存の軸変更で外微分に追加項が現れることを確認しました。次講はこの項を補償するスピン接続・曲率・捩率です。
