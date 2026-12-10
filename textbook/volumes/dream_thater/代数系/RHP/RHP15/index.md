# RHP15 Hecke損失と格子の余長

前提講座：[RHP14 非退化性の三つの評価機構](../RHP14/index.md)、[CATB1-05 像・余像・完全列](../../../基礎論系/CATB/CATB1-05/index.md)。

## 1. 一辺の評価を格子全体へ移す

前講では、局所のテストで検出できない方向の割合を測った。一辺で得られる良い方向の数が多くても、複数の座標で作用素を繰り返すと、分母と例外が累積する。今回は、作用の深さと例外の個数を別々に会計し、最終的な商加群の長さへ変換する。Adriazola 固定版 §12 の colength の議論を対象とする。

以下、離散付値環を $\mathcal O$、一様化元を $\pi$、分数体を $K$、剰余体を $k_0$ とする。付値 $v_\pi$ は $v_\pi(\pi)=1$ と規格化する。

以下、$p$ は $\mathcal O$ 内で非零の非単元となる素数とし、$e=v_\pi(p)>0$ と書く。従って $p=u\pi^e$（$u$ は単元）である。原資料の局所模型では $\pi^2=p$ なので $e=2$ である。前講の $v(p)=1$ という規格化とは $v_\pi=ev$ の関係にある。

