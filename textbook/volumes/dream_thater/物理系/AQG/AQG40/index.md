# AQG40 面積離散性・AdS境界の状態数

## 1. 有限次元性が得られたら何が言えるか

[AQG39の振幅の符号による条件付き有限次元性](../AQG39/index.md#prop-aqg39-sign-contradiction)では、有限の因果ダイヤモンドの物理空間が有限次元になるための条件を調べました。本講はその条件が満たされた場合の帰結と、反射境界を持つ反 de Sitter（AdS）時空のエネルギー制限を分けて扱います。[原論文 §5.2](https://arxiv.org/html/2611.34924v1#S5.SS2) の式(5.39)–(5.49)に対応します。

$H_{\mathscr D}$ は非零有限次元Hilbert空間とし、$G_N,\hbar>0$ とします。無次元化した面積は自己共役作用素で、

$$
S=\frac{\widehat{\mathscr A}}{4G_N\hbar},\qquad 0\le S\le s_*I
$$

を満たすとします。

重み $e^{-S}$ のトレースを $Z_{\mathscr D}$、規格化した正作用素を $\rho_{\mathscr D}$ と書きます。正でトレース1の作用素は[密度作用素](../../../解析系/VN/VN5/index.md#def-vn5-density-operator)です。

内積は第二変数で線形とし、$\mathcal L(H)$ は空間 $H$ 上の全有界線形作用素とします。$E_S(J)$ は[射影値測度](../../../解析系/QM/QM3/index.md#def-qm3-pvm)による面積帯 $J$ への直交射影です。

<a id="prop-aqg40-area-spectrum"></a>

<!-- formal-statement-start -->
> **命題（有限次元の面積分解と熱的重み）**
> $H_{\mathscr D}$ の次元を $n\ge1$ とし、$0\le S\le s_*I$ とする。異なる固有値を $s_1,\ldots,s_q$、その重複度を $n_j$ とすると、$q\le n$ である。さらに

$$
H_{\mathscr D}=\bigoplus_{j=1}^q E_S(\{s_j\})H_{\mathscr D},
$$

$$
Z_{\mathscr D}=\sum_{j=1}^q n_j e^{-s_j},
\qquad ne^{-s_*}\le Z_{\mathscr D}\le n,
$$

$$
\rho_{\mathscr D}=Z_{\mathscr D}^{-1}e^{-S},
\qquad n=Z_{\mathscr D}\operatorname{Tr}(\rho_{\mathscr D} e^S).
$$
<!-- formal-statement-end -->

### 証明の見取り図

[自己共役作用素のスペクトル定理](../../../解析系/QM/QM6/index.md#thm-qm6-unbounded-self-adjoint-spectral)を有限次元の場合に使い、正規直交固有基底で表すと、重みも同じ基底で対角化されます。各固有ベクトルが一個ずつ正の重みを持ちます。

<!-- proof-start -->
### 証明

固有値 $s_j$ の正規直交固有ベクトルを $e_{j,a}$（$1\le a\le n_j$）とします。異なる固有値の空間は直交し、全基底は $n=\sum_j n_j$ 個です。各 $n_j\ge1$ より $q\le n$ です。固有値は $[0,s_*]$ にあるため

$$
e^{-S}e_{j,a}=e^{-s_j}e_{j,a},
\qquad e^{-s_*}\le e^{-s_j}\le1 .
$$

全対角成分を加えてトレースとその上下界を得ます。特に $Z_{\mathscr D}>0$ で規格化できます。また $e^{-S}e^S=I$ なので

$$
Z_{\mathscr D}\operatorname{Tr}(\rho_{\mathscr D}e^S)
=\operatorname{Tr}(e^{-S}e^S)=\operatorname{Tr}(I)=n.
$$
<!-- proof-end -->

面積 $\mathscr A_j=4G_N\hbar s_j$ はこの空間では有限種類です。例えば $H_{\mathscr D}=\mathbb C^3$ の標準正規直交基底で $S=\operatorname{diag}(0,\log2,\log2)$ とします。対角成分は非負の実数であり、$S$ は自己共役で $0\le S\le (\log2)I$ です。$Z_{\mathscr D}=1+1/2+1/2=2$ なので

$$
\rho_{\mathscr D}=\operatorname{diag}(1/2,1/4,1/4).
$$

この行列は自己共役で、任意の $x=(x_1,x_2,x_3)$ について $\langle x,\rho_{\mathscr D}x\rangle=|x_1|^2/2+|x_2|^2/4+|x_3|^2/4\ge0$、トレースは $1$ です。面積0の確率も面積 $4G_N\hbar\log2$ の確率も $1/2$ です。面積固有値の重複度を数え忘れてはいけません。

この離散性は選んだ有限ダイヤモンド内での結果です。サイズを拡大した空間の合併や無切断の面積作用素の全スペクトルについては別途検討が必要です。また離散スペクトルだけから有限次元性は従いません。

## 2. ブースト応答から面積を変える行列要素を探す

[AQG33の面積による一定ブーストの量子表現](../AQG33/index.md#prop-aqg33-boost-representation)を使い、面積基底でブースト $U_\eta=e^{i\eta S/(2\pi)}$ を計算します。$P_j=E_S(\{s_j\})$ と書くと、任意の有界作用素 $R$ のブロックは

$$
P_k U_\eta R U_\eta^\dagger P_j
=e^{i\eta(s_k-s_j)/(2\pi)}P_kRP_j.
$$

実際 $P_kU_\eta=e^{i\eta s_k/(2\pi)}P_k$、$U_\eta^\dagger P_j=e^{-i\eta s_j/(2\pi)}P_j$ です。全ての非対角ブロックが零ならブースト後も $R$ は不変です。従って非零の応答があれば、異なる面積を結ぶ非零のブロックが存在します。逆に非零ブロックがあっても、特定の $\eta$ では位相が一致したり、特定の状態で期待値が相殺したりすることがあります。

[AQG38の非零準備状態からの射影された生成空間](../AQG38/index.md#prop-aqg38-preparation-span)が成立すると仮定します。観測量の表現を $\pi$、代数の元を $X$、非零の単位準備ベクトルを $\psi$ と書きます。

ここでは $\pi$ の像の強閉包が $\mathcal L(H_{\mathscr D})$ であると仮定し、引用した命題を $P=I$ に対して適用します。従って $\pi(X)\psi$ は全空間で稠密です。

有界な射影 $P_j$ を掛けた集合は $P_jH_{\mathscr D}$ に稠密です。$\psi$ が最初から面積帯 $j$ に属する必要はありません。

異なる面積間の非零ブロック $P_kRP_j$ に対し、全ての準備ベクトルで

$$
P_kRP_j\pi(X)\psi=0
$$

と仮定します。$P_j\pi(X)\psi$ の稠密性と有界性から、$P_kRP_j$ は $P_jH_{\mathscr D}$ 上で零となり矛盾します。

従って式(5.41)のような面積間遷移を実現する準備が存在します。

例えば標準正規直交基底で $S=\operatorname{diag}(0,1)$、$R=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ とします。$\eta=\pi$ では $U_\eta=\operatorname{diag}(1,i)$ なので

$$
U_\eta R U_\eta^\dagger=\begin{pmatrix}0&-i\\i&0\end{pmatrix}.
$$

対角作用素ではこの変化は起きません。

## 3. AdS境界のエネルギーと零になるはずの振幅

境界Hilbert空間を $H$、その時間発展を生成する自己共役Hamiltonianを $H_\partial$、その有限な下界を $E_0$ とします。$H_\partial$ 自体は非有界でも構いません。反射境界により境界での時間発展を扱う設定です。逆温度 $\beta>0$ はエネルギーの逆数の単位を持ち、原論文の半周期に対応する作用素は

$$
C=\exp[-\beta(H_\partial-E_0 I)/2],\qquad
W=C^\dagger C=e^{-\beta(H_\partial-E_0 I)} .
$$

[自己共役作用素の Borel 関数計算](../../../解析系/QM/QM6/index.md#def-qm6-borel-functional-calculus)で $E\ge E_0$ なら $0<e^{-\beta(E-E_0)}\le1$ なので、$C,W$ は全空間上の有界作用素であり $0<W\le I$ です（厳密な正とは核が零という意味で、正の一様下界を意味しません）。境界Hilbert空間の正規直交基底 $(u_i)$ に対し $w_i=\langle u_i,Wu_i\rangle$ と置きます。

前節の有限ダイヤモンドで異なる面積が存在し、面積帯 $J$ がその一部だけを含むとします。面積固有基底を $(e_a)_{a=1}^n$ とし、ここでは重複度を含めて $Se_a=s_a e_a$ と添字を振り直します。[有限次元の面積分解と熱的重み](#prop-aqg40-area-spectrum)から密度作用素の対角成分は $v_a=e^{-s_a}/Z_{\mathscr D}>0$ であり、$\sum_a v_a=1$ です。帯に入る確率 $p=\sum_{a:s_a\in J}v_a$ は $0<p<1$ です。

$\mathbf1_J(s)$ は $s\in J$ のとき1、それ以外は0となる指示関数です。ダイヤモンド側の挿入を $E_S(J)-pI$ とすると、各基底での期待値を足して

$$
\operatorname{Tr}(\rho_{\mathscr D}(E_S(J)-pI))=\sum_a v_a\mathbf1_J(s_a)-p\sum_a v_a=0.
$$

境界側とダイヤモンド側が独立に時間発展し、振幅が積に分解されるなら、有限個の対 $(i,a)$ の集合 $F$ に対する振幅は

$$
T_F=\sum_{(i,a)\in F}w_i v_a(\mathbf1_J(s_a)-p).
$$

これが原論文(5.44)です。全ての $a$ をまとめて足せば各 $i$ ごとに零になりますが、無限和では順序によらず零になるとは限りません。

<a id="prop-aqg40-joint-sum"></a>

<!-- formal-statement-start -->
> **命題（独立な二成分の部分和と熱的トレース）**
> $(w_i)_{i\in L}$ を非負の族、$v_a>0$（$1\le a\le n$）を総和1の重みとする。空でない真部分集合 $J_0\subset\{1,\ldots,n\}$ に対し $p=\sum_{a\in J_0}v_a$ とする。有限部分集合 $F\subset L\times\{1,\ldots,n\}$ について

$$
T_F=\sum_{(i,a)\in F}w_i v_a(\mathbf1_{J_0}(a)-p)
$$

> とする。有限集合の包含順に沿う部分和 $T_F$ が収束することと、非負の和 $\sum_{i\in L}w_i$ が有限であることは同値である。収束する場合の極限は零である。
<!-- formal-statement-end -->

### 証明の見取り図

一行分（$i$ を固定した全ての $a$）の総和は零です。しかし行の一部だけを選べるなら負の成分ばかり追加できます。

<!-- proof-start -->
### 証明

まず $c_a=v_a(\mathbf1_{J_0}(a)-p)$ と置きます。帯の内側と外側について足すと

$$
\sum_{a\in J_0}c_a=(1-p)p,\qquad
\sum_{a\notin J_0}c_a=-p(1-p).
$$

従って $\sum_a c_a=0$、$\sum_a|c_a|=2p(1-p)>0$ です。$\sum_i w_i$ が有限なら絶対和は

$$
\sum_{i,a}|w_i c_a|=2p(1-p)\sum_i w_i<\infty .
$$

任意の $\epsilon>0$ に対し有限個の $i$ を選び残りの $w_i$ の和を $\epsilon/[2p(1-p)]$ 未満にできます。それらの行を全て含む部分和は、完成した行の寄与が零で、残りの寄与の絶対値が $\epsilon$ 未満です。

逆に $T_F$ が収束すると仮定します。任意の有限集合に含まれる $i$ の行を全て完成させた有限集合では $T_F=0$ なので、極限は零です。ある有限集合 $F_0$ 以後は $|T_F|<1$ です。$F_0$ の全行を完成させた集合を $F_1$ とします。

もし $\sum_iw_i=\infty$ なら、未使用の $i$ の中から有限集合 $L_1$ を選んで $\sum_{i\in L_1}w_i>1/(pv_{a_0})$ とできます。ここで $a_0\notin J_0$ を一つ固定しました。$F=F_1\cup(L_1\times\{a_0\})$ とすると

$$
T_F=-pv_{a_0}\sum_{i\in L_1}w_i<-1
$$

となります。$F\supset F_0$ なので矛盾です。
<!-- proof-end -->

例えば $w_i=1/i$、$v_1=v_2=1/2$、$J_0=\{1\}$ では各行の寄与は $1/(4i)$ と $-1/(4i)$ です。行単位の和は常に零ですが、負の列だけを十分追加するとどれだけでも小さくできます。従って原論文(5.45)は、任意の有限部分集合に沿う貼り合わせの収束を仮定したときに得られます。行単位だけの規定された切断極限では不足します。

## 4. 熱的トレースから有限エネルギー帯を数える

正作用素のトレースは正規直交系の有限部分和の上限として定められ、有限ならトレース級です。可分空間での基底和による定義は[標準トレース](../../../解析系/VN/VN5/index.md#thm-vn5-standard-bh-trace)で学びました。一般の基底でも、有限集合の包含順の非負和として扱えます。実際、任意の有限正規直交系 $(x_k)$ に対し、完全正規直交基底 $(u_i)$ で $W^{1/2}x_k$ を展開すると

$$
\sum_k\langle x_k,Wx_k\rangle=\sum_i\sum_k|\langle W^{1/2}u_i,x_k\rangle|^2\le\sum_i\|W^{1/2}u_i\|^2=\sum_i w_i.
$$

最後の不等号は有限正規直交系への直交射影でノルムが増えないことによります。逆向きは基底の有限部分集合を取ればよいので、基底和と上限は一致します。境界側で前節の貼り合わせが成立すれば

$$
Z_\beta=\operatorname{Tr}e^{-\beta(H_\partial-E_0 I)}<\infty.
$$

高いエネルギーの重みは小さいのに対し、有限のエネルギー帯内の重みには正の下限があります。この違いを使って状態数を評価します。

<a id="prop-aqg40-energy-count"></a>

<!-- formal-statement-start -->
> **命題（熱的トレースと有限エネルギー帯の状態数）**
> 非零Hilbert空間上で $H_\partial$ を自己共役かつ $H_\partial\ge E_0 I$ とし、ある $\beta>0$ に対して $Z_\beta=\operatorname{Tr}e^{-\beta(H_\partial-E_0 I)}<\infty$ とする。任意の $\Lambda\ge0$ について

$$
\dim E_{H_\partial}([E_0,E_0+\Lambda])H
\le e^{\beta\Lambda} Z_\beta.
$$

> また最低固有値が存在し、その重複度は有限である。
<!-- formal-statement-end -->

### 証明の見取り図

低いエネルギーの直交ベクトルを一個加えるごとに一定以上の正のトレースが加わります。その合計が有限なら個数を制限できます。

<!-- proof-start -->
### 証明

$Q_\Lambda=E_{H_\partial}([E_0,E_0+\Lambda])$ とします。スペクトル関数で比較すると

$$
e^{-\beta(H_\partial-E_0 I)}\ge e^{-\beta\Lambda}Q_\Lambda .
$$

$Q_\Lambda H$ の任意の $n$ 個の正規直交ベクトルについて

$$
n e^{-\beta\Lambda}
\le \sum_{k=1}^n\langle u_k,Wu_k\rangle\le Z_\beta.
$$

これが全ての有限の正規直交系について成立するので次元の上界を得ます。

次に $Q_\Lambda$ は $\Lambda\to\infty$ で強く $I$ へ収束します。実際、任意の $\xi$ のスペクトル測度の全質量は $\|\xi\|^2$ で、増加する区間が全スペクトルを覆います。$H\ne\{0\}$ なのである有限の $\Lambda$ で $Q_\Lambda H\ne\{0\}$ です。この空間は有限次元で、$H_\partial$ の制限は有界自己共役です。その最小固有値 $E_{\min}\le E_0+\Lambda$ は補空間のスペクトルより大きくないので全空間の最低固有値です。重複度も有限です。
<!-- proof-end -->

この証明ではエネルギー固有基底の存在を先取りしていません。全エネルギー空間が有限次元とは限りません。例えば $H_\partial e_n=n e_n$、$n=0,1,\ldots$、$E_0=0$ なら $Z_\beta=(1-e^{-\beta})^{-1}$ は全ての $\beta>0$ で有限ですが、空間自体は無限次元です。有限の $\Lambda$ での状態数は $\lfloor\Lambda\rfloor+1$ です。

## 5. 基底状態から生成する境界代数

原論文(5.47)–(5.49)はさらに境界観測量の代数を調べます。境界の[von Neumann代数](../../../解析系/VN/VN2/index.md#def-vn2-von-neumann-algebra) $\mathcal M$ は有界作用素の単位的な随伴閉代数で、[von Neumann の二重可換子定理](../../../解析系/VN/VN2/index.md#thm-vn2-bicommutant)により強作用素位相でも閉じています。強収束とは各ベクトルへの作用がノルム収束することです。$H_\partial$ の有界スペクトル関数が $\mathcal M$ に属すると仮定します。最低固有値の射影 $Q_0$ は有限階数で $\mathcal M$ に属します。

角の代数とは異なり、$Q_0$ の像の全ての行列を最初から観測できるとは仮定しません。$Q_0\mathcal M Q_0$ の非零射影の中で階数が最小のものを $P_0$ と取ります。

<a id="prop-aqg40-ground-sector"></a>

<!-- formal-statement-start -->
> **命題（最小射影からの境界生成空間）**
> $\mathcal M\subset\mathcal L(H)$ をvon Neumann代数、$Q_0\in\mathcal M$ を非零有限階数直交射影とする。$P_0\in Q_0\mathcal M Q_0$ を最小の正の階数を持つ射影、$\xi\in P_0 H$ を単位ベクトルとする。$K=\overline{\mathcal M\xi}$ とおくと

$$
P_0\mathcal M P_0=\mathbb C P_0,\qquad
P_0|_K=|\xi\rangle\langle\xi|.
$$

> $\mathcal M$ の $K$ への制限の強閉包は $\mathcal L(K)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

最小射影の中では観測量はスカラーとしてしか作用できません。しかしその状態から観測量を作用させた空間では、階数1作用素が作れます。

<!-- proof-start -->
### 証明

もし $P_0\mathcal M P_0$ にスカラーでない自己共役作用素 $A$ があれば、$P_0H$ 上の異なる固有値を一つ選んで固有射影を取れます。有限次元なので、異なる固有値を $\lambda_1,\ldots,\lambda_q$ と書けば、$P_0H$ 内の第1固有空間への射影は

$$
\prod_{j=2}^q\frac{A-\lambda_j P_0}{\lambda_1-\lambda_j}
$$

です。固有値 $\lambda_1$ のベクトルには1、それ以外の固有ベクトルには0を掛けるためです。従って代数に属します。階数は0より大きく $\operatorname{rank}P_0$ より小さいので矛盾です。任意の作用素は自己共役な実部と虚部の和で表せるため $P_0\mathcal M P_0=\mathbb CP_0$ です。

$B\in\mathcal M$ に対し $P_0BP_0=\lambda P_0$ とおくと、$\xi=P_0\xi$ から $\lambda=\langle\xi,B\xi\rangle$ です。従って

$$
P_0B\xi=\xi\langle\xi,B\xi\rangle.
$$

有界性と $\mathcal M\xi$ の稠密性から $K$ 上で $P_0$ は $\xi$ への階数1射影です。$K$ は $\mathcal M$ の各作用素とその随伴で不変です。よって $A,B\in\mathcal M$ と $v=A\xi,w=B\xi$ について

$$
(AP_0B^\dagger)|_K=|v\rangle\langle w|.
$$

ここで $|v\rangle\langle w|$ は $x\mapsto v\langle w,x\rangle$ を表します。任意の $v,w\in K$ を $\mathcal M\xi$ の列 $v_n,w_n$ で近似すると、対応する階数1作用素は作用素ノルムで収束します。実際 $\||v\rangle\langle w|\|=\|v\|\|w\|$ なので

$$
\||v_n\rangle\langle w_n|-|v\rangle\langle w|\|\le\|v_n-v\|\|w_n\|+\|v\|\|w_n-w\|\to0.
$$

[AQG32の固定面積の源による全有界作用素の生成](../AQG32/index.md#prop-aqg32-source-factor)と同じ強閉包の論証により全有限階数作用素を含みます。任意の $T\in\mathcal L(K)$ に対して有限階数射影 $P$ を恒等作用素へ強収束させると $TP\to T$ が強収束するので主張を得ます。
<!-- proof-end -->

ここでは境界代数の強閉包を明示しました。制限されたvon Neumann代数が既に強閉であるという標準的な制限表現の結果を併用すれば、原論文の代数の等号になります。

また $H_\partial$ の全スペクトル射影が $\mathcal M$ にあるので $K$ はそれらで還元されます（$K$ と直交補空間の双方が不変）。従って $H_\partial$ を $K$ に制限した自己共役作用素を考えられます。正の熱的重みのトレースは部分空間上で全空間の値を超えないため

$$
0<Z=\operatorname{Tr}_K e^{-\beta H_\partial}
\le e^{-\beta E_0} Z_\beta<\infty .
$$

$\rho=Z^{-1}e^{-\beta H_\partial}|_K$ は正でトレース1です。これが式(5.49)の規格化です。[上側帯KMS条件](../../../解析系/AQFT/AQFT24/index.md#def-aqft24-kms)は熱平衡を時間発展と解析的な相関関数の境界値で特徴付けます。有限次元での逆温度の対応は[物理時間における逆温度βの帯](../../../解析系/AQFT/AQFT24/index.md#thm-aqft24-physical-kms)で確認しました。ここでのトレースの計算自体は、物理的に貼り合わせた振幅がその熱平衡状態を実現することの証明とは区別します。

例えば $\mathcal M=\mathbb C I$、$Q_0=I$、$H=\mathbb C^2$ なら $P_0=I$ でも $K=\mathbb C\xi$ 上では階数1です。全空間での最小射影の階数を1だと先取りしてはいけません。

## 6. 演習

<a id="ex-aqg40-a01"></a>

### 演習 AQG40-A1：面積の重複度
- Level: A
- 問題: $S=\operatorname{diag}(0,\log 2,\log 2,\log 4)$ の $Z_{\mathscr D}$ と $s=\log2$ の測定確率を求めよ。

<!-- solution-start -->
**詳細解答。** [有限次元の面積分解と熱的重み](#prop-aqg40-area-spectrum)から $Z_{\mathscr D}=1+1/2+1/2+1/4=9/4$。帯の重みは $2\cdot1/2=1$ なので確率は $1/(9/4)=4/9$ です。
<!-- solution-end -->


<a id="ex-aqg40-a02"></a>

### 演習 AQG40-A2：ブースト位相
- Level: A
- 問題: $s_k=3,s_j=1,\eta=\pi$ とする。面積間ブロックに掛かる位相を求めよ。

<!-- solution-start -->
**詳細解答。** $e^{i\eta(s_k-s_j)/(2\pi)}=e^{i\pi(3-1)/(2\pi)}=e^i$ です。$k=j$ なら指数は零になります。
<!-- solution-end -->


<a id="ex-aqg40-a03"></a>

### 演習 AQG40-A3：中心化した面積測定
- Level: A
- 問題: $v=(1/4,1/4,1/2)$、$J_0=\{1,2\}$ とする。$p$ と $c_a=v_a(\mathbf1_{J_0}(a)-p)$ を求めよ。

<!-- solution-start -->
**詳細解答。** $p=1/2$、$c_1=c_2=1/8$、$c_3=-1/4$ です。総和は $1/8+1/8-1/4=0$、絶対和は $1/2$ です。
<!-- solution-end -->


<a id="ex-aqg40-a04"></a>

### 演習 AQG40-A4：エネルギー帯の評価
- Level: A
- 問題: $\beta=1,\Lambda=\log 3,Z_\beta=2.5$ とする。許容次元の整数上界を求めよ。

<!-- solution-start -->
**詳細解答。** [熱的トレースと有限エネルギー帯の状態数](#prop-aqg40-energy-count)より次元は $3\cdot2.5=7.5$ 以下です。次元は整数なので7以下です。
<!-- solution-end -->


<a id="ex-aqg40-b01"></a>

### 演習 AQG40-B1：熱的重みと無限次元
- Level: B
- 問題: $H_\partial e_n=2n e_n$、$n\ge0$、$E_0=0,\beta=(\log 2)/2$ とする。$Z_\beta$ と $\Lambda=5$ の状態数、命題による上界を求めよ。

<!-- solution-start -->
**詳細解答。** $e^{-\beta 2n}=2^{-n}$ なので $Z_\beta=\sum_{n=0}^\infty2^{-n}=2$。$2n\le5$ は $n=0,1,2$ で、状態数は3です。[有限エネルギー帯の状態数](#prop-aqg40-energy-count)の上界は $2e^{5\log2/2}=2^{7/2}$、整数として11以下です。上界が厳密な状態数とは限りません。
<!-- solution-end -->


<a id="ex-aqg40-b02"></a>

### 演習 AQG40-B2：行ごとの相殺と全体の極限
- Level: B
- 問題: $w_i=1$（$i\in\mathbb N$）、$v_1=1/3,v_2=2/3,J_0=\{1\}$ とする。最初の $n$ 行を完成させ、さらに第2列の未使用の $m$ 行を加える。部分和を求め、有限部分集合の包含順で収束しないことを示せ。

<!-- solution-start -->
**詳細解答。** $p=1/3$ なので $c_1=2/9,c_2=-2/9$。完成行の寄与は0で、追加分は $-2m/9$。任意の有限集合を含む最初の $n$ 行を選び、さらに $m\ge5$ とすると値は $-10/9$ 以下です。完成行だけの集合では値0なので、包含順の極限は存在しません。[独立な二成分の部分和と熱的トレース](#prop-aqg40-joint-sum)の必要性を確認できました。
<!-- solution-end -->


<a id="ex-aqg40-b03"></a>

### 演習 AQG40-B3：最小射影の階数
- Level: B
- 問題: $H=\mathbb C^2\otimes\mathbb C^2$、$\mathcal M=\mathcal L(\mathbb C^2)\otimes I_2$、$Q_0=I_4$ とする。$P_0=|e_1\rangle\langle e_1|\otimes I_2$、$\xi=e_1\otimes e_1$ に対し $K$ と $P_0|_K$ を求めよ。

<!-- solution-start -->
**詳細解答。** $B\otimes I_2$ が直交射影である条件は $B=B^\dagger$、$B^2=B$ です。第一因子の射影 $B$ の像をテンソル積で表すと $\operatorname{ran}(B\otimes I_2)=\operatorname{ran}B\otimes\mathbb C^2$ なので階数は $2\operatorname{rank}B$ です。非零階数の最小値は2で、$P_0$ は最小です。$(B\otimes I_2)\xi=Be_1\otimes e_1$ であり $Be_1$ は任意の第一因子のベクトルを取れるので $K=\mathbb C^2\otimes\mathbb Ce_1$。$P_0|_K$ は $e_1\otimes e_1$ への階数1射影です。全空間では階数2であることと両立します。
<!-- solution-end -->


<a id="ex-aqg40-c01"></a>

### 演習 AQG40-C1：面積と境界の条件をつなぐ
- Level: C
- 問題: $S=\operatorname{diag}(0,\log3)$ のダイヤモンドと、境界で $H_\partial e_n=(E_0+n)e_n$（$n\ge0$）を考える。$\beta=\log2$ とし、面積0を帯に選ぶ。$v_a,p,Z_\beta$、合同切断の絶対和を求めよ。次に境界を $H_\partial=E_0I$ の無限次元模型に変えるとどの仮定が破れるか説明せよ。

<!-- solution-start -->
**詳細解答。** ダイヤモンドのトレースは $1+1/3=4/3$ です。従って

$$
v=(3/4,1/4),\qquad p=3/4.
$$

境界の重みは $2^{-n}$ であり、幾何級数の和は $Z_\beta=2$ です。[独立な二成分の部分和と熱的トレース](#prop-aqg40-joint-sum)による絶対和は

$$
2p(1-p)Z_\beta=2(3/4)(1/4)2=3/4.
$$

合同切断は順序によらず零へ収束します。

境界を $E_0I$ に変えると全ての $w_i=1$ となり、熱的トレースが発散します。各行の係数は $3/16,-3/16$ のままなので、負の項を $m$ 個追加すると部分和は

$$
-3m/16
$$

となります。従って任意の有限部分集合に沿う収束という貼り合わせの仮定を満たしません。有限ダイヤモンドだけでは境界側の状態数は決まりません。
<!-- solution-end -->
