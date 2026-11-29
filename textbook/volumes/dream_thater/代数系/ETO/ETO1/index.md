# ETO1 エタール射と標準例・Zariskiとの差

代数幾何学では、開集合を小さくして方程式を調べてきました。しかし体 $k$ に平方根がなければ、$\operatorname{Spec}k$ の唯一の非空開集合に制限しても平方根は得られません。方程式の解を付け加える別の空間を「近傍」として使いたいのです。

例えば $x^2=s$ は、基底の値 $s$ を固定したとき、標数が $2$ でなく $s\ne0$ なら、根をすべて含む体（分裂体）上では異なる二つの根を持ちます。各根は微小な変化に対して一意に追跡できます。ところが $s=0$ では二つの根が合流します。この違いを環の計算で判定するため、第2節で新しい射の条件を定めます。後に開集合の被覆だけでなく、こうした射による被覆を使って層を考えます。

## 1. 一次の微小変化と非分岐性

以下、環は単位元を持つ可換環（零環も含む）、準同型は単位元を保つものとします。$A$ を基底環、$B$ を $A$-代数（構造写像 $A\to B$ を指定した環）とし、対応するアフィンスキームの射 $\operatorname{Spec}B\to\operatorname{Spec}A$ を考えます。

$A$-代数準同型とは、二つの構造写像と可換な環準同型です。$\operatorname{Hom}_A(B,C)$ はそのような準同型全体の集合とします。

有限個の変数 $T_1,\ldots,T_n$ と有限個の関係式 $F_1,\ldots,F_m$ によって

$$
B\simeq A[T_1,\ldots,T_n]/(F_1,\ldots,F_m)
$$

と書けることが代数の有限表示です。有限生成という条件だけでは関係式の有限性は要求されない点に注意しましょう。

