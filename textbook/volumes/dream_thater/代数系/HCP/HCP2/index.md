# HCP2 指数完全列・Picard群・第一Chern類

## 1. 二次の整数類を線束から取り出す

[前講のサイクル類の型の定理](../HCP1/index.md#thm-hcp1-cycle-type)では、余次元1の代数的サイクルが二次の有理Hodge類を与えることを学んだ。逆向きに二次の類から因子を作りたい。そのためにはまず、整数係数コホモロジーのどの元が線束に由来するのかを判定する必要がある。

複素多様体 $M$ 上の[正則線束](../../../幾何系/CM/CM2-06/index.md#def-cm2-06-holomorphic-line-bundle)は局所的には $U_i\times\mathbb C$ だが、重なりで非零正則関数を掛けて貼り合わせる。各 $U_i$ で正則枠（各繊維の非零基底を正則に選んだ切断）$e_i$ を選び、$e_j=e_i g_{ij}$ と書く。この向きを全講で固定する。[遷移関数と余輪条件](../../../幾何系/CM/CM2-06/index.md#def-cm2-06-transition-cocycle)によれば

$$
g_{ii}=1,\qquad g_{ji}=g_{ij}^{-1},\qquad g_{ij}g_{jk}=g_{ik}.
$$

局所的に対数を取って乗法を加法に変えたい。しかし対数は一意でなく、三重重なりで整数のずれが出る。本講はそのずれを計算し、線束の分類に必要な情報と整数類への写像が保持する情報を区別する。

以下 $M$ は複素多様体とし、層コホモロジーは通常の複素解析位相で取る。$H^q(M;\mathbb Z)$ は特異コホモロジー、$H^q(M,\mathcal F)$ は層 $\mathcal F$ のコホモロジーと表記する。

## 2. 指数関数が局所的に解けることと大域的に解けること

開集合 $U$ に対して $\mathcal O_M(U)$ は正則関数の加法群、$\mathcal O_M^\times(U)$ は零点のない正則関数の乗法群、$\underline{\mathbb Z}(U)$ は局所定数の整数値関数の加法群である。制限はどれも通常の関数の制限であり、局所で一致する関数が貼り合わさるので群の層をなす。これらの間の写像を正規化して

$$
E(f)=e^{2\pi i f},\qquad \iota(n)=n
$$

と定める。$E(f+h)=E(f)E(h)$ であり、単位元は加法側の0から乗法側の1に移る。

[解析的指数完全列](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)は

$$
0\longrightarrow\underline{\mathbb Z}
\xrightarrow{\iota}\mathcal O_M
\xrightarrow{E}\mathcal O_M^\times\longrightarrow1
$$

である。ここで「完全」とは各点の茎（その点の十分小さな近傍で一致する関数を同一視したもの）で、前の写像の像が次の写像の核に等しいことをいう。

局所対数の仕組みを手で確かめよう。任意の $p\in U$ と $g\in\mathcal O_M^\times(U)$ を取る。$g(p)\ne0$ であり、連続性から $p$ の近くでは $|g/g(p)-1|<1/2$ とできる。$e^a=g(p)$ となる複素定数 $a$ を一つ選び、

$$
u=\frac{g}{g(p)}-1,\qquad
\ell=\frac{1}{2\pi i}\left(a+\sum_{m=1}^{\infty}
\frac{(-1)^{m+1}u^m}{m}\right)
$$

と置く。級数はこの近傍で局所一様収束し、$e^{2\pi i\ell}=g(p)(1+u)=g$ となる。これが茎での全射性を与える。核については $f=x+iy$ と書くと

$$
|E(f)|=e^{-2\pi y}=1,\qquad e^{2\pi ix}=1
$$

から $y=0$、$x\in\mathbb Z$ である。連続な整数値関数は局所定数なので、核は $\iota(\underline{\mathbb Z})$ に一致する。$\iota$ の単射性は値をそのまま保つことから従う。

例えば $g(z)=z$ を $U=\mathbb C^\times$ 上で考える。各点の近傍には上の $\ell$ が存在する。しかし大域で $E(\ell)=z$ とする。以下、プライムは複素変数 $z$ についての導関数を表す。連鎖律で $2\pi i\ell'(z)E(\ell(z))=1$ となり、$E(\ell(z))=z\ne0$ で割ると

$$
2\pi i\ell'(z)=\frac1z.
$$

単位円を $\gamma(t)=e^{it}$（$0\le t\le 2\pi$）で正向きに一周する。線積分では $z=\gamma(t)$ と置き、実変数 $t$ での導関数 $\gamma'(t)=ie^{it}$ によって $dz=\gamma'(t)dt$ と変換する。連鎖律より

$$
\frac{d}{dt}\ell(\gamma(t))=\ell'(\gamma(t))\gamma'(t).
$$

したがって微積分学の基本定理で左辺と右辺はそれぞれ

$$
2\pi i\int_0^{2\pi}\frac{d}{dt}\ell(\gamma(t))\,dt
=2\pi i(\ell(1)-\ell(1))=0,
$$

$$
\int_0^{2\pi}\frac{ie^{it}}{e^{it}}\,dt=2\pi i
$$

となって矛盾する。したがって層の全射を、任意の開集合の切断上の全射と読み替えてはいけない。

## 3. 遷移関数からPicard群と整数類へ

[解析的Picard群](../../CAG/CAG1-10/index.md#def-cag1-10-analytic-picard)は正則線束の同型類の群であり、積はテンソル積、単位元は自明束、逆元は双対束である。ここで $e'_i$ は新しい枠を表し、微分ではない。[局所枠の変更](../../../幾何系/CM/CM2-06/index.md#prop-cm2-06-frame-change) $e'_i=e_i u_i$（$u_i$ は $U_i$ 上の非零正則関数）では

$$
g'_{ij}=u_i^{-1}g_{ij}u_j
$$

となる。[遷移関数による正則線束の構成](../../../幾何系/CM/CM2-06/index.md#thm-cm2-06-gluing)は、逆にこの余輪条件から束を貼り合わせる。同型な束の枠を共通細分で比較すれば上の枠変更式が得られる。従って、被覆の細分も許して乗法的1-余輪を枠変更で割ったものが $\operatorname{Pic}_{\mathrm{hol}}(M)$ である。

この1-余輪の分類は[指数完全列とPicard群の対応](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)により $H^1(M,\mathcal O_M^\times)$ と一致する。実際、テンソル積の局所枠 $e_i\otimes e'_i$ の遷移は二つの遷移関数の積、双対の遷移は逆数であるから、この対応は群演算も保つ。

### 3.1 三重重なりの整数

束の局所自明化を含む良い被覆（非空な有限重なりが可縮な被覆）を選ぶ。各二重重なりで正規化した正則対数 $\ell_{ij}$ を選んで

$$
g_{ij}=e^{2\pi i\ell_{ij}},\qquad \ell_{ji}=-\ell_{ij}
$$

とする。可縮性により二重重なりは単連結である。局所対数を道に沿って継ぎ足すと、重なった局所対数の差は整数なので、出発点の値を指定すれば持ち上げは一意に続く。道を端点固定で変形しても端点での差は連続な整数値ゆえ不変であり、単連結性から道に依存しない。こうして重なり全体で正則対数を取れる（[整数第一Chern類の局所構成](../../../幾何系/KAH/KAH1-12/index.md#def-kah1-12-integral-first-chern)と同じ設定）。三重重なりでは

$$
n_{ijk}=\ell_{jk}-\ell_{ik}+\ell_{ij},
\qquad e^{2\pi i n_{ijk}}=\frac{g_{ij}g_{jk}}{g_{ik}}=1.
$$

よって $n_{ijk}$ は局所定数の整数である。Čechコチェインとは各 $(q+1)$ 重重なりに値を指定した族であり、Čech微分 $\delta$ は添字を一つずつ除いた交代和（各項を共通の重なりに制限して足す）である。微分が零の族を余輪、微分の像を余境界という。ここでは $n=\delta\ell$ が整数値の2-余輪となることを、

$$
\begin{aligned}
(\delta n)_{ijkl}
&=n_{jkl}-n_{ikl}+n_{ijl}-n_{ijk}\\
&=(\ell_{kl}-\ell_{jl}+\ell_{jk})
-(\ell_{kl}-\ell_{il}+\ell_{ik})\\
&\quad+(\ell_{jl}-\ell_{il}+\ell_{ij})
-(\ell_{jk}-\ell_{ik}+\ell_{ij})=0.
\end{aligned}
$$

で確認できる。この整数2-余輪の類が[整数係数の第一Chern類](../../../幾何系/KAH/KAH1-12/index.md#def-kah1-12-integral-first-chern) $c_1(L)$ である。良い被覆による定数層の計算と整数係数特異コホモロジーの比較により、$H^2(M,\underline{\mathbb Z})=H^2(M;\mathbb Z)$ と同定する。ここで良い被覆を使ったのは整数値余輪の計算のためであり、可縮な開集合なら任意の層の高次コホモロジーも消える、と仮定してはいない。

対数を別のものに選び直すと $\ell'_{ij}=\ell_{ij}+k_{ij}$（$k_{ij}$ は整数値局所定数）だから $n'=n+\delta k$ となる。また枠変更 $u_i=E(a_i)$ の対数を選ぶと

$$
\ell'_{ij}=\ell_{ij}+a_j-a_i+k_{ij}.
$$

三重重なりで $(a_k-a_j)-(a_k-a_i)+(a_j-a_i)=0$ なので再び $n'=n+\delta k$ である。被覆の違いは共通細分で照合する。これで類が選択に依存しないことを確認できる。

**具体例。** 自明束の共通の非零枠 $e$ に対して $e_1=e$、$e_2=e\,e^{2\pi i/3}$、$e_3=e\,e^{4\pi i/3}$ と選ぶ。各枠は正則かつ非零であり、枠の比から

$$
g_{12}=e^{2\pi i/3},\quad g_{23}=e^{2\pi i/3},
\quad g_{13}=e^{4\pi i/3}
$$

を得る。枠の比から $g_{ii}=1$、$g_{ji}=g_{ij}^{-1}$ が成立し、三重重なりでは

$$
g_{12}g_{23}=e^{4\pi i/3}=g_{13}.
$$

対数を順に $1/3,1/3,-1/3$ と選ぶと $n_{123}=1$ になる。しかし $\ell_{13}=2/3$ に変えると $n'_{123}=0$。この非零の整数値は、非零のコホモロジー類を意味しない。消せるずれと消せないずれを商で区別する必要がある。

加法性も同じ計算から出る。$L,L'$ の対数を $\ell,\ell'$ とすると、テンソル積には $\ell+\ell'$ を選べるので整数余輪は $n+n'$ となる。双対には $-\ell$ を選べるので

$$
c_1(L\otimes L')=c_1(L)+c_1(L'),\qquad
c_1(L^\vee)=-c_1(L).
$$

正則写像 $f:N\to M$ による引き戻しでは遷移関数が $g_{ij}\circ f$ になり、その対数として $\ell_{ij}\circ f$ を選べる。よって整数余輪も引き戻され、$c_1(f^*L)=f^*c_1(L)$ となる（必要なら引き戻し被覆を良い被覆に細分する）。

## 4. 完全列を読み解く：像と核

[層コホモロジーの長完全列](../../AG/AG3-08/index.md#thm-ag3-08-long-exact)は加群の層の短完全列に対する定理である。指数完全列の三つの層も整数の定数環層上の加群とみなせる（$\mathcal O_M^\times$ では群の加法を関数の積、整数倍を整数乗で表す）。例えば $E(mf)=E(f)^m$ なので写像 $E$ もこの加群構造を保つ。したがって[解析的指数完全列の長完全列](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)が得られ、各写像の像が次の核に等しい。特に $H^1(M,\mathcal O_M^\times)$ をPicard群で読み替え、次の部分を得る。

$$
H^1(M,\underline{\mathbb Z})\xrightarrow{\iota_1}
H^1(M,\mathcal O_M)\xrightarrow{E_1}
\operatorname{Pic}_{\mathrm{hol}}(M)
$$

$$
\xrightarrow{c_1}H^2(M;\mathbb Z)
\xrightarrow{\iota_2}H^2(M,\mathcal O_M).
$$

連結準同型とは、余輪を直前の層のコチェインに局所的に持ち上げ、その微分を核の層の余輪として読む写像である。ここでは $g_{ij}$ を $\ell_{ij}$ へ持ち上げ、$\delta\ell=n$ を取るので、上の $c_1$ はまさにこの連結準同型になる。持ち上げ、微分、核へ戻す手順は[局所持ち上げと連結準同型](../../AG/AG3-08/index.md#prop-ag3-08-connecting-cech)の証明と同じであるが、ここではアフィンスキームの仮定を適用せず、[解析的指数完全列](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)の連結準同型の同定を用いる。

ある整数類が線束から来るかどうかという問いと、その線束が一意に決まるかどうかという問いは、完全列の別々の箇所に現れる。

<a id="prop-hcp2-obstruction-fibers"></a>

<!-- formal-statement-start -->
> **命題（第一Chern類の存在障害と逆像）**
> 複素多様体 $M$ 上の解析的指数完全列の誘導写像を $\iota_1,\iota_2,E_1,c_1$ とする。次はアーベル群の短完全列である。
>
$$
0\to H^1(M,\mathcal O_M)/\operatorname{im}\iota_1
\xrightarrow{\ \bar E_1\ }\operatorname{Pic}_{\mathrm{hol}}(M)
\xrightarrow{\ c_1\ }\ker\iota_2\to0.
$$
>
> 特に整数類 $\alpha\in H^2(M;\mathbb Z)$ が正則線束の第一Chern類であることと $\iota_2(\alpha)=0$ は同値である。逆像が空でないなら、逆像全体は任意の一つの逆像に $\ker c_1$ の元をテンソル積したものとなる。
<!-- formal-statement-end -->

### 証明の見取り図

完全列の中央の核を求めるだけでなく、その核をどの商群で表すかを確認する。右端の条件で存在を判定し、二つの逆像の差（束のテンソル積と双対）で一意性を測る。

<!-- proof-start -->
### 証明

[指数完全列](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)を上の三箇所で読むと

$$
\ker E_1=\operatorname{im}\iota_1,\qquad
\ker c_1=\operatorname{im}E_1,\qquad
\operatorname{im}c_1=\ker\iota_2.
$$

$\bar E_1([a])=E_1(a)$ と置く。$a'=a+\iota_1(b)$ なら $E_1(a')=E_1(a)E_1(\iota_1(b))=E_1(a)$ なので商上で定義できる。$\bar E_1([a])$ が単位元なら $a\in\ker E_1=\operatorname{im}\iota_1$、従って $[a]=0$ であり単射である。像は $\operatorname{im}E_1=\ker c_1$。最後の等式から、$c_1$ の終域を $\ker\iota_2$ に制限すれば全射となる。これで短完全列を得る。

$\alpha$ が右端の核に入るとき、$c_1(L_0)=\alpha$ となる $L_0$ が存在する。$c_1(L)=\alpha$ なら加法性から

$$
c_1(L\otimes L_0^\vee)=\alpha-\alpha=0.
$$

よって $K=L\otimes L_0^\vee$ は $\ker c_1$ に属し $L\simeq L_0\otimes K$。逆に $K\in\ker c_1$ なら $c_1(L_0\otimes K)=\alpha+0=\alpha$。さらに $L_0\otimes K\simeq L_0\otimes K'$ なら $L_0^\vee$ をテンソル積して $K\simeq K'$ を得る。
<!-- proof-end -->

### 4.1 三つの判定

- $H^1(M,\mathcal O_M)=0$ なら $c_1$ は単射。
- $H^2(M,\mathcal O_M)=0$ なら $c_1$ は全射。
- $\alpha$ がtorsion（ある正整数 $m$ で $m\alpha=0$）なら、$\iota_2(\alpha)=0$。実際、$m\iota_2(\alpha)=\iota_2(m\alpha)=0$ であり、$H^2(M,\mathcal O_M)$ は複素ベクトル空間なので $m$ で割れる。

従ってtorsion類はすべて線束から来るが、実係数化すると非零のtorsionと零を区別できない。一方、第一Chern類が零でも正則に自明とは限らない。[複素トーラスの正則非自明な滑らか自明束](../../CAG/CAG1-10/index.md#prop-cag1-10-flat-torus)がその例である。

## 5. 射影直線で符号と正規化を決める

$M=\mathbb{CP}^1$ の二つのチャート $U_S=\{S\ne0\}$、$U_T=\{T\ne0\}$ に $z=T/S$、$w=S/T$ を置く。重なりで $w=1/z$。線束 $L$ がこの二つのチャート上で正則枠を持ち、$e_T=e_S g(z)$ とする。

複素向きは $z=x+iy$ の実座標 $(x,y)$ の順序で定める。この向きでの基本類（[複素射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)で用いた向き）を $[M]\in H_2(M;\mathbb Z)$ と書き、$\langle c_1(L),[M]\rangle$ は整数コホモロジー類を基本類に評価する第一Chern数である。

円周 $|z|=1$ を反時計回りに回ったとき、非零の複素数 $g(z)$ を $g(z)/|g(z)|$ に正規化すると円周上のループになる。その[円周ループの巻き数](../../../幾何系/ATOP/ATOP6/index.md#def-atop6-winding-number)は、原点の周りを正味何周するかを表す。経路上で複素対数を連続に持ち上げると実部は始点と終点で一致するため、その差を $2\pi i$ で割った値は位相的な持上げの端点差と一致する。全円周に単一の対数があるとは仮定しない。

具体的に $e^{b(t)}=g(e^{it})$ となる連続な持ち上げ $b(t)$ を区間 $[0,2\pi]$ 上で選ぶと、局所対数と定数だけ異なるため滑らかであり、

$$
b'(t)=\frac{g'(e^{it})}{g(e^{it})}ie^{it}.
$$

ここで $b'$ は実変数 $t$、$g'$ は複素変数 $z$ についての微分である。よって[円周ループの巻き数](../../../幾何系/ATOP/ATOP6/index.md#def-atop6-winding-number)は $(b(2\pi)-b(0))/(2\pi i)$、すなわち $g'/g$ の円周積分を $2\pi i$ で割った値となる。

<a id="prop-hcp2-winding"></a>

<!-- formal-statement-start -->
> **命題（射影直線の遷移関数によるChern数）**
> $\mathbb{CP}^1$ 上の正則線束 $L$ が標準チャート $S\ne0,T\ne0$ で正則枠 $e_S,e_T$ を持ち、$z=T/S$ の座標で $e_T=e_Sg(z)$ とする。このとき複素向きでの第一Chern数は
>
$$
\langle c_1(L),[\mathbb{CP}^1]\rangle
=\frac{1}{2\pi i}\int_{|z|=1}\frac{g'(z)}{g(z)}\,dz
$$
>
> である。積分路は $z$ 座標で反時計回りとする。
<!-- formal-statement-end -->

### 証明の見取り図

二つの閉円板の共通境界にStokesの定理を適用し、局所曲率の積分を枠の変換項に変える。どちらの円板の境界向きかを明示すると、正負が決まる。

<!-- proof-start -->
### 証明

正則線束 $L$ に滑らかな正値Hermite計量を選ぶ（局所の正値計量を分割の1で足し合わせられる）。各枠で接続 $D$ を $De_j=e_j a_j$ と表す1形式を $a_j$、[曲率](../../../幾何系/CM/CM2-11/index.md#def-cm2-11-curvature)を $F=D^2$ とする。

[正則線束のChern接続](../../../幾何系/CM/CM2-10/index.md#prop-cm2-10-line-formula)の変換則をこの枠で確かめる。積の微分で

$$
D(e_Sg)=e_S(a_Sg+dg)
$$

となる。[曲率の局所公式](../../../幾何系/CM/CM2-11/index.md#prop-cm2-11-curvature-local)は階数1では $a_j\wedge a_j=0$ によって $F|_{U_j}=da_j$ となる。従って

$$
a_T=a_S+g^{-1}dg,\qquad F|_{U_j}=da_j.
$$

$D_S=\{|z|\le1\}$、$D_T=\{|w|\le1\}$ と置く。これらは内部が重ならない円板で全体を覆う。複素向きで $\partial D_S$ は $z$ 座標の反時計回り、$\partial D_T$ は $w$ 座標の反時計回りだが $w=1/z$ により $z$ 座標では時計回りとなる。よって[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を各円板上の滑らかな1形式（複素係数は実部・虚部ごと）に適用して

$$
\begin{aligned}
\int_M F
&=\int_{D_S}da_S+\int_{D_T}da_T\\
&=\int_{|z|=1}a_S-\int_{|z|=1}a_T\\
&=-\int_{|z|=1}g^{-1}dg.
\end{aligned}
$$

[第一Chern形式は整数類の実像を表す定理](../../../幾何系/KAH/KAH1-12/index.md#thm-kah1-12-integrality)によって

$$
\begin{aligned}
\langle c_1(L),[M]\rangle
&=\frac{i}{2\pi}\int_M F\\
&=-\frac{i}{2\pi}\int_{|z|=1}g^{-1}dg\\
&=\frac1{2\pi i}\int_{|z|=1}\frac{g'(z)}{g(z)}\,dz.
\end{aligned}
$$

最後に $-i=1/i$ と正則性 $dg=g'(z)dz$ を用いた。整数係数類の評価はその実像の評価と同じ数である。これで主張を得る。
<!-- proof-end -->

### 5.1 $\mathcal O(d)$ の計算と分類

[CAG1-10で確認した解析化後の遷移関数](../../CAG/CAG1-10/index.md#prop-cag1-10-divisor)では、$\mathcal O(d)$ の枠は $e_T=z^d e_S$ を満たす。任意の整数 $d$ で重なり上 $z\ne0$ だから $g=z^d$ は正則かつ零を持たない。

ここで $d$ は整数の指数であり、外微分ではない。導関数と対数微分は

$$
g'(z)=dz^{d-1},\qquad
\frac{g'(z)}{g(z)}=\frac{d}{z}
$$

となる。従って[射影直線の遷移関数によるChern数](#prop-hcp2-winding)に代入すると

$$
\langle c_1(\mathcal O(d)),[M]\rangle
=\frac{d}{2\pi i}\int_0^{2\pi}i\,dt=d.
$$

特に普遍線束 $\mathcal O(-1)$ は $-1$、その双対 $\mathcal O(1)$ は $+1$ である。[複素射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)により $H^2(M;\mathbb Z)=\mathbb Z h$、ここで $h$ は点の双対類で $\langle h,[M]\rangle=1$。従って $c_1(\mathcal O(d))=dh$ となる。

この場合には第一Chern類が分類を完結させる。[射影直線の層コホモロジー](../../AG/AG3-08/index.md#thm-ag3-08-p1-cohomology)と[GAGAのコホモロジー比較](../../CAG/CAG1-05/index.md#thm-cag1-05-gaga-cohomology)を $k=\mathbb C,d=0$ の射影直線の構造層に適用すると $H^1(M,\mathcal O_M)=H^2(M,\mathcal O_M)=0$。よって[第一Chern類の存在障害と逆像](#prop-hcp2-obstruction-fibers)から $c_1$ は同型である。[射影GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)と[代数的な射影直線のPicard群](../../AG/AG2-07/index.md#thm-ag2-07-p1-picard)で得た分類と一致した。

二枚だけの被覆では相異なる三添字の交叉が存在しないが、それを理由に $c_1=0$ としてはならない。二重重なりは $\mathbb C^\times$ であり、$z^d$ は $d\ne0$ のとき重なり全体で正則対数を持たない。指数完全列の局所持ち上げはさらに細分した被覆で行う必要がある。

## 6. 演習

### Level A

<a id="ex-hcp2-a1"></a>

#### HCP2-A1 核と局所持ち上げ

- Level: A

$U=\{|z|<1/2\}$ で $g(z)=3(1+z)$ とする。$E(\ell)=g$ を満たす正則関数を一つ求め、任意の他の解との差を求めよ。

<!-- solution-start -->
### 詳細解答

$1+z$ は零点を持たず、$|z|<1/2$ では $\log(1+z)$ の級数が局所一様収束する。従って

$$
\ell(z)=\frac{\log3+\sum_{m=1}^\infty(-1)^{m+1}z^m/m}{2\pi i}
$$

は正則であり、指数を取ると $E(\ell)=3(1+z)$。他の解 $\ell'$ について $E(\ell'-\ell)=E(\ell')/E(\ell)=1$ なので、[指数完全列](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)の核の計算から $\ell'-\ell$ は局所定数の整数である。$U$ は連結だから一つの整数 $k$ に等しい。逆に任意の $k\in\mathbb Z$ に対し $E(\ell+k)=E(\ell)$ となる。
<!-- solution-end -->

<a id="ex-hcp2-a2"></a>

#### HCP2-A2 大域対数の障害

- Level: A

$\mathbb C^\times$ 上の $g(z)=z^{-3}$ は大域的に $E(\ell)=g$ と書けるか。閉曲線積分で判定せよ。

<!-- solution-start -->
### 詳細解答

存在を仮定すると、$z$ について微分して $2\pi i\ell'E(\ell)=g'$ を得る。$g=E(\ell)\ne0$ で割れば $2\pi i\ell'=g'/g=-3/z$。$z=e^{it}$、$0\le t\le2\pi$ とおくと左辺の積分は $2\pi i(\ell(1)-\ell(1))=0$、右辺は

$$
-3\int_0^{2\pi}\frac{ie^{it}}{e^{it}}\,dt=-6\pi i
$$

となる。矛盾するので大域対数は存在しない。各点では $g$ が非零だから第2節の局所構成は可能であり、層の全射性と矛盾しない。
<!-- solution-end -->

<a id="ex-hcp2-a3"></a>

#### HCP2-A3 対数を変えるときの整数余境界

- Level: A

ある三重重なりで正規化対数が $\ell_{12}=2/5$、$\ell_{23}=4/5$、$\ell_{13}=1/5$ である。整数2-余輪の値を求めよ。$\ell_{23}$ に $-2$、$\ell_{13}$ に $1$ を加えると何が変わるか。

<!-- solution-start -->
### 詳細解答

第3節の式から $n_{123}=4/5-1/5+2/5=1$。指数を取れば $E(n_{123})=1$ なので余輪条件と両立する。対数の変更を $k_{12}=0,k_{23}=-2,k_{13}=1$ と書くと

$$
(\delta k)_{123}=-2-1+0=-3,\qquad n'_{123}=1-3=-2.
$$

実際、変更後の三項和は $-6/5-6/5+2/5=-2$。値は変わるが整数余境界の差なので、同じ操作を被覆上のコチェインとして行ったときコホモロジー類は変わらない。
<!-- solution-end -->

<a id="ex-hcp2-a4"></a>

#### HCP2-A4 テンソル積と双対のChern数

- Level: A

$\mathbb{CP}^1$ 上で $L=\mathcal O(-2)$、$K=\mathcal O(5)$ とする。$L\otimes K^\vee$ の遷移関数と第一Chern数を求めよ。

<!-- solution-start -->
### 詳細解答

[テンソル積と双対の遷移則](../../CAG/CAG1-10/index.md#prop-cag1-10-tensor)から $g_L=z^{-2}$、$g_{K^\vee}=(z^5)^{-1}=z^{-5}$ なので積は $z^{-7}$。[射影直線の遷移関数によるChern数](#prop-hcp2-winding)へ代入すると

$$
\frac1{2\pi i}\int_{|z|=1}\frac{-7}{z}\,dz=-7.
$$

[整数第一Chern類の局所構成](../../../幾何系/KAH/KAH1-12/index.md#def-kah1-12-integral-first-chern)を用いた第3節の加法性で $-2-5=-7$ と計算しても一致する。
<!-- solution-end -->

### Level B

<a id="ex-hcp2-b1"></a>

#### HCP2-B1 四重重なりと枠の変更

- Level: B

良い被覆上の正則線束の正規化対数 $\ell_{ij}$ に対し、$n=\delta\ell$ とする。四重重なりで $\delta n=0$ を示せ。枠を $e_i'=e_i E(a_i)$ と変更すると整数余輪の類が変わらないことも示せ。

<!-- solution-start -->
### 詳細解答

四重重なりで

$$
\begin{aligned}
(\delta n)_{1234}
&=(\ell_{34}-\ell_{24}+\ell_{23})
-(\ell_{34}-\ell_{14}+\ell_{13})\\
&\quad+(\ell_{24}-\ell_{14}+\ell_{12})
-(\ell_{23}-\ell_{13}+\ell_{12})=0.
\end{aligned}
$$

枠変更後は $e'_j=e'_iE(-a_i)g_{ij}E(a_j)$ だから、$\ell_{ij}+a_j-a_i$ が対数になる。別の選択も許せば $\ell'_{ij}=\ell_{ij}+a_j-a_i+k_{ij}$。三重重なりで

$$
n'_{ijk}-n_{ijk}=(a_k-a_j)-(a_k-a_i)
+(a_j-a_i)+k_{jk}-k_{ik}+k_{ij}=\delta k.
$$

整数1-コチェインの余境界しか加わらず、[整数係数の第一Chern類](../../../幾何系/KAH/KAH1-12/index.md#def-kah1-12-integral-first-chern)は不変である。
<!-- solution-end -->

<a id="ex-hcp2-b2"></a>

#### HCP2-B2 存在と一意性は別の条件

- Level: B

複素多様体 $M$ について $H^1(M,\mathcal O_M)=0$ とする。整数類 $\alpha$ が $\iota_2(\alpha)=0$ を満たすとき、第一Chern類が $\alpha$ となる正則線束の同型類がちょうど一つ存在することを示せ。また $H^2(M,\mathcal O_M)=0$ だけからは同じ一意性が従わない理由を述べよ。

<!-- solution-start -->
### 詳細解答

[第一Chern類の存在障害と逆像](#prop-hcp2-obstruction-fibers)で $\operatorname{im}c_1=\ker\iota_2$ なので、条件を満たす $\alpha$ には少なくとも一つの逆像 $L$ がある。二つの逆像 $L,L'$ を取ると $c_1(L'\otimes L^\vee)=\alpha-\alpha=0$。仮定により $H^1(M,\mathcal O_M)/\operatorname{im}\iota_1=0$ だから $\ker c_1=0$。従って $L'\otimes L^\vee$ は自明束で $L'\simeq L$。

$H^2(M,\mathcal O_M)=0$ だけなら右側の核が整数二次群の全体となるため全射性は出るが、左側の商群が零とは限らない。例えば[複素トーラスの正則非自明な滑らか自明束](../../CAG/CAG1-10/index.md#prop-cag1-10-flat-torus)と自明束は異なる逆像を与える。実際、複素次元1のこのトーラスには[曲線上のDolbeault解消](../../CAG/CAG1-12/index.md#prop-cag1-12-dolbeault-resolution) $0\to\mathcal O_M\to\mathcal A^{0,0}_M\to\mathcal A^{0,1}_M\to0$ がある。[細層の非巡回性](../../CAG/CAG1-12/index.md#lem-cag1-12-fine-acyclic)から $H^1(M,\mathcal A^{0,1}_M)=H^2(M,\mathcal A^{0,0}_M)=0$ であり、[長完全列](../../AG/AG3-08/index.md#thm-ag3-08-long-exact)のこれらの間に挟まれた $H^2(M,\mathcal O_M)$ も零となる。従ってこの例は全射だが単射ではない。
<!-- solution-end -->

<a id="ex-hcp2-b3"></a>

#### HCP2-B3 正規化係数と非単項式の遷移

- Level: B

$\mathbb{CP}^1$ の二チャートの重なりで $g(z)=z^4e^{z+1/z}$ として正則線束を貼り合わせる。第一Chern数を求め、その束が $\mathcal O(4)$ と同型であることを枠変更で示せ。

<!-- solution-start -->
### 詳細解答

$z\ne0$ で両因子は正則かつ非零であり、逆向きの遷移を $1/g$ とすれば[正則線束の貼り合わせ](../../../幾何系/CM/CM2-06/index.md#thm-cm2-06-gluing)の条件を満たす。[射影直線の遷移関数によるChern数](#prop-hcp2-winding)に必要な対数微分は

$$
\frac{g'}g=\frac4z+1-\frac1{z^2}.
$$

積と合成関数の微分で

$$
g'=4z^3e^{z+1/z}+z^4e^{z+1/z}(1-z^{-2}).
$$

これを $g\ne0$ で割った式である。後ろ二項は $\mathbb C^\times$ 上の一価正則関数 $z+1/z$ の導関数なので、$z=e^{it}$ と置けば被積分関数は $e^{it}+e^{-it}$ の $t$ に関する導関数になる。よってその積分は

$$
[e^{it}+e^{-it}]_{t=0}^{2\pi}=2-2=0.
$$

第一項の積分は $8\pi i$ だから、$2\pi i$ で割ると4である。

[枠変更の遷移則](../../../幾何系/CM/CM2-06/index.md#prop-cm2-06-frame-change)に従って $u_S=e^z$、$u_T=e^{-w}$ とする。どちらも各チャート全体で正則かつ非零。$w=1/z$ を用いると

$$
u_S^{-1}g u_T=e^{-z}z^4e^{z+1/z}e^{-1/z}=z^4.
$$

従って変更後の枠の遷移は $\mathcal O(4)$ の遷移に一致する。第一Chern数の計算と実際の同型構成の双方を確認した。
<!-- solution-end -->

### Level C

<a id="ex-hcp2-c1"></a>

#### HCP2-C1 整数類・曲率・逆像の情報を分離する

- Level: C

複素多様体 $M$ で整数二次群が $\mathbb Z u\oplus(\mathbb Z/3\mathbb Z)v$ と表され、$H^2(M,\mathcal O_M)$ は一次元複素ベクトル空間とする。$\iota_2(u)=a\ne0$ と仮定する。これは完全列を読むための仮定付き模型であり、特定の多様体の実在を仮定しない。

1. $m u+n v$ が正則線束から来る条件を求めよ。
2. $c_1(L)=v$ となる束を取ったとき、$L^{\otimes 3}$ と $L^{\otimes 2}$ の第一Chern類を求めよ。
3. $c_1(L)$ の実係数像と、$L^{\otimes 3}$ が正則自明かどうかについて分かることを述べよ。

<!-- solution-start -->
### 詳細解答

1. $3v=0$ だから $3\iota_2(v)=\iota_2(3v)=0$。複素ベクトル空間には非零のtorsionがないので $\iota_2(v)=0$。従って

$$
\iota_2(m u+n v)=ma.
$$

$a\ne0$ より $ma=0$ は $m=0$ と同値。[第一Chern類の存在障害と逆像](#prop-hcp2-obstruction-fibers)を適用すると、正則線束から来るのは $0,v,2v$ の三つの整数類である。

2. 第一Chern類の加法性を二度使うと

$$
c_1(L^{\otimes3})=3v=0,\qquad
c_1(L^{\otimes2})=2v\ne0.
$$

$v$ の位数がちょうど3だから後者は非零である。従って $L$ と $L^{\otimes2}$ は正則自明ではない。

3. 係数の写像で $v$ の実像 $v_{\mathbb R}$ は $3v_{\mathbb R}=0$ を満たす。実コホモロジーは実ベクトル空間なので $v_{\mathbb R}=0$。よって[第一Chern形式の整数類との比較](../../../幾何系/KAH/KAH1-12/index.md#thm-kah1-12-integrality)によれば任意のHermite計量で曲率の正規化したde Rham類は零である（曲率そのものが零とは限らない）。$L^{\otimes3}$ は $\ker c_1$ に属するが、その核は $H^1(M,\mathcal O_M)/\operatorname{im}\iota_1$ であり、この模型では零と仮定していない。従って正則自明性までは結論できない。
<!-- solution-end -->

## 7. 次講への接続

整数二次類 $\alpha$ の存在判定は $\iota_2(\alpha)=0$ という条件に変わった。次講ではコンパクトKähler多様体上でこの写像をHodge分解の $(0,2)$ 成分への射影として理解し、実構造による共役性と組み合わせる。さらに射影多様体では[GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)が正則線束を代数的線束へ戻す橋になる。

本講で証明したのは線束の存在障害とChern数の計算であり、一般のHodge類が代数的サイクルで表されるという主張はまだ用いていない。
