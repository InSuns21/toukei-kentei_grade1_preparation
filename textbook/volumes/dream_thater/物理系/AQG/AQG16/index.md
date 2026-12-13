# AQG16 共変位相空間と光的流束

[AQG13の光的接続制約の逐次積分](../AQG13/index.md#thm-aqg13-connection-ivp)では、切断面のデータを光線に沿って運ぶ方法を学びました。前講の[模型の光的流束恒等式](../AQG15/index.md#thm-aqg15-flux-identity)は波動のエネルギーを制御しました。ここでは別の問いを立てます。二つの解の微小な違いを組にしたとき、どのような交代形式（二つの摂動を交換すると符号が逆になり、同じ摂動なら零となる形式）が光的面を通って運ばれるのでしょうか。作用の境界変分からその答えを作ります。これは後に初期データのPoisson括弧を構成する出発点です。

## 1. 四脚と接続の変分を一組にする

四次元の向き付き時空の局所座標領域の内部に有限領域 $U$ を取ります。以下では境界を含むコンパクトな領域を $U$ と書き、有限個の滑らかな面が角で接する境界を仮定します。場はその近傍で滑らかとします。内部計量は $\eta=\operatorname{diag}(-1,1,1,1)$、交代記号は $\epsilon_{0123}=1$、$\kappa=8\pi G_N>0$（光速1）です。$G_N$ はNewtonの重力定数、$\Lambda$ は固定した宇宙定数です。縮約する内部添字は0から3まで総和を取り、自由添字は固定します。

[AQG6の四脚のPalatini作用](../AQG6/index.md#def-aqg6-palatini-action)と同じく、向き適合非退化四脚 $e^a$ と内部計量保存接続 $\omega^{ab}=-\omega^{ba}$ は独立変数です。場をまとめて $\phi=(e,\omega)$ と書きます。[非退化四脚場](../AQG4/index.md#def-aqg4-tetrad)は各点で接ベクトルを内部成分列に写す線形同型です。[スピン接続](../AQG5/index.md#def-aqg5-spin-connection)は内部成分列を比較する行列値1形式で、$\omega^{ab}=\omega^a{}_c\eta^{cb}$ と第2添字を上げます。

滑らかな二パラメータ族 $\phi(h_1,h_2)$ に対し、時空座標を固定して $\delta_i=\partial/\partial h_i$ を作用させ、最後に $h_1=h_2=0$ で評価します。一方、[外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative) $d$ はパラメータを固定して時空方向に取ります。滑らかさから $\delta_i d=d\delta_i$ です。二つの変分を

$$
\delta_i e^a=u_i^a,\qquad
\delta_i\omega^{ab}=v_i^{ab},\qquad i=1,2
$$

と書きます。$u_i,v_i$ は1形式で、$v_i$ は内部添字について反対称です。背景の場に近い二パラメータ族を使えば混合偏微分が交換します。四脚の非退化性は開条件なので、コンパクトな領域上で十分小さいパラメータを選べば保たれます。

[BHT18の共変変分とシンプレクティックポテンシャル](../../BHT/BHT18/index.md#def-bht18-variation)に従い、作用密度の変分を場の方程式の項と全微分に分けます。四脚の外積を2形式としてまとめると、接続変分との積を見通しよく書けます。

$$
P_{cd}=\frac{1}{4\kappa}\epsilon_{abcd}e^a\wedge e^b.
$$

$P_{dc}=-P_{cd}$ です。この記号は独立な場を追加するものではなく、四脚から作った2形式です。Palatini作用の境界変分は接続の変分と $P$ の外積になります。

<a id="prop-aqg16-palatini-potential"></a>

<!-- formal-statement-start -->
> **命題（Palatiniのシンプレクティックポテンシャル）**
> 四次元の向き適合非退化四脚 $e$ と内部計量保存接続 $\omega$ に対し、[Palatini作用](../AQG6/index.md#def-aqg6-palatini-action)の密度を $L_P$ とする。固定した $\kappa,\Lambda$ のもとで許容変分 $(u,v)$ に対するポテンシャル3形式は

$$
\Theta_P(\phi;\delta\phi)
=P_{cd}\wedge v^{cd},\qquad
P_{cd}=\frac{1}{4\kappa}\epsilon_{abcd}e^a\wedge e^b
$$

> と選べる。これは変分に線形であり、$\delta L_P=E(\phi)\cdot\delta\phi+d\Theta_P$ を満たす。$E\cdot\delta\phi$ は四脚・接続の方程式に変分を掛けた4形式である。
<!-- formal-statement-end -->

### 証明の見取り図

Palatini作用の曲率項は $P_{cd}\wedge R^{cd}$ で、残りは宇宙定数項です。曲率の変分だけが接続変分の外微分を含みます。そこを部分積分するとポテンシャルが現れます。

<!-- proof-start -->
### 証明

[AQG6の独立変分](../AQG6/index.md#prop-aqg6-first-variation)の局所計算を使います。共変外微分を $D$ とすれば $\delta R^{cd}=(Dv)^{cd}$ です。[次数付きLeibniz則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)で先行する2形式の次数が偶数であることから

$$
P_{cd}\wedge (Dv)^{cd}
=d(P_{cd}\wedge v^{cd})-(DP)_{cd}\wedge v^{cd}.
$$

内部添字を全て縮約した積では接続項が相殺することも[独立変分の導出](../AQG6/index.md#prop-aqg6-first-variation)で確認しました。四脚を変分する項と宇宙定数項には変分の微分がなく、これらと $-DP\wedge v$ が $E\cdot\delta\phi$ です。従って残る全微分の3形式が主張の $\Theta_P$ です。
<!-- proof-end -->

例えば正向きの平坦四脚 $e=(dt,dx,dy,dz)$ と零接続を取り、$v^{01}=dt,\ v^{10}=-dt$、他の成分を零とします。このとき $P_{01}=dy\wedge dz/(2\kappa)$、$P_{10}=-P_{01}$ です。

$$
\Theta_P
=2P_{01}\wedge dt
=\frac1\kappa dt\wedge dy\wedge dz.
$$

同じ変分を2倍すれば3形式も2倍になります。四脚の変分だけなら $v=0$ なのでポテンシャルは零です。これは作用の全変分が零という意味ではありません。

## 2. 二変分からシンプレクティック流を計算する

[BHT18の共変シンプレクティック流](../../BHT/BHT18/index.md#def-bht18-omega)の符号に合わせ、$\mathcal J_P=\delta_1\Theta_P(\delta_2)-\delta_2\Theta_P(\delta_1)$ とします。接続 $\omega$ と区別するため、この講では流に $\mathcal J_P$ を使います。二つの摂動を交換すると符号が変わる3形式であり、非負のエネルギー密度ではありません。

<a id="prop-aqg16-palatini-current"></a>

<!-- formal-statement-start -->
> **命題（Palatiniのシンプレクティック流の成分公式）**
> 四次元の[Palatini作用](../AQG6/index.md#def-aqg6-palatini-action)の滑らかな許容場 $(e,\omega)$ と、交換する二変分 $u_i=\delta_i e,\ v_i=\delta_i\omega$（$i=1,2$）を取る。$\kappa>0,\epsilon_{0123}=1$ とし、全内部添字を総和する。[ポテンシャル](#prop-aqg16-palatini-potential)の反対称二変分は

$$
\mathcal J_P
=\frac{1}{2\kappa}\epsilon_{abcd}
\left(u_1^a\wedge e^b\wedge v_2^{cd}
-u_2^a\wedge e^b\wedge v_1^{cd}\right).
$$

> これは二変分について双線形かつ交代的であり、背景が場の方程式を満たすかどうかに依存せず成立する。
<!-- formal-statement-end -->

### 証明の見取り図

ポテンシャルの二変分の差では接続の混合二階変分が消え、四脚の外積の変分だけが残ります。

<!-- proof-start -->
### 証明

[Palatiniのポテンシャル](#prop-aqg16-palatini-potential)を変分して

$$
\delta_1\Theta_P(\delta_2)
=(\delta_1P_{cd})\wedge v_2^{cd}
+P_{cd}\wedge\delta_1v_2^{cd}.
$$

添字を交換した式との差では $\delta_1v_2=\delta_2v_1$ なので最後の項が消えます。残る四脚の変分は

$$
\delta_iP_{cd}
=\frac{\epsilon_{abcd}}{4\kappa}
(u_i^a\wedge e^b+e^a\wedge u_i^b).
$$

第2項で $a,b$ を交換すると交代記号に負符号が付き、1形式の外積を交換するともう一つ負符号が付きます。従って両項は等しく、

$$
\delta_iP_{cd}
=\frac{1}{2\kappa}\epsilon_{abcd}u_i^a\wedge e^b.
$$

差へ代入すると公式を得ます。各項がそれぞれの摂動に線形で、二つを交換すると差が逆になるため、双線形かつ交代的です。
<!-- proof-end -->

## 3. 光的面でも3形式を積分できる

[光的超曲面の誘導形式](../AQG9/index.md#def-aqg9-null-induced-form)で確認したように、光的面では時空計量の接空間への制限が退化します。しかし微分形式を面に制限する操作は逆計量を必要としません。以下では背景に対して面の埋め込みを固定し、場だけを変分します。変分後も同じ面が光的であるとは一般に仮定しません。面の滑らかな埋め込みを $j:N\to U$ とし、点 $q\in N$ の接ベクトル $X_i$ を微分 $dj_q$ で時空の接ベクトルへ移すと、[微分形式の引き戻し](../../../幾何系/GEO/GEO7/index.md#def-geo7-pullback-form)により3形式 $\alpha$ の引き戻しは

$$
(j^*\alpha)_q(X_1,X_2,X_3)
=\alpha_{j(q)}(dj_qX_1,dj_qX_2,dj_qX_3)
$$

で定まります。面に向きを指定すれば[最高次形式の積分](../../../幾何系/GEO/GEO8/index.md#def-geo8-global-form-integral)が定まります。光的面上で $j^*dt=j^*dx$ となる例を後で計算します。

有限領域の境界を二つの向き付き切片 $\Sigma_1,\Sigma_2$ と光的側面 $N$ に分け、境界の向きを $\partial U=\Sigma_2-\Sigma_1+N$ とします。切片は滑らかな3次元面で、互いの重なりは角の2次元面までとします。負号は向きを逆にする意味です。光的面の向きは零ノルムの法線を単位化するのでなく、[境界向き](../../../幾何系/GEO/GEO8/index.md#def-geo8-boundary-orientation)に従い外向きの横断ベクトルを先に置いて決めます。以下では角を含む面片を許し、切片の積分も埋め込みによる引き戻しの略記とします。

二変分は背景解の場の方程式を一次まで保つとき、線形化解と呼びます。例えば解の滑らかな族を微分すれば、族の各点で $E=0$ であるため $\delta E=0$ となります。共変位相空間とは解を点として扱う考え方で、ここではその滑らかな解族の摂動を使います。光的面に流の3形式を引き戻し、向きを指定して積分した実数を流束と呼びます。

<a id="def-aqg16-null-symplectic-flux"></a>

<!-- formal-statement-start -->
> **定義（Palatiniの光的シンプレクティック流束）**
> 滑らかな背景のPalatini解と二つの滑らかな線形化解、および向き付きコンパクトな光的超曲面片 $j:N\to U$ に対し、[Palatiniのシンプレクティック流](#prop-aqg16-palatini-current)の引き戻しの積分

$$
F_N(\delta_1,\delta_2)=\int_N j^*\mathcal J_P
$$

> を光的シンプレクティック流束とする。向きを持つ任意のコンパクトな3次元切片 $\Sigma$ にも同じ積分を定め、$\Omega_\Sigma=\int_\Sigma\mathcal J_P$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg16-null-symplectic-flux -->
### 平坦な光的面を通る非零の流束

**定義の確認**：背景解・線形化解・光的面・積分の各条件を順に確かめます。

$\Lambda=0$ の平坦四脚 $e=(dt,dx,dy,dz)$、$\omega=0$ を使います。面 $N$ を $(s,y,z)\mapsto(t,x,y,z)=(s,s,y,z)$、$0\le s,y,z\le1$ で指定し、向きを $ds\wedge dy\wedge dz$ とします。

座標箱の埋め込みの微分は $dj(\partial_s)=\partial_t+\partial_x$、$dj(\partial_y)=\partial_y$、$dj(\partial_z)=\partial_z$ です。三本は一次独立です。[光的超曲面の誘導形式](../AQG9/index.md#def-aqg9-null-induced-form)に従い定義関数 $F=x-t$ を選ぶと、$dF=dx-dt\ne0$、計量双対の法線は $k=\partial_t+\partial_x$ です。

$$
g(k,k)=-1+1=0,\qquad j^*g=dy^2+dz^2.
$$

法線は光的であり、誘導形式の核は $\partial_s$ の方向です。従って光的超曲面片です。

第1摂動は $e^2\mapsto(1+h)e^2$ の $h=0$ での微分です。

$u_1^2=dy$、他の $u_1$ と $v_1$ は零です。

定数係数の四脚で $de^a=0$、接続も零なので十分小さい $|h|$ では $1+h>0$ で四脚は非退化かつ正向きであり、捩率・曲率が零、$\Lambda=0$ の場の方程式を満たします。

第2摂動は内部の0,1方向の[局所Lorentz変換](../AQG4/index.md#def-aqg4-local-lorentz)です。内部標準基底で混合添字の行列 $K$ を $K^0{}_1=K^1{}_0=1$、他は零とします。四脚の内部成分列に左から作用する行列です。内部の0,1ブロックでは

$$
K_{(01)}=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
(\eta K)_{(01)}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

従って $K^{\mathsf T}\eta+\eta K=0$ です。任意の内部成分列 $p,q$ について $(Lp)^{\mathsf T}\eta Lq=p^{\mathsf T}\eta q$ となることが、行列条件 $L^{\mathsf T}\eta L=\eta$ に対応します。

$L_h=\exp(-htK)$ とします。[行列指数の微分](../AQG4/index.md#prop-aqg4-infinitesimal)と連鎖律により時空座標を固定して $h$ で微分すると $\partial_h L_h=-tKL_h$ です。従って

$$
\partial_h(L_h^{\mathsf T}\eta L_h)
=-tL_h^{\mathsf T}(K^{\mathsf T}\eta+\eta K)L_h=0.
$$

$L_0=I$ から $L_h^{\mathsf T}\eta L_h=\eta$。行列式を取ると $(\det L_h)^2=1$、$h=0$ から連続なので $\det L_h=1$ です。四脚の非退化性と向き適合性が保たれます。

今度は $h$ を固定して時空外微分を取ると $dL_h=-hKL_h\,dt$ です。[スピン接続の変換則](../AQG5/index.md#def-aqg5-spin-connection)により、変換後の四脚は $L_he$、零接続から変換した接続は $-dL_h L_h^{-1}=hKdt$ です。これは $K^{\mathsf T}\eta+\eta K=0$ により内部計量保存条件を満たします。[捩率の定義](../AQG5/index.md#def-aqg5-torsion-form)と曲率の構造式へ代入すると、

$$
d(L_he)+hKdt\wedge L_he=0,
\qquad d(hKdt)+(hKdt)\wedge(hKdt)=0.
$$

従ってこの族も捩率・曲率零で、[Palatiniの真空停留条件](../AQG6/index.md#thm-aqg6-vacuum-equivalence)を満たす解の族です。

$h=0$ で場の変分を取ると $\delta_2 e=-tKe$、混合添字の $\delta_2\omega=Kdt$ です。従って $u_2^0=-t\,dx,\ u_2^1=-t\,dt$ となります。第2添字を上げると $v_2^{01}=K^0{}_1\eta^{11}dt=dt$、$v_2^{10}=K^1{}_0\eta^{00}dt=-dt$ です。両方の変形は $e^2$ の定数拡大と0,1方向の変換なので交換する二パラメータ解族になります。

[成分公式](#prop-aqg16-palatini-current)では $v_1=0$、$a=2,b=3$ のみが残ります。$\epsilon_{2301}=+1$、$\epsilon_{2310}=-1$ なので

$$
\mathcal J_P
=\frac{1}{2\kappa}(dy\wedge dz\wedge dt
+dy\wedge dz\wedge dt)
=\frac1\kappa dt\wedge dy\wedge dz.
$$

$j^*dt=ds$ だから

$$
F_N=\frac1\kappa\int_0^1 ds\int_0^1dy\int_0^1dz
=\frac1\kappa.
$$

面はコンパクトで形式は滑らかなので積分は有限です。摂動の交換や面の向きの反転で $-1/\kappa$ となります。第2摂動は内部ゲージ変換ですが、面の端で変換が消える条件を課していません。境界を持つ面ではゲージ変換を一律に零方向とみなせないことが分かります。
<!-- definition-example-end -->

<a id="thm-aqg16-null-balance"></a>

<!-- formal-statement-start -->
> **定理（Palatiniの光的流束収支）**
> 四次元Palatini理論の滑らかな背景解と二つの交換する滑らかな線形化解を取り、向き付きコンパクト領域 $U$ の区分的に滑らかな境界が $\partial U=\Sigma_2-\Sigma_1+N$ と分解されるとする。$N$ は光的面片の和とし、各積分は引き戻しで定める。このとき

$$
d\mathcal J_P=0,\qquad
\Omega_{\Sigma_2}-\Omega_{\Sigma_1}=-F_N.
$$

> 特に二切片の積分が等しいことと、指定された二摂動に対する全側面流束が零であることは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

局所的な閉性と積分値の保存は異なります。前者を既習の一般保存則で確認し、後者を境界の向きに従って計算します。

<!-- proof-start -->
### 証明

[線形化解上のシンプレクティック流保存](../../BHT/BHT18/index.md#thm-bht18-conservation)を $L=L_P,\ \theta=\Theta_P$ に適用します。具体的に変分式の反対称二階変分は

$$
0=(\delta_1E)\cdot\delta_2\phi
-(\delta_2E)\cdot\delta_1\phi+d\mathcal J_P.
$$

混合二階変分は交換して消えます。二つの $\delta_iE$ が零だから $d\mathcal J_P=0$ です。

[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を3形式 $\mathcal J_P$ に適用します。区分的に滑らかな境界は各面の積分の和であり、角は3次元積分には寄与しません。角を含む局所座標箱でも、外微分の各係数を対応する座標方向に積分すると両端での係数の差が残ります。箱を分けたとき内部の共通面は互いに逆向きなので相殺します。光的面でも外向きの向きと引き戻しがあれば成立します。

$$
0=\int_U d\mathcal J_P
=\int_{\Sigma_2}\mathcal J_P
-\int_{\Sigma_1}\mathcal J_P+\int_N\mathcal J_P.
$$

移項して収支式を得ます。従って指定した摂動についての等式の必要十分条件は $F_N=0$ です。全ての許容摂動について切片独立な2形式を得るには、全ての組についてこの条件を課す必要があります。
<!-- proof-end -->

前講のエネルギー流束とは違い、$\mathcal J_P(\delta,\delta)=0$ はどんな摂動にも成立します。また、切片上の積分が零となる摂動が存在する可能性があるため、この段階で非退化性を仮定しません。

## 4. ポテンシャルの選択は角に現れる

[BHT18の共変変分とシンプレクティックポテンシャル](../../BHT/BHT18/index.md#def-bht18-variation)では、ポテンシャルに2形式の外微分を加えても作用の変分式が変わらないことを学びました。有限の光的面では端の切断面があるため、この自由度は積分に実際に現れます。

<a id="prop-aqg16-corner-ambiguity"></a>

<!-- formal-statement-start -->
> **命題（光的流束の角における変化）**
> 滑らかな局所2形式 $Y(\phi;\delta\phi)$ が変分に線形であるとし、$\Theta'_P=\Theta_P+dY$ と選び直す。交換する二変分に対して

$$
Z=\delta_1Y(\phi;\delta_2\phi)
-\delta_2Y(\phi;\delta_1\phi)
$$

> と置けば、流と向き付きコンパクトな光的面 $N$ 上の流束は

$$
\mathcal J'_P=\mathcal J_P+dZ,\qquad
F'_N-F_N=\int_{\partial N} Z
$$

> を満たす。$\partial N$ の向きは $N$ が誘導する向きとし、形式は引き戻して積分する。
<!-- formal-statement-end -->

### 証明の見取り図

場の変分と時空の外微分を交換してから、面の上でもう一度Stokesの定理を適用します。

<!-- proof-start -->
### 証明

[外微分の二乗は0](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero)より $d^2Y=0$ なので [Palatiniのポテンシャル](#prop-aqg16-palatini-potential)の変分式は不変です。二変分を取ると

$$
\delta_1\Theta'_P(\delta_2)
=\delta_1\Theta_P(\delta_2)+d\delta_1Y(\delta_2).
$$

添字を交換した式を引いて $\mathcal J'_P-\mathcal J_P=dZ$ を得ます。[外微分の自然性](../../../幾何系/GEO/GEO7/index.md#thm-geo7-pullback-commutes-d)により引き戻しと外微分は交換するので $j^*dZ=d(j^*Z)$ です。[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を $N$ 上の2形式 $j^*Z$ に適用し、

$$
F'_N-F_N=\int_N d(j^*Z)=\int_{\partial N}Z.
$$

従って閉じた面では差は零ですが、角を持つ面では角の値が必要です。また $d\mathcal J'_P=d\mathcal J_P$ なので局所的閉性自体は変化しません。
<!-- proof-end -->

例えば $L>0$ とし、積分の符号を検算する抽象的な3次元面 $N=[0,L]\times T^2$（$T^2=\mathbb R^2/\mathbb Z^2$ は2次元トーラス）に向き $ds\wedge dy\wedge dz$ を入れ、角座標 $y,z$ を周期1とします。

2形式 $Z=s\,dy\wedge dz$ なら $dZ=ds\wedge dy\wedge dz$、差の積分は $L$ です。

境界は $s=L$ の面から $s=0$ の面を引いたものなので、角から計算しても $L-0=L$ です。これは角の公式の幾何学的な検算であり、任意の $Z$ が重力の許容された局所 $Y$ から得られるという主張ではありません。

## 5. 演習

<a id="ex-aqg16-a01"></a>

### 演習 AQG16-A1：ポテンシャルの係数
- Level: A

平坦四脚 $e=(dt,dx,dy,dz)$ で $v^{23}=2dx,\ v^{32}=-2dx$、他の接続変分は零とする。$\Theta_P$ を計算せよ。

<!-- solution-start -->
[ポテンシャル公式](#prop-aqg16-palatini-potential)で $\epsilon_{0123}=1,\epsilon_{1023}=-1$ だから

$$
P_{23}=\frac{dt\wedge dx-dx\wedge dt}{4\kappa}
=\frac{dt\wedge dx}{2\kappa}.
$$

$P_{32}=-P_{23}$ であり、二つの内部添字対から $\Theta_P=4P_{23}\wedge dx$ を得ます。$dx\wedge dx=0$ なので $\Theta_P=0$ です。反対称な接続変分が非零でも、その外積が零になる場合です。
<!-- solution-end -->

<a id="ex-aqg16-a02"></a>

### 演習 AQG16-A2：二変分の反対称化
- Level: A

平坦四脚で $u_1^2=3dy,\ v_2^{01}=2dt,\ v_2^{10}=-2dt$ とし、他の成分は零とする。$\mathcal J_P(\delta_1,\delta_2)$ と逆順の値を求めよ。場の方程式は仮定しない。

<!-- solution-start -->
[成分公式](#prop-aqg16-palatini-current)において $v_1=0$ なので第2項は零です。$a=2,b=3$、$(c,d)=(0,1),(1,0)$ の二項から

$$
\mathcal J_P=\frac{(3\cdot2+3\cdot2)}{2\kappa}
dy\wedge dz\wedge dt
=\frac6\kappa dt\wedge dy\wedge dz.
$$

最後の並べ替えは二回の交換なので正符号です。逆順では第1項が零になり第2項が元の第1項の負、従って $-6dt\wedge dy\wedge dz/\kappa$ です。ここでは閉性までは結論しません。
<!-- solution-end -->

<a id="ex-aqg16-a03"></a>

### 演習 AQG16-A3：引き戻しと向き
- Level: A

面 $j(s,y,z)=(s,s,y,z)$ 上で $0\le s\le2,\ 0\le y\le3,\ 0\le z\le1$ とする。3形式 $\alpha=(dt+dx)\wedge dy\wedge dz$ と $\beta=dt\wedge dx\wedge dy$ を正向き $ds\wedge dy\wedge dz$ で積分せよ。

<!-- solution-start -->
$j^*t=j^*x=s$ から $j^*dt=j^*dx=ds$ です。[引き戻しと外積](../../../幾何系/GEO/GEO7/index.md#prop-geo7-pullback-wedge)により、

$$
j^*\alpha=2ds\wedge dy\wedge dz,\qquad
j^*\beta=ds\wedge ds\wedge dy=0.
$$

従って $\int_N\alpha=2\cdot2\cdot3\cdot1=12$、$\int_N\beta=0$ です。向きを逆にすると最初は $-12$、後者は依然零です。誘導計量が退化していても形式の積分は定まります。
<!-- solution-end -->

<a id="ex-aqg16-a04"></a>

### 演習 AQG16-A4：二つの側面
- Level: A

背景と摂動が[光的流束収支](#thm-aqg16-null-balance)の仮定を満たし、境界が $\Sigma_2-\Sigma_1+N_1+N_2$、$\Omega_{\Sigma_1}=5,\ F_{N_1}=2,\ F_{N_2}=-3$ であるとする。$\Omega_{\Sigma_2}$ を求めよ。

<!-- solution-start -->
面の和の積分は $F_{N_1}+F_{N_2}=2-3=-1$ です。[光的流束収支](#thm-aqg16-null-balance)から

$$
\Omega_{\Sigma_2}-5=-(-1)=1.
$$

従って $\Omega_{\Sigma_2}=6$ です。個々の面の流束が非零でも合計が零なら切片積分は等しくなります。
<!-- solution-end -->

<a id="ex-aqg16-b01"></a>

### 演習 AQG16-B1：線形化方程式がない場合
- Level: B

滑らかな固定平坦背景で質量零の実スカラーの二摂動を $f_1=t^2,\ f_2=1$ とする。向き $dt\wedge dx\wedge dy\wedge dz$、計量符号 $(-,+,+,+)$ で [BHT18の固定背景スカラー場の流](../../BHT/BHT18/index.md#prop-bht18-scalar) $\mathcal J=f_1*df_2-f_2*df_1$ の外微分を求めよ。

<!-- solution-start -->
$df_2=0,\ df_1=2t\,dt$ です。[BHT18の固定背景スカラーの例で確認したHodge双対](../../BHT/BHT18/index.md#def-bht18-variation)では、1形式の内積にLorentz計量の符号を入れるので $dt\wedge *dt=-dt\wedge dx\wedge dy\wedge dz$ となり、 $*dt=-dx\wedge dy\wedge dz$ です。従って

$$
\mathcal J=2t\,dx\wedge dy\wedge dz,\qquad
d\mathcal J=2dt\wedge dx\wedge dy\wedge dz.
$$

$f_2$ は波動方程式を満たしますが、$\Box f_1=-\partial_t^2(t^2)=-2$ なので $f_1$ は満たしません。背景が解でも、任意の二摂動で流が閉じるわけではないという反例です。
<!-- solution-end -->

<a id="ex-aqg16-b02"></a>

### 演習 AQG16-B2：固定背景の光的流束と符号
- Level: B

固定平坦背景の座標 $(u,v,y,z)$ に計量 $-2du\,dv+dy^2+dz^2$ と向き $du\wedge dv\wedge dy\wedge dz$ を入れる。$L>0$ とする。実スカラー摂動 $f_1=1,\ f_2=v$ の波動方程式を確認し、面 $u=0,\ 0\le v\le L,\ 0\le y,z\le1$ の向き $dv\wedge dy\wedge dz$ に対するシンプレクティック流束を計算せよ。

<!-- solution-start -->
$-2du\,dv$ は対称テンソル $-du\otimes dv-dv\otimes du$ の略記です。座標順 $(u,v,y,z)$ で計量の行列は

$$
G=\begin{pmatrix}0&-1&0&0\\-1&0&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},
\qquad G^2=I_4,\qquad \det G=-1.
$$

従って逆計量は同じ行列であり、

$$
g^{uv}=g^{vu}=-1,\qquad g^{yy}=g^{zz}=1
$$

で、他は零です。係数が定数なので波動作用素 $\Box=g^{ij}\partial_i\partial_j$ は

$$
\Box=-2\partial_u\partial_v+\partial_y^2+\partial_z^2
$$

です。$\partial_i$ は他の座標を固定する偏微分です。二関数の二階微分は全て零だから線形化解です。

[BHT18の固定背景スカラー場の流](../../BHT/BHT18/index.md#prop-bht18-scalar)により $\mathcal J=*dv$。$dv$ の計量双対ベクトルは $g^{iv}\partial_i=-\partial_u$ です。$\sqrt{|\det G|}=1$ なので指定した向きの体積形式は $\epsilon=du\wedge dv\wedge dy\wedge dz$ です。[Hodge双対の成分表示](../../BHT/BHT18/index.md#def-bht18-omega)によりその第1引数に $-\partial_u$ を代入すると

$$
*dv=-dv\wedge dy\wedge dz.
$$

面上でもこの3形式は変わらず、積分は $-L$ です。逆に $f_1=v,\ f_2=1$ なら $+L$ です。これは固定背景スカラーの計算で、Palatini流の代替公式ではありません。
<!-- solution-end -->

<a id="ex-aqg16-b03"></a>

### 演習 AQG16-B3：角の項
- Level: B

向き $ds\wedge dy\wedge dz$ の面 $N=[a,b]\times T^2$（$a<b$、角座標の周期1）上で、ポテンシャルの変更から得た2形式が $Z=s^2dy\wedge dz$ であったとする。流束の変化を面の積分と角の積分の両方で求めよ。

<!-- solution-start -->
[光的流束の角における変化](#prop-aqg16-corner-ambiguity)によれば差は $\int_NdZ$ です。

$$
dZ=2s\,ds\wedge dy\wedge dz,\qquad
\int_NdZ=\int_a^b2s\,ds=b^2-a^2.
$$

角の向きは $s=b$ では $dy\wedge dz$、$s=a$ ではその負です。従って $\int_{\partial N}Z=b^2-a^2$ と一致します。$a=-b$ の場合は局所的に $dZ$ が非零でも全積分が零です。
<!-- solution-end -->

<a id="ex-aqg16-c01"></a>

### 演習 AQG16-C1：局所Lorentz変換と端の値
- Level: C

第3節の平坦解で第1摂動を $e^2\mapsto(1+hA)e^2$（$A$ は実定数）から取る。

第2摂動の局所Lorentz変換を $L_h=\exp(-h f(t)K)$ に置き換える（$K$ は第3節の行列、$f$ は滑らかな実関数）。$a<b$ とし、面 $t=x=s,\ a\le s\le b,\ 0\le y,z\le1$ を正向きで積分し、両摂動が線形化解であること、流束が端の値だけで決まること、$f(a)=f(b)$ の意味を説明せよ。

<!-- solution-start -->
第1族では定数係数の四脚と零接続を使うため $de=0,\ R=0$ です。$|h|$ を十分小さくして $1+hA>0$ とすれば向きと非退化性が保たれます。

第2族では第3節と同じ内部計量保存・行列式条件が、$t$ を $f(t)$ に置き換えても成立します。

$f'(t)=df/dt$ は1変数関数の導関数です。$h$ を固定して時空外微分を取ると、[行列指数の微分](../AQG4/index.md#prop-aqg4-infinitesimal)と連鎖律により $d(f(t))=f'(t)dt$ なので

$$
dL_h=-h f'(t)K L_h\,dt,\qquad
-dL_hL_h^{-1}=h f'(t)Kdt.
$$

[捩率の定義](../AQG5/index.md#def-aqg5-torsion-form)に代入すると、$d(L_he)=-hf'(t)Kdt\wedge L_he$ なので接続項との和は零です。$f''=d^2f/dt^2$ と書くと曲率は

$$
R=hf''(t)Kdt\wedge dt+(hf'(t))^2K^2dt\wedge dt=0.
$$

従って $\Lambda=0$ で[Palatiniの真空停留条件](../AQG6/index.md#thm-aqg6-vacuum-equivalence)を満たし、双方が解の族です。第2変形は0,1方向のみに作用するため第1変形と交換し、微分は交換する線形化解になります。

$u_1^2=A\,dy,\ v_1=0,\ v_2^{01}=f'(t)dt,\ v_2^{10}=-f'(t)dt$ です。[成分公式](#prop-aqg16-palatini-current)に代入し、$\epsilon_{2301}=1,\epsilon_{2310}=-1$ を使えば

$$
\mathcal J_P=\frac{A}{\kappa}f'(t)dt\wedge dy\wedge dz.
$$

面へ引き戻すと $j^*t=s$、$j^*dt=ds$、$j^*(f'(t))=f'(s)$ です。ここで $f'(s)$ は同じ導関数を $s$ で評価した値です。角方向の積分が1となることから

$$
F_N=\frac{A}{\kappa}\int_a^b f'(s)ds
=\frac{A}{\kappa}[f(b)-f(a)].
$$

$f(a)=f(b)$ ならこの組の全流束は零です。特に両端で変換が消える場合も零ですが、内部では $f'$ が非零でも構いません。これは指定した摂動と面についての結論であり、任意の背景・摂動に対するゲージ縮退の証明ではありません。
<!-- solution-end -->

今回得た流束は、作用の境界変分から計算でき、線形化解の組に対して局所的に閉じます。一方、切片積分の保存には側面流束の条件が必要であり、角でのポテンシャルの選択も効きます。次講ではこの境界変分を消すために何を固定するかを調べます。

参考：Lee–Wald, *Local symmetries and constraints* (1990)、[Wald–Zoupas (2000)](https://arxiv.org/abs/gr-qc/9911095)、[Chandrasekaran–Flanagan–Prabhu (2018)](https://arxiv.org/abs/1807.11499)。
