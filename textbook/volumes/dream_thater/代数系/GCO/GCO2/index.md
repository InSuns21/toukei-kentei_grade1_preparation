# GCO2 inflation–restrictionとHochschild–Serre低次列

前講では、群を部分群へ制限して余サイクルの情報を調べた。制限すると零になる類は、もとの群でも零なのだろうか。例えば整数の法4から法2への商では、核を無視しても残る情報がある。今回はその情報を商群のコホモロジーとして取り出し、さらに核の余サイクルが全体へ延長できない障害を2次の類で測る。

前提は GCO1 と CATB7-05 である。群の演算は乗法、係数の演算は加法で表す。以下、コホモロジーはすべて連続コホモロジーである。

## 1. 核と商に係数を分ける

射有限群 $G$、閉正規部分群 $N$、商群 $Q=G/N$ と自然射影 $\pi:G\to Q$ を取る。係数は [離散連続群加群](../GCO1/index.md#def-gco1-discrete-module) $M$ とする。すなわち $M$ は離散可換群で、$G$ は自己同型として作用し、各係数の固定群は開である。閉部分群 $N$ も射有限群であり、作用を制限した $M$ は離散連続 $N$ 加群になる。

閉性により商は Hausdorff である。開正規部分群 $U$ の像 $UN/N$ が単位元の近傍基底をなす。実際、$N$ を含む開集合 $W$ に対して、各点の近くで $nU_n\subset W$ となる開正規部分群を選べる。コンパクト性から有限個で覆い、それらの交叉を $U$ とすれば $NU\subset W$。各商 $G/NU$ は有限で、これらの開正規部分群が商の近傍基底をなすので、商も射有限群である。

射影は開写像である。開集合 $O$ に対して

$$
\pi^{-1}\pi(O)=ON=\bigcup_{n\in N}On
$$

は開である。

商の元 $gN$ だけで係数への作用を決めたいなら、代表を $gn$ に変えても作用が変わらない係数に限る必要がある。

<a id="def-gco2-quotient-module"></a>

<!-- formal-statement-start -->
> **定義（商群上の固定係数加群）**
>
> 射有限群 $G$、閉正規部分群 $N$、離散連続 $G$ 加群 $M$ と商群 $Q=G/N$ を取る。固定元の部分群
>
$$
M^N=\{m\in M:\forall n\in N,\ nm=m\}
$$
>
> に商の作用 $(gN)m=gm$ を入れた離散 $Q$ 加群を考える。
<!-- formal-statement-end -->

固定元は加法と逆元で閉じている。$m\in M^N$、$g\in G$、$n\in N$ に対して、正規性から $g^{-1}ng\in N$ なので

$$
n(gm)=g(g^{-1}ng)m=gm.
$$

従って $gm$ は再び固定元である。また $(gn)m=g(nm)=gm$ なので代表に依存しない。作用の合成は $G$ の作用から従い、逆元の作用が逆写像になる。$G_m=\{g\in G:gm=m\}$ は開で $N$ を含むから、$Q$ での固定群 $\pi(G_m)$ も開である。[離散連続群加群の開固定群条件](../GCO1/index.md#def-gco1-discrete-module) により作用は連続である。

<!-- definition-example-start: def-gco2-quotient-module -->
**定義の確認**。 $G=C_4=\langle t\rangle$、$N=\langle t^2\rangle$、$M=\mathbb Z/5\mathbb Z$ とし $tm=-m$ とする。$t^4$ は恒等写像で各作用は加法自己同型。有限離散群なので連続である。$t^2m=m$ から $M^N=M$、$Q=C_2$ の生成元の作用は $m\mapsto-m$ となる。代表 $t^3$ でも $(-1)^3m=-m$ なので同じ作用である。
<!-- definition-example-end -->

## 2. 商から全体への写像

[非斉次連続コチェインと微分](../GCO1/index.md#def-gco1-cochains) を使う。$C^k$ は $k$ 個の群元を変数とする連続余鎖の群、$d^k$ は次数を一つ上げる微分である。ここでは次数が分かるとき $d^k$ を単に $d$ と書く。特に係数 $m$、1次余鎖 $a$、2次余鎖 $z$ について

$$
(dm)(g)=gm-m,
$$

$$
(da)(g,h)=g a(h)-a(gh)+a(g),
$$

$$
(dz)(g,h,k)=g z(h,k)-z(gh,k)+z(g,hk)-z(g,h).
$$

この微分は群元を変数とする余鎖に作用する。[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の記法で $Z^k=\ker d^k$、$B^k=\operatorname{im}d^{k-1}$（次数0では零）、$H^k=Z^k/B^k$ とし、$[f]$ は余サイクル $f$ の余境界を法とした類を表す。

商上の写像を $\pi$ で引き戻し、値を [商群上の固定係数加群](#def-gco2-quotient-module) $M^N$ から $M$ へ含めると、全体の余鎖になる。これを膨張写像（inflation）と呼ぶ。

<a id="def-gco2-inflation"></a>

<!-- formal-statement-start -->
> **定義（群コホモロジーの膨張写像）**
>
> 射有限群 $G$、閉正規部分群 $N$、離散連続 $G$ 加群 $M$ と $Q=G/N$ に対し、各整数 $k\ge 0$ で
>
$$
(\operatorname{inf}b)(g_1,\ldots,g_k)
=b(\pi g_1,\ldots,\pi g_k),
\qquad b\in C^k(Q,M^N)
$$
>
> と定める。次数0では包含写像とする。この余鎖写像が誘導する写像を $\operatorname{inf}:H^k(Q,M^N)\to H^k(G,M)$ と書く。
<!-- formal-statement-end -->

連続写像の合成だから連続である。微分の第1項では $g_1$ の $M^N$ への作用と $\pi g_1$ の作用が一致する。

中央の項では $\pi(g_i g_{i+1})=\pi(g_i)\pi(g_{i+1})$、末尾項でも引き戻しと削除が可換である。

全項の符号も変わらない。例えば次数1では

$$
\begin{aligned}
(d\operatorname{inf}b)(g,h)
&=g b(\pi h)-b(\pi(gh))+b(\pi g)\\
&=(\pi g)b(\pi h)-b((\pi g)(\pi h))+b(\pi g)\\
&=(\operatorname{inf}db)(g,h).
\end{aligned}
$$

次数0も $(d\operatorname{inf}m)(g)=gm-m=(\pi g)m-m$ で一致する。よって $d\operatorname{inf}=\operatorname{inf}d$。余鎖としての膨張は $\pi$ の全射性により単射であるが、コホモロジー上の単射性は別途確認が必要である。従って [連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) の定義から余サイクルと余境界をそれぞれ保つ。

<!-- definition-example-start: def-gco2-inflation -->
**定義の確認**。 $G=C_4,N=\langle t^2\rangle$、係数 $M=\mathbb F_2$ を自明作用とする。$Q=\langle s\rangle=C_2$ で $b(1)=0,b(s)=1$ は準同型なので1次余サイクル。

膨張した写像の $1,t,t^2,t^3$ での値は順に $0,1,0,1$。指数の偶奇は積で加わるので余サイクル条件を満たし、有限群なので連続である。自明作用では余境界は零であるから非零の1次類が得られる。
<!-- definition-example-end -->

次に核の1次類を商で動かす。1次余サイクル $f:N\to M$ の条件は

$$
f(n n')=f(n)+n f(n')
$$

であり、余境界は $f(n)=nm-m$ の形である。$n=n'=1$ から $f(1)=0$ が従う。核の元を共役で移し、その値も係数の作用で移すことで、$G$ が核の1次類をどう動かすか調べる。

<a id="def-gco2-conjugation"></a>

<!-- formal-statement-start -->
> **定義（核の1次コホモロジーへの商作用）**
>
> 射有限群 $G$、閉正規部分群 $N$、離散連続 $G$ 加群 $M$、$Q=G/N$ に対して、$g\in G$ と1次余サイクル $f\in Z^1(N,M)$ により
>
$$
(g*f)(n)=g f(g^{-1}ng)
$$
>
> と置く。$Q$ の $H^1(N,M)$ への作用を $(gN)[f]=[g*f]$ で定める。
<!-- formal-statement-end -->

正規性により共役の引数は $N$ に属し、共役と係数作用は連続である。余サイクル条件を使うと

$$
\begin{aligned}
(g*f)(nn')&=g f((g^{-1}ng)(g^{-1}n'g))\\
&=g f(g^{-1}ng)+n g f(g^{-1}n'g)\\
&=(g*f)(n)+n(g*f)(n').
\end{aligned}
$$

余境界および合成についても、任意の $n\in N$ で

$$
\begin{aligned}
(g*(dm))(n)&=g((g^{-1}ng)m-m)\\
&=n(gm)-gm=(d(gm))(n),\\
(g*(h*f))(n)&=gh f(h^{-1}g^{-1}ngh)\\
&=((gh)*f)(n).
\end{aligned}
$$

単位元の作用は恒等である。従って類の上の群作用が得られる。$a\in N$ に対しては $0=f(aa^{-1})=f(a)+a f(a^{-1})$ から $f(a^{-1})=-a^{-1}f(a)$ なので

$$
\begin{aligned}
a f(a^{-1}na)
&=-f(a)+f(n)+n f(a)\\
&=f(n)+(d f(a))(n).
\end{aligned}
$$

従って $N$ は1次類に自明に作用し、商作用が定まる。

連続性も確認しよう。$N$ はコンパクトなので $f(N)$ は有限であり、[連続コチェインの有限商への因子化](../GCO1/index.md#thm-gco1-finite-factor) により $N$ のある開正規部分群 $V$ を通して因子化する。

部分空間位相から $N\cap U\subset V$ となる $G$ の開正規部分群 $U$ が選べる。有限個の値の固定群と交叉し、$U$ が $f(N)$ を固定するようさらに小さく取る。

$u\in U$ なら $u^{-1}nu$ と $n$ は $N/(N\cap U)$ で同じ元である。よって

$$
(u*f)(n)=u f(u^{-1}nu)=u f(n)=f(n).
$$

類の $G$ での固定群は $U$ を含み、商での固定群はその開な像である。以下、$H^1(N,M)$ はこの離散連続 $Q$ 加群とし、$H^1(N,M)^Q$ は全ての $q\in Q$ が固定する類の部分群を表す。

<!-- definition-example-start: def-gco2-conjugation -->
**定義の確認**。 $G=C_2\times C_2$、$N$ を第1因子、$M=\mathbb F_2$ を自明作用とする。$N$ の生成元 $a$ に $f(a)=1$ と置くと $f(a^2)=0=1+1$、連続な準同型であり余境界でない。

$G$ は可換で係数作用も自明なので $g*f(n)=f(n)$。商の両元で作用が恒等となり、この類は商の固定元である。
<!-- definition-example-end -->

## 3. 1次の制限で消える類

制限は [連続群コホモロジーの制限写像](../GCO1/index.md#thm-gco1-restriction) を使う。全体の余サイクル $c$ について、余サイクル条件を積 $g^{-1}ng$ に二度適用し、$g c(g^{-1})=-c(g)$ を使うと

$$
\begin{aligned}
g c(g^{-1}ng)
&=g c(g^{-1})+c(ng)\\
&=-c(g)+c(n)+n c(g)\\
&=c(n)+(d^0(c(g)))(n).
\end{aligned}
$$

ここで $d^0(c(g))$ は $g$ を固定して得た係数 $c(g)\in M$ の0次微分であり、$n$ で評価する。[核の1次コホモロジーへの商作用](#def-gco2-conjugation) により、制限された類は商作用で固定される。

[完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-exact) の条件は、この可換群の列では前の写像の像と次の写像の核が各中間項で一致することである。

<a id="thm-gco2-inflation-restriction"></a>

<!-- formal-statement-start -->
> **定理（1次の inflation–restriction 完全列）**
>
> 射有限群 $G$、閉正規部分群 $N$、離散連続 $G$ 加群 $M$、$Q=G/N$ に対し、次は完全列である。
>
$$
0\longrightarrow H^1(Q,M^N)
\xrightarrow{\operatorname{inf}}H^1(G,M)
\xrightarrow{\operatorname{res}}H^1(N,M)^Q.
$$
>
> ここでは最後の群への全射性を主張しない。
<!-- formal-statement-end -->

見取り図：制限が余境界なら全体の余境界を引いて核上で零にする。そのとき余サイクルが商上に降り、値も固定係数に入る。

<!-- proof-start -->
### 証明

$\operatorname{inf}b=dm$ なら、$n\in N$ で $b(1)=0$ より $nm-m=0$。従って $m\in M^N$。射影の全射性により $b(q)=qm-m$ であるから膨張は単射である。

膨張した余サイクルは $N$ 上で零なので制限の核に入る。

逆に $c$ の制限が $dm$ なら $c'=c-dm$ と置く。$c'(n)=0$ なので

$$
c'(gn)=c'(g),\qquad c'(ng)=n c'(g).
$$

$ng=g(g^{-1}ng)$ により左辺は $c'(g)$ に等しく、$n c'(g)=c'(g)$。よって値は $M^N$ にあり、右剰余類上で一定である。$b(\pi g)=c'(g)$ と置くと、商位相の定義から $b$ は連続である。

$$
b(\pi g\,\pi h)=c'(gh)=b(\pi g)+\pi g\,b(\pi h).
$$

ゆえに $b$ は余サイクルで $\operatorname{inf}[b]=[c']=[c]$。以上で完全性が従う。
<!-- proof-end -->

## 4. 延長の障害を2次の類にする

核の固定類 $[f]$ を全体へ延長したい。[核の1次コホモロジーへの商作用](#def-gco2-conjugation) による固定性は、各 $g$ についてある $a_g\in M$ が存在して $g*f-f=da_g$ となることである。この式の引数に $gng^{-1}$ を入れると、

$$
g f(n)-f(gng^{-1})=(gng^{-1}-1)a_g
$$

となることを意味する。ここで $(h-1)m=hm-m$ と書いた。この式は、全体の余サイクルの値を $a_g$ とするなら必要な条件である。まず核上で $f$ と一致し、核の元を左右から掛けたときに余サイクルと同じ加法則を満たす連続1次余鎖を作る。この三条件を満たすものを適合余鎖と呼び、その微分が零になるか調べる。

<a id="lem-gco2-extension"></a>

<!-- formal-statement-start -->
> **補題（固定された核の1次類の適合余鎖）**
>
> 射有限群 $G$、閉正規部分群 $N$、離散連続 $G$ 加群 $M$、$Q=G/N$ とする。固定類 $[f]\in H^1(N,M)^Q$ に対し、連続余鎖 $a:G\to M$ が存在して、任意の $g\in G,n\in N$ について
>
$$
a(n)=f(n),\qquad
a(ng)=f(n)+n a(g),\qquad
a(gn)=a(g)+g f(n)
$$
>
> を満たす。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

第2節で用いた [連続コチェインの有限商への因子化](../GCO1/index.md#thm-gco1-finite-factor) と部分空間位相、有限個の係数値の開固定群を使い、開正規部分群 $U$ を、$U$ が $f(N)$ を固定し $f$ が $N/(N\cap U)$ を通して因子化するように選ぶ。特に $f(N\cap U)=0$、$f(unu^{-1})=f(n)$ である。

$NU$ は開部分群なので指数有限である。左剰余類 $g_i NU$ の代表を有限個選び、$NU$ の代表を $1$ とする。固定性によって各 $g_i$ に上の条件を満たす $a_i$ を選べる。$g_i=1$ では $a_i=0$ とする。

$$
a(g_i n u)=a_i+g_i f(n)\qquad(n\in N,\ u\in U).
$$

同じ元の別表示 $g_i n'u'$ に対し $n^{-1}n'\in N\cap U$ なので $f(n')=f(n)$。よって定義は一意。右 $U$ 剰余類で一定であるため連続である。$N$ 上では $a=f$。

$g=g_i n u$ と書き、$n'\in N$ とする。右から掛けると $gn'=g_i n(un'u^{-1})u$ なので

$$
\begin{aligned}
a(gn')&=a_i+g_i f(n)+g_i n f(un'u^{-1})\\
&=a(g)+g_i n u f(n')=a(g)+g f(n').
\end{aligned}
$$

左から $h\in N$ を掛ける場合は $h'=g_i^{-1}hg_i\in N$ として $hg=g_i h'n u$。従って

$$
\begin{aligned}
a(hg)&=a_i+g_i f(h')+h g_i f(n)\\
&=a_i+f(h)+(h-1)a_i+h g_i f(n)\\
&=f(h)+h a(g).
\end{aligned}
$$

これで三条件が成立する。
<!-- proof-end -->

<a id="thm-gco2-descent"></a>

<!-- formal-statement-start -->
> **命題（適合余鎖の微分の商への降下）**
>
> 射有限群 $G$、閉正規部分群 $N$、離散連続 $G$ 加群 $M$、$Q=G/N$ とする。[適合余鎖](#lem-gco2-extension) $a$ に対して、唯一の連続2次余サイクル $z$ が存在し、
>
$$
da=\operatorname{inf}z,\qquad z\in Z^2(Q,M^N)
$$
>
> を満たす。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$b=da$ と書くと、適合条件より $b(n,g)=b(g,n)=0$。[連続コチェイン微分の二乗零](../GCO1/index.md#thm-gco1-square-zero) から $db=0$ であり、

$$
g b(h,k)-b(gh,k)+b(g,hk)-b(g,h)=0.
$$

$(g,h,n)$ を代入すると $b(g,hn)=b(g,h)$。$(g,n,h)$ では $b(gn,h)=b(g,nh)$。$nh=h(h^{-1}nh)$ なので $b(gn,h)=b(g,h)$ となる。両変数で剰余類だけに依存する。

$(n,g,h)$ を代入すると $n b(g,h)=b(ng,h)=b(g,h)$ であり、値は $M^N$ に入る。$\pi\times\pi$ は開な全射なので降下した $z$ は連続。[膨張](#def-gco2-inflation) は余鎖の段階で単射かつ微分と可換なので、$0=db=\operatorname{inf}(dz)$ から $dz=0$。一意性も全射性から従う。
<!-- proof-end -->

[適合余鎖の構成](#lem-gco2-extension) と [適合余鎖の微分の商への降下](#thm-gco2-descent) によって、核の固定類から商の2次余サイクルを作れる。微分を降下した2次類は、延長ができるかどうかを測る。核の1次類を商の2次類へ送るこの操作を推移写像と呼ぶ。

<a id="def-gco2-transgression"></a>

<!-- formal-statement-start -->
> **定義（1次から2次への推移写像）**
>
> 射有限群 $G$、閉正規部分群 $N$、離散連続 $G$ 加群 $M$、$Q=G/N$ に対し、固定類 $[f]\in H^1(N,M)^Q$ から適合余鎖 $a$ を取り、$da=\operatorname{inf}z$ とする。推移写像（transgression）を
>
$$
\tau:H^1(N,M)^Q\to H^2(Q,M^N),\qquad
\tau[f]=[z]
$$
>
> で定める。本講では正の微分 $da$ を採用する。
<!-- formal-statement-end -->

選択に依存しないことを確認する。同じ $f$ に対する二つの適合余鎖の差を $e=a'-a$ と置くと、

$$
e(n)=0,\qquad e(gn)=e(g),\qquad e(ng)=ne(g).
$$

正規性から $ng=g(g^{-1}ng)$ であり、右不変性を使うと $ne(g)=e(ng)=e(g)$ となる。よって $v(gN)=e(g)$ は代表に依存せず、固定係数に値を取る。商位相により連続であるから $v\in C^1(Q,M^N)$ である。[膨張の余鎖写像性](#def-gco2-inflation) と余鎖上の単射性より

$$
\operatorname{inf}(z'-z)=de=\operatorname{inf}(dv),
\qquad z'-z=dv.
$$

$f$ を $f+dm$ に変えた場合は、$a+dm$ が核上で $f+dm$ と一致し、連続である。左右の適合条件は

$$
\begin{aligned}
(a+dm)(gn)
&=a(g)+gf(n)+gnm-m\\
&=(a+dm)(g)+g(f+dm)(n),\\
(a+dm)(ng)
&=f(n)+na(g)+ngm-m\\
&=(f+dm)(n)+n(a+dm)(g).
\end{aligned}
$$

従って新しい代表に対する適合余鎖になる。[微分の二乗零](../GCO1/index.md#thm-gco1-square-zero) により微分は変わらない。二つの固定類の適合余鎖の和は和の類に適合するから、$\tau$ は加法準同型である。

<!-- definition-example-start: def-gco2-transgression -->
**定義の確認**。 $G=C_4=\langle t\rangle$、$N=\langle t^2\rangle$、$Q=C_2=\langle s\rangle$、$M=\mathbb F_2$ を自明作用とする。$f(1)=0,f(t^2)=1$ は準同型で、可換群かつ自明作用なので固定類である。$a(t^i)=\lfloor i/2\rfloor$（$0\le i<4$）と取る。$t^2$ を掛けると値は法2で1増えるので左右の適合条件を満たす。有限群なので連続。

$$
z(s,s)=(da)(t,t)=0-1+0=1.
$$

単位元を含む組で $z$ は零である。これは [適合余鎖の微分の商への降下](#thm-gco2-descent) により余サイクル。もし $z=dv$ なら $(1,1)$ で $v(1)=0$、$(s,s)$ で $z(s,s)=2v(s)-v(1)=0$ となり矛盾する。したがって $\tau[f]\ne0$。
<!-- definition-example-end -->

## 5. 五項列を閉じる

1次の完全列に推移写像と2次の膨張写像をつなぐと、延長できる核の類と、商の2次類が全体で消える条件が同時に分かる。

<a id="thm-gco2-five-term"></a>

<!-- formal-statement-start -->
> **定理（Hochschild–Serre 五項完全列）**
>
> 射有限群 $G$、閉正規部分群 $N$、離散連続 $G$ 加群 $M$、$Q=G/N$ とする。次の列は完全である。
>
$$
\begin{gathered}
0\to H^1(Q,M^N)
\xrightarrow{\operatorname{inf}}H^1(G,M)
\xrightarrow{\operatorname{res}}H^1(N,M)^Q\\
\xrightarrow{\tau}H^2(Q,M^N)
\xrightarrow{\operatorname{inf}}H^2(G,M).
\end{gathered}
$$
>
> 最後の写像について全射性は主張しない。
<!-- formal-statement-end -->

見取り図：[1次の inflation–restriction 完全列](#thm-gco2-inflation-restriction) で前半を証明した。残りは、適合余鎖の微分を余境界で消せるかどうかと、全体で余境界になった商の2次余サイクルを核へ戻す操作を対応させる。

<!-- proof-start -->
### 証明

前半は [1次の inflation–restriction 完全列](#thm-gco2-inflation-restriction) による。

制限の像では [適合余鎖の三条件](#lem-gco2-extension) を全体の余サイクル $c$ 自身が満たし $dc=0$、従って $\tau[c|_N]=0$。逆に $\tau[f]=0$ なら $da=\operatorname{inf}(dv)$ となる $v:Q\to M^N$ がある。適合余鎖は $a(1)=0$ なので $da(1,1)=0$。よって $dv(1,1)=v(1)=0$。

$$
c=a-\operatorname{inf}v
$$

とすると $dc=0$ で、$c|_N=f$。従って $\ker\tau=\operatorname{im}\operatorname{res}$。

また $\operatorname{inf}\tau[f]=[da]=0$。逆に $[z]\in H^2(Q,M^N)$ の膨張が零であるとする。2次余サイクル $z$ は $z(1,q)=z(1,1)$ と $z(q,1)=qz(1,1)$ を満たす。[2次余鎖の微分](../GCO1/index.md#def-gco1-cochains) を単位元を含む三つ組で評価すると

$$
\begin{aligned}
0&=dz(1,1,q)=z(1,q)-z(1,1),\\
0&=dz(q,1,1)=qz(1,1)-z(q,1).
\end{aligned}
$$

従ってこれらの等式が成り立つ。定数1次余鎖 $v(q)=z(1,1)$ の微分を引くと、両方の単位元条件で零の代表にできる。実際 $dv(q,r)=qz(1,1)$。

この代表を再び $z$ と書き、$\operatorname{inf}z=da$ とする。$da(n,g)=da(g,n)=0$ より

$$
a(ng)=a(n)+n a(g),\qquad
a(gn)=a(g)+g a(n).
$$

$n,n'\in N$ として $da(n,n')=0$ から $f=a|_N$ は余サイクル。$gn=(gng^{-1})g$ を二つの式で評価すると

$$
g f(n)-f(gng^{-1})=(gng^{-1}-1)a(g).
$$

よって $[f]$ は商作用で固定され、$a$ は適合余鎖である。[1次から2次への推移写像](#def-gco2-transgression) の構成から $\tau[f]=[z]$。従って $\ker\operatorname{inf}=\operatorname{im}\tau$ も成立した。
<!-- proof-end -->

## 6. スペクトル系列との関係

[左右導来関手](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-derived-functor) では、左完全な操作を分解に適用して完全性の失われる量を測った。ここでは固定元を取る操作を二段に分けられる。

$$
M^G=(M^N)^Q.
$$

$G$ の固定元は $N$ にも固定され、そのうえで $Q$ に固定される。逆も定義から成立する。この二段の導来関手をまとめる一般理論が Hochschild–Serre スペクトル系列である。スペクトル系列とは、二つの非負の次数 $p,q$ を持つ群 $E_r^{p,q}$ を、ページ番号 $r$ ごとに微分の核と像で更新する計算である。第一象限とは負の添字の群を零とすることをいう。コホモロジー型では微分は全次数を一つ上げる。本講では Neukirch–Schmidt–Wingberg, *Cohomology of Number Fields*, 2nd ed., §2.4, Theorem 2.4.1 の入力を引用する：射有限群、閉正規部分群、離散連続加群に対し、第一象限のコホモロジー型スペクトル系列

$$
E_2^{p,q}=H^p(Q,H^q(N,M))
\ \Longrightarrow\ H^{p+q}(G,M)
$$

が存在する。ここで高次の $H^q(N,M)$ への作用も、各変数を共役し値に $g$ を作用させることで誘導される。$N$ の作用が類の上で自明になることを含めて引用定理の入力とする。$q=0,1$ は第1・2節の構成である。

ここで $E_2$ は第2ページ、右辺の $H^{p+q}$ は収束先の全次数の群を表す。この場合、$r\ge2$ のページの微分 $d_r^{p,q}$ は $(p,q)$ から $(p+r,q-r+1)$ へ移る。これは先の余鎖微分 $d^k$ とは別の、ページ上の微分である。更新は

$$
E_{r+1}^{p,q}=\ker d_r^{p,q}/\operatorname{im} d_r^{p-r,q+r-1}
$$

となる。第一象限では各位置に出入りできる微分が有限個なので、十分大きいページで安定する群を $E_\infty^{p,q}$ と書く。収束とは、全次数 $n=p+q$ のコホモロジーに減少フィルトレーション（入れ子になった部分群の列）があり、

$$
H^n(G,M)=F^0H^n\supseteq F^1H^n\supseteq\cdots\supseteq F^{n+1}H^n=0,
$$

$$
F^pH^n/F^{p+1}H^n\simeq E_\infty^{p,n-p}
$$

となることをいう。一般の構成そのものは引用し、低次数の結論を計算する。

全次数1の二成分は $(1,0),(0,1)$。前者には出入りする微分がない。後者から出る可能性があるのは $d_2^{0,1}:E_2^{0,1}\to E_2^{2,0}$ だけで、入る微分はない。したがって

$$
E_\infty^{1,0}=E_2^{1,0},\qquad
E_\infty^{0,1}=\ker d_2^{0,1}.
$$

全次数2の $(2,0)$ へ入る微分もこの $d_2$ だけで、出る微分はない。ゆえに

$$
E_\infty^{2,0}=E_2^{2,0}/\operatorname{im} d_2^{0,1}.
$$

全次数1では $F^2H^1=0$ なので $F^1H^1\simeq E_\infty^{1,0}$、その商 $H^1/F^1H^1\simeq E_\infty^{0,1}$ となる。全次数2では $F^3H^2=0$ なので $F^2H^2\simeq E_\infty^{2,0}$ が $H^2(G,M)$ の部分群に対応する。

引用したHochschild–Serreスペクトル系列では、低次の端の写像が [膨張](#def-gco2-inflation)・[制限](../GCO1/index.md#thm-gco1-restriction) に対応し、$d_2^{0,1}$ が符号規約を除いて [推移写像](#def-gco2-transgression) に対応する。この同定も一般理論からの入力である。本講の具体的写像は第4節で構成し、[五項列](#thm-gco2-five-term) の完全性は第5節で直接証明した。

## 7. 分裂と非分裂の比較

係数は $\mathbb F_2$、作用は自明とする。$G=C_4$、$N=C_2$、$Q=C_2$ のとき、[推移写像の定義例](#def-gco2-transgression) で $\tau$ が非零であることを確認した。全体の準同型 $c$ は $c(t^2)=2c(t)=0$ を満たすので、制限は零である。

一方 $G=C_2\times C_2$、$N$ を第1因子としたときは、射影 $G\to N$ によって任意の準同型 $f$ を全体へ延長できる。このとき推移写像は零である。

同じ核・商・係数でも、拡大の仕方により延長可能性が異なる。商射影に連続な群準同型の右逆がある拡大を分裂拡大と呼ぶ。その右逆の像を $Q$ と同一視すれば、各 $g$ は一意に $nq$ と書ける。

特に自明作用のもとでは分裂拡大 $G=N\rtimes Q$ で商作用不変の準同型 $f$ について $c(n,q)=f(n)$ と置ける。

積は $(n,q)(n',q')=(n(qn'q^{-1}),qq')$ なので

$$
c((n,q)(n',q'))=f(n)+f(qn'q^{-1})
=f(n)+f(n').
$$

よって連続な準同型となる（分裂は連続な群準同型によるものとする）。非自明係数作用の場合はこの式をそのまま使ってはならない。

## 8. 演習

### GCO2-A01 固定係数の計算

- Level: A

$G=C_4=\langle t\rangle$、$N=\langle t^2\rangle$、$M=\mathbb Z/8\mathbb Z$ に $tm=3m$ と作用させる。$M^N$ と商作用を求めよ。

<!-- solution-start -->
**詳細解答。** $3$ は法8の単元で $3^2=9\equiv1$、従って $3^4=1$ であり連続な群作用である。$t^2$ は全係数を固定するので $M^N=M$。

[商群上の固定係数加群](#def-gco2-quotient-module) により $tN$ は $m\mapsto3m$。代表 $t^3$ でも $27m=3m$（法8）。商の生成元の二乗の作用は $9m=m$ で矛盾しない。

比較として、同じ群が $\mathbb Z/5\mathbb Z$ に $tm=2m$ と作用する場合を考える。$2^4=1$ だが $t^2m=4m$。固定条件は

$$
4m=m\quad\Longleftrightarrow\quad 3m=0
$$

である。法5では3が単元なので固定係数は零群になる。全係数に商作用を入れることはできない。
<!-- solution-end -->

### GCO2-A02 膨張を計算する

- Level: A

$G=C_6=\langle t\rangle$、$N=\langle t^3\rangle$、$M=\mathbb Z/3\mathbb Z$ を自明作用とする。商の生成元 $s$ に $b(s)=2$ と置く。膨張を求めよ。

<!-- solution-start -->
**詳細解答。** $3\cdot2=0$（法3）なので $b(s^i)=2i$ は準同型。有限群上で連続、余境界は自明作用により零。

[群コホモロジーの膨張写像](#def-gco2-inflation) により $c(t^i)=2i\bmod3$、値は $0,2,1,0,2,1$。特に $c(t^3)=0$、$c(t)=2$ なので核上で消える非零類である。
<!-- solution-end -->

### GCO2-A03 核の類への作用

- Level: A

$G=C_3\rtimes C_2$ で生成元 $u,v$ が $vuv^{-1}=u^{-1}$ を満たし、$N=\langle u\rangle$、$M=\mathbb F_3$ を自明作用とする。$f(u)=1$ の類が商の固定元か判定せよ。

<!-- solution-start -->
**詳細解答。** $3f(u)=0$ なので $f(u^i)=i$ は連続準同型。自明作用で余境界は零。

[核の1次コホモロジーへの商作用](#def-gco2-conjugation) から $(v*f)(u)=f(u^{-1})=2$。元の値1と異なり余境界による差もないため固定されない。

固定される準同型は生成元値 $x$ が $x=-x$、すなわち $2x=0$ を満たすものだけなので零類のみである。
<!-- solution-end -->

### GCO2-A04 核と像

- Level: A

$G=C_4=\langle t\rangle$、$N=\langle t^2\rangle$、自明係数 $M=\mathbb Z/4\mathbb Z$ で1次の膨張と制限の核・像を求めよ。

<!-- solution-start -->
**詳細解答。** 全体の準同型の生成元値 $x$ は $4x=0$ により任意、核および商の準同型の生成元値 $y$ は $2y=0$ により $0,2$。余境界は零。

膨張は $y\mapsto y$、制限は $x\mapsto 2x$ なので、

$$
\begin{aligned}
\ker\operatorname{inf}&=0,&\operatorname{im}\operatorname{inf}&=\{0,2\},\\
\ker\operatorname{res}&=\{0,2\},&\operatorname{im}\operatorname{res}&=\{0,2\}.
\end{aligned}
$$

これは [1次の inflation–restriction 完全列](#thm-gco2-inflation-restriction) の完全性を具体的に確認している。この例では制限は全射である。
<!-- solution-end -->

### GCO2-B01 降下に固定係数が必要な理由

- Level: B

余サイクル $c:G\to M$ が $N$ 上で零とする。$c(gn)=c(g)$ と $nc(g)=c(g)$ を導き、商上の余サイクルを構成せよ。

<!-- solution-start -->
**詳細解答。** [非斉次連続コチェインと微分](../GCO1/index.md#def-gco1-cochains) の次数1で $dc=0$ から

$$
\begin{aligned}
c(gn)&=c(g)+gc(n)=c(g),\\
c(ng)&=c(n)+nc(g)=nc(g).
\end{aligned}
$$

正規性から $ng=g(g^{-1}ng)$、括弧内は $N$ の元だから $c(ng)=c(g)$。二式を比較して固定性を得る。

$b(gN)=c(g)$ と置くと代表非依存、値は [固定係数加群](#def-gco2-quotient-module) $M^N$ に属し、商位相により連続である。

$$
b(gNhN)=c(gh)=c(g)+gc(h)=b(gN)+(gN)b(hN).
$$

よって余サイクルであり、$c=\operatorname{inf}b$。
<!-- solution-end -->

### GCO2-B02 適合余鎖の変更

- Level: B

同じ固定類の代表 $f$ に対する適合余鎖 $a,a'$ について、微分を降下して得る2次類が一致することを示せ。

<!-- solution-start -->
**詳細解答。** $e=a'-a$ と置く。[適合余鎖の三条件](#lem-gco2-extension) の左右の等式を引き算すると

$$
e(gn)=e(g),\qquad e(ng)=ne(g).
$$

$ng=g(g^{-1}ng)$ により $ne(g)=e(g)$。したがって $v(gN)=e(g)$ は $M^N$ 値で連続であり、$e=\operatorname{inf}v$。

微分は [群コホモロジーの膨張写像](#def-gco2-inflation) と可換なので、

$$
da'-da=\operatorname{inf}(dv).
$$

両微分を降下した $z',z$ について、余鎖の膨張の単射性から $z'-z=dv$。従って両類は一致する。
<!-- solution-end -->

### GCO2-B03 分裂した拡大

- Level: B

$G=C_2\times C_2=\langle a,b\rangle$、$N=\langle a\rangle$、自明係数 $\mathbb F_2$ とする。制限と推移写像を求め、商の2次コホモロジーの膨張が単射であることを証明せよ。

<!-- solution-start -->
**詳細解答。** 全体の準同型は $(x,y)=(c(a),c(b))\in\mathbb F_2^2$ で一意に定まり、余境界は零。核の準同型は $f(a)\in\mathbb F_2$ で一意、商作用は自明。制限は $(x,y)\mapsto x$ なので全射である。

[Hochschild–Serre 五項完全列](#thm-gco2-five-term) から $\ker\tau$ は全群、従って $\tau=0$。さらに $\ker\operatorname{inf}=\operatorname{im}\tau=0$ なので2次膨張は単射である。

直接にも、商 $Q=G/N$ の生成元を $s=bN$ とすると、$j(s)=b$、$j(1)=1$ は商射影の右逆となる連続な群準同型である。自明係数なので作用は一致し、引き戻しは [余鎖微分の公式](../GCO1/index.md#def-gco1-cochains) の積と作用を保つ。任意の商上の2次余鎖 $z$ について

$$
(j^*\operatorname{inf}z)(q_1,q_2)=z(\pi j(q_1),\pi j(q_2))=z(q_1,q_2)
$$

となるから、2次類上でも左逆が得られる。
<!-- solution-end -->

### GCO2-B04 スペクトル系列の低次

- Level: B

第一象限で $d_r$ の次数が $(r,1-r)$ のとき、$(2,0)$ に出入りできる $r\ge2$ の微分を全て求めよ。

<!-- solution-start -->
**詳細解答。** 出る微分の行き先は $(2+r,1-r)$ で、第2添字が負だから零。入る微分の出発点は $(2-r,r-1)$。$r=2$ なら $(0,1)$ で許され、$r\ge3$ では第1添字が負だから零。

したがって $E_3^{2,0}=E_2^{2,0}/\operatorname{im}d_2^{0,1}$、以後のページでは変化しない。第6節のフィルトレーションで $F^3H^2=0$ だから、この商は $F^2H^2$ に同型であり、全次数2のコホモロジーの部分群に対応する。
<!-- solution-end -->

### GCO2-C01 非分裂拡大の障害の再構成

- Level: C

$G=C_4=\langle t\rangle$、$N=\langle t^2\rangle$、$Q=C_2=\langle s\rangle$、$M=\mathbb F_2$ を自明作用とする。

1. 核の非零1次類を求め、全体へ延長できないことを示せ。
2. 適合余鎖を構成し、その微分の商上の全ての値を求めよ。
3. 得た2次余サイクルが非零類であることを示せ。
4. その膨張が余境界であることを示し、五項列の完全性との対応を説明せよ。

<!-- solution-start -->
**詳細解答。** (1) $f(t^2)=1$ と置けば $f((t^2)^2)=2=0$ なので準同型。自明作用だから余境界は零。可換群なので固定類である。全体の準同型 $c$ なら $c(t^2)=2c(t)=0$ となるから延長できない。

(2) $a(1)=a(t)=0,a(t^2)=a(t^3)=1$ と取る。有限群なので連続。$t^2$ を掛ける操作は値を法2で1だけ変えるため、左右の適合条件 $a(t^2g)=a(gt^2)=1+a(g)$ を満たす。

したがって [適合余鎖の微分の商への降下](#thm-gco2-descent) によって $da=\operatorname{inf}z$。代表 $1,t$ を選び、

$$
\begin{array}{c|cc}
z & 1 & s\\ \hline
1 &0&0\\
s &0&1
\end{array}
$$

を得る。例えば $(s,s)$ では $da(t,t)=a(t)-a(t^2)+a(t)=-1=1$、他は $a(1)=0$ によって零。

(3) $z=dv$ と仮定する。$(1,1)$ から $v(1)=0$。$(s,s)$ では $dv(s,s)=v(s)-v(1)+v(s)=2v(s)=0$、ところが $z(s,s)=1$。矛盾するので $[z]\ne0$。

(4) $i=2k+r,j=2l+w$（$r,w\in\{0,1\}$）とすると $a(t^i)=k,a(t^j)=l$。指数を法4で読んだ積の値は $a(t^{i+j})=k+l+\lfloor(r+w)/2\rfloor$（法2）である。従って

$$
da(t^i,t^j)=-\lfloor(r+w)/2\rfloor
=z(s^r,s^w).
$$

全16組で膨張は余境界になる。[1次から2次への推移写像](#def-gco2-transgression) で $\tau[f]=[z]\ne0$、制限の像は零であるから $\ker\tau=0$。[Hochschild–Serre 五項完全列](#thm-gco2-five-term) によって $\operatorname{im}\tau=\ker\operatorname{inf}$ となり、非零の2次類が全体へ膨張すると消える機構を具体的に確認できた。
<!-- solution-end -->

## 9. まとめ

核への制限で消える1次類は固定係数を持つ商上の類から一意に来る。核の商不変な類を延長する障害は、適合余鎖の微分から得る商上の2次類である。五項列ではこの障害の消滅と延長可能性が一致する。次講は有限群の正・負次数をつなぐTateコホモロジーへ進む。

## 参考文献

- J. Neukirch, A. Schmidt, K. Wingberg, [*Cohomology of Number Fields*](https://www.mathi.uni-heidelberg.de/~schmidt/NSW2e/), 2nd ed., §2.4, Theorem 2.4.1（連続群コホモロジーのHochschild–Serreスペクトル系列）。
- J. S. Milne, [Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf), Chapter II（群コホモロジーと低次完全列）。
