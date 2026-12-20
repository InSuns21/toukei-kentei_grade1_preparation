# SURG16 次元別総合：高次元Poincaréの証明・滑らかな版の反例と4次元への境界

## 1. 何を証明したいのか

ホモトピー同値は空間の連続変形で保存される情報を表します。位相同相は連続で逆も連続な一対一対応を、微分同相はさらに滑らかな座標の互換性を要求します。[多様体のTOP・PL・DIFF構造](../SURG13/index.md#def-surg13-categories) で区別した三つのカテゴリーを、ここでは同じ球面について比較します。

$$
\text{微分同相}\ \Longrightarrow\ \text{位相同相}
\ \Longrightarrow\ \text{ホモトピー同値}.
$$

第一の含意では滑らかな写像と逆が連続、第二では逆写像が合成を恒等写像にするからです。高次元 Poincaré 定理の位相版は、一方が標準球面のとき第二の含意を逆にできるという主張です。滑らかな版は第一まで逆にすることを求めます。本講では既習の幾何的証明をつなぎ、次元の境界を確認します。

## 2. 6次元以上の証明を組み立てる

[滑らかなホモトピー球面](../../CBO/CBO11/index.md#def-cbo11-homotopy-sphere) $\Sigma^n$（上付きの $n$ は次元）から二つの閉円板の内部を除きます。残り $W$ を球面から球面へ行くコボルディズムと見れば、[Smale の h-cobordism 定理](../../CBO/CBO7/index.md#thm-cbo7-smale-h-cobordism)を使うための条件を検査できます。

[高次元ホモトピー球面の二円板表示](../../CBO/CBO11/index.md#thm-cbo11-two-disks) と [次元6以上の滑らかなホモトピー球面の位相同相](../../CBO/CBO12/index.md#thm-cbo12-high-dimensional-poincare) を組み合わせると次の経路になります。$n\ge6$ とする。閉滑らかなホモトピー球面 $\Sigma^n$ は二つの滑らかな $n$ 円板の境界を微分同相で貼り合わせた多様体として表され、位相同相型は標準 $S^n$ である。

見取り図：二つの穴を開けた部分 $W$ が積になることを示し、片方の円板と積を一つの円板にまとめます。最後の貼り合わせは Alexander trick でほどきます。

<!-- proof-start -->
### 証明

### 二円板を除く

互いに素な拡大座標球を二つ取り、それぞれ内側の閉円板 $D_-,D_+$ の内部を除きます。残りの $W$ はコンパクト滑らかな $n$ 次元多様体です。$S_-=\partial D_-$、$S_+=\partial D_+$ と書くと、境界はこの二つの $(n-1)$ 次元球面の非交和です。

[二円板除去後の基本群](../../CBO/CBO11/index.md#lem-cbo11-punctures-pi1) により $\pi_1(W)=1$ です。これは単連結な $\Sigma$ を穿孔部分と円板に分け、共通部分の球面が単連結となることから van Kampen の定理を使う結果です。

### 相対ホモロジーを求める

[二円板除去後のホモロジーと境界包含](../../CBO/CBO11/index.md#prop-cbo11-punctures-homology) により $H_{n-1}(W;\mathbb Z)\cong\mathbb Z$、$H_0(W;\mathbb Z)\cong\mathbb Z$ でその他は零、両境界包含は整数ホモロジー同型です。相対長完全列で

$$
H_i(S_\pm)\longrightarrow H_i(W)
\longrightarrow H_i(W,S_\pm)
\longrightarrow H_{i-1}(S_\pm)\longrightarrow H_{i-1}(W)
$$

となります。ここで $i$ はホモロジーの次数で、係数はすべて整数です。最初の写像が全射なので、$H_i(W)$ から相対群への写像は零です。完全性により境界準同型 $H_i(W,S_\pm)\to H_{i-1}(S_\pm)$ は単射です。一方、最後の写像が単射なので境界準同型の像は零です。従って $H_i(W,S_\pm)=0$ です（$i\ge1$）。次数0でも両者が道連結なので相対群は零です。

両球面と $W$ は単連結であり、滑らかな多様体はCW型を持つため、[単連結CW複体のホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead) から境界包含はホモトピー同値です。

### 積構造を得る

ここで $W$ の次元は $n$ です。$n\ge6$ と単連結性を確認したので [ホモトピー球面の穿孔部分の積構造](../../CBO/CBO11/index.md#thm-cbo11-punctures-product) が適用でき、$W\cong S^{n-1}\times[0,1]$。片方の円板にこの襟を加えた部分は再び円板なので [高次元ホモトピー球面の二円板表示](../../CBO/CBO11/index.md#thm-cbo11-two-disks) で $\Sigma\cong D^n_-\cup_fD^n_+$ となります。

### 貼り合わせを解消する

[Alexander trickによる円板への同相延長](../../CBO/CBO12/index.md#thm-cbo12-alexander-extension) により、$r=\|x\|$、$u=x/\|x\|\in S^{n-1}$（$x\ne0$）と書いて、第二円板上の同相を

$$
F_{f^{-1}}(ru)=rf^{-1}(u)\quad(0<r\le1),\qquad F_{f^{-1}}(0)=0
$$

と定めます。ここで $f^{-1}$ は境界微分同相の逆であり、$F_{f^{-1}}$ はその放射状延長です。第一円板で恒等、第二円板で $F_{f^{-1}}$ とする写像は境界の $u\sim f(u)$ を $u\sim u$ に送ります。第二円板での逆は $F_f$ です。実際、$0<r\le1$ では

$$
F_f(F_{f^{-1}}(ru))=rf(f^{-1}(u))=ru.
$$

原点も固定します。逆順の合成も恒等写像なので商空間上の同相になります。[二円板の恒等貼り合わせ](../../CBO/CBO12/index.md#thm-cbo12-double-disk-sphere) は上下半球で標準球面と同相なので結論を得ます。
<!-- proof-end -->

この経路は [次元6以上の滑らかなホモトピー球面の位相同相](../../CBO/CBO12/index.md#thm-cbo12-high-dimensional-poincare) の証明を、使用した仮定ごとに組み立て直したものです。最後の放射状延長は原点で滑らかとは限りません。[放射状延長の原点での微分可能性](../../CBO/CBO12/index.md#prop-cbo12-radial-differentiability) によれば、原点で微分可能なら境界写像は直交線形写像の制限でなければなりません。これは位相版の証明が滑らかな版を与えない具体的な理由です。

## 3. 次元5と任意の位相多様体

5次元では穿孔部分 $W$ も5次元であり、両境界包含がホモトピー同値でも上の積構造定理の次元条件を満たしません。別の定理として [Smaleの5次元位相球面定理](../SURG12/index.md#thm-surg12-smale-five) を使います。一方、$\Theta_5=0$ から得る球面同士の h-cobordism は6次元です。この違いによって [5次元滑らかなホモトピー球面の標準性](../SURG12/index.md#cor-surg12-smooth-five) が従います。

任意の位相多様体は初めから滑らかな座標を持つとは限りません。[Kirby–SiebenmannのPL障害](../SURG13/index.md#thm-surg13-ks) は次元5以上で PL 構造を持つ障害を $H^4(M;\mathbb Z/2)$ に置きます。$M\simeq S^n$、$n\ge5$ ならこの群は零です。従って PL 構造が存在し、[高次元PL Poincaré定理](../SURG13/index.md#thm-surg13-pl-poincare) で PL 同相を得れば、構造を忘れて位相同相になります。これは [高次元位相Poincaré定理](../SURG13/index.md#thm-surg13-top-poincare) の経路です。

<a id="ref-surg16-summary"></a>

### 次元とカテゴリーによるPoincaréの結論

閉 $n$ 次元多様体 $M$ が $S^n$ とホモトピー同値とする。

- 位相カテゴリーで $n\ge5$ なら標準球面と位相同相である。
- PL カテゴリーで $n\ge5$ なら標準PL球面とPL同相である。
- 滑らかなカテゴリーで $n=5$ なら標準球面と微分同相である。
- 滑らかなカテゴリーで $n=7$ には標準球面と微分同相でないものが存在する。
- 位相カテゴリーで $n=4$ なら標準球面と位相同相である。

第一・第二の主張は [高次元位相Poincaré定理](../SURG13/index.md#thm-surg13-top-poincare) と [高次元PL Poincaré定理](../SURG13/index.md#thm-surg13-pl-poincare) です。第三は [5次元滑らかなホモトピー球面の標準性](../SURG12/index.md#cor-surg12-smooth-five)、第四は [Milnorの滑らかな障害](../SURG14/index.md#thm-surg14-obstruction) の $h=2,j=-1$ の例です。第五は [位相的4次元Poincaré定理](../../TOP4D/TOP4D19/index.md#thm-top4d19-topological-poincare) です。Freedman, *The topology of four-dimensional manifolds*, J. Differential Geometry 17 (1982), 357–453, Theorem 1.6 の位相分類から得る結論です。4次元の位相分類の証明はこの講の範囲を越えます。

| 次元 | 位相同相への経路 | 滑らかな分類 |
|---|---|---|
| 5 | Smaleの別定理／PL経路 | 標準（$\Theta_5=0$） |
| 6以上 | 滑らかな場合は二円板経路、一般TOPはPL経路 | 次元ごとに異なる |
| 7 | 二円板経路 | [向き付き28類](../SURG15/index.md#thm-surg15-theta-seven) |
| 4 | Freedmanの位相定理 | 高次元の証明は適用できない |

## 4. 4次元ではどの操作が止まるのか

手術では代数的交叉数を打ち消すだけでなく、幾何的な交叉点を実際に消す必要があります。符号が反対の交叉点二つを結ぶ曲線で囲まれた境界を持つ円板（Whitney円板）を使って、一方の部分多様体を動かし交叉点の対を消す方法が Whitney trick です。円板の内部が他の部分と交わらず、必要な法束の条件を満たすことが重要です。

[SURG3の一般位置の議論](../SURG3/index.md#thm-surg3-general-position) と同様に、横断交叉では接空間の和が周囲の接空間になります。次元の足し算がどこで変わるかを計算します。

<a id="prop-surg16-whitney"></a>

<!-- formal-statement-start -->
> **命題（Whitney円板の次元計算）**
> $n\ge4$ とする。$n$ 次元滑らかな多様体の内部にある二つの2次元部分多様体が横断的に交わるなら、交叉の期待次元は $4-n$ である。従って $n>4$ では横断的な内部交叉は空であり、$n=4$ では孤立した交叉点が残り得る。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

交叉点 $p$ で接空間を $U,V$、周囲の接空間を $T_pM$ とします。横断性とは $U+V=T_pM$ であることです。線形空間の次元公式に代入すると

$$
\dim(U\cap V)=\dim U+\dim V-\dim(U+V)=2+2-n.
$$

横断交叉の接空間が $U\cap V$ であるので、$n>4$ なら右辺が負となり交叉点が存在するという仮定と矛盾します。$n=4$ なら次元0であり、交叉が空である必要はありません。
<!-- proof-end -->

例えば $\mathbb R^4$ で $\mathbb R^2\times\{0\}$ と $\{0\}\times\mathbb R^2$ は原点だけで交わり、接空間の和は全空間です。4次元では円板同士や円板と2次元面の内部交叉が新たに生じ得ます。この次元計算だけで全ての高次元Whitney操作が可能とは言えませんが、4次元で単純な一般位置による除去が破綻する理由は分かります。

また、前講の [ホモトピー球面の群](../SURG15/index.md#def-surg15-theta) の導入で用いた、座標円板を除いて標準の反射で貼り合わせる連結和の構成そのものは4次元にも適用できます。向き付き微分同相類について、連結和は結合的・可換で標準球面を単位元とするので可換モノイドをなします。ここでは4次元でも群になると仮定しているわけではありません。各類の逆元の存在は追加条件であり、$n\ge5$ を仮定した前講の群構造の定理を外挿することはできません。

## 5. 2026年12月の研究報告の読み方

[位相的4次元Poincaré定理](../../TOP4D/TOP4D19/index.md#thm-top4d19-topological-poincare) は、滑らかな4次元ホモトピー球面が標準球面と同相であることを保証します。従って滑らかな予想への反例が存在しても位相定理と矛盾しません。

2026年12月20日の資料確認時点では、反例の存在について二つの形式証明と第三者による検証報告があります。

- [OpenAIの12月4日公開版](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/381.md)：Khovanovホモロジーと skein lasagna module に基づく論文群と、別の形式化経路（トーラス充填・非可換モノポール計数）を区別します。
- [Anthropic系の12月7日公開版](https://github.com/manolesc/ExoticFourSphere/tree/5845c7a2c1838138f1b73a862cb7225736977f77)：別の Lean 開発による存在命題です。
- [Andrew Sutherland (MIT) の12月8日検証報告](https://math.mit.edu/~drew/exotic4sphere/)：両開発のビルド、カーネル再検査、標準3公理への依存、比較用の命題との照合を報告しています。

命題の対応を数学の言葉で読むと、OpenAI の比較命題 O は Hausdorff な境界のない滑らかな4次元多様体について、標準 $S^4$ とのホモトピー同値から微分同相が常には従わないという否定命題です。Anthropic の A はコンパクト、Hausdorff、第二可算の滑らかな4次元多様体で、ホモトピー同値は存在し微分同相は存在しないという存在命題です。OpenAI の内部命題 H は位相同相が存在し微分同相が存在しない多様体の存在です。

A から O へは反例を全称命題に代入すれば矛盾します。H から A へは位相同相がホモトピー同値を与え、標準球面のコンパクト性・Hausdorff性・第二可算性が同相で移ることを使います。A から H へは [位相的4次元Poincaré定理](../../TOP4D/TOP4D19/index.md#thm-top4d19-topological-poincare) を使います。検証報告は O から A への逆向きも、球面とホモトピー同値な Hausdorff 多様体のコンパクト性などを確立して形式化したと述べています。

存在命題の形式検証は重要ですが、付随する全論文の証明、Yamabe不変量の具体的な値、無限個の相異なる微分同相型、連結和モノイドの逆元の有無まで一括して検証したものではありません。本講の到達点はこれらの命題の差と、高次元の手術論の適用範囲を理解することです。新しい4次元固有の証明の再構成は別の学習段階に委ねます。

## 演習

<a id="ex-surg16-a01"></a>

### SURG16-A01 次元条件

- Level: A

$n=5,6,7$ の穿孔ホモトピー球面 $W^n$ の次元と、球面同士を結ぶコボルディズム $V^{n+1}$ の次元を並べ、Smaleの積構造定理の次元条件 $\dim\ge6$ を満たすものを答えてください。

<!-- solution-start -->
**詳細解答**

$n=5$ では $W^5,V^6$、$n=6$ では $W^6,V^7$、$n=7$ では $W^7,V^8$ です。[Smale の h-cobordism 定理](../../CBO/CBO7/index.md#thm-cbo7-smale-h-cobordism) の次元条件を満たさないのは $W^5$ のみです。ただし次元条件だけで定理を使えるわけではなく、両境界包含がホモトピー同値であり単連結性なども必要です。
<!-- solution-end -->

<a id="ex-surg16-a02"></a>

### SURG16-A02 写像の含意

- Level: A

同じ次元の閉滑らかな多様体について、微分同相、位相同相、ホモトピー同値の含意を書き、7次元の反例で逆が成立しない箇所を示してください。

<!-- solution-start -->
**詳細解答**

微分同相は滑らかな逆を持つので位相同相です。位相同相 $f$ の逆 $g$ は $gf=\mathrm{id}$、$fg=\mathrm{id}$ を満たすのでホモトピー同値です。[Milnorの滑らかな障害](../SURG14/index.md#thm-surg14-obstruction) に $h=2,j=-1$ を代入すると $M_{2,-1}$ は位相球面ですが $\lambda=8\equiv1\pmod7$。位相同相から微分同相への逆は成立しません。
<!-- solution-end -->

<a id="ex-surg16-a03"></a>

### SURG16-A03 交叉の次元

- Level: A

4、5、6次元の周囲で二つの2次元円板が横断的に交わるときの期待次元を求めてください。

<!-- solution-start -->
**詳細解答**

[Whitney円板の次元計算](#prop-surg16-whitney) の式は $2+2-n$。順に $0,-1,-2$ です。負の期待次元では横断的な交叉が存在できないため空です。0では孤立した点が残り得ます。
<!-- solution-end -->

<a id="ex-surg16-a04"></a>

### SURG16-A04 反例の否定形

- Level: A

集合 $\mathcal M$ を閉滑らかな4次元多様体のクラスとし、$H(M)$ は $M\simeq S^4$、$D(M)$ は $M\cong_{\rm diff}S^4$ とします。$\forall M\in\mathcal M,\ H(M)\Rightarrow D(M)$ の古典論理での否定を書いてください。

<!-- solution-start -->
**詳細解答**

全称命題の否定は反例の存在です。含意 $H\Rightarrow D$ の否定は $H\land\neg D$。従って $\exists M\in\mathcal M,\ H(M)\land\neg D(M)$ です。単に $D(M)$ が未確認という主張ではありません。
<!-- solution-end -->

<a id="ex-surg16-b01"></a>

### SURG16-B01 二円板の貼り合わせ

- Level: B

$f:S^{n-1}\to S^{n-1}$ を微分同相とします。$D^n_-\cup_fD^n_+$ から恒等貼り合わせへの同相を具体的に作ってください。

<!-- solution-start -->
**詳細解答**

[Alexander trickによる円板への同相延長](../../CBO/CBO12/index.md#thm-cbo12-alexander-extension) で $F_{f^{-1}}$ を作ります。第一円板は恒等写像、第二円板は $F_{f^{-1}}$ とします。同一視される $u$ と $f(u)$ の像は両方 $u$ です。よって商へ連続写像が降ります。逆は第一円板の恒等と第二円板の $F_f$ で、両合成は恒等です。恒等貼り合わせを上下半球に対応させると $S^n$ になります。原点での滑らかさはこの証明では保証しません。
<!-- solution-end -->

<a id="ex-surg16-b02"></a>

### SURG16-B02 放射状延長の失敗

- Level: B

$f(u)=Au/\|Au\|$、$A=\operatorname{diag}(2,1,\ldots,1)$、$n\ge2$ とします。放射状延長が原点で微分可能でないことを示してください。

<!-- solution-start -->
**詳細解答**

$A$ は標準基底で第1成分だけを2倍する可逆な線形写像です。従って単位ベクトル $u$ について $Au\ne0$ であり、正規化した $f(u)$ は球面上にあります。逆写像は

$$
v\longmapsto A^{-1}v/\|A^{-1}v\|
$$

です。例えば $A^{-1}f(u)=u/\|Au\|$ を正規化すれば $u$ に戻ります。両写像は滑らかなので $f$ は球面の微分同相です。

$F_f$ は $F_f(tu)=tf(u)$（$0<t\le1$）、$F_f(0)=0$ と定める放射状延長です。各標準基底 $e_i$ について $Ae_i$ は $e_i$ の正の定数倍なので $f(e_i)=e_i$ です。

もし原点で微分可能なら、[放射状延長の原点での微分可能性](../../CBO/CBO12/index.md#prop-cbo12-radial-differentiability) により原点での全微分 $L=DF_f(0):\mathbb R^n\to\mathbb R^n$ は直交線形写像で、$f(u)=Lu$ です。この関係は $t$ を正の実数として

$$
Lu=\lim_{t\downarrow0}\frac{F_f(tu)-F_f(0)}{t}=f(u)
$$

からも確かめられます。$Le_i=e_i$ なら任意の $x=\sum_i x_i e_i$ に対して $Lx=\sum_i x_i e_i=x$ なので $L=I$ です。

しかし $u=(e_1+e_2)/\sqrt2$ では $Au=(2e_1+e_2)/\sqrt2$、$\|Au\|=\sqrt{5/2}$ です。従って

$$
f(u)=\frac{2e_1+e_2}{\sqrt5}\ne u.
$$
矛盾です。別の滑らかな延長が存在しないという主張ではありません。
<!-- solution-end -->

<a id="ex-surg16-b03"></a>

### SURG16-B03 位相予想との両立

- Level: B

閉滑らかな4次元多様体 $M$ が $S^4$ とホモトピー同値で微分同相ではないと仮定します。位相的4次元Poincaré定理と矛盾しないことを述べ、4次元ホモトピー球面の向き付き微分同相類の連結和モノイド（ここでは便宜上 $\Theta_4$ と書きます）が群になることも従うか答えてください。

<!-- solution-start -->
**詳細解答**

[位相的4次元Poincaré定理](../../TOP4D/TOP4D19/index.md#thm-top4d19-topological-poincare) により $M$ は $S^4$ と位相同相です。しかし位相同相から微分同相は従いません。従って両立します。また存在命題は一つの非標準元の存在だけです。連結和に関する逆元の存在は別の全称命題であり、存在命題からは従いません。
<!-- solution-end -->

<a id="ex-surg16-b04"></a>

### SURG16-B04 モノイドの逆元

- Level: B

非負整数 $\mathbb N_0$ の加法は可換モノイドです。1が逆元を持たないことを示し、連結和の4次元で何を別に証明すべきか述べてください。

<!-- solution-start -->
**詳細解答**

単位元は0です。$1+b\ge1$ が全ての $b\in\mathbb N_0$ で成立するので $1+b=0$ の解はありません。可換性、結合性、単位元の存在は逆元の存在を含意しません。4次元の微分同相類の連結和でも、各 $[M]$ に対し $[M]+[N]=[S^4]$ となる $[N]$ の存在を別に示す必要があります。
<!-- solution-end -->

<a id="ex-surg16-c01"></a>

### SURG16-C01 証明の台帳を作る

- Level: C

閉滑らかなホモトピー球面が6、5、7、4次元で与えられたとします。

1. 位相同相の結論を得る経路を各次元について述べてください。
2. 5次元と7次元の滑らかな結論の違いを説明してください。
3. 4次元の存在命題の形式検証から無限個の反例の存在が直ちには従わないことを論理式で述べてください。

<!-- solution-start -->
**詳細解答**

(1) 6と7では二円板除去後のコボルディズムの次元がそれぞれ6と7です。境界包含がホモトピー同値で単連結なので [ホモトピー球面の穿孔部分の積構造](../../CBO/CBO11/index.md#thm-cbo11-punctures-product) を適用し、二円板表示を経て [Alexander trickによる円板への同相延長](../../CBO/CBO12/index.md#thm-cbo12-alexander-extension) で位相同相を得ます。5では穿孔部分の次元が5で積構造の定理を適用できないので [Smaleの5次元位相球面定理](../SURG12/index.md#thm-surg12-smale-five) を引用します。4では [位相的4次元Poincaré定理](../../TOP4D/TOP4D19/index.md#thm-top4d19-topological-poincare) を使います。

(2) 5では [5次元滑らかなホモトピー球面の標準性](../SURG12/index.md#cor-surg12-smooth-five) により全て標準です。7では [7次元ホモトピー球面群の計算](../SURG15/index.md#thm-surg15-theta-seven) により向き付き28類です。特に7次元では非標準類が存在しますが、個々の入力の微分同相型までは次元だけで決まりません。

(3) $P(M)$ を反例であるという条件とします。$\exists M\,P(M)$ は一つの証人の存在です。無限個の相異なる微分同相型の存在には任意の正整数 $k$ に対して $k$ 個の証人 $M_1,\ldots,M_k$ が存在し、各 $P(M_i)$ と全ての $i\ne j$ について $M_i\not\cong_{\rm diff} M_j$ を示す必要があります。1個の証人を繰り返してもこの条件は満たせません。
<!-- solution-end -->
