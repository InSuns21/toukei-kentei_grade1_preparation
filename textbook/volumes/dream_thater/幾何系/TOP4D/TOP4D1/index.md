# TOP4D1 閉向き付き4次元多様体・Euler標数・符号数・交叉形式

二つの空間のホモロジー群を求めると、各次元に何本の独立なサイクルがあるか分かります。しかし、それらの類が互いにどう交わるかは群だけでは分かりません。4次元では2次の類同士の積がちょうど最高次になります。これを整数で測る交叉形式が、4次元多様体の分類を考える入口です。本講では整数格子とその実数上の符号の情報を区別し、Euler標数と符号数を具体例から計算します。

## 1. 閉向き付き4次元多様体の不変量

本講の多様体はHausdorff・第二可算な位相多様体です。各点の近傍が $\mathbb R^4$ の開集合と同相であるとし、閉とはコンパクトかつ境界なしという意味です。特に滑らかな座標変換は仮定しません。連結なものを扱い、[向き付け](../../ATOP/ATOP34/index.md#def-atop34-orientation) を固定します。整数係数の [基本類](../../ATOP/ATOP34/index.md#def-atop34-fundamental-class) を $[M]$ と書きます。[基本類の存在一意性](../../ATOP/ATOP34/index.md#thm-atop34-fundamental-class) により、選んだ向きに対応する基本類が一つ定まります。これは各点の局所向きに対応する最高次ホモロジー類です。

整数係数のホモロジー群を $H_i(M)$、コホモロジー群を $H^i(M)$ と略記します。ここで有限生成性を確保するため、Hatcher, [Algebraic Topology, Appendix, Corollaries A.8–A.9 (p.527)](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=536) を用います。コンパクト位相多様体はある Euclid 空間に埋め込め、その像の開近傍から像へのレトラクション（像上では恒等となる連続写像）が存在します。従って有限単体複体のレトラクトにもなります。これは外部定理として用いる部分であり、多様体自身の三角形分割を仮定する主張ではありません。

有限単体複体 $K$ への包含 $i:M\to K$ とレトラクション $r:K\to M$ について $r\circ i=\mathrm{id}_M$ です。従って誘導ホモロジー写像も $r_*i_*=\mathrm{id}$ を満たし、$H_j(M)$ は有限生成群 $H_j(K)$ の像になります。[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) により後者は有限生成なので前者も有限生成です。

有限生成アーベル群は自由アーベル群と有限アーベル群の直和に分解できます。$H_i(M)$ の自由部分の階数を $b_i$ と書きます。これが第 $i$ Betti数です。例えば $H_i=\mathbb Z^2\oplus\mathbb Z/3$ なら $b_i=2$ であり、有限巡回群の部分は数えません。[胞体数の Euler 標数](../../ATOP/ATOP22/index.md#thm-atop22-euler) で学んだ交代和を、胞体分割がなくてもホモロジーの階数から計算します。4次元での式は以下です。

$$
\chi(M)=b_0-b_1+b_2-b_3+b_4.
$$

次数4を超える群が零であることは後述する双対性から従います。同相写像はホモロジー群の同型を誘導するので、この整数は位相的な不変量です。

<a id="prop-top4d1-euler-duality"></a>

<!-- formal-statement-start -->
> **命題（閉向き付き4次元多様体のEuler標数）**
>
> $M$ を連結閉向き付き位相4次元多様体とし、$b_i$ を整数係数ホモロジー群の自由階数とする。このとき
>
$$
b_0=b_4=1,\qquad b_1=b_3,
$$
>
> かつ $i>4$ では $H_i(M)=0$ である。Euler標数は
>
$$
\chi(M)=2-2b_1+b_2
$$
>
> となる。
<!-- formal-statement-end -->

### 証明の見取り図

整数係数の[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality)はホモロジーとコホモロジーを結びます。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)によれば、両者の同じ次数における自由階数は一致します。この二つを組み合わせて次数 $i$ と $4-i$ の階数を結びます。

<!-- proof-start -->
### 証明

[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) を次数 $i$ に適用すると短完全列

$$
\begin{gathered}
0\longrightarrow\operatorname{Ext}(H_{i-1}(M),\mathbb Z)
\longrightarrow H^i(M)\\
\longrightarrow\operatorname{Hom}(H_i(M),\mathbb Z)
\longrightarrow0
\end{gathered}
$$

を得ます。

ここで $\operatorname{Hom}(A,\mathbb Z)$ はアーベル群 $A$ から整数への準同型全体の群であり、$\operatorname{Ext}$ は同定理の $\operatorname{Ext}_{\mathbb Z}^1$ の略記です。

自由部分からの Ext は零です。有限巡回群 $\mathbb Z/m$（$m\ge2$）の場合、自由分解の $m$ 倍写像を整数双対化して、その余核を取ります。

$$
\operatorname{Ext}(\mathbb Z/m,\mathbb Z)
=\operatorname{coker}(\mathbb Z\xrightarrow{m}\mathbb Z)
\cong\mathbb Z/m.
$$

従って左の Ext 群は有限です（$i=0$ では $H_{-1}=0$ なので左端は零）。右の Hom 群は自由部分の双対 $\mathbb Z^{b_i}$ で、有限部分から整数への準同型は零です。同定理の群としての分裂により $H^i(M)$ は有限群と $\mathbb Z^{b_i}$ の直和です。よって有限生成であり、自由階数は $b_i$ です。

ここで $\frown$ は [cap積](../../ATOP/ATOP35/index.md#def-atop35-cap) であり、$i$ 次のコホモロジー類を4次の基本類に作用させると $(4-i)$ 次のホモロジー類が得られます。[閉多様体のPoincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) で $n=4$、係数 $\mathbb Z$ を選ぶと

$$
D_M:H^i(M)\xrightarrow{\cong}H_{4-i}(M),
\qquad a\longmapsto a\frown[M].
$$

したがって $0\le i\le4$ では $b_i=b_{4-i}$ です。負次数のコホモロジーは零なので $i>4$ のホモロジーも零です。連結多様体は局所道連結なので道連結であり、$H_0(M)=\mathbb Z$ です。従って $b_0=b_4=1$、$b_1=b_3$ を交代和に代入して

$$
\chi(M)=1-b_1+b_2-b_1+1=2-2b_1+b_2
$$

となります。
<!-- proof-end -->

例えば4次元球面 $S^4$ は0次と4次の胞体を一つずつ持ち、[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) から $b_1=b_2=0$ です。よって $\chi(S^4)=2$。一方 $S^1\times S^3$ を考えます。[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology) を各因子の球面に適用すると、積の非零群が次数0,1,3,4で各 $\mathbb Z$ となるので $\chi=0$ です。次に、階数だけでは失われる中間次数の積の情報を取り出します。

## 2. 整数の交叉形式と単模性

[4次元の中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form) を再利用します。$H^2(M)$ のねじれ元（ある正整数倍で零になる元）の部分群を $\operatorname{Tor}H^2(M)$ と書きます。これは二つの群を入力とする [Tor 関手](../../ATOP/ATOP29/index.md#def-atop29-tor) とは異なる記法です。自由格子を

$$
L=H^2(M)/\operatorname{Tor}H^2(M)
$$

とします。$L$ は階数 $b_2$ の自由アーベル群です。$a,b$ をコホモロジー類、その商での元を $\bar a,\bar b$ とすると、交叉形式は

$$
Q_M(\bar a,\bar b)=\langle a\smile b,[M]\rangle
$$

です。ここで $\smile$ は [cup積のコホモロジーへの降下](../../ATOP/ATOP31/index.md#thm-atop31-descend) によって得られる類の積、括弧 $\langle\ ,\ \rangle$ は [ホモロジー類への評価](../../ATOP/ATOP28/index.md#prop-atop28-evaluation) です。次数 $2+2=4$ なので基本類へ評価できます。

$mt=0$ となるねじれ元 $t$ について、[cup積の双線形性](../../ATOP/ATOP31/index.md#thm-atop31-descend) から

$$
m\langle t\smile b,[M]\rangle
=\langle (mt)\smile b,[M]\rangle=0.
$$

整数にはねじれがないので評価は零です。第二変数の代表元にねじれ元 $s$ を足した場合も、$ns=0$ となる正整数 $n$ に対して

$$
n\langle a\smile s,[M]\rangle
=\langle a\smile(ns),[M]\rangle=0
$$

となるため差は零です。従って両変数について代表元に依存せず、cup積と評価の線形性から商の上で整数値双線形形式となります。[cup積の次数付き可換性](../../ATOP/ATOP31/index.md#thm-atop31-graded-commutativity) の符号は $(-1)^{2\cdot2}=1$ なので対称です。

$L$ の整数基底を $e_1,\ldots,e_{b_2}$ とすると $P_{ij}=Q_M(e_i,e_j)$ が交叉行列です。入力の係数を列ベクトル $x,y$ と書けば、双線形性により

$$
Q_M\left(\sum_i x_i e_i,\sum_j y_j e_j\right)
=\sum_{i,j}x_iP_{ij}y_j=x^\mathsf T P y.
$$

整数の交叉形式は単模、すなわち $L$ から整数双対 $\operatorname{Hom}(L,\mathbb Z)$ への写像

$$
\bar a\longmapsto(\bar b\longmapsto Q_M(\bar a,\bar b))
$$

が同型になります。これは整数基底で $\det P=\pm1$ であることと同値です（階数0の空行列の行列式は1）。[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) の核心を、ここで再構成します。

まず [コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) の次数2の評価写像 $e$ は

$$
\begin{gathered}
0\to\operatorname{Ext}(H_1(M),\mathbb Z)\to H^2(M)\\
\xrightarrow{e}\operatorname{Hom}(H_2(M),\mathbb Z)\to0
\end{gathered}
$$

を満たします。写像 $e$ は $a$ を $u\mapsto\langle a,u\rangle$ に送ります。左端は有限なので完全性から $\ker e$ の各元はねじれ元です。

逆に $ma=0$ なら $me(a)=e(ma)=0$ となり、右端は自由群でねじれを持たないため $e(a)=0$ です。従って $\ker e$ はちょうどねじれ部分です。

右端は $H_2$ のねじれを零に送ります。従って $F=H_2(M)/\operatorname{Tor}H_2(M)$ とすれば

$$
\bar e:L\xrightarrow{\cong}\operatorname{Hom}(F,\mathbb Z).
$$

一方 [Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) の次数2の同型とその逆はねじれ元をねじれ元へ送るので、商の同型 $\bar D:L\to F$ が得られます。

この同型による前合成を考えます。

$$
\operatorname{Hom}(F,\mathbb Z)
\longrightarrow\operatorname{Hom}(L,\mathbb Z),
\qquad\phi\longmapsto\phi\circ\bar D.
$$

その逆写像は $\psi\mapsto\psi\circ\bar D^{-1}$ なので同型です。これと $\bar e$ を合成すると、$L$ から整数双対への同型になります。実際 [cup積とcap積の評価関係](../../ATOP/ATOP35/index.md#thm-atop35-cup-evaluation) により

$$
\begin{aligned}
(\bar e(\bar a)\circ\bar D)(\bar b)
&=\langle a,b\frown[M]\rangle\\
&=\langle b\smile a,[M]\rangle\\
&=Q_M(\bar a,\bar b).
\end{aligned}
$$

この同型を整数基底とその双対基底（$e^j(e_k)$ が $j=k$ のとき1、それ以外は0）で表します。$\bar a=\sum_i x_i e_i$ を入力すると、その像の第 $j$ 座標は

$$
Q_M(\bar a,e_j)=\sum_i x_iP_{ij}
=(P^\mathsf T x)_j.
$$

従って行列は $P^\mathsf T=P$ であり、同型の逆も整数係数なので整数の逆行列を持ちます。その行列式と逆行列の行列式は整数で積が1だから $\det P=\pm1$ です。逆に整数行列で行列式が $\pm1$ なら余因子行列の転置を行列式で割った逆行列が整数係数になります。

実数上の非退化性とは、全ての $y$ に対し $x^\mathsf T Py=0$ となる $x$ が零だけであるという条件です。有限次元の基底の各列を $y$ に代入すれば、条件は次のように言い換えられます。

$$
P^\mathsf T x=0\quad\Longrightarrow\quad x=0.
$$

従って実数上の非退化性は行列の実数上での可逆性と同値です。この条件だけでは、整数の逆は保証されません。

例えば $(2)$ という1行1列の行列は実数上で逆 $(1/2)$ を持ちますが整数の逆を持ちません。従って閉向き付き4次元多様体の自由格子の整数基底における交叉行列としては現れません。

## 3. 符号数：実数上で残る情報

整数基底を変えても同じ形式を表すので、行列の成分の大小そのものを不変量にすることはできません。実数上へ拡張して、自己交叉が正になる独立な方向と負になる独立な方向の数を取り出します。

実数ベクトル空間 $L\otimes_{\mathbb Z}\mathbb R$ に $Q_M$ を双線形に拡張します。基底を使えばこれは $\mathbb R^{b_2}$ 上で先ほどの式 $x^\mathsf T P y$ を実数座標に許したものです。整数基底の変換行列 $T$ の列は新しい基底の座標です。新座標 $x',y'$ の旧座標は $Tx',Ty'$ なので

$$
(Tx')^\mathsf T P(Ty')=(x')^\mathsf T(T^\mathsf T PT)y'.
$$

従って新しい行列は $T^\mathsf T PT$ です。

[慣性指数](../../../基礎科目/LA/LA6/index.md#def-la6-inertia-index) は実対称行列の正・負・零固有値の個数です。[Sylvesterの慣性法則](../../../基礎科目/LA/LA6/index.md#thm-la6-inertia) によれば、この三つ組は可逆行列による合同変換で不変です。ここでは $P$ は実対称行列なので Hermitian 行列でもあり、基底変更の実可逆行列 $T$ の共役転置は転置に一致します。従って同定理を使えます。

実固有ベクトル $v\ne0$ に対して $Pv=\lambda v$ なら、自己交叉の実数版は

$$
v^\mathsf T Pv=\lambda v^\mathsf T v.
$$

$v^\mathsf T v>0$ なので、固有値の符号がその方向の自己交叉の符号になります。交叉行列は単模なので零固有値はありません。

<a id="def-top4d1-signature"></a>

<!-- formal-statement-start -->
> **定義（4次元多様体の符号数）**
>
> $M$ を連結閉向き付き位相4次元多様体とする。整数交叉形式を任意の整数基底で表した行列 $P$ の正・負固有値の個数を重複度込みでそれぞれ $b_2^+,b_2^-$ とする。このとき
>
$$
\sigma(M)=b_2^+-b_2^-
$$
>
> を符号数（signature）という。$b_2=0$ の場合は両方の個数を0とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-top4d1-signature -->
**定義の確認**：$M=S^2\times S^2$ は連結なコンパクト境界なしの球面二つの積で、局所座標も2次元ずつの積なので4次元です。各球面の向きを順に並べた積の向きを選びます。[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) に続く計算例を用います。球面の2次類 $\omega$ を基本類で1と評価するように選び、第一・第二射影 $p_1,p_2$ による引戻しを $a=p_1^*\omega,b=p_2^*\omega$ とします。[有限型コホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology) により、球面の群は自由なので $a,b$ が $H^2(M)$ の整数基底で、ねじれ商でも同じ基底です。

ここで $a^2$ は $a\smile a$ の略記です。[cup積の自然性](../../ATOP/ATOP31/index.md#thm-atop31-naturality) から $a^2=b^2=0$（各球面の4次群は零）、積の向きでの外積の評価は $1\cdot1=1$ です（第4.2節で計算します）。[cup積の次数付き可換性](../../ATOP/ATOP31/index.md#thm-atop31-graded-commutativity) により二つの順序の評価は等しくなります。従って交叉形式を基底 $(a,b)$ で評価すると

$$
\begin{gathered}
Q_M(a,a)=Q_M(b,b)=0,\\
Q_M(a,b)=Q_M(b,a)=1,\\
P=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\end{gathered}
$$

この実対称行列の固有値を求めるため、$I$ を2行2列の単位行列、$\lambda$ を固有値の候補として、非零解を持つ条件 $(\lambda I-P)v=0$ を行列式で判定します。

$$
\det(\lambda I-P)
=\det\begin{pmatrix}\lambda&-1\\-1&\lambda\end{pmatrix}
=\lambda^2-1.
$$

根は $1,-1$ で、それぞれ固有ベクトル $(1,1)^\mathsf T,(1,-1)^\mathsf T$ を持ちます。実際、前者は $P$ で同じ列に、後者はその負の列に移ります。よって $b_2^+=b_2^-=1$ で $\sigma=0$ です。

第一基底元 $a$ の自己交叉は $Q_M(a,a)=0$ ですが、その座標列 $(1,0)^\mathsf T$ に行列を作用させると $(0,1)^\mathsf T$ となります。従って第一基底元は行列の核に属さず、自己交叉が零であることと零固有値の存在は別の条件です。
<!-- definition-example-end -->

符号数は向きの選択に敏感です。向きを逆転した多様体を $-M$ と書きます。基本類だけが $-[M]$ に変わるので交叉行列は $-P$ になります。Euler標数はホモロジー群から決まるので変わりません。

<a id="prop-top4d1-signature-relations"></a>

<!-- formal-statement-start -->
> **命題（符号数とEuler標数の関係）**
>
> $M$ を連結閉向き付き位相4次元多様体とする。$b_i$ を第 $i$ Betti数、$b_2^\pm$ を交叉行列の正・負固有値の個数とする。$\chi(M)$ をEuler標数、$\sigma(M)$ を符号数、$-M$ を逆向きの多様体とすると、
>
$$
\begin{gathered}
b_2^\pm=\frac{\chi(M)-2+2b_1\pm\sigma(M)}{2},\\
|\sigma(M)|\le b_2,\qquad \chi(M)\equiv\sigma(M)\pmod 2,\\
\sigma(-M)=-\sigma(M),\qquad\chi(-M)=\chi(M)
\end{gathered}
$$
>
> が成立する。符号数は向きを保つ同相で不変である。
<!-- formal-statement-end -->

### 証明の見取り図

[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity)で零固有値が消えるため、正と負の個数の和は $b_2$、差は符号数です。この二つの一次方程式を解きます。同相による不変性は基本類と[cup積の自然性](../../ATOP/ATOP31/index.md#thm-atop31-naturality)を用います。

<!-- proof-start -->
### 証明

[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) から $\det P\ne0$ なので

$$
b_2=b_2^++b_2^-,\qquad \sigma=b_2^+-b_2^-.
$$

加減すると $2b_2^+=b_2+\sigma$、$2b_2^-=b_2-\sigma$ です。[Euler標数の関係式](#prop-top4d1-euler-duality) より $b_2=\chi-2+2b_1$ を代入すれば表示式を得ます。両個数が非負の整数なので $-b_2\le\sigma\le b_2$、また $b_2-\sigma=2b_2^-$ は偶数です。$\chi-b_2=2-2b_1$ も偶数なので $\chi-\sigma$ は偶数です。

向き反転では $P$ が $-P$ になるため固有値の正負が入れ替わり、差の符号が逆になります。ホモロジー群には向きを使わないので $\chi$ は変わりません。

向きを保つ同相 $f:M\to N$ は基本類を $f_*[M]=[N]$ に移し、コホモロジーの引戻し $f^*$ はねじれ部分も同型に移します。[cup積の自然性](../../ATOP/ATOP31/index.md#thm-atop31-naturality) により積と引戻しを交換します。さらに [コホモロジーの引戻し](../../ATOP/ATOP28/index.md#thm-atop28-pullback) の定義では、引戻したコチェインを鎖に作用させることは元のコチェインを押出した鎖に作用させることなので、

$$
\begin{aligned}
Q_M(\overline{f^*a},\overline{f^*b})
&=\langle f^*(a\smile b),[M]\rangle\\
&=\langle a\smile b,f_*[M]\rangle\\
&=Q_N(\bar a,\bar b).
\end{aligned}
$$

従って整数格子の同型が形式を保ちます。引戻した基底で行列は一致し、別の基底でも [Sylvesterの慣性法則](../../../基礎科目/LA/LA6/index.md#thm-la6-inertia) で正負の個数は不変です。
<!-- proof-end -->

例えば $b_1=0,\chi=5,\sigma=1$ なら $b_2=3$、$b_2^+=2,b_2^-=1$ です。一方 $\chi=5,\sigma=0$ は偶奇の条件に反しており、このような多様体は存在しません。ただし整数条件を満たすことだけで存在を保証するわけではありません。

## 4. 複素射影平面と球面の積

### 4.1 複素射影平面

複素射影平面 $\mathbb{CP}^2$ は複素3次元空間の原点を除き、非零複素数倍を同一視した空間です。複素座標二つの局所模型を持つので実4次元です。単位球面からの商でコンパクトかつ連結であり、複素座標が定める向きを選びます。

[複素射影空間の整数係数コホモロジー環](../../ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring) により、$h$ を複素超平面の基本類の Poincaré 双対（2次コホモロジー類）とすると

$$
H^*(\mathbb{CP}^2)\cong\mathbb Z[h]/(h^3),
\qquad \deg h=2,\quad
\langle h^2,[\mathbb{CP}^2]\rangle=1.
$$

ここで $H^*$ は全次数のコホモロジー環、$h^k$ は $k$ 個の $h$ のcup積（$h^0=1$）です。

次数0,2,4で各 $\mathbb Z$、次数1,3では零です。第1節の[普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)による階数の一致から、ホモロジーの自由階数は順に $(1,0,1,0,1)$ です。従って $\chi=3$。整数基底は $h$ だけであり

$$
Q(rh,sh)=rs\langle h^2,[\mathbb{CP}^2]\rangle=rs.
$$

従って交叉行列は $(1)$、$b_2^+=1,b_2^-=0,\sigma=1$ です。逆向きなら行列は $(-1)$、$\sigma=-1$、$\chi=3$ です。

### 4.2 球面の積

$S^2\times S^2$ の二つの射影を $p_1,p_2$ とします。

球面の2次コホモロジーの生成元 $\omega$ は基本類での評価が1となるように選び、$a=p_1^*\omega,b=p_2^*\omega$ とします。

[有限型コホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology) では球面のコホモロジーにねじれがないため、次数2には二つの自由生成元 $a,b$ が現れ、次数4には積の生成元が一つ現れます。

ここで $a^2$ は $a\smile a$ の略記です。積の向きでの評価も確認します。[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology) の外積で二つの基本類を掛けると積の基本類になります。局所座標で第一因子、第二因子の順に向きを並べる規約だからです。コホモロジーの外積は $p_1^*\omega\smile p_2^*\omega$ であり、[Eilenberg–Zilber定理](../../ATOP/ATOP30/index.md#thm-atop30-eilenberg-zilber) による外積の鎖と双対評価の対応から

$$
\langle a\smile b,[M]\rangle
=\langle\omega,[S^2]\rangle
 \langle\omega,[S^2]\rangle=1.
$$

$H^4(S^2)=0$ なので、[cup積の自然性](../../ATOP/ATOP31/index.md#thm-atop31-naturality) から $a^2=p_1^*(\omega^2)=0$、$b^2=0$ です。

$$
\begin{gathered}
Q(a,a)=0,\quad Q(b,b)=0,\\
Q(a,b)=Q(b,a)=1,\qquad
P=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\end{gathered}
$$

行列式は $-1$、固有値は第3節の[符号数の定義と確認例](#def-top4d1-signature)で求めた $1,-1$ です。自由階数は $(1,0,2,0,1)$ なので $\chi=4,\sigma=0$ です。

整数基底でなく実数上で見ると、$a+b,a-b$ の自己交叉は $2,-2$、互いの交叉は0です。従って正方向と負方向を目で追うことができます。ただしこの二元を整数基底にすることはできません。$a=((a+b)+(a-b))/2$ と表すのに半整数の係数が必要だからです。実数の符号数と整数格子の分類を区別することが次講の出発点になります。

| 多様体と向き | $b_1$ | $b_2$ | 交叉行列 | $\chi$ | $\sigma$ |
|---|---:|---:|---|---:|---:|
| $S^4$ | 0 | 0 | 空行列 | 2 | 0 |
| $\mathbb{CP}^2$ | 0 | 1 | $(1)$ | 3 | 1 |
| $-\mathbb{CP}^2$ | 0 | 1 | $(-1)$ | 3 | -1 |
| $S^2\times S^2$ | 0 | 2 | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | 4 | 0 |

## 5. 演習

<a id="ex-top4d1-a1"></a>
### TOP4D1-A1 Euler標数
- Level: A

連結閉向き付き4次元多様体で $H_1(M)=\mathbb Z^2\oplus\mathbb Z/5$、$H_2(M)=\mathbb Z^6\oplus\mathbb Z/5$ とする。$b_3,b_4,\chi$ を求めよ。

<!-- solution-start -->
有限巡回部分の自由階数は0なので $b_1=2,b_2=6$。[Euler標数の関係式](#prop-top4d1-euler-duality) により $b_3=b_1=2,b_4=1$ である。

$$
\chi=1-2+6-2+1=4.
$$

ねじれの位数5を加える必要はない。
<!-- solution-end -->

<a id="ex-top4d1-a2"></a>
### TOP4D1-A2 ねじれ元の交叉
- Level: A

閉向き付き4次元多様体 $M$ の整数係数2次コホモロジー類 $t$ が $7t=0$ を満たす。任意の2次類 $a,b$ について $\langle (a+t)\smile b,[M]\rangle$ と $\langle a\smile b,[M]\rangle$ が一致することを示せ。

<!-- solution-start -->
[cup積の双線形性](../../ATOP/ATOP31/index.md#thm-atop31-descend) から差は $z=\langle t\smile b,[M]\rangle$ である。さらに

$$
7z=\langle (7t)\smile b,[M]\rangle
=\langle 0,[M]\rangle=0.
$$

整数 $z$ で $7z=0$ なら $z=0$。従って両者は等しい。商を取っても交叉値は変わらない。
<!-- solution-end -->

<a id="ex-top4d1-a3"></a>
### TOP4D1-A3 正負の個数
- Level: A

連結閉向き付き4次元多様体で $b_1=1,\chi=6,\sigma=-2$ とする。$b_2^+,b_2^-$ を求めよ。

<!-- solution-start -->
[Euler標数の関係式](#prop-top4d1-euler-duality) により $6=2-2+b_2$、従って $b_2=6$。[符号数の定義](#def-top4d1-signature) と[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity)により

$$
b_2^++b_2^-=6,\qquad b_2^+-b_2^-=-2.
$$

加えると $2b_2^+=4$、引くと $2b_2^-=8$。よって $b_2^+=2,b_2^-=4$。
<!-- solution-end -->

<a id="ex-top4d1-a4"></a>
### TOP4D1-A4 整数逆行列
- Level: A

整数対称行列 $P=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ と $R=\operatorname{diag}(2,1)$ はそれぞれ整数の逆行列を持つか。また、単模性だけで閉向き付き4次元多様体の交叉行列となる可能性を排除できるのはどちらか。

<!-- solution-start -->
$\det P=2\cdot1-1\cdot1=1$ なので

$$
P^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}.
$$

積の対角成分は $2-1=1$、$-1+2=1$、非対角成分は $-2+2=0$、$1-1=0$ である。一方 $\det R=2$ で $R^{-1}=\operatorname{diag}(1/2,1)$ は整数でない。[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) から排除できるのは $R$。$P$ が単模であることだけでは、実際の多様体による実現までは結論しない。
<!-- solution-end -->

<a id="ex-top4d1-b1"></a>
### TOP4D1-B1 普遍係数と自由格子
- Level: B

連結閉向き付き4次元多様体 $M$ について $H_1(M)=\mathbb Z/4$、$H_2(M)=\mathbb Z^3\oplus\mathbb Z/4$ とする。$H^2(M)$ の群構造を普遍係数定理から求めよ。さらに整数交叉行列の階数と行列式の絶対値を求めよ。

<!-- solution-start -->
[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) の次数2では、左の Ext は $\mathbb Z/4$（自由分解の4倍写像の余核）、右の Hom は $\mathbb Z^3$（有限群から整数への準同型は零）なので

$$
0\to\mathbb Z/4\to H^2(M)\xrightarrow{e}\mathbb Z^3\to0.
$$

標準基底 $u_1,u_2,u_3$ の持上げを $v_1,v_2,v_3$ とする。写像 $s(\sum m_i u_i)=\sum m_i v_i$ は $es=\mathrm{id}$ を満たす。任意の $x\in H^2$ は $x-s(e(x))+s(e(x))$ と分解し、第一項は核に入る。核と $s(\mathbb Z^3)$ の共通部分は零（$es=\mathrm{id}$）なので

$$
H^2(M)\cong\mathbb Z/4\oplus\mathbb Z^3.
$$

ねじれ商の階数は3であり、[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) により交叉行列は3行3列で行列式の絶対値は1。
<!-- solution-end -->

<a id="ex-top4d1-b2"></a>
### TOP4D1-B2 同じ符号数と異なる整数基底
- Level: B

$L=\mathbb Z a\oplus\mathbb Z b$ の形式の行列が $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ とする。$u=a+b,v=a-b$ の張る部分群の形式を計算し、整数基底でないことを示せ。実数上の符号数は変わるか。

<!-- solution-start -->
$Q$ を与えられた行列で表される整数値双線形形式とする。$u,v$ は元の整数格子の元であり、[交叉形式の基底表示](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form) と同じ双線形展開を使うと

$$
\begin{aligned}
Q(u,u)&=0+1+1+0=2,\\
Q(v,v)&=0-1-1+0=-2,\\
Q(u,v)&=0-1+1-0=0.
\end{aligned}
$$

従って行列は $\operatorname{diag}(2,-2)$。

変換行列の列は $(1,1)^\mathsf T,(1,-1)^\mathsf T$ なので行列式は $-2$。

実数上で可逆だが整数上で可逆ではなく、$a=(u+v)/2$ も整数結合では得られない。

従って $u,v$ は整数基底ではない。

元の行列の固有値は $\pm1$、新行列の固有値は $\pm2$ であり、どちらも正負一つずつで差は0。

[Sylvesterの慣性法則](../../../基礎科目/LA/LA6/index.md#thm-la6-inertia) と一致する。

新行列の行列式は $-4$ で単模でないが、元の格子に単模性がないという結論にはならない。実際、整数 $r,s$ について

$$
ru+sv=(r+s)a+(r-s)b
$$

なので、部分群の座標は二成分が同じ偶奇の整数対に限られる。逆にそのような対 $(x,y)$ なら $r=(x+y)/2,s=(x-y)/2$ が整数であり、部分群に属する。従って新行列は元の格子全体ではなく、この部分群の整数基底での行列である。
<!-- solution-end -->

<a id="ex-top4d1-b3"></a>
### TOP4D1-B3 向きを反転できない空間
- Level: B

複素座標が定める標準の向きを持つ $M=\mathbb{CP}^2$ に向きを逆転する自己同相が存在しないことを、交叉形式から示せ。Euler標数だけでこの結論を得られるか。

<!-- solution-start -->
[複素射影空間の整数係数コホモロジー環](../../ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring) より、標準向きで $Q(h,h)=1$ となる整数基底 $h$ を持つ。自己同相 $f$ の引戻しは $\mathbb Z$ の自己同型なので $f^*h=\epsilon h$、$\epsilon\in\{1,-1\}$。従って

$$
\langle f^*h\smile f^*h,[M]\rangle
=\epsilon^2\langle h^2,[M]\rangle=1.
$$

一方、向き反転なら $f_*[M]=-[M]$ である。[cup積の自然性](../../ATOP/ATOP31/index.md#thm-atop31-naturality) と [コホモロジーの引戻し](../../ATOP/ATOP28/index.md#thm-atop28-pullback) の評価の関係から

$$
\begin{aligned}
\langle f^*h\smile f^*h,[M]\rangle
&=\langle f^*(h\smile h),[M]\rangle\\
&=\langle h^2,f_*[M]\rangle\\
&=\langle h^2,-[M]\rangle=-1.
\end{aligned}
$$

先に得た1と矛盾する。[符号数とEuler標数の関係](#prop-top4d1-signature-relations) から、符号数が1で逆向きでの符号数が $-1$ であることも同じ障害を表す。Euler標数は向き反転で変わらず両方3なので、それだけではこの矛盾を得られない。
<!-- solution-end -->

<a id="ex-top4d1-c1"></a>
### TOP4D1-C1 二つの不変量を計算して比較する
- Level: C

積の向きを持つ $M=S^2\times S^2$ と $N=S^1\times S^3$ を考える。両者の全Betti数、Euler標数、整数交叉行列、符号数を求めよ。両者の符号数が等しくても同相でないことを説明せよ。

<!-- solution-start -->
$k\ge1$ の球面 $S^k$ は0次と $k$ 次のホモロジー群だけが $\mathbb Z$ で、他は零である。[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology) では球面の群は自由なので Tor 項が零。積の各次数は因子の次数の和で得られる。

$M$ では次数の組が $(0,0),(2,0),(0,2),(2,2)$ なので

$$
(b_0,b_1,b_2,b_3,b_4)_M=(1,0,2,0,1),
\qquad \chi(M)=4.
$$

球面の基本類で1と評価する2次類を $\omega$、射影を $p_1,p_2$ とし、$a=p_1^*\omega,b=p_2^*\omega$ とする。[有限型コホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology) により $a,b$ が整数基底で、外積の評価は積の向きに対して $1\cdot1=1$。[cup積の自然性](../../ATOP/ATOP31/index.md#thm-atop31-naturality) で $a^2=b^2=0$。よって

$$
P_M=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\quad \det(\lambda I-P_M)=\lambda^2-1.
$$

固有値は $1,-1$ なので [符号数の定義](#def-top4d1-signature) から $\sigma(M)=1-1=0$。

$N$ では次数の組が $(0,0),(1,0),(0,3),(1,3)$ なので

$$
(b_0,b_1,b_2,b_3,b_4)_N=(1,1,0,1,1),
\qquad \chi(N)=0.
$$

2次群が零なので [中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form) の自由格子は零、行列は空行列である。正負の固有値の個数がともに0なので $\sigma(N)=0$。

両者の符号数は一致するが、Euler標数が $4$ と $0$ で異なる。Euler標数は同相で不変なので両者は同相でない。特に符号数が等しいことだけでは多様体を識別できない。
<!-- solution-end -->

## 6. 次の問い

交叉形式は整数格子上の対称な単模形式です。その実数上の正負の個数を知っても、整数基底の取り方まで決まるとは限りません。次講では整数基底での形式の違いを、自己交叉の偶奇や具体的な行列から調べます。
