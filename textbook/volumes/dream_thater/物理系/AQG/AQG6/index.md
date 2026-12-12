# AQG6 一次形式のPalatini作用

<!-- definition-example-audit: strict -->

前講の[四脚形式と時空接続の対応](../AQG5/index.md#prop-aqg5-geometric-identification)では、四脚を固定しても内積を保つ接続は一意ではなく、捩率零を課して初めて定まりました。そこで今回は四脚と接続を独立に動かす作用を作り、捩率零を変分原理の帰結として導きます。さらに計量による重力作用との係数の一致と、境界に残る項を調べます。

## 1. 四脚と曲率から積分を作る

四次元時空の有界座標領域 $U$ を取ります。[座標近傍内の最高次形式の積分](../../../幾何系/GEO/GEO8/index.md#def-geo8-local-form-integral) に従い、座標順 $(t,x,y,z)$ に対して $dt\wedge dx\wedge dy\wedge dz$ を正とします。閉包はコンパクトで、境界は滑らかまたは座標箱のように有限個の滑らかな面に分割でき、場は閉包の近傍で滑らかとします。

内部添字 $a,b,c,d,j,m,n$ と座標添字 $\mu,\nu,\rho,\sigma$ はそれぞれ $0,1,2,3$ を走り、座標は $x^0=t,x^1=x,x^2=y,x^3=z$ とします。反復する縮約添字は総和を取ります。交代記号との縮約も明示的に指定した内部添字全体の和です。$d^4x$ は正の座標体積要素を表します。

内部計量は $\eta=\operatorname{diag}(-1,1,1,1)$、逆行列の成分を $\eta^{ab}$ とします。Newtonの重力定数を $G_N>0$、光速を1とする単位で $\kappa=8\pi G_N$ とし、宇宙定数 $\Lambda\in\mathbb R$ は固定します。

$\hbar=1$ とは仮定しません。

[非退化四脚場](../AQG4/index.md#def-aqg4-tetrad) $e^a$ は各点で1形式の基底であり、その双対を $e_a$ とします。

$e^0\wedge e^1\wedge e^2\wedge e^3$ が領域の向きと一致する四脚に限ります。

[非退化四脚場の定義](../AQG4/index.md#def-aqg4-tetrad)に従って、座標基底に関する係数を $e^a{}_\mu=e^a(\partial_\mu)$ と書き、その行列を $E=(E^a{}_\mu)=(e^a{}_\mu)$ と置きます。ベクトル $X=X^\mu\partial_\mu$ に対して

$$
e^a=E^a{}_\mu dx^\mu,\qquad e^a(X)=E^a{}_\mu X^\mu .
$$

従って四脚が余接空間の基底であることは、4行4列の $E$ が可逆であることと同値です。[外積の法則](../../../幾何系/GEO/GEO7/index.md#prop-geo7-wedge-laws)により四つの1形式を展開すると、異なる座標添字の順列だけが残るので

$$
e^0\wedge e^1\wedge e^2\wedge e^3
=(\det E)\,dt\wedge dx\wedge dy\wedge dz .
$$

このため正向きの座標では $\det E>0$ が非退化性と向き適合性を同時に判定します。双対基底は $e^a(e_b)=\delta^a_b$ を満たします。

[四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric)により $g=\eta_{ab}e^a\otimes e^b$ です。

[四脚表示のスピン接続](../AQG5/index.md#def-aqg5-spin-connection) $\omega^a{}_b$ は1形式を成分とする行列です。内部計量保存条件は $\omega_{ab}=\eta_{aj}\omega^j{}_b$ として $\omega_{ab}=-\omega_{ba}$ です。これは方向 $X$ ごとに $\omega(X)^{\mathsf T}\eta+\eta\omega(X)=0$ となることを表します。四脚の係数行列の可逆性とは別の条件です。行列値形式の外積では通常の行列積の各積を外積に置き換えます。

[曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula)と[四脚の捩率2形式](../AQG5/index.md#def-aqg5-torsion-form)に従い、

$$
R^a{}_b=d\omega^a{}_b+\omega^a{}_j\wedge\omega^j{}_b,\qquad
T^a=de^a+\omega^a{}_b\wedge e^b.
$$

第2添字を上げた $R^{ab}=R^a{}_j\eta^{jb}$ は反対称です。実際、外微分は内部計量保存という線形条件を保ち、二方向の接続行列の交換子も同条件を満たします。

2形式の曲率に四脚を二つ外積すれば積分可能な4形式になります。$\epsilon_{abcd}$ は $\epsilon_{0123}=+1$ の完全交代記号です。ここでは計量で添字を上げ下げするテンソルではなく、順列の符号を記録する数の表として用います。$\mathrm{vol}_e=e^0\wedge e^1\wedge e^2\wedge e^3$ と置けば

$$
\epsilon_{abcd}e^a\wedge e^b\wedge e^c\wedge e^d=24\,\mathrm{vol}_e.
$$

24は異なる添字の全順列数で、交代記号と外積の符号が相殺するためです。この組合せで[Einstein–Hilbert作用](../../GR/GR10/index.md#def-gr10-eh-action)を再現することを狙いますが、接続を計量から作る操作はまだ行いません。

<a id="def-aqg6-palatini-action"></a>

<!-- formal-statement-start -->
> **定義（四脚のPalatini作用）**
> 正の座標順序を指定した四次元有界座標領域 $U$ の閉包近傍で滑らかな、向き適合非退化四脚 $e$ と内部計量 $\eta=\operatorname{diag}(-1,1,1,1)$ を保存する接続 $\omega$ を独立変数とする。固定定数 $\kappa>0,\Lambda\in\mathbb R$ と $\epsilon_{0123}=1$ の交代記号を用いて

$$
S_P[e,\omega]=\frac1{4\kappa}\int_U
\epsilon_{abcd}e^a\wedge e^b\wedge R^{cd}
-\frac{\Lambda}{24\kappa}\int_U
\epsilon_{abcd}e^a\wedge e^b\wedge e^c\wedge e^d
$$

> と定める。ここで $R^{cd}=(d\omega+\omega\wedge\omega)^c{}_j\eta^{jd}$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg6-palatini-action -->
### 例：平坦な四脚と零接続

単位座標箱 $U=(0,1)^4$ に標準の向きを入れ、$e=(dt,dx,dy,dz)$、$\omega=0$ とします。

**定義の確認**：$E^a{}_\mu=e^a(\partial_\mu)=\delta^a_\mu$ です。任意のベクトルの四脚成分は座標成分そのものなので、$E=I_4$ は線形同型を表します。双対は $(\partial_t,\partial_x,\partial_y,\partial_z)$ で、$\det E=1>0$ だから向きにも適合します。

$\omega_{ab}=0=-\omega_{ba}$ で内部計量保存条件を満たし、いずれの場も閉包近傍で滑らかです。

$d\omega=0$、$\omega\wedge\omega=0$ より全曲率が零です。

第1積分は零、第2積分は $24\int_U dt\,dx\,dy\,dz=24$。

従って $S_P=-\Lambda/\kappa$ と有限な値が得られます。

接続は四脚の微分から計算せず指定できました。

作用値が零かどうかと、一階変分が零かどうかは異なる問いです。
<!-- definition-example-end -->

## 2. 独立に動かして境界項を取り出す

[計量変分で用いた記法](../../GR/GR10/index.md#def-gr10-inverse-variation)と同様に、滑らかな族 $(e_s,\omega_s)$ を取り、時空座標を固定して $s=0$ で微分します。この操作を $\delta$ と書きます。

$$
u^a=\left.\frac{\partial e_s^a}{\partial s}\right|_{s=0},
\qquad
v^a{}_b=\left.\frac{\partial\omega_s^a{}_b}{\partial s}\right|_{s=0},
\qquad
v^{ab}=v^a{}_j\eta^{jb}.
$$

$\eta$ は固定なので $v^{ab}=\delta\omega^{ab}=-v^{ba}$ です。$d$ は逆に $s$ を固定して時空座標について取る[外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)です。場の係数が滑らかなので $\delta d=d\delta$ となります。閉包のコンパクト性と滑らかさにより作用の積分も $s$ で微分できます。停留とは許容される全変分に対してこの一階微分が零となることです。

内部コンパクト台を持つ任意の $u,v$ は許容変分になります。

接続の反対称性は線形条件であり、四脚については台がコンパクトで、向き適合非退化行列の全体が開集合だから十分小さなパラメータで条件を保てます。

曲率の変分をまず計算します。

$$
\begin{aligned}
\delta R&=dv+\omega\wedge v+v\wedge\omega,\\
(Dv)^{ab}&=dv^{ab}+\omega^a{}_j\wedge v^{jb}
+\omega^b{}_j\wedge v^{aj}.
\end{aligned}
$$

1行目は混合添字の行列表示です。第2添字を上げたときの最後の項は

$$
v^a{}_j\wedge\omega^{jb}
=-\omega^{jb}\wedge v^a{}_j
=\omega^{bj}\wedge v^a{}_j
=\omega^b{}_j\wedge v^{aj}.
$$

一般に上付き内部添字ごとに接続を作用させる共変外微分を $D$ と書きます。例えば1形式の四脚について $De^a=de^a+\omega^a{}_b\wedge e^b=T^a$ です。[外微分の次数付き Leibniz 則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)と接続項の展開により

$$
D(e^a\wedge e^b)=T^a\wedge e^b-e^a\wedge T^b .
$$

全内部添字を $\epsilon$ で縮約すると共変外微分は通常の外微分に戻ります。

任意の4行4列行列 $A$ を交代形式の四つのスロットへ一つずつ作用させた和は、$\det(I+sA)=1+s\operatorname{tr}A+O(s^2)$ の一次項から $\operatorname{tr}A$ 倍の交代形式です。

$A=\omega(X)$ とすれば $\eta A$ は反対称で、対角成分は零なので $\operatorname{tr}A=0$。

任意の方向 $X$ で接続項が打ち消し合います。

<a id="prop-aqg6-first-variation"></a>

<!-- formal-statement-start -->
> **命題（四脚のPalatini作用の独立変分）**
> 四次元の正の座標順序を指定した区分的に滑らかな境界を持つ有界座標領域 $U$ と、四脚のPalatini作用の許容場 $e,\omega$ を取る。閉包近傍で滑らかな変分を $u^a=\delta e^a,\ v^{ab}=\delta\omega^{ab}=-v^{ba}$ とする。境界には[外向き法線を先に置く境界の向き](../../../幾何系/GEO/GEO8/index.md#def-geo8-boundary-orientation)を入れると

$$
\begin{aligned}
\delta S_P={}&\frac1{2\kappa}\int_U
\epsilon_{abcd}u^a\wedge e^b\wedge
\left(R^{cd}-\frac{\Lambda}{3}e^c\wedge e^d\right)\\
&-\frac1{2\kappa}\int_U
\epsilon_{abcd}T^a\wedge e^b\wedge v^{cd}\\
&+\frac1{4\kappa}\int_{\partial U}
\epsilon_{abcd}e^a\wedge e^b\wedge v^{cd}.
\end{aligned}
$$

> ただし境界上の形式は境界への引き戻しとして積分する。
<!-- formal-statement-end -->

証明の見取り図：四脚を動かすと曲率項から同じ項が二つ、宇宙項から四つ現れます。接続変分の $Dv$ を積の外微分へ移すと、捩率と境界項が現れます。

<!-- proof-start -->
### 証明

曲率項の四脚変分は

$$
\epsilon_{abcd}(u^a\wedge e^b+e^a\wedge u^b)\wedge R^{cd}
=2\epsilon_{abcd}u^a\wedge e^b\wedge R^{cd}.
$$

第2項は $a,b$ の交換で $\epsilon$ の負符号が出て、$e^b\wedge u^a=-u^a\wedge e^b$ でも負符号が出ます。

宇宙項では変分が第 $j$ スロットに入る4項の各々について、先頭へ移す際の $j-1$ 回の外積交換と交代記号の交換の符号が相殺します。

変分は $4\epsilon_{abcd}u^a\wedge e^b\wedge e^c\wedge e^d$。

係数は $-4\Lambda/(24\kappa)=-\Lambda/(6\kappa)$ です。

接続を動かすときは $e$ を固定し $\delta R=Dv$ を代入します。[外微分の次数付き Leibniz 則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)により、先行する二つの四脚の次数の和が2なので

$$
\begin{aligned}
d(\epsilon_{abcd}e^a\wedge e^b\wedge v^{cd})
={}&\epsilon_{abcd}D(e^a\wedge e^b)\wedge v^{cd}\\
&+\epsilon_{abcd}e^a\wedge e^b\wedge (Dv)^{cd}.
\end{aligned}
$$

また

$$
\begin{aligned}
\epsilon_{abcd}D(e^a\wedge e^b)
&=\epsilon_{abcd}(T^a\wedge e^b-e^a\wedge T^b)\\
&=2\epsilon_{abcd}T^a\wedge e^b.
\end{aligned}
$$

第2項で $a,b$ を交換し、2形式と1形式の交換符号が $(-1)^2=+1$ であることを使いました。従って接続変分の積分は、全微分の積分から捩率項の積分を引いた形になります。3形式 $\epsilon_{abcd}e^a\wedge e^b\wedge v^{cd}$ に[一般 Stokes の定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を適用すると、外向きの向きの境界積分へ移ります。滑らかな境界では閉包のコンパクト性が台の条件を保証します。座標箱では3形式を座標基底で展開し、各成分の外微分を対応する座標について積分すると両端の面の差になり、同じ公式を得ます。角のある領域については各滑らかな面の外向き積分として扱います。二種類の変分を足して結論を得ます。
<!-- proof-end -->

内部に台を持つ変分では境界項は消えます。境界まで動かすなら、接続の境界への引き戻しを固定することで $v$ の引き戻しを零にできます。四脚だけを固定しても一般には消えません。非光的な計量境界での[GHY項を加えたDirichlet型計量変分](../../GR/GR11/index.md#thm-gr11-dirichlet-variation)と独立接続の変分は区別します。光的境界や角に必要な項は後の講義で扱います。

## 3. 接続方程式から捩率零へ

[独立変分の公式](#prop-aqg6-first-variation)で $u=0$、内部コンパクト台の $v$ を任意に選びます。

各独立な反対称添字対について $v$ の座標成分を一つずつ選べば、3形式の各係数を検出できます。

非零成分があれば、符号一定の小近傍で非負の零でない台関数と補う1形式を選ぶと積分が零にならないからです。

従って接続方程式は $\epsilon_{abcd}T^a\wedge e^b=0$（全ての $c,d$）です。

一見すると捩率零より弱い条件ですが、双対基底を用いると実は同値であると分かります。

<a id="thm-aqg6-torsion-equation"></a>

<!-- formal-statement-start -->
> **定理（接続方程式と捩率零の同値性）**
> 四次元領域の滑らかな非退化四脚 $e$ と内部計量保存接続 $\omega$ に対し、$T^a=de^a+\omega^a{}_b\wedge e^b$、$\epsilon_{0123}=1$ とする。全ての $c,d$ に対して

$$
\epsilon_{abcd}T^a\wedge e^b=0
$$

> が成立することと、全ての $a$ に対し $T^a=0$ が成立することは同値である。
<!-- formal-statement-end -->

見取り図：交代記号を取り除いて反対称化した式に直し、逆四脚で二度縮約すると捩率が零になります。

<!-- proof-start -->
### 証明

固定した異なる $c,d$ に対し、補集合の添字を $a,b$ とすれば総和では二つの順序だけが残り、$\epsilon_{abcd}=\pm1$ です。従って方程式は全ての $a,b$ について

$$
T^a\wedge e^b=T^b\wedge e^a
$$

と同値です。$\iota_b=\iota_{e_b}$ は逆四脚 $e_b$ を形式の最初のスロットへ代入する[内積作用素（挿入）](../../../幾何系/GEO/GEO7/index.md#def-geo7-interior-product)です。$p$ 形式 $\alpha$ に対し[挿入の外積に関する規則](../../../幾何系/GEO/GEO7/index.md#prop-geo7-interior-wedge)は

$$
\iota_b(\alpha\wedge\beta)
=(\iota_b\alpha)\wedge\beta+(-1)^p\alpha\wedge\iota_b\beta .
$$

四脚基底の単項式に適用すると各スロットを一度ずつ拾うため、

$$
\sum_b e^b\wedge\iota_b\alpha=p\alpha .
$$

例えば $e^j\wedge e^k$ では $b=j,k$ の二項だけが残り、いずれも元の2形式になります。

$V=\sum_b\iota_b T^b$ と置きます。反対称化した式に $\iota_b$ を作用させ総和すると、左辺は

$$
\sum_b(\iota_b T^a)\wedge e^b+4T^a=-2T^a+4T^a=2T^a,
$$

右辺は

$$
\sum_b(\iota_b T^b)\wedge e^a+\sum_b T^b\delta_b^a
=V\wedge e^a+T^a.
$$

従って $T^a=V\wedge e^a$ です。再び $\iota_a$ を作用させ総和すると

$$
V=\sum_a(\iota_a V)e^a-\sum_a V=V-4V=-3V .
$$

第一項が $V$ になるのは1形式の双対基底展開です。$4V=0$ なので $V=0$、従って $T^a=0$。逆向きは代入で成立します。
<!-- proof-end -->

[非退化四脚の捩率なしスピン接続の存在と一意性](../AQG5/index.md#thm-aqg5-torsion-free-connection)により、停留点では接続が四脚から一意に決まります。これを $\omega(e)$ と書きます。

非退化性を外して作用を全ての1形式の組へ形式的に拡張すると、全ての $e^a=0$ では任意の滑らかな内部計量保存接続が両方の内部変分を零にします。例えば $\omega^0{}_1=\omega^1{}_0=x\,dy$、その他零なら $R^0{}_1=dx\wedge dy$ で非零です。この例では捩率も零ですが、接続は一意でなく、計量は零です。逆四脚がないので上の縮約も計量作用への移行もできません。

## 4. 計量作用を復元する

[Ricci曲率・スカラー曲率](../../GR/GR6/index.md#def-gr6-ricci-scalar)では、計量のLevi-Civita接続の曲率を二度縮約して実数値の曲率 $\mathcal R_g$ を作りました。ここでは独立接続に対する曲率2形式とその縮約をまず計算し、捩率なしの場合に計量の曲率と同一視します。

曲率の四脚成分を $R^{cd}{}_{mn}=R^{cd}(e_m,e_n)$ とすると

$$
R^{cd}=\frac12R^{cd}{}_{mn}e^m\wedge e^n .
$$

$1/2$ は2形式の順序を二度数えた補正です。上付き $\sigma^{abmn}$ は $\sigma^{0123}=+1$ の単なる順列符号とし、$\epsilon$ をLorentz計量で上げたものではありません。

<a id="prop-aqg6-reduced-action"></a>

<!-- formal-statement-start -->
> **命題（捩率なし接続での計量作用の復元）**
> 正の座標順序を指定した四次元有界座標領域の閉包近傍で滑らかな向き適合非退化四脚 $e$ に対し、$\omega(e)$ を唯一の内部計量保存かつ捩率なしの接続とする。$g=\eta_{ab}e^a\otimes e^b$、$\mathcal R_g$ をその計量のスカラー曲率とする。このとき

$$
S_P[e,\omega(e)]=\frac1{2\kappa}
\int_U(\mathcal R_g-2\Lambda)\mathrm{vol}_e.
$$

> 右辺は $c=1,\kappa=8\pi G_N$ のEinstein–Hilbert作用である。
<!-- formal-statement-end -->

見取り図：4形式を体積形式に直すと交代記号の縮約から曲率の二重縮約が現れます。捩率なし接続なのでこの縮約は計量のスカラー曲率に一致します。

<!-- proof-start -->
### 証明

$e^a\wedge e^b\wedge e^m\wedge e^n=\sigma^{abmn}\mathrm{vol}_e$ より

$$
\begin{aligned}
\epsilon_{abcd}e^a\wedge e^b\wedge R^{cd}
&=\tfrac12\epsilon_{abcd}\sigma^{abmn}R^{cd}{}_{mn}\mathrm{vol}_e,\\
\epsilon_{abcd}\sigma^{abmn}
&=2(\delta_c^m\delta_d^n-\delta_c^n\delta_d^m).
\end{aligned}
$$

後者は $c=d$ または $m=n$ なら両辺零、異なる場合は $\{c,d\}=\{m,n\}$ のときだけ補集合の二順序が残り、順序に応じて $+2$ または $-2$ となることから従います。代入すると

$$
\epsilon_{abcd}e^a\wedge e^b\wedge R^{cd}
=(R^{cd}{}_{cd}-R^{cd}{}_{dc})\mathrm{vol}_e
=2R^{cd}{}_{cd}\mathrm{vol}_e .
$$

[四脚形式と時空接続の対応](../AQG5/index.md#prop-aqg5-geometric-identification)と[捩率なし接続の一意性](../AQG5/index.md#thm-aqg5-torsion-free-connection)により、混合添字 $R^c{}_{jmn}$ は計量のLevi-Civita接続の曲率作用素の四脚成分です。[Ricci曲率・スカラー曲率の定義](../../GR/GR6/index.md#def-gr6-ricci-scalar)の第1・第3添字を縮約する規約から

$$
R^{cd}{}_{cd}=\eta^{dj}R^c{}_{jcd}
=\eta^{dj}\operatorname{Ric}_{jd}=\mathcal R_g .
$$

第1節の四脚係数行列 $E=(e^a{}_\mu)$ に[四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric)を適用します。

$$
g_{\mu\nu}=\eta_{ab}e^a{}_\mu e^b{}_\nu,\qquad
\det g=\det(E^{\mathsf T}\eta E)=-(\det E)^2 .
$$

正向き座標では $\det E>0$ なので、第1節の外積展開と合わせて

$$
\mathrm{vol}_e=(\det E)d^4x=\sqrt{-\det g}\,d^4x .
$$

宇宙項は24倍の体積形式なので

$$
\frac1{4\kappa}\int_U2\mathcal R_g\mathrm{vol}_e
-\frac{\Lambda}{24\kappa}\int_U24\mathrm{vol}_e
=\frac1{2\kappa}\int_U(\mathcal R_g-2\Lambda)\mathrm{vol}_e .
$$

これは[Einstein–Hilbert作用](../../GR/GR10/index.md#def-gr10-eh-action)の定義と一致します。
<!-- proof-end -->

### 定曲率形で係数を検算する

捩率なし接続で $R^{cd}=K e^c\wedge e^d$ と仮定すると、$R^{cd}{}_{mn}=K(\delta^c_m\delta^d_n-\delta^c_n\delta^d_m)$ です。従って $R^{cd}{}_{cd}=K(16-4)=12K$。形式側の曲率密度は $24K/(4\kappa)=6K/\kappa$、計量側は $12K/(2\kappa)=6K/\kappa$ です。

## 5. 四脚方程式と真空方程式

[独立変分の公式](#prop-aqg6-first-variation)で $v=0$ とし、各 $u^a$ を内部コンパクト台の任意の1形式に選ぶと、第3節と同じ局所的な積分の非退化性により四脚方程式は

$$
\epsilon_{abcd}e^b\wedge
\left(R^{cd}-\frac{\Lambda}{3}e^c\wedge e^d\right)=0
\quad(a=0,1,2,3)
$$

となります。これが計量の真空方程式と同値であることを、接続を消去した作用を通じて確認します。

[四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric)で内部計量を固定し、$e_s$ を $s$ で微分すると計量の変化は

$$
\delta g_{\mu\nu}=\eta_{ab}
(u^a{}_\mu e^b{}_\nu+e^a{}_\mu u^b{}_\nu).
$$

任意の滑らかな対称2階共変テンソル $k_{\mu\nu}$ に対し、座標添字だけを逆計量で上げた $e^{a\nu}=g^{\nu\rho}e^a{}_\rho$ を使います。これは双対四脚 $e_a$ の成分とは区別します。

$$
u^a{}_\mu=\frac12 e^{a\nu}k_{\nu\mu}
$$

と選びます。

$\eta_{ab}e^b{}_\nu e^{a\rho}=\delta_\nu^\rho$ なので各項は $k_{\nu\mu}/2,k_{\mu\nu}/2$、従って $\delta g=k$ です。

四脚変分の中には計量の全ての対称変分が含まれます。

[Einsteinテンソル](../../GR/GR7/index.md#def-gr7-einstein-tensor)は $G_{\mu\nu}=R_{\mu\nu}-\mathcal R_g g_{\mu\nu}/2$ です。

<a id="thm-aqg6-vacuum-equivalence"></a>

<!-- formal-statement-start -->
> **定理（非退化四脚のPalatini停留条件と真空Einstein方程式）**
> 四次元の正の座標順序を指定した有界座標領域の閉包近傍で、向き適合滑らかな非退化四脚 $e$ と滑らかな内部計量保存接続 $\omega$ を独立変数とする。四脚のPalatini作用が全ての内部コンパクト台変分で停留することは、$\omega=\omega(e)$ が唯一の捩率なし接続であり、計量 $g=\eta_{ab}e^a\otimes e^b$ が

$$
G_{\mu\nu}+\Lambda g_{\mu\nu}=0
$$

> を満たすことと同値である。ここで $G_{\mu\nu}$ は計量のEinsteinテンソルである。
<!-- formal-statement-end -->

見取り図：接続の停留条件を解いた後、四脚を変化させるとき接続の変化は連鎖律に現れますが、その係数は零です。残るのは計量作用の変分だけです。

<!-- proof-start -->
### 証明

[独立変分の公式](#prop-aqg6-first-variation)と[接続方程式と捩率零の同値性](#thm-aqg6-torsion-equation)から、接続の停留条件は $T=0$ と同値です。[捩率なし接続の存在と一意性](../AQG5/index.md#thm-aqg5-torsion-free-connection)により $\omega=\omega(e)$ です。その係数公式は四脚と逆四脚、その一階微分から接続を滑らかに作るので、コンパクト台の四脚変分が生む $\delta\omega(e)$ も内部コンパクト台を持ちます。

$$
\delta(S_P[e,\omega(e)])
=(\delta_e S_P)[u]+(\delta_\omega S_P)[\delta\omega(e)] .
$$

第2項は接続の停留条件で零です。[捩率なし接続での計量作用の復元](#prop-aqg6-reduced-action)により、独立な四脚変分を計量作用の変分に置き換えます。[Einstein–Hilbert作用の計量変分](../../GR/GR10/index.md#thm-gr10-eh-variation)へ $h^{\mu\nu}=\delta g^{\mu\nu}$ を代入すれば、内部コンパクト台なので発散の積分が零になり、

$$
\delta(S_P[e,\omega(e)])=\frac1{2\kappa}\int_U
(G_{\mu\nu}+\Lambda g_{\mu\nu})h^{\mu\nu}\mathrm{vol}_e .
$$

[計量と逆計量の変分](../../GR/GR10/index.md#prop-gr10-inverse-identity)により $h^{\mu\nu}=-g^{\mu\rho}g^{\nu\sigma}k_{\rho\sigma}$。

任意の対称 $h$ に対して $k_{\rho\sigma}=-g_{\rho\mu}g_{\sigma\nu}h^{\mu\nu}$ を選び、直前の四脚変分の構成を適用すれば任意の内部コンパクト台の対称 $h$ が実現します。

係数 $G_{\mu\nu}+\Lambda g_{\mu\nu}$ は対称なので、一成分が非零なら符号一定の小近傍に非負の台関数を置き、その対称成分だけを動かすと積分が零になりません。

よって真空方程式が従います。

逆に $\omega=\omega(e)$ と真空方程式が成り立てば接続変分は零、同じ連鎖律と計量変分公式から四脚変分も零です。独立変分は両者の和なので作用は停留します。
<!-- proof-end -->

この式は[Einstein場の方程式](../../GR/GR12/index.md#thm-gr12-einstein-equation)の物質なしの場合です。物質が独立接続へ直接結合すれば接続変分にも物質の寄与が入るので、捩率零をそのまま結論できません。内部の場の方程式の同値性は、境界での変分原理まで同一であることを意味しません。

## 6. 演習

<a id="ex-aqg6-a01"></a>

### 演習 AQG6-A1：宇宙項の係数

- Level: A

標準向きの単位座標箱で $e=(2dt,dx,dy,dz)$、$\omega=0$ とする。Palatini作用を求めよ。

<!-- solution-start -->
**詳細解答**

[非退化四脚場の定義](../AQG4/index.md#def-aqg4-tetrad)に従う係数行列は $E=\operatorname{diag}(2,1,1,1)$ で、$\det E=2>0$ です。零接続は内部計量保存で、曲率も零です。

$$
\mathrm{vol}_e=2dt\wedge dx\wedge dy\wedge dz,\qquad
\int_U24\,\mathrm{vol}_e=48 .
$$

[四脚のPalatini作用](#def-aqg6-palatini-action)に代入すると

$$
S_P=-\frac{48\Lambda}{24\kappa}=-\frac{2\Lambda}{\kappa}.
$$
<!-- solution-end -->

<a id="ex-aqg6-a02"></a>

### 演習 AQG6-A2：曲率の一階変分

- Level: A

$\omega_s=sKx\,dy$ とする。$K^0{}_1=K^1{}_0=1$、他は零とする。曲率と $s=0$ での変分を求めよ。

<!-- solution-start -->
**詳細解答**

$K$ の非零成分は時間・第1空間方向の二つだけなので、$\eta K$ の対応成分は $-1,1$ となり反対称です。従って[スピン接続の定義](../AQG5/index.md#def-aqg5-spin-connection)の内部計量保存条件を満たします。

[曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula)に代入すると $d\omega_s=sKdx\wedge dy$、$\omega_s\wedge\omega_s=s^2K^2x^2dy\wedge dy=0$。

従って

$$
R_s=sKdx\wedge dy,\qquad
\delta R=\left.\frac{\partial R_s}{\partial s}\right|_{s=0}
=Kdx\wedge dy .
$$

背景接続が零なので $v=Kx\,dy$ に対して $Dv=dv$ とも一致します。
<!-- solution-end -->

<a id="ex-aqg6-a03"></a>

### 演習 AQG6-A3：交代記号の符号

- Level: A

$\epsilon_{ab01}e^a\wedge e^b$ と $\epsilon_{ab10}e^a\wedge e^b$ を求めよ。

<!-- solution-start -->
**詳細解答**

最初の式では $(a,b)=(2,3),(3,2)$ のみ非零です。$(2,3,0,1)$ は偶置換、$(3,2,0,1)$ は奇置換なので

$$
\epsilon_{ab01}e^a\wedge e^b
=e^2\wedge e^3-e^3\wedge e^2
=2e^2\wedge e^3 .
$$

後者は $0,1$ の交換で記号が反転するので

$$
\epsilon_{ab10}e^a\wedge e^b=-2e^2\wedge e^3 .
$$
<!-- solution-end -->

<a id="ex-aqg6-a04"></a>

### 演習 AQG6-A4：境界に残る項

- Level: A

標準向きの単位座標箱で $e=(dt,dx,dy,dz)$、$v^{01}=t\,dx,\ v^{10}=-t\,dx$、他は零とする。独立変分の境界項を求めよ。

<!-- solution-start -->
**詳細解答**

[A3の計算](#ex-aqg6-a03)を二つの反対称添字対に適用すると、境界項の3形式は

$$
\begin{aligned}
\epsilon_{abcd}e^a\wedge e^b\wedge v^{cd}
&=2e^2\wedge e^3\wedge(t\,dx)
-2e^2\wedge e^3\wedge(-t\,dx)\\
&=4t\,dx\wedge dy\wedge dz .
\end{aligned}
$$

$t=1$ の面の外向きの向きは $dx\wedge dy\wedge dz$ で積分は4、$t=0$ では係数が零。

他の面では $dx,dy,dz$ の一つの引き戻しが零です。

[独立変分の公式](#prop-aqg6-first-variation)の係数を掛けると境界項は $1/\kappa$。

四脚を動かさなくても残ります。
<!-- solution-end -->

<a id="ex-aqg6-b01"></a>

### 演習 AQG6-B1：曲率零と接続方程式

- Level: B

$e=(dt,dx,dy,dz)$、$\omega^0{}_1=\omega^1{}_0=dx$、その他零とする。曲率・捩率と接続方程式の $c=2,d=3$ および $c=0,d=3$ の係数を求めよ。

<!-- solution-start -->
**詳細解答**

$\omega_{01}=-dx,\omega_{10}=dx$ で内部計量保存です。係数は定数、外積では $dx$ が重複するので $R=0$。[四脚の捩率2形式](../AQG5/index.md#def-aqg5-torsion-form)より $T^0=dx\wedge dx=0$、$T^1=dx\wedge dt$、$T^2=T^3=0$。

$$
\epsilon_{ab23}T^a\wedge e^b=T^0\wedge e^1-T^1\wedge e^0=0 .
$$

一方 $\epsilon_{1203}=+1,\epsilon_{2103}=-1$ なので

$$
\epsilon_{ab03}T^a\wedge e^b
=T^1\wedge e^2-T^2\wedge e^1
=dx\wedge dt\wedge dy\ne0 .
$$

[接続方程式と捩率零の同値性](#thm-aqg6-torsion-equation)の全成分条件を満たしません。曲率が零でも接続の変分は停留しない例です。
<!-- solution-end -->

<a id="ex-aqg6-b02"></a>

### 演習 AQG6-B2：四脚変分と計量変分

- Level: B

標準四脚 $e=(dt,dx,dy,dz)$ で $u^0=f\,dx,\ u^1=h\,dt$、他は零とする。$f,h$ は滑らかな内部台関数である。計量変分と計量が変わらない条件を求めよ。

<!-- solution-start -->
**詳細解答**

[四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric)の式を変分すると $a=0$ から $-f(dx\otimes dt+dt\otimes dx)$、$a=1$ から $h(dt\otimes dx+dx\otimes dt)$ が出ます。

従って $\delta g_{01}=\delta g_{10}=h-f$ のみが非零候補です。

$h=f$ なら零。

このとき内部変分行列は $A^0{}_1=A^1{}_0=f$、他は零で、$\eta A$ は反対称です。

[微小Lorentz変換の六自由度](../AQG4/index.md#prop-aqg4-infinitesimal)の条件に一致します。
<!-- solution-end -->

<a id="ex-aqg6-b03"></a>

### 演習 AQG6-B3：定曲率形の四脚方程式

- Level: B

捩率なし接続で $R^{ab}=K e^a\wedge e^b$（$K$ は定数）と仮定する。四脚変分から $K,\Lambda$ の関係を求め、計量側でも照合せよ。

<!-- solution-start -->
**詳細解答**

[独立変分の公式](#prop-aqg6-first-variation)で $v=0$ とすれば

$$
\delta S_P=\frac{K-\Lambda/3}{2\kappa}\int_U
\epsilon_{abcd}u^a\wedge e^b\wedge e^c\wedge e^d .
$$

$u^0=f e^0$、他は零とすると積分は $6\int_U f\mathrm{vol}_e$。非負の零でない内部台関数 $f$ なら正なので、停留条件は $K=\Lambda/3$ と同値です。

計量側では $R^a{}_{bmn}=K(\delta_m^a\eta_{bn}-\delta_n^a\eta_{bm})$。

[Ricci曲率・スカラー曲率の定義](../../GR/GR6/index.md#def-gr6-ricci-scalar)に従って第1・第3添字を縮約します。

$$
\operatorname{Ric}_{bn}
=K(\delta^a_a\eta_{bn}-\delta^a_n\eta_{ba})
=3K\eta_{bn}.
$$

さらに $\mathcal R_g=\eta^{bn}\operatorname{Ric}_{bn}=12K$ です。

[Einsteinテンソルの定義](../../GR/GR7/index.md#def-gr7-einstein-tensor)から $G_{bn}=(3K-6K)\eta_{bn}=-3K\eta_{bn}$。

[真空方程式との同値性](#thm-aqg6-vacuum-equivalence)により $(-3K+\Lambda)\eta_{bn}=0$ が必要十分です。例えば $b=n=1$ の成分から $K=\Lambda/3$ となり、同じ関係になります。
<!-- solution-end -->

<a id="ex-aqg6-b04"></a>

### 演習 AQG6-B4：向きの反転

- Level: B

$L=\operatorname{diag}(-1,1,1,1)$ で四脚と接続を変換する。固定された領域の向きに対して計量と形式で書いた作用はどう変化するか。

<!-- solution-start -->
**詳細解答**

$L^{\mathsf T}\eta L=\eta$ なので[四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric)から計量は不変です。

定数行列なので $\omega'=L\omega L^{-1}$、[曲率のゲージ共変性](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-gauge-transform)から $R'=LRL^{-1}$。

$L^{\mathsf T}\eta L=\eta$ から $L^{-1}\eta^{-1}=\eta^{-1}L^{\mathsf T}$ です。従って第2添字を上げた行列は $R'\eta^{-1}=L(R\eta^{-1})L^{\mathsf T}$ となり、成分では

$$
R'^{cd}=L^c{}_jL^d{}_kR^{jk}.
$$

四つの添字に $L$ が作用し、

$$
\epsilon_{abcd}L^a{}_iL^b{}_jL^c{}_kL^d{}_l
=(\det L)\epsilon_{ijkl}=-\epsilon_{ijkl}.
$$

宇宙項も同じ因子を持つので、同じ積分式を向き不適合な四脚にも形式的に適用すると、作用値は元の値の符号を反転したものになります。一方計量作用は変わりません。反転した四脚は向き適合条件を失い、[捩率なし接続での計量作用の復元](#prop-aqg6-reduced-action)の適用外です。
<!-- solution-end -->

<a id="ex-aqg6-c01"></a>

### 演習 AQG6-C1：静的時計係数の作用と停留条件

- Level: C

$x\in(1,2)$、$t,y,z\in(0,1)$ の標準向きの領域で $e=(x^2dt,dx,dy,dz)$ を取る。捩率なし接続と曲率を計算し、$\Lambda=0$ の作用を形式と計量の両方から求めよ。また真空の停留点か判定せよ。

<!-- solution-start -->
**詳細解答**

係数行列は $E=\operatorname{diag}(x^2,1,1,1)$ で、閉包近傍でも $x>0$ とできるので $\det E=x^2>0$ です。

まず $de^0=2x\,dx\wedge dt$ であり、他の外微分は零です。[四脚の捩率2形式](../AQG5/index.md#def-aqg5-torsion-form)の $T^0$ を消すには $\omega^0{}_1=2x\,dt$ と選べます。内部計量保存条件から $\omega^1{}_0=\omega^0{}_1$ とし、他は零とします。すなわち $K^0{}_1=K^1{}_0=1$ のみ非零の行列 $K$ を使った $\omega=2xKdt$ です。

$$
T^0=2x\,dx\wedge dt+2x\,dt\wedge dx=0,\qquad
T^1=2x\,dt\wedge x^2dt=0.
$$

残りも零なので[捩率なし接続の存在と一意性](../AQG5/index.md#thm-aqg5-torsion-free-connection)よりこれが唯一の接続です。

[曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula)に代入すると

$$
d\omega=2Kdx\wedge dt,\qquad
\omega\wedge\omega=4x^2K^2dt\wedge dt=0 .
$$

上付き二添字では $R^{01}=2dx\wedge dt=-2x^{-2}e^0\wedge e^1$、$R^{10}=-R^{01}$。

従って

$$
\epsilon_{abcd}e^a\wedge e^b\wedge R^{cd}
=4e^2\wedge e^3\wedge R^{01}=-8x^{-2}\mathrm{vol}_e .
$$

$\mathrm{vol}_e=x^2dt\wedge dx\wedge dy\wedge dz$ で各区間の長さは1なので、形式の作用は $-8/(4\kappa)=-2/\kappa$ です。

計量側では四脚成分 $R^{01}{}_{01}=-2/x^2$、$R^{10}{}_{10}=-2/x^2$ が二重縮約に寄与します。

[Ricci曲率・スカラー曲率の定義](../../GR/GR6/index.md#def-gr6-ricci-scalar)と[四脚形式と時空接続の対応](../AQG5/index.md#prop-aqg5-geometric-identification)より $\mathcal R_g=-4/x^2$。

別の検算として [静的lapse計量の曲率公式](../../GR/GR6/index.md#prop-gr6-static-lapse-ricci) に $N=x^2$ を代入すると、空間座標のLaplacianは $\Delta N=2$ なので $\mathcal R_g=-2\Delta N/N=-4/x^2$ となります。

[Einstein–Hilbert作用](../../GR/GR10/index.md#def-gr10-eh-action)に $c=1,\Lambda=0$ と体積密度 $x^2$ を代入すれば

$$
S_{\mathrm{EH}}=\frac1{2\kappa}\int_U
\left(-\frac4{x^2}\right)x^2\,d^4x
=-\frac2\kappa .
$$

形式の作用と一致します。

[非退化四脚のPalatini停留条件と真空Einstein方程式](#thm-aqg6-vacuum-equivalence)から捩率零に加えて $G_{\mu\nu}=0$ が必要です。縮約すれば $g^{\mu\nu}G_{\mu\nu}=\mathcal R_g-2\mathcal R_g=-\mathcal R_g$ ですが $\mathcal R_g=-4/x^2\ne0$。従って接続方程式を満たしても四脚方程式を満たさず、真空の停留点ではありません。
<!-- solution-end -->

## 7. 到達点

独立接続の変分から非退化四脚の下で捩率零が従い、接続を消去すれば計量作用と真空方程式を復元できました。内部方程式と境界の条件は別に扱う必要があります。次講では四脚の外積という形を一旦外して独立な2形式を導入し、曲率との積で作るBF理論の場の方程式を調べます。
