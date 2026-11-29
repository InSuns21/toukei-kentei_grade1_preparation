# RCG1 曲率テンソル・Ricci・断面曲率の規約と次元3の恒等式

前提：[GEO16 Riemann 曲率](../../GEO/GEO16/index.md)。

## 1. どの曲率を制御すればよいか

曲がった空間を比較するとき、すべての方向の曲率を一つずつ調べるのは大変です。[GEO16](../../GEO/GEO16/index.md) では二次元の接平面ごとの曲率と、そこから方向ごとの和を取った曲率を学びました。これからは曲率の上限・下限を使って距離や体積を評価します。そこで、どの曲率を知ればどこまで元の情報を取り戻せるかを調べます。

特に3次元では、方向ごとの和を取っても、すべての曲率情報を復元できます。この事実は後の Ricci フローで重要になります。

### 符号と縮約を固定する

$(M,g)$ を $n\ge2$ 次元の [Riemann 多様体](../../GEO/GEO12/index.md#def-geo12-riemannian-metric)、$\nabla$ をその [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita)とします。

[曲率作用素・Riemann 曲率テンソル](../../GEO/GEO16/index.md#def-geo16-curvature)の規約をそのまま使います。まず $X,Y,Z,W$ は滑らかなベクトル場とします。$\nabla_X$ は $X$ 方向の共変微分、$[X,Y]$ は [Lie 括弧](../../GEO/GEO5/index.md#def-geo5-lie-bracket)です。

$$
R(X,Y)Z=\nabla_X\nabla_Y Z-\nabla_Y\nabla_X Z-\nabla_{[X,Y]}Z,
$$

$$
\operatorname{Rm}(X,Y,Z,W)=g(R(X,Y)Z,W).
$$

[曲率作用素のテンソル性](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate)により、これらの値は点 $p$ での接ベクトルだけで決まります。以下、同じ記号でその点での曲率を表し、$g$ も $g_p$ を表すものとします。

点 $p$ で正規直交基底 $e_1,\ldots,e_n$ を選びます。和の添字は特に断らない限り $1$ から $n$ までです。

[断面曲率](../../GEO/GEO16/index.md#def-geo16-sectional-curvature)は二次元部分空間 $\sigma=\operatorname{span}\{u,v\}$ に対し

$$
K(\sigma)=\frac{\operatorname{Rm}(u,v,v,u)}
{g(u,u)g(v,v)-g(u,v)^2}
$$

です。$u,v$ は一次独立なので [Cauchy--Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)の等号は成立せず、分母は正です。[断面曲率の基底不変性](../../GEO/GEO16/index.md#prop-geo16-sectional-basis-invariance)により、平面の基底の取り方に依存しません。直交単位ベクトルなら分母は1になります。一方、[Ricci 曲率・スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)は

$$
\operatorname{Ric}(Y,Z)=\sum_i\operatorname{Rm}(e_i,Y,Z,e_i),
\qquad
S=\operatorname{Scal}=\sum_j\operatorname{Ric}(e_j,e_j).
$$

以下ではスカラー曲率を $S$ と略記します。$K_{ij}=K(\operatorname{span}\{e_i,e_j\})$（$i\ne j$）と置きます。[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)から $K_{ij}=K_{ji}$ であり、同一方向が二回現れる $\operatorname{Rm}(e_j,e_j,e_j,e_j)$ は0です。したがって

$$
\operatorname{Ric}(e_j,e_j)=\sum_{i\ne j} K_{ij},
\qquad
S=2\sum_{i<j}K_{ij}.
$$

$S$ は断面曲率の単なる平均ではなく、各平面を二度数えた和です。

例として、半径 $a>0$ の標準球面 $S^n(a)$ には Euclid 空間からの誘導計量を入れます。外向き単位法線に関する第二基本形式は $-g/a$ なので、[Gauss 方程式の内在表示](../../GEO/GEO16/index.md#prop-geo16-gauss-intrinsic)から、すべての断面曲率は $1/a^2$ です。[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor)に $c=1/a^2$ を入れると

$$
R(X,Y)Z=a^{-2}\bigl(g(Y,Z)X-g(X,Z)Y\bigr).
$$

直交単位ベクトル $u,v$ なら $R(u,v)v=a^{-2}u$ なので $K=a^{-2}$ です。[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions)に同じ曲率を代入して

$$
\operatorname{Ric}=(n-1)a^{-2}g,\qquad S=n(n-1)a^{-2}
$$

を得ます。もし $R$ の定義だけを逆符号に変えると、この三つの符号がすべて逆転します。添字順も固定する必要があります。例えば $g(R(u,v)u,v)=-K$ です。

<a id="ref-rcg1-curvature-matrix"></a>

## 2. 三つの平面から全成分へ

ここからは一点の3次元接空間 $T_pM$ を考え、正規直交基底の添字は $1,2,3$ を走ります。$\rho_{ij}=\operatorname{Ric}(e_i,e_j)$ と書き、$\rho=(\rho_{ij})$ をその基底に関する Ricci 曲率の行列とします。[Ricci 曲率の対称性](../../GEO/GEO16/index.md#prop-geo16-ricci-symmetric)と双線形性により、$Y=\sum_i y_i e_i$、$Z=\sum_j z_j e_j$ なら

$$
\operatorname{Ric}(Y,Z)=\sum_{i,j}y_i\rho_{ij}z_j
=y^{\mathsf T}\rho z.
$$

ここで $y,z$ は成分を並べた列ベクトル、$\mathsf T$ は転置です。従って $\rho$ は対称行列であり、行列による二次形式の計算は元の Ricci 曲率の値を計算することにほかなりません。まず対角成分だけを眺めると

$$
\begin{aligned}
\rho_{11}&=K_{12}+K_{31},\\
\rho_{22}&=K_{12}+K_{23},\\
\rho_{33}&=K_{23}+K_{31}.
\end{aligned}
$$

三式を足して $S=2(K_{12}+K_{23}+K_{31})$ を得ます。従って

$$
K_{23}=S/2-\rho_{11},\qquad
K_{31}=S/2-\rho_{22},\qquad
K_{12}=S/2-\rho_{33}.
$$

例えば $\rho_{11}=2,\rho_{22}=3,\rho_{33}=5$ なら $S=10$ で、$(K_{23},K_{31},K_{12})=(3,2,0)$ です。三つの断面曲率を足し直すと、それぞれの Ricci 成分が戻ります。

しかし三つの座標平面の値だけでは、任意の傾いた平面の曲率を計算できません。そこで、曲率テンソルの混合成分を一緒に保持する行列を作ります。

[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)によれば、最初の二変数と最後の二変数をそれぞれ交換すると符号が反転し、二組を丸ごと交換しても値は変わりません。よって一組の中で同じ添字が二度現れる成分を除き、向き付きの三組

$$
(2,3),\quad(3,1),\quad(1,2)
$$

だけを記録すれば全成分が復元できます。これらを順に $P_1,P_2,P_3$ とし、$P_a=(i,j)$、$P_b=(k,\ell)$ なら

$$
C_{ab}=\operatorname{Rm}(e_i,e_j,e_\ell,e_k)
$$

と置きます。最後の二つを逆順にしたので対角成分が $K_{23},K_{31},K_{12}$ になります。対交換と二回の符号反転により $C_{ab}=C_{ba}$ です。

混合成分を求めるため、まず [Ricci 曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)の定義に $Y=e_1$、$Z=e_2$ を代入して $\rho_{12}$ を計算します。

$$
\begin{aligned}
\rho_{12}
&=\sum_{i=1}^3\operatorname{Rm}(e_i,e_1,e_2,e_i)\\
&=\operatorname{Rm}(e_3,e_1,e_2,e_3)\\
&=-C_{21}=-C_{12}.
\end{aligned}
$$

$i=1$ では最初の二変数、$i=2$ では最後の二変数が等しいので0です。残りの非対角成分も、消えない項をそれぞれ書くと

$$
\begin{aligned}
\rho_{13}
&=\operatorname{Rm}(e_2,e_1,e_3,e_2)=-C_{31},\\
\rho_{23}
&=\operatorname{Rm}(e_1,e_2,e_3,e_1)=-C_{32}.
\end{aligned}
$$

従って三つの座標平面に対応する行列は

$$
C=\begin{pmatrix}
S/2-\rho_{11}&-\rho_{12}&-\rho_{13}\\
-\rho_{12}&S/2-\rho_{22}&-\rho_{23}\\
-\rho_{13}&-\rho_{23}&S/2-\rho_{33}
\end{pmatrix}.
$$

これは $C=(S/2)I-\rho$ です。$I$ は $3\times3$ の単位行列です。両方とも対称 $3\times3$ 行列なので、6個の成分ですべてを記述できます。

任意のベクトル $u=\sum_i u_i e_i$、$v=\sum_i v_i e_i$ に対して

$$
w=\begin{pmatrix}
u_2v_3-u_3v_2\\
u_3v_1-u_1v_3\\
u_1v_2-u_2v_1
\end{pmatrix}
$$

と置きます。各 $w_a$ は向き付きの組 $P_a=(i,j)$ に対応する $u_iv_j-u_jv_i$ です。[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)により、最初の二変数の展開で $(i,j)$ と $(j,i)$ をまとめると係数は $w_a$ になります。最後の二変数では $P_b=(k,\ell)$ に対して引数を $(e_\ell,e_k)$ の順で記録したので、係数は $v_\ell u_k-v_k u_\ell=w_b$ です。したがって

$$
\begin{aligned}
\operatorname{Rm}(u,v,v,u)
&=\sum_{a,b=1}^3 C_{ab}w_aw_b\\
&=w^{\mathsf T}Cw.
\end{aligned}
$$

例えば最初の組 $(2,3)$ と二番目の組 $(3,1)$ の寄与は $C_{12}(u_2v_3-u_3v_2)(u_3v_1-u_1v_3)$ であり、逆の組の寄与と合わせると $2C_{12}w_1w_2$ です。また

$$
\begin{aligned}
g(u,u)g(v,v)-g(u,v)^2
&=\sum_{i<j}(u_iv_j-u_jv_i)^2\\
&=w^{\mathsf T}w.
\end{aligned}
$$

最初の等式は二つの積を展開し、$i=j$ の項を相殺し、$i<j$ と $j<i$ を組にすれば得られます。一次独立なら $w\ne0$ です。よって $K=w^{\mathsf T}Cw/(w^{\mathsf T}w)$ として任意の平面を調べられます。

## 3. 基底を使わない3次元の復元公式

前節で Ricci 成分を知れば全成分が決まることが分かりました。ここではベクトルをどの基底で表示しても使える式に直します。各項は Ricci 曲率と計量の積であり、最後にスカラー曲率を用いて重複分を引きます。

<a id="thm-rcg1-three-dimensional-curvature"></a>

<!-- formal-statement-start -->
> **定理（3次元の曲率復元公式）**
> 3次元 Riemann 多様体 $(M,g)$ の Levi-Civita 接続を $\nabla$ とし、曲率作用素の規約を

$$
R(X,Y)Z=\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z
$$

> とする。曲率テンソルは

$$
\operatorname{Rm}(X,Y,Z,W)=g(R(X,Y)Z,W)
$$

> とする。$\operatorname{Ric}$ を Ricci 曲率、$S$ をスカラー曲率とする。
> 各点の任意の接ベクトル $X,Y,Z,W$ について

$$
\begin{aligned}
\operatorname{Rm}(X,Y,Z,W)
={}&\operatorname{Ric}(X,W)g(Y,Z)\\
&+\operatorname{Ric}(Y,Z)g(X,W)\\
&-\operatorname{Ric}(X,Z)g(Y,W)\\
&-\operatorname{Ric}(Y,W)g(X,Z)\\
&-\frac S2\bigl(g(X,W)g(Y,Z)-g(X,Z)g(Y,W)\bigr).
\end{aligned}
$$

> 特に Ricci 曲率と計量から Riemann 曲率テンソルが一意に定まる。
<!-- formal-statement-end -->

### 証明の見取り図

前節の $C$ の6個の成分だけを調べれば十分です。右辺も二組について反対称で、二組を交換しても変わらないため、同じ6成分を比較できます。

<!-- proof-start -->
### 証明

右辺を $F(X,Y,Z,W)$ と置きます。[Ricci 曲率の対称性](../../GEO/GEO16/index.md#prop-geo16-ricci-symmetric)と計量の対称性から、$X,Y$ を交換すると正の二項と負の二項が対応して入れ替わり、最後の括弧の符号も反転します。$Z,W$ の交換でも正負が入れ替わります。二組を交換すると、最初の二項は互いに、負の二項も互いに入れ替わり、最後の括弧は不変です。各項は四つの変数について多重線形です。

従って $F$ は曲率テンソルと同じく $P_1,P_2,P_3$ に対応する対称行列の6成分で決まります。$i\ne j$ のとき、$g(e_i,e_j)=0$、$g(e_i,e_i)=1$ を右辺へ代入すると

$$
F(e_i,e_j,e_j,e_i)=\rho_{ii}+\rho_{jj}-S/2.
$$

第三の添字を $k$ とすると $S=\rho_{ii}+\rho_{jj}+\rho_{kk}$ なので、これは $S/2-\rho_{kk}$ です。従って3個の対角成分は前節の $C$ と一致します。

非対角成分は各組の向きを保って代入します。

$$
\begin{aligned}
F(e_2,e_3,e_1,e_3)&=-\rho_{21},\\
F(e_2,e_3,e_2,e_1)&=-\rho_{31},\\
F(e_3,e_1,e_2,e_1)&=-\rho_{32}.
\end{aligned}
$$

第一式では $-\operatorname{Ric}(e_2,e_1)g(e_3,e_3)$ のみが残り、第二式では $-\operatorname{Ric}(e_3,e_1)g(e_2,e_2)$、第三式では $-\operatorname{Ric}(e_3,e_2)g(e_1,e_1)$ のみが残ります。Ricci の対称性からこれらはそれぞれ $-\rho_{12},-\rho_{13},-\rho_{23}$ です。

以上で $F$ と $\operatorname{Rm}$ の6成分が一致しました。[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)と $F$ の同じ対称性から、同一添字の組は0、向きを反転した組は符号が反転、組の順序を交換しても値は同じです。従って81個すべての基底成分が一致し、多重線形性で任意の四つのベクトルに拡張できます。
<!-- proof-end -->

正規直交な二つのベクトル $u,v$ に対して、[3次元の曲率復元公式](#thm-rcg1-three-dimensional-curvature)に $X=W=u$、$Y=Z=v$ を代入すると

$$
K(\operatorname{span}\{u,v\})=\operatorname{Ric}(u,u)+\operatorname{Ric}(v,v)-S/2.
$$

この平面に垂直な単位ベクトル $n$ を加えると正規直交基底になります。従って $S=\operatorname{Ric}(u,u)+\operatorname{Ric}(v,v)+\operatorname{Ric}(n,n)$ であり、

$$
K(\operatorname{span}\{u,v\})=S/2-\operatorname{Ric}(n,n).
$$

法方向の符号を変えても二次形式の値は変わりません。これで特定の基底を選ぶ必要なく断面曲率を読めます。例えば $\operatorname{Ric}=\lambda g$ なら $S=3\lambda$、すべての平面の曲率は $\lambda/2$ です。ここで $\lambda$ が点に依存しないかどうかは別の問題です。

<a id="ref-rcg1-product-curvature"></a>

## 4. 球面と直線の積：正のスカラー曲率でも平坦な平面がある

半径 $a>0$ の標準球面 $S^2(a)$ と Euclid 直線 $\mathbb R$ を組み合わせます。直積の座標は球面の二つの局所座標と直線の座標を並べたものです。各接ベクトルを $(X,s)$ と書き、二つの接ベクトルの内積を、球面側の内積と直線側の内積の和として

$$
g((X,s),(Y,t))=g_{S^2(a)}(X,Y)+st
$$

と定めます。この計量は両因子の計量が滑らかなので滑らかです。また非零の $(X,s)$ に対して $g((X,s),(X,s))$ は $g_{S^2(a)}(X,X)+s^2>0$ なので正定値です。直線方向を含む平面の曲率がなぜ0になるかを、計量から確認します。

対称性・双線形性も両因子の内積から従うため、[Riemann 計量の定義](../../GEO/GEO12/index.md#def-geo12-riemannian-metric)の全条件を満たします。

一般に二つの Riemann 多様体の直積にこのような計量を入れ、第一因子の座標を $x^i$、第二因子の座標を $y^\alpha$ とします。合わせた座標を $z^A$ と書き、$\partial_A=\partial/\partial z^A$、$g_{AB}=g(\partial_A,\partial_B)$ と置きます。異なる因子の座標ベクトルは $(X,0)$ と $(0,V)$ なので内積は0です。従って計量行列 $G=(g_{AB})$ は

$$
G=\begin{pmatrix}G^{(1)}(x)&0\\0&G^{(2)}(y)\end{pmatrix}.
$$

[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel)により

$$
\Gamma^A_{BC}=\frac12\sum_D g^{AD}
(\partial_B g_{CD}+\partial_C g_{BD}-\partial_D g_{BC}).
$$

ここでは $A,B,C,D$ は両方の座標を走る添字で、$g^{AD}$ は逆行列の成分です。各因子の計量行列は正定値なので可逆であり、

$$
G^{-1}=\begin{pmatrix}(G^{(1)})^{-1}&0\\0&(G^{(2)})^{-1}\end{pmatrix}.
$$

接続係数の意味は

$$
\nabla_{\partial_B}\partial_C=\sum_A\Gamma^A_{BC}\partial_A
$$

です。偏微分は他の座標を固定した微分です。例えば第一因子の計量成分を第二因子の座標 $y^\alpha$ で微分すると

$$
\partial_\alpha g_{ij}=0.
$$

まず上の添字が第一因子、下の添字が異なる因子の場合を計算します。逆行列の混合成分は0なので、和は第一因子の添字 $k$ だけに限られます。

$$
\begin{aligned}
\Gamma^i_{j\alpha}
&=\frac12\sum_k g^{ik}
(\partial_j g_{\alpha k}+\partial_\alpha g_{jk}-\partial_k g_{j\alpha})\\
&=0.
\end{aligned}
$$

第一・第三項は混合計量成分が恒等的に0であり、第二項は別因子の座標微分なので0です。

上の添字が第二因子、下の添字がともに第一因子の場合も、第二因子の添字 $\beta$ についてだけ和を取ります。

$$
\Gamma^\alpha_{ij}
=\frac12\sum_\beta g^{\alpha\beta}
(\partial_i g_{j\beta}+\partial_j g_{i\beta}-\partial_\beta g_{ij})
=0.
$$

最初の二項は混合成分の微分、最後は別因子の座標微分です。下の二添字を交換しても Christoffel 係数公式の対称性から0です。第一因子と第二因子を交換しても同じ理由で0になります。全添字が同じ因子ならその因子の接続係数が残ります。

[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate)では、$R(\partial_B,\partial_C)\partial_D=\sum_A R^A{}_{DBC}\partial_A$ と書くと

$$
R^A{}_{DBC}=\partial_B\Gamma^A_{CD}-\partial_C\Gamma^A_{BD}
+\sum_E(\Gamma^E_{CD}\Gamma^A_{BE}-\Gamma^E_{BD}\Gamma^A_{CE}).
$$

ここで $E$ も両因子の添字を走ります。混合添字を含む微分項は、混合係数そのものが0か、別因子の座標微分なので0です。積の項は二つの接続係数が共通の縮約添字を持つため、両方が非零なら全添字が同じ因子に属します。従って混合曲率成分はすべて0で、同じ因子の成分はその因子の曲率成分です。任意の接ベクトルへの多重線形性により

$$
R((X,U),(Y,V))(Z,W)
=(R_1(X,Y)Z,\ R_2(U,V)W).
$$

ここで $R_1,R_2$ は各因子の曲率作用素です。

球面側の正規直交基底を $e_1,e_2$、直線方向の単位ベクトルを $e_3$ とします。球面の断面曲率は第1節で確認した $c=1/a^2$ です。直線方向は Euclid 計量で Christoffel 係数が0なので、曲率作用素も0です。上の積の計算から

$$
K_{12}=c,\qquad K_{23}=K_{31}=0.
$$

混合成分を含む Ricci の非対角成分は0であり、縮約の和から

$$
\rho=\begin{pmatrix}c&0&0\\0&c&0\\0&0&0\end{pmatrix},
\qquad S=2c.
$$

従って $S>0$ でも平坦な平面が存在します。単位法ベクトル $n=n_1e_1+n_2e_2+n_3e_3$ の平面では、[3次元の曲率復元公式](#thm-rcg1-three-dimensional-curvature)から

$$
K=c-c(n_1^2+n_2^2)=cn_3^2.
$$

法方向が直線方向なら球面の接平面で最大 $c$、法方向が球面側なら直線方向を含む平面で0です。

### 次元を変えると何が壊れるか

4次元の $S^2(1)\times S^2(1)$ では、いまの積の計算から $K_{12}=K_{34}=1$、残りの四つの座標平面の曲率は0です。各方向に一つだけ曲率1の平面があり、非対角成分は0なので $\operatorname{Ric}=g$、$S=4$ です。

一方、半径 $\sqrt{3}$ の4次元球面では全平面の曲率が $1/3$ であり、[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions)から $\operatorname{Ric}=3(1/3)g=g$、$S=4$ です。各接空間を正規直交基底で同じ $\mathbb R^4$ に移しても、例えば第一座標平面の曲率は1と $1/3$ で異なります。

つまり4次元では同じ計量・Ricci 曲率・スカラー曲率を与える異なる曲率テンソルが存在します。3次元の証明では任意の異なる二組の添字が一つの方向を共有しましたが、4次元では $(1,2)$ と $(3,4)$ のような互いに素な組も現れます。また6個の座標平面の対角値に対して縮約の対角条件は4個だけであり、縮約で失われる情報を復元できなくなります。

## 5. 成分の二乗和で曲率の大きさを測る

正規直交基底で、テンソルの大きさを成分の二乗和の平方根で測ります。

$$
|\operatorname{Rm}|^2=\sum_{i,j,k,\ell}\operatorname{Rm}(e_i,e_j,e_k,e_\ell)^2,\qquad
|\operatorname{Ric}|^2=\sum_{i,j}\rho_{ij}^2.
$$

これは基底に依存しません。別の正規直交基底を $e'_a=\sum_i O_{ai}e_i$ と書きます。直交行列 $O$ について $\delta_{ij}$ は $i=j$ なら1、それ以外なら0を表し、$\sum_a O_{ai}O_{aj}=\delta_{ij}$ です。例えば Ricci 曲率では双線形性から

$$
\begin{aligned}
\sum_{a,b}\operatorname{Ric}(e'_a,e'_b)^2
&=\sum_{i,j,k,\ell}\rho_{ij}\rho_{k\ell}
\left(\sum_a O_{ai}O_{ak}\right)
\left(\sum_b O_{bj}O_{b\ell}\right)\\
&=\sum_{i,j}\rho_{ij}^2.
\end{aligned}
$$

4階テンソルでも各引数を同様に基底展開し、4組の直交行列の積を縮約すると元の二乗和に戻ります。

縮約した量だけで元のテンソルの大きさを見積もれることを、次の恒等式で確かめます。

<a id="prop-rcg1-curvature-norm"></a>

<!-- formal-statement-start -->
> **命題（3次元の曲率ノルム恒等式）**
> 3次元 Riemann 多様体 $(M,g)$ の各点において、GEO16 の曲率規約を採用する。$\operatorname{Rm}$ は曲率テンソル、$\operatorname{Ric}$ はその Ricci 曲率、$S$ はスカラー曲率とする。ノルムは正規直交基底に関する全成分の二乗和の平方根で取る。このとき

$$
|\operatorname{Rm}|^2=4|\operatorname{Ric}|^2-S^2.
$$

> 特に $|\operatorname{Rm}|\le2|\operatorname{Ric}|$ である。
<!-- formal-statement-end -->

行列 $C$ を介して計算すると、4階テンソルの全成分を一つずつ二乗する必要はありません。

<!-- proof-start -->
### 証明

[第2節の行列表示](#ref-rcg1-curvature-matrix)を用います。3次元では $C$ の各成分が最初の組の向き2通り、最後の組の向き2通りに現れ、符号を除いて同じ値です。同じ添字を含む組は0なので

$$
\begin{aligned}
|\operatorname{Rm}|^2
&=4\sum_{a,b} C_{ab}^2\\
&=4\sum_{a,b}(S\delta_{ab}/2-\rho_{ab})^2\\
&=4(3S^2/4-S\sum_a\rho_{aa}+|\operatorname{Ric}|^2)\\
&=4|\operatorname{Ric}|^2-S^2.
\end{aligned}
$$

$S^2\ge0$ でありノルムは非負なので、平方根を取れば $|\operatorname{Rm}|\le2|\operatorname{Ric}|$ です。
<!-- proof-end -->

例えば第4節の球面と直線の積では、$c=1/a^2$ とすると $|\operatorname{Ric}|^2=2c^2$、$S^2=4c^2$ なので $|\operatorname{Rm}|^2=4c^2$ です。球面側の一つの平面に対応する4個の成分だけが非零で、それぞれの絶対値が $c$ であることからも一致します。

逆向きも縮約に対する [Cauchy--Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)から

$$
\begin{aligned}
|\operatorname{Ric}|^2
&=\sum_{j,k}\left(\sum_i\operatorname{Rm}(e_i,e_j,e_k,e_i)\right)^2\\
&\le3\sum_{i,j,k}\operatorname{Rm}(e_i,e_j,e_k,e_i)^2\\
&\le3|\operatorname{Rm}|^2.
\end{aligned}
$$

3次元のこの双方向の制御は、曲率の有界性を用いて空間の族を比較するときの出発点になります。

## 6. 演習

<a id="ex-rcg1-a01"></a>
### RCG1-A01 球面の符号を確かめる

- Level: A

半径2の3次元標準球面で、直交単位ベクトル $u,v$ に対して $R(u,v)v$、$\operatorname{Rm}(u,v,u,v)$、$K$、$\operatorname{Ric}$、$S$ を求めよ。

<!-- solution-start -->
[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor)に $c=1/4$ を代入する。直交する単位ベクトルなので

$$
g(u,v)=0,\qquad g(u,u)=g(v,v)=1.
$$

したがって

$$
R(u,v)v=\frac14u,\qquad R(u,v)u=-\frac14v.
$$

内積を取ると

$$
\operatorname{Rm}(u,v,u,v)=-\frac14.
$$

[断面曲率](../../GEO/GEO16/index.md#def-geo16-sectional-curvature)の分子は最後の二引数が逆順である。分母は1なので

$$
K=\operatorname{Rm}(u,v,v,u)=\frac14.
$$

任意の方向に直交する二方向があり、[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions)から

$$
\operatorname{Ric}=2\cdot\frac14 g=\frac12g,\qquad S=\frac32.
$$
<!-- solution-end -->

<a id="ex-rcg1-a02"></a>
### RCG1-A02 三平面から縮約する

- Level: A

3次元接空間の正規直交基底で $(K_{12},K_{23},K_{31})=(2,-1,4)$ とする。Ricci の対角成分と $S$ を求め、逆にそれらから三つの $K$ を復元せよ。

<!-- solution-start -->
[Ricci 曲率・スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)の縮約で、各対角成分はその方向を含む二平面の和になる。

$$
\rho_{11}=2+4=6,\quad \rho_{22}=2-1=1,\quad \rho_{33}=4-1=3.
$$

従って $S=10$ である。[3次元の曲率復元公式](#thm-rcg1-three-dimensional-curvature)を座標平面に適用すると、$K_{12}=5-3=2$、$K_{23}=5-6=-1$、$K_{31}=5-1=4$。非対角の Ricci 成分は与えられた三平面の値だけからは決まらないことにも注意する。
<!-- solution-end -->

<a id="ex-rcg1-a03"></a>
### RCG1-A03 混合成分を読む

- Level: A

正規直交基底で $\rho_{12}=-2$、$\rho_{13}=3$、$\rho_{23}=1$ とする。$\operatorname{Rm}(e_3,e_1,e_2,e_3)$ と $\operatorname{Rm}(e_2,e_3,e_2,e_1)$ を求めよ。

<!-- solution-start -->
[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)と[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)から、$\rho_{12}$ の縮約では $i=1,2$ の項が0になる。従って

$$
\rho_{12}=\operatorname{Rm}(e_3,e_1,e_2,e_3)=-2.
$$

第二の成分は

$$
\begin{aligned}
\operatorname{Rm}(e_2,e_3,e_2,e_1)
&=\operatorname{Rm}(e_2,e_1,e_2,e_3)\\
&=-\operatorname{Rm}(e_2,e_1,e_3,e_2)=-\rho_{13}=-3.
\end{aligned}
$$

最初の変形は[曲率テンソルの対称性](../../GEO/GEO16/index.md#thm-geo16-curvature-symmetries)の対交換、次は最後の二変数の反対称性である。
<!-- solution-end -->

<a id="ex-rcg1-a04"></a>
### RCG1-A04 球面と直線の積

- Level: A

$S^2(2)\times\mathbb R$ に第4節の計量を入れる。直線方向の単位ベクトルを $e_3$、球面側の正規直交基底を $e_1,e_2$ とする。$S$ と三つの座標平面の断面曲率を求めよ。また法ベクトルが $(e_1+e_3)/\sqrt2$ の平面の断面曲率を求めよ。

<!-- solution-start -->
球面の曲率は $c=1/4$。[積計量の曲率計算](#ref-rcg1-product-curvature)により

$$
K_{12}=1/4,\quad K_{23}=K_{31}=0,\quad S=2(1/4)=1/2.
$$

Ricci の行列は $\rho=\operatorname{diag}(1/4,1/4,0)$ である。法ベクトル $n=(e_1+e_3)/\sqrt2$ は単位ベクトルなので、[行列による Ricci 曲率の計算](#ref-rcg1-curvature-matrix)から

$$
\operatorname{Ric}(n,n)=\tfrac12(1/4+0)=1/8.
$$

[3次元の曲率復元公式](#thm-rcg1-three-dimensional-curvature)から

$$
K=S/2-\operatorname{Ric}(n,n)=1/4-1/8=1/8.
$$
<!-- solution-end -->

<a id="ex-rcg1-b01"></a>
### RCG1-B01 傾いた平面と混合成分

- Level: B

3次元接空間の正規直交基底で Ricci 曲率の行列が

$$
\rho=\begin{pmatrix}3&1&0\\1&3&0\\0&0&2\end{pmatrix}
$$

であるとする。$u=e_3$、$v=(e_1-e_2)/\sqrt2$ の張る平面の断面曲率を、法方向による公式と行列 $C$ の双方から求めよ。

<!-- solution-start -->
$S=3+3+2=8$。単位法ベクトルとして $n=(e_1+e_2)/\sqrt2$ が取れる。直交性は $g(n,u)=0$、$g(n,v)=(1-1)/2=0$ から確認できる。

$$
\operatorname{Ric}(n,n)=(3+1+1+3)/2=4.
$$

[3次元の曲率復元公式](#thm-rcg1-three-dimensional-curvature)より $K=4-4=0$。

行列表示では

$$
C=4I-\rho=\begin{pmatrix}1&-1&0\\-1&1&0\\0&0&2\end{pmatrix}.
$$

[第2節の行列表示](#ref-rcg1-curvature-matrix)の $w$ に $u=(0,0,1)$、$v=(1,-1,0)/\sqrt2$ を入れると $w=(1,1,0)/\sqrt2$。従って $w^{\mathsf T}w=1$、$Cw=0$ となり $K=w^{\mathsf T}Cw=0$。対角値だけならこの平面の曲率を1と誤認してしまう。
<!-- solution-end -->

<a id="ex-rcg1-b02"></a>
### RCG1-B02 公式を縮約して検算する

- Level: B

[3次元の曲率復元公式](#thm-rcg1-three-dimensional-curvature)の右辺を $F$ とする。正規直交基底を用いて $\sum_iF(e_i,Y,Z,e_i)=\operatorname{Ric}(Y,Z)$ を直接確かめよ。

<!-- solution-start -->
$Y,Z$ を固定し、添字 $i$ だけを $1,2,3$ と動かす。第一項の和は $\sum_i\rho_{ii}g(Y,Z)=Sg(Y,Z)$、第二項は $3\operatorname{Ric}(Y,Z)$ である。第三項は $-\sum_i\operatorname{Ric}(e_i,Z)g(Y,e_i)=-\operatorname{Ric}(Y,Z)$。これは $Y=\sum_i g(Y,e_i)e_i$ と双線形性から従う。第四項も $Z=\sum_i g(Z,e_i)e_i$ を代入して $-\operatorname{Ric}(Y,Z)$。最後の括弧の和は

$$
\sum_i(g(e_i,e_i)g(Y,Z)-g(e_i,Z)g(Y,e_i))=2g(Y,Z).
$$

従って全体は

$$
Sg(Y,Z)+(3-1-1)\operatorname{Ric}(Y,Z)-Sg(Y,Z)
=\operatorname{Ric}(Y,Z).
$$

元の縮約が戻り、係数 $S/2$ と符号が整合する。
<!-- solution-end -->

<a id="ex-rcg1-b03"></a>
### RCG1-B03 正の Ricci 曲率と負の断面曲率

- Level: B

ある3次元接空間の正規直交基底で Ricci 曲率の行列が $\operatorname{diag}(1,1,4)$ であるとする。任意の方向で Ricci 曲率が正であることを確認し、負の断面曲率の平面を求めよ。また、単位法ベクトルで表示した断面曲率の取り得る範囲を求めよ。

<!-- solution-start -->
非零ベクトル $x$ の成分を $x_i$ とすると [行列による Ricci 曲率の計算](#ref-rcg1-curvature-matrix)から

$$
\operatorname{Ric}(x,x)=x_1^2+x_2^2+4x_3^2>0.
$$

少なくとも一つの成分が非零で、係数がすべて正なので不等号は厳密である。$S=6$ なので [3次元の曲率復元公式](#thm-rcg1-three-dimensional-curvature)から $K_{12}=3-4=-1$、$K_{23}=K_{31}=3-1=2$。

任意の単位法ベクトル $n$ について $n_1^2+n_2^2=1-n_3^2$ を使うと

$$
K=3-(n_1^2+n_2^2+4n_3^2)=2-3n_3^2.
$$

$0\le n_3^2\le1$ なので $-1\le K\le2$。任意の $q\in[0,1]$ に対し $n=\sqrt{1-q}e_1+\sqrt q e_3$ を取れば $n_3^2=q$ となるので範囲内のすべての値が実現する。これは一点での代数的な条件の比較であり、特定の完備多様体の存在を主張しているわけではない。
<!-- solution-end -->

<a id="ex-rcg1-b04"></a>
### RCG1-B04 曲率の二乗和

- Level: B

正規直交基底における Ricci 成分が $\operatorname{diag}(2,3,5)$ であるとき、[3次元の曲率ノルム恒等式](#prop-rcg1-curvature-norm)を使って $|\operatorname{Rm}|^2$ を求め、さらに $C$ の成分からも直接確認せよ。

<!-- solution-start -->
$S=10$、$|\operatorname{Ric}|^2=2^2+3^2+5^2=38$。[3次元の曲率ノルム恒等式](#prop-rcg1-curvature-norm)では $|\operatorname{Rm}|^2=4\cdot38-100=52$。

一方、[第2節の行列表示](#ref-rcg1-curvature-matrix)の $C=(S/2)I-\rho$ は $\operatorname{diag}(3,2,0)$ となる。各非零成分は $\operatorname{Rm}$ の四成分に符号を除いて現れるので $|\operatorname{Rm}|^2=4(3^2+2^2)=52$。両計算が一致する。
<!-- solution-end -->

<a id="ex-rcg1-c01"></a>
### RCG1-C01 縮約の情報量と次元の違い

- Level: C

1. 3次元接空間で $\operatorname{Ric}=0$ なら $\operatorname{Rm}=0$ を示せ。
2. $a,b>0$ とし、$S^2(a)\times S^2(b)$ の積計量で $\operatorname{Ric}$、$S$ を求めよ。
3. この積と4次元標準球面が、各接空間を正規直交基底で同一視したとき同じ Ricci 曲率を持つための条件を求めよ。その条件下でも Riemann 曲率テンソルが異なることを示せ。

<!-- solution-start -->
(1) $\operatorname{Ric}=0$ ならその縮約 $S=0$ である。[3次元の曲率復元公式](#thm-rcg1-three-dimensional-curvature)の右辺の五項がすべて0となるので任意の四つのベクトルに対して $\operatorname{Rm}=0$。

(2) $e_1,e_2$ を第一球面、$e_3,e_4$ を第二球面の直交単位基底とする。[積計量の曲率計算](#ref-rcg1-product-curvature)により

$$
K_{12}=a^{-2},\quad K_{34}=b^{-2},
\qquad K_{13}=K_{14}=K_{23}=K_{24}=0.
$$

混合因子を含む曲率成分は0であり、各球面の Ricci は[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions)から計量の定数倍である。従って非対角成分も0で、

$$
\rho=\operatorname{diag}(a^{-2},a^{-2},b^{-2},b^{-2}),\quad
S=2a^{-2}+2b^{-2}.
$$

(3) 半径 $r>0$ の4次元球面は [定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions)から $\operatorname{Ric}=3r^{-2}g$。積の計量と正規直交基底で比較するので

$$
a^{-2}=b^{-2}=3r^{-2}
$$

が必要十分である。半径は正なので $a=b$、$r=\sqrt3 a$。このとき両者の $S$ は $4/a^2$ で一致する。しかし積の $e_1,e_3$ 平面は曲率0、4次元球面のすべての平面は曲率 $1/(3a^2)>0$ である。断面曲率が異なるため、曲率テンソルも異なる。従って3次元の復元公式を4次元へ適用してはいけない。
<!-- solution-end -->

## 7. まとめと次講

断面曲率は二次元平面の値、Ricci 曲率は方向ごとの和、スカラー曲率はその総和です。3次元では曲率の対称性を利用して縮約から全情報を取り戻せます。4次元では同じ縮約を持つ異なる曲率が存在します。次講では、距離関数が滑らかでない場所を調べ、曲率によって距離の二階微分を比較する準備をします。
