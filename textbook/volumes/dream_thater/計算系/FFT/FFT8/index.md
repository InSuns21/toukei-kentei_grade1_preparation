# FFT8 行列の四脚テンソルと矩形価格

[平面価格と共有ラベルの複製](../FFT7/index.md#thm-fft7-spectral-plane)によって、同じテンソルでも脚を置く位置によって異なる価格を測れるようになりました。行列の階数だけでは、非零成分がどれほど密に分布しているかは分かりません。例えば全成分が1の二次行列と一成分だけが1の二次行列は共に階数1ですが、非零成分数は4と1です。

そこで行ラベルと列ラベルを二回ずつ持つ一つのテンソルを作り、置き方を変えて階数と非零成分数を読み分けます。以下、$k$ は係数体の代数閉包、対数の底は2です。非零行列だけを扱います。零テンソルには実数価格を割り当てていないためです。

## 1. 一つの成分を四脚で記録する

正整数 $N$ に対し $V=k^N$ とし、標準基底を $e_1,\ldots,e_N$ とします。$V^*$ は $V$ から $k$ への線形写像（線形汎関数）の空間で、$e_i^*$ は第 $i$ 座標を取り出す双対基底です。

ここで $i,j$ は $1,\ldots,N$ を動き、$\mathbf1_{i=j}$ は一致なら体の元 $1$、不一致なら $0$ です。

$$
e_i^*(e_j)=\mathbf1_{i=j}.
$$

[多因子テンソル積の存在・基底・一意性](../../TSP/TSP1/index.md#thm-tsp1-multifactor-basis)により、$V\otimes V$ の基底は $e_i\otimes e_j$ の $N^2$ 個です。入力二脚を双対空間、出力二脚を元の空間とし、基底入力に対して双対基底の値を掛けることで、四脚テンソルを $V\otimes V$ 上の線形写像としても読めます。レジスタとはここでは一つの $N$ 次元空間のことです。

行列 $M=(M_{xy})$ は $k$ 上の $N\times N$ 行列とし、$x$ は行番号、$y$ は列番号です（ともに $1,\ldots,N$）。以下、$\sum_x,\sum_y$ もこの範囲の和を表します。

$A,B$ はそれぞれ入力側の行・列ラベルの脚、$A',B'$ は対応する出力側の脚です。プライムは出力側を区別する印で、微分ではありません。入力と出力の行ラベル・列ラベルがともに一致するときだけ行列の成分を記録します。

<a id="def-fft8-four-leg-matrix"></a>

<!-- formal-statement-start -->
> **定義（行列の四脚テンソル）**
>
> 代数閉体 $k$ と整数 $N\ge1$ を取る。$V=k^N$ の標準基底を $e_x$、その双対基底を $e_x^*$ とする。非零 $N$ 次正方行列 $M\in k^{N\times N}$ に対し、脚の順を $A,B,A',B'$ として四脚テンソルを次で定める。

$$
C_M=\sum_{x=1}^N\sum_{y=1}^N
 M_{xy}\,e_x^*\otimes e_y^*\otimes e_x\otimes e_y.
$$

> 線形作用素としては次の式で表される。

$$
C_M(e_i\otimes e_j)=M_{ij}e_i\otimes e_j.
$$

<!-- formal-statement-end -->

後者の式は、各項の最初の二脚を $e_i,e_j$ に作用させて得ます。

$$
\begin{aligned}
C_M(e_i\otimes e_j)
&=\sum_{x,y}M_{xy}e_x^*(e_i)e_y^*(e_j)e_x\otimes e_y\\
&=\sum_{x,y}M_{xy}\mathbf1_{x=i}\mathbf1_{y=j}e_x\otimes e_y\\
&=M_{ij}e_i\otimes e_j.
\end{aligned}
$$

従って $V\otimes V$ の基底を添字組の辞書順に並べると、作用素 $C_M$ の行列は対角行列になります。行列 $M$ 自身の通常の行列積とは異なり、$C_M$ は $N^2$ 次元空間に作用します。

<!-- definition-example-start: def-fft8-four-leg-matrix -->
**定義の確認**

例えば

$$
M=\begin{pmatrix}1&2\\0&1\end{pmatrix}
$$

を標数0の代数閉体 $k$ 上で考えます。$N=2$ で、$M$ は非零の正方行列です。四脚テンソルの非零項は

$$
\begin{aligned}
C_M={}&e_1^*\otimes e_1^*\otimes e_1\otimes e_1\\
&+2e_1^*\otimes e_2^*\otimes e_1\otimes e_2\\
&+e_2^*\otimes e_2^*\otimes e_2\otimes e_2.
\end{aligned}
$$

四つの基底入力に対する像は次のとおりです。

$$
\begin{aligned}
C_M(e_1\otimes e_1)&=e_1\otimes e_1,\\
C_M(e_1\otimes e_2)&=2e_1\otimes e_2,\\
C_M(e_2\otimes e_1)&=0,\\
C_M(e_2\otimes e_2)&=e_2\otimes e_2.
\end{aligned}
$$

階数は像の次元です。標数0では $2\ne0$ なので、非零の三つの像は異なる基底方向を張り、作用素 $C_M$ の階数は3です。一方、$M$ が $V$ に作用したときの列は $(1,0)^{\mathsf T},(2,1)^{\mathsf T}$ であり、二列の線形結合が零なら第二座標から第二列の係数が0、第一座標から第一列の係数も0となるため階数2です（$\mathsf T$ は転置）。この違いを配置で読み分けます。
<!-- definition-example-end -->

## 2. 矩形の配置と二つの端点

高さ $L$、幅 $W$ はともに非負実数とします。左辺の上下には行ラベル、右辺の上下には列ラベルを置きます。

| 位置 | 左（行ラベル） | 右（列ラベル） |
| --- | --- | --- |
| 上 | $A=(-W/2,L/2)$ | $B=(W/2,L/2)$ |
| 下 | $A'=(-W/2,-L/2)$ | $B'=(W/2,-L/2)$ |

この配置を [FFT7の平面価格](../FFT7/index.md#thm-fft7-spectral-plane) に入力します。$L=0$ や $W=0$ なら、重なった脚を同じ地点でまとめます。

<a id="def-fft8-rectangle-price"></a>

<!-- formal-statement-start -->
> **定義（矩形価格）**
>
> 代数閉体 $k$ 上の非零 $N$ 次正方行列 $M$ と非負実数 $L,W$ を取る。[平面価格](../FFT7/index.md#thm-fft7-spectral-plane) $H$ と [行列の四脚テンソル](#def-fft8-four-leg-matrix) $C_M$ を用い、四脚の配置を

$$
\begin{aligned}
A&=(-W/2,L/2),& B&=(W/2,L/2),\\
A'&=(-W/2,-L/2),& B'&=(W/2,-L/2)
\end{aligned}
$$

> として、次の価格を定める。

$$
P_M(L,W)=H(C_M;A,B,A',B')
$$

<!-- formal-statement-end -->

<!-- definition-example-start: def-fft8-rectangle-price -->
**定義の確認**

$N=2$、$M=\operatorname{diag}(1,0)$（対角成分が順に $1,0$、他は零）、高さ $L=2$、幅 $W=4$ とします。行列は非零であり、二辺の長さは非負です。四隅の座標は

$$
A=(-2,1),\ B=(2,1),\ A'=(-2,-1),\ B'=(2,-1)
$$

です。定義により $C_M=e_1^*\otimes e_1^*\otimes e_1\otimes e_1$ ですから、各地点で一次元空間の基底を対応する固定基底ベクトルに送れば、このテンソルを供給できます。逆に各地点で対応する基底ベクトルの座標を取り出す線形汎関数を使えば元の一次元のテンソルを取り出せます。これらは各地点の脚にだけ作用する [局所制限](../../TSP/TSP4/index.md#def-tsp4-restriction) です。

[平面価格と共有ラベルの複製](../FFT7/index.md#thm-fft7-spectral-plane)の局所制限の単調性を両向きに使うと価格は同じです。一次元の [共通ラベルテンソル](../../MMX/MMX8/index.md#def-mmx8-shared-label) の価格は半周長 $(2+4)$ に $\log 1=0$ を掛けたものなので、

$$
P_M(2,4)=0.
$$

矩形が大きくても、各地点で固定されたラベルだけなら供給価格は0になります。
<!-- definition-example-end -->

行列の支持集合は $\operatorname{supp}M=\{(x,y):M_{xy}\ne0\}$ です。第1節の標数0の上三角行列の例では $(1,1),(1,2),(2,2)$ の3組です。

階数を $r$、非零成分数を $s$ と書くと $1\le r\le N$、$r\le s\le N^2$ です。

下限 $r\le s$ は、各非零成分を $M_{xy}e_x e_y^{\mathsf T}$ として足し合わせると $M$ になることから従います。各項の像は $e_x$ が張る一次元空間に含まれるので、和の像の次元は高々 $s$ です。

<a id="thm-fft8-rectangle-endpoints"></a>

<!-- formal-statement-start -->
> **定理（矩形価格の端点公式）**
>
> 代数閉体 $k$ 上の任意の非零 $N$ 次正方行列 $M$ と非負実数 $L,W$ に対し、

$$
\begin{aligned}
P_M(0,W)&=W\log\operatorname{rank}M,\\
P_M(L,0)&=L\log|\operatorname{supp}M|.
\end{aligned}
$$

<!-- formal-statement-end -->

### 証明の見取り図

高さを消すと行ラベル二脚が左、列ラベル二脚が右に集まります。幅を消すと入力二脚が上、出力二脚が下に集まります。どちらも二地点のテンソルなので、[平面価格と共有ラベルの複製](../FFT7/index.md#thm-fft7-spectral-plane)を使えるように係数行列の階数を求めます。

<!-- proof-start -->
### 証明

$L=0,W>0$ のとき、左の空間は $V^*\otimes V$、右も同じ型の空間です。左基底のうち $u_x=e_x^*\otimes e_x$、右基底のうち $v_y=e_y^*\otimes e_y$ を選びます。各集合は異なる基底の部分集合なので一次独立です。[テンソルの平坦化](../../TSP/TSP3/index.md#def-tsp3-flattening) と同じく、脚を地点ごとに並べ替えて左の基底を行、右の基底を列に対応させると

$$
C_M=\sum_{x,y} M_{xy}u_x\otimes v_y.
$$

$u_x,v_y$ をそれぞれ全基底の先頭に並べれば、二地点の係数行列は $M$ を左上ブロックに持ち、それ以外が零の $N^2\times N^2$ 行列です。よって階数は $r$ です。

FFT7で確認した [二地点の係数行列と価格の対応](../FFT7/index.md#thm-fft7-spectral-plane) を使います。係数行列を $F$ と書くと、可逆な行・列操作に対応する行列 $R,Q$ があり、

$$
RFQ^{\mathsf T}=\operatorname{diag}(I_r,0)
$$

となります。$I_r$ は $r$ 次単位行列です。左右の基底にそれぞれ $R,Q$ を作用させると係数行列はこの積に変わります。

最初の $r$ 座標を取り出す射影で零ブロックを除き、逆には零座標を補って $R^{-1},Q^{-1}$ を適用すれば元に戻せます。

従ってこのテンソルと次元 $r$ のwireは互いに局所制限できます。[平面価格と共有ラベルの複製](../FFT7/index.md#thm-fft7-spectral-plane)を適用します。局所制限の単調性と次元 $r$ のwireの価格を合わせると、距離 $W$ の価格は $W\log r$ です。

$W=0,L>0$ のとき、上は $V^*\otimes V^*$、下は $V\otimes V$ です。[テンソルの平坦化](../../TSP/TSP3/index.md#def-tsp3-flattening) に従い、両地点で基底を辞書順 $(1,1),(1,2),\ldots,(N,N)$ に並べます。上と下の基底ラベルが同じときだけ係数を持つので、二地点の係数行列は

$$
\operatorname{diag}(M_{11},M_{12},\ldots,M_{NN})
$$

です。非零対角成分を持つ列は互いに異なる座標軸上にあり一次独立であり、残りの列は零です。従って階数は $s$。非零対角成分の座標を選んでその係数の逆数を一方の地点で掛ければ次元 $s$ のwireになり、逆には元の係数を掛けて零座標を補えます。両向きの局所制限と [wireの価格](../FFT7/index.md#thm-fft7-spectral-plane) から価格は $L\log s$ です。

最後に $L=W=0$ なら四脚が一地点にあり、価格は0です。$r,s\ge1$ なので両式の右辺も0になります。
<!-- proof-end -->

第1節の上三角行列の具体例（標数0）では $r=2,s=3$ なので、高さゼロで幅3の価格は3、幅ゼロで高さ4の価格は $4\log3$ です。標数2に移れば成分2が0に変わり、後者は4になります。行列の係数をどの体で読むかが重要です。

## 3. 矩形全体を供給する

端点だけでは途中の価格を決められません。しかし同じ行ラベルを左上下と中心で、同じ列ラベルを右上下と中心で共有すれば、中心で任意の成分 $M_{xy}$ を掛けられます。中心で必要なのは、二つのラベルを受け取る一つの線形汎関数です。

<a id="thm-fft8-rectangle-upper"></a>

<!-- formal-statement-start -->
> **定理（矩形価格の一般上界）**
>
> 代数閉体 $k$ 上の非零 $N$ 次正方行列 $M$ と非負実数 $L,W$ に対し、$D=\sqrt{L^2+W^2}$ と置くと

$$
P_M(L,W)\le (L+D)\log N.
$$

<!-- formal-statement-end -->

### 証明の見取り図

行ラベル $x$ を共有する三脚と列ラベル $y$ を共有する三脚を別々に用意し、中心で両方のラベルを読む写像を適用します。[平面価格の共有ラベル公式](../FFT7/index.md#thm-fft7-spectral-plane)では各三角形の半周長がその費用を決めます。

<!-- proof-start -->
### 証明

中心を $O=(0,0)$ とします。行側の三脚を $A,A',O$ に、列側の三脚を $B,B',O$ に置きます。中心の行側、列側の $N$ 次元空間の基底をそれぞれ $f_x,g_y$ とします。供給するテンソルは二つの独立な共有ラベルテンソルの地点ごとの積です。

$$
\begin{aligned}
U&=\sum_x e_x^*\otimes e_x\otimes f_x,\\
V_0&=\sum_y e_y^*\otimes e_y\otimes g_y.
\end{aligned}
$$

行側の辺長は

$$
|A-A'|=L,\quad |A-O|=|A'-O|=D/2.
$$

従ってその半周長は $(L+D)/2$ です。列側でも三距離は $L,D/2,D/2$ なので同じ値です。

$L=0$ なら三角形は長さ $W/2$ の線分、$W=0$ なら長さ $L$ の線分です。半周長はどちらも同じ式で計算でき、$L=W=0$ なら0です。

脚が同じ地点に重なる場合、例えば $A=A'$ では $e_x^*\otimes e_x$ がその地点で共有ラベル $x$ を表します。この $N$ 個のベクトルは基底の部分集合ですから、$N$ 次元ラベルをそれらに送る写像と、対応する座標を取り出す逆向きの写像が作れます。中心も重なる場合は同じように全因子をまとめます。従って退化時も地点ごとの共通ラベル公式を適用できます。

[共有ラベルの価格](../FFT7/index.md#thm-fft7-spectral-plane)から、各供給価格は $(L+D)\log N/2$ です。[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)を底2で用います。両テンソルで使用する地点が異なる場合には、[平面価格の整合性](../FFT7/index.md#thm-fft7-spectral-plane) により未使用地点に一次元脚を補って同じ地点集合にそろえます。地点ごとの積で価格は加算されるので、全供給価格は $(L+D)\log N$ となります。

中心の二つの供給脚をまとめた空間は次元 $N^2$ で、基底は $f_x\otimes g_y$ です。この基底上で

$$
\lambda(f_x\otimes g_y)=M_{xy}
$$

と定めて線形に延長します。すなわち中心の入力が $\sum_{x,y}a_{xy} f_x\otimes g_y$ なら、出力は $\sum_{x,y}a_{xy}M_{xy}$ です。積の各項に $\lambda$ を適用し、残る脚を $A,B,A',B'$ の順に並べれば

$$
\sum_{x,y}M_{xy}
 e_x^*\otimes e_y^*\otimes e_x\otimes e_y=C_M.
$$

中心と隅が重なる場合も、他の脚への恒等写像と $\lambda$ を同じ地点で組み合わせれば局所線形写像です。[平面価格の局所制限単調性](../FFT7/index.md#thm-fft7-spectral-plane)により供給価格を超えません。$M\ne0$ なので出力価格も定義されます。
<!-- proof-end -->

例えば $N=2,L=3,W=4$ なら対角線は5です。左右の共有ラベルの価格はそれぞれ4、合計8です。$M$ の成分の大きさは供給費用に現れません。必要な成分が零なら中心の線形汎関数がその項を消します。

## 4. 置換行列では価格を正確に計算できる

置換行列とは各行・各列にちょうど一つの1を持ち、残りが零である行列です。行ごとに非零の列番号を $\pi(x)$ とすると $\pi$ は全単射です。四脚テンソルには $x$ と $\pi(x)$ の組だけが残るため、二つの独立ラベルを供給する必要がありません。

<a id="prop-fft8-permutation-price"></a>

<!-- formal-statement-start -->
> **命題（置換行列の矩形価格）**
>
> 代数閉体 $k$ 上の $N$ 次置換行列 $M$ と非負実数 $L,W$ に対し

$$
P_M(L,W)=(L+W)\log N.
$$

<!-- formal-statement-end -->

### 証明の見取り図

列の二脚を同じ置換で番号付けし直し、四隅で単一ラベルを共有するテンソルに移します。[共有ラベルの半周長公式](../FFT7/index.md#thm-fft7-spectral-plane)を適用します。

<!-- proof-start -->
### 証明

行列成分の定義により

$$
C_M=\sum_x e_x^*\otimes e_{\pi(x)}^*
             \otimes e_x\otimes e_{\pi(x)}.
$$

列の双対基底と元の基底に、それぞれ $e_{\pi(x)}^*\mapsto e_x^*$、$e_{\pi(x)}\mapsto e_x$ という線形写像を適用します。全単射なので両写像は可逆で、逆も同じ地点ごとの写像です。重なった脚にはそれらの写像のテンソル積を作用させます。[局所制限の単調性](../FFT7/index.md#thm-fft7-spectral-plane)を両向きに適用できるので価格は不変です。変換後のテンソルは四脚の共通ラベルテンソルです。

矩形の周長は $2L+2W$ で、半周長は $L+W$ です。退化した矩形では半周長が残る線分の長さになるため同じ式です。重なった脚は第3節と同じく、共有ラベルを表す基底の部分集合に送る写像とその逆向きの座標写像で扱えます。[共有ラベルの価格](../FFT7/index.md#thm-fft7-spectral-plane)に代入して結論を得ます。
<!-- proof-end -->

同じ $N,L,W$ で一般上界と置換行列の価格の差を比較すると

$$
(L+D)\log N-(L+W)\log N=(D-W)\log N.
$$

$D+W>0$ のとき $D^2-W^2=L^2$ を使って

$$
(D-W)\log N=\frac{L^2}{D+W}\log N.
$$

特に幅1では、高さが小さいほど差は二次的に小さくなります。これが実際に文字表と置換行列の価格差になることは、次の二講で証明します。ここでは一般上界を得ただけであり、上界がすべての行列で等号になるわけではありません。

## 5. 端点と途中の価格を比較する

同じ四脚テンソルの配置は、縦成分だけの配置と横成分だけの配置の和です。 [平面価格の共同凸性・正斉次性](../FFT7/index.md#thm-fft7-spectral-plane)により、配置の和の価格は各配置の価格の和以下です。[矩形価格の端点公式](#thm-fft8-rectangle-endpoints)を代入すると

$$
P_M(L,W)\le L\log s+W\log r.
$$

実際、四脚を縦だけに置く配置を $\mathbf p_v$、横だけに置く配置を $\mathbf p_h$ と書くと、元の配置は $\mathbf p_v+\mathbf p_h$ です。凸性を重み $1/2,1/2$ で用いた後、正斉次性を倍率2で用いると、

$$
\begin{aligned}
H(C_M;\mathbf p_v+\mathbf p_h)
&=2H(C_M;(\mathbf p_v+\mathbf p_h)/2)\\
&\le H(C_M;\mathbf p_v)+H(C_M;\mathbf p_h)\\
&=L\log s+W\log r.
\end{aligned}
$$

これは通常のテンソルの和を評価した式ではありません。

また各脚の次元は $N$ です。高さを消すには四脚をそれぞれ $L/2$ だけ動かせばよいので、[wire距離と脚の輸送](../../MMX/MMX8/index.md#thm-mmx8-wire-distance)の底2での評価を、元と退化後の地点の和集合上で適用します。価格差は四脚分の $4(L/2)\log N$ 以下なので、

$$
|P_M(L,W)-W\log r|\le2L\log N.
$$

幅を消す場合も各脚を $W/2$ だけ動かすので、同じ輸送評価により

$$
|P_M(L,W)-L\log s|\le2W\log N.
$$

これらは有限の変形での価格差を制御しますが、上界を達成するための下界とは異なります。

## 6. 演習

以下の係数体 $k$ は本文と同じく代数閉体とし、特に指定しない限り標数は任意とします。

### Level A

<a id="ex-fft8-a01"></a>

#### FFT8-A01 四脚テンソルの作用
- Level: A
- ID: FFT8-A01

標数0で $M=\begin{pmatrix}3&0\\2&-1\end{pmatrix}$ とする。$C_M$ の非零項を列挙し、$e_2\otimes e_1$ への作用を求めよ。

<!-- solution-start -->
##### 詳細解答

[行列の四脚テンソル](#def-fft8-four-leg-matrix)の定義では $(x,y)=(1,1),(2,1),(2,2)$ の項が残る。

$$
\begin{aligned}
C_M={}&3e_1^*\otimes e_1^*\otimes e_1\otimes e_1\\
&+2e_2^*\otimes e_1^*\otimes e_2\otimes e_1\\
&-e_2^*\otimes e_2^*\otimes e_2\otimes e_2.
\end{aligned}
$$

入力 $(2,1)$ では第一項は $e_1^*(e_2)=0$、第三項は $e_2^*(e_1)=0$ で消える。第二項だけが残り $2e_2\otimes e_1$ を得る。
<!-- solution-end -->

<a id="ex-fft8-a02"></a>

#### FFT8-A02 端点の二つの階数
- Level: A
- ID: FFT8-A02

$M=\begin{pmatrix}1&1\\1&1\end{pmatrix}$ とする。$P_M(0,5)$ と $P_M(3,0)$ を求めよ。

<!-- solution-start -->
##### 詳細解答

二列は等しく非零なので階数1。幅を消したときは上・下の添字組を辞書順に並べる。四つの非零成分が全て1なので対角係数行列は $I_4$ で階数4である。[矩形価格の端点公式](#thm-fft8-rectangle-endpoints)から $P_M(0,5)=5\log1=0$、$P_M(3,0)=3\log4=6$。どの標数でも1は非零なので同じ計算が成り立つ。
<!-- solution-end -->

<a id="ex-fft8-a03"></a>

#### FFT8-A03 中心からの供給
- Level: A
- ID: FFT8-A03

非零 $4$ 次正方行列 $M$ に対し $N=4,L=6,W=8$ のとき、左右それぞれの三角形の半周長と一般上界を求めよ。

<!-- solution-start -->
##### 詳細解答

$D=\sqrt{36+64}=10$。左右の三角形はいずれも辺長6,5,5で半周長8である。[矩形価格の一般上界](#thm-fft8-rectangle-upper)の供給では各価格が $8\log4=16$、合計32である。
<!-- solution-end -->

<a id="ex-fft8-a04"></a>

#### FFT8-A04 置換行列と上界
- Level: A
- ID: FFT8-A04

$M=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ とし $L=5,W=12$ とする。価格と一般上界を求めよ。

<!-- solution-start -->
##### 詳細解答

列ラベルの置換は $1\leftrightarrow2$ で、全単射なので可逆である。[置換行列の矩形価格](#prop-fft8-permutation-price)から価格は $(5+12)\log2=17$。[矩形価格の一般上界](#thm-fft8-rectangle-upper)では $D=\sqrt{25+144}=13$ より上界18。差は1である。
<!-- solution-end -->

### Level B

<a id="ex-fft8-b01"></a>

#### FFT8-B01 係数体を変えた場合
- Level: B
- ID: FFT8-B01

整数行列 $M=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ を標数0と標数2の代数閉体で読む。各場合の $P_M(0,2),P_M(3,0)$ を求めよ。

<!-- solution-start -->
##### 詳細解答

標数0では、二列の線形結合が零になる条件は $a+b=0$ と $a-b=0$ である。両式を引くと $2b=0$ であり、$2\ne0$ なので $b=0$、続いて $a=0$。従って列は一次独立で階数2。

標数2では $-1=1$ となり二列が一致する。非零列があるため階数は1。どちらも非零成分数4は変わらない。

[矩形価格の端点公式](#thm-fft8-rectangle-endpoints)から標数0では $(2,6)$、標数2では $(0,6)$ を得る。階数は変化するが支持集合は変化しない。
<!-- solution-end -->

<a id="ex-fft8-b02"></a>

#### FFT8-B02 二つの上界の比較
- Level: B
- ID: FFT8-B02

$M=\begin{pmatrix}1&1\\0&0\end{pmatrix}$ とし $L=3,W=4$ とする。一般上界と、二つの端点を使った上界を比較せよ。

<!-- solution-start -->
##### 詳細解答

非零行が一つなので階数1、非零成分数2である。[矩形価格の端点公式](#thm-fft8-rectangle-endpoints)から二端点の価格は $4\log1=0$ と $3\log2=3$。第5節の導出と同じく、配置を縦だけと横だけの和に分け、[共同凸性と正斉次性](../FFT7/index.md#thm-fft7-spectral-plane)を適用すると $P_M(3,4)\le 3+0=3$。一方、[矩形価格の一般上界](#thm-fft8-rectangle-upper)では $D=5$ なので8以下。端点を利用した評価の方が5だけ鋭い。

実際この行列では行ラベルは常に1なので、四脚テンソルは左の二脚に固定された基底ベクトルを持ち、右には次のwireが残る。

$$
\sum_{y=1}^2 e_y^*\otimes e_y.
$$

左の各脚を1に送る線形汎関数で右のwireが得られ、逆に一次元の脚を左の固定基底へ写せば四脚テンソルを復元できる。[平面価格と共有ラベルの複製](../FFT7/index.md#thm-fft7-spectral-plane)から価格は3に等しい。
<!-- solution-end -->

<a id="ex-fft8-b03"></a>

#### FFT8-B03 中心の線形汎関数を作る
- Level: B
- ID: FFT8-B03

標数0で $N=2$、$M=\begin{pmatrix}1&0\\-1&2\end{pmatrix}$ とする。中心の基底を $(1,1),(1,2),(2,1),(2,2)$ の順に並べる。局所写像の行列を与え、その適用が四脚テンソルを生むことを示せ。

<!-- solution-start -->
##### 詳細解答

中心では4次元の中心の空間から体 $k$ への線形写像を作る。第3節の $\lambda(f_x\otimes g_y)=M_{xy}$ に従い、基底順に指定された係数を並べた $1\times4$ 行列は

$$
\begin{pmatrix}1&0&-1&2\end{pmatrix}
$$

である。供給テンソルは四つの組に対し外側の基底と中心の $f_x\otimes g_y$ を含む積の和である。線形汎関数により $(1,2)$ の項が消え、残りの外側の係数は順に $1,-1,2$ になる。これは[行列の四脚テンソル](#def-fft8-four-leg-matrix)の全係数と一致する。

標数2では $2=0,-1=1$ として同じ写像が定義される。 [矩形価格の一般上界](#thm-fft8-rectangle-upper)が係数の絶対値を仮定しない理由でもある。
<!-- solution-end -->

### Level C

<a id="ex-fft8-c01"></a>

#### FFT8-C01 端点・輸送・小さい高さでの差
- Level: C
- ID: FFT8-C01

標数0で $N=4$ とし、$M$ は階数4、非零成分数16を持つとする。$L=1/4,W=1$ で端点からの輸送による下界と一般上界を求めよ。次に同じサイズの置換行列との一般上界の差を求め、$W=1$ のまま $L\to0$ とするときその差を $L^2$ で割った極限を求めよ。

<!-- solution-start -->
##### 詳細解答

[矩形価格の端点公式](#thm-fft8-rectangle-endpoints)により $P_M(0,1)=2$、$P_M(1/4,0)=1$。高さを潰すと各脚の移動距離は $1/8$ で、[wire距離と脚の輸送](../../MMX/MMX8/index.md#thm-mmx8-wire-distance)による価格差上界は $4(1/8)\log4=1$。幅を潰すと各脚は $1/2$ 動くので差上界は4。従って下界は $\max(2-1,1-4)=1$ である。

[矩形価格の一般上界](#thm-fft8-rectangle-upper)では $D=\sqrt{17}/4$ なので上界は

$$
\left(\frac14+\frac{\sqrt{17}}4\right)\log4
=\frac{1+\sqrt{17}}2.
$$

[置換行列の矩形価格](#prop-fft8-permutation-price)は $2(1/4+1)=5/2$ なので差は

$$
\frac{1+\sqrt{17}}2-\frac52=\frac{\sqrt{17}-4}2.
$$

一般の $L>0,W=1$ で同じ差は

$$
2(\sqrt{1+L^2}-1)=\frac{2L^2}{\sqrt{1+L^2}+1}.
$$

$L^2$ で割り、分母が2へ収束することから極限は1。今回の下界は一般上界の達成を保証しないので、実際の価格差がこの値だとはまだ結論できない。
<!-- solution-end -->

## 7. 次講への接続

原論文 [The logarithmic exponent of finite Fourier transforms, §2, The rectangle test](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex) の端点公式と一般上界、および置換行列の価格を得ました。次講では文字表を二つ組み合わせて重み付き交換を構成し、その価格から文字表が一般上界に達する仕組みを準備します。
