# DIFF4D2 Spin・Spinᶜ構造・行列式線束・Clifford作用

[GBG29のスピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction)では、回転の局所持ち上げの符号を全て整合させることができるかを調べました。複素射影平面ではそれができません。しかし複素数の位相を同時に変化させると、回転側の負号を位相側の負号で相殺できます。この仕組みでスピノルを載せる束を作るのが本講の目的です。

以下、$M$ は向き付き滑らかな4次元Riemann多様体とし、正定値計量を固定します。

大域的なコホモロジーの例では閉連結多様体を扱います。

$U(1)$ は絶対値1の複素数の乗法群、$I_k$ は $k$ 次の単位行列です。

右主作用と[遷移関数](../../GBG/GBG1/index.md#def-gbg1-cocycle)の規約は $\sigma_j=\sigma_i g_{ij}$ とします。$\sigma_i$ は局所枠、添字 $i,j,k$ は開被覆の集合を指定します。後で $s_{ij}$ は回転のスピンへの持ち上げを表します。複素数の虚数単位 $i$ と被覆の添字 $i$ は文脈で区別します。

<!-- definition-example-audit: strict -->

## 1. 二つの符号を一緒に持ち上げる

[向き付き直交枠束](../../GBG/GBG29/index.md#def-gbg29-oriented-frame)を $F$ と書きます。

スピン群の二重被覆を $\rho:\operatorname{Spin}(4)\to SO(4)$ とし、核は $\{1,-1\}$ です。

通常の[スピン構造](../../GBG/GBG29/index.md#def-gbg29-spin-structure)では $F$ の遷移関数をスピン群の遷移関数に持ち上げます。

[三重重なりの符号](../../GBG/GBG29/index.md#thm-gbg29-sign-cocycle)では、三重共通部分でスピン側の積が $-1$ になったとき、位相側の積も $-1$ なら、その二つを同時に作用させるスピノルには全体として $+1$ が作用します。そこで組 $(s,z)$ と $(-s,-z)$ を同じ元として扱います。

<a id="def-diff4d2-spinc-group"></a>

<!-- formal-statement-start -->
> **定義（Spinᶜ群）**  
> スピン群と円周群の直積から、中心部分群 $\{(1,1),(-1,-1)\}$ による商群

$$
\operatorname{Spin}^c(4)=
(\operatorname{Spin}(4)\times U(1))/\{(1,1),(-1,-1)\}
$$

> を作る。元を $[s,z]$ と書き、積を $[s,z][t,w]=[st,zw]$ とする。枠への射影を $\pi([s,z])=\rho(s)$、行列式指標を $D([s,z])=z^2$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d2-spinc-group -->
**定義の確認**。

元 $[1,i]$ は代表 $(-1,-i)$ でも表せます。

どちらを使っても $\pi([1,i])=I_4$、$D([1,i])=-1$ です。

二乗は $[1,-1]=[-1,1]$、四乗は $[1,1]$ です。

二乗は商で単位元と同じではありません。

なぜなら $(1,-1)$ は商で潰した二元のどちらでもないからです。
<!-- definition-example-end -->

積が代表元によらないのは、同時符号反転が中心にあるためです。片方の代表を変えると積も同時符号反転するだけです。$\pi,D$ は符号反転で値が変わらず、積を保ちます。

二つの射影をまとめると、枠の回転と複素線の位相を同時に管理できます。

<a id="prop-diff4d2-double-cover"></a>

<!-- formal-statement-start -->
> **命題（Spinᶜの二重被覆）**  
> 準同型

$$
(\pi,D):\operatorname{Spin}^c(4)\to SO(4)\times U(1)
$$

> は全射の滑らかな二重被覆で、核は $[1,1]$ と $[1,-1]$ である。一方、$\pi$ 単独の核は $z\mapsto[1,z]$ によって $U(1)$ と同型になる。
<!-- formal-statement-end -->

### 証明の見取り図

それぞれ二つずつある持ち上げを数え、同時符号反転で二つにまとめます。

<!-- proof-start -->
### 証明

任意の $(R,u)$ に対し $\rho(s)=R$ を満たす $s$ と $z^2=u$ を満たす $z$ を選びます。

両者とも二つずつ選べるので組は4つです。

商の同時符号反転が組を二つずつ同一視するので、持ち上げはちょうど2つです。

$\rho$ の局所逆と円周群の二乗写像の局所逆を取れる近傍では、商の逆像が二枚の滑らかな局所切断に分かれます。

従って二重被覆です。

核では $s=\pm1$ かつ $z=\pm1$。商で残るのは $[1,1],[1,-1]$ です。$\pi$ のみの核では $s=\pm1$、$z$ は任意です。$[-1,z]=[1,-z]$ なので $[1,z]$ の形で全て表せます。$[1,z]=[1,w]$ なら $z=w$ であり、この表示は積を保つため円周群との同型です。
<!-- proof-end -->

## 2. 多様体の上に束を作る

回転を持ち上げるという操作を各点で滑らかに行うには、[局所切断による主束の自明化](../../GBG/GBG3/index.md#thm-gbg3-section-trivialization)を使い、枠束への写像を用意します。スピン群だけでなく位相も含むので、付随する複素線の情報が新しく生じます。

<a id="def-diff4d2-spinc-structure"></a>

<!-- formal-statement-start -->
> **定義（Spinᶜ構造）**  
> 向き付き滑らかな4次元Riemann多様体 $M$ の直交枠束を $F$ とする。主 $\operatorname{Spin}^c(4)$ 束 $P\to M$ と、基底上の恒等写像を覆う滑らかな写像 $\lambda:P\to F$ の組で

$$
\lambda(ph)=\lambda(p)\pi(h)
$$

> が全ての $p\in P$、$h\in\operatorname{Spin}^c(4)$ で成り立つものを Spinᶜ構造とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d2-spinc-structure -->
**定義の確認**。

Euclid4空間は標準枠で $F=\mathbb R^4\times SO(4)$ と書けます。

$P=\mathbb R^4\times\operatorname{Spin}^c(4)$ に右作用 $(x,h)k=(x,hk)$ を入れます。

各ファイバーで自由かつ推移的で、自明化は滑らかです。

$\lambda(x,h)=(x,\pi(h))$ とすれば基底点は不変で、$\lambda((x,h)k)=(x,\pi(h)\pi(k))=\lambda(x,h)\pi(k)$。

従って定義の全条件を満たします。
<!-- definition-example-end -->

主束から表現に従ってベクトル束を作る[結合束の構成](../../GBG/GBG4/index.md#def-gbg4-associated-bundle)を使います。[行列式指標 $D$](#def-diff4d2-spinc-group) は複素線への一次元表現です。

<a id="def-diff4d2-det-line"></a>

<!-- formal-statement-start -->
> **定義（Spinᶜの行列式線束）**  
> Spinᶜ構造 $(P,\lambda)$ に対し、行列式指標 $D([s,z])=z^2$ による結合複素線束

$$
L=P\times_D\mathbb C
$$

> をその行列式線束とする。結合束の同一視は $(ph,v)\sim(p,D(h)v)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d2-det-line -->
**定義の確認**。

先ほどの自明な主束では $[(x,h),v]\mapsto(x,D(h)v)$ と置くと、$((x,hk),v)$ と同値な $((x,h),D(k)v)$ の像はいずれも $(x,D(h)D(k)v)$ となり、同一視と整合します。

逆は $(x,w)\mapsto[(x,1),w]$ です。

従って滑らかな複素線束 $M\times\mathbb C$ が得られます。

複素次元は1で、各局所成分の変換は $D(h)$ の逆数倍です。
<!-- definition-example-end -->

## 3. 第二Stiefel–Whitney類と行列式線束

[第二Stiefel–Whitney類](../../GBG/GBG29/index.md#def-gbg29-w2) $w_2(TM)$ は、スピンへの局所持ち上げを選んだときの三重共通部分の符号から作りました。行列式線束 $L$ の第一Chern類 $c_1(L)$ は整数係数の2次コホモロジー類です。ここでは位相の平方根の符号を調べるために、整数値の代表を使います。

十分細かい良い被覆 $\{U_i\}$ を選びます。良い被覆とは、空でない有限個の共通部分が可縮な被覆です。以下ではこの被覆上のČechコホモロジーを通常のコホモロジーと同一視します（[Čechコホモロジーの定義](../../GBG/GBG29/index.md#def-gbg29-cech)および[符号コサイクル](../../GBG/GBG29/index.md#thm-gbg29-sign-cocycle)と同じ設定です。整数係数では余境界の各項に交代符号を付けます）。必要なら局所有限な細分を取ります。

枠の遷移関数を $g_{ij}$、そのスピンへの局所持ち上げを $s_{ij}$ とします。$s_{ji}=s_{ij}^{-1}$ と選ぶと三重共通部分で

$$
s_{ij}s_{jk}s_{ki}=(-1)^{a_{ijk}}
$$

です。$a_{ijk}$ は $0,1$ の値を取り、その2元係数の類が $w_2(TM)$ です。

複素線束 $L$ の単位枠の遷移関数を $\ell_{ij}:U_i\cap U_j\to U(1)$ とします。共通部分が可縮なので滑らかな実数値の位相 $\theta_{ij}$ を取り

$$
\ell_{ij}=\exp(2\pi i\theta_{ij}),\quad
\theta_{ji}=-\theta_{ij}
$$

と書けます。遷移関数の積が1であるため

$$
n_{ijk}=\theta_{ij}+\theta_{jk}+\theta_{ki}\in\mathbb Z
$$

です。この整数値2コサイクルの類が $c_1(L)$ です。四重共通部分では整数コサイクルの条件

$$
(\delta n)_{ijkl}=n_{jkl}-n_{ikl}+n_{ijl}-n_{ijk}=0
$$

が成り立ちます。各辺の位相が反対符号で二度ずつ現れるためです。位相を $\theta'_{ij}=\theta_{ij}+m_{ij}$（$m_{ij}$ は局所定数の整数）に変えると

$$
n'_{ijk}-n_{ijk}=m_{ij}+m_{jk}-m_{ik}=(\delta m)_{ijk}
$$

となり、コホモロジー類は変わりません。局所単位枠を $\exp(2\pi i\psi_i)$ 倍すると、遷移関数の位相は $\theta_{ij}+\psi_j-\psi_i$ と取れます。三重和で $\psi$ の項は相殺され、別の位相を選んだ場合も上の余境界の差に帰着します。従ってこの表示は線束の選択した枠によらない整数類です。

$\ell_{ij}$ の平方根 $z_{ij}=\exp(\pi i\theta_{ij})$ は、三重共通部分で

$$
z_{ij}z_{jk}z_{ki}=(-1)^{n_{ijk}}
$$

を満たします。スピン側と位相側の負号が一致することが、商群への貼り合わせの条件です。

<a id="thm-diff4d2-lift-obstruction"></a>

<!-- formal-statement-start -->
> **定理（Spinᶜ構造の整数持ち上げ条件）**  
> 向き付き滑らかな4次元Riemann多様体 $M$ と複素線束 $L$ に対し、行列式線束が $L$ と同型になる Spinᶜ構造が存在することと

$$
c_1(L)\bmod 2=w_2(TM)
$$

> は同値である。従って Spinᶜ構造の存在は、$w_2(TM)$ が整数係数2次コホモロジー類に持ち上がることと同値である。
<!-- formal-statement-end -->

### 証明の見取り図

三重共通部分での二つの符号が一致すれば商群の遷移関数になります。一致しなくても、二つのコサイクルが同じ類なら局所持ち上げを符号で修正できます。

<!-- proof-start -->
### 証明

まず構造が存在するとします。

その局所切断を取ると、$\lambda$ による像が枠の局所切断となり、$D$ による像が行列式線束の局所単位枠となります。

主束の遷移関数を $h_{ij}$ とすると、局所的に $h_{ij}=[s_{ij},z_{ij}]$ と代表を選べます。

これらはそれぞれ $g_{ij}$ と $\ell_{ij}$ の持ち上げです。

位相の持ち上げを選び直し、$z_{ij}=\exp(\pi i\theta_{ij})$ とできます。

実際、平方根が逆符号なら $\theta_{ij}$ に1を加えればよく、$\ell_{ij}$ は変化しません。

$h_{ij}h_{jk}h_{ki}=1$ なので

$$
[(-1)^{a_{ijk}},(-1)^{n_{ijk}}]=[1,1].
$$

商で単位元になる二つの符号は $(1,1)$ と $(-1,-1)$ に限られます。従って $a_{ijk}=n_{ijk}\bmod 2$ で、類も一致します。

逆に類の一致を仮定します。同じ良い被覆またはその細分で、ある2元係数1コチェイン $b_{ij}$ が存在し

$$
a_{ijk}-(n_{ijk}\bmod2)
=b_{ij}+b_{jk}+b_{ki}
$$

となります。スピン側を $s'_{ij}=(-1)^{b_{ij}}s_{ij}$ と修正します。中心の符号なので三重積は

$$
s'_{ij}s'_{jk}s'_{ki}
=(-1)^{a_{ijk}+b_{ij}+b_{jk}+b_{ki}}
=(-1)^{n_{ijk}}.
$$

ここで符号の指数は2を法として計算しています。$b_{ji}=b_{ij}$ と取るので $s'_{ji}=(s'_{ij})^{-1}$ です。

従って $h_{ij}=[s'_{ij},z_{ij}]$ の三重積は商の単位元です。

逆向きの遷移も互いに逆です。

[主束の貼り合わせ](../../GBG/GBG1/index.md#thm-gbg1-gluing)でこれらを遷移関数とする滑らかな主束 $P$ が存在します。

$\pi(h_{ij})=g_{ij}$ なので各局所自明化で $(x,h)\mapsto(x,\pi(h))$ とする写像は重なりで一致し、$\lambda$ を定めます。

$D(h_{ij})=\ell_{ij}$ なので行列式線束は $L$ と同型です。

最後に、任意の整数類 $c\in H^2(M;\mathbb Z)$ がある線束の第一Chern類になることを確認します。良い被覆上で $c$ の交代的な整数2コサイクル $n_{ijk}$ を選びます。[開被覆に従属する滑らかな1の分割の存在](../../GEO/GEO4/index.md#thm-geo4-partition-of-unity)により $\{\varphi_k\}$ を取り

$$
\theta_{ij}(x)=\sum_k\varphi_k(x)n_{kij}
$$

と置きます。各 $\varphi_k$ の台は $U_k$ に含まれるため、$n_{kij}$ が定義されない $U_k$ の外では積を零として滑らかに延長でき、和は局所有限です。四重共通部分でのコサイクル条件により

$$
n_{kjl}-n_{kil}+n_{kij}=n_{ijl}.
$$

従って

$$
\theta_{jl}-\theta_{il}+\theta_{ij}
=\sum_k\varphi_k n_{ijl}=n_{ijl}.
$$

$\ell_{ij}=\exp(2\pi i\theta_{ij})$ は三重積が1の滑らかな遷移関数となり、[貼り合わせ定理](../../GBG/GBG1/index.md#thm-gbg1-gluing)と[結合束の構成](../../GBG/GBG4/index.md#def-gbg4-associated-bundle)から線束を作ります。その整数コサイクルは出発点の $n$ なので $c_1(L)=c$ です。これと前半の同値性を組み合わせれば整数持ち上げ条件が従います。
<!-- proof-end -->

[TOP4D3の単連結閉4次元多様体のスピン条件](../../TOP4D/TOP4D3/index.md#thm-top4d3-spin-even)では複素射影平面の $w_2$ は整数生成元 $h$ の2元係数への還元でした。

$h$ 自身が整数類なので[整数持ち上げ条件](#thm-diff4d2-lift-obstruction)で Spinᶜ構造が存在します。

一方 $w_2\ne0$ なので[スピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction)から通常のスピン構造は存在しません。

逆に標準4球面では $H^2(S^4;\mathbb Z/2)=0$ なのでスピン構造が存在し、自明な行列式線束を持つ Spinᶜ構造も存在します。

## 4. 4次元のスピノルとClifford作用

[GBG30のスピノル束の構成](../../GBG/GBG30/index.md#def-gbg30-twisted-spinor)では、接ベクトルの作用が回転に対して同変な複素表現を使いました。今回は4次元で具体的な行列を作り、位相を加えても同変性が保たれることを示します。

向き付き実4次元空間の正の正規直交基底を $e_1,\ldots,e_4$ とし、四元数の単位 $1,\mathbf i,\mathbf j,\mathbf k$ にこの順で対応させます。四元数を2次複素行列で表すため

$$
J_1=\begin{pmatrix}i&0\\0&-i\end{pmatrix},
\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
$$

$$
J_3=J_1J_2=\begin{pmatrix}0&i\\i&0\end{pmatrix}
$$

と置きます。以下、行列の右上の $*$ は共役転置（エルミート随伴）を表し、前講の微分形式に作用する Hodge星とは異なります。各 $J_j$ の共役転置は負自身、二乗は $-I_2$ です。$J_2J_1=-J_3$、$J_2J_3=J_1$、$J_3J_1=J_2$ が積から従います。実ベクトル $v=(v_1,\ldots,v_4)$ を

$$
A(v)=v_1 I_2+v_2J_1+v_3J_2+v_4J_3
$$

と表します。

$A(v)^*A(v)=|v|^2I_2$ であり、$\det A(v)=\sum_a v_a^2$ です。

実際、$B=v_2J_1+v_3J_2+v_4J_3$ と置くと $B^*=-B$ です。異なる $J_j,J_k$ の交差項は $J_jJ_k+J_kJ_j=0$ によって相殺され、

$$
B^2=-(v_2^2+v_3^2+v_4^2)I_2,
$$

$$
A(v)^*A(v)=(v_1I_2-B)(v_1I_2+B)=v_1^2I_2-B^2.
$$

積の順序を逆にしても同じ式です。

具体的に $A(v)$ の対角成分は $v_1\pm iv_2$、上右は $v_3+iv_4$、下左は $-v_3+iv_4$ です。

従って行列式は $(v_1^2+v_2^2)-(-v_3^2-v_4^2)=|v|^2$ です。

$SU(2)$ は行列式1の2次複素ユニタリ行列の群です。上の二条件から $|v|=1$ の四元数に対応する行列は $SU(2)$ に属します。

逆に $SU(2)$ の行列は第一列が単位ベクトルで、第二列は直交性と行列式1から決まり、この形になります。

4次元スピン群の標準的な模型は $SU(2)\times SU(2)$ で、枠の回転は

$$
A(\rho(a,b)v)=aA(v)b^{-1}
$$

で与えられます。

右辺は四元数の積を表す形を保ち、行列式の積保存性と $\det a=\det b=1$ から $\det A(\rho(a,b)v)=\det A(v)=|v|^2$ となり、長さを保ちます。

単位四元数の空間 $S^3$ は連結なので向きも保ちます。

核では $v=e_1$ を入れて $a=b$、残りの3基底を入れて $a$ は全 $J_j$ と可換です。

$J_1$ と可換なら対角行列、$J_2$ と可換なら二つの対角成分が同じなので $a=\pm I_2$。

核は二元です。

両側の群の次元は6です。回転準同型の単位元での微分の核を直接確認します。$SU(2)$ の単位元から出る曲線 $(a(t),b(t))$ の速度を $X=a'(0)$、$Y=b'(0)$ とします。プライムは時間 $t$ による微分です。例えば $a(t)=I_2+tX+o(t)$（$o(t)$ は各成分を $t$ で割ると零に近づく剰余）をユニタリ条件に入れると

$$
a(t)^*a(t)=I_2+t(X^*+X)+o(t)=I_2
$$

なので $X^*+X=0$ です。2次行列の行列式を成分で展開すると

$$
\det a(t)=1+t(X_{11}+X_{22})+o(t)=1
$$

なので跡 $\operatorname{tr}X=X_{11}+X_{22}=0$ です。$b(t)$ についても同じ2式に $Y$ を代入して $Y^*+Y=0$、$\operatorname{tr}Y=0$ を得ます。$b(t)b(t)^{-1}=I_2$ の微分から逆行列の速度は $-Y$ です。固定した $v$ に対して積の微分を取ると

$$
\left.\frac{d}{dt}\bigl(a(t)A(v)b(t)^{-1}\bigr)\right|_{t=0}
=XA(v)-A(v)Y.
$$

全ての $v$ で零なら、$v=e_1$ から $X=Y$、残りの基底から $X$ が全 $J_j$ と可換だと分かります。従って $X$ はスカラー行列で、跡零条件から $X=Y=0$ です。微分は単射で、同次元なので同型です。

[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function)により像は開部分群であり、$SO(4)$ の連結性から全射です。

この模型は単位四元数二つの積で単連結なのでスピン二重被覆を与えます。

スピノルのファイバーを $\Delta=\mathbb C^2\oplus\mathbb C^2$ とし、二つの成分を $\Delta^+,\Delta^-$ と書きます。Spinᶜ群の元 $[(a,b),z]$ をそれぞれ $za,zb$ として作用させます。

<a id="prop-diff4d2-half-spin-reps"></a>

<!-- formal-statement-start -->
> **命題（Spinᶜ半スピン表現と行列式）**  
> 上の4次元スピン群の模型において

$$
r_+([(a,b),z])=za,\qquad
r_-([(a,b),z])=zb
$$

> は well-defined な2次元複素ユニタリ表現であり、両方の行列式は行列式指標 $D$ に等しい。
<!-- formal-statement-end -->

### 証明の見取り図

二つの代表が同じ作用を与えることを確認し、位相を2次行列に掛けたときの行列式を計算します。

<!-- proof-start -->
### 証明

代表を $(-a,-b,-z)$ に変えると $(-z)(-a)=za$、$(-z)(-b)=zb$ なので値は同じです。$z$ はスカラーなので積と可換し、表現の積保存性が従います。$|z|=1$、$a,b$ がユニタリなので作用は内積を保ちます。また

$$
\det(za)=z^2\det a=z^2=D([(a,b),z]).
$$

$b$ でも $\det b=1$ から同じ等式を得ます。
<!-- proof-end -->

この表現から二つの複素階数2の束が生まれます。

<a id="def-diff4d2-spinor-bundles"></a>

<!-- formal-statement-start -->
> **定義（Spinᶜ半スピノル束）**  
> Spinᶜ構造 $P$ と上の二つの表現から結合ベクトル束

$$
W^+=P\times_{r_+}\mathbb C^2,\quad
W^-=P\times_{r_-}\mathbb C^2,\quad W=W^+\oplus W^-
$$

> を構成する。各半スピノル束の行列式線束は $\det W^\pm=\Lambda^2_{\mathbb C}W^\pm$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d2-spinor-bundles -->
**定義の確認**。

Euclid4空間の自明な $P$ で $[(x,h),u]\mapsto(x,r_\pm(h)u)$ とすれば $W^\pm=\mathbb R^4\times\mathbb C^2$ です。

結合束の同一視を保ち、逆は $(x,u)\mapsto[(x,1),u]$。

標準複素基底二つの外積は行列式線の基底になります。

局所枠を $h=[(I_2,I_2),i]$ で変えると半スピン表現は $iI_2$、その二つの基底の外積は $i^2=-1$ 倍され、$D(h)=-1$ と一致します。
<!-- definition-example-end -->

一般の $P$ でも遷移行列が $r_\pm(h_{ij})$ なら、その最高外積への作用は行列式倍です。

[半スピン表現と行列式](#prop-diff4d2-half-spin-reps)により行列式線の遷移関数は $D(h_{ij})$ なので $\det W^\pm\simeq L$ です。

接ベクトルを作用素にするには、$A(v)$ で負側から正側へ、$-A(v)^*$ で正側から負側へ写す行列を使います。正定値の規約では Clifford 関係の右辺に負号が現れます。

<a id="def-diff4d2-clifford-action"></a>

<!-- formal-statement-start -->
> **定義（SpinᶜスピノルへのClifford作用）**  
> 正の正規直交枠で表した実ベクトル $v$ に対して複素4次行列

$$
c(v)=\begin{pmatrix}0&A(v)\\-A(v)^*&0\end{pmatrix}
$$

> を作用させる。ここで $*$ は行列のエルミート随伴である。この作用は枠を変えても整合し、$TM\otimes_{\mathbb R}W\to W$ を定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d2-clifford-action -->
**定義の確認**。

標準枠で $v=e_1$ とすると $A(e_1)=I_2$。

作用は $(u,w)\mapsto(w,-u)$ です。

二回作用させると $(-u,-w)$、随伴は負自身です。

位相 $z=i$ の枠変更では両成分を同じ $i$ 倍にするため、この作用と可換します。

例えば $a=J_1,b=I_2$ の回転では $A(\rho(a,b)e_1)=J_1$ になり、$c(e_1)$ を $\operatorname{diag}(J_1,I_2)$ で共役しても上右・下左ブロックがともに $J_1$ となります。
<!-- definition-example-end -->

<a id="prop-diff4d2-clifford-relations"></a>

<!-- formal-statement-start -->
> **命題（Clifford作用の関係と枠独立性）**  
> 上の作用について、任意の実接ベクトル $v,w$ に対し

$$
c(v)c(w)+c(w)c(v)=-2g(v,w)I_4,
$$

$$
c(v)^*=-c(v).
$$

> また Spinᶜ群の表現 $r=r_+\oplus r_-$ に対して

$$
r(h)c(v)r(h)^{-1}=c(\pi(h)v)
$$

> が成り立つ。従って作用は大域的に定まり、$W^+$ と $W^-$ を交換する。
<!-- formal-statement-end -->

### 証明の見取り図

まず同じベクトルを二回作用させます。次に二乗の式を和のベクトルへ適用して反交換関係を得ます。枠変更の同変性は上右・下左のブロックごとに確かめます。

<!-- proof-start -->
### 証明

$A(v)^*A(v)=A(v)A(v)^*=|v|^2I_2$ をブロック積に代入すると

$$
c(v)^2=\begin{pmatrix}-A(v)A(v)^*&0\\0&-A(v)^*A(v)\end{pmatrix}
=-|v|^2I_4.
$$

実線形性を使い $c(v+w)^2-c(v)^2-c(w)^2$ を展開すると左辺は反交換子になり、右辺は $-(|v+w|^2-|v|^2-|w|^2)I_4=-2g(v,w)I_4$ です。随伴の式はブロックの共役転置から従います。

$h=[(a,b),z]$ とすると $r(h)=\operatorname{diag}(za,zb)$ です。共役の上右ブロックは

$$
(za)A(v)(zb)^{-1}=aA(v)b^{-1},
$$

下左ブロックは

$$
-(zb)A(v)^*(za)^{-1}=-bA(v)^*a^{-1}.
$$

ユニタリ性より後者は前者の負の随伴です。

上右は $A(\pi(h)v)$ なので同変性が成立します。

局所枠を $h$ で変更すると、ベクトル座標は $\pi(h)^{-1}$、スピノル座標は $r(h)^{-1}$ で変換されます。

同変性で作用後の座標も $r(h)^{-1}$ で変換されるので、局所作用が貼り合わさります。

対角ブロックが零であることから二成分は交換されます。
<!-- proof-end -->

## 5. 自己双対2形式が作用する側

前講の[自己双対直交分解](../DIFF4D1/index.md#prop-diff4d1-splitting)を今度はスピノル上の作用として見ます。

計量で余接ベクトル $e^a$ を接ベクトル $e_a$ と対応させ、$a<b$ に対し $c(e^{ab})=c(e_a)c(e_b)$ とします。

一般の2形式には実線形に拡張します。

この作用は $c(v)c(w)-c(w)c(v)$ の半分を外積 $v^\flat\wedge w^\flat$（$v^\flat=g(v,\cdot)$ は計量で対応させた余接ベクトル）に対応させるものなので、外積の交代性と同変性に整合します。

<a id="prop-diff4d2-dual-action"></a>

<!-- formal-statement-start -->
> **命題（自己双対2形式と半スピノル）**  
> 正の正規直交枠と上の Clifford 作用の規約では、自己双対2形式は $W^-$ 上で零、反自己双対2形式は $W^+$ 上で零として作用する。自己双対2形式の $W^+$ 上の作用は跡零反自己共役行列全体への実線形同型である。
<!-- formal-statement-end -->

### 証明の見取り図

前講で得た3組の正負基底を行列の積へ変換します。各組では二つのブロックのうち片方が打ち消し合います。

<!-- proof-start -->
### 証明

$c_a=c(e_a)$ と略記します。$c_1$ の上右は $I_2$、下左は $-I_2$。$c_2,c_3,c_4$ の両方の非対角ブロックはそれぞれ $J_1,J_2,J_3$ です。ブロック積を取ると

| 2形式 | $W^+$ 上の作用 | $W^-$ 上の作用 |
| --- | --- | --- |
| $e^{12}$ | $J_1$ | $-J_1$ |
| $e^{34}$ | $J_1$ | $J_1$ |
| $e^{13}$ | $J_2$ | $-J_2$ |
| $e^{24}$ | $-J_2$ | $-J_2$ |
| $e^{14}$ | $J_3$ | $-J_3$ |
| $e^{23}$ | $J_3$ | $J_3$ |

例えば $c_2c_4$ の両対角ブロックは $J_1J_3=-J_2$ です。前講の[正規直交基底](../DIFF4D1/index.md#prop-diff4d1-splitting) $u_j^\pm$ に代入すると

$$
c(u_j^+)=\operatorname{diag}(\sqrt2 J_j,0),\qquad
c(u_j^-)=\operatorname{diag}(0,-\sqrt2 J_j).
$$

従って両方の零作用の主張が成立します。

各 $J_j$ は跡零反自己共役であり、実係数の線形結合の零条件は対角成分で第一係数が零、非対角成分の実部・虚部で第二・第三係数が零となります。

任意の跡零反自己共役2次行列は対角成分が $(it,-it)$、上右が $u+iv$、下左が $-u+iv$ の形なので $tJ_1+uJ_2+vJ_3$ です。

よって正側の作用は実線形同型です。

[Clifford作用の枠独立性](#prop-diff4d2-clifford-relations)からこの計算は枠に依存しません。
<!-- proof-end -->

これにより正の2形式と正のスピノルの間に具体的な対応ができました。次講では接続とこの作用を組み合わせてDirac作用素を作ります。

## 6. 演習

<a id="ex-diff4d2-a1"></a>

### DIFF4D2-A1 商群の二つの核

- Level: A

$h=[-1,i]$ の $\pi(h),D(h),h^2$ を求め、$(\pi,D)$ の核に入るか判定してください。

<!-- solution-start -->
[Spinᶜ群の射影と積](#def-diff4d2-spinc-group)に従うと $\rho(-1)=I_4$ なので $\pi(h)=I_4$。$D(h)=i^2=-1$。積の定義から $h^2=[1,-1]$ です。$D(h)\ne1$ なので[二重被覆の核](#prop-diff4d2-double-cover)には入りませんが、$\pi$ 単独の核には入ります。
<!-- solution-end -->

<a id="ex-diff4d2-a2"></a>

### DIFF4D2-A2 行列式と位相

- Level: A

$a=\operatorname{diag}(i,-i)$、$b=I_2$、$z=e^{i\pi/3}$ の半スピン表現の行列式を二つとも計算してください。

<!-- solution-start -->
$a^*a=I_2$、$\det a=i(-i)=1$、$b$ も $SU(2)$ の元です。[半スピン表現](#prop-diff4d2-half-spin-reps)による正側の行列は $\operatorname{diag}(iz,-iz)$ で行列式は $(iz)(-iz)=z^2$。負側は $zI_2$ で行列式は $z^2$。どちらも $e^{2\pi i/3}$ で、行列式指標と一致します。
<!-- solution-end -->

<a id="ex-diff4d2-a3"></a>

### DIFF4D2-A3 平方根の符号

- Level: A

三重共通部分で $\theta_{ij}=1/4$、$\theta_{jk}=1/4$、$\theta_{ki}=1/2$ とする。位相の遷移関数とその平方根の三重積を計算し、スピン側の三重積が $-1$ の場合に商群の遷移条件を確認してください。

<!-- solution-start -->
位相の和は1なので $\ell_{ij}\ell_{jk}\ell_{ki}=\exp(2\pi i)=1$。平方根の三重積は $\exp(\pi i)=-1$ です。スピン側も $-1$ なので組の積は $[-1,-1]=[1,1]$ となり、商群で遷移条件を満たします。
<!-- solution-end -->

<a id="ex-diff4d2-a4"></a>

### DIFF4D2-A4 非零ベクトルの逆作用

- Level: A

Euclid4空間で $v=2e_1+e_2$ とする。$c(v)$ が可逆であることを示し、逆作用を求めてください。

<!-- solution-start -->
$|v|^2=4+1=5$ です。[Clifford作用の関係](#prop-diff4d2-clifford-relations)に $w=v$ を入れると $2c(v)^2=-10I_4$。従って $c(v)^2=-5I_4$ です。

$$
c(v)^{-1}=-\tfrac15c(v).
$$

実際、左右どちらから掛けても $-c(v)^2/5=I_4$ になります。
<!-- solution-end -->

<a id="ex-diff4d2-b1"></a>

### DIFF4D2-B1 局所持ち上げの修正

- Level: B

ある三重共通部分でスピン側の符号の指数が $a_{ijk}=0$、行列式線束側の整数コサイクルが $n_{ijk}=3$ とする。$s_{ij}$ の符号のみ反転するとき、商群の三重積がどう変わるか計算してください。また、この局所計算だけで大域的存在が証明できない理由を述べてください。

<!-- solution-start -->
修正前はスピン側が $1$、平方根側が $(-1)^3=-1$ なので積は $[1,-1]\ne1$ です。$s_{ij}$ を $-s_{ij}$ とすれば中心の符号によってスピン側の積が $-1$ に変わります。平方根側は変わらず、積は $[-1,-1]=1$ です。

ただし同じ辺 $ij$ は別の三重共通部分にも現れます。その符号修正が全ての三重共通部分で同時に成功するには、一つの1コチェインの余境界が二つの2コサイクルの差になる必要があります。[整数持ち上げ条件](#thm-diff4d2-lift-obstruction)の類の一致はまさにこの大域条件です。
<!-- solution-end -->

<a id="ex-diff4d2-b2"></a>

### DIFF4D2-B2 複素射影平面で許される行列式

- Level: B

標準の複素向きの $\mathbb{CP}^2$ で $H^2(M;\mathbb Z)=\mathbb Z h$、$w_2(TM)=h\bmod 2\ne0$ とする。整数 $k$ に対し、$c_1(L)=kh$ の線束を行列式線束に持つ Spinᶜ構造が存在する条件を求めてください。

<!-- solution-start -->
[整数持ち上げ条件](#thm-diff4d2-lift-obstruction)により $kh\bmod2=h\bmod2$ が必要十分です。$h\bmod2$ は非零で位数2なので、$(k-1)(h\bmod2)=0$ と同値です。従って $k$ は奇数であることが必要十分です。

特に $k=0$ は許されず $k=1,-1,3$ は許されます。通常のスピン構造が存在しないことと矛盾しません。Spinᶜでは線束側がスピン側の符号の障害を補っています。
<!-- solution-end -->

<a id="ex-diff4d2-b3"></a>

### DIFF4D2-B3 2形式の作用の符号

- Level: B

正規直交枠で $\alpha=e^{13}-e^{24}$、$\beta=e^{13}+e^{24}$ とする。各形式の星の固有値と、$W^\pm$ 上の Clifford 作用を計算してください。

<!-- solution-start -->
前講の[2形式の自己双対直交分解](../DIFF4D1/index.md#prop-diff4d1-splitting)の基底計算により $*e^{13}=-e^{24}$、$*e^{24}=-e^{13}$ なので $*\alpha=\alpha$、$*\beta=-\beta$ です。

[2形式のClifford作用](#prop-diff4d2-dual-action)のブロック計算で $c_1c_3$ の上側は $J_2$、下側は $-J_2$。$c_2c_4$ は両側で $J_1J_3=-J_2$。従って差と和を計算すると

$$
c(\alpha)=\operatorname{diag}(2J_2,0),\qquad
c(\beta)=\operatorname{diag}(0,-2J_2).
$$

自己双対側は正の半スピノルだけに作用し、反自己双対側は負の半スピノルだけに作用します。
<!-- solution-end -->

<a id="ex-diff4d2-c1"></a>

### DIFF4D2-C1 線束による捩りと持ち上げ

- Level: C

Spinᶜ構造の遷移関数を $h_{ij}$、行列式線束を $L$ とする。別の複素線束 $E$ の単位遷移関数を $t_{ij}$ とし、$\widehat h_{ij}=h_{ij}[1,t_{ij}]$ と置きます。

新しい Spinᶜ構造が得られることを示し、半スピノル束、行列式線束、第一Chern類がどう変化するか求めてください。

<!-- solution-start -->
$[1,t_{ij}]$ は商群の中心にあります。三重共通部分で積を計算すると

$$
\widehat h_{ij}\widehat h_{jk}\widehat h_{ki}
=h_{ij}h_{jk}h_{ki}[1,t_{ij}t_{jk}t_{ki}]=1.
$$

従って[主束の貼り合わせ](../../GBG/GBG1/index.md#thm-gbg1-gluing)が適用できます。$\pi([1,t_{ij}])=I_4$ なので枠の遷移関数は変化せず、新しい束から枠束への写像を定められます。

[半スピン表現](#prop-diff4d2-half-spin-reps)では $r_\pm([1,t_{ij}])=t_{ij}I_2$ なので、新しい遷移行列は $r_\pm(h_{ij})t_{ij}$。これはテンソル積 $W^\pm\otimes E$ の遷移行列です。従って $\widehat W^\pm\simeq W^\pm\otimes E$ です。

行列式指標では $D([1,t_{ij}])=t_{ij}^2$ なので $\widehat L\simeq L\otimes E^{\otimes2}$。$L,E$ の局所位相を $\theta_{ij},\phi_{ij}$ とすると新しい線束の位相は $\theta_{ij}+2\phi_{ij}$ です。三重和を取ると整数コサイクルは $n^L_{ijk}+2n^E_{ijk}$ になります。

$$
c_1(\widehat L)=c_1(L)+2c_1(E).
$$

[整数持ち上げ条件](#thm-diff4d2-lift-obstruction)と照合すると、2を法とすれば $c_1(\widehat L)\bmod 2=c_1(L)\bmod 2=w_2(TM)$ です。局所貼り合わせと大域的持ち上げ条件が一致していることを確認できました。
<!-- solution-end -->

## 7. 次の問い

Spinᶜ構造を用意すれば、半スピノル束とその行列式線束、接ベクトルの Clifford 作用を同時に扱えます。次講では行列式線束の接続から半スピノル束の微分を作り、Dirac作用素の主記号と曲率の関係を調べます。