格子とは、ある有限次元 $K$ ベクトル空間を張る有限自由 $\mathcal O$ 加群をいう。$\pi^aH$ は格子の全元を $\pi^a$ 倍したもの（整数 $a$ は負でもよい）である。離散付値環の非零イデアルは最小付値の元で生成されるから PID である。従って [PID 上自由加群の部分加群は自由](../../MOD/MOD2/index.md#thm-mod2-submodule-free) により格子の部分加群も有限自由である。

## 2. Smith 指数を長さに変換する

有限生成の捩れ加群 $Q$ はある整数 $h\ge0$ について $\pi^hQ=0$ を満たす。前講までの [良い方向による切断余長の上界](../RHP13/index.md#prop-rhp13-truncated-loss) で使った長さは

$$
\ell(Q)=\sum_{j\ge0}\dim_{k_0}(\pi^jQ/\pi^{j+1}Q)
$$

である。各層を剰余体上の基底に沿って一次元ずつ細分すると、単純加群 $k_0$ を商とする列が得られる。[短完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-short-exact) $0\to A\to B\to C\to0$ に対しては、$A$ の列に $C$ の列の逆像をつなぐことで $B$ の組成列を得る。組成列の長さは一定なので $\ell(B)=\ell(A)+\ell(C)$ となる。

階数とは自由加群の基底の元数をいう。部分加群 $J\subset H$ の生成元を $H$ の基底で列表示すると、その列の整数線形包が $J$ になる。

[Smith 標準形定理](../../MOD/MOD2/index.md#thm-mod2-smith-normal-form) によって、ある基底 $b_1,\ldots,b_d$ と非負整数 $s_1,\ldots,s_r$（$0\le r\le d$）で

$$
J=\bigoplus_{i=1}^r\mathcal O\pi^{s_i}b_i
$$

と書ける。単元は基底に吸収し、生成元がない方向は $s_i=+\infty$ と記す。

本講の Smith 指数は $v_\pi$ で測る整数指数であり、前講の $v(p)=1$ で測る指数の $e$ 倍である。

例えば、$H=\mathbb Z_5^3$ の部分格子 $J$ が $5e_1,5^3e_2$ で生成されるとする。$H/J$ の第三方向は自由で有限長でない。$5^2H$ を加えると、三方向の指数は $1,2,2$ となる。第一層の次元は3、第二層は2、第三層は0で、切断余長は5である。

<a id="prop-rhp15-length-layers"></a>

<!-- formal-statement-start -->
> **命題（切断余長の層表示）**
>
> $H$ を階数 $d$ の自由 $\mathcal O$ 加群、$J\subset H$ を部分加群とし、$s_i$ をその包含の Smith 指数（欠けた方向は $+\infty$）とする。整数 $t\ge0$ について

$$
\ell(H/(J+\pi^tH))
=\sum_{i=1}^d\min(s_i,t)
=\sum_{j=1}^t\#\{i:s_i\ge j\}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

基底を変えて各方向を独立にし、方向ごとの長さを深さごとの個数として数え直す。

<!-- proof-start -->
### 証明

$\mathcal O$ は PID なので [Smith 標準形定理](../../MOD/MOD2/index.md#thm-mod2-smith-normal-form) を $J$ の長方形の生成行列に適用できる。行の可逆変換は $H$ の基底変換、列の可逆変換は生成元の取り替えに対応するため、同じ包含を対角形で調べられる。$J+\pi^tH$ の第 $i$ 基底方向のイデアルは $(\pi^{\min(s_i,t)})$ である。従って商は $\mathcal O/(\pi^{\min(s_i,t)})$ の直和であり、各成分の長さを足すと第一の等式を得る。

各非負整数 $u=\min(s_i,t)$ は $1\le j\le t$ のうち $s_i\ge j$ となる個数に等しい。有限和の順序を交換すると第二の等式になる。
<!-- proof-end -->

次に、特定の深さで例外を生成する元の個数だけが分かっている場合を扱う。例えば $Q$ が三元で生成され、そのうち二元の像が深さ1で消えるなら、深い層の生成元は減る。

<a id="lem-rhp15-filtered-bound"></a>

<!-- formal-statement-start -->
> **補題（例外生成元による余長評価）**
>
> $H$ は階数 $d$ の自由 $\mathcal O$ 加群、$P\subset H$ は部分加群、$\tau,S,T,b$ は非負整数とする。各 $0\le j\le b$ について $C_j\subset H$ は有限集合で

$$
p^{\tau+jS}H\subset P+\operatorname{span}_{\mathcal O}C_j,\qquad
p^{\tau+T}H\subset P
$$

> と仮定する。$g_j=|C_j|$ とおけば

$$
\ell(H/(P\cap p^\tau H))
\le e\left(d\tau+S\sum_{j=0}^{b-1}g_j+Tg_b\right).
$$
<!-- formal-statement-end -->

### 証明の見取り図

最初の $\tau$ 層は全方向の損失である。その後は $S$ ごとに分割し、残った生成元の個数を掛ける。

<!-- proof-start -->
### 証明

自然な写像 $H/(P\cap p^\tau H)\to H/p^\tau H$ の核は $p^\tau H/(P\cap p^\tau H)$ である。後者は $H/P$ の部分加群 $\Phi_0=(P+p^\tau H)/P$ と同型なので

$$
\ell(H/(P\cap p^\tau H))=ed\tau+\ell(\Phi_0).
$$

$\Phi_j=(P+p^{\tau+jS}H)/P$ と置く。仮定より $\Phi_j$ は $C_j$ の像が生成する加群 $A_j$ の部分加群である。

全射 $\mathcal O^{g_j}\to A_j$ の下で $\Phi_j$ の逆像は自由加群 $\mathcal O^{g_j}$ の部分加群であり、[PID 上自由加群の部分加群は自由](../../MOD/MOD2/index.md#thm-mod2-submodule-free) により高々 $g_j$ 元で生成できる。その生成元の像は $\Phi_j$ を生成する。

$p^S\Phi_j=\Phi_{j+1}$ なので $\Phi_j/\Phi_{j+1}$ は高々 $g_j$ 元で生成され $p^S$ により零になる。従って $(\mathcal O/(p^S))^{g_j}$ から全射があり、その長さは高々 $eSg_j$。

最後の $\Phi_b$ も $p^T$ で零となるため $\ell(\Phi_b)\le eTg_b$。[短完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-short-exact)に長さの加法性を繰り返し使って結論を得る。$b=0$ の場合は中間の和が空となる。
<!-- proof-end -->

## 3. 軌道ごとの例外を掛け合わせる

原資料の軌道は Frobenius に対応する置換を反復して得られる位置の集合である。処理する軌道の有限集合を $V$ とし、各軌道を一つのテンソル積因子として扱う。第 $v$ 因子に基底が $d_v$ 個あり、そのうち $b_v$ 個が悪いとする。どれか一つの軌道で検出できるなら、残る例外は全ての軌道で悪い基底テンソルだけである。

<a id="lem-rhp15-product-exceptions"></a>

<!-- formal-statement-start -->
> **補題（軌道の同時例外数）**
>
> $V$ を有限集合、$H_v$ を階数 $d_v\ge1$ の自由 $\mathcal O$ 加群、$H'$ を階数 $d'\ge1$ の自由加群とする。$H=(\bigotimes_{v\in V}H_v)\otimes H'$ とし、各 $H_v$ の基底のうち高々 $\kappa_v d_v$ 個を悪い基底元と指定する（$0\le\kappa_v\le1$）。$B\subset V$ に対して全ての $v\in B$ で悪い基底テンソルの個数は

$$
d\prod_{v\in B}\kappa_v,\qquad d=d'\prod_{v\in V}d_v
$$

> 以下である。
<!-- formal-statement-end -->

### 証明の見取り図

各因子で選べる基底元の数を掛け、制約のない因子の次元も含める。

<!-- proof-start -->
### 証明

悪い基底元の実数を $b_v$ とすれば、$v\in B$ では $b_v$ 通り、それ以外は $d_v$ 通り、$H'$ は $d'$ 通りある。純テンソルは基底をなすので数は

$$
d'\prod_{v\in B}b_v\prod_{v\notin B}d_v
\le d'\prod_{v\in V}d_v\prod_{v\in B}\kappa_v.
$$

有限個の格子の直和でも各成分で同じ割合の上界が成立すれば、階数を足したものに同じ割合を掛ければよい。
<!-- proof-end -->

例えば $d_1=4,d_2=5,d'=2$、悪い個数が1と2なら $d=40$ であり、同時例外は $1\cdot2\cdot2=4$。二つの割合の和 $1/4+2/5$ ではなく積 $1/10$ がここに現れる。

原資料では格子の組 $L=((L_v)_v,L')$ に群 $\Gamma$ が作用し、形式 $F$ は $F(\gamma L)=\gamma F(L)$ を満たす。軌道代表 $L$ の安定化群（$L$ を固定する群の元の集合）が自明なら、代表での値を任意に指定できる。実際 $\gamma L=\gamma' L$ なら $\gamma'^{-1}\gamma$ は $L$ を固定し、$\gamma=\gamma'$ となるためである。代表の数が有限なら、値の格子の有限直和が形式の格子になる。

各座標で縮小格子、基準格子、拡大格子を使い分ける。以下の $H(\sigma)$ では、各座標 $v$ に状態 $\sigma_v=-,0,+$ を指定する。状態の変更は他の座標を固定したまま行う。$H_0=H(0,\ldots,0)$ とする。$\sigma_B$ は $B$ だけを $-$ とした状態である。

<a id="def-rhp15-slot"></a>

<!-- formal-statement-start -->
> **定義（三状態の格子比較）**
>
> 有限集合 $V$ の各座標に三状態を割り当てた $\sigma\in\{-,0,+\}^V$ を考える。同じ有限次元 $K$ 空間内の格子族 $H(\sigma)$ と非負整数 $t_v$ が、各 $v\in V$ について任意の他座標の状態を固定したとき

$$
H(-)\subset H(0)\subset H(+),\qquad
\pi^{t_v}H(+)\subset H(0),\qquad
\pi^{t_v}H(0)\subset H(-)
$$

> を満たすとき、三状態の格子比較を満たすという。ここで括弧内は第 $v$ 座標の状態だけを表す。さらに各 $K$ 線形作用素 $y_v$ が、他座標の状態の任意の固定について $y_vH(+)\subset H(-)$ を満たすなら、第 $v$ 座標だけを縮小状態に変更した格子へ写せる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp15-slot -->
**定義の確認**

 一座標で $H(0)=\mathcal O$, $H(-)=\pi\mathcal O$, $H(+)=\pi^{-1}\mathcal O$, $t=1$, $y(z)=\pi^2z$ とする。包含は $\pi\mathcal O\subset\mathcal O\subset\pi^{-1}\mathcal O$、二つの比較は $\pi H(+)=H(0)$ と $\pi H(0)=H(-)$、作用も $yH(+)=H(-)$ となり、全条件が成立する。二座標ではこれらをテンソル積に取り、一方の作用を他方の恒等写像と組み合わせれば、他方の状態は変わらない。
<!-- definition-example-end -->

## 4. 検出を繰り返すための会計

座標 $v$ の Hecke 作用素を $y_v$ とする。原資料では $y_v=p^{A_r}T_{r,v}$ であり、$r$ は辺の型、$A_r$ は整数化のための指数、$T_{r,v}$ は第 $v$ 座標に入る型 $r$ の辺の始点の値を足す作用素である（[局所辺と中点格子](../RHP13/index.md#def-rhp13-edge-midpoint)）。異なる座標の有限和を交換できるので $y_vy_{v'}=y_{v'}y_v$ となる。

一辺の非退化性から得られる深さ $D$（非負整数）の検出を同時例外の評価と組み合わせる。$B\ne\emptyset$ とし、$H_B=H(\sigma_B)$ とする。

$\sigma_B[v\leftarrow+]$ は $\sigma_B$ の第 $v$ 座標だけを $+$ に置き換えた状態である。$\operatorname{span}_{\mathcal O}G_B$ は例外集合 $G_B\subset H_B$ の整数線形包である。以下、$\operatorname{span}$ も $\mathcal O$ 上の線形包を指す。

以下の包含が局所で成立することが重要である。

$$
p^D H_B\subset
\sum_{v\in B}y_v H(\sigma_B[v\leftarrow+])
+\operatorname{span}G_B,
$$

$$
|G_B|\le d\prod_{v\in B}\kappa_v.
$$

なぜこの形か。代表での値を基底テンソルで指定する。ある $v\in B$ で良い基底方向なら、前々講の [良い方向による切断余長の上界](../RHP13/index.md#prop-rhp13-truncated-loss) の入力である深さ $D$ の対角的検出を、その座標の始点に支えを持つ形式へ持ち上げる。他の代表への漏れが $\pi^cH_B$ に入ると仮定する。$c>eD$ なら、右辺を $Q$ と書いて $p^DH_B\subset Q+\pi^cH_B$ から

$$
p^DH_B\subset Q+\pi^{c-eD}p^DH_B
$$

を得る。$A=(Q+p^DH_B)/Q$ と置くと $A\subset\pi^{c-eD}A$ であり、逆包含は加群性から成立する。よって反復により $A\subset\pi^{n(c-eD)}(H_B/Q)$ が全ての $n\ge1$ で成立する。有限生成加群の Smith 分解では自由成分の任意の冪の共通部分は零、捩れ成分の十分深い冪も零である。よって漏れを除去できる。全座標で悪いテンソルだけを $G_B$ に入れれば [軌道の同時例外数](#lem-rhp15-product-exceptions) の評価となる。これは原資料の lemmaJ の機構であり、辺からの持ち上げと漏れの評価を仮定している。

各作用を $m$ 回ずつ行うことが目標だが、全部を完了できない場合に備え、第 $v$ 座標を残す代償 $p^{S_v}$ を許す。$m\ge1$、$S_v\ge0$ は整数とし、$S=\max_v S_v$ と置く。全座標が空なら $S=0$ と約束する。次の像の和を用いる。

<a id="def-rhp15-hecke-span"></a>

<!-- formal-statement-start -->
> **定義（重み付きHecke像格子）**
>
> 有限自由 $\mathcal O$ 加群 $H$ を保つ互いに可換な $\mathcal O$ 線形作用素 $(y_v)_{v\in V}$、非負整数 $S_v$、整数 $m\ge1$ に対し

$$
P(H)=\sum_{B\subset V}
p^{\sum_{v\notin B}S_v}\left(\prod_{v\in B}y_v^m\right)H
$$

> と定める。空積は恒等作用素である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp15-hecke-span -->
**定義の確認**

 $H=\mathbb Z_5^2$、$V=\{1\}$、$m=2,S_1=3$ とする。標準基底 $e_1,e_2$ に関して $y_1e_1=e_1,\ y_1e_2=5^2e_2$ と定める。これを行列で書いたものが $y_1=\operatorname{diag}(1,5^2)$ である。任意の $a,b\in\mathbb Z_5$ に対して

$$
y_1(ae_1+be_2)=ae_1+5^2be_2\in H.
$$

従って $H$ を保ち、一作用素なので可換性も満たす。定義の二項は

$$
5^3H=5^3\mathbb Z_5e_1+5^3\mathbb Z_5e_2,
\qquad y_1^2H=\mathbb Z_5e_1+5^4\mathbb Z_5e_2.
$$

同じ基底で独立に和を取れるので、各方向のイデアルは $(5^3,1)=(1)$ と $(5^3,5^4)=(5^3)$。従って $P(H)=\mathbb Z_5 e_1+5^3\mathbb Z_5 e_2$ で、余長は3である。空集合の項があるので一般にも $p^{\sum_v S_v}H\subset P(H)$ となり、$P(H)$ は全階数を持つ。
<!-- definition-example-end -->

<a id="thm-rhp15-walk"></a>

<!-- formal-statement-start -->
> **定理（軌道の反復と例外数）**
>
> [三状態の格子比較](#def-rhp15-slot) を満たす格子族と、同定義の包含 $y_vH(+)\subset H(-)$ を満たす互いに可換な $K$ 線形作用素 $y_v$ を考える。$\pi^2=p$ とし、$m\ge1$、$D,S_v\ge0$、$0\le\beta\le|V|$ は整数とする。$d=\operatorname{rk}H_0$ と置く。各 $|B|=\beta+1$ に対して有限集合 $G_B\subset H(\sigma_B)$ が存在し、次を満たすと仮定する。

$$
p^D H(\sigma_B)\subset
\sum_{v\in B}y_vH(\sigma_B[v\leftarrow+])
+\operatorname{span}_{\mathcal O}G_B.
$$

$$
|G_B|\le d\prod_{v\in B}\kappa_v,\qquad 0\le\kappa_v\le1.
$$

> $S=\max_{v\in V}S_v$（空集合なら $0$）、$\tau_0=m\sum_v(t_v+D+1)$ とし、[重み付きHecke像格子](#def-rhp15-hecke-span) を $H_0$ に適用すれば、有限集合 $C_\beta\subset H_0$ が存在して

$$
p^{\tau_0+\beta S}H_0\subset P(H_0)+\operatorname{span} C_\beta,
$$

$$
|C_\beta|\le d\,m^{\beta+1}
\sum_{|B|=\beta+1}\prod_{v\in B}\kappa_v
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

未完了の座標のうち先頭 $\beta+1$ 個だけを開く。状態の変更費用と作用の回数を記録し、未完了が $\beta$ 以下になると残りの代償を支払って停止する。

<!-- proof-start -->
### 証明

$V$ に順序を固定し、各座標に作用をすでに適用した回数 $i_v$ を割り当てる。初期値は全て0で、$i_v=m$ を完了と呼ぶ。

三状態の比較により

$$
y_vH(0)\subset y_vH(+)\subset H(-)\subset H(0)
$$

だから、各作用素は $H_0$ を保ち $P(H_0)$ が定義できる。項は $y^iz$（$y^i=\prod_v y_v^{i_v}$）として保持し、$z$ の所属状態も記録する。

未完了が $\beta+1$ 個以上なら、その先頭 $\beta+1$ 個を $B$ とする。次の不変条件を保つ：$B$ 外の状態は0、$B$ 内は $-,0,+$ のいずれかで、$+$ なら $i_v\ge1$。

まず $B$ 内で状態0の座標を $\pi^{t_v}$、状態 $+$ の座標を $\pi^{2t_v}$ で $-$ へ移す。既に $-$ なら費用は0である。局所包含を使うためさらに $\pi^{2(D+1)}$ を掛ける（$p^D=\pi^{2D}$ なので十分）。合計費用の指数を $c$ とすれば

$$
\pi^c z=\sum_{v\in B}y_vz_v+g,\qquad
z_v\in H(\sigma_B[v\leftarrow+]),\quad
g\in\operatorname{span}G_B.
$$

両辺に $y^i$ を適用し、可換性から右辺の第 $v$ 項を $y^{i+\mathbf e_v}z_v$ と書く。$\mathbf e_v$ は第 $v$ 成分が1で他が0の回数ベクトルである。

その座標が完了した場合は、追加の $\pi^{t_v}$ を掛けて状態 $+$ を0に戻す。追加分を同じ分岐の他項にも掛けても、格子や例外の線形包は保たれる。例外 $y^ig$ は以後展開しない。

この操作では各分岐で回数の和が1増えるから、高々 $m|V|$ 回で停止する。各座標は最初に開くとき $t_v$、中間の反復で高々 $(m-1)2t_v$、完了時に $t_v$ を使う。

従ってその状態変更費用は高々 $2mt_v$。局所包含の費用は全体で高々 $2(D+1)m|V|$。合計は $2\tau_0$ である。

停止時の未完了集合を $U$ とする。$|U|\le\beta$ である。未完了座標の状態が $+$ なら既に $i_v\ge1$ であり、$y_vH(+)\subset H(-)\subset H(0)$。状態が $-$ または0の場合も作用後は0に属する。従って $F=(\prod_{v\in U}y_v^{i_v})z\in H_0$ であり

$$
p^{\sum_{v\in U}S_v}y^iz
=p^{\sum_{v\in U}S_v}
\left(\prod_{v\notin U}y_v^m\right)F
\in P(H_0).
$$

必要な追加費用は $\pi$ 指数で高々 $2\beta S$ である。初期項に $\pi^{2(\tau_0+\beta S)}$ を掛けておけば、各分岐で費用をこの指数から引き、残った非負の指数を係数に使える。厳密には、停止項が残余予算の冪を掛けると $P(H_0)$ に入ることを起点に、有限の分岐木を葉から根へ戻る。上の包含式の各子に残余予算を配分し、余った冪を係数として掛けることで、根の項は $P(H_0)$ と例外の線形包の和に入る。

例外が出る時点では $B$ より後ろの未完了座標は未開封で $i_v=0$ である。最後の $B$ の元より前で $B$ に含まれない座標は完了して $i_v=m$。最後の元より後ろには完了座標もない。実際、一度開いた座標は完了するまで先頭 $\beta+1$ 個に残り、新しく開く座標の順序は前から後へ進むからである。よって $B$ を固定すると可能な回数ベクトルは高々 $m^{\beta+1}$ 個である。

各例外 $y^ig$ は $H_0$ に属する。これは $G_B\subset H_B\subset H_0$ と $y_v$ が $H_0$ を保つことによる。そこでそれらの生成元 $y^iG_B$ を全て集めて $C_\beta$ とすれば

$$
|C_\beta|\le m^{\beta+1}\sum_{|B|=\beta+1}|G_B|.
$$

局所の個数評価を代入し結論を得る。最初から $|V|\le\beta$ なら空集合の項 $p^{\sum_vS_v}H_0$ だけで十分なので $C_\beta=\emptyset$ とできる。
<!-- proof-end -->

## 5. 例外の総和とレベル比較

$M\subset H_0=M^{\mathrm{na}}$ は同じ $K$ 空間を張る格子で、両者を $y_v$ が保つとする。実際の整数構造 $M$ と計算に便利な $H_0$ には比較指数 $e_p$ があり、$p^{e_p}H_0\subset M$ とする。

例えば二つの因子 $A_j\subset B_j$ で $p^{w_j}B_j\subset A_j$ なら、純テンソル $b_1\otimes b_2$ に対し

$$
p^{w_1+w_2}(b_1\otimes b_2)
=(p^{w_1}b_1)\otimes(p^{w_2}b_2)
\in A_1\otimes A_2.
$$

全純テンソルの線形包を取ると、比較指数が足し算になる。$M$ から $H_0$ に移った後にこの費用を一度支払えば、例外生成元も $M$ に戻せる。

<a id="thm-rhp15-local-colength"></a>

<!-- formal-statement-start -->
> **定理（Hecke損失から局所余長への移行）**
>
> [軌道の反復と例外数](#thm-rhp15-walk) の格子族・作用素を考え、同定理の局所包含と例外数評価を全ての非空集合 $B\subset V$ に対して仮定する。さらに $M\subset H_0$ は同じ階数 $d$ を持ち $y_vM\subset M$、$p^{e_p}H_0\subset M$（$e_p\ge0$ は整数）とする。$W\subset K\otimes M$ は $K$ 部分空間とし、$M^r=M\cap W$ と置く（上付き $r$ はこの部分格子を表すラベルであり冪ではない）。

$$
\sigma=m\sum_v\kappa_v\le\frac12,\qquad
\tau=e_p+\tau_0,\qquad
N=P(M)\cap p^\tau M\cap W.
$$

> このとき

$$
N\subset p^\tau M^r,\qquad
\ell(M^r/N)\le e d(\tau+2S\sigma).
$$
<!-- formal-statement-end -->

### 証明の見取り図

例外生成元の個数は階乗付きで減少する。それを深さの層に沿って足し、実際の格子への比較と部分空間への制限を行う。

<!-- proof-start -->
### 証明

[軌道の反復と例外数](#thm-rhp15-walk) を $\beta=0,\ldots,|V|$ に適用する。$\kappa_v\ge0$ だから $(\sum_v\kappa_v)^j$ を展開すると、相異なる $j$ 添字の積は各々 $j!$ 回出現し、それ以外の項も非負である。従って

$$
m^j\sum_{|B|=j}\prod_{v\in B}\kappa_v
\le \frac{\sigma^j}{j!}\le\sigma^j.
$$

次に $p^{e_p}P(H_0)\subset P(M)$ は各項で作用とスカラー倍が可換であることから成立する。$M\subset H_0$ なので

$$
p^{\tau+\beta S}M
\subset P(M)+\operatorname{span}(p^{e_p}C_\beta).
$$

例外は $M$ 内にあり、個数は高々 $d\sigma^{\beta+1}$。$\beta=|V|$ では空である。空集合の項により $p^{\sum_vS_v}M\subset P(M)$ であり、[例外生成元による余長評価](#lem-rhp15-filtered-bound) に $b=|V|, T=\sum_vS_v$ を代入できる。ゆえに

$$
\ell(M/(P(M)\cap p^\tau M))
\le ed\left(\tau+S\sum_{j=1}^{|V|}\sigma^j\right).
$$

$0\le\sigma\le1/2$ より有限和は $\sigma/(1-\sigma)\le2\sigma$ 以下。

最後に [体部分空間に適合する格子基底](../RHP13/index.md#lem-rhp13-saturated-basis) により $M^r$ は $W$ を張る自由格子である。$p^\tau z\in W$ なら $p^{-\tau}$ は $K$ の元なので $z\in W$。従って $p^\tau M\cap W=p^\tau M^r$。また $M^r\hookrightarrow M$ が誘導する商写像

$$
M^r/N\longrightarrow M/(P(M)\cap p^\tau M)
$$

の核は $N/N=0$ である。部分加群の長さは全体以下だから所望の評価が得られる。
<!-- proof-end -->

例として $d=100,e=2,\tau=7,S=12,\sigma=1/4$ なら上界は $2\cdot100(7+6)=2600$。$e$ を落とすと正規化の異なる付値で長さを測ったことになる。また $\sigma$ が $1/2$ より大きいとき、$\sigma/(1-\sigma)\le2\sigma$ の部分は使えない。

## 6. 局所から大域へ、そして残る入力

数体 $E$ の整数環上の同階数の格子 $\Lambda\subset M_E$ を考える。商 $Q=M_E/\Lambda$ が有限なら、各極大イデアル $\mathfrak p_w$ の冪で零となる成分に分かれる。これは商を零にする整数イデアルの素イデアル分解と、中国剰余定理による直交する射影から得られる。

例えば二つの互いに素なイデアル $I,J$ で $IJQ=0$ なら $a\in I,b\in J,a+b=1$ を取り、$q=aq+bq$ と分ける。前者は $J$、後者は $I$ で零になり、両方で零になる元は $q=(a+b)q=0$ である。

各成分を局所化・完備化しても、対応する有限剰余環は変わらない。剰余体の大きさを $q_w=p_w^{f_w}$、局所余長を $\ell_w$ とすると、各一次元の組成因子の位数は $q_w$ だから

$$
[M_E:\Lambda]=\prod_w q_w^{\ell_w},\qquad
\log[M_E:\Lambda]=\sum_w f_w\ell_w\log p_w.
$$

ここで $w$ は有限素点、$p_w$ はその下の有理素数、指数は加群の商の位数、$f_w$ は剰余次数（剰余体の $\mathbb F_{p_w}$ 上の次元）である。

局所で $e_w=v_{\pi_w}(p_w)$ とし、共通の上界 $\ell_w\le e_wd L_p$ が $p$ 上の全ての場所で成立するとする。このとき $\sum_{w\mid p}e_wf_w=[E:\mathbb Q]$ を使うと、

$$
\sum_{w\mid p}f_w\ell_w\log p
\le dL_p\log p\sum_{w\mid p}e_wf_w
=d[E:\mathbb Q]L_p\log p.
$$

従ってその素数の対数指数の上界が得られる。これは有限場所の損失であり、無限場所のノルムや傾きの評価は別に必要である。

原資料との対応を整理する。

| 入力 | 本講で扱った部分と残る条件 |
| --- | --- |
| F1–F5, LP | 代表での値、状態比較、可換作用、例外生成、部分空間の切断。具体的な辺のテストと漏れの上界は先行講の条件を要する。 |
| L2 | $p^{e_p}M^{\rm na}\subset M$。固定版 §12 の nabladelta と cor:L2 は最高重み格子の比較を扱う。輸送された格子が原構成の整数構造に一致することが必要。 |
| Z1 | 大きい尺度 $x$、$\varepsilon>0$ について $x\ge x_0$、$e\ge1$、$P_0\ge3$、$X''\ge2^{e+2}$、$\Pi\le\exp(x^{\varepsilon/4})$。固定版 prop:Z1 は最後の条件を多項式的な上界から導く。 |
| L7 | 補助素数 $T_u$ で別の格子 $N^T_w\subset M^r_w$ が存在し、$\ell_w/e_w\le d_M\lambda_T$ となるという入力。通常の軌道評価で代用しない。 |

L2 の指数の算術部分を確認する。支配的な整数重み $\lambda=(\lambda_1\ge\cdots\ge\lambda_k)$ に対し、原資料の一因子の比較指数は

$$
w(\lambda)=\binom{k}{2}
\lfloor\log_p(\lambda_1-\lambda_k+k-1)\rfloor
$$

である（$k\ge2$）。一因子での比較の仕組みも確認する。標数0の分裂体上の既約最高重み表現 $U$ を取り、最高重みベクトル $u$ と、$u$ に1、他の重み空間に0を与える双対ベクトル $u^*$ を選ぶ。整数形式 $\mathcal U_{\mathbb Z}$ は根作用素の割冪と対角作用素の二項多項式で生成される包絡代数の部分環である。$\Delta=\mathcal U_{\mathbb Z}\mathcal O u$、$\Delta'=\mathcal U_{\mathbb Z}\mathcal O u^*$、$\nabla=\{x\in U:\eta(x)\in\mathcal O\ \forall\eta\in\Delta'\}$ とする。

Kostant の順序付き基底定理を入力とすると、整数形式は負根の割冪、対角の二項多項式、正根の割冪の順序積で張られる。正根作用は最高重みベクトルを消し、対角部分は整数値を取り、負根は重みを下げる。従って $u^*(\Delta)\subset\mathcal O$。双対作用では整数形式の反転（根作用素を負にし積の順序を逆にする写像）が整数形式を保つので、$\eta\in\Delta'$ は $\Delta$ に整数値を取る。これにより $\Delta\subset\nabla$。

$U\otimes U^*=\operatorname{End}(U)$ 上の不変射影を $P_0$ とする。前講で使った跡による射影の式は $P_0(A)=(\operatorname{tr}A/\dim U)I$ である。$\Delta\otimes\Delta'$ が重みごとに分解され割冪を保つこと、および極値射影子の分母評価を入力とする。この表現の各重み成分の絶対値は $\lambda_1-\lambda_k$ 以下なので、前講の根ごとの二項係数の評価を用いると、$p^{w(\lambda)}P_0$ が $\Delta\otimes\Delta'$ を保つ（正根は $\binom k2$ 本、重み0での根の高さは $k-1$ 以下）。

$u\otimes u^*$ の跡は $u^*(u)=1$ なので

$$
\frac{p^{w(\lambda)}}{\dim U}I
=p^{w(\lambda)}P_0(u\otimes u^*)
\in\Delta\otimes\Delta'.
$$

右辺の任意の元 $\sum_i u_i\otimes\eta_i$ は $x\in\nabla$ を $\sum_i\eta_i(x)u_i\in\Delta$ に送る。上式を適用してさらに整数 $\dim U$ を掛けると $p^{w(\lambda)}x\in\Delta$。従って $p^{w(\lambda)}\nabla\subset\Delta\subset\nabla$ を得る。

この論証は引用した表現論の条件の下で成立し、実際の形式の格子がこの構成と一致することを別途要求する。

$\lambda_1-\lambda_k+k-1\le a^2$、$a\ge1$ なら $w(\lambda)\le k^2\log_p a$。高々 $f$ 因子なら合計は $fk^2\log_p a$ 以下である。

$C_e\ge1$（固定定数）として $e_p=\lceil C_efk^2\log_p a\rceil$ を取ると、$fk^2\log_p a\ge1$ の下で $e_p\le(C_e+1)fk^2\log_p a$ となる。最後の条件は天井関数の誤差1を吸収するために使った。

Z1 では固定版の $\Pi\le\max(x^{403},x^{C_c},K_0)$（$C_c$ は固定定数、$K_0>0$ は固定定数）を入力とする。$x>1$、$\delta=\varepsilon/4>0$ とする。積分変数 $t$ に対して $t\ge1$ なら $t^{-1}\le t^{\delta/2-1}$ であるから

$$
0\le\log x=\int_1^x\frac{dt}{t}
\le\int_1^x t^{\delta/2-1}\,dt
=\frac{2}{\delta}(x^{\delta/2}-1).
$$

ここで $\log$ は自然対数であり、$\delta$ は固定する。両辺を $x^\delta$ で割ると

$$
0\le\frac{\log x}{x^\delta}
\le\frac{2}{\delta}(x^{-\delta/2}-x^{-\delta})
$$

となるので、$x\to\infty$ で中央の比は0に収束する。従って $\max(403\log x,C_c\log x,\log K_0)\le x^\delta$ が十分大きい $x$ で成立し、指数を取ると Z1 の最後の条件になる。原資料の多項式上界を作るための節点・重みの存在はこの極限計算とは別である。

L7 の $\lambda_T=C_TN_Tm(a/k+b')/4$ は補助素数での階数・重みに関わる損失を表す。通常の素数では本講の $\tau+2S\sigma$、補助素数では $\lambda_T$ を使い、重複計上しない。自然言語版の残存責務と形式証明の別経路を混同しない。短縮 Lean 版の elementary_divisors_length は RHP13 で述べた異なるパラメータの評価であり、ここで証明した条件付き定理をその型と同一視することはできない。

## 7. 演習

### Level A

<a id="ex-rhp15-a1"></a>

#### A1. 切断余長

$\mathcal O=\mathbb Z_3$、$J\subset\mathcal O^4$ の Smith 指数が $0,2,4,+\infty$ とする。$t=3$ の切断余長と各層の次元を求めよ。

- Level: A
- ID: RHP15-A1

<!-- solution-start -->
**詳細解答。** [切断余長の層表示](#prop-rhp15-length-layers) より指数は $0,2,3,3$。$j=1,2,3$ でそれぞれ $3,3,2$ 方向が残る。余長は $0+2+3+3=8=3+3+2$。
<!-- solution-end -->

<a id="ex-rhp15-a2"></a>

#### A2. 同時例外の数

三因子の階数が $4,6,5$、悪い基底元数が $1,2,1$、残余因子の階数が2とする。第1、第3因子がともに悪い基底テンソルの数を求めよ。

- Level: A
- ID: RHP15-A2

<!-- solution-start -->
**詳細解答。** 全階数は $4\cdot6\cdot5\cdot2=240$。第1と第3では各1通り、第2は制約がないので6通り、残余因子は2通り。従って $1\cdot6\cdot1\cdot2=12$。これは [軌道の同時例外数](#lem-rhp15-product-exceptions) の $240(1/4)(1/5)=12$ と一致する。
<!-- solution-end -->

<a id="ex-rhp15-a3"></a>

#### A3. 三状態の比較

$H(0)=\mathcal O^2$、$H(-)=\pi^2H(0)$、$H(+)=\pi^{-2}H(0)$、$y=\pi^4 I$ とする。$t=2$ で比較条件を確認し、$t=1$ ではなぜ失敗するか述べよ。

- Level: A
- ID: RHP15-A3

<!-- solution-start -->
**詳細解答。** [三状態の格子比較](#def-rhp15-slot) の順序の包含は $\pi^2H(0)\subset H(0)\subset\pi^{-2}H(0)$。$\pi^2H(+)=H(0)$、$\pi^2H(0)=H(-)$、$yH(+)=\pi^2H(0)=H(-)$ で全条件が成立する。$t=1$ では $\pi H(+)=\pi^{-1}H(0)$ が $H(0)$ に含まれず、$\pi^{-1}(1,0)$ が反例である。
<!-- solution-end -->

<a id="ex-rhp15-a4"></a>

#### A4. 二作用素の像の和

$H=\mathbb Z_5^2$、$y_1=\operatorname{diag}(1,5^2)$、$y_2=\operatorname{diag}(5,1)$、$m=1,S_1=2,S_2=3$ とする。$P(H)$ の余長を求めよ。

- Level: A
- ID: RHP15-A4

<!-- solution-start -->
**詳細解答。** 二つの作用素は同じ標準基底で対角行列となり、各基底方向に整数を掛けるので $H$ を保ち、互いに可換である。[重み付きHecke像格子](#def-rhp15-hecke-span) の四項は

$$
5^5H,\quad 5^3y_1H,\quad 5^2y_2H,\quad y_1y_2H.
$$

それぞれの基底方向の指数対は $(5,5),(3,5),(3,2),(1,2)$ となる。同じ基底での和なので各方向で最小を取ればよく、 $P(H)=5\mathbb Z_5e_1+5^2\mathbb Z_5e_2$。余長は $1+2=3$。
<!-- solution-end -->

### Level B

<a id="ex-rhp15-b1"></a>

#### B1. 深さ別の上界

$e=2,d=20,\tau=3,S=4,b=2,T=10$、$g_0=5,g_1=1,g_2=0$ とする。補題の仮定が成立するとき余長を評価せよ。最後の例外が零でない場合と比較せよ。

- Level: B
- ID: RHP15-B1

<!-- solution-start -->
**詳細解答。** [例外生成元による余長評価](#lem-rhp15-filtered-bound) の第一部分は $ed\tau=120$。二層の上界は $2\cdot4(5+1)=48$、末尾は $2\cdot10\cdot0=0$。従って168以下。もし $g_2=1$ しか保証できなければ末尾に20が加わり188となる。この比較は指定された包含を満たす場合の上界であって、等号を主張していない。
<!-- solution-end -->

<a id="ex-rhp15-b2"></a>

#### B2. レベル比較の合成

$p=3,k=3,a=9$、三因子の重みの両端差が $7,25,79$ とする。L2 の一因子の比較を仮定して合計指数を求め、一般上界と比較せよ。

- Level: B
- ID: RHP15-B2

<!-- solution-start -->
**詳細解答。** $k-1=2$ なので対数の引数は $9,27,81$、床関数は $2,3,4$。$\binom32=3$ より指数は $6,9,12$、合計27。全引数は $a^2=81$ 以下であるため一般上界は $fk^2\log_3a=3\cdot9\cdot2=54$。純テンソル上で $3^{27}$ を各因子の $3^6,3^9,3^{12}$ に分配できるため比較包含が得られる。
<!-- solution-end -->

<a id="ex-rhp15-b3"></a>

#### B3. 剰余次数を含む指数

ある二次数体で素数3が二つの素点に分解し、各 $e_w=f_w=1$、局所余長が2と4であるとする。素数3の指数への寄与を計算せよ。別の素数5が惰性で $e_w=1,f_w=2$、余長3なら全指数はいくらか。

- Level: B
- ID: RHP15-B3

<!-- solution-start -->
**詳細解答。** 剰余体の位数は3の両素点で3であるから寄与は $3^2\cdot3^4=3^6=729$。5の素点では剰余体の位数は $5^2=25$ であり寄与は $25^3=5^6=15625$。他の場所で余長が零なら全指数は $3^65^6=15^6=11390625$。局所余長3をそのまま5の指数にすると剰余次数の係数2を失う。
<!-- solution-end -->

<a id="ex-rhp15-b4"></a>

#### B4. 軌道反復の費用

三座標で $m=2,t_v=1,2,3$、$D=1$、$S_v=4,5,6$、$\beta=1$ とする。反復定理の基準深さと停止費用を算出せよ。

- Level: B
- ID: RHP15-B4

<!-- solution-start -->
**詳細解答。** [軌道の反復と例外数](#thm-rhp15-walk) より $\tau_0=2((1+2)+(2+2)+(3+2))=24$。

状態変更の $\pi$ 指数は高々 $2m(1+2+3)=24$、包含の費用は高々 $2(D+1)m|V|=24$ で、合計48は $p$ 指数24に等しい。

未完了は高々1座標なので追加の $p$ 指数は $\beta S=6$。総予算は $p$ 指数30、$\pi$ 指数60である。
<!-- solution-end -->

### Level C

<a id="ex-rhp15-c1"></a>

#### C1. 局所余長の組立て

二座標の格子族が反復定理の仮定を満たすとし、$d=160,e=2,m=2,D=1,t_1=1,t_2=2,S_1=4,S_2=5,\kappa_1=1/16,\kappa_2=1/8,e_p=3$ とする。各 $\beta=0,1,2$ の例外数の上界を求め、幾何級数による余長評価と実際の有限和による評価を比較せよ。飽和部分格子 $M^r$ に制限できる理由も示せ。

- Level: C
- ID: RHP15-C1

<!-- solution-start -->
**詳細解答。** [軌道の反復と例外数](#thm-rhp15-walk) により $\tau_0=2(1+1+1+2+1+1)=14$、$\tau=17$、$S=5$、$\sigma=2(1/16+1/8)=3/8\le1/2$。例外数は

$$
g_0\le160\cdot2(1/16+1/8)=60,
$$

$$
g_1\le160\cdot4(1/16)(1/8)=5,\qquad g_2=0.
$$

[例外生成元による余長評価](#lem-rhp15-filtered-bound) を用いると基準部分 $2\cdot160\cdot17=5440$ に残り $2\cdot5(60+5)=650$ を足して6090以下。[Hecke損失から局所余長への移行](#thm-rhp15-local-colength) の幾何級数による上界は

$$
2\cdot160(17+2\cdot5\cdot3/8)=6640.
$$

有限和の方が550小さい。[体部分空間に適合する格子基底](../RHP13/index.md#lem-rhp13-saturated-basis) により $M^r=M\cap W$ は自由格子である。$N=M^r\cap(P(M)\cap p^\tau M)$ なので、包含からの商写像の核は零である。長さの単調性によりどちらの上界も $M^r/N$ に適用できる。さらに $p^\tau M\cap W=p^\tau M^r$ なので得られた格子は所定の深さを満たす。
<!-- solution-end -->

## 8. 次講へ

局所の良い方向を大域的に使うには、余長を抑えるだけでなく、十分な数の独立な周期を構成しなければならない。次講では Bessel–Poincaré 級数による保型周期の積分表示を扱う。

### 参考文献

- J. Adriazola, [The Alpöge Proof of the Riemann Hypothesis, 固定版 §12](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec12_loss.tex)。特に slots, lemmaJ, walk, layers, colength, cor:L2, prop:Z1 および L7。
- L. Sernau et al., [GRH Lean proof, 固定版](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh)。New/UpperBound/ElementaryDivisors と New/Reduction/ShortAndEnough は別経路の読解先である。
