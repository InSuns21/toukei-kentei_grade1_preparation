# MCR34 双線形写像とpairing

前提講座：[MCR33 楕円曲線暗号](../MCR33/index.md)、[EC4 同種写像・有限位数点](../../../代数系/EC/EC4/index.md)、[FLD3 有限体](../../../代数系/FLD/FLD3/index.md)、[BSD8 第3節（Weilペアリング）](../../../代数系/BSD/BSD8/index.md#def-bsd8-weil-pairing)。

## 1. 二つの公開点の積を別の群で照合する

[ECDH鍵共有](../MCR33/index.md#def-mcr33-ecdh)では $[a]P,[b]P$ を公開しても $[ab]P$ を計算できないことを期待しました。今度は、二つの点を入力に取って、秘密スカラーの積を指数として持つ値を別の群で得たいと考えます。点そのものの積を定義するのではなく、加法群から乗法群への二変数写像を作ります。

素数 $r$ を固定し、$G_1,G_2$ は加法表記、$G_T$ は乗法表記の位数 $r$ の[巡回群](../../../代数系/GRP/GRP1/index.md#def-grp1-cyclic-group)とします。源群の生成元を $P_0,Q_0$ とします。

$[a]P$ は点 $P$ の整数 $a$ 倍、$z^a$ は乗法群での整数冪です。単位元は源群で $0$、目標群で $1$ と書きます。

各入力の加法を出力の乗法に移す性質が双線形性です。常に1を返す写像を排除するため、生成元の組で1以外になることも要求します。

<a id="def-mcr34-pairing"></a>

<!-- formal-statement-start -->
> **定義（暗号用ペアリング）**
>
> 位数が同じ素数 $r$ の巡回群 $G_1,G_2,G_T$ について、写像 $e:G_1\times G_2\to G_T$ が任意の $P,P'\in G_1$、$Q,Q'\in G_2$ に対し

$$
e(P+P',Q)=e(P,Q)e(P',Q),
$$

$$
e(P,Q+Q')=e(P,Q)e(P,Q')
$$

> を満たすとき双線形である。生成元 $P_0,Q_0$ に対して $e(P_0,Q_0)\ne1$ なら非退化である。暗号用ペアリングでは双線形性、非退化性、効率的な計算可能性を要求する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mcr34-pairing -->
**定義の確認**：$G_1=G_2=\mathbb Z/3\mathbb Z$、$G_T=\{1,2,4\}\subset\mathbb F_7^\times$ とします。$2^3=1$ かつ $2\ne1$ なので $G_T$ は位数3の巡回群です。写像 $e(u,v)=2^{uv}\bmod7$ は代表元を3だけ変えても指数の差が3の倍数となるため値が変わりません。

$$
2^{(u+u')v}=2^{uv}2^{u'v},\qquad
2^{u(v+v')}=2^{uv}2^{uv'}.
$$

生成元 $1,1$ では値が2なので非退化です。代表を $0,1,2$ に取れば整数の積と法7での冪乗（繰返し二乗法）で計算できるため、計算可能性も確認できます。暗号用の群族で要求する効率性とは、公開パラメータのビット長に関する多項式時間で評価できることです。この小例は定義を確認するためのもので、入力そのものが指数であるため暗号として安全ではありません。
<!-- definition-example-end -->

<a id="thm-mcr34-exponents"></a>

<!-- formal-statement-start -->
> **定理（ペアリングの指数積と単射性）**
>
> [暗号用ペアリング](#def-mcr34-pairing)で $z=e(P_0,Q_0)$ とする。任意の整数 $a,b$ に対して

$$
e([a]P_0,[b]Q_0)=z^{ab}.
$$

> また $z$ は $G_T$ の生成元であり、$P\mapsto e(P,Q_0)$ と $Q\mapsto e(P_0,Q)$ はそれぞれ群同型である。
<!-- formal-statement-end -->

### 証明の見取り図

二つの入力の繰返し加法を順に出力の累乗へ移します。非退化性によって出力の位数が素数 $r$ となるため、指数の違いも失われません。

<!-- proof-start -->
### 証明

双線形性から $e(0,Q)=e(0,Q)^2$ なので $e(0,Q)=1$ である。また $1=e(P-P,Q)=e(P,Q)e(-P,Q)$ より負の点は逆数に移る。非負の整数について $e([a+1]P,Q)=e([a]P,Q)e(P,Q)$ と帰納し、負の整数も含めて $e([a]P,Q)=e(P,Q)^a$ を得る。第2変数にも同じ帰納法を適用すると

$$
e([a]P_0,[b]Q_0)=e(P_0,[b]Q_0)^a
=(z^b)^a=z^{ab}.
$$

$z^r=1$ かつ $z\ne1$ なので、素数 $r$ の仮定から位数は $r$ である。$e([a]P_0,Q_0)=1$ なら $z^a=1$、従って $r\mid a$ となり $[a]P_0=0$。双線形性によりこの写像は群準同型であり、[核が自明なら単射](../../../代数系/GRP/GRP2/index.md#prop-grp2-hom-basic)である。位数がともに $r$ なので全射でもある。第2変数についても $e(P_0,[b]Q_0)=z^b$ が成り立ち同じ結論を得る。
<!-- proof-end -->

この同型を計算できることと、その逆写像を効率よく計算できることは別です。

## 2. 楕円曲線の点を関数の零点と極で記録する

以下 $E$ は標数 $p>3$ の有限体 $\mathbb F_q$（$q$ は $p$ の冪）上の[非特異な短いWeierstrass曲線](../../../代数系/EC/EC1/index.md#thm-ec1-short-form)です。$O$ は無限遠点で点の加法の単位元、$r\ne p$ は奇素数です。特に断らない限り、点・因子・有理関数は代数閉包上で考えます。

[n-torsionの定義](../../../代数系/EC/EC4/index.md#def-ec4-torsion)の $n=r$ の場合を $E[r]$ と書きます。

[標数とtorsionの構造](../../../代数系/EC/EC4/index.md#thm-ec4-torsion-structure)により代数閉包上の $E[r]$ は二つの位数 $r$ の巡回群の直積です。

有理点の部分群 $E(\mathbb F_q)[r]$ と区別します。

[Weil因子](../../../代数系/AG/AG2-07/index.md#def-ag2-07-weil-divisor)は点の有限形式和です。AG2-07の $[P]$ を本章では $(P)$ と書き、点の倍数 $[m]P$ と因子の係数 $m(P)$ を区別します。

因子 $D=\sum_T n_T(T)$ の台は $n_T\ne0$ となる点の集合です。次数と点の和はそれぞれ

$$
\deg D=\sum_T n_T,\qquad S(D)=\sum_T[n_T]T
$$

であり、前者は整数の和、後者は楕円曲線の群演算です。

[有理関数](../../../代数系/EC/EC4/index.md#def-ec4-rational-function) $f\ne0$ の零点と極を [主因子](../../../代数系/AG/AG2-07/index.md#def-ag2-07-order-principal) $\operatorname{div}(f)$ で記録します。二つの因子の差が主因子であることを線形同値と呼び、$D\sim D'$ と書きます。

$D$ と $\operatorname{div}(f)$ の台が交わらなければ、各評価点で $f(T)$ が有限かつ非零なので、因子での評価を

$$
f(D)=\prod_T f(T)^{n_T}
$$

とします。ここで負の係数は逆数を取ることを表します。非零定数 $c$ について次数0なら、定数倍は消えます。

$$
(cf)(D)=c^{\deg D}f(D)=f(D).
$$

[次数0の因子と群の点](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)から、点の和が $O$ になる次数0の因子は主因子です。この性質を使い、整数の倍加を関数の積へ移します。点の整数倍と無限遠点に関する因子を有理関数で記録しましょう。

<a id="def-mcr34-miller"></a>

<!-- formal-statement-start -->
> **定義（Miller関数）**
>
> 楕円曲線 $E$ 上の点 $P$ と整数 $m\ge1$ に対して、次の主因子を持つ非零有理関数を $f_{m,P}$ とする。

$$
\operatorname{div}(f_{m,P})
=m(P)-([m]P)-(m-1)(O).
$$

> 関数は非零定数倍を除いて一意である。
<!-- formal-statement-end -->

右辺の次数は $m-1-(m-1)=0$、点の和は $[m]P-[m]P=O$ です。したがって[次数0の因子と群の点](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)により存在します。同じ因子を持つ関数の商は射影曲線上で零点も極も持たず定数です。点が有限体上に定義されていれば、以下の直線を用いた構成で同じ体の係数を持つ関数が得られます。

<!-- definition-example-start: def-mcr34-miller -->
**定義の確認**：$E:y^2=x^3+2$ を $\mathbb F_7$ 上で考えます。以下の座標計算は法7で行い、分数は分母が非零な場合にその逆元を掛ける意味です。[判別式による非特異性の判定](../../../代数系/EC/EC1/index.md#thm-ec1-discriminant-criterion)では標数が2,3でないため、判別式 $-16(4A^3+27B^2)$ の非零性を括弧内で判定できます。$A=0,B=2$ なので

$$
4\cdot0^3+27\cdot2^2=108\equiv3\ne0.
$$

$P=(0,3)$ は $3^2\equiv2$ を満たす有限点です。[割線・接線による加法](../../../代数系/EC/EC2/index.md#def-ec2-chord-tangent-addition)の短い形では、有限点 $(x_P,y_P)$ で $2y_P\ne0$ なら曲線式を接線方向に微分して

$$
2y\,\frac{dy}{dx}=3x^2+A,\qquad
\lambda=\left.\frac{dy}{dx}\right|_P=\frac{3x_P^2+A}{2y_P}
$$

と傾きを求められます。ここでは $\lambda=0/6=0$ です。

水平接線 $y=3$ を曲線式に代入すると $x^3=0$ で、交点は $P$ だけで重複度3です。第三交点を反転する群則から

$$
[2]P=-P=(0,4),\qquad [3]P=O.
$$

この直線の交点重複度は関数 $y-3$ の零点位数に対応します。[EC4の直線の因子計算](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)では非縦線の極は $3(O)$ なので

$$
\operatorname{div}(y-3)=3(P)-3(O).
$$

よって $f_{3,P}=y-3$ を選べます。$m=1$ の場合は $f_{1,P}=1$ でよいことも定義から分かります。
<!-- definition-example-end -->

## 3. Millerの倍加・加算

[割線・接線による加法](../../../代数系/EC/EC2/index.md#def-ec2-chord-tangent-addition)で、有限点 $U,V$ の割線・接線の式を $\ell_{U,V}$、有限点 $W$ を通る縦線を $v_W=x-x_W$ とします。$U+V\ne O$ のとき、割線・接線と曲線の第三交点は $-(U+V)$ です。そこで

$$
g_{U,V}=\frac{\ell_{U,V}}{v_{U+V}}
$$

とすると第三交点が因子の差で消えます。$U+V=O$ で両点が有限なら $g_{U,V}=v_U$、どちらかが $O$ なら $g_{U,V}=1$ とします。

<a id="thm-mcr34-miller-recurrence"></a>

<!-- formal-statement-start -->
> **定理（Miller関数の加算漸化式）**
>
> [Miller関数](#def-mcr34-miller)について、正整数 $m,n$ と点 $P$ に対し、非零定数倍を除いて次が成り立つ。

$$
f_{m+n,P}=f_{m,P}f_{n,P}g_{[m]P,[n]P}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

直線の因子から縦線の因子を引くと、二点の和だけを残す補正関数になります。二つのMiller関数の積では余分に現れる中間の倍数点をこの関数で相殺します。

<!-- proof-start -->
### 証明

$W=U+V\ne O$ で両点が有限なら、[EC4の因子計算](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)から

$$
\operatorname{div}(\ell_{U,V})=(U)+(V)+(-W)-3(O),
$$

$$
\operatorname{div}(v_W)=(W)+(-W)-2(O).
$$

差を取ると

$$
\operatorname{div}(g_{U,V})=(U)+(V)-(W)-(O).
$$

$V=-U$ の場合は縦線の因子 $(U)+(-U)-2(O)$ が同じ式に一致する。一方が $O$ なら右辺が0となり定数1が対応する。接線の場合も交点の重複度を数えているので式は保たれる。

$U=[m]P,V=[n]P$ を代入し、積の因子を足す。

$$
\begin{gathered}
m(P)-([m]P)-(m-1)(O)\\
+n(P)-([n]P)-(n-1)(O)\\
+([m]P)+([n]P)-([m+n]P)-(O)\\
=(m+n)(P)-([m+n]P)-(m+n-1)(O).
\end{gathered}
$$

これは $f_{m+n,P}$ の因子である。商の因子は0なので非零定数倍を除いて一致する。
<!-- proof-end -->

$m$ の二進展開を左から読むと、現在の整数 $j$ と点 $T=[j]P$、評価値 $F=f_{j,P}(D)$ を保持できます。最初の1を読んで $j=1,T=P,F=1$ とし、次のビットごとに

$$
F\leftarrow F^2 g_{T,T}(D),\qquad T\leftarrow[2]T
$$

と更新します。ビットが1ならさらに（更新前の $T$ を補正関数に用い）

$$
F\leftarrow Fg_{T,P}(D),\qquad T\leftarrow T+P
$$

とします。上の漸化式は新しい整数が $2j$ または $2j+1$ となることと一致します。次数0の $D$ では関数の定数倍を気にせずよく、全中間評価が非零かつ有限な代表を選べば、固定個数の点からなる因子について $O(\log m)$ 回の群演算・体演算で評価できます。これは体演算の個数であり、拡大体の大きさに依存するビット計算量とは異なります。

第2節の例では $[2]P=(0,4)$、$g_{P,P}=(y-3)/x$、$g_{[2]P,P}=x$。二進表現 $3=(11)_2$ に従うと $f_{2,P}=(y-3)/x$ から $f_{3,P}=y-3$ が得られます。途中で $x=0$ の点を評価すると分母が消えるので、最後の関数が評価できるだけでは途中の安全な評価を保証しません。

## 4. WeilペアリングとTateペアリング

$P\in E[r]$ なら $r((P)-(O))$ は主因子であり、[Miller関数](#def-mcr34-miller)で $m=r$ とすればこれを実現します。別の点 $Q$ で値を取るだけでは $O$ の極や代表の選択が問題になります。点を同じ因子類の別の次数0因子へ移し、評価の比または冪乗を使います。

[Weilペアリング](../../../代数系/BSD/BSD8/index.md#def-bsd8-weil-pairing) は平行移動による関数値の商で構成しました。ここでは因子の評価による表示を扱います。BSD8の規約では $e_r(S,T)=g_T(X+S)/g_T(X)$ ですが、以下の $w_r(P,Q)$ は $g_P(X+Q)/g_P(X)$ に対応するため、$w_r(P,Q)=e_r(Q,P)=e_r(P,Q)^{-1}$ です。この構成の同値は、一般化Weil相互律を用いる外部結果として使用します（[Enge, Bilinear pairings on elliptic curves, §3](https://ems.press/content/serial-article-files/44297?nt=1), 式(7)–(9), Remark 9）。

因子の線形同値を使う理由は、点の和を保ったまま評価点を移せることです。[次数0の因子と群の点](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)から $(Q+R)-(R)\sim(Q)-(O)$ です。代数閉包上では $R$ を動かして有限個の禁止点を避けられます。一般の因子についても、有限個の点を避ける代表が存在するという移動補題を用います。

値域と代表への非依存性には外部の一般定理であるWeil相互律を使います。滑らかな射影曲線上の非零有理関数 $f,g$ の主因子の台が交わらないなら

$$
f(\operatorname{div}g)=g(\operatorname{div}f).
$$

一般曲線論の証明は本講の範囲外とします（[Stanfordの解説](https://crypto.stanford.edu/pbc/notes/elliptic/weil2.html)、[Galbraith–Menezes](https://cacr.uwaterloo.ca/techreports/2005/cacr2005-02.pdf)）。$r$ 乗して1になる元の群を $\mu_r$ と書きます。

<a id="def-mcr34-weil"></a>

<!-- formal-statement-start -->
> **定義（Weilペアリングの因子評価表示）**
>
> $P,Q\in E[r]$ に対し、互いに台が交わらない次数0の因子 $D_P\sim(P)-(O),D_Q\sim(Q)-(O)$ を取る。非零有理関数 $h_P,h_Q$ の因子をそれぞれ $rD_P,rD_Q$ とする。このとき

$$
w_r(P,Q)=\frac{h_P(D_Q)}{h_Q(D_P)}.
$$

> 値は代数閉包の乗法群のうち $r$ 乗して1になる元の群 $\mu_r$ に属する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mcr34-weil -->
**定義の確認**：$\mathbb F_7$ 上の第2節の曲線で $P=(0,3),Q=(3,1),R=(5,1)$ とします。$Q,R$ はそれぞれ $3^3+2\equiv1$、$5^3+2\equiv1$ を満たします。$Q$ で $2y_Q=2\ne0$ なので第2節の[接線加法](../../../代数系/EC/EC2/index.md#def-ec2-chord-tangent-addition)を適用できます。

$$
\lambda=27/2\equiv3,\quad
x_{[2]Q}=3^2-2\cdot3=3,\quad
y_{[2]Q}=3(3-3)-1\equiv6.
$$

従って $[2]Q=-Q$、$[3]Q=O$ で $Q$ も位数3です。$P$ の生成する群は $O,(0,3),(0,4)$ なので $Q$ はその外にあります。$r=3$ です。

[割線・接線による加法](../../../代数系/EC/EC2/index.md#def-ec2-chord-tangent-addition)では、異なる横座標の二点に対して傾き $\lambda=(y_2-y_1)/(x_2-x_1)$ を求め、和の横座標を $x_3=\lambda^2-x_1-x_2$、縦座標を $y_3=\lambda(x_1-x_3)-y_1$ で求めます（第三交点の反転）。$Q,R$ の横座標は異なり、水平な割線なので

$$
x_{Q+R}=0^2-3-5\equiv6,\quad y_{Q+R}=-1\equiv6.
$$

$-R=(5,6)$ と $P$ の横座標も異なります。

$$
\lambda=(6-3)/5=2,\quad
x_{P-R}=4-5\equiv6,\quad y_{P-R}=2(0-6)-3\equiv6.
$$

$D_P=(P)-(O),D_Q=(Q+R)-(R)$ は次数0で台が交わらず、点の和はそれぞれ $P,Q$ です。[次数0の因子と群の点](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)により所定の線形同値条件を満たします。

$Q$ の接線は $y=1+3(x-3)=3x-1$（法7）です。曲線式に代入すると

$$
x^3+2-(3x-1)^2=(x-3)^3\quad(\bmod 7)
$$

となるので交点は重複度3の $Q$ です。[直線の因子計算](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)から $f_{3,Q}=y-3x+1$ は因子 $3(Q)-3(O)$ を持ちます。

$h_Q(T)=f_{3,Q}(T-R)$ と置きます。ここで $T$ は動く点、$R$ は固定点であり、平行移動は逆写像を持つので零点・極の位数を変えません。

零点 $T-R=Q$ は $T=Q+R$、極 $T-R=O$ は $T=R$ に移るため

$$
\operatorname{div}(h_Q)=3(Q+R)-3(R)=3D_Q.
$$

$h_P=y-3$ は第2節の計算から因子 $3D_P$ を持ちます。

$$
h_P(D_Q)=\frac{6-3}{1-3}=3/5=2,
$$

$$
h_Q(D_P)=\frac{6-3\cdot6+1}{6-3\cdot5+1}=3/6=4.
$$

以上はすべて法7であり、分子・分母は非零です。従って $w_3(P,Q)=2/4=4$。$4^3=1$ かつ $4\ne1$ なので位数3です。
<!-- definition-example-end -->

<a id="thm-mcr34-weil-properties"></a>

<!-- formal-statement-start -->
> **定理（Weilペアリングの双線形性と交代性）**
>
> [Weilペアリング](#def-mcr34-weil)は代表因子によらず、$\mu_r$ を値域とする双線形写像である。また任意の $P\in E[r]$ について $w_r(P,P)=1$ である。
<!-- formal-statement-end -->

### 証明の見取り図

因子を主因子だけ動かした場合に出現する二つの補正値を相互律で消します。同じ仕組みで値の $r$ 乗が1になることを確認します。

<!-- proof-start -->
### 証明

$D_P'=D_P+\operatorname{div}u$ とすると $h_P'=h_Pu^r$ を取れる。いずれの代表も $D_Q$ の台と交わらないので、相互律を $u,h_Q$ に適用できる。

$$
h_Q(\operatorname{div}u)=u(rD_Q)=u(D_Q)^r.
$$

従って変更後の分子と分母はともに $u(D_Q)^r$ 倍となり比が同じである。第2変数の代表も交換した議論で変更できる。複数の変更を行う場合は移動補題により双方の有限台を避ける中間代表を選ぶ。定数倍も次数0により消える。

相互律を $h_P,h_Q$ に適用すると

$$
h_P(D_Q)^r=h_P(rD_Q)=h_Q(rD_P)=h_Q(D_P)^r
$$

なので値の $r$ 乗は1である。

$P,P',Q$ に対し、$D_P,D_{P'}$ を $D_Q$ と交わらないように選ぶ。[次数0の因子と群の点](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)から $D_P+D_{P'}$ は $P+P'$ の代表であり、対応する関数は $h_Ph_{P'}$ と取れる。従って

$$
w_r(P+P',Q)=
\frac{h_P(D_Q)h_{P'}(D_Q)}{h_Q(D_P)h_Q(D_{P'})}.
$$

これは $w_r(P,Q)w_r(P',Q)$ に一致する。定義の比を逆転すると $w_r(Q,P)=w_r(P,Q)^{-1}$ であるため、第2変数でも加法を乗法に移す。$Q=P$ とすれば $w_r(P,P)^2=1$ であり、既に $w_r(P,P)^r=1$、$r$ は奇素数なので $w_r(P,P)=1$。
<!-- proof-end -->

さらに、[Weilペアリングの性質](../../../代数系/BSD/BSD8/index.md#thm-bsd8-weil-properties) から、標数と位数が互いに素な場合の非退化性が従います。ここではその位数に奇素数 $r$ を代入します。前述の構成の同値により $w_r(P,Q)=e_r(Q,P)$ なので、非退化性が移ります。

従って任意の非零点 $Q\in E[r]$ に対し、ある $P\in E[r]$ が存在して $w_r(P,Q)\ne1$ です。第1変数についても同じ性質を持ちます。非退化性の証明は、全ての平行移動で不変な関数が倍数写像を通じて下の曲線の関数に降りることを使っており、上記BSD8の定理に詳述されています。

### 有限体の拡大と冪乗による値の確定

$r\mid q^k-1$ となる最小の正整数 $k$ を（$r$ に関する）埋め込み次数と呼びます。$\gcd(q,r)=1$ なので $q$ は $(\mathbb Z/r\mathbb Z)^\times$ の元であり、その有限群での位数が $k$ です。

これは $\mu_r$ を含む最小の有限拡大体の次数であり、$E[r]$ の全点がその体上で有理になることを一般には保証しません。

$K=\mathbb F_{q^k}$ とすれば、[有限体の乗法群は巡回群](../../../代数系/FLD/FLD3/index.md#thm-fld3-multiplicative-group-cyclic)で、その位数は $N=q^k-1$。$r$ 乗して1となる元がちょうど $r$ 個存在します。

有限体 $K$ 上の因子とは、代数閉包上の点の形式和で、[相対Frobenius自己同型](../../../代数系/FLD/FLD3/index.md#thm-fld3-relative-frobenius) $x\mapsto x^{|K|}$（点には座標ごとに作用）で不変なものを指します。

個々の点が $K$ 上になくても、$K$ 上の関数による因子評価はFrobeniusで不変となり $K$ に属します。実際、固定される代数閉包の元は $x^{|K|}-x=0$ の根であり、その根はちょうど $K$ の元です。

有限体版の移動補題で、指定の有限台を避ける $K$ 上の代表を取ります。

[商群](../../../代数系/GRP/GRP2/index.md#def-grp2-quotient-group)を二箇所で使います。加法群では $[r]E(K)=\{[r]S:S\in E(K)\}$ で割り、$Q$ と $Q+[r]S$ を同一視します。乗法群では $(K^\times)^r=\{u^r:u\in K^\times\}$ で割り、$z$ と $zu^r$ を同一視します。どちらも可換群の部分群なので商群を作れます。Miller関数の評価値の商群での類をTateペアリングと呼び、そこから冪乗で $\mu_r$ に移すのが最終冪乗です。

<a id="def-mcr34-tate"></a>

<!-- formal-statement-start -->
> **定義（Tateペアリングと最終冪乗）**
>
> $K$ を標数 $p>3$ の有限体、$E/K$ を非特異な短いWeierstrass曲線、$r\ne p$ を奇素数とし、$r\mid \#K^\times$ とする。$P\in E(K)[r]$ と $Q\in E(K)$ に対し、$f_{r,P}$ は $K$ 上のMiller関数とし、$D_Q\sim(Q)-(O)$ を $K$ 上の次数0の因子で $f_{r,P}$ の因子と台が交わらないものとする（線形同値は $K$ 上の有理関数によるもの）。$\overline Q$ を商群 $E(K)/[r]E(K)$ における $Q$ の類とする。Tateペアリングの値は

$$
t_r(P,\overline Q)=f_{r,P}(D_Q)
\pmod{(K^\times)^r}
$$

> とする。reduced Tate pairing は次の冪乗で $\mu_r$ に値を取る。

$$
\widehat t_r(P,\overline Q)=f_{r,P}(D_Q)^{(\#K^\times)/r}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-mcr34-tate -->
**定義の確認**：同じ $D_Q$ でTateペアリングを計算します。$K=\mathbb F_7$、$N=6$、$N/r=2$ です。$f_{3,P}(D_Q)=2$ なので

$$
\widehat t_3(P,\overline Q)=2^2=4.
$$

$Q$ が商群で零でないことも確認できます。$P,Q$ は独立な位数3の点です。$[a]P+[b]Q=O$ で $b\not\equiv0\pmod3$ なら（$b^{-1}$ は法3の逆元）$Q=[-ab^{-1}]P$ となって矛盾します。よって $b\equiv0$、さらに $a\equiv0$ です。$a,b\in\{0,1,2\}$ の9組はすべて異なる点を与えます。各 $x=0,1,\ldots,6$ の右辺は順に $2,3,3,1,3,1,1$。平方剰余は $0,1,2,4$ なので有限点は8点、全体は9点です。従って全点が3倍で消え、$[3]E(K)=\{O\}$。$Q\ne O$ は商群でも非零です。
<!-- definition-example-end -->

<a id="thm-mcr34-tate-power"></a>

<!-- formal-statement-start -->
> **定理（Tateペアリングの商群と最終冪乗）**
>
> [Tateペアリング](#def-mcr34-tate)は代表因子および第2変数の商群代表によらず双線形である。さらに $N=\#K^\times$ とすると

$$
K^\times/(K^\times)^r\longrightarrow\mu_r,\quad
[z]\longmapsto z^{N/r}
$$

> は群同型である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$D_Q'=D_Q+\operatorname{div}u$ とする。$K$ 上の線形同値で $u$ を $K$ 上に選ぶ。両代表は $\operatorname{div}(f_{r,P})$ の台を避けるので、$\operatorname{div}u=D_Q'-D_Q$ も同じ台を避ける。$P=O$ なら定数関数1で値は1なので、以下 $P\ne O$ とする。Weil相互律を $f_{r,P},u$ に適用して

$$
\begin{gathered}
\frac{f_{r,P}(D_Q')}{f_{r,P}(D_Q)}
=f_{r,P}(\operatorname{div}u)
=u(\operatorname{div}f_{r,P})\\
=u(r((P)-(O)))=\left(\frac{u(P)}{u(O)}\right)^r
\end{gathered}
$$

となるので商群の値は変わらない。$S\in E(K)$ に対し、$D_S\sim(S)-(O)$ を同じ禁止台を避けて選ぶ。$D_Q+rD_S$ の点の和は $Q+[r]S$ となる。評価は $f_{r,P}(D_Q)f_{r,P}(D_S)^r$ だから商群で変化しない。第2変数の和には因子の和を用い、評価の積がそのまま得られる。

第1変数について $P,P'$ の点の和に対応するMillerの直線補正関数 $g_{P,P'}$ は[Miller関数の加算漸化式](#thm-mcr34-miller-recurrence)の証明で示した因子式を満たす。従って

$$
\operatorname{div}\left(
\frac{f_{r,P}f_{r,P'}}{g_{P,P'}^r}
\right)=r(P+P')-r(O).
$$

これは $f_{r,P+P'}$ の因子に等しい。評価において定数倍は消え、分母の $r$ 乗も商群で消えるため第1変数の双線形性を得る。ここではすべての因子の台を避ける代表を用いてから、代表非依存性で任意の許容代表に戻せる。

[有限体の乗法群は巡回群](../../../代数系/FLD/FLD3/index.md#thm-fld3-multiplicative-group-cyclic)なので $K^\times=\langle z_0\rangle$ と置ける。$r$ 乗の部分群は $\langle z_0^r\rangle$ なので商群の位数は $r$ である。$z=z_0^a$ に対して

$$
(z^{N/r})^r=z^N=1,\qquad
z^{N/r}=1\ \Longleftrightarrow\ r\mid a.
$$

よって冪乗写像の核はちょうど $(K^\times)^r$。商群から $\mu_r$ への単射を誘導し、どちらも位数 $r$ なので全射である。
<!-- proof-end -->


有限体上のTateペアリングの非退化性は外部定理として用います（[Galbraith–Menezes, Algebraic curves and cryptography](https://cacr.uwaterloo.ca/techreports/2005/cacr2005-02.pdf), §4.1, pp.13–14）。$r\mid |K^\times|$ の下で、任意の $O\ne P\in E(K)[r]$ に対して商群のある元との値が単位元でない、という主張です。逆方向についても、有限群 $E(K)$ の倍数写像の核が $E(K)[r]$、像が $[r]E(K)$ なので、[準同型定理](../../../代数系/GRP/GRP2/index.md#thm-grp2-first-isomorphism)から

$$
|E(K)/[r]E(K)|=|E(K)[r]|.
$$

両群は $r$ 倍で零になるため $\mathbb F_r$ 上の同じ有限次元 $d$ のベクトル空間とみなせます。第2変数の空間から $\mu_r$ への群準同型の個数を数えます。

基底を $B_1,\ldots,B_d$ とし、目標群の生成元を $\zeta$ とします。基底の像を $\zeta^{b_i}$ と指定すると、任意の点の像は

$$
\sum_{i=1}^d[a_i]B_i
\longmapsto \zeta^{\sum_{i=1}^d a_i b_i}
$$

で一意に決まります。係数はすべて法 $r$ の剰余類なので、このような準同型は $r^d$ 個あります。

[双線形性と最終冪乗](#thm-mcr34-tate-power)により、第1変数を固定した評価はこの種の準同型です。第1変数側の非退化性により、異なる点は異なる準同型を与えます。第1変数の群も $r^d$ 個の元を持つので、すべての準同型が得られます。

第2変数の非零元は基底の一つに選べます。その元の像を $\zeta$ とする準同型を作れば、これを実現する第1変数が存在します。よって逆方向の核も零です。非退化性の一般証明は外部定理に委ねます。

この例で二つのペアリングの数値が一致するのは選んだ入力と曲線の結果です。Weilペアリングは二つの有限位数点の群を入力とし、Tateペアリングの第2変数は商群である点が異なります。

## 5. 暗号に用いる部分群を選ぶ

[Weilペアリングの双線形性と交代性](#thm-mcr34-weil-properties)により、同じ巡回部分群の上では $w_r([a]P,[b]P)=w_r(P,P)^{ab}=1$ となります。$E[r]$ 全体で非退化でも、同じ部分群を二つの入力に使うと退化します。独立な生成元を選ぶか、適切な別の構成を用いる必要があります。Tateペアリングでも第2入力が商群で零になれば[双線形性](#thm-mcr34-tate-power)から出力は1です。

実用上は $G_1,G_2$ を適切な楕円曲線の素数位数部分群に取り、$G_T=\mu_r\subset \mathbb F_{q^k}^\times$ とします。Type 1は同じ源群、Type 2は異なる源群で第2から第1への効率的な非自明準同型があるが逆方向には知られていない設定、Type 3は異なる源群で両方向に効率的な非自明準同型が知られていない設定です（[NIST Report on Pairing-based Cryptography](https://pmc.ncbi.nlm.nih.gov/articles/PMC4730686/)）。素数位数の群間では非自明な準同型は同型ですが、その逆写像が効率よく計算できるとは限りません。型は具体的な写像と群の選択に依存します。標準的なWeilペアリングを同一の巡回群へそのまま制限したものはType 1の非退化ペアリングではありません。

<a id="thm-mcr34-ddh"></a>

<!-- formal-statement-start -->
> **定理（対称ペアリングによるDH関係の判定）**
>
> 位数が素数 $r$ の巡回群 $G=\langle P\rangle$ と位数 $r$ の巡回群 $G_T$ に対し、効率的な[暗号用ペアリング](#def-mcr34-pairing) $e:G\times G\to G_T$ があるとする。$A=[a]P,B=[b]P,C=[c]P$ に対し、次の等式が成り立つ必要十分条件は $c\equiv ab\pmod r$ である。

$$
e(A,B)=e(P,C).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[ペアリングの指数積](#thm-mcr34-exponents)から $z=e(P,P)$ は位数 $r$ である。左辺は $z^{ab}$、右辺は $z^c$ なので、等式は $z^{ab-c}=1$ と同値である。位数の定義からこれは $r\mid ab-c$ と同値になる。
<!-- proof-end -->

従って [判定Diffie–Hellman問題](../MCR24/index.md#def-mcr24-ddh)はこの設定では容易です。MCR24の乗法表記を加法表記に読み替え、一様独立な $a,b,c\in\mathbb Z/r\mathbb Z$ を使うと、本物では受理確率1、独立な候補では $c=ab$ となる確率 $1/r$ なので識別優位性は $1-1/r$ です。一方、[計算Diffie–Hellman問題](../MCR24/index.md#def-mcr24-cdh)の解 $[ab]P$ を求める手順はまだ得られていません。異なる源群の場合、$A,B$ がともに $G_1$ にしか与えられないと左辺の入力が揃わないので、この判定法をそのまま適用できません。

さらに $P,Q$ を非退化な生成元の組とすると、[ペアリングの指数積と単射性](#thm-mcr34-exponents)から $[a]P$ を入力として $e([a]P,Q)=e(P,Q)^a$ を計算できます。従って目標群の[離散対数問題](../MCR23/index.md#def-mcr23-dlp)が解ければ源群の離散対数も解けます。埋め込み次数が小さいとペアリング計算に有利ですが、拡大体上の離散対数の解法にも有利となり得ます。源群の位数だけで安全性を評価せず、目標体の大きさと構造、点の部分群検査、最終冪乗、使用する困難性仮定を併せて検討します。

## 6. 演習

<a id="mcr34-a01"></a>
### MCR34-A01 指数積
- Level: A

第1節の $e(u,v)=2^{uv}\bmod7$ で $e(2,2)$ と $e(1,2)^2$ を計算し、非退化性を確認せよ。

<!-- solution-start -->
### 詳細解答

[暗号用ペアリングの定義](#def-mcr34-pairing)に従い、法7で計算する。

$$
e(2,2)=2^4=16\equiv2,\qquad e(1,2)^2=4^2=16\equiv2.
$$

生成元1同士の値は2で、位数3なので [暗号用ペアリング](#def-mcr34-pairing) の非退化条件を満たす。
<!-- solution-end -->

<a id="mcr34-a02"></a>
### MCR34-A02 埋め込み次数
- Level: A

$q=5,r=7$ の埋め込み次数を求め、最終冪乗の指数を計算せよ。

<!-- solution-start -->
### 詳細解答

埋め込み次数は $7\mid5^k-1$ となる最小の正整数である。法7で順に5を掛け、剰余を取ると

$$
5,\ 4,\ 6,\ 2,\ 3,\ 1
$$

となる。最初の1は6乗なので $k=6$。[最終冪乗](#thm-mcr34-tate-power)の指数は

$$
N/r=(5^6-1)/7=15624/7=2232.
$$

この計算は適切な曲線が与えられたときの拡大体の条件で、曲線上に位数7の点があることを別に保証するものではない。
<!-- solution-end -->

<a id="mcr34-a03"></a>
### MCR34-A03 因子の評価
- Level: A

第2節の法7の曲線で $f=y-3$、$D=((6,6))-((5,1))$ とする。$f(D)$ と $(4f)(D)$ を求めよ。

<!-- solution-start -->
### 詳細解答

$D$ の次数は $1-1=0$。両点で $f$ はそれぞれ3と5で非零である。法7で $5^{-1}=3,\ 6^{-1}=6$ なので

$$
f(D)=3/5=3\cdot3\equiv2.
$$

$4f$ の値はそれぞれ $12\equiv5,\ 20\equiv6$ となる。

$$
(4f)(D)=5/6=5\cdot6\equiv2.
$$

定数倍が消えることを具体的に確認できる。
<!-- solution-end -->

<a id="mcr34-a04"></a>
### MCR34-A04 同じ源群への制限
- Level: A

位数5の点 $P$ について $w_5([2]P,[3]P)$ を求め、非退化性との関係を説明せよ。

<!-- solution-start -->
### 詳細解答

[Weilペアリングの双線形性と交代性](#thm-mcr34-weil-properties)より $w_5(P,P)=1$、従って $w_5([2]P,[3]P)=1^6=1$。同じ巡回部分群に制限すると全組が1になる。全体 $E[5]$ で非退化という性質は、この制限で保存されない。
<!-- solution-end -->

<a id="mcr34-b01"></a>
### MCR34-B01 倍加の因子
- Level: B

$f_{2,P}$ と $g_{[2]P,[2]P}$ の因子から $f_{4,P}$ の因子を導出せよ。$[4]P=O$ の場合も確認せよ。

<!-- solution-start -->
### 詳細解答

[Miller関数の加算漸化式](#thm-mcr34-miller-recurrence)で $m=n=2$ を取る。

$$
\begin{gathered}
2\operatorname{div}(f_{2,P})=4(P)-2([2]P)-2(O),\\
\operatorname{div}(g_{[2]P,[2]P})=2([2]P)-([4]P)-(O).
\end{gathered}
$$

和は $4(P)-([4]P)-3(O)$。$[4]P=O$ なら $4(P)-4(O)$ である。縦線または定数1を使う場合も第3節の因子式が成立するので、分母の存在を仮定して計算する必要はない。
<!-- solution-end -->

<a id="mcr34-b02"></a>
### MCR34-B02 最終冪乗と商
- Level: B

$\mathbb F_{13}^\times$ で $r=3$ とする。2が生成元であることを確かめ、$2,2\cdot 2^3$ が同じ商群の元に対応することを最終冪乗で確認せよ。

<!-- solution-start -->
### 詳細解答

$2^4=3,2^6=12,2^{12}=1$（法13）。12の真の約数は1,2,3,4,6で、いずれも4または6を割る。$2^4,2^6$ が1でないので位数は12である。$N/r=4$。$2^4=3$、$(2\cdot2^3)^4=2^{16}=2^{12}2^4=3$。指数が3だけ異なることは商群で同一であることに対応し、[最終冪乗の同型](#thm-mcr34-tate-power)を具体的に確認できる。
<!-- solution-end -->

<a id="mcr34-b03"></a>
### MCR34-B03 DH判定と計算問題
- Level: B

対称ペアリングの位数を11、生成元を $P$ とし、$e(P,P)=z$ は位数11とする。$A=[4]P,B=[8]P,C=[10]P$ がDH関係を満たすか。$C'=[9]P$ の場合も判定せよ。

<!-- solution-start -->
### 詳細解答

[対称ペアリングによるDH関係の判定](#thm-mcr34-ddh)から $e(A,B)=z^{32}=z^{10}$（$32=2\cdot11+10$）。$e(P,C)=z^{10}$ なので成立。$e(P,C')=z^9$ なので不成立である。一般の入力で指数が未知の場合でも値を比較すれば判定できるが、$z^{ab}$ から $[ab]P$ に戻す効率的手順はこの定理に含まれない。
<!-- solution-end -->

<a id="mcr34-b04"></a>
### MCR34-B04 第2入力の代表を変える
- Level: B

第4節の法7の例で $D'_Q=(Q+(6,1))-((6,1))$ を使い、reduced Tate pairingを再計算せよ。

<!-- solution-start -->
### 詳細解答

割線傾きは0、横座標は $-3-6=5$、縦座標は $-1=6$（法7）。従って $Q+(6,1)=(5,6)$。[Miller関数](#def-mcr34-miller) $f_{3,P}=y-3$ の評価と [最終冪乗](#thm-mcr34-tate-power) を順に計算する。

$$
f_{3,P}(D'_Q)=(6-3)/(1-3)=3/5\equiv2,
$$

$$
\widehat t_3(P,\overline Q)=2^{6/3}=4.
$$

$D'_Q$ は次数0で点の和が $Q$、台は $P,O$ を避ける。[次数0の因子と群の点](../../../代数系/EC/EC4/index.md#lem-ec4-divisor-sum)の線形同値条件も満たすため [Tateペアリング](#def-mcr34-tate) の許容代表であり、先の値と一致する。
<!-- solution-end -->

<a id="mcr34-c01"></a>
### MCR34-C01 Millerループからペアリングへ
- Level: C

法7の曲線 $y^2=x^3+2$、$P=(0,3),Q=(3,1),R=(5,1)$ について、$D_Q=(Q+R)-(R)$ で二進Miller計算を実施し、reduced Tate pairingを求めよ。さらに $[2]P$ と $Q$ の組の値を双線形性から計算し、目標群での位数を説明せよ。

<!-- solution-start -->
### 詳細解答

$P$ の水平接線は $y=3$。第3交点は重複度込みで $P$ なので $[2]P=(0,4)$、$[3]P=O$。水平な割線から $Q+R=(6,6)$。二進表現は $(11)_2$ で、$f_{1,P}=1$ から倍加する。補正関数は $(y-3)/x$。因子の各点での値は

$$
\frac{6-3}{6}=3/6=4,\qquad
\frac{1-3}{5}=5/5=1.
$$

従って $F=4/1=4$、$T=[2]P$。次の加算では $T+P=O$ なので縦線 $x$ を使う。$x(D_Q)=6/5=6\cdot3=4$。更新後の値は $F=4\cdot4=2$（法7）、$T=O$。すべての評価値は非零である。これは [Miller関数の加算漸化式](#thm-mcr34-miller-recurrence) による $f_{3,P}(D_Q)$ の計算である。

$7-1=6$ なので [最終冪乗](#thm-mcr34-tate-power) から $2^{6/3}=4$。$[2]P$ を用いると[Tateペアリングの双線形性](#thm-mcr34-tate-power)により $4^2\equiv2$（法7）。両値は3乗すると1で、1自身ではないため位数3である。この例では非退化な組を得られたが、実用の群では群の選択と点の検査を別途要する。
<!-- solution-end -->

## 7. 参考文献と次の講義

- [MIT 18.783 Elliptic Curves, Lecture 23: Divisors and the Weil Pairing](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec23.pdf)：Weilペアリングの構成と性質、Miller計算。
- [Andreas Enge, Bilinear pairings on elliptic curves (2015)](https://ems.press/content/serial-article-files/44297?nt=1)：第3節のWeilペアリングの三つの定義の同値と引数順、第4節のTateペアリング。
- [Stanford PBC notes: Computing the Tate Pairing](https://crypto.stanford.edu/pbc/notes/elliptic/tate.html)：因子評価とMillerループ。
- [Galbraith and Menezes, Algebraic Curves and Cryptography](https://cacr.uwaterloo.ca/techreports/2005/cacr2005-02.pdf)：Tateペアリングと暗号への応用。

次講では、双線形性を署名の公開検証に利用する。秘密スカラーを知らなくても、二つのペアリング値の一致を確認することで署名の正当性を検証できる。
