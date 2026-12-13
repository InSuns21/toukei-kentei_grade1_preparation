# PCP4 mu／nu汎関数・下界・スケール不変性

## 1. 密度を選び直しても破れない評価

前講の [PerelmanのWエントロピー](../PCP3/index.md#def-pcp3-w-entropy) は、計量だけでなく密度にも依存しました。非崩壊の証明では、小さな球に質量を集中させた密度を後から選び、その W がどれほど小さくなり得るかを調べます。特定の密度に対する W の増加だけでは、すべての密度に共通する下界は得られません。そこで密度全体にわたる下限を取ります。

以下、$M$ は空でない向き付き滑らかな閉（コンパクトで境界のない）$n$ 次元多様体とします。連結性は仮定しません。$g$ は滑らかな [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric)、$R$ はその [スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) です。

定義・尺度変換・時間比較は $n\ge2$、Sobolev 評価による一様下界は Poincaré 予想に必要な $n=3$ を含む $n\ge3$ で示します。

$dV_g$ は [Riemann 体積形式](../../GEO/GEO12/index.md#def-geo12-volume) による体積要素、$\nabla f$ は [計量勾配](../../GEO/GEO12/index.md#def-geo12-gradient) です。$C^\infty(M)$ は滑らかな実関数の集合とし、$\inf$ は指定された集合の下限（最大の下界）を表します。

正数 $\tau$ を固定し、規格化された滑らかな実関数全体を $\mathcal A(g,\tau)$ と書きます。

$$
\mathcal A(g,\tau)=\left\{f\in C^\infty(M):
\int_M(4\pi\tau)^{-n/2}e^{-f}dV_g=1\right\}.
$$

体積を $V=\int_M dV_g>0$ とすれば、空間定数 $f=\log V-(n/2)\log(4\pi\tau)$ が属するため、この集合は空ではありません。

<a id="def-pcp4-mu"></a>

<!-- formal-statement-start -->
> **定義（Perelmanのmu汎関数）**
>
> 空でない向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$（$n\ge2$）と $\tau>0$ に対して、規格化された滑らかな実関数 $f$ 全体にわたる [Wエントロピー](../PCP3/index.md#def-pcp3-w-entropy) の下限を

$$
\mu(g,\tau)=\inf_{f\in\mathcal A(g,\tau)}
\mathcal W(g,f,\tau)
$$

> とする。ここで $\mathcal A(g,\tau)$ は次の条件を満たす関数の集合である。

$$
\int_M(4\pi\tau)^{-n/2}e^{-f}dV_g=1.
$$

> 下限は拡張実数として取る。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp4-mu -->
**定義の確認**：標準平坦3次元トーラス $M=(\mathbb R/(2\pi\mathbb Z))^3$ を考えます。各座標を周期 $2\pi$ で同一視した空でない閉多様体で、Euclid計量と向きは平行移動で保たれるので商の上に定まります。

局所座標の計量行列は単位行列です。[体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) から体積密度は1、[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) から接続係数はすべて零です。[曲率の座標公式](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) では接続係数の微分も積も零となるため $R=0$ です。従って $V=(2\pi)^3$ です。

$\tau=1$ とし、空間定数 $f_0=\log V-\frac32\log(4\pi)$ を選びます。滑らかで、密度の規格化は

$$
(4\pi)^{-3/2}e^{-f_0}=\frac1V,\qquad
\int_M\frac1V\,dV_g=1
$$

です。定数なので $\nabla f_0=0$ です。[Wの定義](../PCP3/index.md#def-pcp3-w-entropy) に代入すると

$$
\mu(g,1)\le\mathcal W(g,f_0,1)
=\log V-\frac32\log(4\pi)-3.
$$

左辺は規格化を満たすすべての関数の下限なので、この一つの関数の値は上界になります。これだけから等号は言えません。
<!-- definition-example-end -->

さらに尺度も自由に変えます。曲率が正のモデルと平坦なモデルで、この二重の最適化の振る舞いは違います。

<a id="def-pcp4-nu"></a>

<!-- formal-statement-start -->
> **定義（Perelmanのnu汎関数）**
>
> 空でない向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$（$n\ge2$）に対して、[mu汎関数](#def-pcp4-mu) の正の尺度全体にわたる下限を

$$
\nu(g)=\inf_{\tau>0}\mu(g,\tau)
$$

> とする。下限は拡張実数として取る。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp4-nu -->
**定義の確認**：同じ平坦トーラス（$n=3$）に任意の $\tau>0$ を入れます。空間定数

$$
f_\tau=\log V-\frac n2\log(4\pi\tau)
$$

は滑らかで、密度は $1/V$、積分は1、勾配は零です。従って [Perelmanのmu汎関数](#def-pcp4-mu) はこの試験関数の W 以下です。また nu は全尺度の mu の下限なので

$$
\nu(g)\le\mu(g,\tau)
\le\log V-\frac n2\log(4\pi\tau)-n.
$$

例えば $\tau=e^k$（正整数 $k$）とすると右辺は定数から $nk/2$ を引いた値です。任意の負の実数より小さくできるため $\nu(g)=-\infty$ です。後で得る有限な尺度範囲の下界と矛盾しません。
<!-- definition-example-end -->

## 2. 平方根の密度で書き換える

球に集中した試験関数を作るには、対数より平方根が扱いやすくなります。$f\in\mathcal A(g,\tau)$ に対して

$$
v=(4\pi\tau)^{-n/4}e^{-f/2}
$$

と置けば $v>0$ は滑らかで、$\int_M v^2dV_g=1$ です。逆にこの条件を満たす $v$ から

$$
f=-2\log v-\frac n2\log(4\pi\tau)
$$

を作ると規格化が成立します。二つの変換は互いに逆です。空間定数 $\tau$ の微分は零なので $\nabla f=-2\nabla v/v$ です。これを [Wの定義](../PCP3/index.md#def-pcp3-w-entropy) に入れ、$\int v^2=1$ を使うと

$$
\begin{aligned}
W_\tau(v)
={}&4\tau\int_M|\nabla v|^2dV_g
+\tau\int_M Rv^2dV_g\\
&-\int_M v^2\log v^2dV_g\\
&-\frac n2\log(4\pi\tau)-n.
\end{aligned}
$$

ここで $W_\tau(v)$ は計量 $g$ を固定したときの $\mathcal W(g,f,\tau)$ の平方根表示です。添字 $\tau$ は微分ではなく時間尺度を指定しています。勾配項の係数4は対数の微分の係数2の二乗です。対数項の積分は密度の集中度を反映し、符号は負です。

次講では球の外で零になる滑らかな非負関数も使います。その場合は $s\log s$ を $s=0$ で0と定めて上の式を使います。これは $\lim_{s\downarrow0}s\log s=0$ による連続延長です。零点を持つ $v$ から直接滑らかな $f$ は作れませんが、次の近似で下限の比較ができます。

<a id="prop-pcp4-nonnegative-test"></a>

<!-- formal-statement-start -->
> **命題（非負試験関数によるmuの上界）**
>
> 空でない向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$（$n\ge2$）、$\tau>0$、滑らかな非負実関数 $v$ が与えられ、$\int_M v^2dV_g=1$ とする。
> $R$ をスカラー曲率として、次の量を考える。零点では $0\log0=0$ とする。

$$
\begin{aligned}
W_\tau(v)={}&\tau\int_M(4|\nabla v|^2+Rv^2)dV_g\\
&-\int_Mv^2\log v^2dV_g-\frac n2\log(4\pi\tau)-n.
\end{aligned}
$$

> このとき

$$
\mu(g,\tau)\le W_\tau(v)
$$

> が成立する。
<!-- formal-statement-end -->

正の関数で近似すれば、元の定義の許容集合を広げずに比較できます。

<!-- proof-start -->
### 証明

$\varepsilon>0$ とし、

$$
a_\varepsilon=\left(\int_M(v+\varepsilon)^2dV_g\right)^{1/2},
\qquad v_\varepsilon=(v+\varepsilon)/a_\varepsilon
$$

とします。$a_\varepsilon^2=1+2\varepsilon\int_M v\,dV_g+\varepsilon^2 V$ なので $a_\varepsilon\to1$。従って $v_\varepsilon\to v$ は一様であり、$\nabla v_\varepsilon=\nabla v/a_\varepsilon$ も一様に収束します。

曲率は有界で、$v_\varepsilon^2$ は共通の有界区間に入ります。そこで $s\log s$ の連続性と一様連続性を使えば、対数項の被積分関数も一様に収束します。体積が有限なので各積分は収束し、$W_\tau(v_\varepsilon)\to W_\tau(v)$ です。

各 $v_\varepsilon$ は正で滑らか、かつ二乗積分が1なので [mu汎関数の定義](#def-pcp4-mu) から $\mu(g,\tau)\le W_\tau(v_\varepsilon)$。極限を取れば結論を得ます。
<!-- proof-end -->

## 3. 長さと時間を同時に変える

計量を $cg$（$c>0$）に変えると長さは $\sqrt c$ 倍です。このとき時間尺度も $c$ 倍すれば W の値は変わりません。

<a id="thm-pcp4-scale"></a>

<!-- formal-statement-start -->
> **定理（muとnuの尺度不変性）**
>
> 空でない向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$（$n\ge2$）と正数 $c,\tau$ に対し

$$
\mu(cg,c\tau)=\mu(g,\tau),\qquad
\nu(cg)=\nu(g).
$$
<!-- formal-statement-end -->

鍵は規格化された関数の集合そのものが変わらないことです。

<!-- proof-start -->
### 証明

向きと整合する固定局所座標 $(x^1,\ldots,x^n)$ で $\partial_i=\partial/\partial x^i$ とします。計量成分と行列、逆行列を

$$
g_{ij}=g(\partial_i,\partial_j),\qquad
G=(g_{ij}),\qquad G^{-1}=(g^{ij})
$$

と書きます。上下に反復する添字は1から $n$ まで和を取ります。$cg$ の行列は $cG$ です。[体積形式の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) により

$$
dV_{cg}=\sqrt{\det(cG)}\,dx^1\cdots dx^n
=c^{n/2}dV_g.
$$

逆行列は $(cG)^{-1}=c^{-1}G^{-1}$ です。[Riemannian 勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate) から

$$
|\nabla f|_{cg}^2
=c^{-1}g^{ij}\partial_i f\,\partial_j f
=c^{-1}|\nabla f|_g^2.
$$

[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) に $cg$ を代入します。$c$ は空間定数なので

$$
\Gamma^k_{ij}(cg)
=\frac12 c^{-1}g^{k\ell}
c(\partial_i g_{j\ell}+\partial_j g_{i\ell}-\partial_\ell g_{ij})
=\Gamma^k_{ij}(g).
$$

[曲率の座標公式](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) は接続係数の空間微分と積から曲率作用素の成分を作るので、作用素は不変です。[Ricci 曲率とスカラー曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) では前者は曲率作用素のトレース（計量によらない縮約）であり、後者は逆計量を使う縮約です。従って

$$
\operatorname{Ric}_{cg,ij}=\operatorname{Ric}_{g,ij},
\qquad R_{cg}=c^{-1}g^{ij}\operatorname{Ric}_{g,ij}=c^{-1}R_g.
$$

重みについては

$$
(4\pi c\tau)^{-n/2}e^{-f}dV_{cg}
=(4\pi\tau)^{-n/2}e^{-f}dV_g.
$$

従って $\mathcal A(cg,c\tau)=\mathcal A(g,\tau)$ です。各許容 $f$ に対し、曲率・勾配の項も

$$
c\tau(R_{cg}+|\nabla f|_{cg}^2)
=\tau(R_g+|\nabla f|_g^2)
$$

となります。[PerelmanのWエントロピー](../PCP3/index.md#def-pcp3-w-entropy) から W は一致します。同一集合上で下限を取れば mu の等式です。

最後に $s=c\tau$ は正数全体の一対一対応なので

$$
\nu(cg)=\inf_{s>0}\mu(cg,s)
=\inf_{\tau>0}\mu(g,\tau)=\nu(g).
$$
<!-- proof-end -->

例えば $c=r^{-2}$、$\tau=r^2$ なら $\mu(r^{-2}g,1)=\mu(g,r^2)$ です。小さな半径 $r$ を単位尺度に拡大するとき、下界が同じ値で残ります。

## 4. 下限の時間比較

W の単調性は一つの密度の時間発展に沿う結果でした。mu の比較には、後の時刻で任意の試験密度を選んで前の時刻へ運ぶ必要があります。

ここで使う解析の入力を明記します。閉多様体の有限閉時間区間上で係数が滑らかで主部が一様正定値な線形放物型初期値問題は、滑らかな初期値から区間全体で一意な滑らかな解を持ちます。これは Hamilton, *Three-manifolds with positive Ricci curvature*, J. Differential Geom. 17 (1982), §6, Theorem 6（p.265、[原論文](https://math.cs.kitami-it.ac.jp/~kouno/paper/Hamilton1982.pdf)）の線形系で補助変数を零、結合項を零とした場合を用います。短時間存在だけでは任意の長さの区間の解を保証しないため、この全区間の線形定理が必要です。

<a id="thm-pcp4-time-comparison"></a>

<!-- formal-statement-start -->
> **定理（muとnuの時間単調性）**
>
> 空でない向き付き滑らかな閉 $n$ 次元多様体（$n\ge2$）上に滑らかな非正規化 Ricci フロー $g(t)$ が閉区間 $[a,b]$ で与えられているとする。任意の $s>0$ に対し

$$
\mu(g(b),s)\ge\mu(g(a),s+b-a).
$$

> また

$$
\nu(g(b))\ge\nu(g(a)).
$$
<!-- formal-statement-end -->

終端の W は初期の W 以上であり、初期の W は初期の mu 以上です。この二段階の比較は終端の密度の選択によらず成立します。

<!-- proof-start -->
### 証明

$b=a$ なら等号なので $b>a$ とします。$f_b\in\mathcal A(g(b),s)$ を任意に取り、

$$
u_b=(4\pi s)^{-n/2}e^{-f_b}
$$

を終端値とします。ここで $u_t=\partial u/\partial t$ は点 $x$ を固定した時間微分です。$\Delta_t$ は時刻 $t$ の計量の [Laplace–Beltrami作用素](../../GEO/GEO12/index.md#def-geo12-div-laplacian) です。[共役熱方程式](../PCP1/index.md#def-pcp1-conjugate-heat) は

$$
u_t=-\Delta_t u+Ru
$$

です。後退変数 $q=b-t$ と $U(x,q)=u(x,b-q)$ を使うと、連鎖律から

$$
\partial_q U(x,q)=-u_t(x,b-q)
$$

となります。従って

$$
\partial_q U=\Delta_{b-q}U-R(b-q)U,
\qquad U(0)=u_b
$$

です。主部の係数は逆計量で、$M\times[a,b]$ のコンパクト性と滑らかな正定値性から背景計量に対し一様正定値です。係数はすべて滑らかで、境界条件は不要です。この初期値問題に Hamilton (1982), §6, Theorem 6 を適用します。したがって $q\in[0,b-a]$ の解が得られます。

終端値はコンパクト性により正の最小値を持ち、曲率にも上界があります。[共役熱方程式の正値性の保存](../PCP1/index.md#prop-pcp1-positivity) により $u(t)>0$ です。[質量保存](../PCP1/index.md#thm-pcp1-duality) により全時刻で $\int_M u(t)dV_{g(t)}=1$ です。

ここで $\tau(t)=s+b-t$ と置きます。時間だけの関数なので $\tau'=d\tau/dt=-1$ です。

端点では $\tau(b)=s$、$\tau(a)=s+b-a$ で、全区間で正です。[Perelmanの対数密度](../PCP1/index.md#def-pcp1-log-density) により

$$
f(t)=-\log u(t)-\frac n2\log(4\pi\tau(t))
$$

が滑らかに定まり、$f(b)=f_b$ です。

[Wエントロピーの単調性公式](../PCP3/index.md#thm-pcp3-w-monotonicity) を $T=s+b$ として開区間 $(a,b)$ に適用し、端点までの連続性を使うと

$$
\begin{aligned}
\mathcal W(g(b),f_b,s)
&\ge\mathcal W(g(a),f(a),s+b-a)\\
&\ge\mu(g(a),s+b-a).
\end{aligned}
$$

最後の不等式は $f(a)$ が規格化されていることによります。右辺は $f_b$ に依存しないので、左辺を全終端値について下限にすれば mu の不等式です。最小値を取る関数の存在は使っていません。

さらにすべての $s>0$ に対し $\mu(g(a),s+b-a)\ge\nu(g(a))$。従って終端側の尺度について下限を取ると nu の比較が従います。拡張実数の順序でも成立します。
<!-- proof-end -->

固定した $s$ の mu が時間について増加するとは、この比較からは言えません。比較する初期尺度は $s+b-a$ です。nu は初期尺度を全体にわたって下限にするのでこのずれを吸収できますが、$\nu(g(a))=-\infty$ の場合には数値として有効な下界を与えません。

## 5. 初期計量の有限な尺度範囲での下界

次に必要なのは $0<\tau\le A$ のすべての尺度で同じ有限定数が使えることです。特に $\tau\downarrow0$ を除外できません。これを固定計量の Sobolev 評価から導きます。

以下 $n\ge3$ とします。指数とノルムを

$$
p=\frac{2n}{n-2},\qquad
\|v\|_p=\left(\int_M |v|^p dV_g\right)^{1/p}
$$

と置きます。まず $M$ が連結なら、[コンパクト多様体上のSobolev埋め込み](../../GA/GA2/index.md#thm-ga2-embedding) を $q=p$ に適用できます。

$H^1$ は一階弱微分まで二乗可積分な [Sobolev空間](../../GA/GA2/index.md#def-ga2-sobolev) です。[共変微分によるSobolevノルム](../../GA/GA2/index.md#prop-ga2-intrinsic-h1) で $H^1$ ノルムの二乗を勾配と二乗積分で評価します。

連結でない場合も、連結成分は開集合であり、コンパクト性から有限個 $M_1,\ldots,M_N$ です。各成分は閉多様体で、誘導計量に対して同じ二つの結果が使えます。成分ごとの定数を $C_i>0$、$v_i=v|_{M_i}$ とすると

$$
\|v_i\|_{L^p(M_i)}^2
\le C_i\int_{M_i}(|\nabla v_i|^2+v_i^2)dV_g.
$$

$a_i=\|v_i\|_{L^p(M_i)}^2\ge0$、$S=\sum_i a_i$ と置きます。$S>0$ なら $a_i/S\in[0,1]$ で、$p/2>1$ より $(a_i/S)^{p/2}\le a_i/S$ です。和を取ると $\sum_i a_i^{p/2}\le S^{p/2}$ となり、$S=0$ の場合も成立します。従って

$$
\|v\|_p^2
=\left(\sum_i a_i^{p/2}\right)^{2/p}
\le \sum_i a_i.
$$

$C=\max(1,C_1,\ldots,C_N)$ として成分ごとの不等式を加えれば（連結の場合も $N=1$ として）、

$$
\|v\|_p^2\le C\left(\int_M|\nabla v|^2dV_g
+\int_M v^2dV_g\right)
$$

がすべての滑らかな $v$ について成立します。$C$ は固定計量に依存します。

<a id="lem-pcp4-entropy-bound"></a>

<!-- formal-statement-start -->
> **補題（規格化密度の対数積分評価）**
>
> 空でない向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$（$n\ge3$）上ですべての滑らかな実関数 $w$ について、$p=2n/(n-2)$、$\|w\|_p=(\int_M |w|^p dV_g)^{1/p}$ と定数 $C>0$ による次の評価が成立するとする。

$$
\|w\|_p^2\le C\int_M (|\nabla w|^2+w^2)dV_g.
$$

> 滑らかな正関数 $v$ が $\int_Mv^2dV_g=1$ を満たし、$E=\int_M|\nabla v|^2dV_g$ とすると

$$
\int_M v^2\log v^2dV_g
\le\frac n2\log\big(C(E+1)\big).
$$
<!-- formal-statement-end -->

密度 $v^2$ を重みとして対数を平均し、対数の接線による上界を使います。指数 $p$ の選択により係数が $n/2$ になります。

<!-- proof-start -->
### 証明

測度 $dm=v^2dV_g$ は全質量1です。$h=v^{p-2}>0$ とし、$H=\int_M h\,dm=\int_Mv^p dV_g>0$ と置きます。

$x>0$ に対して $\log x\le x-1$ です。実際、$x-1-\log x$ の導関数は $1-1/x$ で、$x=1$ で最小値0を取ります。$x=h/H$ を入れて積分すると

$$
\int_M\log(h/H)dm
\le\int_M(h/H-1)dm=0.
$$

従って $(p-2)\int_M\log v\,dm\le\log H$。両辺に $2/(p-2)>0$ を掛ければ

$$
\begin{aligned}
\int_M v^2\log v^2dV_g
&\le\frac{2}{p-2}\log H\\
&=\frac p{p-2}\log\|v\|_p^2.
\end{aligned}
$$

$p-2=4/(n-2)$ なので $p/(p-2)=n/2$。Sobolev 評価と規格化から $\|v\|_p^2\le C(E+1)$ です。対数は増加関数なので結論を得ます。
<!-- proof-end -->

この評価を W に入れると、勾配の二乗が大きくなった場合にも線形項が対数項を抑えます。さらに尺度を勾配項と対数項の中で組み合わせます。

<a id="thm-pcp4-uniform-lower"></a>

<!-- formal-statement-start -->
> **定理（初期計量の有限尺度一様下界）**
>
> $(M,g)$ は空でない向き付き滑らかな閉 $n$ 次元 Riemann 多様体、$n\ge3$ とする。任意の有限な $A>0$ に対し、$g,A$ に依存する有限実数 $B$ が存在して

$$
\mu(g,\tau)\ge B
\qquad(0<\tau\le A)
$$

> が成り立つ。特に各正の有限尺度で mu は有限実数である。
<!-- formal-statement-end -->

曲率の下界と固定計量の Sobolev 定数だけを使い、$\tau$ の下端を正に取る必要はありません。

<!-- proof-start -->
### 証明

$R\ge-K$ となる $K\ge0$ を選びます。これは曲率の連続性とコンパクト性から可能です。規格化された任意の $f$ を取り、第2節の正関数 $v$ に変換します。

[規格化密度の対数積分評価](#lem-pcp4-entropy-bound) と $\int_M Rv^2dV_g\ge-K$ によって

$$
\begin{aligned}
W_\tau(v)\ge{}&
4\tau E-\tau K-\frac n2\log(C(E+1))\\
&-\frac n2\log(4\pi\tau)-n.
\end{aligned}
$$

ここで $y=8\tau(E+1)/n>0$ と置きます。$4\tau E=(n/2)y-4\tau$ であり、

$$
4\pi\tau C(E+1)=\frac{\pi Cn}{2}y.
$$

従って二つの対数を合わせて

$$
\begin{aligned}
W_\tau(v)\ge{}&
\frac n2(y-\log y)-\tau(K+4)\\
&-\frac n2\log(\pi Cn/2)-n.
\end{aligned}
$$

前の補題の証明で用いた $\log y\le y-1$ から $y-\log y\ge1$。また $\tau(K+4)\le A(K+4)$ なので

$$
W_\tau(v)\ge
-A(K+4)-\frac n2\log(\pi Cn/2)-\frac n2
=:B.
$$

$B$ は $\tau$ と $v$ に依存しません。すべての許容 $f$ について成立するため [mu汎関数](#def-pcp4-mu) の下限も $B$ 以上です。

一方、第1節の規格化された定数関数を使えば、各固定 $\tau>0$ で有限な W が上界になります。例えば $A=\tau$ として下界も得るので mu は有限実数です。
<!-- proof-end -->

単に $\tau$ を固定して対数項を評価するだけでは、$\tau$ が零に近づく際の一様性が見えません。$y$ に $\tau(E+1)$ を入れることで、尺度の対数と集中度の対数が一つになります。

## 6. 有限時間のフローへの適用

$g(t)$ が閉多様体上の滑らかな非正規化 Ricci フローで、時間区間が $0\le t<T$、$0<T<\infty$、次元が $n\ge3$ とします。

$r_0>0$ を固定して $0<r\le r_0$ とすると、[muの時間単調性](#thm-pcp4-time-comparison) を $a=0,b=t,s=r^2$ に適用して

$$
\mu(g(t),r^2)\ge\mu(g(0),r^2+t)
$$

を得ます。右辺の尺度は $0<r^2+t\le r_0^2+T$ です。[初期計量の有限尺度一様下界](#thm-pcp4-uniform-lower) に $A=r_0^2+T$ を入れると

$$
\mathcal W(g(t),f,r^2)\ge\mu(g(t),r^2)\ge B
$$

がすべての規格化された $f$ について成立します。$B$ は初期計量・$T$・$r_0$ にのみ依存します。第2節の [非負試験関数によるmuの上界](#prop-pcp4-nonnegative-test) も使えば、球の外で零となる滑らかな非負の規格化関数についても $W_{r^2}(v)\ge B$ です。

次講では局所的な体積が極端に小さい球から W の小さい試験関数を構成します。この大域下界と矛盾させるのが非崩壊への道筋です。

## 7. 演習

<a id="ex-pcp4-a01"></a>
### PCP4-A01 定数試験関数の上界

- Level: A

体積 $V$ の閉 $n$ 次元 Riemann 多様体で平均スカラー曲率を $\bar R=V^{-1}\int_M R\,dV_g$ とする。定数試験関数から mu の上界を求めよ。

<!-- solution-start -->
規格化から

$$
(4\pi\tau)^{-n/2}e^{-f}V=1,\qquad
f=\log V-\frac n2\log(4\pi\tau).
$$

この関数は滑らかで密度は $1/V$、勾配は零です。[Wの定義](../PCP3/index.md#def-pcp3-w-entropy) に代入すると曲率項は $\tau\bar R$、残りは $f-n$ です。従って [Perelmanのmu汎関数](#def-pcp4-mu) から

$$
\mu(g,\tau)\le\tau\bar R+\log V-\frac n2\log(4\pi\tau)-n.
$$

一つの試験関数の計算は下界ではなく上界を与えます。
<!-- solution-end -->

<a id="ex-pcp4-a02"></a>
### PCP4-A02 密度変換の係数

- Level: A

$\int v^2dV_g=1$、$v>0$ が滑らかとする。$f=-2\log v-(n/2)\log(4\pi\tau)$ の規格化と W の勾配項の係数を確認せよ。

<!-- solution-start -->
指数を取ると

$$
e^{-f}=v^2(4\pi\tau)^{n/2},\qquad
(4\pi\tau)^{-n/2}e^{-f}=v^2
$$

なので積分は1です。空間微分では $\tau$ は定数なので $\nabla f=-2\nabla v/v$ です。従って

$$
|\nabla f|^2v^2=4|\nabla v|^2.
$$

積分に $\tau$ を掛けると勾配項は $4\tau\int_M|\nabla v|^2dV_g$ です。さらに [Wの定義](../PCP3/index.md#def-pcp3-w-entropy) の密度に関する $f$ の平均は、規格化を使って

$$
\int_M f v^2dV_g
=-\int_M v^2\log v^2dV_g-\frac n2\log(4\pi\tau)
$$

です。
<!-- solution-end -->

<a id="ex-pcp4-a03"></a>
### PCP4-A03 半径の拡大

- Level: A

$r=1/5$ の尺度における $\mu(g,r^2)$ を、尺度1で評価できる計量を求めよ。拡大後の体積要素と曲率も求めよ。

<!-- solution-start -->
[尺度不変性](#thm-pcp4-scale) の $c=r^{-2}=25$ を用いると $cr^2=1$ なので $\mu(g,r^2)=\mu(25g,1)$。長さは5倍、体積要素は $25^{n/2}dV_g=5^ndV_g$、スカラー曲率は $R/25$ です。時間尺度のみを25倍する操作ではこの不変性は得られません。
<!-- solution-end -->

<a id="ex-pcp4-a04"></a>
### PCP4-A04 nuが無限に小さくなる条件

- Level: A

固定した空でない向き付き滑らかな閉 $n$ 次元 Riemann 多様体（$n\ge2$）の平均スカラー曲率 $\bar R=V^{-1}\int_M R\,dV_g\le0$ とする。$\nu(g)$ を求めよ。

<!-- solution-start -->
[A01](#ex-pcp4-a01) の上界で $\tau\bar R\le0$ なので

$$
\mu(g,\tau)\le\log V-\frac n2\log(4\pi\tau)-n.
$$

$\tau\to\infty$ で右辺が $-\infty$ となるので、[Perelmanのnu汎関数](#def-pcp4-nu) によれば $\nu(g)=-\infty$ です。有限尺度で mu が有限であることは、無限に広い尺度範囲で下界があることを意味しません。
<!-- solution-end -->

<a id="ex-pcp4-b01"></a>
### PCP4-B01 対数評価の係数

- Level: B

$n=3$、$\int v^2dV_g=1$、$v>0$、$\|v\|_6^2\le 2(E+1)$ とする。ただし $E=\int|\nabla v|^2dV_g$。対数の接線による評価を直接使って $\int v^2\log v^2dV_g$ の上界を求めよ。

<!-- solution-start -->
$dm=v^2dV_g$、$h=v^4$、$H=\int v^6dV_g$ とすれば $\int h/H\,dm=1$。$\log(h/H)\le h/H-1$ を積分して $4\int\log v\,dm\le\log H$。従って

$$
\begin{aligned}
\int v^2\log v^2dV_g
&\le\tfrac12\log H\\
&=\tfrac32\log\|v\|_6^2\\
&\le\tfrac32\log(2(E+1)).
\end{aligned}
$$

これは [規格化密度の対数積分評価](#lem-pcp4-entropy-bound) の $n=3,C=2$ の場合です。$H=\|v\|_6^6$ であるため係数は $3/2$ です。
<!-- solution-end -->

<a id="ex-pcp4-b02"></a>
### PCP4-B02 具体的な一様下界

- Level: B

$n=3$、$R\ge-2$、Sobolev 評価の定数 $C=2$、$0<\tau\le1$ とする。W の下界を $v,\tau$ に依存しない数式で求めよ。

<!-- solution-start -->
[B01](#ex-pcp4-b01) の結果と曲率下界から

$$
W_\tau(v)\ge4\tau E-2\tau-\tfrac32\log(8\pi\tau(E+1))-3.
$$

$y=8\tau(E+1)/3$ と置けば $4\tau E=3y/2-4\tau$、$8\pi\tau(E+1)=3\pi y$。従って

$$
W_\tau(v)\ge\tfrac32(y-\log y)-6\tau-\tfrac32\log(3\pi)-3.
$$

$y-\log y\ge1$、$\tau\le1$ だから $W_\tau(v)\ge-15/2-(3/2)\log(3\pi)$。[有限尺度一様下界](#thm-pcp4-uniform-lower) の $A=1,K=2,C=2$ と一致します。
<!-- solution-end -->

<a id="ex-pcp4-b03"></a>
### PCP4-B03 下限と時間の向き

- Level: B

閉多様体上の滑らかな Ricci フローの時刻 $a=1,b=4$ において $\mu(g(1),\sigma)\ge-5$ が $0<\sigma\le4$ の全尺度で成立するとする。時刻4で $0<s\le1$ の mu の下界を求めよ。また時刻4で一つの試験関数の W が $-3$ であったことだけで同じ下界を導けるか。

<!-- solution-start -->
[muの時間単調性](#thm-pcp4-time-comparison) により $\mu(g(4),s)\ge\mu(g(1),s+3)$。$0<s\le1$ なら $3<s+3\le4$ なので仮定の範囲に入り、$\mu(g(4),s)\ge-5$ です。

一つの試験関数が W の値 $-3$ を持つ場合、得られるのは $\mu(g(4),s)\le-3$ だけです。別の密度で $-5$ より小さい W が存在しないことは保証しません。時間比較の証明では任意の終端密度を前に運んだことが不可欠です。
<!-- solution-end -->

<a id="ex-pcp4-c01"></a>
### PCP4-C01 小尺度の崩壊を排除するための準備

- Level: C

閉3次元多様体の滑らかな非正規化 Ricci フローが $0\le t<T=2$ で存在するとする。初期計量で $R\ge-1$、Sobolev 評価の定数 $C=3$ とする。$0<r\le1/2$ を考える。

1. 初期計量について必要な尺度範囲を決定し、一様下界 $B$ を計算せよ。
2. 時刻 $t$ の計量を $r^{-2}g(t)$ に変えたとき、尺度1の mu の下界を示せ。
3. この拡大計量上の滑らかな非負関数 $v$ が二乗積分1で、$W_1(v)<B$ なら矛盾することを示せ。零点があってもよい理由を説明せよ。

<!-- solution-start -->
1. [時間単調性](#thm-pcp4-time-comparison) で初期尺度は $\sigma=r^2+t$。従って $0<\sigma\le 1/4+2=9/4$ です。[有限尺度一様下界](#thm-pcp4-uniform-lower) の証明中の定数に $A=9/4,K=1,C=3,n=3$ を代入します。

$$
B=-\frac94(1+4)-\frac32\log(9\pi/2)-\frac32
=-\frac{51}{4}-\frac32\log(9\pi/2).
$$

2. [尺度不変性](#thm-pcp4-scale) に $c=r^{-2}$、$\tau=r^2$ を代入すると $\mu(r^{-2}g(t),1)=\mu(g(t),r^2)$ です。第1問の尺度範囲と時間単調性から

$$
\mu(r^{-2}g(t),1)\ge\mu(g(0),r^2+t)\ge B.
$$

$t=0$ でも初期下界から成立します。

3. [非負試験関数によるmuの上界](#prop-pcp4-nonnegative-test) を拡大計量、$\tau=1$ に適用します。$v$ が零点を持っても

$$
v_\varepsilon=\frac{v+\varepsilon}{\|v+\varepsilon\|_2}
$$

は滑らかで正、二乗積分1です。ここで $\varepsilon>0$、$\|\cdot\|_2$ は拡大計量での二乗積分の平方根です。

$v_\varepsilon$ とその勾配は一様に $v$ とその勾配へ収束し、$s\log s$ の連続延長により $W_1(v_\varepsilon)\to W_1(v)$ です。各 $\varepsilon$ について

$$
W_1(v_\varepsilon)\ge\mu(r^{-2}g(t),1)\ge B
$$

なので極限でも $W_1(v)\ge B$。仮定 $W_1(v)<B$ と矛盾します。

この問題では、球の体積を使って実際にそのような試験関数を構成することまでは要求していません。その局所評価が次講の課題です。
<!-- solution-end -->

## 参考文献

- G. Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), 2002, §3（W と mu）、§4（局所非崩壊）。
- R. S. Hamilton, Three-manifolds with positive Ricci curvature, J. Differential Geom. 17 (1982), 255–306, §6, Theorem 6（線形放物型方程式の全区間存在）。
