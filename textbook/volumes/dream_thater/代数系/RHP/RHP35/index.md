# RHP35 同一許容データと鎖のブロック長

<!-- definition-example-audit: strict -->

## 1. 節点を離すだけでは足りない

[RHP30の共通刻みの節点の合同調整](../RHP30/index.md#prop-rhp30-nodes)では、各埋め込みに割り当てる整数節点を同じ刻みで並べ、全節点の合同を一度に成立させた。一方、[RHP12の軌道別改善による鎖の整除性](../RHP12/index.md#thm-rhp12-chain-gain)では、各段の局所評価と交換式を合成した。両方を使うには、節点、重み、係数体、格子、写像が同じ構成に属する必要がある。

例えば二つの候補 $A,B$ があり、$A$ は合同条件だけを満たし、$B$ は長さ条件だけを満たすとする。二条件を満たす候補がそれぞれ存在しても、両方を満たす候補は存在しない。この問題を避けるため、先にパラメータの選択順を固定し、同じ候補に課される条件を整理する。

## 2. 許容性と量化順

固定定数の組を $C$、補助パラメータの指数を $c_D,c_h$、大きな実数尺度を $x$ とする。算術的対象の組 $D$ と、その尺度・サイズ情報 $L$ を一緒に扱う。$D$ を変えると $L$ の意味も変わるので、組 $(D,L)$ に対して条件を述べる。

ここでは具体的な体や格子を指定する前に、候補の集合と、その中で規格・条件を満たす部分集合を取り扱う。候補を $d$ と書き、算術的な構成では $d=(D,L)$ に対応させる。条件 $Q_i$ は候補ごとに真または偽を返す文であり、添字 $i$ は条件の番号である。候補を動かさずにすべての条件を確かめる。

<a id="def-rhp35-admissible"></a>

<!-- formal-statement-start -->
> **定義（同一許容データ）**
>
> 固定した尺度・定数の下で候補集合を $\mathcal U$、共通の前提を満たす部分集合を $\mathcal V\subseteq\mathcal U$ とする。正整数 $s$ と候補 $d$ 上の条件 $Q_1,\ldots,Q_s$ を考える。$d\in\mathcal V$ であって、すべての $i=1,\ldots,s$ に対して $Q_i(d)$ が成立するものを、これらの条件に対する同一許容データとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp35-admissible -->
**定義の確認**

候補集合と共通の前提を満たす部分集合を

$$
\mathcal U=\{1,2,3,4\},\qquad
\mathcal V=\{2,3,4\}
$$

とする。条件の個数は $s=2$ とし、$Q_1(d)$ は「偶数」、$Q_2(d)$ は「3以上」とする。

| 候補 | 共通の前提を満たすか | 偶数か | 3以上か |
|---|---|---|---|
| 1 | いいえ | いいえ | いいえ |
| 2 | はい | はい | いいえ |
| 3 | はい | いいえ | はい |
| 4 | はい | はい | はい |

定義の三つの判定列がすべて「はい」の行を残すことは、次の共通部分を取ることに等しい。

$$
\mathcal V\cap\{d\in\mathcal U:Q_1(d)\}
\cap\{d\in\mathcal U:Q_2(d)\}
=\{2,3,4\}\cap\{2,4\}\cap\{3,4\}
=\{4\}.
$$

4だけが部分集合への所属と二条件のすべてを満たす。従って同一許容データの集合は $\{4\}$ である。共通の前提を強めて $\mathcal V=\{2,3\}$ とすると、各条件を満たす候補は個別には存在するが、両条件を満たす候補は存在しない。
<!-- definition-example-end -->

原版の [SzRowとVal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean) は、存在と条件付きの一様評価を区別する。正確には、$0<\epsilon<1/52$ と標準定数 $C$（原版の述語 Std を満たすもの）を先に固定した後、

$$
\exists a\ \forall c_D\ge a\ \exists b\ \forall c_h\ge b\
\exists X\ \forall(D,L)
$$

という順で、$L$ の尺度が $x\ge X$、精度が $\epsilon$、かつ Val が成り立つなら $Q(C,D,L)$ が成立する。$a$ は固定定数に、$b$ はさらに $c_D$ に、$X$ はさらに $c_h$ に依存してよい。しかし $X$ を個々の $(D,L)$ に応じて取り直してはいけない。

Val は階数、補助数体、節点、対数微分の上界、尺度の等式等を含む述語である。ここで $Q(C,D,L)$ は固定定数と候補に対する結論の条件、SzRow は上の量化順でこの条件を保証する述語を表す。Std と Val の全条件はリンク先の定義を入力として扱う。SzRow は Val を満たす候補の存在そのものを主張していない。候補が空でも条件文は成立する。

<a id="prop-rhp35-uniform-conjunction"></a>

<!-- formal-statement-start -->
> **命題（共通閾値による条件の結合）**
>
> 正整数 $s$ と固定定数を取る。各 $i=1,\ldots,s$ の条件 $Q_i$ について、実数の閾値が次の順で存在するとする。

$$
\exists a_i\ \forall c_D\ge a_i\ \exists b_i(c_D)\
\forall c_h\ge b_i(c_D)\ \exists X_i(c_D,c_h).
$$

> それぞれの閾値について、尺度 $x\ge X_i(c_D,c_h)$ の任意の共通の許容候補 $d$ で $Q_i(d)$ が成立すると仮定する。このとき同じ量化順で全条件の連言を保証できる。
<!-- formal-statement-end -->

### 証明の見取り図

有限個の条件に対して最大の閾値を採用する。ただし、次の閾値は先の指数を共通に選んだ後で決める。各最大値は条件番号 $1\le i\le s$ を動かして取る。

<!-- proof-start -->
### 証明

$a=\max_i a_i$ と置く。任意の $c_D\ge a$ を固定すると、すべての $i$ で $c_D\ge a_i$ なので $b_i(c_D)$ を選べる。$b=\max_i b_i(c_D)$ と置く。

任意の $c_h\ge b$ を固定すると $c_h\ge b_i(c_D)$ であるから、すべての $X_i(c_D,c_h)$ を選べる。$X=\max_i X_i(c_D,c_h)$ とする。

$x\ge X$ の共通の許容候補 $d$ を任意に取る。各 $i$ について $x\ge X_i(c_D,c_h)$ なので仮定から $Q_i(d)$ が成立する。候補 $d$ は取り直していない。従って全条件の連言が成立する。
<!-- proof-end -->

これは原版の [SzRow.and と SzRow.imp](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SzRowAndImp.lean) の最大値による証明の内容である。例えば $a_1=2,a_2=5$、$b_1=c_D+1,b_2=2c_D$ なら $c_D=5$ を選んだ時点で $b=\max(6,10)=10$ になる。先に $b_1(2)=3$ を計算して固定してはいけない。

## 3. 四つのブロック長条件

$x\ge6$ とする。$T$ は切断・消失に使う次数尺度、$t$ は切断次数、$P$ は精度側の多項式量、$Y$ は階数から作る次数量、$f,m,k$ は階数に関わる量、$N$ は空間のサイズ量、$c$ は固定高さ定数とする。以下では非負実数として扱い、$m\ge1$ とする。

節点幅を $h$ とすると、原版の四条件は、次の四つの要求量をすべて $h$ 以下にすることである。

$$
\begin{aligned}
F_1&=4T^2+2t,\\
F_2&=PYfm^2NT,\\
F_3&=P(fmk)^3k/m,\\
F_4&=cTNf^2m^2kYP.
\end{aligned}
$$

原版の [szRow_nodeGap_blockLength](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SzRowNodeGapBlockLength.lean) では次の対応である。

| 本講 | 原版 |
|---|---|
| $T,t$ | TOv L.sc, D.R.t |
| $P$ | C.T.CP と zBase L の12乗の積（Std の下） |
| $Y$ | D.R.f と D.R.r choose 2 の積 |
| $f,m,k,N$ | D.R.f, D.R.m, D.R.k, D.R.N D.R.m |
| $c,h$ | C.T.ChT, h0 L |

例えば $m=2,f=3,k=4,P=5$ とし、$T=t=1$ とする。四条件のうち第一・第三の要求量を比較すると、

$$
\begin{aligned}
F_1&=4+2=6,\\
F_3&=5(3\cdot2\cdot4)^3\cdot4/2\\
&=5\cdot13824\cdot2=138240.
\end{aligned}
$$

第一条件だけ見て $h=6$ とすることはできない。

<a id="prop-rhp35-block-bounds"></a>

<!-- formal-statement-start -->
> **命題（四つのブロック長の多項式評価）**
>
> $x\ge6$、$T,t,P,Y,f,N,k,c\ge0$、$m\ge1$ とする。次の上界を仮定する。
>
$$
\begin{aligned}
T&\le x^{378},&t&\le x^{401},&P&\le x^{85},\\
Y&\le x^{12},&f&\le x^3,&m&\le x,\\
N&\le x^{402},&k&\le x^5,&c&\le x.
\end{aligned}
$$
>
> このとき
>
$$
\begin{aligned}
4T^2+2t&\le x^{757},\\
PYfm^2NT&\le x^{882},\\
P(fmk)^3k/m&\le x^{117},\\
cTNf^2m^2kYP&\le x^{891}.
\end{aligned}
$$
>
> 特に $h\ge x^{1000}$ なら四つとも $h$ 以下である。
<!-- formal-statement-end -->

### 証明の見取り図

非負量の積は各因子を上界で置き換えられる。第一式は和の係数6を一冪に吸収し、第三式は $m\ge1$ を用いて分母を除く。

<!-- proof-start -->
### 証明

$T^2\le x^{756}$、$t\le x^{401}\le x^{756}$ だから

$$
4T^2+2t\le6x^{756}\le x^{757}.
$$

第二式については

$$
\begin{aligned}
PYfm^2NT
&\le x^{85}x^{12}x^3x^2x^{402}x^{378}\\
&=x^{85+12+3+2+402+378}=x^{882}.
\end{aligned}
$$

第三式では $1/m\le1$ かつ分子が非負であるから

$$
\begin{aligned}
P(fmk)^3k/m
&\le P(fmk)^3k\\
&\le x^{85}(x^3 x x^5)^3 x^5\\
&=x^{85+27+5}=x^{117}.
\end{aligned}
$$

最後に

$$
\begin{aligned}
cTNf^2m^2kYP
&\le x x^{378}x^{402}x^6x^2x^5x^{12}x^{85}\\
&=x^{1+378+402+6+2+5+12+85}=x^{891}.
\end{aligned}
$$

$x\ge6>1$ より四つの冪はいずれも $x^{1000}$ 以下である。
<!-- proof-end -->

この命題は原版の nodeGap_blockLength_poly の非負量の場合を再現したものである。数値上はここで得た四上界の最大指数891でも十分だが、原版はこの補題で1000を採用している。891を構成全体の新しい閾値と宣言することはできない。

原版での上界の一部も確かめる。$\lceil y\rceil$ は $y$ 以上の最小整数である。$T=\lceil x^{377}\rceil$ だから、$x\ge6$ なら

$$
T\le x^{377}+1\le2x^{377}\le x^{378}.
$$

Std で指数12が固定され、$0\le z\le x^7$、$0\le C_P\le x$ が成立すれば

$$
P=C_Pz^{12}\le x(x^7)^{12}=x^{85}.
$$

この二式以外の階数・次数の上界も、同じ Val の階数情報に適用する必要がある。上界の使用は候補の存在証明ではない。

## 4. 402、755、1000を区別する

[RHP30の節点の合同調整](../RHP30/index.md#prop-rhp30-nodes)の後のブロック長比較に戻る。この節では RHP30 の $T_O,t_r,h_0$ をそれぞれ $T,t,h$ と書く。$t=O(x^{399.625})$ とは、固定定数 $K>0$ と尺度閾値が存在して、それ以降の $x$ で $|t|\le Kx^{399.625}$ となることを表す。切断次数は非負なので絶対値を外せる。$h=2\lceil x^{c_h}\rceil$ とする。

<a id="prop-rhp35-first-gap"></a>

<!-- formal-statement-start -->
> **命題（第一条件の指数境界）**
>
> $x\ge2$、$T=\lceil x^{377}\rceil$、$0\le t\le Kx^{399.625}$ とし、$K>0$ は固定定数とする。固定実数 $c_h$ に対して $h=2\lceil x^{c_h}\rceil$ とする。
>
> $c_h\le754$ なら $4T^2+2t>h$ である。$c_h>754$ なら十分大きな $x$ に対して $4T^2+2t\le h$ である。
<!-- formal-statement-end -->

### 証明の見取り図

第一条件を支配する項は $4T^2$ であり、その冪は754である。指数が一致しても係数4と2の違いが残る。

<!-- proof-start -->
### 証明

$c_h\le754$ なら $h\le2x^{754}+2$。一方 $T\ge x^{377}$、$t\ge0$ だから

$$
4T^2+2t\ge4x^{754}>2x^{754}+2\ge h,
$$

ここで厳密不等号は $x^{754}>1$ による。

$c_h>754$ なら $h\ge2x^{c_h}$ なので

$$
\begin{aligned}
\frac{4T^2+2t}{h}
&\le\frac{4(x^{377}+1)^2+2Kx^{399.625}}{2x^{c_h}}\\
&=2x^{754-c_h}+4x^{377-c_h}\\
&\quad+2x^{-c_h}+Kx^{399.625-c_h}.
\end{aligned}
$$

四指数はすべて負なので右辺は0へ収束する。従って十分大きな $x$ では比は1以下となる。
<!-- proof-end -->

RHP30の合同調整で採用した402では第一条件を満たさない。整数指数なら755が第一条件に関する最小の候補である。しかし第二・第四式には、第一式に現れない量が含まれる。[四つのブロック長の多項式評価](#prop-rhp35-block-bounds)の仮定だけでも第四式には891という上界が現れる。

Adriazola の [固定版の研究状況](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/JustRH/RESEARCH_STATUS.md) は、Remark 7.1 の指数修正と Part II の仮定の検証を別の問題としている。第一条件の修正を Part II の成立と同一視しない。

## 5. HCValの節点を同じデータで扱う

原版 [HCVal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean) は、$D$ に付随する埋め込みラベル $\tau$ と、各位置の重みを指定する。

ここで $x>1$、$c_D,c_h$ は実数、$k\ge2,m\ge1$ は整数とし、次の尺度を使う。

$$
\Delta=\lceil x^{c_D}\rceil,\qquad
h=2\lceil x^{c_h}\rceil.
$$

Lean の Fin は指定された個数の0始まりの整数添字を表すので、本節の $j$ は $0\le j<m$ とする。$B_\tau$ はラベル $\tau$ ごとの整数の初期値である。$h$ は正の偶整数なので、半刻み $h/2$ も整数になる。

$$
b_{\tau,j}=B_\tau+jh,\qquad
e_{\tau,j}=B_\tau+(j+1/2)h.
$$

他の重み $v_{\tau,i}$ についても、位置番号 $0\le i<k-1$ で

$$
v_{\tau,i}=(k-2-i)4\Delta
$$

を要求する。$v$ は $k-1$ 個、別の重み $u_{\tau,i}$ は $k$ 個の位置を持つ。top・thick・thin は埋め込みの分類である。RHP30 §8 では top を選択集合の埋め込み、thick を別の符号座標で選んだ部分集合の埋め込み、thin を残りとして扱った。ここでは原版 HCVal の各分類を所与とする。top でないラベルに対して最初と最後の $u$ を

$$
u_{\tau,0}=(k-2+k)4\Delta+1/2,\qquad
u_{\tau,k-1}=-1/2
$$

とする。$B_\tau$ も自由ではない。次の表の $b_T$ は top に対応して選ばれた整数である。$b,b',w''$ は原版の尺度データが定める実数として所与とする。$\lfloor y\rfloor$ は $y$ 以下の最大整数である。

| ラベル | 原版の初期値の条件 |
|---|---|
| top | 対応する $b_T+\lfloor b'/x\rfloor$ |
| thick | $\lceil b\rceil$ 以上、そこから体の捩れ単数群の位数未満の範囲 |
| thin | 指定値 $\lceil w''\rceil$ |

さらに各 $j$ で原版の MUQ という埋め込みと重みの条件を課す（ここではその述語を追加の入力として扱う）。

Val には鎖の全幅を与えるサイズ量 $\eta_{\rm Sz}$ の等式も含まれる。

$$
\eta_{\rm Sz}=mh.
$$

$h$ を変更すると、全幅と全節点を一緒に更新し、他の条件も新データで確認しなければならない。

例えば $k=3,m=2,\Delta=2,h=6,B_\tau=10$ なら

$$
(v_{\tau,0},v_{\tau,1})=(8,0),\quad
(b_{\tau,0},b_{\tau,1})=(10,16),\quad
(e_{\tau,0},e_{\tau,1})=(13,19).
$$

非topなら $u_{\tau,0}=4\cdot8+1/2=32.5$、$u_{\tau,2}=-0.5$ である。$h$ を8に変えると $b=(10,18)$、$e=(14,22)$、$\eta_{\rm Sz}=16$ となる。旧データの $\eta_{\rm Sz}=12$ は使えない。

合同の計算には [共通刻みの節点の合同調整](../RHP30/index.md#prop-rhp30-nodes) を適用できる。RHP30 の1始まりの添字を $q=j+1$ と置くと、その節点 $B_\tau+(q-1/2)h$ は本節の $e_{\tau,j}$ と一致する（本節の重み $v_{\tau,i}$ ではない）。

具体的に法 $w=8$、二ラベルの係数を $3,5$、初期値を $1,2$、$h=6$ とする。両係数は法8の単元で、和は8、刻みは正の偶整数である。最初の節点は $4,5$ なので、第一初期値の補正を $u$ とすると

$$
\begin{aligned}
3\cdot4+5\cdot5&=37\equiv5\pmod8,\\
37+3u&\equiv0\pmod8,\\
3u&\equiv3\pmod8.
\end{aligned}
$$

$3\cdot3\equiv1\pmod8$ だから $u=1$ が範囲 $0\le u<8$ の解である。補正後の和は40、位置 $j$ の和は $40+48j$ で、どちらの項も8の倍数である。

ただし、この操作が HCVal に許されるには、動かすラベルの初期値の範囲にも収まらなければならない。例えば第一初期値が thin の指定値1で固定されていたなら、2への変更は許されない。この合同模型が原版 MUQ の全条件と同値であるとは主張しない。原版の各ラベルの選択・合同・存在はまとめて確認する必要がある。

## 6. 鎖全体への伝播と共通の格子

ブロック長を確保する理由は、各段で同じ重みと格子を使って評価を比較するためである。原版の szRow_blockLengthParams は、四条件だけでなく、窓・階数・補助量の評価を SzRow の連言で結合した後、同じ $D,L$ に対する ParamsT を構成する。四条件の証明が ParamsT の全フィールドを単独で与えるわけではない。

Liu の [2026年12月1日版](https://arxiv.org/abs/2611.38136v2) §4.4では二つのレベル素数と指標を先に固定し、その後に追加の法、係数埋め込み、周期テストを扱う。§5では一つの持ち上げの族で格子を比較し、§7.3–7.4ではその族の射影・平行移動と点ごとの評価をつなぐ。原版 HCVal のデータと Liu の族のデータが自動的に同じであるとは限らないため、それぞれの構成の内部で同一性を確認する。

小模型で同一性が必要になる箇所を調べる。素数 $p$ を固定する。$\mathbb Q_p$ は $p$ 進数体、$\mathbb Z_p$ はその整数環である。RHP12 §2 と [RHP11の反復theta持ち上げ](../RHP11/index.md#def-rhp11-repeat-lift) の整数加群の設定を用いる。

格子 $H_j$ は有限次元 $\mathbb Q_p$ 空間 $V_j$ を張る有限生成 $\mathbb Z_p$ 部分加群である。整数 $n$ に対して格子のスカラー倍を

$$
p^nH_j=\{p^nv:v\in H_j\}
$$

と書く。$A_j:V_{j-1}\to V_j$ は $\mathbb Q_p$ 線形写像であり、$A_jH_{j-1}$ は格子の像を表す。線形性より

$$
A_j(p^nv)=p^nA_j(v)
$$

が使える。[有限類和の利得と鎖の合成](../RHP11/index.md#thm-rhp11-lift-gain) の格子部分を使う。二段で

$$
A_1H_0\subset p^2H_1,\qquad
A_2H_1\subset p^3H_2
$$

なら

$$
A_2A_1H_0\subset A_2(p^2H_1)
=p^2A_2H_1\subset p^5H_2.
$$

例えば全格子が $\mathbb Z_p$、写像がそれぞれ $p^2,p^3$ 倍なら利得5を実現する。ところが第二段で使う中間格子が $H'_1=p^4H_1$ なら、第二段の保証 $A_2H'_1\subset p^3H_2$ からは元の中間格子での保証を直ちに得られない。具体的に $A_2=p^{-1}$ 倍なら $A_2H'_1=p^3H_2$ だが、合成は $p$ 倍に過ぎない。

<a id="prop-rhp35-chain-change"></a>

<!-- formal-statement-start -->
> **命題（中間格子の比較費用）**
>
> 素数 $p$、正整数 $s$、有限次元 $\mathbb Q_p$ 空間 $V_0,\ldots,V_s$ を取る。各 $H_j$ は $V_j$ 上の $\mathbb Z_p$ 格子とする。各段 $j=1,\ldots,s$ について、$K_{j-1}$ は $V_{j-1}$ 上の格子、$A_j:V_{j-1}\to V_j$ は線形写像とする。整数 $a_j,\ell_j$ に対し
>
$$
H_{j-1}\subseteq p^{-\ell_j}K_{j-1},
\qquad A_jK_{j-1}\subseteq p^{a_j}H_j
$$
>
> とする。このとき
>
$$
A_s\cdots A_1H_0\subseteq
p^{\sum_{j=1}^s(a_j-\ell_j)}H_s.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各段の入力格子への移行で指数 $\ell_j$ を引き、線形性によって前段までのスカラーを外に出す。$a_j$ は比較先の格子で得た利得、$\ell_j$ は元の格子から比較先へ移る費用の上界を表す整数であり、負の値も許す。

<!-- proof-start -->
### 証明

任意の $j$ について二つの仮定と線形性から

$$
A_jH_{j-1}\subseteq
p^{-\ell_j}A_jK_{j-1}
\subseteq p^{a_j-\ell_j}H_j.
$$

$S_j=\sum_{i=1}^j(a_i-\ell_i)$、$S_0=0$ とする。$j=0$ の包含は $H_0=p^0H_0$ である。$j-1$ までの包含を仮定すると

$$
\begin{aligned}
A_j\cdots A_1H_0
&\subseteq A_j(p^{S_{j-1}}H_{j-1})\\
&=p^{S_{j-1}}A_jH_{j-1}\\
&\subseteq p^{S_{j-1}+a_j-\ell_j}H_j\\
&=p^{S_j}H_j.
\end{aligned}
$$

帰納法で $j=s$ の包含を得る。
<!-- proof-end -->

先ほどの例では $\ell_1=0,\ell_2=4$ なので合計は $2+3-4=1$ である。節点幅だけから $\ell_j=0$ を結論することはできない。[局所鎖の周期付値への移送](../RHP12/index.md#prop-rhp12-period-transfer) に進む際も、最終格子と評価写像の整合が必要である。

## 7. 演習

### Level A

<a id="ex-rhp35-a1"></a>

#### A1. 共通候補

- Level: A

候補集合 $\{1,2,3,4,5\}$ のうち許容候補は $\{2,3,5\}$ とする。条件を「奇数」と「3以下」としたときの同一許容データを求めよ。

<!-- solution-start -->
**詳細解答**

[同一許容データ](#def-rhp35-admissible) に従い許容候補を先に絞る。2は偶数、5は3より大きい。3は奇数かつ3以下なので解は3のみである。
<!-- solution-end -->

<a id="ex-rhp35-a2"></a>

#### A2. 指数を加える

- Level: A

$x\ge6$ とし、$P\le x^{85},Y\le x^{12},f\le x^3,m\le x,N\le x^{402},T\le x^{378}$、各量非負とする。$PYfm^2NT$ の上界を求めよ。

<!-- solution-start -->
**詳細解答**

$m^2\le x^2$ を用い、

$$
PYfm^2NT\le x^{85+12+3+2+402+378}=x^{882}.
$$

指数和は $85+12+3+2=102$、$102+402=504$、$504+378=882$ である。
<!-- solution-end -->

<a id="ex-rhp35-a3"></a>

#### A3. 754の失敗

- Level: A

$x\ge2$、$T=\lceil x^{377}\rceil$、$t=0$ のとき、$h=2\lceil x^{754}\rceil$ が第一条件を満たさないことを直接示せ。

<!-- solution-start -->
**詳細解答**

[第一条件の指数境界](#prop-rhp35-first-gap) と同じ丸めの上下界を用いる。$T\ge x^{377}$、$h\le2x^{754}+2$ だから、

$$
4T^2-h\ge4x^{754}-(2x^{754}+2)
=2x^{754}-2>0.
$$

最後の不等号は $x\ge2$ による。従って $t=0$ でも失敗する。
<!-- solution-end -->

<a id="ex-rhp35-a4"></a>

#### A4. HCValの位置

- Level: A

$k=4,m=3,\Delta=3,h=8,B_\tau=7$ とし、非topラベルについて $v,b,e,u_0,u_{k-1},\eta_{\rm Sz}$ を計算せよ。添字は0始まりとする。

<!-- solution-start -->
**詳細解答**

ラベル $\tau$ を固定して省略する。$i=0,1,2$、$j=0,1,2$ であり、$4\Delta=12$、$h/2=4$ だから、

$$
\begin{aligned}
v_i&=(2-i)12, & v&=(24,12,0),\\
b_j&=7+8j, & b&=(7,15,23),\\
e_j&=b_j+4, & e&=(11,19,27).
\end{aligned}
$$

非topラベルの両端と全幅は

$$
u_0=(2+4)12+1/2=72.5,\qquad
u_3=-0.5,\qquad \eta_{\rm Sz}=3\cdot8=24.
$$

これらは指定された重みの計算であって、初期値の分類条件や MUQ まで確認したものではない。
<!-- solution-end -->

### Level B

<a id="ex-rhp35-b1"></a>

#### B1. 閾値の依存順

- Level: B

二条件の閾値が $a_1=1,a_2=4$、$b_1(c_D)=c_D+3,b_2(c_D)=3c_D$、$X_1(c_D,c_h)=c_D+c_h,X_2(c_D,c_h)=2c_h$ とする。$c_D=5,c_h=16$ で共通の尺度閾値を求めよ。

<!-- solution-start -->
**詳細解答**

[共通閾値による条件の結合](#prop-rhp35-uniform-conjunction) を用いる。$5\ge\max(1,4)=4$。この $c_D$ で $b_1=8,b_2=15$ だから $16\ge15$。次に $X_1=21,X_2=32$ なので $X=32$。$x\ge32$ の同じ許容候補で二条件を適用できる。
<!-- solution-end -->

<a id="ex-rhp35-b2"></a>

#### B2. 755は四条件に十分か

- Level: B

[四つのブロック長の多項式評価](#prop-rhp35-block-bounds) の仮定だけでは $h=2\lceil x^{755}\rceil$ が第四条件を保証しないことを示せ。

<!-- solution-start -->
**詳細解答**

抽象不等式の仮定を満たす模型として $T=x^{378},N=x^{402},f=x^3,m=x,k=x^5,Y=x^{12},P=x^{85},c=x,t=0$ と置く。すべて上界を満たし $m\ge1$。第四式は

$$
cTNf^2m^2kYP=x^{891}.
$$

$x\ge6$ なら $h\le 2x^{755}+2\le3x^{755}<x^{891}$（$x^{136}>3$）。従って保証されない。この模型は原版の RankVal を満たす実在の算術データと主張するものではなく、抽象上界からの推論に対する反例である。
<!-- solution-end -->

<a id="ex-rhp35-b3"></a>

#### B3. 固定された初期値

- Level: B

法 $w=7$、二つの係数 $(2,5)$、初期値 $(3,1)$、$h=4$ とする。第一初期値に $0,\ldots,6$ の範囲で補正を加えられる場合、全節点の合同を成立させよ。第一初期値が固定され第二初期値も固定される場合はどうか。

<!-- solution-start -->
**詳細解答**

[共通刻みの節点の合同調整](../RHP30/index.md#prop-rhp30-nodes) を適用する。係数2と5は法7の単元で和は7、刻み4は正の偶整数である。最初の節点は $(5,3)$ で、和は25である。補正を $u$ とすると

$$
\begin{aligned}
25+2u&\equiv0\pmod7,\\
2u&\equiv3\pmod7,\\
u&\equiv4\cdot3\equiv5\pmod7.
\end{aligned}
$$

$2\cdot4\equiv1\pmod7$ を用いた。補正 $u=5$ は許された範囲にある。補正後の位置 $j$ の和は $35+28j$（$j=0,1,\ldots$）で、すべて7の倍数になる。

両初期値が固定なら最初の和25は変えられず、全節点の合同は失敗する。[共通刻みの節点の合同調整](../RHP30/index.md#prop-rhp30-nodes) の補正可能性が欠けている。
<!-- solution-end -->

<a id="ex-rhp35-b4"></a>

#### B4. 分母の費用

- Level: B

$p$ を素数とし、$H_0,H_1,H_2$ はすべて $\mathbb Z_p$。第一写像は $p^4$ 倍、第二写像は $p^{-2}$ 倍で、第二段の入力格子は $p^5H_1$ とする。各段の利得と合成を計算せよ。

<!-- solution-start -->
**詳細解答**

第一段の利得は4。第二段は入力格子上で $p^{-2}p^5H_1=p^3H_2$ となるので利得3を持つ。しかし $H_1=p^{-5}(p^5H_1)$ であるから比較費用は5。[中間格子の比較費用](#prop-rhp35-chain-change) により合成の保証は $4+3-5=2$。実際、合成写像は $p^{-2}p^4=p^2$ 倍で一致する。
<!-- solution-end -->

### Level C

<a id="ex-rhp35-c1"></a>

#### C1. 同一構成に対する四条件と三段の利得

- Level: C

$x\ge6$ の候補が [四つのブロック長の多項式評価](#prop-rhp35-block-bounds) の仮定を満たすとする。この候補の幅は $h=2\lceil x^{1000}\rceil$、$m$ は正整数とする。四条件を確認し、Val の幅の等式を満たすために必要な $\eta_{\rm Sz}$ を求めよ。さらに素数 $p$ に対し三段の格子評価で利得 $(5,4,7)$、比較費用 $(0,2,3)$ を得たとき、合成の保証を求めよ。これらから許容候補の存在も証明できるか。

<!-- solution-start -->
**詳細解答**

$h\ge x^{1000}$ なので、[四つのブロック長の多項式評価](#prop-rhp35-block-bounds) を適用できる。

$$
\max(F_1,F_2,F_3,F_4)\le x^{891}
\le x^{1000}\le h.
$$

Val の幅の等式を満たすために必要な値は

$$
\eta_{\rm Sz}=mh=2m\lceil x^{1000}\rceil
$$

である。これは候補に課す必要条件の計算であり、他のデータを固定したままその値に変更できることや、すでに Val が成立することを意味しない。

[中間格子の比較費用](#prop-rhp35-chain-change) により第一段は5、第二段は $4-2=2$、第三段は $7-3=4$ の利得を保証する。二段の合成は $5+2=7$、三段では $7+4=11$。従って初期格子の像は最終格子の $p^{11}$ 倍に含まれる。

以上は同じ許容候補上で仮定を満たすなら得られる帰結であり、候補の存在は示していない。HCVal の初期値・合同・その他の算術条件を同時に実現する構成と、各段の評価の仮定を別途確かめる必要がある。
<!-- solution-end -->

## 8. 次講へ

節点幅の四条件、指数の量化順、合同条件、格子比較の費用を分けて確認した。次は局所 CM jet の係数について、全入力に対する付値下界と、その下界を達成する入力を区別する。どちらもここで固定した鎖と同じ規格化で扱う。

### 参考文献

- [原版の固定コミット：PairRowIffQdRows.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean)、Std, HCVal, Val, SzRow。
- [原版の固定コミット：SzRowNodeGapBlockLength.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SzRowNodeGapBlockLength.lean)、nodeGap_blockLength_poly, szRow_blockLengthParams。
- [Adriazola固定版 JustRH研究状況](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/JustRH/RESEARCH_STATUS.md)。
- [Baiying Liu, arXiv:2611.38136v2](https://arxiv.org/abs/2611.38136v2)、§4.4、§5、§7.3–7.4。自然言語稿の主張と各補題の独立検証は区別する。
