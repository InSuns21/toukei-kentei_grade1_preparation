# ATX8 長さ・欠損・容量

前講では、すべての拡張で読み出し増分が0になるという[供給](../ATX7/index.md#def-atx7-reading-supply)を定めました。しかし二つのプローブを比較するたびに全contextを調べるのは困難です。例えば低い地点で記録した値を高い地点へ移すには費用が掛かりますが、その最大費用はどのcontextで達成されるのでしょうか。本講では一つの独立なportを試験するだけで最大費用が分かることを証明します。その結果を使ってプローブの順序、距離、容量、および読み出しの重複による容量の未達分を定めます。

一次資料：[同時アデール比較 C4–C5](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L2860-L3170)。[付値付きテンソル汎関数](../ATX1/index.md#def-atx1-valued-functional) $\Pi$ と縦方向の単位ベクトル $e$ を固定します。contextの値は[錐値](../ATX6/index.md#def-atx6-cone)、対数は自然対数です。以下で比較する[プローブ](../ATX7/index.md#def-atx7-probe)のport群 $X$ と[sector](../ATX5/index.md#def-atx5-sector) $I$ は共通とします。数値例では $e=(0,1)$、$n(\theta)=(\cos\theta,\sin\theta)$ とします。

## 1. 一つのportを自由に動かして測る

[補助変数の基準値](../ATX7/index.md#def-atx7-probe-seed-value)はportを0に固定して測りました。今度はportも独立変数として走らせ、補助変数分を除いた値を測ります。

<a id="def-atx8-probe-length"></a>

<!-- formal-statement-start -->
> **定義（プローブの長さ）**
>
> プローブ $F$ をportも独立に走るcontextとして見たとき、その長さを

$$
\ell(F)=\Pi(F)-s(F)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx8-probe-length -->
**定義の確認**。単一tap $T_a$ には補助変数がなく、$s(T_a)=0$ です。[錐値の計算](../ATX6/index.md#def-atx6-cone)から

$$
\ell(T_a)=W_I(a)\ln|X|
$$

となります。$I=[\pi/3,2\pi/3]$、$a=-2e$ なら $-\ln|X|$ です。長さは普通の幾何学的な距離ではなく負にもなります。

全地点を $v$ 移動すると、[錐値の平行移動則](../ATX6/index.md#prop-atx6-existence)による補助変数の移動項が相殺され、長さの変化は $W_I(v)\ln|X|$ です。
<!-- definition-example-end -->

二つのプローブが同じportを記録するように重ね、補助変数は独立に取ります。この結合によって長さがどれだけ増えるかを測ると、プローブの優劣を方向付きで比較できます。

<a id="def-atx8-probe-joint-defect"></a>

<!-- formal-statement-start -->
> **定義（結合プローブと有向欠損）**
>
> 同じport群・sectorのプローブ $F,G$ を、共通portと互いに独立な補助変数で結合したプローブを $F\vee G$ と書く。有向欠損を

$$
D(G\mid F)=\ell(F\vee G)-\ell(F)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx8-probe-joint-defect -->
**定義の確認**。$F=T_a,G=T_b$ では結合は同じ変数の二地点のtapです。各プローブの割当てを与える射影は全体として単射であり、[プローブの条件](../ATX7/index.md#def-atx7-probe)を保ちます。一般の結合では $F,G$ の補助変数の組をそれぞれ $u,v$ とし、本体を $T_F(x,u)T_G(x,v)$ とします。二つの射影を合わせた写像 $(x,u,v)\mapsto((x,u),(x,v))$ が単射なので分離し、shift・符号・shearは各因子の操作を別の脚に施せば実現できます。

零portの本体 $T_F(0,u)T_G(0,v)$ は独立な二つのcontextの積です。[錐値の加法性](../ATX6/index.md#prop-atx6-existence)により

$$
s(F\vee G)=s(F)+s(G).
$$

有向欠損に長さの定義を代入し、基準値の和を展開します。最後の等号は[読み出し増分](../ATX7/index.md#def-atx7-reading-increment)の定義です。

$$
\begin{aligned}
D(G\mid F)&=\ell(F\vee G)-\ell(F)\\
&=\Pi(F\vee G)-s(F\vee G)-\Pi(F)+s(F)\\
&=\Pi(F\vee G)-\Pi(F)-s(G)\\
&=c_F(G(x))
\end{aligned}
$$

となります。ここで $x$ は $F$ のportです。[増分の非負性](../ATX7/index.md#prop-atx7-reading-nonnegativity)から $D(G\mid F)\ge0$ です。共通平行移動では長さに同じ移動項が足されるので欠損は変わりません。
<!-- definition-example-end -->

tapの欠損は[sector幅](../ATX5/index.md#def-atx5-sector)を使って直接計算できます。方向 $n=n(\theta)$ での支持関数は結合で $\max(n\cdot a,n\cdot b)$、単一tapで $n\cdot a$ です。差は $\max(n\cdot a,n\cdot b)-n\cdot a=\max(0,n\cdot(b-a))$ です。$u_+=\max(u,0)$ と書く正部分の記法を用い、これを積分すると

$$
D(T_b\mid T_a)=\frac{\ln|X|}{2}\int_I (n\cdot(b-a))_+\,d\theta.
$$

以降、地点を表すベクトルと区別して、scalar温度 $a,b$ は地点 $ae,be$ の実数係数とします。この場合 $n\cdot e>0$ なので $(n\cdot(b-a)e)_+=(n\cdot e)(b-a)_+$ です。従って

$$
D(T_{be}\mid T_{ae})=W_I(e)(b-a)_+\ln|X|.
$$

$I=[\pi/3,2\pi/3]$、$a=1,b=4$ なら順方向は $(3/2)\ln|X|$、逆方向は0です。どちらが既に得られているかで欠損は異なります。

## 2. 独立変数を混ぜて最大増分を求める

元の値 $f$ に別の独立なcontextの値 $y$ を加えます。$y$ のcontextを十分高い位置へ動かすと、そこで $y$ を読み出すことが無料になり、加算則により $f$ だけの読み出しに戻せます。配置の凸性を使うと、任意の位置での混合後の費用はこの基準以上になります。

<a id="lem-atx8-probe-decoupling"></a>

<!-- formal-statement-start -->
> **補題（プローブの分離補題）**
>
> $\mathcal A,\mathcal B$ は変数が互いに素なcontext、$f,y$ はそれぞれの型 $I$ の $X$ 値とする。プローブ $G$ に対して

$$
c_{\mathcal A\times\mathcal B}(G(f+y))\ge c_{\mathcal A}(G(f)).
$$
<!-- formal-statement-end -->

### 証明の見取り図

混ぜた側を高く動かして既知の一定値を得ます。右半直線で一定の凸関数は、その一定値より小さくなれません。

<!-- proof-start -->
### 証明

$\mathcal B$ だけを $te$ 移動したものを $\mathcal B_t$ とし、左辺の増分を $q(t)$ とします。[錐値の凸性と平行移動則](../ATX6/index.md#prop-atx6-existence)により付着後の値は凸、差し引く $\Pi(\mathcal A)+\Pi(\mathcal B_t)+s(G)$ はアフィンです。従って $q$ は凸です。

$\mathcal B$ の全変数のsectorを含む共通sectorを取り、その型で全分離tapを十分低い共通地点 $ae$ に下向きコピーします。全ラベルから $\mathcal B$ の割当てを復元し、そこで $y$ を計算できます。[供給の局所計算則](../ATX7/index.md#ref-atx7-local-tap-supply)により、この地点での $y$ のtapは供給されます。

移動後の $y$ は $(a+t)e$ にtapされているので、十分大きな $t$ では[高いtapによる供給](../ATX7/index.md#prop-atx7-high-tap-supply)の高さ条件を満たし $G(y)$ が供給されます。[供給された読み出しの加算則](../ATX7/index.md#prop-atx7-supplied-reading-addition)により

$$
q(t)=c_{\mathcal A\times\mathcal B_t}(G(f))
=c_{\mathcal A}(G(f)).
$$

第二の等号は $\mathcal B_t$ が $G(f)$ の付着と独立であるためです。[錐値の加法性](../ATX6/index.md#prop-atx6-existence)から付着後は $\Pi(\mathcal A[G(f)])+\Pi(\mathcal B_t)$、付着前は $\Pi(\mathcal A)+\Pi(\mathcal B_t)$ となり、差で $\Pi(\mathcal B_t)$ が消えます。$t_1,t_2$ を右半直線から $0<t_1<t_2$ と取ると凸性から

$$
\frac{q(t_1)-q(0)}{t_1}\le
\frac{q(t_2)-q(t_1)}{t_2-t_1}=0.
$$

これで $q(0)\ge q(t_1)$ が得られます。
<!-- proof-end -->

<a id="prop-atx8-probe-defect-bound"></a>

<!-- formal-statement-start -->
> **命題（有向欠損による増分上界）**
>
> 共通port群・sectorのプローブ $F,G$ に対して

$$
D(G\mid F)=\max_{\mathcal A,f}c_{\mathcal A}(G(f)).
$$

> 最大は、$f$ が型 $I$ の $X$ 値であり $\mathcal A$ が $F(f)$ を供給する全ての組を走る。$\mathcal A=F$、$f$ をそのportとした組で達成される。
<!-- formal-statement-end -->

### 証明の見取り図

独立なportを足して増分を上から抑えます。その後、加算をportの添字変換に吸収し、供給によって元の値の寄与を除きます。結果は元のcontextに依存しない二プローブの結合値です。

<!-- proof-start -->
### 証明

$\mathcal A$ が $F(f)$ を供給するとします。独立コピー $F$ のportを $y$、補助変数を $u$ とし、$G$ の補助変数を $v$ とします。[分離補題](#lem-atx8-probe-decoupling)から

$$
c_{\mathcal A}(G(f))
\le c_{\mathcal A\times F}(G(f+y)).
$$

右辺の付着後の本体は、$\mathcal A$ の割当てを $z$ として $S(z)T_F(y,u)T_G(f(z)+y,v)$ です。新しいport変数を $y'=y+f(z)$ とすると逆は $y=y'-f(z)$。$f$ は型 $I$ で旧変数のみに依存するので、[三角変換不変性](../ATX6/index.md#lem-atx6-reindex)を適用できます。従って付着後の錐値は

$$
\Pi((\mathcal A\times G)[F(y'-f)])
$$

に等しくなります。ここで $\mathcal A\times G$ はport $y'$ を持つ独立な $G$ との積で、$u$ は新補助変数です。

これは $\mathcal A$ の拡張なので $F(f)$ は供給されたままです。[供給された読み出しの加算則](../ATX7/index.md#prop-atx7-supplied-reading-addition)と符号則により、$F(y'-f)$ を $F(y')$ に変えても増分、従って付着後の値は変わりません。

この後者は $\mathcal A$ と結合プローブの独立積ですから

$$
\Pi((\mathcal A\times F)[G(f+y)])
=\Pi(\mathcal A)+\Pi(F\vee G).
$$

元の積の値 $\Pi(\mathcal A)+\Pi(F)$ と $s(G)$ を引くと

$$
c_{\mathcal A\times F}(G(f+y))
=\Pi(F\vee G)-\Pi(F)-s(G)=D(G\mid F).
$$

最後の等号は[有向欠損](#def-atx8-probe-joint-defect)の展開です。逆に $F$ 自身には $F(x)$ が出現するので[出現による供給](../ATX7/index.md#def-atx7-reading-supply)から $F(x)$ は供給され、$c_F(G(x))=D(G\mid F)$ です。上界を達成する組が実在します。
<!-- proof-end -->

例えば独立な $x,y$ が温度 $a\le b$ で一回ずつtapされているとします。[供給の局所計算則](../ATX7/index.md#ref-atx7-local-tap-supply)から $y$ を $a$ へ無料でコピーし、局所計算で $x+y$ を $a$ でtapできます。

従って[有向欠損による増分上界](#prop-atx8-probe-defect-bound)から

$$
c(T_{ce}(x+y))\le D(T_{ce}\mid T_{ae}).
$$

逆向きは[分離補題](#lem-atx8-probe-decoupling)を二つの独立な単一tapに適用して

$$
c(T_{ce}(x+y))\ge c_{T_{ae}}(T_{ce}(x))
$$

を得ます。右辺は有向欠損の定義と一致するので等号になります。温度 $b$ の高い記録だけでは低い温度 $a$ の入力の費用を取り除けません。

## 3. 欠損0を順序とする

方向付きの費用を使い、一つの読み出しが他の読み出しを無料にする関係を表します。ここでは反射的・推移的な関係を前順序と呼び、さらに反対称性（互いに以下なら等しい）を満たすものを半順序と呼びます。両方の上界のうち最も小さいものが最小上界です。

<a id="def-atx8-probe-order"></a>

<!-- formal-statement-start -->
> **定義（プローブの比較順序）**
>
> 同じport群・sectorのプローブに対して $G\le F$ を $D(G\mid F)=0$ により定める。$G\le F$ かつ $F\le G$ なら同値とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx8-probe-order -->
**定義の確認**。$a\le b$ のscalar温度では $D(T_{ae}\mid T_{be})=0$ なので $T_{ae}\le T_{be}$ です。$a<b$ かつ $|X|>1$、$W_I(e)>0$ なら逆向きの欠損は正なので同値ではありません。
<!-- definition-example-end -->

<a id="prop-atx8-probe-order-metric"></a>

<!-- formal-statement-start -->
> **命題（供給による順序と距離）**
>
> $G\le F$ は、任意のcontextと適合する値 $f$ について $F(f)$ の供給が $G(f)$ の供給を含意することと同値である。この関係は前順序であり、同値類上では半順序となり、$F\vee G$ は最小上界である。長さは同値類上で定まり、異なる比較可能な類では狭義に増加する。
>
> 同値類上の次の関数は距離である。

$$
d(F,G)=D(G\mid F)+D(F\mid G).
$$
<!-- formal-statement-end -->

### 証明の見取り図

供給の含意で推移性が得られます。距離の三角不等式は、二つの付着の順序を入れ替えて総費用を比較すると得られます。

<!-- proof-start -->
### 証明

欠損0なら[増分上界](#prop-atx8-probe-defect-bound)を $F(f)$ が供給される任意の拡張に適用して $G(f)$ の増分0を得ます。逆に供給の含意を $F$ 自身のportに適用すれば、$D(G\mid F)=c_F(G(x))=0$ です。含意の反射性・推移性により前順序であり、相互含意で同一視すると反対称性も成立します。

結合の付着は二読み出しの付着と同じで、補助変数の差し引きも和です。両方が供給されるなら任意の拡張で両増分0、逆に結合が供給されるならどちらを最初に付着しても二増分は[非負](../ATX7/index.md#prop-atx7-reading-nonnegativity)で総和0です。従って結合の供給は両方の供給と同値であり、結合が最小上界となります。

$G\le F$ なら $\ell(F\vee G)=\ell(F)$ です。従って

$$
D(F\mid G)=\ell(F)-\ell(G)\ge0.
$$

一方向に比較可能で同じ長さなら両欠損0、すなわち同値です。よって長さは同値類に降り、結合も最小上界として類に降りるので欠損も類に依存するだけです。

三つのプローブ $F,G,H$ を考えます。$F$ のportに $G,H$ を順に付着すると、最初の増分は $D(G\mid F)$、次は $G$ が出現し[供給される](../ATX7/index.md#def-atx7-reading-supply)ため[増分上界](#prop-atx8-probe-defect-bound)により高々 $D(H\mid G)$ です。逆順に付着すると最初の増分は $D(H\mid F)$ で、残りは[非負](../ATX7/index.md#prop-atx7-reading-nonnegativity)です。同じ総増分を比較して

$$
D(H\mid F)\le D(G\mid F)+D(H\mid G).
$$

逆方向の不等式も足すと $d(F,H)\le d(F,G)+d(G,H)$。非負性、対称性、同値類の分離性は定義から成立するので距離です。
<!-- proof-end -->

例えば $W_I(e)=1/2$、$X=\mathbb Z/3\mathbb Z$ のscalar tapに対する距離は $(\ln3)|a-b|/2$ となります。ここでは非負の距離と、原点に依存し負にもなる長さを区別できます。

## 4. 読み出しのリストを比較する

複数の読み出しを行う場合、同じ値を何度も測ると二回目以降は無料になり得ます。個々の費用を最初のcontextで測って足すのでなく、順番に測る必要があります。

<a id="def-atx8-probe-reading-list"></a>

<!-- formal-statement-start -->
> **定義（読み出しリストと結合増分）**
>
> $\mathcal C$ の元の値に対する適合する読み出しの有限リスト $\mathcal L$ を、互いに別の新補助変数で順次付着する。付着後を $\mathcal C[\mathcal L]$ と書き、結合増分を

$$
c_{\mathcal C}(\mathcal L)=\Pi(\mathcal C[\mathcal L])-\Pi(\mathcal C)
-\sum_{F(f)\in\mathcal L}s(F)
$$

> と定める。供給は全項の供給を意味する。二リストが、どちらの付着後にも他方を供給するとき、元のcontext $\mathcal C$ において同値とする。和はリストの各出現を数え、同じ読み出しが複数回あればその回数だけ足す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx8-probe-reading-list -->
**定義の確認**。$\mathcal L=(F(f),F(f))$ では第一の付着後に $F(f)$ が出現するので第二の増分は0です。補助変数は二組あるため式の和は $2s(F)$ となり、結合増分は第一の増分だけになります。一般に $\mathcal L=(F_i(f_i))_{i=1}^m$ とし、最初の $i$ 項を付着したcontextを $\mathcal C_i$、$\mathcal C_0=\mathcal C$ と書きます。[読み出し増分](../ATX7/index.md#def-atx7-reading-increment)を各段で展開すると

$$
\sum_{i=1}^m c_{\mathcal C_{i-1}}(F_i(f_i))
=\sum_{i=1}^m(\Pi(\mathcal C_i)-\Pi(\mathcal C_{i-1})-s(F_i)).
$$

右辺の中間contextの値が相殺されて上式になります。元の値だけに付着するので、付着の順序を変えても本体の積は同じであり結合増分は不変です。
<!-- definition-example-end -->

<a id="prop-atx8-probe-list-comparison"></a>

<!-- formal-statement-start -->
> **命題（リストの比較と置換上界）**
>
> $\mathcal C[\mathcal L]$ が $\mathcal M$ を供給するなら、任意の拡張 $\mathcal E$ で

$$
c_{\mathcal E}(\mathcal L)\ge c_{\mathcal E}(\mathcal M).
$$

> 同値なリストは結合増分が等しく、付着後に元の値について同じ読み出しを供給する。共通群・型の二読み出しを置換する場合は

$$
c_{\mathcal C}(G(f))\le c_{\mathcal C}(F(f))+D(G\mid F).
$$

> この上界はリスト中の一項の置換にも適用できる。
<!-- formal-statement-end -->

### 証明の見取り図

両リストを付着する総費用を、順序だけ変えて比較します。元の変数に対する読み出しであるため順序交換が可能です。

<!-- proof-start -->
### 証明

$\mathcal E$ に $\mathcal L$、次に $\mathcal M$ を付着すると後者は供給されるので総増分は $c_{\mathcal E}(\mathcal L)$ です。逆順に付着した総増分は

$$
c_{\mathcal E}(\mathcal M)+c_{\mathcal E[\mathcal M]}(\mathcal L).
$$

第二項は各段の[非負増分](../ATX7/index.md#prop-atx7-reading-nonnegativity)の和です。順序不変性から最初の不等式が成立し、同値なら逆向きも成立します。さらに $\mathcal C[\mathcal M]$ が元の値の読み出し $H(h)$ を供給するなら、$\mathcal C[\mathcal L][\mathcal M]$ でも供給します。$\mathcal C[\mathcal L]$ は $\mathcal M$ を供給するので[cut rule](../ATX7/index.md#lem-atx7-reading-cut)を繰り返して $\mathcal M$ を外せます。逆方向も成立します。新補助変数同士の対応を主張しているわけではありません。

置換上界は $F(f)$、次に $G(f)$ を付着した総増分を使います。第二段は $F(f)$ が出現し[供給される](../ATX7/index.md#def-atx7-reading-supply)ので[増分上界](#prop-atx8-probe-defect-bound)より高々 $D(G\mid F)$。逆順で第一段が $c_{\mathcal C}(G(f))$、第二段は[非負](../ATX7/index.md#prop-atx7-reading-nonnegativity)です。従って表示の上界が得られます。他の読み出しを全て先に付着したcontextを新たな出発点に取ります。このcontextで直前の置換上界を適用すると、リスト中の一項についても同じ上界が得られます。
<!-- proof-end -->

特に $F\le G$ なら、リスト中の $F(f)$ を $G(f)$ に置き換える費用差は0以上 $\ell(G)-\ell(F)$ 以下です。逆向きの置換上界では $D(F\mid G)=0$、順方向では $D(G\mid F)=\ell(G)-\ell(F)$ だからです。

## 5. 基準のtapから測る容量

どのプローブも低いtapと高いtapの間に入ります。実際 $F$ 自身のportは[供給の局所計算則](../ATX7/index.md#ref-atx7-local-tap-supply)により十分低い温度 $a$ でtapされるため $T_{ae}\le F$ です。一方[高いtapによる供給](../ATX7/index.md#prop-atx7-high-tap-supply)から、十分高い温度 $b$ にtapされる値は $F$ を供給するので $F\le T_{be}$ です。ここで順序の判断には[供給による順序](#prop-atx8-probe-order-metric)を使いました。低い側のtapを基準にすれば長さの負値を避け、最大増分を測れます。

<a id="def-atx8-probe-floor-capacity"></a>

<!-- formal-statement-start -->
> **定義（床と容量）**
>
> $T_{ae}\le F$ のとき $T_{ae}$ を床とし、相対長さを容量とする。

$$
|F|_a=\ell(F)-\ell(T_{ae}).
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx8-probe-floor-capacity -->
**定義の確認**。$F=T_{4e}$、$a=1$、$I=[\pi/3,2\pi/3]$、$|X|=3$ なら床の条件を満たし $|F|_1=(4-1)\ln3/2$。$a=5$ では $T_{5e}\le F$ が成り立たないため、この差を容量として扱えません。
<!-- definition-example-end -->

<a id="def-atx8-probe-fresh-floor-variable"></a>

<!-- formal-statement-start -->
> **定義（床でtapされた新変数）**
>
> 床でtapされた新変数とは、指定の群・sectorを持ち、その床の単一tapだけに現れる独立変数である。特に断らない限りアルファベットはport群全体とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx8-probe-fresh-floor-variable -->
**定義の確認**。$X=\mathbb Z/3\mathbb Z$ の $x$ を温度1で新しくtapする本体は $[x]_e$ です。既存contextとの積では変数が互いに素で、本体の他の因子は $x$ に依存しません。$x$ の全3割当てが許されます。
<!-- definition-example-end -->

<a id="prop-atx8-probe-capacity-bound"></a>

<!-- formal-statement-start -->
> **命題（容量上界と達成）**
>
> $F$ が床 $T_{ae}$ を持ち、$f$ がその床でtapされているなら

$$
0\le c_{\mathcal C}(F(f))\le |F|_a.
$$

> 全port群を走る床での新変数に対して上界は達成される。
<!-- formal-statement-end -->

### 証明の見取り図

欠損定理の試験プローブを床の単一tapに取ります。上界だけでなく最大値が実現する条件も分かります。

<!-- proof-start -->
### 証明

床の供給に[増分上界](#prop-atx8-probe-defect-bound)を適用し、$c_{\mathcal C}(F(f))\le D(F\mid T_{ae})$ を得ます。床の条件で $\ell(F\vee T_{ae})=\ell(F)$ なので右辺は容量です。下界は[増分の非負性](../ATX7/index.md#prop-atx7-reading-nonnegativity)です。新変数は $T_{ae}$ 自身のportと同じcontextであり、増分は欠損の定義式そのものです。独立な別contextを加えても[錐値の加法性](../ATX6/index.md#prop-atx6-existence)で相殺されます。
<!-- proof-end -->

読み出しごとに容量を測っても、同じ変数を繰り返し読むと全容量は使えません。この未達分を欠損量として区別します。

<a id="def-atx8-probe-list-deficit"></a>

<!-- formal-statement-start -->
> **定義（リストの欠損量）**
>
> 各読み出し $F_i(f_i)$ に床 $T_{a_i e}\le F_i$ を指定し、$f_i$ はその床でtapされているとする。リスト $\mathcal L=(F_i(f_i))_i$ の欠損量を

$$
\operatorname{Def}_{\mathcal C}(\mathcal L)
=\sum_i|F_i|_{a_i}-c_{\mathcal C}(\mathcal L)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx8-probe-list-deficit -->
**定義の確認**。床での新変数 $x$ に同じ $F(x)$ を二回付着すると、第一の増分は容量 $k=|F|_a$、第二は出現により0です。容量の和は $2k$ なので欠損量は $k$ です。一方有向欠損は $D(F\mid F)=0$。欠損量は特定contextとリストに依存する容量の未達分、有向欠損は二プローブ間の比較量です。
<!-- definition-example-end -->

<a id="prop-atx8-probe-deficit-monotonicity"></a>

<!-- formal-statement-start -->
> **命題（欠損量の非負性と単調性）**
>
> 床条件を満たす読み出しリストの欠損量は非負である。読み出しを追加しても減らない。また床を固定し一つのプローブを順序の大きいプローブに置き換えても減らない。
<!-- formal-statement-end -->

### 証明の見取り図

容量は各読み出しの最大費用です。実際の追加費用が容量より大きくならないことが、欠損量の単調性を保証します。

<!-- proof-start -->
### 証明

各段で元の床の供給は持続するので[容量上界](#prop-atx8-probe-capacity-bound)により増分はその容量以下です。これを全段で足すと結合増分は容量の和以下となり、欠損量は非負です。

最後に一項 $G(g)$ を床 $b$ とともに加えたとき、欠損量の変化は

$$
|G|_b-c_{\mathcal C[\mathcal L]}(G(g))\ge0.
$$

一項を $F\le G$ で置換し床 $a$ を保つと、容量の増加は $\ell(G)-\ell(F)$ です。[リストの置換上界](#prop-atx8-probe-list-comparison)より結合増分の増加は高々同じ量なので、その差である欠損量の増加は0以上です。
<!-- proof-end -->

次講では、補助変数による分解が供給の証人となる条件と、結合だけでなく共通部分に相当する演算を調べます。

## 演習

<a id="ex-atx8-a01"></a>

### ATX8-A01

- Level: A

**問題**

$I=[\pi/3,2\pi/3]$、$|X|=5$ とします。温度 $-3,2$ の単一tapの長さと両方向の有向欠損を求めてください。

<!-- solution-start -->
**詳細解答**

[長さ](#def-atx8-probe-length)は $-3\ln5/2,\ln5$ です。結合は最大温度2なので長さ $\ln5$。[有向欠損](#def-atx8-probe-joint-defect)は $D(T_{2e}\mid T_{-3e})=5\ln5/2$、逆向きは0です。
<!-- solution-end -->

<a id="ex-atx8-a02"></a>

### ATX8-A02

- Level: A

**問題**

二プローブの錐値が $\Pi(F)=4,\Pi(G)=6,\Pi(F\vee G)=8$、補助変数の基準値が $s(F)=1,s(G)=2$ とします。長さ、有向欠損、距離を求めてください。

<!-- solution-start -->
**詳細解答**

長さは $4-1=3,6-2=4$、結合では補助変数の基準値が $1+2=3$ なので長さ $8-3=5$。従って $D(G\mid F)=5-3=2,D(F\mid G)=5-4=1$。[距離](#prop-atx8-probe-order-metric)は $2+1=3$。両欠損が正なので順序では比較できません。
<!-- solution-end -->

<a id="ex-atx8-a03"></a>

### ATX8-A03

- Level: A

**問題**

$I=[\pi/3,2\pi/3]$、$|X|=3$、温度 $a=0$ の床で新変数をtapし、温度2と4の二つのtapを同じ変数に付着します。各増分と欠損量を求めてください。

<!-- solution-start -->
**詳細解答**

床からの容量は $\ln3,2\ln3$。温度2を最初に付けると増分は $\ln3$、温度4を付けると長さの差 $(4-2)\ln3/2=\ln3$。結合増分は $2\ln3$ であり[欠損量](#def-atx8-probe-list-deficit)は $3\ln3-2\ln3=\ln3$。逆順なら $2\ln3,0$ となり結合増分は変わりません。
<!-- solution-end -->

<a id="ex-atx8-a04"></a>

### ATX8-A04

- Level: A

**問題**

$F\le G$、$\ell(F)=2,\ell(G)=5$ とします。同じ床 $a$ に対し $\ell(T_{ae})=-1$ のとき、両容量と $D(G\mid F),D(F\mid G)$ を求めてください。

<!-- solution-start -->
**詳細解答**

共通の床 $T_{ae}$ は $T_{ae}\le F\le G$ を満たします。[容量](#def-atx8-probe-floor-capacity)は $2-(-1)=3,5-(-1)=6$。[供給による順序](#prop-atx8-probe-order-metric)より $D(F\mid G)=0$、結合の長さは5なので $D(G\mid F)=5-2=3$ です。
<!-- solution-end -->

<a id="ex-atx8-b01"></a>

### ATX8-B01

- Level: B

**問題**

$I=[\pi/3,2\pi/3]$、$X=\mathbb Z/2\mathbb Z$ とし、独立な $x,y$ が温度1と5でtapされています。温度3で $x+y$ をtapする増分を上下両側から評価してください。

<!-- solution-start -->
**詳細解答**

[供給の局所計算則](../ATX7/index.md#ref-atx7-local-tap-supply)から、温度5から1へのコピーは無料です。$y$ は温度1でもtapされ、$x+y$ もそこで局所計算できます。[有向欠損による増分上界](#prop-atx8-probe-defect-bound)により増分は高々 $(3-1)\ln2/2=\ln2$。逆に[分離補題](#lem-atx8-probe-decoupling)において $\mathcal A=T_e,\mathcal B=T_{5e},G=T_{3e}$ とすれば増分は $D(T_{3e}\mid T_e)=\ln2$ 以上。従って等号です。
<!-- solution-end -->

<a id="ex-atx8-b02"></a>

### ATX8-B02

- Level: B

**問題**

任意の三プローブについて $D(H\mid F)\le D(G\mid F)+D(H\mid G)$ を、付着の順序を利用して示してください。

<!-- solution-start -->
**詳細解答**

$F$ のport $x$ に $G(x),H(x)$ を付着した総増分を $q$ とします。最初の増分は $D(G\mid F)$ です。次は $G(x)$ が出現するため[増分上界](#prop-atx8-probe-defect-bound)で高々 $D(H\mid G)$ です。従って

$$
q\le D(G\mid F)+D(H\mid G).
$$

逆順では

$$
q=D(H\mid F)+c_{F[H(x)]}(G(x))
$$

で第二項は[非負](../ATX7/index.md#prop-atx7-reading-nonnegativity)です。両式を比較して所望の不等式を得ます。新補助変数が独立で同じportを読むため、総増分は[リストの結合増分](#def-atx8-probe-reading-list)として順序に依存しません。
<!-- solution-end -->

<a id="ex-atx8-b03"></a>

### ATX8-B03

- Level: B

**問題**

同じ床で $F\le G$、長さ差が4であるとします。あるリストの一項を $F(f)$ から $G(f)$ に置換したとき、結合増分の変化と欠損量の変化の取り得る範囲を求めてください。

<!-- solution-start -->
**詳細解答**

他の項を先に付着したcontextを $\mathcal E$ とします。[リストの置換上界](#prop-atx8-probe-list-comparison)より $c_{\mathcal E}(F(f))\le c_{\mathcal E}(G(f))+0$、逆向きに $c_{\mathcal E}(G(f))\le c_{\mathcal E}(F(f))+4$。従って結合増分の変化 $\delta$ は $0\le\delta\le4$。容量和の変化は4なので欠損量の変化は $4-\delta$、範囲は $[0,4]$ です。
<!-- solution-end -->

<a id="ex-atx8-c01"></a>

### ATX8-C01

- Level: C

**問題**

$I=[\pi/3,2\pi/3]$、$X=\mathbb Z/3\mathbb Z$ とし、独立な新変数 $x,y$ がともに温度0でtapされています。温度2のtapで $x,y,x+y$ を一度ずつ読むリストの欠損量を求め、最初に $x+y$ を読んでも同じ値になる理由を示してください。

<!-- solution-start -->
**詳細解答**

各容量は $2W_I(e)\ln3=\ln3$ です。$x,y$ を最初に温度2で読むと、それぞれが独立な新変数の床からの読み出しなので[容量上界と達成](#prop-atx8-probe-capacity-bound)により各増分は $\ln3$ です。

その後、二つの明示tapを保持する局所写像

$$
(u,v)\mapsto(u,v,u+v)
$$

を使えば[供給の局所計算則](../ATX7/index.md#ref-atx7-local-tap-supply)から $x+y$ は温度2で供給されるので増分0です。結合増分は $2\ln3$ であり、欠損量は

$$
3\ln3-2\ln3=\ln3.
$$

逆順の例として $x+y$ を先に読み、次に $x$ を読みます。二値が温度2で得られれば $y=(x+y)-x$ もそこで計算できるので第三段は0です。

第一段については、床で $x+y$ が局所計算できるので[容量上界](#prop-atx8-probe-capacity-bound)は $\ln3$ です。逆に[分離補題](#lem-atx8-probe-decoupling)を二つの独立な床tapに適用すると、$x$ だけを温度2へ読む費用 $D(T_{2e}\mid T_0)=\ln3$ 以上となります。従って第一段は $\ln3$ です。

[結合増分の順序不変性](#def-atx8-probe-reading-list)から残り二段の総増分は $2\ln3-\ln3=\ln3$ です。第三段は先に示した通り0なので第二段も $\ln3$ です。どの順序でも付着する三因子は同じで、補助変数はないため総増分は同じです。
<!-- solution-end -->
