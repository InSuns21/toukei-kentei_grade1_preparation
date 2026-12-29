# ATX15 局所極限とBose測度

[円周上の容量総和と通常値の復元](../ATX14/index.md#prop-atx14-circle-recovery)では、有限環で計算した容量を全方向にわたって足すことができました。ただし二つの誤差が残り、各方向に何が配分されるかも分かりませんでした。本講では精度と剰余体の大きさをともに増やし、補正付きの冪を扱う局所極限を作ります。次に、円周の総容量と方向ごとの単調性から、方向別の容量を積分として一意に復元します。

一次資料：[同時アデール比較 F4–F7](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5558-L6061)。対数は自然対数とします。

以下では有限素点 $v\mid p$ と尺度 $\lambda>0$ の[付値付きテンソル汎関数](../ATX1/index.md#def-atx1-valued-functional)を固定します。

加法付値を $\operatorname{val}$ と書き、測度の記号 $\nu$ と区別します。

実数 $x$ の正部分は $x_+=\max(x,0)$ と書きます。sector（方向型）は [背面錐の定義](../ATX5/index.md#def-atx5-sector) における幅が $0$ と $\pi$ の間の閉円弧です。

## 1. 精度と剰余の種類を同時に増やす

[多変数Gauss付値](../ATX3/index.md#def-atx3-gauss)では独立な形式変数に任意の実数の付値を指定できました。[係数抽出によるGauss拡張](../ATX3/index.md#prop-atx3-gauss-extension)により、変数を増やしても古い変数で作ったテンソルの値は変わりません。以下で係数体 $L$ は $\overline{\mathbb Q}$ 上のこの有理関数体、$\mathcal O$ はその付値環、$\mathfrak a_N$ は付値が $N$ 以上の整元のイデアルとします。代数数上では $\operatorname{val}(x)=-\lambda\ln|x|_v$ です。

$N$ を大きくして補正誤差を減らすだけでは、使用できる値が固定されたままです。そこで有限数体も増やします。有限環の中で乗法を使いたいため、正付値の形式的なスカラーも一緒に還元します。

<a id="def-atx15-local-system"></a>

<!-- formal-statement-start -->
> **定義（局所極限系）**
>
> 正整数 $N$ に対して増大する数体 $K_N$ を選び、その合併を $\overline{\mathbb Q}$ とする。ここで増大とは $K_N\subseteq K_{N+1}$ を意味する。固定有限個の $d_1,\ldots,d_m\in L$ は厳密に正の付値を持つとする（空リストも許す）。有限環の列を

$$
R_N=\operatorname{im}\big((K_N\cap\mathcal O)[d_1,\ldots,d_m]
 \longrightarrow\mathcal O/\mathfrak a_N\big)
$$

> とする。この列と正整数上の固定した非単項超フィルターを用いる[消失誤差の計算](../ATX11/index.md#def-atx11-vanishing-cone-classes)を局所極限系とする。$R$ は環の列を表す記号で、スカラーは環 $(\overline{\mathbb Q}\cap\mathcal O)[d_1,\ldots,d_m]$ の元である。各スカラーは十分大きい $N$ で $R_N$ に還元され、乗法作用を与える。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx15-local-system -->
**定義の確認**。$p=5,\lambda=1$ とし、$\overline{\mathbb Q}$ の元を列挙して $K_N$ を最初の $N$ 個から生成します。各体は有限次拡大で、任意の代数数はいつか入ります。

$d_1=U$ を付値 $\ln 5$ の形式変数とすると $U^j$ は $j\ln5\ge N$ で還元後に零です。

例えば $N=3$ なら、

$$
\operatorname{val}(U)=\ln5<3,\qquad
\operatorname{val}(U^2)=2\ln5>3
$$

です。

従って商環への還元では $U$ は非零、$U^2$ は零です。

ここで零かどうかの判定は $\mathfrak a_3$ への所属によるもので、係数体 $L$ で $U^2=0$ になるという意味ではありません。整数5も系のスカラーで、$R_N$ 上で乗法を行えます。
<!-- definition-example-end -->

有限性は、係数と単項式の両方を数えれば分かります。$K_N$ の選んだ有限素点での完備化は $\mathbb Q_p$ の有限拡大で、[局所体の整数環は完備な離散付値環](../../../代数系/ANF/ANF11/index.md#thm-anf11-local-dvr)なので、整元環を正精度で割った環は有限です。

具体的には離散付値の最小正値を $\epsilon_N$、剰余体の位数を $q_N$ とすれば、精度 $N$ の商の位数は $q_N^{\lceil N/\epsilon_N\rceil}$ です。各層は一様化元の冪で剰余体に対応するからです。

元の $K_N$ の整元の像もこの有限集合に入ります。

また $m>0$ なら $\epsilon=\min_j\operatorname{val}(d_j)>0$ なので、全次数が $N/\epsilon$ 以上の単項式は全て零です。有限個の残る単項式に有限個の係数を付けるだけなので $R_N$ は有限です。$m=0$ なら係数だけで十分です。

一方、剰余体 $\kappa=\mathcal O/\{z\in\mathcal O:\operatorname{val}(z)>0\}$（[Gauss拡張で用いる剰余体](../ATX3/index.md#prop-atx3-gauss-extension)）への $R_N$ の像の個数 $k_N$ は無限大に向かいます。

任意の正整数 $q$ で $p\nmid q$ となるものを選ぶと、$X^q-1$ の全ての根はある $K_N$ に入ります。

各根は単元であり、二つの根の剰余が一致すると $X^q-1$ の還元に重根が生じます。

しかし還元した導関数 $qX^{q-1}$ は根で零になりません。従って $k_N\ge q$ が以後成立します。$q$ は任意に大きくできるため主張が従います。

### 全方向の容量を確定する

地点 $A,B$ と減衰尺度 $s>0$ を固定し、各環で[持ち上げ補正付き冪query](../ATX14/index.md#def-atx14-corrected-query)を作ります。

乗数と補正用スカラーにはそれぞれ付値 $s,N$ の形式変数を選べます。これらは係数体の元であれば足り、$R_N$ の生成元に入れる必要はありません。

$T_A$ を地点 $A$ のtapとし、[床と容量](../ATX8/index.md#def-atx8-probe-floor-capacity) に従い、床からの容量を

$$
|Q_A(B,s)|_A=D(Q_A(B,s)\mid T_A)
$$

とします。

$D(G\mid F)$ は $F$ に $G$ を加えるときの有向欠損です。容量はまず添字ごとに差を作ってから消失誤差の類を取ります。

<a id="prop-atx15-total"></a>

<!-- formal-statement-start -->
> **命題（局所極限queryの総容量）**
>
> 局所極限系で $A,B$ は平面上の固定地点、$s>0$ は固定実数とする。円周を長さが $0$ と $\pi$ の間の閉円弧に有限分割し、各弧でその方向型のqueryの容量を計算する。$d=\|B-A\|$ とすると

$$
\sum_I |Q_A(B,s)|_A=b_d(s).
$$

> 各容量は非負の有限実数である。ここで $b_d(s)$ は[冪送信の費用上界](../ATX14/index.md#def-atx14-power-bound)である。
<!-- formal-statement-end -->

### 証明の見取り図

有限環で全円周の和を計算してから精度を上げます。円弧の幅を縮める操作と環の精度を上げる操作を逆にしません。

<!-- proof-start -->
### 証明

有限環での容量を $E_{I,N}$ と書くと、[通常値の復元](../ATX14/index.md#prop-atx14-circle-recovery)の二つの式を合わせて

$$
0\le b_d(s)-\sum_I E_{I,N}
 \le b_d(k_Ns)+b_d(s+N)
$$

を得ます。$d=0$ なら全項が零です。$d>0$ では $s>0$ と $k_N\to\infty$ より $e^{-k_Ns/d}\to0$、また $e^{-(s+N)/d}\to0$ です。$\ln(1-x)\to0$（$x\to0$）なので両誤差は消失します。各 $E_{I,N}$ は非負で総和以下、従って $0\le E_{I,N}\le b_d(s)$ です。[錐値の商の全順序](../ATX11/index.md#prop-atx11-vanishing-cone-order)により個々の類は実数であり、固定有限和を取れば結論です。
<!-- proof-end -->

例えば $d=1,s=\ln2$ なら総容量は $\ln2$ です。$k_N=4$ の時点で剰余の不足による誤差は $\ln(16/15)$ 以下となりますが、これだけでは各円弧への配分は確定しません。

## 2. 極限でのqueryの演算

queryの補正脚は有限環では必要でしたが、精度を増やすと費用が消えます。持ち上げを床でtapした任意の整元値として、地点 $B$ へその生の冪を送る増分を $\Delta_N$、queryの増分を $c_N$ とします。[queryの対称性と補正費用](../ATX14/index.md#lem-atx14-query-symmetry)で補正を付ける費用は0以上 $b_d(s+N)$ 以下、queryの基準値はちょうど $b_d(s+N)$ です。従って

$$
\Delta_N-b_d(s+N)\le c_N\le\Delta_N.
$$

この評価は拡張に依存しません。[極限供給の一様判定](../ATX11/index.md#lem-atx11-limit-uniform-supply)と[消失誤差の下でのプローブ計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)で供給済みtapを明示的に付けても極限増分は変わりません。よってqueryを供給することと、その床tapの下で生の冪をどの拡張でも無料で送れることは同値です。

<a id="prop-atx15-query-rules"></a>

<!-- formal-statement-start -->
> **命題（局所極限queryの演算則）**
>
> 局所極限系で以下が成立する。地点の「高い」は指定sectorの全方向 $n$ で内積が大きいことを表す。
>
> **(1)** $x$ が $A,A'$ の両地点でtapされていれば、どちらを床とする同じ $B,s$ のqueryも同値な読み出しになる。$A'$ が $A$ 以上なら

$$
Q_{A'}(B,s)=Q_A(B,s)\vee T_{A'}.
$$

> **(2)** 非零スカラー $c$ の付値を $k$ とすると、床 $A$ の乗法引き戻しは

$$
c^*Q_A(B,s)=Q_A(B,s+k).
$$

> **(3)** 固定有限個の入力 $x_i$ に対し $Q_A(B,s_i)$ が供給されていれば、積には $Q_A(B,\sum_i s_i)$ が供給される。出力sectorは全入力sectorを含むものとする。
> **(4)** 持ち上げの値域が剰余体で区別できる固定 $q$ 個の元からなるとき、query供給後の $B$ のtapの増分は高々 $(q-1)s$ である。
> **(5)** $B'$ が $B$ 以下なら $Q_A(B',s)\le Q_A(B,s)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

補正の消失を利用して、生の冪を作る操作だけを追います。特に乗法では入力の床tapを保持し、商環での逆元を仮定しません。

<!-- proof-start -->
### 証明

(1) 同じ $x$ から選んだ持ち上げは両地点のtapで決まります。どちらの床でも $B$ の生の冪は同じです。$A'$ が高ければ[高いtapによる供給](../ATX7/index.md#prop-atx7-high-tap-supply)で $T_{A'}$ が $T_A$ を供給するので、結合の両側は互いに供給します。

(2) [床付き引き戻し](../ATX9/index.md#def-atx9-probe-pull)は入力 $x$ の床tapを含みます。そのtapで $\widetilde x$ と $c\widetilde x$ を両方選べます。$c\widetilde x$ は $cx$ の持ち上げなので、[持ち上げの交換](../ATX14/index.md#lem-atx14-query-symmetry)を使ってその冪で計算できます。

$$
(u\,c\widetilde x)^i=((uc)\widetilde x)^i,\qquad
\operatorname{val}(uc)=s+k.
$$

$k\ge0$ なので新しい減衰尺度も正です。両読み出しが供給する冪は一致します。$cx$ だけから $x$ を復元する必要はありません。

(3) 入力tapは全て $A$ に供給されるため、そこで $\prod_i\widetilde x_i$ を持ち上げとして選べます。$B$ にある各冪の脚から同一添字 $j$ を選ぶと

$$
\prod_i(u_i\widetilde x_i)^j=
\left(\prod_i u_i\right)^j\left(\prod_i\widetilde x_i\right)^j.
$$

[冪の送信と切断](../ATX14/index.md#lem-atx14-sending-cost)の整操作なので追加費用はありません。乗数の付値は $\sum_i s_i$、全入力の型を含むsectorで積を読み出せます。

(4) [tapの復元](../ATX14/index.md#lem-atx14-sending-cost)では、異なる剰余を持つラベルを復元するためVandermonde行列を用いました。ここで値域を $x_1,\ldots,x_q$ とし、$V_{i\alpha}=x_\alpha^i$（$0\le i<q,\ 1\le\alpha\le q$）とします。

各差 $x_\beta-x_\alpha$ の付値は0なので、$\det V=\prod_{\alpha<\beta}(x_\beta-x_\alpha)$ は単元です。従って $V^{-1}$ は整係数を持ちます。

最初の $q$ 成分 $(u\widetilde x)^i$ の第 $i$ 成分に $u^{q-1-i}$ を掛けると、$\widetilde x=x_\alpha$ のときベクトルは $u^{q-1}V\boldsymbol e_\alpha$ になります。逆行列を作用させると

$$
V^{-1}(u^{q-1}V\boldsymbol e_\alpha)=u^{q-1}\boldsymbol e_\alpha
$$

です。$\boldsymbol e_\alpha$ はラベル $\alpha$ の標準基底、すなわち地点 $B$ のtap $[x]_B$ を表します。この因子を除く費用が $(q-1)s$ です。生の冪の供給は全拡張で成立するのでこの上界も全拡張で保たれます。

(5) $w=B'-B$ は全方向で非正です。[プローブ平行移動の欠損公式](../ATX10/index.md#lem-atx10-probe-translation-defect)により $Q_{A+w}(B',s)\le Q_A(B,s)$。右辺は既に $T_A$ 以上で、$A+w\le A$ です。(1) から左辺と $T_A$ の結合が $Q_A(B',s)$ になるので結論が従います。
<!-- proof-end -->

例えば尺度2と3で二つの入力を読んでいると、積は尺度5で読めます。ただし一方の入力を単に積から復元できるとは限りません。

位置と減衰尺度を同時に変える比較も欲しいところです。後の講義で二つの読み出しがどの半径範囲で重複するかを調べるために使います。

<a id="lem-atx15-interpolation"></a>

<!-- formal-statement-start -->
> **補題（queryの補間）**
>
> 局所極限系で固定したsectorのプローブ $F\ge T_A$ に対し、$D(Q_A(B,s)\mid F)$ は $(B,s)\in\mathbb R^2\times(0,\infty)$ の有限な凸連続関数である。任意の地点 $C$ と $0<\alpha<1$ について

$$
Q_A(\alpha B+(1-\alpha)C,\alpha s)
 \le Q_A(B,s)\vee T_C.
$$
<!-- formal-statement-end -->

### 証明の見取り図

乗数の付値をGauss変数の重みとして動かします。補正付きの値で凸性を取り出し、最後に基準値を除きます。

<!-- proof-start -->
### 証明

[有向欠損の増分上界](../ATX8/index.md#prop-atx8-probe-defect-bound)と床条件により欠損は0以上、queryの容量以下です。[総容量](#prop-atx15-total)でこの上界は有限です。

各 $N$ で $F$ 自身のportを試験し、基準値を引く前のquery付着増分を考えます。

乗数 $u$ を新しい形式変数にしてその重みを $s$ とし、持ち上げと $\eta$ は固定します。

既存係数はこの変数を含まないので、[係数抽出によるGauss拡張](../ATX3/index.md#prop-atx3-gauss-extension)で有限切断テンソルを $T$ とし、その $m$ 乗テンソルの新変数の第 $j$ 次係数を $T_{m,j}$ と書きます。同命題の値は

$$
\lim_{m\to\infty}\frac1m\max_{j:T_{m,j}\ne0}\{\Pi(T_{m,j};B)-js\}
$$

です。係数のテンソル値は配置 $B$ に関して凸なので各有限最大も $(B,s)$ に関して凸、点ごとの極限も凸です。必要な分母は新変数と独立なものを払います。有限切断からの上限も凸であり、共通の背面基準を引く[錐値の構成](../ATX6/index.md#prop-atx6-existence)でも固定した凸結合の不等式が保たれます。元の $F$ の値は新変数にも $B$ にも依存しません。

この増分から $b_{\|B-A\|}(s+N)$ を引くと欠損になります。任意の凸結合に現れる3点でこの誤差はそれぞれ消失します。従って極限欠損は凸です。開凸領域上で有限な凸関数は連続です。

ここでの欠損を $H(B,s)$ と書き、領域の内部点 $z_0=(B_0,s_0)$ を中心とする半径 $R>0$ の閉球を領域内に取ります。

この球で $0\le H(B,s)\le b_{\|B-A\|}(s)$ は一様に有界です。実際、距離には有限上界、尺度には正の下界があり、$b_d(s)$ は距離に関して増加、尺度に関して減少します。球上の上界を $M$ とします。

単位方向 $v$ と $0<t<R$ に対し、凸性を線分 $[z_0,z_0+Rv]$ と $[z_0-Rv,z_0+tv]$ にそれぞれ適用すると

$$
H(z_0+tv)-H(z_0)\le\frac{t}{R}(H(z_0+Rv)-H(z_0)),
$$

$$
H(z_0+tv)-H(z_0)\ge\frac{t}{R}(H(z_0)-H(z_0-Rv)).
$$

従って $|H(z_0+tv)-H(z_0)|\le Mt/R$ であり、任意の内部点で連続です。

$F=Q_A(B,s)\vee T_C$ と置くと、$(B,s)$ の欠損は0です。また $T_A\vee T_C$ が床と対象のtapを供給するので、$(C,s')$ の欠損も任意の $s'>0$ で0です。

凸性より点 $(\alpha B+(1-\alpha)C,\alpha s+(1-\alpha)s')$ の欠損は0。$s'\downarrow0$ でも最終尺度 $\alpha s$ は正なので連続性が使えます。[供給による順序](../ATX8/index.md#prop-atx8-probe-order-metric)から結論です。
<!-- proof-end -->

## 3. 全円周の値を再現する測度

距離1の場合、[冪送信の費用上界](../ATX14/index.md#def-atx14-power-bound) は $b_1(s)=-\ln(1-e^{-s})$ です。距離を固定して尺度 $s>0$ だけで微分し、$e^{-s}\in(0,1)$ の幾何級数を使うと

$$
-\frac{d}{ds}b_1(s)=\frac1{e^s-1}=\sum_{m\ge1}e^{-ms}.
$$

ここで $-b_1'(s)=e^{-s}/(1-e^{-s})$ です。右辺の指数関数を、ある平面ベクトルの射影が閾値を超える測度として表したいと考えます。

以下、$P$ は確率、$\mathbb E$ は期待値を表します。三次元球面の一様方向の一座標は $[-1,1]$ の一様分布です。

これは極角 $\psi\in(0,\pi)$ を用い、方位角を積分した面積要素が $2\pi\sin\psi\,d\psi$ となるためです。

$z=\cos\psi$ はこの区間で単調減少し、$dz/d\psi=-\sin\psi$ なので、面積測度の変数変換では $2\pi|dz|$ となります。

球面の総面積 $4\pi$ で割ると $z$ の確率密度は $1/2$ です。

<a id="def-atx15-bose"></a>

<!-- formal-statement-start -->
> **定義（Bose測度）**
>
> 三次元の単位球面上一様な方向と、独立な正の長さ $t$（密度 $te^{-t}$）を持つ確率ベクトルを平面に直交射影し、その結果を $X$ とする。非零の平面ベクトル $\xi$ の空間上に測度

$$
\nu=2\sum_{m=1}^{\infty}\operatorname{Law}(X/m)
$$

> を定める。$\operatorname{Law}$ は確率分布を表す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx15-bose -->
**定義の確認**。長さの密度は部分積分により $\int_0^\infty te^{-t}dt=1$ です。角度の回転は方向の一様性を保つので各分布は回転不変であり、射影が零になる確率と固定した半直線上にある確率は0です。非負測度の可算和であるため $\nu$ は測度です。全平面の質量は無限大ですが、例えば単位方向 $w$ に対し $\xi\cdot w>1$ の質量は次の計算で $1/(e-1)$ となります。
<!-- definition-example-end -->

平面内の単位方向 $w$ は三次元でも単位ベクトルです。

長さを $t>0$ に固定すると $X\cdot w=tZ$ で、$Z$ は $[-1,1]$ の一様変数です。

$x=tz$ の変数変換で $dz/dx=1/t$ となるので $X\cdot w$ の条件付き密度は $1/(2t)$（$|x|<t$）です。長さ $t$ の密度を掛けて積分すると、無条件密度は

$$
\int_{|x|}^\infty \frac{1}{2t}te^{-t}dt
 =\frac12e^{-|x|}.
$$

従って $z>0$ で $P(X\cdot w>mz)=e^{-mz}/2$ となり、

$$
\nu\{\xi:\xi\cdot w>z\}=\sum_{m\ge1}e^{-mz}=\frac1{e^z-1}.
$$

また $\|\xi\|\ge\epsilon>0$ なら4つの座標方向のどれかへの射影が $\epsilon/\sqrt2$ 以上です。この尾の評価で原点から離れた集合は有限測度、空間は可算個のそのような集合で覆えるので $\nu$ は $\sigma$ 有限です。

事象 $E$ が成立するとき1、それ以外で0となる指示関数を $\mathbf 1_E$ と書きます。任意の実数 $a$ に対し

$$
(a-s)_+=\int_s^\infty\mathbf 1_{\{a>z\}}dz
$$

です。非負関数の積分順序交換を使い $d=\|B-A\|>0$ とすると

$$
\int(\xi\cdot(B-A)-s)_+\,d\nu
=d\int_{s/d}^{\infty}\frac{dz}{e^z-1}
=-d\ln(1-e^{-s/d}).
$$

最後は $\ln(1-e^{-z})$ の微分が $1/(e^z-1)$ になることを使いました。$d=0$ なら被積分関数は零です。これで全円周の値は一致します。ただし全体の一致だけでは方向ごとの配分は一意とは限りません。

## 4. 角度別の容量を一意に決める

方向の順序が分かれば、非常に短い円弧では任意のベクトルを中心方向のベクトルで近似できます。ただし容量はベクトルの長さに関して同次ではありません。そこで長さを積分して同次関数を作り、角度に関するFourier係数を使って角度を同定します。

<a id="lem-atx15-angular-uniqueness"></a>

<!-- formal-statement-start -->
> **補題（角度別容量の一意性）**
>
> $s>0$ を固定する。長さが $(0,\pi)$ の各閉円弧 $I$ に、連続関数 $F_I:\mathbb R^2\to[0,\infty)$ が対応するとする。細分に関して加法的で、全円周の任意の分割で次を満たすと仮定する。

$$
\sum_I F_I(v)=b_{\|v\|}(s).
$$

> また円弧上の単位方向について次の含意を仮定する。

$$
(\forall n\in I,\ n\cdot v\le n\cdot v')\Longrightarrow F_I(v)\le F_I(v').
$$

> この条件を満たす関数族は高々一つである。
<!-- formal-statement-end -->

### 証明の見取り図

半径を積分して次数 $\alpha$ の同次関数に変え、細い円弧を中心に集めます。非整数 $\alpha>1$ を使うと角度核の全Fourier係数が非零になり、方向分布が一様と分かります。最後に半径の積分変換を逆にします。

<!-- proof-start -->
### 証明

**半径方向の同次化。** 実数 $\alpha>1$ を整数でないものとして

$$
f_I(v)=\int_0^\infty t^{-\alpha}F_I(tv)\,\frac{dt}{t}
$$

を作ります。$0\le F_I(tv)\le b_{t\|v\|}(s)$ です。$t\downarrow0$ では $-\ln(1-e^{-s/(t\|v\|)})=O(e^{-s/(t\|v\|)})$。$t\to\infty$ では $1-e^{-s/(t\|v\|)}$ が $1/t$ の定数倍の範囲にあるため $b_{t\|v\|}(s)=O(t\ln(2t))$ です。これらは $v$ が有界な集合でも上界として一様に使えます。従って積分は有限で、優収束により連続です。変数を $t'=ct$ と置くと $f_I(cv)=c^\alpha f_I(v)$（$c>0$）です。単調性と角度加法性は積分で保たれ、単位 $v$ で総和は正の定数

$$
C_\alpha=\int_0^\infty t^{-\alpha}b_t(s)\,\frac{dt}{t}
$$

となります。

**細分の近似。** 幅 $h$ の円弧の中心方向を $u_I$ とし $w_I=f_I(u_I)$ と置きます。単位 $v$ について、比 $(n\cdot v)/(n\cdot u_I)$ の最小・最大を $m,M$ とします。$n\cdot u_I>0$ なので方向の単調性から

$$
w_I(m_+)^\alpha\le f_I(v)\le w_I(M_+)^\alpha.
$$

非正の係数では単調性と $f_I(0)=0$ で値が零となることを使っています。$n=u_I\cos\beta+u_I^\perp\sin\beta$、$|\beta|\le h/2$ を代入すると比は $u_I\cdot v+\tan\beta\,u_I^\perp\cdot v$ で、中心での値との誤差は高々 $\tan(h/2)$ です。有界区間上で $x_+^\alpha$ の微分は有界なので

$$
f_I(v)=w_I\big((u_I\cdot v)_+^\alpha+O_\alpha(h)\big).
$$

分割 $\mathcal P$ の最大幅を $\delta$、中心角を $\theta_I$ とします。$v$ の角度を $\theta$ として足せば

$$
C_\alpha=\sum_{I\in\mathcal P}w_I(\cos(\theta-\theta_I))_+^\alpha
+O_\alpha(\delta\sum_I w_I).
$$

**Fourier係数。** 非負整数 $j$ に対して、周期核の係数を

$$
c_j=\int_{-\pi/2}^{\pi/2}\cos^\alpha\theta\cos(j\theta)d\theta
$$

とします。$c_0,c_1>0$ です。$\cos^{\alpha+1}\theta\sin((j+1)\theta)$ の微分を積分すると境界項は零で、

$$
0=\int_{-\pi/2}^{\pi/2}\cos^\alpha\theta
\big((j+1)\cos\theta\cos((j+1)\theta)
-(\alpha+1)\sin\theta\sin((j+1)\theta)\big)d\theta.
$$

微分変数は $\theta$ で、$\alpha,j$ は固定しています。積和公式により

$$
\cos\theta\cos((j+1)\theta)
=\frac{\cos(j\theta)+\cos((j+2)\theta)}2,
$$

$$
\sin\theta\sin((j+1)\theta)
=\frac{\cos(j\theta)-\cos((j+2)\theta)}2.
$$

よって $c_j$ の係数は $((j+1)-(\alpha+1))/2=(j-\alpha)/2$、$c_{j+2}$ の係数は $(j+\alpha+2)/2$ です。従って

$$
(\alpha+j+2)c_{j+2}=(\alpha-j)c_j.
$$

$\alpha$ は非整数なので全 $j\ge0$ で $c_j\ne0$ です。先ほどの総和式を $e^{\mathrm i j\theta}$ 倍して積分すると、核の偶性と変数移動から

$$
c_j\sum_I w_Ie^{\mathrm i j\theta_I}
=2\pi C_\alpha\mathbf 1_{\{j=0\}}+
O_\alpha(\delta\sum_Iw_I).
$$

$j=0$ では小さい $\delta$ に対し誤差の係数を左辺へ移せるので総質量 $\sum w_I$ は有界、極限は $2\pi C_\alpha/c_0$ です。従って $j\ne0$ の係数は0へ向かいます（負の $j$ は共役）。

中心に質量 $w_I$ を置いた測度は三角多項式に対する積分が $(C_\alpha/c_0)d\theta$ の積分へ収束します。[三角多項式の一様稠密性](../../../解析系/FOU/FOU2/index.md#thm-fou2-trigonometric-density)により、連続周期関数も三角多項式で一様近似できます。

具体的には[Fejér核の性質](../../../解析系/FOU/FOU2/index.md#thm-fou2-fejer-kernel-properties)を利用し、核

$$
K_m(\theta)=\frac1m\left|\sum_{k=0}^{m-1}e^{\mathrm i k\theta}\right|^2
$$

の正規化畳み込みを使うと、核は非負で積分 $2\pi$、原点から離れた角度では幾何級数の有限和を評価すると $O(1/m)$ となり、連続関数の一様連続性で一様収束します。

質量の有界性で一様近似に伴う積分の差も抑えられるため、全連続関数に対する積分が収束します。

固定した円弧 $J$ の端点を分割点に含む分割を選び、$J$ の内部だけで細分式を足します。極限の一様角度測度は端点に質量を持ちません。端点付近の小弧で連続な上下近似をすれば、$J$ 上の積分へ収束すると分かります。よって

$$
f_J(v)=\frac{C_\alpha}{c_0}\int_J (n\cdot v)_+^\alpha d\theta
$$

が単位 $v$ に対して一意に決まります。

**半径の復元。** 二つの候補の差を $H(t)=F_J(tv)-\widehat F_J(tv)$ とします。上で得た全ての非整数 $\alpha>1$ に対し $\int_0^\infty t^{-\alpha}H(t)dt/t=0$ です。

同じ積分を複素数 $z$（$\operatorname{Re}z>1$）で考えると正則になります。実際、小さな近傍で実部を上下から固定し、先ほどの両端の上界に $|\ln t|$ の冪を掛けても可積分なので局所的な指数の冪級数を項別積分できます。

実軸上で零点が集積するため[零点の孤立性・恒等定理](../../../解析系/CA/CA3/index.md#thm-ca3-isolated-zeros-identity)から全半平面で零です。

$\gamma>1$ を固定し $t=e^x$（$dt/t=dx$）、$z=\gamma+\mathrm i y$ と置きます。すると

$$
0=\int_{\mathbb R}e^{-\gamma x}H(e^x)e^{-\mathrm i yx}dx
$$

となり、連続可積分関数 $e^{-\gamma x}H(e^x)$ のFourier変換は全ての実周波数 $y$ で零です。この関数は両端で0へ向かい有界でもあります。

[Fourier反転定理](../../../解析系/FOU/FOU3/index.md#thm-fou3-inversion)の仮定を満たします（元の関数は連続かつ可積分で、変換は零関数なので可積分です）。

一意性は直接、分散 $\epsilon^2$ のGauss密度との畳み込みを考えると確認できます。[GaussianのFourier変換](../../../解析系/FOU/FOU3/index.md#lem-fou3-gaussian-transform)より、その密度は $\exp(-\epsilon^2y^2/2)$ の逆Fourier積分で表せるので、積分順序交換で畳み込みは零です。

$\epsilon\downarrow0$ で密度の質量は原点の任意の近傍へ集中し、連続性と有界性により畳み込みは元の関数へ点ごとに収束します。従って $H=0$ です。$v=0$ の容量も総和が0なので一意です。
<!-- proof-end -->

この議論で非整数の次数を選ぶことが重要です。例えば $\alpha=2$ では漸化式から $c_4=0$ となり、対応する角度成分はこの一回の積分変換では識別できません。

<a id="thm-atx15-bose-law"></a>

<!-- formal-statement-start -->
> **定理（Bose則）**
>
> 局所極限系で固定地点 $A,B$、減衰尺度 $s>0$ およびsector $I$ に対し、床 $A$ で測るqueryの容量はBose測度によって

$$
|Q_A(B,s)|_A
=\int_{\arg\xi\in I}(\xi\cdot(B-A)-s)_+\,d\nu(\xi)
$$

> と表される。
<!-- formal-statement-end -->

### 証明の見取り図

測度による候補と実際のquery容量を同じ一意性補題に入れます。

<!-- proof-start -->
### 証明

測度による候補の全円周積分は第3節の射影尾の計算で $b_{\|B-A\|}(s)$ です。非負で有限、固定半直線は零測度なので角度細分に加法的です。地点差の凸関数の積分であり有限なので連続です。各方向の射影が増えれば被積分関数は増えるため単調性も成立します。

query側は[平行移動欠損公式](../ATX10/index.md#lem-atx10-probe-translation-defect)で $A=0,B=v$ としてよく、[角度加法性](../ATX10/index.md#thm-atx10-probe-angular-additivity)と[局所極限の総容量](#prop-atx15-total)で加法性と総和を得ます。[queryの補間](#lem-atx15-interpolation)を $F=T_0$ に適用すると容量は連続、[queryの演算則](#prop-atx15-query-rules)の(5)で方向単調性を得ます。従って[角度別容量の一意性](#lem-atx15-angular-uniqueness)で両者は一致します。
<!-- proof-end -->

## 5. 運動量半径の座標と原点付近の対数測度

地点の高さを変えることと減衰尺度を変えることを別々に扱いたいので、平面運動量 $\xi$ の縦成分を使います。$e$ を縦方向の単位ベクトル、$n$ を $\xi$ の単位方向とします。[角度質量と正規化方向](../ATX10/index.md#def-atx10-probe-angular-mass)を用います。

<a id="def-atx15-momentum-measure"></a>

<!-- formal-statement-start -->
> **定義（運動量半径と容量測度）**
>
> $n\cdot e>0$ を満たす半平面で

$$
n'=\frac{n}{n\cdot e},\qquad
r=\xi\cdot e,\qquad \xi=rn',\qquad
d\mu=r\,d\nu,\qquad d\omega(n)=\frac{n\cdot e}{2}d\theta.
$$

> $r>0$ を運動量半径、$\mu$ を容量測度とする。$\|\xi\|$ はEuclid長であり $r$ とは区別する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx15-momentum-measure -->
**定義の確認**。$e=(0,1)$、$\xi=(3,4)$ なら $n=(3/5,4/5)$、$n'=(3/4,1)$、$r=4$ です。$rn'=(3,4)$ で元に戻り、Euclid長は5です。重み $r$ は正なので $\mu$ は非負測度です。$A=0,B=2e,s=3$ なら $\xi\cdot B-s=5$、$\mu$ に関する被積分関数は $5/4=2-3/4$ です。
<!-- definition-example-end -->

[Bose則](#thm-atx15-bose-law)の正部分から $r>0$ を括ると

$$
|Q_A(B,s)|_A=\int_{\arg\xi\in I}
 (n'\cdot B-s/r-n'\cdot A)_+\,d\mu.
$$

縦位置 $A=ae,B=be$ では 床からの正の超過温度は $(b-a-s/r)_+$ になります。例えば $b-a=2,s=3$ なら $r>3/2$ でのみ正です。

<a id="lem-atx15-log-density"></a>

<!-- formal-statement-start -->
> **補題（小半径での対数密度）**
>
> 容量測度は次の形を持つ。

$$
d\mu=\phi(\|\xi\|)\,d\omega(n)\frac{dr}{r}.
$$

> 関数 $\phi:[0,\infty)\to(0,\infty)$ は連続で $\phi(0)=1$、無限遠で指数的に減衰する。特に全上半平面で $\mu\{r\ge r_0\}<\infty$（$r_0>0$）である。
<!-- formal-statement-end -->

### 証明の見取り図

球面方向の平面への射影長を条件として、半径密度を求めます。その密度の小半径の発散を重み $r$ が一次数だけ相殺します。

<!-- proof-start -->
### 証明

球面の法線座標を $Z$ とすると $Z$ は $[-1,1]$ で一様、平面射影長 $a=\sqrt{1-Z^2}$ です。その平均は

$$
\mathbb E a=\frac12\int_{-1}^{1}\sqrt{1-z^2}\,dz=\frac{\pi}{4}.
$$

平面角度は一様で $a$ と独立です。ここで $a$ は球面方向の射影長であり、前節の地点や床の記号ではありません。

$a>0$ と整数 $m\ge1$ を固定して長さの変数 $t$ を $y=at/m$ に変換します。逆変換とその微分は

$$
t=\frac{my}{a},\qquad \frac{dt}{dy}=\frac ma
$$

です。

長さ密度 $te^{-t}$ にこの正の変換係数を掛けると、$X/m$ のEuclid長 $y>0$ の条件付き密度は

$$
\frac{my}{a}e^{-my/a}\frac ma
=\left(\frac ma\right)^2y e^{-my/a}
$$

です。従って角度一様確率測度に掛かる $\nu$ の半径密度は

$$
2\sum_{m\ge1}\mathbb E[(m/a)^2y e^{-my/a}]
 =\pi y^{-2}\phi(y),
$$

$$
\phi(y)=\frac2\pi\mathbb E[a g(y/a)],\qquad
g(t)=t^3\sum_{m\ge1}m^2e^{-mt}.
$$

級数は非負なので期待値と和を交換できます。実際、$g(y/a)=(y/a)^3\sum_{m\ge1}m^2e^{-my/a}$ を代入すると、$2\mathbb E[a g(y/a)]/y^2$ は上の半径密度と一致します。

ここからは $g$ の引数 $t>0$ を動かし、$q=e^{-t}\in(0,1)$ とします。べき級数を変数 $q$ で項別微分できる範囲内で作用素 $q\,d/dq$ を二回適用すると

$$
q\frac{d}{dq}\frac{q}{1-q}=\frac{q}{(1-q)^2},
$$

$$
q\frac{d}{dq}\frac{q}{(1-q)^2}
=\frac{q}{(1-q)^2}+\frac{2q^2}{(1-q)^3}
=\frac{q(1+q)}{(1-q)^3}.
$$

各単項式 $q^m$ は二回の作用で $m^2q^m$ になるので

$$
g(t)=t^3\frac{e^{-t}(1+e^{-t})}{(1-e^{-t})^3}.
$$

$t\downarrow0$ で $(1-e^{-t})/t\to1$ なので $g(t)\to2$。$t\ge1$ で $g(t)\le Ct^3e^{-t}\le C'e^{-t/2}$ と評価できます。従って $g$ は有界連続、$0<a\le1$ がほとんど確実なので優収束により $\phi$ も連続です。

$$
\phi(0)=\frac2\pi\cdot2\mathbb E a=1.
$$

$y\ge1$ では $y/a\ge y$ により $\phi(y)\le (2/\pi) C'e^{-y/2}\mathbb E a$。また $g$ の正値性から $\phi$ は正です。角度確率の密度 $d\theta/(2\pi)$ を入れ、$c=n\cdot e>0$ と書いて $y=r/c,dy=dr/c$ を使うと

$$
r\,\pi y^{-2}\phi(y)\,dy\,\frac{d\theta}{2\pi}
=\phi(r/c)\frac{c}{2}d\theta\,\frac{dr}{r}.
$$

これは主張の測度です。$r\ge r_0$ で $y\ge r$ だから、有限区間では $\phi$ の有界性、無限遠では指数上界により $\int_{r_0}^{\infty}\phi(r/c)dr/r$ は角度によらず有限な上界を持ちます。$\omega$ の全上半円質量は1なので尾の有限性が従います。
<!-- proof-end -->

固定sector $I$ は開上半円に内接する閉弧なので $c=n\cdot e$ の最小値は正です。$\rho>1$ を固定して $\delta<r<\rho\delta$ とすれば $y=r/c$ は一様に0へ向かいます。従って

$$
\lim_{\delta\downarrow0}
\mu\{\arg\xi\in I,\ \delta<r<\rho\delta\}
=\omega(I)\ln\rho.
$$

原点付近では半径の差でなく比が質量を決めます。

固定された $q$ 個の互いに剰余で異なる元を自由に動く新変数を床0でtapし、$e$ へ送る冪の増分 $C_s$ を考えます。新変数のtap費用は $\omega(I)\ln q$ です。[容量上界](../ATX8/index.md#prop-atx8-probe-capacity-bound)と[queryの演算則](#prop-atx15-query-rules)の(4)から

$$
\omega(I)\ln q-(q-1)s\le C_s
\le\min\{\omega(I)\ln q,|Q_0(e,s)|_0\}.
$$

上界では $e$ のtapが冪を作れること、下界では冪からtapに戻る追加費用が $(q-1)s$ 以下であることを使いました。従って固定有限アルファベットでは $s\downarrow0$ でtap費用へ収束します。環の全元を動かすqueryの容量と、固定アルファベットでの増分を混同しないようにします。

## 演習

<a id="ex-atx15-a01"></a>

### ATX15-A01

- Level: A

**問題**

$p=5$ とし、$d_1,d_2$ の付値を2,3、精度を7とする。非負整数 $i,j$ に対し $d_1^id_2^j$ が精度だけから零と分かる条件と、残り得る指数を列挙してください。

<!-- solution-start -->
**詳細解答**

[局所極限系](#def-atx15-local-system)で付値は $2i+3j$、零になる条件は $2i+3j\ge7$ です。$j=0$ で $i=0,1,2,3$、$j=1$ で $i=0,1$、$j=2$ で $i=0$ が残ります。$j\ge3$ では付値9以上です。計7単項式ですが、これらが線形独立であるとは主張していません。
<!-- solution-end -->

<a id="ex-atx15-a02"></a>

### ATX15-A02

- Level: A

**問題**

$d=1,s=\ln 2,k_N=3,N=\ln4$ に相当する有限精度での総容量の誤差上界を求めてください。

<!-- solution-start -->
**詳細解答**

[総容量の証明](#prop-atx15-total)の有限精度評価を使います。$e^{-3s}=1/8$、$e^{-(s+N)}=1/8$ なので両項は $\ln(8/7)$。従って総誤差は高々 $2\ln(8/7)$ です。ここではATX14の実数精度の有限環評価を用いており、整数添字の極限を計算しているわけではありません。
<!-- solution-end -->

<a id="ex-atx15-a03"></a>

### ATX15-A03

- Level: A

**問題**

尺度 $2$ と $4$ で読んだ二つの入力の積を読み、さらに付値 $3$ のスカラーを乗じた積に尺度1でqueryを適用するとき、元の積上でどの尺度に等しいか求めてください。尺度6の積の供給から尺度4の供給が従うかも答えてください。

<!-- solution-start -->
**詳細解答**

[queryの演算則](#prop-atx15-query-rules)の(3)で積は尺度 $2+4=6$ で供給されます。(2)で付値3の乗法の尺度1の引き戻しは尺度 $1+3=4$ です。尺度を増やすなら冪の第 $i$ 成分に整元の $i$ 冪を掛ければ無料ですが、6から4へは負付値の因子が必要になるため一般には供給を導けません。実際距離が正の全円周容量は $b_d(4)>b_d(6)$ です。
<!-- solution-end -->

<a id="ex-atx15-a04"></a>

### ATX15-A04

- Level: A

**問題**

$e=(0,1),\xi=(5,12)$ とする。$r,n',\|\xi\|$ を求め、$A=e,B=3e,s=6$ の温度差を求めてください。

<!-- solution-start -->
**詳細解答**

[運動量半径](#def-atx15-momentum-measure)より $r=12,\|\xi\|=13,n=(5/13,12/13),n'=(5/12,1)$。温度差は $3-1-6/12=3/2>0$。元の正部分も $\xi\cdot(2e)-6=18$ で、$18/12=3/2$ と一致します。
<!-- solution-end -->

<a id="ex-atx15-b01"></a>

### ATX15-B01

- Level: B

**問題**

単位方向 $w$ に対してBose測度の $\xi\cdot w>\ln3$ の質量を直接求め、距離2、尺度 $2\ln3$ の全方向の容量を導いてください。

<!-- solution-start -->
**詳細解答**

[Bose測度](#def-atx15-bose)の各項は、射影の密度 $e^{-|x|}/2$ から $2P(X\cdot w>m\ln3)=3^{-m}$。和は $\sum_{m\ge1}3^{-m}=1/2$。距離2では正部分を $2(\xi\cdot w-\ln3)_+$ と書けます。尾積分より $2\int_{\ln3}^\infty (e^z-1)^{-1}dz=-2\ln(1-1/3)=2\ln(3/2)$ となり、[総容量](#prop-atx15-total)の式とも一致します。
<!-- solution-end -->

<a id="ex-atx15-b02"></a>

### ATX15-B02

- Level: B

**問題**

[角度別容量の一意性](#lem-atx15-angular-uniqueness)で $\alpha=3/2$ としたとき $c_2/c_0,c_4/c_0,c_3/c_1$ を求め、非整数条件が必要な理由を説明してください。

<!-- solution-start -->
**詳細解答**

漸化式 $(\alpha+j+2)c_{j+2}=(\alpha-j)c_j$ に $j=0$ を入れると $c_2/c_0=(3/2)/(7/2)=3/7$。$j=2$ では $c_4/c_2=(-1/2)/(11/2)=-1/11$、従って $c_4/c_0=-3/77$。$j=1$ では $c_3/c_1=(1/2)/(9/2)=1/9$ です。$\alpha$ が整数だと $j=\alpha$ で分子が0となり、その次の係数が零になってこの固定次数の角度核だけでは対応する角度成分を復元できません。これは一意性の証明で非整数次数を選ぶ理由であり、元の関数族の一意性が失われるという主張ではありません。
<!-- solution-end -->

<a id="ex-atx15-b03"></a>

### ATX15-B03

- Level: B

**問題**

$e=(0,1)$、円弧 $I=[\pi/6,5\pi/6]$ とする。$r$ の区間 $(\delta,4\delta)$ の容量測度の極限を求め、円弧が開上半円の内部にあることをどこで使うか説明してください。

<!-- solution-start -->
**詳細解答**

[対数密度](#lem-atx15-log-density)で $c=\sin\theta$、$\min_I c=1/2$ なので $\|\xi\|=r/c\le8\delta$。$\phi(0)=1$ と連続性から区間内で一様に1へ近づきます。角度質量は $\omega(I)=\tfrac12[-\cos\theta]_{\pi/6}^{5\pi/6}=\sqrt3/2$、半径積分は $\int_\delta^{4\delta}dr/r=\ln4$。極限は $(\sqrt3/2)\ln4$。下限 $c>0$ はこの一様近似の根拠です。
<!-- solution-end -->

<a id="ex-atx15-c01"></a>

### ATX15-C01

- Level: C

**問題**

固定sectorで $\omega(I)=1/2$、剰余の異なる4ラベルを自由に動く新変数を床0だけでtapしている。尺度 $s$ の冪を $e$ に送る。追加tap費用の上界と、冪の増分がtap費用から0.01以内となる十分条件を求めてください。また全環queryの容量と固定ラベルの費用が異なる理由を述べてください。

<!-- solution-start -->
**詳細解答**

[queryの演算則](#prop-atx15-query-rules)の(4)で追加tap費用は $(4-1)s=3s$ 以下です。新変数のtap費用は $(1/2)\ln4=\ln2$。冪はtapから無料で作れるため $C_s\le\ln2$、逆に冪の後にtapを作ると $\ln2\le C_s+3s$ なので $0\le\ln2-C_s\le3s$。従って $0<s\le1/300$ が十分です。全環queryは全てのportを動かした最大増分で、環の大きさは精度とともに増えます。固定4ラベルの増分はそれ以下ですが、尺度を下げる際の有限ラベル数に依存する誤差 $3s$ は全環へ一様には使えません。[Bose則](#thm-atx15-bose-law)の全環容量と区別する理由です。
<!-- solution-end -->

次講では、同じ値に複数のqueryを付着するときの結合と最大下界を、運動量半径ごとの温度の最大・最小によって計算します。
