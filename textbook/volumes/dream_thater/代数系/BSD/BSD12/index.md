# BSD12 モジュラー曲線X0(N)・Jacobian・Eへの写像とManin定数

## 1. 解析的な一致から点を作る写像へ

[BSD11の中心微分の積分表示](../BSD11/index.md#thm-bsd11-central-moments) により、楕円曲線の $L$ 関数をモジュラー形式の積分で扱えました。次は積分の値だけでなく、モジュラー曲線上の点を楕円曲線上の点に送る写像を作ることが目標です。これが次講の虚二次体に由来する点を算術的に利用する入口になります。

有理数体上の楕円曲線 $E$ の導手を $N$ とし、[Modularity Theorem](../../MF/MF8/index.md#thm-mf8-modularity) で対応する重さ2、自明指標の正規化newformを $f$ とします。[MF7のnewform理論](../../MF/MF7/index.md#thm-mf7-newform) に従い

$$
f(\tau)=\sum_{n\ge1}a_nq^n,\qquad a_1=1,\quad q=e^{2\pi i\tau}.
$$

$a_n$ が整数になることも確認します。ここで $\widetilde E$ は素数 $p$ での還元、$\#\widetilde E(\mathbb F_p)$ はその有限体上の点数です。[Modularity Theorem](../../MF/MF8/index.md#thm-mf8-modularity) により局所Euler因子が曲線のものと一致するため、良い素数では

$$
a_p=p+1-\#\widetilde E(\mathbb F_p)\in\mathbb Z
$$

です。悪い素数では [自明指標newformの悪い素数の係数](../../MF/MF7/index.md#thm-mf7-bad-eigenvalues) より $a_p\in\{0,1,-1\}$ です。

[newformの局所Euler因子](../../MF/MF7/index.md#prop-mf7-local-factor) により素数冪の係数は局所多項式の逆数を展開した係数です。実際、良い素数では $(1-a_pT+pT^2)\sum_{r\ge0}a_{p^r}T^r=1$ の係数を比較すると、初期値 $a_{p^0}=1$ とともに

$$
a_{p^{r+1}}=a_pa_{p^r}-p a_{p^{r-1}}
\quad(r\ge1)
$$

を得ます。悪い素数では $a_{p^r}=a_p^r$ です。いずれも帰納的に整数となります。$v_p(n)$ を $n$ の素因数分解における $p$ の指数とすれば、[newformの乗法性](../../MF/MF7/index.md#thm-mf7-newform) から

$$
a_n=\prod_{p\mid n}a_{p^{v_p(n)}}\in\mathbb Z.
$$

$n=1$ の空積は1です。

[複素モジュラー曲線の定義](../../MF/MF4/index.md#def-mf4-modular-curve) に従って上半平面を $\Gamma_0(N)$ で割り、カスプを追加したコンパクト曲線を $X=X_0(N)$ と書きます。[巡回部分群付き複素楕円曲線の分類](../../MF/MF4/index.md#prop-mf4-complex-moduli) により、カスプ以外の点は複素楕円曲線 $A$ と位数 $N$ の巡回部分群 $C\subset A$ の組を表します。ここで $A$ は点ごとに変わる楕円曲線で、これから写像の行き先にする固定曲線 $E$ とは別物です。

以下では [MF8の存在定理](../../MF/MF8/index.md#thm-mf8-parametrization) と同じく $X$ の有理数体上の滑らかな射影代数曲線としてのモデルと、有理カスプ $\infty$ の存在を引用します。複素点の計算だけから有理数体上の射の存在を主張することはしません。

[重さ2のカスプ形式と正則微分](../../MF/MF4/index.md#thm-mf4-weight-two-differentials) を $f$ に適用し、正規化した微分を

$$
\eta_f=2\pi i f(\tau)d\tau
$$

と置きます。[カスプ幅の公式](../../MF/MF4/index.md#prop-mf4-width-formula) により $\infty$ の幅は1です。ここで $f(q)$ は同じ形式を局所座標 $q$ のべき級数として表したものです。$dq/d\tau=2\pi i q$ を微分形式で書けば $dq=2\pi i q\,d\tau$ となり、$q\ne0$ の範囲で

$$
\eta_f=f(q)\frac{dq}{q}
=(1+a_2q+a_3q^2+\cdots)dq.
$$

右辺の係数は $q=0$ に正則に延長し、先頭係数が1となります。$2\pi i$ を省くと、この規格化が崩れます。たとえばレベル11の [正規化newform](../../MF/MF7/index.md#prop-mf7-level-eleven) では $a_2=-2,\ a_3=-1$ であり、$\eta_f=(1-2q-q^2+\cdots)dq$ です。局所的な積分は

$$
F(q)=\int_0^q\eta_f
=\sum_{n\ge1}\frac{a_n}{n}q^n
=q-q^2-\frac{q^3}{3}+\cdots.
$$

べき級数は $|q|<1$ の任意の小さい閉円板で一様収束するので項別積分できます。ところが $X$ 全体では経路を変えると閉路上の積分が加わります。その違いを捨てるのではなく、格子として記録することで写像を作ります。

## 2. 積分の多価性を吸収する空間

[楕円曲線の周期格子](../../EC/EC3/index.md#def-ec3-period-lattice) は、一つの微分のすべての閉路積分から作られました。一般の曲線では複数の正則微分を同時に積分します。

$X$ を連結コンパクト Riemann 面とし、$V=H^0(X,\Omega^1)$ を正則微分全体の複素ベクトル空間とします。その次元を種数 $g$ と一致させる古典的定理は MF4 第6節で引用しました。双対空間 $V^*$ の元は $V$ から $\mathbb C$ への複素線形汎関数です。基底 $\alpha_1,\ldots,\alpha_g$ を選ぶと、汎関数 $\ell$ は各基底での値によって一意に決まり、$\ell\mapsto(\ell(\alpha_1),\ldots,\ell(\alpha_g))$ で $V^*$ を $\mathbb C^g$ と表示できます。閉路 $\gamma$（向き付きの区分的滑らかな閉じた経路）から

$$
I_\gamma: V\longrightarrow\mathbb C,\qquad
I_\gamma(\alpha)=\int_\gamma\alpha
$$

を作ります。積分の線形性により $I_\gamma\in V^*$ です。閉路の連結と逆向きで積分は加算と符号反転になるので、これらは加法部分群 $L_X$ をなします。基点を固定した閉路だけで同じ部分群になります（閉路を連結するときには始点をそろえます）。実際、閉路の始点まで往復する経路の積分は打ち消し合うからです。

ここで古典的な周期格子定理を引用します。連結コンパクト Riemann 面の上記の周期群 $L_X$ は $V^*$ の実次元 $2g$ の全格子（実基底の整数結合）である、という定理です。証明には曲面のホモロジーと Riemann の双線形関係が必要です。本講ではその定理の仮定を満たす $X_0(N)$ への適用に限定します（参考文献[1]）。

周期群が全格子なので、積分値の差を格子で同一視した空間はコンパクトな複素トーラスになります。この空間を Jacobian と呼び、基点からの積分で曲線の点をそこへ送ります。以下 $[\ell]$ は格子を法とする剰余類です。

<a id="def-bsd12-jacobian"></a>

<!-- formal-statement-start -->
> **定義（曲線のJacobianと基点付き積分写像）**
> 連結コンパクト Riemann 面 $X$ の正則微分の空間を $V$、上で定めた周期群を $L_X$ とする。Jacobian（Jacobi多様体）の複素点を複素トーラス
>
$$
J(X)=V^*/L_X
$$

> とする。基点 $b\in X$ から点 $P\in X$ への区分的滑らかな経路 $\delta$ を選び、

$$
j_b(P)=\left[\alpha\mapsto\int_\delta\alpha\right]\in J(X)
$$

> と定める。この写像が Abel–Jacobi 写像である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd12-jacobian -->
**定義の確認**。$X=\mathbb C/(\mathbb Z+2i\mathbb Z)$、$b=[0]$ とします。$V=\mathbb C\,dz$ です。なぜなら、引き戻した正則微分 $h(z)dz$ の係数 $h$ は二重周期の整関数で、基本平行四辺形で有界、従って全平面で有界となり定数だからです。

双対を $dz$ での評価によって $\mathbb C$ と同一視します。具体的に $\ell(dz)=u$ とすれば

$$
\ell(a\,dz)=a\ell(dz)=au
$$

なので、$u$ が汎関数の全情報を決めます。

閉路を平面に持ち上げると終点と始点の差は $m+2in$ であり、その全てが実現します。よって $L_X=\mathbb Z+2i\mathbb Z$ は実基底 $1,2i$ の整数結合です。

$P=[1/3+i/2]$ には直線の経路を使えば積分値 $1/3+i/2$ が得られます。途中で $2i$ の閉路を追加すれば $1/3+5i/2$ となりますが、差 $2i$ は $L_X$ に属します。従って両者は同じ点 $j_b(P)$ を与えます。この例では $j_b$ は元のトーラスの恒等写像です。
<!-- definition-example-end -->

一般にも二つの経路を逆向きに連結すると閉路になるため $j_b$ は経路によらず、$j_b(b)=0$ です。小さい座標円板の中で各微分 $\alpha=h_\alpha(z)dz$ の原始関数を取ると、その値は $z$ に正則に依存します。$V$ の基底についてこの操作を行えば、$j_b$ が局所的に $V^*$ への正則写像で持ち上がることが分かります。これが $j_b$ の正則性です。

### 楕円曲線への積分写像

[複素楕円曲線の逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization) で、非零不変微分 $\omega$ を持つ $E$ は

$$
E(\mathbb C)=\mathbb C/\Lambda_\omega
$$

と表せ、$\omega$ は $dz$ に対応します。EC3で用いた微分と $\omega$ の比は非零定数なので、積分座標と周期格子をその定数倍すればよいからです。

写像 $\phi$ による微分の引き戻し $\phi^*\omega$ は、行き先で $\omega=h(w)dw$、局所的に $w=\phi(z)$ と書けば $h(\phi(z))\phi'(z)dz$ です。ここでプライムは座標 $z$ による導関数です。従って $X$ から $E$ に点を送るには、すべての経路の積分値の違いを $\Lambda_\omega$ で吸収できれば十分です。

<a id="thm-bsd12-integral-map"></a>

<!-- formal-statement-start -->
> **定理（周期条件による積分写像）**
> 連結コンパクト Riemann 面 $X$、基点 $b$、複素楕円曲線 $E$ と非零不変微分 $\omega$ を取る。$\beta$ を $X$ 上の正則微分とする。全閉路 $\gamma$ に対し

$$
\int_\gamma\beta\in\Lambda_\omega
$$

> であることは、基点を原点に送る正則写像 $\phi:X\to E$ で $\phi^*\omega=\beta$ を満たすものが存在するための必要十分条件である。その写像は一意であり、

$$
\phi(P)=\left[\int_b^P\beta\right]\in\mathbb C/\Lambda_\omega.
$$

> また $J(X)$ から $E(\mathbb C)$ への正則群準同型 $[\ell]\mapsto[\ell(\beta)]$ と $j_b$ の合成である。$\beta\ne0$ のとき $\phi$ は非定数である。
<!-- formal-statement-end -->

### 証明の見取り図

閉路積分の条件は、経路を変えても値が同じ剰余類になることを表します。双対空間の評価写像で同じ条件を読むと、Jacobianを経由する理由も分かります。

<!-- proof-start -->
### 証明

必要性：$\phi$ が存在すれば閉路 $\gamma$ の像 $\phi\circ\gamma$ も閉路なので、

$$
\int_\gamma\beta
=\int_\gamma\phi^*\omega
=\int_{\phi\circ\gamma}\omega\in\Lambda_\omega.
$$

十分性：二つの経路 $\delta_1,\delta_2$ の積分値の差は $\delta_1$ と逆向きの $\delta_2$ を連結した閉路の積分です。従って表示した $\phi(P)$ は経路の選択によらず、定数経路で $\phi(b)=0$ です。点 $P$ の周りの座標円板で $\beta=h(z)dz$ とし、まず $b$ から円板内の固定点 $z_0$ まで積分して値 $A$ を固定します。円板内では

$$
\phi(z)=\left[A+\int_{z_0}^z h(t)dt\right].
$$

括弧内は原始関数で正則であり、その微分は $h(z)dz$。商写像の下で $dz$ が $\omega$ に対応するため $\phi^*\omega=\beta$ です。

逆に任意の基点付き写像で $\phi^*\omega=\beta$ なら、$b$ から $P$ への経路を $E$ に写してその像を平面に持ち上げると、始点0からの終点は $\int_b^P\beta$ です。その剰余類が $\phi(P)$ なので一意です。

評価写像 $e_\beta:V^*\to\mathbb C$、$e_\beta(\ell)=\ell(\beta)$ は複素線形です。周期条件は $e_\beta(L_X)\subset\Lambda_\omega$ と同値なので、$[\ell]\mapsto[\ell(\beta)]$ は商上で定義できる正則群準同型です。$j_b(P)$ の代表を代入すれば主張の合成になります。$\phi$ が定数なら引き戻しは零になるので、$\beta\ne0$ なら非定数です。
<!-- proof-end -->

この定理は複素解析だけの主張です。例えば $X=\mathbb C/(\mathbb Z+i\mathbb Z)$、$E=\mathbb C/(2\mathbb Z+2i\mathbb Z)$、$\beta=2dz$ とすると周期群は $2\mathbb Z+2i\mathbb Z$ なので写像は $[z]\mapsto[2z]$ となります。$\beta=dz$ に変えると周期1が行き先の格子に属さず、同じ式では写像が定義できません。

## 3. newformに対応する楕円曲線を取り出す

$J_0(N)=J(X_0(N))$ とします。加法と逆元が代数的な射で与えられる可換群である、滑らかな幾何学的連結射影代数多様体をアーベル多様体といいます。幾何学的連結とは基礎体を代数閉体に拡大しても連結であることです。複素トーラスのほかに有理数体上のアーベル多様体としての Jacobian が存在し、$j_\infty$ が有理数体上の射となることを外部定理として使います。楕円曲線は1次元の例です。一般の構成は本講の証明対象ではありません。代数的にはこの多様体の代数閉体上の点は、次数0の因子を主因子で割った群 $\operatorname{Pic}^0(X)$ に対応し、$j_\infty(P)$ は $(P)-(\infty)$ の類に対応します。これは Abel の定理とJacobianの代数的構成による外部入力です。楕円曲線の場合に [次数0の因子と群の点](../../EC/EC4/index.md#lem-ec4-divisor-sum) で証明した対応の一般化になっています。

[MF5のHecke作用素](../../MF/MF5/index.md#def-mf5-level-operators) は異なる格子を結ぶ対応から来ます。これらの対応が Jacobian に群準同型として作用することを使います。ここで $T_n$ は一般のHecke作用素（悪い素数の作用素 $U_p$ も含む記法）です。これらが生成する整数係数の作用素の環を $\mathbb T$ と記します。

[newform理論](../../MF/MF7/index.md#thm-mf7-newform) の同時固有値 $a_n$ は、この環から整数への写像を与えます。$I_f$ をその核、すなわち $f$ 上で零として作用する元の集合とします。

$I_fJ_0(N)$ は $t\in I_f$ に対する像 $t(J_0(N))$ の和で得られるアーベル部分多様体（アーベル多様体である閉部分群）です。この代数的な像と商の構成は以下の外部定理の一部です。

商を取る際には、核が連結である場合と、複数の連結成分に分かれる場合を区別します。以下では前者に注目します。楕円曲線間では [原点を保つ非定数射は準同型となる定理](../../EC/EC4/index.md#thm-ec4-morphism-hom) と [同種写像の定義](../../EC/EC4/index.md#def-ec4-isogeny) により、同種写像は有限核を持つ全射群準同型として扱えます。

<a id="def-bsd12-optimal"></a>

<!-- formal-statement-start -->
> **定義（最適商）**
> 有理数体上のアーベル多様体 $J$ から楕円曲線 $E'$ への全射群準同型 $u$ が有理数体上の射であり、その核の複素点が連結であるとき、$u$ による $E'$ を最適商とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd12-optimal -->
**定義の確認**。任意の有理数体上の楕円曲線 $E'$ に対して $J=E'$ とします。恒等写像は有理数体上の全射群準同型で、核は原点だけなので連結です。

対して $[2]:E'\to E'$ も有理数体上の全射群準同型ですが、[逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization) により、周期格子を $\Lambda=\mathbb Z\lambda_1+\mathbb Z\lambda_2$ とすると $[2]([z])=[2z]$ です。任意の $[w]$ は $[w/2]$ の像なので全射です。

核の条件は

$$
2z\in\Lambda
\quad\Longleftrightarrow\quad
z=(a\lambda_1+b\lambda_2)/2,\qquad a,b\in\mathbb Z.
$$

$a,b$ の偶奇が剰余類を決めます。従って

$$
\ker[2]=\{[0],[\lambda_1/2],[\lambda_2/2],
[(\lambda_1+\lambda_2)/2]\}.
$$

4点は相異なり、有限離散集合なので連結ではありません。後者は最適商を与えません。
<!-- definition-example-end -->

<a id="thm-bsd12-optimal-quotient"></a>

<!-- formal-statement-start -->
> **定理（newformに対応する最適商：引用）**
> $N\ge1$ とし、$f$ をレベル $N$ の整数Fourier係数を持つ重さ2・自明指標の正規化newformとする。上で定めた $I_f$ に対し

$$
E_f=J_0(N)/I_fJ_0(N)
$$

> は導手 $N$ の有理数体上の楕円曲線である。商写像 $u_f:J_0(N)\to E_f$ の核は連結であり、

$$
\phi_f=u_f\circ j_\infty:X_0(N)\longrightarrow E_f
$$

> は有理数体上の非定数射である。$E_f$ と同じnewformを持つ有理数体上の楕円曲線 $E$ は $E_f$ と有理数体上で同種である。ここで同種とは有理数体上の有限核を持つ全射群準同型で結ばれることを意味する。$E_f$ の非零有理不変微分の $\phi_f$ による引き戻しは $\eta_f$ の非零有理数倍となる。
<!-- formal-statement-end -->

ここでの同種写像は [EC4の同種写像](../../EC/EC4/index.md#def-ec4-isogeny) です。これはモジュラーJacobianの算術とnewformの理論を用いる外部定理です。参考文献[2] 第2節と [MF8のmodular parametrizationの存在](../../MF/MF8/index.md#thm-mf8-parametrization) を用います。文献[2]では基点からの差の符号を反対に取っていますが、ここでは $j_\infty(P)=\int_\infty^P$ と統一し、微分の符号は後で固定します。

引き戻しが一つのnewformに対応する理由は、商写像とHecke作用の両立性にあります。$E_f$ 上で $T_n$ は $a_n$ 倍として作用するため、引き戻した微分は固有値 $a_n$ の同時固有微分です。[重さ2のカスプ形式と正則微分](../../MF/MF4/index.md#thm-mf4-weight-two-differentials) の対応でカスプ形式に直すと、同じ固有値の形式になります。[MF7のnewform理論](../../MF/MF7/index.md#thm-mf7-newform) でその固有直線は $f$ によって張られます。有理係数倍になることとHecke作用の代数的な両立性自体は引用した定理の内容です。

レベル11では [種数公式](../../MF/MF4/index.md#thm-mf4-genus) によって $g(X_0(11))=1$ でした。よって $J_0(11)$ も1次元です。最適商は非定数で次元1なので核は0次元で有限、連結であるから原点だけです。従って商写像は同型です。ここでは「同じnewformの曲線が全て同型」とは言っていません。同種の曲線が複数あれば、その間の有限核の写像を別に扱います。

## 4. 微分の尺度を算術的に固定する

任意の非零微分を選べば定数倍を自由に変えられます。そこで [Néron微分](../BSD7/index.md#def-bsd7-neron-differential) を選び、有限素点での最小モデルに合わせて尺度を固定します。$\omega_E$ は符号を除いて一意です。一方 $\eta_f$ は $a_1=1$ によって尺度を固定しました。

<a id="def-bsd12-manin"></a>

<!-- formal-statement-start -->
> **定義（最適写像のManin定数）**
> 上の最適商 $E_f$ と基点付き写像 $\phi_f$、そのNéron微分 $\omega_{E_f}$ を取る。等式

$$
\phi_f^*\omega_{E_f}=c\,\eta_f
$$

> で一意に定まる非零有理数 $c$ の絶対値 $c_M=|c|$ をManin定数とする。以後、必要なら $\omega_{E_f}$ の符号を変更して $c=c_M>0$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd12-manin -->
**定義の確認**。レベル11の最適商については、参考文献[2] 定理2.2、2.3、2.5 を用いて値まで確かめられます。定理2.2で $c_M$ は正整数。素因数 $p$ があれば定理2.5により $p\mid11$、従って $p=11$ です。一方定理2.3は $p^2\mid4N=44$ を要求します。$121$ は44を割らないので素因数はなく、$c_M=1$ です。ここでは $N=11$ かつ最適商であるという仮定を使いました。従って符号を選んだ微分は $\phi_f^*\omega_{E_f}=\eta_f$ です。
<!-- definition-example-end -->

一般の最適商の $c_M$ が整数であることは Edixhoven の定理（参考文献[2] 定理2.2）であり、解析的な積分計算だけからは従いません。Manin 予想は最適商の $c_M=1$ を主張するものです。半安定の場合には Česnavičius による証明があります（参考文献[3]）。2026年10月19日付のプレプリント（参考文献[4]、定理1.1）は一般の場合の証明を主張しています。本講の計算ではこの一般形を仮定せず、上の確立済みの条件を使います。

非最適な写像を使う場合には、同じ式の係数が写像によって変化するので注意が必要です。例えば固定した曲線 $E$ が $E_f$ と異なる場合、上の存在定理で得る同種写像 $\psi:E_f\to E$ を合成して

$$
\phi=\psi\circ\phi_f
$$

とします。$E$ の不変微分の引き戻し $\psi^*\omega_E$ も非零不変微分なので、ある $k\in\mathbb Q^\times$ によって $k\omega_{E_f}$ と書けます。すると

$$
\phi^*\omega_E
=\phi_f^*(\psi^*\omega_E)
=k c_M\eta_f.
$$

この係数は最適商の $c_M$ そのものとは限りません。写像 $\phi$ も $\infty$ を $O_E$ に送る有理数体上の非定数射なので、[MF8のmodular parametrization](../../MF/MF8/index.md#def-mf8-modular-parametrization) の条件を満たします。

[周期条件による積分写像](#thm-bsd12-integral-map) を $\beta=c_M\eta_f$、$b=\infty$ に適用すれば

$$
\phi_f(P)=\left[c_M\int_\infty^P\eta_f\right]
\quad\bmod\Lambda_{\omega_{E_f}}.
$$

ここでは周期条件は既に存在する $\phi_f$ から従います。任意のカスプ形式について、その一つの微分の周期群が格子になると仮定してはいけません。Jacobianの全微分を一緒に扱う格子定理と、個々の微分に対する最適商の存在は別の結果です。

カスプ $\infty$ の周りで原点の一様化座標を $z$ とすれば、

$$
z(q)=c_M\sum_{n\ge1}\frac{a_n}{n}q^n.
$$

ここで $z(q)$ は原点の近傍に選んだ積分の持ち上げです。プライムは $q$ による微分なので、$z'(0)=(dz/dq)(0)=c_M\ne0$ であり、このカスプでは局所的に逆写像を持ちます。最適写像の全体の次数が1とは限りません。局所次数が1という情報だけで全域での逆写像を結論できないからです。

## 5. 写像の次数と微分係数を分離する

非定数の正則写像 $\phi$ が連結コンパクト Riemann 面から別の連結コンパクト Riemann 面へ向かうと、像は開集合かつ閉集合なので全射です。各点の逆像は孤立しコンパクトなので有限です。局所座標で写像を $w=a z^e+\cdots$（$a\ne0,\ e\ge1$）と書いたとき、$e$ をその点の局所次数とします。$e>1$ なら分岐しています。分岐点は導関数の孤立零点で、コンパクト性により有限です。その像を分岐値と呼びます。

<a id="def-bsd12-modular-degree"></a>

<!-- formal-statement-start -->
> **定義（最適写像のモジュラー次数）**
> 連結コンパクト Riemann 面の間の非定数正則写像 $\phi$ の分岐値でない点 $Q$ に対し、逆像の点の個数を $d=\deg\phi$ とする。
> 特に最適写像 $\phi_f:X_0(N)\to E_f$ のこの正整数を $E_f$ のモジュラー次数とする。
<!-- formal-statement-end -->

逆像数が $Q$ によらないことは、分岐値以外では各逆像点の周りで逆関数が存在し、コンパクト性によってその外側から新たな逆像が現れないことから分かります。従って逆像数は局所一定です。連結曲面から有限個の点を除いた空間は、経路を小円板内で迂回させられるので連結です。よって全域で同じ整数になります。代数曲線の非定数射では標数0における一般のファイバーの点数が関数体拡大の次数と一致するという事実を用いれば、これは [EC4の射の次数](../../EC/EC4/index.md#def-ec4-degree) の数え方とも一致します。

<!-- definition-example-start: def-bsd12-modular-degree -->
**定義の確認**。$X_0(11)$ は種数1であり、その基点付きJacobian写像は同型です（種数1のコンパクト Riemann 面の古典的な一様化を用いると、第2節のトーラスの定義確認と同じ恒等写像になります）。レベル11の最適商写像も第3節で同型と確認しました。合成 $\phi_f$ の各逆像は1点で局所次数1なので $d=1$ です。一方、同じ複素トーラス上で写像を $[2]\circ\phi_f$ に変えれば任意の逆像は4点になり次数4です。後者は最適写像そのものではありません。
<!-- definition-example-end -->

[複素周期面積](../BSD7/index.md#def-bsd7-complex-period-area) を $A_E=A_{\mathbb C}(E,\omega_E)$ と書きます。これとは別に、モジュラー曲線側の正の積分

$$
B_f=\frac{i}{2}\int_{X_0(N)(\mathbb C)}
\eta_f\wedge\overline{\eta_f}
$$

を考えます。局所座標 $z=x+iy$ で $\eta_f=h(z)dz$ とすると共役微分は $\overline{\eta_f}=\overline{h(z)}d\bar z$ です。$dz=dx+i\,dy$、$d\bar z=dx-i\,dy$ と外積の交代性から

$$
\frac{i}{2}\eta_f\wedge\overline{\eta_f}
=\frac{i}{2}|h(z)|^2(-2i\,dx\wedge dy)
=|h(z)|^2dx\wedge dy.
$$

コンパクト性から積分は有限であり、$\eta_f\not\equiv0$ なので正です。

<a id="thm-bsd12-degree-area"></a>

<!-- formal-statement-start -->
> **定理（引き戻し微分による次数の面積公式）**
> $X=X_0(N)$、$E$ を複素楕円曲線とし、非定数正則写像 $\phi:X\to E$ が非零不変微分 $\omega_E$ に対し $\phi^*\omega_E=c\eta_f$ を満たすとする。$d=\deg\phi$、$A_E,B_f$ を上で定めた積分とすると、

$$
d A_E=|c|^2 B_f.
$$

> 特に最適写像で $c=c_M>0$ を選んだ場合、$d/c_M^2=B_f/A_E$ である。
<!-- formal-statement-end -->

### 証明の見取り図

面積形式の引き戻しでは微分の定数倍が絶対値の二乗として現れます。他方、分岐値を除いた部分では $d$ 枚の局所逆写像があるので、積分は次数倍になります。両者を比較します。

<!-- proof-start -->
### 証明

$\mu=(i/2)\omega_E\wedge\bar\omega_E$ とします。引き戻しは外積と共役に可換なので、

$$
\begin{aligned}
\phi^*\mu
&=\frac{i}{2}\phi^*\omega_E
  \wedge\overline{\phi^*\omega_E}\\
&=|c|^2\frac{i}{2}\eta_f\wedge\overline{\eta_f}.
\end{aligned}
$$

一方、分岐値の有限集合を $S$ とします。$E\setminus S$ の各十分小さい座標円板 $U$ は $d$ 個の円板 $U_1,\dots,U_d$ で覆われ、各 $\phi|_{U_j}$ は双正則です。正則な座標変換は向きを保つので、変数変換で

$$
\int_{U_j}\phi^*\mu=\int_U\mu
$$

となります。従って $U$ の全逆像では右辺の $d$ 倍です。可算個のこのような円板で $E\setminus S$ を覆い、既出の円板を順に差し引いて互いに素な可測部分に分ければ、積分の加法性により全体でも $d$ 倍となります。

$S$ と $\phi^{-1}(S)$ は有限点集合であり、滑らかな面積形式の積分では測度零です。従ってそれらを戻しても積分値は変わりません。以上から

$$
\int_X\phi^*\mu=d\int_E\mu=dA_E.
$$

先の微分の計算で左辺は $|c|^2B_f$ です。$A_E>0$ なので割って結論を得ます。
<!-- proof-end -->

### 写像を変更すると何が変わるか

$\phi$ を $[m]\circ\phi$（$m$ は非零整数）へ替え、行き先の曲線と微分は固定します。[逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization) により $[m]$ は $[z]\mapsto[mz]$ です。微分 $dz$ の引き戻しは $m\,dz$、核は $(\frac1m\Lambda_\omega)/\Lambda_\omega$ の $m^2$ 点です。

従って新しい微分係数は $mc$ です。[倍数写像の次数](../../EC/EC4/index.md#thm-ec4-multiplication-degree) と同じく、分岐しない一般の点の $[m]$ による逆像は $m^2$ 点です。各点の $\phi$ による逆像が $d$ 点となるように分岐値の像を避ければ、新しい次数は

$$
d_{\mathrm{new}}=m^2d
$$

になります。

たとえば $m=3$ で係数は3倍、次数は9倍ですが、$d/|c|^2$ は変わりません。これは [面積公式](#thm-bsd12-degree-area) の右辺 $B_f/A_E$ が曲線と微分を固定したままでは変わらないこととも一致します。

### 最適商と周期の全射性

最適商の連結な核が周期に対して何を意味するかを確認しましょう。

<a id="prop-bsd12-optimal-periods"></a>

<!-- formal-statement-start -->
> **命題（最適写像の周期群）**
> 最適写像 $\phi_f$ に対し、符号を選んで $\phi_f^*\omega_{E_f}=c_M\eta_f$ とする。このとき

$$
\left\{\int_\gamma c_M\eta_f:
\gamma\text{ は }X_0(N)(\mathbb C)\text{ 上の閉路}\right\}
=\Lambda_{\omega_{E_f}}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

最適商をJacobianの周期格子からの線形写像として見ます。もし像の周期格子が真部分群なら、核が異なる成分に分かれてしまいます。

<!-- proof-start -->
### 証明

$X=X_0(N)(\mathbb C)$、$\beta=c_M\eta_f$、$\Lambda=\Lambda_{\omega_{E_f}}$ と書きます。[周期条件による積分写像](#thm-bsd12-integral-map) で得た評価写像 $e_\beta:V^*\to\mathbb C$ は $\beta\ne0$ だから全射線形写像です。その誘導準同型 $v:J(X)\to E_f(\mathbb C)$ は $v\circ j_\infty=\phi_f$ を満たします。

$v=u_f$ であることを確認します。差を $h=v-u_f$ と置くと、これは正則群準同型であり、$h\circ j_\infty=0$ です。

正則群準同型の微分は原点での微分によって決まります。実際、任意の点 $x$ で、原点近傍の点 $t$ を加えれば

$$
h(x+t)=h(x)+h(t).
$$

トーラスの局所座標を平行移動でそろえ、$t=0$ で微分すると、$dh_x=dh_0$ となります。

原点での微分を $D:V^*\to\mathbb C$ とします。双対性によりある $\alpha\in V$ が存在し、$D(\ell)=\ell(\alpha)$ です。

第2節の局所原始関数による $j_\infty$ の表示を、任意の座標円板の複素座標 $z$ で微分します。ここでは閉路に用いた記号 $\gamma$ と区別して、各正則微分を $\xi=g_\xi(z)dz$ と書きます。

局所的に持ち上げた積分写像の $z$ による導関数は、各 $\xi$ に対して原始関数を微分するので汎関数 $\xi\mapsto g_\xi(z)$ です。これに $D$ を作用させれば

$$
D\bigl(\xi\mapsto g_\xi(z)\bigr)=g_\alpha(z).
$$

ところが $h\circ j_\infty=0$ なので、連鎖律と $dh_x=D$ から左辺は各座標円板で恒等的に零です。従って $g_\alpha(z)=0$ が全ての座標円板で成り立ち、$\alpha=0$、よって $D=0$ です。

微分が全域で零の正則写像は各座標近傍で定数です。定義域の連結性と $h(0)=0$ により $h=0$、従って $v=u_f$ です。

次に $\ker v$ の点 $[\ell]$ は $e_\beta(\ell)\in\Lambda$ を満たします。写像

$$
\ker v\longrightarrow\Lambda/e_\beta(L_X),
\qquad
[\ell]\longmapsto[e_\beta(\ell)]
$$

は代表の選択によらず、$e_\beta$ の全射性により全射です。行き先を離散位相で考えればこの写像は連続です。実際、局所的にトーラスの商を持ち上げたとき $e_\beta(\ell)$ は離散集合 $\Lambda$ 内で連続に変わるため局所一定です。

$u_f$ は連結な核を持つので、連結空間の連続像である上の離散集合は一点でなければなりません。よって $\Lambda=e_\beta(L_X)$。周期群の定義により、これは主張そのものです。
<!-- proof-end -->

この命題により、最適写像では $\eta_f$ の全閉路周期を集めて $c_M$ 倍すれば $\omega_{E_f}$ の周期格子が得られます。ただし一つの経路積分が必ず格子の基底となるわけではありません。実周期については [BSD7の実成分数と格子の基本周期](../BSD7/index.md#prop-bsd7-real-lattice) を用いて、全実点上の積分と基本周期をさらに区別する必要があります。

## 6. 演習

<a id="bsd12-a1"></a>

### A1. カスプでの積分を計算する

- Level: A

局所的に $f(q)=q+3q^2-2q^3+O(q^4)$ とする。$\eta_f$ とその原始関数（定数項0）を3次まで求めよ。

<!-- solution-start -->
### 詳細解答

$q=e^{2\pi i\tau}$ より $dq/d\tau=2\pi i q$。$q\ne0$ で $d\tau=dq/(2\pi i q)$ と書き直し、係数を $q=0$ に正則に延長すると

$$
\eta_f=\frac{f(q)}q\,dq
=(1+3q-2q^2+O(q^3))dq.
$$

$1,3q,-2q^2$ を項別積分して

$$
\int_0^q\eta_f=q+\frac32q^2-\frac23q^3+O(q^4).
$$

原始関数の一次係数は1です。$f$ 自体を $dq$ に掛けるのではなく、$q$ で割る必要があります。
<!-- solution-end -->

<a id="bsd12-a2"></a>

### A2. 経路の違いを判定する

- Level: A

$X=\mathbb C/(\mathbb Z+3i\mathbb Z)$、$b=[0]$ とする。$V=\mathbb C dz$ として、点 $P=[1/4+i]$ への二つの持ち上げの終点が $1/4+i$ と $5/4-2i$ である。両者が同じ積分写像の値を与えるか判定せよ。

<!-- solution-start -->
### 詳細解答

[基点付き積分写像](#def-bsd12-jacobian) の定義では $dz$ での評価を座標として使います。各経路の積分値は持ち上げた終点と始点0の差なので、それぞれ $1/4+i$ と $5/4-2i$ です。差は

$$
(5/4-2i)-(1/4+i)=1-3i\in\mathbb Z+3i\mathbb Z.
$$

この格子は閉路の終点の差全体です。従って同じ剰余類を与えます。
<!-- solution-end -->

<a id="bsd12-a3"></a>

### A3. どちらが連結核か

- Level: A

複素トーラス $T=\mathbb C/(\mathbb Z+i\mathbb Z)$ の積 $T\times T$ から $T$ への写像 $u(x,y)=x$ と $v(x,y)=2x$ を考える。両者の核を求め、どちらが連結か判定せよ。

<!-- solution-start -->
### 詳細解答

$u(x,y)=0$ は $x=0$ と同値で、$y$ は任意なので $\ker u=\{0\}\times T$ は連結です。$v$ の場合は $2x=0$ です。$x=[z]$ とすれば $2z\in\mathbb Z+i\mathbb Z$。整数係数を法2で取れば

$$
x\in\{[0],[1/2],[i/2],[(1+i)/2]\}.
$$

従って $\ker v$ はこの4点それぞれと $T$ の積の互いに素な和です。4個の連結成分を持ち、連結ではありません。両者とも全射なので、全射性だけで最適性は判定できません。
<!-- solution-end -->

<a id="bsd12-a4"></a>

### A4. 尺度と次数を比較する

- Level: A

仮想的な正則写像について $A_E=4,\ B_f=12,\ c=2$ とする。次数を求め、$[3]$ を後から合成した場合の係数と次数を求めよ。

<!-- solution-start -->
### 詳細解答

[面積公式](#thm-bsd12-degree-area) から

$$
4d=2^2\cdot12=48,\qquad d=12.
$$

$[3]$ は座標を3倍するので微分係数は $3\cdot2=6$。[倍数写像の次数](../../EC/EC4/index.md#thm-ec4-multiplication-degree) により核の個数は9なので、合成後の次数は $9\cdot12=108$ です。面積式でも

$$
d_{\mathrm{new}}=\frac{6^2\cdot12}{4}=108
$$

となります。ここでの数値は公式の練習用であり、特定の実曲線のデータではありません。
<!-- solution-end -->

<a id="bsd12-b1"></a>

### B1. 周期条件を満たす最小の正整数

- Level: B

$X=\mathbb C/(\mathbb Z+2i\mathbb Z)$、$E=\mathbb C/(3\mathbb Z+4i\mathbb Z)$、$\omega=dz$ とする。$\beta=m\,dz$ で $m$ を正整数として、基点付き積分写像が存在する最小の $m$ を求めよ。その写像の次数も求めよ。

<!-- solution-start -->
### 詳細解答

[周期条件による積分写像](#thm-bsd12-integral-map) の必要十分条件を格子の生成元1と $2i$ に適用します。実数と純虚数をそれぞれ比較すると、

$$
\begin{aligned}
m\in3\mathbb Z+4i\mathbb Z
&\iff 3\mid m,\\
2im\in3\mathbb Z+4i\mathbb Z
&\iff 4\mid2m\iff 2\mid m.
\end{aligned}
$$

両方を満たす最小正整数は6です。写像は $[z]\mapsto[6z]$ です。

行き先の格子を6で割ると $\frac12\mathbb Z+\frac23i\mathbb Z$ です。核はこの格子を $\mathbb Z+2i\mathbb Z$ で割った群であり、実方向に2通り、虚方向に3通り、従って6点あります。非零の導関数6を持つので分岐はなく、全ての逆像が核の平行移動であり次数6です。

[周期面積の格子表示](../BSD7/index.md#prop-bsd7-complex-area) でも元の面積2、行き先の面積12で $6^2\cdot2/12=6$ となります。
<!-- solution-end -->

<a id="bsd12-b2"></a>

### B2. レベル11の微分の尺度

- Level: B

最適商のManin定数について、正整数であること、素因数 $p$ があれば $p\mid N$ かつ $p^2\mid4N$ であることを引用してよい。$N=11$ で値を求めよ。また同じ条件だけで $N=36$ でも値が1と結論できるか。

<!-- solution-start -->
### 詳細解答

$N=11$ の場合、素因数は $p\mid11$ より11しかあり得ません。しかし $p^2=121$ は $4N=44$ を割りません。従って素因数が存在せず、正整数なので1です。

$N=36$ の場合は $p\mid36$ から $p=2,3$ が候補です。$4N=144$ に対して $4\mid144$ かつ $9\mid144$ なので、どちらの素数も条件からは排除できません。この二つの必要条件だけでは1を証明できません。実際のManin定数が1でないと結論することもできません。
<!-- solution-end -->

<a id="bsd12-b3"></a>

### B3. 周期の像と核の成分

- Level: B

$T=\mathbb C/(\mathbb Z+i\mathbb Z)$ とし、$T\times T\to T$ を $(x,y)\mapsto 2x+3y$ で定める。周期格子の像を求め、核が連結であることを具体的な整数係数変換から示せ。

<!-- solution-start -->
### 詳細解答

$\Lambda=\mathbb Z+i\mathbb Z$ と置けば、積の格子 $\Lambda^2$ は線形写像 $(z,w)\mapsto2z+3w$ により $2\Lambda+3\Lambda$ へ移ります。これは $\Lambda$ に含まれ、任意の $\lambda\in\Lambda$ に対して $\lambda=2(-\lambda)+3\lambda$ なので逆包含も成立します。

次の整数係数変換を考えます。

$$
(x,y)\longmapsto (2x+3y,x+y).
$$

これは持ち上げた座標 $(z,w)$ に次の行列を作用させる写像です。行列式と逆行列は

$$
M=\begin{pmatrix}2&3\\1&1\end{pmatrix},
\quad \det M=-1,\qquad
M^{-1}=\begin{pmatrix}-1&3\\1&-2\end{pmatrix}.
$$

両行列の係数は整数なので、

$$
M(\Lambda^2)\subseteq\Lambda^2,\qquad
M^{-1}(\Lambda^2)\subseteq\Lambda^2.
$$

従って格子を法とする剰余類上でも互いに逆となり、積トーラス上の正則群同型を誘導します。

新座標 $(u,v)=(2x+3y,x+y)$ では与えられた写像は第一成分 $u$ への射影です。核は $u=0$、すなわち $\{0\}\times T$ と同型で、$T$ が連結なので核も連結です。[最適写像の周期群](#prop-bsd12-optimal-periods) の機構が具体的に見える例です。
<!-- solution-end -->

<a id="bsd12-b4"></a>

### B4. 局所次数は何を教えるか

- Level: B

非定数正則写像の局所座標で $w=z^3(1+z)$、行き先の微分が $dw$ であるとする。引き戻しの零点次数と写像の局所次数を求めよ。また正規化newformに対応する最適写像でカスプ $\infty$ が分岐点でない理由を説明せよ。

<!-- solution-start -->
### 詳細解答

$w=z^3+z^4$ なので、引き戻し微分は連鎖律により $(dw/dz)dz$ です。$z$ について微分すると

$$
dw=(3z^2+4z^3)dz=z^2(3+4z)dz.
$$

係数の最初の非零項は $3z^2$ だから零点次数2です。一方、写像そのものの最初の非零項は $z^3$ なので局所次数3です。

最適写像では [Manin定数の定義](#def-bsd12-manin) で $\phi_f^*\omega=c_M\eta_f$ です。[カスプ幅の公式](../../MF/MF4/index.md#prop-mf4-width-formula) と第1節の規格化により $\eta_f=(1+O(q))dq$ です。[逆一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization) で行き先の微分を $dz$ にすると

$$
\frac{dz}{dq}=c_M(1+O(q)).
$$

$c_M\ne0$ だから $q=0$ で導関数は非零です。従って局所次数1、分岐していません。
<!-- solution-end -->

<a id="bsd12-c1"></a>

### C1. 積分・周期格子・次数を一つにつなぐ

- Level: C

計算模型として、あるモジュラー形式に対応する $\eta_f$ の全閉路周期群が $L_f=\mathbb Z+2i\mathbb Z$ であり、$B_f=10$ とする。行き先の楕円曲線の不変微分の周期格子は $\Lambda=2\mathbb Z+4i\mathbb Z$ とする。正の係数 $c$ を持つ写像が最適写像そのものである場合の $c$ と次数を求めよ。その写像を $[2]$ と合成した場合、周期群、次数、面積比を計算せよ。

<!-- solution-start -->
### 詳細解答

[最適写像の周期群](#prop-bsd12-optimal-periods) によれば最適性から $cL_f=\Lambda$ です。

正実数 $c$ に対し $cL_f$ の実軸上の最小正元は $c$、$\Lambda$ では2です。従って

$$
c=2,\qquad 2ic=4i.
$$

虚軸の周期も一致します。

[複素周期面積の格子表示](../BSD7/index.md#prop-bsd7-complex-area) に基底 $2,4i$ を代入して

$$
A_E=|\operatorname{Im}(2\cdot4i)|=8.
$$

[面積公式](#thm-bsd12-degree-area) で $8d=2^2\cdot10=40$、従って $d=5$ です。

$[2]$ の合成では微分係数は4、次数は $4d=20$ になります。新しい引き戻し微分の閉路周期群は

$$
4L_f=4\mathbb Z+8i\mathbb Z
\subsetneq2\mathbb Z+4i\mathbb Z.
$$

指数は実方向に2、虚方向に2の積で4です。元の写像では周期群は全格子でしたが、合成後には真部分格子になったため最適商の連結核の条件を満たしません。

最後に面積比は

$$
\frac{B_f}{A_E}=\frac{10}{8}=\frac54,
\qquad
\frac5{2^2}=\frac{20}{4^2}=\frac54.
$$

従って写像の次数と微分係数は異なってもこの比は一定です。この問題は周期・積分・次数の関係を検算する仮想入力です。ここでの最適性は連結核から得られる周期群の等式をモデル化した条件であり、実際の最適楕円曲線のManin定数が2となる例を主張しているのではありません。
<!-- solution-end -->

## 7. 次講への接続

モジュラー曲線の点 $(A,C)$ を、カスプ $\infty$ を原点に送る写像で固定曲線 $E_f$ に移せるようになりました。次の問題は、どのような $(A,C)$ を選べば代数的で、特定の数体で定義される点が得られるかです。BSD13では虚二次体と複素乗法を利用してそのような点を選び、Heegner仮定と環類体を扱います。今回の微分規格化と写像次数は後の高さ公式で別々の量として現れます。

## 参考文献

- [1] [Encyclopedia of Mathematics, Jacobi variety](https://encyclopediaofmath.org/wiki/Jacobi_variety) — 周期格子定理と複素Jacobianの表示。種数1の一様化と代数的Jacobianの一般構成も古典的な外部入力とする。
- [2] A. Agashe, K. Ribet, W. A. Stein, [The Manin Constant, §2, Optimal Elliptic Curve Quotients](https://wstein.org/papers/ars-manin/html/node2.html), 2006 — newformからの最適商、Hecke固有微分の比例、定理2.2（Edixhoven）、2.3（Mazur）、2.5（Abbes–Ullmo）。

- [3] K. Česnavičius, [The Manin constant in the semistable case](https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/manin-constant-in-the-semistable-case/42D5D9E3E5F758E35C12E5FB5BA1781E), Compositio Mathematica 154 (2018), 1889–1920 — 半安定の場合。
- [4] Z. Chi, S. Liu, P. Nie, [On The Manin Constant](https://arxiv.org/abs/2610.25672), 2026-10-19, 定理1.1 — 一般の場合の証明主張（プレプリント）。
