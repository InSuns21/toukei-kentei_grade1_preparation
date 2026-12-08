# HCP3 Lefschetz (1,1)定理：指数列・Hodge分解・GAGAで閉じる

## 1. 線束の存在障害を型で読み直す

[第一Chern類の存在障害と逆像](../HCP2/index.md#prop-hcp2-obstruction-fibers)によって、整数二次類が正則線束から来るかどうかは、正則関数層の二次コホモロジーへの写像で判定できるようになった。一方、[有理Hodge類](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-hodge-class)は複素化した類の型で判定する。二つの判定がどう一致するのかを調べると、余次元1のHodge予想に到達する。

まず $M$ をコンパクトKähler多様体とする。$r_{\mathbb C}:H^2(M;\mathbb Z)\to H^2(M;\mathbb C)$ は係数包含に伴う写像である。$H^{p,q}(M)$ は[Hodge型部分空間](../../../幾何系/HOD/HOD1-06/index.md#def-hod1-06-hodge-summand)を表す。多様体は境界なしとし、複素次元を超える型は零空間とする。二次類 $a$ のHodge分解における型別射影を

$$
a^{p,q}=\operatorname{pr}^{p,q}(a)
$$

と書く。形式に同じ上付き添字を使うときは点ごとの型成分を表し、両者の対応には調和代表を用いる。$H^2(M,\mathcal O_M)$ は正則関数の層コホモロジーであり、ここではまだ $H^{0,2}(M)$ と同一視しない。

## 2. 整数類から正則関数層への写像

局所定数の整数値関数を正則関数とみなす包含 $\underline{\mathbb Z}\to\mathcal O_M$ が、前講の障害写像 $\iota_2$ を誘導する。これを計算するには、層の写像を微分形式の複体へ持ち上げる。

$\mathcal A^k$ を滑らかな複素係数 $k$ 形式の層、$\mathcal A^{0,k}$ を滑らかな $(0,k)$ 形式の層とする。滑らかな $(p,q)$ 形式の層は一般に $\mathcal A^{p,q}$ と書く。形式の $(0,k)$ 成分を取る写像を $P_k$ と書く。

[型別外微分の局所公式](../../../幾何系/CM/CM2-02/index.md#thm-cm2-02-local-formula)によると

$$
d=\partial+\bar\partial
$$

である。型別外微分の二つの作用素は、形式の型を次のように変える。

$$
\partial:\mathcal A^{p,q}\to\mathcal A^{p+1,q},
\qquad
\bar\partial:\mathcal A^{p,q}\to\mathcal A^{p,q+1}.
$$

従って外微分後に第一添字が零となる項は、もともと第一添字が零だった成分に $\bar\partial$ を作用させたものだけである。従って

$$
P_{k+1}(d\eta)=\bar\partial(P_k\eta).
$$

この等式は、型を取り出す操作がコホモロジー類の写像を作るための鍵である。

[曲線の場合のDolbeault比較](../../CAG/CAG1-12/index.md#thm-cag1-12-dolbeault-isomorphism)と同じ方法で、正則関数層の二次コホモロジーを[Dolbeaultコホモロジー](../../../幾何系/CM/CM2-04/index.md#def-cm2-04-dolbeault-cohomology) $H_{\bar\partial}^{0,2}(M)$ と同定する。すなわち閉 $(0,2)$ 形式を $\bar\partial$ 完全形式による差で割った群である。次に[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)の調和代表による同型で $H^{0,2}(M)$ に移す。この合成同型を

$$
\Phi:H^2(M,\mathcal O_M)\to H^{0,2}(M)
$$

と書く。

<a id="prop-hcp3-obstruction-projection"></a>

<!-- formal-statement-start -->
> **命題（障害写像とHodge射影）**
> コンパクトKähler多様体 $M$ について、解析的指数完全列の誘導写像を $\iota_2:H^2(M;\mathbb Z)\to H^2(M,\mathcal O_M)$ とする。正則関数層のコホモロジーをDolbeault群、さらにHodge型部分空間と同定する同型を $\Phi$ とする。このとき
>
$$
\Phi\iota_2(\alpha)=
\operatorname{pr}^{0,2}\bigl(r_{\mathbb C}(\alpha)\bigr)
$$
>
> が任意の整数類 $\alpha$ に対して成立する。
<!-- formal-statement-end -->

### 証明の見取り図

まず滑らかな形式で二つの層を解消する。次に複体の写像が元の層の包含を延長していることを確かめる。最後に一意な調和代表で計算してHodge射影を得る。

<!-- proof-start -->
### 証明

局所定数複素数の層 $\underline{\mathbb C}$ はde Rham複体で解消される。零次の核は、外微分が零、すなわち各点の十分小さな連結座標近傍で一定となる滑らかな関数からなり、正の次数の局所完全性は座標球上のPoincaré補題による。他方、[局所bar∂-Poincaré補題と零次の核](../../../幾何系/CM/CM2-03/index.md#prop-cm2-03-local-kernel)を $p=0$ に適用すると、正則関数層はDolbeault複体で解消される。

$$
\begin{array}{cccccc}
\underline{\mathbb C}&\longrightarrow&\mathcal A^0&
\xrightarrow{d}&\mathcal A^1&\xrightarrow{d}\cdots\\
\downarrow&&\downarrow P_0&&\downarrow P_1&\\
\mathcal O_M&\longrightarrow&\mathcal A^{0,0}&
\xrightarrow{\bar\partial}&\mathcal A^{0,1}&
\xrightarrow{\bar\partial}\cdots
\end{array}
$$

$P_0$ は恒等写像であり、左端の縦矢印は定数関数を正則関数として読む包含である。各形式の層は滑らかな1の分割を掛けられる細層である。[細層の非巡回性](../../CAG/CAG1-12/index.md#lem-cag1-12-fine-acyclic)により、この解消の大域切断複体で層コホモロジーを計算できる。定数層と特異コホモロジーの比較は前講と同じ自然な比較を使う。

従って左端の包含の誘導写像は

$$
[\eta]_d\longmapsto[P_2\eta]_{\bar\partial}
$$

となる。角括弧の下添字 $d,\bar\partial$ はどちらの微分に関するコホモロジー類かを指定する。実際、閉形式の像は次の通り閉形式である。

$$
d\eta=0\quad\Longrightarrow\quad
\bar\partial P_2\eta=P_3(d\eta)=0.
$$

代表を $\eta+d\xi$ に換えても

$$
P_2(\eta+d\xi)-P_2\eta=\bar\partial P_1\xi
$$

だから像の類は変わらない。

整数層の包含は $\underline{\mathbb Z}\to\underline{\mathbb C}\to\mathcal O_M$ と分解する。従って $\iota_2(\alpha)$ は $r_{\mathbb C}(\alpha)$ の任意の閉形式代表にこの操作を行った類となる。

ここでコンパクトKählerという仮定を使う。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)に従い $r_{\mathbb C}(\alpha)$ の一意な調和代表を

$$
h=h^{2,0}+h^{1,1}+h^{0,2}
$$

と型別に分ける。それぞれは調和形式である。従って像は $[h^{0,2}]_{\bar\partial}$ であり、[Dolbeaultコホモロジーの調和代表定理](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-dolbeault-harmonic)でこの類をde Rham側へ戻すと $[h^{0,2}]_d$ となる。これはまさに $r_{\mathbb C}(\alpha)$ の $(0,2)$ 成分である。
<!-- proof-end -->

例えば $h^{2,0}=u$、$h^{1,1}=v$、$h^{0,2}=w$ であれば、この写像が検査するのは $w$ だけである。しかし整数類から来た場合には、次節の共役条件が $u$ も制御する。

## 3. Lefschetz (1,1)定理の解析的部分

整数類に「型が $(1,1)$」という条件を課すときは、その複素係数像を判定する。整数類のうち有限位数を持つものをtorsionという。$m\alpha=0$ なら $mr_{\mathbb C}(\alpha)=0$ となるが、複素ベクトル空間では $m$ で割れるため像は零である。従って零でないtorsionも以下の右辺に含まれる。

<a id="thm-hcp3-lefschetz-11"></a>

<!-- formal-statement-start -->
> **定理（Lefschetz (1,1)定理）**
> コンパクトKähler多様体 $M$ の正則線束の同型類の群を $\operatorname{Pic}_{\mathrm{hol}}(M)$ とする。整数係数第一Chern類の写像について
>
$$
c_1(\operatorname{Pic}_{\mathrm{hol}}(M))
=\{\alpha\in H^2(M;\mathbb Z):
r_{\mathbb C}(\alpha)\in H^{1,1}(M)\}.
$$
>
> 特に右辺の整数類はtorsionも含め、すべて正則線束で実現できる。
<!-- formal-statement-end -->

### 証明の見取り図

指数列の完全性で線束の存在条件を得る。[障害写像とHodge射影](#prop-hcp3-obstruction-projection)でそれを $(0,2)$ 成分の消滅に置き換える。整数類の複素係数像は共役不変なので $(2,0)$ 成分も消える。

<!-- proof-start -->
### 証明

[第一Chern類の存在障害と逆像](../HCP2/index.md#prop-hcp2-obstruction-fibers)から

$$
\alpha\in\operatorname{im}c_1
\quad\Longleftrightarrow\quad
\iota_2(\alpha)=0.
$$

[障害写像とHodge射影](#prop-hcp3-obstruction-projection)の同型 $\Phi$ により、これは $r_{\mathbb C}(\alpha)^{0,2}=0$ と同値である。整数係数から実係数を経由して複素係数へ移したため、$r_{\mathbb C}(\alpha)$ は複素共役で不変である。[複素共役による調和形式の型交換](../../../幾何系/HOD/HOD1-07/index.md#lem-hod1-07-conjugation-harmonic)と直和分解の一意性から

$$
r_{\mathbb C}(\alpha)^{2,0}
=\overline{r_{\mathbb C}(\alpha)^{0,2}}.
$$

従って $(0,2)$ 成分が零なら $(2,0)$ 成分も零となり、残る成分は $(1,1)$ だけである。逆に $(1,1)$ 型なら $(0,2)$ 成分は零で、同じ同値を逆にたどると線束が存在する。整数類を複素係数像そのものと同一視していないので、torsionに対してもこの議論は成立する。
<!-- proof-end -->

### 3.1 存在と一意性

射影直線では [HCP2のChern数の計算](../HCP2/index.md#prop-hcp2-winding)により $c_1(\mathcal O(d))=dh$ であり、$h$ は点の双対類である。二次コホモロジーは型 $(1,1)$ のみなので、任意の整数 $d$ について定理の存在条件を満たす。

一方、複素トーラス上では [位相的には自明でも正則には非自明な線束](../../CAG/CAG1-10/index.md#prop-cag1-10-flat-torus)が存在する。第一Chern類が零という条件だけでは線束の正則同型類は決まらない。線束の存在を判定するのが本定理であり、逆像の違いは[第一Chern類の存在障害と逆像](../HCP2/index.md#prop-hcp2-obstruction-fibers)の $H^1(M,\mathcal O_M)/\operatorname{im}\iota_1$ が測る。

### 3.2 共役条件を失う場合

複素係数類そのものに対して $(0,2)$ 成分が零であることと $(1,1)$ 型であることは同値でない。例えば平坦な複素二次元トーラス $M=(\mathbb C/(\mathbb Z+i\mathbb Z))^2$ で $dz_1\wedge dz_2$ は非零の定数係数調和 $(2,0)$ 形式である。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)の調和代表の一意性から非零の二次類を与える。その $(0,2)$ 成分は零だが、共役で不変ではない。この類は整数係数から来ないので定理と矛盾しない。

## 4. 射影性を使って代数的サイクルに戻す

ここから $X$ を滑らかな連結複素射影多様体、$M=X^{\mathrm{an}}$ とする。$n=\dim_{\mathbb C}X$ と置く。$n=0$ なら $X$ は一点で、二次群も余次元1のサイクル群（該当する部分多様体がないため零とする）も零なので以下の二つの主張は自明に成立する。以下は $n\ge1$ とする。[射影埋め込みからKähler形式を作る定理](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)により $M$ はコンパクトKählerである。従って前節で得た正則線束は、[射影GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)により代数的線束の解析化になる。

しかし代数的線束が得られただけでは、Hodge予想に必要なサイクル類との比較は終わっていない。線束の有理切断（一般点での線束の元）から[Cartier因子](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor)を作り、その零・極の位数と位相的第一Chern類を結び付ける。整数係数の余次元1サイクルとは既約な余次元1部分多様体の有限整数線形結合である。その[サイクル類](../../CYC/CYC10/index.md#def-cyc10-cycle-class)は基本類のPoincaré双対であり、整数係数で比較する。

<a id="prop-hcp3-divisor-chern"></a>

<!-- formal-statement-start -->
> **命題（因子のサイクル類と第一Chern類）**
> 滑らかな連結複素射影多様体 $X$ 上の代数的線束 $L$ に対し、ある整数係数の余次元1サイクル $D$ が存在し
>
$$
\operatorname{cl}_X(D)=c_1(L^{\mathrm{an}})
\quad\text{in }H^2(X^{\mathrm{an}};\mathbb Z)
$$
>
> が成立する。具体的には非零有理切断の因子を $D$ として取れる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

次元0の場合は上で確認したので $n\ge1$ とする。滑らかな多様体の局所環は正則局所環であり整域なので、異なる既約成分は交わらない。成分は有限個で、連結性から $X$ は既約である。一般点の線束のファイバーは関数体上の一次元空間なので、非零有理切断 $s$ を一つ選ぶ。

局所基底 $e_i$ で $s=f_i e_i$ と書く。重なりでの局所枠の取り替えから

$$
e_j=g_{ij}e_i,\qquad f_i e_i=f_jg_{ij}e_i,
\qquad \frac{f_i}{f_j}=g_{ij}.
$$

各 $f_i$ は非零有理関数であり、$g_{ij}$ は代数的線束の遷移関数だから比は重なりで正則単元である。従って、[Cartier因子の定義](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor)を満たす。付随層の局所基底 $1/f_i$ も同じ遷移関数を持つので、[Cartier因子からの付随層](../../AG/AG2-07/index.md#prop-ag2-07-associated-gluing)を $L$ と同定できる。実際、

$$
\frac1{f_j}=\frac{f_i}{f_j}\frac1{f_i}
=g_{ij}\frac1{f_i}
$$

なので、局所基底 $1/f_i$ を $e_i$ に送る同型は重なりで一致する。

ここで局所方程式の零・極の位数を整数係数として数えたサイクルを $D=\sum_j m_j D_j$ とする。$D_j$ は相異なる既約な余次元1部分多様体であり、$m_j$ は負でもよい。滑らかさにより余次元1点の局所環は離散付値環で、位数が定義される。

位相的比較には支持付きの第一Chern類を用いる。線束と閉集合 $Y$ の補集合上の非零枠 $s$ の組に対する相対第一Chern類は $H^2(M,M\setminus Y;\mathbb Z)$ に属し、絶対群への写像で通常の $c_1$ になる。これは線束の自明化を延長する障害であり、法円板では境界の枠を円板内の枠に対して比較して計算できる。以下では因子の台を $Y$ として、この相対Chern類の標準的な構成を用いる。

具体的に $S$ を各成分の特異集合および異なる成分の交わりの和とする。補集合 $U=M\setminus S$ 上では因子の台は互いに交わらない滑らかな複素超曲面である。

各成分の近くで法方向の局所座標 $z$ を選ぶと、切断の係数は

$$
z^{m_j}u
$$

と書ける。ここで $u$ は近傍全体で零点を持たない正則関数である。滑らかな点では超曲面の局所方程式は法座標 $z$ であり、その零・極を位数 $m_j$ の分だけ除けば単元 $u$ が残る。因子の外で $s$ は非零正則枠となる。

接方向の座標を固定し、法円板 $|z|\le\rho$ に制限する。以下 $f(z)=z^{m_j}u(z)$、プライムはこの一つの複素変数 $z$ での導関数とする。境界上では $f\ne0$ だから、積の微分と商の計算により

$$
\frac{f'(z)}{f(z)}
=\frac{m_j z^{m_j-1}u(z)+z^{m_j}u'(z)}{z^{m_j}u(z)}
=\frac{m_j}{z}+\frac{u'(z)}{u(z)}.
$$

複素法円板の正向き境界上で、切断の係数を絶対値で割って円周への写像としたときの[円周ループの巻き数](../../../幾何系/ATOP/ATOP6/index.md#def-atop6-winding-number)は

$$
\frac{1}{2\pi i}\oint
\left(\frac{m_j}{z}+\frac{u'(z)}{u(z)}\right)dz
=m_j.
$$

第1項は $z=\rho e^{it}$（$0\le t\le2\pi$）と置き、実変数 $t$ による接ベクトル $dz/dt=iz$ で線積分を引き戻すと $m_j$ になる。第2項は円板上の正則対数 $\ell=\log u$ に対し $\ell'=u'/u$ であり、連鎖律で $\ell'(z(t))z'(t)=d(\ell(z(t)))/dt$ となるので、閉路上の端点差は零である。

相対第一Chern類の法円板上での評価はこの整数である。実際、境界の枠 $s=f e_i$ を外側の円板の枠とし、円板二枚を球面に貼り合わせる。内側の枠を $u e_i$ に取り替えると遷移関数は $z^{m_j}$ となる。これは $\mathbb C^\times$ 全体に延長するので射影直線の二つの標準チャートでの遷移関数としても使える。[射影直線の遷移関数によるChern数](../HCP2/index.md#prop-hcp2-winding)と同じ境界比較で評価が得られる。正の零点が正の係数になる。

$Y_U=Y\cap U$、$N_j=D_j^{\mathrm{an}}\cap U$ と置く。各 $N_j$ は $U$ 内で閉じた埋め込み部分多様体で、法束は複素直線束なので実階数2の向き付き束である。ここでは各部分多様体が非コンパクトであっても適用できる整数係数Thom同型を用いる（閉多様体の場合の[相対双対類の構成](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-relative-dual)の一般形であり、その閉多様体の仮定を $U$ に課すわけではない）。

$$
H^0(Y_U;\mathbb Z)\simeq H^2(U,U\setminus Y_U;\mathbb Z).
$$

この同型は各点の法円板で1となる相対類を用いるため、逆写像は各連結成分上の法円板での整数評価を返す。上の評価は $N_j$ の各点で $m_j$ であるから、支持付き相対類はこの整数を成分ごとに指定したものに等しい。絶対群への像を局所有限基本類とcap積で双対化すれば、$N_j$ の基本類の包含像の $m_j$ 倍の和になる。これは $D$ の基本類を $U$ に制限したものなので、$U$ 上でサイクル類と一致する。

最後に除いた集合を戻す。$S$ の複素次元は高々 $n-2$（$n=\dim_{\mathbb C}X$）なので、$H_{2n-2}^{BM}(S)=H_{2n-3}^{BM}(S)=0$ である。ここで $BM$ は[局所有限ホモロジー](../../CYC/CYC10/index.md#def-cyc10-bm-homology)を表す。$S$ が空の場合も成立する。[サイクルの基本類を特異部分を越えて延長する定理](../../CYC/CYC10/index.md#thm-cyc10-fundamental-class)で使った局所有限ホモロジーの完全列により

$$
H_{2n-2}^{BM}(M)\longrightarrow H_{2n-2}^{BM}(U)
$$

は同型となる。実際、完全列の左隣が $H_{2n-2}^{BM}(S)$、右隣が $H_{2n-3}^{BM}(S)$ であり、どちらも零だからである。向き付けられた境界なし実 $2n$ 次元多様体 $T=M,U$ に対する局所有限版Poincaré双対性

$$
H^2(T;\mathbb Z)\xrightarrow{\ \frown[T]_{BM}\ }H_{2n-2}^{BM}(T)
$$

は同型で、開集合への制限と可換である。これはコンパクト支持コホモロジーと通常ホモロジーの双対性とは異なる形である。従って $H^2(M;\mathbb Z)\to H^2(U;\mathbb Z)$ も同型、特に単射である。従って $U$ 上で一致した二つの類は $M$ 上でも一致する。$D$ のサイクル類は[CYC10のサイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)で定義した基本類の双対であるから、結論が得られる。
<!-- proof-end -->

ここで相対第一Chern類の構成、局所有限版の双対性と整数係数Thom同型は、非コンパクト多様体・支持付きコホモロジーに対する標準形を用いた。一般証明は本講の範囲外である。局所有限版の双対性については Fulton, *Intersection Theory*, §19.1 を参照できる。相対第一Chern類は複素線束を向き付き実階数2の束とみなした相対Euler類（非零枠を指定したEuler類）として構成でき、法円板での評価は上の貼り合わせ計算による。

## 5. 余次元1の有理Hodge予想

整数係数の定理を有理係数へ移すには分母を払えばよい。ただし複素係数の $(1,1)$ 部分全体が有理係数から来るとは限らない。$CH^1(X)$ は余次元1サイクルを[有理同値](../../CYC/CYC1/index.md#def-cyc1-rational-equivalence)で割った群であり、$\operatorname{cl}_{\mathbb Q}$ は整数サイクル類写像の有理係数への拡張である。

<a id="thm-hcp3-rational-divisors"></a>

<!-- formal-statement-start -->
> **定理（余次元1の有理Hodge予想）**
> 滑らかな連結複素射影多様体 $X$ に対して、余次元1のChow群の有理化から有理Hodge類へのサイクル類写像
>
$$
\operatorname{cl}_{\mathbb Q}: CH^1(X)\otimes_{\mathbb Z}\mathbb Q
\longrightarrow H^2(X^{\mathrm{an}};\mathbb Q)\cap H^{1,1}(X^{\mathrm{an}})
$$
>
> は全射である。右辺の共通部分は複素係数コホモロジー内で取る。
<!-- formal-statement-end -->

### 証明の見取り図

有理類の分母を払い整数類へ移す。解析的Lefschetz定理で線束を作り、GAGAで代数化し、因子のサイクル類を取る。最後に整数倍を割り戻す。

<!-- proof-start -->
### 証明

$M=X^{\mathrm{an}}$ と置く。次元0のときは両群が零であるから $n\ge1$ とする。コンパクト滑らかな多様体は有限CW複体のホモトピー型を持つ。有限自由整数係数の胞体コチェイン複体を $\mathbb Q$ でテンソルすると有理係数複体になる。$\mathbb Q$ への局所化は完全なのでコホモロジーと可換し

$$
H^2(M;\mathbb Z)\otimes_{\mathbb Z}\mathbb Q
\simeq H^2(M;\mathbb Q).
$$

係数包含に伴う写像を $r_{\mathbb Q}:H^2(M;\mathbb Z)\to H^2(M;\mathbb Q)$ とする。従って有理Hodge類 $\beta$ は有限個の整数類の有理線形結合で書ける。その係数の分母の公倍数 $N>0$ を選べば、ある整数類 $\alpha\in H^2(M;\mathbb Z)$ が存在して

$$
r_{\mathbb Q}(\alpha)=N\beta
$$

となる。$\beta_{\mathbb C}$ を有理類 $\beta$ の複素係数像と書く。$\beta$ は $(1,1)$ 型なので

$$
r_{\mathbb C}(\alpha)=N\beta_{\mathbb C}\in H^{1,1}(M).
$$

$M$ はコンパクトKählerなので[Lefschetz (1,1)定理](#thm-hcp3-lefschetz-11)を適用できる。$c_1(L_{\mathrm{hol}})=\alpha$ となる正則線束を取る。$X$ は射影的なので[GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)で $L_{\mathrm{hol}}\simeq L^{\mathrm{an}}$ となる代数的線束 $L$ が存在する。[因子のサイクル類と第一Chern類](#prop-hcp3-divisor-chern)で整数係数サイクル $D$ を選ぶと

$$
\operatorname{cl}_{\mathbb Q}([D])=r_{\mathbb Q}(\alpha)=N\beta.
$$

線形性により $\operatorname{cl}_{\mathbb Q}([D]\otimes 1/N)=\beta$ である。逆方向、すなわち余次元1のサイクル類が有理Hodge類に入ることは[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)を $p=1$ に適用して得られる。
<!-- proof-end -->

### 5.1 射影平面の例

$X=\mathbb P^2_{\mathbb C}$ とする。[射影空間の整数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)より

$$
H^2(X^{\mathrm{an}};\mathbb Z)=\mathbb Zh.
$$

ここで $h$ は直線の双対類である。[サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)から、この生成元は $(1,1)$ 型である。

直線 $H$ を定める一次斉次式は超平面束 $\mathcal O(1)$ の切断で、零因子が $H$ である。[因子のサイクル類と第一Chern類](#prop-hcp3-divisor-chern)により $c_1(\mathcal O(1)^{\mathrm{an}})=h$ となる。第一Chern類は[テンソル積・双対の群演算](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)に関する準同型なので $c_1(\mathcal O(-3)^{\mathrm{an}})=-3h$ である。従って有理Hodge類 $\beta=-3h/2$ に対して

$$
2\beta=-3h=r_{\mathbb Q}(c_1(\mathcal O(-3)^{\mathrm{an}})).
$$

直線 $H$ の負の三倍の因子 $D=-3H$ に対し

$$
\operatorname{cl}_{\mathbb Q}(D/2)=-\frac32h.
$$

Hodge予想は有効サイクルだけでの表現を要求しない。負の係数も有理係数も許される。

### 5.2 仮定の役割

コンパクトKähler性はHodge分解と共役による型判定に使った。射影性はそれに加えてGAGAを使うために必要である。非射影コンパクトKähler多様体でも解析的Lefschetz定理は成立するが、上記のGAGAの代数化はそのまま適用できない。さらに余次元2では必要な類は $(2,2)$ 型の四次類であり、指数完全列の第一Chern類写像の終域は二次群なので、今回の証明だけでは届かない。

## 6. 演習

### Level A

<a id="ex-hcp3-a1"></a>

#### HCP3-A1 複体の写像

- Level: A

複素多様体上の1形式 $\xi=\xi^{1,0}+\xi^{0,1}$ について $(d\xi)^{0,2}$ を計算し、二次の閉形式代表を $d\xi$ だけ変更しても $(0,2)$ Dolbeault類が変わらないことを示せ。

<!-- solution-start -->
### 詳細解答

$d=\partial+\bar\partial$ で各項の型を計算すると

$$
d\xi=\partial\xi^{1,0}
+\bar\partial\xi^{1,0}
+\partial\xi^{0,1}
+\bar\partial\xi^{0,1}.
$$

順に $(2,0),(1,1),(1,1),(0,2)$ だから、$(d\xi)^{0,2}=\bar\partial\xi^{0,1}$。従って閉形式 $\eta$ を $\eta+d\xi$ に換えたとき、対応する $(0,2)$ 成分の差はDolbeault完全形式になる。[Dolbeaultコホモロジーの定義](../../../幾何系/CM/CM2-04/index.md#def-cm2-04-dolbeault-cohomology)により両者は同じ類を表す。
<!-- solution-end -->

<a id="ex-hcp3-a2"></a>

#### HCP3-A2 共役から残る型

- Level: A

コンパクトKähler多様体の二次複素係数類 $a$ が共役不変で、$a^{0,2}=0$ とする。$a^{2,0}$ と $a^{1,1}$ の共役について何が分かるか。

<!-- solution-start -->
### 詳細解答

[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)で $a=a^{2,0}+a^{1,1}+a^{0,2}$ と分ける。[複素共役による調和形式の型交換](../../../幾何系/HOD/HOD1-07/index.md#lem-hod1-07-conjugation-harmonic)で共役は第一・第二添字を交換する。$a=\bar a$ の $(2,0)$ 成分を比較すると

$$
a^{2,0}=\overline{a^{0,2}}=0,\qquad
a^{1,1}=\overline{a^{1,1}}.
$$

従って $a$ は共役不変な $(1,1)$ 型の類である。ただしこれだけでは整数性までは分からない。
<!-- solution-end -->

<a id="ex-hcp3-a3"></a>

#### HCP3-A3 torsion類

- Level: A

コンパクトKähler多様体 $M$ の整数二次類 $t$ がちょうど位数5を持つとする。$r_{\mathbb C}(t)$ を求め、$c_1(L)=t$ となる正則線束の存在および $L^{\otimes 2}$ が正則自明かどうかを判定せよ。

<!-- solution-start -->
### 詳細解答

$5r_{\mathbb C}(t)=r_{\mathbb C}(5t)=0$ だから複素係数像は零である。零は $(1,1)$ 部分空間に含まれるので[Lefschetz (1,1)定理](#thm-hcp3-lefschetz-11)により $c_1(L)=t$ となる正則線束が存在する。[第一Chern類の準同型性](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)から

$$
c_1(L^{\otimes2})=2t\ne0.
$$

$t$ の位数は5であり、2は5の倍数でないから非零である。自明束の第一Chern類は零なので $L^{\otimes2}$ は正則自明でない。
<!-- solution-end -->

<a id="ex-hcp3-a4"></a>

#### HCP3-A4 射影平面の分母払い

- Level: A

射影平面の直線の類を $h$ とする。$\beta=7h/6$ を有理サイクルで実現せよ。$6\beta$ を与える線束も一つ挙げよ。

<!-- solution-start -->
### 詳細解答

整数類 $6\beta=7h$ を得る。直線を零因子とする超平面束 $\mathcal O(1)$ について、[因子のサイクル類と第一Chern類](#prop-hcp3-divisor-chern)から $c_1(\mathcal O(1)^{\mathrm{an}})=h$ である。これは整数係数の等式である。[第一Chern類の準同型性](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)により $L=\mathcal O(7)$ は $c_1(L)=7h$ を満たす。直線を $H$ とすれば

$$
\operatorname{cl}_{\mathbb Q}\left(\frac76[H]\right)=\frac76h.
$$

従って求めるサイクルは直線の $7/6$ 倍である。
<!-- solution-end -->

### Level B

<a id="ex-hcp3-b1"></a>

#### HCP3-B1 複素トーラスで障害を計算する

- Level: B

$M=(\mathbb C/(\mathbb Z+i\mathbb Z))^2$、$z_j=x_j+iy_j$ とする。整数類 $a=[dx_1\wedge dx_2]$ と $b=[dx_1\wedge dx_2+dy_1\wedge dy_2]$ の $(0,2)$ 成分を求め、それぞれ正則線束の第一Chern類になれるか判定せよ。座標の周期は1である。

<!-- solution-start -->
### 詳細解答

ここで $z_j$ は格子による商の局所複素座標、$x_j,y_j$ はその実部・虚部であり、微分 $dx_j,dy_j$ は格子平行移動に不変なので商上の大域1形式となる。各座標円周で対応する形式の周期は1、他の座標円周で0である。従って各 $dx_j,dy_j$ は対応する円周の整数一次類の実像であり、その外積は整数cup積の実像である。問題の角括弧はこの整数類を、計算ではその複素係数像のde Rham代表を表す。平坦計量では定数係数形式は閉かつ余閉である。

[調和形式の型保存](../../../幾何系/HOD/HOD1-05/index.md#thm-hod1-05-harmonic-types)と[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)により、形式の型分解がそのままHodge型分解を与える。次の座標微分の関係を足し引きする。

$$
dz_j=dx_j+i\,dy_j,\qquad d\bar z_j=dx_j-i\,dy_j.
$$

すると

$$
dx_j=\frac{dz_j+d\bar z_j}{2},
\qquad dy_j=\frac{dz_j-d\bar z_j}{2i}.
$$

二つの座標変換は互いに逆である。外積の双線形性を使うと

$$
dx_1\wedge dx_2=\tfrac14(dz_1+d\bar z_1)\wedge(dz_2+d\bar z_2),
$$

$$
dy_1\wedge dy_2=-\tfrac14(dz_1-d\bar z_1)\wedge(dz_2-d\bar z_2).
$$

[形式の型分解](../../../幾何系/CM/CM2-01/index.md#thm-cm2-01-type-decomposition)で、$d\bar z$ が二つ現れる項だけが $(0,2)$ 型である。従って

$$
(dx_1\wedge dx_2)^{0,2}=\frac14d\bar z_1\wedge d\bar z_2,
$$

$$
(dy_1\wedge dy_2)^{0,2}=-\frac14d\bar z_1\wedge d\bar z_2.
$$

第1式は非零調和形式なので非零類を与える。従って $a$ は $(0,2)$ 障害が非零である。$b$ では二つの項が打ち消し合う。実際に全展開すると

$$
dx_1\wedge dx_2+dy_1\wedge dy_2
=\frac12(dz_1\wedge d\bar z_2+d\bar z_1\wedge dz_2).
$$

これは $(1,1)$ 型である。[Lefschetz (1,1)定理](#thm-hcp3-lefschetz-11)によって $a$ は正則線束の第一Chern類になれず、$b$ はなれる。
<!-- solution-end -->

<a id="ex-hcp3-b2"></a>

#### HCP3-B2 存在障害とtorsionを同時に読む

- Level: B

コンパクトKähler多様体の整数二次群が $\mathbb Z u\oplus\mathbb Z v\oplus(\mathbb Z/4\mathbb Z)t$ と書け、障害写像が $\iota_2(u)=w\ne0$、$\iota_2(v)=2w$ を満たすと仮定する。これは群の計算を練習する仮定付き模型である。線束から来る整数類の部分群を求め、$H^1(M,\mathcal O_M)=0$ の場合と仮定しない場合で逆像の一意性を比較せよ。

<!-- solution-start -->
### 詳細解答

$4t=0$ から $4\iota_2(t)=0$。終域は複素ベクトル空間なので $\iota_2(t)=0$ である。任意の整数類について

$$
\iota_2(au+bv+ct)=(a+2b)w.
$$

$w\ne0$ より障害が零である条件は $a=-2b$。従って[第一Chern類の存在障害と逆像](../HCP2/index.md#prop-hcp2-obstruction-fibers)により像は

$$
\mathbb Z(v-2u)\oplus(\mathbb Z/4\mathbb Z)t.
$$

$H^1(M,\mathcal O_M)=0$ なら同命題の左端の商群は零であり、像の各元に線束の同型類がちょうど一つ対応する。これを仮定しない場合には、一つの逆像と $H^1(M,\mathcal O_M)/\operatorname{im}\iota_1$ の元とのテンソル積で全逆像が得られるので、一意とは断定できない。
<!-- solution-end -->

<a id="ex-hcp3-b3"></a>

#### HCP3-B3 有理切断の零と極

- Level: B

滑らかな連結複素射影多様体の代数的線束 $L$ に非零有理切断があり、因子の二成分 $D_1,D_2$ で位数がそれぞれ $3,-2$、他の成分で零とする。正向きの法円板境界で、切断の係数を絶対値で割った円周ループの巻き数を計算し、$L$ と $L^\vee$ の第一Chern類をサイクル類で表せ。

<!-- solution-start -->
### 詳細解答

各成分の一般の滑らかな点で法座標を $z$ とすれば、係数は $z^3u_1$ または $z^{-2}u_2$ となる。接方向の座標は固定し、プライムは法座標についての複素微分とする。

各 $u_j$ は法円板上で非零正則だから正則対数があり、$u_j'/u_j=(\log u_j)'$ の積分は零である。[因子のサイクル類と第一Chern類](#prop-hcp3-divisor-chern)の証明と同様、境界の係数の対数微分はそれぞれ

$$
\frac3z+\frac{u_1'}{u_1},\qquad
-\frac2z+\frac{u_2'}{u_2}
$$

である。$z=\rho e^{it}$ と置くと $dz=iz\,dt$ なので、正向きの法円周の積分は

$$
\frac1{2\pi i}\oint\frac3z\,dz=3,\qquad
\frac1{2\pi i}\oint\frac{-2}z\,dz=-2.
$$

[因子のサイクル類と第一Chern類](#prop-hcp3-divisor-chern)を適用して

$$
c_1(L^{\mathrm{an}})=3\operatorname{cl}(D_1)-2\operatorname{cl}(D_2).
$$

双対束では逆切断が局所係数 $1/f_i$ を持ち、零と極が入れ替わる。位数は $-3,2$ となるので

$$
c_1((L^\vee)^{\mathrm{an}})
=-3\operatorname{cl}(D_1)+2\operatorname{cl}(D_2).
$$

[第一Chern類の準同型性](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)による $c_1(L^\vee)=-c_1(L)$ と一致する。
<!-- solution-end -->

### Level C

<a id="ex-hcp3-c1"></a>

#### HCP3-C1 分母払い・代数化・仮定の役割

- Level: C

滑らかな連結複素射影多様体 $X$ において、整数類 $u,v$ とtorsion類 $t$ があり、有理類 $\beta=(2/3)r_{\mathbb Q}(u)-(5/4)r_{\mathbb Q}(v)$ が $(1,1)$ 型であるとする。$u,v$ が個別に $(1,1)$ 型とは仮定しない。

1. $\beta$ を整数倍した類の整数係数での持ち上げを、$t$ も使って一つ与えよ。
2. この持ち上げを解析化の第一Chern類とする代数的線束と、$\beta$ を実現する有理サイクルの存在を示せ。
3. 射影性をコンパクトKähler性に弱めた場合、どこまで同じ証明ができるか述べよ。

<!-- solution-start -->
### 詳細解答

1. $M=X^{\mathrm{an}}$ と置く。係数包含の誘導写像 $r_{\mathbb Q}$ は第5節と同じである。分母3と4の公倍数12を取り、$\alpha=8u-15v+t$ とする。torsionは有理係数に移すと零になる。従って

$$
r_{\mathbb Q}(\alpha)=8r_{\mathbb Q}(u)-15r_{\mathbb Q}(v)=12\beta.
$$

2. 係数包含をさらに複素係数へ合成すると

$$
r_{\mathbb C}(\alpha)=12\beta_{\mathbb C}\in H^{1,1}(M).
$$

この条件は仮定から従う。$u,v$ のそれぞれの型については何も仮定していない。

射影性・滑らかさから $M=X^{\mathrm{an}}$ はコンパクトKählerである（次元0ならすべての二次類は零、正次元なら[射影埋め込みからのKähler形式](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)を用いる）。[Lefschetz (1,1)定理](#thm-hcp3-lefschetz-11)で $c_1(K)=\alpha$ となる正則線束 $K$ が存在する。

[GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)で代数的線束 $L$ に戻し、[因子のサイクル類と第一Chern類](#prop-hcp3-divisor-chern)で整数サイクル $D$ を取ると

$$
\operatorname{cl}_{\mathbb Q}(D)
=r_{\mathbb Q}(c_1(K))=12\beta.
$$

よって $D/12$ のサイクル類が $\beta$ である。torsionの選択は整数持ち上げを変えうるが、有理係数の結論には影響しない。

3. コンパクトKählerであればHodge分解、障害写像の同定、共役性および指数列の完全性を使える。従って正則線束 $K$ の存在まで成立する。しかし射影性がないとGAGAの仮定を満たさず、代数的線束 $L$ と代数的因子 $D$ の構成をこの方法では保証できない。これは解析的定理の失敗ではなく、代数化のための仮定の欠落である。
<!-- solution-end -->

## 7. 次講への接続

余次元1については、整数類の複素化の型、正則線束の存在、射影GAGA、因子のサイクル類という四段階で有理Hodge予想を証明できた。次講は、二次類から高次類へ移す[Hard Lefschetz定理](../../../幾何系/HOD/HOD1-11/index.md#thm-hod1-11-hard-lefschetz)を用いて、複素次元3以下のすべての余次元を扱う。二次から四次への移動が同型になる次数と、そうならない中間次数を区別する。
