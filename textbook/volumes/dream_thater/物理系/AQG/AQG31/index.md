# AQG31 Weyl順序・接触項と境界演算子

[AQG30の状態制限による準備空間の等長埋め込み](../AQG30/index.md#prop-aqg30-restriction-embedding)により、固定面積の空間を全観測量の表現に含められます。次の問題は、古典的な境界の関数をその空間上の演算子へ変えることです。積の順序を選ぶだけでは、時間微分の接触項や非有界演算子の正値性は保証されません。ここでは [Chandrasekaran, §4.3・付録C.2](https://arxiv.org/html/2611.34924v1#A3.SS2) を有限個の正準対から読み解きます。時空の計量符号は $(-+++)$、$\hbar>0$ とします。

## 1. 古典的な積を量子化する

一正準対で $Q\psi(x)=x\psi(x)$、$P\psi(x)=-i\hbar\psi'(x)$ と置きます。ここで $\psi'=d\psi/dx$ です。全ての導関数が急減少する滑らかな関数からなる[Schwartz空間](../../MQFC/MQFC1/index.md#def-mqfc1-schwartz) $\mathcal S(\mathbb R)$ を共通定義域にします。[AQG28の共通定義域での交換子](../AQG28/index.md#prop-aqg28-finite-ccr) はコンパクト台の滑らかな関数上で証明しましたが、Schwartz空間でも乗算・微分で空間が保たれ、積の微分から

$$
(QP-PQ)\psi=-i\hbar x\psi'+i\hbar(x\psi)'=i\hbar\psi
$$

です。部分積分の境界項も急減少性により零なので、両作用素はこの空間上で対称です。以下、恒等作用素を $I$ と書きます。最大定義域での位置・運動量作用素の自己共役性は [QM5の位置作用素](../../../解析系/QM/QM5/index.md#thm-qm5-position-self-adjoint) と [運動量のFourier表示](../../../解析系/QM/QM5/index.md#thm-qm5-momentum-fourier) で確認しました。

[AQG28の二次混合積の対称化](../AQG28/index.md#prop-aqg28-ordering)と同じ計算をこの共通定義域で行うと、古典的な位置・運動量の変数 $q,p$ の積 $qp$ の対称な量子化は $(QP+PQ)/2$ です。三次以上でも全ての順序を同じ重みで平均すると、古典的には同じ単項式に一つの演算子を対応させられます。これを多項式に線形に延長します。以下の命題ではこの対応を $\mathcal Q$ と書きます。

<a id="def-aqg31-polynomial-weyl"></a>

<!-- formal-statement-start -->
> **定義（多項式のWeyl順序）**
> $q,p$ を一正準対の古典変数とする。Schwartz空間 $\mathcal S(\mathbb R)$ 上の作用素を

$$
Q\psi=x\psi,\qquad P\psi=-i\hbar\,\frac{d\psi}{dx}
$$

> とする。非負整数 $m,n$ について、$m$ 個の $Q$ と $n$ 個の $P$ の異なる並べ方からなる集合を $\mathcal W_{m,n}$ とする。各並べ方を作用素積として

$$
\mathcal Q(q^mp^n)=\frac{1}{\binom{m+n}{m}}\sum_{W\in\mathcal W_{m,n}}W
$$

> と定める。分母は並べ方の数である。定数1は恒等作用素に写し、多項式全体には線形に延長する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg31-polynomial-weyl -->
**定義の確認**。 $q^2p$ なら並べ方は $QQP,QPQ,PQQ$ の3通りです。上で共通定義域へ拡張した [交換関係](../AQG28/index.md#prop-aqg28-finite-ccr) を使うと $QPQ=Q^2P-i\hbar Q$、$PQ^2=Q^2P-2i\hbar Q$ となるので

$$
\mathcal Q(q^2p)=Q^2P-i\hbar Q.
$$

各積はSchwartz空間を保ち、平均の係数は合計1です。例えば定数項を含む $2+3q^2p$ なら線形延長は $2I+3(Q^2P-i\hbar Q)$ となり、定数1の規則も確認できます。実係数単項式の場合、内積の中で随伴を取ると積の順序が逆転しますが、逆転は並べ方の置換なので平均が不変です。これは共通定義域上での対称性であり、最大定義域での自己共役性とは区別します。
<!-- definition-example-end -->

古典的には $fg=gf$ でも演算子積は一般に交換しません。そこで $\mathcal Q(f)\mathcal Q(g)$ に対応する古典側の積を求めます。$\partial_q,\partial_p$ は他方の古典変数を固定した偏微分、上付きの非負整数は微分回数（0回なら恒等操作）を表します。

<a id="prop-aqg31-polynomial-star"></a>

<!-- formal-statement-start -->
> **命題（有限多項式のWeyl積）**
> 一正準対の多項式 $f,g$ に対して

$$
f\star g=
\sum_{r\ge0}\frac{(i\hbar/2)^r}{r!}
\sum_{k=0}^{r}(-1)^k\binom{r}{k}
(\partial_q^{r-k}\partial_p^k f)
(\partial_p^{r-k}\partial_q^k g)
$$

> と置く。この和は有限であり、Schwartz空間上で

$$
\mathcal Q(f)\mathcal Q(g)=\mathcal Q(f\star g)
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

指数関数の形式的な展開の係数を比較します。交換子が定数倍の恒等作用素であるため、指数の積に現れる補正は一つの位相にまとまります。

<!-- proof-start -->
### 証明

形式変数 $a,b$ に対して $D(a,b)=e^{i(aQ+bP)}$ とします。ここでは指数を[形式冪級数](../../../計算系/COMB/COMB9/index.md#def-comb9-formal-series)として扱うため（非可換作用素係数でも各次数の積は有限和です）、無限級数の作用素ノルム収束を主張しません。$a^m b^n$ の係数は

$$
\frac{i^{m+n}}{m!n!}\mathcal Q(q^mp^n).
$$

この形式級数に [Weylの正準交換関係](../../../解析系/AQFT/AQFT6/index.md#def-aqft6-weyl-ccr) と同じ積の公式が成り立つことを、共通定義域上の代数計算で確認します。$X=i(aQ+bP)$、$Y=i(cQ+dP)$ と置くと

$$
[X,Y]=-i\hbar(ad-bc)I.
$$

補助形式変数 $\tau$ で微分すると、$e^{\tau X}Ye^{-\tau X}$ の導関数は $e^{\tau X}[X,Y]e^{-\tau X}=[X,Y]$ です。定数項は $Y$ なので、この共役は $Y+\tau[X,Y]$ です。したがって $F(\tau)=e^{\tau X}e^{\tau Y}$ は

$$
\frac{dF}{d\tau}=(X+Y+\tau[X,Y])F,\qquad F(0)=I
$$

を満たします。交換子はスカラーなので $G(\tau)=e^{\tau(X+Y)+\tau^2[X,Y]/2}$ も同じ式を満たします。各次数の係数は微分方程式と定数項から順次一意に決まるため $F=G$ です。$a,b,c,d$ の各全次数で係数を比較して $\tau=1$ とすれば

$$
D(a,b)D(c,d)
=e^{-i\hbar(ad-bc)/2}D(a+c,b+d).
$$

この操作は有限次数ごとの等式であり、非有界作用素の指数の収束を必要としません。

古典側で $f=e^{i(aq+bp)}$、$g=e^{i(cq+dp)}$ を形式的に代入します。微分によって $\partial_q f=iaf$、$\partial_p f=ibf$、$\partial_q g=icg$、$\partial_p g=idg$ となるため、第 $r$ 項の内側の和は $(-ad+bc)^r fg$ です。したがって

$$
f\star g=e^{-i\hbar(ad-bc)/2}
e^{i((a+c)q+(b+d)p)}.
$$

量子化した式はWeyl関係の右辺と一致します。両辺の $a^m b^n c^u d^v$ の係数を比較し、共通の非零係数 $i^{m+n+u+v}/(m!n!u!v!)$ を除けば単項式の主張が従います。線形性で多項式全体に拡張できます。
<!-- proof-end -->

例えば $q\star p=qp+i\hbar/2$、$p\star q=pq-i\hbar/2$ です。二次式では

$$
q^2\star p^2=q^2p^2+2i\hbar qp-\hbar^2/2.
$$

最後の項は $\partial_q^2 q^2=\partial_p^2 p^2=2$ と $i^2=-1$ から生じます。古典的な点ごとの積をそのまま使うと、この定数補正まで失われます。多正準対では各対の微分演算を足すことで同じ係数比較が成立します。原論文(C.9)の $J$ は正準括弧行列で、この一対の場合は $J^{qp}=1,J^{pq}=-1$ です。(C.10)の指数はこの積による形式級数であり、実際の非有界作用素の指数は別途定義しなければなりません。

## 2. 源の二階微分と接触項

[AQG27の源微分による挿入](../AQG27/index.md#prop-aqg27-source-derivative)では源を一回微分しました。ここではHamiltonian自身が源に非線形に依存する場合を考えます。有限時間区間 $[a,b]$ で、基準発展を取り除いた表示（相互作用表示）における源付きHamiltonianの差を

$$
K_j(t)=-jA(t)-\frac{j^2}{2}B(t)+o(j^2)
$$

と書きます。$j$ は実数、$A(t),B(t)$ はそれぞれHamiltonianの負の一階・二階源微分を基準発展で共役したものです。$j$ で微分するときは $t$ を固定します。基準発展での共役は $U_0(t,a)^*XU_0(t,a)$ の形で行います。符号は $i\hbar\partial_t U=HU$ とします。$S_j(t)$ は時刻 $t$ までの相互作用表示の発展、$S_j$ は終点 $S_j(b)$ の略記です。プライムは時刻微分ではなく源についての微分を表します。

$$
S'_0=\left.\frac{dS_j(b)}{dj}\right|_{j=0},
\qquad
S''_0=\left.\frac{d^2S_j(b)}{dj^2}\right|_{j=0}
$$

<a id="prop-aqg31-second-source"></a>

<!-- formal-statement-start -->
> **命題（源の二階微分の接触項）**
> 有限時間区間 $[a,b]$ で有界自己共役作用素値の関数 $K_j(t)$ が $j=0$ の近傍で $j$ について作用素ノルムで二階微分可能とし、$K_j(t)$ とその一階・二階源微分は $(j,t)$ についてノルム連続、$K_0(t)=0$ とする。$A(t)=-\partial_j K_j(t)|_{j=0}$、$B(t)=-\partial_j^2 K_j(t)|_{j=0}$ とする。$S_j$ を $i\hbar\partial_t S_j(t)=K_j(t)S_j(t)$、$S_j(a)=I$ で定まる発展の終点での値とすると

$$
S'_0=\frac{i}{\hbar}\int_a^b A(t)\,dt,
$$

$$
S''_0=\frac{i}{\hbar}\int_a^b B(t)\,dt
-\frac{2}{\hbar^2}\int_a^b dt
\int_a^t ds\,A(t)A(s).
$$
<!-- formal-statement-end -->

### 証明の見取り図

時間発展の積分方程式を二回展開します。一つの挿入から二階微分が出る場合と、二つの一次挿入が出る場合を区別します。

<!-- proof-start -->
### 証明

発展の積分方程式

$$
S_j(t)=I-\frac{i}{\hbar}\int_a^t K_j(s)S_j(s)\,ds
$$

の右辺を反復代入します。$M_j=\sup_t\|K_j(t)\|$ とすると、第 $n$ 項のノルムは次の量以下です。

$$
\frac{(M_j(b-a)/\hbar)^n}{n!}
$$

$M_j=O(|j|)$ なので三次以上の和は $O(|j|^3)$ です。

さらに源の原点近傍の閉区間と時間区間の積上で、生成子とその一階・二階源微分は共通の定数 $C\ge1$ でノルム有界です。第 $n$ 項の一階・二階微分のノルムは積の微分により、それぞれ次の量以下です。

$$
\frac{nC^n((b-a)/\hbar)^n}{n!},
\qquad
\frac{n^2C^n((b-a)/\hbar)^n}{n!}
$$

これらの級数は収束するので項別微分が二階まで可能です。従って終点の発展も二階微分可能であり、Taylor係数から導関数を読み取れます。従って

$$
S_j(b)=1-\frac{i}{\hbar}\int_a^b K_j(t)\,dt
-\frac{1}{\hbar^2}\int_a^b dt\int_a^t ds\,K_j(t)K_j(s)
+O(|j|^3).
$$

一次積分への展開の代入は

$$
-\frac{i}{\hbar}\int K_j
=\frac{ij}{\hbar}\int A
+\frac{ij^2}{2\hbar}\int B+o(j^2)
$$

となります。二次積分には $K_j(t)K_j(s)=j^2 A(t)A(s)+o(j^2)$ を代入します。$j$ の係数と $j^2$ の係数の2倍を取り、主張を得ます。時間の順序は $t>s$ であり、$A(t),A(s)$ の積を交換していません。
<!-- proof-end -->

例えば $\hbar=1$、長さ1の区間で $A(t)=0,B(t)=2I$ なら

$$
K_j=-j^2 I,\qquad S_j=e^{ij^2}I.
$$

一次微分は零なのに二階微分は $2iI$ です。二つの一次挿入だけではこの値を再現できません。これが原論文(4.28)の接触項を残す理由です。

境界の制約解を $\iota_{j,t}(\phi)$ とすると、[動く参照写像での計量変分](../AQG23/index.md#prop-aqg23-dressed-variation) と同様に固定するのは正準座標 $\phi$ であり、制約解の源依存性も微分に含めます。

例えば $h_j=h_0+jv$、$H_j=h_j^2$ なら

$$
H''_0=2v^2.
$$

$h_j$ を固定した偏微分ではこの項が失われます。

## 3. 正値な境界の量と定義域

[AQG10の面積・形状分解](../AQG10/index.md#def-aqg10-area-shape) では切断面の計量から面積を取り除いて行列式1の正定値行列を得ました。[せん断と時計の積分表示](../AQG10/index.md#thm-aqg10-clock-integral) によれば、せん断は時計読みを増加させます。量子化でもその符号を保ちたいので、まず古典側で平方の和を作ります。

二つの実数 $z^1,z^2$ で形状を表すため、$a=e^{z^1}>0,b=z^2$ として

$$
\bar q=L^{\mathsf T}DL,\qquad
L=\begin{pmatrix}1&b\\0&1\end{pmatrix},\quad
D=\begin{pmatrix}a&0\\0&a^{-1}\end{pmatrix}
$$

と置きます。$\det L=1$、$D$ は正定値で $\det D=1$ なので $\bar q$ も正定値で行列式1です。逆に任意の対称正定値行列 $\bar q$ で行列式が1なら $a=\bar q_{11}>0$、$b=\bar q_{12}/a$ と取ると $\bar q_{22}=a^{-1}+ab^2$ となり、この形を尽くします。

ここで二方向の変分 $\delta,\delta'$ は $z^1,z^2$ をそれぞれ指定した方向へ動かす方向微分であり、プライムは微分回数ではなく第二の方向を区別する印です。例えば $\delta a=a\delta z^1$、$\delta b=\delta z^2$ です。形状の内積を $\frac12\operatorname{Tr}(\bar q^{-1}\delta\bar q\,\bar q^{-1}\delta'\bar q)$ とします。積の微分により

$$
\delta\bar q=(\delta L)^{\mathsf T}DL+L^{\mathsf T}(\delta D)L+L^{\mathsf T}D\delta L.
$$

$\delta D=\operatorname{diag}(a\delta z^1,-a^{-1}\delta z^1)$、$\delta L\,L^{-1}=\begin{pmatrix}0&\delta z^2\\0&0\end{pmatrix}$ を代入すると

$$
L^{-\mathsf T}(\delta\bar q)L^{-1}
=\begin{pmatrix}
a\delta z^1&a\delta z^2\\
a\delta z^2&-a^{-1}\delta z^1
\end{pmatrix}.
$$

従って $D^{-1}$ を左から掛けた行列は

$$
B=\begin{pmatrix}
\delta z^1&\delta z^2\\
a^2\delta z^2&-\delta z^1
\end{pmatrix}.
$$

$\bar q^{-1}\delta\bar q=L^{-1}BL$ なので、跡の巡回性から内積は $\operatorname{Tr}(BB')/2$ です。対角成分を足すと

$$
\delta z^1\delta' z^1+e^{2z^1}\delta z^2\delta' z^2
$$

となります。これが原論文(4.21)の形状変数の計量です。面積座標の変数を $v$ とし、積分内で動く同じ座標を $s$ と書きます。角方向の座標を固定して $\delta z^A=\delta'z^A=\partial_s z^A$ ($A=1,2$) とすると、上の内積は形状の変化速度の二乗になります。せん断に関係する積分は原論文の規格化では

$$
\Xi(v)=\frac14\int_\epsilon^v s
\left[(\partial_s z^1)^2+e^{2z^1}(\partial_s z^2)^2\right]ds.
$$

古典関数の非負性をそのままWeyl順序の正値性とみなしてはいけません。例えば $f=qp$ とすると、[有限多項式のWeyl積](#prop-aqg31-polynomial-star) の二次項から $f\star f=f^2+\hbar^2/4$ です。従って、$A=\mathcal Q(f)$ と置けば

$$
A=-i\hbar(x\partial_x+1/2),\qquad
\mathcal Q(f^2)=A^2-\hbar^2 I/4.
$$

単位ノルムの滑らかなコンパクト台を持つ関数 $g$ を選び、$L>0$ に対して正の半直線で $\psi_L(x)=L^{-1/2}x^{-1/2}g((\log x)/L)$、それ以外で零とします。各 $L$ で台は原点から離れているので $\psi_L$ はSchwartz関数です。$x>0$ 上で $y=\log x$ は全実数への可逆な変換で、$dy/dx=1/x>0$ です。置換積分で $dx/x=dy$ とすると

$$
\|\psi_L\|^2
=\frac1L\int_{\mathbb R}|g(y/L)|^2\,dy=1.
$$

$g'$ は $g$ の引数についての導関数であり、連鎖律により $d[g((\log x)/L)]/dx=g'((\log x)/L)/(Lx)$ です。積の微分で $x\partial_x$ の $-1/2$ の項が相殺され、

$$
A\psi_L=-i\hbar L^{-3/2}x^{-1/2}g'((\log x)/L).
$$

再び同じ変数変換を使うと $\|A\psi_L\|^2=\hbar^2\|g'\|^2/L^2$ です。$A$ のSchwartz空間上の対称性より

$$
\langle\psi_L,\mathcal Q(f^2)\psi_L\rangle
=\hbar^2(\|g'\|^2/L^2-1/4)<0
$$

が $L>2\|g'\|$ で成立します。古典的に非負の $(qp)^2$ でも、Weyl順序を取った作用素は正ではありません。

原論文(4.22)はせん断を平方の和として順序付けています。これを理解するため、有限モードで $Z$ を量子化された $z^1$ に対応する自己共役作用素、$D$ を $\partial_s z^2$ に対応する作用素とします。[自己共役作用素のBorel関数計算](../../../解析系/QM/QM6/index.md#def-qm6-borel-functional-calculus) により $e^Z$ はスペクトル上で指数関数を作用させた正の作用素で、非有界の場合もあります。$\psi\in D(D)$ かつ $D\psi\in D(e^Z)$ なら

$$
\|e^Z D\psi\|^2\ge0.
$$

積 $D^*e^{2Z}D$ と書くにはさらに $D\psi\in D(e^{2Z})$ と $e^{2Z}D\psi\in D(D^*)$ が必要です。二次形式の定義域は演算子積の定義域と一致する必要はありません。ここで考える正の二次形式は、線形作用素の像のノルム二乗、あるいはその和・積分です。対応する半双線形形式は内積を用いて得られます。閉じているとは、その形式ノルム $\sqrt{\|\psi\|^2+q[\psi]}$ で定義域が完備であることです。

固定面積 $A_0>0$ の角を有限個のセルで近似し、セルの正の密度作用素を $R_1,\dots,R_m$ とします（セルの重みは吸収済み）。原論文(4.24)–(4.27)の正規化を抽象化し、$\sum_i R_i^2=A_0 I$ と置きます。この条件を具体的に作るには、正の有界作用素 $F_i$ に対して和 $C=\sum_i F_i$ が有界な逆を持つと仮定します。非可換でも

$$
W_i=C^{-1/2}F_iC^{-1/2}\ge0,\qquad
\sum_i W_i=I
$$

です。正値性は $\langle\xi,W_i\xi\rangle=\|F_i^{1/2}C^{-1/2}\xi\|^2$ から従い、和の計算は $C^{-1/2}CC^{-1/2}=I$ です。そこで $R_i=\sqrt{A_0}\,W_i^{1/2}$ とすれば $\sum_i R_i^2=A_0 I$。例えば $F_1=\operatorname{diag}(1,3),F_2=\operatorname{diag}(3,1)$ なら $C=4I$、$W_1=\operatorname{diag}(1/4,3/4)$、$W_2=I-W_1$ となります。原論文では角面上で指数関数を積分して正規化します。その無限次元の積分と逆平方根の存在条件は、この有限模型とは区別します。

<a id="prop-aqg31-normalized-clock"></a>

<!-- formal-statement-start -->
> **命題（切断した時計形式の閉性）**
> Hilbert空間 $H$ 上の有界正作用素 $R_1,\ldots,R_m$ が $\sum_i R_i^2=A_0 I$、$A_0>0$ を満たすとする。$a=\sum_i R_i$ と置く。$a$ は単射で、正の逆平方根 $a^{-1/2}$ の定義域 $\mathcal D$ は稠密である。
> $0<\epsilon<1$ と $M\ge0$ に対し、各 $i$ の有界自己共役作用素 $X_i(v)$ が $\epsilon\le v\le1$ で強連続かつ $0\le X_i(v)\le MI$ とする。$\mathcal D$ 上で

$$
q_M[\psi]=\sum_{i=1}^m\int_\epsilon^1
\|e^{X_i(v)/2}R_i a^{-1/2}\psi\|^2\,dv
$$

> と定めると、$q_M$ は正で閉じており、

$$
(1-\epsilon)A_0\|a^{-1/2}\psi\|^2
\le q_M[\psi]
\le (1-\epsilon)A_0e^M\|a^{-1/2}\psi\|^2
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

正規化は全てのセルで同時に消えるベクトルを排除します。指数を上下から定数で挟めば、時計の形式ノルムは逆平方根のグラフノルムと同値になります。

<!-- proof-start -->
### 証明

$a\psi=0$ なら $0=\langle\psi,a\psi\rangle=\sum_i\|R_i^{1/2}\psi\|^2$ なので各 $R_i^{1/2}\psi=0$、よって $R_i\psi=0$ です。正規化から

$$
A_0\|\psi\|^2=\sum_i\|R_i\psi\|^2=0
$$

となり $\psi=0$ です。[非有界スペクトル積分の定義域とノルム](../../../解析系/QM/QM6/index.md#prop-qm6-unbounded-integral-domain) に従うと $a^{-1/2}$ は正のスペクトル変数 $\lambda$ に $\lambda^{-1/2}$ を掛ける閉作用素です。$\lambda\ge1/n$ へのスペクトル射影の像は定義域に入り、$\ker a=0$ なのでこれらの射影は恒等作用素に強収束します。従って $\mathcal D$ は稠密です。

$0\le X_i(v)\le MI$ より、スペクトル表示で $1\le e^{x}\le e^M$ を適用すると、任意の $\eta$ に対して

$$
\|\eta\|^2\le\|e^{X_i(v)/2}\eta\|^2
\le e^M\|\eta\|^2.
$$

$\eta=R_i a^{-1/2}\psi$ と置き、$v$ を積分して全セルを足します。$\sum_i\|R_i\xi\|^2=A_0\|\xi\|^2$ を $\xi=a^{-1/2}\psi$ に使えば主張の評価を得ます。従って形式ノルムと $a^{-1/2}$ のグラフノルムは正の定数倍で互いに抑えられます。[閉作用素のグラフノルムの完備性](../../../解析系/EVOL/EVOL1/index.md#thm-evol1-graph-norm-complete)から、形式ノルムでも完備です。
<!-- proof-end -->

有限セル模型ではさらに $R_i^2\le A_0I$ から $R_i\le\sqrt{A_0}I$、$R_i^2\le\sqrt{A_0}R_i$ なので $a\ge\sqrt{A_0}I$ です。この場合逆平方根は有界です。よって切断時計を表す有界作用素を直接構成できます。

$$
T_M=a^{-1/2}
\sum_i R_i\left(\int_\epsilon^1 e^{X_i(v)}\,dv\right)R_i
a^{-1/2}.
$$

積分は各ベクトルへの作用の積分で定義でき、強連続性と一様評価 $e^M$ により有界です。内積に移せば $\langle\psi,T_M\psi\rangle=q_M[\psi]$。各被積分作用素は自己共役かつ正なので、その積分も正の有界自己共役作用素です。逆平方根を左右に掛けても正値性は保たれます。

連続角積分で同じ一様下限が得られるとは限りません。例えば $\ell^2$ 上の $ae_n=e_n/n$ は正で単射ですが、$a^{-1/2}e_n=\sqrt n e_n$ は非有界です。$\psi_n=1/n$ の列は二乗可積分でも $\sum n|\psi_n|^2=\sum1/n$ が発散するため定義域にありません。

閉じた稠密な正の形式から正自己共役作用素を得る一般の表現定理は [原論文(4.27)が引用するKato, Perturbation Theory for Linear Operators, VI.2](https://arxiv.org/html/2611.34924v1#S4.SS3) の入力です。ここで示した閉性は切断された模型であり、連続角積分での可測性、全ての共通定義域、切断を外した形式の稠密性は別に確かめます。

## 4. 時計の切断を外すときに何が失われるか

正自己共役作用素 $T$ のスペクトル値を $u\ge0$ とします。$L>0$ を時計と同じ単位の尺度として、[非有界自己共役作用素のスペクトル定理](../../../解析系/QM/QM6/index.md#thm-qm6-unbounded-self-adjoint-spectral) による $L(L+T)^{-1}$ はスペクトル値に $L/(L+u)$ を対応させる有界作用素です。元の状態 $\psi$ を時計の大きい成分ほど抑えた状態 $\Psi_L$ に変える操作です。

<a id="prop-aqg31-clock-resolvent"></a>

<!-- formal-statement-start -->
> **命題（時計のレゾルベントによる準備）**
> 正自己共役作用素 $T$ と単位ベクトル $\psi\in H$ に対し、$L>0$ として $\Psi_L=L(L+T)^{-1}\psi$ と置く。このとき $\Psi_L\in D(T)$ で、

$$
\|T^{1/2}\Psi_L\|^2\le L/4,
$$

$$
\|\psi-\Psi_L\|^2+\|T^{1/2}\Psi_L\|^2/L
=1-\langle\psi,\Psi_L\rangle.
$$

> また $\Psi_L\to\psi$ がノルムで成立する（$L\to\infty$）。
<!-- formal-statement-end -->

### 証明の見取り図

スペクトル値ごとの実数の恒等式を積分します。$u$ の大きい成分に対する有界性が、定義域への所属も保証します。

<!-- proof-start -->
### 証明

$\psi$ のスペクトル測度を $\mu$ とします。単位ベクトルなので $\mu([0,\infty))=1$ です。$uL/(L+u)\le L$ から $T\Psi_L$ のノルム二乗は $L^2$ 以下であり、$\Psi_L\in D(T)$ です。また $(L-u)^2\ge0$ より $(L+u)^2\ge4Lu$ なので

$$
u\frac{L^2}{(L+u)^2}\le L/4.
$$

これを $\mu$ で積分します。$r=L/(L+u)$ と置くと

$$
(1-r)^2+\frac uL r^2
=\frac{u^2+uL}{(L+u)^2}=1-r.
$$

同じ測度で積分すれば第二の等式を得ます。最後に $(1-r)^2\le1$、各有限の $u$ で $r\to1$ ですから[Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)により $\|\psi-\Psi_L\|^2\to0$ です。
<!-- proof-end -->

原論文(C.12)–(C.14)では、増加する閉形式の極限の定義域の閉包を $M_0$ として、極限の時計を $M_0$ 上で扱います。閉形式の単調収束定理を適用できる場合、切断のレゾルベントは固定した $L$ で

$$
L(L+T_n)^{-1}\longrightarrow
L(L+T)^{-1}P_{M_0}
$$

と強収束します。ここで $P_{M_0}$ は $M_0$ への直交射影です。スペクトル値ごとに $L/(L+u)\to1$ であるため、その後 $L\to\infty$ として得るのは $P_{M_0}\psi$ です。

従って失われたノルム二乗は

$$
\|\psi\|^2-\|P_{M_0}\psi\|^2.
$$

この値が稠密な準備ベクトルの全てで零なら $M_0=H$ です。一般に $M_0=H$ とは限りません。

例えば $H=\mathbb C^2$ で

$$
q_n[\psi]=|\psi_1|^2+n|\psi_2|^2
$$

は全空間上で閉じ、増加しますが、極限が有限なのは $\psi_2=0$ のときだけです。$L$ を固定して

$$
L(L+T_n)^{-1}
=\operatorname{diag}\left(\frac L{L+1},\frac L{L+n}\right)
$$

を $n\to\infty$ とすると第二成分が消えます。さらに $L\to\infty$ としても得られるのは第一成分への射影です。これが稠密性を別途検証しなければならない理由です。原論文の重力時計に対する無切断の評価と状態存在はAQG37–38で扱います。

## 5. 演習

<a id="ex-aqg31-a01"></a>
### 演習 AQG31-A1：三次単項式
- Level: A
- 問題: $\mathcal Q(qp^2)$ を $QP^2$ と $P$ で表せ。

<!-- solution-start -->
**詳細解答。** [多項式のWeyl順序](#def-aqg31-polynomial-weyl) に従うと、並べ方は $QP^2,PQP,P^2Q$ です。$PQ=QP-i\hbar I$ より $PQP=QP^2-i\hbar P$、$P^2Q=P(QP-i\hbar I)=QP^2-2i\hbar P$。平均は $QP^2-i\hbar P$ です。
<!-- solution-end -->

<a id="ex-aqg31-a02"></a>
### 演習 AQG31-A2：Weyl積の符号
- Level: A
- 問題: $p^2\star q$ を求めよ。

<!-- solution-start -->
**詳細解答。** [多項式のWeyl積](#prop-aqg31-polynomial-star)で零次は $p^2q$、一次は $(i\hbar/2)(0-2p)=-i\hbar p$、二次以上は $q$ の二階以上の微分が零です。答えは $p^2q-i\hbar p$ です。
<!-- solution-end -->

<a id="ex-aqg31-a03"></a>
### 演習 AQG31-A3：定数Hamiltonian
- Level: A
- 問題: $\hbar=1$、区間の長さ2、$K_j=-3jI-j^2I$ のとき $S'_0,S''_0$ を求めよ。

<!-- solution-start -->
**詳細解答。** $S_j=e^{i(6j+2j^2)}I$ なので、$j$ について微分すると

$$
\frac{dS_j}{dj}=i(6+4j)S_j,\qquad
\frac{d^2S_j}{dj^2}=(4i-(6+4j)^2)S_j.
$$

$j=0$ で $S'_0=6iI$、$S''_0=(4i-36)I$ です。一次挿入の積だけでは $4iI$ が失われます。
<!-- solution-end -->

<a id="ex-aqg31-a04"></a>
### 演習 AQG31-A4：時計の逆平方根
- Level: A
- 問題: $H=\mathbb C^2$、$R_1=\operatorname{diag}(2,0),R_2=\operatorname{diag}(0,2)$ とし $A_0,a,a^{-1/2}$ を求めよ。

<!-- solution-start -->
**詳細解答。** $R_1^2+R_2^2=4I$ より $A_0=4$。$a=2I$ なので $a^{-1/2}=I/\sqrt2$ です。両セルの密度は個別には核を持ちますが、共通の核はありません。
<!-- solution-end -->

<a id="ex-aqg31-b01"></a>
### 演習 AQG31-B1：二次式の積
- Level: B
- 問題: $f=qp$ の $f\star f$ を求め、$\mathcal Q(f^2)$ と $\mathcal Q(f)^2$ の差を求めよ。

<!-- solution-start -->
**詳細解答。** [多項式のWeyl積](#prop-aqg31-polynomial-star)の一次項は $pq-qp=0$。二次項では $k=1$ だけ残り、内側は $-2(\partial_q\partial_p f)^2=-2$。係数 $(i\hbar/2)^2/2=-\hbar^2/8$ を掛けると $\hbar^2/4$。従って $f\star f=f^2+\hbar^2/4$、差 $\mathcal Q(f)^2-\mathcal Q(f^2)=\hbar^2 I/4$ です。
<!-- solution-end -->

<a id="ex-aqg31-b02"></a>
### 演習 AQG31-B2：非可換な源の順序
- Level: B
- 問題: $\hbar=1$、$A(t)=X$ が $0<t<1$、$A(t)=Y$ が $1<t<2$、$B=0$ とする。$X,Y$ は有界自己共役作用素とし、区分一定の発展 $S_j=e^{ijY}e^{ijX}$ の二階微分を計算せよ。

<!-- solution-start -->
**詳細解答。** 二つの指数を二次まで展開すると

$$
S_j=I+ij(X+Y)-j^2(X^2/2+YX+Y^2/2)+O(j^3).
$$

よって $S''_0=-X^2-2YX-Y^2$。[二階源微分の接触項の命題](#prop-aqg31-second-source) の積分表示と比較できます（この問題では区分一定の二つの発展を直接計算しており、切断時刻での連続性は仮定していません）。二重積分の各三角領域の面積は $1/2$、後半と前半を組み合わせる長方形の面積は1で、積は $YX$ です。$XY$ に取り替えると一般に値が変わります。
<!-- solution-end -->

<a id="ex-aqg31-b03"></a>
### 演習 AQG31-B3：切断時計の評価
- Level: B
- 問題: A4のセルで $\epsilon=1/2$、$X_1=0,X_2=(\log 3)I$、$\psi=(1,2)^{\mathsf T}$ とする。時計形式と上下限を計算せよ。

<!-- solution-start -->
**詳細解答。** [A4の結果](#ex-aqg31-a04) を使うと $R_1 a^{-1/2}\psi=(\sqrt2,0)^{\mathsf T}$、$R_2 a^{-1/2}\psi=(0,2\sqrt2)^{\mathsf T}$。指数の二乗の効果は第二セルで3倍です。よって $q_M=(2+3\cdot8)/2=13$。[時計形式の評価](#prop-aqg31-normalized-clock)の下限は $(1/2)4(5/2)=5$、上限は $3\cdot5=15$。確かに $5\le13\le15$ です。
<!-- solution-end -->


<a id="ex-aqg31-b04"></a>
### 演習 AQG31-B4：形状変数でのせん断
- Level: B
- 問題: $z^1(v)=0,z^2(v)=2v$、$\epsilon=1/2$ とする。$\bar q(v)$ の行列式と $\Xi(1)$ を求めよ。さらに $z^1(v)=\log 2$ に替えた場合の $\Xi(1)$ を求めよ。

<!-- solution-start -->
**詳細解答。** 最初は $a=1,b=2v$ なので $\bar q_{11}=1,\bar q_{12}=2v,\bar q_{22}=1+4v^2$。行列式は $1+4v^2-4v^2=1$ です。$\partial_v z^1=0,\partial_v z^2=2$ なので $\Xi(1)=\int_{1/2}^1s\,ds=(1-1/4)/2=3/8$ です。次は $a=2$ で形状変数の第二方向の重みが $a^2=4$ 倍になります。従って $\Xi(1)=4\cdot3/8=3/2$。同じ $\partial_v z^2$ でも計量の重みによってせん断の大きさが変わります。
<!-- solution-end -->

<a id="ex-aqg31-c01"></a>
### 演習 AQG31-C1：切断順序と状態準備
- Level: C
- 問題: $T_n=\operatorname{diag}(2,n)$、$\psi=(1,1)^{\mathsf T}/\sqrt2$ とし、$\Psi_{n,L}=L(L+T_n)^{-1}\psi$ を計算せよ。二つの反復極限を比較し、$n\to\infty$ を先に取ったときの極限形式の定義域を求めよ。

<!-- solution-start -->
**詳細解答。** 対角行列の逆を取ると

$$
\Psi_{n,L}=\frac1{\sqrt2}
\begin{pmatrix}L/(L+2)\\L/(L+n)\end{pmatrix}.
$$

$n$ を固定して $L\to\infty$ とすれば $\psi$ に戻ります。その後 $n\to\infty$ としても同じです。

逆に $L$ 固定で $n\to\infty$ とすると第二成分は零で、さらに $L\to\infty$ では

$$
\lim_{L\to\infty}\lim_{n\to\infty}\Psi_{n,L}
=\frac1{\sqrt2}(1,0)^{\mathsf T}.
$$

極限形式は $2|\xi_1|^2+n|\xi_2|^2$ の上限であり、有限なのは $\xi_2=0$ の場合だけです。失われた成分のノルム二乗は $1/2$ であり、[レゾルベントによる準備](#prop-aqg31-clock-resolvent)の全空間への収束を切断の極限に無条件で移せないことが分かります。
<!-- solution-end -->
