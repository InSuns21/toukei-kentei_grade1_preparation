# BSD13 CM点・環類体・Heegner仮定とCM reciprocity

## 1. どの点をモジュラー曲線から選ぶか

[newformに対応する最適商](../BSD12/index.md#thm-bsd12-optimal-quotient) から、有理数体上の楕円曲線 $E$ の導手 $N$ に対して有理数体上の非定数射 $\phi:X_0(N)\to E$ が得られます（同種写像を必要に応じて合成します）。しかし任意の複素点を入れても、像の座標が数体に属することは保証されません。本講では虚二次体のイデアルを格子と見て、特別な点とその定義体を同時に決めます。固定した $E$ 自体に複素乗法があるという仮定はありません。

## 2. 虚二次体の整環を格子にする

平方因子を持たない負の整数 $d<0$ を取り、$K=\mathbb Q(\sqrt d)\subset\mathbb C$ を虚二次体とします（平方根の虚部を正に選びます）。

[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) に従い、整数環を $\mathcal O_K=\mathbb Z+\mathbb Z\omega$ と書きます。$d\equiv1\pmod4$ のとき $\omega=(1+\sqrt d)/2$、それ以外では $\omega=\sqrt d$ です。

[二次体の判別式公式](../../ANF/ANF2/index.md#thm-anf2-quadratic-discriminant) の判別式を $D_K$ とし、上線は複素共役を表すものとします。$\omega+\bar\omega=t$、$\omega\bar\omega=s$ は整数で、

$$
\omega^2-t\omega+s=0
$$

です。

整数環の中で積を保つ階数2の格子を考えると、最大の整数環だけでなく、整数倍した第二基底を使うものも現れます。このような $1$ を含む部分環をorder（整環）と呼びます。導手イデアルとは最大整環のイデアルであってそのorderに含まれる最大のものです。

<a id="def-bsd13-order"></a>

<!-- formal-statement-start -->
> **定義（虚二次整環の導手付きorder）**
> 虚二次体 $K$ の整数環 $\mathcal O_K$ と正整数 $c$ に対し、次の部分環を導手 $c$ のorderとする。

$$
\mathcal O_c=\mathbb Z+c\mathcal O_K
=\mathbb Z+\mathbb Z c\omega.
$$

> $c$ はorderの導手であり、楕円曲線の導手 $N$ とは別の整数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd13-order -->
**定義の確認**。$K=\mathbb Q(i)$、$c=2$ なら $\mathcal O_2=\mathbb Z+2i\mathbb Z$ です。$a,b,u,v\in\mathbb Z$ に対して

$$
(a+2bi)(u+2vi)=(au-4bv)+2(bu+av)i
$$

なので積に閉じ、$1$ を含む階数2の格子です。整数環をこの格子で割ると虚部の係数の偶奇だけが残るので指数は2です。

一般にも $(c\omega)^2=ct(c\omega)-c^2s$ だから積に閉じます。導手イデアルを確認するため、$x=a+b\omega\in\mathcal O_K$ を取ります。$x\mathcal O_K\subset\mathcal O_c$ は $x,x\omega\in\mathcal O_c$ と同値です。実際、$1,\omega$ が整数環の整数基底だからです。

$$
x\omega=-bs+(a+bt)\omega.
$$

従って条件は $c\mid b$ かつ $c\mid a+bt$、すなわち $c\mid a,b$ です。導手イデアルは $c\mathcal O_K$ になります。

判別式は積に閉じるかを判定する数ではなく、[基底の判別式](../../ANF/ANF2/index.md#def-anf2-basis-discriminant) に従い跡行列で定まる量です。基底 $(1,\omega)$ から $(1,c\omega)$ へ第二基底だけを $c$ 倍するので、[判別式の変換則](../../ANF/ANF2/index.md#thm-anf2-basis-change) により判別式は

$$
\operatorname{disc}(1,c\omega)=c^2D_K.
$$

この例では $D_K=-4$ なので $-16$ です。
<!-- definition-example-end -->

[複素楕円曲線の逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization) に従い、曲線を複素格子 $\Lambda$ によるトーラス $\mathbb C/\Lambda$ と同一視します。[格子表示における複素乗法](../../EC/EC3/index.md#def-ec3-complex-multiplication) では格子を保つ整数倍以外の乗法を考えました。ここではその係数の環全体を特定します。[自己準同型環](../../EC/EC4/index.md#def-ec4-endo-ring) を計算するには、原点近くの正則群準同型を複素平面の局所座標で表します。

商写像を $q:\mathbb C\to\mathbb C/\Lambda$、自己準同型を $f$ とします。[曲線の射は原点を保てば群準同型になる](../../EC/EC4/index.md#thm-ec4-morphism-hom) ので、$f$ は群準同型です。

格子は離散的なので、原点を中心とする十分小さな円板では、異なる点の差が非零格子元になることはありません。従って商写像はその円板上で正則な局所座標を与えます。連続性と原点を保つ条件により、十分小さい $R>0$ に対して $|z|<R$ で

$$
q(F(z))=f(q(z)),\qquad F(0)=0
$$

となる正則関数 $F$ をこの局所座標で取れます。$|z|,|w|<R/2$ なら $|z+w|<R$ です。群準同型性から

$$
F(z+w)-F(z)-F(w)\in\Lambda.
$$

左辺は二つの半径 $R/2$ の円板の直積上の連続関数で、格子は離散的です。従って値は一定であり、原点で零なのでこの範囲で恒等的に零です。

$F'(\zeta)$ は複素変数 $\zeta$ に関する通常の導関数です。$z$ を固定し $w$ で微分すると、連鎖律により

$$
\frac{\partial}{\partial w}F(z+w)=F'(z+w),
\qquad F'(z+w)=F'(w).
$$

$w=0$ と置けば $|z|<R/2$ で $F'(z)=F'(0)$ です。$\alpha=F'(0)$ と置くと $F(z)-\alpha z$ の導関数は零であり、原点での値も零です。従ってこの円板上で $F(z)=\alpha z$ です。

任意の $z\in\mathbb C$ に対し、正整数 $m$ を十分大きく取って $|z/m|<R/2$ とします。群準同型性を再び使うと

$$
f(q(z))=m f(q(z/m))
=m q(\alpha z/m)=q(\alpha z).
$$

これで大域的にも乗法写像になることが分かりました。$q(z)=q(z+\lambda)$（$\lambda\in\Lambda$）が同じ像を持つ条件は $\alpha\lambda\in\Lambda$。従って降下する条件は $\alpha\Lambda\subset\Lambda$ です。逆にこの条件なら乗法写像が商上で定まり、複素楕円曲線間の正則写像は代数的であるという古典的対応を使えます。

<a id="def-bsd13-cm"></a>

<!-- formal-statement-start -->
> **定義（orderによる複素乗法）**
> 複素楕円曲線 $A=\mathbb C/\Lambda$ の自己準同型環を上の乗法係数の環と同一視する。虚二次体のorder $\mathcal O_c$ と一致する場合、$A$ は $\mathcal O_c$ による複素乗法（CM）を持つという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd13-cm -->
**定義の確認**。$\Lambda=\mathbb Z+2i\mathbb Z$ では $1\in\Lambda$ なので、$\alpha\Lambda\subset\Lambda$ なら $\alpha=\alpha\cdot1\in\Lambda$ です。逆に $\Lambda=\mathcal O_2$ は環なのでその全ての元が格子を保ちます。従って自己準同型環はちょうど $\mathcal O_2$ であり、例えば $i$ は $1$ を格子外へ送るため自己準同型ではありません。
<!-- definition-example-end -->

## 3. イデアルを動かして曲線を作る

[最大整環の分数イデアルとその可逆性](../../ANF/ANF3/index.md#prop-anf3-invertible-ideals) はDedekind整域の性質を使います。最大整環でない場合は、すべての非零イデアルが可逆とは限りません。

そこで $\mathcal O=\mathcal O_c$ として、$K$ 内の階数2の格子 $\mathfrak a$ で $\mathcal O\mathfrak a\subset\mathfrak a$、ある同様の格子 $\mathfrak b$ が存在して $\mathfrak a\mathfrak b=\mathcal O$ となるもの（可逆分数イデアル）だけを使います。積とは有限個の積の和全体です。

逆イデアルは一意です。実際 $\mathfrak a\mathfrak b=\mathfrak a\mathfrak b'=\mathcal O$ なら

$$
\mathfrak b=\mathfrak b(\mathfrak a\mathfrak b')
=(\mathfrak b\mathfrak a)\mathfrak b'=\mathfrak b'
$$

です。この逆イデアルを $\mathfrak a^{-1}$ と書きます。

可逆なら $\alpha\mathfrak a\subset\mathfrak a$ に $\mathfrak a^{-1}$ を掛けて $\alpha\mathcal O\subset\mathcal O$、ゆえに $\alpha\in\mathcal O$ です。逆向きも成り立つので $\mathbb C/\mathfrak a$ の自己準同型環は常に $\mathcal O$ です。

<a id="def-bsd13-pic"></a>

<!-- formal-statement-start -->
> **定義（orderのイデアル類群）**
> order $\mathcal O$ の可逆分数イデアルの乗法群を、$\alpha\mathcal O$（$\alpha\in K^\times$）からなる主分数イデアルの部分群で割った群を $\operatorname{Pic}(\mathcal O)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd13-pic -->
**定義の確認**。$\mathcal O=\mathbb Z[i]$ で $\mathfrak a=(2+i)\mathcal O$ とすると、$\mathfrak a^{-1}=(2+i)^{-1}\mathcal O$ で積は $\mathcal O$。$\mathfrak a$ は主イデアルなのでその類は単位元です。格子を $2+i$ 倍したことは曲線の同型類を変えません。
<!-- definition-example-end -->

実際、二つの可逆イデアル $\mathfrak a,\mathfrak b$ によるトーラスが同型なら、前節の局所座標と群準同型性の議論（値域の格子を $\mathfrak b$ に替える）から $\mathfrak b=\alpha\mathfrak a$（$\alpha\in\mathbb C^\times$）。$\mathfrak a$ の非零元 $x$ を選ぶと $\alpha x\in\mathfrak b\subset K$ なので $\alpha=(\alpha x)/x\in K^\times$ です。逆にこの条件なら乗法が同型を与えます。つまりイデアル類を変えると、曲線の同型類も変わります。

## 4. 環類体：格子の分類から数体へ

[大域Artin相互法則](../../ANF/ANF20/index.md#thm-anf20-global-reciprocity) は数体の有限Abel拡大（Galois群が可換な有限Galois拡大）をイデール類群の商と結び付けました。イデール群 $\mathbb A_K^\times$ は有限個を除く有限素点で単数となる非零局所成分の組の乗法群で、$K^\times$ は対角埋め込みで入ります。ANF20の $\mathbb I_K$ と同じ群です。今回は最大整環の局所単数群より小さい群を使います。

各有理素数 $\ell$ について $\mathcal O_{c,\ell}=\mathcal O_c\otimes_{\mathbb Z}\mathbb Z_\ell$ と置きます。これは基底 $1,c\omega$ の係数を $\ell$ 進整数に拡張した環です。

$K\otimes\mathbb Q_\ell$ は $\ell$ の上の完備体の積であり、$\mathcal O_{c,\ell}^\times$ はこの積の中の単数群です。$\ell\nmid c$ では $c$ が単数なので最大整環の局所単数群と等しくなります。

<a id="def-bsd13-ring-class-field"></a>

<!-- formal-statement-start -->
> **定義（環類体）**
> 虚二次体 $K$ の導手 $c$ のorder $\mathcal O_c$ に対し、イデール群 $\mathbb A_K^\times$ の部分群

$$
U_c=K^\times\mathbb C^\times
\prod_{\ell}\mathcal O_{c,\ell}^\times
$$

> に対応する有限Abel拡大を $H_c/K$ とする。これを導手 $c$ の環類体という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd13-ring-class-field -->
**定義の確認**。$c=1$ ならすべての有限素点で最大整環の単数を許します。虚二次体には実素点がなく、複素素点も全体を許しているので、[Hilbert類体とイデアル類群](../../ANF/ANF22/index.md#thm-anf22-hilbert-class-correspondence) の場合そのものです。従って $H_1$ は $K$ のHilbert類体です。$K=\mathbb Q(i)$ では任意の複素数に対し実部・虚部を最近整数に丸めると誤差のノルムは高々 $1/2$ です。この除法を非零Gaussian整数での除算に適用するとEuclid除法が成立し、全イデアルが主イデアル。よって $H_1=K$ です。
<!-- definition-example-end -->

存在と有限性を確認します。$\ell\mid c$ では $1+c(\mathcal O_K\otimes\mathbb Z_\ell)$ が $\mathcal O_{c,\ell}^\times$ に含まれます。

実際 $x\in c(\mathcal O_K\otimes\mathbb Z_\ell)$ は $\ell$ で割れるので $(1+x)^{-1}=\sum_{j\ge0}(-x)^j$ が収束し、定数項以外は同じイデアルに入ります。

$\ell\nmid c$ では制限がありません。したがって $U_c$ は法 $c\mathcal O_K$ の剰余類体に対応する部分群 $V$ を含みます。

[剰余類体とArtin対応](../../ANF/ANF20/index.md#thm-anf20-ray-class-field) により $\mathbb A_K^\times/V$ は有限で、この法の剰余類体のGalois群と同型です。

[既知の類体から部分体を取り出す命題](../../ANF/ANF21/index.md#prop-anf21-quotient-subfields) を部分群 $U_c/V$ に適用すると、その固定体が $H_c$ です。$\mathbb A_K^\times/V$ の元を $\mathbb A_K^\times/U_c$ に送る自然な写像は、$V\subset U_c$ なので代表元に依存せず、全射で、核は $U_c/V$ です。従って

$$
\operatorname{Gal}(H_c/K)
\simeq (\mathbb A_K^\times/V)/(U_c/V)
\simeq\mathbb A_K^\times/U_c
$$

となります。

<a id="thm-bsd13-ring-class"></a>

<!-- formal-statement-start -->
> **定理（環類体のArtin対応：引用）**
> 虚二次体 $K$、導手 $c$ のorder $\mathcal O_c$ およびその環類体 $H_c$ に対して、算術的Frobeniusを使うArtin写像は同型

$$
\operatorname{Pic}(\mathcal O_c)
\xrightarrow{\ \operatorname{Art}\ }
\operatorname{Gal}(H_c/K)
$$

> を与える。$c$ と互いに素な整イデアルの類では、その最大整環への拡大のArtin記号で計算できる。
<!-- formal-statement-end -->

これは非最大整環のイデアル類群とイデール商の同一視を含む標準的な類体論の結果です（参考文献[1] 第5.1節、[2] 第21講）。以後この同型を引用します。特に次数は $[H_c:K]=|\operatorname{Pic}(\mathcal O_c)|$ です。$c\mid c'$ なら $\mathcal O_{c',\ell}^\times\subset\mathcal O_{c,\ell}^\times$ なので $U_{c'}\subset U_c$。[既知の類体から部分体を取り出す命題](../../ANF/ANF21/index.md#prop-anf21-quotient-subfields) の包含反転を（法 $c'\mathcal O_K$ の剰余類体内で）適用して $H_c\subset H_{c'}$ です。

## 5. Heegner仮定で巡回同種写像を組み立てる

[巡回部分群付き複素楕円曲線の分類](../../MF/MF4/index.md#prop-mf4-complex-moduli) によれば、$X_0(N)$ のカスプ以外の点を作るには、位数 $N$ の巡回部分群を一つ選べばよいことになります。CMを保つ部分群を選ぶために、$N$ の各素因数の分解を制御します。

<a id="def-bsd13-heegner"></a>

<!-- formal-statement-start -->
> **定義（Heegner仮定）**
> 正整数 $N$ と虚二次体 $K$ の組が、$N$ を割る全ての有理素数 $p$ について

$$
p\mathcal O_K=\mathfrak p\bar{\mathfrak p},
\qquad \mathfrak p\ne\bar{\mathfrak p}
$$

> （$\mathfrak p,\bar{\mathfrak p}$ は $\mathcal O_K$ の相異なる素イデアル）となるときHeegner仮定を満たすという。本講で用いるorderの導手 $c$ には、さらに $\gcd(c,ND_K)=1$ を課す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd13-heegner -->
**定義の確認**。$K=\mathbb Q(\sqrt{-7})$、$N=11$ を選びます。$\omega=(1+\sqrt{-7})/2$ の最小多項式は $T^2-T+2$。法11では $(T-5)(T-7)=T^2-12T+35\equiv T^2-T+2$ で二根が相異なります。[単項生成整数環の素イデアル分解](../../ANF/ANF4/index.md#thm-anf4-monogenic-factorization) により11は二つの異なる素イデアルに分裂します。$D_K=-7$ なので $|ND_K|=77$。$c=1,2$ はいずれも77と互いに素であり、追加の導手条件も満たします。
<!-- definition-example-end -->

一般には [二次体での分裂判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) が使えます。奇素数 $p$ では $D_K$ が法 $p$ の非零平方であること、$p=2$ では $D_K\equiv1\pmod8$ が必要十分です。例えば $K=\mathbb Q(i)$ の $N=3$ では $-4\equiv2\pmod3$ が非平方なので惰性となり、下の構成が使えません。

<a id="thm-bsd13-cyclic"></a>

<!-- formal-statement-start -->
> **定理（Heegner仮定からの巡回格子商）**
> Heegner仮定を満たす $K,N$ と $\gcd(c,ND_K)=1$ を満たす $c$ を取る。$\mathcal O=\mathcal O_c$ とする。このとき可逆整イデアル $\mathfrak n$ で $\mathcal O/\mathfrak n\simeq\mathbb Z/N\mathbb Z$ となるものが存在する。任意の可逆分数イデアル $\mathfrak a$ について、包含から生じる同種写像

$$
\mathbb C/\mathfrak a\longrightarrow
\mathbb C/\mathfrak n^{-1}\mathfrak a
$$

> の核は位数 $N$ の巡回群であり、両端の自己準同型環は $\mathcal O$ である。
<!-- formal-statement-end -->

### 証明の見取り図

各 $p^e$ で二根のうち一方を選び、法 $N$ の環準同型を作ります。二つの共役根の差が法 N の単数となるので、共役イデアルとの積を計算して可逆性を示します。可逆イデアルを局所的に基底一つで生成できることを使うと、格子商の大きさだけでなく巡回性も分かります。

<!-- proof-start -->
### 証明

$\omega$ の最小多項式を $g(T)=T^2-tT+s$ とします。$\mathcal O$ の生成元 $\theta=c\omega$ の多項式は $g_c(T)=T^2-ctT+c^2s$ です。$p\mid N$ で $\mathcal O_K/p\mathcal O_K\simeq\mathbb F_p\times\mathbb F_p$ だから $g$ は相異なる一次因子を持ちます。$c$ は法 $p$ の単数なので $g_c$ も相異なる根を持ちます。$j\ge1$ とし、単根 $r_j$ が法 $p^j$ で得られたとき、次の候補を $r_j+kp^j$（$k=0,\ldots,p-1$）と書きます。$g_c'(T)=2T-ct$ は変数 $T$ に関する形式微分です。二次式を展開すると

$$
g_c(r_j+kp^j)\equiv
g_c(r_j)+kp^j g_c'(r_j)\pmod{p^{j+1}}.
$$

二次式を展開したときの残りの項 $k^2p^{2j}$ は $j\ge1$ だから法 $p^{j+1}$ で零になります。$g_c(r_j)/p^j$ は整数であり、

$$
k g_c'(r_j)\equiv-g_c(r_j)/p^j\pmod p
$$

を解けばよいことになります。単根なので $g_c'(r_j)$ は法 $p$ の単数であり、$k\bmod p$ は一意に定まります。各 $p^e\Vert N$（$p^e\mid N$ かつ $p^{e+1}\nmid N$）でこの操作を繰り返し、中国剰余定理で $r\bmod N$ を得ます。$N=1$ の場合は $\mathfrak n=\mathcal O$ とすればよいので、以下 $N>1$ とします。

評価写像 $u+v\theta\mapsto u+vr\bmod N$ は $g_c(r)\equiv0$ により環準同型であり、整数から既に全射です。その核は $\mathfrak n=N\mathbb Z+(\theta-r)\mathbb Z$ です。従って $\mathcal O/\mathfrak n\simeq\mathbb Z/N\mathbb Z$ です。

可逆性も示します。$\bar\theta=ct-\theta$ とすると、共役根は $ct-r$。両根の差 $2r-ct$ は全ての $p\mid N$ で非零、したがって法 $N$ の単数です。$\mathfrak n+\bar{\mathfrak n}$ は $N$ と $(\theta-r)+(\bar\theta-r)=ct-2r$ を含むので $\mathcal O$ です。両イデアルの積は $N\mathcal O$ に含まれます。実際、積の生成元 $N^2,N(\theta-r),N(\bar\theta-r)$ は $N\mathcal O$ に入り、残る積は

$$
(\theta-r)(\bar\theta-r)=c^2s-ctr+r^2=g_c(r)
$$

であり $N$ の倍数です。互いに素なイデアルでは積と共通部分が一致します（$1=x+y$、$x\in\mathfrak n,y\in\bar{\mathfrak n}$ を共通部分の元に掛ければ積に入る）。共通部分は $u+vr$ と $u+v(ct-r)$ がともに法 $N$ で零となる条件です。引き算で $v(2r-ct)\equiv0$、よって $N\mid v,N\mid u$。したがって共通部分は $N\mathcal O$ であり、

$$
\mathfrak n\bar{\mathfrak n}=N\mathcal O,
\qquad \mathfrak n^{-1}=N^{-1}\bar{\mathfrak n}.
$$

$\mathfrak n\subset\mathcal O$ から $\mathcal O\subset\mathfrak n^{-1}$、従って $\mathfrak a\subset\mathfrak n^{-1}\mathfrak a$ です。商写像の核は $\mathfrak n^{-1}\mathfrak a/\mathfrak a$ となります。ここで $\mathfrak b=\mathfrak n^{-1}\mathfrak a$ とすれば $\mathfrak a=\mathfrak n\mathfrak b$ です。

可逆イデアル $\mathfrak b$ は各極大イデアルでの局所化で一つの元から生成されます。ここでは最大整環でないため、Dedekind整域の局所単項性をそのまま仮定するのではなく、可逆性から示します。局所化とは極大イデアルの外の元を分母として許す操作です。

実際 $\mathfrak b\mathfrak b^{-1}=\mathcal O$ より

$$
1=\sum_i x_i y_i,\qquad
x_i\in\mathfrak b,\quad y_i\in\mathfrak b^{-1}
$$

と書けます。局所環では非単数全体が極大イデアルをなすので、少なくとも一つの積 $x_j y_j$ が単数です。

任意の $z\in\mathfrak b$ に対し $zy_j$ は環に属し、

$$
\frac{z}{x_j}=\frac{zy_j}{x_jy_j}
$$

は局所環に属します。局所化で許される分母をさらに付けても局所環に属するので、$x_j$ が局所化したイデアルの生成元です。

$\mathcal O/\mathfrak n\simeq\mathbb Z/N\mathbb Z$ は中国剰余定理で $\prod_{p^e\Vert N}\mathbb Z/p^e\mathbb Z$ に分解します。各成分に対応する極大イデアルを $\mathfrak m_p$ とします。$x_j$ が局所生成元なら、乗法による同型 $\mathcal O_{\mathfrak m_p}\to\mathfrak b_{\mathfrak m_p}$ は $\mathfrak n_{\mathfrak m_p}$ を $\mathfrak n_{\mathfrak m_p}\mathfrak b_{\mathfrak m_p}$ へ送るので

$$
\frac{\mathfrak b_{\mathfrak m_p}}
{\mathfrak n_{\mathfrak m_p}\mathfrak b_{\mathfrak m_p}}
\simeq
\frac{\mathcal O_{\mathfrak m_p}}{\mathfrak n_{\mathfrak m_p}}
\simeq\mathbb Z/p^e\mathbb Z.
$$

$\mathfrak n$ は $\mathfrak b/\mathfrak n\mathfrak b$ を零にするため、この商は $\mathcal O/\mathfrak n$ 上の加群です。中国剰余分解で各成分の単位元に対応する直交する冪等元（平方して自身になる元）を掛ければ、加群も各局所成分の直和に分かれます。従って加法群として

$$
\mathfrak b/\mathfrak n\mathfrak b
\simeq\bigoplus_{p^e\Vert N}\mathbb Z/p^e\mathbb Z
\simeq\mathbb Z/N\mathbb Z.
$$

写像は全射で有限核を持つので [EC4の同種写像](../../EC/EC4/index.md#def-ec4-isogeny) です。両端のイデアルは可逆なので [orderによる複素乗法](#def-bsd13-cm) と第3節の乗法係数の議論から自己準同型環はともに $\mathcal O$ です。
<!-- proof-end -->

### 格子商を具体的に見る

先の $K=\mathbb Q(\sqrt{-7}),N=11,c=1$ で $r=5$ を選ぶと $\mathfrak n=(11,\omega-5)$（右辺はイデアル生成元）です。$\bar{\mathfrak n}=(11,\omega-7)$ だから $\mathfrak n^{-1}=\mathbb Z+\mathbb Z(\omega-7)/11$ です。$\mathcal O=\mathbb Z+\mathbb Z\omega$ を含み、$\omega=11((\omega-7)/11)+7$。従って格子の第二方向を11分割した商になります。

- 元のトーラス：$\mathbb C/(\mathbb Z+\mathbb Z\omega)$。
- 同種写像：複素平面上の恒等写像を、より大きい格子を法として読む。
- 像のトーラス：$\mathbb C/(\mathbb Z+\mathbb Z(\omega-7)/11)$。
- 核：$[(\omega-7)/11]$ が生成する11点。

$k(\omega-7)/11\in\mathcal O$ なら $\omega$ の係数 $k/11$ が整数でなければならず、最小の正の $k$ は11です。これが巡回性の直接確認です。

## 6. CM相互法則で定義体を特定する

[Heegner仮定からの巡回格子商](#thm-bsd13-cyclic) で得る $X_0(N)(\mathbb C)$ の点をイデアル類ごとに区別します。

<a id="def-bsd13-cm-point"></a>

<!-- formal-statement-start -->
> **定義（向きを固定したCM点）**
> Heegner仮定と $\gcd(c,ND_K)=1$ の下で、[Heegner仮定からの巡回格子商](#thm-bsd13-cyclic) で構成した可逆整イデアル $\mathfrak n$ を固定する。可逆分数イデアル $\mathfrak a$ に対応する点 $x_c(\mathfrak a)\in X_0(N)(\mathbb C)$ を巡回同種写像

$$
\mathbb C/\mathfrak a\to
\mathbb C/\mathfrak n^{-1}\mathfrak a
$$

> の同型類とする。$x_c=x_c(\mathcal O_c)$ と略記する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd13-cm-point -->
**定義の確認**。第5節の $N=11,c=1$ の格子商は核が11点の巡回群で、両端に $\mathcal O_K$ によるCMがありますから $x_1$ を与えます。$\mathfrak a$ を $\alpha\mathfrak a$ に変えても両端の格子を同時に $\alpha$ 倍すれば同種写像の可換な同型が得られます。従って点はイデアル類だけに依存します。一方 $\mathfrak n$ と $\bar{\mathfrak n}$ は一般には異なる選択であり、固定した向きはデータの一部です。
<!-- definition-example-end -->

複素点が数体に属するという主張は、巡回格子商だけからは出ません。ここで複素乗法の主定理を、巡回同種写像付きの形で使います。

<a id="thm-bsd13-reciprocity"></a>

<!-- formal-statement-start -->
> **定理（CM相互法則：引用）**
> Heegner仮定を満たす虚二次体 $K$ と正整数 $N$、$\gcd(c,ND_K)=1$ の正整数 $c$ を取る。前節で構成した向きを固定するイデアル $\mathfrak n$ と任意の可逆分数イデアル $\mathfrak a,\mathfrak b$ に対し、CM点 $x_c(\mathfrak a)$ は環類体 $H_c$ 上の有理点である。
>
> [算術的Frobenius規約の大域Artin積](../../ANF/ANF20/index.md#def-anf20-global-artin) で正規化した [環類体のArtin対応](#thm-bsd13-ring-class) を用いると、可逆イデアル $\mathfrak b$ の類に対応する $\sigma=\operatorname{Art}([\mathfrak b])$ の作用は

$$
\sigma x_c(\mathfrak a)=x_c(\mathfrak b^{-1}\mathfrak a)
$$

> である。
<!-- formal-statement-end -->

参考文献[1] 第5.2節、p.15 の複素乗法の主定理の適用を使います。これは代数性・Galois作用を同時に与える外部定理であり、格子計算による証明ではありません。Artin写像を逆のFrobeniusで規格化する文献では逆イデアルの位置も反転するので、本講では算術的Frobeniusで統一します。

同じ向きの点のGalois軌道は、$\operatorname{Pic}(\mathcal O_c)$ の類でちょうど一度ずつ尽くされます。全射性は [環類体のArtin対応](#thm-bsd13-ring-class) と [CM相互法則](#thm-bsd13-reciprocity) から従います。単射性は、同じ点なら出発側のトーラスが同型であり、第3節の議論からイデアル類が同じことによります。特に $K(x_c)=H_c$ です（$K$ 上の安定化群が自明）。

最後に $P_c=\phi(x_c)$ と置きます。$\phi$ は有理数体上の射なので $P_c\in E(H_c)$。さらに

$$
\sigma P_c=\phi(\sigma x_c)=
\phi(x_c(\mathfrak b^{-1})).
$$

これは射の座標が基礎体に属するためGalois作用と可換であることから従います。$\phi$ は同型とは限らないので $K(P_c)=H_c$ とまでは断定できません。また $P_c$ が非零か、無限位数かも別の問題です。次講でGalois作用で得られる点を群の加法で足し合わせ、$K$ 上の点へ降ろします。

## 7. 演習

<a id="ex-bsd13-a1"></a>

### BSD13-A1 orderと判別式
- Level: A

$K=\mathbb Q(i),c=3$ とする。$\mathcal O_c$ が環であること、指数、基底の判別式、$\mathbb C/\mathcal O_c$ の自己準同型環を求めよ。

<!-- solution-start -->
**詳細解答**。[導手付きorderの定義](#def-bsd13-order) に従い $\mathcal O_3=\mathbb Z+3i\mathbb Z$ と書く。$a,b,u,v\in\mathbb Z$ に対し

$$
(a+3bi)(u+3vi)=au-9bv+3(av+bu)i.
$$

再び同じ集合に入り、$1$ を含むので環である。虚部の係数を法3で読むと整数環をこの格子で割った群は $\mathbb Z/3\mathbb Z$ なので指数は3。[判別式の変換則](../../ANF/ANF2/index.md#thm-anf2-basis-change) により

$$
\operatorname{disc}(1,3i)=3^2(-4)=-36.
$$

自己準同型の係数 $\alpha$ は $1$ を格子へ送るので $\alpha\in\mathcal O_3$。逆に環の元は積で格子を保つ。従って [複素乗法の定義](#def-bsd13-cm) の環は $\mathbb Z+3i\mathbb Z$。
<!-- solution-end -->

<a id="ex-bsd13-a2"></a>

### BSD13-A2 分裂判定
- Level: A

$K=\mathbb Q(\sqrt{-7})$ とする。$p=2,3,7,11$ の分解型を調べ、$N=22,33,77$ でHeegner仮定を満たすものを選べ。

<!-- solution-start -->
**詳細解答**。[二次体の分裂判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) を使う。$D_K=-7\equiv1\bmod8$ なので2は分裂。法3では $-7\equiv2$、非零平方は1だけなので惰性。7は判別式を割るので分岐。法11では $-7\equiv4=2^2$ なので分裂。全素因数が分裂するのは $22=2\cdot11$ のみ。
<!-- solution-end -->

<a id="ex-bsd13-a3"></a>

### BSD13-A3 巡回核
- Level: A

$\mathcal O=\mathbb Z[i]$、$\mathfrak n=(2+i)\mathcal O$ とする。$\mathbb C/\mathcal O\to\mathbb C/\mathfrak n^{-1}$ の核を求めよ。

<!-- solution-start -->
**詳細解答**。$(2+i)(2-i)=5$ なので逆イデアルは $\mathfrak n^{-1}=(2-i)\mathcal O/5$ である。$z=(2-i)/5$ と置く。$5z=2-i\in\mathcal O$ であり、$kz\in\mathcal O$ なら虚部 $-k/5$ が整数、従って $5\mid k$。一方、

$$
iz=\frac{1+2i}{5},
\qquad iz-3z=-1+i\in\mathcal O.
$$

従って $iz$ と $3z$ は同じ剰余類。$\mathfrak n^{-1}=z\mathcal O$ は $z,iz$ の整数結合だから、[巡回格子商の定理](#thm-bsd13-cyclic) と同じく核は $\mathfrak n^{-1}/\mathcal O$ であり、その全元は

$$
[0],[z],[2z],[3z],[4z].
$$

これらは互いに異なる。
<!-- solution-end -->

<a id="ex-bsd13-a4"></a>

### BSD13-A4 環類体の包含
- Level: A

$K=\mathbb Q(i)$ で $c=1,2,6$ の環類体の包含を示せ。また $H_1$ を求めよ。

<!-- solution-start -->
**詳細解答**。$\mathcal O_6\subset\mathcal O_2\subset\mathcal O_1$ であり、局所環でも同じ包含。小さい環での単数はその逆元も大きい環に属するので単数群も包含する。[環類体の定義](#def-bsd13-ring-class-field) の部分群は $U_6\subset U_2\subset U_1$。[既知の類体から部分体を取り出す命題](../../ANF/ANF21/index.md#prop-anf21-quotient-subfields) の包含反転により $H_1\subset H_2\subset H_6$。Gaussian整数環は最近整数によるEuclid除法を持つので類群が自明、[Hilbert類体とイデアル類群](../../ANF/ANF22/index.md#thm-anf22-hilbert-class-correspondence) から $H_1=K$。
<!-- solution-end -->

<a id="ex-bsd13-b1"></a>

### BSD13-B1 非最大整環での構成
- Level: B

$K=\mathbb Q(\sqrt{-7}),N=11,c=2$ とする。$\theta=2\omega$ の多項式を求め、根 $r$ を一つ選び、対応する $\mathfrak n$ とその逆イデアル、巡回核の生成元を求めよ。

<!-- solution-start -->
**詳細解答**。$\omega^2-\omega+2=0$ に4を掛け、$\theta=2\omega$ を代入して

$$
\theta^2-2\theta+8=0.
$$

法11では

$$
(T-10)(T-3)=T^2-13T+30
\equiv T^2-2T+8\pmod{11}.
$$

$r=10$ を選べば $\mathfrak n=(11,\theta-10)$。$\bar\theta=2-\theta$ なので共役イデアルは $(11,\theta-3)$。根の差7は法11で単数であり、$\gcd(2,77)=1$ なので [Heegner仮定からの巡回格子商](#thm-bsd13-cyclic) の積の計算が適用できる。

$$
\mathfrak n^{-1}=\mathbb Z+\mathbb Z\frac{\theta-3}{11}.
$$

$\theta=11((\theta-3)/11)+3$ なので元の格子 $\mathcal O_2=\mathbb Z+\mathbb Z\theta$ を含む。核の生成元は $[(\theta-3)/11]$ で、$k$ 倍が元の格子に入る条件は第二係数 $k/11$ が整数となること、すなわち $11\mid k$。よって位数11の巡回核を得る。
<!-- solution-end -->

<a id="ex-bsd13-b2"></a>

### BSD13-B2 素数冪と単根の持ち上げ
- Level: B

$\mathcal O=\mathbb Z[i]$、$N=25$ とする。法5の根2から $T^2+1$ の根を法25に持ち上げ、商 $\mathcal O/\mathfrak n$ が巡回であることを直接確認せよ。

<!-- solution-start -->
**詳細解答**。$r=2+5k$（$k$ は整数）と置くと

$$
r^2+1=5+20k+25k^2.
$$

法25で零になるには5で割って $1+4k\equiv0\pmod5$、従って $k\equiv1\pmod5$。$r=7$ は $49+1=50$ で25の倍数である。

評価写像 $a+bi\mapsto a+7b\bmod25$ は $7^2+1\equiv0\pmod{25}$ により環準同型、整数だけで全射。核の条件は $a+7b\equiv0\pmod{25}$、すなわち $a+bi=25u+b(i-7)$（$u\in\mathbb Z$）。よって

$$
\mathfrak n=(25,i-7),\qquad
\mathcal O/\mathfrak n\simeq\mathbb Z/25\mathbb Z.
$$

$1$ の類が加法群を生成する。共役根は $-7$ で差14は25と互いに素なので [Heegner仮定からの巡回格子商](#thm-bsd13-cyclic) の可逆性条件を満たす。
<!-- solution-end -->

<a id="ex-bsd13-b3"></a>

### BSD13-B3 Artin作用の向き
- Level: B

第6節のHeegner仮定・導手条件・向きの選択の下で、$\operatorname{Pic}(\mathcal O_c)$ が位数3の巡回群で生成元を $[\mathfrak b]$ とする。$\sigma=\operatorname{Art}([\mathfrak b])$ としたとき、$x_c,\sigma x_c,\sigma^2x_c,\sigma^3x_c$ をイデアル類で表し、相異なる点の個数を求めよ。

<!-- solution-start -->
**詳細解答**。[CM相互法則](#thm-bsd13-reciprocity) を順に適用すると $x_c(\mathcal O_c), x_c(\mathfrak b^{-1}), x_c(\mathfrak b^{-2}), x_c(\mathfrak b^{-3})$。位数3なので逆冪の類は順に $1,[\mathfrak b]^2,[\mathfrak b],1$。最初の3類は異なり、出発トーラスの同型なら同じイデアル類になるため点も3個。最後は最初と一致する。射で $E$ へ送った像の個数は3以下であり、3とは限らない。
<!-- solution-end -->

<a id="ex-bsd13-c1"></a>

### BSD13-C1 Heegner点の定義体と共役和
- Level: C

$E/\mathbb Q$ の導手が $11$、$K=\mathbb Q(\sqrt{-7})$、$c=1$ とする。$\phi:X_0(11)\to E$ は有理数体上のモジュラー写像とする。

1. $r=5$ でCM点を構成せよ。
2. $G=\operatorname{Gal}(H_1/K)$ とし、$Q=\sum_{\sigma\in G}\sigma\phi(x_1)$ が $K$ 上の点になることを示せ。
3. この議論だけでは $Q$ の無限位数性を示せない理由を述べよ。

<!-- solution-start -->
**詳細解答**。

**(1) CM点の構成**

$\omega=(1+\sqrt{-7})/2$ の最小多項式を $g(T)=T^2-T+2$ とする。$g'$ は $T$ に関する形式微分である。

$$
g(5)=22,\qquad g'(5)=2\cdot5-1=9.
$$

従って5は法11で単根であり、他根7も異なる。[Heegner仮定](#def-bsd13-heegner) を満たし、$c=1$ は導手条件も満たす。

$\mathfrak n=(11,\omega-5)$、$\mathfrak n^{-1}=(1/11)(11,\omega-7)$。 [Heegner仮定からの巡回格子商](#thm-bsd13-cyclic) により恒等写像から得る商の核は位数11の巡回群で両端のCM環は $\mathcal O_K$。従って [向きを固定したCM点の定義](#def-bsd13-cm-point) により $x_1$ が定まる。

**(2) 定義体への降下**

[CM相互法則](#thm-bsd13-reciprocity) により $x_1\in X_0(11)(H_1)$ なので、$\phi$ の定義体が $\mathbb Q$ であることから $\phi(x_1)\in E(H_1)$。任意の $\tau\in G$ について

$$
\tau Q=\sum_{\sigma\in G}(\tau\sigma)\phi(x_1)
=\sum_{\rho\in G}\rho\phi(x_1)=Q.
$$

左乗法 $\sigma\mapsto\tau\sigma$ が $G$ の置換であり、群法が $K$ 上で定義されることを使った。よって $Q$ の座標は固定体 $H_1^G=K$ に属する（原点の場合も $K$ 上）。

**(3) 非零性との区別**

共役和の固定性は加法群での相殺を禁止しない。例えば二つの点が $P,-P$ なら和は原点である。無限位数性は高さや $L$ 関数の情報と結び付けて別途示す必要がある。
<!-- solution-end -->

## 8. 参考文献と次講への接続

- [1] Tom Weston, [The Euler System of Heegner Points](https://people.dm.unipi.it/lombardo/Kolyvagin/Weston.pdf), 第5.1–5.2節、特にp.15。環類体とCM相互法則の引用。
- [2] Andrew Sutherland, [18.783 Elliptic Curves, Lecture 21: Ring Class Fields and the CM Method](https://math.mit.edu/classes/18.783/2023/LectureNotes21.pdf), MIT, Fall 2023. 環類体とイデアル類群の対応。
- [3] Joseph H. Silverman, [Advanced Topics in the Arithmetic of Elliptic Curves](https://link.springer.com/book/10.1007/978-1-4612-0851-8), GTM 151, 1994, 第II章（複素乗法）、特に第8節。

本講で作ったのは環類体上の点とその共役の規則です。次は共役の和を使って $K$ 上の点に降ろし、高さを用いて無限位数性を判定する準備をします。
