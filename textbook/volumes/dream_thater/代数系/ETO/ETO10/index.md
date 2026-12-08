# ETO10 Lefschetz跡公式と点数の導出

有限体上の方程式を一つずつ解いて点数を数えることはできます。しかし拡大次数 $m$ が大きくなると、候補は急増します。前講で扱った対角線と双対性を使うと、この点数を有限個の行列の冪の跡から得られます。本講ではさらに、無限個の点数を一つの有理関数へまとめます。

$k=\mathbb F_q$（$q$ は素数冪）、$K=\bar k$（代数閉包）、$\ell\nmid q$ を素数、$L=\mathbb Q_\ell$ とします。$X$ は $k$ 上の多様体、$\bar X=X_K$ は $K$ への基底変換です。$\#S$ は有限集合 $S$ の要素数を表します。

## 1. 固定点から交代和へ

[有限体上のFrobenius射](../ETO7/index.md#def-eto7-scheme-frobenius) の $K$ への基底変換を $F$ とします。座標を $q$ 乗する射です。[Frobeniusの固定点と有理点](../ETO7/index.md#thm-eto7-rational-fixed) によると $F^m$ の幾何的固定点は $X(\mathbb F_{q^m})$ です。その個数を $N_m$ とします。

一方、[l進エタールコホモロジー](../ETO8/index.md#def-eto8-adic-cohomology) を考えます。滑らかな幾何的連結射影多様体では [エタールPoincaré双対性](../ETO9/index.md#thm-eto9-duality) により各群は有限次元です。

次数 $i$ の空間とその次元を

$$
V_i=H^i(\bar X,L),\qquad b_i=\dim_L V_i
$$

と置きます。引き戻し $F^*:V_i\to V_i$ の行列を、各空間の固定した基底に関して $A_i$ とします。これは $b_i\times b_i$ 行列です。

[Frobenius射の引き戻しと幾何Galois作用](../ETO7/index.md#thm-eto7-geometric-action) の有限係数版を互換な逆極限、係数拡大に移すと、これは幾何 Frobenius の作用と一致します。引き戻しの合成則から $F^m$ の作用は $A_i^m$ です。

線形写像の跡 $\operatorname{tr}$ は行列の対角成分の和であり、基底に依存しません。例えば有限集合の関数空間で置換が基底を入れ替えると、対角成分は固定された基底で1、その他で0です。従って跡は固定点数です。正次元の場合は各次数の跡を交代符号で加えます。

<a id="thm-eto10-trace"></a>

<!-- formal-statement-start -->
> **定理（有限体上のLefschetz跡公式）**
>
> $X$ を $\mathbb F_q$ 上の滑らかな幾何的連結射影多様体、$d=\dim X$、$\ell\nmid q$ を素数とする。$\bar X=X_{\overline{\mathbb F_q}}$ とし、$A_i$ を $H^i(\bar X,\mathbb Q_\ell)$ 上の幾何 Frobenius の作用とする。任意の整数 $m\ge1$ について

$$
\# X(\mathbb F_{q^m})
=\sum_{i=0}^{2d}(-1)^i\operatorname{tr}(A_i^m).
$$
<!-- formal-statement-end -->

これは Milne, [Lectures on Etale Cohomology](https://www.jmilne.org/math/CourseNotes/lec.html), v2.21 (2013), 定理25.1および命題27.3を引用したものです。ここで適用する体は $\mathbb F_{q^m}$ で、幾何 Frobenius は [有限体拡大でのFrobeniusの冪](../ETO7/index.md#prop-eto7-extension-power) により元の作用の $m$ 乗です。

### なぜ奇数次に負号が付くか

写像 $f=F^m$ のグラフ $\Gamma_f$ は $x\mapsto(x,f(x))$ の像です。グラフと対角線の交点は固定点です。接空間上で $df=0$（標数 $p$ において $q^m$ 乗の微分が零）なので、グラフの接空間は $(v,0)$、対角線の接空間は $(w,w)$ の形です。両者の共通部分は零で、次元の和は $2d$ です。したがって横断的に交わり、各固定点の交叉の重複度は1です。

ここで $\Delta$ は対角線、$\iota_f:\bar X\to\bar X\times\bar X$ はグラフへの埋め込みです。$\operatorname{cl}$ は [エタールサイクル類写像](../ETO9/index.md#thm-eto9-cycle)、$\operatorname{Tr}$ は [エタールPoincaré双対性](../ETO9/index.md#thm-eto9-duality) の最高次のトレース写像で、行列の跡 $\operatorname{tr}$ とは区別します。

$e_{ia}$（$1\le a\le b_i$）を $V_i$ の基底とし、$f_{ia}$ を補次数 $2d-i$、ねじり $d$ の双対基底とします。すなわち $\operatorname{Tr}_{\bar X}(e_{ia}\cup f_{ib})=\delta_{ab}$ です。ここで $\delta_{ab}$ は $a=b$ のとき1、そうでなければ0です。

[エタールKünneth公式](../ETO9/index.md#thm-eto9-kunneth) の外積は、二つの射影 $p_1,p_2$ を用いて $u\boxtimes v=p_1^*u\cup p_2^*v$ と表されます。$p_1\circ\iota_f=\operatorname{id}$、$p_2\circ\iota_f=f$ なので、[エタールcup積の基本性質](../ETO9/index.md#thm-eto9-cup) により

$$
\iota_f^*(f_{ia}\boxtimes e_{ia})=f_{ia}\cup f^*e_{ia}.
$$

[サイクル類とトレースの評価公式](../ETO9/index.md#thm-eto9-cycle-evaluation) をグラフの埋め込みに、[エタール対角類の双対基底展開](../ETO9/index.md#prop-eto9-diagonal) を対角線に適用すると、

$$
\begin{aligned}
N_m
&=\operatorname{Tr}_{\bar X\times\bar X}
   (\operatorname{cl}(\Gamma_f)\cup\operatorname{cl}(\Delta))\\
&=\sum_{i,a}\operatorname{Tr}_{\bar X}(f_{ia}\cup f^*e_{ia}).
\end{aligned}
$$

積の空間の次元は $2d$ で、両サイクル類の積は次数 $4d$、ねじり $2d$ の最高次の類です。最初の等号は [エタールサイクル類写像](../ETO9/index.md#thm-eto9-cycle) の横断交叉と点の評価によります。

行列の成分を $(A_i^m)_{ba}$ とすれば $f^*e_{ia}=\sum_b(A_i^m)_{ba}e_{ib}$ です。[エタールcup積の基本性質](../ETO9/index.md#thm-eto9-cup) で順序を交換すると $(-1)^{i(2d-i)}=(-1)^i$ が付きます。従って、双対基底の評価条件を使うと

$$
\begin{aligned}
\operatorname{Tr}_{\bar X}(f_{ia}\cup f^*e_{ia})
&=(-1)^i\sum_b(A_i^m)_{ba}\delta_{ba}\\
&=(-1)^i(A_i^m)_{aa}.
\end{aligned}
$$

足し合わせると跡公式の右辺になります。一般の交叉理論や跡公式の構成は引用の範囲とし、ここでは先行講の定理からこの横断的な場合の符号を再構成しました。

<a id="ref-eto10-compact-trace"></a>

固有でない滑らかな準射影多様体では、一般の Grothendieck–Lefschetz 跡公式（SGA 4½, Rapport, formule des traces）の定数係数版で普通の群を [エタール固有支持コホモロジー](../ETO9/index.md#def-eto9-compact) に取り替えます。例えば $\mathbb A^1_k$ では [アフィン直線の計算](../ETO9/index.md#ref-eto9-localization) より $H_c^2=L(-1)$ のみが非零です。幾何 Frobenius は [有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) により $q$ 倍なので跡は $q^m$ です。普通の群は次数0の $L$ だけで、誤って使うと1になります。固有性を外すと支持の条件が必要です。

## 2. 点数を一つの級数にまとめる

点数列を記録するために変数 $t$ を導入します。標数0の体 $M$ に対して $M[[t]]$ は係数が $M$ に属する形式的冪級数の環であり、解析的な収束を要求しません。$tM[[t]]$ は定数項が零の級数、$1+tM[[t]]$ は定数項が1の級数の集合です。前者の任意の級数 $u=u(t)$ に対して

$$
\exp u=\sum_{j\ge0}\frac{u^j}{j!},
\qquad
\log(1+u)=\sum_{j\ge1}\frac{(-1)^{j+1}u^j}{j}
$$

と定めます。$u^j$ の $t$ の最低次数は少なくとも $j$ なので、各係数に寄与する項は有限個です。

プライムは変数 $t$ に関する形式微分を表し、$u(t)=\sum_{n\ge1}u_nt^n$ なら

$$
u'=\frac{du}{dt}=\sum_{n\ge1}nu_nt^{n-1}.
$$

積の微分則から $(u^j)'=ju^{j-1}u'$ です。これを対数の定義に代入すると

$$
\begin{aligned}
(\log(1+u))'
&=u'\sum_{j\ge1}(-1)^{j+1}u^{j-1}\\
&=\frac{u'}{1+u}.
\end{aligned}
$$

最後の等号は形式的な等比級数で、$1+u$ は定数項が1なので逆元を持ちます。指数についても項別に微分すると $(\exp u)'=u'\exp u$ です。標数0では微分が零の級数は定数ですから、$\log(\exp u)$ と $u$ は微分も定数項も一致します。逆向きも、$\exp(\log(1+u))/(1+u)$ を微分すると零となり、定数項が1なので成立します。積の対数と対数の和も積の微分則から微分と定数項が一致します。

<a id="def-eto10-zeta"></a>

<!-- formal-statement-start -->
> **定義（有限体上のゼータ関数）**
>
> $X$ を有限体 $\mathbb F_q$ 上の有限型多様体、$N_m=\#X(\mathbb F_{q^m})$ とする。そのゼータ関数を次の形式的冪級数とする。

$$
Z(X,t)=\exp\left(\sum_{m=1}^\infty N_m\frac{t^m}{m}\right)
\in 1+t\mathbb Q[[t]].
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto10-zeta -->
**定義の確認**。$X=\operatorname{Spec}\mathbb F_q$ は有限型で、各拡大体への構造射に対応する点は一つです。従って全ての $m$ で $N_m=1$ です。

$$
\sum_{m\ge1}\frac{t^m}{m}=-\log(1-t).
$$

指数を取ると $Z(X,t)=1/(1-t)=1+t+t^2+\cdots$ となり、定数項1の有理係数の形式的冪級数です。定義の条件を直接確認できました。
<!-- definition-example-end -->

閉点を一つずつ用いて同じ級数を作ることもできます。[閉点の次数別点数公式](../ETO7/index.md#thm-eto7-closed-point-count) では、閉点 $P$ の剰余体 $\kappa(P)$ の拡大次数 $d=[\kappa(P):k]$ が $m$ を割るとき、その閉点が $d$ 個の $\mathbb F_{q^m}$ 有理点を与えます。

<a id="prop-eto10-euler"></a>

<!-- formal-statement-start -->
> **命題（有限体ゼータのEuler積）**
>
> 有限体 $\mathbb F_q$ 上の有限型多様体 $X$ の閉点集合を $|X|$、閉点 $P$ の剰余体の拡大次数を $\deg P$ とする。形式的冪級数として

$$
Z(X,t)=\prod_{P\in |X|}(1-t^{\deg P})^{-1}.
$$

> 特に $Z(X,t)$ の係数は非負整数である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

次数 $d$ の閉点数を $c_d$ と置きます。[閉点の次数別点数公式](../ETO7/index.md#thm-eto7-closed-point-count) から $N_m=\sum_{d\mid m}d c_d$ です。特に $d c_d\le N_d$ なので各 $c_d$ は有限です。

従って各次数までの積に寄与する因子は有限個です。対数を取り、$m=dr$ と置き直します。

$$
\begin{aligned}
\log\prod_{P\in|X|}(1-t^{\deg P})^{-1}
&=\sum_{d\ge1}c_d\sum_{r\ge1}\frac{t^{dr}}{r}\\
&=\sum_{m\ge1}\frac{t^m}{m}\sum_{d\mid m}dc_d\\
&=\sum_{m\ge1}N_m\frac{t^m}{m}.
\end{aligned}
$$

両辺の指数を取れば主張を得ます。各因子は $1+t^d+t^{2d}+\cdots$ なので係数は非負整数です。
<!-- proof-end -->

## 3. 冪の跡から行列式へ

行列 $A$ の跡 $\operatorname{tr}(A^m)$ を毎回求める代わりに、有限次数の多項式 $\det(I-tA)$ を用います。ここで $I$ は $A$ と同じ大きさの単位行列、$\det$ は行列式です。この多項式は $t=0$ で $\det I=1$ となるため、前節の形式的対数を取れます。

<a id="prop-eto10-logdet"></a>

<!-- formal-statement-start -->
> **命題（跡と行列式の形式的対数恒等式）**
>
> $L$ を標数0の体、$A$ を $n\times n$ 行列とする。$L[[t]]$ において

$$
-\log\det(I-tA)
=\sum_{m\ge1}\operatorname{tr}(A^m)\frac{t^m}{m}.
$$
<!-- formal-statement-end -->

核心は、代数閉包上で行列を三角化すると、冪の跡と行列式の双方が対角成分から求まることです。対角化可能性は要求しません。

<!-- proof-start -->
### 証明

代数閉包上では特性多項式が分解します。固有ベクトルを一つ選んで基底の先頭に置き、商空間上の作用について同じ操作を帰納的に繰り返すと、上三角行列が得られます。その対角成分を重複度込みで $\lambda_1,\ldots,\lambda_n$ とします。

上三角行列同士の積の対角成分は各対角成分の積なので、$A^m$ の跡は $\sum_j\lambda_j^m$ です。一方 $I-tA$ の対角成分は $1-t\lambda_j$ なので

$$
\det(I-tA)=\prod_{j=1}^n(1-t\lambda_j).
$$

従って形式的対数を展開すると

$$
\begin{aligned}
-\log\det(I-tA)
&=-\sum_{j=1}^n\log(1-t\lambda_j)\\
&=\sum_{j=1}^n\sum_{m\ge1}\frac{\lambda_j^m t^m}{m}\\
&=\sum_{m\ge1}\operatorname{tr}(A^m)\frac{t^m}{m}.
\end{aligned}
$$

跡と行列式は基底の取り替えで不変で、両辺の係数は元の体 $L$ に属します。よって $L[[t]]$ でも等式が成り立ちます。零次元空間では空積1と跡0を使います。
<!-- proof-end -->

例えば $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$ では $A^m$ の対角成分はどちらも $2^m$ なので跡は $2^{m+1}$ です。行列式は $(1-2t)^2$ であり、負の対数の $t^m$ の係数は $2\cdot 2^m/m$ です。固有ベクトルが一次元しかなくても等式は成立します。

## 4. ゼータ関数の有理性

<a id="thm-eto10-rationality"></a>

<!-- formal-statement-start -->
> **定理（有限体ゼータの行列式表示と有理性）**
>
> $X$ を $\mathbb F_q$ 上の滑らかな幾何的連結射影多様体、$d=\dim X$、$\ell\nmid q$ を素数とする。$\bar X=X_{\overline{\mathbb F_q}}$ とし、$A_i$ を $H^i(\bar X,\mathbb Q_\ell)$ 上の幾何 Frobenius の作用とし、$P_i(t)=\det(I-tA_i)$ と置く。すると

$$
Z(X,t)=\prod_{i=0}^{2d}P_i(t)^{(-1)^{i+1}}
=\frac{\prod_{i\ {\rm odd}}P_i(t)}
       {\prod_{i\ {\rm even}}P_i(t)}
\in\mathbb Q(t).
$$
<!-- formal-statement-end -->

偶数次は分母、奇数次は分子となります。跡公式を級数に入れ、対数恒等式で各次数をまとめるとまず $L(t)$ 上の有理性が得られます。さらにもとの級数係数が有理数であることを使い、分母の係数を有理数で選び直します。

<!-- proof-start -->
### 証明

[有限体上のLefschetz跡公式](#thm-eto10-trace) を [有限体上のゼータ関数](#def-eto10-zeta) の対数に代入すると

$$
\begin{aligned}
\log Z(X,t)
&=\sum_{m\ge1}\frac{t^m}{m}
  \sum_{i=0}^{2d}(-1)^i\operatorname{tr}(A_i^m)\\
&=\sum_{i=0}^{2d}(-1)^{i+1}\log P_i(t).
\end{aligned}
$$

第二の等号には [跡と行列式の形式的対数恒等式](#prop-eto10-logdet) を各 $A_i$ に適用しました。指数を取ると積表示となります。各 $P_i$ は有限次数の多項式で定数項1だから $Z\in L(t)$ です。

次に $Z=\sum_{n\ge0}z_nt^n$ とし、$z_n\in\mathbb Q$、負の添字では $z_n=0$ とします。$L(t)$ 上の分子の次数を $h$、分母の次数を $b$ とし、分母を $1+\sum_{j=1}^b u_jt^j$ と正規化します。分母を級数に掛けると、次数 $n>h$ の係数が零なので

$$
\sum_{j=1}^b z_{n-j}u_j=-z_n\qquad(n>h)
$$

です。これは未知数 $b$ 個の有理係数の連立一次方程式です。無限個の行がありますが、係数と右辺を並べた行ベクトルは $\mathbb Q^{b+1}$ に属するため、有限個の行で全行を張れます。その有限系は $L$ 上で解を持つので、有理数で行基本変形して矛盾行が出ることはありません。自由変数を0と選べば有理数の解 $v_j$ が得られ、全ての行も満たします。

従って $B(t)=1+\sum_{j=1}^b v_jt^j$ を $Z$ に掛けると次数 $h$ より上の係数がすべて零です。残る係数も有理数なので $B(t)Z=C(t)\in\mathbb Q[t]$ となります。$B(0)=1$ だから $Z=C/B\in\mathbb Q(t)$ です。
<!-- proof-end -->

この議論はゼータ全体の有理性を示します。各 $P_i$ が有理係数であること、あるいは固有値の複素絶対値については別の情報が必要です。

<a id="ref-eto10-p1"></a>

### 4.1 射影直線

$\mathbb P^1$ では [曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) から次数0,1,2の群は $L,0,L(-1)$ です。幾何 Frobenius は次数0で1、次数2で [有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) により $q$ 倍です。

従って [有限体ゼータの行列式表示と有理性](#thm-eto10-rationality) に代入すると

$$
Z(\mathbb P^1,t)=\frac{1}{(1-t)(1-qt)}.
$$

一方、点数はアフィン直線の $q^m$ 個と無限遠点一つの和で $N_m=q^m+1$ です。跡公式の $1+q^m$ と一致します。

## 5. 楕円曲線の拡大体上の点数

種数1の滑らかな幾何的連結射影曲線 $E$ で $k$ 有理点を持つものを考えます（楕円曲線）。[曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) によれば、次数1は二次元です。次数0,2の作用は射影直線と同じです。

<a id="thm-eto10-elliptic"></a>

<!-- formal-statement-start -->
> **定理（楕円曲線のゼータと点数漸化式）**
>
> $E$ を有限体 $\mathbb F_q$ 上の楕円曲線とし、$a=q+1-\#E(\mathbb F_q)$ とする。$S_0=2,S_1=a$ とし、整数 $m\ge2$ で

$$
S_m=aS_{m-1}-qS_{m-2}
$$

> と定める。このとき $m\ge1$ について

$$
\#E(\mathbb F_{q^m})=1+q^m-S_m,
\qquad
Z(E,t)=\frac{1-at+qt^2}{(1-t)(1-qt)}.
$$
<!-- formal-statement-end -->

二次元の行列は跡と行列式から特性多項式が決まります。跡は最初の点数から、行列式は前講の双対性と交代性から求まります。

<!-- proof-start -->
### 証明

次数1の幾何 Frobenius 行列を $A$ とします。[有限体上のLefschetz跡公式](#thm-eto10-trace) の $m=1$ から $N_1=1-\operatorname{tr}A+q$、従って $\operatorname{tr}A=a$ です。

[エタールPoincaré双対性](../ETO9/index.md#thm-eto9-duality) と [エタールcup積の基本性質](../ETO9/index.md#thm-eto9-cup) により、最高次の定数係数の生成元 $\omega\in H^2(\bar E,L)$ を固定すると、

$$
x\cup y=B(x,y)\omega
$$

によって $H^1(\bar E,L)$ 上の双線形形式 $B$ が定まります。双対性のねじり $L(1)$ は一次元なので、係数をねじらない場合も積は非退化です。

また次数1の交換符号は $-1$ であり、$L$ の標数は0なので

$$
x\cup x=-x\cup x
\quad\Longrightarrow\quad
x\cup x=0.
$$

従って $B$ は交代形式です。非退化性とは、任意の非零 $x$ に対してある $y$ が存在し $B(x,y)\ne0$ となることです。正定値性を要求しているわけではありません。

基底 $e,f$ を $e\cup f=\omega$ となるよう選びます。これは任意の非零 $e$ に対し完全性で $f$ を選び、積が生成元になるようスカラー倍すれば可能です。

$Ae=ue+vf$、$Af=we+zf$ と置きます。列を基底元の像の座標として並べれば、行列と交代形式の判定は次のようにつながります。

$$
A=\begin{pmatrix}u&w\\v&z\end{pmatrix}.
$$

$$
\begin{aligned}
(Ae)\cup(Af)
&=uw(e\cup e)+uz(e\cup f)\\
&\quad+vw(f\cup e)+vz(f\cup f).
\end{aligned}
$$

交代性により第一・第四項は零で、$f\cup e=-e\cup f$ です。引き戻しが積を保つので

$$
(Ae)\cup(Af)=(uz-vw)e\cup f
=F^*(e\cup f)=q(e\cup f).
$$

最後の等号は最高次が $L(-1)$ であることと [有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) によります。従って $\det A=uz-vw=q$ です。

代数閉包上の二つの固有値を $\alpha,\beta$ とすれば、特性多項式は $x^2-ax+q$ で、$\alpha+\beta=a,\alpha\beta=q$ です。三角化を用いた [跡と行列式の形式的対数恒等式](#prop-eto10-logdet) の証明と同様に $S_m=\operatorname{tr}(A^m)=\alpha^m+\beta^m$ です。$m\ge2$ では、根の方程式 $\alpha^2-a\alpha+q=0$、$\beta^2-a\beta+q=0$ にそれぞれ $\alpha^{m-2},\beta^{m-2}$ を掛けて加えます。

$$
\alpha^m+\beta^m
=a(\alpha^{m-1}+\beta^{m-1})-q(\alpha^{m-2}+\beta^{m-2}).
$$

これが $S_m=aS_{m-1}-qS_{m-2}$ です。初期値は $S_0=2,S_1=a$ です。

[有限体上のLefschetz跡公式](#thm-eto10-trace) に代入して点数を得ます。さらに [有限体ゼータの行列式表示と有理性](#thm-eto10-rationality) の奇数次因子は

$$
\det(I-tA)=(1-\alpha t)(1-\beta t)
=1-at+qt^2
$$

なのでゼータ表示も得られます。
<!-- proof-end -->

<a id="ref-eto10-elliptic-example"></a>

### 5.1 具体例：有限体5上の曲線

$E:y^2=x^3+x$ の射影閉包を考えます。標数5では右辺の根は $0,2,3$ で、導関数 $3x^2+1$ はこれらでそれぞれ $1,3,3$ となり零ではありません。

アフィン方程式の左辺を $G(x,y)=y^2-x^3-x$ とします。偏微分では他方の変数を固定するので

$$
\frac{\partial G}{\partial y}=2y,\qquad
\frac{\partial G}{\partial x}=-(3x^2+1).
$$

アフィン部の特異点では $G=0$ と両偏微分の消滅が同時に必要です。標数5では $2y=0$ から $y=0$、さらに $G=0$ から $x^3+x=0$ となります。しかしその三つの根では上で計算したとおり $3x^2+1$ は零ではないため、代数閉包上にも特異点はありません。

射影方程式は

$$

Y^2Z=X^3+XZ^2

$$

で、無限遠点は $[0:1:0]$ のみです。左辺から右辺を引いた斉次多項式を $G_h(X,Y,Z)$ とすると、$X,Y$ を固定した偏微分は $\partial G_h/\partial Z=Y^2-2XZ$ で、この点で1です。従って射影閉包は代数閉包上でも滑らかです（アフィン部の根は既に全て列挙済みです）。

滑らかな平面三次曲線は幾何的連結です（代数閉包上で複数の成分があれば射影平面内で交わり、交点は特異点となります）。[滑らかな平面曲線の種数公式](../../AG/AG3-11/index.md#cor-ag3-11-plane-genus) に次数3を代入すると種数は $(3-1)(3-2)/2=1$ です。この有理点を原点に取れます。

| $x$ | $x^3+x$（法5） | $y$ の個数 |
|---|---:|---:|
| 0 | 0 | 1 |
| 1 | 2 | 0 |
| 2 | 0 | 1 |
| 3 | 0 | 1 |
| 4 | 3 | 0 |

平方剰余は $0,1,4$ です。アフィン点は3個、無限遠点を加えて $N_1=4$。従って $a=5+1-4=2$ です。

[楕円曲線のゼータと点数漸化式](#thm-eto10-elliptic) に $q=5,a=2$ を入れると

$$
\begin{aligned}
S_2&=2\cdot2-5\cdot2=-6,\\
S_3&=2\cdot(-6)-5\cdot2=-22.
\end{aligned}
$$

ゆえに $N_2=1+25+6=32$、$N_3=1+125+22=148$ です。ゼータ関数は $(1-2t+5t^2)/((1-t)(1-5t))$ となります。拡大体の元を直接列挙せずに点数を求められました。次講では固有値の大きさを制御するための新しい理論を学びます。

## 6. 演習

<a id="eto10-a1"></a>

### ETO10-A1 跡の交代符号

- Level: A

滑らかな幾何的連結射影曲線が $\mathbb F_7$ 上にあり、次数1の幾何 Frobenius の跡が $-2$ である。点数を求めよ。

<!-- solution-start -->
**詳細解答**。[曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) により次数0,2の群は $L,L(-1)$。幾何 Frobenius の作用は [有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) によりそれぞれ1,7である。[有限体上のLefschetz跡公式](#thm-eto10-trace) で $m=1$ とすると $1-(-2)+7=10$。
<!-- solution-end -->

<a id="eto10-a2"></a>

### ETO10-A2 零次元のゼータ

- Level: A

$X=\operatorname{Spec}\mathbb F_{q^3}$ を $\mathbb F_q$ 上の多様体とする。$N_m$ とゼータを求めよ。

<!-- solution-start -->
**詳細解答**。唯一の閉点の次数が3である。[閉点の次数別点数公式](../ETO7/index.md#thm-eto7-closed-point-count) で $3\mid m$ のとき $N_m=3$、その他は0。

従って [有限体上のゼータ関数](#def-eto10-zeta) の対数は

$$
\sum_{r\ge1}\frac{3t^{3r}}{3r}
=-\log(1-t^3).
$$

指数を取ると $Z=1/(1-t^3)$。[有限体ゼータのEuler積](#prop-eto10-euler) の唯一の因子とも一致する。
<!-- solution-end -->

<a id="eto10-a3"></a>

### ETO10-A3 非対角化行列

- Level: A

$A=\begin{pmatrix}3&2\\0&3\end{pmatrix}$ に対し $\operatorname{tr}(A^m)$ と $\det(I-tA)$ を求め、対数恒等式を確認せよ。

<!-- solution-start -->
**詳細解答**。上三角行列の積は上三角で対角成分は対角同士の積なので、$A^m$ の対角成分は $3^m,3^m$。跡は $2\cdot3^m$ である。$I-tA$ は対角成分が共に $1-3t$ の上三角行列なので行列式は $(1-3t)^2$。

$$
-\log\bigl((1-3t)^2\bigr)
=2\sum_{m\ge1}\frac{3^mt^m}{m}.
$$

[跡と行列式の形式的対数恒等式](#prop-eto10-logdet) を直接確認できた。
<!-- solution-end -->

<a id="eto10-a4"></a>

### ETO10-A4 固有性と支持

- Level: A

$\mathbb A^1_{\mathbb F_3}$ の拡大次数2の点数を固有支持の群から求めよ。普通の群を使うとどこで失敗するか。

<!-- solution-start -->
**詳細解答**。[アフィン直線の計算](../ETO9/index.md#ref-eto9-localization) より $H_c^2=L(-1)$ のみが非零である。[有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) で幾何 Frobenius は3倍、二乗の跡は9。次数2の符号は正なので[一般の固有支持の跡公式](#ref-eto10-compact-trace) による答えは9である。普通の群では $H^0=L$ のみが非零で跡は1になる。非固有の場合に必要な支持条件を落としたことが原因である。
<!-- solution-end -->

<a id="eto10-b1"></a>

### ETO10-B1 射影直線の積

- Level: B

$X=\mathbb P^1\times\mathbb P^1$ を $\mathbb F_q$ 上で考える。各次数の Frobenius の作用、点数、ゼータを求めよ。

<!-- solution-start -->
**詳細解答**。[エタールKünneth公式](../ETO9/index.md#thm-eto9-kunneth) と [射影直線の計算](#ref-eto10-p1) より次数0は $(0,0)$ の成分で作用1、次数2は $(0,2),(2,0)$ の二成分で作用 $qI_2$、次数4は $(2,2)$ で作用 $q^2$。奇数次は零。

[有限体上のLefschetz跡公式](#thm-eto10-trace) による点数は $1+2q^m+q^{2m}=(1+q^m)^2$。これは因子ごとの点数を掛けた結果に一致する。

[有限体ゼータの行列式表示と有理性](#thm-eto10-rationality) では各非零次数が偶数なので全て分母に入り、

$$
Z(X,t)=\frac{1}{(1-t)(1-qt)^2(1-q^2t)}.
$$
<!-- solution-end -->

<a id="eto10-b2"></a>

### ETO10-B2 閉点数への逆算

- Level: B

ある $\mathbb F_q$ 上の多様体について $N_1=4,N_2=10,N_3=16,N_4=34$ とする。次数1から4の閉点数を求めよ。

<!-- solution-start -->
**詳細解答**。[閉点の次数別点数公式](../ETO7/index.md#thm-eto7-closed-point-count) より $N_m=\sum_{d\mid m}dc_d$ である。$m=1,2,3,4$ を順に代入すると

$$
\begin{aligned}
c_1&=4,\\
2c_2&=10-4=6,\\
3c_3&=16-4=12,\\
4c_4&=34-4-2\cdot3=24.
\end{aligned}
$$

従って $(c_1,c_2,c_3,c_4)=(4,3,4,6)$。例えば次数4までの [有限体ゼータのEuler積](#prop-eto10-euler) の打ち切りは、$d=1,2,3,4$ の因子 $(1-t^d)^{-c_d}$ を掛けて得られる。
<!-- solution-end -->

<a id="eto10-b3"></a>

### ETO10-B3 楕円曲線の行列式

- Level: B

$\mathbb F_7$ 上の楕円曲線で $\#E(\mathbb F_7)=6$ とする。次数1の特性多項式、$N_2,N_3$ を求めよ。

<!-- solution-start -->
**詳細解答**。[楕円曲線のゼータと点数漸化式](#thm-eto10-elliptic) の証明により跡は $7+1-6=2$、行列式は7。従って特性多項式は $x^2-2x+7$ である。

初期値は $S_0=2,S_1=2$ なので

$$
\begin{aligned}
S_2&=2\cdot2-7\cdot2=-10,\\
S_3&=2\cdot(-10)-7\cdot2=-34.
\end{aligned}
$$

従って $N_2=1+49+10=60$、$N_3=1+343+34=378$。
<!-- solution-end -->

<a id="eto10-b4"></a>

### ETO10-B4 形式的有理性の逆方向

- Level: B

$Z(t)=1/(1-3t+2t^2)$ とする。$\log Z=\sum_{m\ge1}N_mt^m/m$ と置いて $N_m$ を求めよ。また $Z$ の係数列の漸化式を求めよ。

<!-- solution-start -->
**詳細解答**。分母は $(1-t)(1-2t)$。形式的対数を取ると

$$
\log Z=\sum_{m\ge1}\frac{(1+2^m)t^m}{m}.
$$

係数比較から $N_m=1+2^m$。一方 $Z=\sum_{n\ge0}z_nt^n$ とおくと $(1-3t+2t^2)Z=1$ なので定数項で $z_0=1$、一次で $z_1-3z_0=0$、以降は $z_n-3z_{n-1}+2z_{n-2}=0$。従って $z_1=3$ および $z_n=3z_{n-1}-2z_{n-2}$ である。点数列とゼータそのものの係数列は別の列である。
<!-- solution-end -->

<a id="eto10-c1"></a>

### ETO10-C1 楕円曲線と射影直線の積

- Level: C

$\mathbb F_5$ 上の [具体例の楕円曲線](#ref-eto10-elliptic-example) を $E$、$X=E\times\mathbb P^1$ とする。

1. $X$ の各次数の Frobenius の作用を $E$ の次数1の行列 $A$ で表せ。
2. $N_m(X)$ を $S_m=\operatorname{tr}(A^m)$ で表し、$m=2$ の値を求めよ。
3. $Z(X,t)$ を有理関数として求めよ。

<!-- solution-start -->
**詳細解答**。

1. [エタールKünneth公式](../ETO9/index.md#thm-eto9-kunneth) と [射影直線の計算](#ref-eto10-p1) から次数0は $(0,0)$ で作用1、次数1は $(1,0)$ で $A$。次数2は $(2,0),(0,2)$ で $5I_2$。次数3は $(1,2)$ で $5A$、次数4は $(2,2)$ で25である。これより上は零である。
2. [有限体上のLefschetz跡公式](#thm-eto10-trace) に代入する。

   $$
   \begin{aligned}
   N_m(X)&=1-S_m+2\cdot5^m-5^m S_m+25^m\\
   &=(1+5^m)(1+5^m-S_m).
   \end{aligned}
   $$

   これは直積の点数の積に一致する。$S_2=-6$ より $m=2$ では $(1+25)(1+25+6)=26\cdot32=832$。
3. [楕円曲線のゼータと点数漸化式](#thm-eto10-elliptic) により $\det(I-tA)=1-2t+5t^2$。次数3の作用は $5A$ なので、その因子は $\det(I-t(5A))=\det(I-(5t)A)$ である。従って $t$ を $5t$ に替えて

   $$
   1-2(5t)+5(5t)^2=1-10t+125t^2.
   $$

   この多項式が次数3の因子である。偶数次の因子は順に $1-t,(1-5t)^2,1-25t$。[有限体ゼータの行列式表示と有理性](#thm-eto10-rationality) から

   $$
   Z(X,t)=
   \frac{(1-2t+5t^2)(1-10t+125t^2)}
        {(1-t)(1-5t)^2(1-25t)}.
   $$
<!-- solution-end -->

## 7. まとめ

幾何 Frobenius の冪の跡を交代和にすると点数が得られます。形式的対数で冪の跡を行列式にまとめることで、有理関数として点数列を記録できます。楕円曲線では双対性と最初の点数から特性多項式が決まり、漸化式によって全ての拡大体での点数を計算できます。次講ではこの特性多項式の根の大きさを調べます。

## 参考文献

- J. S. Milne, [Lectures on Etale Cohomology](https://www.jmilne.org/math/CourseNotes/lec.html), v2.21 (2013), §25 定理25.1、§27 補題27.2・命題27.3・定理27.6、§29 定理29.8。滑らかな射影多様体の跡公式を引用し、本講ではその符号、形式的級数の操作、有理性および具体的な点数計算を導出した。
- P. Deligne, Rapport sur la formule des traces, SGA 4½, Lecture Notes in Mathematics 569 (1977). 非固有の場合の固有支持の跡公式の引用元。
