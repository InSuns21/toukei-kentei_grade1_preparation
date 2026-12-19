# AQG45 古典解の再現

## 1. 量子状態の中心から時空を復元する

[AQG38の時計射影の誤差評価](../AQG38/index.md#prop-aqg38-tail)では、準備できる状態を時計によって制限しました。しかし状態が存在することと、その状態から古典時空が得られることは別です。ここでは初期データを固定して $\hbar\to0$ とし、どの条件で量子力学の期待値が古典軌道に従い、その軌道が場の方程式を満たすかを調べます。[Chandrasekaran v1, §6.1](https://arxiv.org/html/2611.34924v1#S6.SS1) の式(6.1)–(6.5)が目標です。計量符号は $(-+++)$、$c=1$、$G_N>0$ を固定します。

## 2. 初期状態の局在と時間発展

正準座標 $(q,p)$ で中心 $(q_0,p_0)$ を持つ波動関数を選びます。[一正準対のGaussian波動関数のモーメント](../AQG29/index.md#prop-aqg29-mode-moments)の位置分散を $s^2=\hbar/(2m\omega)$ とすれば、$m,\omega>0$ に対して

$$
\operatorname{Var}(q)=\frac{\hbar}{2m\omega},
\qquad
\operatorname{Var}(p)=\frac{m\omega\hbar}{2}.
$$

中心は固定したまま両方の分散が零へ向かいます。量子力学の位置と運動量は同時に鋭い固有値を取れませんが、この族は古典位相空間の一点の周りに集中します。以下では交換子を $[A,B]=AB-BA$ とします。下付きの $f_q=\partial f/\partial q$ は $p$ を固定した偏微分、$f_p=\partial f/\partial p$ は $q$ を固定した偏微分です。Poisson括弧は $\{f,g\}=f_qg_p-f_pg_q$ とします。

[多項式のWeyl順序](../AQG31/index.md#def-aqg31-polynomial-weyl)による量子化を $Q(f)$ と書きます。位置・運動量の多項式を作用させても共通定義域である[Schwartz空間](../../MQFC/MQFC1/index.md#def-mqfc1-schwartz)は保たれます。$H$ は古典Hamiltonian（時間発展を決めるエネルギー関数）です。量子側の調和振動子では、自己共役Hamiltonianのユニタリ発展を $U(t)=e^{-itQ(H)/\hbar}$、Heisenberg表示を $\widehat f(t)=U(t)^*Q(f)U(t)$ と書きます。

[AQG31の有限多項式のWeyl積](../AQG31/index.md#prop-aqg31-polynomial-star)を使うと、量子化された多項式を掛けたときの記号は微分演算で求められます。左右の多項式に作用する演算を

$$
D(f,g)=f_qg_p-f_pg_q
$$

と書きます。ここで $D^k(f,g)$ は $D(f,g)$ の数値の累乗ではありません。独立な変数 $(q,p),(q',p')$ を用いて

$$
D^k(f,g)=
\left[
(\partial_q\partial_{p'}-\partial_p\partial_{q'})^k
f(q,p)g(q',p')
\right]_{(q',p')=(q,p)}.
$$

例えば $D^3(p^3,q^3)=-6\cdot6$ です。すると Weyl 積の第 $k$ 項は $(i\hbar/2)^kD^k(f,g)/k!$ です。交換子では順序を逆にして偶数次項が消えます。

<a id="prop-aqg45-weyl-classical"></a>

<!-- formal-statement-start -->
> **命題（二次Hamiltonianの厳密な古典発展）**
> $\hbar>0$ とする。実二次以下の多項式 $H(q,p)$ と任意の多項式 $f(q,p)$ を取る。共通のSchwartz空間上でWeyl量子化を $Q$ と書くと、

$$
\frac{i}{\hbar}[Q(H),Q(f)]=Q(\{f,H\}).
$$

> $H=p^2/(2m)+m\omega^2q^2/2$、$m,\omega>0$ の調和振動子では、規格化したSchwartz初期状態に対するHeisenberg表示の正準対の平均は古典軌道に従う。
<!-- formal-statement-end -->

### 証明の見取り図

二次Hamiltonianに三階以上の微分を施すと零です。そのため Weyl 積の奇数次のうち一次だけが残ります。

<!-- proof-start -->
### 証明

$D^k(g,f)=(-1)^kD^k(f,g)$ なので交換子の記号は

$$
H\star f-f\star H
=i\hbar\{H,f\}+\sum_{k\ge3,\ k\ \mathrm{odd}}
\frac{2(i\hbar/2)^k}{k!}D^k(H,f).
$$

二次以下の $H$ では和が零になり、$i/\hbar$ を掛けると $-\{H,f\}=\{f,H\}$ です。調和振動子の自己共役Hamiltonianが生成する発展をSchwartz空間で考えます。ドットは時間 $t$ による常微分を表します。積の微分により

$$
\frac{d}{dt}\widehat f(t)
=U(t)^*\frac{i}{\hbar}[Q(H),Q(f)]U(t).
$$

古典側では $\{q,H\}=\partial_pH=p/m$、$\{p,H\}=-\partial_qH=-m\omega^2q$ なので、$f=q,p$ を代入すると

$$
\dot{\widehat q}=\widehat p/m,\qquad
\dot{\widehat p}=-m\omega^2\widehat q.
$$

第一式を微分して第二式を代入すれば $\ddot{\widehat q}=\dot{\widehat p}/m=-\omega^2\widehat q$ です。余弦と正弦の係数をそれぞれ $\widehat q(0)$ と $\dot{\widehat q}(0)/\omega=\widehat p(0)/(m\omega)$ に合わせ、$\widehat p(t)=m\dot{\widehat q}(t)$ とすれば

$$
\widehat q(t)=\widehat q(0)\cos\omega t+
\frac{\widehat p(0)}{m\omega}\sin\omega t,
$$

$$
\widehat p(t)=-m\omega\widehat q(0)\sin\omega t+
\widehat p(0)\cos\omega t.
$$

初期の平均 $(q_0,p_0)$ を代入して古典軌道の解を得ます。
<!-- proof-end -->

具体的に $q_0=2,p_0=0,m=\omega=1$ とすれば、$t=\pi/2$ の平均は $(0,-2)$ です。初期の対称化した共分散が零で、両分散が $\hbar/2$ のとき、位置の分散は

$$
\frac{\hbar}{2}\cos^2 t+\frac{\hbar}{2}\sin^2t
=\frac{\hbar}{2}.
$$

平均が移動するだけで揺らぎの大きさは変わりません。一般のHamiltonianでは三階以上の微分が残り、交換子の記号に $\hbar^2$ からの補正が生じます。無限自由度での一様評価や長時間での局在は、この有限多項式の恒等式だけでは保証されません。

## 3. 弱い源と期待値の古典極限

源で観測量を挿入する際、作用を $\hbar f$ だけ変えると振幅の位相は $e^{if}$ になります。位相そのものの古典極限と、$e^{iS/\hbar}$ のように急速振動する積分の極限は区別します。

まず有限個の初期データ $x\in\mathbb R^d$ を扱う確率模型で、平均の周りの局在から何がいえるかを求めます。$O(\hbar)$ とは、小さい正の $\hbar$ に対し絶対値または指定したノルムが定数倍の $\hbar$ 以下になることです。

<a id="prop-aqg45-local-source"></a>

<!-- formal-statement-start -->
> **命題（局在した初期データの位相評価）**
> 確率ベクトル $X_\hbar\in\mathbb R^d$ の平均が $x_0$ で、$\mathbb E\|X_\hbar-x_0\|^2\le C\hbar$ とする。実関数 $f$ は $\mathbb R^d$ 上で二回連続微分可能で、一階・二階微分が有界とする。このとき

$$
\mathbb E e^{if(X_\hbar)}
=e^{if(x_0)}+O(\hbar).
$$
<!-- formal-statement-end -->

### 証明の見取り図

位相を初期データについてTaylor展開します。中心化した一次項は平均すると消え、二次の剰余は分散で抑えられます。

<!-- proof-start -->
### 証明

$F(x)=e^{if(x)}$、$Y=X_\hbar-x_0$ とします。この節の $D$ は前節の双微分とは異なり、関数の全微分です。$DF(x)v$ は方向 $v$ の一次微分、$D^2F(x)[v,w]$ は二方向の二階微分です。$(Df\otimes Df)[v,w]=(Df\,v)(Df\,w)$ とします。微分の連鎖律と積の微分より

$$
DF=iF Df,\qquad
D^2F=F(iD^2f-Df\otimes Df).
$$

従って二階微分の作用素ノルムはある定数 $M$ 以下です。各実現 $Y$ を固定して $b(t)=F(x_0+tY)$ と置きます。連鎖律から $b'(t)=DF(x_0+tY)Y$、$b''(t)=D^2F(x_0+tY)[Y,Y]$ です。$t=0$ から $1$ へ積分剰余付きTaylor展開を適用します。

$$
F(x_0+Y)=F(x_0)+DF(x_0)Y+
\int_0^1(1-t)D^2F(x_0+tY)[Y,Y]dt.
$$

$\mathbb E Y=0$ なので一次項の期待値は零です。積分の絶対値を取れば

$$
|\mathbb EF(X_\hbar)-F(x_0)|
\le \frac{M}{2}\mathbb E\|Y\|^2
\le \frac{MC}{2}\hbar.
$$

これが主張です。
<!-- proof-end -->

例えば $X_\hbar=x_0+\sqrt{\hbar}Z$、$Z$ が標準正規変数、$f(x)=kx$ なら直接積分は

$$
\mathbb E e^{ikX_\hbar}=e^{ikx_0}e^{-\hbar k^2/2}.
$$

$k$ を固定して指数を展開すると補正は $-\hbar k^2/2$ です。逆に $k=1/\sqrt{\hbar}$ と変えれば絶対値は $e^{-1/2}$ であり、誤差は消えません。観測量の尺度を固定する条件が重要です。

これは式(6.2)の有限次元での評価機構です。量子重力の時間順序付きの源変形を確率変数に置き換えた定理ではありません。[源微分による挿入](../AQG27/index.md#prop-aqg27-source-derivative)の定義域、量子化の交換子の評価、初期状態の局在が有限時間保たれることが別に必要です。

## 4. 停留位相と境界条件

$C_c^\infty$ はコンパクトな台を持つ滑らかな関数の空間です。古典作用が停留するとは、許される変分の全てに対して一次変化が零であることです。一変数関数ではプライムを $x$ による微分 $S'=dS/dx$ とし、$S'(x_*)=0$ となる点を停留点と呼びます。位相が速く振動する振幅で停留点が重要になる仕組みを、有限次元の積分で確かめます。

<a id="prop-aqg45-nonstationary"></a>

<!-- formal-statement-start -->
> **命題（停留点のない領域の振幅評価）**
> $S\in C^\infty(\mathbb R;\mathbb R)$、$a\in C_c^\infty(\mathbb R;\mathbb C)$ とし、$a$ の台の近傍で $S'$ が零にならないとする。任意の整数 $N\ge1$ について

$$
\int_{\mathbb R}a(x)e^{iS(x)/\hbar}dx=O(\hbar^N).
$$
<!-- formal-statement-end -->

### 証明の見取り図

指数の微分は $iS'/\hbar$ を掛けるので、逆に部分積分するたび $\hbar$ が一つ得られます。

<!-- proof-start -->
### 証明

台の近傍で $1/S'$ は滑らかです。$a/S'$ は台の外で零として延長できます。次の指数の微分式は $S'\ne0$ の近傍で用います。

$$
e^{iS/\hbar}=\frac{\hbar}{iS'}\frac{d}{dx}e^{iS/\hbar}.
$$

部分積分の境界項は $a$ がコンパクトな台を持つので零です。$La=(a/S')'$ と置くと

$$
\int ae^{iS/\hbar}dx
=-\frac{\hbar}{i}\int (La)e^{iS/\hbar}dx.
$$

$La$ の台は元の台に含まれ、同じ操作を $N$ 回行えます。結果の絶対値は $\hbar^N\int|L^Na|dx$ 以下であり、右辺の積分は $\hbar$ に依存しません。
<!-- proof-end -->

停留点を含む模型 $S(x)=S_*+k(x-x_*)^2/2$、$k\ne0$、振幅の重みを $e^{-\epsilon(x-x_*)^2/2}$、$\epsilon>0$ とすると、Gaussian積分を複素係数（実部正）へ解析接続して

$$
I_\epsilon=e^{iS_*/\hbar}\sqrt{2\pi}
(\epsilon-ik/\hbar)^{-1/2}.
$$

平方根は正実軸から連続な枝です。$\epsilon\downarrow0$ で

$$
I=e^{iS_*/\hbar}
\sqrt{\frac{2\pi\hbar}{|k|}}
e^{i\pi\operatorname{sgn}(k)/4}.
$$

停留点の二次揺らぎが振幅の位相と規模を決めます。$k=0$ や複数の停留点ではこの単一の二次模型を使えません。

境界データを固定する意味を自由粒子で確認します。$m,T>0$ とし、作用 $S[q]=\int_0^T m\dot q^2/2\,dt$、滑らかな軌道 $q$ と変分 $s$ を取り、$s(0)=s(T)=0$ とします。$\delta_s S$ は $q_\epsilon=q+\epsilon s$ に対する $\epsilon=0$ での微分です。時間微分 $\dot q_\epsilon=\dot q+\epsilon\dot s$ を作用に入れると

$$
\delta_sS=\left.\frac{d}{d\epsilon}
\int_0^T\frac{m}{2}(\dot q+\epsilon\dot s)^2dt
\right|_{\epsilon=0}
=m\int_0^T\dot q\dot s\,dt.
$$

部分積分すると

$$
\delta_sS=m[\dot q s]_0^T-m\int_0^T\ddot q\,s\,dt
=-m\int_0^T\ddot q\,s\,dt.
$$

全ての内部変分に対して零なら $\ddot q=0$。端点 $q(0)=a,q(T)=b$ を代入して $q(t)=a+(b-a)t/T$、$S_*=m(b-a)^2/(2T)$ を得ます。端点まで自由に動かせば境界項が残り、別の境界条件が必要です。

## 5. 内部変分からEinstein方程式へ

原論文の式(6.3)は内部に台を持つ場の変位で源変形が恒等演算子になるという関係を出発点にします。有限次元でその論理を確認します。$S$ を微分可能な作用、$x_*$ を古典候補、$v$ を許される変分方向とします。変位に関する恒等式を微分する操作が正当化され、各 $v$ について

$$
\langle\widehat{\delta_v S}\rangle_\hbar=0,\qquad
\lim_{\hbar\to0}\langle\widehat{\delta_v S}\rangle_\hbar
=DS(x_*)v
$$

が成立すると仮定します。すると $DS(x_*)v=0$ です。単に $e^{iS/\hbar}$ が振動することだけから、この期待値の恒等式を導いたわけではありません。

重力への対応では、内部変分は境界の準備状態を変えず、非退化四脚を持つ重力セクターを選びます。[重力セクターにおけるPalatini作用との対応](../AQG8/index.md#prop-aqg8-palatini)によって単純性制約を解き、[非退化四脚のPalatini停留条件と真空Einstein方程式](../AQG6/index.md#thm-aqg6-vacuum-equivalence)を適用します。宇宙定数を含む作用は $1/(16\pi G_N)$ を係数とする $\int(R-2\Lambda)\sqrt{-g}\,d^4x$ です。逆計量を変分すると体積要素の変分が $-\sqrt{-g}g_{ab}\delta g^{ab}/2$ なので、宇宙定数項から $+\Lambda g_{ab}$ が加わります。内部変分の係数は

$$
E_{ab}[g]=R_{ab}-\tfrac12 Rg_{ab}+\Lambda g_{ab}.
$$

全てのコンパクトな台を持つ対称な計量変分に対して積分が零なら、滑らかな $E_{ab}$ は各点で零です。例えばある成分が非零なら、その符号が一定な小領域に非負の試験関数を置いてその成分だけを変分すると積分は非零になります。これが式(6.4)への変分上の接続です。

$\Lambda=0$ の場合、[AQG14のRendallの特性初期値局所存在定理](../AQG14/index.md#thm-aqg14-rendall)が適用できる整合した滑らかな初期データで、古典解が存在する領域に限って出射データを比較します。古典発展写像を $E_1,E_2$ と書けば、共有境界でデータが一致し解の一意性が使えるとき $E_2(E_1(x))$ が全領域の出射データです。量子側の対応は[AQG34の切断面の恒等分解による振幅合成](../AQG34/index.md#prop-aqg34-identity-composition)です。出射側の実観測量 $f_+$ を古典発展写像 $E$ に沿って初期データへ戻すと $f_+\circ E$ です。この合成関数が[局在した初期データの位相評価](#prop-aqg45-local-source)の有界微分の条件を満たす有限次元模型では、

$$
\mathbb E e^{i f_+(E(X_\hbar))}
=e^{i f_+(E(x_0))}+O(\hbar).
$$

式(6.5)の量子側の対応には、出射側の挿入を初期側の演算子として表せることと、その期待値の半古典評価が必要です。ただし振幅の合成自体は古典極限の収束や単一の古典解の選択を保証しません。

## 6. 演習

<a id="ex-aqg45-a01"></a>

### 演習 AQG45-A1：局在の分散
- Level: A
- 問題: $m=2,\omega=3$ のGaussianで位置分散を $\hbar/(2m\omega)$ とする。運動量分散と分散の積を求めよ。

<!-- solution-start -->
**詳細解答。** [Gaussian波動関数のモーメント](../AQG29/index.md#prop-aqg29-mode-moments)から位置分散は $\hbar/12$、運動量分散は $\hbar^2/(4s^2)=3\hbar$。積は $\hbar^2/4$ です。
<!-- solution-end -->


<a id="ex-aqg45-a02"></a>

### 演習 AQG45-A2：平均軌道
- Level: A
- 問題: $m=2,\omega=1,q_0=1,p_0=4$ の調和振動子で $t=\pi/2$ の平均を求めよ。

<!-- solution-start -->
**詳細解答。** [二次Hamiltonianの厳密な古典発展](#prop-aqg45-weyl-classical)に代入します。$\cos(\pi/2)=0,\sin(\pi/2)=1$ なので $q=4/2=2$、$p=-2\cdot1=-2$ です。
<!-- solution-end -->


<a id="ex-aqg45-a03"></a>

### 演習 AQG45-A3：源の誤差
- Level: A
- 問題: $X_\hbar\sim N(2,3\hbar)$ とする。$\mathbb E e^{2iX_\hbar}$ の $\hbar$ の一次までを求めよ。

<!-- solution-start -->
**詳細解答。** $X_\hbar=2+\sqrt{3\hbar}Z$ と表せるので、標準正規の特性関数から $e^{4i}e^{-6\hbar}$ です。展開すると $e^{4i}(1-6\hbar+O(\hbar^2))$ となります。
<!-- solution-end -->


<a id="ex-aqg45-a04"></a>

### 演習 AQG45-A4：停留点の確認
- Level: A
- 問題: $S(x)=2x^2-8x+1$ の停留点、そこでの作用値、二階微分を求めよ。

<!-- solution-start -->
**詳細解答。** $S'=4x-8$ から $x_*=2$。$S(2)=8-16+1=-7$、$S''=4$。非退化な正の二次係数です。
<!-- solution-end -->


<a id="ex-aqg45-b01"></a>

### 演習 AQG45-B1：非二次のWeyl交換子
- Level: B
- 問題: $H=p^3$、$f=q^3$ とする。Weyl積から $(i/\hbar)[Q(H),Q(f)]$ の記号を求めよ。

<!-- solution-start -->
**詳細解答。** [有限多項式のWeyl積](../AQG31/index.md#prop-aqg31-polynomial-star)で $D(H,f)=-9p^2q^2$、$D^3(H,f)=-6\cdot6=-36$。五階以上は零です。奇数次の係数を残し、交換子に $i/\hbar$ を掛けると

$$
\frac{i}{\hbar}\left(i\hbar D(H,f)
+\frac{2(i\hbar/2)^3}{3!}D^3(H,f)\right)
=-D(H,f)+\frac{\hbar^2}{24}D^3(H,f).
$$

よって記号は $9p^2q^2-3\hbar^2/2$ です。二次Hamiltonianの仮定を外すと補正が現れます。
<!-- solution-end -->


<a id="ex-aqg45-b02"></a>

### 演習 AQG45-B2：境界と作用
- Level: B
- 問題: $m=2,T=3,q(0)=1,q(3)=7$ の自由粒子について停留軌道と作用を求め、終点も自由に動かす場合の境界項を求めよ。

<!-- solution-start -->
**詳細解答。** 内部変分で $-m\int \ddot q\,s=0$ から $\ddot q=0$。端点を代入して $q(t)=1+2t$。作用は $\int_0^3 2\cdot2^2/2\,dt=12$。始点を固定し終点を自由にすると $m\dot q(3)s(3)=4s(3)$ が残るので、この軌道は自由終点の停留条件を満たしません。
<!-- solution-end -->


<a id="ex-aqg45-b03"></a>

### 演習 AQG45-B3：停留点の外
- Level: B
- 問題: $S(x)=x^2$、$a\in C_c^\infty((1,2))$ とする。[停留点のない領域の振幅評価](#prop-aqg45-nonstationary)の二回の部分積分で現れる $L^2a$ を求めよ。

<!-- solution-start -->
**詳細解答。** $S'=2x$ なので $La=a'/(2x)-a/(2x^2)$。再び $2x$ で割り、積の微分を使うと

$$
L^2a=\frac{d}{dx}\left(\frac{a'}{4x^2}-\frac{a}{4x^3}\right)
=\frac{a''}{4x^2}-\frac{3a'}{4x^3}+\frac{3a}{4x^4}.
$$

台は $[1,2]$ 内にあるので全て可積分、絶対値は $\hbar^2\int|L^2a|dx$ 以下です。
<!-- solution-end -->


<a id="ex-aqg45-c01"></a>

### 演習 AQG45-C1：中間切断面の選択
- Level: C
- 問題: 質量 $m>0$ の自由粒子で $T_1,T_2>0$、端点 $a,b$ を固定し、中間点を $z$ とする。作用 $S(z)=m(z-a)^2/(2T_1)+m(b-z)^2/(2T_2)$ の停留点と停留値を求め、なぜ量子振幅の合成だけから一般の古典極限は従わないか説明せよ。

<!-- solution-start -->
**詳細解答。** $S'(z)=m[(z-a)/T_1-(b-z)/T_2]$ を零にすると、$T_2(z-a)=T_1(b-z)$、従って $z_*=(T_2a+T_1b)/(T_1+T_2)$。$S''=m(1/T_1+1/T_2)>0$ なので一意です。$z_*-a=T_1(b-a)/(T_1+T_2)$、$b-z_*=T_2(b-a)/(T_1+T_2)$ を作用に入れると $m(b-a)^2/[2(T_1+T_2)]$ です。速度が一致するので切断面の運動量の境界項も相殺します。[振幅合成](../AQG34/index.md#prop-aqg34-identity-composition)は作用素の合成を保証しますが、一般には停留点の一意性・局在・極限と積分の交換が別途必要です。
<!-- solution-end -->

## 7. 次に学ぶこと

中心の軌道が古典解を選ぶとしても、揺らぎは二次の観測量に残ります。[AQG46](../AQG46/index.md)では共分散の伝播と逆反応源を計算します。
