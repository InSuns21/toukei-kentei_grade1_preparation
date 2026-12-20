# DIFF4D6 ASD変形複体・楕円性・仮想次元と指数

## 1. 方程式と同値関係を同時に線形化する

前講では [ASD接続でのYang–Mills二次変分](../DIFF4D5/index.md#prop-diff4d5-second-variation) が $4\|d_A^+a\|_2^2$ になることを確認しました。二次変分が零である方向は解の候補ですが、ゲージ変換によって生じる見かけの変化も含まれています。この二種類を分離します。

$M$ は連結な閉向き付き滑らかなRiemann 4多様体、$P\to M$ は滑らかな右主 $SU(2)$ 束とし、$A$ は滑らかなASD接続とします。

随伴束 $\operatorname{ad}P$ のファイバーは実3次元のLie環 $\mathfrak{su}(2)$ です。$\Omega^j$ はその束に値を持つ滑らかな $j$ 形式の空間と略記し、$\Omega^{2,+}$ は星の固有値 $+1$ の2形式の空間です。

係数内積は前講と同じ $-\operatorname{tr}(XY)$ です。点ごとの形式の内積を積分した実 $L^2$ 内積を $(\cdot,\cdot)_2$ と書きます。

外積の略記は前講と同じです。

$$
e^{ij}=e^i\wedge e^j,\qquad dx^{ij}=dx^i\wedge dx^j.
$$

平坦4トーラスの例では座標周期を $2\pi$ とし、$dx^j$ が正の正規直交余接基底になる計量・向きを取ります。

[ゲージ作用の微分](../DIFF4D4/index.md#prop-diff4d4-gauge-derivative) は零形式 $u$ を $d_Au$ に移します。一方 [曲率の差](../../GBG/GBG12/index.md#prop-gbg12-curvature-variation) を自己双対成分へ射影すれば

$$
F_{A+ta}^+=t\,d_A^+a+t^2\pi_+(a\wedge a).
$$

ここで $d_A^+=\pi_+d_A$、$\pi_+=(I+*)/2$ です。$t$ は接続を動かす実パラメータ、$d_A$ は $t$ を固定して基底座標を微分する作用素です。一般の滑らかな解の曲線を $A(t)=A+ta+o(t)$ とし、$a$ を $t=0$ での速度とします（剰余は空間の $C^1$ ノルムで考えます）。曲率の差の公式を $A(t)-A$ に適用し、$t$ で割って $t\to0$ とすれば、二次項は消え、$d_A^+a=0$ を得ます。ただし二次の項があるため、この線形条件だけで曲線が実際に存在するとはいえません。

二つの線形写像が連続して現れ、最初の写像の像が次の写像の核に含まれるとき、これらは複体を作ります。ASDの仮定がこの性質を保証します。

<a id="def-diff4d6-complex"></a>

<!-- formal-statement-start -->
> **定義（ASD変形複体）**  
> 閉向き付きRiemann 4多様体上の滑らかな右主 $SU(2)$ 束の滑らかなASD接続 $A$ に対して、随伴束値の滑らかな形式空間上の次の実線形微分作用素の列をASD変形複体と呼ぶ。

$$
0\longrightarrow\Omega^0
\xrightarrow{d_A}\Omega^1
\xrightarrow{d_A^+}\Omega^{2,+}
\longrightarrow0.
$$

> この列は $d_A^+d_A=0$ を満たす。
<!-- formal-statement-end -->

**複体となる理由**。局所共変外微分の定義（[GBG11](../../GBG/GBG11/index.md#def-gbg11-local-covariant-exterior)）で、零形式 $u$ に対し $d_Au=du+Au-uA$ です。もう一度共変外微分を作用させると

$$
d_A^2u=d(du+Au-uA)
+A\wedge d_Au+d_Au\wedge A.
$$

$d^2u=0$、$d(Au)=dA\,u-A\wedge du$、$d(uA)=du\wedge A+u\,dA$ です。従って外微分部分は $dA\,u-A\wedge du-du\wedge A-u\,dA$ となります。後二項を展開すると

$$
A\wedge du+A\wedge Au-A\wedge uA,
$$

$$
du\wedge A+Au\wedge A-uA\wedge A
$$

となるので、$du$ を含む二項はそれぞれ相殺されます。さらに $-A\wedge uA$ と $Au\wedge A$ も相殺されます。残る項をまとめると

$$
d_A^2u=(dA+A\wedge A)u-u(dA+A\wedge A)
=[F_A,u].
$$

星は形式だけに作用するため、自己双対射影を取ると

$$
d_A^+d_Au=[F_A^+,u]=0.
$$

<!-- definition-example-start: def-diff4d6-complex -->
**定義の確認**。平坦4トーラスの自明 $SU(2)$ 束で $A=0$ とします。曲率は零なのでASDです。例えば $u=T\sin x^1$（$T\in\mathfrak{su}(2)$ は定数、座標周期 $2\pi$）なら

$$
du=T\cos x^1dx^1,\qquad d(du)=0.
$$

従って $d^+du=0$ です。任意の零形式についても $d^2=0$ なので列は複体となります。
<!-- definition-example-end -->

ASDでない接続では $[F_A^+,u]$ が残ることがあります。例えば前講のトーラスの非ASD接続で $[T,u]\ne0$ となる定数 $u$ を選べば、$d_A^+d_Au=\cos x^1[T,u](dx^{12}+dx^{34})/2$ となり零ではありません。よって同じ列を無条件に複体として扱うことはできません。

## 2. 最高階微分だけで列を調べる

複体の各作用素に対して、最高階微分を余接ベクトル $\xi$ で置き換えて得られる線形写像を主記号とします（[Dirac作用素の主記号](../DIFF4D3/index.md#prop-diff4d3-symbol) と同じ規約 $\partial_j\mapsto i\xi_j$ です）。$i$ を含む記号はファイバーを複素化して考えますが、元の微分作用素は実線形です。

ASD変形複体で最高階に現れるのは通常の外微分です。接続の係数との積は零階なので記号には現れません。非零の余接ベクトルに対し記号の列が完全、すなわち各位置で直前の像と次の核が一致するとき、複体は楕円複体です。

<a id="thm-diff4d6-symbol"></a>

<!-- formal-statement-start -->
> **定理（ASD変形複体の記号完全性）**  
> 閉向き付きRiemann 4多様体上の滑らかな右主 $SU(2)$ 束の滑らかなASD接続に対し、変形複体は楕円複体である。各非零余接ベクトル $\xi$ での二つの主記号は

$$
\sigma(d_A)(\xi)u=i\xi u,
$$

$$
\sigma(d_A^+)(\xi)a=i\pi_+(\xi\wedge a).
$$

> これらが作る列は両端を含め完全である。
<!-- formal-statement-end -->

### 証明の見取り図

$\xi$ を正規直交基底の第一方向へ取ります。外積はその方向の成分を消し、残り三方向を自己双対2形式の三つの独立な方向へ移します。

<!-- proof-start -->
### 証明

一点で $e^1=\xi/|\xi|$ を取り、正の正規直交余接基底 $e^1,\ldots,e^4$ に延長します。$\xi$ は非零なのでこの選択ができます。係数の随伴束ファイバーを固定して、$a=\sum_{j=1}^4e^j a_j$ と書きます。$a_j$ は複素化したLie環の元です。

$$
\xi\wedge a=|\xi|(e^{12}a_2+e^{13}a_3+e^{14}a_4).
$$

[2形式の自己双対直交分解](../DIFF4D1/index.md#prop-diff4d1-splitting) で得た正規直交基底を

$$
v_2=(e^{12}+e^{34})/\sqrt2,\quad
v_3=(e^{13}-e^{24})/\sqrt2,
$$

$$
v_4=(e^{14}+e^{23})/\sqrt2
$$

と置くと、

$$
\pi_+(\xi\wedge a)=\frac{|\xi|}{\sqrt2}
(v_2a_2+v_3a_3+v_4a_4).
$$

$v_2,v_3,v_4$ は独立なので右辺が零となる条件は $a_2=a_3=a_4=0$ です。そのとき $a=e^1a_1$ は $i\xi u$ の形（$u=a_1/(i|\xi|)$）で表せます。従って中央の核は直前の像と一致します。

また任意の自己双対2形式 $\sum_{j=2}^4v_jb_j$ に対し、$a_j=\sqrt2 b_j/(i|\xi|)$ と選べば第二記号の像になります。第一記号は $\xi\ne0$ のため単射です。両端と中央で完全性が成立しました。
<!-- proof-end -->

ファイバーの実次元を数えると $3,12,9$ です。記号の完全性から $12=3+9$ となります。しかしこれは一点での線形代数であり、微分方程式の大域的な解空間の次元が0だという意味ではありません。大域的な解は以下で調べます。

## 3. ゲージ方向を除いた線形問題

第1節の [ASD変形複体](#def-diff4d6-complex) で、零形式の核は接続を動かさない無限小ゲージ変換です。中央では線形化したASD条件を満たすものをゲージ方向で割ります。終端では第二作用素の像で割るため、線形方程式の右辺として実現できない方向を測ります。このように線形写像の終域をその像で割った商を余核と呼びます。中央の商が定義できるのは複体条件で $\operatorname{im}d_A\subset\ker d_A^+$ となるためです。

定義例では外微分の逆向きの演算も使います。[余微分と随伴関係](../../GA/GA6/index.md#prop-ga6-adjoint) と同じく、$d_A^*$ は $d_A$ の $L^2$ 形式随伴です。すなわち滑らかな形式について

$$
(d_A\alpha,\beta)_2=(\alpha,d_A^*\beta)_2
$$

を満たす演算です。$\alpha$ の次数を $j$ とすると $\beta$ の次数は $j+1$ です。

自明接続ではLie環の各係数に [余微分](../../GA/GA6/index.md#def-ga6-codifferential) $d^*=-*d*$（4次元）を適用します。特に平坦座標で $a=\sum_j a_jdx^j$ なら、周期性により部分積分の境界項が消え、

$$
(du,a)_2=-\left(u,\sum_j\partial_j a_j\right)_2.
$$

従って $d^*a=-\sum_j\partial_j a_j$ です。ここで $\partial_j$ は他の座標を固定した $x^j$ の偏微分を表します。

<a id="def-diff4d6-cohomology"></a>

<!-- formal-statement-start -->
> **定義（ASD変形複体のコホモロジー）**  
> 滑らかなASD接続の変形複体に対し、実ベクトル空間を

$$
H_A^0=\ker d_A,\qquad
H_A^1=\ker d_A^+/\operatorname{im}d_A,
$$

$$
H_A^2=\Omega^{2,+}/\operatorname{im}d_A^+
$$

> と定める。中央の商はゲージ方向を除いた一次変形、終端の商は線形化した曲率方程式の余核を表す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d6-cohomology -->
**定義の確認**。連結な平坦4トーラスの自明接続 $A=0$ では $d_A=d$ です。$H_A^0$ は定数の $\mathfrak{su}(2)$ 値関数なので実次元3です。

例えば $a=Tdx^1$ は閉じていて $d^+a=0$ です。$T\ne0$ のとき第一座標の一周で積分すると $2\pi T$ となるため、周期的な零形式の微分にはなりません。従って $H_A^1$ の非零元を与えます。

さらに $T\ne0$ として $\eta=T(dx^{12}+dx^{34})$ を取ります。[2形式の自己双対・反自己双対への分解](../DIFF4D1/index.md#prop-diff4d1-splitting) から $*\eta=\eta$ であり、定数係数なので $d^*\eta=-*d\eta=0$ です。任意の1形式 $a$ について

$$
(d^+a,\eta)_2=(da,\eta)_2=(a,d^*\eta)_2=0
$$

です。$\eta\ne0$ なので $\eta$ 自身は $d^+$ の像に入れず、$H_A^2$ の非零元を与えます。
<!-- definition-example-end -->

商の代表を選ぶには、DIFF4D4の [Coulomb切片](../DIFF4D4/index.md#def-diff4d4-coulomb-slice) を線形問題に使います。$(d_A^+)^*$ は自己双対2形式から1形式へ移す形式随伴です。自己双対の $\eta$ について

$$
(\pi_+d_Aa,\eta)_2=(d_Aa,\eta)_2
$$

なので $(d_A^+)^*\eta=d_A^*\eta$ です。ゲージ条件を方程式に組み合わせます。

[Sobolev完備化された接続空間](../DIFF4D4/index.md#def-diff4d4-sobolev-gauge) と同じく $H^s$ は弱微分を次数 $s$ まで $L^2$ で持つ切断の空間です。ここでは線形問題だけなので整数 $s\ge1$ から考えます。

<a id="def-diff4d6-operator"></a>

<!-- formal-statement-start -->
> **定義（ゲージ固定ASD線形作用素）**  
> 閉向き付きRiemann 4多様体上の滑らかなASD接続 $A$ に対し、実線形作用素

$$
D_A=d_A^*\oplus d_A^+:
\Omega^1\longrightarrow\Omega^0\oplus\Omega^{2,+}
$$

> をゲージ固定ASD線形作用素とする。Sobolev版では整数 $s\ge1$ に対し、定義域を $H^s$、値域を対応する $H^{s-1}$ の直和とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d6-operator -->
**定義の確認**。平坦トーラスの自明接続で $a=T\cos x^1dx^1$ とします。滑らかな1形式なので各Sobolev次数に属します。余微分は $d^*a=-\partial_1(T\cos x^1)=T\sin x^1$ です。一方 $da=-T\sin x^1dx^1\wedge dx^1=0$。従って $D_0a=(T\sin x^1,0)$ です。第二成分は自己双対2形式空間の零元です。
<!-- definition-example-end -->

有界実線形作用素 $L:X\to Y$ の余核は終域 $Y$ を像 $L(X)$ で割った商 $\operatorname{coker}L=Y/L(X)$ です。像が閉じ、核と余核が有限次元となる有界線形作用素がFredholm作用素です。ここでの楕円性は、第一階作用素の主記号がすべての非零余接ベクトルで可逆であることを指します。

<a id="thm-diff4d6-fredholm"></a>

<!-- formal-statement-start -->
> **定理（ゲージ固定ASD作用素の核・余核）**  
> 閉向き付きRiemann 4多様体上の滑らかな右主 $SU(2)$ 束の滑らかなASD接続に対し、整数 $s\ge1$ のSobolev版の $D_A$ は楕円Fredholm作用素であり、

$$
\ker D_A\cong H_A^1,\qquad
\operatorname{coker}D_A\cong H_A^0\oplus H_A^2.
$$

> 特に三つのコホモロジー空間は有限次元である。
<!-- formal-statement-end -->

### 証明の見取り図

二つの記号を同時に使えば、全成分を検出できます。核ではCoulomb条件により商の代表が一意になり、余核では複体条件により二つの成分が直交して分離します。

<!-- proof-start -->
### 証明

[Coulomb切片の定義](../DIFF4D4/index.md#def-diff4d4-coulomb-slice) の後で確認したように、$d_A^*$ の主記号は $-i\iota_{\xi^\sharp}$ です。$\xi^\sharp$ は計量で余接ベクトル $\xi$ に対応する接ベクトル、$\iota_{\xi^\sharp}a=a(\xi^\sharp)$ は1形式への代入です。先ほどの平坦座標の余微分の最高階部分 $-\sum_j\partial_j a_j$ に $\partial_j\mapsto i\xi_j$ を適用しても同じ記号が得られます。[記号完全性の証明](#thm-diff4d6-symbol) と同じ正規直交基底で書けば

$$
\sigma(D_A)(\xi)a=
\left(-i|\xi|a_1,\,
\frac{i|\xi|}{\sqrt2}\sum_{j=2}^4v_ja_j\right).
$$

$\xi\ne0$ で各係数を一意に回収できるため可逆です。よって $D_A$ は楕円作用素です。

ここで閉多様体上の滑らかな係数の楕円微分作用素のFredholm定理を外部入力とします。対応するSobolev空間間の像は閉じ、核と余核は有限次元です。核および形式随伴の弱い核は滑らかで、余核は形式随伴の核と同一視できます。DIFF4D4の楕円正則性と同じく、一般のベクトル束上の楕円解析が必要です（Donaldson–Kronheimer, The Geometry of Four-Manifolds, §4.2）。

まず $a\in\ker d_A^+$ を滑らかとします。[DIFF4D4の演習B2](../DIFF4D4/index.md#ex-diff4d4-b2) のゲージ軌道成分の分離により $a=d_Au+b$、$d_A^*b=0$ と分解できます。滑らかな右辺から楕円正則性で $u,b$ も滑らかです。複体条件により $d_A^+b=d_A^+a-d_A^+d_Au=0$ なので $b\in\ker D_A$ です。同じ類を表す二つの切片上の代表の差が $d_Au$ なら

$$
0=(d_A^*d_Au,u)_2=\|d_Au\|_2^2
$$

となり、差は零です。よって $H_A^1$ と核は同型です。

余核の直交分解はまず $H^1$ から $L^2$ への作用素で考えます。一般の整数 $s\ge1$ では楕円正則性により $H^{s-1}$ の右辺に対する $H^1$ 解が $H^s$ に属するため、同じ滑らかな余核代表が使えます。

次に形式随伴は

$$
D_A^*(u,\eta)=d_Au+(d_A^+)^*\eta.
$$

交差項は複体条件により

$$
(d_Au,(d_A^+)^*\eta)_2=(d_A^+d_Au,\eta)_2=0.
$$

従ってこの和が零であることは各項が零であることと同値です。第一の核は $H_A^0$ です。第二の核は $H_A^2$ の直交代表になります。

その理由を確かめるため、任意の滑らかな $\eta\in\Omega^{2,+}$ に対して $(0,\eta)$ を閉じた像 $\operatorname{im}D_A$ とその直交補へ分解します。この分解には[閉部分空間への射影と直交分解](../../../解析系/F0/F0-02C1A/index.md#thm-f0-02c1a-orthogonal-decomposition)を用います。値域の実Hilbert空間は $L^2$ で、Fredholm性によって像は閉じています。

直交補の元 $(u',\eta')$ は上で見た通り

$$
d_Au'=0,\qquad (d_A^+)^*\eta'=0
$$

を満たします。第二成分を比較すると $\eta=d_A^+a+\eta'$ です。

楕円正則性から $\eta'$ は滑らかです。また

$$
D_Aa=(0,\eta)-(u',\eta')
$$

が滑らかなため $a$ も滑らかです。従って滑らかな形式の商でも代表が得られます。

もし $\eta'$ がさらに $d_A^+$ の像に入れば、随伴の核であることから自身と直交してノルム零になります。よって代表は一意です。これで余核の同型も示され、Fredholm性から三つの空間の有限次元性が従います。
<!-- proof-end -->

## 4. 指数は何を数えているのか

実線形Fredholm作用素の指数は核の実次元から余核の実次元を引いた整数です。ここでは $h_A^j=\dim_{\mathbb R}H_A^j$ と置きます。[核と余核の同型](#thm-diff4d6-fredholm) を使えば

$$
\operatorname{ind}_{\mathbb R}D_A=h_A^1-h_A^0-h_A^2.
$$

この値を変形問題の仮想次元とします。複体のEuler標数 $h_A^0-h_A^1+h_A^2$ とは符号が反対です。

指数の位相的計算にはAtiyah–Singer指数定理を使います。必要な形は、閉向き付き滑らかな4多様体上の実の階数 $r$ の向き付きEuclidベクトル束 $V$ に計量接続を入れた作用素 $d_\nabla^*\oplus d_\nabla^+$ について

$$
\operatorname{ind}_{\mathbb R}(d_\nabla^*\oplus d_\nabla^+)
=-2\langle p_1(V),[M]\rangle
-\frac r2(\chi(M)+\sigma(M)).
$$

ここで $p_1$ は第一Pontryagin類（実ベクトル束の複素化の第二Chern類の負）、$[M]$ は向きの基本類、$\chi$ はEuler標数、$\sigma$ は交叉形式の符号数です。[4次元多様体の符号数とEuler標数の関係](../../TOP4D/TOP4D1/index.md#prop-top4d1-signature-relations) での $b_1$ は第一Betti数、$b_2^\pm$ は実交叉形式の正・負の慣性指数です。この自己双対側の指数公式を外部定理として引用します（Donaldson–Kronheimer, The Geometry of Four-Manifolds, §4.2）。接続がASDかどうかは指数公式の適用条件ではありません。ASDの仮定はこれを複体のコホモロジーと結び付けるときに使います。

符号を検算するため、まず随伴束の第一Pontryagin類の評価を基本表現の第二Chern数に変換します。$V=\operatorname{ad}P$ では曲率は $X\mapsto[F_A,X]$ と作用します。係数の跡を $\operatorname{tr}_{\rm ad}$、基本表現の跡を $\operatorname{tr}$ と区別します。

<a id="prop-diff4d6-adjoint-p1"></a>

<!-- formal-statement-start -->
> **命題（SU(2)随伴束のPontryagin数）**  
> 閉向き付き滑らかな4多様体上の滑らかな右主 $SU(2)$ 束 $P$ に対し、基本表現での第二Chern数を $k(P)$ とする。このとき

$$
\langle p_1(\operatorname{ad}P),[M]\rangle=-4k(P).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

基本表現のLie環の基底を $T_a$（$a=1,2,3$）とし、[GBG28の規格化](../../GBG/GBG28/index.md#def-gbg28-eta) と同じ

$$
[T_a,T_b]=\sum_c\varepsilon_{abc}T_c,\qquad
-\operatorname{tr}(T_aT_b)=\delta_{ab}/2
$$

を使います。$\varepsilon_{abc}$ は完全反対称記号で $\varepsilon_{123}=1$、$\delta_{ab}$ は添字が等しいとき1、それ以外で0です。$\operatorname{ad}(T_a)$ は交換子 $X\mapsto[T_a,X]$ を表します。$X=\sum_b v_bT_b$ と展開すると第 $c$ 成分は $\sum_b\varepsilon_{abc}v_b$ です。これは標準の実3次元座標の単位ベクトル $e_a$ とのベクトル積 $v\mapsto e_a\times v$ の第 $c$ 成分に一致します。ここでのベクトル積は微分形式の外積とは別の演算です。従って $e_a\times(e_b\times v)=e_b(e_a\cdot v)-\delta_{ab}v$ を使うと

$$
\operatorname{ad}(T_a)\operatorname{ad}(T_b)
=e_be_a^{\mathsf T}-\delta_{ab}I_3.
$$

跡を取ると $\delta_{ab}-3\delta_{ab}=-2\delta_{ab}$ です。従って基底の全組で基本表現の跡の4倍となり、双線形性から任意の係数に対して

$$
\operatorname{tr}_{\rm ad}(\operatorname{ad}X\operatorname{ad}Y)
=4\operatorname{tr}(XY).
$$

特に $F_A=\sum_a F^aT_a$（$F^a$ は実2形式）と書いて代入すれば

$$
\operatorname{tr}_{\rm ad}(\operatorname{ad}F_A\wedge\operatorname{ad}F_A)
=4\operatorname{tr}(F_A\wedge F_A).
$$

Chern–Weil理論の第二Chern形式の規格化（[GBG26](../../GBG/GBG26/index.md#def-gbg26-chern-number) の直前の展開）を、跡零の複素化随伴表現にも適用します。Pontryagin類はその第二Chern類の負なので

$$
\langle p_1(V),[M]\rangle
=-\frac1{8\pi^2}\int_M
\operatorname{tr}_{\rm ad}(\operatorname{ad}F_A\wedge\operatorname{ad}F_A).
$$

上の跡の関係を入れます。[SU(2)束の第二Chern数](../../GBG/GBG26/index.md#def-gbg26-chern-number) によって積分を $k(P)$ で表すと、結論は $-4k(P)$ です。整数特性類と微分形式の一致は前講で指定したChern–Weil理論の入力です。
<!-- proof-end -->

<a id="thm-diff4d6-index"></a>

<!-- formal-statement-start -->
> **定理（SU(2) ASD変形問題の仮想次元）**  
> 連結な閉向き付きRiemann 4多様体上の滑らかな右主 $SU(2)$ 束の滑らかなASD接続 $A$ に対し、

$$
\operatorname{ind}_{\mathbb R}D_A
=8k(P)-3(1-b_1(M)+b_2^+(M)).
$$

> ここで $b_1$ は第一Betti数、$b_2^+$ は中間次元交叉形式の正の慣性指数である。
<!-- formal-statement-end -->

### 証明の見取り図

随伴束の階数3とPontryagin数を指数公式へ入れ、Euler標数と符号数をBetti数で書き直します。

<!-- proof-start -->
### 証明

外部指数公式の $V$ を $\operatorname{ad}P$ とします。共役作用は内積を保ち、$SU(2)$ は連結なので向きも保ちます。従って階数3の向き付きEuclid束という仮定を満たします。[随伴束のPontryagin数](#prop-diff4d6-adjoint-p1) を代入すると

$$
\operatorname{ind}_{\mathbb R}D_A
=8k(P)-\frac32(\chi(M)+\sigma(M)).
$$

[4次元多様体のEuler標数と符号数の関係](../../TOP4D/TOP4D1/index.md#prop-top4d1-signature-relations) より、連結性と[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality)（整数係数の同型から階数を比較）を使い

$$
\chi=2-2b_1+b_2^++b_2^-,
\qquad \sigma=b_2^+-b_2^-.
$$

加えれば $\chi+\sigma=2(1-b_1+b_2^+)$ です。これを代入すると主張の式になります。
<!-- proof-end -->

例えば $S^4$ では $b_1=b_2^+=0$ です。前講の向き反転したBPST接続は $k=1$ なので指数は $8-3=5$ です。これは中心4方向とスケール1方向を持つことと整合しますが、全ての解がBPSTの形に分類されるという主張ではありません。

平坦4トーラスでは $b_1=4$、$b_2^+=3$、自明束で $k=0$ なので指数は0です。自明接続については実際に

$$
h_A^0=3,\qquad h_A^1=12,\qquad h_A^2=9
$$

となります。確認のため、$D_0a=0$ とすると $d^*a=0$ であり、$da$ は反自己双対です。各Lie環係数について

$$
da\wedge da=d(a\wedge da)
$$

なので積分は零です。反自己双対性からその積分は負のノルムの二乗となるため、$da=0$ です。

[調和性の判定](../../GA/GA6/index.md#thm-ga6-energy) により各係数は調和1形式です。平坦トーラスで調和形式の係数は定数（各係数の通常のLaplacianが零で、部分積分により勾配も零）なので $4\cdot3=12$ です。

自己双対2形式 $\eta$ についても、条件

$$
(d^+)^*\eta=d^*\eta=0
$$

と $d^*\eta=-*d\eta$ から $d\eta=0$ が従います。同じ理由で定数自己双対2形式となり、次元は $3\cdot3=9$ です。実際 $12-3-9=0$ で一致します。

## 5. 仮想次元と実際の局所次元

[既約接続の定義](../DIFF4D4/index.md#def-diff4d4-stabilizer) では安定化群が中心 $\{\pm I\}$ だけです。そのLie環は零です。平行切断 $u$ は点ごとの指数 $\exp(tu)$ で接続を固定する一パラメータ群を与えるため、既約なら $H_A^0=0$ となります。逆に $SU(2)$ の連結基底では [安定化群とホロノミー](../DIFF4D4/index.md#prop-diff4d4-holonomy) によって非中心の固定元が存在すれば、ホロノミーはその元と可換な対角円周群に含まれ、そのLie環から非零の平行切断が得られます。従ってこの場合は逆も成り立ちます。

$H_A^2=0$ なら曲率の線形化の余核が零であり、非線形方程式を局所的に解くための全射性が得られます。

<a id="thm-diff4d6-regular"></a>

<!-- formal-statement-start -->
> **定理（既約かつ余核零のASD解の局所次元）**  
> 連結な閉向き付きRiemann 4多様体上の滑らかな右主 $SU(2)$ 束の滑らかなASD接続 $A$ が既約で、$H_A^2=0$ とする。整数 $s\ge3$ のSobolev完備化で、$A$ を中心とする十分小さいCoulomb切片内のASD解集合は、$A$ の近傍で滑らかな有限次元多様体である。その実次元は

$$
\dim_{\mathbb R}\ker D_A=\operatorname{ind}_{\mathbb R}D_A.
$$
<!-- formal-statement-end -->

### 証明の見取り図

Coulomb条件とASD条件を組み合わせた写像を作り、その微分が全射になることを示します。核と直交補に分け、直交補を核の変数の滑らかな関数として解きます。

<!-- proof-start -->
### 証明

$H^s$ の随伴束値1形式 $a$ を入力とし、

$$
\Phi(a)=\bigl(d_A^*a,\ d_A^+a+\pi_+(a\wedge a)\bigr)
$$

と置きます。値域は零形式と自己双対2形式の $H^{s-1}$ の直和です。[DIFF4D4のSobolev完備化](../DIFF4D4/index.md#def-diff4d4-sobolev-gauge) で確認した $s\ge3$ の積評価から二次項は連続な双線形写像を対角に制限したものであり、$\Phi$ は滑らかです。

$\Phi(0)=0$ です。$D\Phi(0)$ は入力の1形式 $a$ に関する微分で、空間座標についての $d_A$ とは異なります。

二次項はある定数 $C>0$ によって

$$
\|\Phi(a)-D_Aa\|_{H^{s-1}}\le C\|a\|_{H^s}^2
$$

と評価できます。残差を $\|a\|_{H^s}$ で割ると零に収束します。従って $D\Phi(0)=D_A$ です。

[ゲージ固定ASD作用素の核・余核](#thm-diff4d6-fredholm) と二つの仮定から余核は零であり、像は閉じているので $D_A$ は全射です。Hilbert空間 $H^s$ を有限次元の核 $K$ とその $H^s$ 直交補 $W$ に分けます。$D_A|_W$ は単射で、任意の右辺の原像を核成分と直交補成分へ分ければ後者だけで同じ右辺になるため全射です。[有界逆定理](../../../解析系/FA/FA2/index.md#thm-fa2-bounded-inverse) によって逆は有界です。

$a=x+y$（$x\in K,\ y\in W$）と分解し、方程式を $\Phi(x+y)=0$ と書きます。Banach空間の陰関数定理（滑らかな写像の一方の変数についての偏微分が有界な同型なら、その変数を残りの変数の滑らかな関数として局所的に解けるという一般定理）を適用します。原点での $y$ に関する偏微分は $D_A|_W$ で可逆なので、零の近くで一意な滑らかな関数 $y=f(x)$ が得られます。これは[DIFF4D4の局所切片](../DIFF4D4/index.md#thm-diff4d4-local-slice) の縮小写像と同じ有界逆を用いる仕組みです。従って解集合は有限次元空間 $K$ の開近傍をパラメータとするグラフです。

$\Phi=0$ の第一条件がCoulomb条件、第二条件が前節の曲率展開によりASD条件です。よってこのグラフが切片内の解集合を与えます。余核零から $\dim K=\operatorname{ind}_{\mathbb R}D_A$ です。
<!-- proof-end -->

局所ゲージ商における実次元として使うには、切片近傍が安定化群による同一視以外を持たないという局所切片定理の商空間版を併せて用います（Donaldson–Kronheimer, §4.2 の既約部分の局所記述）。$SU(2)$ の中心は接続を自明に固定するため、この同一視は次元を変えません。

一方で可約解や余核が非零の解に同じ結論を適用することはできません。例えば平坦トーラスの自明接続の指数は0ですが、一次変形の次元は12です。非可換な定数行列 $X,Y$ で $a=Xdx^1+Ydx^2$ とすると、$d^*a=d^+a=0$ です。しかし非線形項は消えません。

[曲率の差の公式](../../GBG/GBG12/index.md#prop-gbg12-curvature-variation) をこの平坦接続に適用すると

$$
F_{ta}^+=\frac{t^2}{2}[X,Y](dx^{12}+dx^{34})
$$

となります。$[X,Y]\ne0$ なので $t\ne0$ では零になりません。切片内の直線が解の曲線にならないことが具体的に分かります。

## 6. 演習と詳細解答

<a id="ex-diff4d6-a1"></a>

### DIFF4D6-A1 複体条件の符号
- Level: A

ASDでない接続で $F_A^+=T(e^{12}+e^{34})$、零形式の点での値を $u=U$ とする。$[T,U]\ne0$ のとき $d_A^+d_Au$ を求めよ。

<!-- solution-start -->
**詳細解答**。[複体条件の計算](#def-diff4d6-complex) で $d_A^2u=[F_A,u]$ が成り立ちます。星と係数の交換子は可換なので

$$
d_A^+d_Au=[T,U](e^{12}+e^{34}).
$$

$e^{12}+e^{34}$ は非零、係数も非零なので合成は零ではありません。ASDの仮定を失うと複体条件も失われ得ます。
<!-- solution-end -->

<a id="ex-diff4d6-a2"></a>

### DIFF4D6-A2 非零余接ベクトルでの記号
- Level: A

$\xi=2e^1$、$a=e^1X+e^3Y$ とする。二つの記号を組にした $\sigma(D_A)(\xi)a$ を求めよ。

<!-- solution-start -->
**詳細解答**。[ゲージ固定作用素の記号](#thm-diff4d6-fredholm) で、縮約は $2X$ なので第一成分は $-2iX$。外積は $2e^{13}Y$ で、星は $*e^{13}=-e^{24}$ です。従って第二成分は

$$
i\pi_+(2e^{13}Y)=i(e^{13}-e^{24})Y.
$$

両成分が零なら $X=Y=0$ です。
<!-- solution-end -->

<a id="ex-diff4d6-a3"></a>

### DIFF4D6-A3 球面での仮想次元
- Level: A

$S^4$ の向きを固定し、$k(P)=2$ の束に滑らかなASD接続があるとする。仮想次元を求めよ。

<!-- solution-start -->
**詳細解答**。$b_1=b_2^+=0$ です。[SU(2) ASD変形問題の仮想次元](#thm-diff4d6-index) に代入すると

$$
8\cdot2-3(1-0+0)=13.
$$

これは実指数です。既約性と余核零をまだ仮定していないので、実際の局所次元が13とは断定できません。
<!-- solution-end -->

<a id="ex-diff4d6-a4"></a>

### DIFF4D6-A4 核と余核の次元
- Level: A

あるASD接続で $(h_A^0,h_A^1,h_A^2)=(1,9,2)$ とする。$D_A$ の核と余核の実次元、指数を求めよ。

<!-- solution-start -->
**詳細解答**。[核・余核の同型](#thm-diff4d6-fredholm) から核は9次元、余核は $1+2=3$ 次元です。よって実指数は $9-3=6$ です。$H_A^0$ と $H_A^2$ の両方が余核に寄与します。
<!-- solution-end -->

<a id="ex-diff4d6-b1"></a>

### DIFF4D6-B1 随伴表現の跡
- Level: B

$T_3$ の随伴作用を $(T_1,T_2,T_3)$ の基底で行列表示し、その二乗の跡と基本表現での跡の比を求めよ。

<!-- solution-start -->
**詳細解答**。$[T_3,T_1]=T_2$、$[T_3,T_2]=-T_1$、$[T_3,T_3]=0$ です。基底の像が列になるので

$$
\operatorname{ad}(T_3)=
\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix}.
$$

二乗は $\operatorname{diag}(-1,-1,0)$ で跡は $-2$ です。基本表現では $-\operatorname{tr}(T_3^2)=1/2$、従って比は4です。これは [随伴束のPontryagin数](#prop-diff4d6-adjoint-p1) の係数を一つの方向で検算したものです。
<!-- solution-end -->

<a id="ex-diff4d6-b2"></a>

### DIFF4D6-B2 向きの異なる複素射影平面
- Level: B

$\mathbb{CP}^2$ の複素向きでは $b_1=0$、交叉形式は $(1)$ とする。$k=1$ のASD問題の仮想次元を求めよ。向きを反転し、反転後の第二Chern数が1の束を改めて選んだ場合も求めよ。

<!-- solution-start -->
**詳細解答**。元の向きでは $b_2^+=1$ です。[SU(2) ASD変形問題の仮想次元](#thm-diff4d6-index) に代入すると $8-3(1+1)=2$ です。向き反転で交叉形式が $(-1)$ となり $b_2^+=0$、従って改めて $k=1$ を持つ束なら $8-3=5$ です。同じ束の向きだけを反転する場合は第二Chern数も符号反転するため、同じ入力 $k=1$ を使うことはできません。また指数の計算は指定のASD解の存在を保証しません。
<!-- solution-end -->

<a id="ex-diff4d6-b3"></a>

### DIFF4D6-B3 随伴の核の分離
- Level: B

ASD接続で $d_Au+(d_A^+)^*\eta=0$ を満たす滑らかな零形式 $u$ と自己双対2形式 $\eta$ がある。各項が零であることを、ノルムの平方を使って示せ。

<!-- solution-start -->
**詳細解答**。[ASD変形複体](#def-diff4d6-complex) の合成は零です。形式随伴の定義で

$$
(d_Au,(d_A^+)^*\eta)_2=(d_A^+d_Au,\eta)_2=0.
$$

従って与式の積分ノルムの二乗は

$$
0=\|d_Au\|_2^2+\|(d_A^+)^*\eta\|_2^2.
$$

両項は非負なのでそれぞれ零となります。滑らかな形式の積分ノルムが零なら恒等的に零です。よって $d_Au=0$ かつ $(d_A^+)^*\eta=0$ です。
<!-- solution-end -->

<a id="ex-diff4d6-c1"></a>

### DIFF4D6-C1 一次変形と実際の解の障害
- Level: C

平坦4トーラスの自明接続で $a=Xdx^1+Ydx^2$、$[X,Y]\ne0$ とする。$a$ が $H_A^1$ の非零元を与えることを示せ。さらに滑らかなASD接続の曲線 $A(t)=ta+t^2b+o(t^2)$ が滑らかな形式の $C^1$ ノルムで展開を持つと仮定すると矛盾することを示せ。

<!-- solution-start -->
**詳細解答**。$a$ は定数係数なので $da=d^*a=0$。従って [ゲージ固定ASD作用素の核・余核](#thm-diff4d6-fredholm) により切片内の一次変形です。$a\ne0$ だから核の非零元であり、対応する $H_A^1$ の類も非零です。

[曲率の差の公式](../../GBG/GBG12/index.md#prop-gbg12-curvature-variation) から、仮定した展開の自己双対曲率は

$$
F_{A(t)}^+=t^2(d^+b+\pi_+(a\wedge a))+o(t^2).
$$

$C^1$ での剰余なので外微分と二次積の剰余もこの次数に制御されます。ASDなら $t^2$ で割って極限を取ると

$$
d^+b=-\pi_+(a\wedge a)=-\eta,
$$

ただし $\eta=[X,Y](dx^{12}+dx^{34})/2$ です。$\eta$ は定数の自己双対2形式で非零、$d^*\eta=0$ です。両辺と $\eta$ の内積を取ると

$$
(d^+b,\eta)_2=(b,d^*\eta)_2=0,\qquad
(-\eta,\eta)_2=-\|\eta\|_2^2<0.
$$

矛盾です。従ってこの一次方向は指定の二次展開を持つASD解の曲線へ延長できません。余核が非零であると、二次の項がその方向に残り得ることが分かります。
<!-- solution-end -->

## 7. 次の問い

固定したASD解の近傍での解析と仮想次元を理解しました。次講では解の列がゲージ変換後にどのように収束するか、曲率が集中した点の近傍で何が起こるかを調べます。
