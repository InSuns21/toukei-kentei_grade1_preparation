# RFL9 3次元曲率作用素とHamilton–Ivey pinching I

前提：[RFL1 Ricci フローとスケール](../RFL1/index.md)、[RFL3 曲率発展](../RFL3/index.md)、[RFL7 スカラー最大値原理](../RFL7/index.md)、[RFL8 テンソル最大値原理](../RFL8/index.md)、[RCG1 3次元の曲率](../../RCG/RCG1/index.md)、[F0-00F1 スペクトル定理](../../../基礎科目/F0/F0-00F1/index.md)。

## 1. 負の曲率がある初期値をどう扱うか

以下では [非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) を扱います。曲率行列とは [RCG1 の曲率行列](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix) のことで、三つの向き付き平面の基底に関する曲率作用素の実対称行列表示です。

[RFL8 の非負曲率作用素の保存](../RFL8/index.md#thm-rfl8-three-psd)は初期にすべての断面曲率が非負の場合を扱いました。しかし一般の3次元多様体では負の断面曲率があるかもしれません。スカラー曲率が正でも、例えば曲率行列の固有値が $-1,2,3$ なら負の方向が残ります。

そこで最も負の固有値の大きさと、全固有値の和を比較します。Hamilton–Ivey の評価は曲率が大きくなるにつれ負の方向を相対的に抑える評価です。この講では、反応項の計算と評価を表す凸領域の構成を行います。その領域の時間発展での保存は次講の課題です。

## 2. 曲率の尺度を固定する

一点を固定し、時刻 $t$ の正規直交枠を $e_1,e_2,e_3$ とします。曲率作用素 $R$ は [3次元の曲率復元公式](../../RCG/RCG1/index.md#thm-rcg1-three-dimensional-curvature) と同じ符号規約で表します。

$$
P_{ijkl}=g(R(e_i,e_j)e_l,e_k).
$$

枠の添字 $i,j,k,l$ はそれぞれ1から3までを走ります。[RCG1 の曲率行列](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix)と同じ向き付きの対 $23,31,12$ に関する対称行列を $A$ と書きます。例えば

$$
A_{11}=P_{2323},\qquad A_{12}=P_{2331}
$$

です。

[実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral)により実固有値を小さい順に $x\le y\le z$ とできます。

Ricci 行列を $\rho=(\operatorname{Ric}(e_i,e_j))_{i,j=1}^3$、スカラー曲率を $S=\operatorname{tr}\rho$（トレースは対角成分の和）、$I$ を3次単位行列とします。[RCG1 の曲率行列と Ricci の関係](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix)

$$
A=(S/2)I-\rho
$$

の両辺のトレースを取ると $\operatorname{tr}A=3S/2-S=S/2$ です。従って $\rho=(\operatorname{tr}A)I-A$ であり、曲率行列と Ricci 行列は同じ正規直交基底で対角化できます。具体的に、固有ベクトル $v$ が $Av=xv$ を満たすとき、

$$
\rho v=((\operatorname{tr}A)I-A)v=(y+z)v.
$$

従って対応する Ricci 固有値は順に $y+z,z+x,x+y$ です。スカラー曲率 $S$ はその和です。

$$
s:=\operatorname{tr}A=x+y+z,\qquad S=2s.
$$

最小断面曲率は $x$ です。実際、[3次元の曲率復元公式](../../RCG/RCG1/index.md#thm-rcg1-three-dimensional-curvature)によると単位法方向 $n$ を持つ平面の断面曲率は $n^{\mathsf T}An$ です。固有基底での成分を $n_1,n_2,n_3$ とすれば

$$
n^{\mathsf T}An=xn_1^2+yn_2^2+zn_3^2,\qquad
\sum_{i=1}^3n_i^2=1.
$$

各係数の二乗は非負なので最小は $x$、最大は $z$ であり、それぞれ固有方向で実現します。

ここでは $A$ の固有値は断面曲率と同じ尺度です。文献によっては $2A$ を曲率作用素として使います。このとき固有値は $2x,2y,2z$、その和は $S$ になります。二つの規約を混在させないことが重要です。

## 3. 拡散を取り除いた反応の解析

[RFL3 の動く正規直交枠における曲率発展式](../RFL3/index.md#thm-rfl3-moving-curvature)と[RFL8 の固定束への引き戻し](../RFL8/index.md#thm-rfl8-three-psd)に従うと、曲率行列の発展は拡散項と二次反応 $Q$ の和です。

固定束での $\partial A/\partial t$ は空間点を固定した時間微分で、動く枠の成分の $dP_{ijkl}/dt$ に対応します。

各点の代数的な反応だけを切り出し、時間だけの未知関数 $A(t)$ を考えます。第3・4節ではプライムは時間微分（例：$x'=dx/dt$）を表します。場所によって曲率が変化する実際の Ricci フローの固有値がこの常微分方程式だけで動くという意味ではありません。

<a id="thm-rfl9-eigenvalue-reaction"></a>

<!-- formal-statement-start -->
> **定理（3次元曲率作用素の固有値反応方程式）**
>
> 3次元の曲率行列 $A$ を断面曲率と同じ尺度で表し、RFL3 の曲率発展の二次項を $Q(A)$ とする。反応方程式 $A'=Q(A)$ の初期行列を正規直交固有基底で対角化する。その基底で解は対角のままであり、固有値を小さい順に $x,y,z$ とすれば、解の存在区間で

$$
\begin{aligned}
x'&=2(x^2+yz),\\
y'&=2(y^2+zx),\\
z'&=2(z^2+xy)
\end{aligned}
$$

> が成り立つ。初期の順序 $x\le y\le z$ は保存される。
<!-- formal-statement-end -->

### 証明の見取り図

曲率成分が対角のとき、添字対が一致する項だけが残ります。また基底の符号反転に関する反応の共変性から非対角反応はすべて0です。固有値の差はその差自身を因子に持つ微分方程式を満たすので、初期にあった順序を追い越しません。

<!-- proof-start -->
### 証明

3次元で向きを局所的に選びます。[RFL8 の3次元非負曲率作用素保存の証明](../RFL8/index.md#thm-rfl8-three-psd)で確認したように、曲率行列の正規直交固有基底は、向きを必要に応じて合わせれば、接空間の正規直交基底の対 $23,31,12$ から実現できます。従ってその枠で $P_{2323}=x,P_{3131}=y,P_{1212}=z$ とでき、異なる向き付き対の混合成分は0です。

[RFL3 の動く枠の曲率発展式](../RFL3/index.md#thm-rfl3-moving-curvature)から $23,23$ 成分の反応は次の通りです。

和の添字 $p,a$ はそれぞれ $1,2,3$ を独立に走り、$Q_{11}$ は曲率行列の第一対角成分を表します。

$$
\begin{aligned}
Q_{11}
={}&\sum_{p,a}P_{23pa}P_{pa23}\\
&+2\sum_{p,a}(P_{2p2a}P_{3p3a}-P_{2p3a}P_{3p2a}).
\end{aligned}
$$

第一の和には $(p,a)=(2,3),(3,2)$ だけが寄与します。それぞれ $x^2,(-x)^2$ で合計 $2x^2$ です。

第二の和の第一の積は、$P_{2p2a}$ が非零なら $p=a\ne2$、$P_{3p3a}$ が非零なら $p=a\ne3$ を要求するので $p=a=1$ だけが残り、値は $zy$ です。

第二の積は第一因子が非零なら $(p,a)=(3,2)$、第二因子が非零なら $(p,a)=(2,3)$ でなければならず、積は常に0です。従って $Q_{11}=2(x^2+yz)$ です。添字の巡回置換 $1\mapsto2\mapsto3\mapsto1$ は対の順序を $23\mapsto31\mapsto12\mapsto23$ とするので、同じ計算により $Q_{22}=2(y^2+zx)$、$Q_{33}=2(z^2+xy)$ となります。

非対角成分を確認します。接空間の向きを保つ符号反転 $D=\operatorname{diag}(-1,-1,1)$ は、対 $23,31,12$ の基底でも $D$ として作用します。

対角行列は $DAD=A$ で不変です。反応は正規直交枠での縮約から作られるので

$$
Q(DAD)=DQ(A)D.
$$

従って $Q_{13}=-Q_{13}$、$Q_{23}=-Q_{23}$ となり両者0です。$D=\operatorname{diag}(-1,1,-1)$ も用いると $Q_{12}=0$ です。対称性により反対側の三成分も0です。

反応は対称行列の6独立成分の多項式なので連続微分可能であり、有界球では導関数が有界です。従って [局所 Lipschitz 条件](../../../解析系/EVOL/EVOL6/index.md#def-evol6-local-lipschitz)を満たします。対角空間に制限した三変数の反応も同様です。[局所存在一意性](../../../解析系/EVOL/EVOL6/index.md#thm-evol6-local-wellposedness)において有限次元空間（それぞれ $\mathbb R^6,\mathbb R^3$）、線形部を零とすれば、積分方程式は $u(t)=u(0)+\int_0^t F(u(v))\,dv$ となります。連続な被積分関数を微分すれば元の常微分方程式なので、古典解が局所的に一意に得られます。対角の解を元の行列に戻した解と元の解は同じ初期値を持つため一致します。各時刻でこの局所議論を再開できるので、解の存在区間全体で対角性が保たれます。

最後に順序を確認します。

$$
\begin{aligned}
(y-x)'&=2(y-x)(x+y-z),\\
(z-y)'&=2(z-y)(y+z-x).
\end{aligned}
$$

例えば第一式では $y^2-x^2+zx-yz=(y-x)(y+x-z)$ を使いました。連続な係数の線形方程式として解くと

$$
y(t)-x(t)=(y(0)-x(0))
\exp\left(2\int_0^t(x+y-z)\,du\right).
$$

積分中の固有値は時刻 $u$ で評価します。指数関数は正なので差は非負のままです。同じく第二式の積分因子を用いると

$$
z(t)-y(t)=(z(0)-y(0))
\exp\left(2\int_0^t(y(u)+z(u)-x(u))\,du\right)
\ge0.
$$

重複固有値も分離せず、一意性と矛盾しません。
<!-- proof-end -->

定断面曲率なら $(x,y,z)=(k,k,k)$ であり、[固有値反応方程式](#thm-rfl9-eigenvalue-reaction)から $k'=4k^2$ です。

初期値を $k_0=k(0)$ とします。零なら零解、非零なら一意性により有限の存在区間で零を通りません。連鎖律から

$$
(1/k)'=-k'/k^2=-4.
$$

時間積分すると

$$
\frac1{k(t)}=\frac1{k_0}-4t,
\qquad k(t)=\frac{k_0}{1-4k_0t}
$$

です（初期時刻を含み分母が正の区間）。[球面と直線の積の曲率](../../RCG/RCG1/index.md#ref-rcg1-product-curvature)の $(0,0,k)$ では $k'=2k^2$ となります。これは曲率を2倍にする規約では係数が変わることを見抜く検算にもなります。

混合符号の例 $(x,y,z)=(-2,-1,4)$ では $Q_x=2(4-4)=0$、$Q_y=2(1-8)=-14$、$Q_z=2(16+2)=36$ です。一番小さい固有値が常に増加する、という単純な主張は成り立ちません。例えば $(-2,-1,5)$ では $Q_x=-2$ です。

## 4. 和の反応と負の固有値

最小固有値が負のとき $w=-x>0$ と置き、他の二つの和と積を $q=y+z$、$p=yz$ とします。$s=q-w$ です。最小固有値の負の部分を全行列について扱うため、$x\ge0$ の場合は $w=0$ と定めます。

<a id="prop-rfl9-negative-reaction"></a>

<!-- formal-statement-start -->
> **命題（負の最小固有値とトレースの反応）**
>
> 3次元曲率作用素の固有値反応方程式を考え、固有値を $x\le y\le z$、トレースを $s=x+y+z$ とする。$x<0$ の区間で $w=-x$、$q=y+z$、$p=yz$ とすると

$$
w'=-2(w^2+p),\qquad
s'=2(w^2+q^2-p-wq).
$$

> さらに

$$
q\ge-2w,\qquad -w(q+w)\le p\le q^2/4.
$$

> 符号にかかわらずトレースの反応は $s'\ge(4/3)s^2$ である。
<!-- formal-statement-end -->

### 証明の見取り図

$y,z$ の個別の値を和と積に置き換えれば、後で対数障壁を微分するときに積 $p$ の上限・下限だけを使って符号を決められます。

<!-- proof-start -->
### 証明

[固有値反応方程式](#thm-rfl9-eigenvalue-reaction)から $w'=-x'=-2(w^2+p)$ です。三式を足すと

$$
s'=2(x^2+y^2+z^2+xy+yz+zx).
$$

$x=-w$、$y^2+z^2=q^2-2p$、$xy+xz=-wq$ を代入し、第二の反応式を得ます。

順序から $y+w,z+w\ge0$ なので $q+2w\ge0$、また

$$
0\le(y+w)(z+w)=p+wq+w^2.
$$

従って $p\ge-w(q+w)$ です。一方 $(y-z)^2=q^2-4p\ge0$ から $p\le q^2/4$ です。

スカラー曲率の反応との対応も確認します。Ricci 固有値は $y+z,z+x,x+y$ なので

$$
\begin{aligned}
(y+z)^2+(z+x)^2+(x+y)^2
=2(x^2+y^2+z^2+xy+yz+zx)=s'.
\end{aligned}
$$

三つの実数 $a,b,c$ について

$$
3(a^2+b^2+c^2)-(a+b+c)^2
=(a-b)^2+(b-c)^2+(c-a)^2\ge0.
$$

これを $a=y+z,b=z+x,c=x+y$ に適用すると $s'\ge(2s)^2/3$ を得ます。従って $S'=2s'=2\|\operatorname{Ric}\|^2$ となり、[RFL3 のスカラー曲率発展式](../RFL3/index.md#thm-rfl3-scalar-evolution)の二次項と一致します。
<!-- proof-end -->

例えば $w=2,q=3$ とすると積の下限は $-10$、上限は $9/4$ です。下限は $(y,z)=(-2,5)$、上限は $(3/2,3/2)$ で達成されます。$w'$ は前者で12、後者で $-25/2$ となります。負の固有値の大きさだけを見て単調性を期待できない理由です。

## 5. Hamilton–Ivey 領域を作る

閉3次元多様体上の滑らかな非正規化 Ricci フローを考えます。曲率の単位を定数倍変換によって正規化し、初期の最小固有値を全点で $x\ge-1$ と仮定します。ここでの $-1$ は断面曲率尺度であり、2倍の曲率行列を使う規約なら初期下限は $-2$ です。

一般の下限 $x\ge-K$（$K>0$）からは、[RFL1 の Ricci フローのスケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling)を使います。新しい時刻を $\tau=Kt$ とすると、変換後の計量は

$$
\widetilde g(\tau)=Kg(\tau/K).
$$

閉多様体の各連結成分は完備なのでこの変換を適用できます。[曲率の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling)により新しい初期曲率の最小固有値は $x/K\ge-1$ となります。

初期の $s$ は $-3$ 以上です。[RFL7 のスカラー曲率下限](../RFL7/index.md#thm-rfl7-scalar-lower-bound)に $n=3$、$S(0)\ge-6$ を代入すると、閉3次元多様体上の滑らかな Ricci フローに対し

$$
S(t)\ge-\frac6{1+4t},
\qquad
s(t)\ge-\frac3{1+4t}.
$$

一方で求めたいのは、負の方向の大きさ $w$ が大きいとき、$s$ が少なくとも $w$ と対数の積の大きさになるという評価です。

$a=1+2t$、$f_a(w)=w(\log(aw)-3)$（$w>0$）とします。$s\ge-3/a$ は先ほどの下限より弱いですが、反応障壁と同じ $a$ を使える利点があります。対数の引数 $aw$ は正規化した無次元量です。

ここでは $a>0$ を固定し、$w$ を変数とする導関数を $f_a'(w)=\partial f_a(w)/\partial w$、二階導関数を $f_a''(w)$ と書きます。第3・4節の時間微分とは区別します。$f_a$ の微分は

$$
f_a'(w)=\log(aw)-2,\qquad f_a''(w)=1/w.
$$

従って $w=e^2/a$ までは減少し、それ以後は増加します。このまま $w=\max(0,-x)$ と合成して凸性を主張するのは誤りです。減少する部分を定数で置き換え、スカラー下限と組み合わせます。

<a id="def-rfl9-pinching-region"></a>

<!-- formal-statement-start -->
> **定義（Hamilton–Ivey 領域）**
>
> $t\ge0$、$a=1+2t$ とする。非負実数 $w$ に対し

$$
g_a(w)=
\begin{cases}
-3/a,&0\le w\le e^2/a,\\
\max\{-3/a,\ w(\log(aw)-3)\},&w>e^2/a
\end{cases}
$$

> と定める。実対称3次行列 $A$ の最小固有値を $x$、トレースを $s$、$w=\max(0,-x)$ とする。時刻 $t$ の Hamilton–Ivey 領域を

$$
\mathcal K_t=\{A:s\ge g_a(w)\}
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl9-pinching-region -->
**定義の確認**

定義の対象は実対称3次行列であり、以下の対角行列はすべてその条件を満たします。$\operatorname{diag}(d_1,d_2,d_3)$ は対角成分が $d_i$、非対角成分が0の行列です。

[スペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral) に対応して、標準基底の第 $i$ ベクトル $u_i$ について $Au_i=d_i u_i$ なので、最小固有値は $\min_i d_i$ です。従って判定に必要な二量は

$$
w=\max(0,-\min_i d_i),
\qquad s=d_1+d_2+d_3
$$

となります。$t\ge0$ の指定から $a=1+2t$ を決め、$w$ の範囲に応じて $g_a(w)$ を計算し、最後に $s\ge g_a(w)$ を確認します。

$t=0$、$A=\operatorname{diag}(-1,2,3)$ なら $a=1$、$w=1\le e^2$、$s=4$、$g_1(1)=-3$ なので領域に属します。$A=\operatorname{diag}(-4,0,1)$ も $w=4<e^2$、$s=-3$ なので境界に属します。

一方 $A=\operatorname{diag}(-e^3,e^3,0)$ なら $w=e^3>e^2$、$s=0$、$g_1(w)=\max(-3,0)=0$ で境界です。最後の固有値を $-1$ に替えると最小固有値は変わらず $s=-1<0$ となるので領域外です。
<!-- definition-example-end -->

この領域が単なる技巧ではなく、対数評価を保持しながら[凸集合](../../../応用系/OPT/OPT1/index.md#def-opt1-convex-set)となることを示します。実対称3次行列空間で二点間の線分が領域内に留まることを確認します。

<a id="thm-rfl9-region-geometry"></a>

<!-- formal-statement-start -->
> **定理（Hamilton–Ivey 領域の初期包含・凸性・評価）**
>
> 断面曲率尺度の実対称3次行列空間上で、各 $t\ge0$ の Hamilton–Ivey 領域 $\mathcal K_t$ は空でない閉凸集合であり、正規直交基底変換で保存される。
>
> 初期時刻で最小固有値 $x\ge-1$ の行列は $\mathcal K_0$ に属する。さらに $A\in\mathcal K_t$ で $x<0$ なら $w=-x$ に対し

$$
s\ge w(\log((1+2t)w)-3).
$$

> 逆に $s\ge-3/(1+2t)$ と、$x<0$ の場合の上の不等式が成り立つなら $A\in\mathcal K_t$ である。
<!-- formal-statement-end -->

### 証明の見取り図

$g_a$ は定数部分と増加する凸関数部分をつなげた非減少凸関数です。最小固有値の負の部分も凸関数です。両者を合成してからトレースと比較すれば凸集合になります。小さな $w$ に対する対数評価は固有値の順序そのものから得られます。

<!-- proof-start -->
### 証明

$a\ge1$ を固定し、$b=e^2/a$ と置きます。接続点では

$$
f_a(b)=-e^2/a<-3/a,\qquad f_a'(b)=0.
$$

補助関数を次のように定めます。

$$
h_a(w)=\begin{cases}
f_a(b),&0\le w\le b,\\
f_a(w),&w>b.
\end{cases}
$$

接続点で値と一階微分が一致します。微分は前半で0、後半で $\log(aw)-2>0$ かつ増加します。任意の $0\le u<r<v$ に対して平均値の定理を二つの区間で用いると、導関数の非減少性から

$$
\frac{h_a(r)-h_a(u)}{r-u}
\le
\frac{h_a(v)-h_a(r)}{v-r}.
$$

両辺に正の分母を掛けて整理すると

$$
h_a(r)\le\frac{v-r}{v-u}h_a(u)
+\frac{r-u}{v-u}h_a(v).
$$

これは [凸関数の定義](../../../応用系/OPT/OPT1/index.md#def-opt1-convex-function) そのものです。導関数が非負でもあるので $h_a$ は非減少凸関数です。

二つの凸関数の点ごとの最大は凸です。実際、$0\le\theta\le1$ に対し各関数の $\theta u+(1-\theta)v$ での値は、各端点での最大値を重み付きで足した量以下だからです。従って

$$
g_a(w)=\max\{-3/a,h_a(w)\}
$$

も連続な非減少凸関数です。

[実対称行列のスペクトル定理](../../../基礎科目/F0/F0-00F1/index.md#thm-real-symmetric-spectral)により、単位ベクトル $v$ での二次形式の最小値が最小固有値です。従って

$$
w(A)=\max\left(0,\max_{|v|=1}(-v^{\mathsf T}Av)\right).
$$

$A,B$ を対称行列、$0\le\theta\le1$ とします。任意の単位 $v$ に対して

$$
\begin{aligned}
-v^{\mathsf T}(\theta A+(1-\theta)B)v
&=-\theta v^{\mathsf T}Av-(1-\theta)v^{\mathsf T}Bv\\
&\le\theta w(A)+(1-\theta)w(B).
\end{aligned}
$$

右辺は非負なので左辺の単位方向での最大と0の最大を取っても不等式が保たれます。よって $w$ は凸です。また単位方向での二次形式の差は行列差の Frobenius ノルム（全成分の二乗和の平方根）以下です。実際 $|v^{\mathsf T}(A-B)v|$ は成分ごとの [Cauchy–Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)で

$$
\left(\sum_{i,j}(A-B)_{ij}^2\right)^{1/2}
\left(\sum_{i,j}v_i^2v_j^2\right)^{1/2}
=\|A-B\|_F
$$

以下です。任意の単位 $v$ で $-v^{\mathsf T}Av\le w(B)+\|A-B\|_F$ であり、右辺は非負です。従って最大値と0を比較しても $w(A)\le w(B)+\|A-B\|_F$ です。$A,B$ を交換した不等式も合わせて

$$
|w(A)-w(B)|\le\|A-B\|_F
$$

となり、$w$ は連続です。

$g_a$ の非減少性と凸性をこの順に用いると

$$
\begin{aligned}
g_a(w(\theta A+(1-\theta)B))
&\le g_a(\theta w(A)+(1-\theta)w(B))\\
&\le\theta g_a(w(A))+(1-\theta)g_a(w(B)).
\end{aligned}
$$

$A,B\in\mathcal K_t$ なら最後の右辺は $\theta\operatorname{tr}A+(1-\theta)\operatorname{tr}B$ 以下です。トレースは線形なので $\theta A+(1-\theta)B\in\mathcal K_t$ です。

$g_a,w,\operatorname{tr}$ は連続であり非負条件の逆像なので閉集合です。

零行列は $s=0$、$g_a(0)=-3/a$ で属します。正規直交基底変換は固有値とトレースを保つので領域も保存します。

初期には $a=1$、$x\ge-1$ なら $w\le1<e^2$ で $g_1(w)=-3$ です。三つの固有値はすべて $-1$ 以上なので $s\ge-3$、従って初期包含が成立します。

次に $x<0$ とします。$w=-x>0$ なので順序から $s\ge-3w$ です。

- $0<w\le1/a$ では $\log(aw)\le0$、従って $f_a(w)\le-3w\le s$ です。
- $1/a<w\le e^2/a$ では $f_a$ は減少し、$f_a(1/a)=-3/a$ なので $f_a(w)\le-3/a\le s$ です。
- $w>e^2/a$ では定義から $s\ge g_a(w)\ge f_a(w)$ です。

以上で対数評価を得ました。逆向きは $w\le e^2/a$ ならスカラー下限だけで定義を満たし、$w>e^2/a$ なら二つの不等式からその最大以上となることによります。
<!-- proof-end -->

ここまでで時刻ごとの領域が凸であることが分かりました。初期包含と凸性だけでは時間発展での保存はまだ言えません。[RFL8 のテンソル最大値原理](../RFL8/index.md#thm-rfl8-tensor-maximum)は固定された凸集合に対するものです。次講では動く境界の速度を反応が追い越さないことを検査します。

## 6. 障壁を微分する準備

対数の条件を $H(t)=s(t)-f_{a(t)}(w(t))\ge0$ と書きます。ここでは $w(t)>0$ の反応解に沿って、$a(t)=1+2t$ と負の固有値の大きさの双方が変化します。

プライムは再び時間微分を表します。第5節の $f_a'(w)$ は $a$ を固定した微分であったことに注意します。二変数関数

$$
F(a,w)=w(\log(aw)-3)
$$

を定めると、$a,w>0$ で

$$
\frac{\partial F}{\partial a}=\frac wa,\qquad
\frac{\partial F}{\partial w}=\log(aw)-2.
$$

時間について連鎖律を適用し、$a'=2$ を代入すると

$$
\frac{d}{dt}f_a(w)
=(\log(aw)-2)w'+\frac{2w}{a}.
$$

第一項は負の固有値の変化、第二項は時刻とともに障壁自体が動く効果です。[負の最小固有値とトレースの反応](#prop-rfl9-negative-reaction)を代入すると

$$
\begin{aligned}
H'={}&2(w^2+q^2-p-wq)\\
&+2(\log(aw)-2)(w^2+p)-2w/a.
\end{aligned}
$$

境界 $H=0$ では $q-w=w(\log(aw)-3)$、すなわち $q/w=\log(aw)-2$ です。従ってこの境界では

$$
H'=2\{w^2+q^2+(q/w-1)p-w/a\}.
$$

$wq$ が打ち消されて積 $p$ の係数だけが残りました。係数 $q/w-1$ の符号が変わるので、$p$ の上限と下限を使い分ける必要があります。次講ではこれを使って、実際に動く境界での不変性を示します。

文献の規約の比較：$2A$ の固有値を $\nu=2x,\mu=2y,\lambda=2z$ とすると $\nu'=\nu^2+\mu\lambda$ です。初期に $\nu\ge-2$、$W=-\nu=2w>0$ なら本講の対数評価は

$$
S\ge W\{\log(W/2)+\log(1+2t)-3\}.
$$

時間因子と対数内の初期尺度を同時に変換する必要があります。

参考：[Topping, Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/)、[Chow–Knopf, The Ricci Flow: An Introduction](https://doi.org/10.1090/surv/110)。本講では既習の曲率発展式から必要な代数計算を導きました。

## 7. 演習

<a id="ex-rfl9-a01"></a>

### RFL9-A01 固有値と Ricci の対応
- Level: A

曲率行列の固有値が $-2,1,4$ のとき、対応する Ricci 固有値とスカラー曲率、最小断面曲率を求めよ。

<!-- solution-start -->
[RCG1 の曲率行列](../../RCG/RCG1/index.md#ref-rcg1-curvature-matrix)から $s=-2+1+4=3$、$\rho=sI-A$ です。対応する Ricci 固有値は

$$
3-(-2)=5,\qquad 3-1=2,\qquad 3-4=-1.
$$

和は $5+2-1=6=2s=S$ です。単位法方向の二次形式の最小は最小固有値 $-2$ で実現します。従って正のスカラー曲率でも負の断面曲率があります。
<!-- solution-end -->

<a id="ex-rfl9-a02"></a>

### RFL9-A02 混合符号での反応
- Level: A

初期固有値 $(-3,-2,5)$ に対する三つの反応とスカラー曲率の反応を求めよ。最小固有値が増加するかも判定せよ。

<!-- solution-start -->
[固有値反応方程式](#thm-rfl9-eigenvalue-reaction)から

$$
x'=2(9-10)=-2,\quad
y'=2(4-15)=-22,\quad
z'=2(25+6)=62.
$$

$s'=38$ なので $S'=76$ です。Ricci 固有値は $3,2,-5$ であり $2(9+4+25)=76$ と照合できます。最小固有値は初期に減少します。これは拡散を取り除いた反応についての結論です。
<!-- solution-end -->

<a id="ex-rfl9-a03"></a>

### RFL9-A03 積の取り得る範囲
- Level: A

$w=1,q=4$ とし、$y,z\ge-w$、$y+z=q$ とする。積 $p$ の最小と最大を求め、達成する組を示せ。

<!-- solution-start -->
[負の最小固有値とトレースの反応](#prop-rfl9-negative-reaction)の積の評価から

$$
-1(4+1)=-5\le p\le4^2/4=4.
$$

下限は $(y,z)=(-1,5)$ で積 $-5$、上限は $(2,2)$ で積4となり、両方とも和4と下限 $-1$ の条件を満たします。従ってこの範囲の端点は実際に達成可能です。
<!-- solution-end -->

<a id="ex-rfl9-a04"></a>

### RFL9-A04 領域への所属
- Level: A

$t=1/2$、$A=\operatorname{diag}(-1,0,0)$ と $B=\operatorname{diag}(-e^3/2,0,e^3/2-1)$ が Hamilton–Ivey 領域に属するか判定せよ。

<!-- solution-start -->
$a=1+2t=2$ です。[Hamilton–Ivey 領域の定義](#def-rfl9-pinching-region)において $A$ の場合は

$$
w=1\le e^2/2,\qquad g_2(1)=-3/2,\qquad s=-1.
$$

トレースは下限以上なので属します。

一方、$B$ の最小固有値は $-e^3/2$ なので

$$
w=e^3/2>e^2/2,\qquad \log(2w)=3,\qquad g_2(w)=0.
$$

しかし $s=-1$ なので属しません。後者はスカラー下限だけは満たしています。
<!-- solution-end -->

<a id="ex-rfl9-b01"></a>

### RFL9-B01 等しい固有値の保存と二つの尺度
- Level: B

反応方程式で $x(0)=y(0)$ ならその等しさが保たれることを差の方程式から示せ。また $x=y=0,z(0)=2$ の解を断面曲率尺度と2倍尺度で求めよ。

<!-- solution-start -->
[固有値反応方程式](#thm-rfl9-eigenvalue-reaction)から $d=y-x$ とすれば $d'=2(x+y-z)d$ です。係数 $c(t)=2(x(t)+y(t)-z(t))$ と積分因子 $m(t)=\exp(-\int_0^t c(u)\,du)$ を定めます。積の微分と $m'=-cm$ から

$$
(md)'=m'd+md'=-cmd+mcd=0.
$$

$m(0)=1$、$m(t)>0$ なので $d(t)=d(0)/m(t)$ です。初期に $d=0$ なら全時刻で $d=0$ です。

$x=y=0$ を代入すると $x'=y'=0$ であり、反応方程式の局所一意性からそのままです。$z'=2z^2$、初期 $z=2$ です。零解との一意性から存在区間で $z>0$ なので、連鎖律で $(1/z)'=-z'/z^2=-2$ です。時刻 $0$ から $t$ まで積分して $1/z=1/2-2t$ を得ます。従って

$$
z(t)=\frac2{1-4t},\qquad 0\le t<1/4.
$$

2倍尺度の固有値 $\lambda=2z$ なら $\lambda'=2z'=4z^2=\lambda^2$ です。初期値4から $(1/\lambda)'=-1$、$\lambda=4/(1-4t)$ となり、先の解の2倍と一致します。
<!-- solution-end -->

<a id="ex-rfl9-b02"></a>

### RFL9-B02 対数評価の小さい負曲率領域
- Level: B

$a\ge1$ とする。$0<w\le1/a$ ではスカラー下限を仮定しなくても $s\ge f_a(w)$ が成り立つことを示せ。また $1/a<w\le e^2/a$ では $s\ge-3/a$ を使えばよい理由を説明せよ。

<!-- solution-start -->
最小固有値 $x=-w$ に対して他の二つも $-w$ 以上なので $s\ge-3w$ です。第一領域では $\log(aw)\le0$、$f_a(w)=-3w+w\log(aw)\le-3w\le s$ です。

第二領域では $f_a'(w)=\log(aw)-2\le0$ なので $f_a(w)\le f_a(1/a)=-3/a$ です。従って $s\ge-3/a$ を仮定すれば $s\ge f_a(w)$ です。この区別が [Hamilton–Ivey 領域の評価](#thm-rfl9-region-geometry)で小さい負曲率に対する対数関数を直接凸性の条件に使わなかった理由です。
<!-- solution-end -->

<a id="ex-rfl9-b03"></a>

### RFL9-B03 凸性で使う非減少性
- Level: B

$t=0$ とする。次の行列が Hamilton–Ivey 領域に属することを確かめ、中点の $w,s$ を計算せよ。

$$
A=\operatorname{diag}(-e^3,e^3,0),\qquad
B=\operatorname{diag}(e^3,-e^3,0).
$$

また、$g_1$ の代わりに $f_1$ をそのまま使う場合、合成関数 $A\mapsto f_1(w(A))$ の凸性が保証されないことを、次の行列と連続延長 $f_1(0)=0$ で示せ。

$$
A_1=\operatorname{diag}(-1,1,0),\qquad A_2=-A_1.
$$

<!-- solution-start -->
$A,B$ はともに $w=e^3,s=0$、$g_1(w)=\max(-3,e^3(3-3))=0$ なので [Hamilton–Ivey 領域の定義](#def-rfl9-pinching-region)を満たします。中点は零行列で $w=s=0$、$g_1(0)=-3$ なのでやはり属します。

後半の $A_1,A_2$ ではどちらも $w=1$、$f_1(1)=-3$ です。中点は零行列です。

$w\downarrow0$ のとき $u=-\log w\to+\infty$ と置くと $w\log w=-ue^{-u}$ です。指数関数の級数から $e^u\ge u^2/2$ なので、正の $u$ に対し

$$
0\le ue^{-u}\le\frac2u\longrightarrow0.
$$

また $-3w\to0$ なので連続延長した $f_1(0)$ は0です。

凸性なら中点の値は端点の平均 $-3$ 以下であるはずですが、$0>-3$ です。従って合成は凸でありません。これは $f_1$ の減少部分に由来します。定数部分を接続した $g_1$ の非減少性が [領域の凸性の証明](#thm-rfl9-region-geometry)で使われた理由です。
<!-- solution-end -->

<a id="ex-rfl9-b04"></a>

### RFL9-B04 障壁の時間微分
- Level: B

$a=1+2t$、$w>0$ のとき $H=s-w(\log(aw)-3)$ を反応に沿って微分し、$H=0$ なら

$$
\frac{H'}2=w^2+q^2+(q/w-1)p-w/a
$$

となることを再現せよ。

<!-- solution-start -->
$w>0$、$a=1+2t>0$ なので対数の引数は正です。$H',w',s',a'$ はすべて時間微分です。積と連鎖律から

$$
\begin{aligned}
H'&=s'-w'(\log(aw)-3)
-w(a'/a+w'/w)\\
&=s'-(\log(aw)-2)w'-2w/a.
\end{aligned}
$$

[負の最小固有値とトレースの反応](#prop-rfl9-negative-reaction)を代入して

$$
H'/2=w^2+q^2-p-wq+(\log(aw)-2)(w^2+p)-w/a.
$$

境界で $s=q-w=w(\log(aw)-3)$ だから $q/w=\log(aw)-2$ です。代入すると $(q/w)w^2=wq$ が $-wq$ を打ち消します。$-p+(q/w)p=(q/w-1)p$ をまとめれば目的の式になります。
<!-- solution-end -->

<a id="ex-rfl9-c01"></a>

### RFL9-C01 正のトレースと負の方向の尺度
- Level: C

$A_j$ を対称3次行列の列とし、$t_j\ge0$、$A_j\in\mathcal K_{t_j}$、$s_j=\operatorname{tr}A_j\to+\infty$ とする。$w_j=\max(0,-\lambda_{\min}(A_j))$ と置く。ここで $\lambda_{\min}$ は最小固有値を表す。

1. $L>0$ とする。$s_j>0$ のとき、$w_j\le L$ なら $w_j/s_j\le L/s_j$ であることを示せ。
2. $L>e^3$、$w_j>L$ のとき $w_j/s_j\le1/(\log L-3)$ を示せ。
3. これらを組み合わせ、$w_j/s_j\to0$ を示せ。領域の保存を証明する前に、実際の Ricci フローの任意の点列にこの結論を適用してよいか説明せよ。

<!-- solution-start -->
1. $s_j>0$ なので $w_j\le L$ の両辺を $s_j$ で割って $0\le w_j/s_j\le L/s_j$ です。固定した $L$ では右辺は0に収束します。

2. $w_j>L>e^3$ なら最小固有値は負です。[Hamilton–Ivey 領域の評価](#thm-rfl9-region-geometry)と $a_j=1+2t_j\ge1$ から

$$
s_j\ge w_j(\log(a_jw_j)-3)
\ge w_j(\log L-3)>0.
$$

正の $s_j$ と $\log L-3$ で割れば主張を得ます。

3. 任意の $\varepsilon>0$ に対し $L=\exp(4+1/\varepsilon)$ を取ると $1/(\log L-3)=1/(1+1/\varepsilon)<\varepsilon$ です。$s_j\to+\infty$ なので十分大きな $j$ では $s_j>L/\varepsilon$ です。$w_j\le L$ なら第1問で比は $\varepsilon$ 未満、$w_j>L$ なら第2問で同じ結論です。従って比は0に収束します。

スカラー曲率で割る場合は $S_j=2s_j$ なので $w_j/S_j=(w_j/s_j)/2\to0$ です。ただしこれは領域への所属を仮定した代数的結論です。実際の Ricci フローの点列が領域内にあるためには、初期値から全時刻へ領域が保存されることを別途証明する必要があります。固定領域のテンソル最大値原理だけでは時間依存の境界の扱いが残ります。
<!-- solution-end -->

## 8. 次講への接続

3次元では固有値反応方程式と積の範囲から曲率の代数を制御できました。さらに対数評価を表す時間依存凸領域を構成し、初期包含と、所属した行列の高曲率極限で負の方向が相対的に消えることを確認しました。RFL10 では境界の速度を含む不変性を証明し、これを滑らかな Ricci フローに適用します。
