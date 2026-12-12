# AQG8 Plebański作用と単純性制約

<!-- definition-example-audit: strict -->

[四次元Lorentz型BF作用](../AQG7/index.md#def-aqg7-bf-action)では、接続とは独立な2形式を動かすと曲率零が強制されました。重力では曲率を許しながら、2形式から計量を復元したいのです。そこで六つの2形式の外積に条件を課し、四脚から作れる組を選びます。ただし外積の条件だけでは重力以外の組も残ります。今回はその全てを非退化の場合に分類し、独立変分と四脚変分がどのように対応するかを調べます。

## 1. 六つの2形式の外積を表にする

四次元の正向き座標領域 $U$ を取り、内部計量は $\eta=\operatorname{diag}(-1,1,1,1)$ とします。

座標を $(t,x,y,z)$ とし、内部添字 $a,b,c,d$ は0から3を走ります。$\eta^{ab}$ は逆計量の成分です。縮約する内部添字は全範囲の和を表します（添字対の番号による和とは区別します）。

[四次元Lorentz型BF作用](../AQG7/index.md#def-aqg7-bf-action)と同じLorentz Lie代数値1形式 $A$ と2形式 $B$ を使います。各座標形式の行列係数 $X$ が $X^T\eta+\eta X=0$ を満たすという意味で、$T$ は転置です。左から $\eta$ を掛けた行列 $\eta X$ が反対称になることと同値です。

曲率は[曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula)で $F=dA+A\wedge A$ とし、$F^{ab}=F^a{}_c\eta^{cb}$ と書きます。

$B_{ab}=\eta_{ac}B^c{}_b=-B_{ba}$ は実2形式です。

添字対の順番を $(01,02,03,23,31,12)$ と固定し、その番号を $I=1,\ldots,6$ とします。例えば $B_5=B_{31}$ であって $B_{13}$ ではありません。$F^I$ も同じ順番で上付き添字の曲率成分を表します。前講の内積規約では $\langle B\wedge F\rangle=\sum_I B_I\wedge F^I$ です。

正の座標体積形式を $\Omega=dt\wedge dx\wedge dy\wedge dz$ とします。一点の余接空間はその点のベクトルに作用する1形式の空間です。[外冪の標準基底と次元](../../../基礎科目/LA/LA3E/index.md#thm-la3e-exterior-basis-dimension)により、四次元では2形式の空間は6次元、4形式の空間は1次元です。従って各外積は $\Omega$ の実数倍として一意に表せます。[微分形式の外積の基本則](../../../幾何系/GEO/GEO7/index.md#prop-geo7-wedge-laws)の交換符号 $(-1)^{2\cdot2}=1$ により、その係数行列は対称になります。

$$
B_I\wedge B_J=M_{IJ}\Omega,\qquad
H=\begin{pmatrix}0&I_3\\I_3&0\end{pmatrix}.
$$

$I_n$ は $n$ 次単位行列です。$H$ は内部計量ではなく、互いに補集合である添字対を記録する6次行列です。相補対とは四つの内部添字を重複なく二組に分けた対です。

実際、[非退化四脚](../AQG4/index.md#def-aqg4-tetrad)は各点の余接空間の基底です。標準四脚 $e=(dt,dx,dy,dz)$ で $B_{ab}=e^a\wedge e^b$ と置くと、$B_{01}\wedge B_{23}=\Omega$、$B_{02}\wedge B_{31}=\Omega$、$B_{03}\wedge B_{12}=\Omega$ となります。

逆順の三組も2形式同士の交換なので同じ値です。それ以外の組（対角成分を含む）は添字が重複するため零です。

任意の[非退化四脚](../AQG4/index.md#def-aqg4-tetrad)でも同じ表が成り立ちます。各点で四本の1形式が基底なので、座標1形式を四脚に置き換えると右辺は $e^0\wedge e^1\wedge e^2\wedge e^3$ となります。

ここで $W$ を三つの相補対の外積の平均とします。逆順の項も同じ値なので、次のように書けます。

$$
W=\frac16\sum_{I,J}H_{IJ} B_I\wedge B_J
=\frac13(B_1\wedge B_4+B_2\wedge B_5+B_3\wedge B_6).
$$

四脚から得た外積表と同じ形を要求する条件を単純性制約と呼びます。$W=w_\Omega\Omega$ と書くと、4形式の係数の一意性により制約は $M=w_\Omega H$ と同値であり、非退化条件は $w_\Omega\ne0$ です。これは個々の2形式の非退化性ではなく、六つの外積全体に対する条件です。

<a id="def-aqg8-simplicity"></a>

<!-- formal-statement-start -->
> **定義（四次元BF場の単純性制約）**
> 四次元実余接空間上の六つの実2形式を $(01,02,03,23,31,12)$ の順に $B_I$ とする。相補対行列と平均4形式を

$$
H=\begin{pmatrix}0&I_3\\I_3&0\end{pmatrix},\qquad W=\frac16\sum_{I,J}H_{IJ}B_I\wedge B_J
$$

> とする。単純性制約は

$$
B_I\wedge B_J=H_{IJ}W\qquad(1\le I,J\le6)
$$

> である。さらに $W\ne0$ なら非退化、$W=0$ なら退化とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg8-simplicity -->
### 例：相補対の規格化を確かめる

$B_{ab}=2e^a\wedge e^b$、$e=(dt,dx,dy,dz)$ とします。

**定義の確認**：各 $B_I$ は2形式で、添字を逆にすると負符号になります。

異なる相補対 $(01,23),(02,31),(03,12)$ の外積はすべて $4\Omega$ です。

逆順も2形式同士の交換なので正です。

残る組は同一1形式を二度含むため零。

従って $M=4H$、$W=4\Omega\ne0$ で全制約を満たします。

一方 $B_{01}=dt\wedge dx$ のみ非零としても、全外積が零なので制約は満たしますが退化しています。六つの2形式が四脚由来の非退化な組であるとは結論できません。
<!-- definition-example-end -->

対称な6次行列の独立成分は21個です。そのうち $H$ に比例する1成分を残す条件なので20個の代数的条件になります。ただし退化点では条件の微分の階数も落ち得ます。独立な変分制約の数は後で確かめます。

## 2. 非退化解はどんな形か

相補対を交換する操作を $J$ と書きます。ここでは $\epsilon_{cdab}$ は添字が重複すれば0、$(0,1,2,3)$ の順列ならその符号を返す完全交代記号です。

$$
(JB)_{ab}=\frac12\epsilon_{cdab}B_{cd},
\qquad \epsilon_{0123}=1.
$$

右辺は全ての $c,d$ についての和で、ここでは交代記号を内部計量で上げていません。

六成分表示では $J=H$、従って $J^2=1$ です。

ここでの $J$ は内部計量による添字の上げ下げを含まない成分の置換です。例えば $(JB)_{01}=(B_{23}-B_{32})/2=B_{23}$、$(JB)_{23}=B_{01}$ となります。

下付き $B$ で書いた前講の重力の組を再現するためこの記法を使います。

単純性制約が非退化なら六つの2形式は基底になります。実際、$\sum_I c_I B_I=0$ を各 $B_J$ と外積すると $\sum_I c_I H_{IJ}W=0$ となります。$W\ne0$ と $H^2=I_6$ から $c=0$ です。2形式の空間は6次元なので基底です。

<a id="thm-aqg8-sectors"></a>

<!-- formal-statement-start -->
> **定理（非退化単純性制約の四脚セクター）**
> 四次元実ベクトル空間の双対空間（各点では余接空間）において、六つの実2形式 $B_{ab}=-B_{ba}$ が[四次元BF場の単純性制約](#def-aqg8-simplicity)を満たし $W\ne0$ とする。このとき余接空間の基底 $f^0,f^1,f^2,f^3$ と符号 $\sigma\in\{1,-1\}$ が存在し、次のいずれかである。

$$
B_{ab}=\sigma f^a\wedge f^b,\qquad
B_{ab}=\frac{\sigma}{2}\epsilon_{cdab}f^c\wedge f^d .
$$

> 逆にどちらの形も制約を満たし、$W=f^0\wedge f^1\wedge f^2\wedge f^3\ne0$ となる。
<!-- formal-statement-end -->

見取り図：最初の三つの2形式はそれぞれ二つの1形式の外積になり、互いの外積も零です。この三組が共通の1形式を持つ場合と、三次元部分空間の中に全て収まる場合とに分かれます。後者では相補対を交換して前者へ帰着できます。残る三つは外積の表によって決まり、基底の取り直しで余分な項を吸収できます。

<!-- proof-start -->
### 証明

一点で余接空間を $V$ と書きます。まず非零2形式 $\alpha$ で $\alpha\wedge\alpha=0$ なら二つの独立な1形式の外積です。これを確認するため、ある基底 $u,v,w,z$ に関して $u\wedge v$ の係数 $a$ が非零になるよう順序を選びます。残りを

$$
\alpha=a u\wedge v+u\wedge p+v\wedge q+b w\wedge z
$$

と書きます。$p,q$ は $w,z$ の線形結合です。$u'=u-q/a,\ v'=v+p/a$ とすれば

$$
a u'\wedge v'=a u\wedge v+u\wedge p+v\wedge q-q\wedge p/a .
$$

$q\wedge p$ は $w\wedge z$ の実数倍なので、その係数を $r$ と置けば $b'=b+r/a$ です。従って

$$
\alpha=a u'\wedge v'+b' w\wedge z.
$$

元の基底は $u=u'+q/a,\ v=v'-p/a$ で復元でき、四つの1形式は基底のままです。各加数の二乗は零で、交差項は同符号なので

$$
\alpha\wedge\alpha=2ab' u'\wedge v'\wedge w\wedge z.
$$

$a\ne0$ かつ基底の外積は非零だから $b'=0$ となります。逆も同一因子の重複から成立します。

$i,j,k$ は1から3を走るものとし、$\delta_{ij}$ は $i=j$ なら1、それ以外なら0とします。$P_i=B_{0i}$、$(C_1,C_2,C_3)=(B_{23},B_{31},B_{12})$ とします。[単純性制約](#def-aqg8-simplicity)により

$$
P_i\wedge P_j=C_i\wedge C_j=0,\qquad
P_i\wedge C_j=\delta_{ij}W .
$$

$P_i$ は独立かつ非零なので、上の計算からそれぞれ独立な二つの1形式の外積です。

その二つが張る平面を $L_i\subset V$ とします。

[1次形式の外積の行列式表示](../../../基礎科目/LA/LA3E/index.md#prop-la3e-wedge-determinant-formula)により、四つの1形式の外積が零であることは、基底に関する係数行列の行列式が零であることと同値です。従って $P_i\wedge P_j=0$ は四つの因子が線形従属、すなわち二平面の共通部分が非零ということです。

二平面が一致すればその外積は比例し $P_i,P_j$ の独立性に反するので、異なる二平面は1次元で交わります。

$L_1=\operatorname{span}(a,b),\ L_2=\operatorname{span}(a,c)$ と書けば $a,b,c$ は独立です。

$L_3$ が $a$ を含むなら三平面は共通直線を持ちます。

含まないなら $L_3\cap L_1$ と $L_3\cap L_2$ は異なる直線であり、それらが $L_3$ を張ります。

両直線は $\operatorname{span}(a,b,c)$ に含まれるため、三平面は同じ三次元空間に含まれます。

後者の場合、独立な三つの $P_i$ はその三次元空間 $L$ の2形式全体 $\bigwedge^2 L$ を張ります。

$C_i$ にも同じ二平面の議論を適用できます。共通直線を持つ三平面が同じ三次元空間にも収まると、その三つの2形式は共通因子を持つ2次元以下の空間に属し、独立性に反します。従って二つの場合は排他的です。

もし $C_i$ が三次元空間 $N$ に収まる場合なら、$\dim(L\cap N)\ge2$ なので共通部分から独立な二つの1形式 $u,v$ を選べます。

すると非零の $u\wedge v$ は $P_i$ の張る空間と $C_i$ の張る空間の双方に属し、六つの基底の独立性に矛盾します。

よってこの場合の $C_i$ は共通直線を持ちます。逆に $P_i,C_i$ の両方が共通直線を持つこともできません。共通因子をそれぞれ $p,c$ とすると、各三形式組の張る空間は $p\wedge V,c\wedge V$（いずれも3次元）です。$p,c$ が独立なら非零の $p\wedge c$ が両方に属し、比例するなら両空間が一致します。いずれも六つの基底の独立性に反します。

$P,C$ を入れ替えても上の外積条件は保存されるので、以下は $P_i$ が共通直線を持つ場合だけを証明すればよいのです。

共通直線の非零元を $u^0$ とし、$P_i=u^0\wedge u^i$ となるように $u^i$ を選びます。$P_i$ の独立性により $u^i$ の $u^0$ を法とする剰余類は独立です。従って四つの $u^a$ は基底です。$\Omega_u=u^0\wedge u^1\wedge u^2\wedge u^3$ とし、$W=w\Omega_u$ と書くと $w\ne0$ です。

$$
Q_1=u^2\wedge u^3,\quad Q_2=u^3\wedge u^1,\quad Q_3=u^1\wedge u^2 .
$$

$P_i\wedge Q_j=\delta_{ij}\Omega_u$ なので、2形式の基底 $(P_i,Q_i)$ における $C_j$ の $Q_i$ 成分は $w\delta_{ij}$ です。従ってある実行列 $K$ について

$$
C_j=w Q_j+\sum_i K_{ij}P_i .
$$

$C_j\wedge C_k=w(K_{jk}+K_{kj})\Omega_u=0$ より $K^T=-K$。そこで $u^i$ を $\widetilde u^i=u^i+t_i u^0$ に取り直します。$P_i$ は変わらず、相補形式の変化は

$$
\begin{aligned}
\widetilde Q_1-Q_1&=t_2P_3-t_3P_2,\\
\widetilde Q_2-Q_2&=t_3P_1-t_1P_3,\\
\widetilde Q_3-Q_3&=t_1P_2-t_2P_1.
\end{aligned}
$$

第 $j$ 列を $w(\widetilde Q_j-Q_j)$ の $P_i$ に関する係数とすると、この行列は

$$
w\begin{pmatrix}0&t_3&-t_2\\-t_3&0&t_1\\t_2&-t_1&0\end{pmatrix}.
$$

これを $K$ に一致させるには、独立な三成分を比較して $t_1=-K_{32}/w$、$t_2=K_{31}/w$、$t_3=K_{12}/w$ と選びます。$w\ne0$ なので可能であり、反対称性から残りの成分も一致します。従って $C_j=w\widetilde Q_j$ です。

$\sigma=\operatorname{sgn}w$、$s=|w|^{-1/2}$ と置き、$f^0=su^0,\ f^i=\sigma\widetilde u^i/s$ を取ります。

$$
\sigma f^0\wedge f^i=P_i,\qquad
\sigma f^j\wedge f^k=w\widetilde u^j\wedge\widetilde u^k
$$

となり（後者は $(j,k)=(2,3),(3,1),(1,2)$）、所望の第一の形を得ます。$P,C$ を交換して証明した場合は元に戻すと第二の形です。逆向きは四脚の外積の表が $H$ に体積形式を掛けたものであることと、$H^3=H$、$\sigma^2=1$ により成立します。
<!-- proof-end -->

この分類で、第一の形を通常の外積セクター、第二の形を相補外積セクターと区別します。例えば標準四脚では $P_i$ が全て $dt$ を含むのが第一、全て空間方向だけからなるのが第二です。$B$ 全体を負にした場合も同じ制約を満たします。従って条件だけでは重力作用の符号やセクターは選べません。

なお証明は各点の代数的分類です。

滑らかな非退化場の場合にも局所的に滑らかな基底を選べます。

共通直線を持つ側では、平面を[微分形式の内部積](../../../幾何系/GEO/GEO7/index.md#def-geo7-interior-product)の像として取り出せます。独立な1形式 $u,v$ について、接ベクトル $X$ を第1引数に入れると

$$
\iota_X(u\wedge v)=u(X)v-v(X)u.
$$

$u,v$ が独立なので $u(X),v(X)$ の二つの値を任意に指定でき、像はちょうど $\operatorname{span}(u,v)$ です。この線形写像は各点で階数2であり、非零な2次小行列式に対応する独立な二列を近傍で選べば平面の滑らかな基底になります。

二平面の交わりの階数は1で一定であり、非零な小行列式を選んで連立方程式を解けばその共通直線の滑らかな非零元を近傍で選べます。

その後 $u^0\wedge u^i=P_i$ は一定階数3の線形方程式で、同じく非零小行列式によって滑らかに解けます。

共通直線を持つ側は局所で変わりません。実際、$P_i$ の各平面に1形式 $v$ が属する条件は $v\wedge P_i=0$ です。独立な二因子の外積に第三の因子を掛けると零になるのは、第三の因子がその平面に含まれる場合に限るためです。

$$
v\longmapsto(v\wedge P_1,v\wedge P_2,v\wedge P_3)
$$

という線形写像の階数が3以下であること（全ての4次小行列式が零）が、共通非零元が存在する条件です。係数は滑らかなのでこれは閉条件です。$C$ 側にも同じ判定があり、二条件は非退化制約解上で排他的かつ全体を覆うので、双方が相対的に開でもあります。

以後の $w,K,t_i,s$ は滑らかに計算でき、$w$ の符号も近傍で一定です。

大域四脚の存在はこの局所議論からは従いません。

## 3. 作用の中に条件を入れる

代数的条件を独立な場の変分から取り出すため、対称6次実行列 $\phi$ を新しい0形式（係数関数）として導入します。対称行列は $\phi_{IJ}=\phi_{JI}$ を満たす行列で、対角6成分と上三角15成分を独立に選べます。

行列の成分内積を $(X,Y)=\sum_{I,J}X_{IJ}Y_{IJ}$ と書きます。これは実行列の成分を並べた通常の内積であり、BF作用で用いた内部Lorentz双線形形式とは別物です。$H$ に直交するという条件は $(\phi,H)=0$ のことです。

$\sum_{I,J}\phi_{IJ}H_{IJ}=0$ と制限すると自由成分は20個です。

$\phi$ の変分で外積の表の $H$ に直交する部分だけを検出することができます。このように変分で条件を課す独立な係数を乗数と呼びます。

[四脚のPalatini作用](../AQG6/index.md#def-aqg6-palatini-action)と同様に、光速を1とする単位で Newton の重力定数 $G_N>0$ から $\kappa=8\pi G_N$ を定め、宇宙定数 $\Lambda$ とともに固定します。

<a id="def-aqg8-plebanski-action"></a>

<!-- formal-statement-start -->
> **定義（Lorentz型Plebański作用）**
> 向き付き四次元有界座標領域 $U$ は区分的に滑らかな境界を持つとする。閉包近傍で滑らかなLorentz Lie代数値1形式 $A$、同2形式 $B$、対称実6次行列値関数 $\phi$ を独立に取る。$\sum_{I,J}\phi_{IJ}H_{IJ}=0$ とし、$\kappa=8\pi G_N>0$、$\Lambda\in\mathbb R$ は固定する。作用を

$$
S[A,B,\phi]=\int_U\left(
\sum_I B_I\wedge F^I
-\frac12\sum_{I,J}\phi_{IJ} B_I\wedge B_J
-\Lambda\kappa W\right)
$$

> とする。$F=dA+A\wedge A$、$W=\frac16\sum_{I,J}H_{IJ} B_I\wedge B_J$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg8-plebanski-action -->
### 例：平坦四脚を代入する

正向きの単位座標箱 $U=(0,1)^4$ を取ります。これは有界で境界は区分的に滑らかです。$e=(dt,dx,dy,dz)$ とし、$(e\wedge e)_{ab}=e^a\wedge e^b$ という成分記法を使って

$$
A=0,\qquad B=\kappa^{-1}J(e\wedge e),\qquad
\phi=\operatorname{diag}(1,0,0,0,0,0)
$$

を独立場の一例として選びます。

**定義の確認**：$B$ の下付き成分は反対称です。混合添字の行列を $X=(B^a{}_b)$、下付きの行列を $Y=(B_{ab})=\eta X$ と書くと、座標2形式の各係数について

$$
X^T\eta+\eta X=Y^T+Y=0.
$$

従って $B$ はLorentz Lie代数値2形式です。

$A=0$ も同じLie代数に属し、各場は定数係数で滑らかです。

$\phi$ は対称で $H$ の対角が全て零だから $\sum\phi_{IJ}H_{IJ}=0$。

従って独立場として許容されます。

$J$ は相補対交換なので第1節の表から $W=\Omega/\kappa^2$、$F=0$、$\sum\phi_{IJ}B_I\wedge B_J=0$。積分値は $-\Lambda/\kappa$ です。許容場であることと停留点であることは別です。
<!-- definition-example-end -->

## 4. 独立変分と制約面

$D_A$（参照先の $d_A$ と同じ演算）は[局所共変外微分](../../../幾何系/GBG/GBG11/index.md#def-gbg11-local-covariant-exterior)です。Lie代数値 $k$ 形式 $K$ に対して

$$
D_AK=dK+A\wedge K-(-1)^kK\wedge A.
$$

外微分 $d$ は時空座標に作用します。一方 $\delta$ は固定した時空点で、実変分パラメータ $\varepsilon$ に沿って場を変えたときの $\varepsilon=0$ での微分です。

$$
(A_\varepsilon,B_\varepsilon,\phi_\varepsilon)
=(A+\varepsilon a,B+\varepsilon b,\phi+\varepsilon\psi).
$$

従って $a=\delta A$ は1形式、$b=\delta B$ は2形式、$\psi=\delta\phi$ は行列値0形式です。まず内部にコンパクト台を持つ（境界の近くでは零となる）任意の滑らかな変分を許します。

$\psi$ は対称で $H$ に直交するという線形条件だけを満たします。

<a id="prop-aqg8-variation"></a>

<!-- formal-statement-start -->
> **命題（Plebański作用の独立変分方程式）**
> [Lorentz型Plebański作用](#def-aqg8-plebanski-action)の許容場について、全ての内部コンパクト台変分に対する停留条件は次の三条件と同値である。

$$
D_AB=0,\qquad
F^I=\sum_J(\phi_{IJ}+\Lambda\kappa H_{IJ}/3) B_J ,
$$

$$
B_I\wedge B_J=H_{IJ}W .
$$

> 境界まで動かす場合に残る一階変分の境界項は $\int_{\partial U}\langle B\wedge a\rangle$ である。
<!-- formal-statement-end -->

見取り図：接続の変分は前講と同じです。$B$ の変分には二次項が加わるため、曲率はもはや零である必要がありません。$\phi$ の変分で外積の表の余分な20成分を取り除きます。

<!-- proof-start -->
### 証明

[BF作用の独立変分](../AQG7/index.md#prop-aqg7-bf-variation)を第1項へ適用すると内部項は $\sum_I b_I\wedge F^I-\langle D_AB\wedge a\rangle$、境界項は命題の通りです。

二次項の $B$ 変分は $\phi_{IJ}=\phi_{JI}$ と2形式の交換符号が正であることから

$$
-\frac12\sum_{I,J}\phi_{IJ}(b_I\wedge B_J+B_I\wedge b_J)
=-\sum_{I,J}\phi_{IJ} b_I\wedge B_J .
$$

$W$ についても $H$ の対称性から同じ交換を行います。

$$
\delta W=\frac16\sum_{I,J}H_{IJ}(b_I\wedge B_J+B_I\wedge b_J)
=\frac13\sum_{I,J}H_{IJ}b_I\wedge B_J.
$$

$\phi$ 変分は $-\frac12\sum_{I,J}\psi_{IJ} B_I\wedge B_J$ になります。

$a,b$ は独立で任意の内部台を選べるため、[BF作用の独立変分](../AQG7/index.md#prop-aqg7-bf-variation)の証明と同じ補集合の形式による係数検出を各成分に適用します。具体的には $a$ の係数と対をなす3形式が非零なら補集合の1形式を選び、$b_I$ と外積する2形式が非零なら補集合の2形式を選びます。非零係数の符号が一定の近傍に台を持つ非負の滑らかな関数を掛ければ積分が非零となります。これで最初の二条件を得ます。

残りは各点で $M_{IJ}\Omega=B_I\wedge B_J$ と書くと、任意の対称行列 $\psi$ で $\sum\psi_{IJ}H_{IJ}=0$ を満たすものに対し $\sum\psi_{IJ}M_{IJ}=0$ という条件です。

これは台関数を使って各点で検出できます。

第3節の成分内積では $H$ の非零成分が6個でいずれも1なので $(H,H)=6$。

特に

$$
\psi=M-\frac{(M,H)}6 H
$$

を点ごとに選ぶと $(\psi,H)=0$、$(\psi,M)=(\psi,\psi)=0$ となるため $\psi=0$。よって $M$ は $H$ に比例し、比例係数に $\Omega$ を掛けたものが $W$ です。逆に三条件を変分式へ代入すれば内部項が全て零になります。
<!-- proof-end -->

制約があると $B$ のシフトは一般には許されません。

例えば標準四脚 $e=(dt,dx,dy,dz)$ で $A=0$、$B=e\wedge e$ に対し、[BF作用のシフト対称性](../AQG7/index.md#prop-aqg7-bf-shift)の変換 $B'=B+D_A\lambda$ を試します。$\lambda_{01}=y\,dz$ のみ非零（逆添字は負）とすると、$D_A=d$ なので $d\lambda_{01}=dy\wedge dz$ となり、

$$
B'_{01}=dt\wedge dx+dy\wedge dz
$$

です。

その二乗は $2\Omega$ です。

しかし $H_{11}=0$ なので制約に違反します。

[BF作用のシフト対称性](../AQG7/index.md#prop-aqg7-bf-shift)で局所自由度を消した議論を重力へそのまま適用できない理由です。

## 5. 重力セクターで作用と停留条件を照合する

正向きの[非退化四脚場](../AQG4/index.md#def-aqg4-tetrad) $e$ を用いて、前講の規格化に合わせた相補外積セクター

$$
B_{ab}(e)=\frac1{2\kappa}\epsilon_{cdab}e^c\wedge e^d
$$

を選びます。$\kappa^{-1}$ は固定正定数で、前節の分類の $f=e/\sqrt{\kappa}$ に対応します。

<a id="prop-aqg8-palatini"></a>

<!-- formal-statement-start -->
> **命題（重力セクターにおけるPalatini作用との対応）**
> [Lorentz型Plebański作用](#def-aqg8-plebanski-action)で、閉包近傍で滑らかな正向き非退化四脚 $e$ に対し

$$
B_{ab}(e)=\frac1{2\kappa}\epsilon_{cdab}e^c\wedge e^d
$$

> と選ぶ。ここで $\epsilon_{0123}=1$ の完全交代記号を用いる。すると任意の許容される $\phi$ と $A$ に対し

$$
S[A,B(e),\phi]=S_P[e,A]
$$

> となる。ここで $S_P$ は同じ $\kappa,\Lambda$ の[四脚のPalatini作用](../AQG6/index.md#def-aqg6-palatini-action)である。このセクターの独立場の停留点はPalatini停留点を与える。逆にPalatini停留点は、局所的に適切な滑らかな $\phi$ を選んで独立場の停留点にできる（内部コンパクト台変分について）。
<!-- formal-statement-end -->

作用値の一致だけでは独立変分との同値性はまだ保証されません。逆向きには、単純性制約の一次変分を満たす全方向を四脚の変分で実現できることを確認します。

<!-- proof-start -->
### 証明

$\mathrm{vol}_e=e^0\wedge e^1\wedge e^2\wedge e^3$ とします。[単純性制約](#def-aqg8-simplicity)の四脚の外積表を相補対交換すると $H H H^T=H$ で表が変わらず、各2形式には $\kappa^{-1}$ が掛かるため $W=\mathrm{vol}_e/\kappa^2$ です。従って $\phi$ 項は $\sum\phi_{IJ}H_{IJ}=0$ で消えます。反対称添字を全て走らせると独立対を二度数えるので

$$
\sum_I B_I(e)\wedge F^I
=\frac1{4\kappa}\epsilon_{cdab}e^c\wedge e^d\wedge F^{ab}.
$$

また $-\Lambda\kappa W=-(\Lambda/\kappa)\mathrm{vol}_e$ であり、$\epsilon_{abcd}e^a\wedge e^b\wedge e^c\wedge e^d=24\,\mathrm{vol}_e$ だからPalatini作用の宇宙項と一致します。独立場で停留するなら、$e$ を動かして誘導される $B(e)$ の変分も許されるのでPalatini停留条件が成立します。

逆向きに備え、一点で $B$ の変分を $b_I=\sum_J L_{IJ} B_J$ と書きます。

[非退化単純性制約の四脚セクター](#thm-aqg8-sectors)の前の議論から $B_I$ は基底なので、任意の実6次行列 $L$ が変分に対応します。

外積行列の変分は

$$
\delta(B_I\wedge B_J)=(LH+HL^T)_{IJ}W .
$$

任意の対称行列 $N$ に対し $L=NH/2$ とすれば $LH+HL^T=N$。従って $H$ に比例する部分を除く射影を施した制約の微分は20次元の空間全体を張ります。その核は $36-20=16$ 次元です。

四脚変分 $u^a=\delta e^a=\sum_b X^a{}_b e^b$ を考えます。$e+\varepsilon u$ は十分小さい $\varepsilon$ で四脚のままなので、[単純性制約](#def-aqg8-simplicity)を満たす $B(e+\varepsilon u)$ を微分すれば

$$
b_{ab}=\frac1{2\kappa}\epsilon_{cdab}
(u^c\wedge e^d+e^c\wedge u^d).
$$

この変分の像は制約微分の核に含まれます。像の次元を確かめます。もし誘導変分が零なら、$J$ は可逆なので

$$
u^a\wedge e^b+e^a\wedge u^b=0
$$

が全ての $a,b$ で成立します。

異なる $a,c$ に対して $a,c$ と異なる $b$ を選ぶと、$e^c\wedge e^b$ の係数から $X^a{}_c=0$ です。

第2項は $e^a$ を含むためこの係数に寄与しません。

従って $X$ は対角行列です。

残る係数条件は $X^a{}_a+X^b{}_b=0$。

対角成分を $x_a=X^a{}_a$ と置きます。$x_0+x_1=x_0+x_2=0$ より $x_1=x_2=-x_0$、さらに $x_1+x_2=0$ から $x_0=0$ です。$x_0+x_3=0$ も用いれば全て零となります。

よって写像は単射、像は16次元で核全体に一致します。

Palatini停留点を取り、$\phi$ 項を除いた作用の $B$ に関する内部変分を

$$
\ell(b)=\sum_I b_I\wedge(F^I-\Lambda\kappa\sum_J H_{IJ}B_J/3)
$$

と書きます。

これは4形式値の線形写像です。

四脚変分の係数を内部台で任意に選べるので、その像では各点で $\ell(b)=0$。

従って $\ell$ は制約微分の核上で零です。

$\mathcal P(N)=N-(N,H)H/6$ と置くと、任意の $b=LB$ に対し $N=\mathcal P(LH+HL^T)$ が制約微分の成分になります。

$L_0=NH/2$ とし、$b_0=L_0B$ と定めれば、同じ $N$ を与えるので、$b-b_0$ は核に属し $\ell(b)=\ell(b_0)$ です。

ゆえに $\ell(b_0)/W$（4形式 $\ell(b_0)$ を非零4形式 $W$ の倍数として表した実係数）は $H$ に直交する対称行列 $N$ に関する実線形汎関数です。

この有限次元空間の成分内積で表すと、唯一の対称かつ $H$ に直交する $\phi$ により $\ell(b_0)/W=(\phi,N)/2$ と書けます。

例えば正規直交基底を固定し、各基底行列での汎関数値の2倍を係数に取ればよいのです。

$W$ は閉包近傍で零にならず、$b_0=(NH/2)B$ の係数も滑らかなので $\phi$ は滑らかです。

$$
\ell(b)=\tfrac12(\phi,LH+HL^T)W
=\sum_{I,J}\phi_{IJ}b_I\wedge B_J .
$$

最後の等式は対称な $\phi$ を使って二項を交換したものです。従って $B$ の独立変分も全て零になります。接続の変分は作用の一致によりPalatiniの接続変分と同じで零、$\phi$ 変分は制約により零です。[Plebański作用の独立変分方程式](#prop-aqg8-variation)を満たすことが示されました。
<!-- proof-end -->

[非退化四脚のPalatini停留条件と真空Einstein方程式](../AQG6/index.md#thm-aqg6-vacuum-equivalence)をここで適用できます。作用と変分空間の対応が確かめられたので、このセクターでは捩率零の接続と宇宙定数付き真空Einstein方程式が得られます。純粋BFの $F=0$ とは異なります。

### 別セクターと退化の違い

通常の外積セクターでは、四脚 $e^a$ の内部添字を計量で下げた1形式 $e_a=\eta_{ab}e^b$ を用いて $B_{ab}=\kappa^{-1}e_a\wedge e_b$ と置けます。この節の $e_a$ は1形式であり、AQG6で同じ記号を使った双対ベクトルではありません。

第2節の分類の第一の形に $f^a=e_a/\sqrt{\kappa}$ を代入したものです。

この場合も制約を満たしますが、正向きの $e$ に対し $W=-\mathrm{vol}_e/\kappa^2$ となる点に注意します（$e_0=-e^0$）。

曲率項は

$$
\frac1{2\kappa}e_a\wedge e_b\wedge F^{ab}
=\frac1{2\kappa}e_a\wedge F^a{}_c\wedge e^c
$$

となり、Palatini作用の交代記号付き縮約とは異なります。ここで $D_A$ を四脚のような内部ベクトル値形式に作用させるときは $D_Av=dv+A\wedge v$ です。Lie代数値形式に作用する第4節の式とは表現が異なります。[四脚の捩率2形式](../AQG5/index.md#def-aqg5-torsion-form)が零なら $D_Ae=de+A\wedge e=0$ です。[四脚の第1 Bianchi 恒等式](../AQG5/index.md#prop-aqg5-first-bianchi)の計算を $A$ について書くと

$$
D_A^2 e=dA\wedge e-A\wedge de+A\wedge de+A\wedge A\wedge e=F\wedge e
$$

なので $F^a{}_c\wedge e^c=0$。従ってこの曲率項は零です。宇宙項がない場合でも、相補外積セクターと同じ作用ではありません。

退化例 $B=0,\ A=0$ は任意の許容 $\phi$ と $\Lambda$ で[独立変分方程式](#prop-aqg8-variation)を満たします。

しかし $W=0$ で逆四脚は存在しません。

制約から重力を復元するには、非退化性・セクター・作用符号・四脚の向きを区別して指定する必要があります。

## 6. 演習

<a id="ex-aqg8-a01"></a>

### 演習 AQG8-A1：相補対の符号

- Level: A
- 狙い: 添字の順序と外積

$e=(dt,2dx,3dy,4dz)$、$B_{ab}=e^a\wedge e^b$ とする。$B_{02}\wedge B_{31}$ と $B_{02}\wedge B_{13}$、$W$ を求めよ。

<!-- solution-start -->
$B_{02}=3dt\wedge dy$、$B_{31}=8dz\wedge dx$ です。$dy,dz$ の後ろの $dx$ を二回交換すると

$$
B_{02}\wedge B_{31}=24dt\wedge dy\wedge dz\wedge dx=24\Omega.
$$

$B_{13}=-B_{31}$ なので後者は $-24\Omega$ です。残る相補対についても

$$
B_{01}\wedge B_{23}=2\cdot12\Omega=24\Omega,
\qquad B_{03}\wedge B_{12}=4\cdot6\Omega=24\Omega
$$

（最後は $dz$ を二回交換）となります。[単純性制約](#def-aqg8-simplicity)で定めた平均は $W=24\Omega$ です。
<!-- solution-end -->

<a id="ex-aqg8-a02"></a>

### 演習 AQG8-A2：退化と違反

- Level: A
- 狙い: 制約成立と非退化性を分ける

$B_{01}=dt\wedge dx$、$B_{02}=dt\wedge dy$、他は零とする。次に $B_{02}$ を $dy\wedge dz$ に変える。それぞれ単純性制約を判定せよ。

<!-- solution-start -->
最初は非零の両形式が $dt$ を共有するので全ての外積が零。

$W=0$ で[単純性制約](#def-aqg8-simplicity)を満たす退化例である。

変更後も相補対は全て零なので $W=0$ だが、$B_{01}\wedge B_{02}=\Omega$。

$H_{12}=0$ の条件に反するため制約違反である。
<!-- solution-end -->

<a id="ex-aqg8-a03"></a>

### 演習 AQG8-A3：乗数の自由成分

- Level: A
- 狙い: 制約を検出する行列

$\phi$ を対称6次行列とする。$(\phi,H)=0$ の成分式と自由成分数を求め、$\phi_{14}=\phi_{41}=1$ のみ非零の行列に、別の対称な非零成分を追加して許容条件を満たせ。

<!-- solution-start -->
$H$ の非零成分は $(14),(25),(36)$ とその逆順で各1です。[作用の定義](#def-aqg8-plebanski-action)の乗数条件は

$$
(\phi,H)=2(\phi_{14}+\phi_{25}+\phi_{36})=0.
$$

21個の独立成分に1本の非零線形条件だから自由成分は20です。$\phi_{25}=\phi_{52}=-1$ を追加すれば対称性を保ち、和が $2(1-1+0)=0$ となります。
<!-- solution-end -->

<a id="ex-aqg8-a04"></a>

### 演習 AQG8-A4：宇宙項の規格化

- Level: A
- 狙い: Palatini作用との係数一致

単位座標箱で $e=(2dt,dx,dy,dz)$、$A=0$、$B=J(e\wedge e)/\kappa$、$\phi=0$ とする。作用値を求めよ。

<!-- solution-start -->
$F=0$、$\mathrm{vol}_e=2\Omega$。相補対交換は $H$ の表を保ち、$\kappa^{-1}$ が二つの2形式に掛かるので $W=2\Omega/\kappa^2$。従って[作用の定義](#def-aqg8-plebanski-action)から $S=-2\Lambda/\kappa$。[四脚のPalatini作用](../AQG6/index.md#def-aqg6-palatini-action)の宇宙項でも $-24\Lambda\cdot2/(24\kappa)=-2\Lambda/\kappa$。
<!-- solution-end -->

<a id="ex-aqg8-b01"></a>

### 演習 AQG8-B1：非退化基底を再構成する

- Level: B
- 狙い: 反対称成分の吸収と符号

$u=(dt,dx,dy,dz)$ とし、$P_i=u^0\wedge u^i$、$Q=(u^2\wedge u^3,u^3\wedge u^1,u^1\wedge u^2)$ とする。$C_1=-4Q_1+2P_2,\ C_2=-4Q_2-2P_1,\ C_3=-4Q_3$ が制約を満たすことを確かめ、$B_{ab}=\sigma f^a\wedge f^b$ の四脚を求めよ。

<!-- solution-start -->
$P_i\wedge C_j=-4\delta_{ij}\Omega$。$C_1\wedge C_2$ は $(-4)(-2)Q_1\wedge P_1+2(-4)P_2\wedge Q_2=8\Omega-8\Omega=0$。$C_1,C_2$ の二乗は相補対でないため零、$C_3$ の二乗も零。$C_3$ と他の外積は $Q_3$ に対する $P_3$ 成分がないので零。$P_i$ 同士も零。従って $W=-4\Omega$。

[セクター分類の証明](#thm-aqg8-sectors)の取り直しで $w=-4$、$K_{21}=2$、$K_{12}=-2$ なので $t_1=t_2=0$、$t_3=K_{12}/w=1/2$ です。従って

$$
\widetilde Q_1=Q_1-P_2/2,\quad
\widetilde Q_2=Q_2+P_1/2,\quad
\widetilde Q_3=Q_3 .
$$

これで $C_j=-4\widetilde Q_j$ となります。$\sigma=-1,s=1/2$ を代入して

$$
f^0=dt/2,\quad f^1=-2dx,\quad
f^2=-2dy,\quad f^3=-2dz-dt
$$

を得ます。この四本の外積は $-4\Omega$ で非零です。$-f^0\wedge f^i=P_i$ であり、残りも

$$
-f^2\wedge f^3=-4dy\wedge dz+2dt\wedge dy=C_1,
$$

$$
-f^3\wedge f^1=-4dz\wedge dx-2dt\wedge dx=C_2,
\qquad -f^1\wedge f^2=-4Q_3=C_3
$$

となるため、六成分全てが一致します。
<!-- solution-end -->

<a id="ex-aqg8-b02"></a>

### 演習 AQG8-B2：宇宙項がある停留条件

- Level: B
- 狙い: 変分方程式を別々に照合する

$A=0,\ B=J(e\wedge e)/\kappa$ で $e=(dt,dx,dy,dz)$ とする。どの $\Lambda,\phi$ で独立場の停留点になるか。

<!-- solution-start -->
定数係数なので $D_AB=dB=0$。

外積表は $H/\kappa^2$ で、[単純性制約](#def-aqg8-simplicity)が成立します。

$F=0$ だから[独立変分方程式](#prop-aqg8-variation)の残りは $\sum_J(\phi_{IJ}+\Lambda\kappa H_{IJ}/3) B_J=0$。

六つの $B_J$ は基底なので各係数が零、従って $\phi=-\Lambda\kappa H/3$。

内積条件は $(\phi,H)=-2\Lambda\kappa=0$ だから $\Lambda=0$、$\phi=0$。

逆にこの値なら三条件を満たす。
<!-- solution-end -->

<a id="ex-aqg8-b03"></a>

### 演習 AQG8-B3：シフトが制約を壊す

- Level: B
- 狙い: 非制約BFの対称性との区別

$A=0,\ B_{ab}=e^a\wedge e^b$、$e=(dt,dx,dy,dz)$ とし、$\lambda_{23}=t\,dx$、他の独立成分は零とする。シフト後に $B'_{23}\wedge B'_{23}$ を計算し、制約を判定せよ。

<!-- solution-start -->
[BFシフト](../AQG7/index.md#prop-aqg7-bf-shift)で $D_A=d$ だから $d\lambda_{23}=dt\wedge dx$。

従って $B'_{23}=dy\wedge dz+dt\wedge dx$。

二つの加数はそれぞれ単独では1形式の外積なので、各加数の二乗は重複因子で零になります。一般の2形式の二乗が零になるわけではありません。[微分形式の外積の基本則](../../../幾何系/GEO/GEO7/index.md#prop-geo7-wedge-laws)から交差項は等しいので

$$
B'_{23}\wedge B'_{23}
=2dy\wedge dz\wedge dt\wedge dx=2\Omega.
$$

$H_{44}=0$ なので[単純性制約](#def-aqg8-simplicity)を破る。
<!-- solution-end -->

<a id="ex-aqg8-c01"></a>

### 演習 AQG8-C1：制約の微分と四脚変分

- Level: C
- 狙い: 制約面の接方向と退化点の違い

非退化な制約解 $B=e\wedge e$ で $e=(dt,dx,dy,dz)$ とする。

(1) $b_I=\sum_J L_{IJ}B_J$ としたとき外積表の変分を求めよ。

(2) $L=\operatorname{diag}(1,0,0,0,0,0)$ が一次制約を満たすか判定せよ。

(3) 四脚の変分 $u^0=h e^0,\ u^i=0$（$h$ は実数、$i=1,2,3$）から生じる $L$ を求め、一次制約を満たすことを確かめよ。

(4) $B=0$ の点で制約微分の階数を求め、非退化の階数と比較せよ。

<!-- solution-start -->
(1) $\delta(B_I\wedge B_J)=b_I\wedge B_J+B_I\wedge b_J$ に代入すると、第1項は $\sum_K L_{IK}H_{KJ}\Omega$、第2項は $\sum_K H_{IK}L_{JK}\Omega$。従って変分は $(LH+HL^T)_{IJ}\Omega$ であり、一次制約は行列が $H$ に比例すること。

(2) $LH$ は第1行第4列だけ1、$HL^T$ は第4行第1列だけ1。和は $(14),(41)$ のみ1で $(25),(36)$ は零なので $H$ に比例せず、一次制約を満たさない。

(3) $\delta(e^a\wedge e^b)=u^a\wedge e^b+e^a\wedge u^b$。$0i$ の三成分は $hB_{0i}$、残りは零。従って $L=\operatorname{diag}(h,h,h,0,0,0)$。$LH$ の右上ブロックは $hI_3$、$HL^T$ の左下ブロックは $hI_3$、他は零なので和は $hH$。一次制約を満たす。

(4) $B=0$ では (1) の出発式の二項が任意の $b$ について零なので、$H$ 成分を除く射影後も零、階数0。

[Palatini作用との対応](#prop-aqg8-palatini)の証明では非退化点で任意の $H$ に直交する対称行列 $N$ を $L=NH/2$ によって実現できたため階数20。

退化点では $B_I$ が基底でなく、$b=LB$ として任意変分を表すこともできない。

非退化点の16次元という核の計数をそのまま移せない。
<!-- solution-end -->

## 7. まとめ

単純性制約は六つの2形式の外積の表を1個の体積形式で決める条件です。非退化の場合は四脚による二種類の形と全体符号に分類され、正向きの重力セクターではPalatini作用と変分が対応します。次講では得られた計量を光的超曲面へ引き戻すと何が起きるかを調べます。
