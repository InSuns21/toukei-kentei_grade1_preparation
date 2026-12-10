# RFL10 Hamilton–Ivey pinching II：ODE barrier・例外領域

前提：[RFL9 3次元曲率作用素とHamilton–Ivey pinching I](../RFL9/index.md)、[RFL8 テンソル最大値原理](../RFL8/index.md)、[RFL3 曲率発展](../RFL3/index.md)、[RFL1 スケール変換](../RFL1/index.md)。

## 1. 動く曲率の制約を保存するには

前講では、負の最小断面曲率を持つ行列について、トレースがその負の大きさに対数を掛けた量以上となる制約を作りました。[Hamilton–Ivey 領域](../RFL9/index.md#def-rfl9-pinching-region) は各時刻で凸ですが、初期値が領域内にあるだけでは、以後もそこに留まるとは言えません。境界自身も動くため、反応の速度と境界の速度を比較します。

ここでも [3次元の曲率行列](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix)（向き付きの平面 $23,31,12$ の正規直交基底に関する実対称3次行列）を $A$ と書きます。[実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral) により、その固有値を断面曲率と同じ尺度で $x\le y\le z$ とします。

[3次元の曲率復元公式](../../RCG/RCG1/index.md#thm-rcg1-three-dimensional-curvature) により、固有基底で成分が $v_1,v_2,v_3$ の単位法方向に対応する断面曲率は

$$
xv_1^2+yv_2^2+zv_3^2
$$

です。二乗の和は1なので最小は $x$ であり、第一固有方向で達成されます。トレースを $s=x+y+z$ とすると、スカラー曲率は $S=2s$ です。$w=\max(0,-x)$、$a=1+2t$ と置きます。$w>0$ のときはさらに $q=y+z$、$p=yz$ とします。

[RFL9 の領域の初期包含・凸性・評価](../RFL9/index.md#thm-rfl9-region-geometry) によれば、領域は

$$
\mathcal K_t=\{A:s\ge g_a(w)\}
$$

であり、$g_a$ は $0\le w\le e^2/a$ では $-3/a$、それより大きな $w$ では次の二量の最大です。

$$
-3/a,\qquad f_a(w)=w(\log(aw)-3).
$$

従って小さな負曲率の場合は対数条件を別に微分しなくてよいのです。例えば $t=0$、固有値 $(-1,-1,-1)$ では $w=1<e^2$、$s=-3=g_1(1)$ でスカラー下限に触れます。

一方、固有値 $(-e^3,0,e^3)$ では $w=e^3>e^2$、$s=0=f_1(e^3)$ です。$g_1(e^3)=\max(-3,0)=0$ なので対数部分に触れます。どちらでも境界の内側へ向かうことを確かめたいのですが、二つの場合で必要な計算が異なります。

## 2. 境界の反応速度と二つの例外

[固有値反応方程式](../RFL9/index.md#thm-rfl9-eigenvalue-reaction) を満たす反応 ODE（常微分方程式）を考えます。これは拡散を取り除いた行列方程式です。

$$
A'=Q(A),\qquad Q(cA)=c^2Q(A).
$$

右の等式は $Q$ が曲率成分の二次斉次多項式であることを表します。ここでプライムは反応解に沿った時間 $t$ の常微分（例えば $A'=dA/dt$）です。

一方、$f_a'(w)$ は $a$ を固定した $w$ に関する微分 $\partial f_a(w)/\partial w$ です。

境界との符号付きの差として

$$
J=s+3/a,\qquad H=s-f_a(w)
$$

を使います。$H$ は $w>0$ に限って用います。

### 小さい負曲率の領域

$w=0$ ならそもそも対数を定義する必要がありません。$0<w\le1/a$ なら $s\ge-3w$ かつ $\log(aw)\le0$ なので、$H\ge0$ は固有値の順序だけから成立します。$1/a<w\le e^2/a$ では $f_a'(w)=\log(aw)-2\le0$ であり、$f_a(1/a)=-3/a$ です。従って $J\ge0$ なら $H\ge0$ です。

大きな $w$ でも $f_a(w)<-3/a$ ならスカラー下限が強い条件です。よって対数境界を調べるべきなのは $w>e^2/a$ かつ $f_a(w)\ge-3/a$ の場合です。ここで等号の場合は二つの制約が同時に働く角になります。

<a id="prop-rfl10-barrier-reaction"></a>

<!-- formal-statement-start -->
> **命題（Hamilton–Ivey 障壁の境界微分）**
>
> $A'=Q(A)$ を断面曲率尺度の3次元曲率行列の反応方程式とし、$t\ge0$、$a=1+2t$ とする。固有値を $x\le y\le z$、トレースを $s$ とする。$s=-3/a$ では

$$
J'=(s+3/a)'\ge6/a^2>0.
$$

> また $w=-x>e^2/a$ かつ $s=f_a(w)=w(\log(aw)-3)$ では

$$
H'=(s-f_a(w))'\ge2(w^2-w/a)>0.
$$

> いずれも境界から内側へ向かう厳密な符号である。
<!-- formal-statement-end -->

### 証明の見取り図

スカラー境界ではトレースの二次反応の下限だけを用います。対数境界では $q/w$ が対数の微分係数と一致するため、$wq$ が消えます。積 $p=yz$ の係数が負か非負かに応じて、積の上限と下限を選びます。

<!-- proof-start -->
### 証明

[負の最小固有値とトレースの反応](../RFL9/index.md#prop-rfl9-negative-reaction) により $s'\ge4s^2/3$ です。$a'=2$ なので

$$
J'=s'-6/a^2\ge12/a^2-6/a^2=6/a^2
$$

が $s=-3/a$ で成立します。

対数境界では $w>0$ です。$F(a,w)=w(\log(aw)-3)$ と書けば、$a,w>0$ で積の微分と対数の微分から

$$
\frac{\partial F}{\partial w}=\log(aw)-2,\qquad
\frac{\partial F}{\partial a}=\frac{w}{a}.
$$

反応解に沿っては $a=a(t)$ と $w=w(t)$ の両方が変化します。$a'=2$ を代入し、連鎖律により

$$
\begin{aligned}
H'&=s'-\frac{d}{dt}F(a(t),w(t))\\
&=s'-\frac{\partial F}{\partial w}w'
-\frac{\partial F}{\partial a}a'\\
&=s'-(\log(aw)-2)w'-2w/a.
\end{aligned}
$$

[負の最小固有値とトレースの反応](../RFL9/index.md#prop-rfl9-negative-reaction) から $w'=-2(w^2+p)$ および $s'=2(w^2+q^2-p-wq)$ を代入すると

$$
H'/2=w^2+q^2-p-wq
+(\log(aw)-2)(w^2+p)-w/a.
$$

境界では $q-w=s=f_a(w)$ なので $q/w=\log(aw)-2$ です。この比を $r$ と書くと $r>0$ です。$rw^2=wq$ を使って

$$
H'/2=w^2(1+r^2)+(r-1)p-w/a.
$$

ここで [積の評価](../RFL9/index.md#prop-rfl9-negative-reaction) は

$$
-w^2(r+1)\le p\le w^2r^2/4
$$

となります。

まず $0<r<1$ のときは $r-1<0$ なので、積の上限を掛けると不等号の向きが逆になります。

$$
\begin{aligned}
w^2(1+r^2)+(r-1)p
&\ge w^2(1+r^2+(r-1)r^2/4)\\
&=w^2(1+r^2(r+3)/4)\\
&\ge w^2.
\end{aligned}
$$

次に $r\ge1$ なら $r-1\ge0$ なので積の下限を用います。

$$
\begin{aligned}
w^2(1+r^2)+(r-1)p
&\ge w^2(1+r^2-(r-1)(r+1))\\
&=2w^2.
\end{aligned}
$$

両場合とも $H'/2\ge w^2-w/a$ です。$aw>e^2>1$ より $w^2-w/a=w(aw-1)/a>0$ です。固有値が重複していても反応 ODE では [固有値反応方程式の順序保存](../RFL9/index.md#thm-rfl9-eigenvalue-reaction) によって最初の固有基底を維持できるので、この微分に単純固有値の仮定は不要です。
<!-- proof-end -->

例えば $t=0$、$w=e^3$、$(y,z)=(0,w)$ では $r=1,p=0$ です。$H'=4w^2-2w>0$ となります。$(y,z)=(-w,2w)$ でも同じ $r=1$ で積の係数が0なので同じ微分値です。最小固有値の反応自体は両者で違いますが、障壁との差は増加します。

$r>1$ の例として $t=0$、$w=e^4$、$(y,z)=(-w,3w)$ を取ります。$q=2w$、$p=-3w^2$、$s=w=f_1(w)$ なので対数境界上にあり、積の下限を達成します。$H'/2=5w^2-3w^2-w=2w^2-w>0$ です。ここでは負の最小固有値が重複していても計算が成立します。

## 3. 動く領域を固定して拡散を戻す

前節の計算を PDE（偏微分方程式）へ移すには、固定された凸集合を扱う [Hamilton 型テンソル最大値原理](../RFL8/index.md#thm-rfl8-tensor-maximum) の仮定に合わせます。対象は [非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) を満たす計量族です。

新しい行列 $B=aA$ を考えると、固有値もトレースも $a$ 倍されます。実際、

$$
Av=xv\quad\Longrightarrow\quad Bv=axv.
$$

$a>0$ なので順序も保たれます。$B$ に対応する負の大きさを $W=aw$、トレースを $\sigma=as$ とすれば

$$
a f_a(w)=W(\log W-3)=f_1(W).
$$

区切り $w=e^2/a$ は $W=e^2$ に移り、定数下限は $-3$ になります。つまり $ag_a(w)=g_1(W)$ なので

$$
A\in\mathcal K_t\quad\Longleftrightarrow\quad B\in\mathcal K_0.
$$

例えば $t=1/2$ で $A=\operatorname{diag}(-1,0,0)$（括弧内が対角成分で非対角成分は0）を考えます。実対称3次行列で、標準基底ベクトルがその対角成分を固有値とする固有ベクトルです。

従って $a=2$ であり、領域の条件を順に確認すると

$$
w=1<e^2/2,\qquad s=-1\ge-3/2=g_2(1)
$$

なので領域に属します。$B=\operatorname{diag}(-2,0,0)$ も実対称であり、

$$
W=2<e^2,\qquad \sigma=-2\ge-3=g_1(2)
$$

となるので、固定領域への所属を確認できます。

<a id="thm-rfl10-pinching"></a>

<!-- formal-statement-start -->
> **定理（3次元 Ricci フローの Hamilton–Ivey 評価）**
>
> $M$ を閉3次元多様体（コンパクトで境界なし）、$g(t)$ を $0\le t<T$ 上の滑らかな非正規化 Ricci フローとする。曲率行列を断面曲率尺度で表し、初期の最小固有値が全点で $x(0)\ge-1$ と仮定する。各点・各時刻の曲率行列は RFL9 の Hamilton–Ivey 領域 $\mathcal K_t$ に属する。従って $s=S/2$ に対して

$$
s\ge-\frac3{1+2t}
$$

> が成立し、最小固有値が負のとき $w=-x>0$ とすると

$$
s\ge w\{\log((1+2t)w)-3\}
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

曲率の時間変化には計量自身の変化があるので、RFL8 と同じ固定内積の束へ引き戻します。その上で行列を $a$ 倍すると凸集合は固定され、反応は二次項に線形項を加えたものになります。境界微分から反応 ODE が局所的に集合に留まることを示し、すべての外向き法線で反応の符号を確定させます。[Hamilton 型テンソル最大値原理](../RFL8/index.md#thm-rfl8-tensor-maximum) により拡散を含む解も領域に留まります。

<!-- proof-start -->
### 証明

任意の $0<T_0<T$ に区間を制限します。[RFL8 の固定束への曲率の引き戻し](../RFL8/index.md#thm-rfl8-three-psd) により、初期計量の第二外積空間上の対称行列で表される線形作用素の束を固定内積付き束とし、計量 $g(t)$ と内積接続族 $D^t$ に関して

$$
\partial_t A=\Delta_{D^t}A+Q(A)
$$

と表せます。$\partial_t A$ は空間点を固定し、初期計量による同じファイバーで取る時間微分です。[正規直交枠の輸送](../RFL3/index.md#prop-rfl3-moving-frame) と [動く枠の曲率発展式](../RFL3/index.md#thm-rfl3-moving-curvature) の成分の時間微分に対応します。

$\Delta_{D^t}$ は時刻を固定した二階空間共変微分のトレースで、$Q$ は空間微分を含まない二次斉次反応です。$a$ は時刻だけの関数なので空間共変微分は $a$ を通過します。

$$
\begin{aligned}
\partial_t B
&=2A+a\partial_t A\\
&=\Delta_{D^t} B+2B/a+aQ(B/a)\\
&=\Delta_{D^t}B+(2B+Q(B))/a.
\end{aligned}
$$

最後の等号では $Q(B/a)=Q(B)/a^2$ を用いました。反応を

$$
F(t,B)=\frac{2B+Q(B)}{a}
$$

と置きます。$a\ge1$ であり、反応は行列成分の多項式に連続な時間係数を掛けたものです。

半径を固定した行列の球上で $Q$ の各積の差は [RFL8 の曲率反応の評価](../RFL8/index.md#thm-rfl8-three-psd) と同様に抑えられます。球の半径を $R_0$ とし、添字1,2で比較する二行列を区別すると、

$$
|u_1v_1-u_2v_2|
\le R_0(|u_1-u_2|+|v_1-v_2|)
$$

です。全成分の有限和を評価して $Q$ の Lipschitz 定数を $L$ と取れます。

行列の全成分の二乗和の平方根（Frobenius ノルム）を $\|\cdot\|_F$ と書きます。同じ球の $B,C$ について

$$
\|F(t,B)-F(t,C)\|_F
\le (2+L)\|B-C\|_F
$$

となり、時刻にも点にも依存しない局所 Lipschitz 条件が成立します。接続は内積を保ち、平行移動による正規直交基底変換は固有値とトレースを保存します。従って [領域の閉凸性と直交不変性](../RFL9/index.md#thm-rfl9-region-geometry) から、固定領域 $\mathcal K_0$ は [平行移動で保存されるファイバー凸集合](../RFL8/index.md#def-rfl8-parallel-convex) です。

各時刻 $t_0\in[0,T_0)$ で任意の $B_0\in\mathcal K_0$ を取ります。3次元では任意の実対称3次行列を曲率行列として扱えることは [RFL8 の曲率復元と反応の確認](../RFL8/index.md#thm-rfl8-three-psd) で示した通りです。

$a>0$ なので、まず [固有値反応方程式](../RFL9/index.md#thm-rfl9-eigenvalue-reaction) の証明で扱った反応 ODE の初期値問題

$$
A'=Q(A),\qquad A(t_0)=B_0/a(t_0)
$$

を解けます。先ほどの計算により $B=aA$ とすれば反応 ODE $B'=F(t,B)$ の局所解が得られます。逆に $A=B/a$ に戻すと

$$
A'=B'/a-2B/a^2=Q(B)/a^2=Q(A).
$$

初期時刻では $A(t_0)\in\mathcal K_{t_0}$ です。この ODE が右側の小区間で領域に留まることを示します。

$s=-3/a$ に触れていれば [障壁の境界微分](#prop-rfl10-barrier-reaction) から $J'>0$ であり、正の時刻増分で $J>0$ になります。触れていなければ $J>0$ が連続性から小区間で続きます。

$w<e^2/a$ の点ではこの不等号も連続性で小区間に保たれ、$J\ge0$ だけで所属が保証されます。$w=e^2/a$ の点では $f_a(w)=-e^2/a<-3/a\le s$ なので $H>0$ です。ここでは $w>0$ で対数が連続なため、小区間で $H>0$ も続きます。

$w>e^2/a$ の点では所属から $H\ge0$ です。

$H>0$ なら連続性、$H=0$ なら [障壁の境界微分](#prop-rfl10-barrier-reaction) の厳密な正の符号から右側の小区間で $H>0$ です。

これは $J=H=0$ の角でも両方に独立に適用できます。

以上から $A$ は右側で $\mathcal K_t$ に留まり、$B$ は $\mathcal K_0$ に留まります。

[RFL8 の外向き法線条件](../RFL8/index.md#def-rfl8-normal-cone) の意味に従うと、$B_0$ の任意の外向き法線 $N$ に対し、小さい $h>0$ では

$$
\langle N,B(t_0+h)-B_0\rangle\le0.
$$

正の $h$ で割り $h\downarrow0$ とすれば $\langle N,F(t_0,B_0)\rangle\le0$ です。従って全法線で必要な条件を満たします。終端時刻でも $t_0$ の極限により同じ条件が成立します。

初期時刻は $a=1$ であり、$x(0)\ge-1$ から [RFL9 の初期包含](../RFL9/index.md#thm-rfl9-region-geometry) により $B(0)=A(0)\in\mathcal K_0$ です。

以上の固定束、滑らかな計量・接続、局所 Lipschitz 性、閉凸性、平行移動不変性、全法線条件、初期包含を確認したので [Hamilton 型テンソル最大値原理](../RFL8/index.md#thm-rfl8-tensor-maximum) を $B$ の PDE に適用できます。全点・全時刻 $[0,T_0]$ で $B(t)\in\mathcal K_0$ となり、$A(t)\in\mathcal K_t$ に戻ります。$T_0<T$ は任意です。

定義から $s\ge-3/a$ であり、負の最小固有値がある場合の対数評価は [領域の評価](../RFL9/index.md#thm-rfl9-region-geometry) により得られます。
<!-- proof-end -->

この議論では固有値を空間方向に微分していません。重複固有値があると固有値関数の滑らかさを失うことがありますが、滑らかな行列の PDE と凸集合に対する [Hamilton 型テンソル最大値原理](../RFL8/index.md#thm-rfl8-tensor-maximum) を使うので問題ありません。閉多様体の仮定は、この定理の証明で空間の最初の接触点を確保するために使われます。非コンパクトな場合にはここで証明した形をそのまま適用できません。

## 4. 初期曲率の単位を戻す

初期曲率が $-1$ 以上という仮定は曲率の単位を固定したものです。一般の負の下限 $-K$、$K>0$ では計量と時刻を同時に変えます。

<a id="cor-rfl10-general-scale"></a>

<!-- formal-statement-start -->
> **系（一般の初期曲率下限での対数評価）**
>
> 閉3次元多様体上の滑らかな非正規化 Ricci フローで初期の最小断面曲率が全点で $-K$ 以上とする。ただし $K>0$ とする。時刻 $t\ge0$ の負の最小断面曲率の大きさを $w>0$ とすれば、トレース $s=S/2$ に対して

$$
s\ge w\left\{\log\left(\frac{(1+2Kt)w}{K}\right)-3\right\}
$$

> が成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

閉多様体の各連結成分は完備です。[RFL1 の放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) を各成分に倍率 $K>0$、基準時刻0で適用し、

$$
\tau=Kt,\qquad \widetilde g(\tau)=Kg(\tau/K)
$$

と置きます。元の時間区間が $[0,T)$ なら新しい区間は $[0,KT)$ です。

[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により断面曲率とスカラー曲率は $1/K$ 倍され、$s=S/2$ も同じ倍率です。

$$
\widetilde w=w/K,\qquad \widetilde s=s/K.
$$

初期最小断面曲率は $-1$ 以上です。変換したフローに [Hamilton–Ivey 評価](#thm-rfl10-pinching) を適用すると

$$
s/K\ge(w/K)\{\log((1+2Kt)w/K)-3\}.
$$

正の $K$ を両辺に掛ければ主張になります。
<!-- proof-end -->

例えば $K=2,t=1/4,w=2e^3$ なら対数の引数は $2e^3$ で、下限は $s\ge 2e^3\log2$ です。$w/K$ と $Kt$ の両方を変換しなければこの値にはなりません。

## 5. 曲率を大きさで割った極限

ここでいう曲率の拡大極限は、曲率が発散する時空間点の列を選び、それぞれの曲率行列を大きな正の数で割って比較する操作です。[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) により計量をその正の数で拡大すると断面曲率はその逆数倍になるので、これは幾何学的な拡大にも対応します。

負の断面曲率が存在していても、曲率全体が大きくなったときに負の部分の比率が消えるなら、拡大後の有限な極限は非負になります。ここで非負とは [半正定値](../../../基礎科目/F0/F0-00F1/index.md#def-f0-00f1-positive-semidefinite)、すなわち実対称行列の二次形式がすべての方向で非負となることです。時空間点列の添字 $j$ は点と時刻の組を区別し、各行列はその点の正規直交枠で表示します。

<a id="cor-rfl10-nonnegative-limit"></a>

<!-- formal-statement-start -->
> **系（高曲率における負曲率の相対消失）**
>
> 閉3次元多様体上の滑らかな非正規化 Ricci フローで、初期の最小断面曲率が全点で $-K$ 以上とする（$K>0$）。時空間点列の断面曲率尺度の曲率行列を $A_j$ とし、Frobenius ノルム（行列成分の二乗和の平方根）について $L_j=\|A_j\|_F\to\infty$ を仮定する。最小固有値の負の部分を $w_j$、トレースを $s_j$ とすると

$$
s_j\longrightarrow+\infty,\qquad
w_j/L_j\longrightarrow0.
$$

> 従って、任意の正規直交枠で表示した $A_j/L_j$ の任意の収束部分列の極限は非負の曲率作用素、すなわち半正定値行列である。
<!-- formal-statement-end -->

### 証明の見取り図

まず最大固有値をトレースと負の大きさで抑えます。もしトレースが上に有界なら、対数評価が負の大きさを有界にしてしまい、全固有値も有界となるため曲率の発散に反します。次に大きな負の固有値には対数が効き、小さな負の固有値は正規化因子で割るだけで消えます。

<!-- proof-start -->
### 証明

各 $j$ について [実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral) により直交行列 $U_j$ を選び、直交対角化を行います。

$$
D_j=\operatorname{diag}(x_j,y_j,z_j),\qquad
A_j=U_jD_jU_j^{\mathsf T}.
$$

ここで $x_j\le y_j\le z_j$ はその時空間点の固有値、$w_j=\max(0,-x_j)$ です。

[一般の初期曲率下限での対数評価](#cor-rfl10-general-scale) から $t_j\ge0$ なので、$w_j>0$ なら

$$
s_j\ge w_j(\log(w_j/K)-3).
$$

$s_j$ が $+\infty$ に向かわないと仮定すると、ある実数 $C$ と部分列上で $s_j\le C$ となります。

この部分列で $w_j$ が上に有界でなければ、さらに $w_j\to\infty$ となる部分列が取れます。右辺は $+\infty$ に向かい $s_j\le C$ に矛盾します。

従って $w_j\le D$ となる有限な $D\ge0$ が存在します。

すべての固有値は $-w_j$ 以上です。最大固有値も

$$
z_j=s_j-x_j-y_j\le C+2D
$$

なので、全固有値は $[-D,C+2D]$ に含まれます。先ほどの直交対角化により Frobenius ノルムは

$$
\begin{aligned}
L_j^2&=\sum_{i,k=1}^{3}(A_j)_{ik}^2\\
&=\operatorname{tr}(A_j^{\mathsf T}A_j)
=\operatorname{tr}(U_jD_j^2U_j^{\mathsf T})\\
&=\operatorname{tr}(D_j^2)=x_j^2+y_j^2+z_j^2.
\end{aligned}
$$

最後は直交性 $U_j^{\mathsf T}U_j=I$ と、トレースの成分表示から得られる $\operatorname{tr}(XY)=\sum_{i,k}X_{ik}Y_{ki}=\operatorname{tr}(YX)$ によります。固有値が有界なので $L_j$ も有界です。仮定に反するため $s_j\to+\infty$ です。

任意の $\varepsilon>0$ に対し $D_1=K\exp(4+1/\varepsilon)$ と置きます。十分大きな $j$ で $s_j>D_1/\varepsilon$ です。$w_j\le D_1$ なら $w_j/s_j<\varepsilon$ です。$w_j>D_1$ なら対数評価により

$$
s_j\ge w_j(\log(w_j/K)-3)
> w_j(1+1/\varepsilon).
$$

従ってこの場合も $w_j/s_j<\varepsilon$ です。これで $w_j/s_j\to0$ が分かります。

三つの固有値に対する [Cauchy–Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) により $s_j\le\sqrt3 L_j$ なので

$$
0\le w_j/L_j\le\sqrt3\,w_j/s_j\to0.
$$

任意の単位ベクトル $v$ について、固有基底の成分を $c_i=(U_j^{\mathsf T}v)_i$ とすると $\sum_i c_i^2=1$ です。従って

$$
v^{\mathsf T}A_jv=x_jc_1^2+y_jc_2^2+z_jc_3^2
\ge -w_j\sum_i c_i^2=-w_j.
$$

もし $A_j/L_j\to B_\infty$ なら

$$
v^{\mathsf T}B_\infty v
=\lim_j v^{\mathsf T}(A_j/L_j)v\ge0.
$$

極限も対称であり、非零ベクトルは単位方向の正の長さ倍なので、その二次形式も非負です。零ベクトルでは0です。従って [半正定値の定義](../../../基礎科目/F0/F0-00F1/index.md#def-f0-00f1-positive-semidefinite) を満たします。基底の選択に依存しない結論です。
<!-- proof-end -->

この系は曲率行列が収束した場合の符号を述べます。多様体や計量の時空間収束そのものを与えるわけではありません。計量の収束を得るには曲率の空間導関数の制御などが必要となり、それが次の講義群の課題です。

## 6. 演習

<a id="ex-rfl10-a01"></a>

### RFL10-A01 スカラー境界
- Level: A

$t=1/2$ で $s=-3/(1+2t)$ とする。反応 ODE に沿う $J'= (s+3/(1+2t))'$ の下限を求めよ。

<!-- solution-start -->
$a=2$、$s=-3/2$ です。[トレースの反応下限](../RFL9/index.md#prop-rfl9-negative-reaction) から $s'\ge(4/3)(9/4)=3$ です。

一方 $(3/a)'=-6/a^2=-3/2$ なので $J'\ge3-3/2=3/2>0$ です。下限自身が増加する速度よりも、トレースが増加する速度が大きいことを表しています。
<!-- solution-end -->

<a id="ex-rfl10-a02"></a>

### RFL10-A02 積の係数の符号
- Level: A

対数の等式 $H=0$ を満たし $q/w=1/2$ とする（スカラー下限も満たすとは仮定しない）。$p=yz$ の範囲と $w^2(1+r^2)+(r-1)p$ の下限を求めよ。ただし $w=-x>0$、$r=q/w$ とする。

<!-- solution-start -->
[負の最小固有値とトレースの反応](../RFL9/index.md#prop-rfl9-negative-reaction) の積の評価に $q=w/2$ を代入して $-3w^2/2\le p\le w^2/16$ です。$r-1=-1/2<0$ なので上限を使い

$$
\frac54w^2-\frac12p\ge\frac54w^2-\frac1{32}w^2
=\frac{39}{32}w^2.
$$

積の上限は $y=z=w/4$ で達成されます。下限を代入すると式の上限を求めることになり、境界の内向き性の証明には使えません。
<!-- solution-end -->

<a id="ex-rfl10-a03"></a>

### RFL10-A03 固定領域への変換
- Level: A

$t=1$、$A=\operatorname{diag}(-e^3/3,0,e^3/3)$ とする。$B=(1+2t)A$ を求め、$A\in\mathcal K_t$ と $B\in\mathcal K_0$ を確認せよ。

<!-- solution-start -->
$a=3$ なので $w=e^3/3>e^2/3$、$s=0$、$aw=e^3$ です。

[Hamilton–Ivey 領域の定義](../RFL9/index.md#def-rfl9-pinching-region) により $g_a(w)=\max(-1,w(3-3))=0$ なので $A$ は境界に属します。

$B=\operatorname{diag}(-e^3,0,e^3)$ は $W=e^3$、$\sigma=0$ であり $g_1(W)=\max(-3,e^3(3-3))=0$ です。従って固定領域の境界に属します。
<!-- solution-end -->

<a id="ex-rfl10-a04"></a>

### RFL10-A04 初期曲率下限の変換
- Level: A

初期最小断面曲率が全点で $-4$ 以上の閉3次元 Ricci フローを考える。$t=1/8$ においてある点で最小断面曲率が $-4e^2$ なら、スカラー曲率の Hamilton–Ivey 対数下限を求めよ。

<!-- solution-start -->
[一般の初期曲率下限での対数評価](#cor-rfl10-general-scale) に $K=4,t=1/8,w=4e^2$ を代入します。$1+2Kt=2$ なので対数の引数は $2e^2$ です。

$$
s\ge4e^2(\log(2e^2)-3)=4e^2(\log2-1).
$$

断面曲率尺度のトレースはスカラー曲率の半分なので $S\ge8e^2(\log2-1)$ です。この場合の対数下限は負であり、対数評価はすべての時刻で直ちに曲率非負を主張するものではありません。
<!-- solution-end -->

<a id="ex-rfl10-b01"></a>

### RFL10-B01 二つの境界が交わるとき
- Level: B

$a=1+2t$ とする。$u>e^2$ で $u(\log u-3)=-3$ を満たす $u$ がただ一つ存在することを示せ。$w=u/a$、$s=-3/a$ を満たす曲率行列があれば、スカラー境界・対数境界の両方で反応が内向きであることを確認せよ。

<!-- solution-start -->
$\phi(u)=u(\log u-3)$ と置くと $\phi'(u)=\log u-2>0$ が $u>e^2$ で成立します。$\phi(e^2)=-e^2<-3$、$\phi(e^3)=0>-3$ なので連続性と中間値の定理により $u\in(e^2,e^3)$ に解があり、狭義増加性から一意です。

この $w$ では $f_a(w)=\phi(u)/a=-3/a=s$ です。よって $J=H=0$ かつ $w>e^2/a$ となります。[障壁の境界微分](#prop-rfl10-barrier-reaction) の第一式から $J'\ge6/a^2>0$、第二式から

$$
H'\ge2(w^2-w/a)=2u(u-1)/a^2>0.
$$

この二つの正の符号から右側の小区間で両方の差が正になります。片方だけを確認すると角で他方を破る可能性を除けません。
<!-- solution-end -->

<a id="ex-rfl10-b02"></a>

### RFL10-B02 反応の固定化と時間変換
- Level: B

$A'=Q(A)$、$B=aA$、$a=1+2t$ とする。$Q$ が二次斉次のとき $B'=(2B+Q(B))/a$ を導け。さらに $u=\log(a)/2$ を時間変数にすれば $dB/du=2B+Q(B)$ になることを示し、$A'=Q(A)$ と同じ反応ではない理由を説明せよ。

<!-- solution-start -->
積の微分と二次斉次性から

$$
B'=2A+aQ(A)=2B/a+Q(B)/a.
$$

$du/dt=a'/(2a)=1/a>0$ なので時間を逆に解けます。具体的には $a=e^{2u}$、$t=(e^{2u}-1)/2$ です。$B'$ は元の時刻 $t$ での微分であり、$dB/du$ は $B(t(u))$ の新しい時刻 $u$ での微分です。

連鎖律により $dB/dt=(dB/du)(du/dt)$ です。$du/dt=1/a$ を代入し、正の $a$ を掛けると

$$
\frac{dB}{du}=a\frac{dB}{dt}=2B+Q(B)
$$

を得ます。

線形項 $2B$ は時間に依存する倍率 $a$ を微分した結果です。これを落とすと動く境界の速度を無視してしまいます。PDE では空間拡散も時間変換の倍率を受けるので、本文の [Hamilton–Ivey 評価の証明](#thm-rfl10-pinching) では時間を変えずに $1/a$ を反応に残しています。
<!-- solution-end -->

<a id="ex-rfl10-b03"></a>

### RFL10-B03 非負でない初期例と保存
- Level: B

固有値がすべて $k(t)=-1/(1+4t)$ の曲率行列を考える。これが反応方程式を満たすこと、全時刻で $\mathcal K_t$ に属することを直接確かめよ。負の断面曲率が永久に消えないことは評価と矛盾するか。

<!-- solution-start -->
微分すると $k'=4/(1+4t)^2=4k^2$ です。[固有値反応方程式](../RFL9/index.md#thm-rfl9-eigenvalue-reaction) の各右辺は $2(k^2+k^2)=4k^2$ なので一致します。

$w=1/(1+4t)$、$s=-3/(1+4t)$ です。$aw=(1+2t)/(1+4t)\le1$ なので $w\le1/a<e^2/a$ です。

さらに $1+4t\ge a>0$ だから $s\ge-3/a$ となります。[Hamilton–Ivey 領域の定義](../RFL9/index.md#def-rfl9-pinching-region) から所属が確認できました。有限時刻で $k(t)<0$ ですが、曲率は発散せず0に近づきます。高曲率での相対消失を述べる評価とは矛盾しません。
<!-- solution-end -->

<a id="ex-rfl10-b04"></a>

### RFL10-B04 曲率尺度を混ぜる誤り
- Level: B

本文の2倍の曲率行列を使い、その最小固有値を $\nu=2x$、負の大きさを $V=-\nu>0$ とする。初期に $\nu\ge-2K$ と仮定する。本文の一般下限を $S,V,K$ で書き直せ。さらに固有値反応の係数2が消えることを確認せよ。

<!-- solution-start -->
$V=2w$、$S=2s$ です。[一般の初期曲率下限での対数評価](#cor-rfl10-general-scale) の両辺を2倍し、$w=V/2$ を代入すると

$$
S\ge V\{\log((1+2Kt)V/(2K))-3\}.
$$

対数内で初期下限の尺度も2倍されていることが重要です。$\mu=2y,\lambda=2z$ とおくと、[固有値反応方程式](../RFL9/index.md#thm-rfl9-eigenvalue-reaction) から

$$
\nu'=2x'=4(x^2+yz)=\nu^2+\mu\lambda.
$$

従って断面曲率尺度の式と2倍尺度の式で係数が変わります。$V$ だけを置き換えて対数内の $K$ を変えなければ評価も変わります。
<!-- solution-end -->

<a id="ex-rfl10-c01"></a>

### RFL10-C01 任意の曲率倍率による極限
- Level: C

閉3次元多様体の Ricci フローが初期の最小断面曲率下限 $-K$ を満たすとする（$K>0$）。時空間点列（時刻 $t_j\ge0$）の断面曲率尺度の曲率行列を $A_j$ とし、正数 $b_j\to\infty$ に対して $A_j/b_j$ が行列 $B$ に収束すると仮定する。

$B$ が半正定値であることを、$A_j/b_j$ の極限の最小固有値が負だと仮定して直接証明せよ。$B=0$ の場合も含めること。

<!-- solution-start -->
$B$ は対称行列の成分ごとの極限なので対称です。[半正定値の定義](../../../基礎科目/F0/F0-00F1/index.md#def-f0-00f1-positive-semidefinite) に反すると仮定すれば、ある単位ベクトル $v$ と $\delta>0$ について $v^{\mathsf T}Bv=-2\delta$ とできます。

行列の収束により十分大きな $j$ で $v^{\mathsf T}(A_j/b_j)v<-\delta$ です。[実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral) によれば最小固有値は単位方向の二次形式の最小値なので

$$
x_j/b_j\le v^{\mathsf T}(A_j/b_j)v<-\delta.
$$

従って $w_j=-x_j>\delta b_j>0$、$w_j\to\infty$ です。[一般の初期曲率下限での対数評価](#cor-rfl10-general-scale) と $t_j\ge0$ から

$$
\frac{s_j}{b_j}\ge
\frac{w_j}{b_j}(\log(w_j/K)-3).
$$

十分大きな $j$ で括弧は正であり、右辺は $\delta(\log(\delta b_j/K)-3)$ 以上なので $+\infty$ に発散します。しかし左辺は $\operatorname{tr}(A_j/b_j)\to\operatorname{tr}B$ に収束して有限です。矛盾により任意の単位ベクトルに対する二次形式が非負であり、$B$ は半正定値です。

$B=0$ なら初めからすべての二次形式は0で結論を満たします。この証明は倍率 $b_j$ を Frobenius ノルムに選ぶ必要も、極限行列が非零であることも要求していません。ただし行列の収束は問題の仮定であって、この評価だけからは導けません。
<!-- solution-end -->

## 7. 次講への接続

Hamilton–Ivey 評価により、曲率の大きな3次元 Ricci フローを拡大して有限な曲率極限が得られれば、その極限には負の曲率方向が残らないことが分かりました。次の RFL11 では、曲率そのものの上界から空間導関数を抑える Shi 導関数評価へ進みます。曲率の符号を制御することと、曲率の空間変動を制御することは別の課題です。

参考：[Topping, Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/)、[Chow–Knopf, The Ricci Flow: An Introduction](https://doi.org/10.1090/surv/110)。本講の評価は RFL9 の断面曲率尺度の領域から上記の方法で導出しました。
