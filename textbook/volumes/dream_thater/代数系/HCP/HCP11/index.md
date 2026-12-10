# HCP11 整数Hodge予想の反例・torsionと有理係数の違い

[有理係数版のHodge予想](../HCP1/index.md#ref-hcp1-conjecture)は代数的サイクルの有理線形結合を許す。余次元1では整数係数でも成功した。では高余次元でも分母なしでサイクルを作れるだろうか。整数係数に残っている有限位数の情報と、サイクル類の像の指数を区別して考える。

直接前提：[HCP1](../HCP1/index.md)、[HCP3](../HCP3/index.md)、[ATOP29](../../../幾何系/ATOP/ATOP29/index.md)。

## 1. 整数類を複素化すると何を失うか

以下 $X$ は滑らかな連結複素射影多様体、$n=\dim_{\mathbb C}X$ とし、$p$ は $0\le p\le n$ を満たす整数とする。

$H^k(X;R)$ は解析化した位相空間の $R$ 係数特異コホモロジーであり、$k$ は非負整数、$R$ はここでは $\mathbb Z,\mathbb Q,\mathbb C$ のいずれかである。係数包含による写像を次のように書く。

$$
r_{\mathbb Q}:H^k(X;\mathbb Z)\to H^k(X;\mathbb Q),
$$

$$
r_{\mathbb C}:H^k(X;\mathbb Z)\to H^k(X;\mathbb C).
$$

アーベル群 $A$ の元 $a$ がある正整数 $m$ で $ma=0$ を満たすとき、$a$ は捩れ元（torsion）である。その全体 $T(A)$ は部分群である。実際、捩れ元 $a,b$ に対して正整数 $m,l$ が存在して

$$
ma=0,\quad lb=0
\quad\Longrightarrow\quad ml(a-b)=0.
$$

整数を有理数に取り替える操作を有理化と呼ぶ。[アーベル群のテンソル積](../../../幾何系/ATOP/ATOP29/index.md#def-atop29-abelian-tensor)を使えば、その写像は

$$
A\to A\otimes_{\mathbb Z}\mathbb Q,\qquad a\mapsto a\otimes1
$$

である。テンソル積の添字 $\mathbb Z$ は基礎環を表し、以後省略することがある。捩れ元 $a$ に対して $ma=0$ なら、整数倍をテンソル積の左右で移せるので

$$
a\otimes1=(ma)\otimes(1/m)=0.
$$

例えば $A=\mathbb Z\oplus\mathbb Z/6\mathbb Z$ なら、$\bar j$ は整数 $j$ の6を法とする剰余類を表す。自由成分の有理化は $\mathbb Z\otimes\mathbb Q\cong\mathbb Q$（$k\otimes q\mapsto kq$）で、有限成分は上の式により消える。

従って $(4,\bar 3)$ は有理化で $4$ になる。第二成分の $\bar3$ は位数2だが、第一成分が非零なので元全体は捩れ元ではない。

次の命題は、整数係数のどの情報が複素型の検査で失われるかを正確に表す。

<a id="prop-hcp11-coefficient-kernel"></a>

<!-- formal-statement-start -->
> **命題（整数コホモロジーの係数変更と核）**
> 滑らかな連結複素射影多様体 $X$ と整数 $k\ge0$ について、自然な係数変更は同型
>
$$
H^k(X;\mathbb Z)\otimes_{\mathbb Z}\mathbb Q
 \longrightarrow H^k(X;\mathbb Q)
$$
>
> を誘導する。また
>
$$
\ker r_{\mathbb Q}=\ker r_{\mathbb C}
 =T(H^k(X;\mathbb Z)).
$$
<!-- formal-statement-end -->

見取り図：有限生成ホモロジーの自由成分は係数変更後にも残り、[コホモロジーの普遍係数定理](../../../幾何系/ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)の拡張群の成分は有理係数で消える。

<!-- proof-start -->
### 証明

コンパクト滑らかな多様体 $X$ は有限CW複体のホモトピー型を持つ（コンパクト滑らかな多様体の有限三角形分割を用いる。第4節の原論文 p.40 のRemarkも参照）。有限個のセルからなる鎖複体の各鎖群は有限階数自由アーベル群なので、そのホモロジー群は有限生成である。$H_{-1}=0$ と置く。[コホモロジーの普遍係数定理](../../../幾何系/ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)を係数群 $R=\mathbb Z,\mathbb Q,\mathbb C$ に適用すると、係数変更に自然な短完全列

$$
0\to\operatorname{Ext}^1_{\mathbb Z}(H_{k-1}(X;\mathbb Z),R)
 \to H^k(X;R)
 \to\operatorname{Hom}(H_k(X;\mathbb Z),R)\to0
$$

を得る。有限生成アーベル群を自由部分と有限巡回群の直和に分解する。自由部分の拡張群は零で、巡回群 $\mathbb Z/m\mathbb Z$（$m\ge2$）には [巡回整数加群のExt](../../../基礎論系/CATB/CATB7-05/index.md#thm-catb7-05-cyclic-ext) を適用する。自由分解

$$
0\to\mathbb Z\xrightarrow{m}\mathbb Z\to\mathbb Z/m\mathbb Z\to0
$$

に $\operatorname{Hom}(-,R)$ を適用する。これは第一変数の写像の向きを逆にして、準同型を前合成する操作である。$\operatorname{Hom}(\mathbb Z,R)\cong R$ を $1$ での評価で同一視すると、誘導写像は $R\xrightarrow{m}R$ となる。その余核は

$$
R/mR=
\begin{cases}
\mathbb Z/m\mathbb Z & (R=\mathbb Z),\\
0 & (R=\mathbb Q,\mathbb C).
\end{cases}
$$

従って整数係数の左端は有限群で、有理・複素係数の左端は零である。

右端について $H_k(X;\mathbb Z)\cong\mathbb Z^b\oplus T$ と書く。ここで $b$ は自由部分の階数、$T$ は有限捩れ部分群である。$R$ は捩れを持たない。任意の群準同型 $f:T\to R$ と $t\in T$ に対し、ある正整数 $m$ が存在して

$$
mt=0
\quad\Longrightarrow\quad
mf(t)=f(mt)=0
\quad\Longrightarrow\quad f(t)=0.
$$

従って右端は $R^b$ と同一視できる。自由基底に対する評価値がその座標である。係数変更は座標ごとの包含 $\mathbb Z^b\hookrightarrow\mathbb Q^b\hookrightarrow\mathbb C^b$ に対応する。

整数係数の短完全列で、右端は自由なので基底の逆像を選べば群として分裂する。その結果、上の有限拡張群を $E$ と置くと

$$
H^k(X;\mathbb Z)\cong E\oplus\mathbb Z^b.
$$

捩れ部分はちょうど $E$ である。自然性と右端の単射性により二つの係数変更の核はともに $E$。さらに $E\otimes\mathbb Q=0$、$\mathbb Z^b\otimes\mathbb Q=\mathbb Q^b$ であるため、誘導写像は自由基底を有理基底へ送り同型となる。
<!-- proof-end -->

従って $r_{\mathbb C}(\alpha)=0$ から整数類 $\alpha=0$ と結論してはいけない。ここが整数版特有の問題の入口となる。

## 2. 整数Hodge類と二つの全射性

射影埋め込みから得られる [Kähler形式](../../../幾何系/KAH/KAH1-14/index.md#prop-kah1-14-projective-restriction) により、正次元の $X$ はコンパクトKähler多様体である（次元0では点のコホモロジーだけを考える）。[Hodge型部分空間](../../../幾何系/HOD/HOD1-06/index.md#def-hod1-06-hodge-summand) を特異コホモロジーとの比較で $H^{a,b}(X)$ と書く。$a,b$ は型の二つの非負整数次数であり、[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition) により

$$
H^k(X;\mathbb C)=\bigoplus_{a+b=k}H^{a,b}(X).
$$

次元を超える型の成分は零とする。

[有理Hodge類](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-hodge-class) およびその [フィルトレーション判定](../HCP1/index.md#prop-hcp1-filtration-test) では、有理類を複素係数空間の部分集合として見た。有理から複素への係数変更を $s:H^k(X;\mathbb Q)\to H^k(X;\mathbb C)$ と書くと、係数包含の合成により $r_{\mathbb C}=s\circ r_{\mathbb Q}$ である。整数類では [係数変更と核](#prop-hcp11-coefficient-kernel) により単射とは限らないので、Hodge型の部分空間の逆像を取る。

<a id="def-hcp11-integral-class"></a>

<!-- formal-statement-start -->
> **定義（整数Hodge類）**
> 滑らかな連結複素射影多様体 $X$ と整数 $0\le p\le\dim_{\mathbb C}X$ に対して、次数 $2p$ の整数Hodge類の群を
>
$$
\operatorname{Hdg}_{\mathbb Z}^p(X)
 =\{\alpha\in H^{2p}(X;\mathbb Z):
 r_{\mathbb C}(\alpha)\in H^{p,p}(X)\}
$$
>
> とする。ここで $H^{p,p}(X)$ は複素係数コホモロジーのHodge分解における型 $(p,p)$ の成分である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-hcp11-integral-class -->
**定義の確認**。複素射影直線 $X=\mathbb P^1$ で $p=1$ とする。[複素射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring) を $m=1$ に適用すると、点（複素超平面）の双対類 $h$ が次数2の群 $H^2(X;\mathbb Z)=\mathbb Zh$ を生成する。複素向きで $h$ の評価は1である。

[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)により $r_{\mathbb C}(h)$ は型 $(1,1)$。従って任意の $a\in\mathbb Z$ について

$$
r_{\mathbb C}(ah)=a r_{\mathbb C}(h)\in H^{1,1}(X).
$$

逆に整数Hodge類は整数二次類なので必ず $ah$ の形である。従って $\operatorname{Hdg}_{\mathbb Z}^1(X)=\mathbb Zh$ となる。
<!-- definition-example-end -->

一般の $X$ でもこの集合は部分群である。複素型部分空間が加法と符号反転で閉じており、$r_{\mathbb C}$ は加法的だからである。特に[整数コホモロジーの係数変更と核](#prop-hcp11-coefficient-kernel)より捩れ部分群は全てここに含まれる。零ベクトルはどの型部分空間にも属するためである。

[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class) を $\operatorname{cl}_{\mathbb Z}:CH^p(X)\to H^{2p}(X;\mathbb Z)$ と書く。$CH^p(X)$ は余次元 $p$ の整数係数サイクルを有理同値で割ったChow群である。[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)と係数変更の自然性により、その像は整数Hodge類に含まれる。像を $I=\operatorname{im}\operatorname{cl}_{\mathbb Z}$、整数Hodge類の群を $L=\operatorname{Hdg}_{\mathbb Z}^p(X)$ と略記する。

<a id="ref-hcp11-integral-conjecture"></a>

### 整数Hodge予想（反例が存在する命題）

すべての滑らかな連結複素射影多様体 $X$ と余次元 $p$ に対して、整数係数サイクル類写像 $CH^p(X)\to L$ が全射である、という主張である。

[有理版の同値定式化](../HCP1/index.md#prop-hcp1-equivalence) は次の写像の全射性であり、整数版と異なる。ここで $\operatorname{Hdg}^p(X)$ は次数 $2p$ の有理Hodge類の空間である。

$$
\operatorname{cl}_{\mathbb Q}:CH^p(X)\otimes\mathbb Q\to\operatorname{Hdg}^p(X),
\qquad z\otimes q\mapsto q\,r_{\mathbb Q}(\operatorname{cl}_{\mathbb Z}(z)).
$$

たとえば群の模型 $L=\mathbb Z e$、$I=2\mathbb Z e$ では $e$ が像にないが、有理化すると $e=\frac12(2e)$ によって像に入る。$L$ 自体に捩れがない場合にも分母が必要になる可能性がある。

## 3. 分母払いと障害群

二つの整数Hodge類の差が代数的サイクル類であるとき、それらを同じ障害を持つものと見なすと、商群 $L/I$ を得る。以下ではこれを整数サイクル類写像の余核と呼ぶ。余核の元 $\alpha+I$ が零であることは $\alpha$ 自身が $I$ に属することと同値である。

<a id="prop-hcp11-rational-criterion"></a>

<!-- formal-statement-start -->
> **命題（有理Hodge予想と整数余核の有限性）**
> 滑らかな連結複素射影多様体 $X$ と整数 $0\le p\le\dim_{\mathbb C}X$ を固定する。$L=\operatorname{Hdg}_{\mathbb Z}^p(X)$、$I=\operatorname{im}\operatorname{cl}_{\mathbb Z}$ とすると、以下は同値である。
>
> (i) この $X,p$ で有理係数版のHodge予想が成り立つ。
>
> (ii) 任意の $\alpha\in L$ に対して正整数 $m$ と $z\in CH^p(X)$ が存在し、$m\alpha=\operatorname{cl}_{\mathbb Z}(z)$ となる。
>
> (iii) 商群 $L/I$ は有限群である。
<!-- formal-statement-end -->

核心は、有理係数での等式を分母払いしても整数係数では捩れの差が残り得ることである。その差も有限整数倍で消して初めて (ii) を得る。

<!-- proof-start -->
### 証明

[整数コホモロジーの係数変更と核](#prop-hcp11-coefficient-kernel)により、任意の有理コホモロジー類は整数類の有理線形結合であり、共通分母を払えば $r_{\mathbb Q}(\alpha)/d$ と書ける。具体的に、正整数 $d$、整数 $a_j$ を用いて

$$
v=\sum_j \frac{a_j}{d}r_{\mathbb Q}(\alpha_j),
\qquad \alpha=\sum_j a_j\alpha_j
$$

と置く。このとき $dv=r_{\mathbb Q}(\alpha)$ である。$v$ が有理Hodge類なら $s(v)\in H^{p,p}(X)$ なので、

$$
r_{\mathbb C}(\alpha)=s(r_{\mathbb Q}(\alpha))=d\,s(v)\in H^{p,p}(X).
$$

従って [整数Hodge類](#def-hcp11-integral-class) の定義から $\alpha\in L$ である。

(i) を仮定し、$\alpha\in L$ を取る。[有理係数版の同値定式化](../HCP1/index.md#prop-hcp1-equivalence)により $r_{\mathbb Q}(\alpha)$ は有理サイクルの類である。有限有理線形結合の係数を共通分母で表す。ここで $d$ は正整数、$b_j$ は整数、$z_j\in CH^p(X)$ である。

$$
r_{\mathbb Q}(\alpha)=\sum_j\frac{b_j}{d}\operatorname{cl}_{\mathbb Q}(z_j\otimes1).
$$

$z_0=\sum_j b_j z_j$ と置くと、

$$
d r_{\mathbb Q}(\alpha)
=\sum_j b_j r_{\mathbb Q}(\operatorname{cl}_{\mathbb Z}(z_j))
=r_{\mathbb Q}(\operatorname{cl}_{\mathbb Z}(z_0)).
$$

従って

$$
r_{\mathbb Q}(d\alpha-\operatorname{cl}_{\mathbb Z}(z_0))=0.
$$

核は捩れ部分群だから、ある正整数 $t$ で $t(d\alpha-\operatorname{cl}_{\mathbb Z}(z_0))=0$。よって

$$
(td)\alpha=\operatorname{cl}_{\mathbb Z}(t z_0).
$$

$m=td$ と取れば (ii) である。

逆に (ii) を仮定する。有理Hodge類 $v$ に対し上で示したように $dv=r_{\mathbb Q}(\alpha)$ となる $\alpha\in L,d>0$ を取る。(ii) によりある正整数 $m$ と $z\in CH^p(X)$ が存在して $m\alpha=\operatorname{cl}_{\mathbb Z}(z)$ となる。この等式を有理化すれば

$$
mdv=r_{\mathbb Q}(m\alpha)=\operatorname{cl}_{\mathbb Q}(z\otimes1),
\qquad
v=\operatorname{cl}_{\mathbb Q}(z\otimes(1/(md))).
$$

よって (i) が成り立つ。

(ii) は $m(\alpha+I)=0$ が全ての剰余類について成立すること、すなわち $L/I$ の全元が捩れ元であることに等しい。[係数変更と核](#prop-hcp11-coefficient-kernel) の証明で $H^{2p}(X;\mathbb Z)$ は有限群と有限階数自由群の直和と分かった。$L$ の自由群への射影像は [自由アーベル群の部分群](../../../幾何系/ATOP/ATOP29/index.md#lem-atop29-subgroup-free) により有限階数自由群であり、その基底の持上げと射影の有限な核を合わせれば $L$ は有限生成となる。その生成元の剰余類は $L/I$ を生成する。

有限生成捩れ群では生成元 $g_1,\ldots,g_s$ の位数を $m_1,\ldots,m_s$ とする。各元は整数係数をそれぞれの位数で割った余りに取り替えて、

$$
\sum_{j=1}^s a_jg_j,\qquad 0\le a_j<m_j
$$

と表せるので高々 $\prod_{j=1}^s m_j$ 元である。逆に有限群では各元の位数は有限。従って (ii) と (iii) は同値。
<!-- proof-end -->

例えば $L=\mathbb Z\oplus\mathbb Z/3\mathbb Z$、$I=2\mathbb Z\oplus0$ なら余核は $\mathbb Z/2\mathbb Z\oplus\mathbb Z/3\mathbb Z$ で6元。整数版の全射性は失敗するが、有理版に相当する条件は成立する。対して $L=\mathbb Z^2$、$I=\mathbb Z(1,0)$ では第二成分が自由なまま残るので有理化しても全射にならない。これらは群の模型であり、特定の射影多様体における実現を主張してはいない。

余次元1（$n\ge1$）では、上記の射影性から得たコンパクトKähler構造に対して [Lefschetz (1,1)定理](../HCP3/index.md#thm-hcp3-lefschetz-11)によって任意の整数Hodge類が正則線束の第一Chern類となり、[射影GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)で代数的線束に戻せる。[因子のサイクル類と第一Chern類](../HCP3/index.md#prop-hcp3-divisor-chern)を適用すると $I=L$ が整数係数で成立する。従って捩れの存在だけでは反例を作れない。

## 4. Atiyah–Hirzebruchの反例

複素型の検査を通過しても、代数的サイクル類には別の位相的制約がある。以下は原論文の結果を外部入力として使い、その論理的帰結を導く。

<a id="ref-hcp11-bockstein"></a>

### 剰余係数の類を整数係数へ戻す

まず $\ell$ を素数、$\mathbb F_\ell=\mathbb Z/\ell\mathbb Z$ とする。係数の剰余写像が誘導する $H^k(X;\mathbb Z)\to H^k(X;\mathbb F_\ell)$ を $\rho_\ell$ と書く。係数の短完全列

$$
0\to\mathbb Z\xrightarrow{\ell}\mathbb Z\to\mathbb F_\ell\to0
$$

に由来する接続準同型

$$
\beta_\ell:H^j(X;\mathbb F_\ell)\longrightarrow H^{j+1}(X;\mathbb Z)
$$

をBockstein準同型という。ここで $j$ は非負整数である。[特異余境界作用素](../../../幾何系/ATOP/ATOP28/index.md#def-atop28-coboundary) を次数を省略して $\delta$ と書き、$[c]$ は閉コチェインのコホモロジー類を表す。$\bar c$ は整数コチェイン $c$ の係数を $\ell$ で剰余化したものとする。

剰余係数の閉コチェイン $\bar c$ を取る。特異鎖群は特異単体を基底とする自由アーベル群なので、各基底での値を整数に持ち上げて整数コチェイン $c$ を選べる。$\delta\bar c=0$ と剰余化が余境界と可換であることから、各基底での $\delta c$ の値は $\ell$ の倍数である。従って整数コチェイン $\delta c/\ell$ が定まり、

$$
\beta_\ell([\bar c])=[\delta c/\ell]
$$

と定める。この右辺が定義できるのは、

$$
\ell\,\delta(\delta c/\ell)=\delta^2c=0
$$

であり、整数コチェイン群には捩れがないため $\delta(\delta c/\ell)=0$ となるからである。

別の持上げが $c+\ell b$ であれば、割った余境界の差は $\delta b$ となり、同じコホモロジー類を与える。

代表を剰余係数の余境界 $\delta\bar v$ だけ変える場合、$\bar v$ の整数持上げを $v$ とする。新しい持上げとその余境界は

$$
c'=c+\delta v+\ell b,\qquad
\frac{\delta c'}{\ell}=\frac{\delta c}{\ell}+\delta b
$$

となる。ここでは $\delta^2=0$ を使った。したがって代表にも依存しない。また

$$
\ell\beta_\ell([\bar c])=[\delta c]=0
$$

となるため、像は常に $\ell$ 倍で消える。

二つの閉コチェインの和の持上げには個別の持上げの和を選べるため、余境界の加法性から $\beta_\ell$ は加法的である。

<a id="ref-hcp11-obstruction-operation"></a>

### 位相的障害を計算する合成写像

原論文が用いるSteenrod演算は剰余係数のコホモロジー類から、より高い次数の類を作る自然な加法的演算である。奇素数 $\ell$ について第一簡約冪 $\mathcal P^1$ は次数を $2(\ell-1)$ 上げ、$\ell=2$ では $Sq^2$ が次数を2上げる。本講では演算の構成や一般公理を用いず、次の合成の始域・終域と引用定理のみを使う。写像の積は右から順に作用させる。すなわち、まず係数を剰余化し、次にSteenrod演算で次数を上げ、最後にBockstein準同型で整数係数に戻す。

$$
D_\ell=\beta_\ell\mathcal P^1\rho_\ell:
 H^{2p}(X;\mathbb Z)\to H^{2p+2\ell-1}(X;\mathbb Z)
 \quad(\ell\text{ odd}),
$$

$$
D_2=\beta_2 Sq^2\rho_2:
 H^{2p}(X;\mathbb Z)\to H^{2p+3}(X;\mathbb Z).
$$

例えば余次元2で $\ell=2$ なら $H^4(X;\mathbb Z)\to H^7(X;\mathbb Z)$ であり、中間の剰余係数の次数は4、6である。$\ell D_\ell(\alpha)=0$ なので終域の捩れ情報を検査している。

<a id="thm-hcp11-ah-obstruction"></a>

<!-- formal-statement-start -->
> **定理（Atiyah–Hirzebruchの位相的障害と捩れ反例）**
> 滑らかな連結複素射影多様体 $X$、整数 $0\le p\le\dim_{\mathbb C}X$ に対し、整数係数代数的サイクル類 $\gamma\in H^{2p}(X;\mathbb Z)$ は、各素数 $\ell$ について $D_\ell(\gamma)=0$ を満たす。
>
> 一方、各素数 $\ell$ に対して滑らかな連結複素射影多様体 $X$ と位数 $\ell$ の類 $\alpha\in H^4(X;\mathbb Z)$ が存在し、
>
$$
D_\ell(\alpha)\ne0.
$$
<!-- formal-statement-end -->

出典：[M. F. Atiyah and F. Hirzebruch, Analytic cycles on complex manifolds, Topology 1 (1962), 25–45](https://doi.org/10.1016/0040-9383(62)90094-0)、[公開原文](https://hirzebruch.mpim-bonn.mpg.de/id/eprint/151/)。定理6.1（p.40）の必要条件は特異な複素解析部分空間も許す。コンパクト多様体では通常の特異コホモロジーで読める（同頁のRemarkとp.45の追記）。定理6.5（p.41）と命題6.7および直後のRemark (1)（p.42）が位数 $\ell$・次数4の射影的反例を与える。必要条件の証明には位相的K理論とスペクトル系列が使われ、存在構成には有限群のコホモロジーとSerreの射影多様体構成が使われる。これらの原論文の証明全体は引用に留める。

重要なのは、必要条件を満たさない実在の滑らかな射影多様体上の整数類が得られていることである。群の模型を作るだけでは反例にならない。

<a id="prop-hcp11-ah-consequence"></a>

<!-- formal-statement-start -->
> **命題（捩れ反例と有理化）**
> 複素次元2以上の滑らかな連結複素射影多様体 $X$ と素数 $\ell$ に対し、位数 $\ell$ の類 $\alpha\in H^4(X;\mathbb Z)$ が $D_\ell(\alpha)\ne0$ を満たすとする。この類は整数Hodge類だが、整数係数代数的サイクル類ではない。一方、その有理係数像は代数的サイクル類である。
<!-- formal-statement-end -->

見取り図：型の条件と位相的障害は異なる係数で判定される。前者は捩れを見失うが後者は検出する。

<!-- proof-start -->
### 証明

$\ell\alpha=0$ だから $\ell r_{\mathbb C}(\alpha)=0$。複素ベクトル空間では $\ell$ 倍が可逆なので $r_{\mathbb C}(\alpha)=0\in H^{2,2}(X)$。従って[整数Hodge類](#def-hcp11-integral-class)の条件を満たす。

もし $\alpha=\operatorname{cl}_{\mathbb Z}(z)$ なら [Atiyah–Hirzebruchの位相的障害と捩れ反例](#thm-hcp11-ah-obstruction)の必要条件により $D_\ell(\alpha)=0$ となる。これは仮定 $D_\ell(\alpha)\ne0$ に矛盾する。従って整数版の全射性は成立しない。

しかし $\ell r_{\mathbb Q}(\alpha)=r_{\mathbb Q}(\ell\alpha)=0$ であり、有理ベクトル空間で $\ell$ を割れば $r_{\mathbb Q}(\alpha)=0$。零有理サイクルの類がちょうどこれである。よってこの類は有理版の反例にはならない。
<!-- proof-end -->

位相的障害が消えることは代数的サイクル類であるための必要条件である。逆向きの含意はこの定理からは得られない。また整数反例がすべて捩れ元であるという結論も出ない。例えば第2節の群の模型は捩れを持たない格子でも有限指数の部分群が全射性を妨げ得ることを示した。

## 5. 演習

<a id="ex-hcp11-a1"></a>

#### HCP11-A1 捩れ部分と有理化

- Level: A

$A=\mathbb Z^2\oplus\mathbb Z/8\mathbb Z$ とする。$(0,0,\bar6)$ と $(1,0,\bar6)$ の位数（無限位数も含む）と $A\otimes\mathbb Q$ における像を求めよ。

<!-- solution-start -->
### 詳細解答

$\bar6$ の位数は $8/\gcd(8,6)=4$。実際 $6,12,18$ は8の倍数ではなく、24は8の倍数である。第一の元は他の成分が零なので位数4。第二の元は正整数 $m$ 倍すると第一成分が $m$ となり零にならないので無限位数である。

[アーベル群のテンソル積](../../../幾何系/ATOP/ATOP29/index.md#def-atop29-abelian-tensor)により $\bar6\otimes1=4\bar6\otimes(1/4)=0$。自由成分はそのまま有理ベクトル空間になるため像はそれぞれ $(0,0)$、$(1,0)$。
<!-- solution-end -->

<a id="ex-hcp11-a2"></a>

#### HCP11-A2 型の逆像

- Level: A

次数4の整数コホモロジーの模型を $A=\mathbb Z e\oplus\mathbb Z f\oplus\mathbb Z/5\mathbb Z$ とする。複素係数像で $e$ が $(2,2)$ 型、$f$ の $(3,1)$ 成分が非零であるとする。整数Hodge類を求めよ。

<!-- solution-start -->
### 詳細解答

任意の元は $ae+bf+\tau$（$a,b\in\mathbb Z$、$\tau\in\mathbb Z/5\mathbb Z$）である。[整数コホモロジーの係数変更と核](#prop-hcp11-coefficient-kernel)と同じく捩れは複素化で零となる。型別射影を $\pi_{3,1}$ と書くと、[Hodge型部分空間](../../../幾何系/HOD/HOD1-06/index.md#def-hod1-06-hodge-summand) の直和分解から、これは複素線形写像であり型 $(2,2)$ の成分を零に送る。従って

$$
\pi_{3,1}(r_{\mathbb C}(ae+bf+\tau))
 =b\,\pi_{3,1}(r_{\mathbb C}(f)).
$$

仮定で $\pi_{3,1}(r_{\mathbb C}(f))\ne0$ なので、[整数Hodge類](#def-hcp11-integral-class) となるには $b=0$ が必要である。逆に $b=0$ なら複素係数像は $a r_{\mathbb C}(e)$ で $(2,2)$ 型である。よって群は $\mathbb Z e\oplus\mathbb Z/5\mathbb Z$。
<!-- solution-end -->

<a id="ex-hcp11-a3"></a>

#### HCP11-A3 余核の計算

- Level: A

$L=\mathbb Z e$、$I=6\mathbb Z e$ とする。$2e+I$ の位数と、整数・有理での全射性を判定せよ。

<!-- solution-start -->
### 詳細解答

$m(2e+I)=0$ は $2m$ が6で割り切れることと同値なので、最小の正整数は3である。$e\notin I$ だから整数で全射でない。しかし $L/I\cong\mathbb Z/6\mathbb Z$ は有限群であり、[有理Hodge予想と整数余核の有限性](#prop-hcp11-rational-criterion)の群論部分に対応する有理全射性は成立する。直接にも任意の $q e$ は $(q/6)(6e)$ と書ける。
<!-- solution-end -->

<a id="ex-hcp11-a4"></a>

#### HCP11-A4 余次元1の捩れ

- Level: A

滑らかな連結複素射影多様体 $X$ の $H^2(X;\mathbb Z)$ に位数3の類 $\alpha$ があると仮定する。整数係数代数的サイクルで実現できるか。

<!-- solution-start -->
### 詳細解答

$3r_{\mathbb C}(\alpha)=r_{\mathbb C}(3\alpha)=0$ から $r_{\mathbb C}(\alpha)=0$。これは型 $(1,1)$ の部分空間に入る。$H^2(X;\mathbb Z)$ に非零類があるので次元0の点ではない。[射影埋め込みからのKähler形式](../../../幾何系/KAH/KAH1-14/index.md#prop-kah1-14-projective-restriction) によりコンパクトKähler多様体であり、[Lefschetz (1,1)定理](../HCP3/index.md#thm-hcp3-lefschetz-11) を適用すると正則線束の第一Chern類として実現できる。[射影GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)により代数的線束となり、[因子のサイクル類と第一Chern類](../HCP3/index.md#prop-hcp3-divisor-chern)によって整数係数因子の類となる。従って実現できる。位数3という情報だけで非代数性は判定できない。
<!-- solution-end -->

<a id="ex-hcp11-b1"></a>

#### HCP11-B1 分母払い後の差

- Level: B

群の模型 $L=\mathbb Z\oplus\mathbb Z/4\mathbb Z$ において $\alpha=(1,\bar1)$、サイクル類の像 $I$ は $\gamma=(3,\bar1)$ で生成されるとする。有理化で $3\alpha=\gamma$ となるが、整数での差を求め、$m\alpha\in I$ を満たす最小の正整数 $m$ を求めよ。

<!-- solution-start -->
### 詳細解答

$3\alpha=(3,\bar3)$ なので $3\alpha-\gamma=(0,\bar2)$。この差の位数は2であり、2倍を取ると $6\alpha=2\gamma$。

最小性も確かめる。$m\alpha=k\gamma$ とすると自由成分から $m=3k$。捩れ成分の条件は $\bar m=\bar k$、すなわち

$$
3k-k=2k\equiv0\pmod4.
$$

従って $k$ は偶数であり、$m>0$ なら最小は $k=2,m=6$ である。分母3だけでは足りない。
<!-- solution-end -->

<a id="ex-hcp11-b2"></a>

#### HCP11-B2 Bocksteinの持上げ

- Level: B

整数自由余鎖複体の連続する次数 $j,j+1,j+2$ が $\mathbb Z,\mathbb Z,0$ で、余境界が順に6倍、零であり、次数 $j-1$ は零とする。係数を $\mathbb F_2$ に変えた次数 $j$ の元 $\bar1$ のBockstein像を整数係数で求め、その位数を確かめよ。

<!-- solution-start -->
### 詳細解答

[Bockstein準同型の持上げ公式](#ref-hcp11-bockstein) をこの自由余鎖複体に適用する。剰余係数の6倍写像は零だから $\bar1$ は閉コチェインである。整数係数の持上げを $c=1$ と取ると、

$$
\delta c=6,\qquad \frac{\delta c}{2}=3.
$$

整数係数の次数 $j+1$ では全てのコチェインが閉で、余境界の像は6の倍数全体である。従って

$$
H^{j+1}=\mathbb Z/6\mathbb Z,\qquad
\beta_2([\bar1])=\bar3.
$$

$\bar3\ne0$ だが $2\bar3=\bar0$ なので位数2である。ここで終域のバーは6を法とする剰余類を表す。

持上げを $1+2a$（$a\in\mathbb Z$）に換えると、

$$
\frac{\delta(1+2a)}{2}=\frac{6+12a}{2}=3+6a.
$$

差は余境界の像に入るので、商では同じ類である。
<!-- solution-end -->

<a id="ex-hcp11-b3"></a>

#### HCP11-B3 必要条件の使い方

- Level: B

$X$ を滑らかな連結複素射影多様体とし、$u\in H^4(X;\mathbb Z)$ は位数2、$D_2(u)\ne0$ とする。$D_2$ の終域の次数を求め、整数Hodge類か、整数サイクル類か、有理像はサイクル類かを順に判定せよ。

<!-- solution-start -->
### 詳細解答

[障害を検査する合成写像](#ref-hcp11-obstruction-operation) の各演算による次数と係数の変化を順に書くと

$$
H^4(X;\mathbb Z)
\xrightarrow{\rho_2}H^4(X;\mathbb F_2)
\xrightarrow{Sq^2}H^6(X;\mathbb F_2)
\xrightarrow{\beta_2}H^7(X;\mathbb Z)
$$

となる。終域は整数係数の7次コホモロジー群である。

$2u=0$ なので $2r_{\mathbb C}(u)=0$ である。複素ベクトル空間では2倍が可逆だから $r_{\mathbb C}(u)=0$ となる。従って[整数Hodge類](#def-hcp11-integral-class)である。[Atiyah–Hirzebruchの位相的障害と捩れ反例](#thm-hcp11-ah-obstruction)の必要条件に反するので整数サイクル類ではない。

一方、$2r_{\mathbb Q}(u)=0$ から $r_{\mathbb Q}(u)=0$ となる。これは零サイクルの有理係数類である。
<!-- solution-end -->

<a id="ex-hcp11-c1"></a>

#### HCP11-C1 二種類の整数障害を分離する

- Level: C

群の模型 $L=\mathbb Z e_1\oplus\mathbb Z e_2\oplus\mathbb Z/4\mathbb Z$ において $I$ が $(2,0,\bar1)$ と $(0,3,\bar0)$ で生成されるとする。

1. $L/I$ の元を $0\le a<2,\ 0\le b<3,\ 0\le c<4$ の代表 $(a,b,\bar c)$ で一意に表せることを示せ。
2. $\alpha=(1,1,\bar1)$ の剰余類の位数を求めよ。
3. 整数版と有理版の全射性に対応する条件を判定せよ。また第二生成元を除くと判定はどう変わるか。

<!-- solution-start -->
### 詳細解答

(1) 任意の $(x,y,\bar z)$ に対し整数の除法で $x=2k+a$、$y=3l+b$ と書く。二つの生成元をそれぞれ $k,l$ 倍して引けば

$$
(x,y,\bar z)-k(2,0,\bar1)-l(0,3,\bar0)
=(a,b,\overline{z-k}).
$$

最後の剰余類を $0\le c<4$ で表す。二つの標準形の差が $I$ に入るなら第一成分の差は2の倍数で絶対値が2未満、第二成分は3の倍数で絶対値が3未満。従って両差は零、生成元の係数 $k,l$ も零となり、第三成分も等しい。代表は一意。余核の元の数は $2\cdot3\cdot4=24$。

(2) $m\alpha=k(2,0,\bar1)+l(0,3,\bar0)$ の第一・第二成分から $m=2k=3l$。よって $m$ は6の倍数、第三成分から $m-k\equiv0\pmod4$。$k=m/2$ なので第三成分の条件は

$$
m-k=m/2\equiv0\pmod4
\quad\Longleftrightarrow\quad 8\mid m.
$$

従って全成分の条件は $6\mid m$ かつ $8\mid m$ である。6と8の最小公倍数は24だから位数24。実際 $24\alpha=12(2,0,\bar1)+8(0,3,\bar0)$（第三成分は両辺とも零）。

(3) 余核は非零なので整数全射ではない。他方24元の有限群なので[有理Hodge予想と整数余核の有限性](#prop-hcp11-rational-criterion)の群論部分に対応する有理全射性は成立する。第二生成元を除くと、どの像も第二座標が零であり、$e_2$ の剰余類はどの正整数倍も零にならない。余核は無限、かつ有理化後も第二座標が得られないので有理全射性も失敗する。
<!-- solution-end -->

## 6. 次の問い

整数係数の予想は余次元2の反例によって否定されるが、[有理係数版](../HCP1/index.md#ref-hcp1-conjecture)は別の問題である。次は複素次元4の中間次数に戻り、Lefschetz理論が届く部分と新しい問題が残る部分を分けて考える。
