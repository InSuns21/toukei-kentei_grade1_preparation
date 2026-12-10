# HCP10 Hodge構造の変動・Hodge locus・Cattani–Deligne–Kaplanの適用境界

前講までに、一つの多様体のコホモロジーの重さと型を調べた。今度は多様体を連続的に変形する。位相が変わらず有理コホモロジーを同一視できても、ある有理類が $(p,p)$ 型であるとは限らない。どのパラメータでその型に戻るのかを調べよう。

直接前提：[HCP1](../HCP1/index.md)、[HCP9](../HCP9/index.md)、[DEF1-12](../../../幾何系/DEF/DEF1-12/index.md)、[DEF1-13](../../../幾何系/DEF/DEF1-13/index.md)。

## 1. 固定するのは類、動かすのはフィルトレーション

コンパクトなファイバーを持つ滑らかな固有沈め込みで与えられる族のコホモロジーは、局所自明化で得られる [ファイバーコホモロジー局所系](../../../幾何系/DEF/DEF1-12/index.md#def-def1-12-cohomology-local-system) によって比較できる。有理・整数係数でも同じ位相的同定を使い、整数係数の有限位数元を除いた自由格子を取る。格子とはここでは有限階数自由アーベル群である。局所系とは、小さな単連結開集合では一定の格子で、開集合の重なりで局所一定の可逆整数行列によって貼り合わせたものをいう。

格子の複素化に正則関数を係数として許すと正則ベクトル束 $\mathcal V$ が得られる。$\mathcal O_S$ は基底 $S$ 上の正則関数の層で、$L\otimes_{\mathbb Z}\mathcal O_S$ は局所整数基底に正則関数の係数を付けた切断の層を表す。平坦な局所基底で係数関数だけを微分する [Gauss–Manin接続](../../../幾何系/DEF/DEF1-12/index.md#def-def1-12-gauss-manin) を $\nabla$ と書く。抽象的な局所系にも同じ構成で接続を定められる。平坦切断とは $\nabla v=0$ を満たす切断であり、その係数は一定である。閉路に沿って基底を運んだときの変換をモノドロミーという。

各点で重さ $k$ の [純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-pure-hodge) を持たせる。その [Hodgeフィルトレーション](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration) が正則部分束 $F^a$ として動くことに加え、微分が一段だけ下へ移ることを要求する。ここで $\Omega_S^1$ は正則一次形式の束である。これは [Griffiths横断性](../../../幾何系/DEF/DEF1-13/index.md#thm-def1-13-griffiths) の条件である。偏極は [純Hodge構造のpolarization](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-polarization) の双線形形式を平坦に保つという追加条件である。すなわち平坦基底で係数が局所一定であり、各ファイバーで重さの偶奇に応じた対称性・交代性、相補型以外の直交性、非零の型 $(r,s)$ の元 $v$ に対する正値性 $i^{s-r}Q(\bar v,v)>0$ を満たす。$Q$ 自体は両変数について双線形で、複素化しても共役線形にはしない。

<a id="def-hcp10-integral-vhs"></a>

<!-- formal-statement-start -->
> **定義（偏極付き整数純Hodge構造の変動）**
> 複素多様体 $S$ 上の有限階数自由整数局所系 $L$、正則束 $\mathcal V=L\otimes_{\mathbb Z}\mathcal O_S$ とその平坦接続 $\nabla$、有限減少正則部分束列 $F^a$（$a\in\mathbb Z$、十分小さい $a$ では全体、十分大きい $a$ では零）を取る。各点の $F^a_s$ が $L_s\otimes\mathbb Q$ 上の重さ $k$ の純Hodge構造を定め、局所正則切断について
>
$$
\nabla F^a\subset F^{a-1}\otimes\Omega_S^1
$$
>
> を満たすとき、重さ $k$ の整数純Hodge構造の変動という。さらに平坦な有理双線形形式 $Q$ が各ファイバーを偏極するとき、偏極付きという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-hcp10-integral-vhs -->
**定義の確認**。 $\mathbb H=\{\tau\in\mathbb C\mid\operatorname{Im}\tau>0\}$ と置き、その上で $E_\tau=\mathbb C/(\mathbb Z+\tau\mathbb Z)$ を考える。実座標 $z=x+\tau y$ の二つの周期1の座標から $e=[dx],f=[dy]$ を取る。[楕円曲線族の周期写像](../../../幾何系/DEF/DEF1-13/index.md#prop-def1-13-elliptic-period) によりこれらは平坦な整数基底で、

$$
F^1_\tau=\mathbb C(e+\tau f),\quad F^0_\tau=\mathbb C e+\mathbb C f,\quad F^2_\tau=0.
$$

外側は定数で延長する。$u=e+\tau f$ と $\bar u=e+\bar\tau f$ をそれぞれ型 $(1,0),(0,1)$ の生成元とする。純Hodge構造の直和条件を調べるには、任意の元をこの二つで一意に表せるか確認すればよい。平坦基底 $(e,f)$ に関する係数の関係は

$$
\alpha u+\beta\bar u=(\alpha+\beta)e+(\tau\alpha+\bar\tau\beta)f,\qquad
\begin{pmatrix}1&1\\\tau&\bar\tau\end{pmatrix}
\begin{pmatrix}\alpha\\\beta\end{pmatrix}.
$$

右の行列積は左辺の係数列である。行列式は $\bar\tau-\tau=-2i\operatorname{Im}\tau\ne0$ なので、この係数写像は可逆である。従って両直線は直和で全体を張り、共役で交換されるので重さ1の純構造になる。$u$ は消えない正則切断であり、$F^1$ は正則部分束、$F^0,F^2$ は定数部分束である。

微分するのはファイバー内の座標 $x,y$ ではなく、基底の複素パラメータ $\tau$ である。[Gauss–Manin接続の定義](../../../幾何系/DEF/DEF1-12/index.md#def-def1-12-gauss-manin) により

$$
\nabla e=\nabla f=0,\qquad
\nabla u=d\tau\otimes f,\qquad
\nabla_{\partial/\partial\tau}u=f.
$$

以下では $d\tau\otimes f$ を $f\,d\tau$ とも書く。最後の式は一次形式を基底方向 $\partial/\partial\tau$ に評価したものだ。任意の局所正則関数 $h$ に対して $\nabla(hu)=dh\otimes u+h\,d\tau\otimes f$ は $F^0$ に値を取る。従って $a=1$ でGriffiths横断性が成立し、他の段では零または全空間への包含になる。

$Q(e,f)=1,Q(f,e)=-1,Q(e,e)=Q(f,f)=0$ と置く。基底で一定だから平坦で、有理かつ交代的である。同じ型の二元の組は交代性とその型の一次元性から零になる。ここではファイバーの座標 $y$ と区別して $\eta=\operatorname{Im}\tau>0$ とすると

$$
Q(\bar u,u)=\tau Q(e,f)+\bar\tau Q(f,e)=\tau-\bar\tau=2i\eta,\qquad i^{-1}Q(\bar u,u)=2\eta>0.
$$

共役型では $Q(u,\bar u)=-2i\eta$ に $i$ を掛けて同じ正値を得る。各直線の任意の非零倍ではさらに絶対値の二乗が掛かる。これで偏極の三条件を満たす。
<!-- definition-example-end -->

[周期写像](../../../幾何系/DEF/DEF1-13/index.md#def-def1-13-period-map) は平坦に同定された全空間の中で各 $F^a_s$ の位置を記録する。上の例では $F^1$ の直線の傾きは $\tau$ である。モノドロミーがあると大域的な一つの基底は選べないが、局所的には同じ方法で計算できる。

## 2. 固定有理類の型を方程式で判定する

偶数の重さ $2p$（$p\in\mathbb Z$）を考える。[有理Hodge類のフィルトレーション判定](../HCP1/index.md#prop-hcp1-filtration-test) の証明は射影多様体に限らず任意の純Hodge構造に通用する。[Hodgeフィルトレーション](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration) の定義により

$$
F^p=\bigoplus_{r\ge p}V^{r,2p-r},\qquad
\overline{F^p}=\bigoplus_{s\ge p}V^{2p-s,s}.
$$

有理元 $v$ は共役で不変なので、$v\in F^p$ なら $v\in\overline{F^p}$。直和分解の一意性から非零成分の添字は $r,s\ge p$ かつ $r+s=2p$、従って $r=s=p$ である。逆に $(p,p)$ 型の元は定義により $F^p$ に入る。

この判定を基底の各点で行い、固定した平坦切断が型 $(p,p)$ になる点の集合を局所Hodge locusと呼ぶ。$L_{\mathbb Q}=L\otimes_{\mathbb Z}\mathbb Q$ は有理局所系で、$v_s$ は切断 $v$ の点 $s$ における値を表す。

<a id="def-hcp10-local-hodge-locus"></a>

<!-- formal-statement-start -->
> **定義（固定類の局所Hodge locus）**
> 重さ $2p$ の整数純Hodge構造の変動が定める有理局所系を $L_{\mathbb Q}$ とする。単連結開集合 $U\subset S$ 上の平坦な有理切断 $v$ に対し
>
$$
Z_U(v)=\{s\in U\mid v_s\in F^p_s\}
$$
>
> をその切断の局所Hodge locusという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-hcp10-local-hodge-locus -->
**定義の確認**。 重さ0の定数構造 $L=\mathbb Z t,\ F^0=\mathbb C t,\ F^1=0$ を取る。$F^a$ は $a\le0$ で全体、$a\ge1$ で零であり、唯一の型は $(0,0)$。接続は係数の微分でGriffiths横断性を満たす。$v=2t$ は平坦な有理切断で、すべての点で $F^0$ に入るので $Z_U(v)=U$ となる。次節では真に小さい集合になる例を計算する。
<!-- definition-example-end -->

次の命題の意味は、型判定を有限個の正則方程式へ変換できることである。閉複素解析部分集合とは、基底の各点の近傍で有限個の正則関数の共通零点集合として表される閉集合をいう。

<a id="prop-hcp10-analytic-locus"></a>

<!-- formal-statement-start -->
> **命題（局所Hodge locusの解析性）**
> 重さ $2p$ の整数純Hodge構造の変動と、単連結開集合 $U$ 上の平坦有理切断 $v$ に対し、$Z_U(v)$ は $U$ の閉複素解析部分集合である。偏極はこの結論には不要である。
<!-- formal-statement-end -->

証明の見取り図：固定類を動く部分空間で割った商に写し、その座標を零にする。

<!-- proof-start -->
### 証明

$F^p$ は正則部分束なので、任意の点の十分小さい近傍でその正則基底 $u_1,\ldots,u_m$ を $\mathcal V$ の正則基底 $u_1,\ldots,u_n$ に延長できる。平坦基底では $v$ の係数は一定だから $v$ は正則切断である。平坦基底を行ベクトル $e=(e_1,\ldots,e_n)$、延長した基底を $u=(u_1,\ldots,u_n)=eM(s)$ とする。$M(s)$ の各列は新基底の旧基底表示である。平坦基底での $v$ の一定係数列を $c$、新基底での係数列を $g(s)$ とすると

$$
ec=eM(s)g(s),\qquad c=M(s)g(s),\qquad g(s)=M(s)^{-1}c.
$$

$M(s)$ は正則可逆行列であり、逆行列は余因子行列の転置を零でない行列式で割ったものだから正則である。従って

$$
v=\sum_{j=1}^n g_j(s)u_j(s)
$$

の係数 $g_j$ は正則である。$v_s\in F^p_s$ は $g_{m+1}(s)=\cdots=g_n(s)=0$ と必要十分である。これが局所的な正則方程式であり、その共通零点集合は閉である。全ての点の近傍で同じ条件を表すので $U$ 全体でも閉解析部分集合となる。
<!-- proof-end -->

## 3. 楕円曲線の周期から一点のHodge locusを計算する

変動する重さ1の構造 $V_\tau$ を第1節の [偏極付き整数純Hodge構造の変動](#def-hcp10-integral-vhs) の例とする。固定した $E_i$ の重さ1の構造を $W$ と書く。その平坦整数基底は $a,b$、正則直線は $\mathbb C(a+ib)$ である。

二つの構造のテンソル積では、各因子の型を足し合わせる。すなわち

$$
V^{r,s}_\tau\otimes W^{r',s'}\subset (V_\tau\otimes W)^{r+r',s+s'}.
$$

これにより重さ2の純構造が得られる。実際、各因子の二つの型の基底の全てのテンソルは積空間の基底であり、共役は各因子の型を交換するため合計の型も交換する。

$u=e+\tau f,\ w=a+ib$ とすると、$F^2=\mathbb C(u\otimes w)$ であり、

$$
F^1=(\mathbb C u\otimes W_{\mathbb C})+(V_{\tau,\mathbb C}\otimes\mathbb C w).
$$

$e=u-\tau f$、$a=w-ib$ と逆に表せるため、$u,f$ と $w,b$ はそれぞれ基底である。従って $u\otimes w,u\otimes b,f\otimes w,f\otimes b$ はテンソル積の基底である。最初の三つが $F^1$ を張る。従ってこの部分束は正則であり、$F^2$ の生成元の微分は $f\otimes w\,d\tau$ なので $F^1$ に入る。$F^1$ の微分は全体 $F^0$ に入り、Griffiths横断性が成立する。

偏極は両因子の [純Hodge構造のpolarization](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-polarization) の積を用いる。純テンソルについて $Q(x\otimes y,x'\otimes y')=Q_V(x,x')Q_W(y,y')$ とし双線形に延長する。二つの交代形式の積は対称で平坦かつ有理である。型が相補的でない組は少なくとも一つの因子で直交する。共役と組み合わせた符号付き形式では指数 $q-p$ が各因子の指数の和になり、各因子の正値が積になる。型 $(1,1)$ の二つのテンソル基底 $u\otimes\bar w,\bar u\otimes w$ の交差項は、因子の同型間の交代積が零なので消える。具体的に $\eta=\operatorname{Im}\tau$ と置くと、$Q_V(\bar u,u)=2i\eta$、$Q_W(w,\bar w)=-2i$ なので

$$
Q(\bar u\otimes w,u\otimes\bar w)=(2i\eta)(-2i)=4\eta.
$$

もう一方の対角項は $(-2i\eta)(2i)=4\eta$ である。従って型 $(1,1)$ の任意の非零元 $z=\alpha u\otimes\bar w+\beta\bar u\otimes w$ に対し

$$
Q(\bar z,z)=4\eta(|\alpha|^2+|\beta|^2)>0.
$$

他の型は一次元であり、上で述べた因子ごとの正値の積がそのまま適用できる。第1節の偏極条件を全て満たす。

<a id="prop-hcp10-tensor-locus"></a>

<!-- formal-statement-start -->
> **命題（楕円周期のテンソル模型の型判定）**
> $\tau\in\mathbb H$ に対し重さ1の有理構造の基底を $e,f$ と $a,b$ とし、正則直線をそれぞれ $\mathbb C(e+\tau f)$、$\mathbb C(a+ib)$ とする。そのテンソル積の重さ2の純構造で、$A,B,C,D\in\mathbb Q$ に対する平坦有理切断
>
$$
v=Ae\otimes a+Be\otimes b+Cf\otimes a+Df\otimes b
$$
>
> が $(1,1)$ 型となるための必要十分条件は
>
$$
Ai\tau-B\tau-Ci+D=0
$$
>
> である。
<!-- formal-statement-end -->

見取り図：各因子で正則直線を零とする商座標を取り、積の商で固定類を測る。

<!-- proof-start -->
### 証明

先の基底で $F^1$ を除いた商は $f\otimes b$ の像を基底とする一次元空間である。$e=u-\tau f,\ a=w-ib$ を代入する。

$$
e\otimes a=u\otimes w-i u\otimes b-\tau f\otimes w+i\tau f\otimes b,
$$

$$
e\otimes b=u\otimes b-\tau f\otimes b,\qquad
f\otimes a=f\otimes w-i f\otimes b.
$$

$F^1$ の商では $u$ または $w$ を含む項が消える。従って $v$ の像の係数は $Ai\tau-B\tau-Ci+D$ となる。像が零であることと $v\in F^1$ は同値であり、$v$ は有理元だから [有理Hodge類のフィルトレーション判定](../HCP1/index.md#prop-hcp1-filtration-test) により $(1,1)$ 型であることと同値である。
<!-- proof-end -->

具体的に $v=e\otimes b-f\otimes a$ なら係数は $i-\tau$。従って $Z_{\mathbb H}(v)=\{i\}$ である。$F^1$ が移動して固定点を通過するという見方を、商への射影で表すと次のようになる。

| パラメータ | 固定類の商座標 | 型判定 |
| --- | --- | --- |
| $\tau=i$ | $0$ | $(1,1)$ |
| $\tau=2i$ | $-i$ | $(1,1)$ ではない |
| $\tau=1+i$ | $-1$ | $(1,1)$ ではない |

ここでは解析的な$\mathbb H$で模型を構成した。代数的な基底を仮定していないので、この計算自体に次節の代数性定理を適用したわけではない。

## 4. 解析的方程式から代数的部分多様体へ

局所解析性だけから代数性は出ない。例えば $\mathbb C^2$ における $y=\exp x$ のグラフは正則方程式 $y-\exp x=0$ の零点集合だが、非零多項式 $P(x,y)$ はこのグラフ全体では消えない。実際 $P(x,y)=\sum_{j=0}^m a_j(x)y^j$、$a_m\ne0$ と置き、実数 $x\to+\infty$ で $P(x,\exp x)=0$ を $\exp(mx)$ で割ると

$$
a_m(x)=-\sum_{j<m}a_j(x)\exp(-(m-j)x)\longrightarrow0.
$$

右辺では指数減衰が多項式の増大に勝つ。しかし零でない多項式 $a_m$ は正の実軸方向で零に収束できない。矛盾である。この例は解析集合一般についての反例であり、Hodge locus の反例ではない。

モノドロミーがある基底では、点 $s$ とその整数類 $v\in L_s$ の組を記録する空間を用いる。局所的には $U\times\mathbb Z^n$ であり、整数成分の貼り合わせは局所系の遷移行列で行う。その中の $(p,p)$ 型を満たす組の集合が大域的な整数Hodge類の空間である。非零類だけを考える場合は零切断を除く。局所的に型判定の解析方程式を各整数ベクトルについて課す。

ここで滑らかな複素準射影代数多様体とは射影代数多様体の開部分として表せる滑らかな複素代数多様体をいう。有限な代数的写像とは、基底のアフィン開集合上の逆像がアフィンで、その座標環が基底の座標環上の有限生成加群となる写像である。単に各ファイバーが有限集合であるという条件より強く、閉写像になる。

<a id="thm-hcp10-cdk"></a>

<!-- formal-statement-start -->
> **定理（Cattani–Deligne–KaplanのHodge locus代数性）**
> $S$ を滑らかな複素準射影代数多様体とし、その上に重さ $2p$ の偏極付き整数純Hodge構造の変動があるとする。整数Hodge類の空間の各連結成分は代数的で、基底 $S$ への射影は有限な代数的写像である。特にその像は閉代数的部分集合であり、非零Hodge類の存在する場所はそのような部分集合の可算和で表される。
<!-- formal-statement-end -->

この定理は Cattani, Deligne, Kaplan, [On the Locus of Hodge Classes](https://arxiv.org/abs/alg-geom/9402009), J. Amer. Math. Soc. 8 (1995), 483–506, Theorem 1.1 を入力として用いる。原定理はTate twistで各型 $(r,s)$ を $(r-p,s-p)$ に移して重さ0にした表示で、偏極によるノルムの上界を固定した整数Hodge類の空間が基底上有限になることを述べる。この移動では $s-r$ は変わらず、型 $(p,p)$ は $(0,0)$ になる。原論文では偏極は整数値である。本講の有理値偏極でも、基底の各連結成分で一つの整数基底を選び、行列係数の分母を払う正整数倍を取ればよい。平坦性と整数可逆な遷移により他の基底でも整数値となり、正値性は保たれる。

この整数値偏極を改めて $Q$ と書く。連結成分上で $Q(v,v)$ は平坦性により局所一定で、非零の $(p,p)$ 型では正、零類では零である。各成分はある非負整数 $K$ に対する $Q(v,v)\le K$ の部分空間の連結成分でもある。原定理によりその部分空間は基底上有限な代数多様体であり、その連結成分も閉かつ代数的で基底上有限となる。この深い有限性・代数性の証明は局所的正則性だけでは得られず、境界での周期の挙動を制御する理論を必要とする。本講では証明を引用する範囲をここに限定する。

有理類の場合は局所平坦基底の有理座標の分母の公倍数 $N>0$ を選べば $Nv$ が整数類となる。複素部分空間への所属は非零スカラー倍で変わらないため $Z_U(Nv)=Z_U(v)$。閉路で運ぶ整数類も整数のままなので、大域的には対応する整数類の連結成分を通じて定理を適用できる。基底上に大域的な固定切断が存在するとは限らない。可算性は、非負整数 $K$ ごとの有界部分空間が代数多様体で有限個の連結成分を持ち、それらの可算和で全整数Hodge類の空間を覆うことから従う。零類を含めると零切断の像は全基底になるため、特別な類の出現を調べるときには除外する。

滑らかな射影族では、相対的な豊富な直線束から得る平坦な有理Kähler類と [原始polarization](../../../幾何系/HOD/HOD1-15/index.md#thm-hod1-15-primitive-polarization) を用いて原始コホモロジーに偏極を与える。全コホモロジーの場合はLefschetz分解の各成分に適切な符号を付けた偏極を使う。単なる交叉形式をどの次数でもそのまま偏極とみなしてはいけない。抽象的な純構造の変動についても、整数格子・平坦偏極・代数的基底を確認すれば定理の対象となる。

## 5. Hodge予想との論理関係

[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type) により、余次元 $p$ の代数的サイクル類は $(p,p)$ 型である。Hodge予想はその逆向き、すなわち全ての有理 $(p,p)$ 型の類が有理係数代数的サイクルの類であることを求める。

CDK定理が代数的と述べるのは基底の部分集合であり、ファイバー内のサイクルではない。例えば基底が一点であれば Hodge locus は空集合か一点で、代数性は自明であるが、その一点のファイバーの Hodge予想は依然として問題になる。従って CDK定理単独では Hodge予想を証明できない。

[有理混合Hodge構造](../HCP9/index.md#def-hcp9-mixed-hodge) では異なる重さが共存する。重みの各商が純であっても、元の構造の拡張情報は純構造の定理だけでは制御できない。混合構造や特異ファイバーに同じ定理を無条件で適用してはならない。

## 6. 演習

### Level A

<a id="ex-hcp10-a1"></a>

#### HCP10-A1 楕円周期の独立性

- Level: A

変動する切断 $u(\tau)=e+\tau f$ を考える。$\tau=1+2i$ における $u,\bar u$ の独立性と、切断を微分した $\nabla u$ のその点での値を求めよ。

<!-- solution-start -->
### 詳細解答

第1節の平坦基底に関する係数列を並べた行列の行列式は

$$
\det\begin{pmatrix}1&1\\1+2i&1-2i\end{pmatrix}
=(1-2i)-(1+2i)=-4i\ne0.
$$

従って二つの生成元は独立である。$\tau$ を代入してから定数を微分するのではなく、[Gauss–Manin接続](../../../幾何系/DEF/DEF1-12/index.md#def-def1-12-gauss-manin) の定義により変動する切断を先に微分する。平坦基底について

$$
\nabla e=\nabla f=0,\qquad \nabla u=d\tau\otimes f=f\,d\tau.
$$

点 $\tau=1+2i$ で評価しても同じ式で、基底方向 $\partial/\partial\tau$ への評価は $f$ となる。これは全空間 $F^0$ に入るので [偏極付き整数純Hodge構造の変動](#def-hcp10-integral-vhs) の $a=1$ のGriffiths横断性を確認できる。
<!-- solution-end -->

<a id="ex-hcp10-a2"></a>

#### HCP10-A2 偏極の正値

- Level: A

第1節の $Q$ と $\tau=3i$ に対し $v=2(e+3if)$ の偏極の正値を計算せよ。

<!-- solution-start -->
### 詳細解答

[偏極の正値条件](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-polarization) を用いる。複素双線形性と $Q(e,e)=Q(f,f)=0$ により

$$
\begin{aligned}
Q(\bar v,v)&=4Q(e-3if,e+3if)\\
&=4\{3iQ(e,f)-3iQ(f,e)\}\\
&=4(3i+3i)=24i.
\end{aligned}
$$

型は $(1,0)$ なので $i^{-1}Q(\bar v,v)=24$ となる。正である。
<!-- solution-end -->

<a id="ex-hcp10-a3"></a>

#### HCP10-A3 型が戻る点

- Level: A

第3節で $v=2e\otimes b-3f\otimes a$ が $(1,1)$ 型になる $\tau\in\mathbb H$ を求めよ。

<!-- solution-start -->
### 詳細解答

[テンソル模型の型判定](#prop-hcp10-tensor-locus) に $A=D=0,B=2,C=-3$ を代入すると商座標は $-2\tau+3i$。これが零になるのは $\tau=3i/2$ のみで、虚部が正だから$\mathbb H$内にある。
<!-- solution-end -->

<a id="ex-hcp10-a4"></a>

#### HCP10-A4 分母と型判定

- Level: A

第3節で $v=(e\otimes b)/3-(f\otimes a)/2$ を整数化して locus を求めよ。

<!-- solution-start -->
### 詳細解答

$6v=2e\otimes b-3f\otimes a$ は整数元である。商への射影は複素線形なので、$v$ の像が零であることと $6v$ の像が零であることは同値。[A3](#ex-hcp10-a3) と同じ係数 $-2\tau+3i$ を得るため $Z_{\mathbb H}(v)=\{3i/2\}$。
<!-- solution-end -->

### Level B

<a id="ex-hcp10-b1"></a>

#### HCP10-B1 有理係数で存在する点の条件

- Level: B

[テンソル模型の型判定](#prop-hcp10-tensor-locus) の $v\ne0$ について、locus が空でないための必要十分条件を $A,B,C,D$ で表せ。

<!-- solution-start -->
### 詳細解答

[テンソル模型の型判定](#prop-hcp10-tensor-locus) の式を $\tau$ について解く。$Ai-B=0$ なら有理数 $A,B$ の実部・虚部を比較して $A=B=0$。その場合 $-Ci+D=0$ も成立するには $C=D=0$ が必要で、非零条件に反する。従って locus は空である。

$A^2+B^2>0$ なら唯一の候補は

$$
\tau=\frac{Ci-D}{Ai-B}
=\frac{(Ci-D)(-Ai-B)}{A^2+B^2}
=\frac{AC+BD+i(AD-BC)}{A^2+B^2}.
$$

$\mathbb H$ に入るのは $AD-BC>0$ のとき、かつそのときだけである。この不等式自体が $A^2+B^2>0$ を含意するので、求める条件は $AD-BC>0$ である。
<!-- solution-end -->

<a id="ex-hcp10-b2"></a>

#### HCP10-B2 局所方程式の基底不変性

- Level: B

局所Hodge locus を求める際に商束の基底を正則可逆行列 $M(s)$ で変えると、零点集合が変わらないことを示せ。

<!-- solution-start -->
### 詳細解答

商束の旧基底を行ベクトル $q$、新基底を $q'=qM$ とする。切断の係数列をそれぞれ $g,g'$ とすると、定義から $qg=qMg'$ である。基底の独立性から $g=Mg'$、従って $g'=M^{-1}g$。各点で $M$ は可逆だから $g(s)=0$ と $g'(s)=0$ は同値である。逆行列の各成分も正則なので [局所Hodge locusの解析性](#prop-hcp10-analytic-locus) の正則方程式を別基底でも得られる。
<!-- solution-end -->

<a id="ex-hcp10-b3"></a>

#### HCP10-B3 CDK定理の仮定と結論

- Level: B

(i) 滑らかな複素準射影基底上の偏極付き整数純構造、(ii) $\mathbb H$上の同じ構造、(iii) 滑らかな複素準射影基底上の混合構造、について本講のCDK定理を直接適用できるか述べよ。

<!-- solution-start -->
### 詳細解答

(i) は偶数重さなら [CDKのHodge locus代数性](#thm-hcp10-cdk) の仮定に一致する。整数類を運んだ連結成分の像が閉代数的部分集合になる。(ii) は$\mathbb H$を解析的基底として与えただけで、準射影代数基底の仮定を確認していない。[局所Hodge locusの解析性](#prop-hcp10-analytic-locus) は成立するが本定理を直接適用しない。(iii) は純性がない。各重みの商について個別に純構造の仮定を確かめることは可能でも、元の混合構造について同じ結論はこの定理から出ない。
<!-- solution-end -->

### Level C

<a id="ex-hcp10-c1"></a>

#### HCP10-C1 全ての非零有理類の出現場所

- Level: C

第3節の四次元テンソル模型で、何らかの非零有理類が $(1,1)$ 型となる点の集合を求めよ。その集合が$\mathbb H$で稠密でありながら全体ではないことも示せ。

<!-- solution-start -->
### 詳細解答

[B1](#ex-hcp10-b1) の計算により、非零類が型を持つ点は

$$
\tau=\frac{AC+BD}{A^2+B^2}+i\frac{AD-BC}{A^2+B^2}
$$

であり、実部と虚部は有理数、虚部は正である。逆に $x,y\in\mathbb Q,\ y>0$ を取る。$A=0,B=1,C=-y,D=x$ とすれば $AD-BC=y>0$ で、[B1](#ex-hcp10-b1) の式の分子の実部は $x$、虚部は $y$ となる。$B=1$ だから非零類である。よって求める集合は

$$
(\mathbb Q+i\mathbb Q)\cap\mathbb H.
$$

任意の $\tau=x+iy$ と $\varepsilon>0$ に対し、$x$ を誤差 $\varepsilon/2$ 未満で、$y$ を誤差 $\min(y/2,\varepsilon/2)$ 未満で有理数近似する。近似点は虚部が正で、複素距離は $\varepsilon/\sqrt2$ 未満。従って集合は稠密である。一方 $\sqrt2+i$ は実部が無理数なので入らない。各固定類の locus は一点または空集合でも、可算個の和は稠密になり得る。これは「各成分の代数性」と「和全体が閉であること」が異なる主張であることを具体的に示している。
<!-- solution-end -->

## 7. 次講への接続

有理類を整数倍する操作で型は変わらないが、整数サイクルで表現できるかという問題は別である。次講では整数係数を有理化すると消える有限位数元に注目し、整数Hodge予想と有理Hodge予想を区別する。
