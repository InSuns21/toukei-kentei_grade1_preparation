# BSD19 解析的階数0／1の定理：補助二次捻りの非消滅を明示し階数とSha有限性を導出

## 1. 有理数体上の問題を虚二次体に移す

[BSD18のKolyvaginの階数一・有限性定理](../BSD18/index.md#thm-bsd18-kolyvagin) は、虚二次体上のHeegner点が無限位数なら、その体上の階数が1でありTate–Shafarevich群が有限であることを保証します。しかし元の問題は有理数体上の階数が0の場合も含みます。虚二次体をうまく選び、階数1のうちどちらの符号の点が自由部分を占めるか調べれば、この差を埋められます。

$E/\mathbb Q$ を導手 $N$ の楕円曲線、$L(E,s)$ を算術的中心 $s=1$ のL関数、$w_E$ を関数等式の符号とします。[解析的階数](../../EC/EC10/index.md#def-ec10-analytic-rank) $r_{\rm an}=\operatorname{ord}_{s=1}L(E,s)$ は中心での零点の位数（中心値が非零なら0）です。以下、曲線と基礎体を固定し、プライムは複素変数 $s$ に関する微分を表します。例えば

$$
L'(E,1)=\left.\frac{d}{ds}L(E,s)\right|_{s=1}.
$$

中心を $t=s-1$ と移しても $dt/ds=1$ なので、連鎖律により $s$ 微分と $t$ 微分は一致します。[中心の次数・符号・先頭係数](../BSD11/index.md#thm-bsd11-order-leading) より

$$
w_E=(-1)^{r_{\rm an}}.
$$

一方、点群の階数 $r_{\rm alg}$ はMordell–Weil群の自由部分の階数です。数体上の点群はMordell–Weil定理により有限生成です（Silverman, The Arithmetic of Elliptic Curves, VIII.6.7；有理数体の場合は [Mordell–Weil定理](../../EC/EC6/index.md#thm-ec6-general-mw)）。この二つの整数は定義上は別のものです。

## 2. 必要な二次捻りを選ぶ

奇負基本判別式 $D<-4$ を取り、$K=\mathbb Q(\sqrt D)$ とします。基本判別式とは二次体の体判別式です。[二次体の判別式公式](../../ANF/ANF2/index.md#thm-anf2-quadratic-discriminant) により、奇数の場合は $D$ 自身が平方因子を持たず、$D\equiv1\pmod4$ です。一般の二次体では平方因子を持たない整数と体判別式が一致するとは限りません。

[二次捻り](../BSD15/index.md#def-bsd15-quadratic-twist) を $E^{(D)}$、[二次体の分解文字](../BSD15/index.md#def-bsd15-splitting-character) を $\chi_D$ と書きます。

$N$ の全素因数が $K$ で分裂する [Heegner仮定](../BSD13/index.md#def-bsd13-heegner) を課します。[二次体での分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) では $p\mid D$ なら分岐するため、分裂する各 $p\mid N$ は $D$ を割りません。従って $\gcd(N,|D|)=1$ です。

[互いに素な二次捻りの導手と符号](../BSD15/index.md#thm-bsd15-twist-sign) から、捻りの符号は

$$
w_D=\chi_D(-N)w_E=-w_E
$$

です。実際 $\chi_D(-1)=-1$ かつ各 $p\mid N$ で $\chi_D(p)=1$ ですから $\chi_D(N)=1$ となります。したがって一方の符号は正、もう一方は負です。しかし正の符号で中心値が非零とは限らず、負の符号で一次微分が非零とも限りません。そこで符号が許す最小の零点の位数を実現する捻りの存在を、解析的な入力として使います。有理数体上の楕円曲線はモジュラー性により対応する重さ2の正規化newformを持ちます（[解析接続と関数等式](../../EC/EC10/index.md#thm-ec10-modularity-consequences)）。次の引用定理はこのモジュラー性を仮定しています。

<a id="thm-bsd19-twist-nonvanishing"></a>

<!-- formal-statement-start -->
> **定理（局所条件付き二次捻りの非消滅：引用）**
>
> 有理数体上のモジュラー楕円曲線 $E$ の導手を $N$、関数等式の符号を $w_E$ とする。奇負基本判別式 $D<-4$ で $2N$ の全素因数が $\mathbb Q(\sqrt D)$ で分裂し、次を満たすものが存在する。
>
> - $w_E=1$ の場合：$L'(E^{(D)},1)\ne0$。
> - $w_E=-1$ の場合：$L(E^{(D)},1)\ne0$。
<!-- formal-statement-end -->

Bump–Friedberg–Hoffstein [1] および Friedberg–Hoffstein [2, Theorem B] の局所条件付き非消滅定理の、楕円曲線に必要な場合です。正符号の捻りでは中心値、負符号の捻りでは一次微分に対する非消滅を使います。ここではその解析的証明を引用します。局所指定とは有限個の素点で二次文字の局所成分を固定することです。実素点では符号文字（負の実数で $-1$）、有限素点 $p\mid 2N$ では恒等的に $1$ の文字を指定します。

これは実素点で複素化し、指定された有限素点で二次体が分裂することに対応します。従って

$$
\chi_D(-N)=-1,\qquad w_D=-w_E.
$$

非消滅定理を適用する捻りの符号が確定しました。2で分裂するため基本判別式は奇数（$D\equiv1\pmod8$）であり、無限個の捻りが得られる非消滅定理から $D=-3,-4$ を除外できます。

中心が $1/2$ のユニタリ規格化を使う原典では変数を $s-1/2$ と移せば、本講の中心1での値または一次微分の非零条件になります。

この定理は単に分裂する体を選ぶ操作とは異なります。例えば $N=11,D=-7$ は平方因子を持たず $D\equiv1\pmod4$ なので体判別式です。[二次体での分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) の2の場合に $D\equiv1\pmod8$、奇素数の場合に $D\equiv2^2\not\equiv0\pmod{11}$ を代入すれば、2と11は分裂します。しかしこの合同計算だけから、特定の捻りの中心値や微分が非零とは結論できません。

## 3. 基礎体拡大の中心導関数

<a id="prop-bsd19-complementary-twist"></a>

<!-- formal-statement-start -->
> **命題（補助二次捻りによる単純零点）**
>
> 有理数体上の楕円曲線 $E$ の解析的階数が0または1とする。[局所条件付き二次捻りの非消滅](#thm-bsd19-twist-nonvanishing) で選んだ虚二次体 $K=\mathbb Q(\sqrt D)$ に対して、$L(E/K,s)$ は $s=1$ で単純零点を持つ。
<!-- formal-statement-end -->

### 証明の見取り図

元の曲線と捻りの符号は反対です。各因子の中心での値と一次微分を区別し、積の微分のうち残る項を確かめます。

<!-- proof-start -->
### 証明

[二次体への基礎体拡大とL関数の因子分解](../BSD15/index.md#thm-bsd15-base-factorization) により

$$
L(E/K,s)=L(E,s)L(E^{(D)},s).
$$

両因子は整関数なので積の微分法を適用できます。

$$
\begin{aligned}
L'(E/K,1)
&=L'(E,1)L(E^{(D)},1)\\
&\quad+L(E,1)L'(E^{(D)},1).
\end{aligned}
$$

これは [二次体上の中心導関数と零点の位数](../BSD15/index.md#thm-bsd15-central-derivative) の場合分けの出発式です。

$r_{\rm an}=0$ のとき、$L(E,1)\ne0$ かつ $w_E=1$ です。[局所条件付き二次捻りの非消滅](#thm-bsd19-twist-nonvanishing) により $L'(E^{(D)},1)\ne0$ となる体を選べます。捻りの符号が負なので [中心の次数・符号・先頭係数](../BSD11/index.md#thm-bsd11-order-leading) より $L(E^{(D)},1)=0$ です。従って積の微分の第一項が消えます。積の中心値は0で、積の微分は

$$
L'(E/K,1)=L(E,1)L'(E^{(D)},1)\ne0.
$$

$r_{\rm an}=1$ のとき、$L(E,1)=0$、$L'(E,1)\ne0$、$w_E=-1$ です。今回は [非消滅定理](#thm-bsd19-twist-nonvanishing) により $L(E^{(D)},1)\ne0$ となる体を選びます。積の中心値は0で、積の微分の第二項が消えるので

$$
L'(E/K,1)=L'(E,1)L(E^{(D)},1)\ne0.
$$

いずれも中心値が零で一次微分が非零なので、零点の位数はちょうど1です。
<!-- proof-end -->

例えば計算模型で元の中心値が3、捻りの一次微分が2なら積の一次微分は6です。中心で二つの因子がともに零なら積の微分は零になるため、元の階数が0または1であることだけでなく捻りの選択が必要です。

## 4. 二次体上の階数を二つの符号に分ける

$\iota$ を $K/\mathbb Q$ の非自明な自己同型とします。$E(K)$ の有限位数部分は $\iota$ で保存されるため、有理係数化 $V=E(K)\otimes_{\mathbb Z}\mathbb Q$ にも $\iota$ が作用します。これは自由部分に有理数係数を許したベクトル空間で、有限位数点の像は零です。

$\iota^2=1$ は共役を2回作用させると恒等写像に戻ることを表します。$V^+$ を $\iota v=v$、$V^-$ を $\iota v=-v$ を満たす部分空間とします。これらの次元を有理数体上の曲線と捻りの階数に対応させます。

<a id="thm-bsd19-rank-splitting"></a>

<!-- formal-statement-start -->
> **定理（二次体上の階数の符号分解）**
>
> $E/\mathbb Q$ を楕円曲線、$K=\mathbb Q(\sqrt D)$ を二次体、$E^{(D)}$ を二次捻りとする（$D$ は平方因子を持たない整数で $D\ne0,1$）。$V=E(K)\otimes_{\mathbb Z}\mathbb Q$ とし、非自明な共役 $\iota$ の固有空間を $V^\pm$ とする。このとき
>
> 自然な包含によって $V^+=E(\mathbb Q)\otimes_{\mathbb Z}\mathbb Q$ と同一視でき、$V^-\simeq E^{(D)}(\mathbb Q)\otimes_{\mathbb Z}\mathbb Q$ であり、
>
$$
\operatorname{rank}E(K)=\operatorname{rank}E(\mathbb Q)+
\operatorname{rank}E^{(D)}(\mathbb Q).
$$
<!-- formal-statement-end -->

### 証明の見取り図

有理係数化した後で半分の和と半分の差を取ります。次に実際の点の和差を使って、固定・反固定部分空間がどの点から来るか確かめます。

<!-- proof-start -->
### 証明

任意の $v\in V$ に対し

$$
v_+=\frac{v+\iota v}{2},\qquad
v_-=\frac{v-\iota v}{2}
$$

と置きます。有理係数なので2で割れ、$\iota$ の線形性と $\iota^2v=v$ から

$$
\begin{aligned}
\iota v_+&=(\iota v+v)/2=v_+,\\
\iota v_-&=(\iota v-v)/2=-v_-,\\
v_++v_-&=(2v)/2=v.
\end{aligned}
$$

従って各成分は定義どおりの固有空間に属します。両方に属する元は $v=-v$、すなわち $2v=0$ を満たします。有理ベクトル空間では $v=0$ となるので $V=V^+\oplus V^-$ です。

点 $P\in E(K)$ について $P+\iota P$ は固定され、座標が $\mathbb Q$ に属する（原点も含む）ので $E(\mathbb Q)$ の点です。$P-\iota P$ は反固定です。任意の $v\in V$ は点の像の有限有理線形結合なので、$v_+$ は固定点の像の有理線形結合、$v_-$ は反固定点の像の有理線形結合です。逆に固定点、反固定点の像はそれぞれ対応する固有空間に属します。

ここでは一般の二次体も扱うため、定理中の $D$ は平方因子を持たない整数であり、体判別式とは限りません。[短いWeierstrass形への変換](../../EC/EC1/index.md#thm-ec1-short-form) により $E:y^2=x^3+Ax+B$ と書けます。[二次捻りのGalois作用](../BSD15/index.md#thm-bsd15-twist-galois) の同型を $\psi_D:E^{(D)}_K\to E_K$ と書くと

$$
\psi_D(X,Y)=(X/D,Y/(D\sqrt D)).
$$

これは座標を変換して元の曲線に戻す写像です。実際、捻りの式 $Y^2=X^3+D^2AX+D^3B$ を $D^3$ で割ると

$$
\left(\frac{Y}{D\sqrt D}\right)^2
=\left(\frac XD\right)^3+A\frac XD+B.
$$

$D\ne0$ なので逆変換は

$$
(x,y)\longmapsto(Dx,D\sqrt D\,y)
$$

です。座標が有理数のとき、共役は座標を固定し、$\sqrt D$ の符号を反転させます。一般の $K$ 座標に対しては座標にも共役を作用させます。

短いWeierstrass形で [点の逆元](../../EC/EC2/index.md#def-ec2-inverse) は $(x,-y)$ なので、共役と写像のずれが群での反転に対応します。$R\in E^{(D)}(\mathbb Q)$ なら

$$
\iota\psi_D(R)=-\psi_D(R).
$$

逆に反固定点 $P$ に対し $R=\psi_D^{-1}(P)$ と置けば

$$
\psi_D(\iota R)=-\iota\psi_D(R)=-\iota P=P=\psi_D(R).
$$

同型の単射性から $\iota R=R$、従って $R$ は有理点です。原点も対応するので、反固定点群と捻りの有理点群は同型です。有理係数化した包含は単射です。実際、部分群の無限位数元が元の点群で有限位数になることはなく、分母を払った線形関係も元の群における有限位数の関係と一致します。従って固定部分と反固定部分の次元はそれぞれの階数です。直和の次元を加えて主張を得ます。
<!-- proof-end -->

注意すべきことは、点群そのものでは和差を2で割れない場合があることです。例えば $M=\mathbb Z^2$ 上で $\iota(x,y)=(y,x)$ とすると、固定群は $\mathbb Z(1,1)$、反固定群は $\mathbb Z(1,-1)$ です。和は $(a+b,a-b)$ という形で、二座標の偶奇が一致する元に限られます。$(1,0)$ はその和に属しませんが、有理係数なら $(1,0)=((1,1)+(1,-1))/2$ です。

## 5. Tate–Shafarevich群の有限性を降下させる

[楕円曲線の有限係数Selmer群とTate–Shafarevich群](../../IWA/IWA18/index.md#def-iwa18-elliptic-selmer) に従い、数体 $F$ のすべての素点 $v$ における完備化を $F_v$ として

$$
X_F=\operatorname{Sha}(E/F)
=\ker\left(H^1(F,E)\longrightarrow\prod_v H^1(F_v,E)\right)
$$

と書きます。ここで $\overline F$ は $F$ の代数閉包、$G_F=\operatorname{Gal}(\overline F/F)$ は絶対Galois群です。[連続群コホモロジー](../../GCO/GCO1/index.md#def-gco1-cohomology) の記法で $H^1(F,E)=H^1(G_F,E(\overline F))$ と略し、係数の点群には離散位相を入れます。局所でも同様に略記します。$X_F[n]=\{a\in X_F:na=0\}$ とし、[Shaの素数成分](../BSD10/index.md#def-bsd10-primary) に従い $X_F[p^\infty]=\bigcup_{m\ge1}X_F[p^m]$ と書きます。$\#X_F$ は群の元の個数です。

拡大 $K/F$ で大域類を制限すると、$F$ の素点 $v$ の上にある $K$ の各素点 $w$ に対し、$K_w/F_v$ への局所制限も対応します。制限の合成は推移的なので、$K_w$ での像は $F_v$ での像をさらに制限したものです。従って全局所で零だった類は $K$ でも全局所で零です。逆向きには大域コホモロジー上の余制限を用います。本証明では余制限が局所条件を保つことまでは必要なく、大域類に対する合成公式だけを使います。

<a id="thm-bsd19-sha-descent"></a>

<!-- formal-statement-start -->
> **定理（二次拡大からのSha有限性の降下）**
>
> 数体 $F$ 上の楕円曲線 $E$ と二次拡大 $K/F$ を取る。
> Tate–Shafarevich群を $X_F=\operatorname{Sha}(E/F)$、$X_K=\operatorname{Sha}(E/K)$ と書く。
> $X_K$ が有限なら $X_F$ も有限であり、制限写像の核について
>
$$
\ker(\operatorname{res}_{K/F}:X_F\to X_K)\subset X_F[2]
$$
>
> が成り立つ。特に奇素数 $p$ に対し、制限は $X_F[p^\infty]$ 上で単射である。
<!-- formal-statement-end -->

### 証明の見取り図

制限と余制限の合成は2倍なので、制限の核は2で消えます。しかし2で消えるというだけでは有限とは言えません。有限係数Selmer群から得られる $X_F[2]$ の有限性を別に使います。

<!-- proof-start -->
### 証明

$G=G_F$、$H=G_K$、$M=E(\overline F)$、次数1を [制限と余制限の合成および推移性](../../GCO/GCO1/index.md#thm-gco1-transfer-composition) に代入すると

$$
\operatorname{cor}_{K/F}\circ\operatorname{res}_{K/F}
=[K:F]\operatorname{id}_{H^1(F,E)}
=2\operatorname{id}_{H^1(F,E)}=[2]
$$

が $H^1(F,E)$ 上で成立します。右辺は加法群の2倍写像です。従って $a\in X_F$ で $\operatorname{res}(a)=0$ なら $2a=0$、すなわち $a\in X_F[2]$ です。

[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) を係数2で用いると

$$
0\to E(F)/2E(F)\to\operatorname{Sel}_2(E/F)
\to X_F[2]\to0.
$$

有限係数Selmer群は数体上で有限です（[IWA18第6節の証明後の説明](../../IWA/IWA18/index.md#thm-iwa18-finite-generation) に記載された有限係数Selmer群の有限性の引用、および [BSD10第1節](../BSD10/index.md) の有限段の議論）。従ってその商 $X_F[2]$ は有限です。制限の像は $X_K$ の部分群であり、仮定より有限です。制限の各空でないファイバーは核の剰余類であるため

$$
\# X_F=\#\ker(\operatorname{res})\,\#\operatorname{im}(\operatorname{res})
\le \# X_F[2]\,\# X_K<\infty.
$$

最後に奇素数 $p$ に対し、核に属する $a\in X_F[p^\infty]$ は $2a=0$ かつある $m\ge1$ について $p^ma=0$ です。$\gcd(2,p^m)=1$ なので整数 $u,v$ が存在し $2u+p^mv=1$。従って $a=u(2a)+v(p^ma)=0$ です。これで奇素数成分の単射性も従います。
<!-- proof-end -->

2素数成分でも有限性は得られますが、単射とは限りません。有限群の模型として $\mathbb Z/8\mathbb Z\to\mathbb Z/4\mathbb Z$ の剰余写像を制限、$b\mapsto2b\bmod8$ を余制限とすると合成は2倍です。核は $\{0,4\}$ で非自明ですが有限です。

## 6. 解析的階数0・1のGross–Zagier–Kolyvagin定理

ここまでの道具をまとめます。元の曲線の符号が正ならHeegner点の自由部分は反固定側に入り、負なら固定側に入ります。無限位数の点が入った側が、全階数1を使い切ります。

<a id="thm-bsd19-analytic-rank"></a>

<!-- formal-statement-start -->
> **定理（解析的階数0・1のGross–Zagier–Kolyvagin定理）**
>
> 有理数体上の楕円曲線 $E$ について $r_{\rm an}=\operatorname{ord}_{s=1}L(E,s)\in\{0,1\}$ とする。このとき
>
$$
\operatorname{rank}E(\mathbb Q)=r_{\rm an},\qquad
\#\operatorname{Sha}(E/\mathbb Q)<\infty.
$$
<!-- formal-statement-end -->

### 証明の見取り図

補助二次体を選び、中心導関数の非零からHeegner点の無限位数を得ます。Kolyvaginの定理で全階数1とSha有限性を得た後、共役符号と制限・余制限で有理数体へ戻ります。

<!-- proof-start -->
### 証明

モジュラー性により $E$ は重さ2の正規化newformに対応します（[解析接続と関数等式](../../EC/EC10/index.md#thm-ec10-modularity-consequences)）。[newformに対応する最適商](../BSD12/index.md#thm-bsd12-optimal-quotient) により最適曲線 $E_0$ と有理数体上の同種写像 $u:E_0\to E$ を取れます。同種写像は有限核を持つ全射群準同型です。

$m=\deg u$ とすると [双対同種写像の合成と次数](../../EC/EC4/index.md#thm-ec4-dual-degree) により、双対同種写像 $\widehat u$ との合成は

$$
\widehat u\circ u=[m],\qquad u\circ\widehat u=[m].
$$

[Tate加群](../BSD8/index.md#def-bsd8-tate-module) を $\mathbb Q_\ell$（$\ell$ は各局所Euler因子の剰余標数と異なる素数）で有理係数化すると $m$ は可逆なので、$u$ の逆は $\widehat u/m$ になります。

両写像はGalois作用と可換ですから、双対表現の惰性不変部分とそのFrobenius作用も同型になり、[二次体上のHasse–Weil L関数](../BSD15/index.md#def-bsd15-base-l) の局所多項式が一致します。従ってEuler積とその解析接続でL関数が一致します。同じnewformに対応するので導手、解析的階数、関数等式の符号は共通です。

[補助二次捻りによる単純零点](#prop-bsd19-complementary-twist) を $E_0$ に適用し、奇負基本判別式 $D<-4$ の $K$ を得ます。$L'(E_0/K,1)\ne0$ です。

$E_0$ は最適曲線、$K$ は奇負基本判別式とHeegner仮定を満たします。最大整環（環類の導手1）に対応するCM点 $x_1$ と、無限遠カスプを原点へ送る最適写像 $\phi_0$ を使います。[Heegner点とそのトレース](../BSD14/index.md#def-bsd14-heegner-trace) により $H_1$ を環類体として

$$
P_0=\sum_{\sigma\in\operatorname{Gal}(H_1/K)}
\sigma\phi_0(x_1)\in E_0(K).
$$

これは [Gross–Zagier公式の仮定](../BSD16/index.md#thm-bsd16-gross-zagier) を満たすので、[中心導関数によるHeegner点の無限位数判定](../BSD16/index.md#thm-bsd16-nontorsion) により $P_0$ は無限位数です。

$E$ への基点付きモジュラー写像を $\phi_E=u\circ\phi_0$ とします。$u$ は有理数体上の非定数射で原点を保つため、$\phi_E$ は無限遠カスプを原点に送る有理数体上の非定数射です。そのHeegnerトレースは

$$
P_K=\sum_{\sigma}\sigma u(\phi_0(x_1))
=u\left(\sum_{\sigma}\sigma\phi_0(x_1)\right)=u(P_0)
$$

です（和は上と同じGalois群上）。実際 $u$ は群準同型で有理数体上定義されているため、各共役との交換と和の保存が成立します。もし正整数 $n$ で $nP_K=O$ なら $nP_0\in\ker u$ です。核の位数を $k$ とすれば $knP_0=O$ となり、$kn>0$ なので無限位数性に矛盾します。従って $P_K$ も無限位数です。

ここで [Kolyvaginの階数一・有限性定理](../BSD18/index.md#thm-bsd18-kolyvagin) を $E,K,P_K$ に適用すると

$$
\operatorname{rank}E(K)=1,\qquad \# X_K<\infty.
$$

さらに [Heegnerトレースの複素共役公式](../BSD14/index.md#thm-bsd14-trace-sign) から

$$
\iota P_K=-w_EP_K+h_1T,
$$

ただし $h_1=[H_1:K]$、$T=\phi_E(0)$ は有限位数点で、ここでの $0$ はモジュラー曲線のカスプです。有理係数化すれば $h_1T$ の像は零です。$v=P_K\otimes1$ は無限位数性により非零であり $\iota v=-w_Ev$ です。

$r_{\rm an}=0$ の場合は $w_E=1$ なので $v\in V^-$ です。全次元が1であるため $\dim V^-=1$、$\dim V^+=0$ となります。[二次体上の階数の符号分解](#thm-bsd19-rank-splitting) から $\operatorname{rank}E(\mathbb Q)=0$ です。

$r_{\rm an}=1$ の場合は $w_E=-1$ なので $v\in V^+$ です。同じ次元の議論で $\dim V^+=1$、$\dim V^-=0$ となり $\operatorname{rank}E(\mathbb Q)=1$ です。

どちらの場合も [二次拡大からのSha有限性の降下](#thm-bsd19-sha-descent) を $F=\mathbb Q$ に適用し $\# X_{\mathbb Q}<\infty$ を得ます。これは奇素数だけでなく2素数成分を含む群全体の有限性です。
<!-- proof-end -->

| 元の解析的階数 | 元の符号 | 補助捻りの非零条件 | 固定側の階数 | 反固定側の階数 |
| --- | --- | --- | --- | --- |
| 0 | $+1$ | $L'(E^{(D)},1)\ne0$ | 0 | 1 |
| 1 | $-1$ | $L(E^{(D)},1)\ne0$ | 1 | 0 |

この定理は階数一致とSha有限性を与えます。有限群の位数そのもの、周期やTamagawa数を含む精密BSDの先頭係数の等式までは与えません。

## 7. 演習

<a id="bsd19-a1"></a>

### BSD19-A1. 符号と分裂条件

- Level: A

$N=11,D=-7,w_E=-1$ とする。分裂条件と捻りの符号を確認せよ。捻りの中心値が非零であると結論できるか。

<!-- solution-start -->
### 詳細解答

$-7$ は奇基本判別式です。[二次体での分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) より、$-7\equiv1\pmod8$ なので2は分裂し、$-7\equiv2^2\not\equiv0\pmod{11}$ なので11も分裂します。$\gcd(7,11)=1$ です。[互いに素な二次捻りの導手と符号](../BSD15/index.md#thm-bsd15-twist-sign) の仮定を満たし、$\chi_D(-11)=-1$ です。従って $w_D=(-1)(-1)=+1$。正符号は零点の位数が偶数であることしか保証しないため、位数2以上を排除できず、非零は結論できません。
<!-- solution-end -->

<a id="bsd19-a2"></a>

### BSD19-A2. 積の微分

- Level: A

中心を $t=s-1$ とし、$a,b$ を定数として二因子のTaylor展開が $3+at+O(t^2)$ と $2t+bt^2+O(t^3)$ であるとする。積の中心値、一次微分、零点の位数を求めよ。

<!-- solution-start -->
### 詳細解答

積の定数項は $3\cdot0=0$。一次項は $3\cdot2t+at\cdot0=6t$ です。二次項は $(3b+2a)t^2$ で、従って積は

$$
6t+(3b+2a)t^2+O(t^3).
$$

$dt/ds=1$ なので連鎖律から中心の $s$ 微分は $t$ の一次係数6です。最初の非零項は一次なので位数は1です。
<!-- solution-end -->

<a id="bsd19-a3"></a>

### BSD19-A3. 和差の射影

- Level: A

$V=\mathbb Q^2$ 上で $\iota(x,y)=(y,x)$ とする。$(3,1)$ の固定成分と反固定成分を求めよ。

<!-- solution-start -->
### 詳細解答

$\iota(3,1)=(1,3)$ です。[二次体上の階数の符号分解](#thm-bsd19-rank-splitting) の和差射影を使えば

$$
v_+=(4,4)/2=(2,2),\qquad v_-=(2,-2)/2=(1,-1).
$$

共役はそれぞれ $(2,2)$ と $(-1,1)$ となり、固定・反固定の条件を確認できます。和は $(3,1)$ です。
<!-- solution-end -->

<a id="bsd19-a4"></a>

### BSD19-A4. 余制限の効果

- Level: A

制限の核の元 $a$ が $9a=0$ を満たすとする。$K/F$ は二次拡大である。$a$ を求めよ。

<!-- solution-start -->
### 詳細解答

[制限と余制限の合成](../../GCO/GCO1/index.md#thm-gco1-transfer-composition) より $2a=\operatorname{cor}(0)=0$ です。$9-4\cdot2=1$ なので

$$
a=9a-4(2a)=0.
$$

この計算は3素数成分上の制限が単射になる理由です。
<!-- solution-end -->

<a id="bsd19-b1"></a>

### BSD19-B1. 捻りから反固定点を得る

- Level: B

$E:y^2=x^3-2$、$D=-1$、$K=\mathbb Q(i)$ とする。捻りの方程式を書き、$R=(-1,1)$ がその有理点であることを確認し、元の曲線上の像と共役を求めよ。ここで $i^2=-1$ とする。

<!-- solution-start -->
### 詳細解答

[二次捻りの定義](../BSD15/index.md#def-bsd15-quadratic-twist) に $A=0,B=-2,D=-1$ を入れると $E^{(-1)}:Y^2=X^3+2$ です。$(-1)^3+2=1=1^2$ なので $R$ は有理点です。

[二次捻りのGalois作用](../BSD15/index.md#thm-bsd15-twist-galois) の同型に $X=-1,Y=1,D=-1,\sqrt D=i$ を代入すると

$$
P=\left(\frac{-1}{-1},\frac{1}{-i}\right)=(1,i),
$$

ここで $(-i)i=1$ です。

元の曲線で $i^2=-1=1^3-2$ を確認できます。$\iota P=(1,-i)=-P$ なので反固定点です。この例は点の対応を調べるもので、無限位数性までは主張していません。
<!-- solution-end -->

<a id="bsd19-b2"></a>

### BSD19-B2. 2成分の有限性

- Level: B

ある数体 $F$ 上の曲線について $E(F)\simeq\mathbb Z\oplus\mathbb Z/2\mathbb Z$、$\#\operatorname{Sel}_2(E/F)=16$ とする。二次拡大 $K/F$ で $\# X_K=9$ と分かっているとき $\# X_F$ の上界と2素数成分の位数を求めよ。

<!-- solution-start -->
### 詳細解答

点群の2倍写像は自由部分では $z\mapsto2z$、位数2の成分では零写像です。従って

$$
E(F)/2E(F)\simeq
(\mathbb Z/2\mathbb Z)\oplus(\mathbb Z/2\mathbb Z)
$$

であり位数4です。[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) から

$$
\#X_F[2]=16/4=4.
$$

[二次拡大からのSha有限性の降下](#thm-bsd19-sha-descent) により $\# X_F\le4\cdot9=36$ です。2べき位数の元の像は位数9の群では零です。従って $X_F[2^\infty]$ は制限の核に含まれ、核は $X_F[2]$ に含まれます。逆に $X_F[2]\subset X_F[2^\infty]$ なので両者は等しく、2素数成分の位数は4です。
<!-- solution-end -->

<a id="bsd19-b3"></a>

### BSD19-B3. 有限位数項を消して階数を読む

- Level: B

Heegnerトレース $P$ が無限位数、$T$ が位数3の点で $\iota P=-P+2T$、$\operatorname{rank}E(K)=1$ とする。有理数体上の階数と捻りの階数を求めよ。$P-\iota P$ が無限位数であることも確認せよ。

<!-- solution-start -->
### 詳細解答

$P-\iota P=2P-2T$ です。もしこの点が $n$ 倍で消えれば、さらに3倍して $6nP=O$ となり矛盾します。従って無限位数です。また $\iota^2P=P$ なので

$$
\iota(P-\iota P)=\iota P-P=-(P-\iota P).
$$

従って反固定部分に非零の有理係数化された像を与えます。[二次体上の階数の符号分解](#thm-bsd19-rank-splitting) と全階数1から反固定側は1、固定側は0です。従って元の曲線の階数は0、捻りの階数は1です。
<!-- solution-end -->

<a id="bsd19-c1"></a>

### BSD19-C1. 解析から算術へ

- Level: C

有理数体上の楕円曲線 $E$ で $L(E,1)=0$、$L'(E,1)\ne0$ とする。補助二次捻りの選択から、元の曲線の階数1とSha有限性を導け。符号だけの議論で不足する箇所、および2成分の扱いを明示せよ。

<!-- solution-start -->
### 詳細解答

[中心の次数・符号・先頭係数](../BSD11/index.md#thm-bsd11-order-leading) より解析的階数は1、$w_E=-1$ です。[局所条件付き二次捻りの非消滅](#thm-bsd19-twist-nonvanishing) により $2N$ の全素因数が分裂する奇負基本判別式 $D<-4$ で $L(E^{(D)},1)\ne0$ となるものを選べます。正の符号だけでは中心で偶数次の零点を持つ可能性を排除できないため、この定理が必要です。

[二次体上の中心導関数と零点の位数](../BSD15/index.md#thm-bsd15-central-derivative) から

$$
L'(E/K,1)=L'(E,1)L(E^{(D)},1)\ne0.
$$

[newformに対応する最適商](../BSD12/index.md#thm-bsd12-optimal-quotient) により同種な最適曲線 $E_0$ と写像 $u:E_0\to E$ を選びます。第6節の [双対同種写像の合成と次数](../../EC/EC4/index.md#thm-ec4-dual-degree) の適用と同じく、同種写像は有理Tate加群でGalois同型を与えます。従って局所Euler因子が一致するため

$$
L'(E_0/K,1)=L'(E/K,1)\ne0.
$$

$E_0$ は最適曲線であり、奇負基本判別式の $K$ はHeegner仮定を満たします。環類の導手1のCM点と基点付き最適写像から [Heegnerトレース](../BSD14/index.md#def-bsd14-heegner-trace) $P_0$ を取るので、[Gross–Zagier公式の仮定](../BSD16/index.md#thm-bsd16-gross-zagier) がそろいます。[中心導関数によるHeegner点の無限位数判定](../BSD16/index.md#thm-bsd16-nontorsion) を適用すれば $P_0$ は無限位数です。

$u$ と最適写像の合成は有理数体上の基点付き非定数モジュラー写像で、トレースの和と $u$ が可換なので $P_K=u(P_0)$ です。この点に対して正整数 $n$ が $nP_K=O$ を満たすと仮定します。このとき $nP_0\in\ker u$ です。核の位数を $m$ とすれば

$$
mnP_0=O
$$

となり矛盾します。従って $P_K$ は無限位数です。[Kolyvaginの階数一・有限性定理](../BSD18/index.md#thm-bsd18-kolyvagin) から

$$
\dim V=1,\qquad \#X_K<\infty.
$$

[Heegnerトレースの複素共役公式](../BSD14/index.md#thm-bsd14-trace-sign) の右辺の有限位数項を有理係数化で消すと $\iota(P_K\otimes1)=P_K\otimes1$。非零の固定元が全次元1を占めるので、[二次体上の階数の符号分解](#thm-bsd19-rank-splitting) により $\operatorname{rank}E(\mathbb Q)=1$ です。

[二次拡大からのSha有限性の降下](#thm-bsd19-sha-descent) の証明では $\operatorname{cor}\operatorname{res}=[2]$ から核が $X_{\mathbb Q}[2]$ に含まれます。この群は有限2-Selmer群の商なので有限です。像も有限群 $X_K$ に含まれ、核と像の位数の積が $X_{\mathbb Q}$ の位数になります。従って全体が有限です。この証明は2素数成分の単射性を必要としません。

階数一致と有限性は得ましたが、Shaの位数とL関数の先頭係数の等式はまだ別問題です。
<!-- solution-end -->

## 8. 次講への接続

次講では精密BSDの各因子を再び組み合わせ、既知の素数部分の定理とその仮定、数値検算、高階数の場合の問題を扱います。

## 参考文献

- [1] D. Bump, S. Friedberg, J. Hoffstein, Nonvanishing theorems for L-functions of modular forms and their derivatives, Invent. Math. 102 (1990), 543–618.
- [2] S. Friedberg, J. Hoffstein, [Nonvanishing theorems for automorphic L-functions on GL(2)](https://annals.math.princeton.edu/1995/142-2/p04), Ann. of Math. 142 (1995), 385–423.
- [3] H. Darmon, Wiles' Theorem and the Arithmetic of Elliptic Curves, §4.1–4.2.
- [4] J. H. Silverman, The Arithmetic of Elliptic Curves, 2nd ed., VIII.6.7.
