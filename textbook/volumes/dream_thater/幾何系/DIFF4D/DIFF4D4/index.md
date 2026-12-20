# DIFF4D4 Sobolev完備化・ゲージ群・slice・既約／可約接続

前講のDirac作用素は接続を固定して作りました。しかしゲージ理論では接続自体を未知量にします。同じ幾何学的な接続をゲージ変換で異なる表示にする自由度があるため、方程式をそのまま線形化しても、ゲージ方向の余分な解が残ります。本講では微分を含む関数空間を完備にし、軌道に垂直な方向で接続を記述します。

$M$ は連結・閉・向き付き滑らかな4次元Riemann多様体、$P\to M$ は滑らかな主 $G$ 束とし、$G=U(1)$ または $SU(2)$ とします。基準となる滑らかな接続を $A_0$ とします。

Lie環 $\mathfrak g$ には行列の反Hermitian表示と随伴不変な実内積 $-\operatorname{Re}\operatorname{tr}(XY)$ を使います。

随伴作用で貼り合わせるLie環のベクトル束を $\operatorname{ad}P$ と書き、$\ell$ 形式の束は $\Lambda^\ell T^*M\otimes\operatorname{ad}P$ と書きます。$\ell$ は形式の次数で、後で用いるSobolev微分次数 $k$ とは区別します。

<!-- definition-example-audit: strict -->

## 1. なぜ接続と変換に異なる微分次数を選ぶのか

