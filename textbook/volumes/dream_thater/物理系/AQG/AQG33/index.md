# AQG33 エッジモード・面積・ブーストの量子化

[AQG32の固定面積の源による全有界作用素の生成](../AQG32/index.md#prop-aqg32-source-factor)は、一つの面積を選んでからその中で観測量を動かす構成でした。二領域を隣り合わせると、どちらの面積を選んだかという情報も重要になります。境界の参照枠を同時に回しても貼り合わせた状態は変化しない、という要請を量子状態の条件に変えます。[Chandrasekaran, §4.3–4.4](https://arxiv.org/html/2611.34924v1#S4) のうち、一定ブーストと時計制限に焦点を当てます。計量符号は $(-+++)$、$\kappa=8\pi G_N>0$、$\hbar>0$ です。内積は第二変数について線形です。

## 1. 面積をブーストの生成子として読む

[AQG20の一定ブーストと面積の共役性](../AQG20/index.md#prop-aqg20-area-boost-pair)では、角の参照枠の座標を $\chi$、境界の向きを $\sigma=\pm1$ とすると、古典的な運動量は $p=\sigma A/\kappa$ でした。角の面積 $A$ は向きを含まない正の量です。向きの反転は電荷の符号に入ります。

$$
\Omega_C=\mathbb dp\wedge\mathbb d\chi,
\qquad p=\frac{\sigma A}{\kappa}.
$$

量子化の対象をまず面積の演算子とします。正の自己共役作用素 $\widehat A$ を選び、ブーストの実パラメータを $\tau$ とします。$D(\widehat A)$ は面積作用素の定義域です。[非有界自己共役作用素のスペクトル定理](../../../解析系/QM/QM6/index.md#thm-qm6-unbounded-self-adjoint-spectral)により、$E_A(I)$ は測定値がBorel集合 $I$ に属する成分への直交射影です。この射影の族は[射影値測度](../../../解析系/QM/QM3/index.md#def-qm3-pvm)です。正とはここでは非負を意味します。指数関数は[Borel関数計算](../../../解析系/QM/QM6/index.md#def-qm6-borel-functional-calculus)で定めるので、面積作用素が非有界でも位相作用素は全空間上で定義されます。一径数群とはパラメータの加法が作用素の積に対応する族で、強連続とは各固定ベクトルに作用させた結果がノルム連続であることです。実数の位相を状態に掛ける符号を以下のように定めます。逆向きの能動変換を採用する場合は $\tau$ を反転すればよく、両側の符号を同時に変えます。

<a id="prop-aqg33-boost-representation"></a>

<!-- formal-statement-start -->
> **命題（面積による一定ブーストの量子表現）**
> Hilbert空間 $H$ 上の正の自己共役作用素 $\widehat A$ と $\sigma=\pm1$ に対し、

$$
Q_\sigma=\frac{\sigma}{\kappa}\widehat A,\qquad
B_\sigma(\tau)=\exp(-i\tau Q_\sigma/\hbar)
$$

> と置く。$B_\sigma$ は強連続なユニタリ一径数群であり、面積の全てのスペクトル射影と可換である。$D(\widehat A)$ 上で

$$
\lim_{\tau\to0}\frac{B_\sigma(\tau)\psi-\psi}{\tau}
=-\frac{i\sigma}{\kappa\hbar}\widehat A\psi
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

面積のスペクトル値ごとに位相を掛けます。群の積は位相の積になり、微分できる状態は面積の二乗の期待値が有限な状態です。

<!-- proof-start -->
### 証明

[非有界自己共役作用素のスペクトル定理](../../../解析系/QM/QM6/index.md#thm-qm6-unbounded-self-adjoint-spectral)により $\widehat A$ の射影値測度を $E_A$ とします。[Borel関数計算](../../../解析系/QM/QM6/index.md#def-qm6-borel-functional-calculus)では $B_\sigma(\tau)$ は関数 $b_\tau(a)=e^{-i\tau\sigma a/(\kappa\hbar)}$ に対応します。$|b_\tau|=1$ なので [スペクトル位相作用素のユニタリ性](../../../解析系/QM/QM6/index.md#prop-qm6-spectral-phase-unitary)が適用できます。

逆作用素は $B_\sigma(-\tau)$ です。$b_\tau b_s=b_{\tau+s}$ から群の積が従います。

任意のBorel集合 $I$ の射影は指示関数 $1_I$ に対応するので $b_\tau1_I=1_I b_\tau$ です。

$\mu_\psi(I)=\langle\psi,E_A(I)\psi\rangle$ と置きます。全測度は $\mu_\psi(\mathbb R)=\|\psi\|^2$ です。以下、集合としての $I$ と恒等作用素としての $I$ は文脈で区別し、$a$ は積分変数、$\psi$ は固定ベクトルです。[有界 Borel 関数の射影値積分](../../../解析系/QM/QM3/index.md#def-qm3-spectral-integral)の構成では、互いに素な集合に対応する射影の像は直交します。単関数 $s=\sum_j c_j1_{I_j}$ については

$$
\left\|\sum_j c_j E_A(I_j)\psi\right\|^2
=\sum_j |c_j|^2\mu_\psi(I_j)
=\int |s(a)|^2\,d\mu_\psi(a).
$$

有界関数 $b_\tau-1$ を単関数で一様近似すると、作用素ノルム収束と有限測度上の積分の収束から、この等式は $b_\tau-1$ にも成り立ちます。従って

$$
\|(B_\sigma(\tau)-I)\psi\|^2
=\int |b_\tau(a)-1|^2\,d\mu_\psi(a).
$$

被積分関数は点ごとに零へ収束し、4以下です。[優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)の条件を満たすため零に収束します。群の積から任意の時刻で強連続です。

さらに $|e^{ix}-1|\le |x|$ は $e^{ix}-1=\int_0^x ie^{it}\,dt$ から従います。ここで $c=\sigma/(\kappa\hbar)$ と置きます。$\tau\ne0$ の差商と候補の微分の差に対応する関数は

$$
g_\tau(a)=\frac{e^{-i\tau ca}-1}{\tau}+ica
$$

です。$\tau$ を零に近づけ、$a$ と $\psi$ は固定します。指数関数の微分から各 $a$ で $g_\tau(a)\to0$ です。$|u+v|\le |u|+|v|$ を差商の二項に適用し、上で導いた $|e^{ix}-1|\le |x|$ に $x=-\tau ca$ を代入すると

$$
|g_\tau(a)|\le \frac{|e^{-i\tau ca}-1|}{|\tau|}+|ca|\le |ca|+|ca|=\frac{2a}{\kappa\hbar}.
$$

[非有界スペクトル積分の定義域とノルム](../../../解析系/QM/QM6/index.md#prop-qm6-unbounded-integral-domain)により $\psi\in D(\widehat A)$ なら $\int a^2\,d\mu_\psi(a)<\infty$ です。[Borel関数計算](../../../解析系/QM/QM6/index.md#def-qm6-borel-functional-calculus)による誤差のノルム二乗は

$$
\left\|\frac{B_\sigma(\tau)\psi-\psi}{\tau}+ic\widehat A\psi\right\|^2
=\int |g_\tau(a)|^2\,d\mu_\psi(a).
$$

任意の零に収束する非零のパラメータ列について、右辺は $4a^2/(\kappa^2\hbar^2)$ で支配されます。再び[優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)を使うと誤差は零に収束し、ノルムでの微分が成立します。
<!-- proof-end -->

例えば二つの面積 $a_1,a_2$ を持つ模型で $\widehat A=\operatorname{diag}(a_1,a_2)$ とすると、各成分に対応する位相は異なります。固定面積 $a_1$ の空間の中だけでは全ての状態に同じ位相が掛かります。この表現だけから自己共役なブースト角演算子の存在や、全実数にわたる面積並進を結論することはできません。

面積を実数全体で平行移動する正準関係と正の面積は一般には両立しません。もし全ての実数 $s$ についてユニタリ $W(s)$ が $W(s)^*\widehat A W(s)=\widehat A+sI$ を満たすなら、スペクトルの下限が全ての $s$ に対して不変でなければなりません。非零空間の正の自己共役作用素のスペクトルは非空で下に有界なので、これは不可能です。従って古典的な共役性は、この強い形の量子正準関係を自動的には保証しません。

## 2. 面積と時計で準備する状態を選ぶ

[AQG31の時計のレゾルベントによる準備](../AQG31/index.md#prop-aqg31-clock-resolvent)では、正の自己共役な時計を仮定し、スペクトル値の大きい成分を抑えました。ここでは測定値が所定範囲に入る成分だけを残します。

面積が既知の準備空間 $K_a$ を選ぶ場合、面積は $aI$ として作用します。そこで時計の正の自己共役作用素を $T_a$ とし、時計の許容区間を $J$ とします。異なる面積をまとめる場合は、面積と時計の射影が互いに可換という条件が必要になります。単に二つの演算子の積を作るだけでは直交射影になりません。

<a id="def-aqg33-area-clock-sector"></a>

<!-- formal-statement-start -->
> **定義（面積と時計で制限した準備空間）**
> 正の自己共役作用素 $\widehat A,T$ が同じHilbert空間 $H$ にあり、そのスペクトル射影 $E_A(I),E_T(J)$ が任意のBorel集合 $I,J$ について可換であるとする。Borel集合である面積の範囲 $I$ と時計の範囲 $J$ を指定した準備空間を

$$
H_{I,J}=E_A(I)E_T(J)H
$$

> とする。固定面積 $a$ の表現 $K_a$ では $I=\{a\}$ と取れ、準備空間は $E_{T_a}(J)K_a$ となる。
<!-- formal-statement-end -->

### 定義の具体例

<!-- definition-example-start: def-aqg33-area-clock-sector -->

$H=\mathbb C^3$ として同じ正規直交基底で

$$
\widehat A=\operatorname{diag}(2,2,3),
\qquad T=\operatorname{diag}(1,4,1)
$$

とします。この行列は標準正規直交基底 $e_1,e_2,e_3$ で各基底ベクトルに掛かる面積値・時計値を表します。対角成分をそれぞれ $a_k,t_k$ と書くと、任意の $x=\sum_{k=1}^3 x_ke_k$ に対し、

$$
\langle x,\widehat A x\rangle=\sum_{k=1}^3 a_k|x_k|^2,\qquad
\langle x,Tx\rangle=\sum_{k=1}^3 t_k|x_k|^2.
$$

全ての係数は実かつ正なので、共役転置は元の行列と一致し、両二次形式は非負です。[射影値測度の有限次元例](../../../解析系/QM/QM3/index.md#def-qm3-pvm)に従うと、任意のBorel集合 $I,J$ に対して

$$
E_A(I)x=\sum_{k=1}^3 1_I(a_k)x_ke_k,\qquad
E_T(J)x=\sum_{k=1}^3 1_J(t_k)x_ke_k.
$$

ここで $1_I$ は集合内で1、外で0となる指示関数です。積では各係数に $1_I(a_k)1_J(t_k)$ を掛けるだけなので、順序を交換しても同じです。$I=\{2\}$、$J=[0,2]$ と置けば

$$
E_A(I)=\operatorname{diag}(1,1,0),
\qquad E_T(J)=\operatorname{diag}(1,0,1).
$$

第一射影で面積2の成分を、第二射影で時計2以下の成分を残すので、積は $\operatorname{diag}(1,0,0)$ です。積の像は第一基底ベクトルが張る空間です。

**定義の確認**：対角表示の固有値は全て正であり、二作用素は自己共役です。任意のBorel集合に対応する射影も同じ基底で対角なので強可換性を満たします。指定範囲への二射影の積を計算すると第一基底方向だけが残り、定義した準備空間は $\mathbb C e_1$ です。

<!-- definition-example-end -->

一般にも $P=E_A(I)$、$R=E_T(J)$ と書くと、可換性により $(PR)^*=RP=PR$ かつ $(PR)^2=P^2R^2=PR$ です。従って直交射影です。像の任意の元は $P,R$ で不変であり、逆に両方で不変な $\xi$ は $PR\xi=\xi$ を満たすため、その像は二つの像の共通部分と一致します。

$H_{I,J}$ は閉部分空間ですが、非零かどうかも次元も定義だけでは分かりません。[時計射影の圧縮と階数1作用素](../AQG32/index.md#prop-aqg32-compressed-rank-one)で分かったように、全有界作用素が残ることと有限次元であることは別です。時計の固有値の個数が有限でも各固有空間の次元は無限かもしれません。

## 3. 反対向きの角を合わせる

古典的には[AQG24の切断面の法線ブースト整合式](../AQG24/index.md#prop-aqg24-cut-boost-match)で両側の参照枠を照合しました。量子論ではまず、二つの独立な準備空間 $H_+,H_-$ のHilbertテンソル積を使います。積状態 $u\otimes v$ の内積を因子の内積の積とし、その線形包を完備化した空間です。

面積値の異なる準備空間の集まりを可算直和にした模型を扱います。これは面積の離散性を証明するためではなく、整合条件を成分ごとに計算するための仮定です。直和の元は各空間の成分からなり、そのノルム二乗は各成分のノルム二乗の和です。

<a id="prop-aqg33-matching"></a>

<!-- formal-statement-start -->
> **命題（同時ブースト不変性と面積整合）**
> $H_\pm=\bigoplus_{a\in S_\pm}K_{\pm,a}$ とする。$S_\pm$ は非負実数の可算集合で、各 $K_{\pm,a}$ はHilbert空間とする。面積作用素は各成分に $a$ を掛ける自己共役な直和作用素（定義域は $\sum_a a^2\|\psi_a\|^2<\infty$ を満たす元）とし、$B_\pm$ は[面積による一定ブーストの量子表現](#prop-aqg33-boost-representation)で $\sigma=\pm1$ とした群とする。
> 全ての $\tau\in\mathbb R$ に対して

$$
(B_+(\tau)\otimes B_-(\tau))\psi=\psi
$$

> を満たす状態の閉部分空間は

$$
H_{\mathrm{match}}
=\bigoplus_{a\in S_+\cap S_-}K_{+,a}\otimes K_{-,a}
$$

> である。
<!-- formal-statement-end -->

### 証明の見取り図

二つの面積が一致すれば位相は相殺されます。異なる面積の成分は実数全体のブーストに対して同じままではいられません。

<!-- proof-start -->
### 証明

各空間の直和成分は互いに直交します。この節の導入で説明した積内積を各成分に適用すると、

$$
\langle u_a\otimes v_b,u_{a'}'\otimes v_{b'}'\rangle
=\langle u_a,u_{a'}'\rangle\langle v_b,v_{b'}'\rangle
$$

です。$a\ne a'$ または $b\ne b'$ なら少なくとも一方の因子が零になります。従って異なる組の積成分は直交し、有限和のノルム二乗は各成分のノルム二乗の和です。また両引数を同じにすると $\|u\otimes v\|=\|u\|\|v\|$ です。

各因子の有限直和近似 $u_n\to u$、$v_n\to v$ を取ります。テンソル積は各変数について線形なので

$$
u\otimes v-u_n\otimes v_n
=(u-u_n)\otimes v+u_n\otimes(v-v_n).
$$

従って

$$
\|u\otimes v-u_n\otimes v_n\|
\le \|u-u_n\|\|v\|+\|u_n\|\|v-v_n\|.
$$

右辺は $\|u_n\|$ が有界であることと各因子の収束から零に収束します。有限個の積ベクトルの和にもこの近似を適用でき、積ベクトルの有限和はHilbertテンソル積に稠密です。従って完備化すると

$$
H_+\otimes H_-=\bigoplus_{(a,b)}K_{+,a}\otimes K_{-,b}.
$$

任意の $\psi$ の成分を $\psi_{ab}$ と書きます。群は成分ごとに

$$
(B_+(\tau)\otimes B_-(\tau))\psi_{ab}
=e^{-i\tau(a-b)/(\kappa\hbar)}\psi_{ab}
$$

と作用します。不変なら各成分の直交射影を取ることで

$$
(e^{-i\tau(a-b)/(\kappa\hbar)}-1)\psi_{ab}=0
$$

が全ての $\tau$ で成立します。$a\ne b$ なら $\tau=\pi\kappa\hbar/(a-b)$ を選ぶと係数は $-2$ なので $\psi_{ab}=0$ です。$a=b$ なら全ての $\tau$ で係数は零となり制限はありません。従って主張の直和が得られます。直交成分を選択する操作はノルム1以下の射影なので、その像は閉じています。
<!-- proof-end -->

二準備空間がともに $\mathbb C^2$ で面積が $2,3$ の場合、積基底のうち $|2,2\rangle$ と $|3,3\rangle$ が残ります。両者の任意の重ね合わせも残ります。一方 $|2,3\rangle$ は同時ブーストで位相が変わります。

この条件は一定ブーストだけを扱っています。[AQG20の重み付き面積による法線ブースト電荷](../AQG20/index.md#prop-aqg20-weighted-boost-charge)では面積分布も測ることができました。従って全体の面積が一致しても局所的な角データ、四脚、接続や他の表面対称性が整合するとは限りません。原論文の空間的貼り合わせ写像を $J_t$ と書くと、一定ブースト不変空間のうち残りの条件を満たす状態から和領域の状態へ移す写像です。その定義域、内積保存性、存在は追加の責務です。

## 4. 連続面積では何が変わるか

スペクトルが連続なら、ある面積の値を指定しても通常のHilbert空間の中に正規化できる状態がないことがあります。以下では $a,b$ を正側・負側の面積変数とし、二次元Lebesgue測度 $da\,db$ に関する二乗可積分関数の空間を考えます。関数は測度零の集合での違いを同一視します。積空間の対角集合にも同じ問題が起きます。

<a id="prop-aqg33-continuous-matching"></a>

<!-- formal-statement-start -->
> **命題（連続面積の対角条件と零部分空間）**
> $H=L^2((0,1)^2,da\,db)$ 上で、同時ブーストが

$$
(B(\tau)\psi)(a,b)=e^{-i\tau(a-b)/(\kappa\hbar)}\psi(a,b)
$$

> と作用するとする。全ての実数 $\tau$ に対する不変部分空間は $\{0\}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

面積差が零の点だけが残りますが、平面の対角線は二次元測度が零です。通常の二乗可積分関数では、その上だけの値はノルムに寄与しません。

<!-- proof-start -->
### 証明

$\tau=\kappa\hbar$ という一つの値で不変性を課します。すると

$$
(e^{-i(a-b)}-1)\psi(a,b)=0
$$

がほとんど至る所で成立します。$-1<a-b<1$ では $e^{-i(a-b)}=1$ と $a=b$ は同値です。従って $\psi$ は対角線の外でほとんど至る所零です。対角線は任意の正整数 $n$ について幅 $2/n$ の帯 $|a-b|<1/n$ に含まれ、この帯の面積は $2/n$ 以下です。ゆえに対角線の測度は零です。よって $\|\psi\|^2=0$ であり、Hilbert空間の元として零です。逆に零は全ての $\tau$ に対して不変です。
<!-- proof-end -->

連続面積の模型でデルタ関数を使った形式的な整合状態を導入するなら、別の内積や制約の処理が必要です。上の計算はその構成を否定しているのではなく、元の積Hilbert空間の閉部分空間としては得られないことを示しています。

## 5. 次講への接続

ここで空間的な整合条件を調べました。次講では、空間的貼り合わせによって切断面の状態空間が適切に定められたと仮定して、時間方向に振幅を合成します。面積スペクトルの離散性や全重力制約の解の存在はまだ仮定から導出していません。

## 6. 演習

<a id="ex-aqg33-a01"></a>

### 演習 AQG33-A1：向きと位相
- Level: A
- 問題: $\kappa\hbar=1$、面積3の状態に $\tau=\pi/3$ の正側と負側のブーストを作用させよ。

<!-- solution-start -->
**詳細解答。** [一定ブーストの量子表現](#prop-aqg33-boost-representation)では正側の位相は $e^{-i\pi}=-1$、負側は $e^{i\pi}=-1$ です。積は1です。一般の $\tau$ でも面積が同じなら $e^{-3i\tau}e^{3i\tau}=1$ です。
<!-- solution-end -->

<a id="ex-aqg33-a02"></a>

### 演習 AQG33-A2：面積の射影
- Level: A
- 問題: $\widehat A=\operatorname{diag}(1,3,3,5)$ の区間 $[2,4]$ に対応する射影と階数を求めよ。

<!-- solution-start -->
**詳細解答。** [射影値測度の有限次元例](../../../解析系/QM/QM3/index.md#def-qm3-pvm)に従います。スペクトル値1,5は区間外、3は区間内です。指示関数を作用させると $E_A([2,4])=\operatorname{diag}(0,1,1,0)$ です。像は第二・第三基底ベクトルの張る空間で、階数は2です。
<!-- solution-end -->

<a id="ex-aqg33-a03"></a>

### 演習 AQG33-A3：時計の制限
- Level: A
- 問題: $\widehat A=\operatorname{diag}(1,1,2)$、$T=\operatorname{diag}(4,2,2)$ とする。面積1、時計3以下の準備空間を求めよ。

<!-- solution-start -->
**詳細解答。** [面積と時計で制限した準備空間](#def-aqg33-area-clock-sector)を使います。両者は対角で射影が可換です。$E_A(\{1\})=\operatorname{diag}(1,1,0)$、$E_T([0,3])=\operatorname{diag}(0,1,1)$ なので積は $\operatorname{diag}(0,1,0)$、像は第二基底ベクトルの張る空間です。
<!-- solution-end -->

<a id="ex-aqg33-a04"></a>

### 演習 AQG33-A4：不一致の位相
- Level: A
- 問題: 面積2と5の積成分で、同時ブーストの位相が $-1$ となる正の $\tau$ を一つ求めよ。

<!-- solution-start -->
**詳細解答。** [同時ブースト不変性と面積整合](#prop-aqg33-matching)の成分ごとの位相を使います。電荷差は $(2-5)/\kappa=-3/\kappa$ です。指数は $3i\tau/(\kappa\hbar)$ なので $\tau=\pi\kappa\hbar/3$ とすれば $e^{i\pi}=-1$ です。従ってこの非零成分は全てのブーストに不変ではありません。
<!-- solution-end -->

<a id="ex-aqg33-b01"></a>

### 演習 AQG33-B1：非可換な測定制限
- Level: B
- 問題: $\mathbb C^2$ 上で $P=\operatorname{diag}(1,0)$、$R=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ とする。両者が直交射影であることを確認し、積が直交射影でないことを示せ。

<!-- solution-start -->
**詳細解答。** 両者は実対称で $P^2=P$、$R^2=R$ です。ところが

$$
PR=\frac12\begin{pmatrix}1&1\\0&0\end{pmatrix},
\qquad
RP=\frac12\begin{pmatrix}1&0\\1&0\end{pmatrix}.
$$

$(PR)^*=RP\ne PR$ で、さらに $(PR)^2=PR/2$ です。可換性がないので本文の積射影の証明の $PRPR=P^2R^2$ という手順が壊れます。両像の共通部分自体は零です。
<!-- solution-end -->

<a id="ex-aqg33-b02"></a>

### 演習 AQG33-B2：重複度の計算
- Level: B
- 問題: 正側の面積2,3の空間の次元を2,1、負側の面積2,4の空間の次元を3,5とする。不変空間の次元を求め、全積空間の次元と比較せよ。

<!-- solution-start -->
**詳細解答。** [同時ブースト不変性と面積整合](#prop-aqg33-matching)では共通面積は2だけです。正側の面積2の基底を $u_1,u_2$、負側を $v_1,v_2,v_3$ とすると6個の $u_i\otimes v_j$ は内積の積により正規直交し、当該積空間を張ります。従って次元は6です。全積空間は $(2+1)(3+5)=24$ 次元なので18次元分が除かれます。
<!-- solution-end -->

<a id="ex-aqg33-b03"></a>

### 演習 AQG33-B3：連続面積の近似
- Level: B
- 問題: $L^2((0,1)^2)$ で $A_+,A_-$ をそれぞれ $a,b$ を掛ける作用素とする。$D_\epsilon=\{|a-b|<\epsilon\}$、$0<\epsilon<1$ とする。帯の面積を求め、その指示関数を正規化した状態で $\|(A_+-A_-)\psi_\epsilon\|$ を評価せよ。

<!-- solution-start -->
**詳細解答。** 帯の外は一辺 $1-\epsilon$ の直角二等辺三角形二つです。帯の面積は $m_\epsilon=1-(1-\epsilon)^2=2\epsilon-\epsilon^2$ です。$\psi_\epsilon=1_{D_\epsilon}/\sqrt{m_\epsilon}$ ならノルム二乗は1です。差作用素は関数 $a-b$ の乗算なので

$$
\|(A_+-A_-)\psi_\epsilon\|^2
=\frac1{m_\epsilon}\int_{D_\epsilon}(a-b)^2\,da\,db
\le\epsilon^2.
$$

しかしノルム1の厳密不変状態が存在するわけではありません。[連続面積の対角条件と零部分空間](#prop-aqg33-continuous-matching)により厳密な不変空間は零です。
<!-- solution-end -->

<a id="ex-aqg33-c01"></a>

### 演習 AQG33-C1：面積と時計を同時に合わせる
- Level: C
- 問題: 両側の面積値を $1,2$ とする。各側の各面積空間は $\mathbb C^2$。面積1で正側時計は $\operatorname{diag}(1,3)$、負側は $\operatorname{diag}(2,5)$、面積2では正側時計は $\operatorname{diag}(1,2)$、負側は $\operatorname{diag}(1,3)$ とする。両側の時計を2以下に制限し、一定ブースト整合空間の正規直交基底と次元を求めよ。

<!-- solution-start -->
**詳細解答。** まず[面積と時計で制限した準備空間](#def-aqg33-area-clock-sector)により各面積空間で時計射影を適用します。面積1では正側も負側も第一基底だけが残ります。面積2では正側の両基底、負側の第一基底が残ります。時計射影は固定面積成分の内部で作用するので面積射影および一定ブーストと可換です。

次に[同時ブースト不変性と面積整合](#prop-aqg33-matching)を適用します。$e_{\sigma,a,k}$ を側 $\sigma$、面積 $a$、基底番号 $k$ の標準基底ベクトルと書きます。残る基底は

$$
e_{+,1,1}\otimes e_{-,1,1},\quad
e_{+,2,1}\otimes e_{-,2,1},\quad
e_{+,2,2}\otimes e_{-,2,1}
$$

です。積内積によりこれらは正規直交し、異なる面積の組は除かれるので空間を張ります。次元は $1\cdot1+2\cdot1=3$ です。ただし局所面積分布などは指定していないため、全重力制約を満たす状態数が3という結論ではありません。
<!-- solution-end -->
