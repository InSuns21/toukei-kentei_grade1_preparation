# RHP36 局所CM jetの利得と鋭い証人

## 1. 局所下界と証人は別の問いである

[RHP9の局所消失とジェット付値](../RHP9/index.md#thm-rhp9-local-vanishing)では、指数部を整係数化する方向を選び、微分値の付値を下から抑えた。[RHP12の鎖の利得](../RHP12/index.md#thm-rhp12-chain-gain)では、そのような下界を合成に運ぶ。しかし、行列式の反対側の評価では、付値が小さい係数を実際に一つ見つける必要がある。

全入力に対して $v(a)\ge L$ を証明しても、ある入力に対して $v(a)\le U$ となることは従わない。例えば零写像は任意の有限下界を満たすが、有限付値の証人を持たない。本講では、二つの評価を同じ局所モデルで計算し、その後、整数格子の分岐写像へ接続する。

## 2. CM局所座標の尺度

奇素数 $p$ を固定し、[p進付値](../../ANF/ANF9/index.md#def-anf9-p-adic-valuation) を延長した標数0の非Archimedes付値体 $C$ を取る。付値を $v(p)=1$ に規格化し、必要な根を含む代数拡大へ移ってよい。[数体の局所体の付値の性質](../../ANF/ANF9/index.md#prop-anf9-number-field-completion) と同じく、積では付値を足し、和では最小値以上となる。$v(0)=+\infty$ とし、付値環 $\mathcal O=\{a:v(a)\ge0\}$、その極大イデアル $\mathfrak m=\{a:v(a)>0\}$ を用いる。非零の $a$ について $v(a^{-1})=-v(a)$ だから、逆元も $\mathcal O$ に入る単元の条件は $v(a)=0$ である。

以下の形式級数では収束を要求せず、各次数の有限計算を行う。$\mathcal O[[z]]$ は全係数が $\mathcal O$ に入る級数環、$[z^n]H$ は級数 $H$ の $n$ 次係数とする。法 $a\mathcal O$ の合同は差が $a\mathcal O$ に属すること、級数では各係数がそのイデアルに属することをいう。非零の $a$ に対し $u/a\in\mathcal O$ と $v(u)\ge v(a)$ は同値である。

1以外の平方因子を持たない正整数 $d$ に対し、虚二次体 $K=\mathbb Q(\sqrt{-d})$ は [CM数体](../RHP6/index.md#def-rhp6-cm-field) である。素数 $p$ の分解とは整数環での素イデアルへの分解を指す。[完全分裂・惰性・分岐](../../ANF/ANF4/index.md#def-anf4-splitting-types) と [分岐指数と剰余次数](../../ANF/ANF4/index.md#def-anf4-ramification-residue) により、二次体では、惰性なら一つの素点で剰余次数（剰余体の拡大次数）2、分岐なら一つの素点で剰余次数1となる。ここでは分岐を奇素数 $p=d$ の場合に限定する。このとき $\pi=\sqrt{-d}$ は $\pi^2=-p$ を満たす。分解する素数では二つの素点が現れ、以下の非分解モデルをそのまま使用しない。剰余体の元の個数を $q$ とし、指数部の最初の対象次数を $i_0$ とする。

局所座標の変数を $\varpi$ 倍して縮めるとき、各次数の係数の付値は次数に $v(\varpi)$ を掛けた分だけ増える。[惰性素数の局所尺度と利得](../RHP9/index.md#def-rhp9-local-scale) を分岐にも広げるため、次のように尺度を選ぶ。

<a id="def-rhp36-scales"></a>

<!-- formal-statement-start -->
> **定義（非分解CMの局所尺度）**
>
> 奇素数 $p$ が惰性、または $p=d$ が分岐する上記の設定で、次のパラメータを取る。
$$
(\pi,q,i_0)=
\begin{cases}
(p,p^2,p+1)&\text{惰性},\\
(\sqrt{-d},p,2)&\text{分岐}.
\end{cases}
$$
> 単元（付値0の元）$b_1\in\mathcal O^\times$ に対し $\varpi^{q-1}=-\pi/b_1$ とし、尺度・利得・指数係数を
$$
\rho=v(\varpi)=\frac{v(\pi)}{q-1},
\qquad \gamma=\frac1{p-1}-\rho,
\qquad s=\frac{\varpi^{p+1}}p
$$
> とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp36-scales -->
**定義の確認**

$p=5$ とする。例えば $K=\mathbb Q(\sqrt{-7})$ では [二次体の素数分解](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) により、判別式 $-7\equiv3\pmod5$ は平方でないので惰性である。$(\pi,q,i_0)=(5,25,6)$、$b_1=1$ と選ぶ。$v(b_1)=0$ であり、$\varpi^{24}=-5$ の根を含む拡大では $24v(\varpi)=1$ となる。従って
$$
\rho=\frac1{24},\qquad
\gamma=\frac14-\frac1{24}=\frac5{24},\qquad
v(s)=\frac6{24}-1=-\frac34.
$$
分岐モデルでは $K=\mathbb Q(\sqrt{-5})$ とする。判別式は $-20$ で5が割るので、同じ [二次体の素数分解](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) により5は分岐する。$(\pi,q,i_0)=(\sqrt{-5},5,2)$、$b_1=1$ とする。$\pi^2=-5$ より $2v(\pi)=1$、$\varpi^4=-\pi$ より $4v(\varpi)=1/2$ となる。従って
$$
\rho=\frac18,\qquad
\gamma=\frac14-\frac18=\frac18,\qquad
v(s)=\frac68-1=-\frac14.
$$
両方とも単元と根の条件を満たし、$v(s\pi)=v(s)+v(\pi)=1/4$ である。
<!-- definition-example-end -->

惰性の場合は [RHP9の局所尺度](../RHP9/index.md#def-rhp9-local-scale) に一致する。一般に惰性では $(p+1)/(p^2-1)=1/(p-1)$、分岐では $(p+1)/(2(p-1))-1+1/2=1/(p-1)$ だから
$$
v(s\pi)=\frac1{p-1}.
$$
さらに惰性では $\gamma=p/(p^2-1)=p^{-1}/(1-p^{-2})$、分岐では $\gamma=1/(2(p-1))=p^{-1}/(2(1-p^{-1}))$ である。公比の絶対値は1未満なので実数の幾何級数として展開できる。
$$
\gamma=
\begin{cases}
\sum_{e>0,\ e\ {\rm odd}}p^{-e}&\text{惰性},\\
\frac12\sum_{e>0}p^{-e}&\text{分岐}.
\end{cases}
$$

ここで $\mathcal O/\pi\mathcal O$ は標数 $p$ である。一般に体とは限らない。例えば分岐した拡大で $0<v(a)<v(\pi)$ なら、$a$ は $\mathfrak m$ に属しても $\pi\mathcal O$ には属さない。指数を整係数化するには後者の合同が必要である。

## 3. Frobenius型の局所座標

[CMシグマ関数の局所構成](../RHP9/index.md#def-rhp9-reduced-sigma) と同じく、複素乗法を持つ楕円曲線の原点近傍を形式変数 $z$ で表す。$T(z)=z+\cdots$ は定数項0、一次係数1の局所パラメータ（原点近傍の形式座標）であり、$T(\pi z)$ は $\pi$ 倍作用を表す。ここでは [形式座標の拡大と整係数化](../RHP9/index.md#thm-rhp9-scaled-parameter) の惰性の場合を含む次の表示が入力として与えられているとする。
$$
T(\pi z)=\pi T(z)+b_1T(z)^q+
\sum_{j\ge2}b_jT(z)^{1+j(q-1)},
\qquad b_j\in\mathcal O.
$$
この表示の存在自体はCM形式群についての入力である。ここから尺度変更後の級数を導く。

<a id="prop-rhp36-coordinate"></a>

<!-- formal-statement-start -->
> **命題（尺度変更後のFrobenius級数）**
>
> 上のCM局所パラメータの仮定と[非分解CMの局所尺度](#def-rhp36-scales)の下で、$Y(z)=T(\varpi z)/\varpi$ は整係数であり、
$$
Y(z)\equiv\sum_{j\ge0}z^{q^j}\pmod{\pi\mathcal O[[z]]}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

第2項を $-Y^q$ に規格化すると、それ以降の項は $\pi$ で割り切れる。係数を次数順に解く。

<!-- proof-start -->
### 証明

元の式に $\varpi z$ を代入し、$\pi\varpi$ で割る。第2項の係数は $b_1\varpi^{q-1}/\pi=-1$、第 $j$ 項の係数は
$$
b_j\varpi^{j(q-1)}/\pi
=b_j(-1/b_1)^j\pi^{j-1}\in\pi\mathcal O
\quad(j\ge2).
$$
したがって
$$
\pi^{-1}Y(\pi z)=Y(z)-Y(z)^q+\pi E(Y(z))
$$
であり、$E\in z^2\mathcal O[[z]]$ である。$Y=z+\sum_{n\ge2}y_nz^n$ とすると、次数 $n$ で
$$
(1-\pi^{n-1})y_n=[z^n](Y^q-\pi E(Y)).
$$
右辺は次数 $n$ 未満の係数のみで決まり、左辺の乗数は単元である。帰納法で全係数が整係数となる。

左辺の級数 $\pi^{-1}Y(\pi z)=z+\sum_{n\ge2}\pi^{n-1}y_nz^n$ は法 $\pi$ で $z$ に等しい。$p\in\pi\mathcal O$ なので商環は標数 $p$ である。二項係数 $\binom pj$（$0<j<p$）が $p$ の倍数であるため、$p$ 乗写像は加法的となる。$q=p$ または $p^2$ についても同じことが成り立つ。この冪写像をFrobenius冪と呼ぶ。

$S(z)=\sum_{j\ge0}z^{q^j}$ と置くと、法 $\pi$ で $S^q=\sum_{j\ge1}z^{q^j}$ なので $S-S^q=z$ となる。$Y-Y^q=z$ の定数項0の解は次数ごとに一意である。実際、$[z^n]Y^q$ は $Y$ の次数 $n$ 未満の係数のみで決まる。
<!-- proof-end -->

次に、規格化したtheta関数の指数部を取り出す。$g(z)=-\log\theta(z)$、$\theta(0)=1$ とする。次のCM合同を入力とする。

- $qg(z)-g(\pi z)\in\pi\mathcal O[[T]]$。
- $\zeta^{q-1}=1$ に対して $\exp(\zeta^{-(p+1)}g(\zeta z)-g(z))\in\mathcal O[[T]]$。
- $T$ の非零次数は $1\bmod(q-1)$ である。

[Frobenius合同から奇数シフトへ](../RHP9/index.md#thm-rhp9-odd-support) の根の平均を使う。$g$ は定数項0の偶級数と仮定し、$N=q-1$ と置く。$C$ に全ての $N$ 乗根を含め、次の次数射影を定める。
$$
g^\flat(z)=\frac1N\sum_{\zeta^N=1}\zeta^{-(p+1)}g(\zeta z).
$$
$z^n$ の係数に掛かる平均は $n\equiv p+1\pmod N$ のとき1、それ以外は0である。これは原始 $N$ 乗根の幾何級数の和による。分岐では最初の正次数は2である（$p=3$ の場合も定数項0を用いる）。

指数を足して積に変えると
$$
\exp(N(g^\flat-g))
=\prod_{\zeta^N=1}\exp(\zeta^{-(p+1)}g(\zeta z)-g(z)).
$$
右辺の各因子は仮定より定数項1の $\mathcal O[[T]]$ の元である。

定数項1の級数の $N$ 乗根を $1+\sum_{k\ge1}a_kT^k$ とすると、第 $k$ 次係数は $Na_k$ と低次数係数の整係数多項式の和である。$v(N)=0$ なので順に割って求められ、根は整係数となる。$\exp(g^\flat-g)$ は定数項1のその根であり、$T(\varpi z)=\varpi Y(z)$ への代入も整係数性を保つ。したがって $\Xi=-g^\flat(\varpi z)/s$ と置けば
$$
\theta(\varpi z)=W(z)\exp(s\Xi(z)),\qquad
W\in1+z\mathcal O[[z]].
$$
最初のCM合同を同じ次数類へ射影する。$T(\zeta z)=\zeta T(z)$ なので $T$ の次数についても同じ射影となる。定数項0を使うと、該当成分は $\pi(aT^{i_0}+T^{i_0+q-1}H(T))$ と書ける。ここで $a\in\mathcal O$、$H\in\mathcal O[[T]]$ とする。$\varpi z$ で評価し $-qs$ で割れば
$$
\Xi(z)-q^{-1}\Xi(\pi z)
=A\left(aY(z)^{i_0}+\varpi^{q-1}Y(z)^{i_0+q-1}H(\varpi Y(z))\right),
$$
ただし $A=-\pi\varpi^{i_0}/(qs)$ である。惰性では $A=-1$、分岐では $\varpi^{p-1}=-\pi/b_1$ より $A=-\pi/\varpi^{p-1}=b_1$ となり、どちらも単元である。後続項は $\varpi^{q-1}\in\pi\mathcal O$ を含む。従って $\lambda=Aa\in\mathcal O$ として
$$
(1-\pi^n/q)[z^n]\Xi
\equiv\lambda[z^n]Y^{i_0}\pmod{\pi\mathcal O}.
$$
この合同の右辺は、還元前の等式でも整係数である。惰性では対象次数 $n\ge p+1$ について $v(\pi^n/q)=n-2\ge1$。分岐では対象次数 $n>2$ は $n\ge 2+(p-1)$ であり、$v(\pi^n/q)=n/2-1\ge1/2$ となる。どちらも $1-\pi^n/q$ は単元で法 $\pi$ で1である。分岐の $n=2$ だけは $\pi^2=-p$ より乗数が2で、これも単元である。従って各係数は整係数となる。$[z^2]Y^2=1$ だから分岐の場合はその係数だけ $\lambda$ を $\lambda/2$ に置き換えて、
$$
\Xi\equiv
\begin{cases}
\lambda Y^{p+1}&\text{惰性},\\
\lambda(Y^2-z^2/2)&\text{分岐}
\end{cases}
\pmod\pi.
$$
ここに[尺度変更後のFrobenius級数](#prop-rhp36-coordinate)を代入する。惰性では $Y^pY$ を展開すると指数は $p^{2a+1}+p^{2b}$（$a,b\ge0$）となる。小さい方の冪指数を $j=\min(2a+1,2b)$、差を $e=|2a+1-2b|$ と置くと、$e$ は正の奇数であり、単項式は次の形になる。

$$
(z^{p^e}z)^{p^j}\qquad(e>0\text{ は奇数}).
$$

分岐では $Y^2$ に同一指数の積もあるため $e=0$ が現れ、特に次数2の係数は $\lambda/2$ である。

## 4. 全入力に対する下界

実際のtheta核では複数のCM座標を組み合わせる。ここでは有限個の埋め込みラベル $\tau$ と座標 $a$ に対して、Frobeniusで対応するラベルを $\tau_e$ と書き、
$$
\Gamma_e(z)=\sum_{\tau,a}z_{\tau a}^{p^e}z_{\tau_e a}
$$
を考える。核の指数部が法 $\pi$ でこれらのFrobenius冪の整係数和になることが、前節の一変数表示を多変数へ運ぶ際の要点である。

ここで局所フレームとは核の座標を与える整係数の方向の組である。惰性での共役とFrobeniusの対応は [二次体のFrobeniusと冪の偶奇](../RHP6/index.md#prop-rhp6-frobenius-parity) で扱った補助体の場合と同様、剰余次数2であるため、剰余体上の $p$ 乗写像が位数2で複素共役に対応する。分岐ではその非分岐の自己同型の結果を流用せず、剰余体上の冪とラベルの対応を別の入力とする。具体的には局所フレームとその分解恒等式も入力となる。例えば線形形式 $L_j(z)$ と係数 $m_j$ のフレーム恒等式が

$$
\sum_j m_j L_j(z)^{p^e}L_j(z)\equiv\Gamma_e(z)\pmod\pi
$$

なら、その合同を各Frobenius冪へ代入できる。法 $\pi$ の誤差は $s$ を掛けても指数級数を整係数に保つことを次で示す。

[形式的Taylorジェット](../RHP7/index.md#def-rhp7-jet) の記法を先に固定する。$w=(w_1,\ldots,w_r)$、$\alpha=(\alpha_1,\ldots,\alpha_r)$ は非負整数の多重指数とし、$|\alpha|=\sum_i\alpha_i$、$w^\alpha=\prod_iw_i^{\alpha_i}$、$\alpha!=\prod_i\alpha_i!$ とする。$\partial_{w_i}$ は他の変数を固定した形式的偏微分、$\partial^\alpha=\prod_i\partial_{w_i}^{\alpha_i}$ とする。原点での値は定数項を意味し、$\partial^\alpha f(0)=\alpha![w^\alpha]f$ である。$B$ は $n$ 行 $r$ 列の整係数行列で、$z_j=\sum_i B_{ji}w_i$ と代入する。$s_p(t)$ は非負整数 $t$ の $p$ 進表示の桁の和（$s_p(0)=0$）である。

<a id="thm-rhp36-lower"></a>

<!-- formal-statement-start -->
> **定理（有限次数の局所ジェット下界）**
>
> [非分解CMの局所尺度](#def-rhp36-scales)を取る。標数0の $C$ 上の $n$ 変数形式級数 $f$ が
$$
f(\varpi z)=W(z)\exp(s\Omega(z))
$$
> と書け、$W,\Omega$ は整係数、$\Omega(0)=0$ とする。整係数線形代入 $z=Bw$（$w$ は $r$ 変数）に対し、$\Omega(Bw)$ の総次数 $1,\ldots,D$ の全係数が $\pi\mathcal O$ に属すると仮定する。$|\alpha|\le D$ なら
$$
v\left(\left.\partial^\alpha f(Bw)\right|_{w=0}\right)
\ge \gamma|\alpha|-\frac{\sum_i s_p(\alpha_i)}{p-1}.
$$
> $s_p(t)$ は $t$ の $p$ 進桁和である。
<!-- formal-statement-end -->

### 証明の見取り図

指数を次数 $D$ で切断し、階乗分母を打ち消す。尺度を戻すと各微分に $\rho$ の費用が生じる。

<!-- proof-start -->
### 証明

次数 $D$ 以下で $\Omega(Bw)=\pi H(w)$ とみなしてよい。$H$ の定数項は0であり整係数である。[素数付値公式](../RHP5/index.md#thm-rhp5-binomial-valuation)から
$$
v(j!)=\sum_{\ell\ge1}\lfloor j/p^\ell\rfloor
=\frac{j-s_p(j)}{p-1}\le\frac j{p-1}.
$$
二つ目の等号は $j=\sum_{k\ge0}d_kp^k$ と書けば、床関数の和が $\sum_{k\ge1}d_k(1+p+\cdots+p^{k-1})=\sum_k d_k(p^k-1)/(p-1)$ になることから従う。

$v(s\pi)=1/(p-1)$ なので、指数級数の第 $j$ 項 $(s\pi)^jH^j/j!$ の係数の付値は少なくとも
$$
jv(s\pi)-v(j!)=\frac{s_p(j)}{p-1}\ge0
$$
である。$H(0)=0$ により次数 $D$ 以下には $j\le D$ の項だけが寄与する。$W(Bw)$ も整係数であるため、$f(\varpi Bw)$ の次数 $D$ 以下は整係数となる。

$f(Bw)=\sum_\alpha a_\alpha w^\alpha$ とおくと、$f(\varpi Bw)=\sum_\alpha a_\alpha\varpi^{|\alpha|}w^\alpha$ である。次数 $|\alpha|\le D$ の各係数が整係数だから $v(a_\alpha)+\rho|\alpha|\ge0$ となる。[形式的Taylorジェット](../RHP7/index.md#def-rhp7-jet) の係数表示から微分値は $\alpha!a_\alpha$、$\alpha!=\prod_i\alpha_i!$。従って
$$
v(\alpha!a_\alpha)\ge
\frac{|\alpha|-\sum_i s_p(\alpha_i)}{p-1}
-\rho|\alpha|.
$$
これが結論である。
<!-- proof-end -->

次数 $D\ge1$ の整係数微分作用素（総次数がちょうど $D$ の偏微分の線形結合）にも同じ下界を適用できる。各 $\alpha_i\le D$ の桁和は $(p-1)(1+\lfloor\log_p D\rfloor)$ 以下であり、$C$ の非Archimedes付値の和の公理（[局所体へ向かう基本構造](../../ANF/ANF9/index.md#prop-anf9-number-field-completion) と同じ性質）から作用素の値の付値は少なくとも
$$
\gamma D-r(1+\lfloor\log_p D\rfloor)
$$
である。これは全ての対象微分への下界であって、等号を達成する微分の存在を含まない。

### 4.1 方向変更の費用

方向に課す線形条件は無料ではない。非負整数 $e$ に対して $Q=p^e$ とし、整係数の方向ベクトル $\beta'=(\beta'_a)_a$ を固定したとき、整係数の方向 $\beta=(\beta_a)_a$ に対する条件 $\sum_a\beta_a^Q\beta'_a\equiv0\pmod\pi$ は、$\beta'_a$ の $Q$ 乗根 $u_a$ を選び、
$$
\sum_a\beta_a u_a\equiv0\pmod{\pi^{1/Q}}
$$
を課せば満たされる。ここで $\pi^{1/Q}$ は $Q$ 乗が $\pi$ となる根で、$v(\pi^{1/Q})=v(\pi)/Q$ である。和が $\pi^{1/Q}h$（$h\in\mathcal O$）なら $Q$ 乗は $\pi h^Q$ となる。一方、標数 $p$ の商環でのFrobenius冪の加法性により、その $Q$ 乗は法 $\pi$ で $\sum_a\beta_a^Q u_a^Q=\sum_a\beta_a^Q\beta'_a$ に等しい。元の係数体で格子評価へ戻すには、その拡大と格子の比較も必要となる。

自由加群とはここでは全ての元が基底 $b_1,\ldots,b_h$ の一意な $\mathcal O$ 係数線形結合で表される格子を指す。方向変更行列 $M=(M_{ki})$ の第 $i$ 列は新方向 $b'_i=\sum_k b_kM_{ki}$ の係数である。$L$ が線形なら $L(b'_i)=\sum_k M_{ki}L(b_k)$ なので、この値の付値を調べれば合同を判定できる。$\det M\ne0$ は係数体 $C$ 上で方向が独立であることを保証するが、$\det M$ が非単元なら元の格子の基底ではない。

<a id="prop-rhp36-linear-cost"></a>

<!-- formal-statement-start -->
> **命題（線形合同の方向変更費用）**
>
> $\mathcal O$ 上の自由加群の基底 $b_1,\ldots,b_h$ と整係数線形形式 $L$ を取る。非零の $a\in\mathcal O$ に対し、行列式が非零の整係数行列 $M$ による方向変更で次の条件を同時に満たせる。
$$
L(b'_i)\in a\mathcal O\quad(1\le i\le h),\qquad
v(\det M)\le v(a).
$$
> ここで $M$ は元の格子の自己同型である必要はない。有限個の条件について費用の和で同時に実現できる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$L(b_i)$ が全て0なら恒等変換でよい。それ以外では非零の値のうち付値最小のものを $L(b_j)$ とする。$i\ne j$ に対して
$$
b'_i=b_i-\frac{L(b_i)}{L(b_j)}b_j
$$
と置く。$v(L(b_i)/L(b_j))\ge0$ なので係数は整係数である。線形性から $L(b'_i)=L(b_i)-(L(b_i)/L(b_j))L(b_j)=0$。第 $j$ 列をそのままにした列の加減は行列式を変えないため、この段階の行列式は1である。最後に $b_j$ を $ab_j$ に置換すると $L(ab_j)=aL(b_j)\in a\mathcal O$、行列式は $a$ になる。

行列式の付値は $v(a)$ である。既に成立する合同は整係数線形結合で保たれるから、有限個について逐次適用すればよい。
<!-- proof-end -->

従って powered 側の条件には $v(\pi)/Q$、相手側の通常線形条件には $v(\pi)$ の費用がかかる。列の方向に関して多重線形かつ交代的な評価（同じ方向が二つ入ると零になる評価）であれば、方向変更の行列式が掛かる。実際、各 $b'_i=\sum_k b_kM_{ki}$ を展開すると、重複する添字の項は零、残る置換の項は元の評価に置換の符号を掛けたものとなる。係数の和は $\det M$ である。通常の高階偏微分を無条件に交代的とみなすのではなく、固定稿の列ごとの交代化された評価にこの計算を適用する。変更後の下界を元の微分に移すとき、この行列式の付値を差し引く。

Young図形とは非増加の非負整数列の各成分を上から順に左詰めした行の箱数とする図形である。固定稿では、その各列に微分の方向を割り当て、指定された行・列に荷重を課す。$t_\tau$ を非除外の高さ1の列数、$c_\tau$ を残る高さ2以上の列数、$b_\tau$ をその箱数とする。以下の $K_e(\tau)$ はこれらの列を用いた条件割当ての費用を $v(\pi)$ 単位で数える量である。

階数未満の列について、相手 $\tau_e$ への方向条件の費用は次の形で整理される。
$$
K_e(\tau)=\min(t_\tau/p^e,t_{\tau_e}+c_{\tau_e})
+c_\tau/p^e+\min(b_\tau/p^e,b_{\tau_e}).
$$
最初の最小値は高さ1側の条件をどちらの側で課すか、次の項は高い列から高さ1側への条件、最後の最小値は高い列同士の条件に対応する。高さ1の変更は元方向のスカラー倍なので、相手側に先に課した合同を壊さない。高い列同士では座標条件を課す側を選ぶ。実際の充填に対するこの条件割当て、除外列の荷重 $w$、フレーム合同は入力である。

全方向変更の行列式付値が $v(\pi)\sum_{e,\tau}K_e(\tau)$ 以下なら、元の微分 $J$ に対して
$$
v(J)+w\ge \gamma D
-v(\pi)\sum_{e,\tau}K_e(\tau)
-r(1+\lfloor\log_p D\rfloor).
$$
理由は変更後の微分が、尺度を戻した元の微分に方向変更の行列式と荷重の因子を掛けたものとなり、[有限次数の局所ジェット下界](#thm-rhp36-lower)から行列式費用を引くためである。分岐では $e=0$ の費用もここに残る。分解素数の局所素数利得を0とする場合に、非分解側の幾何級数を足してはいけない。

## 5. 小さい付値を与える係数

まず惰性 $p$ で一つの単純なモデルを計算する。
$$
f(X,Y)=\exp(X^pY/p).
$$
$Y=0$ の方向では全ての正次数微分が0になる。他方、元の級数の $X^{pj}Y^j$ の係数は $1/(p^j j!)$ であり、付値は $-j-v(j!)$ である。同じ級数でも、方向制限で得られた下界と、方向制限しない係数の証人は異なる。

実際の指数の最小項を保証するには、係数が単元であることが必要となる。惰性の場合の固定稿で用いるCM曲線の局所計算を再現する。$x(z)=z^2+\cdots$ とする。以下のプライムは一変数 $z$ の形式微分、すなわち $x'=dx/dz$、$x''=d^2x/dz^2$ を表す。$x$ が
$$
(x')^2=4x^3+a_1^2x^2+4x,\qquad
x''=6x^2+a_1^2x+2
$$
を満たし、必要次数までの係数と $a_1$ が整係数とする。$m=(p-1)/2$、$h_n=[z^{p-1}]x^n$ とおく。$n$ は非負整数とする。積の微分により $(x^n x')'=n x^{n-1}(x')^2+x^nx''$（$n=0$ なら第一項を0とする）。二つの曲線方程式を代入して
$$
(x^n x')'=(4n+6)x^{n+2}
+(n+1)a_1^2x^{n+1}+(4n+2)x^n.
$$
左辺の次数 $p-1$ の係数は $p[z^p](x^nx')$ であり、整係数性から法 $\mathfrak m$ で消える。従って

$$
(4n+6)h_{n+2}+(n+1)a_1^2h_{n+1}+(4n+2)h_n
\equiv0\pmod{\mathfrak m}.
$$

$h_0=0$、$h_m=1$ である。$h_1$ も法 $\mathfrak m$ で0と仮定する。

$0\le n\le m-2$ では $4n+6$ は6以上 $2p-4$ 以下の偶数である。従って奇素数 $p$ の倍数ではない。漸化式は順次 $h_2,\ldots,h_m$ を0にして矛盾する。$m=1$ なら直接 $h_1=1$。

さらに $g''=g''(0)+x$ なら、$g''=d^2g/dz^2$ の $z^{p-1}$ の係数は $(p+1)p[z^{p+1}]g$ である。$g^\flat$ は $p+1$ 次を保持し、$\Xi=-g^\flat(\varpi z)/s$ かつ $\varpi^{p+1}/s=p$ なので

$$
[z^{p+1}]g=\frac{h_1}{p(p+1)},\qquad
[z^{p+1}]\Xi=-\frac{h_1}{p+1}.
$$

後者は単元である。この議論は曲線方程式と低次数の整係数性を前提とする。

ここからは二組の形式変数 $z',z''$（プライムは変数組のラベルであり、直前の導関数の記法ではない）を用いる。$\partial_i$ は $z''_i$ に関する偏微分、$\partial_i\Omega(z')$ は $\Omega$ の第 $i$ 変数で微分してから $z'$ を代入したものを表す。還元 $\overline H$ は各係数を剰余体 $\mathcal O/\mathfrak m$ に移す操作である。唯一の最低総次数単項式とは、還元後に非零である項のうち総次数が最小のものがちょうど一つであることをいう。

<a id="thm-rhp36-witness"></a>

<!-- formal-statement-start -->
> **定理（最低次数の係数証人）**
>
> 標数0の付値体 $C$、その付値環 $\mathcal O$ と極大イデアル $\mathfrak m$ を取る。$F(z)=W(z)\exp(s\Omega(z))$、$W(0)=1$、$W,\Omega$ は整係数、$\Omega(0)=0$、$v(s)<0$ とする。二組の変数 $z',z''$ に対して
$$
G(z',z'')=F(z'+z'')V(z'),\qquad
U(z')=G(z',0)
$$
> とする。$U$ が整係数かつ $U(0)=1$ であると仮定する。$z',z''$ は同じ有限個の成分を持ち、$V$ は $z'$ のみの形式級数とする。$z''$ の指定された各微分方向 $i$ について、$\partial_i\Omega(z')$ の還元が唯一の最低総次数単項式 $c_i z'^{\beta_i}$ を持つとする（$c_i\ne0$）。非負整数の多重指数 $\eta$ に対して $J=|\eta|$、$\nu=\sum_i\eta_i\beta_i$ とおけば
$$
v([z'^\nu z''^\eta]G)=Jv(s)-v(\eta!).
$$
<!-- formal-statement-end -->

### 証明の見取り図

微分を一回行うごとに $s$ を取り出す。$s^{-1}$ の付値が正なので、還元では指数部の微分だけが残る。

<!-- proof-start -->
### 証明

$g$ を整係数級数として、$z''_i$ による微分について
$$
\frac{\partial_i(gG)}{sG}
=s^{-1}\partial_i g+
g\left(s^{-1}W(z'+z'')^{-1}\partial_i W(z'+z'')
+\partial_i\Omega(z'+z'')\right).
$$
$W(0)=1$ なので $W^{-1}$ は係数を次数順に求めることで整係数となる。$V(0)=U(0)/F(0)=1$ だから $G$ も形式級数環で逆元を持ち、上の除算が可能である。$V$ は $z''$ に依存しないため微分ではその因子を固定する。$s^{-1}\in\mathfrak m$ である。右辺は整係数であり、法 $\mathfrak m$ で $g\partial_i\Omega$ に等しい。初期値 $g=1$ から $\eta_i$ 回ずつ反復すると $\partial_{z''}^\eta G=s^J Gg_\eta$、かつ還元は
$$
\overline{g_\eta}=\prod_i(\overline{\partial_i\Omega})^{\eta_i}.
$$
$z''=0$ とし $G(z',0)=U(z')$ を代入する。還元した積の唯一の最低総次数単項式は $z'^\nu$ であり、その係数は $\prod_i c_i^{\eta_i}\ne0$。

$U$ の定数項は1、他の項は正次数だからこの最低次数係数を変えない。従って次の等式が得られる。

$$
v([z'^\nu]\partial_{z''}^\eta G(z',0))=Jv(s).
$$

[形式的Taylorジェット](../RHP7/index.md#def-rhp7-jet) の係数抽出を $z''$ のみに適用すると
$$
[z'^\nu]\partial_{z''}^\eta G(z',0)
=\eta![z'^\nu z''^\eta]G.
$$
従って付値から $v(\eta!)$ を差し引けば結論を得る。
<!-- proof-end -->

### 5.1 六コピーから十二コピーへ

固定稿では惰性素数について $F$ を尺度変更後のCM theta積とし、次を満たす整係数 $\delta_c$ を用いる。

$$
\delta_0=1,\qquad \sum_{c=0}^5\delta_c^2=0.
$$

補助積と対角上の積はそれぞれ

$$
V(z')=\prod_{c=1}^5F(\delta_c z'),\qquad
U(z')=\prod_{c=0}^5F(\delta_c z')
$$

である。後者の整係数性はCM積恒等式による入力であり、平方和が0というだけで任意の $F$ に対して従うわけではない。

選択した始点集合とFrobenius相手の中で、各終点への最低指数の結合が一意で単元係数を持つとき、不要変数を0にした後の $\partial_i\Omega$ は[最低次数の係数証人](#thm-rhp36-witness)の仮定を満たす。

正の指数 $e$ では $z^{p^e}$ の微分は還元後0となり、Frobenius冪の外側の正の冪も同じ理由で微分から消える。

終点の微分回数を $J$ とし、対応する始点の次数を合計して $D=|\nu|+|\eta|$ とする。$D\ge(p+1)J$ なので、[最低次数の係数証人](#thm-rhp36-witness) の付値から尺度の費用 $\rho D$ を引くと
$$
Jv(s)-v(\eta!)-\rho D\le -J-v(\eta!).
$$
ここでは惰性の $v(s)=(p+1)\rho-1$ を用いた。整係数代入で得た係数は元の六コピーの係数の整係数線形結合である。その付値以下の付値を持つ元の係数が少なくとも一つ存在する（全て大きければ和も大きい）。この推論が証人を元の積へ移す。

固定稿のさらに強い十二コピー評価では、各ラベルの目標次数 $\ell_\tau$ を六コピーの始点・終点次数と残りのコピーの次数に分割する。$\ell_\tau=\nu'_\tau+\nu''_\tau+\mu_\tau$ とすると階乗の分割費用は
$$
v\left(\frac{\ell_\tau!}{\nu'_\tau!\nu''_\tau!\mu_\tau!}\right)
=\frac{s_p(\nu'_\tau)+s_p(\nu''_\tau)
+s_p(\mu_\tau)-s_p(\ell_\tau)}{p-1}.
$$
これは第4節の階乗公式の差である。分解素数では局所素数利得が0でも、単元係数を持つ残余次数の証人は別途必要である。分岐素数の指定データでは近接結合の集合が空となる場合があり、残余コピーの評価へ移る。惰性の証明を分岐へ無条件に移せない。

具体的に固定稿の目標は、$h=\lceil6b/k\rceil$（$b,k>0$）、$B_\tau=\prod_{i=1}^h((\ell_\tau-h)_++i)$、局所素数和 $S_p$ に対して、選んだ十二係数の積 $A$ が
$$
v(A)\le S_p+2\sum_\tau v(B_\tau)-\sum_\tau v(\ell_\tau!)
$$
を満たすことである。ここで $(u)_+=\max(u,0)$。フレームの単元成分、十分な重複度、近接・非近接の各場合の次数選択、整数のtheta断面としての実現は独立した条件である。

固定稿の有限Fourier展開（有限群の指標による関数の展開）で指示関数側の係数 $A'$ が得られるとする。以下、$M^{12f}c_0$ はそこで生じる非零の共通規格化因子を表し、$M$ は有限和の分母の基数、$12f$ はその指数、$c_0$ は追加の補正定数として扱う。この因子の具体的な構成は別の入力とし、

$$
v(A')\le v(A)+v(M^{12f}c_0)
$$

と仮定する。共通補正を $t=M^{12f}c_0\prod_\tau B_\tau^2$ と置けば
$$
v\left(\frac{A'\prod_\tau\ell_\tau!}{t}\right)\le S_p.
$$
実際、$v(t)=v(M^{12f}c_0)+2\sum_\tau v(B_\tau)$ なので全補正が相殺する。これは十二コピー評価を使う計算であって、その存在を単独で証明するものではない。

## 6. 整数分岐写像への接続

同じ局所データで次数を追うには、複素表現の分岐と整数格子の間の写像を区別する必要がある。例えば $\mathbb C^2$ の直交射影 $(x,y)\mapsto x$ はノルム1だが、格子 $\mathbb Z_p(1/p,0)+\mathbb Z_p(0,1)$ から $\mathbb Z_p$ への整数写像ではない。

ここで分岐は素数の分岐ではなく、表現を小さい階数の群に制限する操作である。最高ウェイト（ここでは表現の型を指定する整数列）を非増加の整数列 $\lambda=(\lambda_1,\ldots,\lambda_n)$、$\nu=(\nu_1,\ldots,\nu_{n-1})$ とし、$\lambda_i\ge\nu_i\ge\lambda_{i+1}$ を仮定する。まず共通の行列式捻り $\lambda_n$ を引けば非負の図形にできる。第4節で導入したYoung図形で、高さがちょうど $i$ の列数は、第 $i$ 行にはあるが第 $i+1$ 行にはない箱の数 $\lambda_i-\lambda_{i+1}$ となる。各高さ $i$ の列を保持する数と1箱短縮する数に分ける。$|\lambda|=\sum_i\lambda_i$、$|\nu|=\sum_i\nu_i$ は全箱数を表す。

<a id="prop-rhp36-branch"></a>

<!-- formal-statement-start -->
> **命題（分岐の列数と次数）**
>
> $n\ge2$ と上の交錯する整数列 $\lambda,\nu$ を取る。共通の $\lambda_n$ を差し引いた非負列を再び $\lambda,\nu$ と書く。$1\le i<n$ に対して
$$
u_i=\nu_i-\lambda_{i+1},\qquad
d_i=\lambda_i-\nu_i
$$
> とする。高さ $i$ の列数は $u_i+d_i$、出力の高さ $i$ の列数は $u_i+d_{i+1}$（$i<n-1$）、最後は $u_{n-1}$ であり、短縮した総箱数は $|\lambda|-|\nu|$ に等しい。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

交錯条件から $u_i,d_i$ は非負整数で、和は $\lambda_i-\lambda_{i+1}$ である。保持した高さ $i$ の列と高さ $i+1$ から短縮した列が出力高さ $i$ を作る。その和は
$$
u_i+d_{i+1}=\nu_i-\lambda_{i+1}
+\lambda_{i+1}-\nu_{i+1}=\nu_i-\nu_{i+1}.
$$
最後は $\lambda_n=0$ なので $u_{n-1}=\nu_{n-1}$。短縮は1列につき1箱であり、
$$
\sum_{i=1}^{n-1}d_i
=\sum_{i=1}^{n-1}(\lambda_i-\nu_i)
=|\lambda|-|\nu|.
$$
<!-- proof-end -->

例えば $\lambda=(5,3,1,0)$、$\nu=(4,2,1)$ なら $u=(1,1,1)$、$d=(1,1,0)$。出力列数は $(2,1,1)$、箱数は $2+2+3=7$ である。入力9箱から2箱を短縮した。共通捻りを戻す場合は最後の座標の次数にもその整数を足す必要がある。

整数化の仕組みを有限次元で表す。整係数多項式 $H(X)=\sum_\alpha H_\alpha X^\alpha$ の非零項がすべて総次数 $D$ であるとき、斉次次数 $D$ という。ここで用いるFock内積は、単項式を互いに直交させ、単項式 $X^\alpha$ の平方ノルムを $\alpha!$ と定める。従って $H$ の平方ノルムは
$$
c=\sum_\alpha\alpha!|H_\alpha|^2
$$
である（整数実係数を仮定する）。$H\ne0$ なら $c$ は正整数である。$L\ge\max(1,D)$ とし、さらに $\sum|H_\alpha|\le L^L$ なら
$$
c\le D!(\sum|H_\alpha|)^2\le L^{3L}.
$$
最初の不等式は $D!/\alpha!$ が正の整数であることと、$\sum_\alpha|H_\alpha|^2\le(\sum_\alpha|H_\alpha|)^2$ から従う。次に $D!\le L^D\le L^L$ を使った。

この $c$ を整数分岐写像の補正に用いるには、表現の整数構造を与えるWeyl格子の基底 $e_1,\ldots,e_h$ を取り、その内積のGram行列 $G=(\langle e_i,e_j\rangle)_{ij}$ を考える。ここでは第一変数を固定した実線形の計算で表す（複素Hermitianの場合は第二変数線形の規約を用いる）。射影したいベクトル $v_0$ について $P_i=\langle e_i,v_0\rangle$ と置く。$v_0=\sum_j x_je_j$ と基底展開すれば $P_i=\sum_jG_{ij}x_j$ である。[Hermitian形式の非退化性と基底表示](../RHP7/index.md#def-rhp7-cm-hermitian) と同様に、非零の座標列 $x$ に対して $x^*Gx=\|\sum_jx_je_j\|^2>0$ だから $Gx=0$ は不可能である。従って $G$ は可逆で、$x=G^{-1}P$ となる。従って $cv_0$ が整数格子に属するには、$cG^{-1}P$ が整数係数であるという恒等式が必要となる。

実際、

$$
G(cG^{-1}P)=cP
$$

であり、これが整数格子での持上げを与える。正規直交基底での射影のノルムだけではこの整数性は証明できない。

固定稿の分岐補題では、短縮列の多項式、整数化の恒等式および共通列の復元を用いてこの条件を成立させる。ここではその仮定を明示した上で、ノルム評価を導く。

複素側の分岐写像を $P_{\rm br}$ と書く（直前の内積値の列ベクトル $P$ とは別の対象である）。その作用素ノルムが1以下なら、$c$ 倍後の平方ノルムは $c^2\|P_{\rm br}\|^2\le c^2\le L^{6L}$ である。さらにレベル素数 $N$ の元 $\pi_N$ が $\pi_N\overline{\pi_N}=N$ を満たし、最後の座標の次数が $E$ なら、$\overline{\pi_N}^{-E}$ を掛けた写像の平方ノルムは
$$
\|\overline{\pi_N}^{-E}cP_{\rm br}\|^2\le N^{-E}L^{6L}.
$$
一方、有限素点では同じスカラーが分母費用となり得る。どちらの評価も同じ $E$・同じ $c$・同じ格子を用いる必要がある。

## 7. 一つのデータ上で評価を連結する

[RHP35の同一許容データ](../RHP35/index.md#def-rhp35-admissible)に戻る。各局所素点で、次の条件を照合する。

| 対象 | 全入力の下界 | 係数証人・分岐 |
| --- | --- | --- |
| 係数環 | 法 $\pi$ の合同と付値規格化 | 単元の判定と同じ埋め込み |
| 核 | フレーム合同と方向変更 | 最低次数の一意性、六・十二コピー |
| 次数 | 充填の総次数と行列式費用 | 目標次数、階乗分割、分岐の箱数 |
| 格子 | 変更前後の比較 | 整数分岐写像とレベル分母 |

例えば核を非単元 $a$ で変数スケーリングすると、次数 $D$ の係数付値は $D v(a)$ だけ増える。以前の証人の付値をそのまま新しい核へ使ってはいけない。下界を合成するには[RHP12の鎖の利得](../RHP12/index.md#thm-rhp12-chain-gain)の写像・格子条件を、証人には十二コピーの実現条件を別々に満たす。

参照する固定稿は次の通りである。

- [Liu, arXiv:2611.38136v2](https://arxiv.org/abs/2611.38136v2)：§§7.4–7.5、補題7.9（整数分岐）、Part III（CM局所構成と係数評価）、§37.1（十二座標評価）。
- [canonical jets（固定コミット）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/jets.tex)：局所正規形、方向変更、鋭い係数証人。
- [canonical A（固定コミット）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/a.tex) と [Appendix E](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/register.tex)：全鎖への適用条件。

本講の局所計算は上記の入力の下で成立する。CM合同の存在、全充填の条件割当て、実際のフレームと十二コピーの同時実現、整数Weyl格子での恒等式を全て独立に証明したことにはならない。

## 8. 演習

### Level A

<a id="ex-rhp36-a1"></a>

#### A1. 尺度を比較する

- Level: A

$p=7$ の惰性モデルと分岐モデルについて $\rho,\gamma,v(s),v(s\pi)$ を求めよ。

<!-- solution-start -->
**詳細解答**

[非分解CMの局所尺度](#def-rhp36-scales) を使う。惰性では $\rho=1/48$、$\gamma=1/6-1/48=7/48$。$v(s)=8/48-1=-5/6$ なので $v(s\pi)=1/6$。分岐では $\rho=1/12$、$\gamma=1/12$、$v(s)=8/12-1=-1/3$、$v(s\pi)=-1/3+1/2=1/6$。同じ指数整係数化の閾値でも、尺度と利得は異なる。
<!-- solution-end -->

<a id="ex-rhp36-a2"></a>

#### A2. 階乗の分割費用

- Level: A

$p=3$、$\ell=9$、$\nu'=6,\nu''=2,\mu=1$ について階乗の分割費用を直接計算と桁和の両方で求めよ。

<!-- solution-start -->
**詳細解答**

[素数付値公式](../RHP5/index.md#thm-rhp5-binomial-valuation) により $v(9!)=3+1=4$、$v(6!)=2$、$v(2!)=v(1!)=0$ だから分割費用は $4-2-0-0=2$。3進表示は $9=(100)_3$、$6=(20)_3$、$2=(2)_3$、$1=(1)_3$。桁和から $(2+2+1-1)/(3-1)=2$ を得る。
<!-- solution-end -->

<a id="ex-rhp36-a3"></a>

#### A3. 法と極大イデアル

- Level: A

$p=5$ の惰性モデルで $v(a)=1/2$ とする。$a$ の法 $\mathfrak m$ と法 $\pi$ での還元を比較し、$v(sa)$ を求めよ。

<!-- solution-start -->
**詳細解答**

$v(a)>0$ なので法 $\mathfrak m$ で0。一方 $\pi=p$ の付値は1であるから $a\notin\pi\mathcal O$。$v(s)=-3/4$ より $v(sa)=-3/4+1/2=-1/4$。指数の一次項でさえ整係数にならない。このため法 $\mathfrak m$ の合同を第4節の仮定に置き換えられない。
<!-- solution-end -->

<a id="ex-rhp36-a4"></a>

#### A4. 分岐する列

- Level: A

$\lambda=(6,4,1,0)$、$\nu=(5,2,1)$ について保持列、短縮列、出力列と短縮箱数を求めよ。

<!-- solution-start -->
**詳細解答**

交錯条件は $6\ge5\ge4\ge2\ge1\ge1\ge0$。 [分岐の列数と次数](#prop-rhp36-branch) から $u=(1,1,1)$、$d=(1,2,0)$。入力列数は $(2,3,1)$、出力列数は $(1+2,1+0,1)=(3,1,1)$。入力箱数 $2+6+3=11$、出力箱数 $3+2+3=8$、短縮箱数は3で $\sum d_i=3$ と一致する。
<!-- solution-end -->

### Level B

<a id="ex-rhp36-b1"></a>

#### B1. 方向変更を構成する

- Level: B

$\mathbb Z_5^2$ において $L(x,y)=5x+2y$ とする。全方向で $L$ の値が25の倍数となる行列を一つ構成し、行列式の付値を求めよ。

<!-- solution-start -->
**詳細解答**

[線形合同の方向変更費用](#prop-rhp36-linear-cost)を使う。$L(e_2)=2$ は単元なので、$b'_1=e_1-(5/2)e_2$、$b'_2=25e_2$ と選べる。$5/2\in\mathbb Z_5$。値は $0,50$ で条件を満たす。
$$
M=\begin{pmatrix}1&0\\-5/2&25\end{pmatrix}
$$
は列に $b'_1,b'_2$ の標準基底係数を並べたものである。$\det M=1\cdot25-0\cdot(-5/2)=25$ だから付値2。費用は $v(25)=2$ と一致する。
<!-- solution-end -->

<a id="ex-rhp36-b2"></a>

#### B2. 局所ジェット下界を使う

- Level: B

$p=5$、惰性、$f(\varpi z)=\exp(sp z)$ とする。次数6の微分に対する第4節の下界を計算し、実際の値と比較せよ。

<!-- solution-start -->
**詳細解答**

$\Omega(z)=pz$ は法 $\pi=p$ で0だから [有限次数の局所ジェット下界](#thm-rhp36-lower) を適用できる。$v(6!)=\lfloor6/5\rfloor=1$、$\rho=1/24$ より下界は

$$
1-6/24=3/4
$$

である。実際は $f(z)=\exp(sp z/\varpi)$ なので6階微分は $(sp/\varpi)^6$。その付値は

$$
6(-3/4+1-1/24)=6(5/24)=5/4.
$$

下界は成立するが等号ではない。
<!-- solution-end -->

<a id="ex-rhp36-b3"></a>

#### B3. 単元の証人とスケーリング

- Level: B

$p=3$ とし $f(X,Y)=\exp(X^3Y/3)$ とする。$[X^9Y^3]f$ の付値、$f(3X,3Y)$ の同じ係数の付値を求めよ。また $Y=0$ の方向に制限した微分と比較せよ。

<!-- solution-start -->
**詳細解答**

指数級数の第 $j$ 項は $X^{3j}Y^j/(3^j j!)$ である。従って第3項のみが次数 $(9,3)$ を与える。係数は $1/(3^3 3!)$、$v(3!)=1$ だから付値は $-4$。

変数の総次数は12なので、3倍の代入は付値を12増やし、結果は8。

$Y=0$ では $f=1$ で全ての正次数微分が0、付値は $+\infty$。小さい付値の証人は制限や非単元スケーリングに不変ではない。
<!-- solution-end -->

### Level C

<a id="ex-rhp36-c1"></a>

#### C1. 局所証人と共通補正

- Level: C

$p=5$ が惰性とし、$s$ を第2節の指数係数とする。

$$
F(z)=\exp(sz^6),\qquad
G(x,y)=F(x+y)\exp(-sx^6).
$$

$[x^{10}y^2]G$ の付値を[最低次数の係数証人](#thm-rhp36-witness)で求め、直接展開で確認せよ。次に尺度を戻した総次数12の係数の付値を求めよ。

別の十二コピーの積に対し、

$$
S_p=3,\quad \sum_\tau v(B_\tau)=2,\quad
\sum_\tau v(\ell_\tau!)=7,\quad v(M^{12f}c_0)=4
$$

と仮定し、指示関数側の係数 $A'$ に対する上界と共通補正後の付値上界を求めよ。

<!-- solution-start -->
**詳細解答**

$W=1$、$\Omega=z^6$、$U=G(x,0)=1$。$v(s)=-3/4<0$ であり、$d\Omega/dz=6z^5$（定理での $y$ に関する偏微分を $y=0$ で評価すると $6x^5$）の還元は単一の最低次数項 $z^5$。$\eta=2$、$\nu=2\cdot5=10$、$v(2!)=0$ なので定理から
$$
v([x^{10}y^2]G)=2(-3/4)=-3/2.
$$
直接には
$$
(x+y)^6-x^6=6x^5y+15x^4y^2+\cdots.
$$
指数の一次項は総次数6、二次項は総次数12。所要項は二次項の $(6x^5y)^2$ のみであり、係数は $18s^2$、18は5進単元なので付値は $-3/2$ と一致する。尺度を戻す費用は $12/24=1/2$ であり、付値は $-2$ となる。

十二コピーの目標は

$$
v(A)\le3+2\cdot2-7=0.
$$

有限Fourier展開の仮定から $v(A')\le0+4=4$。$v(t)=4+2\cdot2=8$ なので、補正後は

$$
v(A')+7-8\le3.
$$

最初の二変数モデルの係数を十二コピーの証人と同一視することはしていない。後半は別に与えられた十二コピー存在仮定の下での評価である。
<!-- solution-end -->

## 9. 次講への接続

局所の方向変更、係数証人、整数分岐のそれぞれで生じる補正を区別した。次講ではHecke作用素で必要な射影を作るときの分母と、短い形式の生成にこの会計を接続する。
