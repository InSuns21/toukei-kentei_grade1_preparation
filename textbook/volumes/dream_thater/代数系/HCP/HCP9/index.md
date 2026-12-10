# HCP9 混合Hodge構造：重み・開曲線の具体例

滑らかな射影曲線の一次コホモロジーは[純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#thm-hod1-15-kahler-pure-hodge)を持ち、その重さ（非零の型の添字和）は1である。しかし曲線から点を除くと、除いた点を一周する周期が加わる。例えば射影直線から $0,\infty$ を除いた $\mathbb C^\times$ の一次コホモロジーは有理1次元である。曲線の一次の型 $(1,0)$ と $(0,1)$ は共役で対をなすため、その重さ1の純Hodge構造は一次元にはなれない。どの重さを割り当てれば、穴の周りの周期と閉曲線の周期を一つの空間で扱えるだろうか。

直接前提：[HCP1](../HCP1/index.md)、[ATOP19](../../../幾何系/ATOP/ATOP19/index.md)、[ATOP22](../../../幾何系/ATOP/ATOP22/index.md)、[ATOP28](../../../幾何系/ATOP/ATOP28/index.md)。

## 1. 重みを分けてから型を測る

[純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-pure-hodge)では複素化 $V_{\mathbb C}=V\otimes_{\mathbb Q}\mathbb C$ を $V^{p,q}$ の直和に分け、非零成分はすべて $p+q=k$ を満たした。$k$ が重さである。複素共役は有理基底の係数の共役を取り、$\overline{V^{p,q}}=V^{q,p}$ を満たす。以下、$W_{k,\mathbb C}=W_kV\otimes_{\mathbb Q}\mathbb C$ と書き、上線は複素共役に用いる。[Hodgeフィルトレーション](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration)は $F^a=\bigoplus_{p\ge a}V^{p,k-p}$ という減少列である。

複数の重さを同時に扱うため、有理部分空間の増加列 $W_k$ を導入する。$W_k$ は重さ $k$ 以下の情報を集めた空間である。$W_k/W_{k-1}$ という商を取れば、すでに測った低い重さを忘れて新しい層だけを観察できる。

増加列 $W$ を重みフィルトレーションと呼び、その商を次数付き部分 $\operatorname{Gr}^W_k V$ と書く。

添字 $k,a$ はともに整数で、$W_k\subseteq W_{k+1}$、$F^{a+1}\subseteq F^a$ である。有限フィルトレーションとは十分小さい添字で零、十分大きい添字で全空間となる列をいう（減少列では逆向き）。

複素化した商の上でも $F$ を測りたい。商の複素化 $(\operatorname{Gr}^W_k V)_{\mathbb C}$ は $W_{k,\mathbb C}/W_{k-1,\mathbb C}$ と同一視する。まず $F^a$ と $W_{k,\mathbb C}$ の共通部分を取り、それを商へ射影する。商への射影では $W_{k-1,\mathbb C}$ の元を足しても同じ像になるので、分子に $W_{k-1,\mathbb C}$ を加えてから割る。したがってこの操作は元の空間全体で直接型分解することとは異なる。

<a id="def-hcp9-mixed-hodge"></a>

<!-- formal-statement-start -->
> **定義（有理混合Hodge構造）**
> 有限次元有理ベクトル空間 $V$、有限増加フィルトレーション $W_kV$（有理部分空間）、有限減少フィルトレーション $F^aV_{\mathbb C}$（複素部分空間）を取る。各整数 $k$ に対して
>
$$
\operatorname{Gr}^W_kV=W_kV/W_{k-1}V
$$
>
> 上の誘導フィルトレーション
>
$$
F^a(\operatorname{Gr}^W_kV)_{\mathbb C}
=\frac{(F^aV_{\mathbb C}\cap W_{k,\mathbb C})+W_{k-1,\mathbb C}}{W_{k-1,\mathbb C}}
$$
>
> が重さ $k$ の純Hodge構造のHodgeフィルトレーションであるとき、$(V,W,F)$ を有理混合Hodge構造という。
<!-- formal-statement-end -->

商の複素化は $W_{k,\mathbb C}/W_{k-1,\mathbb C}$ と同一視している。[Hodgeフィルトレーションの反対条件と型の復元](../../../幾何系/HOD/HOD1-15/index.md#thm-hod1-15-opposite-filtration)により、各商 $G=(\operatorname{Gr}^W_kV)_{\mathbb C}$ で $G=F^aG\oplus\overline{F^{k-a+1}G}$ が全ての $a$ について成り立つかを確認すればよい。

<!-- definition-example-start: def-hcp9-mixed-hodge -->
**定義の確認**。 $V=\mathbb Q e\oplus\mathbb Q f\oplus\mathbb Q t$ とし、$W_0=0,\ W_1=\mathbb Q e+\mathbb Q f,\ W_2=V$ とする。以後 $W_k=0$（$k\le0$）、$W_k=V$（$k\ge2$）とする。複素部分空間を

$$
F^0=V_{\mathbb C},\qquad F^1=\mathbb C(e+if)+\mathbb C(t+e),\qquad F^2=0
$$

とし、$F^a=V_{\mathbb C}$（$a\le0$）、$F^a=0$（$a\ge2$）とする。

いずれも有限で、$W$ は有理部分空間からなる。

$F^1$ の元 $x(e+if)+y(t+e)$ が $W_{1,\mathbb C}$ に属するには $t$ の係数 $y=0$ が必要十分である。

従って重さ1の商では $F^1=\mathbb C(e+if)$、共役は $\mathbb C(e-if)$ となる。

独立性は基底 $e,f$ の係数で判定する。

$$
\alpha(e+if)+\beta(e-if)
=(\alpha+\beta)e+i(\alpha-\beta)f.
$$

これが零なら $\alpha+\beta=0$、$i(\alpha-\beta)=0$ なので $\alpha=\beta=0$。二本の独立なベクトルは二次元の $W_{1,\mathbb C}$ 全体を張る。

重さ1の反対条件では $a=1$ がこの直和に対応し、$a\le0$ または $a\ge2$ では一方が全体、他方が零である。これが型 $(1,0),(0,1)$ の分解である。

重さ2の商では $e,f$ が零となり、$t+e$ は商の有理基底 $t_{\mathrm{quo}}=t+W_1$ に写る（これは複素共役ではない）。$F^1=\mathbb Ct_{\mathrm{quo}}$、$F^2=0$ なので、唯一の型 $(1,1)$ が商全体を張る。

重さ2の反対条件では $a\le1$ で $F^a$ が全体、$\overline{F^{3-a}}$ が零、$a\ge2$ でその逆になる。$t_{\mathrm{quo}}$ は有理元の像だからその複素直線は共役で保たれる。他の重さは零空間である。全ての商で純性を確認した。
<!-- definition-example-end -->

純構造は混合構造の特別な場合であり、重さ $k$ の純構造では $W_{k-1}=0,\ W_k=V$ とする。重さの層が二つあるとき、各層が純であることから元の空間が有理的な型付き直和になるとは限らない。

この違いを数値で測るため、各重さの純構造の型別次元を $h^{p,q}=\dim_{\mathbb C}((\operatorname{Gr}^W_{p+q}V)_{\mathbb C})^{p,q}$ と書く。重みの商の次元の和は $\dim_{\mathbb Q}V$ になる。実際、$\dim W_k/W_{k-1}=\dim W_k-\dim W_{k-1}$ を全ての $k$ で足せば中間項が相殺される。

## 2. 開曲線の穴を一周する写像

$X$ を滑らかな連結複素射影曲線、$D=\{P_1,\ldots,P_r\}$ を相異なる点の非空有限集合、$U=X\setminus D$ とする。$X$ はコンパクトな向き付け可能閉曲面である。

向きは正則座標 $z=x+iy$ の $dx\wedge dy$ で決める。

正則座標変換の導関数を $a+ib\ne0$ とする。複素数による乗法を実基底 $1,i$ で表すと、二つの基底像は $a+ib,-b+ia$ であり、実Jacobianは

$$
\begin{pmatrix}a&-b\\b&a\end{pmatrix}
$$

となる。行列式が $a^2+b^2>0$ なので、この向きは座標によらない。種数 $g$ は閉曲面の取っ手の個数である。各点の小円周 $\gamma_i$ は正則座標で反時計回りに取る。穴を除いた曲面の境界向きとは逆であることに注意する。

[体係数の評価同型](../../../幾何系/ATOP/ATOP28/index.md#thm-atop28-field-duality)により、$H^1(U;\mathbb Q)$ の元 $v$ は有理一次ホモロジー類 $[\gamma]$ への線形な評価 $\langle v,[\gamma]\rangle$ を与える。包含 $j:U\hookrightarrow X$ の引き戻しを $j^*$、ホモロジーの誘導写像を $j_*$ と書く。穴の周りでの値を一列に並べる写像を考える。

<a id="thm-hcp9-puncture-sequence"></a>

<!-- formal-statement-start -->
> **定理（開曲線の周期完全列）**
> 滑らかな連結複素射影曲線 $X$ と相異なる $r\ge1$ 個の点 $D$ に対し、$U=X\setminus D$、$j:U\hookrightarrow X$ とする。$\gamma_i$ は $P_i$ を正の向きに一周する小円周とし、$\rho(v)=(\langle v,[\gamma_i]\rangle)_i$ とする。有理ベクトル空間の列
>
$$
0\to H^1(X;\mathbb Q)\xrightarrow{j^*}H^1(U;\mathbb Q)
\xrightarrow{\rho}\mathbb Q^r\xrightarrow{\Sigma}\mathbb Q\to0,
\qquad \Sigma(a)=\sum_{i=1}^r a_i
$$
>
> は完全である。$X$ の種数が $g$ なら $\dim_{\mathbb Q}H^1(U;\mathbb Q)=2g+r-1$ である。
<!-- formal-statement-end -->

見取り図：穴を埋める円板を相対ホモロジーで数え、閉曲面全体の基本類が全ての円板に係数1を持つことを使う。双対化すると円周への評価の和が零になる。

<!-- proof-start -->
### 証明

各 $P_i$ を中心とする互いに交わらない開座標円板 $B_i$ を取る。$Z=X\setminus\bigcup_i B_i$ は閉集合で $U$ の内部に含まれる。[切除定理](../../../幾何系/ATOP/ATOP19/index.md#thm-atop19-excision)を対 $(X,U)$ に適用すると

$$
H_n(X,U;\mathbb Z)\cong
\bigoplus_{i=1}^r H_n(B_i,B_i\setminus\{P_i\};\mathbb Z).
$$

有限個の互いに交わらない円板への分解は、連結な特異単体が一つの円板にしか入らないことから鎖の直和を与える。各円板は可縮で、穿孔円板は半径方向の変形収縮で円周とホモトピー同値である。[対のホモロジー長完全列](../../../幾何系/ATOP/ATOP18/index.md#thm-atop18-long-exact)の局所部分は

$$
0\to H_2(B_i,B_i\setminus\{P_i\})
\xrightarrow{\partial}H_1(B_i\setminus\{P_i\})\to0
$$

である。右辺は $\mathbb Z[\gamma_i]$ であり、接続写像は円板の相対類をその正向き境界へ送る。また $H_1(B_i,B_i\setminus\{P_i\})=0$ となる。実際 $H_1(B_i)=0$ で、穿孔円板と円板の $H_0$ の間の包含は両者が道連結なので同型だからである。

したがって $H_2(X,U;\mathbb Z)\cong\mathbb Z^r,\ H_1(X,U;\mathbb Z)=0$ である。[基本類の存在一意性](../../../幾何系/ATOP/ATOP34/index.md#thm-atop34-fundamental-class)を連結・コンパクト・境界なしで複素向きを持つ実二次元多様体 $X$ に適用する。$H_2(X;\mathbb Z)=\mathbb Z[X]$ は各点で指定された局所向きに制限される基本類 $[X]$ で生成される。

この基本類は[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)でも用いたものと同じである。各 $P_i$ への制限は切除で得た直和の第 $i$ 成分への射影だから、その相対像の第 $i$ 成分は正向き円板の生成元である。

従って $[X]$ の相対像は $(1,\ldots,1)$ となる。

閉曲面の $H_1$ は [胞体ホモロジーとの比較](../../../幾何系/ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) で計算できる。頂点1個、辺 $2g$ 本、面1個の標準胞体分解では辺の両端が同一頂点であり、面の境界で各辺の正負の出現が相殺するため、両境界写像は零である。よって $H_1(X;\mathbb Z)=\mathbb Z^{2g}$ である。

大域的な[対のホモロジー長完全列](../../../幾何系/ATOP/ATOP18/index.md#thm-atop18-long-exact)の部分を抜き出し、有理化する。有理化は整数分母を払えるため完全性を保つ（例えば核に入る分数 $x/m$ は、ある非零整数倍 $nx$ が元の核に入るので、$nx$ の原像を $nm$ で割れば原像が得られる）。

$$
\mathbb Q\xrightarrow{\Delta}\mathbb Q^r
\xrightarrow{\partial} H_1(U;\mathbb Q)\xrightarrow{j_*}H_1(X;\mathbb Q)\to0,
\qquad
\Delta(1)=(1,\ldots,1).
$$

$\Delta$ は $r\ge1$ なので単射であり、$\partial$ は標準基底を $[\gamma_i]$ へ送る。

有理ベクトル空間の双対を取ると矢印が逆転し、完全性を保つ。これは部分空間上の線形汎関数を基底拡張で全空間へ延長できることと、商空間上の汎関数が商の核で零になる汎関数に対応することによる。[体係数の評価同型](../../../幾何系/ATOP/ATOP28/index.md#thm-atop28-field-duality)で双対をコホモロジーと同一視すると、$\partial$ の双対は $\rho$、$\Delta$ の双対は

$$
\Delta^*(a)(1)=a(\Delta(1))=\sum_{i=1}^r a_i
$$

すなわち $\Sigma$ である。これで列が得られた。

$\ker\Sigma$ は $\{(a_1,\ldots,a_{r-1},-\sum_{i<r}a_i)\}$ で次元 $r-1$ である。完全性から $H^1(U;\mathbb Q)/j^*H^1(X;\mathbb Q)\cong\ker\Sigma$。次元を足して $2g+r-1$ となる。
<!-- proof-end -->

$r=1$ なら穴の円周はホモロジーで零になり、周期の新しい自由度はない。$r=2$ なら二つの円周は互いに負であり、自由度は一つだけである。

## 3. 留数と重さ2

穴の周期を微分形式でも測れる。正則座標 $z$ が $P_i$ で零になるとき、$a\,dz/z+\beta$（$\beta$ は円板全体で正則な1形式）の形の形式はその点で高々単純極を持つ。この種の形式を対数的1形式と呼び、$a$ を留数とする。

十分小さい $\epsilon>0$ を固定し、小円周を $z(\theta)=\epsilon e^{i\theta}$（$0\le\theta\le2\pi$）でパラメータ表示する。

$dz$ はこの曲線上への1形式の引き戻し $z'(\theta)d\theta=i\epsilon e^{i\theta}d\theta$ となる。

$z(\theta)\ne0$ なので $dz/z=i\,d\theta$ であり、

$$
\int_{\gamma_i}\frac{dz}{z}=\int_0^{2\pi}i\,d\theta=2\pi i.
$$

正則な $\beta$ は円板上に原始関数を持つため $\int_{\gamma_i}\beta=0$。従って $\int_{\gamma_i}(a\,dz/z+\beta)=2\pi i a$ となる。留数はこの周期で記述できるため座標の選択によらない。複素係数に拡張した小円周への評価写像は形式の留数そのものではなく $2\pi i$ 倍を測る。この規格化は以下の有理構造の扱いで重要である。

一般の滑らかな分離的複素代数多様体のコホモロジーには、Deligneの混合Hodge構造が存在する。本講では一般存在の証明を入力とし、開曲線への適用と具体計算を行う。出典は Deligne, *Théorie de Hodge, II*, Publ. Math. IHÉS **40** (1971), §3.1, §3.2, (3.2.5), (3.2.13), (3.2.17)（[§3.1 対数極と留数](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/3.1-logarithmic-poles-and-residues.html)、[§3.2 混合Hodge理論](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/3.2-mixed-hodge-theory.html)）である。

使う入力を曲線の場合に限定して記す。滑らかな射影曲線 $X$ と相異なる有限点の境界 $D$ では、対数的de Rham複体が $U$ の複素コホモロジーを計算する。零次は正則関数、一次は境界で高々単純極を許す1形式の層で、微分は $d$ である。

次数による減少フィルトレーションがHodgeフィルトレーションを与える。一次の重みフィルトレーションでは極を許さない複体から来る像が $W_1$ で、対数極を一つ許すと $W_2$ になる。$W_0=0$ である。

ここで複体自体の重みの添字は極の個数（0または1）であり、Deligneの定理ではコホモロジー次数1を加えた添字が $H^1$ の重み（1または2）になる。

比較同型でこの重みは有理構造に降り、$W_1$ 上のHodgeフィルトレーションは閉曲線のものと一致する。

留数で得る重さ2の商は点の零次コホモロジーを $(-1)$ twistしたものの部分構造である。[Tate twist](../HCP1/index.md#def-hcp1-tate-twist)の規約では $\mathbb Q(-1)$ は型 $(1,1)$ の有理直線であり、以下では小円周への評価で規格化した有理基底を用いる。

ここで複体の比較・フィルトレーションの整合性は同定理の内容であり、位相完全列だけから従うわけではない。

<a id="thm-hcp9-open-curve-weights"></a>

<!-- formal-statement-start -->
> **定理（開曲線の混合Hodge構造の重み）**
> 滑らかな連結複素射影曲線 $X$ と相異なる $r\ge1$ 個の点 $D$ に対し、$U=X\setminus D$、$j:U\hookrightarrow X$ とし、$\Sigma$ は成分の和、$g$ は $X$ の種数とする。$H^1(U;\mathbb Q)$ のDeligneの混合Hodge構造の非零となり得る重みは1と2であり、
>
$$
\begin{gathered}
W_0=0,\qquad W_1=j^*H^1(X;\mathbb Q),\qquad W_2=H^1(U;\mathbb Q),\\
\operatorname{Gr}^W_1\cong H^1(X;\mathbb Q),\qquad
\operatorname{Gr}^W_2\cong\ker(\Sigma:\mathbb Q(-1)^r\to\mathbb Q(-1)).
\end{gathered}
$$
>
> さらに $h^{1,0}=h^{0,1}=g,\ h^{1,1}=r-1$ で、他の型別次元は零である。$F^1H^1(U;\mathbb C)$ は大域的な対数的1形式のコホモロジー類からなり、$F^0=H^1(U;\mathbb C),\ F^2=0$ である。
<!-- formal-statement-end -->

見取り図：重みの位置とHodgeフィルトレーションの整合性は上記Deligneの定理から取り、商の有理次元は前節の周期完全列から計算する。点の重さ0の型をtwistで重さ2へ移す。

<!-- proof-start -->
### 証明（Deligneの定理を入力とする）

上記の曲線の場合の入力で $W_1$ は $j^*$ の像である。[開曲線の周期完全列](#thm-hcp9-puncture-sequence)で $j^*$ は単射なので

$$
\operatorname{Gr}^W_1\cong H^1(X;\mathbb Q).
$$

閉曲線は射影的であるから [Kähler多様体の純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#thm-hod1-15-kahler-pure-hodge) によって重さ1である。複素次元1の曲線では型は $(1,0),(0,1)$ に限られる。

共役は両者の次元を等しくし、全体の次元は $2g$ なので各次元は $g$ である。

$W_2/W_1$ の有理ベクトル空間は小円周への評価写像によって $\ker\Sigma$ と同型になる。各点の $H^0$ は型 $(0,0)$ の有理直線である。

[有理Hodge構造のTate twist](../HCP1/index.md#def-hcp1-tate-twist) の $m=-1$ により型 $(1,1)$、重さ $0-2(-1)=2$ となる。上記Deligneの留数による同定で $\ker\Sigma$ はこの型を継承する。

全ての成分は同じ型なので、和写像も型を保ち、核は重さ2の純構造である。核の次元は前節で $r-1$ と計算した。

Hodgeフィルトレーションの $F^1$ は対数的de Rham複体のうち一次の層だけを残す部分複体から来る。これは次数1に置かれた1形式の層だけなので、全体の一次コホモロジーへの像を与える元は大域切断、すなわち大域的対数的1形式である。複体には零次と一次しかないので $F^0$ は全体、$F^2$ は零である。$W_0=0$ と $W_2=H^1(U;\mathbb Q)$ はDeligneの入力から従う。
<!-- proof-end -->

誘導された各重さで $F^1$ の次元は $g$ と $r-1$ である。誘導商の定義から $F^1/(F^1\cap W_{1,\mathbb C})$ の次元が $r-1$、交わりの次元が $g$ となるため

$$
\dim_{\mathbb C}F^1=g+r-1.
$$

ここでは $W$ と $F$ の両方を使った。$H^1(U)$ というコホモロジー次数1から、全ての元の重さが1とは結論できない。

## 4. 射影直線と楕円曲線

### 射影直線から点を除く

$X=\mathbb P^1$、$D=\{a_1,\ldots,a_{r-1},\infty\}$ とする（$a_i$ は相異なる複素数）。$g=0$ なので[開曲線の混合Hodge構造の重み](#thm-hcp9-open-curve-weights)より $W_1=0$、$H^1(U;\mathbb Q)\cong\mathbb Q(-1)^{r-1}$。ここでは混合Hodge構造が一つの重さ2に集中する。

具体的な代表は

$$
\omega_j=\frac{1}{2\pi i}\frac{dz}{z-a_j},\qquad 1\le j\le r-1.
$$

有限点 $a_i$ の小円周で、$i=j$ なら $\int_{\gamma_i}\omega_j=1$、$i\ne j$ なら円板で正則なので零である。無限遠点では $w=1/z$ を局所座標とする。$w\ne0$ で $z=w^{-1}$ だから、連鎖律により $dz=-w^{-2}dw$、$z-a_j=(1-a_jw)/w$ である。従って

$$
\frac{dz}{z-a_j}
=-\frac{dw}{w(1-a_jw)}
=-\frac{dw}{w}-\frac{a_j\,dw}{1-a_jw}.
$$

第二項は $w=0$ で正則なので $\int_{\gamma_\infty}\omega_j=-1$。従って $\rho([\omega_j])$ は第 $j$ 成分が1、最後が $-1$ のベクトルである。

これらは $\ker\Sigma$ の有理基底である。

[開曲線の周期完全列](#thm-hcp9-puncture-sequence)で $H^1(X;\mathbb Q)=0$ なので複素係数の小円周への評価写像も単射であり、各 $[\omega_j]$ は有理コホモロジー類の複素化である。

この規格化を忘れて $dz/(z-a_j)$ 自体を同じ有理類だとみなすことはできない。

### 楕円曲線から点を除く

滑らかな射影楕円曲線 $E$ は種数1である。[開曲線の混合Hodge構造の重み](#thm-hcp9-open-curve-weights)に $g=1$ を代入し、全次元 $r+1$、重さ1の次元2、重さ2の次元 $r-1$、$F^1$ の次元 $r$ を得る。

$r=1$ の場合は $\dim H^1(E\setminus D;\mathbb Q)=2$、重さ1の次元は2、重さ2は零である。

$r=2$ の場合は全体が3次元となり、重さ1の次元2と重さ2の次元1が現れる。

| 境界 | 全次元 | $\dim W_1$ | $\dim\operatorname{Gr}^W_2$ | $\dim F^1$ |
| --- | ---: | ---: | ---: | ---: |
| 1点 | 2 | 2 | 0 | 1 |
| 2点 | 3 | 2 | 1 | 2 |
| 3点 | 4 | 2 | 2 | 3 |

二点の場合、閉曲線の周期を測る自由度二つと、穴の周期を測る自由度一つがある。ただし、この表だけから有理的な直和分解がHodgeフィルトレーションも保つとはいえない。

## 5. 重みの商が同じでも構造が違う

混合Hodge構造の間で、射とは有理線形写像であり、全ての添字で $W_k$ と $F^a$（後者は複素化した写像）を保つものをいう。二層の混合Hodge構造が分裂するとは、低い重みの部分と高い重みの商の直和から、両フィルトレーションを保つ同型が得られることである。特に商への射影の右逆で両フィルトレーションを保つものが存在すれば分裂する。

以下は曲線の実際の周期を指定せずに、この違いだけを取り出した有理線形模型である。第1節の $V,W$ をそのまま使い、$\lambda\in\mathbb C$ に応じて

$$
F^1_\lambda=\mathbb C(e+if)+\mathbb C(t+\lambda e)
$$

とする。他の $F^a$ は第1節のままとする。$t$ の係数を比較して $F^1_\lambda\cap W_{1,\mathbb C}=\mathbb C(e+if)$ が得られ、重さ2の商では $t+\lambda e$ の像が $t_{\mathrm{quo}}$ となる。従って全ての $\lambda$ について第1節と同じ重さの純構造を持つ混合Hodge構造である。

<a id="prop-hcp9-splitting-model"></a>

<!-- formal-statement-start -->
> **命題（二層模型の有理分裂条件）**
> 有理基底 $e,f,t$ を持つ空間 $V$、$W_0=0,\ W_1=\mathbb Qe+\mathbb Qf,\ W_2=V$ と、$\lambda\in\mathbb C$ に対する $F^1_\lambda=\mathbb C(e+if)+\mathbb C(t+\lambda e)$（$F^0=V_{\mathbb C}, F^2=0$、両列は外側で一定）からなる混合Hodge構造で、商 $V/W_1$ への射影は混合Hodge構造の射として右逆を持つことと
>
$$
\lambda\in\mathbb Q+i\mathbb Q
$$
>
> は同値である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

商の有理基底 $t_{\mathrm{quo}}=t+W_1$ の持ち上げは $t+ae+bf$（$a,b\in\mathbb Q$）の形に限られる。重み2の商からの写像なので $W$ の保存は自動的である。商の $F^1$ は複素化全体なので、右逆が $F$ を保つための必要十分条件は

$$
t+ae+bf=c(e+if)+t+\lambda e
$$

となる $c\in\mathbb C$ があることである。$t,e,f$ の係数を比較して

$$
a=c+\lambda,\qquad b=ic,\qquad c=-ib.
$$

従って $\lambda=a+ib$ が必要である。逆に $\lambda=a+ib$（$a,b\in\mathbb Q$）なら $c=-ib$ と置けば等式が成り立つ。$F^0$ と $F^2$ の保存も、それぞれ全空間と零空間なので成立する。

この右逆の像は射影で恒等写像に戻るため $W_1$ との交わりが零である。また任意の元からその商の右逆像を引けば $W_1$ に入るので、有理ベクトル空間として直和で全体を張り、$F^1$ も $e+if$ とその持ち上げで張られる。従って右逆を使った直和同型は逆向きにも両フィルトレーションを保つ。
<!-- proof-end -->

例えば $\lambda=0$ は分裂するが、$\lambda=\sqrt2$ は分裂しない。有理ベクトル空間としてはどちらも3次元で、重みの商の型別次元も全く同じである。違いは二層をどう結び付けたかにある。曲線の点が動く場合には、穴の周期だけでなくこのようなフィルトレーションの位置も変化し得る。次講ではHodge構造が族の中で変動するときのフィルトレーションを調べる。

## 6. 演習

### Level A

<a id="ex-hcp9-a1"></a>

#### HCP9-A1 純構造を混合構造として読む

- Level: A

$V=\mathbb Q(-1)$ について $W_1=0,\ W_2=V,\ F^1=V_{\mathbb C},\ F^2=0$ とする。両列を全整数添字に延長し、混合Hodge構造の条件と非零の型別次元を確認せよ。

<!-- solution-start -->
### 詳細解答

全整数添字へ次のように延長する。

$$
W_k=\begin{cases}0&k\le1,\\V&k\ge2,\end{cases}
\qquad
F^a=\begin{cases}V_{\mathbb C}&a\le1,\\0&a\ge2.\end{cases}
$$

有限性と増加・減少条件を満たす。重さ2の商は $V/0=V$ で、誘導 $F^1$ は全体、$F^2$ は零である。

[有理Hodge構造のTate twist](../HCP1/index.md#def-hcp1-tate-twist)により唯一の型は $(1,1)$ であり、共役で保存される。他の商は零なので[有理混合Hodge構造](#def-hcp9-mixed-hodge)の条件を全て満たす。$h^{1,1}=1$、他は零である。
<!-- solution-end -->

<a id="ex-hcp9-a2"></a>

#### HCP9-A2 三つの穴の周期

- Level: A

三つの相異なる点を除いた滑らかな連結射影曲線で、最初の二つの小円周の周期が $2,-5$ である有理一次コホモロジー類を考える。第三の周期を求め、その三つ組が実現できるか述べよ。

<!-- solution-start -->
### 詳細解答

[開曲線の周期完全列](#thm-hcp9-puncture-sequence)の完全性により周期三つ組の和は零である。第三成分を $x$ と置くと $2-5+x=0$ なので $x=3$。逆に $(2,-5,3)$ は $\ker\Sigma$ に属するので完全性から実際にある有理一次コホモロジー類の周期となる。その類に閉曲線から来る任意の類を足しても周期は変わらない。
<!-- solution-end -->

<a id="ex-hcp9-a3"></a>

#### HCP9-A3 種数2の開曲線

- Level: A

種数2の滑らかな連結複素射影曲線から相異なる4点を除いた $U$ の $\dim H^1(U;\mathbb Q)$、$\dim W_1$、$\dim F^1$、全非零型別次元を求めよ。

<!-- solution-start -->
### 詳細解答

[開曲線の混合Hodge構造の重み](#thm-hcp9-open-curve-weights)に $g=2,r=4$ を代入する。閉曲線の重さ1の次元は $2g=4$、和が零の周期ベクトルは4成分中3成分が自由なので重さ2の次元は3。全次元は $4+3=7$。$h^{1,0}=h^{0,1}=2,\ h^{1,1}=3$ で、$F^1\cap W_{1,\mathbb C}$ は次元2、$F^1/(F^1\cap W_{1,\mathbb C})$ は次元3なので、$\dim F^1=2+3=5$ である。
<!-- solution-end -->

<a id="ex-hcp9-a4"></a>

#### HCP9-A4 一つの留数と無限遠点

- Level: A

$U=\mathbb P^1\setminus\{3,\infty\}$ 上の $\omega=dz/(z-3)$ を考える。$3,\infty$ での留数と正向き小円周の周期を求めよ。

<!-- solution-start -->
### 詳細解答

$u=z-3$ では $\omega=du/u$ なので留数は1、周期は $2\pi i$ である。$w=1/z$ では $z=w^{-1}$、$dz=-w^{-2}dw$、$z-3=(1-3w)/w$ なので

$$
\omega=-\frac{dw}{w(1-3w)}
=-\frac{dw}{w}-\frac{3\,dw}{1-3w}.
$$

第二項は原点で正則なので留数は $-1$、周期は $-2\pi i$ である。二つの周期の和は零である。$[\omega/(2\pi i)]$ の周期は $(1,-1)$ となり、[開曲線の周期完全列](#thm-hcp9-puncture-sequence)で $g=0$ の場合の有理基底に対応する。
<!-- solution-end -->

### Level B

<a id="ex-hcp9-b1"></a>

#### HCP9-B1 有理直線のフィルトレーション判定

- Level: B

$V=\mathbb Q v,\ W_0=0,\ W_1=V$、$F^0=V_{\mathbb C},F^1=0$ とし、それぞれ添字を外側へ定数で延長する。これが混合Hodge構造か判定し、どの条件が失敗するか説明せよ。$W_1$ を保ったまま $F$ だけを変えて修正できるか。

<!-- solution-start -->
### 詳細解答

唯一の非零商は重さ1の $V$ である。[Hodgeフィルトレーションの反対条件](../../../幾何系/HOD/HOD1-15/index.md#thm-hod1-15-opposite-filtration)を重さ $k=1$ に適用した $a=1$ の条件は

$$
V_{\mathbb C}=F^1\oplus\overline{F^1}
$$

であるが、右辺の二つの空間はともに零なので成立しない。

仮に $F^1=V_{\mathbb C}$ とすると、二つの部分空間が一致して交わりが全空間となるため直和にならない。一複素次元では $F^1$ の可能性は零と全体のみであり修正不能である。

より一般に重さ1なら $p+q=1$ なので整数 $p,q$ は等しくなれず、$(p,q)$ と $(q,p)$ の対が異なる。純構造の全次元は偶数になる。[有理混合Hodge構造](#def-hcp9-mixed-hodge)で重さ1の商が純であるという条件が失敗している。
<!-- solution-end -->

<a id="ex-hcp9-b2"></a>

#### HCP9-B2 二つの対数形式から有理類を作る

- Level: B

$U=\mathbb P^1\setminus\{0,1,\infty\}$ で $0,1,\infty$ における周期が $(3,-2,-1)$ である有理一次コホモロジー類を表す対数的1形式を構成せよ。一意性は形式自体ではなくコホモロジー類について示せ。

<!-- solution-start -->
### 詳細解答

$\omega_0=dz/(2\pi i z)$ と $\omega_1=dz/(2\pi i(z-1))$ の周期ベクトルは有限点の留数と無限遠点への変数変換からそれぞれ $(1,0,-1)$ と $(0,1,-1)$ である。従って

$$
\eta=3\omega_0-2\omega_1
=\frac{1}{2\pi i}\left(\frac{3}{z}-\frac{2}{z-1}\right)dz
$$

と置けば周期は $(3,-2,-3+2)=(3,-2,-1)$ となる。各形式は境界点で高々単純極を持ち、$U$ で正則である。[開曲線の周期完全列](#thm-hcp9-puncture-sequence)により $g=0$ では小円周への評価写像は有理係数で $\ker\Sigma$ への同型であり、複素化しても同型である。周期が有理ベクトルなので $\eta$ の類はその有理元の複素化に一致する。二つの形式が同じ周期を持てば差の類が核に入るが、この核は零なのでコホモロジー類は一致する。
<!-- solution-end -->

<a id="ex-hcp9-b3"></a>

#### HCP9-B3 二層模型の右逆

- Level: B

第5節の模型で $\lambda=1/3-2i$ と $\lambda=i\sqrt2$ のそれぞれについて商への射影の混合Hodge構造の射としての右逆が存在するかを判定せよ。存在するとき $t_{\mathrm{quo}}$ の像を求めよ。

<!-- solution-start -->
### 詳細解答

[二層模型の有理分裂条件](#prop-hcp9-splitting-model)の証明で、$t_{\mathrm{quo}}$ の像 $t+ae+bf$ が $F^1_\lambda$ に属するには $\lambda=a+ib$、$a,b\in\mathbb Q$ が必要十分だった。第一の場合 $a=1/3,b=-2$ なので $t+e/3-2f$ が候補である。実際

$$
t+e/3-2f=(t+(1/3-2i)e)+2i(e+if)
$$

であり、右辺は $F^1_\lambda$ に属する。重みも保つので右逆である。第二の場合、実部と虚部の比較で $a=0,b=\sqrt2$ が必要になるが、$b$ は有理数でない。従って右逆は存在しない。
<!-- solution-end -->

### Level C

<a id="ex-hcp9-c1"></a>

#### HCP9-C1 穿孔の追加と純性

- Level: C

種数 $g$ の滑らかな連結複素射影曲線 $X$ と相異なる $r+1$ 個の点（$r\ge1$）を取る。

最初の $r$ 個を除いた $U_r$ と全てを除いた $U_{r+1}$ を考える。

包含から誘導される $H^1(U_r;\mathbb Q)\to H^1(U_{r+1};\mathbb Q)$ が単射で、その商が有理1次元であることを周期完全列から示せ。

重みの商への写像を求め、$g,r$ に応じて $H^1(U_{r+1})$ が一つの重さに集中するか判定せよ。

<!-- solution-start -->
### 詳細解答

包含を $i:U_{r+1}\hookrightarrow U_r$、$j_s:U_s\hookrightarrow X$（$s=r,r+1$）と書く。$\rho_s$ は $s$ 個の小円周への評価を成分とする第2節の $\rho$ とする。

前からある穴の小円周を同じものに選べば、[引き戻しの反変性と評価](../../../幾何系/ATOP/ATOP28/index.md#thm-atop28-pullback)により、$\langle i^*v,[\gamma]\rangle=\langle v,i_*[\gamma]\rangle$ なので引き戻しの周期は元の周期を保つ。

新しい穴の円周は $U_r$ ではその円板で埋められるので、$i^*$ で得た類の新しい穴の周期は零になる。

すなわち $\rho_{r+1}i^*v=(\rho_r v,0)$。

$i^*v=0$ と仮定すると $\rho_r v=0$。 [開曲線の周期完全列](#thm-hcp9-puncture-sequence)より $v=j_r^*w$ となる $w\in H^1(X;\mathbb Q)$ がある。$j_r\circ i=j_{r+1}$ なので

$$
0=i^*v=i^*j_r^*w=j_{r+1}^*w.
$$

同じ完全列で $j_{r+1}^*$ は単射だから $w=0$、従って $v=0$。また次元差は

$$
(2g+(r+1)-1)-(2g+r-1)=1
$$

なので商は有理1次元である。

[開曲線の混合Hodge構造の重み](#thm-hcp9-open-curve-weights)により重さ1の層は双方で $H^1(X;\mathbb Q)$ と同一視でき、そこでの写像は恒等である。重さ2の層では

$$
\{a\in\mathbb Q(-1)^r:\Sigma a=0\}
\longrightarrow \{b\in\mathbb Q(-1)^{r+1}:\Sigma b=0\},\qquad a\mapsto(a,0).
$$

写像の像は最後の成分が零の部分空間にちょうど一致する。最後の成分を取る写像は全射である。実際、任意の $c\in\mathbb Q(-1)$ は $(-c,0,\ldots,0,c)$ の最後の成分である。従って重さ2の層の商は $\mathbb Q(-1)$。Deligneの定理（§3.2, (3.2.5) の関手性）を包含 $i$ に適用する。両開曲線は滑らかで、同じ射影曲線 $X$ をコンパクト化として持ち、境界は相異なる点からなるので、引き戻しは両フィルトレーションを保つ。

$H^1(U_{r+1})$ の重さ1の次元は $2g$、重さ2の次元は $r$ であり、後者は仮定で正である。$g=0$ なら重さ2に集中する。$g\ge1$ なら二つの層がともに非零であって、どちらか一つの重さの純構造としては扱えない。次元の増加と重みの位置は決まったが、有理的な分裂の有無はこの計算だけでは決まらない。
<!-- solution-end -->
