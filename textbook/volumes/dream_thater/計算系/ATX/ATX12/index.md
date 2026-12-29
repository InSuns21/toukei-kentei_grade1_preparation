# ATX12 sector指定の回路

異なるsectorの二つの値から積を作ると、その積は両方の変数に依存します。次の乗法に中間sectorの値として渡したいとき、単にportを狭めるだけでは値の型の条件を満たせません。そこで前講の消失誤差の計算と角度接合を使い、新しい変数を導入して指定sectorでの読み出しを保ちます。さらに、その新しい変数の選び方に依存しない回路と増分を構成します。

一次資料：[同時アデール比較 E1–E4](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4110-L4729)。本講では [極限供給](../ATX11/index.md#def-atx11-limit-reading-supply) の規約で計算します。縦方向 $e$、回路のsector、比較する温度・地点は添字によらない実数データとし、群は有限可換群の列でも構いません。sectorは開半円内の正幅の閉区間です。回路と証明で使うリストの長さは固定有限です。

## 1. 指定した高さまで区別できない値

[context内の値の型](../ATX5/index.md#def-atx5-type)によれば、型 $I$ の値は、指定sectorが $I$ に含まれる変数だけで決まる割当ての関数です。[読み出しと付着](../ATX7/index.md#def-atx7-probe-attachment)でこの値を読む操作を、後で導入する回路出力の読み出しと区別して通常の読み出しといいます。固定温度で読み出せる値に対象を限ると、差がどこまで読み出せるかで値を比較できます。$h$ は実数温度、$T_h$ は地点 $he$ のtapの略記です。一般の地点ベクトル $p$ に対する $T_p$ と区別します。「tap済み」とは[極限供給](../ATX11/index.md#def-atx11-limit-reading-supply)が成立することであり、因子が実在する明示tapに限りません。

<a id="def-atx12-tempered-congruence"></a>

<!-- formal-statement-start -->
> **定義（固定床を持つ値と温度合同）**
>
> 値 $x$ がある固定実数 $a$ で $T_a(x)$ を供給されるとき、固定床を持つという。同じ群・型の固定床を持つ値 $x,y$ に対し、$T_h(x-y)$ が供給されることを $x\equiv_h y$ と書く。全実数 $h$ でこれが成り立つとき両者は一致するといい、0と一致する値を透明という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-tempered-congruence -->
**定義の確認**。任意の定数値 $c$ はどの地点でも定数のtapを局所的に供給できるので固定床を持ちます。$c-0=c$ も全実数温度で供給されるため透明です。値 $x$ が温度2でtap済みなら $x\equiv_1 0$ です。温度2のtapが温度1のtapを供給することは[マスクの順序](../ATX10/index.md#prop-atx10-probe-mask-calculus)で確認できます。
<!-- definition-example-end -->

ここでの一致は群の元としての等号ではありません。例えば異なる定数も一致します。$F\le T_h$ なら $x\equiv_h y$ から $F(x-y)$ が供給され、[極限での加算とcut](../ATX11/index.md#prop-atx11-limit-probe-calculus)を $x=y+(x-y)$ と $y=x-(x-y)$ に使えば、$F(x)$ と $F(y)$ は全拡張で互いを供給し増分も同じになります。

型が異なる値を比較するには、両型を含むsector $I$ を取り、そのうち一部分 $J$ だけで高温のtapを要求します。[角度マスク](../ATX10/index.md#def-atx10-probe-angular-mask)の記法 $T[m]$ は区間ごとに温度関数 $m$ を指定したtapの接合を表し、分割の端点は角度質量0なので無視します。

<a id="def-atx12-sector-congruence"></a>

<!-- formal-statement-start -->
> **定義（sector上の合同と透明性）**
>
> 固定床を持つ同じ群の値 $x,y$ の型を含むsector $I$ と部分sector $J$ を取る。温度マスク $m_{J,h,a}$ を $J$ 上で $h$、補集合の内部で $a$ とする。ある固定実数 $a$ に対して $T[m_{J,h,a}](x-y)$ が供給されるとき $x\equiv_{h,J} y$ と書く。全実数 $h$ で成立することを $J$ 上の一致といい、0との一致を $J$ 上の透明性という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-congruence -->
**定義の確認**。型 $K$ の値 $x$ が床 $a$ でtap済みであり、$K$ と $J$ の内部が交わらないとします。

マスクを $K$ に制限すると温度は端点を除き $a$ です。[sector制限](../ATX10/index.md#def-atx10-probe-sector-restriction)はこの値への付着を変えません。

従ってどんな固定 $h$ でもマスクが供給され、$x$ は $J$ 上で透明です。
<!-- definition-example-end -->

<a id="prop-atx12-sector-congruence-rules"></a>

<!-- formal-statement-start -->
> **命題（sector合同の計算則）**
>
> 固定床を持つ値の $J$ 上の温度合同は、共通の周囲sectorの選択によらず同値関係となり、和・準同型・拡張で保たれる。部分sectorへの制限でも保たれる。型が $J$ の値では通常の温度合同と一致する。
<!-- formal-statement-end -->

### 証明の見取り図

共通の低い床に揃えれば、全ての合同を同じマスクの読み出しとして加算できます。

<!-- proof-start -->
### 証明

$x,y$ の共通床を $b$ とすると $T_b(x-y)$ が供給されます。

合同を示すマスクと $T_b$ の結合は、$J$ で $\max(h,b)$、それ以外で $\max(a,b)$ です。[マスクの格子演算](../ATX10/index.md#prop-atx10-probe-mask-calculus)により、これは $m_{J,h,b}$ を支配します。従って任意の共通床を使えます。

型を含む周囲sectorを拡大しても、読み出しの付着は値の型を含む元sectorへの制限と同じです（[sector制限](../ATX10/index.md#def-atx10-probe-sector-restriction)）。新しい部分の温度は影響しません。

反射性は定数0のtap、対称性は符号反転、推移性は $x-z=(x-y)+(y-z)$ を共通マスクで供給することから得られます。[極限での加算則](../ATX11/index.md#prop-atx11-limit-probe-calculus)を $(x+x')-(y+y')=(x-y)+(x'-y')$ に使えば和の保存です。[マスクと準同型](../ATX10/index.md#prop-atx10-probe-mask-homomorphisms)を差に適用すれば準同型の保存、供給の定義から拡張での保存が得られます。共通床を $h$ 以下に下げれば、部分sectorでのマスクは元のマスク以下です。型が $J$ なら制限後のマスクは $T_h$ なので通常の合同と一致します。
<!-- proof-end -->

## 2. 指定sectorを持つ値を作る

例えば左・中央・右の三つの区間を含む型の値から、中央の区間でだけ元の値と一致する新しい値を作ります。角度接合で残りのtapを高温にした証人が使えます。

<a id="def-atx12-sector-fragment"></a>

<!-- formal-statement-start -->
> **定義（sector断片（fragment））**
>
> 固定床を持つ型 $I$ の値 $x$ と部分sector $J$ に対し、型 $J$ の固定床を持つ値 $y$ が $J$ 上で $x$ と一致するとき、$y$ を $x$ の $J$ 上の断片とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-fragment -->
**定義の確認**。型 $I$ の定数 $x=c$ に対し、同じ定数を型 $J$ の値 $y=c$ として取ります。差は0で、両者は固定床を持ち、全温度のマスクが差に供給されます。従って断片です。一般の値で断片が元のcontextに存在するとは限りません。
<!-- definition-example-end -->

<a id="def-atx12-bounded-sector-probe"></a>

<!-- formal-statement-start -->
> **定義（固定温度で有界なプローブ）**
>
> ある固定実数 $a,b$ に対し $T_a\le F\le T_b$ が極限順序で成立するプローブ $F$ を固定温度で有界という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-bounded-sector-probe -->
**定義の確認**。固定sectorの二片で温度2と4を指定したマスクは $T_2$ 以上 $T_4$ 以下です。[マスクの順序](../ATX10/index.md#prop-atx10-probe-mask-calculus)で二片それぞれの比較を確認できるので有界です。群サイズが変わってもこの比較は各添字で成立します。
<!-- definition-example-end -->

<a id="lem-atx12-sector-fragment-construction"></a>

<!-- formal-statement-start -->
> **補題（sector断片の構成と読み出し）**
>
> 型 $I$ の固定床を持つ値 $x$ と部分sector $J$ に対して以下が成立する。
>
> 1. 供給された通常の読み出しの付着によって $J$ 上の断片が得られる。
> 2. 固定実地点 $p$ のtapが $x$ に供給されれば任意の断片にも供給される。
> 3. $x$ が固定実地点 $a$ でtap済みで、$F$ が $J$ 上の有界プローブとする。$F$ と補集合上の $T_a$ の接合を $\widetilde F$ とすると、断片 $y$ を含む拡張で $\widetilde F(x)$ と $F(y)$ は互いを供給し、増分も等しい。
<!-- formal-statement-end -->

### 証明の見取り図

各片に床tapを付け、残りの値だけの温度を添字とともに無限に上げます。残りの値は透明になり、他の片の証人は型の違いから透明になります。

<!-- proof-start -->
### 証明

**構成。** $x$ の固定scalar床 $c$ を取り、$J$ が一片となる有限分割 $\mathcal P$ を選びます。

全片で $T_c$ を指定し、残りのtapの温度を $b_i=c+i$ として[角度接合の直積分解](../ATX10/index.md#thm-atx10-probe-angular-product)を適用します。各添字でこの接合は $T_c$ の代表です。

極限で $T_c(x)$ が供給されているので、この代表を付着する費用は0です。

得られる証人 $y_K$ は型 $K$ で床 $c$ のtapを持ち、残りの値

$$
z=x-\sum_{K\in\mathcal P}y_K
$$

は温度 $b_i$ のtapを持ちます。任意の固定 $h$ に対し十分大きい $i$ で $b_i\ge h$ なので $T_h(z)$ が供給され、$z$ は透明です。

$$
x-y_J=z+\sum_{K\ne J}y_K.
$$

各 $K\ne J$ は $J$ と内部が交わらず、$y_K$ は [sector上の透明性](#def-atx12-sector-congruence) の定義例と同じ理由で $J$ 上透明です。[sector合同の計算則](#prop-atx12-sector-congruence-rules)で有限個の和も透明です。従って $y_J$ は断片です。証人の変数は元の割当てに自由な変数を加えたもので、一様割当てでは $y_J$ は一様で $x$ から独立です。一致は値の同一性ではなく、新たなtapを持つ拡張内の供給の関係です。

**地点tapの移行。** $x$ の固定地点 $p$ の温度 $n'\cdot p$ は固定閉sector上で有界です。$J$ 上でこの温度、補集合上で共通の低い床を指定したマスクは $x$ に供給されます。$x-y$ も $J$ 上で一致するので、十分高い固定温度の合同マスクと床tapの結合からこのマスクを供給できます。差し引けば $y=x-(x-y)$ にもマスクが供給され、型 $J$ への制限で $T_p(y)$ が得られます。

**読み出し。** $F\le T_h$ となる固定 $h$ を取ります。前段から $x,y$ ともに地点 $a$ でtap済みです。

$x-y$ の地点 $a$ のtapと $J$ 上温度 $h$ の合同マスクの結合は、$J$ では $F$ 以上、補集合では $T_a$ 以上です。[角度接合と順序判定](../ATX10/index.md#thm-atx10-probe-angular-product)より $\widetilde F(x-y)$ が供給されます。

加算則で $\widetilde F(x),\widetilde F(y)$ は相互に供給されます。後者は型 $J$ への制限で $F(y)$ と同じ付着（同値代表なら同じ増分）です。

[極限でのリスト比較](../ATX11/index.md#prop-atx11-limit-probe-calculus)より両増分は等しいです。
<!-- proof-end -->

二つの断片 $y,y'$ は共通の拡張で $J$ 上で一致します。これは $y-x$ と $x-y'$ の和が $J$ 上透明だからです。両者の型は $J$ なので通常の一致となります。元の値が温度 $h$ で合同なら断片も同じ高さで合同です。また和や準同型で写した断片も対応する元の値の断片になります。

## 3. 乗法から中間sectorへの温度伝播

二つの入力を同じ地点でtapできれば、その地点で任意の有限アルファベット上の積を局所計算できます。ただし、次の演算へ渡すには出力の型が必要です。そこで生の積を作った後に断片を取ります。ここで双加法写像とは、一方の入力を固定するごとに他方の入力から出力群への加法準同型となる写像です。[正規化方向](../ATX10/index.md#def-atx10-probe-angular-mass) $n'=n/(n\cdot e)$ は $n'\cdot e=1$ の直線上の点です（プライムは微分ではありません）。この直線に座標 $u$ を取り、sectorをその座標の閉区間で表します。例えば $e=(0,1)$ なら $n'=(u,1)$、地点 $p=(s,t)$ の温度は $n'\cdot p=su+t$ です。

<a id="def-atx12-sector-multiplication-gate"></a>

<!-- formal-statement-start -->
> **定義（sector指定乗法gate）**
>
> 有限可換群の双加法写像 $X_1\times X_2\to X$ を $(x_1,x_2)\mapsto x_1x_2$ と書く。正規化方向の直線上で二つの入力sector $I_1,I_2$ の間に、出力sector $J$ が厳密に離れて存在するものとする。固定床を持つ各入力に対し、生の積 $x_1x_2$ の $J$ 上の断片を出力とする演算をgateという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-multiplication-gate -->
**定義の確認**。$\mathbb Z/5\mathbb Z$ 上の乗法について、片方を固定した写像が加法を保つことを両方で確かめます。

$$
(x+x')y=xy+x'y,\qquad x(y+y')=xy+xy'.
$$

これが双加法性です。直線座標で $I_1=[0,1],J=[2,3],I_2=[4,5]$ は厳密分離を満たします。入力が床2と床3でtap済みなら床2で両方を計算でき、生の積も床2を持ちます。[断片構成](#lem-atx12-sector-fragment-construction)で型 $J$ の出力を得られるのでgateの条件を満たします。
<!-- definition-example-end -->

入力の片方の温度だけを上げると、出力にはその一部が伝わります。その比率は正規化方向の直線上での内分比から決まります。

<a id="def-atx12-gate-equilibrium-shares"></a>

<!-- formal-statement-start -->
> **定義（gateの均衡と分担率）**
>
> gateの正規化方向 $n'\in J$ と $n'_1\in I_1,n'_2\in I_2$ に対し
     
$$
n'=\lambda_1n'_1+\lambda_2n'_2,\qquad
\lambda_1+\lambda_2=1
$$

> かつ $\lambda_1,\lambda_2\ge0$ となる組を均衡とし、$\lambda_i$ を入力 $i$ の分担率とする。各sectorは正規化方向の直線上の区間として扱う。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-gate-equilibrium-shares -->
**定義の確認**。直線座標 $u_1,u,u_2$ はそれぞれ $n'_1,n',n'_2$ の座標です。分担率の和が1なので、方向ベクトルの等式は直線座標の等式 $u=\lambda_1u_1+\lambda_2u_2$ と同値です。$\lambda_1=1-\lambda_2$ を代入して

$$
u-u_1=\lambda_2(u_2-u_1).
$$

厳密分離によって $u_1<u<u_2$ となる向きを取れば分母は正で、

$$
\lambda_2=\frac{u-u_1}{u_2-u_1},\qquad
\lambda_1=\frac{u_2-u}{u_2-u_1}.
$$

前の例の三sectorで $u_1=1,u=2,u_2=5$ を選ぶと、$\lambda_1=3/4,\lambda_2=1/4$ です。いずれも正で和1、$2=(3/4)\cdot1+(1/4)\cdot5$ であり、各座標は指定区間に属します。従って均衡の全条件を満たします。
<!-- definition-example-end -->

<a id="lem-atx12-gate-temperature-propagation"></a>

<!-- formal-statement-start -->
> **補題（gateの温度伝播）**
>
> gateの入力がそれぞれ固定温度 $h_1,h_2$ でtap済みなら、任意の出力断片は次の固定温度でtap済みである。
     
$$
h=\min_{\text{均衡}}(\lambda_1h_1+\lambda_2h_2).
$$

> 一方の入力が透明なら、生の積は出力sector $J$ 上で透明である。
<!-- formal-statement-end -->

### 証明の見取り図

入力温度を下回る一つのアフィン温度を選び、その温度をもつ地点で積を計算します。厳密分離により各分担率の最小値が正です。

<!-- proof-start -->
### 証明

双加法写像の二つの引数とそのsector・群・温度を対応させて番号を付け直し、必要なら直線座標の向きも逆転します。これにより低温の入力を1、もう一方を2として $h_1\le h_2$ かつ $I_1<J<I_2$ とします。閉区間の右端を $r_1,r_2$ とします。均衡の集合はコンパクトで、上の内分比は分母が0にならない連続関数です。両分子も正の間隔を持つため各分担率の最小値は正です。従って表示した最小値は存在します。

直線座標 $u$ について

$$
f(u)=h_1+\frac{u-r_1}{r_2-r_1}(h_2-h_1)
$$

とします。傾きは非負なので $I_i$ 上で $f(u)\le f(r_i)=h_i$ です。$J$ 上の各 $u$ では $f(u)$ は $r_1,r_2$ を使った均衡の温度平均ですから $f(u)\ge h$ です。

[正規化方向とマスク](../ATX10/index.md#def-atx10-probe-angular-mask)では、直線上のアフィン関数はある地点 $p$ の温度 $n'\cdot p$ です。従って両入力で地点 $p$ のtapが供給されます。両tapを付着して[地点での局所計算](../ATX7/index.md#ref-atx7-local-tap-supply)を行い、[極限cut](../ATX11/index.md#prop-atx11-limit-probe-calculus)で付着を除けば、そこで生の積をtapできます。[断片の地点tap移行](#lem-atx12-sector-fragment-construction)により出力も地点 $p$ でtap済みです。$J$ 全体でその温度は $h$ 以上なので $T_h$ が供給されます。

一方の入力の温度を $a+b$、他方を固定温度 $a$ とすると、温度平均は $a+\lambda b$ です。$b\ge0$ ならその最小値は $a+\lambda_{\min}b$ です。

透明な入力では $b$ をいくらでも大きくでき、$\lambda_{\min}>0$ なので出力の任意の固定温度を達成できます。

さらに生の積は地点 $p$ のtapを持ち、その温度は $J$ 上で目標温度以上です。周囲sectorの残りでは固定の低い床を選べるので、生の積に目標温度の合同マスクが供給されます。よって $J$ 上で透明です。
<!-- proof-end -->

例えば $I_1=[0,1],J=[2,3],I_2=[4,5]$ で第二入力の分担率の最小値を求めます。[均衡の定義](#def-atx12-gate-equilibrium-shares)から、$u_1,u_2$ を固定すると $\lambda_2$ は $u$ とともに増加し、$u,u_1$ を固定すると正の分子に対し分母が増えるので $u_2$ とともに減少します。また $u,u_2$ を固定すると

$$
\lambda_2=1-\frac{u_2-u}{u_2-u_1}
$$

であり、$u_1$ が増えると正の分母が小さくなるため減少します。従って $u=2,u_1=1,u_2=5$ のとき最小値は $(2-1)/(5-1)=1/4$ です。床3から第二入力だけ8上げれば出力は少なくとも温度5を得ます。

## 4. 回路の出力を証人の選択から独立させる

一回のgateの出力を次のgateに渡すためには、異なる断片を選んでも同じ読み出しが得られる必要があります。まず回路の式とその実際の値を区別します。

<a id="def-atx12-sector-terms-circuits"></a>

<!-- formal-statement-start -->
> **定義（sector付き項と回路）**
>
> 項は群とsectorを持つ。葉は固定床を持つ値とし、同一sectorの項の組に積群からの準同型を適用する操作、sectorの拡大、指定された型のgateを適用する操作で項を作る。これらの操作の固定有限個の非循環な計算を回路とし、中間結果の再利用と複数出力を許す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-terms-circuits -->
**定義の確認**。前節の三sectorを使い、型 $I_1,I_2$ の二値から型 $J$ のgate出力 $u$ を作ります。型 $J$ の別の値 $z$ と $u$ を足す写像は同一sectorの積群からの準同型なので、$u+z$ は項です。$u$ を二つの加算に再利用しても有限で非循環なので回路です。
<!-- definition-example-end -->

<a id="def-atx12-sector-term-realization"></a>

<!-- formal-statement-start -->
> **定義（項の実現と評価）**
>
> 項の実現とは、拡張内で全ての節点に指定型の固定床を持つ実際の値を割り当て、葉を保持し、準同型・型拡大では指定操作を行い、gateでは生の積の断片を取ることをいう。供給された通常の付着の有限列によって実現を得ることを評価という。標準評価では葉の共通固定床 $a$ を選び、各gateをその床での断片構成によって実現する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-term-realization -->
**定義の確認**。前節の $\mathbb Z/5\mathbb Z$ のgateで両入力の床を2とします。生の積を床2で計算し、[断片構成](#lem-atx12-sector-fragment-construction)により $J$ の証人を付着します。この証人は指定群・型・床を持ち、生の積と $J$ 上一致するので実現です。付着は床tapと同値で供給済みのため評価でもあります。
<!-- definition-example-end -->

<a id="prop-atx12-sector-realization-independence"></a>

<!-- formal-statement-start -->
> **命題（回路評価の存在と実現の一致）**
>
> 任意の固定有限回路は標準評価を持つ。同じ葉を用いる二つの実現が共通の拡張に存在するとき、対応する全節点の値は一致する。より一般に対応する葉が一致すれば出力も一致する。
<!-- formal-statement-end -->

### 証明の見取り図

標準評価では共通床を維持します。実現の一致は双加法性で積の差を二項に分け、透明な入力からの温度伝播を使います。

<!-- proof-start -->
### 証明

葉は有限個なので共通床 $a$ を選べます。準同型と型拡大は床tapを保ちます。gateでは両入力の床 $a$ で積を計算し、[断片構成](#lem-atx12-sector-fragment-construction)で出力を床 $a$ に保ちます。各付着は既に供給されている床tapの代表なので[極限での供給](../ATX11/index.md#prop-atx11-limit-probe-calculus)から増分0です。非循環な有限順序で全節点を処理できます。

gate $g$ の周囲sectorを $B_g$、群を $X_g$、残りのtap温度を $b_g$ とすると、各片は基準値0の床tapです。[角度接合による格子の直積分解](../ATX10/index.md#thm-atx10-probe-angular-product)により評価の全錐値増加は

$$
\sum_g (\ln|X_g|)\omega(B_g)b_g
$$

の類に等しいです。各積は添字ごとに評価します。この和は全基準値なので、差引後の評価増分は0です。任意の実現にはこの費用の保証はありません。

実現の一致を節点の順に示します。葉は仮定で一致し、準同型は差に作用するので[sector合同の計算則](#prop-atx12-sector-congruence-rules)から一致を保ちます。型拡大でも元の値へのtapの付着は同じです。gateでは入力がそれぞれ一致すると仮定し、生の積の差を双加法性で展開します。

$$
x_1x_2-x'_1x'_2
=(x_1-x'_1)x_2+x'_1(x_2-x'_2).
$$

各項で一方が透明なので[温度伝播](#lem-atx12-gate-temperature-propagation)より $J$ 上透明です。和も透明で、生の積は $J$ 上で一致します。各出力はそれぞれの積の断片なので推移性から $J$ 上で一致します。両出力の型は $J$ であり、通常の一致です。この帰納法で全節点について得られます。
<!-- proof-end -->

<a id="def-atx12-sector-term-reading"></a>

<!-- formal-statement-start -->
> **定義（有界項読み出しの供給）**
>
> 項 $u$ と同じ群・sectorの有界プローブ $F$ の読み出し $F(u)$ は、任意の拡張における任意の実現 $x$ で通常の読み出し $F(x)$ が供給されるとき、供給されるとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-term-reading -->
**定義の確認**。全葉が床 $a$ でtap済みの項について、標準評価の全節点が床 $a$ でtap済みです。任意の実現は標準評価の出力と共通拡張で一致し、$T_a$ は有界です。任意の実現のある拡張で標準評価を新しい変数で繰り返せば、実現の一致と加算則でその実現の床tapが供給されます。繰り返した評価は供給済みの付着だけなので、元から存在した実現の床tapについてcutで除けます。従って $T_a(u)$ は供給の定義を満たします。
<!-- definition-example-end -->

<a id="lem-atx12-sector-term-evaluation-rule"></a>

<!-- formal-statement-start -->
> **補題（項読み出しの評価則）**
>
> 有界項読み出しの供給を証明するには、元のcontextに存在する一つの実現、または一つの評価で得た実現での供給を証明すれば十分である。
<!-- formal-statement-end -->

### 証明の見取り図

任意の実現と選んだ実現を同じ拡張に置き、読み出しの同値性を使った後、評価の付着を取り除きます。

<!-- proof-start -->
### 証明

$F\le T_h$ を満たす固定 $h$ を選びます。同じ拡張内の二実現 $x,y$ は[実現の一致](#prop-atx12-sector-realization-independence)から $x\equiv_h y$ です。従って $F(x-y)$ が供給され、加算で $F(x)$ と $F(y)$ は相互に供給されます。選んだ実現が元のcontextに存在するなら任意の拡張で直ちに比較できます。

選んだ実現が評価で得られる場合は、任意の実現 $y$ がある拡張から始め、元の評価を新しい変数名で繰り返します。各付着は供給の持続性で無償です。その拡張では選んだ実現 $x$ の読み出しが供給され、比較により $F(y)$ も供給されます。$y$ は評価の繰り返しの前から存在した値なので、[極限cut](../ATX11/index.md#prop-atx11-limit-probe-calculus)で全ての追加付着を除けます。任意の実現に対して成立するので項読み出しが供給されます。
<!-- proof-end -->

## 5. 項の代数と有限精度

出力が一致するという結果を使えば、項を一致でまとめて計算できます。さらに入力の合同の高さから出力の合同の高さを見積もれます。

<a id="def-atx12-sector-term-group"></a>

<!-- formal-statement-start -->
> **定義（項の合同と項群）**
>
> 同じ群・sectorの項 $u,v$ について $T_h(u-v)$ が供給されるとき $u\equiv_h v$ と書く。全実数 $h$ で成立するとき一致とする。固定context・群・sectorの項を一致で同一視し、項の加法から誘導される加法を持つ集合を項群とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-term-group -->
**定義の確認**。同じ群・sectorの葉 $x$ に対し $x+0$ と $x$ は共同評価で差が0です。[評価則](#lem-atx12-sector-term-evaluation-rule)から全温度で合同なので同じ類です。$x+(-x)$ も差0の類です。加法が代表に依存しないことは[実現の一致](#prop-atx12-sector-realization-independence)で確認でき、共同評価上の群演算が結合則を満たします。
<!-- definition-example-end -->

固定有限回路の全項を共同評価すれば、実際の群の加法を使って合同の同値関係、加法の良定義性、可換群の公理を確認できます。

[sector指定乗法gate](#def-atx12-sector-multiplication-gate) により、生の積は双加法写像です。共同評価で入力を固定し、次の二つの等式を使います。

$$
(x+x')y=xy+x'y,\qquad x(y+y')=xy+xy'.
$$

各辺を同じ出力sectorに制限します。断片の和は和の断片であり、同じ値の断片は一致するため、項のgateも双加法的です。

群の準同型が各演算を交換するなら実現の各値を写したものは像回路の実現です。特に可換環 $R$ の加法群を用い、gateの双加法写像を環の乗法とする場合、各 $r\in R$ によるスカラー倍は加法準同型なので項に作用します。共同評価における環の等式から項群は $R$-加群となり、乗法gateは $R$-双線形です。一般の双加法写像については $R$-双線形性を別に仮定する必要があります。剰余環への写像は加法・スカラー倍・積を保ちます。回路内の他の準同型も剰余写像と可換であれば、実現の各値を写すことで像回路の実現が得られます。ただし積を展開するときは括弧と中間sectorを固定します。異なる括弧では別の断片を取るため、通常の環の結合則だけから同一視はできません。

<a id="def-atx12-sector-circuit-path-factor"></a>

<!-- formal-statement-start -->
> **定義（回路経路の温度係数）**
>
> 入力から出力までの有向経路に対し、通過する各gateでその経路が入る入力の分担率の最小値を掛けた値を経路係数とする。gateを通らない経路の係数は1とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-circuit-path-factor -->
**定義の確認**。[gateの温度伝播](#lem-atx12-gate-temperature-propagation)で得た正の最小分担率を用います。ある経路が分担率の最小値 $1/4$ の入力と $1/3$ の入力を順に通るなら係数は $(1/4)(1/3)=1/12$。gateなしの加算のみの経路なら1です。厳密分離による各最小値の正値性から、固定有限回路の経路係数の最小値も正です。
<!-- definition-example-end -->

<a id="prop-atx12-sector-circuit-precision"></a>

<!-- formal-statement-start -->
> **命題（回路の有限温度精度伝播）**
>
> 同じ固定有限回路の二組の葉が共通床 $a$ を持ち、対応する葉が温度 $a+b$ で合同とする（$b\ge0$）。全経路係数の正の下界を $\sigma$ とすれば、対応する出力は温度 $a+\sigma b$ で合同である。
<!-- formal-statement-end -->

### 証明の見取り図

一つの入力の差を伝播させ、二つの入力を変えるときは二つの差のうち低い温度を取ります。経路に沿う分担率は積になります。

<!-- proof-start -->
### 証明

共同評価を取ります。gateの第一入力を変えるとき、生の積の差は $(x_1-x'_1)x_2$ です。差が温度 $a+b_1$、第二入力が床 $a$ を持てば[温度伝播](#lem-atx12-gate-temperature-propagation)から出力の差は少なくとも温度 $a+\lambda_{1,\min}b_1$ です。これは差の生の積の断片が出力差と一致することによります。第二入力も変えるときは $x'_1(x_2-x'_2)$ を加え、同じ理由で温度 $a+\lambda_{2,\min}b_2$ の合同が得られます。両項を低い方の温度でtapできるので和の超過温度は少なくとも

$$
\min(\lambda_{1,\min}b_1,\lambda_{2,\min}b_2)
$$

です。準同型と型拡大は超過温度の最小値を保ちます。各節点への経路係数の最小値を $\sigma_v$ とすると、葉では1、gateでは二つの $\lambda_{i,\min}\sigma_{v_i}$ の最小値、準同型では入力の $\sigma_v$ の最小値を取ります。節点順の帰納法で超過温度 $\sigma_v b$ が保証されます。出力では $\sigma_v\ge\sigma$ なので主張の合同が成立します。[評価則](#lem-atx12-sector-term-evaluation-rule)により共同評価から項の合同へ移せます。
<!-- proof-end -->

例えば二段の経路で最小係数が $1/12$ なら、床2から出力の超過温度3を保証するには入力の超過温度36で十分です。これは必要条件ではなく、全ての実現に共通する十分な精度です。

## 6. 回路の読み出し費用を定める

供給されていない読み出しを付着するときも、回路を評価してから実際の値を読み出す方法で増分を計算できます。評価の方法が違っても同じ費用になることが必要です。$\Pi(\mathcal C)$ は[contextの錐値](../ATX6/index.md#def-atx6-cone)の添字ごとの類です。[通常の結合増分](../ATX8/index.md#def-atx8-probe-reading-list)は各付着で生じる増分をその時点のcontextで計算して足した値です。

<a id="def-atx12-sector-term-joint-increment"></a>

<!-- formal-statement-start -->
> **定義（項読み出しの結合増分）**
>
> context $\mathcal C$ の固定有限リスト $\mathcal L$ を有界項読み出しと通常の読み出しからなるものとする。共同評価で得たcontextを $\widehat{\mathcal C}$ とし、実現値への通常の読み出しリストを $\widehat{\mathcal L}$ とする。結合増分を
     
$$
c_{\mathcal C}(\mathcal L)
=c_{\widehat{\mathcal C}}(\widehat{\mathcal L})
$$

> と置く。読み出し付きの値を $\Pi(\mathcal C)+c_{\mathcal C}(\mathcal L)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx12-sector-term-joint-increment -->
**定義の確認**。葉の共通床 $a$ でgateを評価し、出力 $u$ の床tap $T_a(u)$ をリストに一つ置きます。評価の全増分は0で、出力は床 $a$ を持つため最後の読み出しも増分0です。従って結合増分は0、読み出し付きの値は元の錐値です。
<!-- definition-example-end -->

<a id="prop-atx12-sector-term-attachment-rule"></a>

<!-- formal-statement-start -->
> **命題（項読み出しの付着則）**
>
> 結合増分は非負で、評価・付着順序・実現の選択に依存しない。供給済みのリストの増分は0である。任意の順で必要な項を評価し、既存の実現も使用できる。途中で供給済みの通常の読み出しを挿入しても全増分の和は変わらず、付着後はリストが供給される。
<!-- formal-statement-end -->

### 証明の見取り図

二つの手続を連結し、順序を逆にします。一方がリストを供給した後ではもう一方の全付着が無償になります。

<!-- proof-start -->
### 証明

手続 $P$ の各通常の付着では非負増分が生じます。評価の付着は供給済みで0です。各項の実現への読み出しを付着するとその読み出しが出現し、[評価則](#lem-atx12-sector-term-evaluation-rule)により項読み出しとして供給されます。通常の読み出しも出現によって供給されます。初めからリストが供給済みなら全付着が無償です。

別の手続 $Q$ と比較します。両者の新変数名を分離し、同じ関数・同じ付着を保持して $P$ の後に $Q$ を行います。$Q$ の評価で必要な供給は拡張で持続します。さらに $P$ によって全リストが供給済みなので、$Q$ の実現値への読み出しも全て無償です。従って $c(PQ)=c(P)$。逆に $c(QP)=c(Q)$ です。

どちらの連結手続でも元の変数に同じ二組の新変数・因子を加え、差し引く基準値の総和は同じです。[通常の結合増分の順序独立性](../ATX8/index.md#def-atx8-probe-reading-list)により $c(PQ)=c(QP)$。従って

$$
c(P)=c(PQ)=c(QP)=c(Q).
$$

特に $Q$ を標準共同評価後の読み出しとすれば定義の右辺に等しいです。途中の供給済み通常付着は増分0であり、同じ比較が成立します。
<!-- proof-end -->

この付着則は[極限cut](../ATX11/index.md#prop-atx11-limit-probe-calculus)を項読み出しへ拡張します。供給済み項リストを付着した後で元の項の読み出しが供給されるとします。任意の拡張で元の項を既に実現しておき、付着手続を新変数で再現します。元の実現値への読み出しは供給されるので、通常のcutで全追加付着を除けます。従って元の項読み出しも供給されます。

一方のリストの付着が他方を供給するなら、両順序の結合増分を比較して後者の増分は前者以下です。相互供給なら共通リスト付着後の条件付き増分も等しく、[リスト置換上界](../ATX8/index.md#prop-atx8-probe-list-comparison)を共同評価後に適用できます。読み出しの引数を一致する項に替えても有界プローブなら増分は同じです。ただし、除去する付着の証人そのものに依存する新しい演算へこの置換を適用することはできません。

<a id="lem-atx12-sector-reading-perturbation"></a>

<!-- formal-statement-start -->
> **補題（項読み出し増分の摂動評価）**
>
> 元のcontextに新変数・因子を加える構成を考える。任意の拡張で同じ関数・同じ差引量を使い、その正味増分が共通の幅 $\delta\ge0$ の区間に入るとする。この構成の前後で、元のcontext上の読み出しリストの結合増分の差の絶対値は $\delta$ 以下である。
<!-- formal-statement-end -->

### 証明の見取り図

構成と読み出しの順を逆にしたとき、両方の合計が等しいことから差を二つの構成費用の差に変換します。

<!-- proof-start -->
### 証明

元の読み出し手続 $P$ と構成 $Q$ の新変数名を分けます。元のcontextでの読み出し増分を $c$、構成後の読み出し増分を $c'$、構成の正味増分を $q$、読み出し後の構成の正味増分を $q'$ とします。最終contextの因子も差し引く量も両順で同じなので

$$
q+c'=c+q'.
$$

従って $c'-c=q'-q$ です。$q,q'$ は幅 $\delta$ の同じ区間内にあるので $|c'-c|\le\delta$ となります。項の評価は[付着則](#prop-atx12-sector-term-attachment-rule)によりどちらの順でも同じ代表手続を使用できます。元のcontextの任意の拡張を始点としても議論は変わりません。
<!-- proof-end -->

応用として、同じ出力型 $J$ のgateの出力の和を読む場合、各出力は生の積の断片なので和も生の積の和の断片です。[断片の読み出し則](#lem-atx12-sector-fragment-construction)を使えば、出力への有界プローブと補集合上の床tapの接合を生の積の和に付着して同じ増分を計算できます。固定データの場合はマスクの接合を固定高温のtapで構成し、極限へ移す前に計算できます。次講では地点を動かす操作と、回路を通じた欠損の下界を扱います。

## 演習

<a id="ex-atx12-a01"></a>

### ATX12-A01

- Level: A

**問題**

型 $K$ の値が床1でtap済みで、$K$ と $J$ の内部が交わらないとします。この値が $J$ 上透明であることを確認してください。

<!-- solution-start -->
**詳細解答**

任意の実数 $h$ に対しマスクを $J$ で $h$、それ以外で1とします。値の型 $K$ への制限は端点を除き温度1であり、そのtapは供給済みです。[sector合同](#def-atx12-sector-congruence)の定義で0との差が全 $h$ で供給されるので透明です。
<!-- solution-end -->

<a id="ex-atx12-a02"></a>

### ATX12-A02

- Level: A

**問題**

$I_1=[0,1],J=[2,3],I_2=[4,5]$ で、第二入力の分担率の最小値を求めてください。

<!-- solution-start -->
**詳細解答**

[均衡](#def-atx12-gate-equilibrium-shares)から $\lambda_2=(u-u_1)/(u_2-u_1)$ です。$u_1,u_2$ を固定すれば $u$ とともに増加し、$u,u_1$ を固定すれば $u_2$ とともに減少します。$u,u_2$ を固定したときは

$$
\lambda_2=1-\frac{u_2-u}{u_2-u_1}
$$

なので、$u_1$ が増えると正の分母が減り、正の分数が増えるため $\lambda_2$ は減少します。従って最小になる座標は $u=2,u_1=1,u_2=5$ です。

$$
\lambda_{2,\min}=\frac{2-1}{5-1}=\frac14.
$$
<!-- solution-end -->

<a id="ex-atx12-a03"></a>

### ATX12-A03

- Level: A

**問題**

前問のgateで床2の第一入力と温度10の第二入力を使います。保証される出力温度と、それを実現するアフィン温度を求めてください。

<!-- solution-start -->
**詳細解答**

[温度伝播](#lem-atx12-gate-temperature-propagation)から $2+(1/4)(10-2)=4$。右端 $r_1=1,r_2=5$ を用いると $f(u)=2+2(u-1)=2u$ です。$I_1$ 上で2以下、$I_2$ 上で10以下、$J$ 上で4以上です。この地点で両入力と積をtapできるので断片も温度4以上です。
<!-- solution-end -->

<a id="ex-atx12-a04"></a>

### ATX12-A04

- Level: A

**問題**

ある回路で経路係数が $1/4,1/6,1/12$ であるとします。床1で入力合同温度が25なら出力の合同温度を保証してください。

<!-- solution-start -->
**詳細解答**

係数の最小は $1/12$ なので $\sigma=1/12$。入力の超過温度は $b=25-1=24$ です。[精度伝播](#prop-atx12-sector-circuit-precision)より出力は $1+(1/12)24=3$ で合同です。
<!-- solution-end -->

<a id="ex-atx12-b01"></a>

### ATX12-B01

- Level: B

**問題**

二つの実現の入力が対応ごとに一致するとき、同じgateの出力も一致することを生の積の差から示してください。

<!-- solution-start -->
**詳細解答**

双加法性から
    
$$
x_1x_2-x'_1x'_2
=(x_1-x'_1)x_2+x'_1(x_2-x'_2).
$$

各差は透明です。[温度伝播](#lem-atx12-gate-temperature-propagation)により両項は出力sector $J$ 上透明で、[合同の計算則](#prop-atx12-sector-congruence-rules)により和も透明です。出力は各積の断片なので両出力の差も $J$ 上透明、型が $J$ であるため通常の一致になります。
<!-- solution-end -->

<a id="ex-atx12-b02"></a>

### ATX12-B02

- Level: B

**問題**

厳密分離の仮定を外し、$I_1=[0,1],J=[1,2],I_2=[3,4]$ とします。第二入力の温度を無限に上げることで温度伝播の下界を任意に上げられるとは限らないことを示してください。

<!-- solution-start -->
**詳細解答**

$u_1=u=1,u_2=4$ では $\lambda_2=0$、$\lambda_1=1$ です。従って第一入力が固定温度 $a$、第二入力が $a+b$ なら均衡温度平均は $a$ です。

他の均衡でも $b\ge0$ のため $a$ 以上で、最小値は $a$ のままです。

[温度伝播](#lem-atx12-gate-temperature-propagation)の正の最小分担率を使う論証が壊れます。これはその下界による保証の失敗であり、全ての具体的な積で透明性が失敗するとまでは主張していません。
<!-- solution-end -->

<a id="ex-atx12-b03"></a>

### ATX12-B03

- Level: B

**問題**

構成の正味増分が全拡張で区間 $[2,2.3]$ に入るとします。構成前の読み出し増分が5、構成の増分が2.1、読み出し後の構成の増分が2.25なら、構成後の読み出し増分と一般的な誤差上界を求めてください。

<!-- solution-start -->
**詳細解答**

[摂動評価](#lem-atx12-sector-reading-perturbation)で $q+c'=c+q'$ に代入し、$c'=5+2.25-2.1=5.15$ です。差は0.15。任意の二つの構成費用の差は区間幅 $2.3-2=0.3$ 以下なので、一般的上界は0.3です。
<!-- solution-end -->

<a id="ex-atx12-c01"></a>

### ATX12-C01

- Level: C

**問題**

群の大きさが7で、周囲sectorの質量が $1/2$ のgateを一つ標準評価します。共通床は2、出力sectorの質量は $1/4$、残りのtap温度は $b_i=i+2$ とします。評価の基準値と正味増分を求め、出力が床2でtap済みであること、任意の別の実現に対する床tapの供給を示してください。さらに出力への温度3の読み出しが評価後に増分 $c$ を持つとき、元のcontextの項読み出し増分を求めてください。

<!-- solution-start -->
**詳細解答**

全分割片の床tapの基準値は0です。[角度接合による格子の直積分解](../ATX10/index.md#thm-atx10-probe-angular-product)より残りのtapが基準値を与え、各添字で

$$
s_i=\frac{i+2}{2}\ln7.
$$

評価の接合は元の床tapと同値なので正味増分の類は0です。自由portと基準値を別々に無限大としてから引くのではなく、添字ごとの差を取ります。周囲sectorの出力断片の証人は床2を持ち、$x-y_J$ は残りの高温tapと他の片の証人の和です。[断片構成](#lem-atx12-sector-fragment-construction)により $J$ 上透明なので断片条件を満たします。別の実現は[実現の一致](#prop-atx12-sector-realization-independence)からこの証人と一致し、[評価則](#lem-atx12-sector-term-evaluation-rule)で $T_2(u)$ は全実現に供給されます。

温度3のtapは固定温度で有界です。[結合増分の定義](#def-atx12-sector-term-joint-increment)と[付着則](#prop-atx12-sector-term-attachment-rule)により項読み出しの増分は $0+c=c$。任意の別の評価手続でも同じ値です。出力の質量だけでは実際の $c$ は決まらず、context内の読み出しに依存します。
<!-- solution-end -->

<a id="ex-atx12-c02"></a>

### ATX12-C02

- Level: C

**問題**

二つのgateの出力を同じ $J$ 上で加算します。二つの生の積を $p,q$、実現した断片を $y,z$ とします。$p,q$ は共通の固定地点 $a$ でtap済みとし、$J$ 上の有界プローブ $F$ を使うとき、$F(y+z)$ の増分を生の積の和の読み出しへ帰着してください。

<!-- solution-start -->
**詳細解答**

[断片の定義](#def-atx12-sector-fragment)により $p-y$ と $q-z$ は $J$ 上透明です。[合同の加算則](#prop-atx12-sector-congruence-rules)より
    
$$
(p+q)-(y+z)=(p-y)+(q-z)
$$

は $J$ 上透明です。$y+z$ は型 $J$ の固定床を持つ値なので $p+q$ の断片です。

また $p,q$ は同じ地点 $a$ でtap済みですから、[地点での局所計算](../ATX7/index.md#ref-atx7-local-tap-supply)と[極限cut](../ATX11/index.md#prop-atx11-limit-probe-calculus)でその和 $p+q$ もそこでtap済みです。$F$ を $J$ 上、補集合を $T_a$ とした接合を $\widetilde F$ とします。

[断片の読み出し則](#lem-atx12-sector-fragment-construction)より $F(y+z)$ と $\widetilde F(p+q)$ の増分は等しいです。

評価の増分は0であり、右辺の読み出しは元の値だけに依存するので[付着則](#prop-atx12-sector-term-attachment-rule)と通常のcutで共同評価の付着を除けます。元のcontextで生の積の和への接合を付着すれば求める項読み出し増分が得られます。
<!-- solution-end -->

