# FFT22 一括Fourier変換の詰め込みと再帰による対数指数の上界

[前提講座 FFT21](../FFT21/index.md) では複数のクエリの部分変換を共有した。本講の問いは、その節約を一つの大きな有限Fourier変換の中で何度も再利用できるか、である。

素数 $\ell$ を固定し、複素 [原始 $\ell$ 乗根](../FFT1/index.md#def-fft1-primitive-root) $\zeta=\exp(2\pi i/\ell)$ と係数環 $R_\ell=\mathbb Z[1/\ell,\zeta]$ を取る。係数環は整数、$1/\ell$、$\zeta$ から加減乗算で生成される複素数の部分環である。

住所の各桁は有限体 $\mathbb F_\ell=\mathbb Z/\ell\mathbb Z$ の元であり、配列の値は $R_\ell$ の元である。指数は有限体の元の整数代表を用いる。$\zeta^\ell=1$ なので代表によらない。行（出力桁）を $x$、列（入力桁）を $y$ とする一桁の行列を

$$
D_\ell=(\zeta^{xy})_{x,y\in\mathbb F_\ell}
$$

と置く。[文字表のKronecker積表示](../FFT2/index.md#thm-fft2-character-table-product) と同じ正符号の約束で、$D_\ell^{\otimes k}$ は $k$ 個の因子のKronecker積を表す。住所 $a,u\in\mathbb F_\ell^k$ に対して $a\cdot u=\sum_{i=1}^k a_i u_i$ と書く（複素共役は取らない）。行列の成分は

$$
(D_\ell^{\otimes k})_{a,u}
=\prod_{i=1}^k\zeta^{a_i u_i}
=\zeta^{a\cdot u}.
$$

$k=0$ の場合は空積を1とし、一要素の恒等変換とする。$k$ 桁の入力は $\ell^k$ 個であり、通常は各桁に一桁変換を施すので $O_\ell(k\ell^k)$ 演算を使う（$k\ge1$）。本講では任意の固定 $\alpha>1/2$ に対し、これを $O_{\ell,\alpha}(\ell^k(1+k)^\alpha)$ に改善する。

## 1. 固定サイズの一括処理で厳密な節約を作る

住所を $A$ 本の軸に分け、各軸を $f$ 桁とする。一行は $\ell^{Af}$ 個の値を持つ。一括処理（batch）では、同じ形の独立な入力行をまとめて変換する。独立とは値を任意に指定できることで、確率的な仮定ではない。

長さ $\ell^f$ の変換 $D_\ell^{\otimes f}$ を、他の $A-1$ 軸を固定した全ての部分配列に適用する操作を、軸変換一回の呼出しとして数える。行番号と動かす軸を指定するごとに一回と数える。

線形プログラムでは配列の値を固定係数の線形結合で更新し、住所（配列内の位置を指定する整数）の計算や置換は入力値によらない。ここでの線形性は体上に限らず、[共通スペクトル座標を持つクエリ系の導入](../FFT14/index.md#def-fft14-query-system) と同じ可換環上の線形性である。住所語は住所を格納する固定長の整数語を指す。例えば $\ell=2,A=3,f=2$ では、一行64個を16個の長さ4の部分配列へ分ける。一回の呼出しは16個の4点変換であり、64点変換を16回行うのではない。

<a id="thm-fft22-finite-saving"></a>

<!-- formal-statement-start -->
> **定理（固定幅一括処理の厳密な呼出し節約）**
>
> 素数 $\ell$、実数 $\theta>1/2$、$\zeta=\exp(2\pi i/\ell)$、$R_\ell=\mathbb Z[1/\ell,\zeta]$ とし、$D_\ell=(\zeta^{xy})_{x,y\in\mathbb F_\ell}$ とする。正整数 $A\ge2,W,\sigma$ が存在し、任意の整数 $f\ge1$ について $W$ 本の長さ $\ell^{Af}$ の独立な入力にそれぞれ $D_\ell^{\otimes Af}$ を作用させる線形プログラムを構成できる。
> 係数は $R_\ell$ に属し、呼出しは一行の $A$ 軸のうち一軸に $D_\ell^{\otimes f}$ を作用させる操作とする。その回数は高々 $\sigma$ である。さらに

$$
\frac{\sigma}{W}<A^\theta.
$$

> 呼出し以外の環演算と住所計算は $O_{\ell,\theta}(\ell^{Af})$ である。住所は $O(1+Af)$ ビットの語で表し、語上の算術・比較・参照・桁抽出を単位費用とする。
<!-- formal-statement-end -->

証明の鍵は、[専用・補助軸クエリ](../FFT20/index.md#def-fft20-address-query) の個数 $m$ を先に十分大きく選んで固定することにある。クエリは共通のFourier座標で対角になる線形写像である。$f$ を増やしても行数や補助方向の次元は増えない（各行の長さは増える）。

<!-- proof-start -->
### 証明

$0<\delta<\min(1,\theta-1/2)$ を選ぶ。整数 $L\ge\ell$ を大きくし、$t=\lfloor L/\ell\rfloor$ として

$$
\gamma=\frac{\ell-1}{L-t}<\delta
$$

とする。$L-t\ge L(1-1/\ell)$ なのでこの選択は可能である。$m\ge2$ は $m\equiv1\pmod\ell$ を満たす整数とし、

$$
q=2^{\lceil\log_2(m)/(L-t)\rceil}
$$

と定める。これにより $m^{1/(L-t)}\le q<2m^{1/(L-t)}$ である。特に $q\ge2$ で、$m q^{-(L-t)}\le1$ となる。

[ラベル方向の双線形形式](../FFT21/index.md#thm-fft21-label-pairing) に $\ell,L,q$ を代入する。$\mathcal V=\{0,\ldots,q-1\}^L$ を行のラベル集合とし、$\Delta(v,w)$ を二語の異なる位置数とする。有限体上の行列 $\Gamma_{vw}=1-\Delta(v,w)^{\ell-1}$ の階数 $D$ が方向空間の次元である。そこで

$$
1\le D\le\sum_{j=0}^{\ell-1}\binom Lj q^j
\le 2^Lq^{\ell-1}
=O_{\ell,L}(m^\gamma).
$$

ここで $q\ge1$ なので各 $q^j$ を $q^{\ell-1}$ で上から抑えた。$\gamma<1$ より $D/m\to0$。軸数 $A=2(m+D-1)$ は $A/m\to2$ を満たす。

各ラベルで [専用・補助軸クエリ](../FFT20/index.md#def-fft20-address-query) を $m$ 個、補助軸を片側 $D-1$ 本として作る。片側の軸数と全軸数は

$$
d=m+D-1,\qquad A=2d
$$

となる。共通座標変換と、対角位相行列 $M_j$ による各クエリの表示は

$$
\mathcal S=D_\ell^{\otimes Af},\qquad
Q_j=\mathcal S^{-1}M_j\mathcal S
$$

である。位相は $\ell$ 乗根なので [共通スペクトル座標を持つクエリ系](../FFT14/index.md#def-fft14-query-system) の条件を満たす。

[同時スペクトル修復](../FFT19/index.md#thm-fft19-simultaneous-repair) をこの系に適用する。各ラベルの一括幅 $R$ と [素数冪の有限自由円分拡大](../FFT16/index.md#def-fft16-cyclotomic-extension)（元の環上の固定有限基底で各元を一意に表せる環拡大）は $\ell,m$ にだけ依存する。行番号の固定係数行列とクエリの冪の線形結合を一段とする [クエリの行列ペンシル](../FFT16/index.md#def-fft16-pencil) の段数は $O_\ell(\sqrt{m\log_2(2m)})$ である。

修復が使う全配列の順逆変換数は各ラベルで高々 $4s_{\rm rep}$ 回、$s_{\rm rep}\le R/(2m^3)$ である。したがって全 $Rq^L$ 行で割った平均は

$$
\frac{4s_{\rm rep}q^L}{Rq^L}
\le 2m^{-3}.
$$

ここで $s_{\rm rep}$ は修復の行数を表し、第2節の残余桁数 $s$ とは異なる。

[ペンシル一段の軸変換呼出し数](../FFT21/index.md#thm-fft21-pencil-cost) では $q$ が2の冪であること、$L\ge\ell$、上記のラベル方向とクエリ配置を使う。これらを満たし、$m q^{-(L-t)}\le1$ なので、一段の平均呼出し数は

$$
O_{\ell,L}\bigl(m^\gamma((1+\log_2 q)^L+1)\bigr)
=O_{\ell,L,\theta}(m^\delta).
$$

最後の評価を確かめる。$\log_2 q<1+\log_2(m)/(L-t)$ なので対数因子は $O_L((1+\ln m)^L)$ である。$x=\ln m$ とし、$c=\delta-\gamma>0$ とすると、$(1+x)^L e^{-cx}\to0$ となる。例えば $e^{cx}\ge (cx)^{L+1}/(L+1)!$ から、$x\ge1$ では比が $O(1/x)$ になる。

順逆の全配列変換は各々 $A$ 回の軸変換へ分けられる。逆向きは [有限可換群の文字の直交性と反転](../FFT2/index.md#thm-fft2-group-inversion) の有限和を $R_\ell$ で計算して得られる。$a,b\in\mathbb F_\ell^f$ に対して

$$
\sum_{z\in\mathbb F_\ell^f}\zeta^{(a-b)\cdot z}
=\prod_{i=1}^f\sum_{z_i\in\mathbb F_\ell}\zeta^{(a_i-b_i)z_i}
=\ell^f 1_{a=b}.
$$

従って逆行列は成分 $\ell^{-f}\zeta^{-a\cdot b}$ を持つ。周波数の符号反転と $\ell^{-f}$ 倍で順変換から得られるので、別種の再帰呼出しは不要である。以上より全段の平均呼出し数は

$$
O_{\ell,L,\theta}\left(
m^{1/2+\delta}\sqrt{\log_2(2m)}+Am^{-3}
\right).
$$

これを $A^\theta$ で割る。$A/m\to2$ かつ $1/2+\delta-\theta<0$ だから第一項の比は0に収束する。第二項の比も $A=O(m)$ より0に収束する。従って合同条件を満たす十分大きい $m$ で、全段の呼出し数を $Rq^L A^\theta$ より小さくする一様な上界が得られる。呼出し数は整数なので、その上界の床を $\sigma_0$ としてよい（必要なら上界を1以上に取る）。

ここで $m,L,q,D,R,A$ と $\sigma_0$ は固定する。これらを決める計算は $f$ に依存しない。

[クエリ積からのテンソル冪Fourier変換](../FFT20/index.md#thm-fft20-product-fourier) を $d=m+D-1$、$A=2d$ として適用する。$m\equiv1\pmod\ell$ を満たしている。積を $F=Q_1\cdots Q_m$ とし、対角位相写像 $L_{\rm ph}$（FFT20の $L$）と半分交換 $P$ を用いると

$$
F=\ell^{-df}L_{\rm ph}P D_\ell^{\otimes Af}L_{\rm ph}
$$

が成立する。$L_{\rm ph}$ は単元の対角行列、$P^2=I$、$\ell$ は $R_\ell$ で可逆だから

$$
D_\ell^{\otimes Af}
=\ell^{df}P L_{\rm ph}^{-1} F L_{\rm ph}^{-1}.
$$

前後の対角倍、半分交換、正規化は呼出しを追加しない。

残るのは係数を元の環へ戻すことである。[円分拡大の基底と根の差](../FFT16/index.md#prop-fft16-cyclotomic-basis) により修復で使う環 $R'$ は $R_\ell$ 上の固定有限基底 $e_1,\ldots,e_h$ を持つ。任意の拡大環の入力を

$$
u=\sum_{i=1}^h e_i u_i,\qquad u_i\in R_\ell
$$

と書く。固定係数 $c\in R'$ について $ce_i=\sum_j M_{ji}(c)e_j$ と展開すると

$$
cu=\sum_{j=1}^h e_j\left(\sum_{i=1}^h M_{ji}(c)u_i\right).
$$

従って拡大環での一つの係数倍は固定の $h$ 次行列による元の環の線形演算で実装できる。目標のFourier行列は元の環の係数しか持たないため、基底の各成分に独立に同じ変換を施す。

拡大環上の行数を $W_0=Rq^L$、呼出し数の整数上界を $\sigma_0$ とすると、基底展開後は $W=hW_0$、$\sigma=h\sigma_0$ となる。呼出しの比は $\sigma/W=\sigma_0/W_0$ で変わらない。任意の拡大環入力を受け付けるから、基底成分の $W$ 行全部を独立に指定できる。

固定個数の行に対する線形演算、対角倍、住所の置換は [ペンシル一段の軸変換呼出し数](../FFT21/index.md#thm-fft21-pencil-cost) の住所評価により $O_{\ell,\theta}(\ell^{Af})$ で済む。基底展開は定数倍、正規化の冪は反復二乗法で $O(1+\log f)$ 回で構成できるので同じ評価に吸収される。以上の有限表、根の冪、行列、整数の選択は全て有限の計算で構成できる。必要なら $\theta$ より小さい有理数を選んで節約を作れば、実数の比較を計算機の入力に要求する必要もない。
<!-- proof-end -->

例えば $\ell=2$ で拡大環が $\mathbb Z[1/2,i]$ なら、$\zeta=-1$、$i^2=-1$ である。

任意の元は $a+bi$（$a,b\in\mathbb Z[1/2]$）に整理でき、実部と虚部がともに0なら $a=b=0$ なので表示は一意である。これが有限自由基底 $1,i$ の条件を確認する。係数倍は

$$
i(a+bi)=-b+ai
\quad\Longrightarrow\quad
(a,b)\mapsto(-b,a)
$$

となる。一桁の有限Fourier変換は

$$
(a+bi,c+di)\mapsto
((a+c)+(b+d)i,(a-c)+(b-d)i)
$$

となるので、実部と虚部に独立な変換を一回ずつ施す。このように係数拡大の費用を行数に換算する。

## 2. 一つの大きな配列から独立な行を集める

固定幅 $W$ の処理を使うには、入力をちょうど $W$ 行ずつ集める必要がある。大きな配列のうち一部の桁を固定すると、その固定値ごとに互いに交わらない部分配列が得られる。これを一行として使えば、新しい入力データを増やさずに一括処理を実行できる。

<a id="lem-fft22-padding"></a>

<!-- formal-statement-start -->
> **補題（一括処理への詰め込みと零補充）**
>
> $\ell\ge2,A\ge2,W\ge1,r\ge0$ を整数とし、整数 $k\ge r+A$ に対して

$$
f=\left\lfloor\frac{k-r}{A}\right\rfloor,\quad
s=k-Af,\quad M=\ell^s
$$

> と置く。$k$ 桁の入力は $M$ 本の長さ $\ell^{Af}$ の行へ一意に分割できる。幅 $W$ の一括処理を全行へ適用するには $B=\lceil M/W\rceil$ 回の処理を行い、最後の不足分を零で補えばよい。このとき

$$
r\le s<r+A,\qquad
1\le\frac{BW}{M}\le1+\frac{W}{\ell^r}.
$$

<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$f$ の定義から $Af\le k-r<A(f+1)$。$Af$ を引けば $r\le s<r+A$ を得る。また $f\ge1$ である。

住所を $(u,v)$ とし、$u$ は $Af$ 桁、$v$ は残りの $s$ 桁である。$v$ ごとに $x_{u,v}$ を $u$ の順に並べた行を取ると、元の住所との一対一対応になる。$v$ は $\ell^s=M$ 通りある。

$B-1<M/W\le B$ より $M\le BW<M+W$。余った $BW-M$ 行を全て零とする。一括プログラムは各行の変換を独立に返すので、元の $M$ 行の出力は零補充の有無で変わらない。$BW/M<1+W/M$ と $M\ge\ell^r$ を組み合わせれば上界になる。

ここまでの分割・補充は整数 $\ell\ge2$ で成立する。以下では本講の素数 $\ell$ のFourier変換に適用する。零補充した出力を捨て、残り $s$ 桁へ変換を施すと全体の変換が得られる。$u,a\in\mathbb F_\ell^{Af}$、$v,b\in\mathbb F_\ell^s$ はそれぞれ入力・出力住所の前半と後半である。和は該当する住所の全体を走る。最初の変換後を $y_{a,v}$ とすると

$$
y_{a,v}=\sum_u \zeta^{a\cdot u}x_{u,v},
$$

残りの桁の変換後は

$$
z_{a,b}=\sum_v\zeta^{b\cdot v}y_{a,v}
=\sum_{u,v}\zeta^{a\cdot u+b\cdot v}x_{u,v}.
$$

これは全桁のFourier行列の成分式である。
<!-- proof-end -->

例えば $\ell=2,A=3,W=3,r=2,k=9$ なら $f=2,s=3,M=8$。64個の値を持つ行が8本あり、3回の一括処理に1本の零行を追加する。補充後の行数は9、比は $9/8$。最後に3桁の変換を残った方向へ施す。

## 3. 再帰の費用を一要素当たりで数える

$C(k)$ を $D_\ell^{\otimes k}$ の構成したプログラムの環演算と住所計算の合計とし、$T(k)=C(k)/\ell^k$ と置く。体上の [二入力線形回路](../FFT5/index.md#def-fft5-binary-linear-circuit) のゲート $w=au+bv$ を、ここでは係数 $a,b$ が可換環 $R_\ell$ の元である場合にも同じように定める。$u,v$ は既に得た値であり、係数は入力値に依存しない。この拡張には係数による除算を仮定しない。この正規化では配列の長さの指数的増加を分離し、何回配列全体を処理するかが見える。

<a id="thm-fft22-prime-radix"></a>

<!-- formal-statement-start -->
> **定理（固定素数基数Fourier変換の対数指数上界）**
>
> 素数 $\ell$、実数 $\alpha>1/2$ を固定し、$\zeta=\exp(2\pi i/\ell)$、$R_\ell=\mathbb Z[1/\ell,\zeta]$ とする。整数 $k\ge0$ に対して $D_\ell=(\zeta^{xy})_{x,y\in\mathbb F_\ell}$ のテンソル冪を計算する $R_\ell$ 線形回路を有効に構成できる。その大きさ、正確な環演算数、および住所計算の合計は

$$
O_{\ell,\alpha}\bigl(\ell^k(1+k)^\alpha\bigr)
$$

> である。住所語は $O(1+k)$ ビットとし、その算術・比較・参照・桁抽出を単位費用とする。制御は入力値によらず、係数の恒等式は $R_\ell$ から任意の単位元を持つ可換環への単位元を保つ環準同型で保存される。
<!-- formal-statement-end -->

原論文の Theorem 5.1 に対応する。重要なのは、一回の呼出しが何個の小さい変換からなるかを正しく数え、零補充の余裕を取った厳密な不等式を維持することである。

<!-- proof-start -->
### 証明

$1/2<\theta\le\alpha$ を固定する。[固定幅一括処理の厳密な呼出し節約](#thm-fft22-finite-saving) で得た $A,W,\sigma$ を使う。$\ell^r\to\infty$ なので、整数 $r\ge0$ を十分大きく取り

$$
b=\frac{\sigma}{W}\left(1+\frac W{\ell^r}\right)<A^\theta
$$

とできる。例えば $\sigma>0$ のとき、$\ell^r>W/(A^\theta W/\sigma-1)$ とすればよい。分母は正である。

$k<r+A$ の場合は通常の一桁ずつの変換を使う。その他の場合、[一括処理への詰め込みと零補充](#lem-fft22-padding) に従って $f,s,M,B$ を選ぶ。

一回の軸変換呼出しでは、残りの $A-1$ 軸を固定するので $\ell^{(A-1)f}$ 個の独立な長さ $\ell^f$ の変換を実行する。各小変換を再帰で計算すると費用は

$$
\ell^{(A-1)f}C(f)=\ell^{Af}T(f)
$$

となる。一括処理を $B$ 回行うので、呼出しの総費用は高々 $B\sigma\ell^{Af}T(f)$。元の要素数 $\ell^k=M\ell^{Af}$ で割れば

$$
\frac{B\sigma}{M}T(f)
=\frac{\sigma}{W}\frac{BW}{M}T(f)
\le bT(f).
$$

呼出し以外の各一括処理の費用は $O(\ell^{Af})$。各呼出しに伴う小変換用の部分配列の詰め込み・取り出しも、一括処理当たり高々 $\sigma$ 回で各回 $O(\ell^{Af})$ なのでここに含める。$B/M\le 1/W+1/\ell^r$ なので全入力の大きさに比例する。残り $s<r+A$ 桁の変換も固定個数の一桁変換なので $O_{\ell,r,A}(\ell^k)$。従って定数 $C_0$ を用いて

$$
T(k)\le C_0+bT\left(\left\lfloor\frac{k-r}{A}\right\rfloor\right).
$$

$A\ge2$ なので再帰先 $f<k$ である。$k\to\infty$ では $f/k\to1/A$ だから

$$
\frac{b(1+f)^\theta}{(1+k)^\theta}
\longrightarrow \frac b{A^\theta}<1.
$$

$b/A^\theta<\rho<1$ となる実数 $\rho$ を選ぶ。ある整数 $K\ge r+A$ 以上の全 $k$ でこの比は高々 $\rho$ になる。定数 $H$ を

$$
H\ge\max\left\{
\max_{0\le j<K}\frac{T(j)}{(1+j)^\theta},
\frac{C_0}{1-\rho}
\right\}
$$

と選ぶ。強い帰納法で $T(k)\le H(1+k)^\theta$ を示す。$k<K$ では $H$ の選択から成立する。$k\ge K$ では $f<k$ なので帰納法の仮定を適用し、

$$
T(k)\le C_0+bH(1+f)^\theta
\le C_0+H\rho(1+k)^\theta.
$$

$C_0\le H(1-\rho)\le H(1-\rho)(1+k)^\theta$ を足せば $T(k)\le H(1+k)^\theta$ となる。$\theta\le\alpha$ なので主張の演算上界を得る。

住所計算も同じ評価で含まれることを確かめる。各再帰節点で、列の桁を一つずつ伸ばしながら元住所・変換先住所・位相指数を更新する方法は [ペンシル一段の軸変換呼出し数](../FFT21/index.md#thm-fft21-pencil-cost) の証明で得た。詰め込みと取り出しでも、行番号と軸の位取り重みを固定して接頭辞を伸ばせば、各葉ごとに全桁を読み直さず $O(\ell^{Af})$ で列挙できる。小変換を呼ぶ際には、部分配列を連続領域へ集めてから結果を戻す方法を使ってよい。呼出し一回で各要素を定数回移すだけなので、その費用は一回当たり $O(\ell^{Af})$ である。

位置重みの準備は $O(1+k)$、正規化の冪の計算は $O(1+\log k)$ であり、各節点の配列長に吸収される。再帰の制御は桁数と固定表により決まり、入力の環要素を比較しない。この線形回路に含まれるゲートの個数は演算上界から $\ell^k$ の多項式で抑えられるため、ゲート番号と作業住所には $O(1+k)$ ビットあればよい。

入力値に作用する環演算は加減算と固定係数倍からなる。第3節冒頭で [二入力線形回路](../FFT5/index.md#def-fft5-binary-linear-circuit) を可換環へ拡張したゲートはこれらの演算を実行できる。入力一つの係数倍はもう一方の係数を0に取ればよく、固定個数の線形結合は二項ずつ足すことで実装できる。係数は全て $\zeta,1/\ell$ と整数から構成し、結果の行列等式は $R_\ell$ 上で成立する。単位元を保つ環準同型 $\varphi:R_\ell\to B$ は加法・乗法を保存する。ここで $B$ は単位元を持つ可換環とする。例えば各ゲートについて

$$
\varphi(au+bv)
=\varphi(a)\varphi(u)+\varphi(b)\varphi(v)
$$

が成り立つ。係数行を入力から順に追跡する [線形ゲートの係数行追跡](../FFT5/index.md#thm-fft5-row-tracking) の計算は環でも同じなので、行列成分を写した回路は $B$ 上の任意の入力に対し移したFourier行列を計算できる。
<!-- proof-end -->

## 4. 上界の意味と限界

入力長を $N=\ell^k$ とすると $k=\log_\ell N$ なので、固定 $\ell$ では上界は $O_{\ell,\alpha}(N(1+\log N)^\alpha)$ と書ける。例えば $\alpha=3/4$ は選べるが、$\alpha=1/2$ をこの証明から得ることはできない。節約の推定で $0<\delta<\theta-1/2$ を使ったためである。

定数 $W$ や $r$ は非常に大きくなり得る。入力長に対する漸近的な演算数の定理であり、通常のFFTより小さな配列でも高速であるという実測の主張ではない。また、環要素のビット長や浮動小数点の誤差は別途評価が必要である。次講ではWalsh変換の係数と誤差を扱う。

## 演習問題

### Level A

<a id="ex-fft22-a01"></a>

#### FFT22-A01 一回の呼出し
- Level: A
- ID: FFT22-A01

$\ell=3,A=4,f=2$ のとき、一行の長さ、軸変換一回に含まれる小変換の本数と長さを求めよ。

<!-- solution-start -->
##### 詳細解答

一行は $3^{Af}=3^8=6561$ 個。軸一つを動かし残りの6桁を固定するので $3^6=729$ 本の小変換があり、一つの長さは $3^2=9$。$729\cdot9=6561$ となり、一行全体を重複なく処理する。
<!-- solution-end -->

<a id="ex-fft22-a02"></a>

#### FFT22-A02 二の冪への丸め
- Level: A
- ID: FFT22-A02

$\ell=3,L=6,m=257$ とする。$t,L-t,q$ を第1節の選択に従って求め、$m q^{-(L-t)}$ が1以下であることを確認せよ。

<!-- solution-start -->
##### 詳細解答

$t=\lfloor6/3\rfloor=2$、$L-t=4$。$4^4=256<257<8^4=4096$ より $m^{1/4}$ 以上の最小の2の冪は8である。したがって $q=8$、$m q^{-4}=257/4096<1$。なお $m$ は丸めの練習用であり、全クエリ積の合同条件を満たすとは限らない（$257\equiv2\pmod3$）。
<!-- solution-end -->

<a id="ex-fft22-a03"></a>

#### FFT22-A03 零補充の計算
- Level: A
- ID: FFT22-A03

$\ell=2,A=4,r=3,W=5,k=14$ に対し $f,s,M,B$ と零補充の行数を求めよ。

<!-- solution-start -->
##### 詳細解答

[一括処理への詰め込みと零補充](#lem-fft22-padding) に代入すると $f=\lfloor11/4\rfloor=2$、$s=14-8=6$、$M=2^6=64$、$B=\lceil64/5\rceil=13$。補充は $65-64=1$ 行、比は $65/64$。$3\le6<7$ と $65/64\le1+5/8$ も成立する。
<!-- solution-end -->

<a id="ex-fft22-a04"></a>

#### FFT22-A04 基底での係数倍
- Level: A
- ID: FFT22-A04

$\ell=2,R'=\mathbb Z[1/2,i]$ で $c=2+i$ による係数倍の行列を基底 $1,i$ で求めよ。

<!-- solution-start -->
##### 詳細解答

[固定幅一括処理の厳密な呼出し節約](#thm-fft22-finite-saving) の基底展開に従い、各基底元に $c$ を掛けた結果の係数を列に並べる。

$$
c\cdot1=2+i,\qquad c\cdot i=-1+2i.
$$

列は $(2,1)^{\mathsf T}$、$(-1,2)^{\mathsf T}$（$\mathsf T$ は転置）なので行列は

$$
\begin{pmatrix}2&-1\\1&2\end{pmatrix}.
$$

実際 $(2+i)(a+bi)=(2a-b)+(a+2b)i$ となり一致する。
<!-- solution-end -->

### Level B

<a id="ex-fft22-b01"></a>

#### FFT22-B01 方向空間の指数の選択
- Level: B
- ID: FFT22-B01

$\ell=3,\theta=3/4$、$\delta=1/8$ とする。$L=30$ で $\gamma<\delta$ を確かめ、全呼出しの平均が $o(A^\theta)$ となることを式で示せ。

<!-- solution-start -->
##### 詳細解答

$t=10$、$L-t=20$ より $\gamma=2/20=1/10<1/8$。また $0<\delta<1/4=\theta-1/2$ である。[固定幅一括処理の厳密な呼出し節約](#thm-fft22-finite-saving) の証明で $D=O(m^{1/10})$、$A/m\to2$ となる。対数の $L$ 乗は $m^{1/8-1/10}=m^{1/40}$ に吸収できるので、全平均は

$$
O(m^{5/8}\sqrt{\log_2(2m)}+Am^{-3}).
$$

$A^{3/4}$ で割れば第一項は $O(m^{-1/8}\sqrt{\log_2(2m)})$、第二項は $O(m^{-11/4})$ で、共に0に収束する。
<!-- solution-end -->

<a id="ex-fft22-b02"></a>

#### FFT22-B02 零補充の余裕
- Level: B
- ID: FFT22-B02

仮に $\ell=2,A=16,W=10,\sigma=60,\theta=3/4$ の一括プログラムがあるとする。第3節の厳密不等式を満たす最小の非負整数 $r$ を求めよ。

<!-- solution-start -->
##### 詳細解答

$A^\theta=16^{3/4}=8$、$\sigma/W=6$。[固定素数基数Fourier変換の対数指数上界](#thm-fft22-prime-radix) の証明における条件は

$$
6(1+10/2^r)<8
\iff 2^r>30.
$$

$2^4=16$、$2^5=32$ なので最小は5である。$b=6(1+10/32)=63/8=7.875<8$。この数値は仮定したプログラムの再帰費用を調べるものであり、そのような小さな有限プログラムの存在を示すものではない。
<!-- solution-end -->

<a id="ex-fft22-b03"></a>

#### FFT22-B03 帰納法の定数
- Level: B
- ID: FFT22-B03

非負列 $T$ が $T(0)\le2,T(1)\le2$、$k\ge2$ で $T(k)\le3+T(\lfloor k/2\rfloor)$ を満たすとする。$T(k)\le H\sqrt{1+k}$ を全 $k\ge0$ で保証する $H$ を一つ求めよ。

<!-- solution-start -->
##### 詳細解答

[固定素数基数Fourier変換の対数指数上界](#thm-fft22-prime-radix) の帰納法をこの再帰に適用する。$k\ge2$ では

$$
\frac{1+\lfloor k/2\rfloor}{1+k}
\le\frac{1+k/2}{1+k}
=\frac12+\frac{1}{2(1+k)}
\le\frac23.
$$$\rho=\sqrt{2/3}<1$ として

$$
H=\frac{3}{1-\rho}
$$

を取ると $H>3$ なので初期値を抑える。$f=\lfloor k/2\rfloor<k$ であり、帰納法の仮定より

$$
T(k)\le3+H\sqrt{1+f}
\le H(1-\rho)+H\rho\sqrt{1+k}
\le H\sqrt{1+k}.
$$

この例で指数 $1/2$ を得られるのは再帰係数が1と小さいためであり、本講の有限Fourier変換の呼出し節約を $\theta=1/2$ で構成できたわけではない。
<!-- solution-end -->

<a id="ex-fft22-b04"></a>

#### FFT22-B04 残りの桁の変換
- Level: B
- ID: FFT22-B04

$\ell=2,k=3$ で最初の2桁を $u$、最後の1桁を $v$ とする。入力を $x_{u,v}=1$（$u=(1,0),v=1$ のとき）、それ以外を0とする。二段の変換で $z_{a,b}$ を求めよ。

<!-- solution-start -->
##### 詳細解答

[一括処理への詰め込みと零補充](#lem-fft22-padding) の二段変換を使う。$a=(a_1,a_2)\in\mathbb F_2^2$、$b\in\mathbb F_2$ を出力住所とする。最初の変換では $v=0$ の行は0、$v=1$ の行には $(1,0)$ の入力だけが非零なので

$$
y_{a,1}=\sum_{u\in\mathbb F_2^2}(-1)^{a\cdot u}x_{u,1}
=(-1)^{a_1}.
$$最後の一桁変換で

$$
z_{a,b}=y_{a,0}+(-1)^b y_{a,1}
=(-1)^{a_1+b}.
$$

全3桁の行列の列も $(-1)^{a_1\cdot1+a_2\cdot0+b\cdot1}$ であり一致する。零補充で追加した行を最後の変換に混ぜてはいけない理由は、最後の添字 $v$ が元の桁の集合を走るためである。
<!-- solution-end -->

### Level C

<a id="ex-fft22-c01"></a>

#### FFT22-C01 基底展開から再帰まで
- Level: C
- ID: FFT22-C01

仮に $\ell=2,A=16$、拡大環上の幅 $W_0=5$、呼出し数 $\sigma_0=30$、拡大次数 $h=2$ の有限プログラムがあるとする。$\theta=3/4,r=5,k=39$ で基底展開後の幅、呼出し数、詰め込み、再帰呼出しの費用比を求め、漸近上界の条件を確かめよ。

<!-- solution-start -->
##### 詳細解答

[固定幅一括処理の厳密な呼出し節約](#thm-fft22-finite-saving) の基底展開では $W=2\cdot5=10$、$\sigma=2\cdot30=60$。独立に指定できる成分数も倍増するので比は6のままである。

[一括処理への詰め込みと零補充](#lem-fft22-padding) に代入して

$$
f=\lfloor(39-5)/16\rfloor=2,\qquad
s=39-32=7.
$$

$M=2^7=128$ 行、$B=\lceil128/10\rceil=13$ 回。零補充は2行であり、各行の長さは $2^{32}$ である。軸変換一回は $2^{30}$ 個の長さ4の小変換を含み、全13回の一括処理では高々 $13\cdot60=780$ 回の軸変換を使う。

小変換の費用を $C(2)=4T(2)$ とすれば全呼出し費用は高々 $780\cdot2^{32}T(2)$。元の長さ $2^{39}$ で割ると

$$
\frac{780}{128}T(2)=\frac{195}{32}T(2).
$$

全ての $k\ge r+A$ に共通の上界として $b=63/8$ が使え、$b/A^\theta=(63/8)/8=63/64<1$ である。[固定素数基数Fourier変換の対数指数上界](#thm-fft22-prime-radix) の帰納法により $T(k)=O((1+k)^{3/4})$ が成立する。仮定した有限プログラムの存在とその費用を検証して初めて、実際の回路にこの評価を適用できる。
<!-- solution-end -->

## 参考文献

- OpenAI, [The logarithmic exponent of finite Fourier transforms](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/kernel.tex), 2026, 第5節 The finite saving and recursion（Theorem 5.1）。
