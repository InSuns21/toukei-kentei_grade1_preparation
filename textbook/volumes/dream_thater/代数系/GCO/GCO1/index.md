# GCO1 連続Galois加群・コチェイン複体・制限と余制限

有限Galois拡大では [ANF14の加法的第1余サイクル](../../ANF/ANF14/index.md#def-anf14-additive-cocycle) によって作用のずれを扱った。無限拡大では [IWA18の連続1次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h1) を用いて、大域で生じたずれを局所で調べた。今回はそれらを全次数の一つの複体にまとめる。さらに、部分群へ情報を制限するだけでなく、有限指数なら部分群から全体へ情報を移せるようにする。後者は局所体の拡大で双対性を比較する際にも必要になる。

前提は IWA18、ANF14、CATB7-02（複体とホモトピー）である。係数群の演算は加法、群の演算は乗法で表す。群の単位元を $1$ と書く。$gm$ は群元 $g$ による係数 $m$ への作用であり、係数同士の積ではない。

## 1. 離散係数と有限商

射有限群 $G$ は有限群の逆極限であり、コンパクトな Hausdorff 位相群である。単位元の近傍には開正規部分群からなる基底がある。例えば絶対Galois群では有限Galois拡大への制限の核がその役割を担う（[IWA18の連続1次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h1)）。係数 $M$ は離散位相を持つ可換群とする。作用の連続性を、個々の係数を動かさない群元の集合（固定群）が単位元の近傍を含む、という条件で表したい。これは [IWA18の連続1次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h1) の係数条件を全次数で用いるためである。

<a id="def-gco1-discrete-module"></a>

<!-- formal-statement-start -->
> **定義（離散連続Galois加群）**
>
> 射有限群 $G$ と離散可換群 $M$ を取る。$G$ が $M$ に左から群自己同型として作用し、各 $m\in M$ の固定群

$$
G_m=\{g\in G:gm=m\}

$$

> が開であるとき、$M$ を離散連続 $G$ 加群とする。$G$ がGalois群の場合には離散連続Galois加群という。
<!-- formal-statement-end -->

作用が連続なら $g\mapsto gm$ による一点集合 $\{m\}$ の逆像が開なので、$G_m$ は開である。

逆に $G_m$ が開なら、写像 $g\mapsto gm$ は各開剰余類 $gG_m$ 上で一定である。$M$ が離散なので、作用写像は各開集合 $gG_m\times\{m\}$ 上で一定となり連続である。

<!-- definition-example-start: def-gco1-discrete-module -->
**定義の確認**。 $G=C_2=\langle s\mid s^2=1\rangle=\{1,s\}$ を位数2の有限離散巡回群、$M=\mathbb Z$ とし $sm=-m$ とする。符号反転は

$$
s^2m=m,\qquad s(m+m')=sm+sm'
$$

を満たすので自己同型による作用である。

$m=0$ の固定群は $G$、$m\ne0$ では $-m\ne m$ なので $\{1\}$ であり、ともに開である。従って係数が無限群でも離散連続加群になる。
<!-- definition-example-end -->

一方、有限個の値だけを調べるときは、それらの固定群の共通部分を考えればよい。部分群 $U$ の全元が固定する係数の集合を $M^U$ と書く。以下で $G^0$ は一点集合とする。$G^n$ から $M$ への連続写像をコチェイン（余鎖）といい、その集合は点ごとの加法で可換群となる。連続写像は各点の近くで一定である。実は一つの有限商で全体を計算できる。

<a id="thm-gco1-finite-factor"></a>

<!-- formal-statement-start -->
> **定理（連続コチェインの有限商への因子化）**
>
> 射有限群 $G$、離散連続 $G$ 加群 $M$、整数 $n\ge0$ と連続写像 $f:G^n\to M$ を取る。ある開正規部分群 $U\triangleleft G$ が存在して、$f$ は

$$
G^n\longrightarrow (G/U)^n\longrightarrow M^U

$$

> と因子化する。ここで $M^U$ は $U$ の全元に固定される係数の部分群であり、$G/U$ が自然に作用する。
<!-- formal-statement-end -->

見取り図：各点の近傍で写像が一定になることを、コンパクト性で有限個に絞り、すべての近傍と係数に共通する開正規部分群を選ぶ。

<!-- proof-start -->
### 証明

$n>0$ とする。任意の $x=(x_1,\ldots,x_n)$ に対して $f^{-1}(\{f(x)\})$ は開である。積位相と単位元の近傍基底から、開正規部分群 $U_x$ を選んで

$$
x_1U_x\times\cdots\times x_nU_x
\subset f^{-1}(\{f(x)\})
$$

とできる。このような積集合は $G^n$ を覆う。有限個の積のコンパクト性から有限個 $x^{(1)},\ldots,x^{(r)}$ の集合で覆える。$V=\bigcap_j U_{x^{(j)}}$ は開正規である。任意の $y$ が第 $j$ の積集合に入るなら、各座標を右から $V$ の元で掛けてもその積集合に留まる。従って値は変わらず $f$ は $(G/V)^n$ を経由する。また像は高々 $r$ 個の値である。

[離散連続Galois加群の定義](#def-gco1-discrete-module) により、各像の元 $m$ の固定群 $G_m$ は単位元を含む開集合である。その中に近傍基底から開正規部分群 $W_m$ を選び、

$$
U=V\cap\bigcap_{m\in f(G^n)}W_m
$$

と置く。有限交叉なので開正規であり、$U$ は像を固定する。従って目的の因子化が得られる。$n=0$ では一点での値の固定群内の開正規部分群を選べばよい。

$u\in U,g\in G,m\in M^U$ に対して $u(gm)=g(g^{-1}ug)m=gm$ なので $gm\in M^U$ である。さらに $gU=g'U$ なら $g'=gu$ と書け、$g'm=gm$。これで商の作用も定まる。$U$ の剰余類は開被覆をなし、コンパクト性から有限個なので $G/U$ は有限群である。
<!-- proof-end -->

例えば $G=\mathbb Z_p$ が $\mathbb Z/p\mathbb Z$ に自明に作用するとき、$f(x)=x\bmod p$ は $U=p\mathbb Z_p$ によって有限商へ因子化する。ただし全コチェインについて一つの $U$ を固定できるとは限らない。$G$ 自身を有限群と同一視してはならない。

## 2. 非斉次微分を全次数へ伸ばす

[IWA18の連続2次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h2) では2変数の写像と3変数の整合式が現れた。これを任意の変数の個数に拡張する。最初の項だけが係数への作用を伴い、中央の項では隣接する群元を掛け、最後の項では末尾を落とす。$\operatorname{Map}_{\mathrm{cont}}$ は連続写像全体を表す。$d^n$ の上付き $n$ は冪ではなく入力の次数であり、ここでの微分は [余鎖複体の微分](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-complex) と同じく次数を上げる加法準同型で、解析学の導関数ではない。入力の次数が分かるときは $df=d^nf$ と略記する。二乗零の条件はこの後で証明する。

<a id="def-gco1-cochains"></a>

<!-- formal-statement-start -->
> **定義（非斉次連続コチェインと微分）**
>
> 射有限群 $G$ と離散連続 $G$ 加群 $M$ に対し、$n\ge0$ で

$$
C^n(G,M)=\operatorname{Map}_{\mathrm{cont}}(G^n,M)

$$

> と置く。$C^0(G,M)=M$、負次数は零群とする。微分 $d^n:C^n\to C^{n+1}$ は

$$
\begin{aligned}
(d^nf)(g_1,\ldots,g_{n+1})
={}&g_1 f(g_2,\ldots,g_{n+1})\\
&+\sum_{i=1}^{n}(-1)^i
 f(g_1,\ldots,g_ig_{i+1},\ldots,g_{n+1})\\
&+(-1)^{n+1}f(g_1,\ldots,g_n)
\end{aligned}

$$

> で定める。次数0では空の和を零とし、$(d^0m)(g)=gm-m$ と読む。
<!-- formal-statement-end -->

各項は群の乗法、作用、連続写像の合成なので連続であり、有限和も連続である。加法性は作用が群自己同型であることから従う。

<!-- definition-example-start: def-gco1-cochains -->
**定義の確認**。 $G=C_2=\{1,s\}$、$M=\mathbb Z$ を符号反転作用とする。$f(1)=0,f(s)=3$ と置く。有限離散群なので連続である。微分は
$$
(df)(s,s)=s f(s)-f(1)+f(s)=-3-0+3=0.
$$
残りの組 $(1,1),(1,s),(s,1)$ でもそれぞれ $0-0+0$、$3-3+0$、$0-3+3$ となる。従って $df=0$。一方 $d^0(1)(s)=-2$ なので、微分の最初の作用項は省けない。
<!-- definition-example-end -->

この微分を二度適用すると零になることを確かめたい。まず低次数を直接計算する。次数0では

$$
\begin{aligned}
(d^1d^0m)(g,h)
&=g(hm-m)-(ghm-m)+(gm-m)\\
&=ghm-gm-ghm+m+gm-m=0.
\end{aligned}
$$

次数1では $f\in C^1$ として

$$
\begin{aligned}
(d^2d^1f)(g,h,k)
={}&ghf(k)-gf(hk)+gf(h)\\
&-ghf(k)+f(ghk)-f(gh)\\
&+gf(hk)-f(ghk)+f(g)\\
&-gf(h)+f(gh)-f(g)=0.
\end{aligned}
$$

次数2では $z\in C^2$ とし、$d^3d^2z$ を $(g,h,k,l)$ で評価する。五つの行は外側の微分の五項に対応する。

$$
\begin{aligned}
&ghz(k,l)-gz(hk,l)+gz(h,kl)-gz(h,k)\\
&-ghz(k,l)+z(ghk,l)-z(gh,kl)+z(gh,k)\\
&+gz(hk,l)-z(ghk,l)+z(g,hkl)-z(g,hk)\\
&-gz(h,kl)+z(gh,kl)-z(g,hkl)+z(g,h)\\
&+gz(h,k)-z(gh,k)+z(g,hk)-z(g,h)=0.
\end{aligned}
$$

結合律によって括弧の違いが消え、各項が正負一回ずつ現れる。一般次数でもこの消去を見える形にするため、群元の列を別の座標で表そう。

## 3. 同次表示：座標を一つ増やすと微分は削除になる

非斉次コチェインの $g_i$ を、隣り合う二点の比 $x_{i-1}^{-1}x_i$ と読む。点列を同時に左から動かしたとき値も同じ作用で動く写像（同変写像）を用いれば、最初の作用項も他の項と同じ形にできる。新しい記号 $\delta$ はこの点列表示での微分である。

<a id="def-gco1-homogeneous"></a>

<!-- formal-statement-start -->
> **定義（同次連続コチェイン）**
>
> 射有限群 $G$ と離散連続 $G$ 加群 $M$ に対し、整数 $n\ge0$ で $D_G^n$ を連続写像 $F:G^{n+1}\to M$ で

$$
F(ax_0,\ldots,ax_n)=aF(x_0,\ldots,x_n)

$$

> をすべての $a,x_i\in G$ について満たすものの加法群とする。微分 $\delta:D_G^n\to D_G^{n+1}$ は

$$
(\delta F)(x_0,\ldots,x_{n+1})
=\sum_{i=0}^{n+1}(-1)^iF(x_0,\ldots,\widehat{x_i},\ldots,x_{n+1})

$$

> とする。帽子はその座標を削除することを表す。
<!-- formal-statement-end -->

負次数の群は零群とする。削除と全座標への左作用は可換なので、各削除項は同変性を保つ。削除写像は連続で、有限和と符号反転は係数群の連続な加法演算だから、$\delta F$ は連続かつ同変である。$\delta$ は加法準同型となる。

<!-- definition-example-start: def-gco1-homogeneous -->
**定義の確認**。 先の符号作用の例で

$$
F(x_0,x_1)=x_0 f(x_0^{-1}x_1)
$$

と置く。この式は隣接比を $f$ の入力に戻し、値に先頭の群元を作用させる。例えば

$$
F(s,1)=s f(s^{-1})=s\cdot3=-3.
$$

同じ計算で $F(1,1)=F(s,s)=0$、$F(1,s)=3$ となる。同時に $s$ を掛けると対角の値は零のまま、非対角の値は反転するので同変条件を満たす。有限群なので連続である。例えば

$$
(\delta F)(1,s,1)=F(s,1)-F(1,1)+F(1,s)=-3-0+3=0.
$$
<!-- definition-example-end -->

<a id="thm-gco1-homogeneous-isomorphism"></a>

<!-- formal-statement-start -->
> **定理（同次・非斉次表示の同型）**
>
> 射有限群 $G$ と離散連続 $G$ 加群 $M$ について、各 $n\ge0$ で次の二つの写像 $\Phi:C^n(G,M)\to D_G^n$ と $\Psi:D_G^n\to C^n(G,M)$ は互いに逆の加法群の同型であり、微分と可換である。

$$
(\Phi f)(x_0,\ldots,x_n)
=x_0 f(x_0^{-1}x_1,\ldots,x_{n-1}^{-1}x_n),

$$

$$
(\Psi F)(g_1,\ldots,g_n)
=F(1,g_1,g_1g_2,\ldots,g_1\cdots g_n).

$$
<!-- formal-statement-end -->

見取り図：原点を $x_0$ に移し、隣接比から元の点列を復元する。座標を削ると比が一つ結合する。

<!-- proof-start -->
### 証明

$\Phi f$ は連続である。各比は全座標を左から $a$ 倍しても変わらず、先頭係数 $x_0$ だけが $ax_0$ となるため同変である。$\Psi F$ の連続性は積写像との合成で従う。どちらも加法的である。

累積積の隣接比は $(g_1\cdots g_{i-1})^{-1}(g_1\cdots g_i)=g_i$ なので $\Psi\Phi f=f$。逆に $g_i=x_{i-1}^{-1}x_i$ と置くと $g_1\cdots g_i=x_0^{-1}x_i$ であり、同変性を用いて

$$
\Phi\Psi F(x_0,\ldots,x_n)
=x_0F(1,x_0^{-1}x_1,\ldots,x_0^{-1}x_n)
=F(x_0,\ldots,x_n).
$$

微分を比較するには $n+2$ 個の点を取る。最初の点を削ると $x_1=x_0g_1$ が先頭になるから、その項は $x_0g_1 f(g_2,\ldots,g_{n+1})$。第 $i$ 点（$1\le i\le n$）を削ると、$x_{i-1}^{-1}x_{i+1}=g_ig_{i+1}$ となり他の比は不変である。末尾を削ると最後の比 $g_{n+1}$ がなくなる。それぞれの符号を保ったまま加えると

$$
\begin{aligned}
(\delta\Phi f)(x_0,\ldots,x_{n+1})
={}&x_0g_1 f(g_2,\ldots,g_{n+1})\\
&+\sum_{i=1}^n(-1)^i x_0 f(g_1,\ldots,g_ig_{i+1},\ldots,g_{n+1})\\
&+(-1)^{n+1}x_0 f(g_1,\ldots,g_n)\\
={}&x_0(d^nf)(g_1,\ldots,g_{n+1})\\
={}&(\Phi d^nf)(x_0,\ldots,x_{n+1}).
\end{aligned}
$$

となる。これで微分との可換性が得られる。
<!-- proof-end -->

<a id="thm-gco1-square-zero"></a>

<!-- formal-statement-start -->
> **定理（連続コチェイン微分の二乗零）**
>
> 任意の射有限群 $G$、離散連続 $G$ 加群 $M$ と全整数 $n\ge0$ について、

$$
d^{n+1}d^n=0

$$

> が成立する。したがって上の群と微分は余鎖複体をなす。
<!-- formal-statement-end -->

見取り図：先の低次数計算で現れた相殺を、同次表示で二点の削除順の違いとして説明する。

<!-- proof-start -->
### 証明

同次表示の $\delta\delta F$ は二つの点を削る和である。元の位置 $i<j$ を削る方法は二通りしかない。

先に $i$ を削ると元の $j$ は位置 $j-1$ に移るので、係数は $(-1)^{i+j-1}$ となる。先に $j$ を削ると位置 $i$ は変わらず、係数は $(-1)^{j+i}$ になる。

結果の点列は同じで符号が逆である。全ての二点の組がこのように相殺し、$\delta^2=0$ を得る。

[同次・非斉次表示の同型](#thm-gco1-homogeneous-isomorphism) によって

$$
\Phi d^{n+1}d^n=\delta^2\Phi=0
$$

となる。$\Phi$ は単射なので $d^{n+1}d^n=0$ が全次数で成立する。
<!-- proof-end -->

## 4. コホモロジーと制限

[余鎖複体のコホモロジー](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cohomology) を上の複体に適用する。微分で消える余鎖（余サイクル）を、前の次数から来た微分の像（余境界）で割る。$[f]$ は余サイクル $f$ の商における類を表す。

<a id="def-gco1-cohomology"></a>

<!-- formal-statement-start -->
> **定義（連続群コホモロジー）**
>
> 射有限群 $G$、離散連続 $G$ 加群 $M$ に対し、$n\ge0$ で

$$
Z^n(G,M)=\ker d^n,\qquad B^n(G,M)=\operatorname{im}d^{n-1},

$$

$$
H^n(G,M)=Z^n(G,M)/B^n(G,M)

$$

> と定める。ただし $B^0=0$ とする。
<!-- formal-statement-end -->

[微分の二乗零](#thm-gco1-square-zero) により $B^n\subset Z^n$ だから商が定まる。$H^0(G,M)=M^G$ は全群元による固定部分群である。

1 次の条件 $d^1f=0$ は

$$
f(gh)=f(g)+gf(h)
$$

と同値である。$B^1$ は $g\mapsto gm-m$ の全体なので、[IWA18の1次の定義](../../IWA/IWA18/index.md#def-iwa18-h1) と一致する。

2 次の条件 $d^2z=0$ と $B^2=\{d^1f\}$ も [IWA18の2次の定義](../../IWA/IWA18/index.md#def-iwa18-h2) と一致する。

<!-- definition-example-start: def-gco1-cohomology -->
**定義の確認**。 符号反転作用の $C_2$ と $\mathbb Z$ では固定元は $m=-m$ を満たすので $H^0=0$。1次では $df(1,1)=f(1)$ なので余サイクルは $f(1)=0$。$df(s,s)=-f(s)+f(s)=0$ で、残る二組も零。任意の整数 $a=f(s)$ が許される。余境界は $f(s)=-2m$ だから偶数に限られ、$H^1\simeq\mathbb Z/2\mathbb Z$ となる。
<!-- definition-example-end -->

閉部分群 $H\subseteq G$ は射有限群で、$M$ の作用を制限しても各固定群は $H$ において開である。群の範囲だけを狭める操作は余鎖の全次数でできる。

<a id="thm-gco1-restriction"></a>

<!-- formal-statement-start -->
> **命題（連続群コホモロジーの制限写像）**
>
> 射有限群 $G$、閉部分群 $H$、離散連続 $G$ 加群 $M$ に対し、写像を $H^n$ に制限する準同型

$$
\operatorname{res}:C^n(G,M)\to C^n(H,M)

$$

> は微分と可換であり、各次数で $\operatorname{res}_H^G:H^n(G,M)\to H^n(H,M)$ を誘導する。閉部分群 $L\subseteq H\subseteq G$ に対し

$$
\operatorname{res}_L^H\operatorname{res}_H^G=\operatorname{res}_L^G.

$$
<!-- formal-statement-end -->

見取り図：微分は部分群内の積と作用だけを使う。したがって先に微分してから制限しても、先に制限しても同じになる。

<!-- proof-start -->
### 証明

$h_1,\ldots,h_{n+1}\in H$ なら積 $h_ih_{i+1}$ も $H$ に属する。$d^n$ の全項について、$f$ を先に制限しても各評価点・作用・符号は変わらない。従って

$$
d\operatorname{res}=\operatorname{res}d
$$

が成立する。次数 0 では制限前後の $C^0=M$ は同じで、式は $hm-m$ に一致する。

[コホモロジーの関手性](../../../基礎論系/CATB/CATB7-01/index.md#thm-catb7-01-cohomology-functor) によって誘導写像は $[f]\mapsto[f|_{H^n}]$ となる。

二度の制限は $L^n$ への一度の制限と余鎖上で等しいので商でも等しい。
<!-- proof-end -->

$G=C_6=\langle s\rangle$、$H=\langle s^2\rangle$、$M=\mathbb Z/9\mathbb Z$ を自明作用とする。自明作用では余境界が零で、1次余サイクルは群準同型であるから、$H^1(G,M)$ は準同型全体の群である。生成元の値 $a=f(s)$ は

$$
6a=0\quad\Longleftrightarrow\quad a\in\{0,3,6\}
$$

を満たす。逆にその値なら $f(s^i)=ia$ は法6で矛盾なく定まる。$H$ に制限した値は $f(s^2)=2a$。例えば $a=3$ は $6$ に移る。

$H^1(H,M)$ の生成元値も $3b=0$ を満たす $0,3,6$ である。

## 5. 有限指数の余制限を作る

制限とは逆向きに $H$ での情報を $G$ へ運びたい。$H$ が開なら剰余類の数は有限である。しかし $H$ 上のコチェインに $G$ の元をそのまま代入することはできない。そこで、まず全群上へ $H$ の作用と整合する形で広げ、それから全剰余類について和を取る。

以後この節では $H$ を開部分群とする。$H\backslash G$ は $Ht$ という形の右剰余類の集合である（$H$ が正規とは限らないので商群ではない）。各剰余類が開で、コンパクトな $G$ を覆うため有限個である。その個数を指数 $[G:H]$ と書く。

各剰余類から代表 $t$ を一つ選んだ集合を $T$ とし、$H$ 自身の代表は $1$ とする。各 $x\in G$ を唯一 $x=ht$ と書いて $r_T(x)=h$ と置く。任意の $a\in H$ に対して

$$
r_T(ax)=ar_T(x)
$$

であり、各開集合 $Ht$ 上では $r_T(x)=xt^{-1}$ なので連続である。

全群 $G$ 上の点列を入力とし、同変性だけを $H$ に要求する余鎖の群を $D_H^n(G)$ と書く。すなわち $F:G^{n+1}\to M$ は連続で、任意の $a\in H$ に対して

$$
F(ax)=aF(x)
$$

を満たす。ここで $x$ は点列全体、$ax$ は各座標を左から $a$ 倍した点列を指す。

[同次連続コチェインの微分](#def-gco1-homogeneous) と同じ削除微分 $\delta$ はこの条件を保つ。$D_H^\bullet(G)$ は全次数をまとめた複体の記号である。

$D_H^n(H)$ は [同次連続コチェイン](#def-gco1-homogeneous) を群 $H$ で作ったものである。

<a id="def-gco1-transfer"></a>

<!-- formal-statement-start -->
> **定義（余制限の余鎖写像）**
>
> 射有限群 $G$、開部分群 $H$、離散連続 $G$ 加群 $M$ と右剰余類の代表集合 $T$ を取る。$r_T(ht)=h$ とする。整数 $n\ge0$ で同次連続コチェイン $F\in D_H^n(H)$ に対し、$x=(x_0,\ldots,x_n)\in G^{n+1}$ で

$$
(\mathcal C_TF)(x)=
\sum_{t\in T}t^{-1}F(r_T(tx_0),\ldots,r_T(tx_n))

$$

> と定める。これを余制限を構成する余鎖写像とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-gco1-transfer -->
**定義の確認**。 $G=C_2=\{1,s\}$、$H=\{1\}$、$M=\mathbb Z$ を符号反転作用、$T=\{1,s\}$ とする。次数0の同次余鎖は $F(1)=m$ の形で、$H$ は自明群だから同変であり連続である。全ての $x\in G$ で $r_T(x)=1$ なので $(\mathcal C_TF)(x)=m+sm=m-m=0$。出力は連続で、$s$ の同時左作用でも零のままである。自明作用に替えると $m+m=2m$ となり、作用を含めた和が必要と分かる。
<!-- definition-example-end -->

この構成を二段に分ける。上付き $*$ は写像を入力側の各座標に適用する引戻しを表す。$r_T^*F(x)=F(r_T(x_0),\ldots,r_T(x_n))$ は $D_H^n(G)$ に属する。任意の $B\in D_H^n(G)$ に対して

$$
(\mathcal N B)(x)=\sum_{t\in T}t^{-1}B(tx_0,\ldots,tx_n)
$$

と置く。ここで $\mathcal N$ は $B$ が固定されているなら代表集合を替えても変わらない。実際 $t'=ht$ なら $t'^{-1}B(t'x)=t^{-1}h^{-1}hB(tx)=t^{-1}B(tx)$ である。ただし $r_T$ 自身は代表に依存する。後でコホモロジー上でその依存が消えることを示す。

<a id="thm-gco1-transfer-map"></a>

<!-- formal-statement-start -->
> **命題（余制限の余鎖写像性）**
>
> 射有限群 $G$、開部分群 $H$、離散連続 $G$ 加群 $M$ のもとで、上の $\mathcal C_T=\mathcal N r_T^*$ は同次余鎖複体 $D_H^\bullet(H)\to D_G^\bullet$ の余鎖写像である。
<!-- formal-statement-end -->

見取り図：座標ごとの写像は点の削除と可換である。また右乗法は剰余類を置換するので、和を取ると $G$ の作用と整合する。

<!-- proof-start -->
### 証明

$r_T$ は連続で $H$ 同変なので、$r_T^*$ は連続性と $H$ 同変性を保つ。$\mathcal N$ の連続性は有限和と作用の連続性から従う。任意の $a\in G$ に対し、右から $a$ を掛けると剰余類 $Ht$ は $Hta$ に移り、その操作は逆元 $a^{-1}$ を持つ置換である。従って各 $t$ について唯一の $u\in T,h\in H$ が存在して $ta=hu$。このとき $t^{-1}h=au^{-1}$ であり、

$$
\begin{aligned}
(\mathcal N B)(ax)
&=\sum_{t\in T}t^{-1}B(tax)\\
&=\sum_{t\in T}t^{-1}hB(ux)\\
&=a\sum_{u\in T}u^{-1}B(ux)
=a(\mathcal N B)(x).
\end{aligned}
$$

これで $G$ 同変性を得る。各座標への $r_T$ の適用、および全座標への $t$ の左作用は、任意の一座標を削る操作と可換である。係数への $t^{-1}$ の作用は加法的なので、各削除項の符号も保たれ、

$$
\delta r_T^*=r_T^*\delta,\qquad
\delta\mathcal N=\mathcal N\delta
$$

となる。従って合成も微分と可換である。
<!-- proof-end -->

[同次・非斉次表示の同型](#thm-gco1-homogeneous-isomorphism) を両群に使えば非斉次複体の写像も得られる。特に次数0では $m\in M^H$ の同次表示は $h\mapsto hm=m$ だから、コホモロジーで得られる値は $\sum_{t\in T}t^{-1}m$ である。これは固定元を全剰余類について足す操作である。

## 6. 代表を替えても同じになる理由

余鎖の段階で $r_T$ を替えると値が変わる可能性がある。そこで [余鎖ホモトピー](../../../基礎論系/CATB/CATB7-02/index.md#def-catb7-02-cochain-homotopy) を使う。二つの点列の写像を、左から右へ一座標ずつ取り替える和で結ぶことができる。

<a id="lem-gco1-prism"></a>

<!-- formal-statement-start -->
> **補題（点列写像のホモトピー）**
>
> 位相群 $J$ が位相空間 $X,Y$ に連続に左作用し、離散可換群 $M$ に連続に群自己同型として作用する。$a,b:X\to Y$ は連続な $J$ 同変写像とする。連続同変写像 $Y^{n+1}\to M$ からなる同次余鎖群に削除微分 $\delta$ を入れる。$a^*,b^*$ は点列の各座標にそれぞれ $a,b$ を適用する写像とする。このとき次の次数を1下げる写像を $P^n$ とする（$P^0=0$）。

$$
\begin{aligned}
(P^nF)(x_0,\ldots,x_{n-1})
=\sum_{i=0}^{n-1}(-1)^i
 F(ax_0,\ldots,ax_i,bx_i,\ldots,bx_{n-1}).
\end{aligned}

$$

> ここで $P^0$ の終域は零群とする。各次数で（$\delta$ の始域は直前の写像の終域に合わせる）

$$
\delta P^n+P^{n+1}\delta=b^*-a^*

$$

> が成立する。
<!-- formal-statement-end -->

見取り図：点列の切替位置で同じ入力点が $a$ と $b$ の両方で写される（像が等しいとは限らない）。そのどちらかを削ると隣の切替位置と打ち消し合う。残るのは全点が $b$ の列と全点が $a$ の列だけである。

<!-- proof-start -->
### 証明

有限和であり、$a,b,F$ の連続性と同変性から $P^nF$ も同じ条件を満たす。各項は $n+1$ 個の座標を持つ。次数0では

$$
(P^1\delta F)(x_0)
=(\delta F)(ax_0,bx_0)=F(bx_0)-F(ax_0)
$$

である。一般に $(x_0,\ldots,x_n)$ における $P^{n+1}\delta F$ を展開する。切替位置 $i=0,\ldots,n$ の列

$$
(ax_0,\ldots,ax_i,bx_i,\ldots,bx_n)
$$

から位置 $j=0,\ldots,n+1$ を削る項の符号は $(-1)^{i+j}$ である。

$j<i$ なら元の点 $x_j$ を先に削り、切替位置を $i-1$ とした $\delta P^nF$ の項と同じ列になる。その符号は $(-1)^{j+i-1}$ で反対である。

$j>i+1$ なら元の点 $x_{j-1}$ を先に削り、切替位置 $i$ とした $\delta P^nF$ の項と同じ列になり、符号は $(-1)^{j-1+i}$ で反対である。

$\delta P^nF$ の各項では、削った元の点は切替点ではないので、この二通りのどちらかに一意に対応する。

残る $j=i$ では $ax_i$ が消え、符号は $+1$、列は

$$
(ax_0,\ldots,ax_{i-1},bx_i,\ldots,bx_n)
$$

である。$j=i+1$ では $bx_i$ が消え、符号は $-1$、列は

$$
(ax_0,\ldots,ax_i,bx_{i+1},\ldots,bx_n)
$$

である。$i<n$ の後者と $i+1$ の前者が同じ列なので相殺する。$i=0$ の前者は全て $b$、$i=n$ の後者は全て $a$ であり、差 $b^*F-a^*F$ が残る。
<!-- proof-end -->

この補題は、例えば $a,b$ が二種類の代表から作った $r_T,r_{T'}:G\to H$ のときに使える。どちらも $H$ 同変なので、補題の $J=H,X=G,Y=H$ として適用できる。

<a id="thm-gco1-transfer-independence"></a>

<!-- formal-statement-start -->
> **定理（余制限の代表非依存性）**
>
> 射有限群 $G$、開部分群 $H$、離散連続 $G$ 加群 $M$ に対し、$\mathcal C_T$ が誘導するコホモロジー上の写像

$$
\operatorname{cor}_H^G:H^n(H,M)\to H^n(G,M)

$$

> は全次数で代表集合の選択によらない。
<!-- formal-statement-end -->

見取り図：代表変更の差をホモトピーとして表し、その式の両辺に剰余類和を施す。余サイクルに対して差は余境界になる。

<!-- proof-start -->
### 証明

[点列写像のホモトピー](#lem-gco1-prism) に $a=r_T,b=r_{T'}$ を代入すると

$$
r_{T'}^*-r_T^*=\delta P+P\delta
$$

を得る。剰余類和 $\mathcal N$ は固定された入力に対し代表非依存で、微分と可換であることを [余制限の余鎖写像性](#thm-gco1-transfer-map) の証明で確認した。従って

$$
\mathcal C_{T'}-\mathcal C_T
=\delta(\mathcal NP)+(\mathcal NP)\delta.
$$

$\mathcal NP$ は同次余鎖複体の次数を1下げる準同型である。[余鎖ホモトピーの同値性とコホモロジー不変性](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-homotopy-invariance) により二つの誘導射は一致する。次数0では $P^0=0$ なので余サイクル上で差そのものが零である。[同次・非斉次表示の同型](#thm-gco1-homogeneous-isomorphism) によって非斉次表示でも同じ結論になる。
<!-- proof-end -->

### 具体例：余鎖は変わっても類は変わらない

$G=\langle h,t\mid h^2=t^2=1,ht=th\rangle=C_2\times C_2$、$H=\langle h\rangle$、$M=\mathbb Z$ とする。作用は $hm=-m$、$tm=m$ とする。この二つの自己同型は位数が2以下で可換なので、定義関係を満たし $G$ の作用になる。全群が有限離散だから連続である。$c(1)=0,c(h)=1$ は [連続1次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h1) の条件を満たす（$h^2=1$ に対して $1+h\cdot1=0$、単位元を含む積では恒等式となる）。同次表示を $F(a,b)=a c(a^{-1}b)$ とする。

$T=\{1,t\}$ では $r_T(1)=r_T(t)=1$、$r_T(h)=r_T(ht)=h$ である。[余制限の余鎖写像](#def-gco1-transfer) を $(1,h)$ と $(1,t)$ で評価すると、非斉次の生成元値は

$$
\begin{aligned}
b_T(h)&=F(1,h)+t^{-1}F(1,h)=2,\\
b_T(t)&=F(1,1)+t^{-1}F(1,1)=0.
\end{aligned}
$$

$T'=\{1,ht\}$ では $r_{T'}(1)=r_{T'}(ht)=1$、$r_{T'}(h)=r_{T'}(t)=h$ である。今度は $(ht)^{-1}$ が符号反転するので

$$
\begin{aligned}
b_{T'}(h)&=F(1,h)+(ht)^{-1}F(1,h)=0,\\
b_{T'}(t)&=F(1,h)+(ht)^{-1}F(1,h)=0.
\end{aligned}
$$

差 $b_{T'}-b_T$ は $h$ で $-2$、$t$ で $0$ となる。これは $m=1$ の余境界 $g\mapsto gm-m$ と生成元で一致する。どちらも余サイクルであり、積の条件で $ht$ の値も決まるので全群元で一致する。余鎖そのものは異なってもコホモロジーでは同じ類になる、という代表非依存性の具体例である。

## 7. 合成すると何が起こるか

制限してから戻る操作は、情報を失った後に元に戻るという意味の逆写像ではない。全体での類を各剰余類に移し直すので、有限指数倍が現れる。

<a id="thm-gco1-transfer-composition"></a>

<!-- formal-statement-start -->
> **定理（制限と余制限の合成および推移性）**
>
> 射有限群 $G$、開部分群 $H$、離散連続 $G$ 加群 $M$ と整数 $n\ge0$ に対し

$$
\operatorname{cor}_H^G\operatorname{res}_H^G
=[G:H]\operatorname{id}_{H^n(G,M)}.

$$

> $L$ が $H$ の開部分群なら

$$
\operatorname{cor}_H^G\operatorname{cor}_L^H
=\operatorname{cor}_L^G.

$$
<!-- formal-statement-end -->

見取り図：同次余鎖の制限後の延長は、元の余鎖とホモトピーで結ばれる。元の余鎖の各剰余類項は同変性により同じ値になる。二段の余制限では二段の代表を掛けて全体の代表にできる。

<!-- proof-start -->
### 証明

まず $i:H\hookrightarrow G$ とし、$D_G^n$ を $D_H^n(G)$ に含める写像を $j$ と書く。同次余鎖を制限し $r_T$ で延長した写像は、各座標へ $i r_T$ を適用したものに等しい。[点列写像のホモトピー](#lem-gco1-prism) に $J=H$、$X=Y=G$、$a=\operatorname{id}_G$、$b=i r_T$ を代入する。どちらも連続 $H$ 同変なので

$$
r_T^*\operatorname{res}-j=\delta P+P\delta
$$

が $D_H^\bullet(G)$ への写像として成り立つ。$\mathcal N$ を施すと

$$
\mathcal C_T\operatorname{res}-\mathcal Nj
=\delta\mathcal NP+\mathcal NP\delta.
$$

$F$ が $G$ 同変なら各項は $t^{-1}F(tx)=t^{-1}tF(x)=F(x)$ なので $\mathcal Nj(F)=[G:H]F$。従って [余鎖ホモトピーの不変性](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-homotopy-invariance) を適用して第一式を得る。

次に $T$ を $H\backslash G$ の代表、$S$ を $L\backslash H$ の代表とする。任意の $x\in G$ は $x=ht$、さらに $h=ls$ と唯一書けるため、$ST=\{st:s\in S,t\in T\}$ は $L\backslash G$ の代表である。この分解から

$$
r_{ST}(x)=r_S(r_T(x)).
$$

$r_T(tx_j)=h_j$ と置くと $tx_j=h_j t_j$。$s\in S\subset H$ について $stx_j=sh_j t_j$ だから $r_T(stx_j)=sh_j=s r_T(tx_j)$。これにより $F\in D_L^n(L)$ に対する二段の和は

$$
\begin{aligned}
(\mathcal C_T\mathcal C_S F)(x)
&=\sum_{t\in T}\sum_{s\in S}
 t^{-1}s^{-1}F(r_S(s r_T(tx_0)),\ldots,
 r_S(s r_T(tx_n)))\\
&=\sum_{t\in T}\sum_{s\in S}
 (st)^{-1}F(r_{ST}(stx_0),\ldots,r_{ST}(stx_n))\\
&=(\mathcal C_{ST}F)(x).
\end{aligned}
$$

よって選んだ代表では余鎖段階で一致する。[余制限の代表非依存性](#thm-gco1-transfer-independence) により誘導写像として一般に第二式が成立する。
<!-- proof-end -->

逆順の $\operatorname{res}_H^G\operatorname{cor}_H^G$ は一般には指数倍ではない。第5節の符号作用 $C_2$ と $H=\{1\}$、$M=\mathbb Z$ では $H^0(H,M)=\mathbb Z$ に対し $H^0(G,M)=0$ だから逆順の合成は零だが、指数倍は $m\mapsto2m$ である。また開でない閉部分群では剰余類が無限個になる。実際、有限個なら $H$ の補集合が残りの閉剰余類の有限和集合となり、$H$ が開になってしまう。無限個の場合、離散可換群で無限和は一般には定義されない。従って余制限の構成を無条件に流用できない。

### 具体計算：指数2の部分群

第4節の $C_6$、$H=\langle s^2\rangle$、自明作用の $M=\mathbb Z/9\mathbb Z$ を用いる。$H$ の1次類を表す準同型 $c$ の $c(s^2)=3$ とする。同次表示は $F(h_0,h_1)=c(h_0^{-1}h_1)$。$T=\{1,s\}$ とすれば

$$
r_T(1)=r_T(s)=1,\quad r_T(s^2)=s^2.
$$

非斉次表示へ戻した余制限 $b$ の $s$ での値は

$$
\begin{aligned}
b(s)&=(\mathcal C_TF)(1,s)\\
&=F(1,1)+F(1,s^2)=0+3=3.
\end{aligned}
$$

[余制限の余鎖写像性](#thm-gco1-transfer-map) により $b$ も1次余サイクルで、自明作用だから準同型である。$6b(s)=18=0$（法9）も確認できる。逆に $a=f(s)$ の制限は $2a$、その余制限は再び $2a$ で、[指数倍の公式](#thm-gco1-transfer-composition) と一致する。

## 8. 演習

### GCO1-A01 固定元を調べる

- Level: A

$C_2=\{1,s\}$ が $M=\mathbb Z/8\mathbb Z$ に $sm=-m$ で作用する。離散連続加群であることを確認し $H^0$ を求めよ。

<!-- solution-start -->
**詳細解答。** 符号反転は加法を保ち二度適用すると恒等となるため作用である。固定群は有限離散群の部分群なので開であり、[離散連続Galois加群の定義](#def-gco1-discrete-module) を満たす。[連続群コホモロジー](#def-gco1-cohomology) の次数0では $d^0m(s)=-m-m=-2m$。よって $2m=0$ を満たす $0,4$ が固定元である。$B^0=0$ なので $H^0=\{0,4\}\simeq\mathbb Z/2\mathbb Z$。
<!-- solution-end -->

### GCO1-A02 微分の作用項

- Level: A

A01と同じ作用で $f(1)=0,f(s)=1$ とする。$d^1f$ の全四組での値を求め、$f$ が余境界か判定せよ。

<!-- solution-start -->
**詳細解答。** [非斉次微分](#def-gco1-cochains) では $df(g,h)=gf(h)-f(gh)+f(g)$ なので、

$$
\begin{array}{c|c}
(g,h)&df(g,h)\\ \hline
(1,1)&0-0+0=0\\
(1,s)&1-1+0=0\\
(s,1)&0-1+1=0\\
(s,s)&-1-0+1=0
\end{array}
$$

全て零なので余サイクル。余境界なら $f(s)=sm-m=-2m$ だが、法8の偶数剰余類しか取らない。$1$ は奇数剰余類なので余境界ではない。
<!-- solution-end -->

### GCO1-A03 巡回群の1次類

- Level: A

$C_3=\langle u\rangle$ が $\mathbb Z/9\mathbb Z$ に自明に作用する。$H^1$ を計算し、全ての余サイクルの $1,u,u^2$ での値を示せ。

<!-- solution-start -->
**詳細解答。** [連続1次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h1) の条件は自明作用で $c(gh)=c(g)+c(h)$。$c(1)=c(1)+c(1)$ から $c(1)=0$、$c(u)=a$ と置くと

$$
c(u^2)=2a,\qquad 0=c(u^3)=3a.
$$

従って $a=0,3,6$ に限られる。逆にこれらの値なら $c(u^i)=ia$ は指数を3変えても値が変わらず、積に対する条件を満たす。値の列は

$$
(0,0,0),\quad(0,3,6),\quad(0,6,3).
$$

有限群なので連続。自明作用では $B^1=0$ だから $H^1$ は $3$ を生成元とする位数3の群である。
<!-- solution-end -->

### GCO1-A04 部分群へ制限

- Level: A

$C_6=\langle s\rangle$、$H=\langle s^2\rangle$、$M=\mathbb Z/9\mathbb Z$ を自明作用とする。$f(s)=6$ の1次類を $H$ へ制限し、制限写像が同型か判定せよ。

<!-- solution-start -->
**詳細解答。** $f(s^2)=2\cdot6=12=3$（法9）。[連続群コホモロジーの制限写像](#thm-gco1-restriction) を適用すると像は $s^2\mapsto3$ の類である。$G$ の値 $a$ の条件は $6a=0$、$H$ の値 $b$ の条件は $3b=0$ で、ともに $0,3,6$。自明作用なので両方の余境界は零。写像は $a\mapsto2a$、すなわち $0\mapsto0,3\mapsto6,6\mapsto3$ で全単射だから同型である。
<!-- solution-end -->

### GCO1-B01 2次の合成零を再計算する

- Level: B

任意の離散連続 $G$ 加群 $M$ と2次余鎖 $z$ に対し、$d^3d^2z(g,h,k,l)$ のうち先頭の作用を含む項、および $z(gh,kl)$ を含む項を取り出して相殺せよ。残りも全て相殺する理由を同次表示から説明せよ。

<!-- solution-start -->
**詳細解答。** [非斉次微分](#def-gco1-cochains) の最初の項と次の項は

$$
\begin{aligned}
g(dz)(h,k,l)&=ghz(k,l)-gz(hk,l)+gz(h,kl)-gz(h,k),\\
-(dz)(gh,k,l)&=-ghz(k,l)+z(ghk,l)-z(gh,kl)+z(gh,k).
\end{aligned}
$$

残りの外側の項のうち作用付きの項は $(dz)(g,hk,l)$ の $gz(hk,l)$、$-(dz)(g,h,kl)$ の $-gz(h,kl)$、$(dz)(g,h,k)$ の $gz(h,k)$。従って4種類の作用付きの項が全て相殺する。$z(gh,kl)$ は第2項に負、第4項の $-(dz)(g,h,kl)$ に正で現れるので相殺する。

残りについては [同次・非斉次表示の同型](#thm-gco1-homogeneous-isomorphism) で $\Phi(d^3d^2z)=\delta^2\Phi z$。[微分の二乗零の証明](#thm-gco1-square-zero) と同じく、五点の元の位置 $i<j$ を削ると、二通りの係数は $(-1)^{i+j-1}$ と $(-1)^{i+j}$ で相殺する。全ての二点の組を覆うため $\delta^2\Phi z=0$。$\Phi$ の単射性から元の微分も零である。
<!-- solution-end -->

### GCO1-B02 非自明作用の次数0の余制限

- Level: B

$G=C_2$、$H=\{1\}$、$M=\mathbb Z/8\mathbb Z$ を符号反転作用とする。$H^0$ 上で制限・余制限を両順序で計算し、指数倍公式と逆順の違いを示せ。

<!-- solution-start -->
**詳細解答。** A01 の計算から $H^0(G,M)=\{0,4\}$。$H$ は自明なので $H^0(H,M)=M$ である。制限は固定元を $M$ に含める写像である。

[余制限の余鎖写像](#def-gco1-transfer) は $T=\{1,s\}$、$r_T=1$ なので次数 0 では

$$
m\longmapsto m+sm=m-m=0
$$

となる。従って $\operatorname{cor}\operatorname{res}$ は零写像である。

$H^0(G,M)$ の元は $2m=0$ を満たすので、[指数倍の公式](#thm-gco1-transfer-composition) の右辺と一致する。

一方 $\operatorname{res}\operatorname{cor}$ も零だが、$m=1$ の指数倍は $2\ne0$。逆順には同じ公式を使えない。
<!-- solution-end -->

### GCO1-B03 代表変更による余境界

- Level: B

$G,H$ を第5節の設定とし、代表から得られる写像を $a=r_T,b=r_{T'}$ とする。1次同次余サイクル $F$ について $b^*F-a^*F=\delta P^1F$ を二点で直接確かめ、余制限の代表非依存性を示せ。

<!-- solution-start -->
**詳細解答。** [点列写像のホモトピー](#lem-gco1-prism) の次数1では $P^1F(x)=F(ax,bx)$。$(x,y)$ で

$$
(\delta P^1F)(x,y)=F(ay,by)-F(ax,bx).
$$

$\delta F=0$ を $(ax,ay,by)$ と $(ax,bx,by)$ に適用する。それぞれ

$$
F(ay,by)-F(ax,by)+F(ax,ay)=0,
$$

$$
F(bx,by)-F(ax,by)+F(ax,bx)=0.
$$

第1式から $F(ax,by)=F(ay,by)+F(ax,ay)$、第2式から $F(ax,by)=F(bx,by)+F(ax,bx)$。等置すると

$$
F(bx,by)-F(ax,ay)=F(ay,by)-F(ax,bx).
$$

これが求める等式である。$P^1F$ は $a,b$ の連続性・$H$ 同変性から連続同変である。[余制限の余鎖写像性](#thm-gco1-transfer-map) で確認した $\mathcal N$ の可換性を使うと、代表を替えた差は $\mathcal N\delta P^1F=\delta\mathcal NP^1F$ で余境界である。従って1次類は同じになる。
<!-- solution-end -->

### GCO1-B04 有限商の選択と無限指数

- Level: B

$G=\mathbb Z_p$ が $\mathbb Z/p^2\mathbb Z$ に自明に作用する。$f(x,y)=(x+y)\bmod p^2$ の因子化に使える開正規部分群を一つ求め、$p\mathbb Z_p$ では因子化しないことを示せ。また閉部分群 $\{0\}$ に余制限を無条件で定義できない理由を説明せよ。

<!-- solution-start -->
**詳細解答。** $U=p^2\mathbb Z_p$ は法 $p^2$ への自然射影の核で開正規である。$x'=x+p^2u,y'=y+p^2v$ （$u,v\in\mathbb Z_p$）とすると

$$
x'+y'-(x+y)=p^2(u+v)\equiv0\pmod{p^2}.
$$

作用は自明なので値も全て $U$ に固定される。[連続コチェインの有限商への因子化](#thm-gco1-finite-factor) の形で因子化する。

一方 $(0,0)$ と $(p,0)$ は法 $p$ では同じ組だが、値は $0$ と $p$ で法 $p^2$ で異なる。したがって $p\mathbb Z_p$ では因子化しない。

$\{0\}$ は閉だが、$\mathbb Z_p$ は無限群であるから指数は無限である。$\{0\}$ は開でない（単位元の近傍 $p^k\mathbb Z_p$ は全て零以外の元を含む）。余制限の有限和の構成には全剰余類の代表を取る必要があり、離散係数群では無限和を一般には定められない。
<!-- solution-end -->

### GCO1-C01 具体的な移送と推移性

- Level: C

$G=C_{12}=\langle s\rangle$、$H=\langle s^2\rangle$、$L=\langle s^4\rangle$ とし、$M=\mathbb Z/12\mathbb Z$ に自明に作用させる。$L$ の1次類 $c$ を $c(s^4)=4$ として定める。

1. 正しく定まることを確認せよ。
2. $L$ から $H$、次に $G$ への余制限の生成元での値を具体的に計算せよ。
3. $L$ から $G$ への直接の余制限と一致するか確認せよ。
4. $G$ 上の余サイクル $f(s)=3$ の制限と余制限の合成を計算せよ。

<!-- solution-start -->
**詳細解答。** (1) $L$ の生成元 $u=s^4$ の位数は3で、$3\cdot4=12=0$（法12）。$c(u^i)=4i$ は指数を3変えても同じ値であり、自明作用での積条件を満たす。有限群なので連続で余サイクル。余境界は零なので1次類を表す。

(2) $v=s^2$、$H=\langle v\rangle$、$u=v^2$ と置く。代表集合 $S=\{1,v\}$ で $r_S(1)=r_S(v)=1,r_S(v^2)=u$。同次表示 $F(h_0,h_1)=c(h_0^{-1}h_1)$ に対して [余制限の公式](#def-gco1-transfer) を $(1,v)$ で評価する。

$$
\begin{aligned}
c_H(v)&=F(r_S(1),r_S(v))+F(r_S(v),r_S(v^2))\\
&=F(1,1)+F(1,u)=4.
\end{aligned}
$$

$6c_H(v)=24=0$（法12）なので $H$ の準同型としても矛盾しない。次に $T=\{1,s\}$ を選ぶ。$r_T(1)=r_T(s)=1,r_T(s^2)=v$。$F_H(h_0,h_1)=c_H(h_0^{-1}h_1)$ として

$$
\begin{aligned}
c_G(s)&=F_H(r_T(1),r_T(s))+F_H(r_T(s),r_T(s^2))\\
&=F_H(1,1)+F_H(1,v)=4.
\end{aligned}
$$

余制限は [余鎖写像](#thm-gco1-transfer-map) なので余サイクルを余サイクルに移す。自明作用ゆえこの生成元値で全体が決定する。

(3) 直接の代表は $\{1,s,s^2,s^3\}$。$r(1)=r(s)=r(s^2)=r(s^3)=1$、$r(s^4)=u$ である。$(1,s)$ での和は

$$
F(1,1)+F(1,1)+F(1,1)+F(1,u)=4.
$$

二段と直接の生成元値が一致するため準同型として一致する。これは [余制限の推移性](#thm-gco1-transfer-composition) の具体例である。

(4) $12\cdot3=0$（法12）なので $f$ は正しく定まる。制限は $f(u)=f(s^4)=12=0$。よって余制限後も零である。他方指数は4なので $4f(s)=12=0$。従って $\operatorname{cor}_L^G\operatorname{res}_L^G[f]=4[f]$ であり、非零の類が制限で消えることも確認できる。
<!-- solution-end -->

### GCO1-C02 2次の非零類を検出する

- Level: C

$C_3=\langle u\rangle$ が $M=\mathbb Z/9\mathbb Z$ に自明に作用する。指数 $0\le i,j<3$ で $z(u^i,u^j)=\lfloor(i+j)/3\rfloor$ と置く。$z$ が2次余サイクルであり余境界でないことを示せ。

<!-- solution-start -->
**詳細解答。** $r(i,j)$ を $i+j$ の法3の剰余（0,1,2のいずれか）とする。整数で $i+j=3z(u^i,u^j)+r(i,j)$。三数の和を最初の二数からまとめると

$$
i+j+k=3\{z(u^i,u^j)+z(u^{r(i,j)},u^k)\}+r(r(i,j),k).
$$

後の二数からまとめても余りは同じで、整数の商の一意性により

$$
z(u^i,u^j)+z(u^{r(i,j)},u^k)
=z(u^j,u^k)+z(u^i,u^{r(j,k)}).
$$

これを移項して法9で読むと [非斉次微分](#def-gco1-cochains) の2次の条件 $dz=0$。有限群なので連続である。

仮に $z=db$ なら自明作用から

$$
z(u^i,u)=b(u)-b(u^{i+1})+b(u^i).
$$

$i=0,1,2$ について加えると、$u^3=1$ なので後二項の和は打ち消し合い、右辺は $3b(u)$。左辺は $0+0+1=1$。法9では $3b(u)$ は $0,3,6$ のいずれかであり矛盾する。従って余境界ではなく、[連続群コホモロジー](#def-gco1-cohomology) の定義から非零の2次類が得られた。
<!-- solution-end -->

## 9. まとめと次講

連続性により個々の余鎖を有限商で扱え、微分の二乗零により全次数のコホモロジーが定まった。同次表示は微分を点列の削除に変え、代表の選択をホモトピーで消す仕組みを与えた。閉部分群への制限と、有限指数の開部分群からの余制限は向きも仮定も異なる。制限してから余制限すると指数倍になるが、逆順の公式は一般には成立しない。

次講では閉正規部分群の商を用いて、制限で消える類が商から来る条件を調べる。

## 参考文献

- J. S. Milne, [Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf), Chapter II: Cohomology of Groups（群コホモロジーの標準的な構成と移送）。
- J. S. Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/adt.html), Chapter I: Galois Cohomology（算術双対性への接続）。
