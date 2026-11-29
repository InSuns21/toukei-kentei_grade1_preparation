# RCG3 Jacobi場とRiccati方程式・Laplace比較

前提：[RCG2](../RCG2/index.md)。曲率の符号は [RCG1](../RCG1/index.md) と同じです。

## 1. 一本の測地線から距離球面全体の広がりへ

前講の [Hessian 比較定理](../RCG2/index.md#thm-rcg2-hessian-comparison) では、放射方向を含む全ての平面の断面曲率に下界を要求しました。しかし体積の増え方を調べたいなら、各方向の二階微分を別々に知る必要はありません。その和を直接評価できないでしょうか。

連結完備で境界のない $n\ge2$ 次元 Riemann 多様体 $(M,g)$ の点 $p$ と単位ベクトル $u\in T_pM$ を固定します。$\gamma(t)=\exp_p(tu)$ とし、$d=n-1$ と書きます。ここで $d$ は次元を表す整数であり、距離関数は $r(q)=d_g(p,q)$ と表記します。

[GEO15 の切断時刻](../../GEO/GEO15/index.md#def-geo15-cut-time) を $c_p(u)$ とします。$0<t<c_p(u)$ では [切断点集合の外での距離の滑らかさ](../RCG2/index.md#thm-rcg2-distance-regularity) が使え、$\nabla r(\gamma(t))=\dot\gamma(t)$ です。

放射方向に直交する空間を $N_t=\dot\gamma(t)^\perp$ とします。

$N_0=u^\perp$ の正規直交基底を平行移動して $E_1(t),\ldots,E_d(t)$ を作ります。

[平行移動の等長性](../../GEO/GEO13/index.md#prop-geo13-parallel-isometry) と[測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation)により、各時刻でこれは $N_t$ の正規直交基底です。

以後、$N_t$ のベクトルをこの基底で列ベクトルとして表します。

基底の共変微分は0なので、共変微分は成分の通常の微分になります。

$R_t$ は $X\mapsto R(X,\dot\gamma)\dot\gamma$ のこの基底での $d\times d$ 行列です。

[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries) により出力は $N_t$ に属し、$R_t$ は対称です。

[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) に $\dot\gamma$ を加えた正規直交基底を代入すると

$$
\operatorname{tr}R_t
=\sum_{i=1}^d g(R(E_i,\dot\gamma)\dot\gamma,E_i)
=\operatorname{Ric}(\dot\gamma,\dot\gamma).
$$

放射方向自身の項は曲率の反対称性により0です。

[GEO17 の Jacobi 場](../../GEO/GEO17/index.md#def-geo17-jacobi) は測地線の初期条件を少し変えたときのずれを表します。初速度の変化を一つだけではなく、全ての法方向について並べた行列を考えます。

<a id="def-rcg3-jacobi-tensor"></a>

<!-- formal-statement-start -->
> **定義（放射 Jacobi テンソル）**
> $n\ge2$ 次元 Riemann 多様体の単位速測地線 $\gamma:[0,T]\to M$ に沿う法空間 $\dot\gamma(t)^\perp$ の平行正規直交基底を取る。
>
> $d=n-1$、$R_t$ は $X\mapsto R(X,\dot\gamma)\dot\gamma$ のこの基底での行列とする。
>
> 次の行列初期値問題の解 $J$ を放射 Jacobi テンソルとする。
>
$$
J''+R_t J=0,\qquad J(0)=0,\qquad J'(0)=I_d.
$$
>
> 各列は $N_t$ に値を持つ Jacobi 場の成分を表す。
<!-- formal-statement-end -->

各列について線形二階常微分方程式の初期値一意性が使えるので、この行列は一意に定まります。

任意の初期微分 $w\in N_0$ の成分を $v$ と書くと、対応する場の成分は $J(t)v$ です。

実際、その初期値は0、初期微分は $I_d v=v$ で、方程式も線形性により成立します。

<!-- definition-example-start: def-rcg3-jacobi-tensor -->
**定義の確認**：Euclid 空間では $R_t=0$ なので $J(t)=tI_d$ です。$J''=0$、$J(0)=0$、$J'(0)=I_d$ を全て満たします。例えば三次元で $u=(0,0,1)$、$w=(a,b,0)$ とすると $J(t)$ の作用は $(ta,tb,0)$ です。これは $\gamma_s(t)=t(u+sw)$ を $s=0$ で微分した結果でもあります。
<!-- definition-example-end -->

[GEO17 の指数写像の微分と Jacobi 場](../../GEO/GEO17/index.md#prop-geo17-exp-jacobi) から、基底による同一視を戻すと $J(t)v$ は $(d\exp_p)_{tu}(tw)$ の成分です。

[GEO17 の共役点](../../GEO/GEO17/index.md#def-geo17-conjugate) が生じるとは、両端が0である非零 Jacobi 場が存在することです。

その放射成分を $h=g(Y,\dot\gamma)$ と置きます。

[測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation)から $h''=g(Y'',\dot\gamma)$、Jacobi 方程式と曲率の反対称性から $h''=-g(R(Y,\dot\gamma)\dot\gamma,\dot\gamma)=0$ です。

両端が0なら一次関数 $h$ は恒等的に0です。

従ってその場は法方向にあり、初期微分は非零です。

逆に $J(t)v=0$ となる非零 $v$ があれば、初期微分が $v$ である非零の場が両端で0です。

こうして $J(t)$ の非可逆性と共役点の存在が同値になります。

特に $0<t<c_p(u)$ では共役点がないことが [距離の滑らかさの定理](../RCG2/index.md#thm-rcg2-distance-regularity) の証明で示されているので、$J(t)$ は可逆です。切断時刻と最初の共役時刻は必ずしも一致しません。

## 2. 二階の方程式から一階の方程式へ

$J$ は初速度のずれを現在のずれに変換します。現在のずれを入力として、その変化率を直接出力できる行列が欲しくなります。現在の成分が $x=Jv$ なら、変化率は $J'v=J'J^{-1}x$ です。

<a id="def-rcg3-radial-shape-operator"></a>

<!-- formal-statement-start -->
> **定義（放射 Jacobi テンソルの対数微分）**
> 放射 Jacobi テンソル $J$ が可逆な時刻に、その対数微分を
>
$$
S(t)=J'(t)J(t)^{-1}
$$
>
> と定める。
<!-- formal-statement-end -->

ここで対数微分という名称はスカラーの $f'/f$ に対応します。行列の対数を計算したものではなく、積の順序も固定されています。

<!-- definition-example-start: def-rcg3-radial-shape-operator -->
**定義の確認**：Euclid 空間では $t>0$ で $J=tI_d$ が可逆であり、$J'=I_d$、$J^{-1}=t^{-1}I_d$ です。よって $S=t^{-1}I_d$。現在のずれ $x$ の変化率は $x/t$ となり、初期微分 $v$ に一致します。
<!-- definition-example-end -->

この行列が対称になることは後で和を評価するときに重要です。さらに、もとの [Jacobi 方程式](../../GEO/GEO17/index.md#thm-geo17-geodesic-variation-jacobi) を使えば逆行列の微分から一階の方程式が得られます。

<a id="prop-rcg3-matrix-riccati"></a>

<!-- formal-statement-start -->
> **命題（行列 Riccati 方程式）**
> 単位速測地線に沿う放射 Jacobi テンソル $J$ とその対数微分 $S$ を考える。$J$ が可逆な時刻の区間で $S$ は対称行列であり、
>
$$
S'+S^2+R_t=0
$$
>
> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

行列 $J^{\mathsf T}J'-J'^{\mathsf T}J$ は曲率行列の対称性によって時間に依存しません。初期条件からこれは0であり、逆行列を両側から掛けると $S$ の対称性が得られます。その後 $S$ を微分します。

<!-- proof-start -->
### 証明

$W=J^{\mathsf T}J'-J'^{\mathsf T}J$ と置きます。積の微分により

$$
W'=J^{\mathsf T}J''-J''^{\mathsf T}J.
$$

[放射 Jacobi テンソルの定義](#def-rcg3-jacobi-tensor) から $J''=-R_tJ$ なので

$$
W'=-J^{\mathsf T}R_tJ+J^{\mathsf T}R_t^{\mathsf T}J=0.
$$

初期条件から $W(0)=0$、従って全時刻で $J^{\mathsf T}J'=J'^{\mathsf T}J$。左から $(J^{-1})^{\mathsf T}$、右から $J^{-1}$ を掛けると

$$
J'J^{-1}=(J^{-1})^{\mathsf T}J'^{\mathsf T}.
$$

右辺は $S^{\mathsf T}$ です。

次に $JJ^{-1}=I_d$ を微分すると

$$
J'J^{-1}+J(J^{-1})'=0.
$$

左から $J^{-1}$ を掛けて

$$
(J^{-1})'=-J^{-1}J'J^{-1}.
$$

従って

$$
S'=J''J^{-1}-J'J^{-1}J'J^{-1}.
$$

$J''=-R_tJ$ を代入すれば $S'=-R_t-S^2$ となります。
<!-- proof-end -->

## 3. 距離の Laplace--Beltrami 作用素と Ricci 曲率

$0<t<c_p(u)$ で、$X\in N_t$ の成分を $x$ とします。

[距離 Hessian の指数形式表示](../RCG2/index.md#prop-rcg2-hessian-index) の証明では、始点0、終点 $X$ の Jacobi 場 $Y$ に対して $\nabla_X\nabla r=Y'(t)$ が示されました。

ここでは $Y$ の成分は時刻 $\tau$ で $J(\tau)J(t)^{-1}x$ です。

よって $Y'(t)$ の成分は $S(t)x$ です。

$Y$ と混同しないよう、任意の別の法ベクトル $Z$ の成分を $z$ と書くと、[距離関数の Hessian](../RCG2/index.md#def-rcg2-distance-hessian) の定義により

$$
\operatorname{Hess}r(X,Z)=z^{\mathsf T}S(t)x.
$$

半径方向の Hessian は0なので、全接空間での Hessian の跡は $S$ の跡です。

[GEO12 の Laplace--Beltrami 作用素](../../GEO/GEO12/index.md#def-geo12-div-laplacian) は $\Delta_g f=\operatorname{div}_g\nabla f$ でした。

この発散が共変微分の跡であることを確認します。

向きは局所的に選べば十分です。

局所正規直交標構 $e_1,\ldots,e_n$ を向きに整合させると体積形式 $\mu$ は $\mu(e_1,\ldots,e_n)=1$ を満たします。

ベクトル場 $V$ による [Lie 微分](../../GEO/GEO7/index.md#def-geo7-lie-derivative) をこの標構で評価すると

$$
(\mathcal L_V\mu)(e_1,\ldots,e_n)
=-\sum_{i=1}^n g([V,e_i],e_i).
$$

これは第 $i$ 引数を $[V,e_i]$ に置換した体積形式の値が、その $e_i$ 成分だけを残すためです。捩率0より $[V,e_i]=\nabla_V e_i-\nabla_{e_i}V$ で、計量両立性と $g(e_i,e_i)=1$ より $g(\nabla_V e_i,e_i)=0$。従って

$$
\operatorname{div}_g V=\sum_{i=1}^n g(\nabla_{e_i}V,e_i).
$$

$V=\nabla r$ を代入すると

$$
m(t):=\Delta_g r(\gamma(t))=\operatorname{tr}S(t).
$$

これは距離球面の各法方向への広がり率を合計した量です。正の値なら局所的に広がり、負なら縮む方向にあります。

<a id="prop-rcg3-trace-riccati"></a>

<!-- formal-statement-start -->
> **命題（跡 Riccati 不等式）**
> 連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体で、点 $p$ からの単位速放射測地線 $\gamma$ の切断時刻より前の正の時刻を考える。
>
> $r=d_g(p,\cdot)$、$m(t)=\Delta_g r(\gamma(t))$、$d=n-1$ とし、$S$ を放射 Jacobi テンソルの対数微分とする。
>
> このとき
>
$$
m'=-\operatorname{tr}(S^2)-\operatorname{Ric}(\dot\gamma,\dot\gamma)
$$
>
> であり、
>
$$
m'+\frac{m^2}{d}+\operatorname{Ric}(\dot\gamma,\dot\gamma)\le0.
$$
>
> 後者の等号は、その時刻で $S=(m/d)I_d$ の場合に限る。
<!-- formal-statement-end -->

### 証明の見取り図

行列 Riccati 方程式の跡を取ると、曲率項は Ricci 曲率に変わります。二乗の跡は平均の二乗より小さくなれないので、不等式になります。

<!-- proof-start -->
### 証明

[行列 Riccati 方程式](#prop-rcg3-matrix-riccati) の跡を取り、第1節の $\operatorname{tr}R_t=\operatorname{Ric}(\dot\gamma,\dot\gamma)$ を使うと最初の等式を得ます。

$S$ は対称なので

$$
\operatorname{tr}(S^2)=\sum_{i,j=1}^d S_{ij}^2.
$$

対角成分の和が $m$ であることから

$$
\operatorname{tr}(S^2)-\frac{m^2}{d}
=\sum_{i=1}^d(S_{ii}-m/d)^2
+\sum_{i\ne j} S_{ij}^2\ge0.
$$

これは跡に対する Cauchy--Schwarz の不等式を、等号条件も分かる形で書いたものです。全ての二乗が0になるのは $S=(m/d)I_d$ のときに限ります。跡の等式へ代入すれば所望の不等式です。
<!-- proof-end -->

Ricci 曲率が下から抑えられていれば、方向ごとの曲率を知らなくても $m$ を支配する微分不等式が得られます。

ただし $t=0$ では $J(0)=0$ なので $S$ や $m$ に有限の初期値を与えることはできません。

始点近くの発散の仕方を合わせて比較する必要があります。

## 4. 特異な初期条件から Laplace 比較を導く

$J''(0)=-R_0 J(0)=0$ です。滑らかな係数を持つ方程式なので Taylor 展開から

$$
J(t)=tI_d+O(t^3),\qquad J'(t)=I_d+O(t^2).
$$

ここで $O(t^j)$ は行列の各成分が絶対値で定数倍の $t^j$ 以下になることを表します。$J/t=I_d+B(t)$ と書くと $B=O(t^2)$ で、逆行列は原点近傍で有界です。恒等式

$$
(I_d+B)^{-1}-I_d=-(I_d+B)^{-1}B
$$

より $(I_d+B)^{-1}=I_d+O(t^2)$。従って

$$
S(t)=\frac1tI_d+O(t),\qquad m(t)=\frac dt+O(t).
$$

模型の [比較関数](../../GEO/GEO18/index.md#def-geo18-model-space) $s_k$ は $s_k''+ks_k=0$、$s_k(0)=0$、$s_k'(0)=1$ の解です。

$s_k>0$ の区間では $b_k=s_k'/s_k$ と置けます。

商の微分から $b_k'=-k-b_k^2$、始点近くでは $b_k=1/t+O(t)$ です。

<a id="thm-rcg3-laplacian-comparison"></a>

<!-- formal-statement-start -->
> **定理（Laplace 比較定理）**
> 連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体 $(M,g)$ の点 $p$、単位ベクトル $u$、放射測地線 $\gamma(t)=\exp_p(tu)$ を取る。$d=n-1$、$0<L<c_p(u)$ とする。実数 $k$ に対し、$s_k$ は初期値 $s_k(0)=0$、$s_k'(0)=1$ を持つ方程式 $s_k''+ks_k=0$ の解とする。
>
> $0<t\le L$ で $s_k(t)>0$ かつ
>
$$
\operatorname{Ric}(\dot\gamma(t),\dot\gamma(t))\ge dk
$$
>
> と仮定する。このとき $r=d_g(p,\cdot)$ に対して
>
$$
\Delta_g r(\gamma(L))\le d\frac{s_k'(L)}{s_k(L)}.
$$
>
> $k>0$ の場合には模型の条件として $L<\pi/\sqrt{k}$ が必要である。
<!-- formal-statement-end -->

### 証明の見取り図

$m$ と模型の値 $db_k$ は始点で同じ $d/t$ の発散を持ちます。差の微分不等式に $s_k^2$ を掛けると左辺が一つの積の微分になるため、始点の特異性を消して積分できます。

<!-- proof-start -->
### 証明

[跡 Riccati 不等式](#prop-rcg3-trace-riccati) に Ricci 下界を代入すると

$$
m'+m^2/d+dk\le0.
$$

$b=b_k$、$w=m-db$ と置きます。$db'=-dk-db^2$ なので

$$
w'=m'-db'\le -m^2/d+db^2.
$$

$m=db+w$ を代入して二乗を展開すると

$$
w'+2bw\le-w^2/d.
$$

$s=s_k$ は正で $s'/s=b$ だから

$$
(s^2w)'=s^2(w'+2bw)\le -s^2w^2/d\le0.
$$

任意の $0<\varepsilon<L$ について積分すると

$$
s(L)^2w(L)\le s(\varepsilon)^2w(\varepsilon).
$$

始点で $w=O(t)$、$s=t+O(t^3)$ なので右辺は $O(\varepsilon^3)$。$\varepsilon\downarrow0$ とすれば $s(L)^2w(L)\le0$。$s(L)>0$ なので $w(L)\le0$、すなわち $m(L)\le db(L)$ です。
<!-- proof-end -->

等号の仕組みも確認できます。非負の量

$$
E(t)=\operatorname{tr}(S^2)-m^2/d
+\operatorname{Ric}(\dot\gamma,\dot\gamma)-dk
$$

を使うと、上の積の微分は正確には

$$
(s^2w)'=-s^2(w^2/d+E).
$$

$w(L)=0$ なら、始点での積の極限も0なので、単調な $s^2w$ は $(0,L]$ で恒等的に0です。

$s>0$ だから $w=0$、さらに $E=0$。

従って全区間で $S=bI_d$ と $\operatorname{Ric}(\dot\gamma,\dot\gamma)=dk$ が成立します。

[行列 Riccati 方程式](#prop-rcg3-matrix-riccati) に代入すると $R_t=-(b'+b^2)I_d=kI_d$ です。

これは一本の放射測地線に沿う結論であり、多様体全体が定曲率とは限りません。

## 5. 三つの模型と体積への接続

[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) により、定曲率 $k$ なら $R_t=kI_d$ です。[放射 Jacobi テンソルの定義](#def-rcg3-jacobi-tensor) に $J=s_k I_d$ を代入すると、方程式と二つの初期条件を満たします。一意性からこれが解です。

| 曲率 $k$ | $J(t)$ | $S(t)$ | $\Delta_g r$ |
|---|---|---|---|
| $0$ | $tI_d$ | $I_d/t$ | $d/t$ |
| $1/a^2$ | $a\sin(t/a)I_d$ | $\cot(t/a)I_d/a$ | $d\cot(t/a)/a$ |
| $-1/a^2$ | $a\sinh(t/a)I_d$ | $\coth(t/a)I_d/a$ | $d\coth(t/a)/a$ |

$a>0$ とします。標準球面では $0<t<\pi a$、標準双曲空間および Euclid 空間では $0<t<\infty$ です。球面では赤道で跡が0となり、南極へ近づくと負に発散します。双曲空間では遠方でも $d/a$ に近づきます。

法方向の単位立方体を $J$ がどれだけ拡大するかは $\det J$ で測れます。

始点近くで $\det J/t^d\to1$ で、切断時刻より前に行列は退化しないので $\det J>0$ です。

次講ではこの量を極座標での体積密度として使います。

今回は演習で、その対数微分が $m$ になる理由と比較の帰結を確かめます。

## 6. 演習

<a id="ex-rcg3-a01"></a>
### RCG3-A01 初期微分からの Jacobi テンソル

- Level: A

四次元 Euclid 空間で放射 Jacobi テンソルを求め、法方向の初期微分の成分 $(2,-1,3)^{\mathsf T}$ に対応する場の時刻 $2$ での成分と変化率を計算せよ。

<!-- solution-start -->
$d=3$、$R_t=0$ なので [放射 Jacobi テンソルの定義](#def-rcg3-jacobi-tensor) は $J''=0$、$J(0)=0$、$J'(0)=I_3$。

積分して $J'=I_3$、$J=tI_3$ です。

$v=(2,-1,3)^{\mathsf T}$ に対して $J(2)v=2v=(4,-2,6)^{\mathsf T}$、$J'(2)v=v$。

また $S(2)=I_3/2$ を現在の成分に掛けても $(2,-1,3)^{\mathsf T}$ が得られます。
<!-- solution-end -->

<a id="ex-rcg3-a02"></a>
### RCG3-A02 球面の符号

- Level: A

半径2の標準三次元球面上で点 $p$ を固定する。$r=d_g(p,\cdot)$ とし、$p$ からの単位速放射測地線に沿って $t=\pi/2$ と $t=3\pi/2$ における $S$ と $\Delta_g r$ を求めよ。

<!-- solution-start -->
$d=2$、$k=1/4$、切断時刻は $2\pi$ なので両点で [対数微分](#def-rcg3-radial-shape-operator) が距離 Hessian を表します。

$J=2\sin(t/2)I_2$、$J'=\cos(t/2)I_2$ より $S=\frac12\cot(t/2)I_2$。

$t=\pi/2$ なら $\cot(\pi/4)=1$ なので $S=I_2/2$、跡は1。

$t=3\pi/2$ なら $\cot(3\pi/4)=-1$ なので $S=-I_2/2$、跡は $-1$ です。
<!-- solution-end -->

<a id="ex-rcg3-a03"></a>
### RCG3-A03 双曲空間の Riccati 方程式

- Level: A

曲率 $-4$ の標準双曲空間で $S=2\coth(2t)I_d$ が [行列 Riccati 方程式](#prop-rcg3-matrix-riccati) を満たすことを直接確認し、$t\to\infty$ での跡の極限を求めよ。

<!-- solution-start -->
$R_t=-4I_d$ です。$\coth z=\cosh z/\sinh z$ を微分すると $(\coth z)'=-1/\sinh^2 z$ なので

$$
S'=-4I_d/\sinh^2(2t),\qquad S^2=4\coth^2(2t)I_d.
$$

$\cosh^2 z-\sinh^2 z=1$ から $\coth^2 z-1=1/\sinh^2 z$ となり、$S'+S^2+R_t=0$。また $\coth(2t)=(1+e^{-4t})/(1-e^{-4t})\to1$ なので $\operatorname{tr}S\to 2d$ です。
<!-- solution-end -->

<a id="ex-rcg3-a04"></a>
### RCG3-A04 跡だけでは各方向の値は決まらない

- Level: A

$d=2$、$S=\begin{pmatrix}3&1\\1&-1\end{pmatrix}$ とする。$m$、$\operatorname{tr}(S^2)$、$\operatorname{tr}(S^2)-m^2/d$ を計算せよ。

<!-- solution-start -->
$m=3-1=2$。行列積から

$$
S^2=\begin{pmatrix}10&2\\2&2\end{pmatrix}
$$

なので $\operatorname{tr}(S^2)=12$、$m^2/d=4/2=2$。

差は10です。

[跡 Riccati 不等式](#prop-rcg3-trace-riccati) の証明の二乗和でも $(3-1)^2+(-1-1)^2+1^2+1^2=10$ となります。

跡が同じ $I_2$ と比較すると、方向ごとの不均一さが二乗和を増加させています。
<!-- solution-end -->

<a id="ex-rcg3-b01"></a>
### RCG3-B01 切断点と行列の可逆性

- Level: B

半径 $a>0$ の円と実直線の平坦円柱を考える。点 $p$ から円周方向に単位速で進む測地線の $J$ と $S$ を求め、時刻 $\pi a$ で $S$ は定義できるが距離 Hessian は定義できない理由を述べよ。

<!-- solution-start -->
局所的に円弧長と高さを座標とすれば計量は $dx^2+dy^2$ なので曲率0、$d=1$ です。

[放射 Jacobi テンソル](#def-rcg3-jacobi-tensor) は $J(t)=t$、[対数微分](#def-rcg3-radial-shape-operator) は $S=1/t$。

よって $\pi a$ でも非退化で $S=1/(\pi a)$ です。

円周の反対側へは時計回り・反時計回りの二経路がそれぞれ長さ $\pi a$ で到達します。

円弧長の座標を実数へ持ち上げると、到達点の可能な差は $(2j+1)\pi a$、$j\in\mathbb Z$ であり、絶対値の最小は $\pi a$ です。

高さの変化を加えても長さは短くなりません。

従って両者は最短です。

[切断点集合の外での距離の滑らかさ](../RCG2/index.md#thm-rcg2-distance-regularity) の議論により、この二本の終速度が反対なので距離は微分可能でありません。

Jacobi テンソルは一本の測地線の局所的なずれを記述し、別の最短測地線との合流を検出するものではないため、可逆性だけでは Hessian との同一視はできません。
<!-- solution-end -->

<a id="ex-rcg3-b02"></a>
### RCG3-B02 始点近傍の曲率の効果

- Level: B

$R_t$ が滑らかとする。$J'''(0)$ を計算し、$S(t)=I_d/t-tR_0/3+O(t^2)$ と $m(t)=d/t-t\operatorname{Ric}(u,u)/3+O(t^2)$ を導け。

<!-- solution-start -->
[放射 Jacobi テンソルの定義](#def-rcg3-jacobi-tensor) を微分すると

$$
J'''=-R_t'J-R_tJ'.
$$

$J(0)=0$、$J'(0)=I_d$ なので $J'''(0)=-R_0$。また $J''(0)=0$ であるため Taylor 展開は

$$
J=tI_d-t^3R_0/6+O(t^4),
$$

$$
J'=I_d-t^2R_0/2+O(t^3).
$$

$J/t=I_d+B$、$B=-t^2R_0/6+O(t^3)$ とおきます。$(I_d+B)(I_d-B)=I_d-B^2$ から $(I_d+B)^{-1}=I_d-B+O(t^4)$ なので

$$
J^{-1}=t^{-1}(I_d+t^2R_0/6+O(t^3)).
$$

これを $J'$ に右から掛けると $t$ の係数は $(-1/2+1/6)R_0=-R_0/3$。従って

$$
S=t^{-1}I_d-tR_0/3+O(t^2).
$$

跡を取り、[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) により $\operatorname{tr}R_0=\operatorname{Ric}(u,u)$ を代入すれば所望の式です。
<!-- solution-end -->

<a id="ex-rcg3-b03"></a>
### RCG3-B03 Ricci 下界は断面曲率下界より弱い

- Level: B

単位二次元球面と実直線の積に積計量を入れる。

放射方向を球面の単位接ベクトルとし、曲率行列、$J$、$S$、$m$ を求めよ。

放射測地線の始点からの距離を $r$ とする。

$0<t<\pi$ で、$k=1/2$ の Laplace 比較は使えるが、同じ $k$ の断面曲率下界を仮定する Hessian 比較は使えないことを説明せよ。

<!-- solution-start -->
[RCG1 の積計量の曲率](../RCG1/index.md#ref-rcg1-product-curvature) より、球面内の法方向の曲率は1、直線方向との混合平面は0。平行基底をこの順で取ると $R_t=\operatorname{diag}(1,0)$ です。[放射 Jacobi テンソル](#def-rcg3-jacobi-tensor) の各成分の初期値問題を解くと

$$
J=\operatorname{diag}(\sin t,t),\qquad
J'=\operatorname{diag}(\cos t,1).
$$

$0<t<\pi$ では両対角成分が非零なので $S=\operatorname{diag}(\cot t,1/t)$、$m=\cot t+1/t$。この区間で球面測地線は一意な最短測地線で、積でも直線方向に余計に動いて短くなることはありません。切断時刻は $\pi$ です。

$d=2$、$\operatorname{Ric}(\dot\gamma,\dot\gamma)=1=dk$ で、模型の正の区間は $0<t<\sqrt2\pi$。従って [Laplace 比較定理](#thm-rcg3-laplacian-comparison) を使えます。

$$
\cot t+1/t\le\sqrt2\cot(t/\sqrt2).
$$

一方、混合平面の断面曲率 $0$ は $1/2$ より小さいため、[Hessian 比較定理](../RCG2/index.md#thm-rcg2-hessian-comparison) の下界側の仮定を満たしません。これは測地線に沿う Ricci 下界を用いた例であり、多様体全体で $\operatorname{Ric}\ge g$ と主張しているわけではありません。
<!-- solution-end -->

<a id="ex-rcg3-c01"></a>
### RCG3-C01 行列式の対数微分と密度比

- Level: C

[Laplace 比較定理](#thm-rcg3-laplacian-comparison) の仮定を満たす放射測地線を考え、$D(t)=\det J(t)$ とする。

1. $D(t)>0$ と $(\log D)'=\operatorname{tr}(J'J^{-1})$ を示せ。
2. $D(t)/s_k(t)^d$ が $(0,L]$ で非増加であり、1以下であることを証明せよ。
3. 時刻 $L$ で比が1なら、全区間で $R_t=kI_d$ であることを示せ。

<!-- solution-start -->
(1) 第4節の $J=t(I_d+O(t^2))$ より $D/t^d\to1$ です。従って十分小さい正の時刻で $D>0$。切断時刻より前では共役点がないため $J$ は可逆で、行列式の連続性から符号は変わりません。

固定した $t$ で $J(t+h)=J(t)+hJ'(t)+o(h)$ と展開すると

$$
J(t+h)=\bigl(I_d+hJ'(t)J(t)^{-1}+o(h)\bigr)J(t).
$$

行列式の置換展開で、単位行列からの一次の寄与は対角成分を一つ選ぶ場合だけです。非恒等置換は少なくとも二つの非対角成分を選ぶため二次以上です。従って任意の行列 $A$ に対して $\det(I_d+hA+o(h))=1+h\operatorname{tr}A+o(h)$ となります。[行列式の乗法性](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-multiplicative) を使うと

$$
D(t+h)=D(t)(1+h\operatorname{tr}S(t)+o(h)).
$$

差を $h$ で割り極限を取って $D'=Dm$。$D>0$ なので $(\log D)'=D'/D=m$ です。

(2) 比を $Q=D/s_k^d$ とします。$Q>0$ なので

$$
(\log Q)'=m-ds_k'/s_k\le0.
$$

最後の不等式は [Laplace 比較定理](#thm-rcg3-laplacian-comparison) を各 $t\le L$ に適用したものです。

よって $Q'=Q(\log Q)'\le0$。

$D/t^d\to1$、$s_k/t\to1$ から $Q(t)\to1$ と分かり、任意の正の時刻で $Q\le1$ です。

(3) $Q(L)=1$ なら単調性と初期極限から $Q\equiv1$。従って $(\log Q)'=0$、$m=db_k$ です。[跡 Riccati 不等式](#prop-rcg3-trace-riccati) の証明に戻ると

$$
0=m'+m^2/d+dk
=-\bigl(\operatorname{tr}(S^2)-m^2/d\bigr)
-\bigl(\operatorname{Ric}(\dot\gamma,\dot\gamma)-dk\bigr).
$$

右辺の括弧はどちらも非負なので両方0です。跡不等式の等号条件より $S=(m/d)I_d=b_kI_d$。これを [行列 Riccati 方程式](#prop-rcg3-matrix-riccati) に代入し $b_k'+b_k^2=-k$ を使うと $R_t=kI_d$。連続性により始点でも成立します。結論はその測地線の放射曲率についてのものであり、大域的な等長性を意味しません。
<!-- solution-end -->

## 7. まとめ

一本の測地線に沿う全ての法 Jacobi 場を行列 $J$ にまとめ、$S=J'J^{-1}$ を作ると、距離 Hessian の時間発展を行列 Riccati 方程式で表せました。その跡により、個々の断面曲率ではなく Ricci 曲率の下界から距離の Laplace 比較が得られます。次講では、この比較を極座標の体積密度の積分に移し、切断時刻を扱いながら Bishop--Gromov 体積比較を導きます。
