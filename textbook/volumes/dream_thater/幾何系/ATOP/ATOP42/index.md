# ATOP42 交叉形式・双対性の総合演習

トーラスを横に一周する曲線と縦に一周する曲線は一点で交わります。どちらも1次ホモロジー類ですが、群の加法だけからは交点の符号は読めません。[Poincaré双対性](../ATOP36/index.md#thm-atop36-poincare-duality) で曲線を1次コホモロジー類に移し、cup積を基本類で評価すると、交叉を整数として計算できます。同じ方法を実4次元へ進めると、複素射影平面と二つの球面の積は、2次元の類の交わり方が異なる空間だと分かります。

本講では滑らかな場合に幾何的交叉の意味を証明し、その後、整数係数の双対性から代数的な交叉形式を調べます。係数を省略した群は整数係数、閉多様体はコンパクトで境界なしとします。多様体はHausdorff・第二可算とし、向きは [局所向きの整合条件](../ATOP34/index.md#def-atop34-orientation) に従って指定します。滑らかな多様体では正の座標基底が定める局所ホモロジーの生成元を用います。

## 1. 向きのある交点と代数的交叉

[埋め込み部分多様体](../../GEO/GEO3/index.md#def-geo3-embedded-submanifold) $A,B$ が $M$ の中で出会う点を考えます。[部分多様体の接空間の包含](../../GEO/GEO3/index.md#prop-geo3-submanifold-inclusion) により、両方の接空間を周囲の接空間の部分空間として扱います。曲面上の二曲線では、交点で二つの接方向が同じ直線上にあれば、少し動かしただけで交点が消えたり増えたりします。一方、接空間の和が周囲の接空間を張るなら、交わる方向の不足がありません。この条件を横断的であると呼びます。

特に次元の和が周囲の次元に等しければ、接空間の和は直和になります。二つの向き付き基底を順に並べたとき、周囲の向きと同じか逆かで符号を付けます。

<a id="def-atop42-intersection-sign"></a>

<!-- formal-statement-start -->
> **定義（補次元の横断交叉の符号）**
>
> $M$ を向き付き滑らかな閉 $n$ 次元多様体、$A,B$ を向き付き閉埋め込み部分多様体とし、$p=\dim A,\ q=\dim B,\ p+q=n$ とする。全ての交点 $x$ で
>
$$
T_xA\oplus T_xB=T_xM
$$
>
> が成立するとき、$A,B$ は横断的に交わるという。$T_xA$ の正の基底を先に、$T_xB$ の正の基底を後に並べた基底が $T_xM$ の正の向きなら $\epsilon_x(A,B)=1$、逆なら $-1$ とする。0次元の接空間では空基底が表す向きを正と約束する。0次元の空間が現れる場合はまずその向きを正として上の判定を行い、指定された向きが負である0次元空間一つにつき符号を反転する（周囲の空間も0次元なら含める）。符号付き交叉数は
>
$$
I(A,B)=\sum_{x\in A\cap B}\epsilon_x(A,B)
$$
>
> である。交点がない場合は零とする。
<!-- formal-statement-end -->

この和は有限です。[部分多様体の局所方程式](../../GEO/GEO3/index.md#cor-geo3-submanifold-local-equations) により、交点 $x$ の近くで $B$ は $p$ 本の独立な座標関数をまとめた写像 $g$ の零集合です。

その微分は全射であり、核は部分多様体の接空間です。

$$
dg_x:T_xM\to\mathbb R^p,\qquad \ker dg_x=T_xB.
$$

$A$ への制限の微分について

$$
\ker(dg_x|_{T_xA})=T_xA\cap T_xB=0
$$

で、始域・終域はともに $p$ 次元なので同型です。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) によりその零点は孤立します。

交点集合はコンパクトな二つの閉集合の交わりなのでコンパクトであり、孤立点だけからなるコンパクト集合は有限です。

<!-- definition-example-start: def-atop42-intersection-sign -->
**定義の確認**：トーラス $T^2=\mathbb R^2/\mathbb Z^2$ を座標の順序 $(s,t)$ で向き付けます。$x$ を $t=1/2$ の右向きの円、$y$ を $s=1/2$ の上向きの円とします。

![辺を同一視した正方形の中で右向きの曲線と上向きの曲線が一点で正に交わる](assets/torus.svg)

[図を拡大](assets/torus.svg)

左右の A、上下の B をそれぞれ平行移動で貼り合わせます。二曲線は円の埋め込みでコンパクト、交点は商の中でも一つです。交点の接基底は順に $(1,0),(0,1)$ で、その二列を持つ行列は座標基底からの変換を表します。この行列を $P$ とすると、係数 $\lambda,\mu$ に対する接ベクトルの和の座標は $P(\lambda,\mu)^\mathsf{T}$ です。

$$
P=\begin{pmatrix}1&0\\0&1\end{pmatrix},\qquad \det P=1.
$$

非零の行列式はこの座標写像の可逆性、すなわち二つの接方向が直和で周囲の接空間を張ることを示します。さらに正の行列式は順序付き基底が周囲の向きと一致することを示します。

$$
I(x,y)=1,\qquad I(y,x)=-1.
$$

後者は基底の二列を交換したためです。
<!-- definition-example-end -->

一般にも基底の二ブロックを入れ替えると $pq$ 回の交換になるので、$I(B,A)=(-1)^{pq}I(A,B)$ です。横断性が失われる例として同じ円 $x$ を二つ重ねると、交点は円全体になりこの定義を使えません。

いま欲しいのは、特定の代表曲線を選ばなくても計算できる量です。閉向き付き多様体の [基本類](../ATOP34/index.md#def-atop34-fundamental-class) を $[M]\in H_n(M;\mathbb Z)$ と書き、[基本類による双対写像](../ATOP35/index.md#def-atop35-duality-map) を $D_M(a)=a\frown[M]$ とします。[Poincaré双対性](../ATOP36/index.md#thm-atop36-poincare-duality) によりこれは同型です。その逆を使ってホモロジー類をコホモロジー類へ戻します。次数 $p$ のホモロジー類の逆双対は次数 $n-p$ のコホモロジー類です。[cup積](../ATOP31/index.md#def-atop31-cup) を $\smile$、[類の整数評価](../ATOP28/index.md#prop-atop28-evaluation) を $\langle a,u\rangle$ と書きます。

<a id="def-atop42-intersection-pairing"></a>

<!-- formal-statement-start -->
> **定義（ホモロジー類の交叉対）**
>
> 閉向き付き $n$ 次元多様体 $M$ と非負整数 $p,q$、$p+q=n$ に対し、交叉対を
>
$$
\begin{gathered}
J_M:H_p(M;\mathbb Z)\times H_q(M;\mathbb Z)\to\mathbb Z,\\
J_M(u,v)=\langle D_M^{-1}u\smile D_M^{-1}v,[M]\rangle
\end{gathered}
$$
>
> と定める。ここで $D_M:H^k(M;\mathbb Z)\to H_{n-k}(M;\mathbb Z)$ は基本類とのcap積である。
<!-- formal-statement-end -->

逆写像の存在は [Poincaré双対性](../ATOP36/index.md#thm-atop36-poincare-duality) によります。cup積・評価は類の上で定義されるので、選んだ鎖やコチェインに依存しません。逆写像と積と評価の線形性から、両変数について加法的で整数倍と可換です。

<!-- definition-example-start: def-atop42-intersection-pairing -->
**定義の確認**：先ほどのトーラスで $a,b$ をそれぞれ $s,t$ 方向の一周に1を返す1次類とします。[トーラスの整数係数コホモロジー環](../ATOP32/index.md#thm-atop32-torus-ring) と積の向きにより

$$
a^2=b^2=0,\quad b\smile a=-a\smile b,\quad
\langle a\smile b,[T^2]\rangle=1.
$$

[cup積とcap積の評価関係](../ATOP35/index.md#thm-atop35-cup-evaluation) で、評価の略記を $b(u)=\langle b,u\rangle$ とすると、

$$
a(D_M(a))=\langle a^2,[M]\rangle=0,\qquad
b(D_M(a))=\langle a\smile b,[M]\rangle=1.
$$

この二つの評価が基底 $([x],[y])$ に関する係数を与えるので $D_M(a)=[y]$ です。同じ式で $a(D_M(b))=-1,\ b(D_M(b))=0$ なので $D_M(b)=-[x]$ です。よって二つの1次ホモロジー類は補次元にあり、逆双対は $-b,a$ で、

$$
J_M([x],[y])=\langle -b\smile a,[M]\rangle=1.
$$

逆順では $-1$。同じ類同士では平方が零なので0です。この計算は交点を動かすことなく行えます。
<!-- definition-example-end -->

## 2. 部分多様体の近くに双対類を作る

なぜ上の二種類の整数が一致するのでしょうか。部分多様体 $N$ に沿って、その法方向を一度横切る小円板を考えます。その円板を1と評価し、$N$ から離れた鎖では零になる相対類を作ります。

ここで $\dim N=d$、余次元 $c=n-d>0$ とします。法空間とは $T_xM/T_xN$ のことです。その向きは「法方向の基底、その後に $N$ の正の接基底」という順が $M$ の向きとなるように定めます。この順序を固定しないと、1次元の例で符号を取り違えます。

### 2.1 法方向をまとめる近傍

法空間を局所的に座標で並べたベクトル束を法束と呼びます。ここでは内積により法空間を $T_xN$ の $T_xM$ 内の直交補空間と同一視します。$N$ はコンパクトなので、法ベクトルの長さが十分小さい部分を $M$ 内の開近傍 $U$ に微分同相で写し、零ベクトルが元の点になるようにできます。このような近傍を管状近傍と呼びます。

その構成を確認します。[コンパクト滑らかな多様体の Euclid 埋め込み](../../GEO/GEO4/index.md#thm-geo4-compact-euclidean-embedding) で $M$ を $\mathbb R^L$ に埋め込み、Euclid内積を使います。接空間の局所基底を直交化すると直交補空間も滑らかな局所基底を持ちます。まず $M$ の Euclid 内の法束で

$$
F(x,v)=x+v
$$

と置きます。零断面の点 $(x,0)$ では、接方向と法ベクトルの変化をそれぞれ $w,z$ とします。その微分は

$$
dF_{(x,0)}:T_xM\oplus(T_xM)^\perp\to\mathbb R^L,
\qquad (w,z)\longmapsto w+z
$$

で、接空間とその直交補空間が全空間の直和をなすため同型です。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) により零断面付近で局所微分同相です。コンパクト性により一様な半径まで微分が可逆です。

また、どんな小さな半径でも単射でないと仮定すると、長さが $1/j$ 未満の二つの異なる法ベクトルが同じ点に写る列を取れます。すなわち

$$
x_j+v_j=y_j+w_j,\qquad |v_j|,|w_j|<1/j.
$$

基点を部分列で収束させると両基点の極限は同じです。すると二列はその極限の零ベクトルの一つの局所単射近傍に入り、矛盾します。これで一様な半径で単射、開像への微分同相が得られます。

逆写像の基点成分を $r$ とすると $M$ への滑らかなレトラクションです。点 $x\in M$ での微分 $dr_x$ は接方向成分を取り出す線形写像です。

実際、逆微分 $dF_{(x,0)}^{-1}$ は周囲のベクトルを接成分と法成分の組に分け、$r$ は逆写像の基点成分を取るからです。

次に $N$ の $M$ 内の法束で $G(x,v)=r(x+v)$ とします。$N$ がコンパクトなので小さい一様半径で $x+v$ は $r$ の定義域にあります。

ここでは $w\in T_xN$、$z\in(T_xN)^\perp\cap T_xM$ です。連鎖律で

$$
dG_{(x,0)}(w,z)=dr_x(w+z)=w+z.
$$

最後の等号は $w+z\in T_xM$ であることによります。従って零断面の微分は $T_xM$ への同型です。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) とコンパクト性により、一様に小さい半径で局所微分同相です。

上と同じ単射性の反証を明示すると、長さが零へ行く二列が同じ $G$ の値を持てば極限の基点は $G(x,0)=x$ により一致します。

局所単射性に反するので、一様な半径で $G$ が単射です。こうして $U$ を得ます。

法ベクトルを $tv$（$0\le t\le1$）に縮めると $U$ の $N$ への変形レトラクトが得られます。束の射影を $\pi:U\to N$ と書き、$\pi(G(x,v))=x$ とします。

### 2.2 相対群の局所計算と貼り合わせ

境界付き閉円板の [相対基本類](../ATOP37/index.md#def-atop37-relative-fundamental) を中心以外の補集合に対する相対群へ移すと、局所向きを表します。法方向の小円板 $D^c$ は中心以外を補集合とする対 $(D^c,D^c\setminus\{0\})$ において最高次数の相対基本類を持ちます。[Euclid空間の局所ホモロジー](../ATOP25/index.md#thm-atop25-euclidean) と [コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) によりこの対のコホモロジーは $c$ 次で $\mathbb Z$、他は零です。法方向の向きで選んだ相対基本類を1と評価する生成元を選びます。[相対コホモロジー](../ATOP28/index.md#def-atop28-relative-cohomology) の類を対の包含による [引戻し](../ATOP28/index.md#thm-atop28-pullback) で各法円板に制限し、その評価を指定するのが次の定義です。

<a id="def-atop42-relative-dual"></a>

<!-- formal-statement-start -->
> **定義（部分多様体の相対双対類）**
>
> 閉向き付き滑らかな $n$ 次元多様体 $M$ の閉向き付き埋め込み部分多様体 $N$ を取り、$c=n-\dim N>0$ とする。各法円板の対への引戻しが、法方向を先、接方向を後とする向きの相対基本類を1と評価する生成元となる類
>
$$
u_N\in H^c(M,M\setminus N;\mathbb Z)
$$
>
> を部分多様体の相対双対類という。相対コホモロジーから絶対コホモロジーへの写像による像を $\bar u_N$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atop42-relative-dual -->
**定義の確認**：正に向き付けた球面 $S^2$ の点 $N=\{P\}$ に正の0次の向きを指定します。[切除定理](../ATOP19/index.md#thm-atop19-excision) で局所円板に移し、[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) を適用すると $H^2(S^2,S^2\setminus\{P\})$ は $P$ の向き付き小円板の相対2次群の双対に同型です。その局所基本類を1と評価する類を選べば、唯一の法円板の条件を満たします。点の向きを負に変更すれば法方向も反転し、類は負になります。
<!-- definition-example-end -->

<a id="thm-atop42-relative-dual"></a>

<!-- formal-statement-start -->
> **定理（相対双対類の存在とcapによる復元）**
>
> 閉向き付き滑らかな $M$ と閉向き付き埋め込み部分多様体 $i:N\hookrightarrow M$、$c=\dim M-\dim N>0$ に対し、相対双対類 $u_N$ は存在して一意である。その絶対像は
>
$$
\bar u_N\frown[M]=i_*[N]
$$
>
> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

法円板が直積になる開集合では、円板の生成元を全ての点に同じ符号で選べます。重なりで向きが一致するため相対Mayer–Vietoris列で貼り合わせます。最後に法方向を評価するcap積を取ると、残るのは接方向の基本類です。

<!-- proof-start -->
### 証明

**局所直積。** 管状近傍の法束を自明化する $N$ の開集合 $V$ 上では、対は $(D^c_{\rm open}\times V,(D^c_{\rm open}\setminus\{0\})\times V)$ です。法円板を第一因子にします。以下円板の対を $(E,E')$ と略記します。

[自然な Eilenberg–Zilber 鎖ホモトピー](../ATOP30/index.md#thm-atop30-eilenberg-zilber) は $E'\times V$ の鎖に制限できるため、商を取った相対鎖複体と $C_*(E,E')\otimes C_*(V)$ も鎖ホモトピー同値です。実際、shuffle と Alexander–Whitney は各因子への包含と可換で、そのホモトピーも包含と可換なので、恒等式が商に降ります。相対鎖群は単体基底の部分集合で割った自由群です。

[ホモロジーのKünneth公式](../ATOP30/index.md#thm-atop30-kunneth-homology) に円板の相対鎖複体と $V$ の鎖複体を入れます。円板の相対ホモロジーは $c$ 次の $\mathbb Z$ だけなので Tor 項が零で、

$$
H_j(E\times V,E'\times V)\cong H_{j-c}(V)
$$

です。負の次数のホモロジー群は零とする約束なので、特に $j<c$ で零、$j=c$ で $H_0(V)$ です。[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) から $k<c$ の相対コホモロジーは零、$k=c$ では

$$
H^c(E\times V,E'\times V)\cong
\operatorname{Hom}(H_0(V),\mathbb Z).
$$

この同型は各法円板への評価そのものです。実際 $H_c$ の生成元は法円板の相対基本類と各道連結成分の点との外積であり、評価はその整数を返します。従って法方向の正の生成元を全成分で1と評価する唯一の類が存在します。向きを保つ束の座標変更に対しても、各法円板への評価が1であることが変わりません。

**貼り合わせ。** $U$ の二つの開集合 $W_1,W_2$ の対を $(W_i,W_i\setminus N)$ とします。相対Mayer–Vietoris列を作る理由は次の通りです。[小さい鎖のホモロジー同型](../ATOP19/index.md#thm-atop19-small-chain-isomorphism) を全体と $N$ の補集合の開被覆に適用して商を取ると、相対鎖も小さい鎖の商で計算できます。これは二つの短完全列のホモロジー長完全列を比較することから従います。

[二領域の小さい鎖の短完全列](../ATOP20/index.md#thm-atop20-small-chain-sequence) は相対鎖の商でも成立します。各次数では、$N$ に触れる単体を基底とし、両開集合に入る単体だけが二重に現れ、差を取る写像の像が和の核になります。この短完全列は次数ごとに自由基底で分裂するので、整数双対を取っても完全です。相対コホモロジーの長完全列を取れば、合併・二領域・重なりの順に制限と差が並びます。相対小鎖から全相対鎖へのホモロジー同型は普遍係数定理の自然性でコホモロジーにも移ります。

$N$ はコンパクトなので、法束が自明になる開集合の有限被覆を選べます。有限交差は一つの自明化領域の開部分集合なので先ほどの直積計算が適用でき、$c$ 未満の群は零、$c$ 次の類は各法円板への値で決まります。

有限合併について帰納します。二領域を合わせるとき、重なりの $c-1$ 次群が零なので制限

$$
H^c(W_1\cup W_2,(W_1\cup W_2)\setminus N)
\longrightarrow
H^c(W_1,W_1\setminus N)\oplus H^c(W_2,W_2\setminus N)
$$

は単射です。局所類の組は重なりで一致するため差の核に入り、完全性から唯一の貼り合わせが得られます。低次数も周囲の群が零なので零になります。重なりが複数の領域の合併の場合にも、その有限交差族に対して同じ個数帰納を適用します。これで $U$ 上に唯一の類ができました。[切除定理](../ATOP19/index.md#thm-atop19-excision) の条件は $M\setminus U$ が開集合 $M\setminus N$ 内に閉じて含まれることから満たされます。コホモロジーでの切除は相対鎖の自由性と普遍係数定理の自然性で従います。従って $U$ 上の類は唯一の $u_N$ に対応します。

**cap積で基本類に戻ること。** $u_N|_U$ と $N$ に沿う相対基本類 $m_N\in H_n(U,U\setminus N)$ をcap積に入れ、絶対 $d$ 次類

$$
z=(u_N|_U)\frown m_N\in H_d(U)
$$

を作ります。$m_N$ は $[M]$ の相対像を切除で移したもので、各点の局所向きは $M$ の向きです。[相対cap積の誘導写像](../ATOP35/index.md#thm-atop35-relative-descend) と [cap積の自然性](../ATOP35/index.md#thm-atop35-naturality) により、$z$ の $M$ への像は $\bar u_N\frown[M]$ です。

$\pi_*z$ が $[N]$ になることを各 $x\in N$ で確かめます。$x$ 以外の基点上のファイバーを $L=\pi^{-1}(N\setminus\{x\})$ とし、相対cap積の出力を $H_d(U,L)$ に移します。入力の相対基本類は $U\setminus N$ と $L$ の和の鎖で割った群へ移ります。両者は開集合なので小さい鎖によってその和の鎖と合併の鎖のホモロジーが一致します。合併は $U\setminus\{x\}$ です。

自明化した向き付き座標で、法方向の小円板と接方向の小円板をそれぞれ $E,F$ とし、中心以外を $E',F'$ とします。

切除で入力の局所基本類は積対の最高次生成元です。その生成元は向き付きの法円板鎖 $e$ と接円板鎖 $f$ の shuffle 外積です。

標準座標で積を三角形分割すると各 shuffle の符号は座標の並べ替えの符号なので、法を先にした積の向きと一致します。

$N$ の局所向きを1と評価する相対コサイクルを $b$、法方向の生成元を $a$ と書きます。すなわち $a(e)=b(f)=1$ です。以下、積空間への引戻しも同じ記号で書きます。

$a\boxtimes b$ はテンソル上の評価

$$
(a\boxtimes b)(e'\otimes f')=a(e')b(f')
$$

を表します。$A,S$ はそれぞれ [Alexander–Whitney 写像](../ATOP30/index.md#def-atop30-aw) と [shuffle写像](../ATOP30/index.md#def-atop30-shuffle) です。ここでの $A$ は部分多様体の記号ではありません。

[cap積とcup積の評価関係](../ATOP35/index.md#thm-atop35-cup-evaluation) を相対鎖に適用します。$a$ は第一因子、$b$ は第二因子から引き戻したコサイクルとし、補集合側の鎖をそれぞれ消します。cupは二つの開集合のいずれかに入る単体上で零になるため、その小さい鎖の商で評価できます。[Alexander–Whitney 写像](../ATOP30/index.md#def-atop30-aw) の二重次数 $(c,d)$ 成分は前面と後面のテンソルです。したがって、このcup評価は $a\boxtimes b$ を Alexander–Whitney で引き戻した評価です。自然な鎖ホモトピーは二つの補集合側の鎖を保つため、$AS$ と恒等写像の差を相対サイクル上で評価すると余境界の項が消えます。従って

$$
\begin{aligned}
b(\pi_*z\text{ の局所像})
 &=\langle a\smile b,S(e\otimes f)\rangle\\
 &=\langle a\boxtimes b,AS(e\otimes f)\rangle\\
 &=a(e)b(f)=1.
\end{aligned}
$$

接円板の局所 $d$ 次群は整数群なので、この評価が1であることは局所向きと一致することを意味します。

全点でそうなるので [基本類の存在一意性](../ATOP34/index.md#thm-atop34-fundamental-class) から $\pi_*z=[N]$ です。

$U$ ではファイバーの収縮によって包含と $\pi$ は互いにホモトピー逆ですから $z$ は $[N]$ の包含像です。これを $M$ に含めると主張の等式が得られます。
<!-- proof-end -->

## 3. 交点を数える

相対類を $A$ に制限すれば、$A$ 上の交点の近くだけに情報が残ります。ここで前節の法方向を先とする規約が効きます。

<a id="thm-atop42-geometric-intersection"></a>

<!-- formal-statement-start -->
> **定理（横断交叉とcup積の一致）**
>
> $M$ を閉向き付き滑らかな $n$ 次元多様体、$A,B$ を向き付き閉埋め込み部分多様体とする。$p=\dim A>0,\ q=\dim B>0,\ p+q=n$ とし、全交点で横断的であるとする。包含で移した基本類を $[A]_M,[B]_M$ と書けば
>
$$
I(A,B)=J_M([A]_M,[B]_M).
$$
<!-- formal-statement-end -->

### 証明の見取り図

$B$ の相対双対類を $A$ に引き戻します。交点ごとに $A$ の接空間から $B$ の法空間への写像が同型なので、その局所的な向きの符号が評価になります。capによって復元される $A$ の基本類で評価するとcup積の式になります。

<!-- proof-start -->
### 証明

包含 $i:A\to M$ による引戻しを

$$
v=i^*u_B\in H^p(A,A\setminus(A\cap B))
$$

と置きます。$u_B$ の余次元は $p$ です。

交点 $x$ の近くで $B$ の法座標への射影を $g$ とすれば $g$ の $A$ への制限の微分は $T_xA\to T_xM/T_xB$ です。

横断性により核は零、次元が等しいので同型です。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) によりこの制限は局所微分同相になります。

法方向の向きは法、$B$ の接方向の順で $M$ の向きとなる規約でした。

$B$ の法空間と接空間の正の基底をこの順に並べて周囲の基底にします。$A$ の正の接基底の法成分の列を $P$、接成分の列を $C$ と書けば、$A,B$ の基底を並べた座標行列は

$$
\begin{pmatrix}P&0\\ C&I_q\end{pmatrix}.
$$

その行列式は $\det P$ です。$P$ は法方向の基底で表した $dg_x|_{T_xA}$ の行列なので、その行列式の符号は $\epsilon_x(A,B)$ に等しくなります。

局所微分同相の局所ホモロジーへの作用はこの符号になります。

座標の原点で $g(0)=0$、微分を $L$ とすると $g(z)=Lz+o(|z|)$ です。

$L$ は可逆なので単位球面上の $|Lz|$ の最小値は正で、ある $\eta>0$ が存在して $|Lz|\ge\eta|z|$ です。微分可能性により十分小さい全ての $z\ne0$ で $|g(z)-Lz|<\eta|z|$ となります。

$$
|Lz+t(g(z)-Lz)|\ge |Lz|-t|g(z)-Lz|>0
\qquad(0\le t\le1).
$$

従って直線ホモトピーは小円板の中心以外を原点へ送らず、局所ホモロジーを計算する対の写像のホモトピーになります。[ホモトピー不変性](../ATOP17/index.md#thm-atop17-homotopy-invariance) の相対版（鎖ホモトピーが補集合側の鎖も保つ）により $g$ の局所作用は $L$ の作用に一致します。

可逆行列を Gram–Schmidt 法で直交行列と対角成分が正の上三角行列の積に分解します。後者は恒等行列への直線ホモトピーで常に可逆です。

前者は直交基底の回転を繰り返して、行列式が正なら恒等行列、負なら一反射へ連続に変形できます。従って [反射の写像度](../ATOP23/index.md#thm-atop23-reflection-antipodal) により符号は上で求めた値です。

[補次元の横断交叉の符号](#def-atop42-intersection-sign) の直後で示したように $A\cap B$ は有限集合なので互いに素な小座標球を取れます。[切除定理](../ATOP19/index.md#thm-atop19-excision) により $[A]$ の相対像は各球の局所基本類の直和です。各局所球では $v$ の評価が $\epsilon_x(A,B)$ です。評価の自然性と線形性から

$$
\langle i^*\bar u_B,[A]\rangle
=\sum_{x\in A\cap B}\epsilon_x(A,B).
$$

交点がないときは $i^*u_B$ が零群 $H^p(A,A)$ に入るので同じ式が零となります。一方、[相対双対類の復元](#thm-atop42-relative-dual) と [cup積とcap積の評価関係](../ATOP35/index.md#thm-atop35-cup-evaluation) によって

$$
\begin{aligned}
\langle i^*\bar u_B,[A]\rangle
 &=\langle \bar u_B,i_*[A]\rangle\\
 &=\langle\bar u_B,\bar u_A\frown[M]\rangle\\
 &=\langle\bar u_A\smile\bar u_B,[M]\rangle\\
 &=J_M([A]_M,[B]_M).
\end{aligned}
$$

これで符号を含めた一致が示されました。
<!-- proof-end -->

この定理は与えられた横断的代表についての定理です。任意のホモロジー類が埋め込み部分多様体で表せることや、任意の代表を横断的に摂動できることはここでは仮定していません。代数的交叉対はそのような代表がなくても定義されています。

トーラスの第1節の計算に戻ると、交叉行列はホモロジー基底 $([x],[y])$ について

$$
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
$$

となります。行列の各成分は交叉対を二つの基底元で評価した値であり、交叉行列を $P$ と書き、ホモロジー類 $u_1[x]+u_2[y]$、$v_1[x]+v_2[y]$ の係数列をそれぞれ $u,v$ とすれば、双線形性により交叉対は

$$
\sum_{i,j=1}^2 u_i P_{ij}v_j=u^\mathsf{T}Pv
$$

と復元できます。

閉向き付き曲面 $\Sigma_g$ では、[閉曲面の分類・存在部分](../ATOP11/index.md#thm-atop11-surface-existence) の種数 $g$ の標準模型から各ハンドルの二方向に曲線 $x_i,y_i$ を取ります。異なるハンドル同士は交わらず、同じハンドル内では上のトーラスと同じ向きで一つの横断交点を持つように取れます。[基本群の標準表示](../ATOP12/index.md#thm-atop12-surface-groups) を可換化すると交換子の関係式が消え、[次数1の Hurewicz 定理](../ATOP26/index.md#thm-atop26-hurewicz-one) からこれらは自由基底になります。自己交叉対は [cup積の次数付き可換性](../ATOP31/index.md#thm-atop31-graded-commutativity) により自分自身の負に等しく、値は整数なので零です。従って基底順を $(x_1,y_1,\ldots,x_g,y_g)$ とすれば、交叉行列は上の二次行列を $g$ 個並べたブロック対角行列です。球面では $g=0$ なので空行列になります。

## 4. 複素射影空間の環を決める

[複素射影空間の整数係数コホモロジー群](../ATOP32/index.md#prop-atop32-complex-projective-groups) から、各偶数次数の加法群は $\mathbb Z$ です。しかし2次生成元の平方が4次生成元の何倍になるかは、加法群だけでは分かりません。

複素座標 $(z_1,\ldots,z_m)$ は、実座標を $(\Re z_1,\Im z_1,\ldots,\Re z_m,\Im z_m)$ と並べることで向きを定めます。[複素射影空間の標準正則アトラス](../../CM/CM1-10/index.md#thm-cm1-10-projective-atlas) の座標変換の微分は可逆な複素線形写像です。その実行列式は複素行列式の絶対値の二乗で正です（複素化した実行列は複素行列とその共役の直和に相似）。したがってこの向きは整合します。超平面は非零複素線形方程式の射影化であり、局所座標では一つの複素座標を零に固定した閉埋め込み部分多様体です。超平面にも同じ複素の向きを与えます。

同次座標で二つの超平面を

$$
H_1=\{z_1=0\},\qquad H_2=\{z_2=0\}
$$

とします。$\mathbb{CP}^2$ では交点は $[1:0:0]$ の一つです。$z_0\ne0$ のチャートで $w_j=z_j/z_0$ とすれば $H_1$ は $w_1=0$、$H_2$ は $w_2=0$ です。

![二つの独立な複素座標について一方だけ零に固定する二超平面と両方零に固定する交点](assets/cp.svg)

[図を拡大](assets/cp.svg)

図の黒丸は座標が原点に固定されること、小正方形は自由に動く複素座標を表します。これは4次元空間を3次元に埋め込んだ絵ではなく、二つの独立した複素座標の条件を並べた図です。接空間は二つの複素座標方向の直和です。$H_1,H_2$ の順では二つの実2次元ブロックを交換するだけなので符号は $(-1)^4=1$ です。従って [横断交叉とcup積の一致](#thm-atop42-geometric-intersection) から両双対類の積の評価は1です。

<a id="thm-atop42-complex-projective-ring"></a>

<!-- formal-statement-start -->
> **定理（複素射影空間の整数係数コホモロジー環）**
>
> $m\ge1$ とし、$\mathbb{CP}^m$ の複素向きを選ぶ。複素超平面の絶対双対類を $h\in H^2(\mathbb{CP}^m;\mathbb Z)$ とすると
>
$$
H^*(\mathbb{CP}^m;\mathbb Z)\cong
\mathbb Z[h]/(h^{m+1}),\qquad \deg h=2.
$$
>
> 標準の線形部分空間 $\mathbb{CP}^k\subset\mathbb{CP}^m$ への $h^k$ の評価は1である（$0\le k\le m$）。
<!-- formal-statement-end -->

### 証明の見取り図

座標超平面を一つずつ制限して、次数を2ずつ下げながら最上次の評価を1へ還元します。群の計算と組み合わせれば、全ての冪が整数生成元であることが確定します。

<!-- proof-start -->
### 証明

座標超平面どうしは二座標の実回転

$$
(z_i,z_j)\mapsto
(\cos t\,z_i-\sin t\,z_j,\ \sin t\,z_i+\cos t\,z_j)
$$

を $t=0$ から $\pi/2$ へ動かせば互いに移ります。他の座標は固定します。各写像は複素線形可逆で、射影空間と超平面の複素向きを保ちます。

恒等写像からのホモトピーなので [ホモトピー不変性](../ATOP17/index.md#thm-atop17-homotopy-invariance) で誘導ホモロジー写像は恒等、二超平面の基本類の包含像は一致します。

[相対双対類の復元](#thm-atop42-relative-dual) と双対性の単射性から絶対双対類は同じ $h$ です。

任意の複素超平面も、その単位法ベクトル $v$ の位相を調整し、標準基底 $e_0$ との内積が実数で非負になるようにできます。

$v$ が $e_0$ と平行なら超平面は既に座標超平面です。そうでなければ、$v$ を

$$
v=\cos\theta\, e_0+\sin\theta\,w
$$

と書けます。ここで $w$ は $e_0$ と直交する単位ベクトルです。$e_0,w$ の複素線形包で角度 $t\theta$ の実回転を行い、直交補空間を固定すれば、$t=0$ では恒等写像、$t=1$ では $e_0$ を $v$ に送るユニタリ写像となります。これが座標超平面を与えられた超平面へ送り、同じホモトピーの議論が使えます。

標準部分空間 $P_k=\{z_{k+1}=\cdots=z_m=0\}$ を取り、$h$ を $H=\{z_0=0\}$ の双対類で表します。$k\ge1$ のとき $P_k\cap H$ は $P_k$ の超平面です。交点の近くで $z_j\ne0$ となる $1\le j\le k$ のチャートを使うと、$H$ の法座標は複素数 $z_0/z_j$ です。これは $P_k$ 上でも自由な複素座標なので、法円板への制限は正の複素向きを保ちます。相対類の引戻しは

$$
i_k^*u_H\in H^2(P_k,P_k\setminus(P_k\cap H))
$$

となり、各法円板で正の生成元を与えます。よって [相対双対類の一意性](#thm-atop42-relative-dual) により絶対像 $h_k=i_k^*h$ は $P_k\cap H$ の絶対双対類です。

これに対し標準 $P_{k-1}\subset P_k$ は $z_k=0$ です。先ほどの座標回転を $P_k$ 内で用いれば、$P_k\cap H$ の包含基本類は $P_{k-1}$ の包含基本類と一致します。したがって [相対双対類の復元](#thm-atop42-relative-dual) により $D_{P_k}(h_k)=[P_{k-1}]_{P_k}$ です。

[cup積の自然性](../ATOP31/index.md#thm-atop31-naturality) と [cup積とcap積の評価関係](../ATOP35/index.md#thm-atop35-cup-evaluation) により

$$
\begin{aligned}
\langle h_k^k,[P_k]\rangle
 &=\langle h_k^{k-1},h_k\frown[P_k]\rangle\\
 &=\langle h_{k-1}^{k-1},[P_{k-1}]\rangle .
\end{aligned}
$$

$P_0$ は正の向きを持つ一点で、$h_0^0=1$ の評価は1です。従って帰納的に全ての評価は1になります。特に $h^k$ が加法群の生成元の整数 $l$ 倍なら、評価も $l$ の倍数であるため $l=\pm1$ です。つまり $h^k$ は各偶数次数の生成元です。

[複素射影空間のコホモロジー群の計算](../ATOP32/index.md#prop-atop32-complex-projective-groups) により奇数次数と $2m$ より上の群は零で、$h^{m+1}=0$。従って多項式を $h$ の冪の和に送る写像はこの関係で商に降り、各偶数次数で整数生成元を整数生成元へ送る同型です。次数が異なる和も独立なので環同型となります。
<!-- proof-end -->

## 5. 4次元多様体の交叉格子

閉向き付き実4次元多様体では、2次と2次のcup積は4次に達します。次数を交換した符号は $(-1)^{2\cdot2}=1$ なので、曲面の反対称行列とは異なり対称行列が現れます。

整数群の元 $u$ がある正整数 $m$ について $mu=0$ となるとき、その元はねじれ元です。ねじれ元全体を $\operatorname{Tor}H^2$ と書きます。これは二つの群から作る Tor 関手とは区別します。有限生成アーベル群をこの部分群で割ると有限階数の自由アーベル群になります。有限階数の自由アーベル群と整数値双線形形式の組をここでは格子と呼びます。双線形とは各変数を固定した他方について加法的かつ整数倍と可換であることです。

<a id="def-atop42-middle-intersection-form"></a>

<!-- formal-statement-start -->
> **定義（4次元の中間次数交叉形式）**
>
> $M$ を連結閉向き付き4次元多様体とし、$H^2(M;\mathbb Z)$ が有限生成であるとする。自由アーベル群 $L=H^2(M;\mathbb Z)/\operatorname{Tor}H^2(M;\mathbb Z)$ において
>
$$
Q_M(\bar a,\bar b)=\langle a\smile b,[M]\rangle
$$
>
> で定まる整数値双線形形式を中間次数交叉形式という。ここで $a,b$ は商の代表元である。
<!-- formal-statement-end -->

代表元にねじれ元 $t$ を足しても値は変わりません。$mt=0$ なら

$$
m\langle t\smile b,[M]\rangle
=\langle mt\smile b,[M]\rangle=0
$$

であり、整数にはねじれがないため元の評価は0です。もう一方でも同じです。cupの双線形性で整数値双線形形式となり、[cup積の次数付き可換性](../ATOP31/index.md#thm-atop31-graded-commutativity) から対称です。

<!-- definition-example-start: def-atop42-middle-intersection-form -->
**定義の確認**：$M=\mathbb{CP}^2$ は連結閉向き付き実4次元多様体です。[射影空間の環の計算](#thm-atop42-complex-projective-ring) により $H^2=\mathbb Z h$、ねじれ部分は零なので $L=\mathbb Z h$ です。定義に $a=rh,b=sh$ を代入すると

$$
Q_M(rh,sh)=rs\langle h^2,[M]\rangle=rs.
$$

したがって基底 $h$ での行列は $(1)$ です。整数値、両変数の加法性、対称性はこの式から直接確認できます。
<!-- definition-example-end -->

自由アーベル群 $L$ からその整数双対 $\operatorname{Hom}(L,\mathbb Z)$ への写像

$$
a\longmapsto \bigl(b\longmapsto Q_M(a,b)\bigr)
$$

が同型であるとき、形式は単模であるといいます。基底 $e_1,\ldots,e_r$ を選び、交叉行列の成分を $P_{ij}=Q_M(e_i,e_j)$ とします。

入力を $a=\sum_i a_i e_i$ とすると、双対基底に関する写像の第 $j$ 成分は

$$
Q_M(a,e_j)=\sum_i P_{ij}a_i
$$

です。従ってこの写像は整数係数行列 $P^\mathsf{T}$ で表されます。同型であることはこの転置行列、したがって $P$ が整数係数の逆行列を持つことと同値です。

行列式の積は1なのでその行列式は $\pm1$ です。逆に行列式が $\pm1$ なら、整数の余因子を並べた随伴行列をその行列式で割って逆行列を得ます。従って逆行列は整数係数です。

<a id="thm-atop42-unimodularity"></a>

<!-- formal-statement-start -->
> **定理（整数交叉格子の単模性）**
>
> $M$ を連結閉向き付き4次元多様体とし、$H_2(M;\mathbb Z),H_1(M;\mathbb Z)$ は有限生成とする。このとき $Q_M$ は対称かつ単模である。$L$ の任意の整数基底で交叉行列の行列式は $\pm1$ であり、$L\otimes_{\mathbb Z}\mathbb Q$ 上へ拡張した形式は非退化である。向きを反転すると $Q_M$ は $-Q_M$ になる。
<!-- formal-statement-end -->

### 証明の見取り図

普遍係数定理でコホモロジー類をホモロジーへの整数評価に移し、Poincaré双対性で評価の入力を再びコホモロジーに戻します。この二つの同型が交叉行列の整数逆を作ります。

<!-- proof-start -->
### 証明

[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) を次数2へ適用すると

$$
\begin{gathered}
0\to\operatorname{Ext}(H_1(M),\mathbb Z)
\to H^2(M;\mathbb Z)\\
\xrightarrow{\ e\ }\operatorname{Hom}(H_2(M),\mathbb Z)
\to0
\end{gathered}
$$

が得られます。$e$ は $a$ を $u\mapsto\langle a,u\rangle$ に送る写像です。有限生成群を自由部分と有限巡回群の直和に分解すると、自由部分の Ext は零で、$\mathbb Z/m$ の Ext は $\mathbb Z/m$ です。後者は自由分解 $\mathbb Z\xrightarrow{m}\mathbb Z$ を双対にした $m$ 倍写像の余核として得られます。従って左端は有限群です。一方右端は有限階数の自由群ですから、$e$ の核はちょうど $H^2$ のねじれ部分であり、

$$
\bar e:L\xrightarrow{\cong}
\operatorname{Hom}(H_2(M)/\operatorname{Tor}H_2(M),\mathbb Z)
$$

です。$H^2$ の有限生成性もこの列から従います。

[Poincaré双対性](../ATOP36/index.md#thm-atop36-poincare-duality) で $D_M:H^2\to H_2$ は同型なので、ねじれ元をねじれ元へ移し、逆写像もそうします。従って商に同型 $\bar D_M:L\to H_2/\operatorname{Tor}H_2$ が得られます。$\bar e$ の後に $\bar D_M$ で前合成すれば、二つの同型の合成

$$
a\longmapsto
\bigl(b\longmapsto\langle a,b\frown[M]\rangle\bigr)
$$

が $L$ から整数双対への同型となります。[cup積とcap積の評価関係](../ATOP35/index.md#thm-atop35-cup-evaluation) と次数2の可換性によりこの評価は $\langle b\smile a,[M]\rangle=Q_M(a,b)$ です。従って定義した形式は単模です。基底の行列を $P$ とすれば整数逆があるので $\det P=\pm1$、有理数上でも逆が存在し、全ての $b$ に対して $Q_M(a,b)=0$ となる $a$ は零です。階数0では空行列の行列式を1とする規約で同じ主張が成り立ちます。

向き反転は基本類を $-[M]$ に変えるので、定義から全成分の符号が反転します。
<!-- proof-end -->

滑らかな閉多様体では上の有限生成の仮定は満たされます。第2節の Euclid 埋め込みと開管状近傍へのレトラクションを $M$ に適用します。コンパクトな $M$ と近傍の外部の距離は正なので、十分細かい有限範囲の立方体格子で $M$ に触れる閉立方体とその面全てを集めた有限胞体複体 $K$ は近傍の中に収まります。$M\hookrightarrow K$ の後にレトラクションを適用すれば恒等となるので、ホモロジーでも $H_j(M)$ は $H_j(K)$ の直和因子です。[胞体ホモロジー定理](../ATOP22/index.md#thm-atop22-cellular-comparison) で後者は有限生成であり、前者も有限生成です。

もう一つの例は積の向きの $S^2\times S^2$ です。球面の2次類 $\omega$ を基本類への評価が1となるよう選び、二つの射影による引戻しを $a,b$ とします。[有限型コホモロジーのKünneth公式](../ATOP30/index.md#thm-atop30-kunneth-cohomology) では Tor が零で、$a,b$ が2次の基底です。各球面に4次群がないので $a^2=b^2=0$。外積の評価と積の向きから $\langle a\smile b,[M]\rangle=1$ です。よって

$$
Q_{S^2\times S^2}=
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

この行列の行列式は $-1$。整数ベクトル $(r,s)$ の自己交叉は $2rs$ で必ず偶数です。対して $\mathbb{CP}^2$ の生成元は自己交叉1です。形式の整数基底を変えても、自己交叉として現れる整数の集合は変わりません。

有理数上では $a+b,a-b$ による基底変換で$S^2\times S^2$ の交叉行列を $\operatorname{diag}(2,-2)$ にできます。しかし変換行列の行列式は $-2$ で、整数基底の変換ではありません。この違いが整数格子と有理ベクトル空間の違いです。

滑らかな4次元の場合、[de Rham比較の積との整合性](../ATOP41/index.md#thm-atop41-ring) によって実係数へ移した形式は閉2形式の wedge積の積分としても計算できます。すなわち $\alpha,\beta$ が実係数での対応する閉形式なら

$$
Q_M(a,b)=\int_M\alpha\wedge\beta.
$$

この評価が多様体上の積分になる理由も確認します。最高次形式を座標球に従属する有限の [1の分割](../../GEO/GEO4/index.md#thm-geo4-partition-of-unity) で分けます。各項は座標球内にコンパクトな台を持ち、最高次なので閉形式です。その台を含む座標円板の相対基本類を使えば、切除により基本類の評価は局所円板の評価になります。滑らかな鎖で円板を分割して積分すると座標積分に一致し、[積分写像の余境界との可換性](../ATOP41/index.md#thm-atop41-stokes-chain) により、相対サイクルの代表を境界分だけ変えても閉形式の評価は変わりません。各項を足せば多様体上の積分です。整数の左辺は整数類から係数を実数へ移したものです。実数への移行ではねじれが消えるので、積分だけで整数格子の全情報が得られるわけではありません。

## 6. 演習

<a id="ex-atop42-a1"></a>
### ATOP42-A1 交点の符号
- Level: A

標準向きの平面で二つの曲線が原点で交わり、正の接方向が $u=(2,1),v=(1,3)$ である。横断性と符号、順を交換した符号を求めよ。

<!-- solution-start -->
[補次元の横断交叉の符号](#def-atop42-intersection-sign) の局所的な条件を確かめるため、二列を持つ行列を作る。行列式は

$$
\det\begin{pmatrix}2&1\\1&3\end{pmatrix}=6-1=5.
$$

零でないので二列は独立で接空間の直和は平面全体である。正なので符号は $+1$。順を交換すると行列式は $-5$ となり符号は $-1$。
<!-- solution-end -->

<a id="ex-atop42-a2"></a>
### ATOP42-A2 トーラスの交叉数
- Level: A

トーラスの標準基底を $x,y$ とし、$J(x,y)=1,\ J(y,x)=-1,\ J(x,x)=J(y,y)=0$ とする。$J(3x-2y,x+4y)$ を求めよ。

<!-- solution-start -->
[交叉対の定義](#def-atop42-intersection-pairing) の双線形性で四項に分ける。

$$
\begin{aligned}
J(3x-2y,x+4y)
&=3J(x,x)+12J(x,y)\\
&\quad-2J(y,x)-8J(y,y)\\
&=0+12+2-0=14.
\end{aligned}
$$

二つの列ベクトルの行列式 $3\cdot4-(-2)\cdot1$ と一致する。
<!-- solution-end -->

<a id="ex-atop42-a3"></a>
### ATOP42-A3 ねじれは何を測れないか
- Level: A

連結閉向き付き4次元多様体の $H^2(M;\mathbb Z)$ に $5t=0$ となる類 $t$ があるとする。任意の $b\in H^2(M;\mathbb Z)$ に対する $\langle t\smile b,[M]\rangle$ を求めよ。

<!-- solution-start -->
[cup積の双線形性](../ATOP31/index.md#thm-atop31-descend) から

$$
5\langle t\smile b,[M]\rangle
=\langle 5t\smile b,[M]\rangle=0.
$$

評価の値は整数であり、整数 $z$ が $5z=0$ を満たせば $z=0$。よって求める評価は零。このため [中間次数交叉形式](#def-atop42-middle-intersection-form) ではねじれを商にしても値は変わらない。
<!-- solution-end -->

<a id="ex-atop42-a4"></a>
### ATOP42-A4 射影空間の次数
- Level: A

$\mathbb{CP}^3$ において $h$ を超平面の双対類とする。$(1+2h)(1-h+h^2)$ と $\langle h^3,[\mathbb{CP}^3]\rangle$ を求めよ。

<!-- solution-start -->
[複素射影空間の環](#thm-atop42-complex-projective-ring) は $\mathbb Z[h]/(h^4)$ である。分配して

$$
(1+2h)(1-h+h^2)=1+h-h^2+2h^3.
$$

各項の次数は順に0,2,4,6で、消える次数8以上の項はない。同定理の最上次の評価は1であるから $\langle h^3,[\mathbb{CP}^3]\rangle=1$。
<!-- solution-end -->

<a id="ex-atop42-b1"></a>
### ATOP42-B1 法円板の相対群
- Level: B

$E$ を開2円板、$E'=E\setminus\{0\}$ とし、$V$ を二つの円周の非交和とする。$H^1(E\times V,E'\times V)$ と $H^2(E\times V,E'\times V)$ を求め、各成分の法円板への評価が $(1,-1)$ になる類の一意性を示せ。

<!-- solution-start -->
第2節の [相対双対類の構成](#thm-atop42-relative-dual) の直積の計算を用いる。相対鎖群は自由であり、$H_j(E,E')$ は $j=2$ の整数群だけなので [Künneth公式](../ATOP30/index.md#thm-atop30-kunneth-homology) の Tor が零、相対ホモロジーは $H_{j-2}(V)$ である。

$$
H_0(E\times V,E'\times V)=H_1(E\times V,E'\times V)=0,
$$

$$
H_2(E\times V,E'\times V)=H_0(V)=\mathbb Z^2.
$$

[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) で1次の Hom と Ext はともに零、2次は Ext が零で Hom が $\mathbb Z^2$ になる。2次の二つの座標は法円板の相対基本類を第一因子、各成分の点を第二因子とする外積への評価である。従って評価の組 $(1,-1)$ はただ一つの類を指定する。二つ目の成分では法の向きに反対の生成元を選んだことになる。
<!-- solution-end -->

<a id="ex-atop42-b2"></a>
### ATOP42-B2 負の交点と絶対評価
- Level: B

向き付き閉曲面の二つの向き付き埋め込み円 $A,B$ が横断的に3点で交わり、順に $+1,-1,+1$ の符号を持つとする。$B$ の向きを逆にした円を $B'$ とし、相対双対類の $A$ への引戻しと $J([A]_M,[B']_M)$ の変化を説明せよ。

<!-- solution-start -->
$B$ の接基底の向きを反転すると、法、接の順で周囲の向きが固定されるため法方向の向きも反転する。[相対双対類の一意性](#thm-atop42-relative-dual) で $u_{B'}=-u_B$。引戻しも加法的なので、$A$ 上の三つの局所円板への評価は $(-1,+1,-1)$ になる。[切除定理](../ATOP19/index.md#thm-atop19-excision) で $[A]$ の相対像は三つの局所基本類の和だから

$$
\langle i_A^*\bar u_{B'},[A]\rangle=-1+1-1=-1.
$$

[横断交叉とcup積の一致](#thm-atop42-geometric-intersection) よりこれが $J([A]_M,[B']_M)$ である。元の交叉数は $1-1+1=1$ であり、符号が逆になる。
<!-- solution-end -->

<a id="ex-atop42-b3"></a>
### ATOP42-B3 整数基底と有理基底
- Level: B

自由アーベル群 $L=\mathbb Za\oplus\mathbb Zb$ の交叉行列を $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ とする。$u=a+b,\ v=a-b$ での行列を求め、この二元が整数基底でないこと、有理基底ではあることを示せ。

<!-- solution-start -->
形式の双線形性により

$$
Q(u,u)=0+1+1+0=2,\qquad
Q(v,v)=0-1-1+0=-2,
$$

$$
Q(u,v)=0-1+1-0=0.
$$

行列は $\operatorname{diag}(2,-2)$ である。元の行列を $P$、新しい二元の係数を列に持つ行列を $T$ と置くと、双線形性により新しい行列は $T^\mathsf{T}PT$ となる。基底変換の列は $(1,1),(1,-1)$ で行列式は $-2$。逆行列を整数に持たないので整数基底ではない。実際 $a=(u+v)/2$ であって整数結合では表せない。一方行列式が非零なので有理数上では逆を持ち基底になる。元の単模行列と変換後の行列式はそれぞれ $-1,-4$ で、変換による行列式の倍率 $(-2)^2=4$ と整合する。
<!-- solution-end -->

<a id="ex-atop42-b4"></a>
### ATOP42-B4 普遍係数と単模性
- Level: B

連結閉向き付き4次元多様体で $H_1(M)\cong\mathbb Z\oplus\mathbb Z/3$、$H_2(M)\cong\mathbb Z^2\oplus\mathbb Z/3$ と仮定する。$H^2$ のねじれ部分、自由格子の階数、交叉行列が $\begin{pmatrix}2&0\\0&1\end{pmatrix}$ となり得るかを答えよ。

<!-- solution-start -->
[コホモロジーの普遍係数定理](../ATOP29/index.md#thm-atop29-cohomology-uct) の Ext は自由部分からは0、巡回部分の自由分解の双対から $\mathbb Z/3$ である。Hom は有限巡回部分を0に送るので $\mathbb Z^2$。従って短完全列は

$$
0\to\mathbb Z/3\to H^2(M)\to\mathbb Z^2\to0.
$$

右端の基底 $e_1,e_2$ の持上げを $x_1,x_2$ と選ぶと、$(m,n)\mapsto mx_1+nx_2$ は射影との合成が恒等になる切断である。従って $H^2\cong\mathbb Z^2\oplus\mathbb Z/3$。ねじれは $\mathbb Z/3$、自由格子の階数は2である。与えられた行列の行列式は2なので整数逆行列はない。[整数交叉格子の単模性](#thm-atop42-unimodularity) に反するため、整数基底での交叉行列にはなり得ない。有理数上で非退化であるだけではこの結論を出せない。
<!-- solution-end -->

<a id="ex-atop42-c1"></a>
### ATOP42-C1 複素射影平面と球面の積の比較
- Level: C

$\mathbb{CP}^2$ の標準向きとその逆向き、$S^2\times S^2$ の積の向きについて、中間次数交叉行列を導け。後者の二つの因子の球面の交叉数も幾何的に確認せよ。さらに整数基底変換で後者を $\operatorname{diag}(1,-1)$ にできないことを示せ。

<!-- solution-start -->
[複素射影空間の環](#thm-atop42-complex-projective-ring) では $H^2=\mathbb Zh$、$\langle h^2,[M]\rangle=1$。したがって交叉行列は $(1)$。向きが反転した基本類は $-[M]$ なので行列は $(-1)$ となる。

球面の積では、球面の正の基本類を1と評価する2次類を $\omega$ とし、射影からの引戻しを $a,b$ とする。[Künneth公式](../ATOP30/index.md#thm-atop30-kunneth-cohomology) の Tor は零で2次の二元 $a,b$ が整数基底になる。球面には4次コホモロジーがないから

$$
a^2=b^2=0,\qquad \langle a\smile b,[S^2\times S^2]\rangle=1.
$$

最後の評価は法を第一因子、接を第二因子とした積基本類に対する外積評価 $1\cdot1$ である。2次どうしは符号なしで交換できるので行列は

$$
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

幾何的にも $A=S^2\times\{P\}$、$B=\{P\}\times S^2$ は閉向き付き埋め込み部分多様体で、交点 $(P,P)$ における接空間は二因子の直和となる。

積の向きは第一因子、第二因子の順なので交点の符号は1。

[横断交叉とcup積の一致](#thm-atop42-geometric-intersection) で交叉対は1であり、逆順でも実2次元ブロック交換の符号 $(-1)^4=1$ である。

これは $A$ の逆双対が $b$、$B$ の逆双対が $a$ であることとも一致する。

最後に $ra+sb$ の自己交叉は

$$
Q(ra+sb,ra+sb)=2rs
$$

で、常に偶数である。$\operatorname{diag}(1,-1)$ の最初の基底元の自己交叉は1で奇数である。整数基底変換は同じ格子の全ての元を一対一に表すため、自己交叉の偶奇を変えることはできない。よってその整数基底変換は存在しない。両行列の行列式は $-1$ なので、単模性だけから整数形式の同型を結論できないことも分かる。
<!-- solution-end -->

## 7. 位相幾何学の先へ

基本群から始め、鎖と境界、ホモロジー、コホモロジーの積、基本類による双対性を作ってきました。ここではそれらを一つの計算にまとめ、局所の向き付き交点が大域的な整数形式へ移ることを示しました。複素幾何では部分多様体から作る類の積へ、4次元トポロジーでは交叉格子と多様体の分類の問題へつながります。交叉形式が強力な不変量であることと、それだけで任意の多様体を分類できることは別の主張です。
