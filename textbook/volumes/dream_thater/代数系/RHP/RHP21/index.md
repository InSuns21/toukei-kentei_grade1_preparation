# RHP21 深いレベルの共体積の一様評価

## 1. 高さだけでは閉じない評価

前講の [双対計量補正付き合成高さ](../RHP20/index.md#thm-rhp20-chain-height) は周期写像の伸びを上から抑えた。しかし [像の最小傾き不等式](../RHP19/index.md#thm-rhp19-image-slope) と合わせて使うには、写像の出力側の格子自体の大きさも必要である。合同条件を深くする（より小さい開部分群で不変な保型形式を扱う）と、格子の階数も整数構造も変わる。一つのレベルで成立する評価にレベル依存の定数が含まれていれば、レベルも変化する極限で使えない。

本講では Adriazola の再構成原稿 §15 にある共体積の評価を、格子の切断、被覆からの降下、成分の高さの平均、平坦な捻りの四つに分解する。実際の保型形式の格子にそれらの仮定が成立することと、仮定の下で得られる不等式は区別する。

$F$ を総虚数体（実埋め込みを持たない数体）、$O_F$ をその整数環、$n_F=[F:\mathbb Q]/2$ とする。[数体上のHermitian格子](../RHP18/index.md#def-rhp18-hermitian-lattice) の計量は共役埋め込みで整合するので、埋め込みの共役対から一つずつ複素素点 $v$ を数える。

以下、$\operatorname{rk}L=\dim_F(L\otimes_{O_F}F)$ は格子の階数、$\|\cdot\|_v$ はその素点での長さ、$\log$ は自然対数である。零格子の次数は0だが傾きは定めない。

階数 $r>0$ の格子 $L$ に対し [Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) を $\widehat{\deg}L$ と書く。

[Hermitian格子の傾き](../RHP18/index.md#def-rhp18-slope) を RHP19 と同じく2倍した正規化の傾き $\mu(L)$、別の正規化次数 $\delta(L)$、判別式因子を除いた対数共体積 $\operatorname{lcv}(L)$ を用いる。

$$
\mu(L)=\frac{\widehat{\deg}L}{n_Fr},
\quad
\delta(L)=\frac{\widehat{\deg}L}{2n_F},
\quad
\operatorname{lcv}(L)=-\frac{\widehat{\deg}L}{n_F}.
$$

従って $\mu=2\delta/r$ と $\operatorname{lcv}(L)=-r\mu(L)$ である。ここで共体積は実体積そのものの対数ではなく RHP18 第3節の数体定数を除いた量である。

同じ計量の全階数格子 $L'\subset L$ では [Arakelov次数の基底独立性](../RHP18/index.md#thm-rhp18-degree-independence) により $\widehat{\deg}L-\widehat{\deg}L'=\log|L/L'|$。

特に整数 $g\ge1$ について $|g^{-1}L/L|=g^{2n_Fr}$（整数加群として階数 $2n_Fr$）なので

$$
\mu(g^{-1}L)=\mu(L)+2\log g.
$$

この符号と係数2を以下で繰り返し使う。

## 2. 悪い部分空間を切り離す

直交射影 $e$ は $e^2=e$ を満たし、像 $\operatorname{im}e$ と核 $\ker e$ が各複素素点で直交する線形写像である。

ここで $1-e$ の $1$ は恒等写像を表す。任意のベクトル $x$ は

$$
x=ex+(1-e)x,\qquad e(1-e)x=0
$$

と分解され、後者の成分は核に入る。直交性は [複素内積](../../../基礎科目/LA/LA5/index.md#def-la5-complex-inner-product) に関する条件であり、双線形形式とは区別する。射影が有理係数で整数格子を保たない場合は、分母を払う整数 $g$ が必要になる。核の階数が小さくても、核の傾きが大きいと残部の傾きは大きく減り得る。

<a id="lem-rhp21-truncation"></a>

<!-- formal-statement-start -->
> **補題（小階数切断の傾き評価）**
>
> 共通の誘導計量を持つ同じ総虚数体 $F$ 上のHermitian格子 $0\ne L\subset M$ と、$M\otimes_{O_F}F$ 上の $F$ 線形な直交射影 $e$ を取る。$g\ge1$ は整数で $ge(L)\subset L$ とする。$L_1=L\cap\operatorname{im}e$、$L_0=L\cap\ker e$、$r_i=\operatorname{rk}L_i$、$r=\operatorname{rk}L$ とする。
>
> $0\le d\le1/12$、$Q\ge0$ とし、[最大傾き](../RHP19/index.md#def-rhp19-extreme-slopes) について

$$
r_0\le3dr,\quad \mu_{\max}(M)\le Q,\quad
\mu(L)\ge-Q,\quad 2\log g\le Q
$$

> が成立すれば $r_1>0$ であり

$$
\mu(L_1)\ge\mu(L)-12dQ.
$$
<!-- formal-statement-end -->

### 証明の見取り図

商 $L/L_1$ を射影で核側へ写し、分母の損失を加えてその次数を上から抑える。全体の次数から商の次数を引く。

<!-- proof-start -->
### 証明

$ge(L)\subset L_1$ なので $L_1$ は $e(L\otimes F)$ を張る。$(1-e)(L\otimes F)$ についても $g(1-e)L\subset L_0$ から同様に分母を払える。よって $r=r_0+r_1$。$1-e$ は $L/L_1$ を $(1-e)L$ に同型に写す。実際、核は $L_1$ で像は $(1-e)L$ である。各素点で $x=ex+(1-e)x$ と分解し、$y$ を像側の空間で動かすと

$$
\|x+y\|_v^2=\|ex+y\|_v^2+\|(1-e)x\|_v^2.
$$

最小値は $y=-ex$ で達するので、[商計量](../RHP18/index.md#thm-rhp18-degree-additivity) での剰余類の長さは $\|(1-e)x\|_v$ に等しい。

$$
L_0\subset(1-e)L\subset g^{-1}L_0.
$$

$r_0>0$ のとき、[最大傾き](../RHP19/index.md#def-rhp19-extreme-slopes) の定義と飽和化で次数が減らないことから $\mu(L_0)\le Q$。同じ計量の全階数の包含では [Arakelov次数の基底独立性](../RHP18/index.md#thm-rhp18-degree-independence) により次数が減らない。第1節で計算した倍率 $2\log g$ を加えると

$$
\widehat{\deg}(L/L_1)
\le n_Fr_0(\mu(L_0)+2\log g)
\le2n_Fr_0Q.
$$

$r_0=0$ なら商も零格子なので同じ上界0を得る。$L_1$ は部分空間との共通部分で飽和している。[飽和完全列における次数の加法性](../RHP18/index.md#thm-rhp18-degree-additivity) により

$$
\mu(L_1)\ge\frac{r\mu(L)-2r_0Q}{r_1}.
$$

実際 $r_1\ge(1-3d)r\ge3r/4>0$。右辺から $\mu(L)$ を引くと

$$
\frac{r_0}{r_1}(\mu(L)-2Q)
\ge-3Q\frac{r_0}{r_1}
\ge-12dQ
$$

となる。最後は $r_0/r_1\le3d/(1-3d)\le4d$ を用いた。
<!-- proof-end -->

例えば標準計量の $O_F^4$ から最後の座標を落とす場合、$g=1$、$d=1/12$ が使える。元の格子と残り3座標の格子は標準基底のGram行列が恒等行列で指数1なので、[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) から両方の傾きは0である。

最大傾きが0と確認できる場合には $Q=0$ として補題の等号例になる。例えば $F=\mathbb Q(i)$ なら $O_F=\mathbb Z[i]$ はEuclid整域であり、任意の非零部分格子の整数環基底の座標行列 $B$ はGauss整数成分を持つ。

部分格子の階数を $s$ とし、$J$ を4行の中から $s$ 行を選ぶ添字集合、$B_J$ を対応する正方部分行列とする。Gram行列式を小行列式で展開すると

$$
\det(B^*B)=\sum_{|J|=s}|\det B_J|^2\ge1.
$$

列は独立なので少なくとも一つの小行列式は非零のGauss整数であり、その絶対値二乗は1以上である。指数1の基底なので次数は非正となり、全格子の傾き0と合わせて最大傾き0が従う。射影が非直交なら商計量と核の制限計量の一致が崩れるため、この証明をそのまま適用できない。

## 3. 被覆からの降下

元のレベルから深いレベルの被覆へ移ると、引き戻した格子に複数の写像を作れる場合がある。以下ではその写像が実際に構成されているとして、階数の欠損がわずかな場合の傾きを比較する。

<a id="lem-rhp21-descent"></a>

<!-- formal-statement-start -->
> **補題（階数欠損付き降下評価）**
>
> 同じ総虚数体 $F$ 上の非零Hermitian格子 $A,B$ と正整数 $n$、整数構造を保つ $F$ 線形写像 $\varphi_h:A\otimes F\to B\otimes F$（$1\le h\le n$）を取る。
>
> 共通の核（全ての写像で零に移るベクトルの集合）は零で、各素点 $v$ の複素化における任意の $f$ に対して

$$
\sum_{h=1}^n\|\varphi_h f\|_v^2\le e^{2P}\|f\|_v^2
$$

> とする。$P\ge0,\ \lambda\ge0,\ \epsilon\ge0$ とし、$B$ は各素点で長さが $e^\lambda$ 以下の格子元で $F$ 上張られ、$n\operatorname{rk}B\le(1+\epsilon)\operatorname{rk}A$ とする。
>
> 任意の $t\le\mu(A)-2P$ に対し

$$
\mu(B)\ge t-\epsilon(|t|+2\lambda).
$$
<!-- formal-statement-end -->

### 証明の見取り図

写像を直和にまとめて単射にし、像の次数を下から評価する。欠けた商の方向は短い生成元で補う。

<!-- proof-start -->
### 証明

$B^n$ に直交直和計量を入れ、$\Phi(f)=(\varphi_h f)_h$ とする。共通の核が零なので単射で、ノルムは各素点で $e^P$ 以下。

[像の最小傾き不等式の単射の場合](../RHP19/index.md#thm-rhp19-image-slope) と [写像の高さ](../RHP19/index.md#def-rhp19-map-height) より $\mu(\Phi A)\ge\mu(A)-2P\ge t$。

$r=\operatorname{rk}A$、$N=n\operatorname{rk}B$ とすると $r\le N\le(1+\epsilon)r$。$S=B^n\cap\Phi(A\otimes F)$ と飽和化すれば同階数の包含なので $\widehat{\deg}S\ge n_Frt$。

商 $B^n/S$ の階数は $N-r$。仮定の短い生成元を各直和成分に置いて商へ射影すると、商計量の長さは元の長さ以下で、商空間を張る。この集合から $N-r$ 本の独立な元を選べる。

選んだ元を $b_1,\ldots,b_{N-r}$ とする。これは商空間の $F$ 基底であり、整数格子全体の基底とは限らない。

各素点で [複素Gram–Schmidt直交化](../../../基礎科目/LA/LA5/index.md#thm-la5-complex-gram-schmidt) により $b_i$ から先行する方向への直交射影を引いた元を $b_i^\perp$ とすると、Gram行列 $G_v=(\langle b_i,b_j\rangle_v)_{i,j}$ は

$$
\det G_v=\prod_{i=1}^{N-r}\|b_i^\perp\|_v^2
\le\prod_{i=1}^{N-r}\|b_i\|_v^2
\le e^{2\lambda(N-r)}.
$$

最初の等号は基底変換が対角成分1の三角行列で行列式を変えないこと、最初の不等号は直交射影を引くと長さが増えないことによる。[Arakelov次数](../RHP18/index.md#def-rhp18-arakelov-degree) の有限指数項は非負だから

$$
\widehat{\deg}(B^n/S)\ge-2n_F\lambda(N-r).
$$

商が零なら両辺0である。[次数の加法性](../RHP18/index.md#thm-rhp18-degree-additivity) を適用すると、直交直和の次数が $n\widehat{\deg}B$ であることから

$$
\mu(B)\ge\frac{rt-2\lambda(N-r)}N
=t-\frac{N-r}{N}(t+2\lambda).
$$

$t$ が負でも使えるよう、まず非負の $(N-r)/N$ を掛けて $t+2\lambda$ を $|t|+2\lambda$ で上から抑える。その後に $(N-r)/N\le (N-r)/r\le\epsilon$ を用いると結論を得る。
<!-- proof-end -->

## 4. 成分の高さから格子の傾きへ

### 4.1 重みとレベルに一様な評価

保型形式の重みは整数の列で表される。埋め込み $\tau$ ごとの列を $u_\tau=(u_{\tau i})_i$ と書く。絶対値の和は重みの全体量、最大値と最小値の差は重みの偏りを測る。

<a id="def-rhp21-weight-spread"></a>

<!-- formal-statement-start -->
> **定義（重みのspread）**
>
> 有限非空の埋め込みラベル集合と、各ラベルの有限非空の整数列 $u_\tau$ に対し

$$
\|u\|_1=\sum_{\tau,i}|u_{\tau i}|,\qquad
\operatorname{spread}(u)=\sum_\tau(\max_i u_{\tau i}-\min_i u_{\tau i})
$$

> とする。後者を重みのspread（広がり）と呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp21-weight-spread -->
**定義の確認**：二ラベルの列 $(3,1,-2),(4,2,0)$ はどちらも非空の整数列。絶対値和は $6+6=12$、spread は $(3-(-2))+(4-0)=9$。全成分に同じ整数を加えるとspreadは変わらないが、絶対値和は一般に変化する。
<!-- definition-example-end -->

原稿では各列が狭義減少し、列の添字は1から始める。各ラベル $\tau$ と、列の範囲内の添字 $a\ge p$、$b\ne a$ に対して

$$
g\le |u_{\tau a}-u_{\tau b}|
$$

となる正のギャップ $g$ を用いる。これは第2節で射影の分母を表した $g$ とは別の量である。$p,q$ はユニタリ群の符号数（正・負方向の数）。

重みとギャップから定める素数切断値 $B=B(u,g)\ge1$、補助数体 $E$ の根判別式 $\mathrm{rd}_E=|\Delta_E|^{1/[E:\mathbb Q]}$、重みパラメータ $\lambda_1$ を用いて

$$
\operatorname{err}(u,g)
=(\log(B\,\mathrm{rd}_E)+|\lambda_1|)\|u\|_1
+q\operatorname{spread}(u)
$$

とする。

被覆の成分 $Z$ 上の重み $v$ の整数切断の格子を $\Lambda_B(Z;v)$ とする。ここで切断は直線束の各点で値を選び、局所座標変換と整合する大域的な関数に相当する。

$S_B(Z;v;t)$ はすべての指定計量で長さが $e^t$ 以下の切断の集合であり、零も含む。

旗多様体（入れ子になった部分空間の列をパラメータ化する空間）の次元を $D_{\rm fl}$、重み $u$ の直線束の幾何学的最高交点数を $\deg_Z(u)>0$ とする。原稿の体積傾きは小さい切断の個数から

$$
V_B(Z;u;t)=\limsup_{k\to\infty}
\frac{D_{\rm fl}!\log\#S_B(Z;8ku;8kt)}
{[F:\mathbb Q](8k)^{D_{\rm fl}+1}},
$$

$$
\sigma_B(Z;u)=\inf_{t\in\mathbb R}
\left(\frac{V_B(Z;u;t)}{\deg_Z(u)}-t\right)
$$

と作る。ここで $\#$ は集合の元の個数、$k$ は正整数を走り、$t$ は下限を取るときに動かす実数である。$\deg_Z(u)$ は $k,t$ に依存しない。これは有限階数の格子の $\mu$ と同じ定義ではない。

原稿の一様性仮定 w3:W3:unif は、適格な鎖、$m^2\le k$（ここでの $k$ は鎖のパラメータ）、$j<m$、レベルの素因子が高々15個の適格な深い被覆に対し、各成分の実数 $s_Z\le\sigma_B(Z;u)$ が取れて

$$
\frac1{\#\{Z\}}\sum_Z s_Z\ge-C_{\rm unif}\operatorname{err}(u,g)
$$

となる絶対定数 $C_{\rm unif}$ が存在することを要求する。

算術的Hilbert–Samuel定理は固定した適切な計量付き整数モデルで、切断の算術的体積の最高次の成長を算術的自己交点数に結び付ける。原稿はさらにモデルの塔、良い素数での交点数の厳密な差分恒等式、切断値を無限大にする極限を通じてレベル依存の定数を消去する方針を述べている。しかしこの三つの工程は原稿に証明されていない。

例えば固定したレベル $l$ ごとに $a_l(n)=l/n\to0$ でも、$l=n$ とすれば $a_n(n)=1$。固定モデルでの漸近公式だけでは一様性は得られない。

### 4.2 成分平均の比較

成分ごとに高さ $h_Z$、正の幾何学的次数 $\delta_Z$、切断格子の階数 $r_Z$ と算術的次数 $d_Z$ があるとする。

ここで $d_Z$ は $\delta(L)$ と同じ数体次数で正規化された量として扱う。以下は Hilbert–Samuel 型の次数下界を入力として、その平均を傾きへ移す実数不等式である。

<a id="lem-rhp21-component-mean"></a>

<!-- formal-statement-start -->
> **補題（成分高さの傾きへの移送）**
>
> 有限非空集合の各成分 $Z$ に実数 $h_Z,s_Z,\delta_Z,r_Z,d_Z$ があるとする。以下の実パラメータ条件を課す。

$$
D\ge0,\quad T\ge3D+5,\quad A>0,\quad R,c_s,c_c,X\ge0,
$$

$$
0\le\rho<1,\quad b_n,\delta'>0,\quad E\ge1,\quad C_1,C_2\ge0.
$$
>
> **（a）次数・階数の比較**

$$
\delta'\le\delta_Z\le\delta'/(1-\rho),\quad r_Z\ge b_n\delta_Z.
$$

> **（b）高さと体積傾きの比較**：$h_Z+c_s\ge0$、

$$
(1-\rho)\max(0,s_Z+c_s)\le h_Z+c_s+c_c,\quad
\operatorname{mean}_Z s_Z\ge-X.
$$

> **（c）次数下界**

$$
d_Z\ge b_n\delta_Z
(Th_Z-3(D+1)|h_Z|-A\log(2+|h_Z|)-R).
$$

> **（d）誤差予算**

$$
TX,Tc_c,c_s(6D+10+2T\rho)\le C_1E,\quad
A\log\max(A,1)+R\le C_2E.
$$

> このとき

$$
\frac{2\sum_Z d_Z}{\sum_Z r_Z}\ge-2(3C_1+C_2+2)E.
$$
<!-- formal-statement-end -->

### 証明の見取り図

対数を線形項で抑え、非負にずらした高さを用いて等重み平均を次数重み付き平均に移す。最後に負の分子を割るときの符号を確認する。

<!-- proof-start -->
### 証明

$H_Z=h_Z+c_s\ge0$ と置く。$|h_Z|\le h_Z+2c_s=:y_Z$ は $h_Z\ge0$ なら自明で、負なら $-h_Z\le c_s$ から従う。$y_Z\ge0$。関数 $A$ を固定し、$y\ge0$ を変数とする関数 $f_A(y)=A\log(2+y)-y$ の導関数は

$$
f_A'(y)=\frac{df_A}{dy}(y)=\frac{A}{2+y}-1.
$$

この値は $y$ の増加につれて減少する。$A\ge2$ では最大点 $y=A-2$、$A<2$ では $y=0$ だから

$$
A\log(2+y)\le y+A\log\max(A,1)+2.
$$

実際、前者の最大値は $A\log A-A+2$、後者は $A\log2<2$。これを（c）の括弧に代入すると、その下界は $ah_Z-K_0$ となる。ただし

$$
a=T-3D-4\in[1,T],\quad
K_0=(6D+8)c_s+A\log\max(A,1)+2+R.
$$

（b）より $H_Z\ge(1-\rho)(s_Z+c_s)-c_c$。成分数を $n=\#\{Z\}$ とすると（$\operatorname{mean}_Z$ はこの集合上の等重み算術平均） $\sum H_Z/n\ge(1-\rho)(c_s-X)-c_c$。$H_Z$ が非負だから（a）により

$$
\frac{\sum_Z\delta_ZH_Z}{\sum_Z\delta_Z}
\ge(1-\rho)\frac{\sum_Z H_Z}{n}
\ge(1-\rho)^2(c_s-X)-(1-\rho)c_c.
$$

$c_s$ を引き、$1-(1-\rho)^2=2\rho-\rho^2\le2\rho$ と $X,c_c\ge0$ を使えば

$$
\frac{\sum_Z\delta_Zh_Z}{\sum_Z\delta_Z}
\ge-X-c_c-2\rho c_s.
$$

従って（c）を足すと $\sum d_Z\ge-b_n K_1\sum\delta_Z$、ただし

$$
K_1=T(X+c_c+2\rho c_s)+K_0\ge0.
$$

（a）の $\sum r_Z\ge b_n\sum\delta_Z>0$ により、負の下界 $-b_nK_1\sum\delta_Z$ を割ると $ \sum d_Z/\sum r_Z\ge-K_1$。最後に（d）と $E\ge1$ から

$$
K_1\le C_1E+C_1E+C_1E+C_2E+2
\le(3C_1+C_2+2)E.
$$

倍して結論を得る。
<!-- proof-end -->

## 5. 平坦な捻りで周期主項を戻す

捻りとは直線束をテンソル積して重みを移す操作である。平坦な直線束を使う場合にも、指定した整数構造・計量のもとでの算術的次数の寄与は別に評価する。原稿の anchor weight はこの重み移動を指定する整数列 $a_\tau$。平坦切断の正規化次数の負の平均を $c_\tau$ とし、前講のCM周期 $\Omega>0$ を用いる。計量を変更するため、正規化次数の差の仮定が必要である。

<a id="lem-rhp21-flat-twist"></a>

<!-- formal-statement-start -->
> **補題（平坦捻りの周期主項評価）**
>
> 有限集合の整数 $a_\tau$、実数 $c_\tau$、整数 $p\ge q\ge0$、$\Omega>0$、$L\ge10$、$U\ge b\ge0,\ U\ge L$、非負数 $C_A,l_r,m_0,f_r,n_V,l_S$、実数 $M$ が次を満たすとする。

$$
|c_\tau+\tfrac12(p-q)\log\Omega|\le3qL,
$$

$$
|M-\sum_\tau(p-q)a_\tau\log\Omega|\le C_AU,\quad
qL\sum_\tau|a_\tau|\le C_AU,
$$

$$
l_r\le2L,\quad 2m_0\le n_V,\quad f_rn_VL\le b,\quad l_S\le40L.
$$

> 同階数 $r>0$ のHermitian格子 $\Lambda,\Lambda'$ に対し

$$
\delta(\Lambda')\ge\delta(\Lambda)+r\Theta,
$$

$$
\Theta=\sum_\tau a_\tau c_\tau-q l_r\sum_\tau|a_\tau|
-m_0 f_r(\tfrac12\log(2\pi)+l_r)-l_S
$$

> ならば

$$
\mu(\Lambda')\ge\mu(\Lambda)-M-(11C_A+83)U.
$$
<!-- formal-statement-end -->

### 証明の見取り図

数体次数で正規化した次数を傾きに直す際に2倍する。主項とモデルの主項との差と三つの損失をそれぞれ予算内に収める。

<!-- proof-start -->
### 証明

$\mu=2\delta/r$ より差は $2\Theta$ 以上。符号が未知の $a_\tau$ について絶対値で誤差を評価すると

$$
2\sum_\tau a_\tau c_\tau\ge
-\sum_\tau(p-q)a_\tau\log\Omega-6qL\sum_\tau|a_\tau|
\ge-M-7C_AU.
$$

判別式の項は $2ql_r\sum|a_\tau|\le4C_AU$。$\frac12\log(2\pi)<1$ と $L\ge10$ から $\frac12\log(2\pi)+l_r\le3L$ なので

$$
2m_0f_r(\tfrac12\log(2\pi)+l_r)\le3f_r n_V L\le3U.
$$

残る悪い素数の項は $2l_S\le80L\le80U$。以上を加えると $2\Theta\ge-M-(7C_A+4C_A+3+80)U$ となり結論を得る。
<!-- proof-end -->

## 6. 鎖全体の共体積へ

原稿の鎖の段 $1\le j\le m$（$m,k$ は正整数）に対し $p_j=k+j-1,\ q_j=m-j$、埋め込み集合 $\Phi$ の重み $w_{j\rho}$ を使い

$$
M_j^{\rm main}=\sum_{\rho\in\Phi}(p_j-q_j)w_{j\rho}\log\Omega,
\qquad U=fmbx^\varepsilon\log\log x
$$

とする。$x>1,\ \varepsilon>0,\ f,b>0$ は原稿の補助パラメータ。以下では $U\ge b\ge1$ とする。$M_j$ は基底側の格子、$D_*>0$ は原稿で共通に用いる階数パラメータ（第4節の旗多様体の次元とは別）である。

### 6.1 十七個の入力の役割

原稿 cov:main が必要とする条件を、適用先ごとに追う。上添字 all, type, core, good, bad はそれぞれ全格子、所定の局所型、比較用の核となる格子、切断後の良い格子、取り除く格子を指す。deep は被覆上の格子、$G_s(\pm c_0)$ と $u^-$ は被覆上の異なる重み・捻りに対応する格子のラベルである。

|入力|必要な内容|
|---|---|
|I1|再帰比較 $\operatorname{lcv}(M_j)/D_*\le-\mu(\Lambda_j^{\rm good})$。|
|I2|型格子は全格子の部分格子で計量は共通。直交冪等射影 $e$ に対し良い格子・悪い格子は型格子と像・核の共通部分であり、分母 $g=\lvert G_j\rvert$（有限群 $G_j$ の位数）は $ge(\Lambda_j^{\rm type})\subset\Lambda_j^{\rm type}$、$2\log g\le b$ を満たす。良い格子は非零。|
|I3|悪い階数が全型格子の階数の $3e^{-x^{\varepsilon_z/7}}$ 倍以下、$\varepsilon_z>0$。|
|I4|全格子の最大傾き $\le x^A b$。|
|I5|$b\le U,\ \lvert M_j^{\rm main}\rvert\le x^{A'}b,\ \lvert M_j^{\rm main}\rvert\le K_j,\ b\le K_j$。$j<m$ の商重み集合は非空で、整数 $T\ge3D_{\rm fl}+5$、$0\le\rho,z<1$。|
|I6|型格子の傾き $\ge$ core格子の傾き $-C_KU$。|
|I7|最終段 $j=m$ のCM評価：core格子の傾き $\ge-M_m^{\rm main}-C_DU$。|
|I8|$j<m$ で一様性仮定を満たす適格な深い被覆 $Y$ の存在。|
|I9|core格子の傾き $\ge$ deep格子の傾き $-2b$。|
|I10|$G_s(-c_0)$ の格子からdeep格子への降下写像が存在し、第3節の共通核・整数性・ノルム条件を $P=b$ で満たす。$n\operatorname{rk}\Lambda_Y^{\rm deep}\le\operatorname{rk}\Lambda_Y(G_s(c_0))$。|
|I11|正側の階数が負側の階数の $1+b/K_j$ 倍以下、負側は非零。|
|I12|deep格子は全素点で長さ $e^{K_j}$ 以下の格子元で張られる。|
|I13|[平坦捻りの周期主項評価](#lem-rhp21-flat-twist) の全条件（$l_r=\log\mathrm{rd}_E$ 等）を、入力格子 $\Lambda=\Lambda_Y(u^-)$、出力格子 $\Lambda'=\Lambda_Y(G_s(-c_0))$、主項 $M=M_j^{\rm main}$ として満たす。|
|I14|第4節の成分比較の（a）（c）と $h_Z+c_s\ge0$。$b_n=\binom{T-1}{D_{\rm fl}}$、$c_s(6D_{\rm fl}+10+T(z+2\rho))\le C_s U,\ Tc_m\le C_m U,\ A\log\max(A,1)+R\le C_{\rm HS}U$。|
|I15|第4節の（b）の点ごとの比較を $c_c=c_m+c_B\lVert u'\rVert_1$ で満たす。$c_B$ は切断値までの整数構造の比較費用。|
|I16|商重みから作る $u'$ とギャップは一様性仮定および以下の数値評価の全条件を満たす。|
|I17|成分の正規化次数から被覆格子への比較 $\mu_Y(u^-)\ge2\sum d_Z/\sum r_Z$。|

これらは原稿において証明されていない入力である。とくに I14 は固定モデルのHilbert–Samuel公式を唱えるだけでは足りず、指定した $T$・階数・重み・レベルでの下界と誤差が必要になる。

### 6.2 数値予算

原稿 cov:size の条件は、$L=x^\varepsilon\ge10,\ b=e^L,\ \log\log x\ge1,\ \ell\le9L,\ \log\mathrm{rd}_E\le2L$、$T\|u'\|_1\le834fmb,\ 1\le B\le132b,\ q\operatorname{spread}(u')\le6\|u'\|_1$、$0\le c_B\le\log B+20+44\log\mathrm{rd}_E$ である。ここで $\ell$ は誤差の重みパラメータの上界として $|\lambda_1|\le\ell$ を使う。$\log B\le L+\log132\le L+22$ なので

$$
\log B+\log\mathrm{rd}_E+\ell+6\le12L+28\le100L,
\qquad c_B\le89L+42\le100L.
$$

誤差の定義に戻り、$|\lambda_1|\le\ell$ と $q\operatorname{spread}(u')\le6\|u'\|_1$ を使うと

$$
T\operatorname{err}(u',g)
\le T\|u'\|_1(\log B+\log\mathrm{rd}_E+\ell+6)
\le83400 fmbL.
$$

同様に $Tc_B\|u'\|_1\le100L\cdot834fmb=83400fmbL$。$\log\log x\ge1$ により両者は $83400U$ 以下である。$L=x^\varepsilon$ の対応を使わなければ同じ $U$ に代入できない。

### 6.3 条件付き結合

<a id="thm-rhp21-assembly"></a>

<!-- formal-statement-start -->
> **定理（鎖の条件付き共体積評価）**
>
> 第6.1節の I1〜I17、第4.1節の一様性仮定および第6.2節の数値条件を満たす原稿の鎖を考える。定数 $C_A,C_s,C_m,C_{\rm HS},C_K,C_D,C_{\rm unif}\ge0$ はレベルに依存しないとし、$A,A'>0,\varepsilon_z>0$ は固定する。置く量は

$$
C_F=11C_A+83,\quad C_H=C_s+C_m+83400(1+C_{\rm unif}),
$$

$$
C_U=2(3C_H+C_{\rm HS}+2),\quad
C_{\rm low}=\max(C_D,2(C_F+C_U)+9),\quad
C_0=C_K+C_{\rm low}+1.
$$

> 十分大きい $x$ に対し全段 $j$ で

$$
\operatorname{lcv}(M_j)/D_*\le M_j^{\rm main}+C_0U.
$$
<!-- formal-statement-end -->

### 証明の見取り図

成分平均から捻り、降下、型比較、切断、再帰の順で傾きを移す。大きいレベルにも共通の定数であることは入力の一様性に依存する。

<!-- proof-start -->
### 証明

$j<m$ では I8 と I16 により成分平均で $X=C_{\rm unif}\operatorname{err}(u',g)$ を使える。I15 で $c_c=c_m+c_B\|u'\|_1$。第6.2節と I14 から

$$
TX\le83400C_{\rm unif}U,\quad
Tc_c\le(C_m+83400)U.
$$

また $z\ge0$ なので $c_s(6D_{\rm fl}+10+2T\rho)\le C_sU$。よって [成分高さの傾きへの移送](#lem-rhp21-component-mean) の（d）に $C_1=C_H,C_2=C_{\rm HS},E=U$ を代入でき、I17 で

$$
\mu_Y(u^-)\ge-C_UU.
$$

I13 と [平坦捻りの周期主項評価](#lem-rhp21-flat-twist) から

$$
\mu_Y(G_s(-c_0))\ge-M_j^{\rm main}-(C_F+C_U)U.
$$

$I=C_F+C_U$ と略記する。I10〜I12と I5 により [階数欠損付き降下評価](#lem-rhp21-descent) で $P=b,\lambda=K_j,\epsilon=b/K_j\le1,\ t=-M_j^{\rm main}-IU-2b$ と取れる。階数条件は I10 と I11 の合成であり、$t\le\mu_Y(G_s(-c_0))-2b$ も成立する。従って

$$
\epsilon(|t|+2K_j)\le b+IU+2b+2b=IU+5b.
$$

ここで $|M_j^{\rm main}|\le K_j$、$\epsilon K_j=b$ を用いた。降下後の傾きは $-M_j^{\rm main}-2IU-7b$ 以上。I9 でさらに $2b$ を失い、$b\le U$ より core格子の傾きは $-M_j^{\rm main}-(2I+9)U$ 以上。$j=m$ では I7 を使うため、両場合とも

$$
\mu(\Lambda_j^{\rm core})\ge-M_j^{\rm main}-C_{\rm low}U.
$$

I6 で型格子の傾きは $-M_j^{\rm main}-(C_K+C_{\rm low})U$ 以上。

[小階数切断の傾き評価](#lem-rhp21-truncation) で $L$ に相当する格子は $\Lambda_j^{\rm type}$、$M$ に相当する格子は $\Lambda_j^{\rm all}$である。切断で得られる格子 $L_1,L_0$ の対応は

$$
L_1=\Lambda_j^{\rm good},\qquad L_0=\Lambda_j^{\rm bad}.
$$

I2 はこの包含・切断を保証する。ここでは同じ文字 $L$ を数値予算の $x^\varepsilon$ の意味には使わない。

$d=e^{-x^{\varepsilon_z/7}}$ と $Q=(x^A+x^{A'}+C_K+C_{\rm low}+1)U$ を取る。指数減衰は任意のべきより速い（対数を取ると $A\log x-x^{\varepsilon_z/7}\to-\infty$）。

従って十分大きい $x$ で $d\le1/12,\ 12dQ\le U$。I2〜I5 および型格子の下界により [小階数切断の傾き評価](#lem-rhp21-truncation) の全条件を満たす。よって

$$
\mu(\Lambda_j^{\rm good})\ge
-M_j^{\rm main}-(C_K+C_{\rm low}+1)U.
$$

最後に I1 で符号を反転すると主張の上界になる。
<!-- proof-end -->

これが原稿 cov:H58 の評価である。原稿の L3 は誤差を所定の $U_j$ に収めることを求める。

$B_0=fmbx^\varepsilon$ とすれば $\log\log x\le x^\varepsilon$（十分大きい $x$）かつ $m\ge1,\ N_c\ge0$ により $U\le mx^\varepsilon(B_0+N_c)$。ただし HT の結合にはさらに格子の passage、base の比較と局所項の評価が必要であり、次講は有限素点側の費用を扱う。

## 7. 演習

### Level A

<a id="ex-rhp21-a1"></a>

#### A1. 正規化の係数

- Level: A

$F=\mathbb Q(i)$、標準計量の $O_F^2$ を $3^{-1}$ 倍した格子について次数、$\delta$、$\mu$、$\operatorname{lcv}$ を求めよ。

<!-- solution-start -->
元の次数は0。指数は $3^{2\cdot2}=81$ なので [Arakelov次数の基底独立性](../RHP18/index.md#thm-rhp18-degree-independence) より次数は $4\log3$。$n_F=1,r=2$ を代入すると

$$
\delta=2\log3,\quad\mu=2\log3,\quad\operatorname{lcv}=-4\log3.
$$
<!-- solution-end -->

<a id="ex-rhp21-a2"></a>

#### A2. 射影の分母

- Level: A

標準計量の $\mathbb Q(i)^2$ 上で $e(x,y)=((x+y)/2,(x+y)/2)$ とする。$O_F^2$ について直交性、分母 $g=2$、核格子と $(1-e)L$ の包含を確認せよ。

<!-- solution-start -->
$e^2=e$ は二成分が等しいとき再射影しても変わらないことから従う。

像 $(a,a)$ と核 $(b,-b)$ の内積は $\bar a b-\bar a b=0$。$2e(x,y)=(x+y,x+y)$ は整数環に入る。核格子は $O_F(1,-1)$。

$(1-e)(x,y)=((x-y)/2,-(x-y)/2)$ で $x-y$ は任意の整数環元を取れるので $(1-e)L=2^{-1}L_0$。したがって [小階数切断の傾き評価](#lem-rhp21-truncation) の分母比較は等号で上端に達する。ただし核階数は半分で、小階数条件は満たさない。
<!-- solution-end -->

<a id="ex-rhp21-a3"></a>

#### A3. spreadとギャップ

- Level: A

一ラベルの重み $(5,2,-1)$、$p=2$ とする。許される最大の正のギャップ、絶対値和、spread を求めよ。

<!-- solution-start -->
狭義減少であり、$a=2,3$ と異なる $b$ の差の絶対値は3または6。最小差が3なので最大ギャップは3。

[重みのspread](#def-rhp21-weight-spread) により絶対値和は $5+2+1=8$、spreadは $5-(-1)=6$。
<!-- solution-end -->

<a id="ex-rhp21-a4"></a>

#### A4. 一様性の反例

- Level: A

$l,n\ge1$ の整数に対し $a_l(n)=l/(l+n)$ とする。固定 $l$ の極限と $n$ ごとの $l$ に関する上限を求めよ。

<!-- solution-start -->
固定 $l$ では $a_l(n)=(l/n)/(1+l/n)\to0$。一方、固定 $n$ で $l\to\infty$ とすれば $a_l(n)=1/(1+n/l)\to1$、全有限 $l$ で1未満なので上限は1。よって固定レベル収束は一様収束を意味しない。
<!-- solution-end -->

### Level B

<a id="ex-rhp21-b1"></a>

#### B1. 降下の階数比

- Level: B

第3節の仮定の下で $r=10,N=12,P=1,\mu(A)=5,\lambda=2$ とする。$t=3,\epsilon=1/5$ としたとき証明途中の精密な下界と補題の下界を比較せよ。

<!-- solution-start -->
$t=\mu(A)-2P=3$、$N/r=6/5$ なので階数条件を満たす。[階数欠損付き降下評価](#lem-rhp21-descent) の証明途中の式は

$$
\mu(B)\ge(10\cdot3-2\cdot2\cdot2)/12=11/6.
$$

補題の結論は $3-(1/5)(3+4)=8/5$。差は $11/6-8/5=7/30>0$。$(N-r)/N=1/6$ を $1/5$ で置き換えたため下界が弱くなった。
<!-- solution-end -->

<a id="ex-rhp21-b2"></a>

#### B2. 成分平均の重み

- Level: B

二成分の高さが $h_1=-2,h_2=4$、次数が $\delta_1=2,\delta_2=1$ とする。$c_s=2,\rho=1/2,\delta'=1$ で第4節の重み比較を検証せよ。

<!-- solution-start -->
$\delta_Z\in[1,2]$、$H_1=0,H_2=6$ は非負。等重み平均の高さは1、次数重み付き平均は $(-4+4)/3=0$。ずらした高さについては

$$
\frac{2\cdot0+1\cdot6}{3}=2
\ge(1-\rho)(0+6)/2=3/2.
$$

このため $h$ の重み付き平均は少なくとも $3/2-c_s=-1/2$。[成分高さの傾きへの移送](#lem-rhp21-component-mean) の比較で非負化を先にする理由は、負の項に $\delta_Z\ge\delta'$ を掛けると不等号が逆になるからである。
<!-- solution-end -->

<a id="ex-rhp21-b3"></a>

#### B3. 平坦捻りの符号

- Level: B

$p=3,q=1,\log\Omega=2$、二ラベルで $a=(2,-1),c=(-2,-2)$ とする。$l_r=m_0=l_S=0$ とした数値模型で $\Theta$ と傾きの変化の下界を求めよ。

<!-- solution-start -->
$c_\tau=-\frac12(p-q)\log\Omega=-2$ で点ごとの誤差は零。$\sum a_\tau c_\tau=-4+2=-2$ なので $\Theta=-2$。

正規化次数の差が $r\Theta$ 以上なら $\mu(\Lambda')-\mu(\Lambda)\ge2\Theta=-4$。

主項は $\sum(p-q)a_\tau\log\Omega=4$ で、[平坦捻りの周期主項評価](#lem-rhp21-flat-twist) の主項と符号が逆になる。負の重みも絶対値に置き換えず主項に残す。
<!-- solution-end -->

<a id="ex-rhp21-b4"></a>

#### B4. 切断の誤差と極限

- Level: B

$d=e^{-\sqrt{x}}$、$Q=(x^3+2)U$ とする。$12dQ/U\to0$ を示し、$U>0$ が増加しても同じ判定になる理由を述べよ。

<!-- solution-start -->
$U$ を消去すると次の比になる。

$$
12e^{-\sqrt x}(x^3+2).
$$

$x\ge1$ なら $x^3+2\le3x^3$ なので対数は $\log36+3\log x-\sqrt x$ 以下となる。

$\log x/\sqrt x\to0$ より $-\infty$ へ行く。従って比は0へ収束する。

[小階数切断の傾き評価](#lem-rhp21-truncation) の損失 $12dQ$ が $U$ 以下になるのはこの比を1以下にできるからで、$U$ 自体が有界である必要はない。
<!-- solution-end -->

### Level C

<a id="ex-rhp21-c1"></a>

#### C1. 共体積予算の結合

- Level: C

第6節の結合手順を抽象的な数値模型で練習する。ある $j<m$ について $C_F+C_U=5,\ C_D=12,\ C_K=3,\ b=2,\ U=10,\ K_j=20,\ M_j^{\rm main}=-10$ とする。$12dQ\le U$ となる領域を想定し、降下の下界から共体積の上界まで計算せよ。一般定理と同じ予算式で得られる上界とも比較せよ。

<!-- solution-start -->
捻り後の傾き下界は $-(-10)-5\cdot10=-40$。降下のパラメータは $P=2,\epsilon=2/20=1/10,\lambda=20,\ t=-40-4=-44$。よって [階数欠損付き降下評価](#lem-rhp21-descent) の下界は

$$
-44-\tfrac1{10}(44+40)=-52.4.
$$

I9 で $2b=4$ を引き core は $-56.4$ 以上。I6 で $C_KU=30$ を引いて型格子は $-86.4$ 以上。切断で最大 $U=10$ を失っても良い格子は $-96.4$ 以上。I1 で符号を反転して共体積比は $96.4$ 以下である。

一方 [鎖の条件付き共体積評価](#thm-rhp21-assembly) と同じ予算式では $C_{\rm low}=\max(12,2\cdot5+9)=19$、$C_0=3+19+1=23$。

従って上界は $-10+23\cdot10=220$。粗いが各段に共通する予算である。これは格子間の傾き比較だけを抽象化した数値例である。実際の原稿では $C_F\ge83$ などの追加制約があるため、定理の実例ではない。
<!-- solution-end -->

## 8. 参照資料

- J. Adriazola, [The Alpöge Proof of the Riemann Hypothesis, §15](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec15_heights.tex), 固定版、cov:trunc, cov:descent, cov:mean, cov:twist, cov:size, cov:main, w3:W3:unif, w3:W3:L3, w3:W3:HT。
- H. Gillet and C. Soulé, *Arithmetic intersection theory*, Publ. Math. IHÉS 72 (1990), 93–174（算術的交点理論の背景）。
- S. Zhang, *Positive line bundles on arithmetic varieties*, J. Amer. Math. Soc. 8 (1995), 187–221（算術的体積・高さの背景）。
