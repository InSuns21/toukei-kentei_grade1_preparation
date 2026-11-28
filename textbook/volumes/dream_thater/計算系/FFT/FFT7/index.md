# FFT7 平面上のテンソル価格と共有ラベルの複製

[二入力線形回路](../FFT5/index.md#def-fft5-binary-linear-circuit)では、係数の大きさを制限しません。そこで次の下界では、数値の絶対値ではなく、行列の添字を置く場所と、その添字がどこまで共有されるかを調べます。遠い場所の間で同じ添字を持つことを「費用」として測れれば、行列の構造を連続的に比較できます。

本講の目標は、原論文 The logarithmic exponent of finite Fourier transforms の Theorem 2.1 を、後の行列評価に適用できる形で理解することです。以後、対数の底は2です。体 $k$ は係数体の代数閉包とし、標数は任意です。代数閉包とは、元の体を含む代数的拡大体で、その上の非定数多項式がすべて根を持つものです。

## 1. 同じテンソルでも脚を置く場所が違う

テンソルの各因子を脚と呼びます。各脚に有限次元の $k$ ベクトル空間が対応し、基底を固定します。例えば、整数 $q\ge1$ と二つの $q$ 次元空間の基底 $(e_a)_{a=1}^q,(f_a)_{a=1}^q$ に対し

$$
E(q)=\sum_{a=1}^q e_a\otimes f_a
$$

は二つの脚を持ち、両脚の添字が一致する成分だけが1です。この[共通ラベルテンソルとwire](../../MMX/MMX8/index.md#def-mmx8-shared-label)を平面の二地点に置きます。脚の配置は点の列であり、点の重複を許します。同じ場所にある脚は一つのテンソル積空間にまとめます。位置は実数の座標であり、テンソル係数は体 $k$ の元なので、両者は別の役割を持ちます。

局所制限とは地点ごとに一つの線形写像を適用することです（[テンソルの制限](../../TSP/TSP4/index.md#def-tsp4-restriction)）。例えば右脚と同じ地点に基底 $g_b$ を持つ別の脚があれば、$f_a\otimes g_b$ を $a=b$ のとき1、それ以外では0へ送る線形汎関数を定められます。これが同じ地点で二つの添字を照合して縮約する操作です。異なる場所の脚を一つの線形写像で自由に混ぜることはできません。

[スペクトル点](../../TSP/TSP11/index.md#def-tsp11-spectral-point)は、局所制限で増加せず、地点ごとの直和と積をそれぞれ通常の加法と乗法に移し、零と単位を0と1に移す評価です。[整合的スペクトル価格系](../../MMX/MMX9/index.md#def-mmx9-compatible)では、地点集合 $S$ ごとに一つのスペクトル点 $\Phi_S$ を選び、二値の共通ラベルの価格を尺度 $\delta(S)$ として、正の直径の場合に非零テンソルの価格を

$$
H(T;\mathbf x)=\delta(S)\log\Phi_S(T)
$$

と定めます。配置が文脈から決まるときは $H(T)$ と略記します。$\mathbf x=(x_i)$ は第 $i$ 脚の位置の列、$S$ の直径は地点間の最大距離です。使わない地点に一次元の脚を付けても価格は同じです。非零テンソルの非零係数を一つ選び、各地点で対応する基底の座標を取り出す線形汎関数を適用すると、その非零スカラーが得られます。一地点でその逆数を掛ければ単位テンソルへの局所制限になるため、$\Phi_S(T)\ge1$ で対数が定義できます。零は $\Phi_S(0)=0$ ですが、本講では実数価格を非零テンソルに限ります。

二地点 $X,Y$ の脚の次元を $p,q$ とし、基底をそれぞれ $e_i,f_j$ とします。二脚テンソルの係数を行列 $M=(m_{ij})\in k^{p\times q}$ に並べます。

$$
T=\sum_{i=1}^p\sum_{j=1}^q m_{ij}e_i\otimes f_j.
$$

この対応で階数を $\Phi_S(T)=\operatorname{rank}M$ とする評価を確かめます。局所写像の行列を $A\in k^{p'\times p}$、$B\in k^{q'\times q}$ とすると、新しい基底 $e'_u,f'_v$ に関して $Ae_i=\sum_u A_{ui}e'_u$、$Bf_j=\sum_v B_{vj}f'_v$ です。従って新しい係数行列 $M'$ は

$$
m'_{uv}=\sum_{i=1}^p\sum_{j=1}^q A_{ui}m_{ij}B_{vj},
\qquad M'=AMB^{\mathsf T}.
$$

ここで $\mathsf T$ は転置であり、共役転置ではありません。階数は左右からの線形写像で増えないので局所制限の単調性が成立します。地点ごとの直和では係数行列がブロック対角となり、その列空間の次元は二つの階数の和です。地点ごとの積では第二のテンソルの係数行列を $N=(n_{ab})$ とすると、積の係数が $m_{ij}n_{ab}$ となるため Kronecker 積になります。階数 $r,s$ の各行列を可逆な行・列操作でそれぞれ $I_r,I_s$ と零のブロックに直せば、積も $I_{rs}$ と零のブロックになり、階数は $rs$ です。零行列と一次元単位の階数は0と1なので、スペクトル点の全条件が成立します。

[平坦化階数によるスペクトル点](../../TSP/TSP11/index.md#thm-tsp11-flattening-spectral-point)のこの例で、距離 $d>0$ の二地点の非零テンソルの価格は

$$
d\log\operatorname{rank}M
$$

となります。実際、階数 $r$ の行列は可逆な行・列操作で $\operatorname{diag}(I_r,0)$ にでき、不要な零成分の削除と復元は局所線形写像です。この対角行列は次元 $r$ のwireなので、任意の平面価格系でも同じ式を得ます。

$E(4)$ の係数行列は四次の単位行列なので、距離3なら価格は6です。

三地点以上でも同一の価格系を作れるかが難問です。単に各方向の切断階数を平均するのでは、直和の加法性を保証できません。

## 2. 平面価格の存在と四つの性質

有限非空点集合 $S$ の凸包（点の凸結合全体）の半周長を考えます。線分では周長を長さの2倍、一点では0と約束します。これから、整合的スペクトル価格系の尺度 $\delta(S)$ がこの半周長に一致することを示します。以下の具体例ではその公式を先取りします。

例えば頂点 $(0,0),(3,0),(0,4)$ の三角形では辺長が3,4,5なので $\delta(S)=6$ です。共通の8値ラベルを三頂点で持つ価格は18ですが、独立の8値ラベルを三辺で共有する価格は36です。

Zariski 閉集合とは、固定されたテンソル空間の係数を変数とする多項式の共通零点集合です。通常の距離による閉集合とは異なります。第3節では価格上界を満たすテンソルの集合がこの意味で閉じていることを証明します。

共同凸とは、同じテンソル $T$ の配置 $\mathbf x=(x_i),\mathbf y=(y_i)$ と実数 $0\le t\le1$ に対し、各脚を $(1-t)x_i+ty_i$ に移したときに

$$
H(T;(1-t)\mathbf x+t\mathbf y)
\le (1-t)H(T;\mathbf x)+tH(T;\mathbf y)
$$

が成り立つ性質です。正斉次とは全位置を非負実数倍すると価格もその倍率で変わる性質です。テンソルの支持とは、固定基底の係数が非零となる添字組の集合です。共有ラベルの複製では、支持上の指定添字が一致するため、その値を持つ脚を追加できます。

<a id="thm-fft7-spectral-plane"></a>

<!-- formal-statement-start -->
> **定理（平面価格と共有ラベルの複製）**
>
> 任意の代数閉体 $k$ 上で、非零テンソル $T$ とその脚の有限個の Euclid 平面上の配置 $\mathbf x$ に実数価格 $H(T;\mathbf x)$ を割り当てる一つの系が存在し、以下を同時に満たす。
>
> （1）全脚が同一点にあるなら価格は0。正の直径を持つ有限地点集合 $S$ ではスペクトル点 $\Phi_S$ が存在する。$\delta(S)$ を $S$ の凸包の半周長（線分では長さ、一点では0）とすると、

$$
H(T;\mathbf x)=\delta(S)\log\Phi_S(T)
$$

> が成立し、使わない地点に一次元の脚を補っても価格は不変である。
>
> （2）非空地点集合 $S$ と整数 $q\ge1$ に対する共通ラベル $\Delta_S(q)=\sum_{a=1}^q\bigotimes_{s\in S}e_a$ の価格は $\delta(S)\log q$ である。特に二地点 $X,Y$ の次元 $q$ のwireの価格は $|X-Y|\log q$ である。同一地点での縮約は局所線形写像である。
>
> （3）固定した非零テンソルの価格は配置について共同凸、正斉次、全脚の同時平行移動で不変である。固定配置と固定有限テンソル空間で、任意の実数 $B$ に対し、価格が $B$ 以下の非零テンソルに零を加えた集合は Zariski 閉集合である。
>
> （4）非零テンソルの $X,Y$ にある二つの指定脚の次元を整数 $q\ge1$ とし、支持上でそれらの基底ラベルが一致するとする。$X=Y$ も許す。そのラベルを $Z$ にもう一脚として複製したテンソルを $T'$ とすると

$$
H(T')-H(T)
\le\frac{|X-Z|+|Y-Z|-|X-Y|}{2}\log q.
$$

<!-- formal-statement-end -->

### 証明の見取り図

この定理は一つのスペクトル点を具体的に書く初等的な構成ではありません。まず companion の平坦空間の存在定理を入力にし、[Hilbert 空間上の合同不変価格](../../MMX/MMX10/index.md#thm-mmx10-congruence)と[平坦空間の共有ラベル公式](../../MMX/MMX9/index.md#thm-mmx9-flat-law)を平面に適用します。複製の増分は凸包の半周長の差になります。閉包性は[第3節の補題](#lem-fft7-price-sublevels)で、有限テンソル空間での多項式とテンソル冪から証明します。

<!-- proof-start -->
### 証明

存在の入力は Euclidean geometry in the asymptotic spectrum of tensors の Theorem 1.2（Existence of spectral flats、[intro.tex](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) の thm:flats）です。任意の体上で任意の正整数次元のスペクトル平坦空間が存在すると主張します。この存在証明はネットワーク圧縮と対角線論法にまたがるため、本講では同定理を入力として使います。証明は同 companion の Parts II, III、特に [descent.tex](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/descent.tex) と [diagonal.tex](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex) にあります。[MMX11](../../MMX/MMX11/index.md) と [MMX12](../../MMX/MMX12/index.md) ではその圧縮への準備を学べます。

この入力を体 $k$ に適用し、[Hilbert 空間上の合同不変価格](../../MMX/MMX10/index.md#thm-mmx10-congruence)で実Hilbert空間を $\mathbb R^2$ に選べば、整合性、wire距離、共同凸性、正斉次性、合同不変性を同じ系で得ます。合同不変性から平行移動不変性が従います。

規格化尺度は[平坦空間の共有ラベル公式](../../MMX/MMX9/index.md#thm-mmx9-flat-law)により Gaussian 正規化平均幅です。平面の場合にこれが半周長になる理由を確認します。

凸多角形 $K$ の単位方向 $u_\theta=(\cos\theta,\sin\theta)$ への射影の幅を $w(\theta)=\max_{z\in K}z\cdot u_\theta-\min_{z\in K}z\cdot u_\theta$ とします。$\theta$ は方向角、$\cdot$ は実平面の内積、$|\cdot|$ は Euclid ノルムです。

辺ベクトルを $v_j$ とすると、境界を一周する間に射影は最小値から最大値へ、さらに最小値へ戻ります。凸性により二つの境界弧で射影は単調なので、

$$
2w(\theta)=\sum_j|v_j\cdot u_\theta|.
$$

辺の方向角を $\alpha_j$ とすれば、$|v_j\cdot u_\theta|=|v_j||\cos(\theta-\alpha_j)|$ です。絶対余弦の周期 $\pi$ にわたる積分は2です。したがって

$$
\int_0^\pi w(\theta)\,d\theta=\sum_j|v_j|.
$$

標準二次元Gaussian（平均0、共分散 $I_2$ の正規分布）を $G=RU$ と分解します。$R=|G|$、$U=u_\theta$ です。$G=0$ は確率0なので方向の未定義は期待値に影響しません。密度 $(2\pi)^{-1}e^{-|g|^2/2}$ に極座標の面積要素 $r\,dr\,d\theta$ を掛けると、$r\ge0$、$0\le\theta<2\pi$ の同時密度は

$$
\frac1{2\pi}re^{-r^2/2}.
$$

これは一様な角度の密度と半径の密度の積なので、方向と半径は独立です。半径 $r$ について、$d(e^{-r^2/2})/dr=-re^{-r^2/2}$ を使って部分積分すると

$$
\mathbb E R=\int_0^\infty r^2e^{-r^2/2}\,dr
=\int_0^\infty e^{-r^2/2}\,dr=\sqrt{\pi/2}.
$$

境界項 $-re^{-r^2/2}$ は0と無限大の両端で0です。支持関数を $s_K(u)=\max_{z\in K}u\cdot z$ とすると $w(\theta)=s_K(u_\theta)+s_K(-u_\theta)$ です。[Gaussian正規化平均幅](../../MMX/MMX9/index.md#def-mmx9-mean-width)の式に代入します。$s_K(ru)=r s_K(u)$（$r\ge0$）と半径・方向の独立性から

$$
\begin{aligned}
W(K)&=\sqrt{2\pi}\,\mathbb E s_K(G)\\
&=\sqrt{2\pi}\sqrt{\pi/2}\frac1{2\pi}
  \int_0^{2\pi}s_K(u_\theta)\,d\theta\\
&=\frac12\int_0^{2\pi}s_K(u_\theta)\,d\theta\\
&=\frac12\int_0^\pi w(\theta)\,d\theta.
\end{aligned}
$$

これは半周長です。線分の場合も射影幅は長さと絶対余弦の積なので積分は長さの2倍です。一点の幅は0です。以上で（1）、（2）の価格公式を得ます。

同一地点にある二つの次元 $q$ の脚の縮約は、その二因子の基底を $e_a,f_b$ として $e_a\otimes f_b\mapsto\mathbf1_{a=b}$ と定め、他の脚には恒等写像を使う線形写像です。ここで $\mathbf1_{a=b}$ は一致なら1、不一致なら0を表す体 $k$ の元です。従って局所制限です。

次に $X\ne Y$、$Z\notin\{X,Y\}$ の場合に[共有ラベルの複製増分](../../MMX/MMX9/index.md#thm-mmx9-copy-increment)を、指定ラベルが一致する地点集合 $\{X,Y\}$ と追加地点 $Z$ に適用します。三地点の半周長から二地点の半周長を引くと

$$
\delta(\{X,Y,Z\})-\delta(\{X,Y\})
=\frac{|X-Z|+|Y-Z|-|X-Y|}{2}.
$$

三点が一直線に並んでも、三距離の和の半分は最遠二点の距離です。$Z=X$ または $Z=Y$ の場合は、その地点の基底上の写像 $e_a\mapsto e_a\otimes e_a$ で複製でき、コピーを捨てる逆向きの局所制限もあるため増分は0です。$X=Y\ne Z$ の場合は、指定脚の一つに対して $X$ から $Z$ への次元 $q$ のwireを追加します。$X$ で指定脚の基底とwireの端を

$$
e_a\otimes f_b\longmapsto\mathbf1_{a=b}e_a
$$

と写せば、元の指定脚を残したまま $Z$ の端に同じ添字 $a$ が残ります。追加したwireの費用は $|X-Z|\log q$ で、表示された上界に一致します。$Z$ が既に別の脚のある地点でも、その地点の既存脚と追加コピーを一つの空間にまとめれば同じ議論が成り立ちます。これで（4）が得られます。（3）の残りの閉包性は[第3節の補題](#lem-fft7-price-sublevels)で示します。
<!-- proof-end -->

存在定理と半周長公式は役割が異なります。前者なしには、各テンソルで都合のよい切断を選ぶだけの評価になり、同じスペクトル点の加法性を後で使えません。

例えば正方形の四頂点を考え、上辺に次元2の横wire $U$、左辺に次元2の縦wire $V$ を置き、未使用頂点には一次元脚を補います。左右を分ける切断と上下を分ける切断の順に、[平坦化階数](../../TSP/TSP11/index.md#thm-tsp11-flattening-spectral-point)は $U$ で $(2,1)$、$V$ で $(1,2)$ です。wire が切断をまたげば係数行列の階数は2、同じ側ならもう一方が一次元なので階数1です。従って二方向の階数の幾何平均による評価は各 $\sqrt2$ です。

しかし地点ごとの直和を取ると、各切断で平坦化はブロック対角となるため階数対は $(2+1,1+2)=(3,3)$ です。幾何平均は3となり、$3\ne2\sqrt2$ なので加法性が破れます。

## 3. 配置の和とテンソルの和を区別する

同じテンソルの二つの配置を $\mathbf x,\mathbf y$ とします。[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)の凸性・正斉次性から

$$
\begin{aligned}
H(T;\mathbf x+\mathbf y)
&=2H(T;(\mathbf x+\mathbf y)/2)\\
&\le H(T;\mathbf x)+H(T;\mathbf y).
\end{aligned}
$$

一方、同じ配置のテンソルの普通の和は、価格そのものの加法ではありません。正の直径を持つ地点集合 $S$ 上の同じ空間に、$m\ge1$ 個のテンソル $T_1,\ldots,T_m$ があるとします。直和の各地点で $m$ 個の空間の元を足す線形写像を選ぶことで、直和から普通の和へ制限できます。したがって[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)を底2で用いると

$$
\Phi_S\left(\sum_{j=1}^m T_j\right)\le\sum_{j=1}^m\Phi_S(T_j).
$$

積に対し[スペクトル点](../../TSP/TSP11/index.md#def-tsp11-spectral-point)は乗法的です。異なる地点集合の積でも、双方に未使用地点の一次元脚を補って共通の地点集合にしてから積を取るため、整合性により価格が加算されます。非零スカラー倍は逆のスカラー倍で戻せる局所制限なので価格不変です。

ここで固定された係数空間において、一つの価格上界が代数的な変形で壊れない理由を示します。テンソルの集合 $\mathcal A$ の Zariski 閉包 $\overline{\mathcal A}$ とは、$\mathcal A$ を含むすべての Zariski 閉集合の共通部分です。従って $\mathcal A$ 上で零になる係数多項式は、閉包上でも零になります。

<a id="lem-fft7-price-sublevels"></a>

<!-- formal-statement-start -->
> **補題（平面価格の閉包上界）**
>
> 代数閉体 $k$ 上で、固定した有限テンソル空間と配置 $\mathbf x$ を考える。正の直径の地点集合 $S$ に対し、整合的スペクトル価格を

$$
H=\delta(S)\log\Phi_S
$$

> とする。$\mathcal A$ をこのテンソル空間の部分集合、$B$ を実数とする。$\mathcal A$ の全非零元の価格が $B$ 以下なら、Zariski 閉包 $\overline{\mathcal A}$ の全非零元も価格が $B$ 以下である。
<!-- formal-statement-end -->

### 証明の見取り図

正整数 $n$ に対する冪 $T^{\otimes n}$（地点ごとに因子をまとめた $n$ 回のテンソル積）の座標は、元の係数の次数 $n$ の斉次多項式です。閉包の元の冪を、元の集合の冪の線形結合として表せます。その項数は $n$ の多項式で抑えられるため、価格を $n$ で割ると余分な費用が消えます。

<!-- proof-start -->
### 証明

テンソル空間の次元を $D\ge1$ とし、基底を $b_1,\ldots,b_D$ とします。正整数 $n$ に対し $U^{\otimes n}$ は、各地点で対応する脚をまとめた $n$ 回のテンソル積です。$U=\sum_{i=1}^D u_i b_i$ を展開すると、各項は $u_{i_1}\cdots u_{i_n}$ と基底テンソルの積です。各 $i_\ell$ は $1,\ldots,D$ を動き、$\alpha_j$ をその列で $j$ が現れる回数とします。$|\alpha|=\sum_{j=1}^D\alpha_j$、$u^\alpha=\prod_{j=1}^D u_j^{\alpha_j}$（指数0の因子は1）と書きます。同じ指数ベクトル $\alpha=(\alpha_1,\ldots,\alpha_D)$ を持つ項をまとめて

$$
U^{\otimes n}=\sum_{|\alpha|=n}u^\alpha c_\alpha
$$

と書けます。$c_\alpha$ は $U$ に依存しないテンソルで、標数によらず展開で定まります。非負整数解 $|\alpha|=n$ は仕切りを置く数え上げから

$$
L_n=\binom{n+D-1}{D-1}
$$

個あります。よって $\mathcal A$ の元の冪が張る線形空間 $V_n$ の次元は高々 $L_n$ です。

$V_n$ 上で消える任意の線形汎関数 $\lambda$ に対し、$U\mapsto\lambda(U^{\otimes n})$ は多項式であり $\mathcal A$ 上で零です。

閉包の定義より、その多項式は $\overline{\mathcal A}$（$\mathcal A$ を含む最小の Zariski 閉集合）上でも零です。

従って閉包の元 $T$ の冪は $V_n$ を消すすべての線形汎関数の核に入ります。この核の共通部分は $V_n$ です。

実際 $V_n$ の基底を全空間の基底へ延長すれば、追加基底の座標を取り出す汎関数が $V_n$ 以外の成分を検出します。

よって $T^{\otimes n}$ は高々 $L_n$ 個の非零元 $U_j\in\mathcal A$ の冪の線形結合として書けます。すなわち $T^{\otimes n}=\sum_{j=1}^{m}c_j U_j^{\otimes n}$（$m\le L_n$、$c_j\in k\setminus\{0\}$）です。零係数の項は除きました。[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)とスカラー倍の不変性により、各項の評価は $\Phi_S(U_j)^n\le2^{nB/\delta(S)}$ です。従って

$$
\Phi_S(T)^n=\Phi_S(T^{\otimes n})
\le L_n\,2^{nB/\delta(S)}.
$$

$T\ne0$ ならスペクトル評価は正です。底2の対数を取り、$\delta(S)/n$ を掛けて

$$
H(T)\le B+\frac{\delta(S)}n\log L_n.
$$

$D$ は固定です。二項係数の積表示から $1\le L_n\le(n+D)^{D-1}$ であり、

$$
0\le\frac{\log L_n}{n}
\le (D-1)\frac{\log(n+D)}n\longrightarrow0
\qquad(n\to\infty).
$$

従って $H(T)\le B$ を得ます。

全脚が一地点にあるときは非零価格がすべて0なので、価格上界集合に零を加えた集合は全空間または $\{0\}$ であり閉じています。正の直径の場合はこの補題を価格上界集合自身に適用すれば、定理（3）の閉包性が従います。
<!-- proof-end -->

## 4. 途中にラベルを取り出し、係数だけを変える

複製した脚を捨てるには、コピーした基底のすべてを1に送る線形汎関数を適用します。この操作は元のテンソルを正確に復元するので、価格増分は非負です。$Z$ が線分 $XY$ 上なら距離の和は $|X-Y|$ に等しく、複製の価格増分は0です。

<a id="prop-fft7-common-site-weighting"></a>

<!-- formal-statement-start -->
> **命題（交点での共通ラベル重み付け）**
>
> 定理の平面価格を用いる。非零テンソル $T$ に $m\ge1$ 個の指定ラベルがあり、各ラベル $a_j$（$1\le j\le m$）は $1,\ldots,q_j$（整数 $q_j\ge1$）を動き、支持上で二つの指定脚の添字が一致しているとする。それぞれの二地点を結ぶ線分が共通点 $O$ を持つとする。
>
> 各係数に指定ラベルの任意の関数 $f(a_1,\ldots,a_m)$（値は $k$）を掛けたテンソルを $U$ とする。$U\ne0$ なら

$$
H(U)\le H(T).
$$

> $f$ が $T$ の非零成分のすべてで非零なら等号が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)により各ラベルを交点へ無料で複製し、交点で一つの線形汎関数を適用します。元の非零係数が消えない場合は逆数 $1/f$ による重み付けで元に戻せます。

<!-- proof-start -->
### 証明

各ラベル $a_j$ の二脚を置いた端点を $X_j,Y_j$ とします。$O$ はその線分上なので

$$
|X_j-O|+|Y_j-O|-|X_j-Y_j|=0.
$$

[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)を順に適用すれば、各追加コピーの価格増分は0です。別のラベルを追加しても、まだ複製していない二脚の添字一致条件は保たれています。

$O$ でコピー脚をまとめ、その基底に対し

$$
e_{a_1}\otimes\cdots\otimes e_{a_m}
\longmapsto f(a_1,\ldots,a_m)
$$

と定めた線形汎関数を適用します。これは同地点での局所制限なので価格を増やしません。係数は指定した関数の値だけを掛けられ、コピー脚が消えるため、得るテンソルは $U$ です。

すべての非零成分で $f\ne0$ なら $U$ と $T$ の非零成分の添字集合は一致します。

同じラベルの一致条件も残るため、$U$ に対して同じ操作を $1/f$ で行えます。使用されない添字組で $f=0$ ならそこでは任意の値を定めれば十分です。

$T$ が復元されて $H(T)\le H(U)$ を得るので、両不等式から等号です。
<!-- proof-end -->

例えば $X=(-1,0),Y=(1,0),P=(0,-1),Q=(0,1)$ とし、それぞれを二本の独立したwireの端点とします。共に次元2なら[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)のwire公式と[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)から価格は $2+2=4$ です。

交点 $(0,0)$ で $f(1,1)=2$、残りを1として掛けると、標数2以外の体では全成分が非零のままで価格4です。標数2では最初の成分が消えるので、[交点での共通ラベル重み付け](#prop-fft7-common-site-weighting)の等号を得た逆操作は使えません。

さらに脚を動かすときは、次元 $q$ のwireを新旧の点に置き、旧点側を縮約します。[wire距離と脚の輸送](../../MMX/MMX8/index.md#thm-mmx8-wire-distance)を底2に換算すると、移動前後の価格差の絶対値は移動距離と $\log q$ の積以下です。第 $i$ 脚の次元を $q_i$、移動前後の位置を $x_i,y_i$ とします。各脚を一つずつ移動します。全体の価格差は各移動の価格差を足したものなので、その絶対値は各価格差の絶対値の和以下です。従って

$$
|H(T;\mathbf x)-H(T;\mathbf y)|
\le \sum_i |x_i-y_i|\log q_i.
$$

この評価は配置の連続性を保証します。配置を変えてから脚をまとめる場合にも使えます。

## 5. 原論文の入力との対応

FFT原論文の [geometry.tex](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex)（Theorem 2.1、geo:spectrum）と、同日 companion の対応をまとめます。

| FFT Theorem 2.1 | companion の入力 | 本講での使用 |
| --- | --- | --- |
| （1）整合性と半周長 | [intro.tex](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) thm:main と thm:flats、[ew.tex](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex) thm:flatlaw | 平面への特殊化、平均幅の積分 |
| （2）共通ラベルと縮約 | 同 thm:main と [prices.tex](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex) sec:spectra | wire価格と基底での局所写像 |
| （3）凸性・斉次性・移動不変・閉包 | 同 prices.tex prop:joint-convexity, lem:spectral-closure、[hilbert.tex](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex) | 配置の劣加法性、固定空間での冪による閉包上界 |
| （4）複製 | 同 ew.tex lem:submod | 三角形の半周長差、交点の重み付け |

価格は実数ですがテンソル係数に絶対値や順序を仮定していません。このため標数が正の体でも使えます。ただし有限群上の変換の可逆性には、群の位数が係数体で可逆であるという[有限可換群の文字の直交性と反転](../FFT2/index.md#thm-fft2-group-inversion)の条件が別に必要です。

## 6. 演習

### Level A

<a id="ex-fft7-a01"></a>

#### FFT7-A01 三角形の共通ラベル
- Level: A
- ID: FFT7-A01

頂点 $(0,0),(6,0),(0,8)$ で16値の共通ラベルを持つテンソルの価格と、各辺に独立した16値wireを置く場合の価格を求めよ。

<!-- solution-start -->
##### 詳細解答

辺長は6,8,$\sqrt{6^2+8^2}=10$ です。半周長は12、$\log16=4$ です。

[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)より共通ラベルの価格は $12\cdot4=48$。独立のwireは地点ごとの積で結合するので、[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)の乗法性により価格を足して $(6+8+10)4=96$ です。
<!-- solution-end -->

<a id="ex-fft7-a02"></a>

#### FFT7-A02 同じラベルをコピーする場所
- Level: A
- ID: FFT7-A02

$X=(0,0),Y=(6,0)$ の二地点で同じ8値のラベルを持つ非零テンソルがある。$Z=(3,4)$ と $Z'=(2,0)$ にそれぞれ一脚を追加する場合の増分上界を求めよ（別々の操作とする）。

<!-- solution-start -->
##### 詳細解答

$Z$ と両端の距離は $\sqrt{3^2+4^2}=5$ です。[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)の増分上界に $q=8$ を代入すると

$$
\frac{5+5-6}{2}\cdot3=6.
$$

$Z'$ までの距離は2と4なので増分上界は $(2+4-6)3/2=0$ です。追加脚を捨てて元に戻せるので増分は非負であり、後者は正確に0です。
<!-- solution-end -->

<a id="ex-fft7-a03"></a>

#### FFT7-A03 二本のwireの縮約
- Level: A
- ID: FFT7-A03

次元4のwireを $X=(0,0),O=(1,0)$ の間と $O,Y=(1,2)$ の間に置く。$O$ で一致する添字だけを残して縮約すると何が得られるか。供給価格と出力価格を比較せよ。

<!-- solution-start -->
##### 詳細解答

第一のwireの基底を $e_a,f_a$、第二のwireの基底を $g_b,h_b$ とします。$a,b$ は独立に1から4まで動き、積は

$$
\sum_{a=1}^4\sum_{b=1}^4e_a\otimes f_a\otimes g_b\otimes h_b
$$

です。$O$ の線形汎関数 $f_a\otimes g_b\mapsto\mathbf1_{a=b}$ により $\sum_a e_a\otimes h_a$ が残ります。

[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)の積の加法性から、供給価格は $(1+2)\log4=6$ です。[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)による出力価格は

$$
2\sqrt{1^2+2^2}=2\sqrt5\le6
$$

なので局所制限の単調性と整合します。
<!-- solution-end -->

<a id="ex-fft7-a04"></a>

#### FFT7-A04 配置と価格の斉次性
- Level: A
- ID: FFT7-A04

ある非零テンソルの二配置 $\mathbf x,\mathbf y$ の価格がそれぞれ6,10とする。配置 $(3\mathbf x+\mathbf y)/4$ と $2\mathbf x+\mathbf y$ の価格上界を求めよ。

<!-- solution-start -->
##### 詳細解答

[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)の共同凸性で最初の上界は $3\cdot6/4+10/4=7$ です。後者は $3(2\mathbf x+\mathbf y)/3$ と書けるので、凸性と正斉次性から

$$
H(T;2\mathbf x+\mathbf y)
\le3(2\cdot6/3+10/3)=22.
$$

これは配置の和であってテンソルの普通の和ではありません。
<!-- solution-end -->

### Level B

<a id="ex-fft7-b01"></a>

#### FFT7-B01 普通の和と直和の価格
- Level: B
- ID: FFT7-B01

固定地点集合の半周長が3で、同じ空間にある二つの非零テンソルの価格が3,6だとする。非零の普通の和の価格上界と、積の正確な価格を求めよ。なぜ価格の和を普通の和の一般上界として採用できないか、二つとも価格0の独立な二地点テンソルで反例を作れ。

<!-- solution-start -->
##### 詳細解答

$\Phi_S(U)=2^{3/3}=2$、$\Phi_S(V)=2^{6/3}=4$ です。

[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)により普通の和では $\Phi_S(U+V)\le6$ なので価格は $3\log6$ 以下。

積では[スペクトル点の乗法性](../../TSP/TSP11/index.md#def-tsp11-spectral-point)により評価が $2\cdot4=8$ で、価格は $3\log8=9$ です。

距離3の二地点に二次元空間を置き、$U=e_1\otimes f_1$、$V=e_2\otimes f_2$ とすると、それぞれ係数行列の階数は1です。[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)の二地点のwire公式と行・列操作による階数判定（第1節）から価格はともに0ですが、和の行列は二次単位行列なので階数2、価格3です。従って一般に $H(U+V)\le H(U)+H(V)$ は成立しません。
<!-- solution-end -->

<a id="ex-fft7-b02"></a>

#### FFT7-B02 閉包における項数
- Level: B
- ID: FFT7-B02

固定テンソル空間の次元を3、半周長を4とする。全非零元の価格が5以下の集合の閉包から非零の $T$ を選ぶ。冪次数 $n=4$ のときの項数と価格上界を計算し、$n\to\infty$ の結論を求めよ。

<!-- solution-start -->
##### 詳細解答

[平面価格の閉包上界](#lem-fft7-price-sublevels)の項数は

$$
L_n=\binom{n+2}{2}=\frac{(n+1)(n+2)}2.
$$

$n=4$ なら $L_4=15$ です。冪を15項以内の線形結合にし、各項のスペクトル評価を $2^{4\cdot5/4}=32$ 以下とすると $\Phi_S(T)^4\le480$ です。価格は $H(T)=4\log\Phi_S(T)$ なので $H(T)\le\log480=5+\log15$ です。

一般の $n$ では $H(T)\le5+4\log L_n/n$ となります。$L_n$ は二次式で $\log L_n/n\to0$ なので最終上界は5です。標数に依存する割り算で冪の係数を復元したわけではなく、係数多項式の個数だけを使っています。
<!-- solution-end -->

<a id="ex-fft7-b03"></a>

#### FFT7-B03 脚の輸送と局所的な複製
- Level: B
- ID: FFT7-B03

次元4と8の二脚を持つ非零テンソルの配置を、それぞれ距離 $1/2$ と $2/3$ だけ変えた。価格差の上界を求めよ。次に同じ8値ラベルを二地点で共有しているテンソルについて、その線分上にコピーを置く場合と、次元8の独立wireを長さ1だけ追加する場合を比較せよ。

<!-- solution-start -->
##### 詳細解答

[wire距離と脚の輸送](../../MMX/MMX8/index.md#thm-mmx8-wire-distance)の底2での評価を各脚に適用し、三角不等式で足すと

$$
|H(T;\mathbf x)-H(T;\mathbf y)|
\le\tfrac12\log4+\tfrac23\log8=3.
$$

一方、共有ラベルのコピーでは[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)の三距離の差が0です。捨てる操作も局所制限なので増分は0。独立wireは[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)の積の乗法性を用いるため正確に $1\log8=3$ を追加します。同じ幅の脚でも、新しい独立な添字を供給することと既存ラベルをコピーすることは異なります。
<!-- solution-end -->

### Level C

<a id="ex-fft7-c01"></a>

#### FFT7-C01 交差するラベルと係数の零
- Level: C
- ID: FFT7-C01

点 $(-3,0),(3,0)$ に次元4のwireを、$(0,-2),(0,2)$ に次元8の独立wireを置く。積の価格を求めよ。すべての $4\cdot8$ 個のラベル組に非零の重みを掛けると価格が変わらないことを示し、重みが零を含む場合には厳密に価格が下がり得る例を作れ。

<!-- solution-start -->
##### 詳細解答

二本の距離は6と4です。[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)のwire公式と[スペクトル価格の演算則](../../MMX/MMX8/index.md#prop-mmx8-price-rules)の積の加法性により、各wireの価格を足すと

$$
H(T)=6\log4+4\log8=12+12=24.
$$

交点は原点で、第一の二端点から原点までの距離の和は $3+3=6$、第二では $2+2=4$ です。

従って[平面価格と共有ラベルの複製](#thm-fft7-spectral-plane)で二ラベルを原点へ順に無料でコピーできます。

原点の空間は次元 $4\cdot8=32$ です。ラベル $a,b$ に対応する基底を $f(a,b)$ に送る線形汎関数を定め、コピーした脚を縮約します。

これで $H(U)\le24$ です。全重みが非零なら、同じ位置で $1/f(a,b)$ の係数を掛ける操作で元に戻ります。[交点での共通ラベル重み付け](#prop-fft7-common-site-weighting)により $H(U)=24$ となります。

一方 $f(1,1)=1$ とし、それ以外を0にすると、出力は四地点の単純テンソル $e_1\otimes e_1\otimes e_1\otimes e_1$（各因子は対応する脚の基底）です。これは全地点の一次元単位テンソルに局所制限で移せ、逆向きにも各地点で基底ベクトルを送れば復元できます。[スペクトル点](../../TSP/TSP11/index.md#def-tsp11-spectral-point)の単調性と単位の正規化から評価は1、価格は0です。零重みでは非零成分を復元できないため、等号を示す逆操作が失われます。
<!-- solution-end -->

## 7. 次講への接続

次講は、行列の行ラベルと列ラベルをそれぞれ二回ずつ持つ四脚テンソルを矩形の四隅に置きます。脚の輸送で矩形を潰したときの階数と非零成分数を読み、三角形の共通ラベル価格を使って任意の矩形での上界を導きます。
