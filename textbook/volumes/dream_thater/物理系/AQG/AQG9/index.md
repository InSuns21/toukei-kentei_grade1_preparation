# AQG9 光的超曲面の退化計量

<!-- definition-example-audit: strict -->

[AQG3の平坦ダイヤモンドの球面切断](../AQG3/index.md#prop-aqg3-cut-area)では、光線に沿う方向には長さがなく、球面の二方向には長さがありました。[四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric)で得た時空計量は非退化なのに、境界に制限すると退化するのはなぜでしょうか。今回は光線方向を除いた二次元の計量を取り出し、光線の規格化や切断面の取り方が何を変えるのかを調べます。これが次講で面積の変化を測る物差しになります。

以下、滑らかな4次元時間向き付きLorentz時空 $(M,g)$ の符号は $(-,+,+,+)$、$c=1$ とします。時空計量そのものは非退化とします。

ベクトルの二乗というときは自己内積 $g(X,X)$ を指します。[Lorentz因果型](../../../幾何系/LORG/LORG1/index.md#def-lorg1-causal-type)に従い、非零ベクトルの二乗が負・零・正の場合をそれぞれ時間的・光的・空間的と呼びます。

## 1. 法線が超曲面の中に入る

平坦時空 $(t,x,y,z)$ で平面 $t-x=0$ を考えます。接ベクトルは $(a,a,b,c)$ の形です。

二つの接ベクトル $(a,a,b,c),(a',a',b',c')$ の内積は $bb'+cc'$ であり、$a$ の値が消えます。特に $k=(1,1,0,0)$ は非零なのに全接ベクトルと直交します。光的な方向と、全方向に直交する方向が一致することが重要です。

一般に滑らかな超曲面（時空の中の三次元埋め込み部分多様体）$N$ は、[部分多様体の局所方程式表示](../../../幾何系/GEO/GEO3/index.md#cor-geo3-submanifold-local-equations)により各点の近くで滑らかな実数値関数 $F$ を使って $F=0$、$dF\ne0$ と表示できます。

[関数の微分](../../../幾何系/GEO/GEO2/index.md#def-geo2-function-differential) $dF_p$ は接ベクトル $X$ に方向微分 $X(F)$ を対応させる余ベクトルです。

[正則レベル集合の接空間](../../../幾何系/GEO/GEO3/index.md#thm-geo3-level-tangent-kernel)により、接空間 $T_pN$ は $dF_p(X)=0$ を満たすベクトルの集合です。

計量が非退化なので、$g(k,X)=dF(X)$ を全時空接ベクトルについて満たす法線 $k=g^{-1}dF$ が一意に決まります。

座標 $x^0,\ldots,x^3$ では $\partial_b=\partial/\partial x^b$（他の座標を固定）とし、上下に反復する添字は $0$ から $3$ まで和を取ります。$g_{ab}=g(\partial_a,\partial_b)$、$(g^{ab})=(g_{ab})^{-1}$ とすると、$g(k,\partial_b)=\partial_b F$ すなわち $g_{ba}k^a=\partial_b F$ です。逆行列を掛けて

$$
k^a=g^{ab}\partial_b F
$$

を得ます。これが $g^{-1}dF$ の意味です。

超曲面の誘導計量は時空計量の接空間への制限です。包含写像 $i:N\to M$ の微分 $di_p$ で接ベクトルを時空側へ移してから内積を測る操作を、計量の引き戻し $i^*g$ と書きます。以下では $T_pN$ を $di_p$ によって $T_pM$ の部分空間と同一視します。

[双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form)で用いた核とは全ての相手と内積が零になる方向の集合であり、非零の核があれば退化しています。

光的超曲面とは、その法線が各点で光的となる超曲面です。同じ超曲面を別の定義関数で表しても、その微分は同じ三次元接空間を核に持つ非零の余ベクトルなので、互いに非零倍です。従って法線を非零倍してもその二乗が零であることは変わりません。

<a id="def-aqg9-null-induced-form"></a>

<!-- formal-statement-start -->
> **定義（光的超曲面の誘導形式）**
> 符号 $(-,+,+,+)$ の4次元Lorentz時空 $(M,g)$ の滑らかな超曲面 $N$ が局所的に $F=0,\ dF\ne0$ と書けるとする。法線 $k=g^{-1}dF$ が $N$ 上で $g(k,k)=0$ を満たすとき、$N$ を光的超曲面という。包含写像 $i:N\to M$ による誘導形式 $\gamma=i^*g$ は

$$
\gamma_p(X,Y)=g_p(X,Y),\qquad X,Y\in T_pN
$$

> である。その核は全ての $Y\in T_pN$ に対して $\gamma_p(X,Y)=0$ を満たす $X\in T_pN$ の集合とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg9-null-induced-form -->
### 例：平面 $t-x=0$

平坦計量 $g=-dt^2+dx^2+dy^2+dz^2$、$F=x-t$ とします。$dF=dx-dt\ne0$、逆計量で添字を上げると $k=\partial_t+\partial_x$ です。その二乗は $-1+1=0$ なので光的超曲面です。

座標 $(s,y,z)$ で包含を $i(s,y,z)=(s,s,y,z)$ と書きます。微分によって $\partial_s$ は $k$ に、$\partial_y,\partial_z$ は同名の時空ベクトルに写ります。

**定義の確認**：各成分は $\gamma_{ij}=g(di(\partial_i),di(\partial_j))$ であり、$\gamma_{ss}=0$、$\gamma_{sy}=\gamma_{sz}=\gamma_{yz}=0$、$\gamma_{yy}=\gamma_{zz}=1$ です。従って

$$
(\gamma_{ij})=\operatorname{diag}(0,1,1).
$$

この行列で判定できる理由は、[双線形形式の行列表示](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)により、接ベクトルの座標を $U=(u_s,u_y,u_z)^{\mathsf T}$、$V=(v_s,v_y,v_z)^{\mathsf T}$ とすると

$$
\gamma(U,V)=U^{\mathsf T}(\gamma_{ij})V=u_yv_y+u_zv_z
$$

となるからです。すべての $V$ で零なら、特に $V=(0,1,0)^{\mathsf T},(0,0,1)^{\mathsf T}$ を代入して $u_y=u_z=0$。逆にこの条件ならすべての $V$ で零です。従って核は $\mathbb R k$ であり、単に自己内積が零という判定とは区別できます。
<!-- definition-example-end -->

## 2. 二次元の物差しを作る

光的方向の長さが零でも、他の二方向の長さを測ることはできます。一般の場合にそれを保証するには、計量の負方向がちょうど一つであることが効きます。

一点 $p$ で未来向き単位時間的ベクトル $T$ を選びます。$g(T,T)=-1$ であり、[時間的ベクトルの直交補空間は正定値](../../../幾何系/LORG/LORG1/index.md#lem-lorg1-timelike-orthogonal)なので $T^\perp$ は三次元正定値です。

$\alpha=-g(k,T)$、$w=k-\alpha T$ と置けば

$$
g(w,T)=g(k,T)+\alpha=0
$$

です。ここで $|w|^2=g(w,w)$ と書くと、光的条件は

$$
0=-\alpha^2+|w|^2
$$

です。$k\ne0$ より $\alpha\ne0$ なので $e=w/\alpha$ は単位空間的ベクトルです。

$k=\alpha(T+e)$ と直交するベクトル $X=aT+be+v$（$v$ は $T,e$ の両方に直交）を考えると、$g(k,X)=\alpha(-a+b)=0$ より $b=a$ です。つまり $X$ は光的方向と残り二つの空間方向の和になります。

この光的方向の違いを無視するため、$X$ と $X+ck$ を同じ元とみなします。これを商空間 $T_pN/\mathbb R k$ と呼び、同じ元に属するベクトルの集合 $[X]=X+\mathbb R k$ を代表元 $X$ で表します。

直交分解で残る二次元方向が商空間の自由度です。そこで誘導形式の値が代表 $X$ の選び方に依存しないかを確かめます。

<a id="thm-aqg9-quotient-metric"></a>

<!-- formal-statement-start -->
> **定理（光的超曲面の商計量）**
> 符号 $(-,+,+,+)$ の4次元Lorentz時空の光的超曲面 $N$ の一点 $p$ で非零法線 $k$ を取る。[誘導形式](#def-aqg9-null-induced-form) $\gamma_p$ は半正定値（$\gamma_p(X,X)\ge0$）であり、核は $\mathbb R k$、階数は2である。二次元商空間 $T_pN/\mathbb R k$ には

$$
\bar q([X],[Y])=\gamma_p(X,Y)
$$

> により代表元に依存しない正定値内積が定まる。
<!-- formal-statement-end -->

### 証明の見取り図

法線は光的なので自分自身も接空間に属します。上で得た $X=a(T+e)+v$ という表示を内積に代入すると、光的方向の項は消え、二つの空間方向だけが残ります。従って光的方向を足しても値が変わりません。

<!-- proof-start -->
### 証明

$T_pN=\ker dF_p=k^\perp$ です。[誘導形式の定義](#def-aqg9-null-induced-form)の光的条件 $g(k,k)=0$ より $k\in T_pN$、かつ全ての $Y\in T_pN$ に対し $g(k,Y)=0$ です。

前述の $T,e$ を用いた分解で、$T,e$ に直交する二次元正定値空間を $E$ と置くと、全ての接ベクトルは一意に

$$
X=a(T+e)+v,\quad v\in E
$$

と書けます。別の接ベクトル $Y=b(T+e)+w$ について

$$
g(X,Y)=ab(-1+1)+g(v,w)=g(v,w).
$$

従って $g(X,X)=g(v,v)\ge0$ であり、零となるのは $v=0$ のときだけです。$v=0$ なら $X=(a/\alpha)k$。逆にこの形の全てのベクトルは核に入ります。三次元接空間で核が一次元なので階数は2です。

代表を変えた場合、

$$
g(X+ck,Y+dk)=g(X,Y)+c g(k,Y)+d g(X,k)+cd g(k,k)=g(X,Y)
$$

です。従って $\bar q$ は良定義な対称双線形形式です。$[X]\ne[0]$ なら $X\notin\mathbb R k$、従って $v\ne0$ なので $\bar q([X],[X])=g(v,v)>0$ です。
<!-- proof-end -->

例えば第1節の平面では $[(a,a,b,c)]$ の座標を $(b,c)$ で表せます。商計量は通常の二次元Euclid内積です。三次元誘導形式の逆行列は存在しませんが、この二次元計量の逆行列は存在します。

## 3. 補助法線で商空間を時空内に表示する

[GR34の光的スクリーンと光学分解](../../GR/GR34/index.md#def-gr34-null-optics)では、アフィン媒介の光的測地線合同について、二つの光的ベクトル $k,\ell$ を $g(k,\ell)=-1$ と規格化し、両方に直交する二次元空間をスクリーンとしました。ここではまず一点での線形代数だけを扱うので、アフィン媒介はまだ仮定しません。

ここでは $k$ は超曲面に接する法線です。補助光的法線 $\ell$ は $k$ とは異なり $g(k,\ell)=-1$ なので $N$ に接しません。切断面を選ぶと、その面の二方向にも直交するように $\ell$ を選ぶことができます。

まず第2節の $k=\alpha(T+e)$ から

$$
\ell=\frac{T-e}{2\alpha}
$$

と置けます。$g(\ell,\ell)=(-1+1)/(4\alpha^2)=0$、$g(k,\ell)=(-1-1)/2=-1$ です。従って規格化は局所的に実現できます。$k$ を未来向きに選んだ場合には $\alpha>0$ で $\ell$ も未来向きです。

計量で添字を下げた余ベクトル $k_a=g_{ab}k^b$、$\ell_a=g_{ab}\ell^b$ を使い（例えば $k_aX^a=g(k,X)$）、時空ベクトルをスクリーンに移す写像を

$$
P(X)=X+g(\ell,X)k+g(k,X)\ell
$$

と書きます。射影とは、同じ操作を二度施しても一度施した結果から変わらない線形写像です。ここではスクリーン内のベクトルだけを残します。等長同型とは内積を保つ線形全単射のことです。以下の命題は、この写像と前節の商計量の関係を述べています。

<a id="prop-aqg9-screen-realization"></a>

<!-- formal-statement-start -->
> **命題（商計量のスクリーン表示）**
> 符号 $(-,+,+,+)$ の4次元Lorentz時空の光的超曲面 $N$ の一点 $p$ で非零光的法線 $k$、光的ベクトル $\ell$ が $g(k,\ell)=-1$ を満たすとする。$E_\ell=k^\perp\cap\ell^\perp$ と置くと、写像

$$
P(X)=X+g(\ell,X)k+g(k,X)\ell
$$

> は時空接空間から $E_\ell$ への射影であり、核は $\operatorname{span}(k,\ell)$ である。制限 $P|_{T_pN}$ は商空間 $T_pN/\mathbb R k$ と $E_\ell$ の等長同型を誘導する。一点 $p$ の時空接空間上の対称双線形形式

$$
q_{ab}=g_{ab}+k_a\ell_b+\ell_a k_b
$$

> は $q(X,Y)=g(PX,PY)$ を満たす。$k\mapsto fk,\ \ell\mapsto f^{-1}\ell$（$f\ne0$）で $P,q$ は不変である。
<!-- formal-statement-end -->

見取り図：$P$ の補正項は二つの光的法線との内積を打ち消します。接ベクトルでは補正は $k$ の倍数だけなので、商空間の元を変えません。

<!-- proof-start -->
### 証明

$g(k,k)=g(\ell,\ell)=0$、$g(k,\ell)=-1$ より $k,\ell$ は線形独立です。実際 $ak+b\ell=0$ の両辺を $k,\ell$ と組にすれば $-b=-a=0$ です。射影の式を代入すると

$$
g(k,PX)=g(k,X)+g(\ell,X)g(k,k)+g(k,X)g(k,\ell)=0.
$$

$$
g(\ell,PX)=g(\ell,X)+g(\ell,X)g(\ell,k)+g(k,X)g(\ell,\ell)=0.
$$

$X\in E_\ell$ なら補正項が零なので $PX=X$、従って $P^2=P$ で像は $E_\ell$ です。$Pk=P\ell=0$ です。逆に $PX=0$ なら $X=-g(\ell,X)k-g(k,X)\ell$ であり核の主張が従います。

$X\in T_pN=k^\perp$ なら $PX=X+g(\ell,X)k$ なので $[PX]=[X]$。

$P(X+ck)=PX$ だから $[X]\mapsto PX$ は良定義で、$PX=0$ となるのは $X\in\mathbb R k$ のときだけです。また全ての $Z\in E_\ell$ は $Z\in T_pN$ かつ $PZ=Z$ なので全射です。従ってスクリーンも二次元です。[商計量の定理](#thm-aqg9-quotient-metric)より

$$
g(PX,PY)=\gamma_p(X,Y)=\bar q([X],[Y])\qquad(X,Y\in T_pN).
$$

一般の時空ベクトルについても、$Y-PY$ は $k,\ell$ の線形結合で $PX$ と直交します。従って

$$
g(PX,PY)=g(PX,Y)=g(X,Y)+g(\ell,X)g(k,Y)+g(k,X)g(\ell,Y).
$$

これは上の $q_{ab}$ の成分式です。規格化変更では $g(f^{-1}\ell,X)fk=g(\ell,X)k$、$g(fk,X)f^{-1}\ell=g(k,X)\ell$ なので $P$ は不変、従って $q$ も不変です。
<!-- proof-end -->

第1節の平面で [商計量のスクリーン表示](#prop-aqg9-screen-realization) を使い、$k=\partial_t+\partial_x$、$\ell=(\partial_t-\partial_x)/2$ とすれば $E_\ell$ は $\partial_y,\partial_z$ の張る空間です。

$X=(a,b,c,d)$ に対し

$$
g(\ell,X)=-(a+b)/2,\qquad g(k,X)=-a+b
$$

なので $PX=(0,0,c,d)$ となります。規格化を変えることと、別のスクリーンを選ぶことは別です。

例えば $v\in E_\ell$ に対し $\ell'=\ell+v+\frac12g(v,v)k$ とすると、$g(k,\ell')=-1$ です。$v$ は両法線に直交するため、残る二乗の項は

$$
g(\ell',\ell')=g(v,v)+g(v,v)g(\ell,k)=0
$$

です。新しい射影は接ベクトル $X$ に対して $P'X=PX+g(v,X)k$ となります。時空内の代表は変わりますが $[P'X]=[PX]$ であり、商計量は変わりません。時空全体の $q$ が不変という意味ではないことに注意します。

## 4. 切断面と光線の媒介変数

光的超曲面上で非零法線場 $k$ の積分曲線（速度が各点の $k$ に等しい曲線）を局所的に横切る二次元の滑らかな埋め込み面 $S$ を考えます。各点で切断面の接空間が光的方向を含まないとします。すなわち

$$
T_pS\cap\mathbb R k=\{0\}.
$$

従って切断面の接空間と核の直和は三次元の接空間全体です。

[横断性の定義](../../../幾何系/MORS/MORS2/index.md#def-mors2-transversality)を光的法線場の積分曲線 $c:I\to N$（$I$ は開区間）と部分多様体 $S$ に適用します。交点 $p=c(s)$ では微分の像が $\mathbb R k$ なので、横断条件は

$$
dc_s(T_sI)+T_pS=\mathbb R k+T_pS=T_pN
$$

です。二つの部分空間の次元が1と2なので、これは上の共通部分が零である条件と同値です。

<a id="prop-aqg9-cut-metric"></a>

<!-- formal-statement-start -->
> **命題（横断切断面の正定値計量）**
> 符号 $(-,+,+,+)$ の4次元Lorentz時空の光的超曲面 $N$ に含まれる滑らかな二次元埋め込み部分多様体 $S$ があるとする。各点 $p\in S$ で $k$ を $N$ の非零光的法線とし、横断条件

$$
T_pS\cap\mathbb R k=\{0\}
$$

> を仮定する。このとき $g|_{T_pS}$ は正定値で、写像

$$
T_pS\longrightarrow T_pN/\mathbb R k,\qquad X\longmapsto[X]
$$

> は等長同型である。さらに $k$ を固定すれば

$$
g(k,\ell)=-1,\qquad g(\ell,\ell)=0,\qquad \ell\perp T_pS
$$

> を満たす補助光的法線 $\ell$ が一意に存在する。
<!-- formal-statement-end -->

見取り図：横断性により、商空間の各元を切断面内でただ一つ代表できます。補助法線はまず切断面に直交させ、最後に光的条件を満たすよう $k$ の倍数を加えます。

<!-- proof-start -->
### 証明

写像 $X\mapsto[X]$ の核は $T_pS\cap\mathbb R k$ なので零です。両空間は二次元なので全射でもあります。[商計量の定理](#thm-aqg9-quotient-metric)から $g(X,Y)=\bar q([X],[Y])$ であり正定値です。

任意の規格化済み光的補助ベクトル $\ell_0$ を第3節の方法で選びます。$T_pS$ の基底 $E_1,E_2$ と正定値行列 $h_{AB}=g(E_A,E_B)$ を使います。

$w=\sum_{A=1}^2 w^AE_A$ を $\ell_0$ から取り除いて残りを切断面に直交させるため、$g(\ell_0-w,E_B)=0$ を課します。基底展開すると

$$
g(w,E_B)=\sum_A h_{BA}w^A
$$

なので、$w$ を

$$
\sum_A h_{BA}w^A=g(\ell_0,E_B)\quad (B=1,2)
$$

の解で定めます。任意の非零係数列 $u$ に対し

$$
u^{\mathsf T}hu=g\left(\sum_Au^AE_A,\sum_Bu^BE_B\right)>0
$$

です。従って [双線形形式の行列表示と非退化性](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)から $h$ は可逆で、$w$ は一意です。

$n=\ell_0-w$ は $T_pS$ に直交し、$g(k,n)=-1$（$k\perp T_pS$）です。ここで

$$
\ell=n+\tfrac12g(n,n)k
$$

と置くと、切断面への直交性と規格化は変わらず、二乗は $g(n,n)+g(n,n)g(n,k)=0$ です。

一意性：別の解 $\ell'$ との差 $D=\ell'-\ell$ は $k$ と $T_pS$ に直交します。両者は $T_pN$ を張るため $D\in (T_pN)^\perp=\mathbb R k$ です。

ここで $V=T_pM$ とすると、非退化な時空計量による同型 $V\to V^*$ は $(T_pN)^\perp$ を三次元部分空間 $T_pN$ の全ベクトルを零に写す余ベクトルの空間（次元1）に移すので、非零の $k$ が張る直線と一致します。

$D=ck$ と置けば

$$
0=g(\ell+ck,\ell+ck)=-2c
$$

となり $c=0$ です。
<!-- proof-end -->

平坦な光円錐 $t=r>0$ の切断面 $r=R(\theta,\phi)>0$ を考えます。[誘導形式の定義](#def-aqg9-null-induced-form)と[AQG3の球面切断の計算](../AQG3/index.md#prop-aqg3-cut-area)から、円錐上では

$$
\gamma=r^2(d\theta^2+\sin^2\theta\,d\phi^2).
$$

角度座標の正則な範囲 $0<\theta<\pi,\ 0<\phi<2\pi$ で、角度の添字 $A$ は $\theta,\phi$ の二つを走り、$\partial_A R$ はもう一方の角度を固定して微分した値です。

切断面の接ベクトルは、グラフの微分を取ると

$$
\partial_A+(\partial_AR)\partial_r
$$

です。$\partial_r$ は円錐上で $t$ も同時に増やす方向です。この方向が核なので、半径微分の項は内積から消えます。

切断面の計量はこの接基底同士の内積行列です。角度座標での面積密度は [AQG3の球面切断の面積計算](../AQG3/index.md#prop-aqg3-cut-area)と同じく、二次元正定値計量の行列式の平方根です。従って

$$
(h_{AB})=\operatorname{diag}(R^2,R^2\sin^2\theta),\qquad \sqrt{\det h}=R^2\sin\theta.
$$

ここで切断面を変えれば評価する時空点も変わるので、$R$ の違いによって面積も変わり得ます。同一点での代表元の変更と混同してはいけません。

最後に、$k$ を光線の接ベクトルとして使う理由を確かめます。ここで光線とは光的測地線のことです。曲線の速度を自分自身の方向に共変微分したものを共変加速度と呼び、それが零になる媒介変数をアフィン媒介変数と呼びます。

$\nabla$ は[Levi-Civita接続](../../../幾何系/LORG/LORG4/index.md#thm-lorg4-lorentz-levi-civita)とします。接続の捩率が零で計量と両立することにより、$k=g^{-1}dF$ と延長したとき $g(\nabla_X k,Y)$ は $X,Y$ について対称です。実際、計量両立性と $g(k,Y)=Y(F)$ から

$$
g(\nabla_Xk,Y)=X(YF)-(\nabla_XY)F
$$

となり、反対称部分は

$$
[X,Y]F-(\nabla_XY-\nabla_YX)F=0
$$

となります。

<a id="prop-aqg9-generator-geodesic"></a>

<!-- formal-statement-start -->
> **命題（光的法線の測地線性）**
> 符号 $(-,+,+,+)$ の4次元Lorentz時空の光的超曲面 $N$ 上で滑らかな非零法線場 $k$ を取る。$\nabla$ を時空計量のLevi-Civita接続とする。$N$ 上で滑らかな関数 $\kappa$ が存在し $\nabla_k k=\kappa k$ となる。滑らかな正の関数 $f$ を用いて $K=fk$ と置くと

$$
\nabla_KK=f(k(f)+f\kappa)k.
$$

> 各光線上で $k(f)=-\kappa f$ を解けば $K$ はアフィン媒介の光的測地線の接ベクトルとなる。
<!-- formal-statement-end -->

見取り図：二乗が超曲面上で恒等的に零なので、その接方向微分も零です。勾配の対称性によって加速度は全接方向に直交し、法線方向しか残りません。

<!-- proof-start -->
### 証明

まず局所定義関数 $F$ から $k=g^{-1}dF$ とした場合を示します。$X\in T_pN$ とすると、前述の対称性と計量両立性より

$$
g(\nabla_k k,X)=g(\nabla_X k,k)=\tfrac12 X(g(k,k))=0.
$$

最後の零は $g(k,k)|_N=0$ かつ $X$ が接方向であることによります。従って $\nabla_k k\in(T_pN)^\perp=\mathbb R k$ です（直交補空間の次元は [横断切断面の命題](#prop-aqg9-cut-metric) の一意性の証明と同じです）。係数は局所的に滑らかな補助 $\ell$ を使って $\kappa=-g(\ell,\nabla_k k)$ と書けるので滑らかです。

接続の積の微分則から

$$
\nabla_{fk}(fk)=f k(f)k+f^2\nabla_k k
$$

となります。この計算は任意の滑らかな非零の倍率でも成立します。一般の滑らかな非零法線場は局所的に $g^{-1}dF$ の滑らかな非零倍であるため、その加速度も法線方向に比例します。実際、勾配法線を $k_0$、一般の法線を $k=ak_0$（$a\ne0$）とすると、$\nabla_{k_0}k_0=\kappa_0k_0$ から

$$
\nabla_k k=a(k_0(a)+a\kappa_0)k_0=(k_0(a)+a\kappa_0)k
$$

となります。従って改めてその法線を $k$ と書いても、命題の式が成立します。

$k$ の積分曲線を $c(s)$ と書きます。曲線上の関数 $f(c(s))$ を略して $f(s)$ と書くと、[多様体上の連鎖律](../../../幾何系/GEO/GEO2/index.md#thm-geo2-composition-differential)から

$$
\frac{df}{ds}=df_{c(s)}(c'(s))=k(f)
$$

です。この意味で $d/ds=k$ と表せば

$$
f(s)=f(s_0)\exp\left(-\int_{s_0}^s\kappa(u)\,du\right),\qquad f(s_0)>0
$$

は $df/ds=-\kappa f$ の正の解です。

非零の滑らかな $k$ に [ベクトル場の直線化定理](../../../幾何系/GEO/GEO5/index.md#thm-geo5-flow-box) を適用すれば、局所流に沿う座標 $s$ と二つの横断座標が得られます。横断切断面を $s=s_0$ とする座標で初期値を滑らかな正関数として選べば、上の積分と指数関数も初期点と $s$ に関して滑らかです。従ってこの解を局所的に積分曲線ごとに滑らかに選べます。

$K$ の積分曲線は同じ曲線で、新しい媒介変数を

$$
\lambda(s)=\lambda_0+\int_{s_0}^s\frac{du}{f(u)}
$$

で定めます。$f>0$ なので $d\lambda/ds=1/f>0$、局所逆関数 $s(\lambda)$ が存在し $ds/d\lambda=f(s(\lambda))$ です。

連鎖律から

$$
\frac{d}{d\lambda}c(s(\lambda))=fk=K
$$

すなわち $d/d\lambda=K$ となります。従って $\nabla_KK=0$ となり、[Lorentz測地線方程式](../../../幾何系/LORG/LORG4/index.md#prop-lorg4-geodesic-causal-type)のアフィン媒介条件を満たします。
<!-- proof-end -->

例えば平坦な $t=x=s>0$ の光線で、ここからは $s$ を座標 $t=x$ に等しい元のアフィン媒介変数として使います。$K_0=\partial_t+\partial_x$ は一定成分を持つので共変加速度は零、$K_0(s)=1$ です。

$k=sK_0$ とすれば

$$
\nabla_k k=sK_0(s)K_0=k
$$

なので $\kappa=1$。$f=1/s$ は $k(f)=-1/s=-f$ を満たし、$fk=K_0$ に戻ります。この計算は法線の規格化と媒介変数が関係することを示します。

## 5. 演習

<a id="ex-aqg9-a01"></a>

### 演習 AQG9-A1：平面の誘導形式

- Level: A
- 狙い: 法線・核・階数の判定

平坦計量 $-dt^2+dx^2+dy^2+dz^2$ で $F=z-t=0$ を考える。法線 $g^{-1}dF$、座標 $(s,x,y)$（$t=z=s$）での誘導形式の行列と核を求めよ。

<!-- solution-start -->
#### 詳細解答

$dF=dz-dt$ は非零で、逆計量の時間成分は $-1$ なので $k=\partial_t+\partial_z$。二乗は $-1+1=0$ で光的超曲面である。

[誘導形式の定義](#def-aqg9-null-induced-form)により $\partial_s$ は $k$、$\partial_x,\partial_y$ は空間方向に写る。基底間の交差項は

$$
g(k,\partial_x)=g(k,\partial_y)=g(\partial_x,\partial_y)=0
$$

であり、空間方向の二乗は1なので行列は $\operatorname{diag}(0,1,1)$ である。行列を $(a,b,c)^T$ に作用させると $(0,b,c)^T$ となるため、核は $b=c=0$、すなわち $\mathbb R k$。階数は2。
<!-- solution-end -->

<a id="ex-aqg9-a02"></a>

### 演習 AQG9-A2：規格化

- Level: A
- 狙い: 二つの光的法線の係数

平坦計量 $\operatorname{diag}(-1,1,1,1)$ のもとで $k=(2,2,0,0)$、$\ell=(a,-a,0,0)$ とする。$g(k,\ell)=-1$ を満たす $a$ を求め、両者が光的であることを確認せよ。

<!-- solution-start -->
#### 詳細解答

$g(k,k)=-4+4=0$、$g(\ell,\ell)=-a^2+a^2=0$。相互内積は $-2a+2(-a)=-4a$ である。$-4a=-1$ より $a=1/4$。従って $\ell=(1/4,-1/4,0,0)$ であり非零、両者とも時間成分が正で未来向きである。
<!-- solution-end -->

<a id="ex-aqg9-a03"></a>

### 演習 AQG9-A3：商空間の内積

- Level: A
- 狙い: 代表元によらない計量

平坦計量 $\operatorname{diag}(-1,1,1,1)$ で $N=\{t=x\}$ とし、$k=(1,1,0,0)$、$X=(2,2,3,4)$、$Y=(-1,-1,5,-2)$ とする。商計量 $\bar q([X],[Y])$ と $\bar q([X],[X])$ を求め、$X+7k$ でも同じ結果になることを示せ。

<!-- solution-start -->
#### 詳細解答

$X,Y$ はともに $t,x$ 成分が等しく、$T_pN$ に属する。[商計量の定理](#thm-aqg9-quotient-metric)の式により

$$
g(X,Y)=-2(-1)+2(-1)+3\cdot5+4(-2)=7,
$$

$$
g(X,X)=-4+4+9+16=25.
$$

$X+7k=(9,9,3,4)$ では $g(X+7k,Y)=9-9+15-8=7$、二乗は $-81+81+9+16=25$。光的方向の成分だけが変わり、同じ商空間の元を表す。
<!-- solution-end -->

<a id="ex-aqg9-a04"></a>

### 演習 AQG9-A4：射影の成分

- Level: A
- 狙い: 時空からスクリーンへの射影

平坦計量 $\operatorname{diag}(-1,1,1,1)$ で $N=\{t=x\}$ とし、$k=(1,1,0,0)$、$\ell=(1/2,-1/2,0,0)$、$X=(3,1,2,-4)$ とする。$P(X)$ と $P(P(X))$ を求めよ。

<!-- solution-start -->
#### 詳細解答

二つの法線は光的で $g(k,\ell)=-1/2-1/2=-1$。従って[商計量のスクリーン表示](#prop-aqg9-screen-realization)を適用できる。$g(\ell,X)=-3/2-1/2=-2$、$g(k,X)=-3+1=-2$ なので

$$
PX=(3,1,2,-4)-2(1,1,0,0)-2(1/2,-1/2,0,0)
=(0,0,2,-4).
$$

この結果は両法線と直交するから補正項がともに零。$P(PX)=PX=(0,0,2,-4)$ となる。
<!-- solution-end -->

<a id="ex-aqg9-b01"></a>

### 演習 AQG9-B1：スクリーンの変更

- Level: B
- 狙い: 商計量と時空上の射影を区別する

平坦計量 $\operatorname{diag}(-1,1,1,1)$ で $N=\{t=x\}$、$k=(1,1,0,0)$、$\ell=(1/2,-1/2,0,0)$、$v=(0,0,2,0)$ とする。$\ell'=\ell+v+2k$ が光的で規格化されることを示せ。$X=(1,1,3,0)$ の旧射影と新射影を求め、二乗を比較せよ。

<!-- solution-start -->
#### 詳細解答

$\ell'=(5/2,3/2,2,0)$ であり、

$$
g(\ell',\ell')=-25/4+9/4+4=0,\qquad
g(k,\ell')=-5/2+3/2=-1.
$$

[商計量のスクリーン表示](#prop-aqg9-screen-realization)により、$g(k,X)=0$、$g(\ell,X)=-1$ なので旧射影は $PX=X-k=(0,0,3,0)$。一方 $g(\ell',X)=-5/2+3/2+6=5$ なので新射影は

$$
P'X=X+5k=(6,6,3,0)=PX+6k.
$$

二乗はそれぞれ $9$ と $-36+36+9=9$ である。両者は時空内の異なるベクトルだが、[商計量の定理](#thm-aqg9-quotient-metric)で同じ元を表す。
<!-- solution-end -->

<a id="ex-aqg9-b02"></a>

### 演習 AQG9-B2：斜めの切断面

- Level: B
- 狙い: 切断面に適合する補助光的法線

平坦計量 $\operatorname{diag}(-1,1,1,1)$ の $N=\{t=x\}$ で切断面 $S=\{(y,y,y,z):y,z\in\mathbb R\}$ を取る。$k=(1,1,0,0)$ を固定し、切断面の誘導計量と $g(k,\ell)=-1$ を満たす光的法線 $\ell\perp T_pS$ を求めよ。

<!-- solution-start -->
#### 詳細解答

接基底は $E_1=(1,1,1,0)$、$E_2=(0,0,0,1)$。$aE_1+bE_2=ck$ なら空間の第3、第4成分から $a=b=0$ なので横断条件を満たす。内積は $g(E_1,E_1)=-1+1+1=1$、$g(E_2,E_2)=1$、$g(E_1,E_2)=0$ で、誘導計量は単位行列である。

$\ell=(u,v,w,h)$ と置く。規格化は $-u+v=-1$、切断面への直交性は $-u+v+w=0,\ h=0$。従って $v=u-1,w=1,h=0$。光的条件は

$$
-u^2+(u-1)^2+1=-2u+2=0.
$$

$u=1$、従って $\ell=(1,0,1,0)$。これを戻すと $g(\ell,\ell)=0,\ g(k,\ell)=-1,\ g(E_1,\ell)=g(E_2,\ell)=0$ が全て成立する。[横断切断面の命題](#prop-aqg9-cut-metric)の一意性とも一致する。
<!-- solution-end -->

<a id="ex-aqg9-b03"></a>

### 演習 AQG9-B3：非アフィン媒介を直す

- Level: B
- 狙い: 規格化と測地線の媒介変数

平坦な光線 $t=x=s>0,\ y=z=0$ のアフィン接ベクトルを $K_0=d/ds$ とする。$k=s^2K_0$ としたとき $\nabla_k k=\kappa k$ の $\kappa$ と、$f(1)=1$ を満たす正の関数 $f$ で $fk$ をアフィン接ベクトルにするものを求めよ。

<!-- solution-start -->
#### 詳細解答

平坦座標で $\nabla_{K_0}K_0=0$、$K_0(s)=1$ である。積の微分則から

$$
\nabla_k k=s^2 K_0(s^2)K_0+s^4\nabla_{K_0}K_0=2s^3K_0=2s k.
$$

従って $\kappa=2s$。[光的法線の測地線性](#prop-aqg9-generator-geodesic)の規格化変更式により $k(f)+2sf=0$ とすればよい。ここで $s$ は問題で指定された元のアフィン媒介変数であり、$k$ 自身の媒介変数ではない。

$f'(s)=df/ds$ と書くと $k(f)=s^2K_0(f)=s^2f'(s)$。$s>0,f>0$ なので $s^2f$ で割り、連鎖律 $d(\log f)/ds=f'/f$ を使うと

$$
f'(s)/f(s)=-2/s,\quad
\log f(s)-\log f(1)=-2\log s.
$$

$f(1)=1$ より $f=s^{-2}>0$、$fk=K_0$ となる。$s=0$ ではこの変換は定義できないので、指定された $s>0$ が必要である。
<!-- solution-end -->

<a id="ex-aqg9-c01"></a>

### 演習 AQG9-C1：変形した光円錐切断面の面積

- Level: C
- 狙い: 核・横断性・面積を統合する

平坦時空の未来光円錐 $t=r>0$（$r=\sqrt{x^2+y^2+z^2}$）で、$R(\theta)=a(1+\epsilon\cos\theta)$、$a>0,\ |\epsilon|<1$ とする。切断面 $r=R(\theta)$ の横断性と誘導計量を確認し、全表面積を求めよ。半径 $a$ の球面の面積と比較せよ。

<!-- solution-start -->
#### 詳細解答

$R\ge a(1-|\epsilon|)>0$ なので先端を含まない。方向 $\mathbf n$（単位空間ベクトル）ごとに半径 $a(1+\epsilon n_z)$ を選ぶ滑らかな面である。[AQG3の球面切断の計算](../AQG3/index.md#prop-aqg3-cut-area)から円錐上の誘導形式は

$$
\gamma=r^2(d\theta^2+\sin^2\theta\,d\phi^2)
$$

で、核は円錐上の $\partial_r$ 方向である。角度の正則な座標で切断面の接基底は

$$
E_\theta=\partial_\theta-a\epsilon\sin\theta\,\partial_r,\qquad E_\phi=\partial_\phi.
$$

角度成分が独立なので線形結合が核に入るのは両係数が零のときだけである。極でも方向 $\mathbf n$ の別の局所座標を使えば、切断面から方向球面への写像が逆を持つため同じ横断性が成立する。

$\gamma(\partial_r,Y)=0$ なので半径微分の項は全て消える。従って $h_{\theta\theta}=R^2$、$h_{\phi\phi}=R^2\sin^2\theta$、$h_{\theta\phi}=0$ であり、面積密度は $R^2\sin\theta$。

角度座標の極と継ぎ目は二次元面の中の点と滑らかな曲線なので面積零であり、滑らかな面積密度を正則座標で積分して全体の面積を得る。$u=\cos\theta$ と置くと $du/d\theta=-\sin\theta$ で、$\theta:0\to\pi$ に対応して $u:1\to-1$ となる。置換積分で向きを反転すると

$$
A=2\pi a^2\int_0^\pi(1+\epsilon\cos\theta)^2\sin\theta\,d\theta
=2\pi a^2\int_{-1}^1(1+2\epsilon u+\epsilon^2u^2)\,du.
$$

定数項、一次項、二次項の積分はそれぞれ

$$
[u]_{-1}^1=2,\qquad [u^2/2]_{-1}^1=0,\qquad [u^3/3]_{-1}^1=2/3
$$

なので

$$
A=4\pi a^2(1+\epsilon^2/3).
$$

$\epsilon=0$ で半径 $a$ の球面に戻り、$\epsilon\ne0$ では面積が $4\pi a^2\epsilon^2/3$ だけ増える。これは代表元の変更ではなく、光線上の異なる点を切断面として選んだことによる差である。
<!-- solution-end -->

## 6. 次講への接続

光的境界で逆行列を使うべき対象は三次元の退化形式ではなく、二次元の商計量または横断切断面の計量です。光線をアフィン媒介にし、同じ光線を追って切断面を変えると、次講ではその面積の変化を膨張とせん断によって記述できます。曲率との関係には[GR34の光的スクリーンと光学分解](../../GR/GR34/index.md#def-gr34-null-optics)を用います。
