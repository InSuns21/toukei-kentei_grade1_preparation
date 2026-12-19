# RHP47 Euler系・Stickelberger関係と捻りの同時選択

前提：[RHP25 円分塔とSelmer窓](../RHP25/index.md)、[RHP45 指標の分離とSelmer窓の局所条件](../RHP45/index.md)、[RHP46 可約残余表現・階数3と階数4の保型性](../RHP46/index.md)。

## 1. 一つずつ選べても全てに通用するとは限らない

前講では局所条件を伴う表現の保型性と余サイクルの消失を考えました。[RHP25の窓の組立て](../RHP25/index.md#prop-rhp25-window-assembly)では素数ごとの有限長の評価を同じ許容データの下で足し合わせます。ここでは複数の指標成分を一つの捻りの全ての必要な冪で制御したいと考えます。捻りとは元の群作用に一次元指標を掛けることです。

別々の捻りなら良い値を取る二つの条件でも、その選択が互いに排反であれば組み立てられません。必要なのは個別の最小値ではなく共通点です。固定稿の有限素点の議論では、まず算術的な関係を整数多項式に変換し、次に $\ell$ 冪乗根を代入して評価の悪化を抑えます。

## 2. Euler系とStickelberger関係の役割

Euler系は、体を拡大したときのコホモロジー類の間にノルム（コアストリクション）関係を課す族です。新たに許した素点での Euler 因子が現れます。具体的な係数表現と局所条件を指定して初めて、その族からSelmer群の長さを評価できます。

最も手で計算しやすい乗法的な模型を考えます。$m>1$、$q$ を $m$ と互いに素な素数、$\xi$ を原始 $mq$ 乗根、$z=\xi^q$ とします。$qj\equiv1\pmod m$ を満たす $j$ を選びます。$X^q-z$ の $q$ 根のうち唯一 $m$ 乗根となるものが $z^j$ です。残りの $q-1$ 根は全て原始 $mq$ 乗根であり、$\mathbb Q(z)$ を固定する自己同型で移り合います。$X=1$ で根の積表示を評価すると

$$
N_{\mathbb Q(\xi)/\mathbb Q(z)}(1-\xi)
=\frac{1-z}{1-z^j}.
$$

右辺は自己同型 $\sigma_q:z\mapsto z^q$ に対する $1-\sigma_q^{-1}$ の乗法作用です。分母 $1-z^j$ は $z^j\ne1$ なので非零です。これは実際の高階数のEuler系の構成を代替する式ではなく、ノルムとFrobeniusの逆が同じ関係式に現れる最小模型です。

円分体 $\mathbb Q(\mu_F)$ のGalois群を $(\mathbb Z/F\mathbb Z)^\times$ と同定し、$\sigma_b(\zeta_F)=\zeta_F^b$ とします。群環はこの自己同型を形式的に足し合わせる環です。Stickelberger元を

$$
\theta_F=\sum_{b\in(\mathbb Z/F\mathbb Z)^\times}\frac bF\,\sigma_b^{-1}
$$

と置きます。ここでは $0<b<F$ の代表を使います。$(u,F)=1$ の正整数 $u$ に対し、$\sigma_u\theta_F$ の $\sigma_b^{-1}$ での係数は $ub$ の最小正剰余を $F$ で割った値です。従って

$$
(u-\sigma_u)\theta_F
=\sum_b\left\lfloor\frac{ub}{F}\right\rfloor\sigma_b^{-1}.
$$

分数係数が消えることが重要です。古典的Stickelbergerの定理はこの整数群環元が円分体のイデアル類群を零化することを述べます（Washington, Introduction to Cyclotomic Fields, 2nd ed., Theorem 6.10）。固定稿の [odd-cocycles-reduction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/cohomath.tex) は、奇指標に対応する余サイクルの制限をクラス群経由の準同型へ変えた後、この定理を使います。指標が $\sigma_b$ で $\alpha(b)^{-1}$ なら $\sigma_b^{-1}$ で $\alpha(b)$ となり、指数の逆を落とさないことが必要です。原稿はその後Bernoulli合同と局所消失を使用して一様な零化整数を作ります。単なる零化元の存在だけでは群の有限長の上界にはなりません。

相対Gauss和のノルムにおいても、基礎体、指標、局所規格化の同定が必要です。有限体 $\mathbb F_q$ 上の非自明な加法指標 $\lambda$ と非自明な乗法指標 $\chi$ の Gauss 和 $G(\chi,\lambda)=\sum_{a\ne0}\chi(a)\lambda(a)$ を考えます。複素絶対値は

$$
|G|^2=\sum_{t\ne0}\chi(t)\sum_{b\ne0}\lambda((t-1)b)=q.
$$

実際、$a=tb$ と置くと内側は $t=1$ で $q-1$、それ以外で $-1$。非自明な乗法指標の全和は0なので $q-1-(-1)=q$ です。

これは複素絶対値であって、$\ell$ 進付値や相対体ノルムの局所評価ではありません。

局所体の有限拡大 $L/K$ の非零元 $a$ について、[ノルムと付値](../../ANF/ANF11/index.md#prop-anf11-norm-valuation)を使います。

素元正規化の付値を $v_L,v_K$、分岐指数を $e$、剰余次数を $f$ とすると、$K$ の付値の延長は $v_L/e$ です。[次数公式](../../ANF/ANF11/index.md#thm-anf11-ef-degree)で $[L:K]=ef$ なので、全埋め込みの値を足して

$$
v_K(N_{L/K}a)=ef\cdot v_L(a)/e=fv_L(a)
$$

を得ます。Gauss和による算術入力ではこれらを取り違えず、分子・分母双方の評価と導手の依存を確認します。

## 3. 多項式の評価で相殺を管理する

以降 $\ell$ は素数、$\overline{\mathbb Q}_\ell$ は $\ell$ 進数体の代数閉包、$v$ はそこへの延長付値で $v(\ell)=1$ とします。

非零元の積と和について、付値は次を満たします。

$$
v(xy)=v(x)+v(y),\qquad v(x+y)\ge\min\{v(x),v(y)\}.
$$

$v(0)=+\infty$ と約束します。

二つの付値が異なる場合は等号です。

[局所拡大の整数環](../../ANF/ANF11/index.md#def-anf11-integer-ring)を有限部分拡大ごとに考え、その合併である付値環を $\mathcal O=\{x:v(x)\ge0\}$ とします。

単元は付値0の元です。ここでの整数係数とは $\mathbb Z$ に限らず $\mathcal O$ に属する係数のことです。

多項式の評価では同じ付値の項が打ち消し合うと値の付値が増えます。例えば $g(Y)=Y-\ell$ に $Y=\ell$ を入れると零になり、分母の見積りには使えません。まず各項の最小付値だけを記録する道具を作ります。

<a id="def-rhp47-weighted-valuation"></a>

<!-- formal-statement-start -->
> **定義（重み付きGauss付値）**
>
> 素数 $\ell$、$\overline{\mathbb Q}_\ell$ の付値 $v(\ell)=1$、その付値環 $\mathcal O$、非零多項式 $g(Y)=\sum_{k=0}^d a_kY^k\in\overline{\mathbb Q}_\ell[Y]$ と実数 $w\ge0$ に対し、

$$
v_w(g)=\min_{0\le k\le d}\{v(a_k)+kw\}
$$

> と定める。ただし $v(0)=+\infty$ とする。
<!-- formal-statement-end -->


<!-- definition-example-start: def-rhp47-weighted-valuation -->
**定義の確認**

$\ell=3$、$g=3+Y$ を取ります。定数項 $a_0=3$ と一次項 $a_1=1$ の付値はそれぞれ1と0です。重み $w$ は変数 $Y$ の付値の候補を表す固定実数であり、最小化するのは係数の添字 $k$ です。定義の二つの候補は

$$
v(a_0)+0w=1,\qquad v(a_1)+w=w.
$$

従って $v_w(g)=\min\{1,w\}$。例えば $w=1/2$ なら $1/2$、$w=2$ なら1です。$y=-3$ では $v(y)=1$ にもかかわらず $v(g(y))=+\infty$ なので、定義は評価の等号を意味しません。
<!-- definition-example-end -->

<a id="prop-rhp47-gauss-product"></a>

<!-- formal-statement-start -->
> **命題（重み付きGauss付値の積公式）**
>
> 素数 $\ell$ と $\overline{\mathbb Q}_\ell$ 上の付値 $v(\ell)=1$ を固定する。非零多項式 $g,h\in\overline{\mathbb Q}_\ell[Y]$ と実数 $w\ge0$ に対して、

$$
v_w(gh)=v_w(g)+v_w(h).
$$

> また $y\in\overline{\mathbb Q}_\ell$ が $v(y)\ge w$ を満たすなら、

$$
v(g(y))\ge v_w(g).
$$
<!-- formal-statement-end -->

### 証明の見取り図

係数の畳み込みの中で最小付値を実現する項を一つに固定します。

<!-- proof-start -->
### 証明

$g=\sum a_iY^i$、$h=\sum b_jY^j$ とし、各最小値を $\mu,\nu$ とします。積の第 $k$ 係数の各項について

$$
v(a_ib_j)+kw=(v(a_i)+iw)+(v(b_j)+jw)\ge\mu+\nu
$$

です。ここで $i+j=k$ です。付値の定義に含まれる $v(x+y)\ge\min\{v(x),v(y)\}$ を有限和に繰り返し適用すると、全係数で下界が成立します。

最小値を達成する最小の添字をそれぞれ $i_0,j_0$ とします。$k=i_0+j_0$ で下界を達成する別の組 $(i,j)$ があれば両因子で最小値が達成されるため $i\ge i_0,j\ge j_0$ となります。和が $k$ なので等号は唯一です。

最小付値の項を $A=a_{i_0}b_{j_0}$、残りの和を $B$ と書けば $v(B)>v(A)$（残りがなければ $B=0$）です。

付値の不等式を $A+B$ と $A=(A+B)-B$ に適用すると $v(A+B)=v(A)$ が従います。

よって第 $k$ 係数の重み付き付値が $\mu+\nu$ に達し、積公式が成立します。

評価について、$y=0$ なら定数項の付値は最小値以上です。$y\ne0$ では $v(a_ky^k)=v(a_k)+kv(y)\ge v(a_k)+kw$ なので、各項の和も $v_w(g)$ 以上です。
<!-- proof-end -->


この積公式なら、複数の多項式の評価で生じる相殺の費用を一つの積で測れます。次の段階では、位数の候補を多くして悪い根の集中を避けます。

## 4. 根の近くを避ける

<a id="prop-rhp47-root-avoidance"></a>

<!-- formal-statement-start -->
> **命題（一変数の根回避）**
>
> 素数 $\ell$、$\overline{\mathbb Q}_\ell$ 上の付値 $v(\ell)=1$ とその付値環 $\mathcal O$、実数 $u>0$、$B\ge0$、$0<\delta<1$ を固定する。ある正整数 $H$ が存在して、任意の非零 $g\in\mathcal O[Y]$ で $v_u(g)\le B$ を満たすものに対し、位数 $\ell^h$ ($1\le h\le H$) の原始根 $\zeta$ を

$$
v(\zeta-1)\le u,\qquad
v(g(\zeta-1))\le v_{v(\zeta-1)}(g)+\delta
$$

> となるように選べる。$H$ は $g$ の次数に依存しない。
<!-- formal-statement-end -->

### 証明の見取り図

候補となる根の位数を多数用意し、同じ付値を持つ多項式の根が少ない位数を選びます。残った根との近接は有限平均で避けます。

<!-- proof-start -->
### 証明

$\rho_h=1/(\ell^{h-1}(\ell-1))$ と置きます。原始 $\ell^h$ 乗根とは位数がちょうど $\ell^h$ の根です。これらを根とする円分多項式は

$$
\Phi_{\ell^h}(X)=\frac{X^{\ell^h}-1}{X^{\ell^{h-1}}-1}
=\sum_{j=0}^{\ell-1}X^{j\ell^{h-1}}.
$$

ここで商は多項式としての等式なので $X=1$ では右端を使い、$\Phi_{\ell^h}(1)=\ell$ を得ます。すべての $\ell^h$ 乗根は剰余体で1に還元されます（標数 $\ell$ で $X^{\ell^h}-1=(X-1)^{\ell^h}$）。原始根 $\zeta$ と、$\ell$ と互いに素な正整数 $a$ について

$$
\frac{1-\zeta^a}{1-\zeta}=\sum_{j=0}^{a-1}\zeta^j
$$

は剰余体で $a\ne0$ となるので単元です。従って原始根の差 $1-\zeta^a$ の付値はすべて等しく、その個数 $\varphi(\ell^h)=\ell^{h-1}(\ell-1)$ を掛けると積 $\Phi_{\ell^h}(1)$ の付値1になります。各付値は $\rho_h$ です。

$g=c\prod_i(Y-\alpha_i)$ と代数閉包上で分解します。重複根も数え、$v(0)=+\infty$ とします。[重み付きGauss付値の積公式](#prop-rhp47-gauss-product)を一次因子ごとに適用すると、

$$
v_w(g)=v(c)+\sum_i\min\{w,v(\alpha_i)\}.
$$

$w=0$ の式との差を取れば、$w\ge0$ について

$$
v_w(g)=v_0(g)+\sum_{v(\alpha_i)\ge0}\min\{w,v(\alpha_i)\}.
$$

$g$ は整数係数なので $v_0(g)\ge0$。$\rho_h\le u$ となる添字の集合を $I_H=\{h:1\le h\le H,\ \rho_h\le u\}$ とし、付値 $\rho_h$ の根の多重集合を $R_h$ とします。相異なる $h$ に対し $\rho_h$ は相異なるので、

$$
\sum_{h\in I_H}|R_h|\rho_h\le v_u(g)\le B.
$$

調和級数の発散より $H$ を十分大きく取り $B<\delta\sum_{h\in I_H}1/(h+1)$ とできます。全ての $h$ で $|R_h|\rho_h(h+1)>\delta$ なら直前の和が $B$ を超えます。よって一つの $h$ で $|R_h|\rho_h(h+1)\le\delta$ です。

この $h$ を固定し、$\alpha\in R_h$ ごとに $F_\alpha(Y)=(Y+1+\alpha)^{\ell^h}-1$ を考えます。$v(\alpha)=\rho_h>0$ なので $1+\alpha$ は単元です。

二項展開により $Y$ の一次係数は $\ell^h(1+\alpha)^{\ell^h-1}$ で、その付値は $h+(\ell^h-1)\cdot0=h$。

重み1ではこの項の候補が $h+1$ なので、最小値 $v_1(F_\alpha)\le h+1$ です。

一方、根は全ての $\ell^h$ 乗根 $\xi$ に対する $\xi-1-\alpha$ で、全て整数的です。モニックなので [重み付きGauss付値の積公式](#prop-rhp47-gauss-product) を一次因子へ適用し、各根の非負の寄与のうち原始根に対応するものだけを残すと

$$
\sum_{\zeta\ {\rm primitive}}\min\{1,v(\zeta-1-\alpha)\}\le h+1.
$$

原始根は $1/\rho_h$ 個です。$\alpha\in R_h$ について和を取った後、原始根上で平均すると、ある原始根 $\zeta$ で切断された付値の総和が $|R_h|\rho_h(h+1)\le\delta$ となります。各項は非負で $\delta<1$ のため切断が実際に働いた項はなく、切断を外せます。

$y=\zeta-1$ とすると、$v(\alpha_i)\ne\rho_h$ の場合には $v(y-\alpha_i)=\min\{\rho_h,v(\alpha_i)\}$。残りの根の寄与の超過は高々上の総和 $\delta$ です。[積公式](#prop-rhp47-gauss-product)による重み付き付値と実際の評価との差を取ると

$$
\begin{gathered}
v(g(y))-v_{\rho_h}(g)\\
=\sum_{\alpha\in R_h}\bigl(v(y-\alpha)-\rho_h\bigr)
\le\sum_{\alpha\in R_h}v(y-\alpha)\le\delta.
\end{gathered}
$$

重複根は両方の和で重複度だけ数えます。これで結論が従います。
<!-- proof-end -->


例えば $\ell=3$ で原始9乗根を使えば $w=1/6$ です。多項式 $Y-3$ の根の付値は1なので、$v(Y)=1/6$ なら相殺は起こらず評価の付値も $1/6$。難しいのは根と評価点の付値が一致するときであり、上の命題はそのケースを平均で処理します。

## 5. 一つの指標の全ての冪を選ぶ

<a id="thm-rhp47-common-specialization"></a>

<!-- formal-statement-start -->
> **定理（捻りの同時特殊化）**
>
> 素数 $\ell$、$\overline{\mathbb Q}_\ell$ 上の付値 $v(\ell)=1$ と付値環 $\mathcal O$、正整数 $s_0,m$、実数 $0<u<1$、$\beta\ge0$、$\epsilon>0$ を固定する。ある正整数 $H$ が存在する。任意の $1\le s\le s_0$、有限個の整数係数多項式 $P_i\in\mathcal O[Y_1,\ldots,Y_s]$ と点 $x_i\in\mathcal O^s$ が

$$
v(x_{ia})\ge u,\qquad
\sum_i v(P_i(x_i))\le\beta
$$

> を満たすとする。このとき $\ell^H$ 乗根 $\zeta_1,\ldots,\zeta_s$ を全ての $i$ と $1\le j\le m$ に共通に選び、

$$
\begin{gathered}
0<v(\zeta_a^j-1)\le u,\\
v(P_i((\zeta_a^j-1)_a))\le v(P_i(x_i))+\epsilon
\end{gathered}
$$

> とできる。
<!-- formal-statement-end -->

### 証明の見取り図

異なる初期点を一座標ずつ同じ根へ動かし、増加分を総予算で抑えます。全ての冪は合成多項式の族を作ることで一回の選択にまとめます。

<!-- proof-start -->
### 証明

まず $m=1$ とし、$\delta=\min\{1,\epsilon\}/(s_0+2)$ を取ります。前の[一変数の根回避](#prop-rhp47-root-avoidance)を $B=\beta+1$ で使うための $H$ を決めます。各 $P_i$ の評価点は最初は異なってもよいとします。

まだ共通化していない第 $a$ 座標以外をその時点の点で評価して、一変数の $g_i(Y)$ を作ります。旧座標を $y_i$ とすれば $v(y_i)\ge u$。現在の評価値の総付値が $\beta+1$ 未満である限り、[重み付きGauss付値の積公式](#prop-rhp47-gauss-product)（評価の下界も含む）を適用すると

$$
v_u\Bigl(\prod_i g_i\Bigr)
=\sum_i v_u(g_i)
\le\sum_i v(g_i(y_i))<\beta+1.
$$

従って共通の $y=\zeta_a-1$ を選び、$w=v(y)\le u$ で、積について $v(g(y))\le v_w(g)+\delta$ とできます。積の評価は有限なのでどの $g_i(y)$ も非零です。[積公式と評価下界](#prop-rhp47-gauss-product)より

$$
0\le\sum_i\bigl(v(g_i(y))-v_w(g_i)\bigr)
=v(g(y))-v_w(g)\le\delta.
$$

各差も非負なので個別にも $\delta$ 以下です。また $v_w(g_i)\le v_u(g_i)\le v(g_i(y_i))$。従って各付値の増加も総付値の増加も高々 $\delta$ です。$s$ 回繰り返しても総付値は $\beta+s_0\delta<\beta+1$、各増加は高々 $s_0\delta<\epsilon$ です。

次に全ての冪を扱うため、$P_{i,j}(Y)=P_i(((1+Y_a)^j-1)_a)$ と置きます。各 $x_{ia}$ について $(1+Y)^j=1+x_{ia}$ の $j$ 個の根は全て整数的です。モニック多項式の定数項が $-x_{ia}$ なので根の付値の和は $v(x_{ia})$、一つは $u/j$ 以上です。$x_{ia}=0$ の場合は根0を選びます。このように各 $i,j$ に初期点を用意すると全座標の付値は $u/m$ 以上、評価値の総付値は $m\beta$ 以下です。

先ほどの $m=1$ の結論を半径 $u/m$、予算 $m\beta$ でこの有限族へ適用します。ここで得た $H$ と共通根が必要なものです。$v(\zeta_a-1)=\rho_h\le u/m<1/m$ であるため、$\zeta_a$ の位数 $\ell^h$ は $j$ を割りません。割るなら $\rho_h=1/\varphi(\ell^h)\ge1/j\ge1/m$ となり矛盾します。従って $b=v_\ell(j)<h$ であり、$\zeta_a^j$ の位数は $\ell^{h-b}$。その付値は

$$
v(\zeta_a^j-1)=\ell^b\rho_h\le j\,u/m\le u.
$$

合成多項式の評価が $P_i((\zeta_a^j-1)_a)$ であるため、全ての不等式が成立します。
<!-- proof-end -->


この定理では多項式の次数や実際の補助素点を決める前に $H$ を決められます。これが選択順の核心です。

## 6. 算術的な入力への接続

固定版 [finite.tex の twist-polynomials](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/finite.tex) では、CM体 $E$、$\ell$ 上を含む既定の素点集合 $S_0$、有限個のSelmerデータとStickelberger系を固定します。係数離散付値環の長さは $\operatorname{length}(\mathcal O'/\ell)=1$ に正規化されます。$\beta_i$ を各データの許容長さとします。

まず定数 $s_0$ があり、十分小さい有理数 $u>0$ と十分大きな $N$ に対して次を供給するという算術的主張が必要です。

- 互いに共役でない次数1の補助素点の集合 $Q$。$Q,\bar Q$ は交わらず $S_0$ を避け、$2|Q|\le s_0$。
- $z/\bar z$ から誘導される $\mathbb Z/\ell^N\mathbb Z$ 値の指標 $\lambda_a$。$\ell$ 上では自明で、対応する補助素点の慣性群上で全射、他の補助素点では不分岐。
- 各データに対応する整数多項式 $P_i$ と点 $x_i$。各座標の付値は $u$ 以上、$v(P_i(x_i))\le\beta_i+s_0u$。
- 評価点が実際の指標 $\psi=\prod_{a\in Q}\zeta_a^{\lambda_a}$ による特殊化であり、付値が $\beta_i+1$ 未満なら対応する可除係数Selmer群の正規化長さを上から抑えること。

ここで指定された慣性上の元を選ぶ条件は局所の類体論、補助素点の同時条件はChebotarev型の素点選択と関係します。剰余体の大きさと捩れレベルの下界も固定稿では要求されます。

算術的供給を仮定して $0<\epsilon<1$ と $s_0u\le\epsilon/2$ を満たすように選びます。[捻りの同時特殊化](#thm-rhp47-common-specialization)の入力は、許容増加 $\epsilon/2$、総予算 $\sum_i(\beta_i+1)$、冪数 $m$ です。これらから先に $H$ を決めます。

その後に $N\ge H$ を選べば、選んだ根の位数は $\ell^N$ を割るので $\psi$ が定義できます。

どの冪 $1\le j\le m$ においても

$$
v(P_i((\zeta_a^j-1)_a))\le\beta_i+s_0u+\epsilon/2
\le\beta_i+\epsilon<\beta_i+1.
$$

補助素点 $a$ での慣性生成元の像は $\zeta_a$ の $\ell$ と互いに素な冪であり、$\psi^j$ に対して位数は $\zeta_a^j$ と同じ。共役素点でも逆の指標なので位数は同じです。従って全補助素点の慣性値から来る付値の費用は高々 $2|Q|u\le\epsilon/2$。これは素点ノルムの対数で測る導手の費用とは別です。導手が大きくならないことはこの特殊化だけでは保証されず、導手依存の定数を使う場合は別に見積もります。

| 経路 | 得られる結論と必要な入力 |
|---|---|
| 円分単元のノルム関係 | この節の乗法模型では直接計算できる |
| Stickelberger元 | 整数係数の式は直接計算。クラス群の零化には古典定理と局所条件が必要 |
| Gauss和のEuler系 | 実際の捻りとノルムの規格化、導手依存、Selmer評価の対応が必要 |
| 共通の特殊化 | 多項式供給を仮定した選択は第5節の証明で得られる |

[旧稿 §17](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex) は minus 側の評価の出典としてStickelbergerとGauss和のKolyvagin系を挙げていますが、旧稿の記述はその評価を完全に証明していません。Liu Part IV–V、Rubinstein Step14(e)(f) と照合するときも、同じ表現・局所条件・正規化・特殊化であることが必要です。ここで得た多項式の定理だけから実際の全Selmer群の有限性を結論することはできません。

## 7. 演習

<a id="ex-rhp47-a1"></a>
### RHP47-A1 円分根の付値

- Level: A

$\ell=3,h=2$ で原始9乗根 $\zeta$ の $v_3(\zeta-1)$ を求めよ。

<!-- solution-start -->
**詳細解答。** [根回避の証明冒頭の原始根の付値](#prop-rhp47-root-avoidance)を用います。$\Phi_9(X)=X^6+X^3+1$ なので $\Phi_9(1)=3$。6個の原始根の差の積が3で、各付値は共役により等しい。従って $6v_3(\zeta-1)=1$、答えは $1/6$。
<!-- solution-end -->

<a id="ex-rhp47-a2"></a>
### RHP47-A2 重みの選択

- Level: A

$g=3+Y^2+9Y$、$v=v_3$ として $v_{1/4}(g),v_1(g)$ を求めよ。

<!-- solution-start -->
**詳細解答。** [重み付きGauss付値](#def-rhp47-weighted-valuation)の候補は $1,2w,2+w$。$w=1/4$ では $1,1/2,9/4$ で最小は $1/2$。$w=1$ では $1,2,3$ で最小は1。
<!-- solution-end -->

<a id="ex-rhp47-a3"></a>
### RHP47-A3 Stickelberger係数

- Level: A

$F=5,u=2$ とし、単元 $b=1,2,3,4$ で $\lfloor ub/F\rfloor$ を計算せよ。

<!-- solution-start -->
**詳細解答。** 順に $\lfloor2/5\rfloor=0,\lfloor4/5\rfloor=0,\lfloor6/5\rfloor=1,\lfloor8/5\rfloor=1$。従って整数群環元は $\sigma_3^{-1}+\sigma_4^{-1}$。$\sigma_b$ を正方向へ置き換えると指標評価も逆転するため、添字を保つ。
<!-- solution-end -->

<a id="ex-rhp47-a4"></a>
### RHP47-A4 冪の位数

- Level: A

$\ell=3$、$\zeta$ を原始27乗根とする。$\zeta^6$ の位数と $v_3(\zeta^6-1)$ を求めよ。

<!-- solution-start -->
**詳細解答。** $\gcd(27,6)=3$ なので位数は9。[原始根の付値の計算](#prop-rhp47-root-avoidance)を位数9に適用すると $1/6$ である。元の付値 $1/18$ の3倍となる。
<!-- solution-end -->

<a id="ex-rhp47-b1"></a>
### RHP47-B1 根の重複を数える

- Level: B

$v_3$ について $g(Y)=(Y-3)^2(Y^2-3)$ とする。$v_{1/4}(g),v_1(g)$ を求め、重複根の扱いを説明せよ。

<!-- solution-start -->
**詳細解答。** [積公式](#prop-rhp47-gauss-product)を使う。$Y-3$ は $\min(w,1)$、$Y^2-3$ は $\min(2w,1)$。よって $2\min(w,1)+\min(2w,1)$。$w=1/4$ で $1/2+1/2=1$、$w=1$ で $2+1=3$。根3の寄与を二度数えなければ $w=1$ の値を2と誤る。
<!-- solution-end -->

<a id="ex-rhp47-b2"></a>
### RHP47-B2 円分単元のノルム

- Level: B

$m=5,q=3$、$\xi$ を原始15乗根、$z=\xi^3$ とする。$\operatorname{N}_{\mathbb Q(\xi)/\mathbb Q(z)}(1-\xi)$ を $z$ で表せ。

<!-- solution-start -->
**詳細解答。** $X^3-z$ の3根のうち、唯一5乗根となるものは $z^2$ ($3\cdot2\equiv1\bmod5$)。残る2根が $\xi$ の $\mathbb Q(z)$ 上の共役である。3根について $(1-X)$ の積は $1-z$ なのでノルムは $(1-z)/(1-z^2)=1/(1+z)$。Euler因子 $1-\sigma_3^{-1}$ の作用を積・商で書いたものである。
<!-- solution-end -->

<a id="ex-rhp47-b3"></a>
### RHP47-B3 評価点の選択順

- Level: B

$m=4,u=1/3,\ell=2$ で、原始 $2^h$ 乗根の差の付値が $u/m$ 以下となる最小の $h$ を求めよ。$j=4$ で非自明なことを確認せよ。

<!-- solution-start -->
**詳細解答。** [原始根の付値の計算](#prop-rhp47-root-avoidance)より $1/2^{h-1}\le1/12$、すなわち $2^{h-1}\ge12$。$h=5$ が最小である。32乗根の4乗は位数8で、その差の付値は $1/4$。$1/4\le1/3$ で、位数が1ではない。
<!-- solution-end -->

<a id="ex-rhp47-b4"></a>
### RHP47-B4 ノルムと導手

- Level: B

局所体の有限拡大 $L/K$ の分岐指数を $e$、剰余次数を $f$ とし、$v_K,v_L$ はそれぞれの素元の付値を1とする。$v_L(a)=3,e=2,f=4$ のとき $v_K(N_{L/K}a)$ を求め、$\ell$ 正規化での倍率と区別せよ。

<!-- solution-start -->
**詳細解答。** [ノルムと付値](../../ANF/ANF11/index.md#prop-anf11-norm-valuation)を用います。全ての $[L:K]=ef$ 個の埋め込みで $K$ の付値を延長すると $a$ の付値は $3/e$。積を取るので $ef\cdot 3/e=3f=12$。一方 $v(\ell)=1$ に正規化した共通付値ではノルムは $[L:K]$ 倍であり、素元を1とする付値と同じ倍率ではない。導手の評価はこのノルム計算に含まれない。
<!-- solution-end -->

<a id="ex-rhp47-c1"></a>
### RHP47-C1 同時捻りの予算

- Level: C

固定稿の多項式供給を仮定する。$s_0=4$、$|Q|=2$、$m=6$、$\epsilon=1/5$、$u=1/40$ とし、各 $i$ の初期評価が $\beta_i+4u$ 以下とする。同時特殊化で追加誤差を $1/10$ に取ったとき、全6冪の評価上界と補助素点・共役素点での慣性費用を求めよ。実際のSelmer長さ評価に必要な仮定も述べよ。

<!-- solution-start -->
**詳細解答。** $4u=1/10$ です。[捻りの同時特殊化](#thm-rhp47-common-specialization)を有限個の $P_i$ と $m=6$ に適用すると、全ての $i,j$ で付値の上界は

$$
\beta_i+1/10+1/10=\beta_i+1/5<\beta_i+1
$$

となります。各素点と共役素点で慣性値の差の付値は高々 $u$ なので、合計は

$$
2|Q|u=4/40=1/10.
$$

同じ捻りの指定された全ての冪が非自明です。Selmer長さへ移るには、供給された多項式が実際の表現・局所条件・Stickelberger評価と一致し、$\beta_i+1$ 未満の評価が長さを抑えるという算術入力が必要です。慣性費用は導手のノルムの対数の上界ではありません。
<!-- solution-end -->

## 8. 次講へ

次は、この捻りを用いた局所表現の結晶的持上げと、整数格子の合同欠陥を結び付けるための条件を調べます。
