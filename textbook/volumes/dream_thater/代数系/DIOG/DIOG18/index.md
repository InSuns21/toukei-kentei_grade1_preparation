# DIOG18 切断計数と判別式

[DIOG17の計数関数](../DIOG17/index.md#def-diog17-proximity-counting) は、素点で因子と出会った回数に相当する接触重複度を全部数えました。例えば2進で $2^{20}$ と $2$ は同じ素数で零に近づきますが、前者の重複度は20、後者は1です。今回は重複を除いて出会った素点だけを数える量を作ります。また点の定義体が変わる場合に、数体の分岐を測る判別式をどのように正規化するかを学びます。

## 1. 接触した素点だけを数える

数体 $K$、有限拡大 $F/K$、全無限素点を含む有限集合 $S$ と、射影空間上の整数係数斉次多項式 $G$ による固定した因子 $D$ を取ります。

$P$ は因子の台の外の $F$ 上の点です。

$v$ は $F$ の有限素点、$\kappa_v$ は剰余体、$S_F$ は $S$ の上の素点全体とします。

[有限素点での接触重複度](../DIOG17/index.md#def-diog17-local-contact) は $i_v\ge0$ で、最大座標で割った後の $G$ の規格化付値です。対数は底2とします。

$G$ の高い冪を取っても還元が零になる素点は変わりません。そこで $i_v$ の値を1で切り、分岐指数を含む絶対値の規格化ではなく整数値付値を切ります。

<a id="def-diog18-truncated-counting"></a>

<!-- formal-statement-start -->
> **定義（切断計数関数）**
>
> 数体 $K$ の有限拡大 $F$、全無限素点を含む $K$ の素点の有限集合 $S$、非零整数係数斉次多項式 $G$（正次数）による因子 $D$ と台の外の点 $P\in\mathbb P^n(F)$ を取る。$S_F$ を $S$ の上の素点集合、$i_v$ をこの模型の接触重複度、$\kappa_v$ を有限素点の剰余体とし、切断計数関数を

$$
N_{D,S}^{(1)}(P;F)
=\frac1{[F:\mathbb Q]}\sum_{v\notin S_F}
\min(1,i_v(P,D))\log_2|\kappa_v|
$$

> とする。定義体 $F$ は明示的に固定する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog18-truncated-counting -->
**定義の確認**：$F=\mathbb Q$、$S=\{\infty\}$、$G=Y$、$P=[1:72]$ とします。$G(P)\ne0$ であり、座標1がすべての有限素点で単元なので、[接触重複度の定義](../DIOG17/index.md#def-diog17-local-contact) ではそのまま $G(1,72)=72$ を評価できます。$72=2^3 3^2$ なので $i_2=3,i_3=2$、他は0です。剰余体の濃度は2と3で次数は1。切断すると $N^{(1)}=\log_2 2+\log_2 3=\log_2 6$ です。通常の $N=\log_2 72$ とは異なります。
<!-- definition-example-end -->

<a id="prop-diog18-truncation"></a>

<!-- formal-statement-start -->
> **命題（切断による重複の除去）**
>
> 数体 $K$ の有限拡大 $F$、全無限素点を含む有限集合 $S$、非零整数係数斉次多項式 $G$（正次数）による固定模型とその因子 $D$ の台の外の点 $P\in\mathbb P^n(F)$ を取る。通常の計数は次数 $\deg G$ の全単項式によるノルムで測る。このとき

$$
0\le N_{D,S}^{(1)}(P;F)\le N_{D,S}(P).
$$

> 右の等号が成り立つ必要十分条件は全 $v\notin S_F$ で $i_v\in\{0,1\}$ となることである。左の等号が成り立つ必要十分条件は $N_{D,S}=0$ である。正整数 $k$ に対し $G^k$ を用いる模型では切断計数は変わらない。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

各素点で $0\le\min(1,i_v)\le i_v$、係数 $\log_2|\kappa_v|/[F:\mathbb Q]$ は正です。[有限素点の計数と整数模型](../DIOG17/index.md#prop-diog17-contact-formula) を用い有限和を取れば不等式が出ます。右辺との差は $i_v\ge2$ のとき正で、それ以外は0です。

左辺は全 $i_v=0$ のときに限り零になります。$G^k$ の局所評価は $G(z)^k$ なので接触重複度は $ki_v$。

$i_v$ が非負整数、$k\ge1$ なら $\min(1,ki_v)=\min(1,i_v)$ です。
<!-- proof-end -->

$F=\mathbb Q$、原始整数座標 $P=[a:b]$、$G=XY(Y-X)$、$ab(b-a)\ne0$ では、正整数 $m$ の相異なる素因数の積を $\operatorname{rad}(m)=\prod_{p\mid m}p$ と書くと、$S=\{\infty\}$ で

$$
N^{(1)}=\log_2\operatorname{rad}(|ab(b-a)|).
$$

例えば $a=9,b=8$ なら $|ab(b-a)|=72$ で、$N^{(1)}=\log_2 6$、$N=\log_2 72$ です。後の三点直線の不等式では、この重複を除いた量が重要になります。

## 2. 定義体を拡大すると何が変わるか

$E/F$ を有限拡大とし、$u$ を $v$ の上の有限素点とします。[局所拡大の分岐指数・剰余次数](../../ANF/ANF11/index.md#def-anf11-e-f) を相対拡大 $E_u/F_v$ に適用します。相対分岐指数 $e(u/v)$ は $F_v$ の一様化元を $E_u$ の整数値付値で測った値です。相対剰余次数 $f(u/v)=[\kappa_u:\kappa_v]$ は剰余体の拡大次数です。

有理素数 $p$ に対する分岐指数を $e_u,e_v$、剰余次数を $f_u,f_v$ とします。$F$ の一様化元の付値が $e(u/v)$ 倍になるので、分岐指数は

$$
e_u=e(u/v)e_v
$$

となります。剰余体の拡大では、下の拡大の基底と上の拡大の基底の全ての積が全拡大の基底となるため、

$$
f_u=f(u/v)f_v
$$

です。[局所重みの定義](../DIOG1/index.md#def-diog1-place-weight) で用いる局所次数を $n_v=e_v f_v$、$n_u=e_u f_u$ とすると

$$
n_u=e_u f_u=e(u/v)f(u/v)n_v.
$$

[数体拡大における局所重みの保存](../DIOG1/index.md#thm-diog1-weight-refinement) の等式に代入し、正の $n_v$ で割ると

$$
\sum_{u\mid v}e(u/v)f(u/v)=[E:F]
$$

を得ます。

<a id="thm-diog18-extension"></a>

<!-- formal-statement-start -->
> **定理（切断計数の定義体依存性）**
>
> 数体の塔 $K\subseteq F\subseteq E$（有限拡大）、$K$ の全無限素点を含む有限集合 $S$、非零整数係数斉次多項式 $G$（正次数）で定めた固定模型の因子 $D$ と $P\in\mathbb P^n(F)\setminus |D|$ を取る。このとき

$$
N_{D,S}^{(1)}(P;E)\le N_{D,S}^{(1)}(P;F).
$$

> 等号が成立する必要十分条件は、$i_v>0$ である全 $v\notin S_F$ の上で全相対分岐指数が1となることである。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

絶対値は延長されるので $F$ で選んだ最大座標は $E$ でも最大です。$G(z)\in F^\times$ を $\pi_v^r a$（$r=\operatorname{ord}_v(G(z))$、$a$ は局所単元）と書きます。$a$ は拡大後も単元であり、$\operatorname{ord}_u(\pi_v)=e(u/v)$ なので
$$
\operatorname{ord}_u(G(z))=r e(u/v)=e(u/v)\operatorname{ord}_v(G(z)).
$$
よって $i_u=e(u/v)i_v$ で、$i_u>0$ と $i_v>0$ は同値です。剰余体の濃度は $|\kappa_u|=|\kappa_v|^{f(u/v)}$ です。

$i_v>0$ の素点一つについて、$E$ での寄与の和は

$$
\frac{\log_2|\kappa_v|}{[E:\mathbb Q]}
\sum_{u\mid v} f(u/v).
$$

全ての相対分岐指数は1以上です。第2節の和の等式と合わせると

$$
\sum_{u\mid v}f(u/v)\le\sum_{u\mid v}e(u/v)f(u/v)=[E:F].
$$

等号は全 $e(u/v)=1$ の場合に限ります。$[E:\mathbb Q]=[E:F][F:\mathbb Q]$ で割ると元の寄与以下です。$i_v=0$ なら両方零です。$S$ の外の全素点で足し合わせれば結論が出ます。
<!-- proof-end -->

例えば $P=[1:2]$、$G=Y$、$S=\{\infty\}$ では有理数体上で切断計数は1です。$E=\mathbb Q(\sqrt2)$ に拡大すると2の上は分岐指数2、剰余次数1の一素点です（[二次体の分裂判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting)）。

通常の接触は $i_u=2$ で、通常の計数は $2/2=1$ のままですが、切断計数は $1/2$ です。代数的点の切断計数を用いる際は、座標比が生成する最小の定義体 $K(P)$ など、どの体を使うかを固定します。

## 3. 分岐の大きさと異なる

切断計数では分岐した上の素点の重みが減りました。分岐そのものを測るには数体の判別式が使えます。[基底の判別式](../../ANF/ANF2/index.md#def-anf2-basis-discriminant) は基底の積の跡を並べた行列の行列式です。[数体の判別式](../../ANF/ANF2/index.md#def-anf2-field-discriminant) $\Delta_F$ は整数基底で測った値です。

相対拡大 $F/K$ の場合、整数環が大域的に自由加群とは限りません。そこで各有限素点 $v$ の完備化 $F_v$ と、その下の素点 $q$ の $K_q$ を用います。

[体の跡](../../ANF/ANF1/index.md#def-anf1-trace-pairing) $\operatorname{Tr}_{F_v/K_q}$ は、元による乗法を $K_q$ 線形写像として見たトレースです。局所整数環を $A=\mathcal O_{K_q}, B=\mathcal O_{F_v}$ とします。

既習の [余異なる・異なる](../../ANF/ANF11/index.md#def-anf11-codifferent) をこの相対拡大に適用します。

$$
B^\vee=\{x\in F_v:\operatorname{Tr}_{F_v/K_q}(xB)\subseteq A\},
\qquad
\mathfrak D_{v/q}=(B^\vee)^{-1}.
$$

相対局所拡大でも整数環 $B$ は $A$ 上有限自由です。

理由は、整な原始元 $\eta$ を選んだ冪基底の $A$ 線形包 $A[\eta]$ とその跡双対の間に $B$ が挟まれるからです。実際、整元の積の跡は整であり、跡行列は標数0の分離拡大なので非退化です。冪基底の跡双対は逆行列で表される有限自由加群です。

$A$ は離散付値環なのでその部分加群は有限自由で、冪基底を含むため階数は $[F_v:K_q]$ です。これは [局所体の整数環が有限自由になる証明](../../ANF/ANF11/index.md#thm-anf11-local-dvr) と同じ構成を相対拡大に適用したものです。

$B^\vee$ は非退化な跡形式に関する双対加群であり、$B$ を掛けても閉じています。実際、$x\in B^\vee,b,b'\in B$ なら $\operatorname{Tr}(xb b')\in A$ です。有限生成で分母を払えるので、非零分数イデアルです。

実際、$B$ の $A$ 基底を $b_1,\ldots,b_r$ とし、$r=[F_v:K_q]$、跡行列を $T_{ij}=\operatorname{Tr}_{F_v/K_q}(b_i b_j)$ とします。任意の $x=\sum_j x_j b_j$（$x_j\in K_q$）が跡双対に入るためには、各基底元 $b_i$ との積の跡が $A$ に入れば十分です。跡の線形性から
$$
\operatorname{Tr}_{F_v/K_q}(b_i x)=\sum_{j=1}^r T_{ij}x_j.
$$
係数列を $\boldsymbol x=(x_1,\ldots,x_r)^{\mathsf T}$ とすると、条件は $T\boldsymbol x\in A^r$ です。非退化な跡形式により $T$ は可逆なので、双対加群の係数全体は $T^{-1}A^r$ となります。$B$ の元同士の積は整で、[整元の跡](../../ANF/ANF1/index.md#lem-anf1-integral-trace) と同じ理由でその跡も $A$ に入るので $B\subseteq B^\vee$ です。

従って逆イデアル $\mathfrak D_{v/q}$ は整イデアルであり、$B$ は離散付値環なので $\mathfrak D_{v/q}=\mathfrak m_v^{d_v}$ と書けます。$d_v\ge0$ を異なる指数とします。

ここで完備化による積への分解を確認します。$\mathfrak p_q$ の $\mathcal O_F$ での素イデアル分解を $\prod_{v\mid q}\mathfrak p_v^{e(v/q)}$ とします（[素イデアル分解](../../ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization)）。各冪を取ると異なる素イデアルの冪は互いに素なので、中国剰余定理により

$$
\mathcal O_F/\mathfrak p_q^m\mathcal O_F
\simeq\prod_{v\mid q}\mathcal O_F/\mathfrak p_v^{m e(v/q)}.
$$

$m$ を増やして逆極限を取ると、右辺は各素点での完備整数環 $B$ の積です。

左辺は $\mathcal O_F$ の $\mathfrak p_q$ での完備化であり、局所化した有限自由 $\mathcal O_{K,\mathfrak p_q}$ 加群の基底ごとに完備化すれば $\mathcal O_F\otimes_{\mathcal O_K}A$ となります。

$A$ の一様化元を逆にすれば $F\otimes_K K_q\simeq\prod_{v\mid q}F_v$ です。乗法写像の行列はこの積表示でブロック対角になるため、跡は成分ごとの跡の和です。

ほとんどすべての素点で $d_v=0$ となることを確認します。$F/K$ の原始元を整数倍して整な原始元 $\theta$ を選ぶと、冪基底の相対判別式 $\delta$ は非零の $K$ の整数です。

$q\nmid\delta$ では $A[\theta]$ の跡行列が単元行列式を持ち、跡双対は $A[\theta]$ 自身です。ここで $F\otimes_K K_q$ は各 $F_v$ の積、跡は成分の跡の和です。整数環の積は跡双対に含まれ、反対の包含は冪基底の整性から従います。

よってこの素点で各整数環の跡双対は自身、$d_v=0$ です。

<a id="def-diog18-relative-different"></a>

<!-- formal-statement-start -->
> **定義（相対異なると正規化判別式）**
>
> 数体の有限拡大 $F/K$ に対し、局所異なる指数 $d_v=\operatorname{ord}_v(\mathfrak D_{v/q})$ を用いて相対異なると相対判別式イデアルを

$$
\mathfrak D_{F/K}=\prod_{v\text{ finite}}\mathfrak p_v^{d_v},
\qquad
\mathfrak d_{F/K}=\operatorname{Norm}_{F/K}(\mathfrak D_{F/K})
$$

> とする。ここで相対イデアルノルムは $\mathfrak p_v\mapsto\mathfrak p_q^{f(v/q)}$ を積に拡張したものとする。対数正規化判別式を

$$
d_K(F)=\frac{\log_2|\mathcal O_K/\mathfrak d_{F/K}|}{[F:\mathbb Q]}
=\frac1{[F:\mathbb Q]}\sum_v d_v\log_2|\kappa_v|
$$

> とする。単位イデアルのノルムは1とする。また絶対根判別式を $\operatorname{rd}(F)=|\Delta_F|^{1/[F:\mathbb Q]}$ とする。
<!-- formal-statement-end -->

定義中の二つの $d_K(F)$ の式が一致する理由は、[素イデアル冪のノルム](../../ANF/ANF4/index.md#lem-anf4-prime-power-norm) と中国剰余定理によって

$$
|\mathcal O_K/\mathfrak d_{F/K}|
=\prod_q|\kappa_q|^{\sum_{v\mid q} f(v/q)d_v}
=\prod_v|\kappa_v|^{d_v}
$$

となるからです。

<!-- definition-example-start: def-diog18-relative-different -->
**定義の確認**：$F=\mathbb Q(\sqrt5)$、$K=\mathbb Q$ とします。[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) から $\theta=(1+\sqrt5)/2$ の冪基底が整数基底です。

まず整数基底 $(1,\theta)$ に関する [基底の判別式](../../ANF/ANF2/index.md#def-anf2-basis-discriminant) を計算します。$\theta$ の共役は $1-\theta$ なので跡は1、$\theta^2=\theta+1$ なので跡は3です。従って跡行列とその行列式は

$$
\begin{pmatrix}2&1\\1&3\end{pmatrix},
\qquad \Delta_F=2\cdot3-1^2=5.
$$

これは整数基底の行列式なので [数体の判別式](../../ANF/ANF2/index.md#def-anf2-field-discriminant) そのものです。根判別式は $\sqrt5$ です。

5以外の素数ではこの跡行列の行列式5が単元なので、先ほどの跡双対の判定により各局所整数環は自身の双対となり、異なる指数は0です。

[二次体の分裂判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) では5は一つの素点 $v$ に分岐し、$e=2,f=1$ です。従って $F_v/\mathbb Q_5$ は次数2であり、整数環は $\mathbb Z_5[\theta]$ です。

$\theta$ の最小多項式を $g(T)=T^2-T-1$ と書きます。ここで $T$ は多項式の変数であり、$g'(T)=dg/dT=2T-1$ はその形式微分です。$\theta$ を代入すると $g'(\theta)=2\theta-1=\sqrt5$ となります。[単項生成の整数環の異なる公式](../../ANF/ANF11/index.md#thm-anf11-monogenic-different) の仮定を満たすので、異なるは $(\sqrt5)$ です。

その整数値付値は $2\operatorname{ord}_v(\sqrt5)=\operatorname{ord}_v(5)=2$ より1で、剰余体は $\mathbb F_5$ です。従って相対異なるは5の上の素イデアル、相対判別式は $(5)$、$d_{\mathbb Q}(F)=\tfrac12\log_2 5$ です。根判別式から直接得た対数値とも一致します。
<!-- definition-example-end -->

## 4. 根判別式と相対項の関係

正規化判別式に現れる剰余体の重みは計数関数の重みと同じです。ただし計数では点と因子の出会い、判別式では体の拡大の異なる指数を数えます。

<a id="thm-diog18-discriminant"></a>

<!-- formal-statement-start -->
> **定理（根判別式の相対分解）**
>
> 数体の有限拡大 $F/K$ に対して

$$
\log_2\operatorname{rd}(F)
=\log_2\operatorname{rd}(K)+d_K(F).
$$

> 特に $K=\mathbb Q$ なら $d_{\mathbb Q}(F)=\log_2\operatorname{rd}(F)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

整数環の跡双対を用いて塔の異なるの積公式を導きます。絶対判別式の素数指数は跡行列の行列式の付値として回収します。

<!-- proof-start -->
### 証明

まず局所体の塔 $L/M/H$ を取ります。整数環を $C,B,A$ とします。$B$ は $A$ 上、$C$ は $B$ 上の有限自由加群です。$B$ の $A$ 基底を $b_i$、$C$ の $B$ 基底を $c_j$ とし、非退化な跡形式に関する双対基底を $b_i^*,c_j^*$ とします。従って

$$
\operatorname{Tr}_{M/H}(b_i b_k^*)=\delta_{ik},
\qquad
\operatorname{Tr}_{L/M}(c_j c_l^*)=\delta_{jl}.
$$

ここで $\delta$ は添字が等しいとき1、それ以外0です。積 $b_i c_j$ は $C$ の $A$ 基底です。跡の推移性（乗法行列を $M$ 基底で作り、各対角成分の $H$ 上の跡を取れば確認できます）から

$$
\operatorname{Tr}_{L/H}(b_i c_j b_k^*c_l^*)
=\operatorname{Tr}_{M/H}(b_i b_k^*\delta_{jl})
=\delta_{ik}\delta_{jl}.
$$

従って跡に関する双対加群は $b_k^*c_l^*$ の $A$ 線形包です。一方 $C^\vee_{L/M}$ は $c_l^*$ の $B$ 線形包、$B^\vee_{M/H}$ は $b_k^*$ の $A$ 線形包です。$B B^\vee_{M/H}=B^\vee_{M/H}$ より

$$
C^\vee_{L/H}=B^\vee_{M/H} C^\vee_{L/M}.
$$

分数イデアルの逆を取ると $\mathfrak D_{L/H}=\mathfrak D_{L/M}\mathfrak D_{M/H}C$ です。各素点に適用すれば

$$
d_{v/\mathbb Q_p}=d_{v/q}+e(v/q)d_{q/\mathbb Q_p}.
$$

次に $F/\mathbb Q$ の整数基底 $\omega_1,\ldots,\omega_n$ の跡行列 $T$ を取ります。

$p$ 進整数環上で跡に関する双対加群の係数は $T^{-1}\mathbb Z_p^n$ なので、元の格子 $\mathbb Z_p^n$（整数環の係数全体）との商の濃度は $p^{\operatorname{ord}_p(\det T)}$ です。理由は、離散付値環上で付値最小の非零成分を左上に移すと、それは全成分を割るので行・列の加減で同じ行と列の残りを零にできるからです。

残った小行列にも繰り返せば対角化でき、単元倍で対角成分を $p^{a_i}$ にできます。基本変形は格子指数を変えず、各一次元の商は $p^{-a_i}\mathbb Z_p/\mathbb Z_p$ で濃度 $p^{a_i}$ です。行列式の付値は $\sum_i a_i$ なので主張の指数になります。

完備化による素点分解 $\mathcal O_F\otimes\mathbb Z_p=\prod_{v\mid p}\mathcal O_{F_v}$ で、跡は各成分の跡の和です。従って跡に関する双対加群の商は各 $\mathfrak m_v^{-d_{v/\mathbb Q_p}}/\mathcal O_{F_v}$ の直積になります。

各段階商の元数は $|\kappa_v|$ なので

$$
\operatorname{ord}_p(\Delta_F)=\sum_{v\mid p} f(v/p)d_{v/\mathbb Q_p}.
$$

全素数で足し合わせると $\log_2|\Delta_F|=\sum_v d_{v/\mathbb Q_p}\log_2|\kappa_v|$ です。先ほどの塔の公式を代入し、$|\kappa_v|=|\kappa_q|^{f(v/q)}$ を使うと

$$
\log_2|\Delta_F|
=\sum_v d_{v/q}\log_2|\kappa_v|
+\sum_q d_{q/\mathbb Q_p}\log_2|\kappa_q|
\sum_{v\mid q}e(v/q)f(v/q).
$$

第2節で [数体拡大における局所重みの保存](../DIOG1/index.md#thm-diog1-weight-refinement) から導いた相対次数の公式を $F/K$ に適用すると、内側の和は $[F:K]$ です。$K$ にも絶対判別式の式を適用して、第二項は $[F:K]\log_2|\Delta_K|$ になります。

全体を $[F:\mathbb Q]$ で割れば定理が得られます。
<!-- proof-end -->

例えば $F=\mathbb Q(\sqrt2)$ の [整数基底](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) は $(1,\sqrt2)$ です。共役を足して

$$
\operatorname{Tr}(1)=2,\qquad
\operatorname{Tr}(\sqrt2)=0,\qquad
\operatorname{Tr}(2)=4
$$

を得ます。従って跡行列は対角成分2,4の対角行列で、$\Delta_F=8$ です。

[二次体の分裂判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) より2の上の素点は一つで、$e=2,f=1$ です。その整数値付値について

$$
\operatorname{ord}_v(2)=2,\qquad
2\operatorname{ord}_v(\sqrt2)=\operatorname{ord}_v(2)=2
$$

となります。局所次数は2、局所整数環は $\mathbb Z_2[\sqrt2]$ なので [単項生成の整数環の異なる公式](../../ANF/ANF11/index.md#thm-anf11-monogenic-different) を最小多項式 $T^2-2$ に適用できます。異なるは $(2\sqrt2)$ で、指数は

$$
d_v=\operatorname{ord}_v(2)+\operatorname{ord}_v(\sqrt2)=2+1=3
$$

です。

従って $d_{\mathbb Q}(F)=3/2$ です。切断計数での重みの減少 $1-1/2$ と、異なるの寄与 $3/2$ は別の量です。[単項生成の整数環の異なる公式](../../ANF/ANF11/index.md#thm-anf11-monogenic-different) では、最小多項式の導関数に現れる係数の付値も寄与します。

このため分岐指数だけでは異なる指数は決まりません。

次講では曲線の標準因子と対数標準因子を計算し、これらの算術量と比較する幾何学的な高さを準備します。

## 演習

指定がない場合、射影点の計算は基礎体・定義体を有理数体、ノルムを全単項式生成系によるものとします。有限素点の寄与を問う問題では、その素点は許された集合の外にあるとします。

<a id="ex-diog18-a01"></a>

### DIOG18-A01

- Level: A

$G=Y$、$P=[1:108]$、$F=\mathbb Q$、$S=\{\infty\}$ で $N,N^{(1)}$ を求めてください。

<!-- solution-start -->
**詳細解答**

$108=2^2 3^3$ なので接触は2と3です。[切断計数関数](#def-diog18-truncated-counting) により $N^{(1)}=\log_2 6$、通常の $N=2+3\log_2 3=\log_2 108$ です。
<!-- solution-end -->

<a id="ex-diog18-a02"></a>

### DIOG18-A02

- Level: A

$G=Y^4$、$P=[1:15]$、$S=\{\infty,3\}$ で二つの計数を求めてください。

<!-- solution-start -->
**詳細解答**

$15^4=3^4 5^4$ で3は除外するので $N=4\log_2 5$、[切断による重複の除去](#prop-diog18-truncation) から $N^{(1)}=\log_2 5$ です。
<!-- solution-end -->

<a id="ex-diog18-a03"></a>

### DIOG18-A03

- Level: A

$F$ の次数が4、有限素点の剰余体濃度が9、$i_v=2$ とするとき通常と切断の寄与を求めてください。

<!-- solution-start -->
**詳細解答**

[有限素点の計数と整数模型](../DIOG17/index.md#prop-diog17-contact-formula) と [切断計数関数](#def-diog18-truncated-counting) により、通常は $2\log_2 9/4=\log_2 3$。切断後は $\log_2 9/4=(\log_2 3)/2$ です。整数付値を1で切ってから重みを掛けています。
<!-- solution-end -->

<a id="ex-diog18-a04"></a>

### DIOG18-A04

- Level: A

$F=\mathbb Q(i)$ の根判別式と $d_{\mathbb Q}(F)$ を整数基底 $(1,i)$ から求めてください。

<!-- solution-start -->
**詳細解答**

$i$ の共役は $-i$ なので $\operatorname{Tr}(1)=2$、$\operatorname{Tr}(i)=0$、$\operatorname{Tr}(i^2)=-2$ です。[基底の判別式](../../ANF/ANF2/index.md#def-anf2-basis-discriminant) より跡行列の対角は2と-2、非対角は0、行列式は-4です。[根判別式の相対分解](#thm-diog18-discriminant) により $\operatorname{rd}(F)=4^{1/2}=2$、$d_{\mathbb Q}(F)=1$ です。
<!-- solution-end -->

<a id="ex-diog18-b01"></a>

### DIOG18-B01

- Level: B

次数4の拡大 $E/F$ で、接触のある素点 $v$ の上に $(e,f)=(2,1),(1,2)$ の二素点があるとします。切断計数の寄与の比を求めてください。

<!-- solution-start -->
**詳細解答**

次数公式は $2\cdot1+1\cdot2=4$。$i_v>0$ なら両方で切断後は1です。[切断計数の定義体依存性](#thm-diog18-extension) の計算より比は $(1+2)/4=3/4$。通常の計数の比は $(2\cdot1+1\cdot2)/4=1$ です。
<!-- solution-end -->

<a id="ex-diog18-b02"></a>

### DIOG18-B02

- Level: B

$F=\mathbb Q(\sqrt3)$ の整数基底 $(1,\sqrt3)$ から $\Delta_F$、根判別式、$d_{\mathbb Q}(F)$ を求め、2と3の異なる指数を求めてください。

<!-- solution-start -->
**詳細解答**

$\sqrt3$ の共役は $-\sqrt3$ なので $\operatorname{Tr}(\sqrt3)=0$、$\operatorname{Tr}(1)=2$、$\operatorname{Tr}(3)=6$ です。跡行列は対角成分2,6の対角行列で、行列式は12です。整数基底であるため [基底の判別式](../../ANF/ANF2/index.md#def-anf2-basis-discriminant) が体の判別式になります。根判別式は $\sqrt{12}$、対数正規化判別式は $\tfrac12\log_2 12=1+\tfrac12\log_2 3$。

2と3はいずれも [二次体の分裂判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) により一つの素点に分岐し $e=2,f=1$ です。

[単項生成の整数環の異なる公式](../../ANF/ANF11/index.md#thm-anf11-monogenic-different) を最小多項式 $g(T)=T^2-3$ に適用すると、異なるは $g'(\sqrt3)=2\sqrt3$ で生成されます。2の上では $\operatorname{ord}_v(2)=2$、$\operatorname{ord}_v(\sqrt3)=0$、3の上では $\operatorname{ord}_v(2)=0$、$2\operatorname{ord}_v(\sqrt3)=\operatorname{ord}_v(3)=2$ です。従って異なる指数は2の上で $2+0=2$、3の上で $0+1=1$ です。他では単元です。
<!-- solution-end -->

<a id="ex-diog18-b03"></a>

### DIOG18-B03

- Level: B

$K$ の根判別式が4、$[F:\mathbb Q]=6$、相対判別式の絶対ノルムが $2^6 3^3$ であるとします。$d_K(F)$ と $\operatorname{rd}(F)$ を求めてください。

<!-- solution-start -->
**詳細解答**

定義より $d_K(F)=(6+3\log_2 3)/6=1+\tfrac12\log_2 3$。[根判別式の相対分解](#thm-diog18-discriminant) より $\log_2\operatorname{rd}(F)=2+1+\tfrac12\log_2 3$、従って $\operatorname{rd}(F)=8\sqrt3$。これは与えた数値からの計算で、実際にその体が存在するという主張ではありません。
<!-- solution-end -->

<a id="ex-diog18-c01"></a>

### DIOG18-C01

- Level: C

$P=[1:8]$、$G=Y$、$S=\{\infty\}$ を $\mathbb Q$ と $E=\mathbb Q(\sqrt2)$ で測り、通常の計数、切断計数、$d_{\mathbb Q}(E)$ を比較してください。さらに $G$ を $G^2$ に変えたときの値を求めてください。

<!-- solution-start -->
**詳細解答**

有理数体では $i_2=3$ なので $N=3,N^{(1)}=1$。$E$ では [二次体の分裂判定](../../ANF/ANF4/index.md#thm-anf4-quadratic-splitting) より2の上の一素点が $e=2,f=1$ です。[切断計数の定義体依存性](#thm-diog18-extension) の証明で示した付値の変換により $i_v=2\cdot3=6$、剰余体濃度2、次数2です。

従って $N=6/2=3,N^{(1)}=1/2$。[根判別式の相対分解](#thm-diog18-discriminant) と整数基底 $(1,\sqrt2)$ の判別式8から $d_{\mathbb Q}(E)=\log_2 8/2=3/2$ です。

$G^2$ なら接触が2倍になり $N=6$（両体）、[切断による重複の除去](#prop-diog18-truncation) により切断計数はそれぞれ1と $1/2$ のままです。異なるは体のみに依存するので $3/2$ のままです。
<!-- solution-end -->
