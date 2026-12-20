# DIOG28 Witt jetの置換・移動・消滅次数

## 1. 高次の算術情報を組として扱う

前講の [算術p-derivationとFrobenius持ち上げ](../DIOG27/index.md#thm-diog27-frobenius-lift) では、素数 $p$ に対し $x^p+p\delta(x)$ が環準同型の値になることを示しました。$\delta(x)$ の次には $\delta(\delta(x))$ が考えられます。しかしその組をそのままWitt座標とみなすことはできません。

ここではまず、整数係数多項式をWitt環上で評価する方法を確定させます。次に算術p-derivationの反復からWitt座標を構成し、基準点の変更でどの情報が残るかを調べます。最後に、値と高次の消滅条件を多項式の係数に関する連立方程式へ直します。

## 2. Witt環で多項式を評価する

素数 $p$ を固定し、$R$ を単位元付き可換環、$n\ge1$ を整数とします。[切断Witt環](../DIOG24/index.md#def-diog24-witt-ring) $W_n(R)$ では整数 $c$ は $c\cdot1_W$ として作用します。アフィン直線の点とは、ここでは係数環から一つの座標を選ぶことです。

係数環を $W_n(R)$ にすれば、長さ $n$ の組が一つの点になります。その点に多項式を代入します。普通の成分ごとの計算ではなくWitt環の和と積を使うことが重要です。

<a id="def-diog28-witt-jet"></a>

<!-- formal-statement-start -->
> **定義（Witt jet）**
>
> 素数 $p$、単位元付き可換環 $R$、整数 $m\ge0$ とする。ここではアフィン直線の $m$ 次 Witt jet を $W_{m+1}(R)$ の元 $u=(u_0,\ldots,u_m)$ とする。整数係数多項式 $f\in\mathbb Z[X]$ による jet の置換とは、Witt環の演算で評価する写像

$$
u\longmapsto f(u)\in W_{m+1}(R)
$$

> をいう。整数係数は単位元の整数倍として評価する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog28-witt-jet -->
**定義の確認**：$p=2,R=\mathbb F_2,m=1$、$u=(1,1)$、$f=X+1$ とします。

[素体上のWitt環と整数剰余環](../DIOG25/index.md#thm-diog25-prime-field-witt) および [Witt座標と整数剰余類の変換](../DIOG26/index.md#thm-diog26-coordinate-conversion) で用いた整数剰余環への同型を、本講ではFrobenius持ち上げ $\phi$ と区別して $\theta_n$（前講の $\phi_n$）と書きます。$n=2$ のとき、対応する整数剰余類は

$$
\theta_2(u)=1+2=3\bmod4
$$

です。整数1は $(1,0)$ に対応するので、

$$
\theta_2(f(u))=3+1=0\bmod4
$$

となり、Witt環での評価値は $(0,0)$ です。二つの成分は指定した環 $\mathbb F_2$ に属し、評価は長さ2のWitt環内で行われています。

通常の成分ごとの加法なら $(0,1)$ となるので異なります。
<!-- definition-example-end -->

[ghost写像](../DIOG23/index.md#def-diog23-ghost-map) の第 $i$ 成分を $w_i$ と書きます。例えば $w_0(u)=u_0$、$w_1(u)=u_0^p+pu_1$ です。

また $T_k$ は先頭 $k$ 成分を残す切断写像です。[Witt環の環構造と関手性](../DIOG24/index.md#thm-diog24-ring-functor) により、どちらも環の和・積・単位元を保ちます。従って置換は各ghost成分上の通常の多項式評価に直せます。

<a id="thm-diog28-witt-substitution"></a>

<!-- formal-statement-start -->
> **定理（Witt jetの置換と切断）**
>
> 素数 $p$、単位元付き可換環 $R$、整数 $n\ge1$、$u\in W_n(R)$、$f,g\in\mathbb Z[X]$ とする。第 $i$ ghost成分を $w_i$、先頭 $k$ 成分を残す切断写像を $T_k$ とすると

$$
w_i(f(u))=f(w_i(u))\quad(0\le i<n),
$$

$$
(f\circ g)(u)=f(g(u)),\qquad
T_k(f(u))=f(T_k(u))\quad(1\le k\le n).
$$

> 長さ2では $u=(a,b)$ に対して

$$
f(u)=\left(f(a),\,
\left.\frac{f(A^p+pB)-f(A)^p}{p}\right|_{A=a,B=b}\right).
$$

> 分数は先に $\mathbb Z[A,B]$ の整数係数多項式として計算し、その後に $R$ で評価する。
<!-- formal-statement-end -->

### 証明の見取り図

ghost写像と切断が環準同型であることを使います。長さ2の第1成分は整数係数の普遍環でghostから逆算し、任意の環に移します。

<!-- proof-start -->
### 証明

[Witt環の環構造と関手性](../DIOG24/index.md#thm-diog24-ring-functor) から各 $w_i$ と $T_k$ は単位元を保つ環準同型です。従って整数係数を固定して和と積を保存します。$f(X)=\sum_j c_jX^j$ に対して $w_i(f(u))=\sum_j c_jw_i(u)^j$ が成立し、切断も各項で同じ議論が使えます。合成については $f(g(X))=\sum_j c_jg(X)^j$ を環 $W_n(R)$ で評価した式そのものです。

長さ2の普遍環 $S=\mathbb Z[A,B]$ を使い、$f((A,B))=(v_0,v_1)$ と置きます。[ghost写像](../DIOG23/index.md#def-diog23-ghost-map) による第0、第1成分の式は

$$
v_0=f(A),\qquad v_0^p+pv_1=f(A^p+pB).
$$

$p$ 倍写像は $S$ 上で単射なので第1成分は一意に決まります。分子は法 $p$ で $f(A^p)-f(A)^p=0$ となるので、各係数は $p$ の倍数です。従って商は整数係数多項式です。

$A\mapsto a,B\mapsto b$ を与える環準同型 $S\to R$ に [Witt環の関手性](../DIOG24/index.md#thm-diog24-ring-functor) を適用すると任意の $R$ 上で主張の式を得ます。
<!-- proof-end -->

$p=2$、$f=X+1$ の場合、第1成分は

$$
\frac{A^2+2B+1-(A+1)^2}{2}=B-A.
$$

従って $(a,b)$ は $(a+1,b-a)$ へ移ります。$\mathbb F_2$ で $(1,1)$ を代入すると $(0,0)$ になり、先ほどの例と一致します。この式は [算術p-derivationの置換則](../DIOG27/index.md#prop-diog27-arithmetic-substitution) と同じ補正を持ちます。

## 3. 反復した算術情報とWitt座標

前講で導入した [Frobenius持ち上げ](../DIOG27/index.md#thm-diog27-frobenius-lift) $\phi$（$\phi(x)-x^p\in pR$ を満たす単位元付き環自己準同型）が $R$ 上にある場合には、$x,\phi(x),\phi^2(x),\ldots$ をghost座標とするWitt jetを作れます。ここで $\phi^i$ は $i$ 回の合成、$\phi^0$ は恒等写像です。反復した算術p-derivationの値をどのように組み合わせるかが問題になります。

<a id="thm-diog28-arithmetic-witt-lift"></a>

<!-- formal-statement-start -->
> **定理（反復FrobeniusによるWitt jet）**
>
> 素数 $p$、$p$ 倍写像が単射な単位元付き可換環 $R$ とFrobenius持ち上げ $\phi:R\to R$、整数 $n\ge1$ を取る。各 $x\in R$ に対して一意な $s_n(x)\in W_n(R)$ が存在し

$$
w_i(s_n(x))=\phi^i(x)\quad(0\le i<n)
$$

> を満たす。$s_n:R\to W_n(R)$ は単位元を保つ環準同型であり、$T_k s_n=s_k$（$1\le k\le n$）を満たす。
>
> $\delta=(\phi-({\cdot})^p)/p$ と書き、$y=\delta(x),z=\delta(y)$ と置けば

$$
s_2(x)=(x,y),
$$

$$
s_3(x)=\left(x,y,\,
z+x^{p(p-1)}y+\sum_{j=2}^{p}\binom pj p^{j-2}
x^{p(p-j)}y^j\right).
$$

> 和の係数はすべて整数である。
<!-- formal-statement-end -->

### 証明の見取り図

ghost列が満たすべき合同条件は、反復 $\phi$ の列では差が完全に零になるため成立します。長さ3までの式は、その一意な逆像を順番に計算して求めます。

<!-- proof-start -->
### 証明

$g_i=\phi^i(x)$ と置くと $g_i-\phi(g_{i-1})=0\in p^iR$ です。[ghost像の合同判定](../DIOG24/index.md#thm-diog24-ghost-image) により逆像が存在し、$p$ 倍が単射という仮定と [ghost写像の単射性](../DIOG24/index.md#thm-diog24-ghost-injective) により一意です。

各 $\phi^i$ は環準同型です。従って $s_n(x+y)$ と $s_n(x)+s_n(y)$ は全ghost成分が一致します。積と単位元についても $w_i(s_n(xy))=\phi^i(x)\phi^i(y)$、$w_i(s_n(1))=1$ なので同じ単射性を使えます。

切断後も先頭 $k$ 個のghost成分は変わらないため $T_k s_n(x)=s_k(x)$ です。

長さ3の座標を $(u_0,u_1,u_2)$ と置きます。第0成分は $u_0=x$。第1成分は $x^p+pu_1=\phi(x)=x^p+py$ から $u_1=y$ です。さらに $\phi$ は整数 $p$ を固定するため

$$
\phi^2(x)=\phi(x^p+py)
=(x^p+py)^p+p(y^p+pz).
$$

第2ghost成分は $x^{p^2}+py^p+p^2u_2$ なので、両辺から $x^{p^2}+py^p$ を引くと

$$
p^2u_2=(x^p+py)^p-x^{p^2}+p^2z.
$$

二項展開の第 $j$ 項は $\binom pj p^j x^{p(p-j)}y^j$（$1\le j\le p$）です。

$j=1$ では係数が $p^2$、$j\ge2$ では $p^j$ が $p^2$ の倍数なので、整数係数の商を作れます。$p^2$ 倍の単射性により主張の式が得られます。
<!-- proof-end -->

例えば $R=\mathbb Z,p=2,\phi=\mathrm{id}$ では第2成分の補正は $x^2y+y^2$ です。$x=3$ とすると

$$
y=(3-9)/2=-3,\qquad z=(-3-9)/2=-6.
$$

従って $s_3(3)=(3,-3,-24)$ です。第2ghost成分は

$$
81+2\cdot9+4(-24)=3
$$

となります。[Witt環の関手性](../DIOG24/index.md#thm-diog24-ring-functor) に従って三成分を法2に還元すると $(1,1,0)$ で、法8における3の座標と一致します。

一方、$(x,\delta(x),\delta^2(x))$ をそのままWitt座標にすると第2ghost成分は

$$
81+18-24=75
$$

となり、意図した3になりません。

この対応は整数係数多項式の置換とも整合します。実際、$s_n$ が単位元付き環準同型であることから $s_n(f(x))=f(s_n(x))$ です。例えば $p=2$ の長さ3では、Witt座標 $(u_0,u_1,u_2)=(x,y,z+x^2y+y^2)$ から $x=u_0,y=u_1,z=u_2-u_0^2u_1-u_1^2$ と戻せます。高次の算術微分とWitt座標は異なるものの、この次数では整数係数の三角形の変換で相互に計算できます。

## 4. 基準点を移して精度を調べる

ここからは $R=\mathbb F_p$ とします。[Witt座標と整数剰余類の変換](../DIOG26/index.md#thm-diog26-coordinate-conversion) の同型を $\theta_n:W_n(\mathbb F_p)\to\mathbb Z/p^n\mathbb Z$ と書きます。Witt環内の差 $h$ が先頭何成分まで零かを調べることは、$\theta_n(h)$ が何回 $p$ で割れるかを調べることです。

<a id="def-diog28-witt-vanishing"></a>

<!-- formal-statement-start -->
> **定義（Witt jetの消滅次数）**
>
> 素数 $p$、正整数 $n$、$u\in W_n(\mathbb F_p)$ に対し、$u=(u_0,\ldots,u_{n-1})$ と書き、切断された消滅次数を

$$
\nu_n(u)=\max\{r\in\{0,\ldots,n\}:u_0=\cdots=u_{r-1}=0\}
$$

> と定める。$r=0$ の条件は空条件とし、零元の次数は $n$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog28-witt-vanishing -->
**定義の確認**：$p=3,n=3$ で $u=(0,2,1)$ は先頭1成分が零、第1成分が非零なので $\nu_3(u)=1$。[Teichmüller持ち上げ](../DIOG26/index.md#def-diog26-teichmuller-lift) は $\tau_3(2)=26$ です。実際、

$$
26\equiv2\pmod3,\qquad
26^3\equiv(-1)^3=-1\equiv26\pmod{27}
$$

であり、[存在・一意性](../DIOG26/index.md#thm-diog26-teichmuller-lift) により確定します。この値と $\tau_3(1)=1$ を使うと、[Witt座標と整数剰余類の変換](../DIOG26/index.md#thm-diog26-coordinate-conversion) による整数剰余類は

$$
3\cdot26+9=87\equiv6\pmod{27}
$$

で、3では割れますが9では割れません。$u=(0,0,0)$ なら最大値は3です。
<!-- definition-example-end -->

一般に $\nu_n(u)\ge r$ と $\theta_n(u)\in p^r(\mathbb Z/p^n\mathbb Z)$ は同値です。$r=0$ は両方とも全元で成立します。

$r\ge1$ なら [切断の整合性](../DIOG26/index.md#thm-diog26-coordinate-conversion) により $\theta_n(u)\bmod p^r=\theta_r(T_ru)$ で、$\theta_r$ は同型だから零となる条件は $T_ru=0$ です。

これで点 $a$ から $h$ だけ移動したときの多項式の変化を、$h$ の消滅次数に応じて計算できます。

<a id="thm-diog28-witt-translation"></a>

<!-- formal-statement-start -->
> **定理（Witt jetの移動と精度）**
>
> 素数 $p$、正整数 $n$、$a,h\in W_n(\mathbb F_p)$、$f\in\mathbb Z[X]$ とする。$1\le r\le n$ について $\nu_n(h)\ge r$ なら

$$
f(a+h)=\sum_{k=0}^{\lfloor(n-1)/r\rfloor}
D^{[k]}f(a)h^k
\quad\text{in }W_n(\mathbb F_p).
$$

> 特に $f(a+h)-f(a)$ は $p^r$ の倍数である。$r\ge1$ かつ $n\ge2$ の場合、$h=p^rh_0$ と表せて $r+1\le n$ なら

$$
f(a+h)-f(a)\equiv p^r h_0D^{[1]}f(a)
\pmod {p^{r+1}W_n(\mathbb F_p)}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

Witt環も可換環なのでHasse展開を適用できます。$p^r$ の倍数を $k$ 回掛けると $p^{rk}$ の倍数になり、有限精度を超えた項が零になります。

<!-- proof-start -->
### 証明

[Hasse微分の展開・積則](../DIOG27/index.md#thm-diog27-hasse-rules) を可換環 $W_n(\mathbb F_p)$ に適用します。消滅次数の同値条件から $h=p^rh_0$ と書けます。すると $h^k=p^{rk}h_0^k$ で、$rk\ge n$ なら [素体上のWitt環と整数剰余環](../DIOG25/index.md#thm-diog25-prime-field-witt) により $p^n=0$ なのでその項は零です。$rk<n$ の項だけ残すと最初の式になります。

$k\ge1$ の項はいずれも $p^r$ の倍数です。さらに $k\ge2$ なら $rk\ge2r\ge r+1$ なので法 $p^{r+1}$ で消えます。

残る $k=1$ の項は $D^{[1]}f(a)p^rh_0$ です。
<!-- proof-end -->

$p=3,n=3$、整数剰余環で $a=1,h=3$、$f=X^2-1$ を考えます。$f(a+h)=0+2\cdot3+9=15$。法9では6で、第1成分までの情報だけを使う式と一致しますが、法27では二次項9も必要です。

消滅次数と通常のTaylor展開における零点の重複度は異なります。例えば整数係数 $f(X)=pX$ は $a=1$ で $\nu_n(f(a))=1$（$n\ge2$）ですが、整数上で $f(1)=p$ は零ではありません。一方 $f(X)=(X-1)^2$ は点1で多項式として二次から始まり、有限精度の評価値は零です。前者は値の合同精度、後者は変位の次数です。

## 5. 係数を未知数とする連立条件

後続の有理点問題では、特定の点で値が零になる、あるいは高次の変化まで零になるように補助多項式を作りたい場合があります。ここでは多項式の係数に対する線形条件として解きます。Witt座標は加法補正を持つため、座標を成分ごとに線形結合するのではなく、環の中で評価し、必要な精度へ還元します。

係数環を $A=\mathbb Z/p^n\mathbb Z$ とします。次数 $d$ 以下の多項式は単項式 $1,X,\ldots,X^d$ の線形結合として一意に表されます。

条件数を $q$ とし、$i=1,\ldots,q$ ごとに評価点 $a_i\in A$、微分次数 $k_i\ge0$、合同の精度 $1\le r_i\le n$ を指定します。

第 $i$ の条件で使う写像を $F\mapsto D^{[k_i]}F(a_i)$ とすれば、[Hasse微分の定義](../DIOG27/index.md#def-diog27-hasse) から係数に関して線形です。その写像を各単項式 $X^j$ に適用した値が第 $i$ 行の第 $j$ 列になります。従って行列は $q$ 行 $d+1$ 列であり、各行の値を指定の法 $p^{r_i}$ で零とすることが元の消滅条件です。

<a id="prop-diog28-vanishing-matrix"></a>

<!-- formal-statement-start -->
> **命題（消滅条件の係数行列）**
>
> 素数 $p$、正整数 $n$、$A=\mathbb Z/p^n\mathbb Z$、非負整数 $d$ とする。多項式 $F(X)=\sum_{j=0}^{d}c_jX^j\in A[X]$ に、有限個の条件 $D^{[k_i]}F(a_i)\equiv0\pmod{p^{r_i}}$ を課す。ここで各 $a_i\in A$、$k_i\ge0$、$1\le r_i\le n$ である。
>
> この条件は係数列 $(c_0,\ldots,c_d)$ に関する次の合同連立方程式と同値である。

$$
\sum_{j=0}^d M_{ij}c_j\equiv0\pmod{p^{r_i}},
$$

$$
M_{ij}=
\begin{cases}
\binom j{k_i}a_i^{j-k_i},&j\ge k_i,\\
0,&j<k_i.
\end{cases}
$$

> すべての $r_i=1$ で条件数が $d+1$ 未満なら、法 $p$ で非零の係数列が存在する。
<!-- formal-statement-end -->

### 証明の見取り図

単項式一つに対するHasse微分を行列の一列にし、各条件を一行にします。法 $p$ では体上の連立方程式なので未知数より条件数が少なければ自由変数が残ります。

<!-- proof-start -->
### 証明

[Hasse微分の定義](../DIOG27/index.md#def-diog27-hasse) から $D^{[k_i]}F(a_i)=\sum_{j\ge k_i}\binom j{k_i}a_i^{j-k_i}c_j$ です。この式を法 $p^{r_i}$ で零とする条件が行列の第 $i$ 行です。$k_i=0$ なら単なる値の消滅を課し、Witt環上の点の評価値にも同型を通して適用できます。

全条件の法が $p$ なら、行列と係数列を $\mathbb F_p$ に還元します。体上の行基本変形により、非零な行ごとに高々一つの先頭未知数が決定されます。行数を $q$ とすれば先頭未知数は高々 $q$ 個です。$q<d+1$ なので自由変数が少なくとも一つあります。その一つを1、残りを0として、先頭未知数を下の行から順に解けば非零解が得られます。

その係数を $A$ に任意に持ち上げても法 $p$ の条件は保たれます。
<!-- proof-end -->

### 具体例：二つの点で消滅させる

$p=3$、$F(X)=c_0+c_1X+c_2X^2+c_3X^3$ を法3で考えます。$F(0)=0$、$F(1)=0$、$D^{[1]}F(1)=0$ を要求します。[消滅条件の係数行列](#prop-diog28-vanishing-matrix) で、各行は順に基底 $1,X,X^2,X^3$ の点0での値、点1での値、点1での一次Hasse微分（通常の形式微分）の値です。最後の行は $0,1,2,3$ を法3で還元します。従って

$$
M=\begin{pmatrix}
1&0&0&0\\
1&1&1&1\\
0&1&2&0
\end{pmatrix}.
$$

第1行から $c_0=0$、第3行から $c_1=-2c_2=c_2$。第2行は $2c_2+c_3=0$ なので $c_3=c_2$ です。$c_2=1$ と選ぶと $F=X+X^2+X^3=X(X-1)^2$（法3）となります。

点1で $F(1+T)=(1+T)T^2=T^2+T^3$ となり、定数項と一次項の消滅を直接確認できます。

### 合同の精度を上げる

法9でも同じ代表 $F=X+X^2+X^3$ を使うと $F(1)=3$、$D^{[1]}F(1)=6$ なので、法3での消滅は法9では消滅ではありません。係数を $c_0=0,c_3=1$ と固定した上で

$$
c_1+c_2=-1,\qquad c_1+2c_2=-3
\pmod9
$$

を解き直します。差を取ると $c_2=-2=7$、従って $c_1=1$ です。こうして $X-2X^2+X^3$ を得ます。整数係数の因数分解 $X(X-1)^2$ と一致するので任意の精度で二つの条件が成立します。

一方、法 $p$ の解をそのまま法 $p^n$ へ持ち上げられるとは限りません。例えば $n=2$ の環で $pc_0=0$ という式は $c_0$ が $p$ の倍数であることを強制します。

法 $p$ では任意の $c_0$ が解ですが、非零の剰余類は法 $p^2$ の解へ持ち上がりません。具体例として、$F=c_0+c_1X$ に $F(0)=F(p)=0$ を法 $p^2$ で課すと、二行の合同条件 $c_0=0,\ c_0+pc_1=0\pmod{p^2}$ を得ます。これは $c_0=0,c_1\in pA$ を強制します。法 $p$ での解 $F=X$ は法 $p^2$ に持ち上がりません。これらは体上の行変形と異なり $p$ で割ると精度を落とす必要があります。

以上で、算術的な消滅条件と変位の高次係数を区別して計算し、それらを多項式の係数に関する条件として扱えるようになりました。補助多項式の構成では、さらに係数の大きさを制御し、零でない多項式を選ぶことが必要になります。合同の可解性だけから高さの上界や有理点の有限性は従いません。

## 演習

<a id="ex-diog28-a01"></a>

### DIOG28-A01

- Level: A

$p=3,n=2,R=\mathbb F_3$ とし、$u=(2,1)$ のWitt jetに $f=X+1$ を代入してください。

<!-- solution-start -->
**詳細解答**

[Witt座標と整数剰余類の変換](../DIOG26/index.md#thm-diog26-coordinate-conversion) から $\theta_2(u)=8+3=11\equiv2\pmod9$。$f$ の値は3なので先頭成分0、次の成分は $3/3=1$ を法3で還元した1です。従って $(0,1)$。長さ2の [置換公式](#thm-diog28-witt-substitution) でも第1成分は $B-A^2-A$ なので $1-4-2=-5\equiv1$ と一致します。
<!-- solution-end -->

<a id="ex-diog28-a02"></a>

### DIOG28-A02

- Level: A

$p=2,R=\mathbb Z,\phi=\mathrm{id},x=2$ とし、$s_3(x)$ を計算してください。

<!-- solution-start -->
**詳細解答**

$y=(2-4)/2=-1$、$z=(-1-1)/2=-1$ です。[反復FrobeniusによるWitt jet](#thm-diog28-arithmetic-witt-lift) から $u_2=z+x^2y+y^2=-1-4+1=-4$、従って $(2,-1,-4)$。ghostは $2,4-2,16+2-16$ と全て2になります。
<!-- solution-end -->

<a id="ex-diog28-a03"></a>

### DIOG28-A03

- Level: A

$p=5,n=3$ で $u=(0,0,4)$、$v=(0,1,0)$ の消滅次数を求め、対応する整数剰余類の整除性を確認してください。

<!-- solution-start -->
**詳細解答**

[消滅次数](#def-diog28-witt-vanishing) により $\nu_3(u)=2,\nu_3(v)=1$。[Witt座標と整数剰余類の変換](../DIOG26/index.md#thm-diog26-coordinate-conversion) から $\theta_3(u)=25\tau_3(4)\equiv100\pmod{125}$、$\theta_3(v)=5\tau_3(1)=5$ です。100は25の倍数で125の倍数ではなく、5は25の倍数ではありません。
<!-- solution-end -->

<a id="ex-diog28-a04"></a>

### DIOG28-A04

- Level: A

$p=2,n=3$ の整数剰余環で $a=1,h=2$ とし、$f=X^3$ の $f(a+h)$ を移動公式で求めてください。

<!-- solution-start -->
**詳細解答**

$h$ は2の倍数なので $r=1$。[移動と精度](#thm-diog28-witt-translation) から二次まで残せばよく、値は $1+3\cdot2+3\cdot4=19\equiv3\pmod8$。直接 $3^3=27\equiv3$ です。三次項 $h^3=8$ は法8で零です。
<!-- solution-end -->

<a id="ex-diog28-b01"></a>

### DIOG28-B01

- Level: B

$p=2$、任意の単位元付き可換環 $R$ と $u=(a,b)\in W_2(R)$ に対し $f=X^2+1$ の置換を整数係数で導出してください。

<!-- solution-start -->
**詳細解答**

[置換公式](#thm-diog28-witt-substitution) を普遍環 $\mathbb Z[A,B]$ で使うと第0成分は $A^2+1$、第1成分の分子は

$$
(A^2+2B)^2+1-(A^2+1)^2
=4A^2B+4B^2-2A^2.
$$

2で割ってから評価し、$(a^2+1,2a^2b+2b^2-a^2)$ を得ます。標数2の環では第1成分は $a^2$ です。分母の2を標数2の環で逆元として使ってはいません。
<!-- solution-end -->

<a id="ex-diog28-b02"></a>

### DIOG28-B02

- Level: B

$p=3,n=3$、整数剰余環上で $f=X^3$、$a=2$ とする。$h=3$ と $h=9$ について $f(a+h)-f(a)$ の消滅次数を求めてください。

<!-- solution-start -->
**詳細解答**

[移動と精度](#thm-diog28-witt-translation) より差は $3a^2h+3ah^2+h^3$ です。$h=3$ では $36+54+27=117\equiv9\pmod{27}$ なので次数2。$h=9$ では $108+486+729=1323=49\cdot27$ なので次数3です。一次微分 $3a^2=12$ 自体が3の倍数であり、入力差の次数より出力差の次数が増えます。
<!-- solution-end -->

<a id="ex-diog28-b03"></a>

### DIOG28-B03

- Level: B

法5で次数2以下の多項式 $F$ に $F(2)=D^{[1]}F(2)=0$ を課し、最高次係数が1の解を行列から求めてください。

<!-- solution-start -->
**詳細解答**

[消滅条件の係数行列](#prop-diog28-vanishing-matrix) は行 $(1,2,4)$ と $(0,1,4)$ を持ちます。$c_2=1$ なので第2行から $c_1=-4=1$、第1行から $c_0=-2-4=-6=4$。

よって $F=X^2+X+4$ は法5で $(X-2)^2$ に等しいです。直接 $F(2)=4+2+4=10=0$、$D^{[1]}F(2)=4+1=5=0$、$D^{[2]}F(2)=1$ を確認できます。
<!-- solution-end -->

<a id="ex-diog28-c01"></a>

### DIOG28-C01

- Level: C

$p=3,n=2$ とする。次数3で最高次係数が1の多項式 $F\in(\mathbb Z/9\mathbb Z)[X]$ に $F(0)=0$、$F(2)=0$、$D^{[1]}F(2)=0$ を法9で課す。

係数を求め、点2と $h=3$ に対して $F(2+h)$ を移動公式で評価し、$h=1$ の場合とも比較してください。

<!-- solution-start -->
**詳細解答**

$F=c_0+c_1X+c_2X^2+X^3$ と置きます。[消滅条件の係数行列](#prop-diog28-vanishing-matrix) より $c_0=0$ と

$$
2c_1+4c_2+8=0,\qquad
c_1+4c_2+12=0\pmod9.
$$

第2式を2倍して第1式を引くと $4c_2+16=0$。4は法9で逆元7を持つため $c_2=-16\cdot7\equiv5$。第2式から $c_1=-4\cdot5-12=-32\equiv4$。解は一意で、整数係数で $F=X(X-2)^2$ と表せます。

$D^{[2]}F(2)=c_2+3\cdot2\equiv5+6=2$、$D^{[3]}F(2)=1$。従って [Hasse微分の展開](../DIOG27/index.md#thm-diog27-hasse-rules) は

$$
F(2+h)=2h^2+h^3\quad\text{in }\mathbb Z/9\mathbb Z.
$$

$h=3$ では $h^2=9=0$ なので [移動と精度](#thm-diog28-witt-translation) で零となり、消滅次数は2です。直接 $F(5)=5\cdot3^2=45\equiv0$ です。$h=1$ なら $F(3)=2+1=3$ で消滅次数は1です。$h=1$ は3の倍数ではないため、一次までで切る移動公式の仮定を満たしません。
<!-- solution-end -->

