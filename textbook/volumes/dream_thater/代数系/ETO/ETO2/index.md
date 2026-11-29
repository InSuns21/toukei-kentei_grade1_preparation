# ETO2 有限エタール被覆・幾何的基本群とGalois作用

前講では平方根を付け加えると、基底の一点の上に二つの根が現れることを見ました。今度は、根を一つ選ぶのではなく、根の集合全体とその置換を調べます。根の置換を保持しておけば、係数体を拡大する前の情報を復元できます。この仕組みを一般のスキームへ移すため、後半では被覆の対称性を集めた群を構成します。

## 1. 有限な被覆を選ぶ

開埋込みも[エタール射](../ETO1/index.md#def-eto1-etale)でした。しかし開集合への制限では点が消えることがあります。ここでは基底上の各アフィン開集合の逆像を[有限A代数](../../AG/AG1-06/index.md#def-ag1-06-finite-algebra)で表せる射に限定します。

<a id="def-eto2-finite-etale"></a>

<!-- formal-statement-start -->
> **定義（有限エタール被覆）**
>
> スキームの射 $f:Y\to X$ が有限であるとは、任意のアフィン開集合 $U=\operatorname{Spec}A$ の逆像が $\operatorname{Spec}B$ となり、$B$ が有限生成 $A$-加群であることをいう。
>
> 有限かつエタールな射を有限エタール被覆という。本講では空被覆や全射でないものも含める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto2-finite-etale -->

**定義の確認**。 $A=\mathbb Q$、$B=\mathbb Q[T]/(T^2-2)$ とし、$\theta$ を $T$ の剰余類とします。基底の非空アフィン開集合は全体だけで、逆像は $\operatorname{Spec}B$ です。

割る多項式 $P(T)=T^2-2$ は最高次係数が $1$ です。割り算で任意の剰余類は $a+b\theta$（$a,b\in A$）と書けます。次数 $2$ 未満の非零多項式は $P$ の倍数になれないので、この表示は一意です。従って $1,\theta$ は基底であり、有限性が確認できました。空開集合の逆像も空です。

エタール性は [標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale)を使います。$P'$ は $T$ に関する形式微分で、係数は固定します。$P$ はモニック、局所化する元は $1$ であり、$\theta^2=2$ から

$$
P'(\theta)=2\theta,\qquad
(2\theta)\frac{\theta}{4}=\frac{\theta^2}{2}=1.
$$

従って $P'$ の像は単元で、標準エタール表示の条件を満たします。有限性とエタール性の両方が成立します。

<!-- definition-example-end -->

一方 $A=k[t]$ の主開集合 $D(t)$ の埋込みはエタールですが、$A[t^{-1}]$ は有限生成 $A$-加群ではありません。有限個の Laurent 多項式の負の指数には下限 $-N$ があり、それらの $A$-線形結合には $t^{-N-1}$ が現れないからです。

## 2. 体上の被覆を分類する

体の上では有限という条件は有限次元という条件です。基底を代数閉体へ移したとき、有限エタール代数は根が重ならない有限個の点になります。ここで [分離拡大](../../FLD/FLD2/index.md#def-fld2-distinct-conjugates)とは、各元の最小多項式が代数閉包で重根を持たない代数拡大でした。まずこれを環の計算から確かめます。

<a id="thm-eto2-field-algebra"></a>

<!-- formal-statement-start -->
> **定理（体上の有限エタール代数の分類）**
>
> $k$ を体、$B$ を有限次元可換 $k$-代数とする。$B$ がエタールであるための必要十分条件は、有限個の有限分離拡大 $L_i/k$ の直積に同型となることである。
>
> 空の直積は零環とする。
<!-- formal-statement-end -->

### 証明の見取り図

代数閉体上では標準エタール表示の微分係数が単元であるため、局所的に重根が取り除かれます。有限次元性から点は有限個しかなく、それらを中国剰余定理で分けます。元の体に戻したときに残る各体拡大も、重根を持てないため分離的です。

<!-- proof-start -->
### 証明

$B$ が零環なら空の直積に対応し、エタール性は空スキーム上で空虚に成り立ちます。以下では $B\ne0$ とします。

$B$ がエタールとします。$K$ を $k$ の代数閉包とし、$C=B\otimes_k K$ と置きます。[エタール代数の基底変換](../ETO1/index.md#prop-eto1-base-change)により $C$ はエタールです。

有限次元代数 $D$ について、素イデアル $\mathfrak p$ による商 $D/\mathfrak p$ は有限次元整域です。非零元による乗法は単射で、有限次元なので全射でもあり、逆元を持ちます。従って商は体で、すべての素イデアルは極大です。異なる極大イデアルは互いに素です。任意の相異なる $r$ 個の極大イデアルに対して[有限個のイデアルの中国剰余定理](../../RNG/RNG2/index.md#thm-rng2-crt-finite)は全射を与えます。

$$
D\longrightarrow\prod_{i=1}^{r}D/\mathfrak m_i.
$$

$r=1$ の場合は単なる商写像です。右辺の次元は少なくとも $r$ なので、極大イデアルの数は $\dim_k D$ 以下です（$D$ の基礎体を $k$ と書きました）。

$C$ の各点では [エタール射の局所標準形（Stacks Project, Lemma 29.37.14）](https://stacks.math.columbia.edu/tag/02GH)を適用します。近傍の座標環は $(K[T]/(P))_g$ と書け、$P$ はモニック、$P'$（$T$ に関する形式微分）の像はそこで単元です。

$K$ 上で $P$ を一次因子に分解し、中国剰余定理で相異なる根ごとの因子 $K[T]/((T-a)^m)$ に分けます。

$g(a)=0$ なら $g$ の像は $T-a$ の倍数なので冪零です。その冪零元を逆にできる環は零環だけです。$g(a)\ne0$ なら $g$ と $(T-a)^m$ は互いに素で、$g$ の像は単元です。残る因子では $P'$ の像も単元なので、$T=a$ で評価して $P'(a)\ne0$ を得ます。[重根の形式微分判定](../../FLD/FLD2/index.md#thm-fld2-repeated-root-gcd)により $m=1$ です。残る因子はすべて $K$ です。

よって $C$ のすべての極大イデアルでの局所環は体 $K$ です。ここで局所化を全部取れば元が検出できることを確認します。

$c\ne0$ ならその零化イデアル $\{d:dc=0\}$ は真のイデアルであり、ある極大イデアル $\mathfrak m$ に含まれます。もし $c/1=0$ が $C_{\mathfrak m}$ で成立すれば、$\mathfrak m$ の外の元が $c$ を零化して矛盾します。

従ってすべての局所化で零になる元は零です。冪零元は体への局所化ですべて零になるので、$C$ は冪零元を持ちません。

$B\to C$ は $k$-ベクトル空間の基底を $K$ に拡張する写像なので単射です。従って $B$ も冪零元を持ちません。

有限個の極大イデアルの共通部分に属する $b$ を取ります。$C$ の任意の極大イデアルの $B$ への逆像は素イデアル、従って極大イデアルです。よって $b$ の像は $C$ のすべての極大イデアルに属します。

各局所環は体なのでそこでの像は零です。先ほどの局所化による検出から $C$ で零となり、単射性から $b=0$ です。従って中国剰余定理の全射は同型となります。

$$
B\simeq\prod_i B/\mathfrak m_i=\prod_i L_i.
$$

各 $L_i$ は有限次元体です。もしある $\alpha\in L_i$ が $k$ 上[分離的な元](../../FLD/FLD2/index.md#def-fld2-distinct-conjugates)でないなら、その最小多項式 $P_\alpha$ は $K$ 上で重根を持ちます。[重根の形式微分判定](../../FLD/FLD2/index.md#thm-fld2-repeated-root-gcd)に対応して

$$
k(\alpha)\otimes_k K\simeq K[T]/(P_\alpha)
$$

には非零冪零元があります。実際、相異なる一次因子を一度ずつ掛けた多項式の類は非零ですが、その十分高い冪は $P_\alpha$ で割り切れます。$k(\alpha)\subset L_i$ の単射は体上のテンソル積で保たれ、$L_i\otimes_k K$ は $C$ の直積因子です。これは $C$ に非零冪零元がないことと矛盾します。ゆえに $L_i/k$ は分離的です。

逆に各 $L_i/k$ が有限分離拡大なら、有限個の生成元を順に添加し、各段階の分離最小多項式の微分が非零、従って単元となります。[標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale)で各段階の平方零持ち上げは存在し一意です。各段階を順に持ち上げれば全拡大についても一意です。体上の有限次元性から平坦で、有限表示性は各段階の有限個の関係式を合わせて従います。有限直積のスペクトルは有限非交和で、各因子上でエタール性の局所条件が成り立ちます。直積は有限次元なので全体も有限エタールです。
<!-- proof-end -->

例えば $\mathbb R[T]/(T^2+1)=\mathbb C$ は一つの体なのでスペクトルは一点です。しかし $\mathbb C$ へ基底変換すると二点に分かれます。

$$
\mathbb C\otimes_{\mathbb R}\mathbb C
\simeq \mathbb C[T]/((T-i)(T+i))
\simeq \mathbb C\times\mathbb C.
$$

最後の同型は二根での評価です。複素共役は二根を交換します。この交換を忘れると、二つの実点を持つ $\operatorname{Spec}(\mathbb R\times\mathbb R)$ と区別できなくなります。

## 3. 幾何点とファイバー関手

[点上のファイバーと幾何学的ファイバー](../../AG/AG3-05/index.md#def-ag3-05-fiber)では、剰余体を代数閉包へ拡大しました。今回もこの拡大した点を使い、被覆の上にある選択肢を有限集合として取り出します。

<a id="def-eto2-geometric-point"></a>

<!-- formal-statement-start -->
> **定義（幾何点）**
>
> スキーム $X$ に対し、代数閉体 $\Omega$ のスペクトルからの射
>
> $\bar x:\operatorname{Spec}\Omega\to X$ を幾何点という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto2-geometric-point -->

**定義の確認**。 $\mathbb R\hookrightarrow\mathbb C$ は単位元を保つ体の埋め込みで、反対向きの射 $\operatorname{Spec}\mathbb C\to\operatorname{Spec}\mathbb R$ を与えます。$\mathbb C$ は代数閉体なので幾何点です。恒等射 $\operatorname{Spec}\mathbb R\to\operatorname{Spec}\mathbb R$ は $\mathbb R$ が代数閉体でないので、この定義の幾何点ではありません。

<!-- definition-example-end -->

$X$ 上の有限エタール被覆を対象とし、$X$ への射と可換な射を射とする圏を $\mathrm{FEt}(X)$ と書きます。空スキームも対象です。被覆を取り替える射がファイバーの元をどう移すかも記録します。[共変関手の定義](../../../基礎論系/CAT/CAT1-06/index.md#def-cat1-06-functor)に従い、恒等射と合成を保つ対応を作ります。

<a id="def-eto2-fiber-functor"></a>

<!-- formal-statement-start -->
> **定義（ファイバー関手）**
>
> 幾何点 $\bar x$ の係数体を $\Omega$ とする。$X$ 上の有限エタール被覆 $Y$ を次の有限集合に送る関手を定める。

$$
F_{\bar x}(Y)=\operatorname{Hom}_X(\operatorname{Spec}\Omega,Y).
$$

> ここで $\operatorname{Hom}_X$ は $X$ への合成が $\bar x$ に等しい射全体である。被覆間の射 $h:Y\to Z$ は $u\mapsto h\circ u$ を誘導する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto2-fiber-functor -->

**定義の確認**。 $X=\operatorname{Spec}\mathbb R$、$\Omega=\mathbb C$、$Y=\operatorname{Spec}\mathbb C$ とします。$F_{\bar x}(Y)$ の元は $\mathbb R$-代数準同型 $\mathbb C\to\mathbb C$、すなわち $i\mapsto i,-i$ の二つです。$Y\to X$ はこの二元を $F_{\bar x}(X)$ の唯一の元へ送ります。恒等射の作用は恒等写像であり、$h$ の後に $j$ を合成すれば $(j\circ h)\circ u=j\circ(h\circ u)$ なので合成も保ちます。

<!-- definition-example-end -->

ファイバー積の普遍性により、この集合は幾何点に沿う引戻し $Y\times_X\operatorname{Spec}\Omega$ の $\Omega$-有理点集合です。有限性とエタール性は基底変換で保たれます。有限性は加群の有限生成元をテンソル積で移せば確認でき、エタール性は[エタール代数の基底変換](../ETO1/index.md#prop-eto1-base-change)によります。[体上の有限エタール代数の分類](#thm-eto2-field-algebra)を $\Omega$ 上で適用すれば、ファイバーは有限個の $\operatorname{Spec}\Omega$ の非交和です。

## 4. 体の対称性と有限集合

$k^s$ を代数閉包 $K$ 内で $k$ 上分離的な元をすべて集めた体（分離閉包）とします。ここで [有限 Galois 拡大](../../FLD/FLD4/index.md#def-fld4-finite-galois)とは有限・分離・正規な体拡大です。有限個のそのような元は、それぞれの分離最小多項式の分解体を合成して得られる有限 Galois 拡大 $E/k$ に含まれます。このため $k^s$ は有限 Galois 拡大の合併です。

正規性により各自己同型は $E$ を保つので、制限は群準同型です。その核は $E$ を点ごとに固定する元全体です。二つの有限 Galois 中間拡大の合成体も有限 Galois 拡大で、その制限の核は元の二つの核の共通部分です。これらの核は正規部分群なので、各左剰余類を開集合の基として群の積・逆元が連続な位相を定められます。

<a id="def-eto2-absolute-galois"></a>

<!-- formal-statement-start -->
> **定義（絶対 Galois 群）**
>
> 体 $k$ の分離閉包 $k^s$ を固定する。$k$ を固定する $k^s$ の体自己同型全体を $G_k$ と書く。
>
> 有限 Galois 中間拡大 $E/k$ に対する制限の核を単位元の近傍基とする位相を入れる。この位相を持つ $G_k$ を絶対 Galois 群という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto2-absolute-galois -->

**定義の確認**。 $k=\mathbb R$ なら $k^s=\mathbb C$ です。$i$ の像は $\pm i$ であり、両方が自己同型を与えます。従って $G_{\mathbb R}=\{1,c\}$（$c$ は複素共役）です。$E=\mathbb C$ への制限の核は $\{1\}$ なので、この場合の位相は離散です。

<!-- definition-example-end -->

群 $G_k$ の有限集合 $S$ への左作用を考えます。$S$ に離散位相を入れます。各 $s\in S$ の固定部分群を次のように書きます。

$$
G_s=\{\sigma\in G_k:\sigma\cdot s=s\}.
$$

$S$ が離散なので、作用写像の連続性は各 $s$ を固定した次の写像の連続性と同値です。

$$
G_k\longrightarrow S,\qquad \sigma\longmapsto\sigma\cdot s.
$$

$\tau\cdot s$ の逆像は左剰余類 $\tau G_s$ なので、これは各 $G_s$ が開であることと同値です。有限集合なので固定部分群を全元について交わらせても開であり、ある有限 Galois 拡大 $E/k$ への制限の核を含みます。

従って作用は有限商 $\operatorname{Gal}(E/k)$ を経由します。逆にそのような有限商を経由する作用は連続です。

制限写像 $G_k\to\operatorname{Gal}(E/k)$ が全射であることには代数閉包への埋め込み延長を使います。$E$ を含む部分体から $K$ への埋め込みを、$E$ 上の指定された自己同型を延長するものに限定して、延長関係で順序づけます。鎖の合併は再びそのような埋め込みです。

[Zorn の補題](../../../基礎科目/F0/F0-00A3/index.md#thm-zorn)により極大な埋め込みが存在します。その定義域が $K$ 全体でないとき、その外の元の最小多項式の係数を埋め込みで移し、$K$ 内の根を選べば定義域を一元拡大でき、極大性に反します。

こうして得た体準同型を $\iota:K\to K$ とします。部分体 $\iota(K)$ は代数閉体で $k$ を含みます。$K$ の各元は $k$ 上代数的、従って $\iota(K)$ 上代数的です。代数閉体に非自明な代数拡大はないので $\iota(K)=K$ となります。分離的な元は分離的な元へ移り、逆写像もそうなので $k^s$ 上の自己同型を得ます。

有限連続左 $G_k$-集合を対象とし、作用を保つ写像を射とする圏を考えます。このような写像 $\varphi:S\to S'$ はすべての $\sigma,s$ について $\varphi(\sigma\cdot s)=\sigma\cdot\varphi(s)$ を満たすので同変写像と呼びます。以下で使う $G/H$ は部分群 $H$ による左剰余類 $gH$ の集合であり、$H$ が正規とは限らないので一般には群ではありません。

<a id="thm-eto2-field-galois-sets"></a>

<!-- formal-statement-start -->
> **定理（体上の有限エタール被覆と Galois 集合の対応）**
>
> $k$ を体、$G_k$ をその絶対 Galois 群とする。有限エタール $k$-代数 $B$ に対し次を対応させる。

$$
S_B=\operatorname{Hom}_{k\text{-alg}}(B,k^s),
\qquad \sigma\cdot u=\sigma\circ u.
$$

> これは $\mathrm{FEt}(\operatorname{Spec}k)$ と有限連続左 $G_k$-集合の圏の同値を与える。特に、連結な被覆は空でない推移的な作用と対応する。
<!-- formal-statement-end -->

### 証明の見取り図

有限集合を軌道に分け、一つの軌道を部分群の剰余類集合と見ます。有限 Galois 理論でその部分群から固定体を復元します。さらに作用を保つ写像が体の埋め込みと逆向きに対応することを確かめます。

<!-- proof-start -->
### 証明

[体上の有限エタール代数の分類](#thm-eto2-field-algebra)より $B=\prod_i L_i$ とできます。体への準同型は直積の単位冪等元を $0$ または $1$ へ送り、そのうちちょうど一つを $1$ に送ります。従って $S_B$ は各 $L_i$ の埋め込み集合の非交和です。

すべての $L_i$ を $k^s$ に埋め込んだときに得られる部分体を含む有限 Galois 拡大 $E/k$ を選び、$G=\operatorname{Gal}(E/k)$ とします。各 $L_i$ を $E$ の部分体と見なせます。$H_i=\operatorname{Gal}(E/L_i)$ とすると

$$
G/H_i\longrightarrow\operatorname{Hom}_k(L_i,E),
\qquad gH_i\longmapsto g|_{L_i}
$$

は全単射です。同じ制限を与える $g,g'$ は $g^{-1}g'\in H_i$ を満たします。全射性は[有限代数拡大上への埋め込み延長](../../FLD/FLD2/index.md#thm-fld2-finite-field-map)と $E/k$ の正規性によります。左からの乗法は埋め込みへの合成に一致し、作用は連続です。

逆に有限連続 $G_k$-集合 $S$ を取り、その作用が経由する有限 Galois 拡大 $E/k$ を選びます。各軌道の代表 $s$ の固定部分群を $H$ とすれば、$gH\mapsto g\cdot s$ は軌道への同変全単射です。

[有限 Galois 理論の基本定理](../../FLD/FLD4/index.md#thm-fld4-fundamental-galois)から $L=E^H$ に対し $\operatorname{Gal}(E/L)=H$ です。従って各軌道を $\operatorname{Spec}L$ で復元し、非交和にすれば $S$ 全体が得られます。

次に射を調べます。二つの推移的な作用を持つ集合 $G/H,G/J$ の同変写像は $H$ の像 $gJ$ によって一意に決まります。像が許される条件は

$$
h gJ=gJ\quad(h\in H)
\quad\Longleftrightarrow\quad g^{-1}Hg\subset J.
$$

[有限 Galois 理論の基本定理](../../FLD/FLD4/index.md#thm-fld4-fundamental-galois)により $J$ は $E^J$ を点ごとに固定する自己同型全体です。従って $h\in H$ と $x\in E^J$ を取ると、条件は次のように書き換えられます。

$$
g^{-1}hg(x)=x
\quad\Longleftrightarrow\quad
h(g(x))=g(x).
$$

全ての $h,x$ にこの等式を要求すると $g(E^J)\subset E^H$ となります。従って制限写像

$$
g|_{E^J}:E^J\longrightarrow E^H
$$

は $k$-埋め込みです。逆に任意のそのような埋め込みは [有限代数拡大上への埋め込み延長](../../FLD/FLD2/index.md#thm-fld2-finite-field-map)と正規性によって $E$ の自己同型へ延長でき、同じ埋め込みを与える延長は同じ $gJ$ を定めます。スペクトルを取ると向きが反転して、元の同変写像と同じ向きになります。

非交和の場合も、各推移的成分の像は一つの軌道に入ります。成分の行き先と上の埋め込みを選ぶことが、被覆間の射を選ぶことに一致します。よって関手は充満忠実であり、軌道からの復元により本質的全射です。集合として扱える同型類の代表に制限して [圏の同値の判定](../../../基礎論系/CAT/CAT1-09/index.md#thm-cat1-09-equivalence-criterion)を適用できます。実際、有限次元 $k$-代数は有限次元の座標空間 $k^n$ 上の積と単位元のデータで記述でき、有限集合も $\{1,\ldots,n\}$ 上の作用で記述できるので、いずれも同型類の代表を集合から選べます。これで圏の同値が示されました。

最後に体のスペクトルは一点で連結です。有限個のその非交和は、因子が一つのときに限って連結です（空はここでは除きます）。これは軌道が一つという条件に対応します。
<!-- proof-end -->

例として $\mathbb R$ 上の二元集合を考えると、共役が両元を固定する作用は $\mathbb R\times\mathbb R$、交換する作用は $\mathbb C$ から得られます。

## 5. 一般の基底の対称性

体ではすべての被覆に一貫して働く対称性が $G_k$ でした。一般の連結スキームでも、各ファイバーの置換が[自然同型](../../../基礎論系/CAT/CAT1-07/index.md#def-cat1-07-natural-isomorphism)の条件を満たすなら、それを同じ種類の対称性と見なせます。

<a id="def-eto2-fundamental-group"></a>

<!-- formal-statement-start -->
> **定義（エタール基本群）**
>
> 空でない連結スキーム $X$ と幾何点 $\bar x$ に対し

$$
\pi_1(X,\bar x)=\operatorname{Aut}(F_{\bar x})
$$

> と置く。元は各有限エタール被覆 $Y$ に対するファイバーの置換 $a_Y$ の族であり、任意の被覆間の射 $h:Y\to Z$ に対して

$$
F_{\bar x}(h)\circ a_Y=a_Z\circ F_{\bar x}(h)
$$

> を満たす。有限個のファイバー上で恒等置換となる元の集合を単位元の近傍基とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto2-fundamental-group -->

**定義の確認**。 $X=\operatorname{Spec}\mathbb R$ とし、$\bar x:\operatorname{Spec}\mathbb C\to X$ を実数の包含から誘導される幾何点とします。すべての被覆のファイバー上で埋め込み $u$ を $c\circ u$ に送ると置換の族が得られます。$h$ が環準同型 $b:B_Z\to B_Y$ に対応するなら、射が誘導する写像は $u\mapsto u\circ b$ です。従って

$$
(c\circ u)\circ b=c\circ(u\circ b).
$$

自然性の条件が成り立ち、共役を二度作用させると恒等族になるのでエタール基本群の元です。$Y=\operatorname{Spec}\mathbb C$ では二つの元を交換するため恒等族ではありません。

<!-- definition-example-end -->

有限離散群の直積の閉部分群と位相群として同型な群を副有限群といいます。直積の位相では有限個の座標を指定した集合が開集合の基を与えます。ここではファイバーの有限置換群への射影によって位相が記述されます。固定したアフィン開被覆上で有限生成代数の表示と貼り合わせの同型を選ぶことで、有限被覆の同型類は集合として扱えます。その代表を取ると、自然な置換の族は各有限集合の置換群の直積に入ります。合成と逆写像は各成分で計算され、自然性を保つので部分群になります。各射 $h:Y\to Z$ に対する自然性の等式は二つの有限離散座標だけの条件であり、閉条件です。全ての射についてその閉条件を交わらせても閉集合です。直積から誘導される位相の単位元の近傍基は、定義の有限個のファイバー上での恒等置換条件と一致します。

<a id="thm-eto2-galois-category"></a>

<!-- formal-statement-start -->
> **定理（有限エタール被覆のエタール基本群による分類）**
>
> 空でない連結スキーム $X$ と幾何点 $\bar x$ に対し、$\pi_1(X,\bar x)$ は副有限群である。
>
> ファイバー関手は有限エタール被覆の圏と、この群の有限連続左作用を持つ集合の圏との同値を与える。
<!-- formal-statement-end -->

これは [Stacks Project, Lemma 58.5.5](https://stacks.math.columbia.edu/tag/0BL6) と [Theorem 58.6.2](https://stacks.math.columbia.edu/tag/0BQ8) の一般 Galois 圏の分類定理です。一般スキームで被覆を十分な対称性を持つ被覆によって支配し、有限被覆上の両立する置換の族から全作用を復元する部分は引用します。体上の分類については前節で証明しました。この同値は有限非交和を保つので、空でない被覆が連結であることは、ファイバーの作用が推移的であることと対応します。連結な被覆は二つの空でない被覆の非交和に分解できず、有限集合も二つ以上の軌道があればそのように分解されるためです。

体上の場合を具体的に調べます。まず $\bar x$ を第4節で固定した代数閉包 $K$ による幾何点とします。一般の幾何点の係数体 $\Omega$ を使うなら、その中の $k$ 上分離的な元からなる分離閉包を使います。別に固定した分離閉包との比較には $k$ 上の同型の選択が必要です。

この選択のもとで $\pi_1(\operatorname{Spec}k,\bar x)\simeq G_k$ を得ます。有限 Galois 拡大 $E/k$ のファイバーの元は $E\to K$ という $k$-埋め込みです。正規性からその値は $E$ に入り、$G=\operatorname{Gal}(E/k)$ と同一視できます。被覆自身の自己射が右からの乗法を与えます。

実際、自己射に対応する環の自己同型 $b:E\to E$ に対し、ファイバー上の写像は $g\mapsto g\circ b=gb$ です。自然な置換 $a_E$ はこの右乗法と可換ですから、$g$ を右から作用させて

$$
a_E(g)=a_E(1g)=a_E(1)g
$$

となります。拡大 $E\subset E'$ 間ではファイバー上の射は埋め込みの制限 $r:\operatorname{Gal}(E'/k)\to\operatorname{Gal}(E/k)$ です。自然性を恒等元に適用すると $r(a_{E'}(1))=a_E(1)$ となり、$a_E(1)$ の族は両立します。

両立する自己同型を有限 Galois 拡大の合併 $k^s$ 上で定義すれば $G_k$ の元となり、逆も成立します。任意の有限ファイバーは [体上の有限エタール被覆と Galois 集合の対応](#thm-eto2-field-galois-sets)により軌道 $G/H$ の非交和です。正則作用 $G$ から $G/H$ への全射 $g\mapsto gH$ に自然性を適用すれば、各軌道上での置換は $gH\mapsto a_E(1)gH$ と決まり、各軌道の包含写像に対する自然性から全体でも決まります。近傍基も有限拡大への制限の核と一致します。

<a id="eto2-frobenius-fixed-points"></a>

## 6. 有限体では Frobenius の軌道を数える

$k=\mathbb F_q$ とします。[相対 Frobenius 自己同型](../../FLD/FLD3/index.md#thm-fld3-relative-frobenius)より、$E=\mathbb F_{q^n}$ 上で $F:a\mapsto a^q$ は位数 $n$ の自己同型です。[有限体拡大は分離的かつ正規](../../FLD/FLD3/index.md#cor-fld3-finite-extension-separable-normal)であり、[有限 Galois 拡大の Galois 群の位数](../../FLD/FLD4/index.md#cor-fld4-galois-order-degree)は $n$ なので、この自己同型が群全体を生成します。

従って有限被覆の対称性は $F$ 一つの置換で記述できます。有限集合上の任意の置換は有限位数 $n$ を持つので、$\mathbb F_{q^n}$ の Galois 群を経由する連続作用を与えます。

$B=\mathbb F_{q^2}\times\mathbb F_{q^3}$ を考えると、ファイバーは二元の軌道と三元の軌道です。各軌道の長さを $d$ とすると、軌道の元は代表 $u$ を使い $F^j u$（$0\le j<d$）と書けます。

正整数 $m$ に対し、反復作用は次のようになります。

$$
F^m(F^j u)=F^{j+m}u.
$$

添字は $d$ を法として考えるので、固定される条件は $d\mid m$ です。その場合は軌道の全元を固定します。

$\mathbf 1_{d\mid m}$ はこの条件が成立すれば $1$、そうでなければ $0$ を表す指示記号です。$S_B^{F^m}$ は $F^m$ の固定点集合です。

$$
|S_B^{F^m}|=2\,\mathbf 1_{2\mid m}+3\,\mathbf 1_{3\mid m}.
$$

これは $\operatorname{Spec}B$ の $\mathbb F_{q^m}$-有理点数でもあります。実際、$k$-準同型 $B\to k^s$ が $\mathbb F_{q^m}$ に値を取る条件は $F^m\circ u=u$ です。$F^m$ の固定体は $T^{q^m}-T$ の根全体であり、$\mathbb F_{q^m}$ に一致します。

| $m$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 固定点数 | 0 | 2 | 3 | 2 | 0 | 5 |

ここでは体自己同型 $a\mapsto a^q$ を算術 Frobenius とします。逆元を幾何 Frobenius と呼ぶ規約は ETO7 で詳しく扱います。

## 7. 幾何と算術を分離する

基礎体による根の置換と、代数閉包上でも残る幾何学的な被覆の対称性を区別します。$X$ が代数閉包 $K$ に基底変換した後も連結であるとき、幾何的に連結といいます（任意の体拡大での連結性と同値であることは [Stacks Project, §33.7](https://stacks.math.columbia.edu/tag/0361) によります）。例えば $\operatorname{Spec}k$ は基底変換すると $\operatorname{Spec}K$ なので幾何的に連結です。

<a id="def-eto2-geometric-fundamental-group"></a>

<!-- formal-statement-start -->
> **定義（幾何的基本群）**
>
> $X$ を体 $k$ 上の幾何的に連結なスキームとする。$K$ を $k$ の代数閉包とし、$X_K=X\times_k\operatorname{Spec}K$ と置く。
>
> $X_K$ の幾何点 $\bar x$ を選んだとき、$\pi_1(X_K,\bar x)$ を幾何的基本群という。$X$ 側のエタール基本群には $\bar x$ の合成を基点として用いる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto2-geometric-fundamental-group -->

**定義の確認**。 $X=\operatorname{Spec}\mathbb R$ なら $X_K=\operatorname{Spec}\mathbb C$ は連結で、恒等射を幾何点にできます。[体上の有限エタール被覆と Galois 集合の対応](#thm-eto2-field-galois-sets)により $X_K$ 上の被覆は有限個の点だけです。代数閉体の絶対 Galois 群は自明なので、幾何的基本群は自明です。一方 $X$ のエタール基本群には共役が残ります。

<!-- definition-example-end -->

基底変換による被覆の引戻しはファイバー関手と整合します。可換群の場合に学んだ[短完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-short-exact)の像と核の一致という考え方を、ここでは非可換群にも適用します。端の自明群を $1$ と書き、左の単射・中央の像と核の一致・右の全射を要求します。射 $X\to S$ に対し $S$ 上の被覆を $X$ 上へ引き戻してからファイバーの置換を適用すると、$S$ 側のファイバーの自然な置換が得られます。従ってエタール基本群の射はスキームの射と同じ向きです。

<a id="thm-eto2-arithmetic-exact"></a>

<!-- formal-statement-start -->
> **定理（エタール基本群の幾何・算術完全列）**
>
> $k$ を体、$X$ を幾何的に連結な有限型 $k$-スキームとする。代数閉包 $K$ と $X_K$ 上の幾何点 $\bar x$ を選ぶ。このとき副有限群の短完全列が存在する。

$$
1\longrightarrow\pi_1(X_K,\bar x)
\longrightarrow\pi_1(X,\bar x)
\longrightarrow G_k\longrightarrow1.
$$

> 各射は基底変換の射および構造射から誘導される。
<!-- formal-statement-end -->

この定理は [Stacks Project, Lemma 58.14.3](https://stacks.math.columbia.edu/tag/0BTU) を引用します。原定理の準コンパクト（任意の開被覆から有限部分被覆を選べる）・準分離（アフィン開集合二つの交わりが準コンパクト）という条件は有限型 $k$-スキームで満たされます。実際、有限個の有限型 $k$-代数のスペクトルで覆え、各座標環は Noether 環です。従って全体は Noether 位相空間となり、開集合の交わりも準コンパクトです。完全とは、左の射が単射、右の射が全射であり、中間で左の像が右の核に一致することです。

幾何的な被覆を有限拡大へ降ろして比較することが左の単射の核心です。一方 $k'/k$ が有限分離拡大なら、$X_{k'}$ は $X_K$ の連続全射像として連結です。従って体上の連結被覆を引き戻しても連結性が保たれます。[有限エタール被覆のエタール基本群による分類](#thm-eto2-galois-category)では連結被覆は推移的な有限作用に対応します。右の射の像はコンパクト性により閉じているため、もし真部分群なら有限商で真部分群に写り、その商の正則作用を制限すると推移的でなくなります。従って連結性の保存から右の全射が従います。

二つの射の合成が自明であることは体上の分類からも確認できます。有限分離拡大 $L/k$ に対し、$L\otimes_k K$ は $[L:k]$ 個の $K$ の直積です。従って体から来た被覆を $X_K$ まで引き戻すと $X_K$ の有限個の非交和になり、そのファイバー上の自然な置換は各成分の包含写像によって恒等に固定されます。よって左の射の像は右の写像の核に含まれます。逆の包含には被覆の降下が必要です。これらの一般的な降下と完全性の証明は引用定理に委ねます。

$X=\operatorname{Spec}\mathbb F_{q^2}$ を $\mathbb F_q$ 上で考えると、$X$ は連結ですが $X_K$ は二点なので幾何的に連結ではありません。この場合 $G_{\mathbb F_{q^2}}\to G_{\mathbb F_q}$ は全射でありません。有限商 $\operatorname{Gal}(\mathbb F_{q^2}/\mathbb F_q)$ への制限は、前者から来る元について恒等元です。しかし算術 Frobenius はその有限商の非自明元に写ります。従って幾何連結性を落とすと右の全射が壊れます。

## 8. 演習

### ETO2-A1 有限性とエタール性

- Level: A

$\mathbb F_5[T]/(T^2-2)$ が有限エタール代数であることを示し、幾何学的ファイバーの点数を求めよ。

<!-- solution-start -->
**詳細解答**

$\theta$ は $T$ の剰余類である。第1節の定義例と同じく、最高次係数が $1$ の多項式 $P(T)=T^2-2$ による割り算で $1,\theta$ が基底なので有限である。局所化する元は $1$ である。$T$ に関する形式微分 $P'=2T$ の像に対して

$$
(2\theta)(4\theta)=8\theta^2=16=1
$$

が成立する。従って[標準エタール表示の判定](../ETO1/index.md#thm-eto1-standard-etale)によりエタールである。代数閉包では $\theta^2=2$ の根を $a,-a$ と書ける。$a\ne0$ かつ標数は $5$ なので二根は異なる。[中国剰余定理](../../RNG/RNG2/index.md#thm-rng2-crt-two)で二つの体の直積となり、ファイバーの点数は $2$ である。
<!-- solution-end -->

### ETO2-A2 非分岐性の失敗

- Level: A

$B=k[T]/(T^2)$ が有限でもエタールでないことを平方零持ち上げで示せ。

<!-- solution-start -->
**詳細解答**

$\theta$ を $T$ の剰余類とすると、$1,\theta$ が基底なので有限である。$C=k[\epsilon]/(\epsilon^2)$、$I=(\epsilon)$ と取る。二つの $k$-代数準同型 $B\to C$ を $T\mapsto0,\epsilon$ によって作れる。いずれの像も二乗が零で、定義関係を満たす。$C/I$ への合成はどちらも $T\mapsto0$ だが、$C$ 上では異なる。[非分岐代数の定義](../ETO1/index.md#def-eto1-unramified)の単射条件が壊れる。
<!-- solution-end -->

### ETO2-A3 直積のファイバー

- Level: A

$B=\mathbb R\times\mathbb C$ の幾何学的ファイバーと共役の作用を求めよ。

<!-- solution-start -->
**詳細解答**

体への準同型は二つの直積因子の一方を選ぶ。実数因子からは恒等埋め込みただ一つ、複素数因子からは $i\mapsto i,-i$ の二つがある。[ファイバー関手](#def-eto2-fiber-functor)の値は三元集合で、共役は実数因子の元を固定し、複素数因子由来の二元を交換する。従って軌道の長さは $1,2$ である。
<!-- solution-end -->

### ETO2-A4 置換と点数

- Level: A

$\mathbb F_q$ 上の有限エタール被覆の Frobenius 置換が長さ $1,1,4$ の軌道を持つ。$m=1,2,4$ での $\mathbb F_{q^m}$-有理点数を求めよ。

<!-- solution-start -->
**詳細解答**

[固定点と有理点の対応](#eto2-frobenius-fixed-points)を用いる。長さ $1$ の二軌道はすべての $m$ で二点を寄与する。長さ $4$ の軌道は $F^m$ の作用で $m$ 個分ずれるので、$4\mid m$ のとき四点を寄与し、それ以外は零である。従って点数は $2+4\mathbf 1_{4\mid m}$ であり、順に $2,2,6$ である。
<!-- solution-end -->

### ETO2-A5 自然性を直接確かめる

- Level: A

$X=\operatorname{Spec}\mathbb R$ とする。任意の有限エタール実代数 $B$ に対し、$u:B\to\mathbb C$ を複素共役と合成する操作がファイバー関手の自己同型となることを示せ。またその位数を求めよ。

<!-- solution-start -->
**詳細解答**

複素共役 $c$ は実数を固定するので $c\circ u$ も実代数準同型である。$c^2=1$ から、この操作は各ファイバー上の全単射である。被覆間の射に対応する環準同型を $b:D\to B$ とすると、誘導される写像は $u\mapsto u\circ b$ である。

$$
c\circ(u\circ b)=(c\circ u)\circ b.
$$

従って[エタール基本群の定義](#def-eto2-fundamental-group)の自然性を満たす。二回の合成は恒等族で、$B=\mathbb C$ では二つの埋め込みを交換するので恒等族ではない。位数は $2$ である。
<!-- solution-end -->

### ETO2-B1 同変写像と固定体

- Level: B

有限 Galois 拡大 $E/k$ の群が位数 $6$ の巡回群 $G=\langle g\rangle$ とする。$H=\langle g^2\rangle$、$J=G$ とする。$G/H\to G/J$ と逆向きの同変写像の個数を求め、対応する体の射を説明せよ。

<!-- solution-start -->
**詳細解答**

$H$ の位数は $3$ で、$G/H$ は二元、$G/J$ は一元である。前者から後者への写像は一つだけで、自動的に同変である。逆向きの写像は $G/H$ の全 $G$ 固定点を選ぶ必要がある。しかし $g$ は二元を交換するのでそのような点はない。

[有限 Galois 理論の基本定理](../../FLD/FLD4/index.md#thm-fld4-fundamental-galois)より $[E^H:k]=6/3=2$、$E^J=k$ である。環の射は逆向きなので、唯一の写像は $k\to E^H$ に対応する。逆向きの $k$-埋め込み $E^H\to k$ は二次元から一次元への単射になってしまうので存在しない。
<!-- solution-end -->

### ETO2-B2 連結性が壊れる基底変換

- Level: B

$X=\operatorname{Spec}\mathbb F_{q^3}$ を $\mathbb F_q$ 上で考える。$X$ と $X_{\overline{\mathbb F_q}}$ の連結性を比較し、エタール基本群の構造射が全射でないことを示せ。

<!-- solution-start -->
**詳細解答**

元の環は体でスペクトルは一点なので連結である。[有限体拡大は分離的かつ正規](../../FLD/FLD3/index.md#cor-fld3-finite-extension-separable-normal)であり、[有限分離拡大の埋め込み数](../../FLD/FLD4/index.md#thm-fld4-separable-embedding-count)は次数 $3$ に等しい。代数閉包へのテンソル積は三つの異なる根に対応する三つの体の直積になる。従って基底変換後は三点の非交和で連結でない。

構造射が誘導するエタール基本群の写像は絶対 Galois 群の包含である。$\mathbb F_{q^3}$ を固定する自己同型は $\operatorname{Gal}(\mathbb F_{q^3}/\mathbb F_q)$ への制限で恒等元になる。一方 $F:a\mapsto a^q$ の制限は[相対 Frobenius 自己同型](../../FLD/FLD3/index.md#thm-fld3-relative-frobenius)より位数 $3$ である。よって $F$ は像に入らず、全射でない。
<!-- solution-end -->

### ETO2-B3 体の積を復元する

- Level: B

有限連続 $G_{\mathbb F_q}$-集合で、Frobenius が $(12)(345)$ と作用するものに対応する代数を構成せよ。またこの集合の自己同型で作用と可換なものの個数を求めよ。

<!-- solution-start -->
**詳細解答**

軌道の長さは $2,3$ である。[体上の有限エタール被覆と Galois 集合の対応](#thm-eto2-field-galois-sets)より対応する代数は

$$
B=\mathbb F_{q^2}\times\mathbb F_{q^3}.
$$

同変な全単射は軌道を軌道へ移すが、軌道の大きさが異なるので二軌道を交換できない。長さ $d$ の軌道で一元の像を選ぶと残りの像は $F^j$ を作用させることで決まる。どの $d$ 個の選択も全単射を与える。従って個数は $2\cdot3=6$ である。環側でも各体の自己同型群の位数はそれぞれ $2,3$ で、同じ個数となる。
<!-- solution-end -->

### ETO2-B4 有理点と完全列の分裂

- Level: B

$X$ を幾何的に連結な有限型 $k$-スキームとし、$k$-有理点 $s:\operatorname{Spec}k\to X$ が存在するとする。構造射を $p:X\to\operatorname{Spec}k$ とする。代数閉包上の幾何点を $s$ から選び、エタール基本群の完全列の右側に右逆写像が存在することを示せ。

<!-- solution-start -->
**詳細解答**

代数閉包 $K$ に対し $\operatorname{Spec}K\to\operatorname{Spec}k$ を基点とし、その $s$ による合成を $X$ の基点とする。$s$ は $k$ 上の射なので

$$
p\circ s=\operatorname{id}_{\operatorname{Spec}k}.
$$

エタール基本群の射は被覆の引戻しを通じて定まり、二回の引戻しは合成の引戻しと一致する。従って $(p\circ s)_*=p_*\circ s_*$ である。[体上の有限エタール被覆と Galois 集合の対応](#thm-eto2-field-galois-sets)と[エタール基本群による分類と体上の同定](#thm-eto2-galois-category)により $\pi_1(\operatorname{Spec}k)=G_k$ だから

$$
p_*\circ s_*=\operatorname{id}_{G_k}.
$$

よって $s_*:G_k\to\pi_1(X,\bar x)$ は右逆写像である。[エタール基本群の幾何・算術完全列](#thm-eto2-arithmetic-exact)の右の全射は、この有理点を選ぶことで分裂する。分裂しても二つの群が直積になるとは限らない。$s_*(G_k)$ による核への共役作用が非自明な場合があるからである。
<!-- solution-end -->

### ETO2-C1 点数から被覆を復元する

- Level: C

$\mathbb F_q$ 上の有限エタール被覆 $Y$ の候補データとして、幾何学的ファイバーの元が全部で $8$ 個と報告された。$\mathbb F_q,\mathbb F_{q^2},\mathbb F_{q^3},\mathbb F_{q^4}$ 上の有理点数が順に $1,3,4,7$ である。

1. 長さ $1,2,3,4$ の Frobenius 軌道の個数を求めよ。
2. このデータを満たす被覆が存在するか判定せよ。存在しないなら、幾何学的ファイバーの点数の最小修正値を求めよ。
3. 修正後の被覆の座標環と $\mathbb F_{q^{12}}$ 上の有理点数を求めよ。

<!-- solution-start -->
**詳細解答**

長さ $d$ の軌道の個数を $a_d$、$\mathbb F_{q^m}$-有理点数を $N_m$ とする。[固定点と有理点の対応](#eto2-frobenius-fixed-points)を用いる。各軌道は $d\mid m$ のとき $d$ 個の固定点を寄与するので

$$
N_m=\sum_{d\mid m}d a_d.
$$

1. $m=1$ では $a_1=N_1=1$ である。$m=2$ では $1+2a_2=3$ より $a_2=1$。$m=3$ では $1+3a_3=4$ より $a_3=1$。$m=4$ では $1+2+4a_4=7$ より $a_4=1$ となる。
2. 既に長さ $1,2,3,4$ の軌道だけで $1+2+3+4=10$ 元が必要である。他の軌道の元数は非負なので $8$ 元という仮定と矛盾する。最小修正値は $10$ であり、他の軌道がないとき実現する。
3. [体上の有限エタール被覆と Galois 集合の対応](#thm-eto2-field-galois-sets)より座標環は

$$
B=\mathbb F_q\times\mathbb F_{q^2}
\times\mathbb F_{q^3}\times\mathbb F_{q^4}.
$$

$1,2,3,4$ はいずれも $12$ を割るため全軌道の全元が固定される。従って $N_{12}=10$ である。逆に点数データから軌道を求めるときは、各 $a_d$ が非負整数であり、総元数と両立するかも検査する必要がある。
<!-- solution-end -->

## 9. 次に進むために

有限被覆は根の集合とその一貫した置換を保持します。体上の被覆ではこの置換から体の直積を復元できました。次講では有限性を要求しないエタール射も近傍として扱い、近傍上のデータを貼り合わせる仕組みを学びます。

参考文献：J. S. Milne, [Lectures on Étale Cohomology](https://www.jmilne.org/math/CourseNotes/lec.html), v2.21 (2013), §3 (The Étale Fundamental Group)。一般分類と幾何・算術完全列の引用は本文に示した Stacks Project, Chapter 58, §§58.5–58.6, 58.14 によります。
