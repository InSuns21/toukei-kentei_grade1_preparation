# RHP13 Hecke作用素の非退化性と余長

<!-- definition-example-audit: strict -->

## 1. 整除性を使える入力はどれだけあるか

[軌道別改善による鎖の整除性](../RHP12/index.md#thm-rhp12-chain-gain)は、初段の入力が $y_v^m$ の像にあるときに改善を使えることを示した。しかし整数格子全体がその像に入るとは限らない。例えば整数環 $W$ の格子 $W^2$ 上で、$y=\operatorname{diag}(p,p^5)$（$p$ は素数）を考える。標準基底を $e_1,e_2$ とすると像は

$$
y(W^2)=pWe_1\oplus p^5We_2.
$$

分数体上では逆行列が存在するが、整数格子では $p^2e_1$ は像に属し、$p^2e_2$ は属さない。二つの方向で必要な分母が異なるためである。

本講では局所 Hecke 和を辺ごとの双対ペアリングで調べ、少数の例外方向以外で像が十分大きいことを示すための判定条件を作る。実際の表現における判定条件の供給は次講で扱う。

## 2. 格子の辺と中点

素数 $p$ と偶数 $N\ge2$ を固定する。剰余体の元の個数を $q=p^N$ と置く。

$W=W(\mathbb F_q)$ は剰余体が $\mathbb F_q$ で、一様化元が $p$ である非分岐整数環（Witt ベクトル環）である。ここではこの性質を持つ環を入力とし、Witt ベクトルの成分演算を必要としない。分数体を $K$ とする。

剰余体の $p$ 乗写像を持ち上げる Frobenius 自己同型を $\sigma$ とする。$W$ は非分岐拡大の整数環なので $\sigma^N=\mathrm{id}$ であり、分数体 $K$ にも延長される（[Frobenius位置と位置格子](../RHP11/index.md#def-rhp11-minor-lattice) で用いた自己同型である）。

さらに $W$ を含む完備離散付値環 $\mathcal O$ を取り、分数体を $F$、一様化元を $\pi$ とし、$\pi^2=p$ と仮定する。

付値 $v_\pi$ は $v_\pi(\pi)=1$、$v_\pi(0)=+\infty$ とする。従って $v_\pi(p)=2$ である。RHP12 の $p$ を1とする付値 $\operatorname{ord}$ との対応は

$$
v_\pi(x)=2\operatorname{ord}(x)
$$

である。

以下、整数とは $\mathcal O$ の元を指し、非零元が単元であることは付値が0であることと同値である。格子 $H$ と整数 $a$ に対して $\pi^a H$ は全元を $\pi^a$ 倍した格子であり、負の $a$ も許す。

$K^k$ の格子は $K^k$ を張る自由な階数 $k$ の $W$ 加群である。格子 $L$ から一度縮めた格子 $S$ が $pL$ を含むとき、商 $L/S$ は $\mathbb F_q$ 上のベクトル空間になる。この次元で辺を分類する。格子の組の隣接操作が [RHP12の局所鎖データ](../RHP12/index.md#def-rhp12-local-chain) の和を作る。

<a id="def-rhp13-edge-midpoint"></a>

<!-- formal-statement-start -->
> **定義（局所辺と中点格子）**
>
> $k\ge2$、$1\le r<k$ とする。$K^k$ の二格子 $S,L$ が
>
$$
pL\subset S\subset L,\qquad
\dim_{\mathbb F_q}(L/S)=r
$$
>
> を満たすとき、$e=(S,L)$ を型 $r$ の辺とし、始点を $S$、終点を $L$ とする。各位置 $s\in\mathbb Z/N\mathbb Z$（$N$ を法とする位置番号）で、$\sigma^s$ を座標ごとに適用して $\mathcal O$ で張った格子を $S^{(s)},L^{(s)}$ とする。中点格子は
>
$$
M_e^{(s)}=S^{(s)}+\pi L^{(s)}
$$
>
> である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp13-edge-midpoint -->
**定義の確認**

$k=2,r=1$ とし、標準基底を $e_1,e_2$ とする。$L=We_1+We_2$、$S=pWe_1+We_2$ を取る。$pL$ は $S$ に含まれ、$S\subset L$ である。$L/S$ は $e_1$ の類で生成され、その係数は $p$ を法としてのみ決まるため次元1である。

$\sigma$ は $p$ を固定するから、どの位置でも $S^{(s)}=p\mathcal O e_1+\mathcal O e_2$、$L^{(s)}=\mathcal O^2$ である。従って

$$
M_e^{(s)}=\pi\mathcal O e_1+\mathcal O e_2.
$$

実際、第一座標の係数の和は $p\mathcal O+\pi\mathcal O=\pi\mathcal O$、第二座標は $\mathcal O+\pi\mathcal O=\mathcal O$ である。$p=\pi^2$ なので第一座標の縮小が $p$ から $\pi$ になった。
<!-- definition-example-end -->

<a id="prop-rhp13-edge-count"></a>

<!-- formal-statement-start -->
> **命題（終点を固定した辺の個数）**
>
> 上の局所辺の設定で、固定格子 $L$ を終点とする型 $r$ の辺の個数 $B_{k,r}(q)$ は
>
$$
B_{k,r}(q)=\prod_{i=0}^{r-1}\frac{q^k-q^i}{q^r-q^i}
\ge q^{r(k-r)}.
$$
>
> また任意の型 $r$ の辺は、基底を選ぶと
>
$$
S=W^k,\qquad
L=p^{-1}W^r\oplus W^{k-r}
$$
>
> の形になる。
<!-- formal-statement-end -->

### 証明の見取り図

辺を剰余空間の部分空間に置き換える。部分空間の基底を順番付きで数え、基底の選択の重複を除く。

<!-- proof-start -->
### 証明

$S$ は $L/pL$ の余次元 $r$ の部分空間と一対一に対応する。実際、商写像の逆像を取れば $pL\subset S$ が復元される。余次元 $r$ の部分空間はその零化空間（その上で零となる線形汎関数の集合）を取ることで双対空間の $r$ 次元部分空間と一対一に対応する。これは基底を拡張して座標汎関数を取れば次元が $r$ になることから分かる。

$r$ 本の一次独立な順序付きベクトルの選び方は、先に $i$ 本選んだとき張る空間に $q^i$ 個のベクトルがあるので $q^k-q^i$ 通り。各 $r$ 次元空間の順序付き基底の数は同じ計算で $\prod_{i=0}^{r-1}(q^r-q^i)$ である。両者の比が求める個数となる。

各因子について

$$
\frac{q^k-q^i}{q^r-q^i}
=q^{k-r}\frac{1-q^{i-k}}{1-q^{i-r}}
\ge q^{k-r}
$$

である。$i<r<k$ なので分母は正で、$q^{i-k}<q^{i-r}$ を使った。

次に剰余空間で $S/pL$ の基底を選び、全空間の基底に拡張する。その持ち上げを $f_{r+1},\ldots,f_k,f_1,\ldots,f_r$ とする。これらは $L$ の基底をなす。実際、元の基底に関する係数行列の行列式は剰余体で非零、従って $W$ の単元で、逆行列も $W$ に係数を持つ。$S$ の元は最初の $r$ 座標が $p$ の倍数であるものに一致する。$pf_i$（$i\le r$）と $f_i$（$i>r$）を新しい基底とすれば、表示した形になる。
<!-- proof-end -->

例えば $k=2,r=1$ では辺は $q+1$ 本であり、$q$ 本ではない。この差も各辺で得た方向を合算するときには重要になる。

## 3. 中点の双対性と規格化

有限次元 $F$ ベクトル空間 $V$（次元を $d$ とする）に、格子 $L$ ごとに値の格子 $H(L)$（$V$ を張る自由な階数 $d$ の $\mathcal O$ 加群）を対応させる。$V^\vee$ は $V$ から $F$ への $F$ 線形汎関数全体である。$H(L)$ の双対 $H(L)^\vee$ は、そのうち $H(L)$ 上で整数値を取るものの格子である。

$H(L)$ の基底を $v_1,\ldots,v_d$ とし、$v_i^\vee(v_j)=\delta_{ij}$（$i=j$ なら1、その他は0）で定まる双対基底を取る。任意の汎関数 $G=\sum_i g_i v_i^\vee$ と格子の元 $x=\sum_i x_i v_i$ に対して

$$
G(x)=\sum_{i=1}^d g_i x_i.
$$

全ての $x_i\in\mathcal O$ についてこの値が整数となる必要十分条件は、$x=v_i$ を順に代入して得られる $g_i\in\mathcal O$（全ての $i$）である。従って整数双対（格子の $\mathcal O$ 線形双対加群）は $v_i^\vee$ の整数線形包となる。同じ定義を $V^\vee$ の格子に適用するときは、$V$ を二重双対と評価写像で同一視する。

原資料では $V$ は位置ごとの双対 Weyl 加群のテンソル積である。これは整数係数で制御された最高重み表現であり、ここではその構成を繰り返さず、必要な対角重みの性質を入力にする。[位置格子の基底独立性と辺の評価](../RHP11/index.md#thm-rhp11-position-edge) のように、位置ごとの対角座標の指数を足す。対角変換の指数の符号は、原資料に従って重みの負号で作用させる約束を用いる。

具体的に、辺の始点に適合する基底 $v_i$ に対して、中点と終点の値格子がそれぞれ次の基底を持つ設定を取る。

$$
(\pi^{h_i}v_i)_{i=1}^d,\qquad
(p^{h_i}v_i)_{i=1}^d.
$$

ここで始点 $S$ の基底に対して終点 $L$ は最初の $r$ 座標を $p^{-1}$ 倍、中点は $\pi^{-1}$ 倍したものになる（[辺の標準形](#prop-rhp13-edge-count)）。

重み指数 $h_i\in\mathbb Z$ はその対角変換が値の基底ベクトル $v_i$ に作用するときの指数であり、位置別重みの和である。整数 $A$ が全ての $h_i$ の上界であると仮定する。

原資料の $A=A_r$ は各位置の最高重みの先頭 $r$ 成分の総和である（[位置ごとの重み](../RHP11/index.md#def-rhp11-position-weight) を参照）。最高重みの順序で上界を保証する部分は表現の入力条件であり、任意の整数表現に自動で成立するとは限らない。

<a id="def-rhp13-edge-pair"></a>

<!-- formal-statement-start -->
> **定義（規格化された辺のペアリング）**
>
> [局所辺と中点格子](#def-rhp13-edge-midpoint) に対し、上の重み格子の設定（始点・中点・終点の基底がそれぞれ $v_i,\pi^{h_i}v_i,p^{h_i}v_i$、整数 $h_i\le A$）で $H_e$ を中点の値格子とする。始点と終点で比較する二格子および双線形写像を
>
$$
R(e)=\pi^{-A}H_e,\qquad R'(e)=\pi^{-A}H_e^\vee,
\qquad b(F_0,G)=G(p^AF_0)
$$
>
> とする。$F_0\in V$、$G\in V^\vee$ である。双線形とは、片方を固定するごとにもう片方について $F$ 線形であることをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp13-edge-pair -->
**定義の確認**

$V=F^2$、始点の値格子を $\mathcal O v_1+\mathcal O v_2$、$h_1=1,h_2=0,A=1$ とする。中点は $\pi\mathcal O v_1+\mathcal O v_2$ である。$G=g_1v_1^\vee+g_2v_2^\vee$ がこの格子で整数値を取る条件は $\pi g_1\in\mathcal O$ と $g_2\in\mathcal O$ である。従ってその双対は $\pi^{-1}\mathcal O v_1^\vee+\mathcal O v_2^\vee$ となる。

規格化によって

$$
R(e)=\mathcal O v_1+\pi^{-1}\mathcal O v_2,
$$

$$
R'(e)=\pi^{-2}\mathcal O v_1^\vee+\pi^{-1}\mathcal O v_2^\vee.
$$

$b$ は $p=\pi^2$ を掛けた通常の評価である。例えば $b(v_1,\pi^{-2}v_1^\vee)=1$、$b(\pi^{-1}v_2,\pi^{-1}v_2^\vee)=1$ となり、異なる添字の評価は0である。
<!-- definition-example-end -->

<a id="lem-rhp13-edge-duality"></a>

<!-- formal-statement-start -->
> **補題（辺の整数双対性）**
>
> [規格化された辺のペアリング](#def-rhp13-edge-pair) において、全重み指数が $h_i\le A$ なら $R(e)$ と $R'(e)$ は $b$ に関する互いの整数双対であり、
>
$$
H(S)\subset R(e),\qquad H(L)^\vee\subset R'(e)
$$
>
> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

対角重みの指数を比較し、最後にペアリングの行列が単位行列になることを確認する。

<!-- proof-start -->
### 証明

始点の基底を $v_i$ とすると、定義により $R(e)$ の基底は $\pi^{h_i-A}v_i$、$R'(e)$ の基底は $\pi^{-h_i-A}v_i^\vee$ である。$h_i-A\le0$ だから

$$
v_i=\pi^{A-h_i}(\pi^{h_i-A}v_i)\in R(e).
$$

終点の双対基底は $p^{-h_i}v_i^\vee=\pi^{-2h_i}v_i^\vee$ であり、

$$
\pi^{-2h_i}v_i^\vee
=\pi^{A-h_i}(\pi^{-h_i-A}v_i^\vee)\in R'(e).
$$

さらに、基底どうしの評価は

$$
b(\pi^{h_i-A}v_i,\pi^{-h_j-A}v_j^\vee)
=\pi^{h_i-h_j}\delta_{ij}=\delta_{ij}.
$$

従って一方の格子の全ての元との評価が整数になる条件は、他方の表示基底に関する全係数が整数であることと一致する。これが互いに整数双対であることを示す。
<!-- proof-end -->

注意すべきことは、通常の双対ではなく $p^A$ を含む評価である点である。$A$ を一方だけに掛けたり、$p^A$ を省略したりすると単位行列は得られない。

## 4. LP条件は何を要求するか

一つの始点から複数の終点へ向かう辺がある。特定の終点へ値を送りたいなら、他の辺への漏れが高い付値を持つ入力を選びたい。また、終点での値を線形汎関数で測り、十分多くの方向を検出したい。これらを組み合わせるのが原資料 §12 の LP 条件である。

$\mathrm{src}(e)=S$、$\mathrm{tgt}(e)=L$ は辺の始点・終点を取り出す記号である。整数 $t\ge0$ は分母の許容指数とし、次の有限個の格子の共通部分を考える。$N_s,N_t$ の添字は source と target の略で、Frobenius の位置 $s$ や分母の許容指数 $t$ とは別である（原資料の $N_t^{\mathrm{src}},N_t^{\mathrm{tgt}}$ に対応する）。

$$
N_s(S)=\pi^{-t}H(S)\cap
\bigcap_{e:\,\mathrm{src}(e)=S}R(e),
$$

$$
N_t(L)=\pi^{-t}H(L)^\vee\cap
\bigcap_{e:\,\mathrm{tgt}(e)=L}R'(e).
$$

固定終点の辺は [辺の個数](#prop-rhp13-edge-count) により有限で、固定始点の辺も $S\subset L\subset p^{-1}S$ なので $p^{-1}S/S$ の $r$ 次元部分空間として有限である。両者はそれぞれ $H(S),H(L)^\vee$ を含む。[辺の整数双対性](#lem-rhp13-edge-duality) により全ての共通部分の項が元の格子を含むからである。逆にそれぞれ $\pi^{-t}H(S),\pi^{-t}H(L)^\vee$ に含まれる。$\mathcal O$ は離散付値環であり、非零イデアルは最小付値の元で生成されるので PID である。[PID 上の部分加群の自由性](../../MOD/MOD2/index.md#thm-mod2-submodule-free) により、両者は有限自由加群であり、元の格子を含むので体上の次元も $d$ である。

終点の値を測る格子を $H^{\rm du}(L)=N_t(L)^\vee$ とする。ここで $\rm du$ は dual を表すラベルである。これは $G(x)\in\mathcal O$ が全ての $G\in N_t(L)$ について成立する $x\in V$ の格子である。双対を取ると包含が逆になるので、

$$
\pi^tH(L)\subset H^{\rm du}(L)\subset H(L).
$$

ここで $H(L)^{\vee\vee}=H(L)$ は基底と双対基底を二回取ることから従う。これで分母の許容と終点の縮小を区別できた。

<a id="def-rhp13-lp"></a>

<!-- formal-statement-start -->
> **定義（局所Hecke検出条件 LP）**
>
> 上の辺、値格子、双対ペアリングの設定で、$d=\dim_F V$ とし、$t,D,c$ を非負整数、$\kappa$ を $0\le\kappa\le1$ の実数、$c\ge4(D+1)$ とする。各終点 $L$ について、有限個の辺 $e_i=(S_i,L)$ と値 $F_i\in N_s(S_i)$（$1\le i\le M$）が存在し、次を満たすことを LP とする。
>
> 第一に、各 $F_i$ は他の終点 $L'\ne L$ への辺 $e'=(S_i,L')$ に対して
>
$$
F_i\in\pi^cR(e')
$$
>
> を満たす。第二に、非負整数 $n\ge(1-\kappa)d$、$\mathcal O$ 線形写像 $u:\mathcal O^n\to N_t(L)$、行列 $C\in M_{n\times M}(\mathcal O)$ が存在して、
>
$$
\sum_{i=1}^M C_{ji} b(F_i,u(z))=p^D z_j
\quad (1\le j\le n,\ z\in\mathcal O^n)
$$
>
> を満たす。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp13-lp -->
**定義の確認**

まず条件を分離して見る有限辺模型を作る。$V=F^2$、始点と終点の値格子、両端の許容格子を全て $\mathcal O^2$ とその通常の双対で取る。$A=t=0$ とする。始点は一つ、終点も一つ、辺も一本のみとする。これは実際の $W^2$ の全辺の集合ではなく、LP の代数条件を確認する模型である。

$F_1=pv_1,\ D=1,\ c=8,\ \kappa=1/2,\ n=M=1$ とし、$C=(1)$、$u(z)=zv_1^\vee$ とする。$F_1=pv_1\in N_s(S)=\mathcal O^2$ であり、他の終点がないので漏れ条件は満たされる。行列 $C$ は1行1列で、入力の評価をそのまま第一出力とする。$c=4(D+1)$、$n=(1-\kappa)d=1$。$u(z)$ は整数汎関数で、

$$
b(F_1,u(z))=pz
$$

だから全ての $z\in\mathcal O$ について検出条件も満たす。一方、同じ始点から別の終点への辺があり、その辺も $R(e')=\mathcal O^2$ だとすると、この $F_1$ は $\pi^8R(e')$ に属さない（第一座標の付値は2）。検出ができても漏れ条件が成立するとは限らない。

実際の辺集合に戻ると、$\kappa=1$ の場合には空の族と $n=M=0$ を選べば LP は成立する。しかしこれは像の方向を一つも保証しない。非自明な $\kappa<1$ の成立には、全辺に対する漏れの評価が必要になる。
<!-- definition-example-end -->

$\kappa$ は失ってよい方向の割合（原資料の share）であって、$p^D$ の付値とは別の量である。同じ $D$ でも $\kappa$ が小さいほど多くの方向が検出される。

## 5. 検出から像の大きさへ

LP の検出式がなぜ像の方向数を保証するかを調べる。ベクトルの線形包を体 $F$ で取ってから格子に戻す操作を使う。例えば $\mathcal O^2$ 内の $\mathcal O(\pi,0)$ を体で張ると $F(1,0)$ となり、格子に戻すと $\mathcal O(1,0)$ である。このように分母を許した上で元の格子に戻す操作が飽和である。

<a id="lem-rhp13-saturated-basis"></a>

<!-- formal-statement-start -->
> **補題（体部分空間に適合する格子基底）**
>
> $H$ を階数 $d$ の自由 $\mathcal O$ 加群、$FH=F\otimes_{\mathcal O} H$ を分数体に係数を拡張したベクトル空間、$U$ をその $n$ 次元部分空間とする。$H$ は自然に $FH$ に含まれるとみなす。$H$ の基底 $b_1,\ldots,b_d$ が存在して
>
$$
H\cap U=\bigoplus_{i=1}^n\mathcal O b_i.
$$
<!-- formal-statement-end -->

### 証明の見取り図

部分空間から一つのベクトルを選び、全座標の付値の最小値を引くことで単元座標を作る。その座標で基底を置き換え、残りの次元について繰り返す。

<!-- proof-start -->
### 証明

$n=0$ なら任意の基底でよい。$n>0$ の場合、$0\ne x\in U$ の座標の最小付値を $a$ として $b_1=\pi^{-a}x$ と置く。全座標が整数で、少なくとも一つが単元となる。

その座標に対応する元の基底を $b_1$ に置き換えれば、変換行列は単位行列の一列だけを $b_1$ の座標列に替えたものになる。その列で行列式を展開すると、置き換えた位置の単元座標（列の並べ替えによる符号を除く）が得られる。

余因子行列をこの単元で割った逆行列も $\mathcal O$ に係数を持つので、これは整数格子の基底変換である。

残りの基底の整数線形包を $H'$ とすれば $H=\mathcal O b_1\oplus H'$。$U$ の任意の元から $b_1$ 方向の成分を引くと $U\cap FH'$ に属するから

$$
U=Fb_1\oplus(U\cap FH').
$$

$H\cap U$ の元ではこの分解の第一係数が整数であり、残りも $H'$ に入る。従って

$$
H\cap U=\mathcal O b_1\oplus(H'\cap U).
$$

$U\cap FH'$ の次元は $n-1$。帰納法で $H'$ の基底を選び直すと結論を得る。
<!-- proof-end -->

<a id="thm-rhp13-lp-directions"></a>

<!-- formal-statement-start -->
> **定理（LPから良い基底方向への移行）**
>
> [局所Hecke検出条件 LP](#def-rhp13-lp) が成り立つとする。任意の終点 $L$ に対し $H^{\rm du}(L)$ の基底 $b_1,\ldots,b_d$ を選べて、ある整数 $n\ge(1-\kappa)d$ について
>
$$
p^D b_j\in\sum_{i=1}^M\mathcal O\,p^AF_i
\quad(1\le j\le n)
$$
>
> が成り立つ。さらに $e'=(S_i,L')$、$L'\ne L$ に対し
>
$$
p^AF_i\in\pi^cH^{\rm du}(L')
$$
>
> である。
<!-- formal-statement-end -->

### 証明の見取り図

検出式の各行から $n$ 本の独立なベクトルを取り出す。これらの体線形包に適合する格子基底を作り、検出式によってその $p^D$ 倍が元の整数線形包に入ることを示す。

<!-- proof-start -->
### 証明

まず $F_i\in R(e_i)$ であり、$G\in N_t(L)$ なら $G\in R'(e_i)$ である。[辺の整数双対性](#lem-rhp13-edge-duality) から $G(p^AF_i)\in\mathcal O$。従って $p^AF_i\in H^{\rm du}(L)$ となる。他の終点では $F_i\in\pi^cR(e')$ を使って同じ評価を行うと $G(p^AF_i)\in\pi^c\mathcal O$ となる。$\pi^{-c}p^AF_i$ が $H^{\rm du}(L')$ に入るという意味であり、漏れの主張が従う。

$H=H^{\rm du}(L)$ とする。$n=0$ の場合は任意の格子基底を選べば良い方向の主張は空であり、漏れは既に確認した。以下では $n>0$ とし、$\mathcal O^n$ の標準基底を $\epsilon_j$ として、

$$
\psi_j=\sum_i C_{ji}p^AF_i,\qquad
u_l=u(\epsilon_l)
$$

と置く。検出式に $z=\epsilon_l$ を代入する。まず和の各項に $u_l$ を作用させ、評価 $u_l(p^AF_i)$ を $b(F_i,u_l)$ と書けば、

$$
u_l(\psi_j)=\sum_{i=1}^M C_{ji}b(F_i,u(\epsilon_l))
=p^D\delta_{jl}
$$

となる。よって写像

$$
\Psi:H\to\mathcal O^n,\qquad
x\mapsto (u_l(x))_{l=1}^n
$$

は $\Psi(\psi_j)=p^D\epsilon_j$ を満たす。体上で $\sum_j a_j\psi_j=0$ とすると、$\Psi$ を適用して $p^Da_j=0$ となるので全て $a_j=0$。$U=\sum_j F\psi_j$ は $n$ 次元で、$\Psi$ の体への延長は $U$ 上単射である。

[体部分空間に適合する格子基底](#lem-rhp13-saturated-basis) を適用すると $H\cap U$ の基底 $b_1,\ldots,b_n$ を $H$ 全体の基底に拡張できる。$x\in H\cap U$ なら $\Psi(x)=(a_1,\ldots,a_n)$ は整数座標なので

$$
\Psi(p^Dx)=p^D(a_1,\ldots,a_n)
=\Psi\left(\sum_j a_j\psi_j\right).
$$

両辺の入力が $U$ に属するので単射性により $p^Dx=\sum_j a_j\psi_j$。各 $b_j$ に適用し、$\psi_j$ の定義に戻せば結論を得る。残りの基底方向は $d-n\le\kappa d$ 個である。
<!-- proof-end -->

この定理では $C$ の逆行列は必要ない。長方形の行列でも、検出式の右辺が対角形なら十分である。

## 6. 一辺のテストをまとめる

LP の対角検出式を直接作るのは難しい。代わりに整数係数の線形結合のうち少なくとも一つの係数が単元であるものが、あるテストで小さい付値として検出されればよい。

<a id="prop-rhp13-primitive-detection"></a>

<!-- formal-statement-start -->
> **命題（単元係数の検出から対角テストへ）**
>
> 非負整数 $D$、有限自由 $\mathcal O$ 加群 $J$ と整数線形写像 $\varphi_i:J\to\mathcal O$（$1\le i\le M$）を取る。任意の $a\in\mathcal O^M$ で少なくとも一つの $a_i$ が単元であるものについて、ある $G\in J$ が存在して
>
$$
v_\pi\left(\sum_i a_i\varphi_i(G)\right)\le2D
$$
>
> を満たすと仮定する。このとき整数線形写像 $u:\mathcal O^M\to J$ が存在して $\varphi_i(u(z))=p^Dz_i$ を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

[Smith標準形の存在](../../MOD/MOD2/index.md#thm-mod2-smith-normal-form) の離散付値環での消去を用い、評価行列を整数可逆な行操作・列操作で対角化する。大きすぎる指数や零行があれば、その行を取り出す単元係数の線形結合が仮定に反する。

<!-- proof-start -->
### 証明

$J$ の階数を $d_J$、基底を $g_1,\ldots,g_{d_J}$ とする。評価行列 $B$ は $M$ 行 $d_J$ 列で $B_{ij}=\varphi_i(g_j)$ と置く。$G=\sum_j z_jg_j$（$z\in\mathcal O^{d_J}$）の評価列は

$$
(\varphi_i(G))_{i=1}^M=Bz
$$

となる。したがって必要なのは $B$ の像が $p^D\mathcal O^M$ を含むことの確認である。行列が零でなければ非零成分の最小付値のものを第一行第一列に移し、単元倍して $\pi^a$ とする。他の全成分は $\pi^a$ の倍数だから、第一列の成分を第一行の整数倍を引いて消し、第一行の成分を第一列の整数倍を引いて消せる。残った小行列に同じ操作を施す。行や列が尽きるまで繰り返せば、行列は対角形（不足する対角は零）になる。全操作は整数可逆である。

対角形の第 $j$ 行が零、または $\pi^{a_j}$ で $a_j>2D$ なら、変換後の第 $j$ 座標を取る汎関数は元の出力座標に関して係数が全て整数である。行変換が整数可逆なのでその行のどれかは単元である。全て非単元なら剰余体で零行となり可逆でなくなるからである。この汎関数で全評価を測ると付値は常に $2D$ より大きくなり、仮定に反する。

従って全 $M$ 方向で対角指数は $2D$ 以下であり、対角形の像は $\pi^{2D}\mathcal O^M=p^D\mathcal O^M$ を含む。元の行変換はこの格子を保つため、元の評価写像の像も同じ格子を含む。

各標準基底 $\epsilon_l$ に対して評価ベクトルが $p^D\epsilon_l$ になる元 $G_l\in J$ を選び、$u(z)=\sum_l z_lG_l$ とすれば線形性から所望の式を得る。
<!-- proof-end -->

いま終点 $L$ に入る各辺 $e$ について、入力 $F_{e,i}\in N_s(\mathrm{src}(e))$（$1\le i\le n_e$）が LP の漏れ条件を満たすとする。各辺について単元係数を含む結合が検出でき、さらにそのテスト $G\in N_t(L)$ が他の辺の $R'(e')$ の $\pi^c$ 倍に入ると仮定する。

任意の全係数列で単元係数を一つ含むブロック $e_0$ を選ぶ。その辺のテストを使うと、$e_0$ の寄与の付値は $2D$ 以下で、他の辺の寄与は [辺の整数双対性](#lem-rhp13-edge-duality) から $c$ 以上になる。$c>2D$ だから和の付値は $e_0$ の寄与の付値に等しい。実際 $x=\pi^a u$、$y\in\pi^{a+1}\mathcal O$、$u$ が単元なら $x+y=\pi^a(u+\pi z)$ であり括弧内は単元である。

全評価を並べた写像に [単元係数の検出から対角テストへ](#prop-rhp13-primitive-detection) を適用できる。具体的には $J=N_t(L)$ とし、各評価は

$$
\varphi_{e,i}(G)=b(F_{e,i},G)
$$

とする。$F_{e,i}\in R(e)$、$G\in R'(e)$ なので [辺の整数双対性](#lem-rhp13-edge-duality) により整数値を取り、$J$ は第4節で確認した有限自由格子である。

結果の $n=\sum_e n_e$ が $(1-\kappa)d$ 以上なら、$C$ を単位行列とした LP の検出式を得る。格子の構成と評価が $\mathrm{GL}_k(K)$ に関して共変である場合は、基底変換で固定終点から任意の終点へテストを移せる。これが原資料の一辺への還元である。

[終点を固定した辺の個数](#prop-rhp13-edge-count) より、全ての辺で $n_e\ge\rho d/q^{r(k-r)}$ が保証されれば

$$
\sum_e n_e\ge B_{k,r}(q)\frac{\rho d}{q^{r(k-r)}}\ge \rho d.
$$

従って $0\le\rho\le1$ のとき $\kappa=1-\rho$ と選べる。ここでは各辺で本当に独立なテストが作れることが入力であり、単なる辺の個数だけで非退化性を結論してはいない。

## 7. 余長という損失

自由格子 $H$ と部分加群 $J$ の差を測るために、商 $H/J$ に残った $\pi$ の冪ごとの層を数える。$J$ が $\pi^aH$ を含めば、商 $Q$ は $\pi^aQ=0$ を満たす。各層 $\pi^iQ/\pi^{i+1}Q$ は $\pi$ が零として作用するので剰余体上の有限次元空間である。その次元の和をこの商の長さ（余長）として測る。例えば $\mathcal O/\pi^a\mathcal O$ の各層は $0\le i<a$ で一次元だから長さは $a$ である。

[基本因子](../../MOD/MOD2/index.md#def-mod2-elementary-divisor) はこの場合、一様化元の冪として現れる。例えば対角指数が $a$ の方向の商は $\mathcal O/\pi^a\mathcal O$ である。

像が体上で全階数でないときも、$p^mH$ を加えれば有限の余長が得られる。これは切断して見た損失である。

<a id="prop-rhp13-truncated-loss"></a>

<!-- formal-statement-start -->
> **命題（良い方向による切断余長の上界）**
>
> $H$ を階数 $d$ の自由 $\mathcal O$ 加群、$J\subset H$ を部分加群とする。ある基底 $b_1,\ldots,b_d$ の最初の $n$ 方向で $p^Db_j\in J$ と仮定する。$D,m\ge0$ を整数とし、$0\le n\le d$ とする。このとき
>
$$
\operatorname{length}_{\mathcal O}\bigl(H/(J+p^mH)\bigr)
\le 2n\min(D,m)+2(d-n)m.
$$
<!-- formal-statement-end -->

### 証明の見取り図

良い方向は $p^D$ と $p^m$ のうち小さい指数で、残りは $p^m$ で抑える。商をこれらの対角格子の商からの全射として評価する。

<!-- proof-start -->
### 証明

$J+p^mH$ は、最初の $n$ 方向の $p^{\min(D,m)}b_j$ と、残りの $p^m b_j$ を含む。その整数線形包を $J_0$ とすると $J_0\subset J+p^mH$ であり、自然な商写像 $H/J_0\to H/(J+p^mH)$ は全射である。

$H/J_0$ の各基底方向は独立に商を取れるため、最初の $n$ 方向は $\mathcal O/\pi^{2\min(D,m)}\mathcal O$、残りは $\mathcal O/\pi^{2m}\mathcal O$ の直和となる。各 $\pi$ の冪の層の次元は各成分の次元の和であるから、長さは右辺そのものである。

全射は各 $i$ の $\pi^i$ 倍の部分加群を全射に移し、次の層も全射に移す。そのため誘導される層ごとの線形写像も全射であり、商の長さは増えない。これで結論が従う。
<!-- proof-end -->

[LPから良い基底方向への移行](#thm-rhp13-lp-directions) をこの命題に適用すると、固定終点で $J=\sum_i\mathcal O p^AF_i$ の切断余長は高々 $2dD+2\kappa dm$ となる。ただし実際の保型形式の格子では、複数の終点と軌道を同時に扱う必要があり、漏れの処理とレベルの比較が残る。RHP15 でこの大域化を調べる。

## 8. 表現の非退化性を供給する問題

### 8.1 交互の位置と単項式

Frobenius の各位置 $s$ に変数 $x_{b,s}$（$1\le b\le k$、$s=0,\ldots,N-1$）を置く。ここで $b$ は変数番号で、前節までのペアリング $b(F_0,G)$ とは別の記号である。

短縮Lean版では各位置に同じ次数 $n$ の斉次多項式（全単項式の指数の和が $n$ の多項式）を置き、偶数位置では行列 $g$ の $\sigma^s$ による像を、奇数位置ではその逆転置を用いる。

逆転置が必要なのは、汎関数 $\ell$ の変換が

$$
(g\ell)(v)=\ell(g^{-1}v)
$$

だからである。列で汎関数の係数を書くと $(g^{-1})^{\mathsf T}$ が作用する。偶数位置と奇数位置が同じ変換をするわけではない。

例えば $k=2,n=2$ では一位置の単項式は $x_1^2,x_1x_2,x_2^2$ の三つ。二位置ではこれらの積が9個である。次数 $n$ を $k$ 個の非負指数に割り振ると、一位置の単項式数は $\binom{n+k-1}{k-1}$。これは $n$ 個の印と $k-1$ 個の区切りの順序を数えると分かる。独立な $N$ 位置ではその $N$ 乗になる。

最高重み表現の一般の場合には小行列式の積に関係式がある。例えば二行四列の行列の二列小行列式を $\Delta_{ij}=a_ib_j-a_jb_i$ とすると、

$$
\Delta_{13}\Delta_{24}
=\Delta_{12}\Delta_{34}+\Delta_{14}\Delta_{23}.
$$

右辺を展開すると

$$
a_1a_2b_3b_4-a_1a_4b_2b_3
-a_2a_3b_1b_4+a_3a_4b_1b_2
$$

となり、左辺と一致する。このように関係式で積を特定の順序の積へ直す操作が標準単項式の理論への入口である。関係式一つだけでは一般の基底性は証明できない。

分岐則は表現を小さい行列群に制限したときに、どの成分がどれだけ現れるかを記述する。例えば一位置の二変数の次数 $n$ の斉次多項式は、対角行列 $\operatorname{diag}(a,b)$（$a,b\in F^\times$）への制限で各 $x_1^ix_2^{n-i}$ が $a^ib^{n-i}$ 倍される（ここでは通常の変数置換の符号約束）。$i=0,\ldots,n$ の各成分は一次元で、合計 $n+1$。より高い階数ではこの分解に現れる重みの並びを制御する Pieri 則や分岐則が必要になる。一般の整数基底や係数分母の保証はこの例の直接の帰結ではない。

### 8.2 二つの原資料の役割

Adriazola 固定版 §12 では LP の条件を用いて一辺の検出に還元し、記号 LPprime で呼ばれる損失側の機構を研究している。そこで小さい素数の一様評価と中程度の素数の重み窓上の平均評価を区別する。前者では記号空間の階数とねじれた Fock ペアリングの検出、後者では区間ごとの悪い方向の割合が必要になる。固定版の三入力 (A)/(B)/(C) は一般には当該節だけで証明されていない。

Sernau の固定版では別の整理を取る。Frobenius の周期 $N$、$P$ を $p$ の冪、$q=P^N$ とし、同じ次数 $n$ の位置別単項式を使う。実際の辺の座標データと作用素の移送の仮定のもと、定理 elementary_divisors_length は離散付値環における切断余長を評価する。$0<r\le k/2$、$0<\theta\le1$ に加えて

$$
n^4\le q,\qquad
(Nk\log(q)/\theta)^5 P^{3r}\le n
$$

という大きさの条件が必要である。$p$ は標数0の係数環の非単元とする。これらの数値条件だけではなく、原定理の局所データと作用の適合条件も必要である。原定理では $f$ は有限自由加群からの線形写像、$L=\operatorname{im} f$、$Yf=fA$（ここでの $A$ は辺作用素であり、第3節の重み上界 $A$ とは別）であり、$Y$ が $L$ を保つことと、ある非負整数 $l$ による

$$
\operatorname{length}_{\mathcal O}
\bigl(L/(YL+p^m L)\bigr)
\le l\operatorname{length}_{\mathcal O}(\mathcal O/p\mathcal O)
$$

$$
l\le (3c_{\rm div}+\theta m)|X||I|,
\qquad
c_{\rm div}=Nn\left(P^{-2r}+\frac{r^2}{kP}\right)
$$

を結論する。$X$ は格子代表の有限集合、$I$ は単項式と残りの表現の基底添字を組み合わせた有限集合である。係数環をより一般の付値整域とした版では、長さでなく ColengthDvd という行列式の整除性による評価を使う。

この形は本講の切断余長の上界と比較できる。$m$ に依存する項は失われる方向の割合、定数項は整除性の損失に対応する。ただし原定理は LP のパラメータをそのまま使っておらず、$|X||I|$ が像 $L$ の階数に等しいとも限らない。両者を同じ定理とみなさない。次講はこの定量評価がどのような表現論・組合せ論・双対評価から得られるかを扱う。

## 9. 演習

### Level A

<a id="ex-rhp13-a1"></a>

#### A1. 辺の数

$q=5^2,k=3,r=1$ で固定終点に入る辺の数を求め、下界 $q^{r(k-r)}$ と比較せよ。

- Level: A
- ID: RHP13-A1

<!-- solution-start -->
**詳細解答。** [終点を固定した辺の個数](#prop-rhp13-edge-count) に $q=25,k=3,r=1$ を代入する。

$$
B_{3,1}(25)=\frac{25^3-1}{25-1}
=25^2+25+1=651.
$$

下界は $25^2=625$ なので差は26である。余次元1の部分空間を数えるため、零でない汎関数を $24$ 個の非零スカラー倍で割っている。
<!-- solution-end -->

<a id="ex-rhp13-a2"></a>

#### A2. 中点の双対

三次元の重み格子で $h=(2,0,-1)$、$A=2$ とする。$R(e),R'(e)$ の基底指数を求め、第三方向のペアリングを計算せよ。

- Level: A
- ID: RHP13-A2

<!-- solution-start -->
**詳細解答。** [規格化された辺のペアリング](#def-rhp13-edge-pair) の指数はそれぞれ $h_i-A$ と $-h_i-A$。

$$
(h_i-A)_i=(0,-2,-3),\qquad
(-h_i-A)_i=(-4,-2,-1).
$$

第三方向では $b(\pi^{-3}v_3,\pi^{-1}v_3^\vee)=\pi^{4-3-1}=1$。終点の双対の第三指数は $-2h_3=2$ で、$2\ge-1$ だから第三方向も包含を満たす。負の指数を許す必要がある。
<!-- solution-end -->

<a id="ex-rhp13-a3"></a>

#### A3. LPの割合

$d=12,\kappa=1/4,D=2$ とする。LP が要求する検出方向の最小数、漏れ指数 $c$ の最小値、良い方向の保証の $\pi$ 指数を求めよ。

- Level: A
- ID: RHP13-A3

<!-- solution-start -->
**詳細解答。** [局所Hecke検出条件 LP](#def-rhp13-lp) により $n\ge(1-1/4)12=9$、$c\ge4(2+1)=12$。[LPから良い基底方向への移行](#thm-rhp13-lp-directions) により良い方向は $p^2=\pi^4$ 倍で回復する。例外方向は最大3個であり、指数12とは別の数である。
<!-- solution-end -->

<a id="ex-rhp13-a4"></a>

#### A4. 階数不足と余長

$H=\mathcal O^3$、$J=\pi H_1+\pi^5H_2$ とする。$H_i$ は標準基底の第 $i$ 方向の整数線形包である。$m=2$ の切断余長を求めよ。

- Level: A
- ID: RHP13-A4

<!-- solution-start -->
**詳細解答。** 切断後の商の各層を数える。$p^m=\pi^4$ なので $J+p^mH$ の各指数は $\min(1,4)=1$、$\min(5,4)=4$、第三方向は $4$。商は $\mathcal O/\pi\mathcal O$ と $\mathcal O/\pi^4\mathcal O$ 二個の直和である。層の数を足すと $1+4+4=9$。$J$ 自体は体上でも全階数ではないが切断余長は有限である。
<!-- solution-end -->

### Level B

<a id="ex-rhp13-b1"></a>

#### B1. 飽和と検出式

$H=\mathcal O^2$、$\psi_1=\pi^2(v_1+\pi v_2)$、$u_1$ を第一座標の評価とする。$u_1(\psi_1)=p$ を確認し、$F\psi_1\cap H$ の基底を求め、$p$ 倍が $\mathcal O\psi_1$ に入ることを示せ。

- Level: B
- ID: RHP13-B1

<!-- solution-start -->
**詳細解答。** $u_1(\psi_1)=\pi^2=p$ である。体線形包の元は $a(v_1+\pi v_2)$ と書け、第一座標が $a$ なので整数格子に入る必要十分条件は $a\in\mathcal O$。従って飽和の基底は $b_1=v_1+\pi v_2$ である。$b_1,v_2$ の変換行列は

$$
\begin{pmatrix}1&0\\\pi&1\end{pmatrix}
$$

である。各列は $b_1,v_2$ の元の基底に関する座標を表し、行列式は1、逆行列は下左成分を $-\pi$ に替えた整数行列となる。従って整数基底となり、$pb_1=\psi_1$ だから [LPから良い基底方向への移行](#thm-rhp13-lp-directions) の結論がこの場合に成立している。
<!-- solution-end -->

<a id="ex-rhp13-b2"></a>

#### B2. テストの存在と失敗

評価行列が $B=\begin{pmatrix}\pi&\pi\\0&\pi^2\end{pmatrix}$ であるとき、$D=1$ の対角テスト行列 $U$ を求めよ。$D=0$ が不可能である理由も述べよ。

- Level: B
- ID: RHP13-B2

<!-- solution-start -->
**詳細解答。** $B(x,y)^{\mathsf T}=(\pi(x+y),\pi^2y)^{\mathsf T}$。$p(1,0)$ を得るには $y=0,x=\pi$、$p(0,1)$ を得るには $y=1,x=-1$ を選べる。従って

$$
U=\begin{pmatrix}\pi&-1\\0&1\end{pmatrix},\qquad
BU=\begin{pmatrix}\pi^2&0\\0&\pi^2\end{pmatrix}.
$$

$D=0$ では単元係数の行 $(0,1)$ で全出力を測ると必ず $\pi^2$ の倍数である。付値0以下の値が得られず [単元係数の検出から対角テストへ](#prop-rhp13-primitive-detection) の仮定も結論も成立しない。
<!-- solution-end -->

<a id="ex-rhp13-b3"></a>

#### B3. 辺間の漏れ

二辺のテストの評価行列を $B=\begin{pmatrix}p&\pi^8\\\pi^8&p\end{pmatrix}$ とする。各辺の対角成分の付値と漏れの付値を求め、任意の単元係数を含む行の結合が付値2以下で検出できることを示せ。両方の非対角成分を $\pi^8$ から $p$ に変えた場合はどうなるか。

- Level: B
- ID: RHP13-B3

<!-- solution-start -->
**詳細解答。** 対角成分は $p=\pi^2$ なので付値2、漏れは8。係数 $(a,b)$ で $a$ が単元なら第一列の評価 $ap+b\pi^8$ は $\pi^2(a+b\pi^6)$。括弧内は単元なので付値2。$b$ が単元なら第二列で同じ計算を行い、$\pi^2(a\pi^6+b)$ の付値が2となる。従って [単元係数の検出から対角テストへ](#prop-rhp13-primitive-detection) で $D=1$ が使える。

全成分が $p$ なら行の結合 $(1,-1)$ は全列を零にする。付値は $+\infty$ であり、対角成分が非零というだけでは検出を保証できない。漏れを高い付値にする仮定が壊れた。
<!-- solution-end -->

<a id="ex-rhp13-b4"></a>

#### B4. 一位置の重み数え上げ

三変数の次数4の斉次単項式で、第三変数の次数がちょうど $j$ である個数を $0\le j\le4$ について求めよ。二位置それぞれで次数4とし、第三変数の次数を制限しない場合の全単項式数も求めよ。

- Level: B
- ID: RHP13-B4

<!-- solution-start -->
**詳細解答。** 第三変数の次数を $j$ に固定すると残りの二指数の和は $4-j$。第一指数を $0,\ldots,4-j$ と選べば第二指数が決まるため個数は $5-j$。順に $5,4,3,2,1$、合計15である。これは $\binom{6}{2}=15$ と一致する。独立二位置なら各位置の単項式の組が基底を添字付けるので $15^2=225$ 個である。これらの個数だけでは異なる辺のテストの独立性は分からない。
<!-- solution-end -->

### Level C

<a id="ex-rhp13-c1"></a>

#### C1. 検出から切断余長まで

階数6の格子 $H$ に対し、ある終点で LP が $D=2,\kappa=1/3,c=12$ で成立したとする。四方向を検出できる最悪の場合を考え、$m=5$ の切断余長の保証を求めよ。さらに、基底に関して像 $J$ の指数が $(1,2,4,4,11,+\infty)$ であった場合の実際の余長を計算せよ。指数は全て $\pi$ に関するもので、無限大は零方向を表す。

- Level: C
- ID: RHP13-C1

<!-- solution-start -->
**詳細解答。** [LPから良い基底方向への移行](#thm-rhp13-lp-directions) から少なくとも $(1-1/3)6=4$ 方向で $p^2=\pi^4$ 倍が像に入る。漏れ指数の条件は $12=4(2+1)$ なので満たす。

[良い方向による切断余長の上界](#prop-rhp13-truncated-loss) に $d=6,n=4,D=2,m=5$ を代入する。

$$
2\cdot4\min(2,5)+2(6-4)5=36.
$$

指定した像では $p^5H=\pi^{10}H$ を加えると指数は $(1,2,4,4,10,10)$ となる。最初の四方向はいずれも4以下なので検出の帰結と矛盾しない。各方向の商の層数を足し、

$$
1+2+4+4+10+10=31\le36.
$$

となる。保証は上界であって等号を強制しない。またこれは固定終点の像の評価であり、実際の大域的 Hecke 作用素については漏れ条件を用いた貼り合わせが別途必要である。
<!-- solution-end -->

## 10. 次講へ

本講では LP の条件から局所的な像の方向数と切断余長を得た。RHP14 では、LP を供給する三つの評価機構、すなわち記号空間の階数、ねじれた Fock ペアリングによる検出、重み窓での基本因子の平均評価を分けて扱う。

### 参考文献

- J. Adriazola, *The Alpöge Proof of the Riemann Hypothesis*, 2026-11-24 固定版 [§12 The loss](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec12_loss.tex)（LP、perfect、smithlocal、smith、assembly）。
- L. Sernau, grh-lean 固定版 [TwistingData](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/TwistingData.lean)、[Edges](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/Edges.lean)、[ElementaryDivisorTheorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean)、[HeckeEdges](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean)。
