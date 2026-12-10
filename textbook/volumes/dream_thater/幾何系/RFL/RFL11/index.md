# RFL11 Shi導関数評価 I：局所化とBernstein法

## 1. 曲率の大きさから空間変動を制御したい

関数 $f(x)=\sin(Nx)$ の絶対値は1以下でも、導関数の最大絶対値は $N$ です。値の上界だけでは導関数は抑えられません。一方、熱方程式の解 $e^{-N^2t}\sin(Nx)$ では高周波ほど急速に減衰します。導関数の絶対値は $Ne^{-N^2t}$ 以下で、$t>0$ を固定すると周波数によらず抑えられます。

Ricci フローでも曲率の発展式に拡散が含まれます。曲率が有界なら、正の時刻における曲率の一次空間導関数を初期導関数に依存せず評価できます。これが本講で証明する Shi の一次評価です。高階導関数は次講で扱います。

以下、$M$ は滑らかな連結な閉 $n$ 次元多様体（コンパクトかつ境界なし、$n\ge2$）、$g(t)$ は $[0,T]$ 上の滑らかな [非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) とします。$T>0$ です。

[RFL3 の曲率発展式](../RFL3/index.md#thm-rfl3-moving-curvature) の4共変テンソル $P$ をここでは $\mathrm{Rm}$ と書きます。成分の符号・順序は $P_{ijkl}=g(R(e_i,e_j)e_l,e_k)$ です。[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) に従って、その縮約を $H$ と書きます。すなわち $H_{jl}=g^{ik}P_{ijkl}$ です。

固定座標の逆計量は $g^{ij}$ と書き、添字を一つ上げた成分は $H_i{}^b=g^{ba}H_{ia}$ です。添字は $1,\ldots,n$ を走り、繰り返す上下の添字は縮約します。固定座標で $\partial_t=\partial/\partial t$ は空間点と座標基底を固定した時間偏微分、$\nabla_i$ は第 $i$ 方向の共変微分です。正規直交枠での時間微分は第2節の $D_t$ と区別します。

すべてのノルムはその時刻の正規直交基底における全成分の二乗和の平方根です。特に第二外積空間上の行列のノルムではなく、4共変テンソルのノルムを使います。

$\nabla$ はその時刻の [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita)、$\Delta=g^{ab}\nabla_a\nabla_b$ は二階共変微分の縮約です。第一微分で増えた微分方向の添字も接続で微分するので、テンソルに対しても定義できます。

関数の [Riemann 勾配](../../GEO/GEO12/index.md#def-geo12-gradient) は計量で微分をベクトルに直したもの、[テンソル場の共変微分](../../GEO/GEO13/index.md#def-geo13-tensor-covariant-derivative) は入力添字を一つ増やす演算です。$\langle\cdot,\cdot\rangle$ は計量による内積を表します。次の非負関数を用います。

$$
u=|\mathrm{Rm}|^2,\qquad
v=|\nabla\mathrm{Rm}|^2,\qquad
w=|\nabla^2\mathrm{Rm}|^2.
$$

$L=\partial_t-\Delta$ は実関数に作用する演算とします。$C_n$ は次元だけに依存する正の定数で、評価の途中で大きくして構いません。

## 2. 曲率とその微分の二乗ノルム

曲率の発展式は曲率の二次式を含みます。その空間微分には曲率と一次導関数の積が生じます。ただし計量と接続が動くので、空間微分と時間微分を単純に交換することはできません。

<a id="prop-rfl11-norm-evolution"></a>

<!-- formal-statement-start -->
> **命題（曲率と一次導関数の発展不等式）**
>
> 滑らかな非正規化 Ricci フローに沿って、曲率とその一次・二次共変微分の計量ノルム二乗をそれぞれ $u,v,w$ とする。各時刻の共変微分の縮約を $\Delta$、実関数上の熱演算を $L=\partial_t-\Delta$ とする。
>
> このとき次元だけに依存する定数 $C_n>0$ が存在して

$$
Lu\le-2v+C_n u^{3/2},
$$

$$
Lv\le-2w+C_n\sqrt{u}\,v.
$$
<!-- formal-statement-end -->

### 証明の見取り図

ノルムの二乗に熱演算を作用させると、次の階数の微分の二乗に負符号が付きます。時間方向は [Ricci フローに沿う正規直交枠の輸送](../RFL3/index.md#prop-rfl3-moving-frame) で計量の変化を吸収し、空間方向の交換には [共変テンソルの曲率交換公式](../RFL3/index.md#prop-rfl3-covariant-commutator) を使います。

<!-- proof-start -->
### 証明

$m$ 共変テンソル $B$ の動く正規直交枠における成分の時間微分を $D_t B$ と書きます。[正規直交枠の輸送](../RFL3/index.md#prop-rfl3-moving-frame) では $de_i/dt=H^\sharp e_i$（$H^\sharp$ は $H$ の一添字を計量で上げた線形作用素）です。$B(e_{i_1},\ldots,e_{i_m})$ を時間微分すると、固定入力での微分と各入力の微分が一項ずつ生じます。これを固定座標成分に戻せば

$$
(D_tB)_{i_1\cdots i_m}
=\partial_tB_{i_1\cdots i_m}
+\sum_{s=1}^m H_{i_s}{}^b B_{i_1\cdots b\cdots i_m}.
$$

右辺の $b$ は $s$ 番目の添字を置き換えます。動く枠は常に正規直交なので $\partial_t|B|^2=2\langle D_tB,B\rangle$ です。空間では計量両立性から、各方向について内積の積の微分を二回適用すると

$$
\Delta|B|^2=2\langle\Delta B,B\rangle+2|\nabla B|^2.
$$

従って

$$
L|B|^2=2\langle D_t B-\Delta B,B\rangle-2|\nabla B|^2.
$$

[動く正規直交枠における曲率発展式](../RFL3/index.md#thm-rfl3-moving-curvature) は $D_t\mathrm{Rm}-\Delta\mathrm{Rm}=Q(\mathrm{Rm})$ と書けます。$Q$ は正規直交枠で曲率成分の積を有限個縮約した二次式です。一つの成分の絶対値はテンソル全体のノルム以下なので、積の各項は $|\mathrm{Rm}|^2$ 以下です。項数も成分数も次元で決まり、従って

$$
|Q(\mathrm{Rm})|\le C_n|\mathrm{Rm}|^2.
$$

ノルムの式へ $B=\mathrm{Rm}$ を代入し内積を評価すれば第一不等式です。

一次導関数について時間微分の交換を確認します。[Christoffel 係数](../../GEO/GEO13/index.md#def-geo13-christoffel) は固定座標で $\nabla_{\partial_i}\partial_j=\Gamma^b_{ij}\partial_b$ を満たす成分です。$A^b_{ij}=\partial_t\Gamma^b_{ij}$ とし、固定座標で [テンソル場の共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate) を使います。ここで $I=(i_1,\ldots,i_m)$、$I(s:b)$ は $s$ 番目だけを $b$ に変えた組です。座標表示を時間微分すると

$$
\partial_t(\nabla_i B)_I
=\nabla_i(\partial_tB)_I-\sum_s A^b_{i i_s}B_{I(s:b)}.
$$

空間微分の添字 $i$ も動く枠の入力であることに注意して $D_t$ の式を適用します。$\nabla_i(D_tB)$ では $H$ 自身にも微分が作用するので、差を取ると

$$
\begin{aligned}
(D_t\nabla B-\nabla D_tB)_{iI}
={}&H_i{}^b\nabla_bB_I\\
&-\sum_s A^b_{i i_s} B_{I(s:b)}\\
&-\sum_s (\nabla_i H_{i_s}{}^b)B_{I(s:b)}.
\end{aligned}
$$

[Ricci フローにおける変分公式](../RFL2/index.md#cor-rfl2-flow-variations) から $A^b_{ij}=-g^{ba}(\nabla_i H_{ja}+\nabla_j H_{ia}-\nabla_a H_{ij})$ です。

$H$ は曲率の縮約であり、計量両立性から $\nabla H$ も $\nabla\mathrm{Rm}$ の縮約になります。

成分ごとに有限和を評価すれば $|H|\le C_n|\mathrm{Rm}|$、$|A|+|\nabla H|\le C_n|\nabla\mathrm{Rm}|$ です。よって $B=\mathrm{Rm}$ の場合、上の交換差のノルムは $C_n|\mathrm{Rm}||\nabla\mathrm{Rm}|$ 以下です。

空間微分の交換では、一点の正規直交基底で共変微分の添字をすべて含めて

$$
\begin{aligned}
(\nabla\Delta B-\Delta\nabla B)_{iI}
={}&\sum_a([\nabla_i,\nabla_a]\nabla B)_{aI}\\
&+\sum_a\nabla_a([\nabla_i,\nabla_a]B)_I .
\end{aligned}
$$

これは $\nabla_i\nabla_a\nabla_a B$ に対して、外側二つの添字を交換し、次に内側二つを交換した式です。縮約は計量両立性により微分を通過します。

[共変テンソルの曲率交換公式](../RFL3/index.md#prop-rfl3-covariant-commutator) を第一項では $m+1$ 共変テンソル $\nabla B$ に、第二項では $m$ 共変テンソル $B$ に適用します。

第一項は曲率と $\nabla B$ の縮約、第二項は積の微分により $\nabla\mathrm{Rm}$ と $B$ の縮約、および曲率と $\nabla B$ の縮約になります。$B=\mathrm{Rm}$ ならすべて同じ型の上界 $C_n|\mathrm{Rm}||\nabla\mathrm{Rm}|$ を持ちます。

以上を

$$
\begin{aligned}
(D_t-\Delta)\nabla\mathrm{Rm}
={}&\nabla Q(\mathrm{Rm})\\
&+(D_t\nabla-\nabla D_t)\mathrm{Rm}\\
&+(\nabla\Delta-\Delta\nabla)\mathrm{Rm}
\end{aligned}
$$

へ代入します。$Q$ の縮約に使う計量と逆計量は共変微分すると0です。二次式 $Q$ の各積を微分すると片方だけが一次導関数に変わるため $\nabla Q$ のノルムも同じ上界を持ちます。従って

$$
|(D_t-\Delta)\nabla\mathrm{Rm}|
\le C_n|\mathrm{Rm}||\nabla\mathrm{Rm}|.
$$

ノルムの式に $B=\nabla\mathrm{Rm}$ を代入し、内積の絶対値をノルムの積で抑えれば第二不等式を得ます。
<!-- proof-end -->

丸い球面の定数倍解では曲率テンソルがその時刻の計量の積で表されます。係数は空間で一定であり $\nabla g=0$ なので $v=w=0$。一次導関数の不等式の両辺は0になります。

## 3. 時間を掛けて初期導関数を消す

曲率上界 $|\mathrm{Rm}|\le K$、$K>0$ を仮定します。$v$ に時刻 $t$ を掛ければ、初期時刻の値は導関数の大きさによらず0です。しかし $L(tv)=v+tLv$ には正の $v$ が生まれます。これを第2節の $Lu$ の負の項で打ち消します。このように複数の微分量を組み合わせて [時間依存計量上のスカラー最大値原理](../RFL7/index.md#thm-rfl7-scalar-maximum) を適用するのが本講の Bernstein 法です。

<a id="thm-rfl11-global-first"></a>

<!-- formal-statement-start -->
> **定理（Shi の一次導関数評価：閉多様体）**
>
> 閉多様体上の滑らかな非正規化 Ricci フローが $[0,T]$ で全点において $|\mathrm{Rm}|\le K$ を満たすとする。ノルムは時刻ごとの計量による全テンソルノルムとする。$K>0$ なら次元だけに依存する定数 $C_n$ により

$$
|\nabla\mathrm{Rm}|^2\le C_n K^2/t
\qquad(0<t\le\min(T,1/K)).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[曲率と一次導関数の発展不等式](#prop-rfl11-norm-evolution) から $Lu\le-2v+cK^3$、$Lv\le-2w+cKv$ を得ます。$c>0$ は両方の不等式に共通な次元定数です。$F=tv+A u$、$A=1+c$ と置きます。

$$
LF\le (1+cKt-2A)v-2tw+AcK^3.
$$

$Kt\le1$ では $1+cKt-2A\le-(1+c)$ なので $LF\le AcK^3$ です。初期には $F(0)=Au(0)\le AK^2$。そこで

$$
G=F-AK^2-AcK^3t
$$

と置くと $LG\le0$、$G(0)\le0$ です。[時間依存計量上のスカラー最大値原理](../RFL7/index.md#thm-rfl7-scalar-maximum) を係数0として適用します。閉多様体上で滑らかであるため条件を満たし、$G\le0$ です。$Au\ge0$ と $Kt\le1$ から

$$
tv\le F\le A(1+c)K^2.
$$

正の $t$ で割れば結論です。
<!-- proof-end -->

例えば $K=4$ ならこの評価を直接適用できる時刻は $t\le1/4$ です。$t=1/16$ では $v\le256 C_n$ です。後の時刻にも、長さが $1/K$ 以下の時間区間へ始点を移して同じ議論を使えます。$K=0$ の場合は曲率が恒等的に0なので導関数も0です。

## 4. 一部分だけで曲率が有界な場合

全空間ではなく、ある点の周囲だけで $|\mathrm{Rm}|\le K$ が分かっている状況を考えます。その領域の外では上の計算を利用できないため、内部で1、外側で0になる関数を掛けて最大値を領域内部に閉じ込めます。

距離を使う場合は関数そのものが滑らかでないことがあります。そこで各点で元の関数以下であり、その点で一致する滑らかな関数を下側支持関数として使います。

<a id="def-rfl11-local-cutoff"></a>

<!-- formal-statement-start -->
> **定義（局所評価用の切り落とし関数）**
>
> 時間依存 Riemann 計量上で連続な実関数 $\phi$ が $0\le\phi\le1$ を満たすとする。ある定数 $D\ge0$ に対し、$\phi>0$ の各点で下側支持関数 $\phi_{\mathrm{loc}}$ が存在し（近傍で $\phi_{\mathrm{loc}}\le\phi$、接点で等号）、空間二階・時間一階まで連続微分可能で、その点で

$$
(\partial_t-\Delta)\phi_{\mathrm{loc}}\le D,\qquad
|\nabla\phi_{\mathrm{loc}}|^2/\phi_{\mathrm{loc}}\le D
$$

> であるとき、この $\phi$ を定数 $D$ の局所評価用の切り落とし関数とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl11-local-cutoff -->
**定義の確認**

例えば静止した1次元 Euclid 空間で $|x|\le1$ なら $\phi=(1-x^2)^4$、外で0とします。ここでプライムは $x$ による常微分です。標準計量 $dx^2$ では勾配の成分は $\phi'$、Laplace 作用素は $\phi''$ なので、定義の二つの微分条件を通常の微分で判定できます。内側では $\phi'=-8x(1-x^2)^3$ であり、

$$
|\phi'|^2/\phi=64x^2(1-x^2)^2\le64.
$$

さらに積の微分により

$$
\phi''=-8(1-x^2)^3+48x^2(1-x^2)^2.
$$

$x=\pm1$ では値・一階・二階微分がすべて0となり、外側の零関数と接続しても二階連続微分可能です。$0\le1-x^2\le1$ なので値は0以上1以下。関数自体を下側支持関数に選べば接点での等号も満たします。時間に依存しないため $L\phi=-\phi''\le8$ です。商の評価は $\phi>0$、つまり $|x|<1$ だけで必要であり、従って両条件を $D=64$ で満たします。
<!-- definition-example-end -->

この例は中心で1ですが、次節では小さい球全体で1となるものを作ります。

局所化では線形な $tv+Au$ に切り落とし関数を掛けただけでは、最大点で現れる正の交差項を吸収しにくくなります。そこで曲率と導関数の積を使い、導関数の二乗 $v^2$ に負符号を作ります。

<a id="lem-rfl11-bernstein-product"></a>

<!-- formal-statement-start -->
> **補題（局所 Bernstein 積の不等式）**
>
> 滑らかな Ricci フローの領域で $|\mathrm{Rm}|\le K$、$K>0$ とする。曲率の計量ノルム二乗を $u$、一次共変微分の計量ノルム二乗を $v$ とする。熱演算を $L=\partial_t-\Delta$ とし、$a=32$ とする。
>
> $F=(aK^2+u)v$ と置けば、次元定数 $c_n>0$ により

$$
LF\le -\frac{F^2}{(a+1)^2K^4}+c_nKF.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

計量両立性で $\nabla u=2\langle\nabla\mathrm{Rm},\mathrm{Rm}\rangle$、$\nabla v=2\langle\nabla^2\mathrm{Rm},\nabla\mathrm{Rm}\rangle$ です。よって

$$
|\nabla u|\le2K\sqrt v,\qquad
|\nabla v|\le2\sqrt{vw}.
$$

積の微分から

$$
LF=(aK^2+u)Lv+vLu-2\langle\nabla u,\nabla v\rangle.
$$

[曲率と一次導関数の発展不等式](#prop-rfl11-norm-evolution) により、最後の項の絶対値を $8Kv\sqrt w$ で抑えて

$$
LF\le-2(aK^2+u)w-2v^2+cKF+cK^3v+8Kv\sqrt w.
$$

非負な平方 $(\sqrt a K\sqrt w-4v/\sqrt a)^2$ を展開すると

$$
8Kv\sqrt w\le aK^2 w+16v^2/a.
$$

$a=32$ で $-2+16/a=-3/2\le-1$、残る $w$ の係数は非正です。また $F\ge aK^2v$ なので $cK^3v\le(c/a)KF$ です。従って $LF\le-v^2+c_nKF$。最後に $u\le K^2$ から $F\le(a+1)K^2v$、ゆえに $v^2\ge F^2/((a+1)^2K^4)$ です。負符号を保って代入すると結論です。
<!-- proof-end -->

$K=1$、$u=1/2$、$v=4$ なら $F=130$ です。$F/33\le v\le F/32$ が成立し、負の項は $-130^2/33^2$ となります。$F$ が大きいほど負の二次項が線形項より強くなることが最大値評価の鍵です。

<a id="prop-rfl11-cutoff-maximum"></a>

<!-- formal-statement-start -->
> **命題（切り落とし関数による一次導関数評価）**
>
> 閉多様体上の滑らかな Ricci フローを $[0,T]$ で考える。定数 $D$ の [局所評価用の切り落とし関数](#def-rfl11-local-cutoff) $\phi$ があり、$\phi>0$ の領域で曲率の計量ノルムが $K>0$ 以下であるとする。すなわち各正の点で下側支持関数が存在して

$$
L\phi_{\mathrm{loc}}\le D,\qquad
|\nabla\phi_{\mathrm{loc}}|^2/\phi_{\mathrm{loc}}\le D
$$

> を満たす。ここで $L=\partial_t-\Delta$ とする。このとき次元だけに依存する定数 $C_n$ により、$\phi(x,t)=1$ かつ $0<t\le T$ なら

$$
|\nabla\mathrm{Rm}(x,t)|^2
\le C_n K^2(1/t+K+D).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

評価したい時刻 $s\in(0,T]$ で区間を $[0,s]$ に制限します。[局所 Bernstein 積の不等式](#lem-rfl11-bernstein-product) の $F$ を全多様体上で定義し、$J=t\phi F$ を考えます。連続なのでコンパクトな時空間上で最大値を取ります。最大値が0なら $\phi=1$ の正時刻で $v=0$ です。

最大値が正なら接点 $(q,\tau)$ は $\tau>0$、$\phi>0$、$F>0$ を満たします。下側の滑らかな関数 $\phi_{\mathrm{loc}}$ を選ぶと $J_{\mathrm{loc}}=t\phi_{\mathrm{loc}}F$ は近傍で $J$ 以下、接点で等しいので同じ点で局所最大です。以下の式はこの接点で評価し、$\phi_{\mathrm{loc}}$ を $\phi$ と略記します。

空間勾配が0なので $\phi\nabla F=-F\nabla\phi$。時間微分は空間点 $q$ を固定して取ります。$\tau<s$ なら時間方向の微分は0、$\tau=s$ なら左からの差商が非負です。空間方向の二階共変微分は最大点で任意の方向の二次形式が非正なので、その計量によるトレースである Laplace 作用素は非正です。[時間依存計量上のスカラー最大値原理](../RFL7/index.md#thm-rfl7-scalar-maximum) の証明と同じ点での符号判定から

$$
\begin{aligned}
0\le LJ_{\mathrm{loc}}
={}&\phi F+\tau\phi LF+\tau F L\phi\\
&-2\tau\langle\nabla\phi,\nabla F\rangle\\
\le{}&\phi F+\tau\phi LF+3\tau DF.
\end{aligned}
$$

最後の係数3は $L\phi\le D$ と交差項 $2\tau F|\nabla\phi|^2/\phi\le2\tau DF$ の和です。[局所 Bernstein 積の不等式](#lem-rfl11-bernstein-product) を代入すると

$$
0\le\phi F+c_nK\tau\phi F+3\tau DF
-\frac{\tau\phi F^2}{(a+1)^2K^4}.
$$

ここで正の $\tau\phi$ を掛け、$J=\tau\phi F$ を使えば

$$
0\le J(\phi+c_nK\tau\phi+3D\tau)
-\frac{J^2}{(a+1)^2K^4}.
$$

$J>0$ で割り $\phi\le1$、$\tau\le s$ を使うと最大値は

$$
J\le(a+1)^2K^4(1+c_nKs+3Ds).
$$

時刻 $s$ に $\phi(x,s)=1$ なら $J(x,s)=sF(x,s)\ge saK^2v(x,s)$ です。最大値の上界を代入し $saK^2$ で割れば結論です。
<!-- proof-end -->

この命題は空間境界に条件を課す代わりに $\phi=0$ の場所では $J=0$ とすることで、正の最大点を曲率上界が使える領域へ限定しています。

## 5. 動く距離球上で切り落とし関数を作る

$g(t)$ の [Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance) を $d_t$ と書きます。中心 $p$ を固定し、半径 $r>0$ の開球を各時刻の距離で作ります。曲率上界はすべての時刻についてこの球の内部だけで成立すれば十分です。

[切断点集合の外での距離の滑らかさ](../../RCG/RCG2/index.md#thm-rcg2-distance-regularity) で学んだように、距離は最短測地線が複数ある点などで滑らかでなくなることがあります。ここで必要なのは距離関数の全域での二階微分ではなく、距離に上から接する滑らかな関数です。距離を減少する切り落とし関数に代入するので、上側の距離評価は下側の切り落とし関数を作ります。

<a id="lem-rfl11-distance-support"></a>

<!-- formal-statement-start -->
> **補題（動く距離の滑らかな上側評価）**
>
> 連結な閉多様体上の滑らかな Ricci フローで、時刻 $t_0$ の中心 $p$ から点 $q$ までの距離を $\ell>0$ とする。その時刻に一本の最短

測地線に沿って曲率の計量ノルムが $K\ge0$ 以下とする。
>
> 時刻 $t$ の距離を $d_t$ と書く。近傍で $d_t(p,x)$ 以上、$(q,t_0)$ で等しい滑らかな関数 $\rho(x,t)$ が存在し、その点で

$$
|\nabla\rho|=1,\qquad
\partial_t\rho\ge -nK\ell,
$$

$$
\Delta\rho\le (n-1)(1/\ell+K\ell/3)
$$

> が成立する。空間微分は $g(t_0)$ で測る。
<!-- formal-statement-end -->

### 証明の見取り図

最短測地線を基準曲線とし、終点を近傍へ動かす曲線族を作ります。各曲線のエネルギーから距離の上界を得ます。基準測地線でエネルギーを終点の座標について一回・二回微分することにより、この上界の勾配と Laplace 作用素を直接計算します。切断点を除外する必要がないのは、曲線族が最短であることを基準曲線にしか要求しないためです。

<!-- proof-start -->
### 証明

連結な閉多様体は完備であり、[Hopf–Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により最短測地線が存在します。

時刻 $t_0$ の単位速度最短測地線 $\gamma:[0,\ell]\to M$ を選びます。以下で $\gamma'(b)=d\gamma/db$ は曲線パラメータ $b$ による速度で、フロー時刻 $t$ の微分とは異なります。

$q$ で $\gamma'$ を第一ベクトルとする正規直交基底 $e_i$ を取り、添字 $i$ は1から $n$ を走るとします。

測地線に沿って [平行移動](../../GEO/GEO13/index.md#def-geo13-parallel-transport) した場を $E_i(b)$ と書きます。$b$ は曲線のパラメータです。$D_b$ は曲線に沿う共変微分を表します。

$q$ の近傍を時刻 $t_0$ の[正規座標](../../GEO/GEO14/index.md#def-geo14-normal-coordinates) で $x=\exp_q(\sum_i z_i e_i)$ と表示します。[指数写像の原点での性質](../../GEO/GEO14/index.md#prop-geo14-exp-smooth-origin) により原点での微分は恒等写像なので十分小さい近傍ではこの表示が一意です。曲線族を

$$
\gamma_z(b)=\exp_{\gamma(b)}\left(\frac b\ell\sum_i z_i E_i(b)\right)
$$

とします。ここで指数写像はすべて $g(t_0)$ で固定しています。始点は $p$、終点は $x$、$z=0$ では $\gamma$ です。時間変化する計量で、曲線速度のノルム二乗の半分を積分したエネルギーを測り

$$
\mathcal E(z,t)=\frac12\int_0^\ell|\gamma_z'(b)|_{g(t)}^2\,db,\qquad
\rho(x,t)=\sqrt{2\ell\mathcal E(z,t)}
$$

と置きます。基準点で $\mathcal E=\ell/2>0$ なので近傍で滑らかです。距離は曲線長以下です。連続実関数の空間で内積を $\langle f,h\rangle=\int_0^\ell f(b)h(b)\,db$ とし、[Cauchy–Schwarz 不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) を $f=|\partial_b\gamma_z|_{g(t)}$ と定数関数 $h=1$ に適用すると

$$
\left(\int_0^\ell |\partial_b\gamma_z|_{g(t)}\,db\right)^2
\le \ell\int_0^\ell |\partial_b\gamma_z|_{g(t)}^2\,db
=2\ell\mathcal E.
$$

よって $\rho\ge d_t(p,x)$、基準点では等号です。

時間微分では曲線自体は固定です。$\partial_tg=-2H$ を代入し

$$
\partial_t\mathcal E(0,t_0)
=-\int_0^\ell H(\gamma',\gamma')\,db.
$$

[断面曲率の定義](../../GEO/GEO16/index.md#def-geo16-sectional-curvature) では直交単位ベクトル $U,V$ の張る平面の曲率は $g(R(U,V)V,U)$ です。この値はその枠での曲率テンソルの一成分なので絶対値は $K$ 以下です。$E_1=\gamma'$ と [Ricci 曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) から

$$
H(\gamma',\gamma')=\sum_{i=2}^n g(R(E_i,\gamma')\gamma',E_i)
$$

であり、絶対値は $(n-1)K\le nK$ です。$\rho=\ell$ で $\partial_t\rho=(\ell/\rho)\partial_t\mathcal E$ ですから $\partial_t\rho\ge-nK\ell$ です。

空間方向 $z_i$ に関する変分ベクトル場は $V_i(b)=(b/\ell)E_i(b)$。 [エネルギーの第一変分公式](../../GEO/GEO17/index.md#thm-geo17-first-variation-energy) の境界項は始点で0、終点で $\langle e_i,\gamma'(\ell)\rangle$、内部項は測地線なので0です。ここで $\delta_{i1}$ は $i=1$ なら1、それ以外なら0です。

$$
\partial_{z_i}\mathcal E(0,t_0)=\delta_{i1}.
$$

$\rho^2=2\ell\mathcal E$ を固定した時刻で $z_i$ により微分すると $\partial_{z_i}\rho=(\ell/\rho)\partial_{z_i}\mathcal E$。接点では $\rho=\ell$ なので $\partial_{z_i}\rho=\delta_{i1}$ です。[Riemann 勾配の定義](../../GEO/GEO12/index.md#def-geo12-gradient) と [正規座標の性質](../../GEO/GEO14/index.md#thm-geo14-normal-coordinate-properties) から、接点の計量成分は $g_{ij}=\delta_{ij}$ であり $|\nabla\rho|^2=\sum_i(\partial_{z_i}\rho)^2=1$ となります。

エネルギーの二階微分では終点が固定されていないことに注意します。$D_{z_i}$ は曲線族の $z_i$ 方向に沿う共変微分で、$V_i$ は変分面上ではその方向の速度場を表します。第一変分公式の境界項をもう一度微分すると、基準曲線では

$$
[\langle D_{z_i}V_i,\gamma'\rangle
+\langle V_i,D_bV_i\rangle]_0^\ell
$$

が現れます。始点・終点の $z_i$ 方向の曲線はそれぞれ定点・測地線なので第一項は0です。内部項の微分には [変分方向と曲線方向の共変微分の交換](../../GEO/GEO17/index.md#lem-geo17-variation-commutation) を用います。変分面で $T=\partial_b\gamma_z$ と置くと、捩率ゼロから $D_{z_i}T=D_b V_i$、曲率交換から

$$
D_{z_i}D_b T=D_b D_{z_i}T+R(V_i,T)T
=D_b^2 V_i+R(V_i,T)T.
$$

基準曲線では $D_bT=0$ なので、内部項の微分で $D_{z_i}V_i$ と $D_bT$ の内積は消えます。残る内部項は

$$
-\int_0^\ell\langle V_i,D_b^2 V_i+
R(V_i,\gamma')\gamma'\rangle\,db.
$$

部分積分で境界の $\langle V_i,D_bV_i\rangle$ が相殺し、

$$
\partial_{z_i}^2\mathcal E
=\int_0^\ell (|D_b V_i|^2-
\langle R(V_i,\gamma')\gamma',V_i\rangle)\,db .
$$

$D_bV_i=E_i/\ell$ なので第一項の積分は $1/\ell$。$i=1$ では曲率項が0、$i\ge2$ では曲率下界 $-K$ により負の曲率項の積分は高々 $\int_0^\ell Kb^2/\ell^2\,db=K\ell/3$ です。

[正規座標の性質](../../GEO/GEO14/index.md#thm-geo14-normal-coordinate-properties) により原点では計量は単位行列、接続係数は0です。従って空間 Laplace 作用素は $z_i$ による二階偏微分の和です。$\rho^2=2\ell\mathcal E$ の一階微分をさらに $z_i$ で微分すると

$$
\rho\,\partial_{z_i}^2\rho+(\partial_{z_i}\rho)^2
=\ell\,\partial_{z_i}^2\mathcal E.
$$

基準点で $\rho=\ell$、$\partial_{z_i}\rho=\partial_{z_i}\mathcal E$ を代入すれば

$$
\partial_{z_i}^2\rho
=\partial_{z_i}^2\mathcal E
-\frac{(\partial_{z_i}\mathcal E)^2}{\ell}.
$$

$i=1$ の項は $1/\ell-1/\ell=0$。他の $n-1$ 項を合計すれば主張の Laplace 上界が成立します。
<!-- proof-end -->

Euclid 空間で $K=0$ ならこの計算は $\Delta d=(n-1)/\ell$ という等号になります。曲線族は直線の終点を動かしたものに一致し、上側評価が実際の距離そのものになります。

<a id="thm-rfl11-local-first"></a>

<!-- formal-statement-start -->
> **定理（Shi の一次導関数評価：動く距離球）**
>
> 連結な閉 $n$ 次元多様体上の滑らかな非正規化 Ricci フローを $[0,T]$ で考える。時刻 $t$ の計量による距離を $d_t$ とする。
>
> 中心 $p$、半径 $r>0$、定数 $K>0$ を取る。
>
> 各時刻の開距離球 $d_t(p,x)<r$ 上で曲率の計量ノルムが $K$ 以下であると仮定する。このとき次元定数 $C_n$ により

$$
|\nabla\mathrm{Rm}(x,t)|^2
\le C_n K^2(1/t+K+r^{-2})
$$

> が $0<t\le T$、$d_t(p,x)\le r/2$ で成立する。
<!-- formal-statement-end -->

### 証明の見取り図

距離の外側の帯だけで関数を減少させます。その帯では距離が0から離れているため、第5節の上側評価の $1/\ell$ を $2/r$ で抑えられます。曲率上界から時間微分も評価し、切り落とし関数の微分条件を確認します。

<!-- proof-start -->
### 証明

実変数 $s$ に対し $\psi(s)$ を $s\le1/2$ で1、$s\ge1$ で0、その間は $h=2s-1$ として

$$
\psi(s)=1-10h^3+15h^4-6h^5
$$

と置きます。$h$ による第一導関数は $-30h^2(1-h)^2$、第二導関数は $-60h(1-h)(1-2h)$ です。以下のプライムは $s$ による常微分です。$dh/ds=2$ なので

$$
\psi'(s)=-60h^2(1-h)^2,\qquad
\psi''(s)=-240h(1-h)(1-2h).
$$

両端で値が1と0、第一・第二導関数が0なので全体で二階連続微分可能です。$0\le\psi\le1$ で非増加、導関数は有界です。

$\chi=\psi^2$ と置くと $\chi'\le0$、$\chi''$ は有界であり、$\chi>0$ では

$$
(\chi')^2/\chi=4(\psi')^2\le C
$$

となります。ここで $C$ は固定した多項式だけから決まる定数です。$\phi(x,t)=\chi(d_t(p,x)/r)$ と置きます。閉多様体の滑らかな計量族では距離は空間と時間に連続です。実際、近い時刻では全点で計量の比が1に近く、曲線長に同じ比較が成立するため距離にも成立します。$\phi>0$ なら距離は $r$ 未満、曲率上界が成立します。

距離が $r/2$ 未満なら近傍で $\phi=1$ なので微分条件を満たします。距離 $\ell$ が $r/2\le\ell<r$ の場合、最短測地線上の各点は中心からの距離が $\ell$ 以下で球内にあります。

[動く距離の滑らかな上側評価](#lem-rfl11-distance-support) を適用して $\rho$ を得ます。$\chi$ は非増加なので $\phi_{\mathrm{loc}}=\chi(\rho/r)$ は $\phi$ 以下で接点では等しいです。接点で

$$
|\nabla\phi_{\mathrm{loc}}|^2/\phi_{\mathrm{loc}}
=\frac{(\chi')^2}{r^2\chi}|\nabla\rho|^2
\le C/r^2 .
$$

連鎖律を時間と空間に分けると、$\partial_t\phi_{\mathrm{loc}}=(\chi'/r)\partial_t\rho$、空間の二階共変微分を縮約すると

$$
\Delta\phi_{\mathrm{loc}}=\frac{\chi'}r\Delta\rho+\frac{\chi''}{r^2}|\nabla\rho|^2.
$$

従って

$$
L\phi_{\mathrm{loc}}
=\frac{\chi'}r L\rho-\frac{\chi''}{r^2}|\nabla\rho|^2.
$$

$\ell\ge r/2$、$\ell<r$ から補題の下界は

$$
L\rho\ge -nKr-(n-1)(2/r+Kr/3).
$$

$\chi'\le0$ なのでこの下界を掛けると上界になります。$|\nabla\rho|=1$ と導関数の有界性を使い

$$
L\phi_{\mathrm{loc}}\le C_n(K+r^{-2}).
$$

従って [切り落とし関数による一次導関数評価](#prop-rfl11-cutoff-maximum) の条件を $D=C_n(K+r^{-2})$ で満たします。小さい球 $d_t(p,x)\le r/2$ では $\phi=1$ なので結論が得られます。
<!-- proof-end -->

$K=4$、$r=1/2$、$t=1/16$ なら、時間・曲率・空間の三項はそれぞれ $16,4,4$ です。従って $v\le384C_n$。半径を小さくすると、切り落とし関数の変化が急になり $r^{-2}$ の負担が増えます。

[RFL1 の放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) によって計量を $\lambda>0$ 倍、時間を $\lambda$ 倍すると、曲率ノルムは $\lambda^{-1}$ 倍、一次導関数ノルムは $\lambda^{-3/2}$ 倍です。実際、定数倍では接続が同じで4共変曲率テンソルは $\lambda$ 倍、5共変の一次導関数のノルム二乗は逆計量5個から $\lambda^{-5}\lambda^2=\lambda^{-3}$ 倍となります。

右辺も $K^2$ が $\lambda^{-2}$ 倍、括弧内三項が $\lambda^{-1}$ 倍で一致します。

## 6. 演習

<a id="ex-rfl11-a01"></a>

### RFL11-A01 拡散と周波数
- Level: A

$N>0$ を実数として $f(x,t)=e^{-N^2t}\sin(Nx)$ が熱方程式を満たすことを確かめ、$t>0$ で $N e^{-N^2t}$ の最大値を求めよ。

<!-- solution-start -->
$\partial_t f=-N^2 f$、$\partial_x^2 f=-N^2 f$ なので一致します。$\partial_x f=N e^{-N^2t}\cos(Nx)$ です。$g(N)=Ne^{-N^2t}$ と置くと

$$
g'(N)=e^{-N^2t}(1-2N^2t).
$$

正から負へ変わる点は $N=(2t)^{-1/2}$ だけです。そこでの値は $(2et)^{-1/2}$ で、両端の極限は0です。従って導関数の二乗は $1/(2et)$ 以下です。
<!-- solution-end -->

<a id="ex-rfl11-a02"></a>

### RFL11-A02 時間重み
- Level: A

非負の滑らかな関数 $u,v,w$ が $Lu\le-2v+cK^3$、$Lv\le-2w+cKv$ を満たすとする。ここで $L=\partial_t-\Delta$、$K=2$、$c=3$ である。$F=tv+4u$ の発展上界を $0\le t\le1/2$ で求めよ。

<!-- solution-start -->
積の微分から

$$
LF\le(1+6t-8)v-2tw+4\cdot3\cdot8.
$$

$t\le1/2$ では係数は $-4$ 以下なので $LF\le-4v-2tw+96\le96$ です。時間重みが生む正の $v$ を $4Lu$ の負の項が吸収しています。
<!-- solution-end -->

<a id="ex-rfl11-a03"></a>

### RFL11-A03 交差項の吸収
- Level: A

$K=2$、$v=3$、$w=4$ とする。$8Kv\sqrt w$ と $32K^2w+v^2/2$ を計算し、後者が前者以上であることを確かめよ。

<!-- solution-start -->
左は $8\cdot2\cdot3\cdot2=96$。右は $32\cdot4\cdot4+9/2=516.5$ です。[局所 Bernstein 積の不等式](#lem-rfl11-bernstein-product) で用いた平方の展開では、右と左の差は

$$
(\sqrt{32}K\sqrt w-4v/\sqrt{32})^2
$$

です。数値でも $516.5-96=420.5\ge0$ になります。
<!-- solution-end -->

<a id="ex-rfl11-a04"></a>

### RFL11-A04 切り落とし関数の勾配
- Level: A

第5節の $\psi$ について $s=3/4$ で $\psi,\psi',\chi$ および $(\chi')^2/\chi$ を求めよ。

<!-- solution-start -->
$h=1/2$ を代入して

$$
\psi=1-10/8+15/16-6/32=1/2.
$$

$dh/ds=2$ なので $\psi'=-60h^2(1-h)^2=-15/4$。$\chi=1/4$、$\chi'=2\psi\psi'=-15/4$ です。従って

$$
(\chi')^2/\chi=(225/16)/(1/4)=225/4.
$$

平方を用いることで $\chi$ が0に近づいても商を $4(\psi')^2$ として抑えられます。
<!-- solution-end -->

<a id="ex-rfl11-b01"></a>

### RFL11-B01 交差項の符号
- Level: B

$t>0$、$\phi,F\ge0$ とし、空間二階まで微分できる $J=t\phi F$ が正の空間最大値を取る点を考える。積の熱演算の交差項が非負になり得ることを示し、$|\nabla\phi|^2/\phi\le D$ のもとでその上界を求めよ。

<!-- solution-start -->
$t>0$、$\phi>0$ なので $\phi\nabla F+F\nabla\phi=0$ から $\nabla F=-F\nabla\phi/\phi$ です。従って交差項は

$$
-2t\langle\nabla\phi,\nabla F\rangle
=2tF|\nabla\phi|^2/\phi\ge0.
$$

仮定より $2tDF$ 以下です。さらに $tF L\phi\le tDF$ があるなら二項で $3tDF$ 以下です。交差項が負だと仮定して捨てると [切り落とし関数による一次導関数評価](#prop-rfl11-cutoff-maximum) の証明が成立しません。
<!-- solution-end -->

<a id="ex-rfl11-b02"></a>

### RFL11-B02 時間微分と距離
- Level: B

時刻 $t_0$ に $H=\kappa g$ が最短測地線上で成立し、$\kappa$ はその曲線上で一定とする。第5節の [動く距離の滑らかな上側評価](#lem-rfl11-distance-support) で構成した $\rho$ の時間微分を求め、$\kappa>0$ と $\kappa<0$ での符号を説明せよ。

<!-- solution-start -->
曲線は時刻 $t_0$ に単位速度で、長さを $\ell$ とします。固定した曲線で計量だけを変えるため

$$
\partial_t\mathcal E
=\frac12\int_0^\ell(-2\kappa)db=-\kappa\ell.
$$

$\rho=\ell$ の点で $\partial_t\rho=(\ell/\rho)\partial_t\mathcal E=-\kappa\ell$ です。この曲線方向の Ricci 曲率が正（$\kappa>0$）なら負、負（$\kappa<0$）なら正です。これは [動く距離の滑らかな上側評価](#lem-rfl11-distance-support) で時間微分の下界を必要とする理由です。一般の点で距離自体が時間微分可能だと仮定してはいません。
<!-- solution-end -->

<a id="ex-rfl11-b03"></a>

### RFL11-B03 距離の上側評価の半径方向
- Level: B

第5節の [動く距離の滑らかな上側評価](#lem-rfl11-distance-support) で構成した曲線族で曲線のパラメータを $b$ とし、$V_1(b)=(b/\ell)\gamma'(b)$ とする。エネルギーと $\rho$ の $z_1$ 方向の二階微分を計算せよ。またこの方向を他の方向と同じ上界で数えると何が失われるか説明せよ。

<!-- solution-start -->
$\gamma'$ は平行なので $D_bV_1=\gamma'/\ell$、曲率の反対称性により $R(V_1,\gamma')=0$ です。[動く距離の滑らかな上側評価](#lem-rfl11-distance-support) のエネルギーの二階微分の計算から

$$
\partial_{z_1}^2\mathcal E=\int_0^\ell\ell^{-2}db=1/\ell.
$$

第一微分は1です。平方根の連鎖律で

$$
\partial_{z_1}^2\rho=1/\ell-1/\ell=0.
$$

半径方向は距離の二階変化に寄与しません。これを含めて粗く数えれば次元定数を大きくして評価することはできますが、平坦な場合に正確な係数 $n-1$ が得られません。
<!-- solution-end -->

<a id="ex-rfl11-b04"></a>

### RFL11-B04 スケールの整合
- Level: B

計量を $\lambda$ 倍して時刻を $\lambda$ 倍する。曲率ノルム二乗と一次導関数ノルム二乗の倍率をそれぞれ求め、局所評価の右辺の倍率と照合せよ。

<!-- solution-start -->
[RFL1 の放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) では接続が不変で、添字を下げた曲率は $\lambda$ 倍です。4共変テンソルのノルム二乗では逆計量が4個あるため倍率は $\lambda^2\lambda^{-4}=\lambda^{-2}$。一次導関数も成分は $\lambda$ 倍で、逆計量は5個なので倍率は $\lambda^{-3}$ です。

半径は $\sqrt\lambda r$、時刻は $\lambda t$、上界は $K/\lambda$ へ変わります。[Shi の一次導関数評価：動く距離球](#thm-rfl11-local-first) の右辺は

$$
C_n(K/\lambda)^2\{1/(\lambda t)+K/\lambda+1/(\lambda r^2)\}
$$

で元の右辺の $\lambda^{-3}$ 倍です。左右の単位が一致します。
<!-- solution-end -->

<a id="ex-rfl11-b05"></a>

### RFL11-B05 時間方向と空間方向の微分交換
- Level: B

1形式 $B_j$ について、動く正規直交枠の時間微分と共変微分の交換差を Ricci 曲率 $H$ の微分で表せ。ここで $\nabla^a=g^{ab}\nabla_b$ は微分方向の添字を計量で上げた記法である。すなわち固定座標で次式を導け。

$$
(D_t\nabla B-\nabla D_tB)_{ij}
=H_i{}^a\nabla_a B_j
+(\nabla_j H_i{}^a-\nabla^a H_{ij})B_a.
$$

また、$B=df$ が関数 $f$ の微分である場合、空間微分の交換だけから

$$
\nabla_i\Delta f-(\Delta df)_i
=-H_i{}^a\nabla_a f
$$

を導け。

<!-- solution-start -->
[曲率と一次導関数の発展不等式](#prop-rfl11-norm-evolution) の時間交換差の計算を $m=1$ に適用します。

$$
(D_t\nabla B-\nabla D_tB)_{ij}
=H_i{}^a\nabla_a B_j-A^a_{ij}B_a
-(\nabla_i H_j{}^a)B_a.
$$

[Ricci フローにおける変分公式](../RFL2/index.md#cor-rfl2-flow-variations) より

$$
-A^a_{ij}=\nabla_i H_j{}^a+\nabla_j H_i{}^a-\nabla^a H_{ij}.
$$

代入すると $\nabla_i H_j{}^a$ の項が消え、主張の式を得ます。

空間交換について一点で正規直交基底を取り、関数の二階共変微分は捩率ゼロにより対称であることを使います。

$$
\begin{aligned}
\nabla_i\Delta f-(\Delta df)_i
&=\sum_a(\nabla_i\nabla_a B_a-\nabla_a\nabla_a B_i)\\
&=\sum_a([\nabla_i,\nabla_a]B)_a .
\end{aligned}
$$

[共変テンソルの曲率交換公式](../RFL3/index.md#prop-rfl3-covariant-commutator) を1形式 $B$ に適用すると

$$
\sum_a([\nabla_i,\nabla_a]B)_a
=-\sum_{a,b}P_{iaba} B_b
=-\sum_b H_{ib}B_b.
$$

最後の等号は [曲率テンソルの対の反対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) により $P_{iaba}=-P_{aiba}=P_{aiab}$ となり、$H_{ib}=\sum_aP_{aiab}$ だからです。固定座標へ戻せば右辺は $-H_i{}^a\nabla_a f$ です。時間交換と空間交換は異なる機構で生まれますが、いずれも曲率またはその微分を含むことが分かります。
<!-- solution-end -->

<a id="ex-rfl11-c01"></a>

### RFL11-C01 時間区間の移動と長時間評価
- Level: C

滑らかな連結な閉多様体の Ricci フローを時刻0から最終時刻 $t>0$ まで考える。全時刻について、中心 $p$ の半径 $r>0$ の球で曲率ノルムが $K>0$ 以下とする。最終時刻で、$d_t(p,x)\le r/2$ の点について

$$
|\nabla\mathrm{Rm}(x,t)|\le C_n K\sqrt{1/\min(t,1/K)+r^{-2}}
$$

を、時間の始点を移して導け。最終時刻の球だけで曲率上界が与えられている場合に同じ議論が使えない理由も述べよ。

<!-- solution-start -->
$\theta=\min(t,1/K)>0$、$s_0=t-\theta\ge0$ と置きます。新しい計量族 $\widehat g(s)=g(s_0+s)$、$0\le s\le\theta$ は時間微分が元の時間微分と一致するので同じ Ricci フローです。

各 $s$ の距離球は元の時刻 $s_0+s$ の距離球に一致し、仮定により曲率上界 $K$ が全区間で成立します。従って [Shi の一次導関数評価：動く距離球](#thm-rfl11-local-first) を新しい時刻 $\theta$ に適用すると

$$
|\nabla\mathrm{Rm}(x,t)|^2
\le C_n K^2(1/\theta+K+r^{-2}).
$$

$\theta\le1/K$ より $K\le1/\theta$ なので右辺は $2C_nK^2(1/\theta+r^{-2})$ 以下です。両辺の非負平方根を取り定数を取り直せば主張です。

最終時刻の球だけの上界では、$J=s\phi F$ が正の最大値を取る過去の時刻に曲率上界があるとは限りません。また動く距離球の点集合は時刻によって変わります。従って Bernstein 積の発展不等式を最大点で使う仮定が確認できず、この導出は適用できません。
<!-- solution-end -->

## 7. 次講への接続

一次評価により曲率の大きさだけから正時刻での空間変動が制御できました。次は二階以上の空間導関数について、微分交換で生まれる積を整理し、低階の評価を再利用する帰納法に進みます。閉多様体のコンパクト性を使った最大値の確保を、完備非コンパクトな場合にどのように局所化するかも次講の課題です。

参考文献：[Topping, Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/)、[Chow–Knopf, The Ricci Flow: An Introduction](https://doi.org/10.1090/surv/110)。本講では一次評価の証明を上記の方法で導出しました。
