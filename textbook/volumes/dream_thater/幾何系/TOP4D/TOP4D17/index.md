# TOP4D17 Freedmanの存在定理：unimodular form・KSの整合

これまで、既に存在する4次元多様体から交叉形式を計算してきました。今回は逆向きです。整数行列を先に指定して、その行列を交叉形式に持つ閉多様体を作れるでしょうか。さらに、位相的接束の障害を表す Kirby–Siebenmann 不変量も同時に指定できるでしょうか。

前提は [TOP4D2](../TOP4D2/index.md)、[TOP4D3](../TOP4D3/index.md)、[TOP4D6](../TOP4D6/index.md)、[TOP4D16](../TOP4D16/index.md) です。存在を得る問題と、得られた多様体の同相型を決める問題は別です。本講では前者を扱います。

## 1. 実現問題の入力

$L$ を有限階数の自由アーベル群とし、[整数対称双線形形式](../TOP4D2/index.md#def-top4d2-integral-form) $Q:L\times L\to\mathbb Z$ を考えます。整数基底を $e_1,\ldots,e_n$、行列を $P=(Q(e_i,e_j))_{i,j=1}^n$ とします。以下、形式の元とその整数列座標を同じ記号で表します。双線形性から $Q(x,y)=x^{\mathsf T}Py$ です。

単模性とは、整数双対 $L^*=\operatorname{Hom}(L,\mathbb Z)$ への写像 $x\mapsto Q(x,-)$ が同型となることです。ここで横棒は第二変数を動かすことを表し、第一変数 $x$ は固定します。双対基底で像の第 $j$ 座標を取ると

$$
Q(x,e_j)=\sum_{i=1}^n x_iP_{ij}=(P^{\mathsf T}x)_j.
$$

従ってこの写像の行列は $P^{\mathsf T}=P$ です。整数逆行列があれば行列式の積が1になり、逆に $\det P=\pm1$ なら余因子公式で整数逆行列が得られます。これが単模性を判定する理由です。実数上での非退化性（行列式が非零）より強い条件です。階数0では空行列の行列式を1と約束します。

$M$ が閉向き付き単連結位相4多様体なら、[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) により、その交叉形式はこの条件を満たします。単連結性から $H_1(M;\mathbb Z)=0$ であり、[係数還元の議論](../TOP4D3/index.md#prop-top4d3-integral-reduction) と同じ普遍係数・Poincaré双対の議論で $H_2(M;\mathbb Z)$ は有限階数の自由群です。従ってねじれ部分を捨てる必要はありません。本講では二次ホモロジー上の交叉形式と、Poincaré双対でそれに対応する二次コホモロジー上の形式を同じ $Q_M$ と表します。

二つの形式が等長であるとは、整数群の同型によってすべての二変数の値が保存されることです。同型の行列を $T$ とすれば $T$ とその逆は整数行列であり、保存条件は $Q'(x,y)=Q(Tx,Ty)$、すなわち $P'=T^{\mathsf T}PT$ です。[整数合同](../TOP4D2/index.md#prop-top4d2-congruence) に対応します。

[整数形式の偶奇](../TOP4D2/index.md#def-top4d2-parity) は自己交叉の偶奇で決まり、[符号数](../TOP4D1/index.md#def-top4d1-signature) $\sigma(Q)$ は実数に拡張した形式の正方向数から負方向数を引いた値です。最後の入力 $k\in\mathbb Z/2$ は [Kirby–Siebenmann不変量](../TOP4D3/index.md#def-top4d3-ks) の希望値です。これは二次のスピン障害とは別の四次の障害類の評価で、$\operatorname{ks}(M)$ と書きます。

例えば $P=(2)$ なら双対への写像は整数 $x$ を $2x$ に送るため、1が像に入らず全射ではありません。実数上で可逆でも単模ではありません。従って本講で扱う閉単連結多様体の交叉形式にはなりません。一方 $P=(1)$ は整数双対への写像が恒等写像なので単模であり、基底元の自己交叉が1なので奇形式です。これに $k=1$ を指定してもよいかは、行列式だけでは判断できません。

## 2. どの形式を実現できるか

偶単模形式の符号数は8の倍数です（整数格子の標準結果。Milnor–Husemoller, *Symmetric Bilinear Forms*, Chapter II の偶単模形式の符号数の合同式を外部入力とします）。従って偶形式の場合には $\sigma(Q)/8$ は整数として計算できます。

<a id="thm-top4d17-freedman-existence"></a>

<!-- formal-statement-start -->
> **定理（Freedmanの存在定理）**
>
> $L$ を有限階数の自由アーベル群、$Q$ をその上の整数対称単模双線形形式、$k\in\mathbb Z/2$ とする。$Q$ が偶形式ならば

$$
k=\sigma(Q)/8\bmod 2
$$

> を仮定する。$Q$ が奇形式ならば $k$ に追加条件を課さない。
>
> このとき閉向き付き単連結位相4多様体 $M$ が存在し、$H_2(M;\mathbb Z)$ と $L$ の間に交叉形式を保つ同型があり、$\operatorname{ks}(M)=k$ となる。
<!-- formal-statement-end -->

外部入力：Freedman, *The topology of four-dimensional manifolds* (1982), Theorem 1.5 の存在部分。一般の閉位相多様体についての現代の記述は Freedman–Quinn, *Topology of 4-Manifolds* (1990), Theorem 10.1、および [Friedl–Nagel–Orson–Powell (2025), Theorem 12.2, p.93](https://nyjm.albany.edu/m/2025/6.htm) を参照します。原論文の記述と現代の定式化の間には非コンパクト位相4多様体の平滑化に関する Quinn の結果が介在します。

この定理の全証明は円板埋込みと位相4次元の構成理論を必要とします。ここではその存在部分を定理として使い、代数的入力から閉多様体を得る機構の一部を次節で追います。特に奇形式で二つの $k$ を指定できるという主張を、単なる手術障害零の計算で置き換えません。

## 3. 形式から閉多様体へ：構成の見取り図

[標構付き絡み目](../TOP4D4/index.md#def-top4d4-framed-link) の [絡み行列](../TOP4D4/index.md#def-top4d4-linking-matrix) として、対称整数行列 $P$ の対角を標構の整数、非対角を異なる成分の絡み数に対応させます。任意の対称整数行列はこのような絡み行列として作れます。具体的には $n$ 個の自明な円から始め、各組について他の成分と離れた小球内で符号付きの一回の絡みを繰り返し入れます。[二成分間の絡み数](../TOP4D4/index.md#def-top4d4-linking-number) は交差の符号和の半分なので、同符号の交差二つを一組加えるごとに $+1$ または $-1$ だけ変わります。他の組の絡み数は変わりません。最後に各成分の標構を対角値に指定します。

4円板にこの標構付き絡み目に沿って2ハンドルを付けたコンパクト多様体を $W$ とします。[1ハンドルなしの2ハンドル体の基底](../TOP4D4/index.md#thm-top4d4-handle-basis) と [2ハンドル体の交叉行列](../TOP4D4/index.md#thm-top4d4-intersection-matrix) により $H_2(W;\mathbb Z)\cong\mathbb Z^n$ で交叉行列は $P$ です。4円板は単連結であり、2ハンドルの付着は基本群に新しい生成元を追加せず関係を課すだけなので $W$ も単連結です。

単模性を仮定すると、[境界の第1ホモロジー群の計算](../TOP4D6/index.md#thm-top4d6-boundary-cokernel) により

$$
H_1(\partial W;\mathbb Z)
\cong\mathbb Z^n/P\mathbb Z^n=0.
$$

ここで $P\mathbb Z^n$ は $P$ の整数列座標への作用の像です。単模性によって $P^{-1}$ も整数行列なので、この像は $\mathbb Z^n$ 全体です。従って [境界が整数ホモロジー3球面となる行列条件](../TOP4D6/index.md#prop-top4d6-homology-sphere-test) により $Y=\partial W$ は整数ホモロジー3球面です。これは $S^3$ と同相という意味ではありません。

ここで別の深い外部入力を使います。任意の閉向き付き整数ホモロジー3球面はコンパクト可縮位相4多様体の境界になります（Freedman 1982, Theorem 1.4′; Freedman–Quinn, Corollary 9.3C; 2025年概説書 Lemma 9.6 の証明）。可縮とは恒等写像を定値写像へホモトープできることです。充填を $C$ とし、$\partial C$ を $Y$ と向きを保って同一視します。$-C$ は $C$ の向きを逆にしたものです。境界の誘導向きが反対になるように

$$
M=W\cup_Y(-C)
$$

と貼り合わせます。境界のカラー近傍（境界と半開区間の積）を合わせると貼合せ面の近傍は $Y\times(-\varepsilon,\varepsilon)$ となり、閉向き付き位相多様体になります。$W$ と $-C$ をそれぞれ反対側のカラーへ少し広げた開集合を $U,V$ とすると、それぞれ $W,C$ に変形収縮し、交わりは $Y$ に変形収縮します。$Y$ は連結な3多様体なのでこれらは弧状連結です。

可縮性から $\pi_1(C)=1$ であり、[van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) をこの開被覆に適用します。両側の基本群が自明なので、自由積も、境界から来る関係で割った商群も自明です。従って $\pi_1(M)=1$ です。$Y$ が単連結である必要はありません。

同じ開被覆に対する整数係数の [Mayer–Vietoris完全列](../../ATOP/ATOP20/index.md#thm-atop20-mayer-vietoris) の該当部分は

$$
0=H_2(Y)\longrightarrow H_2(W)\oplus H_2(C)
\longrightarrow H_2(M)\longrightarrow H_1(Y)=0.
$$

$H_2(C)=0$ なので、中央の包含誘導写像

$$
i_*:H_2(W;\mathbb Z)\to H_2(M;\mathbb Z)
$$

は完全性から単射かつ全射です。

交叉形式を比較する際には、滑らかな多様体に対する横断交叉の定理を位相多様体 $M$ 全体へそのまま適用しません。$O=\operatorname{int}W$ と置くと、境界カラーにより $O\hookrightarrow W$ はホモトピー同値です。

$O$ は $M$ と $W$ の二重化 $DW=W\cup_Y(-W)$ の共通の向き付き開部分です。

[コンパクト支持の Poincaré 双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) で、基底 $[\Sigma_i]$ の $O$ における代表の双対を $\alpha_i\in H_c^2(O;\mathbb Z)$ とします。

開包含 $\iota:O\hookrightarrow X$（$X=M$ または $DW$）に対して、切除による支持付き類の延長を $\iota_!$ と書きます。これは小さい空間から大きい空間への写像です。

双対写像を $D_X,D_O$ とすると、[開包含に対する双対写像の構成](../../ATOP/ATOP36/index.md#atop36-duality-construction) により

$$
D_X(\iota_!\alpha_i)=\iota_*D_O(\alpha_i).
$$

ここで $\iota_*$ はホモロジーの包含誘導写像です。

二つの類の支持を含むコンパクト集合 $K\subset O$ を取れば、cup積も $K$ に支持を持ちます。切除と評価の自然性により、$[X]$ を $K$ 上の相対基本類へ移して評価すると

$$
\langle \iota_!\alpha_i\smile \iota_!\alpha_j,[X]\rangle
=\langle \alpha_i\smile\alpha_j,[O]_K\rangle.
$$

ここで $[O]_K\in H_4(O,O\setminus K;\mathbb Z)$ は指定した向きの相対基本類です。右辺は共通の開部分だけで決まり、$X$ に依存しません。[ホモロジー類の交叉対](../../ATOP/ATOP42/index.md#def-atop42-intersection-pairing) の定義と、$Q_W$ は二重化の交叉形式を引き戻したものだという [2ハンドル体の交叉行列](../TOP4D4/index.md#thm-top4d4-intersection-matrix) の設定から、

$$
Q_M(i_*[\Sigma_i],i_*[\Sigma_j])
=Q_W([\Sigma_i],[\Sigma_j])=P_{ij}.
$$

$i_*$ は同型なのでこれが $M$ の整数基底での交叉行列です。従って任意の単模形式を持つ閉単連結位相4多様体が一つ得られます。

ただしこの議論だけでは奇形式でどちらの $k$ が実現したかは確定しません。指定された $k$ の実現は [Freedmanの存在定理](#thm-top4d17-freedman-existence) の追加の結論です。前講の [good group に対する4次元位相手術](../TOP4D16/index.md#thm-top4d16-top-surgery) は既に与えられた次数1正規写像を改良する定理でした。今回はそのような写像を最初から仮定せず、形式を実現する構成を扱っています。

## 4. どの組が実現可能か

<a id="prop-top4d17-realizable-pairs"></a>

<!-- formal-statement-start -->
> **命題（交叉形式とKSの実現条件）**
>
> $Q$ を有限階数自由アーベル群上の整数対称双線形形式、$k\in\mathbb Z/2$ とする。この組が閉向き付き単連結位相4多様体の交叉形式（等長な形式を同一視する）とKS不変量として実現するための必要十分条件は、$Q$ が単模であり、さらに偶形式の場合は

$$
k=\sigma(Q)/8\bmod 2
$$

> を満たすことである。奇形式の場合は $k=0,1$ のどちらも許される。
<!-- formal-statement-end -->

### 証明の見取り図

必要性は多様体の双対性と、偶形式のときに位相スピンとなることから導きます。十分性は存在定理そのものです。

<!-- proof-start -->
### 証明

実現する $M$ があるとします。[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity) によって $Q_M$ は単模であり、等長な $Q$ も単模です。

$Q$ が偶なら、Poincaré双対でコホモロジーへ移した形式についても、任意の $x\in H^2(M;\mathbb Z)$ で $Q_M(x,x)\equiv0\pmod2$ です。

係数還元を

$$
\rho:H^2(M;\mathbb Z)\to H^2(M;\mathbb Z/2)
$$

と書き、$w_2$ を安定な位相的接束の第二Stiefel–Whitney類、$[M]_2$ を二元係数の基本類とします。$\smile$ はcup積、山括弧はコホモロジー類の基本類への評価です。

TOP4D3 第5節で扱った位相版 Wu 公式（滑らかな場合の公式をそのまま仮定するのではなく、位相版を外部入力とする）により

$$
\langle w_2\smile\rho x,[M]_2\rangle
= Q_M(x,x)\bmod 2=0.
$$

[単連結4次元多様体の係数還元](../TOP4D3/index.md#prop-top4d3-integral-reduction) により、任意の $a\in H^2(M;\mathbb Z/2)$ に対し $\rho x=a$ となる整数類 $x$ が存在します。従って

$$
\langle w_2\smile a,[M]_2\rangle=0
\quad\text{（全ての }a\in H^2(M;\mathbb Z/2)\text{）}.
$$

二元係数の中間次数の交叉対が非退化であることから $w_2=0$ です。ここでは滑らかなスピン構造の存在を仮定していません。

[位相スピン4多様体のKSと符号数](../TOP4D3/index.md#thm-top4d3-ks-signature) を適用すると $\sigma(M)$ は8の倍数で、

$$
k=\operatorname{ks}(M)=\sigma(M)/8\bmod2
=\sigma(Q)/8\bmod2
$$

となります。最後の等号は [整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence) により形式の等長が実数上の正負方向数を保存するためです。奇形式ではこの位相スピンの場合の式を適用する仮定がありません。

逆に単模性と、偶形式の場合の合同式を仮定すれば [Freedmanの存在定理](#thm-top4d17-freedman-existence) の入力条件が全て成立します。指定された $Q,k$ を持つ多様体が存在します。
<!-- proof-end -->

## 5. 具体例と誤った逆推論

[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) $H$ は行列式 $-1$、自己交叉 $2ab$、正負方向各1なので偶単模で $\sigma=0$ です。実現可能な $k$ は0だけです。球面の積 $S^2\times S^2$ が実現例です。二つの因子に対応する球面はそれぞれ平行移動した代表と交わらず、相互には正に一回交わるため、自己交叉0、相互交叉1の行列 $H$ が得られます。

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) により正定値 $E_8$ は行列式1、符号数8です。従って $k=1$ のみが実現します。TOP4D3 ではこの形式を持つ多様体の存在を仮定してKSを計算しましたが、今は存在が保証されました。KS非零なので滑らかな構造は存在しません。

$P=(1)$ は奇単模です。$k=0$ は複素射影平面が実現します。[複素射影空間の整数係数コホモロジー環](../../ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring) で $m=2$ とすれば、二次の生成元 $h$ について $\langle h^2,[\mathbb{CP}^2]\rangle=1$ となり、交叉形式は $(1)$ です。滑らかなのでKSは0です。$k=1$ も [Freedmanの存在定理](#thm-top4d17-freedman-existence) で実現されます。KSは同相不変量なので、この二つの多様体は同相ではありません。この議論では同じ組の実現がただ一つであるとはまだ示していません。

| 形式 | 行列式 | 符号数 | 偶奇 | 許されるKS |
|---|---:|---:|---|---|
| 階数0 | 1 | 0 | 偶 | 0 |
| $H$ | -1 | 0 | 偶 | 0 |
| $E_8$ | 1 | 8 | 偶 | 1 |
| $-E_8$ | 1 | -8 | 偶 | 1 |
| $(1)$ | 1 | 1 | 奇 | 0, 1 |
| $(2)$ | 2 | 1 | 偶 | なし |

階数0では全ての自己交叉は零なので偶です。$-E_8$ では $-1\equiv1\pmod2$ なので向きの反転でKSの値は変わりません。

KSが0であることは滑らかな構造の存在の必要条件ですが、十分条件ではありません。正定値とは実数に拡張した交叉形式が零でない全てのベクトルに正の自己交叉値を与えることです。負定値は同じ範囲のベクトルで自己交叉値が負となることです。滑らかな場合には次の制約が加わります。

<a id="thm-top4d17-donaldson-diagonalization"></a>

<!-- formal-statement-start -->
> **定理（Donaldsonの対角化定理）**
>
> 閉向き付き単連結滑らかな4多様体の整数交叉形式が正定値ならば、整数基底を選んで行列を単位行列にできる。負定値ならば単位行列の負にできる。
<!-- formal-statement-end -->

外部入力： [Friedl–Nagel–Orson–Powell (2025), Theorem 8.11](https://nyjm.albany.edu/m/2025/6.htm)。ここでは単連結の場合だけを述べ、ゲージ理論を用いる正定値側の証明は扱いません。負定値側は向きを反転した多様体 $-M$ の交叉形式が $-Q_M$ になること（[整数交叉格子の単模性](../../ATOP/ATOP42/index.md#thm-atop42-unimodularity)）から正定値側に帰着します。$-Q_M$ の行列が $I_n$ となる整数基底では、$Q_M$ の行列は $-I_n$ です。

例えば $E_8\oplus E_8$（二つの $E_8$ ブロックの間の交叉は零とする直和）は [E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) から正定値偶単模形式で、符号数は $8+8=16$ です。[交叉形式とKSの実現条件](#prop-top4d17-realizable-pairs) によりKSは $16/8\equiv0\pmod2$ です。正の階数の単位行列は奇形式なので、[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence) からこの偶形式とは等長になりません。

従って [Donaldsonの対角化定理](#thm-top4d17-donaldson-diagonalization) により滑らかな実現は排除されます。本講の存在定理を滑らかな存在定理と読み替えてはいけません。

## 6. 演習

<a id="ex-top4d17-a1"></a>

### TOP4D17-A1 単模性を先に確認する

- Level: A

行列 $P=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ と $k=0$ の組が実現するか判定せよ。

<!-- solution-start -->
**詳細解答**

[偶形式の対角判定](../TOP4D2/index.md#prop-top4d2-parity-test) で対角はともに偶数なので偶形式です。しかし行列式は $2\cdot2-1\cdot1=3$ です。整数双対への写像は整数逆行列を持たず単模ではありません。[交叉形式とKSの実現条件](#prop-top4d17-realizable-pairs) の第一条件に反するので、$k$ の値にかかわらず実現しません。
<!-- solution-end -->

<a id="ex-top4d17-a2"></a>

### TOP4D17-A2 双曲形式

- Level: A

$H$ と $k=1$ の組について、単模性、偶奇、符号数を計算し実現可能性を判定せよ。

<!-- solution-start -->
**詳細解答**

[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) の行列式は $0-1=-1$ なので単模です。整数座標 $(a,b)$ の自己交叉は $2ab$ なので偶です。$I_2$ を2次単位行列、$\lambda$ を固有値を求めるための変数とすると、特性多項式は

$$
\det(\lambda I_2-H)
=\det\begin{pmatrix}\lambda&-1\\-1&\lambda\end{pmatrix}
=\lambda^2-1.
$$

従って固有値は $1,-1$ です。実対称行列なので、[符号数](../TOP4D1/index.md#def-top4d1-signature) の計算では正負固有値を重複度込みで数えます。従って $\sigma=1-1=0$ です。[交叉形式とKSの実現条件](#prop-top4d17-realizable-pairs) は $k=0/8=0$ を要求するので、指定の $k=1$ は実現しません。
<!-- solution-end -->

<a id="ex-top4d17-a3"></a>

### TOP4D17-A3 負定値側

- Level: A

$-E_8$ を実現する場合のKSを求めよ。滑らかな実現は可能か。

<!-- solution-start -->
**詳細解答**

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) より $-E_8$ は偶単模で符号数 $-8$ です。行列式も $(-1)^8\det E_8=1$ です。[交叉形式とKSの実現条件](#prop-top4d17-realizable-pairs) から $k=-8/8=-1\equiv1\pmod2$ だけが許されます。存在は保証されますが、[KS不変量](../TOP4D3/index.md#def-top4d3-ks) が非零なので滑らかな構造はありません。
<!-- solution-end -->

<a id="ex-top4d17-a4"></a>

### TOP4D17-A4 奇形式での選択

- Level: A

$P=\operatorname{diag}(1,-1)$ について実現できる $k$ をすべて求めよ。符号数だけで判定してよいか。

<!-- solution-start -->
**詳細解答**

対角行列の行列式は $1\cdot(-1)=-1$ なので単模です。第一基底元の自己交叉が1なので奇形式です。固有値は $1,-1$ で符号数0ですが、偶形式でないので $\sigma/8$ の合同条件は課されません。[Freedmanの存在定理](#thm-top4d17-freedman-existence) から $k=0,1$ の両方が実現します。符号数が同じ $H$ とはこの点で異なります。
<!-- solution-end -->

<a id="ex-top4d17-b1"></a>

### TOP4D17-B1 充填のホモロジー

- Level: B

$W$ を一個の4円板に標構付き2ハンドルのみを付けた向き付き滑らかな4多様体とし、交叉行列を $H$ とする。境界を可縮位相4多様体 $C$ で充填できることを説明し、閉多様体 $M=W\cup_{\partial W}(-C)$ の基本群と第二ホモロジー群を求めよ。

<!-- solution-start -->
**詳細解答**

$\det H=-1$ で整数逆行列を持ち、実際 $H^{-1}=H$ です。[境界の第1ホモロジー群](../TOP4D6/index.md#thm-top4d6-boundary-cokernel) は $\mathbb Z^2/H\mathbb Z^2=0$ です。[境界が整数ホモロジー3球面となる行列条件](../TOP4D6/index.md#prop-top4d6-homology-sphere-test) と第3節の可縮充填定理により $C$ を取れます。

$W$ は4円板に2ハンドルを付けたので単連結であり、$C$ は可縮なので単連結です。第3節のカラーを使った開被覆に [van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) を適用して $\pi_1(M)=1$ を得ます。境界の $H_1,H_2$ はともに零、$H_2(C)=0$ なので [Mayer–Vietoris完全列](../../ATOP/ATOP20/index.md#thm-atop20-mayer-vietoris) から

$$
0\longrightarrow H_2(W)\oplus0\longrightarrow H_2(M)
\longrightarrow0
$$

を得ます。[1ハンドルなしの2ハンドル体の基底](../TOP4D4/index.md#thm-top4d4-handle-basis) で $H_2(W)=\mathbb Z^2$ だから $H_2(M)\cong\mathbb Z^2$ です。第3節と同じ包含誘導同型によって交叉行列は $H$ のままです。偶形式で符号数0なので、[交叉形式とKSの実現条件](#prop-top4d17-realizable-pairs) によりKSは0に固定されます。
<!-- solution-end -->

<a id="ex-top4d17-b2"></a>

### TOP4D17-B2 直和と符号数

- Level: B

非負整数 $p,q,r$ に対して $Q=E_8^{\oplus p}\oplus(-E_8)^{\oplus q}\oplus H^{\oplus r}$ を考える。ここで $\oplus$ は異なるブロック間の交叉を零とする直和、上付き $\oplus p$ は同じ形式を $p$ 個並べること（0個なら空形式）を表す。階数、行列式、符号数、実現できるKSを求めよ。すべて0の場合も含めよ。

<!-- solution-start -->
**詳細解答**

各ブロックの階数は8,8,2ですから階数は $8p+8q+2r$ です。この形式のブロック対角行列を $P$ とします。ブロック対角行列の行列式は積なので、[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) と [双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) の計算から

$$
\det P=1^p1^q(-1)^r=(-1)^r.
$$

自己交叉は各ブロックでの偶数の和なので偶形式です。正方向数は $8p+r$、負方向数は $8q+r$ であるため、

$$
\sigma(Q)=(8p+r)-(8q+r)=8(p-q).
$$

[交叉形式とKSの実現条件](#prop-top4d17-realizable-pairs) により $k=p-q\bmod2$ だけが実現し、$p-q$ が偶数なら0、奇数なら1です。$p=q=r=0$ なら空形式で階数0、行列式1、符号数0、KSは0です。
<!-- solution-end -->

<a id="ex-top4d17-b3"></a>

### TOP4D17-B3 一つの奇ブロックが加わるとき

- Level: B

$Q=E_8\oplus(1)$ の階数、行列式、偶奇、符号数を計算せよ。実現可能なKSを求め、KSによる滑らかさの判定と[Donaldsonの対角化定理](#thm-top4d17-donaldson-diagonalization)による判定を比較せよ。

<!-- solution-start -->
**詳細解答**

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) により階数は $8+1=9$、行列式は $1\cdot1=1$ で単模です。$E_8$ の方向の自己交叉は偶数ですが、最後の基底元の自己交叉は1です。従って全体は奇形式です。両ブロックは正定値なので正方向9、負方向0、符号数9です。

[Freedmanの存在定理](#thm-top4d17-freedman-existence) により $k=0$ と $k=1$ のどちらも実現します。$9/8$ の余りを計算してKSを決めるのは誤りです。$k=1$ の実現には滑らかな構造がありません。

$k=0$ の実現についてはKS障害が消えますが、[Donaldsonの対角化定理](#thm-top4d17-donaldson-diagonalization) により滑らかな実現はこの場合も排除されます。正定値の階数9の滑らかな交叉形式なら整数合同で単位行列 $I_9$ になるはずです。

一方、$E_8\oplus(1)$ の自己交叉が1の元は $(0,1),(0,-1)$ の2個だけです。

実際、元を $(x,t)\in\mathbb Z^8\oplus\mathbb Z$ と書き、$Q_{E_8}$ を $E_8$ ブロックの双線形形式とすると、自己交叉は

$$
Q((x,t),(x,t))=Q_{E_8}(x,x)+t^2.
$$

$x\ne0$ なら第一項は正の偶数なので2以上です。従って自己交叉1には $x=0$ が必要で、残る式 $t^2=1$ の整数解は $t=\pm1$ です。

$I_9$ では整数列座標 $z=(z_1,\ldots,z_9)^{\mathsf T}$ に対して自己交叉は $\sum_{j=1}^9 z_j^2$ です。和が1になるには一つの座標だけが $\pm1$、残りが全て0である必要があるので、各標準基底とその負の18個です。

[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence) の証明にある整数格子の全単射は各自己交叉値の元を一対一に対応させるので、両形式は整数合同ではありません。従ってKSの値にかかわらず滑らかな構造はありません。
<!-- solution-end -->

<a id="ex-top4d17-c1"></a>

### TOP4D17-C1 存在と一意性を区別する

- Level: C

次の四組の実現可能性を判定せよ。

1. $(E_8\oplus H,0)$
2. $(E_8\oplus H,1)$
3. $(E_8\oplus(-E_8)\oplus H,0)$
4. $(\operatorname{diag}(1,-1),1)$

各実現可能な組について第二Betti数、Euler標数を求めよ。さらに、組2と同じ組を持つ別の多様体が与えられたとき、本講だけで同相を結論できるか説明せよ。

<!-- solution-start -->
**詳細解答**

[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) と [双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) のブロックごとの計算を使います。組1と2の形式は階数10、行列式 $1\cdot(-1)=-1$、偶形式です。正方向 $8+1=9$、負方向1なので $\sigma=8$ です。[交叉形式とKSの実現条件](#prop-top4d17-realizable-pairs) は $k=1$ を要求します。組1は不可能、組2は実現可能です。

組3は階数 $8+8+2=18$、行列式 $1\cdot1\cdot(-1)=-1$、偶形式です。正方向9、負方向9で符号数0です。KSは0に固定され、指定と一致するので実現可能です。

組4は階数2、行列式 $-1$、第一基底元の自己交叉1で奇形式です。符号数0ですが、奇形式なので $k=1$ の指定は許されます。

閉向き付き単連結4多様体の有理Betti数は $b_0=b_4=1$、$b_1=b_3=0$ です。[閉向き付き4次元多様体のEuler標数](../TOP4D1/index.md#prop-top4d1-euler-duality) により $\chi=2+b_2$ です。$b_2$ は形式の階数なので組2,3,4 の $(b_2,\chi)$ はそれぞれ $(10,12),(18,20),(2,4)$ です。

組2について存在定理は少なくとも一つの実現を保証しますが、二つの実現の間に同相を作るとは述べていません。[単連結5次元位相 h-cobordism の積性](../TOP4D16/index.md#cor-top4d16-simply-connected) は、そのようなコボルディズムが既に存在すれば使えます。しかし同じ交叉形式とKSを持つことから適切なコボルディズムが存在するという論証がまだ必要です。それが次講の分類の課題です。
<!-- solution-end -->

## 参考文献

- Freedman, [The topology of four-dimensional manifolds](https://doi.org/10.4310/jdg/1214437136), J. Differential Geom. 17 (1982), Theorems 1.4′, 1.5.
- Freedman–Quinn, [Topology of 4-Manifolds](https://www.jstor.org/stable/j.ctt7ztz2d), Princeton Mathematical Series 39 (1990), Corollary 9.3C, Theorem 10.1.
- Friedl–Nagel–Orson–Powell, [The foundations of four-manifold theory in the topological category](https://nyjm.albany.edu/m/2025/6.htm), NYJM Monographs 6 (2025), Lemma 9.6, Theorem 12.2.
- Milnor–Husemoller, *Symmetric Bilinear Forms*, Springer (1973), Chapter II.
