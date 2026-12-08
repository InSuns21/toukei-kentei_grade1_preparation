# ETO9 Poincaré双対性・Künneth・cycle class比較

前講では曲線のコホモロジーの次元を求めました。しかし次元だけでは、二つの類の積や、曲線を積に埋め込んだときの情報は分かりません。例えば射影直線の積の中で、縦の直線と横の直線は一点で交わります。この交わりをコホモロジーの積と数値で表し、さらに対角線を使って写像の作用を調べる準備をします。

以下 $K$ は代数閉体、$\ell$ は $\operatorname{char}K$ と異なる素数、$L=\mathbb Q_\ell$ とします。

有限体 $k=\mathbb F_q$ 上の多様体の場合は $K=\bar k$ とし、常に幾何ファイバーの群を扱います。

[l進エタールコホモロジー](../ETO8/index.md#def-eto8-adic-cohomology) を $H^i(X,L(r))$ と略記し、$L(r)$ は [Tate twist](../ETO5/index.md#def-eto5-tate-twist) の有理係数版、$L(0)=L$ とします。

ねじりの整数 $r$ はコホモロジーの次数 $i$ とは別です。負の次数の群は零とします。

前講の構成は $r=0,1,-1$ を中心に扱いました。本講では $n\ge1$、$R_n=\mathbb Z/\ell^n\mathbb Z$ とし、[有限係数のTate twist](../ETO5/index.md#def-eto5-tate-twist) の正のテンソル冪と負の双対を全整数 $r$ に用います。有限係数の群には $H^i_{\mathrm{et}}$、有理係数の群には $H^i$ と書きます。

互換な原始 $\ell^n$ 乗根を選ぶと、各 $R_n(r)$ は階数1の定数層と同一視でき、遷移写像は剰余になります。正の冪では基底のテンソル冪、負の冪では双対基底を選ぶためです。従って全整数 $r$ について

$$
L(r)=\left(\varprojlim_n R_n(r)\right)\otimes_{\mathbb Z_\ell}L,
$$

$$
H^i(X,L(r))=
\left(\varprojlim_n H^i_{\mathrm{et}}(X,R_n(r))\right)
\otimes_{\mathbb Z_\ell}L
$$

と置けます。ここで最初の式の係数は幾何点での値です。有限段の評価・テンソル積の写像は係数還元と可換で、選んだ基底では通常の剰余と積になります。そのため極限と有理化の後も

$$
L(r)\otimes_L L(s)\simeq L(r+s),\qquad
H^i(X,L(r))\simeq H^i(X,L)\otimes_L L(r)
$$

が成り立ちます。次元はねじりで変わりませんが、有限体上の Galois 作用を考えるとねじりは省略できません。

## 1. 積と支持

位相幾何学の [cup積](../../../幾何系/ATOP/ATOP31/index.md#def-atop31-cup) は二つの類から次数の和の類を作りました。エタールの場合にも層のテンソル積から対応する演算が得られます。以下の積の存在と性質は Milne, [Lectures on Etale Cohomology, v2.21 (2013)](https://www.jmilne.org/math/CourseNotes/LEC.pdf) §22 の入力です。

<a id="thm-eto9-cup"></a>

<!-- formal-statement-start -->
> **定理（エタールcup積の基本性質）**
>
> 代数閉体 $K$ 上の滑らかな射影多様体 $X$ と、$K$ の標数と異なる素数 $\ell$ に対し、$L=\mathbb Q_\ell$ とする。整数 $i,j\ge0$、$r,s$ に対して自然な双線形積がある。

$$
H^i(X,L(r))\times H^j(X,L(s))
\longrightarrow H^{i+j}(X,L(r+s)).
$$

> これを $\alpha\cup\beta$ と書く。積は結合的で、定数類 $1$ を単位元とし、引き戻しと可換である。さらに

$$
\alpha\cup\beta=(-1)^{ij}\beta\cup\alpha.
$$
<!-- formal-statement-end -->

以下、類の積だけを扱う式では $\alpha\beta=\alpha\cup\beta$、$\alpha^2=\alpha\cup\alpha$ とも書きます。射 $f$ に対して $f^*$ はコホモロジーの引き戻しで、$X$ 上の類を $f$ の始域上の類へ移す写像です。

積のねじりが $r+s$ となるのは、係数の評価 $L(r)\otimes_L L(s)\simeq L(r+s)$ によります。一次の類 $\alpha$ なら $\alpha\cup\alpha=-\alpha\cup\alpha$ となり、$L$ は標数0なので $2$ で割って $\alpha\cup\alpha=0$ を得ます。$\ell=2$ でもこれは有理係数なので成立します。

次に固有でない空間を扱うために、境界で消える条件を導入します。位相幾何の [コンパクト支持コホモロジー](../../../幾何系/ATOP/ATOP36/index.md#def-atop36-compact-cohomology) に対応する道具ですが、ここでは代数的な固有化を使います。

滑らかな準射影多様体 $U$ は射影空間の局所閉部分として埋め込めるので、その閉包を取れば $U$ を開部分として含む固有多様体 $\widetilde U$ が得られます。このような固有化の開埋め込みを $j$ とします。例えば $U=\mathbb A^1$ なら $\widetilde U=\mathbb P^1$ と取れます。

有限係数の層を開部分ではそのまま、境界の [幾何点での茎](../ETO3/index.md#def-eto3-geometric-stalk) を零にするよう延長する操作（零延長）を $j_!$ で表します。

<a id="def-eto9-compact"></a>

<!-- formal-statement-start -->
> **定義（エタール固有支持コホモロジー）**
>
> 代数閉体 $K$ 上の滑らかな準射影多様体 $U$ の固有化を $j:U\hookrightarrow\widetilde U$ とする。$\ell\ne\operatorname{char}K$ を素数、$R_n=\mathbb Z/\ell^n\mathbb Z$ とする。有限係数の固有支持の群を

$$
H_c^i(U,R_n(r))=H^i_{\mathrm{et}}(\widetilde U,j_!R_n(r))
$$

> とし、互換な係数還元に関する逆極限を取って

$$
H_c^i(U,L(r))=
\left(\varprojlim_n H_c^i(U,R_n(r))\right)
\otimes_{\mathbb Z_\ell}L
$$

> とする。ここで $L=\mathbb Q_\ell$ である。
<!-- formal-statement-end -->

固有化への非依存性、有限係数群の有限性、開部分と閉部分に関する完全列、および普通の群との混合積は Milne §18–19, §22, §24 の定理を用います。

混合積とは、普通の群の類と固有支持の群の類を掛けて固有支持の群に入れる積で、次数とねじりは普通のcup積と同じく加えます。係数の互換基底は零延長とも両立するため、普通の群と同様に $H_c^i(U,L(r))\simeq H_c^i(U,L)\otimes_L L(r)$ です。

有限段では各群が有限なので逆系は [Mittag–Leffler条件による消滅](../ETO8/index.md#thm-eto8-ml-vanishing) の条件を満たします。有限係数の長完全列を各項の像で区切った短完全列にすると、像の群も有限です。これにより有限係数の完全列は逆極限で完全性を保ち、さらに局所化による $L$ への係数拡大も完全性を保ちます。

<!-- definition-example-start: def-eto9-compact -->
**定義の確認**。$U=\operatorname{Spec}K$ とすれば固有なので固有化を $j=\mathrm{id}$ と選べます。ゼロ延長は恒等です。次数0の有限係数群は $R_n$ で、還元写像の逆極限は $\mathbb Z_\ell$ です。これを $L$ にテンソル積すると $L$ になります。

正の次数は代数閉体上の点の群が零であるため、逆極限と係数拡大の後も零です。一般の固有 $U$ でも恒等の固有化を選べるので普通の群と一致します。

固有でない例では $U=\mathbb A^1$ を $\mathbb P^1$ に入れます。$j_!R_n$ は有限点では茎が $R_n$、無限遠点では零です。大域切断は開部分上では定数ですが、無限遠点の近傍で零でなければならないので、この定数は零です。従って $H_c^0(\mathbb A^1,R_n)=0$、極限と有理化の後も $H_c^0(\mathbb A^1,L)=0$ です。普通の群なら次数0に定数類 $1$ があるので、両者の相違が現れます。全次数の計算は [第5.1節](#ref-eto9-localization) で行います。
<!-- definition-example-end -->

## 2. 最高次の類を数に変換する

曲線の最高次は2でした。一般の滑らかな連結多様体で次元が $d$ なら最高次は $2d$ です。位相幾何学の [Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality) では、最高次の類を基本類で評価することができました。エタールの場合には、閉点を1と数えるように最高次を正規化する写像を使います。

閉点の固有支持の類とは、点の近くに集中した局所的な最高次の類を、全体の固有支持の群へ移したものです。点を一つ選ぶと最高次の群を数値化できます。その局所的な類の構成自体は以下の引用定理に含めます。

二つの有限次元 $L$ ベクトル空間 $V,W$ の双線形写像 $B:V\times W\to L$ が完全であるとは、$v\mapsto B(v,-)$ と $w\mapsto B(-,w)$ がそれぞれ相手の双対空間（線形汎関数全体）への同型になることです。記号 $B(v,-)$ は第一変数を $v$ に固定した第二変数の関数、$B(-,w)$ は逆に第二変数を固定した関数です。

これは線形代数の非退化性を二つの空間の間に拡張した条件です。同じ空間上の実・複素双線形形式とは違い、ここでは $L=\mathbb Q_\ell$ 上の双線形写像であり、二つの空間は同じとは限りません。正定値性も要求しません。

例えば $L^2$ の二つの座標で $B((x,y),(u,v))=xu+yv$ なら、任意の線形汎関数は標準基底での二つの値で決まり、その値を座標とする元が一意に対応するので完全です。

<a id="thm-eto9-duality"></a>

<!-- formal-statement-start -->
> **定理（エタールPoincaré双対性）**
>
> $K$ を代数閉体、$U$ を滑らかな連結準射影 $K$ 多様体、$d=\dim U$、$\ell\ne\operatorname{char}K$ を素数、$L=\mathbb Q_\ell$ とする。各群は有限次元で、次数 $2d$ より上では零である。最高次に標準同型（トレース写像）

$$
\operatorname{Tr}_U:H_c^{2d}(U,L(d))\xrightarrow{\sim}L
$$

> があり、閉点の固有支持の類を $1$ に送る。任意の整数 $r$ と $0\le i\le 2d$ について、混合積による双線形写像

$$
\begin{gathered}
H^i(U,L(r))\times H_c^{2d-i}(U,L(d-r))
\longrightarrow L,\\
(\alpha,\beta)\longmapsto\operatorname{Tr}_U(\alpha\cup\beta)
\end{gathered}
$$

> は完全である。有限体上の多様体を代数閉包へ移した場合、これらの写像は Galois 作用と可換である。
<!-- formal-statement-end -->

この定理の一般証明には純性と双対性の理論が必要です。本講では Milne v2.21 §19, §24 Theorem 24.1 の有限係数版およびその $\ell$ 進版を引用します。閉点の類は点の局所的な基本類を全体へ送ったもので、その通常の群における対応は第4節で扱います。

固有の $X$ では両方が普通の群です。$b_i=\dim_L H^i(X,L)$ と置くと、完全性から $H^{2d-i}(X,L(d))$ は $H^i(X,L)$ の双対と同型です。ねじりは一次元空間とのテンソル積なので次元を変えず、$b_i=b_{2d-i}$ を得ます。

<a id="ref-eto9-curve-ranks"></a>

### 代数閉体上の曲線のコホモロジーの次元

ここで、有限体上に定義されているとは限らない曲線の計算も確認しておきます。任意の代数閉体 $K$ 上の滑らかな連結射影曲線 $C$ の種数を $g$ とすると、[Stacks Project, Lemma 59.69.1](https://stacks.math.columbia.edu/tag/03RQ) は有限係数で次数 $0,1,2$ の群がそれぞれ $R_n,R_n^{2g},R_n$、高次では零となることを与えます。これは [前講の有限係数の曲線計算](../ETO8/index.md#thm-eto8-finite-curve) の出典そのものです。

次数1の twist 付きの群は Jacobian の $\ell^n$ 等分点群で、係数還元は $[\ell]$ に対応します。[曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) の互換基底の構成は等分点群の位数と $[\ell]$ の全射性だけを使うので、この代数閉体上でも同じように適用できます。従って逆極限は階数 $2g$ の自由 $\mathbb Z_\ell$ 加群、有理化は次元 $2g$ の空間です。次数0は定数類、次数2はこの節の双対性とトレースで決まるので、任意の代数閉体上で次元列は

$$
(b_0,b_1,b_2)=(1,2g,1)
$$

となります。有限体上の Galois 作用まで含める場合は前講の定理の有限体という仮定を用います。

例えば $X=\mathbb P^1$ は種数0なので $H^0(X,L)=L$、$H^1(X,L)=0$、$H^2(X,L(1))\simeq L$ です。

点の類 $h$ を $\operatorname{Tr}_X(h)=1$ と選べば $1\cup h=h$ で、次数0と2の完全性を基底の積で直接確認できます。次数1は零空間同士で完全です。

### 2.1 Frobenius の行列の関係

有限体上の滑らかな幾何的連結射影多様体 $X$ を考え、$F$ は [幾何Frobeniusの作用](../ETO7/index.md#thm-eto7-geometric-action) とします。次の式は後で最高次と反対側の次数の固有値を結び付けるために使います。最高次の定数係数群の生成元を $t$ と選ぶと、二つの基底が双対であるとは、各基底元の積が $e_a\cup f_b=\delta_{ab}t$ となることです。ここで $\delta_{ab}$ は $a=b$ なら1、異なれば0です。完全性があるため一方の基底に対してこの条件を満たす他方の基底が一意に定まります。

<a id="prop-eto9-frobenius-dual"></a>

<!-- formal-statement-start -->
> **命題（Frobeniusと双対行列）**
>
> $X$ を $\mathbb F_q$ 上の滑らかな幾何的連結射影多様体、$d=\dim X$、$\ell\nmid q$ を素数、$L=\mathbb Q_\ell$ とする。$\bar X=X_{\overline{\mathbb F_q}}$ の定数係数の次数 $0\le i\le 2d$ と $2d-i$ の群を双対基底で表示する。幾何 Frobenius の行列をそれぞれ $A,B$ とすると

$$
A^{\mathsf T}B=q^d I,\qquad B=q^d(A^{\mathsf T})^{-1}.
$$
<!-- formal-statement-end -->

双対基底は最高次の定数係数群の生成元を一つ選んで決めます。核心は、両方に Frobenius を作用させたときの積が最高次で $q^d$ 倍になることです。

<!-- proof-start -->
### 証明

[エタールPoincaré双対性](#thm-eto9-duality) と $H_c=H$ により、最高次の定数係数群は $L(-d)$ と同型です。

[有限係数のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) で算術 Frobenius は $R_n(-d)$ に $q^{-d}$ 倍で作用します。幾何 Frobenius はその逆なので $q^d$ 倍であり、互換な作用を逆極限と有理化に移して $L(-d)$ でも同じ倍率を得ます。

生成元 $t$ を固定し、基底 $e_a,f_b$ を $e_a\cup f_b=\delta_{ab}t$ となるように選びます。完全性から各 $f_b$ が一意に存在します。[エタールcup積の基本性質](#thm-eto9-cup) により

$$
F(e_a)\cup F(f_b)=F(e_a\cup f_b)=q^d\delta_{ab}t.
$$

二つの群の共通次元を $N$ とし、列番号を作用前の基底元、行番号を作用後の係数とします。すなわち $F(e_a)=\sum_{u=1}^N A_{ua}e_u$、$F(f_b)=\sum_{v=1}^N B_{vb}f_v$ です。双線形性と双対基底の条件から

$$
\begin{gathered}
F(e_a)\cup F(f_b)
=\sum_{u,v=1}^N A_{ua}B_{vb}(e_u\cup f_v)\\
=\sum_{u,v=1}^N A_{ua}B_{vb}\delta_{uv}t
=\sum_{u=1}^N A_{ua}B_{ub}t.
\end{gathered}
$$

$t$ の係数は $(A^{\mathsf T}B)_{ab}$ です。従って全ての $a,b$ で $q^d\delta_{ab}$ と一致し、$A^{\mathsf T}B=q^d I$ を得ます。Galois 群の元の作用は可逆なので、左から $(A^{\mathsf T})^{-1}$ を掛ければ結論になります。
<!-- proof-end -->

曲線なら $d=1$ です。例えば次数1とその双対における固有値は代数閉包上で $\lambda$ と $q/\lambda$ に対応します。ただし双対性だけから絶対値が $\sqrt q$ であるとは結論できません。

## 3. 積多様体の群と符号

二つの多様体 $X,Y$ の直積の射影を $p_X,p_Y$ とします。各因子の類を積へ引き戻し、そこで掛ける操作を外積とします。位相幾何の [有限型コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology) と同じ形が得られますが、エタールの場合の成立は別の定理です。

<a id="thm-eto9-kunneth"></a>

<!-- formal-statement-start -->
> **定理（エタールKünneth公式）**
>
> $K$ を代数閉体、$X,Y$ を滑らかな射影 $K$ 多様体、$\ell\ne\operatorname{char}K$ を素数、$L=\mathbb Q_\ell$ とする。任意の整数 $n\ge0$ に対し、外積

$$
\alpha\boxtimes\beta=p_X^*\alpha\cup p_Y^*\beta
$$

> による次の $L$ 線形写像は同型である。

$$
\bigoplus_{i+j=n}H^i(X,L)\otimes_L H^j(Y,L)
\xrightarrow{\sim}H^n(X\times_KY,L).
$$

> 各因子を整数 $r,s$ だけねじった場合、同型の右辺の係数は $L(r+s)$ となる。有限体上で定義された因子の場合は Galois 作用と可換である。
<!-- formal-statement-end -->

Milne v2.21 §22 Theorems 22.1, 22.4 を引用します。整数 $\ell$ 進係数では外積の写像は単射で、余核に Tor（テンソル積の完全性の失敗を測る群）が現れます。$L$ への係数拡大は $\ell$ を可逆にする局所化なので完全で、有限生成 $\mathbb Z_\ell$ 加群の Tor 項はねじれ部分であり有理化により消えます。こうして有理係数では外積が同型になります。

<a id="prop-eto9-exterior-sign"></a>

<!-- formal-statement-start -->
> **命題（エタール外積の積公式）**
>
> 代数閉体上の滑らかな射影多様体 $X,Y$ の有理 $\ell$ 進コホモロジーで、$\alpha,\gamma$ を $X$ の、$\beta,\delta$ を $Y$ の斉次類とする。$|\eta|$ は類 $\eta$ の次数を表す。すると

$$
(\alpha\boxtimes\beta)\cup(\gamma\boxtimes\delta)
=(-1)^{|\beta||\gamma|}
(\alpha\cup\gamma)\boxtimes(\beta\cup\delta).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[エタールKünneth公式](#thm-eto9-kunneth) の外積の式を代入して、結合律で四つの因子を並べます。

$$
p_X^*\alpha\cup p_Y^*\beta\cup p_X^*\gamma\cup p_Y^*\delta.
$$

[エタールcup積の基本性質](#thm-eto9-cup) によって中央の二因子を交換すると符号 $(-1)^{|\beta||\gamma|}$ が生じます。引き戻しが積を保つことを使うと残りは

$$
p_X^*(\alpha\cup\gamma)\cup p_Y^*(\beta\cup\delta).
$$

これは右辺の外積です。係数のねじりは加法的なので両辺で一致します。
<!-- proof-end -->

例えば射影直線の積の群の次元は、各因子の次数0と2が1次元なので $n=0,2,4$ で順に $1,2,1$、奇数次で零です。第4節ではこの2次元の次数2の空間の積を計算します。

## 4. 代数的な部分多様体を類にする

滑らかな多様体 $X$ の中に既約閉部分多様体 $Z$ があるとします。余次元 $r=\dim X-\dim Z$ の部分多様体を整数係数で有限個足し合わせた形式和 $\sum_j m_j[Z_j]$ が代数的サイクルです。

例えば曲線上の点は余次元1、曲面上の点は余次元2です。有理同値とは、余次元 $r-1$ の部分多様体上の非零有理関数の零点・極を位数付きで足し合わせた主因子による差を許す同値関係です。Cartier 因子 $D$ は局所的な非零有理関数で記述される因子で、対応する直線束を $\mathcal O_X(D)$ と書きます。$c_1$ は [有限係数の第一Chern類](../ETO5/index.md#def-eto5-first-chern) の互換列から得る有理 $\ell$ 進版です。部分多様体の幾何的な位置をコホモロジーの類として扱うために次の写像を用います。

<a id="thm-eto9-cycle"></a>

<!-- formal-statement-start -->
> **定理（エタールサイクル類写像）**
>
> $K$ を代数閉体、$X$ を滑らかな射影 $K$ 多様体、$\ell\ne\operatorname{char}K$ を素数、$L=\mathbb Q_\ell$ とする。$0\le r\le \dim X$ とし、余次元 $r$ の代数的サイクルの群から加法的な写像

$$
\operatorname{cl}_X:Z^r(X)\longrightarrow H^{2r}(X,L(r))
$$

> がある。ここで $Z^r(X)$ は余次元 $r$ の既約閉部分多様体を基底とする自由アーベル群である。この写像は有理同値（部分多様体上の有理関数の主因子により生成される同値）なサイクルに同じ類を対応させる。横断的に交わる滑らかな部分多様体について交わりの類は積に等しい。横断的とは交点で両方の接空間の和が周囲の接空間となることをいう。
>
> Cartier 因子 $D$ については $\operatorname{cl}_X(D)=c_1(\mathcal O_X(D))$ である。$X$ が連結なら閉点の類のトレースは $1$ である。
<!-- formal-statement-end -->

一般の構成と有理同値・交叉との整合は Milne v2.21 §23–24 を引用します。同じ構成は滑らかな射による引き戻しとも整合します。特に積の射影による点の類の引き戻しは、その点を固定した因子の類です。

滑らかな閉部分多様体の包含 $\iota:Z\hookrightarrow X$ の余次元を $c$ とすると、Gysin写像 $\iota_*$ は $Z$ 上の類を $X$ 上の次数が $2c$、ねじりが $c$ だけ大きい類へ移す写像です。単位類 $1$ を移したものが $\operatorname{cl}_X(Z)$ です。トレースとの整合性を利用すると、部分多様体の類を掛けることと、そこへ制限することが対応します。

<a id="thm-eto9-cycle-evaluation"></a>

<!-- formal-statement-start -->
> **定理（サイクル類とトレースの評価公式）**
>
> 代数閉体 $K$ 上の滑らかな連結射影多様体 $X$ の次元を $d$ とし、滑らかな連結閉部分多様体 $\iota:Z\hookrightarrow X$ の次元を $m$ とする。$\ell\ne\operatorname{char}K$、$L=\mathbb Q_\ell$ とする。任意の $\eta\in H^{2m}(X,L(m))$ について

$$
\operatorname{Tr}_X(\operatorname{cl}_X(Z)\cup\eta)
=\operatorname{Tr}_Z(\iota^*\eta).
$$
<!-- formal-statement-end -->

これは Milne v2.21 §16, §23–24（特に Remark 24.2）の Gysin 写像の性質から得られます。$c=d-m$ として、射影公式は $\iota_*(1\cup\iota^*\eta)=\iota_*(1)\cup\eta$ です。ここで $\iota^*\eta$ は $H^{2m}(Z,L(m))$ にあり、Gysin 写像によって次数 $2m+2c=2d$、ねじり $m+c=d$ の群に入ります。

トレースとの整合性 $\operatorname{Tr}_X(\iota_*\xi)=\operatorname{Tr}_Z(\xi)$ をこの最高次の $\xi=\iota^*\eta$ に適用すると

$$
\begin{gathered}
\operatorname{Tr}_X(\operatorname{cl}_X(Z)\cup\eta)
=\operatorname{Tr}_X(\iota_*(1\cup\iota^*\eta))\\
=\operatorname{Tr}_Z(\iota^*\eta)
\end{gathered}
$$

となります。

この式の左辺の積は次数 $2\dim X$、ねじり $\dim X$ となるように $\eta$ を選びます。次節の対角線がその例です。

<a id="ref-eto9-p1-product"></a>

### 4.1 射影直線二本の積

$S=\mathbb P^1\times\mathbb P^1$ とします。点 $P$ の類 $h=\operatorname{cl}(P)\in H^2(\mathbb P^1,L(1))$ を取り、第一・第二射影 $p_1,p_2$ で $u=p_1^*h$、$v=p_2^*h$ とします。[エタールサイクル類写像](#thm-eto9-cycle) の引き戻しとの整合性から、$u$ は $\{P\}\times\mathbb P^1$、$v$ は $\mathbb P^1\times\{P\}$ の類です。[エタールKünneth公式](#thm-eto9-kunneth) によって $u,v$ は $H^2(S,L(1))$ の基底です。

引き戻しが積を保つので $u^2=p_1^*(h^2)$ です。ところが $H^4(\mathbb P^1,L(2))=0$ なので $h^2=0$。同じ計算で $v^2=0$ です。

縦と横の因子は一つの点で横断的に交わります。局所座標 $(x,y)$ において一方は $x=0$、他方は $y=0$ であり、接空間はそれぞれ二次元空間の異なる座標軸です。

[エタールサイクル類写像](#thm-eto9-cycle) から $uv$ はその点の類で、$\operatorname{Tr}_S(uv)=1$ です。

中間次数の双対性で確認するのは、各 $w\in H^2(S,L(1))$ が相手の類に対する線形汎関数を一意に定め、全ての線形汎関数がこの形で得られることです。$w=au+bv$、相手を $cu+ev$ とすると、[エタールcup積の基本性質](#thm-eto9-cup) の双線形性と次数2の可換性から

$$
(au+bv)(cu+ev)=ac u^2+ae uv+bc vu+be v^2=(ae+bc)uv.
$$

従って積のトレースは $ae+bc$ です。基底 $u,v$ における双対空間の座標は、汎関数を $u,v$ で評価した二つの値なので

$$
w\longmapsto
\begin{pmatrix}
\operatorname{Tr}_S(uw)\\
\operatorname{Tr}_S(vw)
\end{pmatrix}
=
\begin{pmatrix}0&1\\1&0\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}.
$$

行列式が $-1$ であり、実際に値 $(x,y)$ を指定すると $a=y,b=x$ が一意に得られます。積は対称なので反対側の写像にも同じ確認が適用でき、[エタールPoincaré双対性](#thm-eto9-duality) の完全性を直接再現できました。

### 4.2 複素多様体の場合の比較

$K=\mathbb C$ であれば $X(\mathbb C)$ に通常の複素位相を入れることができます。比較定理（Milne v2.21 §21 Theorem 21.1）は、滑らかな複素射影多様体について任意の有限定数係数 $R_n$ のエタール群と特異コホモロジー群を自然に同一視します。積との整合性もあります。

互換な原始根 $\exp(2\pi\mathrm{i}/\ell^n)$ を使って twist を自明化すると、余次元 $r$ のサイクルの類は [複素向き](../../CYC/CYC10/index.md#def-cyc10-complex-orientation) で正規化した [位相的なサイクル類](../../CYC/CYC10/index.md#def-cyc10-cycle-class) に対応します（同書 §23–24）。

特に閉点の類は最高次で積分値1となります。

有限段階の比較は係数還元と可換です。従って各段の同型の逆写像も還元と可換であり、互換列に成分ごとに適用すると逆極限の同型になります。さらに $L$ へ係数拡大して有理 $\ell$ 進版を得ます。正標数では複素点の空間を一般に作れないので、この比較を使って双対性を証明したことにはなりません。

## 5. 非固有の例と対角線

<a id="ref-eto9-localization"></a>

### 5.1 アフィン直線

$U=\mathbb A^1_K$、$\widetilde U=\mathbb P^1_K$、境界を $P=\{\infty\}$ とします。$j:U\hookrightarrow\widetilde U$、$\iota:P\hookrightarrow\widetilde U$ を包含とし、$\iota_*R_n$ は境界上の定数層を $\widetilde U$ 上へ移した層とします。

零延長と境界への制限から有限係数の層の短完全列

$$
0\longrightarrow j_!R_n\longrightarrow R_n
\longrightarrow \iota_*R_n\longrightarrow0
$$

を得ます。開部分の茎では中央から右が零、境界の茎では左が零で中央から右が恒等なので完全です。この短完全列に [エタールコホモロジーの長完全列](../ETO4/index.md#thm-eto4-long-exact) を適用し、[固有支持の構成](#def-eto9-compact) に従って逆極限と係数拡大を取ります。閉部分の直像のコホモロジーは閉部分自身のコホモロジーに等しいこと（Milne §18）を使うと、次の部分が得られます。

$$
0\to H_c^0(U,L)\to L\to L\to H_c^1(U,L)\to0.
$$

中央の写像は定数関数を点に制限する恒等写像です。よってその核・余核は零で、$H_c^0=H_c^1=0$ です。続く部分は

$$
0\to H_c^2(U,L)\to L(-1)\to0.
$$

したがって $H_c^2(U,L)=L(-1)$ で、次数3以上は零です。ここでは [任意の代数閉体上の曲線の計算](#ref-eto9-curve-ranks) を射影直線に、[固有支持の定義の確認](#def-eto9-compact) で得た点の計算を境界に用いました。

[エタールPoincaré双対性](#thm-eto9-duality) で $d=1$ とすると $H^i(U,L)$ は $H_c^{2-i}(U,L(1))$ の双対なので、普通の群は $H^0=L$、正の次数で零です。

もし固有支持を普通の群に取り替えると、次数0の非零空間を次数2の零空間と対にすることになり完全性が壊れます。

### 5.2 対角線の展開

$X$ を滑らかな連結射影 $d$ 次元多様体とします。対角線 $\Delta=\{(x,x):x\in X\}$ は $X\times X$ の滑らかな余次元 $d$ の閉部分多様体です。

[エタールサイクル類写像](#thm-eto9-cycle) から $\operatorname{cl}(\Delta)$ は次数 $2d$、ねじり $d$ の類となります。これを積の基底で表すと各次数の恒等写像を取り出せます。

<a id="prop-eto9-diagonal"></a>

<!-- formal-statement-start -->
> **命題（エタール対角類の双対基底展開）**
>
> $K$ を代数閉体、$X$ を滑らかな連結射影 $K$ 多様体、$d=\dim X$、$\ell\ne\operatorname{char}K$ を素数、$L=\mathbb Q_\ell$ とする。各 $i$ で $e_{ia}$ を $H^i(X,L)$ の基底、$f_{ia}$ を

$$
\operatorname{Tr}_X(e_{ia}\cup f_{ib})=\delta_{ab}
$$

> を満たす $H^{2d-i}(X,L(d))$ の双対基底とする。すると

$$
\operatorname{cl}(\Delta)
=\sum_{i=0}^{2d}\sum_a f_{ia}\boxtimes e_{ia}
$$

> が $H^{2d}(X\times X,L(d))$ で成立する。
<!-- formal-statement-end -->

核心は、対角線に制限すると二つの射影が共に恒等になることです。符号は奇数次でも消えませんが、双対基底の積の順を戻す符号と相殺されます。

<!-- proof-start -->
### 証明

任意の $a\in H^j(X,L)$、$b\in H^{2d-j}(X,L(d))$ で対角類と $a\boxtimes b$ の積を評価します。[サイクル類とトレースの評価公式](#thm-eto9-cycle-evaluation) から

$$
\operatorname{Tr}_{X\times X}(\operatorname{cl}(\Delta)\cup(a\boxtimes b))
=\operatorname{Tr}_X(a\cup b).
$$

一方、右辺候補の各項に [エタール外積の積公式](#prop-eto9-exterior-sign) を使うと

$$
(f_{ic}\boxtimes e_{ic})\cup(a\boxtimes b)
=(-1)^{ij}(f_{ic}\cup a)\boxtimes(e_{ic}\cup b).
$$

両因子の次数の和はそれぞれ $2d-i+j$、$i+2d-j$ です。$i<j$ なら第一因子が、$i>j$ なら第二因子が $2d$ を超えます。[エタールPoincaré双対性](#thm-eto9-duality) の高次消滅により、その項は零です。

$i=j$ の項は、[エタールcup積の基本性質](#thm-eto9-cup) により $f_{jc}\cup a=(-1)^{j(2d-j)}a\cup f_{jc}=(-1)^j a\cup f_{jc}$。

外積の符号も $(-1)^{j^2}=(-1)^j$ なので積は正になります。

最高次の外積のトレースは各因子のトレースの積です。実際、それぞれの最高次の twist 付き群は一次元です。点 $P,Q$ の類を基底に取り、積の射影で引き戻すと $P\times X$ と $X\times Q$ の類です。この二つは一点 $(P,Q)$ で横断的に交わるので、[エタールサイクル類写像](#thm-eto9-cycle) の積との整合性から外積はその点の類となり、両辺とも1です。双線形性から一般にも成り立ちます。

従って候補の評価は

$$
\sum_c\operatorname{Tr}_X(a\cup f_{jc})
       \operatorname{Tr}_X(e_{jc}\cup b)
=\operatorname{Tr}_X(a\cup b).
$$

最後の等号は $a=\sum_c\operatorname{Tr}_X(a\cup f_{jc})e_{jc}$ という双対基底による展開です。[エタールKünneth公式](#thm-eto9-kunneth) から、これらの試験類 $a\boxtimes b$ は補次数の群全体を張ります。[エタールPoincaré双対性](#thm-eto9-duality) を滑らかな連結射影多様体 $X\times X$ に適用すると、全試験類との評価が等しい二つの類は一致します。
<!-- proof-end -->

射影直線では次数0の基底が $1$、次数2の基底には原始根の選択で $h$ のねじりを外したものを選べます。

双対基底展開はその選択に依存せず、$S$ での対角類は $u+v$ です。縦・横のどちらと交わらせても1、という幾何的な事実を再現しています。

## 6. 演習

本章の係数と体の約束（代数閉体 $K$、標数と異なる素数 $\ell$、$L=\mathbb Q_\ell$）を各問に適用します。

<a id="eto9-a1"></a>

### ETO9-A1 次数とねじり

- Level: A

代数閉体 $K$ 上の滑らかな連結射影3次元多様体で $H^2(X,L(-1))$ と完全に対になる群を求め、積の次数とねじりを確認せよ。

<!-- solution-start -->
**詳細解答**。[エタールPoincaré双対性](#thm-eto9-duality) に $d=3,i=2,r=-1$ を代入する。

相手の次数は $2d-i=6-2=4$、ねじりは $d-r=3-(-1)=4$ なので $H^4(X,L(4))$ である。

積は次数 $2+4=6$、ねじり $-1+4=3$ となりトレースの定義域に入る。
<!-- solution-end -->

<a id="eto9-a2"></a>

### ETO9-A2 射影直線の積

- Level: A

$S=\mathbb P^1\times\mathbb P^1$ で本文の $u,v$ を用いる。$(2u+3v)(5u-v)$ のトレースを求めよ。

<!-- solution-start -->
**詳細解答**。[射影直線の積の計算](#ref-eto9-p1-product) で求めた $u^2=v^2=0$、$\operatorname{Tr}_S(uv)=1$ を使う。次数2の積は [エタールcup積の基本性質](#thm-eto9-cup) により可換である。展開すると

$$
(2u+3v)(5u-v)=10u^2-2uv+15vu-3v^2=13uv.
$$

よってトレースは13。
<!-- solution-end -->

<a id="eto9-a3"></a>

### ETO9-A3 符号

- Level: A

代数閉体上の滑らかな射影曲線 $C,D$ の一次の類 $\alpha,\gamma\in H^1(C,L)$ と $\beta,\delta\in H^1(D,L)$ に対し、$(\alpha\boxtimes\beta)(\gamma\boxtimes\delta)$ を外積で書け。

<!-- solution-start -->
**詳細解答**。[エタール外積の積公式](#prop-eto9-exterior-sign) で $|\beta|=|\gamma|=1$ なので符号は $-1$。結果は $-(\alpha\cup\gamma)\boxtimes(\beta\cup\delta)$。各因子で次数2となるため積の次数は4である。中央の二つの一次類を交換したことが負号の原因である。
<!-- solution-end -->

<a id="eto9-a4"></a>

### ETO9-A4 サイクルの余次元

- Level: A

代数閉体上の滑らかな連結射影4次元多様体 $X$ の中の滑らかな曲線 $Z$ の類はどの群に属するか。トレースで評価するには何次・何ねじりの類を掛ければよいか。

<!-- solution-start -->
**詳細解答**。曲線の次元は1なので余次元は $4-1=3$。[エタールサイクル類写像](#thm-eto9-cycle) により $\operatorname{cl}(Z)\in H^6(X,L(3))$。

最高次は8でねじり4だから、掛ける相手は $H^{8-6}(X,L(4-3))=H^2(X,L(1))$ である。

積は $H^8(X,L(4))$ に入る。
<!-- solution-end -->

<a id="eto9-b1"></a>

### ETO9-B1 二曲線の積

- Level: B

代数閉体上の滑らかな連結射影曲線 $C,D$ の種数を $g,h$ とする。$C\times D$ の全 Betti 数を求め、双対性と整合することを確認せよ。

<!-- solution-start -->
**詳細解答**。[任意の代数閉体上の曲線の計算](#ref-eto9-curve-ranks) で得た次元列は、各因子で $(1,2g,1)$、$(1,2h,1)$。

[エタールKünneth公式](#thm-eto9-kunneth) によって次数 $n$ の次元は $\sum_{i+j=n}b_i(C)b_j(D)$ である。よって

$$
\begin{gathered}
b_0=1,\quad b_1=2g+2h,\\
b_2=1+4gh+1=2+4gh,\\
b_3=2g+2h,\quad b_4=1.
\end{gathered}
$$

次数5以上は両因子の次数が2以下なので零である。$d=2$ の [エタールPoincaré双対性](#thm-eto9-duality) が要求する $b_0=b_4,b_1=b_3$ を満たす。
<!-- solution-end -->

<a id="eto9-b2"></a>

### ETO9-B2 二点を除いた直線

- Level: B

$U=\mathbb P^1_K\setminus\{0,\infty\}$ の $H_c^i(U,L)$ と $H^i(U,L)$ を全次数で求めよ。

<!-- solution-start -->
**詳細解答**。境界は二つの代数閉体の点で、その次数0の群は $L^2$、正の次数は零。[アフィン直線で用いた固有支持の完全列](#ref-eto9-localization)は

$$
0\to H_c^0(U,L)\to L
\xrightarrow{x\mapsto(x,x)}L^2
\to H_c^1(U,L)\to0.
$$

中央の写像は単射である。写像 $(x,y)\mapsto y-x$ は全射で核が対角部分空間 $\{(x,x):x\in L\}$ なので、その余核は $L$ と同型である。従って $H_c^0=0$、$H_c^1=L$。

続く部分は $0\to H_c^2(U,L)\to L(-1)\to0$ だから $H_c^2=L(-1)$、以後は零。

[エタールPoincaré双対性](#thm-eto9-duality) により $H^0=L,H^1=L(-1),H^2=0$ となり、以後も零。

特に次数1の相手は $H_c^1(U,L(1))=L(1)$ なのでその双対が $L(-1)$ である。
<!-- solution-end -->

<a id="eto9-b3"></a>

### ETO9-B3 Frobenius の双対行列

- Level: B

$q=5,d=2$ とし、ある次数の Frobenius 行列が $A=\begin{pmatrix}2&1\\0&3\end{pmatrix}$ と仮定する。双対側の行列とその行列式を求めよ（純粋に線形代数の模型であり、この行列の幾何的実現は仮定しない）。

<!-- solution-start -->
**詳細解答**。[Frobeniusと双対行列](#prop-eto9-frobenius-dual) による式を適用する。$A^{\mathsf T}=\begin{pmatrix}2&0\\1&3\end{pmatrix}$ の逆行列は

$$
(A^{\mathsf T})^{-1}=\frac16\begin{pmatrix}3&0\\-1&2\end{pmatrix}.
$$

実際、

$$
\begin{pmatrix}2&0\\1&3\end{pmatrix}
\frac16\begin{pmatrix}3&0\\-1&2\end{pmatrix}
=\frac16\begin{pmatrix}6&0\\3-3&6\end{pmatrix}
=I_2
$$

なので逆行列である。$q^d=25$ より

$$
B=\frac{25}{6}\begin{pmatrix}3&0\\-1&2\end{pmatrix}.
$$

行列式は $(25/6)^2\cdot6=625/6$。固有値は $25/2,25/3$ となり、それぞれ $2,3$ との積が25である。
<!-- solution-end -->

<a id="eto9-b4"></a>

### ETO9-B4 中間次数の完全性

- Level: B

[射影直線の積の計算](#ref-eto9-p1-product) の $S$ で基底 $u,v$ に対し、双対基底を求めよ。また $w=u+v$ の平方と $z=u-v$ の平方のトレースを求めよ。

<!-- solution-start -->
**詳細解答**。[射影直線の積の計算](#ref-eto9-p1-product) で得た完全な対の座標表示から、$u$ と $au+bv$ の積のトレースは $b$、$v$ との積のトレースは $a$。よって第一の双対基底元は $b=1,a=0$ を満たす $v$。第二は $b=0,a=1$ を満たす $u$。[エタールcup積の基本性質](#thm-eto9-cup) で偶数次の積は可換なので、平方は

$$
w^2=u^2+2uv+v^2=2uv,\qquad
z^2=u^2-2uv+v^2=-2uv.
$$
点のトレースが1なのでそれぞれ $2,-2$ となる。
<!-- solution-end -->

<a id="eto9-b5"></a>

### ETO9-B5 複素比較と第一Chern類

- Level: B

$X=\mathbb P^1_{\mathbb C}$ とし、$D$ を異なる二つの複素点の和から第三の点を引いた因子とする。$D$ のエタールサイクル類のトレースを求め、複素位相での比較を説明せよ。また正標数でも比較定理そのものをそのまま使えるか答えよ。

<!-- solution-start -->
**詳細解答**。各点は余次元1で、その類は [エタールサイクル類写像](#thm-eto9-cycle) によって $H^2(X,L(1))$ に属し、トレース1に正規化される。加法性から $1+1-1=1$。

この群は一次元であり、点の類を $h$ とすれば $\operatorname{cl}(D)=h+h-h=h$。同じ定理によって $c_1(\mathcal O_X(D))=\operatorname{cl}(D)$。

第4.2節の比較定理では各有限係数でエタール群と特異コホモロジー群を対応させ、互換な原始根でねじりを自明化する。点の類は [複素向き](../../CYC/CYC10/index.md#def-cyc10-complex-orientation) で評価値1の類に対応するため、差し引きの結果も1である。

正標数では一般に複素点空間を構成できないため、この比較定理を直接使えない。サイクル類写像とエタール双対性は標数と異なる $\ell$ で使える。
<!-- solution-end -->

<a id="eto9-c1"></a>

### ETO9-C1 射影直線上の対角線

- Level: C

$S=\mathbb P^1\times\mathbb P^1$、$u,v$ を本文と同じ類、$\Delta$ を対角線とする。

1. 対角類が $au+bv$ と書ける理由を説明せよ。
2. 対角線上への二つの射影の制限を使って $a,b$ を求めよ。
3. 対角類の平方のトレースを求めよ。
4. 有限体 $\mathbb F_q$ 上で、定数係数 $H^2(S,L)$ の幾何 Frobenius の行列と $H^4(S,L)$ の作用を求めよ。

<!-- solution-start -->
**詳細解答**。

1. $\Delta$ の次元は1、$S$ の次元は2なので余次元1。[エタールサイクル類写像](#thm-eto9-cycle) により類は $H^2(S,L(1))$ にあり、[エタールKünneth公式](#thm-eto9-kunneth) でこの空間は $u,v$ を基底とする。
2. 包含 $\iota:\Delta\hookrightarrow S$ の後に各射影を合成すると、$\Delta\simeq\mathbb P^1$ の恒等写像になる。

   従って $\iota^*u=h$、$\iota^*v=h$。

   [サイクル類とトレースの評価公式](#thm-eto9-cycle-evaluation) から $\operatorname{Tr}_S((au+bv)u)=\operatorname{Tr}_{\Delta}(h)=1$。

   [射影直線の積の計算](#ref-eto9-p1-product) より左辺は $\operatorname{Tr}_S(au^2+bvu)=b$ である。$v$ を掛けたときも

   $$
   \operatorname{Tr}_S(auv+bv^2)=a
   =\operatorname{Tr}_\Delta(\iota^*v)=1
   $$

   となる。従って対角類は $u+v$。
3. $(u+v)^2=u^2+uv+vu+v^2=2uv$。閉点の類 $uv$ のトレースは1なので答えは2。
4. [曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) で射影直線の定数係数の次数2は $L(-1)$、次数0は $L$ である。

   [有限係数のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) より幾何 Frobenius は各因子の次数2で $q$ 倍、次数0で1倍。

   [エタールKünneth公式](#thm-eto9-kunneth) の Galois 整合性により次数2は $(2,0)$ と $(0,2)$ の二成分で、各々 $q\cdot1=q$ 倍、行列は $qI_2$。

   次数4は $(2,2)$ のみなので $q^2$ 倍となる。

   最高次のねじり付き群 $H^4(S,L(2))$ ではさらに $q^{-2}$ を掛けて作用は恒等となり、トレースが Galois 作用を保つことと整合する。
<!-- solution-end -->

## 7. まとめ

固有性があれば普通のコホモロジーだけで双対性を記述できます。固有でない場合は片側に固有支持を使います。積多様体の群は外積で分解し、部分多様体の類との積を最高次で評価すると交わりの情報が得られます。対角線の類が双対基底で表せることは、写像のグラフとの交わりを線形代数に翻訳する準備です。次講では Frobenius の跡と有限体上の点数を結び付けます。

## 参考文献

J. S. Milne, [Lectures on Etale Cohomology](https://www.jmilne.org/math/CourseNotes/LEC.pdf), v2.21, 2013. §16（Gysin写像）、§18–19（固有支持・有限性・l進係数）、§21 Theorem 21.1（比較）、§22 Theorem 22.1（積）、§23（サイクル類）、§24 Theorem 24.1（双対性）。一般定理の構成は同書に譲り、本講ではその仮定を確認して具体計算、Frobeniusの双対行列、外積の符号、対角類の展開を導出した。
