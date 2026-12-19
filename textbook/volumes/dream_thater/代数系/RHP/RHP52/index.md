# RHP52 全経路の同時性と自然言語証明の完成判定

## 1. 個別の評価を一つの証明にする

これまでに短い形式と局所利得、周期と次元、長い形式と高さ、捻りと整数合同、解析的判定を学びました。本講はそれらを同じ構成データに対する不等式として接続し、自然言語による証明の成立に必要な残りの条件を特定します。

例えばデータ候補が $D_1,D_2$ の二つだけで、短い形式の上界は $D_1$ でのみ、長い形式の下界は $D_2$ でのみ成立するとします。このとき上界と下界を比較できません。両方を満たす一つのデータの存在が必要です。

以下では、可読Lean版の結論と、自然言語稿の条件付き推論を区別します。既存の形式証明の認証と、ある自然言語化の全責務が読者自身で再現できることは別の主張です。[RHP34の責務の解消判定](../RHP34/index.md#prop-rhp34-discharge)をこの区別に用います。

## 2. 同一データのA・B・Cを結合する

[Sernau可読版 MainInequality.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) の star_inequality と [Liu v2](https://arxiv.org/abs/2611.38136v2), §5, Prop. 5.1–5.3 を比較します。

[RHP31の共体積比較による主不等式](../RHP31/index.md#thm-rhp31-star) を再構成します。一つの許容データ $D$ を固定します。

$f$ は無限素点の数、$a$ は尺度、$b$ はもう一つの尺度、$m$ はliftの回数であり、すべて正です。$d_T>0$ は終域の次元です。

RHP31の第7節の $l,r_0$ をここではそれぞれ $B,R$ と書きます。ここでの $B$ は正数であり、Theorem B の名称とは区別します。尺度条件は

$$
b\ge3,\qquad B=\log b\ge128.
$$

$M$ を主項、$R$ を符号付き余項とし、

$$
L=faB^4,\qquad I_0=10\log(1+2b^2)faB^3
$$

とおきます。$L$ はノルム側、$I_0$ は整数格子の指数側の誤差です。

A（短い形式の生成）とB（平行移動による次元充填）から、同じ独立族 $y$ の大きさ $n$、二乗共体積の対数の上界 $c$、指数の対数の上界 $\delta$ が得られるとします。具体的に

$$
(1-4/b^2)d_T\le n\le d_T,
\quad c\le n(M-mR+L),
\quad \delta\le d_TI_0.
$$

C（長い形式の行列式評価）をまさに同じ $y$ に適用して

$$
d_T(M-3L)\le c+2\delta
$$

を得るとします。ここで $M+L\ge0$ が必要です。指数側の係数2は [有理Gram行列式と局所損失の会計](../RHP18/index.md#prop-rhp18-determinant-budget) の二乗共体積と指数の比較に由来します。

例えば整数化行列 $T$ の列を係数として格子の基底を取り替えると、Gram行列は $K$ から $T^*KT$ に移ります。ここで $T^*$ は共役転置です。したがって

$$
\det(T^*KT)=|\det T|^2\det K.
$$

指数が $|\det T|$ の場合、対数への寄与はその指数の対数の2倍になります。

まず $c,\delta$ の上界をCに代入します。

$$
d_T(M-3L)\le n(M-mR+L)+2d_TI_0.
$$

移項すると

$$
nmR\le(n-d_T)(M+L)+d_T(4L+2I_0).
$$

$n-d_T\le0$、$M+L\ge0$ なので第一項は非正です。$L,I_0>0$ なので、残る誤差 $4L+2I_0$ は非負です。さらに $b\ge3$ なら $1-4/b^2\ge5/9>1/2$ です。従って $n\ge d_T/2>0$、正の $n$ で割ると

$$
mR\le 8L+4I_0.
$$

$b\ge3$ より $1+2b^2\le b^3$（$b^2(b-2)\ge9>1$）です。ゆえに $\log(1+2b^2)\le3B$ から $I_0\le30L$ となります。

$$
8L+4I_0\le128L\le faB^5.
$$

最後は $B\ge128$ を用いました。これで $mR\le faB^5$ を得ます。既存の[RHP31の会計不等式](../RHP31/index.md#thm-rhp31-accounting)と比較すると、七つの誤差を個別に数える書き方と、ここでのノルム・指数の予算にまとめる書き方が、実際の定義を確認して初めて対応することが分かります。上の計算は三つの不等式を仮定した導出であり、A・B・Cの成立そのものを代替しません。

## 3. 素数和の剰余への移行

[OneSidedBound.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean) の Data.primeRemainder_le と eventually_primeRemainder_natCast_le を追います。

$q_0$ は固定した正整数で $18480$ の倍数、$d$ は次の合同式を満たす素数です。

$$
d\equiv q_0/2-1\pmod{q_0}.
$$

$\chi_d$ は法 $d$ の二次指標（非零平方剰余なら1、平方非剰余なら $-1$、$d$ の倍数なら0）とし、$\Lambda$ は [von Mangoldt関数](../../NT/NT8/index.md#def-nt8-von-mangoldt) とします。

$q$ を $q_0$ または1とし、ここでは正整数 $n$ を和の添字として動かします（前節の独立族の大きさとは別です）。$\mathbf 1_{n\equiv1\pmod q}$ は合同式が成立する場合に1、そうでなければ0となる指示関数です。$q=1$ では全ての正整数で1になります。

$$
\lambda_q(n)=\Lambda(n)(1-\chi_d(n))
\mathbf 1_{n\equiv1\pmod q}
$$

とおきます。$\varphi$ は [Eulerのトーシェント関数](../../NT/NT2/index.md#def-nt2-euler-phi) で、$\varphi(1)=1$ です。[主項を除いた素数冪余項](../RHP2/index.md#def-rhp2-remainder) と同じ平滑化を用い、RHP34の第5節の記法を引き継ぎます。固定法の素数和の剰余は、実数 $y>1$ に対し

$$
R_q(y)=\sum_{n\le y}\lambda_q(n)(1/n-1/y)
-\frac{\log y}{\varphi(q)}-c_{d,q}
$$

であり、定数 $c_{d,q}$ は無限遠の主項に合わせて選びます。$x$ を大きい整数、$x_1$ を補助尺度、$u,v$ をデータの二種類の場所の個数とします。$u,v>0$、$u/v\le B$、$f=\varphi(q_0)u$ とし、剰余 $R$ の定義から

$$
\frac{R}{av}=R_{q_0}(x)-R_{q_0}(x_1)
+\frac uv R_1(x_1)
$$

が成立するとします。RHP34の第5節の $\mathrm{rem},A_0,B_0,\log b$ は、ここでの $R,u,v,B$ に対応します。先ほどの $mR\le faB^5$ を正の $mav$ で割ると、

$$
\frac{R}{av}\le\frac{fB^5}{mv}
=\frac{\varphi(q_0)}{m}\frac uv B^5
\le\frac{\varphi(q_0)B^6}{m}
$$

です。余項の等式を $R_{q_0}(x)$ について解くと

$$
R_{q_0}(x)=\frac{R}{av}+R_{q_0}(x_1)-\frac uv R_1(x_1).
$$

右辺の後二項を絶対値で上から抑えます。

$$
R_{q_0}(x)\le\frac{\varphi(q_0)B^6}{m}
+|R_{q_0}(x_1)|+B|R_1(x_1)|.
$$

ここで必要なのは片側上界で、$R_{q_0}(x)$ の絶対値上界ではありません。

<a id="prop-rhp52-fixed-modulus-tail"></a>
<!-- formal-statement-start -->
> **命題（固定法の補助尺度誤差）**
>
> $0<\epsilon<1/100$ とし、正整数 $q_0$ と二次指標の法 $d$ を固定します。$R_{q_0},R_1$ を実数 $y>1$ 上の実数値関数、$x>1$ を整数、$B,m>0$、$x_1>1$ とします。次の片側不等式を仮定します。
$$
R_{q_0}(x)\le\frac{\varphi(q_0)B^6}{m}
+|R_{q_0}(x_1)|+B|R_1(x_1)|.
$$
> さらに
$$
B\le2x^\epsilon,\quad m\ge\sqrt x,\quad
\log x_1\ge x^{\epsilon/12}
$$
> とします。また任意の $A>0$ について、固定法の二つの剰余が十分大きい $y$ で
$$
|R_q(y)|\le(\log y)^{-A}\qquad(q=q_0,1)
$$
> を満たすと仮定します。十分大きい整数 $x$ でこのデータが得られれば
$$
R_{q_0}(x)\le(64\varphi(q_0)+3)x^{-1/2+6\epsilon}
$$
> が成立します。
<!-- formal-statement-end -->

### 証明の見取り図

補助尺度の対数が $x$ の正の冪より大きいので、対数の逆冪を $x^{-2}$ にできます。主項側の係数は $2^6=64$ です。

<!-- proof-start -->
### 証明

$A\ge24/\epsilon$ を固定します。$x\to\infty$ で $\log x_1\ge x^{\epsilon/12}\to\infty$ なので、固定法の二つの剰余に対する仮定の閾値をともに超えます。$x>1$ で

$$
(\log x_1)^{-A}\le x^{-A\epsilon/12}\le x^{-2}.
$$

したがって二つの補助剰余の絶対値はそれぞれ $x^{-2}$ 以下です。片側不等式に代入すると

$$
R_{q_0}(x)\le64\varphi(q_0)x^{-1/2+6\epsilon}
+x^{-2}+2x^{\epsilon-2}.
$$

$x\ge1$、$\epsilon>0$ なら $-2\le-1/2+6\epsilon$ および $\epsilon-2\le-1/2+6\epsilon$ が成立します。残り二項の和は $3x^{-1/2+6\epsilon}$ 以下なので結論が従います。
<!-- proof-end -->

固定法の剰余評価は [Liu v2](https://arxiv.org/abs/2611.38136v2) §47 にも現れます。素数和の誤差を $E(t)$ とし、$|E(t)|\le C_A t(\log t)^{-A-1}$ のとき、対応する末尾積分は

$$
\left|\int_y^\infty E(t)t^{-2}\,dt\right|
\le C_A\int_y^\infty\frac{dt}{t(\log t)^{A+1}}
=\frac{C_A}{A}(\log y)^{-A}.
$$

最後は積分変数の置換です。場所の個数 $u$ と区別するため、$w=\log t$ とおきます。$t\ge y>1$ で $dw/dt=1/t>0$ なので単調な置換ができ、任意の有限上端 $T>y$ に対し

$$
\int_y^T\frac{dt}{t(\log t)^{A+1}}
=\int_{\log y}^{\log T}w^{-A-1}\,dw
=\frac{(\log y)^{-A}-(\log T)^{-A}}{A}.
$$

$A>0$ なので $T\to\infty$ で第二項が零になります。定数 $C_A$ は固定法に依存してよく、指数 $A$ をさらに大きく取れば吸収できます。法を $x$ とともに自由に動かす場合には同じ推論を保証しません。

## 4. 整数点から実数点と零点へ

可読版の eventually_primeRemainder_le_rpow では整数点の評価を実数点へ広げます。$y\ge2$、$x=\lfloor y\rfloor$ とおけば $x\ge y/2$ です。指数 $t=-1/2+6\epsilon$ は $-1<t<0$ です（ここでの $t$ は積分変数ではなく固定した指数です）。したがって

$$
x^t\le(y/2)^t=2^{-t}y^t\le2y^t.
$$

同じファイルの primeRemainder_sub_primeRemainder_floor_le による片側評価

$$
R_{q_0}(y)-R_{q_0}(\lfloor y\rfloor)\le26/y
$$

を使います。この評価は同ファイルの証明で引用される $|R_q(y)-R_q(x)|\le13(y-x)/x$（$1\le x\le y$）を整数 $x=\lfloor y\rfloor$ に適用したものです。実際、$0\le y-x<1$ と $x\ge y/2$ により

$$
R_q(y)-R_q(x)\le |R_q(y)-R_q(x)|
\le13\frac{y-x}{x}\le\frac{26}{y}.
$$

ここでは定数13の評価を既知の入力とします。$x=\lfloor y\rfloor\to\infty$ で整数点の評価も適用でき、$y^{-1}\le y^t$ なので、$C=64\varphi(q_0)+3$ に対して

$$
R_{q_0}(y)\le(2C+26)y^{-1/2+6\epsilon}.
$$

任意の $\eta>0$ に対して $0<\epsilon<\min(1/100,\eta/7)$ を選び、十分大きな $y$ で $2C+26\le y^\epsilon$ とすれば $R_{q_0}(y)\le y^{-1/2+\eta}$ です。ここでも固定法のため $C$ が $y$ に依存しないことが重要です。

ここまでの評価には [固定法の補助尺度誤差](#prop-rhp52-fixed-modulus-tail) の仮定と、上記の整数点から実数点への片側評価が必要です。

Liu v2 §46 の捻りの選択には、例外となる素数集合が十分疎であることを利用します。次の補題はこの選択の数値的な部分を取り出します。

<a id="prop-rhp52-twist-selection"></a>
<!-- formal-statement-start -->
> **命題（例外素数の逆数和による選択）**
>
> 素数集合 $S$ の逆数和が発散するとします。例外集合 $E\subseteq S$ があり、ある $C,\theta>0$ と全ての十分大きい $X$ に対して
$$
\#\{p\in E:p\le X\}\le CX^{1-\theta}
$$
> を満たすなら、$S\setminus E$ は無限集合です。
<!-- formal-statement-end -->

### 証明の見取り図

例外集合の逆数和を二進区間に分けると収束します。発散する集合から収束する集合を除いても逆数和は発散します。

<!-- proof-start -->
### 証明

区間 $(2^{j-1},2^j]$ の例外素数それぞれの逆数は $2^{1-j}$ 以下です。個数は高々 $C2^{j(1-\theta)}$ なので、この区間の逆数和は高々

$$
2^{1-j}C2^{j(1-\theta)}=2C2^{-j\theta}
$$

です。$2^{-\theta}<1$ なのでこれらの和は収束します。有限個の初期項を加えても収束し、$\sum_{p\in E}1/p<\infty$ です。もし $S\setminus E$ が有限なら、$S$ の逆数和も収束して仮定に反します。
<!-- proof-end -->

Liu §46 では固定した零点の長方形と有限個の指標に対する悪い素数の個数を $O(X^{1-\kappa/4})$ と評価し、許容された合同類の素数の逆数和の発散を用いて一つの捻りを選びます。これは上の命題に $\theta=\kappa/4$ を代入する仕組みです。実際の零点密度評価とその適用の一様性は別の解析入力です。

可読版の grh は DirichletLNonvanishingRightOfHalf、すなわち極の場合を除く右半平面での非消滅を結論とします。法 $q$ の指標について

$$
q_0=18480q,\qquad d_0=9240q-1
$$

とおくと $q_0=2(d_0+1)$ であり、$d_0$ は奇数です。従って $\gcd(d_0,q_0)=1$ です。

仮に $\operatorname{Re}\rho>1/2$ なら $1/2<\beta<\operatorname{Re}\rho$ を選び、上の片側評価で $\eta=\beta-1/2>0$ とします。すると各許容素数 $d$ に対し十分大きな $y$ で

$$
R_{q_0}(y)\le y^{\beta-1}
$$

となります。

同ファイルの grh はこの評価を LFunction_ne_zero_of_primeRemainder_le に入力し、法を $q_0$ へ上げた指標のL関数の $\rho$ での非消滅を得ます。法を上げる操作は元のL関数に有限個のEuler因子を掛けるので、積が非零なら元のL関数も非零です。$\rho=1$ の場合は別に Dirichlet の非消滅を使います。関数等式との接続で臨界帯の零点を臨界線に限定します。ここで引用した判定定理は算術入力からの含意であって、算術入力の構成を行うものではありません。

## 5. 三つの証明経路を区別する

| 経路 | 確認できる主張 | 混同してはいけない主張 |
| --- | --- | --- |
| 原版と可読Lean版 | 指定のLean命題・公理依存・認証報告。[RHP34](../RHP34/index.md) | ある自然言語稿の原典照合や全補題の独立再計算 |
| Liu v2（2026年12月1日版） | Prop. 5.1–5.3 の接続、§§46–47 の選択と解析的評価を比較 | 698ページ全体の証明を独立査読済みという結論 |
| Rubinstein の解説・Adriazola canonical | A・B・Cと残責務を分離できる | 別稿の残責務を可読版の認証だけで閉じたという結論 |
| JustRH の一シフト経路 | [RHP50の一シフト判定](../RHP50/index.md#thm-rhp50-conditional-rh)：算術仮定からRHへ | 一シフトの算術仮定が無条件で供給済みという結論 |
| 旧K理論によるK1代替経路 | [RHP49の定数吸収](../RHP49/index.md#prop-rhp49-constant-check) | 同じ奇成分経路を通ったという結論 |

JustRH の one-shift 条件では $Q=N_Tmb\delta_2/2$ が正で、予算 $\mathcal B$ を割ると

$$
\mathcal B/Q=2x/(m\delta_2)+2xm/(k\delta_2)
+4nm x^\epsilon/(N_T\delta_2)
$$

となります。[RHP50の予算評価](../RHP50/index.md#prop-rhp50-one-shift-budget)では各比率の条件から $x^{5\epsilon}\mathcal B/Q\le12x^{1/2+8\epsilon}$ を得ました。可読版の $R_{q_0}(y)\le y^{-1/2+\eta}$ と指数の符号が違うのは評価対象と規格化が異なるためです。両者を同じ式へ代入するには明示した変換が要ります。

## 6. 五つの責務の到達点

[canonicalの構成責務表](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/register.tex)は A_loc の4群、F0–F7の8群、I・R・G・F・K・Auxの6群を数えます。合計18群のうち fitted model と自由レベルの下で F4 を導くので、同稿では残り17群です。群の個数は未証明の個別補題の個数ではありません。また、これは同稿の記録であり、原版Leanの未証明公理の個数ではありません。

| 責務 | これまでに再構成したこと | 自然言語化に残る責務 |
| --- | --- | --- |
| A：短い形式 | [射影の評価](../RHP37/index.md#prop-rhp37-projection-bound)と局所利得 | A_loc 各群を同じ格子・局所データで証明。余長評価を同時に成立させる |
| B：軌道と充填 | [自由レベル質量](../RHP40/index.md#prop-rhp40-free-level-mass)、[貪欲な充填](../RHP40/index.md#thm-rhp40-greedy-spreading) | F6 の周期倍率と二モーメント、F7 の内形式・形式次数。F4の仮定の供給 |
| C：長い形式 | [連鎖の高さ](../RHP44/index.md#thm-rhp44-chain-height)、[欠損予算](../RHP44/index.md#prop-rhp44-defect-budget) | G/F/K/Aux の gluing・鋭いwitness・双対比較・補完族の実際の構成 |
| D：算術合同と捻り | [整数合同の費用](../RHP48/index.md#prop-rhp48-global-allowance)、[奇成分の共通整数](../RHP49/index.md#prop-rhp49-common-integer) | R のGalois・Selmer・整数比較、原典の仮定、旧K1代替と別経路の整合 |
| E：解析的帰結 | 本講の補助尺度評価・例外素数選択と [一シフト判定](../RHP50/index.md#thm-rhp50-conditional-rh) | 各固定法・許容パラメータ・十分大きい全整数点に共通データを供給 |

[共通代数の跡一致](../RHP40/index.md#def-rhp40-common-trace) と [跡一致からの行列式比較](../RHP40/index.md#prop-rhp40-common-determinant) では全ての必要な作用素の跡を比較します。例えば同じ2次元空間上では単位元の跡はどちらも2ですが、それだけでは別の作用素の行列式が等しいとは限りません。$A=\operatorname{diag}(1,3)$ と $B=\operatorname{diag}(2,2)$ はどちらも跡4ですが、行列式は3と4です。Cの比較に必要な全ての跡や行列式の情報を、Bの次元比較だけから推論してはいけません。

また、全ての局所係数に対する付値の下界は、一つの係数でその下界に達するという存在命題ではありません。例えば付値が全て3以上で、実際には全て5以上でも下界3は成立します。鋭いwitnessの構成は別途必要です。

## 7. 完成判定に必要な量化順と証拠

可読版の eventually_exists_data_scales は固定した許容パラメータと $\epsilon$ に対して、十分大きな各整数 $x$ にデータ $D$ が存在するという形です。必要な論理の順序は

$$
\forall(q_0,d,\epsilon)\ \exists X_0\
\forall x\ge X_0\ \exists D:
\bigwedge_{j} P_j(D,x)
$$

です。ここで最初の全称量化は許容された固定パラメータだけを走ります。$x$ は整数、$j$ は有限個の責務を数える添字、$P_j$ はA・B・C・Dおよびその尺度条件です。$\forall j\exists D_j:P_j(D_j,x)$ では足りません。定数は外側の固定パラメータには依存できますが、$x$ に依存する未制御の定数を固定定数として扱うことはできません。

原典を確認していない項目は「原典未確認」、必要な論理橋を証明していない項目は「適用未証明」、対象経路で使わない代替案は「当該経路では不採用」と区別します。後者は代替案が数学的に偽という意味ではありません。[RHP51の素イデアル条件の降下](../RHP51/index.md#prop-rhp51-prime-descent)は、原典の結論が分かっても応用に必要な橋が欠ける例でした。

文献の版を固定して読めることも重要です。[Rubinsteinの解説資料（v1.5.15を含む）](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)、[Liu v2](https://arxiv.org/abs/2611.38136v2)、[canonical固定版](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/tree/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb)を同一の論証とみなさず、各文献の対象・仮定・結論を合わせます。[arXiv:2612.13303v2](https://arxiv.org/abs/2612.13303v2) の113定理の分解と読解・照合手法は参照経路を探すのに有用ですが、その報告自体は全自然言語証明の独立した人手査読ではありません。

第52講までで、条件付きの組み立てと残責務の判定方法を学びました。続くRHP53–56では一シフト算術経路の格子指数、周期、傾き積分と残責務をさらに検討します。しかし自然言語証明の完成を宣言するには、上表の原典未確認・適用未証明の項目を閉じ、同一データで結合できることを示す必要があります。この章の到達点はその判定方法であり、全責務が無条件に解消したという宣言ではありません。

## 8. 演習

<a id="ex-rhp52-a1"></a>
### RHP52-A1 次元の比
- Level: A

$b=4,d_T=100$ のとき $(1-4/b^2)d_T\le n$ から $n$ の下界を求めてください。

<!-- solution-start -->
$b^2=16$、$4/b^2=1/4$ です。従って $n\ge(3/4)100=75$ で、$n\ge d_T/2=50$ も成立します。
<!-- solution-end -->

<a id="ex-rhp52-a2"></a>
### RHP52-A2 補助尺度
- Level: A

$\epsilon=1/200$ のとき $A\ge24/\epsilon$ を満たす最小の整数を求めてください。

<!-- solution-start -->
$24/\epsilon=24\cdot200=4800$ です。$A=4800$ なら $A\epsilon/12=4800/(200\cdot12)=2$ なので、対数の逆冪を $x^{-2}$ にできます。
<!-- solution-end -->

<a id="ex-rhp52-a3"></a>
### RHP52-A3 同一データの条件
- Level: A

データ候補集合が $\{1,2,3\}$ で、三つの責務の成立集合が順に $\{1,2\},\{2,3\},\{1,3\}$ です。全責務の同時成立を判定してください。

<!-- solution-start -->
最初の二つの共通部分は $\{2\}$ です。さらに $\{1,3\}$ との共通部分は空集合です。個別に成立するだけでなく任意の二つも同時に成立しますが、三つ全てを同時に満たすデータはありません。
<!-- solution-end -->

<a id="ex-rhp52-a4"></a>
### RHP52-A4 合同類の互いに素性
- Level: A

$q=2,q_0=18480q,d_0=q_0/2-1$ とします。$\gcd(d_0,q_0)$ を求めてください。

<!-- solution-start -->
$q_0=36960,d_0=18479$ です。$36960-2\cdot18479=2$ なので最大公約数は $\gcd(18479,2)=1$ です。許容合同類の素数を選ぶ際の必要条件を確認しました。
<!-- solution-end -->

<a id="ex-rhp52-b1"></a>
### RHP52-B1 会計不等式の符号
- Level: B

2節の移項だけを数値例で確認します。ここでは誤差パラメータを独立に $d_T=10,n=8,M=30,L=1,I_0=2$ とし、共体積・指数・下界の三つの不等式を仮定します。$mR$ の上界を直接求め、非正項を捨てた評価と比較してください。

<!-- solution-start -->
2節の [共体積比較による主不等式](../RHP31/index.md#thm-rhp31-star) と同じ移項を用います。この演習では定数吸収に必要な尺度条件までは仮定しません。移項した式へ代入します。

$$
8mR\le(8-10)(30+1)+10(4+4)=18.
$$

従って $mR\le18/8=9/4$ です。非正項 $-62$ を捨てれば $8mR\le80$、$mR\le10$ になります。どちらも上界ですが後者の方が緩く、定数を統一する際に使えます。もし $M+L<0$ なら $(n-d_T)(M+L)$ が正になり、この項を捨てる操作は正当化できません。
<!-- solution-end -->

<a id="ex-rhp52-b2"></a>
### RHP52-B2 例外の逆数和
- Level: B

例外素数の個数が $CX^{3/4}$ 以下だとします。二進区間の逆数和の上界を求めて収束を示してください。

<!-- solution-start -->
[例外素数の逆数和による選択](#prop-rhp52-twist-selection)において $\theta=1/4$ です。区間 $(2^{j-1},2^j]$ の個数は $C2^{3j/4}$ 以下、逆数は各々 $2^{1-j}$ 以下なので積は $2C2^{-j/4}$ です。隣接する上界の比は $2^{-1/4}<1$ なので幾何級数として収束します。
<!-- solution-end -->

<a id="ex-rhp52-b3"></a>
### RHP52-B3 整数点から実数点
- Level: B

$R(\lfloor y\rfloor)\le 9\lfloor y\rfloor^{-2/5}$、$R(y)-R(\lfloor y\rfloor)\le26/y$ が $y\ge2$ で成立するとします。$R(y)\le44 y^{-2/5}$ を示してください。

<!-- solution-start -->
$\lfloor y\rfloor\ge y/2$ なので負の指数では

$$
9\lfloor y\rfloor^{-2/5}\le9\cdot2^{2/5}y^{-2/5}
\le18y^{-2/5}.
$$

また $y^{-1}\le y^{-2/5}$ です。二つの評価を足すと $R(y)\le(18+26)y^{-2/5}=44y^{-2/5}$ になります。
<!-- solution-end -->

<a id="ex-rhp52-c1"></a>
### RHP52-C1 完成判定を再構成する
- Level: C

固定した法でA・B・Cの不等式が全て同じデータに対する条件付き評価として得られ、2節・3節の正規化・符号・尺度条件と固定法の剰余評価も成立するとします。しかしこれらの不等式の前提である整数合同の条件は、各 $x$ で別のデータでのみ証明されています。(i) 条件付きで得られる評価、(ii) 現状で無条件の結論を出せるか、(iii) 必要な補足を述べてください。

<!-- solution-start -->
(i) A・B・Cと2節の符号・尺度条件を仮定として、[共体積比較による主不等式](../RHP31/index.md#thm-rhp31-star) と同じ移項から

$$
nmR\le d_T(4L+2I_0)
$$

を得ます。$n\ge d_T/2$、$I_0\le30L$、$B\ge128$ なので

$$
mR\le 8L+4I_0\le128L\le faB^5.
$$

$R/(av)$ を素数和に展開し、[固定法の補助尺度誤差](#prop-rhp52-fixed-modulus-tail)により

$$
R_{q_0}(x)\le(64\varphi(q_0)+3)x^{-1/2+6\epsilon}
$$

となります。

(ii) 整数合同の条件がA・B・Cの成立の前提なら、別データの整数合同だけではその前提を保証しません。上の推論は条件付きで正しくても、無条件に全整数点で評価が成立したとはいえません。

(iii) 全責務を満たす一つの $D$ が固定したパラメータと十分大きな各 $x$ について存在することを証明します。必要な原典・環・計量の対応を示し、未制御の定数がないことも確認します。その上で実数点への移行と片側判定を適用します。異なる経路の形式証明の認証を、現在の自然言語稿の欠けた論証の代用にしてはいけません。
<!-- solution-end -->
