# AQG38 因果ダイヤモンドの状態存在

## 1. 射影先に本当に状態があるか

[AQG37の許容時計からの面積スペクトル上限](../AQG37/index.md#prop-aqg37-area-cap)では、時計が $\ell$ 以下の状態に許される面積を抑えました。しかし、上限を満たす非零状態が存在するかは別の問題です。ここでは [Chandrasekaran, arXiv:2611.34924v1, §5.1](https://arxiv.org/html/2611.34924v1#S5.SS1) の準備手順を、作用素の定義域と射影に分けて調べます。

固定面積 $\mathscr A=4\pi b^2>0$ の球対称の古典データでは、せん断のない時計は $(1-\epsilon)b$ です。ここで $b>0$ は面積半径密度、$0<\epsilon<1$ は[AQG37の時計形式](../AQG37/index.md#prop-aqg37-form-bound)と同じ径方向の下端です。量子状態はこの読みだけを取るとは限りません。放射と面積密度のゆらぎにより、時計の分布には大きな読みも現れます。

まず正自己共役な時計 $T$ がHilbert空間 $H$ 上に定義されている場合を扱います。[AQG33の面積と時計で制限した準備空間](../AQG33/index.md#def-aqg33-area-clock-sector)に従い、有限の許容時計読み $\ell>0$ に対して $P_\ell=E_T([0,\ell])$ と置きます。$H_\ell=P_\ell H$ は許容される時計読みの成分を残した閉部分空間です。初期状態 $\Omega$ は単位ベクトルとします。測定の成功確率は $\|P_\ell\Omega\|^2$ で、正の場合だけ射影後の状態を規格化できます。

## 2. 時計の平均が無限でも状態を準備できる

単位ベクトル $\Omega$ のスカラー化したスペクトル測度を

$$
\mu_\Omega(I)=\|E_T(I)\Omega\|^2
$$

とします。時計の平均はこの測度に関する積分

$$
\int_{[0,\infty)} u\,d\mu_\Omega(u)
$$

です。これは $\Omega\in D(T^{1/2})$ なら $\|T^{1/2}\Omega\|^2$ に等しく、$D(T)$ に属することまでは必要ありません。

$T$ の期待値が有限なら、時計読みが大きい確率は平均から評価できます。しかし $\Omega$ が形式の定義域にないと平均は無限になる可能性があります。そこで [AQG31の時計のレゾルベントによる準備](../AQG31/index.md#prop-aqg31-clock-resolvent) を使って、平均が有限で元の状態に近いベクトルを作ります。$L>0$ は時計と同じ単位の尺度です。

<a id="prop-aqg38-tail"></a>

<!-- formal-statement-start -->
> **命題（レゾルベント準備による時計射影の誤差）**
> 正自己共役作用素 $T$ が $H$ 上にあり、$\Omega\in H$ は単位ベクトルとする。$L,\ell>0$、$P_\ell=E_T([0,\ell])$、$\Psi_L=L(L+T)^{-1}\Omega$ と置く。このとき

$$
\|(I-P_\ell)\Omega\|\le
\|\Omega-\Psi_L\|+\frac12\sqrt{L/\ell}.
$$

> 特に $\lim_{\ell\to\infty}\|P_\ell\Omega\|^2=1$ であり、ある有限の $\ell$ に対して $P_\ell\Omega\ne0$ である。
<!-- formal-statement-end -->

### 証明の見取り図

射影の外に出た成分を、近似ベクトルの尾部と、元のベクトルとの差のノルム $\|\Omega-\Psi_L\|$ によって評価します。近似ベクトルの時計の平均は有限です。

<!-- proof-start -->
### 証明

$I-P_\ell$ は直交射影なのでノルムを増やしません。三角不等式で

$$
\|(I-P_\ell)\Omega\|
\le\|\Omega-\Psi_L\|+\|(I-P_\ell)\Psi_L\|.
$$

$\Psi_L$ のスペクトル測度を $\mu_{\Psi_L}$ とすると

$$
\|(I-P_\ell)\Psi_L\|^2
=\int_{(\ell,\infty)}d\mu_{\Psi_L}
\le\frac1\ell\int_0^\infty u\,d\mu_{\Psi_L}.
$$

右辺は $\|T^{1/2}\Psi_L\|^2/\ell$ です。[レゾルベントによる準備](../AQG31/index.md#prop-aqg31-clock-resolvent)の上界 $L/4$ を代入して主張の不等式を得ます。

任意の $\delta>0$ に対し、同じ命題のノルム収束により $L$ を十分大きく選んで $\|\Omega-\Psi_L\|<\delta/2$ とできます。その $L$ を固定し $\ell>L/\delta^2$ とすれば第二項も $\delta/2$ 未満になります。従って尾部ノルムは零へ収束します。直交性から

$$
\|P_\ell\Omega\|^2=1-\|(I-P_\ell)\Omega\|^2
$$

であり、極限は1です。例えば $\delta=1/2$ と取れば、十分大きい有限の $\ell$ で成功確率は $3/4$ より大きくなります。
<!-- proof-end -->

この結果は平均が無限でも成立します。例として $H=\ell^2(\mathbb N)$、標準正規直交基底を $e_n$ とし、$Te_n=ne_n$ で定まる対角作用素（定義域は $\sum_{n\ge1}n^2|\xi_n|^2<\infty$ を満たす $\xi$ の集合）を取り、$\Omega=\sum_{n\ge1}c n^{-1}e_n$、$c=(\sum_{n\ge1}n^{-2})^{-1/2}$ とします。時計の平均は $c^2\sum n^{-1}=\infty$ です。一方 $\ell\ge1$ なら

$$
\|P_\ell\Omega\|^2=c^2\sum_{1\le n\le\ell}n^{-2}>0.
$$

時計の平均が無限であることと、許容読みが得られないことは同じではありません。

## 3. 無切断時計の存在をどこまで示せるか

原論文では集束の上限 $M$ を持つ時計 $T_M$ から始めます。[AQG37の時計形式の下界](../AQG37/index.md#prop-aqg37-form-bound)では $T_M$ の形式を上下から評価しました。

$M\to\infty$ で得る極限形式が有限なベクトルの集合の閉包を $K_0$ と書きます。以下は [AQG31の切断極限](../AQG31/index.md#prop-aqg31-clock-resolvent) に述べた閉形式の単調収束定理を適用できる場合です。

極限時計 $T$ は $K_0$ 上に存在し、$P_0$ を $K_0$ への直交射影とすれば

$$
L(L+T_M)^{-1}\Omega\longrightarrow
\Psi_L=L(L+T)^{-1}P_0\Omega.
$$

ここで $L$ は固定します。全空間上で有限読みの射影は $K_0^\perp$ 上を零とするものとします。

<a id="prop-aqg38-domain-loss"></a>

<!-- formal-statement-start -->
> **命題（切断極限で失われる準備状態の成分）**
> Hilbert空間 $H$ の閉部分空間を $K_0\subset H$ とし、$P_0$ をその直交射影、$T$ を $K_0$ 上の正自己共役作用素とする。$L>0$、単位ベクトル $\Omega\in H$ に対し $\Psi_L=L(L+T)^{-1}P_0\Omega$ と置く。このとき

$$
\lim_{L\to\infty}(1-\langle\Omega,\Psi_L\rangle)
=1-\|P_0\Omega\|^2.
$$

> 有限読みの射影 $P_\ell$ を全空間に零拡張すると、

$$
\lim_{\ell\to\infty}\|P_\ell\Omega\|^2=\|P_0\Omega\|^2.
$$

> 有限の $\ell$ で射影が非零となることは $P_0\Omega\ne0$ と同値である。
<!-- formal-statement-end -->

### 証明の見取り図

極限時計を定義できる空間に残った成分と、そもそも時計を定義できない成分を分離します。

<!-- proof-start -->
### 証明

$\eta=P_0\Omega$ と置きます。$\eta=0$ なら全ての有限読みの射影は零であり、$\Psi_L=0$ なので結論を満たします。$\eta\ne0$ なら [レゾルベントによる準備](../AQG31/index.md#prop-aqg31-clock-resolvent)を $K_0$ の単位ベクトル $\eta/\|\eta\|$ に適用します。両辺に $\|\eta\|$ を掛けて $\Psi_L\to\eta$ を得ます。従って

$$
\lim_{L\to\infty}\langle\Omega,\Psi_L\rangle
=\langle\Omega,P_0\Omega\rangle=\|\eta\|^2.
$$

同じ単位ベクトルに[時計射影の誤差](#prop-aqg38-tail)を適用すると $\|P_\ell\eta\|^2\to\|\eta\|^2$ です。零拡張により $P_\ell\Omega=P_\ell\eta$ なので第二の極限が得られます。右辺が正なら極限の定義によりある有限 $\ell$ で非零となり、零なら $\eta=0$ です。
<!-- proof-end -->

例えば $H=\mathbb C^2$、$T_M=\operatorname{diag}(1,1+M)$ とします。標準基底で $\xi=\xi_1e_1+\xi_2e_2$ と展開すると、時計の形式は $q_M[\xi]=|\xi_1|^2+(1+M)|\xi_2|^2$ です。従って $M\to\infty$ で極限形式が有限なのは第二成分が零のベクトルだけです。$\Omega=e_2$ なら切断時計はどれも全空間に定義されているのに、無切断時計に有限読みは存在しません。$\Omega=(e_1+e_2)/\sqrt2$ なら有限読みの成功確率の最大値は $1/2$ です。切断の存在だけでは全状態が極限に残るとはいえません。

## 4. 原論文の評価と残る仮定

式(5.15)の切断時計について、$a$ を角の面積半径密度の作用素の積分、$B=(1-\epsilon)\mathscr A$ とすると、[AQG37の時計形式の下界と上界](../AQG37/index.md#prop-aqg37-form-bound)から $T_M\le Be^M a^{-1}$ が形式の意味で成立します。ここでは $a$ は正で単射です。

正自己共役な二作用素 $U\le V$ を形式の意味で比較すると、$L>0$ について $(L+V)^{-1}\le(L+U)^{-1}$ となります。これは次の変分公式から確認できます。正の閉形式 $q_U$ に対し

$$
\langle\xi,(L+U)^{-1}\xi\rangle
=\sup_{\eta\in D(U^{1/2})}
(2\operatorname{Re}\langle\xi,\eta\rangle-L\|\eta\|^2-q_U[\eta]).
$$

右辺で $z=(L+U)^{1/2}\eta$、$w=(L+U)^{-1/2}\xi$ と置きます。$L>0$ なので逆平方根は有界で、任意の $z\in H$ に対して $\eta=(L+U)^{-1/2}z$ は形式の定義域に属します。したがって $z$ は全空間を動き、平方完成により

$$
2\operatorname{Re}\langle w,z\rangle-\|z\|^2
=\|w\|^2-\|z-w\|^2.
$$

最大値は $\|w\|^2$ で、$U\le V$ なら $V$ の形式の定義域は $U$ の形式の定義域に含まれ、そこで被最大化量も小さくなります。

従って $I-L(L+U)^{-1}\le I-L(L+V)^{-1}$ です。$U=T_M,V=Be^M a^{-1}$ と置き、$a$ のスペクトル上で計算すると

$$
\langle\Omega,T_M(L+T_M)^{-1}\Omega\rangle
\le\left\langle\Omega,\frac{B}{B+Le^{-M}a}\Omega\right\rangle.
$$

原論文(C.16a)の角密度の評価です。$L>b$ で $M(L)=\tfrac12\log(L/b)$ と選ぶと $Le^{-M(L)}=\sqrt{bL}$ です。右辺のスペクトル関数は各 $a>0$ で零へ収束し、0と1の間にあります。$a$ の零スペクトル射影が零なので [Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01) により右辺は零に収束します。

ここまでの評価は、切断 $M(L)$ と $L$ を同時に増やしたものです。しかし欲しいのは各 $L$ を固定して切断を先に外す極限です。そこで失われる量を

$$
\begin{aligned}
d_L(M)&=\langle\Omega,T_M(L+T_M)^{-1}\Omega\rangle,\\
r_L&=\lim_{M\to\infty}d_L(M)-d_L(M(L))
\end{aligned}
$$

と置きます。形式の単調性と逆作用素の順序により $d_L(M)$ は増加し $[0,1]$ に入るので、$r_L$ は非負で有限です。

もし $r_L\to0$ なら、先ほどの角密度の評価を使って $\lim_{L\to\infty}\lim_{M\to\infty}d_L(M)=0$ と結論できます。[切断極限で失われる成分](#prop-aqg38-domain-loss) により $P_0\Omega=\Omega$ です。これが追加の評価に要求される数学的内容です。

原論文(5.14)の固定次数の評価も確認します。古典時計を滑らかな関数 $u(\phi)$ とし、$\phi=(\phi^1,\ldots,\phi^k)$ は固定解像度での実変数とします。$f=u/(L+u)$ と置き、$L$ と他の成分を固定した偏微分を $\partial_I=\partial/\partial\phi^I$ と書きます。$f=1-L/(L+u)$ に連鎖律を適用すれば

$$
\partial_I f=\frac{L\,\partial_I u}{(L+u)^2},
$$

$$
\partial_J\partial_I f
=\frac{L\,\partial_J\partial_I u}{(L+u)^2}
-\frac{2L\,\partial_Iu\,\partial_Ju}{(L+u)^3}.
$$

$u$ とその微分が有界な近傍で $u\ge0$ なら、第一項は定数倍の $1/L$、第二項は定数倍の $1/L^2$ で抑えられます。Gaussianの共分散との有限個の収縮でも固定解像度ならこの減衰を保ちます。これは固定次数の摂動係数の評価であって、全次数の総和が収束することや切断を外した厳密な $r_L$ の評価とは異なります。

古典的な規則では、集束関数が全光線で有限なら、切断を $M(L)$ より大きくして読みが変わるのは、集束が $M(L)$ を超える光線がある場合だけです。滑らかなデータの確率測度のもとで最大集束がほとんど確実に有限なら、その事象の確率は $L\to\infty$ で零になります。例えば有限次元Gaussian測度の各正則データでその最大値が有限なら、事象の指示関数に優収束を適用できます。

しかし非可換な量子時計の正確な行列要素の差 $r_L$ がその古典確率で抑えられることは別の入力です。原論文(5.16)の脚注18もこの移行をヒューリスティックとしています。従って固定面積の無切断時計の稠密な定義域や、任意の固定した有限のダイヤモンドでの状態存在を無条件に証明したとはいえません。

## 5. 非零状態から許容セクター全体を生成する

射影が非零である場合には $\psi=P_\ell\Omega/\|P_\ell\Omega\|$ と規格化できます。面積が時計と強可換なら [面積と時計で制限した準備空間](../AQG33/index.md#def-aqg33-area-clock-sector) の議論により、固定面積の入力は射影後も同じ面積にあります。

規格化された状態 $\xi$ から時計読みが区間 $I$ に入ったとき、面積が区間 $J$ に入る条件付き確率も求められます。$E_T(I)\xi\ne0$ の場合、測定後の状態は $E_T(I)\xi/\|E_T(I)\xi\|$ です。その状態を面積の射影に通すので、

$$
\Pr_\xi(\widehat A\in J\mid T\in I)
=\frac{\|E_A(J)E_T(I)\xi\|^2}{\|E_T(I)\xi\|^2}
$$

となります。これは式(5.3)です。強可換性のため分子は両方の条件を満たす成分のノルム二乗でもあります。分母が零ならこの条件付き測定は定義されません。

次に観測量を挿入して新しい状態を準備します。ここで使う観測量の表現は有界作用素からなる単位的な複素代数 $\mathcal B$ とします（線形結合と積で閉じ、恒等作用素を含む）。[AQG32の固定面積の源による全有界作用素の生成](../AQG32/index.md#prop-aqg32-source-factor)のような強閉包の条件がどの空間上で成立しているかを区別します。[強作用素位相](../../../解析系/VN/VN1/index.md#def-vn1-sot)での閉包とは、指定された任意の有限個の入力ベクトルに対する作用を、ノルムで同時に任意の精度まで近似できる作用素を集めたものです。ここでは $\mathcal L(H)$ を全有界線形作用素の集合と書きます。

<a id="prop-aqg38-preparation-span"></a>

<!-- formal-statement-start -->
> **命題（非零準備状態からの射影された生成空間）**
> Hilbert空間 $H$ 上の有界作用素の代数 $\mathcal B$ の強閉包が全有界作用素 $\mathcal L(H)$ であるとする。$P$ は直交射影、$\psi\in PH$ は単位ベクトルとする。このとき

$$
\overline{\{PB\psi:B\in\mathcal B\}}=PH.
$$

> 閉包はベクトルのノルムで取る。途中の作用のたびに射影を課す必要はない。
<!-- formal-statement-end -->

### 証明の見取り図

目標ベクトルを $\psi$ から直接作る[AQG32で扱った階数1作用素](../AQG32/index.md#prop-aqg32-compressed-rank-one)を選び、その作用を強閉包の条件で近似します。

<!-- proof-start -->
### 証明

任意の $\eta\in PH$ に対し $R\xi=\eta\langle\psi,\xi\rangle$ と置きます。内積は第二変数で線形とします。[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)により $\|R\xi\|\le\|\eta\|\|\xi\|$ なので $R$ は有界です。また $R\psi=\eta$ です。

強閉包の仮定は、特に任意の $\delta>0$ について $\|(B-R)\psi\|<\delta$ となる $B\in\mathcal B$ が存在することを意味します。$P\eta=\eta$ と射影の縮小性から

$$
\|PB\psi-\eta\|
=\|P(B-R)\psi\|\le\|(B-R)\psi\|<\delta.
$$

従って $PH$ の任意の元が左辺の閉包に入ります。逆包含は $PB\psi\in PH$ と $PH$ の閉性から従います。
<!-- proof-end -->

原論文(5.20)はこの型の生成を行います。例えば $H=\mathbb C^3$、$P=\operatorname{diag}(1,1,0)$、$\psi=e_1$ とすると、任意の $\eta=\alpha e_1+\gamma e_2$ に対して第一列が $(\alpha,\gamma,0)^{\mathsf T}$、残りの列が零の行列 $R$ を選べば $PR\psi=\eta$ となります。

固定面積の代数が固定面積内の全有界作用素を生成するだけでは、異なる面積の状態へ移れることは保証されません。例えば $\mathbb C^2$ の対角代数を $\psi=e_1$ に作用させても第二成分は生成されません。

全体の表現での強閉包が必要です。また射影した空間が全有界作用素を持つことと、その次元が有限であることは別です。次講では有限次元性を主張するための追加の振幅比較を調べます。

## 6. 演習

<a id="ex-aqg38-a01"></a>

### 演習 AQG38-A1：時計の射影
- Level: A
- 問題: $T=\operatorname{diag}(1,3,5)$、$\Omega=(1,1,1)^{\mathsf T}/\sqrt3$、$\ell=3$ とする。成功確率と規格化した状態を求めよ。

<!-- solution-start -->
**詳細解答。** 標準正規直交基底の固有値は順に $1,3,5$ です。$E_T([0,3])$ は前二つの固有空間を残し第三を消すので、$P_\ell=\operatorname{diag}(1,1,0)$ です。従って $P_\ell\Omega=(1,1,0)^{\mathsf T}/\sqrt3$。ノルム二乗は $2/3$、規格化した状態は $(1,1,0)^{\mathsf T}/\sqrt2$ です。
<!-- solution-end -->


<a id="ex-aqg38-a02"></a>

### 演習 AQG38-A2：時計のレゾルベント
- Level: A
- 問題: $T=\operatorname{diag}(1,4),\Omega=(1,1)^{\mathsf T}/\sqrt2,L=2$ のとき $\Psi_L$ を求めよ。

<!-- solution-start -->
**詳細解答。** [時計のレゾルベントによる準備](../AQG31/index.md#prop-aqg31-clock-resolvent)で各成分に $2/(2+u)$ を掛けます。従って $\Psi_L=(2/3,1/3)^{\mathsf T}/\sqrt2$ です。
<!-- solution-end -->


<a id="ex-aqg38-a03"></a>

### 演習 AQG38-A3：射影誤差の選択
- Level: A
- 問題: $\|\Omega-\Psi_L\|\le1/4$、$L=4$ とする。$\ell=16$ なら成功確率の下限は何か。

<!-- solution-start -->
**詳細解答。** [時計射影の誤差](#prop-aqg38-tail) の第二項は $\tfrac12\sqrt{4/16}=1/4$。尾部ノルムは $1/2$ 以下なので成功確率は $1-(1/2)^2=3/4$ 以上です。
<!-- solution-end -->


<a id="ex-aqg38-a04"></a>

### 演習 AQG38-A4：零拡張
- Level: A
- 問題: $K_0=\mathbb Ce_1\subset\mathbb C^2$、$\Omega=(1,2)^{\mathsf T}/\sqrt5$ とする。全有限読みを含めた成功確率の極限を求めよ。

<!-- solution-start -->
**詳細解答。** $P_0\Omega=e_1/\sqrt5$ です。[切断極限で失われる成分](#prop-aqg38-domain-loss) により極限は $1/5$、失われたノルム二乗は $4/5$ です。
<!-- solution-end -->


<a id="ex-aqg38-b01"></a>

### 演習 AQG38-B1：固定切断と極限切断
- Level: B
- 問題: $T_M=\operatorname{diag}(1,M+1)$, $\Omega=e_2$ として $d_L(M)$ を計算し、二つの反復極限を求めよ。

<!-- solution-start -->
**詳細解答。** $d_L(M)=(M+1)/(L+M+1)$ です。固定 $M$ で $L\to\infty$ とすれば0、その後 $M\to\infty$ でも0です。固定 $L$ で先に $M\to\infty$ とすれば1、その後 $L\to\infty$ でも1です。本文の選択とは別の同時極限の例として $M(L)=\sqrt L$（数値は無次元化しているとする）なら $d_L(M(L))=(\sqrt L+1)/(L+\sqrt L+1)\to0$ ですが $r_L\to1$。同時極限だけでは必要な順序の極限を支配できません。
<!-- solution-end -->


<a id="ex-aqg38-b02"></a>

### 演習 AQG38-B2：二階微分と尺度
- Level: B
- 問題: $u(x)=b+x^2$、$b>0$ として $f=u/(L+u)$ の $f''(0)$ を求め、$L$ の大きいときの減衰を示せ。

<!-- solution-start -->
**詳細解答。** この問題の変数は $x$ だけなのでプライムは $d/dx$ を表し、$L,b$ は固定します。$u'(x)=2x$、$u''(x)=2$ です。$f=1-L/(L+b+x^2)$ と書き、連鎖律と積の微分から

$$
f'=\frac{2Lx}{(L+b+x^2)^2},
$$

$$
f''=\frac{2L}{(L+b+x^2)^2}-\frac{8Lx^2}{(L+b+x^2)^3}.
$$

$x=0$ では $2L/(L+b)^2\le2/L$ です。これは固定点の微分の評価で、全状態の尾部確率の評価ではありません。
<!-- solution-end -->


<a id="ex-aqg38-b03"></a>

### 演習 AQG38-B3：面積の条件付き測定
- Level: B
- 問題: 同じ基底で $\widehat A=\operatorname{diag}(2,2,5)$、$T=\operatorname{diag}(1,4,1)$、$\Omega=(1,2,2)^{\mathsf T}/3$ とする。時計が2以下の条件で面積2の確率を求めよ。

<!-- solution-start -->
**詳細解答。** 時計射影は $\operatorname{diag}(1,0,1)$、面積2への射影は $\operatorname{diag}(1,1,0)$ で可換です。成功確率は $(1+4)/9=5/9$、両条件の同時確率は $1/9$。条件付き確率は $(1/9)/(5/9)=1/5$ です。条件付き確率の分母が正であることも確認できました。
<!-- solution-end -->


<a id="ex-aqg38-c01"></a>

### 演習 AQG38-C1：途中の射影で生成が変わる
- Level: C
- 問題: $H=\mathbb C^3$、$P=\operatorname{diag}(1,1,0)$、$\psi=e_1$ とする。階数1作用素を $|u\rangle\langle v|:\xi\mapsto u\langle v,\xi\rangle$ と書く。$B_1=|e_3\rangle\langle e_1|$, $B_2=|e_2\rangle\langle e_3|$ に対し $PB_2B_1\psi$ と $PB_2PB_1\psi$ を比較し、[生成空間の命題](#prop-aqg38-preparation-span) との関係を説明せよ。

<!-- solution-start -->
**詳細解答。** 標準正規直交基底なので $B_1e_1=e_3$、$B_2e_3=e_2$、$Pe_2=e_2$ なので $PB_2B_1\psi=e_2$ です。一方 $PB_1\psi=Pe_3=0$ のため $PB_2PB_1\psi=0$ です。全有界作用素の代数は強閉包の仮定を満たすので、最後だけ射影するなら任意の $\eta\in PH$ は $B=|\eta\rangle\langle e_1|$ で $PB\psi=\eta$ として生成できます。個々の指定された挿入の間に射影を追加すると同じ積の準備手順にはならないことが例で確認できました。
<!-- solution-end -->
