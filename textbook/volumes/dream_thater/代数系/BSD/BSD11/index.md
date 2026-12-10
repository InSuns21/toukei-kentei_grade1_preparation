# BSD11 completed L関数・関数等式・root number・解析的階数

## 1. 素数ごとの点数から中心点へ

[BSD1の弱BSD予想](../BSD1/index.md#ref-bsd1-weak) は有理点群の階数と $L$ 関数の中心での零点の位数を結び付けます。前講まで算術側を調べてきました。今度は解析側です。素数ごとの点数が与える無限積について、既習の絶対収束の定理は中心までの収束を保証しません。モジュラー形式の変換則を積分の対称性に変換すると、中心の値や微分を扱えるようになります。

以下では有理数体上の楕円曲線 $E$ を固定し、[導手の定義](../../EC/EC9/index.md#def-ec9-conductor) による導手を $N$ と書きます。各素数の [還元型](../../EC/EC9/index.md#def-ec9-reduction-types) に応じ、[良い素数の局所多項式](../../EC/EC10/index.md#def-ec10-good-local-polynomial) と [悪い素数の局所多項式](../../EC/EC10/index.md#def-ec10-bad-local-polynomial) は次の表で与えられます。良い素数では還元曲線の無限遠点を含む点数を数えます。

| 還元型 | 係数 $a_p$ | $P_p(T)$ |
|---|---|---|
| 良い | $p+1-\#\widetilde E(\mathbb F_p)$ | $1-a_pT+pT^2$ |
| 分裂乗法的 | $1$ | $1-T$ |
| 非分裂乗法的 | $-1$ | $1+T$ |
| 加法的 | $0$ | $1$ |

[Hasse–Weil L関数の定義](../../EC/EC10/index.md#def-ec10-hasse-weil-l) で局所因子を掛け合わせます。[Euler積の絶対収束と正則性](../../EC/EC10/index.md#thm-ec10-absolute-convergence) により

$$
L(E,s)=\prod_p P_p(p^{-s})^{-1},
\qquad \operatorname{Re}s>3/2.
$$

ここでは積は零でない正則関数です。良い素数 $p$ について、[Frobeniusの根](../../EC/EC8/index.md#def-ec8-frobenius-roots) $\alpha_p,\beta_p$ は $U^2-a_pU+p$ の根です。[Hasse評価](../../EC/EC8/index.md#thm-ec8-hasse) により $a_p^2\le4p$ なので、二根は複素共役（重根を含む）で、積が $p$ であることから絶対値はいずれも $\sqrt p$ です。従って

$$
P_p(T)=(1-\alpha_p T)(1-\beta_p T).
$$

$P_p(T)$ 自身の根はその逆数です。以下、$s$ の実部を $\sigma$ と書きます。固定した $\sigma>3/2$ では

$$
\sum_{p\ \mathrm{good}} \left(|\alpha_p p^{-s}|+|\beta_p p^{-s}|\right)
\le 2\sum_{n\ge2}n^{1/2-\sigma}<\infty.
$$

悪い素数は有限個で、上の半平面ではその因子も零になりません。この半平面で零でないことは、後で中心のTaylor展開の最初の非零係数が存在する根拠になります。中心の値はこの積に $s=1$ を直接代入して定義するのではありません。

例えば導手11の曲線

$$
E_{11}:y^2+y=x^3-x^2-10x-20
$$

を調べます。[EC11第4節の照合例](../../EC/EC11/index.md) は別の方程式 $y^2+y=x^3-x^2$ を扱っているため、ここではこの曲線自身の還元を確認します。

一般Weierstrass方程式の係数は $(a_1,a_2,a_3,a_4,a_6)=(0,-1,1,-10,-20)$ です（この段落の添字付き係数は局所Euler係数ではなく方程式の係数です）。[Weierstrass判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion) の記法で

$$
\begin{aligned}
b_2&=-4,&b_4&=-20,\\
b_6&=1-80=-79,&b_8&=80-1-100=-21.
\end{aligned}
$$

$$
\begin{aligned}
\Delta&=-b_2^2b_8-8b_4^3-27b_6^2+9b_2b_4b_6\\
&=336+64000-168507-56880\\
&=-161051=-11^5.
\end{aligned}
$$

よって有理数体上で非特異です。[最小判別式による良い還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) により、11以外では良い還元、11では判別式指数5が12未満なのでこの整モデルは局所最小です。

11での還元を $h(x,y)=y^2+y-x^3+x^2+10x+20=0$ と書きます。[幾何学的非特異性の判定](../../EC/EC1/index.md#def-ec1-geometrically-smooth) に従い、有限座標で $h=h_x=h_y=0$ を調べます。ここで $h_x=\partial h/\partial x$ は $y$ を固定した多項式としての偏微分、$h_y=\partial h/\partial y$ は $x$ を固定した多項式としての偏微分です。

$$
h_x=-3x^2+2x+10,\qquad h_y=2y+1.
$$

法11で $y=5$、$x=3,5$ が偏微分の零点候補ですが、元の方程式を満たすのは $(5,5)$ だけです。無限遠点は一般Weierstrass模型で非特異です。

$x=5+u,\ y=5+v$ と置くと、法11で定数項・一次項が消え、

$$
h(5+u,5+v)=v^2-3u^2-u^3.
$$

二次の同次部分は $(v-5u)(v+5u)$ です（$25\equiv3\pmod{11}$）。二本の異なる接線がともに $\mathbb F_{11}$ 上にあるので、[乗法的還元・加法的還元・分裂性](../../EC/EC9/index.md#def-ec9-reduction-types) により分裂乗法的還元です。[還元型と局所導手指数の対応](../../EC/EC9/index.md#thm-ec9-local-conductor-types) から導手は $N=11$ となります。

2と3では各 $x$ に対して方程式を満たす $y$ を数え、無限遠点を一つ足します。ここから $a_p$ は再び局所Euler係数を表します。

| $p$ | $x=0,\ldots,p-1$ ごとの解の個数 | 点数 | $a_p$ |
|---|---|---|---|
| 2 | $2,2$ | $5$ | $3-5=-2$ |
| 3 | $0,2,2$ | $5$ | $4-5=-1$ |

従って対応する三つの逆数因子は

$$
(1+2\cdot2^{-s}+2\cdot2^{-2s})^{-1},
$$

$$
(1+3^{-s}+3\cdot3^{-2s})^{-1},
\qquad (1-11^{-s})^{-1}.
$$

この三因子だけでは関数全体や中心の値は確定しません。

## 2. Gamma因子と反転の符号

[正規化newform](../../MF/MF7/index.md#thm-mf7-newform) とは、低いレベルに由来する旧空間を除いた新空間の同時Hecke固有形式で、第一Fourier係数を1としたものです。[MF8のModularity Theorem](../../MF/MF8/index.md#thm-mf8-modularity) を外部大定理として用います。すなわち $E$ には導手 $N$ をレベルとする重さ2・自明指標・有理係数の正規化newform $f$ が対応し、その全局所因子が一致します。$\tau$ は上半平面の変数、$a_n$ はFourier係数です。素数添字の $a_p$ は対応する曲線の局所係数と一致します。

$$
f(\tau)=\sum_{n\ge1}a_n e^{2\pi in\tau},
\qquad a_1=1.
$$

[局所因子の一致からL関数の一致へ](../../EC/EC11/index.md#thm-ec11-euler-factor-identity) を適用すると、共通の絶対収束域で $L(E,s)=L(f,s)$ です。

[MF6の完成L関数](../../MF/MF6/index.md#def-mf6-completed) を重さ2に適用すると、導手を含む補正は

$$
\begin{aligned}
C_N(s)&=N^{s/2}(2\pi)^{-s}\Gamma(s),\\
\Lambda(E,s)&=C_N(s)L(E,s)
\end{aligned}
$$

です。ここで $\Gamma(s)=\int_0^\infty e^{-t}t^{s-1}\,dt$（$\operatorname{Re}s>0$）から始まるGamma関数を使います。正数の複素冪は実対数で定義します。

[EC10の解析接続と関数等式](../../EC/EC10/index.md#thm-ec10-modularity-consequences) によれば $L(E,s)$ と $\Lambda(E,s)$ は整関数に延長され、ある符号 $w_E=1$ または $-1$ に対して

$$
\Lambda(E,s)=w_E\Lambda(E,2-s)
$$

が成立します。この $w_E$ が関数等式の符号（root number）です。存在はmodularityとモジュラー形式の解析理論による既出結果です。個々の曲線についての局所符号の一般計算法は本講では証明しません。

符号を積分の反転に読み替えましょう。[Fricke作用](../../MF/MF6/index.md#def-mf6-fricke) の記法 $g=f|_2 W_N$ は重さ2での作用を表し、$W_N=\begin{pmatrix}0&-1\\N&0\end{pmatrix}$ です。この作用は重さ2のカスプ形式の空間を保ちます。同じレベルの $g$ の完成L関数も上と同じ補正因子を使います。具体的に

$$
g(\tau)=\frac1{N\tau^2}f\left(-\frac1{N\tau}\right)
$$

とすると、[Fricke変換と完成L関数の関数等式](../../MF/MF6/index.md#thm-mf6-functional-equation) から

$$
\Lambda(f,s)=-\Lambda(g,2-s)
$$

です。重さ2で $i^2=-1$ となることに注意します。曲線の関数等式と比較して $\Lambda(g,s)=-w_E\Lambda(f,s)$ を得ます。十分右側で共通の補正を除けば $L(g,s)=-w_E L(f,s)$ です。ここから形式そのものの等号が従う理由も確認します。

[カスプ形式のL関数の定義](../../MF/MF6/index.md#def-mf6-l-series) に従い、二つのDirichlet級数の差を $\sum_{n\ge1}d_n n^{-s}=0$ と置きます。非零係数があればその最小添字を $m$ とし、実数 $s=\sigma$ で両辺に $m^\sigma$ を掛けます。

$$
0=d_m+\sum_{n>m}d_n(m/n)^\sigma.
$$

絶対収束する固定の $\sigma_0>2$ を選びます。$\sigma\ge\sigma_0$ では各項の絶対値は $|d_n|(m/n)^{\sigma_0}$ 以下であり、この和は有限です。各 $n>m$ で $(m/n)^\sigma\to0$ なので、和の極限も零です。従って $d_m=0$ となり矛盾します。係数が全て一致するので $g=-w_E f$ です。

逆にFricke変換が $\varepsilon f$（$\varepsilon$ は固有値）であれば、[MF6の関数等式](../../MF/MF6/index.md#thm-mf6-functional-equation) から $w_E=-\varepsilon$ となります。完成L関数が恒等的に零ではないため、この符号は一意です。

### 導手11の例

[MF7のレベル11のnewform](../../MF/MF7/index.md#prop-mf7-level-eleven) は

$$
f_{11}(\tau)=\eta(\tau)^2\eta(11\tau)^2.
$$

$\eta$ は Dedekind のエータ関数で、積表示は

$$
\eta(\tau)=q^{1/24}\prod_{n\ge1}(1-q^n),
\qquad q=e^{2\pi i\tau}.
$$

[MF7の同じ例](../../MF/MF7/index.md#prop-mf7-level-eleven) ではレベル11のnewform空間の次元が1であり、Fricke変換が $-f_{11}$ であることを確認しました。modularityで得た $E_{11}$ の形式もこの空間に属し、先頭係数が1なので $f_{11}$ に一致します。従って $w_{E_{11}}=-(-1)=1$ です。

## 3. 中心の微分を求める積分

以下では曲線 $E$ を固定して複素変数 $s$ だけを動かします。$\Lambda^{(j)}(E,1)$ は $s$ について $j$ 回微分して $s=1$ で評価した値（$j=0$ は関数値）です。プライムは一次微分を表します。中心の周りで $s=1+u$ と書きます。虚軸上の高さ $y>0$ を $t=\sqrt N\,y$ と規格化すると、反転 $y\mapsto1/(Ny)$ は $t\mapsto1/t$ になります。中心の左右を同じ積分区間に移すことで、任意の階数の微分を一つの式から得られます。

<a id="thm-bsd11-central-moments"></a>

<!-- formal-statement-start -->
> **定理（中心微分の積分表示）**
> 有理数体上の楕円曲線 $E$ の導手を $N$、対応する重さ2の正規化newformを $f$、関数等式の符号を $w_E$ とする。全ての複素数 $u$ について

$$
\Lambda(E,1+u)=
\int_1^\infty f(it/\sqrt N)
(t^u+w_Et^{-u})\,dt.
$$

> 任意の整数 $j\ge0$ に対して

$$
\Lambda^{(j)}(E,1)=
(1+w_E(-1)^j)
\int_1^\infty f(it/\sqrt N)(\log t)^j\,dt.
$$

> 各積分は絶対収束する。
<!-- formal-statement-end -->

### 証明の見取り図

[Mellin表現](../../MF/MF6/index.md#thm-mf6-mellin) を導手で規格化し、1より小さい側をFricke変換で反転します。微分を積分の中に入れる際には、指数減衰が対数のべきより強いことを用います。

<!-- proof-start -->
### 証明

まず $\operatorname{Re}s>2$ で [Mellin表現](../../MF/MF6/index.md#thm-mf6-mellin) を重さ2の $f$ に適用します。

$$
\Lambda(E,s)=N^{s/2}\int_0^\infty f(iy)y^{s-1}\,dy.
$$

$t=\sqrt N\,y$ は正の実数上の可逆な変換で、逆写像は $y=t/\sqrt N$ です。置換積分のJacobian（ここでは一変数の導関数）が $dy/dt=1/\sqrt N>0$ なので、積分の変数変換を $dy=dt/\sqrt N$ と記します。従って

$$
N^{s/2}y^{s-1}dy
=N^{s/2}N^{-(s-1)/2}N^{-1/2}t^{s-1}dt
=t^{s-1}dt.
$$

$F(t)=f(it/\sqrt N)$ と略記します。第2節で得た $g=-w_E f$ を [Fricke作用の定義](../../MF/MF6/index.md#def-mf6-fricke) に代入します。$\tau=it/\sqrt N$ では $N\tau^2=-t^2$、$-1/(N\tau)=i/(t\sqrt N)$ なので

$$
g(it/\sqrt N)=-t^{-2}F(1/t)=-w_E F(t).
$$

従って $F(1/t)=w_E t^2 F(t)$ です。積分を1で分け、低い側で $v=1/t$ と置きます。$t>0$ で可逆、$dt/dv=-v^{-2}$ です。下端を正数として置換し、その下端を0へ近づけると、積分区間は $[1,\infty)$ に反転します。

$$
\begin{aligned}
\int_0^1F(t)t^{s-1}dt
&=\int_1^\infty F(1/v)v^{-s-1}dv\\
&=w_E\int_1^\infty F(v)v^{1-s}dv.
\end{aligned}
$$

高い側を足し、$s=1+u$ とすると第一の式になります。

[カスプ形式の端点での減衰](../../MF/MF6/index.md#lem-mf6-growth) により、$t$ が十分大きければある正の定数 $A,c$ について $|F(t)|\le A e^{-ct}$ です。$u$ の任意のコンパクト集合で $|\operatorname{Re}u|\le M$ とすると

$$
|t^{\pm u}(\log t)^j|\le t^M(\log t)^j
\qquad(t\ge1).
$$

指数減衰を掛けた右辺は可積分です。有限区間上は連続です。従って積分は全平面で正則で、任意の有限階微分を積分内で行えます。右半平面で一致した整関数は一致の定理により全平面で一致します。

最後に

$$
\frac{d^j}{du^j}t^{\pm u}
=(\pm\log t)^jt^{\pm u}
$$

へ $u=0$ を代入すると第二の式を得ます。$s=1+u$ は $ds/du=1$ を満たすため、連鎖律を繰り返せば $\frac{d^j}{du^j}\Lambda(E,1+u)=\Lambda^{(j)}(E,1+u)$ となります。
<!-- proof-end -->

$w_E=1$ では中心値を積分の2倍として計算でき、奇数次微分は零です。$w_E=-1$ なら中心値は零で、一次微分は $\log t$ の重みを掛けた積分の2倍です。後者の積分自体が零になる可能性は残ります。

導手11では $t>0$ に対して $q=\exp(-2\pi t/\sqrt{11})$ は $0<q<1$ です。エータ関数の積の各因子は正で、$\sum_{n\ge1}q^n$ が有限なので積は正の値に収束します（十分大きい $n$ では $|\log(1-q^n)|\le2q^n$）。同じことが $q^{11}$ にも成立します。従って $f_{11}(it/\sqrt{11})>0$ です。

[中心微分の積分表示](#thm-bsd11-central-moments) で $j=0$、$w_E=1$ とすると

$$
\Lambda(E_{11},1)=2\int_1^\infty f_{11}(it/\sqrt{11})\,dt>0.
$$

$C_{11}(1)=\sqrt{11}/(2\pi)>0$ なので $L(E_{11},1)>0$ です。符号が正であるだけでなく、積分の正値性という追加の根拠で非消滅を示せました。

## 4. 零点の次数と先頭係数を区別する

[解析的rankの定義](../../EC/EC10/index.md#def-ec10-analytic-rank) に従い、$r=\operatorname{ord}_{s=1} L(E,s)$ とします。これは中心でのTaylor展開の最初の非零係数の次数です。補正因子 $C_N(s)$ は中心近傍で正則で、$C_N(1)=\sqrt N/(2\pi)$ は零ではありません。よって完成前後でこの次数は一致します。ただし先頭係数の値は一致しません。

<a id="thm-bsd11-order-leading"></a>

<!-- formal-statement-start -->
> **定理（中心の次数・符号・先頭係数）**
> 有理数体上の楕円曲線 $E$ の導手を $N$、関数等式の符号を $w_E$、解析的階数を $r$ とする。このとき

$$
w_E=(-1)^r,
\qquad
\frac{\Lambda^{(r)}(E,1)}{r!}
=\frac{\sqrt N}{2\pi}\frac{L^{(r)}(E,1)}{r!}.
$$

> $r$ は有限な非負整数である。$j<r$ の微分は完成前後ともに零である。
<!-- formal-statement-end -->

### 証明の見取り図

零でない補正因子をTaylor展開して最初に現れる項を追います。その次数の係数だけを関数等式の左右で比較すると符号が確定します。

<!-- proof-start -->
### 証明

第1節の絶対収束域で $L(E,s)$ は零でないので、整関数として恒等的には零ではありません。一致の定理により中心の全Taylor係数が零となることはなく、最小の非零次数 $r$ が存在します。[BSD1のTaylor先頭係数](../BSD1/index.md#prop-bsd1-leading-coefficient) により

$$
L(E,1+u)=b_r u^r+O(u^{r+1}),
\qquad b_r=L^{(r)}(E,1)/r!\ne0.
$$

Gamma積分から $\Gamma(1)=1$ です。従って $C_N(1)=\sqrt N/(2\pi)\ne0$ で、中心近傍で

$$
C_N(1+u)=C_N(1)+O(u).
$$

積を展開すると

$$
\Lambda(E,1+u)=C_N(1)b_r u^r+O(u^{r+1}).
$$

先頭係数は零でないので完成前後の次数は $r$ で一致し、微分の式も得られます。

次に $s=1+u$ を関数等式へ代入します。

$$
\Lambda(E,1+u)=w_E\Lambda(E,1-u).
$$

右辺の先頭項は $w_E C_N(1)b_r(-u)^r$ です。非零の係数を比較して

$$
C_N(1)b_r=w_E(-1)^r C_N(1)b_r.
$$

従って $1=w_E(-1)^r$、すなわち $w_E=(-1)^r$ です。
<!-- proof-end -->

[中心微分の積分表示](#thm-bsd11-central-moments) では、全ての微分のうち符号に適合する次数だけが非零になり得ます。符号が正でも階数は0,2,4など、負でも1,3,5などの候補があります。中心での対称性だけで階数を0または1に絞ることはできません。

例えば $u$ の多項式 $u^2$ は偶関数ですが中心値は零、$u^3$ は奇関数ですが一次微分は零です。これらは関数等式の論理を調べる模型であって、曲線のL関数そのものではありません。

なお完成前の $L$ 関数は一般に中心の周りで偶関数・奇関数ではありません。例えば $w_E=1$ なら $\Lambda'(E,1)=0$ です。積の微分を展開すると

$$
0=C_N'(1)L(E,1)+C_N(1)L'(E,1).
$$

従って $L'(E,1)=-C_N'(1)L(E,1)/C_N(1)$ であり、これが零とは限りません。精密BSDの左辺に現れるのは完成前の先頭係数であることも [精密BSD予想](../BSD1/index.md#ref-bsd1-refined) で確認してください。

## 5. 演習

<a id="bsd11-a1"></a>

### A1. 局所因子の選択

- Level: A

良い素数5で点数9、素数7で非分裂乗法的還元、素数11で加法的還元を持つ曲線を仮定する。それぞれの局所Euler因子を求めよ。

<!-- solution-start -->
### 詳細解答

[良い素数の局所多項式](../../EC/EC10/index.md#def-ec10-good-local-polynomial) により $a_5=6-9=-3$ なので $P_5(T)=1+3T+5T^2$ です。[悪い素数の局所多項式](../../EC/EC10/index.md#def-ec10-bad-local-polynomial) から $P_7(T)=1+T$、$P_{11}(T)=1$。逆数に $T=p^{-s}$ を代入します。

$$
L_5=(1+3\cdot5^{-s}+5\cdot5^{-2s})^{-1},
\quad L_7=(1+7^{-s})^{-1},\quad L_{11}=1.
$$

加法的還元で二次項を残してはいけません。
<!-- solution-end -->

<a id="bsd11-a2"></a>

### A2. 完成因子の評価

- Level: A

導手36の曲線について $C_{36}(1)$ と $C_{36}(2)$ を求めよ。

<!-- solution-start -->
### 詳細解答

[完成L関数の規格化](../../MF/MF6/index.md#def-mf6-completed) に $N=36$ を入れます。Gamma積分から

$$
\Gamma(1)=\int_0^\infty e^{-t}dt=1,
\qquad
\Gamma(2)=[-te^{-t}]_0^\infty+\int_0^\infty e^{-t}dt=1
$$

です。境界項は $te^{-t}\to0$（$t\to\infty$）により消えます。

$$
C_{36}(1)=\frac6{2\pi}=\frac3\pi,
\qquad C_{36}(2)=\frac{36}{(2\pi)^2}=\frac9{\pi^2}.
$$

導手の冪は $s/2$ であり、常に平方根という意味ではありません。
<!-- solution-end -->

<a id="bsd11-a3"></a>

### A3. どの微分が消えるか

- Level: A

$w_E=-1$ のとき、完成L関数の中心での0次から4次までのうち、必ず零になるものを列挙せよ。解析的階数が1と確定するための追加条件も述べよ。

<!-- solution-start -->
### 詳細解答

[中心微分の積分表示](#thm-bsd11-central-moments) の係数は $1-(-1)^j$ です。$j=0,2,4$ なら0、$j=1,3$ なら2。従って0,2,4次は必ず零です。一次微分が非零であれば最初の非零次数は1となります。[中心の次数・符号・先頭係数](#thm-bsd11-order-leading) により完成前の階数も1です。
<!-- solution-end -->

<a id="bsd11-a4"></a>

### A4. Fricke固有値と符号

- Level: A

対応するnewformが $f|_2 W_N=f$ を満たすとする。符号と解析的階数の偶奇を求めよ。

<!-- solution-start -->
### 詳細解答

[Fricke変換と完成L関数の関数等式](../../MF/MF6/index.md#thm-mf6-functional-equation) に重さ2を代入すると

$$
\Lambda(f,s)=i^2\Lambda(f,2-s)
=-\Lambda(f,2-s).
$$

従って $w_E=-1$。[中心の次数・符号・先頭係数](#thm-bsd11-order-leading) から階数は正の奇数です。一次微分の非消滅まではこの仮定から従いません。
<!-- solution-end -->

<a id="bsd11-b1"></a>

### B1. 反転積分の指数を追う

- Level: B

$F(t)=f(it/\sqrt N)$、$w_E=-1$ とする。$F(1/t)=-t^2F(t)$ から $\int_0^1 F(t)t^{s-1}dt$ を $[1,\infty)$ の積分に直し、完成L関数の一次微分を導け。

<!-- solution-start -->
### 詳細解答

$v=1/t$ と置けば $dt=-v^{-2}dv$、$t^{s-1}=v^{1-s}$ です。積分区間は逆転します。

$$
\begin{aligned}
\int_0^1 F(t)t^{s-1}dt
&=\int_1^\infty F(1/v)v^{-s-1}dv\\
&=-\int_1^\infty F(v)v^{1-s}dv.
\end{aligned}
$$

大きい側の積分を加え、$s=1+u$ と置くと

$$
\Lambda(E,1+u)=\int_1^\infty F(v)(v^u-v^{-u})dv.
$$

[中心微分の積分表示](#thm-bsd11-central-moments) の証明と同じ指数減衰の優関数により、積分内で微分できます。$u=0$ では二項の微分はそれぞれ $\log v$ と $+\log v$ なので

$$
\Lambda'(E,1)=2\int_1^\infty F(v)\log v\,dv.
$$
<!-- solution-end -->

<a id="bsd11-b2"></a>

### B2. 完成前の微分はなぜ消えないか

- Level: B

$w_E=1$、$L(E,1)=A\ne0$ とする。$L'(E,1)$ を $A,N,\Gamma'(1)$ で表せ。

<!-- solution-start -->
### 詳細解答

[中心微分の積分表示](#thm-bsd11-central-moments) で $j=1$ の係数は0です。よって積の微分から

$$
L'(E,1)=-\frac{C_N'(1)}{C_N(1)}A.
$$

$c=\tfrac12\log N-\log(2\pi)$ と置きます。$C_N(s)=e^{cs}\Gamma(s)$ を $s$ について積の微分と連鎖律で微分すると

$$
C_N'(s)=e^{cs}\{c\Gamma(s)+\Gamma'(s)\}.
$$

$s=1$ で $C_N(1)=e^c\Gamma(1)\ne0$ により割ると

$$
\frac{C_N'(1)}{C_N(1)}
=\tfrac12\log N-\log(2\pi)+\frac{\Gamma'(1)}{\Gamma(1)}.
$$

$\Gamma(1)=1$ なので

$$
L'(E,1)=
-A\left(\tfrac12\log N-\log(2\pi)+\Gamma'(1)\right).
$$

零になるには括弧内が零であるという別の条件が必要です。
<!-- solution-end -->

<a id="bsd11-b3"></a>

### B3. 符号から中心値を判定できるか

- Level: B

中心を $u=0$ とする多項式の模型 $H_1(u)=1+u^2$、$H_2(u)=u^2(1+u^2)$、$H_3(u)=u^3(1+u^2)$ を考える。各符号と零点の次数を求め、関数等式だけからどんな逆命題が成立しないか示せ。

<!-- solution-start -->
### 詳細解答

$H_1(-u)=1+u^2=H_1(u)$、$H_2(-u)=u^2(1+u^2)=H_2(u)$ なのでともに符号は正。先頭項はそれぞれ1と $u^2$、次数は0と2です。従って符号が正なら中心値が非零という命題は成立しません。

$H_3(-u)=-u^3(1+u^2)=-H_3(u)$ なので符号は負。先頭項は $u^3$、次数は3です。符号が負なら一次微分が非零という命題も成立しません。さらに $H_2$ は中心値が零で符号が正なので、中心値が零なら符号が負という逆命題も成立しません。

これは対称性の等式だけからの推論に対する反例です。これらの多項式を楕円曲線のL関数だとみなす必要はありません。
<!-- solution-end -->

<a id="bsd11-c1"></a>

### C1. 三次の先頭係数を復元する

- Level: C

以下は規格化の計算を練習するための仮想データであり、実曲線の存在を仮定する問題ではない。導手に相当する値を49、符号を $w_E=-1$ として、中心微分の積分表示を満たす模型で $F(t)=f(it/7)$ と記す。次の値を入力とする。

$$
\int_1^\infty F(t)\log t\,dt=0,
\qquad
\int_1^\infty F(t)(\log t)^3dt=21.
$$

1. 完成L関数の0次から3次までの微分を求めよ。
2. 解析的階数と精密BSDの左辺の先頭係数を求めよ。
3. この計算だけで有理点群の階数とShaの有限性を判定できるか。

<!-- solution-start -->
### 詳細解答

1. [中心微分の積分表示](#thm-bsd11-central-moments) を $N=49$、$w_E=-1$ に適用します。係数は $1-(-1)^j$。偶数次の0,2は零、奇数次には2が掛かります。

$$
\begin{aligned}
\Lambda(E,1)&=0,&\Lambda'(E,1)&=2\cdot0=0,\\
\Lambda''(E,1)&=0,&\Lambda'''(E,1)&=2\cdot21=42.
\end{aligned}
$$

2. 最初の非零次数は3です。[中心の次数・符号・先頭係数](#thm-bsd11-order-leading) により完成前の階数も3です。完成後のTaylor先頭係数は $42/3!=7$。規格化は $C_{49}(1)=7/(2\pi)$ です。従って

$$
\frac{L'''(E,1)}{3!}
=\frac{7}{7/(2\pi)}
=2\pi.
$$

[BSD1のTaylor先頭係数](../BSD1/index.md#prop-bsd1-leading-coefficient) により、これは $\lim_{s\to1}L(E,s)/(s-1)^3$ でもあります。

3. [弱BSD予想](../BSD1/index.md#ref-bsd1-weak) を仮定すれば有理点群の階数は3ですが、一般の階数3における一致はここでは定理として使えません。Shaの有限性も積分の計算だけでは結論できません。また入力した二つの積分値は仮想データで、導手49の実曲線についてこのような値が存在することを示した問題ではありません。
<!-- solution-end -->

## 6. 次講への接続

素数別の算術データから作った関数は、モジュラー形式の反転を経由して中心に延長でき、中心の零点次数の偶奇と微分の積分表示が得られました。中心値の非消滅と符号は別の情報です。次はモジュラー曲線から楕円曲線への写像を調べ、解析側の微分と曲線上の微分を幾何学的に結び付けます。

## 参考文献

- MF6 第2〜4節（Mellin表示、Fricke変換、完成関数の解析接続）。
- MF7 のレベル11のnewformの具体例、MF8 第3節（modularityの外部引用）。
- C. Breuil, B. Conrad, F. Diamond, R. Taylor, *On the modularity of elliptic curves over Q: wild 3-adic exercises*, J. Amer. Math. Soc. 14 (2001), 843–939（有理数体上の一般のmodularity、既出の引用定理）。
