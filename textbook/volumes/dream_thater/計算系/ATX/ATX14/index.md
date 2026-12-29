# ATX14 付値体の冪と有限環query

[整数shadowの構成](../ATX13/index.md#lem-atx13-shadow-construction)によって、複数の有限商で共通の回路出力を小さい整数値として扱えるようになりました。次に必要なのは、乗法を通して運べる読み出しです。元の値そのもののtapを送る代わりに、減衰させた冪の列を送ります。有限環の元を付値体へ持ち上げると加法が壊れることがあるため、それを補正する係数脚を導入します。最後に方向ごとの読み出し容量を合計し、普通のテンソルの値から復元します。

一次資料：[同時アデール比較 F1–F3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L5232-L5557)。全対数は自然対数です。[付値付きテンソル汎関数](../ATX1/index.md#def-atx1-valued-functional)を一つ固定し、必要な実数付値のスカラーが存在する範囲で計算します。

体 $K$ の非Archimedes加法付値 $\nu$ には $\nu(0)=+\infty$、$\nu(1)=0$、$\nu(xy)=\nu(x)+\nu(y)$、$\nu(x+y)\ge\min(\nu(x),\nu(y))$ が成立します。付値環（整元の環）は $\mathcal O=\{x\in K:\nu(x)\ge0\}$ です。和・積はこの不等式と加法性から再び整元となり、$0,1$ も含みます。

$\mathfrak m=\{x\in\mathcal O:\nu(x)>0\}$ はイデアルで、剰余体は $\mathcal O/\mathfrak m$ です。実際 $\nu(x)=0$ の非零整元は $\nu(x^{-1})=0$ なので可逆であり、剰余の非零元は逆元を持ちます。 

例えば5進付値では $\mathcal O=\mathbb Z_5$、剰余体は $\mathbb F_5$ です。$\mathcal O$ の中で逆元を持つ元を単元と呼びます。ここで減衰尺度は原論文で `score` と呼ぶ付値パラメータ $s$ です（ここでは送信に用いるスカラーの付値です）。

## 1. 冪の列を送る

地点 $A$ のtapで $x$ を知っていて、別の地点 $B$ でその冪を使いたいとします。減衰係数を入れることで無限列でも有限切断の値が有限になります。

<a id="def-atx14-power-sending"></a>

<!-- formal-statement-start -->
> **定義（冪の送信と減衰尺度）**
>
> 実数値の非Archimedes加法付値 $\nu$ を持つ体の付値環 $\mathcal O$ に値を取る関数 $x$ と、割当てによらない非零スカラー $u$ を考える。地点 $B$ に次の無限脚を各項へ追加することを、減衰尺度 $s$ での $x$ の冪の送信という。

$$
\big((ux)^i\big)_{i\ge0},\qquad s=\nu(u)>0.
$$

> 第0成分は $x=0$ でも1とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx14-power-sending -->
**定義の確認**。5進付値を $\nu(5)=\ln5$ として $x=2,u=5$ を取ります。脚は $(1,10,100,\ldots)$ です。第 $i$ 成分の付値は $i\ln5$ なので[無限脚の減衰条件](../ATX5/index.md#def-atx5-truncation)を満たします。任意の整元 $x$ についても、$i\ge1$ かつ $x\ne0$ なら $\nu((ux)^i)=i(s+\nu(x))\ge is$ です。$i\ge1,x=0$ なら付値は $+\infty$、$i=0$ なら第0成分は1なので付値0です。これで零入力を含む全添字で減衰条件が成立します。
<!-- definition-example-end -->

第0成分を選べば脚は消えます。源の第 $i$ 成分を $c_i=(ux)^i$ と書きます。冪の列は、出力 $(i,j)$ に源成分 $c_{i+j}=c_i c_j$ を指定する線形写像で二コピーにできます。有限な出力切断で最大添字が $i\le m,j\le n$ なら源は $m+n$ までで十分です。整スカラー $c\ne0$ の第 $i$ 冪を掛けると、$cx$ の減衰尺度 $s$ の冪、または $x$ の減衰尺度 $s+\nu(c)$ の冪になります。

さらに $x_1,\ldots,x_m$ の冪を同じ地点で持つなら、添字を全て $i$ に揃えて

$$
\prod_{j=1}^m(u_jx_j)^i
=\left(\prod_{j=1}^m u_j\right)^i
 \left(\prod_{j=1}^m x_j\right)^i
$$

を得ます。積の減衰尺度は $\sum_j\nu(u_j)$ です。これが乗法gateと組み合わせる動機です。

二地点間の距離を $d$ とします。[付値付きテンソル汎関数の直和則](../ATX1/index.md#def-atx1-valued-functional)により、$d>0$ なら二地点の対角配列の値は指数和の対数です。これを冪の送信に使うために、先に関数を定めます。

<a id="def-atx14-power-bound"></a>

<!-- formal-statement-start -->
> **定義（冪送信の費用上界）**
>
> 距離 $d\ge0$ と減衰尺度 $s>0$ に対し、次の実数を冪送信の費用上界とする。

$$
b_d(s)=
\begin{cases}
-d\ln(1-e^{-s/d})&d>0,\\
0&d=0.
\end{cases}
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx14-power-bound -->
**定義の確認**。$d=1,s=\ln2$ なら $b_1(s)=-\ln(1-1/2)=\ln2$ です。$d=0$ なら定義から0。$d>0$ のとき指数は0と1の間にあるため対数が定義され、$b_d(s)>0$ になります。
<!-- definition-example-end -->

## 2. 送信と有限個の冪による復元

冪を全部送っても費用上界で抑えられること、初めの数成分だけを残しても残りの費用が小さいこと、値域が剰余体で区別できる場合には普通のtapへ戻せることを示します。

<a id="lem-atx14-sending-cost"></a>

<!-- formal-statement-start -->
> **補題（冪の送信・切断・tapの復元）**
>
> 非零の通常の和が地点 $A$ で整元値 $x$ の明示tapを持つとする。錐値の場合はこのtapが供給されるcontextを考える。距離を $d=\|B-A\|$ とし、付値 $s>0$ のスカラー $u$ が存在するとする。
>
> 減衰尺度 $s>0$ で $B$ に冪を送る増分は $0$ 以上 $b_d(s)$ 以下である。 
>
> 正整数 $k$ に対し最初の $k$ 成分だけに切断した場合と全冪を持つ場合との値の差は $0$ 以上 $b_d(ks)$ 以下である。

> 全冪を持ち、$x$ の値域が剰余体で互いに異なる像を持つ $q\ge1$ 個の整元からなるなら、地点 $B$ で $x$ のtapを復元する増分は高々 $(q-1)s$ である。
<!-- formal-statement-end -->

### 証明の見取り図

二地点の間に同じ添字を持つ対角配列を置くと、距離に応じた幾何級数の値が得られます。全冪は指数を商と余りに分ければ少数の冪から復元できます。tapの復元には、異なる入力値を区別するVandermonde行列を使います。

<!-- proof-start -->
### 証明

**送信。** $A,B$ に一脚ずつ置いた対角配列 $D$ の第 $(j,i)$ 成分を $\mathbf 1_{i=j}u^i$ とします。添字 $j$ は $A$、$i$ は $B$ に対応し、$\mathbf 1_{i=j}$ は一致するとき1、それ以外で0です。$d>0$ なら[付値付き汎関数の直和則](../ATX1/index.md#def-atx1-valued-functional)と[切断値](../ATX5/index.md#def-atx5-truncation)から

$$
\Pi(D)=d\ln\sum_{i\ge0}e^{-is/d}
=-d\ln(1-e^{-s/d})=b_d(s).
$$

$d=0$ では最大の係数値は第0成分の0なので同じ式の規約に従います。元の和に $D$ を掛け、地点 $A$ でtapのラベル $x$ を保持したまま第 $j$ 成分を $x^j$ 倍して縮約します。係数は整であり、有限出力切断で必要な入力は有限です。地点 $B$ の成分は $u^ix^i$ になり、汎関数の積の加法性と整写像での非増加性から増分は高々 $\Pi(D)$。第0成分を射影すれば元の和を得るので増分は非負です。

**切断。** $0\le j<k$ の冪を既に持つとします。$A$ のtapから $x^k$ を計算し、減衰尺度 $ks$、乗数 $u^k$ で冪を送ります。追加費用は直前の上界で $b_d(ks)$ 以下です。各 $i\ge0$ を $i=k\ell+j$ と一意に書くと

$$
(u^kx^k)^\ell(ux)^j=(ux)^i.
$$

従って二つの脚の添字 $(\ell,j)$ の選択で全冪を得ます。逆に全冪から有限切断は射影で得られるため差は非負です。

**tapの復元。** 値域を $x_1,\ldots,x_q$ とします。地点 $B$ で欲しいtapは、割当ての値が $x_\alpha$ のとき第 $\alpha$ 標準基底ベクトルを返す記録です。最初の $q$ 個の減衰を揃えた冪からこの記録を同じ整線形写像で作るため、$q\times q$ のVandermonde行列 $V$ を用います。行添字は $i=0,\ldots,q-1$、列添字は $\alpha=1,\ldots,q$ とし、$V_{i\alpha}=x_\alpha^i$ とします。第 $\alpha$ 標準基底を $\boldsymbol e_\alpha$ と書けば

$$
V\boldsymbol e_\alpha=(1,x_\alpha,\ldots,x_\alpha^{q-1})^{\mathsf T}.
$$

従って全ラベルに共通な変換で冪からtapを得るには、$V^{-1}$ が整係数であることが十分です。行列式は $\prod_{\alpha<\beta}(x_\beta-x_\alpha)$ です。この積公式は、行列式を多項式と見て二列が一致すると零になることから各差で割り切れ、全次数 $q(q-1)/2$ が積と等しいこと、単項式 $x_1^0x_2^1\cdots x_q^{q-1}$ の係数が双方で1であることから従います。剰余体で像が異なるので各差は極大イデアル $\mathfrak m$ に属さず、整元であることと合わせて付値0です。よって $\nu(\det V)=0$ です。余因子は整元の多項式であり、$V^{-1}=(\det V)^{-1}\operatorname{adj}(V)$（$\operatorname{adj}$ は余因子を転置して作る随伴行列）なので逆行列の全成分は整元になります。

地点 $B$ で全冪のコピーを作り、最初の $q$ 成分だけを取り、第 $i$ 成分に $u^{q-1-i}$ を掛けます。コピーは $(c_i)_i\mapsto(c_{i+j})_{i,j}$ で得られ、各有限矩形は有限個の源成分だけで計算できます。倍数は全て整で、結果のベクトルは

$$
u^{q-1}(1,x,x^2,\ldots,x^{q-1})^{\mathsf T}.
$$

逆Vandermonde行列を掛けると、$x=x_\alpha$ に対し $u^{q-1}$ 倍の第 $\alpha$ 基底、すなわちスカラーを掛けたtapが得られます。[スカラーに関する汎関数の規則](../ATX1/index.md#def-atx1-valued-functional)により $u^{q-1}$ の値は $-(q-1)s$ です。整制限で得た配列は元の脚と新tapの積にこのスカラーを掛けたものなので、その値を $\Pi_{\rm new}-(q-1)s$ と書けます。整制限前の値を $\Pi_{\rm old}$ とすると

$$
\Pi_{\rm new}-(q-1)s\le\Pi_{\rm old},
\qquad
\Pi_{\rm new}-\Pi_{\rm old}\le(q-1)s.
$$

これが新tapの増分の上界です。他の脚は恒等写像で保持しています。

錐値では各背面サイズの通常値について同じ不等式を適用し、共通の背面基準値を引いて極限を取ります。$A$ のtapが供給されているだけの場合は[供給された読み出しの追加](../ATX7/index.md#prop-atx7-supplied-reading-addition)で元のcontextにも冪送信後にも無料で挿入できます。
<!-- proof-end -->

例えば距離1、減衰尺度 $\ln2$ で最初の3冪を残すと、残りを付ける費用は $\ln(8/7)$ 以下です。$k$ を増やすと $e^{-ks/d}$ は0へ向かい、送信済みの有限部分を増やす費用上界も0に近づきます。

## 3. 有限環の持ち上げを補正する

付値 $N$ 以上の元は加法で閉じ、整元を掛けても付値 $N$ 以上なのでイデアル $\mathfrak a_N$ を作ります。その商環の元 $x$ を表す整元を一つ選ぶ操作を持ち上げと呼びます。例えば5を法とする標準持ち上げでは、剰余3と4の和2の持ち上げは2ですが、持ち上げの和は7です。差5を補正するため形式変数 $z$ を使います。

$\eta$ の付値を $N$ とすれば、同じ剰余を表す二つの持ち上げの差は $\eta$ の整倍数です。$[z^j]P(z)$ は多項式 $P$ の第 $j$ 次係数を表します。$z$ は係数を取り出すための形式変数であり、portの値 $x$ は固定します。$i,j$ はそれぞれ冪の次数と形式変数の係数次数です。ここでは微分や数値代入ではなく多項式の係数を読みます。

<a id="def-atx14-corrected-query"></a>

<!-- formal-statement-start -->
> **定義（持ち上げ補正付き冪query）**
>
> 実数値の非Archimedes加法付値 $\nu$ の付値環 $\mathcal O$ と $N>0$ に対し $\mathfrak a_N=\{z\in\mathcal O:\nu(z)\ge N\}$ とする。$R$ を $\mathcal O/\mathfrak a_N$ の1を含む有限部分環とし、各 $x\in R$ の整元持ち上げ $\widetilde x$ を選ぶ。$\nu(\eta)=N,\nu(u)=s>0$ を満たすスカラーが存在すると仮定する。

> 地点 $A,B$ と任意のport sectorを指定する。補助変数を持たず、port $x$ の $A$ のtapと次の二脚配列を本体に持つものを $Q_A(B,s)$ と書き、持ち上げ補正付き冪queryと呼ぶ。

$$
Q_{ij}(x)=[z^j]\big(u(\widetilde x+\eta z)\big)^i,
\qquad i,j\ge0.
$$

> 添字 $i$ を $B$ に、係数添字 $j$ を $A$ に置く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx14-corrected-query -->
**定義の確認**。5進付値、$R=\mathbb Z/5\mathbb Z$、$N=s=\ln5$、$\eta=u=5$、$x=2$ の持ち上げ2を取ります。$i=2$ の行は

$$
(10+25z)^2=100+500z+625z^2
$$

なので $(100,500,625,0,\ldots)$ です。各係数は $2\ln5+j\ln5$ 以上の付値を持ち、$A$ のtapでportが区別されます。持ち上げ7を選ぶと $7+5z=2+5(z+1)$ となり、係数脚で変数を1だけずらせば元の配列から得られます。この操作が全portで共通な整写像にできることを次の補題で示します。
<!-- definition-example-end -->

補正配列に対して必要なのは、[プローブの三対称性](../ATX7/index.md#def-atx7-probe)と、補正だけに支払う費用です。地点ごとにどの操作が行えるかを分離して確認します。

<a id="lem-atx14-query-symmetry"></a>

<!-- formal-statement-start -->
> **補題（queryの対称性と補正費用）**
>
> 上のqueryは地点 $A,B$ だけで対称性を実現するプローブであり、持ち上げと固定付値の乗数の選択を変えても同値である。距離 $d=\|B-A\|$ に対し基準値は $b_d(s+N)$ である。

> 任意のcontextにqueryを付着した錐値を $\Pi_{\rm corr}$、同じ床tapと持ち上げの生の冪（$j=0$ の列）だけを付着した錐値を $\Pi_{\rm raw}$ とする。基準値を引く前には

$$
0\le\Pi_{\rm corr}-\Pi_{\rm raw}\le b_d(s+N).
$$

> 同じ不等式が、対応する非零の通常の和の値についても成立する。
<!-- formal-statement-end -->

### 証明の見取り図

持ち上げの差は $\eta$ の整倍数です。地点 $B$ ではportに依存しない多項式の線形結合だけを行い、portに依存する補正はtapのある地点 $A$ に移します。補正に必要な費用は一本の対角配列で測れます。

<!-- proof-start -->
### 証明

**配列の減衰。** 二項展開による成分は $j\le i$ のとき

$$
Q_{ij}(x)=\binom ij u^i\widetilde x^{\,i-j}\eta^j
$$

であり、それ以外は零です。整数は整元なので付値は $si+Nj$ 以上です。[無限脚の減衰条件](../ATX5/index.md#def-atx5-truncation)には $\epsilon=\min(s,N)>0$ を使えます。第 $(0,0)$ 成分が1で、床tapが全portを区別するのでcontextの条件も満たします。

**対称性。** $m$ コピーのportを列ベクトル $x\in R^m$、形式変数の列を $z=(z_1,\ldots,z_m)^{\mathsf T}$ とします。$\mathrm{GL}_m(\mathcal O)$ は $m\times m$ の整係数行列で、逆行列も整係数であるものの群です。$M\in\mathrm{GL}_m(\mathcal O)$ の商環への還元 $\overline M$ とその逆がともに $R^m$ を保つとし、$h\in R^m$ を固定して $y=\overline Mx+h$ とします。平行移動（$M=I$）、符号反転（$M=-I$）、二コピーのshear（$(x_1,x_2)\mapsto(x_1,x_2+x_1)$）はその特別な場合です。以後、整元の持ち上げには $M$、商環のportには $\overline M$ を作用させます。$h$ の整元持ち上げを $\widetilde h$ とします。

地点 $B$ の添字は $u(\widetilde x+\eta z)$ の各成分の単項式を指定します。そこから

$$
M u(\widetilde x+\eta z)+u\widetilde h
$$

の成分の任意の単項式を多項式展開して作れます。展開係数は $M,u,\widetilde h$ の整係数式であり、port $x$ に依存しません。次に地点 $A$ で

$$
t(x)=\frac{\widetilde y-M\widetilde x-\widetilde h}{\eta},
\qquad z\mapsto M^{-1}(z+t(x))
$$

という係数変換を行います。分子は商環で零なので付値 $N$ 以上、従って $t(x)$ は整元です。置換後の引数は

$$
u(M\widetilde x+\widetilde h+\eta z+\eta t(x))
=u(\widetilde y+\eta z).
$$

この係数変換は多項式の係数ベクトルへの整線形写像です。例えば一変数の平行移動 $z\mapsto z+t$ では、$P(z)=\sum_{j=0}^D a_jz^j$ と書くと新しい第 $\ell$ 係数は

$$
[z^\ell]P(z+t)=\sum_{j=\ell}^D
\binom j\ell a_j t^{j-\ell}.
$$

$t$ が整元なので各行列成分も整元です。多変数でも各一次式を展開して係数を集めるだけなので、全次数 $D$ 以下の係数に対して同じ整線形性が成立します。地点 $A$ のport tapにより $t(x)$ を選び、制御ラベルごとの行列をブロック対角に並べれば全portに共通な写像となります。最後にtapを $y$ に置換します。

出力単項式の全次数が高々 $D$ のとき、地点 $B$ では元の全次数 $D$ 以下、地点 $A$ では形式変数の全次数 $D$ 以下の係数だけを使います。有限個の入力だけで有限切断が作れるので[同時整制限](../ATX5/index.md#def-atx5-restriction)の条件を満たします。逆アフィン変換も同じ条件を満たし、特に[プローブ](../ATX7/index.md#def-atx7-probe)の三対称性が成立します。$A=B$ なら二つの整操作を同一点で順に行えば構いません。

**持ち上げと乗数。** 同じportの別の持ち上げ $\widehat x$ へは、$A$ で $z\mapsto z+(\widehat x-\widetilde x)/\eta$ と置換すればよく、逆は逆符号の平行移動です。異なる割当てで持ち上げが変化する場合にも、両持ち上げが $A$ のtapで決定されるなら同じ制御写像を使えます。$u$ や $\eta$ を同じ付値のものに変えるとそれぞれの比は単元なので、第 $i$ 成分または第 $j$ 成分をその比の冪で掛ける可逆整操作になります。

**基準値と上界。** 零の持ち上げを0にしてよいので、固定port零の配列は $\mathbf 1_{i=j}(u\eta)^i$ です。補助変数がなく定数tapは値0なので、[基準値](../ATX7/index.md#def-atx7-probe-seed-value)はこの通常値、つまり[冪送信費用の計算](#lem-atx14-sending-cost)と同じ対角配列の値 $b_d(s+N)$ です。

補正配列から $j=0$ を射影すれば生の冪が得られます。逆方向では生の冪の配列に対角配列 $D$（係数 $(u\eta)^j$）を掛けます。$B$ で生の添字 $i-j$、対角配列の添字 $j$ を組み合わせ、出力を第 $i$ 添字に送り係数 $\binom ij$ を掛けます。$A$ には対角配列の第 $j$ 添字が残ります。その成分は

$$
\binom ij (u\widetilde x)^{i-j}(u\eta)^j
=Q_{ij}(x).
$$

$i<j$ では出力しないので零です。各有限切断は有限入力で得られます。積の値は生の配列の値に $\Pi(D)$ を加えたものであり、整制限で非増加なので主張の上界が出ます。錐値についても同じ背面tapの基準値を引くため、通常値の差の評価が極限で保たれます。
<!-- proof-end -->

補正費用が小さくなるのは $N$ が大きい場合です。$d>0$ を固定すると $b_d(s+N)\to0$ です。ただし有限環での剰余の加法を正確に保つために補正脚は必要です。生の冪だけでは持ち上げの差を地点 $B$ で知ることができません。

## 4. 全方向で読み出した容量の和

[sectorごとの容量](../ATX8/index.md#def-atx8-probe-floor-capacity)は方向を指定した費用です。位置 $A$ のtapを床とするため、$A$ を原点に平行移動して容量を測ります。通常値は背面tapを持たないので、直接円弧の容量にはなりません。しかし全円周を足すと普通の値から基準値を引いたものに一致します。

<a id="prop-atx14-circle-recovery"></a>

<!-- formal-statement-start -->
> **命題（円周上の容量総和と通常値の復元）**
>
> [持ち上げ補正付き冪query](#def-atx14-corrected-query)の条件を満たす有限環 $R$、補正精度 $N$、地点 $A,B$、減衰尺度 $s>0$ を固定する。$Q=Q_A(B,s)$ をport sectorを変えて使い、各円弧 $I$（長さは $0$ より大きく $\pi$ より小さい）で地点 $A$ のtap $T_A$ から測った容量を $E_I$ とする。$\Pi_{\rm ord}(Q)$ は背面tapなしで全port値について本体を和にした通常値とする。

> 円周をそのような円弧に有限分割したとき、$d=\|B-A\|$ として

$$
\sum_I E_I=\Pi_{\rm ord}(Q)-b_d(s+N).
$$

> また $R$ が剰余体に少なくとも $k\ge1$ 個の異なる像を持つなら

$$
b_d(s)-b_d(ks)\le\Pi_{\rm ord}(Q)
\le b_d(s)+b_d(s+N).
$$
<!-- formal-statement-end -->

### 証明の見取り図

前進方向の半円に容量が集中します。ほぼその半円を含むsectorの容量と通常値との差を、sector外のtap費用で上下から挟みます。剰余体で異なる値の個数が多ければ、通常値は幾何級数の値に近づきます。

<!-- proof-start -->
### 証明

まず $T_A$ を含むqueryは $T_A$ 以上です。$A,B$ にportのtapがあれば各地点でそのportを零へshiftできるため、[queryの対称性](#lem-atx14-query-symmetry)でqueryは供給されます。よって

$$
T_A\le Q\le T_A\vee T_B.
$$

$A$ を原点に移して容量を測れば $T_A$ は通常のscalar床 $T_0$ になります。共通移動で容量は変わりません。[床と容量](../ATX8/index.md#def-atx8-probe-floor-capacity)の定義を使います。二つのtapを結合したときの長さの差は[結合プローブと有向欠損](../ATX8/index.md#def-atx8-probe-joint-defect)で計算されています。単位方向を $n=n(\theta)$、角度を $\theta$ とし、$t_+=\max(t,0)$ と書きます。[角度質量と正規化方向](../ATX10/index.md#def-atx10-probe-angular-mass)に従うと、温度差の正部分は $(n\cdot(B-A))_+/(n\cdot e)$、角度質量は $(n\cdot e)d\theta/2$ です。[角度マスクの長さ](../ATX10/index.md#prop-atx10-probe-mask-calculus)でこの二つを掛けると分母が消えるため

$$
0\le E_I\le\ln|R|\int_I (n\cdot(B-A))_+\,\frac{d\theta}{2}.
$$
各円弧について、同じ座標の背面正方形を用い、その円弧を開半円に含む縦方向を選べます。[背面錐の定義](../ATX5/index.md#def-atx5-sector)は円弧自身で決まるので縦方向を選び直しても錐値は変わりません。[角度加法性](../ATX10/index.md#thm-atx10-probe-angular-additivity)から分割の細分で容量の和は変わりません。任意の二分割は全端点による共通細分を持つので総和は分割に依存しません。

**普通の値との比較。** $A=0$ として、$E_{\rm ord}=\Pi_{\rm ord}(Q)-b_d(s+N)$ と置きます。固定した円弧の背面点にportのtapを追加すると、その増分は[通常のtap増分上界](../ATX5/index.md#prop-atx5-copy)より高々 $W(\{0\}\cup D_I(r))\ln|R|$ です。この値が錐値の背面基準値です。従ってそれを引いて極限を取れば $E_I\le E_{\rm ord}$ となります。

次に $B$ でportをtapする費用を比較します。通常値での費用を $c$、錐値での費用を $c_I$ と書きます。背面サイズ $r$ での背面tapの積を $U(x)$、queryの本体を $Q(x)$ と書き、二つの独立因子の積

$$
\left(\sum_x U(x)Q(x)\right)\left(\sum_y Q(y)\right)
$$

を考えます。各因子に $A$ のtapがあるため[混合補題](../ATX5/index.md#lem-atx5-mixing)を適用できます。地点 $B$ に $x$ を記録する費用は $x+y$ の記録費用以下です。混合tapを付けた配列で $y'=x+y$ と置換すると

$$
\sum_{x,y'}U(x)Q(x)Q(y'-x)[y']_B
$$

となります。[queryの可逆shear](#lem-atx14-query-symmetry)を使って第二queryだけを $Q(y')$ に変換できます。背面tap $U(x)$ と新tap $[y']_B$ には恒等写像を作用させます。結果は二因子の積で第二因子に $B$ のtapがあるため、混合tapの増分は $c$ に等しいです。第一因子のtap増分はこれ以下となり、共通の背面基準値が差で消えるので極限で $c_I\le c$ です。

**二つの値の差。** $A=0$ と $B$ にtapが揃うとportを零にshiftでき、零queryは独立な因子として分離します。その値 $b_d(s+N)$ を引いた通常値は $d\ln|R|$。錐値では[背面記録による幅の極限](../ATX5/index.md#prop-atx5-sector-limit)を用いて $W_I(\{0,B\})\ln|R|$ です。従って

$$
(E_{\rm ord}+c)-(E_I+c_I)
=\ln|R|\int_{I^c}(n\cdot B)_+\,\frac{d\theta}{2}.
$$

この式の左辺は $(E_{\rm ord}-E_I)+(c-c_I)$ です。既に $E_I\le E_{\rm ord}$ を示しており、$c-c_I\ge0$ なので

$$
0\le E_{\rm ord}-E_I
\le \ln|R|\int_{I^c}(n\cdot B)_+\,\frac{d\theta}{2}.
$$

円周全体の正部分の積分が $d$ となることは、$B$ 方向を角度0にして

$$
\frac d2\int_{-\pi/2}^{\pi/2}\cos\theta\,d\theta=d
$$

と計算すれば分かります。

分割の一片に $I$ を選び、残りの片には最初の容量上界を適用すると、総和も $E_I$ 以上で $E_I$ に右辺の誤差を足した値以下です。$B\ne0$ なら $I$ を正部分の開半円に内接する閉円弧として拡大していきます。

$R$ は固定有限環なので右辺の誤差は0へ向かいます。通常値と総和はともにこの幅の区間内にあり、等しくなります。$B=0$ なら全方向で右辺0なので初めから等号です。

**通常値の上下界。** 上界は $A$ の共有tapだけの通常値が0であることと、[冪送信の上界](#lem-atx14-sending-cost)、[補正費用](#lem-atx14-query-symmetry)を順に適用して得ます。

下界では剰余体に異なる像を持つ $k$ 個のportラベルを選びます。$j=0$ に射影し、$B$ で $i=0,\ldots,k-1$ に切断し、$A$ ではその $k$ 個のラベルに射影します。持ち上げを $x_\alpha$ と書くと、残る二脚配列は

$$
\sum_{i=0}^{k-1}u^i
\left(\sum_{\alpha=1}^k x_\alpha^i[\alpha]_A\right)[i]_B.
$$

$A$ の括弧内の $k$ ベクトルの行列はVandermonde行列の転置です。[tapの復元の議論](#lem-atx14-sending-cost)と同じく行列式は単元であり、逆行列も整です。この行列を逆にして括弧内のベクトルを標準基底へ変えると対角配列 $(1,u,\ldots,u^{k-1})$ が得られます。全操作は整制限なのでその通常値は元のqueryの通常値以下です。$d>0$ で直和則を使うと

$$
d\ln\sum_{i=0}^{k-1}e^{-is/d}
=d\ln\frac{1-e^{-ks/d}}{1-e^{-s/d}}
=b_d(s)-b_d(ks).
$$

$d=0$ では最大係数値が0で、定義から差も0です。以上で両方の主張を得ました。
<!-- proof-end -->

次講では有限環の精度と剰余体の像の個数を増やし、方向別容量の極限を調べます。固定した $d>0,s>0$ に対し $k,N$ が増えると、この命題の両方の誤差 $b_d(ks)$ と $b_d(s+N)$ は0へ向かいます。総和の極限は従って $b_d(s)$ です。ここから各方向の極限を同定するにはさらに議論が必要です。

## 演習

<a id="ex-atx14-a01"></a>

### ATX14-A01

- Level: A

**問題**

$d=1,s=\ln3$ のとき、$b_d(s)$ と最初の2冪だけ残したときの損失上界を求めてください。

<!-- solution-start -->
**詳細解答**

[冪送信の費用上界](#def-atx14-power-bound)で $e^{-s}=1/3$、$e^{-2s}=1/9$ です。

$$
b_1(s)=\ln(3/2),\qquad b_1(2s)=\ln(9/8).
$$

[切断の損失上界](#lem-atx14-sending-cost)で後者が全冪と最初の2冪の値の差の上界です。
<!-- solution-end -->

<a id="ex-atx14-a02"></a>

### ATX14-A02

- Level: A

**問題**

地点 $B$ に $u_1x_1,u_2x_2$ の冪があり、減衰尺度はそれぞれ2,3とします。積の冪を追加送信なしで作る添字操作と減衰尺度を示してください。

<!-- solution-start -->
**詳細解答**

二つの脚の同一添字の成分を選びます。第 $i$ 成分は

$$
(u_1x_1)^i(u_2x_2)^i=(u_1u_2x_1x_2)^i.
$$

[付値の加法性](../ATX1/index.md#def-atx1-valued-functional)の下で乗数の付値は $2+3=5$。有限な出力切断 $0\le i\le D$ では二脚とも $D$ まであればよく、同一添字の選択は0,1行列による整操作です。
<!-- solution-end -->

<a id="ex-atx14-a03"></a>

### ATX14-A03

- Level: A

**問題**

5進付値を $\nu(5)=\ln5$ とし、$N=s=\ln5$、$\eta=u=5$、持ち上げ $\widetilde x=3$ とします。補正配列の $i=3$ の行を求め、$j=2$ の付値の下界を確認してください。

<!-- solution-start -->
**詳細解答**

[持ち上げ補正付き冪query](#def-atx14-corrected-query)の係数を展開すると第3行は $(15+25z)^3$ の係数です。

$$
(15+25z)^3=3375+16875z+28125z^2+15625z^3.
$$

$j=2$ の係数は $28125=9\cdot3125=9\cdot5^5$ です。従って付値は $5\ln5$ であり、$3s+2N=5\ln5$ の下界と等しいです。
<!-- solution-end -->

<a id="ex-atx14-a04"></a>

### ATX14-A04

- Level: A

**問題**

$A=B$ かつ $R=\mathbb Z/5\mathbb Z$ の場合、queryの基準値、通常値および全円周の容量を求めてください。

<!-- solution-start -->
**詳細解答**

距離は0なので [費用上界](#def-atx14-power-bound)の規約から $b_0(s)=b_0(s+N)=0$。[queryの基準値](#lem-atx14-query-symmetry)は0です。

[通常値の復元](#prop-atx14-circle-recovery)で下界0、上界0より通常値も0。円周の容量の和は $0-0=0$ で、各容量は非負だからすべて0です。同地点では床tapで冪を直接計算できます。
<!-- solution-end -->

<a id="ex-atx14-b01"></a>

### ATX14-B01

- Level: B

**問題**

5進付値で値域 $\{0,1,2\}$ の値 $x$ を減衰尺度 $s=\ln5$ で送信済みです。最初の3冪からtapを復元する際の行列の行列式、スカラー倍、および費用上界を求めてください。

<!-- solution-start -->
**詳細解答**

列を $x=0,1,2$ に対応させると行列は

$$
V=\begin{pmatrix}1&1&1\\0&1&2\\0&1&4\end{pmatrix}.
$$

行列の第 $\alpha$ 列は $x_\alpha$ の冪ベクトルであり、対応する標準基底に戻すには逆行列が必要です。[tapの復元](#lem-atx14-sending-cost)の判定条件をこの行列で確認します。行列式は $1(4-2)=2$ で5進付値0、余因子は整数なので $V^{-1}$ は整です。

$u=5$ と取ると各成分に $25,5,1$ を掛け、$(1,5x,25x^2)$ を $25(1,x,x^2)$ に変えます。

$V^{-1}$ を掛けると $25[x]_B$ になります。[tapの復元](#lem-atx14-sending-cost)に従いスカラー25の除去費用は $\nu(25)=2\ln5$ で、これが増分の上界です。

値域を $\{0,5,10\}$ とすると行列式は $5\cdot10\cdot5=250$、付値3倍の $\ln5$ で単元ではなく、同じ逆行列の整性の論証は使えません。
<!-- solution-end -->

<a id="ex-atx14-b02"></a>

### ATX14-B02

- Level: B

**問題**

$R=\mathbb Z/5\mathbb Z$、標準持ち上げ $0,\ldots,4$、$\eta=5$ とします。二つのport $x=3,y=4$ にshear $(x,y)\mapsto(x,x+y)$ を施す際、地点 $B$ のアフィン変換と地点 $A$ の補正を求めてください。

<!-- solution-start -->
**詳細解答**

portの列を $(x,y)^{\mathsf T}$ とします。第1成分を保ち、第2成分を両成分の和へ移すための行列は

$$
M=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
M\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x\\x+y\end{pmatrix}.
$$

平行移動項は零です。$B$ では二変数の第二成分を第一と第二の和へ変えます。持ち上げベクトルは $(3,4)$、変換後portの標準持ち上げは $(3,2)$。従って

$$
t=\frac{(3,2)-(3,7)}5=(0,-1).
$$

$M^{-1}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}$ なので [query対称性の補正](#lem-atx14-query-symmetry)は

$$
(z_1,z_2)\mapsto(z_1,z_2-z_1-1).
$$

元の二番目の変換引数は $7+5(z_1+z_2)$。補正後は $7+5(z_2-1)=2+5z_2$。第一は $3+5z_1$ のままなので求める二つの標準持ち上げを得ます。$B$ の操作はportに依存せず、$A$ の補正はtapのラベルで制御できます。
<!-- solution-end -->

<a id="ex-atx14-b03"></a>

### ATX14-B03

- Level: B

**問題**

$B-A$ の長さが2で、$B-A$ 方向を角度0とします。$I=[-\pi/3,\pi/3]$ の外側で正となるtapの費用上界を求め、円弧が $[-\pi/2+\epsilon,\pi/2-\epsilon]$ に広がった場合の式も求めてください。

<!-- solution-start -->
**詳細解答**

[円周上の容量評価](#prop-atx14-circle-recovery)の外側誤差は正部分だけの積分です。正部分は $-\pi/2<\theta<\pi/2$ であり、対称な二片を合わせると

$$
\ln|R|\int_{\pi/3}^{\pi/2}2\cos\theta\,d\theta
=2(1-\sqrt3/2)\ln|R|.
$$

一般の $\epsilon$（$0<\epsilon<\pi/2$）では下端を $\pi/2-\epsilon$ に変えて $2(1-\cos\epsilon)\ln|R|$ です。固定有限環なら $\epsilon\downarrow0$ で零に収束します。ただし環も同時に大きくするなら $\ln|R|$ が増えるため、同じ極限を無条件に使うことはできません。
<!-- solution-end -->

<a id="ex-atx14-c01"></a>

### ATX14-C01

- Level: C

**問題**

5進付値で $\nu(5)=\ln5$、$R=\mathbb Z/25\mathbb Z$ を $\mathbb Z_5/25\mathbb Z_5$ と同一視します。$d=1,s=\ln5,N=2\ln5$ として通常値と円周容量の総和の上下界を具体的な対数で求めてください。また、持ち上げの変更がこれらの値を変えないことを、$x=1$ の持ち上げを1から26に変える操作を使って説明してください。

<!-- solution-start -->
**詳細解答**

剰余体は $\mathbb F_5$ で、$R$ の像は5個なので [円周総和と通常値の復元](#prop-atx14-circle-recovery)に $k=5$ を使えます。

$$
b_1(s)=\ln(5/4),\qquad b_1(ks)=\ln(3125/3124).
$$

また $s+N=3\ln5$ より $b_1(s+N)=\ln(125/124)$。通常値の範囲は

$$
\ln(5/4)-\ln(3125/3124)
\le\Pi_{\rm ord}(Q)
\le\ln(5/4)+\ln(125/124).
$$

円周容量の総和は通常値から $\ln(125/124)$ を引いたものです。従って

$$
\sum_I E_I\ge
\ln(5/4)-\ln(3125/3124)-\ln(125/124),
$$

$$
\sum_I E_I\le\ln(5/4).
$$

$\eta=25$ と取ると $26+25z=1+25(z+1)$。地点 $A$ で係数に $z\mapsto z+1$ を作用させ、逆は $z\mapsto z-1$ です。全portでは $x=1$ のtapのブロックだけでこの変換を使い、他のブロックには恒等写像を使えます。[queryの持ち上げ不変性](#lem-atx14-query-symmetry)の整写像を両方向に適用するので通常値、基準値、各sectorでの錐値が一致し、総和も変わりません。
<!-- solution-end -->

