# BSD16 Gross–Zagier公式：規格化・外部定理・適用

## 1. 中心導関数を点の高さに変換する

[BSD14](../BSD14/index.md) では虚二次体上の点を構成し、[BSD15](../BSD15/index.md) では虚二次体上のL関数を二つの有理数体上のL関数に分解しました。これだけでは、解析側の非零性と算術側の点の無限位数性を結ぶことはできません。ここで欲しいのは、この二つの量の間に正の比例定数を与える公式です。本講では公式そのものを引用し、規格化の変換とその帰結を証明します。

$E/\mathbb Q$ を導手 $N$ の楕円曲線とし、対応する重さ2の正規化newformを $f$ とします。ここでは [最適商の存在](../BSD12/index.md#thm-bsd12-optimal-quotient) により得る最適曲線と、基点付き写像 $\phi:X_0(N)\to E$ を固定します。$\phi(\infty)=O$ です。[最適写像のManin定数](../BSD12/index.md#def-bsd12-manin) の規約に従い、Néron微分 $\omega$ の符号を選んで

$$
\phi^*\omega=c_M\eta_f,\qquad \eta_f=2\pi i f(z)dz
$$

とします。$c_M>0$ を1と仮定する必要はありません。[モジュラー次数](../BSD12/index.md#def-bsd12-modular-degree) を $m=\deg\phi>0$ とします。

$K=\mathbb Q(\sqrt D)$ は奇負基本判別式 $D$ の虚二次体とし、[Heegner仮定](../BSD13/index.md#def-bsd13-heegner) として全ての $p\mid N$ が $K$ で分裂するとします。奇基本判別式は平方因子を持たず $1\bmod4$ です。分岐素数は分裂しないので $\gcd(D,N)=1$。本講では原論文の範囲に合わせて奇判別式に限定します。

環類の導手は1に固定し、$H_1/K$ を [環類体](../BSD13/index.md#def-bsd13-ring-class-field)（この場合はHilbert類体）とします。

[CM点](../BSD13/index.md#def-bsd13-cm-point) $x$ は最大整環 $\mathcal O_K$ と、商が $\mathbb Z/N\mathbb Z$ になるイデアル $\mathfrak n$ から構成したものです。[CM相互法則](../BSD13/index.md#thm-bsd13-reciprocity) により $x$ は $H_1$ 上で定義されます。

[Heegner点とそのトレース](../BSD14/index.md#def-bsd14-heegner-trace) により、BSD14の $Q_K$（環類導手1のトレース）を本講では原論文に合わせて $P_K$ と書きます。

ここで $x^\sigma=\sigma(x)$ はGalois作用です。写像 $\phi$ は有理数体上で定義されているので

$$
\sigma(\phi(x))=\phi(x^\sigma).
$$

従って

$$
P_K=\sum_{\sigma\in\operatorname{Gal}(H_1/K)}
\phi(x^\sigma)\in E(K).
$$

ここで和は座標の和ではなく曲線の群法です。$u=[\mathcal O_K^\times:\{\pm1\}]$ は単数群の位数の半分であり、正整数です。$D=-3$ なら $u=3$、奇負基本判別式で $D<-3$ なら $u=1$ です。

例えば $N=11,D=-7$ は適用条件の確認例です。$-7\equiv4\bmod11$ で $2^2\equiv4\bmod11$、根 $\pm2$ は相異なります。[Heegner仮定の分裂判定](../BSD13/index.md#def-bsd13-heegner) に従うと、奇素数11に対して判別式が非零平方なので11は分裂します。

$-7$ は平方因子を持たず $1\bmod4$ で、$u=1$ です。[BSD14のHeegnerトレースの定義確認](../BSD14/index.md#def-bsd14-heegner-trace) で扱った類数1の例では $H_1=K$ なのでトレースは $\phi(x)$ そのものになります。

この確認は導関数の非零をまだ意味しません。

## 2. 高さと面積の規格化

[数体上の正規高さのBSD規格化](../BSD14/index.md#def-bsd14-number-field-height) を $H(P)=2\widehat h(P)$ とします。$\widehat h$ は原点の因子に対応する絶対高さ、$H$ は $x$ 座標の絶対対数高さの倍加極限です。Gross–Zagier原論文では数体の次数で割らない相対的な高さのペアリングを用います。その違いを先に固定します。数体 $F$ は有理数体の有限拡大で、$[F:\mathbb Q]$ は $F$ を有理数体上のベクトル空間と見たときの次元です。絶対高さは点に対して固定し、相対高さだけをこの次元で拡大します。

<a id="def-bsd16-relative-height"></a>

<!-- formal-statement-start -->
> **定義（相対高さの規格化）**
> 数体 $F$ 上の楕円曲線の点 $P\in E(F)$ に対し、BSD14の絶対高さ $H$ を使って相対高さを

$$
H_F(P)=[F:\mathbb Q]H(P)
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd16-relative-height -->
**定義の確認**。有理点 $R$ の $H(R)$ が $a>0$ と分かっているとします。同じ点を $\mathbb Q(\sqrt{-7})$ 上の点として見ると、任意の元は $a_0+b_0\sqrt{-7}$（$a_0,b_0\in\mathbb Q$）と書け、$\sqrt{-7}\notin\mathbb Q$ なのでこの表示は一意です。従って $1,\sqrt{-7}$ は有理数体上の基底で、次数は2です。

$$
H_{\mathbb Q}(R)=a,\qquad H_K(R)=2a.
$$

点は変わっていません。高さの規格化だけが変わります。例えば $a=3/4$ という計算入力なら、相対高さは $3/2$ になります。
<!-- definition-example-end -->

原論文 [1] 第I章 (6.4) の高さの体拡大則は、この規格化に対応します。原点の因子の高さを $\widehat h$ とする流儀に対して、原論文のペアリングの対角成分はその2倍（参考文献[2]）です。よって虚二次体 $K$ における原論文の高さは $H_K(P)=2H(P)=4\widehat h(P)$ となります。

周期についても、[複素周期面積](../BSD7/index.md#def-bsd7-complex-period-area) を

$$
A_E=\frac{i}{2}\int_{E(\mathbb C)}\omega\wedge\bar\omega
$$

と書きます。原論文が用いる複素周期面積の2倍は $\int_{E(\mathbb C)}i\omega\wedge\bar\omega=2A_E$ です。局所座標 $z=x+iy$ で $\omega=g(z)dz$ なら $dz\wedge d\bar z=-2i\,dx\wedge dy$ なので、面積は $|g|^2dx\,dy$ の積分です。$E(\mathbb C)$ はコンパクトで、$\omega$ は零でないため $0<A_E<\infty$ です。

## 3. Gross–Zagier公式と係数の確認

[数体上のL関数](../BSD15/index.md#def-bsd15-base-l) を $L(E/K,s)$ と書きます。これは有限素点のEuler因子からなるL関数です。完成L関数には無限素点の因子も含まれます。以下のプライムは複素変数 $s$ に関する微分を表し、例えば

$$
L'(E/K,1)=\left.\frac{d}{ds}L(E/K,s)\right|_{s=1}
$$

です。曲線 $E$ と体 $K$ は固定し、微分してから中心 $s=1$ で評価します。[BSD15の完成L関数](../BSD15/index.md#thm-bsd15-central-derivative) を $\Lambda(E/K,s)=G(s)L(E/K,s)$ と書き、完成因子 $G$ は係数変換の証明で具体化します。

<a id="thm-bsd16-gross-zagier"></a>

<!-- formal-statement-start -->
> **定理（Gross–Zagier公式：引用）**
> $E/\mathbb Q$ を導手 $N$ の最適楕円曲線、$f$ を対応する正規化newform、$\phi:X_0(N)\to E$ を $\infty$ を原点に送る最適写像とする。
>
> 奇負基本判別式 $D$ の虚二次体 $K$ において全ての導手素因数が分裂すると仮定する。最大整環に対応するCM点 $x$ から作るトレースを $P_K$ とし、$c_M,u,A_E,H_K$ を上記の規約で取る。
>
> 算術的中心 $s=1$ で、無限素点の因子を含めないL関数の一次微分は

$$
L'(E/K,1)=\frac{2A_E}{c_M^2u^2\sqrt{|D|}}H_K(P_K).
$$
<!-- formal-statement-end -->

引用元は Gross–Zagier [1] 第V章 §2 定理 (2.1), p.311 です。原論文は $P_K$ を全共役の和として取り、第V章 §2, p.310 で複素周期面積の2倍と写像次数を比較しています。Cai–Shu–Tian [3] 定理1.1 の $c=1$、自明指標、全導手素数分裂の場合とも対応します。ここで論文[3] の $c$ は環類の導手であり、$c_M$ とは別物です。原論文の証明ではHecke作用を使った高さの母関数とRankin型L関数の導関数を比較します。本講はその高度な比較を外部入力とし、以下の係数変換・非零判定を自力で導きます。

[引き戻し微分による次数の面積公式](../BSD12/index.md#thm-bsd12-degree-area) を使うと、周期の代わりにモジュラー形式の積分で係数を計算できます。$\Gamma_0(N)$ の上半平面における基本領域 $\mathcal F$（群作用による同一視の代表を境界を除いて一度ずつ取る領域）上で

$$
I_f=\int_{\mathcal F}|f(x+iy)|^2\,dx\,dy
$$

と書きます。重さ2なので通常のPetersson内積の $y^2$ が不変測度の $y^{-2}$ と打ち消し合った積分です。$\eta_f=2\pi if(z)dz$ より、共役係数は $-2\pi i\overline{f(z)}$ です。$dz\wedge d\bar z=-2i\,dx\wedge dy$ を代入すると

$$
\frac{i}{2}\eta_f\wedge\overline{\eta_f}
=4\pi^2|f(z)|^2\,dx\wedge dy.
$$

従って

$$
B_f=\frac{i}{2}\int_{X_0(N)(\mathbb C)}
\eta_f\wedge\overline{\eta_f}=4\pi^2 I_f.
$$

境界・カスプは面積零であり、この積分はコンパクト曲線上の滑らかな微分の積分と一致します。$B_f>0$ なので $I_f>0$ です。

<a id="thm-bsd16-normalization"></a>

<!-- formal-statement-start -->
> **定理（Gross–Zagier係数の変換）**
> 上のGross–Zagier公式の仮定の下で、絶対高さ $H$ とモジュラー次数 $m$ を用いると

$$
L'(E/K,1)=C H(P_K),
\qquad
C=\frac{4A_E}{c_M^2u^2\sqrt{|D|}}
=\frac{16\pi^2 I_f}{m u^2\sqrt{|D|}}>0.
$$

> [BSD15の完成L関数の規約](../BSD15/index.md#thm-bsd15-central-derivative) では

$$
\Lambda'(E/K,1)=\frac{N|D|}{4\pi^2}C H(P_K).
$$
<!-- formal-statement-end -->

### 証明の見取り図

数体の次数2、原典の複素周期面積の規格化による係数2、引き戻し微分の係数の二乗を区別して代入します。中心値は零なので完成因子を微分した項は消えます。

<!-- proof-start -->
### 証明

[相対高さの規格化](#def-bsd16-relative-height) に $F=K$ を代入して $H_K(P_K)=2H(P_K)$ を得ます。[Gross–Zagier公式](#thm-bsd16-gross-zagier) の右辺に代入すると

$$
L'(E/K,1)=\frac{4A_E}{c_M^2u^2\sqrt{|D|}}H(P_K).
$$

[引き戻し微分による次数の面積公式](../BSD12/index.md#thm-bsd12-degree-area) により $m A_E=c_M^2 B_f$ です。従って

$$
\frac{4A_E}{c_M^2}=\frac{4B_f}{m}
=\frac{16\pi^2I_f}{m}.
$$

分母の $m,u^2,\sqrt{|D|}$ は正、$I_f>0$ なので $C>0$ です。

[二次体上の中心導関数と零点の位数](../BSD15/index.md#thm-bsd15-central-derivative) の完成因子を $G(s)=(N|D|)^s(2\pi)^{-2s}\Gamma(s)^2$ とします。Heegner仮定から $L(E/K,1)=0$ なので

$$
\begin{aligned}
\Lambda'(E/K,1)
&=G'(1)L(E/K,1)+G(1)L'(E/K,1)\\
&=\frac{N|D|}{4\pi^2}C H(P_K).
\end{aligned}
$$

ここで $\Gamma(1)=1$ を用いました。
<!-- proof-end -->

この変換を使えば、数値が与えられたときに高さを逆算できます。例えば単なる係数検算の模型として $A_E=3\sqrt7/4,c_M=u=1,D=-7$ と置くと $C=3$ です。$L'=6$ なら $H(P_K)=2$、相対高さは4、原点の因子に対応する絶対高さ $\widehat h$ は1です。この数値は実際の曲線の周期や導関数の値を主張するものではありません。

## 4. モジュラー写像を倍数写像と合成する

式の右辺で高さだけを変えることはできません。例えば $\phi$ を $[n]\circ\phi$ に変えると、各共役の像が $n$ 倍になるのでトレースも $nP_K$ になります。$n$ は非零整数とします。

[BSD12の面積公式](../BSD12/index.md#thm-bsd12-degree-area) とその倍数写像の計算から、新しい写像次数は $n^2m$、引き戻し微分の係数の絶対値は $|n|c_M$ です。[数体上の正規高さの性質](../BSD14/index.md#thm-bsd14-height-extension) により

$$
\frac{H(nP_K)}{n^2m}=\frac{n^2H(P_K)}{n^2m}
=\frac{H(P_K)}{m}.
$$

従って第3節の公式の右辺は変わりません。原論文の定理(2.1)はこのような基点付き非定数モジュラー写像にも適用できますが、新しい写像が最適であるとは限りません。

また [複素周期面積の格子表示](../BSD7/index.md#prop-bsd7-complex-area) に従い、$\omega$ を非零実数 $b$ 倍すれば面積は $b^2 A_E$、微分係数の二乗は $b^2c_M^2$ となるのでその比も変わりません。この操作で新しい微分がNéron微分になるとは限りません。

## 5. 一次微分から無限位数点を得る

<a id="thm-bsd16-nontorsion"></a>

<!-- formal-statement-start -->
> **定理（中心導関数によるHeegner点の無限位数判定）**
> 第3節のGross–Zagier公式の仮定を満たすとする。このとき

$$
L'(E/K,1)\ne0
\ \Longleftrightarrow\
H(P_K)>0
\ \Longleftrightarrow\
P_K\text{ は無限位数}.
$$

> 非零の場合、解析的階数は1であり、点の群の階数は少なくとも1である。
<!-- formal-statement-end -->

### 証明の見取り図

係数の正値性と高さ零の判定を使います。符号が負で中心値が零であることを併せると解析的階数が確定します。

<!-- proof-start -->
### 証明

[Gross–Zagier係数の変換](#thm-bsd16-normalization) から $L'=CH(P_K)$、$C>0$ です。[数体上の正規高さの性質](../BSD14/index.md#thm-bsd14-height-extension) により $H(P_K)\ge0$ かつ高さ零と有限位数性は同値です。従って三条件は同値で、非零の場合には導関数は正です。

[二次体上の中心導関数と零点の位数](../BSD15/index.md#thm-bsd15-central-derivative) の仮定が満たされているので $L(E/K,1)=0$。非零の一次微分があるためTaylor展開の最初の非零項は一次であり、解析的階数は1です。無限位数点 $P_K$ の整数倍は全て相異なります。従って $\mathbb Z$ から $E(K)$ への $n\mapsto nP_K$ は単射であり、点の群の階数は少なくとも1です。
<!-- proof-end -->

この下界は階数の上界ではありません。例えば抽象群 $\mathbb Z^2$ でも一つの無限位数点は存在します。また高さが零ならこのトレースは有限位数ですが、ほかの点が無限位数でないとは言えません。

## 6. 有理数体と二次捻りのどちらに点が現れるか

$w$ を $E/\mathbb Q$ の関数等式の符号とし、$\iota$ を $K/\mathbb Q$ の非自明な自己同型（複素共役）とします。

奇基本判別式 $D$ は平方因子を持たないので、[二次捻り](../BSD15/index.md#def-bsd15-quadratic-twist) の平方因子を持たない整数 $d$ に $D$ を取れます。$L_d(s)=L(E^{(D)},s)$ と書きます。

[二次体上の中心導関数と零点の位数](../BSD15/index.md#thm-bsd15-central-derivative) から

$$
L'(E/K,1)=
\begin{cases}
L(E,1)L_d'(1)&w=+1,\\
L'(E,1)L_d(1)&w=-1.
\end{cases}
$$

[Heegnerトレースの和差と無限位数](../BSD14/index.md#prop-bsd14-sign-projection) により、$w=-1$ なら $P_K+\iota P_K$ が有理点となり、$P_K$ が無限位数ならその有理点も無限位数です。$w=+1$ なら $R=P_K-\iota P_K$ が無限位数で、$\iota R=-R$ です。

後者を二次捻りへ移すには [二次捻りのGalois作用](../BSD15/index.md#thm-bsd15-twist-galois) を使います。短いWeierstrass方程式 $E:y^2=x^3+Ax+B$ を用います。

$R$ は無限位数なので原点ではなく、アフィン座標 $R=(x,y)$ を持ちます（ここでの $x$ は第1節のCM点の記号とは別です）。

短いWeierstrass方程式では $-R=(x,-y)$ です。反不変性を座標ごとに比較すると

$$
\iota R=-R
\ \Longrightarrow\
\iota x=x,\qquad\iota y=-y.
$$

$K$ の任意の元を有理数係数の基底 $1,\sqrt D$ で表します。共役は $\sqrt D$ の符号を反転するので、固定される元は有理数、符号が反転する元は $\sqrt D$ の有理数倍です。従って

$$
x\in\mathbb Q,\qquad y=t\sqrt D,\quad t\in\mathbb Q.
$$

捻りへの同型の逆写像は

$$
(X,Y)=(Dx,D\sqrt D\,y)=(Dx,D^2t).
$$

両座標は有理数です。$Y^2=D^3y^2=D^3(x^3+Ax+B)$ であり、これは $X^3+D^2AX+D^3B$ と一致します。$D\ne0$ なので座標変換は逆変換を持ち、同型は群法を保つため、得られた捻りの有理点も無限位数です。

以上により、符号に応じて解析的階数1の側で無限位数の点を得ます。ただし選んだ $K$ に関して残る因子の非消滅が必要です。符号だけではそれは保証されません。補助虚二次体の選択と階数上界、Tate–Shafarevich群の有限性は後続講の課題です。

## 7. 演習

<a id="bsd16-a1"></a>
### BSD16-A1. 高さの規格化
- Level: A

虚二次体 $K$ 上の点 $P$ の絶対高さ $\widehat h(P)=3/8$ とする。$H(P),H_K(P),H_K(2P)$ を求めよ。

<!-- solution-start -->
### 詳細解答

[相対高さの規格化](#def-bsd16-relative-height) と[数体上の正規高さのBSD規格化](../BSD14/index.md#def-bsd14-number-field-height) から $H(P)=2(3/8)=3/4$。$[K:\mathbb Q]=2$ なので $H_K(P)=2(3/4)=3/2$。[数体上の正規高さの性質](../BSD14/index.md#thm-bsd14-height-extension) により $H(2P)=4H(P)=3$、従って $H_K(2P)=6$。
<!-- solution-end -->

<a id="bsd16-a2"></a>
### BSD16-A2. 分裂条件
- Level: A

導手 $N=11$ に対し $D=-7,-3$ が本講のHeegner仮定を満たすか調べよ。

<!-- solution-start -->
### 詳細解答

両方とも奇負基本判別式で11と互いに素である。11の非零平方剰余は $1,4,9,5,3$（$1,2,3,4,5$ の平方）である。$-7\equiv4\bmod11$ は非零平方なので分裂する。一方 $-3\equiv8\bmod11$ はこの集合にないので惰性である。[二次体の分解文字](../BSD15/index.md#def-bsd15-splitting-character) により前者だけがHeegner仮定を満たす。
<!-- solution-end -->

<a id="bsd16-a3"></a>
### BSD16-A3. 高さの逆算
- Level: A

係数検算の模型として $D=-7,u=c_M=1,A_E=\sqrt7/2,L'=3$ を仮定する。$H(P_K)$ と $H_K(P_K)$ を求めよ。

<!-- solution-start -->
### 詳細解答

[Gross–Zagier係数の変換](#thm-bsd16-normalization) に代入すると $C=4(\sqrt7/2)/\sqrt7=2$。よって $3=2H(P_K)$、従って $H(P_K)=3/2$。[相対高さの規格化](#def-bsd16-relative-height) により $H_K(P_K)=3$。高さは正なので [無限位数判定](#thm-bsd16-nontorsion) により無限位数である。
<!-- solution-end -->

<a id="bsd16-a4"></a>
### BSD16-A4. 完成L関数の微分
- Level: A

$N=11,D=-7$ でHeegner仮定を満たすとする。$L'(E/K,1)=2$ と仮定した場合の完成L関数の一次微分を求めよ。

<!-- solution-start -->
### 詳細解答

[二次体上の中心導関数と零点の位数](../BSD15/index.md#thm-bsd15-central-derivative) から $L(E/K,1)=0$。完成因子を $G$ とすれば積の微分の第一項 $G'(1)L(E/K,1)$ は零である。$\Gamma(1)=1$ より $G(1)=77/(4\pi^2)$ なので

$$
\Lambda'(E/K,1)=\frac{77}{4\pi^2}\cdot 2
=\frac{77}{2\pi^2}.
$$
<!-- solution-end -->

<a id="bsd16-b1"></a>
### BSD16-B1. 微分係数と写像次数の検算
- Level: B

モジュラー写像 $\phi$ の次数が5、引き戻し微分の係数が2とする。$\psi=[-3]\circ\phi$ の次数と微分係数を求め、式 $H(P_K)/\deg\phi$ が保たれることを示せ。数値は模型とする。

<!-- solution-start -->
### 詳細解答

[面積公式と倍数写像の計算](../BSD12/index.md#thm-bsd12-degree-area) により $[-3]$ の次数は9、微分の引き戻し係数は $-3$。よって $\deg\psi=9\cdot5=45$、符号付き係数は $-3\cdot2=-6$。トレースの各項に $[-3]$ が作用するので新しいトレースは $-3P_K$ である。[数体上の正規高さの性質](../BSD14/index.md#thm-bsd14-height-extension) により $H(-3P_K)=9H(P_K)$。従って

$$
\frac{H(-3P_K)}{\deg\psi}
=\frac{9H(P_K)}{45}=\frac{H(P_K)}5.
$$

また微分係数の二乗と次数の比も $36/45=4/5$ で不変である。
<!-- solution-end -->

<a id="bsd16-b2"></a>
### BSD16-B2. 符号と二次捻り
- Level: B

$w=+1$ で $L(E,1)=2$、$L_d'(1)=3$ と仮定する。Heegner仮定とGross–Zagier公式の条件を満たすとし、導関数、Heegner点の位数、無限位数の有理点を得る側を答えよ。

<!-- solution-start -->
### 詳細解答

[二次体上の中心導関数と零点の位数](../BSD15/index.md#thm-bsd15-central-derivative) から $w_d=-1$、$L_d(1)=0$。積の微分の残る項は

$$
L(E,1)L_d'(1)=2\cdot3=6.
$$

[無限位数判定](#thm-bsd16-nontorsion) より $P_K$ は無限位数。

[Heegnerトレースの和差と無限位数](../BSD14/index.md#prop-bsd14-sign-projection) より $R=P_K-\iota P_K$ が無限位数で $\iota R=-R$。

[二次捻りのGalois作用](../BSD15/index.md#thm-bsd15-twist-galois) の同型の逆写像

$$
(x,y)\mapsto(Dx,D\sqrt D\,y)
$$

で $R$ は捻り $E^{(D)}(\mathbb Q)$ の無限位数点へ移る。元の曲線の階数0まではこの議論からは従わない。
<!-- solution-end -->

<a id="bsd16-b3"></a>
### BSD16-B3. 一次微分が零になる仕組み
- Level: B

中心 $s=1$ の近くで符号正の因子が $a(s-1)^2+O((s-1)^3)$、符号負の因子が $b(s-1)+O((s-1)^2)$（$ab\ne0$）となる場合を考える。積の位数と導関数を求め、Gross–Zagier公式が適用できる場合に何が言えるか述べよ。

<!-- solution-start -->
### 詳細解答

$z=s-1$ と置くと積は

$$
(az^2+O(z^3))(bz+O(z^2))=abz^3+O(z^4).
$$

$ab\ne0$ なので位数は3、一次微分は0である。[Gross–Zagier係数の変換](#thm-bsd16-normalization) により $0=CH(P_K)$、$C>0$ なので $H(P_K)=0$。[数体上の正規高さの性質](../BSD14/index.md#thm-bsd14-height-extension) の高さ零の判定によりこのトレースは有限位数となる。解析的階数3から点の群の階数が3であることは本講の結果だけでは従わない。このTaylor模型は具体的な曲線の存在を主張しない。
<!-- solution-end -->

<a id="bsd16-b4"></a>
### BSD16-B4. 二つの面積の比較
- Level: B

模型として $m=8,c_M=2,B_f=6$ とする。$A_E$ と $I_f$ を求め、$D=-7,u=1$ の係数 $C$ を二つの表示で比較せよ。

<!-- solution-start -->
### 詳細解答

[引き戻し微分による次数の面積公式](../BSD12/index.md#thm-bsd12-degree-area) から $8A_E=2^2\cdot6=24$、$A_E=3$。第3節の $B_f=4\pi^2I_f$ から $I_f=3/(2\pi^2)$。従って [Gross–Zagier係数の変換](#thm-bsd16-normalization) の二つの表示は

$$
\frac{4\cdot3}{4\sqrt7}=\frac3{\sqrt7},
\qquad
\frac{16\pi^2\cdot3/(2\pi^2)}{8\sqrt7}
=\frac3{\sqrt7}.
$$

一致する。分子の積分値だけでなく次数が必要なことが分かる。
<!-- solution-end -->

<a id="bsd16-c1"></a>
### BSD16-C1. 非消滅から有理点の高さまで
- Level: C

本講のGross–Zagier公式の仮定の下で $w=-1,D=-7$、$u=1$ とする。計算入力として $A_E=\sqrt7,c_M=2,L'(E,1)=3,L_d(1)=2$ を仮定する。

1. $L'(E/K,1)$ と $H(P_K)$ を求めよ。
2. $S=P_K+\iota P_K$ が有理点であることと、その高さを求めよ。
3. 何が証明され、何がまだ証明されていないかを答えよ。

<!-- solution-start -->
### 詳細解答

[二次体上の中心導関数と零点の位数](../BSD15/index.md#thm-bsd15-central-derivative) により負符号側は $E$、正符号側は捻りである。従って $L'(E/K,1)=3\cdot2=6$。係数は

$$
C=\frac{4\sqrt7}{2^2\cdot1^2\sqrt7}=1.
$$

[Gross–Zagier係数の変換](#thm-bsd16-normalization) より $6=H(P_K)$。

$\iota^2$ は恒等写像であり、Galois作用は群法を保つので $\iota S=\iota P_K+P_K=S$。固定体は $\mathbb Q$ であり $S$ は有理点である。

$h_1=[H_1:K]$ を類数、$T=\phi(0)$ を有限位数のカスプ像とする。[Heegnerトレースの複素共役公式](../BSD14/index.md#thm-bsd14-trace-sign) で $w=-1$ を代入すれば

$$
S=2P_K+h_1T.
$$

$kT=O$ となる正整数 $k$ を選ぶと $kS=2kP_K$ である。

[数体上の正規高さの性質](../BSD14/index.md#thm-bsd14-height-extension) の二次性により

$$
k^2H(S)=H(kS)=H(2kP_K)=4k^2\cdot6.
$$

$k^2>0$ で割ると $H(S)=24$。よって $S$ は無限位数である。

この入力では $E$ の解析的階数は1、捻りは0であり、$E(K)$ と $E(\mathbb Q)$ の階数は少なくとも1と分かる。階数がちょうど1であること、捻りの算術的階数0、Tate–Shafarevich群の有限性や精密BSDの等式は、この公式の非零性だけからは結論できない。
<!-- solution-end -->

## 8. 参考文献と次講への接続

- [1] B. Gross, D. Zagier, [Heegner points and derivatives of L-series](https://wiki.epfl.ch/waldspurger/documents/gross-zagier.pdf), Invent. Math. 84 (1986), 225–320. 第I章 §6、特に (6.3)–(6.5)、第V章 §2、定理(2.1), pp.310–311。
- [2] R. J. Stroeker, J. Top, [On the equation Y²=(X+p)(X²+p²)](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-24/issue-3/On-the-Equation-Y2XpX2p2/10.1216/rmjm/1181072392.pdf), Rocky Mountain J. Math. 24 (1994), p.1151, 式(10)に続く高さの規約の注意。原点の因子に対応する高さとGross–Zagierの高さの比2を確認する箇所。
- [3] L. Cai, J. Shu, Y. Tian, [Explicit Gross–Zagier and Waldspurger formulae](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), Algebra Number Theory 8 (2014), 2523–2572, 定理1.1。

BSD17では無限位数のHeegner点から、環類の導手を変えて得る点の関係式と補助素数を使い、階数の上界を調べるためのGaloisコホモロジーの類を構成します。
