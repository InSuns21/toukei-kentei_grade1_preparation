# MORS7 勾配型ベクトル場・正則レベル間の積構造

[Morse 補題](../MORS6/index.md#thm-mors6-morse-lemma)は臨界点の近くで関数の形を決めました。では臨界点が一つもない領域では、離れた二つの高さの間で何が変わるのでしょうか。山の斜面で等高線を一つ選び、値が毎秒1ずつ増すように歩けば、次の等高線へ点を運べます。これをすべての点で行い、逆向きにも戻れることを証明するのが本講の目的です。

前提は[MORS6](../MORS6/index.md)、[GEO5](../../GEO/GEO5/index.md)、[GEO12](../../GEO/GEO12/index.md)です。

## 1. 値の増える方向を選ぶ

境界のない滑らかな多様体 $M$ と滑らかな実数値関数 $f$ を考えます。[滑らかなベクトル場](../../GEO/GEO5/index.md#def-geo5-vector-field) $X$ の各点での値は接ベクトルです。[点と値の分類](../../GEO/GEO3/index.md#def-geo3-regular-critical)に従い、$df_p=0$ の点を臨界点とします。

ここで $df_p:T_pM\to\mathbb R$ は[関数の微分](../../GEO/GEO2/index.md#def-geo2-function-differential)です。座標 $x^1,\ldots,x^n$ では $\partial_{x^i}=\partial/\partial x^i$ を座標接ベクトルとします。双対基底との対応は

$$
dx^i(\partial_{x^j})=\begin{cases}1&i=j,\\0&i\ne j.\end{cases}
$$

です。従って $df_p(X_p)$ は、その方向に進んだときの関数値の瞬間的な変化率を表します。以下 $df(X)$ は点 $p$ に $df_p(X_p)$ を対応させる関数です。

例えば平面の $f(x,y)=x$ では、$X=(1,0)$ でも $X=(1,y)$ でも $df(X)=1$ です。高さを増す方向は勾配方向だけに限りません。一方、臨界点の近くでは、後で流れの形を調べやすいように方向を選ぶ必要があります。

[Morse 関数](../MORS6/index.md#def-mors6-morse-function)では臨界点ごとに Morse 補題を適用できます。臨界点 $p$ における指数（[臨界点における Hessian](../MORS6/index.md#def-mors6-critical-hessian) が負定値となる部分空間の最大次元）を $\lambda$、次元を $n$ とすると、[Morse 補題](../MORS6/index.md#thm-mors6-morse-lemma)によって座標 $(u,v)$ を取って

$$
f=f(p)-|u|^2+|v|^2
$$

と書けます。ここで $u\in\mathbb R^\lambda$、$v\in\mathbb R^{n-\lambda}$ で、二つのノルムは Euclid ノルムです。負の平方和の方向では原点へ近づき、正の平方和の方向では原点から離れるように進めば値は増加します。この章では上昇方向を採用し、臨界点付近の形も指定します。

<a id="def-mors7-gradient-like"></a>

<!-- formal-statement-start -->
> **定義（勾配型ベクトル場）**
> $M$ を境界のない滑らかな $n$ 次元多様体、$f:M\to\mathbb R$ を Morse 関数とする。滑らかなベクトル場 $X$ が次の二条件を満たすとき、上昇方向の勾配型ベクトル場という。
>
> 1. 臨界点でない各点 $p$ で $df_p(X_p)>0$。
> 2. 各臨界点 $p$ について、指数 $\lambda$ の Morse 座標 $(u,v)$ が存在し、その座標近傍で

$$
X=-\sum_{i=1}^{\lambda}u_i\partial_{u_i}
+\sum_{j=1}^{n-\lambda}v_j\partial_{v_j}
$$

> となる。座標では $f=f(p)-|u|^2+|v|^2$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors7-gradient-like -->
**定義の確認**

平面の $f(x,y)=-x^2+y^2$ と $X=-x\partial_x+y\partial_y$ を取ります。一次微分は $df=-2x\,dx+2y\,dy$ なので臨界点は原点だけです。原点での二階偏微分行列と、接ベクトルの座標成分 $(a,b)$、$(c,d)$ に対する [Hessian](../MORS6/index.md#def-mors6-critical-hessian) の値は

$$
H=\begin{pmatrix}-2&0\\0&2\end{pmatrix},
\qquad B_0((a,b),(c,d))=-2ac+2bd.
$$

すべての $(c,d)$ に対して右辺が零なら、$(c,d)=(1,0),(0,1)$ を順に代入して $a=b=0$ を得ます。従って核は零で、原点は[非退化臨界点](../MORS6/index.md#def-mors6-nondegenerate)です。他に臨界点がないので $f$ は Morse 関数です。

二次形式 $-2a^2+2b^2$ は $x$ 軸上で負定値ですが平面全体では負定値でないため指数は1です。この座標は既に Morse 座標で、$X$ は条件2そのものです。条件1も

$$
df(X)=(-2x)(-x)+(2y)y=2(x^2+y^2)>0
$$

と原点以外で成立します。係数は多項式なので滑らかです。
<!-- definition-example-end -->

[積分曲線](../../GEO/GEO5/index.md#def-geo5-integral-curve) $\gamma(t)=(u(t),v(t))$ は $\gamma'(t)=X_{\gamma(t)}$ を満たします。ここでプライムは時刻 $t$ による常微分 $d/dt$ です。

座標成分を比較すると $u_i'=-u_i$、$v_j'=v_j$ です。積の微分により

$$
\frac{d}{dt}(e^tu_i(t))=0,\qquad
\frac{d}{dt}(e^{-t}v_j(t))=0
$$

となるので、座標が有効な時間に限れば

$$
u(t)=e^{-t}u(0),\qquad v(t)=e^tv(0)
$$

です。微分するとそれぞれ $-u(t),v(t)$ となり、ベクトル場の方程式を満たします。原点は固定され、関数値は

$$
f(\gamma(t))=f(p)-e^{-2t}|u(0)|^2+e^{2t}|v(0)|^2
$$

となります。時刻 $t$ で微分すると

$$
\frac{d}{dt}f(\gamma(t))=2e^{-2t}|u(0)|^2+2e^{2t}|v(0)|^2.
$$

原点から始めない限り少なくとも一方が正です。下降方向を使う文献では $-X$ を取ります。時間を逆にするだけで同じ曲線を逆向きにたどります。

## 2. 勾配型の場を作る

[GEO12 の Riemannian 勾配](../../GEO/GEO12/index.md#def-geo12-gradient)は、計量 $g$ に対して

$$
g(\operatorname{grad}_g f,Y)=df(Y)
$$

を満たすベクトル場でした。ここで $Y=\operatorname{grad}_g f$ と取ると

$$
df(\operatorname{grad}_g f)=|\operatorname{grad}_g f|_g^2
$$

となります。計量は正定値なので右辺が零であることと勾配が零であることは同値です。勾配の定義から、これは $df=0$ とも同値です。従って臨界点以外では勾配が値を増やします。

ただし任意の計量の勾配が指定の Morse 座標で定義の条件2を満たすとは限りません。そこで臨界点付近では指定した模型を使い、それ以外では勾配を使います。

<a id="thm-mors7-gradient-like-existence"></a>

<!-- formal-statement-start -->
> **定理（勾配型ベクトル場の存在）**
> 境界のない滑らかな多様体 $M$ 上の任意の Morse 関数に対して、上昇方向の勾配型ベクトル場が存在する。
<!-- formal-statement-end -->

### 構成の考え方

値を増すベクトル同士を非負の係数で混ぜれば、値を増すという性質が保存されます。臨界点のすぐ近くでは混ぜず、指定した座標模型をそのまま残します。

<!-- proof-start -->
### 証明

臨界点の集合を $C$ とします。微分の成分は連続なので $M\setminus C$ は開集合です。[非退化臨界点の孤立性](../MORS6/index.md#prop-mors6-isolated)により各 $p\in C$ に対し、他の臨界点を含まない Morse 座標近傍 $U_p$ を取れます。

$U_0=M\setminus C$ とします。点での値 $X_q$ との混同を避けるため、被覆要素ごとの局所ベクトル場を $Z_0,Z_p$ と書きます。

[Riemann 計量の存在](../../GEO/GEO12/index.md#thm-geo12-metric-existence)により計量 $g$ を一つ選び、$U_0$ 上で $Z_0=\operatorname{grad}_g f$ と置きます。

各 $U_p$ 上では[勾配型ベクトル場](#def-mors7-gradient-like)の座標模型を $Z_p$ とします。その微分値は

$$
df(Z_p)=2|u|^2+2|v|^2
$$

なので $p$ 以外で正です。

開被覆 $\{U_0\}\cup\{U_p:p\in C\}$ に対し、[開被覆に従属する滑らかな 1 の分割の存在](../../GEO/GEO4/index.md#thm-geo4-partition-of-unity)を使います。[1 の分割](../../GEO/GEO4/index.md#def-geo4-partition-of-unity)の各関数を $\rho_i$ とし、$\rho_i\ge0$、$\sum_i\rho_i=1$、台の族が局所有限であることを使います。

[従属性](../../GEO/GEO4/index.md#def-geo4-subordinate-partition)により $\operatorname{supp}\rho_i\subset U_{\alpha(i)}$ となる被覆要素を選びます。ここで添字 $0$ は非臨界点全体の開集合を指すラベルで、各臨界点の添字とは区別します。

$$
X=\sum_i\rho_i Z_{\alpha(i)}
$$

と置きます。各項は台の外で零として延長します。台が対応する開集合に含まれるので、その外の点には項が恒等的に零となる近傍があります。よって各項は滑らかで、局所有限和も滑らかです。

$q\notin C$ では、$\rho_i(q)>0$ となる項はすべて $df_q(Z_{\alpha(i)}(q))>0$ を満たします。$\sum_i\rho_i(q)=1$ なので少なくとも一項の係数が正です。従って

$$
df_q(X_q)=\sum_{i:\rho_i(q)>0}\rho_i(q)df_q(Z_{\alpha(i)}(q))>0.
$$

次に $p\in C$ を固定します。$p$ を含む被覆要素は $U_p$ だけです。

従って $\alpha(i)\ne p$ である項の台は $p$ を含みません。局所有限性により、$p$ の近傍で出会う台は有限個に絞れます。そのうち $\alpha(i)\ne p$ の台をすべて除いた開近傍を取ります。

この近傍と $U_p$ の共通部分では、残る項の局所場はすべて $Z_p$ です。従って

$$
X=\left(\sum_{\alpha(i)=p}\rho_i\right)Z_p=Z_p.
$$

ここで係数和が1になるのは他の係数がすべて零だからです。よって条件2も満たします。$\square$
<!-- proof-end -->

## 3. 時間を関数値に合わせる

臨界点がない開集合 $U$ に注目します。ここでは Morse 関数であることも不要で、滑らかな $f$ の微分が各点で零でないことだけを使います。$X$ を値が増える方向に選んでも、点によって増加率が異なります。

そこで速度をその増加率で割った場を $V$ と書きます。この場の[最大流](../../GEO/GEO5/index.md#def-geo5-maximal-flow)を $\Phi(t,q)=\Phi_t(q)$ と書きます。$q$ を固定した曲線の時刻微分は $\partial\Phi(t,q)/\partial t=V_{\Phi_t(q)}$ です。下付きの $t$ は微分ではなく、流れの時刻を指定します。

<a id="prop-mors7-normalization"></a>

<!-- formal-statement-start -->
> **命題（値による流れの時間正規化）**
> $U$ を境界のない滑らかな多様体、$f:U\to\mathbb R$ を滑らかな関数、$X$ を $df(X)>0$ を満たす滑らかなベクトル場とする。

$$
V=\frac{X}{df(X)}
$$

> と置くと $V$ は滑らかで $df(V)=1$ である。$V$ の最大流を $\Phi$ とすると、定義されるすべての $(t,q)$ に対して

$$
f(\Phi_t(q))=f(q)+t
$$

> が成り立つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

分母は滑らかな正の関数なのでその逆数は滑らかです。微分は接ベクトルについて線形なので $df(V)=df(X)/df(X)=1$ です。[最大積分曲線の存在・一意性](../../GEO/GEO5/index.md#thm-geo5-maximal-integral-curve)から、$q$ を時刻0に通る解 $\gamma$ を取れます。その定義区間で[多様体上の連鎖律](../../GEO/GEO2/index.md#thm-geo2-composition-differential)により

$$
\frac{d}{dt}f(\gamma(t))=df_{\gamma(t)}(\gamma'(t))
=df_{\gamma(t)}(V_{\gamma(t)})=1.
$$

時刻0から $t$ まで積分すると $f(\gamma(t))-f(q)=t$ です。負の時刻にも同じ積分式を使えます。$\gamma(t)=\Phi_t(q)$ なので結論を得ます。$\square$
<!-- proof-end -->

例えば $f(x)=x^2$ の正の半直線上では、Euclid 勾配 $X=2x\partial_x$ から

$$
V=\frac{1}{2x}\partial_x
$$

を得ます。初期値 $x_0>0$ に対し、$x'(t)=1/(2x(t))$ なので $d(x(t)^2)/dt=1$ です。積分して $x(t)^2=x_0^2+t$ を得ます。

正の半直線上で解を取るため $x(t)=\sqrt{x_0^2+t}$ です。微分すると $x'(t)=1/(2x(t))$ となり、$f(x(t))=x_0^2+t$ を確認できます。定義区間は $t>-x_0^2$ です。臨界点に近づくと分母が零に近づくので、その先まで同じ正規化を使えるとは限りません。

## 4. 正則レベル間の積構造

値 $a$ から $b$ までの閉じた帯と、値 $c$ のレベル集合をそれぞれ

$$
W=f^{-1}([a,b]),\qquad L_c=f^{-1}(c)
$$

と書きます。

点を高さ $a$ から出発させ、時刻 $s-a$ だけ進めれば高さ $s$ へ到達するはずです。しかし局所的な微分方程式の解だけでは、時刻 $b-a$ まで存在する保証がありません。ここにコンパクト性を使います。帯に臨界点がないとき各 $c\in[a,b]$ は[正則値](../../GEO/GEO3/index.md#def-geo3-regular-critical)です。帯は端に境界を持ち得るので、[境界付き多様体](../../GEO/GEO8/index.md#def-geo8-manifold-with-boundary)の座標で滑らかさを確認し、滑らかな逆も持つ[微分同相](../../GEO/GEO1/index.md#def-geo1-diffeomorphism)を構成します。

<a id="thm-mors7-regular-band-product"></a>

<!-- formal-statement-start -->
> **定理（正則レベル間の積構造）**
> $M$ を境界のない滑らかな $n\ge1$ 次元多様体、$f:M\to\mathbb R$ を滑らかな関数、$a<b$ を実数とする。集合 $W=f^{-1}([a,b])$ がコンパクトであり、$W$ の全点で $df_p\ne0$ と仮定する。$L_c=f^{-1}(c)$ とする。
>
> このとき境界付き多様体としての微分同相写像

$$
F:L_a\times[a,b]\longrightarrow W
$$

> が存在し、$f(F(p,s))=s$ を満たす。特に任意の $s\in[a,b]$ に対して $L_a$ と $L_s$ は微分同相である。空集合の場合も許す。
<!-- formal-statement-end -->

### 証明の見取り図

正規化された場 $V$ の流れを使います。出発点の高さが $a$ なら時刻 $s-a$ に高さ $s$ です。コンパクトな帯では、どの点からも共通の正の短時間だけ流れを続けられます。その時間を繰り返し使い、帯の端に達するまでの解を確保します。逆向きは現在の高さから $a$ を引いた時間だけ戻す操作です。

<!-- proof-start -->
### 証明

$U=\{p:df_p\ne0\}$ は開集合で $W\subset U$ です。[Riemann 計量の存在](../../GEO/GEO12/index.md#thm-geo12-metric-existence)を使い、$U$ 上で $X=\operatorname{grad}_g f$ を取ります。

[時間正規化](#prop-mors7-normalization)により $V=X/df(X)$ の最大流 $\Phi$ は高さを時刻だけ増加させます。

まず時間の存在範囲を確保します。[最大流の滑らかさと局所合成則](../../GEO/GEO5/index.md#thm-geo5-maximal-flow)により、その定義域 $\mathcal D$ は $\mathbb R\times U$ の開集合で $(0,q)$ をすべて含みます。

従って各 $q\in W$ に対し開近傍 $O_q$ と $\varepsilon_q>0$ が存在して

$$
(-\varepsilon_q,\varepsilon_q)\times O_q\subset\mathcal D
$$

となります。$W$ が空でない場合、コンパクト性から有限個の $O_q$ で覆い、その対応する $\varepsilon_q$ の最小値を $\varepsilon>0$ とします。

このとき $W$ の任意の点から正負ともに少なくとも $\varepsilon$ 未満の時間だけ解が存在します。

$q\in W$、$c=f(q)$ とします。目標時刻 $T$ が $0\le T\le b-c$ を満たすとします。

整数 $N\ge1$ を十分大きくして $h=T/N<\varepsilon$ と置きます。$q_0=q$ とし、$q_{k+1}=\Phi_h(q_k)$ を順に構成します。

帰納的に $q_k\in W$ かつ $f(q_k)=c+kh$ と仮定すると、共通存在時間によって次の点が存在し、

$$
f(q_{k+1})=c+(k+1)h\in[a,b]
$$

なので再び $q_{k+1}\in W$ です。各短時間の曲線 $\Phi_\theta(q_k)$（$0\le\theta\le h$）を時刻 $kh+\theta$ に配置すると、端点で一致します。接合点では同じ自律方程式の同じ初期値からの局所解なので、[最大積分曲線の存在・一意性](../../GEO/GEO5/index.md#thm-geo5-maximal-integral-curve)により継いだ解はもとの最大積分曲線の一部です。

従って $\Phi_{kh}(q)=q_k$ も定義されます。$N$ 回で時刻 $T$ に達します。$a-c\le T<0$ の場合は同じ分割で $h<0$ とし、$|h|<\varepsilon$ を選びます。

各中間時刻の高さは $c+kh\in[a,b]$ なので同じ帰納が成立します。これで

$$
[a-c,b-c]\subset\{t:(t,q)\in\mathcal D\}
$$

が示されました。

[正則値定理](../../GEO/GEO3/index.md#thm-geo3-regular-value)により $L_s$ は滑らかな余次元1の部分多様体です。

$df_p:T_pM\to\mathbb R$ が非零なら値域が一次元なので全射です。従って $f|_U$ は[沈め込み](../../GEO/GEO3/index.md#def-geo3-immersion-submersion)です。さらに[沈め込みの局所標準形](../../GEO/GEO3/index.md#cor-geo3-submersion-normal-form)を $f|_U$ に適用します。値域側の局所座標を $y$ として

$$
y\circ f=x^1
$$

となる座標を取れます。第一座標を $y^{-1}(x^1)=f$ に取り替えても滑らかな逆があるので、帯の各点の近くで関数そのものを第一座標にできます。

帯の内部では座標領域は開集合です。端では第一座標について $f\ge a$ または $f\le b$ の半空間になります。従って $W$ は[境界付き多様体](../../GEO/GEO8/index.md#def-geo8-manifold-with-boundary)であり、

$$
\partial W=L_a\cup L_b
$$

です。積 $L_a\times[a,b]$ もレベルの座標と区間座標の積で境界付き多様体になります。

次の写像を定めます。

$$
F(p,s)=\Phi_{s-a}(p).
$$

上の存在範囲を $c=a$ に適用したので全域で定義され、$f(F(p,s))=s$ です。$q\in W$ に対しては

$$
G(q)=\bigl(\Phi_{a-f(q)}(q),f(q)\bigr)
$$

と置きます。存在範囲の左端を使っているので定義され、第一成分の高さは $a$ です。$F(p,s)$ の高さは $s$ なので時刻 $a-s$ の逆向きの流れが定義されます。

同様に $G(q)$ の第一成分の高さは $a$ なので時刻 $f(q)-a$ の流れが定義されます。[局所合成則](../../GEO/GEO5/index.md#thm-geo5-maximal-flow)により

$$
\begin{gathered}
G(F(p,s))=(\Phi_{a-s}(\Phi_{s-a}(p)),s)=(p,s),\\
F(G(q))=\Phi_{f(q)-a}(\Phi_{a-f(q)}(q))=q.
\end{gathered}
$$

二つの写像は逆です。[最大流の滑らかさ](../../GEO/GEO5/index.md#thm-geo5-maximal-flow)によって、流れは開集合 $\mathcal D$ 上で滑らかであり、時刻を与える $s-a$ と $a-f(q)$ も滑らかです。

従って周囲の多様体への写像として $F,G$ は端点も含め局所的に滑らかに延長できます。$W$ の半空間座標と $L_a$ のレベル座標では、その制限も滑らかです（$L_a$ に値を取る第一成分は局所座標の残りの成分で表示します）。よって境界付き多様体として微分同相です。

$W$ が空なら両辺は空です。$W$ が空でないなら上の $G$ により $L_a$ も空でないことが従います。$s$ を固定した $F$ と $G$ の第一成分を制限すれば各レベル間の微分同相も得られます。$\square$
<!-- proof-end -->

この定理に必要なのは多様体全体のコンパクト性ではなく、閉じた帯 $W$ のコンパクト性です。また端点だけが正則値であっても、途中に臨界点があれば適用できません。次講では、臨界点を含むときにこの積構造の代わりに何が現れるかを調べます。

## 5. 球面の高さを実際に運ぶ

単位球面 $S^2$ で $f(p)=z$ とし、$p=(x,y,z)$、$e_3=(0,0,1)$ と書きます。球面の接空間を求めます。

球面は $h(p)=|p|^2$ のレベル $h=1$ で、この上では $dh_p(w)=2p\cdot w$、特に $dh_p(p)=2\ne0$ なので1は正則値です。

[正則レベル集合の接空間](../../GEO/GEO3/index.md#thm-geo3-level-tangent-kernel)により $T_pS^2=\{w:p\cdot w=0\}$ です。球面に周囲の Euclid 内積を制限した計量を使います。

$e_3-zp$ は $p$ との内積が $z-z=0$ なので接ベクトルです。任意の接ベクトル $w$ について

$$
(e_3-zp)\cdot w=e_3\cdot w=df_p(w)
$$

ですから、[Riemannian 勾配の定義](../../GEO/GEO12/index.md#def-geo12-gradient)によって勾配は $e_3-zp$ です。そのノルムの二乗は

$$
|e_3-zp|^2=1-2z^2+z^2=1-z^2.
$$

従って $-1<z<1$ で

$$
V=\left(-\frac{zx}{1-z^2},-\frac{zy}{1-z^2},1\right).
$$

[時間正規化](#prop-mors7-normalization)によって高さは $z(t)=z_0+t$ です。横方向の二成分は同じ係数で伸縮します。例えば

$$
\frac{d}{dt}\left(\frac{x(t)}{\sqrt{1-z(t)^2}}\right)=0
$$

となります。実際、第一成分の微分を代入すると

$$
-\frac{zx}{(1-z^2)^{3/2}}+\frac{xz}{(1-z^2)^{3/2}}=0.
$$

第二成分でも、$y'=dy/dt=-zy/(1-z^2)$ と $z'=1$ を使うと

$$
\frac{d}{dt}\frac{y}{\sqrt{1-z^2}}
=-\frac{zy}{(1-z^2)^{3/2}}+\frac{yz}{(1-z^2)^{3/2}}=0.
$$従って水平方向の単位ベクトルは変わりません。$-1<a<b<1$ の帯は球面の閉部分集合なのでコンパクトです。この帯では $df$ が非零であることは勾配のノルムの二乗 $1-z^2>0$ から分かります。[積構造の定理](#thm-mors7-regular-band-product)により必要時間まで解が存在します。初期点 $(x_0,y_0,a)\in L_a$ に対し、水平成分と $\sqrt{1-z^2}$ の比が一定であることから積写像は

$$
F((x_0,y_0,a),s)
=\left(r(s)x_0,r(s)y_0,s\right),
\qquad r(s)=\sqrt{\frac{1-s^2}{1-a^2}}.
$$

$r(s)>0$ なので逆は水平成分を $r(s)$ で割り、高さを $a$ に戻す操作です。等高線の半径は変化しますが、すべてのレベルは円周です。極まで含めると水平成分が潰れ、逆写像が定義できなくなることも式から分かります。

## 6. 仮定がない場合

臨界点がなくてもコンパクト性を落とすと、流れが帯の途中で多様体の外へ逃げる可能性があります。例えば

$$
M=\mathbb R^2\setminus\{(0,0)\},\qquad f(x,y)=x
$$

では $df=dx\ne0$ です。しかし $L_{-1}$ は直線で連結、$L_0$ は原点を抜いた直線で非連結です。

水平な正規化場 $V=\partial_x$ を点 $(-1,0)$ から流すと $(-1+t,0)$ になり、時刻1で除かれた原点に達しようとして解が終了します。

帯 $f^{-1}([-1,1])$ は例えば $(0,k)$（正整数 $k$）をすべて含み有界ではありません。

また任意の $\varepsilon>0$ に対して $0<\delta<\min(1,\varepsilon)$ を取ると、点 $(-\delta,0)$ の正方向の解は時刻 $\delta$ で終了します。従って全点共通の存在時間を取る議論が壊れます。

## 7. 演習

<a id="ex-mors7-a01"></a>

### MORS7-A01 上昇と下降

- Level: A
- 狙い: 微分値と流れの向きを判定する。

平面で $f=x^2+2y^2$、$X=x\partial_x+y\partial_y$ とする。$df(X)$ を計算し、$X$ が上昇方向の勾配型ベクトル場であることを確かめよ。$-X$ に沿う変化率も求めよ。

<!-- solution-start -->
**詳細解答**

$df=2x\,dx+4y\,dy$ なので $df(X)=2x^2+4y^2$ です。原点以外で正、原点のみが臨界点です。[臨界点における Hessian](../MORS6/index.md#def-mors6-critical-hessian) は二階偏微分から対角成分 $2,4$ を持ちます。接ベクトルの成分 $(a,b)$、$(c,d)$ に対して 次の値を取ります。

$$
B_0((a,b),(c,d))=2ac+4bd.
$$

従って$(c,d)=(1,0),(0,1)$ の代入から核は零です。二次形式 $2a^2+4b^2$ は非零ベクトル上で正なので指数0です。従って負の座標ブロックは空です。正の座標を $v_1=x,v_2=\sqrt2 y$ と置けば $f=v_1^2+v_2^2$ です。逆は $x=v_1,y=v_2/\sqrt2$ で、[ベクトル場の導分表示](../../GEO/GEO5/index.md#def-geo5-vector-field-derivation)から

$$
X(v_1)=x=v_1,\qquad X(v_2)=\sqrt2 y=v_2.
$$

従って

$$
X=v_1\partial_{v_1}+v_2\partial_{v_2}.
$$

これは指数0の座標模型です。従って[勾配型ベクトル場](#def-mors7-gradient-like)の二条件を満たします。$df(-X)=-2x^2-4y^2$ で、原点以外では負です。
<!-- solution-end -->

<a id="ex-mors7-a02"></a>

### MORS7-A02 時間正規化の計算

- Level: A
- 狙い: 速度の正規化を計算する。

実直線で $f(x)=e^x$ とし、Euclid 勾配を時間正規化して初期点 $x_0$ の解と最大定義区間を求めよ。

<!-- solution-start -->
**詳細解答**

$df=e^x dx$ で、[勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate)を Euclid 計量（計量行列は単位行列）に適用すると勾配は $X=e^x\partial_x$ です。$df(X)=e^{2x}>0$ なので[時間正規化](#prop-mors7-normalization)から $V=e^{-x}\partial_x$ です。方程式は $x'=e^{-x}$ なので

$$
\frac{d}{dt}e^{x(t)}=e^{x(t)}x'(t)=1.
$$

積分して $e^{x(t)}=e^{x_0}+t$、従って $x(t)=\log(e^{x_0}+t)$ です。微分は $1/(e^{x_0}+t)=e^{-x(t)}$ で方程式を満たします。実数の対数の引数が正である条件は $t>-e^{x_0}$ です。左端では $x(t)$ が負の無限大へ発散し実数値で延長できないので、これが最大定義区間です。
<!-- solution-end -->

<a id="ex-mors7-a03"></a>

### MORS7-A03 円周の対応

- Level: A
- 狙い: 球面の流れによる写像を計算する。

単位球面で高さ0の点 $(3/5,4/5,0)$ を、高さ $3/5$ まで正規化勾配で運べ。逆向きに戻す時間も求めよ。

<!-- solution-start -->
**詳細解答**

[時間正規化](#prop-mors7-normalization)により高さが時間だけ増えるので必要時間は $3/5$ です。第5節で確認した水平成分と $\sqrt{1-z^2}$ の比が一定という性質から、水平成分の倍率は

$$
r(s)=\sqrt{1-9/25}=4/5.
$$

従って到達点は $(12/25,16/25,3/5)$ です。ノルムの二乗は

$$
\frac{144+256}{625}+\frac{9}{25}
=\frac{16}{25}+\frac{9}{25}=1.
$$

確かに球面上にあります。逆向きには時間 $-3/5$ を選び、横成分を $4/5$ で割ると $(3/5,4/5)$ に戻ります。
<!-- solution-end -->

<a id="ex-mors7-a04"></a>

### MORS7-A04 局所模型の流れ

- Level: A
- 狙い: Morse 座標で時間の向きと指数を結び付ける。

平面で $f=-x^2+y^2$、$X=-x\partial_x+y\partial_y$ とする。初期点 $(2,1)$ の積分曲線と、$f=0$ に達する時刻を求めよ。

<!-- solution-start -->
**詳細解答**

方程式は $x'=-x,y'=y$ です。$d(e^tx)/dt=e^t(x+x')=0$、$d(e^{-t}y)/dt=e^{-t}(y'-y)=0$ なので、初期条件から $x(t)=2e^{-t}$、$y(t)=e^t$ となります。

値は $-4e^{-2t}+e^{2t}$ で、零になる条件は

$$
e^{2t}=4e^{-2t},\qquad e^{4t}=4.
$$

従って $t=(\log 4)/4=(\log2)/2$ です。そのとき $x=y=\sqrt2$ です。値の導関数は $8e^{-2t}+2e^{2t}>0$ なので到達時刻は一意です。
<!-- solution-end -->

<a id="ex-mors7-b01"></a>

### MORS7-B01 非コンパクトな帯の反例

- Level: B
- 狙い: 局所存在と必要時間までの存在を区別する。

$M=\mathbb R$、$f(x)=e^x$ とし、帯 $f^{-1}([0,1])$ を考える。臨界点はないが、端のレベルが微分同相でないことを示し、正規化された流れが端に達しない理由を説明せよ。

<!-- solution-start -->
**詳細解答**

$df=e^x dx$ は全点で零でありません。$0<e^x\le1$ は $x\le0$ と同値なので帯は $(-\infty,0]$ です。

これは有界でなくコンパクトではありません。$L_0=\varnothing$ ですが $L_1=\{0\}$ なので全単射も存在しません。

[MORS7-A02](#ex-mors7-a02)の解を $x_0=0$ に適用すると $x(t)=\log(1+t)$ で $t>-1$ です。

高さ0まで戻るには時刻 $-1$ が必要ですが、$t$ が $-1$ に上から近づくと対数は負の無限大へ発散します。従ってコンパクト性を用いて必要時刻まで延長した[積構造の定理](#thm-mors7-regular-band-product)の議論は使えません。
<!-- solution-end -->

<a id="ex-mors7-b02"></a>

### MORS7-B02 正規化する前の場を比較する

- Level: B
- 狙い: 正の重みで貼り合わせる構成を理解する。

平面の $f=x$ に対して $X_1=\partial_x$、$X_2=2\partial_x+y\partial_y$ とする。

滑らかな関数 $\rho$ が全点で $0\le\rho\le1$ を満たすとき、$X=\rho X_1+(1-\rho)X_2$ の微分値と正規化場を求めよ。$\rho=1/2$ の場合の流れを計算せよ。

<!-- solution-start -->
**詳細解答**

第一成分を集めると $X=(2-\rho)\partial_x+(1-\rho)y\partial_y$ です。$df=dx$ なので $df(X)=2-\rho\ge1$ です。従って[時間正規化](#prop-mors7-normalization)により

$$
V=\partial_x+\frac{1-\rho}{2-\rho}y\partial_y.
$$

$\rho=1/2$ の場合、比は $(1/2)/(3/2)=1/3$ なので $x'=1,y'=y/3$ です。前者を積分し、後者では $d(e^{-t/3}y(t))/dt=0$ を使います。初期点 $(x_0,y_0)$ からの解は

$$
\Phi_t(x_0,y_0)=(x_0+t,y_0e^{t/3}).
$$

微分と初期値を代入すれば方程式を満たし、全実時刻で定義されます。関数値は $x_0+t$ ですが横方向も伸縮します。高さを増す場が一意でないこと、正の重みの和で増加率が正のままになることが確認できます。
<!-- solution-end -->

<a id="ex-mors7-b03"></a>

### MORS7-B03 円環の積写像

- Level: B
- 狙い: 勾配・流れ・逆写像を一続きに計算する。

平面で $f(x,y)=x^2+y^2$ とする。$1\le f\le4$ の帯に対し、Euclid 勾配から正規化場を作って $L_1\times[1,4]$ からの積写像とその逆写像を求めよ。

<!-- solution-start -->
**詳細解答**

帯は連続関数の閉区間の逆像で閉集合です。さらにノルムは2以下なので有界です。[Heine–Borel の定理](../../../基礎科目/F0/F0-00C1/index.md#thm-f0-00c1-02)によりコンパクトです。

$$
df=2x\,dx+2y\,dy
$$

なので帯に臨界点はありません。[勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate)を Euclid 計量に適用すると $X=(2x,2y)$ です。これを微分に代入すると

$$
df(X)=4(x^2+y^2).
$$

よって[時間正規化](#prop-mors7-normalization)により

$$
V=\frac{(x,y)}{2(x^2+y^2)}.
$$

初期点 $p\in L_1$ では[時間正規化](#prop-mors7-normalization)により $|\gamma(t)|^2=1+t$ です。方程式と積の微分から

$$
\gamma'=\frac{\gamma}{2(1+t)},\qquad
\frac{d}{dt}\left((1+t)^{-1/2}\gamma(t)\right)=0
$$

となります。初期値から $\gamma(t)=\sqrt{1+t}\,p$（$t>-1$）を得ます。この解では、$|\gamma(t)|^2=1+t$ であり、

$$
\gamma'(t)=\frac{p}{2\sqrt{1+t}}
=\frac{\gamma(t)}{2|\gamma(t)|^2}.
$$

初期値も一致します。[積構造の定理](#thm-mors7-regular-band-product)の構成では時刻 $s-1$ を使うので $F(p,s)=\sqrt{s}\,p$ です。$q\in W$ に対して $s=|q|^2$ と置くと $q/\sqrt{s}\in L_1$ であるため逆は

$$
G(q)=\left(\frac{q}{|q|},|q|^2\right).
$$

実際 $F(G(q))=|q|q/|q|=q$ です。逆向きの合成も $s\ge1$ と $|p|=1$ から

$$
G(F(p,s))=\left(\frac{\sqrt{s}p}{\sqrt{s}},s|p|^2\right)=(p,s)
$$

となります。分母は帯で1以上なので端を含め両写像が滑らかです。
<!-- solution-end -->

<a id="ex-mors7-c01"></a>

### MORS7-C01 帯を下端へ押し戻す

- Level: C
- 狙い: 流れの存在範囲を確かめ、帯を越える部分レベル集合の変形を構成する。

[積構造の定理](#thm-mors7-regular-band-product)の仮定を満たす $f,a,b$ を取る。$M_c=f^{-1}((-\infty,c])$ とする。$M_b$ の点を時刻パラメータ $\tau\in[0,1]$ で連続的に動かして、次の条件を同時に満たす写像 $H:M_b\times[0,1]\to M_b$ を構成せよ。

- $H(q,0)=q$。
- $q\in M_a$ なら全時刻で $H(q,\tau)=q$。
- $H(q,1)\in M_a$。

<!-- solution-start -->
**詳細解答**

[積構造の定理](#thm-mors7-regular-band-product)で構成した正規化場の流れを $\Phi$ とします。$\tau$ は変形の割合であり、流れの時刻 $t$ とは区別します。$q\in W$ の高さ $c=f(q)$ を考えると、時間 $a-c$ だけ戻せば下端に達します。

途中の割合 $\tau$ に応じて時刻 $-\tau(c-a)$ を使います。定理の証明で確保した時間区間 $[a-c,b-c]$ にこの時刻は含まれるので、全 $\tau\in[0,1]$ で解が存在します。

$$
H(q,\tau)=
\begin{cases}
q & f(q)\le a,\\
\Phi_{-\tau(f(q)-a)}(q) & a\le f(q)\le b.
\end{cases}
$$

二つの式が重なる $f(q)=a$ では後者も $\Phi_0(q)=q$ なので一致します。

二つの定義域 $M_a\times[0,1]$ と $W\times[0,1]$ は $M_b\times[0,1]$ の閉集合です。各制限は連続であり、共通部分で一致します。実際、像側の任意の閉集合の逆像は、各制限での逆像の和集合です。それぞれが閉じた定義域内で閉集合なので全体の定義域でも閉集合であり、その有限和集合も閉集合です。よって $H$ は連続です。

帯上では[時間正規化](#prop-mors7-normalization)から

$$
f(H(q,\tau))=c-\tau(c-a)=(1-\tau)c+\tau a.
$$

右辺は $a$ 以上 $b$ 以下なので像は $M_b$ に含まれます。$\tau=0$ では元の点、$\tau=1$ では高さ $a$ の点になります。$M_a$ の点は第一式によって固定されるので三条件が成立します。

ここで構成したのは連続な変形です。境界 $f=a$ で二つの式の微分が一致するとは限りません。例えば $L_a$ が空でない場合、その近くで高さ $c=f(q)$ を第一座標に取れます。

固定した $\tau>0$ に対し $f(H(q,\tau))$ の高さ $c$ による片側微分は帯側で $1-\tau$、下側で1です。両者は一致しないので、一般に滑らかな変形ではありません。
<!-- solution-end -->

## 8. まとめ

臨界点付近では Morse 座標に合わせて上昇方向を選び、臨界点のない帯では $df(V)=1$ に正規化できます。コンパクト性で流れを必要時間まで延長し、流れを逆転させるとレベル間の積写像が得られます。臨界値を含まない範囲ではこの構成によって幾何学的な変化を制御できます。
