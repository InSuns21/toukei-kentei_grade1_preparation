# CBO10 s-cobordism定理・torsion零の条件・実現の引用境界

## 1. ホモトピー同値から滑らかな積へ

[CBO7 の Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) では単連結なコボルディズムを扱いました。基本群が非自明なら、交点の符号に加えて道の情報を記録する必要があります。[群環交叉係数と持上げ境界の対応](../CBO8/index.md#prop-cbo8-lifted-intersection-boundary) により、この情報は普遍被覆上の相対鎖の境界行列に現れます。

本講では $M$ を閉連結向き付き滑らかな $n$ 次元多様体とします。$n\ge1$ とします。

$W$ はコンパクトな向き付き滑らかな $d=n+1$ 次元コボルディズムで、入口を $M$、出口を閉連結な $N$ とします。積を取る場合は時間方向を先に置く向きを用います。境界の指定は [向き付きコボルディズム](../CBO1/index.md#def-cbo1-oriented-cobordism) に従います。

入口・出口の包含 $i_M,i_N$ がともにホモトピー同値であるものが [h-cobordism](../CBO2/index.md#def-cbo2-h-cobordism) です。以下では $W$ は h-cobordism と仮定します。

基点 $o\in M$ を取り、$G=\pi_1(M,o)$ と書きます。[ホモトピー同値から弱ホモトピー同値](../../HTOP/HTOP5/index.md#prop-htop5-homotopy-implies-weak) を入口の包含に適用すると、次数1の誘導準同型は同型です。

$$
(i_M)_*:\pi_1(M,o)\xrightarrow{\ \cong\ }\pi_1(W,i_M(o))
$$

この同型で両方の基本群を同一視します。以下 $R=\mathbb Z[G]$ は [整数群環](../CBO8/index.md#def-cbo8-integral-group-ring) です。

単連結の場合には $G$ が自明でした。一般の場合、相対鎖のホモロジーが消えても、[Whitehead torsion](../CBO9/index.md#def-cbo9-torsion) は消えるとは限りません。この違いが積構造の判定にどう効くかを調べます。

## 2. コボルディズムに捩率を対応させる

入口を固定して比較したいので、まず入口から出発する [相対ハンドル分解](../CBO2/index.md#def-cbo2-relative-handle-decomposition) を選びます。[指数順の相対ハンドル分解の存在](../CBO7/index.md#prop-cbo7-ordered-decomposition) は $d=n+1\ge2$ かつ入口・出口が非空なので適用でき、指数順の有限分解を取れます。[普遍被覆上の相対ハンドル鎖](../CBO8/index.md#thm-cbo8-lifted-chain) を $C$ とします。各次数の基底 $c_j$ はハンドルの芯の持上げと向き、順序を指定して取ります。

同定した基本群の整数群環上で、$C$ は有限階数の右自由加群 $C_j$ からなる鎖です。$d_j:C_j\to C_{j-1}$ は境界写像で、存在しない次数の鎖群・写像は零とします。

入口の包含がホモトピー同値なので、[普遍被覆上の相対ハンドル鎖](../CBO8/index.md#thm-cbo8-lifted-chain) から全次数で

$$
\ker d_j=\operatorname{im}d_{j+1}
$$

が成り立ちます。これは [非輪状性](../CBO3/index.md#def-cbo3-acyclic) の核と像の一致を右加群に適用した条件です。[有限自由非輪状鎖の収縮](../CBO9/index.md#thm-cbo9-contraction-existence) により [正規化された鎖収縮](../CBO9/index.md#def-cbo9-contraction) $s$ が存在します。

ここで $s_j:C_j\to C_{j+1}$ は次数を上げる写像です。$d,s$ はそれぞれ全次数の直和上の写像を表します（第1節の次元 $d$ とは区別します）。収縮条件により

$$
(d+s)^2=d^2+ds+sd+s^2=1.
$$

奇数次数と偶数次数の鎖群の直和をそれぞれ $C_{\rm odd}$ と $C_{\rm even}$ とします。上の等式から $d+s$ は自身が逆写像であり、偶奇を入れ替えます。従ってその制限

$$
T_s=(d+s)|_{C_{\rm odd}}:C_{\rm odd}\longrightarrow C_{\rm even}
$$

は同型です。双方で次数昇順に基底を並べ、その座標行列も $T_s$ と書きます。

[Whitehead torsion](../CBO9/index.md#def-cbo9-torsion) はこの可逆行列の類を [Whitehead群](../CBO9/index.md#def-cbo9-whitehead-group) $\operatorname{Wh}(G)$ へ写したものです。

以下 $[A]$ は可逆行列 $A$ の類を表します。[代数的K1群](../CBO9/index.md#def-cbo9-k1) $K_1(R)$ とその商 $\operatorname{Wh}(G)$ のどちらの類かは式の値域で区別します。

<a id="def-cbo10-h-cobordism-torsion"></a>

<!-- formal-statement-start -->
> **定義（h-cobordismの入口捩率）**
> $W:M\rightsquigarrow N$ を入口・出口がともに閉連結なコンパクト向き付き滑らかな h-cobordism とする（入口の次元は1以上）。入口の基点で基本群を同定し、入口に相対的な有限ハンドル分解から得た基底付き普遍被覆相対鎖を $(C,c)$ とする。
> 入口捩率を
>
$$
\tau(W,M)=\tau(C,c)\in\operatorname{Wh}(\pi_1 M)
$$
>
> とする。右辺は奇数次数から偶数次数への規約による鎖の Whitehead torsion である。
<!-- formal-statement-end -->

[収縮の選択独立性と基底変更公式](../CBO9/index.md#thm-cbo9-torsion-independence) により、固定した分解の収縮・芯の向き・持上げ・順序を変えても類は同じです。

さらに、異なるハンドル分解で計算した類も一致し、入口を固定する微分同相で不変となります。この幾何的な不変性には鎖の選択独立性だけでは足りず、ハンドル鎖と細分に関する位相的な捩率の比較が必要です。本講では Wolfgang Lück, [A Basic Introduction to Surgery Theory](https://www.math.uni-bonn.de/people/lueck/data/ictp.pdf) (2004年10月27日版), 第1章 §1.4、第2章 §2.2（定理1.1の証明末尾）からこの比較と不変性を引用します。左・右の群環作用や偶奇の規約が異なるときは群元の逆を取る反転による行列の転置、または類の符号反転で換算します。いずれも Whitehead群の全単射を与えるので、零性と全ての類の実現という結論は変わりません。

<!-- definition-example-start: def-cbo10-h-cobordism-torsion -->
**定義の確認**

$M$ を閉連結向き付き滑らかな多様体（次元1以上）として、[積コボルディズム](../CBO1/index.md#prop-cbo1-cylinder) $W=M\times[0,1]$ を取ります。CBO1の時間方向を先に置く向きの積を、座標順だけ $(x,t)$ に直して用います。

入口と出口はともに $M$ と同定し、包含と射影を次のように置きます。

$$
i_M(x)=(x,0),\qquad i_N(x)=(x,1),\qquad p(x,t)=x.
$$

これらは $p\circ i_M=p\circ i_N=\mathrm{id}_M$ を満たします。入口と出口への変形は、ホモトピーのパラメータ $\lambda\in[0,1]$ を使って

$$
K_\lambda(x,t)=(x,(1-\lambda)t),
\qquad H_\lambda(x,t)=(x,(1-\lambda)t+\lambda)
$$

と書けます。両方の変形は次の端点条件を満たします。

$$
H_0=K_0=\mathrm{id}_W,\qquad
H_1=i_M\circ p,\qquad K_1=i_N\circ p.
$$

よって両包含はホモトピー同値で、[h-cobordism](../CBO2/index.md#def-cbo2-h-cobordism) の条件を満たします。

入口から出口まで臨界点のない高さ $t$ があり、相対ハンドルは零個です。従って各 $C_j=0$ で、[Whitehead torsion の定義](../CBO9/index.md#def-cbo9-torsion) の零階数の場合に該当します。[安定一般線形群](../CBO9/index.md#def-cbo9-stable-gl) の単位元の類は零なので $\tau(W,M)=0$ です。
<!-- definition-example-end -->

入口捩率が零となる h-cobordism に名前を付けます。この条件は相対ホモロジーが零という条件より強いものです（第5節で非零の場合の実現を扱います）。

<a id="def-cbo10-s-cobordism"></a>

<!-- formal-statement-start -->
> **定義（s-cobordism）**
> 入口・出口がともに閉連結なコンパクト向き付き滑らかな h-cobordism $W:M\rightsquigarrow N$（入口の次元は1以上）の入口捩率が $\tau(W,M)=0$ であるとき、これを s-cobordism という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo10-s-cobordism -->
**定義の確認**

直前の積は両包含がホモトピー同値で、入口捩率が零でした。よって積は s-cobordism です。例えば $M=S^1\times S^4$ のように基本群が非自明な場合でも、この判定に Whitehead群全体の計算は必要ありません。与えられた積の相対鎖が零であることから判定できています。
<!-- definition-example-end -->

## 3. 二つの次数に集中したときの判定

相対ハンドルが二つの連続する指数だけにある場合は、捩率を一つの行列で読めます。この形に変えられること自体は一般の幾何的定理の一部であり、ここでは既にこの形が与えられた場合を扱います。

CBO9第2節と同じ右加群の座標規約を使います。上側の基底を $(f_i)$、下側を $(e_j)$ とし、$d_{k+1}(f_i)=\sum_j e_jD_{ji}$ と書きます。任意の座標列 $(v_i)$ に対し

$$
d_{k+1}\left(\sum_i f_iv_i\right)
=\sum_j e_j\left(\sum_i D_{ji}v_i\right).
$$

従って境界の単射性・全射性は座標列への左乗算 $v\mapsto Dv$ の単射性・全射性と同値です。

[代数的K1群](../CBO9/index.md#def-cbo9-k1) では積を類の和に移します。[基本行列と安定直和のK1計算](../CBO9/index.md#prop-cbo9-elementary-k1) により、安定化（単位行列の直和）と基本行列

$$
I+r e_{ij}\qquad(i\ne j)
$$

による行加算は類を変えません。ここで $e_{ij}$ は行列単位です。符号付き群元 $\pm g$ の行乗算も Whitehead群では消えます。

<a id="prop-cbo10-two-term-test"></a>

<!-- formal-statement-start -->
> **命題（二項相対鎖の零捩率判定）**
> $G$ を群、$R=\mathbb Z[G]$ とする。有限階数右自由加群からなる非輪状鎖 $C$ が次数 $k+1,k$ のみに基底付き非零鎖群を持つとする（$k\ge0$）。その境界行列を $D$ とする。$D$ は正方可逆であり、Whitehead群において
>
$$
\tau(C)=(-1)^k[D]
$$
>
> が成立する。さらに $\tau(C)=0$ であることと、ある有限回の安定化の後で、基本行列および対角の符号付き群元による行の乗算を用いて $D$ を単位行列にできることは同値である。
<!-- formal-statement-end -->

見取り図：非輪状性は境界の両側逆を与えます。偶奇で境界またはその逆を選び、商の定義で許された操作の積に分解します。

<!-- proof-start -->
### 証明

非輪状性を次数 $k+1,k$ に適用すると

$$
\ker d_{k+1}=\operatorname{im}d_{k+2}=0,
\qquad
\operatorname{im}d_{k+1}=\ker d_k=C_k.
$$

従って境界は単射かつ全射です。逆も右加群準同型です。[増大写像と整数交叉数](../CBO8/index.md#prop-cbo8-augmentation) の環準同型 $\epsilon:R\to\mathbb Z$ を行列の各成分へ適用します。

$C_{k+1}\cong R^p$、$C_k\cong R^q$ とします。境界の座標行列 $D$ は $q\times p$、逆の座標行列 $F$ は $p\times q$ であり、

$$
\epsilon(F)\epsilon(D)=I_p,
\qquad
\epsilon(D)\epsilon(F)=I_q.
$$

これらを有理数上の行列と見れば $\mathbb Q^p$ と $\mathbb Q^q$ の同型を与えるので $p=q$ です。従って $D$ は正方可逆です。

基底の座標表示で $s_k=D^{-1}$、他の収縮成分を零と置きます。次数 $k$ と $k+1$ ではそれぞれ

$$
d_{k+1}s_k=I,\qquad s_kd_{k+1}=I
$$

となります。他は零加群なので収縮の恒等式を満たします。さらに $s^2=0$ なので [正規化された鎖収縮](../CBO9/index.md#def-cbo9-contraction) の条件を満たします。

$k$ が偶数なら奇数側は $k+1$ なので、偶数側への写像は境界であり $T_s=D$ です。

$k$ が奇数なら奇数側は $k$ なので、偶数側への写像は収縮であり $T_s=D^{-1}$ です。[代数的K1群](../CBO9/index.md#def-cbo9-k1) の定義から

$$
[D^{-1}]+[D]=[I]=0
$$

です。[Whitehead torsion](../CBO9/index.md#def-cbo9-torsion) の定義に代入すると、偶数の場合は正、奇数の場合は負の類となり、式が従います。

次に $\tau(C)=0$ と仮定します。[Whitehead群](../CBO9/index.md#def-cbo9-whitehead-group) は符号付き群元の類が生成する部分群による商です。この商で零となるので、$K_1(R)$ における $[D]$ は有限個の $[\pm g]$ の和です。

負の項も $[(\pm g)^{-1}]$ に置き換えられます。そこでそれらを対角成分とする行列 $Q$ を取ります。[基本行列と安定直和のK1計算](../CBO9/index.md#prop-cbo9-elementary-k1) によって $[Q]=[D]$ です。

$D,Q$ を単位行列で同じ大きさに安定化し、それぞれ $D',Q'$ と書きます。

$$
[D'(Q')^{-1}]=[D']-[Q']=0\quad\text{in }K_1(R).
$$

同じ命題によれば、安定一般線形群から $K_1(R)$ への商写像の核は基本行列が生成する部分群と一致します。よってさらに有限回の安定化で

$$
D''(Q'')^{-1}=E_1\cdots E_\ell
$$

と表せます。各 $E_j$ は基本行列です。左から $E_\ell^{-1}\cdots E_1^{-1}$ を掛ければ $Q''$ となり、各行を対応する対角成分の逆元で左から乗算すると単位行列になります。

逆に [基本行列と安定直和のK1計算](../CBO9/index.md#prop-cbo9-elementary-k1) により安定化は類を変えず、基本行列の類は零です。[Whitehead群の定義](../CBO9/index.md#def-cbo9-whitehead-group) により符号付き群元の類も零です。従ってこれらの操作で単位行列にできたなら元の $[D]$ の像は零です。偶奇の符号は零性を変えません。
<!-- proof-end -->

例えば $k=2$ で

$$
D=\begin{pmatrix}1&r\\0&g\end{pmatrix},
\qquad r\in R,\quad g\in G
$$

なら、第二行の左 $-rg^{-1}$ 倍を第一行に加えると $\operatorname{diag}(1,g)$ になります。左から掛ける行列を明示すると

$$
\begin{pmatrix}1&-rg^{-1}\\0&1\end{pmatrix}
\begin{pmatrix}1&r\\0&g\end{pmatrix}
=\begin{pmatrix}1&r-rg^{-1}g\\0&g\end{pmatrix}
=\operatorname{diag}(1,g).
$$

第二行を左から $g^{-1}$ 倍して単位行列となります。どちらの行操作も両側逆を持つため、元の $D$ も可逆です。この可逆性から最高次数の核は零、最低次数の像は全体であり、二項鎖は非輪状です。従って [二項相対鎖の零捩率判定](#prop-cbo10-two-term-test) を適用でき、入口捩率の計算に現れれば零を与えます。

ここで証明したのは安定化された代数操作です。特定のハンドルを滑らせる際の道、円板の埋め込み、交叉の除去、付着の標構を自動的に構成したわけではありません。特に群環上の係数を零にするには、整数として逆符号なだけでなく同じ群元ラベルを持つ交点を選ぶ必要があります。[交点ラベルと二点を結ぶ閉路](../CBO8/index.md#prop-cbo8-loop-label) はその閉路の零ホモトピー条件を与えます。

## 4. 自明群の場合には障害が消える

基本群が自明なら $R=\mathbb Z$ となります。この場合は行列を安定化する以前に整数の除法による基本変形が使えます。

<a id="prop-cbo10-wh-trivial"></a>

<!-- formal-statement-start -->
> **命題（自明群のWhitehead群の消滅）**
> 自明群 $1$ に対して $\operatorname{Wh}(1)=0$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$\mathbb Z[1]=\mathbb Z$ である。任意の可逆整数行列 $A$ の行列式は、$\det A\det A^{-1}=1$ より $\pm1$ である。

第一列を $a$、逆行列の第一行を $b$ とすると $ba=1$ を満たす。従って第一列の成分の共通の約数はその整数線形結合である1も割るので、正の最大公約数は1である。

二つの成分 $x,y$（$y\ne0$）に整数の除法

$$
x=qy+r,\qquad 0\le r<|y|
$$

を適用し、行加算と行交換で $(x,y)$ を $(y,r)$ に移す。零でない余りの絶対値は厳密に減るので有限回で一方が零となり、他方は最大公約数またはその負となる。

これを第一列の全成分に順に適用すると第一列を $(1,0,\ldots,0)^{\mathsf T}$ にできる。必要な符号変更も許す。

この時の行列は（元のサイズを $m>1$ とすると $v$ は $1\times(m-1)$、$B$ は $(m-1)\times(m-1)$）

$$
\begin{pmatrix}1&v\\0&B\end{pmatrix}
$$

で、元の行列に可逆な整数行操作を施したので、このブロック行列は整数上可逆である。逆行列を同じブロックサイズで

$$
\begin{pmatrix}a&w\\z&L\end{pmatrix}
$$

と書く。逆行列を左から掛けた積の第一列は $(a,z)^{\mathsf T}$（ブロック列）なので $a=1,z=0$ である。右下ブロックを両側の積で比較すると

$$
BL=I,\qquad zv+LB=LB=I.
$$

従って $B$ は整数上可逆である。帰納的に下側の行だけの操作で $B$ を単位行列にする。上側の行から下側の各行の対応する $v$ 成分倍を引くと $v$ が零になり、全体が単位行列となる。大きさ1の場合は $\pm1$ の符号変更だけで終わる。

[基本行列と安定直和のK1計算](../CBO9/index.md#prop-cbo9-elementary-k1) により行加算の類は零、[Whitehead群](../CBO9/index.md#def-cbo9-whitehead-group) では符号変更も零である。行交換も [Whitehead群の定義直後の行交換の計算](../CBO9/index.md#def-cbo9-whitehead-group) のとおり、二行について符号変更と基本行列三個の積で表せる。よって任意の可逆整数行列の類は Whitehead群で零であり、主張が成立する。
<!-- proof-end -->

例えば $\begin{pmatrix}2&1\\3&2\end{pmatrix}$ は行列式1です。第二行から第一行を引いて $(1,1)$ とし、第一行からその第二行の2倍を引くと $(0,-1)$ になります。行交換で第一列は $(1,0)^{\mathsf T}$、第二行の符号変更で第二行は $(0,1)$、第一行から第二行を引けば単位行列です。整数行列の可逆性がここでは捩率零まで導くことが分かります。

## 5. 一般の s-cobordism 定理

入口を指定したコボルディズムを比較します。入口に相対的な微分同相とは、二つのコボルディズムの向きを保つ微分同相が指定された入口上で恒等となることです。入口の同定を $i_M,i'_M$ と書けば、微分同相 $F:W\to W'$ が $F\circ i_M=i'_M$ を満たすという意味です。出口の事前指定の座標は固定しません。入口と出口を持つので、入口を保つ微分同相は残りの境界を出口へ送ります。

<a id="thm-cbo10-s-cobordism"></a>

<!-- formal-statement-start -->
> **定理（s-cobordism定理）**
> $M$ を閉連結向き付き滑らかな $n$ 次元多様体、$n\ge5$、$G=\pi_1(M)$ とする。$M$ を入口とするコンパクト向き付き滑らかな h-cobordism（次元 $n+1$）について次が成り立つ。
>
> 1. 入口捩率が零であることと、入口上で恒等な向きを保つ微分同相 $M\times[0,1]\to W$ が存在することは同値である。
> 2. 任意の $\alpha\in\operatorname{Wh}(G)$ に対して、入口捩率が $\alpha$ である h-cobordism が存在する。
> 3. 入口を固定する微分同相による h-cobordism の同値類全体から $\operatorname{Wh}(G)$ への入口捩率の対応は全単射である。
<!-- formal-statement-end -->

**出典と証明範囲。** Lück, *A Basic Introduction to Surgery Theory*, 2004年10月27日版、第1章冒頭の定理1.1（印刷ページ1）、§1.3–1.4、第2章 §2.2。ここでは一般の場合の三主張を引用します。相対鎖を二つの指数に集中させる幾何操作、群環上の安定化とハンドル滑りの実現、一般の基本群のもとでの Whitney 円板の処理、任意の捩率の幾何的実現と分類の完全証明は同文献で学べます。

第1の「積なら捩率零」という向きは、[入口捩率の定義と積の計算](#def-cbo10-h-cobordism-torsion) および入口捩率の微分同相不変性からも分かります。十分性は第3節の代数的な単位化だけでなく、幾何的操作が実行できることを用います。第2は任意の元を実際の h-cobordism に対応させる存在定理です。第3の単射性は、同じ捩率を持つ二つのコボルディズムが入口相対に微分同相になるという追加の結論です。

$n=5$ なら $W$ の次元は6で適用できますが、$n=4$ なら $W$ の次元は5で適用できません。境界の次元とコボルディズムの次元を取り違えないことが重要です。

### 単連結版との関係

定理の次元条件 $n\ge5$ のもとで $W$ が単連結なら入口の包含はホモトピー同値なので $G=1$ です。[自明群のWhitehead群の消滅](#prop-cbo10-wh-trivial) より入口捩率は自動的に零となります。そこで [s-cobordism定理](#thm-cbo10-s-cobordism) の第1を適用すれば入口相対の積構造を得ます。

この結論は [Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) と一致します。CBO7では単連結版をハンドルの除去、整数行列、Whitney 円板、相殺によって既に証明しました。本講の引用はその証明を置き換えるためではなく、基本群の残る場合に結論がどう変わるかを理解するためです。

### 非零の障害が実現する場合

$M$ が閉連結向き付き滑らかな $n\ge5$ 次元多様体で基本群が位数5の巡回群だとします。[位数5の巡回群の非零類](../CBO9/index.md#prop-cbo9-nonzero-unit) における単元を $u$、その Whitehead群の類を $\alpha$ とします。

$\alpha\ne0$ であり、[s-cobordism定理](#thm-cbo10-s-cobordism) の第2から $\tau(W,M)=\alpha$ の h-cobordism が存在します。この $W$ は第1から入口相対の積ではありません。両包含はホモトピー同値なので、ホモトピー型だけでは入口相対の積を判定できない実例が存在することになります。ただし出口 $N$ が $M$ と微分同相でないことまでは結論していません。定理の分類対象は出口単体ではなく入口付きのコボルディズムです。

## 6. 演習

<a id="ex-cbo10-a01"></a>

### CBO10-A01 次元の確認
- Level: A

閉連結向き付き滑らかな入口の次元が4、5、6である場合に h-cobordism の次元と一般の定理の適用可否を答えよ。

<!-- solution-start -->
**詳細解答**

境界は全体より1次元低いので $d=n+1$ である。順に $d=5,6,7$ となる。[s-cobordism定理](#thm-cbo10-s-cobordism) は $n\ge5$ を要求する。従って最初は適用不可、後二つは適用可能である。適用可能とは積を無条件に結論する意味ではなく、零捩率なら積となるという意味である。
<!-- solution-end -->

<a id="ex-cbo10-a02"></a>

### CBO10-A02 積の捩率
- Level: A

閉連結向き付き滑らかな多様体 $M$（次元1以上）に対し $W=M\times[0,1]$ とする（時間方向を先に置く積の向き）。出口包含のホモトピー逆を与え、入口捩率を計算せよ。

<!-- solution-start -->
**詳細解答**

[積コボルディズム](../CBO1/index.md#prop-cbo1-cylinder) の入口・出口を $M$ と同定する。射影と包含は

$$
p(x,t)=x,\qquad i_N(x)=(x,1),\qquad i_M(x)=(x,0)
$$

である。従って $p\circ i_N=p\circ i_M=\mathrm{id}_M$ である。次の二つのホモトピーは恒等写像からそれぞれ出口への変形、入口への変形を与える（$\lambda\in[0,1]$）。

$$
H_\lambda(x,t)=(x,(1-\lambda)t+\lambda),
\qquad K_\lambda(x,t)=(x,(1-\lambda)t).
$$

端点では

$$
H_0=K_0=\mathrm{id}_W,\qquad H_1=i_N\circ p,\qquad K_1=i_M\circ p
$$

なので両包含のホモトピー逆は $p$ である。[h-cobordism](../CBO2/index.md#def-cbo2-h-cobordism) の条件を満たす。

高さ $t$ は内部で臨界点を持たず、相対ハンドルは零個なので全相対鎖群は零である。[h-cobordismの入口捩率](#def-cbo10-h-cobordism-torsion) と [Whitehead torsion](../CBO9/index.md#def-cbo9-torsion) の零階数の場合から $\tau(W,M)=0$ となる。
<!-- solution-end -->

<a id="ex-cbo10-a03"></a>

### CBO10-A03 偶奇と逆行列
- Level: A

$R=\mathbb Z[G]$ 上の二項鎖で次数4から3への境界を可逆行列 $D$ とする。捩率を求め、同じ境界を次数3から2に置いた場合と比較せよ。

<!-- solution-start -->
**詳細解答**

両側逆があるので核は零、像は全体で、いずれも非輪状である。次数4から3では奇数側は3、偶数側は4であり、収縮 $s_3=D^{-1}$ が作用する。従って [二項相対鎖の零捩率判定](#prop-cbo10-two-term-test) により $-[D]$ である。次数3から2では奇数側が3、偶数側が2で、境界 $D$ が作用するため $[D]$ である。零性は同じで符号は反対である。
<!-- solution-end -->

<a id="ex-cbo10-a04"></a>

### CBO10-A04 単連結版を回収する
- Level: A

$W^6:M^5\rightsquigarrow N^5$ が単連結なコンパクト向き付き滑らかな h-cobordism であるとする。入口捩率と積構造を判定せよ。

<!-- solution-start -->
**詳細解答**

$i_M$ がホモトピー同値なので基本群の同型により $\pi_1(M)=1$ となる。[自明群のWhitehead群の消滅](#prop-cbo10-wh-trivial) から捩率の値域は零群なので $\tau(W,M)=0$ である。$n=5$ は定理の次元条件を満たすため [s-cobordism定理](#thm-cbo10-s-cobordism) の第1で入口相対の積となる。[Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) も同じ仮定で同じ結論を与える。
<!-- solution-end -->

<a id="ex-cbo10-b01"></a>

### CBO10-B01 非可換な係数での単位化
- Level: B

$R=\mathbb Z[G]$、$a,b\in R$、$g\in G$ とする。次数3から2への境界
$$
D=\begin{pmatrix}1&a\\b&ba+g\end{pmatrix}
$$
を持つ二項鎖について、可逆性と捩率零を確認せよ。

<!-- solution-start -->
**詳細解答**

第二行から第一行の左 $b$ 倍を引くと
$$
\begin{pmatrix}1&0\\-b&1\end{pmatrix}D
=\begin{pmatrix}1&a\\0&g\end{pmatrix}.
$$
次に第一行へ第二行の左 $-ag^{-1}$ 倍を加えると
$$
\begin{pmatrix}1&-ag^{-1}\\0&1\end{pmatrix}
\begin{pmatrix}1&a\\0&g\end{pmatrix}
=\begin{pmatrix}1&0\\0&g\end{pmatrix}.
$$
第二行を左から $g^{-1}$ 倍すれば単位行列になる。三つの左乗算はすべて可逆なので $D$ は可逆であり、鎖は非輪状である。係数の積の順序は $ba$ と $ag^{-1}g=a$ であり、交換可能性を使っていない。[二項相対鎖の零捩率判定](#prop-cbo10-two-term-test) によって $\tau(C)=[D]=0$ が Whitehead群で成立する。
<!-- solution-end -->

<a id="ex-cbo10-b02"></a>

### CBO10-B02 整数上の行加算
- Level: B

$D=\begin{pmatrix}3&2\\5&3\end{pmatrix}$ の可逆性を確認し、整数行加算、行交換、符号変更で単位行列にせよ。

<!-- solution-start -->
**詳細解答**

$\det D=9-10=-1$ である。余因子による逆行列は

$$
D^{-1}=-\begin{pmatrix}3&-2\\-5&3\end{pmatrix},
$$

で、成分は整数である。従って整数上可逆である。

第二行から第一行を引き、次に第一行から新しい第二行を引く。続いて第二行から新しい第一行の2倍を引き、第二行の符号を変え、最後に第一行から第二行を引く。各段階の行列は

$$
\begin{pmatrix}3&2\\5&3\end{pmatrix}
\longrightarrow\begin{pmatrix}3&2\\2&1\end{pmatrix}
\longrightarrow\begin{pmatrix}1&1\\2&1\end{pmatrix}
\longrightarrow\begin{pmatrix}1&1\\0&-1\end{pmatrix}
$$

$$
\longrightarrow\begin{pmatrix}1&1\\0&1\end{pmatrix}
\longrightarrow I_2
$$

となる。[自明群のWhitehead群の消滅](#prop-cbo10-wh-trivial) の証明で用いた整数基本変形の実例である。
<!-- solution-end -->

<a id="ex-cbo10-b03"></a>

### CBO10-B03 非零捩率を持つ実現
- Level: B

$M$ を閉連結向き付き滑らかな5次元多様体で、基本群 $G$ が位数5の巡回群であるとする。$t$ を生成元、$u=(1+t)^4-3(1+t+t^2+t^3+t^4)$ と置く。捩率 $[u]$ を持つ h-cobordism の存在と積でないことを示せ。出口が入口と微分同相でないと結論できるか。

<!-- solution-start -->
**詳細解答**

[位数5の巡回群の非零類](../CBO9/index.md#prop-cbo9-nonzero-unit) によれば $u$ は単元で、$t\mapsto e^{2\pi i/5}$ による行列式の絶対値は Whitehead群の準同型を与える。

$\zeta=e^{2\pi i/5}$、$\rho(t)=\zeta$ と置く。$\zeta^5=1$、$\zeta\ne1$ より

$$
\rho(1+t+\cdots+t^4)=1+\zeta+\cdots+\zeta^4
=\frac{1-\zeta^5}{1-\zeta}=0.
$$

従って一次行列 $(u)$ に対する準同型の値は

$$
|\rho(u)|=|1+\zeta|^4=(2\cos(\pi/5))^4>1.
$$

零類の値は1だから $\alpha=[u]\ne0$ である。

入口の次元は5、全体は6なので [s-cobordism定理](#thm-cbo10-s-cobordism) の第2が使え、$\tau(W,M)=\alpha$ となる h-cobordism が存在する。第1によれば入口相対の積なら捩率は零であり、$\alpha\ne0$ に矛盾する。よって入口相対の積ではない。第1はコボルディズム全体の積構造の判定であって、出口の微分同相型だけの判定ではない。従って出口が入口と微分同相でないとはこの議論だけから結論できない。
<!-- solution-end -->

<a id="ex-cbo10-b04"></a>

### CBO10-B04 分類の対象
- Level: B

同じ閉連結向き付き滑らかな $n\ge5$ 次元入口 $M$ の三つの h-cobordism $W_1,W_2,W_3$ が、それぞれ捩率 $\alpha,\alpha,0$ を持つとする。ただし $\alpha\ne0$ とする。入口相対の微分同相類を判定せよ。

<!-- solution-start -->
**詳細解答**

入口の同定により三つとも同じ $\operatorname{Wh}(\pi_1 M)$ の元として比較できる。[s-cobordism定理](#thm-cbo10-s-cobordism) の第3の単射性から $W_1,W_2$ は入口相対に微分同相である。$W_3$ は第1により入口相対の積である。$\alpha\ne0$ なので第3の単射性と捩率の不変性から $W_3$ は $W_1,W_2$ のいずれとも入口相対に微分同相でない。分類は二つの類を与えるが、三つの出口の微分同相型の個数はここでは決まらない。
<!-- solution-end -->

<a id="ex-cbo10-c01"></a>

### CBO10-C01 代数的な障害と幾何的な判定
- Level: C

$G$ を位数5の巡回群、$t$ をその生成元とし、$u$ を [B03の単元](#ex-cbo10-b03) とする。$R=\mathbb Z[G]$ とする。

二項鎖 $C$ の次数3から2の境界を $\operatorname{diag}(u,t)$、別の二項鎖 $C'$ の次数4から3の境界を同じ行列とする。

1. 各鎖が非輪状であることとそれぞれの捩率を示せ。
2. 直和の捩率を収縮の行列から計算せよ。
3. $C$ または $C\oplus C'$ が閉連結向き付き5次元入口（基本群を $G$ と同定する）を持つ滑らかな向き付き h-cobordism の基底付き普遍被覆相対鎖として実際に与えられた場合、積の判定はどうなるか。代数計算だけでその相対鎖の幾何的実現を主張できるか。

<!-- solution-start -->
**詳細解答**

1. $D=\operatorname{diag}(u,t)$ は逆行列 $\operatorname{diag}(u^{-1},t^{-1})$ を持つので、最高次数の核は零、最低次数の像は全体である。両鎖は非輪状である。[二項相対鎖の零捩率判定](#prop-cbo10-two-term-test) を適用すると、捩率はそれぞれ $[D]$ と $-[D]$ である。[基本行列と安定直和のK1計算](../CBO9/index.md#prop-cbo9-elementary-k1) による計算は

   $$
   [D]=[u]+[t].
   $$

   [Whitehead群](../CBO9/index.md#def-cbo9-whitehead-group) では $[t]=0$ だから

   $$
   \tau(C)=[u],\qquad \tau(C')=-[u].
   $$
2. 直和の境界は成分ごとに作用するため核・像も成分の直和となり、非輪状性が保たれる。奇数側と偶数側はそれぞれ

   $$
   C_3\oplus C'_3,\qquad C_2\oplus C'_4
   $$

   である（同じ次数では $C$ を先に並べる）。

   各鎖で下側から上側への収縮を $D^{-1}$、他を零と取る。両側の積は $I$ で、収縮を二度作用させると零になる。従って収縮の直和も収縮条件を満たす。

   奇数側の座標列を $(x,y)$ とする。境界と収縮の和は、第一成分には境界、第二成分には収縮として作用する。

   $$
   T(x,y)=(Dx,D^{-1}y)
   $$

   従って [Whitehead torsion](../CBO9/index.md#def-cbo9-torsion) の行列は

   $$
   T=\begin{pmatrix}D&0\\0&D^{-1}\end{pmatrix}.
   $$

   [基本行列と安定直和のK1計算](../CBO9/index.md#prop-cbo9-elementary-k1) より $[T]=[D]+[D^{-1}]=0$ である。従って直和は非輪状かつ捩率零である。
3. 仮に $C$ がその相対鎖として与えられたなら [h-cobordismの入口捩率](#def-cbo10-h-cobordism-torsion) は [位数5の巡回群の非零類](../CBO9/index.md#prop-cbo9-nonzero-unit) により $[u]\ne0$ である。[s-cobordism定理](#thm-cbo10-s-cobordism) の第1より入口相対の積ではない。$C\oplus C'$ が与えられたなら零なので入口相対の積となる。いずれも $d=6$ の次元条件を満たす。第2の実現は捩率の元を実現する定理であって、指定した鎖そのものを指定通りの指数のハンドル分解として実現することまでは保証しない。代数計算だけでもその幾何的実現は言えない。
<!-- solution-end -->

## 7. まとめ

高次元の滑らかな h-cobordism の入口相対の積構造は、入口捩率の零性によって判定できます。自明群の場合はその障害が常に消えるため単連結版と一致します。一般の基本群の場合には非零の障害が残り、実現定理によって実際のコボルディズムにも現れます。次講では単連結版をホモトピー球面から二つの円板を除いたコボルディズムに適用する準備を行います。
