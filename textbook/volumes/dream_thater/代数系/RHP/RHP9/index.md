# RHP9 高さ2の形式群と局所消失

## 1. 係数の分母をどこで回収するのか

[RHP8](../RHP8/index.md) では特定のレムニスケートの微分値を調べた。一般の複素乗法（CM）を持つ楕円曲線では、同じ係数公式を期待することはできない。そこで原点近傍の加法を形式級数として取り出し、変数を適切な大きさに変える。さらに、整係数化を妨げる指数部を特定し、方向を選んでそれを消す。

本講では奇素数 $p$ が虚二次体 $K$ で惰性である場合を主に扱う。$q=p^2$ とする。[RHP6のFrobeniusの偶奇](../RHP6/index.md#prop-rhp6-frobenius-parity) により、剰余体 $\mathbb F_q$ 上では $a\mapsto a^p$ が複素共役に対応する。

[p進付値](../../ANF/ANF9/index.md#def-anf9-p-adic-valuation) は $v(p)=1$ に規格化し、$v(0)=+\infty$ とする。必要に応じて $\mathbb Q_p$ の代数拡大を含む付値体 $C$ に移る。その付値環を
$$
\mathcal O=\{a\in C:v(a)\ge0\}
$$
とする。$\bmod p$ は $p\mathcal O$ を法とする合同であり、分岐拡大では極大イデアルを法とする合同とは異なる。

以下の付値体では、有理数上の付値を延長し、積では付値を足し、和では最小値以上になるという性質を用いる（[数体の局所体](../../ANF/ANF9/index.md#prop-anf9-number-field-completion)）。$\mathcal O$ の単元とは逆元も $\mathcal O$ に属する元であり、$v(a^{-1})=-v(a)$ から $v(a)=0$ と同値である。$p\mathcal O$ に属することは $v(a)\ge1$ と同値である。

以下の級数は形式級数であり、変数について解析的収束を仮定しない。$R[[X,Y]]$ は係数を環 $R$ に持つ二変数形式級数の環とし、$[z^n]f=f_n$ は $z^n$ の係数、$[f]_n$ は全次数 $n$ の項の和とする。定数項が零の級数への代入、指数、定数項1の級数の対数は標数零の係数体上で各次数の有限和として定める。プライムは関数の引数による微分を表す。例えば $g'(z)=dg/dz$、$g''(z)=d^2g/dz^2$ であり、形式級数では $d(z^n)/dz=nz^{n-1}$ を項ごとに適用する。

## 2. 加法の形式級数と高さ

[複素一様化による群同型](../../EC/EC3/index.md#thm-ec3-group-uniformization) のように、楕円曲線には加法がある。単位元を座標0とする局所座標を選ぶと、座標 $X,Y$ の二点の和の座標を $F(X,Y)$ と書ける。加法の結合律などを級数の恒等式として取り出すと、曲線を離れても扱える代数的な対象になる。特に $[p]_F$ は同一点を $p$ 回足す写像であり、その剰余体への還元（係数を剰余体へ移すこと）の最初の非零次数で高さを測る。局所環は唯一の極大イデアルを持つ環で、そのイデアルによる商体を剰余体と呼ぶ。具体例は [p進整数環](../../ANF/ANF9/index.md#def-anf9-p-adic-integers) と [その単元・剰余体](../../ANF/ANF9/index.md#prop-anf9-dvr-structure) である。

<a id="def-rhp9-formal-height"></a>

<!-- formal-statement-start -->
> **定義（一変数形式群の高さ）**
> 可換環 $R$ 上の一変数可換形式群則とは、$F\in R[[X,Y]]$ で
$$
F(X,0)=X,\quad F(0,Y)=Y,\quad F(X,Y)=F(Y,X),
$$
$$
F(F(X,Y),Z)=F(X,F(Y,Z))
$$
> を満たすものをいう。$[1]_F(X)=X$、$[n+1]_F(X)=F([n]_F(X),X)$ とする。$R$ が $\mathbb Z_p$ のように剰余体 $k$ の標数が $p$ である局所環で、剰余体上の $[p]_F$ の最初の非零項が $aX^{p^h}$（$a\ne0$）なら高さを $h$ と呼ぶ。剰余体上の $[p]_F$ が零なら高さは無限大とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp9-formal-height -->
**定義の確認**。 $\mathbb Z_p$ 上の $F=X+Y+XY$ では $1+F(X,Y)=(1+X)(1+Y)$ である。$F(X,0)=X$、$F(0,Y)=Y$ で、積の交換律から $F(X,Y)=F(Y,X)$ となる。また

$$
1+F(F(X,Y),Z)=(1+X)(1+Y)(1+Z)
=1+F(X,F(Y,Z)).
$$

両辺から1を引けば結合律も成立する。$1+[1]_F(X)=1+X$ から始め、$1+[n+1]_F(X)=(1+[n]_F(X))(1+X)$ なので帰納的に $1+[n]_F(X)=(1+X)^n$ となる。剰余体 $\mathbb F_p$ では中間の二項係数が消えるため $[p]_F(X)=X^p$ に還元され、最初の非零次数が $p^1$ なので高さ1である。一方 $F=X+Y$ は和の単位元・交換律・結合律を満たすが $[p]_F=pX$ の還元が零なので高さは無限大となる。
<!-- definition-example-end -->

高さ2のモデルでは、対数によって形式群の加法を通常の加法へ移す。ここで対数とは通常の加法に移す形式級数 $L$ のことであり、$L^{-1}$ は逆数ではなく合成逆を表す。不分岐二次拡大は $\mathbb Q_p$ の二次拡大で、整数環の極大イデアルが $pR$、剰余体が $\mathbb F_{p^2}$ となる場合を指す。自己準同型は $F$ による加法を保つ写像である。この対数には $p^2$ の冪ごとに $p$ の分母が一つ増えるという特徴がある。

<a id="thm-rhp9-lt-model"></a>

<!-- formal-statement-start -->
> **定理（高さ2の対数モデル）**
> $p$ を奇素数、$q=p^2$ とし、$L(X)=\sum_{j\ge0}p^{-j}X^{q^j}$ とする。
$$
F(X,Y)=L^{-1}(L(X)+L(Y))
$$
> は $\mathbb Z_p$ 上の一変数可換形式群則であり、$[p]_F(X)\equiv X^q\pmod p$ である。特に高さは2である。剰余体が $\mathbb F_q$ である不分岐二次拡大の整数環 $R$ 上では $[a](X)=L^{-1}(aL(X))$ は $a\in R$ に対して整係数の自己準同型となる。
<!-- formal-statement-end -->

### 証明の見取り図

逆級数は最初は $\mathbb Q_p$ 上で作る。$L(X)-p^{-1}L(X^q)=X$ により、分母があるにもかかわらず次数ごとに整係数性が伝播する。

<!-- proof-start -->
### 証明

$L'(0)=1$ なので合成逆が存在する。実際、$L(M(X))=X$ において $M=X+\cdots$ の各次数の未知係数は $L$ の線形項から係数1で現れるため順に決まる。以下の $R$ は $\mathbb Z_p$ または定理にある不分岐二次拡大の整数環とする。定数項零の二級数 $U,V$ が整係数で $U-V=p^sD$（$s\ge1$、$D$ は整係数）とする。二項展開すると

$$
U^p-V^p=\sum_{k=1}^{p}\binom pk V^{p-k}p^{sk}D^k.
$$

$1\le k<p$ では二項係数は $p$ の倍数で $sk+1\ge s+1$、$k=p$ でも $sp\ge s+1$ である。従って $p$ 乗するたびに差の $p$ の指数が少なくとも1増える。$U\equiv V\pmod p$ から $2j$ 回繰り返すと $U^{q^j}-V^{q^j}\in p^{2j+1}R[[X,Y]]$ となる。$p^{-j}$ を掛けても $p^{j+1}$ の倍数なので、各次数の有限和を取って $L(U)-L(V)\in pR[[X,Y]]$ を得る。

$S=L(X)+L(Y)$ とし、$F=L^{-1}(S)$ と置く。$F$ の次数 $n$ 未満の切断 $V$ が整係数であると仮定する。$n\ge2$ とする。$F$ の線形項は $X+Y$ である。$F^q$ と $V^q$ の差は次数 $n+q-1$ 以上なので、
$$
[F]_n=[S]_n-p^{-1}[L(V^q)]_n
$$
となる。ここで $[\,]_n$ は全次数 $n$ の斉次部分である。剰余体が $\mathbb F_p$ または $\mathbb F_q$ なので係数 $u$ に対し $u^q=u$ が成り立ち、標数 $p$ での $q$ 乗の加法性と合わせて $V^q\equiv V(X^q,Y^q)\pmod p$ となる。したがって、先ほどの差の評価と次数の比較を用いると
$$
[L(V^q)]_n\equiv [L(F(X^q,Y^q))]_n
=[S(X^q,Y^q)]_n\pmod{pR[X,Y]}.
$$
$S-p^{-1}S(X^q,Y^q)=X+Y$ なので $[F]_n$ は整係数である。帰納法で $F$ 全体が整係数となる。$L$ を作用させれば単位元・交換律・結合律の両辺が一致し、$L^{-1}$ を作用させて元の恒等式を得る。

$P=[p]_F$ と置くと $L(P)=pL(X)$、従って $L(P)-L(X^q)=pX$ である。$P$ と $X^q$ の次数 $n$ 未満の切断が法 $p$ で一致すると仮定する。$j\ge1$ の項 $p^{-j}(P^{q^j}-(X^q)^{q^j})$ の次数 $n$ 係数は切断だけで決まり、上の冪の差の評価により $pR$ に入る。したがって線形項 $j=0$ の寄与 $[X^n](P-X^q)$ も $pR$ に入る。$n=1$ から帰納して結論を得る。

最後に $S=aL(X)$ と置く。不分岐二次拡大の整数環では $u^q\equiv u\pmod p$ が全ての係数 $u\in R$ に成立する。上の切断の議論を一変数で適用でき、$S-p^{-1}S(X^q)=aX$ より $[a]$ は整係数となる。$L([a](F(X,Y)))=a(L(X)+L(Y))=L(F([a](X),[a](Y)))$ なので自己準同型である。
<!-- proof-end -->

$p=3$ の場合、全次数9までを比較すると
$$
F(X,Y)=X+Y-\frac{(X+Y)^9-X^9-Y^9}{3}
+\text{全次数10以上の項}.
$$
例えば $X^3Y^6$ の係数は $-\binom93/3=-28$ である。対数に分母があることと形式群則が整係数であることは矛盾しない。

## 3. 実際のCM曲線で何を規格化するか

前節は一つのモデルであって、任意の曲線がこの座標を持つことを証明したわけではない。次は複素側の曲線と局所側の座標を結び付ける準備である。

[格子表示における複素乗法](../../EC/EC3/index.md#def-ec3-complex-multiplication) をもつ格子 $\Lambda\subset\mathbb C$ を考える。古典的Weierstrassのシグマ関数 $\sigma_\Lambda$ は奇関数で、原点で $\sigma_\Lambda'(0)=1$、零点は格子点に限られる。ゼータ関数を $\zeta_\Lambda=\sigma_\Lambda'/\sigma_\Lambda$ とすると $\zeta_\Lambda'=-\wp_\Lambda$ である。ここでの $\wp_\Lambda$ は [Weierstrassの楕円関数](../../../解析系/CA/CA9/index.md#def-ca9-weierstrass-p) である。

古典的準周期公式を入力とする。正の向きの格子基底 $\omega_1,\omega_2$ と面積 $A=\operatorname{Im}(\bar\omega_1\omega_2)>0$ について、$\zeta_\Lambda(z+\omega)-\zeta_\Lambda(z)=\eta(\omega)$、$\eta(\omega_1)\omega_2-\eta(\omega_2)\omega_1=2\pi i$ である。$\eta$ は格子上加法的なので、実基底 $\omega_1,\omega_2$ に対し $\eta(u\omega_1+v\omega_2)=u\eta(\omega_1)+v\eta(\omega_2)$（$u,v\in\mathbb R$）と実線形に延長できる。共役を $\bar w$ と書く。実線形写像は $w$ と $\bar w$ の線形結合 $\eta(w)=s_2w+b\bar w$ で表せる。実際、$w=x+iy$ と書けば $\eta(w)=x\eta(1)+y\eta(i)$ であり、$x=(w+\bar w)/2$、$y=(w-\bar w)/(2i)$ を代入すればよい。Legendre関係に代入すると
$$
2\pi i=b(\bar\omega_1\omega_2-\bar\omega_2\omega_1)=2iAb,
$$
よって $b=\pi/A$ となる。準周期の正則な二次項 $s_2$ を指数で取り除く。二分点とは商 $\mathbb C/\Lambda$ で2倍すると零になる非零点であり、その代表元 $t$ は $2t\in\Lambda,\ t\notin\Lambda$ を満たす。これによってシグマ関数を零点ではない位置で規格化できる。

<a id="def-rhp9-reduced-sigma"></a>

<!-- formal-statement-start -->
> **定義（二分点で規格化したCMシグマ関数）**
> CM格子 $\Lambda$ の面積を $A$、上で定めた準周期係数を $s_2$ とし、$2t\in\Lambda,\ t\notin\Lambda$ を満たす二分点 $t$ を選ぶ。$\theta_0(z)=\sigma_\Lambda(z)\exp(-s_2z^2/2)$ と置き、
$$
\theta(z)=\frac{\theta_0(z+t)}{\theta_0(t)}
             \exp(-\pi\bar t z/A)
$$
> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp9-reduced-sigma -->
**定義の確認**。 正方格子 $\Lambda=\mathbb Z+i\mathbb Z$ で $t=1/2$ なら $2t=1$ は格子点だが $t$ は格子点ではない。従って $\theta_0(t)\ne0$ で定義でき、$\theta(0)=1$ である。一般に $\theta_0(w+\omega)=\chi(\omega)\exp((\pi/A)\bar\omega(w+\omega/2))\theta_0(w)$ で、$\chi(\omega)$ は $\omega\in2\Lambda$ なら1、それ以外なら $-1$ である。$2t\notin2\Lambda$ より $\theta_0(z-t)=-\exp(-2\pi\bar t z/A)\theta_0(z+t)$。$\theta_0$ の奇性を使えば $\theta(-z)=\theta(z)$ も確認できる。
<!-- definition-example-end -->

$\theta(0)=1$ なので原点近くで対数の枝を $\log\theta(0)=0$ と選び、$g=-\log\theta$ と置く。$g(0)=0$ である。定義の積を対数微分すると、$t$ は固定して $z$ で微分するから

$$
g'(z)=-\frac{\theta'(z)}{\theta(z)}
=-\zeta_\Lambda(z+t)+s_2(z+t)+\frac{\pi\bar t}{A}.
$$

もう一度 $z$ で微分し、$\zeta_\Lambda'=-\wp_\Lambda$ を用いると一次の補正指数は消え、
$$
g''(z)=\wp_\Lambda(z+t)+s_2,\qquad
g''(z)-g''(0)=x(z):=\wp_\Lambda(z+t)-\wp_\Lambda(t).
$$
これは複素側の恒等式である。$p$ 進側へ移すときは係数体と埋め込みを指定する必要がある。複素側の恒等式を係数体の埋め込みで移す場合は形式微分も係数ごとに移る。単に複素数として収束することから $p$ 進整係数性は従わない。

以下では固定版の可読Lean証明で扱うCM格子の局所入力を明示して議論する。そこでは $K=\mathbb Q(\sqrt{-d})$、$d$ は $7\bmod 8$ の素数、$t$ は指定された二分点で、$\wp''(t)=2$ に規格化される。

以下では格子の添字を省略し、$a_1$ は $a_1^2=12\wp(t)$ を満たす定数として選び、$y=(\wp'(z+t)-a_1x)/2$ とする。

二分点は [半周期における $\wp'$ の零点](../../../解析系/CA/CA9/index.md#thm-ca9-half-period-critical-points) なので $\wp'(t)=0$ である。従って $x(0)=x'(0)=0$、規格化から $x''(0)=2$ であり、$y(0)=0$、

$$
y'(0)=\frac{\wp''(t)-a_1x'(0)}2=1
$$

となる。$y$ を局所パラメータとして使えるのは原点で値0、一次係数1を持ち、合成逆が存在するためである。[Weierstrassの微分方程式](../../../解析系/CA/CA9/index.md#thm-ca9-weierstrass-differential-equation) の右辺を $P(u)=4u^3-g_2u-g_3$ と置く。$e=\wp(t)$ とすれば $P(e)=\wp'(t)^2=0$ であり、[二階微分の表示](../../../解析系/CA/CA9/index.md#cor-ca9-second-derivative) より $12e^2-g_2=2\wp''(t)=4$ である。$\wp(z+t)=e+x$ を代入して

$$
\wp'(z+t)^2=P(e+x)
=P(e)+(12e^2-g_2)x+12ex^2+4x^3
=4x+12ex^2+4x^3.
$$

ここで $\wp'(z+t)=2y+a_1x$ だから
$$
(2y+a_1x)^2=4x^3+a_1^2x^2+4x,\quad
y^2+a_1xy=x^3+x.
$$
局所パラメータ $y$ の整係数級数環と同じ環を生成する $T=z+\cdots$ を選ぶ。これは高さ2のモデル $L$ を無条件に実曲線の対数だと置いたものではない。必要な座標の存在とCMシグマ関数固有の合同は後述の入力として区別する。

## 4. 尺度を選び直す

対数の係数に分母が現れるため、元の変数のままでは整係数性を期待できない。そこで変数を縮める量を決め、微分で得る階乗の付値からその縮小の費用を差し引く。二つの数を区別すると、後で微分次数に比例する利得を計算できる。

<a id="def-rhp9-local-scale"></a>

<!-- formal-statement-start -->
> **定義（惰性素数の局所尺度と利得）**
> $v(p)=1$ に規格化した $p$ 進付値体において、奇素数 $p$ に対し
$$
\rho_p=\frac1{p^2-1},\qquad
\gamma_p=\frac1{p-1}-\rho_p=\frac p{p^2-1}.
$$
> $v(\varpi)=\rho_p$ を満たす非零の尺度 $\varpi$ を取り、$c_\varpi=\varpi^{p+1}/p$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp9-local-scale -->
**定義の確認**。 $p=5$ のとき $\rho_5=1/24,\ \gamma_5=5/24$ であり、$\varpi^{24}=5$ の根を含む拡大を取れば $24v(\varpi)=1$。$v(c_\varpi)=6/24-1=-3/4$ である。尺度と利得は異なる数である。
<!-- definition-example-end -->

局所パラメータの $p$ 倍写像は、線形の部分と最初の単元係数をもつ非線形の部分からできている。両者が同じ付値を持つように尺度を選ぶ。

<a id="thm-rhp9-scaled-parameter"></a>

<!-- formal-statement-start -->
> **命題（形式座標の拡大と整係数化）**
> $p$ を奇素数、$C$ を $v(p)=1$ の $p$ 進付値体、$\mathcal O$ をその付値環とする。$q=p^2$、$T(z)\in C[[z]]$ は定数項0、一次係数1とし、
$$
T(pz)=G(T(z)),\qquad
G(U)=pU+b_1U^q+\sum_{k\ge2}b_kU^{1+k(q-1)}
$$
> が成立すると仮定する。$b_k\in\mathcal O$、$b_1$ は単元とする。$\varpi^{q-1}=-p/b_1$ の根を含む拡大で $Y(z)=T(\varpi z)/\varpi$ と置くと、
$$
Y\in\mathcal O[[z]],\qquad Y-Y^q\equiv z\pmod p,\qquad
Y(z)\equiv\sum_{j\ge0}z^{q^j}\pmod p.
$$
<!-- formal-statement-end -->

### 証明の見取り図

尺度で $q$ 次項を $-Y^q$ にし、それより高い項に $p$ の因子を残す。各次数で未知の係数に掛かる数は単元になる。

<!-- proof-start -->
### 証明

$v(b_1)=0$ より $v(\varpi)=1/(q-1)$ となる。$T(p\varpi z)=G(T(\varpi z))$ に代入し $p\varpi$ で割ると
$$
\frac{Y(pz)}p=Y(z)-Y(z)^q+pE(Y(z)),
$$
$$
E(U)=\sum_{k\ge2}\frac{b_k\varpi^{k(q-1)}}{p^2}U^{1+k(q-1)}
\in\mathcal O[[U]].
$$
実際、$b_k\varpi^{k(q-1)}/p^2=b_k(-1/b_1)^k p^{k-2}$ は整係数である。$Y_0=0,\ Y_1=1$ とし、$Y_n=[z^n]Y$ と書く。$n\ge2$ では
$$
(p^{n-1}-1)Y_n=-[z^n]Y^q+p[z^n]E(Y).
$$
右辺は $Y_1,\ldots,Y_{n-1}$ のみの多項式であり、左の係数は付値零なので、帰納的に $Y_n\in\mathcal O$ となる。

$Y(pz)/p\equiv z\pmod p$ だから $Y-Y^q\equiv z$。法 $p$ の環の標数は $p$ であり $q$ 乗は環準同型なので、この合同を繰り返し代入すると
$$
Y\equiv z+z^q+\cdots+z^{q^{N-1}}+Y^{q^N}\pmod p.
$$
$Y^{q^N}$ の最低次数が $q^N$ であるから、固定次数ごとに $N$ を十分大きく取って結論を得る。
<!-- proof-end -->

この計算では高さ2だけでなく、$G$ の次数が $1\bmod(q-1)$ にそろっていることを使った。可読Lean版の形式パラメータはこの性質を持つように選ばれる。モデルを先に示したのは、この規格化の意味を理解するためである。

## 5. Frobeniusと奇数シフト

$\mu_{q-1}$ は $(q-1)$ 乗して1となる根全体の集合とする。$\zeta\in\mu_{q-1}$ なら $q^j\equiv1\pmod{q-1}$ から $L(\zeta X)=\zeta L(X)$ なので $[\zeta](X)=\zeta X$ となる。惰性素数では剰余体の共役が $a\mapsto a^p$ だから、共役を含む積の一方の指数を $p$ 倍したときに相手の成分と結び付く。$p^{2j}$ は元の埋め込み、$p^{2j+1}$ は共役側の埋め込みに戻る。

古い自然言語稿 §9 ではこの作用を二変数の対数型の組合せとして記述する。$L^*(X)=L(X^p)/p$ と置けば、その次数は $p^{2j+1}$ である。例えば
$$
\mathcal A(X,Y)=\sum_{0\le i\le j}
       \frac{X^{p^{2i}}Y^{p^{2j+1}}}{p^{i+j+1}}
$$
の各項は $a\in\mu_{q-1}$ に対して $\mathcal A(aX,Y)=\mathcal A(X,a^pY)$ を満たす。実際 $a^{p^{2i}}=a$、$(a^p)^{p^{2j+1}}=a$ である。ただしこの形式的な等式だけでは、任意のCMシグマ関数の対数がこの形に分類されることは証明していない。

ここでは可読Lean版に沿って、実際に必要な指数部の合同を、シグマ関数固有の入力から再構成する。形式級数 $f$ の $n$ 次係数を $f_n$ と書く。ここからは $T(\zeta z)=\zeta T(z)$ とし、[形式座標の拡大と整係数化](#thm-rhp9-scaled-parameter) の尺度を選んだとする。

<a id="thm-rhp9-odd-support"></a>

<!-- formal-statement-start -->
> **定理（Frobenius合同から奇数シフトへ）**
> 奇素数 $p$、$q=p^2$、$r=p+1$ とする。$C$ は $v(p)=1$ に規格化した $p$ 進付値体で原始 $(q-1)$ 乗根および前節の尺度 $\varpi$ を含むとする。$\mathcal O$ はその付値環とする。[形式座標の拡大と整係数化](#thm-rhp9-scaled-parameter) の仮定を満たす $T$ が、全ての $\zeta\in\mu_{q-1}$ について $T(\zeta z)=\zeta T(z)$ を満たすとする。$\theta\in1+zC[[z]]$、$g=-\log\theta$ に対し次を仮定する。
>
> (i) 全ての $\zeta^{q-1}=1$ について $\exp(\zeta^{-r}g(\zeta z)-g(z))\in1+T(z)\mathcal O[[T(z)]]$。
>
> (ii) $qg(z)-g(pz)=pH(T(z))$、$H\in\mathcal O[[U]]$。
>
> このとき $W,\Xi\in\mathcal O[[z]]$、$\Xi(0)=0$ と $\lambda\in\mathcal O$ が存在し
$$
\theta(\varpi z)=W(z)\exp(c_\varpi\Xi(z)),\qquad
\Xi(z)\equiv\lambda\sum_{\substack{e\ge1\\e\text{ 奇数}}}
 \sum_{j\ge0}(z^{p^e}z)^{p^j}\pmod p.
$$
> さらに $x\in C[[z]]$ が $g''-g''(0)=x$ かつ $v([z^{p-1}]x)=0$ を満たすなら $\lambda$ は単元である。
<!-- formal-statement-end -->

### 証明の見取り図

まず根の平均（根ごとの値に重みを付けて足し、根の個数で割る操作）で次数を一つの合同類へ絞り、残りを整係数の因子に吸収する。次にFrobenius合同を係数ごとに解く。最後に $Y^{p+1}$ の二つの因子から偶数指数と奇数指数を一つずつ選ぶ。

<!-- proof-start -->
### 証明

$N=q-1$ とし
$$
g^\flat(z)=\frac1N\sum_{\zeta^N=1}\zeta^{-r}g(\zeta z).
$$
$z^n$ の係数に掛かる平均は $\frac1N\sum_{\zeta^N=1}\zeta^{n-r}$ であり、幾何級数の和から $n\equiv r\pmod N$ のとき1、それ以外は0である。$p\ge3$ では $0<r<N$ なので $g^\flat$ の最低次数は $r$ 以上である。

(i) の指数を掛け合わせると $\exp(N(g^\flat-g))$ は $1+T\mathcal O[[T]]$ に属する。定数項1の $N$ 乗根の係数は、各次数で既知項を引き $N$ で割れば決まる。$N$ は単元だから根も整係数である。標数零で定数項1の根は一意なので $\exp(g^\flat-g)$ 自体が整係数の $T$ の級数となる。

$$
W(z)=\exp((g^\flat-g)(\varpi z)),\qquad
\Xi(z)=-g^\flat(\varpi z)/c_\varpi
$$
と置く。前節の [形式座標の拡大](#thm-rhp9-scaled-parameter) により $T(\varpi z)=\varpi Y(z)$ は整係数だから $W\in\mathcal O[[z]]$ であり、指数を足せば積の等式が従う。

(ii) を同じ平均で射影する。$T(\zeta z)=\zeta T(z)$ より $H$ の次数 $r\bmod N$ の項だけが残る。したがってある $a\in\mathcal O,\ B\in\mathcal O[[U]]$ に対し
$$
qg^\flat(z)-g^\flat(pz)
=p\big(aT(z)^r+T(z)^{r+N}B(T(z))\big).
$$
$z$ を $\varpi z$ に置き換え、$-qc_\varpi$ で割る。$q c_\varpi=p\varpi^r$ であるから
$$
\Xi(z)-q^{-1}\Xi(pz)
=-aY(z)^r-\varpi^N Y(z)^{r+N}B(\varpi Y(z)).
$$
右辺は整係数で、第二項は $p\mathcal O[[z]]$ に入る。次数 $n\ge r$ では左辺の係数が $(1-p^{n-2})\Xi_n$ であり、この因子は単元かつ法 $p$ で1である。$n<r$ では両辺とも零である。よって $\Xi$ は整係数かつ $\Xi\equiv -aY^r\pmod p$。$\lambda=-a$ とする。

[形式座標の拡大と整係数化](#thm-rhp9-scaled-parameter) より法 $p$ では $Y\equiv\sum_{i\ge0}z^{p^{2i}}$ なので
$$
Y^r=Y^pY\equiv
\sum_{i,j\ge0}z^{p^{2i}+p^{2j+1}}\pmod p.
$$
$2i$ と $2j+1$ の小さい方を $k$、差の絶対値を $e$ とすると $e$ は正の奇数で、和の指数は $p^k(p^e+1)$ である。逆に $k\ge0$ と奇数 $e\ge1$ を与えると $k,k+e$ の偶数側を $2i$、奇数側を $2j+1$ とする一意な組が得られる。各次数の有限和をこの対応で並べ直して所望の式を得る。

追加の仮定がある場合、$(p+1)p\,g_{p+1}=[z^{p-1}]x$ だから $v(g_{p+1})=-1$。平均は $g_{p+1}$ を変えず、$\Xi_{p+1}=-p\,g_{p+1}$ は単元である。合同式の次数 $p+1$ には $e=1,j=0$ のみが寄与するので $\lambda$ も単元となる。
<!-- proof-end -->

例えば $p=3$ の場合、$Y\equiv z+z^9+z^{81}+\cdots$ であり、$Y^4\equiv z^4+z^{12}+z^{28}+z^{36}+z^{84}+\cdots$ となる（ここでは次数84まで）。$28=3^3+1$ は奇数シフト $e=3,j=0$ に当たる。一方 $3^2+1=10$ は現れない。これは単なる偶奇対称性でなくFrobeniusの共役作用を反映している。

## 6. 局所消失から付値の下界へ

一変数の指数部は一般には零ではない。複数の変数からなる核では、方向を制限して指数の問題部分を $p$ の倍数にする。以下はその仕組みを、多変数の核に必要な条件を分離して示したものである。

まず $U\in p\mathcal O[[\boldsymbol z]]$ かつ $U(0)=0$ とする。$v(c_\varpi)=1/(p-1)-1$ だから $c_\varpi U$ の各係数の付値は $1/(p-1)$ 以上である。[二項係数の素数付値公式の証明](../RHP5/index.md#thm-rhp5-binomial-valuation) から $v(n!)=\sum_{j\ge1}\lfloor n/p^j\rfloor\le n/(p-1)$。従って指数の各項 $(c_\varpi U)^n/n!$ は整係数である。この議論は有限次数ごとの和で成立する。

例えば $\mathbb F_q$ 上の有限個のベクトル $u_j=(u_{ja})_{a=1}^m$ と非負整数 $m_j$ を考える。ここで上線は $\bar u=u^p$、$\delta_{ab}$ は $a=b$ のとき1、それ以外は0とする。この係数条件は [Hermitian形式](../RHP7/index.md#def-rhp7-cm-hermitian) と同様に一方の成分を共役にした積を使うが、ここでは有限体上の具体的な恒等式を仮定する。各 $a,b$ について

$$
\sum_j m_j u_{ja}\overline{u_{jb}}=\delta_{ab}
$$

とする。$\ell_j(\boldsymbol z)=\sum_a\overline{u_{ja}}z_a$ と書く。奇数 $e$ では $(\overline{u_{ja}})^{p^e}=u_{ja}$ なので
$$
\sum_jm_j\ell_j(\boldsymbol z)^{p^e}\ell_j(\boldsymbol z)
=\sum_{a,b}\left(\sum_jm_ju_{ja}\overline{u_{jb}}\right)z_a^{p^e}z_b
=\sum_a z_a^{p^e+1}.
$$
ここではFrobeniusの加法性を使った。複数埋め込みをもつ場合には $e$ による相手の埋め込みの置換も含めた同種の係数合同が必要となる。上の一埋め込みの場合の行列恒等式だけでは、それを保証しない。

またこの等式は $\mathbb F_q$ 上の計算である。分岐した付値環では剰余体上の零が必ずしも $p\mathcal O$ に属することを意味しない。例えば $\mathcal O$ が $p$ の平方根を含むなら

$$
v(\sqrt p)=1/2
$$

であり、剰余体では零だが法 $p$ では零ではない。以下の定理では法 $p$ の合同そのものを仮定する。

方向制限とは、$l$ 個の変数 $\boldsymbol w=(w_1,\ldots,w_l)^{\mathsf T}$ から $m$ 個の変数 $\boldsymbol z$ への線形代入 $\boldsymbol z=B\boldsymbol w$ である。$M_{m\times l}(\mathcal O)$ は $\mathcal O$ 係数の $m$ 行 $l$ 列行列全体を表す。行列の積を成分で書くと

$$
z_a=\sum_{i=1}^l B_{ai}w_i
$$

となる。この代入で消失を判定した後、[形式的Taylorジェット](../RHP7/index.md#def-rhp7-jet) の係数と微分の対応を利用する。多重指数 $\alpha$ は非負整数の $l$ 組である。対応する単項式と微分演算子を

$$
\boldsymbol w^\alpha=\prod_{i=1}^l w_i^{\alpha_i},
\qquad
\partial_{\boldsymbol w}^{\alpha}
=\prod_{i=1}^l(\partial/\partial w_i)^{\alpha_i}
$$

と書く。各偏微分では他の変数を固定し、最後に全変数を0とする。

<a id="thm-rhp9-local-vanishing"></a>

<!-- formal-statement-start -->
> **定理（指数部の局所消失とジェット付値）**
> $p$ を奇素数、$C$ を $v(p)=1$ の $p$ 進付値体、$\mathcal O$ をその付値環とし、$\varpi,c_\varpi,\rho_p,\gamma_p$ は [局所尺度と利得](#def-rhp9-local-scale) の通りとする。$f$ は $m$ 変数の $C$ 上の形式級数で
$$
f(\varpi\boldsymbol z)=W(\boldsymbol z)\exp(c_\varpi U(\boldsymbol z))
$$
> と書けるとする。$W,U$ は整係数、$U(0)=0$ とする。$B\in M_{m\times l}(\mathcal O)$ が $U(B\boldsymbol w)\equiv0\pmod p$ を満たすとき、任意の多重指数 $\alpha=(\alpha_1,\ldots,\alpha_l)$ に対し
$$
v\left(\left.\partial_{\boldsymbol w}^{\alpha}
     f(B\boldsymbol w)\right|_{\boldsymbol w=0}\right)
\ge\gamma_p|\alpha|-\frac{\sum_i s_p(\alpha_i)}{p-1}.
$$
> ここで $s_p(n)$ は $n$ の $p$ 進展開の桁和、$|\alpha|=\sum_i\alpha_i$ である。
<!-- formal-statement-end -->

### 証明の見取り図

方向制限で指数部を整係数化する。最後に微分で掛かる階乗の付値から、変数の尺度の付値を差し引く。

<!-- proof-start -->
### 証明

整係数の行列による線形代入は各次数の整係数性を保つ。従って $W(B\boldsymbol w)$ は整係数である。仮定より $U(B\boldsymbol w)\in p\mathcal O[[\boldsymbol w]]$。直前の指数級数の評価から $\exp(c_\varpi U(B\boldsymbol w))$ も整係数である。スカラーと行列の積は交換するので
$$
f(B(\varpi\boldsymbol w))
=W(B\boldsymbol w)\exp(c_\varpi U(B\boldsymbol w))
\in\mathcal O[[\boldsymbol w]].
$$
$f(B\boldsymbol w)=\sum_\alpha a_\alpha\boldsymbol w^\alpha$ と書くと $v(a_\alpha\varpi^{|\alpha|})\ge0$、すなわち $v(a_\alpha)\ge-\rho_p|\alpha|$ となる。

[RHP7の形式的Taylorジェット](../RHP7/index.md#def-rhp7-jet) の係数表示より、目的の微分値は $\prod_i\alpha_i!\,a_\alpha$ である。$n=\sum_k d_kp^k$ と展開すると
$$
\sum_{j\ge1}\left\lfloor n/p^j\right\rfloor
=\sum_k d_k(1+p+\cdots+p^{k-1})
=\frac{n-\sum_kd_k}{p-1}.
$$
$0!=1$ の場合も成立する。従って [付値の積と和](../../ANF/ANF9/index.md#prop-anf9-valuation-rules) を使い
$$
v\left(\prod_i\alpha_i!\,a_\alpha\right)
\ge\frac{|\alpha|-\sum_i s_p(\alpha_i)}{p-1}
-\rho_p|\alpha|
=\gamma_p|\alpha|-\frac{\sum_i s_p(\alpha_i)}{p-1}.
$$
<!-- proof-end -->

$|\alpha|=M\ge1$ なら桁数が $1+\lfloor\log_p M\rfloor$ 以下なので、誤差項は $l(1+\lfloor\log_p M\rfloor)$ 以下となる。主要項の係数は
$$
\gamma_p=\sum_{j\ge0}p^{-(2j+1)}
$$
である。これは奇数シフトの幾何級数であり、後の局所鎖で現れる利得の原型となる。

**方向制限の例。** $p=5$ として、指数部の還元が $\sum_{e\text{ 奇数}}\sum_j\lambda_{e,j}(z_1^{5^e+1}+z_2^{5^e+1})^{5^j}$ であるとする（$e$ は正の奇数、$j$ は非負整数、係数 $\lambda_{e,j}$ は整係数）。$B=(1,2)^{\mathsf T}$ を取る。これは $z_1=w,z_2=2w$ という方向制限である。法5で $2^{5^e}\equiv2$ だから

$$
z_1^{5^e+1}+z_2^{5^e+1}
=(1+2^{5^e+1})w^{5^e+1}\equiv0\pmod5.
$$

したがって、全ての括弧が法5で消える。$\alpha=25$ なら $v(25!)=5+1=6$ であるから、制限されたジェットの下界は $6-25/24=119/24$ となる。

**仮定がなければどうなるか。** $f(\varpi z)=\exp(c_\varpi z^{p+1})$ とすると、$z^{p+1}$ の係数は付値 $1/(p-1)-1<0$ を持つ。$f(z)=\exp(z^{p+1}/p)$ だから、その $p+1$ 次微分の付値は $v((p+1)!)-1=0$ である。消失条件を除いたまま上の正の下界 $1-(p+1)\rho_p$ を主張することはできない。

## 7. 原証明のどこまでがこの講義の結論か

自然言語稿は2026年11月24日版、可読Lean版は2026年12月時点の固定コミットを参照する。以下は同じ主張だと仮定して対応させるのではなく、本講で使用した入力と導出範囲を整理したものである。

| 固定資料の箇所 | 本講での扱い |
| --- | --- |
| [自然言語稿 §8、sec:reducedtheta・ltiso](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec8_kernel.tex) | 準周期と二分点の規格化を計算。実曲線のLubin–Tate型同型の存在は外部入力。 |
| [自然言語稿 §9、thm:betaisg・thm:valuation](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec8_gain.tex) | $L,L^*,\mathcal A$ の指数と半線形性を説明。一般の二変数対数の分類や全ての行列式微分の下界を再証明したわけではない。 |
| [FormalParameter.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/FormalGroup/FormalParameter.lean)、New.CMLattice.exists_scaled_formalParam | 指定されたCM格子の座標存在は入力。拡大後の整係数化と還元を次数帰納法で導出。 |
| [LogTheta.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/Integrality/LogTheta.lean)、New.CMLattice.expSubst_sub_rescale_mem | CMの元とノルムの閉包に由来する整係数指数の主張。第5節(i) の具体的CM入力。 |
| [FrobeniusCongruence.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/FrobeniusCongruence.lean)、New.CMLattice.exists_negLogTheta_frobenius_congruence | 第5節(ii) の入力。単元係数には同ファイルの norm_coeff_taylorVia_translatedX_eq_one が別途必要。 |
| [Exponent.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/Exponent.lean)、New.CMLattice.exists_exponent_tsum | 惰性素数の場合の奇数シフト表示を第5節で代数的に導出。分岐素数の場合の異なる尺度は扱っていない。 |

形式群の高さから直接、シグマ関数の全ての係数の整除性が出るわけではない。必要な条件は次の三つである。

- CMに適合する整係数座標。
- シグマ関数の合同。
- 多変数の核の方向条件。

第5節では前二者を入力として指数表示を導出し、第6節では最後の条件の下で付値を評価した。後続の核・行列式方向への適用にはさらに整数構造と写像の同定が必要となる。

## 8. 演習

### Level A

<a id="ex-rhp9-a1"></a>

#### A1. 高さを判定する

標数零の $\mathbb Z_p$ 上の $F=X+Y$ と $G=X+Y+XY$ の $[p]$ を求め、それぞれの高さを判定せよ。

- Level: A
- ID: RHP9-A1

<!-- solution-start -->
**詳細解答。** [形式群の高さの定義](#def-rhp9-formal-height) に従い、$[n]_F=nX$ だから $[p]_F=pX$ は還元すると零となり、高さは無限大である。$1+G(U,V)=(1+U)(1+V)$ より $1+[n]_G(X)=(1+X)^n$ が帰納的に従う。$[p]_G=(1+X)^p-1$ で中間の二項係数は $p$ の倍数。還元すると $X^p$ だけが残るので高さ1である。
<!-- solution-end -->

<a id="ex-rhp9-a2"></a>

#### A2. 尺度と利得の違い

$p=7$ とする。$\rho_p,\gamma_p,v(c_\varpi)$ を求め、$v(pc_\varpi)=1/(p-1)$ を確かめよ。

- Level: A
- ID: RHP9-A2

<!-- solution-start -->
**詳細解答。** [惰性素数の局所尺度と利得の定義](#def-rhp9-local-scale) より $p^2-1=48$ より $\rho_7=1/48$、$\gamma_7=7/48$。$v(c_\varpi)=8/48-1=1/6-1=-5/6$ である。$v(pc_\varpi)=1-5/6=1/6$ となり要求された値と一致する。
<!-- solution-end -->

<a id="ex-rhp9-a3"></a>

#### A3. 根の平均

$p=3$、$N=8$ とする。$g=z^2+2z^4+3z^6+4z^{12}$ の $r=p+1$ の合同類への射影 $g^\flat$ を求めよ。

- Level: A
- ID: RHP9-A3

<!-- solution-start -->
**詳細解答。** [根の平均による射影](#thm-rhp9-odd-support) では、各次数 $n$ に対し平均の係数は $\frac18\sum_{\zeta^8=1}\zeta^{n-4}$。$n-4$ が8の倍数なら1、そうでなければ幾何級数の和が零となる。$2,6$ は残らず、$4,12$ が残るため $g^\flat=2z^4+4z^{12}$ である。
<!-- solution-end -->

<a id="ex-rhp9-a4"></a>

#### A4. 奇数シフトの添字

$p=3$ で $z^{3^4+3^1}$ を $(z^{3^e}z)^{3^j}$ と表し、$e,j$ を求めよ。$z^{3^4+3^2}$ が奇数シフト表示に含まれない理由も述べよ。

- Level: A
- ID: RHP9-A4

<!-- solution-start -->
**詳細解答。** [奇数シフト表示](#thm-rhp9-odd-support) の添字対応を使う。$3^4+3^1=3^1(3^3+1)$ なので $j=1,e=3$。後者では両指数が偶数位置にあり差は2である。3進表示は二つの異なる桁に1が立つので、その位置は一意に決まる。差が奇数の別の組で同じ数を作ることはできない。
<!-- solution-end -->

### Level B

<a id="ex-rhp9-b1"></a>

#### B1. 拡大後の第 $q$ 次係数

第4節の命題の仮定の下で $[z^n]Y$ を $2\le n\le q$ について求めよ。$p=3$ で第9次係数の値も計算せよ。

- Level: B
- ID: RHP9-B1

<!-- solution-start -->
**詳細解答。** [形式座標の拡大と整係数化](#thm-rhp9-scaled-parameter) の係数方程式は $(p^{n-1}-1)Y_n=-[z^n]Y^q+p[z^n]E(Y)$。$E$ の最低次数は $1+2(q-1)=2q-1>q$。$Y=z+\cdots$ なので $n<q$ なら $Y^q$ の係数も零、従って $Y_n=0$ となる。$n=q$ では $[z^q]Y^q=1$ だから $Y_q=1/(1-p^{q-1})$。$p=3$ なら $Y_9=1/(1-3^8)=-1/6560$ で、法3で1である。
<!-- solution-end -->

<a id="ex-rhp9-b2"></a>

#### B2. 単元係数を見分ける

$p=5$ とし $g''-g''(0)=x$、$[z^4]x=2$ とする。$v(g_6)$ と $\Xi_6$ を求めよ。第5節の合同の $\lambda$ は単元か。

- Level: B
- ID: RHP9-B2

<!-- solution-start -->
**詳細解答。** $g$ の6次項の二階微分は $6\cdot5\,g_6z^4$ であるから $30g_6=2$、$g_6=1/15$。$v_5(g_6)=-1$。ここでは有理数の5進付値 $v_5$ は規格化した $v$ と一致する。根の平均は $6\equiv p+1\pmod{24}$ のためこの係数を保つ。$\Xi_6=-\varpi^6g_6/c_\varpi=-5g_6=-1/3$ なので付値零。第5節の [奇数シフト表示](#thm-rhp9-odd-support) の最低次数は6で唯一の寄与が $e=1,j=0$ だから $\lambda\equiv-1/3\pmod5$、従って $\lambda$ は単元である。
<!-- solution-end -->

<a id="ex-rhp9-b3"></a>

#### B3. 共役による局所消失

$p=5$ とし $\Gamma_e=z_1^{5^e+1}+z_2^{5^e+1}$、$e$ は正の奇数とする。$B=(1,2)^{\mathsf T}$ と $D=(1,1)^{\mathsf T}$ を代入して法5で比較せよ。整係数の級数 $U$ が $U\equiv\sum_{e,j}\lambda_{e,j}\Gamma_e^{5^j}\pmod5$ を満たす場合に $B$ が消失条件を満たすことを示せ。

- Level: B
- ID: RHP9-B3

<!-- solution-start -->
**詳細解答。** $\Gamma_e(Bw)=(1+2^{5^e+1})w^{5^e+1}$。法5では $2^{5^e}=2$ だから係数は $1+4=0$。一方 $\Gamma_e(Dw)=2w^{5^e+1}$ は消えない。各 $\Gamma_e(Bw)$ が零ならその $5^j$ 乗も零であり、各次数に寄与する項が有限個なので $U(Bw)\equiv0$ が従う。$D$ では各括弧が消えないため、同じ条件は自動的には保証されない。
<!-- solution-end -->

### Level C

<a id="ex-rhp9-c1"></a>

#### C1. 二変数方向のジェットと誤差項

$p=5$ とする。$f$ が3変数で $f(\varpi\boldsymbol z)=W(\boldsymbol z)\exp(c_\varpi U(\boldsymbol z))$ と書け、$W,U$ は整係数、$U(0)=0$ とする。
$$
U\equiv \sum_{e\text{ 正の奇数}}\lambda_e
       (z_1^{5^e+1}+z_2^{5^e+1})\pmod5
$$
と仮定する。$B=\begin{pmatrix}1&0\\2&0\\0&1\end{pmatrix}$ により二変数へ制限した関数の $\alpha=(26,5)$ のジェットの付値を下から評価せよ。桁和による計算と階乗による直接計算を比較せよ。

- Level: C
- ID: RHP9-C1

<!-- solution-start -->
**詳細解答。** 行列による変数代入は

$$
B(w_1,w_2)^{\mathsf T}=(w_1,2w_1,w_2)^{\mathsf T}
$$

である。[B3の方向制限の計算](#ex-rhp9-b3) により $1+2^{5^e+1}\equiv0\pmod5$。すべての指数部の還元が消える。

$v(c_\varpi)=-3/4$ で $U(B\boldsymbol w)$ は5の倍数だから、指数の中身の係数は付値 $1/4$ 以上である。[二項係数の素数付値公式](../RHP5/index.md#thm-rhp5-binomial-valuation) より $v(n!)\le n/4$ なので指数級数は整係数、$W(B\boldsymbol w)$ も整係数である。従って $f(B\boldsymbol w)$ の $(26,5)$ 次係数 $a$ は

$$
v(a)\ge-(26+5)/24=-31/24
$$

を満たす。

階乗で直接計算すると $v(26!)=\lfloor26/5\rfloor+\lfloor26/25\rfloor=5+1=6$、$v(5!)=1$。[形式的Taylorジェットの係数表示](../RHP7/index.md#def-rhp7-jet) より、ジェットは $26!5!a$ だから $v(26!5!a)\ge7-31/24=137/24$。

一方 $26=1\cdot25+0\cdot5+1$、$5=1\cdot5+0$ なので桁和はそれぞれ2と1。 [指数部の局所消失とジェット付値](#thm-rhp9-local-vanishing) に代入すると
$$
\gamma_5(26+5)-(2+1)/4
=155/24-18/24=137/24.
$$
直接計算と一致する。第3座標の方向を自由にできたのは、問題の指数部の還元に $z_3$ が含まれないという仮定があったからである。
<!-- solution-end -->

## 9. 次講へ

本講では整係数の形式座標、奇数シフトの指数部、方向制限による局所消失という三段階を得た。次はWeil表現とtheta核を調べ、どの整数構造から核が得られ、どの方向を制限できるのかを追う。
