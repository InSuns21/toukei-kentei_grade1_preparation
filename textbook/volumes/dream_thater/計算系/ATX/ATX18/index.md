# ATX18 profileの積とmonomial定理

[任意角度のprofileのプローブ](../ATX17/index.md#thm-atx17-profile)によって一つの値を自由な温度関数で読めるようになりました。二つの値の積を読む場合、温度を同じ半径で比べるだけでは不十分です。例えば出力半径が3なら、入力半径の組 $(1,2)$ と $(2,1)$ のどちらも考えなければなりません。さらに $(y+z)^2=y^2+2yz+z^2$ の混合項では係数2の付値が利用できます。本講は、こうした全ての運動量の分割を調べることで、積や冪の読み出しを保証します。

一次資料：[同時アデール比較 H1–H3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L6682-L7260)。

## 1. 温度を半径で重み付けする

[局所極限系](../ATX15/index.md#def-atx15-local-system)の環を $R$、素数を $p$、縦を $e$ とし、sectorは開上半円の内部にある閉区間とします。正規化方向 $n'=n/(n\cdot e)$ は $n'\cdot e=1$ を満たし、[角度質量と正規化方向](../ATX10/index.md#def-atx10-probe-angular-mass)により各sectorはこの直線上の閉区間に対応します。半径 $r$ を掛けたベクトルを運動量として扱います。

<a id="def-atx18-momentum-cone"></a>

<!-- formal-statement-start -->
> **定義（運動量錐）**
>
> 局所極限系のsector $I$ に対し、運動量錐を

$$
\Gamma_I=\{rn':n\in I,\ r\ge0\}
$$

> とする。運動量 $\xi$ の半径は $r=\xi\cdot e$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx18-momentum-cone -->
**定義の確認**。$e=(0,1)$、正規化方向の横座標が $-1\le t\le1$ なら $\xi=r(t,1)$。従って $\Gamma_I$ は $(x,y)$ が $y\ge0,|x|\le y$ を満たす集合です。$(1,2)$ は $r=2,t=1/2$ で錐に入ります。$(2,1)$ は $t=2$ が区間外なので入りません。原点は $r=0$ で入ります。
<!-- definition-example-end -->

二つの運動量 $\xi_i=r_i n'_i$ を足すと半径は $r=r_1+r_2$。$r>0$ なら正規化方向は

$$
\frac{\xi_1+\xi_2}{r}
=\frac{r_1}{r}n'_1+\frac{r_2}{r}n'_2.
$$

これは直線区間内の凸結合ですから同じ錐に入ります。$r=0$ なら両方零です。従って錐は加法で閉じます。また $\|n'\|$ はsector上で有界なので $\|\xi\|\le C_I r$、逆に $r\le\|\xi\|$ です。錐は閉集合で、半径上限を固定するとコンパクトになります。

運動量profileはほとんど至る所の一致で類を定めましたが、以下では特定の運動量での不等式を調べます。そこで有界で全点において床以上、十分小さい正半径では床と一致する代表関数を選んで固定します。

<a id="def-atx18-profile-energy"></a>

<!-- formal-statement-start -->
> **定義（profileのエネルギー）**
>
> sector $I$ の床 $a$ の運動量profileの代表 $f$ に対し

$$
E_f(\xi)=rf(\xi)\quad(r=\xi\cdot e>0),\qquad E_f(0)=0
$$

> をエネルギーとする。$E_f(\xi)-ar$ が床からの超過エネルギーである。$f$ の供給とは $\mathcal W_a[f]$ の供給を指す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx18-profile-energy -->
**定義の確認**。床1、$f=1+2\mathbf1_{\{1<r<3\}}$ は有界可測で全点において1以上、$r\le1$ では1です。$r=2$ では $f=3,E_f=6$、超過は $6-2=4$。$r=4$ では $f=1,E_f=4$、超過0です。原点は定義で0。$|E_f|\le3r$ なので原点へ近づくとエネルギーは0へ行きます。
<!-- definition-example-end -->

[一般地点のquery公式](../ATX17/index.md#thm-atx17-profile)を $r$ 倍すれば、地点 $B$、正のscore $s$ のqueryのエネルギーは

$$
E_Q(\xi)=\max\{ar,\xi\cdot B-s\}.
$$

同じ地点 $B$ での入力queryを積に移すと、[queryの積則](../ATX15/index.md#prop-atx15-query-rules)でscoreが足されます。もし $\xi=\sum_i\xi_i$ なら $\xi\cdot B-\sum_i s_i=\sum_i(\xi_i\cdot B-s_i)$。この加法性を任意のprofileにも活かします。

## 2. 証人による値の分解

一つのprofileの供給だけから全ての地点で必要なqueryを同時に取り出せるとは限りません。しかし入力を有限個の証人の和に分解すると、各証人に別のqueryを付けられます。まず移送の読み出しをprofileで計算します。

<a id="prop-atx18-profile-transfer"></a>

<!-- formal-statement-start -->
> **命題（profileの移送公式）**
>
> 局所極限系の共通sector、共通床 $b$ のprofile $F,G$ と付値 $k\ge0$ の非零スカラー $c$ を取る。証人 $w$ を用いる複合プローブ

$$
C(y):\quad\exists w,\quad
\mathcal W_b[F](y-cw),\quad \mathcal W_b[G](w)
$$

> は次のprofileのプローブに等しい。

$$
H(\xi)=\min\{F(\xi),G(\xi)+k/r\}\quad(r>0).
$$
<!-- formal-statement-end -->

### 証明の見取り図

候補 $H$ は残差側の読み出し以下であり、その引き戻しは証人側の読み出し以下です。移送の最大性で比較し、長さ公式で等号を確認します。

<!-- proof-start -->
### 証明

$b\le H\le F$ なので $H$ は有界可測、小半径で床に一致します。

[任意角度のprofileのプローブ](../ATX17/index.md#thm-atx17-profile)の引き戻しは $b\vee(H-k/r)$ です。$H-k/r\le G$ と $G\ge b$ からこれは $G$ 以下です。

[移送の最大性と長さ](../ATX9/index.md#prop-atx9-probe-transfer-maximal)を乗法準同型 $w\mapsto cw$、残差側 $F$、証人側 $G$ に適用します（極限への移行は[消失誤差の計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)）。すると $\mathcal W_b[H]\le C$ で、容量は

$$
|C|_b=|\mathcal W_b[F]|_b-
D(c_b^*\mathcal W_b[F]\mid\mathcal W_b[G]).
$$

[欠損公式](../ATX17/index.md#thm-atx17-profile)より $G\ge b$ なので被積分関数は

$$
F-b-(F-k/r-G)_+
=\min(F,G+k/r)-b.
$$

従って $|C|_b=|\mathcal W_b[H]|_b$。有限容量の比較可能な二プローブの差が零なので等しいです。
<!-- proof-end -->

例えば床0、ある半径 $r=2$ で $F=4,G=1,k=2$ なら移送温度は $\min(4,1+2/2)=2$。係数の付値は証人側が負担すべき温度を1だけ緩めます。

次に錐を有限個の互いに素な集合に分けます。各集合をcellと呼び、原点の近傍を含むcellを必ず一つ用意します。あるcell上でscore付きのアフィン関数がエネルギーより小さい場合、そのcellに対応する証人を用意します。scoreは負でも構いません。スカラーの付値を足して実際のqueryのscoreを正にするためです。

<a id="lem-atx18-cell-decomposition"></a>

<!-- formal-statement-start -->
> **補題（運動量cellによる証人分解）**
>
> 局所極限系で型 $I$ の値 $x$ に床 $a$ のprofile $f$ が供給されるとする。$\Gamma_I$ を有限個のcell $C_0,\ldots,C_t$ に分割し、$C_0$ は原点の近傍を含むとする。各 $C_j$ に有限個の地点と実数scoreの組 $(B,s)$ を指定し、

$$
\xi\cdot B-s<E_f(\xi)\qquad(\xi\in C_j)
$$

> を仮定する。十分低い共通床 $b\le a$ に対し、供給された読み出しの付着後に

$$
x=\sum_{j=0}^t c_jw_j
$$

> と分解できる。各 $w_j$ は型 $I$ で床 $b$ のtapを持ち、非零スカラー $c_j$ の付値を $k_j$ とすると、指定された各組について $s+k_j>0$ かつ $Q_b(B,s+k_j)$ が $w_j$ に供給される。
<!-- formal-statement-end -->

### 証明の見取り図

各証人に必要なqueryを結合し、全ての証人を合計した値のprofileを移送公式で計算します。各運動量で自分のcellに対応する証人を選べば、合成された読み出しは元のprofile以下です。

<!-- proof-start -->
### 証明

$0\in C_0$ では不等式が $-s<0$ なので指定scoreは全て正です。従って $c_0=1,k_0=0$ とできます。他のcellでは $c_j$ を十分高い $p$ の冪に選び、有限個のscoreすべてについて $s+k_j>0$ とします。原点の近傍の外では $\|\xi\|$ に正の下限があり、$\|\xi\|\le C_I r$ から $r$ にも正の下限があります。よって十分低い $b\le a$ で、各cellの正半径で $b+k_j/r\le a$ となります（$j=0$ は $k_0=0$）。

各 $j$ で床 $b$ のtapと指定queryを結合したprofileを $F_j$ とします。[任意角度のprofileのプローブ](../ATX17/index.md#thm-atx17-profile)を用います。各queryのprofileを点ごとの最大で結合し、両辺に $k_j/r$ を加えると

$$
F_j(\xi)+k_j/r
=\max\left(\{b+k_j/r\}\cup
\{n'\cdot B-s/r:(B,s)\text{ は指定組}\}\right).
$$

空の指定リストなら床項だけです。$\xi\in C_j$ で半径正なら床項は $a\le f$ 以下、他の項は仮定を $r$ で割って $f$ 未満。従って $F_j+k_j/r\le f$ です。

証人 $w_1,\ldots,w_t$ を導入し、残差 $w_0=x-\sum_{j=1}^tc_jw_j$ に $F_0$、各 $w_j$ に $F_j$ を読む複合プローブを考えます。これらの引数から $x$ と全証人が復元できるので、[証人付き複合プローブ](../ATX9/index.md#def-atx9-compound-probe)の単射条件を満たします。[profileの移送公式](#prop-atx18-profile-transfer)を繰り返し適用すると、順に最小を追加するためこの複合プローブのprofileは

$$
\min_{0\le j\le t}(F_j+k_j/r).
$$

どの正半径でも $\xi$ はある $C_j$ に入るので、この最小は $f(\xi)$ 以下です。床 $a$ と結合した後も $f\ge a$ により $f$ 以下です（[床変更と順序](../ATX17/index.md#thm-atx17-profile)）。ゆえに複合プローブは元の読み出しから供給されます。[証人による供給の推論則](../ATX9/index.md#prop-atx9-witness-rules)を極限で適用して付着すれば、残差と証人に指定のqueryが実際に出現します。
<!-- proof-end -->

例えば $C_0$ を $r\le1$、$C_1$ を $r>1$ とし床0、$B=-2e$ とします。後者にscore $-1$ を指定すると $\xi\cdot B-s=-2r+1<0\le E_f$。$k_1>1$ を選べば実際のscore $k_1-1$ は正です。床を $b\le-k_1$ にすれば $b+k_1/r\le0$ も満たします。負のscoreを直接queryへ入れずに済みます。

## 3. 展開項を一つずつ比較する

入力の冪 $x_i^{m_i}$ を証人の和で展開すると、多項係数 $m_i!/\prod_j d_{ij}!$ が現れます。ここで $d_{ij}$ は同じ証人を何回掛けたかを表す正整数です。係数の付値を足したエネルギーが、出力に必要なエネルギー以上であれば、全ての展開項に必要な読み出しを付けられます。

<a id="thm-atx18-monomial"></a>

<!-- formal-statement-start -->
> **定理（profileの単項式定理）**
>
> 局所極限系で型 $I_i$ の同一context内の値 $x_i$（$1\le i\le l,\ l\ge1$）と正整数 $m_i$ を取る。sector $I$ は全ての $I_i$ を含むとする。共通床 $a$ の代表profile $f_i$ が各 $x_i$ に供給され、$g$ は $I$ の床 $a$ のprofileとする。
>
> 各 $i$ の任意の正整数分割 $m_i=\sum_j d_{ij}$ に対し

$$
\beta=\operatorname{val}\left(\prod_i\frac{m_i!}{\prod_j d_{ij}!}\right)
$$

> とおく。これら全分割、および零を許す任意の $\xi_{ij}\in\Gamma_{I_i}$ について

$$
E_g\left(\sum_{i,j}d_{ij}\xi_{ij}\right)
\le \beta+\sum_{i,j}d_{ij}E_{f_i}(\xi_{ij})
$$

> が成立すれば、$g$ は型 $I$ の積 $\prod_i x_i^{m_i}$ に供給される。
<!-- formal-statement-end -->

ここで条件は全分割・全運動量についての十分条件です。代表関数の零測度集合上の値を自由に変更すると条件の真偽が変わり得るため、点ごとの不等式を実際に満たす代表を使います。

### 証明の見取り図

目標の運動量を一つ固定します。入力の重み付き総和が目標に一致するときだけ定理の仮定が必要です。それ以外では地点 $B$ を動かして余裕を作れます。余裕のある不等式を有限cellに広げ、全展開項について必要なqueryを一つの証人分解で用意します。最後に目標の近傍を足し合わせ、可測な入力も増分誤差で扱います。

<!-- proof-start -->
### 証明

**局所目標。** $z=\prod_i x_i^{m_i}$ とします。床のtapから $z$ に床 $a$ のtapが供給されます（[query積則の床での計算](../ATX15/index.md#prop-atx15-query-rules)および[極限供給の計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)）。まず各 $f_i$ を正半径で下半連続と仮定します。下半連続とは値が $q$ より大きい点の集合が任意の実数 $q$ に対し開であることです。$E_{f_i}$ も正半径で下半連続で、原点では有界な温度により連続です。

目標 $\xi_*$ の半径を $r_*>0$、高さを $a<h<g(\xi_*)$ とします。$\xi_*$ のある原点から離れた相対開近傍 $U$ 上で高さ $h$、外で床 $a$ のprofileを $z$ に供給させます。各指数分割とcellの割り当てごとに、共通地点 $B$ とscore $s_{ij}$ を選び、

$$
\xi_{ij}\cdot B-s_{ij}<E_{f_i}(\xi_{ij})
\quad(\xi_{ij}\in C_{ij}),
$$

$$
\beta+\xi_*\cdot B-\sum_{i,j}d_{ij}s_{ij}>r_*h
$$

を成立させることを目指します。

**一点の組での選択。** 分割と各入力運動量 $\eta_{ij}$ を固定します。第一の不等式は $s_{ij}>\eta_{ij}\cdot B-E_{f_i}(\eta_{ij})$ です。この下限を第二式へ代入すると必要な余裕は

$$
\beta+\sum_{i,j}d_{ij}E_{f_i}(\eta_{ij})
+\left(\xi_*-\sum_{i,j}d_{ij}\eta_{ij}\right)\cdot B-r_*h
$$

です。括弧内のベクトルを $v$ とします。$v\ne0$ なら $B=t v$ で最後の内積が $t\|v\|^2$ となり、$t$ を大きくして余裕を正にできます。$v=0$ なら仮定により余裕は $E_g(\xi_*)-r_*h>0$ 以上です。余裕を $\Delta>0$、総次数を $M=\sum_i m_i$ とし、各scoreを下限に $\Delta/(2M)$ 足した値に取れば、第二式にも $\Delta/2$ の余裕が残ります。下半連続性によって第一式は各 $\eta_{ij}$ の開近傍に拡張できます。

**有限分割の構成。** 入力半径が無限に大きい部分も同じ分割で処理します。$R_0>M+r_*(h-a+1)$ とし、半径 $R_0$ を超える成分が一つでもある場合には $B=(a-1)e$ とします。各成分で

$$
\xi\cdot B-E_{f_i}(\xi)
\le(a-1)r-ar=-r.
$$

大半径の一成分にscore $1-R_0$、残りに1を選ぶと、全てで第一式が成立します。選んだ成分の重複度を $d\ge1$ とすると $\sum d_{ij}s_{ij}=M-dR_0\le M-R_0$。$\beta\ge0$ なので第二式の左辺は

$$
\beta+r_*(a-1)-\sum d_{ij}s_{ij}
\ge r_*(a-1)-M+R_0>r_*h.
$$

残る組は各成分が閉錐の $r\le R_0$ にあり、有限直積はコンパクトです。一点の組で得た開近傍の直積がこれを覆います。有限部分被覆を選ぶと、十分小さい直径の集合は一つの被覆要素内に入ります（Lebesgue数）。理由は、そうでなければ直径が0へ向かう反例集合から点を選び、コンパクト性で収束する部分列を取ると、極限を含む開集合に反例集合全体が入って矛盾するからです。指数分割は有限個なので共通の正のLebesgue数を選べます。各入力の切断錐をそれより小さい直径の有限cellへ分けます。原点周辺の小球との共通部分を第一cellにし、残りは有限個の小球の覆いを順に差し引けば互いに素な分割になります。最後に $r>R_0$ を尾部cellにします。最大距離を直積の距離に用いれば各cellの積の直径も共通Lebesgue数未満です。従って全分割・全cell割り当てに一組の地点とscoreを選べます。

選択は有限個なので、出力の運動量を $\xi_*$ から近くへ動かしても第二式の全ての厳密不等式を同時に保てます。原点を含まない相対開近傍 $U$ を選び

$$
\beta+\xi\cdot B-\sum_{i,j}d_{ij}s_{ij}>rh
\quad(\xi\in U)
$$

を得ます。ここで $r=\xi\cdot e$ です。

**展開項での読み出し。** 各入力の各cellに、上で選んだ全ての組を指定します。分割も割り当ても有限なので、[証人分解](#lem-atx18-cell-decomposition)が共通の十分低い床 $b$ で適用できます。得られた $x_i=\sum_C c_{iC}w_{iC}$ を積 $z$ に代入します。一つの多項展開項は

$$
cw,\qquad w=\prod_{i,j}w_{ij}^{d_{ij}},
$$

$$
c=\left(\prod_i\frac{m_i!}{\prod_j d_{ij}!}\right)
\prod_{i,j}c_{ij}^{d_{ij}}
$$

と書けます。$k_{ij}=\operatorname{val}(c_{ij})$ とすると係数の付値は $K=\beta+\sum d_{ij}k_{ij}$ です。零係数の項は読み出しの追加を要しない定数項として扱えます。非零係数の項では証人 $w_{ij}$ に $Q_b(B,s_{ij}+k_{ij})$ が供給済みです。[queryの積則](../ATX15/index.md#prop-atx15-query-rules)を各重複度の回数だけ（同じ入力の複製を許して）適用すると $w$ に $Q_b(B,S)$ が供給され、

$$
S=\sum_{i,j}d_{ij}(s_{ij}+k_{ij})>0
$$

です。目標近傍では

$$
\xi\cdot B-S
=\beta+\xi\cdot B-\sum_{i,j}d_{ij}s_{ij}-K
>rh-K.
$$

従ってqueryの温度 $\max(b,n'\cdot B-S/r)$ は $U$ で $\max(b,h-K/r)$ 以上、外では床 $b$ 以上です。$U$ 上で高さ $h$、外で床 $b$ のprofileを $P$ とすると、この比較はちょうど[profileの引き戻し](../ATX17/index.md#thm-atx17-profile)による $c_b^*\mathcal W_b[P]\le Q_b(B,S)$ です。床付き引き戻しの定義から $cw$ に $P$ が供給されます。

各展開項で同じprofile $P$ が供給されるので、[極限での加算とcut](../ATX11/index.md#prop-atx11-limit-probe-calculus)で和 $z$ にも供給されます。

元の床 $a$ のtapとの結合により $U$ 上で高さ $h$、他で $a$ のprofileを得ます。

証人の付着は供給済みであり、結論は元の $x_i$ だけからなる $z$ についてなのでcutで元のcontextへ戻せます。

**局所目標から全体へ。** 各有理数 $h>a$ について、$\{g>h\}$ の各点に上の近傍を取ります。錐はEuclid空間の部分空間で可算基底を持つので、この点集合を覆う近傍族から可算部分族を選べます。具体的には、ある近傍に入る基底要素ごとに近傍を一つ選べば、その点集合を覆います。得られたprofileを $g$ と点ごとの最小にすれば、[順序と最大下界](../ATX17/index.md#thm-atx17-profile)により弱い読み出しとして供給されます。全有理数の選択を列挙し、床から始めて有限個の最大を順次取ると $g$ 以下で点ごとに $g$ に増加します。$g-a$ は有界で有限測度集合に支えられるため優収束で積分距離は0へ行きます。[供給の距離閉性](../ATX11/index.md#thm-atx11-limit-probe-completeness)から $g$ が供給されます。

**可測入力。** 最後に任意の $\delta>0$ を取ります。各 $f_i$ の超過がある領域を $r>\rho_i>0$ に含めます。この領域は[容量測度の尾部評価](../ATX15/index.md#lem-atx15-log-density)により有限測度です。

床を保持して高さを刻み幅 $\epsilon$ で上へ丸め、その有限個の高さに達する点の集合を $r>\rho_i$ の相対開集合に外側から近似します。容量測度の正則性により余分な測度を各段で任意小にできます。

床と各開集合上の高さの最大を取ると下半連続な上界 $F_i$ になります。$F_i$ は床以上かつ同じ小半径で床、有限個の高さで有界です。

丸め誤差は $\epsilon\mu\{r>\rho_i\}$ 以下、開集合に広げた誤差は各高さ差と追加測度の積の和以下なので

$$
F_i\ge f_i,\qquad \sum_i\int(F_i-f_i)d\mu<\delta
$$

にできます。重複度は正なので $F_i$ でも定理の不等式が成立します。

任意の拡張において $F_i$ の読み出しを追加する増分は[有向欠損の増分上界](../ATX8/index.md#prop-atx8-probe-defect-bound)と[profileの欠損公式](../ATX17/index.md#thm-atx17-profile)で合計 $\delta$ 未満です。追加後には下半連続の場合の結論で $g$ が供給されます。

[読み出しリストの結合増分](../ATX8/index.md#def-atx8-probe-reading-list)と[消失誤差の計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)で付着順序を比較すると、元の拡張で $g$ だけを付着する増分も $\delta$ 以下です。

全拡張でこの評価が任意の $\delta>0$ について成立するので増分は消失し、元の $z$ に $g$ が供給されます。
<!-- proof-end -->

重要なのは、入力側で仮定した不等式を、有限個の読み出しを同時に付着する構成へ移せたことです。半径の尾部を独立に処理したので、非コンパクトな錐でも有限cell分解が可能でした。

## 4. 積・gate・Frobeniusの規則

単項式定理の各指数を1とすると係数の付値は0になります。二入力のgateで出力sectorが入力sectorの間に厳密に離れているときは、出力sector内の運動量だけを調べれば足ります。

<a id="cor-atx18-product"></a>

<!-- formal-statement-start -->
> **系（profileの積とgateの供給）**
>
> 単項式定理と同じ局所極限系・型・共通床の下で各 $x_i$ に $f_i$ が供給されるとする。任意の $\xi_i\in\Gamma_{I_i}$ に対して

$$
E_g\left(\sum_i\xi_i\right)\le\sum_i E_{f_i}(\xi_i)
$$

> ならば $g$ は積 $\prod_i x_i$ に供給される。二入力のsector指定乗法gateで出力sector $J$ が二入力sectorの間に厳密に離れている場合、$g$ を $J$ 上のprofileとして、和が $\Gamma_J$ に入る組についてだけこの条件を課せば出力項に $g$ が供給される。
<!-- formal-statement-end -->

### 証明の見取り図

積では指数が全て1です。gateでは目標profileを出力sector外で床にすれば、それ以外の運動量に対する不等式は自動的に成立します。

<!-- proof-start -->
### 証明

[単項式定理](#thm-atx18-monomial)に $m_i=1$ を代入すれば、各分割は一項で $d_{i1}=1$、$\beta=\operatorname{val}(1)=0$。これで第一の結論が出ます。

gateの場合は二入力と $J$ を含むsectorで $g$ を $J$ の外では $a$ とします。和の半径は $r=r_1+r_2$ です。

$J$ の外では左辺が $ar$ で、右辺は

$$
E_{f_1}(\xi_1)+E_{f_2}(\xi_2)
\ge ar_1+ar_2=ar.
$$

$J$ の内では仮定が成り立ちます。従って生の積に拡張profileが供給されます。

[sector断片の構成と読み出し](../ATX12/index.md#lem-atx12-sector-fragment-construction)を用います。拡張profileは $J$ 上の $g$ と外側の床の接合で、上限温度 $H\ge\sup g$ のtap以下です（[任意角度の床変更公式](../ATX17/index.md#thm-atx17-profile)）。

従って有界プローブの条件を満たし、断片に $g$ が供給されます。[項読み出しの供給](../ATX12/index.md#def-atx12-sector-term-reading)の定義に従い任意の実現でこの議論ができるのでgate出力項にも供給されます。
<!-- proof-end -->

$J$ 内の非零運動量に対しては両入力半径が正です。一方が0なら方向はもう一方の入力sectorにあり $J$ には入らないからです。$\lambda_i=r_i/r$ とおけば [gateの均衡と分担率](../ATX12/index.md#def-atx12-gate-equilibrium-shares)になり、条件を $r$ で割ると

$$
g(rn')\le\lambda_1 f_1(\lambda_1 r n'_1)
+\lambda_2 f_2(\lambda_2 r n'_2).
$$

入力温度の加重平均だけでなく、温度を評価する半径も $\lambda_i r$ に変わる点が重要です。

次は $p$ の冪指数です。多項係数が $p$ で割り切れる場合にはその付値を超過エネルギーの予算に使えます。

<a id="cor-atx18-frobenius"></a>

<!-- formal-statement-start -->
> **系（profileのFrobenius供給則）**
>
> 局所極限系で $q=p^v$、正整数 $v$ とする。型 $I$ の値 $x$ と床 $a$ のprofile $g$ が

$$
r(g(\xi)-a)\le\operatorname{val}(p)\quad(r>0)
$$

> を満たすとする。profile $f(\xi)=g(q\xi)$ が $x$ に供給されれば、$g$ が $x^q$ に供給される。
<!-- formal-statement-end -->

### 証明の見取り図

単項展開で一つの証人だけが現れる項と、複数の証人が現れる項を分けます。後者の係数は $p$ で割り切れるため、仮定した超過分を全て賄えます。

<!-- proof-start -->
### 証明

$f$ は $g$ の半径を $q$ 倍して評価するので有界可測、床以上で、十分小さい半径では床です。[単項式定理](#thm-atx18-monomial)に指数 $m_1=q$ を代入します。一部分割では $d=q,\beta=0$、$r>0$ なら

$$
E_g(q\xi)=qr g(q\xi)=qE_f(\xi).
$$

$\xi=0$ でも両辺0です。

二部分以上なら多項係数は $p$ の倍数です。標数 $p$ では中間の二項係数が $p$ で割り切れるため

$$
(X+Y)^p=X^p+Y^p
$$

が成立します。有限和へ拡張して $v$ 回繰り返せば

$$
\left(\sum_j X_j\right)^q=\sum_j X_j^q.
$$

異なる二種類以上の変数を持つ項の係数は0になり、整数上の係数は $p$ で割り切れます。従って $\beta\ge\operatorname{val}(p)$ です。

総運動量の半径を $r=\sum_jd_jr_j$ とすると入力エネルギーの和は少なくとも $ar$、仮定より出力エネルギーは高々 $ar+\operatorname{val}(p)$ です。零運動量の場合も左辺0で右辺は非負。全分割で単項式定理の条件が成立します。
<!-- proof-end -->

例えば $p=2,\operatorname{val}(2)=1$、床0、$g(\xi)=\frac12\mathbf1_{\{1<r<2\}}$ なら超過エネルギーは $r/2<1$。入力には $1/2<r<1$ の窓が供給されていれば、二乗の出力には半径が2倍の窓を供給できます。

## 5. 分割検査を減らす

一般の指数では正整数の和への分解をすべて試すと、検査数が多くなります。付値が素数 $p$ に対応するため、分割の各部分を $p$ の冪だけにしても十分です。

<a id="prop-atx18-digit-tests"></a>

<!-- formal-statement-start -->
> **命題（素数冪分割への検査縮約）**
>
> 単項式定理の条件は、各部分 $d_{ij}$ が $p$ の非負整数冪である分割について全運動量を検査すれば十分である。$s_p(m)$ を $m$ の $p$ 進数字の和とし、部分総数を $N$ とすると、その分割の係数の付値は

$$
\beta=\frac{N-\sum_i s_p(m_i)}{p-1}\operatorname{val}(p).
$$

> さらに目標超過エネルギーの上限が整数 $L\ge1$ に対して $L\operatorname{val}(p)$ なら、各指数の数字展開から $p^j$ を $p$ 個の $p^{j-1}$ に置換する操作を合計 $L$ 回未満行った分割だけの検査で十分である。
<!-- formal-statement-end -->

### 証明の見取り図

階乗に含まれる $p$ の因子を数え、分割の数字和だけで多項係数の付値を計算します。ある部分をその数字展開に分けても運動量とエネルギーを変えず、付値も変わりません。

<!-- proof-start -->
### 証明

整数 $d$ の階乗の中で $p^j$ の倍数は $\lfloor d/p^j\rfloor$ 個です。各因子の $p$ の冪の指数を全て数えると

$$
\frac{\operatorname{val}(d!)}{\operatorname{val}(p)}
=\sum_{j\ge1}\lfloor d/p^j\rfloor.
$$

$d=\sum_{k=0}^K a_k p^k$、$0\le a_k<p$ とすると、$\lfloor d/p^j\rfloor=\sum_{k\ge j}a_kp^{k-j}$。有限和の順序を交換して

$$
\sum_{j\ge1}\lfloor d/p^j\rfloor
=\sum_{k\ge1}a_k\sum_{j=1}^kp^{k-j}
=\sum_{k\ge1}a_k\frac{p^k-1}{p-1}
=\frac{d-s_p(d)}{p-1}.
$$

従って一般の分割で

$$
\frac{\beta}{\operatorname{val}(p)}
=\frac{\sum_{i,j}s_p(d_{ij})-\sum_i s_p(m_i)}{p-1}
$$

です（$\sum_jd_{ij}=m_i$ で次数項が相殺されます）。部分 $d_{ij}$ を数字展開に従う $p$ の冪の和に置き換え、各新部分に元と同じ運動量を割り当てます。重複度付き総運動量もエネルギー和も変わらず、数字和の総和も変わりません。従って冪分割での条件が元の条件を含意します。冪分割なら数字和は各部分1なので表示式になります。

任意の冪分割から同じ $p^j$ が $p$ 個あるとき $p^{j+1}$ 一個へまとめる操作を繰り返せば、各位が $p$ 個未満の唯一の数字展開に達します。逆順にすれば任意の冪分割が数字展開からの置換で得られます。各置換は部分数を $p-1$ 増やすので付値を $\operatorname{val}(p)$ 増やします。$L$ 回以上なら $\beta\ge L\operatorname{val}(p)$、入力エネルギーは少なくとも床のエネルギー $ar$ なので出力エネルギーの上限を既に賄えます。この分割では検査が不要です。
<!-- proof-end -->

$p=2,m=5$ の数字展開は $4+1$。一回置換で $2+2+1$ となり係数 $5!/(2!2!1!)=30$ の2進指数は1です。二回置換で $2+1+1+1$ となり係数60の2進指数は2です。目標超過が $2\operatorname{val}(2)$ 以下なら、数字展開と一回置換だけで十分です。ただし各分割について任意の運動量を検査する必要は残ります。

次講ではFrobenius供給則を半径の対数に沿う周期移動に利用します。

## 演習

<a id="ex-atx18-a01"></a>

### ATX18-A01

- Level: A

**問題**

$e=(0,1)$、正規化方向の横座標が $-1\le t\le1$ のsectorとする。$\xi_1=(1,2),\xi_2=(-1,1)$ の半径、総運動量とその正規化方向を求めてください。

<!-- solution-start -->
**詳細解答**

[運動量錐](#def-atx18-momentum-cone)により半径は縦成分なので2,1です。総運動量は $(0,3)$、半径3、方向は $(0,1)$。入力方向は $(1/2,1),(-1,1)$ で分担率 $2/3,1/3$、その加重平均の横成分は $1/3-1/3=0$ です。
<!-- solution-end -->

<a id="ex-atx18-a02"></a>

### ATX18-A02

- Level: A

**問題**

床1、$f=1+3\mathbf1_{\{2<r<4\}}$ とする。$r=1,3,5$ でエネルギーと超過エネルギーを求めてください。

<!-- solution-start -->
**詳細解答**

[エネルギー](#def-atx18-profile-energy)は $rf$ です。$r=1$ で $f=1,E=1$、超過0。$r=3$ で $f=4,E=12$、超過 $12-3=9$。$r=5$ で $f=1,E=5$、超過0です。原点では0です。
<!-- solution-end -->

<a id="ex-atx18-a03"></a>

### ATX18-A03

- Level: A

**問題**

同じ床0のprofile $F,G$ で、$r=2$ において $F=5,G=1$ とする。付値 $k=0,4,10$ の移送温度を求めてください。

<!-- solution-start -->
**詳細解答**

[移送公式](#prop-atx18-profile-transfer)から $\min(5,1+k/2)$。$k=0$ なら1、$k=4$ なら3、$k=10$ なら $\min(5,6)=5$。移送温度は残差側の5を超えません。
<!-- solution-end -->

<a id="ex-atx18-a04"></a>

### ATX18-A04

- Level: A

**問題**

$p=3,m=4$ とする。分割 $3+1$ と $1+1+1+1$ の多項係数と付値を $\operatorname{val}(3)$ の倍数で求めてください。

<!-- solution-start -->
**詳細解答**

前者は $4!/(3!1!)=4$ なので付値0。後者は $4!=24=3\cdot8$ なので $\operatorname{val}(3)$。[素数冪分割](#prop-atx18-digit-tests)の公式でも $s_3(4)=2$、部分数2,4から $(2-2)/2=0,(4-2)/2=1$ です。
<!-- solution-end -->

<a id="ex-atx18-b01"></a>

### ATX18-B01

- Level: B

**問題**

床0、$C_0=\{r\le2\},C_1=\{r>2\}$。$C_0$ では $(B,s)=(-e,1)$、$C_1$ では $(-e,-1)$ を指定する。$f\ge0$ の任意のprofileについて証人分解の仮定を検査し、$\operatorname{val}(p)=1$ のとき使える $k_1,b$ の一例を示してください。

<!-- solution-start -->
**詳細解答**

第一のアフィン項は $-r-1<0$、第二は $-r+1<-1$。どちらも $E_f\ge0$ 未満です。原点の近傍は $C_0$ に入ります。$k_0=0,k_1=2$（$c_1=p^2$）なら新scoreは共に1。$b=-1$ とすれば $r>2$ で $b+k_1/r=-1+2/r<0$、$C_0$ でも $b\le0$。従って[証人分解](#lem-atx18-cell-decomposition)の構成が使えます。
<!-- solution-end -->

<a id="ex-atx18-b02"></a>

### ATX18-B02

- Level: B

**問題**

床0、$p=3,\operatorname{val}(3)=2$ とし、$g(\xi)=\mathbf1_{\{1<r<2\}}$ とする。Frobenius供給則で $x^9$ にこの窓を供給する入力profileを求め、指数9の分割 $3+3+3$ の係数の付値を確認してください。

<!-- solution-start -->
**詳細解答**

$r(g-0)=r<2$（窓外0）なので[Frobenius供給則](#cor-atx18-frobenius)が使えます。$q=9$ なので $f(\xi)=g(9\xi)=\mathbf1_{\{1/9<r<2/9\}}$。$9!/(3!)^3$ の3進指数は $(\lfloor9/3\rfloor+\lfloor9/9\rfloor)-3\lfloor3/3\rfloor=4-3=1$、付値は2。混合項の超過エネルギーをこの付値で賄えます。
<!-- solution-end -->

<a id="ex-atx18-b03"></a>

### ATX18-B03

- Level: B

**問題**

二入力の分割で $d_1=2,d_2=1$、目標 $\xi_*=(0,3)$、入力 $\eta_1=(0,1),\eta_2=(1,1)$ とする。両入力エネルギーが0、$\beta=0,h=1$ のとき地点 $B$ とscoreを選び、単項式定理の証明の二つの厳密不等式を確認してください。

<!-- solution-start -->
**詳細解答**

重み付き和は $(1,3)$ なので差 $v=(-1,0)$。目標エネルギーは3です。$B=4v=(-4,0)$ なら $v\cdot B=4$、余裕 $\Delta=1$。$M=3$ なので各scoreを下限に $1/6$ 加えます。$s_1=0+1/6,\ s_2=-4+1/6=-23/6$。入力式の左辺は共に $-1/6<0$。出力は $\xi_*\cdot B-2s_1-s_2=0-2/6+23/6=21/6=7/2>3$。[単項式定理の一点選択](#thm-atx18-monomial)がこの組で成立します。負scoreは[証人分解](#lem-atx18-cell-decomposition)でスカラーを掛けて正へ移します。
<!-- solution-end -->

<a id="ex-atx18-c01"></a>

### ATX18-C01

- Level: C

**問題**

$p=2,\operatorname{val}(2)=1$、床0で $g(\xi)=\mathbf1_{\{1<r<2\}}$ とする。一入力 $x$ の4乗に $g$ を供給する条件を冪分割へ縮約し、$f(\xi)=g(4\xi)$ だけでは一回置換の分割を必ずしも満たさないことを示してください。次に $f$ を高めて全条件を満たす一例を構成してください。

<!-- solution-start -->
**詳細解答**

超過エネルギーは窓内の $r<2$、窓外では0なので[素数冪分割への検査縮約](#prop-atx18-digit-tests)で $L=2$ と取れます。数字展開は4一個、置換一回は $2+2$。前者の条件は

$$
E_g(4\xi)\le4E_f(\xi),
$$

後者の条件は

$$
E_g(2\xi+2\eta)\le1+2E_f(\xi)+2E_f(\eta).
$$

$f=g(4\cdot)$ は前者で等号です。後者で同じ方向の $r_\xi=0.1,r_\eta=0.7$ を取ると、入力半径4倍は0.4,2.8でいずれも窓外なので右辺は1。一方、出力半径は $2(0.1+0.7)=1.6$ で窓内、左辺1.6となって破れます。

そこで

$$
\widetilde f=\mathbf1_{\{r>1/4\}}
$$

とすれば有界可測、小半径で床です。$g(4\xi)\le\widetilde f$ なので一部分割を満たします。

$2+2$ で出力半径 $r=2(r_\xi+r_\eta)$ が窓内のとき $r_\xi+r_\eta>1/2$ です。従って少なくとも一方が $1/4$ より大きい。その半径を $t$、他方を $s$ とします。

他方も $1/4$ を超えれば右辺は $1+2t+2s=1+r$。他方が $s\le1/4$ なら右辺は

$$
1+2t\ge2s+2t=r.
$$

いずれも左辺の $r$ 以上です。窓外なら左辺0、零運動量もこの議論に含まれます。

二回以上の置換は付値が2以上で自動的です。従って[profileの単項式定理](#thm-atx18-monomial)により $\widetilde f$ が供給されれば4乗に $g$ が供給されます。
<!-- solution-end -->
