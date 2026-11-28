# FFT9 双文字・制御加算・二段の位相作用による重み付き交換

前講では、行列の成分を二つのレジスタの対角作用として表す[行列の四脚テンソル](../FFT8/index.md#def-fft8-four-leg-matrix)を導入しました。文字表の場合は全成分が非零ですが、対角作用だけでは二つのレジスタの値を交換できません。そこで各レジスタの基底を独立に変更し、文字表の対角作用を加算へ変換します。二回の加算で残る余分な平行移動も、基底の変更によって非零の係数へ変換できます。

以下では $G$ は加法で書く有限可換群、$N=|G|$、$k$ は代数閉体で $N$ が $k$ で可逆とします。整数 $N$ を体の元として使うときは $N1_k$ を意味します。

[有限可換群のFourier変換](../FFT2/index.md#def-fft2-group-fourier) と同じく $V=k^G$ は群上の関数空間で、$e_x(t)$ は $t=x$ のとき1、それ以外で0となる基底関数です。レジスタはこの $N$ 次元空間一つを指し、二つのレジスタ全体を $V\otimes V$ とします。

[行列の四脚テンソル](../FFT8/index.md#def-fft8-four-leg-matrix) と同じく、その基底は次の $N^2$ 個です。

$$
e_x\otimes e_y,\qquad x,y\in G.
$$

ここで位相作用とは複素数の偏角に限定せず、基底ごとに行列の成分を掛ける作用を指します。

## 1. 群の要素を文字の添字にする

[体に値を取る双対群](../FFT2/index.md#def-fft2-character-dual)の文字は、群の加算を体の非零元の乗算へ移す写像です。文字表は本来、片方が群の要素、もう片方が文字です。両方を同じ群の要素で添字付けすると、二つのレジスタの役割を入れ替えることができます。

$k^\times=k\setminus\{0\}$ は非零元の乗法群です。二つの変数のどちらを固定しても文字になる関数を双文字（bicharacter）と呼びます。ここでの双文字は群の加法を値の乗法へ移すものであり、ベクトル空間上の双線形形式とは異なります。対称性は二つの変数を交換しても値が変わらないこと、非退化性は零元以外の要素を文字の値によって検出できることです。

<a id="def-fft9-bicharacter"></a>

<!-- formal-statement-start -->
> **定義（対称非退化双文字）**
>
> 有限可換群 $G$ と体 $k$ に対して、写像 $b:G\times G\to k^\times$ が次の条件を満たすとき、対称非退化双文字という。

$$
\begin{aligned}
b(x+x',y)&=b(x,y)b(x',y),\\
b(x,y+y')&=b(x,y)b(x,y'),\\
b(x,y)&=b(y,x),\\
(\forall y\in G,\ b(x,y)=1)&\Longrightarrow x=0.
\end{aligned}
$$

<!-- formal-statement-end -->

<!-- definition-example-start: def-fft9-bicharacter -->
**定義の確認**

$G=\mathbb Z/3\mathbb Z$、$k=\mathbb C$、$\omega=\exp(2\pi i/3)$ として $b(x,y)=\omega^{xy}$ とします。整数代表を3だけ変えても指数の差は3の倍数なので値は変わりません。二つの乗法条件は次の計算で確認できます。

$$
\begin{aligned}
\omega^{(x+x')y}&=\omega^{xy}\omega^{x'y},\\
\omega^{x(y+y')}&=\omega^{xy}\omega^{xy'}.
\end{aligned}
$$

$xy=yx$ なので対称です。$b(x,y)=1$ が全ての $y$ で成立するなら、$y=1$ として $\omega^x=1$、従って $x=0$ です。全ての値は根の冪なので非零です。
<!-- definition-example-end -->

位数1の場合は $b(0,0)=1$ とすれば全条件が成立し、文字も定数1の一つだけです。

以下の巡回因子による構成では $N\ge2$ とします。[直積群の文字の全列挙](../FFT2/index.md#thm-fft2-product-characters) で用いた巡回群分解を選びます。

$$
G=\prod_{j=1}^d\mathbb Z/n_j\mathbb Z,
\qquad n_j\ge2.
$$

各 $n_j$ は $N$ を割るため $k$ で可逆です。[有限Fourier変換の根の存在条件](../FFT2/index.md#thm-fft2-splitting-condition) を位数 $n_j$ の巡回群に適用すると原始 $n_j$ 乗根 $\omega_j$ が有限拡大体に存在し、$k$ が代数閉体なのでその根は既に $k$ にあります。

$$
b(x,y)=\prod_{j=1}^d\omega_j^{x_jy_j}.
$$

代表元の変更は各因子を変えず、指数の加法性と積の対称性から最初の三条件が従います。$b(x,y)=1$ が全ての $y$ で成り立つなら、第 $j$ 成分だけが1の $y$ を選んで $\omega_j^{x_j}=1$ を得るため、全成分が零です。位数1の群では空積を1とします。

この $b$ により $\chi_z(t)=b(t,z)$ と置きます。$z$ は文字を指定する固定ラベル、$t$ はその文字を評価する群元です。

非零性と第一変数の乗法条件により

$$
b(0,z)=b(0,z)^2
\quad\Longrightarrow\quad b(0,z)=1
$$

となるので、確かに文字です。同じ議論を第二変数にも適用できます。二つの文字 $\chi_z,\chi_{z'}$ が等しければ、全ての $t$ に対して

$$
b(t,z-z')=\frac{b(t,z)}{b(t,z')}=1.
$$

対称性と非退化性から $z-z'=0$、つまり $z=z'$ です。

$N\ge2$ では [直積群の文字の全列挙](../FFT2/index.md#thm-fft2-product-characters) により文字は全部で $N$ 個です。$N=1$ でも上で確認した通りですから、この対応は全単射です。[有限可換群のFourier変換](../FFT2/index.md#def-fft2-group-fourier) の文字表を、対称性 $b(x,y)=b(y,x)=\chi_x(y)$ によって行を文字番号 $x$、列を群元 $y$ として表すと

$$
F=(b(x,y))_{x,y\in G}
$$

とします。元の文字表の順序が異なる場合は、行と列の置換を各レジスタの基底の置換として実装できます。

## 2. 文字基底で平行移動を対角化する

平行移動 $S_x$ を $S_x e_t=e_{t+x}$ で定めます。標準基底では基底を置換する写像ですが、文字の値を係数にしたベクトルでは単なるスカラー倍になります。符号を固定するため、文字の逆数を係数に取ります。

<a id="thm-fft9-translation-basis"></a>

<!-- formal-statement-start -->
> **定理（文字基底による平行移動の対角化）**
>
> $G$ を位数 $N$ の有限可換群、$k$ を $N$ が可逆な代数閉体、$V=k^G$ とし、$b$ を対称非退化双文字とする。$S_xe_t=e_{t+x}$ とする。次のベクトルで定める写像 $Q:V\to V$ は可逆である。

$$
q_z=\sum_{t\in G}b(t,z)^{-1}e_t,\qquad Qe_z=q_z.
$$

> 任意の $x,z\in G$ に対して

$$
Q^{-1}S_xQe_z=b(x,z)e_z.
$$

<!-- formal-statement-end -->

### 証明の見取り図

文字の直交性で基底の一次独立性を確かめ、平行移動後の和の添字を付け替えます。

<!-- proof-start -->
### 証明

[対称非退化双文字](#def-fft9-bicharacter) の第二変数の乗法条件により $b(t,z)b(t,-z)=b(t,0)=1$、従って $b(t,z)^{-1}=b(t,-z)$ です。$N\ge2$ では前節で選んだ巡回因子と原始根があり、文字 $\chi_w,\chi_z$ は $w=z$ のときに限り等しいので [有限可換群の文字の直交性と反転](../FFT2/index.md#thm-fft2-group-inversion) を適用できます。$N=1$ では和は1項で値1です。よって（$\mathbf1_{w=z}$ は一致なら1、不一致なら0）

$$
\sum_{t\in G}b(t,w)b(t,z)^{-1}
=N\mathbf1_{w=z}.
$$

$Q$ の第 $z$ 列は $q_z$ の標準基底係数なので $Q_{t,z}=b(t,z)^{-1}$ です。逆向きの行列の候補を $R_{w,t}=N^{-1}b(t,w)$ とすると、行列積は

$$
(RQ)_{w,z}=N^{-1}\sum_{t\in G}b(t,w)b(t,z)^{-1}
=\mathbf1_{w=z}.
$$

両行列は $N\times N$ であり、$RQ=I$ から $Qv=0$ なら $v=RQv=0$ です。同じ有限次元空間の間の単射なので $Q$ は可逆で $R=Q^{-1}$ です。

平行移動を適用すると

$$
S_xq_z=\sum_{t\in G} b(t,z)^{-1}e_{t+x}.
$$

$u=t+x$ は $G$ 上の全単射です。双文字の最初の乗法条件から $b(u-x,z)=b(u,z)b(x,z)^{-1}$ なので

$$
S_xq_z
=\sum_{u\in G}b(u,z)^{-1}b(x,z)e_u
=b(x,z)q_z.
$$

両辺に $Q^{-1}$ を作用させれば結論を得ます。
<!-- proof-end -->

例えば $G=\mathbb Z/3\mathbb Z$ なら $q_1=e_0+\omega^{-1}e_1+\omega^{-2}e_2$ です。$S_1q_1=e_1+\omega^{-1}e_2+\omega^{-2}e_0=\omega q_1$ となります。通常の基底での加算が、新しい基底では $\omega$ 倍として見えています。

## 3. 対角作用を制御加算に変える

第一レジスタのラベルを保存し、その値だけ第二レジスタへ足す写像を考えます。第一の値が第二の操作を決めるため、次の名称を使います。

<a id="def-fft9-controlled-addition"></a>

<!-- formal-statement-start -->
> **定義（制御加算）**
>
> 有限可換群 $G$ と体 $k$ に対し、$V=k^G$ の基底を $e_x$（$x\in G$）とする。$V\otimes V$ 上の制御加算 $U$ と逆向きのレジスタへの制御減算 $T$ を基底上で定め、線形に延長する。

$$
U(e_x\otimes e_y)=e_x\otimes e_{y+x},
\qquad
T(e_u\otimes e_v)=e_{u-v}\otimes e_v.
$$

<!-- formal-statement-end -->

<!-- definition-example-start: def-fft9-controlled-addition -->
**定義の確認**

$G=\mathbb Z/5\mathbb Z$ でラベル対 $(4,3)$ に対し $U$ は $(4,2)$ を返します。第一成分4を固定し、第二成分を $3+4=2$ に変えています。$T$ は同じ入力を $(1,3)$ に送ります。第二成分3を固定し、第一成分から3を引いています。どちらも基底の置換で、逆はそれぞれ第二成分から第一成分を引く操作と第一成分へ第二成分を足す操作です。
<!-- definition-example-end -->

[行列の四脚テンソル](../FFT8/index.md#def-fft8-four-leg-matrix) を作用素として読み、$C_F(e_x\otimes e_y)=b(x,y)e_x\otimes e_y$ とします。この作用素を文字表の位相作用と呼びます。$I$ は $V$ の恒等写像、$J$ は $Je_x=e_{-x}$ で定める置換です。$J^2=I$ です。個別写像 $A\otimes B$ は $v\otimes z$ を $Av\otimes Bz$ へ送り、線形に延長します。写像の積は右から作用させます。

<a id="thm-fft9-phase-addition"></a>

<!-- formal-statement-start -->
> **定理（文字表の位相作用による制御加算）**
>
> $G$ は位数 $N$ の有限可換群、$k$ は $N$ が可逆な代数閉体、$V=k^G$ とする。対称非退化双文字 $b$ に対し、文字表と基底変更を次で定める。

$$
F=(b(x,y))_{x,y\in G},\qquad
Qe_z=\sum_{t\in G} b(t,z)^{-1}e_t.
$$

> $I$ は $V$ の恒等写像とし、符号反転と位相作用を次で定める。

$$
Je_x=e_{-x},\qquad
C_F(e_x\otimes e_y)=b(x,y)e_x\otimes e_y.
$$

> [制御加算](#def-fft9-controlled-addition) $U$ と制御減算 $T$ はそれぞれ一回の $C_F$ と別々のレジスタに作用する可逆写像によって実現される。

$$
\begin{aligned}
U&=(I\otimes Q)C_F(I\otimes Q^{-1}),\\
T&=(Q\otimes J)C_F(Q^{-1}\otimes J).
\end{aligned}
$$

<!-- formal-statement-end -->

### 証明の見取り図

制御する側のラベルを固定すれば、残りのレジスタに必要なのは平行移動です。前節の対角化を逆に使います。減算では対称性と符号反転を追加します。

<!-- proof-start -->
### 証明

第一レジスタを $e_x$ に固定します。任意の $z\in V$ に対し $C_F(e_x\otimes z)=e_x\otimes D_xz$、ただし $D_xe_y=b(x,y)e_y$ です。[文字基底による平行移動の対角化](#thm-fft9-translation-basis) から $D_x=Q^{-1}S_xQ$。よって

$$
(I\otimes Q)C_F(I\otimes Q^{-1})(e_x\otimes e_y)
=e_x\otimes QD_xQ^{-1}e_y
=e_x\otimes e_{y+x}.
$$

次に第二レジスタを $e_v$ に固定して $T$ の右辺を適用します。最初の写像は $Q^{-1}e_u\otimes e_{-v}$ を作ります。第一側の基底ラベルを $t$ とすると位相の係数は

$$
b(t,-v)=b(-v,t).
$$

ここで対称性を使いました。この係数は $D_{-v}$ の第 $t$ 対角成分です。従って残りの写像を含めた出力は

$$
QD_{-v}Q^{-1}e_u\otimes Je_{-v}
=S_{-v}e_u\otimes e_v
=e_{u-v}\otimes e_v.
$$

全基底で一致するので両式が成立します。
<!-- proof-end -->

制御する側を変更しても、位相作用の行列は $F$ のままです。減算も同じ文字表を使って実現できます。

## 4. 二回の位相作用で交換を作る

通常の交換は $P(e_x\otimes e_y)=e_y\otimes e_x$ です。次講で価格を評価するためには、全ての基底対が交換され、係数が零にならなければ十分です。この条件を満たす写像を次のように定めます。英語では weighted swap と呼びます。

<a id="def-fft9-weighted-swap"></a>

<!-- formal-statement-start -->
> **定義（重み付き交換）**
>
> 有限可換群 $G$ と体 $k$ に対し $V=k^G$ の基底を $e_x$（$x\in G$）とする。各 $(x,y)\in G^2$ に非零の係数 $w_{xy}\in k^\times$ を選ぶ。重み付き交換 $W$ は次で定まる線形写像である。

$$
W(e_x\otimes e_y)=w_{xy}e_y\otimes e_x.
$$

<!-- formal-statement-end -->

<!-- definition-example-start: def-fft9-weighted-swap -->
**定義の確認**

$G=\mathbb Z/2\mathbb Z$、$k=\mathbb C$ で $w_{11}=-1$、他の三係数を1とします。入力順を $(0,0),(0,1),(1,0),(1,1)$ とすると出力はそれぞれ $(0,0),(1,0),(0,1),(1,1)$ の基底で、最後だけ係数が $-1$ です。全ての係数は非零で、出力ラベルの対応は全単射です。逆写像は $e_y\otimes e_x$ を $w_{xy}^{-1}e_x\otimes e_y$ に送ります。
<!-- definition-example-end -->

二段の位相作用とは、二つの $C_F$ の前・間・後で第一と第二のレジスタへ個別に線形写像を適用できる構成です。ここで個別とは $A\otimes B$ の形を指します。レジスタ全体の交換 $P$ は証明中の目標を記述する記号であり、無料で使える個別写像ではありません。

<a id="lem-fft9-two-phase-swap"></a>

<!-- formal-statement-start -->
> **補題（二段の位相作用による重み付き交換）**
>
> $G$ は位数 $N$ の有限可換群、$k$ は $N$ が可逆な代数閉体とする。$V=k^G$、対称非退化双文字 $b$ の文字表 $F=(b(x,y))_{x,y\in G}$、$C_F(e_x\otimes e_y)=b(x,y)e_x\otimes e_y$ とする。可逆な $V$ 上の写像 $A_i,B_i$（$i=0,1,2$）が存在し、

$$
W=(A_2\otimes B_2)C_F(A_1\otimes B_1)C_F(A_0\otimes B_0)
$$

> は $w_{xy}=b(y,x)$ の重み付き交換になる。

<!-- formal-statement-end -->

### 証明の見取り図

加算と減算を行うと $(x,y)$ から $(y,x+y)$ が得られます。これは交換した後に第二側を平行移動した形です。入力と出力の片側に文字基底の変更を追加して、残った加算を非零の係数に変えます。

<!-- proof-start -->
### 証明

[文字表の位相作用による制御加算](#thm-fft9-phase-addition) の $U,T$ を使います。基底ラベルで順に計算すると

$$
(x,y)\xrightarrow{U}(x,y+x)
\xrightarrow{T}(-y,y+x)
\xrightarrow{J\otimes I}(y,y+x).
$$

従って $K=(J\otimes I)TU=UP$ です。右辺の $UP$ は出力の比較から得た恒等式であり、交換を別途実行することを要求していません。

$P(Q\otimes I)=(I\otimes Q)P$ は、任意の単純テンソル $v\otimes z$ へ両辺を作用させると共に $z\otimes Qv$ になることから成立します。よって

$$
\begin{aligned}
W&=(I\otimes Q^{-1})K(Q\otimes I)\\
&=(I\otimes Q^{-1})U(I\otimes Q)P\\
&=C_FP.
\end{aligned}
$$

最後の等号は [文字表の位相作用による制御加算](#thm-fft9-phase-addition) の第一式の両側から基底変更を取り除いたものです。従って $W(e_x\otimes e_y)=b(y,x)e_y\otimes e_x$ で、係数は全て非零です。

実装の個別写像を確定するため、$K=(J\otimes I)TU$ へ [文字表の位相作用による制御加算](#thm-fft9-phase-addition) の二式を代入します。隣接する個別写像の合成には、単純テンソル上で $(A\otimes B)(C\otimes D)(v\otimes z)=ACv\otimes BDz$ となることを使います。

$$
\begin{aligned}
W={}&(I\otimes Q^{-1})(J\otimes I)(Q\otimes J)\\
&\quad C_F(Q^{-1}\otimes J)(I\otimes Q)\\
&\quad C_F(I\otimes Q^{-1})(Q\otimes I)\\
={}&(JQ\otimes Q^{-1}J)C_F\\
&\quad (Q^{-1}\otimes JQ)C_F(Q\otimes Q^{-1}).
\end{aligned}
$$

二つの $C_F$ の間と両端にある写像は全て個別写像で、$Q,J$ が可逆なので各因子も可逆です。これで要求された構成を得ました。
<!-- proof-end -->

$G=\mathbb Z/2\mathbb Z$ では $J=I$、$Q=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$、$Q^{-1}=Q/2$ です。先の定義例の重み付き交換が実現されます。位数が奇数の群でも $J$ を省かずに同じ構成が成立します。これは単なる交換を二つの制御加算だけで実現したという主張ではなく、非零の重みを許した交換です。

## 5. 演習

### Level A

<a id="ex-fft9-a01"></a>

#### FFT9-A01 双文字の条件
- Level: A
- ID: FFT9-A01

$G=\mathbb Z/4\mathbb Z$、$k=\mathbb C$ とする。$b(x,y)=i^{xy}$ と $c(x,y)=(-1)^{xy}$ のどちらが対称非退化双文字か。

<!-- solution-start -->
##### 詳細解答

どちらも根の4乗が1なので剰余類の代表に依存しない。$\eta=i,-1$ のいずれについても

$$
\begin{aligned}
\eta^{(x+x')y}&=\eta^{xy}\eta^{x'y},\\
\eta^{x(y+y')}&=\eta^{xy}\eta^{xy'},\\
\eta^{xy}&=\eta^{yx}
\end{aligned}
$$

である。従って両変数で乗法的であり、対称でもある。[対称非退化双文字](#def-fft9-bicharacter) の最後の条件を調べる。$b(x,1)=i^x=1$ なら $x=0$。一方 $c(2,y)=(-1)^{2y}=1$ は全ての $y$ で成立するが $2\ne0$。よって $b$ のみ非退化である。
<!-- solution-end -->

<a id="ex-fft9-a02"></a>

#### FFT9-A02 平行移動の固有値
- Level: A
- ID: FFT9-A02

$G=\mathbb Z/3\mathbb Z$、$b(t,z)=\omega^{tz}$、$\omega$ は複素原始3乗根とする。$q_2$ を書き、$S_2q_2$ を計算せよ。

<!-- solution-start -->
##### 詳細解答

[文字基底による平行移動の対角化](#thm-fft9-translation-basis) の基底は逆数の文字を係数とするので $q_2=e_0+\omega e_1+\omega^2e_2$ である。各基底の添字へ2を足すと $S_2q_2=e_2+\omega e_0+\omega^2e_1=\omega q_2$。予測される固有値 $b(2,2)=\omega^4=\omega$ と一致する。
<!-- solution-end -->

<a id="ex-fft9-a03"></a>

#### FFT9-A03 加算と減算の順序
- Level: A
- ID: FFT9-A03

$G=\mathbb Z/5\mathbb Z$ で入力 $(2,4)$ に $U,T,J\otimes I$ を順に適用せよ。

<!-- solution-start -->
##### 詳細解答

[制御加算](#def-fft9-controlled-addition) から $U$ の出力は $(2,4+2)=(2,1)$。$T$ の出力は $(2-1,1)=(1,1)$。第一成分の符号反転で $(4,1)$ となる。交換 $(4,2)$ に対し第二成分へ4を足した $(4,2+4)=(4,1)$ であり、$UP$ の作用と一致する。
<!-- solution-end -->

<a id="ex-fft9-a04"></a>

#### FFT9-A04 重み付き交換の逆
- Level: A
- ID: FFT9-A04

$G=\mathbb Z/3\mathbb Z$、$w_{xy}=\omega^{xy}$、$\omega$ は複素原始3乗根とする。$W(e_1\otimes e_2)$ と、その出力への逆写像を求めよ。

<!-- solution-start -->
##### 詳細解答

[重み付き交換](#def-fft9-weighted-swap) の式から $W(e_1\otimes e_2)=\omega^2 e_2\otimes e_1$。逆写像は $e_2\otimes e_1$ を $\omega^{-2}e_1\otimes e_2$ に送る。線形性から出力全体を逆写像へ入れると係数は $\omega^2\omega^{-2}=1$ となり元の基底に戻る。
<!-- solution-end -->

### Level B

<a id="ex-fft9-b01"></a>

#### FFT9-B01 直積群での文字の検出
- Level: B
- ID: FFT9-B01

$G=\mathbb Z/2\mathbb Z\times\mathbb Z/3\mathbb Z$、$k=\mathbb C$ で $b((a,c),(s,t))=(-1)^{as}\omega^{ct}$ とする。非退化性を証明し、$x=(1,2)$ の平行移動の $q_{(1,1)}$ に対する固有値を求めよ。

<!-- solution-start -->
##### 詳細解答

全ての $(s,t)$ で値が1なら $(s,t)=(1,0)$ として $(-1)^a=1$、従って $a=0$。$(0,1)$ として $\omega^c=1$、従って $c=0$。よって [対称非退化双文字](#def-fft9-bicharacter) の非退化条件を満たす。値はすべて非零である。

$a,s$ の代表を2だけ、$c,t$ の代表を3だけ変えても $(-1)^2=\omega^3=1$ により値は不変である。他の条件について、第一変数の和に対して

$$
\begin{aligned}
b((a+a',c+c'),(s,t))
&=(-1)^{(a+a')s}\omega^{(c+c')t}\\
&=\bigl((-1)^{as}\omega^{ct}\bigr)
  \bigl((-1)^{a's}\omega^{c't}\bigr).
\end{aligned}
$$

また $as=sa,ct=tc$ なので対称であり、対称性と第一変数の乗法性から第二変数でも乗法的である。

[文字基底による平行移動の対角化](#thm-fft9-translation-basis) を $x=(1,2),z=(1,1)$ に適用すると固有値は $b(x,z)=(-1)^1\omega^2=-\omega^2$ となる。
<!-- solution-end -->

<a id="ex-fft9-b02"></a>

#### FFT9-B02 符号反転を忘れた場合
- Level: B
- ID: FFT9-B02

$G=\mathbb Z/3\mathbb Z$ で、制御減算の代わりに $(Q\otimes I)C_F(Q^{-1}\otimes I)$ を使ったとする。入力 $(u,v)$ はどこへ移るか。$U$ の後にこの操作と $J\otimes I$ を行った結果を求めよ。

<!-- solution-start -->
##### 詳細解答

第二成分 $v$ を固定すると第一側の位相は $b(t,v)=b(v,t)$ である。[文字基底による平行移動の対角化](#thm-fft9-translation-basis) から $QD_vQ^{-1}=S_v$、従って出力は $(u+v,v)$。$U$ の後の $(x,y+x)$ を入れると $(2x+y,y+x)$ になる。符号反転の後は $(-2x-y,y+x)$。例えば $(x,y)=(0,1)$ では $(2,1)$ で、交換後に加算した $(1,1)$ と異なる。位数2の群では減算と加算が一致するが、一般の群では $J$ を省略できない。
<!-- solution-end -->

<a id="ex-fft9-b03"></a>

#### FFT9-B03 係数体の仮定が壊れる場合
- Level: B
- ID: FFT9-B03

標数2の代数閉体上で $G=\mathbb Z/2\mathbb Z$ とする。任意の文字 $\chi$ は自明になることを示し、$Q$ のどの性質が壊れるか説明せよ。

<!-- solution-start -->
##### 詳細解答

$\chi(1)^2=\chi(0)=1$ である。標数2では $X^2-1=(X-1)^2$ なので体の中で根は1だけである。従って $\chi(1)=1$、全ての文字は自明で、非退化双文字は存在しない。形式的に両ラベルへ自明な文字を割り当てると $Q$ の二列は共に $(1,1)^\mathsf T$ で、階数は1に落ちる。さらに $N=2=0$ なので [文字基底による平行移動の対角化](#thm-fft9-translation-basis) の逆行列の係数 $N^{-1}$ も存在しない。従ってこの構成では基底変換による制御加算を実現できない。
<!-- solution-end -->

### Level C

<a id="ex-fft9-c01"></a>

#### FFT9-C01 二段構成の全係数を検算する
- Level: C
- ID: FFT9-C01

$G=\mathbb Z/2\mathbb Z$、$k=\mathbb C$、$b(x,y)=(-1)^{xy}$ とする。$Q$ と $Q^{-1}$ を求め、[二段の位相作用による重み付き交換](#lem-fft9-two-phase-swap) の積を $e_0\otimes e_1$ と $e_1\otimes e_1$ に適用して中間ベクトルを求めよ。残る二基底への作用も求めよ。

<!-- solution-start -->
##### 詳細解答

$Q=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ で $Q^2=2I$ だから $Q^{-1}=Q/2$、また $J=I$。基底対 $e_x\otimes e_y$ を短く $v_{xy}$ と書く。積は右から $(Q\otimes Q^{-1}),C_F,(Q^{-1}\otimes Q),C_F,(Q\otimes Q^{-1})$ の順である。$C_F$ は $v_{11}$ の符号だけを反転する。

入力 $v_{01}$ の各段の出力は

$$
\begin{aligned}
& (v_{00}-v_{01}+v_{10}-v_{11})/2,\\
& (v_{00}-v_{01}+v_{10}+v_{11})/2,\\
& (v_{00}+v_{01}-v_{10}+v_{11})/2,\\
& (v_{00}+v_{01}-v_{10}-v_{11})/2,\\
& v_{10}.
\end{aligned}
$$

第三段は第二段を $(e_0\otimes(e_0-e_1)+e_1\otimes(e_0+e_1))/2$ と書き、$Q(e_0-e_1)=2e_1$、$Q(e_0+e_1)=2e_0$ を使えば得られる。

入力 $v_{11}$ の各段の出力は

$$
\begin{aligned}
& (v_{00}-v_{01}-v_{10}+v_{11})/2,\\
& (v_{00}-v_{01}-v_{10}-v_{11})/2,\\
& (-v_{00}+v_{01}+v_{10}+v_{11})/2,\\
& (-v_{00}+v_{01}+v_{10}-v_{11})/2,\\
& -v_{11}.
\end{aligned}
$$

第三段は第二段の第一側の二成分を分け、第二側に $Q$ を適用すると $e_0\otimes e_1-e_1\otimes e_0$ になり、第一側に $Q^{-1}$ を適用した結果である。第四段は $v_{11}$ の係数だけを反転する。第五段は $-(e_0-e_1)\otimes(e_0-e_1)/2$ に作用するので $-e_1\otimes e_1$。

残る基底でも同じ五段を直接計算する。入力 $v_{00}$ では

$$
\begin{aligned}
& (v_{00}+v_{01}+v_{10}+v_{11})/2,\\
& (v_{00}+v_{01}+v_{10}-v_{11})/2,\\
& (v_{00}+v_{01}+v_{10}-v_{11})/2,\\
& (v_{00}+v_{01}+v_{10}+v_{11})/2,\\
& v_{00}.
\end{aligned}
$$

入力 $v_{10}$ では

$$
\begin{aligned}
& (v_{00}+v_{01}-v_{10}-v_{11})/2,\\
& (v_{00}+v_{01}-v_{10}+v_{11})/2,\\
& (v_{00}-v_{01}+v_{10}+v_{11})/2,\\
& (v_{00}-v_{01}+v_{10}-v_{11})/2,\\
& v_{01}.
\end{aligned}
$$

第三段は各々 $e_0\otimes e_0+e_1\otimes e_1$、$e_0\otimes e_0-e_1\otimes e_1$ に第一側の $Q^{-1}$ を適用した結果である。四つの出力は [二段の位相作用による重み付き交換](#lem-fft9-two-phase-swap) の係数 $b(y,x)$ と一致する。全体は非零の係数を持つ基底の置換である。
<!-- solution-end -->

## 6. 次講への接続

原論文 [The logarithmic exponent of finite Fourier transforms, §2, A swap from two character tables](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex) の Lemma 2.3 を導きました。次講では四脚を直径の両端に配置したときの重み付き交換の価格を計算し、この交換の価格が文字表自身の矩形価格をどのように拘束するかを調べます。
