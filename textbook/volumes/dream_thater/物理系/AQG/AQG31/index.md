# AQG31 Weyl順序・接触項と境界演算子

[AQG30の状態制限による準備空間の等長埋め込み](../AQG30/index.md#prop-aqg30-restriction-embedding)により、固定面積の空間を全観測量の表現に含められます。次の問題は、古典的な境界の関数をその空間上の演算子へ変えることです。積の順序を選ぶだけでは、時間微分の接触項や非有界演算子の正値性は保証されません。ここでは [Chandrasekaran, §4.3・付録C.2](https://arxiv.org/html/2611.34924v1#A3.SS2) を有限個の正準対から読み解きます。時空の計量符号は $(-+++)$、$\hbar>0$ とします。

## 1. 古典的な積を量子化する

一正準対で $Q\psi(x)=x\psi(x)$、$P\psi(x)=-i\hbar\psi'(x)$ と置きます。[AQG28の共通定義域での交換子](../AQG28/index.md#prop-aqg28-finite-ccr)は、全ての導関数が急減少する滑らかな関数からなるSchwartz空間 $\mathcal S(\mathbb R)$ 上で $QP-PQ=i\hbar$ です。この空間は $Q,P$ の作用で保たれ、有限回の積が意味を持ちます。

[AQG28の二次混合積の対称化](../AQG28/index.md#prop-aqg28-ordering)により、古典的な $qp$ の対称な量子化は $(QP+PQ)/2$ です。三次以上でも全ての順序を同じ重みで平均すると、古典的には同じ単項式に一つの演算子を対応させられます。これを多項式に線形に延長します。以下の命題ではこの対応を $\mathcal Q$ と書きます。

<a id="def-aqg31-polynomial-weyl"></a>

<!-- formal-statement-start -->
> **定義（多項式のWeyl順序）**
> $q,p$ を一正準対の古典変数とし、$Q,P$ は $\mathcal S(\mathbb R)$ 上の乗算・微分作用素とする。$\mathcal Q(q^mp^n)$ を、$m$ 個の $Q$ と $n$ 個の $P$ の異なる並べ方の作用素積をすべて足し、並べ方の数 $\binom{m+n}{m}$ で割ったものとする。定数1は恒等作用素に写し、多項式全体には線形に延長する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-aqg31-polynomial-weyl -->
**定義の確認。** $q^2p$ なら並べ方は $QQP,QPQ,PQQ$ の3通りです。交換関係を使うと $QPQ=Q^2P-i\hbar Q$、$PQ^2=Q^2P-2i\hbar Q$ となるので

$$
\mathcal Q(q^2p)=Q^2P-i\hbar Q.
$$

各積はSchwartz空間を保ち、平均の係数は合計1です。実係数単項式の場合、内積の中で随伴を取ると積の順序が逆転しますが、逆転は並べ方の置換なので平均が不変です。これは共通定義域上での対称性であり、最大定義域での自己共役性とは区別します。
<!-- definition-example-end -->

古典的には $fg=gf$ でも演算子積は一般に交換しません。そこで $\mathcal Q(f)\mathcal Q(g)$ に対応する古典側の積を求めます。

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

形式変数 $a,b$ に対して $D(a,b)=e^{i(aQ+bP)}$ とします。ここでは指数を形式冪級数として扱うため、無限級数の作用素ノルム収束を主張しません。$a^m b^n$ の係数は

$$
\frac{i^{m+n}}{m!n!}\mathcal Q(q^mp^n).
$$

[AQG28で確認したWeylの正準交換関係](../../../解析系/AQFT/AQFT6/index.md#def-aqft6-weyl-ccr)をラベル $(\hbar a,\hbar b)$ に適用すると

$$
D(a,b)D(c,d)
=e^{-i\hbar(ad-bc)/2}D(a+c,b+d).
$$

Schwartzベクトル上の有限階微分にこの関係を使えます。実際、乗算による位相と平行移動の微分はSchwartz関数の多項式倍と導関数になり、任意の有限階で二乗可積分です。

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

と書きます。$j$ は実数、$A(t),B(t)$ はそれぞれ負の一階・二階源微分を基準発展で共役したものです。基準発展での共役は $U_0(t,a)^*XU_0(t,a)$ の形で行います。符号は $i\hbar\partial_t U=HU$ とします。

<a id="prop-aqg31-second-source"></a>

<!-- formal-statement-start -->
> **命題（源の二階微分の接触項）**
> 有限時間区間 $[a,b]$ で有界自己共役作用素値の連続関数 $K_j(t)$ が $j=0$ の近傍で作用素ノルムについて連続二階微分可能とし、上の展開が時間について一様とする。$S_j$ を $K_j$ の時間発展（初期値1）とすると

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

$S_j(t)=1-(i/\hbar)\int_a^t K_j(s)S_j(s)\,ds$ に右辺を反復代入します。$M_j=\sup_t\|K_j(t)\|$ とすると、第 $n$ 項のノルムは $(M_j(b-a)/\hbar)^n/n!$ 以下です。$M_j=O(|j|)$ なので3項以上の和は $O(|j|^3)$ です。従って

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

例えば $\hbar=1$、長さ1の区間で $A(t)=0,B(t)=2I$ なら $K_j=-j^2 I$、$S_j=e^{ij^2}I$ です。一次微分は零なのに二階微分は $2iI$ です。二つの一次挿入だけではこの値を再現できません。これが原論文(4.28)の接触項を残す理由です。境界の制約解を $\iota_{j,t}(\phi)$ とすると、固定するのは正準座標 $\phi$ であり、制約解の源依存性も微分に含めます。例えば $h_j=h_0+jv$、$H_j=h_j^2$ なら $H''_0=2v^2$ で、$h_j$ を固定した偏微分では失われます。

## 3. 正値な境界の量と定義域

光的境界のせん断を量子化するとき、古典関数の非負性をそのままWeyl順序の正値性とみなしてはいけません。原論文(4.22)はせん断を平方の和として順序付けています。これを理解するため、有限モードで $Z$ を自己共役作用素、$D$ を微分された境界変数の作用素とします。$e^Z$ はスペクトル上で指数関数を作用させた正の作用素で、非有界の場合もあります。$\psi\in D(D)$ かつ $D\psi\in D(e^Z)$ なら

$$
\|e^Z D\psi\|^2\ge0.
$$

積 $D^*e^{2Z}D$ と書くにはさらに $D\psi\in D(e^{2Z})$ と $e^{2Z}D\psi\in D(D^*)$ が必要です。二次形式の定義域は演算子積の定義域と一致する必要はありません。正の二次形式とはベクトルに非負の二乗量を割り当てる形式です。閉じているとは、その形式ノルム $\sqrt{\|\psi\|^2+q[\psi]}$ で定義域が完備であることです。

固定面積 $A_0>0$ の角を有限個のセルで近似し、セルの正の密度作用素を $R_1,\dots,R_m$ とします（セルの重みは吸収済み）。原論文(4.24)–(4.27)の正規化を抽象化し、$\sum_i R_i^2=A_0 I$ と置きます。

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

となり $\psi=0$ です。スペクトル表示で $a^{-1/2}$ は正のスペクトル変数 $\lambda$ に $\lambda^{-1/2}$ を掛ける閉作用素です。$\lambda\ge1/n$ へのスペクトル射影の像は定義域に入り、$\ker a=0$ なのでこれらの射影は恒等作用素に強収束します。従って $\mathcal D$ は稠密です。

$0\le X_i(v)\le MI$ より、スペクトル表示で $1\le e^{x}\le e^M$ を適用すると、任意の $\eta$ に対して

$$
\|\eta\|^2\le\|e^{X_i(v)/2}\eta\|^2
\le e^M\|\eta\|^2.
$$

$\eta=R_i a^{-1/2}\psi$ と置き、$v$ を積分して全セルを足します。$\sum_i\|R_i\xi\|^2=A_0\|\xi\|^2$ を $\xi=a^{-1/2}\psi$ に使えば主張の評価を得ます。従って形式ノルムと $a^{-1/2}$ のグラフノルムは正の定数倍で互いに抑えられます。閉作用素のグラフノルムでの完備性から、形式ノルムでも完備です。
<!-- proof-end -->

有限セル模型ではさらに $R_i^2\le A_0I$ から $R_i\le\sqrt{A_0}I$、$R_i^2\le\sqrt{A_0}R_i$ なので $a\ge\sqrt{A_0}I$ です。この場合逆平方根は有界です。連続角積分で同じ一様下限が得られるとは限りません。例えば $\ell^2$ 上の $ae_n=e_n/n$ は正で単射ですが、$a^{-1/2}e_n=\sqrt n e_n$ は非有界です。$\psi_n=1/n$ の列は二乗可積分でも $\sum n|\psi_n|^2=\sum1/n$ が発散するため定義域にありません。

閉じた稠密な正の形式から正自己共役作用素を得る一般の表現定理は [原論文(4.27)が引用するKato, Perturbation Theory for Linear Operators, VI.2](https://arxiv.org/html/2611.34924v1#S4.SS3) の入力です。ここで示した閉性は切断された模型であり、連続角積分での可測性、全ての共通定義域、切断を外した形式の稠密性は別に確かめます。

## 4. 時計の切断を外すときに何が失われるか

正自己共役作用素 $T$ のスペクトル値を $u\ge0$ とします。$L>0$ を時計と同じ単位の尺度として、$L(L+T)^{-1}$ はスペクトル値に $L/(L+u)$ を対応させる有界作用素です。元の状態 $\psi$ を時計の大きい成分ほど抑えた状態 $\Psi_L$ に変える操作です。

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

同じ測度で積分すれば第二の等式を得ます。最後に $(1-r)^2\le1$、各有限の $u$ で $r\to1$ ですから優収束定理により $\|\psi-\Psi_L\|^2\to0$ です。
<!-- proof-end -->

原論文(C.12)–(C.14)では、増加する閉形式の極限の定義域の閉包を $M_0$ として、極限の時計を $M_0$ 上で扱います。一般に $M_0=H$ とは限りません。例えば $H=\mathbb C^2$、$q_n[\psi]=|\psi_1|^2+n|\psi_2|^2$ は全空間上で閉じ、増加しますが、極限が有限なのは $\psi_2=0$ のときだけです。$L$ を固定して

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
**詳細解答。** 並べ方は $QP^2,PQP,P^2Q$ です。$PQ=QP-i\hbar I$ より $PQP=QP^2-i\hbar P$、$P^2Q=P(QP-i\hbar I)=QP^2-2i\hbar P$。平均は $QP^2-i\hbar P$ です。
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
**詳細解答。** $S_j=e^{i(6j+2j^2)}I$ なので $S'_0=6iI$、$S''_0=(4i+(6i)^2)I=(4i-36)I$。一次挿入の積だけでは $4iI$ が失われます。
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
- 問題: $\hbar=1$、$A(t)=X$ が $0<t<1$、$A(t)=Y$ が $1<t<2$、$B=0$ とする。区分一定の発展 $S_j=e^{ijY}e^{ijX}$ の二階微分を計算せよ。

<!-- solution-start -->
**詳細解答。** 二つの指数を二次まで展開すると $S_j=I+ij(X+Y)-j^2(X^2/2+YX+Y^2/2)+O(j^3)$。よって $S''_0=-X^2-2YX-Y^2$。二重積分の各三角領域の面積は $1/2$、後半と前半を組み合わせる長方形の面積は1で、積は $YX$ です。$XY$ に取り替えると一般に値が変わります。
<!-- solution-end -->

<a id="ex-aqg31-b03"></a>
### 演習 AQG31-B3：切断時計の評価
- Level: B
- 問題: A4のセルで $\epsilon=1/2$、$X_1=0,X_2=(\log 3)I$、$\psi=(1,2)^{\mathsf T}$ とする。時計形式と上下限を計算せよ。

<!-- solution-start -->
**詳細解答。** $R_1 a^{-1/2}\psi=(\sqrt2,0)^{\mathsf T}$、$R_2 a^{-1/2}\psi=(0,2\sqrt2)^{\mathsf T}$。指数の二乗の効果は第二セルで3倍です。よって $q_M=(2+3\cdot8)/2=13$。[時計形式の評価](#prop-aqg31-normalized-clock)の下限は $(1/2)4(5/2)=5$、上限は $3\cdot5=15$。確かに $5\le13\le15$ です。
<!-- solution-end -->

<a id="ex-aqg31-c01"></a>
### 演習 AQG31-C1：切断順序と状態準備
- Level: C
- 問題: $T_n=\operatorname{diag}(2,n)$、$\psi=(1,1)^{\mathsf T}/\sqrt2$ とし、$\Psi_{n,L}=L(L+T_n)^{-1}\psi$ を計算せよ。二つの反復極限を比較し、$n\to\infty$ を先に取ったときの極限形式の定義域を求めよ。

<!-- solution-start -->
**詳細解答。** 成分は $(L/(L+2),L/(L+n))^{\mathsf T}/\sqrt2$ です。$n$ を固定して $L\to\infty$ とすれば $\psi$、その後 $n\to\infty$ としても $\psi$。逆に $L$ 固定で $n\to\infty$ とすると第二成分は零で、さらに $L\to\infty$ では $(1,0)^{\mathsf T}/\sqrt2$ です。極限形式は $2|\xi_1|^2+n|\xi_2|^2$ の上限であり、有限なのは $\xi_2=0$ の場合だけです。失われた成分のノルム二乗は $1/2$ であり、[レゾルベントによる準備](#prop-aqg31-clock-resolvent)の全空間への収束を切断の極限に無条件で移せないことが分かります。
<!-- solution-end -->
