# AQG44 空間トポロジー・零状態・ER=EPR

## 1. 異なる空間が異なる量子状態になるとは限らない

[AQG40の有限次元の面積分解と熱的重み](../AQG40/index.md#prop-aqg40-area-spectrum) では有限次元の物理 Hilbert 空間を仮定したとき、面積の固有空間ごとに状態を数えました。では境界のデータを固定したまま内部の[ハンドル](../../../幾何系/MORS/MORS8/index.md#def-mors8-handle) によるトポロジーの違いを許すと、物理状態もその個数だけ増えるでしょうか。ハンドル付着は円板の直積を境界の一部に沿って貼る操作です。例えば三次元の指数1では $D^1\times D^2$ を両端の円板に沿って付着します。ここでは最終的な境界データが一致する内部幾何を比較し、個々の付着操作が境界を保つとは仮定しません。

[原論文 §5.4](https://arxiv.org/html/2611.34924v1#S5.SS4) は、内部の貼り合わせ方が違っても状態が線形従属しうることを示すため、重なりの内積を計算します。以下では内積は第一変数に共役線形、第二変数に線形とします。Lorentz計量は $(-+++)$、$c=k_B=1$、$\hbar>0$ です。

## 2. 準備した状態の内積を並べる

例えば二次元の空間に $v_1=(1,0)^T$、$v_2=(0,1)^T$、$v_3=(1,1)^T$ を用意すると、三つの準備は互いに異なりますが、三つ目は最初の二つの和です。準備のラベルの数ではなく、内積で判定できる線形独立な状態の数を求めます。

[AQG30の物理内積と準備空間の等長埋め込み](../AQG30/index.md#prop-aqg30-restriction-embedding) では、準備の重なりを保つことが重要でした。ここでは重なりを各行・各列に準備の番号を割り当てた一つの行列にまとめます。[複素内積の定義](../../../基礎科目/LA/LA5/index.md#def-la5-complex-inner-product) により、$\langle v,w\rangle$ は第1引数の係数を複素共役して外に出し、$\langle v,v\rangle=\|v\|^2$ は $v=0$ のときに限り零となります。上付き $T$ を転置、$\dagger$ を共役転置（正規直交基底における[随伴](../../../基礎科目/LA/LA5/index.md#def-la5-adjoint)）の記号として使います（後の証明で線形写像自体を $T$ と名付けますが、上付き $T$ は転置です）。

<a id="def-aqg44-gram"></a>

<!-- formal-statement-start -->
> **定義（準備状態の Gram 行列）**
> 複素内積空間の有限個のベクトル $v_1,\ldots,v_m$ に対して、$m\times m$ 行列

$$
G_{ij}=\langle v_i,v_j\rangle
$$

> を準備状態の Gram 行列とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg44-gram -->
先の三つのベクトルに標準内積を使います。

**定義の確認**：$m=3$ で全ベクトルは $\mathbb C^2$ に属します。標準正規直交基底の成分を $v_{ai}$（$a=1,2$、$i=1,2,3$）と書けば、基底の内積が $\delta_{ab}$（$a=b$ のとき1、それ以外は0）なので

$$
\langle v_i,v_j\rangle
=\sum_{a,b=1}^2\overline{v_{ai}}v_{bj}\delta_{ab}
=\sum_{a=1}^2\overline{v_{ai}}v_{aj}.
$$

従って $\langle v_1,v_1\rangle=\langle v_2,v_2\rangle=1$、$\langle v_1,v_2\rangle=0$、$\langle v_1,v_3\rangle=\langle v_2,v_3\rangle=1$、$\langle v_3,v_3\rangle=2$ です。残りの成分は $G_{ji}=\overline{G_{ij}}$ で決まります。今回は実成分なので

$$
G=\begin{pmatrix}1&0&1\\0&1&1\\1&1&2\end{pmatrix}
$$

です。行列の第三列は第一列と第二列の和です。係数列 $c=(1,1,-1)^T$ では $Gc=0$ となります。これが状態の零結合を表すのはなぜでしょうか。内積の線形性から

$$
\langle v_1+v_2-v_3,v_1+v_2-v_3\rangle
=\sum_{i,j=1}^3\overline c_i G_{ij}c_j=c^\dagger Gc=0.
$$

内積の正値性により $v_1+v_2-v_3=0$ です。
<!-- definition-example-end -->

一般に $G=G^\dagger$ を満たす行列を Hermitian 行列と呼び、任意の係数列 $c$ について $c^\dagger Gc\ge0$ なら半正定値と呼びます。階数は行列が表す線形写像の像の次元です。$\operatorname{span}$ は指定したベクトルの有限線形結合全体を表します。以下では、例で見た零結合の判定を一般の有限個の準備へ広げます。

<a id="prop-aqg44-gram-rank"></a>

<!-- formal-statement-start -->
> **命題（準備状態の階数と零結合）**
> $d$ 次元複素内積空間 $H$ の $m$ 個のベクトルの Gram 行列を $G$ とする。任意の $c\in\mathbb C^m$ について

$$
c^\dagger Gc=\left\|\sum_{i=1}^m c_i v_i\right\|^2.
$$

> $G$ は半正定値で、$\operatorname{rank}G=\dim\operatorname{span}\{v_i\}\le d$ である。特に $m>d$ なら非零の係数による零結合が存在する。
<!-- formal-statement-end -->

### 証明の見取り図

係数を状態へ送る線形写像を作ります。Gram 行列はその随伴との積なので、零ノルムの係数と零ベクトルへ送られる係数が一致します。

<!-- proof-start -->
### 証明

[準備状態の Gram 行列](#def-aqg44-gram) の定義に従います。$T:\mathbb C^m\to H$ を $Tc=\sum_i c_iv_i$ で定めます。$H$ の正規直交基底を選ぶと $T$ は $d\times m$ 行列で、第 $j$ 列は $v_j$ の成分です。従って

$$
(T^\dagger T)_{ij}=\sum_{a=1}^d\overline{T_{ai}}T_{aj}
=\langle v_i,v_j\rangle.
$$

よって $G=T^\dagger T$ で $c^\dagger Gc=\|Tc\|^2\ge0$ です。$Gc=0$ なら $\|Tc\|^2=0$ から $Tc=0$。逆に $Tc=0$ なら $T^\dagger Tc=0$ です。二つの核の次元は等しいので階数と退化次数の関係より $\operatorname{rank}G=\operatorname{rank}T$。$T$ の像は準備ベクトルの張る空間なのでその次元は $d$ 以下です。$m>d$ なら核の次元 $m-\operatorname{rank}T$ は正となります。
<!-- proof-end -->

準備の形式的な線形結合に半正定値内積だけがある場合も、零ノルムの部分を商に取って物理内積空間を得ます。[AQG30の物理内積と準備空間の等長埋め込み](../AQG30/index.md#prop-aqg30-restriction-embedding) と同じ考え方です。具体的には $\ker G=\{c:Gc=0\}$ を核と呼び、係数空間の $c,c'$ を $c-c'\in\ker G$ のとき同一視します。$n,m\in\ker G$ なら Hermitian 性から $n^\dagger G=(Gn)^\dagger=0$ なので

$$
(c+n)^\dagger G(c'+m)
=c^\dagger Gc'+n^\dagger Gc'+c^\dagger Gm+n^\dagger Gm
=c^\dagger Gc'.
$$

従って内積は代表元に依存しません。半正定値性から $c^\dagger Gc=0$ なら $Gc=0$ であることも確かめます。任意の $z\in\mathbb C^m$ と実数 $t$ に対して

$$
0\le(c+tz)^\dagger G(c+tz)
=2t\operatorname{Re}(z^\dagger Gc)+t^2z^\dagger Gz.
$$

$t$ を正負両側から零に近づけると $\operatorname{Re}(z^\dagger Gc)=0$ です。$z$ を $iz$ に替えれば虚部も零となります。従って任意の $z$ について $z^\dagger Gc=0$、特に $z=Gc$ で $Gc=0$ です。よって商上の内積は正値です。商の次元は $m-\dim\ker G=\operatorname{rank}G$ です。

原論文(5.70)では同じ境界 $\Sigma$ を持つ内部の幾何から $v_i$ を準備し、片方を時間反転して貼った振幅を内積とします。有限次元性と正値性、貼り合わせが物理内積に一致することを使うと上の命題が適用できます。異なるハンドルの準備は振幅を変えても、既に全物理空間を張っている準備集合へ新しい独立方向を必ず増やすわけではありません。これは各トポロジーの振幅が同じという意味ではありません。

## 3. 二つの境界と行列成分

境界が二つある場合、一方ずつ閉じた準備から積状態を作れます。

片方を時間反転した基底として扱うため、右の空間には複素共役 Hilbert 空間 $\overline H$ を用います。$H$ の正規直交基底 $u_i$ に対し、$\overline H$ の基底は $\overline u_i$ です。

複素共役空間では $a\overline u=\overline{\overline a u}$ です。

テンソル積 $\otimes$ は二つの境界の状態を組にした積状態を表します。

共役空間の内積は $\langle\overline v,\overline w\rangle_{\overline H}=\overline{\langle v,w\rangle_H}$ とします。

[積基底と複合系の内積](../../../応用系/QINF/QINF1/index.md#thm-qinf1-product-basis) により積の内積は両側の内積の積なので

$$
\langle u_i\otimes\overline u_j,u_k\otimes\overline u_l\rangle
=\delta_{ik}\delta_{jl}.
$$

従って $u_i\otimes\overline u_j$ は正規直交系になります。

行列 $N$ の成分をこの系の係数として並べると、例えば $N=\operatorname{diag}(1,2)$ に対して $u_1\otimes\overline u_1+2u_2\otimes\overline u_2$ が対応します。ノルムの二乗は $1+4=5$ です。$\operatorname{Tr}$ は行列の対角成分の和（トレース）を表します。$N^\dagger N=\operatorname{diag}(1,4)$ なので $\operatorname{Tr}(N^\dagger N)=5$ と一致します。

このように内積から求めた係数だけで全状態を復元できるかを調べます。物理 Hilbert 空間は正値な内積を備えた完備な空間です。積状態以外の成分があると、係数の二乗和より全ノルムが大きくなる点に注目します。

<a id="prop-aqg44-gluing-factorization"></a>

<!-- formal-statement-start -->
> **命題（貼り合わせ内積による積状態展開）**
> 物理 Hilbert 空間 $K$ に正規直交系 $q_{ij}$（$1\le i,j\le d$）があるとする。準備 $v\in K$ に対して行列 $N_v\in\mathbb C^{d\times d}$ があり、貼り合わせが

$$
\langle q_{ij},v\rangle=(N_v)_{ij},
\qquad
\|v\|^2=\operatorname{Tr}(N_v^\dagger N_v)
$$

> を満たすと仮定する。このとき

$$
v=\sum_{i,j=1}^d(N_v)_{ij}q_{ij}.
$$

> この条件を満たす準備が $K$ を張るなら $K$ は $d^2$ 次元である。
<!-- formal-statement-end -->

### 証明の見取り図

積状態への射影を作り、残差のノルムを計算します。全ノルムが行列成分の二乗和に一致するため、射影の外側には成分が残りません。

<!-- proof-start -->
### 証明

$w=\sum_{ij}(N_v)_{ij}q_{ij}$ と置きます。正規直交性により

$$
\|w\|^2=\sum_{ij}|(N_v)_{ij}|^2.
$$

内積の線形性から $\langle w,v\rangle=\sum_{ij}\overline{(N_v)_{ij}}\langle q_{ij},v\rangle=\|w\|^2$ です。一方、行列積の対角成分は $(N_v^\dagger N_v)_{jj}=\sum_i|(N_v)_{ij}|^2$ なので $\|v\|^2=\|w\|^2$。従って

$$
\|v-w\|^2=\|v\|^2-2\operatorname{Re}\langle w,v\rangle+\|w\|^2=0.
$$

物理 Hilbert 空間では零ノルムのベクトルは零なので $v=w$ です。準備が全空間を張るなら全ベクトルはこの正規直交系の張る空間に属します。系の要素は $d^2$ 個なので次元も $d^2$ です。
<!-- proof-end -->

原論文(5.71)–(5.74)は $q_{ij}$ を二つの独立な境界準備と時間反転の貼り合わせから作り、行列 $N_v$ を連結内部の振幅から得ます。境界源が全行列代数 $B(H)$ を生成して必要な準備が可能であることは、[AQG40の最小射影からの境界生成空間](../AQG40/index.md#prop-aqg40-ground-sector) に接続します。上の命題には二つの内積の一致という別の仮定があるので、単に片方の代数が Type I であるだけでは因数分解は従いません。

無限次元でも可算な正規直交基底と $\operatorname{Tr}(N_v^\dagger N_v)=\sum_{ij}|(N_v)_{ij}|^2<\infty$ を仮定すれば、有限部分和の差のノルム二乗が対応する残りの二乗和となります。その和は零へ向かうため、完備性で極限 $w$ が存在します。各成分の内積は連続であり、上と同じノルム計算が成り立ちます。これは Hilbert–Schmidt 条件（行列成分の絶対値二乗和が有限）を満たす場合です。AdS境界ではエネルギー区間の制限によってこの条件を確かめる必要があります。

反例として $K=\mathbb C^2$、$d=1$、$q_{11}=(1,0)^T$、$v=(1,1)^T$ とすると $\langle q_{11},v\rangle=1$ ですが $\|v\|^2=2\ne1$ です。残差 $(0,1)^T$ は零ではありません。従って積準備との重なりが分かるだけでは展開は証明できません。[BHI15の共有中心による因数分解障害](../../BHI/BHI15/index.md#prop-bhi15-factorization-obstruction) のように、ゲージ制約で左右が独立にならない場合もあります。また [BHI31の固定理論の二境界因数分解](../../BHI/BHI31/index.md#def-bhi31-fixed-factorization) と ensemble 平均での振幅の相関は別問題です。

## 4. 面積固定と左右のエンタングルメント

面積固有空間の次元を $d_A\ge1$ とし、原論文の面積固定準備が $N=c_A U$（$U$ はユニタリ、$G_N,\hbar>0$、$c_A=e^{-A/(8G_N\hbar)}>0$）を与えるとします。左の基底を $Uu_i$、右を $\overline u_i$ に選べば、成分は $c_A\delta_{ij}$ です。[貼り合わせ内積による積状態展開](#prop-aqg44-gluing-factorization) よりノルム二乗は $d_A|c_A|^2$ なので、規格化状態は

$$
|\Psi_A\rangle=\frac{1}{\sqrt{d_A}}\sum_{i=1}^{d_A}
|Uu_i\rangle\otimes|\overline u_i\rangle.
$$

右を観測せず左だけの期待値を求める操作は右の正規直交基底について[部分トレース](../../../応用系/QINF/QINF3/index.md#def-qinf3-partial-trace)を取ることです。純粋状態の[密度行列](../../../応用系/QINF/QINF2/index.md#def-qinf2-ensemble-density) は $\rho=|\Psi_A\rangle\langle\Psi_A|$（$|v\rangle\langle w|$ は $x\mapsto v\langle w,x\rangle$ を表す作用素）なので

$$
\rho=\frac1{d_A}\sum_{i,j}
|Uu_i\rangle\langle Uu_j|\otimes
|\overline u_i\rangle\langle\overline u_j|.
$$

右の作用素のトレースは $\langle\overline u_j,\overline u_i\rangle=\delta_{ji}$ です。従って $i=j$ の項だけが残り、

$$
\rho_L=\frac{1}{d_A}\sum_i |Uu_i\rangle\langle Uu_i|
=\frac{I_{d_A}}{d_A}.
$$

[von Neumann エントロピー](../../../応用系/QINF/QINF17/index.md#def-qinf17-entropy) の定義を自然対数で表すと（単位は nat）、$\rho_L$ の $d_A$ 個の固有値はすべて $1/d_A$ なので

$$
-\operatorname{Tr}(\rho_L\log\rho_L)
=-\sum_{i=1}^{d_A}\frac{1}{d_A}\log\frac{1}{d_A}
=\log d_A.
$$

$d_A=2$ では二つの固有値が $1/2$ で、エントロピーは $\log2$ となります。

この例は連結した内部の振幅を非連結の二境界の相関を持つ量子状態として表せることを示します。ER=EPR は、Einstein–Rosen 橋と量子もつれの関係に関する研究上の提案です。すべてのもつれ状態が滑らかな幾何を持つという一般定理ではありません。

## 5. 熱的な振幅から二点相関を計算する

反射壁で定義された正の逆温度 $\beta_R$ と振動数 $\omega>0$ を使います。原論文の半熱円周の長さは $b=\hbar\beta_R/2$。1モードのエネルギーが $\hbar\omega(n+1/2)$ なら半熱円周の振幅は $e^{-b\omega(n+1/2)}$ です。全係数に共通の $e^{-b\omega/2}$ を規格化で除くと $x=e^{-b\omega}\in(0,1)$ で

$$
|\Psi_x\rangle=\sqrt{1-x^2}\sum_{n=0}^\infty
x^n|n\rangle_L|\overline n\rangle_R.
$$

二乗和は $(1-x^2)\sum_n x^{2n}=1$ なので規格化されています。消滅演算子 $a|n\rangle=\sqrt n|n-1\rangle$（$a|0\rangle=0$）を使います。$a_L=a\otimes I$、$a_R=I\otimes\overline a$ はそれぞれ左・右の因子に作用し、右の $\overline a$ も同じ実係数で粒子数を一つ下げます。従って

$$
a_La_R|\Psi_x\rangle
=\sqrt{1-x^2}\sum_{n=1}^\infty n x^n
|n-1\rangle_L|\overline{n-1}\rangle_R.
$$

二乗ノルムは $(1-x^2)\sum_{n\ge1}n^2x^{2n}<\infty$ なので、この状態は積 $a_La_R$ の定義域にあります。

$$
\langle a_La_R\rangle
=(1-x^2)\sum_{n=1}^\infty n x^{2n-1}
=\frac{x}{1-x^2}
=\frac{1}{2\sinh(b\omega)}.
$$

最初の等式ではブラ側の添字を $m=n-1$ とした項だけが内積に残り、$x^{m+n}=x^{2n-1}$ です。次の等式は $|y|<1$ の幾何級数 $\sum_{n\ge0}y^n=(1-y)^{-1}$ を収束半径内で項別微分し、$y=x^2$ を代入して $x$ を掛けたものです。最後の等式は $x=e^{-b\omega}$ から

$$
\frac{x}{1-x^2}=\frac{1}{e^{b\omega}-e^{-b\omega}}
=\frac{1}{2\sinh(b\omega)}
$$

と変形しています。各側の消滅演算子の平均は零なので、これは連結相関でもあります。これが原論文(5.75)です。

原論文(5.76)では二つの光的生成線の切断のアフィン距離 $u_L,u_R>0$ と周波数 $\nu=b\omega/\pi$ を使います。反射対称な規格化により、両側のモードの位相差は $\nu\log(u_L/u_R)$ です。原論文が用いる近地平線・一つの奇パリティ四重極モードの近似では、せん断の二点関数は

$$
\mathcal G_\sigma(-u_L,u_R)
=-\frac{c_\perp}{u_Lu_R}\int_0^\infty
\frac{\nu\cos(\nu\log(u_L/u_R))}{\sinh(\pi\nu)}d\nu.
$$

$c_\perp$ はモードの規格化から決まる定数です。ここで積分は零近傍で有限、無限遠で指数減衰するので絶対収束します。積分の値を確認します。

実変数 $z$ に対する関数 $F(z)=1/(4\cosh^2(z/2))$ の Fourier 変換は $\widehat F(\nu)=\pi\nu/\sinh(\pi\nu)$（[FOU3のFourier変換](../../../解析系/FOU/FOU3/index.md#def-fou3-fourier-transform) は負の符号の規約ですが、$F$ が偶関数なので正の符号でも値は同じです）です。

例えば複素平面で $e^{i\nu z}F(z)$ を高さ $2\pi i$ の長方形で積分すると、上辺は下辺の逆向きで倍率 $e^{-2\pi\nu}$ です。左右の辺は $|\operatorname{Re}z|\to\infty$ で指数減衰します。

内部の唯一の極 $z=i\pi$ では $F(z)=-1/(z-i\pi)^2+O(1)$ なので留数は $-i\nu e^{-\pi\nu}$。[留数定理](../../../解析系/CA/CA4/index.md#thm-ca4-residue) により $(1-e^{-2\pi\nu})\widehat F(\nu)=2\pi\nu e^{-\pi\nu}$ となります（$\nu=0$ は連続極限、負の値は偶性）。

$F$ は連続で指数減衰し、$\widehat F$ も $\nu=0$ で有限（極限は1）、無限遠で $O(|\nu|e^{-\pi|\nu|})$ です。従って関数と変換が共に可積分なので [Fourier反転定理](../../../解析系/FOU/FOU3/index.md#thm-fou3-inversion) が使え、偶性から

$$
\int_0^\infty\frac{\nu\cos(\nu z)}{\sinh(\pi\nu)}d\nu
=\frac{1}{4\cosh^2(z/2)}.
$$

$z=\log(u_L/u_R)$ では $4\cosh^2(z/2)=(u_L+u_R)^2/(u_Lu_R)$ です。従って $\mathcal G_\sigma=-c_\perp/(u_L+u_R)^2$ となります。左右の切断が一つの生成線の $-u_L$ と $u_R$ にあるときの距離の和が再現されています。

## 6. せん断と面積揺らぎ

[光的Raychaudhuri方程式](../../GR/GR34/index.md#thm-gr34-null-raychaudhuri) の真空・アフィン媒介・回転零の場合は

$$
\frac{d\theta}{du}=-\frac{\theta^2}{2}-\sigma_{AB}\sigma^{AB}
$$

です。ここで $u$ は各生成線に沿うアフィン媒介変数、プライムは切断の生成線ラベルを固定した $d/du$ を表します。

摂動の大きさを $\varepsilon$ とし、背景の膨張とせん断が零、一次の膨張も零とします。従って

$$
\theta=O(\varepsilon^2),\qquad
\sigma_{AB}=\varepsilon\sigma^{(1)}_{AB}+O(\varepsilon^2).
$$

$A^{(2)}$ は $\varepsilon^2$ の係数（階乗を含めない）とします。固定した生成線ラベルで面積要素を微分すると $(dA)'=\theta dA$ です。滑らかな切断で積分と微分を交換できると仮定し、

$$
A''=\int(\theta'+\theta^2)dA
=\int(\theta^2/2-\sigma_{AB}\sigma^{AB})dA.
$$

$\theta^2=O(\varepsilon^4)$ で、せん断の二乗は $\varepsilon^2$ から始まるので、面積要素と添字を上げる計量には背景の値を使えば十分です。従って

$$
(A^{(2)})''=-\int \sigma^{(1)}_{AB}\sigma_{(1)}^{AB}dA_0.
$$

正規化した一つのテンソル調和モード $Y_{AB}$（$\int Y_{AB}Y^{AB}dA_0=1$）に対し $\sigma^{(1)}_{AB}=X(u)Y_{AB}$ と書けば、その二階微分は $-X(u)^2$ となります。量子化後、原論文は自由落下真空に関する正規順序を使います。ここでは二点関数を $\langle X_LX_R\rangle$、二つの演算子の連結相関を $\langle PQ\rangle_c=\langle PQ\rangle-\langle P\rangle\langle Q\rangle$ と書きます。必要なモーメントが存在する零平均の Gaussian 状態で Wick の組合せを数えると、二乗演算子の連結相関は

$$
\langle X_L^2X_R^2\rangle-
\langle X_L^2\rangle\langle X_R^2\rangle
=2\langle X_LX_R\rangle^2.
$$

四つの因子の組合せは、左右それぞれを組にする一通りと、左右を交差させる二通りです。前者は連結相関で引かれます。正規順序による各側の定数の差引きは連結相関に影響しません。左右の演算子が可換で、上の Gaussian 近似が成立する条件での計算です。従って

$$
\langle A_L^{(2)\prime\prime}A_R^{(2)\prime\prime}\rangle_c
=\frac{2c_\perp^2}{(u_L+u_R)^4}.
$$

これは式(5.77)で、近地平線の範囲 $\ell_P\ll u_L,u_R\ll r_h$、選んだモードと半古典 Gaussian 状態に限定されます。二境界の量子相関がこの観測量で連結幾何の距離依存性を再現するという具体例です。任意の状態や全ての幾何観測量についての同値ではありません。

## 7. 演習


<a id="ex-aqg44-a01"></a>

### 演習 AQG44-A1：Gram 行列
- Level: A
- 問題: $v_1=(1,i)^T,v_2=(1,-i)^T$ の Gram 行列を求めよ。

<!-- solution-start -->
**詳細解答。** [準備状態の Gram 行列](#def-aqg44-gram) の定義で $\langle v_1,v_2\rangle=1+(-i)(-i)=0$、各ノルム二乗は2です。$G=2I_2$ で階数2。
<!-- solution-end -->


<a id="ex-aqg44-a02"></a>

### 演習 AQG44-A2：零結合
- Level: A
- 問題: $v_1=(1,0)^T,v_2=(2,0)^T$ の Gram 行列と非零の零結合を求めよ。

<!-- solution-start -->
**詳細解答。** [準備状態の Gram 行列](#def-aqg44-gram) により $G_{11}=1$、$G_{12}=G_{21}=2$、$G_{22}=4$ なので

$$
G=\begin{pmatrix}1&2\\2&4\end{pmatrix},
\qquad G\begin{pmatrix}2\\-1\end{pmatrix}
=\begin{pmatrix}2-2\\4-4\end{pmatrix}=0.
$$

[準備状態の階数と零結合](#prop-aqg44-gram-rank) によりこの係数は零結合を与えます。直接計算でも $2v_1-v_2=0$ です。
<!-- solution-end -->


<a id="ex-aqg44-a03"></a>

### 演習 AQG44-A3：行列のノルム
- Level: A
- 問題: $N=\begin{pmatrix}1&i\\0&2\end{pmatrix}$ の $\operatorname{Tr}(N^\dagger N)$ を求めよ。

<!-- solution-start -->
**詳細解答。** $N^\dagger=\begin{pmatrix}1&0\\-i&2\end{pmatrix}$。積の対角成分は1と $(-i)i+4=5$ なのでトレースは6です。
<!-- solution-end -->


<a id="ex-aqg44-a04"></a>

### 演習 AQG44-A4：固定面積
- Level: A
- 問題: $d_A=4$ の規格化した固定面積状態の左密度行列とエントロピーを求めよ。

<!-- solution-start -->
**詳細解答。** [部分トレース](../../../応用系/QINF/QINF3/index.md#def-qinf3-partial-trace) で右基底の内積が $\delta_{ij}$ なので残る係数は各 $1/4$。$\rho_L=I_4/4$ で $-\sum_{i=1}^4(1/4)\log(1/4)=\log4$ です。
<!-- solution-end -->


<a id="ex-aqg44-b01"></a>

### 演習 AQG44-B1：残差のノルム
- Level: B
- 問題: 正規直交系 $q_{ij}$（$1\le i,j\le2$）に対する重なり行列が $N=\operatorname{diag}(1,2)$、$\|v\|^2=7$ の場合、積状態展開からの残差のノルムを求めよ。

<!-- solution-start -->
**詳細解答。** $w=q_{11}+2q_{22}$ とすると $\|w\|^2=1+4=5$、$\langle w,v\rangle=5$。従って $\|v-w\|^2=7-10+5=2$ で残差は $\sqrt2$。 [貼り合わせ内積による積状態展開](#prop-aqg44-gluing-factorization) の全ノルム条件が不成立です。
<!-- solution-end -->


<a id="ex-aqg44-b02"></a>

### 演習 AQG44-B2：熱的な振動子
- Level: B
- 問題: $x=1/2$ の熱的な二境界状態で左の粒子数の期待値と $\langle a_La_R\rangle$ を求めよ。

<!-- solution-start -->
**詳細解答。** 粒子数の確率は $(1-x^2)x^{2n}$。$\sum_{n\ge1}ny^n=y/(1-y)^2$ に $y=x^2=1/4$ を代入し、平均は $x^2/(1-x^2)=1/3$。両側の消滅演算子では $x/(1-x^2)=(1/2)/(3/4)=2/3$ です。
<!-- solution-end -->


<a id="ex-aqg44-b03"></a>

### 演習 AQG44-B3：距離の相関
- Level: B
- 問題: $u_L=2,u_R=3$ とする。本文の積分の値と、$c_\perp=1$ のせん断相関を求めよ。

<!-- solution-start -->
**詳細解答。** $z=\log(2/3)$。$4\cosh^2(z/2)=2/3+3/2+2=25/6$。積分は $6/25$。前係数は $-1/(2\cdot3)$ なのでせん断相関は $-1/25$ です。
<!-- solution-end -->


<a id="ex-aqg44-c01"></a>

### 演習 AQG44-C1：面積の連結相関
- Level: C
- 問題: 背景と一次の膨張が零、回転零の真空で、規格化された一モードのせん断を $X(u)Y_{AB}$ とする。$\langle X_LX_R\rangle=-c_\perp/(u_L+u_R)^2$ の零平均 Gaussian 状態について二次面積微分の連結相関を導出し、一般の ER=EPR を証明したことにならない理由を述べよ。

<!-- solution-start -->
**詳細解答。** [光的Raychaudhuri方程式](../../GR/GR34/index.md#thm-gr34-null-raychaudhuri) より

$$
A''=\int(\theta'+\theta^2)dA
=\int(\theta^2/2-\sigma_{AB}\sigma^{AB})dA.
$$

本文と同じ摂動パラメータ $\varepsilon$ で

$$
\theta=O(\varepsilon^2),\qquad
\sigma_{AB}=\varepsilon X Y_{AB}+O(\varepsilon^2).
$$

と展開するので、$\theta^2$ は四次以上です。$\varepsilon^2$ の係数を取り出し、モードの規格化を使うと

$$
A^{(2)\prime\prime}
=-\int X^2Y_{AB}Y^{AB}dA_0=-X^2.
$$

二つの負号は積で正です。Wick の三通りの組合せのうち $\langle X_L^2\rangle\langle X_R^2\rangle$ は連結相関の定義で消え、残りは二通りの交差項です。代入して

$$
\langle A_L^{(2)\prime\prime}A_R^{(2)\prime\prime}\rangle_c
=2\langle X_LX_R\rangle^2
=\frac{2c_\perp^2}{(u_L+u_R)^4}.
$$

を得ます。両側で同じ物理内積が貼り合わせから得られること、Gaussian 近似、近地平線、単一モード、真空とアフィン規格化を使用しました。任意の状態や全ての幾何観測量には外挿できません。
<!-- solution-end -->

## 8. 次の講義へ

次講では量子状態から古典解を取り出す停留位相近似と領域間の整合条件を学びます。
