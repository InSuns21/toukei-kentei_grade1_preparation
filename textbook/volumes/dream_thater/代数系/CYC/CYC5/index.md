# CYC5 Cartier因子との交叉・AG3-13の局所長から一般構成

前講では [射影空間のChow群](../CYC4/index.md#thm-cyc4-projective-chow) を求めました。今度は曲線を因子と交わらせて次元を一つ下げます。[孤立交点の局所交叉重複度](../../AG/AG3-13/index.md#def-ag3-13-local-intersection) は接する曲線にも整数の重複度を与えました。しかし曲線が因子そのものに含まれると、交点集合は曲線全体になり、孤立交点の数え方は使えません。因子に付随する線束を制限し、別の有理切断を選ぶことでこの問題を解決します。

直接前提：[CYC4](../CYC4/index.md)、[AG3-13](../../AG/AG3-13/index.md)。CYC1–3の結果も使います。

以下、$X$ は体 $k$ 上有限型の分離スキーム、整閉部分スキームには被約構造を入れます。$[V]$ はサイクル、$\overline{[V]}$ はそのChow類です。負の添字の群は零とします。

## 1. 線束による次元を下げる演算

[Cartier因子](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor) は局所的な非零因子の比で表され、重なり上で方程式の比が単元になります。

[因子に付随する可逆層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle) $L=\mathcal O_X(D)$ は局所方程式 $h$ に対して $1/h$ を基底とする線束です。

$D$ が有効なら $h$ 自身が非零因子で、切断 $1=h(1/h)$ の零点が $D$ です。

線束 $L$ は各点の近くで階数1の自由加群となる層です。

整閉部分スキーム $V$ に制限した線束の生成点で非零ベクトルを選ぶと、$k(V)$ 上の一次元ベクトル空間の非零元、すなわち非零有理切断 $s$ が得られます。

$V$ の余次元1部分 $P$ の生成点 $\eta_P$ で基底 $e_P$ を選び、$s=a_Pe_P$ と書きます。

$a_P$ は $k(V)^*$ の元です。

[長さによる位数](../CYC1/index.md#def-cyc1-length-order) を $B_P=\mathcal O_{V,\eta_P}$ に適用します。$a_P=b/c$ と書くと

$$
\operatorname{ord}_{B_P}(a_P)
=\ell(B_P/bB_P)-\ell(B_P/cB_P).
$$

基底を単元倍しても、[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity) と単元の位数零から整数は変わりません。有限個の自明化開を取り、その上で分子と分母の零点の余次元1成分を集めれば有限集合になるため、これらの整数を係数とする因子サイクル $\operatorname{div}_{L|_V}(s)$ が作れます。

<a id="def-cyc5-line-intersection"></a>

<!-- formal-statement-start -->
> **定義（線束との交叉演算）**
> $L$ を $X$ 上の線束、$V\subset X$ を $d$ 次元整閉部分スキーム、$i:V\hookrightarrow X$ を包含とする。$d\ge1$ に対し $L|_V$ の非零有理切断 $s$ を選んで
$$
D_L([V])=\overline{i_*\operatorname{div}_{L|_V}(s)}
\in CH_{d-1}(X)
$$
> と置く。$d=0$ では零とし、$Z_d(X)$ に整数線形に拡張する。Cartier因子 $D$ との交叉は $D_{\mathcal O_X(D)}$ で表す。
<!-- formal-statement-end -->

切断 $s'$ も非零なら $s'=fs$ となる $f\in k(V)^*$ が一意に存在します。局所係数の位数を加えると

$$
\operatorname{div}_{L|_V}(s')-\operatorname{div}_{L|_V}(s)
=\operatorname{div}_V(f).
$$

[有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence) では右辺の包含による像が零です。従って出力の類は選択によらず、定義はサイクル群からの準同型になります。入力をChow類に替えられることは第3節で証明します。これは前講までの $D_L$ と同じ構成です。

<!-- definition-example-start: def-cyc5-line-intersection -->
**定義の確認**。$X=V=\mathbb P^1_k$、$L=\mathcal O(1)$ とします。

同次座標 $[S:T]$ の切断 $T$ は $S\ne0$ で基底 $S$ に対して係数 $t=T/S$、$T\ne0$ で基底 $T$ に対して係数1です。

原点の局所環 $k[t]_{(t)}$ では商 $k[t]_{(t)}/(t)=k$ の長さが1、他の点では係数が単元です。

従って $D_L([\mathbb P^1])=\overline{[0]}$ です。

切断 $S$ を選ぶと無限遠の係数 $S/T$ が一次零点を持つので $\overline{[\infty]}$ になります。

差は $\operatorname{div}(t)=[0]-[\infty]$ により零です。
<!-- definition-example-end -->

## 2. 方程式を制限する場合と、制限できない場合

有効Cartier因子 $D$ の標準切断は、$V$ がその台に含まれないときには生成点で非零です。この場合にはわざわざ別の切断を選ばず、局所方程式を $V$ 上で使えます。

<a id="prop-cyc5-local-length"></a>

<!-- formal-statement-start -->
> **命題（有効Cartier因子との交叉の局所長表示）**
> $D$ を $X$ 上の有効Cartier因子、$V\subset X$ を $d\ge1$ 次元の整閉部分スキームで $V\not\subset |D|$ とする。$D\cap V$ の余次元1成分 $P$ の生成点で $D$ の局所方程式を $h$ とすると
$$
D_{\mathcal O_X(D)}([V])
=\overline{\sum_P\ell_{\mathcal O_{V,\eta_P}}
(\mathcal O_{V,\eta_P}/h\mathcal O_{V,\eta_P})[P]}.
$$
<!-- formal-statement-end -->

見取り図：局所方程式を切断の係数と見れば、極を持たないため位数の分母側の長さが零になります。

<!-- proof-start -->
### 証明

標準切断 $1$ を $V$ に制限します。$V$ の生成点は $D$ の外にあるので、その制限は非零有理切断です。

局所基底 $1/h$ を $V$ へ制限すると、係数は $h$ の像です。$V$ は整なのでこの像は非零因子です。

$B=\mathcal O_{V,\eta_P}$ では [長さによる位数](../CYC1/index.md#def-cyc1-length-order) により

$$
\operatorname{ord}_B(h)=\ell_B(B/hB)-\ell_B(B/B)
=\ell_B(B/hB).
$$

$P$ が交叉の台の外なら $h$ は単元で長さ零です。台の各既約成分は非零主イデアルの極小素点なので高さ1です（[Krullの主イデアル定理](https://stacks.math.columbia.edu/tag/00KV)）。従って上式を全成分について足し、[線束との交叉演算](#def-cyc5-line-intersection) に代入すれば結論を得ます。
<!-- proof-end -->

$X=\mathbb A^2$、$V=V(y)$、$D=V(y-x^m)$ とすると $B=k[x]_{(x)}$ で $h=-x^m$ です。商の濾過

$$
0\subset (x^{m-1})\subset\cdots\subset (x)\subset k[x]/(x^m)
$$

の各商は $k$ です。従って局所長は $m$ です。これは [孤立交点の局所交叉重複度](../../AG/AG3-13/index.md#def-ag3-13-local-intersection) の商環 $k[x,y]_{(x,y)}/(y,y-x^m)$ と同じです。

横断する $m=1$ と接する $m=2$ の違いが係数として残ります。

[アフィン空間のChow群](../CYC4/index.md#cor-cyc4-affine-chow) によりアフィン平面の $CH_0$ 自体は零なので、局所係数と最終的な類を区別しましょう。

一方、$X=\mathbb P^2$、$D=V=H$ を直線とします。標準切断は $H$ 上で零ですが、$L|_H=\mathcal O_H(1)$ には別の非零切断があります。$H\simeq\mathbb P^1$ 上で第1節の計算を適用すれば

$$
D_{\mathcal O_X(H)}([H])=\overline{[p]},
\qquad p\in H(k).
$$

これが直線の自己交叉です。直線を自身と交わらせても、交叉の類は零次元になります。

負の交叉もあります。$\mathcal O_{\mathbb P^1}(-1)$ では $T$ の双対有理切断 $1/T$ の係数は、双対基底 $1/S$ に対して $1/t$ です。原点で極の位数1、無限遠では係数1なので因子は $-[0]$ になります。

## 3. 入力の有理同値を保つ仕組み

二つの線束を順番に作用させたいとき、先に取った因子の代表を替えても結果が変わらない必要があります。まず整スキーム上で二つの有理切断から得られる交叉を比較します。局所的には二つの有理関数の零・極の情報を剰余体の非零元へ集め、それらの因子の和が消えることを使います。

### 局所代数から借りる結果

一次元Noether局所整域 $B$ の分数体を $K$、剰余体を $\kappa$ とします。

[Stacks Project, §42.5, Lemma 42.5.2](https://stacks.math.columbia.edu/tag/0EAH) の tame symbol（剰余体に値を取る乗法的な記号）を $\partial_B(a,b)\in\kappa^*$ と書きます。各変数について乗法的で、単元 $u$ に対して

$$
\partial_B(u,b)=\bar u^{\operatorname{ord}_B(b)},
\qquad
\partial_B(a,u)=\bar u^{-\operatorname{ord}_B(a)}.
$$

離散付値環の場合、素元 $\pi$ を用いて $a=\pi^m u$、$b=\pi^n v$ と分解すると

$$
\partial_B(a,b)=(-1)^{mn}\bar u^n\bar v^{-m}.
$$

例えば $B=k[t]_{(t)}$ で $a=2t^2,b=t^3$（$k=\mathbb C$）なら $m=2,n=3$、$u=2,v=1$ なので値は8です。一般の一次元局所整域に対する構成は上記文献に委ねます。滑らかでない部分スキーム上でも適用するため、離散付値環だけに限定しません。

もう一つの入力は [Stacks Project, Lemma 42.6.3](https://stacks.math.columbia.edu/tag/0EAX) です。二次元Noether局所整域 $A$ とその分数体の非零元 $a,b$ に対し

$$
\sum_{\operatorname{ht}\mathfrak p=1}
\operatorname{ord}_{A/\mathfrak p}
(\partial_{A_{\mathfrak p}}(a,b))=0.
$$

ここで $A/\mathfrak p$ は一次元局所整域、記号の値はその分数体の非零元です。両方の関数が単元である素点で記号は1なので、有限和です。これら二つの局所代数の結果を引用し、以下で大域的な交叉の等式を導きます。引用する局所相互律は、交叉演算の存在を仮定せずに証明される環論の結果です。

例として $A=k[x,y]_{(x,y)}$、$a=x$、$b=y$ とします。$(x)$ では $m=1,n=0$ なので記号は $1/y$、$(y)$ では $m=0,n=1$ なので $x$ です。剰余環での位数は $-1$ と $1$ で、和は零です。

<a id="thm-cyc5-two-divisors"></a>

<!-- formal-statement-start -->
> **定理（二つの線束の因子交叉の対称性）**
> $W$ を $n\ge2$ 次元の整スキーム（体上有限型かつ分離）、$L,M$ をその上の線束、$s,t$ をそれぞれの非零有理切断とする。このとき
$$
D_M(\operatorname{div}_L(s))
=D_L(\operatorname{div}_M(t))
\quad\text{in }CH_{n-2}(W).
$$
<!-- formal-statement-end -->

見取り図：各余次元1部分で局所基底を選んで二つの交叉の代表を作ります。その差を剰余体の有理関数の因子の和と比較します。余次元2の各係数で局所相互律が働きます。

<!-- proof-start -->
### 証明

$s,t$ のいずれかが基底にならない余次元1部分を有限個集めて $P_i$ とします（位数が零でも基底でなければ含めます）。$B_i=\mathcal O_{W,\eta_i}$ とし、$L,M$ の $B_i$ 上の基底 $e_i,h_i$ を選びます。

$$
s=a_i e_i,\qquad t=b_i h_i,\qquad
m_i=\operatorname{ord}_{B_i}(a_i),\quad
n_i=\operatorname{ord}_{B_i}(b_i).
$$

$\bar e_i,\bar h_i$ は剰余体上の非零ベクトル、すなわち $P_i$ 上の制限線束の有理切断です。以降、$P_i$ 上のサイクルは包含で $W$ に送るものとします。交叉の差の代表は

$$
E=\sum_i\big(
m_i\operatorname{div}_{M|_{P_i}}(\bar h_i)
-n_i\operatorname{div}_{L|_{P_i}}(\bar e_i)
\big).
$$

このサイクルが

$$
F=\sum_i\operatorname{div}_{P_i}(\partial_{B_i}(a_i,b_i))
$$

と等しいことを示します。余次元2部分 $Q$ を固定し、$A=\mathcal O_{W,\eta_Q}$ を取ります。$W$ のアフィン開を $\operatorname{Spec}R$ とし、$Q$ に対応する素イデアルを $\mathfrak q$ とします。体上有限型整域では [Stacks Project, Lemma 10.116.3](https://stacks.math.columbia.edu/tag/00P1) により

$$
\dim R_{\mathfrak q}
=\dim R-\dim(R/\mathfrak q)=n-(n-2)=2.
$$

従って $A$ は二次元です。

$A$ 上の $L,M$ の基底 $e,h$ で $s=ae,t=bh$ と書きます。

$Q\subset P_i$ なら $P_i$ は $A$ の高さ1素イデアル $\mathfrak p_i$ に対応し $B_i=A_{\mathfrak p_i}$ です。

この局所環の単元 $u_i,v_i$ により

$$
e_i=u_i e,\quad h_i=v_i h,\qquad
a_i=a/u_i,\quad b_i=b/v_i.
$$

$\bar e,\bar h$ は $Q$ の近傍で基底なので、$E$ の $Q$ 係数は

$$
E_Q=\sum_{Q\subset P_i}
\big(m_i\operatorname{ord}_{A/\mathfrak p_i}(\bar v_i)
-n_i\operatorname{ord}_{A/\mathfrak p_i}(\bar u_i)\big).
$$

記号の乗法性と単元公式を $a/u_i,b/v_i$ に適用します。$\operatorname{ord}_{B_i}(a)=m_i$、$\operatorname{ord}_{B_i}(b)=n_i$ であり、単元同士の記号は1です。従って

$$
\partial_{B_i}(a_i,b_i)
=\partial_{B_i}(a,b)\bar v_i^{m_i}\bar u_i^{-n_i}.
$$

位数の加法性から

$$
F_Q=E_Q+
\sum_{Q\subset P_i}
\operatorname{ord}_{A/\mathfrak p_i}(\partial_{B_i}(a,b)).
$$

列挙していない高さ1素点では $a,b$ は単元なので補った項は零です。引用した二次元局所環の相互律で最後の和が零になります。

従って任意の $Q$ で $F_Q=E_Q$、つまり $E=F$ です。

$F$ は [有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence) の生成関係の和なのでそのChow類は零です。これが主張する交叉の対称性です。
<!-- proof-end -->

この証明は片方の線束が自明でも成立します。ここが入力の有理同値を処理する鍵です。

<a id="thm-cyc5-rational"></a>

<!-- formal-statement-start -->
> **定理（線束との交叉のChow群への降下）**
> 体上有限型の分離スキーム $X$ とその線束 $L$ に対し、線束との交叉演算は準同型
$$
D_L:CH_d(X)\longrightarrow CH_{d-1}(X)
$$
> を誘導する。自明線束の演算は零である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$d=0$ なら行き先は零群です。$d\ge1$ とし、関係部分群の生成元 $i_*\operatorname{div}_W(f)$ を取ります。$i:W\hookrightarrow X$ は $d+1$ 次元の整閉部分スキーム、$f\in k(W)^*$ です。

[線束による因子版射影公式](../CYC3/index.md#thm-cyc3-projection) を包含 $i$ と $L$ に適用すると

$$
D_L(i_*\operatorname{div}_W(f))
=i_* D_{L|_W}(\operatorname{div}_W(f)).
$$

$W$ 上の自明線束 $\mathcal O_W$ の非零有理切断として $f$ を、$L|_W$ の非零有理切断として $s$ を取ります。[二つの線束の因子交叉の対称性](#thm-cyc5-two-divisors) により

$$
D_{L|_W}(\operatorname{div}_W(f))
=D_{\mathcal O_W}(\operatorname{div}_{L|_W}(s)).
$$

右辺の各整成分上で自明線束の基底1を選べば、その因子は零です。右辺も零となり、全生成関係が零に移ります。従って商群からの準同型が存在し、サイクル群からの全射により一意です。同じ基底1の選択で自明線束の演算自体が零となります。
<!-- proof-end -->

## 4. 演算の性質と次講への橋

$L,M$ のテンソル積は局所基底 $e\otimes h$ を持つ線束です。切断 $s\otimes t$ の係数は $ab$ になります。従って位数の加法性を使えば、次の三つの性質を一緒に確認できます。

<a id="prop-cyc5-operations"></a>

<!-- formal-statement-start -->
> **命題（線束との交叉演算の加法性・可換性・射影公式）**
> 体上有限型の分離スキーム $X,Y$、$X$ 上の線束 $L,M$、$Y$ 上の線束 $N$、固有射 $f:X\to Y$ に対し
$$
D_{L\otimes M}=D_L+D_M,\qquad
D_LD_M=D_MD_L,
$$
$$
f_*D_{f^*N}(\alpha)=D_N(f_*\alpha)
\quad(\alpha\in CH_d(X)).
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

生成元 $[V]$ で確認します。$L|_V,M|_V$ の非零有理切断を取り、局所係数を $a,b$ とするとテンソル積の係数 $ab$ の位数は $\operatorname{ord}(a)+\operatorname{ord}(b)$ です。各余次元1成分でこれを適用し、類を取れば第一式を得ます。

$d\ge2$ のとき、包含 $i:V\hookrightarrow X$ は固有です。[線束による因子版射影公式](../CYC3/index.md#thm-cyc3-projection) をこの射に適用すると

$$
D_LD_M(\overline{[V]})
=i_*D_{L|_V}(\operatorname{div}_{M|_V}(t)).
$$

[因子交叉の対称性](#thm-cyc5-two-divisors) で $L,M$ を交換でき、再び [線束による因子版射影公式](../CYC3/index.md#thm-cyc3-projection) を適用して $D_MD_L(\overline{[V]})$ を得ます。$d<2$ では両辺零です。

第三式については、まずサイクル代表を考えます。[線束による因子版射影公式](../CYC3/index.md#thm-cyc3-projection) がその代表に適用できます。[固有pushforwardと有理同値](../CYC3/index.md#thm-cyc3-push-rational) および [交叉のChow群への降下](#thm-cyc5-rational) により両辺とも入力のChow類だけで決まります。任意の類のサイクル代表に既習公式を適用すればよいことが分かります。
<!-- proof-end -->

$L\otimes L^{-1}\simeq\mathcal O_X$ から $D_{L^{-1}}=-D_L$ です。以降 $D_L$ を線束の第一Chern類の作用 $c_1(L)\cap-$ とも書きます。これは次数を1下げる演算であり、任意のサイクル同士の交叉積はまだ構成していません。

## 5. 演習

特記しない限り $k=\mathbb C$ とします。

### A1. 接触の次数

平面で $V=V(y)$、$D=V(y-x^4)$ とする。原点の交叉係数を求めよ。

- Level: A
- ID: CYC5-A1

<!-- solution-start -->
### 詳細解答

$V$ の局所環は $k[x]_{(x)}$、制限方程式は $-x^4$ です。

[局所長表示](#prop-cyc5-local-length) の商は $k[x]/(x^4)$ と同型です。

$1,x,x^2,x^3$ が基底で、冪イデアルによる濾過の四商が各 $k$ なので長さ4です。原点の係数は4です。
<!-- solution-end -->

### A2. 零と極

$\mathbb P^1$ 上の $\mathcal O(-3)$ について $D_L([\mathbb P^1])$ を求めよ。

- Level: A
- ID: CYC5-A2

<!-- solution-start -->
### 詳細解答

有理切断 $1/T^3$ を選びます。$S\ne0$ では基底 $1/S^3$ に対する係数は $t^{-3}$、$T\ne0$ では1です。

原点で分子の長さ0、分母 $t^3$ の商の長さ3、他の点では位数零です。

[線束との交叉演算](#def-cyc5-line-intersection) から $-3\overline{[0]}$ です。
<!-- solution-end -->

### A3. 自己交叉と重複

$\mathbb P^2$ の直線 $H$ に対し、$D_{\mathcal O(2H)}([H])$ を求めよ。

- Level: A
- ID: CYC5-A3

<!-- solution-start -->
### 詳細解答

$H\simeq\mathbb P^1$ 上の制限線束は $\mathcal O_H(2)$ です。

標準切断をそのまま制限すると零なので、$H$ の座標 $[S:T]$ で $T^2$ を選びます。

有限チャートでは係数 $t^2$、無限遠では1です。

原点の商 $k[t]_{(t)}/(t^2)$ の長さ2より、[線束との交叉演算](#def-cyc5-line-intersection) は $2\overline{[0]}$ です。
<!-- solution-end -->

### A4. 局所相互律の符号

$A=k[x,y]_{(x,y)}$ で $a=x^2,b=y^3$ とする。高さ1素点での記号と相互律の和を求めよ。

- Level: A
- ID: CYC5-A4

<!-- solution-start -->
### 詳細解答

$(x)$ では $m=2,n=0,u=1,v=y^3$ なので $\partial=y^{-6}$ です。$A/(x)=k[y]_{(y)}$ で位数 $-6$ です。$(y)$ では $m=0,n=3,u=x^2,v=1$ なので $\partial=x^6$、$A/(y)$ で位数6です。他の素点では両方が単元なので記号1、位数0です。合計 $-6+6=0$ になります。
<!-- solution-end -->

### B1. 自明線束と非零の局所係数

$X=\mathbb A^2$、$V=V(y)$、$D=V(x(x-1)^2)$ とする。局所長のサイクルとそのChow類を計算せよ。

- Level: B
- ID: CYC5-B1

<!-- solution-start -->
### 詳細解答

$V$ の座標は $x$ です。原点で $(x-1)^2$ は単元なので商は $k[x]_{(x)}/(x)$、長さ1です。

$x=1$ では $x$ が単元で商は $k[x]_{(x-1)}/((x-1)^2)$、長さ2です。

[局所長表示](#prop-cyc5-local-length) のサイクルは $[0]+2[1]$（点は $V$ 上）です。

関数 $g=x(x-1)^2$ の因子がこのサイクルそのものなので、[有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence) により $X$ に送った類は零です。また $D$ は主因子なので付随線束は自明、[Chow群への降下](#thm-cyc5-rational) の零作用とも一致します。
<!-- solution-end -->

### B2. 二つの因子の順序

$\mathbb P^2$ の直線 $H$ に対して $D_{\mathcal O(2H)}D_{\mathcal O(3H)}([\mathbb P^2])$ と逆順を求めよ。

- Level: B
- ID: CYC5-B2

<!-- solution-start -->
### 詳細解答

$H$ の方程式を $h=0$ とすれば $h^3$ を局所係数とする切断の因子は $3[H]$ です。$H$ 上の $\mathcal O(2H)$ の制限は $\mathcal O_H(2)$ で、A3の長さ計算により $2\overline{[p]}$ です。線形性から最初の順序は $3\cdot2\overline{[p]}$ です。

逆順では $h^2$ により $2[H]$、その上の $\mathcal O_H(3)$ では係数 $t^3$ の商の長さ3なので $2\cdot3\overline{[p]}$ です。どちらも $6\overline{[p]}$ で [可換性](#prop-cyc5-operations) を確認できます。
<!-- solution-end -->

### B3. 有理同値な直線

$X=\mathbb P^2$、異なる直線 $H,H'$ とし、$L=\mathcal O(H)$ とする。$D_L([H]-[H'])=0$ を具体的な切断で確認せよ。

- Level: B
- ID: CYC5-B3

<!-- solution-start -->
### 詳細解答

$H,H'$ の方程式を $h,h'$ とすると比 $h/h'$ は有理関数で、位数は $H$ で1、$H'$ で $-1$、他で零です。従って差は有理同値で零です。

交点を $p$ とすると、$H'$ 上の $h$ は非零切断で $p$ で一次零点を持つため [局所長表示](#prop-cyc5-local-length) から $\overline{[p]}$ です。

$H$ 上では $h'$ を $\mathcal O_H(1)$ の切断として選べば、同じ点 $p$ で一次零点を持ち、他に零点はありません。

従って [線束との交叉演算](#def-cyc5-line-intersection) でこちらも $\overline{[p]}$ です。

差は零で [Chow群への降下](#thm-cyc5-rational) を具体的に確認できました。
<!-- solution-end -->

### C1. 射影公式と含有成分

$X=\mathbb P^1_u\times\mathbb P^1_v$、$Y=\mathbb P^1_t$、$f(u,v)=u^3$ とする。$N=\mathcal O_Y(2)$、$H=\mathbb P^1_u\times\{1\}$、$F=\{0\}\times\mathbb P^1_v$ とし、$\alpha=2[H]-3[F]$ を取る。両順序の交叉と固有pushforwardを求めよ。

- Level: C
- ID: CYC5-C1

<!-- solution-start -->
### 詳細解答

第一射影は射影射、三乗写像は有限射なので合成 $f$ は固有です。

$H$ は $Y$ を支配し $[k(u):k(u^3)]=3$ です（$1,u,u^2$ が基底）。

$F$ は点へ縮約されます。

[固有pushforward](../CYC3/index.md#def-cyc3-push) で $f_*\alpha=6[Y]$ です。

$Y$ の $N$ に切断 $T^2$ を選ぶと、係数 $t^2$ の原点での長さが2、無限遠では係数1なので $D_N(f_*\alpha)=12\overline{[0]}$ です。

$H$ 上では引き戻しの係数 $(u^3)^2=u^6$、原点の商の長さ6です。従って $D_{f^*N}([H])=6\overline{[(0,1)]}$ です。

$F$ 上では元の切断が零になる一方、$f^*N|_F$ は固定された一次元空間 $N|_0$ の自明線束です。非零ベクトルを全域の基底に選べば因子零です。従って

$$
D_{f^*N}(\alpha)=12\overline{[(0,1)]}.
$$

$(0,1)$ は剰余体拡大次数1で $0$ に送られます。よって左辺も $12\overline{[0]}$ で、[射影公式](#prop-cyc5-operations) と一致します。
<!-- solution-end -->

## 6. 次講への接続

局所商の長さは交叉係数を与え、線束の有理切断は含有成分も扱える演算を与えます。局所相互律によって入力のChow類だけで演算が決まり、固有pushforwardとも両立します。次講ではこの作用を使って射影束と高次Chern類を学びます。

参考：William Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, §§2.1–2.4。局所代数の引用と大域的な証明の構成は Stacks Project, §§42.5–6, 42.25–28（本文の各リンク）に基づきます。
