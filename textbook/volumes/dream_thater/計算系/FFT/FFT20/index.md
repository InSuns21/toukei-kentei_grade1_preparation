# FFT20 住所の二分とクエリ積によるFourier核の構成

[同時スペクトル修復](../FFT19/index.md#thm-fft19-simultaneous-repair) は共通の座標系で対角化される作用素の積を、一括入力に対して少ない段数で実行する。本講からは、その積から目標とする [有限可換群のFourier変換](../FFT2/index.md#def-fft2-group-fourier) を取り出せるように作用素を設計する。

各クエリが一つの専用方向と共通の補助方向を持つように住所を分ける。補助方向にも入力データが入る。積の行列成分を有限和で求めると、入力と出力の位相因子を除いてFourier行列が現れる。

## 1. 配列の住所と周波数

素数 $\ell$、複素 [原始 $\ell$ 乗根](../FFT1/index.md#def-fft1-primitive-root) $\zeta=\exp(2\pi i/\ell)$ を固定し、係数環を $R_\ell=\mathbb Z[1/\ell,\zeta]$ とする。住所の桁は有限体 $\mathbb F_\ell=\mathbb Z/\ell\mathbb Z$ の元であり、指数の加減乗算もこの体で行う。$\zeta^u$ は $u$ の整数代表を指数にする。代表を $\ell$ の倍数だけ変えても $\zeta^\ell=1$ により値は変わらない。住所の有限体と配列の値の係数環は別物である。

正整数 $f,D$ と整数 $m\ge2$ を選ぶ。各半分に専用軸を $m$ 本、補助軸を $D-1$ 本置き、全軸数を

$$
d=m+D-1,\qquad A=2d
$$

とする。各軸は $f$ 桁を持つ。住所を桁の列ごとに読むと、入力住所は $(x,y)$ であり、各列 $c=1,\ldots,f$ に二つの $d$ 次元ベクトル $x_c,y_c$ がある。

$$
x=(x_{c,i})_{c,i},\qquad y=(y_{c,i})_{c,i}.
$$

ここで $1\le i\le d$ である。添字 $i\le m$ が専用軸、$i>m$ が補助軸を表す。各配列の長さは $N=\ell^{Af}$ である。

行と列の住所はともに、半分ごとに $(c,i)$ の辞書式順序で桁を並べ、最後の桁が最も速く変わる順に取る。入力住所 $(x,y)$ と周波数住所 $(X,Z)$ は同じ添字集合を使う。

例えば $\ell=2,m=3,D=2,f=1$ なら、住所は

$$
(x_1,x_2,x_3,x_4;\ y_1,y_2,y_3,y_4).
$$

各桁が0または1なので256個の住所があり、$x_4,y_4$ は補助軸である。補助軸の値を0に固定した部分配列だけを処理するのではない。256個すべての住所に独立な入力値がある。

1桁の行列を $D_\ell=(\zeta^{uv})_{u,v\in\mathbb F_\ell}$ とする。行列の行が出力、列が入力である。[文字表のKronecker積表示](../FFT2/index.md#thm-fft2-character-table-product) に対応する正符号の変換を

$$
\mathcal S=D_\ell^{\otimes Af}
$$

と書く。ここで $D_\ell^{\otimes Af}$ は $Af$ 個の行列のKronecker積である。各因子の行・列の桁を組にして成分を掛けるため、$N$ 次の行列になる。入力配列 $u$ の周波数住所 $(X,Z)$ における値は

$$
(\mathcal S u)_{X,Z}
=\sum_{x,y}\zeta^{\sum_c(x_c\cdot X_c+y_c\cdot Z_c)}u_{x,y}.
$$

内積記号は有限体上の成分積の和である。例えば $x_c\cdot X_c=\sum_{i=1}^d x_{c,i}X_{c,i}$ であり、複素共役は取らない。$\sum_{x,y}$ は入力住所全体を、$\sum_{X,Z}$ は周波数住所全体を走る和を表す。

この変換の逆を係数環上でも使える理由を確認する。[有限可換群の文字の直交性と反転](../FFT2/index.md#thm-fft2-group-inversion) の有限和は、今回は複素数の部分環 $R_\ell$ の中にある。

$$
\sum_{X\in\mathbb F_\ell}\zeta^{bX}
=\begin{cases}\ell&b=0,\\0&b\ne0.\end{cases}
$$

$b\ne0$ なら $X\mapsto bX$ は有限体の全元を一度ずつ走る。和は $1+\zeta+\cdots+\zeta^{\ell-1}=0$ である。最後の等式は複素数上の幾何級数の式から得た恒等式であり、そのまま $R_\ell$ で成立する。

符号を反転した変換行列を $\mathcal S_-$ と書く。例えば積 $\mathcal S_-\mathcal S$ の行 $(s,t)$、列 $(x,y)$ の成分は

$$
\prod_{c=1}^f\prod_{i=1}^d
\left(\sum_{X\in\mathbb F_\ell}\zeta^{(x_{c,i}-s_{c,i})X}\right)
\left(\sum_{Z\in\mathbb F_\ell}\zeta^{(y_{c,i}-t_{c,i})Z}\right).
$$

全桁が一致すれば $\ell^{2df}=N$、一つでも異なれば0である。逆順の積でも同じ直交和が現れる。従って $\mathcal S_-\mathcal S=\mathcal S\mathcal S_-=NI$ となる。$N^{-1}\in R_\ell$ なので

$$
(\mathcal S^{-1}v)_{s,t}
=\ell^{-Af}\sum_{X,Z}
 \zeta^{-\sum_c(s_c\cdot X_c+t_c\cdot Z_c)}v_{X,Z}.
$$

これらの恒等式は、単位元を保つ環準同型 $R_\ell\to B$ が指定された可換環 $B$（可換 $R_\ell$ 代数）へ係数を移しても成立する。体の上での逆行列の存在だけを使うのではなく、両側の積が恒等行列になる等式が係数変換で保たれるためである。

## 2. 専用軸と補助軸を使うクエリ

各クエリに専用軸を一つずつ与える一方、補助軸はすべてのクエリで共有する。周波数の対応する二つの桁の積を指数に使う。[共通スペクトル座標を持つクエリ系](../FFT14/index.md#def-fft14-query-system) の構成として、まず周波数ごとの倍率を指定し、その倍率を掛ける対角行列を通常の住所座標へ戻す。写像の積は右から先に作用させる合成を表す。

<a id="def-fft20-address-query"></a>

<!-- formal-statement-start -->
> **定義（専用・補助軸クエリ）**
>
> 素数 $\ell$ と複素原始 $\ell$ 乗根 $\zeta$ を取り、係数環を $R_\ell=\mathbb Z[1/\ell,\zeta]$ とする。
> 整数 $m\ge2$ と正整数 $D,f$ を取り、$d=m+D-1$ とする。配列の住所は $\mathbb F_\ell^{df}\times\mathbb F_\ell^{df}$ の元である。各半分を $f$ 列、各列を $d$ 桁で表す。
> 各桁のFourier行列を

$$
D_\ell=(\zeta^{uv})_{u,v\in\mathbb F_\ell}
$$

> とする。
> クエリ番号 $1\le j\le m$ の作用軸集合を

$$
I_j=\{j\}\cup\{m+1,\ldots,d\}
$$

> とする。$\mathcal S=D_\ell^{\otimes 2df}$ による周波数座標での倍率を

$$
q_j(X,Z)=
\zeta^{\sum_{c=1}^f\sum_{i\in I_j}X_{c,i}Z_{c,i}}
$$

> とした対角行列を $M_j$ と置く。通常の住所座標で作用する線形写像

$$
Q_j=\mathcal S^{-1}M_j\mathcal S
$$

> を専用・補助軸クエリとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-fft20-address-query -->
**定義の確認**

$\ell=2,m=3,D=2,f=1$ の住所を使い、周波数を

$$
X=(1,0,1,1),\qquad Z=(1,1,0,1)
$$

とする。作用軸集合は $I_1=\{1,4\}$、$I_2=\{2,4\}$、$I_3=\{3,4\}$ で、どれも2軸である。

法2で指数を計算すると順に $1+1=0$、$0+1=1$、$0+1=1$ となる。$\zeta=-1$ より倍率は $(1,-1,-1)$ である。

周波数住所 $\nu=(X,Z)$ だけが1で他が0の配列を $e_\nu$ とする。周波数配列 $v=\sum_\nu v_\nu e_\nu$ に対して、対角行列は

$$
M_jv=\sum_\nu q_j(\nu)v_\nu e_\nu
$$

と作用する。ここで $q_j(\nu)=q_j(X,Z)$ であり、先ほど求めた三つの値は指定した一座標での倍率である。全256座標でこの式が成り立つため $M_j$ は $R_2$ 上の線形写像である。

$\mathcal S$ は第1節で求めた逆を持ち、$Q_j$ も同じ256座標の線形写像になる。任意の入力 $u$ に対して

$$
\begin{gathered}
\mathcal S Q_j u=\mathcal S\mathcal S^{-1}M_j\mathcal S u
=M_j\mathcal S u,\\
(\mathcal S Q_j u)_\nu=q_j(\nu)(\mathcal S u)_\nu
\end{gathered}
$$

となる。従って行列で作った作用が、元のクエリ系の成分ごとの条件を満たすことを直接確認できる。

任意の周波数でも各指数を法2の代表0または1に取れるため、全周波数に対する [共通スペクトル座標を持つクエリ系](../FFT14/index.md#def-fft14-query-system) の条件を満たす。
<!-- definition-example-end -->

各クエリが作用しない軸はそのまま残る。全クエリを掛けると専用方向は一度、補助方向は $m$ 度現れる。これを同じ倍率にそろえるために $m$ の剰余を選ぶ。

<a id="prop-fft20-product-phase"></a>

<!-- formal-statement-start -->
> **命題（クエリ積の全軸位相）**
>
> [専用・補助軸クエリ](#def-fft20-address-query) を取り、さらに $m\equiv1\pmod\ell$ とする。積 $F=Q_1\cdots Q_m$ の周波数倍率は

$$
q_F(X,Z)=\zeta^{\sum_{c=1}^f X_c\cdot Z_c}.
$$

<!-- formal-statement-end -->

証明の核心は、各補助軸の指数係数 $m$ が有限体の中では1に等しいことである。

<!-- proof-start -->
### 証明

各 $Q_j$ は共通の $\mathcal S$ による対角表示を持つので、[クエリ積のスペクトル表示](../FFT14/index.md#prop-fft14-product) を適用できる。積の指数は

$$
\sum_{c=1}^f\left(
\sum_{j=1}^m X_{c,j}Z_{c,j}
+m\sum_{i=m+1}^d X_{c,i}Z_{c,i}
\right).
$$

第1項は専用軸を一つずつ数えた和で、第2項は全クエリに含まれる補助軸を $m$ 回数えた和である。$m$ の像が $\mathbb F_\ell$ で1なので、この式は $\sum_c\sum_{i=1}^d X_{c,i}Z_{c,i}$ に等しい。従って主張を得る。
<!-- proof-end -->

$D=1$ なら補助軸の和は空であり、合同条件は不要である。一方、$\ell=2,m=2,D=2,f=1$ で $X=Z=(0,0,1)$ とすると二つの倍率はともに $-1$、積は1だが全軸位相は $-1$ である。補助軸があるときには合同条件が効いている。

## 3. 一桁対の有限和

周波数の二桁を $X,Z\in\mathbb F_\ell$ とし、位相の係数を $a\in\mathbb F_\ell$ とする。$\mathbb F_\ell^\times$ は非零元の集合であり、その元 $a$ には有限体内の乗法逆元 $a^{-1}$ が存在する。

倍率 $\zeta^{aXZ}$ を掛けると通常座標のどの入力がどの出力へ寄与するかを計算する。行列の入力 $(x,y)$、出力 $(s,t)$ の成分を核と呼ぶ。まず一桁対だけを調べる。

<a id="lem-fft20-pair-kernel"></a>

<!-- formal-statement-start -->
> **補題（一桁対の位相作用の核）**
>
> 素数 $\ell$ と係数環 $R_\ell$ を取り、$a\in\mathbb F_\ell^\times$ とする。
> $\mathbb F_\ell^2$ 上の配列に対して、正符号の二軸Fourier変換を行い、周波数 $(X,Z)$ で $\zeta^{aXZ}$ を掛け、逆変換する。
> この作用の入力 $(x,y)$ から出力 $(s,t)$ への行列成分は

$$
K_a(s,t;x,y)=\ell^{-1}\zeta^{a^{-1}(x-s)(t-y)}.
$$

> 指数内の逆元は有限体 $\mathbb F_\ell$ の逆元である。
<!-- formal-statement-end -->

証明では $Z$ を先に総和する。直交和により $X$ が一点だけ残るので二重和が消える。

<!-- proof-start -->
### 証明

正符号の変換と負符号の逆変換の行列積を成分で書く。逆変換の係数は $\ell^{-2}$ であるから

$$
K_a(s,t;x,y)=
\ell^{-2}\sum_{X,Z}
\zeta^{(x-s)X+(y-t)Z+aXZ}.
$$

有限和なので和の順序を変え、$Z$ を含む項を集める。

$$
K_a=
\ell^{-2}\sum_X\zeta^{(x-s)X}
\sum_Z\zeta^{(y-t+aX)Z}.
$$

第1節で係数環上に導いた [文字の直交和](../FFT2/index.md#thm-fft2-group-inversion) より内側は $y-t+aX=0$ の場合に $\ell$、それ以外では0である。$a\ne0$ なので解は一意に

$$
X=a^{-1}(t-y)
$$

となる。この一項を残して $\ell^{-2}\ell=\ell^{-1}$ とすれば補題の式を得る。
<!-- proof-end -->

$a=0$ の場合には $X$ を解くことはできない。二つの独立な直交和を取ると

$$
\begin{gathered}
K_0(s,t;x,y)=
\ell^{-2}\left(\sum_X\zeta^{(x-s)X}\right)
\left(\sum_Z\zeta^{(y-t)Z}\right)\\
=\ell^{-2}(\ell\delta_{x,s})(\ell\delta_{y,t})
=\delta_{x,s}\delta_{y,t}
\end{gathered}
$$

となる。ここで $\delta_{p,q}$ は添字が一致するとき1、そうでなければ0である。実際、周波数倍率が1なら作用は恒等写像である。

例えば $\ell=3,a=2,x=1,y=2,s=0,t=1$ とする。$a^{-1}=2$ で、残る $X$ は $2(1-2)=1$（法3）。核は $\zeta/3$ である。有限和を直接確認すると $X=0,1,2$ に対する $Z$ の係数はそれぞれ $1,0,2$ なので、内側の和は $0,3,0$ となる。

## 4. 全軸の核から目標の行列を取り出す

配列の入力と出力で住所ごとに単元である位相を掛け、最後に住所を並べ替えるだけで有限Fourier変換が得られる。原論文ではこのような対角単元倍と置換の合成をモノミアル写像として扱う。例えば二座標の写像 $(u,v)\mapsto(-v,u)$ は、交換と第1成分の符号反転からなり、逆は $(p,q)\mapsto(q,-p)$ である。

<a id="thm-fft20-product-fourier"></a>

<!-- formal-statement-start -->
> **定理（クエリ積からのテンソル冪Fourier変換）**
>
> 素数 $\ell$ と係数環 $R_\ell$、[専用・補助軸クエリ](#def-fft20-address-query) の住所配置を取り、$m\equiv1\pmod\ell$ とする。
> $F=Q_1\cdots Q_m$ と置く。対角写像 $L$、半分交換 $P$ を

$$
(Lu)_{x,y}=\zeta^{-\sum_c x_c\cdot y_c}u_{x,y},
\qquad (Pu)_{s,t}=u_{t,s}
$$

> と定める。このとき $N=\ell^{2df}$ 次の行列として

$$
F=\ell^{-df}LP D_\ell^{\otimes 2df}L,
$$

> したがって

$$
D_\ell^{\otimes 2df}=\ell^{df}P L^{-1} F L^{-1}
$$

> が成立する。
<!-- formal-statement-end -->

核の指数を展開すると、入力だけに依存する項、出力だけに依存する項、入力と出力を交差させる項に分かれる。交差項は出力の二つの半分を交換したFourier行列になる。

<!-- proof-start -->
### 証明

[クエリ積の全軸位相](#prop-fft20-product-phase) より $F$ の周波数倍率は全 $df$ 個の桁対に対する倍率の積である。逆変換の係数は $\ell^{-2df}$ であり、核を成分で展開すると

$$
F_{s,t;x,y}
=\ell^{-2df}\sum_{X,Z}
\zeta^{\sum_c((x_c-s_c)\cdot X_c+
(y_c-t_c)\cdot Z_c+X_c\cdot Z_c)}.
$$

各添字 $(c,i)$ の周波数二桁は独立に全有限体を走る。次の積の各因子では $(c,i)$ を固定し、和を取る二桁を簡単に $X_i,Z_i$ と書く。指数の和は因子の積となり、各因子が異なる桁だけに依存するので

$$
F_{s,t;x,y}
=\prod_{c=1}^f\prod_{i=1}^d
\left(
\ell^{-2}\sum_{X_i,Z_i\in\mathbb F_\ell}
\zeta^{(x_{c,i}-s_{c,i})X_i+
(y_{c,i}-t_{c,i})Z_i+X_iZ_i}
\right).
$$

各因子に [一桁対の位相作用の核](#lem-fft20-pair-kernel) を $a=1$ として適用すると

$$
F_{s,t;x,y}
=\ell^{-df}\zeta^{\sum_c(x_c-s_c)\cdot(t_c-y_c)}.
$$

指数の各列を分配すると

$$
(x_c-s_c)\cdot(t_c-y_c)
=-x_c\cdot y_c-s_c\cdot t_c
+x_c\cdot t_c+y_c\cdot s_c.
$$

初めの二項はそれぞれ入力と出力だけに依存する。後の二項から作った行列は $\mathcal S$ の出力住所を $(t,s)$ にしたものなので $P\mathcal S$ である。従って $F=\ell^{-df}LP\mathcal S L$ が成立する。

$L$ の各対角成分は $\ell$ 乗根であり、その逆は符号を変えた指数の位相である。また $P^2=I$ である。両辺の左に $P L^{-1}$、右に $L^{-1}$ を掛けて

$$
P L^{-1}F L^{-1}
=\ell^{-df}P^2\mathcal S
=\ell^{-df}\mathcal S
$$

を得る。$\ell$ が係数環で可逆なのでスカラーを戻せる。
<!-- proof-end -->

具体的に $\ell=2$ の一桁対の局所核を、住所順 $(0,0),(0,1),(1,0),(1,1)$ で書く。

$$
K_1=\frac12
\begin{pmatrix}
1&1&1&-1\\
1&1&-1&1\\
1&-1&1&1\\
-1&1&1&1
\end{pmatrix}.
$$

この例は全クエリの個数条件を課す前の一桁対の核である。$L=\operatorname{diag}(1,1,1,-1)$ で左右から掛けると

$$
2LK_1L=
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}.
$$

中央の2行を交換すると

$$
D_2^{\otimes2}=
\begin{pmatrix}
1&1&1&1\\
1&-1&1&-1\\
1&1&-1&-1\\
1&-1&-1&1
\end{pmatrix}
$$

が得られる。

## 5. 個々のクエリの作用範囲と一括修復

後の計算では $F$ だけでなく $Q_j^a$ を実行する必要がある。ここで冪の指数 $a$ は整数である。[クエリ積のスペクトル表示](../FFT14/index.md#prop-fft14-product) により $1\le a<\ell$ なら

$$
\mathcal S Q_j^a\mathcal S^{-1}=M_j^a
$$

となり、その周波数倍率は $q_j^a$ である。核の指数を計算するときは整数 $a$ の有限体への像を用いる。これは非零なので $a^{-1}$ を取れる。

作用軸集合の大きさは $D$ であり、残りの $d-D=m-1$ 軸対は変換されない。

<a id="prop-fft20-active-kernel"></a>

<!-- formal-statement-start -->
> **命題（専用・補助軸上のクエリ冪の核）**
>
> [専用・補助軸クエリ](#def-fft20-address-query) と整数 $1\le a<\ell$ を取る。整数 $a$ の $\mathbb F_\ell$ における像の逆元を $a^{-1}$ と書く。$Q_j^a$ の行列成分は

$$
(Q_j^a)_{s,t;x,y}
=\ell^{-Df}
\zeta^{a^{-1}\sum_c\sum_{i\in I_j}
(x_{c,i}-s_{c,i})(t_{c,i}-y_{c,i})}
\prod_c\prod_{i\notin I_j}
\delta_{x_{c,i},s_{c,i}}\delta_{y_{c,i},t_{c,i}}.
$$

<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

逆変換と順変換を展開すると、全桁対に $\ell^{-2}$ の係数が一つずつ付く。$i\in I_j$ なら指数に $aX_{c,i}Z_{c,i}$ が入り、[一桁対の位相作用の核](#lem-fft20-pair-kernel) を適用すると係数は $\ell^{-1}$ になる。

$i\notin I_j$ なら指数の混合項はなく、第3節で計算した $K_0$ と同じ二つの独立な直交和は両方の住所桁が一致するときだけ $\ell^2$ である。正規化 $\ell^{-2}$ と合わせると二つのデルタの積になる。作用する桁対は各列に $D$ 個あり、全部で $Df$ 個なので、それらの核の積が主張の式になる。
<!-- proof-end -->

例えば $\ell=2,m=3,D=2,f=1,j=2$ なら、$i=2,4$ の桁対は変換され、$i=1,3$ の住所が一致する入力だけが出力へ寄与する。固定した残りの桁の組ごとに16点の作用が行われる。

$f$ 桁からなる一軸に $D_\ell^{\otimes f}$ を適用する操作を、他の住所桁の全ての固定値に対してまとめて一回の軸変換呼出しと数える。[専用・補助軸上のクエリ冪の核](#prop-fft20-active-kernel) の指数を展開すると、作用する桁対について入力位相と出力位相がそれぞれ

$$
\zeta^{-a^{-1}\sum_{c=1}^{f}\sum_{i\in I_j} x_{c,i}y_{c,i}},
\qquad
\zeta^{-a^{-1}\sum_{c=1}^{f}\sum_{i\in I_j} s_{c,i}t_{c,i}}
$$

となる（和は全列と作用軸を走る）。交差項は作用軸に限った [有限可換群のFourier変換](../FFT2/index.md#def-fft2-group-fourier) の出力住所を交換し、各桁を $a^{-1}$ 倍したときの指数である。作用しない桁は固定したままにする。

従って入力位相、作用する $2D$ 軸の変換、半分交換と桁の置換、出力位相、スカラー $\ell^{-Df}$ 倍の順に実行できる。単独の $Q_j^a$ には高々 $2D$ 回の軸変換呼出しが必要となる。

次に [同時スペクトル修復](../FFT19/index.md#thm-fft19-simultaneous-repair) を適用する。ここでは配列の長さが $\ell^{Af}$、共通変換が $\mathcal S$、クエリ数が $m$ であり、倍率は全て $\ell$ 乗根である。第2節の定義の確認と同じ成分式が任意の住所・周波数・クエリ番号で成立するため、[共通スペクトル座標を持つクエリ系](../FFT14/index.md#def-fft14-query-system) の条件を満たす。

係数を定理が与える [素数冪の有限自由円分拡大](../FFT16/index.md#def-fft16-cyclotomic-extension) に移し、一括幅 $W$ の独立な入力行を処理する。独立とは各行を任意に指定できるという意味で、確率的独立を仮定するものではない。

[クエリの行列pencil](../FFT16/index.md#def-fft16-pencil) の一段は、各入力行へのクエリ冪と固定係数による行の線形結合をまとめた演算である。同時修復定理によるpencil段数は $O_\ell(\sqrt{m\log_2(2m)})$（固定した $\ell$ に依存する定数を許す上界）である。

スペクトル表の幅は $2s$ で、順逆合わせて高々 $4s$ 回の全配列の座標変換を使う。ここで $s$ はFFT19の表の半幅であり、出力住所とは別の整数である。定理の条件から

$$
4s\le 4\frac{W}{2m^3}=\frac{2W}{m^3}
$$

となる。1回の全配列変換は $A$ 回の軸変換呼出しで行える。逆の場合も出力の桁の符号反転と正規化を付ければ同じ回数でよい。従って修復用の全配列変換の呼出し数は高々

$$
2AW/m^3
$$

である。最後は [クエリ積からのテンソル冪Fourier変換](#thm-fft20-product-fourier) の入力位相と出力位相・交換で目標の変換に戻す。

ここで得た段数は一段の中の全クエリの費用をまだ含まない。一段ずつ全クエリを独立に実行すれば、一括幅当たりの軸変換呼出し数には $mD$ に比例する因子が残る。次講では行の間でクエリの一部分を共有し、この因子を減らす。

## 演習問題

### Level A

<a id="ex-fft20-a01"></a>

#### FFT20-A01 住所の個数
- Level: A
- ID: FFT20-A01

$\ell=3,m=4,D=2,f=2$ とする。$d,A,N$ と作用軸集合 $I_3$ を求めよ。

<!-- solution-start -->
##### 詳細解答

[専用・補助軸クエリ](#def-fft20-address-query) の配置から $d=4+2-1=5$、$A=2d=10$。各軸は2桁で各桁は3通りなので $N=3^{20}$。専用軸3と補助軸5を使うため $I_3=\{3,5\}$。作用桁対は $Df=4$ 個、残りは $(d-D)f=6$ 個である。
<!-- solution-end -->

<a id="ex-fft20-a02"></a>

#### FFT20-A02 補助軸の指数
- Level: A
- ID: FFT20-A02

$\ell=3,m=4,D=2,f=1$ で $X=(1,2,0,1,2)$、$Z=(2,1,2,1,2)$ とする。全クエリの指数と積の指数を法3で計算せよ。

<!-- solution-start -->
##### 詳細解答

[専用・補助軸クエリ](#def-fft20-address-query) の指数を使う。専用軸の成分積は順に $2,2,0,1$、補助軸の成分積は $2\cdot2=4\equiv1$。従って各指数は

$$
(2+1,2+1,0+1,1+1)\equiv(0,0,1,2).
$$

積の指数は $0+0+1+2=3\equiv0$。全軸を一度ずつ足しても $2+2+0+1+1=6\equiv0$ である。$m=4\equiv1$ により [クエリ積の全軸位相](#prop-fft20-product-phase) と一致する。
<!-- solution-end -->

<a id="ex-fft20-a03"></a>

#### FFT20-A03 核を直接計算する
- Level: A
- ID: FFT20-A03

$\ell=3,a=1,x=2,y=0,s=1,t=2$ のとき、$Z$ の和で残る $X$ と核を求めよ。

<!-- solution-start -->
##### 詳細解答

[一桁対の位相作用の核](#lem-fft20-pair-kernel) の二重和で $Z$ の係数は $y-t+aX=X-2$。$X=0,1,2$ のうち0になるのは2だけで、内側の和は順に $0,0,3$。従って

$$
K_1=3^{-2}\cdot3\zeta^{(2-1)2}=\zeta^2/3.
$$
<!-- solution-end -->

<a id="ex-fft20-a04"></a>

#### FFT20-A04 作用しない桁の判定
- Level: A
- ID: FFT20-A04

$\ell=2,m=3,D=1,f=1,j=2$ とする。入力 $x=(0,1,1),y=(1,0,0)$ から出力 $s=(0,0,1),t=(1,1,0)$ への $Q_2$ の成分を求めよ。さらに $s_1=1$ に変えるとどうなるか。

<!-- solution-start -->
##### 詳細解答

[専用・補助軸クエリ](#def-fft20-address-query) の作用軸集合は $I_2=\{2\}$。作用しない軸1,3は入力と出力が一致するのでデルタはすべて1。[専用・補助軸上のクエリ冪の核](#prop-fft20-active-kernel) から指数は $(1-0)(1-0)=1$、正規化は $2^{-1}$。従って成分は $-1/2$。$s_1=1$ に変えると $x_1\ne s_1$ でデルタが0となり、成分は0になる。
<!-- solution-end -->

### Level B

<a id="ex-fft20-b01"></a>

#### FFT20-B01 合同条件が必要な理由
- Level: B
- ID: FFT20-B01

$D\ge2$ とする。クエリ積の全周波数倍率が全軸位相に等しいための必要十分条件が $m\equiv1\pmod\ell$ であることを $R_\ell$ 上で示せ。$D=1$ ではどうなるか。

<!-- solution-start -->
##### 詳細解答

十分性は [クエリ積の全軸位相](#prop-fft20-product-phase) で示した。必要性を調べるため、1列目の補助軸 $m+1$ だけ $X=Z=1$ とし、ほかの全桁を0とする。各クエリの倍率が $\zeta$ となるので積は $\zeta^m$。全軸位相は $\zeta$ である。等しいと仮定すると

$$
\zeta^{m-1}=1.
$$

$R_\ell$ は複素数の部分環で $\zeta$ の位数は $\ell$ だから $\ell\mid m-1$。$D=1$ のときは補助軸がなく、各専用軸がちょうど一度現れるので合同条件によらず成立する。
<!-- solution-end -->

<a id="ex-fft20-b02"></a>

#### FFT20-B02 局所核をFourier行列へ戻す
- Level: B
- ID: FFT20-B02

$\ell=3$ の一桁対で $a=2$ とする。$K_a$ から $D_3^{\otimes2}$ を得る入力・出力の位相、住所置換および定数を求めよ。

<!-- solution-start -->
##### 詳細解答

$a^{-1}=2$ である。[一桁対の位相作用の核](#lem-fft20-pair-kernel) を展開すると

$$
(K_a)_{s,t;x,y}=\frac13
\zeta^{-2xy-2st+2xt+2ys}.
$$

$L_a$ を住所 $(x,y)$ で $\zeta^{-2xy}$ を掛ける対角写像とする。$B_a$ を $(B_av)_{s,t}=v_{2t,2s}$ と定める。これは $2$ が法3で可逆なので置換である。出力の交換・倍の後のFourier行列の成分は $\zeta^{2tx+2sy}$ である。左右の対角倍率を掛けると核の四項と一致するので

$$
K_a=3^{-1}L_aB_aD_3^{\otimes2}L_a
$$

となる。$B_a^2=I$ は $2^2=1$（法3）から従う。従って

$$
D_3^{\otimes2}=3 B_a L_a^{-1}K_a L_a^{-1}.
$$

$L_a^{-1}$ の倍率は $\zeta^{2xy}$ である。入力と出力の位相を外した後で住所を戻す順序が重要である。
<!-- solution-end -->

<a id="ex-fft20-b03"></a>

#### FFT20-B03 独立な行の修復費用
- Level: B
- ID: FFT20-B03

$\ell=2,m=9,D=3,f=2$ とする。同時修復が与える一括幅を $W$ と書く。1行の長さ、単独のクエリ冪に必要な軸変換呼出し数の上界、修復用の全配列変換から生じる軸変換呼出し数の上界を求めよ。

<!-- solution-start -->
##### 詳細解答

$9\equiv1$（法2）なので合同条件を満たす。$d=9+3-1=11$、$A=22$ から $N=2^{44}$。[専用・補助軸上のクエリ冪の核](#prop-fft20-active-kernel) による分解では作用軸は各半分で3本なので、単独のクエリ冪は高々6回の軸変換呼出しで実行できる。[同時スペクトル修復](../FFT19/index.md#thm-fft19-simultaneous-repair) の順逆合計の全配列変換は高々 $2W/9^3$ 回。1回が22回の軸変換呼出しに分解できるので合計は

$$
22\cdot 2W/729=44W/729
$$

以下である。実際の呼出し数は整数である。pencil内の各クエリ実行と行の線形結合の費用はこの数とは別である。
<!-- solution-end -->

### Level C

<a id="ex-fft20-c01"></a>

#### FFT20-C01 異なるクエリ冪の積
- Level: C
- ID: FFT20-C01

$\ell$ を素数、$D\ge2$ とし、各 $a_j$ を $\mathbb F_\ell$ の元とする。[専用・補助軸クエリ](#def-fft20-address-query) に対して $G=\prod_{j=1}^m Q_j^{a_j}$（冪の指数は整数代表）を考える。専用軸対と補助軸対の核を求め、$G$ が対角単元倍と住所置換によって全軸Fourier変換に変換できるための必要十分条件を示せ。

<!-- solution-start -->
##### 詳細解答

[クエリ積のスペクトル表示](../FFT14/index.md#prop-fft14-product) より $Q_j^\ell=I$ なので、冪の指数は整数代表の選択によらない。各周波数で $q_j^{a_j}$ を掛け合わせると、周波数指数は

$$
\sum_c\left(\sum_{j=1}^m a_j X_{c,j}Z_{c,j}
+b\sum_{i=m+1}^d X_{c,i}Z_{c,i}\right),
\qquad b=\sum_{j=1}^m a_j.
$$

各軸対の係数を $w_i=a_i$（専用軸）または $w_i=b$（補助軸）とする。独立な周波数二桁の和へ分解できるので、[一桁対の位相作用の核](#lem-fft20-pair-kernel) により、$w_i\ne0$ の軸対には

$$
\ell^{-1}\zeta^{w_i^{-1}(x_{c,i}-s_{c,i})(t_{c,i}-y_{c,i})}
$$

が現れる。$w_i=0$ の軸対では直交和の積から $\delta_{x_{c,i},s_{c,i}}\delta_{y_{c,i},t_{c,i}}$ が現れる。全核はこれらの積である。

すべての $a_j$ と $b$ が非零なら、全軸対で逆元を取れる。各桁対で指数を展開すると

$$
w_i^{-1}(x_{c,i}-s_{c,i})(t_{c,i}-y_{c,i})
=w_i^{-1}(-x_{c,i}y_{c,i}-s_{c,i}t_{c,i}
+x_{c,i}t_{c,i}+y_{c,i}s_{c,i}).
$$

初めの二項は入力・出力だけに依存する。対角写像 $L_w$ の住所 $(x,y)$ での倍率を

$$
\zeta^{-\sum_c\sum_i w_i^{-1}x_{c,i}y_{c,i}}
$$

とする。$B$ は出力 $(s,t)$ を $(w^{-1}t,w^{-1}s)$ に置き換える写像であり、ここで $w^{-1}t$ は各軸を $w_i^{-1}$ 倍する意味である。非零元による乗算と交換なので可逆で、逆の住所変換は $(p,q)\mapsto(wq,wp)$。核の交差項が $B\mathcal S$ に一致するので

$$
G=\ell^{-df}L_w B\mathcal S L_w,
\qquad
\mathcal S=\ell^{df}B^{-1}L_w^{-1}G L_w^{-1}.
$$

逆に係数が0の軸対があれば、一致しない入出力住所を取ることで核に零成分が生じる。対角単元倍は零成分を非零に変えず、住所置換は零成分を移すだけである。全軸Fourier行列の成分はすべて $\zeta$ の冪で零でない。従ってそのような変換は不可能。必要十分条件は $a_j\ne0$ が全 $j$ で成立し、かつ $\sum_j a_j\ne0$ である。これは $m\equiv1$ の選択が全軸で係数1を実現する特別な場合である。
<!-- solution-end -->

## 参考文献

- OpenAI, [The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/kernel.tex), 2026, 第5節冒頭およびクエリの積。第5節の計算量の証明は次講以降で扱う。
