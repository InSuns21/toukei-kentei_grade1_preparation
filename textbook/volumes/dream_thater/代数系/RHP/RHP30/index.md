# RHP30 体・素数・重み・節点の選択

## 1. この講義で行う選択

主不等式に適用できるデータを得るには、単に十分大きい素数を取るだけでは足りない。法、階数、重み、素数の位置、埋め込みの集合を同時に整合させる必要がある。本講では固定法から出発する可読Lean版と、補助素数を変動させるAdriazola再構成稿を分けて扱う。後者のSelmer窓の存在はここで証明したものとしない。

## 2. 固定法と整数尺度

正整数 $q_0$ は $18480$ の倍数、$d$ は $d\equiv q_0/2-1\pmod{q_0}$ を満たす素数とする。

[補助円分法の素数は分裂する](../RHP6/index.md#prop-rhp6-auxiliary-modulus)の設定に従う。

$K=\mathbb Q(\sqrt{-d})$ とし、$0<\epsilon<1/100$ を固定する。

対数は自然対数とし、$\log_a x=\log x/\log a$ とする。$\lfloor u\rfloor$ は $u$ 以下の最大整数、$\lceil u\rceil$ は $u$ 以上の最小整数である。$q_0,d,\epsilon$ は先に固定し、以後「十分大きい」はこれらに依存する閾値より大きい $x$ を指す。

<a id="prop-rhp30-scales"></a>

<!-- formal-statement-start -->
> **命題（整数尺度の構成）**
>
> 正整数 $q_0$ は $18480$ の倍数、$d\equiv q_0/2-1\pmod{q_0}$ は素数、$0<\epsilon<1/100$ とし、これらを固定する。十分大きい各整数 $x$ について、$m$ を $\sqrt x$ 以上の最小の2冪、$r$ を $x^5$ 以上の最小の3冪とする。$m=2^j,\ s=22j$ と置き、

$$
\ell_0=3^{\lfloor\log_3 s\rfloor+4},\quad
D_s=3\ell_0 2^s,\quad q_1=q_0D_s,\quad
q_2=(q_0d)^{s+6}
$$

> とする。$W=x^{\epsilon/6}$、$x_1=\lfloor e^W\rfloor$ とし、$b$ を $e^{W^6}$ を厳密に超える最小の $q_1x_1$ の倍数とする。このとき

$$
\begin{aligned}
\sqrt x&\le m<2\sqrt x,\qquad x^5\le r<3x^5,\\
W-1&\le\log x_1\le W,\\
x^\epsilon&<\log b\le x^\epsilon+1,\\
(\log b)^{100}&\le x,\qquad
x^{10^6}\le x_1,\qquad x_1^{10^6}\le b.
\end{aligned}
$$
<!-- formal-statement-end -->

### 証明の見取り図

最小冪と最小倍数の丸め誤差を評価し、対数を取って多項式尺度と指数尺度を比較する。

<!-- proof-start -->
### 証明

$j=\lceil(\log x)/(2\log 2)\rceil$ だから $2^{j-1}<\sqrt x\le 2^j$。$a=\lceil5\log_3 x\rceil$ と置けば $a-1<5\log_3 x\le a$ なので $3^{a-1}<x^5\le3^a=r$、従って $x^5\le r<3x^5$ である。$y=\log x$ とすると

$$
s=22j\le 11y/\log2+22\le32y
$$

が十分大きい $y$ で成立する。$\ell_0\le81s$ なので $\log q_1=O(y)$ である。ここで $O$ の定数は固定パラメータに依存してよい。

$e^W\ge2$ なら $e^W/2\le x_1\le e^W$。対数を取れば $W-\log2\le\log x_1\le W$。$Q=q_1x_1$ と置くと $\log Q\le O(y)+W$。$W=e^{\epsilon y/6}$ なので $O(y)+W<W^6$ がやがて成立する。従って

$$
b=Q(\lfloor e^{W^6}/Q\rfloor+1),\qquad
e^{W^6}<b\le e^{W^6}+Q\le2e^{W^6}.
$$

$W^6=x^\epsilon$ と $\log2<1$ から対数の評価を得る。さらに $(x^\epsilon+1)^{100}/x\to0$ は $100\epsilon<1$ による。$(W-1)/y\to\infty$ と $W^6/W\to\infty$ からそれぞれ $10^6y\le\log x_1$、$10^6\log x_1\le\log b$ を得る。
<!-- proof-end -->

例：$x=100$ なら $m=16$ である。厳密な下限が144、倍数の刻みが18なら最小倍数は144ではなく162である。

## 3. 埋め込みの疎集合

$E=K(\zeta_{q_1})$ とする。[補助円分CM数体の埋め込み](../RHP6/index.md#thm-rhp6-cyclotomic-cm)により $K$ 上の埋め込みを $(\mathbb Z/q_1\mathbb Z)^\times$ で表す。

$\Phi_a$ は法 $q_0$ で1となる埋め込みの集合である。その個数は

$$
|\Phi_a|=\varphi(q_1)/\varphi(q_0)=D_s.
$$

最後の等号は $D_s$ の素因数が2,3に限られ、両方が $q_0$ を割ることと [Eulerのトーシェント公式](../../NT/NT2/index.md#prop-nt2-totient-formula)による。

小さい素数の冪で埋め込みを移したときに三つの埋め込みが同時に選ばれることを避けたい。

[剰余環の単数群](../../NT/NT2/index.md#def-nt2-unit-group) の元は法と互いに素な整数の剰余類である。素数 $\ell$ に対する $v_\ell(q_1)$ は $q_1$ の素因数分解における $\ell$ の指数とし、$\ell\nmid q_1$ なら0とする。

$q_1/\ell^{v_\ell(q_1)}$ は $q_1$ から $\ell$ の冪をすべて除いた法である。

この法でも単数は逆元を持つので、$\tau/\sigma$ は通常の実数の除算でなく $\tau\sigma^{-1}$ の合同類を表す。

法が1の場合はどの整数も合同となるものとして扱う。以下の二つの $\pm$ は独立に選べる。

<a id="def-rhp30-sparse"></a>

<!-- formal-statement-start -->
> **定義（埋め込みの疎集合）**
>
> 正整数 $k,t,\ell_0$ と整数 $q_1\ge2$ に対し、$T\subset(\mathbb Z/q_1\mathbb Z)^\times$ が疎であるとは、各素数 $\ell\le kt$ と $0<i<j<\ell_0$ について、$\sigma,\tau,\rho\in T$ が

$$
\tau/\sigma\equiv\pm\ell^i,\qquad
\rho/\sigma\equiv\pm\ell^j
\pmod{q_1/\ell^{v_\ell(q_1)}}
$$

> を同時に満たすことがないという条件である。ここで $v_\ell(q_1)$ は $q_1$ を割る $\ell$ の指数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp30-sparse -->
**定義の確認**

$q_1=7,\ k=1,\ t=2,\ \ell_0=3$ の模型では $T=\{1,2\}$ は疎である。1と2はともに7と互いに素である。唯一の素数は2、唯一の指数対は $(1,2)$、$v_2(7)=0$ なので判定の法は7である。

$\sigma=1$ のとき比の集合は $\{1,2\}$ で、$\pm 2=\{2,5\}$ とは交わるが $\pm4=\{4,3\}$ とは交わらない。$\sigma=2$ の逆元は $2\cdot4\equiv1\pmod7$ から4である。従って比の集合は $\{4,1\}$ となり、今度は $\pm2$ と交わらない。

いずれの $\sigma$ についても二条件を同時に満たす $\tau,\rho$ が存在しない。一方 $\{1,2,4\}$ はすべて単数だが、$\sigma=1,\tau=2,\rho=4$ と選ぶと $2^1=2,\ 2^2=4$ の二条件を同時に満たすため疎でない。
<!-- definition-example-end -->

疎集合を作るため、整数の桁表示を球面上に制限する。

<a id="prop-rhp30-sphere"></a>

<!-- formal-statement-start -->
> **命題（球面からの合同回避集合）**
>
> 正整数 $n,H,L,o$ が $L\ge2,\ (LH)^n\le o$ を満たすとき、$\{0,\ldots,o-1\}$ の部分集合 $S$ が存在して $|S|\ge H^n/(nH^2)$ となり、正整数 $\alpha,\beta$ が $\alpha+\beta\le L$ を満たすなら

$$
u,v,w\in S,\quad
(\alpha+\beta)v\equiv\alpha u+\beta w\pmod o
\quad\Longrightarrow\quad u=v=w.
$$
<!-- formal-statement-end -->

### 証明の見取り図

桁の繰上がりがない位取りの底を選び、合同をベクトルの等式に戻す。球面上の真の内分点は球面の内側に入る。

<!-- proof-start -->
### 証明

$H^n$ 個のベクトル $z\in\{0,\ldots,H-1\}^n$ に対して $\sum z_i^2$ は0から $n(H-1)^2$ までの整数である。

値の個数は $nH^2$ 以下なので、同じ二乗長 $R^2$ を持つベクトルが少なくとも $H^n/(nH^2)$ 個ある。

$B=LH$ とし、これらを整数 $u(z)=\sum_{i=0}^{n-1}z_iB^i$ に写す。

各桁は $0\le z_i<H\le B$ を満たすから写像は単射で、$0\le u(z)<B^n\le o$ である。

合同の三つの整数 $u,v,w$ に対応する桁をそれぞれ $U_i,V_i,Z_i$ とすると、左辺の第 $i$ 桁は $(\alpha+\beta)V_i$、右辺は $\alpha U_i+\beta Z_i$ である。

いずれも0以上で $L(H-1)<B$ 以下なので繰上がりはない。

従って各辺は0以上 $B^n-1$ 以下、従って $o$ 未満の整数であり、合同は整数としての等式である。桁の一意性から対応するベクトルを $U,V,Z$ とすると

$$
V=\lambda U+(1-\lambda)Z,\qquad
\lambda=\alpha/(\alpha+\beta)\in(0,1).
$$

$\|U\|^2=\sum_i U_i^2$ を二乗長、$U\cdot Z=\sum_i U_iZ_i$ を内積とする。各成分を二乗して足すと

$$
\|V\|^2=\lambda^2\|U\|^2+2\lambda(1-\lambda)U\cdot Z+(1-\lambda)^2\|Z\|^2
$$

である。$2U\cdot Z=\|U\|^2+\|Z\|^2-\|U-Z\|^2$ を代入すると

$$
\|V\|^2
=\lambda\|U\|^2+(1-\lambda)\|Z\|^2
-\lambda(1-\lambda)\|U-Z\|^2.
$$

三つの二乗長はすべて $R^2$ であるから $\|U-Z\|^2=0$。従って $U=Z=V$ で、整数表示も一致する。
<!-- proof-end -->

可読版の [Existence.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean) はこの構成を $e\mapsto -(1+3\ell_0q_0)^e$ という埋め込みの選択に利用する。奇素数に対しては比の二乗を2冪部分で比較し、2に対しては3冪部分で比較する。ここではその位数計算を含む既存の形式定理 Parameters.exists_isSparse_of_ranks を入力とする。

適用条件を確認する。$k=r+1-m,\ t=5r,\ y=\log x$ とし、整数 $n$ を $n\epsilon/6>99q_0d$ となるよう先に固定する。$s\le32y$ と $y\ge2$ から

$$
\log q_2^2=2(s+6)\log(q_0d)
\le 70y\log(q_0d)<n\log W.
$$

$q_0d\ge2$ より $2^s\le(q_0d)^{2(s+6)}=q_2^2$ である。従って $2^s\le q_2^2\le W^n$。

さらに $s=22j,\ m=2^j$ だから $2^s=m^{22}$ であり、形式定理の冪の一致条件も満たす。

$k=r+1-m$ は十分大きな $x$ では正整数である。また $W\le\sqrt x\le m$、$r\le3x^5$。

固定した $n$ に対して $W=e^{\epsilon y/6}$ は $y$ の任意の固定冪より速く増えるので

$$
10^6y\le W,\quad (5184y)^n\le W,\quad
7776yn2^n\le W
$$

も成立する。形式定理はこれらの条件から、法 $q_0$ で $-1$ となる疎集合 $T$ を与え、$D_s\le |T|W^6$ を保証する。この引用は疎集合の形式定理全体を球面の命題だけで証明したという意味ではない。

$\Phi_b=T$ として $\kappa_\sigma=b$ ($\sigma\in T$)、それ以外では $\kappa_\sigma=xb/x_1$ と置く。[整数尺度の構成](#prop-rhp30-scales)により $x_1\mid b$ かつ $1\le x\le x_1\le b$ である。従って $xb/x_1$ は正整数で $b$ 以下となる。また

$$
|\Phi_a|/|\Phi_b|\le W^6<\log b.
$$

可読版の [AdmissibleData.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean) では長い次数を $a=xb$、節点間の差を $\Delta=2r^8$ とし、非負整数 $j$ に対する liftWeight を

$$
\kappa_j(\sigma)=\kappa_\sigma+(2j+1)r^8
$$

と定める。

これは整数重みを共通の刻みで移動する操作である。

隣接差は $2r^8$ であり、$r$ が3冪で奇数なので $t=5r$ も奇数、半刻みから $(t+1)/2$ を引いた量も整数である。

$r\ge3$ では $r^8>(5r+1)/2$ だからこの量は正となる。

第8節の別の構成の節点とは記号も大きさも区別する。

## 4. 主レベルの素数と補助レベル

固定法の冪に関する素数窓の入力は [Primes.lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Primes.lean) の New.exists_prime_modEq_one_log_mem である。

固定した $F,A$（$4\mid F$）に対して十分大きい $W$ で、$j>1,\ F^j\le W^A,\ W\le U\le W^A$ なら

$$
p\equiv1\pmod{F^j},\qquad U\le\log p\le U+W
$$

を満たす素数 $p$ が存在する。実指標は固定した $F^2$ の指標から誘導されるため、例外零点への対処を固定有限族に帰着できる。任意に変動する法の素数定理ではない。

$F=q_0d,\ A=n+7,\ j=2(s+6)$ とすると $F^j=q_2^2\le W^n$。$L_b=\log b$ と書く。$n\epsilon/6>99q_0d>1/2$ より $2\sqrt x\le W^n$ がやがて成立し、$m\le W^n$ である。また $W^6<L_b\le W^6+1$ なので $24L_b\le W^7$ となるほど $W$ を大きく取れば、 $[L_b,24mL_b]\subset[W,W^{n+7}]$。この全域で上の素数窓を使える。

異なる分裂素数の積を主イデアルにするには、類群の有限性を使う。[イデアル類群](../../ANF/ANF6/index.md#def-anf6-ideal-class-group) は非零分数イデアルを主分数イデアルで割った群であり、[Minkowskiの類群の有限性](../../ANF/ANF6/index.md#thm-anf6-minkowski-class-bound) により有限である。その位数を [類数](../../ANF/ANF6/index.md#def-anf6-class-number) という。

<a id="prop-rhp30-prime-pair"></a>

<!-- formal-statement-start -->
> **命題（類群による素数対の選択）**
>
> 虚二次体 $K$ の類数を $h$ とし、相異なる分裂素数 $p_0,\ldots,p_h$ を取る。
>
> このうち異なる二つ $p_i,p_j$ と整数環の元 $\alpha$ が存在して

$$
\alpha\bar\alpha=p_i p_j
$$

> となる。
<!-- formal-statement-end -->

### 証明の見取り図

一方の素イデアルの類が一致する二つを選び、他方の共役素イデアルと掛ける。

<!-- proof-start -->
### 証明

$(p_i)=I_iJ_i$ と分解し、$J_i=\overline{I_i}$ とする。

分裂は [二次体の分裂・惰性・分岐判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) における相異なる二つの素イデアルへの分解であり、両方の剰余次数は1である。

各 $I_i$ の類は $h$ 通りしかないので $i\ne j$ で $[I_i]=[I_j]$。

$(p_j)$ が主イデアルであることから $[J_j]=[I_j]^{-1}$。

よって $[I_iJ_j]=1$ であり、ある $\alpha$ で $I_iJ_j=(\alpha)$ と書ける。

左辺は整イデアルなので $\alpha$ は整数である。

[イデアルノルム](../../ANF/ANF4/index.md#def-anf4-ideal-norm) は整イデアル $I$ について $|\mathcal O_K/I|$ であり、ここでは剰余次数1なので $N(I_i)=p_i,\ N(J_j)=p_j$。

$I_i,J_j$ は異なる素数の上の極大イデアルなので互いに素である。したがって整数環の剰余環に対する中国剰余の対応により $\mathcal O_K/(I_iJ_j)\simeq \mathcal O_K/I_i\times\mathcal O_K/J_j$ となり、指数は $p_ip_j$ である。一方、$\alpha\mathcal O_K$ は整数環の整数基底に $\alpha$ を掛けて得られる部分格子である。[整数環とイデアルの共体積](../../ANF/ANF5/index.md#thm-anf5-ideal-covolume) の指数と行列式の対応、および [体ノルム](../../ANF/ANF2/index.md#def-anf2-field-norm) の定義をこの乗法写像に適用すると、次の等式を得る。

$$
|N_{K/\mathbb Q}(\alpha)|=N(I_i)N(J_j)=p_i p_j.
$$

虚二次体では体ノルムが $\alpha\bar\alpha>0$ だから結論を得る。
<!-- proof-end -->

$h$ は固定されている。$(2h+2)W\le L_b$ となるほど $x$ を大きくして、次の対数区間を選ぶ。

$$
[10L_b+2iW,10L_b+(2i+1)W],\quad i=0,\ldots,h.
$$

区間は互いに離れ、すべて $[10L_b,11L_b]$ 内にある。

素数は $1\bmod q_2^2$ なので $d$ を法として1となり、[二次文字による補助体の素数選択](../RHP6/index.md#thm-rhp6-character-splitting)によって $K$ で分裂する。

[類群による素数対の選択](#prop-rhp30-prime-pair)で得た二素数の積を $M$ とすると $b^{20}\le M\le b^{22}$。

$\bar\kappa=(\prod_{\sigma\in\operatorname{Gal}(E/K)}\kappa_\sigma)^{1/[E:K]}$ を全重みの幾何平均、$\operatorname{rd}_E=|\operatorname{disc}(E)|^{1/[E:\mathbb Q]}$ を根判別式とする。補助レベルの対数中心は

$$
U_N=m\log\bar\kappa+(m-1)\log(M\operatorname{rd}_E/(2\pi))-\tfrac{15}{2}L_b.
$$

可読版の Parameters.logLevelMin_mem_Icc の適用条件 $m\ge2,L_b\ge7,\ 1\le\kappa_\sigma\le b,\ b^{20}\le M\le b^{22},\ q_1d\le b$ は上の構成から成立する。

最後の条件は $\log(q_1d)=O(y)<L_b$ による。

この定理は $mL_b\le U_N\le24mL_b$ を与える。

従って素数窓から $N\equiv1\bmod q_2^2$ で $U_N\le\log N\le U_N+\sqrt{L_b}$ となる素数を得る。

実際 $W\le\sqrt{L_b}$ である。

$N\equiv1\bmod4$ なので二平方定理から $N=u^2+v^2$ とでき、$4\mid q_1$ より $u+iv\in\mathcal O_E$ の共役積は $N$ となる。

## 5. 再構成稿の補助素数と例外零点

ここから記号を切り替える。

ここからの $q,d,E,m,k,r,n$ は固定法の構成とは別のデータであり、$o$ は第3節の合同法ではない。

固定するのは [原始Dirichlet文字](../../ANT/ANT3/index.md#def-ant3-primitive) $\psi_0$（導手 $M_\psi$、単元群上の指標としての位数 $o$、すなわち $\psi_0^o=1$ となる最小の正整数）、$0<\epsilon<1/52$ である。

[再構成稿 §5](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec5_auxiliary.tex) では固定した $J\ge2$、基準尺度 $Y_0$ に対して $z=Y_0^{\epsilon/5}, z'=z\log^2Y_0$ とし、

$$
\begin{aligned}
q&\equiv3\bmod8,&z/2&<\log q\le z,\\
d&\equiv7\bmod16,&z'/2&<\log d\le z'
\end{aligned}
$$

および $q$ と全奇素数 $p\le z$ が $d+1$ を割るという条件を課す。$Y_0$ を十分大きく取れば $d>q>M_\psi$ となるので、二素数は互いに異なり導手と互いに素である。以後 $K=\mathbb Q(\sqrt{-d})$ はこの新しく選んだ $d$ に対する体を指す。

stage1, stage2 では悪い候補の割合を $Y_0^{-\epsilon}$ 以下に抑え、選んだ素数に対して、$N_0=8M_\psi$ と置き、導手が $N_0$ を割る原始文字 $\xi$ をすべて考える。

$(\cdot/q)$ と $(\cdot/d)$ は [Legendre記号](../../NT/NT3/index.md#def-nt3-legendre-symbol) による二次文字である。

$\Lambda$ は [von Mangoldt関数](../../NT/NT8/index.md#def-nt8-von-mangoldt)、

$L(s,\chi)$ は [Dirichlet L関数](../../ANT/ANT3/index.md#def-ant3-l-function)、

$L'(1,\chi)$ は文字 $\chi$ を固定して複素変数 $s$ で微分した値 $\left.\frac{d}{ds}L(s,\chi)\right|_{s=1}$ を指す。

和の添字 $n$ は正整数であり、実変数 $y$ は微分の対象ではない。

stage1 では $\chi=\xi(\cdot/q)$、stage2 では $\chi=\xi(\cdot/q)^a(\cdot/d)$ ($a=0,1$) を扱い、$Y_0\le y\le Y_0^J$ の全域で

$$
G_\chi^*(y)=\sum_{n\le y}\Lambda(n)\chi(n)(y/n-1)
+y\frac{L'(1,\chi)}{L(1,\chi)},\qquad
|G_\chi^*(y)|\le y^{1/2+\epsilon}
$$

を保証する。これらの積文字は導手に新しい素数 $q$ または $d$ の非自明成分を持つため非自明である。

$G_\chi^*$ は [原始文字の中心化平滑和](../RHP4/index.md#def-rhp4-centered-sum) の非自明文字の場合の $G_\chi$ と同じ規格化である。

さらに $|L'(1,\chi)/L(1,\chi)|\le401c_0J\log Y_0$ ($c_0$ はChebyshev評価の定数) と、$\operatorname{Re}s>1-1/400$、$|\operatorname{Im}s|\le N_0 e^z$ (stage1)、または $N_0e^{z+z'}$ (stage2) の零点不存在も得る。

これは [短いスケールの補助素数評価 B](../RHP4/index.md#thm-rhp4-estimate-b) と目的が共通するが、同じ定数の定理と同一視しない。

Gallagherの短区間評価を使う範囲は、原稿の (G2) の記号で

$$
\exp(\sqrt{\log v})\le R\le v^{b_*},
\qquad v/R\le h\le v.
$$

例外実零点 $1-\delta$ が所定の近さにあれば、対応する短区間文字和に $h\xi^{-\delta}$ の補正が入り、$\xi\in[v,v+h]$ はここでは区間内の実数（先の文字 $\xi$ とは異なる）である。正確には $\delta\log R\le d_*$ の場合、補正した偏差の総和の上界は

$$
C_*h\exp(-a_*\log v/\log R)(\delta\log R)^2
$$

となる。$a_*,d_*,C_*$ は原稿の定数であり、最後の因子は近い例外零点の影響を吸収するために使われる。Siegelの評価を使うため、原稿では $C_*$ は非有効な定数である。

(C7) の算術級数素数評価では、8の倍数 $M$ と $(a,M)=1$、$\log X\ge C_0\log M\log(\log M+2)$ のもとで主項

$$
\frac{\operatorname{li}(X)-\chi_1(a)\operatorname{li}(X^{\beta_1})}{\varphi(M)}
$$

を扱う。

$\operatorname{li}(X)=\int_2^X dt/\log t$、$\beta_1$ は例外零点、$\chi_1$ はその実指標である。

ここで原稿の (C7) は $1-1/(8\log M)<\beta_1<1$ の実零点を持つ法 $M$ の非主実指標の組が存在する場合に、その中から一組を選んで適用する。例外がなければ第二項はない。

主項を $\mathfrak m$ と書くと、原稿での誤差上界は $A_0'(e^{-c_6\log X/\log M}+e^{-\sqrt{c_6\log X}})\mathfrak m$ である。

相対誤差の評価なので、$\chi_1(a)=1$ で主項が小さくなる場合に通常の素数定理の誤差だけを代用してはいけない。

これらは原稿の解析的入力であり、ここでは全証明を再現しない。

## 6. Host field とSelmer窓

$e$ を非負整数、$N_1=\operatorname{lcm}(2^{e+2},M_\psi)$、$N=N_1qd$ とする。

$U_1$ を法 $N_1$ の単元で $\pm1\bmod2^{e+2}$ かつ $\psi_0=1$ となるものの群とする。

平方部分群とは各単数の二乗で得られる元全体の群である。$U$ は $U_1$ と法 $q,d$ の平方部分群の直積である。

$E$ は $\mathbb Q(\zeta_N)$ における $U$ の固定体、すなわち $U$ のすべての自己同型で不変な元の体とする。

$H$ は法 $N_1$ の単数を $U_1$ で同一視した商群、$A_0$ は $\psi_0=1$ となる元の商群である。

<a id="prop-rhp30-host"></a>

<!-- formal-statement-start -->
> **命題（Host fieldの次数）**
>
> 原始Dirichlet文字 $\psi_0$ の導手を $M_\psi$、位数を $o$ とし、整数 $e\ge0$ に対して $N_1=\operatorname{lcm}(2^{e+2},M_\psi)$ とする。
>
> $q,d$ は異なる $3\bmod4$ の素数で $N_1$ と互いに素とする。
>
> $U_1$ は法 $N_1$ の単数のうち法 $2^{e+2}$ で $\pm1$、かつ $\psi_0=1$ となるものの群、$E$ は法 $N_1qd$ の円分体における $U_1$ と法 $q,d$ の平方部分群の直積の固定体とする。
>
> $H=(\mathbb Z/N_1\mathbb Z)^\times/U_1$、$A_0=\ker\psi_0/U_1$ とすると

$$
\operatorname{Gal}(E/\mathbb Q)\simeq
(\mathbb Z/2\mathbb Z)^2\times H,\quad
|H|=c2^e,\quad c\mid o,\quad [H:A_0]=o.
$$

> また $A_0$ は巡回群で、$E$ はCM数体である。
<!-- formal-statement-end -->

### 証明の見取り図

円分体のGalois群を中国剰余定理で分解し、2冪部分の商と文字の像を分離する。

<!-- proof-start -->
### 証明

[中国剰余定理](../../NT/NT1/index.md#thm-nt1-crt-constructive)と [円分体のGalois群](../../../幾何系/SQC/SQC5/index.md#prop-sqc5-cyclotomic-galois)より、法 $q,d$ の単数群は [体の乗法群の有限部分群は巡回群](../../NT/NT2/index.md#thm-nt2-finite-subgroup-cyclic) によりそれぞれ位数 $q-1,d-1$ の巡回群である。二乗写像の核は $\{1,-1\}$ なので、平方部分群による商はそれぞれ位数2であり、固定体のGalois群は主張の直積となる。

法 $2^{e+2}$ の単元群を $\{\pm1\}$ で割ると、5で生成される位数 $2^e$ の群になる。

実際 $v_2(5-1)=2$ で、$5^{2^a}\equiv1\bmod4$ より $v_2(5^{2^a}+1)=1$ だから、差の平方因数分解で $v_2(5^{2^a}-1)=a+2$ が帰納的に従う。

$e=0$ なら法4の単数は $\{1,-1\}$ なので商は自明である。

$e\ge1$ なら上の付値公式で $5^{2^e}\equiv1\pmod{2^{e+2}}$、$5^{2^{e-1}}\not\equiv1\pmod{2^{e+2}}$ となり、5の位数は $2^e$ である。

5の冪は1 mod 4なので符号との重複はない。単数は全部で $2^{e+1}$ 個だから、5の像が商全体を生成する。

法 $N_1$ の単数群から法 $2^{e+2}$ の単数群への還元は全射である（奇数部分で1となる整数を中国剰余定理で選べる）。

$U_1$ は還元後の符号の群に入るので、$H$ からこの商への自然な全射が定義される。

その核は、$\pm1\bmod2^{e+2}$ の条件を満たす単元群を $U_1$ で割った群である。

文字 $\psi_0$ はこの核を位数 $o$ の巡回群に単射する。

従って核の位数 $c$ は $o$ を割り、$|H|=c2^e$。

法 $N_1$ の単数群から法 $M_\psi$ の単数群への還元も全射であるため、$\psi_0$ の像は位数 $o$ のままである。$A_0$ は文字の核なので指数 $o$ であり、上の全射の核との交わりは自明である。

従って $A_0$ は巡回群に単射する。

$q,d$ の二つの平方部分群はそれぞれ Legendre 記号の核である。

$q,d\equiv3\pmod4$ なので $E$ は二次 Gauss 和（[補助円分 CM数体の埋め込み](../RHP6/index.md#thm-rhp6-cyclotomic-cm)の証明中の計算を各 $3\bmod4$ の素数に適用）から $\sqrt{-q},\sqrt{-d}$ を含むので全虚であり、可換Galois群の複素共役の固定体は全実で指数2となる。

[CM数体](../RHP6/index.md#def-rhp6-cm-field)の条件を満たす。
<!-- proof-end -->

十分大きい $e$ で $2^{e+2}$ が $M_\psi$ の2部分を含めば、核の文字の像は符号と奇数部分のみで決まり、$c$ は一定となる。そこで $e=\lceil\log_2(x^{2+8\epsilon}/c)\rceil$ と取れば $x^{2+8\epsilon}\le n=|H|<2x^{2+8\epsilon}$。

[Selmer窓の総費用](../RHP25/index.md#def-rhp25-window-cost)を $W(E,t)$ と書く。再構成稿 §18.1 が必要とする条件は、窓の全点で $W(E,\lfloor x^{400}\rfloor)\le e^{x^\epsilon/2}$ となることである。

<a id="prop-rhp30-window"></a>

<!-- formal-statement-start -->
> **命題（Selmer窓の尺度移行）**
>
> $0<\epsilon<1/52,\ \theta\ge1,\ Z\ge\max(2,\theta^{400})$ とする。
>
> 各実数 $y\in[Z,Z^2]$ に数体 $E_y$ が指定されているとする。$W$ は [Selmer窓の総費用](../RHP25/index.md#def-rhp25-window-cost) である。
>
> すべての $y\in[Z,Z^2]$ に対して $W(E_y,\lfloor y^{401}\rfloor)\le e^{y^\epsilon/2}$ が成り立つと仮定する。
>
> $Y=\theta Z$ とすれば全 $x\in[Y,Y^{3/2}]$ について

$$
W(E_{x/\theta},\lfloor x^{400}\rfloor)\le e^{x^\epsilon/2}
$$

> が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

区間包含と切断次数の比較を別々に確認する。

<!-- proof-start -->
### 証明

$y=x/\theta$ とすると $Z\le y\le \theta^{1/2}Z^{3/2}\le Z^2$。

また $x^{400}=\theta^{400}y^{400}\le y^{401}$ である。

床関数は単調なので $\lfloor x^{400}\rfloor\le\lfloor y^{401}\rfloor$。

同じ数体 $E_y$ を固定すれば、[Selmer窓の総費用](../RHP25/index.md#def-rhp25-window-cost) の内側の和は $1\le i<t$ の非負項の和なので、切断次数 $t$ を小さくしても増加しない。従って

$$
W(E_y,\lfloor x^{400}\rfloor)
\le W(E_y,\lfloor y^{401}\rfloor)
\le e^{y^\epsilon/2}\le e^{x^\epsilon/2}.
$$
<!-- proof-end -->

再構成稿では $\alpha=2+8\epsilon,\ \theta=c^{1/\alpha}$ と置く。

窓の仮定に渡す整数関数は $e'(y)=e(\theta y)$ とし、$x=\theta y$ なら $2^{e'(y)}=2^{e(x)}$ だから、$x^\alpha\le c2^{e(x)}<2x^\alpha$ を $c=\theta^\alpha$ で割ると $y^\alpha\le2^{e'(y)}<2y^\alpha$ となる。

必要なら小さい $y$ では $e'(y)=\lceil\alpha\log_2 y\rceil$ と定める。

窓上では同じ $q,d,\psi_0$ と同じ指数を使うため、$E_y$ は尺度 $x$ で構成する体と一致する。

原稿の費用 $V(E,t)$ は各 $\ell$ に対して長さに $\log\ell$ を掛ける量で、ここでの $W(E,t)$ に対応する。

窓仮定が $Y_0=X^{1/J_1}\le Z\le\sqrt X$ を与えたとき、$Y=\theta Z$ は $Y^2=\theta^2Z^2\le\theta^2 X\le Y_0 X=Y_0^{J_1+1}$ を満たす（$Y_0\ge\theta^{400}\ge\theta^2$）。従って $J=J_1+1$ として素数を先に選んでおけばその有効範囲内に窓が収まる。窓仮定自体の証明はこの尺度移行からは得られない。

## 7. 残りのデータと重み

[再構成稿 §6](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec6_reduction.tex) および [§18.1–3](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec18_assembly.tex) の記号では、$b=e^{x^\epsilon},a=xb,X'=e^{x^{\epsilon/3}},b'=a/X',\delta_1=x^{-\epsilon/8}$ である。

偶整数 $m,k$ をそれぞれ $[\sqrt{x\delta_1},2\sqrt{x\delta_1}]$、$[x^{9/2+10\epsilon},2x^{9/2+10\epsilon}]$ に取る。

区間長が2以上なら偶整数を含む。

$r=k+m-1,f=2n,T_O=\lceil x^{377}\rceil$ とし、

$$
\begin{aligned}
n_W&=8\left\lceil\frac{10r}{8}
\left(f+\frac{f^2(k-1)^3 x^{2\epsilon}}m\right)\right\rceil,\\
t_r&=8fr+4+T_On_W-r.
\end{aligned}
$$

$m,k$ は偶数なので $r=k+m-1$ は奇数である。$n_W$ は8の倍数、$8fr+4$ は偶数なので、そこから奇数 $r$ を引いた $t_r$ は奇数である。$f\le4x^{2+8\epsilon}, k\le2x^{9/2+10\epsilon},m\ge x^{1/2-\epsilon/16}$ より

$$
\frac{f^2(k-1)^3 x^{2\epsilon}}m
\le128 x^{17+769\epsilon/16}.
$$

指数は $4+16\epsilon+27/2+30\epsilon+2\epsilon-1/2+\epsilon/16=17+769\epsilon/16$ である。$f\le4x^{17}$ と $m\le k$（十分大きな $x$）、$r\le2k\le4x^{9/2+10\epsilon}$ を使えば

$$
n_W\le8+10r(4x^{17}+128x^{17+769\epsilon/16})
\le8+5280x^{43/2+929\epsilon/16}.
$$

指数は $\epsilon<1/52$ より $22.625$ 未満である。$T_O\le2x^{377}$、$fr=O(x^7)$ から $t_r=O(x^{399.625})$、従って十分大きな $x$ で $t_r\le x^{400}-1$。切断次数の400はこの比較に必要である。

集合 $T\subset H$ は単なる大きな集合ではない。原稿の tops は

$$
\delta_1 n/2\le |T|\le 2\delta_1n
$$

となり、$A_0$ の剰余類への配分と悪い素数軌道の重み付き個数を同時に制御する。各剰余類 $C$ の選択点数を $N_C$ とすれば

$$
|N_C-|T|\lambda_C|\le x^{-1+\epsilon}|T|,
\qquad
\lambda_C=\begin{cases}
4/(3o+1)&C=A_0,\\
3/(3o+1)&C\ne A_0.
\end{cases}
$$

全剰余類での係数の総和は1である。

指定する有限素数集合 $\mathcal P$ の各軌道を生成する $h_p$ の位数が $x^{\epsilon/4}$ 以上、窓長 $L_{2,p}$ が $400\log x$ 以下とする。悪い軌道上の選択点数を $\beta_p(T)$ とすると、原稿の tops はさらに

$$
\sum_{p\in\mathcal P}\frac{\log p}{p}\beta_p(T)
\le4C_b x^{-2}\delta_1n\sum_{p\in\mathcal P}\frac{\log p}{p}
$$

を与える。ここで良い軌道とは原稿の goodorbit の局所個数制限と指定セル配列を満たす軌道である。

$T_2\subset A_0$ は小係数の三点関係を避けるBehrend型集合であり、次の入力を使う。

$$
|T_2|\ge \frac{n}{o L_w}\exp(-36\sqrt{\log(n/o)\log L_w}).
$$

$L_w$ は対数程度、$n$ は多項式程度に増える。位数 $o$ は固定されている。下界を $n$ で割ったものの対数は

$$
-\log(o L_w)-36\sqrt{\log(n/o)\log L_w}
=-O(\log\log x+\sqrt{\log x\log\log x}).
$$

右辺を $\log x$ で割った値は0へ収束する（ここでの小さいオーダーと文字の位数 $o$ は別物）。従って $|T_2|\ge nx^{-\epsilon}$ がやがて成立する。

補助素数 $g_0,g_1$ は $[(kb)^8,2(kb)^8]$ にあり、主分裂の条件と悪い素数集合の非交差を課す。原稿の (C9) はray classの素数定理であって固定法の冪の定理ではない。

$Q=Q_Sqd$（$Q_S$ は導手の $qd$ と互いに素な部分）とすると、必要な範囲は

$$
\log(4dQ^2)\le c\sqrt{\log X}.
$$

$X=(kb)^8$ を代入すれば $\sqrt{\log X}$ は $x^{\epsilon/2}$ 程度である。一方、

$$
\log(4dQ^2)=O(x^{\epsilon/5}\log^2x)
$$

なので、この範囲に入る。

ここで主分裂とは $g=\pi\bar\pi$ を満たす $\pi\in\mathcal O_K$ が $\pi\equiv1\bmod Q$ となることをいう。(C9) は $e^{-c\sqrt{\log X}}\le h\le1$ に対して区間 $(X,X(1+h)]$ の個数下界

$$
\frac{c'hX}{(4dQ^2)^{A_1}\log X}
$$

を与える。$h=1$ を選ぶと分母の対数は $o(\log X)$ なので候補は $X^{9/10}$ 個以上ある。

悪い素数集合の非交差を確認する。

$B_r(g)$ は $g$ と、$1\le j\le r$ のある整数 $j$ で $\ell^{4v}>g^j$ ($v=v_\ell(g^j-1)$) となる素数 $\ell$ の集合とする。

各 $j$ について四つの異なる素数が条件を満たすと、それぞれの $\ell^v$ の積が $g^j$ を超えながら $g^j-1$ を割るので矛盾する。

よって $|B_r(g)|\le3r+1$。

逆に $\ell,j$ を固定し $\ell^u>X^{j/4}$ となる最小の $u$ を取ると、悪い条件を満たす $g$ は $g^j\equiv1\bmod\ell^u$ を満たす。

[原始根が存在する法の分類](../../NT/NT2/index.md#thm-nt2-primitive-root-classification) により奇素数冪の単数群は巡回群であり、2冪の場合は第6節の5と符号の計算から高々位数2の群と巡回群の直積となる。

巡回群の位数を $D$、生成元を $v$ とすると $(v^a)^j=1$ は $ja\equiv0\pmod D$ と同値で、解は $\gcd(j,D)\le j$ 個である。

2冪の場合は符号の高々2通りを掛けるので、いずれの場合も解は高々 $2j$ 類である。

各類に区間 $[X,2X]$ で高々 $X/\ell^u+1\le X^{3/4}+1$ 個の整数がある。

$j=1,\ldots,r$ について足すと $\sum_{j=1}^r2j=r(r+1)\le2r^2$ である。定義に含まれる $g=\ell$ の高々1個も足すと、$\ell$ が悪い集合に入る $g$ の個数は高々 $1+2r^2(X^{3/4}+1)$。

先に一つ $g_1$ を選ぶと衝突する候補の数は

$$
(3r+1)(1+2r^2(X^{3/4}+1))<X^{9/10}
$$

となる。最後は $r$ が $x$ の多項式程度で、$X^{3/20}$ はその任意の冪より速く増えるからである。従って衝突しない $g_0$ が選べる。

三つの別の補助素数は Linnik の定理（$p\equiv1\bmod M,\ p\le M^{A}$、絶対定数 $A$）を $M=15Q,\ Mp_1,\ Mp_1p_2$ に順に適用する。

第二の素数は $Mp_1$ より大きく、第三は $Mp_1p_2$ より大きい。

各上界は順に $M^A,\ M^{A(1+A)},\ M^{A(1+A)^2}$ であり、三つが相異なることと共通上界が得られる。

これらの引用の役割は、重みを決めた後の有限素点の条件を実現することである。

## 8. 節点の合同調整

整数 $a_t,b_t$ を $a\le a_t\le a+a/(kx^{13})$、$b'\le b_t\le(1+x^{-2})b'$ に取る。区間長はいずれも指数的増加が分母の多項式を上回るので1以上となる。

$\Phi$ は $\sqrt{-d}$ を固定する埋め込みの群とする。

第6節のGalois群の二つの $\mathbb Z/2\mathbb Z$ 座標を順に $\sqrt{-d},\sqrt{-q}$ の符号（0が固定、1が反転）とする。この節では $H,A_0$ を加法記法で書き、$T_2+u_0=\{h+u_0:h\in T_2\}$ とする。$\Phi$ は第一座標0の元全体である。

$u_0\in A_0$ を固定し、top は $(0,0,t)$ ($t\in T$)、thick は $(0,1,h)$ ($h\in T_2+u_0$)、その他を thin と分類する。第二座標が異なるので top と thick は互いに素であり、三分類は重複しない。

$\mu(E)$ を $E$ 内の1の冪根全体の群とし、位数を $w$、生成元を $\zeta$ とする。

有限次数の数体内の1の冪根は有限個であり（位数 $a$ の根があれば $\varphi(a)\le[E:\mathbb Q]$、後述の $\varphi(a)\ge\sqrt{a/2}$ で $a$ が有界）、[体の乗法群の有限部分群は巡回群](../../NT/NT2/index.md#thm-nt2-finite-subgroup-cyclic) により生成元が存在する。

$\rho(\zeta)=\zeta^{c_\rho}$ と書けば $\rho$ は自己同型なので $\rho(\zeta)$ も位数 $w$ を持つ。

$\zeta^c$ の位数は $w/\gcd(w,c)$ だから $c_\rho$ は法 $w$ の単元である。

各 $\rho$ に割り当てる第 $j$ の整数節点を $v_{\rho,j}$ と書く。1の冪根上で積が1になる条件は生成元で確認すれば十分であり、

$$
\prod_{\rho\in\Phi}\rho(\zeta)^{v_{\rho,j}}
=\zeta^{\sum_{\rho\in\Phi} c_\rho v_{\rho,j}}=1
\ \Longleftrightarrow\
\sum_{\rho\in\Phi}c_\rho v_{\rho,j}\equiv0\pmod w.
$$

このように乗法の条件を整数の合同に翻訳する。

$\sum_{\rho\in\Phi}c_\rho\equiv0\bmod w$ が必要である。

これを確認する。

$d$ は $N$ に一回だけ現れる。円分体の $d$ 上の [惰性群](../../ANF/ANF13/index.md#def-anf13-inertia) は法 $N_1q$ で1となる単数の群である（$d$ 次円分体は完全分岐、残りの円分体は $d$ で不分岐）。

これを第6節の商へ写すと法 $d$ の平方部分群による商となるため、$E$ の $d$ 上の惰性群は位数2で、その非自明元は $\sqrt{-d}$ の符号だけを変える。

$d\mid w$ なら $\mathbb Q(\zeta_d)$ の分岐指数 $d-1$ が2を割ることになり、$d\ge7$ に矛盾する。

惰性元が $\zeta$ を別の根に移すならその比 $\eta\ne1$ は $d$ 上の素イデアルで1に合同となる。

しかし $1-\eta$ は

$$
\prod_{\xi^w=1,\ \xi\ne1}(1-\xi)=w
$$

を割るため $d\mid w$ となり矛盾する。よって

惰性元は根の群を固定する。

複素共役と惰性元との積は $\sqrt{-d}$ の符号を二度反転するので $\Phi$ に属する。また $\sqrt{-q}$ の符号を反転するので非自明であり、可換Galois群の二つの位数2の元の積だから位数2である。惰性元は根を固定し複素共役は根を逆元に移すので、この積も根を逆元に移す。

この位数2の元を $\nu$ とすると $\rho\mapsto\rho\nu$ は $\Phi$ 上の固定点を持たない対合であり、$\rho(\zeta)\rho\nu(\zeta)=\rho(\zeta)\rho(\zeta^{-1})=1$ となる。

二元の組について掛け合わせると $\prod_{\rho\in\Phi}\rho(\zeta)=\zeta^{\sum_\rho c_\rho}=1$ となり、所望の合同を得る。

<a id="prop-rhp30-nodes"></a>

<!-- formal-statement-start -->
> **命題（共通刻みの節点の合同調整）**
>
> 有限非空集合 $\Phi$、整数 $w\ge2$、法 $w$ の単元 $c_\rho$ が

$$
\sum_{\rho\in\Phi}c_\rho\equiv0\pmod w
$$

> を満たすとする。整数 $B_\rho$ と正の偶整数 $h_0$、指定点 $\rho_*\in\Phi$ を取る。
>
> ある整数 $0\le u<w$ を選び $B_{\rho_*}$ だけを $u$ 増加させると、全正整数 $j$ で

$$
v_{\rho,j}=B_\rho+(j-1/2)h_0\in\mathbb Z,\qquad
\sum_{\rho\in\Phi}c_\rho v_{\rho,j}\equiv0\pmod w
$$

> となる。
<!-- formal-statement-end -->

### 証明の見取り図

第一節点の合同を一つの単元係数で解き、全節点への共通移動で合同が保存されることを確認する。

<!-- proof-start -->
### 証明

$R=\sum c_\rho(B_\rho+h_0/2)$ と置く。$c_{\rho_*}$ は単元なので $u$ を $-c_{\rho_*}^{-1}R$ の最小非負剰余とすれば第一節点の和は $R+c_{\rho_*}u\equiv0$。第 $j$ 節点との差は $(j-1)h_0\sum c_\rho$ であり法 $w$ で0である。$h_0$ が偶数なので全節点は整数である。
<!-- proof-end -->

$h_0=2\lceil x^{402}\rceil$ とし、初期 $B_\rho$ を top では $b_t+\lfloor b'/x\rfloor$、thick では $\lceil b\rceil$、thin では $\lceil b'/(xn)\rceil$ と取る。

$T_2$ は非空なので thick の一点を [共通刻みの節点の合同調整](#prop-rhp30-nodes) の指定点にできる。

1の冪根の個数の上界を確認する。

$$
\varphi(w)\le[E:\mathbb Q]=4n,\qquad
\varphi(w)\ge\sqrt{w/2}.
$$

[φ 関数の積公式](../../NT/NT2/index.md#prop-nt2-totient-formula) を素数冪に適用する。素数冪ごとの比は次の通りである。

$$
\varphi(p^a)/\sqrt{p^a}=p^{a/2-1}(p-1)
$$

この比は2以外で1以上、2で $1/\sqrt2$ 以上である。素数冪ごとの比を掛け合わせると所望の下界が従う。従って $w\le32n^2$ である。

以下は実際に使う $m$ 個の節点、すなわち $1\le j\le m$ に限る。共通移動は $0<(j-1/2)h_0<mh_0$ である。

thick の調整量は整数 $0\le u<w$ なので $\lceil b\rceil+u\le b+w$。

thin では $\lceil b'/(xn)\rceil\le b'/(xn)+1$、top では $b_t+\lfloor b'/x\rfloor\le(1+x^{-2}+x^{-1})b'$。従って節点の範囲は次の通りとなる。

$$
\begin{aligned}
b&\le v_{\rho,j}\le b+w+mh_0 &&(\text{thick}),\\
0&<v_{\rho,j}\le b'/(xn)+1+mh_0 &&(\text{thin}),\\
v_{\rho,j}&\le(1+x^{-2}+x^{-1})b'+mh_0 &&(\text{top}).
\end{aligned}
$$

$mh_0$ は多項式程度、$b'$ はそれより速く増えるので thin と top は $2b'$ 以下である。さらに

$$
6f(x+1)(w+mh_0)\le b/x
$$

がやがて成立する。実際、$f\le4x^{2+8\epsilon}$、$w\le32n^2$、$m\le2\sqrt x$、$h_0\le2x^{402}+2$ より左辺は固定冪の多項式で抑えられる。

一方 $b/x=e^{x^\epsilon}/x$ は任意の固定冪より速く増える。

$t_r\le x^{400}-1$ から $h_0/2\ge x^{402}\ge(x^{400}+2)/2\ge(t_r+3)/2$ も十分大きい $x$ で成立する。ここまでで確認したのは節点の範囲、根の群との合同、およびこの切断次数との比較である。

### 元の形式証明のブロック長との違い

[Adriazolaの後続稿のRemark 7.1に関する記録](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/JustRH/RESEARCH_STATUS.md) が指摘するように、この節点幅だけでは元の形式証明の標準的な鎖の条件を満たさない。

原版の [szRow_nodeGap_blockLength](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SzRowNodeGapBlockLength.lean) が与える四つの比較のうち、第一は

$$
4T_O^2+2t_r\le h_0
$$

である。ここで $t_r$ は非負の切断次数である。$T_O=\lceil x^{377}\rceil$ としたので、左辺は $4x^{754}$ 以上。一方、$h_0=2\lceil x^{402}\rceil$ は $2x^{402}+2$ 以下である。$x\ge2$ では

$$
2x^{402}+2\le 4x^{402}<4x^{754}.
$$

従って第一の比較だけでも成立しない。

代わりに固定指数 $c_h$ を用いて $h_0=2\lceil x^{c_h}\rceil$ とする。$c_h=754$ でも $x\ge2$ では $2x^{754}+2<4x^{754}$ なので不足する。$c_h=755$ とする。上で得た切断次数の評価から、十分大きい $x$ に対し $t_r\le Cx^{399.625}$ を満たす固定定数 $C>0$ がある。また $T_O\le x^{377}+1$ なので

$$
\frac{4T_O^2+2t_r}{2x^{755}}
\le\frac{2}{x}(1+x^{-377})^2+Cx^{-355.375}
\longrightarrow0.
$$

よって十分大きい $x$ で第一の比較が成立する。指数を任意の固定値に増やしても、節点調整の移動量は固定冪で抑えられるため、先ほどの指数関数的な尺度との比較は維持できる。

ただし原版の同じ宣言には、別の三つのブロック長評価も含まれる。補助パラメータの上界をそろえた原版の nodeGap_blockLength_poly は $x^{1000}\le h_0$ を十分条件として使用する。第一の比較だけを満たすことと、四つの比較を同一のデータで満たすことは異なる。また原版の十分条件を選んでも、鎖・周期写像・局所利得の全ての条件が自動的に成立するわけではない。

このように、ここでの節点の合同調整と範囲の証明は有効だが、固定稿の402という指数を原版の全ブロック長条件に流用できない。保型形式の存在と主不等式には、選んだ幅を全ての構成で共有した追加の論証が必要である。

## 9. 演習と詳細解答

<a id="ex-rhp30-a1"></a>
### A1. 最小冪と最小倍数
- Level: A

$x=100$ の $m$ と、144を厳密に超える最小の18の倍数を求めよ。

<!-- solution-start -->
$\sqrt{100}=10$、$8<10\le16$ なので $m=16$。$18(144/18+1)=162$ が最小倍数である。
<!-- solution-end -->

<a id="ex-rhp30-a2"></a>
### A2. 球面
- Level: A

位取りの底6で桁 $(1,2),(2,1)$ を整数化し、平均の二乗長を比較せよ。

<!-- solution-start -->
[球面からの合同回避集合](#prop-rhp30-sphere) の桁表示では整数は $1+2\cdot6=13,\ 2+1\cdot6=8$。二乗長はともに5。平均 $(3/2,3/2)$ の二乗長は $9/4+9/4=9/2<5$ である。
<!-- solution-end -->

<a id="ex-rhp30-a3"></a>
### A3. 素数窓
- Level: A

$h=3,W=2,L_b=20$ のとき第4節の四つの対数区間を書け。

<!-- solution-start -->
[類群による素数対の選択](#prop-rhp30-prime-pair) へ使う素数窓では $10L_b=200,\ 2W=4$。区間は $[200,202],[204,206],[208,210],[212,214]$。最後の端点も $11L_b=220$ 以下なので互いに離れた四区間が収まる。
<!-- solution-end -->

<a id="ex-rhp30-a4"></a>
### A4. 合同の調整
- Level: A

$w=8$、係数 $(3,5)$、初期値 $(1,2)$、$h_0=6$ とし、第一点を調整せよ。

<!-- solution-start -->
[共通刻みの節点の合同調整](#prop-rhp30-nodes) の仮定を確認する。3と5は8と互いに素で、係数和は8、$h_0$ は正の偶数である。

第一節点は $(4,5)$、$R=3\cdot4+5\cdot5=37\equiv5$。

$3\cdot3=9\equiv1\pmod8$ なので $u\equiv-15\equiv1$。

第一節点は $(5,5)$、和40。第二節点は $(11,11)$、和88で、両方8の倍数である。
<!-- solution-end -->

<a id="ex-rhp30-b1"></a>
### B1. 法の大きさと固定する指数
- Level: B

$y=\log x\ge2,\ s\le32y$ のもとで $q_2^2\le W^n$ を保証する $n$ の十分条件を導け。

<!-- solution-start -->
$2(s+6)\le64y+12\le70y$。従って $\log q_2^2\le70y\log(q_0d)$。一方 $n\log W=n\epsilon y/6$。$n\ge420\log(q_0d)/\epsilon$ を先に固定すれば大小関係が成立する。$n$ を $x$ と共に増やすと $(5184y)^n\le W$ の証明には使えない。
<!-- solution-end -->

<a id="ex-rhp30-b2"></a>
### B2. 固定体の次数
- Level: B

自明文字、$e=3,q=7,d=23$ の体を [Host fieldの次数](#prop-rhp30-host) で求めよ。

<!-- solution-start -->
$M_\psi=o=1,N_1=32$。

単元群の位数は16、$U_1=\{1,-1\}$ なので $|H|=8$。

$A_0=H$、$c=1$。

$5^2=25\equiv-7\pmod{32}$、$5^4\equiv49\equiv17\pmod{32}$ は $\pm1$ ではなく、$5^8\equiv17^2\equiv1\pmod{32}$。また $q,d$ はともに3 mod 4の相異なる素数で32と互いに素なので、命題の仮定を満たす。

よって商の位数は8であり $[E:\mathbb Q]=4\cdot8=32$。

この例は体の構成のみを検証し、stage1の条件まで満たす例ではない。
<!-- solution-end -->

<a id="ex-rhp30-b3"></a>
### B3. 窓の切断次数
- Level: B

$\theta=2$、$Z\ge2^{400}$ で [Selmer窓の尺度移行](#prop-rhp30-window) の二つの比較を確認し、$Z=2,x=4$ でどちらが壊れるか示せ。

<!-- solution-start -->
$y=x/2$ について $Z\le y\le\sqrt2 Z^{3/2}\le Z^2$。$x^{400}=2^{400}y^{400}\le y^{401}$ は $y\ge2^{400}$ による。$Z=2,x=4$ なら $y=2\in[2,4]$ だが $\lfloor x^{400}\rfloor=2^{800}>2^{401}=\lfloor y^{401}\rfloor$ なので切断次数の比較は壊れる。区間包含だけでは総費用を移せない。
<!-- solution-end -->

<a id="ex-rhp30-b4"></a>
### B4. 共通移動の失敗
- Level: B

$w=5$、係数 $(1,1)$、初期値 $(0,0)$、$h_0=2$ とする。[共通刻みの節点の合同調整](#prop-rhp30-nodes) の係数和の仮定が必要なことを示せ。

<!-- solution-start -->
係数はともに単元で、刻み2は正の偶数だが、係数和2は法5で0ではない。

初めは節点 $(1,1)$、和2。第一点を3増加させると $(4,1)$、和5となる。

第二節点は $(6,3)$、和9で5の倍数ではない。

共通移動による和の増分は $2(1+1)=4$ であり、係数和が0 mod 5でないため合同が保存されない。
<!-- solution-end -->

<a id="ex-rhp30-c1"></a>
### C1. 尺度の統合
- Level: C

固定法の構成で $f=\varphi(q_0)|\Phi_a|$ とする。$f(\log b)^5/(m|\Phi_b|)$ を $x$ で評価せよ。また一点のSelmer評価から窓全体の評価を得られるか説明せよ。

<!-- solution-start -->
疎集合の下界より $|\Phi_a|/|\Phi_b|\le\log b$。 [整数尺度の構成](#prop-rhp30-scales) から $m\ge\sqrt x$、$\log b\le x^\epsilon+1\le2x^\epsilon$。従って

$$
\frac{f(\log b)^5}{m|\Phi_b|}
\le\frac{\varphi(q_0)(\log b)^6}{m}
\le64\varphi(q_0)x^{-1/2+6\epsilon}.
$$

指数の6は5に集合の比の1が加わったものである。固定法では $6\epsilon<6/100<1/2$ なので右辺は0に収束する。

$q_0,d,\epsilon$ を先に固定した構成では各十分大きい整数 $x$ にデータを作る。

他方、変動法の再構成稿では $Y_0,q,d$ を先に固定した上で窓を選ぶ。

一点の評価では別の $x$ の費用は制御されず、[Selmer窓の尺度移行](#prop-rhp30-window)の全点の仮定は得られない。

二つの量化順を交換してはいけない。
<!-- solution-end -->

## 10. 次への接続

ここまでで固定法の構成では整数尺度、疎集合、主レベルと補助レベルを、再構成稿では体と窓、重みと節点を整合させた。深い素数窓・疎集合の位数計算・ray class評価・Selmer窓の存在はそれぞれの入力と適用条件を区別した。次講は七つの会計条件からTheorem Aを得る論証を扱う。
