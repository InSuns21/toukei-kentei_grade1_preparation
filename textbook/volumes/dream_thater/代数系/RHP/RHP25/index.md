# RHP25 円分塔とSelmer窓

<!-- definition-example-audit: strict -->

## 1. 一つの塔から動く体の族へ

前講の[Tate twistの局所消失群](../RHP24/index.md#def-rhp24-sha-twist)は局所的に消える大域類を数えた。本講の問いは、その群の大きさをどれだけ一様に抑えられるかである。合同の分母は一つの素数だけから生じるとは限らない。各素数の長さを対数で重み付けし、全素数で足し合わせる必要がある。

係数素数を $\ell$、twistの指数を整数 $j\ge1$ とする。[Tate twist](../RHP24/index.md#def-rhp24-tate-twist)の係数 $M_j=(\mathbb Q_\ell/\mathbb Z_\ell)(-j)$ は離散加群で、円分指標 $\chi$ による作用は $g a=\chi(g)^{-j}a$ である。数体 $F$ の絶対Galois群を $G_F$ とし、$S_\ell(F,j)=\operatorname{Sha}_\ell(F,j)$ と書く。すなわち $H^1(G_F,M_j)$ のうち、$\ell$ 上の分解群 $D_v$ と全有限素点の惰性群 $I_v$ への制限が零となる類の群である。

有限Abel $\ell$ 群 $B$ の $\mathbb Z_\ell$ 上の長さ $L_\ell(B)$ は、単純な商を持つ部分加群の列（組成列）の商の個数である。各商は $\mathbb F_\ell$ で位数 $\ell$ なので、位数を列に沿って掛けると

$$
|B|=\ell^{L_\ell(B)},\qquad
\log|B|=L_\ell(B)\log\ell.
$$

対数は自然対数とする。$v_\ell(m)$ は非零整数 $m$ において $\ell$ が何回因数に現れるかを表す。例えば $B=\mathbb Z/\ell^2$ では $0\subset\ell B\subset B$ の二つの商がともに位数 $\ell$ なので、長さは2である。

[Iwasawaの類数成長公式](../../IWA/IWA7/index.md#thm-iwa7-class-number-growth)では、一つの数体 $F$、一つの素数 $\ell$、その $\mathbb Z_\ell$ 拡大の第 $n$ 層 $F_n$ を固定すると十分大きい $n$ で

$$
v_\ell(h(F_n))=\mu\ell^n+\lambda n+\nu
$$

となる。[Ferrero–Washingtonのμ=0定理](../../IWA/IWA7/index.md#thm-iwa7-ferrero-washington)は $F/\mathbb Q$ が有限Abel拡大で塔が円分 $\mathbb Z_\ell$ 拡大の場合に $\mu=0$ を与える。

例えば $\mu=0,\lambda=3,\nu=2$ なら適用可能な連続二層の指数の差は3で、類数の $\ell$ 部分の比は $\ell^3$ になる。

しかし定理は $\lambda=0$ も、全ての $F,\ell$ に共通する $\lambda,\nu$ や開始層も与えない。

さらに類群と捻った局所消失群を結ぶには係数と局所条件の比較が要る。

以下では円分体の有限層に戻ってその比較を行い、最後に動く体の族への一様評価を組み立てる。

## 2. 係数を変えても測る長さを変えない

$\mathcal O$ を $\mathbb Q_\ell$ の有限拡大の整数環とする。[局所体の整数環は完備な離散付値環](../../ANF/ANF11/index.md#thm-anf11-local-dvr)なので、$\mathcal O$ は有限自由 $\mathbb Z_\ell$ 加群である。

一様化元 $\pi$ は唯一の極大イデアルの生成元で、正整数 $r$ により $\ell\mathcal O=\pi^r\mathcal O$ となる。$r$ は分岐指数である。

剰余体 $\mathcal O/\pi\mathcal O$ の $\mathbb F_\ell$ 上の次元を剰余次数 $f$ といい、その位数は $\ell^f$ である。

係数を $\mathcal O\otimes_{\mathbb Z_\ell}M_j$ に拡大し、Galois群は第2因子だけに作用させる。この係数で同じ局所条件を課した群を $S_\ell(F,j;\mathcal O)$ とする。

<a id="prop-rhp25-coeff-length"></a>

<!-- formal-statement-start -->
> **命題（局所消失群の係数拡大と正規化長さ）**
>
> 数体 $F$、素数 $\ell$、整数 $j\ge1$、上記整数環 $\mathcal O$ と分岐指数 $r$ に対し
>
$$
S_\ell(F,j;\mathcal O)\simeq\mathcal O\otimes_{\mathbb Z_\ell}S_\ell(F,j).
$$
>
> 右辺の $S_\ell(F,j)$ が有限なら
>
$$
\operatorname{length}_{\mathcal O} S_\ell(F,j;\mathcal O)=r L_\ell(S_\ell(F,j)).
$$
<!-- formal-statement-end -->

### 証明の見取り図

係数環を自由加群として分解すると余サイクルも局所条件も成分ごとに処理できる。長さは組成列の各因子で計算する。

<!-- proof-start -->
### 証明

$\mathcal O$ は有限自由 $\mathbb Z_\ell$ 加群なので基底を $b_1,\dots,b_d$ とする。係数上の余サイクルを $\sum b_i\otimes c_i$ と書けば、[連続1次群コホモロジー](../../IWA/IWA18/index.md#def-iwa18-h1)の条件は各 $c_i(gh)=c_i(g)+gc_i(h)$ と同値で、連続性と余境界も成分ごとに判定できる。分解群と惰性群への制限も同じ成分分解を保つ。従って局所消失群の同型が得られる。写像は $b\otimes[c]\mapsto[g\mapsto b\otimes c(g)]$ なので $\mathcal O$ 線形である。

有限群の組成列を $\mathcal O$ とテンソルする。$\mathbb Z_\ell$ 加群として $\mathcal O\simeq\mathbb Z_\ell^d$ なので、各短完全列は $d$ 個のコピーの直和となり、完全性が保たれる。各因子 $\mathbb F_\ell$ は $\mathcal O/\ell\mathcal O=\mathcal O/\pi^r\mathcal O$ に移り、$\pi^k/\pi^{k+1}$ ($0\le k<r$、各項はイデアルの商) が剰余体1個を与えるから長さは $r$。組成因子の個数を掛ければよい。
<!-- proof-end -->

例えば $\mathbb Z_\ell$ 上の群が $\mathbb Z/\ell^2\oplus\mathbb Z/\ell$ で $r=3$ なら、係数拡大後の二つの因子の長さは6と3で合計9。9を3で割ると元の長さ3になる。剰余体の位数が $\ell^f$ なら拡大後の位数は $\ell^{9f}$ であり、単に位数の対数を $\log\ell$ で割って元の長さとするのは誤りである。

## 3. 複素共役の符号

$E$ をCM体、すなわち全実体の全虚二次拡大とし、複素共役を $s$ とする。前講の共役計算では自然な作用は余サイクル $u$ に対し

$$
(Cu)(g)=(-1)^j u(s^{-1}gs)
$$

であった。係数への作用 $(-1)^j$ を含むので、引数の共役だけの作用とは符号が異なる。$s^2=1$ かつ各局所群が共役で移されることから $C^2=1$ であり $S_\ell(E,j)$ を保つ。

奇素数では[IWA8の複素共役の偶部分・奇部分](../../IWA/IWA8/index.md#def-iwa8-parity-parts)と同じ分解ができる。$a=(-1)^j$ と置く。$S^{C=a}$ は $S=S_\ell(E,j)$ のうち $Cx=ax$ を満たす元の部分加群である。次の射影を考える。

$$
P_+=\frac{1+aC}{2},\qquad P_-=\frac{1-aC}{2}.
$$

$a^2=C^2=1$ から

$$
\begin{gathered}
P_\pm^2=(1\pm2aC+C^2)/4=P_\pm,\\
P_+P_-=(1-C^2)/4=0,\qquad P_++P_-=1,\\
CP_+=aP_+,\qquad CP_-=-aP_-.
\end{gathered}
$$

逆に $Cx=\pm ax$ なら $P_\pm x=x$ なので、像と対応する符号の部分加群は一致する。従って $S_\ell(E,j)=S^{C=a}\oplus S^{C=-a}$。ここで窓の「plus」は $C=a$ であって、常に $C=1$ ではない。有限なら長さは二成分の和である。

$\ell=2$ ではこの計算の分母2が単元でない。例えば $\mathbb Z/4$ に $C=1$ を作用させると $C=1$ の部分は全体、$C=-1$ の部分は $\{0,2\}$ であり、共通部分が非零なので直和でない。2進円分塔そのものが存在しないわけではなく、[2進円分塔の分解](../../ANF/ANF22/index.md#prop-anf22-two-adic-tower)は別に構成できる。局所消失群の評価では2を独立に扱う。

## 4. 円分体の類群から見えるもの

まず $F=\mathbb Q$、$\ell$ は奇素数、$(\ell-1)\nmid j$ とする。$\mu_m$ を $m$ 乗単位根全体、$K=\mathbb Q(\mu_\ell)$、$\Delta=\operatorname{Gal}(K/\mathbb Q)$ とする。

$\omega$ は[IWA8のTeichmüller指標](../../IWA/IWA8/index.md#def-iwa8-teich-character)の法 $\ell$ 還元（$\chi\bmod\ell$）とする。

$\operatorname{Cl}(K)$ は通常のイデアル類群で、$A=\operatorname{Cl}(K)[\ell^\infty]$ はその $\ell$ べきねじれ部分群である。$B[\ell^k]$ は $\ell^k b=0$ を満たす元全体、$B[\ell^\infty]$ はこれらの和集合を表す。

$\theta=\omega^{-j}$ と置くと $M_j[\ell]$ は $1/\ell+\mathbb Z_\ell$ を基底とする1次元の $\mathbb F_\ell$ 空間で、$\Delta$ の作用は $\theta$ 倍である。

$(A/\ell A)^{(\theta)}$ は $\delta x=\theta(\delta)x$ を全ての $\delta$ で満たす部分空間である。

$A$ 上では $\theta$ の値をTeichmüller指標で持ち上げた $\widetilde\theta$ を使い、同じ条件を $\mathbb Z_\ell$ 加群上で課した部分を $A^{(\widetilde\theta)}$ と書く。

<a id="thm-rhp25-class-selmer"></a>

<!-- formal-statement-start -->
> **定理（非自明円分指標の局所消失群と類群）**
>
> 奇素数 $\ell$、整数 $j\ge1$、$(\ell-1)\nmid j$ とし、$K,A,\theta$ を上のように定める。このとき
>
$$
\dim_{\mathbb F_\ell}S_\ell(\mathbb Q,j)[\ell]
=\dim_{\mathbb F_\ell}(A/\ell A)^{(\theta)}.
$$
>
> 特に左辺の群 $S_\ell(\mathbb Q,j)$ が零であることと $A^{(\widetilde\theta)}=0$ は同値である。$\widetilde\theta$ は $\theta$ のTeichmüller持ち上げとする。
<!-- formal-statement-end -->

### 証明の見取り図

局所条件を保ったまま有限係数に移る。円分体へ制限すると余サイクルは準同型となり、類体論により類群の準同型に対応する。最後に作用の向きを確認する。

<!-- proof-start -->
### 証明

**有限係数への移行。** $D_\ell$ は $\Delta$ に全射する。実際 $\ell$ は $K$ で完全分岐する（[素数冪円分体の次数と分岐](../../ANF/ANF22/index.md#prop-anf22-prime-power-degree)）。$\theta$ が非自明なので $M_j[\ell]$ の $D_\ell$ 不変元は零。$M_j$ の非零不変元の位数が $\ell^k$ なら $\ell^{k-1}$ 倍が非零の $\ell$ ねじれ不変元となり矛盾する。よって $M_j^{D_\ell}=M_j^{G_\mathbb Q}=0$。

$A_0=M_j[\ell]$ とする。$H^1(G_\mathbb Q,A_0)\to H^1(G_\mathbb Q,M_j)[\ell]$ が同型であることを直接示す。$A_0$ 値の余サイクルが $M_j$ 値の余境界 $gb-b$ なら $\ell b$ は不変元なので零、従って $b\in A_0$ で単射となる。逆に $\ell[u]=0$ なら $\ell u(g)=gb-b$ と書ける。可除性により $\ell b'=b$ とし、$u(g)-(gb'-b')$ を取れば値は $\ell$ 倍で消えるので $A_0$ に入る。

$D_\ell$ 上でも同じ単射が成り立つ。他の有限素点の惰性群では[円分指標の非分岐性](../RHP24/index.md#prop-rhp24-unramified-zero)により $M_j$ の作用が自明なので余境界は零写像であり、係数の包含による制限類の消失は同値である。従って $S_\ell(\mathbb Q,j)[\ell]$ は有限係数 $A_0$ での同じ局所条件を満たす部分群に一致する。

**制限と降下。** $G=G_\mathbb Q,H=G_K$ とする。$H$ は $A_0$ に自明に作用する。従って余サイクルの制限は連続準同型 $f:H\to A_0$ になり

$$
f(ghg^{-1})=\theta(\bar g)f(h)
$$

を満たす。これは前講の[共役と局所消失](../RHP24/index.md#def-rhp24-sha-twist)の式

$$
u(ghg^{-1})=gu(h)+(1-ghg^{-1})u(g)
$$

で、$ghg^{-1}\in H$ が係数に自明に作用するため第2項が零になるからである。

制限が零なら余サイクルは $\Delta$ を経由する。有限群 $\Delta$ 上の余サイクル $u$ について $b=\sum_\delta u(\delta)/|\Delta|$ とすれば、和の添字を左から $\alpha$ 倍して $b=u(\alpha)+\alpha b$ を得る。従って $u(\alpha)=\alpha(-b)-(-b)$、余境界である。よって制限は単射。

逆に上の同変性を満たす $f$ を取る。各 $\alpha\in\Delta$ の持ち上げ $s_\alpha$ ($s_1=1$) を選び、$d(\alpha,\beta)=f(s_\alpha s_\beta s_{\alpha\beta}^{-1})$ と置く。$h_{\alpha,\beta}=s_\alpha s_\beta s_{\alpha\beta}^{-1}\in H$ と書く。三元の積を二通りに括ると

$$
h_{\alpha,\beta}h_{\alpha\beta,\gamma}
=(s_\alpha h_{\beta,\gamma}s_\alpha^{-1})h_{\alpha,\beta\gamma}.
$$

この両辺に $f$ を適用し、加法性と同変性を使うと

$$
d(\alpha,\beta)+d(\alpha\beta,\gamma)
=\alpha d(\beta,\gamma)+d(\alpha,\beta\gamma).
$$

$B(\alpha)=|\Delta|^{-1}\sum_\gamma d(\alpha,\gamma)$ とすると右辺最後の添字は $\Delta$ 全体を動くので

$$
d(\alpha,\beta)=\alpha B(\beta)+B(\alpha)-B(\alpha\beta).
$$

任意の $g$ は一意に $h s_\alpha$ と書けるから $u(h s_\alpha)=f(h)+B(\alpha)$ と置く。積 $(h s_\alpha)(h' s_\beta)$ の $H$ 成分に $f$ を適用すると $f(h)+\alpha f(h')+d(\alpha,\beta)$。これに $B(\alpha\beta)$ を加えれば $u(g)+g u(g')$ となる。有限個の開剰余類上で連続なので $u$ は連続余サイクルである。これで降下の全射性も示した。

**局所条件。** [素数冪円分体の非分岐性](../../ANF/ANF22/index.md#prop-anf22-prime-power-degree)により $\ell$ 以外の惰性群は円分体 $K$ 上で自明な像を持つから $H$ に含まれる。

$\ell$ 上では $D_\ell\cap H=D_\lambda$ であり、$D_\ell/D_\lambda$ の位数は $\ell-1$。

先ほどの有限群の平均による単射の証明をこの局所群にも適用すると $D_\ell$ 上の類が零であることと $f|_{D_\lambda}=0$ は同値となる。$\lambda$ は $\ell$ 上の唯一の素イデアルである。

**類群との対応。** $K$ は全虚体であり、[Hilbert類体とイデアル類群](../../ANF/ANF22/index.md#thm-anf22-hilbert-class-correspondence)から全有限素点で不分岐な有限Abel商を経由する準同型は $\operatorname{Cl}(K)$ からの準同型と一致する。

$\lambda$ は主イデアル $(1-\zeta_\ell)$ である。実際、原始 $\ell$ 乗根 $\zeta_\ell$ に対して 次の積を取る。

$$
\prod_{a=1}^{\ell-1}(1-\zeta_\ell^a)=\Phi_\ell(1)=\ell.
$$

従って $1-\zeta_\ell$ の体ノルムは $\ell$。従って生成するイデアルのノルムも $\ell$ であり、完全分岐する $\ell$ の上の唯一の素イデアル $\lambda$ と一致する。その類は零である。

[主素イデアルと完全分解](../../ANF/ANF22/index.md#prop-anf22-principal-splitting)により $D_\lambda$ の像は自明となり、この局所条件は追加の制約を課さない。

Artin写像は素イデアルの共役をFrobeniusの共役へ送るので、類群からの準同型も同じ同変条件を満たす。値域は $\ell$ 倍で消えるので $A/\ell A$ を経由する。

[IWA8の指標射影子による直和分解](../../IWA/IWA8/index.md#thm-iwa8-idempotent-decomposition)を $A/\ell A$ に適用する。別の指標 $\eta$ の成分の元 $x$ なら $f(\delta x)=\eta(\delta)f(x)=\theta(\delta)f(x)$。$\eta\ne\theta$ なら両者が異なる $\delta$ を取れて $f(x)=0$。$\theta$ 成分では任意の線形写像が条件を満たす。従って

$$
S_\ell(\mathbb Q,j)[\ell]\simeq
\operatorname{Hom}_{\mathbb F_\ell}((A/\ell A)^{(\theta)},\mathbb F_\ell).
$$

有限次元空間と双対の次元は等しい。$S_\ell(\mathbb Q,j)$ は $\ell$ べきねじれ群である（連続余サイクルはコンパクト群から離散群への写像なので像が有限）。ゆえに非零なら非零の $\ell$ ねじれ元を持つ。また指標射影子は $\ell$ による商と可換なので $(A/\ell A)^{(\theta)}=A^{(\widetilde\theta)}/\ell A^{(\widetilde\theta)}$。有限 $\ell$ 群が $\ell$ 倍で全射なら繰り返し $\ell^m$ 倍も全射、十分大きい $m$ で零となるため群は零。これで最後の同値も従う。
<!-- proof-end -->

Vandiver予想は奇素数 $\ell$ に対し $\mathbb Q(\mu_\ell)$ の最大実部分体の類数を $\ell$ が割らないという主張である。[実部分体のp部分類群と偶部分](../../IWA/IWA8/index.md#thm-iwa8-plus-real-class)によればこれは $A^+=0$ と同値。

偶数 $j$ なら $\theta(-1)=1$ なので上の定理は偶成分を調べる。

自明指標の成分は零である。

実際全Galois共役の和は有理数体へのイデアルノルムを延長した類であり、有理数体の類群は零である。

不変元ではこの和が $(\ell-1)x$ となり、$\ell-1$ は単元なので $x=0$。

従って $2\le j\le\ell-3$ の偶数を全て調べれば全偶指標を尽くす。

群の位数に上界があることと、群が零であることは異なる。

## 5. 動く体に対する窓

原稿§17.3の設定を固定する。$\psi_0$ を導手 $N_0$ の原始Dirichlet指標、$0<\varepsilon<1/52$ とする。$Y_0\ge2$ に対して窓を作る補助素数の組 $(q,d)$ は

$$
q\equiv3\pmod8,\quad
\frac12Y_0^{\varepsilon/5}<\log q\le Y_0^{\varepsilon/5},
$$

$$
d\equiv7\pmod{16},\quad
\frac12Y_0^{\varepsilon/5}\log^2Y_0<\log d\le Y_0^{\varepsilon/5}\log^2Y_0
$$

と $q\mid d+1$、さらに全ての奇素数 $p\le Y_0^{\varepsilon/5}$ について $p\mid d+1$ を満たすものとする。存在は本講では仮定する。

実数 $x\ge2$ に対する整数値関数 $k(x)$ を $x^{2+8\varepsilon}\le2^{k(x)}\le2x^{2+8\varepsilon}$ と選ぶ。例えば $k(x)=\lceil(2+8\varepsilon)\log_2 x\rceil$ である。天井関数により

$$
(2+8\varepsilon)\log_2 x\le k(x)<(2+8\varepsilon)\log_2 x+1
$$

となり、2を底として冪を取れば要求した両側の不等式を満たす。

$N=\operatorname{lcm}(2^{k(x)+2},N_0,q,d)$ と置く。

[円分体のGalois群](../../../幾何系/SQC/SQC5/index.md#prop-sqc5-cyclotomic-galois)により法 $N$ の単元 $b$ は $\zeta_N\mapsto\zeta_N^b$ という自己同型を表す。$E(x)$ は $\mathbb Q(\mu_N)$ の部分体で、固定する部分群は法 $N$ の単元 $b$ のうち

$$
b\equiv\pm1\bmod 2^{k(x)+2},\quad
\psi_0(b)=1,\quad
\left(\frac bq\right)=\left(\frac bd\right)=1
$$

を満たすものからなる。括弧はLegendre記号で、単元が各素数を法として平方なら1、そうでなければ $-1$ となる。条件は群準同型の核または部分群への逆像の交わりなので部分群である。$q\equiv3\bmod4$ から $-1$ はこの部分群に入らず、従って $E(x)$ は全実ではないAbel数体で、複素共役の固定体は全実、指数2なのでCM体となる。

$t(x)=\lfloor x^{401}\rfloor$ とする。各 $1\le j<t(x)$ の局所消失群の位数を全素数で掛ける代わりに、その対数を足して総費用を測る。こうして得た費用の上界が、一点だけでなくある連続した実数区間の全点で成立することを窓での評価と呼ぶ。無限群または発散する和があれば費用を $+\infty$ とする。

<a id="def-rhp25-window-cost"></a>

<!-- formal-statement-start -->
> **定義（Selmer窓の総費用）**
>
> 数体 $E$、整数 $t\ge2$ に対し
>
$$
W(E,t)=\sum_{\ell\ \mathrm{prime}}\log\ell
\sum_{1\le j<t} L_\ell(S_\ell(E,j)).
$$
>
> 全ての項が有限で和が収束する場合に有限値を取る。スケール $X$ の窓での一様評価とは、定数 $J\ge2$ と閾値 $X_0$ が先に決まり、各 $X\ge X_0$ と各補助素数対（$Y_0=X^{1/J}$）についてある $Y\in[X^{1/J},X^{1/2}]$ が存在し、全ての $x\in[Y,Y^2]$ で
>
$$
W(E(x),t(x))\le\exp(x^\varepsilon/2)
$$
>
> となることである。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp25-window-cost -->
**定義の確認**

模型として各 $x\in[Y,Y^2]$ で $t(x)\ge3$、$S_2(E(x),1)=\mathbb Z/4$、$S_3(E(x),2)=\mathbb Z/3$ とし、残り全ての群を零と仮定する。全項は有限、非零項が二つだけなので収束し、$W=2\log2+\log3=\log12$。$\exp(Y^\varepsilon/2)\ge\log12$ なら $x\ge Y$ により窓の全点で条件が成立する。これは実在する数体の群を断定する例でなく、費用の計算と量化の模型である。特定の点だけ群が有限であっても、他の点で無限群が生じればその窓は使えない。
<!-- definition-example-end -->

固定稿では $J\ge1$ と書かれるが、$X>1$ で空でない区間を得るには $1/J\le1/2$、すなわち $J\ge2$ が必要である。以下は窓が実際に選べるという仮定のもとで議論する。

## 6. 三つの費用を組み立てる

$E=E(x)$ の導手を $f$（$E\subset\mathbb Q(\mu_f)$ となる最小の正整数）、次数を $n$、$\psi_0$ の位数を $o$ とする。奇素数について第3節の二成分の対数重み付き長さを $W_+,W_-$、2進部分の長さの和を $B_2$ と書く。具体的には、第3節の自然な複素共役作用 $C$ をここでは $C_{\mathrm{conj}}$ と書いて

$$
\begin{gathered}
W_\pm=\sum_{\ell\ \mathrm{odd\ prime}}\log\ell
\sum_{1\le j<t}L_\ell(S_\ell(E,j)^{C_{\mathrm{conj}}=\pm(-1)^j}),\\
B_2=\sum_{1\le j<t}L_2(S_2(E,j)).
\end{gathered}
$$

全て有限なら

$$
W(E,t)=(\log2)B_2+W_++W_-.
$$

原稿の入力は大きく次の二種類である。

- 同じ窓の全点で $B_2\le e^{x^{4\varepsilon/5}}$、$W_+\le(ft)^C+C e^{x^{4\varepsilon/5}}$。
- $W_-\le3nt^2\log(tf)+C_-\sum_{\ell\mid o,\ \ell\text{ odd}}\ell n^2t^2\log^2(t\ell f)$。

ここで各上界は対象の全群の有限性も含む。第一の入力は例外素数とplus側の保型性・変形・コホモロジーを必要とする。第二は原稿ではStickelberger型評価、Gauss和のEuler systemに由来する。固定された塔の $\mu=0$ はこの二つの一様評価の代わりにならない。[円分岩澤主予想](../../IWA/IWA16/index.md#thm-iwa16-main-conjecture)も対象の指標と特殊値の対応を照合して用いる必要がある。

<a id="prop-rhp25-window-assembly"></a>

<!-- formal-statement-start -->
> **命題（三成分評価からの窓の組立て）**
>
> 第5節のデータに対し同一の窓の全点で直前の二種類の上界が成立し、非負定数 $C,C_-$ が $x,X,q,d$ に依存しないとする。このとき十分大きい $X$ に対して同じ窓で $W(E(x),t(x))\le\exp(x^\varepsilon/2)$ が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

導手と次数を補助素数のサイズで抑え、多項式の費用を指数関数の費用に直す。各項の指数の次数が $\varepsilon$ 未満であることを使う。

<!-- proof-start -->
### 証明

$Y_0=X^{1/J}$ と置く。補助素数の上界から

$$
\log(qd)\le Y_0^{\varepsilon/5}(1+\log^2Y_0)
\le Y_0^{\varepsilon/4}\le x^{\varepsilon/4}
$$

が十分大きい $Y_0$ で成り立つ。中間の不等式は $(1+\log^2Y_0)/Y_0^{\varepsilon/20}\to0$ による。$2^{k(x)+2}\le8x^{2+8\varepsilon}$、$t\le x^{401}$、$f\le N$、$n\le\varphi(f)\le f$（[円分体のGalois群](../../../幾何系/SQC/SQC5/index.md#prop-sqc5-cyclotomic-galois)、$f=1,2$ では円分体は有理数体）だから

$$
\log(ft)\le\log(8N_0)+(403+8\varepsilon)\log x+x^{\varepsilon/4}
\le2x^{\varepsilon/4}.
$$

最後の閾値は $\psi_0,\varepsilon$ のみに依存する。$y=ft\ge2$ と置くと $3nt^2\log(tf)\le3y^3$（$n\le f$、$\log y\le y$）。また $\log^2 z\le z$ ($z\ge1$) である。実際、$u=\log z\ge0$ とおくと $\log^2 z/z=u^2e^{-u}$ であり、$u$ で微分すると $u(2-u)e^{-u}$。最大値は $u=2$ での $4/e^2<1$ となる。よって

$$
\ell n^2t^2\log^2(t\ell f)\le \ell^2 y^3\le o^2 y^3.
$$

$o$ の素因数は高々 $o$ 個。従って $W_-\le(3+C_-o^3)y^3$。三成分を足すと

$$
W(E,t)\le(\log2+C)e^{x^{4\varepsilon/5}}
+e^{2Cx^{\varepsilon/4}}
+(3+C_-o^3)e^{6x^{\varepsilon/4}}.
$$

各項を $\exp(x^\varepsilon/2)$ で割る。例えば第一項は $(\log2+C)\exp(-x^\varepsilon(1/2-x^{-\varepsilon/5}))\to0$。第二・第三項も $x^{\varepsilon/4}/x^\varepsilon=x^{-3\varepsilon/4}\to0$ から零に収束する。従って一定の閾値以上では各比が $1/3$ 以下となる。$x\ge Y\ge X^{1/J}$ なので $X$ を一度大きくすれば窓全体がその閾値を超え、同時に主張が成立する。
<!-- proof-end -->

## 7. OneCharとCountはなぜ分母の積を抑えるのか

### 指標への分解と例外素数

$E/\mathbb Q$ を有限Abel拡大、$\Gamma=\operatorname{Gal}(E/\mathbb Q)$、$m=|\Gamma|$ とする。奇素数 $\ell$ が $m$ を割らず、$\mathcal O$ が全指標の値を含むと仮定する。$M=\mathcal O\otimes_{\mathbb Z_\ell}M_j$ と置く。以後この節のテンソル積は $\mathbb Z_\ell$ 上とする。指標 $\psi:\Gamma\to\mathcal O^\times$ を $G_\mathbb Q$ へ引き戻し、$M$ の作用を $\psi^{-1}$ 倍した係数を $M(\psi^{-1})$ と書く。これに前講と同じ局所条件を課す群を $S_\ell(\mathbb Q,j;\psi)$ とする。

<a id="thm-rhp25-character-selmer"></a>

<!-- formal-statement-start -->
> **定理（局所消失群の指標分解）**
>
> 上記の $E,\ell,\Gamma,\mathcal O,M$ に対して
>
$$
\mathcal O\otimes S_\ell(E,j)
\simeq\bigoplus_{\psi} S_\ell(\mathbb Q,j;\psi).
$$
>
> $E$ がCM体なら自然な複素共役の固有値 $(-1)^j$ に対応する項は $\psi(-1)=(-1)^j$ の指標である。これらの群が有限ならその正規化長さの和は $L_\ell(S_\ell(E,j)^{C=(-1)^j})$ に等しい。
<!-- formal-statement-end -->

### 証明の見取り図

各剰余類を座標とする加群に係数を取り替えると、制限条件を保持したまま下の体の余サイクルに移せる。この座標を指標の基底に変える。

<!-- proof-start -->
### 証明

$G=G_\mathbb Q,H=G_E$ とする。剰余群 $\Gamma=G/H$ 上の関数の加群 $U=\{u:\Gamma\to M\}$ に $(g u)(a)=g(u(\bar g^{-1}a))$ と作用させる（$\bar g$ は $g$ の像）。積 $gg'$ の作用は引数を $\bar g'^{-1}\bar g^{-1}a$ へ送り値に $gg'$ を作用させるので群作用である。$\Gamma$ は有限であり連続性も保つ。

$U$ 値の余サイクル $v$ を $H$ に制限して $c(h)=v(h)(1)$ とすると、$H$ は引数を動かさないので $c$ は $M$ 値の余サイクルである。逆写像を作るため各 $a\in\Gamma$ の持ち上げ $s_a\in G$（$s_1=1$）を固定し、

$$
v_c(g)(a)=s_a c(s_a^{-1}g s_{\bar g^{-1}a})
$$

と置く。括弧の引数は $H$ に属する。$b=\bar g^{-1}a,\ d=\bar g'^{-1}b$ とすれば $s_a^{-1}gg's_d=(s_a^{-1}gs_b)(s_b^{-1}g's_d)$。余サイクル条件により

$$
v_c(gg')(a)=v_c(g)(a)+g v_c(g')(b)
$$

となる。余境界 $c(h)=h z-z$ は $u(a)=s_a z$ の余境界 $gu-u$ に移る。逆に $c(h)=v(h)(1)$ から出発して $f(a)=v(s_a)(a)$ と置くと、$g s_b=s_a(s_a^{-1}gs_b)$ の両辺に $v$ を適用して

$$
v(g)(a)+g f(b)=f(a)+v_c(g)(a).
$$

従って $v-v_c=f-gf$ は余境界。この二つの計算で $H^1(G,U)\simeq H^1(H,M)$ が得られる。

局所条件を確かめる。$D$ を $G$ の分解群または惰性群とする。$D$ の $\Gamma$ 上の軌道ごとに関数加群を直和分解し、各軌道の代表 $a$ を取る。

その安定化群は $D\cap H$ である。

軌道 $T$ の代表を $a$ とし、各 $b\in T$ に $d_b\in D$（$d_a=1$、$\overline{d_b}a=b$）を選ぶ。直前の計算で $G,H,1,s_b$ をそれぞれ $D,D\cap H,a,d_b$ に読み替えると、軌道上の関数係数での余サイクルは $D\cap H$ 上の余サイクル $c_a(h)=v(h)(a)$ に対応する。具体的な逆写像は

$$
v_{c_a}(g)(b)=d_b c_a(d_b^{-1}g d_{\bar g^{-1}b})
\quad(g\in D,\ b\in T)
$$

である。括弧内は $a$ の安定化群 $D\cap H$ に入り、積の分解と余境界の計算は直前の式と同じである。大域の $v_c$ を制限した場合の代表での評価は

$$
v_c(h)(a)=s_a c(s_a^{-1}hs_a)\qquad(h\in D\cap H)
$$

となる。

従って制限が零であることは $c$ が各共役 $s_a^{-1}(D\cap H)s_a$ 上で余境界となることと同値。

分解群なら上の体の全ての対応する分解群、惰性群なら上の体の全ての対応する惰性群が得られる（同じ群が複数回現れても零条件は不変）。

ゆえに下の体と上の体で局所消失条件が一致する。

$\ell\nmid m$ だから $1/m$ が $\mathcal O$ にある。指標 $\psi$ の関数 $a\mapsto\psi(a)z$ ($z\in M$) の空間では $G$ は $\psi(\bar g)^{-1}g$ と作用する。任意の関数 $u$ に対し

$$
z_\psi=\frac1m\sum_{b\in\Gamma}\psi(b)^{-1}u(b),
\qquad
u(a)=\sum_\psi\psi(a)z_\psi
$$

となる。実際右辺に第一式を代入すると $b=a$ の項の係数は1、$b\ne a$ では指標直交和が零になる。直交和は $\Gamma$ を有限巡回群の直積に分け、各因子で[IWA8のTeichmüller指標の直交和](../../IWA/IWA8/index.md#lem-iwa8-character-orthogonality)と同じ等比和を使えば得られる。異なる根の差は $\ell$ が位数を割らないので単元である。従ってねじれ加群 $M$ にもこの逆変換が使える。局所制限はこの分解を保つので各指標成分の局所消失群の直和となる。[局所消失群の係数拡大と正規化長さ](#prop-rhp25-coeff-length)で左辺を同定する。

$\Gamma$ の元 $a_0$ による右移動 $(R_{a_0}u)(a)=u(aa_0)$ は $G$ 作用と可換。右移動した $v_c$ を $h\in H$ で評価すると

$$
(R_{a_0}v_c)(h)(1)=v_c(h)(a_0)
=s_{a_0}c(s_{a_0}^{-1}hs_{a_0}).
$$

従ってコホモロジー作用もこの共役作用に一致する。指標成分では $\psi(a_0)$ 倍となるので複素共役では $\psi(-1)$ 倍。$2$ は単元だから固有部分は係数拡大と可換し、[局所消失群の係数拡大と正規化長さ](#prop-rhp25-coeff-length)で各 $\mathcal O$ 長さの和を分岐指数 $r$ で割れば所望の長さになる。
<!-- proof-end -->

例えば $E/\mathbb Q$ が虚二次拡大で $\ell=5$ なら $\Gamma$ の二指標は自明指標と符号指標である。$j=2$ では前者が窓のplus、$j=3$ では後者がplusに入る。もし $\ell$ が $m$ を割ると逆変換の分母が単元でなくなるので、同じ議論は使えない。窓の例外素数を分ける理由の一つである。

### 跡の差と整数による制御

固定稿§17.4では虚二次体 $K$ 上の階数3のGalois表現を用いる。$\psi$ は法 $N$ のDirichlet指標をGalois群へ引き戻した有限位数指標、$\Psi=\chi^j\psi$ とし、$\Psi\oplus1\oplus\Psi^{-1}$ を比較の基準にする。補助素数 $p\ge7$ の上の素点 $w$ における幾何的Frobenius $\sigma$ で、$Q=Nw=|\mathcal O_K/w|$（ここで $Nw$ は素点のノルムで、法 $N$ との積ではない）、$z=\psi(Q)^{-1}$ とすれば基準の跡は

$$
t(z)=Q^{-j}z+1+Q^j z^{-1}.
$$

算術的Frobeniusの円分指標は $Q$、幾何的なものは逆なのでこの順序になる。ここでは $p$ は法 $N$、虚二次体 $K$ の判別式 $d_K$、係数素数 $\ell$ を割らないものとし、比較する表現も $w$ で不分岐とする。比較対象の階数3表現を $\rho$ とし、以下 $\operatorname{tr}\rho$ は $\operatorname{tr}(\rho(\sigma))$ を表す。

複素埋め込みで $|z|=1$、比較対象の3固有値の絶対値がすべて1（重みを正規化した純性の入力）なら $|\operatorname{tr}\rho|\le3$。逆三角不等式で

$$
|t(z)|\ge Q^j-1-Q^{-j}\ge7-1-1/7>3.
$$

従って差 $D_\rho=\operatorname{tr}\rho-t(z)$ は非零である。ただし、この比較だけでは適切な表現の存在も個数も整数分母も制御できない。

OneChar は指定された指標 $\psi$ と係数素数 $\ell$ ごとに、局所消失群（係数への作用を $\psi^{-1}\chi^{-j}$ としたもの）の正規化長さを有限集合の差の付値の2倍の和で抑えるという入力である。Count は指定した指標の軌道全体でその差を一つの非零整数 $N_p$ の付値で抑える入力である。固定稿の記号に従い、係数環の分岐指数を $r$、$\mathcal O$ 上の長さを $L_{\mathcal O}$ とすると、必要な不等式は

$$
\frac{L_{\mathcal O}(S_\ell(\mathbb Q,j;\psi))}{r}
\le 2\sum_{\rho\in X_\psi}v_\ell(D_\rho),
$$

$$
|N_p|_\ell\le\prod_\psi\prod_{\rho\in X_\psi}|D_\rho|_\ell .
$$

ここで $v_\ell$ は第1節の整数の付値を代数的な係数へ延長したもので、$v_\ell(\ell)=1$ と正規化する。差を含む有限拡大の一様化元の付値を1とした場合、その付値を当該拡大の分岐指数で割った値である。$|a|_\ell=\ell^{-v_\ell(a)}$ とする。

記号 $S_\ell(\mathbb Q,j;\psi)$ の係数環は $\psi$ の値を含む整数環であり、第2節の自明な係数拡大とは異なりGalois作用にも $\psi^{-1}$ が入る。

第二不等式を $-\log_\ell$ で変換すると向きが逆転する。

同じ指標集合に対してCountが適用できることを仮定する。

固定稿のCountは根の値 $z$ ごとの集合に対する主張なので、$\psi\mapsto z_\psi$ が軌道上で単射であること、または重複を含む族にも同じ整数評価が成立することが必要である。根の値が重なる場合に表現の重複を無視して積を評価してはならない。第一不等式を足して

$$
\sum_\psi \frac{L_{\mathcal O}(S_\ell(\mathbb Q,j;\psi))}{r}
\le2v_\ell(N_p)
$$

を得る。適用には固定稿のgeneric positionと、指定された局所型の表現についてのOneChar／Countが必要である。generic positionの条件は次の通りである。$\psi_{(\ell)}$ は法 $N$ の単元群を素数冪ごとの直積に分けたときの $\ell$ 成分の指標（$\ell\nmid N$ なら自明）、$\psi^\circ=\psi\psi_{(\ell)}^{-1}$ とする。$h_K$ は $K$ の類数である。

- $\ell$ は奇素数、$j\ge1$、$N$ は偶数。
- $\ell$ は $\psi$ の位数を割らず、$\psi_{(\ell)}^2=1$、$\psi(-1)=(-1)^j$。
- $K$ は虚二次体、$\ell\nmid |d_K|h_K$、$\gcd(d_K,N)=1$。
- $\ker(\chi\bmod\ell)\cap\ker\psi^\circ$ は $G_K$ に含まれない。
- $(\ell-1)\nmid 2j$。

これは一般の全指標・全素数の主張ではない。特に4番目の条件では、指標の $\ell$ 成分を除いた $\psi^\circ$ を使う。

<a id="prop-rhp25-two-primes"></a>

<!-- formal-statement-start -->
> **命題（二補助素数による付値の総和評価）**
>
> 異なる補助素数 $p,p'$、非零整数 $N_p,N_{p'}$、素数集合 $\mathcal L$ と各 $\ell\in\mathcal L$ の有限非負実数 $a_\ell$ を取る。$\ell\ne p$ で $a_\ell\le2v_\ell(N_p)$、$\ell=p\in\mathcal L$ で $a_p\le2v_p(N_{p'})$ と仮定する。このとき
>
$$
\sum_{\ell\in\mathcal L} a_\ell\log\ell
\le2\log|N_p|+2\log|N_{p'}|.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各補助素数自身で評価が使えない場合をもう一方で埋め、整数の素因数分解を使う。

<!-- proof-start -->
### 証明

有限部分集合で和を取ると

$$
\sum_{\ell\in\mathcal L_0}a_\ell\log\ell
\le2\sum_{\ell\in\mathcal L_0,\ell\ne p}v_\ell(N_p)\log\ell
+2v_p(N_{p'})\log p.
$$

非零整数 $m$ について $\log|m|=\sum_\ell v_\ell(m)\log\ell$ で、各項は非負。従って右辺は $2\log|N_p|+2\log|N_{p'}|$ 以下である。任意の有限部分集合で同じ上界なので、その上限として無限和も抑えられる。特に両整数を割らない素数の $a_\ell$ は零である。
<!-- proof-end -->

例えば $N_7=3^2\cdot5$、$N_{11}=7^3$ なら $\ell=7$ で上界6を得る。他の素数では3で4、5で2、残りは0。総和は高々 $4\log3+2\log5+6\log7=2\log45+2\log343$ である。

固定稿のCountにはさらに $|N_p|$ の大きさの評価がある。

一つの指標軌道に含まれる指標の個数を $h$ とし、定数 $c,A$ が全対象で共通で $\log|N_p|\le c h(N(j+1))^A\log p$ とする。

同じ仮定が別の補助素数 $p'$ にも成り立てば、[二補助素数による付値の総和評価](#prop-rhp25-two-primes)で合算した費用は $2ch(N(j+1))^A(\log p+\log p')$ 以下になる。

法 $N$ の指標を核が等しいものの軌道に分ける。核が $H'$ である指標が存在すれば $(\mathbb Z/N\mathbb Z)^\times/H'$ は巡回群で、その忠実な指標の個数は $\varphi([(\mathbb Z/N\mathbb Z)^\times:H'])$ である。異なる核に対応する軌道は互いに素なので、軌道の大きさ $h$ の和は高々全指標の個数 $\varphi(N)\le N$ となる。

ゆえに全軌道を足しても $h$ の代わりに $N$ を使える。

この多項式型評価を $j<t$ で足すには、各軌道の適用条件・補助素数の選択・定数が共通であることが要る。

例外素数で同じ結論が得られるとは限らない。

固定稿のOneCharには接空間への単射、交点での長さ不等式、変形環の有限性と保型性、剛性の四入力があり、同稿はこれらを未証明としている。Countについても純性による非零性だけでなく表現の個数、全指標で共通の整数、分母と高さが必要である。この節で証明したのは付値を合算する部分であって、これらの算術的入力ではない。

## 8. 弱いVandiver方向の帰結

$E\subset\mathbb Q(\mu_N)$、$\ell\nmid N$、$\ell$ 奇素数、$(\ell-1)\nmid j$ とする。

円分体 $\mathbb Q(\mu_\ell)$ と $\mathbb Q(\mu_N)$ は交わりが $\mathbb Q$ である。

実際、互いに素な $\ell,N$ では合成体が $\mathbb Q(\mu_{\ell N})$ であり、[円分体のGalois群](../../../幾何系/SQC/SQC5/index.md#prop-sqc5-cyclotomic-galois)を用いる。

法 $\ell N$ の単元は法 $\ell$ と法 $N$ の単元の組に一対一に対応するため、その次数は $\varphi(\ell)\varphi(N)$ となる（$N=1,2$ なら $\mathbb Q(\mu_N)=\mathbb Q$ なので交わりは直ちに $\mathbb Q$）。

よって合成体の次数は両体の次数の積であり、交わりの次数は1である。

従って $G_E$ の $\ell$ 乗単位根への作用は $\Delta$ 全体を動く。

第4節の不変元の議論から $M_j^{G_E}=0$ である。

<a id="prop-rhp25-restriction"></a>

<!-- formal-statement-start -->
> **命題（非自明円分指標での制限の単射）**
>
> $E\subset\mathbb Q(\mu_N)$、奇素数 $\ell\nmid N$、$j\ge1$、$(\ell-1)\nmid j$ とする。このとき制限は単射
>
$$
S_\ell(\mathbb Q,j)\hookrightarrow S_\ell(E,j)
$$
>
> を与える。
<!-- formal-statement-end -->

### 証明の見取り図

局所条件は部分群への制限で保たれる。大域類が消えたとすると不変元に値を持つ余サイクルになり、それが零であることを示す。

<!-- proof-start -->
### 証明

上の体の分解群・惰性群は下の体の対応する群との共通部分なので、余境界への制限は余境界である。従って局所条件は保たれる。

$G=G_\mathbb Q,H=G_E$ として、$[u]$ が $H$ に制限して零なら余境界を引き $u|_H=0$ とできる。$H$ は正規部分群である。任意の $h\in H,g\in G$ について $hg=g(g^{-1}hg)$ だから、余サイクル条件から $hu(g)=u(hg)=u(g)$。よって全ての $u(g)$ は $M_j^H$ に属するが、この不変群は直前の議論で零である。従って $u=0$ となり単射。
<!-- proof-end -->

[非自明円分指標での制限の単射](#prop-rhp25-restriction)と[Selmer窓の総費用](#def-rhp25-window-cost)の一様評価を合わせる。補助素数対の存在を任意に大きい $X$ で仮定し、その各 $X$ で得た $x=Y$ と $t=\lfloor x^{401}\rfloor$ を取る。$N$ の奇素因数は $N_0qd$ の素因数だけなので、任意の有限集合 $\mathcal L$（奇素数 $\ell\nmid N_0qd$）について

$$
\sum_{\ell\in\mathcal L}\sum_{\substack{1\le j<t\\(\ell-1)\nmid j}}
\log|S_\ell(\mathbb Q,j)|\le W(E(x),t)
\le e^{x^\varepsilon/2}.
$$

全項非負なので有限集合を増やしても上界が保たれる。このスケールで許された全ての奇素数と指数について、群の位数の積を

$$
P_{q,d}(t)=
\prod_{\substack{\ell\ \mathrm{odd\ prime}\\\ell\nmid N_0qd}}
\prod_{\substack{1\le j<t\\(\ell-1)\nmid j}}
|S_\ell(\mathbb Q,j)|
$$

と書く。非零の対数項は少なくとも $\log2$ であり、その和に有限上界があるので非零項は有限個である。従って積は有限な正整数で、 $\log P_{q,d}(t)\le e^{x^\varepsilon/2}$、$P_{q,d}(t)>1$ の場合にもう一度対数を取って

$$
\log\log P_{q,d}(t)\le\frac12 x^\varepsilon
\le\frac12(t+1)^{\varepsilon/401}.
$$

最後の式は $t\le x^{401}<t+1$ を用いた（端点の整数丸めを保つ）。$X\to\infty$ で $Y\ge X^{1/J}$ も無限に大きくなるので、任意に大きなスケールの列での上界となる。ただし除外する $q,d$ はスケールとともに変わり得る。$P_{q,d}(t)=1$ なら全対象群が零であり二重対数は使わずに済む。第4節の対応から偶指標の類群に関する強い制約の方向を得るが、正の上界があるだけではVandiver予想を証明したことにはならない。

別の帰結として、固定稿 §17.4 は $N=2$、虚二次体 $\mathbb Q(\sqrt{-3})$、自明指標、$p=7,p'=11$ を選ぶ。偶数 $j\ge2$、$\ell\ge5$、$(\ell-1)\nmid2j$ とする。

この体の判別式は $-3$、類数は1なので $\ell\nmid |d_K|h_K$、$\gcd(d_K,N)=1$ である。

自明指標の位数は1で全ての成分が自明、$\psi(-1)=1=(-1)^j$。

さらに3は $K$ で分岐するが $\mathbb Q(\mu_\ell)$ では非分岐なので $K$ は $\mathbb Q(\mu_\ell)$ に含まれない。これは $\ker(\chi\bmod\ell)$ が $G_K$ に含まれないことに等しく、generic positionの条件を満たす。

二補助素数はともに $30N|d_K|$ を割らない。

この設定で上の二補助素数の評価が適用できるという入力の下で、許された素数の任意の有限集合 $\mathcal L$ について

$$
\sum_{\ell\in\mathcal L}\log|S_\ell(\mathbb Q,j)|\le C(j+1)^A
$$

を得る。

これは $N=2$ と $h=1$ を代入して定数 $2c2^A(\log7+\log11)$ にまとめたものである。

自明指標では係数を捻る因子 $\psi^{-1}$ が1であり、[係数拡大と正規化長さ](#prop-rhp25-coeff-length)で元の群の長さに戻せる。

固定した $j$ に対しても全素数で無条件に消失するとはいえない。ただし、この条件付き多項式評価には具体的な消失の帰結がある。許された素数 $\ell$ について $\log\ell>C(j+1)^A$ なら、非零な有限 $\ell$ 群の位数は少なくとも $\ell$ なので

$$
\log\ell\le\log|S_\ell(\mathbb Q,j)|\le C(j+1)^A
$$

となって矛盾する。従ってこの範囲では群は零であり、[非自明円分指標の局所消失群と類群](#thm-rhp25-class-selmer)により $\omega^{-j}$ の持ち上げに対応する類群成分も零となる。小さい素数や除外条件は残り、そもそも算術的入力は仮定しているので、Vandiver予想全体の証明ではない。

以上が原稿§17.2–4のうち本講で再構成する部分である。固定稿の plus・2進入力、OneChar・Count、例外的な階数4の表現についての保型性は別の証明責務である。次講ではこの階数4の問題を取り出す。

## 9. 演習と詳細解答

<a id="ex-rhp25-a1"></a>
### A1. 固定塔の成長
- Level: A

あるAbel数体の円分 $\mathbb Z_5$ 拡大で十分大きい $n$ の類数の5進指数が $4n+3$ とする。第 $n+2$ 層と第 $n$ 層の5部分の位数の比を求め、$\mu=0$ から類群消失が従うか述べよ。

<!-- solution-start -->
[Iwasawaの類数成長公式](../../IWA/IWA7/index.md#thm-iwa7-class-number-growth)において $\mu=0$ のときの指数差は $4(n+2)+3-(4n+3)=8$。位数の比は $5^8$。$\mu=0$ でも $\lambda=4$ なので増加し、類群消失は従わない。
<!-- solution-end -->

<a id="ex-rhp25-a2"></a>
### A2. 係数長さ
- Level: A

$\ell=5$、群 $B=\mathbb Z/125\oplus\mathbb Z/5$、係数整数環の分岐指数2、剰余次数3とする。拡大後の長さと位数、正規化長さを求めよ。

<!-- solution-start -->
元の長さは $3+1=4$。[係数拡大と正規化長さ](#prop-rhp25-coeff-length)から拡大後は $2\cdot4=8$。剰余体の位数は $5^3$ なので位数は $(5^3)^8=5^{24}$。正規化長さは $8/2=4$。
<!-- solution-end -->

<a id="ex-rhp25-a3"></a>
### A3. twistと符号
- Level: A

$B=(\mathbb Z/5)^2$、$C(x,y)=(x,-y)$、$j=3$ とする。窓のplusとminus部分を求めよ。

<!-- solution-start -->
窓のplusは複素共役の固有値 $(-1)^j$、minusは固有値 $-(-1)^j$ に対応する。$j=3$ なので $(-1)^j=-1$。plusの条件 $(x,-y)=(-x,-y)$ は $2x=0$、5では2が可逆なので $x=0$。minusの条件 $(x,-y)=(x,y)$ は $2y=0$、同じ可逆性から $y=0$。従ってplusは第2成分、minusは第1成分で、長さは各1。両者の和2は元の長さと一致する。
<!-- solution-end -->

<a id="ex-rhp25-a4"></a>
### A4. Frobeniusの跡
- Level: A

$Q=7,j=2,z=-1$ の基準の跡を計算し、絶対値が3以下でないことを示せ。

<!-- solution-start -->
幾何的Frobeniusの基準跡に代入すると $-1/49+1-49=-48-1/49$。その絶対値は $48+1/49>3$。逆のFrobeniusでは二つの非自明成分が交換されるが跡の和は同じ。
<!-- solution-end -->

<a id="ex-rhp25-a5"></a>
### A5. 窓の総費用
- Level: A

ある模型で $t=4$、$\ell=2$ での長さの和が4、$\ell=7$ での長さの和が2、他は零とする。総費用と位数の積を求めよ。

<!-- solution-start -->
[Selmer窓の総費用](#def-rhp25-window-cost)により $W=4\log2+2\log7=\log(16\cdot49)=\log784$。全項は有限で非零項は二つなので位数の積は784。
<!-- solution-end -->

<a id="ex-rhp25-b1"></a>
### B1. 有限係数への移行
- Level: B

$G$ が $\ell$ べきねじれ可除群 $M$ に連続に作用し $M^G=0$ とする。$[u]\in H^1(G,M)$ が $\ell^2[u]=0$ を満たすとき、$M[\ell^2]$ 値の余サイクルに直せることと、係数包含による写像の単射を示せ。

<!-- solution-start -->
$\ell^2u(g)=gb-b$ となる $b$ が存在する。可除性から $\ell^2b'=b$ を選ぶ。$u'(g)=u(g)-(gb'-b')$ は同じ類で $\ell^2u'(g)=gb-b-gb+b=0$。従って値は $M[\ell^2]$ に属す。逆にその値域を持つ $v$ が $M$ 上で $gc-c$ なら $\ell^2 v(g)=g(\ell^2c)-\ell^2c=0$、不変元が零なので $\ell^2c=0$。同じ $c$ が有限段の余境界を与え単射となる。
<!-- solution-end -->

<a id="ex-rhp25-b2"></a>
### B2. 指標成分と双対
- Level: B

$\ell=7$ とし、ある仮想の類群の $A/7A$ が $\omega^2$ 成分2次元、$\omega^4$ 成分1次元、$\omega^3$ 成分3次元、他は零とする。$j=2,4,3$ の局所消失群の7ねじれ次元と偶部分についての帰結を求めよ。

<!-- solution-start -->
[非自明円分指標の局所消失群と類群](#thm-rhp25-class-selmer)の指標は $\omega^{-j}$。位数6であるから $-2\equiv4$、$-4\equiv2$、$-3\equiv3\bmod6$。従って順に1、2、3次元。偶成分の次元は $2+1=3$ なのでこの仮想の類群はVandiver型の消失を満たさない。実在する7次円分体の類群を主張しているのではない。
<!-- solution-end -->

<a id="ex-rhp25-b3"></a>
### B3. 補助素数の交代
- Level: B

補助素数を $p=11,p'=13$ とし、$N_{11}=2^3\cdot7^2$、$N_{13}=11^4$ とする。第7節の命題の仮定のもとで全素数の重み付き和を評価し、11で第一の整数をそのまま用いることができるか述べよ。

<!-- solution-start -->
[二補助素数による付値の総和評価](#prop-rhp25-two-primes)の仮定は11以外の素数で第一の整数を使うというもの。2で $a_2\le6$、7で $a_7\le4$、11では第二の整数から $a_{11}\le8$、残りは零。従って総和は $6\log2+4\log7+8\log11$ 以下。11では第一の仮定がないため $v_{11}(N_{11})=0$ から $a_{11}=0$ と結論できない。
<!-- solution-end -->

<a id="ex-rhp25-b4"></a>
### B4. 一様性の閾値
- Level: B

$0<\varepsilon<1/52$、固定 $D>0$ に対して $D e^{3x^{\varepsilon/4}}\le e^{x^\varepsilon/2}/2$ が全ての十分大きい $x$ で成立することを示せ。$D=D(x)=e^{x^\varepsilon}$ に変えた場合はどうか。

<!-- solution-start -->
両辺の対数を取って $\log(2D)+3x^{\varepsilon/4}\le x^\varepsilon/2$ とする。$x^\varepsilon$ で割ると左辺は $\log(2D)x^{-\varepsilon}+3x^{-3\varepsilon/4}$ で零に収束するので、ある閾値から $1/2$ 以下となる。$D(x)=e^{x^\varepsilon}$ なら左辺は $1+\log2\,x^{-\varepsilon}+3x^{-3\varepsilon/4}>1/2$。従って定数の一様性は不可欠である。
<!-- solution-end -->

<a id="ex-rhp25-b5"></a>
### B5. 制限の適用条件
- Level: B

$E\subset\mathbb Q(\mu_{20})$ とする。$(\ell,j)=(7,2),(5,2),(7,6),(2,1)$ で第8節の単射が適用できるものを判定せよ。

<!-- solution-start -->
[非自明円分指標での制限の単射](#prop-rhp25-restriction)の三条件は $\ell$ 奇素数、$\ell\nmid20$、$(\ell-1)\nmid j$。$(7,2)$ は全条件を満たす。$(5,2)$ は $5\mid20$、$(7,6)$ は $6\mid6$、$(2,1)$ は奇素数でないので適用できない。適用不能とは単射でないことの証明ではなく、この命題からは結論できないことを意味する。
<!-- solution-end -->

<a id="ex-rhp25-c1"></a>
### C1. 窓から得る条件付き評価
- Level: C

第5節の設定で同一窓上に $B_2\le e^{x^{4\varepsilon/5}}$、$W_+\le (ft)^2+2e^{x^{4\varepsilon/5}}$、$W_-\le 4(ft)^3$ が成り立つと仮定する。また $\log(ft)\le2x^{\varepsilon/4}$ とする。
1. 十分大きい $X$ で全窓上の総費用を $e^{x^\varepsilon/2}$ 以下に抑えよ。
2. $\ell\nmid N_0qd$、$\ell$ 奇素数、$(\ell-1)\nmid j$ の範囲で有理数体の局所消失群の位数の積を評価せよ。
3. これがVandiver予想の証明でない理由を述べよ。

<!-- solution-start -->
1. 三成分を足すと

$$
W\le(\log2+2)e^{x^{4\varepsilon/5}}+e^{4x^{\varepsilon/4}}+4e^{6x^{\varepsilon/4}}.
$$

[三成分評価からの窓の組立て](#prop-rhp25-window-assembly)と同じく、右辺の各項を $e^{x^\varepsilon/2}$ で割ると指数差は次の三つとなる。

$$
\begin{gathered}
x^\varepsilon(x^{-\varepsilon/5}-1/2),\\
x^\varepsilon(4x^{-3\varepsilon/4}-1/2),\\
x^\varepsilon(6x^{-3\varepsilon/4}-1/2).
\end{gathered}
$$

括弧内はいずれも $-1/2$ に収束し、$x^\varepsilon\to\infty$ なので指数差は全て $-\infty$ に向かう。各比を $1/3$ 以下にする閾値を一つ取り、$X^{1/J}$ がその閾値以上なら全窓に適用できる。

2. $\ell$ は奇素数で $\ell\nmid N$、指標も非自明だから[非自明円分指標での制限の単射](#prop-rhp25-restriction)を適用できる。従って全対象で有理数体の群は有限、対数位数は $E$ 上の対応するもの以下である。非負項の和を任意の有限素数集合について取り、その上限を取ると 第8節の積 $P_{q,d}(t)$ に対して $\log P_{q,d}(t)\le W\le e^{x^\varepsilon/2}$。$P_{q,d}(t)>1$ ならもう一度対数を取ると $\log\log P_{q,d}(t)\le (t+1)^{\varepsilon/401}/2$、ここで $t=\lfloor x^{401}\rfloor$。

3. 例えば有理数体の局所消失群が $\mathbb Z/7$ と同型なら長さ1、対数位数 $\log7$ を持ち、得られた大きな上界と両立する。[非自明円分指標の局所消失群と類群](#thm-rhp25-class-selmer)が与えるVandiver方向の消失には偶指標成分の長さが零であることが必要である。また除外素数は変動し、そもそも三成分の上界は仮定であった。従って無条件の消失は得ていない。
<!-- solution-end -->

<a id="ex-rhp25-b6"></a>
### B6. 指標分解と分岐指数
- Level: B

CMなAbel拡大のGalois群が $C_2\times C_2$ で、複素共役が第1因子の非自明元とする。$\ell=5$、係数整数環の分岐指数2、$j=3$ とする。4指標を $(a,b)$ ($a,b\in\{1,-1\}$、二生成元の値) で表し、各局所消失群の $\mathcal O$ 長さが順に $(1,1):2$、$(1,-1):4$、$(-1,1):6$、$(-1,-1):8$ と仮定する。元の窓のplusとminusの長さを求めよ。

<!-- solution-start -->
$|\Gamma|=4$ は5と互いに素で、指標の値 $\pm1$ は整数環に属す。[局所消失群の指標分解](#thm-rhp25-character-selmer)の仮定を満たす。$(-1)^j=-1$ なのでplusは $a=-1$ の二指標で、$\mathcal O$ 上の長さの和は $6+8=14$。分岐指数2で割り元の長さは7。minusは $a=1$ なので $(2+4)/2=3$。合計10は $(2+4+6+8)/2$ と一致する。
<!-- solution-end -->

## 10. 次講へ

円分塔の固定された成長率、指標ごとの有限層の類群との対応、動く体の窓での全素数の費用を区別した。次のRHP26ではplus側の例外に現れる階数4の表現について、保型性と剛性が何を要求するかを調べる。

### 参考文献

- [J. Adriazola, The Alpöge Proof of the Riemann Hypothesis, §17.2–4（2026-11-24固定版TeX）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex)
- B. Ferrero and L. C. Washington, The Iwasawa invariant $\mu_p$ vanishes for abelian number fields, Annals of Mathematics 109 (1979), 377–395.
- L. C. Washington, Introduction to Cyclotomic Fields, 2nd ed., Springer, 1997.
