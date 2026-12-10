# RFL16 Hamilton Harnack評価の主張・非負曲率・ancient解への接続

## 1. 曲率の値を異なる時刻で比較する

$R$ はスカラー曲率、$\operatorname{Ric}$ は Ricci テンソル、$\Delta$ は各時刻の計量に関する Laplace 作用素とします。[スカラー曲率発展式](../RFL3/index.md#thm-rfl3-scalar-evolution) は

$$
\partial_t R=\Delta R+2|\operatorname{Ric}|^2
$$

です。反応項は非負ですが、ある点で Laplace 項が負なら、この式だけからその点の曲率の増加は従いません。[スカラー曲率下限の評価](../RFL7/index.md#thm-rfl7-scalar-lower-bound) による最小値の制御とは別に、点ごとの時間変化や異なる点の曲率を比較する評価が欲しくなります。

境界のない連結多様体 $M$ 上の [非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) を考えます。次元を $n\ge2$ とします。

[Ricci 曲率とスカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) に従い、$\operatorname{Ric}$ は共変2テンソル、$R$ はその計量に関する跡です。

$\nabla R$ は計量 $g(t)$ に関する空間勾配です。接ベクトル $V\in T_xM$ に対し、$dR(V)$ は時刻を固定した空間方向微分で、

$$
dR(V)=g(t)(\nabla R,V)
$$

です。偏微分 $\partial_t R(x,t)$ は多様体上の点 $x$ を固定して取ります。固定点での一変数関数 $t\mapsto R(x,t)$ の通常微分 $dR(x,t)/dt$ と同じです。

各点・各時刻で正規直交基底 $e_1,\ldots,e_n$ を取ります。[曲率行列](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix) の3次元での構成を一般次元に広げます。接空間の外積空間 $\Lambda^2T_xM$ の基底を $E_{ij}=e_i\wedge e_j$（$1\le i<j\le n$）とし、これらを正規直交とする内積を入れます。$\operatorname{Rm}$ を [Riemann 曲率テンソル](../../GEO/GEO16/index.md#def-geo16-curvature) とします。[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) により

$$
C_{ij,k\ell}=\operatorname{Rm}(e_i,e_j,e_\ell,e_k)
$$

は $n(n-1)/2$ 次の実対称行列を定めます。ここでは [動く枠の曲率発展式](../RFL3/index.md#thm-rfl3-moving-curvature) で用いた添字対による行列表示と同じ規約です。本講で非負性を問う対象は、行列 $C$ で表される第二外積空間上の線形写像 $\mathcal R$ です。[GEO16 の曲率作用素](../../GEO/GEO16/index.md#def-geo16-curvature) で定義された3変数の曲率写像とは作用する空間が異なります。

対角成分は断面曲率 $K(e_i,e_j)$ です。任意の外積空間の元 $\omega=\sum_{i<j}u_{ij}E_{ij}$ について、成分を列ベクトル $u$ に並べると

$$
\langle\mathcal R\omega,\omega\rangle
=\sum_{i<j}\sum_{k<\ell}u_{ij}C_{ij,k\ell}u_{k\ell}
=u^{\mathsf T}Cu.
$$

従って曲率作用素の非負性は $C$ の半正定値性と同値であり、直交基底を変更しても元の二次形式の値は変わりません。また、[半正定値の固有値判定](../../../基礎科目/F0/F0-00F1/index.md#thm-f0-00f1-psd-eigenvalue-characterization) により全固有値が非負であることと同値です。特に単位接ベクトル $v=e_1$ を含む正規直交基底を取ると

$$
\operatorname{Ric}(v,v)=\sum_{j=2}^n K(v,e_j)\ge0.
$$

さらに [Ricci 曲率とスカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) に従って跡を取れば $R=\sum_i\operatorname{Ric}(e_i,e_i)\ge0$ です。逆向きは一般に成立しません。例えば2次元の単位丸球面 $S^2$ と断面曲率 $-1$ の双曲平面との直積では、球面方向と双曲方向の断面曲率がそれぞれ $1,-1$ です。[積の曲率](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) により混合方向の断面曲率は0で、スカラー曲率は各断面曲率の2倍の総和です。従って $R=2(1-1)=0$ ですが、双曲方向の単位外積に対する二次形式は $-1$ です。

3次元閉多様体では、初期の非負曲率作用素が [非負曲率作用素の保存定理](../RFL8/index.md#thm-rfl8-three-psd) により保存されます。完備非コンパクトの場合も扱うため、以下では各時間区間での完備性と曲率上界を別途仮定します。完備性は各時刻の計量による距離についての完備性を指し、曲率上界はある有限定数で全点・全時刻の曲率テンソルの計量ノルムを抑えることを指します。

## 2. Hamilton の跡型微分 Harnack 評価

曲率の時間微分だけでなく、任意の接ベクトル $V$ の方向への空間微分を一緒に評価します。こうすると、移動する観測点に沿った曲率変化にも使える不等式になります。

<a id="thm-rfl16-trace-harnack"></a>

<!-- formal-statement-start -->
> **定理（Hamilton の跡型微分 Harnack 評価）**
>
> $n\ge2$ とし、境界のない連結多様体上の滑らかな非正規化 Ricci フロー $g(t)$ を $[a,b]$ 上で考える。各時刻の計量は完備であり、全時空間で曲率作用素が非負、曲率テンソルのノルムが一様有界とする。このとき任意の点 $x$、時刻 $a<t\le b$、接ベクトル $V\in T_xM$ に対し

$$
\partial_t R+\frac{R}{t-a}
+2\,dR(V)+2\operatorname{Ric}(V,V)\ge0.
$$

<!-- formal-statement-end -->

出典は Hamilton, *The Harnack estimate for the Ricci flow*, J. Differential Geom. 37 (1993), 225–243, Corollary 1.2（開始時刻を $a$ に平行移動）です。ここでは行列型評価から得られる跡型評価を定理として使います。原典では1形式を変数にしていますが、ここでは計量で対応する接ベクトル $V$ を用い、方向微分を $dR(V)$ と書きます。行列型の証明には曲率とその時空微分を組み合わせた新たな二次形式の発展計算と [Hamilton 型テンソル最大値原理](../RFL8/index.md#thm-rfl8-tensor-maximum) に連なる保存性の議論が必要であり、その全証明は本講の範囲外です。スカラー曲率の発展式に [時間依存計量上のスカラー最大値原理](../RFL7/index.md#thm-rfl7-scalar-maximum) を適用する議論とは区別してください。

$V=0$ を選べば

$$
\partial_t R+\frac{R}{t-a}\ge0.
$$

$t>a$ を使って不等式に $t-a$ を掛け、固定点での積の微分を取ると

$$
\frac{d}{dt}\bigl((t-a)R(x,t)\bigr)
=R(x,t)+(t-a)\partial_tR(x,t)\ge0.
$$

有限の開始時刻では、単調なのはこの積であって、直ちに $R$ 自体ではありません。

完備非コンパクト解における曲率上界は、各有限時間区間で空間全体に必要です。[Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) により、このような区間の開始時刻から離れれば曲率の空間導関数も有界になります。ただし Shi 評価だけでは Harnack 評価を証明できません。

### 丸球面で係数を確認する

単位丸球面の計量を $g_S$ とします。任意の初期時刻 $a<T$ を取り、$g_0=2(n-1)(T-a)g_S$ とします。[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) と [定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) から $\operatorname{Ric}_{g_0}=g_0/(2(T-a))$ です。[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow) を経過時間 $t-a$ に適用すると

$$
g(t)=\left(1-\frac{t-a}{T-a}\right)g_0
=2(n-1)(T-t)g_S,\qquad a\le t<T.
$$

$a$ は任意なのでこの式は全ての $t<T$ にわたって解を定めます。[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) と [定断面曲率の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) により、断面曲率は倍率の逆数、スカラー曲率は $n(n-1)K$ です。従って

$$
K=\frac1{2(n-1)(T-t)},\qquad
R=\frac{n}{2(T-t)}.
$$

任意の有限区間 $[a,b]$（$b<T$）上で完備、有界、非負曲率作用素です。曲率行列は $K I$ で、$K>0$ です。曲率ノルムも定数倍変換により時間区間の右端 $b<T$ で一様に抑えられます。空間微分は0で、時間微分は $n/(2(T-t)^2)$。Ricci テンソルは $g(t)/(2(T-t))$ なので、跡型評価の左辺は

$$
\frac{n}{2(T-t)^2}+\frac{n}{2(T-t)(t-a)}
+\frac{|V|_{g(t)}^2}{T-t}>0.
$$

## 3. 過去へ無限に延びる解

[ソリトン方程式と自己相似解](../RFL15/index.md#thm-rfl15-self-similar) の縮小型では、倍率 $1-2\lambda t$ が正の時間区間は過去に無限に広がります。この性質を自己相似性とは切り離して定義します。

<a id="def-rfl16-ancient"></a>

<!-- formal-statement-start -->
> **定義（ancient 解）**
>
> 境界のない滑らかな多様体 $M$ 上の滑らかな Riemann 計量族 $g(t)$ が、ある $T\in\mathbb R\cup\{+\infty\}$ に対し全ての $t<T$ で定義され、

$$
\partial_t g(t)=-2\operatorname{Ric}(g(t))
$$

> を満たすとき、これを ancient 解という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl16-ancient -->
**定義の確認**：先ほどの丸球面を $T=0$ として取ります。$S^n$ は境界のない滑らかな多様体で、$t<0$ なら倍率 $-2(n-1)t$ は正、従って滑らかな Riemann 計量です。時間微分は $-2(n-1)g_S$。[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により共変 Ricci テンソルは変わらず、[定断面曲率の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) により $(n-1)g_S$ なので方程式の両辺が一致します。全ての負の時刻で成立するため ancient 解です。
<!-- definition-example-end -->

定義は曲率の符号、完備性、自己相似性を要求しません。$T$ は定義域の右端であり、最大存在時刻である必要もありません。これらは次の定理を使う際に個別に調べます。

<a id="thm-rfl16-ancient-harnack"></a>

<!-- formal-statement-start -->
> **定理（ancient 解の微分 Harnack 評価）**
>
> $n\ge2$ とし、境界のない連結多様体上の [ancient 解](#def-rfl16-ancient) を考える。各時刻で完備、曲率作用素は非負、任意の有限閉時間区間で全空間の曲率ノルムが一様有界とする。任意の時刻 $t<T$、点 $x$、接ベクトル $V\in T_xM$ について

$$
\partial_t R+2dR(V)+2\operatorname{Ric}(V,V)\ge0.
$$

> 特に固定点で $\partial_t R\ge0$ が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

時間の始点を過去へ動かし、現在の点・時刻・ベクトルは固定します。有限区間の [Hamilton の跡型微分 Harnack 評価](#thm-rfl16-trace-harnack) の開始時刻に依存する項だけが消えます。

<!-- proof-start -->
### 証明

$x,t,V$ を固定し、正整数 $j$ に対して $a_j=t-j$ とします。区間 $[a_j,t]$ は解の定義域に含まれます。仮定によりその区間の曲率は一様有界であり、完備性と非負曲率作用素も成立します。曲率上界の定数が $j$ に依存しても構いません。

[Hamilton の跡型微分 Harnack 評価](#thm-rfl16-trace-harnack) をこの区間の終点 $t$ に適用すると

$$
\partial_t R(x,t)+2dR_{(x,t)}(V)
+2\operatorname{Ric}_{(x,t)}(V,V)
\ge-\frac{R(x,t)}{j}.
$$

左辺は $j$ に依存せず、右辺は固定した有限の実数 $R(x,t)$ を $j$ で割ったものなので0に収束します。従って左辺は0以上です。$V=0$ を代入すると残るのは $\partial_t R(x,t)\ge0$ です。
<!-- proof-end -->

この結論は異なる時刻の異なる計量で同じ点のスカラー曲率を比較します。例えば丸球面では $t\to-\infty$ で曲率は0に近づきますが、どの固定点でも消滅時刻に向け増加します。

## 4. 観測点を動かして比較する

二つの時空点を滑らかな曲線 $\gamma:[t_1,t_2]\to M$ で結びます。曲線の速度を $\dot\gamma(s)=d\gamma/ds$ とし、$|\dot\gamma|_{g(s)}$ はその時刻の計量で測った速さです。経路全体の曲率が正なら、その対数を微分して比較できます。

<a id="prop-rfl16-path-comparison"></a>

<!-- formal-statement-start -->
> **命題（ancient 解の経路に沿う曲率比較）**
>
> [ancient 解の微分 Harnack 評価](#thm-rfl16-ancient-harnack) の仮定を満たす解と、$t_1<t_2<T$ を取る。滑らかな曲線 $\gamma:[t_1,t_2]\to M$ に沿って $R(\gamma(s),s)>0$ とする。このとき

$$
R(\gamma(t_2),t_2)\ge
R(\gamma(t_1),t_1)
\exp\left(-\frac12\int_{t_1}^{t_2}
|\dot\gamma(s)|_{g(s)}^2\,ds\right).
$$

<!-- formal-statement-end -->

### 証明の見取り図

方向微分の係数2を曲線の連鎖律に合わせるため $V=\dot\gamma/2$ を選びます。Ricci を各時刻の計量に関する対称行列で表せば、非負固有値の和がスカラー曲率となります。この性質を使えば、曲率の比の下界を得ます。

<!-- proof-start -->
### 証明

$F(s)=R(\gamma(s),s)$ と置きます。$F'(s)=dF/ds$ は経路に沿う通常微分です。局所座標を $x^i$ とすると連鎖律により

$$
F'(s)=\partial_sR(\gamma(s),s)
+\sum_{i=1}^n\frac{\partial R}{\partial x^i}(\gamma(s),s)\frac{d\gamma^i}{ds}.
$$

第二項は時刻を固定した $dR(\dot\gamma)$ なので、

$$
F'(s)=\partial_sR+dR(\dot\gamma).
$$

[ancient 解の微分 Harnack 評価](#thm-rfl16-ancient-harnack) へ $V=\dot\gamma/2$ を代入すると

$$
F'(s)\ge-\tfrac12\operatorname{Ric}(\dot\gamma,\dot\gamma).
$$

[Ricci の対称性](../../GEO/GEO16/index.md#prop-geo16-ricci-symmetric) により、計量 $g(s)$ で定まる写像 $A$（$g(s)(Au,v)=\operatorname{Ric}(u,v)$）は自己共役です。

[実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral) により正規直交固有基底 $e_i$ を取り、固有値を $\rho_i$、速度成分を $w_i$ として

$$
\dot\gamma=\sum_i w_i e_i
$$

と書けます。非負曲率作用素から各固有値は非負です。跡がスカラー曲率であるため

$$
0\le\rho_i\le\sum_j\rho_j=R=F(s).
$$

従って

$$
\operatorname{Ric}(\dot\gamma,\dot\gamma)
=\sum_i\rho_i w_i^2\le F(s)\sum_iw_i^2
=F(s)|\dot\gamma|_{g(s)}^2.
$$

仮定 $F>0$ で割ることができ、対数の連鎖律から

$$
\frac{d}{ds}\log F(s)=\frac{F'(s)}{F(s)}
\ge-\frac12|\dot\gamma(s)|_{g(s)}^2.
$$

これを $t_1$ から $t_2$ まで積分します。

$$
\log F(t_2)-\log F(t_1)
\ge-\frac12\int_{t_1}^{t_2}|\dot\gamma|_{g(s)}^2\,ds.
$$

指数関数の単調性から結論です。
<!-- proof-end -->

定点経路なら積分は0で、時間単調性を再び得ます。曲率0の点では対数を取らず、[ancient 解の微分 Harnack 評価](#thm-rfl16-ancient-harnack) を用います。

## 5. 演習

<a id="ex-rfl16-a01"></a>

### RFL16-A01 有限開始時刻

- Level: A

[跡型評価](#thm-rfl16-trace-harnack) の仮定を満たす解が時刻2から5まで定義されているとし、開始時刻 $a=2$、$V=0$ とする。固定点で $R(x,3)=4$ なら、時刻5にどの下界が得られるか。

<!-- solution-start -->
[跡型評価](#thm-rfl16-trace-harnack) により

$$
\frac{d}{dt}((t-2)R(x,t))\ge0.
$$

時刻3から5へ積分すると $3R(x,5)\ge 1\cdot4$。従って $R(x,5)\ge4/3$。この評価単独から $R(x,5)\ge4$ は出ない。
<!-- solution-end -->

<a id="ex-rfl16-a02"></a>

### RFL16-A02 球面の時刻差

- Level: A

$S^3$ 上の丸い縮小解の消滅時刻を0とする。時刻 $-2,-1$ のスカラー曲率とその時間微分を求めよ。

<!-- solution-start -->
第2節の丸球面の計算で $n=3,T=0$ とすると倍率は $-4t$（$t<0$）。断面曲率は $-1/(4t)$ で、スカラー曲率は6倍だから

$$
R(t)=-\frac{3}{2t},\qquad \partial_tR=\frac{3}{2t^2}.
$$

時刻 $-2$ では $R=3/4$、微分は $3/8$。時刻 $-1$ では $R=3/2$、微分は $3/2$。両時刻で [ancient 解の評価](#thm-rfl16-ancient-harnack) の $V=0$ の結論を満たす。
<!-- solution-end -->

<a id="ex-rfl16-a03"></a>

### RFL16-A03 曲率作用素と Ricci

- Level: A

3次元で曲率行列を組 $23,31,12$ に関して $\operatorname{diag}(0,2,3)$ とする。Ricci の対角成分とスカラー曲率を求め、非負曲率作用素か判定せよ。

<!-- solution-start -->
外積基底 $(e_2\wedge e_3,e_3\wedge e_1,e_1\wedge e_2)$ における任意の成分列を $u=(u_1,u_2,u_3)^{\mathsf T}$ とします。曲率作用素の二次形式は $u^{\mathsf T}Cu=2u_2^2+3u_3^2$ なので非負。[3次元の曲率復元公式](../../RCG/RCG1/index.md#thm-rcg1-three-dimensional-curvature) で $C=(R/2)I-\rho$（$\rho$ は対応する接空間基底での Ricci 行列）です。跡を取ると $\operatorname{tr}C=3R/2-R=R/2=5$ なので、Ricci 行列は

$$
5I-\operatorname{diag}(0,2,3)=\operatorname{diag}(5,3,2).
$$

その跡は10。非負曲率作用素は正定値である必要はない。
<!-- solution-end -->

<a id="ex-rfl16-a04"></a>

### RFL16-A04 時間区間を判定する

- Level: A

$n\ge2$ とする。$\mathbb R^n$ 上の時間に依存しない標準計量が ancient 解か調べ、微分 Harnack 評価の各項を求めよ。

<!-- solution-start -->
標準座標の計量成分は定数であり、その空間微分が0なので [Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) から接続係数は0です。[曲率の定義](../../GEO/GEO16/index.md#def-geo16-curvature) から曲率も0です。従って時間微分0は $-2\operatorname{Ric}=0$ に一致する。全実時刻で正定値かつ滑らかであり、[ancient 解の定義](#def-rfl16-ancient) に該当する。各計量は完備、曲率作用素は零行列で一様有界。スカラー曲率、時間微分、方向微分、Ricci 項が全て0なので [ancient 解の評価](#thm-rfl16-ancient-harnack) では全方向で等号。
<!-- solution-end -->

<a id="ex-rfl16-b01"></a>

### RFL16-B01 円柱の全方向評価

- Level: B

$S^k\times\mathbb R^m$（$k\ge2,m\ge1$）上で、$g_S$ を単位丸球面の計量、$\delta$ を標準 Euclid 計量とする。計量 $g(t)=2(k-1)(-t)g_S+\delta$ を $t<0$ で考える。ancient 解であることを確認し、任意の接ベクトルについて微分 Harnack 評価の左辺を計算せよ。

<!-- solution-start -->
[直積解](../RFL1/index.md#prop-rfl1-product-flow) では球面成分の Ricci は $(k-1)g_S$、平坦成分と混合成分は0。計量の微分も球面成分だけ $-2(k-1)g_S$ となるので方程式を満たす。全負時刻で倍率が正であり、各計量は完備。[積の曲率](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) により曲率行列は球面の外積基底上で $K I$（$K=1/[2(k-1)(-t)]$）、混合と平坦の外積基底上で零、異なるブロック間も零です。従って全固有値は非負。有限閉時間区間の右端は0より小さいため曲率は一様有界。

[ancient 解の定義](#def-rfl16-ancient) を $T=0$ として満たし、微分 Harnack 評価の追加仮定も全て成立します。$V=(V_S,V_E)$ を球面・Euclid 成分に分解します。球面成分の Ricci は球面の現在の計量の $1/(-2t)$ 倍である。平坦成分は寄与しない。

$$
R=-\frac{k}{2t},\qquad
\partial_tR=\frac{k}{2t^2},\qquad dR(V)=0.
$$

従って [ancient 解の評価](#thm-rfl16-ancient-harnack) の左辺は

$$
\frac{k}{2t^2}-\frac1t|V_S|_{g(t)}^2>0.
$$

$t<0$ で第一項が正、第二項は非負である。
<!-- solution-end -->

<a id="ex-rfl16-b02"></a>

### RFL16-B02 時間始点の極限と上界

- Level: B

各区間 $[-j,-1]$ 上で曲率上界 $K_j$ があるが、$K_j$ の一様上界がないとする。時刻 $-1$ で $R=3$ の点において、他の仮定が全て成立するとき Harnack の時間始点項を求め、極限操作を正当化せよ。

<!-- solution-start -->
$j>1$ のとき [跡型評価](#thm-rfl16-trace-harnack) を各区間に適用できる。始点からの経過時間は $j-1$ なので、時間始点項は $3/(j-1)$ である。評価の他の項を $L$ と置けば

$$
L\ge-\frac{3}{j-1}
$$

が全ての整数 $j>1$ で成り立つ。$L$ は固定時刻・固定方向の値で $j$ に依存しない。右辺の極限は0なので $L\ge0$。曲率上界 $K_j$ は各適用の資格に必要だが、この不等式の右辺には現れない。
<!-- solution-end -->

<a id="ex-rfl16-b03"></a>

### RFL16-B03 符号条件を外した反例

- Level: B

$n\ge2$ とする。断面曲率 $-1$ の計量 $h$ を持つ完備双曲空間 $H^n$ 上で $g(t)=(1+2(n-1)t)h$ を $t\ge0$ で考える。非負曲率作用素の仮定を外した有限開始時刻の評価が $V=0$ で破れることを示せ。

<!-- solution-start -->
[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow) で $\operatorname{Ric}(h)=-(n-1)h$、計量微分は $2(n-1)h$ なので Ricci フローである。$c=1+2(n-1)t$ は正で、[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により各計量は完備、曲率ノルムは有限区間で一様有界です。一方、断面曲率は $-1/c$ で、曲率行列は $-I/c$ です。非負曲率作用素の条件だけが破れます。

$$
R=-\frac{n(n-1)}c,\qquad
\partial_tR=\frac{2n(n-1)^2}{c^2}.
$$

$t>0$ で [跡型評価](#thm-rfl16-trace-harnack) の左辺に $V=0$、$a=0$ を代入すると

$$
\partial_tR+\frac Rt
=\frac{n(n-1)(2(n-1)t-c)}{tc^2}
=-\frac{n(n-1)}{tc^2}<0.
$$

反応項 $2|\operatorname{Ric}|^2$ が正でも時間始点項の符号は保証されない。従って曲率作用素の非負性を削除した同じ評価は成立しない。
<!-- solution-end -->

<a id="ex-rfl16-c01"></a>

### RFL16-C01 有限開始時刻の経路比較

- Level: C

[跡型評価](#thm-rfl16-trace-harnack) の仮定を満たす解で、$a<t_1<t_2\le b$ とする。滑らかな経路 $\gamma$ に沿い $R>0$ と仮定する。次の評価を導け。

$$
R(\gamma(t_2),t_2)\ge
\frac{t_1-a}{t_2-a}R(\gamma(t_1),t_1)
\exp\left(-\frac12\int_{t_1}^{t_2}
|\dot\gamma|_{g(s)}^2\,ds\right).
$$

ancient 解ではどうなるか。

<!-- solution-start -->
$F(s)=R(\gamma(s),s)$ として、第4節と同じ連鎖律から $F'=dF/ds=\partial_sR+dR(\dot\gamma)$。 [跡型評価](#thm-rfl16-trace-harnack) に $V=\dot\gamma/2$ を代入する。

$$
F'(s)+\frac{F(s)}{s-a}
+\frac12\operatorname{Ric}(\dot\gamma,\dot\gamma)\ge0.
$$

[ancient 解の経路比較の証明](#prop-rfl16-path-comparison) と同じ固有基底での計算により、Ricci の非負固有値の和が $F(s)$ なので、各固有値は $F(s)$ 以下。従って Ricci 項は $F(s)|\dot\gamma|^2/2$ 以下である。これを上の不等式へ用い、正の $F$ で割ると

$$
\frac{F'}F\ge-\frac1{s-a}-\frac12|\dot\gamma|_{g(s)}^2.
$$

$s-a>0$ だから積分は

$$
\log\frac{F(t_2)}{F(t_1)}
\ge-\log\frac{t_2-a}{t_1-a}
-\frac12\int_{t_1}^{t_2}|\dot\gamma|_{g(s)}^2\,ds.
$$

指数関数を取れば目的の式となる。ancient 解で各有限時間区間に定理を適用できる場合は $a\to-\infty$ として、時間比 $(t_1-a)/(t_2-a)=1-(t_2-t_1)/(t_2-a)$ は1に収束する。経路と計量は固定しているので積分項は変わらない。[ancient 解の経路比較](#prop-rfl16-path-comparison) が得られる。
<!-- solution-end -->

## 6. Ricci フローの先へ

有限時間特異点を拡大して得られる ancient 解を調べるとき、曲率作用素の非負性・完備性・各有限閉時間区間での一様曲率上界がそろえば、この講の時間単調性と経路比較を使えます。極限の存在に必要な非崩壊条件や、極限の分類にはさらに別の議論が必要です。Hamilton の理論は、曲率発展、最大値原理、導関数評価、コンパクト性、自己相似解を組み合わせることで、Perelman の特異点解析へつながります。

## 参考文献

- R. S. Hamilton, [The Harnack estimate for the Ricci flow](https://doi.org/10.4310/jdg/1214453430), J. Differential Geom. 37 (1993), 225–243, Corollary 1.2.
- G. Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), 2002, §11.
