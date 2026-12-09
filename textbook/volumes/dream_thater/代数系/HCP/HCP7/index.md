# HCP7 中間Jacobian・Abel–Jacobi写像と積分の周期

<!-- definition-example-audit: strict -->

## 1. サイクル類が零になった後に何を測るか

[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)は代数的サイクルの位相的な情報を抽出する。[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)ではこの類の型を判定した。

しかし、連結な曲線上の二点 $P,Q$ は、同じ零次ホモロジー類を持つ。差 $P-Q$ のサイクル類は零であるにもかかわらず、二点の位置は異なる。

そこで $Q$ から $P$ へ向かう経路に沿って正則一次形式を積分する。経路が違えば積分値も変わるが、その差は閉曲線に沿う積分、つまり周期である。周期を商で取り除けば二点の差に固有の値が残る。

この考えを高次元で実現する。以下、$X$ は滑らかな連結複素射影多様体、複素次元を $n$ とする。余次元 $p$ と整数 $d,k$ を

$$
1\le p\le n,\qquad d=n-p,\qquad k=2d+1
$$

と固定する。[整数係数の代数的サイクル](../../CYC/CYC1/index.md#def-cyc1-cycle) $Z$ は複素次元 $d$ の既約閉部分多様体の有限整数線形結合であり、各成分の実次元は $2d$ である。

以下、整数 $d=n-p$ と区別して、微分形式に作用する[外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)を $\mathrm d$ と書く。

$H_j(X;R)$ と $H^j(X;R)$ は係数 $R$ の特異ホモロジーとコホモロジーである。

[射影埋め込みからのKähler形式](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)により $X$ はコンパクトKähler多様体として扱える。

[CYC11のホモロジー的同値](../../CYC/CYC11/index.md#def-cyc11-homological-equivalence)に従い、本講では零性を整数係数で要求する。すなわち、[複素サイクルの基本類](../../CYC/CYC10/index.md#def-cyc10-fundamental-class)が $H_{2d}(X;\mathbb Z)$ で零となるものを扱う。[整数係数のPoincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)により、これは余次元側のサイクル類が $H^{2p}(X;\mathbb Z)$ で零となる条件と同値である。有理係数だけで零となるねじれ類では、元のサイクルを境界とする整数鎖の存在は保証されない。

## 2. 奇数次数のHodge分解から周期の商へ

まず積分の値域を準備する。[有理コホモロジーの複素化](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-rational-complexification)で使ったde Rham比較を通して特異コホモロジー類を閉微分形式で表す。$V=H^k(X;\mathbb C)$ とし、$V_{\mathbb R}=H^k(X;\mathbb R)$ をその実部分空間とする。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)と[Hodgeフィルトレーション](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration)により

$$
W=F^{d+1}V=\bigoplus_{a\ge d+1}H^{a,k-a}
$$

と置く。

ここで $H^{a,b}$ は型 $(a,b)$ の調和代表を持つコホモロジー類の空間であり、第一添字 $a$ は正則方向、第二添字 $b$ は反正則方向の次数を表す。

$F^r$ は第一添字が $r$ 以上の成分を集めた部分空間、$b_k(X)=\dim_{\mathbb C}V$ は第 $k$ Betti数である。

$\overline W$ は $W$ の各元の複素共役からなる部分空間である。

$W^*=\operatorname{Hom}_{\mathbb C}(W,\mathbb C)$ は複素線形汎関数の空間である。

[特異ホモロジー群](../../../幾何系/ATOP/ATOP16/index.md#def-atop16-singular-homology)の閉じた整数 $k$ 鎖の類 $c$ を一つ取る。境界作用素を $\partial$ と書く。閉形式で代表されたコホモロジー類 $u\in W$ に対する積分を

$$
L_c(u)=\int_c u
$$

と書く。ここで $\int_c u$ は、ホモロジー類 $c$ の積分可能な代表鎖上で、$u$ の閉微分形式の代表を積分する略記である。閉じた鎖なので、代表形式を完全形式だけ変えても[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)により値は変わらない。鎖を境界 $\partial B$ だけ変えた場合も、閉代表 $\alpha$ に対して

$$
\int_{\partial B}\alpha=\int_B\mathrm d\alpha=0
$$

となる。したがって $L_c$ は $W^*$ の元である。整数ホモロジーの像 $\Lambda=\{L_c:c\in H_k(X;\mathbb Z)\}$ が周期全体を表す。

実ベクトル空間の実基底の整数係数線形結合全体を全格子という。複素ベクトル空間を実空間とみなして全格子で割った加法群は複素トーラスとなる。整数ホモロジーの周期像が実際に全格子になることを次の命題で確認する。

<a id="prop-hcp7-period-lattice"></a>

<!-- formal-statement-start -->
> **命題（奇数次数の周期格子）**
>
> 滑らかな連結複素射影多様体 $X$、$1\le p\le n=\dim_{\mathbb C}X$、$d=n-p$、$k=2d+1$ とする。$W=F^{d+1}H^k(X;\mathbb C)$ とすると

$$
H^k(X;\mathbb C)=W\oplus\overline W.
$$

> 積分による評価 $c\mapsto L_c$ は実係数ホモロジーから $W^*$ への実線形同型を与える。その整数係数像 $\Lambda$ は全格子であり、階数は $2\dim_{\mathbb C}W=b_k(X)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

奇数次数では共役が上半分の型と下半分の型を入れ替える。実ホモロジー類が上半分への積分を零にするなら、共役への積分も零となる。これが実線形同型の理由である。

<!-- proof-start -->
### 証明

$k=2d+1$ は奇数である。型の次数の和が $a+b=k$ ならば、次の条件のちょうど一方が成り立つ。

$$
a\ge d+1,\qquad b\ge d+1.
$$

[Hodge分解の共役対称性](../../../幾何系/HOD/HOD1-07/index.md#thm-hod1-07-hodge-conjugation)により共役は $H^{a,b}$ を $H^{b,a}$ へ写す。

従って[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)の各成分は $W$ または $\overline W$ のちょうど一方に属する。

$g=\dim_{\mathbb C}W$ と置くと共役は反線形同型だから、$\dim_{\mathbb C}\overline W=g$。従って $b_k=2g$ である。

実係数ホモロジー類 $c$ について $L_c|_W=0$ と仮定する。実鎖上の積分では複素共役が積分と交換するので、$u\in W$ に対し

$$
\int_c\overline u=\overline{\int_cu}=0.
$$

直和分解から全ての複素 $k$ 次コホモロジー類への評価が零となる。[体係数の評価同型](../../../幾何系/ATOP/ATOP28/index.md#thm-atop28-field-duality)を実係数に適用すると、実コホモロジー類との評価対は非退化なので $c=0$ である。

よって実線形写像は単射である。始域と終域の実次元はともに $b_k=2g$ なので全射でもある。

コンパクト滑らかな多様体は有限CW複体のホモトピー型を持つので、整数ホモロジーは有限生成Abel群である。有限位数部分を除いた自由部分の整数基底 $c_1,\ldots,c_{2g}$ は、係数を実数へ拡張すると実係数ホモロジーの基底になる。先の実線形同型でその像 $L_{c_j}$ も実基底になるから

$$
\Lambda=\sum_{j=1}^{2g}\mathbb Z L_{c_j}.
$$

これが全格子である。ねじれ類は複素数への加法的評価で零となるため、格子を増やさない。
<!-- proof-end -->

格子が離散であることは、実基底による座標で $\mathbb Z^{2g}$ の点が互いに離れていることから分かる。また全ての実座標を整数だけずらして区間 $[0,1]$ に入れられるので、基本平行多面体の像が商全体を覆う。従ってこの商はコンパクトであり、格子の平行移動は正則だから複素トーラスとなる。この周期商を以下のように定義する。

<a id="def-hcp7-intermediate-jacobian"></a>

<!-- formal-statement-start -->
> **定義（中間Jacobian）**
>
> 滑らかな連結複素射影多様体 $X$、$1\le p\le n=\dim_{\mathbb C}X$、$d=n-p$ とする。$W=F^{d+1}H^{2d+1}(X;\mathbb C)$ とし、$\Lambda$ を整数ホモロジー類の積分による $W^*$ への像とする。余次元 $p$ の中間Jacobianを

$$
J^p(X)=W^*/\Lambda
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-hcp7-intermediate-jacobian -->
**定義の確認**

楕円曲線の例を考える。$\operatorname{Im}\tau>0$ とし、

$$
E=\mathbb C/(\mathbb Z+\tau\mathbb Z)
$$

を取る。この一次元複素トーラスが射影的であることは楕円曲線の一様化の古典的事実として使う。

[楕円曲線の周期計算](../../../幾何系/HOD/HOD1-09/index.md#prop-hod1-09-elliptic-periods)によれば $H^{1,0}(E)=\mathbb C\,dz$ である。整数一次ホモロジーは原点から $1$ および $\tau$ への線分の像で生成される。

$n=p=1$ を代入すると、

$$
d=0,\qquad W=F^1H^1(E;\mathbb C)=\mathbb C\,dz
$$

となる。

汎関数 $L$ は $L(dz)$ で一意に決まる。実際、任意の $u\in W$ は $u=\lambda\,dz$ と書け、$L(u)=\lambda L(dz)$ だから $W^*\simeq\mathbb C$ である。

$dz=\mathrm d z$ は複素平面の座標 $z$ の外微分であり、格子平行移動で不変なので商上の一次形式を定める。

二つの生成閉曲線の持ち上げ $z(t)=t$ と $z(t)=\tau t$（$0\le t\le1$）に対し、引き戻しは $z'(t)\,dt$ となる。従って積分は

$$
\int_0^1dt=1,\qquad \int_0^1\tau\,dt=\tau
$$

である。

全格子の条件は、二つの周期が複素一次元空間を実二次元空間とみたときの実基底となることである。$\mathbb C$ の実基底 $(1,i)$ に関して $1=1\cdot1+0\cdot i$、$\tau=(\operatorname{Re}\tau)1+(\operatorname{Im}\tau)i$ と展開する。実数 $x,y$ に対し

$$
x+y\tau=(x+y\operatorname{Re}\tau)+i\,y\operatorname{Im}\tau.
$$

従って周期の実線形結合を実部・虚部へ写す行列は

$$
\begin{pmatrix}1&\operatorname{Re}\tau\\0&\operatorname{Im}\tau\end{pmatrix}.
$$

虚部が零なら $y\operatorname{Im}\tau=0$ から $y=0$、実部が零なら $x=0$ となる。これは行列式が $\operatorname{Im}\tau>0$ であることによる可逆性と同じ判定である。二つの周期は実独立であり、実二次元全体を張る。整数閉曲線が二つの生成元の整数線形結合であることから、周期像はこの実基底の整数線形結合全体に等しい。従ってこの例では定義の周期格子が全格子になっており、

$$
J^1(E)=\mathbb C/(\mathbb Z+\tau\mathbb Z)=E
$$

を得る。
<!-- definition-example-end -->

一般の中間Jacobianが射影的であるとは限らない。ここで証明したのは複素トーラスであることで、代数多様体になるには追加条件が必要である。

## 3. コホモロジー側の表示

文献には同じ対象を余次元側の奇数コホモロジーで定義する形もある。二つの規約の添字を対応させよう。$k+2p-1=2n$ であるから、積分によるPoincaré双対性が両者を結ぶ。

<a id="prop-hcp7-cohomological-jacobian"></a>

<!-- formal-statement-start -->
> **命題（中間Jacobianのコホモロジー表示）**
>
> 滑らかな連結複素射影 $n$ 次元多様体 $X$ と $1\le p\le n$ に対し、次の複素トーラスの同型がある。

$$
J^p(X)\simeq
\frac{H^{2p-1}(X;\mathbb C)}
{F^pH^{2p-1}(X;\mathbb C)+
\operatorname{im}H^{2p-1}(X;\mathbb Z)}.
$$

> 整数群の像は複素コホモロジーへの係数拡張で取る。
<!-- formal-statement-end -->

### 証明の見取り図

$F^p$ の元を上半分の型の形式と積にすると正則次数が $n$ を超える。零になる方向を除くと周期汎関数と一致する。

<!-- proof-start -->
### 証明

$V'=H^{2p-1}(X;\mathbb C)$ とする。

$\smile$ はコホモロジーのcup積であり、de Rham表示では微分形式の外積に対応する。$\int_X$ は複素向きの基本類 $[X]$ による評価である。

[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)の整数係数の写像を $D(v)=v\frown[X]$ と書く。

[cup積とcap積の評価関係](../../../幾何系/ATOP/ATOP35/index.md#thm-atop35-cup-evaluation)では $D(v)$ 上の $u$ の評価は $(v\smile u)([X])$ である。

両者は奇数次数なので、[cup積の次数付き可換性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)により 次の符号が生じる。

$$
v\smile u=-u\smile v.
$$

従って本講の積の順序では $\operatorname{PD}(c)=-D^{-1}(c)$ と置けば

$$
\int_Xu\smile\operatorname{PD}(c)
=\int_XD^{-1}(c)\smile u=\int_c u
$$

となる。この式は整数類を複素係数に写したものにも成り立つ。この符号は整数群の像を変えない。写像 $T:V'\to W^*$ を

$$
T(v)(u)=\int_X u\smile v
$$

で定める。$u$ の型 $(a,b)$ では $a\ge d+1$、$v\in F^pV'$ の型 $(s,t)$ では $s\ge p$ である。

$$
a+s\ge d+1+p=n+1.
$$

従って全ての型別積は正則次数が $n$ を超え、積分は零である。よって $F^pV'\subset\ker T$。

一方、有限CW複体の整数鎖・コチェイン複体を $\mathbb C$ へ係数拡張すると、ホモロジーとコホモロジーも係数拡張される（$\mathbb C$ は $\mathbb Z$ 上平坦であり、完全列を保存する）。cap積の式も係数拡張と両立するので、先ほどの整数係数の双対同型は複素係数でも同型を与える。

これと[体係数の評価同型](../../../幾何系/ATOP/ATOP28/index.md#thm-atop28-field-duality)を組み合わせれば、$v$ を $\operatorname{PD}^{-1}(v)$ に送り、そのホモロジー類で $u$ を評価する写像は $V'$ から $(H^k(X;\mathbb C))^*$ への同型となる。

任意の $W$ 上の汎関数は補空間 $\overline W$ 上で零と置けば $H^k$ 全体に延長できるので $T$ は全射である。

$V'$ の次元は $b_k=2g$ であり、従って $\dim\ker T=g$。

奇数次数 $2p-1$ の[Hodge分解の共役対称性](../../../幾何系/HOD/HOD1-07/index.md#thm-hod1-07-hodge-conjugation)でも共役は第一添字 $s\ge p$ の上半分と $s\le p-1$ の下半分を交換する。従って $\dim F^pV'=g$ であり、先ほどの包含と次元一致から $\ker T=F^pV'$ が従う。

整数係数のPoincaré双対性は $H_k(X;\mathbb Z)$ と $H^{2p-1}(X;\mathbb Z)$ を結ぶ。定めた符号規約のもとで $T(\operatorname{PD}(c))(u)=L_c(u)$ なので、整数群の像はちょうど $\Lambda$ へ写る。

$T$ の核が $F^pV'$ であり、整数像が $\Lambda$ に全射で写る。

従って $v$ が $\Lambda$ へ写ることは、ある整数類 $v_{\mathbb Z}$ に対して次の同値な条件が成り立つことである。

$$
T(v-v_{\mathbb Z})=0
\quad\Longleftrightarrow\quad
v-v_{\mathbb Z}\in F^pV'.
$$

よって $T$ が誘導する周期商の写像は全単射である。複素線形な $T$ に由来するので複素トーラスの同型となる。
<!-- proof-end -->

例えば $n=3,p=2$ なら $d=1$ で $k=3$。コホモロジー側も三次であり、$F^2=H^{3,0}\oplus H^{2,1}$ である。これに対し $n=4,p=3$ なら鎖の積分は三次、コホモロジー側は五次になる。添字 $p$ と $d$ を混ぜないことが重要である。

## 4. 境界鎖から積分を作る

ここからサイクル $Z$ の情報を周期商へ送る。積分に関わる二つの技術的入力を明記する。

- 複素射影多様体には、指定した有限個の代数的部分集合をそれぞれ部分複体として含む三角形分割を取れる。複素向きの正則部分を積分する基本鎖を取り、特異部分は低次元なので最上次の積分に寄与しない。鎖は区分的滑らかな積分可能な代表で扱い、共通細分で同じ積分を与える。これは代数的集合の三角形分割と基本鎖についての標準的入力とする（Voisin, *Hodge Theory and Complex Algebraic Geometry I*, Cambridge, 2002, §12.1.2 の鎖積分の構成）。一般の連続特異単体上に微分形式をそのまま積分するわけではない。
- 滑らかな特異鎖によるホモロジーは通常の特異ホモロジーと一致する。ここでは適合基本鎖を境界に持つ積分可能な整数鎖を選べること、およびその鎖上の[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)をこの鎖モデルの標準的性質として使う。

[CYC10の複素サイクルの基本類](../../CYC/CYC10/index.md#def-cyc10-fundamental-class)に対応する整数基本鎖を $z$ と書く。$[z]=0$ なら、[特異ホモロジー群](../../../幾何系/ATOP/ATOP16/index.md#def-atop16-singular-homology)は閉じた鎖を境界鎖で割った群なので

$$
\partial\Gamma=z
$$

を満たす整数 $(2d+1)$ 鎖 $\Gamma$ が存在する。閉じた鎖ではないので、任意の閉形式の代表で積分することはできない。実際、$\mathrm d\beta$ を足せば

$$
\int_\Gamma \mathrm d\beta=\int_z\beta
$$

となる。右辺が消える仕組みを作るため、$F^{d+1}$ に属する型だけを持つ代表を使う。

$F^r A^\ell(X)$ は滑らかな複素 $\ell$ 形式のうち第一型次数が $r$ 以上の成分だけからなる部分空間とする。

微分形式に作用する型別外微分 $\partial,\bar\partial$ はそれぞれ第一・第二型次数を一つ増やす。鎖に作用する境界記号 $\partial\Gamma$ とは別の作用素である。外微分は $\mathrm d=\partial+\bar\partial$ なので、この部分空間を保存する。$\mathrm d$ 完全とは滑らかな形式の外微分として書けることをいう。原始形式とは、その外微分が指定された形式になる一つ低い次数の形式である。

$W$ の各元は[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)の型別調和代表を足して閉じた $F^{d+1}A^k(X)$ の形式で代表できる。

<a id="lem-hcp7-filtered-primitive"></a>

<!-- formal-statement-start -->
> **補題（フィルトレーションを保つ原始形式）**
>
> コンパクトKähler多様体 $X$ 上で $\alpha\in F^r A^\ell(X)$ が $\mathrm d$ 完全とする。整数 $1\le r\le\ell$ に対し

$$
\alpha=\mathrm d\beta,\qquad \beta\in F^r A^{\ell-1}(X)
$$

> を満たす滑らかな形式 $\beta$ が存在する。
<!-- formal-statement-end -->

### 証明の見取り図

第一型次数が一番小さい成分から消去する。完全形式は全ての調和形式と直交するため、最低成分はDolbeaultの意味でも完全となる。消去後の形式も完全なので繰り返せる。

<!-- proof-start -->
### 証明

第一型次数が $j\ge r$ 未満の成分を持たない $\mathrm d$ 完全形式 $\eta$ を考える。最初は $\eta=\alpha,j=r$ と取る。$\mathrm d\eta=0$ の型 $(j,\ell-j+1)$ 成分は $\bar\partial\eta^{j,\ell-j}=0$ である。$\partial$ から同じ型を作るには第一次数 $j-1$ の成分が必要だが、それは零である。

$\langle\cdot,\cdot\rangle$ をKähler計量による形式の $L^2$ 内積、$\mathrm d^*$ を外微分の形式的随伴とする。調和形式 $h$ は $\mathrm d^*h=0$ を満たす。$\eta=\mathrm d\xi$ と書けるので任意の調和 $\ell$ 形式 $h$ に対し

$$
\langle\eta,h\rangle=\langle\xi,\mathrm d^*h\rangle=0.
$$

[型別成分の直交性](../../../幾何系/HOD/HOD1-01/index.md#prop-hod1-01-type-orthogonality)と[Kähler上の三Laplacian一致](../../../幾何系/HOD/HOD1-05/index.md#thm-hod1-05-laplacian-equality)により、同じ型のDolbeault調和形式 $h$ は $\mathrm d$ 調和でもあり、$\langle\eta^{j,\ell-j},h\rangle=\langle\eta,h\rangle=0$ となる。従って、$\eta^{j,\ell-j}$ は同じ型の全てのDolbeault調和形式と直交する。[Dolbeaultコホモロジーの調和代表](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-dolbeault-harmonic)により、そのDolbeault類は零である。

$\ell-j\ge1$ なら、ある型 $(j,\ell-j-1)$ の形式 $\beta_j$ が存在して

$$
\eta^{j,\ell-j}=\bar\partial\beta_j
$$

となる。$\mathrm d\beta_j=\partial\beta_j+\bar\partial\beta_j$ の二つの型はそれぞれ $(j+1,\ell-j-1)$ と $(j,\ell-j)$ である。従って $\eta-\mathrm d\beta_j$ の第一次数 $j$ 成分は $\eta^{j,\ell-j}-\bar\partial\beta_j=0$ であり、それより小さい成分もない。

しかも $\eta-\mathrm d\beta_j=\mathrm d(\xi-\beta_j)$ は依然として完全である。

$\ell-j=0$ なら負の第二次数の形式はないため、Dolbeault類が零であること自体が $\eta^{j,0}=0$ を意味する。このとき $\beta_j=0$ とする。

この操作を $j=r,\ldots,\ell$ について行う。最後には全型が零となるので、各段階の等式を足すと

$$
\alpha=\mathrm d\left(\sum_{j=r}^{\ell}\beta_j\right).
$$

各 $\beta_j$ の第一次数は $j\ge r$ なので、和を $\beta$ とすれば条件を満たす。
<!-- proof-end -->

この補題を $\ell=2d+1,r=d+1$ に適用すると、原始形式の次数は $2d$ で第一型次数は $d+1$ 以上となる。

複素 $d$ 次元の正則部分へ引き戻せばこの形式は零である。この次元の不等式こそ、境界鎖に沿う積分をコホモロジー類だけに依存させる仕組みである。

## 5. Abel–Jacobi写像を構成する

固定した $Z$ と $\Gamma$ に対して、$u\in W$ の閉じたフィルトレーション内の代表 $\alpha$ を用い、$\int_\Gamma\alpha$ を計算する。次の定理が、代表の違いは消え、鎖の違いだけが周期になることを保証する。

<a id="thm-hcp7-chain-independence"></a>

<!-- formal-statement-start -->
> **定理（境界鎖積分と周期による不定性）**
>
> 滑らかな連結複素射影多様体 $X$ 上の整数係数余次元 $p$ サイクル $Z$ が整数ホモロジーで零とする。$d=\dim_{\mathbb C}X-p$、$W=F^{d+1}H^{2d+1}(X;\mathbb C)$、$z$ を $Z$ の適合基本鎖とし、$\partial\Gamma=z$ とする。
>
> $u\in W$ の閉代表 $\alpha\in F^{d+1}A^{2d+1}(X)$ を使う積分 $I_\Gamma(u)=\int_\Gamma\alpha$ は代表の選択に依存しない複素線形汎関数である。別の整数境界鎖 $\Gamma'$ に対し

$$
I_{\Gamma'}-I_\Gamma=L_{[\Gamma'-\Gamma]}\in\Lambda.
$$

> したがって $I_\Gamma+\Lambda$ はサイクル $Z$ のみに依存し、サイクルの加法と両立する。
<!-- formal-statement-end -->

### 証明の見取り図

形式の変更には[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)と型の次数、鎖の変更には閉じた鎖の周期を使う。この二つを区別する。

<!-- proof-start -->
### 証明

同じ $u$ を表す二つの閉じたフィルトレーション内の形式 $\alpha,\alpha'$ を取る。差は $\mathrm d$ 完全で、やはり第一型次数が $d+1$ 以上である。

[フィルトレーションを保つ原始形式](#lem-hcp7-filtered-primitive)から

$$
\alpha'-\alpha=\mathrm d\beta,\qquad
\beta\in F^{d+1}A^{2d}(X).
$$

$Z=\sum_i m_i Z_i$ と書く。各成分の正則部分は複素 $d$ 次元であり、$\beta$ のどの型も第一次数が $d$ を超えるため、その引き戻しは零である。基本鎖の積分は正則部分の積分の整数線形結合だから

$$
\int_z\beta=\sum_i m_i\int_{(Z_i)_{\rm reg}}\beta=0.
$$

[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)と $\partial\Gamma=z$ から

$$
\int_\Gamma\alpha'-\int_\Gamma\alpha
=\int_\Gamma \mathrm d\beta=\int_z\beta=0.
$$

これで代表への非依存性が示された。代表を足したものは和の代表であり、複素定数倍も型の条件と閉性を保存するので、積分の線形性から $I_\Gamma\in W^*$ となる。

次に $\partial\Gamma'=\partial\Gamma=z$ とする。$\partial(\Gamma'-\Gamma)=z-z=0$ なので差は整数係数の閉じた鎖である。従って

$$
I_{\Gamma'}(u)-I_\Gamma(u)
=\int_{\Gamma'-\Gamma}\alpha=L_{[\Gamma'-\Gamma]}(u).
$$

右辺は定義から周期格子の元である。基本鎖の三角形分割を変えた場合も、共通細分を取り、細分による鎖ホモトピーをサイクルの台の中で選べる。台の実次元は $2d$ 以下なので、その比較 $(2d+1)$ 鎖上の積分は零である。従って基本鎖の選択を変更しても同じ周期商の元を得る。

最後に二つのサイクルの基本鎖を $z_1,z_2$、それらの境界鎖を $\Gamma_1,\Gamma_2$ とする。共通の適合分割を取ると、$z_1+z_2$ は和の基本鎖である。

$$
\partial(\Gamma_1+\Gamma_2)=z_1+z_2,\qquad
I_{\Gamma_1+\Gamma_2}=I_{\Gamma_1}+I_{\Gamma_2}.
$$

周期格子で割ってもこの等式は保たれるので加法性が従う。このように境界鎖の積分を周期商へ送る準同型が得られる。
<!-- proof-end -->

<a id="def-hcp7-abel-jacobi"></a>

<!-- formal-statement-start -->
> **定義（Abel–Jacobi写像）**
>
> 滑らかな連結複素射影多様体 $X$ の整数ホモロジーで零となる余次元 $p$ の整数サイクル群を $Z^p_{\rm hom}(X)$ とする。$d=\dim_{\mathbb C}X-p$ とし、各 $Z$ の基本鎖 $z$ を境界とする整数鎖 $\Gamma$ を取る。Abel–Jacobi写像を

$$
\operatorname{AJ}:Z^p_{\rm hom}(X)\longrightarrow J^p(X),
\qquad
Z\longmapsto I_\Gamma+\Lambda
$$

> と定める。$I_\Gamma$ は $F^{d+1}H^{2d+1}(X;\mathbb C)$ の閉じたフィルトレーション内の代表を $\Gamma$ 上で積分する汎関数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-hcp7-abel-jacobi -->
**定義の確認**

第2節の楕円曲線で $\tau=i$ とする。$Q=[0]$ と $P=[(1+i)/3]$ を取る。

連結な曲線では点の基本類は全て同じなので $P-Q\in Z^1_{\rm hom}(E)$。

複素平面の線分 $z(t)=t(1+i)/3$（$0\le t\le1$）を商へ写した鎖を $\Gamma$ とする。向きは $Q$ から $P$ であり、その境界は $P-Q$ になる。$dz$ は複素座標 $z$ の外微分 $\mathrm d z$ を表す。経路へ引き戻せば連鎖律から $dz=z'(t)\,dt$ となり、ここでは $z'(t)=(1+i)/3$ である。

$$
\int_\Gamma dz=\int_0^1\frac{1+i}{3}\,dt
=\frac{1+i}{3}.
$$

別の持ち上げで終点を $(1+i)/3+1-i$ とすれば積分差は $1-i$ である。これは周期格子 $\mathbb Z+i\mathbb Z$ に属するので両者の商は一致する。従って

$$
\operatorname{AJ}(P-Q)=\left[\frac{1+i}{3}\right]\ne0.
$$

非零性は実部 $1/3$ が整数でないことから従う。元のサイクル類は零でも、この不変量は位置の差を検出している。
<!-- definition-example-end -->

## 6. 有理同値で割ることとその限界

[基本類の有理同値への降下](../../CYC/CYC10/index.md#thm-cyc10-rational-descent)により、有理同値で零のサイクルは整数ホモロジーでも零である。Abel–Jacobi写像については次の古典的定理を外部入力として使う。一般の特異なサイクル族の積分とその特殊化を扱う証明は本講の範囲外である。

Voisin, *Hodge Theory and Complex Algebraic Geometry II*, Cambridge, 2003, Lemma 9.19（[著者による文献案内と降下の記述](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/jdgvoisin.pdf)、p.326）によると、滑らかな複素射影多様体上で上記のAbel–Jacobi写像は有理同値で零のサイクルを零へ写す。従って商群の普遍性により一意な準同型

$$
\operatorname{AJ}:CH^p(X)_{\rm hom}\longrightarrow J^p(X)
$$

が得られる。ここで $CH^p(X)_{\rm hom}$ は[整数係数Chow群](../../CYC/CYC1/index.md#def-cyc1-rational-equivalence)の[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)の核である。本講で証明した境界鎖積分の構成と、この有理同値への降下の引用を区別する。

曲線の点差の非零例は、代数同値ならAbel–Jacobi値が零になるという推論が誤りであることも示す。実際、連結な曲線上では点は対角の族で代数同値になる（[代数的同値](../../CYC/CYC11/index.md#def-cyc11-algebraic-equivalence)）。しかし第5節の点差には非零のAbel–Jacobi値がある。次講ではこれらの同値関係と写像の核をさらに分けて扱う。

## 7. 演習

### Level A

<a id="ex-hcp7-a1"></a>

#### HCP7-A1 鎖とコホモロジーの次数

- Level: A

複素五次元の滑らかな連結射影多様体で余次元3のサイクルを考える。サイクルの実次元、境界鎖の次数、積分に使うフィルトレーション、コホモロジー表示の次数とフィルトレーションを求めよ。

<!-- solution-start -->
### 詳細解答

$d=5-3=2$ なので実次元は $2d=4$、境界鎖の次数は $2d+1=5$ となる。[中間Jacobian](#def-hcp7-intermediate-jacobian)の積分側は $F^{d+1}H^{2d+1}=F^3H^5$ である。

[コホモロジー表示](#prop-hcp7-cohomological-jacobian)の次数は $2p-1=5$、フィルトレーションは $F^p=F^3$ である。両次数の和は $5+5=10=2n$ と双対性の次数条件を満たす。
<!-- solution-end -->

<a id="ex-hcp7-a2"></a>

#### HCP7-A2 三次Hodge分解の半分

- Level: A

ある滑らかな射影三次元多様体の三次Hodge数が $h^{3,0}=h^{0,3}=2$、$h^{2,1}=h^{1,2}=7$ とする。$J^2(X)$ の複素次元と周期格子の階数を求めよ。

<!-- solution-start -->
### 詳細解答

$d=3-2=1$ であるから $W=F^2H^3=H^{3,0}\oplus H^{2,1}$。複素次元は $2+7=9$。また全三次群の次元は $2+7+7+2=18$ である。

[奇数次数の周期格子](#prop-hcp7-period-lattice)より格子の階数は $2\dim_{\mathbb C}W=18$。商は離散格子によるため複素次元は変わらず9となる。
<!-- solution-end -->

<a id="ex-hcp7-a3"></a>

#### HCP7-A3 楕円曲線の点差

- Level: A

$E=\mathbb C/(\mathbb Z+2i\mathbb Z)$ とする。$Q=[i/2]$、$P=[1/4+i]$ を取る。直線経路でAbel–Jacobi値を求め、その元の位数も求めよ。

<!-- solution-start -->
### 詳細解答

$Q$ の持ち上げから $P$ の持ち上げへ向かう直線は $\gamma(t)=i/2+t(1/4+i/2)$（$0\le t\le1$）である。$dz$ の引き戻しは $\gamma'(t)\,dt=(1/4+i/2)\,dt$ であるから、その積分は

$$
\int_\gamma dz=\int_0^1\left(\frac14+\frac i2\right)\,dt=\frac14+\frac i2.
$$

従って [Abel–Jacobi写像](#def-hcp7-abel-jacobi)の値はこの複素数の周期格子による剰余類。

正整数 $m$ 倍が零になる条件は $m/4\in\mathbb Z$ かつ $m/2\in2\mathbb Z$ である。どちらも $4\mid m$ を意味するため、位数は4となる。
<!-- solution-end -->

<a id="ex-hcp7-a4"></a>

#### HCP7-A4 有理係数の零と整数係数の零

- Level: A

ある余次元 $p$ サイクル $Z$ の整数ホモロジー類が位数3であるとする。$Z$ と $3Z$ のどちらに本講の境界鎖による定義が直接適用できるか。理由も述べよ。

<!-- solution-start -->
### 詳細解答

$[Z]\ne0$ なので $\partial\Gamma=z$ を満たす整数鎖があれば、[特異ホモロジー群](../../../幾何系/ATOP/ATOP16/index.md#def-atop16-singular-homology)の商で境界は零になるため、 $[Z]=0$ となって矛盾する。

一方 $[3Z]=3[Z]=0$ なので $3z$ は整数境界である。従って [Abel–Jacobi写像](#def-hcp7-abel-jacobi)を直接適用できるのは $3Z$ である。

有理化すると $[Z]\otimes1=(3[Z])\otimes(1/3)=0$ となるが、それは $Z$ 自身の整数境界の存在を示さない。
<!-- solution-end -->

### Level B

<a id="ex-hcp7-b1"></a>

#### HCP7-B1 二つの経路を比較する

- Level: B

$E=\mathbb C/(\mathbb Z+\tau\mathbb Z)$、$\operatorname{Im}\tau>0$ とする。$P=[z_0]$、$Q=[0]$ について、終点の持ち上げを $z_0$ と $z_0+2-\tau$ に取った二つの直線経路の積分を計算せよ。また差が零でなくてもAbel–Jacobi値が一致する理由を説明せよ。

<!-- solution-start -->
### 詳細解答

二つの経路は商へ写せばいずれも境界 $P-Q$ を持つ。持ち上げはそれぞれ $z_1(t)=tz_0$ と $z_2(t)=t(z_0+2-\tau)$（$0\le t\le1$）であり、$dz$ の引き戻しは $z_1'(t)\,dt,z_2'(t)\,dt$ である。第一の積分は $\int_0^1 z_0\,dt=z_0$。第二の積分は

$$
\int_0^1(z_0+2-\tau)\,dt=z_0+2-\tau.
$$

差は $2-\tau$。虚部は $-\operatorname{Im}\tau\ne0$ なので複素数としては零ではないが、整数係数の周期 $2\cdot1-1\cdot\tau$ である。

[境界鎖積分と周期による不定性](#thm-hcp7-chain-independence)の式では、差で得た閉じた鎖のホモロジー類は二つの基本閉曲線を $a,b$ として $2a-b$ に対応する。従って二つの積分は同じ周期商の元を与える。
<!-- solution-end -->

<a id="ex-hcp7-b2"></a>

#### HCP7-B2 原始形式の型を確認する

- Level: B

複素四次元の滑らかな射影多様体上で余次元2の整数サイクル $Z$ を考える。整数ホモロジーで零とする。$F^3A^5$ に属する二つの閉形式 $\alpha,\alpha'$ が同じde Rham類を表すとき、境界鎖上の積分が一致することを型を列挙して示せ。

<!-- solution-start -->
### 詳細解答

ここでは $d=4-2=2$、基本鎖の実次元は4、境界鎖の次数は5である。差 $\alpha'-\alpha$ は $\mathrm d$ 完全で、可能な型は $(3,2),(4,1)$ のみである。

[フィルトレーションを保つ原始形式](#lem-hcp7-filtered-primitive)を $\ell=5,r=3$ で適用すると、$\alpha'-\alpha=\mathrm d\beta$ で $\beta\in F^3A^4$ を取れる。

$\beta$ の型は $(3,1),(4,0)$ である。$Z$ の正則部分は複素二次元なので第一次数3、4の形式はどちらも引き戻しが零となる。

よって基本鎖 $z$ 上の積分は零である。$\partial\Gamma=z$ に[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を使うと

$$
\int_\Gamma(\alpha'-\alpha)=\int_z\beta=0.
$$

これで代表形式に依存しないことが示された。
<!-- solution-end -->

<a id="ex-hcp7-b3"></a>

#### HCP7-B3 共役を失うとどうなるか

- Level: B

$V_{\mathbb R}=\mathbb R e_1\oplus\mathbb R e_2$ とし、複素化 $V$ の部分空間 $W=\mathbb C(e_1+i e_2)$ を取る。実線形汎関数 $\lambda$ を複素線形に拡張し、$W$ 上への制限を考える。写像 $V_{\mathbb R}^*\to W^*$ が実線形同型になることを直接示せ。さらに $W'=\mathbb C e_1$ に置き換えると何が壊れるか。

<!-- solution-start -->
### 詳細解答

$\lambda(e_1)=a,\lambda(e_2)=b$ とすると $a,b$ は実数である。$W$ 上の値は

$$
\lambda(e_1+i e_2)=a+ib.
$$

任意の複素数 $x+iy$ に対し $a=x,b=y$ を取れば全射であり、値が零なら $a=b=0$ なので単射である。

この例では複素基底 $(e_1,e_2)$ における $e_1+i e_2$ と $e_1-i e_2$ の座標を列に並べると

$$
\begin{pmatrix}1&1\\i&-i\end{pmatrix}
$$

となる。行列式は $-i-i=-2i\ne0$ であり、行列の二つの列は複素線形独立で全空間を張るので、$V=W\oplus\overline W$ が成り立つ。これは[奇数次数の周期格子](#prop-hcp7-period-lattice)の直和条件に対応する。

一方 $W'$ の共役は $W'$ 自身である。制限値 $\lambda(e_1)=a$ は $b$ の情報を失うため核は $\lambda(e_1)=0$ の一次元空間となる。さらに像は複素一次元空間の実軸だけであり全射でもない。
<!-- solution-end -->

<a id="ex-hcp7-b4"></a>

#### HCP7-B4 双対な次数と消える型

- Level: B

複素四次元の滑らかな射影多様体、余次元3について、積分側の $W$ とコホモロジー側の $F^3H^5$ の可能な型を列挙し、両者の積が全て零になることを示せ。

<!-- solution-start -->
### 詳細解答

$d=4-3=1$ だから $W=F^2H^3$ で、可能な型は $(3,0),(2,1)$ である。$F^3H^5$ の可能な型は $(4,1),(3,2)$ である。$(5,0)$ は第一次数が複素次元4を超えるため零である。

型の足し算を行うと四つの積は順に $(7,1),(6,2),(6,2),(5,3)$ となる。どれも第一次数が4を超える。従って積は零となり、[中間Jacobianのコホモロジー表示](#prop-hcp7-cohomological-jacobian)の写像 $T$ は $F^3$ を消す。
<!-- solution-end -->

### Level C

<a id="ex-hcp7-c1"></a>

#### HCP7-C1 四点のサイクルと同値関係

- Level: C

$E=\mathbb C/(\mathbb Z+i\mathbb Z)$ 上で $A=[1/2]$、$B=[i/3]$、$C=[1/6+i/3]$、$O=[0]$ を取る。$Z=2A+B-C-2O$ を考える。

1. $Z$ が整数ホモロジーで零であることを示せ。
2. 原点から各点への直線経路の整数線形結合を用いて境界鎖を作り、Abel–Jacobi値を求めよ。
3. その値の位数を求め、$Z$ が有理同値で零かどうか判定せよ。
4. $Z$ が代数同値で零であることと、Abel–Jacobi値の関係を説明せよ。

<!-- solution-start -->
### 詳細解答

(1) 連結曲線では整数零次ホモロジーは $\mathbb Z$ で、各点はその同じ生成元に対応する。$Z$ の係数和は $2+1-1-2=0$ なので整数ホモロジーで零である。

(2) $O$ から各点への直線経路を $\gamma_A,\gamma_B,\gamma_C$ とする。$\partial\gamma_A=A-O$、$\partial\gamma_B=B-O$、$\partial\gamma_C=C-O$ なので、

$$
\Gamma=2\gamma_A+\gamma_B-\gamma_C
$$

の境界は

$$
\partial\Gamma=2(A-O)+(B-O)-(C-O)=Z.
$$

各点の持ち上げを $w$ とすれば直線経路は $z(t)=tw$（$0\le t\le1$）であり、引き戻し $dz=w\,dt$ の積分は $w$ である。積分は線形だから

$$
\int_\Gamma dz
=2\cdot\frac12+\frac i3-\left(\frac16+\frac i3\right)
=\frac56.
$$

[Abel–Jacobi写像](#def-hcp7-abel-jacobi)の値は $[5/6]\in E$。経路を変えて加わる量は整数周期であり、この値は変わらない。

(3) $m[5/6]=0$ となる条件は $5m/6\in\mathbb Z+i\mathbb Z$。虚部は零なので $6\mid 5m$、つまり $6\mid m$ である。

最小の正整数は6である。特に値は非零なので、第6節で引用した有理同値への降下により $Z$ は有理同値で零ではない。

なお $6Z$ のAbel–Jacobi値が零であることだけから一般の多様体で $6Z$ が有理同値で零とは結論できない。

(4) [代数的同値](../../CYC/CYC11/index.md#def-cyc11-algebraic-equivalence)では、曲線をパラメータとする対角の族のファイバーとして各点と原点を結べる。従って $A-O,B-O,C-O$ は代数同値で零である。その整数線形結合 $2(A-O)+(B-O)-(C-O)=Z$ も代数同値で零である。

一方 (2) よりAbel–Jacobi値は非零である。この具体例からAbel–Jacobi写像が代数同値による商へ一般には降下しないことが分かる。
<!-- solution-end -->

## 8. 次講へ

整数ホモロジーで零となるサイクルについて、境界鎖の積分を周期格子で割ることで新しい不変量を構成した。次は有理同値・代数同値とAbel–Jacobi写像の核の違いを整理し、族の中で値がどのように変動するかを学ぶ。

参考文献：Claire Voisin, *Hodge Theory and Complex Algebraic Geometry I*, Cambridge University Press, 2002, §12.1.1–12.1.2（[第12章](https://www.cambridge.org/core/books/abs/hodge-theory-and-complex-algebraic-geometry-i/delignebeilinson-cohomology-and-the-abeljacobi-map/11E916E8098AA20D7EB6F9E827BE69F4)）、同 II, 2003, Lemma 9.19。積分による定義と有理同値への降下の参照箇所である。
