# ATX10 角度分解と接合

一つのtapは地点によって方向ごとの温度が決まり、その温度は連続的に変化します。左半分では高温、右半分では低温という不連続な読み出しを作るにはどうすればよいでしょうか。前講の証人を使えば、各方向区間だけの読み出しを合わせて一つのプローブにできます。その準備として、補助変数のsectorが区間をまたいでも長さと欠損が加算されることを証明します。

一次資料：[同時アデール比較 D1–D4](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3506-L3850)。

有限可換群 $X$ と [付値付きテンソル汎関数](../ATX1/index.md#def-atx1-valued-functional) を固定します。[sector](../ATX5/index.md#def-atx5-sector) は縦方向の単位ベクトル $e$ に対し $n\cdot e>0$ を満たす開半円内の正の長さの閉角度区間です。

以下、$e=(0,1)$ となる正規直交座標を取り、単位方向を $n=n(\theta)=(\cos\theta,\sin\theta)$ と表します。$\theta$ は積分で動かす角度、地点や $e$ は固定します。

分割は有限個の正の幅を持つ部分sectorによる被覆で内部が互いに素なものとします。共有端点は積分値に寄与しません。

[錐値](../ATX6/index.md#def-atx6-cone)を $\Pi$、[基準値](../ATX7/index.md#def-atx7-probe-seed-value)を $s$、[長さ](../ATX8/index.md#def-atx8-probe-length)を $\ell=\Pi-s$、[有向欠損](../ATX8/index.md#def-atx8-probe-joint-defect)を $D$ と書きます。

$q_+=\max(q,0)$ は実数 $q$ の正部分です。

## 1. portの型だけを狭める

[プローブ](../ATX7/index.md#def-atx7-probe)の本体は同じまま、入力に使える [値の型](../ATX5/index.md#def-atx5-type) だけを狭めます。補助変数まで狭めると、別の読み出しになってしまいます。

<a id="def-atx10-probe-sector-restriction"></a>

<!-- formal-statement-start -->
> **定義（プローブのsector制限）**
>
> 群 $X$、sector $I$ のプローブ $F$ と部分sector $J\subseteq I$ に対し、portのsectorだけを $J$ に変更したプローブを $F|_J$ とする。本体と全補助変数のsectorは変えない。ここで $J$ も正の幅を持つsectorとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx10-probe-sector-restriction -->
**定義の確認**。$I=[\pi/3,2\pi/3]$、$J=[\pi/3,\pi/2]$ とし、本体 $[y]_a[x-y]_b$ で両変数がもともと型 $I$ とします。

制限後は $x$ の型だけ $J$ です。$y$ は型 $I$ のままで、出力 $x-y$ も型 $I$ として扱えます。

ラベルとその逆変換は

$$
(u,v)=(y,x-y),\qquad y=u,\quad x=u+v
$$

であり、元の割当てを復元できます。各項は非零です。

全割当ての平行移動、符号反転、二コピーの加算は [複合プローブの定義例](../ATX9/index.md#def-atx9-compound-probe) の基底置換をそのまま使えます。これらの整操作はsectorではなく群と本体の因子に作用するため、制限後も保たれます。
<!-- definition-example-end -->

<a id="prop-atx10-probe-restriction-contraction"></a>

<!-- formal-statement-start -->
> **命題（sector制限の欠損評価）**
>
> 同じ群・sectorのプローブ $F,G$ に対し

$$
D(G|_J\mid F|_J)\le D(G\mid F).
$$

> 制限は同値類上で定まり、順序・結合・全地点の平行移動・同じ床での引き戻しを保つ。
<!-- formal-statement-end -->

### 証明の見取り図

狭い型の入力は広い型でも適合するため、元の欠損の最大値で抑えられます。

<!-- proof-start -->
### 証明

型 $J$ の値に対する $F$ と $F|_J$ の付着は同じ本体と補助変数を持ちます。従って任意の拡張でも同じ供給条件、同じ増分です。

$F|_J$ 自身のportを $x$ とすると $F(x)$ が出現します。[有向欠損の増分上界](../ATX8/index.md#prop-atx8-probe-defect-bound)を広い型 $I$ で適用すると $G(x)$ の増分は $D(G\mid F)$ 以下です。左辺の欠損はまさにこの増分です。

欠損0の含意と相互含意が保たれるので順序と同値類を保ちます。結合では共通portだけを変更するため、制限と独立な補助変数による結合の順序を交換できます。平行移動は地点だけの変更なので可換です。[床付き引き戻し](../ATX9/index.md#def-atx9-probe-pull)では床の不等式が制限で保たれ、床tapと像の本体が同じままなので可換です。
<!-- proof-end -->

## 2. 平行移動の欠損はtapと同じになる

プローブ全体の地点にベクトル $v$ を足したものを $F+v$ と書きます。二つのプローブを同時に移動しても有向欠損は変わりません。これは [長さの移動則](../ATX8/index.md#def-atx8-probe-length) で共通の移動項 $W_I(v)\ln|X|$ が相殺されるからです。$W_I(v)$ は [一点のsector幅](../ATX5/index.md#def-atx5-sector) です。次に片方だけを動かす欠損を求めます。

<a id="lem-atx10-probe-translation-defect"></a>

<!-- formal-statement-start -->
> **補題（プローブ平行移動の欠損公式）**
>
> 群 $X$、sector $I$ の任意のプローブ $F$ とベクトル $v$ について

$$
D(F+v\mid F)=\frac{\ln|X|}{2}\int_I(n\cdot v)_+\,d\theta.
$$

> 特に全方向で $n\cdot v\ge0$ なら $F\le F+v$ である。
<!-- formal-statement-end -->

### 証明の見取り図

移動量の凸性と欠損の三角不等式で整数倍に対する斉次性を得ます。任意のtapとの誤差は移動距離に依存しないので、整数倍にして消去します。

<!-- proof-start -->
### 証明

$u_F(v)=D(F+v\mid F)$ とします。[有向欠損の展開](../ATX8/index.md#def-atx8-probe-joint-defect) により

$$
u_F(v)=\Pi(F\vee(F+v))-\Pi(F)-s(F+v).
$$

$F+v$ の補助変数を $y_i$、その群を $Y_i$、sectorを $I_i$ とすると、[錐値の基本性質](../ATX6/index.md#prop-atx6-existence)から

$$
s(F+v)=s(F)+\sum_i W_{I_i}(v)\ln|Y_i|.
$$

第一項の錐値は移動する因子の配置 $v$ の凸関数、最後の基準値はアフィン関数（定数項と線形項の和）です。従って $u_F$ は凸です。また $u_F(0)=0$ です。

[有向欠損の三角不等式](../ATX8/index.md#prop-atx8-probe-order-metric)を $F,F+v,F+v+w$ に使い、共通移動で欠損が不変なことから

$$
u_F(v+w)\le u_F(v)+u_F(w).
$$

正整数 $m$ について繰り返せば $u_F(mv)\le m u_F(v)$。一方 $v=(mv)/m+(1-1/m)0$ に凸性を使えば $u_F(v)\le u_F(mv)/m$。よって等号です。

同じ群・sectorの単一tap $T$ を一つ取ります。[有向欠損の三角不等式](../ATX8/index.md#prop-atx8-probe-order-metric)で中間のプローブを $T,T+v$ に選ぶと

$$
u_F(v)\le D(T\mid F)+u_T(v)+D(F\mid T).
$$

$T,F,F+v,T+v$ の順でも同様に $u_T(v)\le u_F(v)+D(F\mid T)+D(T\mid F)$。この共通誤差を $M$ とすると $|u_F(v)-u_T(v)|\le M$ です。$mv$ で評価し斉次性で割ると

$$
|u_F(v)-u_T(v)|\le M/m.
$$

$m\to\infty$ で等号を得ます。$T=T_0$ として [tapの欠損の計算](../ATX8/index.md#def-atx8-probe-joint-defect) を適用すれば公式です。順序の結論は $F+v$ から $-v$ の移動に公式を用い $D(F\mid F+v)=0$ とすることで得られます。
<!-- proof-end -->

## 3. 方向の異なる増分を分離する

例えば $I=[\pi/3,2\pi/3]$ を $\pi/2$ で分けます。$v=(1,0)$ なら $n\cdot v=\cos\theta$ は角度が $\pi/2$ より大きい片で負、小さい片で正です。片方に下がりもう片方に上がるようにコピーを移動することで、二つの角度区間の増分を別の段階に割り当てられます。

<a id="thm-atx10-probe-angular-additivity"></a>

<!-- formal-statement-start -->
> **定理（プローブ長さと欠損の角度加法性）**
>
> $\mathcal P$ をsector $I$ の有限分割、$F,G$ を同じ群 $X$ 上のプローブとすると

$$
\ell(F)=\sum_{J\in\mathcal P}\ell(F|_J),
$$

$$
D(G\mid F)=\sum_{J\in\mathcal P}D(G|_J\mid F|_J).
$$

> 順序と同値は各部分sectorで判定できる。制限は最大下界も保つ。
<!-- formal-statement-end -->

### 証明の見取り図

まず比較可能なプローブ間の増加が二つの部分増加の和以上だと示します。上下のtapの間で全増加が既に加法的であるため、この不等式が全区間で等号に変わります。

<!-- proof-start -->
### 証明

二分割 $I=J\cup K$ とします。共通端点の方向に垂直な $v$ を、$J$ で内積が非正、$K$ で非負となるよう選びます。開半円内の区間なので共通端点以外では符号は狭義です。

$F\le G$ とし、長さ増加を $\Delta$、各制限の増加を $\Delta_J,\Delta_K$ と書きます。$t>0$ で $F'=F+tv,G'=G+tv$ と置き、

$$
F\vee F'\le G\vee F'\le G\vee G'
$$

を考えます。[プローブ平行移動の欠損公式](#lem-atx10-probe-translation-defect)から $D(G'\mid G)=D(F'\mid F)$。全長さ増加は

$$
\ell(G\vee G')-\ell(F\vee F')
=\ell(G)-\ell(F)=\Delta.
$$

[制限の欠損評価](#prop-atx10-probe-restriction-contraction)から第一段の増加は $J$ での増加以上です。$J$ では $F'|_J\le F|_J$ で、第一段の制限は $F|_J\le G|_J$ です。従って第一段は $\Delta_J$ 以上です。

第二段は $K$ で評価します。この段落では制限記号を省略します。$G\le G'$ なので第二段の制限の増加は

$$
\ell(G')-\ell(G\vee F')
=\ell(G')-\ell(F')-D(G\mid F')
$$

$$
=\Delta_K-D(G\mid F').
$$

最後の等号は共通移動で長さ差が変わらないためです。

上下のscalar tap $T_a\le F\le G\le T_b$ を取れます（[床と容量の導入](../ATX8/index.md#def-atx8-probe-floor-capacity)）。$T_a'=T_a+tv\le F'$ であり、三角不等式を $F',T_a',T_b,G$ の順に適用すると、両端の欠損は0なので

$$
0\le D(G\mid F')\le D(T_b\mid T_a').
$$

[結合プローブと有向欠損](../ATX8/index.md#def-atx8-probe-joint-defect)の単一tapの場合の積分表示に代入すると、右辺は

$$
\frac{\ln|X|}{2}\int_K(n\cdot(b-a-tv))_+\,d\theta.
$$

ここで $a,b$ は上下のscalar tapの地点ベクトルです。$K$ では $n\cdot v\ge0$ なので、単位ベクトル $n$ について

$$
0\le(n\cdot(b-a-tv))_+\le(n\cdot(b-a))_+\le\|b-a\|.
$$

従って被積分関数は $t\ge0$ に共通の上界を持ちます。端点以外では $n\cdot v>0$ なので $t\to\infty$ で0になります。

例えば共通端点から角度幅 $\epsilon$ の区間では積分は $\epsilon\|b-a\|$ 以下、残りの閉区間では $n\cdot v$ の正の最小値があるので十分大きな $t$ で被積分関数が全て0です。$\epsilon$ を任意に小さくできるので誤差は0へ収束します。

二段の下界を足して極限を取ると

$$
\Delta\ge\Delta_J+\Delta_K.
$$

今度は上下のtapで挟んだ比較

$$
T_a\le F\le G\le T_b
$$

を考え、各段で全sectorの増加と二つの部分増加との差を取ります。既に示した評価から各差は非負です。[プローブの長さ](../ATX8/index.md#def-atx8-probe-length)の単一tapの式では、端点間の増加は

$$
\ell(T_b)-\ell(T_a)
=\frac{\ln|X|}{2}\int_I n\cdot(b-a)\,d\theta.
$$

積分区間を $J,K$ に分ければ二つの部分増加の和となるので、各段の非負の差の合計は0です。従って全て等号です。

特に $T_a$ から $F$ までの増加が加法的であり、$\ell(T_a)$ 自体が角度積分なので $\ell(F)$ も加法的です。任意の $F$ で成立し、有限回の二分割で全分割に拡張できます。

[有向欠損](../ATX8/index.md#def-atx8-probe-joint-defect)は結合の長さから元の長さを引いたものなので、制限が結合を保つことを用いて欠損の加法性が従います。非負な和が0であることと全項が0であることは同値なので順序判定も従います。

最後に制限の単調性から

$$
(F\wedge G)|_J\le F|_J\wedge G|_J.
$$

全 $J$ について左辺の長さを足すと $\ell(F\wedge G)$ です。右辺の長さを足すと [格子の長さ等式](../ATX9/index.md#prop-atx9-probe-modular-lattice) により

$$
\sum_J(\ell(F|_J)+\ell(G|_J)-\ell((F\vee G)|_J))
$$

$$
=\ell(F)+\ell(G)-\ell(F\vee G)=\ell(F\wedge G).
$$

各比較で長さの差は非負、合計は0なので、各比較は狭義増加性により等号です。任意の正幅の部分sectorは適切な分割の一片にできるため、最大下界の保存が成立します。
<!-- proof-end -->

## 4. 指定した制限を一つに接合する

前節により全ての部分sectorで同じならプローブは同じ類です。逆に各部分sectorで好きな類を指定したとき、それらを一つにまとめられるでしょうか。portを各区間の証人の和と、残りの値に分けます。

<a id="def-atx10-probe-angular-splice"></a>

<!-- formal-statement-start -->
> **定義（プローブの角度接合）**
>
> sector $I$ の有限分割 $\mathcal P$ の各 $J$ に同じ群 $X$ 上のプローブ類 $G_J$ を指定する。全ての $J$ で $F|_J=G_J$ を満たす $I$ 上の類 $F$ を接合とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx10-probe-angular-splice -->
**定義の確認**。二分割で各指定を同じ地点 $a$ のtapとすると、全sectorの $T_a$ を制限しても本体は同地点の単一tapのままです。従って両制限が指定に一致し、$T_a$ は接合です。[角度加法性による順序判定](#thm-atx10-probe-angular-additivity) から二つの接合が存在すれば互いに比較可能で同値となり、一意です。
<!-- definition-example-end -->

<a id="thm-atx10-probe-angular-product"></a>

<!-- formal-statement-start -->
> **定理（角度接合による格子の直積分解）**
>
> 有限分割 $\mathcal P$ の任意のプローブ類の族 $G_J$ は一意に接合できる。各 $J$ で $G_J\le T_b$ を満たす共通地点 $b$ を取り、型 $J$ の証人 $y_J\in X$ を用いると接合の代表は

$$
F(x):\quad \exists(y_J)_J,\quad (G_J(y_J))_J,
$$

$$
T_b\Bigl(x-\sum_J y_J\Bigr)
$$

> である。最後のtapの型は $I$ とする。この代表の基準値は

$$
s(F)=\sum_Js(G_J)+\ell(T_b)
$$

> である（最後の長さは型 $I$）。制限写像は格子の直積への同型で、長さ・有向欠損を各成分の和にする。
<!-- formal-statement-end -->

### 証明の見取り図

候補の制限が目標より大きくないことを証人で示し、自由portと零portの錐値を比較して、長さの総和が目標以上になることを示します。非負の差が全て0になるため各制限が一致します。

<!-- proof-start -->
### 証明

[床と容量の導入](../ATX8/index.md#def-atx8-probe-floor-capacity) により有限個の $G_J$ はそれぞれ高いscalar tap以下ですから、それら全てを上回る共通温度を選べます。

出力 $(y_J)_J$ と $z=x-\sum_Jy_J$ から $x=z+\sum_J y_J$ を復元でき、残りの値の型 $I$ は全ての証人の型を含みます。よって [複合プローブ](../ATX9/index.md#def-atx9-compound-probe) の条件を満たします。

型 $J$ のport $x$ に対し $G_J(x)$ が供給されれば、$y_J=x$、それ以外の証人を0と選べます。残りのtapは0、他の読み出しも定数です。[証人の推論則](../ATX9/index.md#prop-atx9-witness-rules)から $F|_J\le G_J$ です。

自由portの錐値では $x=z+\sum_J y_J$ と変換します。各 $J\subseteq I$ で逆変換も同じ型条件を満たすので [三角変換不変性](../ATX6/index.md#lem-atx6-reindex) を使えます。各 $G_J$ は別々の変数に依存し、残りは独立な $T_b(z)$ ですから

$$
\Pi(F)=\sum_J\Pi(G_J)+\ell(T_b).
$$

零portでは $T_b(-\sum_Jy_J)$ が残ります。全 $y_J$ の地点 $b$ でのtapを用意すれば、その和の負号付きtapを同じ地点で局所計算できます。具体的には地点 $b$ で、全ての添字 $u_J=y_J$ に対して基底写像

$$
\bigotimes_J[u_J]_b\longmapsto\Bigl[-\sum_J u_J\Bigr]_b
$$

を作用させます。各入力基底は一つの出力基底へ写るので、行列の成分は0,1です。$G_J$ の本体因子には恒等写像を施し、変数とsectorは変えません。これは [同時整制限](../ATX5/index.md#def-atx5-restriction) であり、[錐値の整制限による非増加性](../ATX6/index.md#prop-atx6-existence) により零portの錐値はそれぞれの $G_J$ に $T_b|_J$ を結合した独立積の錐値以下です。従って

$$
s(F)\le\sum_J\Pi(G_J\vee T_b|_J)
$$

$$
=\sum_Js(G_J)+\sum_J\ell(T_b|_J).
$$

最後の等号は $G_J\le T_b|_J$ なので結合の長さが $\ell(T_b|_J)$ であることと、[結合の基準値の加法性](../ATX8/index.md#def-atx8-probe-joint-defect)、単一tapの基準値0によります。tapの長さは角度積分なので最後の和は $\ell(T_b)$ です。

自由portの値から基準値の上界を引くと

$$
\ell(F)\ge\sum_J(\Pi(G_J)-s(G_J))
=\sum_J\ell(G_J).
$$

一方 [角度加法性](#thm-atx10-probe-angular-additivity) と各制限の比較から逆向きの不等式を得ます。各 $\ell(G_J)-\ell(F|_J)\ge0$ の和が0なので全て0であり、狭義増加性より各類が等しいです。同時に基準値の上界も等号です。制限は順序を保ち反映し、接合の構成で全射なので格子同型です。直積の演算は成分ごとであり、長さと欠損は加法性の式に従います。
<!-- proof-end -->

## 5. 区間ごとの温度を指定する

地点 $a$ の [方向温度](../ATX5/index.md#def-atx5-sector) は $(n\cdot a)/(n\cdot e)$ です。これを積分の変数として使いやすくするため、分母を方向の重みに吸収します。$n'$ のプライムは微分ではなく、$n\cdot e$ で割った方向を表す記号です。

<a id="def-atx10-probe-angular-mass"></a>

<!-- formal-statement-start -->
> **定義（角度質量と正規化方向）**
>
> $n\cdot e>0$ の方向で正規化方向と角度質量を

$$
n'=\frac{n}{n\cdot e},\qquad
d\omega(n)=\frac{n\cdot e}{2}\,d\theta,
$$

$$
\omega(I)=\int_I d\omega
$$

> と定める。地点 $a$ の温度は $n'\cdot a$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx10-probe-angular-mass -->
**定義の確認**。$e=(0,1)$、$n=(\cos\theta,\sin\theta)$ とすると $n'=(\cot\theta,1)$ で $n'\cdot e=1$。$I=[\pi/3,2\pi/3]$ の質量は $\frac12[-\cos\theta]_{\pi/3}^{2\pi/3}=1/2$ です。$a=3e$ の温度はどの方向でも3で、tapの長さは $3\omega(I)\ln|X|$ となります。
<!-- definition-example-end -->

正規化方向は $n'\cdot e=1$ の直線上にあります。この直線の座標を $u=\cot\theta$ とすると $n'=(u,1)$ です。

地点 $a=(p,q)$ との内積は

$$
n'\cdot a=pu+q
$$

です。任意のアフィン関数（一次式と定数項の和） $h(u)=pu+q$ は点 $(p,q)$ の温度です。これを区間ごとに指定して接合します。

<a id="def-atx10-probe-angular-mask"></a>

<!-- formal-statement-start -->
> **定義（角度マスク）**
>
> 有限分割の各区間の内部で正規化方向 $n'$ のアフィン関数となる温度 $h$ を取る。端点での値は無視する。各区間で温度 $h$ を持つ地点のtapを接合した類を $T[h]$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx10-probe-angular-mask -->
**定義の確認**。$I=[\pi/3,2\pi/3]$ を $\pi/2$ で分け、第一片で $h=2$、第二片で $h=4$ とします。両関数は定数なのでアフィンです。地点 $2e,4e$ のtapを [角度接合](#thm-atx10-probe-angular-product) で接合でき、温度の跳びも許されます。

各片の質量は $1/4$ であり長さは $(2/4+4/4)\ln|X|=3\ln|X|/2$ です。
<!-- definition-example-end -->

<a id="prop-atx10-probe-mask-calculus"></a>

<!-- formal-statement-start -->
> **命題（角度マスクの格子演算と長さ）**
>
> 同じ群・sectorのマスクに対し

$$
T[h]\vee T[g]=T[\max(h,g)],
$$

$$
T[h]\wedge T[g]=T[\min(h,g)],
$$

$$
\ell(T[h])=\ln|X|\int_I h\,d\omega,
$$

$$
D(T[g]\mid T[h])=\ln|X|\int_I(g-h)_+\,d\omega.
$$

> $|X|>1$ なら順序は分割の端点を除いた温度の順序と同値である。
<!-- formal-statement-end -->

### 証明の見取り図

二つの区分アフィン関数を共通分割し、交点でさらに切れば各片で大小が固定されます。そこでは単一tap同士の計算で十分です。

<!-- proof-start -->
### 証明

分割を細分しても [接合の一意性](#thm-atx10-probe-angular-product) からマスク類は変わりません。共通細分で $h-g$ はアフィン関数です。恒等的に0でなければ交点は高々一つなので、そこで切れば各片で符号が固定します。

例えば片 $J$ で $g\ge h$ なら対応する地点 $a,b$ について $n\cdot(b-a)=(n\cdot e)(g-h)\ge0$ です。[プローブ平行移動の欠損公式](#lem-atx10-probe-translation-defect)から $T_a\le T_b$。

従って結合は $T_b$、最大下界は $T_a$ です。逆の符号の片ではその逆となります。[接合の直積分解](#thm-atx10-probe-angular-product) により全体の結合・最大下界の公式が得られます。

各片で [単一tapの長さ](../ATX8/index.md#def-atx8-probe-length) は $\ln|X|\int_J(n'\cdot a)d\omega$ です。全片の和は表示の長さ式であり、結合の長さから $T[h]$ の長さを引くと欠損式です。

群が非自明なら $\ln|X|>0$、$d\omega$ の密度も正です。片の内部で $g-h>0$ の点があれば連続性により正幅の区間で正となるので積分も正です。

逆に全片で $g\le h$ なら正部分は0です。群が自明なら全てのtapの長さと欠損は0で、この順序の逆向き判定は成り立ちません。
<!-- proof-end -->

制限は温度関数の制限、平行移動 $v$ は $n'\cdot v$ の加算です。有限個の地点のtapが既に供給されていれば、その結合は温度の最大値のマスクです。従ってその最大値以下の温度を持つマスクも供給できます。

## 6. マスクを群準同型で読み出す

単一の地点で複数の像を局所計算できることは既習です。区間ごとに地点が異なる場合は、全区間での引き戻しを先に定義し、制限で単一tapへ帰着させます。

<a id="prop-atx10-probe-mask-homomorphisms"></a>

<!-- formal-statement-start -->
> **命題（角度マスクと準同型の同時読み出し）**
>
> 型 $I$ の $X$ 値 $x$ と有限個（1個以上）の準同型 $\alpha_i:X\to Y_i$ に対し、$T[h](x)$ の供給は各 $T[h](\alpha_i x)$ の供給を含意する。準同型の族が全体として単射なら逆も成立する。
<!-- formal-statement-end -->

### 証明の見取り図

共通床を設け、像のマスクの引き戻しを元のマスクと比較します。各片のtapでは局所計算ができるので、直積分解で全体の比較になります。

<!-- proof-start -->
### 証明

$h$ は有限分割上のアフィン温度で、sectorは開半円内の閉区間なので下に有界です。全温度以下であり、さらに $x$ がtapされている十分低いscalar床を選びます（[低い共通地点での局所計算](../ATX7/index.md#ref-atx7-local-tap-supply)）。

群を明示して $T_X[h]$ と書きます。[床付き引き戻し](../ATX9/index.md#def-atx9-probe-pull) は制限と可換です。マスクが単一tapである片に制限すると、その地点で $x$ から $\alpha_i x$ を局所計算できるので

$$
\alpha_i^*T_{Y_i}[h]\le T_X[h]
$$

がその片で成立します。全体として単射なら、像のタプルから $x$ を唯一に復元できます。tapはアルファベット上の写像を局所計算でき、像の外では任意に拡張してよいので、逆に $x$ のtapを供給できます。従って結合について各片で

$$
\bigvee_i\alpha_i^*T_{Y_i}[h]=T_X[h].
$$

[角度加法性の順序判定](#thm-atx10-probe-angular-additivity)で全体でも各不等式・等式が成立します。床でtap済みの $x$ では引き戻しの供給と像のマスクの供給は同値なので結論が従います。タプルの座標射影は全体として単射であり、同じsectorの座標に対する主張も得られます。
<!-- proof-end -->

次講では残りのtapの温度を無限に上げる接合を扱います。基準値も発散するため、錐値を別々に極限へ送るのでなく、その差を保持する必要があります。

## 演習

<a id="ex-atx10-a01"></a>

### ATX10-A01

- Level: A

**問題**

$I=[\pi/3,2\pi/3]$、$J=[\pi/3,\pi/2]$、$|X|=4$ とします。温度1から3へのtap欠損を全sectorと $J$ で計算してください。

<!-- solution-start -->
**詳細解答**

[角度質量](#def-atx10-probe-angular-mass) は全体で $1/2$、$J$ で $[-\cos\theta]_{\pi/3}^{\pi/2}/2=1/4$ です。[欠損公式](#lem-atx10-probe-translation-defect) で温度差2を代入し、全体は $\ln4$、$J$ では $\ln4/2$ です。後者は前者以下となります。
<!-- solution-end -->

<a id="ex-atx10-a02"></a>

### ATX10-A02

- Level: A

**問題**

$e=(0,1)$、$a=(2,3)$ とします。$\theta=\pi/4,\pi/2,3\pi/4$ における方向温度を求めてください。

<!-- solution-start -->
**詳細解答**

[正規化方向](#def-atx10-probe-angular-mass)より温度は $2\cot\theta+3$ です。$\cot\theta$ は順に $1,0,-1$ なので温度は $5,3,1$。同一地点でも方向により温度が変化します。
<!-- solution-end -->

<a id="ex-atx10-a03"></a>

### ATX10-A03

- Level: A

**問題**

$I=[\pi/3,2\pi/3]$ を中央で二分し、各片の温度を $h=(1,5)$、$g=(3,2)$ とします。$|X|=3$ のとき結合・最大下界の温度と長さ、$D(T[g]\mid T[h])$ を求めてください。

<!-- solution-start -->
**詳細解答**

各片の質量は $1/4$。[マスクの格子演算](#prop-atx10-probe-mask-calculus) から結合は $(3,5)$、最大下界は $(1,2)$ です。長さはそれぞれ

$$
\frac{8\ln3}{4}=2\ln3,\qquad \frac{3\ln3}{4}
$$

となります。正部分は $(2,0)$ なので欠損は $\ln3/2$ です。実際、結合の長さから $h$ の長さ $6\ln3/4$ を引いても一致します。
<!-- solution-end -->

<a id="ex-atx10-a04"></a>

### ATX10-A04

- Level: A

**問題**

二分割において、同じ群で $G_J=T_{2e},G_K=T_{4e}$、共通地点 $b=5e$ とします。接合の証人表示と分離条件を確認してください。

<!-- solution-start -->
**詳細解答**

[角度接合の構成](#thm-atx10-probe-angular-product) は $T_{2e}(y_J),T_{4e}(y_K),T_{5e}(x-y_J-y_K)$ です。

三出力から $y_J,y_K,z=x-y_J-y_K$ が得られ、$x=z+y_J+y_K$ で復元できます。最後の出力の型 $I$ は両証人の型を含み、5は2と4以上ですから全条件を満たします。
<!-- solution-end -->

<a id="ex-atx10-b01"></a>

### ATX10-B01

- Level: B

**問題**

平行移動の欠損 $u(v)$ が凸、劣加法的で $u(0)=0$ であるとします。正整数 $m$ について $u(mv)=mu(v)$ を示し、別の同じ性質の関数 $w$ との差が全域で定数 $M$ 以下なら両者が一致することを示してください。

<!-- solution-start -->
**詳細解答**

劣加法性を $m$ 回使うと

$$
u(mv)\le mu(v).
$$

凸性を $v=(mv)/m+(1-1/m)0$ に使うと

$$
u(v)\le u(mv)/m.
$$

従って等号です。$w$ にも同じ議論を適用して $w(mv)=mw(v)$ を得ます。

差の上界を $mv$ で使うと

$$
m|u(v)-w(v)|\le M
$$

であり、$m\to\infty$ とすると差は0です。[移動の補題](#lem-atx10-probe-translation-defect) の核心です。
<!-- solution-end -->

<a id="ex-atx10-b02"></a>

### ATX10-B02

- Level: B

**問題**

二分割で長さ増加の全体と部分の和の差が、比較可能な対について非負と分かっています。$T_a\le F\le G\le T_b$ の両端tap間では差が0であるとき、中間の $F\le G$ でも差が0であることを示してください。

<!-- solution-start -->
**詳細解答**

各対 $U\le V$ の差を $r(U,V)$ とします。全体の長さ差、各片の長さ差がそれぞれ望遠鏡和なので

$$
r(T_a,T_b)=r(T_a,F)+r(F,G)+r(G,T_b).
$$

左辺は0、右辺の各項は仮定で非負なので各項が0です。従って $r(F,G)=0$。同じ論法で $r(T_a,F)=0$、tapの長さ自身の加法性を加えると $F$ の長さの加法性も得られます。
<!-- solution-end -->

<a id="ex-atx10-b03"></a>

### ATX10-B03

- Level: B

**問題**

$X=\mathbb Z/6\mathbb Z$ とし、$\alpha_1(x)=x\bmod2$、$\alpha_2(x)=x\bmod3$ とします。両像で同じ温度マスクが供給されれば $X$ のマスクが供給されることを示してください。一つの像だけでは逆を一般に主張できない理由も説明してください。

<!-- solution-start -->
**詳細解答**

二つの像が等しい $x,x'$ では $x-x'$ は2と3の両方で割り切れ、6で割り切れます。従って $x=x'$ であり族は全体として単射です。[マスクと準同型](#prop-atx10-probe-mask-homomorphisms)を適用できます。

一方 $\alpha_1$ だけでは像の大きさ2、元の群の大きさ6です。温度0の新変数に対して温度2のtapを像で付着したとき、引き戻しの容量は $2W_I(e)\ln2$ ですが、元の群のtapは $2W_I(e)\ln6$ です。[引き戻しの欠損評価と像の容量](../ATX9/index.md#prop-atx9-probe-pull-contraction) より正幅のsectorでは後者が厳密に大きく、順序の単調性に反するので像だけから全体を供給できません。
<!-- solution-end -->

<a id="ex-atx10-c01"></a>

### ATX10-C01

- Level: C

**問題**

$I=[\pi/3,2\pi/3]$ を中央で二分し、$|X|=5$、各片の指定温度を $2,6$、残りのtap温度を $b=8$ とします。接合 $F$ の自由portの錐値、基準値、長さを求めてください。残りの温度を10に変えるとどうなりますか。

<!-- solution-start -->
**詳細解答**

各片の質量は $1/4$、全体は $1/2$ です。指定は単一tapなので各基準値は0で、錐値の和は $(2+6)\ln5/4=2\ln5$。

残りの自由portのtapの錐値は $8\ln5/2=4\ln5$。[角度接合の直積分解](#thm-atx10-probe-angular-product)の証明の独立積の式から

$$
\Pi(F)=2\ln5+4\ln5=6\ln5.
$$

基準値は同定理から $s(F)=4\ln5$。従って $\ell(F)=2\ln5$ です。

温度10では残りのtapが $5\ln5$ になるので $\Pi(F)=7\ln5$、$s(F)=5\ln5$、長さはやはり $2\ln5$。

両場合の制限は同じ指定tapであり、一意性から同じ類です。錐値と基準値は変化しても、その差と供給条件は変化しません。
<!-- solution-end -->

