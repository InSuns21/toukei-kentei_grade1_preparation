# ETO7 有限体のFrobenius・幾何的／算術的規約

これまで、基底を代数閉体に移したファイバーのコホモロジーを考えてきました。有限体では、代数閉体に移すと元の体の情報が消えてしまうように見えます。しかし、点やコホモロジーに残る自己写像を調べれば、どの拡大体に何個の点があるかを追跡できます。本講は、体の自己同型とスキームの射とコホモロジーの引き戻しの三つを区別し、後の跡公式で使う向きを決めます。

## 1. 体の上の二つの向き

以下、$q=p^f$（$p$ は素数、$f\ge1$）、$k=\mathbb F_q$、$K=\overline{k}$ とします。

[相対 Frobenius 自己同型](../../FLD/FLD3/index.md#thm-fld3-relative-frobenius) により有限拡大 $\mathbb F_{q^d}$ 上で $q$ 乗写像は位数 $d$ の自己同型です。任意の $a\in K$ は有限拡大に属し、それらの上の写像は制限と両立するので、合併 $K$ 上でも自己同型になります。

[有限体拡大は分離的かつ正規](../../FLD/FLD3/index.md#cor-fld3-finite-extension-separable-normal) なので、ここでは分離閉包と代数閉包 $K$ が一致します。

[絶対 Galois 群](../ETO2/index.md#def-eto2-absolute-galois) の元、すなわち $k$ を各点で固定する $K$ の体自己同型として、その写像と逆写像を区別します。

写像の積 $\sigma\tau$ は $\sigma\circ\tau$（右から先に作用）、冪は写像の反復を表します。

<a id="def-eto7-field-frobenii"></a>

<!-- formal-statement-start -->
> **定義（有限体の算術・幾何Frobenius）**
>
> $k=\mathbb F_q$ とその代数閉包 $K$ に対し、$G_k=\operatorname{Gal}(K/k)$ の次の二元をそれぞれ算術 Frobenius、幾何 Frobenius とする。

$$
\phi_q(a)=a^q,\qquad \gamma_q=\phi_q^{-1}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto7-field-frobenii -->
**定義の確認**。$k=\mathbb F_2$、$E=\mathbb F_2[u]/(u^3+u+1)$ とします。三次式は0,1のいずれも根に持たないので既約で、$E$ は8元の体です。$u^3=u+1$ から

$$
u^4=u^2+u,\qquad (u^2+u)^2=u^4+u^2=u.
$$

従って

$$
\phi_2(u)=u^2,\qquad \gamma_2(u)=u^2+u.
$$

二つの写像は係数0,1を固定し、和・積を保つ体自己同型です。$E$ の各元は一意に $a+bu+cu^2$（$a,b,c\in\mathbb F_2$）と書けるので、係数と $u$ での値が決まれば写像全体が決まります。

上の計算から $\phi_2(\gamma_2(u))=u$ となり、全単射性と合わせて二つの制限が互いに逆であることが分かります。しかも $u^2$ と $u^2+u$ は異なるので同じ写像ではありません。軌道は次の三元からなります。

$$
u\longmapsto u^2\longmapsto u^2+u\longmapsto u.
$$
<!-- definition-example-end -->

次数2の拡大上だけなら自己同型の位数が2で逆元と一致します。このため、次数2の例だけでは二つの規約の取り違えを発見できません。

<a id="prop-eto7-extension-power"></a>

<!-- formal-statement-start -->
> **命題（有限体拡大でのFrobeniusの冪）**
>
> $m\ge1$、$k_m=\mathbb F_{q^m}\subset K$ とする。包含 $G_{k_m}\subset G_k$ の下で

$$
\phi_{q^m}=\phi_q^m,\qquad
\gamma_{q^m}=\gamma_q^m.
$$

> $K$ におけるこれら二元の固定体はいずれも $k_m$ である。
<!-- formal-statement-end -->

反復は指数の乗算になり、逆元を取っても固定集合は変わりません。

<!-- proof-start -->
### 証明

$a$ に $q$ 乗写像を $m$ 回作用させると、帰納的に $(a^{q^{m-1}})^q=a^{q^m}$ となります。逆写像を取ると二番目の等式を得ます。

固定元は多項式 $T^{q^m}-T$ の根です。$k_m$ の全元が根であり、この多項式は次数 $q^m$ なのでそれ以外の根を持ちません。

一般に全単射 $g$ について $g(a)=a$ と $g^{-1}(a)=a$ は、両辺へ $g$ または $g^{-1}$ を施せば同値です。従って逆元の固定体も $k_m$ です。
<!-- proof-end -->

## 2. 点を動かすスキームの射

体自己同型とは別に、$k$ 上のスキーム $X$ 自身にも $q$ 乗から生じる射があります。アフィン開集合 $\operatorname{Spec} A$ では $a\mapsto a^q$ が環準同型です。

[アフィンスキームの射と環準同型の対応](../../AG/AG3-03/index.md#thm-ag3-03-affine-fully-faithful) では、射 $g$ が誘導する環写像を $g^\sharp$ と書き、矢印が逆向きになります。

[基底変換](../../AG/AG3-05/index.md#def-ag3-05-base-change) により係数を $k$ から $K$ へ移すと、[アフィンスキームのファイバー積](../../AG/AG3-05/index.md#thm-ag3-05-affine-product) から環は $A\otimes_k K$ になります。

標数 $p$ で二項係数が消えることを $f$ 回使うと $(a+b)^q=a^q+b^q$、また $(ab)^q=a^qb^q$ です。$k$ の元は固定されるため $k$-代数準同型になります。

<a id="def-eto7-scheme-frobenius"></a>

<!-- formal-statement-start -->
> **定義（有限体上のFrobenius射）**
>
> $X$ を $k=\mathbb F_q$ 上のスキームとする。各アフィン開集合上で環写像 $A\to A$、$a\mapsto a^q$ が誘導する $k$-射を貼り合わせた射を $F_X:X\to X$ とする。
>
> $X_K=X\times_k K$ 上では、その [基底変換](../../AG/AG3-05/index.md#def-ag3-05-base-change) を $F:X_K\to X_K$ と書く。アフィン開集合の環では

$$
F^\sharp(a\otimes c)=a^q\otimes c
\quad(a\in A,\ c\in K).
$$
<!-- formal-statement-end -->

貼り合わせが可能な理由は、局所化で $(a/s)^q=a^q/s^q$ となり、素イデアル $\mathfrak p$ に対し $a^q\in\mathfrak p$ と $a\in\mathfrak p$ が同値なので各開集合を保つためです。

基底変換の環表示は $k$ の元の $q$ 乗が元と等しいことからテンソル積上で定まります。

<!-- definition-example-start: def-eto7-scheme-frobenius -->
**定義の確認**。$X=\mathbb A^1_k=\operatorname{Spec}k[t]$ とします。基底変換した環 $K[t]$ において

$$
F^\sharp\left(\sum_j c_j t^j\right)=\sum_j c_j t^{qj}.
$$

これは係数を固定し、変数を $t^q$ に送る $K$-代数準同型です。$c_j$ を $q$ 乗しないことに注意します。

点 $\alpha\in K$ は評価準同型 $t\mapsto\alpha$ で表され、その準同型を $h_\alpha:K[t]\to K$ と書くと、点の像は $h_\alpha\circ F^\sharp$ で表されます。従って $(h_\alpha\circ F^\sharp)(t)=h_\alpha(t^q)=\alpha^q$ です。従って $F$ は点を $\alpha^q$ に送ります。

一方、$t$ は $F^\sharp$ の像にないため $F$ はスキームの同型ではありません。幾何点の集合上で全単射であることとは別の性質です。
<!-- definition-example-end -->

ここでの $F_X$ は $p$ 乗を $f$ 回反復した絶対 Frobenius（構造層の元を $p$ 乗する射）です。

$F$ はその基底変換であって、$X_K$ の構造層の全元を $q$ 乗する射とは異なります。

[Stacks Project §33.36](https://stacks.math.columbia.edu/tag/0CC6)、[§64.3](https://stacks.math.columbia.edu/tag/03SL) では後者と区別して $F$ に対応する射を幾何 Frobenius の射と呼んでいます。

ここで $X(L)$ は体拡大 $L/k$ に対する $k$-射 $\operatorname{Spec}L\to X$ の集合です。$X(K)$ は $X_K$ の $K$-値点と同一視し、$F^m(x)$ は $F^m\circ x$ を表します。

<a id="thm-eto7-rational-fixed"></a>

<!-- formal-statement-start -->
> **定理（Frobeniusの固定点と有理点）**
>
> $X$ を $\mathbb F_q$ 上の有限型スキームとし、$m\ge1$ とする。$F$ を上記の基底変換した射とし、$X(K)$ を $K$ に値を持つ点の集合とする。包含 $k_m=\mathbb F_{q^m}\subset K$ による写像は全単射

$$
X(k_m)\ \simeq\ \{x\in X(K): F^m(x)=x\}
$$

> を与える。
<!-- formal-statement-end -->

ここで $X(L)$ は体拡大 $L/k$ に対する $k$-射 $\operatorname{Spec}L\to X$ の集合です。特に $X(K)$ は基底変換後のスキームの $K$-値点と同一視します。

$F^m(x)$ は $F^m\circ x$ を表します。有限型ならアフィン開集合で有限個の座標を使えます。固定されるとは、それぞれの座標が $q^m$ 乗で固定されることです。

<!-- proof-start -->
### 証明

$X$ のアフィン開集合 $U=\operatorname{Spec} A$ を取ります。$K$ に値を持つ点は $k$-代数準同型 $h:A\to K$ に対応します。$F^m(x)$ の対応する準同型は

$$
a\longmapsto h(a^{q^m})=h(a)^{q^m}.
$$

従って固定点であることは全ての $a\in A$ について $h(a)^{q^m}=h(a)$ となることと同値です。

[有限体拡大でのFrobeniusの冪](#prop-eto7-extension-power) により、これは $h(A)\subset k_m$ と同値です。$h$ の値域を $k_m$ に制限した準同型は一意であり、逆にその準同型を $K$ へ合成すれば固定点になります。

一般の $X$ では点の像を含むアフィン開集合を取ります。体に値を持つ点は像を含む任意の開集合を経由します。スペクトルの点と環準同型の対応は、アフィン開集合に制限して用いています。上で作った $k_m$ に値を持つ点の像も同じ素イデアル（準同型の核）なので、二つの開集合から得た点は交わりのアフィン近傍で一致します。従って局所の対応が全体でも一意に定まります。
<!-- proof-end -->

例として $\mathbb P^1_k$ はアフィン座標の点と無限遠点からなります。有限座標は $q^m$ 個の値を取り、無限遠点は常に固定されるので点数は $q^m+1$ です。

## 3. 閉点の次数と軌道

有限型スキームの閉点 $P$（一点集合が閉集合になる点）の [剰余体](../../AG/AG3-01/index.md#def-ag3-01-residue-field) $\kappa(P)$ は基底体の有限拡大です（Zariski の補題、[Stacks Project, Theorem 10.34.1 (1)](https://stacks.math.columbia.edu/tag/00FV)）。アフィン開で見ると、点は極大イデアルに対応し、その商が有限生成の体だからです。ここで閉点の次数を $d=[\kappa(P):k]$ と書きます。

次数 $d$ の閉点が $K$ に値を持つ点にどう分かれるかは、[体上の有限エタール被覆と Galois 集合の対応](../ETO2/index.md#thm-eto2-field-galois-sets) で扱った埋め込みの集合で計算できます。

ただし一般の $X$ 自身が有限エタールという仮定は置きません。閉点を表す $\operatorname{Spec}\kappa(P)$ に限ってこの計算を行います。

<a id="thm-eto7-closed-point-count"></a>

<!-- formal-statement-start -->
> **定理（閉点の次数別点数公式）**
>
> $X$ を $\mathbb F_q$ 上の有限型スキームとし、$b_d$ を剰余体の次数が $d$ の閉点の個数とする。各 $b_d$ は有限であり、$m\ge1$ に対し

$$
N_m:=\#X(\mathbb F_{q^m})=\sum_{d\mid m}d b_d.
$$

> 次数 $d$ の閉点の上の幾何点は長さ $d$ の一つの Frobenius 軌道をなす。
<!-- formal-statement-end -->

一つの閉点が一つの有理点を寄与するとは限りません。次数 $d$ なら拡大体がその剰余体を含むときに限り、一度に $d$ 個の点が現れます。

<!-- proof-start -->
### 証明

体 $K$ に値を持つ点の像は閉点です。実際、アフィン開で $A$ の有限個の生成元の像は有限拡大に含まれるので、$h(A)$ は有限整域で体です。従って核は極大イデアルです。任意の像を含むアフィン開で閉点となるため、全体でも閉点です。

像を $P$ に固定すれば、[体値点と素点](../../AG/AG3-01/index.md#prop-ag3-01-field-points) により、点は $\kappa(P)\to K$ の $k$-埋め込みと一対一に対応します。

アフィン開で核が $\mathfrak p$ のとき、$A\to A/\mathfrak p=\kappa(P)\hookrightarrow K$ と分解するためです。

$\kappa(P)$ は $\mathbb F_{q^d}$ と同型で、[相対 Frobenius 自己同型](../../FLD/FLD3/index.md#thm-fld3-relative-frobenius) と [有限 Galois 拡大の Galois 群の位数](../../FLD/FLD4/index.md#cor-fld4-galois-order-degree) から埋め込みは $d$ 個あります。

任意の一つに $\phi_q$ の $0,\ldots,d-1$ 乗を合成して全てを得ます。従って長さ $d$ の軌道です。

$F^m$ はこの軌道を $m$ 個分ずらします。$d\mid m$ なら全点、そうでなければ一点も固定しません。[Frobeniusの固定点と有理点](#thm-eto7-rational-fixed) によって各軌道の寄与を足せば公式が従います。

有限型性により有限個のアフィン開で覆え、各開の有理点は有限個の座標の選択で決まるので $N_m$ は有限です。$d b_d\le N_d$ から $b_d$ も有限です。
<!-- proof-end -->

例えば $\mathbb A^1_{\mathbb F_2}$ では $N_1=2,N_2=4,N_3=8$。公式に順に代入すると

$$
b_1=2,\quad b_2=(4-2)/2=1,\quad b_3=(8-2)/3=2.
$$

次数2の点は $t^2+t+1$ に、次数3の点は $t^3+t+1$ と $t^3+t^2+1$ に対応します。いずれも0,1を根に持たず、次数2または3なので既約です。これらで点数の計算と多項式の計算が一致します。

## 4. コホモロジーでは矢印を逆にする

有限集合 $S=\{s_0,\ldots,s_{d-1}\}$ と環 $R=\mathbb Z/n\mathbb Z$（$n\ge2$）を考えます。$R$ 値関数の加群 $R^S$ は、各点での値を並べることで $R^d$ と同一視でき、その標準基底 $e_i$ は

$$
e_i(s_j)=
\begin{cases}
1 & (i=j),\\
0 & (i\ne j)
\end{cases}
$$

で与えられます。点の写像 $P:S\to S$ に対し、関数 $h$ は $P^*h=h\circ P$ に引き戻されます。特に $P(s_j)=s_{j+1}$（添字は法 $d$）なら

$$
(P^*e_i)(s_j)=e_i(s_{j+1})=e_{i-1}(s_j).
$$

従って $P^*e_i=e_{i-1}$。点を前へ動かしても、関数の支持は後ろへ動きます。ここでは有限個の座標からなる加群だけを用いており、測度や確率の構造は不要です。これが反変性です。

$X_K$ で [エタールコホモロジー](../ETO4/index.md#def-eto4-etale-cohomology) を考えます。$R$ は係数環、$\underline R$ はそれに対応する [エタール定数層](../ETO3/index.md#def-eto3-constant-sheaf) です。

有限個の点の非交和なら各成分で一つの値を選べるので、零次コホモロジー（大域切断）は上の関数加群になります。

一般のアーベル群のエタール層 $\mathcal F$ も考え、基底変換の射を $\pi:X_K\to X$、逆像層を $\mathcal F_K=\pi^{-1}\mathcal F$ と書きます。

射 $g$ によるコホモロジーの引き戻し $g^*$ は、一般には係数も $g^{-1}\mathcal F_K$ に移すことに注意します。

$\sigma\in G_k$ に対し $s_\sigma=\mathrm{id}_X\times\operatorname{Spec}(\sigma)$ と置きます。アフィン開の環上では $a\otimes c\mapsto a\otimes\sigma(c)$ です。体の自己同型は環の矢印であり、スペクトルの矢印とは逆順です。

<a id="def-eto7-galois-action"></a>

<!-- formal-statement-start -->
> **定義（幾何ファイバーのGalois作用）**
>
> $X$ を $k$ 上のスキーム、$\mathcal F$ を $X$ 上のアーベル群のエタール層とする。$X_K$ 上への逆像を $\mathcal F_K$ とし、$i\ge0$ とする。$G_k$ の左作用を

$$
\rho_i(\sigma)=s_\sigma^*:
H^i_{\mathrm{et}}(X_K,\mathcal F_K)
\longrightarrow H^i_{\mathrm{et}}(X_K,\mathcal F_K)
$$

> と定める。係数の同一視は $s_\sigma$ と $X_K\to X$ の合成が $X_K\to X$ に等しいことから得る。
<!-- formal-statement-end -->

左作用であることを確かめます。$\pi\circ s_\sigma=\pi$ なので $s_\sigma^{-1}\mathcal F_K\simeq\mathcal F_K$ です。この同一視は逆像の合成則から得るため、$\sigma,\tau$ の合成とも両立します。環の合成順序から $s_{\sigma\tau}=s_\tau\circ s_\sigma$ であり、引き戻しの反変性から

$$
\rho_i(\sigma\tau)
=(s_\tau\circ s_\sigma)^*
=s_\sigma^*s_\tau^*
=\rho_i(\sigma)\rho_i(\tau).
$$

恒等元は恒等写像になり、$\sigma^{-1}$ の作用が逆写像になるので群作用です。

<!-- definition-example-start: def-eto7-galois-action -->
**定義の確認**。$X=\operatorname{Spec}\mathbb F_{q^3}$ とし、定数係数 $R$ を取ります。[体上の有限エタール代数の分類](../ETO2/index.md#thm-eto2-field-algebra) と [体上の有限エタール被覆と Galois 集合の対応](../ETO2/index.md#thm-eto2-field-galois-sets) により、$K$ 上では三つの点に分かれます。

一つの $k$-埋め込み $h_0:\mathbb F_{q^3}\hookrightarrow K$ を選び、三点を $h_j=\phi_q^j\circ h_0$（$j$ は法3）で番号付けします。

$s_{\phi_q}$ は $K$ 上の射ではないので、ここでは三つの連結成分の置換を考えます。

成分 $h_j$ の評価準同型は $a\otimes c\mapsto h_j(a)c$ です。これに環写像 $s_{\phi_q}^\sharp$ を前合成すると $h_j(a)\phi_q(c)$ となります。一般の環の元は有限和 $\sum_r a_r\otimes c_r$ です。評価の結果に体自己同型 $\phi_q^{-1}$ を施しても零かどうかは変わらず、

$$
\phi_q^{-1}\left(\sum_r h_j(a_r)\phi_q(c_r)\right)
=\sum_r h_{j-1}(a_r)c_r.
$$

右辺は成分 $h_{j-1}$ での評価です。従って二つの評価準同型の核が一致します。よって成分は $j\mapsto j-1$ です。

零次群 $R^3$ 上の引き戻しでは、成分の置換 $j\mapsto j-1$ に対して

$$
(s_{\phi_q}^*e_i)(h_j)=e_i(h_{j-1})
$$

となります。これは $j=i+1$ のときだけ1なので、標準基底 $e_i$ が $e_{i+1}$ に移ります。

恒等元は全ての基底を固定し、$\phi_q$ の三乗は全ての基底を元に戻します。一般の $\sigma$ もこの三次拡大への制限で決まり、合成は添字の加算になるため上の左作用の条件を満たします。
<!-- definition-example-end -->

### 4.1 幾何 Frobenius の作用と射の比較

同じ $q$ 乗から出発しても、$F^\sharp$ は $A$ の側を、$s_{\phi_q}^\sharp$ は $K$ の側を変えます。この区別が規約を決めます。

<a id="thm-eto7-geometric-action"></a>

<!-- formal-statement-start -->
> **定理（Frobenius射の引き戻しと幾何Galois作用）**
>
> $X$ を $k=\mathbb F_q$ 上のスキーム、$n\ge2$、$R=\mathbb Z/n\mathbb Z$ とする。$X_K$ の定数係数のエタールコホモロジーの全次数 $i\ge0$ において、$F$ の引き戻しは

$$
F^*=\rho_i(\gamma_q)=\rho_i(\phi_q)^{-1}
$$

> を満たす。基底を $k_m$ に変えた場合の引き戻しは $(F^*)^m=\rho_i(\gamma_q^m)$ である。
<!-- formal-statement-end -->

証明の見取り図：二つの環写像を合成すると、構造層の全元を $q$ 乗する射になります。その射の引き戻しはエタールコホモロジー上で恒等写像になるので、二つの作用が互いに逆になります。

<!-- proof-start -->
### 証明

[有限体上のFrobenius射](#def-eto7-scheme-frobenius) と [幾何ファイバーのGalois作用](#def-eto7-galois-action) で与えた環写像を使います。アフィン開上で $F^\sharp$ と $s_{\phi_q}^\sharp$ は可換であり、合成は

$$
a\otimes c\longmapsto a^q\otimes c^q
=(a\otimes c)^q.
$$

和についても $q$ 乗は加法的なので、これは全環 $A\otimes_k K$ 上の $q$ 乗写像です。従ってスキームの射として

$$
F\circ s_{\phi_q}=s_{\phi_q}\circ F=F_{X_K,p}^{\,f},
$$

ここで $F_{X_K,p}$ は $X_K$ の絶対 $p$ 乗 Frobenius です。

[Stacks Project, Theorem 64.3.3](https://stacks.math.columbia.edu/tag/03SN) を用います。これは標数 $p$ の任意のスキームにおいて、定数係数 $\mathbb Z/n\mathbb Z$ のエタールコホモロジー上で絶対 $p$ 乗 Frobenius の引き戻しが恒等写像となる定理です。

根拠はエタール射 $U\to X_K$ に対して相対 Frobenius $U\to U\times_{X_K,F_{X_K,p}}X_K$ が同型になることです（[Stacks Project §41.14](https://stacks.math.columbia.edu/tag/025F)）。ここではこの同型とsite上のコホモロジーへの比較を引用します。$X_K$ は標数 $p$ で係数も定数層なので適用条件を満たします。

反変性を合成に適用すると

$$
\mathrm{id}=(F_{X_K,p}^*)^f
=s_{\phi_q}^*F^*=\rho_i(\phi_q)F^*.
$$

$\rho_i(\phi_q)$ は自己同型なので左から逆写像を合成すれば求める等式が従います。拡大体での射は $q^m$ 乗から作るので $F^m$ です。[有限体拡大でのFrobeniusの冪](#prop-eto7-extension-power) と引き戻しの合成則から最後の主張も従います。
<!-- proof-end -->

一般の係数層では $F^*$ の値域は最初は $H^i_{\mathrm{et}}(X_K,F^{-1}\mathcal F_K)$ です。元の群の自己写像とするための係数の同一視が必要です。基底 $X$ 上のエタール層から来る場合には [Stacks Project, Lemma 64.3.5 と Theorem 64.3.9](https://stacks.math.columbia.edu/tag/03SL) の自然な同型を用います。本講の比較定理の証明は定数係数に限って行いました。

## 5. Tate twist で向きを検算する

$\ell$ を $p$ と異なる素数、$R=\mathbb Z/\ell\mathbb Z$ とします。[有限係数のTate twist](../ETO5/index.md#def-eto5-tate-twist) の $R(1)$ の幾何点の茎は $\mu_\ell(K)$ です。

ここでは $\rho$ は係数の茎に対する Galois 作用を表し、コホモロジーの次数 $i$ を指定した $\rho_i$ と区別します。原始 $\ell$ 乗根 $\zeta$ を選ぶと、$\zeta^a$ を $a\in R$ と同一視できます。

[有限体上のTate twistの作用と低次群](../ETO5/index.md#prop-eto5-frobenius-twist) では算術 Frobenius が $q^r$ 倍であることを導きました。幾何 Frobenius は逆元なので、拡大体 $k_m$ 上では

$$
\rho(\phi_q^m)|_{R(r)}=q^{mr},\qquad
\rho(\gamma_q^m)|_{R(r)}=q^{-mr}.
$$

ここで倍率は法 $\ell$ で計算します。例えば $q=2,\ell=7$ の場合、$2^{-1}=4$ です。

| twist | 算術（$m=1$） | 幾何（$m=1$） | 幾何（$m=2$） |
|---|---:|---:|---:|
| $R(0)$ | 1 | 1 | 1 |
| $R(1)$ | 2 | 4 | 2 |
| $R(-1)$ | 4 | 2 | 4 |

最後の列は幾何の倍率を二乗して法7で計算した値です。例えば $4^2=16\equiv2$ です。負の twist は双対なので倍率が逆になります。$\ell=p$ では $q$ は単元でなく、この座標での計算自体が成立しません。

点数を数えるときは $F^m$ の固定点を数えます。体の二元は互いに逆なので固定集合だけなら区別できません。しかしコホモロジーでは作用が逆写像になり、有限次元の係数体上で固有値を考えると互いに逆数になるため、後の跡公式に代入する作用を区別する必要があります。比較定理で得た幾何 Galois 作用の向きを用います。有限係数での計算は法 $\ell$ の値を与え、整数の点数の復元には後の講義で学ぶ係数系が必要です。

## 6. 演習

<a id="eto7-a1"></a>

### ETO7-A1 3次拡大での逆元

- Level: A

$\mathbb F_3$ の三次拡大上で $\phi_3$ の逆元を冪で表せ。$\phi_3^2$ の逆元も求めよ。

<!-- solution-start -->
**詳細解答**。[有限体の算術・幾何Frobenius](#def-eto7-field-frobenii) と [相対 Frobenius 自己同型](../../FLD/FLD3/index.md#thm-fld3-relative-frobenius) により $\phi_3$ の位数は3である。

従って $\phi_3\phi_3^2=\phi_3^3=1$、逆元は $\phi_3^2$、すなわち $a\mapsto a^9$。$\phi_3^2$ の逆元は $\phi_3$ である。

ここでは三次拡大に制限した等式であり、代数閉包全体で $\phi_3^3=1$ とはならない。
<!-- solution-end -->

<a id="eto7-a2"></a>

### ETO7-A2 係数も動かす写像との区別

- Level: A

$k=\mathbb F_2$、$X=\mathbb A^1_k$ とする。$c\in K$、$c^2\ne c$ のとき $ct+1$ に $F^\sharp$、$s_{\phi_2}^\sharp$、両者の合成を適用せよ。

<!-- solution-start -->
**詳細解答**。[有限体上のFrobenius射](#def-eto7-scheme-frobenius) では変数のみ、$s_{\phi_2}^\sharp$ では係数のみが二乗される。

$$
F^\sharp(ct+1)=ct^2+1,\qquad
s_{\phi_2}^\sharp(ct+1)=c^2t+1.
$$

合成は $c^2t^2+1=(ct+1)^2$ である。$c^2\ne c$ なので $F^\sharp$ と全環の二乗写像は異なる。
<!-- solution-end -->

<a id="eto7-a3"></a>

### ETO7-A3 軌道の固定点

- Level: A

$\mathbb F_q$ 上の有限エタールスキームに長さ2の軌道が一つ、長さ3の軌道が二つあるとする。$m=1,2,3,6$ の点数を求めよ。

<!-- solution-start -->
**詳細解答**。[閉点の次数別点数公式](#thm-eto7-closed-point-count) に $b_2=1,b_3=2$、他は0を代入する。$\mathbf1_{d\mid m}$ は $d$ が $m$ を割るとき1、それ以外では0とする。

$$
N_m=2\mathbf1_{2\mid m}+6\mathbf1_{3\mid m}.
$$

$m=1$ は両方0、2は第1項のみ、3は第2項のみ、6は両方である。順に $0,2,6,8$。
<!-- solution-end -->

<a id="eto7-a4"></a>

### ETO7-A4 twist の逆倍率

- Level: A

$q=3,\ell=7$、twist $R(1),R(-1)$ に対して算術・幾何 Frobenius の倍率を求めよ。さらに $m=2$ での幾何の倍率を求めよ。

<!-- solution-start -->
**詳細解答**。[有限体上のTate twistの作用と低次群](../ETO5/index.md#prop-eto5-frobenius-twist) から $r=1$ の算術は3、$r=-1$ は $3^{-1}=5$（$3\cdot5=15\equiv1$）。幾何は逆なので順に5,3。

$m=2$ は [有限体拡大でのFrobeniusの冪](#prop-eto7-extension-power) により二乗し、$25\equiv4$、$9\equiv2$。
<!-- solution-end -->

<a id="eto7-b1"></a>

### ETO7-B1 次数4と6の閉点

- Level: B

$X=\mathbb A^1_{\mathbb F_2}$ の閉点の個数 $b_1,b_2,b_3,b_4,b_6$ を求めよ。

<!-- solution-start -->
**詳細解答**。$N_m=2^m$ なので [閉点の次数別点数公式](#thm-eto7-closed-point-count) を約数の小さい方から解く。

$$
2=b_1,\quad 4=b_1+2b_2,\quad
8=b_1+3b_3.
$$

従って $b_1=2,b_2=1,b_3=2$。

$$
16=2+2+4b_4,\qquad
64=2+2+6+6b_6.
$$

前式から $4b_4=12$、後式から $6b_6=54$。従って $b_4=3,b_6=9$。6の約数には4が入らないため $b_4$ の寄与はない。
<!-- solution-end -->

<a id="eto7-b2"></a>

### ETO7-B2 置換と引き戻しの行列

- Level: B

長さ3の軌道上の点の置換 $P:j\mapsto j+1\bmod3$ を考える。係数体 $\mathbb F_5$ の関数空間において基底 $e_0,e_1,e_2$（各点に対応する標準基底）に関する $P^*$ の行列を求めよ。$(P^*)^2$ の跡と $(P^*)^3$ の跡を求めよ。

<!-- solution-start -->
**詳細解答**。$P^*e_j(i)=e_j(P(i))$ は $i+1=j$ のときだけ1なので $e_{j-1}$。各列はその列番号の基底ベクトルの像の座標である（番号は0から2）。$P^*e_0=e_2$、$P^*e_1=e_0$、$P^*e_2=e_1$ なので、列ベクトル表示で

$$
M=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}.
$$

二回適用すると $e_j\mapsto e_{j-2}$ で固定される基底はなく、

$$
M^2=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix}.
$$

行列の跡とは対角成分の総和である。対角成分は全て0で跡は0。三回で全基底が元に戻るので $M^3=I_3$、跡は3（法5）。固定点数と一致しているが、ここで証明したのは有限集合の関数空間の場合のみである。
<!-- solution-end -->

<a id="eto7-b3"></a>

### ETO7-B3 算術と幾何で不変量はどう変わるか

- Level: B

有限係数のアーベル群の茎 $M$ に対する算術 Frobenius の作用を自己同型 $T$ とする。$1$ は $M$ の恒等写像を表す。$T-1$ と $T^{-1}-1$ の核、像がそれぞれ一致することを示せ。$M=\mathbb Z/7\mathbb Z,\ T=2$ で確認せよ。

<!-- solution-start -->
**詳細解答**。自己同型なので $Tx=x$ と $T^{-1}x=x$ は同値。像について

$$
T^{-1}-1=-(T-1)T^{-1}.
$$

$T^{-1}$ は全射なので右辺の像は $-(T-1)M=(T-1)M$（部分群は符号反転で不変）。従って [有限体の有限係数の低次コホモロジー](../ETO4/index.md#thm-eto4-finite-field-low) の核と商は逆の生成元を用いても同じである。ただし1次の類をコチェインの値で表す同一視まで同じとは限らない。

具体例では $T-1=1$、$T^{-1}-1=4-1=3$ がいずれも法7の単元なので核は零、像は全群。
<!-- solution-end -->

<a id="eto7-c1"></a>

### ETO7-C1 点数と係数の向きを同時に追う

- Level: C

$k=\mathbb F_2$、$X=\operatorname{Spec}\mathbb F_4\amalg\operatorname{Spec}\mathbb F_8$、$R=\mathbb F_7$ とする。

1. $m=1,2,3,6$ の $X(k_m)$ の点数を求めよ。
2. $H^0_{\mathrm{et}}(X_K,\underline R)$ の基底を選び、幾何 Frobenius の行列をブロックごとに記述せよ。上記の四つの $m$ での冪の跡を求めよ。
3. 構造射から引き戻した $R(1)$ を係数に変えた場合の幾何 Frobenius の作用と四つの跡を求めよ。

<!-- solution-start -->
**詳細解答**。設問1。[閉点の次数別点数公式](#thm-eto7-closed-point-count) から $b_2=b_3=1$、他は0。$N_m=2\mathbf1_{2\mid m}+3\mathbf1_{3\mid m}$ なので順に $0,2,3,5$。

設問2。[体上の有限エタール被覆と Galois 集合の対応](../ETO2/index.md#thm-eto2-field-galois-sets) により有限分離拡大は $K$ 上で埋め込みに対応する点に分かれる。

[エタール定数層](../ETO3/index.md#def-eto3-constant-sheaf) の切断は成分ごとの値で決まるので、零次群は2点上の関数と3点上の関数の直和 $R^2\oplus R^3$。

各軌道で埋め込み $h_0$ を一つ選び、点を $h_j=\phi_2^j\circ h_0$ で番号付けする（各軌道で添字は法 $d$）。点の写像 $F$ は $j\mapsto j+1$ である。

各点に対応する標準基底を取ると [Frobenius射の引き戻しと幾何Galois作用](#thm-eto7-geometric-action) および引き戻しの計算から、幾何の作用は各軌道の基底ベクトルを $e_j\mapsto e_{j-1}$ に送る。従って行列は

$$
D=\begin{pmatrix}P_2&0\\0&P_3\end{pmatrix},\quad
P_2=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
P_3=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}.
$$

$P_d^m$ は各基底を $m$ 個分後ろに送る。$d\mid m$ なら恒等行列で跡 $d$、そうでなければ対角成分は全部0。よって $\operatorname{Tr}D^m$ は $N_m$ の法7での値で、四つの場合は $0,2,3,5$。

設問3。各点の茎に同じ原始7乗根による基底を選ぶ。算術の係数作用は [有限体上のTate twistの作用と低次群](../ETO5/index.md#prop-eto5-frobenius-twist) により2倍であり、幾何は4倍。

各成分での切断を原始7乗根の指数 $v_j\in R$ で記す。[幾何ファイバーのGalois作用](#def-eto7-galois-action) の定義例で見たように、$s_{\phi_2}$ は成分 $j$ を $j-1$ に送る。

従って成分 $j$ に引き戻される値は $v_{j-1}$ であり、その茎の元 $\zeta^{v_{j-1}}$ に体自己同型 $\phi_2$ を作用させると $\zeta^{2v_{j-1}}$ になる。

算術の作用はこの二つを合成したものである。逆作用では成分の向きと係数の倍率をともに逆にする。

$$
\begin{aligned}
(\rho(\phi_2)v)_j&=2v_{j-1},\\
(\rho(\phi_2^{-1})v)_j&=4v_{j+1}.
\end{aligned}
$$

実際に合成すれば $2\cdot4v_j=v_j$（法7）である。従って幾何の作用は $e_i\mapsto4e_{i-1}$ であり、行列は $4D$。その $m$ 乗は $4^mD^m$ となる。

$$
\begin{aligned}
\operatorname{Tr}(4D)&=0,\\
\operatorname{Tr}((4D)^2)&=16\cdot2\equiv4,\\
\operatorname{Tr}((4D)^3)&=64\cdot3\equiv3,\\
\operatorname{Tr}((4D)^6)&=1\cdot5\equiv5\pmod7.
\end{aligned}
$$

最後に $4^3\equiv1$ なので $4^6\equiv1$ を使った。係数を変えれば点の集合は同じでも跡は変わる。これは一般の係数で点数そのものを跡と同一視できないことの具体例である。
<!-- solution-end -->

## 7. 次講への接続

有限体上の射の固定点と、コホモロジーの幾何 Frobenius 作用を区別できるようになりました。次講では素数の冪で変化する有限係数の群を両立させ、逆極限から得る係数で曲線のコホモロジーを扱います。
