# HCP5 曲線の積・射影空間・曲面の例と具体cycle class

## 1. 全射であることと、逆像を具体的に作ること

前講の[複素次元3以下の有理Hodge予想](../HCP4/index.md#thm-hcp4-low-dimension)によって、滑らかな複素射影曲面の有理Hodge類は全て代数的サイクルで実現できる。しかし定理は、その曲面上でどの曲線を選べば基底になるかまでは教えてくれない。

本講ではまず射影空間で幾何的な基底を選び、次に曲線二本の積で何が新しく現れるかを調べる。水平・垂直方向の曲線だけでは得られない類は、二つの曲線の一次コホモロジーの関係を記録している。

以下、全ての多様体は空でない滑らかな連結複素射影多様体とする。位相的な空間はその解析化を使う。$H^k(X)$ は有理係数特異コホモロジー、複素化後の型部分空間を $H^{p,q}(X)$ と書く。[有理Hodge類](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-hodge-class)の空間を $\operatorname{Hdg}^p(X)$、有理係数の[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)を $\operatorname{cl}_{\mathbb Q}$ と書く。

閉じた複素次元 $n$ の多様体上で、$\int_X w$ は最上次数 $2n$ のコホモロジー類 $w$ を複素向きの基本類で評価する記号である。積は[cup積](../../../幾何系/ATOP/ATOP31/index.md#def-atop31-cup)を表し、$\smile$ を省いて並べることもある。微分形式で代表を取る場合はくさび積に対応する。

## 2. 全コホモロジーが代数的な例

非負整数 $m,n$ に対し $X=\mathbb P^m\times\mathbb P^n$ とする。両因子の超平面類の引き戻しを $u,v$ とする（零次元因子では対応する類は零）。[射影空間の積のChow環と比較](../../CYC/CYC12/index.md#thm-cyc12-projective-product)から、奇数次数は零であり、

$$
H^{2*}(X)=\mathbb Q[u,v]/(u^{m+1},v^{n+1})
$$

となる。余次元 $p$ に対応する基底は、$i+j=p$、$0\le i\le m$、$0\le j\le n$ を満たす $u^iv^j$ である。

各単項式に対し、第一因子で独立な超平面 $i$ 枚、第二因子で独立な超平面 $j$ 枚を切り出す。得られるサイクルは

$$
Z_{ij}=\mathbb P^{m-i}\times\mathbb P^{n-j}
$$

であり、[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)から $\operatorname{cl}_{\mathbb Q}([Z_{ij}])=u^iv^j$ となる。各基底元が代数的であるから、[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)によって全ての偶数次数が対角型である。例えば $m=n=2$ なら

$$
\operatorname{Hdg}^2(X)=
\mathbb Q u^2\oplus\mathbb Q uv\oplus\mathbb Q v^2.
$$

$2u^2-3uv+v^2$ は、点と全射影平面の積の2倍、二本の直線の積の負の3倍、全射影平面と点の積の和として実現できる。前講で扱った四次元の中間次数でも、この特別な多様体では全ての類が代数的である。

曲面の別の例として $Y$ を $\mathbb P^2$ の一点のブローアップとする。[射影平面の一点ブローアップの交叉環](../../CYC/CYC12/index.md#thm-cyc12-plane-blowup)で、直線の引き戻し $H$ と例外因子 $E$ のコホモロジー類を $h,e$ と書くと、

$$
\operatorname{Hdg}^1(Y)=H^2(Y)=\mathbb Qh\oplus\mathbb Qe,
\quad h^2=o,\quad he=0,\quad e^2=-o,
$$

ここで $o$ は点の双対類である。例えば $3h-2e$ を実現する因子は $3H-2E$、その自己交叉数は

$$
\int_Y(3h-2e)^2=9-4=5.
$$

負の符号は例外因子の自己交叉から来る。因子の基底が分かれば、Hodge類の計算を交叉行列による計算へ落とせる。

## 3. 曲線二本の積の二次群を分ける

滑らかな連結複素射影曲線 $C,D$ を取り、$X=C\times D$ とする。射影を $p_C,p_D$ とし、$P\in C,Q\in D$ を固定する。$\eta_C,\eta_D$ はそれぞれ点の双対類で、積分が1となる二次類である。

$$
u=p_C^*\eta_C,\qquad v=p_D^*\eta_D.
$$

$u$ は垂直因子 $\{P\}\times D$、$v$ は水平因子 $C\times\{Q\}$ のサイクル類である。外積と双対性の両立（[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)の証明で用いた性質）によって、この対応の向きが定まる。

$V_C=H^1(C)$、$V_D=H^1(D)$ と置く。$a\boxtimes b=p_C^*a\smile p_D^*b$ と書き、テンソルと対応させる。一次類を一つずつ選ぶと二次類になるため、二つの方向の因子だけでは足りない可能性がある。

<a id="prop-hcp5-curve-product-hodge"></a>

<!-- formal-statement-start -->
> **命題（曲線積の二次Hodge類の分解）**
>
> $C,D$ を滑らかな連結複素射影曲線、$u,v$ を各点の双対類の対応する射影による引き戻しとする。$V_C=H^1(C;\mathbb Q)$、$V_D=H^1(D;\mathbb Q)$ とする。外積による同一視の下で

$$
H^2(C\times D;\mathbb Q)
=\mathbb Q u\oplus(V_C\otimes_{\mathbb Q}V_D)\oplus\mathbb Q v.
$$

> さらに有理Hodge類は

$$
\operatorname{Hdg}^1(C\times D)=
\mathbb Q u\oplus W\oplus\mathbb Q v,
$$

$$
W=(V_C\otimes_{\mathbb Q}V_D)\cap
\bigl(H^{1,0}(C)\otimes H^{0,1}(D)
\oplus H^{0,1}(C)\otimes H^{1,0}(D)\bigr)
$$

> と分解する。最後の共通部分は複素化したテンソル積の中で取る。
<!-- formal-statement-end -->

### 証明の見取り図

次数を $2+0,1+1,0+2$ に分ける。一次類の外積はHodge型の添字を加えるため、混合成分の中で $(1,1)$ 型になるのは異なる型を組み合わせた二つの部分だけである。

<!-- proof-start -->
### 証明

両因子は複素向きを持つ閉じた実二次元多様体であり、コンパクトな滑らかな多様体なので有限CW型である。

以下で使う有理係数の双対性は、[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)の整数係数のcap積同型を $\mathbb Q$ に係数拡張したものである。有限CW型では有限自由な胞体鎖複体で計算でき、$\mathbb Q$ へのテンソル積は完全なのでホモロジー・コホモロジーの両方で係数拡張が同型を保つ。さらに体上のコホモロジーはホモロジーの線形双対なので、cap積同型と評価の両立により $\int_C xy$ は補次数間の非退化な組を与える。$D$ についても同じである。

[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)から $H^2(C)=\mathbb Q\eta_C$、$H^2(D)=\mathbb Q\eta_D$。連結性から両方の零次群は $\mathbb Q$ である。

[有限型コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)を体 $\mathbb Q$、全次数2に適用するとTor項は零であり、

$$
H^2(X)\cong
(H^2(C)\otimes H^0(D))
\oplus(H^1(C)\otimes H^1(D))
\oplus(H^0(C)\otimes H^2(D)).
$$

第一と第三の生成元は定義から $u,v$ である。これで有理分解が得られた。

複素係数では[コンパクトKähler多様体のHodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)を各因子と積に使える。閉じた純型の形式を各因子から引き戻してくさび積を取ると、閉じた $(p+r,q+s)$ 型の形式になる（正則射影は型を保存する）。[Künneth同型](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)でこれらの外積は全空間の基底を与え、Hodge型の直和性から型ごとの部分を尽くす。

点類 $u,v$ は余次元1の代数的サイクル類なので、[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)から型は $(1,1)$ である。混合成分の複素化は型の組合せで

$$
\begin{aligned}
(V_C\otimes V_D)_{\mathbb C}
={}&H^{1,0}(C)\otimes H^{1,0}(D)\\
&\oplus H^{1,0}(C)\otimes H^{0,1}(D)\\
&\oplus H^{0,1}(C)\otimes H^{1,0}(D)\\
&\oplus H^{0,1}(C)\otimes H^{0,1}(D).
\end{aligned}
$$

順に型は $(2,0),(1,1),(1,1),(0,2)$ である。従って有理分解のうち混合成分が中央二つに入ることが、全体の類が $(1,1)$ 型となるための必要十分条件である。
<!-- proof-end -->

例えば $C=\mathbb P^1$ なら一次群は零なので、$W=0$。このとき $\operatorname{Hdg}^1(X)=\mathbb Q u\oplus\mathbb Q v$ であり、水平・垂直の二因子だけで十分である。

両因子に一次群があるとき、複素ベクトル空間としての中央二成分の次元と、その中に入る有理テンソルの次元を区別する必要がある。

## 4. 混合成分を線形写像として読む

曲線 $D$ の一次群には、[双線形形式](../../../基礎科目/LA/LA3E/index.md#def-la3e-bilinear-form)の定義で係数体を $\mathbb Q$ とした次の交代形式

$$
B_D(b,y)=\int_D b\smile y
$$

がある。[cup積の次数付き可換性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)から $B_D(b,y)=-B_D(y,b)$、[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)から非退化である。

[交代性](../../../基礎科目/LA/LA3D/index.md#def-la3d-alternating-form)は二変数の場合 $B_D(b,b)=0$ を意味し、有理係数では反対称性と同値である。

[双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form)も係数体を有理数に読み替える。全ての $y$ との値が零になる $b$ は零だけという意味であり、交代形式では第二変数についても同じ条件になる。これは二変数に複素共役を入れない双線形形式であって、Hermitian形式や正定値内積ではない。

二つの一次類を掛けたテンソルを、第二因子の一次類とのこの積で第一因子の一次類へ変換する。ここで型保存とは、有理線形写像を複素線形に拡張したとき、$(1,0)$ 型の元は $(1,0)$ 型へ、$(0,1)$ 型の元は $(0,1)$ 型へ写ることをいう。これにより混合成分を行列で扱える。

<a id="prop-hcp5-mixed-hom"></a>

<!-- formal-statement-start -->
> **命題（混合Hodge類と型保存写像）**
>
> $C,D$ を滑らかな連結複素射影曲線とし、$V_C,V_D,W$ は[曲線積の二次Hodge類の分解](#prop-hcp5-curve-product-hodge)で定めたものとする。$t=\sum_i a_i\otimes b_i\in V_C\otimes V_D$ に対し

$$
T_t(y)=\sum_i a_i\int_D b_i\smile y,\qquad y\in V_D
$$

> と置く。この写像は有理線形同型

$$
V_C\otimes V_D\ \cong\ \operatorname{Hom}_{\mathbb Q}(V_D,V_C)
$$

> を与える。その制限は $W$ と、複素化が $(1,0),(0,1)$ の各型を保存する有理線形写像の空間との同型である。
<!-- formal-statement-end -->

### 証明の見取り図

第二因子の非退化な交代形式でテンソルの第二成分を線形汎関数に置き換える。型の判定では、$(1,0)$ と $(0,1)$ の間の積だけが最上次数に寄与することを使う。

<!-- proof-start -->
### 証明

まず $(a,b)\mapsto(y\mapsto aB_D(b,y))$ は両変数について有理双線形なので、テンソル積の普遍性によって $t\mapsto T_t$ は表示の選び方によらず定まる。

$V_D$ の基底を $d_1,\dots,d_s$ とする。[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)によって $b\mapsto B_D(b,-)$ は双対空間への同型なので、$B_D(d_i^\#,d_j)=\delta_{ij}$ となる $d_i^\#$ が一意に存在する。

任意の有理線形写像 $T:V_D\to V_C$ に対し

$$
t_T=\sum_{i=1}^s T(d_i)\otimes d_i^\#
$$

と置くと $T_{t_T}(d_j)=T(d_j)$ となる。逆にテンソルは第二因子を基底 $d_i^\#$ で展開できるので $t=\sum_i a_i\otimes d_i^\#$ と書ける。このとき $T_t(d_j)=a_j$ であり、逆構成が元のテンソルを返す。

複素化して型を確認する。曲線の上では二つの $(1,0)$ 型の形式の積は $(2,0)$ 型となり零である。同じ理由で二つの $(0,1)$ 型の積も零である。従って $B_D$ は各型と同じ型の組で零となる。全体の非退化性から異なる型の間の組は非退化である。例えば $b\in H^{1,0}(D)$ が $H^{0,1}(D)$ の全てと直交すれば、既に $H^{1,0}(D)$ の全てとも直交するため $b=0$ となる。逆の型についても同じ論法が適用できる。

このため $H^{1,0}(C)\otimes H^{0,1}(D)$ の成分は、$H^{1,0}(D)$ から $H^{1,0}(C)$ への写像に対応する。もう一つの混合型も $H^{0,1}(D)$ から $H^{0,1}(C)$ への写像に対応する。

残りの二成分は逆の型への写像を与える。具体的に $H^{1,0}(C)\otimes H^{1,0}(D)$ は $H^{0,1}(D)\to H^{1,0}(C)$ に、$H^{0,1}(C)\otimes H^{0,1}(D)$ は $H^{1,0}(D)\to H^{0,1}(C)$ に対応する。非退化性により各成分の対応が同型なので、逆の型への写像が両方零となることと、この二成分がともに零となることは同値である。

従って複素化が各型を保存する条件と $t\in W$ は同値である。もとの同型は有理係数で成立しているため、有理部分にも制限できる。
<!-- proof-end -->

例えば $C=D$ で $V_C$ の恒等写像は型を保存する。従って一次群が非零なら $W$ に非零の元が存在する。次節でこのテンソルを幾何的に実現する。

## 5. 対角とグラフはどの類を与えるか

正則写像 $f:C\to D$ のグラフを

$$
\Gamma_f=\{(c,f(c)):c\in C\}
$$

と書く。[正則グラフの閉性と代数化](../../CAG/CAG1-09/index.md#prop-cag1-09-graph-algebraization)から、これは代数的な閉部分多様体である。第一射影の制限がグラフ埋込みの逆であり、解析的に $C$ と同型なので滑らかな曲線である。

写像の次数 $d$ は最上次コホモロジーで $f^*\eta_D=d\eta_C$ となる数である。整数係数の点の双対類を使うと整数であり、定数写像では一次元曲線から一点を経由するため $d=0$ となる。

正則写像の引き戻しは閉じた純型の微分形式を同じ型の閉形式へ移すので、$f^*:V_D\to V_C$ は型を保存する。

<a id="prop-hcp5-graph-class"></a>

<!-- formal-statement-start -->
> **命題（曲線のグラフのサイクル類）**
>
> $C,D$ を滑らかな連結複素射影曲線、$f:C\to D$ を正則写像とする。$u,v$ を各点の双対類の引き戻し、$d$ を $f$ の写像度、$\Gamma_f$ を $f$ のグラフとする。$t_f$ を[混合Hodge類と型保存写像](#prop-hcp5-mixed-hom)の同型で $f^*:H^1(D;\mathbb Q)\to H^1(C;\mathbb Q)$ に対応するテンソルとする。このとき

$$
\operatorname{cl}_{\mathbb Q}([\Gamma_f])=du+v+t_f.
$$

<!-- formal-statement-end -->

### 証明の見取り図

未知のサイクル類を $Au+Bv+t$ と分解し、$u,v$、一次類の外積との交叉を測る。グラフ上への引き戻しは第一因子では恒等写像、第二因子では $f$ である。

<!-- proof-start -->
### 証明

曲線のグラフの埋込み $j:C\to X$ は $p_Cj=1_C,p_Dj=f$ を満たす。サイクル類は基本類のPoincaré双対なので、任意の $w\in H^2(X)$ について

$$
\int_X\operatorname{cl}_{\mathbb Q}([\Gamma_f])\,w
=\int_C j^*w
$$

が成立する。[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)と双対性による基本類上の評価である。

$u^2=v^2=0$ は各曲線の四次群が零であるためであり、$\int_X uv=1$ は外積の基本類上の評価から従う。混合成分と $u,v$ の積は片側の次数が3になるので零である。

$\operatorname{cl}_{\mathbb Q}([\Gamma_f])=Au+Bv+t$ と置き、上の式で $w=u,v$ を順に代入する。

$$
B=\int_C\eta_C=1,\qquad
A=\int_Cf^*\eta_D=d.
$$

次に $x\in V_C,y\in V_D$ とし $w=x\boxtimes y$ とする。$t=\sum_i a_i\boxtimes b_i$ に対して、[cup積の次数付き可換性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)により、次数1の $b_i$ と $x$ を交換するため負号が出る。

$$
\begin{aligned}
\int_X t(x\boxtimes y)
&=-\sum_i\left(\int_C a_ix\right)
            \left(\int_D b_iy\right)\\
&=\sum_i\left(\int_C xa_i\right)
           \left(\int_D b_iy\right)\\
&=\int_C x\,T_t(y).
\end{aligned}
$$

一方 $\int_C j^*(x\boxtimes y)=\int_C x\,f^*y$ である。従って全ての $x,y$ について $\int_C x(T_t(y)-f^*y)=0$。[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)の非退化性から $T_t=f^*$ である。前節の同型の単射性によって $t=t_f$ が従う。
<!-- proof-end -->

特に $C=D$、$f=1_C$ ならグラフは対角 $\Delta_C$ である。

$V_C$ の次元を $2g$ とする。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)と複素共役から

$$
g=\dim_{\mathbb C}H^{1,0}(C)
$$

である。交代形式の非退化性により、有理基底 $a_1,b_1,\dots,a_g,b_g$ を

$$
\int_C a_i b_j=\delta_{ij},\qquad \int_C a_i a_j=\int_C b_i b_j=0
$$

となるように取れる。

実際、非零 $a_1$ に対して積が非零の $b_1$ を選び、積が1になるよう定数倍する。この二次元部分は非退化なので直交補空間へ分解できる。具体的に $B_C(x,y)=\int_C xy$ と置くと、任意の $x$ から
$$
x_0=x-B_C(x,b_1)a_1+B_C(x,a_1)b_1
$$
を作れば $B_C(x_0,a_1)=B_C(x_0,b_1)=0$ となる。二次元部分とその直交補の共通部分は零であり、補空間上でも全ての元と直交する元は全空間と直交するので零である。同じ操作を次元が二つずつ減る補空間で繰り返すと基底を得る。

任意の $y=\sum_i(r_i a_i+s_i b_i)$ について

$$
\int_C b_i y=-r_i,\qquad \int_C a_i y=s_i.
$$

従って恒等写像に対応するテンソルは

$$
t_\Delta=\sum_{i=1}^g(-a_i\boxtimes b_i+b_i\boxtimes a_i),
$$

$$
\operatorname{cl}_{\mathbb Q}([\Delta_C])=u+v+t_\Delta.
$$

$g>0$ なら $t_\Delta$ は非零である。対角は水平・垂直因子の線形結合だけでは表せないことが分かる。

交叉数も求められる。異なる添字 $i\ne j$ の項の積は第一因子の積が零なので消える。同じ添字で二つの項を掛けると、因子交換の負号と係数の負号が打ち消し合い、残る $b_i a_i=-\eta_C$ が負号を与える。従って

$$
(-a_i\boxtimes b_i)(b_i\boxtimes a_i)
=(a_i b_i)\boxtimes(b_i a_i)=-uv.
$$

各項の二乗は零で、全次数2の二項の積は可換である。よって $t_\Delta^2=-2g\,uv$。水平・垂直因子と混合成分の積が零であることから

$$
\int_{C\times C}\operatorname{cl}_{\mathbb Q}([\Delta_C])^2
=2-2g.
$$

この数は $g=0$ では2、$g=1$ では0、$g\ge2$ では負となる。

## 6. Jacobian間の準同型との対応

前節の $T_t$ は一次群の写像だった。一次群とその型を一つの幾何的対象にまとめると、どの混合類が存在するかを曲線の間の関係として理解できる。

滑らかな連結複素射影曲線 $C$ に対し、$U_C=H^{1,0}(C)$ を正則微分形式の空間と同一視する（曲線上の正則一次形式は閉じており、[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)の $(1,0)$ 成分を与える）。$U_C^*$ はその複素線形双対である。各整数一次ホモロジー類 $\gamma$ は閉曲線に沿う積分

$$
\omega\longmapsto\int_\gamma\omega
$$

によって $U_C^*$ の元を与える。これらの像の集合を $\Lambda_C$ とする。格子とは、実ベクトル空間の実基底の整数線形結合全体である。複素ベクトル空間をそのような格子で割った商は複素トーラスになる。例えば $\mathbb C/(\mathbb Z+i\mathbb Z)$ は複素次元1のトーラスである。

<a id="ref-hcp5-jacobian-period"></a>

### Jacobianの周期格子表示（引用する定理）

ここで古典的Jacobian理論の入力を用いる。滑らかな連結複素射影曲線では、上の積分で定めた準同型は $H_1(C;\mathbb Z)$ を格子 $\Lambda_C$ と同一視し、

$$
J(C)=U_C^*/\Lambda_C
$$

は射影的な複素トーラス（Jacobian多様体）である。正則な加法的群準同型を射とする。射影性は任意の複素トーラスについて成立する性質ではない。

この入力は J. S. Milne, [Jacobian Varieties](https://www.jmilne.org/math/articles/1986c.pdf), in *Arithmetic Geometry* (1986), §2, p.173, Theorem 2.5 とその直前の古典的構成に基づく。周期格子の構成と代数的Jacobianとの比較の一般理論はここでは引用し、以下の準同型の対応を証明する。種数0の場合は $U_C=0$ で $J(C)$ は一点である。

<a id="thm-hcp5-jacobian-hom"></a>

<!-- formal-statement-start -->
> **定理（曲線積の混合Hodge類とJacobian間の準同型）**
>
> $C,D$ を滑らかな連結複素射影曲線とする。$J(C),J(D)$ を周期格子で構成したJacobian多様体とし、$\operatorname{Hom}(J(C),J(D))$ を代数的な群準同型の加法群とする。[曲線積の二次Hodge類の分解](#prop-hcp5-curve-product-hodge)の混合成分 $W$ は有理ベクトル空間として

$$
W\cong\operatorname{Hom}(J(C),J(D))\otimes_{\mathbb Z}\mathbb Q
$$

> と同型である。従って有理Hodge類の次元は

$$
\dim_{\mathbb Q}\operatorname{Hdg}^1(C\times D)
=2+\dim_{\mathbb Q}\bigl(\operatorname{Hom}(J(C),J(D))\otimes\mathbb Q\bigr).
$$

<!-- formal-statement-end -->

### 証明の見取り図

型を保存する有理コホモロジー写像の分母を払うと、双対側で整数周期格子を保存する複素線形写像が得られる。これは商トーラスの準同型へ降りる。逆に準同型を商写像の上へ持ち上げれば、周期格子の写像を通じて元の型保存写像を復元できる。

<!-- proof-start -->
### 証明

[混合Hodge類と型保存写像](#prop-hcp5-mixed-hom)により、$t\in W$ から型を保存する有理写像 $T:V_D\to V_C$ を得る。

整数一次コホモロジーは有限階数自由群である（[コホモロジーの普遍係数定理](../../../幾何系/ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)の次数1では $H_0=\mathbb Z$ なのでExt項が消える）。また、周期格子の記述により一次ホモロジーも自由で有限階数である。従って整数基底で表した $T$ の有理行列の分母を払う正整数 $N$ が存在する。

$S=NT$ は $H^1(D;\mathbb Z)$ を $H^1(C;\mathbb Z)$ に写す。ここで整数格子は各有理一次コホモロジー内の整数係数部分であり、周期格子 $\Lambda_C,\Lambda_D$ とは双対側で区別する。型を保存するので $S_{\mathbb C}$ は $U_D\to U_C$ の複素線形写像 $S^{1,0}$ を誘導する。その双対を

$$
F=(S^{1,0})^*:U_C^*\to U_D^*
$$

と置く。$S$ の整数格子上の写像をホモロジー側に双対化した写像を $S_*:H_1(C;\mathbb Z)\to H_1(D;\mathbb Z)$ とする。[コホモロジーの普遍係数定理](../../../幾何系/ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)と有限自由性によりこの双対が定まる。任意の整数一次ホモロジー類 $\gamma$ と $\omega\in U_D$ に対し、

$$
F(\lambda_\gamma)(\omega)
=\int_\gamma S^{1,0}\omega
=\int_{S_*\gamma}\omega,
$$

ここで $\lambda_\gamma\in\Lambda_C$ は正則形式の積分で定めた像である。従って $F(\Lambda_C)\subseteq\Lambda_D$ であり、商への写像

$$
\varphi:J(C)\to J(D),\qquad [z]\mapsto[F(z)]
$$

が代表元によらず定まる。複素線形性から正則で、加法も保存する。[射影多様体間の正則写像の代数性](../../CAG/CAG1-09/index.md#thm-cag1-09-morphism-algebraic)を上で引用した射影的Jacobianに適用すると、$\varphi$ は代数的な群準同型となる。$T$ には $\varphi/N$ を有理化した準同型群の元として対応させる。

逆に正則群準同型 $\varphi$ を取る。商写像を

$$
q_C:U_C^*\to J(C),\qquad q_D:U_D^*\to J(D)
$$

とする。格子は離散なので各点の十分小さい近傍が格子移動による別の近傍と交わらず、商写像は[被覆写像](../../../幾何系/ATOP/ATOP5/index.md#def-atop5-covering-map)である。両方の被覆空間はベクトル空間で単連結なので、[普遍被覆](../../../幾何系/ATOP/ATOP9/index.md#def-atop9-universal-cover)になっている。

$U_C^*$ はベクトル空間なので単連結である。任意の $z$ への道を原点から取り、$\varphi\circ q_C$ による像の道を [道の持上げ](../../../幾何系/ATOP/ATOP5/index.md#thm-atop5-path-lifting)で $0\in U_D^*$ から持ち上げ、その終点を $F(z)$ とする。

道を変えても単連結性により端点固定ホモトピーで結ばれ、[持上げの終点の不変性](../../../幾何系/ATOP/ATOP5/index.md#cor-atop5-endpoint-invariance)から終点は変わらない。

点 $z$ の近くでは、像が一つの被覆近傍に入るように小さい凸近傍を取る。原点から $z$ への道に近傍内の線分を付け足せば、終点の持上げは $F(z)$ を含むシートの局所逆で与えられるので連続である。

このように $\varphi\circ q_C$ は原点を原点へ写す持ち上げ

$$
F:U_C^*\to U_D^*
$$

を持つ。局所的に $q_D$ は双正則なので、$F$ も正則である。

$$
F(z+w)-F(z)-F(w)\in\Lambda_D
$$

が成り立つ。左辺は連結な $U_C^*\times U_C^*$ から離散集合への連続写像であり、$(0,0)$ で零なので恒等的に零である。従って $F$ は加法的である。

$$
F(z+h)-F(z)=F(h)
$$

で $z$ を固定し、増分 $h\in U_C^*$ について $h=0$ で複素微分する。$dF_z:U_C^*\to U_D^*$ は点 $z$ での微分を表すので、左辺の微分は $dF_z$、右辺は $dF_0$ である。

任意の $z$ に対し実変数 $s\in[0,1]$ を動かす道 $s\mapsto sz$ に連鎖律を使うと

$$
\frac{d}{ds}F(sz)=dF_{sz}(z)=dF_0(z).
$$

従って $F(z)-F(0)=\int_0^1 dF_0(z)\,ds=dF_0(z)$。$F(0)=0$ なので $F=dF_0$ は複素線形である。また $q_C(\lambda)=0$ なら $q_D(F(\lambda))=0$ だから $F$ は格子を保つ。

周期格子の同一視で $F$ は整数ホモロジー写像を誘導し、その双対 $S$ は整数コホモロジー写像になる。

有限次元の二重双対を元の空間と同一視して、任意の $\omega\in U_D$ に対する双対写像を

$$
F^*\omega=\omega\circ F\in U_C
$$

と書く。この元と $S_{\mathbb C}\omega$ は全ての整数周期上で一致する。整数一次ホモロジー類が複素一次ホモロジーを張り、コホモロジーとの評価が非退化だから、両者は同じ類である。

従って $S_{\mathbb C}$ は $(1,0)$ 型を保存し、整数写像なので共役と可換であり $(0,1)$ 型も保存する。

二つの構成は互いに逆である。第一の構成は元の整数格子写像から $F$ を作り、第二の構成は同じ $F$ の格子作用から元の写像を復元する。逆方向では、格子上の写像が同じ二つの複素線形写像は格子が実ベクトル空間を張るため一致する。よって整数準同型と整数型保存写像は加法群として同型である。

この同型を有理化する。任意の有理型保存写像の分母を払えるので有理側で全射である。有理化された整数写像を $S/N$ と表すと、それが有理写像として零なら $S=0$ である。従って有理化も単射である。別の分母 $M$ を使った整数写像 $S'=MT$ に対しては $MS=NS'$ が成立するため、対応する準同型も有理化すれば $\varphi/N=\varphi'/M$ となる。

最初のテンソルとの同型を合成して主張を得る。水平・垂直の二成分の次元はそれぞれ1なので、前節の分解から次元公式が従う。
<!-- proof-end -->

例えば $C=D$ で $g>0$ とし、$T=(1/2)I$ を取る。これは型を保存するが整数格子は保たない。$N=2$ で分母を払うと $S=I$ となり、双対写像も恒等写像、商での準同型も $1_{J(C)}$ である。従って対応する有理準同型は $(1/2)1_{J(C)}$ であって、商トーラス上に一意な半分を選ぶ写像ではない。

これは曲線の積の混合Hodge類を記述する結果であり、任意の高次元多様体のHodge類の記述ではない。曲線積の混合類が代数的因子の有理線形結合で表されること自体は[余次元1の有理Hodge予想](../HCP3/index.md#thm-hcp3-rational-divisors)で既に保証されている。任意のJacobian間の準同型が元の二曲線間の単一の写像から来るとは限らないため、グラフだけで全てを生成すると主張する必要はない。

## 7. 楕円曲線の積で有理条件を実際に解く

複素数 $\tau$ の虚部を正とする。一次元複素トーラス

$$
E_\tau=\mathbb C/(\mathbb Z+\tau\mathbb Z)
$$

が滑らかな複素射影曲線となる古典的な事実を使う。

射影性の判定には、格子上整数値を取り、複素構造に不変で、$B(z,iz)>0$（$z\ne0$）を満たす実双線形交代形式 $B$ を探す（ここでは[双線形形式](../../../基礎科目/LA/LA3E/index.md#def-la3e-bilinear-form)の実係数の場合を用いる）。

ここでは格子の順序付き実基底 $1,\tau$ に対して

$$
B(1,\tau)=1,\qquad B(\tau,1)=-1,
\qquad B(1,1)=B(\tau,\tau)=0
$$

と定める。$\operatorname{Im}\tau>0$ だから $1,\tau$ は実基底であり、これらの値から実双線形に拡張すると、

$$
B(z,w)=\frac{\operatorname{Im}(\overline z w)}{\operatorname{Im}\tau}
$$

となる。格子の元を整数 $m,n,p,q$ によって表すと、

$$
z=m+n\tau,\qquad w=p+q\tau,\qquad B(z,w)=mq-np\in\mathbb Z
$$

となる。また複素構造との両立性と正値性は、

$$
B(iz,iw)=B(z,w),\qquad B(z,iz)=\frac{|z|^2}{\operatorname{Im}\tau}>0\quad(z\ne0)
$$

で確認できる。したがって複素トーラスの射影性の判定（Riemannの定理、Milne, [Introduction to Shimura Varieties](https://jmilne.org/math/articles/2005aX.pdf), §6, p.71, Theorem 6.7）を適用できる。

実座標と一次コホモロジー類を

$$
z=x+\tau y,\qquad a=[dx],\qquad b=[dy]
$$

と置く。$x,y\in\mathbb R$ は実座標で、$\tau$ は固定する。$dx,dy$ はそれぞれ座標関数の微分であり、$[dx],[dy]$ は微分形式のコホモロジー類を表す。

格子移動は実座標を整数だけ変えるので微分形式は不変である。基本周期の道を、実変数 $0\le s\le1$ を使って

$$
c_1(s)=[s],\qquad c_2(s)=[s\tau]
$$

と書く。各道への引き戻しは

$$
(c_1^*dx,c_1^*dy)=(ds,0),\qquad
(c_2^*dx,c_2^*dy)=(0,ds)
$$

となる。各周期に対する積分は順に $(1,0)$ と $(0,1)$ である。

従って $a,b$ は有理一次群の基底である（[トーラスの整数係数コホモロジー環](../../../幾何系/ATOP/ATOP32/index.md#thm-atop32-torus-ring)）。複素向きは $\operatorname{Im}\tau>0$ により $dx\wedge dy$ の向きと一致する。実座標の単位正方形が境界の同一視によってトーラスを覆うため、積分は

$$
\int_{[0,1]^2}dx\wedge dy=\int_0^1\left(\int_0^1 1\,dx\right)dy=1
$$

となる。

$$
\int_{E_\tau} ab=1,\qquad
H^{1,0}(E_\tau)=\mathbb C(a+\tau b).
$$

最後の等式は $dz=dx+\tau dy$ が正則な非零形式であり、正則形式を $f(z)dz$ と書くと $f$ は格子周期的な整関数なので有界、従って定数となることから分かる。

### 7.1 同じ正方格子の場合

$C=D=E_i$ とし、両因子の基底を対応する $a,b$ とする。[混合Hodge類と型保存写像](#prop-hcp5-mixed-hom)により、求める混合成分は一次コホモロジーの有理線形写像で二つの型を保存するものに対応する。

以下の行列は $T:V_D\to V_C$ の基底 $(a_D,b_D),(a_C,b_C)$ に関する列表示で、添字は因子が明らかなとき省略する。すなわち

$$
T(a_D)=ra_C+tb_C,\qquad T(b_D)=sa_C+wb_C
$$

である。有理行列

$$
T=\begin{pmatrix}r&s\\t&w\end{pmatrix}
$$

が型を保存するかを調べる。$H^{1,0}$ の生成元の座標は列ベクトル $(1,i)^{\mathsf T}$ である。複素化した写像は

$$
T(a_D+ib_D)=(r+si)a_C+(t+wi)b_C
$$

となる。これが $\lambda(a_C+ib_C)$ となる複素数 $\lambda$ が存在する条件は、第一係数から $\lambda=r+si$、第二係数から次の等式を得ることと同値である。

$$
t+wi=i(r+si)=-s+ri
$$

が必要十分である。係数は有理実数なので $t=-s,w=r$。実係数行列は複素共役と可換なので、$(1,0)$ 型を保存すれば、その共役である $(0,1)$ 型も保存する。

従って $W$ は有理次元2で、恒等写像と

$$
T_i=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
$$

に対応する。$f_i:E_i\to E_i$ を $[z]\mapsto[iz]$ とすれば、格子を保存し、$iz=-y+ix$ だから座標写像は $(x,y)\mapsto(-y,x)$ であり、座標の微分を引き戻すと $f_i^*dx=d(-y)=-dy$、$f_i^*dy=dx$ となるので $f_i^*=T_i$ である。この $f_i$ は正則な自己同型で次数1である。

[曲線のグラフのサイクル類](#prop-hcp5-graph-class)から、$\Gamma_i$ を $f_i$ のグラフとして

$$
\begin{aligned}
\operatorname{cl}_{\mathbb Q}([\Delta])&=u+v-a\boxtimes b+b\boxtimes a,\\
\operatorname{cl}_{\mathbb Q}([\Gamma_i])&=u+v+a\boxtimes a+b\boxtimes b.
\end{aligned}
$$

第二式では $T_i(a)=-b,T_i(b)=a$ を $t_T=-T(a)\boxtimes b+T(b)\boxtimes a$ に代入した。従って

$$
\operatorname{Hdg}^1(E_i\times E_i)=
\mathbb Q u+\mathbb Q v+
\mathbb Q\operatorname{cl}_{\mathbb Q}([\Delta])+
\mathbb Q\operatorname{cl}_{\mathbb Q}([\Gamma_i])
$$

であり、右辺は直和で次元4である。実際、混合部分へ射影すれば後二項は独立であり、前二項も[曲線積の二次群のKünneth分解](#prop-hcp5-curve-product-hodge)から独立である。

### 7.2 複素次元が同じでも有理類の数が違う場合

次に $C=E_i,D=E_{i\sqrt2}$ とする。各因子の一次群の有理基底は上と同じ座標で取るが、型直線が異なる。

$T:V_D\to V_C$ の行列を先ほどと同じ文字で表す。$T(a_D+i\sqrt2 b_D)$ の展開は

$$
T(a_D+i\sqrt2 b_D)=(r+si\sqrt2)a_C+(t+wi\sqrt2)b_C
$$

である。これが $a_C+ib_C$ の複素数倍となるための条件は

$$
t+wi\sqrt2=i(r+si\sqrt2)=-s\sqrt2+ri.
$$

従って $t=-s\sqrt2,r=w\sqrt2$。全成分が有理であり $\sqrt2$ は無理数なので $t=s=r=w=0$。よって $W=0$ であり、

$$
\operatorname{Hdg}^1(E_i\times E_{i\sqrt2})
=\mathbb Q u\oplus\mathbb Q v.
$$

どちらの積でも複素Hodge数 $h^{1,1}=\dim_{\mathbb C}H^{1,1}$ は4である。実際、水平・垂直の型が各1次元で、混合型の二成分も各1次元である。しかし有理Hodge類の次元は前者が4、後者が2である。型の複素次元だけから有理類の数を決められないことが、この計算で具体的に見えた。

## 8. 演習

### Level A

<a id="ex-hcp5-a1"></a>

#### HCP5-A1 射影空間の積の中間次数

- Level: A

$X=\mathbb P^2\times\mathbb P^3$ の余次元3の有理Hodge類の基底と、それを実現するサイクルを求めよ。

<!-- solution-start -->
### 詳細解答

[射影空間の積のChow環と比較](../../CYC/CYC12/index.md#thm-cyc12-projective-product)で、第一・第二の超平面類を $u,v$ とすれば $u^3=v^4=0$ である。$i+j=3$ の解のうち $0\le i\le2,0\le j\le3$ を満たすのは $(0,3),(1,2),(2,1)$ である。したがって基底とサイクルは

| 基底 | サイクル |
| --- | --- |
| $v^3$ | $\mathbb P^2\times\{\mathrm{pt}\}$ |
| $uv^2$ | $\mathbb P^1\times\mathbb P^1$ |
| $u^2v$ | $\{\mathrm{pt}\}\times\mathbb P^2$ |

である。各サイクルは複素次元2なので全体の次元5との差は3である。全ての基底元が代数的で、六次コホモロジーを張るため、これらは有理Hodge類の基底でもある。
<!-- solution-end -->

<a id="ex-hcp5-a2"></a>

#### HCP5-A2 曲面の交叉数

- Level: A

射影平面の一点ブローアップで $D=4H-E,F=2H+3E$ とする。交叉数 $D\cdot F$、$F^2$ を求めよ。

<!-- solution-start -->
### 詳細解答

[射影平面の一点ブローアップの交叉環](../../CYC/CYC12/index.md#thm-cyc12-plane-blowup)から $H^2=o,HE=0,E^2=-o$、$\deg o=1$ である。

$$
DF=8H^2+10HE-3E^2=11o,
$$

$$
F^2=4H^2+12HE+9E^2=-5o.
$$

従って交叉数は順に11と $-5$ である。例外因子の二乗が負なので、係数の平方を単純に足す計算ではない。
<!-- solution-end -->

<a id="ex-hcp5-a3"></a>

#### HCP5-A3 射影直線と曲線の積

- Level: A

$C=\mathbb P^1$、$D$ を任意の滑らかな連結複素射影曲線とする。$C\times D$ の $\operatorname{Hdg}^1$ の次元と二つの基底の交叉行列を求めよ。

<!-- solution-start -->
### 詳細解答

$H^1(\mathbb P^1)=0$ なので[曲線積の二次Hodge類の分解](#prop-hcp5-curve-product-hodge)の混合成分は零となる。従って基底は $u,v$ で次元2である。両因子の四次群が零なので $u^2=v^2=0$、点類の積分が各1なので $\int_Xuv=1$。全次数2の積は可換である。よって交叉行列は

$$
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

二つの方向の因子が同じ方向とは交わらず、異なる方向とは一点で交わることを表す。
<!-- solution-end -->

<a id="ex-hcp5-a4"></a>

#### HCP5-A4 混合テンソルの行列

- Level: A

$V_C,V_D$ の基底をそれぞれ $a,b$ と $c,d$ とし、$\int_D cd=1$ とする。$t=2a\boxtimes c-3b\boxtimes d$ に対応する $T_t$ の行列を求めよ。$t$ がHodge類かどうかはまだ仮定しない。

<!-- solution-start -->
### 詳細解答

[混合Hodge類と型保存写像](#prop-hcp5-mixed-hom)の式に $c,d$ を代入する。$\int_D cc=\int_D dd=0,\int_D dc=-1$ なので

$$
T_t(c)=3b,\qquad T_t(d)=2a.
$$

ここで $T_t(c)=2a\int_D cc-3b\int_D dc$、$T_t(d)=2a\int_D cd-3b\int_D dd$ と計算した。定義域の順序付き基底 $(c,d)$、値域の順序付き基底 $(a,b)$ に対し、列に像の座標を並べると

$$
[T_t]=\begin{pmatrix}0&2\\3&0\end{pmatrix}.
$$

この対応は全テンソル空間で成立し、型保存性は別の条件である。
<!-- solution-end -->

### Level B

<a id="ex-hcp5-b1"></a>

#### HCP5-B1 グラフの係数を交叉から取り出す

- Level: B

$E=E_i$ とし $f:E\to E$ を $[z]\mapsto[2z]$ とする。$\operatorname{cl}_{\mathbb Q}([\Gamma_f])$ と $\Gamma_f$ の自己交叉数を求めよ。

<!-- solution-start -->
### 詳細解答

格子上の作用は整数倍なので写像は定義でき、$f^*a=2a,f^*b=2b$ となる。従って $f^*(ab)=4ab$ であり写像度は4である。[曲線のグラフのサイクル類](#prop-hcp5-graph-class)を使うと、混合成分は恒等写像のテンソルの2倍で

$$
m=-a\boxtimes b+b\boxtimes a,\qquad
\operatorname{cl}_{\mathbb Q}([\Gamma_f])=4u+v+2m.
$$

$m^2=-2uv$ は二つの混合項の積が $-uv$ ずつになることから得られ、$um=vm=0$ である。従って

$$
(4u+v+2m)^2=8uv+4(-2uv)=0.
$$

自己交叉数は0である。
<!-- solution-end -->

<a id="ex-hcp5-b2"></a>

#### HCP5-B2 同じ複素次元でも型条件は違う

- Level: B

$E_i\times E_{2i}$ の混合有理Hodge類の次元を求めよ。$T:H^1(E_{2i})\to H^1(E_i)$ の型保存条件を有理行列の四成分で表せ。

<!-- solution-start -->
### 詳細解答

$T=\begin{pmatrix}r&s\\t&w\end{pmatrix}$ を第7節と同じ列表示とする。各曲線の正則型直線の生成元の座標は $(1,2i)^{\mathsf T},(1,i)^{\mathsf T}$ である。像の第一係数 $r+2si$ が後者の生成元に掛かる複素数なので、第二係数について

$$
t+2wi=i(r+2si)=-2s+ri.
$$

実部と虚部を比較すると $t=-2s,r=2w$。共役条件も有理行列なので成立する。$s,w$ を独立な有理数として自由に選べるため型保存写像空間は次元2である。

[混合Hodge類と型保存写像](#prop-hcp5-mixed-hom)から $W$ も次元2、[曲線積の二次Hodge類の分解](#prop-hcp5-curve-product-hodge)から全有理Hodge類は次元4である。格子の形が異なるだけで混合成分が零になるとは限らない。
<!-- solution-end -->

<a id="ex-hcp5-b3"></a>

#### HCP5-B3 分母払いとJacobian

- Level: B

$E_i$ の一次群の写像 $T=(1/3)I+(2/3)T_i$（$I$ は恒等写像） を考える。型保存性を確認し、整数格子を保つよう分母を払い、対応するJacobian間の有理準同型を説明せよ。

<!-- solution-start -->
### 詳細解答

第7節の判定（[混合Hodge類と型保存写像](#prop-hcp5-mixed-hom)）から $I,T_i$ はそれぞれ型を保存する。従ってその有理線形結合 $T$ も保存する。整数基底での行列は

$$
T=\frac13\begin{pmatrix}1&2\\-2&1\end{pmatrix}.
$$

$N=3$ とすれば $S=3T$ は整数行列である。正則微分の基底 $a+ib$ に作用させると

$$
S(a+ib)=(1+2i)a+(-2+i)b=(1+2i)(a+ib).
$$

[曲線積の混合Hodge類とJacobian間の準同型](#thm-hcp5-jacobian-hom)の構成で、正則微分の複素双対上の写像は $1+2i$ 倍になる。正則形式 $dz$ の二つの基本周期は $1,i$ なので $J(E_i)$ の周期格子は $\mathbb Z+i\mathbb Z$ である。これはこの乗算で保たれるため、$[z]\mapsto[(1+2i)z]$ はJacobianの正則群準同型となる。求める有理準同型はこの準同型の $1/3$ 倍（準同型群を有理化した元）であり、商トーラス上で任意に点を3で割る写像を定めたわけではない。
<!-- solution-end -->

<a id="ex-hcp5-b4"></a>

#### HCP5-B4 対角の負の自己交叉

- Level: B

$C$ を $\dim_{\mathbb Q}H^1(C)=4$ の滑らかな連結複素射影曲線とする。対角の自己交叉数と、水平因子・垂直因子との各交叉数を求めよ。

<!-- solution-start -->
### 詳細解答

$\dim V_C=2g$ と書くと $g=2$ である。[曲線のグラフのサイクル類](#prop-hcp5-graph-class)を恒等写像に適用すると、対角の類は $u+v+m_1+m_2$ であり、$m_i=-a_i\boxtimes b_i+b_i\boxtimes a_i$ である。

交代形式の基底の条件から $m_1m_2=0$、各 $m_i^2=-2uv$ となる。また $um_i=vm_i=0$ である。従って

$$
\operatorname{cl}_{\mathbb Q}([\Delta])^2
=2uv-2uv-2uv=-2uv.
$$

最上次数の積分は $-2$。対角類に $u$ を掛けると $uv$、$v$ を掛けても $uv$ なので、二方向との交叉数は各1である。負の自己交叉は異なる曲線との交叉数が負であることを意味しない。
<!-- solution-end -->

### Level C

<a id="ex-hcp5-c1"></a>

#### HCP5-C1 四つの代数的因子で交叉行列を作る

- Level: C

$X=E_i\times E_i$ で $u,v$ を垂直・水平因子の類（順に第一・第二の点類の引き戻し）とし、$\delta=\operatorname{cl}_{\mathbb Q}([\Delta])$、$\gamma=\operatorname{cl}_{\mathbb Q}([\Gamma_i])$ とする。ここで $\Delta$ は対角、$\Gamma_i$ は $[z]\mapsto[iz]$ のグラフで、$a,b$ は第7節の周期座標の基底である。

1. 混合成分の基底を $a\boxtimes a,a\boxtimes b,b\boxtimes a,b\boxtimes b$ として $\delta-u-v$、$\gamma-u-v$ を表せ。
2. 基底 $(u,v,\delta,\gamma)$ の交叉行列を求めよ。
3. $\beta=3u-2v+2(\delta-u-v)-(\gamma-u-v)$ を代数的因子の有理線形結合で実現し、自己交叉数を計算せよ。

<!-- solution-start -->
### 詳細解答

1. [曲線のグラフのサイクル類](#prop-hcp5-graph-class)に恒等写像と $f_i^*$ を代入すると

$$
m=\delta-u-v=-a\boxtimes b+b\boxtimes a,
$$

$$
n=\gamma-u-v=a\boxtimes a+b\boxtimes b.
$$

指定基底で座標はそれぞれ $(0,-1,1,0)$ と $(1,0,0,1)$ で独立である。第7節の型保存条件によれば $W$ は次元2なので、この二つで混合部分を張る。

2. $u^2=v^2=0,uv$ は積分1であり、$u,v$ は $m,n$ の各々と積が零になる。[cup積の次数付き可換性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)により次数1の外積の積には負号が一つ付くことから $m^2=-2uv$、また

$$
(a\boxtimes a)(b\boxtimes b)
=-(ab)\boxtimes(ab)=-uv
$$

なので $n^2=-2uv$。$mn$ の四つの積にはそれぞれ第一因子または第二因子で $a^2$ か $b^2$ が現れるので全て零である。

従って $\delta^2=(u+v+m)^2=0$、$\gamma^2=0$、$\delta\gamma=2uv$ となる。$u\delta=v\delta=u\gamma=v\gamma=uv$ である。よって交叉行列は

$$
\begin{pmatrix}
0&1&1&1\\
1&0&1&1\\
1&1&0&2\\
1&1&2&0
\end{pmatrix}.
$$

3. $\beta=3u-2v+2m-n$ に $m,n$ を戻すと

$$
\beta=2u-3v+2\delta-\gamma.
$$

従って対応する因子は $2[\{P\}\times E_i]-3[E_i\times\{Q\}]+2[\Delta]-[\Gamma_i]$ である。各項は複素余次元1であり、サイクル類写像の線形性で $\beta$ を実現する。

混合成分が $u,v$ と交叉しないこと、$mn=0$ を使うと

$$
\begin{aligned}
\beta^2
&=2(3)(-2)uv+4m^2+n^2\\
&=-12uv-8uv-2uv=-22uv.
\end{aligned}
$$

従って自己交叉数は $-22$ である。交叉行列で計算しても、座標列 $(2,-3,2,-1)^{\mathsf T}$ との積は $(-2,3,-3,3)^{\mathsf T}$ となり、内積は $-4-9-6-3=-22$ で一致する。
<!-- solution-end -->

## 9. 次講への接続

この講では射影空間の積では全コホモロジーが代数的であることを具体的な線形部分空間で確認した。曲線の積では混合Hodge類を型保存の有理行列として計算し、対角やグラフからその実現例を得た。

特に $h^{1,1}=4$ が同じ二つの積で、有理Hodge類の次元が4と2に分かれた。次講ではこの違いが中心となる。複素Hodge数が大きいということと、代数的因子の独立な類を多数取れるということは同じではない。
