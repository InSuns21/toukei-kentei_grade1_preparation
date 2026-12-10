# HCP8 Griffiths群・通常関数・有理同値より弱い不変量

<!-- definition-example-audit: strict -->

## 1. サイクル類が消えた後の二つの問い

前講の [Abel–Jacobi写像](../HCP7/index.md#def-hcp7-abel-jacobi) は、位相的に零であるサイクルからも周期を法とする値を取り出した。ところが、曲線上では動かして重ねられる二点でもこの値は異なり得る。「代数的な族で動かせるか」と「積分が零か」は別の問いである。

以下、$X$ は滑らかな連結複素射影多様体、$n=\dim_{\mathbb C}X$、$1\le p\le n$ とする。係数は整数とする。[有理同値とChow群](../../CYC/CYC1/index.md#def-cyc1-rational-equivalence) による余次元 $p$ のChow群を $CH^p(X)$ と書く。その元はすでに有理同値で割った類である。

[ホモロジー的同値](../../CYC/CYC11/index.md#def-cyc11-homological-equivalence) で零となる部分群と、[代数的同値](../../CYC/CYC11/index.md#def-cyc11-algebraic-equivalence) で零となる部分群を、それぞれ

$$
M=CH^p(X)_{\rm hom}=\ker(\operatorname{cl}_X),
\qquad A=A^p(X)
$$

とする。ここで $\operatorname{cl}_X$ は[整数サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)で、値域は $H^{2p}(X;\mathbb Z)$ である。以下、点の記号 $[P]$ はサイクルを表し、Chow群で計算するときはその類も同じ記号で表す。複素トーラスの座標 $[z]$ は周期格子を法とする類であり、文脈で区別する。[サイクルの同値関係の含意](../../CYC/CYC11/index.md#thm-cyc11-equivalence-chain) より $A\subseteq M$ が成り立つ。代数的同値で零な元は必ず位相的にも零だが、その逆は一般には保証されない。

この包含の差を測るには、$M$ から $A$ を取り除く商を作ればよい。

<a id="def-hcp8-griffiths-group"></a>

<!-- formal-statement-start -->
> **定義（Griffiths群）**
>
> 滑らかな連結複素射影多様体 $X$ と余次元 $1\le p\le\dim_{\mathbb C}X$ に対し、整数係数の Griffiths群を

$$
\operatorname{Griff}^p(X)=CH^p(X)_{\rm hom}/A^p(X)
$$

> と定める。分子は整数サイクル類写像の核、分母は代数的同値で零のChow類の部分群である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-hcp8-griffiths-group -->
**定義の確認**。 滑らかな連結複素射影曲線 $C$ で $p=1$ とする。零サイクル $D=\sum_j m_j[P_j]$ を取る。[曲線上の整数ホモロジー的同値の例](../../CYC/CYC11/index.md#def-cyc11-homological-equivalence) と同じく、複素向きによる双対性で $H^2(C;\mathbb Z)$ を $H_0(C;\mathbb Z)=\mathbb Z$ と同一視する。連結曲線上の各点は同じ生成元 $c$ を表すので、加法性から
$$
\operatorname{cl}_C(D)=\sum_j m_j c
=\left(\sum_j m_j\right)c.
$$
$c$ は無限位数である。従って $D$ が位相的に零となる条件は $\sum_j m_j=0$ である。点 $Q$ を固定すると

$$
D=\sum_j m_j([P_j]-[Q]).
$$

実際、右辺は $D-(\sum_j m_j)[Q]=D$ となる。[代数的同値の対角族の例](../../CYC/CYC11/index.md#def-cyc11-algebraic-equivalence) により各点差は代数的に零であり、その整数線形結合も零である。従って $M\subseteq A$。逆包含と合わせて $M=A$ なので $\operatorname{Griff}^1(C)=0$ である。
<!-- definition-example-end -->

この例で Griffiths群が零という結論は、次数零の因子が有理同値で零という意味ではない。整数係数の定義と、有理係数でホモロジー類のねじれを消してから定める流儀も区別する。本講は前講と同じ整数係数を採用する。

## 2. Abel–Jacobi写像をどこまで商に降ろせるか

前講で作った [中間Jacobian](../HCP7/index.md#def-hcp7-intermediate-jacobian) を $J=J^p(X)$ とする。前講第6節で引用した有理同値への降下により、$\phi=\operatorname{AJ}:M\to J$ は群準同型である。

$K=\ker\phi$ と書く。$A$ と $K$ はどちらも $M$ の部分群だが、$A\subseteq K$ を仮定してはいけない。例えば楕円曲線 $E=\mathbb C/(\mathbb Z+i\mathbb Z)$ で点 $P=[1/2]$、原点 $O=[0]$ を取ると、点差は対角族によって $A^1(E)$ に入る。一方、原点から $P$ への直線の積分は

$$
\int_0^{1/2}dz=1/2.
$$

よって $\phi(P-O)=[1/2]\ne0$ である。実部 $1/2$ が整数でないからである。この例では Griffiths群は零だが Abel–Jacobi写像は非零となる。

そこで値域でも、$A$ の像を取り除く。ここでの商はまず加法群の商であり、複素トーラスとしての性質を仮定しない。

<a id="thm-hcp8-reduced-aj"></a>

<!-- formal-statement-start -->
> **定理（Abel–Jacobi写像の商への降下）**
>
> 滑らかな連結複素射影多様体 $X$、余次元 $1\le p\le\dim X$ について、

$$
M=CH^p(X)_{\rm hom},\qquad A=A^p(X),\qquad J=J^p(X)
$$

> とする。$\phi:M\to J$ はChow群上のAbel–Jacobi写像、$K=\ker\phi$ とする。
> $B=\phi(A)$ とすると群準同型

$$
\bar\phi:\operatorname{Griff}^p(X)\to J/B,
\qquad m+A\mapsto\phi(m)+B
$$

> が一意に定まる。その核と像は

$$
\ker\bar\phi=(K+A)/A,\qquad
\operatorname{im}\bar\phi=\phi(M)/B.
$$

> 特に $\ker\bar\phi$ は $K/(K\cap A)$ と同型である。元の値域 $J$ への $\phi$ の降下が存在するための必要十分条件は $B=0$ である。
<!-- formal-statement-end -->

### 証明の見取り図

代表を $A$ だけ変えれば値は $B$ だけ変わる。逆に、商で値が零なら、$A$ の元を引いて元の写像の核に入れることができる。

<!-- proof-start -->
### 証明

$m+A=m'+A$ とする。$m-m'\in A$ なので、準同型性から

$$
\phi(m)-\phi(m')=\phi(m-m')\in B.
$$

よって値域の商における二つの値は一致する。加法についても

$$
\bar\phi((m+m')+A)
=\phi(m)+\phi(m')+B
$$

である。商写像 $M\to M/A$ は全射だから、この式で指定した写像以外に同じ合成を与えるものはない。

次に $\bar\phi(m+A)=0$ とすると、$\phi(m)\in B=\phi(A)$ である。従ってある $a\in A$ が存在して $\phi(m)=\phi(a)$ となる。

$$
\phi(m-a)=\phi(m)-\phi(a)=0.
$$

よって $m-a\in K$、すなわち $m\in K+A$。逆に $m=k+a$、$k\in K,a\in A$ なら $\phi(m)=\phi(a)\in B$ なので $\bar\phi(m+A)=0$。両包含が従う。像は $\phi(m)+B$ 全体であり $B\subseteq\phi(M)$ だから $\phi(M)/B$ である。

写像 $K\to(K+A)/A$ を $k\mapsto k+A$ で定める。$k+a+A=k+A$ なので全射、その核は $k\in A$ と同値だから $K\cap A$ である。準同型定理を適用すれば所望の同型を得る。

最後に $J$ へ降下した準同型が存在すれば、任意の $a\in A$ は商の零元に写るため $\phi(a)=0$。逆に $B=0$ なら既に構成した $\bar\phi$ の値域 $J/B$ は $J$ となる。
<!-- proof-end -->

この定理が与える判定は一方向である。$\bar\phi(m+A)\ne0$ なら $m$ は代数的に零ではない。値が零なら $m\in K+A$ までは分かるが、$K\subseteq A$ が別途示されない限り $m\in A$ とは言えない。

群の模型として $M=\mathbb Z^2$、$A=\mathbb Z(2,0)$、$J=\mathbb Z$、$\phi(x,y)=x$ とする。$B=2\mathbb Z$、$K=\{0\}\times\mathbb Z$ である。商の元は $(x\bmod2,y)$ で表せ、降下した写像は第一成分だけを返す。$(0,1)+A$ は非零だが像は零である。これは群論的な限界を示す模型であって、特定の射影多様体の Griffiths群を計算したものではない。

## 3. 一つの値から、動く値へ

今までは $X$ を固定し、一つのサイクルの積分を考えた。今度はパラメータ $s$ によりサイクルや多様体が動くとき、周期の商の点がどう動くかを調べる。周期格子自体が変わる場合もあるため、一つの複素ベクトル空間への普通の関数では足りない。

[中間Jacobianのコホモロジー表示](../HCP7/index.md#prop-hcp7-cohomological-jacobian) を使うと

$$
J^p(X)=H^{2p-1}(X;\mathbb C)/
(F^pH^{2p-1}(X;\mathbb C)+H_{\mathbb Z})
$$

と表せる。ここで $H_{\mathbb Z}$ は整数コホモロジーから複素コホモロジーへの像（ねじれは消える）である。

一般の族を扱うため、次のデータを入力として与える。$S$ は複素多様体とする。各点の自由な整数格子が局所的に一定で、重なりでは一定の整数可逆行列で貼り合わされているものを整数局所系 $L$ とする。例えば円周方向を一周すると基底が整数行列で変換されても、局所では固定できる。複素化して正則係数を許した束を $\mathcal H=L\otimes_{\mathbb Z}\mathcal O_S$ と書く。$\mathcal O_S$ は正則関数の層である。

局所の一定基底 $e_j$ と局所正則座標 $s_1,\ldots,s_k$ について、$h=\sum_j f_je_j$ の接続微分を
$$
\nabla h=\sum_j df_j\otimes e_j
=\sum_{j,l}\frac{\partial f_j}{\partial s_l}ds_l\otimes e_j
$$
とする。ここで $df_j$ は係数関数の微分で、偏微分では他の座標を固定する。束とその局所正則切断の層を同じ記号で表し、一次形式とベクトルのテンソル積は因子を交換して $e_j\,ds_l$ とも略記する。局所枠の移行行列が一定なら余分な微分項がないので、これは貼り合わさる。これを平坦接続 $\nabla$ と呼び、コホモロジーの族では [Gauss–Manin 接続](../../../幾何系/DEF/DEF1-12/index.md#def-def1-12-gauss-manin)がこの役割を担う。

束 $\mathcal H$ の降下列 $F^a\mathcal H$ は正則部分束とし、各ファイバーは重み $2p-1$ の整数Hodge構造、すなわち自由整数格子の有理化に [純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-pure-hodge) を与えたものとする。共役で型を入れ替える直和分解と、その [Hodgeフィルトレーション](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration) を持つと仮定する。さらに

$$
\nabla(F^a\mathcal H)\subseteq
F^{a-1}\mathcal H\otimes\Omega_S^1
$$

を仮定する。$\Omega_S^1$ は正則一次形式の束であり、ここでの包含は局所正則切断についての条件である。[Griffiths横断性](../../../幾何系/DEF/DEF1-13/index.md#thm-def1-13-griffiths)は、固有正則沈め込みでコンパクトKählerファイバーを持つ族のコホモロジー束でこの条件が得られることを保証する。本講ではこの微分条件を抽象的な入力として、サイクルの値の変動を調べる。

局所的な正則商束 $\mathcal H/F^p\mathcal H$ を、さらに整数局所系の像による平行移動で割る。整数格子の像が全格子となる理由を確認する（[奇数次数の周期格子](../HCP7/index.md#prop-hcp7-period-lattice) と同じ実線形同型の論理）。

各ファイバーで次の実線形写像を考える。

$$
H_{\mathbb R}\longrightarrow H_{\mathbb C}/F^p_s,
\qquad H_{\mathbb R}=L_s\otimes_{\mathbb Z}\mathbb R,\quad
H_{\mathbb C}=\mathcal H_s.
$$

実元は共役で不変なので、核は次の包含を満たす。

$$
H_{\mathbb R}\cap F^p_s\subseteq F^p_s\cap\overline{F^p_s}=0.
$$

重み $2p-1$ では第一添字 $r\ge p$ の型は共役で第一添字 $2p-1-r\le p-1$ の型に移る。従って $F^p_s$ と $\overline{F^p_s}$ は共通成分を持たず、直和は全空間で、両者は同じ複素次元を持つ。全体の複素次元を $2g$ とすれば、商の複素次元は $g$ である。したがって始域と終域の実次元はともに $2g$ であり、単射は同型となる。

格子の離散性を局所一様に確かめるため、整数局所系の一定基底と商束の局所実自明化を選ぶ。各基底ベクトルを商へ写した座標を列に並べた実 $2g\times 2g$ 行列を $T_s$ とする。上の実線形同型を表す行列なので可逆であり、正則部分束による商の座標は連続に変化する。従って逆行列も連続で、十分小さい近傍ではその作用素ノルムを定数 $C>0$ 以下に抑えられる。非零の整数ベクトルについて

$$
1\le \|m\|\le C\|T_sm\|,
\qquad m\in\mathbb Z^{2g}\setminus\{0\}.
$$

従って格子の像は一様に離散的であり、局所的な正則商からの持ち上げを取れる。

このトーラス族を $J\to S$ と書く。各 $s$ に $J_s$ の一点を選び、局所持ち上げが正則であるような写像を正則切断という。さらに、その接続微分を一段下のフィルトレーションに制限する条件を次に定める。

<a id="def-hcp8-normal-function"></a>

<!-- formal-statement-start -->
> **定義（通常関数）**
>
> 複素多様体 $S$ 上に、重み $2p-1$ の整数Hodge構造の族 $(L,\mathcal H,F,\nabla)$ があり、各段で次のGriffiths横断性を満たすとする。

$$
\nabla(F^a\mathcal H)\subseteq F^{a-1}\mathcal H\otimes\Omega_S^1.
$$

> 次のファイバーを持つ中間Jacobian族を取る。

$$
J_s=\mathcal H_s/(F^p_s+L_s).
$$

> その正則切断 $\nu$ が、局所的な正則持ち上げ $\tilde\nu$ について

$$
\nabla\tilde\nu\in F^{p-1}\mathcal H\otimes\Omega_S^1
$$

> を満たすとき、通常関数と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-hcp8-normal-function -->
**定義の確認**。 円板 $S=\{s\in\mathbb C:|s|<1/4\}$ 上で一定の楕円曲線 $E=\mathbb C/(\mathbb Z+i\mathbb Z)$ を取る。$O=[0]$、$P_s=[s]$ なら前講の [Abel–Jacobi写像](../HCP7/index.md#def-hcp7-abel-jacobi) は経路 $t\mapsto ts$ から

$$
\nu(s)=\left[\int_0^1s\,dt\right]=[s]
$$

となる。コホモロジー表示の商の一次元方向の固定ベクトル $v$ を、積分表示で $1$ に対応するように取れば、$\tilde\nu(s)=sv$ は正則持ち上げである。$p=1$ なので $F^{p-1}=F^0=\mathcal H$。従って $\nabla\tilde\nu=v\,ds$ は要求された束に属する。正則性と水平性の両方を確かめた。
<!-- definition-example-end -->

周期も変わる場合の模型を見ておく。$|s|<1/4$、$\tau(s)=i+s$ とし、一定の整数格子 $L=\mathbb Z e_1\oplus\mathbb Z e_2$ を取る。重み1のフィルトレーションを

$$
F_s^1=\mathbb C(e_1+\tau(s)e_2),\qquad F_s^0=\mathcal H_s
$$

とする。実基底 $e_1,e_2$ は共役で固定される。Hodge構造の直和条件を確認するため、$F_s^1$ とその共役の生成元をこの基底で列表示する。二直線の和が全空間となる条件は、二列が複素線形独立、すなわち次の行列式が非零となることである。
$$
\det\begin{pmatrix}1&1\\ \tau(s)&\overline{\tau(s)}\end{pmatrix}
=\overline{\tau(s)}-\tau(s)
=-2i\operatorname{Im}\tau(s).
$$
$\operatorname{Im}\tau(s)>3/4$ なので非零である。従って共役な二成分の直和になり、重み1のHodge構造の条件を満たす。$F_s^1$ の生成元は正則に変わり、その接続微分は $e_2\,ds$ である。これは $F^0$ に属するのでGriffiths横断性を満たす（その他の段は全体または零）。

商の座標を得るには、$F_s^1$ を零へ写す複素線形汎関数を選ぶ。

$$
q_s(ae_1+be_2)=b-\tau(s)a.
$$

$e_1+\tau(s)e_2$ での値は零であり、$q_s(e_2)=1$ だから全射で核はちょうど $F_s^1$。格子ベクトル $me_1+ke_2$ の値は $k-m\tau(s)$ なので

$$
J_s=\mathbb C/(\mathbb Z+\tau(s)\mathbb Z)
$$

と同一視できる。通常関数の例は持ち上げ $s e_2$ が与える切断 $\nu(s)=[s]$ である。微分 $e_2\,ds$ は $F^0$ に属する。ここで積分座標の持ち上げを $s$ から $s+\tau(s)$ へ変えると、普通の微分は $ds$ から $2\,ds$ へ変わる。しかし束の側では $s e_2$ から $s e_2-e_1$ への変更であり、平坦接続による微分は同じ $e_2\,ds$ である。商の動く座標での普通の微分を平坦接続と混同してはいけない。

## 4. 持ち上げによらない条件と、非自明な制約

通常関数の定義には持ち上げが登場する。商の点は同じでも、持ち上げは $F^p$ の元と周期の分だけ変わる。この二つの差の微分を調べれば条件が内在的であると分かる。

<a id="prop-hcp8-horizontal-independence"></a>

<!-- formal-statement-start -->
> **命題（通常関数の水平条件の独立性）**
>
> 複素多様体 $S$ 上の重み $2p-1$ の整数Hodge構造の族 $(L,\mathcal H,F,\nabla)$ がGriffiths横断性を満たすとする。中間Jacobian族の正則切断 $\nu$ の局所正則持ち上げを二つ取る。一方の接続微分が次の部分束に属するなら、他方も属する。

$$
F^{p-1}\mathcal H\otimes\Omega_S^1.
$$
<!-- formal-statement-end -->

### 証明の見取り図

整数周期は局所一定なので微分は零。正則な $F^p$ の元の微分は[Griffiths横断性](../../../幾何系/DEF/DEF1-13/index.md#thm-def1-13-griffiths)によって $F^{p-1}$ に入る。

<!-- proof-start -->
### 証明

十分小さい連結近傍に制限して $L$ の一定基底を選ぶ。二つの持ち上げ $\tilde\nu_1,\tilde\nu_2$ の差を $\delta$ とする。商で同じ点なので各 $s$ で $\delta(s)=f(s)+\ell(s)$、$f(s)\in F^p_s$、$\ell(s)\in L_s$ と書ける。

$H_{\mathbb R,s}\to H_{\mathbb C,s}/F^p_s$ は実線形同型なので、$\delta$ の商の像を実空間へ戻した係数は連続である。この係数は整数であるから連結近傍で一定である。従って $\ell$ は平坦な整数局所切断で、$\nabla\ell=0$。差 $f=\delta-\ell$ は正則で、値が正則部分束 $F^p$ に属するためその正則切断となる。

そこで

$$
\nabla\tilde\nu_2-\nabla\tilde\nu_1
=\nabla f+\nabla\ell=\nabla f
\in F^{p-1}\mathcal H\otimes\Omega_S^1.
$$

この部分束は加法と負元に閉じているから、一方の微分が属することと他方が属することは同値である。
<!-- proof-end -->

水平性は $p=1$ の例では自動的だったが、一般にはそうでない。重み3の一定Hodge構造で $H^{0,3}\ne0$ とし $0\ne v\in H^{0,3}$ を取る。$p=2$ では $F^1$ は第一添字1以上の型の直和なので $v\notin F^1$。円板で $\tilde\nu(s)=sv$ を取ると正則切断は得られるが、

$$
\nabla\tilde\nu=v\,ds\notin F^1\mathcal H\otimes\Omega_S^1.
$$

従って通常関数ではない。[持ち上げの独立性](#prop-hcp8-horizontal-independence) により、周期や $F^2$ の元を加えてもこの不成立は解消しない。

## 5. 固定多様体上の滑らかな族と境界鎖の微分

固定した $X$ の上で、複素次元 $d=n-p$ の滑らかなコンパクトな代数的部分多様体 $Y_s$ が円板上で動く場合を考える。全空間が $X\times S$ の複素部分多様体で、射影は滑らかな正則沈め込みとし、局所的な滑らかな自明化 $Y_0\times S\to\bigcup_sY_s$ が与えられていると仮定する。ここではこの自明化の存在定理を必要としない。ファイバーの複素向きで積分する。

差 $Z_s=Y_s-Y_0$ は、$0$ から $s$ への線分に沿って $Y_t$ を掃いた鎖を境界鎖に持つ。従って [Abel–Jacobi写像](../HCP7/index.md#def-hcp7-abel-jacobi) を取れる。局所持ち上げの微分には、掃いた全鎖ではなく、その端の速度だけが現れる。

<a id="thm-hcp8-fixed-family"></a>

<!-- formal-statement-start -->
> **定理（固定多様体上の滑らかな族の通常関数）**
>
> 滑らかな連結複素射影多様体 $X$、$1\le p\le\dim X$、原点を含む円板 $S$ とする。$X\times S$ の複素部分多様体 $\mathcal Y$ の第二因子への射影が正則沈め込みであるとする。各ファイバー $Y_s$ は $X$ の滑らかな代数的部分多様体で、コンパクトで複素次元 $\dim X-p$、滑らかな自明化 $Y_0\times S\simeq\mathcal Y$ が与えられているとする。このとき

$$
\nu(s)=\operatorname{AJ}(Y_s-Y_0)
$$

> は一定の中間Jacobian族上の通常関数である。
<!-- formal-statement-end -->

### 証明の見取り図

掃いた鎖に沿う積分の変化は、端のサイクル上で閉形式に速度ベクトルを挿入した積分である。複素型を数えると反正則方向の変化が消え、正則方向ではフィルトレーションの一段分だけ変化する。

<!-- proof-start -->
### 証明

$d=n-p$ とし、[中間Jacobianの積分表示](../HCP7/index.md#def-hcp7-intermediate-jacobian) の空間 $W=F^{d+1}H^{2d+1}(X;\mathbb C)$ を使う。$u\in W$ に対し、閉形式の代表を線形に選び、代表も $u$ と書く（例えば固定Kähler計量での調和代表）。[境界鎖積分と周期による不定性](../HCP7/index.md#thm-hcp7-chain-independence) によりフィルトレーション内の代表の選択はAbel–Jacobi値に影響しない。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition) によって型 $(a,b)$、$a+b=2d+1$、$a\ge d+1$ の閉じた成分の和として取れる。

自明化を $f_s:Y_0\to Y_s\subset X$ と書く。実パラメータ $t\in[0,1]$ を持つ滑らかな経路 $\gamma$ に対し、掃過写像を
$$
G_\gamma:[0,1]\times Y_0\to X,\qquad
G_\gamma(t,y)=f_{\gamma(t)}(y)
$$
と定める。$V(t)$ は $y$ を固定した速度 $dG_\gamma(\partial_t)$ を $Y_{\gamma(t)}$ 上のベクトルとして見たものである。形式 $u$ にベクトル $V$ を第一引数として挿入する収縮を $\iota_Vu$ と書く。このとき掃過積分は

$$
\int_{[0,1]\times Y_0}G_\gamma^*u
=\int_0^1\left(\int_{Y_{\gamma(t)}}\iota_{V(t)}u\right)dt
$$

となる。左辺は積空間全体からの引き戻しであり、個々の $2d$ 次元ファイバーからの引き戻しではない。実際、積の向きを表す基底 $(\partial_t,e_1,\ldots,e_{2d})$ に対し、引き戻しの評価は $u(V(t),df_{\gamma(t)}e_1,\ldots,df_{\gamma(t)}e_{2d})$ となる。この値が内側の積分の被積分形式である。ここで $df_{\gamma(t)}e_j$ は $t$ を固定したファイバー方向の微分である。向きは区間を先、$Y_0$ を後に取るので、境界は終点のファイバーから始点を引いたものになる。

パラメータ内の二つの経路を端点固定で変形すると、その掃過鎖の差は変形で掃いた一つ高い次元の鎖の境界になる。$du=0$ なので [一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes) により積分差は零である。円板は凸なので直線と折れ線を端点固定で結べる。直線経路での掃過積分を $I(s)(u)$ とする。固定した形式 $u$ に対し、実接ベクトル $\xi$ と小さな実数 $h$ について、端点までの経路に短い線分 $s+t\xi$ を連結すると
$$
I(s+h\xi)(u)-I(s)(u)
=\int_0^h\int_{Y_{s+t\xi}}\iota_{V_\xi(t)}u\,dt.
$$
自明化で固定したコンパクトな $Y_0$ に引き戻した被積分形式は滑らかに変化するので、内側の積分も連続である。従って $h$ で割って $h\to0$ とすると、掃過積分の実微分は

$$
dI_s(u)(\xi)=\int_{Y_s}\iota_{V_\xi}u
$$

となる。ここで $V_\xi=V_\xi(0)$ である。$s=x+iy$ と書き、実微分を複素化して
$$
\partial_s=\tfrac12(\partial_x-i\partial_y),\qquad
\partial_{\bar s}=\tfrac12(\partial_x+i\partial_y)
$$
とする。$u$ は固定したまま $dI_s(u)$ をこれらの方向へ評価する。$\partial I_s(u)$ は前者の値に $ds$ を、$\bar\partial I_s(u)$ は後者の値に $d\bar s$ を掛けた一次形式である。

全空間の射影は正則沈め込みなので、基底の $(0,1)$ 方向には全空間の $(0,1)$ 接ベクトルによる局所持ち上げを選べる。自明化の速度との差はファイバーに接する。ファイバーに接するベクトルを挿入すると、残りの $2d$ 個の引数もファイバーに接しており、実次元 $2d$ の空間の $2d+1$ 個のベクトルへの交代形式の評価だから零である。従って速度の代わりに型を保つ持ち上げを用いてよい。$(1,0)$ 方向についても同じ理由が成り立つ。

$(0,1)$ ベクトルを $(a,b)$ 型の形式に挿入した結果は $(a,b-1)$ 型（$b=0$ なら零）である。$a\ge d+1$ だから、複素次元 $d$ のファイバーへ制限すると正則方向の次数が大き過ぎて零となる。従って $\bar\partial I=0$、有限次元の $W^*$ に値を取る持ち上げ $I$ は正則である。

$(1,0)$ ベクトルを挿入した型は $(a-1,b)$ である。$a\ge d+2$ なら $a-1>d$ だから、やはりファイバーへの制限は零となる。よって

$$
\partial I_s(u)=0\quad
(u\in F^{d+2}H^{2d+1}(X;\mathbb C)).
$$

これをコホモロジー側へ戻す。[中間Jacobianのコホモロジー表示](../HCP7/index.md#prop-hcp7-cohomological-jacobian) で使う双対性は、二つのコホモロジー類の積を積分するものである。

$$
H^{2p-1}\times H^{2d+1}\longrightarrow\mathbb C,
\qquad (\alpha,u)\longmapsto\int_Xu\wedge\alpha.
$$

型 $(r,2p-1-r)$ と型 $(a,2d+1-a)$ の積が最高次数の型になるには、第一添字の和が $n$ である必要がある。従って

$$
r+a=n,\quad a\ge d+2
\ \Longrightarrow\ r\le n-d-2=p-2.
$$

第一添字が $p-1$ 以上の成分はすべてこの部分との対を消す。逆に、第一添字が $p-2$ 以下の非零成分があれば、[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality) により相補型で非零に評価される。他の型の成分はその相補型との積を消すため、相殺は起こらない。従って零化空間は

$$
(F^{d+2}H^{2d+1})^\perp=F^{p-1}H^{2p-1}.
$$

[コホモロジー表示の命題](../HCP7/index.md#prop-hcp7-cohomological-jacobian) の全射 $T(\alpha)(u)=\int_Xu\wedge\alpha$ の核は $F^p$ である。固定した複素線形補空間上で $T$ の逆写像を取り、$\tilde\nu=T^{-1}I$ と書けば正則持ち上げを得る。$T$ は $s$ に依存しないので
$$
T(\nabla_{\partial_s}\tilde\nu)(u)
=\partial_s(I(s)(u)).
$$
右辺は $u\in F^{d+2}$ なら零であり、左辺の零化空間は上で求めた $F^{p-1}$ だから水平条件が従う。[通常関数の水平条件の独立性](#prop-hcp8-horizontal-independence) によりこの選択によらない。
<!-- proof-end -->

ここで証明したのは固定多様体上の滑らかな族の場合である。多様体自体も変わる場合には、コホモロジーの移動と微分を [Gauss–Manin 接続](../../../幾何系/DEF/DEF1-12/index.md#def-def1-12-gauss-manin) で扱い、特異ファイバーへの延長には追加の条件が要る。一般の変動する族に対する通常関数の構成や特異点での許容性はこの証明からは従わない。

## 6. 演習

### Level A

<a id="ex-hcp8-a1"></a>

#### HCP8-A1 曲線のGriffiths群

- Level: A

滑らかな連結複素射影曲線上で $D=3[P]-2[Q]-[R]$ とする。整数ホモロジーで零か、代数的同値で零か、Griffiths群の元として零かを判定せよ。

<!-- solution-start -->
### 詳細解答

連結曲線上の点は同じ基本類を持つ。従ってサイクル類はその生成元の $3-2-1=0$ 倍で零である。

$$
D=3([P]-[Q])+([Q]-[R]).
$$

各点差は [代数的同値](../../CYC/CYC11/index.md#def-cyc11-algebraic-equivalence) の対角族で零なので、整数線形結合 $D$ も $A^1$ に属する。[Griffiths群](#def-hcp8-griffiths-group) の商で $D+A^1=0$ である。有理同値で零かはこの計算からは決まらない。
<!-- solution-end -->

<a id="ex-hcp8-a2"></a>

#### HCP8-A2 周期と代数同値

- Level: A

$E=\mathbb C/(\mathbb Z+i\mathbb Z)$、$P=[(2+i)/4]$、$O=[0]$ とする。点差 $P-O$ のAbel–Jacobi値とその加法位数を求め、代数的同値で零か判定せよ。

<!-- solution-start -->
### 詳細解答

点差の境界鎖は $t\mapsto t(2+i)/4$ の像である。[Abel–Jacobi写像](../HCP7/index.md#def-hcp7-abel-jacobi) に代入すると

$$
\operatorname{AJ}(P-O)
=\left[\int_0^1(2+i)/4\,dt\right]
=[1/2+i/4].
$$

正整数 $m$ 倍で周期格子に入る条件は $m/2,m/4$ がともに整数であることだから、最小の $m$ は4。点差は [代数的同値](../../CYC/CYC11/index.md#def-cyc11-algebraic-equivalence) の対角族により零である。非零のAbel–Jacobi値はこれと両立する。
<!-- solution-end -->

<a id="ex-hcp8-a3"></a>

#### HCP8-A3 商を取る前後の値

- Level: A

群の模型 $M=\mathbb Z$, $A=3\mathbb Z$, $J=\mathbb Z$, $\phi(m)=2m$ について、$B=\phi(A)$ と $\bar\phi(1+A)$ を求め、その位数を求めよ。

<!-- solution-start -->
### 詳細解答

$\phi(3k)=6k$ なので $B=6\mathbb Z$。[商への降下](#thm-hcp8-reduced-aj) により

$$
\bar\phi(1+3\mathbb Z)=2+6\mathbb Z.
$$

その $m$ 倍が零になる条件は $6\mid 2m$、すなわち $3\mid m$。従って位数は3である。元の $\phi$ は $\phi(3)=6\ne0$ なので値域 $\mathbb Z$ のままでは降下しない。
<!-- solution-end -->

<a id="ex-hcp8-a4"></a>

#### HCP8-A4 一定楕円曲線上の通常関数

- Level: A

円板上で $\nu(s)=[s^2]$ を一定の $J^1(E)=\mathbb C/(\mathbb Z+i\mathbb Z)$ の切断とする。正則性と水平性を確認し、持ち上げを $s^2+1+i$ に変えたときの微分を求めよ。

<!-- solution-start -->
### 詳細解答

$s^2$ は正則であるからその商は正則切断である。コホモロジー表示で積分座標1に対応する固定ベクトル $v$ を選べば持ち上げは $s^2v$、微分は $2sv\,ds$ である。楕円曲線の一次コホモロジーでは $F^0=\mathcal H$ なので [通常関数](#def-hcp8-normal-function) の条件を満たす。

$1+i$ は一定の周期だから積分座標で微分は $d(s^2+1+i)=2s\,ds$ となる。コホモロジー側では対応する整数周期の平坦な持ち上げを加える操作であり、微分の水平条件は変わらない。
<!-- solution-end -->

### Level B

<a id="ex-hcp8-b1"></a>

#### HCP8-B1 降下した写像の核

- Level: B

群の模型 $M=\mathbb Z^2$、$A=\mathbb Z(1,1)$、$J=\mathbb Z$、$\phi(x,y)=x+y$ を考える。$M/A$ を整数で表示し、降下した写像の核と像を求めよ。

<!-- solution-start -->
### 詳細解答

写像 $(x,y)\mapsto x-y$ は全射で、核は $x=y$、すなわち $A$ である。従って $M/A\simeq\mathbb Z$ で、座標を $t=x-y$ とする。

$\phi(k,k)=2k$ より $B=2\mathbb Z$。また $x+y=t+2y$ なので降下した写像は

$$
\mathbb Z\to\mathbb Z/2\mathbb Z,\qquad
t\mapsto t\bmod2.
$$

核は $2\mathbb Z$、像は $\mathbb Z/2\mathbb Z$ 全体である。別に $K=\{(k,-k):k\in\mathbb Z\}$ と計算すると、その商での座標は $k-(-k)=2k$。これは [商への降下の核公式](#thm-hcp8-reduced-aj) と一致する。
<!-- solution-end -->

<a id="ex-hcp8-b2"></a>

#### HCP8-B2 重み3の水平性

- Level: B

一定の重み3の整数Hodge構造で、非零ベクトル $u\in H^{1,2}$、$v\in H^{0,3}$ がある。円板上の持ち上げ $\tilde\nu(s)=s^2u+sv$ が与える切断が $p=2$ の通常関数か判定せよ。$sv$ を除いた場合も判定せよ。

<!-- solution-start -->
### 詳細解答

係数が正則なのでいずれも正則切断である。$F^1$ は第一添字が1以上の成分からなるため、$u\in F^1$、$v\notin F^1$ である。平坦な一定構造で

$$
\nabla\tilde\nu=(2su+v)\,ds.
$$

直和分解の $(0,3)$ 成分は $v\,ds$ であり非零。従って $F^1$ に値を取らず、[通常関数](#def-hcp8-normal-function) ではない。[持ち上げの独立性](#prop-hcp8-horizontal-independence) により別の持ち上げでも失敗する。

$sv$ を除くと微分は $2su\,ds$ のみで、全ての $s$ で $F^1$ に属する。従ってこの切断は通常関数である。
<!-- solution-end -->

<a id="ex-hcp8-b3"></a>

#### HCP8-B3 余次元3の型の数え上げ

- Level: B

複素五次元の $X$ 上の余次元3の滑らかな族を第5節の仮定のもとで考える。境界鎖の実次元、積分するHodge型、正則方向の微分で必ず消える型を求め、コホモロジー側の水平条件に翻訳せよ。

<!-- solution-start -->
### 詳細解答

$d=5-3=2$ だから境界鎖の実次元は $2d+1=5$。積分側は $F^3H^5$、その型は $(3,2),(4,1),(5,0)$ である。

[固定多様体上の族の微分](#thm-hcp8-fixed-family) では $(1,0)$ 方向の速度を挿入する。これらは順に $(2,2),(3,1),(4,0)$ になる。ファイバーの複素次元は2なので後二者は正則次数が2を超え、制限が零となる。$(2,2)$ のみ非零の可能性がある。従って微分は $F^4H^5$ を消す。

双対側は $H^{2p-1}=H^5$。積分の全型は $(5,5)$ だから $(4,1)$ の相補型は $(1,4)$、$(5,0)$ の相補型は $(0,5)$ である。それらの成分が消える条件は第一添字が2以上、すなわち $F^2=F^{p-1}$ に属することに一致する。
<!-- solution-end -->

<a id="ex-hcp8-b4"></a>

#### HCP8-B4 Griffiths横断性を失ったとき

- Level: B

局所正則持ち上げを $\tilde\nu+f+\ell$ に変える。$f$ は $F^p$ の正則切断、$\ell$ は平坦な整数切断とする。微分条件が不変になる理由を説明し、Griffiths横断性を仮定しないとどこが破れるか示せ。

<!-- solution-start -->
### 詳細解答

平坦性から $\nabla\ell=0$、接続の加法性から

$$
\nabla(\tilde\nu+f+\ell)-\nabla\tilde\nu=\nabla f.
$$

[Griffiths横断性](../../../幾何系/DEF/DEF1-13/index.md#thm-def1-13-griffiths) があれば $\nabla f\in F^{p-1}\otimes\Omega_S^1$ であり、微分をその部分束で割った類は変わらない。Griffiths横断性を失い、ある $f$ に対して $\nabla f$ がこの部分束の外にあるなら、零切断の持ち上げ $0$ と $f$ を比べるだけで、一方は微分零で条件を満たし、他方は満たさない。商の同じ切断の性質として定義できなくなる。
<!-- solution-end -->

<a id="ex-hcp8-b5"></a>

#### HCP8-B5 変動する周期を法とする切断

- Level: B

第3節の重み1の模型で $\tau(s)=i+s$、$|s|<1/4$ とする。束の持ち上げを $h(s)=s e_1+s^2 e_2$ とする。

1. $q_s(h(s))$ を計算して周期商での値を求めよ。
2. $\nabla h$ を求め、通常関数の条件を確かめよ。
3. 持ち上げを $h(s)+2e_1-e_2$ に変え、商の座標と接続微分の変化を比較せよ。

<!-- solution-start -->
### 詳細解答

(1) 第3節の座標写像に $a=s,b=s^2$ を代入すると

$$
q_s(h(s))=s^2-\tau(s)s=s^2-(i+s)s=-is.
$$

従って周期商では $[-is]$ である。

(2) $e_1,e_2$ は平坦基底なので

$$
\nabla h=(e_1+2s e_2)\,ds.
$$

$h$ の係数は正則であり、$F^0$ は全体だからこの微分は $F^0$ に属する。[通常関数](#def-hcp8-normal-function) の二条件を満たす。

(3) 追加した平坦格子元の座標は $-1-2\tau(s)$ だから新しい座標は

$$
-is-1-2\tau(s)=-is-1-2i-2s.
$$

差は周期格子に入るため商の値は変わらない。座標の普通の微分は $-i\,ds$ から $(-i-2)\,ds$ へ変わる。他方 $\nabla(2e_1-e_2)=0$ なので接続微分は (2) のままである。商の座標の変化と束の微分の変化を分離できた。
<!-- solution-end -->

### Level C

<a id="ex-hcp8-c1"></a>

#### HCP8-C1 動く四点と二種類の消滅

- Level: C

$E=\mathbb C/(\mathbb Z+i\mathbb Z)$、$O=[0]$ とし、$|s|<1/8$ で $P_s=[s]$、$Q_s=[2s+i/4]$、$R=[i/4]$ とする。因子 $D_s=2[P_s]-[Q_s]+[R]-2[O]$ を考える。

1. 整数サイクル類と代数同値による類を判定せよ。
2. Abel–Jacobi値を求めよ。
3. $D'_s=D_s+[P_s]-[O]$ とした場合の値を求め、通常関数の条件を確認せよ。
4. $s\ne0$ の場合の $D'_s$ の有理同値による類とGriffiths群の類について何が結論できるか。

<!-- solution-start -->
### 詳細解答

(1) 係数和は $2-1+1-2=0$ であり整数基本類は零。さらに

$$
D_s=2([P_s]-[O])-([Q_s]-[O])+([R]-[O])
$$

だから [代数的同値](../../CYC/CYC11/index.md#def-cyc11-algebraic-equivalence) の対角族により $A^1(E)$ に属する。

(2) 各点へ原点から直線で向かう境界鎖を係数付きで足す。[Abel–Jacobi写像](../HCP7/index.md#def-hcp7-abel-jacobi) の加法性から積分座標は

$$
2s-(2s+i/4)+i/4-2\cdot0=0.
$$

従って商の値は零である。

(3) 追加した点差の積分は $s$ なので $\operatorname{AJ}(D'_s)=[s]$。一定の重み1構造のコホモロジー側で座標1を代表する固定ベクトルを $v$ とすれば $sv$ は正則持ち上げである。微分 $v\,ds$ は $F^0=\mathcal H$ に属するので [通常関数](#def-hcp8-normal-function) である。

(4) $0<|s|<1/8$ なら、非零の格子点の絶対値は少なくとも1なので $[s]\ne0$。[前講のAbel–Jacobi写像](../HCP7/index.md#def-hcp7-abel-jacobi) の第6節で引用した有理同値への降下より $D'_s$ は有理同値で零ではない。一方、$D'_s$ は点差の整数線形結合だから $A^1(E)$ に属する。従って [Griffiths群](#def-hcp8-griffiths-group) の元は零である。この例は同じ因子について有理同値での非零性、代数的同値での零性、通常関数の非零性が同時に成立することを示す。
<!-- solution-end -->

## 7. 次講への接続

閉じた射影多様体の純粋なHodge構造と周期の商から、サイクルの同値関係および族の微分条件を調べた。次講では開曲線などのコホモロジーで異なる重みが混ざる理由を学び、混合Hodge構造を導入する。

参考文献：Claire Voisin, *Hodge Theory and Complex Algebraic Geometry II*, Cambridge University Press, 2003（代数的サイクルとAbel–Jacobi写像）； Phillip A. Griffiths, *On the periods of certain rational integrals: I, II*, Annals of Mathematics 90 (1969), 460–495, 496–541（周期の変動）。本講の水平性の証明は固定多様体上の滑らかな族に限定したものである。
