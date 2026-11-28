# FFT11 文字表のリストテンソルと射影後の価格下界

[文字表の矩形価格の飽和](../FFT10/index.md#thm-fft10-character-price) では、文字表を四脚テンソルにして、幅1、高さが小さい矩形でも置換行列とは異なる価格を得ました。回路の下界に進むには、入力と出力を一緒に記録し、一部の線形情報を失った場合にもこの差が残ることを示す必要があります。

例えば二つの入力座標とその和・差を並べたリストは四本の列ベクトルを持ちます。一つの線形写像でこれらをまとめて変換すると、列の本数はそのままですが、列空間の次元が減ることがあります。本講では、失った次元が十分少なければ、文字表のリストに対する幾何学的な評価がほぼ保たれることを証明します。

以下 $k$ は係数体の代数閉包、対数は底2とします。体の元と実数の価格は区別します。

## 1. 列の番号を二地点へ渡す

行列 $U$ の行数を $n$、列数を $M$ とし、列を $u_1,\ldots,u_M$ とします。

$f_i$ は $k^n$ の第 $i$ 標準基底、$e_j$ は $k^M$ の第 $j$ 標準基底です。[多因子テンソル積の存在・基底・一意性](../../TSP/TSP1/index.md#thm-tsp1-multifactor-basis) により、三脚（テンソル積の三つの因子）の基底は次の形になります。

$$
f_i\otimes e_j\otimes e_\ell,
\qquad 1\le i\le n,\quad 1\le j,\ell\le M.
$$

列の成分表示は

$$
u_j=\sum_{i=1}^n U_{ij}f_i
$$

です。列の番号を一回だけ保存する代わりに二回保存すれば、同じ番号を矩形の上端と下端に置くことができます。列自体を第三の地点に置き、三脚テンソルとして次のように定義します。

<a id="def-fft11-list-tensor"></a>

<!-- formal-statement-start -->
> **定義（リストテンソル）**
>
> 整数 $n,M\ge1$ と行列 $U\in k^{n\times M}$ を取り、その第 $j$ 列を $u_j$、$k^M$ の標準基底を $e_j$ とする。次の三脚テンソルを $U$ のリストテンソルと呼ぶ。

$$
\mathcal D(U)=\sum_{j=1}^M u_j\otimes e_j\otimes e_j
\in k^n\otimes k^M\otimes k^M.
$$

<!-- formal-statement-end -->

<!-- definition-example-start: def-fft11-list-tensor -->
**定義の確認**

$k$ の標数が2でないとし、$n=2,M=4$ で

$$
U=\begin{pmatrix}1&0&1&1\\0&1&1&-1\end{pmatrix}
$$

を考えます。$k^2$ の標準基底を $f_1,f_2$ とすると

$$
\begin{aligned}
\mathcal D(U)={}&f_1\otimes e_1\otimes e_1
+f_2\otimes e_2\otimes e_2\\
&+(f_1+f_2)\otimes e_3\otimes e_3\\
&+(f_1-f_2)\otimes e_4\otimes e_4.
\end{aligned}
$$

第一脚は2次元、残り二脚は4次元です。後二脚の番号が一致する成分だけが残ります。[行列の四脚テンソル](../FFT8/index.md#def-fft8-four-leg-matrix) で使った双対基底と同じく、$e_p^*$ は第 $p$ 座標を選ぶ線形汎関数です。$e_p^*(e_j)$ は $p=j$ なら1、それ以外なら0です。$I_n$ は $k^n$ の恒等写像とし、定義式から列を取り出します。

$$
\begin{aligned}
(I_n\otimes e_p^*\otimes e_q^*)\mathcal D(U)
&=\sum_{j=1}^M u_j e_p^*(e_j)e_q^*(e_j)\\
&=\begin{cases}u_p&p=q,\\0&p\ne q.\end{cases}
\end{aligned}
$$

この例で $p=q=3$ なら $f_1+f_2$、$p=3,q=4$ なら零です。一般にも、すべての列を取り出せるので、$\mathcal D(U)=0$ と $U=0$ は同値です。
<!-- definition-example-end -->

第一脚に線形写像 $Q:k^n\to k^b$ を作用させると、各列が $Qu_j$ に変わります。$I_M$ は残り二脚の恒等写像です。つまり

$$
(Q\otimes I_M\otimes I_M)\mathcal D(U)=\mathcal D(QU).
$$

後二脚はそのままなので、列番号の情報と列空間の情報を別に扱えます。

## 2. 三角形のスペクトル値と矩形のスペクトル値

高さ $L>0$、幅1の矩形を考えます。中央を $O=(0,0)$、左上下を $A=(-1/2,L/2),A'=(-1/2,-L/2)$、右上下を $B=(1/2,L/2),B'=(1/2,-L/2)$ とします。

各辺の長さから、三角形 $OAA'$ と $OBB'$ の半周長 $\delta$、矩形の半周長 $\Delta$ は

$$
\begin{aligned}
|OA|=|OA'|&=\tfrac12\sqrt{1+L^2},\\
\delta&=\tfrac12(L+\sqrt{1+L^2}),\\
\Delta&=1+L.
\end{aligned}
$$

[平面価格と共有ラベルの複製](../FFT7/index.md#thm-fft7-spectral-plane) の系を一つ固定します。固定した地点集合でのスペクトル点を $\Phi$ と書くと、非零テンソルの価格は半周長と $\log_2\Phi$ の積です。零テンソルのスペクトル値は0であり、零の価格の対数表示は使いません。地点に個別の線形写像を作用させる局所制限で $\Phi$ は増えず、地点ごとの直和とテンソル積ではそれぞれ加法的、乗法的です。第一脚を $O$ に置き、後二脚を左辺または右辺に置いた評価を使います。

<a id="def-fft11-list-value"></a>

<!-- formal-statement-start -->
> **定義（三角形のリスト値）**
>
> 幅1、高さ $L>0$ の矩形の中央を $O=(0,0)$、左上下を $A=(-1/2,L/2),A'=(-1/2,-L/2)$、右上下を $B=(1/2,L/2),B'=(1/2,-L/2)$ とする。非零行列 $U\in k^{n\times M}$ のリストテンソルを配置する。第一脚を $O$、後二脚を $A,A'$ に置く価格を $h_-(U)$、後二脚を $B,B'$ に置く価格を $h_+(U)$ とする。半周長を $\delta=(L+\sqrt{1+L^2})/2$ として

$$
V_-(U)=2^{h_-(U)/\delta},
\qquad V_+(U)=2^{h_+(U)/\delta}
$$

> と定める。零行列については $V_\pm(0)=0$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-fft11-list-value -->
**定義の確認**

$U=(1)$ なら全脚が一次元で単位テンソルです。三地点に置いても価格0、よって $V_-(U)=V_+(U)=1$ です。一方、$U=I_2$ なら三脚すべてで同じ2値ラベルを保存します。[平面価格と共有ラベルの複製](../FFT7/index.md#thm-fft7-spectral-plane) から左右とも価格 $\delta\log_2 2=\delta$ なので値は2です。$U=0$ は価格の対数を取らず、定義どおり値0です。
<!-- definition-example-end -->

正方行列 $X$ の [行列の四脚テンソル](../FFT8/index.md#def-fft8-four-leg-matrix) を矩形に置いたときのスペクトル値を $R(X)$ と書きます。非零行列では $R(X)=2^{P_X(L,1)/\Delta}$、零では $R(0)=0$ です。行番号は左上下、列番号は右上下に置きます。$P_X$ は矩形価格であり、$R$ はそのスペクトル値への換算です。

普通の和と直和は区別します。直和では各地点の空間に互いに独立な成分を追加するのでスペクトル値は加法的です。同じ空間のテンソルの普通の和は、直和の各地点で二成分を足す線形写像を適用して得られるので劣加法的です。したがって $V_\pm(U+W)\le V_\pm(U)+V_\pm(W)$ であり、$R$ についても同じ不等式が成立します。ここでは和の行列が同じサイズであることが必要です。

また列番号 $M$ 個の共有ラベルを三地点で供給し、中央で $e_j\mapsto u_j$ とすればよいので

$$
0\le V_\pm(U)\le M.
$$

第一脚の線形写像では値が増加しません。以上は [平面価格のスペクトル点と局所制限](../FFT7/index.md#thm-fft7-spectral-plane) の性質をこの配置に適用したものです。

## 3. 左右のリストを縮約して文字表を取り出す

加法で書く有限可換群 $G$ の位数を $N\ge2$ とし、整数 $N$ は体 $k$ で可逆とします。体の係数としての整数は $N1_k$ を意味します。

群を巡回群の直積に分解し、各巡回軸で原始根を選んだ [対称非退化双文字](../FFT9/index.md#def-fft9-bicharacter) を $\chi(x,y)$ とします。これは両変数それぞれについて群の加法を体の非零元の乗法に移す関数です。対称性は

$$
\chi(x,y)=\chi(y,x)
$$

であり、非退化性により零でない群元には自明でない文字が対応します。

群元を $x,y,g$ で表し、群の固定した順序で行と列を並べます。文字表とリストを

$$
H_{xy}=\chi(x,y),\qquad
U=[I_N\ H]\in k^{N\times2N}
$$

とします。二つの文字が一致すると

$$
\chi(x,y-y')=1\qquad (x\in G)
$$

が成立し、対称性と非退化性から $y=y'$ です。[直積群の文字の全列挙](../FFT2/index.md#thm-fft2-product-characters) により文字は $N$ 個なので、文字表はすべての文字を一度ずつ含みます。

文字表は対称です。$e_y$ はここでは群元 $y$ に対応する基底、$P$ は $e_y\mapsto e_{-y}$ の置換行列です。$H^{\mathsf T}$ は成分を共役せずに行と列を交換する転置です。従って

$$
(H^{\mathsf T}H)_{xy}
=\sum_{g\in G}\chi(g,x+y).
$$

$x+y=0$ なら全項が1で和は $N$。それ以外なら非退化性から $\chi(t,x+y)\ne1$ となる $t$ があり、$g$ を $g+t$ に置換すると和に $\chi(t,x+y)$ が掛かります。差を取ると和は0です。したがって $H^{\mathsf T}H=NP$。共役転置を用いないことが重要です。

例えば $G=\mathbb Z/2\mathbb Z$ なら $H=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ で $H^{\mathsf T}H=2I_2$ です。位数3なら $P$ は番号1と2を入れ替えます。

<a id="prop-fft11-gram-bound"></a>

<!-- formal-statement-start -->
> **命題（リストの縮約下界）**
>
> $k$ を代数閉体、$G$ を位数 $N\ge2$ が $k$ で可逆な有限可換群とする。対称非退化双文字による文字表 $H$ と $U=[I_N\ H]$ を取る。幅1、高さ $L>0$ に対応する三角形と矩形の半周長を $\delta,\Delta$ とし、$m=\log_2 N$、$a=m(2\delta-\Delta)/\Delta$ とおく。このとき左右いずれについても

$$
\frac{V_\pm(U)}{N}
\ge \frac{[2(1-2^{-a})]^{\Delta/\delta}}{2}.
$$

<!-- formal-statement-end -->

### 証明の見取り図

中央のベクトル脚だけを縮約すると、入力・出力の全組合せの双線形積が得られます。そこから置換行列に相当する部分を取り除けば、二つの文字表が残ります。文字表の矩形価格は既知なので、この値を使って左右のリストの値の積を下から評価します。

<!-- proof-start -->
### 証明

左右に [リストテンソル](#def-fft11-list-tensor) $\mathcal D(U)$ を置きます。中央では $k^N$ の二つの脚を標準座標の双線形形式 $(v,w)\mapsto\sum_{i=1}^N v_iw_i$ で縮約します。これは両引数について線形で、共役を取る内積ではありません。$j,\ell$ はそれぞれ左と右の列番号で、$1,\ldots,2N$ を動きます。縮約を定義式の各項に適用すると

$$
\sum_{j,\ell=1}^{2N}
\left(\sum_{i=1}^N U_{ij}U_{i\ell}\right)
e_j\otimes e_j\otimes e_\ell\otimes e_\ell
$$

が得られます。残る四脚の番号 $j,\ell$ の係数は

$$
\sum_{i=1}^N U_{ij}U_{i\ell}
=(U^{\mathsf T}U)_{j\ell}.
$$

脚を左上、右上、左下、右下の順に並べ、上側二脚の基底を $e_j\mapsto e_j^*$、$e_\ell\mapsto e_\ell^*$ という可逆線形写像で移します。これで [行列の四脚テンソル](../FFT8/index.md#def-fft8-four-leg-matrix) の基底表示と一致します。価格は局所制限の単調性を両向きに使えば不変です。従って矩形に置かれる行列は

$$
U^{\mathsf T}U=
\begin{pmatrix}I_N&H\\ H&NP\end{pmatrix}
=:K.
$$

[平面価格の積と局所縮約](../FFT7/index.md#thm-fft7-spectral-plane) では使わない地点に一次元脚を追加しても価格は変わりません。二つの三角形の価格の和が縮約後の矩形価格以上なので

$$
\Delta\log_2 R(K)
\le\delta\log_2 V_-(U)+\delta\log_2 V_+(U).
$$

つまり $R(K)\le(V_-(U)V_+(U))^{\delta/\Delta}$ です。

次に $K=D+F$ と分けます。

$$
D=\begin{pmatrix}I_N&0\\0&NP\end{pmatrix},
\qquad F=\begin{pmatrix}0&H\\H&0\end{pmatrix}.
$$

$D$ は $2N$ 個の番号を結ぶ置換行列に非零係数を掛けたものです。右二脚の置換と一脚の可逆対角写像で単位行列へ変換できます。[置換行列の矩形価格](../FFT8/index.md#prop-fft8-permutation-price) より $P_D(L,1)=\Delta\log_2(2N)$、すなわち $R(D)=2N$。

$F$ は右二脚のブロック番号を交換すると $H\oplus H$ です。四地点の直和の加法性と [文字表の矩形価格の飽和](../FFT10/index.md#thm-fft10-character-price) により

$$
R(F)=2\cdot 2^{(L+\sqrt{1+L^2})m/\Delta}
=2\cdot 2^{2\delta m/\Delta}.
$$

$F=K-D$ なので、普通の和の劣加法性と $R(-D)=R(D)$ から

$$
(V_-(U)V_+(U))^{\delta/\Delta}
\ge 2\cdot 2^{2\delta m/\Delta}-2N.
$$

ここで $2\delta-\Delta=\sqrt{1+L^2}-1>0$ なので $a=m(2\delta-\Delta)/\Delta>0$ であり $2^{2\delta m/\Delta}=N2^a$ です。右辺は

$$
2N2^a-2N=2^{2\delta m/\Delta}\,2(1-2^{-a}).
$$

両辺を正の指数 $\Delta/\delta$ で累乗すると

$$
V_-(U)V_+(U)
\ge N^2[2(1-2^{-a})]^{\Delta/\delta}.
$$

一方どちらのリストも列数は $2N$ なので、前節の供給上界は $2N$。他方の値をこの上界で置き換え、$2N^2$ で割ると所望の不等式を得ます。
<!-- proof-end -->

この下界は行列の階数だけでなく、中央から左右へ情報を渡す幾何学的な費用を使っています。

## 4. 小さい高さで定数の差を残す

$m=\log_2 N$ に対し、$L=3/\sqrt m$ を選びます。高さは零に近づきますが、[リストの縮約下界](#prop-fft11-gram-bound) に現れる量 $a$ は零にはなりません。

$$
\begin{aligned}
a&=\frac{m(\sqrt{1+L^2}-1)}{1+L}\\
&=\frac{9}{(1+L)(\sqrt{1+L^2}+1)}
\longrightarrow\frac92,\\
\frac{\Delta}{\delta}
&=\frac{2(1+L)}{L+\sqrt{1+L^2}}\longrightarrow2.
\end{aligned}
$$

有理化したことで $m$ と $L^2$ の積が9になることが見えます。したがって前節の下界の右辺は

$$
\frac{[2(1-2^{-9/2})]^2}{2}
=2(1-2^{-9/2})^2>1.82
$$

へ収束します。最後の厳密な不等式は $2^{9/2}=16\sqrt2>22.6$ から $2^{-9/2}<1/22.6$ を代入して確かめられます。従って十分大きい $N$ では $V_\pm(U)>1.82N$ です。

これは $N$ に関する漸近的な評価であり、小さい $N$ に同じ定数を代入する主張ではありません。$L=c/\sqrt m$ と一般化すると極限は $2(1-2^{-c^2/2})^2$ になります。例えば $c=1$ では約0.172に過ぎません。

## 5. 失った列空間を安く供給する

線形写像 $Q:k^N\to k^b$ を適用して、核に属する方向を失ったとします。ここでいう射影後の評価では、写像の行列表現が正方行列である必要はありません。

$\ker Q$ は $Qv=0$ となるベクトルの空間、$\operatorname{im}Q$ は $Qv$ 全体の空間です。階数は像の次元です。核の基底を全空間の基底へ延長し、追加した基底ベクトルが張る補空間を $C$ とします。任意のベクトルは

$$
v=c+z,\qquad c\in C,\quad z\in\ker Q
$$

と一意に分解できます。$Qv=Qc$ であることと $C\cap\ker Q=\{0\}$ から、制限写像

$$
Q|_C:C\to\operatorname{im}Q
$$

は全単射です。

その逆写像を像の補空間へ零で延長した $E:k^b\to k^N$ を作れます。$I_N$ は全入力空間の恒等写像です。分解したベクトルに作用させると

$$
EQv=c,\qquad (I_N-EQ)v=z.
$$

従って $EQ$ は $C$ への射影、$I_N-EQ$ は核への射影です。

例えば $Q(x,y)=x+y$ では $C=k(1,0)$ を選び、$E(t)=(t,0)$ とすれば $(I-EQ)(x,y)=(-y,y)$ となります。$Q$ 自体が正方行列でなくても、失った成分だけを取り出せます。

$W=(I_N-EQ)U$ とおくと $U=EQU+W$ です。$U$ の左半分が単位行列であるため、$W$ の左半分の列は $(I_N-EQ)e_j$ です。これらは $I_N-EQ$ の像、すなわち $\ker Q$ を張ります。他の列も核に入るので、$\operatorname{im}W=\ker Q$ です。分解と $Q|_C$ の同型により $N=\dim\ker Q+\dim\operatorname{im}Q$ であり、階数は $N-\operatorname{rank}Q$ です。これを小さな次元の [wire（2地点の共有ラベル）](../FFT7/index.md#thm-fft7-spectral-plane) で中央に運びます。

<a id="lem-fft11-low-rank-list"></a>

<!-- formal-statement-start -->
> **補題（低階数リストの供給上界）**
>
> 整数 $N\ge2$ と行列 $W\in k^{n\times 2N}$ を取り、幅1、高さ $L>0$ の三角形の半周長を $\delta$ とする。$\tau=L/2+\sqrt{1/16+L^2/4}$ とおく。$r=\operatorname{rank}W>0$ なら

$$
\delta\log_2 V_-(W)
\le \tau\log_2(2N)+\tfrac14\log_2 r.
$$

> $r=0$ なら $V_-(W)=0$ である。
<!-- formal-statement-end -->

### 証明の見取り図

左辺に近い位置で列番号を供給し、中央へは列番号そのものではなく列空間の座標だけを運びます。階数 $r$ が小さいことを最後のwireの価格に反映できます。

<!-- proof-start -->
### 証明

供給点 $S=(-1/4,0)$ を取ります。$S$ から中央 $O$ への距離は $1/4$、左上下への距離はともに $\sqrt{1/16+L^2/4}$ です。よって $S,A,A'$ の半周長は $\tau$ です。

列空間 $\operatorname{im}W$ の基底を $b_1,\ldots,b_r$ とし、第 $j$ 列を

$$
w_j=\sum_{i=1}^r c_{ij}b_i,\qquad 1\le j\le 2N
$$

と展開します。添字 $i$ は基底の番号を動き、$c_{ij}$ は基底に関する座標です。

$S,A,A'$ で共通の $2N$ 値ラベルを供給し、$S,O$ で独立の $r$ 値ラベルを供給します。供給点の局所線形汎関数は番号の組 $(j,i)$ に $c_{ij}$ を割り当て、中央の局所写像は番号 $i$ を $b_i$ に送ります。

得られるテンソルは

$$
\sum_{j=1}^{2N}\sum_{i=1}^r
c_{ij}b_i\otimes e_j\otimes e_j
=\mathcal D(W).
$$

[平面価格と共有ラベルの複製](../FFT7/index.md#thm-fft7-spectral-plane) により二つの独立な資源の価格を足すと $\tau\log_2(2N)+\tfrac14\log_2 r$ です。$S$ に残る脚は局所縮約して消去し、整合性により一次元脚の追加は価格に影響しません。これが $W$ の三角形価格の上界です。$r=0$ ならすべての列が零であり、値の定義から結論が従います。
<!-- proof-end -->

$L=3/\sqrt m$、$r\le 2^{-100}N$ の場合を考えます。平方根の上界を得るために

$$
(1/4+L^2/2)^2=1/16+L^2/4+L^4/4
$$

を用います。両辺が非負なので $\sqrt{1/16+L^2/4}\le1/4+L^2/2$。さらに $\delta\ge L/2+1/2$ だから

$$
\tau+1/4-\delta\le L^2/2=\frac9{2m}.
$$

$r>0$ なら $\log_2 r\le m-100$ であり、[低階数リストの供給上界](#lem-fft11-low-rank-list) に代入して

$$
\begin{aligned}
\delta\log_2 V_-(W)
&\le \tau(m+1)+(m-100)/4\\
&=\delta m+(\tau+1/4-\delta)m+\tau-25\\
&\le \delta m+9/2+\tau-25.
\end{aligned}
$$

指数に戻すと

$$
\frac{V_-(W)}{N}
\le 2^{(9/2+\tau-25)/\delta}.
$$

$N\to\infty$ で $\delta\to1/2,\tau\to1/4$ なので右辺は $2^{-40.5}$ に収束し、$0.01$ より小さい値です。よって十分大きい $N$ に対して $V_-(W)<0.01N$ です。$r=0$ の場合も値は零なので同じ結論です。

## 6. ほぼ全階数ならリスト値が残る

前節の小さな階数の情報を元のリストから差し引きます。これが原論文 Lemma 3.1 です。

<a id="lem-fft11-projected-list"></a>

<!-- formal-statement-start -->
> **補題（射影後の文字表リストの下界）**
>
> 絶対定数 $N_0\ge2$ が存在し、任意の代数閉体 $k$ と位数 $N\ge N_0$ の有限可換群 $G$ で $N$ が $k$ で可逆なものについて次が成立する。対称非退化双文字による文字表 $H$ と $U=[I_N\ H]$ を取り、幅1、高さ $3/\sqrt{\log_2 N}$ のリスト値を用いる。
>
> $\varepsilon=2^{-100}$、整数 $b\ge1$ とし、線形写像 $Q:k^N\to k^b$ が

$$
\operatorname{rank}Q\ge (1-\varepsilon)N
$$

> を満たすなら

$$
V_-(QU)\ge 1.8N.
$$

<!-- formal-statement-end -->

### 証明の見取り図

元のリストに対する $1.82N$ の下界と、失われた部分に対する $0.01N$ の上界を使います。普通の和の劣加法性と局所制限の単調性がこの二つを結び付けます。

<!-- proof-start -->
### 証明

$\ker Q$ の補空間 $C$ と $E$ を第5節の方法で取り、$W=(I-EQ)U$ とします。すると $\operatorname{rank}W=N-\operatorname{rank}Q\le\varepsilon N$。$U=EQU+W$ に対して

$$
V_-(U)\le V_-(EQU)+V_-(W)
\le V_-(QU)+V_-(W).
$$

第一の不等式は [リストテンソル](#def-fft11-list-tensor) の線形性と [スペクトル点](../FFT7/index.md#thm-fft7-spectral-plane) の劣加法性（第2節）、第二は中央における $E$ の局所制限です。

[リストの縮約下界](#prop-fft11-gram-bound) と第4節の極限から、ある絶対定数 $N_1$ 以上では $V_-(U)>1.82N$ です。[低階数リストの供給上界](#lem-fft11-low-rank-list) と第5節の極限から、ある絶対定数 $N_2$ 以上では $V_-(W)<0.01N$ です。両者の閾値は実変数 $m$ の式だけで定まり、体、群の分解、写像 $Q$ に依存しません。

$N_0=\max(2,N_1,N_2)$ と取ると

$$
V_-(QU)\ge V_-(U)-V_-(W)>1.81N>1.8N.
$$

従って結論が成立します。
<!-- proof-end -->

この結果は階数のごく小さい割合の損失を許します。$N<N_0$ ではこの証明から定数 $1.8$ は保証されません。また $Q=0$ なら値0となり、階数仮定を取り除いた主張は偽です。次講では複数の独立ブロックを混合する写像から、各ブロックごとのこのような写像を取り出します。

## 7. 演習

### Level A

<a id="ex-fft11-a01"></a>

#### FFT11-A01 リストの座標
- Level: A
- ID: FFT11-A01

$U=\begin{pmatrix}1&2&0\\0&1&3\end{pmatrix}$ を有理数成分の行列として $k=\overline{\mathbb Q}$ 上で考える。リストテンソルと、$Q(x,y)=x-y$ を作用させたリストを求めよ。

<!-- solution-start -->
##### 詳細解答

[リストテンソル](#def-fft11-list-tensor) の各列を展開する。

$$
\begin{aligned}
\mathcal D(U)={}&f_1\otimes e_1\otimes e_1\\
&+(2f_1+f_2)\otimes e_2\otimes e_2\\
&+3f_2\otimes e_3\otimes e_3.
\end{aligned}
$$

$Qf_1=1,Qf_2=-1$ なので $QU=(1,1,-3)$。中央だけを変換すると

$$
\mathcal D(QU)=1\otimes e_1\otimes e_1+
1\otimes e_2\otimes e_2-3\otimes e_3\otimes e_3
$$

となる。番号は三つとも保存される。
<!-- solution-end -->

<a id="ex-fft11-a02"></a>

#### FFT11-A02 転置による積
- Level: A
- ID: FFT11-A02

複素数体上で $\omega$ を原始3乗根とし、$H_{ij}=\omega^{ij}$（$0\le i,j\le2$）とする。$H^{\mathsf T}H$ を求めよ。

<!-- solution-start -->
##### 詳細解答

転置では共役しないので成分は $\sum_{g=0}^2\omega^{gi}\omega^{gj}=\sum_{g=0}^2\omega^{g(i+j)}$。$i+j\equiv0\pmod3$ なら3。そうでなければ $z=\omega^{i+j}$ は $z^3=1,z\ne1$ を満たし、$(z-1)(1+z+z^2)=z^3-1=0$ なので和は零。よって

$$
H^{\mathsf T}H=
3\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}.
$$

これは $3I_3$ ではない。$i=1,j=2$ で非零になることが、共役転置との違いである。
<!-- solution-end -->

<a id="ex-fft11-a03"></a>

#### FFT11-A03 半周長と指数
- Level: A
- ID: FFT11-A03

幅1、高さ $L=1$ の場合の $\delta,\Delta$ と $\delta/\Delta$ を求めよ。三角形二つのスペクトル値がそれぞれ4なら縮約後の矩形値の上界はいくらか。

<!-- solution-start -->
##### 詳細解答

$\delta=(1+\sqrt2)/2,\Delta=2$ なので $\delta/\Delta=(1+\sqrt2)/4$。[リストの縮約下界](#prop-fft11-gram-bound) の証明で用いた縮約の価格上界は一般の非零リストの組にも成立する。縮約結果が零なら矩形値は0で、上界を満たす。非零なら価格の和は $\delta\log_2 4+\delta\log_2 4=4\delta$ だから矩形値は

$$
2^{4\delta/\Delta}=2^{1+\sqrt2}
$$

以下である。スペクトル値を直接掛けた16ではなく、半周長で指数を換算する。
<!-- solution-end -->

<a id="ex-fft11-a04"></a>

#### FFT11-A04 核への射影
- Level: A
- ID: FFT11-A04

$Q:k^3\to k^2$ を $Q(x,y,z)=(x+y,z)$ とする。補空間を一つ選んで $E$ と $I-EQ$ を書き、後者の階数を求めよ。

<!-- solution-start -->
##### 詳細解答

$\ker Q=\{(-t,t,0):t\in k\}$。$C=\{(a,0,b):a,b\in k\}$ を取ると $Q|_C(a,0,b)=(a,b)$ なので $E(a,b)=(a,0,b)$。任意の $(x,y,z)$ に対して

$$
(I-EQ)(x,y,z)=(x,y,z)-(x+y,0,z)=(-y,y,0).
$$

像は $(-1,1,0)$ が張る一次元空間であり、階数は1。$N-\operatorname{rank}Q=3-2=1$ と一致する。
<!-- solution-end -->

### Level B

<a id="ex-fft11-b01"></a>

#### FFT11-B01 普通の和と直和
- Level: B
- ID: FFT11-B01

同じ空間のテンソル $X,Y$ のスペクトル値について $\Phi(X-Y)\le\Phi(X)+\Phi(Y)$ を局所制限から示せ。逆向きの下界 $\Phi(X)\ge\Phi(X-Y)-\Phi(Y)$ も導け。普通の和で常に等号になるか。

<!-- solution-start -->
##### 詳細解答

各地点の空間を $E_i$ とする。直和 $X\oplus(-Y)$ は各地点で $E_i\oplus E_i$ を使う。局所写像 $(u,v)\mapsto u+v$ を全地点に適用すれば $X-Y$ になる。[平面価格のスペクトル点](../FFT7/index.md#thm-fft7-spectral-plane) の単調性と加法性から

$$
\Phi(X-Y)\le\Phi(X\oplus(-Y))
=\Phi(X)+\Phi(-Y)=\Phi(X)+\Phi(Y).
$$

最後の等号は一地点で $-1$ を掛ける可逆写像による。両辺から $\Phi(Y)$ を引けば $\Phi(X-Y)-\Phi(Y)\le\Phi(X)$ となる。例えば $X=Y$ が非零なら左辺の値は0、右辺は正なので常に等号にはならない。標数2でも $-Y=Y$ であり結論は同じである。
<!-- solution-end -->

<a id="ex-fft11-b02"></a>

#### FFT11-B02 高さの選び方
- Level: B
- ID: FFT11-B02

固定実数 $c>0$ とし $L=c/\sqrt m$ とする。$a$ と $\Delta/\delta$ の極限を求め、[リストの縮約下界](#prop-fft11-gram-bound) の右辺が極限で1.8を超えるための $c$ の条件を求めよ。

<!-- solution-start -->
##### 詳細解答

$$
a=\frac{m(\sqrt{1+L^2}-1)}{1+L}
=\frac{c^2}{(1+L)(\sqrt{1+L^2}+1)}
\to c^2/2.
$$

$\Delta/\delta=2(1+L)/(L+\sqrt{1+L^2})\to2$ だから下界の極限は $2(1-2^{-c^2/2})^2$。$c>0$ なので括弧は正。1.8を超える条件は

$$
1-2^{-c^2/2}>\sqrt{0.9}
$$

であり、$0<1-\sqrt{0.9}<1$ なので

$$
2^{-c^2/2}<1-\sqrt{0.9},
\qquad -c^2/2<\log_2(1-\sqrt{0.9}).
$$

負の数 $-2$ を掛けて不等号を反転し、$c>0$ で平方根を取ると

$$
c>\sqrt{-2\log_2(1-\sqrt{0.9})}.
$$

右辺は約2.93なので $c=3$ は条件を満たす。射影損失を差し引くにはさらに余裕が必要である。
<!-- solution-end -->

<a id="ex-fft11-b03"></a>

#### FFT11-B03 供給点の一般化
- Level: B
- ID: FFT11-B03

供給点を $S=(-s,0)$、$0<s<1/2$ とする。階数 $r>0$ の $2N$ 列行列に対する三角形価格上界を求め、$s=1/4$ で本文の式に戻ることを示せ。

<!-- solution-start -->
##### 詳細解答

左上下の座標は $(-1/2,\pm L/2)$ なので各距離は $\sqrt{(1/2-s)^2+L^2/4}$。半周長は

$$
\tau_s=L/2+\sqrt{(1/2-s)^2+L^2/4}.
$$

[低階数リストの供給上界](#lem-fft11-low-rank-list) の構成で、三地点の共通ラベルの価格を $\tau_s\log_2(2N)$、中央までのwireを長さ $s$、次元 $r$ に変更する。局所係数 $c_{ij}$ と列空間基底の写像は変更不要なので

$$
\delta\log_2 V_-(W)\le\tau_s\log_2(2N)+s\log_2 r.
$$

$s=1/4$ で $(1/2-s)^2=1/16$、$s\log_2 r=(1/4)\log_2 r$ となり本文と一致する。
<!-- solution-end -->

### Level C

<a id="ex-fft11-c01"></a>

#### FFT11-C01 階数損失と定数の余裕
- Level: C
- ID: FFT11-C01

本文と同じ $L=3/\sqrt m$ を用い、階数条件を $\operatorname{rank}Q\ge(1-2^{-t})N$（固定実数 $t>0$）に変更する。失ったリストの値の上界を求め、$t=40$ でも十分大きな $N$ で $V_-(QU)\ge1.8N$ を導けるか判定せよ。また、有限の小さい $N$ についてこの極限だけで同じ結論が出るか説明せよ。

<!-- solution-start -->
##### 詳細解答

$Q$ の核の補空間を選び、$EQ$ をその補空間への射影とする。$W=(I-EQ)U$ は $\operatorname{rank}W=r=N-\operatorname{rank}Q\le2^{-t}N$ を満たす。$r=0$ なら $V_-(W)=0$。正なら $\log_2 r\le m-t$。

[低階数リストの供給上界](#lem-fft11-low-rank-list) と $\tau+1/4-\delta\le9/(2m)$ から

$$
\begin{aligned}
\delta\log_2 V_-(W)
&\le\tau(m+1)+(m-t)/4\\
&\le\delta m+9/2+\tau-t/4.
\end{aligned}
$$

従って規格化した上界は $2^{(9/2+\tau-t/4)/\delta}$。$\delta\to1/2,\tau\to1/4$ を代入すると上界の極限は $2^{9.5-t/2}$。

$t=40$ なら $2^{-10.5}<0.01$ なので十分大きな $N$ に対して $V_-(W)<0.01N$。一方 [リストの縮約下界](#prop-fft11-gram-bound) の右辺は $2(1-2^{-9/2})^2>1.82$ に収束するので、十分大きな $N$ で $V_-(U)>1.82N$。

$U=EQU+W$ に [スペクトル点](../FFT7/index.md#thm-fft7-spectral-plane) の劣加法性と中央の局所制限を適用すると

$$
V_-(QU)\ge V_-(U)-V_-(W)>1.81N.
$$

よって $t=40$ でも結論の定数1.8は保たれる。ただし必要な $N$ の閾値は元の条件と異なり得る。極限はある閾値以降を保証するのであって、閾値未満で同じ不等式が成立するかは別途調べる必要がある。
<!-- solution-end -->

## 8. 次講への接続

原論文 [The logarithmic exponent of finite Fourier transforms, §3.1](https://mathcommunity.github.io/oai-math-revised/papers/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf#page=11) の Lemma 3.1 を導きました。次講は、複数の変換が一つの低階数補正で混ざっている場合に、各ブロックへの階数損失とリスト値の合計を同時に管理する方法です。
