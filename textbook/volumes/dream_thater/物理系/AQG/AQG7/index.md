# AQG7 BF理論の制約と自由度

<!-- definition-example-audit: strict -->

前講の[四脚のPalatini作用](../AQG6/index.md#def-aqg6-palatini-action)では、接続の曲率に四脚から作る2形式を掛けて積分しました。では、その2形式を四脚から作るという条件を取り払い、接続とは独立に動かすと何が起きるでしょうか。変分が増えることで、逆に曲率を零にする強い方程式が生じます。さらに接続のゲージ変換とは別の対称性が現れ、局所的な波の自由度も消えます。この仕組みを理解してから、次講で重力に必要な制約を戻します。

## 1. 二つの独立な場

[ベクトル空間の向き](../../../幾何系/GEO/GEO8/index.md#def-geo8-vector-space-orientation)に従い、$dt\wedge dx\wedge dy\wedge dz$ を正とする四次元座標領域 $U$ を取ります。

[座標近傍内の最高次形式の積分](../../../幾何系/GEO/GEO8/index.md#def-geo8-local-form-integral)を用います。

作用を積分する際は有界で区分的に滑らかな境界を持つ領域とし、場は閉包近傍で滑らかとします。

内部計量は $\eta=\operatorname{diag}(-1,1,1,1)$ です。逆行列の成分を $\eta^{ab}$ と書き、内部添字 $a,b,c,d$ と座標添字 $\mu,\nu,\rho$ は0から3を走ります。座標は $x^0=t,x^1=x,x^2=y,x^3=z$ とし、反復する縮約添字について総和を取ります。

内部の行列群 $G=SO^+(1,3)$ は $\eta$、向き、時間向きを保つLorentz変換の恒等成分です。

そのLie代数 $\mathfrak g=\mathfrak{so}(1,3)$ は、[微小Lorentz変換の六自由度](../AQG4/index.md#prop-aqg4-infinitesimal)により次の条件を満たす実4次正方行列全体です（$T$ は転置）。

$$
X^T\eta+\eta X=0.
$$

実際、$H=\eta X$ と置けば $H^T+H=0$ と同値です。$\eta$ は可逆なので $X=\eta^{-1}H$ と戻せます。

反対称な $H$ の対角成分は零、上三角の6成分は任意、下三角の成分はその負で決まるため次元は6です。

時空上の計量はここでは必要ありません。

[四脚表示のスピン接続](../AQG5/index.md#def-aqg5-spin-connection)と同じ行列型の1形式 $A$ を取り、ただし四脚は独立場に含めません。[曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula)により $F=dA+A\wedge A$ とします。行列値形式の積は係数の行列積と形式の外積を同時に行います。

二つのLie代数要素をスカラーへ移すため、$\langle X,Y\rangle=-\frac12\operatorname{tr}(XY)$ を用います。行列積とトレースの線形性から各引数について実線形であり、[双線形形式](../../../基礎科目/LA/LA3E/index.md#def-la3e-bilinear-form)になります。トレースの巡回性から対称ですが、正定値とは限りません。$X_{ab}=\eta_{ac}X^c{}_b$、$Y^{ab}=Y^a{}_c\eta^{cb}$ とすれば

$$
-\frac12\operatorname{tr}(XY)
=-\frac12 X^a{}_bY^b{}_a
=\frac12 X_{ab}Y^{ab}.
$$

最後の等号では $Y_{ab}=-Y_{ba}$ を使っています。実際、$X^a{}_b=\eta^{ac}X_{cb}$、$Y^b{}_a=\eta^{bd}Y_{da}$ を代入すると、$\operatorname{tr}(XY)=-\eta^{ac}\eta^{bd}X_{cb}Y_{ad}=-X_{cb}Y^{cb}$ です。

反対称な下付き成分 $X_{ab}$ のうち $a<b$ の6個を独立に選べます。

各 $a$ に対して $s_a$ を $\eta$ の第 $a$ 対角成分（この式では $a$ について和を取らない）とすると、$Y^{ab}=s_as_bY_{ab}$ なので右辺は $\sum_{a<b}s_as_b X_{ab}Y_{ab}$ です。

従って任意の非零 $X$ について、非零な成分の位置 $(a,b)$ を一つ選び、$Y_{ab}=1$、$Y_{ba}=-1$、その他の成分を零とすれば、値は $s_as_b X_{ab}\ne0$ です。[双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form)の条件を満たします。

正定値性は必要ありません。

トレースの巡回性から同時共役変換で不変です。

形式についても $\langle P\wedge Q\rangle=-\frac12\operatorname{tr}(P\wedge Q)$ と書きます。接続とは独立に、各座標2形式の係数が $\mathfrak g$ に属する2形式 $B$ を選びます。$B$ と $F$ の外積は4形式なので、上の双線形形式で内部成分を縮約すると積分可能なスカラー値4形式になります。

<a id="def-aqg7-bf-action"></a>

<!-- formal-statement-start -->
> **定義（四次元Lorentz型BF作用）**
> 正の座標順序を指定した四次元有界座標領域 $U$ は区分的に滑らかな境界を持つとする。閉包近傍で滑らかな $\mathfrak{so}(1,3)$ 値1形式 $A$ と、独立な同Lie代数値2形式 $B$ を取る。曲率を $F=dA+A\wedge A$ とし、作用を

$$
S_{\rm BF}[A,B]=\int_U\langle B\wedge F\rangle
$$

> とする。ここで $\langle P\wedge Q\rangle=-\frac12\operatorname{tr}(P\wedge Q)$ であり、境界条件は変分ごとに指定する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg7-bf-action -->
### 例：独立場を選んで作用を計算する

**定義の確認**：$U=(0,1)^4$ とします。行列単位 $E_{ab}$ は第 $(a,b)$ 成分だけが1で他が零の4次行列（添字は0から3）です。

$J=E_{12}-E_{21}$ と置くと $J^T=-J$ で、非零成分が空間方向だけにあるため $\eta J=J\eta=J$ です。従って

$$
J^T\eta+\eta J=-J+J=0.
$$

以下の両形式の係数は指定のLie代数に属します。$J^2=-E_{11}-E_{22}$ より $\langle J,J\rangle=1$ です。

$$
A=tJ\,dx,\qquad B=J\,dy\wedge dz.
$$

両者は滑らかで指定の次数を持ち、独立に選んでいます。

$A\wedge A=0$、$dA=J\,dt\wedge dx$ なので $F=J\,dt\wedge dx$ です。

$dy\wedge dz$ と $dt\wedge dx$ の交換符号は $(-1)^4=1$。

よって被積分形式は正の座標体積形式であり $S_{\rm BF}=1$ です。

この例は作用の定義を満たしますが、後で求める停留条件は満たしません。
<!-- definition-example-end -->

## 2. 変分で何が強制されるか

[局所共変外微分](../../../幾何系/GBG/GBG11/index.md#def-gbg11-local-covariant-exterior)を、次数 $k$ の行列値形式 $K$ に対し

$$
D_AK=dK+A\wedge K-(-1)^kK\wedge A
$$

と書きます。変分 $a=\delta A$ は1形式、$b=\delta B$ は2形式です。ここで $\delta$ は $A+\varepsilon a,B+\varepsilon b$ に沿った $\varepsilon=0$ での微分を表します。外微分 $d$ は時空座標について作用します。

どちらの変分も内部にコンパクト台を持つ任意の滑らかなLie代数値形式を選べます。境界に値を残す場合の項も先に求めておきます。

<a id="prop-aqg7-bf-variation"></a>

<!-- formal-statement-start -->
> **命題（BF作用の独立変分）**
> [四次元Lorentz型BF作用](#def-aqg7-bf-action)の滑らかな場に対し、変分を $a=\delta A$、$b=\delta B$ とすると

$$
\delta S_{\rm BF}=
\int_U\{\langle b\wedge F\rangle-\langle D_AB\wedge a\rangle\}
+\int_{\partial U}\langle B\wedge a\rangle.
$$

> 全ての内部コンパクト台変分に対する停留条件は

$$
F=0,\qquad D_AB=0
$$

> と同値である。境界向きは $U$ の向きから誘導する。
<!-- formal-statement-end -->

曲率の零条件は、曲率の一部の成分だけを選ぶ条件ではありません。$B$ の各成分を自由に動かせることが鍵です。

<!-- proof-start -->
### 証明

$A+\varepsilon a$ を[曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula)へ代入すると

$$
F(A+\varepsilon a)=F(A)+\varepsilon(da+A\wedge a+a\wedge A)
+\varepsilon^2a\wedge a.
$$

従って $\delta F=D_Aa$ です。積分の一階微分は $\int_U(\langle b\wedge F\rangle+\langle B\wedge D_Aa\rangle)$ になります。

[外微分の次数付きLeibniz則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)とトレースの次数付き巡回性（次数 $p,q$ を交換すると $(-1)^{pq}$）を使うと

$$
d\langle B\wedge a\rangle
=\langle D_AB\wedge a\rangle+\langle B\wedge D_Aa\rangle.
$$

右辺の接続項を展開します。

実際、$D_AB=dB+A\wedge B-B\wedge A$ と $D_Aa=da+A\wedge a+a\wedge A$ を足すと中間項が消え、$\operatorname{tr}(A\wedge B\wedge a+B\wedge a\wedge A)$ が残ります。

$A$ を末尾に移す符号は $(-1)^{1(2+1)}=-1$ なのでこの和が零です。

[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を適用すると主張の境界項を得ます。

停留条件ではまず $a=0$ とします。

もしある点で $F$ の係数が非零なら、その係数のLie代数成分と非零に対をなす定数行列を選び、対応する座標2形式の補集合の外積に掛けます。

さらにその点の近くで非負の滑らかな台関数を掛け、必要なら符号を反転すれば $\langle b\wedge F\rangle$ の積分は正になります。

従って $F=0$ です。

次に $b=0$ とし、$D_AB$ の非零3形式係数に対して補集合の座標1形式と同じ台関数を用いると、$\langle D_AB\wedge a\rangle$ の積分が非零になるため $D_AB=0$ です。

逆は変分式へ代入すれば従います。
<!-- proof-end -->

境界では例えば $A$ の引き戻しを固定すれば $a$ の引き戻しは零となります。内部方程式だけから境界条件を決めることはできません。

## 3. 独立な対称性とパラメータの重複

[局所接続の変換則](../../../幾何系/GBG/GBG8/index.md#thm-gbg8-local-transform)に従い、通常のゲージ変換は滑らかな $g:U\to G$ によって

$$
A'=g^{-1}Ag+g^{-1}dg,\qquad B'=g^{-1}Bg
$$

とします。[局所曲率のゲージ共変性](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-gauge-transform)により $F'=g^{-1}Fg$ なので作用は不変です。[局所共変外微分のゲージ共変性](../../../幾何系/GBG/GBG11/index.md#thm-gbg11-gauge-covariance)から $D_{A'}B'=g^{-1}(D_AB)g$ となり、方程式も保たれます。

しかし $A$ を全く変えず、$B$ だけを1形式から作った2形式の分だけ動かすこともできます。これは曲率の恒等式に起因する別の対称性です。

<a id="prop-aqg7-bf-shift"></a>

<!-- formal-statement-start -->
> **命題（BF作用のシフト対称性とパラメータの重複）**
> [四次元Lorentz型BF作用](#def-aqg7-bf-action)に対し、滑らかなLie代数値1形式 $\lambda$ で

$$
A'=A,\qquad B'=B+D_A\lambda
$$

> と変換すると

$$
S_{\rm BF}[A',B']-S_{\rm BF}[A,B]
=\int_{\partial U}\langle\lambda\wedge F\rangle.
$$

> 従って $\lambda$ の境界への引き戻しが零なら作用は不変である。$F=0$ の解上ではこの変換は内部方程式を保ち、滑らかなLie代数値0形式 $\chi$ に対する $\lambda$ と $\lambda+D_A\chi$ は同じ変換を与える。
<!-- formal-statement-end -->

ここでは曲率を零と仮定しなくても作用の差が境界項になります。一方、パラメータの重複は一般の曲率に対しては成立しません。

<!-- proof-start -->
### 証明

[局所Bianchi恒等式](../../../幾何系/GBG/GBG11/index.md#thm-gbg11-bianchi-local)は $D_AF=0$ を与えます。$\lambda$ の次数は1なので

$$
d\langle\lambda\wedge F\rangle
=\langle D_A\lambda\wedge F\rangle
-\langle\lambda\wedge D_AF\rangle
=\langle D_A\lambda\wedge F\rangle.
$$

接続項を展開すると $\operatorname{tr}(A\wedge\lambda\wedge F+\lambda\wedge F\wedge A)$ が残ります。

$A$ を末尾に移す符号は $(-1)^{1(1+2)}=-1$ なので相殺します。

変換による作用差は $D_A\lambda$ に線形であるから、[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)で境界積分を得ます。

次に任意の次数 $k$ の $K$ に対して $D_A^2K$ を計算します。外微分部分は

$$
d(D_AK)=dA\wedge K-A\wedge dK
-(-1)^kdK\wedge A-K\wedge dA.
$$

残りの部分は

$$
\begin{aligned}
A\wedge D_AK-(-1)^{k+1}D_AK\wedge A
={}&A\wedge dK+(-1)^kdK\wedge A\\
&+A\wedge A\wedge K-K\wedge A\wedge A.
\end{aligned}
$$

混合項 $A\wedge K\wedge A$ は逆符号で消えています。従って

$$
D_A^2K=F\wedge K-K\wedge F.
$$

$K=\lambda$ なら $D_AB'=D_AB+D_A^2\lambda=D_AB$ が $F=0$ の下で成立します。$K=\chi$ なら $D_A(\lambda+D_A\chi)=D_A\lambda$ です。これで内部方程式とパラメータの重複が確認できました。
<!-- proof-end -->

### 例：定数の2形式を取り除く

$A=0$、$B=J\,dx\wedge dy$ とします。$F=0$、$D_AB=dB=0$ なので解です。$\lambda=-xJ\,dy$ に対し $d\lambda=-J\,dx\wedge dy$、従って $B'=0$ です。また $\chi=xyJ$ なら $d\chi=J(y\,dx+x\,dy)$、$d(d\chi)=J(dy\wedge dx+dx\wedge dy)=0$ で、$\lambda+d\chi$ も同じ変換を与えます。この $\lambda$ は一般には境界を固定しないため、この計算は局所解の比較です。

## 4. なぜ局所自由度が消えるか

一点の近くで解を比較し、境界値を固定しないゲージ変換とシフトで同一視します。このとき解の全てが同一の代表 $(0,0)$ に移せれば、その点の近くには独立な物理的波を指定するための場のデータが残りません。これは大域的な解の集合が一点だという主張ではありません。

<a id="thm-aqg7-local-triviality"></a>

<!-- formal-statement-start -->
> **定理（非制約BF解の局所自明性）**
> 四次元の開座標球 $V$ 上の滑らかなLorentz Lie代数値1形式 $A$ と2形式 $B$ が

$$
F(A)=0,\qquad D_AB=0
$$

> を満たすとする。境界条件を課さず、滑らかな $SO^+(1,3)$ 値ゲージ変換と[BF作用のシフト対称性](#prop-aqg7-bf-shift)で解を同一視するなら、$V$ 上で $(A,B)$ は $(0,0)$ と同値である。
<!-- formal-statement-end -->

接続を零にするには曲率零が必要です。その後は共変外微分が通常の外微分になり、閉じた2形式を1形式の外微分として書ければよいのです。

<!-- proof-start -->
### 証明

座標球の中心を原点とし、ここでは $x=(x^0,x^1,x^2,x^3)$ を座標ベクトル全体として使います。$A=A_\mu dx^\mu$ と成分表示し、各 $x\in V$ を固定して線分 $sx$ 上で行列の常微分方程式

$$
\frac{d}{ds}h(s,x)=-x^\mu A_\mu(sx)h(s,x),
\qquad h(0,x)=I
$$

を解きます。滑らかな係数の線形常微分方程式なので $0\le s\le1$ で一意な滑らかな解を持ちます。$M(s,x)=-x^\mu A_\mu(sx)$ はLie代数に属し、$\partial_s h=Mh$ なので積の微分により

$$
\frac{d}{ds}(h^T\eta h)
=h^T(M^T\eta+\eta M)h=0.
$$

従って $h^T\eta h=\eta$ です。

$h(0,x)=I$ から連続に変化するので $h$ は $SO^+(1,3)$ に属します。

$g(x)=h(1,x)$ と置きます。

固定した $s\in[0,1]$ について、$h(r,sx)$ と $h(rs,x)$ はともに $r$ に関する微分方程式

$$
\frac{dH}{dr}=-s x^\mu A_\mu(rsx)H,\qquad H(0)=I
$$

を満たします。一意性から $r=1$ で $g(sx)=h(s,x)$ です。ここで $\partial_\mu$ は他の座標を固定した $x^\mu$ による偏微分です。固定した $x$ に対して連鎖律を使うと

$$
\frac{d}{ds}g(sx)=x^\mu(\partial_\mu g)(sx).
$$

これを $s=1$ で上の常微分方程式と照合すれば $x^\mu\partial_\mu g(x)=-x^\mu A_\mu(x)g(x)$ です。

$A'=g^{-1}Ag+g^{-1}dg$ とすれば $x^\mu A'_\mu=0$。

また[局所曲率のゲージ共変性](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-gauge-transform)で $F'=0$ です。

成分式を $x^\mu$ で縮約すると

$$
0=x^\mu F'_{\mu\nu}
=x^\mu\partial_\mu A'_\nu+A'_\nu.
$$

ここでは $\partial_\nu(x^\mu A'_\mu)=0$ から $x^\mu\partial_\nu A'_\mu=-A'_\nu$ を用い、交換子項は $[x^\mu A'_\mu,A'_\nu]=0$ です。線分に沿って

$$
\frac{d}{ds}\{s A'_\nu(sx)\}=0
$$

となり、$s\to0$ で滑らかさから $s A'_\nu(sx)\to0$。よって $A'_\nu(x)=0$ です。

$C=g^{-1}Bg$ とすると[局所共変外微分のゲージ共変性](../../../幾何系/GBG/GBG11/index.md#thm-gbg11-gauge-covariance)により $dC=0$ です。$C=\frac12 C_{\mu\nu}dx^\mu\wedge dx^\nu$ とし（$C_{\mu\nu}=-C_{\nu\mu}$、$\mu<\nu$ の各項は、添字を入れ替えた項と等しいため全添字で和を取ると2倍になり、$1/2$ を掛ける）、

$$
L_\nu(x)=\int_0^1 s x^\mu C_{\mu\nu}(sx)\,ds,\qquad L=L_\nu dx^\nu
$$

と置きます。閉包上の条件は不要で、各線分の近傍で滑らかなので積分を偏微分できます。

$$
\begin{aligned}
\partial_\rho L_\nu-\partial_\nu L_\rho
=\int_0^1\{2s C_{\rho\nu}(sx)
+s^2 x^\mu(\partial_\rho C_{\mu\nu}-\partial_\nu C_{\mu\rho})(sx)\}\,ds.
\end{aligned}
$$

$dC=0$ の $(\mu,\rho,\nu)$ 成分は

$$
\partial_\mu C_{\rho\nu}-\partial_\rho C_{\mu\nu}+\partial_\nu C_{\mu\rho}=0
$$

なので括弧内の微分差は $\partial_\mu C_{\rho\nu}$ です。被積分関数は $\frac{d}{ds}(s^2 C_{\rho\nu}(sx))$ に等しく、積分値は $C_{\rho\nu}(x)$ です。従って $dL=C$。$A'=0$ のまま $\lambda=-L$ でシフトすれば $C+d\lambda=0$ を得ます。
<!-- proof-end -->

### 境界と大域では何が残るか

例えば空間に角座標 $\theta_1,\theta_2$ を持つ2次元トーラスを含む領域を考えます。

$A=0$、$B=J\,d\theta_1\wedge d\theta_2$ は解であり、周期を $2\pi$ とすればトーラス上の積分は $4\pi^2J$ です。

もし大域的な1形式 $L$ によって $B=dL$ と書けるなら、境界のないトーラス上で[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を成分ごとに使うと積分は零になるはずです。

従ってこの $B$ は大域的に消せません。

さらに $A=0$ を保つ通常のゲージ変換は連結領域上で定数となり、非零の積分行列を共役で零にはできません。

局所自由度がないことと、大域データがないことは別です。

## 5. 時間と空間に分けて制約を読む

座標を $(t,x^1,x^2,x^3)$ とし、空間添字 $i,j,k,\ell,m$ は1から3とします。$\varepsilon^{ijk}$ は $\varepsilon^{123}=1$ の完全交代記号です。

$\partial_t=\partial/\partial t$ と $\partial_i=\partial/\partial x^i$ は他の座標を固定した偏微分です。$[X,Y]=XY-YX$ は行列の交換子です。

$d^3x$ は正の空間座標体積要素です。以下の空間分解は時間区間と空間領域の積で考えます。

$$
A=A_0dt+A_i dx^i,\qquad
B=dt\wedge B_{0i}dx^i+\frac12 B_{ij}dx^i\wedge dx^j,
\qquad E^i=\frac12\varepsilon^{ijk}B_{jk}.
$$

$E^1=B_{23}$、$E^2=B_{31}$、$E^3=B_{12}$ なので空間の2形式の全成分を保持します。$D_iX=\partial_iX+[A_i,X]$ と書けば $F_{0i}=\partial_t A_i-D_iA_0$。二つの2形式の外積では $dt$ がちょうど一つある項だけが残ります。

$$
S_{\rm BF}=\int dt\,d^3x\left(
\langle E^i,\partial_t A_i-D_iA_0\rangle+
\frac12\varepsilon^{ijk}\langle B_{0i},F_{jk}\rangle
\right).
$$

ここでは $dt$ を先頭に出す符号が空間2形式をまたぐため正です。空間領域を $\Sigma$ とし、各時刻で部分積分します。トレースの巡回性から

$$
\langle [A_i,E^i],A_0\rangle
+\langle E^i,[A_i,A_0]\rangle=0
$$

となるため、$\partial_i\langle E^i,A_0\rangle=\langle D_iE^i,A_0\rangle+\langle E^i,D_iA_0\rangle$ です。従って外向き単位法線の成分を $n_i$、座標空間の面積要素を $d\sigma$ とすれば

$$
-\int_\Sigma d^3x\,\langle E^i,D_iA_0\rangle
=\int_\Sigma d^3x\,\langle D_iE^i,A_0\rangle
-\int_{\partial\Sigma}\langle E^i,A_0\rangle n_i\,d\sigma.
$$

作用の等式から境界項を落とせるのはこの境界積分が零の場合です。場の境界値が非零でも、内部コンパクト台の変分では境界積分の変分が零なので内部方程式には寄与しません。時間微分を含まない $A_0,B_{0i}$ の独立変分は

$$
G=D_iE^i=0,\qquad C^i=\frac12\varepsilon^{ijk}F_{jk}=0
$$

を課します。$G$ は $D_AB$ の空間3形式成分、$C^i$ は $F$ の空間成分です。

$C^i$ の三成分を互いに独立と数えてはいけません。[Bianchi恒等式の座標成分](../../../幾何系/GBG/GBG11/index.md#thm-gbg11-component-bianchi)に $i,j,k=1,2,3$ を代入すると

$$
D_iC^i=D_1F_{23}+D_2F_{31}+D_3F_{12}=0
$$

という恒等式が得られます。これは解に限らず成立します。

ここから、背景 $A_i=E^i=0$ の近くで場の一次の変化だけを残す線形化を行います。

空間波数は座標空間の実ベクトル $k=(k_1,k_2,k_3)$ で、複素指数関数 $\exp(i k_j x^j)$ の係数ごとに制約を調べます。指数の $i$ は虚数単位です。実の場では互いに反対の波数の係数が複素共役になります。

位相空間成分とはここでは時間微分の項 $\langle E^i,\partial_t A_i\rangle$ に現れる三つずつの $A_i,E^i$ の係数を指します。

<a id="prop-aqg7-symbol-count"></a>

<!-- formal-statement-start -->
> **命題（平坦背景の非零空間波数におけるBF制約の計数）**
> $A_i=E^i=0$ の背景のまわりで空間制約とゲージ変換・シフトを線形化し、非零の実空間波数 $k$ の一つの複素Fourier成分を取る。Lie代数1成分あたり、6個の位相空間成分から独立な制約3個と制約面内の独立な同値方向3個を除くと0個となる。
<!-- formal-statement-end -->

これは有限次元の線形代数で確かめられます。[Marsden–Weinstein簡約](../../../幾何系/GMECH/GMECH5/index.md#thm-gmech5-marsden-weinstein)で学んだ「制約面を取る操作」と「同値方向を除く操作」の区別が重要です。ただし無限次元の場全体へその有限次元定理を直接適用するのではなく、以下で各方向を実際に計算します。

<!-- proof-start -->
### 証明

線形化した空間成分を $(a_i,e^i)$ とします。複素Fourier成分 $\exp(i k_j x^j)$ に対し $\partial_j$ は $ik_j$ に置き換わります。ここで式中の虚数単位 $i$ と添字 $i,j$ は区別します。制約は

$$
ik_j e^j=0,\qquad i\varepsilon^{j\ell m}k_\ell a_m=0.
$$

非零 $k$ に対し向きを保つ空間の回転で $k=(q,0,0)$、$q=|k|>0$ とできます（ここでの回転は記号の計数のためだけです）。第1式は $e^1=0$、第2式の成分は $(0,-iq a_3,iq a_2)=0$ なので $a_2=a_3=0$。独立な制約は3個で、残るのは $(a_1,e^2,e^3)$ です。

ゲージパラメータのLie代数値0形式を $\alpha$ とします。$g=\exp(\tau\alpha)$ と置き、実パラメータ $\tau$ に関して第3節の[局所接続の変換則](../../../幾何系/GBG/GBG8/index.md#thm-gbg8-local-transform)を恒等変換で微分します。背景では

$$
\delta a_j=\partial_j\alpha,\qquad \delta e^j=0.
$$

Fourier成分では $\delta a_j=ik_j\alpha$ となります。

[BF作用のシフト対称性](#prop-aqg7-bf-shift)は背景で $\delta B=d\lambda$ を与えるため、

$$
\delta a_j=0,\qquad
\delta B_{\ell m}=\partial_\ell\lambda_m-\partial_m\lambda_\ell.
$$

$E^j$ の定義に代入し、交代記号の符号を使うと

$$
\delta e^j=i\varepsilon^{j\ell m}k_\ell\lambda_m.
$$

従って $\delta a_1=iq\alpha$、$\delta e^2=-iq\lambda_3$、$\delta e^3=iq\lambda_2$ となり、残る3成分を任意に消せます。

$\lambda_1$ は変換に寄与せず、パラメータの重複に対応します。

Lie代数の6成分について独立に同じ計算が成り立つので、複素36成分から18制約と18同値方向を除いて複素次元0です。実の場で反対波数を共役に組にしても、残る自由度はありません。
<!-- proof-end -->

波数零ではこの計数は使えません。また、上の線形化だけから非線形の局所自明性を結論することはできません。非線形の結論には[非制約BF解の局所自明性](#thm-aqg7-local-triviality)を使います。

## 6. 重力とどこで分かれるか

[四脚のPalatini作用](../AQG6/index.md#def-aqg6-palatini-action)の $\Lambda=0$ の場合を取り出します。向き適合する[非退化四脚場](../AQG4/index.md#def-aqg4-tetrad) $e^a$ と $\kappa>0$ に対して、前講と同じ $\epsilon_{0123}=+1$ の内部完全交代記号（添字を計量で上げ下げしない）を用い

$$
B_{ab}(e)=\frac1{2\kappa}\epsilon_{cdab}e^c\wedge e^d,\qquad A=\omega
$$

と置くと、$B_{ab}=-B_{ba}$ なので内部添字を上げた行列 $B^a{}_b$ はLie代数値です。双線形形式の成分式を代入すると

$$
S_{\rm BF}[A,B(e)]
=\frac1{4\kappa}\int_U\epsilon_{cdab}e^c\wedge e^d\wedge R^{ab}
=S_P[e,\omega]\big|_{\Lambda=0}.
$$

作用が一致するのは、$B$ を指定の形に制限してから変分する場合です。$u^a=\delta e^a$ とすれば

$$
\delta B_{ab}=\frac1{\kappa}\epsilon_{cdab}u^c\wedge e^d.
$$

四脚の16成分から作るこの変分の像は、Lie代数値2形式の36成分全体を張れません。従って独立な $B$ に対して得た $F=0$ を、制限された作用にそのまま課すことはできません。前講の[非退化四脚のPalatini停留条件と真空Einstein方程式](../AQG6/index.md#thm-aqg6-vacuum-equivalence)は別の変分空間での結論です。次講では $B$ を独立場として残しながら、この四脚由来の形を選び出す代数的条件を調べます。

## 7. 演習

<a id="ex-aqg7-a01"></a>

### 演習 AQG7-A1：作用値と停留条件

- Level: A
- 狙い: 外積の符号と作用の規格化

単位座標箱で $A=2tJ\,dz,\ B=3J\,dx\wedge dy$ とする（$J$ は第1節の行列）。作用値と $F$ を求めよ。停留解か。

<!-- solution-start -->
$A\wedge A=0$ で $F=2J\,dt\wedge dz$。

$\langle J,J\rangle=1$ だから被積分形式は $6 dx\wedge dy\wedge dt\wedge dz$。

$dt$ を2回交換して先頭に出すので正符号であり、体積1より $S_{\rm BF}=6$。

しかし $F\ne0$ なので[BF作用の独立変分](#prop-aqg7-bf-variation)により停留解ではない。
<!-- solution-end -->

<a id="ex-aqg7-a02"></a>

### 演習 AQG7-A2：非可換な曲率

- Level: A
- 狙い: 行列交換子が曲率に寄与する理由

$J=E_{12}-E_{21}$、$K=E_{23}-E_{32}$、$A=J\,dx+K\,dy$ とする。曲率を求めよ。

<!-- solution-start -->
両行列は空間部分の反対称行列。

定数係数なので $dA=0$。

行列単位の積 $E_{ab}E_{cd}=\delta_{bc}E_{ad}$ より $JK=E_{13}$、$KJ=E_{31}$。

外積は $A\wedge A=(JK-KJ)dx\wedge dy$ なので、[曲率の局所構造方程式](../../../幾何系/GBG/GBG10/index.md#thm-gbg10-local-formula)から $F=(E_{13}-E_{31})dx\wedge dy\ne0$。

定数の接続でも非可換なら平坦とは限らない。
<!-- solution-end -->

<a id="ex-aqg7-a03"></a>

### 演習 AQG7-A3：境界項の符号

- Level: A
- 狙い: 独立変分と境界向き

単位座標箱で $A=0$、$B=J\,dx\wedge dy$、$a=tJ\,dz$、$b=0$ とする。$\delta S$ と境界積分を別々に求めよ。

<!-- solution-start -->
$\delta F=da=J\,dt\wedge dz$。

従って直接変分は $\int_U dx\wedge dy\wedge dt\wedge dz=1$。

$D_AB=dB=0$ なので[BF作用の独立変分](#prop-aqg7-bf-variation)の内部項は零。

境界への引き戻しは $t\,dx\wedge dy\wedge dz$ で、$t=1$ 面の誘導向きは正、$t=0$ 面は負だが係数は零。

他の面では $dx,dy,dz$ のいずれかが消える。

従って境界積分も1。
<!-- solution-end -->

<a id="ex-aqg7-a04"></a>

### 演習 AQG7-A4：シフトの重複

- Level: A
- 狙い: パラメータと実際の変化量の区別

$A=0$、$B=2xJ\,dx\wedge dz$ に対し $B$ を消す $\lambda$ を一つ求め、異なるもう一つのパラメータを作れ。

<!-- solution-start -->
$dB=2J\,dx\wedge dx\wedge dz=0$ で解である。$\lambda=-x^2J\,dz$ なら $D_A\lambda=d\lambda=-2xJ\,dx\wedge dz$。従って $B'=0$。$\chi=yJ$ を用い $\lambda'=\lambda+J\,dy$ とすると $\lambda'\ne\lambda$ だが $d(J\,dy)=0$ なので同じ変換である。[シフト対称性とパラメータの重複](#prop-aqg7-bf-shift)の具体例である。
<!-- solution-end -->

<a id="ex-aqg7-b01"></a>

### 演習 AQG7-B1：曲率があると重複が壊れる

- Level: B
- 狙い: $F=0$ の仮定を検査する

$A=xJ\,dy$ とし、A2の $K$ を用いて $\chi=K$ とする。$D_A^2\chi$ を直接求め、シフトの重複が成立するか判定せよ。

<!-- solution-start -->
$D_A\chi=[A,K]=x[J,K]dy$。

従って $d(D_A\chi)=[J,K]dx\wedge dy$。

接続との外積はどちらも $dy\wedge dy=0$ なので $D_A^2\chi=[J,K]dx\wedge dy$。

[演習 AQG7-A2](#ex-aqg7-a02)で $[J,K]=E_{13}-E_{31}\ne0$ を得た。

$F=J\,dx\wedge dy$ であり、[シフト対称性とパラメータの重複](#prop-aqg7-bf-shift)の証明で得た $D_A^2\chi=F\chi-\chi F$ と一致する。

$\lambda=0$ と $\lambda=D_A\chi$ の変化量は異なる。

曲率零という仮定が必要である。
<!-- solution-end -->

<a id="ex-aqg7-b02"></a>

### 演習 AQG7-B2：平坦接続を実際に消す

- Level: B
- 狙い: ゲージ変換とシフトの順序

開座標球上で $A=J\,dx$、$B=J\,dy\wedge dz$ とする。$g=\exp(-xJ)$ を使って解を零へ移せ。

<!-- solution-start -->
$F=dA+A\wedge A=0$。

$dB=0$ かつ $A\wedge B-B\wedge A=J^2(dx\wedge dy\wedge dz-dy\wedge dz\wedge dx)=0$。

よって $D_AB=0$。

$J^T\eta+\eta J=0$ なので、$g$ の $x$ に関する微分は $dg/dx=-Jg$、従って $d(g^T\eta g)/dx=0$ である。$x=0$ で $g=I$ なので $g^T\eta g=\eta$。恒等行列から連続な曲線でつながるため $g$ はLorentz群の恒等成分に属する。

$dg=-Jg\,dx$、$g^{-1}Jg=J$ なので $A'=J\,dx-J\,dx=0$。

$B'=J\,dy\wedge dz$。

ここから $\lambda=-yJ\,dz$ とすれば $d\lambda=-B'$、シフト後の組は $(0,0)$ になる。

[局所自明性](#thm-aqg7-local-triviality)を具体的な行列で再現した。
<!-- solution-end -->

<a id="ex-aqg7-b03"></a>

### 演習 AQG7-B3：空間曲率制約の関係を計算する

- Level: B
- 狙い: 三つの曲率制約の間の関係

可換部分 $A_1=0,\ A_2=x^1x^3J,\ A_3=0$ で $C^1,C^2,C^3$ と $D_iC^i$ を計算せよ。

<!-- solution-start -->
接続がすべて $J$ に比例するため交換子は零。

$F_{23}=\partial_2A_3-\partial_3A_2=-x^1J$、$F_{31}=0$、$F_{12}=x^3J$。

従って $C=(-x^1J,0,x^3J)$。

$D_iC^i=\partial_1(-x^1J)+\partial_3(x^3J)=-J+J=0$。

各曲率が零でなくても恒等式は成立する。

これは[局所Bianchi恒等式の座標成分](../../../幾何系/GBG/GBG11/index.md#thm-gbg11-component-bianchi)の具体例である。
<!-- solution-end -->

<a id="ex-aqg7-b04"></a>

### 演習 AQG7-B4：零波数を別扱いする

- Level: B
- 狙い: 局所計数を大域的な結論へ誤用しない

空間3次元トーラス上の周期的な線形化パラメータを考える。定数の $a_i,e^i$ は線形化した制約で消えるか。通常のゲージ変換やシフトで定数部分を消せるか。

<!-- solution-start -->
空間微分はすべて零なので $\partial_i e^i=0$、$\varepsilon^{ijk}\partial_j a_k=0$ は満たされる。

線形化ゲージ変換は $\delta a_j=\partial_j\alpha$、シフトは $\delta e^j=\varepsilon^{j\ell m}\partial_\ell\lambda_m$。

周期的関数の各偏微分の空間平均は、対応する周期の両端の値が同じなので零。

従って非零の定数部分はこれらの変換では消えない。

[非零空間波数の計数](#prop-aqg7-symbol-count)では $q>0$ を使っていた。

ここで $q=0$ とすると制約・変換の階数がともに変わる。

なお、これは線形化した周期的模型の結論で、非線形解空間全体の次元を断定するものではない。
<!-- solution-end -->

<a id="ex-aqg7-c01"></a>

### 演習 AQG7-C1：制約面の計数と四脚変分

- Level: C
- 狙い: 非制約理論の自由度消失と重力への接続

(1) 平坦背景で空間波数 $k=(0,0,q)$、$q\ne0$ とする。線形化BF制約を満たす $(a,e)$ の成分と、それを消すゲージパラメータ・シフトパラメータを求めよ。

(2) 向き適合する標準四脚 $e^0=dt,e^1=dx,e^2=dy,e^3=dz$ で $B_{ab}(e)=\epsilon_{cdab}e^c\wedge e^d/(2\kappa)$ とする。$u^0=f\,dt$、$u^1=u^2=u^3=0$ の変分による $\delta B_{01}$ と $\delta B_{23}$ を求めよ。

(3) $B$ を独立に変分する理論と、四脚を通して変分する理論で $F=0$ の結論が共通とは限らない理由を説明せよ。

<!-- solution-start -->
(1) $\partial_j=ik_j$ を[非零空間波数の計数](#prop-aqg7-symbol-count)に代入する。

ここで $i$ は虚数単位。$\varepsilon^{j\ell m}k_\ell a_m$ の三成分を展開すると

$$
iqe^3=0,\qquad (-iq a_2,iq a_1,0)=0.
$$

従って $e^3=a_1=a_2=0$ で、残りは $a_3,e^1,e^2$。

変換は $\delta a_3=iq\alpha$、$\delta e^1=-iq\lambda_2$、$\delta e^2=iq\lambda_1$。

よって $\alpha=-a_3/(iq)$、$\lambda_2=e^1/(iq)$、$\lambda_1=-e^2/(iq)$ と選べば全て零。

$\lambda_3$ は任意で変化量に寄与しない。

(2) $\epsilon_{2301}=+1$、$\epsilon_{0123}=+1$ で、交換した二項は同符号になるから $B_{01}=dy\wedge dz/\kappa$、$B_{23}=dt\wedge dx/\kappa$。従って $\delta B_{01}=0$、$\delta B_{23}=f\,dt\wedge dx/\kappa$。同じことを $\delta B_{ab}=\epsilon_{cdab}u^c\wedge e^d/\kappa$ からも得る。

(3) 独立な2形式の変分では36成分全てを選べ、[BF作用の独立変分](#prop-aqg7-bf-variation)で曲率の全成分が零となる。しかし四脚の変分は16成分から36成分への線形写像の像に限られ、任意の曲率係数と対になる補集合の2形式を自由には選べない。従って同命題の停留条件の証明を制限された作用へ移すことはできない。制限された作用の方程式は[Palatini停留条件と真空Einstein方程式](../AQG6/index.md#thm-aqg6-vacuum-equivalence)に従って求める。
<!-- solution-end -->

## 8. まとめ

非制約BF作用の二つの内部方程式、曲率の恒等式に由来するシフト、そして平坦な接続と閉じた2形式を消す局所構成が一続きにつながりました。境界・大域のデータは別に扱う必要があります。次講では四脚に由来する $B$ の制限を作用の中に組み込みます。

参考文献：J. C. Baez, [An Introduction to Spin Foam Models of Quantum Gravity and BF Theory](https://math.ucr.edu/home/baez/foam2.pdf)（BF理論の変分・対称性）。本章ではLorentz型の実行列表示を用い、局所消去と線形計数を具体的に導出しました。
