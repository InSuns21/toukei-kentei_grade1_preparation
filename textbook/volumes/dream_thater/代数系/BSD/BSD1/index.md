# BSD1 弱BSD予想と精密BSD予想：中心零点と算術因子

## 1. 有理点を数える代わりに何を測るか

楕円曲線 $E/\mathbb Q$ の有理点群には、有限位数点と無限に増殖する点があります。[Mordell–Weil定理](../../EC/EC6/index.md#thm-ec6-general-mw)によって

$$
E(\mathbb Q)\simeq\mathbb Z^r\oplus T,\qquad
T=E(\mathbb Q)_{\mathrm{tors}}
$$

と書けます。$r$ は代数的rank、$t=\#T$ は有限位数点の個数です。$r=0$ なら有理点は有限個、$r>0$ なら一つの無限位数点の整数倍だけでも無限個あります。

例えば $E:y^2=x^3-x$ では、[EC6の降下法](../../EC/EC6/index.md#thm-ec6-special-weak-mw)と[有限生成性](../../EC/EC6/index.md#thm-ec6-general-mw)を使って EC6 第6節で $E(\mathbb Q)=\{O,(-1,0),(0,0),(1,0)\}$ と決定しました。この場合 $r=0,t=4$ です。

別の測り方が[Hasse–Weil L関数](../../EC/EC10/index.md#def-ec10-hasse-weil-l)です。良い還元の素数 $p$ では $a_p=p+1-\#E(\mathbb F_p)$ を用い、

$$
L_p(E,s)=(1-a_pp^{-s}+p^{1-2s})^{-1}.
$$

この局所因子と悪い素数の因子を掛け合わせ、まず $\operatorname{Re}s>3/2$ で $L(E,s)$ を得ます。[解析接続と関数等式](../../EC/EC10/index.md#thm-ec10-modularity-consequences)によって全平面へ延長された関数を中心 $s=1$ で調べます。中心点は最初のEuler積の収束域の外なので、単に $s=1$ を各因子へ代入して積を計算する方法ではありません。

## 2. 零点の位数とTaylor先頭係数

[解析的rank](../../EC/EC10/index.md#def-ec10-analytic-rank) $m$ は中心での零点の位数です。$L(E,s)$ は恒等的に零ではありません（実数 $s$ が十分大きければ絶対収束するEuler積は零でない）。したがって有限の $m\ge0$ が存在します。

<a id="prop-bsd1-leading-coefficient"></a>

<!-- formal-statement-start -->
> **命題（Taylor先頭係数の取り出し）**
> $f$ は $1$ の近傍で正則で、$1$ での零点の位数を $m\ge0$ とする。$m=0$ は $f(1)\ne0$ の場合とする。このとき

$$
\lim_{s\to1}\frac{f(s)}{(s-1)^m}
=\frac{f^{(m)}(1)}{m!}\ne0.
$$

<!-- formal-statement-end -->

中心での展開を最初に零でない次数から書き始めれば、残る高次項は極限で消えます。

<!-- proof-start -->
### 証明

正則性により、ある半径 $\rho>0$ で

$$
f(1+u)=\sum_{k=m}^{\infty}b_ku^k,\qquad
b_k=\frac{f^{(k)}(1)}{k!},\quad b_m\ne0
$$

です。$0<|u|<\rho$ で $u^m$ を除くと

$$
u^{-m}f(1+u)=b_m+u\sum_{j=0}^{\infty}b_{m+1+j}u^j.
$$

右端の級数は $|u|<\rho$ で正則なので $u=0$ で連続かつ近傍で有界です。よって第二項は零へ収束し、極限は $b_m$ です。
<!-- proof-end -->

例えば $f(1+u)=3u^2+5u^3$ なら $m=2$、$f''(1)=6$、先頭係数は $6/2!=3$ です。

<a id="ref-bsd1-weak"></a>

### 弱BSD予想（階数の主張）

すべての楕円曲線 $E/\mathbb Q$ について

$$
\operatorname{ord}_{s=1}L(E,s)=r
$$

が成立する、という主張です。左辺は有限体の点数から構成した解析関数の零点、右辺は有理点群の自由部分の階数であり、両者の一致は定義からは従いません。Clay Mathematics Instituteの[公式問題記述（Wiles）](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)がこの階数の主張を説明しています。本講では予想を証明済みの入力として使いません。

## 3. 精密式に現れる五つの算術因子

階数の一致が分かったとしても、Taylor先頭係数の数値までは決まりません。自由部分の大きさ、実数上の幾何、各素数での還元、局所と大域の差、有限位数点の五つの情報を組み合わせます。

### 3.1 実周期：全実点を測る

[局所最小整モデル](../../EC/EC9/index.md#def-ec9-minimal-model)の概念を全素数で同時に満たす整数係数Weierstrass方程式を取ります。有理数体上でそのような大域最小モデルが存在する事実はここでは外部入力とします（Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter IV）。方程式を

$$
y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6
$$

とします。微分 $\omega=dx/(2y+a_1x+a_3)$ は分母が零の点でも別の局所座標で延長され、曲線上で零を持たない不変微分です。大域最小モデルから得るこの微分が符号を除いてNéron微分です。実点全体にわたりその絶対値を積分します。微分の延長とモデル変更の規格化はBSD7で扱います。

<a id="def-bsd1-real-period"></a>

<!-- formal-statement-start -->
> **定義（BSDの実周期）**
> $E/\mathbb Q$ を楕円曲線とし、大域最小WeierstrassモデルのNéron微分を $\omega_E$ とする。精密BSD式で用いる実周期は

$$
\Omega_E=\int_{E(\mathbb R)}|\omega_E|
$$

> である。積分領域は実点群全体とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd1-real-period -->
**定義の確認**。 $E:y^2=x^3-x$ は判別式 $64=2^6$ を持ちます。各素数で判別式の指数は12未満なので、許容変換による指数の12単位の減少は非負性に反します（[局所最小整モデル](../../EC/EC9/index.md#def-ec9-minimal-model)）。したがってこの整数式は大域最小です。微分は $dx/(2y)$。実点の $x$ の範囲は $[-1,0]$ と $[1,\infty)$ で、後者には無限遠点も加わります。上下の枝で $|y|=\sqrt{x^3-x}$ なので、両枝の積分を足すと

$$
\Omega_E=
\int_{-1}^{0}\frac{dx}{\sqrt{x^3-x}}
+\int_{1}^{\infty}\frac{dx}{\sqrt{x^3-x}}.
$$

端点の単根近くでは被積分関数は距離の $-1/2$ 乗程度、無限遠では $x^{-3/2}$ 程度なので、両積分は有限で正です。片方だけでは全実点の周期を測れません。
<!-- definition-example-end -->

### 3.2 レギュレータ：自由部分を測る

[正規高さ](../../EC/EC5/index.md#def-ec5-canonical-height)はEC5で $2\widehat h(P)=h_x(P)+O_E(1)$ となる規格化でした。BSD式の高さはその2倍 $H(P)=2\widehat h(P)$ を使います。一般の $E/\mathbb Q$ も短Weierstrass表示を選んで測れます（座標変更で有理数の対数的高さの差は有界で、極限では消えます）。高さの二次性、偏極による双線形性、自由部分上の正定値性は証明済みの性質です（Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., VIII.9）。本講ではこれらを引用し、代表元や基底に依存しないことを含めてBSD2で証明します。

<a id="def-bsd1-regulator"></a>

<!-- formal-statement-start -->
> **定義（BSDのレギュレータ）**
> $E/\mathbb Q$ の有限位数部分群を $T=E(\mathbb Q)_{\mathrm{tors}}$ とし、自由部分 $E(\mathbb Q)/T$ の整数基底を $P_1,\ldots,P_r$ とし、各点を有理点で代表させる。$H=2\widehat h$ として高さのペアリングを

$$
B(P,Q)=\frac{H(P+Q)-H(P)-H(Q)}2
$$

> とする。レギュレータは高さ行列の行列式

$$
R_E=\det(B(P_i,P_j))_{1\le i,j\le r}
$$

> であり、$r=0$ の場合は空行列式 $R_E=1$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd1-regulator -->
**定義の確認**。 $y^2=x^3-x$ は第1節のとおり自由部分が零なので基底は空集合、$R_E=1$ です。階数1で生成元 $P$ の高さが $\widehat h(P)=h>0$ であれば、[正規高さの倍加則](../../EC/EC5/index.md#thm-ec5-canonical-height)より $H(2P)=4H(P)$ なので

$$
B(P,P)=\frac{4H(P)-2H(P)}2=H(P)=2h.
$$

ゆえに $R_E=2h$。この数値の計算は高さ $h$ を既知とした条件付きの確認です。
<!-- definition-example-end -->

EC5の高さそのものを同じ偏極式に入れると行列の各要素が半分になり、階数 $r$ では行列式が $2^{-r}$ 倍になります。規約を混ぜてはいけません。[LMFDBの高さ規約](https://www.lmfdb.org/knowledge/show/ec.canonical_height)と[SageMathの点の高さの説明](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_point.html)も参照してください。

### 3.3 Tamagawa数：悪い還元で失う情報

素数 $p$ に対し $\mathbb Q_p$ は $p$ 進完備化、$\mathbb F_p$ は剰余体です。局所最小整モデルで $p$ 進点を還元すると、悪い還元では特異点へ移る点が生じます。非特異点へ還元される部分群を $E_0(\mathbb Q_p)$ とします。この部分群性と有限指数性は局所モデル理論の事実です（Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., VII.2, VII.6）。BSD4–5でモデルと成分の構造を学び直します。

<a id="def-bsd1-tamagawa"></a>

<!-- formal-statement-start -->
> **定義（局所Tamagawa数）**
> 楕円曲線 $E/\mathbb Q$ と素数 $p$ に対し、局所最小整モデルの非特異点に還元される部分群を $E_0(\mathbb Q_p)$ とする。

$$
c_p=[E(\mathbb Q_p):E_0(\mathbb Q_p)]
$$

> を局所Tamagawa数とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd1-tamagawa -->
**定義の確認**。 $y^2=x^3-x$ は $p=3$ で判別式 $64$ が単元なので[良い還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion)により還元曲線の全点が非特異です。したがって $E_0(\mathbb Q_3)=E(\mathbb Q_3)$、商は一元で $c_3=1$。同じ理由で奇素数ではすべて1です。$p=2$ の指数はこの判定だけからは求まりません。
<!-- definition-example-end -->

良い還元の素数で常に $c_p=1$ となり、悪い還元の素数は整数判別式の素因数に限られるので、積 $\prod_p c_p$ は有限個の1以外の因子の積です。導手の指数とも有限体上の点数とも異なる量です。

### 3.4 Tate–Shafarevich群：局所から大域への障害

[IWA18のTate–Shafarevich群](../../IWA/IWA18/index.md#def-iwa18-elliptic-selmer) $\operatorname{Sha}(E/\mathbb Q)$ は、すべての完備化 $\mathbb Q_v$（実数も含む）への制限で零となる $E$ の大域1次Galoisコホモロジー類の群です。局所では零でも大域で零とは限らないことを記録します。群が有限ならその位数を $S_E$ とします。零群の位数は0ではなく1です。

[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact)を $n=2$ に適用すると

$$
0\to E(\mathbb Q)/2E(\mathbb Q)
\to\operatorname{Sel}_2(E/\mathbb Q)
\to\operatorname{Sha}(E/\mathbb Q)[2]\to0.
$$

ここで[完全列の定義](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-exact)によれば、各中間群で直前の写像の像が直後の写像の核に一致します。例えば $E(\mathbb Q)/2E(\mathbb Q)$ が4元でSelmer群が8元と判明した場合、完全性から2-torsion部分 $\operatorname{Sha}[2]$ は2元です。ただしこれは完全列の数え上げを説明する条件付きの例であり、特定曲線でこの数値が実現するとは主張しません。有限係数の情報は群全体の有限性や位数を決めません。BSD9–10で計算と有限性の区別を掘り下げます。

### 3.5 有理有限位数点

[有理torsion部分群](../../EC/EC5/index.md#def-ec5-rational-torsion)の位数 $t$ は精密式の分母に二乗で現れます。第1節の曲線なら $t=4$ なので $t^2=16$ です。自由部分のrankとこの有限群の位数は別々に扱います。

## 4. 精密BSD予想と読み方

<a id="ref-bsd1-refined"></a>

精密BSD予想は、階数の一致に加え、$\operatorname{Sha}(E/\mathbb Q)$ の有限性と、次の等式を主張します。

$$
\lim_{s\to1}\frac{L(E,s)}{(s-1)^r}
=\frac{\Omega_E R_E\,\#\operatorname{Sha}(E/\mathbb Q)
\prod_p c_p}{t^2}.
$$

右辺の各因子は正なので、有限性を含むこの極限式は弱BSDの階数一致も含意します。左辺は完成L関数ではなく $L(E,s)$ 自身です。[Taylor先頭係数の取り出し](#prop-bsd1-leading-coefficient)によって階数の一致を仮定すれば左辺は $L^{(r)}(E,1)/r!$ です。

階数0なら $R_E=1$ で $L(E,1)=\Omega_E S_E\prod_p c_p/t^2$、階数1なら $L'(E,1)=\Omega_E R_E S_E\prod_p c_p/t^2$ です。階数2では左辺が $L''(E,1)/2$ になります。ここでの等式はすべて精密予想の主張であり、階数が0または1というだけで全因子を含む精密式が自動的に証明されるわけではありません。解析的階数0・1の場合の階数一致とSha有限性はBSD19で、精密式の既知の範囲はBSD20で扱います。

<a id="prop-bsd1-nonzero-limit"></a>

<!-- formal-statement-start -->
> **命題（非零の規格化極限と零点次数）**
> $f$ は $1$ の近傍で正則で恒等的には零でないとする。整数 $r\ge0$ に対して $f(s)/(s-1)^r$ が $s\to1$ で有限の非零極限を持つなら、$f$ の $1$ での零点の位数は $r$ である。
<!-- formal-statement-end -->

有限の非零極限は次数がちょうど一致する場合だけです。

<!-- proof-start -->
### 証明

零点の位数を $m$ とする。[Taylor先頭係数の取り出し](#prop-bsd1-leading-coefficient)の展開を使うと、$u=s-1$ に対して

$$
\frac{f(1+u)}{u^r}=u^{m-r}(b_m+u g(u))
$$

と書け、$g$ は $u=0$ の近傍で正則、$b_m\ne0$ です。$m>r$ なら極限は零です。$m<r$ なら十分小さい $u$ で $|b_m+ug(u)|\ge |b_m|/2$ なので絶対値は $|u|^{m-r}|b_m|/2$ 以上となって発散します。有限かつ非零という仮定から残るのは $m=r$ だけです。
<!-- proof-end -->

したがって精密式を有限の正の右辺との等式として証明できれば、階数の予想も同時に従います。逆方向では零点次数だけから係数の値は分からず、例えば $u^2$ と $3u^2$ は同じ次数を持ちます。

## 5. 演習：各因子と次数を混同しない

### A1. 先頭係数と微分

$f(1+u)=7u^3-2u^4$ の零点次数と先頭係数、$f'''(1)$ を求めよ。

- Level: A
- ID: BSD1-A1

<!-- solution-start -->
### 詳細解答

定数、一次、二次の係数は0、三次係数は7なので次数は3です。[Taylor先頭係数の取り出し](#prop-bsd1-leading-coefficient)から

$$
\lim_{u\to0}u^{-3}f(1+u)=\lim_{u\to0}(7-2u)=7,
\qquad f'''(1)=3!\cdot7=42.
$$
<!-- solution-end -->

### A2. 有理点群と空行列式

$E(\mathbb Q)\simeq(\mathbb Z/2\mathbb Z)^2$ と分かっている曲線について $r,t,R_E,t^2$ を求めよ。

- Level: A
- ID: BSD1-A2

<!-- solution-start -->
### 詳細解答

群全体が有限で、自由部分は零なので $r=0$。二つの2元群の直積は4元だから $t=4$。[BSDのレギュレータ](#def-bsd1-regulator)の行列は $0\times0$ で $R_E=1$ です。分母は $t^2=16$ となります。
<!-- solution-end -->

### A3. 良い還元の素数

$E:y^2=x^3-x$ の $p=5$ における $c_5$ を求めよ。判別式は64とする。

- Level: A
- ID: BSD1-A3

<!-- solution-start -->
### 詳細解答

$64\equiv4\pmod5$ なので[良い還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion)を適用できます。全ての還元点は非特異なので $E_0(\mathbb Q_5)=E(\mathbb Q_5)$。[局所Tamagawa数](#def-bsd1-tamagawa)はこの部分群の指数、すなわち1です。
<!-- solution-end -->

### A4. 高さの規格化

階数1の自由部分の基底 $P$ についてEC5の正規高さが $3/20$ と与えられたとする。BSDレギュレータを求めよ。

- Level: A
- ID: BSD1-A4

<!-- solution-start -->
### 詳細解答

$H(P)=2\widehat h(P)=3/10$。[正規高さの倍加則](../../EC/EC5/index.md#thm-ec5-canonical-height)から $H(2P)=4(3/10)=6/5$。よって[BSDのレギュレータ](#def-bsd1-regulator)の唯一の行列要素は

$$
\frac{6/5-3/10-3/10}{2}=\frac{3}{10}.
$$

従って $R_E=3/10$。ここでは基底と高さを与えられたものとして扱っています。
<!-- solution-end -->

### B1. 実周期と二つの枝

$E:y^2=x^3-x$ の $x\ge1$ の部分に無限遠点を加えた成分で、$|\omega_E|$ の積分が有限であることを示せ。

- Level: B
- ID: BSD1-B1

<!-- solution-start -->
### 詳細解答

[実周期の定義](#def-bsd1-real-period)で $\omega_E=dx/(2y)$。$x>1$ で $y=\pm\sqrt{x(x-1)(x+1)}$ の二枝があるので合計は

$$
I=\int_1^\infty\frac{dx}{\sqrt{x(x-1)(x+1)}}.
$$

$1<x\le2$ では $x(x+1)\ge2$ だから被積分関数は $1/\sqrt{2(x-1)}$ 以下です。その積分は $\sqrt2$。$x\ge2$ では $x-1\ge x/2$、$x+1\ge x$ なので被積分関数は $\sqrt2 x^{-3/2}$ 以下です。この上界の積分は

$$
\int_2^\infty\sqrt2 x^{-3/2}\,dx
=2\sqrt2/\sqrt2=2.
$$

ゆえに $0<I\le\sqrt2+2<\infty$。この値はもう一つの成分の寄与を含まず、全実周期とは異なります。
<!-- solution-end -->

### B2. Selmer完全列の数え上げ

$E(\mathbb Q)\simeq\mathbb Z^2\oplus\mathbb Z/4\mathbb Z$ と $\#\operatorname{Sel}_2(E/\mathbb Q)=32$ が与えられたとする。$\#\operatorname{Sha}[2]$ を求め、Sha全体の位数が決まるか答えよ。

- Level: B
- ID: BSD1-B2

<!-- solution-start -->
### 詳細解答

自由部分の2倍商は $(\mathbb Z/2\mathbb Z)^2$。有限部分の2倍像は $\{0,2\}$ なのでその商は2元です。従って $\#(E(\mathbb Q)/2E(\mathbb Q))=4\cdot2=8$。

[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact)で右への全射の核がこの8元の群なので、各ファイバーは8元です。よって $\#\operatorname{Sha}[2]=32/8=4$。これは2で消える元の個数だけであり、高い2べき位数の元や奇素数成分を数えていないため、全体の位数・有限性はこれだけで決まりません。
<!-- solution-end -->

### B3. 階数2の高さ規約

階数2の自由部分の基底について、EC5の高さ $\widehat h$ を偏極した行列が

$$
M=\begin{pmatrix}3&1\\1&2\end{pmatrix}
$$

であるとする。BSD規約の行列とレギュレータを求めよ。正定値性も確認せよ。

- Level: B
- ID: BSD1-B3

<!-- solution-start -->
### 詳細解答

$H=2\widehat h$ の偏極も元の2倍なので、BSD規約では

$$
2M=\begin{pmatrix}6&2\\2&4\end{pmatrix}.
$$

任意の実数 $x,y$ に対して二次式は

$$
6x^2+4xy+4y^2
=6(x+y/3)^2+\frac{10}{3}y^2.
$$

$(x,y)\ne(0,0)$ では正なので正定値です。[BSDのレギュレータ](#def-bsd1-regulator)は $6\cdot4-2^2=20$。元の行列式 $3\cdot2-1=5$ の4倍となり、$2^r=4$ の変換を確認できます。
<!-- solution-end -->

### C1. 精密式の整合性を検査する

ある楕円曲線に対する仮想の入力データを $r=2,\Omega_E=3,R_E=5/2,t=3,\prod_p c_p=6$ とし、解析側で $L(1+u)=20u^2+O(u^3)$ が得られたとする。弱BSDの階数条件を確認し、精密BSDが成立すると仮定したときのShaの位数を求めよ。二階導関数をそのまま代入した場合の違いも示せ。

- Level: C
- ID: BSD1-C1

<!-- solution-start -->
### 詳細解答

最初の非零項の次数は2なので解析的rankは2。与えられた代数的rankも2であり、[弱BSD予想](#ref-bsd1-weak)の階数条件には合っています。

[Taylor先頭係数の取り出し](#prop-bsd1-leading-coefficient)によって中心での規格化極限は20で、$L''(1)=40$ です。$S=\#\operatorname{Sha}$ と置き、[精密BSD予想](#ref-bsd1-refined)の成立を仮定すると

$$
20=\frac{3\cdot(5/2)\cdot S\cdot6}{3^2}
=\frac{45S}{9}=5S.
$$

したがって $S=4$ です。誤って $L''(1)=40$ を使うと $40=5S$ から $S=8$ となり、階乗を落とした結果は正しい値の2倍です。これは仮想データについての条件付き推論です。実際の曲線で精密予想やSha有限性を証明したことにはなりません。
<!-- solution-end -->

## 6. 次章への接続

精密BSDの式を読むことができるようになりました。次は自由部分を測る高さ行列について、二次性、偏極、整数基底を変えても行列式が不変である理由を順に証明します。実周期の規格化、悪い還元での指数、局所条件の障害はそれぞれBSD4–10へ進んでから計算します。

## 参考文献

- Andrew Wiles, [The Birch and Swinnerton-Dyer Conjecture](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/), CMI公式問題記述。
- Joseph H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Chapters VII–VIII（局所還元と高さ）。
- Joseph H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter IV（Néronモデル）。
- [LMFDB: Canonical height](https://www.lmfdb.org/knowledge/show/ec.canonical_height), [Regulator](https://www.lmfdb.org/knowledge/show/ec.q.regulator)（高さの規格化）。
