# CYC1 サイクル群・次元／余次元・有理同値・Chow群

[Weil因子](../../AG/AG2-07/index.md#def-ag2-07-weil-divisor)では曲線上の点を整数係数で数えました。[孤立交点の局所交叉重複度](../../AG/AG3-13/index.md#def-ag3-13-local-intersection)では同じ点に重なった交点を長さで区別しました。今度は点だけでなく曲線や曲面も整数係数で記録し、さらに「関数の零点と極の差」を零とみなす群を作ります。これにより交点の場所が動いても保存される情報を取り出せます。

この講では体 $k=\mathbb C$ 上の有限型スキームを扱い、一般の体でも変わらない構成を使います。点の計算では閉点の剰余体が $k$ であることを利用します。サイクルの積はまだ定義しません。

## 1. 次元別に幾何学的対象を記録する

[スキーム](../../AG/AG3-04/index.md#def-ag3-04-scheme)はアフィンスキームを貼り合わせた空間です。有限型とは、有限個のアフィン開集合で覆えて各座標環が $k$ 上有限生成であることです。各座標環は [有限変数多項式環のNoether性](../../AG/AG1-05/index.md#cor-ag1-05-multivariate-noether) と [商環でのNoether性の保存](../../AG/AG1-05/index.md#prop-ag1-05-quotient-localization) によりNoether環です。

被約とは局所環に非零の冪零元がないこと、整とは空でない被約かつ既約なスキームであることです。既約とは二つの真の閉集合の和に分解できないことです。アフィン開集合 $\operatorname{Spec}B$ の既約閉集合は [素点の閉包](../../AG/AG3-02/index.md#prop-ag3-02-closure) に対応する素イデアル $\mathfrak p$ の零点集合 $V(\mathfrak p)$ であり、商環 $B/\mathfrak p$ のスペクトルをその被約な閉部分スキームとします。この構造は開集合への制限と両立します。以下、このような部分スキームを整閉部分スキームと呼びます。

$\mathbb A_k^n$ は $\operatorname{Spec}k[x_1,\ldots,x_n]$、$V(g_1,\ldots,g_s)$ は各 $g_i$ が属する素イデアルの集合に、商環による閉部分スキームの構造を載せたものとします。

次元は [Krull次元](../../AG/AG1-09/index.md#def-ag1-09-krull-dimension)で測ります。整閉部分スキーム $V$ の生成点 $\eta_V$ は閉包が $V$ になる点で、アフィンチャートでは $V$ を定める素イデアルに対応します（[素イデアルの点の閉包](../../AG/AG3-02/index.md#prop-ag3-02-closure)）。整スキームの各非空アフィン開集合は稠密で、その座標環は整域なので、零イデアルに対応する点の閉包は全体になります。生成点の局所環は、[構造層の茎の計算](../../AG/AG3-02/index.md#thm-ag3-02-stalk)により整アフィンチャートの座標環の分数体です。ここで $\mathcal O_{V,\eta_V}$ は構造層の茎（生成点の局所環）、$\operatorname{Frac}(B)$ は整域 $B$ の分数体を表します。分母が零でない場所でのみ値を取る関数を、分数体の元として一つの対象にまとめます。

<a id="def-cyc1-rational-function"></a>

<!-- formal-statement-start -->
> **定義（整スキームの関数体と有理関数）**
> 整スキーム $V$ の生成点を $\eta_V$ とする。関数体を
$$
k(V)=\mathcal O_{V,\eta_V}
$$
> と定め、その元を $V$ 上の有理関数という。非空のアフィン開集合 $\operatorname{Spec}B\subset V$ では $k(V)=\operatorname{Frac}(B)$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc1-rational-function -->
**定義の確認**。 $\mathbb A^1_k=\operatorname{Spec}k[t]$ は整スキームで、生成点は零イデアルです。従ってその局所環は $k[t]$ の全非零元を分母に許す $k(t)$ となり、$1/t$ は有理関数です。$t=0$ で正則である必要はありません。開集合 $t\ne0$ の座標環 $k[t,t^{-1}]$ の分数体も $k(t)$ です。一般にも非空のアフィン開集合は生成点を含み、生成点の局所環は開集合への制限で変わらないので同じ体を与えます。
<!-- definition-example-end -->

曲面上では曲線と点は異なる次元です。両者を混ぜず、同じ次元の整閉部分スキームだけを形式的な基底にしましょう。自由Abel群とは、基底記号に整数の係数を付けた有限和全体の加法群です。直和記号 $\bigoplus$ は有限個の係数だけが非零であることを表します。純次元とは全ての既約成分の次元が等しいことです。純次元 $n$ の空間で次元 $d$ の対象を数えるとき、余次元添字は $p=n-d$ です。

<a id="def-cyc1-cycle"></a>

<!-- formal-statement-start -->
> **定義（代数的サイクルとサイクル群）**
> 有限型 $k$-スキーム $X$ と整数 $d\ge 0$ に対して、$d$ 次元の整閉部分スキーム $V\subset X$ の記号 $[V]$ を基底とする自由Abel群
$$
Z_d(X)=\bigoplus_{\dim V=d}\mathbb Z[V]
$$
> を $d$ 次元のサイクル群といい、その元を代数的サイクルという。和は有限台の整数族で、加法は基底ごとの係数の加法である。全係数が非負なら有効サイクルという。$d<0$ では $Z_d(X)=0$ とする。$X$ が純次元 $n$（全既約成分の次元が $n$）なら、余次元 $p$ の記法を $Z^p(X)=Z_{n-p}(X)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc1-cycle -->
**定義の確認**。 $X=\mathbb A^2_k$ の座標軸 $L_x=V(y)$、$L_y=V(x)$ を考えます。座標環がそれぞれ $k[x]$、$k[y]$ の整域なので、[アフィン整域の次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg)により両方とも次元1です。

平面自身は座標環 $k[x,y]$ が整域で、同じ次元定理から次元2の純次元スキームです。原点 $O=V(x,y)$ の座標環は $k[x,y]/(x,y)=k$ なので次元0です。したがって両軸と原点はいずれも整閉部分スキームであり、次元添字を余次元添字へ変換すると

$$
2[L_x]-[L_y]\in Z_1(X)=Z^1(X)
$$

であり、負の係数があるため有効ではありません。一方、

$$
3[O]\in Z_0(X)=Z^2(X)
$$

は有効です。係数を変えると同じ台でも別のサイクルになります。
<!-- definition-example-end -->

非被約な閉部分スキームをそのまま基底にしないのは、基底と重複度を分けるためです。たとえば $y^2=0$ の直線の生成点の局所環は $k(x)[y]/(y^2)$ で、$1,y$ が $k(x)$ 上の基底です。後で見る長さによる重複度ならこの厚みを $2[L_x]$ と記録できます。

## 2. 特異点でも零点と極を数える

滑らかな曲線の [位数・主因子](../../AG/AG2-07/index.md#def-ag2-07-order-principal) は局所パラメータの整数冪で定義されました。しかし特異曲線では極大イデアルが一つの局所パラメータで生成されるとは限りません。そこで分子と分母による商加群の長さの差を使います。

加群の長さ $\ell_A(M)$ を定めるため、まず $A$-加群 $M$ の組成列
$$
0=M_0\subsetneq M_1\subsetneq\cdots\subsetneq M_r=M
$$
を考えます。各商 $M_i/M_{i-1}$ が単純加群（非零で真の非零部分加群を持たない加群）であるとき、その段数 $r$ が長さです。零加群の長さは0です。有限長の場合、[短完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-short-exact)で長さが加法的です。加群の列では左の射が単射、右の射が全射、中央で左の射の像が右の射の核に等しいことを確認します。実際、部分加群の組成列と商加群の組成列の逆像をつなぐと中間の加群の組成列になります。

段数が組成列に依存しない理由も確かめます。任意の部分加群 $N\subseteq M$ に対して、各単純商に誘導される部分加群は
$$
Q_i(N)=((N\cap M_i)+M_{i-1})/M_{i-1}
$$
であり、零か単純商全体のいずれかです。$N\subseteq N'$ なら各 $Q_i$ も包含されます。全ての $Q_i$ が等しいなら $N\cap M_i=N'\cap M_i$ を $i$ の帰納法で示せます。実際、$v\in N'\cap M_i$ とすると同じ像を持つ $w\in N\cap M_i$ があり、$v-w\in N'\cap M_{i-1}=N\cap M_{i-1}$ です。従って $v\in N\cap M_i$ です。つまり真の包含では少なくとも一つの $Q_i$ が零から全体へ増えるため、任意の真の部分加群鎖の長さは $r$ 以下です。二つの組成列に互いにこの議論を適用すれば長さは等しくなります。

局所環 $(A,\mathfrak m)$ の単純加群は剰余体 $A/\mathfrak m$ と同型です。非零元で生成される単純加群は $A/I$ と書け、$I$ は極大イデアルでなければならないからです。

$A$ が $k$-代数で剰余体が $k$ なら、各単純商の $k$-次元が1なので、ベクトル空間の次元の加法性から有限長と $k$-次元は一致します。逆に有限次元の加群では真の部分加群鎖の長さが次元で抑えられるため、組成列を取れます。

一般の生成点では剰余体は $k$ より大きくなり得るので、単純商の $k$-次元を1とは数えません。

以下で使う [Noether環](../../AG/AG1-05/index.md#def-ag1-05-noetherian-ring) とはイデアルの昇鎖条件を満たす環です。[局所環](../../AG/AG1-04/index.md#def-ag1-04-local-ring) の唯一の極大イデアルを $\mathfrak m$ と書き、剰余体は $A/\mathfrak m$ です。一次元という仮定は素イデアル鎖の最大の長さが1であることを意味します。

<a id="lem-cyc1-length"></a>

<!-- formal-statement-start -->
> **補題（一次元Noether局所整域の商の長さ）**
> $(A,\mathfrak m)$ を一次元Noether局所整域とする。任意の非零元 $a\in A$ について $A/(a)$ は有限長であり、非零元 $a,b\in A$ に対し
$$
\ell_A(A/(ab))=\ell_A(A/(a))+\ell_A(A/(b))
$$
> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

分子が零でなければ商の台は閉点だけに集中します。極大イデアルの冪で商を刻み、有限長を示した後、乗法による短完全列を作ります。

<!-- proof-start -->
### 証明

$a$ が単元なら商は零加群です。そうでない場合、$(a)$ を含む素イデアルは零イデアルではありません。一次元の局所整域ではそのような素イデアルは $\mathfrak m$ だけなので $\sqrt{(a)}=\mathfrak m$ です。

[Noether環のイデアルの有限生成性](../../AG/AG1-05/index.md#prop-ag1-05-acc-finite-generation)から $\mathfrak m=(u_1,\ldots,u_s)$ と有限生成です。各 $u_i$ について $u_i^{N_i}\in(a)$ となる正整数 $N_i$ を取ります。

$$
N=1+\sum_{i=1}^s(N_i-1)
$$

とすれば次数 $N$ の各生成元の積は少なくとも一つの $u_i^{N_i}$ を含み、$\mathfrak m^N\subset(a)$ です。$M=A/(a)$ に対して $\mathfrak m^N M=0$ となります。有限個の商 $\mathfrak m^jM/\mathfrak m^{j+1}M$ は有限生成で $\mathfrak m$ によって零化されるため、剰余体上有限次元です。各商の基底から組成列を取り、その逆像をつなぐことで $M$ は有限長になります。

次に

$$
0\longrightarrow A/(a)\xrightarrow{\cdot b} A/(ab)
\longrightarrow A/(b)\longrightarrow0
$$

を考えます。乗法写像は

$$
u+(a)\longmapsto bu+(ab)
$$

です。代表を $u+av$ に替えると像の差は $abv$ なので、写像は定義できます。単射性は次の計算で確認できます。

$$
bu=abv\ \Longrightarrow\ b(u-av)=0\ \Longrightarrow\ u=av.
$$

最後の含意では $b\ne0$ と整域性を使いました。右の自然な剰余写像は全射で、核 $(b)/(ab)$ は乗法写像の像です。従って [短完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-short-exact) であり、上で示した長さの加法性が成立します。
<!-- proof-end -->

この証明は [直線に沿った交叉重複度の加法性](../../AG/AG3-13/index.md#prop-ag3-13-line-additivity) と同じ乗法の機構を、局所環が主イデアル整域でなくても使える形にしたものです。

[商の長さの補題](#lem-cyc1-length)により、非零分子・分母で割った商はいずれも有限長です。この差を零点の重複度から極の重複度を引いた量と考えます。

<a id="def-cyc1-length-order"></a>

<!-- formal-statement-start -->
> **定義（長さによる位数）**
> 一次元Noether局所整域 $A$ の分数体の非零元 $f=a/b$（$a,b\in A\setminus\{0\}$）に対して
$$
\operatorname{ord}_A(f)=\ell_A(A/(a))-\ell_A(A/(b))
$$
> と定める。
<!-- formal-statement-end -->

<a id="prop-cyc1-order-additivity"></a>

<!-- formal-statement-start -->
> **命題（長さによる位数の代表独立性と加法性）**
> 一次元Noether局所整域 $A$ について長さによる位数は分数表示に依存せず、非零分数 $f,g$ に対して
$$
\operatorname{ord}_A(fg)=\operatorname{ord}_A(f)+\operatorname{ord}_A(g)
$$
> が成立する。単元の位数は零である。極大イデアルが $t$ で生成され、$f=t^m u$（$m\in\mathbb Z$、$u$ は単元）と書ける場合、その位数は $m$ である。
<!-- formal-statement-end -->

### 証明の見取り図

分数の等号を交差積の等号に変え、長さの加法性を使えば表示の違いが消えます。

<!-- proof-start -->
### 証明

$a/b=c/d$ なら $ad=bc$ です。[商の長さの補題](#lem-cyc1-length)を使って

$$
\ell_A(A/(a))+\ell_A(A/(d))
=\ell_A(A/(b))+\ell_A(A/(c))
$$

を得ます。移項すると二つの分数表示の位数は等しくなります。$f=a/b$、$g=c/d$ とすれば $fg=ac/bd$ です。同じ補題と [位数の定義](#def-cyc1-length-order) により
$$
\begin{gathered}
\operatorname{ord}_A(fg)=\ell_A(A/(ac))-\ell_A(A/(bd))\\
=\ell_A(A/(a))+\ell_A(A/(c))-\ell_A(A/(b))-\ell_A(A/(d))\\
=\operatorname{ord}_A(f)+\operatorname{ord}_A(g).
\end{gathered}
$$

単元による商は零で長さも零です。$A/(t)$ は剰余体で長さ1ですから、加法性を繰り返して $t^m$ の位数は $m$ となります。負の指数の場合は $1=t^m t^{-m}$ の位数が零であることを用います。
<!-- proof-end -->

<!-- definition-example-start: def-cyc1-length-order -->
**定義の確認**（尖点）。 $W=V(y^2-x^3)\subset\mathbb A^2$ とします。$x=t^2,y=t^3$ の代入は座標環を $k[t^2,t^3]$ と同一視します。

実際、関係 $y^2=x^3$ により任意の多項式を次の形に簡約できます。

$$
p(x)+yq(x)\longmapsto p(t^2)+t^3q(t^2).
$$

代入後の偶数冪と奇数冪が重ならないため、この表示の像が零なら両多項式が零です。従って代入の核は $(y^2-x^3)$ で、座標環は整域です。

関数体は $t=y/x$ を含む $k(t)$ です。次元は [アフィン整域の次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg)から1です。

原点の局所環を $A=k[t^2,t^3]_{(t^2,t^3)}$ とします。これは一次元Noether局所整域です。実際、座標環は有限生成 $k$-代数の整域であり、[多項式環のNoether性](../../AG/AG1-05/index.md#cor-ag1-05-multivariate-noether) と [商・局所化でのNoether性の保存](../../AG/AG1-05/index.md#prop-ag1-05-quotient-localization) が使えます。零イデアルと原点の極大イデアルの真の包含があり、座標環の次元は1なので局所化の次元も1です。$y/x$ の分子・分母で割った商を求めるには、まず関係式 $y^2-x^3=0$ に $x=0$ または $y=0$ を加え、原点で消えない元を分母に許します。従って

$$
A/(x)\simeq k[y]_{(y)}/(y^2),\qquad
A/(y)\simeq k[x]_{(x)}/(x^3).
$$

それぞれの商では $y^2=0$ または $x^3=0$ です。定数項 $c$ が非零の分母は $c(1+h)$（$h$ は冪零元）と書け、逆元は有限幾何級数

$$
c^{-1}\sum_{j=0}^{m-1}(-h)^j\qquad(h^m=0)
$$

です。したがって局所化は商のベクトル空間を変えません。それぞれ $1,y$ と $1,x,x^2$ が基底であり、剰余体は $k$ なので長さは2と3です。従って $\operatorname{ord}_A(y/x)=3-2=1$ です。$t$ 自体は $A$ に属しません。もし $t=p(t^2,t^3)/q(t^2,t^3)$ で $q(0)\ne0$ なら $tq=p$ の一次係数は左で非零、右で零となるからです。

さらに極大イデアル $\mathfrak m=(x,y)A$ は一元生成できません。その二乗

$$
\mathfrak m^2=(x^2,xy,y^2)A
$$

の元は $t$ の次数4未満の項を持ちません（分母の定数項は非零です）。従って $x=t^2,y=t^3$ の類は $\mathfrak m/\mathfrak m^2$ で $k$-線形独立で、生成元でもあります。従って

$$
\dim_k(\mathfrak m/\mathfrak m^2)=2.
$$

もし $\mathfrak m=(u)$ ならこの商は $u$ の類一つで $A/\mathfrak m=k$ 上生成され、次元は高々1となって矛盾します。この例では [局所パラメータ](../../AG/AG2-07/index.md#def-ag2-07-local-parameter) が存在しませんが、長さの差なら位数を計算できます。
<!-- definition-example-end -->

## 3. 主因子から有理同値へ

$(d+1)$ 次元の整閉部分スキーム $W$ の中で $d$ 次元の整閉部分スキーム $V$ を取ります。

生成点 $\eta_V$ を含む整アフィンチャート $\operatorname{Spec} B$ で、$V$ は非零素イデアル $\mathfrak p$ に対応します。局所環は [構造層の茎の計算](../../AG/AG3-02/index.md#thm-ag3-02-stalk) により $B_{\mathfrak p}$ です。

[アフィン整域の次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg)から非空アフィンチャートの次元は関数体の超越次数に等しいです。整スキームの次元はチャートの次元の最大値です。実際、既約閉集合の任意の鎖は最小の集合と交わるチャートに制限しても各包含が真のままです（非空開集合は既約集合で稠密）。逆にチャート内の鎖は閉包を取ると元の鎖に制限し直せます。

従って

$$
\dim B=d+1,\qquad \dim B/\mathfrak p=d.
$$

もし $(0)\subsetneq\mathfrak q\subsetneq\mathfrak p$ があれば、$\mathfrak p$ の上の長さ $d$ の鎖を連結して長さ $d+2$ の鎖ができ、次元に矛盾します。従って $B_{\mathfrak p}$ は一次元です。[Noether性の保存](../../AG/AG1-05/index.md#prop-ag1-05-quotient-localization)によりNoether局所整域です。

さらに $\operatorname{Frac}(B_{\mathfrak p})=\operatorname{Frac}(B)=k(W)$ です。前者の分数を通分すれば後者に入り、$B$ の非零元は $B_{\mathfrak p}$ の分数体で全て逆元を持つので逆の包含も成り立ちます。$k(W)^\times$ は関数体の非零元全体（乗法群）です。この局所環で有理関数の [長さによる位数](#def-cyc1-length-order) を測れば、$W$ に沿う零点・極を $X$ の $d$ 次元サイクルとして記録できます。

<a id="def-cyc1-cycle-divisor"></a>

<!-- formal-statement-start -->
> **定義（整部分スキーム上の関数の因子）**
> 有限型 $k$-スキーム $X$ の整閉部分スキーム $W$ を次元 $d+1$ とし、$f\in k(W)^\times$ とする。$W$ 内の $d$ 次元整閉部分スキーム $V$ の生成点を $\eta_V$ として
$$
\operatorname{div}_W(f)
=\sum_{\dim V=d,\ V\subset W}
\operatorname{ord}_{\mathcal O_{W,\eta_V}}(f)[V]
$$
> と定め、$X$ のサイクル群 $Z_d(X)$ の元とみなす。
<!-- formal-statement-end -->

<a id="prop-cyc1-divisor-finite"></a>

<!-- formal-statement-start -->
> **命題（因子の有限性と加法性）**
> 有限型スキームの整閉部分スキーム $W$ 上で非零有理関数 $f$ の因子は有限台であり、任意の非零有理関数 $f,g$ に対して
$$
\operatorname{div}_W(fg)=\operatorname{div}_W(f)+\operatorname{div}_W(g)
$$
> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

各アフィンチャートで分子と分母がともに単元の場所を除き、残った閉集合の有限個の既約成分だけを調べます。

<!-- proof-start -->
### 証明

$W$ を有限個のアフィンチャートで覆います。各非空チャートで $f=a/b$ と書きます。$\eta_V$ が $a,b$ の零点集合に属さないなら局所環で両者は単元なので位数は零です。$ab\ne0$ だから $V(ab)$ は整チャートの真の閉集合です。各チャートの環は有限生成 $k$-代数なので [多項式環のNoether性](../../AG/AG1-05/index.md#cor-ag1-05-multivariate-noether) と [商環でのNoether性の保存](../../AG/AG1-05/index.md#prop-ag1-05-quotient-localization) によりNoether環です。素スペクトルの閉集合の降鎖は対応する根基イデアルの昇鎖なので停止します。このようなNoether空間の閉集合は有限個の既約成分に分解できます。これは分解不能な反例があると仮定して降下列条件により極小の反例を選ぶと、それを二つの真の閉集合に分解でき矛盾することから分かります。

ここで $V(ab)$ は元 $ab$ の零点集合であり、部分スキームを表す文字 $V$ とは区別します。真の既約閉集合の次元はチャートの次元 $d+1$ より小さいです。

次元 $d$ の $V$ のチャート内部分が $V(ab)$ に含まれるなら、有限個の既約成分のどれかに含まれます。真に含まれるなら次元 $d$ の鎖にその成分を加えて長さ $d+1$ の鎖となり、成分が真の閉集合であることに矛盾します。従ってそれ自身が既約成分です。

さらに、そのチャート内部分から $W$ における閉包を取ると $V$ が一意に戻ります。従って各チャートで候補は有限個、チャートの個数も有限です。

加法性は [位数の加法性](#prop-cyc1-order-additivity) を各生成点に適用し、有限和の係数ごとに比較すれば従います。
<!-- proof-end -->

<!-- definition-example-start: def-cyc1-cycle-divisor -->
**定義の確認**。 $X=\mathbb A^2_k$、$W=X$、$f=x^2/y$ とします。[長さによる位数の代表独立性と加法性](#prop-cyc1-order-additivity) の局所パラメータの場合を使って各係数を求めます。

$V(x)$ の生成点では $y$ が単元で極大イデアルは $x$ で生成されるため位数2です。$V(y)$ の生成点では $x$ が単元、極大イデアルは $y$ で生成されるため位数は $-1$ です。

高さ1とは局所化の次元が1であることです。他の高さ1の素イデアル $\mathfrak p$ が $x$ を含むなら

$$
(0)\subsetneq(x)\subsetneq\mathfrak p
$$

という鎖ができて矛盾します（$(x)$ は商環が $k[y]$ であるため素イデアル）。$y$ についても同じ理由で含まれません。従って他の生成点では両者が単元であり、位数は零です。従って
$$
\operatorname{div}_X(x^2/y)=2[V(x)]-[V(y)].
$$
<!-- definition-example-end -->

因子を差として消すには、因子全体が生成する部分群を取り、その部分群だけ異なるサイクルを同じ類とみなす商群を作ります。点の移動を許す関係を作るには、$X$ 全体の関数だけでなく、その中の全ての $(d+1)$ 次元整閉部分スキーム上の関数を使います。例えば曲面上の点を動かすには曲面内の曲線上の関数を使います。

<a id="def-cyc1-rational-equivalence"></a>

<!-- formal-statement-start -->
> **定義（有理同値とChow群）**
> 有限型 $k$-スキーム $X$ と $d\ge0$ について、全ての $(d+1)$ 次元整閉部分スキーム $W\subset X$ および $f\in k(W)^\times$ に対する $\operatorname{div}_W(f)$ が生成する部分群を $R_d(X)\subset Z_d(X)$ とする。
> $\alpha,\beta\in Z_d(X)$ が有理同値であるとは $\alpha-\beta\in R_d(X)$ であることをいう。
> $d$ 次元のChow群は
$$
CH_d(X)=Z_d(X)/R_d(X)
$$
> である。純次元 $n$ の $X$ では $CH^p(X)=CH_{n-p}(X)$ と書く。
<!-- formal-statement-end -->

部分群は有限個の因子の整数係数の和全体です。[因子の加法性](#prop-cyc1-divisor-finite)により同じ $W$ の複数の項は関数の積（負係数には逆数）でまとめられます。零が部分群に属するので反射性、負元を取れるので対称性、和に閉じているので推移性が成立します。以後、点 $P$ の基底記号 $[P]$ と、それがChow群へ写った類を区別する必要があるとき、後者を $\overline{[P]}$ と書きます。サイクルの加法も代表の取り方に依存しません。実際、二つの代表をそれぞれ $R_d(X)$ の元だけ変えると和の変化もその部分群に属します。

<!-- definition-example-start: def-cyc1-rational-equivalence -->
**定義の確認**。 $X=\mathbb A^2$ の直線 $W=V(y)$ を考えます。座標環は $k[x,y]/(y)=k[x]$ なので整域であり、次元は1です。

$W$ 上の関数 $x/(x-1)$ の位数を求めます。[長さによる位数の代表独立性と加法性](#prop-cyc1-order-additivity) の局所パラメータの場合が使えます。$x=0$ の点 $P$ では位数1、$x=1$ の点 $Q$ では位数 $-1$、他の点では位数0です。従って

$$
\operatorname{div}_W(x/(x-1))=[P]-[Q].
$$

この差は $R_0(X)$ の元なので、異なる点も $CH_0(X)$ では同じ類になります。ここでは $W$ が $X$ 内の一次元整閉部分スキームであるという条件が効いています。
<!-- definition-example-end -->

## 4. アフィン直線と射影直線の計算

同じ座標 $t$ でも、無限遠点を含むかによって因子に現れる極が違います。[貼り合わせによる射影直線](../../AG/AG3-04/index.md#def-ag3-04-projective-line)のもう一方の座標を $s=1/t$ とし、$s=0$ の点を $\infty$ と書きます。

有限点 $t=a$ の基底記号を $[a]$ と略記します。零次元サイクル $\alpha=\sum_P n_P[P]$ の次数を係数和

$$
\deg(\alpha)=\sum_P n_P
$$

と定めます（ここでは閉点の剰余体が $k$ である場合です）。

<a id="thm-cyc1-line-chow"></a>

<!-- formal-statement-start -->
> **定理（アフィン直線と射影直線の零次元Chow群）**
> 代数閉体 $k$ 上で
$$
CH_0(\mathbb A^1_k)=0,\qquad
CH_0(\mathbb P^1_k)\simeq\mathbb Z.
$$
> 後者の同型はサイクルの係数の和を取る次数写像による。射影直線の任意の閉点の類は $CH_0(\mathbb P^1_k)$ の生成元である。
<!-- formal-statement-end -->

### 証明の見取り図

アフィン直線では各点を一つの関数の零点だけで消せます。射影直線では無限遠の極が必ず補いに現れ、次数が保存されます。

<!-- proof-start -->
### 証明

$k[t]$ の極大イデアルは既約多項式で生成され、$k$ は代数閉体なので既約多項式は一次です。従って有限閉点は全て $t=a$ の形です。局所環 $k[t]_{(t-a)}$ の極大イデアルは $t-a$ で生成されるので [長さによる位数の代表独立性と加法性](#prop-cyc1-order-additivity) により $\operatorname{ord}_a(t-a)=1$ です。他の有限点で $t-a$ は単元です。

$$
\operatorname{div}_{\mathbb A^1}(t-a)=[a].
$$

従って $Z_0(\mathbb A^1)$ の各基底が $R_0(\mathbb A^1)$ に入るので商群は零です。

射影直線では無限遠点の局所環 $k[s]_{(s)}$ で

$$
t-a=s^{-1}(1-as).
$$

$1-as$ は単元なので位数は $-1$ です。従って

$$
\operatorname{div}_{\mathbb P^1}(t-a)=[a]-[\infty].
$$

任意の非零有理関数は、分子と分母を $k[t]$ で因数分解して

$$
f=c\prod_{a\in F}(t-a)^{m_a}
$$

と書けます。ここで $F$ は有限集合、$c\ne0$、$m_a\in\mathbb Z$ です。[因子の加法性](#prop-cyc1-divisor-finite)によって

$$
\operatorname{div}_{\mathbb P^1}(f)
=\sum_{a\in F}m_a[a]-\left(\sum_{a\in F}m_a\right)[\infty].
$$

係数和は零です。射影直線の一次元整閉部分スキームは全体だけなので $R_0$ はこの形の因子で生成されます。次数は [有理同値とChow群](#def-cyc1-rational-equivalence) により商に降ります。実際、代表が $R_0$ の元だけ変わっても係数和は変わりません。$[\infty]$ の類を1に送るので全射です。

逆に任意のサイクル $\alpha=\sum_a n_a[a]+n_\infty[\infty]$ から $\deg(\alpha)[\infty]$ を引くと

$$
\alpha-\deg(\alpha)[\infty]
=\sum_a n_a([a]-[\infty])
=\operatorname{div}_{\mathbb P^1}\left(\prod_a(t-a)^{n_a}\right).
$$

従って次数零のサイクルはすべて $R_0$ に入り、次数による写像は単射でもあります。これで同型が得られました。任意の有限点 $[a]$ も $[\infty]$ との差が主因子なので同じ類となり、生成元です。
<!-- proof-end -->

例えば $\mathbb P^1$ の二点差 $[a]-[b]$ は $(t-a)/(t-b)$ の因子です。一方 $[a]$ 単独は次数1なので零と有理同値ではありません。アフィン直線では無限遠の極が存在しないため、この次数保存は壊れます。これは有理同値の定義が変わったのではなく、因子を作る空間が変わった結果です。

## 5. 演習

以下の体は $k=\mathbb C$ とします。

### A1. サイクルの係数と次元

$\mathbb A^3$ の平面 $H=V(z)$、直線 $L=V(y,z)$、原点 $O$ について、$2[H]$、$-[L]$、$3[O]$ の次元添字・余次元添字・有効性を答えよ。

- Level: A
- ID: CYC1-A1

<!-- solution-start -->
### 詳細解答

座標環は順に $k[x,y]$、$k[x]$、$k$ です。[次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg)から次元は2、1、0です。[代数的サイクルとサイクル群](#def-cyc1-cycle)により順に $Z_2=Z^1$、$Z_1=Z^2$、$Z_0=Z^3$ の元です。第一と第三は係数が正なので有効、第二は負なので有効ではありません。
<!-- solution-end -->

### A2. 局所商の長さ

$A=k[t]_{(t)}$ について $\ell_A(A/(t^4))$ と $\operatorname{ord}_A(t^4/t^7)$ を求めよ。

- Level: A
- ID: CYC1-A2

<!-- solution-start -->
### 詳細解答

$t^4=0$ の商では定数項非零の分母を $c(1+h)$ と書くと $h^4=0$ なので、逆元は $c^{-1}(1-h+h^2-h^3)$ です。従って商は $k[t]/(t^4)$ と同じベクトル空間になります。$1,t,t^2,t^3$ が基底で、剰余体は $k$ なので長さ4です。同じ理由で $A/(t^7)$ の基底は $1,t,\ldots,t^6$ で長さ7です。[長さによる位数](#def-cyc1-length-order)から
$$
\operatorname{ord}_A(t^4/t^7)=4-7=-3.
$$
<!-- solution-end -->

### A3. 射影直線の因子

$\mathbb P^1$ 上で $f=(t-2)^3/(t+1)$ の因子を求めよ。

- Level: A
- ID: CYC1-A3

<!-- solution-start -->
### 詳細解答

[長さによる位数の代表独立性と加法性](#prop-cyc1-order-additivity) により、$t=2$ では分母は単元、分子は局所パラメータの三乗なので位数3です。$t=-1$ では分子は単元で位数 $-1$ です。無限遠では
$$
f=s^{-2}(1-2s)^3/(1+s)
$$
となり、最後の二因子は単元なので位数 $-2$ です。他の有限点では両者が単元です。よって [因子の定義](#def-cyc1-cycle-divisor)から
$$
\operatorname{div}(f)=3[2]-[-1]-2[\infty].
$$
係数和は $3-1-2=0$ です。
<!-- solution-end -->

### A4. 有理同値の判定

射影直線のサイクル $D=2[0]-[1]+[\infty]$、$E=2[3]$、$F=[3]$ について、$D$ と有理同値なものを判定せよ。

- Level: A
- ID: CYC1-A4

<!-- solution-start -->
### 詳細解答

次数は $\deg D=2-1+1=2$、$\deg E=2$、$\deg F=1$ です。[アフィン直線と射影直線の零次元Chow群](#thm-cyc1-line-chow)により $D$ と $E$ は有理同値、$F$ は有理同値ではありません。前者を関数で直接確認すると
$$
g=\frac{t^2}{(t-1)(t-3)^2}
$$
の有限点 $0,1,3$ における位数は [長さによる位数の代表独立性と加法性](#prop-cyc1-order-additivity) により順に $2,-1,-2$ です。無限遠では $s=1/t$ を代入すると
$$
g=\frac{s}{(1-s)(1-3s)^2}.
$$
分母は $s=0$ で単元なので位数は1です。他の有限点では分子・分母とも単元で位数は零です。従って $\operatorname{div}(g)=D-E$ です。
<!-- solution-end -->

### B1. 一般の分数表示を比較する

一次元Noether局所整域 $A$ の非零元 $a,b,c$ について $a/b=(ac)/(bc)$ とする。長さによる位数が同じであることを短完全列を用いて証明せよ。

- Level: B
- ID: CYC1-B1

<!-- solution-start -->
### 詳細解答

$a,b,c$ は全て非零とします。[商の長さの補題](#lem-cyc1-length)の短完全列を $a,c$ と $b,c$ に適用します。例えば $A/(a)\to A/(ac)$ は $c$ 倍で、整域性で単射、商は $A/(c)$ です。従って
$$
\ell_A(A/(ac))=\ell_A(A/(a))+\ell_A(A/(c)).
$$
同様に $a$ を $b$ に替えると
$$
\ell_A(A/(bc))=\ell_A(A/(b))+\ell_A(A/(c)).
$$
二式の差で共通の長さが消えるため、二つの分数の位数は等しくなります。$c$ が単元でも商の長さが零なので同じ式が使えます。
<!-- solution-end -->

### B2. 曲面上の点を動かす

$\mathbb A^2$ の点 $P=(1,2)$ と $Q=(3,5)$ の差が有理同値で零となることを、両点を含む整閉曲線と有理関数を明示して証明せよ。

- Level: B
- ID: CYC1-B2

<!-- solution-start -->
### 詳細解答

二点を結ぶ直線は傾き $(5-2)/(3-1)=3/2$ なので $W=V(2y-3x-1)$ です。座標環 $k[x,y]/(2y-3x-1)$ は $y=(3x+1)/2$ を代入して $k[x]$ と同型です。逆写像は $x$ をその剰余類に送る写像で、関係式により両合成は恒等です。従って整域であり、[次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg) により次元1です。$x$ を座標とすると $P,Q$ は $x=1,3$ に対応します。
$$
f=\frac{x-1}{x-3}\in k(W)^\times.
$$
[長さによる位数の代表独立性と加法性](#prop-cyc1-order-additivity) により、$P$ では分母が $-2$ で単元、局所パラメータ $x-1$ の位数1、$Q$ では分子が2で単元、局所パラメータ $x-3$ の逆数の位数 $-1$ です。他の点では両方が単元です。従って [有理同値の定義](#def-cyc1-rational-equivalence) により $[P]-[Q]=\operatorname{div}_W(f)$ は $R_0(\mathbb A^2)$ に属します。
<!-- solution-end -->

### B3. 尖点の重複度

$A=k[x,y]_{(x,y)}/(y^2-x^3)$ の分数体で $f=y^2/x$ の位数を求め、$f=x^2$ という別表示でも確認せよ。

- Level: B
- ID: CYC1-B3

<!-- solution-start -->
### 詳細解答

[尖点における長さによる位数の例](#def-cyc1-length-order)から $A/(y)$ の長さは3、$A/(x)$ の長さは2です。[商の長さの補題](#lem-cyc1-length)より

$$
\ell_A(A/(y^2))=3+3=6.
$$

従って [長さによる位数](#def-cyc1-length-order) は

$$
\operatorname{ord}_A(y^2/x)=6-2=4
$$

です。
一方、整域で $x\ne0$ なので、関係 $y^2=x^3$ を $x$ で割ると

$$
f=x^2
$$

です。分母1の商の長さは0で、[商の長さの補題](#lem-cyc1-length) により $A/(x^2)$ の長さは $A/(x)$ の長さの2倍なので、

$$
\operatorname{ord}_A(x^2)=2+2=4.
$$

従って別表示でも位数4となります。
<!-- solution-end -->

### C1. 無限遠点を取り除くと何が消えるか

$U=\mathbb P^1\setminus\{\infty\}\simeq\mathbb A^1$ とする。サイクルの制限を $\rho:Z_0(\mathbb P^1)\to Z_0(U)$ とし、$\rho([a])=[a]$（有限点）、$\rho([\infty])=0$ を基底上で定め、整数係数で加法的に延長する。

1. 任意の非零有理関数 $f$ について、射影直線の因子を制限すると $U$ 上の因子になることを示せ。
2. $\rho$ がChow群の準同型を誘導し、その核が $[\infty]$ の類で生成されることを示せ。
3. $\mathbb P^1$ 上の次数写像が $U$ 上の係数和を取る写像へ降りない理由を説明せよ。

- Level: C
- ID: CYC1-C1

<!-- solution-start -->
### 詳細解答

[開部分スキーム](../../AG/AG3-04/index.md#prop-ag3-04-open-subscheme) の構造層は制限なので、有限点の局所環は $U$ に移っても変わりません。従って [長さによる位数](#def-cyc1-length-order) の各有限点の係数は同じであり、無限遠点だけが消えます。すなわち
$$
\rho(\operatorname{div}_{\mathbb P^1}(f))
=\operatorname{div}_{U}(f).
$$
両曲線とも一次元整閉部分スキームは全体だけなので $\rho(R_0(\mathbb P^1))\subset R_0(U)$ です。従って [有理同値とChow群](#def-cyc1-rational-equivalence) により、代表の差が $R_0$ に属するとき制限の差も $R_0$ に属し、準同型 $\bar\rho:CH_0(\mathbb P^1)\to CH_0(U)$ が誘導されます。

[アフィン直線と射影直線の零次元Chow群](#thm-cyc1-line-chow)から $CH_0(U)=0$ なので誘導写像の核は $CH_0(\mathbb P^1)$ 全体です。その定理の証明で任意のサイクルの類は $\deg(D)[\infty]$ に等しいことを確認したので、核は $[\infty]$ の類が生成する無限巡回群です。

最後に $U$ では $\operatorname{div}_{U}(t)=[0]$ が有理同値で零ですが係数和は1です。従って係数和は有理同値で不変ではありません。射影直線では $\operatorname{div}_{\mathbb P^1}(t)=[0]-[\infty]$ で係数和が零になる点と対照的です。
<!-- solution-end -->

## 6. 次講への接続

この講では、幾何学的な部分空間の整数係数の和から、関数の因子が作る関係を割ってChow群を得ました。次は余次元1のChow群がどの条件で線束のPicard群と一致するかを扱います。特異点でも長さで因子を作れますが、局所方程式で因子を表せるとは限らないことが接続の核心です。

参考：William Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, Chapter 1, §§1.1–1.3（cycles、divisors、rational equivalence）。本講の長さの計算と直線の群の計算は上で証明した。
