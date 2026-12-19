# AQG35 中間状態和の絶対収束

## 1. 状態を足す順序は振幅を変えるか

[AQG34の切断面の恒等分解による振幅合成](../AQG34/index.md#prop-aqg34-identity-composition)では、入射側と出射側の写像を中間状態の和で接続しました。無限個の状態があるときには、部分和の極限があるだけでなく、足す順番を変えても同じ値になるかを調べたいところです。

例えば $1-1/2+1/3-\cdots$ は項の符号による相殺を利用しています。一方、$\sum_{j\ge1}2^{-j}$ の尾部はどの順番で足しても小さくできます。後者の性質を複素振幅にも要求します。

以下、内積は第二変数で線形とします。前講の[恒等分解](../AQG34/index.md#prop-aqg34-identity-composition)と同じく、完全な正規直交基底とは、有限線形結合が空間全体に稠密な直交単位ベクトルの族です。成分は $x_j=\langle e_j,x\rangle$、$y_j=\langle e_j,y\rangle$ と書くので、共役対称性から $\langle y,e_j\rangle=\overline{y_j}$ です。

<a id="def-aqg35-absolute-state-sum"></a>

<!-- formal-statement-start -->
> **定義（中間状態和の絶対収束）**
> 中間空間の可算正規直交基底 $(e_j)$ と、その空間内の入射ベクトル $x$、出射側から引き戻したベクトル $y$ に対して、複素数 $c_j=\langle y,e_j\rangle\langle e_j,x\rangle$ を中間状態の寄与とする。中間状態和が絶対収束するとは

$$
\sum_{j=1}^{\infty}|c_j|<\infty
$$

> が成り立つことをいう。内積は第二変数で線形とする。
<!-- formal-statement-end -->

### 定義の具体例

<!-- definition-example-start: def-aqg35-absolute-state-sum -->

$H=\ell^2(\mathbb N)$ とし、標準基底 $e_j$ は第 $j$ 成分だけが1の列とします。異なる基底の内積は零で、各ノルムは1です。二乗総和可能な任意の列は有限打切りでノルム近似できるので、この基底は完全です。

$x_j=y_j=2^{-j}$ と選ぶと

$$
\|x\|^2=\|y\|^2=\sum_{j=1}^{\infty}4^{-j}=\frac13.
$$

従って両ベクトルは $H$ に属します。基底に沿う内積を取ると

$$
c_j=\overline{y_j}x_j=4^{-j},\qquad
\sum_{j=1}^{\infty}|c_j|=\frac13.
$$

**定義の確認**：可算正規直交基底を持つ空間で両ベクトルの有限ノルムを確認しました。さらに中間状態の寄与の絶対値の和が有限なので、状態和は絶対収束します。

<!-- definition-example-end -->

## 2. 有限ノルムが一つの切断を制御する

両側の振幅因子が別々に二乗総和可能なら、それらの積が絶対総和可能になることを利用します。

<a id="prop-aqg35-single-cut"></a>

<!-- formal-statement-start -->
> **命題（単一切断の絶対収束と尾部評価）**
> 無限次元の可分Hilbert空間 $H$ の完全な正規直交基底 $(e_j)$ と $x,y\in H$ を取る。$P_N$ を最初の $N$ 個の基底への直交射影とする。このとき

$$
\sum_{j\ge1}|\langle y,e_j\rangle\langle e_j,x\rangle|
\le\|y\|\|x\|,
$$

$$
\sum_{j>N}|\langle y,e_j\rangle\langle e_j,x\rangle|
\le\|(I-P_N)y\|\|(I-P_N)x\|.
$$

> 状態和の値は任意の完全な正規直交基底およびその並べ替えについて $\langle y,x\rangle$ である。
<!-- formal-statement-end -->

### 証明の見取り図

有限和でCauchy–Schwarz不等式を使い、直交射影のノルムを求めてから極限へ進みます。

<!-- proof-start -->
### 証明

$x_j=\langle e_j,x\rangle$、$y_j=\langle e_j,y\rangle$ と置きます。[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)を実数の有限ベクトル $(|x_j|)$、$(|y_j|)$ に適用します。

$$
\sum_{j=N+1}^{M}|y_j||x_j|
\le
\left(\sum_{j=N+1}^{M}|y_j|^2\right)^{1/2}
\left(\sum_{j=N+1}^{M}|x_j|^2\right)^{1/2}.
$$

正規直交性から、例えば $x$ について

$$
(P_M-P_N)x=\sum_{j=N+1}^M x_j e_j,
\qquad
\|(P_M-P_N)x\|^2=\sum_{j=N+1}^M|x_j|^2.
$$

同じ関係が $y$ にも成り立つので、右辺は二つの射影残差のノルムの積です。

[恒等分解による振幅合成](../AQG34/index.md#prop-aqg34-identity-composition)で示した $P_Mz\to z$ をそれぞれ $x,y$ に適用します。左辺は非負項の和なので単調に増加し、右辺の有限な極限で抑えられます。これで尾部評価が得られます。$P_0=0$ とすれば全体の評価です。

有限和は内積 $\langle y,P_Mx\rangle$ と等しく、その極限は $\langle y,x\rangle$ です。並べ替えた基底も完全です。また任意の有限集合が最初の $N$ 個を含めば、元の和との差は絶対値の尾部で抑えられます。尾部を任意に小さくできるので、並べ替えによる値の変化はありません。
<!-- proof-end -->

有界写像 $U_1:H_0\to H$、$U_2:H\to H_2$ に対しては $x=U_1\psi$、$y=U_2^*\phi$ と置けば有限ノルム条件が成立します。特に両写像がユニタリならノルムの積は $\|\psi\|\|\phi\|$ です。非有界な挿入を含むときには、その作用後のベクトルが実際にHilbert空間に属するかを別途確認します。

## 3. 有限個の切断を独立に外す

二つの中間空間を挟むと、振幅は射影を二つ含む作用素積になります。射影を外す順序に依存しないことと、全項の絶対値を二重に足せることは異なる性質です。

<a id="prop-aqg35-rectangular-limit"></a>

<!-- formal-statement-start -->
> **命題（複数切断の長方形部分和の極限）**
> Hilbert空間 $H,K$ と有界線形写像 $T:H\to K$、$x\in H$、$y\in K$ を取る。$P_N,Q_M$ はそれぞれ完全な可算正規直交基底の有限部分への直交射影とする。すると

$$
|\langle y,Tx\rangle-\langle y,Q_MTP_Nx\rangle|
\le
\|y\|\|T\|\|(I-P_N)x\|
+\|(I-Q_M)y\|\|T\|\|x\|.
$$

> 従って $N,M$ を互いに独立に無限大へ送っても極限は $\langle y,Tx\rangle$ となる。
<!-- formal-statement-end -->

### 証明の見取り図

射影を一つずつ外して差を二つに分けます。直交射影のノルムは1以下なので、片方の切断数を固定する必要はありません。

<!-- proof-start -->
### 証明

差を次のように分解します。

$$
T-Q_MTP_N=T(I-P_N)+(I-Q_M)TP_N.
$$

第二項の射影は随伴を取って内積の第一変数に移せます。従って

$$
\begin{aligned}
|\langle y,(T-Q_MTP_N)x\rangle|
&\le|\langle y,T(I-P_N)x\rangle|\\
&\quad+|\langle (I-Q_M)y,TP_Nx\rangle|.
\end{aligned}
$$

[Cauchy–Schwarz不等式の複素内積への拡張](../AQG34/index.md#prop-aqg34-identity-composition)と有界性を適用し、$\|P_Nx\|\le\|x\|$ を使うと所望の評価になります。[恒等分解による振幅合成](../AQG34/index.md#prop-aqg34-identity-composition)と同様に、各射影は任意の固定ベクトル上で恒等作用素へノルム収束します。任意の $\epsilon>0$ に対して第一項が $\epsilon/2$ 未満になる $N$、第二項が $\epsilon/2$ 未満になる $M$ を独立に選べます。
<!-- proof-end -->

一般の有限個の切断でも、一つずつ外して差を有限個の項に分解できます。各項では、未切断側の固定されたベクトルへの射影誤差を、残りの有界作用素のノルム積で抑えます。切断の個数が増える極限を取るには、その積や誤差の和を制御する別の評価が必要です。

## 4. 二重絶対和が発散する例

$H=K$ を有限次元空間の可算直和とし、第 $m$ ブロックの次元を $d_m=4^m$ とします。直和では各ブロックのノルム二乗の和が有限なベクトルを取ります。

$S_1=(1)$ とし、実行列を次の再帰式で構成します。

$$
S_{2d}=\frac{1}{\sqrt2}
\begin{pmatrix}S_d&S_d\\S_d&-S_d\end{pmatrix}.
$$

$S_d^{\mathsf T}S_d=I_d$ なら、対角ブロックは $(I_d+I_d)/2=I_d$、非対角ブロックは $(I_d-I_d)/2=0$ です。従って帰納法で全て直交行列です。各成分の絶対値も、初期値1から次元を2倍にするごとに $1/\sqrt2$ 倍になるので $d^{-1/2}$ になります。$T$ を各ブロックで $S_{d_m}$ を作用させる写像とすれば、全ノルムを保つユニタリ写像になります。

$x=y$ の第 $m$ ブロックの全成分を $1/(m\sqrt{d_m})$ と選びます。ノルム二乗は $\sum_m m^{-2}<\infty$ です。しかし二重状態和の第 $m$ ブロックの絶対値の総和は

$$
d_m^2\frac{1}{m^2d_m}\frac{1}{\sqrt{d_m}}
=\frac{2^m}{m^2}.
$$

この項は零に収束しないため、全ブロックの絶対和は発散します。一方で[長方形部分和の極限](#prop-aqg35-rectangular-limit)は存在します。各単一切断の評価を繰り返しても、内部の全添字を同時に絶対値に置き換えた評価にはなりません。

原論文 [Chandrasekaran, arXiv:2611.34924v1, §4.4](https://arxiv.org/html/2611.34924v1#S4.SS4) の有限性の議論では、個々の切断に対応する状態の有限ノルムが重要です。切断方法の物理的な同値性、無限細分化、未定義の作用素挿入までがこの評価から従うわけではありません。次講は、挿入後のノルムを実際に計算できる例です。

## 5. 演習

<a id="ex-aqg35-a01"></a>

### 演習 AQG35-A1：絶対値の和
- Level: A
- 問題: $x_j=2^{-j}$、$y_j=i^j2^{-j}$ とする。絶対和を求めよ。

<!-- solution-start -->
**詳細解答。** 各項は $\overline{y_j}x_j=(-i)^j4^{-j}$ です。その絶対値は $4^{-j}$ なので、等比級数の和は $(1/4)/(1-1/4)=1/3$ です。
<!-- solution-end -->

<a id="ex-aqg35-a02"></a>

### 演習 AQG35-A2：尾部の計算
- Level: A
- 問題: $x=y$、$x_j=\sqrt3\,2^{-j}$ とする。$N$ より後の絶対和を求めよ。

<!-- solution-start -->
**詳細解答。** 各項は $3\cdot4^{-j}$ です。尾部は $3\cdot4^{-(N+1)}/(1-1/4)=4^{-N}$ になります。二つの尾部ベクトルのノルムはともに $2^{-N}$ で、[尾部評価](#prop-aqg35-single-cut)に等号が成立します。
<!-- solution-end -->

<a id="ex-aqg35-a03"></a>

### 演習 AQG35-A3：有限ノルムの確認
- Level: A
- 問題: $x_j=j^{-1}$、$y_j=j^{-2}$ は二乗総和可能か。積の絶対和は有限か。

<!-- solution-start -->
**詳細解答。** $j^{-4}\le j^{-2}$ であり、$\sum_{j=2}^\infty j^{-2}\le\int_1^\infty t^{-2}dt=1$ です。従って両ノルムは有限です。[単一切断の絶対収束](#prop-aqg35-single-cut)を適用でき、積の絶対和も有限になります。
<!-- solution-end -->

<a id="ex-aqg35-a04"></a>

### 演習 AQG35-A4：二つの射影
- Level: A
- 問題: $T=I$、$x=y=e_1+e_2$、$P_1=Q_1$ を $e_1$ への射影とする。有限振幅と全振幅を求めよ。

<!-- solution-start -->
**詳細解答。** $P_1x=e_1$ で $Q_1TP_1x=e_1$ ですから有限振幅は1です。全振幅は $\langle x,x\rangle=2$ なので差は1です。
<!-- solution-end -->

<a id="ex-aqg35-b01"></a>

### 演習 AQG35-B1：有限ノルムを失う場合
- Level: B
- 問題: 形式的な成分 $x_j=y_j=j^{-1/2}$ を取ると何が壊れるか。

<!-- solution-start -->
**詳細解答。** $\sum_{j=1}^N|x_j|^2=\sum_{j=1}^N 1/j$ は $\int_1^{N+1}dt/t=\log(N+1)$ 以上です。従って $x,y$ はHilbert空間の元ではありません。積も $1/j$ なので絶対和は発散します。失われた仮定は[単一切断の絶対収束](#prop-aqg35-single-cut)の有限ノルム条件です。
<!-- solution-end -->

<a id="ex-aqg35-b02"></a>

### 演習 AQG35-B2：独立な切断数の選択
- Level: B
- 問題: $T$ がノルム1で、$\|x\|=\|y\|=1$、尾部ノルムがそれぞれ $2^{-N},3^{-M}$ 以下とする。誤差を $1/100$ 未満にする組を求めよ。

<!-- solution-start -->
**詳細解答。** [長方形部分和の極限](#prop-aqg35-rectangular-limit)の評価は $2^{-N}+3^{-M}$ です。$N=8$ なら $1/256$、$M=5$ なら $1/243$ です。両方が $1/200$ 未満なので和は $1/100$ 未満です。
<!-- solution-end -->

<a id="ex-aqg35-b03"></a>

### 演習 AQG35-B3：直交行列の絶対値
- Level: B
- 問題: 第4節の構成で $d=2$ のとき、$x=y=(1,1)^{\mathsf T}/\sqrt2$ とする。二重和の値と絶対和を求めよ。

<!-- solution-start -->
**詳細解答。** 第4節の再帰式を $d=1$ に適用します。

$$
S_2x=\frac12
\begin{pmatrix}1&1\\1&-1\end{pmatrix}
\binom11=\binom10.
$$

従って内積は $1/\sqrt2$ です。二重和の四項は $\overline{y_i}(S_2)_{ij}x_j$ であり、三項が正、一項が負です。各絶対値は $1/(2\sqrt2)$ なので絶対和は $\sqrt2$ です。負の成分を含む相殺が両者の差を作ります。
<!-- solution-end -->

<a id="ex-aqg35-c01"></a>

### 演習 AQG35-C1：三つの切断を外す
- Level: C
- 問題: $T:H_1\to H_2$、$S:H_2\to H_3$ は有界、$x\in H_1$、$y\in H_3$ とする。各空間の有限次元部分空間への直交射影 $P,Q,R$ が、それぞれ任意の固定ベクトル上で恒等作用素へノルム収束（強収束）するとき $\langle y,RSQTPx\rangle$ の極限を示せ。

<!-- solution-start -->
**詳細解答。** まず $ST-RSQTP=RSQT(I-P)+RS(I-Q)T+(I-R)ST$ と分解します。積を展開すると中間項が相殺して元の差になります。直交射影はノルム1以下であるため、

$$
\begin{aligned}
|\langle y,(ST-RSQTP)x\rangle|
&\le\|y\|\|S\|\|T\|\|(I-P)x\|\\
&\quad+\|y\|\|S\|\|(I-Q)Tx\|\\
&\quad+\|(I-R)y\|\|S\|\|T\|\|x\|.
\end{aligned}
$$

ここで使う評価は[Cauchy–Schwarz不等式の複素内積への拡張](../AQG34/index.md#prop-aqg34-identity-composition)です。固定ベクトル $x,Tx,y$ 上で射影誤差が零へ収束するので三項とも独立に小さくでき、極限は $\langle y,STx\rangle$ です。第4節の例により、これだけで三重絶対和の収束を主張することはできません。
<!-- solution-end -->
