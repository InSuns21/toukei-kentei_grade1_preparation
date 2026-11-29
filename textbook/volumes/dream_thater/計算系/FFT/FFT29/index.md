# FFT29 素数軸の選定・体拡大と再帰サイズの制御

[三軸格納による通常の多項式乗算](../FFT28/index.md#thm-fft28-packing) では、次数 $n$ 未満の入力を次元 $erN$ の代数へ格納した。

$e=[E:K]$ は [体拡大の次数](../../../代数系/FLD/FLD1/index.md#def-fld1-field-extension)（基礎体 $K$ 上の次元）、$r$ は切断長、$N$ は巡回長である。

今回は $N$ を小さな相異なる素数の積にし、必要な根を含む体 $E$ を選ぶ。目標は全次元を入力長の定数倍に保ちながら、後で再帰的に掛ける短い多項式の長さ $6er$ を抑えることである。

例えば素数 $7,13,19$ の積は1729だが、それぞれから1を引いた数の最小公倍数は $\operatorname{lcm}(6,12,18)=36$ にすぎない。素数の積を大きくしながら、1を引いた数の最小公倍数を小さくすることが今回の鍵である。以下の対数は底2とする。ただし素数分布の公式中の $\ln$ は自然対数とする。

## 1. 1を引いた数の素因数を小さくする

ここで注目するのは、整数の素因数がすべてある上限以下に収まることである。例えば $36=2^2 3^2$ は3以下の素因数のみを持つ。大きな素数 $p$ でも、$p-1$ は小さな素因数だけを持ち得る。

ここでは $B>1$ を実数とし、$p,q$ は素数、$q\mid p-1$ は $p-1$ が $q$ の整数倍であることを表す。合同式 $p\equiv1\pmod q$ はこの割り切れる条件と同じである。

実数 $B$ を大きく取り、補助素数 $q$ を $B^{1/5}\le q\le B^{1/4}$ から選ぶ。$B/2<p\le B$ にある素数 $p$ が $p\equiv1\pmod q$ を満たせば $p-1=qu$ と書ける。すると $u<B^{4/5}$ で、$q\le B^{1/4}\le B^{4/5}$ でもある。従って $p-1$ のすべての素因数は $B^{4/5}$ 以下である。

このような $p$ が十分多いことには、次の二つの解析的整数論の結果を外部入力として用いる。ここではそれらの完全証明ではなく、必要な形から素数選択を導く。

$\pi(x;q,a)$ は $x$ 以下で法 $q$ に関して $a$ と合同な素数の個数、$\varphi(q)$ は $1$ 以上 $q$ 以下の整数のうち $q$ と互いに素なものの個数、$x\ge2$ に対して $\operatorname{Li}(x)=\int_2^x dt/\ln t$ とする（$t$ は積分変数）。

例えば $\pi(20;5,1)=1$ である。$20$ 以下の候補 $1,6,11,16$ のうち素数は $11$ だけだからである。また $\varphi(5)=4$ である。

法 $q$ は正整数とし、$\gcd(a,q)$ は最大公約数である。$\max_{\gcd(a,q)=1}$ は $q$ と互いに素な剰余類 $a$ にわたる最大値を表す。

$O_A$ は $x$ が大きくなったときの上界の定数が $A$ に依存してよいことを表し、$o(1)$ は考えている変数が無限大に向かうとき零に収束する量とする。

平均的な合同類の素数分布を制御する次の結果を使う。

<a id="thm-fft29-bombieri-vinogradov-input"></a>

<!-- formal-statement-start -->
> **定理（Bombieri–Vinogradovの定理の使用形）**
>
> 任意の $A>0$ に対してある定数 $c>0$ が存在し、十分大きい $x$ について

$$
\sum_{q\le \sqrt{x}/(\ln x)^c}\max_{\gcd(a,q)=1}
\left|\pi(x;q,a)-\frac{\operatorname{Li}(x)}{\varphi(q)}\right|
=O_A(x/(\ln x)^A).
$$

> 総和は正整数の法 $q$ にわたる。
<!-- formal-statement-end -->

これは解析的整数論からの入力である。証明は参考文献に譲る。$x=B$ と $x=B/2$ のいずれについても $B^{1/4}$ は十分大きな $B$ で許容される法の範囲に入る。もう一つ必要なのは、素数の逆数の和がどの程度増えるかである。

<a id="thm-fft29-mertens-input"></a>

<!-- formal-statement-start -->
> **定理（Mertensの素数逆数和の定理）**
>
> ある実定数 $M$ が存在して、$x\to\infty$ のとき

$$
\sum_{q\le x,\ q\text{ prime}}\frac1q
=\ln\ln x+M+o(1).
$$
<!-- formal-statement-end -->

この結果も参考文献の解析的整数論からの入力である。二つの端点で差を取ると一定比率の対数区間に正の寄与が残る。

<a id="lem-fft29-prime-selection"></a>

<!-- formal-statement-start -->
> **補題（小さい素因数を持つシフト素数の選定）**
>
> $n$ を正整数、$T=\lceil\log n\rceil$ とする。ある絶対定数 $C>0$ を固定し $B=CT$ とすれば、十分大きい $n$ に対し相異なる奇素数 $p_1,\ldots,p_m\le B$ を、任意の指定された素数一つを除外して選べる。その選択は

$$
\prod_{i=1}^m p_i>n^2,\qquad
\log L=O(B^{4/5}\log B),\qquad
L=\operatorname{lcm}_{1\le i\le m}(p_i-1)
$$

> を満たす。評価の定数は除外する素数に依存しない。
<!-- formal-statement-end -->

### 証明の見取り図

合同条件を満たす組 $(p,q)$ を数え、一つの $p$ が何度数えられ得るかを調べる。相異なる $p$ の個数を得たら、それらの積を下から評価する。最小公倍数は各素因数の最大冪だけを集めるため、素数の積よりずっと小さくできる。

<!-- proof-start -->
### 証明

$Q$ を $B^{1/5}\le q\le B^{1/4}$ にある素数全体とし、

$$
S=\sum_{q\in Q}(\pi(B;q,1)-\pi(B/2;q,1))
$$

と置く。$A=2$ の [Bombieri–Vinogradovの定理の使用形](#thm-fft29-bombieri-vinogradov-input) を両端点へ適用し、誤差の絶対値を足すと（$Q$ は両端点で許容される法の集合の部分集合であり、$B/2$ に対する誤差も $O(B/(\ln B)^2)$ に収まるため）、

$$
S=(\operatorname{Li}(B)-\operatorname{Li}(B/2))
 \sum_{q\in Q}\frac1{q-1}
 +O(B/(\ln B)^2).
$$

$q$ は素数なので $\varphi(q)=q-1$ であり、$a=1$ は互いに素という仮定を満たす。積分区間で $\ln t\le\ln B$ だから、積分の差は少なくとも $B/(2\ln B)$ である。また $1/(q-1)\ge1/q$ なので、[Mertensの素数逆数和の定理](#thm-fft29-mertens-input) から

$$
\begin{gathered}
\sum_{q\in Q}\frac1{q-1}
\ge \ln\ln(B^{1/4})-\ln\ln(B^{1/5})+o(1)\\
=\ln(5/4)+o(1).
\end{gathered}
$$

端点が素数かどうかによる差は高々 $O(B^{-1/5})$ である。従って十分大きい $B$ で $S\ge c_0 B/\ln B$ となる絶対定数 $c_0>0$ がある。

一つの $p$ が $k$ 個の相異なる $q$ に対して数えられたとする。それらはすべて $p-1$ を割るので、互いに素であることから積も $p-1$ を割る。すると

$$
B^{k/5}\le\prod_{q\mid p-1,\ q\in Q}q
\le p-1<B.
$$

よって $k<5$ である。緩い上界5を採用しても、相異なる $p$ は少なくとも $S/5$ 個ある。指定の素数を除いても一個しか減らない。従って十分大きい $B$ で $m\ge c_1B/\log B$ とできる（対数の底の違いは定数に吸収した）。$p>B/2>2$ なので奇素数である。

選ばれた素数の積は

$$
\log\prod_i p_i
=\sum_i\log p_i
>m\log(B/2)\ge c_2B
$$

となる絶対定数 $c_2>0$ がある。$C>2/c_2$ を選ぶと $c_2 B>2T\ge2\log n$ となる。

最後に各 $p_i-1$ の素因数は先の分解 $p_i-1=qu$ により $B^{4/5}$ 以下である。$L$ の素因数分解を $L=\prod_s s^{a_s}$ とすると、各最大冪 $s^{a_s}$ はどれかの $p_i-1$ を割るので $B$ 以下である。異なる素数 $s$ の個数は高々 $\lfloor B^{4/5}\rfloor$ である。従って

$$
\log L=\sum_s\log(s^{a_s})
\le B^{4/5}\log B.
$$

これで二条件が同時に得られた。
<!-- proof-end -->

この補題では素数を単に小さい順に集めるのではなく、合同条件を満たすものに絞った。それでも積を十分大きくできるというのが解析的整数論の役割である。

## 2. 標数によって根の注文を変える

体の非零元 $\xi$ の [位数](../../../代数系/GRP/GRP1/index.md#def-grp1-element-order) は $\xi^k=1$ となる最小の正整数 $k$ である。

位数 $s\ge2$ の元は [原始1のN乗根](../FFT1/index.md#def-fft1-primitive-root) の定義で $N=s$ とした根である。

位数 $s$ の元 $\xi$ があれば、正整数 $a\mid s$ に対して $\xi^{s/a}$ の位数は $a$ である。実際、

$$
(\xi^{s/a})^k=1
\quad\Longleftrightarrow\quad s\mid sk/a
\quad\Longleftrightarrow\quad a\mid k
$$

となるので、最小の正の指数は $a$ である。

体の [標数](../../../代数系/FLD/FLD3/index.md#def-fld3-characteristic-prime-field-finite-field) を $b$ とする。標数0なら非零整数は体内で可逆であり、標数が正なら素数 $b$ の倍数の整数が零になる。

そこで補助的な変換を分解するradix（冪の底） $\ell$ を、標数2のとき3、それ以外では2とする。

軸長 $1\le a\le B$ を補助変換に埋め込むとき、$2a$ 以上の最小の $\ell$ 冪を $M$ とする。最小性から

$$
2a\le M<2\ell a\le6B
$$

となる。

正標数では素数軸 $p_i$ 自体の根を使って巡回変換を行う。標数0では後に長さ $p_i-1$ の座標へ変える構成を用いるので、その位数の根を注文する。いずれも補助変換のため $8B$ 以下の最大の $\ell$ 冪 $H$ の根を含める。

<a id="prop-fft29-root-extension"></a>

<!-- formal-statement-start -->
> **命題（標数別の根を含む体拡大の次数評価）**
>
> $K$ を体、$B\ge3$ とし、$p_1,\ldots,p_m\le B$ を相異なる奇素数とする。正標数では $p_i\ne\operatorname{char}K$ を仮定する。$L=\operatorname{lcm}_i(p_i-1)$ とし、$H$ を $8B$ 以下の最大の $\ell$ 冪とする。$\ell=3$ は標数2の場合、その他は $\ell=2$ とする。
>
> 標数0では各 $p_i-1$、正標数では各 $p_i$、さらにどちらでも $H$ の原始根を含む単拡大 $E=K(\xi)$ が存在し、その次数 $e=[E:K]$ は次を満たす。

$$
e\le
\begin{cases}
LH & (\operatorname{char} K=0),\\
L\varphi(H) & (\operatorname{char} K>0).
\end{cases}
$$

> 特に $\log L=O(B^{4/5}\log B)$ なら $\log e=O(B^{4/5}\log B)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

標数0では注文した位数の最小公倍数そのものを使う。正標数では位数の積が巨大でも、それらが同時に割り切る数 $b^D-1$ を作ればよい。指数 $D$ は各素数軸の $p_i-1$ の最小公倍数で制御できる。

<!-- proof-start -->
### 証明

標数0の場合 $s=\operatorname{lcm}(L,H)$ と置く。[分解体の存在](../../../代数系/FLD/FLD2/index.md#thm-fld2-splitting-field-existence) により多項式 $X^s-1$ の分解体を取る。

$X$ を多項式の不定元とする。[形式微分と根の重複度](../../../代数系/FLD/FLD2/index.md#def-fld2-formal-diff-multiplicity) に従って $X$ について形式微分すると $sX^{s-1}$ となる。

根 $\alpha$ では $\alpha^s=1$ だから $\alpha\ne0$ であり、標数0なので係数 $s$ も零でない。

[重根の形式微分判定](../../../代数系/FLD/FLD2/index.md#thm-fld2-repeated-root-gcd) により相異なる $s$ 個の根がある。

根 $\alpha,\beta$ に対して $(\alpha\beta)^s=\alpha^s\beta^s=1$、$(\alpha^{-1})^s=(\alpha^s)^{-1}=1$ であり、$1$ も根である。従って根全体は体の乗法群の有限部分群であり、体の乗法が可換なので有限可換群である。

[有限可換群の最大位数元](../../../代数系/FLD/FLD3/index.md#lem-fld3-maximal-order-element) により最大位数を $d$ とすると、全ての根が $X^d-1$ の根となる。次数による根の個数の上界から $s\le d$ である。

一方、位数 $d$ の元の冪が根の集合に含まれることから $d\le s$ である。従って $d=s$ となり、位数 $s$ の根 $\xi$ が得られる。

$\xi^s=1$ なので $\xi$ は $K$ 上代数的である。[代数的元の最小多項式の存在・一意性と既約性](../../../代数系/FLD/FLD1/index.md#thm-fld1-minimal-polynomial) により $K$ 上の最小多項式 $m_{\xi,K}(X)$ は $X^s-1$ を割る。

[単純代数拡大の次数公式](../../../代数系/FLD/FLD1/index.md#cor-fld1-simple-extension-degree) により $e=\deg m_{\xi,K}$ だから

$$
e\le s\le LH.
$$

各注文の位数は $s$ を割るのでその冪から根が得られる。

正標数 $b$ の場合、$b$ は各 $p_i$ および $H$ と互いに素である。

法 $p_i$ の非零剰余は $p_i$ が素数であるためすべて可逆であり、その乗法群は $p_i-1$ 元を持つ。

$b$ の剰余類が生成する部分群の位数は [Lagrangeの定理](../../../代数系/GRP/GRP2/index.md#thm-grp2-lagrange) により $p_i-1$ を割る。従って

$$
b^{p_i-1}\equiv1\pmod {p_i}.
$$

法 $H$ の可逆剰余とは $H$ と互いに素な剰余類であり、その乗法群の元の個数は $\varphi(H)$ である。

$\gcd(b,H)=1$ なので $b$ はこの群に属する。同じ [Lagrangeの定理](../../../代数系/GRP/GRP2/index.md#thm-grp2-lagrange) を適用して

$$
b^{\varphi(H)}\equiv1\pmod H.
$$

$D=L\varphi(H)$ は $p_i-1$ と $\varphi(H)$ のすべての倍数だから、これらの合同式をそれぞれ整数冪にして

$$
p_i\mid b^D-1,\qquad H\mid b^D-1
$$

を得る。$s=\operatorname{lcm}(p_1,\ldots,p_m,H)$ も $b^D-1$ を割る。

$K$ の [代数閉包](../../../代数系/FLD/FLD2/index.md#def-fld2-algebraic-closure) 内で、$X^{b^D}-X$ の根を取る。

[素数冪位数の有限体の存在](../../../代数系/FLD/FLD3/index.md#thm-fld3-existence-uniqueness) の構成をここで使う。根 $\alpha,\beta$ は $\alpha^{b^D}=\alpha$、$\beta^{b^D}=\beta$ を満たす。

標数 $b$ で [Frobenius写像](../../../代数系/FLD/FLD3/index.md#def-fld3-frobenius) の加法性（根の閉性は [Frobenius固定点集合は体](../../../代数系/FLD/FLD3/index.md#lem-fld3-root-set-field) の計算と同じ）を $D$ 回反復すると

$$
(\alpha+\beta)^{b^D}=\alpha^{b^D}+\beta^{b^D}=\alpha+\beta.
$$

積・加法逆元・非零元の逆元についても

$$
\begin{gathered}
(\alpha\beta)^{b^D}=\alpha\beta,\qquad
(-\alpha)^{b^D}=-\alpha,\\
(\alpha^{-1})^{b^D}=\alpha^{-1}\quad(\alpha\ne0)
\end{gathered}
$$

が成り立つ。$0,1$ も根である。

形式微分は標数 $b$ で

$$
b^D X^{b^D-1}-1=-1
$$

となる。[重根の形式微分判定](../../../代数系/FLD/FLD2/index.md#thm-fld2-repeated-root-gcd) により重根はなく、代数閉包で相異なる根が $b^D$ 個ある。

従ってそれらは素体 $\mathbb F_b$ を含む $b^D$ 元の体 $F$ を成す。

[有限体の乗法群は巡回群](../../../代数系/FLD/FLD3/index.md#thm-fld3-multiplicative-group-cyclic) なので、生成元 $g$ の位数は $b^D-1$ である。

$$
\xi=g^{(b^D-1)/s}
$$

と取れば位数は $s$ であり、すべての注文の根が得られる。

さらに [有限体の位数は素数冪](../../../代数系/FLD/FLD3/index.md#thm-fld3-prime-power-cardinality) の次元と元の個数の関係から $F$ は $\mathbb F_b$ 上で $D$ 次元である。

従って $D+1$ 個の元

$$
1,\xi,\ldots,\xi^D
$$

は $\mathbb F_b$ 上線形従属である。よって次数 $D$ 以下の非零多項式 $f\in\mathbb F_b[X]$ で $f(\xi)=0$ となるものがある。

$\mathbb F_b\subset K$ だから $f$ は $K[X]$ にも属する。[代数的元の最小多項式の存在・一意性と既約性](../../../代数系/FLD/FLD1/index.md#thm-fld1-minimal-polynomial) により $m_{\xi,K}\mid f$ である。

[単純代数拡大の次数公式](../../../代数系/FLD/FLD1/index.md#cor-fld1-simple-extension-degree) により

$$
e=\deg m_{\xi,K}\le\deg f\le D
$$

である。$K$ 自体が有限体である必要はない。

いずれの場合も $\varphi(H)\le H\le8B$ なので

$$
\log e\le\log L+\log(8B)
=O(B^{4/5}\log B).
$$
<!-- proof-end -->

例えば標数2で $p_1=5,p_2=7$ とし、補助長を9だけ注文してみる。

$$
L=\operatorname{lcm}(4,6)=12,\quad
\varphi(9)=6,\quad D=72.
$$

これは十分な指数だが、もっと小さい指数で済む。

$$
2^4-1=15,\quad2^3-1=7,\quad2^6-1=63.
$$

12は4、3、6の公倍数なので $5,7,9$ は全て $2^{12}-1=4095$ を割る。

三つの位数の最小公倍数は $315$ であり、$4095=315\cdot13$ である。

[有限体の乗法群は巡回群](../../../代数系/FLD/FLD3/index.md#thm-fld3-multiplicative-group-cyclic) により $\mathbb F_{2^{12}}^\times$ の生成元を $g$ とすれば、$\xi=g^{13}$ は位数315を持つ。

$$
\xi^{63},\quad \xi^{45},\quad \xi^{35}
$$

はそれぞれ位数5、7、9を持つので、三つの注文が満たされる。ここでは命題の最大補助長 $H$ ではなく、個別の注文9に対する構成だけを確かめている。次数は上界であり、最小値を求める必要はない。

標数2で補助長を4にすると $X^4-1=(X-1)^4$ となるため根の注文を満たせない。

## 3. 巡回長と切断長を同時に選ぶ

先に全候補の根を注文して体 $E$ を固定する。巡回長を選んでから体を拡大すると $eN$ が変わってしまうため、この順序が重要である。以下で $o(T)$ は $T$ で割ると零に収束する量を表す。

<a id="thm-fft29-axis-sizing"></a>

<!-- formal-statement-start -->
> **定理（素数軸と再帰サイズの選定）**
>
> 任意の体 $K$ と十分大きい正整数 $n$ に対し、$T=\lceil\log n\rceil$、ある絶対定数 $C$ による $B=CT$ を用いる。
>
> 相異なる奇素数 $p_1,\ldots,p_d\le B$（正標数では標数と等しい素数を除く）とその積 $N$、単拡大 $E/K$ の次数 $e$、正整数 $r$ を選べる。
>
> $E$ は標数0では各 $p_i-1$、正標数では各 $p_i$ の原始根を含む。さらに $8B$ 以下の最大の $\ell$ 冪の原始根を含む。ただし標数2なら $\ell=3$、それ以外なら $\ell=2$ とする。このとき

$$
\begin{gathered}
d\le B,\quad B\le r\le9B^2,\quad
n/B^2<eN\le n/B,\\
8n\le erN\le9n,\quad
\log(6er)=O(T^{4/5}\log T)=o(T)
\end{gathered}
$$

> が成立する。定数と十分大きいという条件は体に依存しない。
<!-- formal-statement-end -->

### 証明の見取り図

全候補の積は $n^2$ を超える一方、体の次数は $2^{o(T)}$ である。候補を一つずつ掛けて $eN$ が $n/B$ を越える直前で止める。最後に切断長 $r$ で残った容量を調整する。

<!-- proof-start -->
### 証明

[小さい素因数を持つシフト素数の選定](#lem-fft29-prime-selection) を適用し、正標数ではその素数を除外する。[標数別の根を含む体拡大の次数評価](#prop-fft29-root-extension) で全候補に対して $e$ を先に固定する。$B=CT$ なので

$$
\frac{\log e}{T}
=O(T^{-1/5}\log T)\longrightarrow0.
$$

この極限は例えば $u=\ln T$ とおけば $u e^{-u/5}\to0$ であることから従う。従って $e=2^{o(T)}$ である。$\log(e B^2)=o(T)+2\log B=o(T)$ かつ $\log n>T-1$ なので、十分大きい $T$ で $eB^2\le n$ となる。最初の素数 $p_1\le B$ について $ep_1\le eB\le n/B$ だから少なくとも一軸は取れる。

一方、全候補の積は $n^2$ を超え、$e\ge1$ なので全候補は取れない。最長の先頭部分を $N=\prod_{i=1}^d p_i$ とする。次の素数が存在し、

$$
eN\le n/B<eNp_{d+1}\le eNB
$$

より $n/B^2<eN$ を得る。相異なる正整数 $p_i\le B$ だから $d\le B$ である。

$eN\le n/B\le n$ なので [切断長の整数選択](../FFT28/index.md#prop-fft28-length-selection) により

$$
r=\left\lceil\frac{8n}{eN}\right\rceil
$$

を取れば $8n\le erN\le9n$ である。さらに

$$
8B\le r<8n/(eN)+1<8B^2+1\le9B^2
$$

である（$B\ge1$）。よって所要の切断長の範囲に入る。最後に

$$
\log(6er)=\log e+\log r+\log6
=O(B^{4/5}\log B)+O(\log B)
$$

であり、$B=CT$ を代入して結論を得る。
<!-- proof-end -->

この結果と [三軸格納による通常の多項式乗算](../FFT28/index.md#thm-fft28-packing) を組み合わせると、全座標数は $8n$ 以上 $9n$ 以下に収まる。

他方、短い乗算の候補長 $6er$ については

$$
\frac{\log(6er)}{\log n}\to0
$$

である。つまり $6er=n^{o(1)}$ であり、任意の固定 $\delta>0$ に対して十分大きい $n$ で $6er\le n^\delta$ となる。

ここでは乗算の実際のゲート数までは求めていない。次の講で切断座標の積を基礎体上の短い多項式乗算へ帰着する。

## 4. 演習

### Level A

<a id="ex-fft29-a01"></a>

#### FFT29-A01 最小公倍数と積

- Level: A

$p=7,13,19$ の積と $L=\operatorname{lcm}(p-1)$ を求めよ。

<!-- solution-start -->
##### 詳細解答

$7\cdot13=91$、$91\cdot19=1729$ である。$6=2\cdot3$、$12=2^2\cdot3$、$18=2\cdot3^2$ なので最大冪を集めると $L=2^2\cdot3^2=36$ である。積と最小公倍数は異なる量である。
<!-- solution-end -->

<a id="ex-fft29-a02"></a>

#### FFT29-A02 合同条件から素因数の上界

- Level: A

$B=1024$、素数 $p=521$、$q=5$ とする。$B/2<p\le B$、$B^{1/5}\le q\le B^{1/4}$、$p\equiv1\pmod q$ を確認し、$p-1$ の素因数を求めよ。

<!-- solution-start -->
##### 詳細解答

$1024=2^{10}$ より $B^{1/5}=4$、$B^{1/4}=2^{5/2}>5$ である。$512<521\le1024$ であり、$521-1=520=5\cdot104=2^3\cdot5\cdot13$ なので合同条件を満たす。各素因数は2、5、13で、$B^{4/5}=2^8=256$ 以下である。
<!-- solution-end -->

<a id="ex-fft29-a03"></a>

#### FFT29-A03 根を冪で取り出す

- Level: A

$\xi$ が位数60の元であるとき、位数12および15の元をその冪で作れ。

<!-- solution-start -->
##### 詳細解答

$\xi^5$ を $k$ 乗して1となる条件は $60\mid5k$、すなわち $12\mid k$ である。最小の正の $k$ は12である。同じく $\xi^4$ の $k$ 乗が1となる条件は $60\mid4k$、すなわち $15\mid k$ であり、位数15となる。
<!-- solution-end -->

<a id="ex-fft29-a04"></a>

#### FFT29-A04 補助radixの選択

- Level: A

軸長 $a=11$ とする。標数2および標数3で、$2a$ 以上の最小の許容radixの冪を求め、$6a$ 未満であることを確認せよ。

<!-- solution-start -->
##### 詳細解答

標数2ではradix 3を用いる。$3^2=9<22$、$3^3=27\ge22$ である。標数3ではradix 2を用い、$2^4=16<22$、$2^5=32\ge22$ である。どちらも66未満であり、それぞれの標数と互いに素である。
<!-- solution-end -->

### Level B

<a id="ex-fft29-b01"></a>

#### FFT29-B01 重複計数の上界

- Level: B

実数 $B>1$ と整数 $k\ge2$ を取り、補助素数の下限を $B^{1/k}$ とする。

一つの整数 $1<p<B+1$ に対して、この範囲の相異なる素数が $p-1<B$ を割る個数を評価せよ。

さらにそのうち一つが $q\le B^{1-1/k}$ なら $p-1$ の全素因数が $B^{1-1/k}$ 以下であることを示せ。

<!-- solution-start -->
##### 詳細解答

個数を $h$ とすれば、相異なる素数の積は $p-1$ を割るので

$$
B^{h/k}\le p-1<B.
$$

$B>1$ で対数を取ると $h<k$ である。指定の一つの $q$ に対して $p-1=qu$ と書くと

$$
u=\frac{p-1}{q}<\frac{B}{B^{1/k}}=B^{1-1/k}.
$$

$q$ 自身も上界以下である。任意の素因数は $q$ または $u$ を割るから全てその上界以下である。
<!-- solution-end -->

<a id="ex-fft29-b02"></a>

#### FFT29-B02 正標数での拡大次数

- Level: B

標数3で素数軸 $5,7$、補助長 $H=8$ を注文する。[標数別の根を含む体拡大の次数評価](#prop-fft29-root-extension) の $D$ を求めよ。$D'=12$ でも十分であることを合同式で検証せよ。

<!-- solution-start -->
##### 詳細解答

$L=\operatorname{lcm}(4,6)=12$、$\varphi(8)=4$ より $D=48$ である。

$$
3^4=81\equiv1\pmod5,
$$

$$
3^3=27\equiv-1\pmod7,\quad 3^6\equiv1\pmod7,
$$

$$
3^2=9\equiv1\pmod8.
$$

12は4、6、2の倍数なので $5,7,8$ はすべて $3^{12}-1$ を割る。その有限体の乗法群の位数は $3^{12}-1$ である。

$$
3^{12}-1=531440=280\cdot1898.
$$

[有限体の乗法群は巡回群](../../../代数系/FLD/FLD3/index.md#thm-fld3-multiplicative-group-cyclic) によりその生成元 $g$ を取り、$\xi=g^{1898}$ とすれば位数 $\operatorname{lcm}(5,7,8)=280$ の元が得られる。

$$
\xi^{56},\quad\xi^{40},\quad\xi^{35}
$$

はそれぞれ位数5、7、8である。[標数別の根を含む体拡大の次数評価](#prop-fft29-root-extension) の証明と同じ最小多項式の次数評価により、指定した三つの位数に対する拡大次数は12以下で足りる。
<!-- solution-end -->

<a id="ex-fft29-b03"></a>

#### FFT29-B03 最長の先頭部分と切断長

- Level: B

$n=100000$、$B=20$、$e=2$ とし、候補の順序を $3,5,7,11,13,17,19$ とする。根の存在は仮定し、数値上の軸選択だけを行う。$eN\le n/B$ を満たす最長の先頭部分と $r$ を求めよ。

<!-- solution-start -->
##### 詳細解答

閾値は5000である。$e$ を含む積は順に6、30、210、2310、30030となるので四軸を取る。$N=1155$、$eN=2310$ であり $n/B^2=250<2310\le5000$ である。[切断長の整数選択](../FFT28/index.md#prop-fft28-length-selection) から

$$
r=\lceil800000/2310\rceil=347,\qquad
erN=2310\cdot347=801570.
$$

$2310\cdot346=799260<800000$ なので、347が天井関数で指定された最小の整数である。$800000\le801570\le900000$ である。これはサイズ条件のみの例であり、$e=2$ が全候補の根を含むことを主張していない。
<!-- solution-end -->

<a id="ex-fft29-b04"></a>

#### FFT29-B04 最小公倍数の対数

- Level: B

正整数 $a_i\le B$ の全素因数が $B^\theta$ 以下（$0<\theta<1$）なら、$\log\operatorname{lcm}_i(a_i)\le B^\theta\log B$ を示せ。$a_i=1$ も許す。

<!-- solution-start -->
##### 詳細解答

各素数 $s$ について $a_i$ 内の指数の最大値を $v_s$ とする。$v_s>0$ ならある $i$ で $s^{v_s}\mid a_i$ なので $s^{v_s}\le B$ である。

素数 $s$ は $B^\theta$ 以下の整数なので個数は高々 $\lfloor B^\theta\rfloor$ である。最小公倍数の対数は

$$
\log\prod_{v_s>0}s^{v_s}=\sum_{v_s>0}\log(s^{v_s}).
$$

各項が $\log B$ 以下なので所要の不等式を得る。全て1なら空積1の対数0で成立する。
<!-- solution-end -->

### Level C

<a id="ex-fft29-c01"></a>

#### FFT29-C01 別の指数で再帰サイズを制御する

- Level: C

候補素数の積が $n^2$ を超え、全候補の根を含む体の次数が

$$
\log e\le A T^{9/10}\log T
$$

を満たすと仮定する。ここで $T=\lceil\log n\rceil$、$B=CT$、各候補素数は $B$ 以下、$A,C>0$ は固定定数とする。

最長の先頭部分を選ぶ方法で $8n\le erN\le9n$ を示せ。さらに任意の固定 $\delta>0$ について十分大きい $n$ で $6er\le n^\delta$ となることを示せ。

<!-- solution-start -->
##### 詳細解答

$\log e/T\le A T^{-1/10}\log T\to0$ なので $\log(eB^2)/T\to0$ である。$\log n>T-1$ と比較すると十分大きい $n$ で $eB^2\le n$ が成り立つ。従って最初の候補を掛けても $ep_1\le eB\le n/B$ である。全候補を掛けると $e\prod_i p_i>n^2>n/B$ なので最長の先頭部分には次の候補がある。その候補を $p$ と書くと

$$
eN\le n/B<eNp\le eNB.
$$

従って $n/B^2<eN\le n/B$ である。[切断長の整数選択](../FFT28/index.md#prop-fft28-length-selection) により $r=\lceil8n/(eN)\rceil$ とすれば $8n\le erN\le9n$ であり、$r<8B^2+1\le9B^2$ である。最後に

$$
\begin{gathered}
\log(6er)\le\log6+A T^{9/10}\log T
+\log(9B^2),\\
\frac{\log(6er)}{\log n}
\le\frac{O(T^{9/10}\log T)}{T-1}
\longrightarrow0.
\end{gathered}
$$

したがって指定された $\delta>0$ に対して十分大きい $n$ で比は $\delta$ 以下となる。底2の指数を取って $6er\le n^\delta$ を得る。ここでは候補素数の存在や次数評価は仮定であり、指数 $9/10$ の別の数論的構成を証明したわけではない。
<!-- solution-end -->

## 5. 参考文献

- OpenAI, [The logarithmic exponent of finite Fourier transforms](https://mathcommunity.github.io/oai-math-revised/papers/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/), 2026年11月24日、§7.2（p.31）。
- H. Davenport, *Multiplicative Number Theory*, 3rd ed., Springer, 2000. Bombieri–Vinogradovの定理、素数分布の背景。本講では解析的整数論の二つの入力を明示して使用した。
