# RHP49 K1の二経路・K理論とエタール比較の原典

## 1. 何を評価しているのか

[RHP28](../RHP28/index.md) と [RHP29](../RHP29/index.md) では、数体のコホモロジー群の位数を、その生成元数と指数に分けて評価しました。ここでは、その評価の適用条件を原典まで遡り、円分体に含まれるCM体の奇成分を扱う別経路と比較します。K1は旧稿における証明責務の名称であり、代数的K群の第1群 $K_1$ を意味しません。

全虚数体 $L$（実数への体埋め込みを持たない数体）の次数を $d=[L:\mathbb Q]$、絶対判別式を $D=|\Delta_L|$、素数 $p$ 上の全有限素点の集合を $S$ とします。

旧稿の経路では、[偶数次K群との同定](../RHP28/index.md#prop-rhp28-even-k-comparison) の仮定として、奇 $p$ なら $\mu_p\subset L$、$p=2$ なら $\mu_4\subset L$ を課します。$\mu_j$ は1の $j$ 乗根の群です。

整数 $e\ge1$ に対し、$\mathbb Z_p(e+1)$ は $p$ 進整数環に円分指標の $(e+1)$ 乗で作用させるTate twistです。

$G_{L,S}$ は $S$ の外で不分岐な最大拡大のGalois群です。比較したい群は

$$
A=H^2(G_{L,S},\mathbb Z_p(e+1))
$$

です。旧稿の目標は $\log|A|\le\exp((2ed)^{150}\log(2D))$ です。一方、可読Lean版ではCM体（全実数体の全虚二次拡大）上の捻り付きコサイクルの奇成分の長さを、一つの整数の付値で同時に抑えます。この二つの群の同型を最初から仮定してはいけません。

## 2. 比較定理の係数と小素数

[Schmidt, Proposition 2.3](https://www.mathi.uni-heidelberg.de/~schmidt/papers/kpi1.pdf) の証明は、最大pro-$p$ 商から全Galois群を経由してエタールコホモロジーに移る二つの写像を扱います。係数は離散 $p$ 準素加群（各元が $p$ の冪で零になる加群）であり、作用が最大pro-$p$ 商を経由する場合です。$S$ が全 $p$ 上素点を含み、奇 $p$ または全虚数体であることが必要です。

有限係数 $M_n=\mathbb Z/p^n(e+1)$ の作用は円分指標の $(e+1)$ 乗です。奇 $p$ で $\mu_p\subset L$ なら円分指標の像は法 $p$ で1です。$p=2$ で $\mu_4\subset L$ なら法4で1です。前者の法 $p^n$ の核は位数 $p^{n-1}$、後者の法 $2^n$ の核は $n\ge2$ で位数 $2^{n-2}$ です。したがってどちらも有限 $p$ 群です。法2だけでも単元群は2群ですが、旧稿の仮定を弱める必要はありません。

例えば $p=3,n=2$ の法9で1 modulo 3の単元は $1,4,7$ で、$4^2=7,4^3=1$ です。$p=2,n=3$ では法8で1 modulo 4の単元は $1,5$ で、$5^2=1$ です。従って両例で係数の作用は有限 $p$ 群を経由できます。

[有限係数比較と逆極限による偶数次K群との同定](../RHP28/index.md#prop-rhp28-even-k-comparison) の順序は、各 $n$ の比較、一次導来逆極限の消滅、整数係数比較です。有限な $H^1(-,M_n)$ の固定段における像は下降する有限部分群列なので安定します。従って次数2のMilnor完全列の余分な項が零になります。ただし各段の有限性だけから極限の有限性は導けません。

[Weibel, The K-book, VI.8, Theorems 8.2, 8.4](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf) では、全虚数体なら2も含めて、正の偶数次数について

$$
K_{2e}(\mathcal O_L)_{(p)}
\simeq H^2_{\mathrm{et}}(\mathcal O_L[1/p],\mathbb Z_p(e+1))
$$

です。左辺の丸括弧は $p$ での局所化です。正偶数次K群は有限なので、その局所化は $p$ 準素部分に一致します。例えば $\mathbb Z/12$ の2での局所化は $\mathbb Z/4$、3での局所化は $\mathbb Z/3$ です。次数 $2e$ と捻り $e+1$ を混同すると異なる群を比較することになります。

## 3. 安定範囲と核の費用を別々に数える

$i=2e$ とし、行列サイズを $N=2i+1$ とします。[RHP29のホモロジーからのK群消去整数](../RHP29/index.md#prop-rhp29-k-annihilator) では、安定ホモロジーへの移行、有限指数移送、Hurewicz写像の核という三つの段階を分離しました。[Bayer-Fluckiger・Emery・Houriet, §3.1](https://arxiv.org/abs/1406.5953) は van der Kallen・Maazen の安定性を $i>1,N\ge2i+1$ で使用します。今回は $i=2e\ge2$ なので範囲内です。ただし同論文の式(3.1)は小素数を除いたねじれの位数の比較であり、2や3を含む全ねじれの比較ではありません。ここでは同論文の幾何的評価だけを利用し、レベル3のねじれなし部分群への移送と下記の核の評価を別に使います。

[Mathew, Theorem 6.3](https://arxiv.org/abs/1501.07561) は連結な無限ループ空間の場合（原典の連結性パラメータ $m=1$）に、Hurewicz核の $p$ 準素部分を消去する冪指数として次を与えます。

$$
h_2(i)=\left\lceil\frac{i-1}{2}\right\rceil+3,\qquad
h_p(i)=\left\lceil\frac{i+2}{2p-2}\right\rceil+1\quad(p>2).
$$

$i\ge2$ なら $h_2(i)\le i+2$、$p>2$ なら $h_p(i)\le i+3$ です。前者は $(i-1)/2\le i-1$、後者は $(i+2)/(2p-2)\le i+2$ と右辺が整数であることから従います。よって旧稿の $i+4$ は両方を支配します。$i=2$ なら $h_2=4,h_3=2$ です。大きな素数で成立するHurewicz同型を2や3へ無条件に使う必要はありません。

ここで消去整数とは、群のすべての元を整数倍で零にする正整数です。$v_p(J)$ は正整数 $J$ を割り切る最大の $p$ 冪の指数です。有限Abel $p$ 群とは位数が $p$ の冪である可換有限群です。

$pA=\{pa:a\in A\}$ とすると商 $A/pA$ は $p$ 倍で零になるので $\mathbb F_p=\mathbb Z/p$ 上のベクトル空間です。

[生成元数と指数による位数評価](../RHP28/index.md#prop-rhp28-generator-exponent) により、その次元が最小生成元数です。写像の像だけを消去しても、元は核に残る可能性があります。

<a id="prop-rhp49-valuation-budget"></a>
<!-- formal-statement-start -->
> **命題（消去整数の付値予算）**
>
> $A$ を有限Abel $p$ 群、$f:A\to B$ をAbel群の準同型とする。
> 生成元数を $r=\dim_{\mathbb F_p} A/pA$ とする。
> 正整数 $J$ と非負整数 $h$ が
>
$$
Jf(A)=0,\qquad p^h\ker f=0
$$
>
> を満たすと仮定する。このとき
>
$$
\log|A|\le r(h+v_p(J))\log p .
$$
<!-- formal-statement-end -->

### 証明の見取り図

像を消去すると元が核へ移ります。核の消去を追加し、最後に生成元数を使います。

<!-- proof-start -->
### 証明

任意の $a\in A$ に対して $f(Ja)=Jf(a)=0$ です。よって $Ja\in\ker f$ であり、$p^hJa=0$ です。

$J=p^vJ'$、$v=v_p(J)$、$p\nmid J'$ と分解します。有限 $p$ 群上で $J'$ 倍は可逆です。実際、$p^sA=0$ となる $s$ を取れば、Bezout等式から $bJ'+cp^s=1$ となる整数 $b,c$ があり、$bJ'a=a$ です。

従って $p^{h+v}A=0$ です。[生成元数と指数による位数評価](../RHP28/index.md#prop-rhp28-generator-exponent) を指数上界 $p^{h+v}$ に適用すると $|A|\le p^{r(h+v)}$ となり、対数を取れば結論です。
<!-- proof-end -->

直接例として、$A=\mathbb Z/8\oplus\mathbb Z/4$ から $\mathbb Z/2$ への第一成分の還元を取ります。像は2で消え、核は $\mathbb Z/4\oplus\mathbb Z/4$ なので4で消えます。写像は $f(a,b)=a\bmod 2$ であり、核の第一成分は $2\mathbb Z/8$ です。商 $A/pA$ は $(\mathbb Z/2)^2$ なので $r=2$ です。$h=2,J=2,v_2(J)=1$ を代入すると

$$
|A|=8\cdot4=32\le 2^{2(2+1)}=64 .
$$

像だけの2倍では $(1,0)$ は消えません。

## 4. 絶対定数を再計算する

旧稿で $u=id\ge4,Y=\log(2D)$ と置く理由は、次数と判別式だけに依存する上界を作るためです。以下は [絶対定数による条件付き一様評価](../RHP29/index.md#prop-rhp29-uniform-bound) の最終段を、個々の外部入力から区別した計算です。

$H$ を [レベル3合同部分群](../RHP29/index.md#prop-rhp29-level-three)（法3の還元写像の核）、$I=[\mathrm{GL}_N(\mathcal O_L):H]$ をその指数とします。

$T=|H_i(H,\mathbb Z)_{\rm tors}|$ を整数係数の第 $i$ ホモロジーのねじれ部分の位数とします。$\mathcal O_L$ は $L$ の整数環です。

[有限指数移送による消去](../RHP29/index.md#prop-rhp29-transfer) により像は $IT$ で消去されます。$p=3$ で $I$ の3部分を捨ててはいけません。

<a id="prop-rhp49-constant-check"></a>
<!-- formal-statement-start -->
> **命題（旧K理論経路の定数吸収）**
>
> 素数 $p$、整数 $i\ge2,I,T\ge1,u\ge4$、実数 $Y\ge\log2$、$B\ge1$、有限Abel $p$ 群 $A$ を取り、次を仮定する。
>
$$
r\le u^4Y,\quad \log B\le u^{23}Y,\quad
(i+4)\log p+\log I+\log T\le Bu^3.
$$
>
> ただし $r=\dim_{\mathbb F_p}A/pA$ であり、$p^{i+4}IT$ が $A$ を消去するとする。このとき $\log|A|\le\exp(u^{24}Y)$。
<!-- formal-statement-end -->

### 証明の見取り図

生成元数と消去整数の対数を掛け、残る多項式因子を指数の差へ吸収します。

<!-- proof-start -->
### 証明

[消去整数の付値予算](#prop-rhp49-valuation-budget) を零写像に適用します。$p$ 準素部分の対数は消去整数全体の対数以下なので

$$
\log|A|\le r\log(p^{i+4}IT)
\le u^7Y\exp(u^{23}Y).
$$

$u\ge4$ より $\log u\le u$、$Y>0$ より $\log Y\le Y$ です。また $u^{24}-u^{23}=u^{23}(u-1)\ge 1+14u$ であり、$Y\ge\log2>1/2$ なので

$$
7\log u+\log Y
\le7u+Y\le (u^{24}-u^{23})Y.
$$

指数関数を取って先の式に代入すれば結論を得ます。さらに $u^{24}\le u^{150}$ です。
<!-- proof-end -->

旧稿では $B=I(1+M)^{(s+1)^2}$、$s=dN^2/2$ としています。$M$ は最短ベクトルを同時に移せる有限集合の大きさです。[最短集合による旗の計数](../RHP29/index.md#prop-rhp29-flag-count) と [境界行列の列ノルムによるねじれ評価](../RHP29/index.md#prop-rhp29-boundary-torsion) が必要になります。$N=2i+1$、$dN\le3u\le u^2$、$s+1\le u^4$ から、[Bayer-Fluckiger・Emery・Houriet, Corollary 5.2](https://arxiv.org/abs/1406.5953) の自由格子・$N\ge5,L\ne\mathbb Q$ という条件を満たします。原典の有限集合評価は

$$
M\le N^{3N^2d^2}d^{5N^3d^4}D^{9N^3d^3}.
$$

$\log N,\log d\le2\log u\le2u$、$N^3d^4\le(dN)^4\le u^8$、$N^3d^3\le u^6$ なので

$$
\begin{aligned}
\log(1+M)
&\le\log2+6u^5+10u^9+9u^6Y\\
&\le Y(1+12u^5+20u^9+9u^6)
\le u^{13}Y .
\end{aligned}
$$

第二行では $Y>1/2$、最後は $42u^9\le u^{13}$（$u\ge4$）を使いました。この上界を代入すると

$$
\log B\le u^5+u^{21}Y\le u^{23}Y.
$$

ここでは [レベル3合同部分群の指数評価](../RHP29/index.md#prop-rhp29-level-three) から $\log I\le dN^2\log3\le u^5$ を使い、$(s+1)^2\le u^8$ を掛けました。

最後の不等式は $u^5\le2u^5Y\le u^{21}Y$ と $2\le u^2$ によります。

[生成元数の一様評価と指数への帰着](../RHP28/index.md#prop-rhp28-uniform) と同じ根の条件を使います。奇 $p$ では $\mathbb Q(\mu_p)\subset L$ です。

円分体の $\mathbb Q$ 上の基底と $L$ の円分体上の基底の積が $L$ の $\mathbb Q$ 上の基底になるので

$$
d=[L:\mathbb Q(\mu_p)](p-1).
$$

従って $p-1\mid d$、$p\le d+1\le id=u$ です。$p=2$ でも $u\ge4$ から $p\le u$ です。また [境界行列の列ノルムによるねじれ評価](../RHP29/index.md#prop-rhp29-boundary-torsion) の $\log T\le B\log(i+2)$、$\log I\le I\le B$、$i+4\le2u$ より

$$
(i+4)\log p+\log I+\log T
\le B(2u\log u+1+\log(i+2))\le Bu^3.
$$

最後は $\log u\le u$、$i+2\le u+2$、$\log(u+2)\le u+2$ と $2u^2+u+3\le u^3$（$u\ge4$）を使います。これは定数の計算を閉じますが、幾何的な有限集合の原典の適用を置き換えません。

## 5. 円分体の奇成分による経路

[Sernau可読版の OddSha.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/OddSha.lean) の最終補題は、円分体 $\mathbb Q(\mu_N)$ に埋め込まれるCM体 $E$ を対象にします。

CM体とは全実数体の全虚二次拡大であり、複素共役による成分の分離を利用します。

以下で $\ell$ は素数、$O$ は $\mathbb Q_\ell$ の有限拡大の整数環、$\varpi$ はその素元、$\nu\ge1$ は有限係数の深さです。$v_O(\varpi)=1$ とする通常の整数値付値を使います。$G_E$ は $E$ の絶対Galois群です。

1コサイクルとは $z(gg')=z(g)+g\cdot z(g')$ を満たす写像です。係数の $(-e)$ は円分指標の $-e$ 乗で作用させる捻りを表します。

具体的には [Liu v2, §24.1, pp.299–300](https://arxiv.org/abs/2611.38136v2) の $Z^-_{e,\nu}$ は連続1コサイクル $z:G_E\to(O/\ell^\nu O)(-e)$ で、$\ell$ 以外の惰性群上で零になるものです。

$e>0$ では複素共役 $c$ による $z(cgc^{-1})=-z(g)$ と、$\ell$ 上の各分解群 $D_v$ の円分指標の核上での消滅を要求します。

$e=0$ では $\ell$ 上の惰性群でも零とし、符号条件は課しません。

このように有限係数の1コサイクルそのものを数えるので、旧稿の整数係数H²とは異なります。

$e=0$ では係数作用が自明であり、コサイクルは全素点で不分岐な準同型になります。大域相互法則により類群からの準同型として表されます。

類群が巡回群の積で各位数が $d_j$ なら、その準同型は各巡回生成元の像で決まり、像は $d_j$ 倍で零となる必要があります。

例えば $O=\mathbb Z_2$、類群が $\mathbb Z/4\oplus\mathbb Z/6$、$\nu=3$ なら $\mathbb Z/8$ 内の4倍で零になる元は4個、6倍で零になる元は2個なので長さは $2+1=3=v_2(24)$ です。

一般の離散付値環では、類数 $h_E$ に対し長さは

$$
\sum_j\min(\nu v_O(\ell),v_O(d_j))\le \sum_j v_O(d_j)=v_O(h_E)
$$

となります。

整数 $t$ を捻りの上限、$y=N+t+3$ として、同補題は一つの正整数 $X$ が

$$
X\le 2^{4y^{27}}h_E
$$

を満たし、すべての素数 $\ell$、十分な1の根を含む所定の $\ell$ 進整数係数環 $O$、$0\le e<t$ と有限係数段 $n$ について

$$
\operatorname{length}_O(\mathrm{shaOdd}(\ell,E,O,e,n))\le v_O(X)
$$

となると述べます。

ここで $h_E$ は類数、$v_O$ はLeanの addVal に対応する素元正規化の付値です。

長さは通常の組成長であり、[RHP48の局所持上げ欠陥の長さ](../RHP48/index.md#prop-rhp48-lift-defect) で使う $\ell$ による規格化値とは区別します。

$\ell O=\varpi^{r_\ell}O$（$r_\ell=v_O(\ell)$ は分岐指数）なら通常の長さを $r_\ell$ で割って $\ell$ による規格化を得ます。

同ファイルでは $e>0$ のStickelberger評価整数 $X_e$ に対し、$\varphi(N)=|(\mathbb Z/N)^\times|$ をEulerのトーシェント関数として $Y_e=16\varphi(N)X_e^2$ と置きます。そして

$$
X=h_E\prod_{0<e<t}Y_e^{y^{20}}
$$

を取ります。$e=0$ では類数を使い、$e>0$ では $\ell\le y^2$ と $\ell>y^2$ の補題を分けています。これは古いK理論経路の $p=2,3$ を単に除外するのとは異なります。

<a id="prop-rhp49-common-integer"></a>
<!-- formal-statement-start -->
> **命題（奇成分の共通整数の積評価）**
>
> $N\ge1,t\ge1$ を整数、$y=N+t+3$ とする。
> $0<e<t$ の各整数 $e$ に対し、正整数 $X_e$ が $1\le X_e\le2^{y^6}$ を満たすとする。$\varphi$ はEulerのトーシェント関数とし、$t=1$ の空積は1とする。
> 正整数 $h$ に対し
>
$$
Y_e=16\varphi(N)X_e^2,\qquad X=h\prod_{0<e<t}Y_e^{y^{20}}
$$
>
> と置く。このとき
>
$$
X\le h2^{4y^{27}}
$$
>
> であり、任意の素数 $\ell$ について $v_\ell(Y_e^{y^{20}})\le v_\ell(X)$ および $v_\ell(h)\le v_\ell(X)$ が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

各整数の大きさは対数で加え、割り切れる関係は付値に移します。

<!-- proof-start -->
### 証明

$\varphi(N)\le N\le y$ であるから

$$
\log_2 Y_e\le4+\log_2 y+2y^6\le 4y^6.
$$

ここで $y\ge5$、$\log_2 y\le y$ と $4+y\le2y^6$ を用いました。項数 $t-1\le y$ より

$$
\log_2(X/h)
=y^{20}\sum_{0<e<t}\log_2Y_e
\le y^{20}y(4y^6)=4y^{27}.
$$

$t=1$ の場合は空積なので $X=h$ です。$t>1$ では各 $Y_e$ は正整数です。$X$ は正整数の積なので $h$ と各 $Y_e^{y^{20}}$ は $X$ を割り切ります。付値の加法性と各因子の非負性から付値の主張が従います。
<!-- proof-end -->

これは積への組立ての証明です。[Liu v2, §24.2.3 式(82)・§24.3](https://arxiv.org/abs/2611.38136v2) も同じ $Y_e$ を使います。

消去だけから長さを結論せず、評価写像が単射になることを別途示します。

実際、$a=\nu v_O(\ell)$、$b=v_O(Y_e)$ とすると $\ell^\nu O=(\varpi^a)$、$Y_e O=(\varpi^b)$ です。$M[Y_e]$ は加群 $M$ の $Y_e$ 倍で零になる元の部分加群を表します。$M=O/(\varpi^a)$ の元 $\bar z$ に対して $Y_e\bar z=0$ となる条件は $\varpi^b z\in(\varpi^a)$、すなわち $z\in(\varpi^{\max(a-b,0)})$ です。従って

$$
M[Y_e]=\varpi^{\max(a-b,0)}O/\varpi^a O .
$$

素元の冪を一段ずつ上げた商は剰余体なので、長さは $a-\max(a-b,0)=\min(a,b)$ です。[有限係数と可除係数の局所商](../RHP45/index.md#prop-rhp45-local-quotients) では同じ単元・素元分解から乗法の余核の長さを求めましたが、ここでは核を求めています。

従って $y^{20}$ 個以下の評価で単射になるなら、コサイクル群の長さは $y^{20}b=v_O(Y_e^{y^{20}})$ 以下です。

小素数側の類体論による検出と大素数側の相互法則・Jacobi和による検出がこの単射を供給します。両方の深い入力の証明は原稿の当該節に委ね、積だけで証明したことにはしません。

## 6. 二経路を混ぜない

| 比較点 | 11月24日固定稿の代替案 | Sernau可読版の経路 |
| --- | --- | --- |
| 群 | 全虚数体の整数係数H² | 円分体内CM体の奇成分の有限係数群 |
| 数値 | 位数の対数 | 係数環上の長さ |
| 消去の道具 | 安定性・移送・Hurewicz核 | Stickelberger関係・類数・局所コサイクル |
| 一様性 | $d,D,e$ の上界 | $N,t,h_E$ による共通整数 |
| 版 | 旧稿の代替証明 | 可読Lean版の実際の補題 |

[11月24日固定稿](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex) §17.4.3 は代替案と明示しています。[後続稿のREADME](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/README.md) は元のコホモロジー論証へ戻したと述べています。同じ固定版の [sec17_twisted.tex（第17節冒頭の仮定(I)/(II)の直後）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/manuscript/sec17_twisted.tex#L153) を見ると、(I)の2および悪い素数にはPoitou–Tate双対性、局所双対性、$\mathrm{GL}_{4e+4}$ のホモロジーへ写る中間加群からの全射が挙げられます。(II)の負成分にはStickelberger関係とGauss和のKolyvagin系が挙げられています。したがって旧稿の $N=4e+1$ の安定範囲の直接比較と、後続稿の中間加群を経る経路を取り違えてはいけません。後続稿自身は(I)/(II)の完全な証明を提示していないため、ここではその仮定を独立に成立済みとはしません。

代替案の定数計算が正しくても、可読版の奇成分の補題の証明になりません。逆に可読版の補題を証明しても一般の全虚数体についての代替案を無条件に検証したことにはなりません。

## 7. 演習

<a id="ex-rhp49-a1"></a>
### RHP49-A1 比較の次数
- Level: A

$e=3$ のとき比較のK群の次数と捻りを求めよ。

<!-- solution-start -->
[有限係数比較と逆極限による偶数次K群との同定](../RHP28/index.md#prop-rhp28-even-k-comparison) の根・全虚性・素点条件を前提に、$2e=6$、$e+1=4$ なので $K_6(\mathcal O_L)_{(p)}$ と $H^2_{\mathrm{et}}(\mathcal O_L[1/p],\mathbb Z_p(4))$ です。コホモロジー次数は2のままです。
<!-- solution-end -->

<a id="ex-rhp49-a2"></a>
### RHP49-A2 小素数の係数作用
- Level: A

法27で1 modulo 3の単元の個数と、法16で1 modulo 4の単元の個数を求めよ。

<!-- solution-start -->
前者は $1+3k$、$0\le k<9$ なので9個、後者は $1+4k$、$0\le k<4$ なので4個です。どちらも各法の単元であり、積と逆元について閉じた核です。それぞれ3群、2群です。
<!-- solution-end -->

<a id="ex-rhp49-a3"></a>
### RHP49-A3 安定サイズと核
- Level: A

$i=6$ として $N=2i+1,h_2(i),h_3(i)$ を求めよ。

<!-- solution-start -->
$N=13$、$h_2=\lceil5/2\rceil+3=6$、$h_3=\lceil8/4\rceil+1=3$ です。どちらも $i+4=10$ 以下ですが、$N$ は核の消去冪ではありません。
<!-- solution-end -->

<a id="ex-rhp49-a4"></a>
### RHP49-A4 有限段と極限
- Level: A

$\mathbb Z/2^n$ の還元系の極限が有限でないことを示せ。

<!-- solution-start -->
各非負整数 $a$ に対して $(a\bmod 2^n)_n$ は両立する列です。異なる $a,b$ には $2^n>|a-b|$ となる $n$ が存在し、その段の値が異なります。従って極限に非負整数全体が単射で入り、有限ではありません。
<!-- solution-end -->

<a id="ex-rhp49-b1"></a>
### RHP49-B1 移送と核の付値
- Level: B

有限Abel 3群 $A$ が2生成、像の消去整数 $J=18$、核の消去整数 $3^2$ とする。位数の上界を求めよ。

<!-- solution-start -->
$18=2\cdot3^2$ より $v_3(J)=2$ です。[消去整数の付値予算](#prop-rhp49-valuation-budget) の $r=2,h=2$ を使い $\log|A|\le 2(2+2)\log3$ です。よって $|A|\le3^8=6561$ です。
<!-- solution-end -->

<a id="ex-rhp49-b2"></a>
### RHP49-B2 定数の吸収
- Level: B

$u=4,Y=1$ について $u^5+u^{21}Y\le u^{23}Y$ を検証せよ。

<!-- solution-start -->
$4^5+4^{21}\le2\cdot4^{21}$ です。$2\le4^2$ なので $2\cdot4^{21}\le4^{23}$ です。この比較は $Y$ が非常に小さければ自動ではありません。本講では $Y\ge\log2$ を使っています。
<!-- solution-end -->

<a id="ex-rhp49-b3"></a>
### RHP49-B3 一つの整数にまとめる
- Level: B

$N=3,t=3,h=5,X_1=2,X_2=3$ とし、$X$ の2進・3進・5進付値を求めよ。

<!-- solution-start -->
[奇成分の共通整数の積評価](#prop-rhp49-common-integer) の式に代入すると、$y=9,\varphi(3)=2$、$Y_1=128=2^7,Y_2=288=2^5 3^2$ です。従って $X=5(128\cdot288)^{9^{20}}$ であり $v_2(X)=12\cdot9^{20},v_3(X)=2\cdot9^{20},v_5(X)=1$ です。各因子の付値を上から抑えています。
<!-- solution-end -->

<a id="ex-rhp49-c1"></a>
### RHP49-C1 二経路の代用可能性
- Level: C

$L=\mathbb Q(\sqrt{-1}),p=2,e=2$ とする。旧稿の根・次数条件を確認し、可読版の共通整数を適用するためにさらに必要なデータを挙げよ。また旧稿の上界を数式で表せ。

<!-- solution-start -->
$L$ は全虚数体で $d=2,D=4$ です。$\mu_4=\{1,-1,\sqrt{-1},-\sqrt{-1}\}\subset L$ であり、全2上素点を $S$ に含めれば根と素点条件を満たします。行列サイズを決める次数の記号 $i=2e=4$ は虚数単位と別物です。$u=id=8,Y=\log8$ です。[旧K理論経路の定数吸収](#prop-rhp49-constant-check) の前提の消去整数と幾何評価が成立すれば $\log|A|\le\exp(8^{24}\log8)$、従って旧稿の150による上界も成立します。

可読版では $E=L\subset\mathbb Q(\mu_4)$ とできるので $N=4$ は選べますが、$t>2$、係数環 $O$ に所定の根があること、有限係数段 $n$、奇成分と局所条件の指定が別に必要です。例えば $\varphi(4)=2$ なので単元群の指数は2です。さらに $H^2$ と奇成分の長さを結ぶ写像と、その核・余核の評価がなければ一方の上界を他方の証明として使うことはできません。
<!-- solution-end -->

## 8. 次講へ

次講では算術的な誤差評価を素数窓の一シフトから解析的な零点排除へ移す仕組みを学びます。
