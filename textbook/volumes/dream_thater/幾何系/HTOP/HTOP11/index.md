# HTOP11 Serreスペクトル系列と球面ファイブレーションの例

[ファイブレーションのホモトピー長完全列](../HTOP2/index.md#thm-htop2-long-exact) は全空間と底空間、ファイバーのホモトピー群を結びました。今回はホモロジーを結ぶ道具を作ります。例えば積 $S^2\times S^1$ と [Hopfファイブレーション](../HTOP3/index.md#thm-htop3-local-product) の全空間 $S^3$ は同じ底空間とファイバーを持ちますが、ホモロジーは異なります。前講の[スペクトル系列のページ移行](../HTOP10/index.md#thm-htop10-page-transition) を利用して、どの段でこの違いが生じるかを調べます。

## 1. 底空間の骨格とファイバーの係数

整数係数を基本とし、係数を省略した $H_q(Y)$ は [特異ホモロジー群](../../ATOP/ATOP16/index.md#def-atop16-singular-homology) $H_q(Y;\mathbb Z)$ を表します。アーベル群 $A$ を係数とするホモロジーは、整数特異鎖群と $A$ の[テンソル積](../../ATOP/ATOP29/index.md#def-atop29-abelian-tensor)を取り、境界を $d\otimes1$ とした鎖複体のホモロジーです。

[Serreファイブレーション](../HTOP2/index.md#def-htop2-serre) $\pi:X\to B$ の底空間 $B$ を道連結な有限CW複体とします。

$B^{(p)}$ は [有限 CW 複体](../../ATOP/ATOP22/index.md#def-atop22-cw) の次元 $p$ 以下の胞体の和である骨格です。0次骨格から基点 $b$ を取り（係数系の定義自体では任意の基点でよい）、[ファイバー](../HTOP2/index.md#def-htop2-fiber)と骨格の逆像を

$$
F=\pi^{-1}(b),\qquad X_p=\pi^{-1}(B^{(p)})
$$

と置きます。包含 $X_{p-1}\subseteq X_p$ は鎖群の包含を与えます。ここで $p$ は骨格の段、$n$ は鎖の次数、$F_p$ はフィルトレーションの第 $p$ 段を表し、ファイバー $F$ とは区別します。$p<0$ では骨格を空集合と約束します。

$$
F_pC_n(X)=C_n(X_p;\mathbb Z)
$$

単体の面は同じ部分空間に入るため境界は段を増やしません。底空間の次元を $D$ とすれば $p<0$ で零、$p\ge D$ で全体です。

従って [有界増大フィルトレーション付き鎖複体](../HTOP10/index.md#def-htop10-filtered-complex) が得られます。[スペクトル系列の定義](../HTOP10/index.md#def-htop10-spectral-sequence)では全次数を $n=p+q$ と書き、$E^r_{p,q}$ の上付き $r$ はページ番号です。第0ページの商 $C_n(X_p)/C_n(X_{p-1})$ は対 $(X_p,X_{p-1})$ の[相対鎖群](../../ATOP/ATOP18/index.md#def-atop18-relative-chain)です。第0ページの微分は誘導された境界です。[スペクトル系列のページ移行](../HTOP10/index.md#thm-htop10-page-transition)により、第1ページはこの鎖複体のホモロジーです。[相対ホモロジーの定義](../../ATOP/ATOP18/index.md#def-atop18-relative-homology)に従って書けば

$$
E^1_{p,q}=H_{p+q}(X_p,X_{p-1};\mathbb Z).
$$

底空間の各胞体の上ではファイバーのホモロジーが係数として働きます。ただし、底空間のループを一周するとファイバーのホモロジーの元が変わることがあります。局所的に積であっても、接着によって向きが逆になることがあるからです。

道 $\gamma:[0,1]\to B$ に沿うファイバーの輸送がホモロジーに誘導する同型を使います。$F_{\gamma(u)}=\pi^{-1}(\gamma(u))$ とし、道に沿った引き戻し空間を

$$
Y_\gamma=\{(t,x)\in[0,1]\times X:\pi(x)=\gamma(t)\}
$$

と置きます。両端の包含 $i_u:F_{\gamma(u)}\to Y_\gamma,\ x\mapsto(u,x)$（$u=0,1$）が[特異ホモロジーの誘導準同型](../../ATOP/ATOP16/index.md#thm-atop16-induced-homology) $(i_u)_*$ として同型を与えることを用います。従って次数 $q$ の輸送は

$$
T_\gamma=((i_1)_*)^{-1}\circ(i_0)_*:
H_q(F_{\gamma(0)})\to H_q(F_{\gamma(1)})
$$

です。ここで逆は群同型の逆写像であって、連続写像 $i_1$ の逆ではありません。輸送が[道ホモトピー](../../ATOP/ATOP4/index.md#def-atop4-path-homotopy)の類だけに依存し、道の連結に対して合成になるという仕組みを局所係数系と呼びます。輸送のホモトピー不変性と合成則は Serre スペクトル系列の構成に含まれる外部入力です（Hatcher, *Spectral Sequences in Algebraic Topology*, §1.1）。ホモロジーにおいては、道の連結が同型の合成、逆走が逆同型、定値道が恒等写像に対応します。

<a id="def-htop11-fiber-coefficients"></a>

<!-- formal-statement-start -->
> **定義（ファイバーのホモロジー係数系）**
>
> 道連結な底空間 $B$ 上のSerreファイブレーション $\pi:X\to B$ と整数 $q\ge0$ に対し、各点 $b$ に群 $H_q(\pi^{-1}(b);\mathbb Z)$ を、道の端点固定ホモトピー類に輸送による群同型を対応させる。恒等道と道の連結をそれぞれ恒等写像と合成に送るこの局所係数系を $\mathcal H_q$ とする。
>
> 基点でのすべてのループの輸送が恒等写像を誘導するとき、この係数系を自明とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop11-fiber-coefficients -->
**定義の確認**：積への射影 $B\times S^1\to B$ では、道 $\gamma$ 上で $(\gamma(0),z)$ を $(\gamma(t),z)$ に運ぶことができます。

まず積への射影は局所積表示を持つので、[局所積表示からの持上げ性](../HTOP2/index.md#thm-htop2-local-product)により Serre ファイブレーションです。引き戻しは $[0,1]\times S^1$ と同一視でき、円周座標への射影を $\rho$ とすると $\rho\circ i_0=\rho\circ i_1=\operatorname{id}_{S^1}$ です。射影は区間を縮めるホモトピー逆を持つため、[ホモトピー不変性](../../ATOP/ATOP17/index.md#thm-atop17-homotopy-invariance)と誘導写像の合成則から

$$
\rho_*(i_0)_*=\rho_*(i_1)_*=\operatorname{id},
\qquad T_\gamma=\operatorname{id}_{H_q(S^1)}.
$$

[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison)により、円周は頂点一つと辺一つ（両端が同じ頂点）で境界が零なので、次数0と1の群は整数群、他の次数は零群です。任意の道で輸送が恒等写像だから端点固定ホモトピーで変わらず、連結・逆走・定値道の条件も成立します。特に全ループの輸送が恒等写像となり、すべての $\mathcal H_q$ は自明です。
<!-- definition-example-end -->

底空間が[単連結](../../ATOP/ATOP4/index.md#def-atop4-simply-connected)なら、すべてのループが定値道にホモトピックなので自明になります。自明な場合は基点から各点への道による輸送で各群を基点の群と同一視できます。二つの道の輸送は一方の逆走を連結したループの輸送が恒等であるため一致します。単連結でなくても、上の積のように自明になることはあります。

反対に、円周の反射 $h(z)=\bar z$ で両端を接着した空間

$$
X=(S^1\times[0,1])/((z,1)\sim(h(z),0))
$$

から $[z,t]\mapsto e^{2\pi it}$ と射影すると円周をファイバーとする局所積になります。接着点を含まない弧では $t$ を連続に選び、接着点をまたぐ弧では接着写像 $h$ で片側の円周座標を読み替えます。[局所積表示からの持上げ性](../HTOP2/index.md#thm-htop2-local-product)で Serre ファイブレーションです。底の一周で $z$ は $\bar z$ に移り、[反射の写像度](../../ATOP/ATOP23/index.md#thm-atop23-reflection-antipodal) により $H_1(S^1)$ 上の輸送は $-1$ 倍です。

この場合に定数係数を使うと接着の情報を失います。

局所係数付きホモロジーでは各特異単体の始点にある群の元を係数とします。境界の第0面だけは始点が第1頂点に移るので、その辺に沿って係数を輸送します。他の面は始点を保つため同じ係数を使い、通常の境界と同じ交代符号で足します。こうして作った鎖複体のホモロジーを $H_p(B;\mathcal H_q)$ と書きます。$p$ は底空間側の鎖の次数、$q$ は係数群を選ぶファイバー側の次数です。

例えば円周を一つの頂点と一つの有向辺で表し、一周の輸送を $T:A\to A$ とします。辺の始点に係数 $a\in A$ を置くと、終点の係数は $Ta$ です。両端は同じ頂点なので、境界は終点から始点を引いた $Ta-a$、すなわち $T-I$（$I$ は $A$ の恒等写像）です。従ってこの円周では

$$
H_0=A/(T-I)A,\qquad H_1=\ker(T-I).
$$

一般の局所係数鎖の構成は Hatcher, *Algebraic Topology*, §3.H を参照してください。

## 2. Serreの定理を計算に使う

骨格のフィルトレーションに対して第2ページを底空間の局所係数付きホモロジーで表すのが Serre の定理です。微分 $d^r$ は通常の導関数ではなく、ページ $r$ 上の群準同型です。第一添字を $r$ 減らし、第二添字を $r-1$ 増やすので全次数は1減ります。

<a id="thm-htop11-serre"></a>

<!-- formal-statement-start -->
> **定理（ホモロジーSerreスペクトル系列）**
>
> $B$ を道連結な有限CW複体、$\pi:X\to B$ をSerreファイブレーションとし、基点のファイバーを $F$ とする。整数係数について、第一象限（$p,q\ge0$）に集中するスペクトル系列が存在し、

$$
E^2_{p,q}\cong H_p(B;\mathcal H_q),
\qquad d^r:E^r_{p,q}\to E^r_{p-r,q+r-1}
$$

> が成立する。第 $r+1$ ページは第 $r$ ページの微分の核を入る微分の像で割って得る。安定した項について

$$
E^\infty_{p,n-p}\cong F_pH_n(X)/F_{p-1}H_n(X),
$$

> ただし $F_pH_n(X)=\operatorname{im}(H_n(X_p)\to H_n(X))$、$X_p=\pi^{-1}(B^{(p)})$ とする。係数系が自明なら第2ページは定数係数 $H_p(B;H_q(F))$ で計算できる。
<!-- formal-statement-end -->

この定理の幾何学的な入力は Hatcher, [Spectral Sequences in Algebraic Topology, Chapter 1](https://pi.math.cornell.edu/~hatcher/SSAT/SSch1.pdf), §1.1, Theorem 1.3 と同節 Local Coefficients（p.17）です。ここでは一般のファイブレーションに対する第2ページの同定を引用し、計算を支える代数部分を確認します。胞体ごとの相対ホモロジーをファイバーのホモロジーと同定し、隣接胞体間の境界を輸送付きの胞体境界として読むのが、この引用部分の核心です。具体的にはこの外部入力が第1ページを局所係数の胞体鎖群 $C_p^{\rm cell}(B;\mathcal H_q)$ と、$d^1$ をその胞体境界と同定します。従ってページ移行で得られる第2ページはその鎖複体のホモロジーです。第1ページは $p,q\ge0$ の範囲外で零なので、それ以後のページも同じ範囲に集中します。

まず第1節の鎖フィルトレーションは有限段なので、[有界フィルトレーションの収束](../HTOP10/index.md#thm-htop10-finite-convergence) が適用できます。その定理での段 $p$ のサイクルとは $C_n(X_p)$ 内の境界零の鎖です。包含を $j_p:X_p\hookrightarrow X$ とすると、サイクル $z$ の類は $(j_p)_*([z])=[z]$ に移ります。従ってこれらの類全体は包含で誘導された像そのものです。安定するページは $r>D$ です。従って上の収束式が得られます。また [スペクトル系列のページ移行](../HTOP10/index.md#thm-htop10-page-transition) により、微分の添字と核・像による次ページの式が従います。

計算では以下の順序を守ります。

1. 底空間、ファイバー、係数系を確認し第2ページの表を作る。
2. 非零の項同士を結べる微分の添字を探し、必要なら全空間の情報を使って微分を決める。
3. 核と余核を計算し、残る微分を調べる。
4. 同じ全次数 $n=p+q$ の項を集め、フィルトレーションの商として読み、拡大を解く。

定数係数の場合にも $H_p(B;H_q(F))$ は常に単純なテンソル積と一致するわけではありません。[ホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-homology-uct) において $A=H_q(F)$ と取ると

$$
0\to H_p(B)\otimes A\to H_p(B;A)
\to \operatorname{Tor}(H_{p-1}(B),A)\to0
$$

が成立します。ここで $\operatorname{Tor}$ は[アーベル群の Tor](../../ATOP/ATOP29/index.md#def-atop29-tor)（$\operatorname{Tor}_1^{\mathbb Z}$）の略記です。特異鎖群は自由アーベル群なので普遍係数定理を適用でき、球面の場合は整数ホモロジーが自由なので右端は零です。

## 3. 球面を底空間とする場合

$m\ge2,\ k\ge1$ とし、$S^k\to X\to S^m$ をSerreファイブレーションとします。球面のCW構造は0次元胞体と最高次元胞体からなり、[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) により各球面の整数ホモロジーは次数0と最高次元で整数群、他は零です。$m\ge2$ では[球面の次元未満のホモトピー群](../HTOP3/index.md#thm-htop3-low-sphere)により $\pi_1(S^m)=0$ で、球面は道連結なので単連結です。従って[ホモロジーSerreスペクトル系列](#thm-htop11-serre) の第2ページの非零項は

| $q\backslash p$ | $0$ | $1,\ldots,m-1$ | $m$ |
| --- | --- | --- | --- |
| $k$ | $\mathbb Z$ | $0$ | $\mathbb Z$ |
| $0$ | $\mathbb Z$ | $0$ | $\mathbb Z$ |

です。他の行・列は零です。$E^2_{m,0}$ と $E^2_{0,k}$ は同じ全次数とは限らず、微分の行き先を添字で確かめる必要があります。

<a id="prop-htop11-sphere-differential"></a>

<!-- formal-statement-start -->
> **命題（球面ファイブレーションの微分と収束）**
>
> $m\ge2,\ k\ge1$ とし、$S^k\to X\to S^m$ をSerreファイブレーションとする。整数係数のホモロジーSerreスペクトル系列では $m=k+1$ の場合を除き、第2ページ以後の全微分が零となる。
>
> $m=k+1$ の場合、唯一非零となり得る微分は

$$
d^m:E^m_{m,0}\cong\mathbb Z\to E^m_{0,k}\cong\mathbb Z
$$

> である。生成元を選んでこれを整数 $a$ 倍と書くと、最終ページの二項はそれぞれ $\ker(a:\mathbb Z\to\mathbb Z)$ と $\mathbb Z/a\mathbb Z$ となる。残りの二項 $(0,0),(m,k)$ は整数群のまま残る。
<!-- formal-statement-end -->

左へ $r$ 列、上へ $r-1$ 行進むという規則から、非零の可能性のある矢印が一本に絞られます。

<!-- proof-start -->
### 証明

[ホモロジーSerreスペクトル系列](#thm-htop11-serre) の微分では第一添字が $r\ge2$ 減少する。非零の列は $0,m$ しかないので、非零の微分には $p=m,r=m$ が必要である。

$q=k$ から出ると終域の第二添字は $k+m-1>k$ で零となる。

$q=0$ から出ると終域は $(0,m-1)$ であり、$m-1=k$ のときに限って非零となり得る。

従って $m=k+1$ なら第 $m$ ページまでは変化せず、選んだ生成元に関する準同型は $a$ 倍である。

$(m,0)$ へ入る微分の始域は第一添字 $2m$ で零、$(0,k)$ から出る微分の終域は第一添字 $-m$ で零である。

[スペクトル系列のページ移行](../HTOP10/index.md#thm-htop10-page-transition) から

$$
E^{m+1}_{m,0}=\ker a,\qquad
E^{m+1}_{0,k}=\mathbb Z/a\mathbb Z.
$$

$r>m$ では非零の列同士を結べない。$(0,0),(m,k)$ にもどのページであれ非零の微分は入らず出ないので主張が成立する。$m\ne k+1$ の場合も同じ添字の議論で第2ページが最終ページになる。
<!-- proof-end -->

$m=k+1$ の場合は四項の全次数 $0,k,m,m+k$ が相異なるので拡大問題はありません。従って

$$
H_k(X)\cong\mathbb Z/a\mathbb Z,\qquad
H_m(X)\cong\ker a.
$$

例えば $a=0$ なら両方とも整数群、$|a|=1$ なら両方とも零、$|a|\ge2$ なら前者だけ有限巡回群です。

## 4. Hopf束と積束を比較する

[Hopfファイブレーション](../HTOP3/index.md#thm-htop3-local-product) $S^1\to S^3\to S^2$ に [球面ファイブレーションの微分と収束](#prop-htop11-sphere-differential) を適用します。$m=2,k=1$ なので $d^2:E^2_{2,0}\to E^2_{0,1}$ だけを決めれば十分です。

全空間のホモロジー $H_1(S^3)=0$ から

$$
0=H_1(S^3)\cong\mathbb Z/a\mathbb Z.
$$

従って $a=\pm1$。符号は生成元の選択に依存します。$H_2(S^3)=0$ からも $a$ 倍写像が単射でなければならないことが確認できます。第3ページの表は次のとおりです。

| $q\backslash p$ | $0$ | $1$ | $2$ |
| --- | --- | --- | --- |
| $1$ | $0$ | $0$ | $\mathbb Z$ |
| $0$ | $\mathbb Z$ | $0$ | $0$ |

全次数0と3だけに整数群が残り、既知のホモロジーと一致します。ここでは既知の全空間から微分を逆算したのであって、微分を独立に計算して球面のホモロジーを初めて証明したわけではありません。

積束 $S^1\to S^2\times S^1\to S^2$ の場合も第2ページは同じです。しかし射影は切断 $s(b)=(b,1)$ を持ちます。切断とは射影との合成が底空間の恒等写像となる写像です。

Hatcher, Chapter 1, §1.1 Naturality（p.18）によれば、ファイブレーションの写像は各ページで微分と可換な写像を誘導します。点をファイバーとする恒等ファイブレーション $S^2\to S^2$ から積束への写像として $s$ を使います。第2ページの $(2,0)$ ではファイバーの $H_0$ の写像が整数群の恒等に対応するので、誘導写像は同型です。

一方、点の $H_1$ は零です。第2ページの誘導写像を $s^2_{p,q}$、積束と点ファイバーの微分をそれぞれ $d^2_{\mathrm{prod}}$ と $d^2_{\mathrm{pt}}$ と書くと、自然性は始域の任意の元 $x$ に対して

$$
d^2_{\mathrm{prod}}(s^2_{2,0}(x))=s^2_{0,1}(d^2_{\mathrm{pt}}(x))=0
$$

を与えます。$s^2_{2,0}$ は全射なので、積束の $d^2$ はその始域の全元で零となります。

従って積束では四項すべてが最終ページに残り、次数0,1,2,3にそれぞれ整数群を得ます。同じ第2ページでも、微分によって異なるホモロジーが得られました。

## 5. 最終ページから群を復元する

[ホモロジーSerreスペクトル系列](#thm-htop11-serre) の収束は [スペクトル系列の拡大問題](../HTOP10/index.md#def-htop10-extension-problem) を含みます。固定した全次数 $n$ について

$$
0\to F_{p-1}H_n(X)\to F_pH_n(X)
\to E^\infty_{p,n-p}\to0
$$

を順に解きます。商が自由アーベル群なら基底を選び、各基底元の逆像を一つずつ取って加法的に延長すると右から中央への切断が得られます。

一般に短完全列

$$
0\to A\xrightarrow{i}G\xrightarrow{j}Q\to0
$$

で切断 $s:Q\to G$ があるとします。直和からの準同型

$$
\varphi:A\oplus Q\to G,\qquad
\varphi(a,b)=i(a)+s(b)
$$

を考えます。$\varphi(a,b)=0$ なら商写像を作用させて

$$
0=j(i(a)+s(b))=0+b=b
$$

となり、次に包含の単射性から $a=0$ です。従って単射です。

また任意の $g\in G$ について

$$
j(g-s(j(g)))=j(g)-j(g)=0
$$

なので $g-s(j(g))\in\ker j=\operatorname{im}i$ です。これを $i(a)$ と書けば $g=\varphi(a,j(g))$ となり、全射でもあります。これが拡大の分裂です。

球面ファイブレーションで $m=k$ のとき、全次数 $m$ の二項はどちらも整数群であり、$H_m(X)\cong\mathbb Z^2$ です。ただし同型の選び方は一意ではありません。

実際の非分裂例も確認しましょう。次の商空間を取ります。

$$
X=(S^2\times S^1)/((x,z)\sim(-x,-z)).
$$

$\pi([x,z])=[x]\in\mathbb{RP}^2$ とすると、射影空間の小さい開集合で $S^2$ の代表 $x$ を連続に一つ選べるので、$\pi^{-1}(U)\cong U\times S^1$ です。

従って [局所積表示からの持上げ性](../HTOP2/index.md#thm-htop2-local-product) によりSerreファイブレーションです。ループの輸送は代表が同じ点に戻るなら恒等写像、反対の点に戻るなら円周の半回転 $z\mapsto-z$ です。半回転は $(z,t)\mapsto e^{\pi it}z$（$0\le t\le1$）で恒等写像とホモトピックです。[ホモロジーのホモトピー不変性](../../ATOP/ATOP17/index.md#thm-atop17-homotopy-invariance)により誘導写像は恒等です。よって全ループの輸送が恒等となり係数系は自明です。

[実射影空間の胞体境界](../../ATOP/ATOP22/index.md#prop-atop22-projective-boundary) で鎖群は次数2,1,0で整数群、境界は順に2倍、零です。従って底空間の $H_0=\mathbb Z,\ H_1=\mathbb Z/2\mathbb Z,\ H_2=0$ です。ファイバーの次数0,1の係数はいずれも整数群なので第2ページは

| $q\backslash p$ | $0$ | $1$ | $2$ |
| --- | --- | --- | --- |
| $1$ | $\mathbb Z$ | $\mathbb Z/2\mathbb Z$ | $0$ |
| $0$ | $\mathbb Z$ | $\mathbb Z/2\mathbb Z$ | $0$ |

となります。非零列の差は1のみであり $r\ge2$ の微分はすべて零です。底のCW構造には頂点が一つだけあるため $X_0$ はその点の円周ファイバーです。第1列までで全次数1のフィルトレーションは尽き、$F_0H_1(X)$ はファイバー包含の誘導写像の像です。[Serreの収束](#thm-htop11-serre)から $F_0H_1(X)\cong E^\infty_{0,1}\cong\mathbb Z$、商は $E^\infty_{1,0}\cong\mathbb Z/2\mathbb Z$ です。しかも $H_1(X_0)\cong\mathbb Z$ からこの像への全射は整数群間の全射なので同型です。従って左の矢印をファイバー包含が誘導する写像として

$$
0\to\mathbb Z\to H_1(X)\to\mathbb Z/2\mathbb Z\to0
$$

を得ます。

中央の群を決めるため、別の射影 $g:X\to S^1,\ [x,z]\mapsto z^2$ を考えます。小さい弧で平方根 $z$ を連続に選ぶと、各類はその平方根を持つ代表 $(x,z)$ に一意に直せます。

従って $g$ はファイバー $S^2$ の局所積であり、[局所積表示からの持上げ性](../HTOP2/index.md#thm-htop2-local-product)で Serre ファイブレーションです。全空間 $X$ は道連結な積空間の連続像なので道連結です。[ファイブレーションのホモトピー長完全列](../HTOP2/index.md#thm-htop2-long-exact) の低次部分で

$$
\pi_1(S^2)=0\to\pi_1(X)\xrightarrow{g_*}\pi_1(S^1)\to\pi_0(S^2)
$$

の最後の集合は一点なので完全性から $g_*$ は全射、左端が零なので核も零です。[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle)は整数群です。[次数1の Hurewicz 定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one) により $H_1(X)\cong\mathbb Z$ です。

さらに[次数1の Hurewicz 同型の自然性](../../ATOP/ATOP26/index.md#prop-atop26-naturality)により $H_1(g)$ も同型です。もとの円周ファイバーの正の生成ループに $g$ を合成すると

$$
z(t)=e^{2\pi it}\ \longmapsto\ g([x,z(t)])=e^{4\pi it}
$$

となります。[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle)の計算で用いた被覆 $\mathbb R\to S^1,\ u\mapsto e^{2\pi iu}$ では、このループの持上げは $u(t)=2t$ であり、始点0から終点2まで進みます。従って基本群の正の生成元の2倍です。従って同型 $H_1(g)$ で中央を整数群と同一視すると、ファイバー包含の誘導準同型は2倍です。従って上の短完全列は

$$
0\to\mathbb Z\xrightarrow{\times2}\mathbb Z
\to\mathbb Z/2\mathbb Z\to0
$$

と同型です。これは分裂しません。分裂なら $\mathbb Z/2\mathbb Z$ が整数群に単射で入りますが、整数群には位数2の元がありません。第2ページから微分がすべて零であっても、最終ページの直和が全空間のホモロジーになるとは限らないのです。

## 6. 演習

### 演習 HTOP11-A1：第2ページ

- Level: A

$S^2\to X\to S^4$ の整数係数第2ページの非零項と全次数を求めよ。

<!-- solution-start -->
**詳細解答**

[球面の次元未満のホモトピー群](../HTOP3/index.md#thm-htop3-low-sphere)により底空間 $S^4$ は単連結である。[ホモロジーSerreスペクトル系列](#thm-htop11-serre) において $H_q(S^2)$ は $q=0,2$ で整数群、他は零である。

[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison)により、各非零行について $H_p(S^4;\mathbb Z)$ は $p=0,4$ で整数群となる。従って $(0,0),(0,2),(4,0),(4,2)$ の四項だけが整数群で、全次数はそれぞれ $0,2,4,6$ である。
<!-- solution-end -->

### 演習 HTOP11-A2：微分の添字

- Level: A

$S^3\to X\to S^4$ の非零となり得る微分のページと始域・終域を求めよ。

<!-- solution-start -->
**詳細解答**

非零列は $0,4$、非零行は $0,3$ である。[球面ファイブレーションの微分と収束](#prop-htop11-sphere-differential) の添字を確認すると、第一添字が4減るため $r=4$。

二つの候補の終域を計算すると

$$
(4-4,0+4-1)=(0,3),\qquad
(4-4,3+4-1)=(0,6)
$$

となる。後者は零の行なので、唯一の候補は

$$
d^4:E^4_{4,0}\to E^4_{0,3}
$$

である。
<!-- solution-end -->

### 演習 HTOP11-A3：係数系の仮定

- Level: A

円周を底とする積束と第1節の反射で接着した束について、ファイバーの次数1の輸送を比較せよ。

<!-- solution-start -->
**詳細解答**

[ファイバーのホモロジー係数系](#def-htop11-fiber-coefficients) では一周したときの誘導写像を確認する。積束では円周の座標が変わらず $T=1$。反射の場合は $z\mapsto\bar z$ で、円周の正の向きのループを負の向きに移す。[反射の写像度](../../ATOP/ATOP23/index.md#thm-atop23-reflection-antipodal)により $T=-1$。

整数群上で $-1$ は恒等ではない。従って後者は定数係数として計算できない。
<!-- solution-end -->

### 演習 HTOP11-A4：微分の核と余核

- Level: A

$S^2\to X\to S^3$ で $d^3$ が $-6$ 倍だとする。全次数2,3のホモロジーを求めよ。

<!-- solution-start -->
**詳細解答**

[球面ファイブレーションの微分と収束](#prop-htop11-sphere-differential) の $m=3,k=2,a=-6$ の場合である。$x$ は始域の整数座標である。核と像を計算すると

$$
\ker(-6)=\{x\in\mathbb Z:-6x=0\}=\{0\},
\qquad \operatorname{im}(-6)=6\mathbb Z.
$$

従って余核は $\mathbb Z/6\mathbb Z$。

全次数2には $(0,2)$ のみ、3には $(3,0)$ のみがあり、拡大は生じない。従って $H_2(X)\cong\mathbb Z/6\mathbb Z,\ H_3(X)=0$。

これは微分が指定された場合の条件付き計算であり、その束の実在を主張するものではない。
<!-- solution-end -->

### 演習 HTOP11-B1：全空間からの逆算

- Level: B

$S^3\to X\to S^4$ の全空間が $S^7$ とホモトピー同値とする。微分と最終ページを求めよ。

<!-- solution-start -->
**詳細解答**

[球面ファイブレーションの微分と収束](#prop-htop11-sphere-differential) により $d^4:\mathbb Z\to\mathbb Z$ だけが候補で、$a$ 倍と置く。全次数3に $(0,3)$ 以外の非零項はない。[ホモトピー不変性](../../ATOP/ATOP17/index.md#cor-atop17-equivalence)により $H_3(X)\cong H_3(S^7)$ である。

収束から $0=H_3(S^7)\cong\mathbb Z/a\mathbb Z$ となり $a=\pm1$。従って $d^4$ の核・余核は零となり、第5ページの非零項は $(0,0),(4,3)$ の整数群だけである。

以後は第一添字の差4を超える微分なので変化しない。
<!-- solution-end -->

### 演習 HTOP11-B2：拡大が分裂する場合

- Level: B

$S^3\to X\to S^3$ とする。すべての整数ホモロジー群を求め、次数3での拡大を具体的に解け。

<!-- solution-start -->
**詳細解答**

[球面ファイブレーションの微分と収束](#prop-htop11-sphere-differential) で $m=k=3$。$m-1=2\ne3$ なので微分はすべて零である。非零項の全次数は $0,3,3,6$。

従って $H_0(X),H_6(X)$ は整数群、次数3以外の中間次数および6を超える次数では零である。次数3には

$$
0\to\mathbb Z\xrightarrow{i}H_3(X)\xrightarrow{j}\mathbb Z\to0
$$

がある。$j(v)=1$ を満たす $v$ を選び、準同型を

$$
\varphi:\mathbb Z^2\to H_3(X),\qquad
\varphi(a,b)=i(a)+bv
$$

とする。像が零なら $j$ を作用させて $0=j(i(a)+bv)=b$ を得る。次に $i$ の単射性から $a=0$ となる。

任意の $w\in H_3(X)$ について

$$
j(w-j(w)v)=j(w)-j(w)j(v)=0
$$

となるので、$w-j(w)v$ は核に入り $i(a)$ と書ける。従って $w=\varphi(a,j(w))$ で全射でもある。この写像は全単射であり $H_3(X)\cong\mathbb Z^2$。
<!-- solution-end -->

### 演習 HTOP11-B3：反射束の整数ホモロジー

- Level: B

第1節の反射で接着した円周束について局所係数の第2ページを求め、全空間の整数ホモロジーを計算せよ。

<!-- solution-start -->
**詳細解答**

底は円周なので列は0,1だけ、ファイバーも円周なので行は0,1だけである。[ファイバーのホモロジー係数系](#def-htop11-fiber-coefficients) において次数0の輸送は恒等、次数1は $-1$。底の胞体鎖は各行で $\mathbb Z\xrightarrow{T-I}\mathbb Z$ である。次数0行は零写像なので核・余核とも整数群。次数1行は $-2$ 倍で核が零、余核は $\mathbb Z/2\mathbb Z$。

従って

$$
E^2_{0,0}=\mathbb Z,\quad E^2_{1,0}=\mathbb Z,
\quad E^2_{0,1}=\mathbb Z/2\mathbb Z,\quad E^2_{1,1}=0.
$$

[ホモロジーSerreスペクトル系列](#thm-htop11-serre) の微分は第一添字を2以上減らすので非零の候補はない。全次数0では整数群、全次数1では短完全列

$$
0\to\mathbb Z/2\mathbb Z\to H_1(X)\to\mathbb Z\to0
$$

が得られる。右端の生成元 $1$ の逆像 $v$ を取り、$n\mapsto nv$ とすれば商写像との合成は恒等である。第5節の分裂の議論により $H_1(X)\cong\mathbb Z/2\mathbb Z\oplus\mathbb Z$。全次数2以上には非零の最終ページの項がないので零である。定数係数を誤用すると次数1のねじれを失い、次数2にも誤って整数群を残してしまう。
<!-- solution-end -->

### 演習 HTOP11-C1：円周束の拡大を判定する

- Level: C

第5節の $\mathbb{RP}^2$ 上の束と、積束 $\mathbb{RP}^2\times S^1$ を比較する。両者の第2ページと最終ページが同じであることを示し、全次数1,2のホモロジーと、次数1の拡大の分裂性を求めよ。

<!-- solution-start -->
**詳細解答**

どちらもファイバーが円周で局所積である。積束の輸送は恒等、商空間の輸送は半回転で恒等とホモトピックだから [ファイバーのホモロジー係数系](#def-htop11-fiber-coefficients) は双方で自明。

[実射影空間の胞体境界](../../ATOP/ATOP22/index.md#prop-atop22-projective-boundary) を使うと底の胞体鎖の境界は $d_2=2,d_1=0$。よって $H_0=\mathbb Z,H_1=\mathbb Z/2\mathbb Z,H_2=0$。ファイバーの次数0,1の群は整数群であるから [ホモロジーSerreスペクトル系列](#thm-htop11-serre) の第2ページは両者で

$$
E^2_{0,0}=E^2_{0,1}=\mathbb Z,\qquad
E^2_{1,0}=E^2_{1,1}=\mathbb Z/2\mathbb Z
$$

となり他は零。$r\ge2$ では列0,1の間に微分を引けないので最終ページも一致する。全次数2には $(1,1)$ のみが残り、両者とも $H_2\cong\mathbb Z/2\mathbb Z$ である。

全次数1ではどちらにも $0\to\mathbb Z\to H_1\to\mathbb Z/2\mathbb Z\to0$ がある。積束の場合は底への射影に切断 $b\mapsto(b,1)$ がある。別の方法で中央を確認すると、積空間のループと端点固定ホモトピーは各座標のループとホモトピーに分解するので $\pi_1(\mathbb{RP}^2\times S^1)\cong\pi_1(\mathbb{RP}^2)\times\pi_1(S^1)$。

各因子の基本群への射影と包含を考える。積の任意のループの類は第一因子と第二因子の包含像の積である。[次数1の Hurewicz 定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one)によりループの類から第1ホモロジー群への写像は全射である。

従って二つの包含が誘導する準同型を足した写像

$$
H_1(\mathbb{RP}^2)\oplus H_1(S^1)\to H_1(\mathbb{RP}^2\times S^1)
$$

は全射である。各射影と対応する包含の合成は恒等写像、異なる因子の包含との合成は定値写像である。誘導準同型の合成則より二つの射影を並べた写像は左逆であり、単射性も従う。よって $H_1\cong\mathbb Z/2\mathbb Z\oplus\mathbb Z$。ファイバーの像は後者の因子なので商への射影は前者を切断とする。

商空間では $g([x,z])=z^2$ が $S^2$ をファイバーとする局所積であった。[ファイブレーションのホモトピー長完全列](../HTOP2/index.md#thm-htop2-long-exact) により $\pi_1(X)\to\pi_1(S^1)$ は同型、[次数1の Hurewicz 定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one) により $H_1(X)\cong\mathbb Z$。

第5節と同様、0次骨格の逆像は円周ファイバーであり、$H_1(S^1)\to F_0H_1(X)\cong\mathbb Z$ は全射なので同型である。ファイバーを含めて $g$ を合成すると生成ループ $e^{2\pi it}$ は $e^{4\pi it}$ に移る。第5節で確認したように、円周の被覆への持上げは $t\mapsto 2t$ なので基本群の生成元の2倍である。[Hurewicz 同型の自然性](../../ATOP/ATOP26/index.md#prop-atop26-naturality)により左の包含に対応する準同型は2倍となる。整数群に位数2の元はないので分裂しない。同じ最終ページであっても次数1の群は異なる。
<!-- solution-end -->

## 7. 次に学ぶこと

Serreスペクトル系列により、底空間とファイバーから全空間のホモロジーを読み、微分や拡大を通じて接着の影響を検出できます。次講ではホモトピー群を一段ずつ指定した空間の構成と、その段同士の接着を調べます。

## 参考文献

- Allen Hatcher, [Spectral Sequences in Algebraic Topology, Chapter 1](https://pi.math.cornell.edu/~hatcher/SSAT/SSch1.pdf), §1.1, Theorem 1.3, Local Coefficients, Naturality.
- Allen Hatcher, [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html), §3.H, Proposition 4.61.
