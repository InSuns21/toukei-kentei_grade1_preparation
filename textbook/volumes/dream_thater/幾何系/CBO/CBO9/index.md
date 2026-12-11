# CBO9 Whitehead torsion・K1・Wh群と計算例

## 1. 非輪状でも行列の情報は残る

[普遍被覆上の相対ハンドル鎖](../CBO8/index.md#thm-cbo8-lifted-chain) によれば、入口包含がホモトピー同値であるとき、相対鎖は整数群環 $R=\mathbb Z[G]$ 上の有限自由な [非輪状鎖](../CBO3/index.md#def-cbo3-acyclic) です。これは右加群の各次数で核と次の境界の像が一致する鎖を指します。$G$ はコボルディズムの基本群です。二つの連続する次数だけに鎖群がある場合、境界行列は可逆です。しかし可逆というだけで、ハンドルの滑りや相殺によって単位行列にできるとは限りません。

この講では、可逆行列から基本変形で消せない情報を取り出し、さらに複数次数の鎖にも適用します。行列の係数を交換できない場合にも成立する構成を使います。

## 2. 安定化と行列の積

以下、$R=\mathbb Z[G]$ は [整数群環](../CBO8/index.md#def-cbo8-integral-group-ring) です。[右加群](../../../代数系/MOD/MOD1/index.md#def-mod1-module) では係数を元の右に置きます。[加群の基底・自由加群](../../../代数系/MOD/MOD1/index.md#def-mod1-free-module-basis) の左加群での一意な展開を、右側の係数で使います。基底 $c=(c_1,\ldots,c_n)$ を行として並べ、座標列 $v=(v_1,\ldots,v_n)^{\mathsf T}$ に対して

$$
x=cv=\sum_{j=1}^n c_jv_j
$$

と表します。$\mathsf T$ は転置です。右加群準同型 $L$ の到着側の基底を $e=(e_1,\ldots,e_m)$ とし、$L(c_j)=\sum_i e_i A_{ij}$ と置けば

$$
L(x)=\sum_{j=1}^n L(c_j)v_j
=\sum_{i=1}^m e_i\left(\sum_{j=1}^n A_{ij}v_j\right)=eAv.
$$

このように行列は座標列に左から作用します。逆写像が存在する条件は、合成を表す行列積が両順序で単位行列になることです。

$GL_n(R)$ は両側逆行列を持つ $n$ 次正方行列の群です。$I_n$ は単位行列です。サイズが文脈から分かるときは $I$ と書きます。

$e_{ij}$ は位置 $(i,j)$ だけが $1$ で他が零の行列単位です。$\operatorname{diag}(A,B)$ は対角ブロックが $A,B$ で非対角ブロックが零の行列です。

環の単元とは両側逆元を持つ元をいいます。例えば群元 $g$ は単元で $(g)$ は一次可逆行列です。

行列 $A$ に単位行列を直和することは、境界が恒等写像である余分な相殺対を加える操作に対応します。このため行列の大きさそのものではなく、右下に単位行列を加えて比較したいのです。

<a id="def-cbo9-stable-gl"></a>

<!-- formal-statement-start -->
> **定義（安定一般線形群）**
> $R$ を整数群環とする。可逆行列を同じ大きさになるまで右下へ単位行列を直和し、一致するものを同一視する。積を共通の大きさでの行列積により定めた群を $GL(R)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo9-stable-gl -->
**定義の確認**

$g\in G$ なら $(g)$ と $\operatorname{diag}(g,1)$ は同じ元です。実際、前者に $I_1$ を足すと後者になり、どちらも逆行列は $g^{-1}$ を対応する位置に置いたものです。$(g)$ と $\operatorname{diag}(h,1)$ の積は同じ大きさで $\operatorname{diag}(gh,1)$ となります。
<!-- definition-example-end -->

単位行列を直和する写像は単射で積と逆を保つので、さらに大きい行列へ移っても積・同値関係・逆は矛盾しません。

行に別の行の左 $r$ 倍を加える操作は $I+r e_{ij}$ を左から掛けることです。$i\ne j$ なら $(r e_{ij})^2=0$ なので逆は $I-r e_{ij}$ です。これらを基本行列とします。行列の可逆性を保ちながら行を加える操作に相当します。

群を可換にするには [交換子と交換子部分群](../../../代数系/FLD/FLD5/index.md#def-fld5-solvable-group) を使います。ここでは交換子 $XYX^{-1}Y^{-1}$ を全て単位元にする商を取ります。[交換子部分群と最大可換商](../../../代数系/FLD/FLD5/index.md#prop-fld5-commutator-abelianization) により、この部分群は正規で商は可換群（アーベル群）です。

<a id="def-cbo9-k1"></a>

<!-- formal-statement-start -->
> **定義（代数的K1群）**
> 整数群環 $R$ に対し、安定一般線形群の交換子が生成する部分群で商を取ったアーベル群を
>
$$
K_1(R)=GL(R)/[GL(R),GL(R)]
$$
>
> とする。可逆行列 $A$ の像を $[A]$ と書き、商の演算は加法で表す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo9-k1 -->
**定義の確認**

$[I]=0$、$[AB]=[A]+[B]$ です。例えば $A=(g), B=(g^{-1})$ は群元から作った可逆行列で、積は単位行列なので

$$
[g]+[g^{-1}]=0
$$

になります。交換子の像は $[X]+[Y]-[X]-[Y]=0$ です。[交換子部分群と最大可換商](../../../代数系/FLD/FLD5/index.md#prop-fld5-commutator-abelianization) により、交換子部分群は正規で商は可換です。
<!-- definition-example-end -->

<a id="prop-cbo9-elementary-k1"></a>

<!-- formal-statement-start -->
> **命題（基本行列と安定直和のK1計算）**
> 整数群環 $R$ 上の基本行列の $K_1(R)$ における類は零である。可逆行列 $A,B$ について
>
$$
[\operatorname{diag}(A,B)]=[A]+[B].
$$
>
> また、安定一般線形群で基本行列が生成する部分群は交換子部分群に等しい。
<!-- formal-statement-end -->

核心は、一つ予備の行・列を加えると行加算を交換子として表せること、二つの行列を別の対角ブロックへ分ければ積が交換できることです。

<!-- proof-start -->
### 証明

$i,j,k$ を互いに異なる添字とする。足りなければ安定化する。$X=r e_{ik}$、$Y=e_{kj}$ と置くと $X^2=Y^2=YX=0$、$XY=r e_{ij}$、$XYX=XYY=0$ である。したがって

$$
\begin{aligned}
(I+X)(I+Y)&=I+X+Y+XY,\\
(I+X+Y+XY)(I-X)&=I+Y+XY,\\
(I+Y+XY)(I-Y)&=I+XY=I+r e_{ij}.
\end{aligned}
$$

ゆえに基本行列は交換子である。

$R^m\oplus R^n$ から $R^n\oplus R^m$ へ $(x,y)\mapsto(y,x)$ と写す線形同型の行列を $P$ とする。逆も座標の二ブロックを入れ替える写像である。$(y,x)\mapsto(x,y)\mapsto(x,By)\mapsto(By,x)$ と作用を追えば、$P$ で共役した $\operatorname{diag}(I_m,B)$ は $\operatorname{diag}(B,I_m)$ になる。商では $[PAP^{-1}]=[A]$ なので

$$
[\operatorname{diag}(A,B)]
=[\operatorname{diag}(A,I)]+[\operatorname{diag}(I,B)]
=[A]+[B].
$$

逆向きの包含も示す。基本行列の生成部分群を $E$ とする。同じサイズの可逆行列 $A$ と単位行列を用いると

$$
\begin{aligned}
&\begin{pmatrix}I&A\\0&I\end{pmatrix}
\begin{pmatrix}I&0\\-A^{-1}&I\end{pmatrix}
\begin{pmatrix}I&A\\0&I\end{pmatrix}\\
&=\begin{pmatrix}0&A\\-A^{-1}&0\end{pmatrix}.
\end{aligned}
$$

各ブロック三角行列は、その非対角ブロックの各成分を基本行列として掛け合わせたもの（それらの非単位部分の相互積は零）である。右辺に同じ式で $A=-I$ とした行列を右から掛けると $\operatorname{diag}(A,A^{-1})$ となる。従ってこの対角行列は $E$ に属する。

$A$ と $e\in E$ を共通のサイズにしておくと

$$
\operatorname{diag}(A,A^{-1})
\operatorname{diag}(e,I)
\operatorname{diag}(A^{-1},A)
=\operatorname{diag}(AeA^{-1},I)
$$

も $E$ に属する。これで $E$ の正規性が分かる。

$GL(R)/E$ では $\operatorname{diag}(A,I)$ と $\operatorname{diag}(I,A)$ が等しい。実際、後者の逆を前者に掛けたものが上の対角行列である。

任意の二元を同じサイズにした後、一方を別ブロックへ移せば二元の積は交換できる。よって商は可換であり、交換子部分群は $E$ に含まれる。最初の包含と合わせて等号を得る。
<!-- proof-end -->

例えば $\begin{pmatrix}1&r\\0&1\end{pmatrix}$ の類は零ですが、任意の可逆行列が基本行列の積であるとはまだ言えません。

## 3. 向きと持上げを忘れる

[基点の道と向きの変更則](../CBO8/index.md#prop-cbo8-path-change) によれば、ハンドルの持上げと向きを変更すると、対応する基底ベクトルは右から $\pm g$ を掛けたものになります。こうした選択は幾何的な障害として残したくありません。

<a id="def-cbo9-whitehead-group"></a>

<!-- formal-statement-start -->
> **定義（Whitehead群）**
> 群 $G$ とその整数群環 $R$ に対し、一次可逆行列 $(\pm g)$ の $K_1(R)$ における類が生成する部分群を商で消したアーベル群を Whitehead群という。
>
$$
\operatorname{Wh}(G)=K_1(\mathbb Z[G])/\langle[\pm g]:g\in G\rangle.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo9-whitehead-group -->
**定義の確認**

任意の $g\in G$ に対して $\operatorname{diag}(-g,g^{-1})$ は可逆です。逆行列は $\operatorname{diag}(-g^{-1},g)$ です。

[安定直和のK1計算](#prop-cbo9-elementary-k1) により類は $[-g]+[g^{-1}]$ となるので、Whitehead群で零です。各項が商で消すと指定した生成元であることを確認できます。
<!-- definition-example-end -->

基底を交換する行列もこの群では零です。二つの座標を交換する行列は

$$
\begin{pmatrix}1&0\\0&-1\end{pmatrix}
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

第二因子は [基本行列と安定直和のK1計算](#prop-cbo9-elementary-k1) の証明に現れた三つのブロック基本行列の積（$A=1$）であり、第一因子は符号変更です。任意の順列は二座標の交換に分解できるので、基底の順序も障害になりません。

## 4. 非輪状鎖から一つの可逆行列を作る

有限長の右自由加群の鎖を $C=(C_i,d_i)$ とし、各 $C_i$ の有限順序付き基底 $c_i$ を指定します。境界は $d_i:C_i\to C_{i-1}$ で $d_{i-1}d_i=0$ とします。負次数と最高次数より上は零とします。

[非輪状性](../CBO3/index.md#def-cbo3-acyclic) の整数鎖での核と像の一致を、この右加群の鎖にも用います。すなわち各次数で $\ker d_i=\operatorname{im}d_{i+1}$ です。

全直和 $C_{\rm tot}=\bigoplus_{i\ge0}C_i$ 上で $d$ は各成分に $d_i$ を作用させる写像です。以下、次数を一つ上げる写像 $s$ も同じように各成分の $s_i$ から作ります。従って $ds+sd=1$ と $s^2=0$ はそれぞれ全次数の $d_{i+1}s_i+s_{i-1}d_i=1_{C_i}$ と $s_{i+1}s_i=0$ をまとめた記法です。

境界を逆向きにたどる補助写像を用意します。境界とこの補助写像の和が偶数次数と奇数次数の間の同型になるようにします。

<a id="def-cbo9-contraction"></a>

<!-- formal-statement-start -->
> **定義（正規化された鎖収縮）**
> 鎖複体 $(C_i,d_i)$ において、右加群準同型 $s_i:C_i\to C_{i+1}$ が全次数で
>
$$
d_{i+1}s_i+s_{i-1}d_i=1_{C_i},
\qquad s_{i+1}s_i=0
$$
>
> を満たすとき、これを正規化された鎖収縮という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo9-contraction -->
**定義の確認**

$C_1=C_0=R$、$d_1$ を単元 $u$ による左乗法とし、その他の鎖群は零とする。$s_0$ を $u^{-1}$ による左乗法、他を零にすると

$$
d_1s_0=1_{C_0},\qquad s_0d_1=1_{C_1}.
$$

その他の次数では零加群上の恒等写像が零写像なので条件が成立します。$s_1=0$ だから $s^2=0$ も成立します。
<!-- definition-example-end -->

<a id="thm-cbo9-contraction-existence"></a>

<!-- formal-statement-start -->
> **定理（有限自由非輪状鎖の収縮）**
> 整数群環 $R$ 上の有限長の有限階数右自由加群からなる非輪状鎖は [正規化された鎖収縮](#def-cbo9-contraction) を持つ。偶数次数の直和 $C_{\rm even}=\bigoplus_{i\ {\rm even}} C_i$ と奇数次数の直和 $C_{\rm odd}=\bigoplus_{i\ {\rm odd}} C_i$ は $d+s$ の制限により互いに同型になる。
<!-- formal-statement-end -->

証明の見取り図：下の次数から境界への右逆を作ります。境界の像自体に自由基底があると仮定する必要はありません。自由加群の直和因子であれば、元を持ち上げるために必要な写像を作れます。

<!-- proof-start -->
### 証明

$B_i=\operatorname{im}d_{i+1}=\ker d_i$ と置き、$B_{-1}=0$ とする。$B_0=C_0$ は自由である。帰納的に $B_{i-1}$ が自由加群 $C_{i-1}$ の直和因子であるとする。この因子上では恒等写像、もう一方の因子上では零となる射影 $p:C_{i-1}\to B_{i-1}$ がある。

$d_i:C_i\to B_{i-1}$ は全射である。$C_{i-1}$ の基底の各元 $e_j$ に対し $p(e_j)$ の逆像 $y_j\in C_i$ を一つ選ぶ。

[自由加群の普遍性](../../../代数系/MOD/MOD1/index.md#thm-mod1-free-universal-property) の証明では左係数を用いたが、ここでは右係数を用いて延長する。一意な基底展開に対し

$$
L\left(\sum_j e_j r_j\right)=\sum_j y_j r_j
$$

と定める。[右加群の定義](../../../代数系/MOD/MOD1/index.md#def-mod1-module) の分配法則を各係数に適用すると、加法について

$$
L\left(\sum_j e_j(r_j+q_j)\right)
=\sum_j y_j(r_j+q_j)
=\sum_j y_jr_j+\sum_j y_jq_j
$$

となる。任意の $r\in R$ についても

$$
L(xr)=\sum_j y_j(r_jr)
=\left(\sum_j y_jr_j\right)r=L(x)r.
$$

また

$$
d_iL(x)=\sum_j d_i(y_j)r_j
=\sum_j p(e_j)r_j=p(x).
$$

よって $d_iL=p$ である。従って $t_{i-1}=L|_{B_{i-1}}$ は $d_i$ の右逆である。

任意の $x\in C_i$ は

$$
x=(x-t_{i-1}d_i x)+t_{i-1}d_i x
$$

と分解される。第一項は $d_i$ を作用させると零なので $B_i$ に入り、第二項は $t_{i-1}(B_{i-1})$ に入る。両者の共通部分の元 $t_{i-1}(b)$ は $d_i$ を作用させると $b$ になるので、共通部分は零である。よって

$$
C_i=B_i\oplus t_{i-1}(B_{i-1}).
$$

これで帰納を進められる。最高次数では $B_i=0$ である。

この分解で $x=b_i+t_{i-1}(b_{i-1})$ と書き、$s_i x=t_i(b_i)$ と置く。すると $d_{i+1}s_i x=b_i$、$s_{i-1}d_i x=t_{i-1}(b_{i-1})$ であり、和は $x$ となる。さらに $s_i x$ は次の次数の第二直和因子に属するので $s_{i+1}s_i x=0$ である。

全直和上では $(d+s)^2=d^2+ds+sd+s^2=1$ となる。$d+s$ は次数の偶奇を反転するので、偶数側から奇数側への制限と奇数側から偶数側への制限が互いに逆になる。
<!-- proof-end -->

偶奇の自由階数は等しくなります。$C_{\rm odd}\cong R^n$、$C_{\rm even}\cong R^m$ の基底を取ったとき、$d+s$ の二つの制限の行列を $A$（$m\times n$）、$B$（$n\times m$）とすれば 次が成り立ちます。

$$
AB=I_m,\qquad BA=I_n.
$$

[増大写像と整数交叉数](../CBO8/index.md#prop-cbo8-augmentation) の環準同型を両側逆行列の積の等式へ成分ごとに適用すると、整数行列の間でも両側逆が成立します。有理数行列と見て同型なベクトル空間の次元を比較すれば、階数は一致します。

<a id="def-cbo9-torsion"></a>

<!-- formal-statement-start -->
> **定義（Whitehead torsion）**
> 群 $G$ の整数群環 $R$ 上の有限長の有限階数右自由非輪状鎖 $C$ に順序付き基底 $c_i$ を指定する。[有限自由非輪状鎖の収縮](#thm-cbo9-contraction-existence) により正規化された鎖収縮 $s$ を一つ取り、奇数次数の直和から偶数次数の直和への写像
>
$$
T_s=(d+s)|_{C_{\rm odd}}:C_{\rm odd}\to C_{\rm even}
$$
>
> を各直和の次数昇順の基底で行列表示する。階数が零の場合は安定一般線形群の単位元とする。その $K_1(R)$ の類の Whitehead群における像を $\tau(C,c)$ とする。
<!-- formal-statement-end -->

ここでは奇数から偶数への規約を採用します。逆方向を採る文献では符号が反対になりますが、零か否かの判定は同じです。

<!-- definition-example-start: def-cbo9-torsion -->
**定義の確認**

次数1から0への二項鎖 $R^n\xrightarrow{D}R^n$ を考えます。$D$ が可逆なら

$$
\ker D=0,\qquad \operatorname{im}D=R^n
$$

なので全次数で非輪状です。

標準基底の座標で $s_0=D^{-1}$、他の $s_i=0$ とすれば

$$
Ds_0=I_n,\qquad s_0D=I_n,\qquad s^2=0
$$

なので [正規化された鎖収縮](#def-cbo9-contraction) の条件を満たします。

奇数側は $C_1$、偶数側は $C_0$ です。$T_s=d_1=D$ なので捩率は $[D]$ の像です。

次数2から1への二項鎖なら奇数側は $C_1$ で $T_s=s_1=D^{-1}$、従って捩率は $-[D]$ の像です。
<!-- definition-example-end -->

## 5. 補助写像と基底の変更

選んだ収縮を変えても同じ類になることを示します。途中で必要になるのは、直和因子から別の因子へだけ成分を持つ写像の効果が消えることです。

<a id="lem-cbo9-off-diagonal"></a>

<!-- formal-statement-start -->
> **補題（直和因子間の加算のK1消滅）**
> 整数群環 $R$ 上の有限階数自由右加群 $F$ の自己準同型 $P,N$ が $P^2=P$、$PN=N$、$NP=0$ を満たすとする。すると $I+N$ は可逆であり、$K_1(R)$ において $[I+N]=0$ となる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$PN=N$ と $NP=0$ を順に用いると $N^2=N(PN)=(NP)N=0$ だから、$(I+N)(I-N)=(I-N)(I+N)=I$ である。$F\oplus F$ で $X=\begin{pmatrix}0&P\\0&0\end{pmatrix}$、$Y=\begin{pmatrix}0&0\\N&0\end{pmatrix}$ と置く。$X^2=Y^2=YX=0$、$XY=\operatorname{diag}(N,0)$ である。従って

$$
(I+X)(I+Y)(I-X)(I-Y)
=\operatorname{diag}(I+N,I).
$$

左辺は交換子であり、右辺は $I+N$ の安定化なので主張が従う。
<!-- proof-end -->

<a id="thm-cbo9-torsion-independence"></a>

<!-- formal-statement-start -->
> **定理（収縮の選択独立性と基底変更公式）**
> 群 $G$ の整数群環 $R$ 上の有限長の有限階数右自由非輪状鎖 $C$ と各次数の順序付き基底を取る。$[T_s]\in K_1(R)$ は正規化された鎖収縮の選択に依存しない。
> 新しい基底が $c'_i=c_iP_i$（$P_i$ は可逆行列）で与えられるなら
>
$$
[T'_s]-[T_s]=\sum_{i\ {\rm odd}}[P_i]-\sum_{i\ {\rm even}}[P_i].
$$
>
> 従って基底の向き・持上げ・順序の変更、基本行列による基底変更では Whitehead群における捩率は不変である。
<!-- formal-statement-end -->

証明の見取り図：異なる収縮が与える二つの分解を対応させる鎖同型を構成し、その行列が上の補題の条件を満たすことを確認します。

<!-- proof-start -->
### 証明

収縮 $s$ から $C_i=B_i\oplus s_{i-1}B_{i-1}$ が得られる。実際、$ds+sd=1$ を $x$ に作用させれば

$$
x=d_{i+1}s_i x+s_{i-1}d_i x.
$$

第一項は $B_i$、第二項は $s_{i-1}B_{i-1}$ に属する。$b\in B_{i-1}$ に対して $db=0$ だから $dsb=b$ となり、両因子の交わりは零である。

別の正規化された収縮を $s'$ とする。

対応 $F_i(b+s a)=b+s'a$ は両分解から可逆である。境界を取るとどちらも $a$ になり、$F_{i-1}$ は境界の像 $B_{i-1}$ 上で恒等写像なので $d F=Fd$ である。さらに $s(b+sa)=sb$、$s'(b+s'a)=s'b$ なので $Fs=s'F$ である。

$F_i=I+N_i$ と書くと

$$
N_i=(s'_{i-1}-s_{i-1})d_i.
$$

$d_i$ は $B_i$ 上零なので $N_i$ は $B_i$ 上零である。また $a=d_i x$ は境界だから $ds'a=dsa=a$、よって $N_i x\in\ker d_i=B_i$ である。

$P=d_{i+1}s_i$ の像は $B_i$ に含まれる。また $b\in B_i$ なら $d_i b=0$ なので収縮条件から $Pb=b$ となる。

従って $P^2=P$ である。$N_i$ の像が $B_i$ に含まれることから $PN_i=N_i$、$N_i$ が $B_i$ 上零であることから $N_iP=0$ となる。

[直和因子間の加算のK1消滅](#lem-cbo9-off-diagonal) により $[F_i]=0$ である。

$F(d+s)=(d+s')F$ を奇数側に制限すると

$$
T_{s'}=F_{\rm even}T_s F_{\rm odd}^{-1}.
$$

[安定直和のK1計算](#prop-cbo9-elementary-k1) により偶奇の各直和の $F$ の類は零だから $[T_{s'}]=[T_s]$ である。

基底変更について、旧座標 $v$ と新座標 $v'$ は $v=P_i v'$ を満たす。$P_{\rm odd}$ と $P_{\rm even}$ はそれぞれ奇数次数と偶数次数の $P_i$ を次数昇順に直和した行列である。

奇数側の新座標を $v'$、偶数側の新座標を $w'$ とすれば、旧座標で

$$
P_{\rm even}w'=T_sP_{\rm odd}v'
$$

だから

$$
w'=P_{\rm even}^{-1}T_sP_{\rm odd}v',
\qquad T'_s=P_{\rm even}^{-1}T_sP_{\rm odd}.
$$類を取り、[基本行列と安定直和のK1計算](#prop-cbo9-elementary-k1) を偶数側と奇数側のそれぞれの直和に適用すれば表示式を得る。向きと持上げの変更は [基点の道と向きの変更則](../CBO8/index.md#prop-cbo8-path-change) から対角成分 $\pm g$ であり、[Whitehead群](#def-cbo9-whitehead-group) で消える。順序交換も第3節で示したように消え、基本行列の類は零である。
<!-- proof-end -->

さらに恒等境界の二項鎖を直和しても捩率は変わりません。収縮も直和して $d+s$ の行列を作ると、偶奇それぞれで基底を並べ替えた後に $T_s$ と単位行列の直和になります。並べ替えは Whitehead群で零、単位行列の類も零です。

従って、相対ハンドル鎖にこの構成を適用すると、選んだ持上げ・向き・順序に依存しない量を得ます。ハンドル分解そのものの選択独立性や、捩率が零なら実際に幾何的な相殺が行えるという主張には、さらに位相的な議論が必要です。次講で扱う s-cobordism 定理との区別が重要です。

## 6. 零でない類を具体的に検出する

符号付き群元の類は Whitehead群で零になります。それ以外の単元については、単元性だけでは類が零か否かを判定できません。可換な群環の場合には行列式を用いて非零を検出できます。

$G$ を位数5の巡回群とし、生成元 $t$ は $t^5=1$ を満たすとします。$S=1+t+t^2+t^3+t^4$ と置きます。$tS=S$ なので、整数係数多項式 $f$ に対して $f(t)S=f(1)S$ が成り立ちます。特に $S^2=5S$ です。

$$
u=(1+t)^4-3S,\qquad
v=(-t-t^3)^4-3S.
$$

積を計算するために $a=1+t,b=-t-t^3$ と書くと 積は $ab=-t-t^2-t^3-t^4=1-S$ です。また $a^4S=b^4S=16S$ です。したがって

$$
\begin{aligned}
uv&=a^4b^4-3a^4S-3b^4S+9S^2\\
&=(1-S)^4-48S-48S+45S.
\end{aligned}
$$

$S^2=5S$ より $S^3=25S,S^4=125S$ なので

$$
(1-S)^4=1+(-4+30-100+125)S=1+51S.
$$

従って $uv=vu=1$ です。展開すると $u=-2+t+3t^2+t^3-2t^4$ になります。増大写像の像は $16-15=1$ ですが、単元であることは上の逆元の検算によって初めて確認できました。

<a id="prop-cbo9-nonzero-unit"></a>

<!-- formal-statement-start -->
> **命題（位数5の巡回群の非零類）**
> 位数5の巡回群 $G=\langle t\mid t^5=1\rangle$ の整数群環において
>
$$
u=(1+t)^4-3(1+t+t^2+t^3+t^4)
$$
>
> は単元であり、その一次行列の像は Whitehead群で零ではない。
<!-- formal-statement-end -->

見取り図：群環を複素数へ写し、行列式の絶対値を測れば、基本変形と符号付き群元は消えるのに $u$ の値は残ります。

<!-- proof-start -->
### 証明

単元性は直前の積 $uv=vu=1$ で確認した。$\zeta=e^{2\pi i/5}$ として $t\mapsto\zeta$ を代入すると、$\zeta^5=1$ なので環準同型 $\rho:R\to\mathbb C$ が得られる。可逆行列 $A$ を成分ごとに写せば $\rho(A)\rho(A^{-1})=I$ であり、行列式は零でない。行列式の積法則と単位行列の直和に対する不変性から

$$
A\longmapsto |\det\rho(A)|
$$

は $GL(R)$ から正の実数の乗法群への準同型である。値域が可換なので交換子は $1$ に写る。さらに $\rho(\pm t^j)=\pm\zeta^j$ の絶対値は $1$ だから、この写像は [Whitehead群](#def-cbo9-whitehead-group) を経由する。

$\zeta\ne1$ と $\zeta^5=1$ により $(1-\zeta)(1+\zeta+\cdots+\zeta^4)=0$ なので $\rho(S)=0$ である。

$$
|\rho(u)|=|1+\zeta|^4
=(2\cos(\pi/5))^4>1.
$$

最後の不等式は $0<\pi/5<\pi/3$ で $\cos(\pi/5)>1/2$ となることから従う。零類なら値は $1$ のはずなので、$[u]$ の像は非零である。
<!-- proof-end -->

この例は代数的な二項鎖 $R\xrightarrow{u}R$ に非零捩率が生じ得ることを示します。この行列を境界とする特定の滑らかなコボルディズムをここで構成したわけではありません。

## 7. 演習

<a id="ex-cbo9-a01"></a>

### CBO9-A01 交換子の計算
- Level: A

$R=\mathbb Z[G]$ とする。$r\in R$ に対し、$I+r e_{12}$ を三次行列の交換子として表せ。

<!-- solution-start -->
**詳細解答**

$X=r e_{13}$、$Y=e_{32}$ とすると $X^2=Y^2=YX=0$、$XY=r e_{12}$ である。まず $(I+X)(I+Y)=I+X+Y+XY$、次に右から $I-X$ を掛けると $I+Y+XY$ になる。最後に $I-Y$ を掛けると $I+XY$ となる。従って $(I+X)(I+Y)(I-X)(I-Y)=I+r e_{12}$ である。両因子は逆行列 $I-X,I-Y$ を持つので交換子である。
<!-- solution-end -->

<a id="ex-cbo9-a02"></a>

### CBO9-A02 二項鎖の偶奇
- Level: A

$R=\mathbb Z[G]$、$A$ を可逆な $n$ 次行列とする。次数3から2だけに $R^n\xrightarrow{A}R^n$ がある鎖と、次数4から3だけに同じ境界がある鎖の捩率を比較せよ。

<!-- solution-start -->
**詳細解答**

どちらも境界が全単射なので全次数で核と像が一致する。非零の収縮は下側から上側への $A^{-1}$ であり、上下で $AA^{-1}=A^{-1}A=I$、$s^2=0$ となる。[Whitehead torsion](#def-cbo9-torsion) は奇数から偶数への $d+s$ の類なので、前者では $T=A$、後者では $T=A^{-1}$ である。よってそれぞれ $[A]$ と $-[A]$ の像である。
<!-- solution-end -->

<a id="ex-cbo9-a03"></a>

### CBO9-A03 群元による変更
- Level: A

次数1から0への二項鎖の境界を $D=(g)$ とする。次数1の基底を右から $h$ 倍、次数0の基底を右から $k$ 倍する（$g,h,k\in G$）。新境界と捩率を求めよ。

<!-- solution-start -->
**詳細解答**

新しい出発基底の像は旧到着基底の $gh$ 倍である。旧到着基底は新到着基底の $k^{-1}$ 倍だから、新境界は $(k^{-1}gh)$ となる。これも群元なので逆は $(h^{-1}g^{-1}k)$ である。[Whitehead群](#def-cbo9-whitehead-group) では元の $[g]$ も新しい $[k^{-1}gh]$ も零である。積の順序を入れ替えていないことに注意する。
<!-- solution-end -->

<a id="ex-cbo9-a04"></a>

### CBO9-A04 収縮の条件
- Level: A

次数1から0への境界が $2$ 倍写像である整数自由鎖に収縮が存在しない理由を述べよ。

<!-- solution-start -->
**詳細解答**

次数0における [正規化された鎖収縮](#def-cbo9-contraction) の条件は $d_1s_0=1$ である。$s_0(1)=m\in\mathbb Z$ とすれば $2m=1$ が必要だが整数解はない。実際 $H_0=\mathbb Z/2\mathbb Z$ で非輪状ではない。可逆性を確認せず境界行列を捩率へ代入することはできない。
<!-- solution-end -->

<a id="ex-cbo9-b01"></a>

### CBO9-B01 三項鎖の収縮
- Level: B

$a\in R=\mathbb Z[G]$ とし、次数2,1,0の鎖の境界を

$$
d_2=\begin{pmatrix}-a\\1\end{pmatrix},
\qquad d_1=\begin{pmatrix}1&a\end{pmatrix}
$$

とする。非輪状性、収縮、捩率を求めよ。

<!-- solution-start -->
**詳細解答**

まず鎖複体の条件を確認する。$d_1d_2=-a+a=0$。$d_2z=0$ なら第二成分から $z=0$、$d_1(x,y)=x+ay=0$ なら $(x,y)=(-ay,y)=d_2 y$、また $d_1(r,0)=r$ である。よって全次数で [非輪状性](../CBO3/index.md#def-cbo3-acyclic) の核と像の一致（ここでは右加群上）が成り立つ。

$s_0=(1,0)^{\mathsf T}$、$s_1=(0,1)$ とする。$d_1s_0=1$、$s_1d_2=1$、$s_1s_0=0$ で、中央では

$$
d_2s_1+s_0d_1
=\begin{pmatrix}0&-a\\0&1\end{pmatrix}
+\begin{pmatrix}1&a\\0&0\end{pmatrix}
=I_2.
$$

偶数側を次数0,2の順に並べると

$$
T=\begin{pmatrix}1&a\\0&1\end{pmatrix}.
$$

[基本行列と安定直和のK1計算](#prop-cbo9-elementary-k1) で類は零、従って捩率は零である。
<!-- solution-end -->

<a id="ex-cbo9-b02"></a>

### CBO9-B02 別の収縮
- Level: B

[B01の鎖](#ex-cbo9-b01) で $s'_0=(1-ab,b)^{\mathsf T}$、$s'_1=(0,1)-b(1,a)$ と置く（$b\in R$）。収縮条件を検算し、$T'$ を求め、$[T']=0$ を直接確認せよ。

<!-- solution-start -->
**詳細解答**

$d_1s'_0=1-ab+ab=1$、$s'_1d_2=1-bd_1d_2=1$ である。また $s'_1s'_0=b-bd_1s'_0=0$ である。

[B01の収縮](#ex-cbo9-b01) を $s_0,s_1$ と書くと、$s'_0=s_0+d_2b$、$s'_1=s_1-bd_1$ だから

$$
d_2s'_1+s'_0d_1
=d_2s_1-d_2bd_1+s_0d_1+d_2bd_1=I.
$$

従って収縮であり、

$$
T'=\begin{pmatrix}1&a\\-b&1-ba\end{pmatrix}
=\begin{pmatrix}1&0\\-b&1\end{pmatrix}
\begin{pmatrix}1&a\\0&1\end{pmatrix}.
$$

二つの基本行列の積なので、[基本行列と安定直和のK1計算](#prop-cbo9-elementary-k1) により類は零である。非可換な場合にも右下は $1-ba$ であって $1-ab$ ではない。
<!-- solution-end -->

<a id="ex-cbo9-b03"></a>

### CBO9-B03 位数5の巡回群の逆元
- Level: B

第6節の単元 $u$ の逆元 $v=(-t-t^3)^4-3S$ を $1,t,\ldots,t^4$ の係数で書き、$uv$ の定数項を直接確かめよ。

<!-- solution-start -->
**詳細解答**

$t^5=1$ を使うと

$$
(-t-t^3)^4=t^4+4t^6+6t^8+4t^{10}+t^{12}
=4+4t+t^2+6t^3+t^4.
$$

従って $v=1+t-2t^2+3t^3-2t^4$ である。$u=-2+t+3t^2+t^3-2t^4$ だから積の定数項は指数和が5の倍数となる項だけを加えて

$$
(-2)1+1(-2)+3(3)+1(-2)+(-2)1=1.
$$

他の係数の消滅と両側逆の成立は [位数5の巡回群の非零類](#prop-cbo9-nonzero-unit) の直前の $S$ を用いた積の計算で確認できる。
<!-- solution-end -->

<a id="ex-cbo9-b04"></a>

### CBO9-B04 安定化と符号
- Level: B

可逆行列 $D$ を境界とする次数1から0の鎖に、次数4から3への境界 $I_m$ の二項鎖を直和する。偶奇の次数順で $T$ を求め、捩率を比較せよ。

<!-- solution-start -->
**詳細解答**

各鎖の境界は全単射なので直和も非輪状である。収縮はそれぞれ下側から上側への $D^{-1}$ と $I_m$ である。奇数側は次数1,3、偶数側は次数0,4の順であり、次数1から0へは $d_1=D$、次数3から4へは $s_3=I_m$ が作用する。従って $T=\operatorname{diag}(D,I_m)$ となる。[安定直和のK1計算](#prop-cbo9-elementary-k1) より類は $[D]+0=[D]$ であり、[Whitehead torsion](#def-cbo9-torsion) も同じである。
<!-- solution-end -->

<a id="ex-cbo9-c01"></a>

### CBO9-C01 単元の捩率を消せるか
- Level: C

$G$ を位数5の巡回群、[位数5の巡回群の非零類](#prop-cbo9-nonzero-unit) の単元を $u$ とする。次数1から0の境界が $\operatorname{diag}(u,t)$ の二項鎖を考える。

1. 非輪状性と捩率を求めよ。
2. 基本行列、符号付き群元による基底変更、基底交換、恒等境界の二項鎖の直和を有限回行って、捩率を零にできるか判定せよ。
3. 同じ境界を次数2から1に置いた二項鎖をさらに直和した場合を比較せよ。

<!-- solution-start -->
**詳細解答**

1. 逆行列は $\operatorname{diag}(v,t^{-1})$ であり、上下で核と像が一致する。[Whitehead torsion](#def-cbo9-torsion) と [安定直和のK1計算](#prop-cbo9-elementary-k1) から類は $[u]+[t]$ の像である。$[t]$ は商で零だから捩率は $[u]$ の像となる。
2. [収縮の選択独立性と基底変更公式](#thm-cbo9-torsion-independence) と恒等境界を直和する計算から、列挙された操作はどれも捩率を変えない。[位数5の巡回群の非零類](#prop-cbo9-nonzero-unit) の検出準同型で値は $(2\cos(\pi/5))^4>1$ となるので、零類には移れない。
3. 新しい鎖では奇数から偶数への写像が逆行列 $\operatorname{diag}(v,t^{-1})$ となる。直和の偶奇順で必要な並べ替えは Whitehead群で零であり、直和の公式により合計は $[u]+[t]-[u]-[t]=0$ である。零であることは代数的障害が消えたことを表し、特定の幾何的相殺をこの計算だけで構成したことにはならない。
<!-- solution-end -->

## 8. まとめ

非輪状な鎖から、収縮を使って偶奇間の可逆行列を作りました。安定化、行加算、向きや持上げの違いを商で消すと Whitehead群に値を持つ捩率になります。非輪状性が成立していても捩率が残る場合があります。次講ではこの障害の零性と高次元の滑らかな積構造との関係を学びます。
