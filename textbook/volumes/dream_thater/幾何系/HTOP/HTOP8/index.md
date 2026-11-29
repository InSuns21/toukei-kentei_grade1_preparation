# HTOP8 Blakers–MasseyとFreudenthal懸垂定理の適用条件

[被約懸垂](../HTOP7/index.md#def-htop7-suspension) は球面の次元を一つ上げます。球面から空間への写像も一緒に懸垂すると、元の写像の情報はどこまで残るのでしょうか。今回は空間を二つの部分に分けて調べる方法から、その限界を次数の不等式として求めます。前講の [Puppe列](../HTOP7/index.md#thm-htop7-puppe) では終域を固定した写像類の列を調べましたが、本講では球面と写像の終域の双方を懸垂します。

## 1. ホモトピー群では切除に範囲がある

基点は [CW複体](../HTOP4/index.md#def-htop4-cw) の0胞体に取り、分解した空間では共通部分の0胞体を選びます。基点の記号を $*$ とし、ホモトピー群の基点引数は省略します。すべての写像とホモトピーは基点を保つものとします。区間を $I=[0,1]$ と書きます。[相対ホモトピー群](../HTOP1/index.md#def-htop1-relative) の代表は境界を部分空間へ送る円板写像です。空間 $Y=A\cup B$ のうち $B$ を法として考えるとき、円板の像を $A$ に押し込めるなら、より小さい対 $(A,A\cap B)$ で計算できます。しかし、そのような押し込みや二つの代表を結ぶホモトピーが常に存在するとは限りません。

[CW部分複体](../HTOP4/index.md#def-htop4-subcomplex) は含めた胞体の閉包をすべて含む部分空間です。[高次の連結性](../HTOP6/index.md#def-htop6-connectivity) に従い、対 $(A,C)$ が $m$ 連結とは、両空間が空でなく道連結で、$1\le j\le m$ の相対類がすべて定値写像の類になることです。一次では群の零ではなく一元集合を意味します。

包含 $(A,C)\hookrightarrow(Y,B)$ は $C\subset B$ なので対の写像です。[ホモトピー長完全列の自然性](../HTOP1/index.md#thm-htop1-naturality) により、同じ代表写像を $Y$ に入れる操作が相対類に誘導写像を定めます。この写像を相対次数 $j$ ごとに $e_j$ と書きます。どの次数までこの写像が全単射になるかを調べます。

<a id="thm-htop8-blakers-massey"></a>

<!-- formal-statement-start -->
> **定理（Blakers–Masseyのホモトピー切除定理）**
> CW複体 $Y$ を二つの道連結なCW部分複体 $A,B$ の和とし、$C=A\cap B$ は空でない道連結なCW部分複体とする。
> 整数 $m,n\ge1$ に対して $(A,C)$ が $m$ 連結、$(B,C)$ が $n$ 連結とする。包含が誘導する写像

$$
e_j:\pi_j(A,C)\longrightarrow\pi_j(Y,B)
$$

> は $1\le j<m+n$ で同型（一次では基点付き集合の全単射）、$j=m+n$ で全射である。
<!-- formal-statement-end -->

出典：A. Hatcher, *Algebraic Topology*, Cambridge University Press, 2002, §4.2, Theorem 4.23。本講ではこの定理を外部入力とし、その一般証明は扱いません。原典のうち上記の連結性の範囲を使用します。全射とは終域のすべてのホモトピー類に始域の類が対応すること、同型にはさらに異なる始域の類が同じ類に写らないことが必要です。二つの対の連結性を足すのであって、二つの空間の次元を足すのではありません。

例えば $A=D^3$ と $B=D^3$ を共通の境界 $C=S^2$ で貼り、$Y=S^3$ とします。[相対胞体の次元と相対群の消滅](../HTOP4/index.md#thm-htop4-relative-vanishing) によれば両方の対の相対胞体は3次の一枚だけなので、相対一次と二次は自明です。各空間と交わりは道連結です。そこで $m=n=2$ として

$$
\pi_j(D^3,S^2)\longrightarrow\pi_j(S^3,D^3)
$$

を得ます。$j=3<4$ なら同型、$j=4$ なら全射です。円板を縮められることだけで相対群がすべて零になるわけではありません。例えば [対のホモトピー長完全列](../HTOP1/index.md#thm-htop1-exact) により次数3の始域は $\pi_2(S^2)$ と同型です。

## 2. 懸垂で写像を移す

[高次ホモトピー群](../HTOP1/index.md#def-htop1-absolute) の元 $[f]$ は、全境界を基点へ送る連続写像 $f:I^q\to X$ の基点固定ホモトピー類です。境界を一点に潰した球面 $S^q=I^q/\partial I^q$ からの基点付き写像も同じ $f$ で表します。ここで $q$ は球面の次元、$\partial I^q$ は立方体の境界です。

[被約懸垂](../HTOP7/index.md#def-htop7-suspension) では $[z,t]$ は点 $(z,t)$ の商空間での類で、区間の両端または基点の柱では基点になります。写像のホモトピー類 $[f]$ とは区別します。

基点付き写像を懸垂すると、新しい区間座標 $t$ はそのままで、元の座標 $z$ だけにその写像を適用します。この操作が代表の選択によらず、群の積も保つことを確かめます。

<a id="def-htop8-suspension-map"></a>

<!-- formal-statement-start -->
> **定義（懸垂準同型）**
> 基点付きCW複体 $X$、整数 $q\ge1$ に対し、懸垂準同型は次の写像である。

$$
E_q:\pi_q(X)\longrightarrow\pi_{q+1}(\Sigma X),
\qquad E_q([f])=[\Sigma f].
$$

> ここで $\Sigma S^q$ は立方体表示 $I^{q+1}/\partial I^{q+1}$ によって $S^{q+1}$ と同一視し、被約懸垂上で $\Sigma f([z,t])=[f(z),t]$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop8-suspension-map -->
**定義の確認**：$X=S^2$、$q=2$、$f=\mathrm{id}_{S^2}$ とします。積空間での写像 $(z,t)\mapsto(f(z),t)$ は恒等写像で連続です。$t=0,1$ または $z=*$ なら、商を取った像は基点です。したがって潰す集合の上で一定となり、商位相によって連続な基点付き写像 $[z,t]\mapsto[z,t]$ に降ります。$I^2$ の境界の柱と区間の両端を合わせると $I^3$ の全境界なので、これは $S^3$ の恒等写像です。

$$
E_2([\mathrm{id}_{S^2}])=[\mathrm{id}_{S^3}].
$$

定値写像を懸垂すると全点が基点になるので零は零へ写ります。一般の代表の選択と積についても次で確認します。
<!-- definition-example-end -->

二つの代表 $f,g:S^q\to X$ を結ぶ任意の基点固定ホモトピーを $F:S^q\times I\to X$ とし、その時刻を $s$ とします。$F(z,0)=f(z)$、$F(z,1)=g(z)$、$F(*,s)=*$ です。懸垂の座標 $t$ は固定して

$$
G([z,t],s)=[F(z,s),t]
$$

と置きます。$z=*$ または $t=0,1$ では常に基点となるので、商の同一視を保ちます。[被約錐の構成](../HTOP7/index.md#def-htop7-reduced-cone) の直前で証明した、商写像と区間の積が商写像になる性質により、$G$ は連続です。$G(-,0)=\Sigma f$、$G(-,1)=\Sigma g$ なので $E_q$ は代表に依存しません。

[ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group) の積を立方体の第1座標での連結とすると、懸垂で追加する座標は第 $q+1$ 座標です。立方体の座標を $u=(u_1,\ldots,u_q)\in I^q$ とし、球面への商を通して $f(u),g(u)$ と書きます。二つの代表 $f,g$ の連結を懸垂した代表は

$$
\begin{cases}
[f(2u_1,u_2,\ldots,u_q),t],&0\le u_1\le1/2,\\
[g(2u_1-1,u_2,\ldots,u_q),t],&1/2\le u_1\le1
\end{cases}
$$

となります。分割面では双方とも基点です。これは懸垂した二つの写像の連結と同じ式なので $E_q([f][g])=E_q([f])E_q([g])$ です。

## 3. 二つの錐から懸垂の範囲を読む

被約懸垂を中央の $X$ で二分すると、両側は [被約錐](../HTOP7/index.md#def-htop7-reduced-cone) のコピーになります。$A=C_-X$、$B=C_+X$ とし、$A$ を下側 $t\le1/2$、$B$ を上側 $t\ge1/2$ と取ります。

下側では区間座標を $(1-v)t$、上側では $t+v(1-t)$ に変えると、$v=0$ で恒等写像、$v=1$ で基点への定値写像になります。$0\le v\le1$ の間、各錐の内部と商の基点条件を保ちます。

従っていずれも基点を固定して可縮で、交わりは中央の $X$ です。HTOP7の [被約錐](../HTOP7/index.md#def-htop7-reduced-cone) の座標を $\tau$ とすると、下側は $\tau=1-2t$、上側は $\tau=2t-1$ に対応します。各場合で中央が底面 $\tau=0$、潰された端が $\tau=1$ です。

中央の $X$ には元の胞体構造を入れます。[被約懸垂](../HTOP7/index.md#def-htop7-suspension) に続く第3節の錐のCW構造と同じく、基点以外の開 $n$ 胞体 $e^n$ ごとに、下側と上側にはそれぞれ

$$
e^n\times(0,1/2),\qquad e^n\times(1/2,1)
$$

を開 $(n+1)$ 胞体として加えます。各特性円板の境界は中央の胞体・基点・低次の柱に入ります。片側の柱の閉包が反対側の柱の内部に入ることはありません。従って両側と中央は [CW部分複体](../HTOP4/index.md#def-htop4-subcomplex) であり、切除定理の分解条件を満たします。

<a id="thm-htop8-freudenthal"></a>

<!-- formal-statement-start -->
> **定理（Freudenthal懸垂定理）**
> $r\ge0$ を整数とし、$X$ を $r$ 連結な基点付きCW複体とする。懸垂準同型

$$
E_q:\pi_q(X)\longrightarrow\pi_{q+1}(\Sigma X)
$$

> は $1\le q\le 2r$ で同型、$q=2r+1$ で全射である。
<!-- formal-statement-end -->

出典：Hatcher, 同書 §4.2, Corollary 4.24。原典の $(n-1)$ 連結という記法では $n=r+1$ です。以下では [ホモトピー切除定理](#thm-htop8-blakers-massey) を入力として、この範囲を導出します。相対群の次数は懸垂前の次数より1大きいことが核心です。

<!-- proof-start -->
### 証明

$A,B$ の基点固定の可縮性により正次数の絶対群は自明です。$q\ge1$ に対し、[相対ホモトピーの境界写像](../HTOP1/index.md#def-htop1-boundary) を $\partial$ と書きます（$\partial I^q$ の境界集合とは異なり、ここではホモトピー類を送る写像です）。[対のホモトピー長完全列](../HTOP1/index.md#thm-htop1-exact) の $\pi_{q+1}(A)$ から $\pi_q(A)$ までを抜き出すと

$$
0\longrightarrow\pi_{q+1}(A,X)
\xrightarrow{\partial}\pi_q(X)\longrightarrow0
$$

が完全です。$q=1$ でもこの境界写像は群準同型で、核と像から同型になります。相対一次については

$$
\pi_1(A)\to\pi_1(A,X)\to\pi_0(X)
$$

の両端が一点です。基点付き集合としての完全性から中央も一元集合です。

$2\le j\le r+1$ では $q=j-1$ として

$$
\pi_j(A,X)\cong\pi_{j-1}(X)=0
$$

となります。$B$ にも同じ議論が使え、$A,B,X$ は道連結なので両方の対は $(r+1)$ 連結です。

もう一つの対 $(\Sigma X,B)$ の [長完全列](../HTOP1/index.md#thm-htop1-exact) でも、$B$ が可縮であるため

$$
0\to\pi_{q+1}(\Sigma X)\xrightarrow{j_*}\pi_{q+1}(\Sigma X,B)\to0
$$

が完全です。ここで $j_*$ は [絶対類を相対類へ送る写像](../HTOP1/index.md#def-htop1-boundary) で、相対次数の添字 $j$ とは別の記号です。核が零で像が全体なので $j_*$ は同型です。よって

$$
\pi_q(X)
\xrightarrow{\partial^{-1}}\pi_{q+1}(A,X)
\xrightarrow{e_{q+1}}\pi_{q+1}(\Sigma X,B)
\xrightarrow{j_*^{-1}}\pi_{q+1}(\Sigma X)
$$

を比較すればよいことになります。

この合成が懸垂写像であることを立方体の代表で確かめます。$f:I^q\to X$ を境界が基点となる代表とします。下側の錐へ送る代表は

$$
a(u,t)=[f(u),t/2],\qquad 0\le t\le1
$$

です。[相対ホモトピーの境界写像](../HTOP1/index.md#def-htop1-boundary) の上面を取り出す規約では、$t=1$ が中央の $X$ 上の $f$ になり、$t=0$ および側面は基点です。従って $\partial[a]=[f]$ です。

絶対写像 $F(u,t)=[f(u),t]$ を相対写像とみなした後、上側の錐に入る部分を縮めます。具体的に

$$
H_v(u,t)=[f(u),(1-v/2)t],\qquad v\in I
$$

と置くと、$t=1$ の面は時刻 $v$ によらず $B$ にとどまり、側面と $t=0$ は常に基点です。$v=0$ が $F$、$v=1$ が $a$ です。従って相対類について $j_*[F]=e_{q+1}[a]$ です。$\partial[a]=[f]$ と合わせると

$$
j_*^{-1}e_{q+1}\partial^{-1}[f]=[F]=E_q([f])
$$

となり、上の合成は懸垂準同型と一致します。

[ホモトピー切除定理](#thm-htop8-blakers-massey) に $m=n=r+1$、$j=q+1$ を代入します。同型条件は

$$
q+1<2(r+1)
\quad\Longleftrightarrow\quad q\le 2r
$$

です。全射の境界は $q+1=2r+2$、すなわち $q=2r+1$ です。前後の写像は同型なので、この範囲は懸垂準同型にも移ります。
<!-- proof-end -->

例えば $X$ が2連結なら $q=1,2,3,4$ で同型、$q=5$ で全射です。$q=6$ に対してはこの定理だけでは判定できません。

## 4. 球面の次数差を固定して調べる

球面 $S^d$ は $d\ge2$ のとき、[胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) により $(d-1)$ 連結です。標準CW構造の $d$ 次未満の骨格が一点だからです。さらに [絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) から $\pi_d(S^d)\cong\mathbb Z$ なので $d$ 連結ではありません。

[Freudenthal懸垂定理](#thm-htop8-freudenthal) に $r=d-1$ を代入すると、球面での条件は

$$
q\le2d-2:\ \text{同型},\qquad
q=2d-1:\ \text{全射}
$$

となります。次数差 $k=q-d\ge0$ を固定して懸垂すると、その差は $(q+1)-(d+1)=k$ のままです。

<a id="cor-htop8-sphere-stable-range"></a>

<!-- formal-statement-start -->
> **系（球面の懸垂安定範囲）**
> 整数 $d\ge2,\ k\ge0$ とする。懸垂準同型

$$
E_{d+k}:\pi_{d+k}(S^d)
\longrightarrow\pi_{d+k+1}(S^{d+1})
$$

> は $d\ge k+2$ で同型、$d=k+1$ で全射である。前者の場合、その後の全懸垂も同型である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Freudenthal懸垂定理](#thm-htop8-freudenthal) の同型条件に $r=d-1$、$q=d+k$ を入れると $d+k\le2d-2$、従って $d\ge k+2$ です。全射の境界は $d+k=2d-1$ から $d=k+1$ です。$s$ 回懸垂した段階では次元 $d+s$、次数 $d+k+s$ となります。$d+s\ge d\ge k+2$ なので同じ同型条件が各段階で成立します。
<!-- proof-end -->

| 球面 | 同型の最大次数 | 全射の境界次数 |
|---|---:|---:|
| $S^2$ | 2 | 3 |
| $S^3$ | 4 | 5 |
| $S^4$ | 6 | 7 |

特に $S^2$ では $\pi_2(S^2)\to\pi_3(S^3)$ は同型ですが、$\pi_3(S^2)\to\pi_4(S^3)$ は全射までしか言えません。

実際に境界で単射が壊れることもあります。[Hopf写像による球面の低次群の計算](../HTOP3/index.md#thm-htop3-low-groups) により $\pi_3(S^2)\cong\mathbb Z$ です。一方、Hatcher同書 p.339 の球面のホモトピー群の表から、外部計算結果として $\pi_4(S^3)\cong\mathbb Z/2\mathbb Z$ を用います。この群の計算そのものは本講では証明しません。

[Freudenthal懸垂定理](#thm-htop8-freudenthal) の $r=1,q=3$ の場合により懸垂は全射で、[懸垂準同型](#def-htop8-suspension-map) は群の積を保ちます。整数群の生成元が零へ移ればすべての整数が零へ移り全射に反するので、生成元は唯一の非零元へ移ります。従って同型を選んだ表示で

$$
E_3(a)=a\bmod 2,\qquad
\ker E_3=2\mathbb Z.
$$

例えば生成元の2倍は始域では非零ですが懸垂すると零になります。これは連結性の仮定を満たしていても、同型の不等式を等号まで広げられない実例です。

## 5. 演習

### 演習 HTOP8-A1：連結性の足し算

- Level: A

ホモトピー切除定理の仮定を満たす対の連結性が $m=2,n=4$ であるとき、相対次数 $j=5,6,7$ の保証を答えよ。

<!-- solution-start -->
**詳細解答**

[ホモトピー切除定理](#thm-htop8-blakers-massey) の閾値は $m+n=6$ です。$5<6$ なので同型、$6=6$ なので全射です。$7>6$ では定理の結論の範囲外です。範囲外というだけでは写像が同型でないとは言えません。
<!-- solution-end -->

### 演習 HTOP8-A2：懸垂準同型の代表

- Level: A

基点付き写像 $f:S^2\to X$ が基点固定で零ホモトピックであるとする。懸垂した写像も零ホモトピックであることをホモトピーの式で示せ。

<!-- solution-start -->
**詳細解答**

$F(z,0)=f(z),F(z,1)=*$ となる基点固定ホモトピーを取ります。[懸垂準同型](#def-htop8-suspension-map) の構成に合わせて

$$
G([z,t],s)=[F(z,s),t]
$$

と置きます。$z=*$ なら $F(*,s)=*$、$t=0,1$ でも像は基点なので、商の同一視を保ち連続な写像を定めます。$s=0$ では $\Sigma f$、$s=1$ では常に基点です。よって $E_2([f])=0$ です。
<!-- solution-end -->

### 演習 HTOP8-A3：球面の連結性

- Level: A

$S^5$ の連結性と、懸垂が同型と保証される最大次数、全射の境界次数を求めよ。

<!-- solution-start -->
**詳細解答**

$S^5$ の標準CW構造は0胞体と5胞体からなります。[胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) で1次から4次の球面写像は一点へ変形できるため4連結です。[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) で $\pi_5(S^5)\cong H_5(S^5)\cong\mathbb Z$ なので5連結ではありません。

[Freudenthal懸垂定理](#thm-htop8-freudenthal) に $r=4$ を入れると $q\le8$ で同型、$q=9$ で全射です。
<!-- solution-end -->

### 演習 HTOP8-A4：連結性と全射の端

- Level: A

$X$ が道連結なCW複体であることだけが分かっている。懸垂定理から保証できる正次数を答え、$q=1$ の始域が非可換群であっても矛盾しない理由を述べよ。

<!-- solution-start -->
**詳細解答**

$X$ は0連結です。[Freudenthal懸垂定理](#thm-htop8-freudenthal) に $r=0$ を代入すると、正次数で $q\le0$ を満たすものはなく、$q=1$ の全射だけが保証されます。[ホモトピー類の群構造](../HTOP1/index.md#thm-htop1-group) によると $\pi_2(\Sigma X)$ は可換群です。非可換群から可換群への全射は可能であり、始域の元 $a,b$ の交換子の像を、準同型性を用いて計算すると

$$
E_1(aba^{-1}b^{-1})
=E_1(a)E_1(b)E_1(a)^{-1}E_1(b)^{-1}
$$

となります。終域は可換なのでこれは単位元です。単射は要求されていません。
<!-- solution-end -->

### 演習 HTOP8-B1：非対称な連結性

- Level: B

$C=S^2$、$A=D^3$ とし、$B$ は $C$ に5胞体を定値写像で貼ったCW複体とする。$Y=A\cup_C B$ としたとき、切除定理の同型・全射範囲を求めよ。

<!-- solution-start -->
**詳細解答**

$C$ は道連結で、$A,B,Y$ も道連結です。$Y$ は共通部分複体を貼って作ったCW複体です。[相対胞体の次元と相対群の消滅](../HTOP4/index.md#thm-htop4-relative-vanishing) を $(A,C)$ に使うと相対胞体の最低次数が3なので2連結、$(B,C)$ では最低次数が5なので4連結と分かります。

[ホモトピー切除定理](#thm-htop8-blakers-massey) に $m=2,n=4$ を入力します。$j<6$ で

$$
\pi_j(A,C)\cong\pi_j(Y,B)
$$

となり、$j=6$ で包含誘導写像は全射です。連結性の小さい側だけを2倍する必要はありません。
<!-- solution-end -->

### 演習 HTOP8-B2：錐の相対次数

- Level: B

$X$ が3連結なCW複体とする。$(CX,X)$ の連結性を長完全列で確認し、二つの錐を使って懸垂の全射境界を計算せよ。

<!-- solution-start -->
**詳細解答**

[被約錐](../HTOP7/index.md#def-htop7-reduced-cone) $CX$ は基点固定で可縮なので [対のホモトピー長完全列](../HTOP1/index.md#thm-htop1-exact) で、$j\ge2$ に対し

$$
0\to\pi_j(CX,X)\xrightarrow{\partial}\pi_{j-1}(X)\to0
$$

が完全です。$j=2,3,4$ では右の群が零です。相対一次は $\pi_1(CX)\to\pi_1(CX,X)\to\pi_0(X)$ の両端が一点なので自明です。従って対は4連結です。

両側にこの値を使うと、[ホモトピー切除定理](#thm-htop8-blakers-massey) の閾値は $j=8$ です。[Freudenthal懸垂定理](#thm-htop8-freudenthal) の比較では $j=q+1$ ですから、境界は $q=7$、同型は $q\le6$ です。
<!-- solution-end -->

### 演習 HTOP8-B3：境界の核

- Level: B

$\pi_3(S^2)\cong\mathbb Z$ と $\pi_4(S^3)\cong\mathbb Z/2\mathbb Z$ を用い、懸垂が整数の6倍と7倍をそれぞれどこへ送るか求めよ。また二回目の懸垂が同型となることを示せ。

<!-- solution-start -->
**詳細解答**

[Freudenthal懸垂定理](#thm-htop8-freudenthal) に $r=1,q=3$ を入れると全射です。生成元は $\mathbb Z/2\mathbb Z$ の唯一の非零元へ移るため $E_3(6)=0,E_3(7)=1\bmod2$ です。

二回目の始域は $\pi_4(S^3)$ で、球面次元3、次数4です。$4\le2\cdot3-2=4$ なので今度は同型です。最初の懸垂で零になった6は復元されませんが、7の像は次の群でも非零です。
<!-- solution-end -->

### 演習 HTOP8-B4：Moore空間への適用

- Level: B

$S^3$ の [写像度](../../ATOP/ATOP23/index.md#def-atop23-degree) が5の基点付き自己写像の [被約写像錐](../HTOP7/index.md#def-htop7-mapping-cone) を $M$ とする（前講で扱った [Moore空間](../HTOP7/index.md#def-htop7-moore-space) の一例）。$\pi_3(M)$ と $\pi_4(\Sigma M)$ を求めよ。懸垂が同型と保証される範囲も答えよ。

<!-- solution-start -->
**詳細解答**

[次数写像の錐のホモロジー](../HTOP7/index.md#thm-htop7-degree-cone) に球面次元3、写像度5を入れます。3胞体の基底を $e$、錐に加わる4胞体の基底を $E$ とすると、[胞体境界](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) は $d_4(E)=5e$ です。2胞体がないので $d_3=0$ です。[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) により

$$
\widetilde H_3(M)=\ker d_3/\operatorname{im}d_4
=\mathbb Ze/5\mathbb Ze
\cong\mathbb Z/5\mathbb Z.
$$

また $d_4$ は単射なので4次のホモロジーは零です。$M$ は0,3,4次の胞体からなり道連結ですから、残りの被約ホモロジー群も零です。

[胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) を基点固定の $S^1,S^2$ からの写像に使うと、像を一点である対応する骨格へ変形できるので2連結です。[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) で $\pi_3(M)\cong\mathbb Z/5\mathbb Z$ となります。

[Freudenthal懸垂定理](#thm-htop8-freudenthal) に $r=2$ を入れると $1\le q\le4$ で同型、$q=5$ で全射です。特に $q=3$ で同型なので $\pi_4(\Sigma M)\cong\mathbb Z/5\mathbb Z$ です。
<!-- solution-end -->

### 演習 HTOP8-C1：固定した次数差と安定化

- Level: C

$k=2$ とし、次の懸垂列の各矢印が同型、全射のみの保証、範囲外のいずれかを判定せよ。

$$
\pi_4(S^2)\to\pi_5(S^3)\to\pi_6(S^4)
\to\pi_7(S^5)\to\cdots
$$

さらに一般の $k\ge1$ に対し、$d\ge2$ で全ての後続矢印が同型と保証される最小の $d$ を導き、境界からの一回の懸垂でどこまで言えるか述べよ。

<!-- solution-start -->
**詳細解答**

[球面の懸垂安定範囲](#cor-htop8-sphere-stable-range) に $k=2$ を代入します。始域の球面次元が2の矢印は $2<k+1=3$ なので範囲外です。次元3の矢印は $d=k+1$ なので全射、次元4以降は $d\ge k+2=4$ なので同型です。最初の矢印を非全射と判定する根拠はこの定理にはありません。

一般には $q=d+k$ を代入して

$$
d+k\le2d-2
\quad\Longleftrightarrow\quad
d\ge k+2
$$

を得ます。従って同型が保証される最小の次元は $d=k+2$ です。この次元から $s$ 回進んでも $d+s\ge k+2$ が成立し、次数差も $k$ のままです。

境界 $d=k+1$ からの矢印は全射です。よって安定範囲の群の各元は境界の群から来ますが、境界の群で代表が一意に定まることは保証されません。境界からの核を計算するには別の情報が必要です。本文の $k=1,d=2$ の例は核が非零となる実例です。
<!-- solution-end -->

## 6. 次講への接続

懸垂を繰り返したとき、球面の次元と写像の次数の差を固定すれば、十分先の矢印はすべて同型になります。次講ではこの安定した群を一つの対象として扱い、空間を懸垂でつなぐスペクトルへ進みます。

## 参考文献

- A. Hatcher, [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html), Cambridge University Press, 2002, Chapter 4, §4.2, Theorem 4.23, Corollary 4.24、および p.339 の球面のホモトピー群の表。
