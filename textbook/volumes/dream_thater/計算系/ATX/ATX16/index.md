# ATX16 運動量profileの格子

前講の[Bose則](../ATX15/index.md#thm-atx15-bose-law)では一つのqueryの容量を積分で表せました。同じ入力に二つのqueryを付けるとどうなるでしょうか。単に容量を足すと、同じ半径での読み出しを重複して数える可能性があります。

例えば床0、縦の単位ベクトルを $e$ として対象地点 $e,2e$、尺度 $1,3$ なら、[運動量半径](../ATX15/index.md#def-atx15-momentum-measure) $r>0$ の逆数 $u=1/r$ と正部分 $x_+=\max(x,0)$ を使うと、床0からの超過温度は

$$
(1-u)_+,\qquad (2-3u)_+
$$

です。$0<u<1/2$ では後者が大きく、$1/2<u<1$ では前者が大きくなります。本講ではこの二つを合わせる容量が点ごとの最大で計算できることを証明し、単調な温度関数全体に拡張します。

一次資料：[同時アデール比較 G1–G3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L6088-L6453)。

[局所極限系](../ATX15/index.md#def-atx15-local-system)と開上半円に内接する固定sector $I$ を用います。積分の領域は全て $\arg\xi\in I$ とします。sector $I$ は正の幅を持つ閉円弧です。

縦の単位ベクトルは $e$、[容量測度](../ATX15/index.md#def-atx15-momentum-measure)は $\mu$、半径は $r>0$、逆半径は $u=1/r$ です。

$\xi$ の単位方向を $n=\xi/\|\xi\|$ とすると、$n'=n/(n\cdot e)$ は同じ[運動量座標](../ATX15/index.md#def-atx15-momentum-measure)の正規化方向で、$n'\cdot e=1$ です。

以下、$u$ で書いた関数 $g(u)$ の積分は

$$
\int g(u)d\mu=\int_{\arg\xi\in I}g(1/r)d\mu(\xi)
$$

と略記します。逆半径上の測度として見る場合も同じ $\mu$ を用います。

[小半径の密度](../ATX15/index.md#lem-atx15-log-density)により $\mu\{0<u<L\}<\infty$（$L>0$）であり、各半径の一点は零測度です。

また任意の $0<u_1<u_2<\infty$ について、$u_1<u<u_2$ は $1/u_2<r<1/u_1$ に対応し、密度 $\phi(r/(n\cdot e))$ と角度質量が正なのでこの区間は正測度です。

## 1. queryを関数に置き換える

床を縦地点 $ae$ に固定し、そのtapを $T_a$、[冪query](../ATX14/index.md#def-atx14-corrected-query) $Q_{ae}(B,s)$ を $Q_a(B,s)$ と略記します。

[床と容量](../ATX8/index.md#def-atx8-probe-floor-capacity) に従い $T_a\le F$ のとき $|F|_a=D(F\mid T_a)$ とします。

[供給による順序と距離](../ATX8/index.md#prop-atx8-probe-order-metric)で用いた $D(G\mid F)$ は $F$ に $G$ を加える有向欠損、$d(F,G)=D(F\mid G)+D(G\mid F)$ はプローブ間の距離です。

プローブの結合 $\vee$ は双方を読み出す操作、最大下界 $\wedge$ は双方からそれぞれ供給される最大のプローブです。

数値や関数に同じ記号を用いる場合は

$$
x\vee y=\max(x,y),\qquad x\wedge y=\min(x,y)
$$

とし、関数なら各点で計算します。これらがプローブ側の演算と対応することは、第2節で証明します。

[モジュラー格子の長さ等式](../ATX9/index.md#prop-atx9-probe-modular-lattice)によって結合と最大下界の長さの和が元の二つの長さの和になります。この恒等式は[消失誤差の計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)でも使えます。

queryの床を超える温度を半径ごとに記録します。一般の対象地点 $B$ に対する温度は $n'\cdot B-s/r$ で、床より下にある場合には読み出しを追加しません。

<a id="def-atx16-profile"></a>

<!-- formal-statement-start -->
> **定義（運動量profile）**
>
> 床 $a\in\mathbb R$ に対し、運動量領域 $(n,r)\in I\times(0,\infty)$ 上の有界可測関数 $f$ で $f\ge a$ かつある $\delta>0$ より小さい半径で $f=a$ となるものをprofileとする。$\mu$ に関してほとんど至る所で一致するものを同一視する。$f-a$ を床からの超過温度とする。$f$ が逆半径 $u=1/r$ だけに依存するとき半径方向profile、さらに $u$ に関して広義単調減少な代表を持つとき単調半径方向profileとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx16-profile -->
**定義の確認**。床 $a=0$ で $f(u)=\max(0,2-3u)$ は連続、0以上2以下で $u\ge2/3$ なら零です。すなわち $r\le3/2$ なら床に一致し、$u$ の増加に対して単調減少です。従って単調半径方向profileです。

一方 $f(u)=\mathbf 1_{(1,2)}(u)$ は有界可測で $r\le1/2$ なら零なのでprofileですが、例えば区間 $(1/2,1)$ で0、区間 $(1,3/2)$ で1となります。

どちらも正測度なので、零測度集合上だけ値を変更しても、先の区間で0、後の区間で1を取る点が残ります。従って広義単調減少な代表を持たず、単調半径方向profileではありません。
<!-- definition-example-end -->

超過温度 $f-a$ は有界で、零でない部分は $\{r\ge\delta\}$ に含まれます。この集合は有限測度なので超過温度は可積分です。[Bose則](../ATX15/index.md#thm-atx15-bose-law)を[運動量半径と容量測度](../ATX15/index.md#def-atx15-momentum-measure)で表すと、queryの容量は

$$
f(n,r)=a\vee(n'\cdot B-s/r),\qquad
|Q_a(B,s)|_a=\int(f-a)d\mu.
$$

固定sectorでは $c_0=\min_{n\in I}n\cdot e>0$ なので、$|n'\cdot B|\le \|B\|/c_0$ です。

$f$ は連続かつ $a\le f\le\max(a,\|B\|/c_0)$。$M=\max(0,\|B\|/c_0-a)$ と置くと、小半径での条件は

$$
0<r<\frac{s}{M+1}
\quad\Longrightarrow\quad
n'\cdot B-\frac sr<a
$$

となるので $f=a$ です。こうして可測性、有界性、床以上、小半径で床に一致するという各条件を確認できます。

今から扱うのはまず $B=be$ の縦queryです。このとき $n'\cdot B=b$ で温度は $a\vee(b-su)$ となります。

<a id="def-atx16-vertical-expression"></a>

<!-- formal-statement-start -->
> **定義（縦queryの格子式）**
>
> 局所極限系の固定sectorと床 $a$ において、有限個の縦query $Q_a(be,s)$（$b\in\mathbb R,s>0$）を結合 $\vee$ と最大下界 $\wedge$ で組み合わせたプローブ式を縦queryの格子式とする。各queryを関数 $a\vee(b-su)$ に、格子演算を点ごとの最大・最小に置き換えて得る関数を対応するprofileとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx16-vertical-expression -->
**定義の確認**。$a=0$、$F=Q_0(e,1)\vee Q_0(2e,3)$ とすれば、二つの関数は $f_1=(1-u)_+$ と $f_2=(2-3u)_+$ です。交点は $1-u=2-3u$ から $u=1/2$。両方の直線がそこで正であり、各々の零点は1と $2/3$ です。最大は $0<u\le1/2$ で $2-3u$、$1/2<u<1$ で $1-u$、$u\ge1$ で零です。最小は $0<u\le1/2$ で $1-u$、$1/2<u<2/3$ で $2-3u$、それ以後零です。いずれも有界連続、非負、十分大きい $u$ で零なのでprofileの条件を満たします。
<!-- definition-example-end -->

最大・最小は広義単調減少性を保ちます。また各直線の傾きの絶対値を $S_0$ 以下とすると、任意の2点での関数値の差は $S_0$ とその2点間距離の積以下です。二つの関数 $f,g$ がこの条件を持つとき、最大については

$$
\max(f(u),g(u))-\max(f(v),g(v))
 \le\max(f(u)-f(v),g(u)-g(v))
 \le S_0|u-v|
$$

となり、逆向きも同じです。最小は符号を反転して最大に直せます。このような評価をLipschitz条件といいます。従って有限格子式の関数は最大の減衰尺度をLipschitz定数として持ちます。以下ではこの事実を単一の比較queryを作るときに使います。

## 2. 高さの薄い層を比較する

関数の最大と最小だけで容量が計算できることは、単独queryの[Bose則](../ATX15/index.md#thm-atx15-bose-law)から直ちには従いません。プローブの格子が既に関数の格子と一致するとは仮定できないからです。床を $h$ に上げ、そこから残る読み出しを幅が同じ急傾斜のqueryで抑えます。

<a id="prop-atx16-vertical-capacity"></a>

<!-- formal-statement-start -->
> **命題（縦query格子式の容量）**
>
> 床 $a$ の任意の縦query格子式 $F$ とそのprofile $f$ に対して

$$
 |F|_a=\int(f-a)\,d\mu.
$$

> さらに同じ床の式 $F,G$ と対応するprofile $f,g$ に対して

$$
D(G\mid F)=\int(g-f)_+\,d\mu,\qquad
d(F,G)=\int|g-f|\,d\mu.
$$
<!-- formal-statement-end -->

### 証明の見取り図

まず全ての格子式について容量の上界を証明します。次に長さの加法等式を用いると、結合と最大下界の二つの上界が同時に等号になることが分かります。どちらか片方だけに等号を仮定する必要はありません。

<!-- proof-start -->
### 証明

**床を上げたときの比較。** $h\ge a$ に対して $x_h(f)=\sup\{u>0:f(u)>h\}$ とし、空集合の場合は0とします。単調性と連続性により、空でなければ超過集合は $0<u<x_h(f)$ の初期区間です。$S$ を式に現れる全尺度より大きい正数として

$$
F\vee T_h\le Q_h((h+Sx_h(f))e,S)
$$

を示します。単一query $F=Q_a(be,s)$ の場合、[局所極限queryの演算則](../ATX15/index.md#prop-atx15-query-rules)の(1)で $F\vee T_h=Q_h(be,s)$ です。$b\le h$ なら床tapだけで冪を作れるため両側は $T_h$。$b>h$ なら $x_h(f)=(b-h)/s$ です。[queryの補間](../ATX15/index.md#lem-atx15-interpolation)において $\alpha=s/S,C=he$、対象を $(h+Sx_h(f))e$ とすると

$$
\alpha(h+Sx_h(f))+(1-\alpha)h
=h+s x_h(f)=b,\qquad \alpha S=s.
$$

比較queryは既に $T_h$ を含むので結論が得られます。二つのprofileの超過集合は初期区間なので、最大・最小に対し $x_h$ はそれぞれ最大・最小を取ります。また幅の増加は対象地点の上昇なので[queryの演算則](../ATX15/index.md#prop-atx15-query-rules)の(5)で比較queryは大きくなります。床tapとの結合は結合を保存し、最大下界を取る場合には

$$
(F_1\wedge F_2)\vee T_h
\le (F_1\vee T_h)\wedge(F_2\vee T_h)
$$

です（左辺は右辺を構成する二つのプローブのいずれよりも小さい）。比較query同士は幅で全順序づけられているため、これらの最大・最小は幅の最大・最小に対応します。式の構造に関する帰納法で比較が成立します。

**二つの床の差。** $L_h(F)=|F\vee T_h|_h$ と置きます。上の比較と[Bose則](../ATX15/index.md#thm-atx15-bose-law)によりこれは有限です。$j\ge h$ なら $T_j\ge T_h$ です。[プローブのモジュラー格子](../ATX9/index.md#prop-atx9-probe-modular-lattice)の長さ等式を $F\vee T_h,T_j$ に適用すると

$$
\ell(F\vee T_h)+\ell(T_j)
=\ell(F\vee T_j)+\ell((F\vee T_h)\wedge T_j).
$$

ここで $L_h(F)=\ell(F\vee T_h)-\ell(T_h)$、$L_j(F)=\ell(F\vee T_j)-\ell(T_j)$ なので、差を取る順序を明記すると

$$
L_h(F)-L_j(F)
=\ell(F\vee T_h)+\ell(T_j)-\ell(F\vee T_j)-\ell(T_h)
$$

です。上の長さ等式を代入して

$$
L_h(F)-L_j(F)=|(F\vee T_h)\wedge T_j|_h.
$$

個々のtapの長さが無界でも、[消失誤差による錐値の類](../ATX11/index.md#def-atx11-vanishing-cone-classes)で差を先に計算しているのでこの式は有効です。右辺は比較可能なプローブの長さ差であり非負です。

$Q=Q_h((h+Sx_h(f))e,S)$ と置きます。最大下界の単調性により上の差は $|Q\wedge T_j|_h=L_h(Q)-L_j(Q)$ 以下です。

$Q$ の床 $h$ での超過温度は $S(x_h(f)-u)_+$ で、[queryの演算則](../ATX15/index.md#prop-atx15-query-rules)の(1)で床を $j$ へ上げると $(h+S(x_h(f)-u)-j)_+$ になります。$j\ge h$ なのでこの式は $(S(x_h(f)-u)_+-(j-h))_+$ と等しく、各点で超過温度の差は

$$
S(x_h(f)-u)_+-(S(x_h(f)-u)-(j-h))_+
=\min\{S(x_h(f)-u)_+,j-h\}.
$$

と計算できます。これが正になるのは $u<x_h(f)$ のときだけなので

$$
0\le L_h(F)-L_j(F)\le(j-h)\mu\{f>h\}.
$$

**上界。** $H>\sup f$ を選べば $x_H(f)=0$ で比較queryは $T_H$、従って $L_H(F)=0$ です。$a=h_0<h_1<\cdots<h_m=H$ の分割で差を足すと

$$
|F|_a\le\sum_{i=0}^{m-1}(h_{i+1}-h_i)\mu\{f>h_i\}.
$$

$\mu\{f>h\}$ は $h$ に関して単調で、$\{f>a\}$ が有限測度なので有界です。分割の最大幅を0にすると右辺は積分に収束します。各点の超過温度は $\int_a^H\mathbf 1_{\{f>h\}}dh$ に等しいので、非負関数の積分順序を交換して

$$
|F|_a\le\int_a^H\mu\{f>h\}dh
=\int(f-a)d\mu.
$$

**等号。** 単一queryでは[Bose則](../ATX15/index.md#thm-atx15-bose-law)によって既に等号です。式 $F,G$ で等号が成り立つと仮定します。格子の長さ等式から

$$
|F\vee G|_a+|F\wedge G|_a=|F|_a+|G|_a.
$$

一方、点ごとに $(f\vee g)+(f\wedge g)=f+g$ なので、二つの上界を足した値は右辺と一致します。上界と実際の容量との差は二つとも非負、その和は0です。従ってどちらも等号です。帰納法によって全ての縦格子式で等号を得ます。

[有向欠損の定義](../ATX8/index.md#def-atx8-probe-joint-defect)により $D(G\mid F)=|F\vee G|_a-|F|_a$ です。容量公式で

$$
D(G\mid F)=\int((f\vee g)-f)d\mu=\int(g-f)_+d\mu.
$$

[供給による順序と距離](../ATX8/index.md#prop-atx8-probe-order-metric)で逆向きの欠損を足すと $(g-f)_++(f-g)_+=|g-f|$ なので距離公式も得られます。
<!-- proof-end -->

第1節の二つのqueryをもう一度考えます。$f=(1-u)_+$、$g=(2-3u)_+$ でした。上の公式で

$$
D(G\mid F)=\int_{0<u<1/2}(1-2u)d\mu.
$$

これは第二の読み出しが第一より大きい部分に限った増分です。反対向きでは $1/2<u<2/3$ で $f-g=2u-1$、$2/3<u<1$ では $f-g=1-u$ になります。両方向の欠損は一般に一致しません。

特に対応する関数がほとんど至る所で等しければプローブ距離が0なので、プローブの類が一致します。このような関数に対応する類を $\mathcal W_a[f]$ と書けます。床tapは $f=a$ の場合です。例えば $Q_a(ae,1)$ がこれを表します。また $g\le f$ がほとんど至る所で成立することと $D(\mathcal W_a[g]\mid\mathcal W_a[f])=0$ は同値です。プローブの比較を関数の比較へ戻せるようになりました。

## 3. 床の上昇と乗法引き戻しは最大下界も保つか

[queryの演算則](../ATX15/index.md#prop-atx15-query-rules)により単一queryでは床の上昇やスカラー乗法の引き戻しを計算できます。問題は格子式の最大下界にも同じ計算を適用できるかです。床上昇や[床付き引き戻し](../ATX9/index.md#def-atx9-probe-pull) $c^*F$（床tapを保ちつつ入力 $x$ に対する $F(cx)$ を読むもの）は、[引き戻しの順序と欠損評価](../ATX9/index.md#prop-atx9-probe-pull-contraction)により結合を保存しますが、一般のプローブについて最大下界の保存をここで仮定することはできません。

<a id="lem-atx16-pull-floor"></a>

<!-- formal-statement-start -->
> **補題（縦格子式の引き戻しと床変更）**
>
> 局所極限系で床 $a$ の縦query格子式 $F=\mathcal W_a[f]$ を取る。非零スカラー $c$ の付値を $k\ge0$ とし、$h\ge a$ とする。床 $a$ の乗法引き戻しと床上昇の合成を $M(F)=(c^*F)\vee T_h$ とおくと

$$
M(F)=\mathcal W_h[h\vee(f-ku)].
$$
<!-- formal-statement-end -->

### 証明の見取り図

単一queryの演算則から比較できる向きは直ちに分かります。逆向きは、$f(u)$ と直線 $h+ku$ が交わる地点を通る急な直線を選んで、そのqueryからの欠損を用いて示します。こうすれば余分な超過分が正確に相殺されます。

<!-- proof-start -->
### 証明

単一queryでは[queryの演算則](../ATX15/index.md#prop-atx15-query-rules)の(1),(2)から、$Q_a(be,s)$ は $Q_h(be,s+k)$ に移ります。関数を変換する写像は $f\mapsto h\vee(f-ku)$ であり、点ごとの最大・最小を保存します。$M$ は順序を保ち結合を保存するため、最大下界については像が各像の最大下界以下になります。格子式の構造で帰納すれば

$$
M(F)\le\mathcal W_h[h\vee(f-ku)].
$$

右辺も縦格子式なので[容量公式](#prop-atx16-vertical-capacity)が使えます。$f-ku\le h$ が全点で成立すれば右辺は $T_h$ であり、左辺もこれ以上なので等号です。

そうでなければ、$f$ は単調減少、$k\ge0$ なので集合 $\{u:f(u)>h+ku\}$ は初期区間 $(0,u_0)$ です。$f=a$ となる範囲があり $h\ge a$ なので $u_0$ は有限です。連続性で $f(u_0)=h+ku_0$ です。

単一query $Q$ のprofileを $g$ とします。[結合と最大下界の欠損収縮](../ATX9/index.md#cor-atx9-probe-lattice-contraction)、[引き戻しの欠損評価](../ATX9/index.md#prop-atx9-probe-pull-contraction)を極限に移したものにより

$$
|M(Q)|_h-|M(F)|_h
\le D(M(Q)\mid M(F))\le D(Q\mid F).
$$

単一queryの演算則と[容量公式](#prop-atx16-vertical-capacity)を代入すると

$$
|M(F)|_h\ge\int\big((g-ku-h)_+-(g-f)_+\big)d\mu.
$$

ここで $S$ を $f$ のLipschitz定数より大きく取り、

$$
Q=Q_a((f(u_0)+Su_0)e,S),\quad
g(u)=a\vee(f(u_0)+S(u_0-u))
$$

とします。$u<u_0$ なら $f(u)\le f(u_0)+S(u_0-u)$ なので $g\ge f>h+ku$。従って差は $g-ku-h-(g-f)=f-ku-h$ です。

$u>u_0$ なら $f(u)\ge f(u_0)-S(u-u_0)$ であり $f\ge a$ なので $g\le f\le h+ku$。二つの正部分がともに零です。$u=u_0$ でも $g=f=h+ku_0$ なので同じです。以上から全点で

$$
(g-ku-h)_+-(g-f)_+=(f-ku-h)_+.
$$

従って $|M(F)|_h$ は $\int(f-ku-h)_+d\mu$ 以上です。これは先に得た上界プローブの容量と一致します。比較可能なプローブの容量差が0なら有向欠損が0で、反対向きの欠損も順序により0です。[極限供給の計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)で同じ類となり、主張が従います。
<!-- proof-end -->

数値例で比較queryを実際に構成します。$a=0$、

$$
f(u)=\max(4-2u,(5-u)/2,0),\qquad h=k=1/2.
$$

$u<1$ では $4-2u$ が大きく、$u>1$ では $(5-u)/2$ が大きくなります（$u\ge5$ で零）。$f(u)=h+ku$ の交点は $u_0=2$、値は $3/2$ です。$S=3$ とすると $g(u)=(15/2-3u)_+$ です。例えば $u=1/2$ では $g=6,f=3,h+ku=3/4$ で

$$
(g-ku-h)_+-(g-f)_+=(6-3/4)-(6-3)=9/4.
$$

これは $f-ku-h=3-3/4=9/4$ に一致します。$u=3$ では $g=0,f=1,h+ku=2$ で両方の正部分が零です。この比較queryは $f$ 自身と一致する必要はなく、交点の左右の順序だけを一致させればよいのです。

## 4. 連続な格子式から単調な可測profileへ

有限格子式から得られる関数は連続です。しかし運動量半径の区間に一定の高さを与えたい場合は階段関数が必要になります。境界でのジャンプは、幅の狭い急傾斜のqueryを使えば積分距離で近似できます。

<a id="thm-atx16-monotone-profile"></a>

<!-- formal-statement-start -->
> **定理（単調半径方向profileのプローブ）**
>
> 局所極限系の固定sectorにおいて、任意の床 $a$ の単調半径方向profile $f$ は、縦queryの格子式の距離極限として一意なプローブ $\mathcal W_a[f]\ge T_a$ を定める。関数が等しいとは $\mu$ に関してほとんど至る所で等しいこととする。次が成立する。
>
> **(1)** 結合と最大下界は点ごとの最大・最小に対応し、

$$
|\mathcal W_a[f]|_a=\int(f-a)d\mu,\qquad
D(\mathcal W_a[g]\mid\mathcal W_a[f])=\int(g-f)_+d\mu.
$$

> **(2)** $Q_a(be,s)=\mathcal W_a[a\vee(b-su)]$。床を $h\ge a$ に上げると $\mathcal W_h[f\vee h]$ となる。
> **(3)** 付値 $k\ge0$ の非零スカラー $c$ の床 $a$ での引き戻しは $\mathcal W_a[a\vee(f-ku)]$ である。
> **(4)** 部分sectorへの制限は関数の制限、縦方向への平行移動 $te$ は $\mathcal W_{a+t}[f+t]$ に対応する。
<!-- formal-statement-end -->

### 証明の見取り図

一段の階段を二本のqueryの最小で近似し、有限段の階段は最大で作ります。高さを細かく丸めれば任意の単調profileが得られます。プローブの距離完備性が抽象的な関数の近似から実際に付着できるプローブを作る役割を担います。

<!-- proof-start -->
### 証明

**一段の近似。** $b>a,L>0$ とし、$0<u<L$ で $b$、$u\ge L$ で $a$ を取る関数を考えます。次の二つのqueryの最大下界を取ります。

$$
Q_a(be,\delta)\wedge Q_a((a+SL)e,S),
\qquad \delta>0,\ S>0.
$$

対応する関数は

$$
\min\{a\vee(b-\delta u),a\vee(a+S(L-u))\}.
$$

$0<u<L$ では $\delta\downarrow0$ で第一項は $b$ に、$S\to\infty$ で第二項は $+\infty$ に向かいます。従って最小は $b$ に収束します。$u\ge L$ では第二項が $a$ なので常に $a$ です。超過温度は $0\le f-a\le b-a$ で有限測度集合 $\{0<u<L\}$ に支えられます。優収束により近似は $\int|f_j-f|d\mu\to0$ を満たします。

**任意の単調関数。** 有界な単調profile $f$ を取り、$u>L$ では $f=a$ となるよう $L$ を固定します。高さの刻みを $\eta>0$ として

$$
f_\eta(u)=a+\eta\left\lfloor\frac{f(u)-a}{\eta}\right\rfloor
$$

と置きます。$\lfloor x\rfloor$ は $x$ 以下の最大整数です。$0\le f-f_\eta<\eta$ が $u\le L$ で成り立ち、$u>L$ で差は0ですから

$$
\int|f-f_\eta|d\mu\le \eta\mu\{0<u\le L\}\longrightarrow0.
$$

各丸め段の高さ以上となる集合は単調性により初期区間です。例えば段の高さ $a+j\eta$ に達する集合を $0<u<L_j$ とみなします（端点は零測度）。対応する単一の段を持つ階段関数の有限最大が $f_\eta$ です。各一段を先ほどの二本のqueryで近似すれば、最大の誤差は各段の絶対誤差の和以下です。固定 $\eta$ に対して有限個の積分距離を小さくでき、$\eta$ を順に下げると元の $f$ への格子式の近似列が得られます。

**プローブの極限。** 格子式 $F_j$ の関数を $f_j$ とします。[縦query格子式の容量](#prop-atx16-vertical-capacity)を適用すると、距離について

$$
d(F_j,F_l)=\int|f_j-f_l|d\mu
\le\int|f_j-f|d\mu+\int|f_l-f|d\mu.
$$

従ってコーシー列です。[極限プローブ空間の距離完備性](../ATX11/index.md#thm-atx11-limit-probe-completeness)で極限プローブが存在し、順序が閉じているので $T_a$ 以上です。二つの近似列を交互に並べても同じ評価でコーシーとなるため、極限は近似列によらず一意です。

[供給による順序と距離](../ATX8/index.md#prop-atx8-probe-order-metric)で証明した有向欠損の三角不等式を二方向に適用します。$D(G_j\mid F_j)$ と $D(G\mid F)$ の差の絶対値は $d(G_j,G)+d(F_j,F)$ 以下、容量も床との欠損なので連続です。関数側では $(g-f)_+$ の変化は $\lvert g_j-g\rvert+\lvert f_j-f\rvert$ 以下です。従って[容量と欠損の公式](#prop-atx16-vertical-capacity)を極限へ移せます。同様に点ごとの最大・最小は各変数についてLipschitz定数1、プローブ側の格子演算は[欠損収縮](../ATX9/index.md#cor-atx9-probe-lattice-contraction)で連続なので、格子演算の対応も極限へ移ります。

床とスカラーの変換 $f\mapsto h\vee(f-ku)$ は点ごとに絶対差を増やしません。また $h\ge a,k\ge0$ なので変換後も有界、単調で十分大きい $u$ において床 $h$ に一致します。プローブ側は[極限空間の連続性](../ATX11/index.md#thm-atx11-limit-probe-completeness)が使えます。従って[引き戻しと床変更](#lem-atx16-pull-floor)の式も極限へ移り、(2),(3)が得られます。

部分sectorへの制限と共通の縦平行移動は単一queryに対して定義からそのまま対応します。[角度接合の直積分解](../ATX10/index.md#thm-atx10-probe-angular-product)と[消失誤差の計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)により格子演算を保ちます。関数側の制限は積分距離を増やさず、共通の平行移動では温度と床が同じだけ増えるので差は不変です。プローブ側の両操作も[極限空間の連続性](../ATX11/index.md#thm-atx11-limit-probe-completeness)を満たすため、(4)も極限へ移ります。
<!-- proof-end -->

### 読み出しと温度の意味

このように構成した $\mathcal W_a[f]$ を入力値 $x$ に付着することがprofileの読み出しです。[供給](../ATX11/index.md#def-atx11-limit-reading-supply)とはどの拡張でも増分が消失することでした。

従って $g\le f$ なら $f$ の供給から $g$ の供給が従います。

例えば単調階段 $f$ の高さが $b$ で $0<u<L$ の部分だけにあるなら、容量は $(b-a)\mu\{0<u<L\}$ です。数値的には全半径の費用を加えず、必要な範囲だけを積分します。

ここまでで縦queryと単調半径方向profileを実現しました。しかし $0<u<L$ の一部分だけで温度を上げる非単調な関数は、単調関数の最大・最小だけでは作れません。次講では床を一旦下げてスカラー引き戻しを逆にする方法を使い、任意の半径関数と角度依存を含むprofileに拡張します。

## 演習

<a id="ex-atx16-a01"></a>

### ATX16-A01

- Level: A

**問題**

床 $a=1$、縦queryの対象高さ4、尺度2のprofileを書き、正の超過温度を持つ半径範囲を求めてください。

<!-- solution-start -->
**詳細解答**

[縦queryの格子式](#def-atx16-vertical-expression)の単一queryなので $f(u)=1\vee(4-2u)$。$4-2u>1$ より $u<3/2$。$u=1/r$ なので $r>2/3$ が求める範囲です。超過は $(3-2u)_+$ で、有界かつ $r\le2/3$ で零です。
<!-- solution-end -->

<a id="ex-atx16-a02"></a>

### ATX16-A02

- Level: A

**問題**

床0で $f=(2-u)_+,g=(3-2u)_+$ とする。最大と最小を区分的に書き、両queryの有向欠損を積分で表してください。

<!-- solution-start -->
**詳細解答**

交点は $2-u=3-2u$ から $u=1$ で両者の値は1です。$g$ は $u=3/2$、$f$ は $u=2$ で零。最大は $0<u<1$ で $3-2u$、$1\le u<2$ で $2-u$、以後0。最小は $0<u<1$ で $2-u$、$1\le u<3/2$ で $3-2u$、以後0です。[容量公式](#prop-atx16-vertical-capacity)により

$$
D(G\mid F)=\int_{0<u<1}(1-u)d\mu,
$$

$$
D(F\mid G)=\int_{1<u<3/2}(u-1)d\mu+
\int_{3/2<u<2}(2-u)d\mu.
$$

端点は零測度なので含め方は結果に影響しません。
<!-- solution-end -->

<a id="ex-atx16-a03"></a>

### ATX16-A03

- Level: A

**問題**

床 $a=0$ で $f=(4-u)_+$ とする。付値 $k=2$ のスカラーの引き戻し後に床を $h=1$ に上げた関数と容量を求めてください。

<!-- solution-start -->
**詳細解答**

[引き戻しと床変更](#lem-atx16-pull-floor)により新しい関数は $1\vee(f-2u)$。$f=4-u$ の区間では $4-3u>1$ となるのは $0<u<1$ だけです。$u\ge4$ では $f=0$ なので床1になります。従って全域で $1\vee(4-3u)$、容量は新しい床を引いて $\int_{0<u<1}(3-3u)d\mu$ です。
<!-- solution-end -->

<a id="ex-atx16-a04"></a>

### ATX16-A04

- Level: A

**問題**

$a=2$ とし $0<u<3$ で高さ5、それ以外で高さ2のprofileの容量を求めてください。元のprofile自体を積分してはいけない理由も説明してください。

<!-- solution-start -->
**詳細解答**

[単調半径方向profileのプローブ](#thm-atx16-monotone-profile)より超過は $3\mathbf 1_{(0,3)}(u)$。容量は $3\mu\{0<u<3\}$ で、$r>1/3$ の有限測度集合なので有限です。[対数密度](../ATX15/index.md#lem-atx15-log-density)で小半径の積分は $dr/r$ と同じ発散を持ちます。正幅のsectorで $\phi$ は十分小さい $r$ に対し一様に1/2以上なので $\mu\{0<r<\delta\}=\infty$。高さ2そのものの積分は発散するため、床を引いてから比較する必要があります。
<!-- solution-end -->

<a id="ex-atx16-b01"></a>

### ATX16-B01

- Level: B

**問題**

$a=0$、$f=(3-u)_+\wedge(5-2u)_+$、$h=1$ とする。上界のための幅 $x_h(f)$ を求め、尺度 $S=4$ の比較queryがどの対象高さを持つか計算してください。

<!-- solution-start -->
**詳細解答**

最小が1より大きいのは両方が1より大きいときです。第一は $u<2$、第二も $5-2u>1$ より $u<2$。従って $x_h(f)=2$ で、[縦格子式の容量証明](#prop-atx16-vertical-capacity)で比較queryは $Q_1((1+4\cdot2)e,4)=Q_1(9e,4)$ です。床を上げた各単一queryについて補間の重みはそれぞれ $1/4,1/2$。$9/4+3/4=3$、$9/2+1/2=5$ で、尺度はそれぞれ1,2です。従って比較queryが両方を支配し、格子式を支配します。
<!-- solution-end -->

<a id="ex-atx16-b02"></a>

### ATX16-B02

- Level: B

**問題**

床0、$f=(5-2u)_+\vee(3-u/2)_+$、$h=1,k=1$ とする。$f(u)>h+ku$ の区間と急傾斜の比較profile $g$ を $S=3$ で構成し、$u=1,2$ で欠損の差の恒等式を確認してください。

<!-- solution-start -->
**詳細解答**

第一直線が $1+u$ を超えるのは $5-2u>1+u$ より $u<4/3$。第二は $3-u/2>1+u$ より $u<4/3$。従って $u_0=4/3$、$f(u_0)=7/3$。Lipschitz定数は高々2であり $S=3>2$ です。[比較queryの構成](#lem-atx16-pull-floor)より $g=(7/3+3(4/3-u))_+=(19/3-3u)_+$ です。$u=1$ では $f=\max(3,5/2)=3,g=10/3,h+ku=2$。差は $(10/3-2)-(10/3-3)=1$ で $f-h-ku=1$ に一致。$u=2$ では $f=\max(1,2)=2,g=1/3,h+ku=3$ なので二つの正部分は0、右辺も $(2-3)_+=0$ です。
<!-- solution-end -->

<a id="ex-atx16-b03"></a>

### ATX16-B03

- Level: B

**問題**

$a=0,b=2,L=1$ の一段profileを、$\delta=1/j,S=j$（正整数 $j$）の二つのqueryの最大下界で近似する。$u=1/2,1,2$ での関数値の極限を求め、積分距離でも収束することを示してください。

<!-- solution-start -->
**詳細解答**

[単調profileの構成](#thm-atx16-monotone-profile)に従うと $f_j(u)=\min((2-u/j)_+,(j(1-u))_+)$。$u=1/2$ では第一項が2に、第二項が無限大に向かうので最小は2に収束。$u=1,2$ では第二項が常に零です。一般に $0<u<1$ で2へ、$u\ge1$ で0へ点ごとに収束します。差は $2\mathbf 1_{(0,1)}(u)$ 以下、この集合は $r>1$ に対応し有限測度です。優収束から $\int|f_j-2\mathbf 1_{(0,1)}|d\mu\to0$。距離公式でプローブの列もコーシーです。
<!-- solution-end -->

<a id="ex-atx16-c01"></a>

### ATX16-C01

- Level: C

**問題**

床0で $f=3$（$0<u<1$）、$f=1$（$1\le u<2$）、それ以外で0とする。$g=2\mathbf 1_{(0,3/2)}$ とする。逆半径区間 $J_1=(0,1),J_2=(1,3/2),J_3=(3/2,2)$ の測度をそれぞれ $m_1,m_2,m_3$ とおく。両者を実現するプローブの存在、結合・最大下界の容量、両方向の欠損と距離、付値1での引き戻し後に床を1へ上げた $f$ の容量を求めてください。

<!-- solution-start -->
**詳細解答**

$f,g$ は非負有界可測で $u$ の広義単調減少、$u\ge2$ で床0です。[単調半径方向profileのプローブ](#thm-atx16-monotone-profile)で両方とも実現できます。$J_1,J_2,J_3$ 上で $(f,g)$ は順に $(3,2),(1,2),(1,0)$ です。従って最大の高さは $3,2,1$、最小は $2,1,0$。結合容量は $3m_1+2m_2+m_3$、最大下界の容量は $2m_1+m_2$ です。元の容量は $3m_1+m_2+m_3$ と $2m_1+2m_2$ であり、両者の和は結合・最大下界の和と一致します。

欠損 $D(G\mid F)$ は $(g-f)_+$ の積分なので $m_2$、逆向きは $m_1+m_3$。距離は $m_1+m_2+m_3$ です。各区間の測度は正で有限なので、いずれも他方を供給しません。

最後に床とスカラーの変換は $1\vee(f-u)$ です。$0<u<1$ で $f=3$ なので新床からの超過は $3-u-1=2-u$。$1\le u<2$ では $f=1$、それ以後は0なので超過は零です。従って求める容量は $\int_{0<u<1}(2-u)d\mu$ であり、これを単純に $2m_1$ としてはいけません。端点は零測度です。
<!-- solution-end -->

