# PCP7 L長さ・第一変分・L測地線

## 1. 時間の異なる点を曲線で結ぶ

前講までに、エントロピーの下界から小さな球の体積を制御しました。ここからは、未来の基点から過去へ向かう曲線に費用を割り当て、異なる時刻の点を比較します。距離だけでなく、その間に通過した曲率も反映した量が必要です。

連結な滑らかな閉多様体 $M$ 上の滑らかな [非正規化 Ricci フロー](../../RFL/RFL1/index.md#def-rfl1-ricci-flow) を考えます。

基点の時刻を $t_0$ とし、後退時間 $\tau=t_0-t$ で計量を書き直して $g_\tau=g(t_0-\tau)$ と置きます。

対象区間は $0\le\tau\le T$、$T>0$ であり、両端まで計量は滑らかで正定値とします。閉多様体とはコンパクトで境界のない多様体です。第1変分までの局所計算と平坦な例では閉性は不要ですが、第5.1節の存在証明では閉性を使います。空間の次元を $n$ とします。

$\partial_\tau$ は空間の点を固定した時間偏微分です。$\tau=t_0-t$ より $d t/d\tau=-1$ なので、順方向の $\partial_t g=-2\operatorname{Ric}_g$ に連鎖律を適用すると

$$
\partial_\tau g_\tau=2\operatorname{Ric}_{g_\tau}.
$$

以下、内積・ノルム・勾配は添字 $\tau$ の計量で計算し、$R_\tau$ はその [スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) です。曲線の速度 $X=d\gamma/d\tau$ を使います。固定計量の曲線エネルギーと異なり、速度を測る計量は時刻ごとに変わります。

平方根時間を $s=\sqrt{\tau}$ と書きます。以下、プライムは $s$ による通常の微分（例えば $c'=dc/ds$）を表します。座標を用いる場合は各成分を微分します。

例えば平坦な直線で距離 $d$ を時間 $T$ で進む場合、初期の速度費用に小さい重みを付けると、一定速度よりも初期に速く進む経路が有利になります。この重みを $\sqrt{\tau}$ とし、同じ重みで曲率も積算するのが Perelman の構成です。

<a id="def-pcp7-l-length"></a>

<!-- formal-statement-start -->
> **定義（Perelmanの L長さ）**
>
> 滑らかな多様体 $M$ 上で滑らかな後退 Ricci フロー $g_\tau$ が $0\le\tau\le T$（$T>0$）で与えられ、$p,q\in M$ とする。
>
> 曲線 $\gamma:[0,T]\to M$ は両端が $p,q$ であり、$c(s)=\gamma(s^2)$ が $0\le s\le\sqrt T$ で連続かつ区分的滑らか（各区間の端まで滑らか）であるとする。
>
> この曲線の L長さを次の広義積分で定める。

$$
\mathcal L(\gamma)=\int_0^T\sqrt{\tau}
\left(R_\tau(\gamma(\tau))+|X(\tau)|_\tau^2\right)d\tau.
$$

> $X=d\gamma/d\tau$ は各滑らかな区間の内部で評価する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp7-l-length -->
**定義の確認**：固定標準計量の $\mathbb R$ は曲率零の Ricci フローです。

$T=1$、$\gamma(\tau)=2\sqrt{\tau}$ は $p=0,q=2$ を結び、$c(s)=2s$ は端まで滑らかです。

$\tau>0$ で $X=1/\sqrt{\tau}$ なので

$$
\mathcal L(\gamma)=\int_0^1\tau^{-1/2}d\tau
=[2\sqrt{\tau}]_0^1=2.
$$

曲線は $\tau=0$ で通常の微分可能性を持ちませんが、費用は有限です。一方、$R_\tau$ は負になり得るので L長さは一般に非負の距離ではありません。時間の進み方も費用の一部です。
<!-- definition-example-end -->

## 2. 平方根時間で原点の特異性を取り除く

$s=\sqrt{\tau}$、$S=\sqrt T$ とします。

$c(s)=\gamma(s^2)$ の速度を $U=dc/ds$ と書くと、$U=2sX$ です。

積分変数の変換によって、見かけの特異性をなくせます。

<a id="prop-pcp7-root-time"></a>

<!-- formal-statement-start -->
> **命題（平方根時間による L長さの表示）**
>
> 滑らかな後退 Ricci フロー $g_\tau$ が $[0,T]$ で与えられ、$\gamma$ は Perelmanの L長さの定義を満たすとする。
>
> $S=\sqrt T$、$c(s)=\gamma(s^2)$、$U=dc/ds$ とすると、

$$
\mathcal L(\gamma)=\int_0^S
\left(\frac12|U|_{s^2}^2+2s^2 R_{s^2}(c(s))\right)ds
$$

> が成立し、積分は有限である。
<!-- formal-statement-end -->

この式では速度の二乗に付く係数は定数です。計量と曲率の時間依存は残るので、固定計量のエネルギーそのものではありません。

<!-- proof-start -->
### 証明

まず $0<\epsilon<T$ から $T$ まで積分します。

$\tau=s^2$ より $d\tau=2s\,ds$、連鎖律で $X=U/(2s)$ です。

したがって

$$
\begin{aligned}
\int_\epsilon^T\sqrt{\tau}|X|_\tau^2\,d\tau
&=\int_{\sqrt\epsilon}^S
s\frac{|U|_{s^2}^2}{4s^2}\,2s\,ds\\
&=\frac12\int_{\sqrt\epsilon}^S |U|_{s^2}^2\,ds.
\end{aligned}
$$

曲率項は

$$
\int_\epsilon^T\sqrt{\tau}R_\tau(\gamma(\tau))d\tau
=\int_{\sqrt\epsilon}^S2s^2 R_{s^2}(c(s))ds.
$$

有限個の滑らかな区間の閉区間上では $U$ は有界で、計量と曲率も曲線のコンパクトな像と時間区間上で連続です。右辺の二つの被積分関数は区分的連続かつ有界なので $\epsilon\downarrow0$ の極限が存在し、所望の式を得ます。
<!-- proof-end -->

例えば先ほどの $c(s)=2s$ では、右辺は $\int_0^1 2\,ds=2$ です。同じ端点を結ぶ $\gamma(\tau)=2\tau$ の L長さは $4\int_0^1\sqrt\tau\,d\tau=8/3$ であり、平方根時間での一定速度の方が小さくなります。

## 3. 変動する計量の下で第一変分を計算する

[曲線の変分](../../GEO/GEO17/index.md#def-geo17-variation) と同じく、曲線をパラメータ $h$ で動かします。今回は平方根時間で滑らかな族 $c_h(s)$ を取り、$c_0=c$ とします。変分ベクトル場は $Y=\partial_h c_h|_{h=0}$ です。時刻は変分しません。

$D_s$ は $g_{s^2}$ の [Levi-Civita 接続](../../GEO/GEO13/index.md#def-geo13-levi-civita) による [曲線に沿う共変微分](../../GEO/GEO13/index.md#def-geo13-curve-covariant-derivative) です。時間依存する接続を使うとは、各 $s$ でその時刻の Christoffel 係数を用いてベクトル場を微分することです。具体的には局所座標で

$$
(D_sY)^i=\frac{dY^i}{ds}
+\Gamma^i_{jk}(g_{s^2})U^jY^k
$$

と書き、添字 $j,k$ は $1,\ldots,n$ の総和を取ります。

$D_\tau$ も同様に $g_\tau$ を用います。$D_h$ は $s$ を固定して $c_h(s)$ の $h$ 方向に同じ時刻の接続で微分する演算です。$\partial_k$ は時間を固定した第 $k$ 空間座標の偏微分を表します。

$\operatorname{Ric}_\tau^\sharp(U)$ は余ベクトル $\operatorname{Ric}_{g_\tau}(U,\cdot)$ に [sharp 同型](../../GEO/GEO12/index.md#def-geo12-musical) を適用したベクトルです。任意の $Y$ に対して

$$
\langle\operatorname{Ric}_\tau^\sharp(U),Y\rangle_\tau
=\operatorname{Ric}_{g_\tau}(U,Y).
$$

座標基底 $\partial_i$ で $g_{ij}=\langle\partial_i,\partial_j\rangle_\tau$、逆計量を $(g^{ij})$ と書けば、成分は $g^{ij}\operatorname{Ric}_{jk}U^k$ です。$\nabla R_\tau$ は空間変数に関する [勾配](../../GEO/GEO12/index.md#def-geo12-gradient) であり、時間微分ではありません。

固定計量なら内積の微分は二項ですが、ここでは計量の時間微分を加えます。

<a id="prop-pcp7-moving-product"></a>

<!-- formal-statement-start -->
> **命題（後退 Ricci フロー上の内積の微分）**
>
> 滑らかな後退 Ricci フロー $g_\tau$ 上の滑らかな曲線 $c(s)$ とそれに沿う滑らかなベクトル場 $A(s),B(s)$ を取る。
>
> 計量は $g_{s^2}$、共変微分 $D_s$ はその時刻の Levi-Civita 接続を用いる。
>
> このとき

$$
\frac{d}{ds}\langle A,B\rangle_{s^2}
=\langle D_sA,B\rangle_{s^2}
+\langle A,D_sB\rangle_{s^2}
+4s\operatorname{Ric}_{s^2}(A,B).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

座標で $\langle A,B\rangle_{s^2}=g_{ij}(c(s),s^2)A^iB^j$ と書きます。$U=dc/ds$ とすると積の微分と連鎖律により

$$
\begin{aligned}
\frac{d}{ds}\langle A,B\rangle_{s^2}
&=g_{ij}\frac{dA^i}{ds}B^j
+g_{ij}A^i\frac{dB^j}{ds}\\
&\quad+U^k\partial_k g_{ij} A^iB^j
+2s(\partial_\tau g_{ij})A^iB^j.
\end{aligned}
$$

[計量両立性](../../GEO/GEO13/index.md#def-geo13-metric-compatibility) は各固定時刻で

$$
\partial_k g_{ij}=\Gamma^m_{ki}g_{mj}
+\Gamma^m_{kj}g_{im}
$$

を意味します。この式を第三項へ代入し、総和の添字を入れ替えると

$$
\begin{aligned}
&g_{ij}\left(\frac{dA^i}{ds}+\Gamma^i_{km}U^kA^m\right)B^j\\
&\quad+g_{ij}A^i\left(\frac{dB^j}{ds}+\Gamma^j_{km}U^kB^m\right)\\
&=\langle D_sA,B\rangle_{s^2}+\langle A,D_sB\rangle_{s^2}.
\end{aligned}
$$

最後の項は後退 Ricci フローの式より $4s\operatorname{Ric}_{s^2}(A,B)$ です。
<!-- proof-end -->

例えば丸い球面の計量 $g_\tau=(a+2\tau)g_{\rm unit}$（$a>0$）を考えます。

固定点で単位球面計量に関する長さ1のベクトル $A=B$ を時間に依存させず取ると、内積は $a+2s^2$、微分は $4s$ です。

[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) により、倍率 $a+2\tau$ の二次元球面では断面曲率が $1/(a+2\tau)$ なので $\operatorname{Ric}_{g_\tau}=g_{\rm unit}$ です。従って $\partial_\tau g_\tau=2g_{\rm unit}=2\operatorname{Ric}_{g_\tau}$ を満たし、命題の最終項も $4s$ です。

<a id="thm-pcp7-first-variation"></a>

<!-- formal-statement-start -->
> **定理（L長さの第一変分公式）**
>
> 滑らかな後退 Ricci フロー $g_\tau$ が $0\le\tau\le T$ で与えられているとする。
>
> $S=\sqrt T$ とし、$c_h:[0,S]\to M$ は $h,s$ について端まで滑らかな曲線族とする。
>
> $c=c_0$、$U=dc/ds$、$Y=\partial_h c_h|_{h=0}$、$\gamma_h(\tau)=c_h(\sqrt\tau)$ と置く。
>
> 内積・勾配・共変微分は $g_{s^2}$ によるものとする。
>
> このとき

$$
\begin{aligned}
\left.\frac{d}{dh}\mathcal L(\gamma_h)\right|_{h=0}
&=[\langle U,Y\rangle_{s^2}]_0^S\\
&\quad+\int_0^S\langle
2s^2\nabla R_{s^2}
-D_sU-4s\operatorname{Ric}_{s^2}^\sharp(U),Y
\rangle_{s^2}ds .
\end{aligned}
$$
<!-- formal-statement-end -->

証明の核心は、速度の変分を $D_sY$ に交換してから部分積分することです。計量の微分があるため、固定計量の場合にはなかった Ricci 曲率の項が出ます。

<!-- proof-start -->
### 証明

[平方根時間による L長さの表示](#prop-pcp7-root-time) を各 $h$ に適用します。コンパクトな時間区間上の滑らかな被積分関数を微分するので積分と $h$ 微分を交換できます。時刻 $s$ を固定すれば計量そのものは $h$ に依存しません。

$U_h=\partial_s c_h$ とすると、計量両立性と [変分方向と曲線方向の共変微分の交換](../../GEO/GEO17/index.md#lem-geo17-variation-commutation) の第一式（各時刻で接続の捩率が零）により

$$
\left.\partial_h\frac12|U_h|_{s^2}^2\right|_{h=0}
=\langle D_h U_h|_{h=0},U\rangle_{s^2}
=\langle D_sY,U\rangle_{s^2}.
$$

交換に時間微分の補正がないのは、$D_hU_h$ と $D_s(\partial_hc_h)$ の座標式に同じ $\Gamma^i_{jk}$ が現れ、下二添字が対称だからです。

[勾配の定義](../../GEO/GEO12/index.md#def-geo12-gradient) により曲率項は

$$
\left.\partial_h(2s^2 R_{s^2}(c_h))\right|_{h=0}
=2s^2\langle\nabla R_{s^2},Y\rangle_{s^2}.
$$

これらを積分し、[後退 Ricci フロー上の内積の微分](#prop-pcp7-moving-product) を $A=U,B=Y$ に適用します。

$$
\begin{aligned}
\langle U,D_sY\rangle_{s^2}
&=\frac{d}{ds}\langle U,Y\rangle_{s^2}
-\langle D_sU,Y\rangle_{s^2}\\
&\quad-4s\operatorname{Ric}_{s^2}(U,Y).
\end{aligned}
$$

積分の第一項は境界項となり、残り二項と曲率の変分をまとめれば結論です。区間の原点でも $U,Y$ は滑らかなので境界項に意味があります。
<!-- proof-end -->

$\tau>0$ で同じ公式を書き直します。$\delta\mathcal L$ は $h=0$ における費用の導関数です。同じ時刻の接続を使うので、座標で $dX^i/ds=2s\,dX^i/d\tau$ と $U^j=2sX^j$ を共変微分の式に代入すると $D_sX=2sD_\tau X$ となります。$U=2sX$ と積の微分から

$$
D_sU=2X+4s^2D_\tau X.
$$

積分内部のベクトルを $\tau$ で表すと

$$
2\tau\nabla R_\tau-2X-4\tau D_\tau X
-8\tau\operatorname{Ric}_\tau^\sharp(X)
$$

です。$ds=d\tau/(2\sqrt{\tau})$ は正の時刻に限って用い、下端を $\epsilon>0$ としてから極限を取ります。従って第一変分は次の形にもなります。

$$
\begin{aligned}
\delta\mathcal L
&=[2\sqrt{\tau}\langle X,Y\rangle_\tau]_0^T\\
&\quad+\int_0^T\sqrt{\tau}\langle
\nabla R_\tau-2D_\tau X
-4\operatorname{Ric}_\tau^\sharp(X)-X/\tau,Y\rangle_\tau d\tau .
\end{aligned}
$$

ここで $Y$ は平方根時間の変分場を $\tau$ で表示したものです。

積分内の $D_\tau X$ と $X/\tau$ は別々には原点で積分できないことがあります。

これらを一緒に評価する必要があり、正当化は上の滑らかな $s$ 表示によります。

下端の境界項は $U(0)$ と $Y(0)$ の内積であって、速度の発散を無視して零と置くものではありません。

基点 $p$ を固定した変分なら $Y(0)=0$ なので消えます。

## 4. 停留曲線の方程式

固定端点で費用を一次まで変えない曲線を求めます。[曲線の変分](../../GEO/GEO17/index.md#def-geo17-variation) のうち、全ての $h$ で $c_h(0)=p$、$c_h(S)=q$ となるものが固定端点変分です。$Y(0)=Y(S)=0$ なので [第一変分公式](#thm-pcp7-first-variation) の境界項が消えます。任意のこのような変分に対して費用の導関数が零になることを停留性と呼びます。

<a id="def-pcp7-l-geodesic"></a>

<!-- formal-statement-start -->
> **定義（L測地線）**
>
> 滑らかな後退 Ricci フロー $g_\tau$ が $0\le\tau\le T$ で与えられているとする。
>
> $T>0$ とし、許容曲線 $\gamma:[0,T]\to M$ を取る。
>
> 平方根時間表示

$$
c(s)=\gamma(s^2),\qquad 0\le s\le\sqrt T
$$

> が両端まで滑らかとする。
>
> 任意の滑らかな固定端点変分に対して L長さの第一変分が零となるとき、$\gamma$ を L測地線という。
<!-- formal-statement-end -->

<a id="thm-pcp7-l-geodesic"></a>

<!-- formal-statement-start -->
> **定理（L測地線方程式）**
>
> 滑らかな後退 Ricci フロー $g_\tau$ 上の曲線 $\gamma$ に対して $c(s)=\gamma(s^2)$ は $[0,\sqrt T]$ で滑らかとし、$U=dc/ds$ とする。
>
> $\gamma$ が L測地線であるための必要十分条件は

$$
D_sU+4s\operatorname{Ric}_{s^2}^\sharp(U)
-2s^2\nabla R_{s^2}=0
$$

> が成り立つことである。$\tau>0$ で $X=d\gamma/d\tau$ を用いれば同値な式は

$$
D_\tau X+2\operatorname{Ric}_\tau^\sharp(X)
+\frac{1}{2\tau}X-\frac12\nabla R_\tau=0
$$

> である。
<!-- formal-statement-end -->

最小曲線は固定端点の変分で停留するので、この式を満たすはずです。逆に方程式の解であることだけでは大域的な最小性は保証されません。

<!-- proof-start -->
### 証明

[第一変分公式](#thm-pcp7-first-variation) で両端を固定すると境界項は零です。積分内のベクトルを $Z=2s^2\nabla R_{s^2}-D_sU-4s\operatorname{Ric}^\sharp_{s^2}(U)$ と置きます。$Z=0$ なら全ての固定端点変分で第一変分は零です。

逆に、ある内点 $s_0$ で $Z(s_0)\ne0$ とします。

その近傍に台を持ち $s_0$ で正になる非負滑らかな関数 $\chi$ を取り、$Y=\chi Z$ を選びます。

固定計量 $g_0$ の [指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) によって $c_h(s)=\exp^{g_0}_{c(s)}(hY(s))$ とすれば、十分小さい $h$ で全区間に定義され、端点を保つ変分を得ます。

コンパクト区間上で $Y$ が有界なため、一様に小さい $h$ を取れます。

[指数写像の原点での微分](../../GEO/GEO14/index.md#prop-geo14-exp-smooth-origin) は恒等写像なので変分場は $Y$ です。

この変分の第一変分は

$$
\int_0^S\chi(s)|Z(s)|_{s^2}^2ds>0
$$

となり停留性に矛盾します。従って内点で $Z=0$、連続性により両端でも零です。

$\tau>0$ では $D_sU=2X+4\tau D_\tau X$、$4s\operatorname{Ric}^\sharp(U)=8\tau\operatorname{Ric}^\sharp(X)$ です。

これらと $s^2=\tau$ を最初の方程式へ入れて $4\tau$ で割ると第二式を得ます。

逆方向は同じ変形を戻し、連続性により $s=0$ まで延長します。
<!-- proof-end -->

<!-- definition-example-start: def-pcp7-l-geodesic -->
**定義の確認**：平坦な Euclid 空間では $\operatorname{Ric}=0$、$R=0$、$D_sU=dU/ds$ です。

任意の $p,v$ に対して $c(s)=p+sv$ は端まで滑らかで $dU/ds=0$。

[L測地線方程式](#thm-pcp7-l-geodesic) により全ての固定端点変分で第一変分が零なので、$\gamma(\tau)=p+\sqrt{\tau}v$ は L測地線です。

$v\ne0$ なら $X=v/(2\sqrt\tau)$ は発散しますが、$\sqrt\tau X=v/2$ は有限です。
<!-- definition-example-end -->

平方根時間の方程式は原点でも通常の二階常微分方程式です。初期データは $c(0)=p$ と $U(0)=2v$、すなわち $\lim_{\tau\downarrow0}\sqrt\tau X=v$ で指定できます。局所座標の加速度について解けば滑らかな右辺を持つ一階連立系となります。ここでいう初速度は $\tau$ の通常の微分とは違います。

## 5. 最小費用と規格化

曲線を一本選んで費用を計算するだけでは点の比較に使いにくいので、基点から終点までの全ての [L長さの定義](#def-pcp7-l-length) を満たす曲線（許容曲線）で下限を取ります。さらに平坦熱核の指数と一致する規格化を導入します。

<a id="def-pcp7-reduced-distance"></a>

<!-- formal-statement-start -->
> **定義（Perelmanの簡約距離）**
>
> 連結な多様体上で滑らかな後退 Ricci フロー $g_\tau$ が $[0,T]$ に与えられ、基点 $p$ を固定する。
>
> スカラー曲率は全時空間で下に有界とする。
>
> $0<\tau\le T$ と $q\in M$ に対し、$L(q,\tau)$ を $p$ から時刻 $\tau$ の $q$ までの許容曲線の L長さの下限とする。
>
> 簡約距離（reduced distance）を

$$
l(q,\tau)=\frac{L(q,\tau)}{2\sqrt\tau}
$$

> と定める。
<!-- formal-statement-end -->

閉多様体上では曲率の絶対値が一様に有界なので、定義の下界条件を満たします。一般にも曲率の下界を $-K$ とすれば、速度項が非負であることから費用は $-2K\tau^{3/2}/3$ 以上です。連結性から端点を結ぶ区分的滑らかな曲線があるので有限な上界も持ちます。

<a id="prop-pcp7-flat-distance"></a>

<!-- formal-statement-start -->
> **命題（平坦 Euclid 空間の簡約距離）**
>
> 固定標準計量を持つ $\mathbb R^n$ の Ricci フローについても同じ許容曲線と下限で $L,l$ を定める。任意の $p,q\in\mathbb R^n$、$T>0$ について唯一の最小曲線は

$$
\gamma(\tau)=p+\sqrt{\tau/T}(q-p),
\qquad 0\le\tau\le T
$$

> であり、その費用と簡約距離は

$$
L(q,T)=\frac{|q-p|^2}{2\sqrt T},
\qquad
l(q,T)=\frac{|q-p|^2}{4T}.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$S=\sqrt T$ とし、[平方根時間による表示](#prop-pcp7-root-time) を使うと $\mathcal L=\frac12\int_0^S|c'|^2 ds$ です。$w=(q-p)/S$ と置き、速度の差の二乗を積分します。

$$
\begin{aligned}
\int_0^S|c'-w|^2ds
&=\int_0^S|c'|^2ds
-2\langle w,q-p\rangle+S|w|^2\\
&=\int_0^S|c'|^2ds-S|w|^2 .
\end{aligned}
$$

左辺が非負なので $\mathcal L\ge |q-p|^2/(2S)$ です。

等号成立には各滑らかな区間で $c'=w$ が必要です。

曲線の連続性と $c(0)=p$ から $c(s)=p+sw$ に限られます。

この曲線は許容されるので下限を達成します。

最後に $2S$ で割ると $l=|q-p|^2/(4T)$ を得ます。
<!-- proof-end -->

<!-- definition-example-start: def-pcp7-reduced-distance -->
**定義の確認**：連結な固定平坦 Euclid 空間ではスカラー曲率は零であり下界条件を満たします。例えば $p=(0,0),q=(3,4),T=4$ とすると、$c(s)=(3s/2,2s)$ は $0\le s\le2$ で滑らかで両端は $p,q$ です。[平坦 Euclid 空間の簡約距離](#prop-pcp7-flat-distance) の平方完成は他の許容曲線の費用がこれより小さくないことを示しており、費用は $25/4$ です。

規格化分母は $4$ なので $l=25/16$ となります。

閉多様体の例として、長さ $2\pi$ の平坦な円で $p=0,q=\pi$ を取ると、二つの向きに最小曲線が存在します。

平坦円を実数の角度座標を $2\pi$ ごとに同一視した空間と考えます。始点の角度を $0$ に固定し、曲線に沿って連続に角度を選ぶと終点は $\pi+2k\pi$（$k$ は整数）です。角度を局所的に選べる区間を順につないで $2\pi$ の整数倍を調整すれば持ち上げが得られ、角度の速度の二乗は円上の速度の二乗と一致します。[平坦 Euclid 空間の簡約距離](#prop-pcp7-flat-distance) を各終点の角度に適用すると、最小費用は $(\pi+2k\pi)^2/(2\sqrt T)$ です。

$k=0,-1$ が同じ最小値を与えます。

下限は $\pi^2/(2\sqrt T)$、簡約距離は $\pi^2/(4T)$ です。
<!-- definition-example-end -->

[PCP1 の対数密度](../PCP1/index.md#def-pcp1-log-density) を平坦熱核 $(4\pi T)^{-n/2}e^{-|q-p|^2/(4T)}$ に適用した例でも、指数の負号を除いた量として $|q-p|^2/(4T)$ が現れました。この一致が後で $e^{-l}$ を使う動機になります。一般のフローで対数密度と簡約距離が等しいという意味ではありません。

### 5.1 閉多様体上で最小曲線を得る

平坦な例では最小曲線を直接書けました。一般のフローでは、費用が下限に近づく曲線の列から極限を作ります。閉多様体であることは曲線が遠方へ逃げないために働き、速度の二乗項は短時間で大きく移動することを防ぎます。

<a id="thm-pcp7-minimizer"></a>

<!-- formal-statement-start -->
> **定理（閉多様体上の最小 L測地線の存在）**
>
> 連結な滑らかな閉多様体上で滑らかな後退 Ricci フローが $0\le\tau\le T$（$T>0$）に与えられているとする。
>
> 任意の二点 $p,q$ に対し、時刻 $0$ の $p$ から時刻 $T$ の $q$ への L長さの下限を達成する曲線が存在する。
>
> 平方根時間で両端まで滑らかであり、L測地線方程式を満たす。
<!-- formal-statement-end -->

以下の証明では、平方根時間で速度を二乗積分できる曲線まで一度対象を広げます。座標上の絶対連続曲線とは、各成分が可積分関数の不定積分と定数の和で表される曲線です。この可積分関数はほとんど至る所でその成分の導関数になります。多様体上では有限個の座標区間に分けてこの条件を確認します。導関数が二乗可積分であれば、[平方根時間による表示](#prop-pcp7-root-time) の右辺を費用として定義できます。最後に最小曲線が滑らかであることを示し、元の許容曲線に戻します。

<!-- proof-start -->
### 証明

**曲線列の一様収束。** $S=\sqrt T$ とし、$g_0$ による距離を $d_0$ と書きます。

コンパクト性と計量の正定値性から、ある $m>0$ について全時空間で $g_{s^2}\ge m g_0$ です。

実際、$g_0$ の単位接ベクトル上で $g_{s^2}(v,v)$ は正の連続関数であり、その定義域はコンパクトです。

曲率も有界です。

拡張した絶対連続曲線の集合で費用の下限を取り、下限に近づく列を $c_j$ とします。曲率の下界と非負の速度項により下限は有限です。この列の費用は上から有界なので、ある有限な $C$ に対して

$$
\int_0^S |c'_j|_0^2 ds\le C
$$

が成り立ちます。例えば曲率の絶対値を $K$ 以下、費用を $B$ 以下とすれば $C=2(B+2KS^3/3)/m$ で十分です。任意の $0\le u<v\le S$ について、[距離の定義](../../GEO/GEO12/index.md#def-geo12-distance) と [Cauchy–Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)により

$$
d_0(c_j(u),c_j(v))
\le\int_u^v|c'_j|_0 ds
\le\sqrt{C(v-u)}.
$$

絶対連続曲線にも最初の距離評価を使えます。有限個の座標部分に分け、各座標で曲線を折れ線で近似すると、座標速度は小区間上の平均速度であり、分割幅を零へ近づけると $L^2$ で元の速度へ収束します（連続関数の一様近似と平均作用素の $L^2$ 縮小性から従います）。曲線も一様収束し、計量係数も一様収束するので長さ積分が収束します。折れ線は端点を保つ区分的滑らかな曲線です。距離の定義で比較し、極限を取れば上の評価が成立します。

この評価は $j$ に依存しません。

有理時刻と両端点からなる可算稠密集合を取り、各時刻で $M$ のコンパクト性による収束部分列を順次抽出し、対角部分列を取ります。

任意の小さい $\delta>0$ に対して有限個の稠密集合の点で区間を $\delta$ 以内に覆えます。

それらの点での Cauchy 性と上の評価により、任意の時刻での二曲線間距離は有限点での最大距離に $2\sqrt{C\delta}$ を加えた値以下です。

従って一様 Cauchy 列となり、コンパクトな $M$ への連続曲線 $c$ に一様収束します。

両端点は保存されます。

**費用の下界と極限。** 上で選んだ列の一様収束部分列について、速度の弱収束を調べます。

$c$ の像を局所座標で覆い、時間区間を有限個に分割して、それぞれの小区間では $c$ と十分大きな $j$ の $c_j$ が同じ座標のコンパクト部分に入るようにします。

これは $c$ の連続性と一様収束によります。

一つの小区間 $I=[u,v]$ で座標を $x_j(s),x(s)$ とします。

[Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) の座標行列は $G_0(x)=(g_{0,ab}(x))$ であり、座標速度 $x_j'=dx_j/ds$ に対して

$$
|c'_j|_0^2
=\sum_{a,b=1}^n g_{0,ab}(x_j)x_j'{}^a x_j'{}^b
=x_j'{}^T G_0(x_j)x_j'.
$$

座標領域のコンパクト部分と Euclid 単位球面上で $v^TG_0(x)v$ は正の連続関数なので、ある $\lambda>0$ について $v^TG_0(x)v\ge\lambda|v|^2$ です。従って

$$
\int_I |x_j'|^2ds\le C/\lambda.
$$

ここで $L^2(I;\mathbb R^n)$ は二乗可積分なベクトル値関数の Hilbert 空間で、内積は $\int_I f\cdot h\,ds$ です。弱収束とは任意の $h$ に対するこの内積が収束することです（速度の二乗積分そのものの収束ではありません）。そこで弱収束部分列を取ります。

ここでは Hilbert 空間の有界列について、閉線形包の可算正規直交基底に関する各係数を対角抽出すればよいです。

有限個の係数の二乗和は元のノルム上界の二乗以下なので、極限係数も二乗総和が有限となり、Hilbert 空間の完備性から極限ベクトル $w$ が得られます。

任意の試験ベクトルを有限個の基底で近似し、[Cauchy–Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)で残差を一様に抑えると内積が収束します。

これが必要な弱収束です。

区間が有限個なので全区間に共通の部分列を選べます。

絶対連続性から $x_j(s)-x_j(u)=\int_u^s x_j'(r)dr$ です。弱収束で試験関数に区間 $[u,s]$ の指示関数を選び、左辺は一様収束で極限を取ると

$$
x(s)-x(u)=\int_u^s w(r)dr.
$$

従って極限曲線は絶対連続で $x'=w$ です。

計量行列を $G_j(s)=G(x_j(s),s^2)$、$G(s)=G(x(s),s^2)$ と書きます。一様収束と係数の連続性から $G_j\to G$ は一様です。速度の二乗積分が一様有界なので

$$
\left|\int_I x_j'{}^T(G_j-G)x_j'\,ds\right|
\le\sup_I\|G_j-G\|\int_I |x_j'|^2ds\longrightarrow0.
$$

さらに $G$ は正定値なので

$$
0\le\int_I(x_j'-w)^T G(x_j'-w)ds.
$$

右辺を展開した交差項は弱収束により $\int_I w^TGw\,ds$ に収束します（$Gw$ は二乗可積分）。よって

$$
\int_I w^TGw\,ds\le\liminf_j\int_I x_j'{}^TG_j x_j'\,ds.
$$

有限区間の和でもこの下側評価が成立し、曲率項は一様収束で積分が収束します。従って $c$ の費用は最小化列の費用の極限以下です。この極限は拡張した集合での下限であり、$c$ 自身もその集合に属するので逆向きの不等式も成り立ち、下限を達成します。

**滑らかさ。** 局所座標の開区間で曲線を $x+h\eta$ と変分し、$\eta$ は区間内部に台を持つ滑らかなベクトル値関数とします。$h$ を十分小さく取ると座標域内に留まり、端点を保存します。費用密度は

$$
F(s,x,x')=\tfrac12g_{ij}(x,s^2)x'^ix'^j+2s^2R(x,s^2).
$$

係数とその微分はコンパクトな座標部分上で有界、$x'$ は二乗可積分です。従って差商は可積分関数で抑えられ、積分と変分微分を交換できます。最小性により各座標成分 $k$ について

$$
\int_I (P_k\eta'^k+Q_k\eta^k)ds=0,
$$

ただし

$$
P_k=g_{ki}x'^i,\qquad
Q_k=\tfrac12\partial_k g_{ij}x'^ix'^j+2s^2\partial_k R.
$$

ここでは $k$ を固定した成分ごとの式を考え、他の成分の試験関数を零とします。可積分関数 $P_k$ の弱微分が $Q_k$ であるとは、任意のコンパクト台を持つ滑らかな実数値試験関数 $\eta^k$ に対し

$$
-\int_I P_k\frac{d\eta^k}{ds}\,ds
=\int_I Q_k\eta^k\,ds
$$

となることです。この符号は通常の部分積分で境界項を消した場合と一致します。

$Q_k$ は可積分です。

$\int_u^s Q_k(r)dr$ を $P_k$ から引くと弱微分が零なので、差はほとんど至る所で定数です。

実際、積分が零の任意の滑らかなコンパクト台付き試験関数はコンパクト台を持つ原始関数の導関数です。差を $H$ と書き、積分が1の固定試験関数 $\rho$ を取ります。任意の試験関数 $\psi$ に対して $\psi-\rho\int_I\psi$ の積分は零なので

$$
\int_I H\psi\,ds
=\left(\int_I H\rho\,ds\right)\int_I\psi\,ds.
$$

従って $H$ は試験関数との積分で定数 $\int_I H\rho\,ds$ と一致します。両者の差を $J$ とすると、任意の内部小区間 $[\alpha,\beta]$ の指示関数を値が $0$ 以上 $1$ 以下の滑らかなコンパクト台付き関数でほとんど至る所近似できます。$|J|$ が可積分なので極限を取り $\int_\alpha^\beta J\,ds=0$ を得ます。従って $J$ の不定積分は定数であり、その導関数 $J$ はほとんど至る所で零です。

従って $P_k$ は絶対連続な代表を持ちます。

逆行列 $G^{-1}$ は曲線上で連続なので $x'=G^{-1}P$ は連続な代表を持ち、絶対連続性から $x$ は一階連続微分可能です。

ここで $Q$ も連続となるので $P$ は一階連続微分可能となり、再び $x'=G^{-1}P$ を用いると $x$ は二階連続微分可能です。

係数は滑らかなのでこの操作を繰り返すと $x$ は滑らかになります。

両端の近くでも $Q$ が可積分なので $P$ の積分表示は端まで連続に延長され、同じ反復により片側の微分が全階数で存在します。

以上で最小曲線は平方根時間で端まで滑らかです。従って最初の許容曲線集合にも属し、元の L長さの下限も達成します。[L測地線方程式](#thm-pcp7-l-geodesic) により最小曲線は停留曲線の方程式を満たします。
<!-- proof-end -->

存在は一意性や終点に関する滑らかな依存までは保証しません。先ほどの円の二つの最小曲線は、この区別を示す例です。

### 5.2 終点を動かして勾配を得る

<a id="prop-pcp7-endpoint"></a>

<!-- formal-statement-start -->
> **命題（最小 L長さの終点微分）**
>
> 滑らかな後退 Ricci フロー $g_\tau$ と基点 $p$、終端時刻 $T>0$ を固定する。
>
> 点 $q$ の近傍で、各終点 $z$ に対して L長さの下限を達成する曲線 $\gamma_z$ があり、$c_z(s)=\gamma_z(s^2)$ は $z,s$ に関して滑らかと仮定する。
>
> $X=d\gamma_q/d\tau$ とすると $L(\cdot,T),l(\cdot,T)$ はその近傍で滑らかで

$$
\nabla L(q,T)=2\sqrt T X(T),
\qquad \nabla l(q,T)=X(T)
$$

> が成り立つ。勾配は終端計量 $g_T$ による。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

任意の終点接ベクトル $V\in T_qM$ を取り、$z(0)=q,z'(0)=V$ となる滑らかな点の族 $z(h)$ を取ります。

仮定から $c_h=c_{z(h)}$ は滑らかな変分で、変分場は $Y(0)=0,Y(S)=V$ を満たします。

各曲線の費用が下限なので、平方根時間の曲線が滑らかな限り、固定端点変分で第一変分が零です。

[L測地線方程式](#thm-pcp7-l-geodesic) により積分項が消えます。

[第一変分公式](#thm-pcp7-first-variation) をこの変分に適用すると

$$
dL(q,T)[V]=\langle U(S),V\rangle_T
=2\sqrt T\langle X(T),V\rangle_T.
$$

左辺の $dL(q,T)[V]$ は $T$ を固定して終点を速度 $V$ で動かした方向微分です。曲線族の滑らかさと [平方根時間による表示](#prop-pcp7-root-time) により被積分関数は滑らかで、コンパクトな時間区間で任意の終点微分を積分と交換できるので、費用 $L(\cdot,T)$ 自体も滑らかです。[勾配の定義](../../GEO/GEO12/index.md#def-geo12-gradient) と $V$ の任意性により最初の勾配公式が成立します。$T$ は固定なので $2\sqrt T$ で割れば第二式です。
<!-- proof-end -->

平坦 Euclid 模型では [平坦 Euclid 空間の簡約距離](#prop-pcp7-flat-distance) を微分すると $\nabla l=(q-p)/(2T)$ です。最小曲線の終端速度も $(q-p)/(2T)$ で一致します。上の円の対蹠点の例では最小曲線の選択が切り替わり、簡約距離の左右微分は符号が異なります。したがって、終点について滑らかな最小曲線族が存在するという仮定は重要です。対蹠点では [最小 L長さの終点微分](#prop-pcp7-endpoint) の仮定が成立しません。

## 6. 演習

<a id="ex-pcp7-a01"></a>
### PCP7-A01 原点での積分可能性

- Level: A

固定平坦な直線で $T=1$、$\gamma(\tau)=3\sqrt\tau$ の L長さを二つの時間変数で求めよ。

<!-- solution-start -->
$R=0$、$\tau>0$ で $X=3/(2\sqrt\tau)$ です。[L長さ](#def-pcp7-l-length) の速度項は $9/(4\sqrt\tau)$ なので

$$
\mathcal L=\lim_{\epsilon\downarrow0}
\frac94[2\sqrt\tau]_\epsilon^1=\frac92.
$$

$c(s)=3s$ は端まで滑らかで、$U=3$。[平方根時間による表示](#prop-pcp7-root-time) では $\int_0^1 9/2\,ds=9/2$ です。二つの表示は一致します。
<!-- solution-end -->

<a id="ex-pcp7-a02"></a>
### PCP7-A02 時間の割り振り

- Level: A

固定平坦な直線で $T=4$、$p=0,q=4$ とする。$\gamma_1(\tau)=\tau$、$\gamma_2(\tau)=2\sqrt\tau$ の L長さを比較せよ。

<!-- solution-start -->
両者は同じ端点を持ち、平方根時間の曲線は $s^2$ と $2s$ で滑らかです。$R=0$ なので [平方根時間による表示](#prop-pcp7-root-time) を使います。

$$
\mathcal L(\gamma_1)=\frac12\int_0^2(2s)^2ds
=\frac{16}{3}.
$$

$$
\mathcal L(\gamma_2)=\frac12\int_0^2 2^2ds=4.
$$

よって $\gamma_2$ の方が小さいです。同じ距離でも時刻ごとの速度の配分が費用を変えます。
<!-- solution-end -->

<a id="ex-pcp7-a03"></a>
### PCP7-A03 動く計量の積の微分

- Level: A

単位二次元球面の計量を $g_{\rm unit}$ とし、$g_\tau=(3+2\tau)g_{\rm unit}$ とする。

固定点で $g_{\rm unit}$ に関する単位ベクトル $e$ を取り、$A(s)=se,B(s)=e$ とする。

内積の微分を直接計算し、後退フローの公式と照合せよ。

<!-- solution-start -->
[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) により $\operatorname{Ric}_{g_\tau}=g_{\rm unit}$ であり、後退フローの式を満たします。直接計算では

$$
\langle A,B\rangle_{s^2}=s(3+2s^2),
\qquad \frac{d}{ds}\langle A,B\rangle_{s^2}=3+6s^2.
$$

曲線は定点なので接続の座標補正は零、$D_sA=e,D_sB=0$ です。[内積の微分](#prop-pcp7-moving-product) の右辺は

$$
(3+2s^2)+0+4s\cdot s=3+6s^2.
$$

時間依存の補正項が必要なことが分かります。
<!-- solution-end -->

<a id="ex-pcp7-a04"></a>
### PCP7-A04 平坦模型の終点速度

- Level: A

固定標準計量の $\mathbb R^2$ で $p=(1,0),q=(5,2),T=2$ とする。最小 L長さ、簡約距離、最小曲線の終端速度を求めよ。

<!-- solution-start -->
$q-p=(4,2)$、$|q-p|^2=16+4=20$ です。[平坦 Euclid 空間の簡約距離](#prop-pcp7-flat-distance) に代入すると

$$
L(q,2)=\frac{20}{2\sqrt2}=5\sqrt2,
\qquad l(q,2)=\frac{20}{8}=\frac52.
$$

最小曲線は $\gamma(\tau)=p+\sqrt{\tau/2}(4,2)$ なので

$$
X(\tau)=\frac{(4,2)}{2\sqrt{2\tau}},
\qquad X(2)=(1,1/2).
$$

$T=2$ を固定して [平坦 Euclid 空間の簡約距離](#prop-pcp7-flat-distance) の $l(q,T)=|q-p|^2/(4T)$ を $q$ の各座標で微分すると、勾配は $(q-p)/(2T)=(1,1/2)$ となり、終端速度と一致します。
<!-- solution-end -->

<a id="ex-pcp7-b01"></a>
### PCP7-B01 第一変分の両端の寄与

- Level: B

固定平坦な直線で $S=2$ とし、$c_h(s)=s+h(3+s)$ を取る。費用の微分を直接求め、第一変分公式の上下端を照合せよ。

<!-- solution-start -->
$c'_h=1+h$ なので [平方根時間による表示](#prop-pcp7-root-time) から

$$
\mathcal L(\gamma_h)=\frac12\int_0^2(1+h)^2ds
=(1+h)^2.
$$

従って $h=0$ の導関数は2です。変分場は $Y=3+s$、基準速度 $U=1$、$D_sU=0$ です。曲率項も零なので [第一変分公式](#thm-pcp7-first-variation) は

$$
[UY]_0^2=5-3=2
$$

を与えます。始点も動いているので下端を消すことはできません。
<!-- solution-end -->

<a id="ex-pcp7-b02"></a>
### PCP7-B02 停留しない曲線

- Level: B

固定平坦な直線で $S=1$、$c(s)=s^2$ とする。$Y(s)=s(1-s)$ を使って固定端点変分を作り、第一変分が零でないことを示せ。

<!-- solution-start -->
$c_h(s)=s^2+h s(1-s)$ は両端を保ち、端まで滑らかです。$U=2s$、$D_sU=2$ で、$Y(0)=Y(1)=0$ です。[第一変分公式](#thm-pcp7-first-variation) の境界項・曲率項は零なので

$$
\delta\mathcal L=-2\int_0^1(s-s^2)ds
=-2(1/2-1/3)=-1/3.
$$

直接にも $c_h'=2s+h(1-2s)$ なので費用の微分は

$$
\int_0^1 2s(1-2s)ds=1-4/3=-1/3.
$$

任意の固定端点変分で零という条件を満たさないため、L測地線ではありません。
<!-- solution-end -->

<a id="ex-pcp7-b03"></a>
### PCP7-B03 丸い球面上の定点曲線

- Level: B

単位二次元球面上で $g_\tau=(2+2\tau)g_{\rm unit}$、$T=1$ とする。定点曲線の L測地線性と費用を求めよ。

<!-- solution-start -->
[定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) より $\operatorname{Ric}=g_{\rm unit}$ で、$R_\tau=2/(2+2\tau)=1/(1+\tau)$ です。これは空間的に一定なので $\nabla R_\tau=0$ です。定点曲線の $U$ は零であり、[L測地線方程式](#thm-pcp7-l-geodesic) の全項が零となります。

曲率項だけが残るため、[平方根時間による表示](#prop-pcp7-root-time) から

$$
\begin{aligned}
\mathcal L
&=\int_0^1\frac{2s^2}{1+s^2}ds\\
&=2\int_0^1\left(1-\frac1{1+s^2}\right)ds\\
&=2(1-\pi/4)=2-\pi/2.
\end{aligned}
$$

同じ点を結ぶどの曲線でも曲率項は等しく、速度項は非負なので定点曲線は最小でもあります。
<!-- solution-end -->

<a id="ex-pcp7-b04"></a>
### PCP7-B04 最小曲線を作る二つの評価

- Level: B

平方根時間 $s\in[0,1]$ の Euclid 直線で、$c_j(s)=s+\sin(2\pi j s)/(2\pi j)$ とする（$j$ は正整数）。両端を確認し、曲線の一様極限と速度の二乗積分を求めよ。また、一様収束だけで費用の収束を主張できない理由を説明せよ。

<!-- solution-start -->
$\sin(0)=\sin(2\pi j)=0$ より $c_j(0)=0,c_j(1)=1$ です。全区間で

$$
|c_j(s)-s|\le 1/(2\pi j)\longrightarrow0.
$$

したがって極限曲線は $c(s)=s$ です。一方 $c_j'=1+\cos(2\pi j s)$ なので

$$
\begin{aligned}
\int_0^1|c_j'|^2ds
&=\int_0^1\bigl(1+2\cos(2\pi j s)
+\cos^2(2\pi j s)\bigr)ds\\
&=1+0+\frac12=\frac32.
\end{aligned}
$$

最後の項は $\cos^2 x=(1+\cos(2x))/2$ から得ます。極限の速度二乗積分は $\int_0^1 1\,ds=1$。曲率は零なので [平方根時間による表示](#prop-pcp7-root-time) から各費用は $3/4$、極限の費用は $1/2$ です。

曲線の位置は収束しても、速度には振幅1の振動が残っています。[閉多様体上の最小 L測地線の存在](#thm-pcp7-minimizer) の証明では速度の弱収束を利用して極限の費用が列の費用の下極限以下となることを示しました。等号や費用そのものの収束までは必要ありません。
<!-- solution-end -->

<a id="ex-pcp7-c01"></a>
### PCP7-C01 動く球面の大円に沿う最小化

- Level: C

単位二次元球面上で $g_\tau=(a+2\tau)g_{\rm unit}$、$a>0$ とする。

長さ $\theta\in(0,\pi)$ の短い大円弧を角度 $\phi\in[0,\theta]$ でパラメータ化する。

$c(s)$ がその弧の上を $s=0$ から $S=\sqrt T$ までに移動するとき、最小費用を実現する $\phi(s)$ の速度を求め、L測地線方程式を照合せよ。

単位球面における大円の弧長パラメータは測地線であることを用いてよい。

<!-- solution-start -->
球面の計量倍率を $b(s)=a+2s^2$ と書きます。

$b>0$ で、曲率は空間的に一定です。

大円の単位接ベクトル $E$ に沿って $U=\phi' E$ と書けます。

時間ごとの空間的に一定な計量倍率は Levi-Civita 接続を変えません（[Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) において逆計量の $b^{-1}$ と計量微分の $b$ が相殺します）。

従って $D_sU=\phi''E$、$|U|_{s^2}^2=b(\phi')^2$ です。

曲率項は経路によらないので、[平方根時間による表示](#prop-pcp7-root-time) における $\frac12\int_0^S b(\phi')^2ds$ を最小化します。

$$
I=\int_0^S\frac{ds}{a+2s^2}
=\frac{1}{\sqrt{2a}}\arctan(S\sqrt{2/a})>0.
$$

$k=\theta/I$ と置くと、端点条件 $\int_0^S\phi' ds=\theta$ から

$$
\begin{aligned}
\int_0^S b(\phi'-k/b)^2ds
&=\int_0^S b(\phi')^2ds-2k\theta+k^2 I\\
&=\int_0^S b(\phi')^2ds-\theta^2/I.
\end{aligned}
$$

従って速度費用は $\theta^2/(2I)$ 以上であり、等号は $\phi'=k/b$ の場合に成り立ちます。その曲線は

$$
\phi(s)=k\int_0^s\frac{du}{a+2u^2}
$$

で、$\phi(0)=0,\phi(S)=\theta$、$\phi'>0$ なので指定された弧を外れません。

次に [定断面曲率空間の Ricci 曲率とスカラー曲率](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から二次元球面では $\operatorname{Ric}=g_{\rm unit}$ です。計量は $b g_{\rm unit}$ なので任意の $Y$ に対して

$$
\langle U/b,Y\rangle_{s^2}
=b\,g_{\rm unit}(U/b,Y)=\operatorname{Ric}(U,Y).
$$

これが sharp の定義を満たすため $\operatorname{Ric}_{s^2}^\sharp(U)=U/b$ です。スカラー曲率は時刻ごとに空間的に一定なので $\nabla R=0$ です。[L測地線方程式](#thm-pcp7-l-geodesic) は

$$
(\phi''+4s\phi'/b)E=0.
$$

求めた $\phi'=k/b$ を微分すると $\phi''=-4sk/b^2$ なので両項は相殺します。ここでは弧内の最小性を示しました。球面全体の任意の曲線との比較には、単位球面での距離とその実現曲線の性質が別途必要です。
<!-- solution-end -->

## 7. 次の講義へ

第一変分によって、L長さを停留させる曲線と、滑らかな最小曲線族が存在する範囲での終点勾配が分かりました。次は曲線の変分をもう一度微分し、終点を動かしたときの二階微分を評価します。閉多様体上の最小曲線の存在は示しましたが、滑らかな依存と切断点での扱いは二階の評価を適用する前に別途論証する必要があります。

参考文献：G. Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), 2002, §7.1（第一変分・L測地線・終点勾配）；B. Kleiner and J. Lott, [Notes on Perelman's papers](https://math.berkeley.edu/~lott/ricciflow/perelman), Geometry & Topology 12 (2008), reduced distance の節。上の第一変分は平方根時間の正則な積分から導出しました。
