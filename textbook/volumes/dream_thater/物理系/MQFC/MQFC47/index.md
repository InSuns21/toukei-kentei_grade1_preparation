# MQFC47 局所共変性とOPEの入口

前提講座：[MQFC34 局所反項](../MQFC34/index.md)、[MQFC38 自由場の積](../MQFC38/index.md)、[MQFC39 時間順序積](../MQFC39/index.md)、[MQFC42 処方変更](../MQFC42/index.md)、[MQFC46 異常](../MQFC46/index.md)、[MICA11 自由場と正値性](../../../解析系/MICA/MICA11/index.md)、[MICA12 局所Hadamard式](../../../解析系/MICA/MICA12/index.md)、[MICA13 Hadamard条件](../../../解析系/MICA/MICA13/index.md)、[MICA14 対角制限](../../../解析系/MICA/MICA14/index.md)、[MICA15 応力テンソル](../../../解析系/MICA/MICA15/index.md)。

これまでは一つの二点分布を選んで収縮を計算し、時間順序積の発散を局所反項で扱った。しかし曲がった時空には一般に真空を選ぶための時間並進対称性がない。そこで、二点分布の選択を変えても同じ代数を表示できること、局所観測量の処方が時空の埋め込みと整合すること、二つの場が近づくときに現れる特異係数と局所観測量を分離できることを順に調べる。

時空は境界のない滑らかな、向きと時間向きを持つ4次元大域的双曲Lorentz時空 $(M,g)$ とし、計量符号は $(-,+,+,+)$、実スカラー場の作用素は $P=-\Box_g+m^2+\xi R$ とする。$R$ はスカラー曲率、$m\ge0$ と $\xi\in\mathbb R$ は背景を移しても固定する。体積測度を $d\mu_g$ と書く。第1節の代数計算は形式変数 $\hbar$ を保持し、第3節の自由場の具体計算では $\hbar=1$ の規格化を用いる。