[局所ゲージポテンシャルの変換則](../../GBG/GBG8/index.md#thm-gbg8-local-transform) では接続の局所形式は $A^g=g^{-1}Ag+g^{-1}dg$ と変換しました。右辺の $dg$ は一階微分を含みます。接続を $k$ 階まで二乗可積分にしたいなら、変換 $g$ は少なくとも $k+1$ 階まで微分できる空間を選ぶのが自然です。

まず滑らかなベクトル束 $E$ の切断に、固定した滑らかな接続 $\nabla^0$ を使って

$$
\|u\|_{H^k}^2=\sum_{j=0}^k\int_M|(\nabla^0)^j u|^2dV
$$

というノルムを入れ、その完備化を $H^k(E)$ とします。$j=0$ は $u$ 自身、$j>0$ の $(\nabla^0)^j$ は共変微分を $j$ 回反復したテンソルです。接束の添字にはLevi–Civita接続を用い、その各点ノルムは計量と固定した束計量から作ります。ここで $H^0=L^2$。

局所座標では共変微分は偏微分と滑らかな係数の低階項の和です。有限被覆の各座標でそれらの係数と必要な微分は有界です。逆に偏微分を共変微分と低階項で表せるため、次数について帰納的に両方のノルムが互いに定数倍で抑えられます。[切断座標ノルムの同値性](../../GA/GA2/index.md#thm-ga2-chart-equivalence) と同じ方法で、この完備化は固定接続や局所枠の選択によらず同じ空間を与えます。各成分に対する完備性と滑らかな切断の密度も [GA2の完備性と密度](../../GA/GA2/index.md#thm-ga2-complete-density) の局所化から従います。

整数 $k\ge3$ に固定します。4次元での [Sobolev埋め込み](../../GA/GA2/index.md#thm-ga2-embedding) は $H^1\to L^4$ です。さらに $H^3$ の切断は連続な代表を持ち、その一様ノルムは $H^3$ ノルムで抑えられます。後者は次のように確認できます。切断座標でコンパクト台の滑らかな成分 $u$ を取り、Fourier変換を $\widehat u(\xi)$ とします。Fourier逆変換と[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)から

$$
\sup_x|u(x)|\le C\int_{\mathbb R^4}|\widehat u(\xi)|d\xi
$$

$$
\le C\left(\int_{\mathbb R^4}(1+|\xi|^2)^{-3}d\xi\right)^{1/2}
\left(\int_{\mathbb R^4}(1+|\xi|^2)^3|\widehat u|^2d\xi\right)^{1/2}.
$$

第1積分は原点付近で有界、無限遠では動径積分が $\int_1^\infty r^{3-6}dr$ と比較できて有限です。第2積分は [Plancherel公式](../../../解析系/FOU/FOU4/index.md#thm-fou4-l2-extension) と [微分のFourier変換](../../../解析系/FOU/FOU3/index.md#thm-fou3-derivative-rule) を各座標方向に順次適用することから $H^3$ ノルムの定数倍以下です。有限個の座標へ移し、密度を使えば $H^3$ での収束は一様収束も与えるので連続代表が得られます。

行列積やLie括弧の積について $H^k\times H^k\to H^k$ は連続です。実際、$j\le k$ 階微分した積の各項は $\partial^\alpha u\,\partial^\beta v$（$|\alpha|+|\beta|=j$）の形です。

多重添字 $\alpha=(\alpha_1,\ldots,\alpha_4)$ は各座標を微分する回数で、$\partial^\alpha=\partial_1^{\alpha_1}\cdots\partial_4^{\alpha_4}$、$|\alpha|=\sum_i\alpha_i$ とします。

一方が零階ならその因子を $L^\infty$、他方を $L^2$ で抑えます。両方の階数が正なら $|\alpha|,|\beta|\le k-1$ で各因子は $H^1$ に属し、$L^4$ ノルムが抑えられます。Hölderの不等式で積の $L^2$ ノルムが抑えられます。有限個の項・座標を合計すると

$$
\|uv\|_{H^k}\le C\|u\|_{H^k}\|v\|_{H^k}.
$$

この評価は滑らかな近似から完備化に延長されます。$k+1$ についても同じ評価が成立します。臨界次数 $k=2$ では上の $H^3$ の一様評価を $H^2$ に置き換えられません。重みの積分が無限遠で $\int_1^\infty r^{-1}dr$ となるからです。本講では臨界次数の別の解析を必要としない $k\ge3$ を採用します。

## 2. 完備化の中でゲージ変換を行う

二つの接続の差は[局所ゲージポテンシャルの変換則](../../GBG/GBG8/index.md#thm-gbg8-local-transform) の非斉次項が打ち消し合うので $\operatorname{ad}P$ に値を持つ1形式になります。逆にそのような任意の1形式を接続に足すと接続の変換則を満たします。これが接続全体をベクトル空間ではなく、基準接続からの差で表示する理由です。

ゲージ自己同型は基底点を動かさない主束の自己同型です。局所的には群値関数で表示され、局所枠を変えると共役で貼り合わさります。この共役作用で貼り合わせる群の束を $\operatorname{Ad}P=P\times_{\mathrm{Ad}}G$ とします。

<a id="def-diff4d4-sobolev-gauge"></a>

<!-- formal-statement-start -->
> **定義（Sobolev完備化された接続空間とゲージ群）**  
> 閉Riemann 4多様体上の上記の滑らかな主束と整数 $k\ge3$ に対し、

$$
\mathcal A_k=A_0+H^k(T^*M\otimes\operatorname{ad}P),\qquad
\mathcal G_{k+1}=H^{k+1}(\operatorname{Ad}P)
$$

> とする。後者は局所行列成分が $H^{k+1}$ に属し、各点で $G$ に値を持つ連続な切断全体である。積は点ごとの群積であり、接続への右作用は局所表示

$$
A^g=g^{-1}Ag+g^{-1}dg
$$

> で与える。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d4-sobolev-gauge -->
**定義の確認**。平坦4トーラス $M=\mathbb R^4/(2\pi\mathbb Z)^4$ の自明な $U(1)$ 束を考え、$A_0=0$ とします。$f(x)=\sin x^1$ は滑らかで周期的です。$g=\exp(if)$ は絶対値1であり、その全ての有限階微分はコンパクトなトーラス上で有界です。従って $g\in\mathcal G_{k+1}$。$g^{-1}dg=i\,df=i\cos x^1dx^1$ は虚数値1形式で、全ての有限階微分が二乗可積分なので $0^g=i\,df\in\mathcal A_k$。逆元は $\exp(-if)$ で同じ次数に属し、これを作用させると $i\,df-i\,df=0$ に戻ります。
<!-- definition-example-end -->

ユニタリ行列では逆行列は共役転置なので $g^{-1}$ も $H^{k+1}$ です。$dg$ は $H^k$、積は前節の連続性で $H^k$ に属します。基準接続の滑らかな局所形式を含む場合も同じ評価を使えます。

$g^{-1}dg$ がLie環に値を持つことも確認できます。$g^*g=I$ を微分すると

$$
(dg)^*g+g^*dg=0
$$

なので $g^{-1}dg=g^*dg$ は反Hermitianです。

$SU(2)$ の場合、行列式の各列を順に微分した和を取ると $d(\det g)=(\det g)\operatorname{tr}(g^{-1}dg)$ です。$\det g=1$ は定数なので跡も零です。弱微分の積則は前節の連続な積評価による延長で正当化されます。局所変換則が重なりで整合するのは [変換則の合成](../../GBG/GBG8/index.md#prop-gbg8-transform-composition) と同じ代数的計算です。例えば

$$
(A^g)^h=(gh)^{-1}A(gh)+h^{-1}g^{-1}(dg)h+h^{-1}dh
=A^{gh}
$$

は積の微分則 $d(gh)=(dg)h+g\,dh$ から従います。この微分則は滑らかな近似と連続な積評価から弱微分にも成り立ちます。

恒等変換の近くでは $g=\exp u$（$u\in H^{k+1}(\operatorname{ad}P)$）を座標にできます。積評価を満たす同値なノルムを選べば指数級数は絶対収束し、$\exp u-I$ の小さい近傍では対数級数 $\sum_{n\ge1}(-1)^{n+1}(g-I)^n/n$ が収束します。行列の通常の指数・対数と点ごとに一致するため、ユニタリ行列では対数は反Hermitian、$SU(2)$ の場合は恒等元の近くで跡も零になります。共役と指数・対数は可換なので局所表示は整合します。これらの級数は収束半径内で項別微分でき、Banach空間の滑らかな写像になります。任意の群元の近くは積でこの座標へ移せます。

## 3. ゲージ方向を線形化する

滑らかな接続 $A$ を一つ固定します。随伴束の切断 $u$ の共変微分は [結合束の共変微分の局所公式](../../GBG/GBG9/index.md#thm-gbg9-local-formula) により $d_Au=du+[A,u]$ です。ここで $d$ は基底多様体上の外微分、$[A,u](X)=A(X)u-uA(X)$ です。これは $H^{k+1}$ から $H^k$ への有界線形写像です。

$d_A^*$ は体積積分による形式随伴、すなわち

$$
(d_Au,a)_{L^2}=(u,d_A^*a)_{L^2}
$$

を満たす一階作用素とします。ここで $\nabla^A$ は $\operatorname{ad}P$ の接続と余接束のLevi–Civita接続を合わせた共変微分で、前講のスピノル接続とは作用する束が異なります。

正規直交枠 $e_i$ と双対枠 $e^i$ で $a=\sum_i a_i e^i$ とし、実ベクトル場 $V=\sum_i\langle u,a_i\rangle e_i$ を作ります。点で $\nabla e_i=0$ となる枠を選ぶと、計量保存性により

$$
\operatorname{div}V
=\sum_i\langle\nabla^A_{e_i}u,a_i\rangle
+\sum_i\langle u,(\nabla^A_{e_i}a)(e_i)\rangle.
$$

閉向き付きRiemann多様体なので [Riemann多様体の発散定理](../../GA/GA1/index.md#thm-ga1-divergence) によりこの積分は零です。したがって形式随伴は $d_A^*a=-\sum_i(\nabla^A_{e_i}a)(e_i)$ となります。滑らかな切断で得た積分等式は密度と連続性によりSobolev空間でも成立します。

<a id="prop-diff4d4-gauge-derivative"></a>

<!-- formal-statement-start -->
> **命題（Sobolevゲージ作用の微分）**  
> 滑らかな接続 $A$ と上記のSobolev空間について、恒等元での軌道写像 $g\mapsto A^g$ の微分は

$$
H^{k+1}(\operatorname{ad}P)\to H^k(T^*M\otimes\operatorname{ad}P),\qquad
u\mapsto d_Au
$$

> である。作用の無限小方向に $L^2$ 直交する1形式 $a\in H^k$ は $d_A^*a=0$ を満たすものと一致する。
<!-- formal-statement-end -->

### 証明の見取り図

指数級数を一次まで展開し、接続の差を取ります。直交条件は形式随伴で零形式の条件に移します。

<!-- proof-start -->
### 証明

$t$ はゲージ変換を動かす実パラメータです。$d$ は $t$ を固定して基底変数を微分し、$d/dt$ は基底点を固定して変換のパラメータを微分します。

$g(t)=\exp(tu)=I+tu+O(t^2)$、$g(t)^{-1}=I-tu+O(t^2)$ と $H^{k+1}$ ノルムで展開できます。ここで残差は固定した $u$ に対しノルムが定数倍の $t^2$ 以下です。積評価と微分の連続性で

$$
g(t)^{-1}Ag(t)=A+t(Au-uA)+O(t^2),
$$

$$
g(t)^{-1}dg(t)=t\,du+O(t^2)
$$

が $H^k$ で成り立ちます。二式を加え、$t$ で割って $t\to0$ とすれば $du+[A,u]=d_Au$。同じ級数展開を小さい $u$ に対して行うと残差は $O(\|u\|_{H^{k+1}}^2)$ であり、[Fréchet微分](../../../解析系/F0/F0-02C3/index.md#def-f0-02c3-frechet-derivative) の意味でもこの写像が微分です。

任意の $u$ に対し $(d_Au,a)_{L^2}=0$ とすると、形式随伴の式から $(u,d_A^*a)_{L^2}=0$。滑らかな切断が $L^2$ に稠密であり、$d_A^*a\in H^{k-1}\subset L^2$ なので $d_A^*a=0$。逆は同じ随伴式から従います。
<!-- proof-end -->

この直交条件を満たす接続の集合を、軌道の方向を除いて近くの接続を記述するために用います。

<a id="def-diff4d4-coulomb-slice"></a>

<!-- formal-statement-start -->
> **定義（Coulomb切片）**  
> 滑らかな基準接続 $A$ と上記の整数 $k\ge3$ について、

$$
S_A=\{A+a\in\mathcal A_k:d_A^*a=0\}
$$

> をCoulomb切片と呼ぶ。実際の局所座標では $a$ の $H^k$ ノルムの小さい近傍に制限する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d4-coulomb-slice -->
**定義の確認**。平坦4トーラスの自明な $U(1)$ 束で $A=0$、$a=i\cos x^1dx^2$ とします。虚数値滑らかな1形式で $H^k$ に属し、$d^*a=-i\partial_2(\cos x^1)=0$ です。従って $A+a\in S_A$。これに対して $b=i\cos x^1dx^1$ は $d^*b=i\sin x^1\ne0$ なので切片には属しません。$a$ の代わりに任意に小さい実数倍を使えば局所切片の例になります。
<!-- definition-example-end -->

## 4. 本当に切片へ移せるのか

まず零形式の二階作用素 $\Delta_A=d_A^*d_A$ を考えます。[前講の主記号の規約](../DIFF4D3/index.md#prop-diff4d3-symbol) と同じく $\partial_j\mapsto i\xi_j$ とすると $d_A$ の主記号は $u\mapsto i\xi\otimes u$、$d_A^*$ の主記号は $a\mapsto-i\iota_{\xi^\sharp}a$（$\iota_{\xi^\sharp}a=a(\xi^\sharp)=\sum_j\xi_j a_j$ はベクトルを1形式の引数へ代入する縮約）です。

したがって主記号を合成すると

$$
\sigma(\Delta_A)(x,\xi)u
=(-i)i\sum_j\xi_j^2u=|\xi|^2u
$$

であり、非零 $\xi$ で可逆です。また $(u,\Delta_Au)_{L^2}=\|d_Au\|_2^2$ なので核は $K=\ker d_A$ です。核に入る切断は共変微分が零で、平行切断と呼びます。$\Delta_A$ の一般楕円正則性により核は滑らかで有限次元です。

$d_A^*d_A$ の逆を得るため、この核を除きます。$E_j=\{u\in H^j(\operatorname{ad}P):u\perp_{L^2}K\}$ とします。直交条件は有限個の連続線形条件なので各 $E_j$ は閉部分空間、従って完備です。

次の解析的事実を使います。滑らかな係数の自己共役なLaplace型作用素（主記号が $|\xi|^2I$）について、閉多様体では楕円評価

$$
\|u\|_{H^{m+2}}\le C_m(\|\Delta_A u\|_{H^m}+\|u\|_{L^2})
$$

が成り立ち、分布解の正則性も同じ次数まで上がります。この一般のベクトル束版の楕円正則性は外部入力です。[GPDE9の内部正則性](../../../解析系/GPDE/GPDE9/index.md#thm-gpde9-lipschitz-coefficient-h2) の滑らかな係数・閉多様体への拡張に相当します。以下ではこの入力から必要な可逆性を導きます。

まず $K^\perp$ で次の評価を示します。

$$
\|u\|_{H^1}\le C\|d_Au\|_2.
$$

共変微分のノルム同値性により

$$
\|u\|_{H^1}\le C'(\|d_Au\|_2+\|u\|_2)
$$

です。もし $\|u\|_2\le C''\|d_Au\|_2$ が失敗すれば、$K^\perp$ 内の列で

$$
\|u_n\|_2=1,\qquad \|d_Au_n\|_2\to0
$$

となるものを取れます。上の評価により $H^1$ 有界で、[Rellichの定理](../../GA/GA2/index.md#thm-ga2-rellich) を有限個の切断座標へ適用すると $L^2$ で強収束する部分列があります。

弱微分の定義から極限 $u$ は $d_Au=0$、楕円正則性で滑らかなので $K$ に属します。一方直交性と $\|u\|_2=1$ は強収束で保存されます。$u\in K\cap K^\perp$ なら零であることに矛盾します。

任意の $f\in E_{k-1}$ に対し $E_1$ 上の双線形形式 $(d_Au,d_Av)_{L^2}$ は連続かつ上の不等式で強圧的です。右辺 $(f,v)_{L^2}$ は連続です。[Lax–Milgram定理](../../../解析系/GPDE/GPDE7/index.md#thm-gpde7-lax-milgram) から一意の $u\in E_1$ が存在し、任意の $v\in E_1$ について

$$
(d_Au,d_Av)_{L^2}=(f,v)_{L^2}
$$

です。$v\in K$ では両辺とも零なので、任意の $H^1$ 切断へ成立が拡張されます。すなわち弱い意味で $\Delta_Au=f$。一般楕円正則性で $u\in H^{k+1}$、従って $E_{k+1}$ です。核との交わりが零なので単射でもあります。有界な全単射 $\Delta_A:E_{k+1}\to E_{k-1}$ は [有界逆定理](../../../解析系/FA/FA2/index.md#thm-fa2-bounded-inverse) により有界な逆を持ちます。

この可逆性は核を除いた空間でのみ成立します。核を除くことが次の切片の一意性を保証する仕組みです。

<a id="thm-diff4d4-local-slice"></a>

<!-- formal-statement-start -->
> **定理（滑らかな基準接続での局所Coulomb切片）**  
> 上記の滑らかな接続 $A$ に対し、十分小さい $a\in H^k(T^*M\otimes\operatorname{ad}P)$ について、$K^\perp$ 内の十分小さい $u\in H^{k+1}(\operatorname{ad}P)$ が一意に存在し、

$$
d_A^*((A+a)^{\exp u}-A)=0
$$

> となる。一意性は指定された小さい指数座標の中でのものである。
<!-- formal-statement-end -->

### 証明の見取り図

切片条件をBanach空間の方程式として書き、$u$ に関する微分が $\Delta_A$ になることを用います。核を除いた上で縮小写像を作ります。

<!-- proof-start -->
### 証明

$\Phi(u,a)=d_A^*((A+a)^{\exp u}-A)$ と置きます。これは $E_{k+1}\times H^k$ の零の近傍から $E_{k-1}$ への滑らかな写像です。

像が $K^\perp$ にあるのは、任意の $v\in K$ に対して $(v,d_A^*b)=(d_Av,b)=0$ だからです。滑らかさは指数級数、積、微分の連続性から従います。

$\Phi(0,0)=0$ です。$D_u\Phi(0,0)$ は第二引数 $a=0$ を固定した第一引数のFréchet微分を表し、その微分方向を $v$ とします。[ゲージ作用の微分](#prop-diff4d4-gauge-derivative) により

$$
D_u\Phi(0,0)v=d_A^*d_Av=\Delta_Av.
$$

前段の有界逆を $L=\Delta_A^{-1}$ と書きます。$T_a(u)=u-L\Phi(u,a)$ を考えると $D_u T_0(0)=I-L\Delta_A=0$ です。微分の連続性により、ある閉球 $\|u\|\le r$ と十分小さい $a$ の範囲で $\|D_u T_a(u)\|\le1/2$ とできます。ここで $u$ のノルムは $H^{k+1}$ です。線分上で微分を積分すると

$$
\|T_a(u)-T_a(v)\|\le\tfrac12\|u-v\|.
$$

さらに $T_a(0)=-L d_A^*a$ なので $a$ を十分小さくして $\|T_a(0)\|\le r/2$ とすれば、$\|T_a(u)\|\le r/2+\|u\|/2\le r$。よって閉球を自身へ写す縮小写像です。

$u_0=0,\ u_{n+1}=T_a(u_n)$ とすると $\|u_{n+1}-u_n\|\le2^{-n}\|u_1-u_0\|$。差の級数が収束するため完備性で極限 $u$ が存在し、連続性から $u=T_a(u)$。$L$ が単射なので $\Phi(u,a)=0$ です。もう一つの解 $v$ が同じ球にあれば $\|u-v\|\le\|u-v\|/2$ から一致します。
<!-- proof-end -->

この定理で近傍の接続を切片に移せますが、離れたゲージ変換による同一視を全て排除したわけではありません。次に基準接続を固定する変換を調べます。

## 5. 既約接続と可約接続

接続を変えないゲージ変換は、軌道方向の微分が零となる平行切断と密接に関係しています。有限の変換についても同じ仕組みを使います。群の中心 $Z(G)$ は群の全ての元と可換する元の集合です。$G$ の中心元は局所枠を変えたときの共役で不変なので、大域的な定数ゲージ変換を定めます。

<a id="def-diff4d4-stabilizer"></a>

<!-- formal-statement-start -->
> **定義（既約接続と可約接続）**  
> 上記の接続空間へのゲージ群の作用に対して、滑らかな場合の [接続の安定化群](../../GBG/GBG13/index.md#def-gbg13-stabilizer) と同様に、接続 $A\in\mathcal A_k$ の安定化群を

$$
\operatorname{Stab}(A)=\{g\in\mathcal G_{k+1}:A^g=A\}
$$

> とする。中心 $Z(G)$ の定数切断（中心元は共役で変化しないので大域的に定まる）は常に安定化群に含まれる。安定化群がこの中心だけなら $A$ を既約接続、それより大きければ可約接続と呼ぶ。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d4-stabilizer -->
**定義の確認**。自明な $U(1)$ 束上の任意の滑らかな接続では、可換性から $A^g=A+g^{-1}dg$。これが $A$ と等しいことは $dg=0$ と同値です。連結性から $g$ は定数、逆に全定数は固定します。よって $\operatorname{Stab}(A)=U(1)=Z(U(1))$ となり、接続だけを考える本定義では既約です。

自明な $SU(2)$ 束の自明接続 $A=0$ では $A^g=g^{-1}dg$。固定条件は $dg=0$、すなわち定数であり、安定化群は $SU(2)$ 全体です。中心は $\{I,-I\}$ に限られるため、この接続は可約です。
<!-- definition-example-end -->

滑らかな接続 $A$ で基点 $x$ とその上の主束の枠を選びます。閉曲線に沿って接続で平行移動したときの回転を群元として記録します。全ての基点付き区分的滑らかな閉曲線から得られる群を [ホロノミー群](../../GBG/GBG15/index.md#def-gbg15-holonomy) $\operatorname{Hol}_x(A)$ と呼びます。群の部分集合 $H$ と可換する元全体 $\{q\in G:qh=hq\ (h\in H)\}$ を中心化群 $C_G(H)$ と呼びます。

<a id="prop-diff4d4-holonomy"></a>

<!-- formal-statement-start -->
> **命題（安定化群とホロノミーの中心化群）**  
> 連結な閉多様体上の滑らかな接続 $A$ の安定化群は、基点の枠での値を取ることにより

$$
\operatorname{Stab}(A)\cong C_G(\operatorname{Hol}_x(A))
$$

> と同型になる。特に $SU(2)$ ではホロノミーの中心化群が $\{\pm I\}$ なら既約である。
<!-- formal-statement-end -->

### 証明の見取り図

固定条件を平行移動の方程式に変換します。平行な切断の基点値は閉曲線で矛盾しない必要があり、その条件が中心化群です。

<!-- proof-start -->
### 証明

$g^{-1}Ag+g^{-1}dg=A$ の両辺に左から $g$ を掛けると $dg+Ag-gA=0$。これは行列束の随伴作用による共変微分が零という条件です。滑らかな $A$ に対してこの弱方程式を満たす $g\in H^{k+1}$ は、共変微分の形式随伴を施したLaplace型作用素の零解となり、楕円正則性で滑らかです。

曲線 $\gamma(t)$ 上の局所枠で $A_t=A_{\gamma(t)}(\dot\gamma(t))$ と置きます。これは接続1形式を曲線の接ベクトルに作用させた行列で、接続全体のパラメータ微分ではありません。

[局所輸送行列とsection変更](../../GBG/GBG14/index.md#prop-gbg14-local-transport) により、平行移動行列 $U(t)$ は $U(0)=I$、$U'(t)=-A_t U(t)$ を満たします。

ここでプライムは $d/dt$ で、$g(t)=g(\gamma(t))$ の微分は連鎖律で $g'(t)=(dg)_{\gamma(t)}(\dot\gamma(t))$ です。

固定条件 $dg+[A,g]=0$ を $\dot\gamma(t)$ に代入すれば $g'+A_tg-gA_t=0$ です。一方 $U^{-1}U=I$ を $t$ で微分すると $(U^{-1})'=-U^{-1}U'U^{-1}=U^{-1}A_t$。積の微分則から

$$
\begin{aligned}
\frac{d}{dt}(U^{-1}gU)
&=U^{-1}A_tgU+U^{-1}g'U-U^{-1}gA_tU\\
&=U^{-1}(g'+A_tg-gA_t)U=0.
\end{aligned}
$$

局所枠が切り替わる場合も、共役による貼り合わせと平行移動の合成則でこの関係がつながります。

従って $g(t)=U(t)g(0)U(t)^{-1}$ です。閉曲線で基点へ戻れば $g(x)$ が全てのホロノミー元と可換します。また任意の点は基点から曲線で到達できるので、基点値で切断が一意に定まります。

逆に $q$ が中心化群に属するとし、基点から任意の点 $y$ への平行移動で $g(y)=U_\gamma qU_\gamma^{-1}$ と定めます。二つの道 $\gamma,\eta$ の平行移動の差 $U_\eta^{-1}U_\gamma$ は基点付き閉曲線のホロノミーです。これが $q$ と可換なので

$$
U_\gamma qU_\gamma^{-1}=U_\eta qU_\eta^{-1}.
$$

よって道によらず定まります。座標球内で基点までの道を固定し、その後の短い道を滑らかに選ぶと、常微分方程式の解の滑らかな依存性から $g$ は滑らかです。

構成から共変微分が零で、固定条件を満たします。積も共役で運ばれるため基点値の写像は群同型です。
<!-- proof-end -->

$SU(2)$ の非中心元はユニタリ行列なので異なる固有値 $e^{it},e^{-it}$（$t\notin\pi\mathbb Z$）を持ちます。これと可換する行列は二つの固有線を保存するため、その固有基底で対角です。従って中心化群は $U(1)$ に同型な対角群です。二つの非中心元が互いに可換しないなら、一方と可換する非中心元がもう一方とも可換することはできません。もしできれば両方がその非中心元の固有基底で対角となり互いに可換してしまうからです。この場合、安定化群は中心だけです。

具体的に、周期 $2\pi$ の平坦4トーラスの自明 $SU(2)$ 束で、$\mathfrak{su}(2)$ の二つの元 
$$
J_1=\operatorname{diag}(i,-i),\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
$$

とします。どちらも反Hermitianかつ跡零なので、その係数を持つ1形式はこの自明束の接続を定めます。

接続 $A=J_1dx^1/4$ の平行移動は常に対角で、第一座標を一周すると $U'=-J_1U/4$、$U(0)=I$ です。

$J_1^2=-I$ により $\exp(\theta J_1)=\cos\theta\,I+\sin\theta\,J_1$ だから、$U(2\pi)=\exp(-\pi J_1/2)=-J_1$ となります。従って安定化群は対角 $U(1)$ で、中心より大きい可約接続です。

一方 $A=(J_1dx^1+J_2dx^2)/4$ では第一・第二座標の一周がそれぞれ $-J_1,-J_2$ を与え、両者は反可換です。従って安定化群は $\{\pm I\}$ で既約接続です。

なお、Spinᶜの場合に後で扱う接続とスピノルの組は、接続単体とは異なる作用を持ちます。スピノルが零でないとき定数位相もその値を変えるため、組の安定化群は小さくなります。従って本講の $U(1)$ 接続単体の既約性を、後の方程式の可約解の定義へそのまま持ち込まないことが重要です。

## 6. 演習と詳細解答

<a id="ex-diff4d4-a1"></a>

### DIFF4D4-A1 微分次数
- Level: A

$k=3$ とする。$A$ が $H^3$、$g$ が $H^4$ のとき、変換式の各項のSobolev次数を確認せよ。

<!-- solution-start -->
**詳細解答**。[Sobolev完備化された接続空間とゲージ群](#def-diff4d4-sobolev-gauge) では $g^{-1}=g^*$ なので $H^4$。$dg\in H^3$、また $H^4\subset H^3$。第1節の積評価 $H^3\times H^3\to H^3$ により $g^{-1}Ag$ と $g^{-1}dg$ はともに $H^3$。従って和は $H^3$ に属します。
<!-- solution-end -->

<a id="ex-diff4d4-a2"></a>

### DIFF4D4-A2 Coulomb条件
- Level: A

平坦4トーラスの $U(1)$ 自明接続で $a=i(\sin x^1dx^1+\cos x^1dx^2)$ に $d^*$ を作用させよ。

<!-- solution-start -->
**詳細解答**。正規座標で $d^*a=-\sum_j\partial_j a_j$。$\partial_1(i\sin x^1)=i\cos x^1$、$\partial_2(i\cos x^1)=0$、残りも零。よって $d^*a=-i\cos x^1$。 [Coulomb切片](#def-diff4d4-coulomb-slice) の条件を満たしません。
<!-- solution-end -->

<a id="ex-diff4d4-a3"></a>

### DIFF4D4-A3 可換な軌道の微分
- Level: A

$U(1)$ で $g_t=e^{itu}$（$u$ は滑らかな実関数）とする。$A^{g_t}$ を厳密に求め、$t=0$ で微分せよ。

<!-- solution-start -->
**詳細解答**。$g_t$ の下付き $t$ は変換の族を表し、微分記号ではありません。$d$ は $t$ を固定して基底変数を微分します。

可換性から $g_t^{-1}Ag_t=A$、連鎖律から $dg_t=it e^{itu}du$。よって $A^{g_t}=A+itdu$。今度は基底点を固定して $t$ で微分すると

$$
\left.\frac{d}{dt}A^{g_t}\right|_{t=0}=i\,du=d_A(iu).
$$

これは[ゲージ作用の微分](#prop-diff4d4-gauge-derivative) と一致します。
<!-- solution-end -->

<a id="ex-diff4d4-a4"></a>

### DIFF4D4-A4 核と中心
- Level: A

自明 $SU(2)$ 束の自明接続で $K=\ker d_A$ の実次元と安定化群を求めよ。

<!-- solution-start -->
**詳細解答**。$d_Au=du$ なので連結性から $u$ は定数。$\mathfrak{su}(2)$ は跡零反Hermitian行列で、$it,-it$ の対角成分と上右 $p+iq$（下左 $-p+iq$）の3実パラメータで決まります。従って $\dim_{\mathbb R}K=3$。一方 [安定化群の定義](#def-diff4d4-stabilizer) から $dg=0$ の定数変換全体 $SU(2)$ です。中心より大きいので可約です。
<!-- solution-end -->

<a id="ex-diff4d4-b1"></a>

### DIFF4D4-B1 可換な切片への移動
- Level: B

平坦4トーラスの $U(1)$ 自明接続で $a=i(\sin x^1dx^1+\cos x^1dx^2)$ とする。平均零の実関数 $f$ で $a^{\exp(if)}$ を切片へ移せ。

<!-- solution-start -->
**詳細解答**。変換後は $a+i\,df$ です。$d^*a=-i\cos x^1$ なので切片条件は $-i\cos x^1+i\,d^*df=0$、すなわち $-\sum_j\partial_j^2f=\cos x^1$。$f=\cos x^1$ は平均零で $-\partial_1^2 f=\cos x^1$ を満たします。$df=-\sin x^1dx^1$ を代入すると変換後は $i\cos x^1dx^2$、[Coulomb切片の定義](#def-diff4d4-coulomb-slice) の条件を満たします。

一意性は平均零の二解の差 $h$ が $d^*dh=0$ を満たし、部分積分で $\|dh\|_2=0$、連結性と平均零から $h=0$ となることによります。
<!-- solution-end -->

<a id="ex-diff4d4-b2"></a>

### DIFF4D4-B2 軌道と直交分解
- Level: B

滑らかな基準接続 $A$ と任意の $a\in H^k(T^*M\otimes\operatorname{ad}P)$ に対し $a=d_Au+b$、$u\in E_{k+1}$、$d_A^*b=0$ と一意に分解できることを示せ。

<!-- solution-start -->
**詳細解答**。$d_A^*a$ は $H^{k-1}$ で、任意の $v\in K$ に対し $(v,d_A^*a)=(d_Av,a)=0$。従って $E_{k-1}$ に属します。

[局所Coulomb切片定理の準備で示した可逆性](#thm-diff4d4-local-slice) を使って $u=\Delta_A^{-1}d_A^*a$ と置きます。$b=a-d_Au$ とすれば $d_A^*b=d_A^*a-\Delta_Au=0$。二分解の差を取ると $d_A(u-u')=b'-b$、随伴を作用させて $\Delta_A(u-u')=0$。$u-u'\in K^\perp$ なので零、$b=b'$。また [ゲージ作用の微分](#prop-diff4d4-gauge-derivative) の直交条件から $(d_Au,b)_{L^2}=0$ で、$\|a\|_2^2=\|d_Au\|_2^2+\|b\|_2^2$ です。
<!-- solution-end -->

<a id="ex-diff4d4-b3"></a>

### DIFF4D4-B3 二つのホロノミー
- Level: B

$SU(2)$ のホロノミーに $h_1=\operatorname{diag}(i,-i)$ と $h_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ が含まれるとする。安定化群を計算せよ。

<!-- solution-start -->
**詳細解答**。$h_1$ の二固有値は異なるため、$qh_1=h_1q$ なら $q$ は二つの固有線を保存します。実際 $h_1v=\lambda v$ に対して $h_1(qv)=q(h_1v)=\lambda qv$ です。この固有基底で $q$ は対角で、ユニタリ性と行列式1の条件から $\operatorname{diag}(z,\bar z)$（$|z|=1$）となります。

$qh_2=\begin{pmatrix}0&z\\-\bar z&0\end{pmatrix}$、$h_2q=\begin{pmatrix}0&\bar z\\-z&0\end{pmatrix}$。一致には $z=\bar z$ が必要で、絶対値1から $z=\pm1$。この二元は全ての群元と可換します。よって [安定化群とホロノミーの中心化群](#prop-diff4d4-holonomy) より安定化群は $\{\pm I\}$、既約です。
<!-- solution-end -->

<a id="ex-diff4d4-c1"></a>

### DIFF4D4-C1 局所切片は大域的な一意代表ではない
- Level: C

平坦4トーラスの自明 $U(1)$ 束で $A=0$、$g=e^{inx^1}$（$n$ は零でない整数）とする。$A$ と $A^g$ がともにCoulomb切片に属することを確認し、局所定理と矛盾しない理由を説明せよ。

<!-- solution-start -->
**詳細解答**。周期性は

$$
g(x^1+2\pi)=g(x^1)e^{2\pi in}=g(x^1)
$$

なので大域的な滑らかなゲージ変換です。$A^g=g^{-1}dg=in\,dx^1$、その成分は定数なので $d^*A^g=0$。$A$ も $d^*0=0$ で、両者は異なる切片上の接続ですがゲージ同値です。

もし $g=\exp(if)$ と大域的な周期的実関数 $f$ を選べたなら

$$
i\,df=g^{-1}dg=in\,dx^1.
$$

従って $x^1$ 方向の一周で

$$
0=f(2\pi)-f(0)=2\pi n
$$

となり矛盾します。[局所Coulomb切片定理](#thm-diff4d4-local-slice) は核に直交する小さい指数座標での解のみを一意にします。この変換はその座標に含まれず、接続の差も $n$ を零に近づけられないため、局所定理には反しません。
<!-- solution-end -->

## 7. 次の問い

ゲージ方向の微分と切片条件を用意できました。次講では曲率の自己双対成分を零にする方程式を導入し、この条件とエネルギーおよび位相数との関係を調べます。

参考文献： [Donaldson–Kronheimer, The Geometry of Four-Manifolds, §4.2](https://academic.oup.com/book/52942)（接続空間・ゲージ作用・局所切片）。
