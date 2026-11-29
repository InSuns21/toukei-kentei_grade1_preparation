# CYC3 固有pushforward・平坦pullback・次数と射影公式

前講までに、部分スキームを数える[サイクル群](../CYC1/index.md#def-cyc1-cycle)と、関数の因子を零とする[有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence)を作りました。今度は空間そのものを変えます。二対一の写像で曲線を送ると係数はどうなるでしょうか。逆に点を引き戻すと、二点が衝突して一つに見える場合にも重複度2を残せるでしょうか。

直接前提：[CYC1](../CYC1/index.md)、[CYC2](../CYC2/index.md)、[AG3-12](../../AG/AG3-12/index.md)。

以下、$k$ は体、空間は $k$ 上有限型の分離スキームとします。例では $k=\mathbb C$ とします。

整閉部分スキームには被約構造を入れ、$k(V)$ はその[関数体](../CYC1/index.md#def-cyc1-rational-function)、$\kappa(x)$ は点 $x$ の[剰余体](../../AG/AG3-01/index.md#def-ag3-01-residue-field)です。

$V(I)$ はイデアル $I$ の零点集合を表します。$[V]$ はサイクル群の生成元、$\overline{\alpha}$ はサイクル $\alpha$ のChow類です。

$R_d(X)$ は有理同値を生成する $d$ 次元の関係部分群で、
$$
CH_d(X)=Z_d(X)/R_d(X)
$$
です。負の次元のサイクル群とChow群は零とします。

## 1. 像を数える

閉集合を送っても閉集合になるとは限りません。さらに基底を変更しても閉性を失わないことが、サイクルを射に沿って移すときに重要です。この性質を持つ射を定式化します。分離性とは対角写像が閉埋込みとなること、有限型とは局所的に有限個の代数生成元で記述でき、射が準コンパクト（準コンパクトな開集合の逆像も準コンパクト）であることです。[基底変換](../../AG/AG3-05/index.md#def-ag3-05-base-change)とは、$Y'\to Y$ に対してファイバー積を作り、射の基底を $Y'$ に取り替えることです。

<a id="def-cyc3-proper"></a>

<!-- formal-statement-start -->
> **定義（固有射）**
> スキームの射 $f:X\to Y$ が分離的かつ有限型であり、任意のスキームの射 $Y'\to Y$ による基底変換
$$
X\times_Y Y'\longrightarrow Y'
$$
> が閉写像であるとき、固有射という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc3-proper -->
**定義の確認**。 $Y=\operatorname{Spec} k[t]$、$X=\operatorname{Spec} k[t]/(t)$ の閉埋込みを考えます。座標環の全射なので有限型です。$k[t]/(t)$ を $C$ と置くと $C\otimes_{k[t]}C\simeq C$（乗法が同型）です。[アフィンスキームのファイバー積](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)により対角 $X\to X\times_Y X$ は同型、従って閉埋込みです。

実際、アフィン基底 $\operatorname{Spec} B\to Y$ では[閉部分の基底変換](../../AG/AG3-05/index.md#prop-ag3-05-open-closed-change)により引き戻しは $\operatorname{Spec}(B/tB)\to\operatorname{Spec} B$ であり、閉埋込みは任意の閉集合を閉集合へ送ります。特に全体の像は閉集合 $V(tB)$ です。一般の基底もアフィン開で確認できます。従って固有です。
<!-- definition-example-end -->

ここでは固有射の一般論から、有限射（アフィン局所で座標環が有限生成加群となる射）と射影射が固有であること、固有性が合成・基底変換で保存されることを引用します（[Stacks Project, §29.42](https://stacks.math.columbia.edu/tag/01W0)、[Lemma 29.44.5](https://stacks.math.columbia.edu/tag/01WC)、[Lemma 29.45.11](https://stacks.math.columbia.edu/tag/01WN)）。

例えば $\mathbb P^1_k\to\operatorname{Spec}k$ は固有です。一方 $\mathbb A^1_k\to\operatorname{Spec}k$ は固有でありません。

基底を $\mathbb A^1_k$ に変え、閉集合 $V(st-1)\subset\mathbb A^2$ を $s$ 軸へ送ると、像は $s\ne0$ という真の稠密開集合になるからです。

固有射で整閉部分スキーム $V$ を送ると、その像は閉かつ既約です。像に被約構造を入れたものを $W=f(V)_{\rm red}$ と書きます。$V\to W$ は稠密な像を持つ（支配的な）射であり、関数体の単射 $k(W)\hookrightarrow k(V)$ を誘導します。

[次元と超越次数](../../AG/AG1-09/index.md#thm-ag1-09-dimension-trdeg)から $\dim W\le\dim V$、等号なら有限生成かつ代数的な体拡大なので有限次です。この次数を掛けて像を数える操作を定式化します。

<a id="def-cyc3-push"></a>

<!-- formal-statement-start -->
> **定義（固有pushforward）**
> $f:X\to Y$ を固有射、$V\subset X$ を $d$ 次元の整閉部分スキーム、$W=f(V)_{\rm red}$ とする。
$$
f_*[V]=
\begin{cases}
[k(V):k(W)][W]&\dim W=d,\\
0&\dim W<d.
\end{cases}
$$
> これを整数線形に延長して $f_*:Z_d(X)\to Z_d(Y)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc3-push -->
**定義の確認**。 $f:\mathbb P^1\to\mathbb P^1$ を $[S:T]\mapsto[S^2:T^2]$ とします。両座標が同時に零にならないので射です。有限チャートでは $t=u^2$、無限遠チャートでは $1/t=(1/u)^2$ です。

有限チャートの多項式を偶数次と奇数次の項に分ければ、一意に $a(u^2)+u b(u^2)$ と書けます。従って $k[u]=k[t]\oplus k[t]u$ です。無限遠チャートでも $u,t$ をそれぞれ $1/u,1/t$ に置き換えると同じ分解になります。両チャートで座標環が階数2の自由加群なので有限射、従って[固有射](#def-cyc3-proper)です。$k(t)\subset k(u)$ の拡大次数は2です。実際 $U^2-t$ は $k(t)$ 上既約です。

$t$ が平方なら[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity)から $t=0$ における位数が偶数になるはずですが、局所パラメータ $t$ 自身の位数は1です。従って $f_*[\mathbb P^1]=2[\mathbb P^1]$ です。一方、構造射 $q:\mathbb P^1\to\operatorname{Spec}k$ では次元が1から0へ落ちるため $q_*[\mathbb P^1]=0$ です。

点 $u=0$ の固有pushforwardでは剰余体がともに $k$ なので $f_*[0]=[0]$ です。
<!-- definition-example-end -->

<a id="prop-cyc3-push-compose"></a>

<!-- formal-statement-start -->
> **命題（固有pushforwardの合成）**
> 固有射 $f:X\to Y$、$g:Y\to Z$ と $d\ge0$ に対し、サイクル群上で
$$
(g\circ f)_*=g_*\circ f_*
$$
> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

途中で次元が下がれば回復せず、次元が保たれるときには体拡大次数が乗算されます。

<!-- proof-start -->
### 証明

[固有pushforward](#def-cyc3-push)の定義に従い、基底 $[V]$ を取り、被約像を $W=f(V)_{\rm red}$、$U=g(W)_{\rm red}$ とします。$\dim U\le\dim W\le d$ です。$\dim W<d$ なら両辺零です。$\dim W=d$ でも $\dim U<d$ なら、右辺の第二段階と左辺は零です。三者の次元が等しい場合は有限体拡大の塔
$$
k(U)\subset k(W)\subset k(V)
$$
を得ます。$k(W)$ の $k(U)$ 上の基底と $k(V)$ の $k(W)$ 上の基底の全積が $k(V)$ の $k(U)$ 上の基底となるため、
$$
[k(V):k(U)]=[k(V):k(W)][k(W):k(U)].
$$
これは両辺の $[U]$ の係数の一致です。整数線形性により任意のサイクルで成立します。
<!-- proof-end -->

## 2. 逆像の重複度を忘れない

$u\mapsto u^2$ の $t=0$ の逆像は、点集合としては一つですが、座標環は $k[u]/(u^2)$ です。これを二重点として数えなければ、一般のファイバーにある二点との整合が失われます。まず非被約なスキーム自体に重複度付きのサイクルを対応させます。生成点とは、その閉包が既約成分全体となる点です。$\mathcal O_{T,\eta}$ はその点の局所環、$\ell_B(M)$ は $B$ 加群 $M$ の組成列の単純商の個数（長さ）です。[長さの計算](../CYC1/index.md#lem-cyc1-length)と同じく、局所環では単純商は剰余体です。

<a id="def-cyc3-fundamental-cycle"></a>

<!-- formal-statement-start -->
> **定義（スキームの基本サイクル）**
> $T$ を有限型 $k$-スキームとし、各 $d$ 次元既約成分に被約構造を入れたものを $T_i$、生成点を $\eta_i$ とする。$d$ 次元の基本サイクルを
$$
[T]_d=\sum_{\dim T_i=d}m_i[T_i],
\qquad
m_i=\ell_{\mathcal O_{T,\eta_i}}(\mathcal O_{T,\eta_i})
$$
> とする。
<!-- formal-statement-end -->

生成点の局所環は零次元Noether局所環です。唯一の素イデアルである極大イデアルは冪零であり、その冪で環を濾過すると各商は剰余体上有限次元なので長さは有限です。Noether空間の既約成分は有限個です。

<!-- definition-example-start: def-cyc3-fundamental-cycle -->
**定義の確認**。 $T=\operatorname{Spec}k[u]/(u^2)$ は唯一の既約成分 $P=V(u)$ を持ち、局所環は $B=k[u]/(u^2)$ そのものです。$0\subset (u)\subset B$ の二つの商は
$$
(u)/0\simeq k,\qquad B/(u)\simeq k.
$$
前者は $u^2=0$ により $u$ が作用すると零になる一次元空間です。いずれも単純加群なので
$$
\ell_B(B)=2,\qquad [T]_0=2[P].
$$
<!-- definition-example-end -->

逆像を作るために、[平坦射](../../AG/AG3-12/index.md#def-ag3-12-flat-morphism)を思い出します。平坦性はテンソル積で単射を壊さない条件です。

逆像で次元の添字をそろえるため、さらにすべての空でない[点上のファイバー](../../AG/AG3-05/index.md#def-ag3-05-fiber)の既約成分が同じ次元 $r$ を持つと仮定します。この条件を相対次元 $r$ の平坦射といいます。

[Stacks Project, §42.13, Lemma 42.13.1](https://stacks.math.columbia.edu/tag/02R7) を適用すると、整な $d$ 次元の基底上では各非空逆像の既約成分が基底を支配し、次元は $d+r$ です。基底変換でも平坦性とファイバーの純次元条件は保存されます。この逆像の基本サイクルを取る操作を定義します。

<a id="def-cyc3-pull"></a>

<!-- formal-statement-start -->
> **定義（平坦pullback）**
> $f:X\to Y$ を相対次元 $r$ の平坦射とする。$d$ 次元整閉部分スキーム $W\subset Y$ に対してスキーム論的逆像を $T=X\times_Y W$ と置く。
$$
f^*[W]=[T]_{d+r}.
$$
> これを整数線形に延長して $f^*:Z_d(Y)\to Z_{d+r}(X)$ とする。空の逆像のサイクルは零とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc3-pull -->
**定義の確認**。 $f:\mathbb A^1\to\mathbb A^1$、$t=u^2$ では $k[u]=k[t]\oplus k[t]u$ が自由なので[平坦加群](../../AG/AG3-12/index.md#def-ag3-12-flat-module)です。任意の基底点のファイバーは剰余体上の二次モニック多項式の商で零次元です。従って相対次元0です。

[アフィンファイバー積](../../AG/AG3-05/index.md#thm-ag3-05-affine-product)により点 $t=a$ の逆像の環は $k[u]/(u^2-a)$ です。$a\ne0$ なら二つの異なる根を $\pm b$ として、互いに素な一次式の商の直積 $k\times k$ になり、各長さは1です。

$a=0$ なら[基本サイクルの計算](#def-cyc3-fundamental-cycle)により長さ2です。ここでは $k=\mathbb C$ なので $a\ne0$ の二根は相異なります。
$$
f^*[a]=[b]+[-b]\quad(a=b^2\ne0),
\qquad f^*[0]=2[0].
$$
<!-- definition-example-end -->

また射影 $\mathbb A^1\times Y\to Y$ は自由多項式環から平坦で、相対次元1です。点の逆像は直線、曲線の逆像は曲面となります。固有pushforwardは次元添字を保ち、引き戻しは相対次元だけ上げることに注意します。

## 3. 有理同値を保つ理由

サイクル群上で写像ができても、商群に降りるとは限りません。[有理同値の定義](../CYC1/index.md#def-cyc1-rational-equivalence)に戻って、関係式を生成する因子が再び関係式になることを確かめます。

有限体拡大 $L/K$ に対し、$h\in L^\times$ の乗法 $m_h:L\to L$ は $K$ 線形同型です。基底を選んで得られる乗法の行列の行列式をノルム $N_{L/K}(h)$ とします。$[L:K]$ は $K$ ベクトル空間としての $L$ の次元です。

基底を変えても行列は相似変換され、行列式は変わりません。以下、$N(h)$ と略記します。

$h=a\in K^\times$ の場合、行列は $aI$ なので
$$
N_{L/K}(a)=a^{[L:K]}.
$$

例えば $L=k(u)$、$K=k(t)$、$u^2=t$ のとき、第1節で示した拡大次数2から $(1,u)$ は $K$ 基底です。

乗法の各基底ベクトルへの作用は
$$
m_u(1)=u,\qquad m_u(u)=t.
$$
基底順に係数を並べた列は $(0,1)^{\mathsf T}$ と $(t,0)^{\mathsf T}$ です。写像 $m_u$ 自体と区別し、その基底での行列を $[m_u]_{(1,u)}$ と書きます。
$$
[m_u]_{(1,u)}=\begin{pmatrix}0&t\\1&0\end{pmatrix},
\qquad N_{L/K}(u)=0\cdot0-t\cdot1=-t.
$$

以下の二つの環論・曲線論の結果を証明入力として使います。一般の正規化や有限射の局所理論まで展開せず、Chow群へ降りる論証をここで行います。

- [Stacks Project, Lemma 42.18.1](https://stacks.math.columbia.edu/tag/02RS)：同次元の整スキーム間の支配的固有射 $p:V\to W$ と $h\in k(V)^\times$ に対し $p_*\operatorname{div}_V(h)=\operatorname{div}_W(N_{k(V)/k(W)}h)$。

局所的な内容は、余次元1の点 $\xi\in W$ でノルムの位数がその上の余次元1の点の位数の剰余体次数付き和になるという公式です。
- [Stacks Project, Lemma 42.18.3](https://stacks.math.columbia.edu/tag/02RU)：任意の体 $K$ 上の固有整曲線 $C$ の非零有理関数 $h$ について $\sum_x[\kappa(x):K]\operatorname{ord}_x(h)=0$（閉点全体の有限和）。体 $K$ は代数閉とは限りません。

射影直線に限った計算は[前講以前の結果](../CYC1/index.md#thm-cyc1-line-chow)で確認しました。

<a id="thm-cyc3-push-rational"></a>

<!-- formal-statement-start -->
> **定理（固有pushforwardと有理同値）**
> $f:X\to Y$ を固有射とする。任意の $d\ge0$ について $f_*R_d(X)\subset R_d(Y)$ であり、群準同型
$$
f_*:CH_d(X)\longrightarrow CH_d(Y)
$$
> が誘導される。
<!-- formal-statement-end -->

### 証明の見取り図

因子を作る $(d+1)$ 次元の部分スキームの像について、次元が $d+1,d,d-1$ 以下の三場合に分けます。中間の場合に固有曲線の次数零が効きます。

<!-- proof-start -->
### 証明

$V\subset X$ を $(d+1)$ 次元の整閉部分スキーム、$h\in k(V)^\times$、$W=f(V)_{\rm red}$ とします。$p:V\to W$ は固有です（閉埋込みとの合成、像への制限は基底変換で確認できます）。

$\dim W=d+1$ なら同次元の場合の引用結果（[Stacks Project, Lemma 42.18.1](https://stacks.math.columbia.edu/tag/02RS)）を適用すると
$$
p_*\operatorname{div}_V(h)
=\operatorname{div}_W(N_{k(V)/k(W)}h).
$$
右辺は $R_d(Y)$ の生成元です。$\dim W<d$ なら因子の各成分の像の次元が $d$ 未満なので固有pushforwardは零です。

残る $\dim W=d$ の場合、$K=k(W)$ とし、$W$ の生成点上のファイバー $C=V\times_W\operatorname{Spec}K$ を取ります。アフィン局所では $W$ の座標環の非零元をすべて逆にした局所化で、$V$ が整で支配的なので $C$ は整です。$k(C)=k(V)$、超越次数の塔から
$$
\dim C=\operatorname{trdeg}_{K}k(V)=(d+1)-d=1.
$$
固有性は基底変換で保存されるので $C$ は固有整曲線です。$V$ の $d$ 次元因子成分のうち $W$ を支配するものは $C$ の閉点に対応します。その点の局所環は、既に基底の非零元が単元なので局所化の前後で一致します。

よって位数も変わらず、成分 $Z$ の関数体は対応する閉点 $z$ の剰余体です。支配しない成分は次元落ちで消えるので $[W]$ の係数は
$$
\sum_{z\in C\text{ closed}}[\kappa(z):K]\operatorname{ord}_z(h)=0.
$$
上記固有曲線の結果を使いました。いずれの場合も生成元が $R_d(Y)$ に入ります。線形性から $f_*R_d(X)\subset R_d(Y)$ であり、代表の差が関係部分群に入れば像の差も関係部分群に入るので商への準同型が定義できます。
<!-- proof-end -->

例えば $t=u^2$ の射影直線で $\operatorname{div}(u)=[0]-[\infty]$ を押し出すと $[0]-[\infty]=\operatorname{div}(-t)$ です。全曲線の次数2を点の固有pushforward係数に誤って掛けないことが重要です。

### 平坦射の場合の局所計算

平坦射では因子を引き戻すと、逆像各成分上の関数の因子が重複度付きで現れます。証明に必要な局所長の加法公式を先に確認します。

<a id="lem-cyc3-length"></a>

<!-- formal-statement-start -->
> **補題（一次元局所環の重複度付き長さ）**
> $B$ を一次元Noether局所環、$a$ を非零因子（乗法 $a:B\to B$ が単射）で、$B/aB$ が有限長であるとする。$\mathfrak q$ を $B$ の最小素イデアルとして
$$
\ell_B(B/aB)=
\sum_{\mathfrak q}
\ell_{B_{\mathfrak q}}(B_{\mathfrak q})
\,\ell_B(B/(\mathfrak q,a)).
$$
<!-- formal-statement-end -->

### 証明の見取り図

非被約環でも、素イデアルで割った整域を組成因子のように使います。有限長の部分は核と余核の長さの差を取ると消えます。

<!-- proof-start -->
### 証明

有限生成 $B$ 加群 $M$ に対して乗法 $a$ の核と余核が有限長の場合、
$$
e_a(M)=\ell_B(M/aM)-\ell_B(\ker(a:M\to M))
$$
と置きます。[短完全列](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-short-exact) $0\to M'\to M\to M''\to0$ に乗法 $a$ を縦に並べます。$K_a(N)=\ker(a:N\to N)$ と書くと、核・余核の六項完全列は
$$
0\to K_a(M')\to K_a(M)\to K_a(M'')
$$
$$
\to M'/aM'\to M/aM\to M''/aM''\to0
$$
です。その交代長さの和が零なので、$e_a(M)=e_a(M')+e_a(M'')$ です。

Noether加群 $B$ は素イデアル商 $B/\mathfrak p$ を順次商とする有限濾過を持ちます。

実際、非零の残りの商で非零元の零化イデアルのうち包含に関して極大なものを選ぶと素イデアルになります（$bc$ がその元を殺し $c$ が殺さなければ、$c$ 倍した元の零化イデアルの極大性から $b$ が元を殺す）。その元が生成する部分加群を加え続ければNoether性で停止します。

$a$ が単元なら全ての商が零なので等式は成立します。以下 $a$ は極大イデアルに属するとします。

一次元局所環の素イデアルは最小素イデアルまたは極大イデアルです。$a$ は非零因子なので局所化しても乗法は単射です。最小素イデアル $\mathfrak q$ で局所化した環は零次元Noether局所環です。もし $a\in\mathfrak q$ ならその像は冪零となり、非零環上の乗法が単射であることに矛盾します。従って $a\notin\mathfrak q$ です。

最小素イデアルで割った一次元局所整域では $a$ の核は零、余核は[商の長さの補題](../CYC1/index.md#lem-cyc1-length)により有限長です。

極大イデアルの商では乗法 $a$ は零なので核・余核は同じ剰余体で $e_a=0$ です。従って濾過に沿って全ての核・余核は有限長であり、加法性を使えます。

最小素イデアル $\mathfrak q$ で濾過を局所化すると、$B/\mathfrak q$ の因子だけが剰余体として残ります。その個数が $\ell_{B_{\mathfrak q}}(B_{\mathfrak q})$ です。$B$ 上の乗法 $a$ の核は零なので、濾過の加法性をまとめると主張の等式になります。


<!-- proof-end -->

<a id="thm-cyc3-pull-rational"></a>

<!-- formal-statement-start -->
> **定理（平坦pullbackと有理同値）**
> $f:X\to Y$ を相対次元 $r$ の平坦射とする。任意の $d\ge0$ について $f^*R_d(Y)\subset R_{d+r}(X)$ であり、群準同型
$$
f^*:CH_d(Y)\longrightarrow CH_{d+r}(X)
$$
> が誘導される。
<!-- formal-statement-end -->

### 証明の見取り図

局所的に関数を分子と分母に分けます。平坦性で基底の長さをファイバーの長さ倍にし、補題でその長さを逆像の各成分へ分配します。

<!-- proof-start -->
### 証明

$(d+1)$ 次元の整閉部分スキーム $W\subset Y$ と $h\in k(W)^\times$ を取ります。

$T=X\times_Y W$ は $W$ 上相対次元 $r$ の平坦射です（[平坦性の基底変換による保存](../../AG/AG3-12/index.md#prop-ag3-12-flat-base-change)）。$T$ が空なら零です。

そうでなければ既約成分 $T_i$ は全て $W$ を支配し、次元 $d+1+r$ です。$m_i$ を[基本サイクル](#def-cyc3-fundamental-cycle)の係数とします。

$h_i$ を $k(T_i)$ における $h$ の像とすると非零です。

次のサイクルの等式を $X$ 内で示します。
$$
f^*\operatorname{div}_W(h)=
\sum_i m_i\operatorname{div}_{T_i}(h_i).
$$

$T$ 内の $(d+r)$ 次元の整閉部分スキーム $Z$ の生成点を $\xi$ とし、$W$ での像を $\eta$ とします。

相対次元の仮定から $\dim\overline{\{\eta\}}\ge d$ です。

実際 $k(Z)$ の $k(\eta)$ 上の超越次数は、$\eta$ 上のファイバーの次元 $r$ 以下なので、$\dim Z\le \dim\overline{\{\eta\}}+r$ となります。

$\eta$ が $W$ の生成点なら $h$ はその局所環で単元なので両辺の係数は零です。

残りは $\eta$ が余次元1の点の場合です。$A=\mathcal O_{W,\eta}$、$B=\mathcal O_{T,\xi}$ と置きます。

$A$ は一次元Noether局所整域で、$B$ は純次元 $d+1+r$ の $T$ の余次元1の局所環なので一次元です。

$A\to B$ は平坦局所準同型で、$\mathfrak m_A$ を $A$ の極大イデアルとします。

$\xi$ の剰余体は $k(Z)$ で、
$$
\operatorname{trdeg}_{k(\eta)}k(Z)=r.
$$
ファイバーは純次元 $r$ なので $\xi$ はその既約成分の生成点です。従って $B/\mathfrak m_A B$ はファイバーの生成点の局所環で有限長です。

$h=a/b$ と書き、$a,b\in A\setminus\{0\}$ とします。

$A/(a)$ の組成列を $B$ とテンソル積すると平坦性で完全性が保たれ、各商が $B/\mathfrak m_A B$ になります（$a$ が単元なら組成列は空で、長さは零です）。よって
$$
\ell_B(B/aB)=\ell_A(A/(a))\ell_B(B/\mathfrak m_A B).
$$
$b$ に対しても、$A/(b)$ の組成列をテンソル積するので
$$
\ell_B(B/bB)=\ell_A(A/(b))\ell_B(B/\mathfrak m_A B).
$$

平坦性は $A$ 上の乗法 $a,b$ の単射も保存するので、$B$ 上でこれらは非零因子です。

[一次元局所環の重複度付き長さ](#lem-cyc3-length)を $a,b$ に適用し、二式の差を取ると
$$
\ell_B(B/aB)-\ell_B(B/bB)
=\sum_{\mathfrak q}
\ell_{B_{\mathfrak q}}(B_{\mathfrak q})
\operatorname{ord}_{B/\mathfrak q}(h_i).
$$
ここで $\operatorname{ord}_{B/\mathfrak q}$ は[長さによる位数](../CYC1/index.md#def-cyc1-length-order)で、$h_i$ は $\mathfrak q$ に対応する成分上の関数です。最小素イデアル $\mathfrak q$ は $\xi$ を含む各 $T_i$ に対応し、その局所長は $m_i$ です。一方、先のテンソル積の式の差は
$$
\operatorname{ord}_A(h)\ell_B(B/\mathfrak m_A B).
$$
これは左辺の引き戻しサイクルの $[Z]$ の係数です。従って各係数が一致し、表示したサイクルの等式が得られます。右辺は $(d+1+r)$ 次元の整閉部分スキーム上の因子の和なので $R_{d+r}(X)$ に入ります。生成元と線形性から関係部分群が保存され、商への写像が定義されます。
<!-- proof-end -->

平坦性を外すと何が壊れるでしょうか。原点の閉埋込み $i:\{0\}\to\mathbb A^1$ では $k[t]\xrightarrow{t} k[t]$ の単射がテンソル積後に零写像になります。逆像をそのまま数えると $[0]$ は原点に、$[1]$ は空集合に移りますが、両点は $\mathbb A^1$ 上で有理同値です。

点の群をそのまま逆像に送る方法は有理同値を保ちません。非平坦な射の交叉的な引き戻しは後の講義で別に構成します。

## 4. 次数はどの空間で定義されるか

点を一つの点へ送るとき、固有pushforwardの係数は剰余体の次数になります。固有スキーム上でこれを足すと、Chow類の整数値の不変量が得られます。この重み付き係数和を定義します。

<a id="def-cyc3-degree"></a>

<!-- formal-statement-start -->
> **定義（零次元サイクルの次数）**
> 固有 $k$-スキーム $X$ 上の零次元サイクル $\alpha=\sum_P n_P[P]$ の次数を
$$
\deg(\alpha)=\sum_P n_P[\kappa(P):k]
$$
> とする。これは構造射 $q:X\to\operatorname{Spec}k$ の固有pushforwardに対応する整数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc3-degree -->
**定義の確認**。 $k=\mathbb R$、$X=\mathbb P^1_{\mathbb R}$ とします。$t^2+1=0$ は実数上既約なので剰余体 $\mathbb C$ を持つ閉点 $P$ です。

無限遠点 $Q$ の剰余体は $\mathbb R$ です。$\alpha=3[P]-[Q]$ の次数は $3\cdot2-1\cdot1=5$ です。代数閉体ではすべての閉点の剰余体次数が1になります。
<!-- definition-example-end -->

[固有pushforwardと有理同値](#thm-cyc3-push-rational)を構造射へ適用すると $\deg:CH_0(X)\to\mathbb Z$ が得られます。なぜなら $\operatorname{Spec}k$ は一次元整閉部分スキームを持たず、$CH_0(\operatorname{Spec}k)=\mathbb Z$ だからです。

$X,Y$ が固有で $f:X\to Y$ も固有なら、構造射の合成と[固有pushforwardの合成](#prop-cyc3-push-compose)により $\deg(f_*\alpha)=\deg(\alpha)$ です。

さらに有限局所自由な射では、引き戻してから押し出すと自由加群の階数が掛かります。有限局所自由とは基底をアフィン開で覆った各開上で、逆像がアフィンで、その座標環が基底の座標環上の有限階数の自由加群となることです。従って有限射なので固有、自由加群なので平坦で、非空ファイバーは零次元です。

<a id="prop-cyc3-degree-pull-push"></a>

<!-- formal-statement-start -->
> **命題（有限局所自由射の押し戻し）**
> $f:X\to Y$ を一定階数 $n$ の有限局所自由射とする。任意の $d$ 次元サイクル $\alpha$ について
$$
f_*f^*\alpha=n\alpha
$$
> がサイクル群で成り立ち、従ってChow群でも成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

整成分の生成点上の有限次元代数を局所因子に分け、各局所長に剰余体次数を掛けて全ベクトル空間次元を取り戻します。

<!-- proof-start -->
### 証明

$\alpha=[W]$ とします。有限局所自由性から $T=X\times_Y W$ は $W$ 上有限局所自由で階数 $n$ です。

$K=k(W)$ 上の生成点ファイバーの座標環 $A$ は $\dim_K A=n$ の有限次元可換代数です。有限次元代数 $A$ はイデアルの降鎖がベクトル空間の次元で停止するArtin環であり、極大イデアルごとの局所環 $A_i$ の有限直積です（極大イデアルの十分高い冪が互いに素となり、中国剰余定理を適用できます）。

各 $A_i$ の組成列の商は剰余体 $L_i$ なので
$$
\dim_K A_i=\ell_{A_i}(A_i)[L_i:K].
$$
平坦性により $T$ の各成分 $T_i$ は $W$ を支配します。$A_i$ はその生成点の局所環、$L_i=k(T_i)$ です。[平坦pullback](#def-cyc3-pull)と[固有pushforward](#def-cyc3-push)の定義を順に代入すると
$$
f_*f^*[W]=
\sum_i\ell_{A_i}(A_i)[L_i:K][W]
=\dim_K A[W]=n[W].
$$
任意のサイクルへ線形に延長し、[固有pushforwardと有理同値](#thm-cyc3-push-rational)および[平坦pullbackと有理同値](#thm-cyc3-pull-rational)により商でも等式が成立します。
<!-- proof-end -->

## 5. 因子版の射影公式

前講の[Cartier因子のサイクル](../CYC2/index.md#prop-cyc2-cartier-cycle)を使うと、線束の非零有理切断の局所係数から因子が作れます。ここでは交叉積全体を導入せず、サイクルと線束の組について必要な公式を証明します。

線束 $L$ と整閉部分スキーム $V$ に対し、$L|_V$ は制限した線束、$f^*L$ は射に沿って引き戻した線束です（サイクルの平坦pullbackとは別の演算で、局所基底の貼り合わせ係数を引き戻します）。$L|_V$ の生成点で非零な有理切断 $s$ を選びます。

局所基底 $e_i$ で $s=h_i e_i$ と書くと、重なりで $e_j=g_{ij}e_i$ と書けば $g_{ij}$ は正則単元で、$h_i e_i=h_j g_{ij}e_i$ より $h_i/h_j=g_{ij}$ です。従って[Cartier因子](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor)ができます。そのサイクルのChow類を $D_L([V])$ と書きます。

$s$ を別の非零切断に換えると比は $k(V)^\times$ の元なので、因子の差は主因子であり、Chow類は変わりません。これを整数線形に延長した $D_L:Z_d(X)\to CH_{d-1}(X)$ を使います。$d=0$ なら零です。この演算がさらに入力の有理同値を保つことの証明は、Cartier因子との一般交叉を扱うCYC5で行います。

例えば $\mathbb P^1$ の $L=\mathcal O(1)$ で切断 $T$ を取ると $t=T/S$ は有限チャートで原点に一次零点を持ち、無限遠チャートでは係数1です。従って $D_L([\mathbb P^1])=\overline{[0]}$ です。

<a id="thm-cyc3-projection"></a>

<!-- formal-statement-start -->
> **定理（線束による因子版射影公式）**
> $f:X\to Y$ を固有射、$L$ を $Y$ 上の線束、$\alpha\in Z_d(X)$ とする。上の有理切断の因子による演算について
$$
f_*D_{f^*L}(\alpha)=D_L(f_*\alpha)
\quad\text{in }CH_{d-1}(Y).
$$
<!-- formal-statement-end -->

### 証明の見取り図

像の線束の有理切断を選んでから引き戻します。同次元の場合はノルム、次元が落ちる場合は生成点で切断が基底になることを使います。

<!-- proof-start -->
### 証明

$d=0$ は両辺零です。$d\ge1$ とし、$\alpha=[V]$、$W=f(V)_{\rm red}$、$p:V\to W$ と置きます。$L|_W$ の非零有理切断 $s$ を選び、その引き戻し $p^*s$ を $f^*L|_V$ の切断として選びます。$p$ が支配的なので非零です。

$\dim W=d$ の場合、$n=[k(V):k(W)]$ とします。

$W$ の余次元1の生成点を含む開で $L$ の基底 $e$ を選び $s=h e$ と書くと、逆像上の局所係数は $p^*h$ です。[ノルムと主因子の公式](https://stacks.math.columbia.edu/tag/02RS)をこの開上の固有射（固有性の基底変換）に適用します。

$h\in k(W)$ なのでノルムは $h^n$ であり、[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity)から
$$
\operatorname{ord}(N(h))=\operatorname{ord}(h^n)=n\operatorname{ord}(h).
$$
従って各余次元1の係数が一致し
$$
p_*\operatorname{div}_{p^*L}(p^*s)
=n\operatorname{div}_{L|_W}(s).
$$
$Y$ 上のChow類を取れば右辺は $D_L(n[W])=D_L(f_*[V])$ です。

$\dim W<d$ の場合、右辺は零です。左辺では $s$ が生成点の近傍で正則な基底になるので、$p^*s$ の因子の成分は $W$ を支配しません。

従って各成分の像の次元は $\dim W-1$ 以下、従って $d-2$ 以下（$W$ が零次元なら因子は空）です。因子成分は次元 $d-1$ なので[固有pushforward](#def-cyc3-push)で全て零になります。以上の二場合と線形性から結論が従います。
<!-- proof-end -->

この証明では $V$ がある特定のCartier因子の台に含まれる場合も、像上の線束の別の有理切断を選ぶので意味を失いません。

例えば $t=u^2$ の射影直線と $L=\mathcal O(1)$ では $T$ の引き戻しの局所係数は $u^2$、因子は $2[0]$ です。

左辺は $2[0]$ の類、右辺も $D_L(2[\mathbb P^1])=2\overline{[0]}$ です。

## 6. 演習

例題の体は特記しない限り $k=\mathbb C$ とします。

### A1. 次元落ちと固有pushforward

射影 $\pi:\mathbb P^1\times\mathbb P^1\to\mathbb P^1$ を第一成分への射とする。$H=\mathbb P^1\times\{0\}$、$F=\{0\}\times\mathbb P^1$ のサイクル $3[H]-2[F]$ の固有pushforwardを求めよ。

- Level: A
- ID: CYC3-A1

<!-- solution-start -->
### 詳細解答

$\pi$ は射影射なので固有です。$H$ 上の制限は第一成分への同型で、像は一次元、関数体拡大次数は1です。$F$ の像は零次元です。[固有pushforward](#def-cyc3-push)により
$$
\pi_*(3[H]-2[F])=3[\mathbb P^1]-2\cdot0=3[\mathbb P^1].
$$
<!-- solution-end -->

### A2. 三重点の逆像

$t=u^3$ のアフィン直線間の射が相対次元0の平坦射であることを示し、$[0]$ と $[1]$ の引き戻しを求めよ。

- Level: A
- ID: CYC3-A2

<!-- solution-start -->
### 詳細解答

$k[u]$ は $k[t]$ 上 $1,u,u^2$ を基底とする自由加群です。各剰余体上で $u^3-a$ はモニックなのでファイバーは零次元です。従って[平坦pullback](#def-cyc3-pull)を使えます。

$a=0$ では商 $k[u]/(u^3)$ を $B$ と置きます。濾過 $0\subset(u^2)\subset(u)\subset B$ の三商は $u^2$、$u$、$1$ の剰余類でそれぞれ生成され、いずれも剰余体 $k$ と同型なので各長さ1です。従って $f^*[0]=3[0]$ です。

$a=1$ では $\zeta$ を1の原始三乗根とすると
$$
u^3-1=(u-1)(u-\zeta)(u-\zeta^2).
$$
互いに素な因子から三つの局所環は各 $k$、従って $f^*[1]=[1]+[\zeta]+[\zeta^2]$ です。
<!-- solution-end -->

### A3. ノルムの符号

$L=k(u)$、$K=k(t)$、$t=u^2$ とする。$u-1$ のノルムと、射影直線での因子の固有pushforwardを計算せよ。

- Level: A
- ID: CYC3-A3

<!-- solution-start -->
### 詳細解答

第3節のノルムの定義に従い、$K$ 基底 $(1,u)$ に関する乗法 $m_{u-1}$ の行列を作ります。$m_{u-1}(1)=-1+u$、$m_{u-1}(u)=u^2-u=t-u$ です。各係数を列に並べると
$$
[m_{u-1}]_{(1,u)}=\begin{pmatrix}-1&t\\1&-1\end{pmatrix},
\qquad N(u-1)=(-1)(-1)-t=1-t.
$$
$u-1$ の因子は $[1]-[\infty]$ で、各点の剰余体は $k$ です。[固有pushforward](#def-cyc3-push)で $[1]-[\infty]$ となります。$1-t$ の因子も同じで、ノルム公式と一致します。
<!-- solution-end -->

### A4. 実数上の次数

$\mathbb P^1_{\mathbb R}$ 上の閉点 $P=V(t^2+4)$ と実点 $Q=V(t-1)$ について $2[P]-3[Q]$ の次数を求めよ。

- Level: A
- ID: CYC3-A4

<!-- solution-start -->
### 詳細解答

$t^2+4$ は実数上既約で、剰余体は $\mathbb R[t]/(t^2+4)\simeq\mathbb C$、拡大次数2です。$Q$ の剰余体は $\mathbb R$ です。[零次元サイクルの次数](#def-cyc3-degree)に代入して $2\cdot2-3=1$ です。
<!-- solution-end -->

### B1. 平坦な族の節点

$X=\operatorname{Spec}k[t,x,y]/(xy-t)$ と基底 $\mathbb A^1_t$ への射 $p$ を考える。平坦性、相対次元、$p^*[0]$ と $p^*[1]$ を求めよ。

- Level: B
- ID: CYC3-B1

<!-- solution-start -->
### 詳細解答

座標環は $k[x,y]$ で $t$ は $xy$ に写ります。非零多項式 $g(t)$ は $g(xy)$ という非零元に写り、整域上の乗法は単射です。[PID上の平坦性判定](../../AG/AG3-12/index.md#thm-ag3-12-pid-flat)で平坦です。

各剰余体上で $xy-a=0$ のファイバーは $a\ne0$ なら $y=a/x$ により一次元整スキーム、$a=0$ なら二軸の和で各次元1です。従って相対次元1です。

$xy=0$ の $V(x)$ の生成点では $y$ は単元なので $x=0$ となり局所環は $k(y)$、長さ1です。

$V(y)$ では同様に $x$ が単元で局所環は $k(x)$ です。$xy=1$ は座標環 $k[x,x^{-1}]$ の整曲線で生成点の長さ1です。[平坦pullback](#def-cyc3-pull)から
$$
p^*[0]=[V(x)]+[V(y)],\qquad
p^*[1]=[V(xy-1)].
$$
これらは[平坦pullbackと有理同値](#thm-cyc3-pull-rational)によって有理同値です。
<!-- solution-end -->

### B2. 非固有射では何が壊れるか

$\mathbb A^1_k\to\operatorname{Spec}k$ に対し閉点をそのまま点へ送る線形写像が $CH_0$ に降りないことを示せ。

- Level: B
- ID: CYC3-B2

<!-- solution-start -->
### 詳細解答

$k[t]$ の $t=0$ の局所環で $t$ の位数は1、他の閉点では単元です。

[関数の因子](../CYC1/index.md#def-cyc1-cycle-divisor)から $\operatorname{div}_{\mathbb A^1}(t)=[0]$ なので $[0]$ は $CH_0(\mathbb A^1)$ で零です。仮の写像は $[0]$ を $[\operatorname{Spec}k]$ に送ります。

しかし後者のChow群は $\mathbb Z$ でその元は1です。従って関係部分群を保ちません。射影直線なら $t$ の因子に無限遠での極 $-[\infty]$ が加わり、両点の像が相殺します。固有性を失うと、証明の固有曲線での次数零が使えなくなります。
<!-- solution-end -->

### B3. 有限局所自由射と体次数

$t=u^2$ の射影直線間の射に対し、$\alpha=[0]+2[1]-[\infty]$ について $f^*\alpha$、$f_*f^*\alpha$ をサイクルとして求めよ。

- Level: B
- ID: CYC3-B3

<!-- solution-start -->
### 詳細解答

第1節のチャート計算でこの射は階数2の有限局所自由射でした。[平坦pullbackの定義と例](#def-cyc3-pull)から、有限点では $f^*[0]=2[0]$、$f^*[1]=[1]+[-1]$ です。無限遠では逆座標で同じ二乗写像なので $f^*[\infty]=2[\infty]$ です。従って
$$
f^*\alpha=2[0]+2[1]+2[-1]-2[\infty].
$$
点の固有pushforwardでは剰余体次数はいずれも1で、$1,-1$ はともに $1$ へ写るので
$$
f_*f^*\alpha=2[0]+4[1]-2[\infty]=2\alpha.
$$
[有限局所自由射の押し戻し](#prop-cyc3-degree-pull-push)の係数2が個々の点ではなく、逆像の長さを含めた全体に由来することが分かります。
<!-- solution-end -->

### C1. 射影公式と縮約成分を同時に検算する

$X=\mathbb P^1_u\times\mathbb P^1_v$、$Y=\mathbb P^1_t$ とし、$f(u,v)=u^2$ とする。$L=\mathcal O_Y(2)$、$H=\mathbb P^1_u\times\{1\}$、$F=\{0\}\times\mathbb P^1_v$、$\alpha=3[H]-[F]$ とする。$f_*D_{f^*L}(\alpha)$ と $D_L(f_*\alpha)$ を別々に計算せよ。

- Level: C
- ID: CYC3-C1

<!-- solution-start -->
### 詳細解答

$f$ は射影射と有限射の合成なので固有です。$H$ の像は $Y$ で関数体拡大次数2、$F$ の像は一点です。[固有pushforward](#def-cyc3-push)により
$$
f_*\alpha=6[Y].
$$
$L$ の有理切断として同次座標 $[S:T]$ の $T^2$ を選ぶと有限チャートの係数は $t^2$、無限遠では1なので因子は $2[0]$ です。従って右辺は
$$
D_L(f_*\alpha)=6\cdot2\overline{[0]}=12\overline{[0]}.
$$
左辺では $H$ 上の引き戻し切断の有限チャート係数は $(u^2)^2=u^4$、無限遠では1です。$D_{f^*L}([H])=4\overline{[(0,1)]}$ です。

一方 $F$ は一点 $0$ へ縮約されるので、$f^*L|_F$ は一次元 $k$ ベクトル空間 $L|_0$ を全体に張った自明線束です。非零ベクトルを一つ選ぶと全域で基底となり、因子は零です。

$T^2$ をそのまま $F$ に制限すると零切断になってしまうので使いません。
$$
D_{f^*L}(\alpha)=12\overline{[(0,1)]}.
$$
点 $(0,1)$ は $0$ に移り、剰余体次数1です。左辺も $12\overline{[0]}$ となり、[因子版射影公式](#thm-cyc3-projection)と一致します。
<!-- solution-end -->

## 7. 次講への接続

固有pushforwardは次元落ちを零にし、同次元では関数体次数を掛けます。平坦pullbackは逆像の局所長を保ち、相対次元だけ添字を動かします。両者が有理同値と両立することで、次講の閉部分と開補集合の局所化完全列を構成できます。

参考：William Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, §§1.4, 1.7, 2.3。一般の環論・固有曲線論の引用箇所は本文中に明示しました。