本講の自由場の正値状態は、[正値状態](../../../解析系/MICA/MICA11/index.md#def-mica11-positive-state) の意味で用いる。すなわち、単位元を1へ送る線形汎関数 $\omega$ で、場の代数の任意の元 $F$ に対し $\omega(F^*F)\ge0$ を満たすものを指す。形式変数を含む代数の表示変更ではまず係数ごとの線形汎関数として扱い、正値性の具体例は $\hbar=1$ の自由場で確認する。

## 1. 二点分布を変えても積を移し替えられる

同じ自由場の二点分布を選ぶ。試験関数は滑らかでコンパクト支持を持ち、$W(f,h)=W(f\otimes h)$ は二変数の分布を試験関数の積へ作用させた値である。

[二点分布の四条件](../../../解析系/MICA/MICA11/index.md#def-mica11-two-point-conditions) に従い、正値性・双解性・交換子条件・Hermite性を満たすものとし、さらに [Hadamard波面集合条件](../../../解析系/MICA/MICA13/index.md#def-mica13-wfsc) を課す。

以下の $W,W'$ はこの条件を満たす同じ $P$ と交換子を持つ二点分布である。[Hadamard二点分布の差の滑らかさ](../../../解析系/MICA/MICA13/index.md#prop-mica13-smooth-difference) により $d=W'-W$ は滑らかである。

交換子条件を引くと $d(x,y)=d(y,x)$、Hermite性を引くと $\overline{d(x,y)}=d(y,x)$ となるから $d$ は実対称である。双解条件も引き算でき、$P_xd=P_yd=0$ である。

[自由場のスター積](../MQFC38/index.md#def-mqfc38-star) では、線形観測量 $X=\phi(f)$ と $Y=\phi(h)$ の積は $XY+\hbar W(f,h)$ だった。新しい表示では $XY+\hbar W'(f,h)$ となる。差は $\hbar d(f,h)$ だから、線形観測量を変えず、二次式の定数項を変換する写像を探せばよい。

円筒多項式とは、有限個の試験関数 $f_i$ に対する $X_i=\phi(f_i)$ の多項式である。まず場の配置 $\varphi\in C^\infty(M,\mathbb R)$ に対し $\phi(f)(\varphi)=\int_M f\varphi\,d\mu_g$ とする（まだ場の方程式を課さない）。

実試験関数の線形包の基底 $f_1,\ldots,f_N$ を選び、複素試験関数は実部・虚部に分けて複素係数の多項式で扱う。独立な $X_i$ は時空座標ではなく場の平均値を表す。$\partial_{X_i}$ は他の平均値を固定した多項式の偏微分である。

滑らかな差も二点分布と同じように試験関数へ作用させる。具体的には

$$
d(f_i,f_j)=\int_{M\times M}d(x,y)f_i(x)f_j(y)\,d\mu_g(x)d\mu_g(y).
$$

この値を $d_{ij}$ とし、二階微分を作る。差 $d$ 自体の正値性は必要なく、以下の計算には実対称性を用いる。多項式の次数は二階微分のたびに2下がるため、指数の計算は有限回で終わる。形式冪級数では $\hbar$ の各次数に寄与する項だけを足し、収束は仮定しない。例えば $F=\sum_{q\ge0}\hbar^q F_q$ なら、$A_d F$ の $\hbar^p$ の係数は

$$
\sum_{n=0}^{p}\frac{1}{n!}B_d^n F_{p-n}
$$

であり、有限和で定まる。

<a id="def-mqfc47-normal-order-change"></a>

<!-- formal-statement-start -->
> **定義（滑らかな収縮差による表示変更写像）**
> 同じ自由実スカラー場のHadamard二点分布 $W,W'$ を取り、実対称な滑らかな差を $d=W'-W$ とする。円筒多項式 $F=F(X_1,\ldots,X_N)$ に対し

$$
B_d=\frac12\sum_{i,j=1}^N d_{ij}\partial_{X_i}\partial_{X_j},
\qquad A_d F=\sum_{n\ge0}\frac{\hbar^n}{n!}B_d^nF
$$

> とする。$d_{ij}=d(f_i,f_j)$ であり、和は各多項式について有限である。形式冪級数へは係数ごとに延長する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mqfc47-normal-order-change -->
### 直接例：二次式と三次式

**定義の確認**：一つの実試験関数 $f$ に対し $X=\phi(f)$、$d(f,f)=a$ とする。$B_d=(a/2)\partial_X^2$ なので

$$
B_dX=0,\quad B_dX^2=a,\quad B_dX^3=3aX.
$$

さらに $B_d a=B_d(3aX)=0$。よって

$$
A_dX=X,\quad
A_dX^2=X^2+\hbar a,\quad
A_dX^3=X^3+3\hbar aX
$$

となる。二階微分の係数 $1/2$ が二次式の二通りの微分を打ち消す。

座標の選択によらないことは、次のように確認できる。二つの表示に使う実試験関数を合わせた線形包の基底を $g_j$ とし、$Y_j=\phi(g_j)$ とする。$f_i=\sum_j L_{ij}g_j$ なら場の平均値の線形性により $X_i=\sum_j L_{ij}Y_j$ である。連鎖律を二回適用すると

$$
\begin{aligned}
\partial_{Y_j}F(X(Y))&=\sum_i L_{ij}\partial_{X_i}F,\\
\partial_{Y_k}\partial_{Y_j}F(X(Y))
&=\sum_{i,\ell}L_{ij}L_{\ell k}
\partial_{X_\ell}\partial_{X_i}F.
\end{aligned}
$$

$L_{ij}$ は定数である。従って $Y$ 表示での二階微分の係数は

$$
\sum_{j,k}L_{ij}d(g_j,g_k)L_{\ell k}
=d(f_i,f_\ell)
$$

となり、$X$ 表示の作用と一致する。同一の線形包の基底間では $L$ は可逆であり、より大きな線形包や冗長な表示でもこの計算で一致する。

基底に対応する平均値は独立である。実際、$\Gamma_{ij}=\int_M g_i g_j\,d\mu_g$ として、試験関数同士の内積を並べたGram行列を作る。実非零列ベクトル $z$ に対し、基底の線形独立性から $\sum_i z_i g_i$ は零関数でないので

$$
z^\mathsf T\Gamma z
=\int_M\left(\sum_i z_i g_i\right)^2d\mu_g>0.
$$

従って $\Gamma z=0$ なら $z=0$ であり、正方行列 $\Gamma$ は可逆である。配置 $\varphi=\sum_j b_jg_j$ を選べば $Y_i=\sum_j\Gamma_{ij}b_j$ なので、任意の平均値ベクトル $Y$ は $b=\Gamma^{-1}Y$ により実現できる。
<!-- definition-example-end -->

<a id="thm-mqfc47-star-intertwiner"></a>

<!-- formal-statement-start -->
> **定理（滑らかな収縮差とスター積の同型）**
> 同じ自由実スカラー場のHadamard二点分布 $W,W'$ に対し、$d=W'-W$ とする。円筒多項式の形式冪級数上で

$$
A_d(F\star_W G)=(A_dF)\star_{W'}(A_dG)
$$

> が成立する。$A_d$ は単位元と複素共役を保ち、逆は $A_{-d}$ である。第三の同じ場のHadamard二点分布 $W''$ に対し $A_{W''-W'}A_{W'-W}=A_{W''-W}$ となる。
<!-- formal-statement-end -->

### 証明の見取り図

二階微分を積へ作用させると、左因子の内部、右因子の内部、二因子をまたぐ収縮の三種に分かれる。最後の収縮だけが $W$ を $W+d$ へ変える。

<!-- proof-start -->
### 証明

両多項式に含まれる実試験関数の線形包の共通基底を選ぶ。$X,Y$ はその平均値の二つの独立なコピーであり、$F\otimes G$ は $F(X)G(Y)$ を表す。$\mu H=H(X,X)$ と置き、二因子間の微分を

$$
C_K=\sum_{i,j}K(f_i,f_j)\partial_{X_i}\partial_{Y_j}
$$

と書く。$K$ は二変数の分布を表し、ここでは $W,d,W'=W+d$ を代入する。[自由場のスター積](../MQFC38/index.md#def-mqfc38-star) を有限座標で展開すると $F\star_W G=\mu e^{\hbar C_W}(F\otimes G)$ となる。ここで $W_{ij}=W(f_i,f_j)$、$F_{ik}=\partial_{X_i}\partial_{X_k}F$、$G_{jl}=\partial_{Y_j}\partial_{Y_l}G$ と書く。例えば

$$
C_W^2(F\otimes G)=
\sum_{i,j,k,l}W_{ij}W_{kl}F_{ik}(X)G_{jl}(Y).
$$

一般の $n$ でも各微分が第一・第二因子に一つずつ作用するため元の式と一致する。

連鎖律により $\partial_{X_i}(\mu H)=\mu(\partial_{X_i}+\partial_{Y_i})H$。これを二回適用して

$$
B_d\mu=\mu(B_d^X+B_d^Y+C_d)
$$

を得る。実際、展開した交差項は

$$
\frac12\sum_{i,j}d_{ij}
(\partial_{X_i}\partial_{Y_j}+\partial_{Y_i}\partial_{X_j})
=C_d
$$

である。第二項で $i,j$ を交換し、$d_{ij}=d_{ji}$ と偏微分の交換を使うと係数1になる。この恒等式を繰り返し指数へ代入する。全ての作用素が定数係数偏微分なので互いに交換し、

$$
\begin{aligned}
A_d(F\star_W G)
&=\mu e^{\hbar(B_d^X+B_d^Y+C_d)}
 e^{\hbar C_W}(F\otimes G)\\
&=\mu e^{\hbar C_{W+d}}
 (e^{\hbar B_d^X}F\otimes e^{\hbar B_d^Y}G).
\end{aligned}
$$

$W+d=W'$ を代入すれば主張の等式となる。$B_{-d}=-B_d$、$B_{d+e}=B_d+B_e$ であり、同じく定数係数で交換するので指数の積から逆と合成の式が従う。$B_d1=0$ なので単位元を保ち、係数 $d_{ij}$ が実であるため複素共役とも交換する。
<!-- proof-end -->

例えば $X^2\star_W X=X^3+2\hbar W(f,f)X$ に $A_d$ を作用させると $X^3+\hbar(3a+2W(f,f))X$ になる。他方 $(X^2+\hbar a)\star_{W'}X=X^3+\hbar(2W'(f,f)+a)X$ であり、$W'=W+d$ を入れれば一致する。

ここで変えたのは代数の表示である。物理状態を固定して表示だけ変えるなら、期待値を与える線形汎関数も逆写像で移す。元の状態を $\omega$ とすれば新表示では $\omega\circ A_{-d}$ であり、$(\omega\circ A_{-d})(A_d F)=\omega(F)$。

場の方程式を課す場合も、双解性から

$$
d(Pf,h)=W(Pf,h)=W'(Pf,h)=0
$$

である。第二引数についても同様に零である。従って$\phi(Pf)$ を収縮相手に選んだ項は零になり、それ以外の項には $\phi(Pf)$ が因子として残る。従ってこれらの線形場で生成されるイデアルは積と表示変更で保たれ、$\phi(Pf)=0$ とする商へ写像を移せる。

一方、物理状態そのものを変えれば、[Wick平方の状態間差](../../../解析系/MICA/MICA14/index.md#prop-mica14-state-difference) は共通の減算処方に対して $d(x,x)$ になる。これら二種類の変更を混同しない。

## 2. 曲がった時空の局所共変な処方

局所観測量は、同じ幾何学を持つ領域を別の大きな時空へ埋め込んでも整合してほしい。[応力テンソル期待値の局所共変性](../../../解析系/MICA/MICA15/index.md#def-mica15-local-covariance) で扱った条件を、今度は場の代数と時間順序積に対して用いる。

時空間の写像 $\chi:M\to N$（$N$ の計量を $g_N$ と書く）は向き・時間向きを保つ等長埋め込みで、像が開かつ因果的凸（像の二点を結ぶ因果曲線が像の中にとどまる）であるものに限る。これにより大きな時空での因果伝播を像の内部へ制限しても余計な因果関係を導入しない。試験関数 $\chi_* f$ は像上で $f\circ\chi^{-1}$、像の外で零とする。コンパクト支持が開いた像の内部にあるので滑らかである。

各背景に単位元を持つ観測量の代数 $\mathcal A(M)$ を対応させ、埋め込みに対応する単位元を保つ単射代数準同型 $\alpha_\chi$ がある設定を取る。例えば線形場では $\alpha_\chi(\phi_M(f))=\phi_N(\chi_*f)$ が必要であり、写像の合成は代数写像の合成と対応する。自由場の抽象代数を前提とし、全時空についての存在定理はここでは証明しない。

<a id="def-mqfc47-covariant-time"></a>

<!-- formal-statement-start -->
> **定義（時間順序処方の埋め込み整合性）**
> 上の時空と代数の対応を取り、同じ種類の局所場の挿入 $F_1,\ldots,F_n$ が各時空で定まるとする。処方 $T_{n,M}$ が許容される全ての埋め込み $\chi:M\to N$ に対し

$$
\alpha_\chi T_{n,M}(F_1,\ldots,F_n)
=T_{n,N}(\alpha_\chi F_1,\ldots,\alpha_\chi F_n)
$$

> を満たすことを時間順序処方の局所共変性の条件とする。両辺は挿入を試験関数で平均した観測量として比較する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mqfc47-covariant-time -->
### 直接例：Minkowski時空の平行移動

**定義の確認**：$\chi(x)=x+b$ とし、真空の時間順序核を $D(x-y)$ とする。
円筒多項式上の $\alpha_\chi$ は各線形変数 $\phi(f)$ を $\phi(\chi_*f)$ に置き換える写像とする。逆平行移動による逆写像が存在し、真空の二点分布 $W_0(x-y)$ も平行移動不変なので、スター積の全収縮が保存される。

像は全時空であり、平行移動の微分は恒等写像なので計量・向き・時間向きを保存し、像の開性と因果的凸性も成立する。[円筒多項式の時間順序積](../MQFC39/index.md#def-mqfc39-time-product) から $T_2(\phi(f),\phi(h))=\phi(f)\phi(h)+\hbar D(f,h)1$。平行移動後の核の作用は、二変数を $x=u+b,y=v+b$ と置き直すと

$$
D(\chi_*f,\chi_*h)=D(f,h)
$$

となる。これは分布への作用でも試験関数の平行移動に対する不変性そのものである。従って両辺は $\phi(\chi_*f)\phi(\chi_*h)+\hbar D(f,h)1$ に等しく、線形挿入の二因子について条件を確認できた。同じ核の不変性を [円筒多項式の時間順序積](../MQFC39/index.md#def-mqfc39-time-product) の各収縮へ適用すれば円筒多項式の二因子全体でも一致する。ここで確認したのは平行移動に対する二因子の式であり、任意の許容埋め込みと任意の挿入数で成立することは別に示す必要がある。
<!-- definition-example-end -->

一般の時空で二点分布を選ぶことと、全埋め込みに対して時間順序積を整合させることは別の問題である。任意に選んだ各時空の状態が互いに引き戻しで一致するとは限らない。第1節の写像は表示の比較に使えるが、それだけで局所共変な処方の存在を証明したことにはならない。

### 対角上の有限な処方変更

[局所二次挿入の非対角収縮](../MQFC39/index.md#prop-mqfc39-local-quadratic) では時間順序核の二乗が現れた。4次元の平坦時空で差変数のスケーリング次数4を保つ延長は、[局所反項の自由度](../MQFC34/index.md#thm-mqfc34-counterterm-freedom) によって定数倍のデルタだけ異なり得る。曲がった時空では対角 $\{(x,x):x\in M\}$ がこの原点に相当する。対角分布 $\delta_{\mathrm{diag},g}$（二変数のうち同一点の値だけを積分する分布）の試験関数 $u(x,y)$ への作用を $\int_M u(x,x)d\mu_g(x)$ とする。例えば $u=f\otimes h$ なら $\int_M fh\,d\mu_g$ である。

次は、曲がった時空でも具体的に構成できる有限反項である。これは反項の全分類ではない。

<a id="prop-mqfc47-covariant-contact"></a>

<!-- formal-statement-start -->
> **命題（局所幾何係数を持つ接触項の共変性）**
> 各時空で滑らかなスカラー $c_g$ が全ての許容埋め込みについて $c_g=c_{g_N}\circ\chi$ を満たすとする。二つの局所挿入の試験関数 $f,h$ に対する単位元比例の項

$$
K_M(f,h)=\int_M c_g fh\,d\mu_g\,1_M
$$

> は対角に支持を持ち、$K_M(f,h)=0$ となるのは特に両者の台が交わらない場合である。また

$$
\alpha_\chi K_M(f,h)=K_N(\chi_*f,\chi_*h)
$$

> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

積 $fh$ が同じ点だけを使うことが局所性に対応し、等長性が体積測度と係数を保存することが共変性に対応する。

<!-- proof-start -->
### 証明

二変数の試験関数への作用を $\int_M c_g(x)u(x,x)d\mu_g(x)$ とすれば、対角を避けた台を持つ $u$ は $u(x,x)=0$ なので作用は零である。特に $f,h$ の台が交わらないと $f(x)h(x)=0$ である。

右辺の積分は移した試験関数の台が $\chi(M)$ 内にあるため

$$
K_N(\chi_*f,\chi_*h)
=\int_{\chi(M)} c_{g_N}(y) f(\chi^{-1}y)
 h(\chi^{-1}y)d\mu_{g_N}(y)\,1_N.
$$

$y=\chi(x)$ と変数を置く。局所座標で $J$ を $\chi$ のJacobian行列（成分 $J^a{}_b=\partial y^a/\partial x^b$）とすると、等長性は $g(x)=J^{\mathsf T}g_N(\chi(x))J$ である。従って

$$
\sqrt{|\det g(x)|}=|\det J|\sqrt{|\det g_N(\chi(x))|}.
$$

これは座標体積の変数変換係数と一致するので、$\chi^*d\mu_{g_N}=d\mu_g$ となる。この関係を使うと

$$
K_N(\chi_*f,\chi_*h)
=\int_M c_{g_N}(\chi(x))fh\,d\mu_g\,1_N.
$$

係数の仮定と $\alpha_\chi(1_M)=1_N$ を代入すれば左辺となる。
<!-- proof-end -->

例えば $c_g$ を普遍的な定数にすれば二線核の臨界次数の有限反項と同じ型になる。より一般には $R$ も等長埋め込みで保存されるので、$c_g=a m^2+bR$ のような係数もこの命題の仮定を満たす。

ただし、どの係数が許されるかは対象となる観測量の次元などにもよる。4次元で長さの次元を $L$ とするとスカラー場は $L^{-1}$、$\phi^2$ は $L^{-2}$、対角デルタは差変数に対して $L^{-4}$ である。

したがって二つの $\phi^2$ の積に加えるデルタ項の係数は次元0が必要で、$am^2+bR$ をそのままその係数に用いることはできない。一方、Wick平方単独の有限変更 $(am^2+bR)1$ には適切な次元がある。

時間順序積に接触項を加えても対角外は同じであり、[接触項の共変性](#prop-mqfc47-covariant-contact) から埋め込みとの整合性も保存される。ただし因果分解の全次数、ユニタリ性、場の方程式、スケーリング、量子Ward恒等式は別の条件である。[最初の異常と反項の障害](../MQFC46/index.md#thm-mqfc46-obstruction) の考え方と同じく、局所な項なら何でも許されるわけではない。

曲がった時空で構成を行うには、Hadamard波面条件、対角外での分布積の存在、対角への延長とその局所共変な選択、重なりでの整合が必要である。既習の [マイクロ因果条件による収縮の存在](../MQFC38/index.md#prop-mqfc38-microcausal-contraction) は分布積の存在に関わる一段階である。全次数の局所共変な時間順序積の存在・分類はこの具体的な接触項の証明よりも強い結果である。

## 3. 二つの場が近づくと何が残るか

次に演算子積展開（operator product expansion, OPE）の入口を考える。離れた二点の場の積を、一点に置かれた局所場と、その間隔に依存する係数との和で近似したい。場は作用素値分布であるから、点ごとの作用素ノルムのTaylor展開を仮定するのではなく、どの行列要素でどの剰余を評価するかを指定する。

4次元Minkowski時空の質量零自由スカラー場で、真空の二点分布 $W_0$ を用いる。[質量零の正周波数二点分布](../../../解析系/MICA/MICA12/index.md#prop-mica12-massless-boundary) では、等時刻で空間距離 $r>0$ の点の世界関数は $\sigma=r^2/2$ となる。光円錐から離れているので境界値は通常の関数となり、$W_0=1/(8\pi^2\sigma)=1/(4\pi^2r^2)$ である。真空の正規積の双局所量を、分布として

$$
N(x,y)=\phi(x)\phi(y)-W_0(x,y)1
$$

と書く。以下では期待値や行列要素（例えば状態での期待値や二つのベクトル間の行列要素）を取った後で $N$ が対角近傍の滑らかな関数になる場合に限定する。その関数の対角値を真空Wick平方 $\Phi_2(x)$ の対応する行列要素とする。生の場の積をそのまま対角へ代入するのではなく、[点分離によるWick平方期待値](../../../解析系/MICA/MICA14/index.md#def-mica14-wick-square) と同じく減算を先に行う。

例えば滑らかな実古典解 $v$ による真空の変位状態を作ると、場の期待値は $v$、二点分布は $W_0+v\otimes v$ になる。次の計算でこの主張を確認する。

変位は場を $\phi(f)+\ell_v(f)1$ に移す写像で、$\ell_v(f)=\int_M vf\,d\mu_g$ である。[滑らかな双解による二点量の変更](../../../解析系/MICA/MICA11/index.md#prop-mica11-smooth-shift) と同じく、部分積分から $\ell_v(Pf)=\ell_{Pv}(f)=0$ となり、実 $v$ のため共役を保ち、定数項は全ての場と可換なので交換子も保つ。

この写像を $\beta_v$ と書くと、逆は $\beta_{-v}$ であり、真空状態 $\omega_0$ と合成した $\omega_v=\omega_0\circ\beta_v$ は

$$
\omega_v(1)=1,\qquad
\omega_v(F^*F)=\omega_0(\beta_v(F)^*\beta_v(F))\ge0
$$

を満たす。真空の一線形場の期待値は零なので、変位後の二点量は

$$
\begin{aligned}
\omega_v(\phi(f)\phi(h))
&=\omega_0\big((\phi(f)+\ell_v(f)1)(\phi(h)+\ell_v(h)1)\big)\\
&=W_0(f,h)+\ell_v(f)\ell_v(h).
\end{aligned}
$$

従って $N$ の期待値は滑らかな関数 $v(x)v(y)$ であり、以下の短距離展開の仮定を満たす。

以下で $\rho$ はこのような分布型の行列要素を表す線形汎関数であり、点ごとの式は分布に作用させた後で滑らかな領域の値を取ったものである。

$\partial_{e,y}=\sum_{i=1}^3e^i\partial/\partial y^i$ は $x$ と $y$ の時間座標を固定した第2変数の方向微分である。$\partial_e$ は一変数の場に対する同方向の微分で、上付きの $j$ は反復回数を表す。

<a id="def-mqfc47-spacelike-ope"></a>

<!-- formal-statement-start -->
> **定義（等時刻の行列要素での短距離展開）**
> Minkowski時空の点 $x$ と空間単位ベクトル $e$（時間成分0）を固定し、$y=x+re$、$r>0$ とする。双局所量 $B(x,y)$ と局所場 $O_j(x)$ の指定された行列要素 $\rho$ がこの空間的分離で評価できるとする。非負整数 $k$ に対し、係数 $C_j(r,e)$ による次数 $k$ の短距離展開とは、各指定された $\rho$ に対して

$$
\rho(B(x,x+re))-\sum_j C_j(r,e)\rho(O_j(x))
=O(r^{k+1})
$$

> となる有限和をいう。右辺は各 $\rho,x,e$ を固定し、ある定数と十分小さな正の $r$ に対する絶対値評価である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mqfc47-spacelike-ope -->
### 直接例：古典解の変位

**定義の確認**：実定数 $a,b$ に対して $v(t,\mathbf x)=a+b x^1$ と置く。$P=\partial_t^2-\sum_{i=1}^3\partial_{x^i}^2$ の各二階微分は零なので $Pv=0$ であり、滑らかな実解である。$x=0$、$e$ を第1空間軸の正方向とすれば $\rho(N(0,re))=a(a+br)$。

$O_0=\Phi_2$、$O_1$ を $\phi(x)\partial_1\phi(x)$ の真空正規積（第2変数を微分した $N$ の滑らかな行列要素の対角値）とする。局所場の期待値はそれぞれ $a^2,ab$ であり、係数を $C_0=1,C_1=r$ と選べば

$$
C_0\rho(O_0(0))+C_1\rho(O_1(0))
=a^2+rab=\rho(N(0,re)).
$$

剰余零は $O(r^2)$ を満たす。生の積ではさらに $1/(4\pi^2r^2)$ が必要になる。
<!-- definition-example-end -->

<a id="thm-mqfc47-free-ope"></a>

<!-- formal-statement-start -->
> **定理（質量零自由場の二点短距離展開）**
> 上の4次元質量零自由スカラー場について、$\rho$ は場の積の行列要素が分布として定まり、$\rho(1)$ が有限で、$N(x,y)$ の行列要素が対角近傍で滑らかである線形汎関数とする。$O_j(x)$ は $\phi(x)(\partial_e^j\phi)(x)$ の真空正規積で、行列要素は $\partial_{e,y}^j\rho(N(x,y))$ の対角値で与える。任意の非負整数 $k$ に対して

$$
\rho(\phi(x)\phi(x+re))
=\frac{\rho(1)}{4\pi^2r^2}
+\sum_{j=0}^k\frac{r^j}{j!}\rho(O_j(x))
+O(r^{k+1})
$$

> が $r\downarrow0$ で成立する。$O_0=\Phi_2$ である。
<!-- formal-statement-end -->

### 証明の見取り図

特異な真空二点分布は最初に正確に分離する。残った滑らかな関数にだけ一変数のTaylor展開を使い、その導関数を局所正規積へ対応させる。

<!-- proof-start -->
### 証明

$x,e$ を固定し、$u(s)=\rho(N(x,x+se))$ と置く。仮定から $u$ は零の近傍で滑らかである。$u'(s)=du/ds$ と書くと、$y=x+se$ の連鎖律から

$$
u'(s)=\sum_{i=1}^3 e^i
\left.\frac{\partial}{\partial y^i}\rho(N(x,y))\right|_{y=x+se}.
$$

$e^i$ は定数なので、これを $j$ 回繰り返せば $u^{(j)}(s)=\left.\partial_{e,y}^j\rho(N(x,y))\right|_{y=x+se}$ となる。従って $u^{(j)}(0)=\rho(O_j(x))$ である。Taylorの積分剰余を展開点0、評価点 $r$ に適用して

$$
u(r)=\sum_{j=0}^k\frac{r^j}{j!}u^{(j)}(0)
+\frac{1}{k!}\int_0^r(r-s)^k u^{(k+1)}(s)\,ds.
$$

固定した十分小さな $r_0>0$ で $M_{k+1}=\sup_{0\le s\le r_0}|u^{(k+1)}(s)|$ は有限である。積分剰余の絶対値は

$$
\frac{M_{k+1}}{k!}\int_0^r(r-s)^k ds
=\frac{M_{k+1}r^{k+1}}{(k+1)!}
$$

以下である。一方 $N$ の式を移項すれば $\rho(\phi(x)\phi(y))=W_0(x,y)\rho(1)+u(r)$。等時刻空間的分離で $W_0(x,x+re)=1/(4\pi^2r^2)$ を入れると目的の式になる。
<!-- proof-end -->

係数 $1/(4\pi^2r^2)$ は状態によらない特異性を表し、状態の情報は $\rho(O_j)$ に入る。例えば正規化された変位状態で $v(x)=a$、$\partial_e v(x)=b$ なら最初の正則項は $a^2$、次は $rab$ である。曲がった時空では共通特異部として [局所Hadamard parametrix](../../../解析系/MICA/MICA12/index.md#def-mica12-local-parametrix) を用いる。適切な凸正規近傍で測地線に沿う展開を選び、[滑らかな余りへの微分と対角制限](../../../解析系/MICA/MICA14/index.md#prop-mica14-differential-restriction) を行う。特異係数には幾何学的な情報も現れ、平坦時空の $1/r^2$ をそのまま全時空へ持ち込めない。

具体的には、同じ背景のHadamard状態の二点分布を $W_\omega$、共通の [全次数の局所Hadamard式](../../../解析系/MICA/MICA12/index.md#def-mica12-local-parametrix) を $H=H_{\ell,\infty}$ として $F_\omega=W_\omega-H$ と置く。局所Hadamard形を仮定し、[減算後の対角余り](../../../解析系/MICA/MICA14/index.md#def-mica14-subtracted-remainder) が滑らかになる選択を用いる。有限次の切断だけから滑らかさは従わない。

凸正規近傍の中で、点 $x$ から単位空間的ベクトル $e$ に沿う測地線 $\gamma(s)=\exp_x(se)$ を取り、$s=0$ で $\gamma(0)=x$ とする。$F_\omega$ は滑らかだから $u(s)=F_\omega(x,\gamma(s))$ は滑らかである。

$\nabla_a^{(y)}$ は第2変数の共変微分であり、スカラー関数の一次微分では座標偏微分に等しい。$\gamma'(0)=e$ であり、添字 $a=0,1,2,3$ の和を取る連鎖律から

$$
u'(0)=e^a(\nabla^{(y)}_a F_\omega)(x,x).
$$

従ってTaylorの一次剰余評価を $u$ に適用すれば、空間的分離で

$$
\begin{aligned}
W_\omega(x,\gamma(r))
={}&H(x,\gamma(r))+F_\omega(x,x)\\
&+r e^a(\nabla^{(y)}_aF_\omega)(x,x)+O(r^2).
\end{aligned}
$$

$H$ は同じ幾何と同じ尺度を用いて選ぶ。ここで $F_\omega(x,x)$ は [点分離によるWick平方期待値](../../../解析系/MICA/MICA14/index.md#def-mica14-wick-square) である。別状態との差を取れば $H$ は厳密に消え、一次係数も滑らかな差の微分になる。この式は局所的な期待値の展開であり、近傍をつないだ大域的な時間順序処方の構成とは区別する。

また局所場の基底を変えれば係数も変わる。例えば $\Phi'_2=\Phi_2+c1$ なら

$$
\frac{1}{4\pi^2r^2}1+\Phi_2
=\left(\frac{1}{4\pi^2r^2}-c\right)1+\Phi'_2.
$$

このように積全体を変えずに係数と局所場の間で有限な項を移せる。相互作用場の一般のOPEでは多点の分布的漸近条件、局所共変性、整合条件および摂動次数の管理が必要になる。上の等時刻展開はそのうち自由場で実際に計算できる範囲であり、一般の相互作用場のOPEの存在や収束を保証するものではない。

## 4. 演習

<a id="ex-mqfc47-a01"></a>

### MQFC47-A1 表示変更の四次式
- Level: A

実試験関数 $f$ に対し $X=\phi(f)$、$d(f,f)=a$ とする。$A_d X^4$ を求めよ。

<!-- solution-start -->
[表示変更写像](#def-mqfc47-normal-order-change) から $B_d=(a/2)\partial_X^2$。従って $B_dX^4=6aX^2$、$B_d^2X^4=6a^2$、$B_d^3X^4=0$ である。指数の零次、一次、二次だけを足すと

$$
A_d X^4=X^4+6\hbar aX^2+3\hbar^2a^2.
$$
<!-- solution-end -->

<a id="ex-mqfc47-a02"></a>

### MQFC47-A2 二変数の交差項
- Level: A

線形独立な実試験関数 $f,h$ に対し $X=\phi(f),Y=\phi(h)$ とし、$d(f,f)=a,d(h,h)=b,d(f,h)=c$ とする。$A_d(XY)$ と $A_d(X^2Y)$ を求めよ。

<!-- solution-start -->
$f,h$ は線形独立なので、第1節の基底と平均値の対応により $X,Y$ を独立な変数として微分できる。[表示変更写像](#def-mqfc47-normal-order-change) の定義と実対称性 $d(h,f)=d(f,h)=c$ により

$$
B_d=\frac a2\partial_X^2+c\partial_X\partial_Y+\frac b2\partial_Y^2.
$$

$XY$ の純二階微分は零、混合微分は1だから $B_d(XY)=c$。$X^2Y$ の純 $X$ 二階微分は $2Y$、混合微分は $2X$、純 $Y$ 二階微分は零なので $B_d(X^2Y)=aY+2cX$。この先は二階微分が零となる。よって [表示変更写像](#def-mqfc47-normal-order-change) の式から

$$
A_d(XY)=XY+\hbar c,
\quad A_d(X^2Y)=X^2Y+\hbar(aY+2cX).
$$
<!-- solution-end -->

<a id="ex-mqfc47-a03"></a>

### MQFC47-A3 状態差と処方差
- Level: A

同じ場のHadamard二点分布が $W'=W+v\otimes v$ を満たすとする。$v$ は滑らかな実解（$Pv=0$）である。共通の減算処方のWick平方期待値差を求め、処方だけを $c(x)1$ ずらす場合と区別せよ。

<!-- solution-start -->
[Wick平方の状態間差](../../../解析系/MICA/MICA14/index.md#prop-mica14-state-difference) から差は $d(x,x)=v(x)^2$。同じ減算項が両辺から消えるからである。処方自体を $\Phi'_2=\Phi_2+c1$ と変えるなら各正規化状態で期待値が $c(x)$ 増える。二状態の差を取ると同じ $c(x)$ が相殺し、状態間差はなお $v(x)^2$ である。
<!-- solution-end -->

<a id="ex-mqfc47-a04"></a>

### MQFC47-A4 接触項の支持と次元
- Level: A

二つの質量次元2（長さ次元 $L^{-2}$）の局所場の積に対し $K_M(f,h)=\int_M c_g fh\,d\mu_g\,1$ を加える。台が互いに素なら何が起こるか。$c_g$ が定数の場合と $R$ の場合の次元を比べよ。

<!-- solution-start -->
[接触項の共変性](#prop-mqfc47-covariant-contact) の支持の確認通り $fh=0$ なので積分は零である。局所積は $L^{-4}$、デルタも $L^{-4}$ である。よって係数が無次元定数なら全体が $L^{-4}$ となる。$R$ は $L^{-2}$ なので $R\delta_{\mathrm{diag},g}$ は $L^{-6}$ となり、別の次元を持つ係数なしにはこの積の次元と合わない。
<!-- solution-end -->

<a id="ex-mqfc47-b01"></a>

### MQFC47-B1 四次の積を両表示で比較する
- Level: B

一つの実試験関数で $w=W(f,f)$、$a=d(f,f)$ と置く。$A_d(X^2\star_W X^2)$ と $(A_dX^2)\star_{W'}(A_dX^2)$ を展開し比較せよ。

<!-- solution-start -->
[自由場のスター積](../MQFC38/index.md#def-mqfc38-star) で $X^2$ の一次微分は $2X$、二次微分は2、三次以上は零である。従って

$$
X^2\star_W X^2
=X^4+\hbar w(2X)^2+\frac{\hbar^2}{2}w^2\,2^2.
$$

[四次式の表示変更](#ex-mqfc47-a01) と [二次式の計算](#def-mqfc47-normal-order-change) を使って

$$
A_d(X^2\star_W X^2)
=X^4+\hbar(6a+4w)X^2
+\hbar^2(3a^2+4wa+2w^2).
$$

他方 $A_dX^2=X^2+\hbar a$、$W'(f,f)=w+a$。一次・二次微分は元の $X^2$ と同じだから

$$
\begin{aligned}
&(X^2+\hbar a)\star_{W'}(X^2+\hbar a)\\
&=(X^2+\hbar a)^2+4\hbar(w+a)X^2
+2\hbar^2(w+a)^2.
\end{aligned}
$$

一次係数は $2a+4(w+a)=6a+4w$、二次係数は $a^2+2(w^2+2wa+a^2)=3a^2+4wa+2w^2$。全項が一致し、[スター積の同型](#thm-mqfc47-star-intertwiner) の具体例となる。
<!-- solution-end -->

<a id="ex-mqfc47-b02"></a>

### MQFC47-B2 時間順序核の滑らかな変更
- Level: B

円筒多項式の対称時間順序核 $D$ を $D+d$ に変える。$d$ は第1節の実対称な差とする。$T_{2,D}$ を核 $D$ で定める二因子の時間順序積とする。その式を使い、$A_d T_{2,D}(F,G)=T_{2,D+d}(A_dF,A_dG)$ を示せ。また、この計算が局所二次挿入の対角延長の一意性を意味しない理由を述べよ。

<!-- solution-start -->
[円筒多項式の時間順序積](../MQFC39/index.md#def-mqfc39-time-product) は $\mu e^{\hbar C_D}(F\otimes G)$ である。ここで第1節の二因子間の微分 $C_K$ に $K=D$ を入れ、$X,Y$ は共通基底の平均値の独立な二つのコピー、$\mu$ は両者を同一視する代入である。[スター積の同型](#thm-mqfc47-star-intertwiner) の証明で用いた二階微分の積則は $D$ に依存しないので $B_d\mu=\mu(B_d^X+B_d^Y+C_d)$。指数化し、定数係数微分が交換することを用いると

$$
A_d T_{2,D}(F,G)
=\mu e^{\hbar C_{D+d}}
(e^{\hbar B_d^X}F\otimes e^{\hbar B_d^Y}G).
$$

これは新しい時間順序積の式そのものである。円筒多項式では試験関数が滑らかで、各収縮が存在する。局所二次挿入では [非対角収縮](../MQFC39/index.md#prop-mqfc39-local-quadratic) に $D^2$ の延長が現れる。平坦な質量零模型でスケーリング次数4を保つ延長が一つ存在すれば、[局所反項の自由度](../MQFC34/index.md#thm-mqfc34-counterterm-freedom) により定数倍のデルタを加えても対角外は不変だから、円筒多項式上の恒等式だけではその延長の有限自由度を決められない。
<!-- solution-end -->

<a id="ex-mqfc47-b03"></a>

### MQFC47-B3 曲率係数と埋め込み
- Level: B

$S_M(f)=\int_M(am^2+bR_g)f\,d\mu_g\,1_M$ とする。$a,b$ は全背景で同じ実定数である。許容埋め込みで $S_N(\chi_*f)=\alpha_\chi S_M(f)$ を示せ。背景ごとに任意の数 $a_M$ を選ぶと何が壊れ得るか。

<!-- solution-start -->
等長埋め込みでは $R_{g_N}\circ\chi=R_g$ である。質量 $m$ も固定されている。像外で $\chi_*f=0$ なので $y=\chi(x)$ と置くと

$$
S_N(\chi_*f)
=\int_M(am^2+bR_{g_N}(\chi(x)))f(x)
\,d\mu_g(x)\,1_N.
$$

係数の保存と $\alpha_\chi(1_M)=1_N$ を入れると $\alpha_\chi S_M(f)$ に一致する。これは [局所幾何係数の接触項](#prop-mqfc47-covariant-contact) と同じ変数変換である。$a_M$ が背景ごとに異なると両辺の差は $m^2(a_N-a_M)\int_M f\,d\mu_g\,1_N$。$m>0$、$a_N\ne a_M$、積分が非零なら整合性が破れる。局所的な形でも全背景で係数を整合させなければならない。
<!-- solution-end -->

<a id="ex-mqfc47-b04"></a>

### MQFC47-B4 二次までのOPE
- Level: B

質量零の古典解 $v(t,\mathbf x)=a+b x^1+c((x^1)^2+t^2)$ による変位真空を考える。$x=0$、$e$ は第1空間軸。$v$ が波動方程式を満たすことを確認し、二点積の期待値を $r^2$ まで展開せよ。

<!-- solution-start -->
$P=-\Box=\partial_t^2-\sum_i\partial_i^2$ である。$\partial_t^2v=2c$、$\partial_1^2v=2c$、他の空間二階微分は零なので $Pv=0$。変位状態の滑らかな余りは $v(x)v(y)$ である。$v(0)=a$、$\partial_ev(0)=b$、$\partial_e^2v(0)=2c$ だから [二点短距離展開](#thm-mqfc47-free-ope) の各局所項は $a^2,rab,(r^2/2)(2ac)$ となる。従って

$$
\rho(\phi(0)\phi(re))
=\frac1{4\pi^2r^2}+a^2+abr+acr^2.
$$

$y=re$ では実際に $v(0)v(re)=a(a+br+cr^2)$ なので剰余は零である。
<!-- solution-end -->

<a id="ex-mqfc47-c01"></a>

### MQFC47-C1 表示、状態、短距離係数を区別する
- Level: C

質量零自由場で変位真空を考え、変位解を定数 $v=a$ とする。$W'=W_0+a^2$ とする。

1. 共通の減算処方で真空と変位真空のWick平方の差を求めよ。
2. 表示を $W_0$ から $W'$ へ変えたとき $X^2$ の写像を求めよ。ただし $\int f\,d^4x=I$、$X=\phi(f)$ とし、代数では $\hbar$ を保持する。
3. $\hbar=1$ とし、$\Phi'_2=\Phi_2+\lambda1$ へ局所場を変えたとき、二点積の短距離係数と変位状態の期待値を求めよ。
4. これらから時間順序核の二乗の対角延長が一意に決まるか。

<!-- solution-start -->
(1) $a$ は定数なので $Pa=0$。変位は場の方程式を保ち、二点分布差は滑らかな $a^2$ である。[Wick平方の状態間差](../../../解析系/MICA/MICA14/index.md#prop-mica14-state-difference) により差は $a^2$。真空減算なら真空で零、変位真空で $a^2$ となる。

(2) $d(f,f)=\int\int a^2f(x)f(y)d^4x\,d^4y=a^2 I^2$。従って [表示変更写像](#def-mqfc47-normal-order-change) の二階微分を $X^2$ に作用させると $B_d X^2=a^2I^2$、次は零である。

$$
A_dX^2=X^2+\hbar a^2I^2.
$$

これは代数表示の変更であり、物理状態を変えた期待値差ではない。

(3) [二点短距離展開](#thm-mqfc47-free-ope) の $k=0$ では単位元係数は $1/(4\pi^2r^2)$、Wick平方係数は1。$\Phi_2=\Phi'_2-\lambda1$ を入れると単位元係数は $1/(4\pi^2r^2)-\lambda$ に変わる。変位真空の新しいWick平方期待値は $a^2+\lambda$ なので足し合わせると

$$
\left(\frac1{4\pi^2r^2}-\lambda\right)
+(a^2+\lambda)=\frac1{4\pi^2r^2}+a^2.
$$

変位が定数なので余りは零である。

(4) 一意には決まらない。[非対角収縮](../MQFC39/index.md#prop-mqfc39-local-quadratic) と [局所反項の自由度](../MQFC34/index.md#thm-mqfc34-counterterm-freedom) から、平坦な質量零模型でスケーリング次数4を保つ延長が存在するとき、そのような延長の差は $c\delta^{(4)}$ である。等時刻の分離 $r>0$ ではこの項の支持に触れないため、(3) の全ての値が一致しても $c$ は決定できない。別の正規化条件が必要である。
<!-- solution-end -->

## 5. まとめと次講への接続

滑らかな収縮差は代数の表示変更を与え、局所共変性は各背景での処方の整合性を要求する。OPEでは短距離の特異係数と局所場の行列要素を分け、剰余を明示した展開を扱った。これらは形式摂動論を曲がった時空へ拡張する基盤だが、相互作用を含む正値Hilbert空間や非摂動的な質量ギャップの存在とは別の問題である。次講では非摂動的構成と形式摂動的構成の成果と条件を比較する。

参考文献：R. Brunetti, K. Fredenhagen, [Microlocal Analysis and Interacting Quantum Field Theories](https://arxiv.org/abs/math-ph/9903028)；S. Hollands, R. M. Wald, [Local Wick Polynomials and Time Ordered Products of Quantum Fields in Curved Spacetime](https://arxiv.org/abs/gr-qc/0103074)；S. Hollands, R. M. Wald, [Axiomatic quantum field theory in curved spacetime](https://arxiv.org/abs/0803.2003)。
