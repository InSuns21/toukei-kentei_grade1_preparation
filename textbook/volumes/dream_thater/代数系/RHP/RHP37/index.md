# RHP37 Hecke射影・局所分母と短形式の生成

## 1. 何を同時に実現するのか

[RHP36の有限次数の局所ジェット下界](../RHP36/index.md#thm-rhp36-lower)で得た素数ごとの利得は、入力全体の整性と同じではない。[RHP13のLPから良い基底方向への移行](../RHP13/index.md#thm-rhp13-lp-directions)と[RHP15のHecke損失から局所余長への移行](../RHP15/index.md#thm-rhp15-local-colength)では、悪い方向を捨てる代わりに格子の指数を支払った。本講では可読版Leanの Theorem A の組立てを追う。短い元が源空間を張ること（A(a)）と、その像の有限族の分母を小さい行列式で除けること（A(b)）を別々に証明する。

以下、許容データを一つ固定する。源空間を $X$、その分岐部分を $S$、標的空間を $Y$ とし、複素次元を $d_X,d_S,d_Y$ とする。素数 $p$ の上の埋め込み $\iota$ ごとに付値 $v_\iota(p)=1$ を用いる。整性とは付値が非負であることをいう。格子の座標は各場所で指定された整構造に従う。無限場所での大きさは二乗ノルムで測るので、スカラー $c$ を掛けると $|c|^2$ が現れる。

## 2. 有限群の射影の分母

レベルの剰余群 $G=\prod_w GL_r(\mathbb F_{q_w})$ が作用する。ここで $w$ は選ばれた有限場所、$q_w$ は剰余体の元の数である。群環は形式的な和 $\sum_t a_t[t]$ に積 $[t][u]=[tu]$ を入れた代数で、作用は線形に拡張する。良い表現成分だけを残すため、中心にある冪等元を使う。

<a id="def-rhp37-projection"></a>

<!-- formal-statement-start -->
> **定義（分母を払った中心射影）**  
> 有限群 $G$ の複素群環において、選んだ相異なる既約複素表現の指標の集合を $I$ とする。指標 $\chi$ は表現行列の跡、$n_\chi=\chi(1)$ は次元である。次の元を取る。

$$
e=\frac1{|G|}\sum_{t\in G}
   \left(\sum_{\chi\in I}n_\chi\chi(t^{-1})\right)[t],
\qquad Q=|G|e.
$$

> $Q$ を分母を払った中心射影とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp37-projection -->
**定義の確認**

位数2の群 $G=\{1,t\}$、$t^2=1$ で符号表現だけを選ぶと $e=(1-t)/2$、$Q=1-t$。実際 $e^2=(1-2t+t^2)/4=e$ で、任意の元と可換である。交換行列 $t(x,y)=(y,x)$ で作用させると

$$
Q(x,y)=(x-y,y-x).
$$

$e(1,0)=(1/2,-1/2)$ は2進整数格子に入らないが、$Q(1,0)=(1,-1)$ は入る。像は同じ直線でも整数構造は違う。
<!-- definition-example-end -->

<a id="prop-rhp37-projection-bound"></a>

<!-- formal-statement-start -->
> **命題（中心射影の整性とノルム損失）**  
> 上記の有限群と指標集合について $e$ は中心冪等元である。$Q$ の係数は代数的整数であり、任意の複素埋め込みで絶対値は $|G|$ 以下である。
>
> 群作用が指定された局所整格子を保つなら $Q$ も保つ。また各平行移動後のベクトルの二乗ノルムが $M\ge0$ 以下なら、その $Q$ による和の二乗ノルムは $|G|^4M$ 以下となる。
<!-- formal-statement-end -->

### 証明の見取り図

有限群の作用を平均して既約成分を分ける。有限位数の行列の固有値は1の冪根なので、係数の整性と絶対値評価を同時に得る。

<!-- proof-start -->
### 証明

指標は共役類上で一定なので $e$ は中心にある。既約表現 $V_\psi$ 上で中心元はスカラーとして作用する（Schurの補題）。指標の直交関係を使うと、そのスカラーの $n_\psi$ 倍である跡は

$$
\operatorname{tr}(e|_{V_\psi})
=\sum_{\chi\in I}n_\chi\frac1{|G|}
  \sum_{t\in G}\chi(t^{-1})\psi(t)
=\begin{cases}n_\psi&\psi\in I,\\0&\psi\notin I.\end{cases}
$$

従って正則表現で $e^2=e$。正則表現は忠実なので群環でも成立する。各 $t$ の有限位数を $h$ とすると表現行列は $T^h=1$ を満たす。標数0では $z^h-1$ の根は相異なるため固有値は1の冪根で、その跡は代数的整数である。複素埋め込みは1の冪根を1の冪根へ送るから $|\sigma(\chi(t))|\le n_\chi$。正則表現における既約表現の重複度は $n_\chi$ なので

$$
|\sigma(Q_t)|\le \sum_{\chi\in I}n_\chi^2
\le \sum_{\chi}n_\chi^2=|G|.
$$

代数的整数は各有限場所で非負付値を持つ。したがって整格子内の各平行移動を $Q_t$ 倍して加えても整格子にとどまる。無限場所ではノルムの三角不等式を各項に繰り返す。各平行移動を $v_t$ と書くと

$$
\left\|\sum_t\sigma(Q_t)v_t\right\|
\le \sum_t |G|\sqrt M=|G|^2\sqrt M.
$$

両辺を二乗すれば主張を得る。
<!-- proof-end -->

実際の良い型の選択（どの既約成分を使うか）は固定版の LabelsAndIndexTypes とその群論入力に従う。ここで証明したのは、その選択後の射影の分母とサイズである。型の選択そのものがすべての Hecke 検出条件を保証するわけではない。

レベルの指数も計算する。$GL_r(\mathbb F_q)$ の列ベクトルを順に選ぶ。先に $j$ 本の独立な列を選んだなら、それらの張る空間の元は $q^j$ 個で、次の列はその外にある $q^r-q^j$ 個から選べる。従って

$$
|GL_r(\mathbb F_q)|=\prod_{j=0}^{r-1}(q^r-q^j)
\le q^{r^2}.
$$

終端レベルの剰余類数を $H$ とする。安定化群の位数の逆数で重みづけする類和では、各重みは1以下である。従って各点の二乗ノルムが $M$ 以下なら射影後の全二乗ノルムは $H|G|^4M$ 以下。固定版 ArchimedeanSize のレベル評価は $H\le\exp(x^{30})$ と $x^{30}+4\log|G|\le x^{99}$ を与える。これで射影の追加対数損失が $x^{99}$ 以下になる。これは局所の余長ではなく無限場所の費用である。

## 3. 短い源形式を作る

分岐部分を得る操作には射影の除算を使わなくてもよい。$N$ を分岐レベルの素数、$f$ を無限場所の数とする。源空間には $N$ の上の選択された $f$ 個の有限場所に対応する可換な巡回作用 $T_i$ があり、各作用は $T_i^{N-1}=1$ を満たす。固定版は一つずつ固定部分の次元を評価する。積群全体が正則表現であることまでは必要としない。

各 $T_i$ について平均が零である部分を同時に取り出す。平均には $1/(N-1)$ が含まれるので、整性の保持には差分を用いる。

<a id="thm-rhp37-ramifying"></a>

<!-- formal-statement-start -->
> **定理（分岐部分の整数差分生成）**  
> $L\ge2$ とする。有限次元複素ベクトル空間 $X$ の可換な線形作用素 $T_1,\ldots,T_f$ は $T_i^L=1$ を満たすとする。各平均作用素を

$$
A_i=\frac1L\sum_{j=0}^{L-1}T_i^j
$$

> とし、$S=\bigcap_i\ker A_i$ とする。このとき

$$
S=\operatorname{im}\prod_{i=1}^f(1-T_i),
\qquad \dim S\ge\dim X-\sum_i\dim\ker(1-T_i).
$$

> 各作用が局所整格子を保ち、各点での二乗ノルムの一様上界を変えないとする。整な生成族の二乗ノルム上界が $B$ なら、差分の積による $S$ の生成族は整で、上界は $4^f B$ となる。
<!-- formal-statement-end -->

### 証明の見取り図

各巡回因子で定数成分だけを差分が消す。残りの成分では差分は可逆なので、平均零の共通部分をちょうど生成する。

<!-- proof-start -->
### 証明

各 $T_i$ の最小多項式は $z^L-1$ を割り、その根は相異なる。従って各 $T_i$ は対角化できる。可換性から、一つの作用素の固有空間は他の作用素で保たれるので、固有空間ごとに次の作用素を対角化する操作を繰り返せば同時固有基底を得る。

同時固有ベクトルの $T_i$ に対する固有値を $\lambda_i$ とする。$\lambda_i^L=1$ なので、$A_i$ の固有値は $\lambda_i=1$ なら1、それ以外なら等比級数の和により0。一方 $1-T_i$ の固有値は $1-\lambda_i$ で、$\lambda_i=1$ の場合だけ零である。よって $\lambda_i\ne1$ が全ての $i$ で成立する基底方向を差分の積がちょうど張り、これが $S$ である。除外される方向は少なくとも一つの $i$ で $\lambda_i=1$ となる方向である。その個数は各固定部分の次元の和以下となる。

整性は $u-T_i u$ が整格子内の差であることから従う。各点において $\|u-T_i u\|\le2\sqrt B$ なので二乗上界は $4B$。$f$ 回繰り返すと $4^fB$ となる。生成族の線形包の像は写像の像に等しいため、得られた族は $S$ を張る。
<!-- proof-end -->

正則表現はこの評価を具体化する模型である。例えば積群 $(\mathbb Z/3\mathbb Z)^2$ の正則表現では、各巡回因子の基底を $u_j$ とし、原始3乗根 $\zeta$ を使って $\sum_{j=0}^2\zeta^{-aj}u_j$ を作ると固有値は $\zeta^a$ となる。各因子で非零添字が2通りずつだから9次元のうち4次元が残る。

実際の源空間では、$K_0$ を源のレベル、$K_i$ を $K_0$ と $T_i$ に対応するスカラー元で生成したレベルとする。固定版 ShortColumns の N_sub_one_le_relIndex_levelX の評価は

$$
[K_i:K_0]\ge N-1
$$

である。スカラー元の最初の $N-1$ 個の冪が $K_0$ の異なる剰余類に属するからである。

両レベルが自由なら、$K_i$ の二重剰余類一つの上に $[K_i:K_0]$ 個の $K_0$ の類がある。実際、二つの代表 $gk,gk'$ が同じ類になるなら、左の有理点は $gK_i g^{-1}$ に属する。

安定化群の自明性から、この有理点は単位元でなければならない。従って各類の値空間の次元が同じであることから、$K_i$ 固定形式の次元は $d_X/[K_i:K_0]$ となる。

$T_i$ 固定形式はその部分空間なので、

$$
\dim\ker(1-T_i)\le \frac{d_X}{N-1}
$$

となる。

[分岐部分の整数差分生成](#thm-rhp37-ramifying)を適用し、

$$
d_S\ge (1-f/(N-1))d_X.
$$

許容データの $f/(N-1)\le1/2$ の下で $d_X\le2d_S$ を得る。

### 3.1 自由なレベルでの生成

源形式を二重剰余類ごとの値で記述する。自由なレベルとは各代表元で安定化群が自明であるレベルで、このとき一つの類に支持を持つ形式（デルタ形式）の値を独立に指定できる。定値の関数を適当に選べるという意味ではない。各類で整数構造を移送したベクトルを選ぶ必要がある。

固定版 ShortColumns の短基底入力を用いる。CM体 $E$ の無限場所数を $f$、源の階数を $k$、異なるイデアル（逆イデアルが跡に関する整数双対を与えるイデアル）に属する正整数を $D_0=q_1d$ とする。各類の代表 $g$ に対し、$g^{-1}Y(g)$ が有限場所で整行列となる可逆行列 $Y(g)\in GL_k(E)$ を、全複素埋め込みで各成分が

$$
C_0=6D_0(fk)^2
$$

以下となるように選べる。この定数がどこから出るかを確認する。固定版 FirstMinimumShortBases の議論を標準正定値空間に限定して追う。

**短基底の構成。** 有限アデールのユニタリ行列 $g$ に対し、次の格子を無限場所の実座標空間に埋め込む。

$$
L=E^k\cap g\widehat{\mathcal O}_E^k.
$$

実次元は $n=2fk$。$L$ は全階数の格子であり、[Hermitian格子とその双対](../RHP7/index.md#def-rhp7-integral-dual) の意味で各有限場所で自己双対である。

実座標に移した任意の全階数格子 $\Gamma\subset\mathbb R^n$ に対し、内積が全ての格子点で整数となるベクトルの集合を用いる。

$$
\Gamma^*=\{y\in\mathbb R^n:\langle y,z\rangle\in\mathbb Z
\ \text{for all }z\in\Gamma\}.
$$

例えば $\Gamma=2\mathbb Z\times3\mathbb Z$ なら、条件は $2y_1,3y_2\in\mathbb Z$ なので $\Gamma^*=\frac12\mathbb Z\times\frac13\mathbb Z$。一般に $\Gamma=A\mathbb Z^n$ なら条件は $A^{\mathsf T}y\in\mathbb Z^n$ であり、$\Gamma^*=(A^{-1})^{\mathsf T}\mathbb Z^n$ となる。

$L$ の実内積は Hermitian 形式の跡の半分である。跡をペアリングにした双対は $\mathfrak d_E^{-1}L$ である。ここで $\mathfrak d_E$ は異なるイデアル。局所で $g$ がユニタリなので標準格子の跡双対を $g$ で移して得られる。

従って実格子 $\Lambda=(2/D_0)L$ の実内積双対は

$$
\Lambda^*=D_0\mathfrak d_E^{-1}L\subset L.
$$

包含は $D_0\in\mathfrak d_E$ から従う。$L$ の非零ベクトル $v$ について $h(v,v)$ は全正の代数的整数である。その全実埋め込みの積は正整数なので1以上、相加相乗平均からそれらの和は $f$ 以上である。これが $\|v\|^2$ だから、$\Lambda^*$ の非零ベクトルの長さは少なくとも1である。

[Minkowskiの凸体定理](../../NDA/NDA3/index.md#thm-nda3-minkowski) を使った格子の短ベクトル評価を確認する。$n$ 次元の全階数格子 $\Gamma$ の最短非零長を $\lambda_1(\Gamma)$ とする。一辺 $2s/\sqrt n$ の原点中心の立方体で $s<\lambda_1(\Gamma)$ とすれば非零格子点を含まない。凸体定理の対偶から体積は $2^n\operatorname{covol}(\Gamma)$ 以下であり、$s$ を最短長へ近づけると

$$
(\lambda_1(\Gamma)/\sqrt n)^n
\le \operatorname{covol}(\Gamma).
$$

上で構成した実内積の整数双対にも同じ式を適用する。基底行列 $A$ と双対の基底行列 $(A^{-1})^{\mathsf T}$ の行列式の絶対値の積は1なので、共体積の積も1である。二つの不等式を掛けて $n$ 乗根を取ると

$$
\lambda_1(\Gamma)\lambda_1(\Gamma^*)\le n.
$$

従って双対最短長が1以上なら、$\Gamma$ に長さ $n$ 以下の非零ベクトルがある。

次にその最短ベクトル $v$ に垂直な超平面に直交射影する。最短ベクトルは原始的（別の格子ベクトルの2倍以上ではない）なので格子基底に補える。従って射影格子も全階数である。射影格子の双対は $\Gamma^*\cap v^\perp$ である。これは $y\perp v$ に対し、射影を $P_\perp$ と書けば $\langle y,P_\perp z\rangle=\langle y,z\rangle$ となることから分かる。よって双対最短長は1以上のままである。

次元に関する帰納法により、任意の点は格子点から距離 $n^2$ 以下にあることを示す。次元0なら距離0。次元 $n$ ではまず超平面への射影を、帰納法で距離 $(n-1)^2$ 以下に近似する。その格子点の持ち上げから残る $v$ 方向の係数を最も近い整数に丸めると、残差の長さは $\|v\|/2\le n/2$。二つの誤差を足しても $(n-1)^2+n/2\le n^2$ である。

これを $\Gamma=\Lambda$ に適用する。長さ $3n^2$ 以下の $\Lambda$ のベクトルが実空間を張らないとすると、その張る空間に直交する単位ベクトル $u$ がある。$2n^2u$ に距離 $n^2$ 以下の格子点 $z$ を取れば、次を得る。

$$
\|z\|\le3n^2,\qquad \langle z,u\rangle\ge n^2>0.
$$

これは直交性と矛盾する。従ってこれらの短いベクトルが実空間を張る。

元の尺度へ戻すと、$L$ の次の長さ以下のベクトルが実空間を張る。

$$
3n^2D_0/2=6D_0(fk)^2.
$$

これらが $E^k$ を $E$ 上で張らないなら、その全てを消す非零の $E$ 線形汎関数がある。一つの複素埋め込みに移しても非零のままで、実座標空間に延長した線形汎関数が短いベクトル全部を消すことになり矛盾する。

よって $E$ 上の基底を $k$ 本選べる。それを列とする $Y(g)$ は可逆で、各列は $L$ に属し、各成分の絶対値は列の長さ以下である。これが $C_0$ の由来である。

この入力がなぜ短い形式を作るかを対称冪の座標で確認する。次数 $a_\tau$ の対称冪において $v(z)=z^{\otimes a_\tau}$ を取る。双対の線形汎関数がすべての $v(z)$ を消すなら、その評価は零多項式でなければならない。実際、各変数に $a_\tau+1$ 個の異なる1の冪根を取れば、一変数の根の個数の定理を変数ごとに繰り返して、全係数が零となる。よってこれらの評価ベクトルが対称冪を張る。全場所のテンソル積でも、各場所の生成族の純テンソルが張る。

1の冪根はすべての有限場所で単元であり、複素絶対値は1である。$Y(g)$ の作用を掛けると、有限場所での格子座標では $g^{-1}Y(g)$ の作用になる。整数係数の多項式表現だから整性が保たれ、$Y(g)$ が可逆であるため生成性も保たれる。

無限場所では $z$ の各成分の絶対値が1以下なら、$Y(g)z$ の各成分は $kC_0$ 以下。従って

$$
\|Y(g)z\|^2\le k^3C_0^2\le C_0^5
$$

となる。最後は $k\le C_0$ による。対称テンソルの二乗ノルムはこの値の $a_\tau$ 乗なので、場所全体の積は $C_0^{5\sum_\tau a_\tau}$ 以下。固定版は一般の Weyl 評価ベクトルと行列式因子まで含む上界 $C_0^{6M}$ を用いる。ここで $M=kf+fa$ と取る。前者は行列式因子の費用、後者は重みの箱数の上界である。一般の上界は ShortColumns の入力、上の対称冪の計算はその仕組みを表す。

各類にこの族を配置したデルタ形式は、自由なレベルで安定化群による平均を要しない。全類のデルタ形式の生成性と第3節の[分岐部分の整数差分生成](#thm-rhp37-ramifying)を組み合わせると、分岐部分 $S$ は整数的な短形式で張られる。

以下の組立てには、固定版の許容データで得られる具体的な上界を使う。$a,b>0$、$b>1$ とし、

$$
E_0=fa(\log b)^3,\qquad
4^fC_0^{6M}\le\exp(E_0)
$$

とする。したがって $S$ を張る整な族の各元は全複素埋め込み・全評価点で二乗ノルム $\exp(E_0)$ 以下に取れる。

## 4. 局所利得の切捨てと総損失

$g_p$ を要求する実数の利得、$\epsilon_p\ge0$ を許す誤差とし、有限集合 $F$（小さい非分解素数と分岐レベル $N$）の外では両方が零とする。源形式から得る鎖の値に $v_\iota\ge g_p-\epsilon_p$ という評価を持つとき、この下界を相殺する有理数を作る。整数指数への丸めが必要であり、負の利得も許す。

<a id="def-rhp37-normalizing"></a>

<!-- formal-statement-start -->
> **定義（利得を相殺する有理数）**  
> 有限素数集合 $F$ と実数 $g_p,\epsilon_p$（$\epsilon_p\ge0$）に対し、

$$
h_p=\lfloor g_p-\epsilon_p\rfloor,\qquad
c_B=\prod_{p\in F}p^{-h_p}
$$

> と置く。$F$ 外で $h_p=0$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp37-normalizing -->
**定義の確認**

$F=\{3,5\}$、$g_3-\epsilon_3=2.4$、$g_5-\epsilon_5=-0.2$ とする。$h_3=2,h_5=-1$ なので $c_B=5/9$。3進付値は $-2$、5進付値は $1$ で、元の下界に加えるとそれぞれ $0.4,0.8$。どちらも非負になる。負の値を零に向けて丸めると、5進の $-0.2$ を補えない。
<!-- definition-example-end -->

<a id="prop-rhp37-normalizing"></a>

<!-- formal-statement-start -->
> **命題（局所相殺と丸め費用）**  
> [利得を相殺する有理数](#def-rhp37-normalizing)について、$v_\iota(p)=1$ の任意の場所 $\iota$ で、$v_\iota(u)\ge g_p-\epsilon_p$ なら $v_\iota(c_Bu)\ge0$ である。また

$$
\log c_B\le
-\sum_{p\in F}g_p\log p
+\sum_{p\in F}\epsilon_p\log p+\sum_{p\in F}\log p.
$$
<!-- formal-statement-end -->

### 証明の見取り図

素数ごとの付値では他の素数は単元になる。一方、実数の対数は全素数の指数を足す。

<!-- proof-start -->
### 証明

$v_\iota(c_B)=-h_p$ なので $v_\iota(c_Bu)\ge g_p-\epsilon_p-h_p\ge0$。床関数の性質から $-h_p<1-g_p+\epsilon_p$。各 $\log p>0$ を掛けて足し、

$$
\log c_B=-\sum_{p\in F}h_p\log p
\le\sum_{p\in F}(1-g_p+\epsilon_p)\log p
$$

を得る。空集合でも非厳密不等号は成立する。
<!-- proof-end -->

### 4.1 誤差の和が小さいことを確かめる

Liu v2 §7.1 の誤差評価の算術部分を追う。$B=\log b$、$a=xb$ とする。$p<x_1$ の非分解素数では

$$
\epsilon_p\le\frac{2faB^2}{p}
\begin{cases}m&p\equiv\pm1\pmod m,\\1&\text{それ以外},\end{cases}
$$

$N\ge x_1$ では $\epsilon_N\le2mfb$、その他では零とする。ここでは $m\ge2$、$W\ge3$、$\log x_1\le W$、$B>W^6$、$m^2<4x$、$\log N\le25mB$ を仮定する。

通常の和は $\sum_{n\le x_1}1/n\le1+\log x_1$。合同条件の素数 $p=jm\pm1$ について、$j\ge1$ なら $p\ge jm/2$ より $m/p\le2/j$。$j=0$ では素数にならない。両符号を別々に数えても合同条件分は $4(1+\log x_1)$ 以下。従って通常分を合わせて

$$
\sum_{p<x_1}\epsilon_p\log p
\le10faB^2W(1+W).
$$

$N$ の分を加え $E_0=faB^3$ で割ると

$$
\frac{\sum_p\epsilon_p\log p}{E_0}
\le\frac{10W(1+W)}B+\frac{50m^2}{xB^2}
<\frac{10(1+W)}{W^5}+\frac{200}{W^{12}}<1.
$$

最後は $W\ge3$ に対し両項が減少し、$W=3$ の値が $40/243+200/531441<1$ であることによる。この算術評価と、局所解析で各 $\epsilon_p$ の上界を得ることは別の段階である。

固定版 Lean の divisibilityError は局所定理が選ぶ誤差で、すべての有限部分集合で $\sum_p\epsilon_p\log p\le E_0$ を満たす。Liu の明示上界と同じ誤差関数だと仮定する必要はない。さらに $g_N=0$、$\sum_{p\in F}\log p\le b$ を使う。後者は $\lceil x_1\rceil x_1+\log N\le b$ から従う。$G_0=\sum_{p\in F}g_p\log p$ と置けば

$$
\log c_B\le-G_0+E_0+b.
$$

## 5. Theorem A(a)：短い生成族の像

同じ写像を固定して無限場所と有限場所を比較する。$Z$ を射影前の保型形式の空間とし、$P:S\to Z$ を源形式からPoincaré級数で保型形式を作る線形写像とする。力学系の断面への帰還写像とは別の構成である。

既習の [seesaw identity](../../AFR/AFR21/index.md#thm-afr21-seesaw-identity) は二つの周期積分を交換する。本講では、固定版 ShortAndEnough の exists_lowerChain_poincare_eq が与える具体的な鎖の等式を入力とする。非零スカラー $c_{\rm ss}$ はこの等式の規格化係数である。各 $s\in G$ について

$$
U_s=Q\,s\,c_{\rm ss}^{-1}P,\qquad P_s=c_B U_s:S\to Y
$$

と置く。$Q$ の中心性から $P_s=sP_1$。$\Theta_\vartheta:Y\to Y_\vartheta$ は捻り $\vartheta$ に対する終端への鎖の写像、$1$ は自明な捻りとする。入力する鎖の等式は射影前の形式に対して

$$
\operatorname{lowerChain}_{\vartheta}(c_{\rm ss}^{-1}P\phi)
=B_\vartheta\phi
$$

を与える。右辺は源から始まる合成鎖である。ここで全 $\phi$ に共通の鎖データを使用する。射影を施した鎖は、合成鎖の整数的な右平行移動を $Q$ の係数で足したものに等しい（固定版 ArchimedeanSize）。測度とこの恒等式の構成は次講で扱う。

固定版 ShortAndEnough の記号に対応させ、$H_{\rm main}$ を mainAmount、$R$ を totalRemainder とする。前者は重みごとの無限場所のサイズと素数和の差を $mk$ 倍して足した量、後者は長い重みの素数和と基準値との差の和である。いずれも今は同じ許容データから決まる実数である。合成鎖の点ごとの二乗ノルムに対する入力は、源の二乗ノルム上界 $\exp(E_0)$ の下で

$$
\|B_1\phi\|_{\rm point}^2
\le \exp(H_{\rm main}-mR+2G_0+2E_0)
$$

である。この評価は全複素埋め込み・全評価点で成立する。

<a id="thm-rhp37-short"></a>

<!-- formal-statement-start -->
> **定理（Theorem A(a) の短形式評価）**  
> 上の許容データ、短い整な源生成族、合成鎖のサイズ評価、seesaw 恒等式、レベル評価および第4節の総誤差・丸め費用の上界が成立するとする。さらに

$$
x^{99}+4E_0+2b\le fa(\log b)^4
$$

> とする。このとき $S$ は全有限場所で整な元 $\phi$ のうち、任意の $s\in G$ および複素埋め込み $\sigma$ に対して次を満たす元で張られる。

$$
\|\Theta_1 P_s\phi\|_\sigma^2
\le\exp(H_{\rm main}-mR+fa(\log b)^4).
$$
<!-- formal-statement-end -->

### 証明の見取り図

源の短さに鎖のサイズ評価を適用し、射影の費用を加える。有限場所から作った有理数は無限場所の $2G_0$ を相殺する。

<!-- proof-start -->
### 証明

第3節で構成した整な源生成族の一元 $\phi$ を取る。第5節で仮定した鎖の等式の右辺に $B_1\phi$ を代入し、その点ごとの二乗ノルム評価を左辺に移す。[中心射影の整性とノルム損失](#prop-rhp37-projection-bound)と類和のレベル評価により

$$
\|\Theta_1 U_s\phi\|_\sigma^2
\le\exp(H_{\rm main}-mR+2G_0+2E_0+x^{99}).
$$

$c_B$ は正の有理数なので、すべての $\sigma$ で固定される。線形性から $\Theta_1P_s\phi=c_B\Theta_1U_s\phi$。よって二乗ノルムの指数に $2\log c_B$ を加える。[局所相殺と丸め費用](#prop-rhp37-normalizing)の結論を使い、

$$
2G_0+2E_0+x^{99}+2\log c_B
\le4E_0+x^{99}+2b
\le fa(\log b)^4.
$$

従って全生成元が結論の評価を満たす。これらが $S$ を張るので、結論を満たす元全体も $S$ を張る。
<!-- proof-end -->

個々の $P_s\phi$ の有限場所での整性はまだ得ていない。A(a) の「整」は源 $\phi$ についてであり、標的の整性は次の指数評価で扱う。

## 6. Theorem A(b)：同じ補正行列で全捻りを扱う

標的の局所整性は、ある一つの捻りの値が整であることでは足りない。固定版 IntegralTargetForms の格子では、素数 $p$ と導手のノルムが互いに素なすべての許容捻り $\vartheta$ に対し $\Theta_\vartheta y$ が整であることを要求する。

有限族 $(y_i)_{i=1}^n$ の補正とは、列の組を $Y=(y_1,\ldots,y_n)$ として、整係数の $n\times n$ 行列 $C$ を右から掛け、全列を標的の局所整構造へ入れることである。$\det C\ne0$ とし、費用は $v_\iota(\det C)$。族が線形従属でもこの定義は使える。例えば $\mathbb Z_3^2$ に対する列 $(1/3,0),(0,1/9)$ は $C=\operatorname{diag}(3,9)$ で整となり、費用は3である。

局所鎖の入力を正確に述べる。各場所 $\iota$ において整な源形式の任意の有限族に対し、ある整係数行列で補正し、補正した各列がすべての許容捻りとすべての鎖データについて $v_\iota(B_\vartheta\phi)\ge g_p-\epsilon_p$ を満たすようにできる。その行列式は $p^j$ を割り、$j\le d_X\epsilon_p$ である（固定版 exists_colengthDvd_gaugeLe_divisibilityError）。ここで行列式の評価が族の長さではなく源空間全体の次元 $d_X$ に依存する点が重要である。

<a id="thm-rhp37-index"></a>

<!-- formal-statement-start -->
> **定理（Theorem A(b) の対数指数評価）**  
> 第5節と同じ写像 $P_s$、seesaw 恒等式と整数平行移動の交換、第4節の誤差評価、第6節の一様な局所鎖入力および $d_X\le2d_S$ を仮定する。有限集合 $T\subset G$ に対し、全有限場所で整な源形式 $\phi_i\in S$ と $s_i\in T$ から有限族 $y_i=P_{s_i}\phi_i$ を作る。
>
> 各場所 $\iota\mid p$ で同時補正でき、その行列式の付値の上界を $\delta_p$ とすると、場所に共通な上界を選べて

$$
\sum_p\delta_p\log p\le2|T|d_SE_0
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

同じ平行移動ごとに列を集める。源の補正、利得相殺、整数射影の順に適用し、最後に補正行列をブロック対角に並べる。

<!-- proof-start -->
### 証明

固定した $\iota\mid p$ と $s\in T$ について、$s_i=s$ の列に対応する源形式を $\Phi_s$ とする。局所鎖入力により $C_s$ を選び、$\Phi_sC_s$ の各列 $\phi$ に対し、全許容捻りの鎖の値の付値が $g_p-\epsilon_p$ 以上となるようにする。$v_\iota(\det C_s)\le j\le d_X\epsilon_p$ である。

[局所相殺と丸め費用](#prop-rhp37-normalizing)により $c_B B_\vartheta\phi$ は整となる。第5節の入力等式に整数的な右平行移動を施すと、$\Theta_\vartheta P_s\phi$ はその $Q$ による和になる。[中心射影の整性とノルム損失](#prop-rhp37-projection-bound)の有限場所部分を適用すれば、全許容捻りで整である。よって $P_s\phi$ は標的の局所整構造に属する。

線形性から補正後の標的の列は $P_s(\Phi_sC_s)=(P_s\Phi_s)C_s$。元の列順に戻すときには、補正行列の行と列を同じ並べ替えで移す。行の交換と列の交換で同じ符号が一度ずつ現れるので、行列式はブロック対角行列の行列式のままである。従って

$$
v_\iota(\det C)=\sum_{s:\Phi_s\ne\varnothing}
 v_\iota(\det C_s)\le |T|d_X\epsilon_p.
$$

したがって $\delta_p=|T|d_X\epsilon_p$ は $\iota$ に依存しない上界である。各素数で足し、[分岐部分の整数差分生成](#thm-rhp37-ramifying)の次元評価と $f/(N-1)\le1/2$ を使う。

$$
\sum_p\delta_p\log p
\le |T|d_X E_0\le 2|T|d_SE_0.
$$

これが要求された対数指数の評価である。
<!-- proof-end -->

ここで $\iota$ ごとに補正行列を変えてよいが、同一 $\iota$ で捻りごとに変えてはいけない。例えば二つの捻りを $\operatorname{diag}(1/p,1)$ と $\operatorname{diag}(1,1/p)$ とする。標準基底の列族に $C=\operatorname{diag}(p,1)$ を掛けると第一の捻りでは整になるが、第二では第二列の第二座標が $1/p$ のままなので整にならない。指数の対数和は、この例のような局所同時補正を評価するものであり、異なる埋め込みの誤差を根拠なく重複加算するものではない。

## 7. 旧稿の share と Z1 を区別する

Adriazola 11月24日固定稿 §12 の経路では、[深さに対する悪い方向の割合](../RHP14/index.md#def-rhp14-bad-share) $\kappa_v$ を軌道ごとに数え、$\operatorname{Sig}(p)=m\sum_v\kappa_v$ を作る。LP と $\operatorname{Sig}(p)\le1/2$ 等の仮定の下で得る格子の余長は

$$
\operatorname{length}_{\mathcal O_w}(M^{\rm ram}/\mathcal N_w)
\le v_w(p)\operatorname{rk}(M)(\tau(p)+\operatorname{io}(p)).
$$

ここで $\tau$ は目標深さ、$\operatorname{io}$ は追加指数の損失である。これは [Hecke損失から局所余長への移行](../RHP15/index.md#thm-rhp15-local-colength) の旧経路であり、第6節の $\epsilon_p$ と定義が異なる。

旧稿は重みを選ぶために有限の重み箱上で平均を取る。$\theta=x^{-\varepsilon}>0$ に対し、非負の $u$ では

$$
2\mathbf1_{\{u>\theta\}}+4u\le(2/\theta+4)u.
$$

$u\le\theta$ なら左辺 $4u$、$u>\theta$ なら $2<2u/\theta$ だから成立する。軌道ごとの平均 share が軌道長の $x^{-12}$ 倍以下であり、軌道が $N_T$ 個の位置を分割すると仮定すれば、$\operatorname{Sig}(p)$ の平均は $mN_Tx^{-12}$ 以下である。素数和 $\sum_{p\le X'}\log p/p\le\log X'+2$ を使えば平均損失は

$$
(2x^\varepsilon+4)mN_Tx^{-12}(\log X'+2).
$$

Z9 の条件がこれを $x^{-9}$ 以下にするなら、有限集合上の平均以下の重み選択が一つ存在する。

Z1 は別の大きさ条件である。$\Pi\le\max(x^{403},x^{C_c},K_0)$ が与えられるとする。任意の $\eta>0$ について $x\ge1$ で

$$
\log x=\int_1^x\frac{dt}{t}
\le \frac{2}{\eta}(x^{\eta/2}-1).
$$

両辺を $x^\eta$ で割ると右辺は零に収束する。$\eta=\varepsilon/4$ として、十分大きい $x$ で $403\log x,C_c\log x,\log K_0\le x^\eta$、従って $\Pi\le\exp(x^{\varepsilon/4})$ を得る。

旧稿の記号上の評価を可読版の誤差関数と置換するには、格子、捻り、量化、規格化が同じであることの別証明が必要である。旧稿の LP を作る三機構の残存条件は[RHP14の窓平均評価](../RHP14/index.md#thm-rhp14-window)だけでは閉じない。

## 8. 原資料との対応

| 論点 | 可読版固定コミットでの対応 | 本講で行ったこと |
| --- | --- | --- |
| 短い源生成族 | ShortColumns: span_isShort_ramifiedSourceForms_eq_top | 差分の生成・次元比・費用と対称冪の生成を導出。短基底の定数も格子の双対と被覆半径から導出し、一般 Weyl 評価の上界は入力とする |
| 有限群射影 | ArchimedeanSize: goodProjTranslate_mem_integralForms, normSqAt_goodProjTranslate_le | 指標の係数の整性、ノルム費用、類数の計算 |
| 素数の利得 | ShortAndEnough: log_invGainFactor_le | 整数丸め、対数和、誤差の算術評価 |
| A(a) | ShortAndEnough: span_short_integralRamified_eq_top | 全平行移動・全複素埋め込みに対する短さの組立て |
| A(b) | ShortAndEnough: indexLe_normalizedPoincare | 全許容捻りへの局所同時補正、有限族の対数指数 |
| 旧稿 | sec12_loss: LP, weights, Z1 | share の平均と成長条件を別経路として整理 |

- [固定版 ShortAndEnough.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean)
- [固定版 FirstMinimumShortBases.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Reduction/FirstMinimumShortBases.lean)
- [固定版 ShortColumns.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean)
- [固定版 ArchimedeanSize.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean)
- [固定版 IntegralTargetForms.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean)
- [Liu, arXiv:2611.38136v2, §§6–7・Part III](https://arxiv.org/abs/2611.38136v2)
- [Rubinstein, GRH資料ページ、可読版 outline §12](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
- [Adriazola, 旧稿 §12](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec12_loss.tex)

## 9. 演習

### Level A

<a id="ex-rhp37-a1"></a>

#### A1. 有限レベルの位数

- Level: A

$GL_2(\mathbb F_3)$ の位数を求め、二つの同じ剰余群の積の位数を求めよ。

<!-- solution-start -->
**詳細解答**

第一列は零以外の $3^2-1=8$ 個。第二列は第一列の張る3個を除く $9-3=6$ 個。よって位数は $48$、直積は $48^2=2304$。第一列と第二列を独立に9通りずつ選ぶことはできない。
<!-- solution-end -->

<a id="ex-rhp37-a2"></a>

#### A2. 平均零の次元

- Level: A

位数4の巡回群二つの積の正則表現が3個直和されている。平均零の共通部分の次元と全次元に対する割合を求めよ。

<!-- solution-start -->
**詳細解答**

[分岐部分の整数差分生成](#thm-rhp37-ramifying)の同時固有基底の計算を用いる。位数4の正則表現は固有値 $1,i,-1,-i$ を一つずつ持つ。各16次元の積群の正則表現で、二つの添字はともに非零の3通りずつだから9次元。直和では $27$ 次元、全体は48次元で割合 $27/48=9/16$。下界 $1-2/4=1/2$ より大きい。
<!-- solution-end -->

<a id="ex-rhp37-a3"></a>

#### A3. 負の利得の丸め

- Level: A

$F=\{2,7\}$、$g_2-\epsilon_2=3.1$、$g_7-\epsilon_7=-1.3$ のとき $c_B$ と補正後の付値下界を求めよ。

<!-- solution-start -->
**詳細解答**

[利得を相殺する有理数](#def-rhp37-normalizing)より $h_2=3,h_7=-2$、$c_B=49/8$。$v_2(c_B)=-3,v_7(c_B)=2$ だから補正後の下界は $0.1,0.7$。零への丸めで $h_7=-1$ とした場合には $-0.3$ が残る。
<!-- solution-end -->

<a id="ex-rhp37-a4"></a>

#### A4. 二乗ノルムの費用

- Level: A

ある有限群の位数は4、終端の類数は3で、射影前の各点の二乗ノルムは2以下である。第2節の方法で全二乗ノルムを評価せよ。

<!-- solution-start -->
**詳細解答**

[中心射影の整性とノルム損失](#prop-rhp37-projection-bound)では、一点のノルムは $4^2\sqrt2$ 以下、二乗ノルムは $4^4\cdot2=512$ 以下。3類の重みは各1以下なので全体は $3\cdot512=1536$ 以下。二乗する前に類数を掛ける必要はない。
<!-- solution-end -->

### Level B

<a id="ex-rhp37-b1"></a>

#### B1. 短い評価ベクトルによる生成

- Level: B

$\mathbb C^2$ の二次対称冪を考える。$z=(1,\zeta)$、$\zeta=1,-1,i$ の三つについて、評価座標 $(1,\zeta,\zeta^2)$ が基底を成すことを示せ。これらの成分が有限場所で整であることも確認せよ。

<!-- solution-start -->
**詳細解答**

三つを列として並べる。

$$
V=\begin{pmatrix}1&1&1\\1&-1&i\\1&1&-1\end{pmatrix}.
$$

第二列、第三列から第一列を引くと第一行は $(1,0,0)$ になる。残る小行列は

$$
\begin{pmatrix}-2&i-1\\0&-2\end{pmatrix}
$$

なので $\det V=4\ne0$。複素線形包は全空間である。各成分は1の冪根またはその冪なので代数的整数で、全有限場所で整である。ただし行列式4は2進単元ではないため、複素基底であることから局所整数格子の基底であることまでは従わない。
<!-- solution-end -->

<a id="ex-rhp37-b2"></a>

#### B2. 同時補正のブロック行列

- Level: B

$p=3$ とし、二つの平行移動に属する列族で補正行列がそれぞれ $\operatorname{diag}(3,9)$ と $(27)$ であるとする。元の列順が第一群の第一列、第二群の列、第一群の第二列である場合の補正行列と費用を求めよ。

<!-- solution-start -->
**詳細解答**

群順に並べれば $\operatorname{diag}(3,9,27)$。元の列順へ戻すには行と列をそれぞれ第二・第三番目で交換する。従って $\operatorname{diag}(3,27,9)$ である。行列式は $3^{1+3+2}=3^6$、付値6。第6節の計算どおり各群の費用 $1+2=3$ と3の和になる。各群の補正がすべての許容捻りに共通であることが、全体の同時補正の前提である。
<!-- solution-end -->

<a id="ex-rhp37-b3"></a>

#### B3. 合同条件付き誤差の和

- Level: B

$m\ge2$、$X\ge2$ とする。$p<X$ の素数で $p\equiv\pm1\pmod m$ を満たすものについて、$\sum m/p\le4(1+\log X)$ を示せ。

<!-- solution-start -->
**詳細解答**

各素数は $p=jm+1$ または $p=jm-1$。$j=0$ では $\pm1$ となり素数でない。$j\ge1$ なら $jm\ge2$ だから $jm-1\ge jm/2$。従ってどちらの符号も $m/p\le2/j$ となる。さらに $j=(p\mp1)/m\le(p+1)/2<X$。各符号で高々一つの素数が各 $j$ に対応し、

$$
\sum_{p<X,\ p\equiv\pm1\ (m)}m/p
\le4\sum_{1\le j<X}1/j
\le4(1+\log X).
$$

$m=2$ では同じ素数を二度数えることがあるが、非負項の上界なので問題ない。
<!-- solution-end -->

<a id="ex-rhp37-b4"></a>

#### B4. 旧稿の平均と存在

- Level: B

三つの重み選択における非負の $\operatorname{Sig}$ が $0,1/10,2/5$、閾値 $\theta=1/5$ である。第7節の不等式の両辺の平均を計算し、損失を平均以下にできる重みを一つ示せ。

<!-- solution-start -->
**詳細解答**

左辺の値は順に $0,4/10,2+8/5=18/5$。平均は $(0+2/5+18/5)/3=4/3$。右辺の係数は $2/\theta+4=14$ で、$u$ の平均は $(0+1/10+2/5)/3=1/6$。右辺平均は $14/6=7/3$。第一の重みなら損失0で、左辺平均以下になる。素数ごとに個別に最小値を取るだけでは、同じ重みの存在を示したことにならない。
<!-- solution-end -->

### Level C

<a id="ex-rhp37-c1"></a>

#### C1. A(a) と A(b) の会計を分離する

- Level: C

定数の会計だけを再現する数値模型で $F=\{2,3\}$、$g_2=5/2,g_3=1/2,\epsilon_2=1/4,\epsilon_3=3/4$ とする。$E_0=2$、$b=3$、射影と類和の追加対数費用を $L_0=7$、$H_{\rm main}-mR=10$ とする。$d_X=12,d_S=8,|T|=3$ とする。

1. $c_B$ と $\log c_B$ の上界を求めよ。
2. A(a) の証明で得る二乗ノルムの対数上界を求め、$c_B$ の正確な値を使った場合と比較せよ。
3. A(b) の対数指数の上界を求めよ。A(a) の短さから標的の整性が従うかも説明せよ。

<!-- solution-start -->
**詳細解答**

差は $9/4,-1/4$ で、床は $2,-1$。従って $c_B=3/4$。利得の対数和は

$$
G_0=(5/2)\log2+(1/2)\log3.
$$

誤差の和は $(1/4)\log2+(3/4)\log3<2$、丸めに用いる $\log2+\log3=\log6<3$。したがって [局所相殺と丸め費用](#prop-rhp37-normalizing) から $\log c_B\le-G_0+5$。

[A(a) の短形式評価](#thm-rhp37-short)の途中式に $L_0$ を代入する。補正前の上界は $10+2G_0+2E_0+7=21+2G_0$。補正後は

$$
21+2G_0+2\log c_B\le31.
$$

正確な値を用いれば $2\log c_B=2\log3-4\log2$ だから

$$
21+\log2+3\log3\approx24.989.
$$

これは丸めと誤差の総上界31より小さい。

[A(b) の対数指数評価](#thm-rhp37-index)では各素数の共通上界を $\delta_p=3\cdot12\epsilon_p$ とできる。よって

$$
\sum_p\delta_p\log p
\le9\log2+27\log3\approx35.90.
$$

粗い総誤差上界は $|T|d_XE_0=72$、次元比を用いた上界は $2|T|d_SE_0=96$ である。三つは同じ量への異なる上界である。A(a) は自明な捻りの無限場所のサイズを制御するだけで、A(b) の局所同時補正を省けない。実数として小さい $1/3$ でも3進付値は $-1$ である。
<!-- solution-end -->

## 10. 次講への接続

短い源形式、中心射影、利得の丸め、局所の同時補正を同一の $P_s$ にまとめた。次講ではこの写像を作る seesaw 恒等式と周期の測度を詳しく調べる。ここで使った恒等式、短基底に用いた凸体定理、局所鎖の一様な余長評価のうち原資料のどの仮定が必要かを保ったまま先へ進む。
