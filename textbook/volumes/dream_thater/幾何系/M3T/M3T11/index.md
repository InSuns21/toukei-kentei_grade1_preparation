# M3T11 単連結・H2・pi2とS2掃引族への位相的準備

<!-- definition-example-audit: strict -->

第4講では [本質的球面](../M3T4/index.md#def-m3t4-essential-sphere) を、埋め込み球面の写像が基点を固定したまま定値写像に変形できないという条件で調べました。今度は逆に、どの2球面写像も零に変形できる状況を考えます。それでも、2球面を時間とともに動かすと、族全体としては零に変形できないことがあります。この違いが3次元多様体の掃引に重要です。

以下、係数を明記しないホモロジー・コホモロジーは整数係数の特異理論とし、$I=[0,1]$ とします。$H_k(X)$ は $k$ 次ホモロジー、$H^k(X)$ は $k$ 次コホモロジーを表します。連続写像 $f:X\to Y$ による [誘導準同型](../../ATOP/ATOP16/index.md#thm-atop16-induced-homology) は

$$
f_*:H_k(X)\to H_k(Y)
$$

と書きます。

## 1. 単連結性から2次ホモロジーへ

$M$ は単連結で向き付きの [閉3多様体](../M3T1/index.md#def-m3t1-closed-three-manifold) とします。本講では滑らかなものを扱い、基点 $b\in M$ を固定します。[単連結性](../../ATOP/ATOP4/index.md#def-atop4-simply-connected) は道連結かつ基本群が自明なことです。閉とはコンパクトで境界がないことでした。

基本群が零なら1次の穴がなくなると期待できます。しかし、2次の穴については基本群だけから直ちには判定できません。例えば $S^2$ は [球面の次元未満のホモトピー群](../../HTOP/HTOP3/index.md#thm-htop3-low-sphere) により単連結でも、0胞体と2胞体を一つずつ持つCW構造に [胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) を適用すると $H_2(S^2)\cong\mathbb Z$ です。閉向き付き3次元という条件を使うのが次の結果です。向きに対応する3次ホモロジー類を [基本類](../../ATOP/ATOP34/index.md#def-atop34-fundamental-class) といい、$[M]$ と書きます。

<a id="thm-m3t11-homology"></a>

<!-- formal-statement-start -->
> **定理（単連結閉3多様体の整数ホモロジー）**
> 単連結な閉向き付き滑らか3多様体 $M$ の整数係数ホモロジー群は次の通りである。
$$
H_k(M)\cong
\begin{cases}
\mathbb Z & k=0,3,\\
0 & k\ge 0,\ k\ne 0,3.
\end{cases}
$$
> 3次の生成元には向きに対応する基本類 $[M]$ を取れる。
<!-- formal-statement-end -->

### 証明の見取り図

[次数1の Hurewicz 定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one) でまず $H_1=0$ を得ます。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) で $H^1$ を調べ、[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) により $H^1$ を $H_2$ と対応させます。最後に3次以上の群を確定します。

<!-- proof-start -->
### 証明

$M$ は道連結なので [0次特異ホモロジーと道連結成分](../../ATOP/ATOP16/index.md#thm-atop16-h0-path-components) により $H_0(M)\cong\mathbb Z$ である。[次数1の Hurewicz 定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one) を $X=M$ に適用すると、基本群の可換化が1次ホモロジーとなる。

$$
H_1(M)\cong\pi_1(M,b)_{\mathrm{ab}}=0.
$$

[特異鎖群](../../ATOP/ATOP16/index.md#def-atop16-singular-chains) は特異単体を基底とする自由アーベル群である。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) において次数 $n=1$、係数群 $G=\mathbb Z$ とすると、短完全列は

$$
\begin{gathered}
0\longrightarrow \operatorname{Ext}^1_{\mathbb Z}(H_0(M),\mathbb Z)
\longrightarrow H^1(M)\\
\longrightarrow \operatorname{Hom}(H_1(M),\mathbb Z)
\longrightarrow 0.
\end{gathered}
$$

左端の Ext 群は $H_0(M)\cong\mathbb Z$ が自由なので零である。実際、自由分解の次数0に $P_0=\mathbb Z$、次数1以上に $P_i=0$ を取る。各次数に $\operatorname{Hom}(-,\mathbb Z)$ を適用したコチェイン複体の次数1の群は零である。従ってその一次コホモロジーも零となる。

$$
\operatorname{Ext}^1_{\mathbb Z}(\mathbb Z,\mathbb Z)=0.
$$

右端の Hom 群も $H_1(M)=0$ から零である。完全性より $H^1(M)=0$ となる。

$M$ は境界がなくコンパクトで整数係数の向きを持つ。[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) の次元 $n=3$、次数 $p=1$ の同型は

$$
H^1(M)\xrightarrow{\ \frown[M]\ }H_2(M)
$$

であるから $H_2(M)=0$ である。次数 $p=0$ では

$$
H^0(M)\xrightarrow{\ \frown[M]\ }H_3(M).
$$

道連結空間の0コサイクルは各点で同じ整数値を取る。負次数のコチェインは零なので $H^0(M)\cong\mathbb Z$ であり、値1の定数コサイクルが生成元である。cap積でこの生成元は $[M]$ に移る。従って $H_3(M)\cong\mathbb Z$ となる。

さらに [Moise の定理](../M3T1/index.md#thm-m3t1-moise) により $M$ は有限3次元単体複体の実現と同相である。各開単体を胞体とする有限CW構造で4次以上の胞体鎖群は零である。[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) から $k>3$ で $H_k(M)=0$ となる。
<!-- proof-end -->

例えば $S^3$ では0胞体と3胞体を1個ずつ持つCW模型があります。胞体鎖群は $C_0=C_3=\mathbb Z$、それ以外は零なので、全ての境界写像が零です。[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) から同じホモロジー群を得ます。$H_2=0$ はすべての2サイクルがホモロジーでは境界であることを意味しますが、球面写像を連続変形で縮めるという主張とは区別しなければなりません。

## 2. 第二・第三ホモトピー群の違い

[高次ホモトピー群](../../HTOP/HTOP1/index.md#def-htop1-absolute) は、基点付き球面写像の基点固定ホモトピー類を記録します。ここでは鎖ではなく写像を縮められるかどうかが問題です。

単連結という条件により、初めて零でない可能性のある次数ではホモトピー群をホモロジー群から計算できます。[絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz) を二回使う点が核心です。[Hurewicz準同型](../../HTOP/HTOP6/index.md#def-htop6-hurewicz-map) は基点付き球面写像の類 $[f]$ を、球面の基本類の像 $f_*[S^n]$ へ送ります。

<a id="thm-m3t11-low-homotopy"></a>

<!-- formal-statement-start -->
> **定理（単連結閉3多様体の第二・第三ホモトピー群）**
> 単連結な閉向き付き滑らか3多様体 $M$ と基点 $b\in M$ について
$$
\pi_2(M,b)=0,\qquad \pi_3(M,b)\cong\mathbb Z.
$$
> さらに、3次の Hurewicz 準同型は同型であり、ある基点付き写像 $f:S^3\to M$ が基本類 $[M]$ を表す。
<!-- formal-statement-end -->

### 証明の見取り図

[高次の連結性](../../HTOP/HTOP6/index.md#def-htop6-connectivity) の意味で単連結性は1連結性です。最初に次数2の [絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz) の同型を用いて $\pi_2=0$ を得ると、2連結性が成立するため、次数3の Hurewicz 同型も使えるようになります。

<!-- proof-start -->
### 証明

[Moise の定理](../M3T1/index.md#thm-m3t1-moise) の有限三角形分割から $M$ はCW複体として扱える。必要なら基点を頂点とするよう細分する。

[高次の連結性](../../HTOP/HTOP6/index.md#def-htop6-connectivity) の意味で、単連結な $M$ は1連結である。[絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz) を $n=2$ で適用すると

$$
h_2:\pi_2(M,b)\xrightarrow{\cong}H_2(M).
$$

[単連結閉3多様体の整数ホモロジー](#thm-m3t11-homology) により右辺は零なので左辺も零である。

これで $\pi_1(M,b)=\pi_2(M,b)=0$ がそろった。従って $M$ は2連結であり、同じ定理を今度は $n=3$ として適用できる。

$$
h_3:\pi_3(M,b)\xrightarrow{\cong}H_3(M)
=\mathbb Z[M].
$$

[Hurewicz準同型](../../HTOP/HTOP6/index.md#def-htop6-hurewicz-map) の定義では、球面の基本類を $[S^3]$ とすると

$$
h_3([f])=f_*[S^3].
$$

全射性から $h_3^{-1}([M])$ という類が存在する。その基点付き代表写像 $f$ は $f_*[S^3]=[M]$ を満たす。
<!-- proof-end -->

例えば $S^3$ の恒等写像は基本類を保つので第三ホモトピー群の生成元です。生成元の符号は球面と値域の向きの選び方で決まり、生成元が零でないという事実は向きの選択によらないことに注意します。一方、どの基点付き写像 $S^2\to S^3$ も定値写像とホモトピックです。

ここまでの議論は $M$ が球面と微分同相であることを使っていません。また得られた群の同型を、そのまま多様体同士の微分同相と取り違えてはいけません。

## 3. 2球面を時間に沿って動かす

時刻ごとに球面写像を一つずつ選ぶだけでは、時刻間の連続性は保証されません。連続な族全体を積空間からの一つの写像として扱います。最初と最後を定値写像とし、球面上の指定点 $u_0$ は全時刻で $b$ に固定します。族の変形には掃引時刻 $t$ と別に変形時刻 $s$ を用い、両端と基点軌跡を固定する [相対ホモトピー](../../ATOP/ATOP2/index.md#def-atop2-relative-homotopy) を考えます。

<a id="def-m3t11-sweepout"></a>

<!-- formal-statement-start -->
> **定義（基点付き2球面掃引族）**
> 基点付き空間 $(S^2,u_0)$ と $(M,b)$ を取る。連続写像 $F:S^2\times I\to M$ が
$$
F(u,0)=F(u,1)=b\quad(u\in S^2),
$$
$$
F(u_0,t)=b\quad(t\in I)
$$
> を満たすとき、基点付き2球面掃引族とする。二つの族 $F_0,F_1$ の変形は連続写像 $G:S^2\times I\times I\to M$ で、最後の変数を変形時刻 $s$ として次を満たすものとする。

$$
G(u,t,0)=F_0(u,t),\qquad G(u,t,1)=F_1(u,t),
$$

$$
G(u,0,s)=G(u,1,s)=G(u_0,t,s)=b
\quad(u\in S^2,\ t,s\in I).
$$
> 定値族へこの変形で移れる族を自明な族とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-m3t11-sweepout -->
**定義の確認**

$M=S^3\subset\mathbb R^4$、$u_0=(0,0,1)\in S^2$、$b=(1,0,0,0)$ とします。$u=(u_1,u_2,u_3)$ は単位2球面上の点です。値域の単位3球面は4座標の二乗和が1である点の集合なので、最初の2座標を余弦・正弦で作り、残りを零にします。両端と基点で角度が零になるように、角度を

$$
\theta(u,t)=t(1-t)(1-u_3)
$$

と置き、

$$
F(u,t)=(\cos\theta(u,t),\sin\theta(u,t),0,0)
$$

と定めます。三角関数の二乗和は1なので像は $S^3$ に入り、角度と三角関数が連続なので族は連続です。$t=0,1$ または $u=u_0$ では $\theta=0$ となり、像は $b$ です。従ってすべての境界条件を満たします。

さらに角度を $(1-s)\theta$ に替えた式は全変形時刻 $s$ で同じ条件を満たします。$s=0$ で元の族、$s=1$ で定値族となるため、この例は自明です。
<!-- definition-example-end -->

この族の定義は球面写像が埋め込みであることを求めません。特に両端では球面全体が一点へ潰れます。球面上の基点も固定したのは、後で族全体を基点付き球面写像に読み替えるためです。

## 4. 掃引族を3球面写像に変換する

積 $S^2\times I$ の両端と基点の軌跡を全部一つの点に潰します。この操作は [被約懸垂](../../HTOP/HTOP7/index.md#def-htop7-suspension) そのものです。2球面を正方形の境界を一点に潰して作れば、時間軸を加えると立方体になります。

~~~text
I² の境界を一点にする       → S²
I² × I の境界を一点にする   → S³
横方向：球面の座標
縦方向：掃引時刻 t
~~~

<a id="thm-m3t11-sweep-correspondence"></a>

<!-- formal-statement-start -->
> **定理（基点付き2球面掃引族と第三ホモトピー群）**
> 基点付き空間 $(M,b)$ に対し、基点付き2球面掃引族の変形類の集合は $\pi_3(M,b)$ と全単射で対応する。定値族の類は零元に対応する。
<!-- formal-statement-end -->

### 証明の見取り図

固定条件を満たす族は [被約懸垂](../../HTOP/HTOP7/index.md#def-htop7-suspension) を経由します。この商空間を立方体の全境界を潰した空間と同一視すれば、第三ホモトピー群の代表元が得られます。変形についても同じ操作を行えます。

<!-- proof-start -->
### 証明

正方形の商写像 $p:I^2\to S^2$ を、境界が $u_0$ になり、内部が $S^2\setminus\{u_0\}$ と同相になるように選ぶ。この構成は [高次ホモトピー群](../../HTOP/HTOP1/index.md#def-htop1-absolute) の立方体模型で行ったものである。

族 $F$ から連続写像 $K:I^3\to M$ を

$$
K(x,y,t)=F(p(x,y),t)
$$

と作る。$t=0,1$ なら $K=b$ である。また $(x,y)\in\partial I^2$ なら $p(x,y)=u_0$ なので $K=b$ である。この二条件が立方体の全境界を尽くす。従って $K$ は全境界を基点へ送る第三ホモトピー群の代表元である。

逆に、全境界で $b$ となる連続写像 $K:I^3\to M$ を取る。写像

$$
P:I^3\to S^2\times I,\qquad
P(x,y,t)=(p(x,y),t)
$$

はコンパクト空間から Hausdorff 空間への連続全射である。閉集合の像がコンパクト、従って [Hausdorff空間では閉集合](../../../基礎科目/TOP/TOP2/index.md#lem-top2-compact-subset-closed) となるため閉写像である。

値域の部分集合 $U\subseteq S^2\times I$ について $P^{-1}(U)$ が開なら、その補集合の像は閉である。全射性から

$$
P(I^3\setminus P^{-1}(U))=(S^2\times I)\setminus U
$$

なので、$U$ は開である。逆向きは $P$ の連続性から成り立つ。従って [商写像](../../../基礎科目/TOP/TOP1/index.md#def-top1-quotient-topology) である。

$P$ の各ファイバーは、$u\ne u_0$ では一点、$u=u_0$ では $\partial I^2\times\{t\}$ である。後者では $K=b$ で一定である。

従って $K=F\circ P$ を満たす写像 $F$ が一意に定まり、[商写像の普遍性](../../../基礎科目/TOP/TOP1/index.md#thm-top1-quotient-universal) から連続である。

$K$ の境界条件より $F$ も両端と基点軌跡で $b$ となる。

この二つの構成は互いに逆である。族の変形 $G$ からは

$$
L(x,y,t,s)=G(p(x,y),t,s)
$$

を作る。各 $s$ で立方体の全境界が $b$ へ送られ、変形の始点と終点は対応する代表写像となる。

逆に立方体の全境界を固定する変形 $L$ は $P\times\operatorname{id}_I$ の各ファイバーで一定である。この積写像もコンパクト空間から Hausdorff 空間への連続全射なので、先ほどの閉写像の議論により商写像である。[商写像の普遍性](../../../基礎科目/TOP/TOP1/index.md#thm-top1-quotient-universal) から $L=G\circ(P\times\operatorname{id}_I)$ を満たす連続な $G$ が一意に得られ、全射性により変形の始点・終点と固定条件が保たれる。

よって変形類の集合に全単射が誘導される。$K$ が定値写像である場合は $F$ も定値族であるため、零元との対応も成立する。
<!-- proof-end -->

幾何的には、この議論は $S^2$ の被約懸垂が $S^3$ と同相になることを示しています。

実際、$P$ による立方体境界の像は両端と基点軌跡の和集合であり、その外では $P$ は一対一です。従って境界を潰した商同士の連続全単射が得られます。逆向きにも、$P$ の各ファイバーで立方体境界を潰す商写像は一定です。従って [商写像の普遍性](../../../基礎科目/TOP/TOP1/index.md#thm-top1-quotient-universal) により逆写像も連続となり、二つの商は同相です。

### 具体例：標準3球面の掃引

$M=S^3$、$b=(0,0,0,1)$ とします。立方体の内部の点 $(x,y,t)$ に

$$
v=\bigl(\tan(\pi(x-1/2)),
\tan(\pi(y-1/2)),\tan(\pi(t-1/2))\bigr)
$$

を対応させ、逆立体射影を使って

$$
K(x,y,t)=\frac{(2v,\|v\|^2-1)}{1+\|v\|^2}
$$

と置きます。境界では $K=b$ とします。分子の二乗ノルムは

$$
4\|v\|^2+(\|v\|^2-1)^2=(1+\|v\|^2)^2
$$

なので像は確かに $S^3$ に入ります。境界のどの点に近づいても少なくとも一つの座標の正接の絶対値が発散し、$r=\|v\|\to\infty$ となります。最初の3座標のノルムと第4座標の1との差の絶対値はそれぞれ

$$
\frac{2r}{1+r^2}\to0,\qquad
\frac{2}{1+r^2}\to0
$$

なので、境界に近づくと像は $b$ に収束します。従って境界上も連続です。

内部では $v$ が $\mathbb R^3$ 全体を一対一に動き、逆立体射影は北極以外と一対一に対応します。境界を一点に潰した商はコンパクトであり、$S^3$ は Hausdorff です。[コンパクト空間からHausdorff空間への連続全単射](../../../基礎科目/TOP/TOP2/index.md#thm-top2-compact-hausdorff-bijection) により、誘導写像は同相です。

[基点付き2球面掃引族と第三ホモトピー群](#thm-m3t11-sweep-correspondence) の逆構成で、これを族に読み替えます。この同相写像を $f:S^3\to S^3$ と書くと、[誘導準同型](../../ATOP/ATOP16/index.md#thm-atop16-induced-homology) の関手性により $f_*$ は逆写像が誘導する準同型を逆に持ちます。従って $f_*[S^3]=\pm[S^3]$ です。[Hurewicz準同型](../../HTOP/HTOP6/index.md#def-htop6-hurewicz-map) で $h_3([f])=f_*[S^3]\ne0$ となるため $[f]\ne0$ です。従ってこの族は自明ではありません。

## 5. 個々の球面が縮むことと、族が縮むこと

[第二・第三ホモトピー群の計算](#thm-m3t11-low-homotopy) と [掃引族の変形類の対応](#thm-m3t11-sweep-correspondence) を合成します。

<a id="cor-m3t11-nontrivial-sweep"></a>

<!-- formal-statement-start -->
> **系（単連結閉3多様体の非自明な2球面掃引族）**
> 単連結な閉向き付き滑らか3多様体 $M$ と基点 $b\in M$ に対し、各時刻の球面写像が基点固定で零ホモトピーでありながら、族全体は定値族へ変形できない基点付き2球面掃引族が存在する。
<!-- formal-statement-end -->

### 証明の見取り図

個別の時刻では $\pi_2$ を見ますが、すべての時刻を同時に動かすと $\pi_3$ を見ます。二つの群の値が異なることが結論につながります。

<!-- proof-start -->
### 証明

[単連結閉3多様体の第二・第三ホモトピー群](#thm-m3t11-low-homotopy) より $\pi_3(M,b)\cong\mathbb Z$ である。基本類 $[M]$ に対応する非零元を選ぶ。[基点付き2球面掃引族と第三ホモトピー群](#thm-m3t11-sweep-correspondence) により、それを表す族 $F$ が得られる。

任意の $t\in I$ を固定し、球面上の点 $u$ だけを動かす写像を $F_t(u)=F(u,t)$ と書く。これは $F(-,t)$ とも書く。$F_t(u_0)=b$ を満たす連続写像である。[第二・第三ホモトピー群の計算](#thm-m3t11-low-homotopy) の $\pi_2(M,b)=0$ から $[F_t]=0$ となる。従って各 $t$ では基点固定ホモトピーが存在する。

もし族全体の定値族への変形 $G$ が存在すれば、上の対応で第三ホモトピー群の選んだ非零元が零元と等しくなる。これは矛盾である。
<!-- proof-end -->

各球面の縮め方を時刻ごとに別々に選ぶことはできます。しかしそれらを時刻について連続に選び、両端の定値条件も保つことはできません。この連続な選択に対する障害を第三ホモトピー群が記録しています。

この講義の結論は位相的な連続写像族の存在です。幾何解析で滑らかな族、面積・エネルギー、曲率などを扱うには別途正則化・変分の議論が必要です。族が非自明であることだけで有限時間消滅や球面への微分同相が得られるわけではありません。

## 6. 演習

### 演習 M3T11-A1：普遍係数定理の次数

- Level: A

$X$ を道連結空間とし、$H_1(X)=0$ とする。整数係数で $H^1(X)=0$ を示せ。

<!-- solution-start -->
**詳細解答**

道連結性より [0次特異ホモロジーと道連結成分](../../ATOP/ATOP16/index.md#thm-atop16-h0-path-components) により $H_0(X)\cong\mathbb Z$ である。[特異鎖群](../../ATOP/ATOP16/index.md#def-atop16-singular-chains) は各次数で自由なので [コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) を適用できる。次数1では

$$
0\to\operatorname{Ext}^1_{\mathbb Z}(\mathbb Z,\mathbb Z)
\to H^1(X)\to\operatorname{Hom}(0,\mathbb Z)\to0.
$$

$\mathbb Z$ は自由なので Ext は零である。零群からの準同型は零準同型しかないので Hom も零である。完全性より $H^1(X)$ の全元が零となる。
<!-- solution-end -->

### 演習 M3T11-A2：双対性の次数

- Level: A

$M$ を連結閉向き付き滑らか3多様体とする。$H^1(M)=0$ と仮定して $H_2(M)$ と $H_3(M)$ を求めよ。

<!-- solution-start -->
**詳細解答**

[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) の仮定である閉性と向き付けを満たす。次元3で次数1を選ぶと

$$
H_2(M)\cong H^1(M)=0
$$

となる。次数0を選ぶと

$$
H_3(M)\cong H^0(M)
$$

となる。

連結多様体は道連結なので定数整数値の0コサイクルが $H^0(M)\cong\mathbb Z$ を与える。従って $H_3(M)\cong\mathbb Z$ で、その生成元は $[M]$ である。
<!-- solution-end -->

### 演習 M3T11-A3：二度の Hurewicz 適用

- Level: A

$X$ を単連結CW複体とし、$H_2(X)=0$、$H_3(X)\cong\mathbb Z^2$ とする。$\pi_2(X)$ と $\pi_3(X)$ を求めよ。

<!-- solution-start -->
**詳細解答**

単連結なので1連結である。[絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz) を次数2で適用すると $\pi_2(X)\cong H_2(X)=0$ となる。これと $\pi_1(X)=0$ を合わせると2連結である。今度は次数3で同定理を適用でき、

$$
\pi_3(X)\cong H_3(X)\cong\mathbb Z^2
$$

となる。次数3の適用条件を確認するために次数2の計算が必要だった。
<!-- solution-end -->

### 演習 M3T11-A4：掃引族の境界条件

- Level: A

$S^2\subset\mathbb R^3$ の基点を $u_0=(0,0,1)$、値域を $S^3\subset\mathbb R^4$、その基点を $b=(1,0,0,0)$ とする。

$$
F(u,t)=(\cos(t(1-t)u_1),\sin(t(1-t)u_1),0,0)
$$

が基点付き2球面掃引族であり、自明な族であることを示せ。

<!-- solution-start -->
**詳細解答**

$\theta=t(1-t)u_1$ と置く。二乗和が $\cos^2\theta+\sin^2\theta=1$ なので像は $S^3$ に入る。連続関数の合成なので族は連続である。

両端時刻では $\theta=0$、基点では $u_1=0$ なので $F=b$ となる。[基点付き2球面掃引族](#def-m3t11-sweepout) の条件をすべて満たす。

$$
G(u,t,s)=(\cos((1-s)\theta),\sin((1-s)\theta),0,0)
$$

と定める。$s=0$ では $F$、$s=1$ では $b$ である。両端と基点軌跡で $\theta=0$ のため全 $s$ で条件を保つ。従って自明な族である。
<!-- solution-end -->

### 演習 M3T11-B1：閉性を外した場合

- Level: B

$X=S^2\times\mathbb R$ とし、任意の $u_0\in S^2$ を選び、基点を $(u_0,0)$ とする。$X$ が単連結な向き付き3多様体であることを確認し、$H_2(X)$ と $\pi_2(X)$ を求めよ。第1節の定理が適用できない理由を述べよ。

<!-- solution-start -->
**詳細解答**

球面と直線はそれぞれ滑らかな向き付き多様体であり、積座標の次元は $2+1=3$ である。球面の向きと直線の正の向きから積の向きを得る。

$$
R((u,r),s)=(u,(1-s)r)
$$

は $s=0$ で恒等、$s=1$ で $S^2\times\{0\}$ に入り、その部分空間を全時刻で固定する。

従って [変形レトラクトによるホモトピー同値](../../ATOP/ATOP3/index.md#thm-atop3-deformation-equivalence) により $X$ は $S^2$ とホモトピー同値である。

[球面の次元未満のホモトピー群](../../HTOP/HTOP3/index.md#thm-htop3-low-sphere) より $S^2$ は単連結である。

0胞体と2胞体のCW構造から [胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) で

$$
H_2(S^2)=\mathbb Z
$$

となる。

[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) と [特異ホモロジーのホモトピー不変性](../../ATOP/ATOP17/index.md#thm-atop17-homotopy-invariance) より、$X$ は単連結であり、

$$
H_2(X)\cong\mathbb Z
$$

となる。

$S^2$ は単連結CW複体なので [絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz) を次数2で適用できる。上の強変形レトラクトの包含・レトラクションを基点付き球面写像と合成すると、互いに逆のホモトピー類の対応を得る。従って

$$
\pi_2(X)\cong\pi_2(S^2)\cong H_2(S^2)\cong\mathbb Z.
$$

$X$ は非コンパクトで閉多様体ではない。[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) は一般の非コンパクト多様体ではコンパクト支持コホモロジーを用いるため、通常の $H^1(X)=0$ から $H_2(X)=0$ と推論できない。
<!-- solution-end -->

### 演習 M3T11-B2：立方体から掃引族へ

- Level: B

$(M,b)$ を基点付き空間とする。$p:I^2\to S^2$ は境界を $u_0$ へ潰し、内部を $S^2\setminus\{u_0\}$ へ同相に写す商写像とする。連続写像 $K:I^3\to M$ は全境界を $b$ に送る。$K$ から掃引族 $F$ を一意に構成せよ。連続性の根拠を示せ。

<!-- solution-start -->
**詳細解答**

$P(x,y,t)=(p(x,y),t)$ と置く。$P$ は連続全射で、定義域 $I^3$ はコンパクト、値域 $S^2\times I$ は Hausdorff なので閉写像である（[コンパクト集合の閉性](../../../基礎科目/TOP/TOP2/index.md#lem-top2-compact-subset-closed)）。連続な閉全射は、第4節の [掃引族と第三ホモトピー群の対応](#thm-m3t11-sweep-correspondence) の証明と同じ理由で商写像である。

$u\ne u_0$ に対して $(x,y)=p^{-1}(u)$ は一意に選べるので $F(u,t)=K(x,y,t)$ とする。$u=u_0$ では $(x,y)$ は正方形境界を動くが、$K$ はその全点で $b$ なので $F(u_0,t)=b$ と一意に決まる。これにより $F\circ P=K$ である。

任意の $M$ の開集合 $U$ について

$$
P^{-1}(F^{-1}(U))=K^{-1}(U)
$$

は開である。[商写像の定義](../../../基礎科目/TOP/TOP1/index.md#def-top1-quotient-topology) により $F^{-1}(U)$ も開であり、$F$ は連続である。$t=0,1$ では立方体境界上の値だから $F(u,t)=b$ となる。基点条件と合わせて掃引族を得た。$P$ の全射性より同じ $K$ を与える $F$ は他にない。
<!-- solution-end -->

### 演習 M3T11-B3：第三ホモトピー群の生成元の倍数

- Level: B

$M$ は単連結閉向き付き滑らか3多様体、$f:S^3\to M$ は基点付きで $f_*[S^3]=[M]$ を満たすとする。$g:S^3\to S^3$ は基点付きで $g_*[S^3]=k[S^3]$ を満たすとする。ただし $k$ は整数である。$f\circ g$ が基点固定で零ホモトピーである条件を求めよ。

<!-- solution-start -->
**詳細解答**

[Hurewicz準同型](../../HTOP/HTOP6/index.md#def-htop6-hurewicz-map) は球面の基本類の像を取る。[単連結閉3多様体の第二・第三ホモトピー群](#thm-m3t11-low-homotopy) により $h_3$ は同型である。

[特異ホモロジーの誘導準同型](../../ATOP/ATOP16/index.md#thm-atop16-induced-homology) の関手性と加法性から

$$
\begin{aligned}
h_3([f\circ g])
&=(f\circ g)_*[S^3]\\
&=f_*(g_*[S^3])\\
&=f_*(k[S^3])\\
&=k[M].
\end{aligned}
$$

$H_3(M)=\mathbb Z[M]$ なので右辺が零であることは $k=0$ と同値である。$h_3$ は単射だから、$[f\circ g]=0$ も $k=0$ と同値である。
<!-- solution-end -->

### 演習 M3T11-C1：族を一斉に縮めることの障害

- Level: C

$M$ を単連結閉向き付き滑らか3多様体とし、基点 $b\in M$ を固定する。基点付き2球面掃引族 $F$ を取り、対応する3球面写像を $f$ とする。立方体の全境界を潰した3球面の向きを固定し、$f_*[S^3]=m[M]$ と書く。ここで $m$ は整数である。次の二点を示せ。

1. 任意の時刻 $t$ で $F(-,t)$ は基点固定で零ホモトピーである。
2. 両端時刻と基点軌跡を固定した族の変形で $F$ を定値族へ縮められる必要十分条件は $m=0$ である。

<!-- solution-start -->
**詳細解答**

まず単連結性から [次数1の Hurewicz 定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one) によって $H_1(M)=0$ である。[0次特異ホモロジーと道連結成分](../../ATOP/ATOP16/index.md#thm-atop16-h0-path-components) により $H_0(M)\cong\mathbb Z$ となる。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) の次数1の列では、自由群に対する Ext と零群からの Hom がともに零なので、

$$
0\to0\to H^1(M)\to0\to0
$$

なので $H^1(M)=0$ となる。[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) を次元3、次数1と0で使い、

$$
H_2(M)=0,\qquad H_3(M)=\mathbb Z[M]
$$

を得る。

[Moise の定理](../M3T1/index.md#thm-m3t1-moise) により有限CW構造を取れる。単連結なので [絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz) の次数2から $\pi_2(M,b)\cong H_2(M)=0$、従って次数3でも同型を適用できる。

**（1）** 各 $t$ で $F(-,t)$ は基点を $b$ へ送るので $\pi_2(M,b)$ の元を定める。群が零なのでその元は定値写像の類と一致する。

**（2）** [基点付き2球面掃引族と第三ホモトピー群](#thm-m3t11-sweep-correspondence) より、族の変形で定値族へ移れることと $[f]=0$ は同値である。3次の Hurewicz 同型によって

$$
[f]=0\iff h_3([f])=0
\iff m[M]=0\iff m=0.
$$
最後の同値は $[M]$ が無限巡回群の生成元であることによる。

特に $m=1$ の類は Hurewicz 同型の全射性から存在する。従って各時刻の零ホモトピーを両端・基点固定条件付きで連続な一つの族の変形へまとめられない場合が存在する。
<!-- solution-end -->

## 7. まとめと文献

単連結な閉向き付き3多様体では、基本群、普遍係数定理、双対性を順に用いて2次ホモロジーの消滅を示せます。その後、Hurewicz定理を二度適用することで、第二ホモトピー群は零、第三ホモトピー群は無限巡回群となります。基点付き2球面掃引族は後者で分類されるので、個別の球面の縮約可能性と族の非自明性は矛盾しません。

次講では球面切断の逆操作と単連結性を組み合わせ、手術後の成分から初期多様体を復元するための位相的論理を調べます。

- Hatcher, *Algebraic Topology*, §3.1（普遍係数定理）, §3.3（Poincaré双対性）, §4.2（Hurewicz定理）: [公開教科書](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html)。
- 高次ホモトピーの定理の証明は [HTOP6](../../HTOP/HTOP6/index.md)、懸垂の一般論は [HTOP7](../../HTOP/HTOP7/index.md) で復習できる。
