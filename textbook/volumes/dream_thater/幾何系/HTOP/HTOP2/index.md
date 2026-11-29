# HTOP2 ファイブレーションとホモトピー持上げ・長完全列

[HTOP1の対のホモトピー長完全列](../HTOP1/index.md#thm-htop1-exact) は部分空間とそれを含む空間を結びました。

今回は連続写像 $p:E\to B$ の逆像を調べます。

例えば積 $E=B\times F$ から第1成分を取り出せば、$B$ の各点の上には $F$ のコピーが載っています。

$B$ 内で点を動かしたとき、その動きを $E$ 内へ移せれば、$B$ のホモトピー群を逆像と $E$ の情報から計算できます。

## 1. ホモトピーを持ち上げる

$I=[0,1]$ とします。$p:E\to B$ の各点の逆像を空間として調べたいので、写像の出発側・到着側と一点の逆像に名前を付けます。

点 $b\in B$ に対して $p^{-1}(\{b\})$ は $b$ に写る点全体であり、逆写像の存在を仮定しません。

<a id="def-htop2-fiber"></a>

<!-- formal-statement-start -->
> **定義（ファイバー・全空間・底空間）**
> 位相空間の間の連続写像 $p:E\to B$ に対し、$E$ を全空間、$B$ を底空間という。点 $b\in B$ 上のファイバーは部分空間位相を備えた逆像

$$
F_b=p^{-1}(\{b\})
$$

> である。
<!-- formal-statement-end -->

像がこの集合に入る連続写像は、[部分空間位相での連続性判定](../../../基礎科目/TOP/TOP1/index.md#prop-top1-subspace-universal) によりファイバーへの写像としても連続です。

<!-- definition-example-start: def-htop2-fiber -->
**定義の確認**

$p:\mathbb R^2\to\mathbb R$ を $p(x,y)=x$ とする射影は連続で、全空間は $\mathbb R^2$、底空間は $\mathbb R$ です。

$b=0$ の逆像は $x=0$ を満たす点全体、すなわち $\{(0,y):y\in\mathbb R\}$ です。

部分空間位相で縦軸となります。$a(y)=(0,y)$ と $c(0,y)=y$ を取ると、[積位相の普遍性](../../../基礎科目/TOP/TOP1/index.md#thm-top1-product-universal) と部分空間位相での連続性判定により両写像は連続です。

$$
c(a(y))=y,\qquad a(c(0,y))=(0,y).
$$

従って [同相写像の定義](../../../基礎科目/TOP/TOP2/index.md#def-top2-homeomorphism) により $\mathbb R$ と同相です。
<!-- definition-example-end -->

[持上げ](../../ATOP/ATOP5/index.md#def-atop5-lift) は $B$ への写像と合成が一致する $E$ への写像でした。今回は初期の持上げだけを指定して、それをホモトピー全体へ延長できるかを問います。

$I^k$ は $k$ 個の区間の直積（$I^0$ は一点）です。$u\in I^k$ は動かす点、$t\in I$ は変形の時刻です。

$$
H(-,0):u\longmapsto H(u,0)
$$

は初期時刻の写像を表します。チルダ付きの $\widetilde H$ は全空間での持上げの候補です。

<a id="def-htop2-serre"></a>

<!-- formal-statement-start -->
> **定義（Serreファイブレーション）**
> 連続写像 $p:E\to B$ が次の性質を持つとき、Serreファイブレーションという。任意の整数 $k\ge0$、連続写像 $H:I^k\times I\to B$、連続写像 $g:I^k\to E$ で

$$
p\circ g=H(-,0)
$$

> を満たすものに対し、連続写像 $\widetilde H:I^k\times I\to E$ が存在し、

$$
p\circ\widetilde H=H,\qquad
\widetilde H(-,0)=g
$$

> を満たす。この性質を立方体に対するホモトピー持上げ性という。$I^0$ は一点とする。
<!-- formal-statement-end -->

定義の二つの条件は次の可換図式で表せます。左の矢印は $u\mapsto(u,0)$、右の矢印は $p$ です。斜めの矢印は求める持上げで、二つの三角形の合成が一致します。

    I^k  ---- g ----> E
     |            ↗   |
     |       H~ /     | p
     v         /      v
    I^k × I --- H --> B

<!-- definition-example-start: def-htop2-serre -->
**定義の確認**

$E=B\times F$、$p(b,z)=b$ とします。$F$ は任意の位相空間です。初期条件 $p\circ g=H(-,0)$ により $g$ の第1成分は $H(u,0)$ です。第2成分の射影を $\operatorname{pr}_2$ と書き、$h=\operatorname{pr}_2\circ g$ と定めれば $h$ は連続で、$g(u)=(H(u,0),h(u))$ です。

$$
\widetilde H(u,t)=(H(u,t),h(u))
$$

と置けば [積位相の普遍性](../../../基礎科目/TOP/TOP1/index.md#thm-top1-product-universal) により連続です。$h$ は $t$ に依存しません。二つの条件を別々に確認すると

$$
p(\widetilde H(u,t))=H(u,t),
$$

$$
\widetilde H(u,0)=(H(u,0),h(u))=g(u).
$$

任意の $k,H,g$ について成立するので定義を満たします。
<!-- definition-example-end -->

Serreファイブレーションでは持上げの一意性は要求しません。

例えば $\mathbb R\to\{*\}$ では初期値 $0$ から定値道も $t\mapsto t$ も同じ底空間の定値道を持ち上げます。

一方、[位相的直和](../../../基礎科目/TOP/TOP2/index.md#def-top2-disjoint-union) $\{0\}\sqcup(0,1]$ から $[0,1]$ へ各点を同じ実数に送る写像は、各片で連続なので [直和から出る写像の連続性判定](../../../基礎科目/TOP/TOP2/index.md#prop-top2-disjoint-union-universal) により連続で、全射です。

しかし $k=0$、$H(t)=t$、初期値を孤立点 $0$ とすると、持上げの像は両方の片に交わる必要があります。各片は開かつ閉なので像は連結にならず、[連結空間の連続像は連結](../../../基礎科目/TOP/TOP3/index.md#thm-top3-continuous-image) に反します。

全射だけでは不十分です。

すべての位相空間をパラメータとして許す持上げ性もありますが、本講では立方体に限った性質で議論します。また、定義は全射を要求しません。以下の基点付き計算では選んだ点 $e\in E$ と $b=p(e)$ を用います。

## 2. 側面も指定した持上げ

長完全列では初期値だけでなく基点を固定する必要があります。[相対ホモトピー群](../HTOP1/index.md#def-htop1-relative) と同じく、$m\ge1$ に対し立方体の上面以外の面の合併を

$$
J_m=(I^{m-1}\times\{0\})
\cup(\partial I^{m-1}\times I)
$$

と書きます。上面の周囲は $J_m$ に含まれます。以下では $I^0$ の境界は空集合とします。

<a id="lem-htop2-horn-lifting"></a>

<!-- formal-statement-start -->
> **補題（固定面付き持上げ）**
> Serreファイブレーション $p:E\to B$、整数 $m\ge1$、連続写像 $f:I^m\to B$ と $a:J_m\to E$ が

$$
p\circ a=f|_{J_m}
$$

> を満たすなら、$p\circ\widetilde f=f$ かつ $\widetilde f|_{J_m}=a$ を満たす連続写像 $\widetilde f:I^m\to E$ が存在する。
<!-- formal-statement-end -->

この補題は底面だけの持上げ性から、側面も指定できることを示します。立方体の境界上で底面を $J_m$ に広げ、残りを上面へ縮める座標変換を作ります。

<!-- proof-start -->
### 証明

$m=1$ は定義の $k=0$ です。$m\ge2$ では横方向の座標を線形に変換して $C=[-1,1]^{m-1}\times I$ とします。横座標 $u=(u_1,\ldots,u_{m-1})$ に対し $r=\max_{1\le i\le m-1}|u_i|$ と置きます。

底面の点 $(u,0)$ を次の点 $q(u)$ へ移します。

$$
q(u)=
\begin{cases}
(2u,0)&0\le r\le1/2,\\
(u/r,2r-1)&1/2\le r\le1.
\end{cases}
$$

$r=1/2$ では $u/r=2u$、$2r-1=0$ なので両片は一致します。境界 $r=1$ は上面の周囲へ移ります。第1片は底面を覆い、第2片は側面を覆います。像を $(v,s)$ と書くと逆写像は

$$
q^{-1}(v,s)=
\begin{cases}
v/2 & s=0,\\
(s+1)v/2 & \max_i|v_i|=1.
\end{cases}
$$

です。第2片の座標の関係を解くと

$$
s=2r-1\ \Longrightarrow\ r=(s+1)/2,
$$

$$
v=u/r\ \Longrightarrow\ u=rv=(s+1)v/2.
$$

逆写像の二つの式も $s=0$ で一致します。有限閉集合上で一致する連続写像は、閉集合の逆像が各片で閉であり、その有限和も閉となるため連続です。従って $q$ と $q^{-1}$ は連続です。

高さを反転した写像 $q'(u)$ を、$q(u)$ の第2成分を $1$ から引いたものとして作ります。これは横立方体から上面と側面の合併への同相で、$r=1$ の点を底面の周囲へ送ります。

境界上の写像を底面では $q$、上面と側面の合併では $(v,s)\mapsto((q')^{-1}(v,s),1)$ と定めます。共通部分の底面周囲では両者が $(u,1)$ となって一致します。像は $J_m$ と上面であり、その共通部分でも逆が一致するので、貼り合わせにより境界の同相になります。

中心 $c=(0,1/2)$ から境界までの放射線を用います。中心以外の点は一意に $c+\lambda(z-c)$（$z$ は境界上、$0<\lambda\le1$）と表せます。境界の同相を $h_\partial$ として

$$
h(c+\lambda(z-c))=c+\lambda(h_\partial(z)-c)
$$

と置き、$h(c)=c$ とします。中心 $c$ から点 $(u,t)\ne c$ への変位を境界まで拡大すると

$$
\lambda=\max(r,2|t-1/2|),\qquad
z=c+\frac{(u,t)-c}{\lambda}.
$$

$\lambda>0$ なので中心以外で連続です。中心に近づくと $\lambda\to0$ で、$h_\partial(z)$ は有界な立方体の境界上にあるため像と中心の距離も零になります。逆写像も $h_\partial^{-1}$ を同じ方法で延長すれば得られます。従って $h$ は底面を $J_m$ に送る同相です。

元の座標に戻した同相も $h$ と書きます。$f\circ h$ の初期持上げとして $a\circ h$ の底面への制限を取ります。底面では $h(x)\in J_m$ なので $p(a(h(x)))=f(h(x))$ です。

[Serreファイブレーションの定義](#def-htop2-serre) を $k=m-1$ に適用し、$p\circ L=f\circ h$ を満たす持上げ $L$ を得ます。$\widetilde f=L\circ h^{-1}$ と置けば

$$
p\circ\widetilde f=f\circ h\circ h^{-1}=f.
$$

$x\in J_m$ なら $h^{-1}(x)$ は底面に属するので

$$
\widetilde f(x)=L(h^{-1}(x))=a(x).
$$

従って指定面を保ちます。
<!-- proof-end -->

## 3. 局所的に積になっている場合

次講の球面の計算では、全体では積とは限らない写像を使います。底空間の小さい開集合 $U$ ごとに $p^{-1}(U)$ が $U\times K$ に同相で、写像 $p$ が第1成分に対応するなら、局所的には第1節と同じ方法を使えます。各近傍での第2成分 $K$ はそこで選んだ位相空間です。$\operatorname{pr}_1:U\times K\to U$ は第1成分への射影です。

<a id="thm-htop2-local-product"></a>

<!-- formal-statement-start -->
> **定理（局所積表示からの持上げ性）**
> 連続写像 $p:E\to B$ について、任意の点 $b\in B$ の開近傍 $U$ と位相空間 $K$ が存在し、同相

$$
\phi:p^{-1}(U)\longrightarrow U\times K
$$

> が $p=\operatorname{pr}_1\circ\phi$ を満たすとする。ただしこの等式は $p^{-1}(U)$ 上で考える。このとき $p$ はSerreファイブレーションである。
<!-- formal-statement-end -->

異なる近傍で持上げを別々に作ると、共通部分で一致するとは限りません。そこで小立方体の低次元の面から作り、すでに指定された値を保つように第2成分を延長します。

<!-- proof-start -->
### 証明

まず整数 $m\ge1$ に対し $C=[-1,1]^{m-1}\times I$ から $J_m$（同じ横座標に変更したもの）への連続な写像 $R$ で、$J_m$ 上は恒等となるものを作ります。

横座標の最大絶対値を $r=\max_i|u_i|$ とし、$m=1$ では $r=0$ とします。点 $(0,2)$ から $(u,t)$ を通る半直線を伸ばすと、底面までの倍率は $2/(2-t)$、$r>0$ のとき側面までの倍率は $1/r$ です。小さい方の倍率なら両方の座標条件を保てます。

$$
\lambda=\frac1{\max(r,(2-t)/2)},\qquad
R(u,t)=(\lambda u,\,2+\lambda(t-2)).
$$

分母は $1/2$ 以上です。

$1\le\lambda\le2/(2-t)$ かつ $\lambda r\le1$ なので

$$
0\le2-\lambda(2-t)\le t,\qquad
\lambda r\le1.
$$

従って高さと横座標は立方体内にあります。

最大値が $(2-t)/2$ なら高さが零、最大値が $r$ なら横座標の最大絶対値が1になります。

従って像は $J_m$ に入ります。

底面または側面上では分母が1なので $R$ は恒等です。

線形座標変換で任意の小直方体にもこの写像を作れます。

次に、定義の $H:I^k\times I\to B$ と初期持上げ $g$ を取ります。

局所積表示の開近傍 $U$ の逆像 $H^{-1}(U)$ はコンパクト距離空間 $I^{k+1}$ の開被覆です。

[Lebesgue数補題](../../ATOP/ATOP5/index.md#lem-atop5-lebesgue-number) により、ある $\delta>0$ があり、直径が $\delta$ 未満の部分集合は一つの開被覆要素に含まれます。

各座標を $N$ 等分し、$\sqrt{k+1}/N<\delta$ とします。各閉小立方体の二点間では各座標の差が高々 $1/N$ なので、Euclid距離は高々 $\sqrt{k+1}/N$ です。従って各小立方体（およびその面）は一つの $H^{-1}(U)$ に含まれ、像は $U$ に入ります。時間の区間を下から順に処理します。一つの時間区間 $[j/N,(j+1)/N]$ では、空間側の格子の頂点、辺、二次元面、という順で次元を上げ、各空間セル $Q$ と時間区間の積へ延長します。

その積の底面には直前の時間までの持上げがあり、側面には低次元のセルで作った持上げがあります。これらは互いに共通部分で一致するので、有限閉集合上の貼り合わせにより連続な写像 $a$ になります。セル全体の像を含む $U$ を選びます。指定面上で $p(a(x))=H(x)\in U$ なので $a(x)\in p^{-1}(U)$ です。局所積表示の条件から

$$
\operatorname{pr}_1(\phi(a(x)))=p(a(x))=H(x).
$$

従って $\phi(a(x))=(H(x),w(x))$ と書けます。第2成分 $w=\operatorname{pr}_2\circ\phi\circ a$ は指定面上で連続です。ここではセルに合わせて線形座標変換した $R$ を用います。

$$
L(x)=\phi^{-1}(H(x),w(R(x)))
$$

と置きます。$R$ の像が指定面に入るので $w(R(x))$ は全セルで定義され、積写像と $\phi^{-1}$ の連続性から $L$ も連続です。指定面上では $R(x)=x$ なので

$$
L(x)=\phi^{-1}(H(x),w(x))=a(x).
$$

全セルで局所積表示の条件を使えば

$$
p(L(x))=\operatorname{pr}_1(\phi(L(x)))=H(x).
$$

従って既存の値を保ちます。隣接セルは共通部分で既存の値を使うため一致します。

有限個の空間セルと時間区間を処理すれば全体の連続な持上げを得ます。$k=0$ の場合も、頂点の時間区間から順に処理する同じ構成です。初期面は一度も変更していません。
<!-- proof-end -->

[被覆写像](../../ATOP/ATOP5/index.md#def-atop5-covering-map) では均等被覆近傍上のシート集合を離散位相の空間 $K$ とし、各シートを $U\times\{\lambda\}$ に対応させれば局所積表示が得られます。各シートは開でその制限写像は同相なので、貼り合わせた写像とその逆は連続です。従って [局所積表示からの持上げ性](#thm-htop2-local-product) により被覆写像はSerreファイブレーションです。例えば [円周の実直線による被覆](../../ATOP/ATOP5/index.md#prop-atop5-circle-cover) も該当します。

## 4. 相対類を底空間へ移す

$p:E\to B$ をSerreファイブレーション、$e\in E$、$b=p(e)$、$F=p^{-1}(\{b\})$ とします。

[相対ホモトピー群](../HTOP1/index.md#def-htop1-relative) の代表元 $f:I^n\to E$ は $J_n$ 上で $e$、上面で $F$ に値を取ります。すると $p\circ f$ は全境界で $b$ となるので、[高次ホモトピー群](../HTOP1/index.md#def-htop1-absolute) の代表元です。

<a id="thm-htop2-relative-isomorphism"></a>

<!-- formal-statement-start -->
> **定理（ファイブレーションの相対類と底空間）**
> Serreファイブレーション $p:E\to B$、$e\in E$、$b=p(e)$、$F=p^{-1}(\{b\})$、整数 $n\ge1$ に対し、写像

$$
P_n:\pi_n(E,F,e)\longrightarrow\pi_n(B,b),
\qquad [f]\longmapsto[p\circ f]
$$

> は $n\ge2$ で群同型、$n=1$ で基点付き集合の全単射である。
<!-- formal-statement-end -->

核心は、底空間の写像を持ち上げられるだけでなく、底空間での変形も両端の持上げを指定して持ち上げられることです。後者を示せば持上げの選び方に依存しません。

<!-- proof-start -->
### 証明

相対ホモトピーに $p$ を合成すると、上面は $b$ となるので全境界を固定したホモトピーになります。従って $P_n$ は定義できます。$n\ge2$ では[ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group) の第1座標での連結と合成が交換するので群準同型です。定値写像の類は定値写像の類に移ります。

**全射性。** 底空間の絶対代表元 $v:I^n\to B$ を取ります。

$J_n$ 上で $v=b$ なので、そこに定値写像 $e$ を指定できます。

[固定面付き持上げ](#lem-htop2-horn-lifting) により $\widetilde v:I^n\to E$ が得られます。

上面では $p\widetilde v=v=b$ だから $\widetilde v$ は $F$ に入ります。

よって相対類 $[\widetilde v]$ は $P_n$ で $[v]$ に移ります。

**単射性。** 相対代表元 $f_0,f_1:I^n\to E$ の像が等しいとします。

全境界を $b$ に固定するホモトピー $H(u,t,s)$ があり、$H(-,-,0)=pf_0$、$H(-,-,1)=pf_1$ です。

ここで $(u,t)\in I^n$ は代表写像の座標、$s\in I$ はホモトピーの時刻です。$pf_i$ は $p\circ f_i$ の略記です。

$I^{n+1}$ のうち $t=1$ の面を除く面の合併に、$s=0$ では $f_0$、$s=1$ では $f_1$、$J_n\times I$ 上では $e$ を指定します。

重なる部分では $f_0,f_1$ の相対条件により値が一致します。

有限個の閉面の貼り合わせなので連続で、合成は $H$ の制限です。

座標を $(u,s,t)$ の順に並べ替えると、この指定面はちょうど $J_{n+1}$ です。

[固定面付き持上げ](#lem-htop2-horn-lifting) を適用すると全体への持上げが得られます。

各時刻 $s$ で $J_n$ 上は $e$、上面 $t=1$ は $H=b$ なので $F$ に入ります。

両端が $f_0,f_1$ の相対ホモトピーです。

従って $[f_0]=[f_1]$ です。

$n=1$ でも $u$ は一点であり、$s=0,1$ と $t=0$ の三辺を指定した正方形の議論になります。群の核を使わず単射性を示したので、この場合も全単射です。
<!-- proof-end -->

## 5. ファイバーの長完全列

底空間の球面を持ち上げると、上面にファイバー内の写像が残ります。その写像の類が、底空間の類とファイバーの一つ下の次数を結ぶ橋になります。[相対類と底空間の定理](#thm-htop2-relative-isomorphism) の全単射 $P_n$ の逆写像で相対類を選び、[相対ホモトピーの境界写像](../HTOP1/index.md#def-htop1-boundary) で上面を読む操作を合成します。$\pi_0(F,e)$ は道連結成分の集合で、$e$ の成分を基点とします。ここで $\partial$ は境界写像であり微分演算子ではありません。

<a id="def-htop2-connecting"></a>

<!-- formal-statement-start -->
> **定義（ファイブレーションの接続写像）**
> Serreファイブレーション $p:E\to B$、$e\in E$、$b=p(e)$、$F=p^{-1}(\{b\})$ に対し、整数 $n\ge1$ の接続写像を

$$
\delta_n:\pi_n(B,b)\to\pi_{n-1}(F,e),
\qquad \delta_n=\partial\circ P_n^{-1}
$$

> とする。$\partial$ は対 $(E,F,e)$ の境界写像で、$P_n$ は前節で得た全単射である。$n=1$ の到着先は道連結成分の基点付き集合である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop2-connecting -->
**定義の確認**

[ファイブレーションの相対類と底空間](#thm-htop2-relative-isomorphism) によって $P_n^{-1}$ が定まります。[相対ホモトピーの境界写像](../HTOP1/index.md#def-htop1-boundary) は持上げの上面の類を取ります。

例えば $E=B\times K$、$e=(b,z)$ の場合、任意の絶対代表元 $v$ の持上げを $(v,z)$ と取れます。

積の射影は [Serreファイブレーションの定義の確認](#def-htop2-serre) で示したとおり持上げ性を満たします。$\widetilde v(x)=(v(x),z)$ は連続で、$p\circ\widetilde v=v$ です。全境界で $v(x)=b$ なので $J_n$ と上面の両方で $(b,z)$ になります。

$$
P_n[\widetilde v]=[v],\qquad
\delta_n[v]=\partial[\widetilde v].
$$

従って接続写像の値はファイバーの定値写像の類（$n=1$ では $z$ の成分）です。
<!-- definition-example-end -->

$n=1$ ではループの持上げの終点が属するファイバーの成分を読みます。$n=2$ では持上げの上辺のループを読みます。上面を読む向きをHTOP1と合わせており、逆走による符号変更を行っていません。

$i:F\hookrightarrow E$ は包含写像です。$i_*,p_*$ は代表写像にそれぞれ $i,p$ を合成して得る写像で、次数零では道連結成分を送ります。[対のホモトピー長完全列](../HTOP1/index.md#thm-htop1-exact) と同様、各内部位置で完全とは直前の写像の像が直後の写像の基点の逆像に等しいことです。群準同型ではこの逆像を核と呼びます。

<a id="thm-htop2-long-exact"></a>

<!-- formal-statement-start -->
> **定理（ファイブレーションのホモトピー長完全列）**
> Serreファイブレーション $p:E\to B$、$e\in E$、$b=p(e)$、$F=p^{-1}(\{b\})$ とし、$i:F\hookrightarrow E$ を包含とする。次の列は各内部位置で完全である。

$$
\cdots\to\pi_n(F,e)\xrightarrow{i_*}
\pi_n(E,e)\xrightarrow{p_*}\pi_n(B,b)
$$

$$
\xrightarrow{\delta_n}\pi_{n-1}(F,e)\to\cdots
$$

$$
\to\pi_1(E,e)\xrightarrow{p_*}\pi_1(B,b)
\xrightarrow{\delta_1}\pi_0(F,e)
$$

$$
\xrightarrow{i_*}\pi_0(E,e)\xrightarrow{p_*}\pi_0(B,b).
$$

> 群の間では準同型であり、成分集合を含む位置では基点の逆像による完全性をいう。最後の写像の全射性は主張しない。
<!-- formal-statement-end -->

証明の仕組みは、対の長完全列の相対項だけを底空間の項に交換することです。

<!-- proof-start -->
### 証明

[対のホモトピー長完全列](../HTOP1/index.md#thm-htop1-exact) を $(E,F,e)$ に適用します。絶対類から相対類への写像を $j_*$ とすると、代表元を変えないので

$$
P_n j_*[f]=[p\circ f]=p_*[f].
$$

また定義によって $\delta_n P_n=\partial$ です。[ファイブレーションの相対類と底空間](#thm-htop2-relative-isomorphism) により $P_n$ は全単射で、各 $n\ge1$ について基点を保ちます。

$\pi_n(E,e)$ では $\ker p_*=\ker j_*=\operatorname{im}i_*$ です。

$\pi_n(B,b)$ では $\delta_n[v]$ が基点であることは $P_n^{-1}[v]$ が $\partial$ の基点の逆像に入ることと同値です。

完全性によりその逆像は $\operatorname{im}j_*$ に等しいので

$$
\delta_n^{-1}(\{\text{基点}\})
=P_n(\operatorname{im}j_*)
=\operatorname{im}p_*.
$$

ここで $\delta_n^{-1}$ は集合の逆像であり、$\delta_n$ の逆写像ではありません。$n=1$ でも基点付き集合の等式として成立します。

$\pi_{n-1}(F,e)$ では $P_n^{-1}$ が全射なので $\operatorname{im}\delta_n=\operatorname{im}\partial$ です。対の完全性によってこれは $i_*$ の基点の逆像に等しくなります。特に $n=1$ での成分集合でも同じ等式が成立します。

残る $\pi_0(E,e)$ では $F$ の点は $p$ で $b$ に移るので $\operatorname{im}i_*$ は $p_*$ の基点の逆像に含まれます。

逆に $x\in E$ の像が $B$ の基点成分に入るなら、$p(x)$ から $b$ への道が存在します。

その道を $H:I\to B$ とすると $H(0)=p(x)$、$H(1)=b$ です。[Serreファイブレーションの定義](#def-htop2-serre) を $k=0$、初期値 $x$ に適用して道 $\widetilde H$ を得ます。$p(\widetilde H(1))=H(1)=b$ なので $\widetilde H(1)\in F$ です。

従って $x$ の成分は $\operatorname{im}i_*$ に入ります。

群の間の準同型性は合成と上面制限が連結を保つこと、および $n\ge2$ における $P_n$ の群同型性から従います。
<!-- proof-end -->

## 6. 二つの計算

### 積の場合

$E=B\times K$ とし、第1成分への射影を考えます。[接続写像の定義の確認](#def-htop2-connecting) で積の射影の接続写像がすべて基点を取ることを示しました。[ファイブレーションのホモトピー長完全列](#thm-htop2-long-exact) の群の部分は従って

$$
1\to\pi_n(K,z)\xrightarrow{i_*}\pi_n(E,e)
\xrightarrow{p_*}\pi_n(B,b)\to1
$$

となります（$n\ge1$、端の $1$ は自明群）。写像 $s(x)=(x,z)$ は $p\circ s=\operatorname{id}_B$ を満たします。さらに代表元とホモトピーを成分ごとに分ければ

$$
\pi_n(B\times K,(b,z))
\cong\pi_n(B,b)\times\pi_n(K,z).
$$

実際、$f$ を二成分に分け、逆に二つの写像を組にすると全境界条件を保ち、ホモトピーも同じ方法で組にできます。連結は両成分で一致するので群同型です。

<a id="ref-htop2-circle-higher-groups"></a>

### 円周の被覆の場合

$p:\mathbb R\to S^1$ を $p(x)=(\cos 2\pi x,\sin 2\pi x)$ とし、$e=0$、$b=(1,0)$ とします。

[円周の実直線による被覆](../../ATOP/ATOP5/index.md#prop-atop5-circle-cover) により $F=p^{-1}(\{p(0)\})=\mathbb Z$ です。各整数 $m$ は $(m-1/2,m+1/2)\cap\mathbb Z=\{m\}$ によりファイバー内で開な一点集合となるので、離散空間です。

連結な $I^n$ から $F$ への絶対写像は基点を取るので定値です。

従って $n\ge1$ で $\pi_n(F,0)$ は自明群です。

$\mathbb R$ の絶対代表元 $f$ は $(1-s)f$ により基点固定で縮むため、$\pi_n(\mathbb R,0)$ も自明群です。

[ファイブレーションのホモトピー長完全列](#thm-htop2-long-exact) の $n\ge2$ の部分から

$$
1\to\pi_n(S^1,b)\to1
$$

となり $\pi_n(S^1,b)$ は自明群です。一方 $n=1$ の接続写像の値は整数の成分です。整数 $m$ に対するループ

$$
v_m(t)=(\cos 2\pi mt,\sin 2\pi mt)
$$

の持上げは $t\mapsto mt$ なので $\delta_1[v_m]=m$ の成分です。[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) の巻き数と一致します。ただし一般の $\pi_0(F,e)$ は群ではなく、この整数表示はこの例に特有です。

## 7. 演習

### 演習 HTOP2-A1：積の持上げ

- Level: A

$p:\mathbb R^2\to\mathbb R$ を第1成分の射影とする。$H(u,t)=u+t$、$g(u)=(u,u^2)$（$u,t\in I$）について持上げを二つ作り、初期条件を確認せよ。

<!-- solution-start -->
**詳細解答**

$\widetilde H_1(u,t)=(u+t,u^2)$ と $\widetilde H_2(u,t)=(u+t,u^2+t)$ はともに連続です。

[Serreファイブレーションの持上げ条件](#def-htop2-serre) に従い、第1成分と初期時刻を確認します。

$$
p\widetilde H_1(u,t)=p\widetilde H_2(u,t)=u+t=H(u,t),
$$

$$
\widetilde H_1(u,0)=\widetilde H_2(u,0)=(u,u^2)=g(u).
$$

$t>0$ では第2成分が異なるため、持上げは一意ではありません。
<!-- solution-end -->

### 演習 HTOP2-A2：固定面への写像

- Level: A

[局所積表示からの持上げ性](#thm-htop2-local-product) の証明で作った $R$ を横座標 $u=1/4,t=1/2$ と $u=3/4,t=3/4$ に適用し、像がどの面に入るかを求めよ。

<!-- solution-start -->
**詳細解答**

第1点では $r=1/4$、$(2-t)/2=3/4$ なので $\lambda=4/3$ です。

$$
R(1/4,1/2)=(1/3,\,2-(4/3)(3/2))=(1/3,0).
$$

底面に入ります。第2点では $r=3/4$、$(2-t)/2=5/8$ なので $\lambda=4/3$ です。

$$
R(3/4,3/4)=(1,\,2-(4/3)(5/4))=(1,1/3).
$$

右側面に入ります。両方とも上面以外の面に入ることが具体的に確かめられます。
<!-- solution-end -->

### 演習 HTOP2-A3：被覆の接続写像

- Level: A

円周の実直線による被覆で、ループ $v(t)=(\cos 6\pi t,-\sin 6\pi t)$ の $\delta_1[v]$ を求めよ。

<!-- solution-start -->
**詳細解答**

$p(x)=(\cos 2\pi x,\sin 2\pi x)$ に対し $w(t)=-3t$ と取ります。

$w(0)=0$ であり、余弦の偶性と正弦の奇性から

$$
p(w(t))=(\cos(-6\pi t),\sin(-6\pi t))
=(\cos 6\pi t,-\sin 6\pi t)=v(t).
$$

従って $w$ は初期値を満たす持上げで、$w(1)=-3$ です。

[ファイブレーションの接続写像](#def-htop2-connecting) は上面、すなわち終点の成分を読むので $\delta_1[v]$ は $-3$ の成分です。

離散集合 $\mathbb Z$ では各点が別成分になります。
<!-- solution-end -->

### 演習 HTOP2-A4：ファイブレーションでない写像

- Level: A

包含 $p:\{0\}\hookrightarrow I$ がSerreファイブレーションでないことを示せ。

<!-- solution-start -->
**詳細解答**

$k=0$ とし、底空間の道 $H(t)=t$、初期写像 $g=0$ を取ります。$p(g)=H(0)=0$ です。任意の持上げ候補は値域が一点なので定値で、合成 $p\widetilde H$ は常に零です。しかし $H(1)=1$ です。[Serreファイブレーション](#def-htop2-serre) の持上げ条件が破れます。
<!-- solution-end -->

### 演習 HTOP2-B1：局所積表示の適用

- Level: B

$p:S^1\times I\to S^1$ を射影とする。$U=S^1$ として局所積表示の条件を確認し、$n\ge2$ の $\pi_n(S^1\times I,((1,0),0))$ を求めよ。

<!-- solution-start -->
**詳細解答**

$p^{-1}(U)=S^1\times I$ なので $\phi$ を恒等写像に取ると同相で $p=\operatorname{pr}_1\phi$ です。

[局所積表示からの持上げ性](#thm-htop2-local-product) によりSerreファイブレーションです。

基点を $b=(1,0)$、$e=(b,0)$ とするとファイバーは $\{b\}\times I$ です。第2成分で $I$ と同一視します。

任意の次数 $j\ge1$ の絶対代表元 $f:I^j\to I$ は境界で零です。$C(u,s)=(1-s)f(u)$ は $I$ 内に値を取り、

$$
C(u,0)=f(u),\qquad C(u,1)=0,
$$

$$
C(u,s)=0\qquad(u\in\partial I^j).
$$

従って基点固定で縮みます。

従って $n\ge2$ では $\pi_n(F,e)$ と $\pi_{n-1}(F,e)$ は自明群です。

[ファイブレーションのホモトピー長完全列](#thm-htop2-long-exact) では

$$
1\to\pi_n(S^1\times I,e)\xrightarrow{p_*}\pi_n(S^1,b)\to1.
$$

完全性によって $p_*$ は単射かつ全射です。[円周の高次ホモトピー群の消滅](#ref-htop2-circle-higher-groups)を適用すると、求める群は自明群です。
<!-- solution-end -->

### 演習 HTOP2-B2：被覆の高次群

- Level: B

任意の被覆写像 $p:E\to B$ と $e\in E$ について、$n\ge2$ では $p_*:\pi_n(E,e)\to\pi_n(B,p(e))$ が同型、$n=1$ では単射であることを示せ。

<!-- solution-start -->
**詳細解答**

$b=p(e)$、$F=p^{-1}(\{b\})$ と置きます。

[被覆写像の定義](../../ATOP/ATOP5/index.md#def-atop5-covering-map) の $b$ を含む均等被覆近傍 $U$ では、各シート $V_\lambda$ に対し $p|_{V_\lambda}$ が同相です。シートの添字集合を離散空間 $K$ として

$$
\phi:p^{-1}(U)\to U\times K,\qquad
x\in V_\lambda\longmapsto(p(x),\lambda)
$$

と置きます。各シートが開で、各制限写像は同相なので、写像とその逆は連続です。

[局所積表示からの持上げ性](#thm-htop2-local-product) を適用できます。ファイバーは各シートと一点で交わり、その一点がファイバー内で開になるため離散空間です。

絶対代表元の定義域 $I^j$ は $j\ge1$ で連結です（任意の二点を線分で結べます）。[連結空間の連続像は連結](../../../基礎科目/TOP/TOP3/index.md#thm-top3-continuous-image) なので離散ファイバー内の像は一点で、境界条件からその一点は $e$ です。

$$
\pi_j(F,e)=1\qquad(j\ge1).
$$

[ファイブレーションのホモトピー長完全列](#thm-htop2-long-exact) の群の部分に $n\ge2$ を代入すると

$$
1\to\pi_n(E,e)\xrightarrow{p_*}\pi_n(B,b)\to1.
$$

左端で核が自明、右端で像が全体と分かるので同型です。$n=1$ では $\pi_1(F,e)=1$ から $\ker p_*=1$ ですが、次は成分集合であり一般には全射とは限りません。例えば円周の実直線による被覆では $\pi_1(\mathbb R,0)=1$ ですが、[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) は $\pi_1(S^1,(1,0))\cong\mathbb Z$ です。
<!-- solution-end -->

### 演習 HTOP2-B3：一次の接続写像

- Level: B

$p:E\to B$ がSerreファイブレーションで、$E$ が道連結、$e\in E$ とする。任意の $x\in F=p^{-1}(\{p(e)\})$ の成分が $\delta_1$ の像に入ることを代表元から示せ。

<!-- solution-start -->
**詳細解答**

$b=p(e)$ と置きます。道連結性により $e$ から $x$ への道 $\alpha:I\to E$ が存在します。$p\alpha(0)=p(e)=b$、$p\alpha(1)=p(x)=b$ なので $p\alpha$ は底空間のループです。

$\alpha$ は $J_1=\{0\}$ で $e$、上面 $\{1\}$ で $F$ に入る相対代表元です。

[ファイブレーションの相対類と底空間](#thm-htop2-relative-isomorphism) によって $P_1[\alpha]=[p\alpha]$ かつ $P_1^{-1}[p\alpha]=[\alpha]$ です。

[ファイブレーションの接続写像](#def-htop2-connecting) と [相対ホモトピーの境界写像](../HTOP1/index.md#def-htop1-boundary) の定義に従えば

$$
\delta_1[p\alpha]=\partial P_1^{-1}[p\alpha]
=\partial[\alpha]=[x].
$$

最後の $[x]$ は点 $x$ の道連結成分です。任意の成分を選べたので全射です。成分集合に群構造は仮定していません。
<!-- solution-end -->

### 演習 HTOP2-C1：全空間が縮む場合

- Level: C

Serreファイブレーション $p:E\to B$ と $e\in E$ に対し、$E$ が $e$ に基点固定で縮むとする。

すなわち恒等写像から $e$ への定値写像へのホモトピー $C:E\times I\to E$ が $C(e,s)=e$ を満たすとする。

$n\ge2$ の $\delta_n$ が群同型であることと、$\delta_1$ が全射であることを示せ。

円周の被覆で $n=2$ を確かめよ。

<!-- solution-start -->
**詳細解答**

$b=p(e)$、$F=p^{-1}(\{b\})$ と置きます。整数 $j\ge1$ の絶対代表元 $f:I^j\to E$ に対し $C(f(u),s)$ は初期時刻で $f$、最終時刻で定値 $e$ となります。

境界では常に $C(e,s)=e$ なので、全境界固定のホモトピーです。

任意の $j\ge1$ で $\pi_j(E,e)=1$ です。

また各点から $e$ への道 $s\mapsto C(x,s)$ があるため $\pi_0(E,e)$ は一点です。

[ファイブレーションのホモトピー長完全列](#thm-htop2-long-exact) の次数 $n\ge2$ に対応する部分は

$$
1\to\pi_n(B,b)\xrightarrow{\delta_n}
\pi_{n-1}(F,e)\to1.
$$

$\ker\delta_n$ は直前の自明群の像、$\operatorname{im}\delta_n$ は直後の自明群への準同型の核、すなわち全体です。従って $\delta_n$ は群同型です。一次の場合は $\pi_1(B,b)\to\pi_0(F,e)\to\pi_0(E,e)$ の完全性と最後の集合が一点であることから $\delta_1$ は全射です。

円周の実直線による被覆では $C(x,s)=(1-s)x$ が $e=0$ に基点固定で縮めるホモトピーです。[円周の被覆の場合](#ref-htop2-circle-higher-groups) のとおり $F=\mathbb Z$ は離散空間で $\pi_1(F,0)=1$ です。$n=2$ の同型は $\pi_2(S^1,b)\cong\pi_1(\mathbb Z,0)=1$ となり、円周の高次群の計算と一致します。
<!-- solution-end -->

## 8. 次に学ぶこと

積でなくても局所積表示があれば長完全列を利用できます。次は球面 $S^3$ から $S^2$ への写像で、ファイバーが円周となる場合を調べ、低次ホモトピー群を具体的に求めます。
