# SURG11 構造集合・normal invariant・手術完全列

## 1. ホモトピー同値を分類する

前講の [単連結手術障害定理](../SURG10/index.md#thm-surg10-wall) では、法写像を法コボルディズムで変更してホモトピー同値にできる条件を求めました。今度は得られた同値を分類します。固定した標的に対し、元の多様体だけでなく、どの写像によって標的と同値になるかも記録します。この記録を標識と考えます。

以下 $X$ は閉連結向き付き単連結滑らかな $n$ 次元多様体、$n\ge6$ とします。向きを保つホモトピー同値とは、最上次整数ホモロジー上で基本類を基本類に送る同値です。写像間の $\simeq$ はホモトピーを表します。

<a id="def-surg11-structure"></a>

<!-- formal-statement-start -->
> **定義（構造集合）**
> $X$ を閉連結向き付き単連結滑らかな $n$ 次元多様体、$n\ge6$ とする。
> 対 $(M,f)$ は閉連結向き付き滑らかな $n$ 次元多様体 $M$ と向きを保つホモトピー同値 $f:M\to X$ からなる。
> 二つの対 $(M,f),(N,g)$ が同値とは、向きを保つ微分同相 $d:M\to N$ が存在し、次の条件を満たすことをいう。

$$
g\circ d\simeq f.
$$

> この同値類の集合を $\mathcal S(X)$ とし、基点を $s_0=[X,\operatorname{id}_X]$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg11-structure -->
**定義の確認**：$X=S^6\subset\mathbb R^7$ として、$R(x_1,\ldots,x_7)=(-x_1,-x_2,x_3,\ldots,x_7)$ を取ります。

長さが保存されるので球面に制限でき、$R^2=\operatorname{id}$ なので滑らかな逆写像を持ちます。

球面の向きは、外向き単位法線 $x$ を先頭に置いた組 $(x,v_1,\ldots,v_6)$ が $\mathbb R^7$ の正の基底となるとき、接基底 $(v_1,\ldots,v_6)$ を正とする境界向きです。

$R$ の周囲の標準基底での行列は $\operatorname{diag}(-1,-1,1,1,1,1,1)$ です。球面上の微分はこの線形写像の接空間への制限で、$x$ を $Rx$ に、$v_i$ を $Rv_i$ に移します。

$$
\det(Rx,Rv_1,\ldots,Rv_6)
=\det(R)\det(x,v_1,\ldots,v_6)
=\det(x,v_1,\ldots,v_6).
$$

ここで $\det(R)=(-1)^2=1$ です。従って正の接基底を正の接基底へ送り、境界向きを保ちます。

従って向きを保つホモトピー同値です。

$(S^6,R)$ と $(S^6,\operatorname{id})$ の間では $d=R$ とすると $\operatorname{id}\circ d=R$ です。

従って両者は同じ基点を表します。
<!-- definition-example-end -->


同値関係を確認します。反射性は $d=\operatorname{id}$、対称性は $g\circ d\simeq f$ の右から $d^{-1}$ を合成することで $g\simeq f\circ d^{-1}$ を得ます。さらに $h\circ e\simeq g$ なら $h\circ e\circ d\simeq g\circ d\simeq f$ です。微分同相の合成 $e\circ d$ も向きを保つので推移性が成立します。

標識を忘れて微分同相型だけを数える問題とは区別します。例えば自己ホモトピー同値 $f:X\to X$ に対し $[X,f]=s_0$ となるのは、$f$ が向きを保つ微分同相とホモトピックな場合に限ります。

## 2. 構造から法データを取り出す

[SURG6 の法不変量](../SURG6/index.md#def-surg6-invariant) の集合を $\mathcal N(X)$ と書きます。基点 $0_{\mathcal N}$ は標準法データを付けた恒等写像です。法コボルディズムでは標的を $X\times I$ とし、両端の法データを同時に延長します。

構造の標識 $f$ は連続写像でもよいので、まず滑らかな代表を作ります。一般に閉滑らかな多様体 $P,Q$ と連続写像 $h:P\to Q$ を取ります。

[コンパクト滑らかな多様体の Euclid 埋め込み](../../GEO/GEO4/index.md#thm-geo4-compact-euclidean-embedding) により $Q\subset\mathbb R^N$ とみなします。

[管状近傍から部分多様体への収縮](../../MORS/MORS4/index.md#prop-mors4-tube-retraction) から開近傍 $U$ と滑らかな射影 $r:U\to Q$（$r|_Q=\operatorname{id}_Q$）を取ります。

$Q$ のコンパクト性から、$Q$ の各点を中心とする半径 $\varepsilon>0$ の球が $U$ に含まれるようにできます。

連続性から、各開集合 $U_j$ で代表点 $x_j\in U_j$ との差 $\|h(x)-h(x_j)\|<\varepsilon$ が成立する有限開被覆を取ります。

[開被覆に従属する滑らかな 1 の分割の存在](../../GEO/GEO4/index.md#thm-geo4-partition-of-unity) を使い、非負の滑らかな関数 $\rho_j$ で $\operatorname{supp}\rho_j\subset U_j$、$\sum_j\rho_j=1$ を満たすものを取ります。

細分して得た関数は対応する $U_j$ ごとに足し合わせます。滑らかな写像 $g:P\to\mathbb R^N$ を

$$
g(x)=\sum_j\rho_j(x)h(x_j)
$$

と置くと、各 $x$ について

$$
\|g(x)-h(x)\|
\le\sum_j\rho_j(x)\|h(x_j)-h(x)\|<\varepsilon.
$$

従って $0\le t\le1$ で線分 $(1-t)h(x)+tg(x)$ は $U$ 内にあります。

$r((1-t)h(x)+tg(x))$ は $h$ から滑らかな写像 $r\circ g$ へのホモトピーです。

これを $P=M,Q=X$ として適用すると、比較写像を恒等写像に取れるので構造を変えずに標識を滑らかにできます。以下ではその代表を $f$ と書きます。

[ホモトピー同値](../../ATOP/ATOP2/index.md#def-atop2-homotopy-equivalence) $f:M\to X$ はホモトピー逆写像 $u:X\to M$ を持ちます。

$u$ も滑らかな代表に取り替えます。

[安定法束](../SURG6/index.md#def-surg6-stable-normal) $\nu_M$ の代表を引き戻して標的束 $\xi=u^*\nu_M$ を取ります。

ここで $f^*$ と $u^*$ はそれぞれの写像による束の引き戻し、$\cong$ は束同型を表します。すると、

$$
f^*\xi=f^*(u^*\nu_M)\cong(u\circ f)^*\nu_M\cong\nu_M.
$$

最初の同型は引き戻しの合成則、最後は $u\circ f\simeq\operatorname{id}_M$ とホモトピックな写像による引き戻し束の同型性から得ます。従って [次数1法写像](../SURG6/index.md#def-surg6-normal-map) に必要な束同型を作れます。ただし任意の束同型を独立に選んで法不変量が決まると主張しているわけではありません。

標準的な滑らかな手術理論では、ホモトピー同値による安定球面ファイブレーション（安定法束の各ファイバーの球面からなる、ファイバーごとのホモトピー型のデータ）の同一視を含めて、標識から法不変量を定めます。

この標準構成と選択によらないことを Wall の分類定理の入力とします。

滑らかな場合の分類空間 $G/O$ は、この安定球面ファイブレーションと安定ベクトル束の比較を記録する空間です。

$G$ は安定球面の自己ホモトピー同値を表す空間であって基本群ではなく、$O$ は安定直交群です。

$BO$ と $BG$ はそれぞれ安定ベクトル束と安定球面ファイブレーションの分類空間であり、$J:BO\to BG$ は前者から後者を取る写像です。

$BG$ の基点 $b_G$ 上の [ホモトピーファイバー](../../HTOP/HTOP12/index.md#def-htop12-hofiber) として $G/O$ を記述できます。

具体的には $b\in BO$ と、$\gamma(0)=b_G,\ \gamma(1)=J(b)$ を満たす道 $\gamma:[0,1]\to BG$ の組 $(b,\gamma)$ を記録します。

分類定理により $\mathcal N(X)\cong[X,G/O]$ となります。

右辺は写像のホモトピー類の集合です。

分類空間の構成・分類定理の証明はここでは引用し、単なるベクトル束の等式とは区別します。

構造から法不変量への写像を $\eta:\mathcal S(X)\to\mathcal N(X)$ と書きます。標準構造では $\eta(s_0)=0_{\mathcal N}$ です。[手術障害](../SURG10/index.md#def-surg10-obstruction) の不変性により、代表を取り替えても障害は変わりません。そこで $\sigma:\mathcal N(X)\to L_n(\mathbb Z)$ を法不変量の手術障害とします。恒等法写像の障害は零です。$\operatorname{im}\eta$ は $\eta$ の値全体、$\sigma^{-1}(0)$ は障害が零である法不変量全体を表し、逆写像の存在を仮定しません。

## 3. どの法不変量から構造を得られるか

<a id="thm-surg11-image"></a>

<!-- formal-statement-start -->
> **定理（法不変量の零障害判定）**
> 閉連結向き付き単連結滑らかな $n$ 次元多様体 $X$、$n\ge6$ に対し、構造から法不変量への写像 $\eta$ と手術障害 $\sigma$ は
>
$$
\operatorname{im}\eta=\sigma^{-1}(0)
$$
> を満たす。
<!-- formal-statement-end -->



必要性はホモトピー同値の核が零になること、十分性は法コボルディズムを保つ手術で同値を作ることから従います。

<!-- proof-start -->
### 証明

$s=[M,f]$ を任意に取ります。$f$ はホモトピー同値なので標準法データを付けた法写像の障害は零です。従って $\sigma(\eta(s))=0$ であり、$\operatorname{im}\eta\subseteq\sigma^{-1}(0)$ です。

逆に $\nu\in\mathcal N(X)$ が $\sigma(\nu)=0$ を満たすとします。

代表の次数1法写像を取ります。

[単連結手術障害定理](../SURG10/index.md#thm-surg10-wall) の対象次元は $n\ge6$ であり、標的は単連結です。

標準手術理論の法写像の範囲で、必要なら先に低次法手術で源を単連結化します。

この操作も法コボルディズムの範囲で行われます。

その後、零障害により法コボルディックなホモトピー同値 $g:N\to X$ を得ます。

ホモトピー同値の法データは上節の標準構成と対応します。

法不変量はコボルディズムで変わらないので $\eta([N,g])=\nu$。

従って逆包含も成立します。

源の単連結化と法データの標準対応を含む一般の定式化は Wall の定理の入力です。
<!-- proof-end -->

例えば $n=8$ で法写像の符号数差が16なら、[偶数次元障害の検出](../SURG10/index.md#thm-surg10-even) により障害は $16/8=2$ であり、この法不変量を持つ構造はありません。差が0なら少なくとも一つ存在しますが、一意性までは分かりません。

## 4. 同じ法不変量を持つ構造

集合 $S$ に群 $A$ が左から作用するとは、各 $a\in A,s\in S$ に $a\cdot s$ が対応し、$0\cdot s=s$ と $(a+b)\cdot s=a\cdot(b\cdot s)$ が成立することです（ここでは加法で書く可換群を使います）。ある点から群作用によって到達できる点の集合を軌道とします。

高次元の手術理論では、一つ上の次元の手術問題を作り、出口に別の構造を実現します。相対法不変量の集合 $\mathcal N_\partial(X\times I)$ は、境界で恒等法データを指定した次数1法写像の相対法コボルディズム類です。境界を固定した手術障害を $\sigma_\partial$ とします。次の結果ではこの相対手術の実現を引用します。

<a id="thm-surg11-sequence"></a>

<!-- formal-statement-start -->
> **定理（滑らかな手術完全列）**
> 閉連結向き付き単連結滑らかな $n$ 次元多様体 $X$、$n\ge6$ について次の列がある。
>
$$
\mathcal N_\partial(X\times I)
\xrightarrow{\sigma_\partial}L_{n+1}(\mathbb Z)
\xrightarrow{\omega}\mathcal S(X)
\xrightarrow{\eta}\mathcal N(X)
\xrightarrow{\sigma}L_n(\mathbb Z).
$$
> 群 $L_{n+1}(\mathbb Z)$ は $\mathcal S(X)$ に作用し、$\omega(a)=a\cdot s_0$ である。$\operatorname{im}\eta=\sigma^{-1}(0)$ であり、$\eta$ の各非空逆像は一つの軌道である。また $\omega^{-1}(s_0)=\operatorname{im}\sigma_\partial$ である。
<!-- formal-statement-end -->



**文献入力**：Rosenberg, *Surgery theory today — what it is and where it’s going*, §3.1, eq. (3.1), p.13（像と軌道の完全性）、および Wall, *Surgery on Compact Manifolds*, 2nd ed., §10（相対手術と完全列）を用います。単連結では [自明群のWhitehead群の消滅](../../CBO/CBO10/index.md#prop-cbo10-wh-trivial) により単純ホモトピー同値とホモトピー同値の区別がなく、[s-cobordism定理](../../CBO/CBO10/index.md#thm-cbo10-s-cobordism) により同値関係を微分同相によるものとできます。相対手術の実現定理と分類空間の全証明は外部入力です。

ここから集合としての分類を計算できます。特に $\eta^{-1}(0_{\mathcal N})$ は基点の軌道です。$A=L_{n+1}(\mathbb Z)$、$H=\operatorname{im}\sigma_\partial$ と置くと、基点を動かさない元はちょうど $H$ です。

<a id="prop-surg11-base-fiber"></a>

<!-- formal-statement-start -->
> **命題（基点の逆像の剰余類表示）**
> 上の滑らかな手術完全列の仮定の下で、基点の逆像には集合の全単射
>
$$
A/H\longrightarrow\eta^{-1}(0_{\mathcal N}),
\qquad a+H\longmapsto a\cdot s_0
$$
> がある。ただし $A=L_{n+1}(\mathbb Z)$、$H=\operatorname{im}\sigma_\partial$ である。
<!-- formal-statement-end -->



見取り図：同じ点に移す二つの群元の差は基点を固定します。従って剰余類でちょうど重複を取り除けます。

<!-- proof-start -->
### 証明

[滑らかな手術完全列](#thm-surg11-sequence) により $H$ は基点を固定する元の集合です。作用の公理からこれは部分群です。実際、$0$ は基点を固定し、$b$ が基点を固定するなら $(-b)\cdot s_0=(-b)\cdot(b\cdot s_0)=0\cdot s_0=s_0$ です。従って $a,b$ が基点を固定するなら $(a-b)\cdot s_0=a\cdot((-b)\cdot s_0)=s_0$ です。

$a+H=b+H$ なら $a-b\in H$ なので
$$
a\cdot s_0=b\cdot((a-b)\cdot s_0)=b\cdot s_0.
$$
逆に $a\cdot s_0=b\cdot s_0$ なら両辺に $-b$ を作用させ、$(a-b)\cdot s_0=s_0$ を得ます。従って $a-b\in H$、すなわち $a+H=b+H$ です。これで良定義性と単射性が確認できました。全射性は $\eta^{-1}(0_{\mathcal N})$ が基点の軌道であることから従います。
<!-- proof-end -->

これは基点の逆像の表示であって、構造集合全体の群構造ではありません。

例えば $n=7$ なら [単連結L群の計算](../SURG9/index.md#thm-surg9-period) により $A=L_8(\mathbb Z)=\mathbb Z$ です。

仮に $H=28\mathbb Z$ と分かっていれば、基点の逆像は28個の剰余類となります。

この仮定は計算法の例であり、特定の多様体で $H=28\mathbb Z$ を証明したわけではありません。

[単連結L群の計算](../SURG9/index.md#thm-surg9-period) により $n$ が偶数なら $A=L_{n+1}(\mathbb Z)=0$ なので、各非空逆像は一点です。

この場合 $\eta$ は単射であり、零障害法不変量と構造が一対一に対応します。

$n$ が奇数なら $L_n=0$ なので $\eta$ は全射ですが、$A$ の作用を調べるまでは単射とはいえません。

## 5. 演習

<a id="ex-surg11-a01"></a>

### SURG11-A01 標識の比較

- Level: A

向きを保つ微分同相 $d:X\to X$ に対し $[X,d]$ は基点ですか。

<!-- solution-start -->
**詳細解答**

[構造集合](#def-surg11-structure) の比較写像として $d$ 自身を取ります。$\operatorname{id}_X\circ d=d$ であり、向きを保つ微分同相なので基点と同じです。
<!-- solution-end -->

<a id="ex-surg11-a02"></a>

### SURG11-A02 零障害

- Level: A

$\sigma(\nu)=1\in L_8(\mathbb Z)=\mathbb Z$ とします。$\nu$ の逆像はありますか。

<!-- solution-start -->
**詳細解答**

[法不変量の零障害判定](#thm-surg11-image) は逆像が非空であることと障害が零であることを同値とします。$1\ne0$ なので逆像は空です。
<!-- solution-end -->

<a id="ex-surg11-a03"></a>

### SURG11-A03 偶数次元

- Level: A

$n=10$ のとき $L_{10}(\mathbb Z),L_{11}(\mathbb Z)$ を求め、$\eta$ の単射性を判定してください。

<!-- solution-start -->
**詳細解答**

[単連結L群の計算](../SURG9/index.md#thm-surg9-period) から $10\equiv2\pmod4$ なので $\mathbb Z/2$、$11$ は奇数なので零群です。[滑らかな手術完全列](#thm-surg11-sequence) の各非空逆像は零群の軌道であり一点です。従って単射です。
<!-- solution-end -->

<a id="ex-surg11-a04"></a>

### SURG11-A04 奇数次元

- Level: A

$n=7$ では $\eta$ が全射になる理由を説明してください。

<!-- solution-start -->
**詳細解答**

[単連結L群の計算](../SURG9/index.md#thm-surg9-period) から $L_7=0$。従ってすべての法不変量の障害が零であり、[法不変量の零障害判定](#thm-surg11-image) によりすべてが構造の像です。
<!-- solution-end -->

<a id="ex-surg11-b01"></a>

### SURG11-B01 剰余類の比較

- Level: B

基点の逆像の模型で $A=\mathbb Z$, $H=6\mathbb Z$ とします。$-5,1,8$ は何個の点を表しますか。

<!-- solution-start -->
**詳細解答**

[基点の逆像の剰余類表示](#prop-surg11-base-fiber) により差が6の倍数かを見ます。$-5-1=-6$ なので同一点、$8-1=7$ は6の倍数ではありません。$8-(-5)=13$ も6の倍数ではありません。従って2点です。
<!-- solution-end -->

<a id="ex-surg11-b02"></a>

### SURG11-B02 作用の固定点

- Level: B

可換群 $A$ の作用で $a\cdot s=b\cdot s$ とします。$(a-b)\cdot s=s$ を示してください。

<!-- solution-start -->
**詳細解答**

両辺に $-b$ を作用させます。左辺は $(-b+a)\cdot s$、右辺は $(-b+b)\cdot s=0\cdot s=s$。可換性から $-b+a=a-b$ なので主張が従います。この差が固定部分群に属することが剰余類表示の理由です。
<!-- solution-end -->

<a id="ex-surg11-b03"></a>

### SURG11-B03 法不変量の比較

- Level: B

8次元の単連結な標的への二つの単連結次数1法写像の符号数差がそれぞれ0と8です。各法不変量の逆像の大きさを求めてください。

<!-- solution-start -->
**詳細解答**

[偶数次元障害の検出](../SURG10/index.md#thm-surg10-even) から障害は $0/8=0$ と $8/8=1$。従って [法不変量の零障害判定](#thm-surg11-image) により前者は非空、後者は空です。さらに [単連結L群の計算](../SURG9/index.md#thm-surg9-period) で $L_9(\mathbb Z)=0$ となり、[滑らかな手術完全列](#thm-surg11-sequence) により前者の非空逆像は一点です。答えは順に1と0です。
<!-- solution-end -->

<a id="ex-surg11-c01"></a>

### SURG11-C01 完全性の有限模型

- Level: C

$A=\mathbb Z/4$、$S=\{p,q,r\}$、$N=\{u,v,w\}$ とし、基点を $p,u$ とします。1の作用が $p,q$ を交換し $r$ を固定し、$\eta(p)=\eta(q)=u,\eta(r)=v$ とします。$\sigma(u)=\sigma(v)=0,\sigma(w)=1$（値域 $\mathbb Z/2$）とします。完全性の二条件、基点の固定部分群、基点の逆像を確認してください。

<!-- solution-start -->
**詳細解答**

1の作用を4回行うと交換が4回なので恒等になり、$\mathbb Z/4$ の作用として良定義です。

$\operatorname{im}\eta=\{u,v\}$ と $\sigma^{-1}(0)=\{u,v\}$ は一致します。

$u$ の逆像 $\{p,q\}$ は1の作用で相互に移り、$v$ の逆像 $\{r\}$ は固定点なのでそれぞれ一つの軌道です。

$w$ の逆像は空です。

基点 $p$ を固定するのは0,2なので $H=\{0,2\}$、剰余類は $H,1+H=\{1,3\}$ の二つです。

[基点の逆像の剰余類表示](#prop-surg11-base-fiber) の模型として前者が $p$、後者が $q$ に対応します。

これは集合の完全性を表す抽象模型であり実在多様体の分類ではありません。
<!-- solution-end -->

## 6. まとめ

構造の存在は法不変量の障害で判定し、同じ法不変量を持つ構造の違いは一つ上の次元の群の作用で記述します。完全性は集合の逆像と軌道を意味します。次講では5次元の球面について、使う定理の次元条件を個別に確かめます。

## 参考文献

- J. Rosenberg, *Surgery theory today — what it is and where it’s going*, in *Surveys on Surgery Theory*, Vol. 2, Princeton University Press, 2000, §3.1, eq. (3.1), p.13. [公開版](https://www.maths.ed.ac.uk/~v1ranick/books/wall2.pdf)
- C. T. C. Wall, *Surgery on Compact Manifolds*, 2nd ed., AMS, 1999, §10. [公開版](https://www.maths.ed.ac.uk/~v1ranick/books/scm.pdf)
- A. Ranicki, *Algebraic and Geometric Surgery*, Oxford University Press, 2002, Chapters 9–12.
