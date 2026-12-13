# AQG14 特性初期値問題の局所存在

[AQG12の面積制約](../AQG12/index.md#thm-aqg12-radius-integral)と[AQG13の光的接続制約](../AQG13/index.md#thm-aqg13-connection-ivp)を解くと、二枚の光的面に沿った量が決まります。しかし、二枚の面の間の時空計量が実際に存在するかは別問題です。本講ではまずスカラー波動の模型で面から内部を構成し、次に真空Einstein方程式についてRendallの局所存在定理が何を保証するかを学びます。

## 1. なぜ二枚の面が必要か

光速を $1$ とした二次元Minkowski時空の計量を $-dt^2+dx^2$ とします。$\partial_t=\partial/\partial t$ は $x$ を固定した偏微分、$\partial_x$ は $t$ を固定した偏微分です。新座標でも同じ規則を使います。光的座標を

$$
u=(t-x)/\sqrt2,\qquad v=(t+x)/\sqrt2
$$

と取ると $t=(v+u)/\sqrt2$、$x=(v-u)/\sqrt2$ です。従って計量は $-2du\,dv$（対称成分 $g_{uv}=g_{vu}=-1$）です。連鎖律から

$$
\partial_t=(\partial_u+\partial_v)/\sqrt2,\qquad
\partial_x=(-\partial_u+\partial_v)/\sqrt2.
$$

二階微分を展開すれば、混合偏微分が交換する滑らかな関数に対して

$$
\Box=-\partial_t^2+\partial_x^2=-2\partial_u\partial_v.
$$

[二階主シンボル](../../../解析系/HPDE/HPDE5/index.md#def-hpde5-principal-symbol)は、最高階の偏微分を共変ベクトル $\xi=\xi_u du+\xi_v dv$ の対応成分で置き換えたものです。従って

$$
\sigma_2(\Box)(\xi)=-2\xi_u\xi_v.
$$

HPDE5の通常の波動作用素 $-\Box$ とは全体の符号が逆ですが、零点は同じです。[特性共変ベクトルと特性超曲面](../../../解析系/HPDE/HPDE5/index.md#def-hpde5-characteristic)によれば、面の非零な法共変ベクトルを主シンボルに代入した値が零になる面が、スカラー作用素の場合の特性面です。

面 $u=0$ の法は $du$、面 $v=0$ の法は $dv$ です。それぞれ成分 $(1,0),(0,1)$ を代入すると

$$
\sigma_2(\Box)(du)=\sigma_2(\Box)(dv)=0.
$$

従って両者とも特性面です。空間的初期面での[非特性性](../../../解析系/HPDE/HPDE6/index.md#prop-hpde6-noncharacteristic)と異なり、例えば $u=0$ では方程式を $\partial_u^2$ について解くことができません。

$\partial_u\partial_v w=0$ の解には $w(u,v)=a(u)+b(v)$ があり、$u=0$ 上の値だけでは $a(u)-a(0)$ が分かりません。横断するもう一枚の面にも値を与えればこの自由度を固定できます。二つの特性面に値を指定して内部の解を求める問題を、ここではGoursat問題として扱います。

<a id="def-aqg14-goursat"></a>

<!-- formal-statement-start -->
> **定義（長方形上のGoursat問題）**
> $U,V>0$、$Q=[0,U]\times[0,V]$ とする。$a,f$ は $Q$ 上の滑らかな実関数、$p,q$ はそれぞれ $[0,U],[0,V]$ 上の滑らかな実関数とする。二辺の共通点で $p(0)=q(0)=c$ を課し、$Q$ 上で

$$
\partial_u\partial_v w=a w+f,
$$

$$
w(u,0)=p(u),\qquad w(0,v)=q(v)
$$

> を満たす滑らかな実関数 $w$ を求める問題を長方形上のGoursat問題とする。閉領域での微分は内部から境界へ連続に延びるものとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg14-goursat -->
### 直接例：二辺と源の確認

例えば $a=0,f=2,p(u)=1+u,q(v)=1-v$ とし、候補を

$$
w(u,v)=1+u-v+2uv
$$

とします。

**定義の確認**：任意の正の辺長で係数、源、辺データと候補解は多項式なので滑らかです。交差点の指定値はともに $1$ です。候補解を各辺に制限すると

$$
w(u,0)=1+u=p(u),\qquad w(0,v)=1-v=q(v)
$$

です。さらに

$$
\partial_v w=-1+2u,\qquad \partial_u\partial_v w=2=aw+f.
$$

従って指定した問題の全条件を満たします。
<!-- definition-example-end -->

$p(0)\ne q(0)$ なら一つの点に二つの値を要求するため連続解さえありません。

## 2. 混合微分を二回積分する

内部の点 $(u,v)$ を求めるには、その点と二辺で囲まれた長方形を使います。混合微分を一方向ずつ積分すると

$$
\int_0^v\int_0^u \partial_s\partial_t w(s,t)\,ds\,dt
=\int_0^v(\partial_t w(u,t)-\partial_t w(0,t))\,dt
$$

となり、さらに積分すると $w(u,v)-w(u,0)-w(0,v)+w(0,0)$ です。そこで方程式を積分方程式に変えます。未知関数を右辺にも含むため、繰り返し積分して収束を示すのが自然です。以下では偏微分を

$$
w_u=\partial_u w,\qquad w_v=\partial_v w,\qquad
w_{uv}=\partial_v\partial_u w=\partial_u\partial_v w
$$

と略記し、滑らかさにより混合偏微分の順序を交換します。積分変数 $s,t$ はそれぞれ $u,v$ に対応し、ここでの $t$ はMinkowski時刻ではありません。

$p'(u)=dp/du$、$q'(v)=dq/dv$ は一変数の通常の微分です。

<a id="thm-aqg14-goursat"></a>

<!-- formal-statement-start -->
> **定理（線形Goursat問題の存在一意性）**
> $U,V>0$、$Q=[0,U]\times[0,V]$ とする。$a,f$ は $Q$ 上で滑らか、$p,q$ はそれぞれの辺上で滑らかで $p(0)=q(0)=c$ とする。このとき

$$
w_{uv}=a w+f,\qquad w(u,0)=p(u),\qquad w(0,v)=q(v)
$$

> を満たす滑らかな解はただ一つ存在する。連続関数に作用する積分演算 $K$ と既知関数 $b$ を

$$
(Kz)(u,v)=\int_0^u\int_0^v a(s,t)z(s,t)\,dt\,ds,
$$

$$
b(u,v)=p(u)+q(v)-c+\int_0^u\int_0^v f(s,t)\,dt\,ds
$$

> とすると、その解は一様収束する級数

$$
w=\sum_{n=0}^{\infty}K^n b
$$

> で与えられる。ただし $K^0$ は恒等作用素である。
<!-- formal-statement-end -->

見取り図：積分を反復するたびに二方向で一つずつ階乗が現れます。これが有限長方形上で級数を収束させます。級数の微分を直接交換する代わりに、積分方程式を満たすことを示してから微分します。

<!-- proof-start -->
### 証明

$M=\max_Q |a|$ とし、連続関数 $z$ の一様ノルムを $\|z\|_\infty=\max_Q|z|$ とします。すべての整数 $n\ge0$ について

$$
|(K^n z)(u,v)|\le\|z\|_\infty\frac{M^n u^n v^n}{(n!)^2}
$$

を帰納的に示します。$n=0$ ではノルムの定義です。$n$ の評価から

$$
|K^{n+1}z|\le
\frac{\|z\|_\infty M^{n+1}}{(n!)^2}
\int_0^u s^n ds\int_0^v t^n dt
$$

を得ます。二つの積分は $u^{n+1}/(n+1)$ と $v^{n+1}/(n+1)$ なので $n+1$ の評価が従います。

$A=MUV$ と置くと $A>0$ の場合の数級数 $\sum A^n/(n!)^2$ の隣接項比は $A/(n+1)^2$ で零へ向かい、$A=0$ では初項以外が零です。従って $\sum K^n b$ は一様絶対収束し、和 $w$ は連続です。さらに

$$
\|Kz\|_\infty\le MUV\|z\|_\infty
$$

なので、有限和 $w_N=\sum_{n=0}^N K^n b$ に対する $b+Kw_N=w_{N+1}$ の極限を取って $w=b+Kw$ を得ます。

積分方程式を二辺で評価すると二重積分が零になり、指定値を回復します。被積分関数を $F=aw+f$ とおきます。内部点で $u$ を $h$ だけ動かしたとき、二重積分の差を $h$ で割った値は

$$
\int_0^v \frac{1}{h}\int_u^{u+h}F(s,t)\,ds\,dt
$$

です。$F$ はコンパクトな長方形上で連続なので一様連続です。内側の平均値は $h\to0$ で $F(u,t)$ に $t$ について一様に近づきます。従って外側の積分の極限も取れます。反対の方向も同じ差商で計算して

$$
w_u=p'(u)+\int_0^v (aw+f)(u,t)\,dt,
$$

$$
w_v=q'(v)+\int_0^u (aw+f)(s,v)\,ds
$$

を得ます。右辺が連続なので $w$ は一階微分可能です。さらに $aw+f$ も一階微分可能になり、例えば

$$
w_{uu}=p''(u)+\int_0^v (a_u w+a w_u+f_u)(u,t)\,dt.
$$

$v$ 方向についても

$$
w_{vv}=q''(v)+\int_0^u(a_v w+a w_v+f_v)(s,v)\,ds
$$

です。混合微分は最初の式を $v$ で微分すれば $w_{uv}=aw+f$ です。

一般に $w$ が $k$ 階連続微分可能なら、被積分関数 $aw+f$ も $k$ 階連続微分可能です。上の一階微分の積分式をさらに $k$ 回微分すると、各微分は連続な関数の有限区間積分またはその端点値になり、境界まで連続です。帰納的に滑らかさが従います。

二解の差 $d$ は零の境界値・零の源を持つので積分式から $d=Kd$、反復して $d=K^n d$ です。先の評価で

$$
\|d\|_\infty\le \|d\|_\infty\frac{A^n}{(n!)^2}\longrightarrow0.
$$

従って $d=0$ で一意です。
<!-- proof-end -->

定係数 $a=\lambda$、$f=0$、$p=q=1$ なら $b=1$ です。$K1=\lambda uv$、$K^2 1=\lambda^2 u^2v^2/4$ となり、

$$
w(u,v)=\sum_{n=0}^{\infty}\frac{(\lambda uv)^n}{(n!)^2}.
$$

$\lambda$ は実数で符号を問いません。例えば質量 $m$ の平坦なKlein–Gordon方程式 $(-\Box+m^2)w=0$ では $a=-m^2/2$ です。これは一つのスカラー方程式の解であり、計量も未知のEinstein方程式とは異なります。

## 3. 面上の横断微分を回復する

空間的なCauchy面なら値と法線微分を初期値として与えます。光的面では横断微分が輸送されるため、値とは独立に任意指定できません。$u=0$ を例に、面から出る微分を

$$
z_j(v)=\partial_u^j w(0,v),\qquad j=0,1,2,\ldots
$$

と書きます。辺データから $z_0=q$ です。交差点では辺 $v=0$ の式 $w(u,0)=p(u)$ を $u$ について $j$ 回微分し、

$$
z_j(0)=p^{(j)}(0)
$$

を得ます。$p^{(j)}$ は $u$ に関する $j$ 階の通常の微分です。一方、$z_j'(v)=dz_j/dv$ は $u=0$ を固定した面に沿う微分です。

<a id="prop-aqg14-jet"></a>

<!-- formal-statement-start -->
> **命題（Goursatデータからの横断微分の回復）**
> 滑らかな係数 $a,f$、整合する滑らかな辺データ $p,q$ に対する[線形Goursat問題の存在一意性](#thm-aqg14-goursat)の解を $w$ とする。各整数 $j\ge1$ に対して $z_j(v)=\partial_u^j w(0,v)$ は

$$
z_j'(v)=
\sum_{i=0}^{j-1}\binom{j-1}{i}(\partial_u^i a)(0,v)z_{j-1-i}(v)
+(\partial_u^{j-1}f)(0,v)
$$

> および $z_j(0)=p^{(j)}(0)$ で逐次決まる。$v=0$ 上の横断微分も $u,v$ を交換して決まる。
<!-- formal-statement-end -->

見取り図：方程式を横断方向へ一回ずつ微分し、面上に制限します。求めたい次数より一つ低い次数までの微分が右辺に現れるため、交差点の初期値から順に積分できます。

<!-- proof-start -->
### 証明

方程式 $w_{uv}=aw+f$ に $\partial_u^{j-1}$ を作用させます。滑らかさから偏微分を交換でき、左辺は $\partial_v\partial_u^j w$ です。

右辺の積を繰り返し微分すると

$$
\partial_u^m(aw)
=\sum_{i=0}^m \binom mi (\partial_u^i a)(\partial_u^{m-i}w)
$$

となります。実際、零階では積そのものです。各項を一度微分すると、係数の微分と未知関数の微分の二項に分かれます。添字をそろえれば次の次数の係数は $\binom{m}{i-1}+\binom mi=\binom{m+1}{i}$ となります。両端では係数は一です。これで帰納的に式が成立します。

$m=j-1$ として $u=0$ に制限すると命題の輸送式が得られます。最大の未知微分の次数は $j-1$ なので、$z_0=q$ から順に右辺が決まります。

右辺を交差点から $v$ まで積分し、既知の初期値 $p^{(j)}(0)$ を加えれば唯一の $z_j$ になります。反対側でも方向を交換し、初期値 $q^{(j)}(0)$ から同じ手順で積分できます。
<!-- proof-end -->

例えば $a=2,f=0,p(u)=1+3u,q(v)=1+v$ とします。[横断微分の回復](#prop-aqg14-jet)で $z_1'=2(1+v)$、$z_1(0)=3$ となるので、

$$
z_1(v)=3+\int_0^v 2(1+t)\,dt=3+2v+v^2.
$$

さらに $z_2'=2z_1$、$z_2(0)=0$ なので

$$
z_2=6v+2v^2+2v^3/3.
$$

面に沿う微分だけでなく、面を出る微分の値まで回復されます。これは非線形方程式の特性データから高階微分を組み立てるときの線形模型です。

## 4. Einstein方程式の局所存在

以下は四次元で宇宙定数 $\Lambda=0$ の真空方程式 $\operatorname{Ric}(g)=0$ を扱います。$\operatorname{Ric}(g)$ は[GR6のLorentz時空のRicci曲率](../../GR/GR6/index.md#def-gr6-ricci-scalar)です。二枚の滑らかな光的初期面 $H_+,H_-$ が空間的二球面 $S$ で横断する状況です。横断とは二枚の法共変ベクトルが独立であることです。[二重光的座標](../AQG11/index.md#def-aqg11-double-null)で局所的に $u=0$ と $v=0$ に対応します。

初期面上の幾何を指定するには、切断面計量の共形類（正の関数倍だけ異なる計量を同一視したもの）を両面で与え、$S$ で共通の正定値計量、二方向の膨張、[法線接続1形式](../AQG11/index.md#def-aqg11-normal-connection)を与えます。AQG13と同じ符号で $\omega(X)=-g(\nabla_X k,\ell)$ とし、$X$ は切断面に接するベクトル、$k,\ell$ は内積を $-1$ に規格化した未来向き光的法線とします。光線の媒介と角ラベル、光的法線の内積の規格化も選びます。[形状データと交差面整合](../AQG11/index.md#prop-aqg11-shape-data)に従って共通の切断面計量に合わせ、[面積制約](../AQG12/index.md#thm-aqg12-radius-integral)と[光的接続制約](../AQG13/index.md#thm-aqg13-connection-ivp)を積分します。[交差面の法線接続の整合条件](../AQG13/index.md#prop-aqg13-corner-matching)も課します。これらは幾何的制約を扱う手順です。局所存在定理を適用する際は、選んだ座標ゲージで要求される残りの制約・整合条件も満たす完全な特性初期データを用います。

ゲージとは同じ幾何を表す座標の自由度を固定する選択です。局所座標を $x^\mu$ とし、添字 $\alpha,\beta,\mu,\nu,\rho$ は $0,1,2,3$ を走り、反復する上下添字について和を取ります。$\partial_\alpha=\partial/\partial x^\alpha$、$g_{\alpha\beta}=g(\partial_\alpha,\partial_\beta)$、$g^{\alpha\beta}$ はその逆行列の成分です。[Lorentz計量のLevi-Civita接続](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)の座標式から接続係数は

$$
\Gamma^\rho_{\alpha\beta}=\frac12g^{\rho\nu}
(\partial_\alpha g_{\beta\nu}+\partial_\beta g_{\alpha\nu}-\partial_\nu g_{\alpha\beta})
$$

です。スカラー関数 $F$ に作用する波動作用素は

$$
\Box_g F=g^{\alpha\beta}
(\partial_\alpha\partial_\beta F-\Gamma^\rho_{\alpha\beta}\partial_\rho F).
$$

波動座標では $F=x^\mu$ に対してこれを零にします。$\partial_\rho x^\mu=\delta^\mu_\rho$（Kroneckerのデルタ）、$\partial_\alpha\partial_\beta x^\mu=0$ なので、$H^\mu=g^{\alpha\beta}\Gamma^\mu_{\alpha\beta}$ と置くと

$$
\Box_g x^\mu=-g^{\alpha\beta}\Gamma^\mu_{\alpha\beta}=-H^\mu.
$$

従って波動座標条件は $H^\mu=0$ です。$H_\nu=g_{\nu\mu}H^\mu$ と置きます。[GR6の座標曲率公式](../../GR/GR6/index.md#prop-gr6-coordinate-curvature)を[Ricciの定義](../../GR/GR6/index.md#def-gr6-ricci-scalar)で縮約すると、二階微分を含む部分は $\partial_\alpha\Gamma^\alpha_{\mu\nu}-\partial_\nu\Gamma^\alpha_{\mu\alpha}$ です。接続係数の積と逆計量を微分する項は計量の一階微分しか含みません。実際、$g^{-1}g=I$ を微分すれば $\partial_\alpha g^{-1}=-g^{-1}(\partial_\alpha g)g^{-1}$ です。接続係数の式を代入し、$g_{\mu\nu}=g_{\nu\mu}$ を用いると、

$$
H_\nu=g^{\alpha\beta}\partial_\alpha g_{\beta\nu}
-\frac12g^{\alpha\beta}\partial_\nu g_{\alpha\beta}
$$

です。また接続係数の縮約では二項が添字交換で相殺して $\Gamma^\alpha_{\mu\alpha}=\tfrac12 g^{\alpha\beta}\partial_\mu g_{\alpha\beta}$ となります。従って $\partial_\alpha\Gamma^\alpha_{\mu\nu}$ の三つの二階微分項から $\partial_\nu\Gamma^\alpha_{\mu\alpha}$ の二階微分項を引くと、Ricciテンソルの二階微分部分は

$$
\frac12 g^{\alpha\beta}
(\partial_\mu\partial_\alpha g_{\beta\nu}
+\partial_\nu\partial_\alpha g_{\beta\mu}
-\partial_\alpha\partial_\beta g_{\mu\nu}
-\partial_\mu\partial_\nu g_{\alpha\beta}).
$$

最初と二番目と最後の項は $(\partial_\mu H_\nu+\partial_\nu H_\mu)/2$ の二階微分部分に一致します。波動座標で $H=0$ ならこの組を取り除けるので、還元方程式の主部は

$$
-\frac12 g^{\alpha\beta}\partial_\alpha\partial_\beta g_{\mu\nu}
$$

となります。残りは計量・逆計量と一階微分から作る項です。従って計量自身が二階微分の係数にも現れる準線形波動系（最高階微分について線形だが係数は未知関数に依存する系）になります。既知の計量上の[線形局所Cauchy存在定理](../../../解析系/HPDE/HPDE11/index.md#thm-hpde11-local-cauchy)を一回適用するだけでは足りません。

<a id="thm-aqg14-rendall"></a>

<!-- formal-statement-start -->
> **定理（Rendallの特性初期値局所存在定理）**
> 四次元真空Einstein方程式について、空間的二球面 $S$ で横断する二枚の滑らかな光的初期面を考える。共形幾何と交差面の幾何を滑らかに指定し、適切なゲージで真空の特性制約および交差面の整合条件を満たす滑らかな特性初期データが与えられているとする。
>
> このとき $S$ の未来側の十分小さな近傍に、それらのデータを実現する滑らかなLorentz計量で $\operatorname{Ric}(g)=0$ を満たすものが存在する。解は局所的に幾何学的一意、すなわち初期データの同一視を保つ微分同相を除いて一意である。
<!-- formal-statement-end -->

この定理は外部入力です。原典は [A. D. Rendall (1990), Proc. R. Soc. Lond. A 427, 221–239](https://doi.org/10.1098/rspa.1990.0009) です。[Lukの論文](https://arxiv.org/abs/1107.0898) の第3節にも還元の説明があります。[2020年の再定式化](https://doi.org/10.1007/s10714-020-02747-2) の第4節は対称双曲系での還元の条件を述べています。

証明の構造は、特性面上の制約と輸送式で横断方向も含めた各階の偏微分の値を決め、両面に適合する滑らかな延長を作り、補助的な空間的Cauchy面上の問題に還元するというものです。そこで準線形双曲系の局所存在・一意性を使い、特性面に戻ってデータの一致を確認します。Einstein方程式ではさらにゲージ条件・制約の伝播を確認して還元系の解を元の方程式の解にします。本講の[横断微分の回復](#prop-aqg14-jet)は最初の段階の模型です。滑らかな延長の定理、準線形系の存在論と制約伝播の完全な証明は原典に委ねます。

直接例として平坦な四次元時空の球面 $r=R>0,t=0$ を考えます。$r=R+(v-u)/\sqrt2$、$t=(u+v)/\sqrt2$ とすれば

$$
g=-2du\,dv+r^2\gamma
$$

です。$\gamma$ は単位二球面の正定値計量です。角座標を $y^1,y^2$ とし、$r>0$ かつ球面の局所座標が有効な領域を考えます。座標基底 $(\partial_u,\partial_v,\partial_{y^1},\partial_{y^2})$ の内積を並べた計量行列と、その逆行列はブロック表示で

$$
G=\begin{pmatrix}0&-1&0\\-1&0&0\\0&0&r^2\gamma\end{pmatrix},
\qquad
G^{-1}=\begin{pmatrix}0&-1&0\\-1&0&0\\0&0&r^{-2}\gamma^{-1}\end{pmatrix}.
$$

ここでは $\gamma$ を角座標基底での二次元の成分行列にも用いています。左上の二次元ブロックは自分自身が逆行列であり、角ブロックは $r>0$ と正定値性から可逆です。積は恒等行列となり、左上の固有値は $-1,1$、角ブロックの固有値は正なのでLorentz符号です。[二重光的座標の定義](../AQG11/index.md#def-aqg11-double-null)に従い、余ベクトルの内積は逆行列の対応成分で計算すると

$$
g^{-1}(du,du)=g^{-1}(dv,dv)=0,\qquad
g(k,\ell)=-1,
$$

となります。さらに $g^{-1}(du,dv)=-1$、$\operatorname{grad}u=-\partial_v$、$\operatorname{grad}v=-\partial_u$ です。ここで $k=\partial_v,\ \ell=\partial_u$ はともに $t$ を増やす未来向きの光的法線で、$t,r$ における成分が一定なので平坦な時空の動径方向のアフィン媒介の測地線です。法共変ベクトルは独立で、角計量は正定値です。交差面の計量は $R^2\gamma$ です。

半径の方向微分は

$$
\partial_v r=1/\sqrt2,\qquad
\partial_u r=-1/\sqrt2
$$

です。[AQG10の面積半径密度の発展式](../AQG10/index.md#prop-aqg10-radius-equation)で膨張はそれぞれ半径の方向微分の二倍を半径で割ったものなので、

$$
\theta_k=\frac{\sqrt2}{r},\qquad
\theta_\ell=-\frac{\sqrt2}{r}
$$

を得ます。角計量を $q=r^2\gamma$ と書きます。[光的法線接続の輸送式](../AQG13/index.md#prop-aqg13-normal-transport)の仮定にある第二基本形式を、この座標で計算します。

$$
k(q)=2r\,k(r)\gamma,\qquad
\chi_k=\frac12 k(q)=\frac{k(r)}r q.
$$

角計量は二次元なので、跡と跡零部分は

$$
\theta_k=\frac{2k(r)}r,\qquad
\sigma_k=\chi_k-\frac{\theta_k}2 q=0
$$

です。$\ell$ 方向も $\chi_\ell=(\ell(r)/r)q$ となり、せん断は零です。

平坦なCartesian空間の位置ベクトルを $x$、球面の外向き単位法線を $n=x/r$ とします。角方向の接ベクトル $X$ に対して $X(r)=0$ なので、$\nabla_X n=X/r$ です。従って

$$
k=\frac{\partial_t+n}{\sqrt2},\qquad
\nabla_X k=\frac{X}{\sqrt2 r}
$$

となり、これは角方向に接するベクトルです。従って $\omega(X)=-g(\nabla_X k,\ell)=0$ で、法線接続も零です。

計量は平坦時空の座標変換なので真空であり、制約も満たします。例えば $0\le u,v\le R/2$ では

$$
r\ge R-R/(2\sqrt2)>0
$$

です。定理の入力と局所領域が実際に両立する例になっています。

## 5. 何が保証されたか

交差面近傍の存在から、任意の長さの二重光的領域での存在は従いません。例えば上の平坦時空でも $v=0,u=\sqrt2 R$ で $r=0$ となり、球面の角計量が退化します。時空そのものは平坦でも球面ラベルを用いる座標は壊れます。局所解をどこまで延ばせるかを評価するためには、解の微分や切断面計量の正値性を制御する評価が必要です。次講では光的方向のエネルギー評価とLukによる存在領域の拡張を学びます。

## 6. 演習

<a id="ex-aqg14-a01"></a>

### 演習 AQG14-A1：光的座標の主部
- Level: A

二次元Minkowski時空で $u=t-x,v=t+x$ と規格化したとき、$-dt^2+dx^2$ と $\Box$ を求め、二辺 $u=0,v=0$ が特性面であることを確認せよ。

<!-- solution-start -->
逆変換は $t=(u+v)/2,x=(v-u)/2$。二乗を展開して $g=-du\,dv$、従って $g_{uv}=-1/2$ です。$\partial_t=\partial_u+\partial_v$、$\partial_x=-\partial_u+\partial_v$ を二乗して差を取ると $\Box=-4\partial_u\partial_v$。主シンボルは $-4\xi_u\xi_v$ なので $du,dv$ を代入すると零です。[特性面の定義](../../../解析系/HPDE/HPDE5/index.md#def-hpde5-characteristic)を満たします。
<!-- solution-end -->

<a id="ex-aqg14-a02"></a>

### 演習 AQG14-A2：辺の整合と源
- Level: A

$w_{uv}=u+v$、$w(u,0)=2+u^2$、$w(0,v)=2-v$ の解を求めよ。

<!-- solution-start -->
交差値は $2$ で一致します。[積分表示](#thm-aqg14-goursat)に $a=0$ を代入します。源の積分は

$$
\int_0^u\int_0^v(s+t)\,dt\,ds
=\frac{u^2v+uv^2}{2}.
$$

よって $w=2+u^2-v+(u^2v+uv^2)/2$。混合微分は $u+v$、二辺の積分項は零です。
<!-- solution-end -->

<a id="ex-aqg14-a03"></a>

### 演習 AQG14-A3：一枚の面の不足
- Level: A

$w_{uv}=0$、$w(0,v)=v^2$、さらに $w_u(0,v)=0$ としても一意性が成立しないことを示せ。

<!-- solution-start -->
$w_1=v^2$、$w_2=v^2+u^2$ を取ります。混合微分はともに零、$u=0$ では両者 $v^2$ です。$u$ 微分はそれぞれ $0,2u$ なので面上で零です。しかし $u>0$ では差が $u^2$ となります。失った条件は横断する面での値であり、その面が関数 $a(u)$ の自由度を固定する機構が壊れています。
<!-- solution-end -->

<a id="ex-aqg14-a04"></a>

### 演習 AQG14-A4：反復積分の係数
- Level: A

$a=3,b(u,v)=u$ とする。[定理](#thm-aqg14-goursat)の積分演算 $K$ による $Kb,K^2b$ を求めよ。

<!-- solution-start -->
[定理の積分演算](#thm-aqg14-goursat)に代入すると

$$
Kb=3\int_0^u s\,ds\int_0^v dt=3u^2v/2.
$$

次は被積分関数が $3(3s^2t/2)$ なので

$$
K^2b=(9/2)(u^3/3)(v^2/2)=3u^3v^2/4.
$$

二方向の積分で分母が別々に増えます。
<!-- solution-end -->

<a id="ex-aqg14-b01"></a>

### 演習 AQG14-B1：可変係数と横断微分
- Level: B

$w_{uv}=(1+u)w+v$、$p(u)=1+u^2,q(v)=1+v$ を辺データとする。$z_j(v)=\partial_u^j w(0,v)$ に対し $z_1,z_2$ を求めよ。

<!-- solution-start -->
[横断微分の回復](#prop-aqg14-jet)で $a(0,v)=1,a_u(0,v)=1,f(0,v)=v,f_u=0$。$z_1(0)=0$ より

$$
z_1'=1+2v,\qquad z_1=v+v^2.
$$

二階では $z_2'=z_1+z_0=1+2v+v^2$、初期値は $p''(0)=2$ です。従って

$$
z_2=2+v+v^2+v^3/3.
$$

各式を微分すると指定の輸送式を回復します。
<!-- solution-end -->

<a id="ex-aqg14-b02"></a>

### 演習 AQG14-B2：解の連続依存
- Level: B

同じ滑らかな係数 $a$ の同一長方形 $Q=[0,U]\times[0,V]$ 上の二つのGoursat問題で[定理](#thm-aqg14-goursat)の既知関数 $b_1,b_2$ の差の一様ノルムが $\delta$ 以下とする。$M=\max|a|$ として解の差の一様ノルムを $\delta e^{MUV}$ 以下と評価せよ。

<!-- solution-start -->
[存在一意性の級数](#thm-aqg14-goursat)を引き算し $w_1-w_2=\sum K^n(b_1-b_2)$。各項のノルムは反復評価より $\delta(MUV)^n/(n!)^2$ 以下です。$n!\ge1$ なので

$$
\|w_1-w_2\|_\infty
\le\delta\sum_{n=0}^\infty\frac{(MUV)^n}{n!}
=\delta e^{MUV}.
$$

係数を固定した評価であり、未知計量を含む非線形系の安定性には別の評価が要ります。
<!-- solution-end -->

<a id="ex-aqg14-b03"></a>

### 演習 AQG14-B3：球面データの正値領域
- Level: B

平坦計量 $-2du\,dv+r^2\gamma$ を考える。$\gamma$ は単位二球面計量、$r=R+(v-u)/\sqrt2$、$R>0$ とする。$0\le u\le U,0\le v\le V$ で $r>0$ となる条件と、$v=0$ の膨張の発散位置を求めよ。

<!-- solution-start -->
$U,V\ge0$ とします。$r$ は $u$ で減り $v$ で増えるので最小値は $(u,v)=(U,0)$ での $R-U/\sqrt2$ です。従って正値条件は $U<\sqrt2 R$ です。$v=0$ で角計量は $(R-u/\sqrt2)^2\gamma$。その $u$ 微分は $-\sqrt2 r\gamma$ です。[光的第二基本形式の定義](../AQG13/index.md#prop-aqg13-normal-transport)により $\ell=\partial_u$ に対して $\chi_\ell=\partial_u q/2=-r\gamma/\sqrt2$ です。角添字 $A,B=1,2$ について逆計量の成分を掛け、跡を取ります。$\gamma^{AB}\gamma_{AB}=2$ なので

$$
\theta_u=-\sqrt2/(R-u/\sqrt2).
$$

$u$ が $\sqrt2R$ に下から近づくと負の無限大へ発散します。平坦計量の曲率は零なので曲率特異点を示すものではなく、球面座標の正値性が失われています。
<!-- solution-end -->

<a id="ex-aqg14-c01"></a>

### 演習 AQG14-C1：局所存在の仮定と模型の限界
- Level: C

長方形上のGoursat問題 $w_{uv}=w$、辺データ $p=q=1$ に対し、級数の最初の三項と $u=0$ での最初の二つの横断微分を求め、横断微分の輸送式と一致するか確認せよ。次にEinstein方程式で二枚の初期面の共通計量は一致しているが、内積が $-1$ に規格化された法線に対する接続1形式 $\omega_+,\omega_-$ が両方とも同じ非零1形式であるとする。この初期データにRendallの定理を適用できるか。また線形模型の解が任意の有限長方形で存在することからEinstein方程式について同じ結論を得られるか。

<!-- solution-start -->
[級数表示](#thm-aqg14-goursat)に $a=1,b=1$ を代入した最初の三項は

$$
1+uv+\frac{u^2v^2}{4}
$$

です。全級数は滑らかな解です。[横断微分の回復](#prop-aqg14-jet)を適用すると

$$
z_1'=1,\quad z_1(0)=0,\qquad
z_2'=z_1,\quad z_2(0)=0
$$

となるので、積分して

$$
z_1(v)=v,\qquad z_2(v)=v^2/2
$$

を得ます。

級数の係数と比較するには、固定した $v$ での級数を $u$ のべき級数と見ます。$v\ne0$ のとき隣接係数比の絶対値は $|v|/(n+1)^2$ で零に向かうので収束半径は無限大です。$v=0$ なら定数です。三次以上の項は原点での二階以下の微分に寄与しません。従って一階微分は $v$、二階微分は $2!(v^2/4)=v^2/2$ で、輸送式の結果と一致します。

規格化された二方向の法線接続は[AQG13の交差面整合条件](../AQG13/index.md#prop-aqg13-corner-matching)により和が零でなければなりません。非零1形式を $\eta$ とすると和は $2\eta$ で零ではありません。[Rendallの局所存在定理](#thm-aqg14-rendall)の整合仮定を満たさないので適用できません。

線形問題では $a$ が既知で $M=\max_Q|a|$ を先に確定できました。Einstein方程式では未知計量が主部の係数にも現れます。係数の制御、ゲージと制約の伝播、切断面の正値性はスカラー級数の評価では得られません。定理の結論は交差面の十分小さい未来近傍に限られ、任意の長方形に拡大するには追加の評価が必要です。
<!-- solution-end -->
