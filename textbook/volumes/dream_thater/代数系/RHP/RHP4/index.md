# RHP4 主不等式(M)と補助評価(B)/(C)

[RHP3の片側余項上界による零点不存在判定](../RHP3/index.md#thm-rhp3-one-sided-criterion)は、法と補助素数を固定した余項を全十分大な実数で評価する経路でした。本講では Rubinstein v2 の ζ に特化した経路を学びます。こちらでは補助素数をスケールごとに選び直し、しかも上界が得られるのは離れた区間です。従って RHP3 の定理をそのまま適用することはできません。

目標は、算術的構成から必要となる一つの不等式 (M) の形を理解し、補助評価 (B), (C) を古典的な解析的整数論の結果から導き、三つを合わせたときに RH が従うことを証明することです。(M) の算術的証明は後続講の課題として残します。一般の Dirichlet GRH に対する固定法の経路と、本講の ζ に対する可変法の経路を混同しないようにします。

## 1. 平滑化和と中心化

[文字付きvon Mangoldt級数](../../ANT/ANT8/index.md#prop-ant8-character-log-derivative)と [RHP2 の余項](../RHP2/index.md#def-rhp2-remainder)の計算を、和に $y$ を掛けた規格化で扱います。

$\Lambda$ は [von Mangoldt関数](../../NT/NT8/index.md#def-nt8-von-mangoldt)、$\gamma$ は Euler 定数です。

以下 $\chi$ は[原始Dirichlet文字](../../ANT/ANT3/index.md#def-ant3-primitive)で、法1の文字を $1$ とします。

$L(s,\chi)$ は[Dirichlet L関数](../../ANT/ANT3/index.md#def-ant3-l-function)（法1では $\zeta(s)$）、$L'(s,\chi)$ は文字を固定して複素変数 $s$ について微分したものです。

和の添字 $r$ は正整数を走り、$\log$ は自然対数です。和から極に由来する項と一次の定数項を引き、零点の影響を取り出します。

<a id="def-rhp4-centered-sum"></a>

<!-- formal-statement-start -->
> **定義（原始文字の中心化平滑和）**
>
> 原始Dirichlet文字 $\chi$ と実数 $y\ge1$ に対して

$$
S_\chi(y)=\sum_{r\le y}\Lambda(r)\chi(r)(y/r-1),
\qquad c_\chi=L'(1,\chi)/L(1,\chi)\quad(\chi\ne1).
$$

$c_\chi$ は [境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary)によって定義できます。非自明な原始文字と法1について、主項を除いた和をそれぞれ

$$
\begin{aligned}
G_\chi(y)&=S_\chi(y)+c_\chi y\quad(\chi\ne1),\\
G(y)=G_1(y)&=S_1(y)-y\log y+(1+\gamma)y
\end{aligned}
$$

と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp4-centered-sum -->
**定義の確認**。 法1の文字はすべての整数で値1です。法3の非主文字 $\chi$ は剰余類1, 2, 0でそれぞれ値1, -1, 0を取ります。法3は素数なので、真の約数は1だけです。$\chi(2)=-1$ であるため法1から誘導されず、原始です。

$y=3$ では $r=1$ の von Mangoldt 関数は零、$r=3$ の重みは $3/3-1=0$ です。従って残る $r=2$ の係数を代入して

$$
S_1(3)=\tfrac12\log2,\qquad
S_\chi(3)=-\tfrac12\log2.
$$

中心化の定義に戻ると

$$
G(3)=\tfrac12\log2-3\log3+3(1+\gamma),
\qquad G_\chi(3)=-\tfrac12\log2+3c_\chi.
$$

後者の $c_\chi$ は[境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary)によって有限であり、極のない文字に $y\log y$ を引く必要はありません。
<!-- definition-example-end -->

実際、$\psi_\chi(u)=\sum_{r\le u}\Lambda(r)\chi(r)$、$\delta_\chi=\mathbf1_{\chi=1}$ と置くと、各 $r\le y$ で $y\int_r^y u^{-2}du=y/r-1$ です。有限和を積分へ戻して

$$
S_\chi(y)=y\int_1^y\psi_\chi(u)\frac{du}{u^2}.
$$

古典的な素数分布の評価を後で示すと、$\psi_\chi(u)-\delta_\chi u$ を $u^{-2}$ 倍した積分は絶対収束します。実変数 $\sigma>1$ を固定します。$\sum_r\Lambda(r)r^{-\sigma}$ が収束するため、各項の積分

$$
\int_r^\infty u^{-\sigma-1}du=\frac{r^{-\sigma}}{\sigma}
$$

を足す操作は絶対収束します。[文字付きvon Mangoldt級数](../../ANT/ANT8/index.md#prop-ant8-character-log-derivative)（法1は ζ の対数微分）と $\int_1^\infty u^{-\sigma}du=1/(\sigma-1)$ から

$$
\int_1^\infty(\psi_\chi(u)-\delta_\chi u)u^{-\sigma-1}du
=-\frac{L'}{\sigma L}(\sigma,\chi)-\frac{\delta_\chi}{\sigma-1}.
$$

$\sigma\downarrow1$ で優収束定理を適用し、法1では $-\zeta'/\zeta(\sigma)=1/(\sigma-1)-\gamma+O(\sigma-1)$ を用います。$1/\sigma=1-(\sigma-1)+O((\sigma-1)^2)$ なので、極を引いた極限は $-1-\gamma$ です。非自明文字では $-c_\chi$ となります。従って

$$
G_\chi(y)=-y\int_y^\infty
(\psi_\chi(u)-\delta_\chi u)\frac{du}{u^2}.
$$

この積分表示の収束と一様性は第3節で正当化します。ここで $G$ は $y$ を掛けた規格化であり、RHP2 の $R_q$ とは異なります。

奇素数 $q,d$ は異なり、$q\equiv3\pmod8$、$d\equiv7\pmod{16}$、$q\mid d+1$ とします。

$\chi_q,\chi_d$ を各法の[Legendre 記号](../../NT/NT3/index.md#def-nt3-legendre-symbol)、$\eta=\chi_q\chi_d$ を点ごとの積とします。

Legendre 記号は、法を割る整数で0、非零平方で1、それ以外で -1 となる二次文字です。各文字は素数法の非主文字なので原始です。

中国剰余定理で法 $qd$ の単数群は二つの素数法の単数群の積になります。$\eta$ は両方の成分で非自明なので、法1、法 $q$、法 $d$ のいずれからも誘導されず原始非自明です。

平方剰余を $q$ で、平方非剰余を $d$ で選び、二つの二次文字を同時に使う余項を作ります。

<a id="def-rhp4-two-twist-remainder"></a>

<!-- formal-statement-start -->
> **定義（二つの二次文字による素数冪余項）**
>
> 異なる奇素数 $q\equiv3\pmod8$、$d\equiv7\pmod{16}$、$q\mid d+1$ に対し、$\chi_q,\chi_d$ は各法の Legendre 記号、$\eta=\chi_q\chi_d$ とする。実数 $y\ge1$ について

$$
\begin{aligned}
S_{q,d}(y)&=\sum_{r\le y}\Lambda(r)
(1+\chi_q(r))(1-\chi_d(r))(y/r-1),\\
R_{q,d}(y)&=S_{q,d}(y)-y\log y\\
&\qquad +(1+\gamma+c_{\chi_q}-c_{\chi_d}-c_\eta)y.
\end{aligned}
$$

と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp4-two-twist-remainder -->
**定義の確認**。 $q=3,d=23,y=8$ と取ります。3, 23 は異なる奇素数で、

$$
3\equiv3\pmod8,\quad 23\equiv7\pmod{16},\quad 3\mid24
$$

が成立します。法23の非零平方は $j=1,\ldots,11$ の $j^2$ の余りを取ればすべて得られます（残りの非零元はそれらの負元です）。

$$
\{1,2,3,4,6,8,9,12,13,16,18\}.
$$

従って、素数冪 $r=2,3,4,8$ は法23の平方なので第二因子が零です。$r=5$ は法3で非平方なので第一因子が零です。残る $r=7$ は法3で平方、法23で非平方なので二因子はともに2です。それ以外は $\Lambda(r)=0$ です。ゆえに

$$
S_{3,23}(8)=4\log7(8/7-1)=4\log7/7.
$$

$$
\begin{aligned}
R_{3,23}(8)
&=4\log7/7-8\log8\\
&\quad+8(1+\gamma+c_{\chi_3}-c_{\chi_{23}}-c_\eta).
\end{aligned}
$$

三つの文字は直前の原始性の論証を満たし、定数項は有限です。
<!-- definition-example-end -->

四項へ展開すると $S_{q,d}=S_1+S_{\chi_q}-S_{\chi_d}-S_\eta$ です。定数項も同じ符号で組み合わせて

$$
R_{q,d}=G+G_{\chi_q}-G_{\chi_d}-G_\eta.
$$

よって $R_{q,d}$ の上界と三つの捻りの絶対値上界が得られれば、$G$ の上界へ進めます。

## 2. 補助素数の選択と短いスケールの評価 (B)

固定した文字について RH 級の評価を仮定しては循環になります。[相対誤差](../../../計算系/NA/NA1/index.md#def-na1-absolute-relative-error)は真の値に対する誤差の比です。ここでは非常に多くの補助素数候補を作り、二乗平均が小さい候補だけを選びます。零点密度評価（指定領域に零点を持つ文字の個数の上界）によって、残りの無限和も制御します。

### 引用する古典的入力

本節では Rubinstein v2 §III.1 の Q1–Q4 を次の形で引用します。零点を $\rho=\beta+it$（$\beta,t$ は実数）と表し、$\sigma$ は一般の複素変数の実部とします。導手は[原始Dirichlet文字](../../ANT/ANT3/index.md#def-ant3-primitive)を与える最小の法です。$\varphi(l)$ は[Eulerのトーシェント関数](../../NT/NT2/index.md#def-nt2-euler-phi)、$(b,l)$ は最大公約数、$\ll$ と $O$ は絶対値を定数倍で抑える記号です。添字を付けた場合はそのパラメータへの依存を許します。定数は一様で、これらの深い解析的定理自体の証明はここでは行いません。

- Q1（Landau–Page 型零点不存在領域）：法 $l\ge2$ の文字の $L$ 関数の族には $\beta\ge1-c_1/\log(l(|t|+3))$ に高々一つの例外があり、その場合は実非主文字の単純実零点 $\beta_1$ で、$1-\beta_1\gg1/l$。共通の法へ誘導しても正の半平面で零点は保存されます。
- Q2（Thorner–Zaman の相対誤差付き算術級数素数定理）：$l\ge2$、$(b,l)=1$、$v\ge l^{12}$ として、素数の対数重み付き和は

$$
\begin{aligned}
\sum_{\substack{p\le v\\p\equiv b\ (l)}}\log p
&=A_b(v)(1+O(k(v))),\\
A_b(v)&=\frac{v-\chi_1(b)v^{\beta_1}/\beta_1}{\varphi(l)},\\
k(v)&=e^{-c_2\log v/\log l}
+e^{-c_2(\log v)^{3/5}(\log\log v)^{-1/5}}.
\end{aligned}
$$

例外がなければ第二項はないものとします。例外項を誤差へ吸収しない相対評価であることが重要です。

- Q3（Montgomery の零点密度評価の弱い形）：導手が $Q$ 以下の原始文字で、$\beta>1-1/400,\ |t|\le Q$ に零点を持つものの個数は $O(Q^{1/4})$。
- Q4（零点不存在長方形内の対数微分）：原始非自明文字の導手が $Q$ 以下で Q3 の領域に零点がないなら、$0<\omega<1/400$ を固定し、$\sigma\ge1-1/400+\omega,\ |t|\le Q-1$ で $|L'/L(\sigma+it,\chi)|\ll_\omega\log Q$。

Q1 と Q2 の例外は同じ零点不存在領域（Thorner–Zaman の導入部の定数 $c_1=1/13$）で判定します。Q2 の出典は [Thorner–Zaman, Refinements to the prime number theorem for arithmetic progressions, Corollary 1.4・Remark 1.5](https://arxiv.org/abs/2108.10878)、Q3 は Montgomery, Topics in Multiplicative Number Theory, Theorem 12.2、Q4 は Titchmarsh §3.9 および Montgomery–Vaughan Lemma 6.3 です（v2 の引用に従う）。

<a id="thm-rhp4-estimate-b"></a>

<!-- formal-statement-start -->
> **定理（短いスケールの補助素数評価 B）**
>
> 整数 $M_0\ge1$、$0<\epsilon<1/52$、実数 $J\ge1$ を固定する。十分大な各実数 $Y$ に対し、異なる奇素数 $q,d$ を次のように選べる。

$$
\begin{aligned}
q&\equiv3\pmod8,& \tfrac12Y^{\epsilon/5}&<\log q\le Y^{\epsilon/5},\\
d&\equiv7\pmod{16},&
\tfrac12Y^{\epsilon/5}(\log Y)^2&<\log d\le Y^{\epsilon/5}(\log Y)^2.
\end{aligned}
$$

> $q,d$ は $M_0$ と互いに素で、$q$ および $Y^{\epsilon/5}$ 以下の全奇素数は $d+1$ を割る。導手が $8M_0$ を割る任意の原始文字 $\xi$（法1の文字を含む）と $(i,j)\in\{0,1\}^2\setminus\{(0,0)\}$ に対し、原始積文字 $\chi=\xi\chi_q^i\chi_d^j$ は全 $Y\le y\le Y^J$ で

$$
|G_\chi(y)|\le y^{1/2+\epsilon/2},
\qquad |c_\chi|\le4\log y.
$$

> さらに $\chi$ は次の領域に零点を持たない。

$$
\operatorname{Re}s>1-1/400,\qquad
|\operatorname{Im}s|\le 8M_0 e^{Y^{\epsilon/5}+jY^{\epsilon/5}(\log Y)^2}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

候補を一つの既約剰余類に制限しても、法が候補の大きさに対して十分小さければ、ほとんどの平方自由整数について Legendre 記号の和は小さくなります。例外は高々一つです。これを使って打切り和の二乗平均を評価し、区間全体での悪い候補を除きます。最後に残った候補から零点のあるものを除けば、無限和の残りも小さくなります。

<!-- proof-start -->
### 証明

$\tau=\epsilon/2$、$Z=Y^{400J}$、$z=Y^{\epsilon/5}$、$z'=z(\log Y)^2$ とします。法 $l_0$ は8の倍数、$(a_0,l_0)=1$ とし

$$
\mathcal P=\{p:\sqrt U<p\le U,\ p\text{ は素数},\ p\equiv a_0\pmod{l_0}\}.
$$

以下の範囲を仮定します。

$$
\tfrac14(\log Y)^2\log l_0\le\log U,\qquad
Y^{\epsilon/6}\le\log U\le Y^{\epsilon/4}.
$$

さらに $l_0$ の素因数は $Y^{1/4}$ 以下か $Z^2$ より大きいものに限ります。

**候補数と文字の相殺。** Q2 を $\sqrt U$ 以上で適用し、部分和公式により法 $l$ の既約剰余類 $b$ での候補数を求めると

$$
\pi^*(U;l,b)=I_b(1+O(k_*)),\qquad
I_b=\frac1{\varphi(l)}\int_{\sqrt U}^{U}
\frac{1-\chi_1(b)v^{\beta_1-1}}{\log v}dv,
$$

$$
k_*\ll \exp(-c_3\log U/\log l)+\exp(-c_3\sqrt{\log U}).
$$

実際、対数重み付き和を $\Theta(v)$ とすると、候補数は
$$
\pi^*(U;l,b)=\frac{\Theta(U)}{\log U}
-\frac{\Theta(\sqrt U)}{\log\sqrt U}
+\int_{\sqrt U}^U\frac{\Theta(v)}{v(\log v)^2}dv.
$$

$\Theta=A_b$ の部分を部分積分すれば $I_b$ になり、残りは $O(k_* A_b(U)/\log U)$ です。十分大きな $v$ では $A_b(v)>0$ で単調増加なので、端点と積分の誤差をこの上界で抑えられます。

$$
A_b'(v)=\frac{1-\chi_1(b)v^{\beta_1-1}}{\varphi(l)}.
$$

これは $\chi_1(b)=1$ の場合に単調増加し、それ以外は $1/\varphi(l)$ 以上 $2/\varphi(l)$ 以下です。$\chi_1(b)=1$（例外項を主項から引く場合）には、$h=1-\beta_1>0$ とおくと

$$
A_b(U)=\frac{U-U^{\beta_1}/\beta_1}{\varphi(l)}
\le\frac{U-U^{\beta_1}}{\varphi(l)}
=U A_b'(U).
$$

また $\log(U/2)\ge\frac12\log U$ より、$1-e^{-v}$ の凹性を用いて

$$
1-e^{-h\log(U/2)}\ge(1-e^{-h\log U})/2.
$$

従って $[U/2,U]$ では $A_b'(v)\ge A_b'(U)/2$、ゆえに

$$
I_b\ge U A_b'(U)/(4\log U).
$$

$\chi_1(b)=-1$ または例外がない場合も

$$
A_b(U)\ll U/\varphi(l),\qquad I_b\gg U/(\varphi(l)\log U)
$$

から同じ比較が従います。従って $A_b(U)\ll\log U\, I_b$ であり、[絶対誤差・相対誤差](../../../計算系/NA/NA1/index.md#def-na1-absolute-relative-error) のうち相対誤差、すなわち $|\pi^*-I_b|/I_b=O(k_*)$ の式を得ます。

例外実零点について Q1 の下界 $1-\beta_1\gg1/l_0$ を使うと、$l=l_0$ で $v\in[U/2,U]$ のとき $1-v^{\beta_1-1}\gg1/l_0$ です。ゆえに

$$
|\mathcal P|\gg \frac{U}{l_0^2\log U}\ge U^{9/10}
$$

が十分大な $Y$ で成立します。最後は $\log l_0/\log U\le4/(\log Y)^2$ によります。

次に奇平方自由整数 $1<s\le Z^2$、$(s,l_0)=1$ を固定します。平方自由とは素因数の指数がすべて1以下であることです。$(p/s)$ は [Jacobi 記号](../../NT/NT3/index.md#def-nt3-jacobi)（各素因数に対する Legendre 記号の積）とします。法 $l=l_0s$ に細分化して上の候補数公式を適用します。この範囲では $\log l\le\log l_0+800J\log Y$ なので $\log U/\log l\gg(\log Y)^2$、特に $\sqrt U\ge l^{12}$。任意の固定 $K>0$ に対して $k_*\ll_K Y^{-K-2}$ です。

中国剰余定理で $b\equiv a_0\pmod{l_0}$ の各類の $s$ 成分が独立に走るので、$\sum_b(b/s)=0$。例外項も $\sum_b(b/s)\chi_1(b)=0$ なら消えます。これが非零なのは、$\chi_1$ の $s$ 成分が二次文字 $(\cdot/s)$ と一致する場合だけです（有限群の[指標の直交関係](../../ANT/ANT3/index.md#thm-ant3-orthogonality)）。この場合 $\sum_b\chi_1(b)=0$ なので、候補数の主項全体では例外項が消えます。

例外がさらに $\beta_1>1-c_1/(3\log(l_0 Z^2))$ を満たす $s$ は高々一つです。もし二つ $s_1,s_2$ があれば、共通の法 $l_0s_1s_2$ に誘導すると $\log(3l_0s_1s_2)\le3\log(l_0Z^2)$ なので Q1 の同一例外でなければなりません。$l_0$ に互いに素な平方自由数に付く二次文字は、各奇素数成分における非自明性で区別されるため $s_1=s_2$ です。

この一つを $s_*$ とします。それ以外では例外項が残っても $v\ge\sqrt U$ で

$$
v^{\beta_1-1}\le
e^{-c_1\log U/(6\log(l_0 Z^2))}\ll_K Y^{-K-2}.
$$

相対誤差を全ての類にわたり合計すると $O(k_*\sum_b I_b)=O(k_*|\mathcal P|)$。従って $s\ne s_*$ では

$$
\left|\sum_{p\in\mathcal P}(p/s)\right|
\ll_K Y^{-K}|\mathcal P|.
$$

**打切り和の二乗平均。** 任意の $|\kappa(r)|\le1$ に対し

$$
W(y,p)=\sum_{r\le Z}c_r(y)\kappa(r)(r/p),
\qquad c_r(y)=\Lambda(r)\min(1,y/r)
$$

とします。$p>\sqrt U>Z^2$ なので $rr'$ は $p$ と互いに素です。平方を展開すると

$$
\sum_{p\in\mathcal P}|W(y,p)|^2
\le\sum_{r,r'\le Z}c_r(y)c_{r'}(y)
\left|\sum_{p\in\mathcal P}(rr'/p)\right|.
$$

[平方剰余の相互法則](../../NT/NT3/index.md#thm-nt3-quadratic-reciprocity)を適用すると内側は符号を除いて先の $(p/s)$ の和です。ここで $s$ は $rr'$ の奇数指数の素因数のうち $l_0$ を割らない奇素数の積です。符号および $2,l_0$ の素因数から来る値は固定剰余類上で一定です。

ここで以降の粗い和の評価を確認します。[Chebyshev 型の上界](../../NT/NT8/index.md#thm-nt8-chebyshev-upper) と [素数冪の余剰寄与](../../NT/NT8/index.md#lem-nt8-prime-powers-error) を加えると

$$
\sum_{r\le v}\Lambda(r)=\psi_1(v)
\le 5v\log2+\sqrt v\log v\lfloor\log_2v\rfloor=O(v)
$$

です。最後は $(\log v)^2/\sqrt v$ が有界であることによります。部分和公式で

$$
\sum_{r\le v}\frac{\Lambda(r)}r
=\frac{\psi_1(v)}v+\int_1^v\frac{\psi_1(u)}{u^2}du
=O(1+\log v)
$$

も得られます。この二つを本講の粗い上界として使います。

各素数 $h$ について $\sigma_h=\sum_{h^e\le Z}c_{h^e}(y)$ と書きます。$h\le y$ なら $h^e\le y$ の寄与は $\log y$ 以下、残りは等比級数から $2\log h$ 以下。$h>y$ なら $\sigma_h\le2y\log h/h$。従って

$$
\sum_h\sigma_h^2\ll y\log y.
$$

詳細には $h\le y$ では $\sigma_h\le3\log y$ と [Chebyshev型の素数個数上界](../../NT/NT8/index.md#thm-nt8-chebyshev-two-sided) を用います。$h>y$ では $2^a y<h\le2^{a+1}y$ に分け、上界は $O(y\,2^{-a}\log(2^{a+1}y))$ となり、$a\ge0$ で和を取れます。

$h^e$ のうち $e$ が偶数、または $h\mid l_0$ の寄与の総和を $D_0$ とします。偶数冪は $h^{2a}=v^2$、$\Lambda(v)=\log h$ として $\sum_v\Lambda(v)\min(1,y/v^2)\ll\sqrt y$（$\sqrt y$ 以下とそれより上の二進区間に分けて Chebyshev 上界を適用）。$l_0$ を割る $h\le Z$ は高々 $Y^{1/4}$ 個で、その各寄与は $3\log y$ 以下なので $D_0\ll\sqrt y$ です。

$s=1$ の組は同一素数の冪か、双方が $D_0$ に属します。従って寄与は $|\mathcal P|(\sum_h\sigma_h^2+D_0^2)\ll|\mathcal P|y\log y$。$s=s_*$ の組は $s_*$ が一つの素数または異なる二素数の積の場合だけで、寄与は $O(|\mathcal P|((\log y)^2+D_0\log y))$ です。その他の組では $\sum c_r(y)\ll y\log Z$ なので、$K=J+2$ とすれば

$$
Y^{-K}|\mathcal P|(y\log Z)^2\ll |\mathcal P|y.
$$

以上から、$Y\le y\le Y^J$ で一様に

$$
\sum_{p\in\mathcal P}|W(y,p)|^2\ll y\log y\,|\mathcal P|.
$$

**区間全体で良い素数を残す。** 素数 $p$ と打切り $Z$ を固定し、実変数 $y$ を動かします。$W$ は連続区分線形関数なので絶対連続です。各項の $\min(1,y/r)$ は $y<r$ で傾き $1/r$、$y>r$ で傾き0となります。整数端点を除いて

$$
W'(y,p)=\frac{\partial W}{\partial y}(y,p)
=\sum_{y<r\le Z}\frac{\Lambda(r)\kappa(r)(r/p)}r.
$$

$yW'$ に上の二乗平均を適用できます（係数を $r>y$ に制限するだけ）ので $\sum_p|W'(y,p)|^2\ll |\mathcal P|\log y/y$。

区間 $I=[V,\min(2V,Y^J)]$ を取り、積分した導関数に Cauchy–Schwarz を使えば

$$
\max_{y\in I}|W(y,p)|^2
\le 2|W(V,p)|^2+2V\int_I|W'(v,p)|^2dv.
$$

$p$ について合計すると $O(V\log V|\mathcal P|)$。従って $I$ のどこかで $|W(y,p)|>y^{1/2+\tau}/2$ となる素数の個数は $O(V^{-2\tau}\log V|\mathcal P|)$。$V=2^aY$ を走らせ、$\log V\ll_\tau V^\tau$ を使って幾何級数を取ると、全区間で失敗する素数の割合は $O_\tau(Y^{-\tau})$ です。

**無限和の残り。** 導手が $Q$ 以下で Q3 の長方形が零点不存在の原始非自明文字について

$$
T_\chi(w)=-c_\chi-\sum_{r\le w}\frac{\Lambda(r)\chi(r)}r
$$

とします。$h=\nu w$、$0<\nu\le1$、$w\ge2$ に対し有限和の差を計算すると

$$
G_\chi(w+h)-G_\chi(w)=-h T_\chi(w)+
\sum_{w<r\le w+h}\Lambda(r)\chi(r)((w+h)/r-1).
$$

後者の絶対値は $(h+1)h\log(2w)/w$ 以下です。一方、[一次平滑化の反転核](../../ANT/ANT7/index.md#lem-ant7-perron-kernel) を文字付き級数に適用します。[RHP2の逆数重み付きPerron反転の証明](../RHP2/index.md#prop-rhp2-perron) と同じく、実部2の縦線では絶対収束するので和と積分を交換できます。積分変数を $u=s-1$ とすると

$$
\begin{aligned}
\frac1{2\pi i}\int_{2-i\infty}^{2+i\infty}
\frac{(y/r)^s}{s(s-1)}\,ds
&=\frac{y/r}{2\pi i}
\int_{1-i\infty}^{1+i\infty}
\frac{(y/r)^u}{u(u+1)}\,du\\
&=(y/r)\max(1-r/y,0)\\
&=\max(y/r-1,0).
\end{aligned}
$$

従って

$$
G_\chi(y)-yc_\chi=\frac1{2\pi i}\int_{2-i\infty}^{2+i\infty}
-\frac{L'}{L}(s,\chi)\frac{y^s}{s(s-1)}ds.
$$

高さ $Q/2$ までを $\sigma_1=1-1/400+\omega$ へ移します（$Q\ge4$、$0<\omega\le1/800$）。$s=1$ の留数は $-yc_\chi$ なので左辺の補正と相殺します。実際、$L(1,\chi)\ne0$ で $y^s/s$ は $s=1$ で正則ですから、積分核に $s-1$ を掛けて $s=1$ を代入すると $-yL'(1,\chi)/L(1,\chi)=-yc_\chi$ です。新縦線上で
$(w+h)^s-w^s=w^s\int_0^\nu s(1+u)^{s-1}du$
を用いると、絶対値は $O(\nu |s|w^{\sigma_1})$。Q4 と $1/|s-1|$ の高さ方向積分 $O_\omega(\log Q)$ から差の縦線部分は $O_\omega(\nu w^{\sigma_1}(\log Q)^2)$。横線は $|s(s-1)|\gg Q^2$、長さ $O(1)$、$|y^s|\ll w^2$、残した縦線は絶対収束域の対数微分の上界と $\int_{Q/2}^\infty t^{-2}dt=2/Q$ を使い、合わせて $O_\omega(w^2\log Q/Q)$。差商を $h$ で割れば

$$
|T_\chi(w)|\ll_\omega
(\log Q)^2 w^{-1/400+\omega}
+\frac{w\log Q}{\nu Q}
+\frac{(\nu w+1)\log(2w)}w .
$$

$Y^{\epsilon/6}\le\log Q\le Y^{\epsilon/4}$ の場合、$w=Z=Y^{400J}$、$\nu=Y^{-2J}$、$\omega=\epsilon/(1600J)$ と置きます。第一項に $Y^J$ を掛けると、$400J\omega=\epsilon/4$ なので

$$
Y^J(\log Q)^2 Z^{-1/400+\omega}
\le Y^{J+\epsilon/2-J+\epsilon/4}
=Y^{3\epsilon/4}.
$$

この項は $O(Y^{3\epsilon/4})$、第二項は指数的に小さく、第三項は $O(Y^{-J}\log Y)$。従って十分大な $Y$ で $Y^J|T_\chi(Z)|\le Y^\epsilon$。

また $\log Q\le3z'$ なら、$w=(\log Q)^{1000}$、$\nu=(\log Q)^{-5}$、$\omega=1/4000$ で第一項は $(\log Q)^{-1/4}$、第二・第三項も有界です。

よって $|T_\chi(w)|\ll1$。

Chebyshev 上界と部分和から $\sum_{r\le w}\Lambda(r)/r\ll\log w$ ですが、係数1が必要なのでここだけ固定の法1に対する古典的素数定理の誤差付き形 $\sum_{r\le w}\Lambda(r)/r=\log w+O(1)$ を使います（Q2 を法2で適用して2の冪を足しても従います）。

具体的には Q2 と[素数冪の余剰寄与](../../NT/NT8/index.md#lem-nt8-prime-powers-error)から、ある $c>0$ について

$$
\psi_1(v)=v+O\bigl(v e^{-c\sqrt{\log v}}\bigr)
$$

となります。部分和公式にこの式を代入すれば、主項の積分は $\int_1^w du/u=\log w$、誤差の積分は $u=e^t$ により $\int_0^\infty e^{-c\sqrt t}dt<\infty$ で抑えられます。従って係数1の評価が得られます。すると

$$
|c_\chi|\le1000\log\log Q+O(1)
\le200\epsilon\log Y+2000\log\log Y+O(1).
$$

$200\epsilon<50/13<4$ なので $|c_\chi|\le4\log Y$ です。

**二段階の選択。** 導手が $F\le\sqrt U$ 以下の原始文字の有限集合 $\Xi$ を考え、その個数は $Y$ に依存しないとします。$\log(FU)\le Y^{\epsilon/4}$ を仮定します。$p\in\mathcal P$ なら $p>F$ で $\chi=\xi\chi_p$ は原始非自明、導手は $FU$ 以下です。積文字から新たな素数 $p>F$ は一意に分かるので、Q3 による失敗素数の個数は $O((FU)^{1/4})=O(U^{3/8})=o(|\mathcal P|)$。二乗平均で $\kappa=\xi$ を各 $\xi\in\Xi$ に取ったときの失敗も、集合の個数が有界なので $o(|\mathcal P|)$ です。両方を除いた素数について、$y\le Z$ で

$$
G_{\xi\chi_p}(y)=-W(y,p)-yT_{\xi\chi_p}(Z).
$$

実際、$-W=-\sum_{r\le y}\Lambda(r)\chi(r)-y\sum_{y<r\le Z}\Lambda(r)\chi(r)/r$ であり、$-yT=yc_\chi+y\sum_{r\le Z}\Lambda(r)\chi(r)/r$ を加えると $G_\chi(y)$ になります。従って

$$
|G_\chi(y)|\le\tfrac12y^{1/2+\tau}+Y^\epsilon
\le y^{1/2+\tau}.
$$

ここで $\epsilon<1/52$ と $y\ge Y$ を使いました。

まず $l_0=8,\ a_0=3,\ U=e^z,\ F=8M_0$、$\Xi$ は導手が $8M_0$ を割る原始文字全体として $q$ を選びます。次に

$$
l_0=16q\prod_{3\le p\le z,\ p\text{ 素数}}p,\qquad U=e^{z'},\qquad F=8M_0e^z
$$

とし、中国剰余定理で $a_0\equiv7\pmod{16}$、$a_0\equiv-1$ を他の素因数に対して課します。$q>z$ なので互いに素な法の組です。$\Xi$ は先の各 $\xi$ と $\xi\chi_q$ の集合です。

Q2 を法2に適用し、素数2の寄与を加えると $\sum_{p\le z}\log p\le2z$ となるので、十分大な $Y$ で $\log l_0\le4z$ となります。従って

$$
\log U\ge(\log Y)^2\log l_0/4.
$$

小素因数と大素因数、および導手の条件は

$$
z<Y^{1/4},\quad q>Z^2,\quad F\le\sqrt U,\quad
\log(FU)\le Y^{\epsilon/4}
$$

です。よって同じ議論で $d$ を選べます。各文字の箱の高さは一回目が $8M_0e^z$、二回目が $8M_0e^{z+z'}$ であり、定数項の評価に必要な $\log Q\le3z'$ も成り立ちます。二素数は十分大きいので $M_0$ を割らず、所要の全条件が従います。
<!-- proof-end -->

例えば $M_0=1$ で $\xi=1$ を選ぶと、三つの文字 $\chi_q,\chi_d,\eta$ が同時に短いスケールで小さいという (B) を得ます。ここで導手の対数が $Y$ の正の冪であり、$y$ の対数よりずっと大きいことに注意します。固定した文字に対する全域上界ではありません。

## 3. 大きなスケールの補助評価 (C)

(B) は $y$ が $Y$ の冪程度の区間で働きます。一方、算術的構成から現れる多くの和は $y\ge e^{x^{\epsilon/3}}/3$ というずっと遠い位置を見ています。この位置では古典的零点不存在領域の幅だけでも十分な誤差減衰を得られます。ただし例外実零点が残っていてはいけません。

### 引用する古典的入力

Rubinstein v2 §III.2 の Z1–Z3 を使います。以下の零点は臨界帯内にあり、重複度を数えます。$\chi$ は導手 $N$ の原始文字（$N=1$ も含む）です。

- Z1：$\rho=\beta+it$ に対し $\beta>1-c_4/\log(N(|t|+2))$ で零点があるなら実非主文字の実零点に限る。
- Z2：$|\operatorname{Im}\rho-t|\le1$ にある零点の個数は $O(\log(N(|t|+2)))$。
- Z3：$2\le T\le u$ で次の打切り明示公式が成立する。

$$
\begin{aligned}
\psi_\chi(u)-\delta_\chi u
&=-\sum_{|\operatorname{Im}\rho|<T}\frac{u^\rho}{\rho}\\
&\quad+O\left(\frac{u\log^2(NuT)}T+\log(Nu)+
\sum_{|\operatorname{Im}\rho|<1}\frac1{|\rho|}\right).
\end{aligned}
$$

Z1–Z3 は Montgomery–Vaughan, Multiplicative Number Theory I, Theorems 11.3, 10.17, 12.5, 12.10 および Corollary 12.11 後の議論から v2 が引用した形です。明示公式とは素数冪の和を零点の寄与に分解する等式です。$\psi_\chi$ と $\delta_\chi$ は第1節の定義（それぞれ文字付き素数冪和と法1の指示関数）を用います。Q1–Q4 と同じく、ここではこれらを外部の古典定理として使用します。

<a id="thm-rhp4-estimate-c"></a>

<!-- formal-statement-start -->
> **定理（大きなスケールの一様余項評価 C）**
>
> $B_0\ge1$、$0<\epsilon<1/52$、$\kappa>0$ を固定する。十分大な $x$ に対し、異なる奇素数 $q,d$、$qd$ と互いに素な正整数 $N_0$ があり、$8\mid N_0$、$N_0$ の奇数部分は $B_0$ 以下とする。さらに

$$
\log(N_0qd)\le2x^{\epsilon/5}(\log x)^2.
$$

> 導手が $N_0qd$ を割り、かつ $q$ または $d$ を含む実原始非自明文字は実区間 $(1-1/400,1)$ に零点を持たないと仮定する。このとき導手が $N_0qd$ を割る全原始文字 $\chi$ に対し

$$
|G_\chi(y)|\le y\exp(-\kappa x^{\epsilon/8})
\quad\left(y\ge\tfrac13\exp(x^{\epsilon/3})\right).
$$
<!-- formal-statement-end -->

### 証明の見取り図

すべての文字に共通の実零点の排除幅を得てから、明示公式の高さを $\exp(\sqrt{\log u})$ と選びます。導手の大きさに対する零点不存在領域の幅と、打切り誤差の両方を確保し、最後に尾積分に戻します。

<!-- proof-start -->
### 証明

導手が $N_0$ を割る実原始文字の導手は $8B_0$ 以下です。理由は、奇素数 $p$ で $p^2\mid N$ なら $1+(N/p)t$ は平方剰余（$2$ が $p$ と互いに素なので $2a\equiv t\pmod p$ として $(1+(N/p)a)^2$ を取る）であり、実文字はこの核で自明なので法 $N/p$ へ降ります。$16\mid N$ なら $(1+(N/4)t)^2\equiv1+(N/2)t\pmod N$ であり、同様に法 $N/2$ へ降ります。どちらも原始性に反します。よって奇数部分は平方自由、2部分は8以下です。

固定された有限個の実非主文字は [境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary) により $1$ で非零なので、共通の $c_0>0$ について実区間 $(1-c_0,1)$ で非零です。仮定の $1/400$ と小さい方を取り、$q,d$ を含む場合も同じ $c_0$ を使用できます。

$\lambda=\max(1,\log N)$ と置きます。Z1 と実零点排除を合わせ、ある $c>0$ についてすべての臨界帯内の零点に

$$
1-\beta\ge\frac{c}{\lambda+\log(|t|+3)}
$$

を得ます。実際、これより右に零点があれば Z1 により実非主文字の実零点ですが、右辺の幅は $c_0$ 以下に選んであるので矛盾します。

関数等式による [零点の反射](../RHP1/index.md#thm-rhp1-primitive-zero-classification)（法1では[ζの零点の対称性](../../ANT/ANT7/index.md#thm-ant7-zero-symmetry)）を反対側に適用すると、$|t|\le2$ なら

$$
\beta\gg1/\lambda,\qquad 1/|\rho|\ll\lambda.
$$

Z2 によりこの範囲は $O(\lambda)$ 個なので、低い零点の逆数和は $O(\lambda^2)$ です。

$j\le |t|<j+1$、$j\ge2$ では $1/|\rho|\le1/j$、零点個数は $O(\lambda+\log(j+3))$ です。これを $j\le T$ まで足して、調和級数と積分比較により

$$
\sum_{|\operatorname{Im}\rho|<T}\frac1{|\rho|}
\ll (\lambda+\log(T+2))^2.
$$

$u\ge e$、$v=\log u$、$T=e^{\sqrt v}$ とします。$2<T\le u$ です。$|t|<T$ なら $\log(|t|+3)\le\sqrt v+2$ なので

$$
|u^\rho|=u e^{-v(1-\beta)}
\le u\exp\left(-\frac{c'v}{\lambda+\sqrt v}\right).
$$

$c'>0$ は十分小さく選びます。Z3 の零点和はこの上界と逆数和の積です。打切り誤差の $1/T=e^{-\sqrt v}$ も $c'\le1$ なら同じ指数以下であり、$\log(NuT)\ll v+\lambda$。残る対数項と低い零点逆数和も $u e^{-c'v/(\lambda+\sqrt v)}\ge1$ により吸収できます。以上より

$$
|\psi_\chi(u)-\delta_\chi u|
\ll u(v+\lambda)^2\exp\left(-\frac{c'v}{\lambda+\sqrt v}\right).
$$

特に固定した導手なら右辺を $u^2$ で割って無限積分できるので、第1節の積分表示が成立します。任意の固定文字でも境界非零性から文字ごとの $c_0$ を取れば同じ収束の論証が成立します。

今 $y\ge e^{x^{\epsilon/3}}/3$、$V=\log y$ とします。$v\ge V$ で $v\ge x^{\epsilon/3}/2$、かつ十分大な $x$ では

$$
\lambda\le 3x^{\epsilon/5}(\log x)^2\le v^{61/100}.
$$

最後は $61/300-1/5=1/300>0$ によります。$\sqrt v\le v^{61/100}$、$\lambda\le v$ なので

$$
\frac{v}{\lambda+\sqrt v}\ge\tfrac12 v^{39/100},
\qquad(v+\lambda)^2\le4v^2.
$$

第1節の積分表示に代入します。$u=e^v$ は $v\ge V=\log y$ で単調増加し、$du=e^v\,dv=u\,dv$ なので、$\psi_\chi(u)-\delta_\chi u$ の評価に含まれる因子 $u$ と合わせて $u\cdot u^{-2}du=dv$ になります。従って

$$
\frac{|G_\chi(y)|}{y}
\ll\int_V^\infty v^2 e^{-(c'/2)v^{39/100}}dv.
$$

指数の半分を積分の外に出すと
$e^{-(c'/4)V^{39/100}}\int_0^\infty v^2e^{-(c'/4)v^{39/100}}dv$
で抑えられます。後者は変数 $w=v^{39/100}$ により有限です。$V^{39/100}\gg x^{13\epsilon/100}$、$13/100>1/8$ だから、任意の固定 $\kappa>0$ について十分大な $x$ で全定数を吸収し、結論を得ます。
<!-- proof-end -->

(B) で選んだ $q,d$ と $Y\le x\le Y^J$、2の冪 $N_0$ で $\log N_0=O_\epsilon(\log x)$ の場合、(C) の導手条件は成立します。実原始文字の2部分は導手8以下なので、$q,d$ を含む実原始文字は導手8を割る実文字と $\chi_q,\chi_d$ の積です。(B) の零点不存在箱の仮定に対応します。さらに $\log q+\log d\le x^{\epsilon/5}(1+(\log x)^2)$ なので、$N_0$ の対数も足して $2x^{\epsilon/5}(\log x)^2$ 以下となります。

## 4. 二つのスケールを一つの表に並べる

これから $\epsilon$ を固定し $x$ を十分大きく取ります。$n$ は $x^{2+8\epsilon}\le n\le2x^{2+8\epsilon}$ を満たす2の冪、$N_0=4n$ とします。この範囲に2の冪が一つ以上存在するのは、隣り合う2の冪の比が2だからです。

奇数の剰余類を符号 $\pm1$ で同一視した群 $H=(\mathbb Z/N_0\mathbb Z)^\times/\{1,-1\}$ を用います。

$(\mathbb Z/N_0\mathbb Z)^\times$ は[単数群](../../NT/NT2/index.md#def-nt2-unit-group)です。$N_0$ は2の冪なので奇数の剰余類がちょうど単数となり、符号同一視の後も乗法が定まります。

$N_0$ の単数群の位数は $2n$、$\{1,-1\}$ は位数2なので $|H|=n$ です。

奇数 $r$ の属する類を $[r]$ と表します。列は $H$ の元、行は $\chi_q(r)$ の値が $-1,1$ のどちらかで区別します。各素数冪には非負の係数があり、表の一つのセルへ寄与します。

<a id="def-rhp4-weight-table"></a>

<!-- formal-statement-start -->
> **定義（二次文字付き重み表）**
>
> $q,d$ は第1節の合同条件を満たす奇素数、$n\ge2$ は2の冪、$H=(\mathbb Z/4n\mathbb Z)^\times/\{1,-1\}$ とする。ラベル $t\in H$ に対し、奇素数 $p\ne q$ の冪 $r=p^h$、$h\ge1$ の行と列、および係数を

$$
v(r)=\frac{1+\chi_q(r)}2,\quad s(r)=t[r],\quad
c(r)=(1-\chi_d(r))\log p
$$

> とする。各セル $i=(v,s)\in\{0,1\}\times H$ に正実数 $w_i$ を割り当て、$a>0$ に対し

$$
P(a,w,t)=\sum_r c(r)(a/r-w_{(v(r),s(r))})_+,\qquad z_+=\max(z,0)
$$

> と定める。和は上記の奇素数冪全体について取る。
<!-- formal-statement-end -->

正の重みなので、各セルの和は $r<a/w_i$ で打ち切られ、全体も有限和です。

$q,d\equiv3\pmod4$ かつ $d\equiv-1\pmod q$ です。[平方剰余の相互法則](../../NT/NT3/index.md#thm-nt3-quadratic-reciprocity)と[平方剰余の第一補充法則](../../NT/NT3/index.md#thm-nt3-supplement-minus-one)を順に適用すると、

$$
\chi_d(q)=-\left(\frac{d}{q}\right)
=-\left(\frac{-1}{q}\right)=1.
$$

また $d\equiv7\pmod8$ です。[平方剰余の第二補充法則](../../NT/NT3/index.md#thm-nt3-supplement-two)から $\chi_d(2)=1$ を得ます。

従って除いた2と $q$ の冪は、実は係数が零です。$p=d$ は除かず、係数は全ての冪で $\log d$ になります。

<!-- definition-example-start: def-rhp4-weight-table -->
**定義の確認**。 $q=3,d=23,n=2,t=[1]$ とします。合同条件は

$$
23\equiv7\pmod{16},\qquad 3\mid24,\qquad 3\equiv3\pmod8
$$

です。法8の単数は $1,3,5,7$、符号で同一視すると $[1]=\{1,7\}$ と $[3]=\{3,5\}$ の二列です。

$p=5$ は法3で非平方、第1節の法23の非零平方一覧にもないので $\chi_3(5)=\chi_{23}(5)=-1$ です。

[Legendre 記号の乗法性](../../NT/NT3/index.md#prop-nt3-legendre-multiplicative)から両方の文字は $5^2$ で値1になります。また $\chi_3(23)=-1$、$\chi_{23}(23)=0$ です。

列は $t=[1]$ なので $5\equiv-3$、$25\equiv1$、$23\equiv-1$（法8）の同一視で判定します。

これらを定義の三つの式へ代入すると、各冪の行・列・係数は次の通りです。

| 冪 | 行 | 列 | 係数 |
| --- | --- | --- | --- |
| $5$ | 0 | $[3]$ | $2\log5$ |
| $5^2$ | 1 | $[1]$ | $0$ |
| $23$ | 0 | $[1]$ | $\log23$ |

すべてのセルに $w_i=2$ を割り当て $a=12$ とすると、$r<6$ だけが寄与し、除外した2,3を除けば $r=5$ のみです。従って

$$
P=2\log5(12/5-2)=(4/5)\log5.
$$

ここでは定義の条件を検査したのであって、後で課す算術的不等式のデータを構成したわけではありません。
<!-- definition-example-end -->

各セル $i=(v,s)$ の平滑化和を $S_i(y)=\sum_{r\in i}c(r)(y/r-1)_+$ と書くと、

$$
P(a,w,t)=\sum_i w_i S_i(a/w_i)
$$

です。以下 $a/w_i\ge1$ とします。$\widehat H$ を $H$ の指標（乗法を複素数の乗法へ写す準同型）全体とします。これは法 $4n$ の文字のうち $\xi(-1)=1$ のものと対応します。[指標の直交関係](../../ANT/ANT3/index.md#thm-ant3-orthogonality) を群 $H$ に適用すれば、列の指示関数は

$$
\mathbf1_{t[r]=s}
=\frac1n\sum_{\xi\in\widehat H}
\overline{\xi(t^{-1}s)}\xi([r]).
$$

奇数で $q$ を割らない素数冪 $r$ では $\chi_q(r)=\pm1$ なので、行の指示関数は $(1+(2v-1)\chi_q(r))/2$ です。これと列の指示関数、$c(r)/\Lambda(r)=1-\chi_d(r)$ を掛けて

$$
\frac{c(r)}{\Lambda(r)}\mathbf1_{(v(r),s(r))=i}
=\frac{(1+(2v-1)\chi_q(r))(1-\chi_d(r))}{2n}
\sum_{\xi\in\widehat H}\overline{\xi(t^{-1}s)}\xi([r]).
$$

ここでは $r$ が素数冪なので $\Lambda(r)>0$ です。右辺を展開すると $4n$ 個の文字の線形結合で係数の絶対値は各 $1/(2n)$。文字は法 $4n,q,d$ の積に属し、それぞれを誘導する原始文字で評価します。

指数0の成分は法1の文字として扱い、当該素数においても値1です。この拡張で $r=d^h$ にも同じ式が成り立ちます。

$r=2^h,q^h$ では、各項を原始化した後も $(1-\chi_d(r))=0$ が保たれるので右辺全体は零となります。従って例外素数の有限和を捨てる必要はありません。

この文字展開と[原始文字の中心化平滑和](#def-rhp4-centered-sum)から、各セルについて

$$
S_i(y)=\mu y\log y+C_i y+R_i(y),
\qquad \mu=\frac1{2n},
\qquad R_i(y)=\sum_\chi f_{i,\chi}G_\chi(y)
$$

となります。ここで $f_{i,\chi}$ は上の展開係数で $\sum_\chi|f_{i,\chi}|\le2$、$C_i$ は各文字の線形主項の係数の同じ線形結合です。自明文字は全成分自明の場合のみなので係数 $\mu$ です。全セルを合計すると $S_1-S_{\chi_d}$ に戻るため、文字の係数を足して

$$
\sum_i C_i=-1-\gamma+c_{\chi_d}.
$$

なお $S_1$ は法1の文字の和であって、行1の和ではありません。従って中心となる量を

$$
M(a,w)=a\left(\log a-1-\gamma+c_{\chi_d}
-\frac1{2n}\sum_i\log w_i\right)
$$

と置くと、$w_i S_i(a/w_i)$ の展開により厳密に

$$
P(a,w,t)-M(a,w)=\sum_i w_i R_i(a/w_i).
$$

特に中心の線形項 $C_i a$ は重みに依存しません。

## 5. 主不等式 (M) が与える上界

ここからは算術的構成の出力に課される仮定を明示します。Rubinstein v2 Part II §§4–5 の (M) と、同 §III.11 の供給条件を使います。構成の内部で現れる写像や格子については、ここではその存在を仮定し、後続講で調べます。

$x,\epsilon,n$ は前節の通り、$b=\exp(x^\epsilon)$。$T,T_2$ は $H$ の非空部分集合、$m,k$ は正整数、$\delta=|T_2|/n$ とします。密度とパラメータは

$$
\delta\ge x^{-\epsilon},\quad |T|/n\ge x^{-\epsilon/8}/2,
\qquad m=x^{1/2+O(\epsilon)},\quad k=x^{9/2+O(\epsilon)}
$$

を満たすものとします。指数の $O(\epsilon)$ は絶対定数を伴う両側評価を意味します。各 $t\in T$ について $a_t$ は正整数で $|a_t/b-x|\le1$。各 $u\in H$、$1\le j\le m$ に対して表の重み $w_{u,j}(v,s)>0$ を取ります。行1かつ列 $s\in uT_2$ のセルを選択セルとし、それらで

$$
b\le w_{u,j}(1,s)\le b+O(b/(nx^2))
$$

を仮定します。他のすべてのセルでは $a_t/w_{u,j}(v,s)\ge e^{x^{\epsilon/3}}/3$ とします。このため一つの表の中で二種類の打切り位置を扱えます。選択セルでは $a_t/w$ が $x$ の近傍になり、それ以外は桁違いに遠くなります。

$P_{u,t,j}=P(a_t,w_{u,j},t)$、$M_{u,t,j}=M(a_t,w_{u,j})$ とし、正の規格化定数を $D=|T|mb\delta/2$ とします（文献では $D$ に相当する量を $B$ と表記しますが、補助評価 B と区別します）。主不等式 (M) の入力は次です。

$$
\begin{aligned}
\frac1n\sum_{u\in H}\sum_{t\in T}\sum_{j=1}^m
(P_{u,t,j}-M_{u,t,j})&\le E,\\
0\le E/D&\le x^{C\epsilon}
\left(\frac{x}{m}+\frac{xm}{k}+m+\frac{k}{n^2}\right).
\end{aligned}
$$

$C$ は絶対定数です。ここに現れる四つの項は、算術側の整除性と大きさの比較から生じる損失の会計です。例えば v2 の式 (II.18) では $h=|T|,\ h_2=|T_2|=n\delta,\ a=xb$ と置き、$x^{(C_{\rm abs}+e_L+3)\epsilon}$ を外に出した括弧内が

$$
ha(1+m^2/k)+m\left(2nmb x^\epsilon+
\frac{h_2kb x^\epsilon}{n(nx^{-\epsilon})}\right)
$$

で抑えられています。各項を $D=hmb\delta/2$ で割れば順に

$$
\frac2\delta\left(\frac{x}{m}+\frac{xm}{k}\right),
\qquad\frac{4n}{h\delta}m x^\epsilon,
\qquad\frac{2n}{h}\frac{k}{n^2}x^{2\epsilon}.
$$

$h/n\ge x^{-\epsilon/8}/2$、$\delta\ge x^{-\epsilon}$ なので、それぞれの余分な係数は $x^{O(\epsilon)}$ です。これが (M) の二本目の式への規格化の計算です。第一の上界の証明はこの段階では仮定しています。

<a id="thm-rhp4-main-to-remainder"></a>

<!-- formal-statement-start -->
> **定理（主不等式から片側余項評価への還元）**
>
> 固定した $0<\epsilon<1/52$ と十分大な $x$ に対し、第4・5節の $q,d,n,T,T_2,a_t,w_{u,j},m,k$ が上記条件を満たすとする。同じ $q,d$ で $y=x$ における [B](#thm-rhp4-estimate-b) の三文字 $\chi_q,\chi_d,\eta$ の $G_\chi$ と $c_\chi$ の評価、同じ $q,d,N_0=4n$ で [C](#thm-rhp4-estimate-c) の評価、および (M) を仮定する。このとき

$$
\begin{aligned}
R_{q,d}(x)&\le E/D+O_\epsilon(1+\log x),\\
G(x)&\le C_\epsilon x^{1/2+C'\epsilon}
\end{aligned}
$$

> が成立する。第二式は片側上界であり、$|G(x)|$ の上界を主張しない。$C'$ は絶対定数である。
<!-- formal-statement-end -->

### 証明の見取り図

選択セルの列をすべての $u$ で平行移動すれば各列が同数だけ現れ、行1の全体に戻ります。選択セルの重みの微小な差と、他のセルの遠いスケールの寄与を別々に評価し、(M) を $D$ で割ります。

<!-- proof-start -->
### 証明

まず $a_t$ を固定し、選択セルの重みを仮にすべて $b$ にします。各列 $s$ が $uT_2$ に属するのは $s=uz$、$z\in T_2$ のときで、$u=sz^{-1}$ が一意に決まります。よって行1の各列が平均で $\delta$ 回分現れます。$r\ne2^h,q^h$ では行1の指示関数が $(1+\chi_q(r))/2$、除外した冪は係数0なので

$$
\frac1n\sum_u\sum_{i\text{ 選択}} bS_i(a_t/b)
=\frac{\delta b}{2}S_{q,d}(a_t/b).
$$

同じ等式は変数 $a_t/b$ を任意の $y\ge1$ に置き換えて成立し、文字展開の線形性により $y\log y$ と $y$ の主項を除く操作も両辺で同じです。従って

$$
\frac1n\sum_u\sum_{i\text{ 選択}} bR_i(a_t/b)
=\frac{\delta b}{2}R_{q,d}(a_t/b).
$$

次に、選択セルの実際の重み $w=b+\Delta$ に戻します。$0\le\Delta\ll b/(nx^2)$ です。正の部分関数 $z\mapsto z_+$ は $|z_+-z'_+|\le |z-z'|$ を満たし（双方非負なら等号、双方非正なら左辺0、異符号なら非負側の絶対値以下）、$w\ge b$ なので $r>a_t/b$ なら両方の値は0です。従って

$$
|wS_i(a_t/w)-bS_i(a_t/b)|
\le 2\Delta\sum_{r\le a_t/b}\Lambda(r)\ll x\Delta.
$$

最後は第2節で [Chebyshev型上界](../../NT/NT8/index.md#thm-nt8-chebyshev-upper) と[素数冪の余剰寄与](../../NT/NT8/index.md#lem-nt8-prime-powers-error)から導いた $\psi_1(v)=O(v)$ です。

セル主項では $a_t C_i$ が不変、対数項の差は $\mu a_t\log(w/b)\le \mu a_t\Delta/b\ll x\Delta$。

よって余項の差も $O(x\Delta)$ です。

各表の選択セルは $n\delta$ 個なので、その合計は $O(\delta b/x)$、全表で平均し $D$ で割れば $O(1/x)$ です。

非選択セルでは [大きなスケールの一様余項評価 C](#thm-rhp4-estimate-c) を $y=a_t/w$ に適用します。文字展開の係数絶対値和が2以下なので

$$
|wR_i(a_t/w)|\le 2a_t\exp(-\kappa x^{\epsilon/8}).
$$

各表高々 $2n$ 個、$a_t\le b(x+1)$ だから、全非選択セルの平均を $D$ で割った絶対値は

$$
O\left(\frac{n(x+1)}{\delta}e^{-\kappa x^{\epsilon/8}}\right)=o(1).
$$

$\epsilon$ は固定し、$n$ と $1/\delta$ が $x$ の冪で抑えられるためです。

最後に $|a_t/b-x|\le1$ を用います。$S_{q,d}$ の区分線形な各項の傾きの和は高々 $4\sum_{r\le x+1}\Lambda(r)/r=O(1+\log x)$。Chebyshev 上界から部分和公式でこの最後の評価を得ます。中心の $y\log y$ の導関数も $1+\log y$、線形項の係数は (B) の $|c_\chi|\le4\log x$ により $O(1+\log x)$。従って

$$
R_{q,d}(a_t/b)=R_{q,d}(x)+O(1+\log x).
$$

三つの差を足すと

$$
\frac1n\sum_{u,t,j}(P_{u,t,j}-M_{u,t,j})
=D R_{q,d}(x)+O_\epsilon(D(1+\log x)).
$$

これと (M) を合わせ、$D>0$ で割って第一の結論を得ます。

指数を会計します。$m=x^{1/2+O(\epsilon)}$、$k=x^{9/2+O(\epsilon)}$、$n=x^{2+8\epsilon+O(1/\log x)}$ なので

$$
\frac{x}{m}=x^{1/2+O(\epsilon)},\quad
\frac{xm}{k}=x^{-3+O(\epsilon)},\quad
m=x^{1/2+O(\epsilon)},\quad
\frac{k}{n^2}\ll x^{1/2+O(\epsilon)}.
$$

具体的に最後は $k\le x^{9/2+C_k\epsilon}$、$n\ge x^{2+8\epsilon}$ から $k/n^2\le x^{1/2+(C_k-16)\epsilon}$ です。従って (M) の上界は $x^{1/2+C'\epsilon}$ の定数倍で抑えられます。[二つの二次文字による素数冪余項](#def-rhp4-two-twist-remainder) の直後の恒等式を $G$ について解いて、[短いスケールの補助素数評価 B](#thm-rhp4-estimate-b) を使うと

$$
G(x)=R_{q,d}(x)-G_{\chi_q}(x)+G_{\chi_d}(x)+G_\eta(x)
\le R_{q,d}(x)+3x^{1/2+\epsilon/2}.
$$

$C'$ を必要に応じて大きくすれば結論です。ここでは一度も $R_{q,d}$ の下界を使っていません。
<!-- proof-end -->

$m$ の選び方には簡単な最適化が隠れています。$x/m+m\ge2\sqrt x$（$(m-\sqrt x)^2/m\ge0$）で等号は $m=\sqrt x$。従ってこの二項だけでも平方根のスケールが現れます。

## 6. 区間上の上界から RH へ

RHP3 では全十分大な実数における上界から零点を排除しました。本講では区間 $[Y,Y^{3/2}]$ が無限に遠くへ現れるだけなので、上界のない隙間があります。その隙間を積分核の集中で避けます。

<a id="thm-rhp4-interval-landau"></a>

<!-- formal-statement-start -->
> **定理（区間版の片側零点不存在判定）**
>
> $0<\theta<1$ とする。任意に大きな実数 $Y$ について、区間 $Y\le x\le Y^{3/2}$ の全ての点で $G(x)\le x^\theta$ が成立すると仮定する。このとき ζ は $\operatorname{Re}s>\theta$ に零点を持たない。
<!-- formal-statement-end -->

### 証明の見取り図

Mellin 変換を何度も微分すると、対数変数で山のある重みが得られます。微分回数を区間の位置に合わせれば上界のない領域の寄与が指数的に小さくなります。一方、零点が作る極は、極までの距離の逆数の冪に比例する Taylor 係数を生じます。上界と比較して矛盾させます。

<!-- proof-start -->
### 証明

$\operatorname{Re}s>1$ で

$$
F(s)=\int_1^\infty G(x)x^{-s-1}dx.
$$

[原始文字の中心化平滑和](#def-rhp4-centered-sum) の定義に戻り、[RHP2のMellin表示](../RHP2/index.md#thm-rhp2-mellin) と同じ積分計算を項別に行います。$\int_r^\infty(x/r-1)x^{-s-1}dx=r^{-s}/(s(s-1))$ であり、絶対収束域では $\sum_r\Lambda(r)r^{-\operatorname{Re}s}$ が収束します。$\int_1^\infty x^{-s}\log x\,dx=1/(s-1)^2$ なので

$$
F(s)=-\frac{\zeta'(s)}{s(s-1)\zeta(s)}
-\frac1{(s-1)^2}+\frac{1+\gamma}{s-1}.
$$

$s=1$ では、第1節の Laurent 展開に $h=s-1$ を代入し、$1/s=1-h+O(h^2)$ と展開すると

$$
-\frac{\zeta'(s)}{s(s-1)\zeta(s)}
=\frac1{h^2}-\frac{1+\gamma}{h}+O(1).
$$

従って $F$ の二重極と単純極は相殺します。他の正の半平面の極はζの零点 $\rho$ に由来します。局所的に $\zeta(s)=(s-\rho)^\ell h(s)$（$h$ は正則、$h(\rho)\ne0$）と書けるので、[対数微分の留数](../../../解析系/CA/CA4/index.md#lem-ca4-log-derivative-residue) の計算と同じく

$$
\frac{\zeta'(s)}{\zeta(s)}
=\frac{\ell}{s-\rho}+\frac{h'(s)}{h(s)}.
$$

$\rho\ne0,1$ なので単純極となり、零点位数 $\ell\ge1$ に対して留数は

$$
-\ell/(\rho(\rho-1))\ne0
$$

です。実数 $0<s<1$ では、交代級数

$$
\sum_{r\ge1}(-1)^{r-1}r^{-s}=(1-2^{1-s})\zeta(s)
$$

の左辺が正（隣り合う項の差が正）です。等式は絶対収束域で偶数項を分け、[交代Dirichlet級数の正則性](../../../解析系/CA/CA12/index.md#prop-ca12-eta-holomorphic)を用いて得ます。係数 $1-2^{1-s}$ は負なので ζ は負です。

従ってこれらの極は非実点です。$\operatorname{Re}s\ge1$ の非零性は [RHP1の境界非零性](../RHP1/index.md#thm-rhp1-dirichlet-boundary) と [Euler積](../../../解析系/CA/CA12/index.md#thm-ca12-euler-product) に従います。

$u=\log x$、$g(u)=G(e^u)$ とします。粗い評価 $|g(u)|\ll e^{2u}$ が成り立ちます。実際、Chebyshev 上界と部分和により $|G(x)|\ll x(1+\log x)$ です。実数 $\sigma>2$ と非負整数 $j$ に対し、$F^{(j)}$ は複素変数 $s$ での $j$ 階微分（$j=0$ は $F$ 自身）です。$x=e^u$ の置換では $dx=e^u du$ なので $x^{-s-1}dx=e^{-su}du$。さらに $s$ で微分するたびに $e^{-su}$ から $-u$ が一つ出ることを使うと

$$
A_j(\sigma+it)=\frac{(-1)^j F^{(j)}(\sigma+it)}{j!}
=\int_0^\infty g(u)e^{-itu}\frac{u^j e^{-\sigma u}}{j!}du.
$$

微分と積分の交換は近傍の実部が2より大きいことから、$u^j e^{-c u}$ の可積分性で正当化できます。$g$ は実なので $|g|+g=2\max(g,0)$。従って全実数 $t$ について

$$
|A_j(\sigma+it)|+A_j(\sigma)
\le 2\int_0^\infty\max(g(u),0)\frac{u^j e^{-\sigma u}}{j!}du.
$$

上界のある区間に $U=\log Y$ を対応させます。$g(u)\le e^{\theta u}$ が $U\le u\le3U/2$ で成立します。ここで $a=\sigma-2$、$j=\lfloor5aU/4\rfloor$ とします。区間内の積分は全正半直線の積分で抑えて $(\sigma-\theta)^{-j-1}$ 以下です。

区間外では $|g(u)|\ll e^{2u}$ を使います。重み $a^{j+1}u^je^{-au}/j!$ を確率密度と見れば、その積分は1です。この密度の変数を $W$ とし、$0<r<1$ なら

$$
\Pr(aW\le r(j+1))\le (re^{1-r})^{j+1}.
$$

実際、$t=1/r-1>0$ として指数関数に Markov の不等式を適用し、$\mathbb E[e^{-taW}]=(1+t)^{-j-1}$ を積分して得れば右辺となります。$r>1$ の場合も $t=1-1/r\in(0,1)$、$\mathbb E[e^{taW}]=(1-t)^{-j-1}$ を用いれば $\Pr(aW\ge r(j+1))\le(re^{1-r})^{j+1}$ です。$aU/(j+1)\to4/5$、$3aU/(2(j+1))\to6/5$ なので、十分大な $U$ で区間外の確率は $2e^{-c(j+1)}$ 以下です。例えば $r=0.85,1.15$ を用いて $c=\min(r-1-\log r)>0$ を取れます。

従って区間外の積分は $O(e^{-cj}(\sigma-2)^{-j-1})$。$\sigma$ を十分大きく固定して $(\sigma-\theta)/(\sigma-2)<e^c$ とすれば、区間内外を合わせて、選んだ $U$ に対応する $j\to\infty$ の列に沿い

$$
|A_j(\sigma+it)|+A_j(\sigma)\ll(\sigma-\theta)^{-j}
$$

が全 $t$ で成立します。

ここで $\operatorname{Re}\rho>\theta$ の極が存在すると仮定します。$R$ を $\sigma-\theta$ と実中心 $\sigma$ から最も近い極までの距離の小さい方とします。円板半径 $R$ 未満は正の半平面内にあり、実中心に極はありません。もし $R=\sigma-\theta$ なら仮定の極の実部は $\theta$ より大きく、その虚部まで中心を垂直に移せば距離は $R$ 未満です。もし $R<\sigma-\theta$ なら距離 $R$ の極は非実なので、その虚部まで移せばやはり距離は $R$ より短くなります。

従って $z=\sigma+it$ を、距離 $d_*<R$ に唯一の最も近い極 $\rho_*$ があるように選べます。これは、近傍の有界閉円板にある極は有限個であり、二つの異なる極からの距離が等しくなるのは実部 $\sigma$ の垂直線上で高々一点（全ての極は $\operatorname{Re}s<1<\sigma$）だからです。$d_*<r_*<R$ として他の極が半径 $r_*$ の閉円板にないように選びます。

留数を $c_*\ne0$ とすると、$F(s)-c_* /(s-\rho_*)$ は $z$ を中心とする半径 $r_*$ の閉円板の近傍で正則です。Cauchy の積分公式の係数評価から

$$
A_j(z)=c_*(z-\rho_*)^{-j-1}+O(r_*^{-j}).
$$

また実中心の半径 $r_*$ の円板には極がないため $|A_j(\sigma)|=O(r_*^{-j})$。従って

$$
|A_j(z)|+A_j(\sigma)
\ge |c_*|d_*^{-j-1}-O(r_*^{-j}).
$$

$d_*<r_*<\sigma-\theta$ なので、両辺を $d_*^{-j-1}$ で割ると、右辺は正定数 $|c_*|$ に近づき、先の上界は0へ近づきます。矛盾です。従って $\operatorname{Re}\rho>\theta$ の零点はありません。
<!-- proof-end -->

### 条件付きの RH の結論

最後にスケールの供給条件を明示します。これは (M) の一つのスケールにおける証明とは別です。固定した十分小さな任意の $\epsilon>0$ について、任意に大きな $Z_0$ があり、**全ての** $x\in[Z_0,Z_0^{3/2}]$ に対して、第5節の (M) のデータが存在すると仮定します。

しかも各 $x$ で用いる同じ補助素数 $q,d$ は、ある $Y$ に対して

$$
x^{1/J}\le Y\le x
$$

を満たし（$J$ は $\epsilon$ のみに依存）、[B](#thm-rhp4-estimate-b) の条件を満たすものとします。$Y,q,d$ は $x$ ごとに変化してよく、$C,C'$ と上界の定数は $x$ に依存しないことが必要です。

この供給条件により [C](#thm-rhp4-estimate-c) の仮定も同じ $q,d$ で成立します。[主不等式から片側余項評価への還元](#thm-rhp4-main-to-remainder) によって全ての区間上で

$$
G(x)\le C_\epsilon x^{1/2+C'\epsilon}.
$$

任意の $\theta\in(1/2,1)$ を固定し、$1/2+C'\epsilon<\theta$ となるよう $\epsilon$ を先に選びます。次に $Z_0$ を十分大きく取って定数 $C_\epsilon$ を指数の差で吸収すると

$$
G(x)\le x^\theta\qquad (Z_0\le x\le Z_0^{3/2})
$$

となります。[区間版の片側零点不存在判定](#thm-rhp4-interval-landau) から ζ の零点は $\operatorname{Re}s>\theta$ にありません。

$\theta$ は任意なので実部 $1/2$ より右に非自明零点はなく、[ζ の零点の対称性](../../ANT/ANT7/index.md#thm-ant7-zero-symmetry)で RH が従います。

これは (M) と供給条件から RH への論証であって、(M) 自体と供給条件の証明ではありません。v2 では §III.11 の H0–H11 が一スケールの (M) の証明責務、H12 が区間全体での供給責務です。

一方、短縮Lean版では [MainInequality.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) の New.star_inequality はデータ D に対し

$$
D.m\cdot D.totalRemainder\le D.f\cdot D.a\cdot D.logB^5
$$

と主張します。[OneSidedBound.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean) の eventually_primeRemainder_le_rpow は法 $q_0$ が18480の正の倍数、素数 $d\equiv q_0/2-1\pmod{q_0}$ を固定して、全十分大な実数 $y$ で RHP2 の規格化に対応する余項を $y^{-1/2+\epsilon}$ 以下にします。こちらが RHP3 で学んだ判定へ接続する経路です。本講の (B)/(C) を短縮Lean版の格子評価を担う A/B/C と番号で同一視してはいけません。

## 7. 演習

### Level A：表と指数を読む

<a id="ex-rhp4-a1"></a>

#### A1. 選択セルの係数

$q=3,d=23,n=2,t=[1]$ とする。$r=7,7^2,23$ の行・列・係数を求めよ。

- Level: A
- ID: RHP4-A1

<!-- solution-start -->
**詳細解答。** [二次文字付き重み表](#def-rhp4-weight-table) の定義に従います。$r=7$ は法3で1、法8で -1 に合同です。第1節の[二つの二次文字による素数冪余項の定義例](#def-rhp4-two-twist-remainder) にある非零平方の一覧に7は含まれないので、$\chi_{23}(7)=-1$ です。

$r=49$ は法3、法8でともに1に合同で、[Legendre 記号の乗法性](../../NT/NT3/index.md#prop-nt3-legendre-multiplicative) により $\chi_{23}(49)=(-1)^2=1$ です。

$r=23$ は法3で2、法8で -1 に合同です。法23では0なので $\chi_{23}(23)=0$ です。以上の判定値を行・列・係数の式へそれぞれ代入すれば、次の表になります。

| 冪 | 行 | 列 | 係数 |
| --- | --- | --- | --- |
| $7$ | 1 | $[1]$ | $2\log7$ |
| $49$ | 1 | $[1]$ | $0$ |
| $23$ | 0 | $[1]$ | $\log23$ |
<!-- solution-end -->

<a id="ex-rhp4-a2"></a>

#### A2. 平行移動の個数

位数6の巡回群を加法表示 $\mathbb Z/6\mathbb Z$ とし、$T_2=\{0,2,3\}$ とする。列4を含む $u+T_2$ を全て列挙し、平均の係数を求めよ。

- Level: A
- ID: RHP4-A2

<!-- solution-start -->
**詳細解答。** $4=u+z$ を解くと $z=0,2,3$ それぞれに $u=4,2,1$ が対応します。三つの平行移動は $\{4,0,1\},\{2,4,5\},\{1,3,4\}$。全6通りのうち3通りなので平均係数は $3/6=1/2$、一般式 $|T_2|/|H|$ と一致します。これは群での個数計算の例で、算術的構成の $H$ に位数6を許すという意味ではありません。
<!-- solution-end -->

<a id="ex-rhp4-a3"></a>

#### A3. 三つの捻りと符号

ある $x$ で $R_{q,d}(x)\le10$、$G_{\chi_q}(x)=-3$、$G_{\chi_d}(x)=4$、$G_\eta(x)=-2$ とする。$G(x)$ の上界を求め、下界も分かるか答えよ。

- Level: A
- ID: RHP4-A3

<!-- solution-start -->
**詳細解答。** [二つの二次文字による素数冪余項](#def-rhp4-two-twist-remainder) の直後の恒等式を $G$ について解き、与えられた三文字の値を代入します。

$$
G=R_{q,d}-G_{\chi_q}+G_{\chi_d}+G_\eta
=R_{q,d}+3+4-2\le15.
$$

$R_{q,d}$ の下界がないので、この情報だけでは $G$ の下界は得られません。上界の不等号から絶対値の上界へ変えてはいけません。
<!-- solution-end -->

<a id="ex-rhp4-a4"></a>

#### A4. 四つの損失の指数

$m=x^{1/2+\epsilon}$、$k=x^{9/2+3\epsilon}$、$n=x^{2+8\epsilon}$ と形式的に置く。四つの損失の指数を計算し、$0<\epsilon<1/52$ のとき最大のものを答えよ（整数への丸めを無視した指数計算）。

- Level: A
- ID: RHP4-A4

<!-- solution-start -->
**詳細解答。** 除算は指数の差を取ります。

$$
\frac{x}{m}=x^{1/2-\epsilon},\quad
\frac{xm}{k}=x^{-3-2\epsilon},\quad
m=x^{1/2+\epsilon},\quad
\frac{k}{n^2}=x^{1/2-13\epsilon}.
$$

$\epsilon>0$ なので $1/2+\epsilon$ が他の指数より大きく、$x>1$ では第三項が最大です。ここでは指数の会計だけを検査しています。
<!-- solution-end -->

### Level B：補助評価と誤差の再構成

<a id="ex-rhp4-b1"></a>

#### B1. 二乗平均から全区間へ

有限非空集合 $\mathcal P$、$Y\ge2$、$\tau>0$ とする。各元に絶対連続関数 $W_p$ が対応し、$V\le y\le2V$ で $\sum_p |W_p(V)|^2\le C V\log V\,|\mathcal P|$ および $\sum_p |W'_p(y)|^2\le C|\mathcal P|\log(2V)/V$ とする。$\max_{y\in[V,2V]}|W_p(y)|>V^{1/2+\tau}/2$ となる元の割合を評価し、$V=2^aY$ について合計せよ。

- Level: B
- ID: RHP4-B1

<!-- solution-start -->
**詳細解答。** 絶対連続性により $W_p(y)=W_p(V)+\int_V^y W'_p(t)dt$。Cauchy–Schwarz と $(a+b)^2\le2a^2+2b^2$ を使えば

$$
\max |W_p|^2\le2|W_p(V)|^2+2V\int_V^{2V}|W'_p(t)|^2dt.
$$

合計して仮定を代入すると $O(V\log(2V)|\mathcal P|)$。悪い元一つにつき $V^{1+2\tau}/4$ より大きい寄与があるため、割合は $O(V^{-2\tau}\log(2V))$。$\log(2V)\ll_\tau V^\tau$（$\tau>0$）なので $O_\tau(V^{-\tau})$。二進区間全体では

$$
\sum_{a\ge0}(2^aY)^{-\tau}=\frac{Y^{-\tau}}{1-2^{-\tau}}.
$$

従って割合は $O_\tau(Y^{-\tau})$ です。点ごとの評価を無限個の $y$ で単純に合計するのではなく、導関数を使って区間全体を一つの事象にしています。
<!-- solution-end -->

<a id="ex-rhp4-b2"></a>

#### B2. 大きなスケールの指数差

$\lambda\le A x^{\epsilon/5}(\log x)^2$、$v\ge x^{\epsilon/3}/2$ とする。$v/(\lambda+\sqrt v)\ge c x^{13\epsilon/100}$ が十分大な $x$ で成立することを示し、その指数的減衰が $x^{-L}$（任意の固定 $L>0$）より速いことを説明せよ。

- Level: B
- ID: RHP4-B2

<!-- solution-start -->
**詳細解答。** $v^{61/100}\ge2^{-61/100}x^{61\epsilon/300}$。比を取ると

$$
\frac{\lambda}{v^{61/100}}\le
A2^{61/100}x^{-\epsilon/300}(\log x)^2\longrightarrow0
$$

です。従って $\lambda+\sqrt v\le2v^{61/100}$ であり

$$
\frac{v}{\lambda+\sqrt v}\ge\tfrac12v^{39/100}
\ge 2^{-139/100}x^{13\epsilon/100}.
$$

任意の $L,c_*>0$ について $L\log x-c_* x^{13\epsilon/100}\to-\infty$ なので $x^L e^{-c_* x^{13\epsilon/100}}\to0$。これが、表のセル数や規格化の冪損失を吸収する理由です。
<!-- solution-end -->

<a id="ex-rhp4-b3"></a>

#### B3. 選択セルの重みの誤差

$a/b\in[x-1,x+1]$、$w=b+\Delta$、$0\le\Delta\le b/(nx^2)$ とする。選択セルが $n\delta$ 個ある一表について、$wR_i(a/w)$ を $bR_i(a/b)$ に替える誤差が $O(\delta b/x)$ となることを示せ。

- Level: B
- ID: RHP4-B3

<!-- solution-start -->
**詳細解答。** [主不等式から片側余項評価への還元](#thm-rhp4-main-to-remainder) の証明と同じく、正の部分の差をまず評価します。$w=b+\Delta$ で $\Delta\ge0$ なので

$$
0\le(a/r-b)_+-(a/r-w)_+\le\Delta.
$$

$r>a/b$ では両方とも0です。係数は $2\Lambda(r)$ 以下なので [Chebyshev型上界](../../NT/NT8/index.md#thm-nt8-chebyshev-upper) と [素数冪の余剰寄与](../../NT/NT8/index.md#lem-nt8-prime-powers-error) から第2節で得た $\psi_1(v)=O(v)$ により和の差は $O(x\Delta)$。主項は $\mu a\log(a/w)+aC_i$ であり、$aC_i$ は不変です。残る差は

$$
\mu a|\log(w/b)|=\mu a\log(1+\Delta/b)
\le\mu a\Delta/b\ll x\Delta.
$$

従って一セルで $O(b/(nx))$。$n\delta$ 個の絶対値を足せば $O(\delta b/x)$ です。ここで $n$ 個ではなく $n\delta$ 個であるため、規格化定数 $\delta b/2$ で割っても $O(1/x)$ となります。
<!-- solution-end -->

<a id="ex-rhp4-b4"></a>

#### B4. 積分核の集中

正整数 $j$、$a>0$ に対して $W$ の密度を $a^{j+1}u^je^{-au}/j!$（$u>0$）とする。正規化と $\mathbb E[e^{taW}]=(1-t)^{-j-1}$（$t<1$）を計算し、$\Pr(aW\ge 2(j+1))\le(2/e)^{j+1}$ を証明せよ。

- Level: B
- ID: RHP4-B4

<!-- solution-start -->
**詳細解答。** $z=au$ と置くと正規化積分は $\int_0^\infty z^j e^{-z}dz/j!$。部分積分の反復で分子は $j!$ です。指数の期待値も同じ変数により、$t<1$ なので $\lambda=1-t>0$ と置いて $v=\lambda z$ へ変換できます。

$$
\begin{aligned}
\mathbb E[e^{taW}]
&=\frac1{j!}\int_0^\infty z^j e^{-(1-t)z}dz\\
&=\frac{\lambda^{-j-1}}{j!}\int_0^\infty v^j e^{-v}dv
=(1-t)^{-j-1}.
\end{aligned}
$$

$t=1/2$ を選べば、Markov の不等式で

$$
\Pr(aW\ge 2(j+1))\le e^{-(j+1)}\mathbb E[e^{aW/2}]
=e^{-(j+1)}2^{j+1}.
$$

$2/e<1$ であるため微分回数に関して指数減衰します。
<!-- solution-end -->

### Level C：量化と片側評価を統合する

<a id="ex-rhp4-c1"></a>

#### C1. 一点評価から区間版の判定まで

ある絶対定数 $C'>0$ があり、任意の十分小さな $\epsilon>0$ に対して任意に大きな $Z_0$ を選べて、その区間 $[Z_0,Z_0^{3/2}]$ の各 $x$ で $R_{q,d}(x)\le K_\epsilon x^{1/2+C'\epsilon}$、$|G_\chi(x)|\le x^{1/2+\epsilon/2}$（三文字）が同じ補助素数の組で成立する、と仮定する。任意の $\theta>1/2$ に対する右半平面の零点排除を導け。また、(a) 区間内で一点だけ評価が成立する場合、(b) $K_\epsilon$ が $x$ に任意に依存できる場合に、どの手順が失敗するか述べよ。

- Level: C
- ID: RHP4-C1

<!-- solution-start -->
**詳細解答。** $\theta\ge1$ なら Euler 積と境界非零性で従うので $1/2<\theta<1$ とします。$C_*=\max(C',1/2)$ として $0<\epsilon<(\theta-1/2)/C_*$ を十分小さく選びます。[二つの二次文字による素数冪余項](#def-rhp4-two-twist-remainder) の四項の恒等式を $G$ について解き、三つの絶対値で評価すると

$$
G(x)\le K_\epsilon x^{1/2+C'\epsilon}+3x^{1/2+\epsilon/2}
\le (K_\epsilon+3)x^{1/2+C_*\epsilon}.
$$

$\theta-1/2-C_*\epsilon>0$ なので

$$
Z_0^{\theta-1/2-C_*\epsilon}\ge K_\epsilon+3
$$

となる十分大な $Z_0$ を選べます。区間内の全 $x\ge Z_0$ で定数が吸収され $G(x)\le x^\theta$ です。

このような区間は任意に遠くへ選べるので [区間版の片側零点不存在判定](#thm-rhp4-interval-landau) の仮定を満たし、$\operatorname{Re}\rho>\theta$ に零点はありません。$\theta$ を $1/2$ に近づけ、[ζ の零点の対称性](../../ANT/ANT7/index.md#thm-ant7-zero-symmetry)を使えば RH です。

(a) 一点だけでは、対数変数上の核が集中する全区間で $\max(g,0)$ を $e^{\theta u}$ 以下に抑えられません。その点の積分への寄与は零であり、区間外の粗い上界しか使えなくなります。(b) 例えば $K_\epsilon(x)=x$ なら $x^{\theta-1/2-C_*\epsilon}$ はこの係数を吸収できないため、定数の吸収段階が失敗します。従ってデータの存在の量化と定数の一様性は別の条件として必要です。
<!-- solution-end -->

## 8. 参照資料と次講

- [Rubinstein v2（2026-11-22、265頁）](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)：Part II §1（区間版零点判定）、§§3–5（(M) と余項への還元）、Part III §§III.1–III.2（B/C）、§III.11（(M) の条件付き証明と供給条件）。
- [短縮Lean版の主不等式](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) および [片側余項評価](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean)：固定版での別の規格化と一般の法の経路。
- Montgomery, Topics in Multiplicative Number Theory, Theorem 12.2；Montgomery–Vaughan, Multiplicative Number Theory I, Chs. 10–12；Thorner–Zaman, [Refinements to the prime number theorem for arithmetic progressions](https://arxiv.org/abs/2108.10878)。本講は v2 が用いる古典的定理を明示した上で解析的還元を再構成したものである。

次講では、主不等式の左辺に現れる非負の素数冪重みを、整数の整除性と大きさを比較する算術的Stepanov法にどう結び付けるかを調べます。