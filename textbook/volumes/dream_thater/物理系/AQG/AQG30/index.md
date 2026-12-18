# AQG30 物理内積・零ノルム商・完備化

[前講の有限モードGaussian状態](../AQG29/index.md#prop-aqg29-consistent-product)は固定角面積の準備の重なりを計算できるようにしました。しかし面積を変える挿入を含めると、その重なりだけでは十分ではありません。観測量の積に対して複素数を返す状態を全観測量代数上で選び、そこから状態空間そのものを作ります。本講では [Chandrasekaran, §4.2, 式(4.16)–(4.19)および付録C.1](https://arxiv.org/html/2611.34924v1#S4.SS2) の数学的構成を学びます。

以下では内積を第1引数について共役線形とし、$a^*$ は代数の対合（行列・作用素の場合は随伴）を表します。

## 1. 準備の重なりを正の形式で与える

[源変形演算子](../AQG27/index.md#def-aqg27-source-unitary)とその随伴の積・有限線形和が生成する[単位的C*-代数](../../../解析系/OA/OA3/index.md#def-oa3-cstar-algebra)を $\mathcal A$ とします。抽象代数を入力とし、重力の全ての許容変形に対して整合的な代数が構成済みであることをここでは仮定します。

[OA5の状態](../../../解析系/OA/OA5/index.md#def-oa5-state)とは、$\omega(1)=1$ かつ全ての $a\in\mathcal A$ で $\omega(a^*a)\ge0$ を満たす複素線形汎関数です。挿入 $a$ に対応する準備を形式的に $|a\rangle$ と書き、その重なりを

$$
\langle a|b\rangle_\omega=\omega(a^*b)
$$

とします。任意の有限個の準備 $a_1,\ldots,a_n$ に対する行列 $G_{ij}=\omega(a_i^*a_j)$ をGram行列と呼びます。この行列はHermitianです。[正線形汎関数は随伴を複素共役へ送る](../../../解析系/OA/OA5/index.md#lem-oa5-positive-functional-hermitian)ので、$G_{ji}=\overline{G_{ij}}$ です。この行列が正半定値であるとは、全ての複素係数列 $c\in\mathbb C^n$ に対して $c^*Gc\ge0$ であることです。ここで $c^*$ は列ベクトル $c$ の共役転置です。

実際、$\omega$ の正値性を $b=\sum_i c_i a_i$ に適用すれば、

$$
c^*Gc=\sum_{i,j}\bar c_i c_j\omega(a_i^*a_j)
=\omega(b^*b)\ge0.
$$

ただし行列が正定値である（非零の $c$ に対して狭義に正となる）とは限りません。例えば $\mathcal A=M_2(\mathbb C)$、標準基底 $e_1,e_2$ を使い $\omega(a)=\langle e_1,ae_1\rangle$ とします。これは線形で $\omega(1)=1$、$\omega(a^*a)=\|ae_1\|^2\ge0$ です。行列単位 $E_{ij}$ は $E_{ij}e_k=\delta_{jk}e_i$ を満たします。$a=E_{12}$ は非零でも $ae_1=0$ ですから $\omega(a^*a)=0$ です。異なる準備が同じ物理ベクトルを表すことがあります。

## 2. 零ノルムの準備を同一視する

[OA5のGNS零空間](../../../解析系/OA/OA5/index.md#def-oa5-gns-null-space)を $N_\omega=\{a\in\mathcal A:\omega(a^*a)=0\}$ とします。商空間とは、差が $N_\omega$ に属する二つの元を同じ類 $[a]$ とする空間です。正半定値性だけでは内積を得られないので、商に移した後に非退化性を確認します。

[正線形汎関数のCauchy–Schwarz不等式](../../../解析系/OA/OA5/index.md#thm-oa5-positive-cauchy-schwarz)は

$$
|\omega(a^*b)|^2\le\omega(a^*a)\omega(b^*b)
$$

です。特に $n\in N_\omega$ は全ての $b$ と直交します。この事実から $n,m\in N_\omega$ と複素数 $\alpha,\beta$ に対し、$k=\alpha n+\beta m$ も全ての $b$ と直交します。特に $b=k$ とすれば $\omega(k^*k)=0$ です。従って $N_\omega$ は線形部分空間です。また代表元を変えても内積が変化しません。例えば $a'=a+n,b'=b+m$ で $n,m\in N_\omega$ なら

$$
\omega((a+n)^*(b+m))
=\omega(a^*b)+\omega(n^*b)
+\omega(a^*m)+\omega(n^*m)
=\omega(a^*b).
$$

また $\langle[a],[a]\rangle=0$ なら定義から $a\in N_\omega$、すなわち $[a]=0$ です。これで正半定値性とは別に、[GNS商空間の内積](../../../解析系/OA/OA5/index.md#prop-oa5-quotient-inner-product)の非退化性を確認できました。

$\mathcal A/N_\omega$ のノルムでCauchy列の極限を加え、完備な内積空間 $\mathcal H_\omega$ を得ます。これが [GNS構成](../../../解析系/OA/OA5/index.md#thm-oa5-gns) のHilbert空間です。代数の左乗法を $\pi_\omega(x)[a]=[xa]$ とします。[C*-ノルムによる平方差の平方表示](../../../解析系/OA/OA5/index.md#lem-oa5-cstar-square-bound)から $\|x\|^21-x^*x=y^*y$ となる $y$ を取れます。両側に $a^*,a$ を掛け、正値性を使えば

$$
\|x\|^2\omega(a^*a)-\omega(a^*x^*xa)
=\omega((ya)^*(ya))\ge0.
$$

従って左乗法は零空間を保ち（[GNS零空間は左イデアル](../../../解析系/OA/OA5/index.md#prop-oa5-null-left-ideal)）、商のノルムで有界です。完備化へ一意に延長でき、随伴の関係も

$$
\langle[xa],[b]\rangle=\omega(a^*x^*b)
=\langle[a],[x^*b]\rangle
$$

によって確認できます。挿入を行わない状態 $\Omega_\omega=[1]$ は単位ベクトルであり、$[a]=\pi_\omega(a)\Omega_\omega$ の全てが稠密な部分空間をなします。このように代数を作用させて得るベクトルが稠密であることを巡回性といいます。

第1節の行列例では写像 $[a]\mapsto ae_1$ が内積を保つのは

$$
\omega(a^*b)=\langle e_1,a^*be_1\rangle
=\langle ae_1,be_1\rangle
$$

だからです。$a$ の第一列を任意に選べるので全射です。従って $\mathcal H_\omega\simeq\mathbb C^2$、$\pi_\omega$ は通常の行列作用です。$E_{12}$ は零ノルムの準備なのに、$\pi_\omega(E_{12})e_2=e_1\ne0$ です。零空間は左イデアルですが一般に右イデアルではなく、$E_{12}E_{21}=E_{11}$ は零ノルムではありません。準備を零と同一視することと、演算子を零とすることは別です。

## 3. 固定面積の状態を全代数へ埋め込む

固定面積の入射観測量を含む単位的C*-部分代数を $\mathcal B\subset\mathcal A$ とします。固定面積表現で得られた状態を $\omega_B$ と書きます。添字 $B$ は部分代数 $\mathcal B$ への制限を表します。全代数の状態 $\omega$ を選んで $\omega|_{\mathcal B}=\omega_B$ としたとき、固定面積から作った準備の内積は変わりません。

<a id="prop-aqg30-restriction-embedding"></a>

<!-- formal-statement-start -->
> **命題（状態の制限による準備空間の等長埋め込み）**
> 単位元を共有するC*-部分代数 $\mathcal B\subset\mathcal A$ と $\mathcal A$ 上の状態 $\omega$ を取り、$\omega_B=\omega|_{\mathcal B}$ とする。両者のGNS空間の間に

$$
J:\mathcal H_{\omega_B}\longrightarrow\mathcal H_\omega,
\qquad J[b]_{\omega_B}=[b]_\omega
$$

> で定まる等長線形埋め込みが存在する。像は $\{\pi_\omega(b)\Omega_\omega:b\in\mathcal B\}$ の閉線形包である。
<!-- formal-statement-end -->

### 証明の見取り図

制限状態は同じ積の期待値を返します。従って零空間も内積も一致し、商と完備化で等長写像を得られます。

<!-- proof-start -->
### 証明

$b,c\in\mathcal B$ なら $b^*c\in\mathcal B$ なので $\omega_B(b^*c)=\omega(b^*c)$ です。特に $N_{\omega_B}=\mathcal B\cap N_\omega$ となり、$[b]_{\omega_B}=[c]_{\omega_B}$ と $[b]_\omega=[c]_\omega$ は同値です。よって写像は代表元の選び方によらず定まり、線形かつ内積を保ちます。特に $J[b]_{\omega_B}=0$ なら $\omega_B(b^*b)=0$ から $[b]_{\omega_B}=0$ なので単射です。Cauchy列を同じ距離で移すことによって完備化へ延長します。像は完備なので閉であり、商の像がその中で稠密です。これが主張した閉線形包です。
<!-- proof-end -->

論文では固定面積のGaussian状態の純粋性を利用して全代数の純粋状態を一つ選びます。純粋状態とは二つの異なる状態 $\omega_1,\omega_2$ を $0<t<1$ の重みで混ぜた $t\omega_1+(1-t)\omega_2$ という形では表せない状態です。一般の単位的C*-部分代数からの純粋状態の延長には [原論文の参照文献57](https://arxiv.org/html/2611.34924v1#S4.SS2) の状態延長定理を使うという入力があります。本講で証明したのは、延長を選んだときの内積の一致です。固定面積の代数が全固定面積空間に稠密な準備を作れることと、その状態の純粋性の具体的確認はAQG32で階数1作用素を用いて扱います。

延長は一意とは限りません。例えば $\mathcal A=M_2(\mathbb C)$、$\mathcal B=\mathbb C1$ とすると、$e_1$ と $e_2$ のベクトル状態はともに $\omega_B(\lambda1)=\lambda$ ですが、$E_{11}$ の期待値は1と0で異なります。なお同じ行列代数では両者のGNS表現は同値です。状態が異なること自体は非同値性の証拠ではありません。一方 [AQFT10の非二乗可和変位状態のGNS非同値性](../../../解析系/AQFT/AQFT10/index.md#thm-aqft10-inequivalent-gns)は無限モードで実際に非同値な例を与えます。原論文§5.1脚注20も時計制限後の異なる状態選択の同値性を将来の問題として残しています。

## 4. 基準作用・境界表示を変えても重なりを保つ条件

変形前の作用 $I$ から $I+V$ へ基準を変えると、源変形のラベルも変わります。[原論文の付録C.1、式(C.4)–(C.6)](https://arxiv.org/html/2611.34924v1#A3.SS1)では両代数の同型を使って状態を移します。ここでいう同型は[単位的 *-準同型](../../../解析系/OA/OA3/index.md#def-oa3-unital-star-hom)で全単射のものです。複素線形で、積・随伴・単位元を保ちます。同型が存在するだけでは二つの任意の状態の内積が等しいとはいえません。状態も同型に沿って移す必要があります。

<a id="prop-aqg30-pullback-unitary"></a>

<!-- formal-statement-start -->
> **命題（状態を引き戻したGNS空間のユニタリ同値）**
> 単位的C*-代数 $\mathcal A',\mathcal A$ の間の単位的 *-同型を $\beta:\mathcal A'\to\mathcal A$、$\mathcal A$ の状態を $\omega$ とする。$\omega'=\omega\circ\beta$ は状態であり、

$$
T[a]_{\omega'}=[\beta(a)]_\omega
$$

> は両GNS空間のユニタリ写像へ延長される。また全ての $x\in\mathcal A'$ に対して

$$
T\pi_{\omega'}(x)=\pi_\omega(\beta(x))T.
$$
<!-- formal-statement-end -->

### 証明の見取り図

同型が積と随伴を保存するので、内積に現れる二つの積が一致します。全射性でユニタリ性、積の保存で作用の対応を確認します。

<!-- proof-start -->
### 証明

$\omega'(1)=\omega(1)=1$ です。また $\omega'(a^*a)=\omega(\beta(a)^*\beta(a))\ge0$ で、線形性も保ちます。従って状態です。重なりは

$$
\omega'(a^*b)=\omega(\beta(a)^*\beta(b)).
$$

差のノルム二乗も一致するので商の写像はwell-definedで等長です。$\beta$ が全射なので稠密な商空間の像を全て含み、完備化後の閉じた像は全空間です。さらに商の上で

$$
T\pi_{\omega'}(x)[a]=[\beta(xa)]_\omega
=\pi_\omega(\beta(x))T[a].
$$

両辺は有界作用素なので稠密な商の上での等式が全空間へ延びます。
<!-- proof-end -->

例えば境界の表示をユニタリ行列 $V$ で変えるなら、$\beta(a)=V^*aV$ とできます。任意の複素数 $\lambda,\mu$ に対し、

$$
\beta(\lambda a+\mu b)
=V^*(\lambda a+\mu b)V
=\lambda\beta(a)+\mu\beta(b)
$$

なので複素線形です。積と随伴の保存は

$$
\beta(a)\beta(b)=V^*a(VV^*)bV=\beta(ab),
\qquad
\beta(a)^*=V^*a^*V=\beta(a^*)
$$

から従います。$\beta(1)=V^*V=1$ であり、逆写像は $b\mapsto VbV^*$ なので全単射です。元の状態が $e_1$ のベクトル状態なら $\omega'(a)=\langle Ve_1,aVe_1\rangle$ です。状態ベクトルも同時に移るので重なりが保たれます。

基準作用を変えた代数で $\beta(S_{I+V}(F))=R_V(F)$ とする関係は [AQG27の源変形](../AQG27/index.md#def-aqg27-source-unitary) の相対的な発展を使う対応です。ここではこの同型の存在を入力とします。境界表示の変更が各切断面 $t$ のユニタリ $V(t)$（境界作用由来の位相も含む）で実装される場合、伝播 $U(t_b,t_a)$ は

$$
U'(t_b,t_a)=V(t_b)U(t_b,t_a)V(t_a)^{-1}
$$

となります。三つの切断面 $t_0,t_1,t_2$ について $U_{ji}=U(t_j,t_i)$、$U'_{ji}=U'(t_j,t_i)$ と略記します。この添字は出力面、入力面の順です。積を取ると

$$
U'_{21}U'_{10}
=V(t_2)U_{21}V(t_1)^{-1}V(t_1)U_{10}V(t_0)^{-1}
$$

となり中間面の因子が消えます。外側の表示変更だけが残ります。同じ $V(t_1)$ を両側に使う条件が必要です。また二段の表示変更では $V_{ki}$ の実装を $V_{kj}V_{ji}$ としたとき、逆向きの順序は $V_{ji}^{-1}V_{kj}^{-1}$ です。これは付録C.1の(C.1)–(C.3)の合成則の内容です。実装ユニタリの存在そのものをこの相殺計算で証明したわけではありません。

時間発展に対応する元 $U\in\mathcal A$ がユニタリなら、$\omega(a^*U^*Ub)=\omega(a^*b)$ です。逆写像は $U^*$ の左乗法なので全GNS空間でユニタリとなります。正値な内積を選ぶことで、準備と時間発展を一つの空間で比較できるようになりました。

## 5. 時計の制限と正の重み

後続講では許容時計読みを選ぶために直交射影 $P$ を用います。[直交射影](../../../解析系/OA/OA3/index.md#def-oa3-projection)は $P^*=P=P^2$ を満たす有界作用素で、$P\xi$ が許容成分です。固定面積 $\mathscr A$ による重み $w=e^{-\mathscr A/(4G_N\hbar)}>0$ が一定なら

$$
(\xi,\eta)_{P,w}=w\langle P\xi,P\eta\rangle
$$

は正半定値です。二乗ノルムは $w\|P\xi\|^2$ なので零空間は厳密に $\ker P$ です。商の各類を $\sqrt w P\xi$ に写すと、代表元を変えても像は同じで内積を保ちます。

$P$ の像は $\ker(1-P)$ に一致します。実際 $P(P\xi)=P\xi$ であり、逆に $P\eta=\eta$ なら $\eta$ は像に属します。$1-P$ は有界なのでその核は閉です。

また像の元 $\eta$ は $\sqrt w P(\eta/\sqrt w)$ と書けるので、商から像への写像は全射です。従って商は既に完備で、その完備化は $P\mathcal H$ に等長同型です。$w=0$ を許すと全ての元が零になるので、重みの狭義の正値性が必要です。

付録C.1末尾では正のトレース重み $\rho$ を用います。[密度作用素](../../../解析系/VN/VN5/index.md#def-vn5-density-operator)は正のトレース級作用素で跡が1のものです。以下では規格化を要求しない正の重みも含めます。[トレース級](../../../解析系/VN/VN4/index.md#def-vn4-trace-class)の条件は正のコンパクト作用素では固有値の和の有限性です。

可分Hilbert空間で $\rho$ の固有値 $\lambda_j>0$ に対応する完全正規直交系 $(e_j)$ がある場合を考えます。これは核が零という意味の狭義の正値性であり、無限次元では一様に正の下限があるとは限りません。

例えば $\ell^2(\mathbb N)$ の標準基底で $\rho e_j=2^{-j}e_j$ とすれば、跡は1、核は零ですが固有値は0へ近づきます。

<a id="prop-aqg30-faithful-weight"></a>

<!-- formal-statement-start -->
> **命題（正のトレース重みでの零作用素判定）**
> 可分Hilbert空間 $H$ に正規直交基底 $(e_j)$ があり、正の作用素 $\rho$ が $\rho e_j=\lambda_j e_j$、$\lambda_j>0$、$\sum_j\lambda_j<\infty$ を満たすとする。有界作用素 $Q$ に対して

$$
\operatorname{Tr}(\rho Q^*Q)
=\sum_j\lambda_j\|Qe_j\|^2.
$$

> この値が零であることと $Q=0$ は同値である。
<!-- formal-statement-end -->

### 証明の見取り図

跡を固有ベクトルに沿って展開すると非負項の和になります。全ての重みが正なので、和が零なら各基底ベクトルを零へ送ります。

<!-- proof-start -->
### 証明

有界な $Q$ について、[トレース級作用素の両側イデアル性](../../../解析系/VN/VN4/index.md#thm-vn4-trace-class-banach-ideal)から $\rho Q^*Q$ はトレース級です。[トレースの基底表示](../../../解析系/VN/VN4/index.md#def-vn4-trace)を使い、$\rho=\rho^*$ と $\rho e_j=\lambda_j e_j$ により対角成分を計算すると

$$
\langle e_j,\rho Q^*Qe_j\rangle
=\langle\rho e_j,Q^*Qe_j\rangle
=\lambda_j\langle Qe_j,Qe_j\rangle.
$$

各項は非負で、その和は $\|Q\|^2\sum_j\lambda_j$ 以下です。よって式は有限です。和が零なら各項も零、$\lambda_j>0$ から全ての $Qe_j=0$ です。有限線形包で零となり、有界性でその閉包 $H$ 上でも零です。逆向きは代入すれば従います。
<!-- proof-end -->

例えば $\rho=\operatorname{diag}(1,0)$、$Q=E_{12}$ なら $\rho Q^*Q=0$ ですが $Q\ne0$ です。零固有値があると第二基底の作用を検出できません。論文で制限後の密度作用素が存在してこの条件を満たすかどうかは別の課題で、ここでは仮定を明示して判定則だけを証明しました。

また外部状態の制限と途中の状態の制限は異なります。$P$ を直交射影、$X,Y$ を有界作用素とすれば $1=P+(1-P)$ を挿入して

$$
PXYP=PXPYP+PX(1-P)YP.
$$

例えば $P=E_{11}$、$X=E_{12}$、$Y=E_{21}$ なら $PXP=PYP=0$ なのに $PXYP=P$ です。従って外部での射影だけから途中も許容状態に制限してよいとはいえません。次講以降ではこの差を保ったまま演算子の積を扱います。

## 6. 演習

<a id="ex-aqg30-a01"></a>
### 演習 AQG30-A1：Gram行列
- Level: A
- 問題: $\omega(a)=\langle e_1,ae_1\rangle$、$a_1=1,a_2=E_{11},a_3=E_{21}$ とする。Gram行列と零ノルムの係数方向を求めよ。

<!-- solution-start -->
**詳細解答。** 各準備の第一列は順に $e_1,e_1,e_2$ です。従って $G=\begin{pmatrix}1&1&0\\1&1&0\\0&0&1\end{pmatrix}$。二次形式は $|c_1+c_2|^2+|c_3|^2$ なので零となるのは $(c_1,c_2,c_3)=(t,-t,0)$ です。
<!-- solution-end -->

<a id="ex-aqg30-a02"></a>
### 演習 AQG30-A2：零ノルムの元
- Level: A
- 問題: 同じ行列状態で $a=\begin{pmatrix}0&2\\0&3\end{pmatrix}$ のノルム二乗を求め、$aE_{21}$ が零ノルムか調べよ。

<!-- solution-start -->
**詳細解答。** $ae_1=0$ なので $\omega(a^*a)=0$。一方 $E_{21}e_1=e_2$ なので $aE_{21}e_1=(2,3)^{\mathsf T}$ となり、ノルム二乗は $4+9=13$。零空間は右乗法で保たれるとは限りません。
<!-- solution-end -->

<a id="ex-aqg30-a03"></a>
### 演習 AQG30-A3：射影による商
- Level: A
- 問題: $H=\mathbb C^3$、$P=\operatorname{diag}(1,0,1)$、$w=2$、$\xi=(1,3,i)$ とする。重み付きノルム二乗と零空間を求めよ。

<!-- solution-start -->
**詳細解答。** $P$ は実対角行列で各対角成分が0または1なので $P^*=P$、$P^2=P$ です。従って第5節の直交射影による商を適用できます。$P\xi=(1,0,i)$ より $2\|P\xi\|^2=2(1+1)=4$。重みが正なので零空間は $\ker P=\{(0,t,0):t\in\mathbb C\}$ です。
<!-- solution-end -->

<a id="ex-aqg30-a04"></a>
### 演習 AQG30-A4：時間発展の保存
- Level: A
- 問題: $\omega(a)=\langle e_1,ae_1\rangle$、$U=\begin{pmatrix}0&1\\1&0\end{pmatrix}$、$b=E_{11}$ とする。準備 $b,Ub$ のノルム二乗を求めよ。

<!-- solution-start -->
**詳細解答。** $be_1=e_1$、$Ube_1=e_2$ なので両者とも1。実際 $U^*U=1$ であり、$\omega(b^*U^*Ub)=\omega(b^*b)=1$ です。
<!-- solution-end -->

<a id="ex-aqg30-b01"></a>
### 演習 AQG30-B1：制限状態の等長埋め込み
- Level: B
- 問題: $\mathcal A=M_2(\mathbb C)$、$\mathcal B$ は対角行列全体とし、$v=(e_1+e_2)/\sqrt2$ のベクトル状態を取る。$\mathcal H_{\omega_B}$ の次元と $J[E_{11}],J[E_{22}]$ の内積を求めよ。

<!-- solution-start -->
**詳細解答。** 対角行列 $b=\operatorname{diag}(s,t)$ に対して $\omega_B(b^*b)=(|s|^2+|t|^2)/2$ なので零空間は零、完備化の次元は2です。[状態制限による等長埋め込み](#prop-aqg30-restriction-embedding)を適用すると両像は $E_{11}v=e_1/\sqrt2,E_{22}v=e_2/\sqrt2$ に対応するため内積は零、両者のノルム二乗は $1/2$ です。
<!-- solution-end -->

<a id="ex-aqg30-b02"></a>
### 演習 AQG30-B2：引き戻した状態
- Level: B
- 問題: $\beta(a)=V^*aV$、$V=\begin{pmatrix}0&1\\1&0\end{pmatrix}$、$\omega(a)=a_{11}$ とする。$\omega'(a)$ を求め、$a=E_{21},b=E_{11}$ の内積を双方で計算せよ。

<!-- solution-start -->
**詳細解答。** $Ve_1=e_2$ なので $\omega'(a)=a_{22}$ です。$a^*b=E_{12}E_{11}=0$、従って内積は零です。$\beta(a)=E_{12}$、$\beta(b)=E_{22}$ で $\beta(a)^*\beta(b)=E_{21}E_{22}=0$ となります。[状態引き戻しのユニタリ同値](#prop-aqg30-pullback-unitary)をこの具体例で確認しました。さらに $E_{21}$ は $\omega'$ で零ノルム、像 $E_{12}$ は $\omega$ で零ノルムです。
<!-- solution-end -->

<a id="ex-aqg30-b03"></a>
### 演習 AQG30-B3：境界の位相の相殺
- Level: B
- 問題: 三つの切断面に $V(t_j)=e^{i\theta_j}1$ を取り、$\theta_0=1,\theta_1=3,\theta_2=5$ とする。二段の伝播の変換で全体の位相を求めよ。

<!-- solution-start -->
**詳細解答。** 第一段は $e^{i(3-1)}U_{10}$、第二段は $e^{i(5-3)}U_{21}$。合成は $e^{2i}e^{2i}U_{21}U_{10}=e^{4i}U_{21}U_{10}$ となり、中間面の位相3は消えます。もし第二段だけ中間面に別の位相4を使うなら合計は $(3-1)+(5-4)=3$ であり、外側の差4と一致しません。
<!-- solution-end -->

<a id="ex-aqg30-b04"></a>
### 演習 AQG30-B4：正の重みの判定
- Level: B
- 問題: $H=\mathbb C^2$、$\rho=\operatorname{diag}(1/3,2/3)$、$Q=E_{12}+2E_{21}$ とする。$\operatorname{Tr}(\rho Q^*Q)$ を求めよ。

<!-- solution-start -->
**詳細解答。** $\rho$ は標準正規直交基底で固有値 $1/3,2/3$ を持ち、どちらも正で和は1です。$Q$ は有限次元の行列なので有界です。$Qe_1=2e_2$、$Qe_2=e_1$ なので [正の重みでの判定](#prop-aqg30-faithful-weight)より $(1/3)4+(2/3)1=2$。零ではありません。各重みが正なので、和を零とするには双方の列が零でなければなりません。
<!-- solution-end -->

<a id="ex-aqg30-c01"></a>
### 演習 AQG30-C1：外部射影と中間状態
- Level: C
- 問題: $H=\mathbb C^3$、$P=\operatorname{diag}(1,1,0)$、$X=E_{13}+E_{22}$、$Y=E_{31}+E_{22}$ とする。$PXYP$、$PXPYP$、差を求め、$PH$ 上で $\rho=\operatorname{diag}(1/4,3/4)$ を使って差の二乗ノルムの跡を計算せよ。

<!-- solution-start -->
**詳細解答。** 行列単位の積は $E_{ij}E_{kl}=\delta_{jk}E_{il}$ です。これは標準基底の各元に作用させ、$E_{ij}E_{kl}e_m=\delta_{lm}\delta_{jk}e_i$ と計算すれば確認できます。従って

$$
XY=E_{13}E_{31}+E_{13}E_{22}+E_{22}E_{31}+E_{22}E_{22}
=E_{11}+E_{22}.
$$

$P=E_{11}+E_{22}$ で $P^2=P=P^*$ ですから $PXYP=P$ です。外部で両側を制限すると

$$
PXP=PYP=E_{22},\qquad PXPYP=E_{22}
$$

です。差は $D=E_{11}$ で、$1-P=E_{33}$ として $PX(1-P)YP=E_{11}$ も直接確認できます。

制限空間の二つの基底について $De_1=e_1,De_2=0$。従って [正の重みでの零作用素判定](#prop-aqg30-faithful-weight)より

$$
\operatorname{Tr}(\rho D^*D)=1/4
$$

です。途中の射影を挿入すると外部状態間の積が変わることが分かりました。
<!-- solution-end -->
