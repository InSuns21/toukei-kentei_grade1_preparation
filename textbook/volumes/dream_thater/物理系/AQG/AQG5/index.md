# AQG5 スピン接続・曲率・捩率

<!-- definition-example-audit: strict -->

前講では[非退化四脚場](../AQG4/index.md#def-aqg4-tetrad)により、各点のベクトルを四つの測定成分で表せることを学びました。しかし隣の点では測定軸自体が回転・ブーストしているかもしれません。成分の通常微分だけでは、ベクトルの変化と軸の変化を区別できません。今回はその比較規則を作り、曲率と捩率という二つの異なる量を計算します。最後に四脚を固定したとき、捩率を零にする接続を一意に決定します。

## 1. 測定軸の変化を補正する

滑らかな四次元多様体の開集合 $U$ 上で、非退化四脚 $e=(e^a)$ と双対な逆四脚 $e_a$ を取ります。内部添字は0から3まで動き、双対性は

$$
e^a(e_b)=\delta^a_b
$$

です。右辺は二つの添字が一致すれば1、それ以外は0です。

局所座標は $(t,x,y,z)$ または $(x^\mu)_{\mu=0}^3$ とし、ギリシャ文字の添字は座標成分を表します。内部計量と [四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric) はそれぞれ

$$
\eta=\operatorname{diag}(-1,1,1,1),\qquad
g=\eta_{ab}e^a\otimes e^b
$$

とします。上下の反復添字は総和です。

[局所Lorentz変換](../AQG4/index.md#def-aqg4-local-lorentz) を $e'=\Lambda e$ と書きます。この変換に付けるプライムは変換後の表示であって微分ではありません。変換行列は

$$
\Lambda^{\mathsf T}\eta\Lambda=\eta
$$

を満たします。

$d$ は [外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative) で、関数 $u$ について $du(X)=X(u)$ です。ベクトル・行列値関数や形式には成分ごとに作用します。

ベクトル場 $V$ の測定成分を $v=e(V)$ とすれば $v'=\Lambda v$ ですが、

$$
dv'=\Lambda\,dv+(d\Lambda)v
$$

となります。余分な第2項を相殺するため、行列値1形式 $\omega=(\omega^a{}_b)$ を導入し、微分を $Dv=dv+\omega v$ と補正します。これは [結合束の共変微分の局所公式](../../../幾何系/GBG/GBG9/index.md#thm-gbg9-local-formula) のLorentzベクトル表現の場合です。

さらに、隣の点へ運ぶ際に内部内積を保ちたいとします。方向 $X$ に沿う共変微分は1形式 $Dv$ をその方向で評価したものです。

$$
D_Xv:=Dv(X)=X(v)+\omega(X)v .
$$

ここで $\omega(X)$ は各1形式 $\omega^a{}_b$ を $X$ で評価した実4次正方行列です。平行移動の条件は

$$
D_Xv=0\quad\Longleftrightarrow\quad X(v)=-\omega(X)v
$$

です。もう一つの平行な成分 $w$ について

$$
X(v^{\mathsf T}\eta w)
=-v^{\mathsf T}(\omega(X)^{\mathsf T}\eta+\eta\omega(X))w
$$

となります。曲線に沿う平行移動は滑らかな係数の線形常微分方程式なので、任意の初期成分列 $v,w$ を選べます。特に標準基底の列を一つずつ選ぶと、括弧内の各行列成分が零である必要があります。逆に行列が零なら任意の平行な二つの成分の内積の微分が零です。従ってこれが内積保存の必要十分条件です。これは [微小Lorentz変換の六自由度](../AQG4/index.md#prop-aqg4-infinitesimal) の行列条件に一致します。

<a id="def-aqg5-spin-connection"></a>

<!-- formal-statement-start -->
> **定義（四脚表示のスピン接続）**
> 四次元多様体の開集合 $U$ 上の非退化四脚 $e$ に対し、内部計量を $\eta=\operatorname{diag}(-1,1,1,1)$ とする。滑らかな実4次正方行列値1形式 $\omega$ が各接ベクトル $X$ について

$$
\omega(X)^{\mathsf T}\eta+\eta\omega(X)=0
$$

> を満たすとき、四脚表示のスピン接続という。$\omega_{ab}:=\eta_{ac}\omega^c{}_b$ とすると同じ条件は $\omega_{ab}=-\omega_{ba}$ である。内部ベクトル成分 $v$ の微分は $Dv=dv+\omega v$ とする。
<!-- formal-statement-end -->

ここではLorentzベクトルに作用する局所接続を扱います。スピノル場への作用や大域的なSpin束の存在は別の条件を必要とします。$\omega_{ab}$ の下付き添字は内部計量で下げており、混合添字の行列 $\omega^a{}_b$ 自体は通常の反対称行列とは限りません。

<!-- definition-example-start: def-aqg5-spin-connection -->
### 例：時間軸と空間軸のブースト方向の接続

$U=\mathbb R^4$、$e=(dt,dx,dy,dz)^{\mathsf T}$ とし、行列 $K$ の非零成分を $K^0{}_1=K^1{}_0=1$ とします。$\omega=K\,dx$ と置きます。任意の $X$ に対し時間・第1空間ブロックは

$$
\omega(X)=dx(X)\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\eta\omega(X)=dx(X)\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

残りの成分は零です。後者が反対称なので内積保存条件を満たします。係数は定数で滑らかです。**定義の確認**：[非退化四脚場の定義](../AQG4/index.md#def-aqg4-tetrad) の座標係数行列は $E=(e^a(\partial_\mu))=I_4$ です。任意のベクトル $V=V^\mu\partial_\mu$ は $e(V)=(V^0,V^1,V^2,V^3)^{\mathsf T}$ に移り、一意に復元できるので線形同型です。また $\eta^{\mathsf T}=\eta$ なので

$$
(\eta\omega(X))^{\mathsf T}+\eta\omega(X)
=\omega(X)^{\mathsf T}\eta+\eta\omega(X)=0 .
$$

示した反対称性は定義の行列条件と同値です。任意の $X$ について成立し、接続係数も滑らかなので、これはスピン接続です。例えば $v=(1,0,0,0)^{\mathsf T}$ を一定に保つと $Dv=(0,dx,0,0)^{\mathsf T}$ となり、一定成分でも共変微分は零とは限りません。
<!-- definition-example-end -->

### 変換する接続、共変に変換する微分

$D'v'=\Lambda Dv$ を要求して展開すると

$$
d(\Lambda v)+\omega'\Lambda v
=\Lambda dv+\Lambda\omega v .
$$

両辺から $\Lambda dv$ を引くと

$$
(d\Lambda+\omega'\Lambda-\Lambda\omega)v=0.
$$

任意の $v$ を選べるため括弧内は零です。右から $\Lambda^{-1}$ を掛けて得られる必要十分条件は

$$
\omega'=\Lambda\omega\Lambda^{-1}-d\Lambda\,\Lambda^{-1}.
$$

これは [局所ゲージポテンシャルの変換則](../../../幾何系/GBG/GBG8/index.md#thm-gbg8-local-transform) で右作用の変換行列を $\Lambda^{-1}$ と置いたものです。実際、$d(\Lambda^{-1})=-\Lambda^{-1}d\Lambda\Lambda^{-1}$ なので微分項の符号が負になります。第1項 $A=\Lambda\omega\Lambda^{-1}$ は

$$
A^{\mathsf T}\eta+\eta A
=(\Lambda^{-1})^{\mathsf T}(\omega^{\mathsf T}\eta+\eta\omega)\Lambda^{-1}=0
$$

です（行列値1形式の転置は成分ごとに取ります）。第2項について $B=d\Lambda\,\Lambda^{-1}$ と置けば

$$
B^{\mathsf T}\eta+\eta B
=(\Lambda^{-1})^{\mathsf T}d(\Lambda^{\mathsf T}\eta\Lambda)\Lambda^{-1}=0 .
$$

よって $\omega'=A-B$ も内積保存条件を満たします。

例えば $\omega=0$ から位置依存のブースト $\Lambda=\exp(\theta K)$（滑らかな実関数 $\theta$）に移ります。[微小Lorentz変換の六自由度の証明](../AQG4/index.md#prop-aqg4-infinitesimal) で得た $\frac{d}{ds}\exp(sK)=K\exp(sK)$ に $s=\theta$ を代入すると、連鎖律から $d\Lambda=K\Lambda\,d\theta$ です。よって $\omega'=-K\,d\theta$ です。接続係数が非零になっても、それだけで時空に曲率が生じたとはいえません。

## 2. 二つの構造方程式

[微分形式の外積](../../../幾何系/GEO/GEO7/index.md#def-geo7-form-wedge) は1形式 $\alpha,\beta$ について

$$
(\alpha\wedge\beta)(X,Y)=\alpha(X)\beta(Y)-\alpha(Y)\beta(X)
$$

を返します。行列値形式の積では行列積と外積を組み合わせます。例えば

$$
(\omega\wedge e)^a=\omega^a{}_b\wedge e^b,\qquad
(\omega\wedge\omega)^a{}_b=\omega^a{}_c\wedge\omega^c{}_b .
$$

行列係数は順序を交換できません。外微分 $d$ は各成分に作用します。内部ベクトル値 $p$ 形式 $\alpha$ とは、内部添字ごとに $p$ 形式を並べた列です。これに対する共変外微分を $D\alpha=d\alpha+\omega\wedge\alpha$ と置きます。$p=0$ なら先ほどの微分と同じです。

共変外微分を二度施すと、[外微分の二乗は0](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero) と [外微分の次数付き Leibniz 則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz) を成分ごとに使って

$$
D(Dv)=d\omega\,v-\omega\wedge dv
+\omega\wedge dv+\omega\wedge\omega\,v .
$$

この残りを曲率2形式 $R=d\omega+\omega\wedge\omega$ と呼びます。これは [曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula) そのものです。座標成分 $\omega=\omega_\mu dx^\mu$ を使うなら、$\omega_\mu=\omega(\partial_\mu)$ は行列値関数、$\partial_\mu=\partial/\partial x^\mu$ は他の座標を固定した偏微分です。行列の交換子を $[A,B]=AB-BA$ と書きます。座標ベクトル場の括弧は $[\partial_\mu,\partial_\nu]=0$ です。[外微分の座標に依らない表示](../../../幾何系/GEO/GEO7/index.md#thm-geo7-exterior-invariant-formula) と外積の評価式から $\mu<\nu$ に対して

$$
\begin{aligned}
R(\partial_\mu,\partial_\nu)
&=\partial_\mu\omega_\nu-\partial_\nu\omega_\mu\\
&\quad+\omega_\mu\omega_\nu-\omega_\nu\omega_\mu .
\end{aligned}
$$

これは $dx^\mu\wedge dx^\nu$ の係数です。非可換な場合は $d\omega$ だけでは判定できません。

四脚自身も内部ベクトル値1形式です。そこで四脚を共変外微分した量を作ります。この量は、軸の比較規則と時空の変位との不一致を表します。

<a id="def-aqg5-torsion-form"></a>

<!-- formal-statement-start -->
> **定義（四脚の捩率2形式）**
> 四次元多様体の開集合 $U$ 上の滑らかな非退化四脚 $e$ とスピン接続 $\omega$ に対して、内部ベクトル値2形式

$$
T^a:=de^a+\omega^a{}_b\wedge e^b
$$

> を四脚の捩率2形式という。すべての $T^a$ が零であるとき、接続は捩率なしという。
<!-- formal-statement-end -->

この式と曲率の式をそれぞれCartanの第1、第2構造方程式と呼びます。

<!-- definition-example-start: def-aqg5-torsion-form -->
### 例：平坦な接続でも捩率は残る

第1節の $e=(dt,dx,dy,dz)^{\mathsf T}$、$\omega=Kdx$ を使います。四脚は [非退化四脚場の定義](../AQG4/index.md#def-aqg4-tetrad) により非退化で $de^a=0$、接続は第1節で [スピン接続の定義](#def-aqg5-spin-connection) の条件をすべて確認したものです。外積を各行で計算すると

$$
T^0=dx\wedge dx=0,\quad
T^1=dx\wedge dt,\quad T^2=T^3=0 .
$$

外積の評価式により

$$
T^1(\partial_x,\partial_t)
=dx(\partial_x)dt(\partial_t)-dx(\partial_t)dt(\partial_x)=1.
$$

従って捩率は非零です。一方 $d\omega=0$、$\omega\wedge\omega=K^2dx\wedge dx=0$ なので $R=0$。曲率零と捩率零は異なる条件です。**定義の確認**：滑らかな非退化四脚と滑らかなスピン接続から定義式で各2形式を計算し、少なくとも一つが非零であるため、捩率なしの条件は満たしません。
<!-- definition-example-end -->

### なぜこれは時空の接続の捩率なのか

$e$ が点ごとの線形同型なので、内部成分から時空のベクトルへ戻せます。ベクトル場 $X,Y$ に対し、$\nabla_XY=e^{-1}(X(e(Y))+\omega(X)e(Y))$ と定めます。逆四脚と各係数が滑らかなので出力は滑らかなベクトル場です。任意の滑らかな実関数 $f,h$ とベクトル場 $W$ について、$e$ と $\omega$ が点ごとに線形であることから

$$
\nabla_{fX+hW}Y=f\nabla_XY+h\nabla_WY.
$$

$Y$ については実線形であり、関数倍については

$$
\begin{aligned}
e(\nabla_X(fY))
&=X(f)e(Y)+fX(e(Y))+f\omega(X)e(Y)\\
&=X(f)e(Y)+f e(\nabla_XY).
\end{aligned}
$$

逆四脚を作用させれば $\nabla_X(fY)=X(f)Y+f\nabla_XY$。従って [アフィン接続の定義](../../../幾何系/GEO/GEO13/index.md#def-geo13-affine-connection) の条件を満たします。

内積を微分してみると

$$
Xg(Y,Z)=g(\nabla_XY,Z)+g(Y,\nabla_XZ)
$$

です。実際、$v=e(Y),w=e(Z)$ と置き、右辺を内部成分に戻すと

$$
\begin{aligned}
& (D_Xv)^{\mathsf T}\eta w+v^{\mathsf T}\eta D_Xw\\
&=X(v^{\mathsf T}\eta w)
+v^{\mathsf T}(\omega(X)^{\mathsf T}\eta+\eta\omega(X))w\\
&=Xg(Y,Z).
\end{aligned}
$$

最後はスピン接続の内積保存条件を使いました。この条件を計量両立性と呼びます。

ベクトル場の括弧 $[X,Y]$ は、関数 $u$ に対して $[X,Y](u)=X(Y(u))-Y(X(u))$ と作用するベクトル場です。時空接続の [捩率](../../../幾何系/GEO/GEO13/index.md#def-geo13-torsion) は $\nabla_XY-\nabla_YX-[X,Y]$ です。ここでは一般のアフィン接続に対して曲率作用素を $\mathcal R(X,Y)Z=\nabla_X\nabla_Y Z-\nabla_Y\nabla_X Z-\nabla_{[X,Y]}Z$ と定めます。符号規約は [GEO16の曲率作用素](../../../幾何系/GEO/GEO16/index.md#def-geo16-curvature) と同じですが、ここではまだ Levi-Civita 接続に限定しません。

<a id="prop-aqg5-geometric-identification"></a>

<!-- formal-statement-start -->
> **命題（四脚形式と時空接続の対応）**
> 四次元多様体の開集合 $U$ 上の滑らかな非退化四脚 $e$ とスピン接続 $\omega$ に対し、接続 $\nabla$ は次式で定義する。

$$
\nabla_XY=e^{-1}(X(e(Y))+\omega(X)e(Y)).
$$

> 任意の滑らかなベクトル場 $X,Y,Z$ に対し

$$
e(\nabla_XY-\nabla_YX-[X,Y])=T(X,Y),
$$

$$
e(\mathcal R(X,Y)Z)=R(X,Y)e(Z)
$$

> が成立する。ここで $T=de+\omega\wedge e$、$R=d\omega+\omega\wedge\omega$ とし、曲率作用素は

$$
\mathcal R(X,Y)Z=\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z
$$

> とする。
<!-- formal-statement-end -->

証明の核心は、外微分がベクトル場の括弧を含むことです。二方向に微分する際に単なる偏微分だけを比較すると、座標基底以外ではその項を落としてしまいます。

<!-- proof-start -->
### 証明

1形式 $\beta$ に対する [外微分の座標に依らない表示](../../../幾何系/GEO/GEO7/index.md#thm-geo7-exterior-invariant-formula) は $d\beta(X,Y)=X(\beta(Y))-Y(\beta(X))-\beta([X,Y])$ です。$\beta=e^a$ に適用し、接続の定義を使えば

$$
\begin{aligned}
e(\nabla_XY-\nabla_YX-[X,Y])
&=X(e(Y))-Y(e(X))-e([X,Y])\\
&\quad+\omega(X)e(Y)-\omega(Y)e(X)\\
&=de(X,Y)+(\omega\wedge e)(X,Y).
\end{aligned}
$$

曲率について $v=e(Z)$ と置き、$D_X=X+\omega(X)$ を作用素として使います。

$$
D_XD_Yv=XY(v)+X(\omega(Y))v
+\omega(Y)X(v)+\omega(X)Y(v)+\omega(X)\omega(Y)v .
$$

$X,Y$ を交換した式と $D_{[X,Y]}v=[X,Y](v)+\omega([X,Y])v$ を引くと、$XY(v)-YX(v)-[X,Y](v)$ と二つの一階微分項が消え、

$$
(D_XD_Y-D_YD_X-D_{[X,Y]})v
=(X(\omega(Y))-Y(\omega(X))-\omega([X,Y])+[\omega(X),\omega(Y)])v .
$$

括弧内は $d\omega(X,Y)+(\omega\wedge\omega)(X,Y)$ です。また $e(\nabla_XW)=D_X(e(W))$ を $W=\nabla_YZ,\nabla_XZ,Z$ に順に適用すると左辺が $e(\mathcal R(X,Y)Z)$ となります。
<!-- proof-end -->

この対応により、四脚の捩率が零なら時空接続も捩率なしであり、曲率2形式が零なら時空接続の曲率作用素も零と判定できます。

## 3. 測定軸を変えても幾何は変わらない

接続には $d\Lambda$ が入る一方、曲率の成分は [局所曲率のゲージ共変性](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-gauge-transform) に $\Lambda^{-1}$ を代入して $R'=\Lambda R\Lambda^{-1}$ となります。捩率についても確認しましょう。

<a id="prop-aqg5-torsion-covariance"></a>

<!-- formal-statement-start -->
> **命題（捩率の局所Lorentz共変性）**
> 滑らかな非退化四脚 $e$、スピン接続 $\omega$、滑らかなLorentz行列場 $\Lambda$ に対し、$e'=\Lambda e$、$\omega'=\Lambda\omega\Lambda^{-1}-d\Lambda\Lambda^{-1}$ とする。このとき

$$
T'=de'+\omega'\wedge e'=\Lambda T .
$$

> 特に $T'=0$ と $T=0$ は同値である。
<!-- formal-statement-end -->

見取り図：$de'$ から生じる $d\Lambda$ の項が接続の非斉次項と相殺します。

<!-- proof-start -->
### 証明

$$
de'=d\Lambda\wedge e+\Lambda de ,
$$

$$
\omega'\wedge e'
=\Lambda\omega\wedge e-d\Lambda\wedge e .
$$

足し合わせると $\Lambda(de+\omega\wedge e)=\Lambda T$。$\Lambda$ は点ごとに可逆なので零条件も同値です。
<!-- proof-end -->

例えば一定四脚・零接続からブースト $\Lambda=\exp(xK)$ で変換すれば、$de'=Kdx\wedge e'$ と $\omega'=-Kdx$ が打ち消し合います。軸が位置で変化すること自体を捩率と誤認してはいけません。

## 4. 四脚を固定して捩率なしの接続を求める

一次形式の重力では四脚と接続を一旦独立に扱います。しかし捩率零という条件を課せば、非退化四脚から接続を復元できます。座標で大量の連立方程式を解く代わりに、四脚の基底で係数を取りましょう。

$C^a{}_{bc}:=de^a(e_b,e_c)$ と定めます。これは外微分の2形式を逆四脚の基底対で評価した係数であり、座標微分の添字とは区別します。外微分は2形式なので $C^a{}_{bc}=-C^a{}_{cb}$ で、

$$
de^a=\frac12 C^a{}_{bc}e^b\wedge e^c .
$$

係数の $1/2$ は全ての $b,c$ を総和して順序を二度数えるためです。$C_{abc}:=\eta_{ad}C^d{}_{bc}$ と下げます。接続1形式を $\omega_{ab}=\Gamma_{abc}e^c$ と展開します。双対性から $\Gamma_{abc}=\omega_{ab}(e_c)$ であり、[スピン接続の定義](#def-aqg5-spin-connection) の反対称性はすべての $c$ で $\Gamma_{abc}=-\Gamma_{bac}$ となることと同値です。

<a id="thm-aqg5-torsion-free-connection"></a>

<!-- formal-statement-start -->
> **定理（非退化四脚の捩率なしスピン接続の存在と一意性）**
> 四次元多様体の開集合 $U$ 上の滑らかな非退化四脚 $e$ に対し、内積保存条件を満たし、$de+\omega\wedge e=0$ となる滑らかなスピン接続はただ一つ存在する。$e_a$ を双対な逆四脚、$\eta$ を内部計量として、$C_{abc}=\eta_{ad}de^d(e_b,e_c)$ と置くと、その係数は

$$
\omega_{ab}=\Gamma_{abc}e^c,\qquad
\Gamma_{abc}=\frac12(C_{abc}+C_{bca}-C_{cab})
$$

> で与えられる。
<!-- formal-statement-end -->

証明の見取り図：捩率零は最後の二添字の差、内積保存は最初の二添字の反対称性を指定します。三つの添字を巡回させれば、未知係数が一つずつ決まります。

<!-- proof-start -->
### 証明

[四脚の捩率2形式の定義](#def-aqg5-torsion-form) と1形式同士の外積の評価式により、$T^a(e_b,e_c)$ を求めると

$$
T^a(e_b,e_c)=C^a{}_{bc}+\omega^a{}_c(e_b)-\omega^a{}_b(e_c).
$$

最初の添字を下げ、捩率零を課すと

$$
\Gamma_{abc}-\Gamma_{acb}=C_{abc}.
$$

$\Gamma_{acb}=-\Gamma_{cab}$ なので、$a,b,c$ の巡回順に

$$
\begin{aligned}
\Gamma_{abc}+\Gamma_{cab}&=C_{abc},\\
\Gamma_{bca}+\Gamma_{abc}&=C_{bca},\\
\Gamma_{cab}+\Gamma_{bca}&=C_{cab}.
\end{aligned}
$$

第1式と第2式を加えて第3式を引くと $2\Gamma_{abc}=C_{abc}+C_{bca}-C_{cab}$。従って解があるなら一意です。

逆にこの係数公式で $\Gamma$ を定義します。$C$ の最後の二添字の反対称性により

$$
2\Gamma_{bac}=C_{bac}+C_{acb}-C_{cba}
=-C_{bca}-C_{abc}+C_{cab}=-2\Gamma_{abc}.
$$

さらに

$$
2\Gamma_{acb}=C_{acb}+C_{cba}-C_{bac}
=-C_{abc}-C_{cab}+C_{bca},
$$

なので $\Gamma_{abc}-\Gamma_{acb}=C_{abc}$。これは全ての基底対 $(e_b,e_c)$ で捩率が零であることを意味し、2形式なので任意のベクトル対でも零です。逆四脚は滑らかであるため $C$ と $\Gamma$ も滑らかです。よって構成された接続は全条件を満たします。
<!-- proof-end -->

この接続は、[四脚形式と時空接続の対応](#prop-aqg5-geometric-identification) により計量両立かつ捩率なしの時空接続を与えます。[Lorentz計量のLevi-Civita接続の存在と一意性](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita) を $g$ に適用すると、この接続が計量 $g$ の Levi-Civita 接続を四脚で表したものと分かります。

### 例：静的な時計係数

$x$ の開区間上で滑らかな正関数 $f(x)$ を取り、四脚を

$$
e^0=f(x)dt,\quad e^1=dx,\quad e^2=dy,\quad e^3=dz
$$

とします。座標係数行列は $E=\operatorname{diag}(f,1,1,1)$ で、$\det E=f>0$ なので [非退化四脚場の定義](../AQG4/index.md#def-aqg4-tetrad) の線形同型条件を満たします。

この例の $f'$ と $f''$ は変換後の表示ではなく、$x$ に関する通常の1階・2階微分です。

$$
f'=\frac{df}{dx},\qquad f''=\frac{d^2f}{dx^2},\qquad df=f'(x)dx .
$$

$f$ は $t,y,z$ に依存しません。[外微分の次数付き Leibniz 則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz) と $d(dt)=0$ を用いると

$$
de^0=f'(x)dx\wedge dt=-\frac{f'}{f}e^0\wedge e^1,\qquad
de^1=de^2=de^3=0.
$$

$\omega^0{}_1=\omega^1{}_0=f'dt$ と置き、残りの成分を零とします。下付きの $\omega_{01}=-f'dt,\ \omega_{10}=f'dt$ から内積保存条件を満たします。捩率は

$$
T^0=f'dx\wedge dt+f'dt\wedge dx=0,
$$

$$
T^1=f'dt\wedge fdt=0,\qquad T^2=T^3=0 .
$$

従って [非退化四脚の捩率なしスピン接続の存在と一意性](#thm-aqg5-torsion-free-connection) によりこれが求める接続です。曲率は行列積項が全て $dt\wedge dt=0$ となるので、

$$
R^0{}_1=R^1{}_0=f''dx\wedge dt
=-\frac{f''}{f}e^0\wedge e^1 .
$$

$f=x$（$x>0$）なら接続が非零でも曲率は零です。$f=e^x$ なら $R^0{}_1=-e^0\wedge e^1$ で非零です。時計係数の1階微分は接続に、2階微分はこの例の曲率に現れます。

### 非退化条件はなぜ必要か

ここでは非退化四脚を要求する定義の適用範囲を外れ、単に四本の滑らかな1形式と内部計量を保存する行列値1形式 $\omega$ に同じ方程式を課す場合を考えます。四本をすべて零にすれば、$\omega=0$ でも第1節の $\omega=Kdx$ でも $de+\omega\wedge e=0$ です。逆四脚が存在しないため係数 $C^a{}_{bc}$ を作る段階で証明が止まり、接続は一意に決まりません。非退化性は単なる座標計算上の便宜ではありません。

## 5. 構造方程式の整合性

捩率と曲率は任意に選べるわけではありません。捩率をさらに共変外微分すると曲率と四脚が現れます。

<a id="prop-aqg5-first-bianchi"></a>

<!-- formal-statement-start -->
> **命題（四脚の第1 Bianchi 恒等式）**
> 滑らかな非退化四脚 $e$ とスピン接続 $\omega$ に対し、$T=de+\omega\wedge e$、$R=d\omega+\omega\wedge\omega$ とする。このとき

$$
DT=dT+\omega\wedge T=R\wedge e .
$$

> 特に $T=0$ なら $R^a{}_b\wedge e^b=0$ がすべての $a$ について成立する。
<!-- formal-statement-end -->

証明の見取り図：[外微分の次数付き Leibniz 則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz) における1形式の負符号が、混合項を相殺します。

<!-- proof-start -->
### 証明

$$
dT=d^2e+d(\omega\wedge e)=d\omega\wedge e-\omega\wedge de ,
$$

$$
\omega\wedge T=\omega\wedge de+\omega\wedge\omega\wedge e .
$$

足し合わせれば

$$
DT=(d\omega+\omega\wedge\omega)\wedge e=R\wedge e.
$$

$T=0$ ならその外微分と接続との積も零です。
<!-- proof-end -->

一方、[主束曲率の Bianchi 恒等式・局所形式](../../../幾何系/GBG/GBG11/index.md#thm-gbg11-bianchi-local) をLorentz行列表示に適用すると、第2 Bianchi 恒等式は

$$
dR+\omega\wedge R-R\wedge\omega=0
$$

です。第1恒等式には四脚が現れますが、第2恒等式は接続から作った曲率自体の整合条件です。静的時計係数の例では $R^0{}_1$ は $dt,dx$ の外積なので $R^0{}_1\wedge e^1=0$、$R^1{}_0\wedge e^0=0$ となり、第1恒等式を直接確認できます。

## 6. 演習

特記がなければ、座標 $(t,x,y,z)$ の開集合上の一定四脚 $e=(dt,dx,dy,dz)^{\mathsf T}$ を用います。すべての形式・関数は滑らかとします。

<a id="ex-aqg5-a01"></a>

### 演習 AQG5-A1：内部添字を下げる

- Level: A

$\omega^0{}_2=\omega^2{}_0=dy$ で他の成分が零の接続候補は内積保存条件を満たすか。代わりに $\omega^2{}_0=-dy$ とした場合はどうか。

<!-- solution-start -->
**詳細解答**

[スピン接続の定義](#def-aqg5-spin-connection) の条件を使います。$\eta_{00}=-1,\eta_{22}=1$ より最初の候補は $\omega_{02}=-dy,\omega_{20}=dy$。和は零で、他はすべて零、滑らかなので条件を満たします。第2候補は $\omega_{02}=\omega_{20}=-dy$ となり、和が $-2dy$ です。$\partial_y$ で評価すれば $-2$ なので反対称性を失います。
<!-- solution-end -->

<a id="ex-aqg5-a02"></a>

### 演習 AQG5-A2：接続と曲率

- Level: A

第1節の行列 $K$ を用い、$\omega=Kx\,dy$ の曲率を求めよ。

<!-- solution-start -->
**詳細解答**

$K^{\mathsf T}\eta+\eta K=0$ で $x\,dy$ は滑らかなので [スピン接続の定義](#def-aqg5-spin-connection) を満たします。[曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula) の二項を別々に計算します。

$$
d\omega=K(dx\wedge dy+x\,d(dy))=Kdx\wedge dy,
$$

$$
\omega\wedge\omega=K^2x^2dy\wedge dy=0 .
$$

よって $R=Kdx\wedge dy$ で、$R^0{}_1(\partial_x,\partial_y)=1$ です。
<!-- solution-end -->

<a id="ex-aqg5-a03"></a>

### 演習 AQG5-A3：空間回転方向の接続と捩率

- Level: A

$e=(dt,dx,dy,dz)^{\mathsf T}$ に対し $\omega^1{}_2=dz,\omega^2{}_1=-dz$、他は零とする。捩率と曲率を求めよ。

<!-- solution-start -->
**詳細解答**

空間添字は下げても符号不変なので内積保存条件を満たします。$de=0$ を [捩率の定義](#def-aqg5-torsion-form) に代入すると

$$
T^1=\omega^1{}_2\wedge e^2=dz\wedge dy,
$$

$$
T^2=\omega^2{}_1\wedge e^1=-dz\wedge dx,\qquad T^0=T^3=0 .
$$

となります。$T^1(\partial_z,\partial_y)=1$ なので捩率は非零。行列係数は定数で、各積は $dz\wedge dz=0$ だから $R=0$ です。
<!-- solution-end -->

<a id="ex-aqg5-a04"></a>

### 演習 AQG5-A4：回転する軸の補正

- Level: A

$\omega=0,\ e=(dt,dx,dy,dz)^{\mathsf T}$ から $\Lambda=\exp(tK)$ による変換を行う。$\omega',T',R'$ を求めよ。

<!-- solution-start -->
**詳細解答**

[微小Lorentz変換の六自由度の証明](../AQG4/index.md#prop-aqg4-infinitesimal) から $\frac{d}{dt}\exp(tK)=K\exp(tK)$ です。$\Lambda$ は $t$ だけの関数なので $d\Lambda=K\Lambda dt$。[局所ゲージポテンシャルの変換則](../../../幾何系/GBG/GBG8/index.md#thm-gbg8-local-transform) に変換行列 $\Lambda^{-1}$ を代入した第1節の式より $\omega'=-Kdt$。四脚の変換を外微分して [捩率の定義](#def-aqg5-torsion-form) に代入します。

$$
de'=d\Lambda\wedge e+\Lambda de=Kdt\wedge e',
$$

$$
T'=de'+\omega'\wedge e'=Kdt\wedge e'-Kdt\wedge e'=0 .
$$

曲率の二項は

$$
d\omega'=-K\,d(dt)=0,\qquad
\omega'\wedge\omega'=K^2dt\wedge dt=0 .
$$

従って $R'=0$。これは [捩率の局所Lorentz共変性](#prop-aqg5-torsion-covariance) と [曲率のゲージ共変性](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-gauge-transform) にも一致します。
<!-- solution-end -->

<a id="ex-aqg5-b01"></a>

### 演習 AQG5-B1：非可換補正

- Level: B

$K$ を第1節の行列、$J$ を $J^1{}_2=1,\ J^2{}_1=-1$ で他が零の行列とし、$\omega=Kdx+Jdy$ とする。内積保存条件と曲率を確認せよ。

<!-- solution-start -->
**詳細解答**

$\eta K$ は時間・第1空間ブロックで反対称、$\eta J=J$ も反対称なので接続条件を満たします。係数は定数で $d\omega=0$ です。行列積の縮約添字 $c$ を明示すると

$$
(KJ)^0{}_2=\sum_c K^0{}_cJ^c{}_2=K^0{}_1J^1{}_2=1,
$$

$$
(JK)^2{}_0=\sum_c J^2{}_cK^c{}_0=J^2{}_1K^1{}_0=-1.
$$

他の添字組ではどちらかの因子が零なので、これらがそれぞれ唯一の非零成分です。従って $[K,J]^0{}_2=[K,J]^2{}_0=1$、他は零です。

$$
R=KJdx\wedge dy+JKdy\wedge dx=[K,J]dx\wedge dy .
$$

$R^0{}_2(\partial_x,\partial_y)=1$ なので平坦ではありません。これは [曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula) の行列積項が不可欠な例です。
<!-- solution-end -->

<a id="ex-aqg5-b02"></a>

### 演習 AQG5-B2：極座標の余枠

- Level: B

$r>0$ の座標近傍で $e=(dt,dr,r\,d\phi,dz)^{\mathsf T}$ とする。捩率なしのスピン接続と曲率を求めよ。

<!-- solution-start -->
**詳細解答**

座標順を $(t,r,\phi,z)$ とすると $E=(e^a(\partial_\mu))=\operatorname{diag}(1,1,r,1)$ です。[非退化四脚場の定義](../AQG4/index.md#def-aqg4-tetrad) により $\det E=r>0$ は四脚の線形同型条件を保証します。$de^2=dr\wedge d\phi$、他は零。$\omega^2{}_1=d\phi,\ \omega^1{}_2=-d\phi$、他は零と置けば空間添字の反対称性を満たし、

$$
T^2=dr\wedge d\phi+d\phi\wedge dr=0,\qquad
T^1=-d\phi\wedge r\,d\phi=0 .
$$

$T^0=T^3=0$。よって [非退化四脚の捩率なしスピン接続の存在と一意性](#thm-aqg5-torsion-free-connection) からこれが唯一の捩率なし接続です。$d(d\phi)=0$、行列積項は $d\phi\wedge d\phi=0$ なので全曲率成分は零です。
<!-- solution-end -->

<a id="ex-aqg5-b03"></a>

### 演習 AQG5-B3：第1 Bianchi 恒等式の成分検算

- Level: B

一定四脚 $e=(dt,dx,dy,dz)^{\mathsf T}$ と $\omega=Kx\,dy$ について、$DT$ と $R\wedge e$ を別々に求めよ。

<!-- solution-start -->
**詳細解答**

$de=0$ を [捩率の定義](#def-aqg5-torsion-form) に代入し、次に外微分します。

$$
T^0=xdy\wedge dx,\qquad T^1=xdy\wedge dt,\qquad T^2=T^3=0,
$$

$$
dT^0=dx\wedge dy\wedge dx=0,\qquad dT^1=dx\wedge dy\wedge dt .
$$

接続との外積は

$$
(\omega\wedge T)^0=xdy\wedge T^1=0,\qquad
(\omega\wedge T)^1=xdy\wedge T^0=0
$$

で、どちらも $dy$ が重複します。残りの二成分も零なので $\omega\wedge T=0$。従って

$$
(DT)^0=0,\qquad (DT)^1=dx\wedge dy\wedge dt .
$$

[A2の計算](#ex-aqg5-a02) と同じく $R^0{}_1=R^1{}_0=dx\wedge dy$。従って $(R\wedge e)^0=dx\wedge dy\wedge dx=0$、$(R\wedge e)^1=dx\wedge dy\wedge dt$。残りの二成分はともに零であり、[第1 Bianchi 恒等式](#prop-aqg5-first-bianchi) が一致します。
<!-- solution-end -->

<a id="ex-aqg5-b04"></a>

### 演習 AQG5-B4：係数公式で復元する

- Level: B

$e^0=f(x)dt,\ e^1=dx,\ e^2=dy,\ e^3=dz$（$f$ は $x$ の開区間上の滑らかな正関数）について、[非退化四脚の捩率なしスピン接続の存在と一意性](#thm-aqg5-torsion-free-connection) で与えた $\Gamma_{abc}$ を用いて $\omega_{01},\omega_{10}$ を導け。

<!-- solution-start -->
**詳細解答**

第4節と同じく $f'=df/dx$ とし、$h=f'/f$ と置くと $de^0=-h e^0\wedge e^1$ です。$f>0$ なので逆四脚が存在します。基底対で評価すると

$$
C^0{}_{01}=de^0(e_0,e_1)=-h,\qquad C^0{}_{10}=h .
$$

内部計量の時間成分 $\eta_{00}=-1$ を掛けると $C_{001}=h,\ C_{010}=-h$、他は零です。[非退化四脚の捩率なしスピン接続の存在と一意性](#thm-aqg5-torsion-free-connection) の係数表示に代入して

$$
\Gamma_{010}=\frac12(C_{010}+C_{100}-C_{001})=-h,
$$

$$
\Gamma_{100}=\frac12(C_{100}+C_{001}-C_{010})=h .
$$

$\Gamma_{001}=(h-h-0)/2=0$。他の添字組では三つの $C$ がすべて零です。従って $\omega_{01}=-h e^0=-f'dt$、$\omega_{10}=h e^0=f'dt$ です。上げると $\omega^0{}_1=\omega^1{}_0=f'dt$ で、第4節の直接解と一致します。
<!-- solution-end -->

<a id="ex-aqg5-c01"></a>

### 演習 AQG5-C1：同じ計量、異なる接続

- Level: C

$x>0$ 上で $e=(x^2dt,dx,dy,dz)^{\mathsf T}$ を固定する。まず捩率なし接続 $\omega$ とその曲率を求めよ。次に定数 $\lambda\in\mathbb R$ に対し $\widehat\omega=\omega+\lambda Kdx$ と置く。内積保存性、捩率、曲率を計算し、$\lambda$ を変えたとき同じ計量でも接続が異なることを説明せよ。

<!-- solution-start -->
**詳細解答**

座標係数行列 $E=\operatorname{diag}(x^2,1,1,1)$ の行列式は $x^2>0$ なので [非退化四脚場の定義](../AQG4/index.md#def-aqg4-tetrad) を満たします。$de^0=2x dx\wedge dt$、他は零です。$\omega=2xKdt$ と置けば $\eta K$ が反対称なので内積保存条件を満たします。

$$
T^0=2x dx\wedge dt+2xdt\wedge dx=0,\qquad
T^1=2xdt\wedge x^2dt=0 .
$$

$T^2=T^3=0$ なので [非退化四脚の捩率なしスピン接続の存在と一意性](#thm-aqg5-torsion-free-connection) により唯一の捩率なし接続です。$d\omega=2Kdx\wedge dt$、$\omega\wedge\omega=0$ より $R=2Kdx\wedge dt$。

$\widehat\omega=K(2xdt+\lambda dx)$ も同じ行列条件を満たします。$\widehat T=T+\lambda Kdx\wedge e$ なので

$$
\widehat T^0=0,\quad \widehat T^1=\lambda x^2dx\wedge dt,
\quad \widehat T^2=\widehat T^3=0 .
$$

$\lambda\ne0$ なら $\widehat T^1(\partial_x,\partial_t)=\lambda x^2\ne0$ です。一方

$$
d\widehat\omega=2Kdx\wedge dt,\qquad
\widehat\omega\wedge\widehat\omega
=K^2(2xdt+\lambda dx)\wedge(2xdt+\lambda dx)=0 .
$$

従って $\widehat R=R$ です。計量は [四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric) により $g=-x^4dt^2+dx^2+dy^2+dz^2$ で、$\lambda$ によらず同一です。非零 $\lambda$ では同じ計量・同じ曲率2形式を与える別の計量両立接続があり、捩率零の条件を課すと $\lambda=0$ のみが残ります。計量両立性だけでは接続を一意に決定できないことが分かります。
<!-- solution-end -->

## 7. 到達点

四脚の外微分だけでは捩率を判定できず、接続の外微分だけでは一般に曲率を判定できないことを確認しました。非退化四脚と内積保存という条件の下では、捩率零の方程式が接続を一意に決定します。次講では四脚と接続を独立変数として作用に入れ、その変分からどの条件が得られるかを調べます。
