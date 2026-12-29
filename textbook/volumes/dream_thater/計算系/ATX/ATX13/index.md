# ATX13 移動と整数shadow

前講では、積を指定sectorへ渡すため有限群上の断片を作り、回路の精度を経路係数で管理しました。今度は、入力を遠ざけて読み出しの下界を得る方法と、有限商を選ぶ前に共通の整数代表を作る方法を学びます。前者は欠損を小さく保つため、後者は商の大きさに依存しない誤差予算で回路を扱うために必要です。

一次資料：[同時アデール比較 E5–E7](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4720-L5231)。前講の[項の実現](../ATX12/index.md#def-atx12-sector-term-realization)と[消失誤差による錐値の類](../ATX11/index.md#def-atx11-vanishing-cone-classes)を用います。全対数は自然対数です。回路、sector、固定温度、読み出しの長さは固定有限とします。数値は必要に応じて添字ごとの列として扱い、付着費用の比較は極限の順序で行います。

## 1. 位置の変更とtapの交換

同じ項を読む場合でも、葉の位置やプローブの位置を変えると増分は変わります。以下では[contextと分離tap](../ATX5/index.md#def-atx5-context)、[sectorに沿った三角変換](../ATX6/index.md#def-atx6-triangular)、[プローブ](../ATX7/index.md#def-atx7-probe)を前講までと同じ意味で用います。まず回路評価を含む値の凸性を確認します。

<a id="prop-atx13-moving-terms"></a>

<!-- formal-statement-start -->
> **命題（項読み出しの移動と凸性）**
>
> 固定有限の項読み出しリストを持つcontextに対し、以下が成立する。

> 1. 値と項の葉にも作用させた可逆な三角変換は、値・増分・供給を保つ。
> 2. contextとプローブを同じベクトルだけ平行移動すると増分・供給は不変で、読み出し付きの値の変化は元のcontextの平行移動項だけである。
> 3. 本体の脚位置と各プローブの平行移動ベクトルに関して読み出し付きの値は同時凸である。他のデータ（係数、葉の関数、項の式、sector）は固定し、比較する各配置でcontextが有効かつ葉が固定床を持つと仮定する。
<!-- formal-statement-end -->

### 証明の見取り図

回路の評価を固定した方法で行い、移動後にもその評価が使えるようにします。凸性の比較では新しい脚のうち動かすものと動かさないものを区別します。

<!-- proof-start -->
### 証明

通常の値と読み出しについては[三角変換不変性](../ATX6/index.md#lem-atx6-reindex)と[錐値の平行移動則](../ATX6/index.md#prop-atx6-existence)が使えます。三角変換は葉を新変数の関数に読み替え、標準評価で追加する証人をそのまま対応させます。変数ブロックの大きさとsectorは変わらず、評価の付着の基準値も不変です。

平行移動の場合は[sector上の方向別温度](../ATX5/index.md#def-atx5-sector)を確認します。縦単位ベクトルを $e$、単位方向を $n$ とすると、固定ベクトル $v$ の温度は

$$
\tau_v(n)=\frac{n\cdot v}{n\cdot e}.
$$

固定sectorは開半円内の閉区間なので分母は正の下界を持ちます。従って有限個のsector全体で $|\tau_v(n)|\le M$ となる実数 $M$ を取れます。

[sector合同の温度マスク](../ATX12/index.md#def-atx12-sector-congruence)は高さ $h+M$、床 $a$ から出発します。地点の温度は $\tau_{p+v}(n)=\tau_p(n)+\tau_v(n)$ なので、移動後の高さは少なくとも $(h+M)-M=h$、床は少なくとも $a-M$ です。[合同の計算則](../ATX12/index.md#prop-atx12-sector-congruence-rules)により断片の一致は移動後も成立します。

逆移動 $-v$ で逆向きも成立し、床付きの値と有界プローブもそれぞれ床・上下温度を $M$ だけ緩めれば保たれます。

従って三角変換と平行移動はいずれも拡張と項の実現を互いに移します。[項読み出しの付着則](../ATX12/index.md#prop-atx12-sector-term-attachment-rule)で実現後の通常の供給と増分を用いれば、項の供給・増分も保存されます。平行移動では付着後の値の移動項から新変数の基準値の移動項を引くため旧変数の移動項だけ残ります。

凸性では有限個の比較配置（中間配置も含む）で全ての葉に共通する低い床を選びます。全配置で同じ分割、同じ高温残余tap、同じ順序で[断片構成](../ATX12/index.md#lem-atx12-sector-fragment-construction)を行います。評価で付加した脚の位置は固定され、その係数は同じ割当ての関数です。最後の読み出しの脚だけが各プローブの移動とともに動きます。[錐値の同時凸性](../ATX6/index.md#prop-atx6-existence)を拡張本体に適用すると中間配置の値は両端の凸結合以下です。評価基準値は固定、最後の読み出しの基準値は移動ベクトルのアフィン関数なので、それらを引いても不等式は保たれます。
<!-- proof-end -->

例えば共通床が1で、移動ベクトルの温度が全sectorで $[-2,3]$ にあるなら $M=3$ を使えます。移動前の高さ8の合同マスクは移動後に高さ5の合同を保証します。

また基礎tapを追加すると、それをもう一つの読み出しに数えることで読み出し付きの値は非減少です。互いに供給する二組のtapは、その和集合をどちらからも無料で得られるので交換できます。[供給された読み出しの追加](../ATX7/index.md#prop-atx7-supplied-reading-addition)と[極限供給のcut](../ATX11/index.md#prop-atx11-limit-probe-calculus)を使えば、通常の供給、床の存在、項の供給が順に一致します。例えば同じ型・群の新変数 $y$ と既存値 $x$ が同地点でtap済みなら、$y\mapsto y+x$ の三角変換後に $y=(y+x)-x$ をtapで復元できます。従って基礎tapを元に戻し、読み出しの中だけで置換を実現できます。

## 2. 独立な入力を除く

あるgateで第二入力のtapが出力プローブより十分高い温度にあるなら、読み出しから見てその入力を零に置換できます。元の位置での増分を、置換後の簡単な計算と比較します。

<a id="lem-atx13-term-decoupling"></a>

<!-- formal-statement-start -->
> **補題（回路読み出しの分離）**
>
> 独立な二つのcontextからそれぞれ項リスト $x,y$ を取り、その積contextで固定有限回路の出力を有界プローブのリストで読む。全入力は固定床を持ち、乗法gateは厳密分離の仮定を満たす。結合増分は、第一contextだけで $y$ を同じ型の零に置き換えた回路を読む増分以上である。
<!-- formal-statement-end -->

### 証明の見取り図

第二contextを縦に移動させると、その入力は出力プローブから区別できなくなります。十分遠方で一定となる凸関数を元の配置まで戻すのが要点です。

<!-- proof-start -->
### 証明

第二contextの全脚とその入力項の評価に使うプローブを $te$ だけ動かし、出力のプローブは固定します。結合増分を $c(t)$ とします。[移動と凸性](#prop-atx13-moving-terms)を読み出し付きの値に使うと凸であり、元の積contextの値は $t$ に関してアフィンなので差 $c(t)$ も凸です。

$t=0$ で全入力の共通床を $a$ とします。移動後の第二入力には $a+t$ のtapが供給されるため $t\ge0$ で共通床 $a$ が保たれ、第二入力は零と温度 $a+t$ で合同です。

固定回路の[経路係数](../ATX12/index.md#def-atx12-sector-circuit-path-factor)には正の下界 $\sigma$ があり、第一入力は変更しないためどの温度でも自分自身と合同です。従って全葉は温度 $a+t$ で対応し、[回路の有限温度精度伝播](../ATX12/index.md#prop-atx12-sector-circuit-precision)より出力は第二入力を零に置換した出力と温度 $a+\sigma t$ で合同です。

出力プローブの上界温度の最大を $H$ とすると、$t\ge\max(0,(H-a)/\sigma)$ で全出力読み出しを置換できます。[項読み出しの付着則](../ATX12/index.md#prop-atx12-sector-term-attachment-rule)により増分は不変です。置換後は第一contextのみの関数なので積加法性から第二contextの値が差で消え、$c(t)$ は目的の増分 $c_0$ になります。十分大きい正の $t$ を取って凸性を $0,2t$ の中点に使うと

$$
2c_0=2c(t)\le c(0)+c(2t)=c(0)+c_0.
$$

[錐値の商の全順序](../ATX11/index.md#prop-atx11-vanishing-cone-order)で $c_0$ を引いて結論を得ます。
<!-- proof-end -->

床0、経路係数下界 $1/3$、出力プローブの上界温度4なら $t\ge12$ で第二入力の効果を読み出し上消せます。

二つの独立入力のうち、第二入力の代わりに新しい基準入力を入れたときの欠損が分かっているとします。例えば入力欠損2、基準出力欠損1なら、実出力の欠損を3以下に抑えたいのです。

<a id="lem-atx13-deficit-propagation"></a>

<!-- formal-statement-start -->
> **補題（欠損上界の伝播）**
>
> 共通床 $a$ の項 $x,y$ を独立contextから取り、gate $\Gamma$ の出力を $z=\Gamma(x,y)$ とする。第二入力と出力の有界プローブ $F_y,F_z$ は床以上とする。任意のcontextで床付き入力に対し $F_y(y)$ の供給から $F_z(\Gamma(x,y))$ の供給が従うと仮定する。

> 第三の独立contextから $y$ と同群・同型で床 $a$ の項 $w$ を取る。$d_y$ を第二入力の欠損、$d_z$ を実出力の欠損、$\delta$ を第一・第三context上の比較出力 $\Gamma(x,w)$ の欠損とすると

$$
d_z\le d_y+\delta.
$$
<!-- formal-statement-end -->

### 証明の見取り図

同じ第一入力を持つ二つの出力の差は、第二入力の差をgateに通した結果です。差の読み出しを一緒に付着することで、出力を交換します。

<!-- proof-start -->
### 証明

[床と容量](../ATX8/index.md#def-atx8-probe-floor-capacity)と[リストの欠損量](../ATX8/index.md#def-atx8-probe-list-deficit)に従い、容量を $C_y,C_z$ と書きます。三contextの積で、実出力の読み出し、次に $F_y(y-w)$ を付着します。第一の増分は $C_z-d_z$、第二は[容量上界](../ATX8/index.md#prop-atx8-probe-capacity-bound)より高々 $C_y$ です。従って結合増分 $D$ は

$$
D\le C_z-d_z+C_y.
$$

付着順を逆にします。差 $y-w$ も床で供給されています。仮定を差に適用して $F_z(\Gamma(x,y-w))$ を供給できます。[sector指定乗法gate](../ATX12/index.md#def-atx12-sector-multiplication-gate)の双加法性（生の積の双加法性を[項群](../ATX12/index.md#def-atx12-sector-term-group)に移したもの）により

$$
\Gamma(x,y-w)=\Gamma(x,y)-\Gamma(x,w).
$$

[消失誤差の下でのプローブ計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)で出力の二読み出しが差の存在下で互いを供給するので、$D$ は比較出力と差の結合増分に等しくなります。

比較出力を先に読みます。第一と第三contextだけを用いて付着できるので増分は $C_z-\delta$。第二contextはその拡張と独立のままです。[回路読み出しの分離](#lem-atx13-term-decoupling)を差の回路に適用し、第一・第三側の入力 $w$ を零に置換すると、第二の増分は少なくとも $C_y-d_y$ です。よって

$$
C_z-\delta+C_y-d_y\le D\le C_z-d_z+C_y.
$$

共通容量を引いて整理すると目的の不等式を得ます。独立性がなければ比較出力の付着後も第二contextが分離しているとは限らず、この下界の論証ができません。
<!-- proof-end -->

比較する入力について加法的な回路なら、同じ差の等式が成立するため証明をそのまま使えます。鎖の第 $j$ 段で新しい第一入力を独立に加えるとき、比較欠損を $\delta_j$ とすると

$$
d_j-d_{j-1}\le\delta_j,\qquad
d_m\le d_0+\sum_{j=1}^m\delta_j.
$$

容量差を使う[欠損の単調性](../ATX8/index.md#prop-atx8-probe-deficit-monotonicity)から比較プローブを拡大した場合の欠損は元の欠損以上なので、拡大して上界を計算しても構いません。

複数の鎖が同じ旧変数に依存しているときは、そのうち一つを進める前に他の読み出しを付着します。[リストの欠損量](../ATX8/index.md#def-atx8-probe-list-deficit)は容量の和から結合増分を引いたものです。その条件のもとで残る費用を区別します。

<a id="def-atx13-conditional-deficit"></a>

<!-- formal-statement-start -->
> **定義（条件付き欠損）**
>
> 床を指定した読み出しリスト $\mathcal L$ と追加読み出し $F(u)$ に対し、$\mathcal L$ を先に付着したcontextで計算した $F(u)$ の欠損を条件付き欠損 $d(F(u)\mid\mathcal L)$ とする。すなわち追加読み出しの容量から、二つの結合増分の差を引く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx13-conditional-deficit -->
**定義の確認**。容量3の読み出しの追加前後の結合増分が4と6なら、条件付き増分は2、条件付き欠損は $3-2=1$ です。[付着則](../ATX12/index.md#prop-atx12-sector-term-attachment-rule)により差は評価の証人の選択に依存しません。
<!-- definition-example-end -->

他の鎖のリストを $\mathcal L$ とすると容量の加法性と逐次増分から

$$
d(\mathcal L,F_y(y))=d(\mathcal L)+d(F_y(y)\mid\mathcal L).
$$

出力側も同じ分解になります。$\mathcal L$ を先に付着してから新しい独立因子を加え、[欠損伝播](#lem-atx13-deficit-propagation)を適用すれば

$$
d(F_z(z)\mid\mathcal L)\le d(F_y(y)\mid\mathcal L)+\delta_j.
$$

基準出力は新しい第一入力と独立な基準入力だけを使うので $\delta_j$ は変わりません。二式に共通の $d(\mathcal L)$ を足すことで、古い相関入力のリスト全体の欠損も追加損失 $\delta_j$ で制御できます。

## 3. 一つの整数値を多くの有限商で使う

有限商ごとに断片を選び直すと、それぞれの商での代表が整合する保証がありません。そこで係数環に基底を選び、座標が小さい整数値を共通に作ります。

<a id="def-atx13-literal-size"></a>

<!-- formal-statement-start -->
> **定義（整数値と対数サイズ）**
>
> $\mathcal O$ を基底を固定した有限階数 $d$ の自由 $\mathbb Z$ 加群である環とする。割当ての $\mathcal O$ 値関数を整数値（literal value）と呼ぶ。その全割当てで各基底座標の絶対値が $e^G$ 以下のとき、$G\ge0$ を対数サイズ上界とする。行列・組の場合も各成分に同じ上界を課す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx13-literal-size -->
**定義の確認**。$\mathcal O=\mathbb Z[t]/(t^2-2)$ の基底を $1,t$ とし、$x=2+t$ または $-1+3t$ を取る関数を考えます。基底 $1,t$ に関する座標組はそれぞれ $(2,1),(-1,3)$ です。全割当てで四つの座標の絶対値が3以下なので $e^G=3$、すなわち $G=\ln3$ が使えます。値域は有限で、各添字でtapできます。
<!-- definition-example-end -->

階数 $d\ge1$ の場合、固定基底 $e_1,\ldots,e_d$ で積を $e_i e_j=\sum_{k=1}^d m_{ijk}e_k$ と展開します。整数 $m_{ijk}$ は基底どうしの積の第 $k$ 座標（構造定数）です。入力を $x=\sum_i x_i e_i,\ y=\sum_j y_j e_j$ と書くと、分配法則から

$$
xy=\sum_{k=1}^d\left(\sum_{i,j=1}^d x_i y_j m_{ijk}\right)e_k.
$$

従って第 $k$ 座標の絶対値は

$$
\left|\sum_{i,j} x_i y_j m_{ijk}\right|
\le e^{G_1+G_2}\sum_{i,j}|m_{ijk}|.
$$

ここで $G_1,G_2$ はそれぞれ $x,y$ の対数サイズ上界です。全座標を同時に抑える環定数を

$$
C=\ln\max\left(1,\max_k\sum_{i,j}|m_{ijk}|\right)
$$

と取れば、各入力座標の絶対値上界 $e^{G_1},e^{G_2}$ に対して積の座標は $e^{G_1+G_2+C}$ 以下です。階数0の零環を許す場合は全座標条件が空なので $C=0$ とします。整数の積を計算するだけならサイズの和に環定数を足せば十分ですが、gateの出力は指定sectorでの断片です。その断片を小さく選ぶための余裕を、各gateにあらかじめ割り当てます。

<a id="def-atx13-integral-circuit"></a>

<!-- formal-statement-start -->
> **定義（整数回路と構文サイズ）**
>
> 整数値を葉とし、スカラー倍、和、[厳密分離されたsectorの乗法gate](../ATX12/index.md#def-atx12-sector-multiplication-gate)、sector拡大を行う固定有限回路を整数回路とする。全葉は共通床でtap済みとする。各gate $g$ に実数 $L_g\ge2$ を割り当てる。

> 固定基底の構造定数から得る環定数 $C\ge0$ を用い、葉では指定された対数サイズ、スカラー倍では入力とスカラーのサイズの和に $C$ を加え、$r\ge1$ 項の和では最大サイズに $\ln r$ を加える。gateでは両入力サイズに $C+2L_g$ を加え、sector拡大では変えない。この再帰的上界を構文サイズとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx13-integral-circuit -->
**定義の確認**。$\mathbb Z$ では $C=0$。サイズ $\ln2,\ln3$ の葉を $L=2$ のgateで掛ければ構文サイズは $\ln6+4$。この値にサイズ0の値を足すと上界は $\ln6+4+\ln2$ です。これは後で選ぶ整数代表のための予算であり、単なる積の絶対値の対数ではありません。
<!-- definition-example-end -->

一つの商環で合同になっても、別の商環では合同にならない可能性があります。ここでいう合同は、整数の剰余の一致そのものではなく、還元した値どうしの差が指定温度で供給される[sector上の合同](../ATX12/index.md#def-atx12-sector-congruence)です。整数値に対して全商環で同じ条件を要求します。

<a id="def-atx13-integral-shadow"></a>

<!-- formal-statement-start -->
> **定義（出力の整数shadow）**
>
> 整数回路の出力と同じ型の整数値で、任意の有限商環への還元が固定床を持つ葉としてその商環で評価した出力項と温度 $h$ で合同になるものを、精度 $h$ の整数shadowとする。同一の整数値が全有限商環（添字ごとに変わる列も含む）に対して働くことを要求する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx13-integral-shadow -->
**定義の確認**。gateを含まず葉 $x$ に整数2を足す回路では $x+2$ 自身がshadowです。共通床で演算でき、どの商環でも還元は和を保つので差は零です。任意の温度で合同になります。gateを持つ場合は単に一つの商で代表を取るだけではこの全称条件を満たせません。
<!-- definition-example-end -->

## 4. 一回の切断と繰り上がり

例えば法11の中心区間は $[-5,5]$ です。$x=3,y=-4$ なら差7は剰余としては $-4$ で、整数としての差を戻すには11を追加します。中心持ち上げの非線形性を、この少数の繰り上がりとして記録します。

以後 $\omega(I)$ は[角度質量](../ATX10/index.md#def-atx10-probe-angular-mass)、$\phi$ は加法群の準同型を表します。$t_+=\max(t,0)$ と書き、温度の床からの正の超過だけを数えます。

<a id="lem-atx13-angular-cut"></a>

<!-- formal-statement-start -->
> **補題（整数値の一回の角度切断）**
>
> 共通床 $a$ でtap済みの型 $B\subseteq I$ の $\mathbb Z^k$ 値 $x$（$k\ge1$）が対数サイズ $G$ を持つとする。$B$ を内部が交わらない二つのsector $J,K$ に切る。実数 $H\ge a,L\ge2$ に対し、通常の付着によって型 $J$、床 $a$、サイズ $G+L$ の整数値 $y$ を得られる。

> 任意の有限可換群への準同型 $\phi$（添字により変わってよい）について

$$
\phi(x)\equiv_{H,J}\phi(y).
$$

> また、全ての開始拡張で付着増分の合計は非負で、上界は

$$
2\omega(I)k(H-a)Le^{-L}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

一度だけ小さい整数を法として断片を作り、それを中心の箱へ持ち上げます。持ち上げは加法的でないため、はみ出したときの繰り上がりだけを別に記録します。高い温度が必要な領域の幅を狭めることで、残余のtapを無料にできます。

<!-- proof-start -->
### 証明

奇数 $M$ を $e^{G+L}\le M\le2e^{G+L}$ に取ります。この区間の長さは $e^{G+L}\ge e^2>2$ なので奇数が存在します。各座標を $-(M-1)/2$ から $(M-1)/2$ の整数に持ち上げます。$|x_j|\le e^G < (M-1)/2$（$L\ge2$）なので元の $x$ はこの中心持ち上げと一致します。

**境界でのtap。** [角度質量](../ATX10/index.md#def-atx10-probe-angular-mass)の正規化方向を使い、二sectorの共通境界を原点とした符号付き座標 $u$ を $J$ の内部で正、$K$ の内部で負にします。

縦方向からの角度を $\vartheta$、境界角を $\vartheta_0$ とし、

$$
u=\pm(\tan\vartheta-\tan\vartheta_0)
$$

と置きます。符号は $J$ 側が正になるように選びます。横単位ベクトル $f$ を $n\cdot f=\sin\vartheta$ となる向きに取ります。地点 $P=p_e e+p_f f$ の温度は

$$
\tau_n(P)=p_e+p_f\tan\vartheta.
$$

従って係数を

$$
p_e=H\mp s\tan\vartheta_0,\qquad p_f=\pm s
$$

と取れば温度を

$$
\tau_P(u)=H+su,\qquad s\longrightarrow+\infty
$$

とします。各添字で全sector上のこの温度を支配する残余温度 $b$ を取り、$b$ も無限大へ送ります。

[断片構成](../ATX12/index.md#lem-atx12-sector-fragment-construction)の二片の構成を $\bar x=x\bmod M$ に適用します。

新しい独立な残余群の変数 $\bar y,\bar z$ をそれぞれ $J,K$ の型で床 $a$ に置き、$\bar x-\bar y-\bar z$ を温度 $b$ でtapします。この接合の付着は無料です。

$\bar y$ の中心持ち上げを $y$ とします。床で局所計算でき、各座標は $(M-1)/2\le e^{G+L}$ 以下です。$K$ で $\tau_P>a$ となるのは $-(H-a)/s<u\le0$ の部分だけです。

角度を動かす変数は $\vartheta$、境界角 $\vartheta_0$ は固定です。開半円内では $\cos\vartheta>0$ なので、

$$
\frac{du}{d\vartheta}=\pm\frac1{\cos^2\vartheta}.
$$

積分の変数を角度から $u$ に替えると

$$
|d\vartheta|=\cos^2\vartheta\,|du|.
$$

角度質量の定義 $d\omega=\tfrac12\cos\vartheta\,|d\vartheta|$ から

$$
d\omega=\tfrac12\cos^3\vartheta\,|du|
\le\tfrac12|du|.
$$

ここで絶対値は $u$ の向きが角度の向きと逆でも測度を正に取るためです。

[角度マスクの長さ](../ATX10/index.md#prop-atx10-probe-mask-calculus)による増分上界は、$K$ の床付き変数について

$$
k\ln M\int_K(H+su-a)_+\,d\omega
\le \frac{k\ln M}{2}\int_{-(H-a)/s}^{0}(H+su-a)\,du.
$$

積分は底辺 $(H-a)/s$、高さ $H-a$ の三角形の面積なので右辺は $k\ln M(H-a)^2/(4s)$。これは固定 $M$ のもとで0へ収束し、[極限供給の一様判定](../ATX11/index.md#lem-atx11-limit-uniform-supply)で $P$ のtapが供給されます。残余も $b$ の選択から $P$ で供給され、加算によって $\bar x-\bar y$ を $P$ で得ます。

**繰り上がりの費用。** $\bar x-\bar y$ の中心持ち上げを $v$ と置き、整数差を

$$
x-y=v+c
$$

と分解します。$v$ は $P$ と床 $a$ で局所計算できます。$c$ も床で計算できます。各旧割当てを固定すると新変数 $\bar y_j$ は一様です。中心区間の整数端点を $m=(M-1)/2$ と書きます（sector $K$ とは別の量です）。

$x_j\ge0$ では差が箱を上に出る条件は $x_j-y_j>m$ です。従って

$$
-m\le y_j\le x_j-m-1
$$

の整数を数えると $x_j$ 個です（零なら空区間）。負の場合は差が箱を下に出る条件が $x_j-y_j<-m$ となります。

$$
x_j+m+1\le y_j\le m
$$

の整数を数えると $-x_j$ 個です。いずれも $|x_j|$ 個です。

従って $c_j$ は $-M,0,M$ のいずれかで、条件付き確率は

$$
\Pr(c_j\ne0\mid\text{旧割当て})=\frac{|x_j|}{M}\le e^{-L}.
$$

旧割当てで平均すると無条件確率 $p_j=\Pr(c_j\ne0)$ も $e^{-L}$ 以下です。[まれな例外のエントロピー上界](../ATX6/index.md#prop-atx6-rare)の証明と同じく、非零事象の有無と非零時の符号を分けます。非零時の符号は高々二種類なので、$0<p_j<1$ のとき

$$
\operatorname{Ent}(c_j)
\le -p_j\ln p_j-(1-p_j)\ln(1-p_j)+p_j\ln2.
$$

$-\ln(1-p_j)=\int_0^{p_j}(1-t)^{-1}\,dt\le p_j/(1-p_j)$ から、第二項は $p_j$ 以下です。従って

$$
\operatorname{Ent}(c_j)\le p_j(1-\ln p_j+\ln2)
\le e^{-L}(1+L+\ln2)\le2Le^{-L}.
$$

中間の関数を $f(p)=p(1-\ln p+\ln2)$ と置きます。動かす変数は確率 $p$ で、正の範囲では

$$
f'(p)=\frac{df}{dp}=\ln(2/p)>0
\qquad(0<p\le1).
$$

従って $p_j$ を上界 $e^{-L}$ に置き換えられ、最後は $1+\ln2\le2\le L$ から従います。$p=0$ は連続延長で0です。

各座標のエントロピーの和は組のエントロピーの上界なので、[錐値のエントロピーtap上界](../ATX6/index.md#prop-atx6-entropy-copy)を床 $a$、追加温度 $H$ の $c$ に適用した費用は

$$
(H-a)\omega(B)\operatorname{Ent}(c)
\le2\omega(I)k(H-a)Le^{-L}.
$$

**全商への移送。** ここまでの付着は $\phi$ を選ぶ前に完了しています。任意の $\phi$ について $v$ のtapから $\phi(v)$ を $P,a$ で局所計算できます。

二tapの結合は $J$ で $H$ 以上、他で $a$ 以上です。$c$ の $H$ のtapから $\phi(c)$ も得ます。

[マスクと準同型](../ATX10/index.md#prop-atx10-probe-mask-homomorphisms)と[極限での加算とcut](../ATX11/index.md#prop-atx11-limit-probe-calculus)により同じマスクで和 $\phi(v)+\phi(c)=\phi(x)-\phi(y)$ が供給されます。

$\phi$ の値域に応じた追加費用はなく、残余tapの費用評価は補助群の $M$ に関するものでした。開始時に別の拡張があっても新変数は一様な独立因子として付けるので上界は変わりません。

添字依存の $G_i$ の場合は $M_i$ を先に決め、$(\ln M_i)/s_i\to0$ となる $s_i\to\infty$ を選び、最後に $b_i$ を選びます。これで三角形の誤差も0となり、確率上界は各添字で同じです。
<!-- proof-end -->

切断温度の傾き $s$ を大きくしても $J$ では温度 $H$ 以上のままです。$K$ に残る正の超過温度は幅 $(H-a)/s$ の三角形だけです。費用上界の二つの小ささ（この幅と、繰り上がり確率 $e^{-L}$）は別の選択で得ます。

## 5. 回路全体のサイズと費用

二つの切断で指定sectorを取り出せるようになりました。回路全体では各gateの誤差を後続経路の最小分担率で割り戻します。経路係数は[前講の定義](../ATX12/index.md#def-atx12-sector-circuit-path-factor)に従います。

<a id="lem-atx13-shadow-construction"></a>

<!-- formal-statement-start -->
> **補題（整数shadowの同時構成と誤差）**
>
> 全sectorが $I$ に含まれる整数回路を共通床 $a$ で評価する。環の階数を $d$、空経路も含む経路係数の正の下界を $\sigma$ とする。実数 $h\ge a$ に対し全出力の精度 $h$ の整数shadowを同じ拡張で構成でき、各shadowは床 $a$ と構文サイズ上界を持つ。

> 任意の開始拡張で総付着増分 $\varepsilon$ は

$$
0\le\varepsilon\le
4\omega(I)d\frac{h-a}{\sigma}\sum_g L_g e^{-L_g}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各gateの生の整数積を作り、左側と右側を切って出力sectorを残します。後続gateで超過温度が縮むことを見越し、切断時の温度を高くしておきます。

<!-- proof-start -->
### 証明

階数0では全値は零なので付着不要です。$d\ge1$ とします。基底 $e_j$ に対し $e_i e_j=\sum_\ell m_{ij\ell}e_\ell$ と書き、

$$
C=\ln\max\left(1,\max_\ell\sum_{i,j}|m_{ij\ell}|\right)
$$

を選べば、座標上界 $e^{G_1},e^{G_2}$ の積の各座標は $e^{G_1+G_2+C}$ 以下です。和についても $r e^{\max G_j}$ が上界です。これで構文サイズの通常演算部分を確認できます。

切断温度を

$$
H=a+\frac{h-a}{\sigma}
$$

とします。スカラー倍と和は床で整数のまま計算します。gateではその二整数入力の生の積を床で作り、[一回の角度切断](#lem-atx13-angular-cut)を $k=d,L=L_g$ で二度適用し、指定sectorを残します。最初の合同を狭いsectorに制限し、二度目の合同と加えると、生の積と最終整数値は出力sectorで $H$ 合同です。余分なサイズは高々 $2L_g$、付着費用は高々 $4\omega(I)d(H-a)L_ge^{-L_g}$。再利用するgateの整数値は一度だけ作ります。全gateで和を取れば主張の費用になります。

任意の有限商環の列を固定します。各切断で準同型 $\phi$ にその加法的還元を選べば、還元された整数gate出力は還元入力の生の積と指定sectorで $H$ 合同です。[sector断片](../ATX12/index.md#def-atx12-sector-fragment)は生の積とそのsectorで一致するので、[実現の一致](../ATX12/index.md#prop-atx12-sector-realization-independence)を通じて整数gate出力と還元入力の項出力の通常の合同になります。

最後に、入力自体の誤差を伝播させます。ノード $w$ への全経路の係数の最小を $\rho_w$ とし、空経路の係数を1とします。還元した整数値と本来の項が温度 $a+\rho_w(H-a)$ で合同であることを回路順に示します。葉では完全に等しく、和や準同型では最小の温度が保存されます。gateの二入力を $w_1,w_2$、最小分担率を $m_1,m_2$ とすれば

$$
\rho_w=\min(1,m_1\rho_{w_1},m_2\rho_{w_2}).
$$

生の積の差を、第一入力だけを変更した差と第二入力だけを変更した差に分けます。双加法性により、例えば

$$
xy-x'y'=(x-x')y+x'(y-y').
$$

一つの入力を変えるごとに他方の床 $a$ を保ったまま[gateの温度伝播](../ATX12/index.md#lem-atx12-gate-temperature-propagation)を使うと、超過温度はそれぞれ $m_1\rho_{w_1}(H-a)$、$m_2\rho_{w_2}(H-a)$ 以上です。新しい切断の超過温度は $H-a$。三つの差を[合同の計算則](../ATX12/index.md#prop-atx12-sector-congruence-rules)で加えるとその最小が残ります。出力では $\rho_w\ge\sigma$ より $a+\rho_w(H-a)\ge h$ となります。商環の選択は整数付着に使っていないので同じshadowが全商環で働きます。
<!-- proof-end -->

### 他の商環での回復

$h'\in[a,h]$ で一つの商環内の出力tapが得られたとします。合同でそのshadowのtapに交換でき、還元がshadowの値域で単射なら局所計算で整数shadowを得ます。サイズ上界 $G$ の場合、整数 $m>2e^G$ なら法 $m$ の還元で各座標が区別できます。二座標が同じ剰余なら差は $m$ の倍数ですが絶対値は $2e^G<m$ なので零です。

値域の大きさは高々 $(2\lfloor e^G\rfloor+1)^d$ です。従って[エントロピーtap上界](../ATX6/index.md#prop-atx6-entropy-copy)をshadowに使う際には、商環の大きさではなくこの数の対数で抑えられます。また切断の選択を固定すると付着の新因子は元の変数と新変数の関数、基準値は残余温度・sector・補助群で決まります。費用上界を $\varepsilon_0$ と書くと、任意の拡張で費用は $[0,\varepsilon_0]$ に入るため[読み出し増分の摂動評価](../ATX12/index.md#lem-atx12-sector-reading-perturbation)により、もとの読み出し増分の変化の絶対値も高々 $\varepsilon_0$ です。次講では有限環を選び、乗法に適したプローブの容量を測ります。

## 演習

<a id="ex-atx13-a01"></a>

### ATX13-A01

- Level: A

**問題**

型を固定した新変数 $y$ と既存のtap $x$ が同じ地点にあり、ともに $\mathbb Z/7\mathbb Z$ 値です。$y$ を $y+x$ に置換する逆操作を示してください。

<!-- solution-start -->
**詳細解答**

旧割当てを固定すると $y\mapsto y+x$ は平行移動であり、逆は $y'\mapsto y'-x$ です。例えば $x=3,y=6$ なら $y'=2$、$2-3=6\bmod7$。同じ地点に $x$ のtapがあるため $y'$ から $y$ のtapも復元でき、逆向きも可能です。[移動と凸性](#prop-atx13-moving-terms)の三角変換とtap交換を適用できます。
<!-- solution-end -->

<a id="ex-atx13-a02"></a>

### ATX13-A02

- Level: A

**問題**

床 $a=1$、二段gateの最小経路係数 $\sigma=1/6$、出力の目標温度 $h=5$ のとき切断温度を求めてください。

<!-- solution-start -->
**詳細解答**

[整数shadowの構成](#lem-atx13-shadow-construction)の式へ代入します。

$$
H=1+\frac{5-1}{1/6}=25.
$$

最悪の経路で超過温度24が $1/6$ 倍されても4が残り、床を戻すと5です。
<!-- solution-end -->

<a id="ex-atx13-a03"></a>

### ATX13-A03

- Level: A

**問題**

$M=11$ の中心持ち上げで $x=3$、$y$ を中心整数から一様に取るとき、繰り上がりが生じる $y$ と確率を求めてください。

<!-- solution-start -->
**詳細解答**

中心区間は $[-5,5]$。$3-y>5$ は $y<-2$、$3-y<-5$ は $y>8$ です。前者の $y=-5,-4,-3$ のみが該当し、差は8,7,6、中心持ち上げはそれぞれ $-3,-4,-5$ なので $c=11$。確率は $3/11$ です。
<!-- solution-end -->

<a id="ex-atx13-a04"></a>

### ATX13-A04

- Level: A

**問題**

入力プローブの容量が7で欠損2、比較出力の容量が9で欠損1のとき、実出力の増分の保証を求めてください。

<!-- solution-start -->
**詳細解答**

[欠損上界の伝播](#lem-atx13-deficit-propagation)の仮定下では $d_z\le2+1=3$。実出力容量は比較出力と同じ9なので増分は $9-d_z\ge6$ です。容量7は入力増分が5であることを表しますが、出力の容量そのものではありません。
<!-- solution-end -->

<a id="ex-atx13-b01"></a>

### ATX13-B01

- Level: B

**問題**

出力プローブの上界温度が9、床が1、経路係数の下界が $1/4$ とします。分離補題で第二contextをどれだけ動かせばよいですか。また凸性から元の増分の下界を導いてください。

<!-- solution-start -->
**詳細解答**

[回路読み出しの分離](#lem-atx13-term-decoupling)の伝播温度は $1+t/4$。これが9以上となるのは $t\ge32$ です。$c(32)=c(64)=c_0$（零置換後の増分）なので中点凸性から

$$
c_0\le\tfrac12(c(0)+c_0).
$$

両辺を2倍して $c_0$ を引けば $c(0)\ge c_0$。単に $c(t)$ の極限を取るだけでなく、十分遠方で一定になることを使っています。
<!-- solution-end -->

<a id="ex-atx13-b02"></a>

### ATX13-B02

- Level: B

**問題**

$k=2,H-a=3,s=10^4,M=101$ として一回の切断で残余のtap以外に必要な $K$ 側のtapの費用上界を求め、$M_i\to\infty$ の場合の $s_i$ の選択例を示してください。

<!-- solution-start -->
**詳細解答**

[一回の角度切断](#lem-atx13-angular-cut)の三角形の上界へ代入します。

$$
\frac{k\ln M(H-a)^2}{4s}
=\frac{18\ln101}{40000}.
$$

これは約0.002077です。$M_i$ が増える場合、$s_i=i(1+\ln M_i)$ とすれば $s_i\ge i$ かつ $(\ln M_i)/s_i\le1/i$。同じ評価は0へ収束します。単に $s_i\to\infty$ とするだけでは $\ln M_i$ の増加を抑えられません。
<!-- solution-end -->

<a id="ex-atx13-b03"></a>

### ATX13-B03

- Level: B

**問題**

読み出し二本の容量の和が12、結合増分8とします。一方の読み出しだけを残した場合の容量5、増分4です。除いた読み出しの条件付き欠損を求め、欠損伝播補題の仮定を満たす独立な新しい因子で残した側と干渉せず除いた側を進めるとき比較欠損が $1/2$ なら新しい全欠損を評価してください。

<!-- solution-start -->
**詳細解答**

全欠損は $12-8=4$。残した側の欠損は $5-4=1$。除いた読み出しの容量は7、条件付き増分は $8-4=4$ なので[条件付き欠損](#def-atx13-conditional-deficit)は3。進めた側について[欠損上界の伝播](#lem-atx13-deficit-propagation)を残した読み出しを付着したcontextで適用すると高々 $3+1/2$。従って全欠損は $1+3+1/2=4.5$ 以下です。古い二入力が相関していても、残した読み出しを最初に付着し、新因子をその後で独立に付けるので比較欠損は変わりません。
<!-- solution-end -->

<a id="ex-atx13-c01"></a>

### ATX13-C01

- Level: C

**問題**

階数2の環 $\mathbb Z[t]/(t^2-2)$ で、座標上界2と3の二葉を第一gateで掛け、その出力を座標上界1の第三葉と第二gateで掛けます。全gateで $L_g=3$、経路係数下界 $\sigma=1/6$、床0、目標温度2、$\omega(I)=1/2$ とします。構文サイズと総費用上界を計算し、最終shadowから他の有限商での温度2のtapを復元するために十分な整数法を与えてください。

<!-- solution-start -->
**詳細解答**

積 $(a+bt)(c+dt)$ の座標は $ac+2bd,ad+bc$。構造定数の絶対値和は3と2なので環定数は $C=\ln3$ で十分です。第一gateの構文サイズは

$$
G_1=\ln2+\ln3+\ln3+6=\ln18+6.
$$

第三葉の上界は1なのでサイズ0。第二gateのサイズは

$$
G_2=G_1+0+\ln3+6=\ln54+12.
$$

[同時構成と誤差](#lem-atx13-shadow-construction)により切断温度は $H=2/(1/6)=12$、総費用上界は

$$
4\cdot\tfrac12\cdot2\cdot12\,(3e^{-3}+3e^{-3})
=288e^{-3}.
$$

全出力座標は $[-54e^{12},54e^{12}]$ 内です。整数 $m>108e^{12}$ を選べば、同区間内の二整数が同じ剰余を持つとき差は $m$ の倍数で絶対値が $m$ 未満、従って零です。$\mathcal O/m\mathcal O$ の還元はshadowの値域で単射です。温度2の出力tapをshadowの合同を用いて還元shadowのtapに交換し、座標ごとの逆写像をその地点で計算します。得た整数shadowから任意の他の有限商への還元を同じ地点で計算し、その商での合同を使って出力tapへ戻せます。
<!-- solution-end -->

