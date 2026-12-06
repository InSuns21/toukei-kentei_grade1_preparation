# ETO8 l進系・逆極限・曲線のコホモロジー

前講では有限係数のコホモロジー上で Frobenius の向きを決めました。しかし法 $\ell$ の跡だけでは整数としての点数を区別できません。法 $\ell^2,\ell^3,\ldots$ でも同じ計算を行い、結果を矛盾なくつなぎ合わせたいところです。本講ではその操作を構成し、滑らかな射影曲線のコホモロジーが有限次元のベクトル空間になる理由を調べます。

以下、$k=\mathbb F_q$、$q=p^f$、$p$ は素数、$f\ge1$、$K=\overline{k}$ とします。係数に使う素数 $\ell$ は $p$ と異なるものに固定し、$R_n=\mathbb Z/\ell^n\mathbb Z$（$n\ge1$）と置きます。

## 1. 有限段階をつなぐ

法9で得た答えが法3の答えと一致しなければ、両方を同じ整数の情報とみなせません。[互換な剰余列・逆極限](../../ANF/ANF9/index.md#def-anf9-inverse-limit) で学んだ考えを、整数の剰余だけでなく一般のアーベル群へ適用します。

群 $A_n$ と準同型 $u_n:A_{n+1}\to A_n$ が各 $n\ge1$ に与えられているとします。$m>n$ なら $u_{n,m}=u_n\circ\cdots\circ u_{m-1}$ と書き、$u_{n,n}=\mathrm{id}$ とします。このような列を逆系として扱います。[小さい積と等化子による極限の構成](../../../基礎論系/CAT/CAT2-04/index.md#thm-cat2-04-construction) をこの列に適用すると、極限は積の中の次の部分群として得られます。

$$
\varprojlim_n A_n
=\{(a_n)\in\prod_{n\ge1} A_n:\ a_n=u_n(a_{n+1})\}.
$$

座標ごとの和は互換条件を保ちます。また群 $B$ から互換な準同型 $h_n:B\to A_n$ が与えられると、$b\mapsto(h_n(b))_n$ は極限への唯一の準同型になります。これが極限の普遍性の具体形です。

$A_n=R_n$、$u_n$ を自然な剰余写像とすると、[Z_pと逆極限の同定](../../ANF/ANF9/index.md#thm-anf9-inverse-limit-isomorphism) を素数 $\ell$ に適用でき、

$$
\mathbb Z_\ell=\varprojlim_n R_n,\qquad
\mathbb Q_\ell=\mathbb Z_\ell[1/\ell]
$$

を得ます。後者の等式は [Z_pの単元とイデアル](../../ANF/ANF9/index.md#prop-anf9-dvr-structure) により、非零元が $\ell^a$ と単元の積に分かれるためです。例えば $\ell=3$ なら $-1$ は $(2,8,26,\ldots)$ に対応し、各成分を一段下に還元すると直前の成分に戻ります。

## 2. 逆極限と完全性

短完全列を逆極限に移すと核の計算は成分ごとにできますが、像の計算では互換な持ち上げが必要です。そこで、遠い段階から届く元の集合が安定する条件を調べます。

<a id="def-eto8-ml"></a>

<!-- formal-statement-start -->
> **定義（Mittag–Leffler条件）**
>
> アーベル群の逆系 $(A_n,u_n)_{n\ge1}$ が Mittag–Leffler 条件を満たすとは、各 $n$ に対してある $N\ge n$ が存在し、全ての $m\ge N$ について

$$
\operatorname{im}u_{n,m}=\operatorname{im}u_{n,N}
$$

> が成立することをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto8-ml -->
**定義の確認**。$A_n=\mathbb Z/4\mathbb Z$ を全段で取り、$u_n$ を2倍写像とします。固定した $n$ において、$m=n$ の像は全群、$m=n+1$ の像は $\{0,2\}$、$m\ge n+2$ の像は $\{0\}$ です。よって各 $n$ で $N=n+2$ を選べば条件を満たします。遷移写像の全射性は必要ありません。
<!-- definition-example-end -->

各 $A_n$ が有限群なら、固定した $n$ で像は減少する有限集合です。真の減少が有限回しか起こらないため条件を満たします。全ての $u_n$ が全射の場合にも、像が最初から $A_n$ に等しいので条件を満たします。

逆に $A_n=\mathbb Z$、$u_n(x)=2x$ とすると、像は $2^{m-n}\mathbb Z$ となり、$2^{m-n}$ は次の像に入らないため安定しません。

### 2.1 持ち上げの障害を表す群

積の元 $(a_n)$ が互換条件をどれだけ外れているかを、差の写像で測ります。逆極限はこの写像の核です。余核とは差写像の終域をその像で割った群です。指定した差 $b=(b_n)$ が像に入れば、その余核での類は零になります。したがって余核が零であることは、全ての指定差を実現できることと同値です。[左右導来関手](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-derived-functor) の意味でこの余核が一次右導来関手に一致することを利用します。

<a id="def-eto8-lim-one"></a>

<!-- formal-statement-start -->
> **定義（可算逆系の差写像と一次導来逆極限）**
>
> アーベル群の逆系 $(A_n,u_n)_{n\ge1}$ について準同型 $D_A$ と群 $\varprojlim^1 A_n$ を

$$
D_A:\prod_n A_n\longrightarrow\prod_n A_n,
\qquad (a_n)\longmapsto(a_n-u_n(a_{n+1}))_n,
$$

$$
\varprojlim\nolimits^1 A_n=\operatorname{coker}D_A
$$

> とする。この余核は逆極限関手の一次右導来関手に一致する。
<!-- formal-statement-end -->

最後の同定は [Stacks Project §15.88, Lemma 15.88.1](https://stacks.math.columbia.edu/tag/07KV) を引用しています。[左右導来関手](../../../基礎論系/CATB/CATB7-05/index.md#def-catb7-05-derived-functor) の一般論のうち、本講では可算逆系に対する具体式だけを使います。

<!-- definition-example-start: def-eto8-lim-one -->
**定義の確認**。全段 $A_n=\mathbb Z/4\mathbb Z$、$u_n=0$ なら $D_A(a)=a$ です。したがって核と余核は共に零群です。これは互換条件 $a_n=0a_{n+1}=0$ とも一致し、任意の指定差 $b_n$ に対して $a_n=b_n$ が解になります。
<!-- definition-example-end -->

<a id="thm-eto8-ml-vanishing"></a>

<!-- formal-statement-start -->
> **定理（Mittag–Leffler条件による一次導来逆極限の消滅）**
>
> アーベル群の可算逆系 $(A_n,u_n)_{n\ge1}$ が Mittag–Leffler 条件を満たせば

$$
\varprojlim\nolimits^1 A_n=0.
$$
<!-- formal-statement-end -->

全射の場合なら差の式を一段ずつ解けます。一般には安定した像だけを取り出し、その部分で全射性を回復します。

<!-- proof-start -->
### 証明

最初に全ての $u_n$ が全射の場合を扱います。任意の $b=(b_n)$ を取って $a_1=0$ とし、$a_n$ が選ばれたら $u_n(a_{n+1})=a_n-b_n$ を満たす $a_{n+1}$ を全射性で選びます。帰納的に全ての $n$ で $D_A(a)_n=b_n$ を得ます。

一般には $B_n=\operatorname{im}u_{n,m}$（$m$ は十分大）とします。隣接する二段 $n,n+1$ の像が共に安定するように同じ $m\ge n+1$ を選べば

$$
u_n(B_{n+1})
=u_n(\operatorname{im}u_{n+1,m})
=\operatorname{im}u_{n,m}=B_n.
$$

したがって $B_n$ への制限は全射です。商群 $C_n=A_n/B_n$ には誘導された遷移写像 $v_{n,m}:C_m\to C_n$ があり、固定した $n$ について十分大きい $m$ では $v_{n,m}=0$ です。実際、$u_{n,m}$ の像は $B_n$ に含まれます。

任意の $b=(b_n)\in\prod A_n$ の商群での像を $\bar b_n$ とし、

$$
c_n=\sum_{m\ge n}v_{n,m}(\bar b_m)
$$

と置きます。固定した $n$ について有限個の項以外は零なので、これは無限級数ではありません。$v_{n,n}=\mathrm{id}$ であり、合成則で

$$
v_{n,n+1}(c_{n+1})=\sum_{m\ge n+1}v_{n,m}(\bar b_m)
$$

となるため、差は $c_n-v_{n,n+1}(c_{n+1})=\bar b_n$ です。

各 $c_n$ の代表 $d_n\in A_n$ を選ぶと、$e=b-D_A(d)$ の全成分は $B_n$ に属します。$B_n$ の遷移写像は全射なので、最初の段落により $D_B(t)=e$ を満たす $t\in\prod B_n$ が存在します。すると $D_A(d+t)=b$ となります。よって $D_A$ は全射で、余核は零です。
<!-- proof-end -->

<a id="thm-eto8-exact"></a>

<!-- formal-statement-start -->
> **定理（逆極限の短完全性の十分条件）**
>
> 各段の短完全列 $0\to A_n\to B_n\to C_n\to0$ が逆系の遷移写像と可換であり、$(A_n)$ が Mittag–Leffler 条件を満たすとする。このとき

$$
0\to\varprojlim A_n\to\varprojlim B_n\to\varprojlim C_n\to0
$$

> は完全である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

単射性と中央の核の一致は成分ごとの完全性から従います。実際、極限の $B$ の元が $C$ の零元へ行くなら各成分は一意に $A_n$ の元に戻り、遷移写像の可換性と単射性からその列も互換です。

$c=(c_n)\in\varprojlim C_n$ を取ります。各段の全射性から持ち上げ $b_n\in B_n$ を選びます。その差 $b_n-u_n^B(b_{n+1})$ は $C_n$ で $c_n-u_n^C(c_{n+1})=0$ へ行くため、$A_n$ の一意な元 $e_n$ とみなせます。

[一次導来逆極限の消滅](#thm-eto8-ml-vanishing) によって $D_A(a)=e$ を満たす $a=(a_n)$ が取れます。$A_n$ を $B_n$ の部分群とみなせば

$$
(b_n-a_n)-u_n^B(b_{n+1}-a_{n+1})=e_n-D_A(a)_n=0.
$$

よって $(b_n-a_n)$ は互換であり、$c$ の持ち上げです。
<!-- proof-end -->

仮定を落とした反例を見ます。$0\to 2^n\mathbb Z\to\mathbb Z\to\mathbb Z/2^n\mathbb Z\to0$ を包含、恒等、剰余の遷移写像でつなぎます。左の極限は $\bigcap_n2^n\mathbb Z=0$、中央の極限は $\mathbb Z$、右は $\mathbb Z_2$ です。

右側の互換列として $c_n=\sum_{0\le 2j<n}2^{2j}\pmod{2^n}$ を取ります。法 $2^n$ で $3c_n\equiv-1$ です。実際、和の項数を $h=\lceil n/2\rceil$ とすれば $3\sum_{j=0}^{h-1}4^j=4^h-1$ であり、$2h\ge n$ だからです。整数 $a$ が全段でこの列を表すなら $3a+1$ が全ての $2^n$ で割り切れるため $3a+1=0$、しかし整数解はありません。左の像は安定せず、中央から右への極限の写像は全射になりません。

## 3. 有限係数のコホモロジーから l進係数へ

$X$ を $K$ 上のスキームとします。

[エタールコホモロジー](../ETO4/index.md#def-eto4-etale-cohomology) を $R_n$ の定数層について計算できます。

係数の還元 $R_{n+1}\to R_n$ はコホモロジーにも準同型を与えます。

$R_n$ の代わりに [有限係数のTate twist](../ETO5/index.md#def-eto5-tate-twist) $R_n(1)=\mu_{\ell^n}$ を使う場合、遷移写像は根を $\ell$ 乗する写像です。

$R_n(0)=R_n$ と書きます。$R_n(-1)$ は $R_n(1)$ の $R_n$ 線形双対です。ここでは代数閉体上なので原始 $\ell^n$ 乗根を基底として $R_n(1)$ を階数1の自由加群とみなせます。$\ell$ 乗による還元は

$$
R_{n+1}(1)/\ell^nR_{n+1}(1)\simeq R_n(1)
$$

を与えます。従って線形写像 $f:R_{n+1}(1)\to R_{n+1}$ の値を法 $\ell^n$ に還元すると、引数の代表の差 $\ell^n x$ に対する値 $\ell^n f(x)$ も零となるので、$R_n(1)\to R_n$ の線形写像が定まります。これを負の twist の遷移写像とします。

係数そのものについても $r=0,1,-1$ に対し

$$
\mathbb Z_\ell(r)=\varprojlim_n R_n(r),\qquad
\mathbb Q_\ell(r)=\mathbb Z_\ell(r)\otimes_{\mathbb Z_\ell}\mathbb Q_\ell
$$

と書きます（代数閉体上の係数の値として考えます）。以下では有限係数のエタールコホモロジーには添字 $\mathrm{et}$ を付け、極限で定める群には省略します。

<a id="def-eto8-adic-cohomology"></a>

<!-- formal-statement-start -->
> **定義（l進エタールコホモロジー）**
>
> $X$ を標数 $p$ の代数閉体上のスキーム、$\ell$ を $p$ と異なる素数、$i\ge0$ とする。$r=0,1,-1$ について、上記の係数還元写像を用いて

$$
H^i(X,\mathbb Z_\ell(r))=\varprojlim_n H^i_{\mathrm{et}}(X,R_n(r)),
$$

$$
H^i(X,\mathbb Q_\ell(r))=
H^i(X,\mathbb Z_\ell(r))\otimes_{\mathbb Z_\ell}\mathbb Q_\ell
$$

> とする。$r=0$ は通常の定数係数を表す。
<!-- formal-statement-end -->

$\mathbb Z_\ell$ の作用は、互換列 $z=(z_n)$ とコホモロジー類の互換列 $a=(a_n)$ の積を $(z_na_n)_n$ とすれば定まります。テンソル積で $\mathbb Q_\ell$ を取る操作は $\ell$ を可逆にすることであり、$\ell$ の冪で消える元は零になります。有限係数をいきなり $\mathbb Q_\ell$ にテンソル積すると零になります。実際、有限係数の元 $x$ は $\ell^n x=0$ を満たすので、

$$
x\otimes b=(\ell^n x)\otimes(b/\ell^n)=0
$$

です。従って順番が重要です。

<!-- definition-example-start: def-eto8-adic-cohomology -->
**定義の確認**。$X=\operatorname{Spec}K$、$i=0,r=0$ なら各段の群は $R_n$ で、遷移は剰余です。$\ell=3$ のとき $(2,8,26,\ldots)$ は互換な元であり、$z=2$ を作用させると $(1,7,25,\ldots)$ になります。これは $-2$ の剰余列です。従って整数係数の極限は $\mathbb Z_3$、さらに $\mathbb Z_3\otimes_{\mathbb Z_3}\mathbb Q_3$ は $a\otimes b\mapsto ab$ により $\mathbb Q_3$ と同型です。逆写像は $b\mapsto1\otimes b$ です。
<!-- definition-example-end -->

### 3.1 導来逆極限を使う理由

有限係数のコホモロジーを求める前に極限を取ってもよいのでしょうか。ここでは層の普通の逆極限とそのコホモロジーを同一視しません。有限段階で大域切断を導来し、その複体を導来逆極限に移します。ここで $R\varprojlim$ は逆極限関手の右導来関手を複体に適用したものです。

<a id="thm-eto8-milnor"></a>

<!-- formal-statement-start -->
> **定理（導来逆極限のコホモロジー完全列）**
>
> アーベル群のコチェイン複体の可算逆系 $(C_n^\bullet)$ と整数 $i$ に対して

$$
0\to\varprojlim\nolimits^1 H^{i-1}(C_n^\bullet)
\to H^i(R\varprojlim C_n^\bullet)
\to\varprojlim H^i(C_n^\bullet)\to0
$$

> が自然に完全である。
<!-- formal-statement-end -->

[Stacks Project §15.88, Lemmas 15.88.9–10](https://stacks.math.columbia.edu/tag/07KV) の導来逆極限の三角形を引用し、ここから完全列を導きます。

<!-- proof-start -->
### 証明

差写像を各次数に適用した写像を $D:\prod C_n^\bullet\to\prod C_n^\bullet$ とします。遷移写像が複体の写像であるため $D$ は微分と可換です。引用した Lemma 15.88.9 により $R\varprojlim C_n^\bullet$ はこの差写像の [写像錐](../../../基礎論系/CATB/CATB7-02/index.md#def-catb7-02-cone) を [シフト](../../../基礎論系/CATB/CATB7-02/index.md#def-catb7-02-shift) $[-1]$ でずらしたものです。ここで $D$ の添字 $n$ は逆系の段階を、複体の上付き次数 $i$ は微分が作用する次数を表し、両者は独立です。

積の微分は成分ごとに作用します。核も像も成分ごとに計算でき（像については各成分で原像を選ぶ）、積のコホモロジーはコホモロジーの積になります。[完全三角形のコホモロジー長完全列](../../../基礎論系/CATB/CATB7-04/index.md#thm-catb7-04-triangle-long-exact) をこの三角形に適用した該当部分は

$$
\prod_n H^{i-1}(C_n^\bullet)\xrightarrow{D}
\prod_n H^{i-1}(C_n^\bullet)\to H^i(R\varprojlim C_n^\bullet)
$$

$$
\to\prod_n H^i(C_n^\bullet)\xrightarrow{D}
\prod_n H^i(C_n^\bullet).
$$

完全性から中央への写像は左の差写像の余核を単射で写し、中央から右への写像の像は右の差写像の核です。[差写像と一次導来逆極限](#def-eto8-lim-one) および逆極限の具体式を適用して短完全列を得ます。
<!-- proof-end -->

特に $C_n^\bullet$ を [導来大域切断](../ETO4/index.md#def-eto4-etale-cohomology) $R\Gamma(X,R_n(r))$ を表す互換な複体とします。係数還元が導来圏で与える逆系を複体の逆系で表せることは [Stacks Project, Lemma 15.88.11](https://stacks.math.columbia.edu/tag/07KV) によります。このとき、各 $H^{i-1}_{\mathrm{et}}(X,R_n(r))$ が有限なら [Mittag–Leffler条件による消滅](#thm-eto8-ml-vanishing) が使えます。上の完全列の左項が消え、中央項と右項が同型になります。次節の曲線はこの有限性を満たします。

## 4. 曲線の有限係数群を調べる

ここから $C$ を $k$ 上の滑らかな幾何的連結射影曲線、$\bar C=C\times_k K$ とします。幾何的連結とは代数閉包への基底変換後にも連結であることです。滑らかさと連結性により $\bar C$ は整曲線です。$g$ は $\bar C$ の [曲線の種数](../../AG/AG3-11/index.md#def-ag3-11-genus) で、構造層の一次コホモロジーの $K$ 上の次元です。

$H^1$ の構造を知るために直線束を利用します。$\operatorname{Pic}^0(\bar C)$ は [Picard群](../ETO5/index.md#thm-eto5-picard-comparison) のうち次数0の直線束の同型類からなる部分群です。加法表記では $[m]$ は $m$ 倍写像、$G[m]$ は群 $G$ の $m$ 倍で零になる元の部分群です。

次数0の直線束を点として扱う代数多様体が Jacobian $J$ です。

ここでは $\bar C$ の Jacobian $J=\operatorname{Pic}^0_{\bar C/K}$ が次元 $g$ のアーベル多様体（滑らかで固有かつ連結な代数群）となり、$J(K)=\operatorname{Pic}^0(\bar C)$ であるという存在・比較定理を引用します。

$C$ が $k$ 上で定義されているため、右辺には [幾何ファイバーのGalois作用](../ETO7/index.md#def-eto7-galois-action) に対応する体の自己同型による直線束の作用があり、これを左辺にも移します。

[Stacks Project §44.6, Lemma 44.6.7](https://stacks.math.columbia.edu/tag/0B9R) および [§59.69](https://stacks.math.columbia.edu/tag/03RN) が出典です。

$\bar C$ は滑らかで連結なので既約であり、代数閉体上では閉点が $K$ 有理点なので、引用した Picard スキームの定理の有理点の仮定も満たします。

<a id="thm-eto8-finite-curve"></a>

<!-- formal-statement-start -->
> **定理（滑らかな射影曲線の有限係数コホモロジー）**
>
> $C$ を標数 $p$ の有限体 $k$ 上の滑らかな幾何的連結射影曲線、$\bar C$ を代数閉包 $K$ への基底変換、$g$ を種数、$J$ をその Jacobian とする。$\ell\ne p$ を素数、$n\ge1$ とし、$R_n(1)=\mu_{\ell^n}$ とする。このとき自然な同型

$$
H^0_{\mathrm{et}}(\bar C,R_n(1))=\mu_{\ell^n}(K),
$$

$$
H^1_{\mathrm{et}}(\bar C,R_n(1))\simeq J(K)[\ell^n],
\qquad H^2_{\mathrm{et}}(\bar C,R_n(1))\simeq R_n
$$

> があり、$i\ge3$ では $H^i_{\mathrm{et}}(\bar C,R_n(1))=0$ である。次数2の同型は直線束の Chern 類をその次数の剰余へ送る。さらに $J(K)[\ell^n]\simeq R_n^{2g}$ である。
<!-- formal-statement-end -->

これは [Stacks Project, Lemma 59.69.1](https://stacks.math.columbia.edu/tag/03RQ) の曲線計算を引用したものです。特に Jacobian の等分点群の構造と高次消滅は深い入力であり、本講で一般に証明するものではありません。次数1の同型を作る部分は [Kummer列の低次コホモロジー](../ETO5/index.md#thm-eto5-kummer-cohomology) から確かめられます。

<!-- proof-start -->
### 証明（次数1の同型と自然性）

[エタール大域切断と0次コホモロジーの同定](../ETO4/index.md#def-eto4-etale-cohomology) により $H^0_{\mathrm{et}}(\bar C,\mathbb G_m)=\mathbb G_m(\bar C)=K^\times$ です。固有で連結な滑らかな曲線の正則関数は定数であり、その非零元が単元になります。$K$ は代数閉体なので全ての単元に $\ell^n$ 乗根が存在します。

[Kummer列の低次コホモロジー](../ETO5/index.md#thm-eto5-kummer-cohomology) を $m=\ell^n$ で使うと

$$
0\to K^\times/(K^\times)^m
\to H^1_{\mathrm{et}}(\bar C,\mu_m)
\to\operatorname{Pic}(\bar C)[m]\to0.
$$

左項は零です。また $m[L]=0$ なら $m\deg L=0$ であり $\deg L\in\mathbb Z$ なので $\deg L=0$ です。従って右項は $J(K)[m]$ と一致します。

$m=\ell^{n+1}$ から $\ell^n$ への Kummer列の写像では、左の根の群に $\ell$ 乗、中央の $\mathbb G_m$ に $\ell$ 乗、右の $\mathbb G_m$ に恒等写像を置きます。

左の包含と $\ell$ 乗は可換です。中央から右への二つの経路は

$$
(z^\ell)^{\ell^n}=z^{\ell^{n+1}}
$$

となります。ここで $z$ は乗法群の局所切断です。

よって図式が可換です。

[Picard群とエタール1次コホモロジー](../ETO5/index.md#thm-eto5-picard-comparison) の同一視では中央の $\ell$ 乗が直線束の $\ell$ 倍に対応するため、上の同型の遷移写像は $[\ell]:J(K)[\ell^{n+1}]\to J(K)[\ell^n]$ です。

次数2では右側の $\mathbb G_m$ の恒等写像により、[有限係数の第一Chern類](../ETO5/index.md#def-eto5-first-chern) を作る $\operatorname{Pic}(\bar C)/\ell^{n+1}\operatorname{Pic}(\bar C)$ から下の段への写像は自然な商写像です。引用定理で次数2は次数の剰余と一致するので遷移写像は $R_{n+1}\to R_n$ です。いずれも体の自己同型による作用と可換です。
<!-- proof-end -->

### 4.1 Tate 加群と自由基底

$\ell^n$ 倍で零となる点を各段に取り、$\ell$ 倍によって前の段の点へ戻るように選びます。各等分点群は整数倍が法 $\ell^n$ の剰余だけで決まるので $R_n$ 加群です。互換な係数列 $z=(z_n)\in\mathbb Z_\ell$ と互換な点列 $P=(P_n)$ に対し $zP=(z_nP_n)_n$ と定めると、

$$
[\ell](z_{n+1}P_{n+1})=z_n[\ell]P_{n+1}=z_nP_n
$$

となります。最初の等号では $z_{n+1}$ の法 $\ell^n$ への還元が $z_n$ であり、$[\ell]P_{n+1}$ が $\ell^n$ 倍で零になることを使いました。この作用で逆極限は $\mathbb Z_\ell$ 加群になります。

<a id="def-eto8-jacobian-tate"></a>

<!-- formal-statement-start -->
> **定義（Jacobianのl進Tate加群）**
>
> $J$ を標数 $p$ の代数閉体 $K$ 上の滑らかな連結射影曲線の Jacobian とする。$\ell\ne p$ を素数として

$$
T_\ell J=\varprojlim_n J(K)[\ell^n],
\qquad u_n=[\ell],
$$

$$
V_\ell J=T_\ell J\otimes_{\mathbb Z_\ell}\mathbb Q_\ell
$$

> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto8-jacobian-tate -->
**定義の確認**。

種数1の曲線の Jacobian では [有限係数の曲線計算](#thm-eto8-finite-curve) により $J(K)[\ell^n]\simeq R_n^2$ です。

上の段の任意の $R_{n+1}$ 基底を選び、点 $P$ を座標 $(a,b)$ で表すと、$[\ell]P=0$ は $\ell a=\ell b=0$ が法 $\ell^{n+1}$ で成立することと同値です。従って $a,b$ はともに $\ell^n$ の倍数です。核は $\ell^n R_{n+1}^2$ と同型で $\ell^2$ 元なので、像は

$$
\frac{\ell^{2(n+1)}}{\ell^2}=\ell^{2n}
$$

元です。

下の群の全元が像に入ります。

第1段で基底 $P_1,Q_1$ を選び、全射性により $[\ell]P_{n+1}=P_n$、$[\ell]Q_{n+1}=Q_n$ となるように順次持ち上げます。

このとき例えば $a=(P_n+2Q_n)_n$ は各段で $\ell^n(P_n+2Q_n)=0$、かつ $[\ell](P_{n+1}+2Q_{n+1})=P_n+2Q_n$ を満たすので Tate 加群の元です。

例えば $z=\ell$ を作用させた列は $(\ell P_n+2\ell Q_n)_n$ で、互換性を保ちます。

さらに

$$
[\ell]^{n-1}P_n=P_1\ne0,\qquad \ell^nP_n=0
$$

なので $P_n$ の位数は $\ell^n$ です。従って $P=(P_n)_n$ はどの $\ell^s$（$s\ge0$）でも消えません。実際 $n>s$ の成分 $\ell^s P_n$ は非零です。

従って $\ell$ を可逆にした $V_\ell J$ でも $P\otimes1$ は非零です。種数0では各段が零群なので極限も有理化も零群です。
<!-- definition-example-end -->

<a id="thm-eto8-curve-ranks"></a>

<!-- formal-statement-start -->
> **定理（曲線のl進コホモロジーとTate加群の比較）**
>
> $C/k$ を有限体 $k$（標数 $p$）上の滑らかな幾何的連結射影曲線、$\bar C$ を代数閉包への基底変換、$g$ を種数、$J$ をその Jacobian、$\ell\ne p$ を素数とする。このとき

$$
H^1(\bar C,\mathbb Z_\ell(1))\simeq T_\ell J
\simeq\mathbb Z_\ell^{2g},
$$

$$
H^1(\bar C,\mathbb Q_\ell(1))\simeq V_\ell J.
$$

> コホモロジーと Tate 加群の比較は Galois 作用と可換である。自由加群 $\mathbb Z_\ell^{2g}$ との同型は基底の選択による。定数係数の群は

$$
H^0(\bar C,\mathbb Q_\ell)=\mathbb Q_\ell,
\qquad H^2(\bar C,\mathbb Q_\ell)\simeq\mathbb Q_\ell(-1),
$$

$$
\dim_{\mathbb Q_\ell}H^1(\bar C,\mathbb Q_\ell)=2g,
\qquad H^i(\bar C,\mathbb Q_\ell)=0\quad(i\ge3).
$$
<!-- formal-statement-end -->

有限係数で各段が自由加群でも、無関係な遷移写像を選べば極限は自由な同じ階数になるとは限りません。ここでは等分点の倍数写像で基底を持ち上げます。

<!-- proof-start -->
### 証明

[有限係数の曲線計算](#thm-eto8-finite-curve) とその遷移写像の確認から、一次の整数係数の群は $T_\ell J$ と同型です。

$d=2g$ と置きます。$J(K)[\ell^{n+1}]\simeq R_{n+1}^d$ では $[\ell]$ の核は $\ell^n R_{n+1}^d$ で、その元の数は $\ell^d$ です。像は $J(K)[\ell^n]$ に含まれ、その元の数は

$$
\ell^{(n+1)d}/\ell^d=\ell^{nd}
$$

です。これは $J(K)[\ell^n]$ の元の数に等しいので $[\ell]$ は全射です。

第1段の基底 $P_{1,1},\ldots,P_{1,d}$ を取ります。第 $n$ 段の基底が選ばれたら、全射性で各 $P_{n,j}$ を $P_{n+1,j}$ に持ち上げます。これらが第 $n+1$ 段を生成することを確かめます。$x\in J(K)[\ell^{n+1}]$ に対して

$$
[\ell]x=\sum_{j=1}^d a_jP_{n,j},
\qquad a_j\in\{0,\ldots,\ell^n-1\}
$$

と書けば、$x-\sum_j a_jP_{n+1,j}$ は $J(K)[\ell]$ に属します。一方、$J(K)[\ell^n]$ の基底を $\ell^{n-1}$ 倍した元は $J(K)[\ell]$ の基底であり、

$$
\ell^{n-1}P_{n,j}=\ell^nP_{n+1,j}
$$

なので、残りの元も $P_{n+1,j}$ の線形結合で表せます。生成する $d$ 個の元からの全射 $R_{n+1}^d\to J(K)[\ell^{n+1}]$ は両群の元の数が等しいため単射でもあり、基底です。

従って $R_n^d$ の通常の剰余写像と $[\ell]$ の遷移が基底表示を通じて一致します。極限を成分ごとに取ると $T_\ell J\simeq\mathbb Z_\ell^d$ となり、さらに $\mathbb Q_\ell$ をテンソル積して次元 $d$ を得ます。選んだ基底は一般に Galois 作用を固定しませんが、Kummer列からの比較写像は自然なので Galois 作用と可換です。

定数係数への変換には原始 $\ell^n$ 乗根 $\zeta_n$ を、$\zeta_{n+1}^\ell=\zeta_n$ となるよう選びます。初めに原始 $\ell$ 乗根を選び、代数閉体で $\zeta_{n+1}^{\ell}=\zeta_n$ を満たす根を順次選びます。すると $\zeta_{n+1}^{\ell^{n+1}}=1$ ですが $\zeta_{n+1}^{\ell^n}=\zeta_n^{\ell^{n-1}}\ne1$ なので、位数はちょうど $\ell^{n+1}$ です。$R_n\to\mu_{\ell^n}$、$a\mapsto\zeta_n^a$ は係数層の同型で、遷移写像と可換です。従って次数1の定数係数でも極限は同じ階数です。ただしこの同型は根の選択に依存します。

次数0の定数層の切断は連結性により $R_n$、遷移は剰余です。次数2の twist 付きの群は [有限係数の曲線計算](#thm-eto8-finite-curve) により次数の剰余で $R_n$ に同一視され、Galois 作用は自明です。twist を外す操作は $R_n(-1)$ をテンソル積することなので、次数2の定数係数群は $R_n(-1)$ になります。次数1でも同じ係数変換で次の同型を得ます。

$$
H^1(\bar C,\mathbb Z_\ell)\simeq T_\ell J\otimes_{\mathbb Z_\ell}\mathbb Z_\ell(-1).
$$
より詳しくは、有限段で係数の双対との評価から次の写像を得ます。

$$
H^i_{\mathrm{et}}(\bar C,R_n(1))\otimes_{R_n}R_n(-1)\longrightarrow H^i_{\mathrm{et}}(\bar C,R_n).
$$

原始根を選ぶと $R_n(1)$ と双対は共に自由階数1の定数層であり、この写像は基底と双対基底で表示すれば恒等写像です。評価そのものは基底に依存せず Galois 作用と可換です。係数還元も評価と可換であり、互換な原始根による座標では逆極限とこの階数1のテンソル積の交換は座標ごとの恒等写像になります。従って極限でも同型で、さらに有理係数へ移せます。ここで係数 $\mathbb Z_\ell(-1),\mathbb Q_\ell(-1)$ は第3節で定めたものです。次数3以上は各段が零なので極限も零です。
<!-- proof-end -->

この定理では次数1の twist を忘れないことが重要です。$T_\ell J$ と自然に比較するのは $H^1(\bar C,\mathbb Z_\ell(1))$ であって、定数係数の $H^1$ ではありません。

## 5. Frobenius の作用と二つの曲線

[有限体の算術・幾何Frobenius](../ETO7/index.md#def-eto7-field-frobenii) を思い出します。算術 Frobenius $\phi_q$ は $K$ 上の $q$ 乗写像、幾何 Frobenius $\gamma_q$ はその逆です。

[有限係数のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) により $R_n(r)$ 上で算術作用の倍率は $q^r$ です。従って幾何作用は次の倍率になります。

$$
R_n(1):\ q^{-1},\qquad R_n(-1):\ q.
$$

$q$ は $\ell$ と互いに素なので各段で逆元が存在し、還元も可換です。極限および $\mathbb Q_\ell$ への拡大で同じ倍率を得ます。

[Frobenius射の引き戻しと幾何Galois作用](../ETO7/index.md#thm-eto7-geometric-action) は定数係数で両者が一致することを保証します。

$H^0$ の定数係数では作用は恒等、$H^2$ の定数係数では $q$ 倍です。

$H^1$ では [Tate加群との比較](#thm-eto8-curve-ranks) により $V_\ell J$ の算術 Frobenius を twist 付きコホモロジーの作用とみなせます。$V_\ell J$ の基底 $e_1,\ldots,e_{2g}$ を選び、算術作用を表す行列を $M$ とします。幾何作用は逆の自己同型なので同じ基底で $M^{-1}$ です。

さらに $\mathbb Q_\ell(-1)$ の非零基底 $t$ を選ぶと、定数係数の $H^1$ の基底は $e_j\otimes t$ に対応します。幾何作用を $\rho(\gamma_q)$ と書けば

$$
\rho(\gamma_q)(e_j\otimes t)
=\sum_{a=1}^{2g}(M^{-1})_{aj}e_a\otimes qt
=\sum_{a=1}^{2g}q(M^{-1})_{aj}(e_a\otimes t).
$$

従ってこの基底での行列は $qM^{-1}$ です。$q$ 倍を掛ける理由は負の twist の作用にあります。種数0では次数1の空間自体が零です。

[曲線のl進コホモロジーとTate加群の比較](#thm-eto8-curve-ranks) から、各次数のベクトル空間の次元（Betti 数）は次のとおりです。

| 曲線 | 種数 | $b_0$ | $b_1$ | $b_2$ |
|---|---:|---:|---:|---:|
| 射影直線 | 0 | 1 | 0 | 1 |
| 楕円曲線 | 1 | 1 | 2 | 1 |
| 滑らかな平面四次曲線 | 3 | 1 | 6 | 1 |

最後の行の種数は [滑らかな平面曲線の種数公式](../../AG/AG3-11/index.md#cor-ag3-11-plane-genus) で $(4-1)(4-2)/2=3$ と計算しました。種数1の例は滑らかな平面三次曲線で同じ式に $d=3$ を代入できます。

射影直線では作用する空間は次数0と2のみであり、それぞれの作用の跡は $1,q$ です。楕円曲線ではさらに2次元の群があり、その作用の跡が点数の情報を持ちます。両者を点数に結び付ける定理は後の講義で扱います。

## 6. 演習

<a id="eto8-a1"></a>

### ETO8-A1 互換な剰余

- Level: A

$\ell=5$ とする。$-3$ の法 $5,25,125$ の非負最小代表を求め、互換性を確認せよ。

<!-- solution-start -->
**詳細解答**。各段で $5^n-3$ が範囲 $0$ 以上 $5^n-1$ 以下にあるので代表は $2,22,122$。$22-2=20$ は5の倍数、$122-22=100$ は25の倍数です。さらに一般に $(5^{n+1}-3)-(5^n-3)=4\cdot5^n$ なので全段で互換です。
<!-- solution-end -->

<a id="eto8-a2"></a>

### ETO8-A2 像の安定

- Level: A

全段 $A_n=\mathbb Z/8\mathbb Z$、$u_n(a)=2a$ とする。$n$ を固定したときの像を列挙し、Mittag–Leffler 条件と逆極限を調べよ。

<!-- solution-start -->
**詳細解答**。$u_{n,m}$ は $2^{m-n}$ 倍です。$m=n,n+1,n+2,n+3$ で像は全群、$\{0,2,4,6\}$、$\{0,4\}$、$\{0\}$。これより後は零のままです。[Mittag–Leffler条件](#def-eto8-ml) は $N=n+3$ で満たされます。互換列の成分 $a_n$ は $a_n=8a_{n+3}=0$ なので極限は零群です。
<!-- solution-end -->

<a id="eto8-a3"></a>

### ETO8-A3 係数の順序

- Level: A

$M_n=R_n^2$ を剰余写像でつなぐ。$\varprojlim M_n$ と $(\varprojlim M_n)\otimes_{\mathbb Z_\ell}\mathbb Q_\ell$ を求め、各段を先に $\mathbb Q_\ell$ にテンソル積する場合と比較せよ。

<!-- solution-start -->
**詳細解答**。二つの座標の互換性は独立なので、極限は $\mathbb Z_\ell^2$ です。標準基底を使えばテンソル積は $\mathbb Q_\ell^2$。他方、各 $x\in M_n$ は $\ell^n x=0$ なので任意の $b\in\mathbb Q_\ell$ に対し $x\otimes b=(\ell^n x)\otimes(b/\ell^n)=0$。従って先にテンソル積すると全段が零となり、極限も零です。
<!-- solution-end -->

<a id="eto8-a4"></a>

### ETO8-A4 曲線の次元

- Level: A

有限体 $\mathbb F_7$ 上の滑らかな幾何的連結平面五次曲線について $\ell=3$ とする。代数閉包に基底変換した曲線の種数と各次数の $\mathbb Q_3$ 係数の次元を求めよ。

<!-- solution-start -->
**詳細解答**。[滑らかな平面曲線の種数公式](../../AG/AG3-11/index.md#cor-ag3-11-plane-genus) に $d=5$ を入れると $g=(5-1)(5-2)/2=6$。平面曲線は射影的であり、代数閉包へ基底変換した曲線も滑らかで連結、また $3\ne7$ なので [曲線のl進コホモロジーとTate加群の比較](#thm-eto8-curve-ranks) が使えます。$b_0=b_2=1$、$b_1=2g=12$、$i\ge3$ で $b_i=0$ です。
<!-- solution-end -->

<a id="eto8-b1"></a>

### ETO8-B1 差写像を直接解く

- Level: B

全段 $A_n=\mathbb Z/8\mathbb Z$、$u_n=2$ とし、任意の列 $b=(b_n)$ について $D_A(a)=b$ の解を具体式で与えよ。

<!-- solution-start -->
**詳細解答**。$a_n=b_n+2b_{n+1}+4b_{n+2}$ と置きます。すると $2a_{n+1}=2b_{n+1}+4b_{n+2}+8b_{n+3}$ で最後の項は零です。差を取ると $a_n-2a_{n+1}=b_n$。全ての $b$ に対して解を得たので [差写像と一次導来逆極限](#def-eto8-lim-one) より余核は零です。二つの解の差 $x$ は $D_A(x)=0$ を満たし、$x_n=2x_{n+1}=4x_{n+2}=8x_{n+3}=0$ なので解は一意です。
<!-- solution-end -->

<a id="eto8-b2"></a>

### ETO8-B2 逆極限の失敗

- Level: B

$0\to3^n\mathbb Z\to\mathbb Z\to\mathbb Z/3^n\mathbb Z\to0$ の逆系を本文の2進の場合と同じ遷移写像で作る。互換列 $c_n=\sum_{j=0}^{n-1}3^j\bmod3^n$ が中央の極限から持ち上がらないこと、および左の系が Mittag–Leffler 条件を満たさないことを示せ。

<!-- solution-start -->
**詳細解答**。$c_{n+1}-c_n=3^n$ なので還元で一致します。中央の遷移は恒等だからその極限の元は整数 $a$ で表されます。$2c_n=3^n-1$ なので持ち上げ $a$ が存在すれば $2a+1$ が全ての $3^n$ で割り切れます。非零整数は任意に大きい $3^n$ では割り切れないため $2a+1=0$、これは整数では解けません。固定した第 $n$ 段への像は $3^m\mathbb Z$（$m\ge n$）で、$3^m$ が次の像に入らないので安定しません。
<!-- solution-end -->

<a id="eto8-b3"></a>

### ETO8-B3 Kummer列の遷移写像

- Level: B

滑らかな幾何的連結射影曲線 $C$ を代数閉体 $K$ 上で考え、$\ell$ を標数と異なる素数とする。二段の Kummer列の写像を使い、$H^1_{\mathrm{et}}(C,\mu_{\ell^{n+1}})\to H^1_{\mathrm{et}}(C,\mu_{\ell^n})$ が Picard 群の等分点では $\ell$ 倍となり、$H^2$ の次数表示では剰余写像となることを説明せよ。

<!-- solution-start -->
**詳細解答**。

[エタールKummer完全列](../ETO5/index.md#thm-eto5-kummer-sequence) の上段の $\ell^{n+1}$ 乗、下段の $\ell^n$ 乗に対し、左と中央を $\ell$ 乗、右を恒等とします。

中央から右へは $(z^\ell)^{\ell^n}=z^{\ell^{n+1}}$ なので可換です。

$K^\times$ の全元が任意の $\ell^n$ 乗根を持つので、[曲線の有限係数計算](#thm-eto8-finite-curve) の次数1の同型は中央の $H^1(\mathbb G_m)$ への写像から得られます。

この中央での $\ell$ 乗は直線束のテンソル $\ell$ 乗、すなわち Picard 群の $\ell$ 倍です。

次数2の群を作る接続写像の出発点は右の $H^1(\mathbb G_m)$ です。

右では恒等なので直線束の次数 $d$ は $d\bmod\ell^{n+1}$ から $d\bmod\ell^n$ へ移ります。

引用定理によってこれが次数2の遷移写像です。
<!-- solution-end -->

<a id="eto8-b4"></a>

### ETO8-B4 Frobenius と twist

- Level: B

$q=5,\ell=3$ とする。法27で幾何 Frobenius の $R_3(1)$ と $R_3(-1)$ への作用を求めよ。それぞれの法9への還元も確認せよ。

<!-- solution-start -->
**詳細解答**。[有限係数のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) の算術作用は $q^r$、幾何作用はその逆 $q^{-r}$ です。$5\cdot11=55=2\cdot27+1$ なので $R_3(1)$ では11倍、$R_3(-1)$ では5倍です。法9で11は2に還元され $5\cdot2=10\equiv1\pmod9$。5はそのまま5です。したがって両方の段で作用が両立します。
<!-- solution-end -->

<a id="eto8-c1"></a>

### ETO8-C1 曲線の有限係数と極限

- Level: C

$k=\mathbb F_7$ 上の滑らかな幾何的連結射影曲線 $C$ の種数を2とし、$\ell=3$ とする。

1. $\bar C$ の $H^i_{\mathrm{et}}(\bar C,R_n(1))$ の元の数を $i=0,1,2,3$ について求めよ。
2. 次数1の遷移写像の核と像の元の数を求め、全射性を示せ。
3. 導来逆極限のコホモロジーと有限係数コホモロジーの極限が一致することを説明し、定数係数での $\mathbb Q_3$ 上の次元を求めよ。
4. 定数係数の次数2で幾何 Frobenius の作用の跡を求めよ。

<!-- solution-start -->
**詳細解答**。

1. $3\ne7$ で滑らか、幾何的連結、射影的なので [滑らかな射影曲線の有限係数コホモロジー](#thm-eto8-finite-curve) を適用できます。$2g=4$、従って $R_n$ の元の数は $3^n$、$R_n^4$ は $3^{4n}$、零群は1元です。順に $3^n,3^{4n},3^n,1$ です。
2. 次数1は $J(K)[3^{n+1}]\to J(K)[3^n]$ の3倍写像です。上の群は $(\mathbb Z/3^{n+1}\mathbb Z)^4$ と同型で、核は各座標が $3^n$ の倍数なので $3^4$ 元です。像の元の数は $3^{4(n+1)}/3^4=3^{4n}$ で、下の群と等しいので全射です。
3. 各段は有限なので固定した段への像が減少して安定します。[Mittag–Leffler条件による消滅](#thm-eto8-ml-vanishing) により全次数の一次導来逆極限が零です。[導来逆極限のコホモロジー完全列](#thm-eto8-milnor) の左項が零になるため、中央から右への写像は同型です。定数係数についても、原始根を選べば各段で twist 付き係数と同じ元の数を持つため同じ消滅が成立します。[曲線のl進コホモロジーとTate加群の比較](#thm-eto8-curve-ranks) から有理係数の次元は順に $1,4,1,0$ です。
4. 定数係数の次数2は $\mathbb Q_3(-1)$ です。[有限係数のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) から幾何 Frobenius は各段で $7$ 倍です。還元との可換性により極限でも7倍となり、一次元空間上の行列は $(7)$ です。従って跡は7です。
<!-- solution-end -->

## 7. まとめ

有限係数を互換な列として組み立てることで、$\mathbb Z_\ell$ 加群と $\mathbb Q_\ell$ ベクトル空間が得られます。逆極限が全射性を保つには条件が必要ですが、曲線の有限係数群は有限であり、その一次導来逆極限は消滅します。滑らかな幾何的連結射影曲線では次数1の twist 付き群が Jacobian の Tate 加群と一致し、定数係数の次元は $1,2g,1$ です。次講ではこれらの空間の間の双対性と積を調べます。