[滑らかさの持ち上げ条件](../../AG/AG3-12/index.md#def-ag3-12-smooth-algebra)では、$A$-代数 $C$ とイデアル $I$ に対し $I^2=0$ として、商環 $C/I$ 上の解を $C$ 上の解に戻せるかを調べました。$I$ はどの二元の積も零となる微小誤差の集まりです。ここでは解の存在とは別に、解が二つに分かれない条件を取り出します。

<a id="def-eto1-unramified"></a>

<!-- formal-statement-start -->
> **定義（非分岐代数）**
>
> 有限表示 $A$-代数 $B$ が非分岐であるとは、任意の $A$-代数 $C$ と二乗零イデアル $I\subset C$ に対し、商写像が誘導する写像
>
$$
\operatorname{Hom}_{A}(B,C)\longrightarrow
\operatorname{Hom}_{A}(B,C/I)
$$
>
> が単射であることをいう。ここで $\operatorname{Hom}_A$ は $A$-代数準同型全体を表す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto1-unramified -->

**定義の確認**。 $B=A/(a)$ とします。これは変数が不要で関係式が一つの有限表示です。

$A$-代数準同型 $B\to C$ は、構造写像 $A\to C$ が $a$ を零に写すときだけ存在し、その場合は一意です。よって単射条件は任意の $C,I$ で成立します。

しかし $A=k[s]$、$a=s$ とすれば、$C=k[\epsilon]/(\epsilon^2)$ に $s\mapsto\epsilon$ と写す場合、$C/I=k$（$I=(\epsilon)$）には写像があっても $C$ にはありません。非分岐性は存在を保証しないのです。

<!-- definition-example-end -->

### 1.1 方程式から持ち上げの一意性を判定する

一変数の方程式 $F(T)=0$ を考えます。$F'$ は基底 $A$ の係数を固定して $T$ だけで形式微分した多項式です。具体的に $F(T)=\sum_{j=0}^n a_jT^j$ なら、$F'=dF/dT$ は次の式で定めます。

$$
F'(T)=\sum_{j=1}^n j a_jT^{j-1}.
$$

[相対Jacobianによる滑らかさの判定](../../AG/AG3-12/index.md#thm-ag3-12-relative-jacobian)で用いた相対偏微分の一変数版です。ここで $dF/dT$ は極限による微分ではなく多項式の演算です。$A$ の係数は構造写像 $A\to C$ で評価します。

二つの解 $z,z+d\in C$ が $C/I$ で一致するとき $d\in I$ です。二項展開では $d^2=0$ により

$$
(z+d)^j=z^j+jz^{j-1}d\qquad(j\ge1)
$$

となります。係数を掛けて和を取ると

$$
F(z+d)-F(z)=F'(z)d.
$$

両方が解なら右辺は零です。$F'(z)$ が単元（乗法逆元を持つ元）なら $d=0$ となります。逆に微分係数が零になる点では、一次の微小変化を区別できないことがあります。

例えば $k[T]/(T^2)$ から $k[\epsilon]/(\epsilon^2)$ への $T\mapsto0$ と $T\mapsto\epsilon$ は異なる写像ですが、$\epsilon$ を零にすると同じです。

## 2. 平坦性を合わせる

非分岐だけでは先ほどの $k[s]/(s)$ のように、基底のパラメータを動かしたとき解が消える例を排除できません。[平坦加群の定義](../../AG/AG3-12/index.md#def-ag3-12-flat-module)は、基底側の単射がテンソル積後にも単射であることを要求しました。この条件を合わせます。

<a id="def-eto1-etale"></a>

<!-- formal-statement-start -->
> **定義（エタール射）**
>
> 有限表示 $A$-代数 $B$ がエタールであるとは、$A$-加群として平坦であり、かつ非分岐代数であることをいう。
>
> スキームの射 $f:X\to S$ がエタールであるとは、各 $x\in X$ に対し、$x$ のアフィン開近傍 $U=\operatorname{Spec}B$ と $f(x)$ のアフィン開近傍 $V=\operatorname{Spec}A$ が存在して $f(U)\subset V$ となり、対応する $A\to B$ がエタールであることをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto1-etale -->

**定義の確認**。 恒等環準同型 $A\to A$ は変数も関係式も不要な有限表示です。

任意の単射 $u:N'\to N$ を $A$ とテンソル積します。各テンソル積から $v\otimes a\mapsto av$ と写すと、次の加群同型が得られます。逆向きは $v\mapsto v\otimes1$ です。

$$
N'\otimes_A A\simeq N',\qquad N\otimes_A A\simeq N.
$$

これらの同型の下でテンソル積後の写像は $u$ 自身なので、[平坦加群の定義](../../AG/AG3-12/index.md#def-ag3-12-flat-module)を満たします。

また任意の $A$-代数への $A$-代数準同型は構造写像ただ一つなので非分岐です。従って任意のスキームの恒等射はエタールです。

一方 $k[s]\to k[s]/(s)$ は非分岐ですが、乗法 $s$ の単射がテンソル積で零写像となるため平坦ではありません。

<!-- definition-example-end -->

有限表示 $A$-代数については、平坦かつ非分岐であることと、二乗零イデアルに関する持ち上げが常に存在し一意であることが同値です。この一般同値性は可換環論の滑らかさと平坦性の判定定理を必要とするため、[Stacks Project, Algebra, Lemmas 10.151.2, 10.151.8](https://stacks.math.columbia.edu/tag/00US) および [Lemma 10.150.3](https://stacks.math.columbia.edu/tag/00UP) の結果を用います。有限表示と持ち上げの単射性は同文献の G-unramified に対応し、これに平坦性を加えた条件がエタール性と同値です。本章では標準形に限り存在・一意性を直接計算します。

## 3. 標準エタール表示を計算する

$F\in A[T]$ が首係数 $1$ の多項式で、$g\in A[T]$ とします。ここでモニックとは、係数環が任意の $A$ の場合にも最高次係数が $1_A$ であるという条件です。[整元の有限加群判定](../../AG/AG1-06/index.md#prop-ag1-06-integral-finite-single)でもこの条件で高い冪を低い冪へ落としました。

$B_0=A[T]/(F)$ とし、$\theta$ を $T$ の剰余類とします。$g$ は多項式とその剰余類の両方を表し、[局所化](../../AG/AG1-04/index.md#def-ag1-04-localization)により $g$ を単元にした代数 $B=(B_0)_g$ を考えます。

$g$ は開集合を選ぶための式であって、$F'$ 自身である必要はありません。

<a id="def-eto1-standard-etale"></a>

<!-- formal-statement-start -->
> **定義（標準エタール代数）**
>
> $A$ を可換環、$F,g\in A[T]$ とする。$F$ がモニックで、
>
$$
B=(A[T]/(F))_g
$$
>
> において $F'$ の像が単元であるとき、この表示を持つ $A$-代数 $B$ を標準エタール代数という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto1-standard-etale -->

**定義の確認**。 $A=\mathbb Q$、$F=T^2-2$、$g=1$ とします。$\theta$ を $T$ の剰余類とすると $\theta^2=2$ なので

$$
(2\theta)\frac{\theta}{4}=\frac{\theta^2}{2}=1.
$$

$F$ はモニックであり $F'=2T$ の像は単元です。従って標準エタール表示が得られました。ここでは微分係数を計算しただけではなく、実際に逆元を作って条件を確認しています。

<!-- definition-example-end -->

<a id="thm-eto1-standard-etale"></a>

<!-- formal-statement-start -->
> **定理（標準エタール表示の判定）**
>
> $B=(A[T]/(F))_g$ を標準エタール代数とする。このとき $B$ はエタールである。
>
> また任意の $A$-代数 $C$ と二乗零イデアル $I\subset C$ について、次の写像は全単射である。

$$
\operatorname{Hom}_A(B,C)\longrightarrow\operatorname{Hom}_A(B,C/I).
$$
<!-- formal-statement-end -->

### 証明の見取り図

モニック性から局所化前の代数を自由加群と見なして平坦性を示します。次に $F'(z)$ の逆元で一次誤差を消します。微分係数の可逆性は、解の存在と一意性の両方に働きます。

<!-- proof-start -->
### 証明

$A$ が零環なら構造写像を持つ環も零環なので結論が成立します。以下 $A$ は零環でないとします。

$F$ の次数を $n$ とします。$n=0$ なら $F=1$ で $B=0$ です。零加群は平坦で、$A[T]/(1)$ は有限表示です。

$B\to C/I$ が存在すれば $1_C\in I$ であり、$I^2=0$ から $1_C=1_C^2=0$ となります。従って持ち上げは一意です。

以下 $n\ge1$ を考えます。

モニックな多項式による割り算によって、$B_0$ の各元は次数 $n-1$ 以下の多項式で表されます。非零多項式 $Q$ に対して $FQ$ の最高次係数は $Q$ の最高次係数であり、次数は $n+\deg Q$ です。従って低次数の代表は一意であり、

$$
B_0=A\oplus A\theta\oplus\cdots\oplus A\theta^{n-1}
$$

は自由 $A$-加群です。任意の $A$-加群の単射 $N'\to N$ は $B_0$ とのテンソル積でも単射です。さらに $g$ で局所化した写像も単射です。

実際、像の元 $m/g^r$ が零なら、ある $q\ge0$ で $g^qm$ の像が零となり、局所化前の単射性から $g^qm=0$、よって $m/g^r=0$ です。

次の加群同型

$$
N\otimes_A B\simeq (N\otimes_A B_0)_g
$$

を確認します。まず次の対応は分数の同値関係とテンソル積の加法・平衡関係を保ちます。

$$
v\otimes(b/g^r)\longmapsto(v\otimes b)/g^r.
$$

逆向きには次の写像を用意します。

$$
N\otimes_A B_0\longrightarrow N\otimes_A B,\qquad
v\otimes b\longmapsto v\otimes(b/1).
$$

右辺では $g$ の乗法が可逆なので、分母 $g^r$ の作用を逆にすることで局所化へ延長されます。

両写像を合成すると各純テンソルまたは分数の生成元に対し恒等写像になるため、同型です。この同型を $N'$ にも適用し、[平坦加群の定義](../../AG/AG3-12/index.md#def-ag3-12-flat-module)を使えば $B$ の平坦性が従います。有限表示は

$$
B\simeq A[T,U]/(F(T),Ug(T)-1)
$$

から分かります。

次に $\varphi:B\to C/I$ を取ります。$\varphi(\theta)$ の代表 $z\in C$ を一つ選ぶと $e=F(z)\in I$ です。$F'(z)$ は $C/I$ で単元です。二乗零イデアルに関し、$uv=1+i$ なら $(1+i)(1-i)=1$ なので、商で単元である元は元の環でも単元です。従って

$$
w=z-F'(z)^{-1}e
$$

を定められます。補正量は $I$ に属し、その二乗は零です。多項式の展開により

$$
F(w)=F(z)-F'(z)F'(z)^{-1}e=0.
$$

$g(w)$ は商環で $\varphi(g)$ に一致し単元ですから、$C$ でも単元です。$T\mapsto w$、$U\mapsto g(w)^{-1}$ により指定の持ち上げが得られます。

別の持ち上げが $T\mapsto w+d$ を与えるなら $d\in I$ であり、

$$
0=F(w+d)-F(w)=F'(w)d.
$$

$F'(w)$ は商で単元なので $C$ でも単元です。従って $d=0$ です。$U$ の像は $g(w)$ の逆元に固定されるので写像全体が一意です。[非分岐代数の定義](#def-eto1-unramified)と平坦性・有限表示によりエタールとなります。
<!-- proof-end -->

### 3.1 一般のエタール射の局所形

一般の射で一変数表示が得られることは別の定理です。[Stacks Project, Étale morphisms §29.37](https://stacks.math.columbia.edu/tag/02GH) の Lemma 29.37.14 によれば、エタール射 $f:X\to S$ と点 $x\in X$、$f(x)$ の任意のアフィン開近傍 $V$ に対して、$x$ のアフィン開近傍 $U$ を選び、$U\to V$ を標準エタール代数から得られる射にできます。

これは一般の有限表示環準同型を一変数に縮約する可換環論を使うので引用とします。逆方向は[標準エタール表示の判定](#thm-eto1-standard-etale)で証明しました。

## 4. 平方根の族と分岐点

体 $k$、元 $a\in k$ に対して $B=k[T]/(T^2-a)$ とします。モニック性から $1,\theta$ が基底で、常に階数 $2$ の自由加群です。判定すべきは残りの非分岐性です。

標数が $2$ でなく $a\ne0$ の場合、

$$
(2\theta)\frac{\theta}{2a}=1.
$$

従って[標準エタール表示の判定](#thm-eto1-standard-etale)が使えます。判別式（根の差の二乗）は $4a$ であり、これが非零という条件と一致します。

$a=0$ なら $\theta^2=0$ となり、$T\mapsto0,\epsilon$ の二つの持ち上げで非分岐性が壊れます。標数 $2$ なら $F'=0$ です。どんな $a$ でも、$C=B[\epsilon]/(\epsilon^2)$、$I=(\epsilon)$ とすれば

$$
(\theta+\epsilon)^2-a
=\theta^2-a+2\theta\epsilon+\epsilon^2=0.
$$

$\theta$ と $\theta+\epsilon$ は異なるため非分岐ではありません。従って $B$ がエタールとなる必要十分条件は $\operatorname{char}k\ne2$ かつ $a\ne0$ です。

今度は $a$ を定数でなくパラメータ $s$ にします。$A=k[s]$、$B=A[T]/(T^2-s)$、標数は $2$ でないとします。$B$ は $A$ 上自由ですが、$\theta=0$ の点では微分係数が零になります。

[主開集合](../../AG/AG1-04/index.md#def-ag1-04-principal-open) $D(s)$ に制限すると、射は $\operatorname{Spec}B_s\to\operatorname{Spec}A_s$ になります。

$2\theta$ の逆元 $\theta/(2s)$ が得られ、[標準エタール表示の判定](#thm-eto1-standard-etale)によりエタールです。

[ファイバーの計算法](../../AG/AG3-05/index.md#prop-ag3-05-fiber-coordinate)で $s=0$ に固定すると、環は $k[T]/(T^2)$ となり、上で示した非分岐性の失敗が起きます。

原点を含む主開近傍 $D(g)$ では $c=g(0,0)\ne0$ です。基底を $s\mapsto0$ と固定し、$T\mapsto0,\epsilon$ とした二写像で $g$ の像は $c+n$（$n^2=0$）の形になります。

$$
(c+n)(c^{-1}-c^{-2}n)=1.
$$

[局所化の普遍性](../../AG/AG1-04/index.md#thm-ag1-04-universal)により両写像は $B_g$ へ延長され、商で一致しても $T$ の像が異なります。基底側も原点を含む開集合に縮めても、両写像の基底への制限は $s=0$ の評価なので延長できます。従って原点でのエタール性は成立しません。

| 基底の値 | ファイバー | 根の挙動 |
| --- | --- | --- |
| $s\ne0$ | $k[T]/(T^2-s)$ | 分裂体上で異なる二根 |
| $s=0$ | $k[T]/(T^2)$ | 一点に二重の構造が残る |

## 5. Zariski開近傍ではできないこと

### 5.1 開埋込みと有限分離拡大

主開集合 $D(h)\subset\operatorname{Spec}A$ は $A_h$ に対応します。$A_h\simeq A[T]/(hT-1)$ と表示でき、局所化の単射保存により平坦です。

[局所化の普遍性](../../AG/AG1-04/index.md#thm-ag1-04-universal)により、$A$-代数準同型 $A_h\to C$ は $h$ の像が単元のとき一意で、そうでなければ存在しません。従って[エタール射の定義](#def-eto1-etale)を満たします。任意の開埋込みもこの主開集合の局所計算でエタールです。

有限分離拡大とは、有限次元の体拡大で、各元の最小多項式が分裂体上で重根を持たないものです。

まず $L=k(\alpha)$ で最小多項式 $P$ が分離的なら $P'(\alpha)\ne0$ です。体 $L$ では非零元は単元なので、[標準エタール表示の判定](#thm-eto1-standard-etale)で $k\to L$ はエタールです。

一般の有限分離拡大 $L/k$ では、有限次元性から例えば $k$-基底を生成元として選べます。有限個の元 $\alpha_1,\ldots,\alpha_r$ で生成して体の列を作ります。

$$
k=K_0\subset K_1\subset\cdots\subset K_r=L,
\qquad K_i=K_{i-1}(\alpha_i).
$$
各 $\alpha_i$ の $K_{i-1}$ 上の最小多項式は $k$ 上の分離多項式を割るため重根を持ちません。

各段階では最小多項式の導関数が $\alpha_i$ で非零のため単元です。[標準エタール表示の判定](#thm-eto1-standard-etale)を基底 $K_{i-1}$ に適用すれば、二乗零の持ち上げが存在し一意です。

$L\to C/I$ を制限してまず $K_1\to C$ を作り、それを構造写像として $K_2\to C$ を作る操作を繰り返せば、$L\to C$ が一意に得られます。

有限表示性は各段階のモニックな多項式の係数を先行する生成元の多項式で表し、有限個の関係式を合わせることで従います。$L$ は有限次元の $k$-ベクトル空間なので平坦です。よって有限分離拡大はエタールです。

### 5.2 近傍を取り替える

$\operatorname{Spec}\mathbb Q$ には空集合と全体しか開集合がありません。従って Zariski 開集合に制限しても $T^2=2$ の根は存在しません。しかし $L=\mathbb Q[T]/(T^2-2)$ は体であり、上の計算から $\operatorname{Spec}L\to\operatorname{Spec}\mathbb Q$ はエタールです。$L$ 上では $\theta^2=2$ が成立します。

さらに $\operatorname{Spec}L\to\operatorname{Spec}\mathbb Q$ に沿う[スキームの基底変換](../../AG/AG3-05/index.md#def-ag3-05-base-change)を行います。[多項式表示と方程式](../../AG/AG3-05/index.md#prop-ag3-05-equation)で係数を $\mathbb Q$ から $L$ へ移すと

$$
L\otimes_{\mathbb Q}L
\simeq L[T]/((T-\theta)(T+\theta))
\simeq L\times L.
$$

最後の同型は $T\mapsto(\theta,-\theta)$ です。逆に $(u,v)$ を与える一次式は

$$
\frac{u+v}{2}+\frac{u-v}{2\theta}T
$$

です。分母 $2\theta$ は単元です。この式に $T=\theta,-\theta$ を代入するとそれぞれ $u,v$ を得るため評価写像は全射です。両辺は $L$ 上二次元なので単射でもあり、二根は別々の点になります。これがエタール近傍で局所的に根を選べる機構です。元の一点の上で、基底の拡大により二つの選択肢が見えるという意味であり、Zariski開集合を二つに分けたわけではありません。

## 6. 基底変換しても判定が壊れない

[基底変換の定義](../../AG/AG3-05/index.md#def-ag3-05-base-change)では、基底を $A\to A'$ で取り替えるとアフィンの場合の環は $B\otimes_A A'$ になります。有限表示・平坦性・非分岐性の三条件がこの操作で保存されるかを確かめます。

<a id="prop-eto1-base-change"></a>

<!-- formal-statement-start -->
> **命題（エタール代数の基底変換）**
>
> $B$ をエタール $A$-代数、$A'$ を任意の $A$-代数とする。このとき $B'=B\otimes_A A'$ はエタール $A'$-代数である。
<!-- formal-statement-end -->

### 証明の見取り図

有限表示の係数を $A'$ に移し、平坦性には[平坦性の基底変換による保存](../../AG/AG3-12/index.md#prop-ag3-12-flat-base-change)を使います。持ち上げの一意性はテンソル積の普遍性で元の $B$ に戻ります。

<!-- proof-start -->
### 証明

$B=A[T_1,\ldots,T_n]/(F_1,\ldots,F_m)$ の有限表示を取り、$F_{i,A'}$ を $F_i$ の係数を $A'$ に移した多項式とします。この添字は微分ではありません。[多項式表示と方程式](../../AG/AG3-05/index.md#prop-ag3-05-equation)により

$$
B'=A'[T_1,\ldots,T_n]/(F_{1,A'},\ldots,F_{m,A'})
$$

は有限表示です。[平坦性の基底変換による保存](../../AG/AG3-12/index.md#prop-ag3-12-flat-base-change)を $A\to B$ と $A\to A'$ に適用して $B'$ は平坦です。

任意の $A'$-代数 $C$ と二乗零イデアル $I$ を取り、$B'\to C$ の二つの $A'$-代数準同型が $C/I$ で一致するとします。

$B\to B'$、$b\mapsto b\otimes1$ との合成は $A$-代数準同型であり、$C/I$ で一致します。$B$ は[非分岐代数の定義](#def-eto1-unramified)を満たすので両者は $C$ で一致します。

さらに $A'$ 上では両写像が構造写像に一致するので、純テンソル $b\otimes a'$ の像は $b$ の像と $a'$ の像の積に一意に決まります。純テンソルの和が全体を生成するため両写像は等しく、$B'$ は非分岐です。有限表示・平坦性も確認したので、[エタール射の定義](#def-eto1-etale)により主張が従います。
<!-- proof-end -->

[アフィンファイバー積の構成](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)と上の命題によってエタール射の任意の基底変換もエタールになります。開集合の被覆を引き戻しても被覆であるように、エタール射を使う被覆でも、この保存性が基礎となります。被覆と層の一般論は第3講で圏論の既習結果と接続します。

## 7. 演習

### ETO1-A1 有限表示と平坦性

- Level: A

$A=\mathbb Z$、$B=A[T]/(T^3-2)$ とする。$A$-加群としての基底を求め、平坦性を確認せよ。

<!-- solution-start -->
**詳細解答**

$T^3=2$ を使うと $T^m=2T^{m-3}$（$m\ge3$）となる。繰り返して任意の多項式を $a+bT+cT^2$ に直せる。

非零の $Q$ に対し $(T^3-2)Q$ は次数が $3+\deg Q\ge3$ なので、次数 $2$ 以下の代表は一意である。

よって $B\simeq A^3$ であり、任意の単射 $M'\to M$ とのテンソル積は三成分の単射になる。[平坦加群の定義](../../AG/AG3-12/index.md#def-ag3-12-flat-module)を満たす。
<!-- solution-end -->

### ETO1-A2 逆元の構成

- Level: A

$B=\mathbb F_5[T]/(T^2-3)$ がエタールであることを、微分係数の逆元を作って示せ。

<!-- solution-start -->
**詳細解答**

$\theta^2=3$ であり、$F'=2T$ である。$2\cdot3=6=1$ が $\mathbb F_5$ で成立するので

$$
(2\theta)\theta=2\theta^2=6=1.
$$

従って $2\theta$ の逆元は $\theta$ である。$F$ はモニック、$g=1$ なので[標準エタール表示の判定](#thm-eto1-standard-etale)によりエタールである。
<!-- solution-end -->

### ETO1-A3 持ち上げの補正

- Level: A

$C=\mathbb Q[\epsilon]/(\epsilon^2)$ とし、$F=T^2-1$ とする。$z=1+3\epsilon$ を $F(w)=0$ を満たす元に補正せよ。

<!-- solution-start -->
**詳細解答**

$I=(\epsilon)$ は二乗零で、$F$ はモニック、商における $F'(z)$ は $2$ で単元である。直接展開すると

$$
e=F(z)=(1+3\epsilon)^2-1=6\epsilon.
$$

$F'(z)=2+6\epsilon$ の逆元は、積が $1-9\epsilon^2=1$ となる $\frac12-\frac32\epsilon$ である。従って

$$
F'(z)^{-1}e=3\epsilon-9\epsilon^2=3\epsilon.
$$

従って[標準エタール表示の判定](#thm-eto1-standard-etale)の補正式から $w=z-3\epsilon=1$ を得る。$F(w)=0$ であり、$C/(\epsilon)$ 上の像も $1$ のままである。
<!-- solution-end -->

### ETO1-A4 非分岐だが平坦でない射

- Level: A

$A=\mathbb Z$、$B=\mathbb Z/3\mathbb Z$ が非分岐だがエタールでないことを示せ。

<!-- solution-start -->
**詳細解答**

任意の $A$-代数 $C$ に対して $B\to C$ は $3\cdot1_C=0$ のとき一意で、それ以外は存在しない。従って商への写像は単射であり、有限表示 $A/(3)$ なので[非分岐代数の定義](#def-eto1-unramified)を満たす。

一方乗法 $3:A\to A$ は単射だが、$B$ とテンソル積した乗法 $3:B\to B$ は零写像であり $B\ne0$ なので単射でない。平坦性が失われ、エタールではない。
<!-- solution-end -->

### ETO1-B1 三次多項式と標数

- Level: B

体 $k$、$a\in k^\times$ とし、$B=k[T]/(T^3-a)$ とする。$\operatorname{char}k\ne3$ と $\operatorname{char}k=3$ を分けてエタール性を判定せよ。

<!-- solution-start -->
**詳細解答**

$F'=3T^2$ である。標数が $3$ でなければ

$$
(3\theta^2)\frac{\theta}{3a}
=\frac{\theta^3}{a}=1.
$$

従って[標準エタール表示の判定](#thm-eto1-standard-etale)を適用できる。標数 $3$ なら $C=B[\epsilon]/(\epsilon^2)$、$I=(\epsilon)$ を取り、$T$ の像を $\theta$ または $\theta+\epsilon$ とする。後者も

$$
(\theta+\epsilon)^3-a
=\theta^3-a+3\theta^2\epsilon=0
$$

を満たす。$\epsilon\ne0$ なので二つの写像は異なるが商では一致する。非分岐性が壊れ、エタールでない。いずれの場合もモニック性により階数 $3$ の自由加群であるから、失われる条件は平坦性ではない。
<!-- solution-end -->

### ETO1-B2 基底変換と根の分離

- Level: B

$L=\mathbb F_3[T]/(T^2+1)$ とし、$\theta$ を $T$ の像とする。$L$ が体であること、$L/\mathbb F_3$ のエタール性、$L\otimes_{\mathbb F_3} L$ の代数構造を示せ。

<!-- solution-start -->
**詳細解答**

$\mathbb F_3$ の平方は $0,1$ だけなので $T^2=-1=2$ は根を持たない。二次多項式で根がないから既約であり、$L$ は体である。

$\theta^2=2$ より $(2\theta)\theta=4=1$ が $\mathbb F_3$ で成立するので[標準エタール表示の判定](#thm-eto1-standard-etale)が適用できる。

[多項式表示と方程式](../../AG/AG3-05/index.md#prop-ag3-05-equation)で右側の $L$ の生成元を $T$ と書き、左側の $L$ の元 $\theta$ を係数と見れば、テンソル積は

$$
L\otimes_{\mathbb F_3} L
\simeq L[T]/((T-\theta)(T+\theta)).
$$

評価写像 $T\mapsto(\theta,-\theta)$ は $L^2$ への代数準同型である。任意の $(u,v)$ に対し一次式 $(u+v)/2+(u-v)T/(2\theta)$ は指定された二値を取るので全射である。両側とも $L$ 上二次元だから単射でもあり、$L\times L$ に同型となる。
<!-- solution-end -->

### ETO1-B3 開埋込みによる持ち上げ

- Level: B

$A=k[s]$、$B=A_s$ とする。任意の $A$-代数 $C$、二乗零イデアル $I$ に対し $B\to C/I$ が存在するとき、$B\to C$ が一意に存在することを示せ。さらに $s\mapsto0$ に沿う基底変換の結果を求めよ。

<!-- solution-start -->
**詳細解答**

$B\to C/I$ の存在は $s$ の像 $\bar c$ が単元であることと同値である。その逆元の代表 $v\in C$ を取れば $cv=1+i$（$i\in I$）であり、

$$
c\,v(1-i)=(1+i)(1-i)=1.
$$

よって $s$ の像 $c$ は単元であり、[局所化の普遍性](../../AG/AG1-04/index.md#thm-ag1-04-universal)により $1/s\mapsto c^{-1}$ が一意に決まる。従って持ち上げが一意に存在する。

[多項式表示と方程式](../../AG/AG3-05/index.md#prop-ag3-05-equation)により、基底変換は $A_s\simeq A[U]/(sU-1)$ に $s=0$ を代入して

$$
A_s\otimes_A k\simeq k[U]/(-1)=0.
$$

従ってファイバーは空スキームである。開埋込みはエタールだが全射とは限らない。
<!-- solution-end -->

### ETO1-C1 分岐の除去と具体的な持ち上げ

- Level: C

$k$ を標数 $2$ でない体とし、$A=k[s]$、$B=A[T]/(T^2-s^2)$ とする。

1. $B$ の平坦性を示せ。
2. $s\ne0$ の開集合でエタールであることを示し、$s=0,T=0$ では非分岐性が失われることを示せ。
3. $C=k[\epsilon]/(\epsilon^2)$ に $s\mapsto b+\epsilon$（$b\in k^\times$）と写す。商 $C/(\epsilon)$ で $T\mapsto -b$ とした解の一意な持ち上げを補正式で求めよ。

<!-- solution-start -->
**詳細解答**

**平坦性（設問1）。** [標準エタール表示の判定の証明](#thm-eto1-standard-etale)で確認した首係数が $1$ の多項式による余りの一意性から、$1,\theta$ が基底なので $B\simeq A^2$、従って平坦である。

**エタールとなる開集合（設問2）。** $s$ を逆にできる環では

$$
(2\theta)\frac{\theta}{2s^2}=1.
$$

[標準エタール表示の判定](#thm-eto1-standard-etale)により $B_s$ は $A_s$ 上エタールである。

原点では $s\mapsto0$ とした $C=k[\epsilon]/(\epsilon^2)$ に $T\mapsto0$ または $\epsilon$ と写せる。両方の二乗が零で方程式を満たし、商では同じだが $C$ では異なる。

原点を含む主開集合 $D(g)$ の分母は、いずれの写像でも $c+n$（$c\ne0$、$n^2=0$）となる。

$$
(c+n)(c^{-1}-c^{-2}n)=1
$$

なので単元である。[局所化の普遍性](../../AG/AG1-04/index.md#thm-ag1-04-universal)から両写像は延長される。基底を原点を含む開集合に縮めても $s=0$ の評価を通るため、非分岐性の失敗は残る。

**持ち上げ（設問3）。** $z=-b$ を代表に取る。$s=b+\epsilon$ なので

$$
e=z^2-s^2=b^2-(b+\epsilon)^2=-2b\epsilon.
$$

$F'(z)=2z=-2b$ は単元である。[標準エタール表示の判定](#thm-eto1-standard-etale)の補正式において、補正量は $F'(z)^{-1}e=(-2b)^{-1}(-2b\epsilon)=\epsilon$ なので

$$
w=z-F'(z)^{-1}e=-b-\epsilon.
$$

実際 $w^2=(b+\epsilon)^2=s^2$ である。別の持ち上げを $w+d$、$d\in(\epsilon)$ とすると $2wd=0$ となる。$2w$ は単元だから $d=0$ であり、一意性が確認できる。
<!-- solution-end -->

## 8. 次に進むために

開集合の制限と違い、エタール射は基底の点の上に複数の異なる根を持てます。微小変化に対する一意性は、分岐がないことを表します。次講では有限なエタール被覆を使って、体拡大と根の置換を幾何学的な対称性として調べます。

参考文献：J. S. Milne, [Lectures on Étale Cohomology](https://www.jmilne.org/math/CourseNotes/lec.html), v2.21 (2013), §2 (Étale Morphisms)。一般の局所標準形・平坦性と非分岐性の同値条件については [Stacks Project, Étale morphisms](https://stacks.math.columbia.edu/tag/02GH) および [The structure theorem](https://stacks.math.columbia.edu/tag/025A)。
