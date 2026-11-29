# HTOP9 安定ホモトピー群・スペクトルの入口

球面の写像を一回懸垂すると、始域と終域の次元が同時に上がります。前講の[球面の懸垂安定範囲](../HTOP8/index.md#cor-htop8-sphere-stable-range)では、次元差を固定して十分高い次元まで進むと、群が同型でつながることを確認しました。しかし、低い次元の代表には懸垂で消えるものもあります。高い次元のどこを選んでも同じ情報を取り出せるように、各段の代表をまとめる仕組みを作ります。

## 1. 先の段で一致する代表をまとめる

整数群から整数の剰余群へ移る写像を考えます。整数 $1$ と $3$ は異なる元ですが、2を法として剰余を取れば一致します。さらにその後の写像がすべて恒等写像なら、二つの代表は永遠に区別できません。このような「いつか同じ像になる」という関係を使って群を構成します。

以下では加法で書く可換群の列を扱います。$N$ は非負整数、$G_n$ は $n\ge N$ の各段の群、$u_n:G_n\to G_{n+1}$ は準同型です。

$m>n$ のとき、段 $n$ から段 $m$ までの合成を

$$
u_{n,m}=u_{m-1}\circ\cdots\circ u_n
$$

と書きます。$u_{n,n}$ は恒等写像とします。例えば二段進む写像は $u_{n,n+2}=u_{n+1}\circ u_n$ です。途中の段 $l$ を経由しても同じ写像になるので、$n\le l\le t$ なら

$$
u_{l,t}\circ u_{n,l}=u_{n,t}
$$

です。段番号の違いを記録するため、元を $(n,a)$ と書きます。

二つの代表を比較するには、両方を同じ段まで送り、その段の群の元として等しいかを調べます。こうして一致する代表を一つの類にまとめ、その類を $[n,a]$ と書きます。$\varinjlim$ は、この列から作る直極限を表す記号です。

<a id="def-htop9-sequential-colimit"></a>

<!-- formal-statement-start -->
> **定義（可換群の列の直極限）**
> 非負整数 $N$ を固定し、可換群 $G_n$ と準同型 $u_n:G_n\to G_{n+1}$ が整数 $n\ge N$ に対して与えられているとする。$u_{n,l}$ は段 $n$ から段 $l$ までの合成（$l=n$ なら恒等写像）とする。$a\in G_n,b\in G_m$ について

$$
(n,a)\sim(m,b)
\quad\Longleftrightarrow\quad
\exists l\ge\max(n,m):\
u_{n,l}(a)=u_{m,l}(b)
$$

> と定める。この同値関係の類全体に、任意の $l\ge\max(n,m)$ を用いて

$$
[n,a]+[m,b]=[l,u_{n,l}(a)+u_{m,l}(b)]
$$

> と加法を定めた可換群を $\varinjlim_{n\ge N} G_n$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop9-sequential-colimit -->
**定義の確認**：$G_0=\mathbb Z$、$G_n=\mathbb Z/2\mathbb Z$（$n\ge1$）とし、$u_0$ を剰余写像、他を恒等写像とします。剰余写像は和を保つので、すべて可換群の準同型です。

$\overline a$ は整数 $a$ の2を法とする剰余類です。$u_{0,1}(3)=\overline1=u_{1,1}(\overline1)$ なので、$(0,3)$ と $(1,\overline1)$ は段1で一致し、同じ類を表します。和 $[0,3]+[1,\overline1]$ は段1で $\overline1+\overline1=\overline0$ となります。

$(0,2)$ も段1で零なので零類です。一方、$\overline1$ は段1以降で零にならず、零類とは異なります。任意の段0の整数は段1に送れ、段1以降は恒等写像なので、全代表は段1の $\overline0$ または $\overline1$ の類に一致します。直極限の元はこの二つの類だけです。
<!-- definition-example-end -->

この例では早い段の元が消える一方、後の段からは新たな消滅が起きません。一般の場合にも定義が矛盾せず、任意の段の元を一つの群に写せることを確かめます。さらに、各段から別の群へ互いに矛盾しない写像が与えられているとき、それらを直極限からの一つの写像にまとめられる性質を普遍性と呼びます。

<a id="thm-htop9-colimit-construction"></a>

<!-- formal-statement-start -->
> **定理（直極限の構成と普遍性）**
> 非負整数 $N$ と可換群の列 $(G_n,u_n)_{n\ge N}$ を与える。各 $u_n:G_n\to G_{n+1}$ は準同型とする。
> [可換群の列の直極限](#def-htop9-sequential-colimit) $L=\varinjlim G_n$ は、定義の関係と加法によって定まる可換群である。準同型

$$
i_n:G_n\to L,\qquad i_n(a)=[n,a]
$$

> は $i_{n+1}\circ u_n=i_n$ を満たす。
> 可換群 $H$ と準同型 $h_n:G_n\to H$ が $h_{n+1}\circ u_n=h_n$ を満たすなら、すべての $n$ で $h\circ i_n=h_n$ となる準同型 $h:L\to H$ がただ一つ存在する。
<!-- formal-statement-end -->

核心は、有限個の代表と比較に使った段番号を、その最大値の段へ移してから計算できることです。

<!-- proof-start -->
### 証明

反射性には $l=n$ を取り、対称性は等号の対称性から従います。推移性について、$(n,a)\sim(m,b)$ が段 $l$ で、$(m,b)\sim(p,c)$ が段 $s$ で確認できたとします。$t=\max(l,s)$ へ両方の等式を送ると

$$
u_{n,t}(a)=u_{m,t}(b)=u_{p,t}(c)
$$

となるので $(n,a)\sim(p,c)$ です。

和を計算する段を $l$ から $s$ に変えたとき、$t=\max(l,s)$ での二つの像はどちらも

$$
u_{n,t}(a)+u_{m,t}(b)
$$

となります。代表を $(n',a'),(m',b')$ に変える場合も、二つの代表の一致を確認できる段と和を計算した段の最大値 $t$ を取ります。この段で $u_{n,t}(a)=u_{n',t}(a')$ および $u_{m,t}(b)=u_{m',t}(b')$ なので、和は変わりません。

三つの類の和は三つの元を共通の段へ送った和です。その段の群で結合律と交換律が成立するので、類についても成立します。零元は $[N,0]$ です。$[n,0]=[N,0]$ は段 $n$ で確認でき、逆元は $[n,-a]$ です。

$i_n$ は同じ段での和を保ち、$[n+1,u_n(a)]=[n,a]$ です。普遍性については $h([n,a])=h_n(a)$ と置きます。仮定の合成を繰り返すと $h_l\circ u_{n,l}=h_n$ です。二つの代表が段 $l$ で一致するなら

$$
h_n(a)=h_l(u_{n,l}(a))
=h_l(u_{m,l}(b))=h_m(b)
$$

となり、代表の選択によらない写像です。和を共通段 $l\ge\max(n,m)$ で計算すると

$$
\begin{aligned}
h([n,a]+[m,b])
&=h_l(u_{n,l}(a)+u_{m,l}(b))\\
&=h_n(a)+h_m(b)\\
&=h([n,a])+h([m,b])
\end{aligned}
$$

となり、$h$ は準同型です。任意の類は $i_n(a)$ と書けるため、$h\circ i_n=h_n$ という条件で値は一意に決まります。
<!-- proof-end -->

## 2. 安定した段を取り出す

直極限を作るために、無限個の群を実際に計算する必要はありません。ある段以降の写像が同型であれば、その段から全ての情報が得られます。また、同型になる前の段を除いても、先へ送って比較する操作そのものは失われません。

<a id="thm-htop9-colimit-tail"></a>

<!-- formal-statement-start -->
> **定理（直極限の末尾と安定化）**
> 非負整数 $N$ と可換群の列 $(G_n,u_n)_{n\ge N}$ を与える。各 $u_n:G_n\to G_{n+1}$ は準同型とし、その直極限を $L$ とする。
> 整数 $d\ge N$ に対し、次の自然な準同型（代表をそのまま送る写像）は同型である。

$$
\varinjlim_{n\ge d}G_n\longrightarrow L
$$

> さらに、すべての $n\ge d$ で $u_n$ が同型なら、$i_d:G_d\to L$ も同型である。
<!-- formal-statement-end -->

どちらの主張も、比較できる段を十分先に取ることが鍵です。後半ではその比較を段 $d$ に引き戻せることが単射性を保証します。

<!-- proof-start -->
### 証明

末尾の類を元の列の類へ送る写像は、末尾での一致が元の列でも一致なので代表によらず定まり、共通段で和を保ちます。元の列の任意の類 $[n,a]$ は $l=\max(n,d)$ を使って $[l,u_{n,l}(a)]$ と表せるので全射です。末尾の二つの代表が元の列で一致する段は、両方の段以上なので $d$ 以上です。従って末尾でも一致し、単射です。

後半では任意の $[n,a]$ を同じく段 $l=\max(n,d)$ へ移し、$u_{d,l}$ が同型なので

$$
b=u_{d,l}^{-1}(u_{n,l}(a))\in G_d
$$

と置きます。段 $l$ で両者は一致し $i_d(b)=[n,a]$ です。これが全射性です。$i_d(b)=i_d(c)$ ならある $l\ge d$ で $u_{d,l}(b)=u_{d,l}(c)$ となります。$u_{d,l}$ は単射なので $b=c$ です。
<!-- proof-end -->

例えば段0が整数、段1以降が2を法とする剰余群の例では、[直極限の末尾と安定化](#thm-htop9-colimit-tail) で $d=1$ を選べば直極限は $\mathbb Z/2\mathbb Z$ と求まります。$i_0$ は全射ですが、$2$ が零へ写るので単射ではありません。

## 3. 球面の次数差を固定する

[高次ホモトピー群](../HTOP1/index.md#def-htop1-absolute) の元を球面写像の基点固定ホモトピー類 $[f]$ で表し、基点は省略して $\pi_q(X)$ と書きます。群の積は本講では加法で書き、定値写像の類を $0$ とします。直極限での類 $[n,[f]]$ は、内側がホモトピー類、外側が段番号付きの代表の類です。

整数 $k$ を固定します。$k$ は始域と終域の球面次元の差、$n$ は列の段番号です。開始段を

$$
N(k)=\max(2,2-k)
$$

と置き、$n\ge N(k)$ の段を扱います。すると $n\ge2$、$n+k\ge2$ なので、[ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group) により $\pi_{n+k}(S^n)$ は可換群です。

[懸垂準同型](../HTOP8/index.md#def-htop8-suspension-map) によってこの群を次の段に送れます。$E_q$ は次数 $q$ の懸垂準同型で、終域の空間も一緒に懸垂されます。[被約懸垂](../HTOP7/index.md#def-htop7-suspension) による標準の同一視 $\Sigma S^n\cong S^{n+1}$ を使い、立方体表示で追加する懸垂座標は前講と同じく最後の座標とします。

<a id="def-htop9-stable-sphere-group"></a>

<!-- formal-statement-start -->
> **定義（球面の安定ホモトピー群）**
> 整数 $k$ に対し $N(k)=\max(2,2-k)$ とする。懸垂準同型を構造とする可換群の列

$$
\pi_{n+k}(S^n)
\xrightarrow{E_{n+k}}
\pi_{n+k+1}(S^{n+1}),\qquad n\ge N(k)
$$

> の直極限を $\pi_k^S$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop9-stable-sphere-group -->
**定義の確認**：$k=0$ では $N(0)=2$ です。各段は $\pi_n(S^n)$ であり、懸垂すると $\pi_{n+1}(S^{n+1})$ に入るので次数差は保たれます。群は全て可換で、懸垂は準同型です。

$\mathrm{id}_{S^n}$ は $S^n$ の恒等写像です。被約懸垂の商の点 $[z,t]$（$z\in S^n,t\in[0,1]$）は $[z,t]\mapsto[z,t]$ と移るので、懸垂した恒等写像も標準の同一視の下で恒等写像です。

$$
E_n([\mathrm{id}_{S^n}])=[\mathrm{id}_{S^{n+1}}].
$$

したがって直極限の一致条件により $[n,[\mathrm{id}_{S^n}]]=[n+1,[\mathrm{id}_{S^{n+1}}]]$ です。$N(k)$ をさらに大きく選んでも、[直極限の末尾と安定化](#thm-htop9-colimit-tail) により自然に同型な群を得ます。
<!-- definition-example-end -->

<a id="thm-htop9-stable-sphere-range"></a>

<!-- formal-statement-start -->
> **定理（安定球面群の計算範囲）**
> 整数 $k\ge0$ と $n\ge k+2$ に対し、自然な写像

$$
i_n:\pi_{n+k}(S^n)\longrightarrow\pi_k^S
$$

> （段 $n$ の元をその直極限の類に送る写像）は同型である。$k\ge1$ なら $i_{k+1}$ は全射である。整数 $k<0$ に対して $\pi_k^S=0$ である。
<!-- formal-statement-end -->

前講の不等式が保証するのは各矢印の性質です。それを直極限への写像の性質に変換します。

<!-- proof-start -->
### 証明

$k\ge0$ なら $N(k)=2$ です。[球面の懸垂安定範囲](../HTOP8/index.md#cor-htop8-sphere-stable-range) に $d=n$ を代入します。同型条件は

$$
n+k\le2n-2
\quad\Longleftrightarrow\quad
n\ge k+2.
$$

$n+s\ge k+2$ は全ての非負整数 $s$ で成立するので、段 $n$ 以降の全準同型が同型です。[直極限の末尾と安定化](#thm-htop9-colimit-tail) を $d=n$ に適用して結論を得ます。

$k\ge1$ なら境界の段 $k+1\ge2$ では $q=(k+1)+k=2k+1=2(k+1)-1$ なので、[球面の懸垂安定範囲](../HTOP8/index.md#cor-htop8-sphere-stable-range) により $E_{2k+1}$ は全射です。次の段 $k+2$ から $\pi_k^S$ への写像は上で示した同型です。

[直極限の構成と普遍性](#thm-htop9-colimit-construction) の段間の両立条件から

$$
i_{k+1}=i_{k+2}\circ E_{2k+1}
$$

となり、全射の合成なので全射です。

$k<0$ の場合は $n\ge N(k)$ において

$$
2\le n+k<n
$$

です。$S^n$ の標準の [CW複体](../HTOP4/index.md#def-htop4-cw) の構造では、基点の0胞体と $n$ 胞体だけがあり、$n$ 次未満の骨格は一点です。

始域 $S^{n+k}$ も基点を0胞体とするCW複体で、基点上の写像は胞体写像です。[胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) により基点付き写像は基点固定で胞体写像へ変形できます。始域の次元は終域の球面次元未満なので、その像は一点の骨格に入ります。よって各段の群は零です。零群の列の直極限は零類だけです。
<!-- proof-end -->

<a id="ref-htop9-low-stems"></a>

### 最初の二つの計算

$k=0$ では $n=2$ が同型範囲に入ります。[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) を2次球面に適用すると、単連結であり $H_2(S^2)\cong\mathbb Z$ なので $\pi_2(S^2)\cong\mathbb Z$ です。

同定には [Hurewicz準同型](../HTOP6/index.md#def-htop6-hurewicz-map) を使います。$H_2(S^2)$ の生成元 $z$ を向きに合わせて選ぶと、恒等写像によるホモロジー上の写像は恒等写像なので

$$
h_2([\mathrm{id}_{S^2}])=H_2(\mathrm{id}_{S^2})(z)=z
$$

となります。よって $[\mathrm{id}_{S^2}]$ は整数群の生成元です。

[安定球面群の計算範囲](#thm-htop9-stable-sphere-range) によって

$$
\pi_0^S\cong\pi_2(S^2)\cong\mathbb Z.
$$

生成元は恒等写像の安定な類です。懸垂された恒等写像も恒等写像なので、各段でこの生成元を選べます。

$k=1$ では $n=3$ から同型です。前講の[球面の懸垂安定範囲と境界の計算](../HTOP8/index.md#cor-htop8-sphere-stable-range) では $\pi_3(S^2)\cong\mathbb Z$、$\pi_4(S^3)\cong\mathbb Z/2\mathbb Z$ とその間の懸垂が剰余写像となることを確認しました。後者の群の計算は前講と同じ外部入力です。本講で新たに証明したのは、段3以降をまとめてもその群が変化しないことです。

$$
\pi_1^S\cong\pi_4(S^3)\cong\mathbb Z/2\mathbb Z.
$$

低い段の整数群を安定な群と同一視すると誤ります。Hopf写像の類の2倍は段2で非零ですが、段3へ送ると零なので安定な類は零です。失敗したのは同型条件 $2\ge1+2$ であり、全射条件だけでは核の消滅は保証されません。

## 4. 空間を列として扱う

今までは $S^n$ という特定の空間の列を用いました。一般に、空間 $X_n$ を一つ懸垂して次の空間 $X_{n+1}$ へ送る写像があれば、同じ考えでホモトピー類を次の段に移せます。各空間だけでなく、この送り方もデータに含める必要があります。[CW複体](../HTOP4/index.md#def-htop4-cw) の基点を0胞体に取るモデルを用い、基点付き写像とは基点を基点へ送る写像とします。$\Sigma X_n$ は [被約懸垂](../HTOP7/index.md#def-htop7-suspension) です。懸垂した空間から次の空間への基点付き連続写像を構造写像と呼び、これを各段に指定します。

<a id="def-htop9-sequential-spectrum"></a>

<!-- formal-statement-start -->
> **定義（逐次スペクトル）**
> 各整数 $n\ge0$ に基点を0胞体に取ったCW複体 $X_n$ を与え、基点付き連続写像

$$
\sigma_n:\Sigma X_n\longrightarrow X_{n+1}
$$

> を指定した列 $X=(X_n,\sigma_n)_{n\ge0}$ を逐次スペクトルとする。$\sigma_n$ を構造写像とする。
<!-- formal-statement-end -->

ここではCW複体を用いた逐次スペクトル（前スペクトルともいう）というモデルに限定します。構造写像に同型やホモトピー同値であることは要求しません。

<!-- definition-example-start: def-htop9-sequential-spectrum -->
**定義の確認**：$X_n=S^n$ とし、$\sigma_n$ を標準の同一視 $\Sigma S^n\cong S^{n+1}$ とします。

$S^0$ は基点を選んだ二点空間であり、その[被約懸垂](../HTOP7/index.md#def-htop7-suspension) は円周です。正の次元では一点に $n$ 次円板の境界を貼り、零次元では二つの0胞体を取ります。これらの有限CW構造で基点は0胞体です。

$n\ge1$ では $S^n=I^n/\partial I^n$（$I=[0,1]$）と表示し、懸垂で潰す部分は新しい立方体の

$$
(\partial I^n\times I)\cup(I^n\times\{0,1\})
=\partial I^{n+1}
$$

に対応します。従って懸垂の商は $S^{n+1}$ と同一視できます。この同一視は同相であり、構造写像は連続で基点を保ち、各段に必要なデータが揃います。この列を球面スペクトルといいます。
<!-- definition-example-end -->

例えば基点付きCW複体 $Y$ から $X_n=\Sigma^n Y$ とします。反復懸垂の記号は

$$
\Sigma^0Y=Y,\qquad \Sigma^{n+1}Y=\Sigma(\Sigma^nY)
$$

を意味します。[被約懸垂](../HTOP7/index.md#def-htop7-suspension) のCW構造では、基点以外の胞体が区間の内部との積で次の次元の胞体になり、基点は0胞体です。したがって各段は基点付きCW複体で、構造写像を反復懸垂の同一視にすれば逐次スペクトルができます。これが $Y$ の懸垂スペクトルです。球面スペクトルは $Y=S^0$ の場合です。

整数 $k$ を固定し、$n\ge N(k)=\max(2,2-k)$ の各段でホモトピー類の代表 $f:S^{n+k}\to X_n$ を取り、懸垂した後に構造写像を合成すれば次の段の代表

$$
S^{n+k+1}\xrightarrow{\Sigma f}
\Sigma X_n\xrightarrow{\sigma_n} X_{n+1}
$$

を作れます。$n\ge N(k)$ では $n+k\ge2$ なので [ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group) により各段は可換群です。[懸垂準同型](../HTOP8/index.md#def-htop8-suspension-map) と、構造写像との合成が誘導する準同型をつなぎます。後者が代表に依存せず加法を保つ理由は [ホモトピー長完全列の自然性](../HTOP1/index.md#thm-htop1-naturality) の代表との合成の議論です。これを直極限に入力します。

<a id="def-htop9-spectrum-homotopy"></a>

<!-- formal-statement-start -->
> **定義（逐次スペクトルのホモトピー群）**
> 逐次スペクトル $X=(X_n,\sigma_n)$ と整数 $k$ に対し、$N=\max(2,2-k)$ とする。$n\ge N$ の群 $G_n=\pi_{n+k}(X_n)$ を準同型 $u_n:G_n\to G_{n+1}$

$$
u_n([f])=[\sigma_n\circ\Sigma f]
$$

> でつないだ直極限を $\pi_k(X)=\varinjlim_{n\ge N}G_n$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop9-spectrum-homotopy -->
**定義の確認**：球面スペクトルを用いると各段は $\pi_{n+k}(S^n)$ です。$n+k\ge2$ だから可換群です。構造写像は標準の同一視なので $u_n$ は[懸垂準同型](../HTOP8/index.md#def-htop8-suspension-map) そのものです。従って直極限の代表・一致条件・加法が[球面の安定ホモトピー群](#def-htop9-stable-sphere-group) と一致し、[最初の二つの計算](#ref-htop9-low-stems) により球面スペクトルの次数0の群は $\mathbb Z$ になります。
<!-- definition-example-end -->

一般の構造写像でも、$u_n$ はホモトピー類の代表に依存しません。[懸垂準同型](../HTOP8/index.md#def-htop8-suspension-map) は基点付きホモトピーを懸垂したホモトピーへ送り、その後に $\sigma_n$ を合成しても基点付きホモトピーです。さらに [ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group) の第1座標での連結を使います。懸垂後の二つの代表を $F,G:I^{n+k+1}\to\Sigma X_n$ とし、$x$ を第1座標、$w$ を残りの座標とすると、連結を $\sigma_n$ と合成した代表は

$$
\begin{cases}
\sigma_n(F(2x,w)),&0\le x\le1/2,\\
\sigma_n(G(2x-1,w)),&1/2\le x\le1
\end{cases}
$$

です。継ぎ目では両方が基点に移り、これは合成後の代表の連結そのものです。よって $\sigma_n$ が誘導する写像も加法を保ち、両者の合成 $u_n$ は準同型です。

空間の列が同じでも構造写像を変えると群は変わります。例えば $X_n=S^n$ のまま $\sigma_n$ を全て基点への定値写像にすると、各 $u_n$ は零写像です。

任意の $a\in G_n$ について $(n,a)$ と $(n+1,0)$ は段 $n+1$ で一致します。従って全ての次数で直極限は零です。

段ごとには同じ球面のホモトピー群を持つのに、次数0で $\mathbb Z$ を得た球面スペクトルとは異なります。[Freudenthal懸垂定理](../HTOP8/index.md#thm-htop8-freudenthal) の同型範囲は懸垂準同型そのものに対するもので、任意の構造写像との合成には及びません。

## 5. 演習

### 演習 HTOP9-A1：異なる段の代表

- Level: A

全段を整数群、全ての写像を2倍写像とする。$(0,3)$ と $(2,12)$ は直極限で一致するか。$[0,3]+[1,1]$ を段2で表示せよ。

<!-- solution-start -->
**詳細解答**

[可換群の列の直極限](#def-htop9-sequential-colimit) の一致条件に従います。段0から段2への写像は $a\mapsto4a$ なので $3$ は $12$ に移り、二つの代表は段2で一致します。段1から段2は2倍なので $1$ は $2$ に移ります。和は同じ段で $12+2=14$、従って $[2,14]$ です。
<!-- solution-end -->

### 演習 HTOP9-A2：安定範囲の判定

- Level: A

$k=3$ の球面群を考える。段 $n=4,5,6$ から安定な群への自然な写像について、保証される性質を答えよ。

<!-- solution-start -->
**詳細解答**

[安定球面群の計算範囲](#thm-htop9-stable-sphere-range) に $k=3$ を代入すると、境界は $k+1=4$、同型範囲は $n\ge k+2=5$ です。段4の $\pi_7(S^4)$ からの写像は全射、段5の $\pi_8(S^5)$ と段6の $\pi_9(S^6)$ からの写像は同型です。段4については単射かどうかをこの定理だけでは判定できません。
<!-- solution-end -->

### 演習 HTOP9-A3：負の次数

- Level: A

$k=-3$ のとき本講の直極限の最初の段を求め、その後の群が全て零であることを示せ。

<!-- solution-start -->
**詳細解答**

$N(k)=\max(2,2-(-3))=5$ なので最初の群は $\pi_2(S^5)$ です。一般の $n\ge5$ で $2\le n-3<n$ です。球面の標準CW構造では $n$ 次未満の骨格が一点なので、[胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) により $\pi_{n-3}(S^n)=0$ です。零群だけの列を[可換群の列の直極限](#def-htop9-sequential-colimit) に入れると零類しかないので $\pi_{-3}^S=0$ です。
<!-- solution-end -->

### 演習 HTOP9-A4：構造写像を変える

- Level: A

$X_n=S^n$ とし、構造写像 $\sigma_n$ を全て基点への定値写像とする。次数0の代表 $[f]$ が段 $n$ にあるとき、その直極限での類を求めよ。

<!-- solution-start -->
**詳細解答**

[逐次スペクトルのホモトピー群](#def-htop9-spectrum-homotopy) での次段の代表は $\sigma_n\circ\Sigma f$ です。$\sigma_n$ が定値なので合成も定値、従って $u_n([f])=0$ です。段 $n+1$ で零代表と一致するため直極限の類も零です。任意の代表に成立するので $\pi_0(X)=0$ です。
<!-- solution-end -->

### 演習 HTOP9-B1：同型にならない列の直極限

- Level: B

$G_n=\mathbb Z$（$n\ge0$）、$u_n(a)=2a$ とする。分母が2の非負整数乗である有理数の加法群 $D=\{a/2^n:a\in\mathbb Z,n\ge0\}$ と直極限が同型になることを証明せよ。

<!-- solution-start -->
**詳細解答**

$D$ は共通分母 $2^{\max(n,m)}$ を取って加法・逆元を計算できるので可換群です。$h_n(a)=a/2^n$ と置くと

$$
h_{n+1}(u_n(a))=\frac{2a}{2^{n+1}}=\frac a{2^n}=h_n(a).
$$

[直極限の構成と普遍性](#thm-htop9-colimit-construction) より $h([n,a])=a/2^n$ となる準同型が存在します。任意の $D$ の元はこの形なので全射です。$a/2^n=b/2^m$ なら $l=\max(n,m)$ として両辺に $2^l$ を掛け、

$$
2^{l-n}a=2^{l-m}b
$$

を得ます。両辺は段 $l$ での像なので、代表は同じ類です。従って単射でもあります。さらに、どの段 $n$ からの自然な写像も全射ではありません。$1/2^{n+1}\in D$ が $h(i_n(a))=a/2^n$ と等しいと仮定すると $2a=1$ となり、整数 $a$ は存在しません。従って直極限が必ずどこか一段の群と自然に同型になるわけではありません。
<!-- solution-end -->

### 演習 HTOP9-B2：安定化で失われる整数

- Level: B

前講で得た懸垂 $\pi_3(S^2)\cong\mathbb Z\to\pi_4(S^3)\cong\mathbb Z/2\mathbb Z$ を用いる。整数 $-3,4,5$ の安定な類を求め、段2からの自然な写像の核を示せ。

<!-- solution-start -->
**詳細解答**

[球面の懸垂安定範囲と境界の計算](../HTOP8/index.md#cor-htop8-sphere-stable-range) でこの写像は2を法とする剰余写像でした。$-3=2(-2)+1$、$4=2\cdot2$、$5=2\cdot2+1$ なので段3で順に $\overline1,\overline0,\overline1$ です。

$k=1,n=3$ は $n\ge k+2$ を満たし、[安定球面群の計算範囲](#thm-htop9-stable-sphere-range) により段3から安定な群への写像は同型です。従って同じ三つの値が安定な類を表します。核は段3で零となる整数、すなわち $2\mathbb Z$ です。その先の懸垂でさらに元が消えることはありません。
<!-- solution-end -->

### 演習 HTOP9-B3：球面を二次元ずらしたスペクトル

- Level: B

$X_n=S^{n+2}$、構造写像は標準の同一視 $\Sigma S^{n+2}\cong S^{n+3}$ とする。$\pi_0(X),\pi_2(X),\pi_3(X)$ を求めよ。

<!-- solution-start -->
**詳細解答**

各空間は基点付きCW複体で、構造写像は連続な基点付き写像です。[逐次スペクトルのホモトピー群](#def-htop9-spectrum-homotopy) の段 $n$ の群は $\pi_{n+k}(S^{n+2})$ です。$m=n+2$ と置けば

$$
\pi_{n+k}(S^{n+2})=\pi_{m+(k-2)}(S^m).
$$

構造写像は懸垂の同一視なので両列の矢印も一致します。開始段は $n\ge N(k)$ から $m\ge N(k)+2$ になります。一方、球面の安定ホモトピー群の定義での開始段は $N(k-2)=\max(2,4-k)$ です。

$$
N(k)+2=\max(4,4-k)\ge N(k-2).
$$

従って移した列は球面の列の末尾であり、[直極限の末尾と安定化](#thm-htop9-colimit-tail) によって両者の直極限は同型です。従って $\pi_k(X)\cong\pi_{k-2}^S$ です。$k=0,2,3$ を入れると、[安定球面群の計算範囲](#thm-htop9-stable-sphere-range) および[最初の二つの計算](#ref-htop9-low-stems)から

$$
\pi_0(X)=0,\qquad
\pi_2(X)\cong\mathbb Z,\qquad
\pi_3(X)\cong\mathbb Z/2\mathbb Z.
$$

空間の次元を2上げたため、もとの次数0の非零群は次数2へ移ります。
<!-- solution-end -->

### 演習 HTOP9-C1：初期段の違いと安定な群を区別する

- Level: C

二つの逐次スペクトル $X,Y$ を各段 $X_n=Y_n=S^n$ で定める。$X$ の構造写像は標準の同一視、$Y$ の構造写像は段 $n=2$ だけ定値写像で、それ以外は標準の同一視とする。$\pi_k(X)$ と $\pi_k(Y)$ が全整数 $k$ で同型であることを示せ。また、次数0で段2の恒等写像の類がそれぞれどこへ移るかを求めよ。

<!-- solution-start -->
**詳細解答**

各段の空間がCW複体で、いずれの構造写像も連続で基点を保つため両方とも[逐次スペクトル](#def-htop9-sequential-spectrum) です。任意の整数 $k$ で $d=\max(3,N(k))$ を取ります。段 $n\ge d$ では空間も構造写像も一致し、[逐次スペクトルのホモトピー群](#def-htop9-spectrum-homotopy) を定義する可換群の列も同一です。[直極限の末尾と安定化](#thm-htop9-colimit-tail) によってそれぞれの直極限はその末尾の直極限と同型なので、$\pi_k(X)\cong\pi_k(Y)$ です。

$k=0$ で段2の元を $a=[\mathrm{id}_{S^2}]$ とします。球面スペクトル $X$ では

$$
u_2(a)=[\mathrm{id}_{S^3}]
$$

です。これは [絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) の球面の例で得た $\pi_3(S^3)$ の生成元です。実際、3次球面は2連結であり、向きに合わせた $H_3(S^3)$ の生成元を $z$ とすれば [Hurewicz準同型](../HTOP6/index.md#def-htop6-hurewicz-map) は

$$
h_3([\mathrm{id}_{S^3}])=H_3(\mathrm{id}_{S^3})(z)=z
$$

を満たします。さらに [安定球面群の計算範囲](#thm-htop9-stable-sphere-range) の同型により安定な群 $\mathbb Z$ の生成元です。

$Y$ では $u_2(a)=0$ なので $[2,a]=[3,0]$ は零です。

一方 $Y$ の段3の恒等写像は、そこからの全矢印が同型なので安定な群の生成元です。従って両スペクトルの群は同型でも、段2からの自然な写像は一方が同型、もう一方が零写像です。直極限の群だけから初期段の送り方を復元することはできません。
<!-- solution-end -->

## 6. 次講への接続

本講では次元を上げる操作を列としてまとめ、安定な情報を一つの群に取り出しました。次講で扱うスペクトル系列は、名前は似ていますが別の道具です。段ごとに空間を並べるのではなく、フィルトレーションを持つ鎖複体から群と微分の表を作り、段階的にホモロジーを計算します。安定な群の高度な計算にもその方法が現れます。

## 参考文献

- A. Hatcher, *Algebraic Topology*, Cambridge University Press, 2002, §4.2, §4.3（懸垂と球面のホモトピー群）。[公開版](https://pi.math.cornell.edu/~hatcher/AT/ATchapters.html)
- J. P. May, *A Concise Course in Algebraic Topology*, University of Chicago Press, 1999（安定化と一般化ホモロジー理論の背景）。
