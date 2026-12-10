# BSD14 Heegner点のtrace・高さ・非零条件

## 1. 環類体で得た点を二次体へ降ろす

前講では [Heegner仮定](../BSD13/index.md#def-bsd13-heegner) の下で、楕円曲線 $E/\mathbb Q$ の導手 $N$ と虚二次体 $K$、その判別式 $D_K$ と [orderの導手](../BSD13/index.md#def-bsd13-order) $c$（$\gcd(c,ND_K)=1$）を固定しました。[向きを固定したCM点](../BSD13/index.md#def-bsd13-cm-point) を作り、[CM相互法則](../BSD13/index.md#thm-bsd13-reciprocity) によりその定義体が [環類体](../BSD13/index.md#def-bsd13-ring-class-field) $H_c$ に入ることを知りました。

以下では [newformに対応する最適商](../BSD12/index.md#thm-bsd12-optimal-quotient) から得る有理数体上のモジュラー写像 $\phi:X_0(N)\to E$ を使います。必要なら有理数体上の同種写像を合成し、$\phi(\infty)=O$ とします。$O$ は $E$ の加法の単位元です。

環類体の次数が大きくても、点の共役をすべて足せば $K$ 上の点が得られます。ここで足すのは座標ではなく [楕円曲線の加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) です。[結合法則](../../EC/EC2/index.md#thm-ec2-associativity) と [可換性](../../EC/EC2/index.md#prop-ec2-basic-laws) により有限個の点を順序によらず足せます。さらに複素共役に対する符号と高さを調べると、この点を有理数体上の階数の問題と結び付けられます。

## 2. 点の和による降下

有限Galois拡大 $L/F$ と $F$ 上の楕円曲線 $E$ を考えます。$\operatorname{Gal}(L/F)$ は $F$ を各点ごとに固定する $L$ の体自己同型の群です。$E(L)$ は $L$ に座標を持つ点と原点 $O$ の群で、$nP$ は点 $P$ の整数倍を表します。群法が $F$ 上で定義されているため、自己同型 $\sigma$ を座標に作用させると

$$
\sigma(P+Q)=\sigma P+\sigma Q,\qquad
\sigma O=O
$$

が成り立ちます。従って、共役の集合を入れ替えても総和が変わらないことを利用できます。

<a id="def-bsd14-point-trace"></a>

<!-- formal-statement-start -->
> **定義（楕円曲線点のトレース）**
> 有限Galois拡大 $L/F$ と楕円曲線 $E/F$ に対し、点 $P\in E(L)$ のトレースを次の群法による和とする。

$$
\operatorname{Tr}_{L/F} P
=\sum_{\sigma\in\operatorname{Gal}(L/F)}\sigma P.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd14-point-trace -->
**定義の確認**。二次拡大 $L/F$ で非自明な自己同型を $\tau$ とすると、二つの項は $P,\tau P$ です。

例えば $E:y^2=x^3-x$、$F=\mathbb Q$、$L=\mathbb Q(i)$、$P=(0,0)$ とします。$P$ は曲線上の点で、$\tau P=P$ です。

また [短Weierstrass曲線での反転](../../EC/EC2/index.md#def-ec2-inverse) により $-P=(0,-0)=P$ で $P\ne O$ なので $P$ は位数2。従ってトレースは $P+P=O$ です。元の点が非零であってもトレースが零となることを、群法で直接確認できました。
<!-- definition-example-end -->

<a id="thm-bsd14-trace-descent"></a>

<!-- formal-statement-start -->
> **定理（点のトレースによる降下と推移性）**
> 有限Galois拡大 $L/F$ と楕円曲線 $E/F$ に対し、点のトレースは群準同型 $E(L)\to E(F)$ を与える。中間体 $M$ が $F$ 上Galoisである場合には

$$
\operatorname{Tr}_{L/F}
=\operatorname{Tr}_{M/F}\circ\operatorname{Tr}_{L/M}.
$$

> また $P\in E(F)$ なら $\operatorname{Tr}_{L/F}P=[L:F]P$ である。
<!-- formal-statement-end -->

### 証明の見取り図

Galois群の左乗法は群全体を並べ替えます。これが固定性の理由です。中間体を挟む場合には、Galois群の剰余類ごとに和をまとめれば二段のトレースになります。

<!-- proof-start -->
### 証明

$G=\operatorname{Gal}(L/F)$ と置きます。任意の $\rho\in G$ について

$$
\rho\left(\sum_{\sigma\in G}\sigma P\right)
=\sum_{\sigma\in G}(\rho\sigma)P
=\sum_{\gamma\in G}\gamma P.
$$

最後の等式は $\sigma\mapsto\rho\sigma$ が全単射であるためです。従って和は $G$ に固定され、原点でなければ座標が固定体 $F$ に属します。原点も $F$ 上の点です。

加法との可換性は各 $\sigma$ が群法を保存することから

$$
\operatorname{Tr}_{L/F}(P+Q)
=\sum_{\sigma\in G}(\sigma P+\sigma Q)
=\operatorname{Tr}_{L/F}P+\operatorname{Tr}_{L/F}Q
$$

となります。次に $J=\operatorname{Gal}(L/M)$ とします。$M/F$ がGaloisなので $J$ は正規部分群で、$G/J$ は $\operatorname{Gal}(M/F)$ と同型です。各剰余類の代表元を $r_i$ とすると、各 $\sigma\in G$ はただ一通り $r_i j$（$j\in J$）と書けます。よって

$$
\sum_{\sigma\in G}\sigma P
=\sum_i r_i\left(\sum_{j\in J}jP\right).
$$

内側の和は今証明した固定性から $E(M)$ に属します。そこでは $r_i$ の作用はその $M$ への制限だけで決まるので、外側の和は $\operatorname{Tr}_{M/F}$ です。最後に $P\in E(F)$ なら全ての項が $P$ となり、項数は $[L:F]$ です。
<!-- proof-end -->

## 3. Heegner点と類数による和

以下 $\mathcal O=\mathcal O_c$ とし、上線は複素共役を表すものとします。[Heegner仮定からの巡回格子商](../BSD13/index.md#thm-bsd13-cyclic) で構成した $\mathfrak n\bar{\mathfrak n}=N\mathcal O$ を満たす可逆整イデアル $\mathfrak n$ を固定します。$\operatorname{Pic}(\mathcal O_c)$ は [orderのイデアル類群](../BSD13/index.md#def-bsd13-pic)、$[\mathfrak a]$ は可逆分数イデアル $\mathfrak a$ の類を表します。[環類体のArtin対応](../BSD13/index.md#thm-bsd13-ring-class) と [CM相互法則](../BSD13/index.md#thm-bsd13-reciprocity) は、CM点の共役をイデアル類で列挙する手段を与えます。モジュラー写像を適用した後、その共役を加えるのが本講の構成です。

<a id="def-bsd14-heegner-trace"></a>

<!-- formal-statement-start -->
> **定義（Heegner点とそのトレース）**
> $E/\mathbb Q$、その導手 $N$、Heegner仮定を満たす虚二次体 $K$、$\gcd(c,ND_K)=1$ の導手 $c$、向きを固定したCM点 $x_c=x_c(\mathcal O_c)$ および上記の基点付きモジュラー写像 $\phi$ を取る。環類体上のHeegner点 $P_c$ とそのトレース $Q_c$ を

$$
P_c=\phi(x_c)\in E(H_c),\qquad
Q_c=\operatorname{Tr}_{H_c/K}P_c\in E(K)
$$

> とする。$c=1$ の場合の $Q_1$ を以下 $Q_K$ とも書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd14-heegner-trace -->
**定義の確認**。[BSD11の導手11の曲線](../BSD11/index.md) $E:y^2+y=x^3-x^2-10x-20$ を取ります。$N=11$、$K=\mathbb Q(\sqrt{-7})$、$c=1$ とします。前講の判別式は $D_K=-7$ なので $\gcd(1,77)=1$ です。前講の [巡回格子商の構成](../BSD13/index.md#thm-bsd13-cyclic) では $\omega=(1+\sqrt{-7})/2$ とし、法11の相異なる根5, 7から $\mathfrak n=(11,\omega-5)$ を選べました。従ってHeegner仮定を満たします。

ここでは類数も判定できます。整数環 $\mathbb Z+\mathbb Z\omega$ の元への近似を考え、任意の複素数 $z$ に対し、まず虚部の誤差が $\sqrt7/4$ 以下となる整数 $b$ を選びます。次に実部の誤差が $1/2$ 以下となる整数 $a$ を選べば

$$
|z-a-b\omega|^2\le \frac14+\frac7{16}=\frac{11}{16}<1.
$$

非零整数環の元 $\beta$ で整数環の元 $\alpha$ を割るとき $z=\alpha/\beta$ とします。ここで体ノルムを $N_{K/\mathbb Q}(u)=u\bar u=|u|^2$ と書き、導手 $N$ と区別します。商を $q=a+b\omega$、余りを $r=\alpha-\beta q$ とすれば

$$
N_{K/\mathbb Q}(r)
=|\beta|^2|z-q|^2
\le \frac{11}{16}N_{K/\mathbb Q}(\beta)
<N_{K/\mathbb Q}(\beta).
$$

ノルムによるEuclid除法が成立し、任意の非零イデアルの最小正ノルム元で他の元を割ると余りが零となるため、全イデアルは主イデアルです。類数は1です。

[環類体のArtin対応](../BSD13/index.md#thm-bsd13-ring-class) より $[H_1:K]=1$、すなわち $H_1=K$。前講のCM相互法則と有理数体上の写像 $\phi$ によって $P_1=\phi(x_1)\in E(K)$ となり、Galois群が自明なので [点のトレース](#def-bsd14-point-trace) は恒等写像です。従って $Q_K=P_1$ です。ここまでで点の定義体とトレースの項数が決まりましたが、点の位数はまだ計算していません。
<!-- definition-example-end -->

<a id="prop-bsd14-class-sum"></a>

<!-- formal-statement-start -->
> **命題（イデアル類によるHeegnerトレース表示）**
> 上記のHeegner点の設定で $h_c=|\operatorname{Pic}(\mathcal O_c)|$ とすると

$$
Q_c=\sum_{[\mathfrak a]\in\operatorname{Pic}(\mathcal O_c)}
\phi(x_c(\mathfrak a)).
$$

> 和は $h_c=[H_c:K]$ 項からなり、出発点を同じ向きの任意の $x_c(\mathfrak b)$ に置き換えても変わらない。
<!-- formal-statement-end -->

### 証明の見取り図

Artin対応はイデアル類と自己同型を一対一に結び付けます。各自己同型で出発イデアルの類を掛け替えると全類を一度ずつ通ります。

<!-- proof-start -->
### 証明

[環類体のArtin対応](../BSD13/index.md#thm-bsd13-ring-class) により $G_c=\operatorname{Gal}(H_c/K)$ の元を $\operatorname{Art}([\mathfrak d])$ と書けます。有理数体上の射 $\phi$ はGalois作用と可換なので、[CM相互法則](../BSD13/index.md#thm-bsd13-reciprocity) から

$$
\operatorname{Art}([\mathfrak d])\phi(x_c(\mathfrak b))
=\phi(x_c(\mathfrak d^{-1}\mathfrak b)).
$$

写像 $[\mathfrak d]\mapsto[\mathfrak d^{-1}\mathfrak b]$ はイデアル類群の置換です。従って全自己同型にわたって和を取ると、右辺は出発類 $[\mathfrak b]$ によらず表示した和になります。項数はArtin同型により $h_c$ です。
<!-- proof-end -->

CM点自体は全類で相異なりますが、$\phi$ の像が相異なるとは限りません。和を取るときは、像が重複しても各イデアル類の項を残します。例えば3類の像がすべて同じ点 $R$ である場合、和は $3R$ であり、重複を除いた $R$ とは一般に異なります。

## 4. 複素共役で何が変わるか

$K$ は虚二次体なので複素共役 $\iota$ は $K$ の非自明な $\mathbb Q$-自己同型です。格子で定義したCM点を共役にすると、$\mathfrak a$ とともに $\mathfrak n$ の向きが入れ替わります。これを元の向きの点に戻すには、巡回同種写像を双対に取り直す必要があります。

まず [双対同種写像](../../EC/EC4/index.md#def-ec4-dual) と [双対同種写像の合成と次数](../../EC/EC4/index.md#thm-ec4-dual-degree) を格子で具体化します。

巡回同種写像 $\pi:A\to A/C$（$|C|=N$）に対し、商の側から $A$ への写像 $\pi^\vee$ を $\pi^\vee(\pi(P))=NP$ と定めます。$NP$ は $P$ の代表元に依存しません。

複素格子では $A=\mathbb C/\Lambda$、$A/C=\mathbb C/\Lambda'$ として

$$
\Lambda\subset\Lambda',\qquad N\Lambda'\subset\Lambda
$$

であり、$\pi^\vee$ は $z\mapsto Nz$ による写像です。

核は $Nz\in\Lambda$ となる $z$ の $\Lambda'$ を法とした類、すなわち $(N^{-1}\Lambda)/\Lambda'$ です。[双対同種写像の合成と次数](../../EC/EC4/index.md#thm-ec4-dual-degree) より位数は $N$、巡回性は次の格子表示で確認します。

[複素モジュラー曲線](../../MF/MF4/index.md#def-mf4-modular-curve) の非カスプ部分は上半平面 $\mathbb H=\{z\in\mathbb C:\operatorname{Im}z>0\}$ を合同部分群 $\Gamma_0(N)$ で割った空間です。[巡回部分群付き複素楕円曲線の分類](../../MF/MF4/index.md#prop-mf4-complex-moduli) により、格子と指定巡回部分群で同じ点を表示できます。双対を取る操作がこの商の上でどの変換になるかを調べます。

<a id="def-bsd14-fricke-curve"></a>

<!-- formal-statement-start -->
> **定義（モジュラー曲線のFricke対合）**
> $N\ge1$ に対し、$X_0(N)$ 上で上半平面の座標を

$$
z\longmapsto-\frac1{Nz}
$$

> と変換する写像を $w_N$ とする。カスプにも延長し、$w_N(\infty)=0$ とする。カスプ以外では巡回同種写像の同型類を、その双対の同型類へ送る。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd14-fricke-curve -->
**定義の確認**。[主要な合同部分群](../../MF/MF4/index.md#def-mf4-congruence-subgroups) の定義により $\Gamma_0(N)$ は、次の条件を満たす整数行列の群です。

$$
\gamma=\begin{pmatrix}a&b\\d_1&d\end{pmatrix},
\qquad ad-bd_1=1,\quad N\mid d_1.
$$

行列は上半平面への分数一次変換 $z\mapsto(az+b)/(d_1z+d)$ を表します。$w_N$ を表す行列を $W=\begin{pmatrix}0&-1\\N&0\end{pmatrix}$ と置きます。$\operatorname{Im}(-1/(Nz))=\operatorname{Im}(z)/(N|z|^2)>0$ なので上半平面を保ちます。

同じ点を表す $z$ と $\gamma z$ が変換後も同じ軌道に入ることを確かめるために、$W\gamma z=(W\gamma W^{-1})(Wz)$ の共役行列を計算します。$W^{-1}=\begin{pmatrix}0&1/N\\-1&0\end{pmatrix}$ なので

$$
W\gamma W^{-1}=
\begin{pmatrix}d&-d_1/N\\-Nb&a\end{pmatrix}
\in\Gamma_0(N).
$$

成分は全て整数、下左成分は $N$ の倍数、行列式は $ad-bd_1=1$ です。従って変換は商の上で定まります。$I$ を2次単位行列とすると $W^2=-NI$ は分数一次変換として座標を変えないので2回適用すると元の点に戻り、$0,\infty$ は交換されます。分数一次変換は有理数のカスプへも延長します。

[巡回部分群付き複素楕円曲線の分類](../../MF/MF4/index.md#prop-mf4-complex-moduli) の表示で $\Lambda=\mathbb Z+\mathbb Z z$、$C=\langle 1/N\rangle$ とします。商格子は $\Lambda'=(1/N)\mathbb Z+\mathbb Z z$ です。

双対の核は $(N^{-1}\Lambda)/\Lambda'$ で、$z/N$ が生成する位数 $N$ の巡回群です（$kz/N\in\Lambda'$ となるには $N\mid k$）。

格子を $1/z$ 倍すれば $\Lambda'/z=\mathbb Z+\mathbb Z(-1/(Nz))$、核の生成元は $1/N$。従って双対への操作は上の座標変換そのものです。
<!-- definition-example-end -->

<a id="prop-bsd14-conjugate-cm"></a>

<!-- formal-statement-start -->
> **命題（CM点の複素共役と向きの反転）**
> Heegner仮定および前講のorder・向きの選択の下で、可逆分数イデアル $\mathfrak a$ に対応するCM点について

$$
\iota x_c(\mathfrak a)
=w_N x_c(\mathfrak n\bar{\mathfrak a})
$$

> が成立する。右辺の $x_c$ は元の向き $\mathfrak n$ を使っている。
<!-- formal-statement-end -->

### 証明の見取り図

元の格子商を複素共役にすると向きが $\bar{\mathfrak n}$ に変わります。一方、出発イデアルを $\mathfrak n\bar{\mathfrak a}$ にしてから双対を取ると、同じ出発格子と終点格子になります。

<!-- proof-start -->
### 証明

[向きを固定したCM点](../BSD13/index.md#def-bsd13-cm-point) の格子商を複素共役すると、左辺は

$$
\mathbb C/\bar{\mathfrak a}
\longrightarrow\mathbb C/\bar{\mathfrak n}^{-1}\bar{\mathfrak a}
$$

の同型類です。右辺について、まず $\mathfrak b=\mathfrak n\bar{\mathfrak a}$ と置けば元の向きの写像は

$$
\mathbb C/\mathfrak b
\longrightarrow\mathbb C/\mathfrak n^{-1}\mathfrak b.
$$

双対は後者から前者への $N$ 倍写像です。終点側を $1/N$ 倍の格子で表示し直すと、双対は包含から得られる

$$
\mathbb C/\mathfrak n^{-1}\mathfrak b
\longrightarrow\mathbb C/N^{-1}\mathfrak b
$$

になります。[前講の巡回格子商](../BSD13/index.md#thm-bsd13-cyclic) で証明した積関係 $\mathfrak n\bar{\mathfrak n}=N\mathcal O$ を使うと

$$
\mathfrak n^{-1}\mathfrak b=\bar{\mathfrak a},
\qquad
N^{-1}\mathfrak b=\bar{\mathfrak n}^{-1}\bar{\mathfrak a}.
$$

従って左辺の格子商と一致します。
<!-- proof-end -->

次に曲線 $E$ 側で $w_N$ が何をするかを調べます。$\phi$ がカスプ $\infty$ を原点に送っても、$w_N$ は $\infty$ を $0$ に送ります。このため符号だけでなく点 $T=\phi(0)$ が加わります。[解析接続と関数等式](../../EC/EC10/index.md#thm-ec10-modularity-consequences) の符号を $w_E$ と書きます。BSD11の第2節と同じ規約で $\Lambda(E,s)=w_E\Lambda(E,2-s)$ です。

<a id="thm-bsd14-fricke-image"></a>

<!-- formal-statement-start -->
> **定理（モジュラー写像のFricke変換と平行移動）**
> $E/\mathbb Q$ の導手を $N$、対応する重さ2のnewformを $f$、曲線の関数等式の符号を $w_E\in\{1,-1\}$ とする。上記の基点付きモジュラー写像 $\phi$ に対し、$T=\phi(0)$ と置けば全ての $x\in X_0(N)(\mathbb C)$ について

$$
\phi(w_N x)=-w_E\phi(x)+T
$$

> が成立する。また $T$ は有限位数点である。
<!-- formal-statement-end -->

### 証明の見取り図

Fricke変換はモジュラー形式に対応する正則1形式に $-w_E$ を掛けます。従って局所積分座標で二つの引き戻しが符号を除いて一致し、対応する写像の和（または差）は定数になります。定数はカスプ $\infty$ で評価します。有限位数性にはカスプの差に関する Manin–Drinfeld の定理を使います。

<!-- proof-start -->
### 証明

[Fricke変換と完成L関数の関数等式](../../MF/MF6/index.md#thm-mf6-functional-equation) を重さ2に適用し、[Fricke作用](../../MF/MF6/index.md#def-mf6-fricke) により $g=f|_2 W_N$ と書くと

$$
\Lambda(f,s)=-\Lambda(g,2-s).
$$

一方 $f$ は $E$ に対応するレベル $N$ の重さ2・自明指標のnewformです。[局所因子の一致からL関数の一致へ](../../EC/EC11/index.md#thm-ec11-euler-factor-identity) により $L(f,s)=L(E,s)$ で、完成因子も共通です。[解析接続と関数等式](../../EC/EC10/index.md#thm-ec10-modularity-consequences) により $\Lambda(f,s)=w_E\Lambda(f,2-s)$ です。両式を比較し、$t=2-s$ と置くと

$$
-\Lambda(g,t)=w_E\Lambda(f,t).
$$

$t$ は複素変数全体を動くので、変数名を $s$ に戻して $\Lambda(g,s)=-w_E\Lambda(f,s)$ です。十分右の絶対収束半平面の実数 $s$ では、共通の完成因子 $N^{s/2}(2\pi)^{-s}\Gamma(s)$ は正で零でないので、これを除くと $L(g,s)=-w_E L(f,s)$ です。差のDirichlet級数を $\sum_{n\ge1}d_n n^{-s}=0$ とします。非零係数があればその最小添字を $m$ とし、実数 $s$ を十分大きくして

$$
0=d_m+\sum_{n>m}d_n(m/n)^s
$$

と書けます。絶対収束する固定の $s_0$ に対し、$s\ge s_0$ では各項を $|d_n|(m/n)^{s_0}$ で抑えられ、この総和は有限です。$s\to\infty$ で各 $n>m$ の項が零に近付くため、和の極限も零です。従って $d_m=0$ となって矛盾します。よって全Fourier係数が一致し、$g=-w_E f$ が得られます。

[重さ2のカスプ形式と正則微分](../../MF/MF4/index.md#thm-mf4-weight-two-differentials) の対応で $\eta_f=2\pi i f(z)\,dz$ とします。$z$ は上半平面上の複素変数、$N$ は固定した正整数です。$u=w_N(z)=-1/(Nz)$ と置けば

$$
\frac{du}{dz}=\frac1{Nz^2},\qquad du=\frac{1}{Nz^2}\,dz .
$$

従って引き戻し $w_N^*\eta_f$ は $2\pi i f(u)\,du$ に $u=w_N(z)$ と上の微分を代入したものです。また重さ2のFricke作用は $g(z)=(Nz^2)^{-1}f(-1/(Nz))$ なので

$$
w_N^*\eta_f
=2\pi i f\left(-\frac1{Nz}\right)\frac{dz}{Nz^2}
=-w_E\eta_f.
$$

[モジュラー写像の微分の規格化](../BSD12/index.md#thm-bsd12-optimal-quotient) により、$E$ の非零不変微分 $\omega_E$ の引き戻しは $\phi^*\omega_E=k\eta_f$（$k\ne0$）です。従って $(\phi\circ w_N)^*\omega_E=-w_E\phi^*\omega_E$ です。

[群としての一様化](../../EC/EC3/index.md#thm-ec3-group-uniformization) における局所積分座標では加法が座標の和、逆元が符号反転、不変微分が定数倍の $dz$ になります。そこで

$$
F(x)=\phi(w_Nx)+w_E\phi(x)
$$

と置くと、不変微分は加法で和、整数倍 $w_E$ で $w_E$ 倍になるので

$$
F^*\omega_E
=(\phi\circ w_N)^*\omega_E+w_E\phi^*\omega_E=0.
$$

局所積分座標での導関数は零です。局所的に定数であり、$X_0(N)(\mathbb C)$ は連結なので $F$ は一定です。

$x=\infty$ では $\phi(\infty)=O$、$w_N(\infty)=0$ なので $F(\infty)=T$。従って所望の等式を得ます。なお $w_N^2=1$ なので、得た式を二度適用すると

$$
\phi(x)=(-w_E)^2\phi(x)+(1-w_E)T.
$$

従って $(1-w_E)T=O$。$w_E=-1$ なら $2T=O$ が既に従います。$w_E=1$ のときはこの式から有限位数性は出ないため、次の外部入力を用います。

Manin–Drinfeld の定理（参考文献[2]、第2章第9節）によれば、$X_0(N)$ の任意の二つのカスプの差の類は $J_0(N)$ で有限位数です。ここでは $0,\infty$ を代入し、$[0]-[\infty]$ が有限位数となります。[最適商の構成](../BSD12/index.md#thm-bsd12-optimal-quotient) によって $\phi$ は基点付きJacobian写像と群準同型の合成です。従って $m([0]-[\infty])=0$ ならその像についても $mT=O$ となります。これはカスプの差に関する外部定理の適用であって、微分の計算だけから有限位数性を結論したものではありません。
<!-- proof-end -->

## 5. トレースの複素共役と符号

イデアル類の集合を共役したあと $\mathfrak n$ を掛ける操作は、類群の置換です。このためトレースでは個々の点の並びを追跡する必要がなく、Fricke変換に伴う符号と定数項だけが残ります。有限位数部分群 $E(K)_{\mathrm{tors}}$ は、ある正整数倍が原点になる点の集合です。二つの点をそれぞれ消す整数の積はその和も消すので、これは加法部分群です。

<a id="thm-bsd14-trace-sign"></a>

<!-- formal-statement-start -->
> **定理（Heegnerトレースの複素共役公式）**
> 第3節のHeegner点の設定で、$h_c=[H_c:K]$、$T=\phi(0)$、$\iota$ を複素共役、$w_E$ を $E/\mathbb Q$ の関数等式の符号とする。このとき

$$
\iota Q_c=-w_EQ_c+h_cT.
$$

> 特に有限位数部分群 $E(K)_{\mathrm{tors}}$ を法として $\iota Q_c\equiv-w_EQ_c$ である。
<!-- formal-statement-end -->

### 証明の見取り図

[イデアル類によるHeegnerトレース表示](#prop-bsd14-class-sum) に複素共役を施し、[CM点の複素共役と向きの反転](#prop-bsd14-conjugate-cm) で元の向きに戻します。[モジュラー写像のFricke変換と平行移動](#thm-bsd14-fricke-image) の定数項は各類に一度ずつ現れます。

<!-- proof-start -->
### 証明

$\phi$ は $\mathbb Q$ 上で定義されているので $\iota\phi(x)=\phi(\iota x)$ です。[イデアル類によるHeegnerトレース表示](#prop-bsd14-class-sum)、[CM点の複素共役と向きの反転](#prop-bsd14-conjugate-cm)、[モジュラー写像のFricke変換と平行移動](#thm-bsd14-fricke-image) を順に使うと

$$
\begin{aligned}
\iota Q_c
&=\sum_{[\mathfrak a]}\phi(\iota x_c(\mathfrak a))\\
&=\sum_{[\mathfrak a]}\phi(w_N x_c(\mathfrak n\bar{\mathfrak a}))\\
&=\sum_{[\mathfrak a]}\bigl(-w_E\phi(x_c(\mathfrak n\bar{\mathfrak a}))+T\bigr).
\end{aligned}
$$

複素共役はorderを保つので、可逆イデアルと主イデアルをそれぞれ保ち、類群上の全単射となります。そこに $[\mathfrak n]$ を掛ける操作も全単射です。従って第一項の和は $-w_EQ_c$、第二項は $h_cT$ です。

左辺と $Q_c$ は $E(K)$ に属するので、$h_cT=\iota Q_c+w_EQ_c$ も $E(K)$ に属します。さらに $T$ は有限位数点なので $h_cT\in E(K)_{\mathrm{tors}}$。これが剰余での合同式を与えます。
<!-- proof-end -->

式の符号を使いやすくするため、任意の $R\in E(K)$ に対して

$$
R^+=R+\iota R,\qquad R^-=R-\iota R
$$

と置きます。$\iota^2=1$ から $\iota R^+=R^+$、$\iota R^-=-R^-$ です。従って $R^+\in E(\mathbb Q)$。一方、$R^-$ は共役で逆元になる点です。両者の和は $2R$ であり、群の上で2で割れるとは限らないことに注意します。

<a id="prop-bsd14-sign-projection"></a>

<!-- formal-statement-start -->
> **命題（Heegnerトレースの和差と無限位数）**
> 上の設定で $Q_c^\pm=Q_c\pm\iota Q_c$ とする。次が成り立つ。

$$
\begin{aligned}
Q_c^+&=(1-w_E)Q_c+h_cT,\\
Q_c^-&=(1+w_E)Q_c-h_cT.
\end{aligned}
$$

> $w_E=-1$ のとき、$Q_c^-$ は有限位数であり、$Q_c$ が無限位数であることと $Q_c^+\in E(\mathbb Q)$ が無限位数であることは同値である。$w_E=1$ のときは $Q_c^+$ が有限位数で、$Q_c$ が無限位数であることと $Q_c^-$ が無限位数であることが同値である。
<!-- formal-statement-end -->

### 証明の見取り図

複素共役公式に従って和差を計算すると一方は有限位数項だけになり、他方には $2Q_c$ が残ります。

<!-- proof-start -->
### 証明

[Heegnerトレースの複素共役公式](#thm-bsd14-trace-sign) を代入すると二つの表示を得ます。

$mT=O$ となる正整数 $m$ を選びます。$w_E=-1$ なら $Q_c^-=-h_cT$ なので $mQ_c^-=O$ です。また $Q_c^+=2Q_c+h_cT$。$Q_c$ が有限位数なら $Q_c^+$ も有限位数です。

逆に $nQ_c^+=O$ なら $mnQ_c^+=2mnQ_c=O$ なので $Q_c$ は有限位数です。

$w_E=1$ のときも表示から $mQ_c^+=O$、$mQ_c^-=2mQ_c$ となり、同じ整数倍の議論で結論を得ます。
<!-- proof-end -->

例えば $w_E=1$、$h_c=3$、$5T=O$ と分かっているなら、$Q_c^+=3T$ は有限位数で、$5Q_c^-=10Q_c$ です。従って点が無限位数なら反不変の部分からその情報を取り出せます。後の二次捻りとの接続に必要なのはこの符号です。

## 6. 数体上の高さで無限位数を判定する

[EC5の正規高さ](../../EC/EC5/index.md#def-ec5-canonical-height) と [BSD2の正規高さの平行四辺形則と二次性](../BSD2/index.md#thm-bsd2-parallelogram) は有理点について議論しました。ここでは $K$ や $H_c$ 上の点が対象なので、同じ有理数の高さを座標にそのまま代入できません。代数的数に対する絶対対数高さを使って拡張します。

代数的数 $\alpha$ の既約な原始整数係数多項式を $a\prod_{i=1}^d(X-\alpha_i)$（$a>0$、係数の最大公約数は1）と書きます。絶対対数高さは

$$
h(\alpha)=\frac{\log a+\sum_{i=1}^d\log\max(1,|\alpha_i|)}{d}
$$

です（参考文献[3] 第VIII章第5節の絶対高さと同じ規格化）。

例えば $\alpha=\sqrt2$ なら $d=2,a=1$、二根の絶対値はともに $\sqrt2$ なので $h(\sqrt2)=\frac12\log2$ です。

有理数 $\alpha=u/v$（既約、$v>0$）では $d=1,a=v$、従って $h(u/v)=\log\max(|u|,v)$ となり [有理数の対数的高さ](../../EC/EC5/index.md#def-ec5-rational-height) と一致します。原始最小多項式は共役を取っても同じなので $h(\sigma\alpha)=h(\alpha)$ です。

ここで $h$ は代数的数の対数高さ、$h_x$ は点の座標の対数高さ、$H$ は点の正規高さの2倍です。EC5で有理数の乗法的高さにも用いた大文字 $H$ とは区別します。

<a id="def-bsd14-number-field-height"></a>

<!-- formal-statement-start -->
> **定義（数体上の正規高さのBSD規格化）**
> 数体 $F$ 上の楕円曲線 $E$ のWeierstrass座標について、$P\in E(F)$ に対して $h_x(P)=h(x(P))$、$h_x(O)=0$ とする。正規高さを本講では

$$
H(P)=2\widehat h(P)
=\lim_{j\to\infty}4^{-j}h_x(2^jP)
$$

> と規格化する。極限の存在は次の引用定理による。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd14-number-field-height -->
**定義の確認**。$E:y^2=x^3-x$ の $P=(0,0)$ は位数2でした。$j\ge1$ では $2^jP=O$、従って極限の項は全て0です。よって $H(P)=0$ であり、$P\ne O$ でも高さが零となる例です。有理点に制限すれば $h_x$ が従来の高さと一致するので、[BSD2の規格化](../BSD2/index.md#thm-bsd2-parallelogram) を変えていません。
<!-- definition-example-end -->

<a id="thm-bsd14-height-extension"></a>

<!-- formal-statement-start -->
> **定理（数体上の正規高さの性質：引用）**
> 数体 $F$ 上の楕円曲線 $E$ と任意の点 $P,R\in E(F)$ について、上記の極限は存在し、$H(P)\ge0$ である。さらに $E$ のWeierstrassモデルに依存する定数 $C\ge0$ が存在して $|H(P)-h_x(P)|\le C$ となる。また

$$
H(P)=0\ \Longleftrightarrow\ P\in E(F)_{\mathrm{tors}},
\qquad H(nP)=n^2H(P)\quad(n\in\mathbb Z).
$$

> 偏極

$$
B(P,R)=\frac{H(P+R)-H(P)-H(R)}2
$$

> は対称（$B(P,R)=B(R,P)$）かつ各変数について整数双線形（加法と整数倍を保つ）で、$B(P,P)=H(P)$ である。
<!-- formal-statement-end -->

これは Néron–Tate の高さの定理の数体版（参考文献[3] 第VIII章第9節、定理9.3）を、座標の絶対対数高さによる極限に合わせて $2\widehat h$ として引用したものです。[EC5の正規高さの存在とtorsion判定](../../EC/EC5/index.md#thm-ec5-canonical-height) と [BSD2の高さペアリングの双線形性](../BSD2/index.md#thm-bsd2-height-pairing) の有理点の場合を数体に拡張する入力です。引用定理の有界差と二次性を使うと、有限位数性の判定を自分で導けます。$mP=O$ なら $m^2H(P)=H(O)=0$ なので $H(P)=0$。逆向きでは、座標が固定した数体に属することが効きます。

### 高さ零なら有限位数になる理由

<!-- proof-start -->
### 証明

まず数体 $F$ の次数を $D=[F:\mathbb Q]$ とします。$F$ の元 $\alpha$ の絶対対数高さが $h(\alpha)\le C$ なら、先の原始最小多項式の次数 $d$ は $D$ 以下であり、

$$
a\prod_{i=1}^d\max(1,|\alpha_i|)
=\exp(dh(\alpha))\le \exp(DC).
$$

各係数は根の積の和です。$X^{d-k}$ の係数の絶対値は、$k$ 個の根の積を含む $\binom{d}{k}$ 項を三角不等式で評価して

$$
\left|a(-1)^k\sum_{i_1<\cdots<i_k}
\alpha_{i_1}\cdots\alpha_{i_k}\right|
\le \binom{d}{k}\exp(DC).
$$

従って次数にも整数係数にも上界があり、候補多項式は有限個、その根も有限個です。このように固定数体で高さが有界な数は有限個になります。Weierstrass方程式は $y$ について2次式なので、各 $x$ 座標に対する $y$ の候補も高々2個です。原点を加えても $h_x$ が有界な点は有限個です。

$H(P)=0$ と仮定すると、二次性から全ての整数 $n$ について $H(nP)=0$。有界差の評価により $h_x(nP)\le C$ です。

従って $nP$（$n\ge0$）の集合は有限であり、ある $n>m\ge0$ について $nP=mP$ となります。

両辺から $mP$ を引くと $(n-m)P=O$、従って $P$ は有限位数です。
<!-- proof-end -->

有界差を使わず、極限が零というだけで座標の候補が有限と結論することはできません。また次数の上界を落とすと、例えば相異なる1の根はどれも高さ零で無限個存在するため、上の有限性論証は成立しません。

$S$ が有限位数で $mS=O$ なら、[数体上の正規高さの性質](#thm-bsd14-height-extension) の双線形性から $mB(P,S)=B(P,mS)=0$、従って $B(P,S)=0$。このことと $H(S)=0$ から $H(P+S)=H(P)$ です。カスプの像のような有限位数点は正規高さに寄与しません。

<a id="prop-bsd14-height-invariance"></a>

<!-- formal-statement-start -->
> **命題（正規高さのGalois不変性）**
> $E/\mathbb Q$ と代数的点 $P,R\in E(\overline{\mathbb Q})$ に対し、任意の $\mathbb Q$ を固定する自己同型 $\sigma$ について

$$
H(\sigma P)=H(P),\qquad
B(\sigma P,\sigma R)=B(P,R).
$$
<!-- formal-statement-end -->

### 証明の見取り図

倍加した座標の高さを比べます。絶対対数高さは共役を取っても変化しないため、極限も変化しません。

<!-- proof-start -->
### 証明

$E$ の方程式と群法は $\mathbb Q$ 上なので $2^j(\sigma P)=\sigma(2^jP)$。原点でない場合の $x$ 座標は $x(\sigma(2^jP))=\sigma(x(2^jP))$ です。絶対対数高さの共役不変性、原点での $h_x=0$ から全ての $j$ について

$$
4^{-j}h_x(2^j(\sigma P))
=4^{-j}h_x(2^jP).
$$

[数体上の正規高さの性質](#thm-bsd14-height-extension) により、両辺の極限が存在して等しくなります。偏極の定義に $\sigma P,\sigma R$ を代入し、$\sigma P+\sigma R=\sigma(P+R)$ にもこの等式を適用すれば第二の等式を得ます。
<!-- proof-end -->

## 7. トレースの高さと相殺の検出

各共役の高さが同じであっても、それを加えただけではトレースの高さになりません。点の和の高さには二点の交差項が含まれるからです。

<a id="thm-bsd14-trace-height"></a>

<!-- formal-statement-start -->
> **定理（トレースの高さと共役ペアリング）**
> $E/\mathbb Q$、有限Galois拡大 $L/F$（$F$ は数体）、$G=\operatorname{Gal}(L/F)$、$d=|G|$、$P\in E(L)$ とする。$Q=\operatorname{Tr}_{L/F}P$ に対し

$$
H(Q)=\sum_{\sigma,\tau\in G}B(\sigma P,\tau P)
=d\sum_{\gamma\in G}B(P,\gamma P).
$$

> 特に $Q$ が無限位数であることは右辺が正であることと同値である。
<!-- formal-statement-end -->

### 証明の見取り図

高さを自己ペアリングに直し、双線形性で和を展開します。Galois不変性で各行を単位元の行に移せるので、行の和はすべて同じになります。

<!-- proof-start -->
### 証明

[数体上の正規高さの性質](#thm-bsd14-height-extension) により $H(Q)=B(Q,Q)$ で、整数双線形性を二回適用すると

$$
B\left(\sum_\sigma\sigma P,\sum_\tau\tau P\right)
=\sum_{\sigma,\tau}B(\sigma P,\tau P).
$$

[正規高さのGalois不変性](#prop-bsd14-height-invariance) を使います。$F$ は数体なので $L$ の自己同型は $\mathbb Q$ を固定し、代数閉包への延長が取れます。両点は $L$ 上にあるので延長の選択に依存しません。$\sigma^{-1}$ を両方の点に作用させれば

$$
B(\sigma P,\tau P)=B(P,\sigma^{-1}\tau P).
$$

固定した $\sigma$ について $\gamma=\sigma^{-1}\tau$ は $G$ 全体を一度ずつ走ります。従って各行は $\sum_{\gamma}B(P,\gamma P)$ であり、行数 $d$ を掛けた式になります。最後の同値は $H(Q)\ge0$ と高さ零の判定から従います。
<!-- proof-end -->

二次拡大では共役を $P,\tau P$ とすれば

$$
H(P+\tau P)=2H(P)+2B(P,\tau P).
$$

$\tau P=-P$ なら $B(P,-P)=-H(P)$ なので右辺は0です。無限位数点であっても、共役和で情報が完全に相殺される場合があります。逆に $\tau P=P$ なら右辺は $4H(P)$ です。

具体例として $E:y^2=x^3-2$、$R=(3,5)$ を取ります。$5^2=3^3-2$ なので曲線上の点です。

[Nagell–Lutz定理](../../EC/EC5/index.md#thm-ec5-nagell-lutz) を適用するため $A=0,B=-2$ とすると $4A^3+27B^2=108$ です。$y(R)\ne0$ で $25$ は108を割らないため $R$ は無限位数。

任意の二次拡大 $L/\mathbb Q$ で $R$ は固定されるので、トレースは $2R$、高さは $4H(R)>0$ です。

同じ曲線で反対符号の例も作れます。$K=\mathbb Q(i)$、$S=(1,i)$ とすると $i^2=1^3-2$ であり、$\iota S=(1,-i)=-S$ です。

無限位数性を確認するために $E':v^2=u^3+2$ と置き、

$$
(x,y)\longmapsto (u,v)=(-x,iy)
$$

を考えます。実際 $v^2=-y^2=-x^3+2=u^3+2$ で、逆写像は $(u,v)\mapsto(-u,-iv)$。原点を保つ曲線の同型なので [原点を保つ非定数射は準同型](../../EC/EC4/index.md#thm-ec4-morphism-hom) により群法を保ちます。$S$ の像は有理点 $S'=(-1,-1)$。

$S'$ では $v=-1\ne0$ なので $u$ を局所変数として $v^2=u^3+2$ を $u$ で微分できます。連鎖律より

$$
2v\frac{dv}{du}=3u^2,\qquad
\left.\frac{dv}{du}\right|_{S'}=\frac{3(-1)^2}{2(-1)}=-\frac32.
$$

従って [割線・接線加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) の倍加式で

$$
u(2S')=(-3/2)^2-2(-1)=17/4.
$$

$2S'$ は非整数座標を持つため、[Nagell–Lutz定理](../../EC/EC5/index.md#thm-ec5-nagell-lutz) から無限位数です。従って $S'$ も $S$ も無限位数で、$H(S)>0$ ですが、$\operatorname{Tr}_{K/\mathbb Q}S=S-S=O$ です。これらは群法と高さの計算例であり、$R,S$ を特定のCM点の像と仮定しているわけではありません。

[Heegnerトレースの和差と無限位数](#prop-bsd14-sign-projection) にも同じ高さの性質を適用できます。$w_E=-1$ なら $H(Q_c^+)=4H(Q_c)$、$H(Q_c^-)=0$ です。$w_E=1$ なら $H(Q_c^+)=0$、$H(Q_c^-)=4H(Q_c)$ です。有限位数項の高さと交差項が零になることを使いました。

## 8. 演習

<a id="ex-bsd14-a1"></a>

### BSD14-A1 点のトレースの計算
- Level: A

$E/F$ を楕円曲線、$L/F$ を二次Galois拡大とし、非自明な自己同型を $\tau$ とする。$R\in E(F)$、$S\in E(L)$ は位数3で $\tau S=-S$ を満たすとする。$P=R+S$ のトレースを求めよ。

<!-- solution-start -->
**詳細解答**。$\tau R=R$ であり、仮定から $\tau P=R-S$。[楕円曲線点のトレース](#def-bsd14-point-trace) により

$$
\operatorname{Tr}_{L/F}P=(R+S)+(R-S)=2R.
$$

有限位数点の部分が相殺された。$R$ が無限位数なら $2R$ も無限位数である。位数3という仮定はこの相殺自体には必要なく、$\tau S=-S$ が重要である。
<!-- solution-end -->

<a id="ex-bsd14-a2"></a>

### BSD14-A2 共役の重複を含む和
- Level: A

環類体の次数が3で、Galois群が生成元 $\sigma$ の巡回群とする。$P,\sigma P,\sigma^2P$ の和をトレースとする。出発点を $\sigma^2P$ に変えても同じ和となることを示せ。また3つの像が全て $R$ に等しい場合の和を求めよ。

<!-- solution-start -->
**詳細解答**。$\sigma^3=1$ なので出発点を変えた和は

$$
\sigma^2P+\sigma^3P+\sigma^4P
=\sigma^2P+P+\sigma P.
$$

可換性により元の和と一致する。三つの像が同じでも三つの自己同型の項を全て含めるため $R+R+R=3R$ である。[イデアル類によるHeegnerトレース表示](#prop-bsd14-class-sum) でも像の重複を除かないのはこの理由である。
<!-- solution-end -->

<a id="ex-bsd14-a3"></a>

### BSD14-A3 絶対対数高さと規格化
- Level: A

$\alpha=(1+\sqrt5)/2$ の絶対対数高さとその共役の高さを求めよ。また $H(R)=3/2$ の点について $H(-3R)$ を求めよ。

<!-- solution-start -->
**詳細解答**。$\alpha$ の原始最小多項式は $X^2-X-1$、共役は $\beta=(1-\sqrt5)/2$。$|\alpha|>1$、$|\beta|<1$ です。第6節で定めた絶対対数高さに $a=1,d=2$ と二つの根を代入すると

$$
h(\alpha)=\frac12(\log1+\log\alpha+\log1)
=\frac12\log\frac{1+\sqrt5}{2}.
$$

共役を取っても同じ二根の和を計算するため $h(\beta)=h(\alpha)$。[数体上の正規高さの性質](#thm-bsd14-height-extension) で $n=-3$ を代入して

$$
H(-3R)=(-3)^2H(R)=\frac{27}{2}.
$$
<!-- solution-end -->

<a id="ex-bsd14-a4"></a>

### BSD14-A4 非零と無限位数を区別する
- Level: A

$E:y^2=x^3-x$ の点 $U=(1,0)$ について、$U\ne O$ と $H(U)=0$ が両立することを確認せよ。$H(V)>0$ が分かった場合、$V\ne O$ と無限位数性について何が言えるか。

<!-- solution-start -->
**詳細解答**。$1^3-1=0$ なので $U$ はアフィン曲線上の点で、無限遠の原点とは異なる。逆元は $(1,-0)=U$ なので $2U=U+(-U)=O$。従って $j\ge1$ で $2^jU=O$ であり、[数体上の正規高さのBSD規格化](#def-bsd14-number-field-height) の極限は0である。

一方 $H(V)>0$ なら [数体上の正規高さの性質](#thm-bsd14-height-extension) から $V$ は有限位数ではない。原点は位数1なので $V\ne O$ も従う。逆に非零だけでは $U$ が反例となる。
<!-- solution-end -->

<a id="ex-bsd14-b1"></a>

### BSD14-B1 二段のトレース
- Level: B

$E/F$ を楕円曲線、$L/F$ を位数6の巡回Galois群 $\langle\sigma\rangle$ を持つ拡大とする。部分群 $\langle\sigma^2\rangle$ の固定体を $M=L^{\langle\sigma^2\rangle}$ と置く。$[L:M]$ と $[M:F]$ を求め、$P\in E(L)$ のトレースを二段に分解して書け。

<!-- solution-start -->
**詳細解答**。$\langle\sigma^2\rangle=\{1,\sigma^2,\sigma^4\}$ は位数3である。従って $[L:M]=3$、$[M:F]=6/3=2$。まず

$$
R=\operatorname{Tr}_{L/M}P=P+\sigma^2P+\sigma^4P
$$

を作る。$\sigma^2R=\sigma^2P+\sigma^4P+P=R$ なので確かに $R\in E(M)$。残る剰余類の代表元は $1,\sigma$。従って

$$
\begin{aligned}
\operatorname{Tr}_{M/F}R
&=R+\sigma R\\
&=P+\sigma^2P+\sigma^4P
+\sigma P+\sigma^3P+\sigma^5P\\
&=\operatorname{Tr}_{L/F}P.
\end{aligned}
$$

[点のトレースによる降下と推移性](#thm-bsd14-trace-descent) の具体的な剰余類分解である。
<!-- solution-end -->

<a id="ex-bsd14-b2"></a>

### BSD14-B2 共役公式の符号と有限位数項
- Level: B

Heegnerトレース $Q_c$ について $h_c=3$、$w_E=-1$ とする。Fricke対合を二度適用して $2T=O$ を導け。$Q_c^+$ と $Q_c^-$ およびそれぞれの2倍を求めよ。$H(Q_c)=2$ なら両者の高さはいくらか。

<!-- solution-start -->
**詳細解答**。[モジュラー写像のFricke変換と平行移動](#thm-bsd14-fricke-image) で $w_E=-1$ を代入すると $\phi(w_Nx)=\phi(x)+T$。二度適用すれば

$$
\phi(x)=\phi(w_N^2x)=\phi(x)+2T.
$$

従って $2T=O$ である。[Heegnerトレースの複素共役公式](#thm-bsd14-trace-sign) に代入すると $\iota Q_c=Q_c+3T$。よって

$$
Q_c^+=2Q_c+3T,\qquad Q_c^-=-3T.
$$

2倍すれば $6T=O$ なので $2Q_c^+=4Q_c$、$2Q_c^-=O$。特に $Q_c^+\in E(\mathbb Q)$ である。

[数体上の正規高さの性質](#thm-bsd14-height-extension) により

$$
4H(Q_c^+)=H(4Q_c)=16H(Q_c)=32.
$$

従って $H(Q_c^+)=8$。また $Q_c^-$ は有限位数なので $H(Q_c^-)=0$。$3T=T$ だが $T$ 自体が原点か非零の位数2の点かは、この仮定だけでは決まらない。
<!-- solution-end -->

<a id="ex-bsd14-b3"></a>

### BSD14-B3 三つの共役の高さ
- Level: B

数体 $F$ 上の3次巡回Galois拡大 $L/F$ を取り、Galois群の生成元を $\sigma$ とする。楕円曲線 $E/\mathbb Q$ の点 $P\in E(L)$ について $H(P)=4$、$B(P,\sigma P)=-1$ とする。$B(P,\sigma^2P)$ とトレースの高さを求め、無限位数性を判定せよ。

<!-- solution-start -->
**詳細解答**。[正規高さのGalois不変性](#prop-bsd14-height-invariance) を $\sigma$ に適用すると

$$
B(P,\sigma^2P)=B(\sigma P,\sigma^3P)
=B(\sigma P,P)=-1.
$$

最後は対称性である。[トレースの高さと共役ペアリング](#thm-bsd14-trace-height) に代入すると

$$
H(\operatorname{Tr}_{L/F}P)
=3\bigl(4-1-1\bigr)=6>0.
$$

従ってトレースは無限位数である。単に各高さを加えると $3\cdot4=12$ となるが、六つの交差項が各 $-1$ なので正しい値は6である。
<!-- solution-end -->

<a id="ex-bsd14-b4"></a>

### BSD14-B4 向きを反転するイデアルの選択
- Level: B

$\mathfrak n\bar{\mathfrak n}=N\mathcal O$ とする。$x_c(\mathfrak a)$ の複素共役の出発格子と終点格子を書き、元の向きで $w_N x_c(\mathfrak b)$ がこれと一致するような $\mathfrak b$ を構成せよ。$N=11,c=1,K=\mathbb Q(\sqrt{-7})$ で $\mathfrak a=\mathcal O$ のときも確かめよ。

<!-- solution-start -->
**詳細解答**。[向きを固定したCM点](../BSD13/index.md#def-bsd13-cm-point) の格子商に複素共役を施すと、出発格子は $\bar{\mathfrak a}$、終点格子は $\bar{\mathfrak n}^{-1}\bar{\mathfrak a}$ となる。双対の格子表示は [モジュラー曲線のFricke対合](#def-bsd14-fricke-curve) から $\mathfrak n^{-1}\mathfrak b$ と $N^{-1}\mathfrak b$ である。出発格子を合わせるには $\mathfrak n^{-1}\mathfrak b=\bar{\mathfrak a}$、すなわち $\mathfrak b=\mathfrak n\bar{\mathfrak a}$ とすればよい。そのとき

$$
N^{-1}\mathfrak b
=N^{-1}\mathfrak n\bar{\mathfrak a}
=\bar{\mathfrak n}^{-1}\bar{\mathfrak a},
$$

なので終点も一致する。

具体例では $\omega=(1+\sqrt{-7})/2$ とし、[前講の巡回格子商](../BSD13/index.md#thm-bsd13-cyclic) から $\mathfrak n=(11,\omega-5)$、$\bar{\mathfrak n}=(11,\omega-7)$ で $\mathfrak b=\mathfrak n$。$\omega^2=\omega-2$ なので $\omega(\omega-5)=-4(\omega-5)-22$、$11\omega=11(\omega-5)+55$。従って $11,\omega-5$ の整数係数の張る格子は $\omega$ 倍で閉じ、イデアル $\mathfrak n$ そのものである。双対の出発格子は $\mathcal O$、終点格子は

$$
N^{-1}\mathfrak n=\mathbb Z+\mathbb Z(\omega-5)/11
=\bar{\mathfrak n}^{-1}.
$$

従って共役の格子商と一致する。
<!-- solution-end -->

<a id="ex-bsd14-c1"></a>

### BSD14-C1 高さの相殺と符号の統合
- Level: C

Heegner仮定の下で $h_c=2$、$G_c=\{1,\sigma\}$、$w_E=1$ とする。$P_c$ の高さを $a>0$、$B(P_c,\sigma P_c)=b$ と書く。

1. $Q_c$ の高さを求め、$b\ge-a$ を示せ。
2. $b=-a$ と $Q_c$ が有限位数であることの同値を示せ。
3. $b=-a/2$ のとき、$Q_c^+$ と $Q_c^-$ の高さを求め、無限位数性と複素共役での符号を判定せよ。
4. これらの議論だけで、実際の $b$ が $-a$ でないと断定できるか。

<!-- solution-start -->
**詳細解答**。

**(1) 共役の和の高さ**

[トレースの高さと共役ペアリング](#thm-bsd14-trace-height) に $d=2$ を代入する。自己ペアリングは $H(P_c)=a$ なので

$$
H(Q_c)=2(a+b).
$$

[数体上の正規高さの性質](#thm-bsd14-height-extension) により左辺は非負。2で割り $a+b\ge0$、従って $b\ge-a$。

**(2) 相殺条件**

$b=-a$ なら上式は0、逆に $H(Q_c)=0$ なら $a+b=0$。[数体上の正規高さの性質](#thm-bsd14-height-extension) の高さ零と有限位数性の同値を使い、$Q_c$ が有限位数であることと $b=-a$ が同値となる。元の $P_c$ は $a>0$ なので無限位数であっても、トレースが有限位数となる余地がある。

**(3) 符号と高さ**

$b=-a/2$ なら $H(Q_c)=2(a-a/2)=a$。[Heegnerトレースの和差と無限位数](#prop-bsd14-sign-projection) で $w_E=1,h_c=2$ として

$$
Q_c^+=2T,\qquad Q_c^-=2Q_c-2T.
$$

$mT=O$ となる正整数 $m$ を取る。$mQ_c^+=O$ なので $H(Q_c^+)=0$。一方 $mQ_c^-=2mQ_c$ から

$$
m^2 H(Q_c^-)=4m^2H(Q_c)=4m^2a.
$$

従って $H(Q_c^-)=4a>0$ で、$Q_c^-$ は無限位数である。$\iota Q_c^+=Q_c^+$、$\iota Q_c^-=-Q_c^-$ は $\iota^2=1$ から直接従う。ここで無限位数の情報は反不変の部分にある。

**(4) 残る問題**

高さの一般性質からは $b\ge-a$ までしか得られない。仮に $\sigma P_c=-P_c$ なら $b=-a$ となるため、代数的な和の計算だけで厳密不等号を強制できない。実際のHeegnerトレースの高さを $L$ 関数の中心導関数に結び付ける結果が必要になる。
<!-- solution-end -->

## 9. 参考文献と次講への接続

- [1] Tom Weston, [The Euler System of Heegner Points](https://swc-math.github.io/notes/files/01Weston2.pdf), 第5節、特に命題5.2およびその直後の基本Heegner点の定義。複素共役とトレースの背景。
- [2] J. E. Cremona, [Algorithms for Modular Elliptic Curves](https://johncremona.github.io/book/fulltext/chapter2.pdf), 2nd ed., 1997, 第2章第9節。Manin–Drinfeld の定理とカスプの差。
- [3] J. H. Silverman, [The Arithmetic of Elliptic Curves](https://link.springer.com/book/10.1007/978-0-387-09494-6), 2nd ed., 2009, 第VIII章第5・9節、とくに定理9.3。数体上の絶対高さと正規高さ。本講の $H$ はその正規高さの2倍。

本講では環類体上の点から $K$ 上の点を構成し、複素共役の符号を有限位数項まで追い、正の高さが無限位数性に対応することを確認しました。残る問いは、その高さを解析的にどう判定するかです。次講では $K$ への基礎体拡大の $L$ 関数と二次捻りの $L$ 関数の積を調べ、その中心導関数を高さと結び付ける準備をします。
