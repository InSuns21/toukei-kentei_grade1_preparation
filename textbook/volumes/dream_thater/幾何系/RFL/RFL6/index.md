# RFL6 短時間存在と一意性：準線形放物系の入力と復元

## 1. 方程式を解ける形にした後

[RFL5のRicci–DeTurck 作用素の主部](../RFL5/index.md#thm-rfl5-strict-parabolic)は、計量の各成分に同じ熱方程式型の最高階項が作用することを示しました。しかし主記号が負定値であることは解そのものの構成ではありません。また修正方程式の解が一意でも、元の方程式の任意の解が同じ修正方程式へ移ることを示さなければ、元の一意性は分かりません。

本講ではこの二つの課題を解きます。以下、$M$ は滑らかな閉多様体（コンパクトで境界がない多様体）、次元は $n\ge2$ とします。

初期Riemann計量を $g_0$、固定背景計量を $b=g_0$ とします。

元の [Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) を $g(t)$、[Ricci–DeTurck フロー](../RFL5/index.md#def-rfl5-ricci-deturck) の計量を $h(t)$ と区別します。滑らかさは初期時刻まで含めます。

$\partial_t$ は空間の点を固定した時間微分、$\partial_i$ は時刻を固定した座標 $x^i$ による偏微分です。

写像族 $\phi_t$ の下付き $t$ は時刻を表すラベルで、$\partial_t\phi_t(p)$ は点 $p$ を固定した曲線の速度です。上下に重複する添字は和を取ります。

## 2. 放物系の存在定理を適用する準備

未知のテンソルを座標で並べて $u=(u^1,\ldots,u^N)$ と書きます。最高階の空間微分に関して線形で、係数が未知量に依存してもよい二階発展系が準線形系です。本講で必要なのは全成分に同じ主部を持つ場合です。

ベクトル束の切断とは、各点 $x$ のファイバーに属するベクトルを点ごとに選ぶ写像です。

階数 $N$ の束の局所基底で切断を表すと、$\alpha=1,\ldots,N$ は成分番号、$i,j=1,\ldots,n$ は空間座標の番号です。$\partial u$ は一階空間偏微分をまとめたものです。

初期切断のグラフの開近傍とは、各 $x$ で $u_0(x)$ の周囲の許容値を含む束の開集合です。

$$
\partial_t u^\alpha
=a^{ij}(x,t,u)\partial_i\partial_j u^\alpha
+F^\alpha(x,t,u,\partial u).
$$

$a^{ij}=a^{ji}$ とし、固定背景計量による共変ベクトル $\xi=\xi_i dx^i$ のノルムを $|\xi|_b$ とします。$b^{ij}$ は背景計量の成分行列の逆行列の成分であり、$|\xi|_b^2=b^{ij}\xi_i\xi_j$ です。主部の係数が初期値の近くで

$$
a^{ij}(x,t,u)\xi_i\xi_j\ge c|\xi|_b^2,\qquad c>0
$$

を満たせば、前講までの [Fourier 規約による主記号](../RFL4/index.md#def-rfl4-fourier-symbol) と同じく二階偏微分を $-\xi_i\xi_j$ に置換すると、主記号が $-a^{ij}\xi_i\xi_j$ 倍の恒等作用素です。$c$ が点や未知量によらないことが一様な評価の意味です。[前講の狭義放物性](../RFL5/index.md#def-rfl5-strict-parabolic)を固定背景で定量化しています。

<a id="thm-rfl6-parabolic-input"></a>

<!-- formal-statement-start -->
> **定理（準線形放物系の短時間存在入力）**
>
> 滑らかな閉多様体上の有限階数実ベクトル束の切断を未知量とする。初期切断 $u_0$ は滑らかとする。初期切断のグラフの開近傍で、初期時刻を含む時間区間に定義された二階準線形発展系が、局所表示で

$$
\partial_t u^\alpha
=a^{ij}(x,t,u)\partial_i\partial_j u^\alpha
+F^\alpha(x,t,u,\partial u)
$$

> の形を持ち、係数が滑らかで、$a^{ij}$ が対称で、固定背景計量に関して一様正定値とする。するとある $T>0$ について、初期値 $u_0$ を持つ滑らかな解が $[0,T]$ 上に存在する。十分短い共通時間区間では同じ初期値を持つ滑らかな解は一致する。
<!-- formal-statement-end -->

これは一般の放物型偏微分方程式論から引用する定理です。参照は P. Topping, [Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/), Cambridge University Press (2006), §§4.3–4.4（束上の準線形系と局所存在）、§5.2（Ricciフローへの適用）です。ここでは滑らかな係数・全成分に共通の正定値主部という十分条件に限定し、時間依存の滑らかな係数も許す通常の前向き初期値問題を用います。線形放物系の正則性評価と非線形局所構成を含む一般定理の証明は本講の範囲外です。

[半線形発展方程式の局所存在一意性](../../../解析系/EVOL/EVOL6/index.md#thm-evol6-local-wellposedness)では、固定した生成作用素 $A$ と Banach 空間から自身への局所 Lipschitz な非線形項が入力でした。ここでは最高階係数自体が変わります。例として空間変数が一つの方程式を考えます。以下の $u_t=\partial_tu$ は空間変数を固定した時間微分、$u_{xx}=\partial_x^2u$ は時刻を固定した二階空間微分です。

例えば

$$
u_t=(1+u)u_{xx},\qquad
Au=u_{xx},\qquad F(u)=u u_{xx}
$$

と分けても、$X=C^0$ では二階微分が存在しない関数も含まれます。従って $F$ は空間全体に定義されません。

また $X=C^2$ なら二階微分は連続ですが、積 $F(u)$ が二階微分可能とは限りません。例えば周期 $2\pi$ の $u(x)=1+|\sin x|^3$ は $C^2$ 級です。時刻に依存しないので、この例の $u''=d^2u/dx^2$ は $u_{xx}$ と同じです。$\sin x\ne0$ で二度微分すると

$$
u''(x)=6|\sin x|\cos^2x-3|\sin x|^3.
$$

$\sin x=0$ では二階微分は零で、この式は連続に延長できます。原点付近では $u''(x)=6|x|+O(|x|^3)$ です。

$$
F(u)(x)=u(x)u''(x)=6|x|+O(|x|^3).
$$

従って原点における右微分は $6$、左微分は $-6$ で一致せず、$F(u)$ は $C^1$ にさえ属しません。この分解だけでは半線形定理の仮定を満たしません。

## 3. 初期計量の周りで放物性を確保する

滑らかな [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) は対称2共変テンソル束の切断のうち各点で正定値なものです。

点ごとに $b$ 正規直交基底 $(e_i)$ を取り、$h=b+k$ と書きます。$K_{ij}=k(e_i,e_j)$ は対称行列で、$v=v^ie_i$ に対して

$$
k(v,v)=\sum_{i,j}K_{ij}v^iv^j,\qquad
b(v,v)=\sum_i(v^i)^2.
$$

従って $h$ の正定値性はこの基底で $I+K$ の二次形式が正であることと同値です。

$k$ の作用素ノルム $\|k\|_{\mathrm{op},b}$ は、この行列の Euclid ノルムに関する作用素ノルムです。

$K$ は実対称なので、複素化しても $K^*=K$ です。[正規作用素のスペクトル定理](../../../基礎科目/LA/LA5/index.md#thm-la5-normal-spectral) により対角化でき、[Hermitian 作用素の固有値は実数](../../../基礎科目/LA/LA5/index.md#thm-la5-hermitian-real-eigenvalues) です。

実固有値の固有空間は実係数の連立一次方程式で定まるので、実基底を取れます。異なる固有値の固有空間は直交し、各空間の実基底を正規直交化すれば、実正規直交固有基底が得られます。

固有値を $\mu_i$、その基底での $v$ の成分を $z_i$ とすると

$$
|k(v,v)|=\left|\sum_i\mu_i z_i^2\right|
\le \max_i|\mu_i|\sum_i z_i^2.
$$

実際、$|Kv|_b^2=\sum_i\mu_i^2z_i^2$ であり、絶対値最大の固有値に対応する単位固有ベクトルで上界が達成されるため、作用素ノルムは $\max_i|\mu_i|$ です。正規直交基底を変えてもベクトルの長さは変わらないので、このノルムは基底の選択に依存しません。

$$
\|k\|_{\mathrm{op},b}<\tfrac12
\quad\Longrightarrow\quad
\tfrac12 b<h<\tfrac32 b.
$$

ここで大小関係は任意の非零接ベクトルへ二次形式として代入した不等式です。実際、$|k(v,v)|\le\|k\|_{\mathrm{op},b}|v|_b^2$ なので、$h(v,v)=b(v,v)+k(v,v)$ から従います。

同じ固有基底で $h$ の成分行列は $\operatorname{diag}(1+\mu_i)$ で、各対角成分は $1/2$ と $3/2$ の間にあります。

双対基底で共変ベクトルの成分を $\zeta_i$ とすると

$$
h^{ij}\xi_i\xi_j=\sum_i\frac{\zeta_i^2}{1+\mu_i},
\qquad |\xi|_b^2=\sum_i\zeta_i^2.
$$

各分母が正なので逆数の大小関係を取れます。従って、

$$
\tfrac23|\xi|_b^2
\le h^{ij}\xi_i\xi_j
\le 2|\xi|_b^2.
$$

例えば背景が単位行列のとき、次の対角行列とその逆行列を考えます。

$$
b=I,\quad h=\operatorname{diag}(3/4,5/4),
\quad h^{-1}=\operatorname{diag}(4/3,4/5).
$$

任意の非零接ベクトルの成分を $(u,v)$ とすれば、二次形式と近傍の条件は

$$
\frac34u^2+\frac54v^2>0,\qquad
\|h-b\|_{\mathrm{op},b}=\frac14<\frac12.
$$

共変ベクトルの成分を $(s,r)$ とすれば逆計量の二次形式は

$$
\frac43s^2+\frac45r^2.
$$

各係数は $2/3$ 以上 $2$ 以下です。この評価は未知の解が存在したと仮定せず、初期値の開近傍で先に得られています。

ここで $W(h,b)$ は前講の [DeTurck ベクトル場](../RFL5/index.md#def-rfl5-deturck-vector) です。背景は固定し、未知量は $h$ だけです。以下の $\mathcal L_W h$ は [計量の Lie 微分](../RFL4/index.md#prop-rfl4-metric-lie-variation) を表します。

<a id="thm-rfl6-deturck-existence"></a>

<!-- formal-statement-start -->
> **定理（Ricci–DeTurck 方程式の短時間存在）**
>
> 滑らかな閉多様体上の滑らかな初期Riemann計量 $g_0$ に対し、背景を $b=g_0$ と固定する。ある $T>0$ と滑らかな正定値計量族 $h(t)$ が存在し、

$$
\partial_t h=-2\operatorname{Ric}(h)+\mathcal L_{W(h,b)}h,
\qquad h(0)=g_0
$$

> を満たす。同じ背景と初期値を持つ滑らかな解は十分短い共通時間区間で一致する。
<!-- formal-statement-end -->

必要な係数の滑らかさと一様正定値性を初期値の近くで確保してから、束上の放物系の定理を適用します。

<!-- proof-start -->
### 証明

[Ricci–DeTurck 作用素の主部](../RFL5/index.md#thm-rfl5-strict-parabolic)により局所座標では

$$
\partial_t h_{ij}
=h^{ab}\partial_a\partial_b h_{ij}
+Q_{ij}(h,\partial h,b,\partial b,\partial^2b).
$$

未知成分は対称性により $N=n(n+1)/2$ 個です。接続を固定した背景の共変微分に置き換えても最高階係数は同じです。逆行列の成分は余因子を行列式で割ったものなので、正定値領域で滑らかです。$Q$ もこの領域で滑らかで、未知量の二階微分は含みません。

上で構成した開近傍では $a^{ab}=h^{ab}$ が一様正定値で、定数 $c=2/3$ を選べます。初期切断 $h(0)=b$ は近傍の中心にあり滑らかです。閉多様体のため境界条件も不要です。よって [準線形放物系の短時間存在入力](#thm-rfl6-parabolic-input) を対称2共変テンソル束に適用できます。

得られた解は初期時刻まで滑らかなので、コンパクト性から $h(t)\to b$ は一様です。必要なら時間幅を縮め、全点で $\|h(t)-b\|_{\mathrm{op},b}<1/2$ を保ちます。従って計量は正定値です。一意性についても [準線形放物系の短時間存在入力](#thm-rfl6-parabolic-input) の結論を適用します。
<!-- proof-end -->

## 4. 元の方程式の存在

修正方程式の解 $h(t)$ が得られたら、[DeTurck ベクトル場](../RFL5/index.md#def-rfl5-deturck-vector) $W(h,b)$ を計算し、その負のベクトル場の時間依存の流れを作ります。

<a id="thm-rfl6-existence"></a>

<!-- formal-statement-start -->
> **定理（閉多様体上のRicciフローの短時間存在）**
>
> 滑らかな閉多様体と滑らかな初期Riemann計量 $g_0$ に対し、ある $T>0$ と滑らかなRiemann計量族 $g(t)$ が存在し、

$$
\partial_t g=-2\operatorname{Ric}(g),\qquad g(0)=g_0
$$

> を $[0,T]$ 上で満たす。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Ricci–DeTurck 方程式の短時間存在](#thm-rfl6-deturck-existence)で得た $h$ に対し、各点 $p\in M$ から常微分方程式

$$
\partial_t\phi_t(p)=-W(h(t),b)(\phi_t(p)),
\qquad \phi_0(p)=p
$$

を解きます。右辺は時刻と点の滑らかな関数です。局所座標では時刻も未知変数に加えて、その時間微分を1とすれば自律系になります。この自律系に [Picard–Lindelöf の局所存在・一意性](../../../解析系/ODE/ODE1/index.md#thm-ode1-picard-lindelof) と [自律系の解の初期値への滑らかな依存](../../GEO/GEO5/index.md#lem-geo5-smooth-dependence) を適用します。有限個の比較的小さい座標近傍で $M$ を覆えば、係数とその一階微分がそれぞれの閉包で有界なので、全点に共通する正の時間幅を選べます。終点から時間を逆にたどる常微分方程式も同じ局所理論で解け、前向きと後向きの合成は一意性から恒等写像です。従って $\phi_t$ は滑らかな微分同相です。

[DeTurck 復元](../RFL5/index.md#thm-rfl5-pullback)に $h,\phi_t$ を入力すると

$$
g(t)=\phi_t^*h(t)
$$

が求めるRicciフローです。実際、Lie 微分項は速度 $-W$ による引き戻しで打ち消され、初期値は $\phi_0^*h(0)=g_0$ です。
<!-- proof-end -->

平坦トーラスなら $g_0=b$ は定数成分を持ち、接続差も曲率も零です。修正方程式の解は $h=g_0$、流れは $\phi_t=\mathrm{id}$、復元結果も $g=g_0$ となります。

## 5. 任意のRicciフローを同じ座標へ移す

一意性を示すには、今構成した解だけでなく、任意のRicciフローを同じ背景の修正方程式へ移す方法が必要です。ここでGA8の [張力場](../../GA/GA8/index.md#def-ga8-tension) を使います。写像の二階共変微分を始域計量で縮約した量で、値域の接空間に属します。始域の計量が時間依存でも、各時刻でこの定義を使えます。

写像 $\psi_t:(M,g(t))\to(M,b)$ に対し、初期値を恒等写像として、$\partial_t\psi_t(x)$ は固定した始点 $x$ から見た像の速度（$T_{\psi_t(x)}M$ のベクトル）とし、

$$
\partial_t\psi_t=\tau_{g(t),b}(\psi_t),\qquad
\psi_0=\mathrm{id}_M
$$

を解きます。これが本講で用いる調和写像熱流です。

始域座標を $x^i$、値域座標を $y^\alpha$ とします。$i,j,k$ は始域、$\alpha,\beta,\gamma$ は値域の座標添字です。

$\Gamma(g),\Gamma(b)$ はそれぞれの [Levi-Civita 接続の Christoffel 係数](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) です。[張力場](../../GA/GA8/index.md#def-ga8-tension) は二階共変微分の始域計量による跡なので、その座標式は

$$
\begin{gathered}
\tau^\alpha=g^{ij}\bigl(
\partial_i\partial_j\psi^\alpha
-\Gamma^k_{ij}(g)\partial_k\psi^\alpha\\
+\Gamma^\alpha_{\beta\gamma}(b)(\psi)
\partial_i\psi^\beta\partial_j\psi^\gamma
\bigr).
\end{gathered}
$$

従って主部は全成分に共通する $g^{ij}(t)\partial_i\partial_j$ です。ここで $g(t)$ は既に与えられた滑らかな計量であり、未知量は写像だけです。

<a id="lem-rfl6-heat-gauge"></a>

<!-- formal-statement-start -->
> **補題（恒等写像からの熱流ゲージ）**
>
> 滑らかな閉多様体上で滑らかなRiemann計量族 $g(t)$ が初期時刻を含む時間区間に与えられ、背景 $b$ が固定された滑らかなRiemann計量であるとする。するとある正の時間幅で、恒等写像を初期値とする調和写像熱流の滑らかな解 $\psi_t$ が存在し、各 $\psi_t$ は微分同相である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

まず写像の近傍をベクトル束の切断で表します。背景の測地線を用いた [指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) $\exp_x^b$ は零ベクトルで $\exp_x^b(0)=x$、[原点での微分](../../GEO/GEO14/index.md#prop-geo14-exp-smooth-origin) は恒等です。

そこで $E(x,v)=\exp_x^b v$ と置き、恒等写像に近い写像を $\psi(x)=E(x,v(x))$ と表すことを考えます。

[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)を、束の局所座標で写像 $(x,v)\mapsto(x,E(x,v))$ に適用します。

$E_x$ は $v$ を固定した空間変数による微分、$E_v$ は $x$ を固定したファイバー変数による微分です。零切断上の微分は

$$
\begin{pmatrix}I&0\\ E_x&E_v\end{pmatrix},
\qquad E_v(x,0)=I
$$

で可逆です。各点の周囲で始点を保つ局所逆が得られます。各局所逆が定義できる近傍を、始点の開近傍と正の半径のファイバー球を含む形に縮めます。コンパクトな零切断を有限個のこのような近傍で覆い、半径の最小値より小さな正の半径を選べば、各ファイバーの共通の零近傍で指数写像は単射です。従って共通の近傍上で局所逆は重なりで一致します。$v$ は接束 $TM$ の切断です。

以下は $E$ の局所座標表示で計算します。$E_i,E_{ij}$ は $v$ を固定した座標微分、$E_v,E_{iv},E_{vv}$ はベクトル変数についての微分を含む作用素です。連鎖律で

$$
\partial_t\psi=E_v\partial_t v,\qquad
\partial_i\psi=E_i+E_v\partial_i v.
$$

$E_{iv}$ は $x^i$ と $v$ による混合微分、$E_{vv}[a,c]$ はベクトル変数の二階微分を二つの方向 $a,c$ に作用させた値です。もう一度空間微分すると

$$
\begin{gathered}
\partial_i\partial_j\psi
=E_v\partial_i\partial_j v+E_{ij}\\
+E_{iv}\partial_jv+E_{jv}\partial_iv
+E_{vv}[\partial_iv,\partial_jv].
\end{gathered}
$$

従って未知切断の二階微分を含む項は第一項だけです。

$E_v$ は近傍で可逆です。張力場の座標式を代入して $E_v^{-1}$ を左から作用させると、方程式は

$$
\partial_t v=g^{ij}(t)\partial_i\partial_j v+\widetilde F(x,t,v,\partial v)
$$

となります。残りの項を集めた $\widetilde F$ は滑らかです。

閉多様体と滑らかな正定値計量族から、十分短い閉時間区間 $[0,S]$ を固定できます。各時刻・各点で背景ノルムが1の共変ベクトルを動かし、

$$
c=\min_{t\in[0,S],\,x\in M,\,|\xi|_b=1}g^{ij}(t,x)\xi_i\xi_j
$$

と置きます。単位余接球面束と時間区間の積はコンパクトで、最小化している連続関数は全点で正なので $c>0$ です。同次性から任意の共変ベクトルで $g^{ij}\xi_i\xi_j\ge c|\xi|_b^2$ が従います。初期切断は $v(0)=0$ なので [準線形放物系の短時間存在入力](#thm-rfl6-parabolic-input) を適用できます。

時間を縮めれば $v$ は零切断の近傍に留まり、$\psi=\exp^b v$ は写像熱流を満たします。

次に $\psi_t$ が微分同相であることを示します。滑らかさと $\psi_0=\mathrm{id}$ により、コンパクト性から微分は短時間で全点において可逆です。局所座標で [逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)により各 $\psi_t$ は局所微分同相です。さらに全体で単射となることを確認します。

もし任意に短い時刻で単射でなければ、$t_k\downarrow0$ と異なる点 $p_k,q_k$ で

$$
\psi_{t_k}(p_k)=\psi_{t_k}(q_k)
$$

となる列を取れます。コンパクト性で部分列を選んで

$$
p_k\to p,\qquad q_k\to q
$$

とすると、連続性と恒等初期値から $p=q$ です。

しかし時空間写像 $(t,x)\mapsto(t,\psi_t(x))$ は局所的に単射です。$D_x$ は時刻を固定した写像の空間微分とします。その時空間写像の微分は $(0,p)$ で

$$
\begin{pmatrix}1&0\\ \partial_t\psi_0(p)&D_x\psi_0(p)\end{pmatrix}
=
\begin{pmatrix}1&0\\ \partial_t\psi_0(p)&I\end{pmatrix}
$$

です。対角ブロックが可逆なので全体も可逆です。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)（初期時刻では滑らかな局所延長を使う）でその近傍において単射となります。十分大きな $k$ では二点ともその近傍に入り、同じ像を持つことと矛盾します。

像は局所微分同相のため開、コンパクト性のため閉です。各連結成分は時間方向の連続な変形で自身の成分へ写り、非空の像を持つので、その成分全体を覆います。従って全射でもあり、局所逆写像を貼り合わせて滑らかな逆写像を得ます。
<!-- proof-end -->

これは固定計量に関するエネルギー散逸から存在を推測したものではありません。実際、始域の計量は時間で変わるためエネルギーの時間微分には計量変分も入ります。ここでは放物系として解を構成しました。参考：R. Bamler, [Ricci Flow Lecture Notes](https://web.stanford.edu/~ochodosh/Bamler-RFnotes.pdf), §2, Lemmas 2.1–2.2。

## 6. ゲージ変換の符号と一意性

$h(t)=(\psi_t^{-1})^*g(t)$ と定めると、$g(t)=\psi_t^*h(t)$ です。$\psi_t$ は始域 $(M,g(t))$ から $(M,h(t))$ への等長写像になります。この性質で張力場を恒等写像の接続差に直せます。

<a id="prop-rfl6-gauge-transform"></a>

<!-- formal-statement-start -->
> **命題（熱流ゲージによるRicci–DeTurck 変換）**
>
> 滑らかなRicciフロー $g(t)$ に対し、固定背景 $b$ への調和写像熱流の解 $\psi_t$ が微分同相であるとする。$h=(\psi_t^{-1})^*g$ と置くと、

$$
\partial_t\psi_t=-W(h,b)\circ\psi_t
$$

> であり、

$$
\partial_t h=-2\operatorname{Ric}(h)+\mathcal L_{W(h,b)}h
$$

> が成立する。
<!-- formal-statement-end -->

見取り図は、張力場から負のDeTurck ベクトル場を導き、それを時間依存の引き戻しの公式に代入して修正方程式を得る、という二段階です。

<!-- proof-start -->
### 証明

各時刻で $y^\alpha=\psi_t^\alpha(x)$ を始域の局所座標として採用します。この座標で写像 $\psi_t$ の成分は恒等写像 $y^\alpha\mapsto y^\alpha$ です。

また $g=\psi_t^*h$ なので、始域の計量成分は $h$ の値域座標成分と一致します。

従って [張力場の座標式](../../GA/GA8/index.md#def-ga8-tension)に恒等写像の一階微分 $\delta_i^\alpha$（添字が等しいとき1、それ以外は0）と二階微分零を入れると、像の点において

$$
\tau^\alpha_{g,b}(\psi_t)
=h^{ij}(\Gamma^\alpha_{ij}(b)-\Gamma^\alpha_{ij}(h)).
$$

これは [DeTurck ベクトル場](../RFL5/index.md#def-rfl5-deturck-vector) の負です。座標を時刻ごとに選んだのは空間微分を計算するためであり、時間微分をその動く座標の中で零と置いたわけではありません。従って速度 $X=\partial_t\psi_t\circ\psi_t^{-1}$ は $-W(h,b)$ です。

[DeTurck 復元](../RFL5/index.md#thm-rfl5-pullback) の証明で導いた引き戻しの時間微分を使います。今回は写像が $\psi_t$、計量が $h$ なので

$$
\partial_t g=\psi_t^*(\partial_t h+\mathcal L_Xh).
$$

一方、[Ricci 曲率の微分同相共変性](../RFL4/index.md#prop-rfl4-ricci-naturality)を時刻を固定して $g=\psi_t^*h$ に適用すると

$$
\partial_tg=-2\operatorname{Ric}(g)
=\psi_t^*(-2\operatorname{Ric}(h)).
$$

引き戻しは可逆なので両式から

$$
\partial_t h+\mathcal L_Xh=-2\operatorname{Ric}(h).
$$

$X=-W(h,b)$ を代入すると結論を得ます。
<!-- proof-end -->

<a id="thm-rfl6-uniqueness"></a>

<!-- formal-statement-start -->
> **定理（閉多様体上のRicciフローの一意性）**
>
> 滑らかな閉多様体上の二つの滑らかなRicciフロー $g_1(t),g_2(t)$ が共通の初期値 $g_0$ を持つなら、その共通存在区間の全時刻で $g_1(t)=g_2(t)$ が成立する。
<!-- formal-statement-end -->

存在の議論だけでは任意の二解を比較できませんでしたが、今は両者を同じ背景・同じ初期値の狭義放物系に移せます。

<!-- proof-start -->
### 証明

背景を共通の $b=g_0$ とします。[恒等写像からの熱流ゲージ](#lem-rfl6-heat-gauge)を各 $g_i$ に適用し、共通の短い時間幅で微分同相 $\psi_i$ を得ます。

[熱流ゲージによるRicci–DeTurck 変換](#prop-rfl6-gauge-transform)より $h_i=(\psi_i^{-1})^*g_i$ は同じ修正方程式を満たし、$h_i(0)=g_0$ です。[Ricci–DeTurck 方程式の短時間存在](#thm-rfl6-deturck-existence)の一意性から時間幅を必要なら縮めて $h_1=h_2=:h$ を得ます。

さらに両写像は同じ常微分方程式

$$
\partial_t\psi_i=-W(h,b)\circ\psi_i,
\qquad\psi_i(0)=\mathrm{id}_M
$$

を満たすので、初期値ごとの [常微分方程式の局所存在・一意性](../../../解析系/ODE/ODE1/index.md#thm-ode1-picard-lindelof) により $\psi_1=\psi_2=:\psi$ です。従って $g_1=\psi^*h=g_2$ です。

共通存在区間全体に広げます。任意の共通時刻 $S>0$ を固定し、$[0,s]$ で二解が一致する $s\in[0,S]$ の上限を $s_*$ とします。

短時間の一致から $s_*>0$、連続性から $[0,s_*]$ で一致します。

もし $s_*<S$ なら、時刻 $s_*$ の共通計量を背景・初期値として同じ局所議論を再適用でき、$s_*$ より先まで一致します。上限に矛盾するので $s_*=S$ です。$S$ は任意でした。
<!-- proof-end -->

閉多様体の仮定は、一様な係数評価、全点共通の短時間、写像の微分同相性などで使いました。非コンパクト多様体では対応する一様評価や流れの完全性などの追加条件が必要です。また存在定理が保証するのは正の短時間であり、全時刻の正則性ではありません。次講では、存在する解のスカラー曲率を最大値原理で制御します。

## 7. 演習

<a id="ex-rfl6-a01"></a>
### RFL6-A01 一様な係数

- Level: A

背景が $I$ のとき、$h=\operatorname{diag}(2,4)$ の逆計量による二次形式を求め、背景ノルムで下界と上界を与えよ。

<!-- solution-start -->
逆行列は $\operatorname{diag}(1/2,1/4)$ です。共変ベクトル $\xi=(s,t)$ に対して

$$
q=\tfrac12s^2+\tfrac14t^2,\qquad
\tfrac14(s^2+t^2)\le q\le\tfrac12(s^2+t^2).
$$

従って一様下界定数は $1/4$、上界は $1/2$ とできます。それぞれ座標軸方向で等号となるので、この行列に対する最良定数でもあります。
<!-- solution-end -->

<a id="ex-rfl6-a02"></a>
### RFL6-A02 未知量の数

- Level: A

$n=3$ の対称2共変テンソルの独立成分数を求めよ。主部が $a^{ij}\partial_i\partial_j$ のとき、固定した $\xi$ に対する成分空間上の Fourier 主記号を書け。

<!-- solution-start -->
対角成分は3個、非対角の独立成分は $(1,2),(1,3),(2,3)$ の3個です。合計6個を並べた振幅を $H\in\mathbb R^6$ とします。二階偏微分は [Fourier 規約による主記号](../RFL4/index.md#def-rfl4-fourier-symbol) の計算で $-\xi_i\xi_j$ に置き換わるので、

$$
S(\xi)H=-(a^{ij}\xi_i\xi_j)I_6H.
$$

従って $a$ が正定値なら $\xi\ne0$ の全ての非零成分振幅に負の固有値が作用します。
<!-- solution-end -->

<a id="ex-rfl6-a03"></a>
### RFL6-A03 半線形の仮定を検査する

- Level: A

周期 $2\pi$ の関数 $u$ について、$u_t=u_{xx}+u u_{xx}$ を固定主部の半線形問題と見なしたい。$X=C^0$ において $F(u)=u u_{xx}$ を局所 Lipschitz 写像としてそのまま扱えない理由を、$u_k=1+k^{-1}\cos kx$ を用いて示せ。

<!-- solution-start -->
$k$ は正整数です。$\|u_k-1\|_\infty=1/k\to0$ ですが、

$$
(u_k)_{xx}=-k\cos kx,\qquad
F(u_k)(0)=-(k+1).
$$

一方 $F(1)=0$ なので $\|F(u_k)-F(1)\|_\infty\ge k+1$ です。連続性さえ成り立たず、局所 Lipschitz ではありません。

加えて一般の連続関数には古典的二階微分がないため、$F$ は全 $X$ 上で定義されません。[半線形発展方程式の局所存在一意性](../../../解析系/EVOL/EVOL6/index.md#thm-evol6-local-wellposedness)の入力として使えないことが分かります。
<!-- solution-end -->

<a id="ex-rfl6-a04"></a>
### RFL6-A04 恒等写像の張力場

- Level: A

同じ座標で始域計量を $h$、値域計量を $b$ とする恒等写像の張力場を求めよ。$h=b$ の場合も確認せよ。

<!-- solution-start -->
恒等写像の一階微分は Kronecker のデルタ、二階微分は零です。[張力場](../../GA/GA8/index.md#def-ga8-tension) の座標式より

$$
\tau^\alpha=h^{ij}(0-\Gamma^\alpha_{ij}(h)+\Gamma^\alpha_{ij}(b))
=-W^\alpha(h,b).
$$

最後に [DeTurck ベクトル場](../RFL5/index.md#def-rfl5-deturck-vector) の定義を使いました。$h=b$ なら接続差が零なので張力場は零です。
<!-- solution-end -->

<a id="ex-rfl6-b01"></a>
### RFL6-B01 正定値近傍の選択

- Level: B

固定背景 $b$ に対し $h=b+k$ とする。$0<\varepsilon<1$ で $\|k\|_{\mathrm{op},b}\le\varepsilon$ のとき、$h^{-1}$ の一様下界・上界を求め、$\varepsilon\uparrow1$ で失われる制御を説明せよ。

<!-- solution-start -->
背景正規直交基底で $k$ を対角化します。固有値を $\mu_i$ とすると $-\varepsilon\le\mu_i\le\varepsilon$ です。$h$ は $I+k$ なので固有値は $1+\mu_i$、全て正です。逆計量について

$$
\frac1{1+\varepsilon}|\xi|_b^2
\le h^{ij}\xi_i\xi_j
\le\frac1{1-\varepsilon}|\xi|_b^2.
$$

下界は $1/2$ へ近づきますが上界は発散します。また $h$ 自体の最小固有値の下界 $1-\varepsilon$ が零になります。

実際 $k=-\varepsilon I$ とすれば $h=(1-\varepsilon)I$ が退化し、逆計量は発散します。従って正定値領域の境界を含めた滑らかな係数制御はできません。
<!-- solution-end -->

<a id="ex-rfl6-b02"></a>
### RFL6-B02 逆写像の速度

- Level: B

$\psi_t$ が微分同相族で $\partial_t\psi_t=-W_t\circ\psi_t$、$\psi_0=\mathrm{id}$ を満たすとする。$\eta_t=\psi_t^{-1}$ の時間微分を $\eta_t,W_t$ で表せ。$W_t$ が平坦トーラス上の定ベクトル $w$ の場合に検算せよ。

<!-- solution-start -->
$D$ は時刻を固定した写像の空間微分で、$D\psi_t|_{\eta_t(y)}$ は $T_{\eta_t(y)}M$ から $T_yM$ への線形写像です。

$\psi_t(\eta_t(y))=y$ を固定した $y$ で微分します。連鎖律から

$$
0=-W_t(y)+D\psi_t|_{\eta_t(y)}\,\partial_t\eta_t(y).
$$

逆写像の微分 $D\eta_t|_y$ は逆向きで、合成は恒等です。左からこれを作用させると

$$
\partial_t\eta_t(y)=D\eta_t|_y\,W_t(y).
$$

定ベクトルの場合、初期写像を恒等とすれば $\psi_t(x)=x-tw$、$\eta_t(y)=y+tw$ です（トーラスの周期で同一視）。$D\eta_t=I$ なので右辺は $w$、左辺も $w$ です。一般には単に $W_t\circ\eta_t$ とは書けないことに注意します。
<!-- solution-end -->

<a id="ex-rfl6-b03"></a>
### RFL6-B03 局所流れと大域的な時間幅

- Level: B

非コンパクトな直線上で $\dot x=dx/dt=x^2$、$x(0)=a$ を解け。全点に共通する正の存在時間があるか判定せよ。

<!-- solution-start -->
$a=0$ なら $x=0$ です。$a\ne0$ の場合、解は連続性から初期時刻の近くで零を通らないので、連鎖律により

$$
\frac{d}{dt}\frac1{x(t)}
=-\frac{\dot x(t)}{x(t)^2}=-1.
$$

初期時刻から時刻 $t$ まで積分すると

$$
\frac1{x(t)}-\frac1a=-t.
$$

従って

$$
x(t)=\frac{a}{1-at}
$$

です。この式は分母が零でない初期時刻を含む連結区間で定義されます。直接微分すれば

$$
\dot x=\frac{a^2}{(1-at)^2}=x(t)^2,\qquad x(0)=a
$$

となり、方程式と初期値を満たします。

$a<0$ なら全ての $t\ge0$ で分母は正です。

$a>0$ なら時刻 $1/a$ で無限大に発散し、その時刻まで滑らかに延長できません。

任意の $T>0$ に対し $a>1/T$ を選べば $1/a<T$ です。よって各点で局所解が存在しても、全点共通の正の時間幅は存在しません。閉多様体の仮定を使った流れの構成がここでは破れます。
<!-- solution-end -->

<a id="ex-rfl6-c01"></a>
### RFL6-C01 同じ初期値だが背景を変えた場合

- Level: C

滑らかな閉多様体上で初期計量 $g_0$ を固定する。二つの滑らかな背景計量 $b_1,b_2$ を使い、それぞれのRicci–DeTurck 方程式から復元したRicciフローを $g_1,g_2$ とする。修正計量が一般に一致するとは限らない理由と、復元後の計量が共通存在区間で一致することを示せ。

<!-- solution-start -->
修正計量を $h_i$ とします。背景 $b_i$ が異なる場合も、初期値の近傍を測る固定ノルムを $g_0$ とすれば、[Ricci–DeTurck 作用素の主部](../RFL5/index.md#thm-rfl5-strict-parabolic) は $h_i^{ab}\partial_a\partial_b h_i$ であり、同じ一様下界 $2/3$ が使えます。

背景は既知で滑らかなので低階係数も滑らかです。[準線形放物系の短時間存在入力](#thm-rfl6-parabolic-input) を適用して短時間の修正解を得ます。

初期時刻の差は

$$
\partial_t(h_1-h_2)|_0
=\mathcal L_{W(g_0,b_1)-W(g_0,b_2)}g_0.
$$

このLie 微分が非零なら二解は初期時刻直後に異なります。具体的に周期 $2\pi$ の平坦二次元トーラスで

$$
g_0=b_1=dx^2+dy^2,\qquad
b_2=e^{2\sin x}dx^2+dy^2
$$

とします。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) から $b_2$ の唯一の非零になり得る成分は

$$
\Gamma^1_{11}(b_2)
=\tfrac12 e^{-2\sin x}\partial_x e^{2\sin x}
=\cos x.
$$

初期計量の逆行列は単位行列なので、[DeTurck ベクトル場](../RFL5/index.md#def-rfl5-deturck-vector) の成分は、背景番号 $j\in\{1,2\}$ を固定して

$$
W^k(g_0,b_j)=\sum_{i=1}^2(\Gamma^k_{ii}(g_0)-\Gamma^k_{ii}(b_j)).
$$

です。$g_0,b_1$ の接続係数は全て零なので

$$
W(g_0,b_1)=0,\qquad
W(g_0,b_2)=-\cos x\,\partial_x.
$$

[計量の Lie 微分](../RFL4/index.md#prop-rfl4-metric-lie-variation) を平坦座標で評価すると

$$
\bigl(\mathcal L_{\cos x\,\partial_x}g_0\bigr)_{11}
=2\partial_x(\cos x)=-2\sin x.
$$

例えば $x=\pi/2$ で零ではなく、修正計量は一致しません。背景を同じに固定した一意性を背景の異なる方程式に適用することはできません。

各 $h_i$ から速度 $-W(h_i,b_i)$ の常微分方程式を解いて $\phi_i(0)=\mathrm{id}$ とします。[DeTurck 復元](../RFL5/index.md#thm-rfl5-pullback)より

$$
g_i=\phi_i^*h_i,\qquad
\partial_t g_i=-2\operatorname{Ric}(g_i),\qquad
g_i(0)=g_0.
$$

従って両方とも同じ元の方程式の滑らかな解です。[閉多様体上のRicciフローの一意性](#thm-rfl6-uniqueness) を共通存在区間に適用すれば $g_1=g_2$ となります。補助的な背景は修正計量や座標変換を変えても、復元した幾何の時間発展を変えません。
<!-- solution-end -->
