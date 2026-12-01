# CYC5 Cartier因子との交叉・AG3-13の局所長から一般構成

前講では [射影空間のChow群](../CYC4/index.md#thm-cyc4-projective-chow) を求めました。今度は曲線を因子と交わらせて次元を一つ下げます。[孤立交点の局所交叉重複度](../../AG/AG3-13/index.md#def-ag3-13-local-intersection) は接する曲線にも整数の重複度を与えました。しかし曲線が因子そのものに含まれると、交点集合は曲線全体になり、孤立交点の数え方は使えません。因子に付随する線束を制限し、別の有理切断を選ぶことでこの問題を解決します。

直接前提：[CYC4](../CYC4/index.md)、[AG3-13](../../AG/AG3-13/index.md)。CYC1–3の結果も使います。

以下、$X$ は体 $k$ 上有限型の分離スキーム、整閉部分スキームには被約構造を入れます。

[サイクル群](../CYC1/index.md#def-cyc1-cycle) $Z_d(X)$ の生成元を $[V]$、[Chow群](../CYC1/index.md#def-cyc1-rational-equivalence) $CH_d(X)$ におけるサイクル $\alpha$ の類を $\overline{\alpha}$ と書きます。

包含 $i$ による $i_*$ は [固有pushforward](../CYC3/index.md#def-cyc3-push) です。

具体例では特記しない限り $k=\mathbb C$ とします。

負の添字の群は零とします。

## 1. 線束による次元を下げる演算

整多様体で学んだ [Cartier因子](../../AG/AG2-07/index.md#def-ag2-07-cartier-divisor) を一般の $X$ で使うときは、局所環の非零因子（それによる乗法が単射となる元）を分母に許した全商環を使います。局所方程式 $h$ はその単元、すなわち局所的に非零因子同士の比で表され、重なり上で方程式の比が正則な単元になります。有効Cartier因子では各方程式が正則な非零因子であり、台 $|D|$ はその零点集合を貼り合わせたものです。

[因子に付随する可逆層](../../AG/AG2-07/index.md#def-ag2-07-associated-line-bundle) $L=\mathcal O_X(D)$ は局所方程式 $h$ に対して $1/h$ を基底とする線束です。

$D$ が有効なら $h$ 自身が非零因子で、切断 $1=h(1/h)$ の零点が $D$ です。

線束 $L$ は各点の近くで階数1の自由加群となる [可逆層](../../AG/AG2-06/index.md#def-ag2-06-invertible-sheaf) です。$L|_V$ は包含による引き戻しで、局所基底は制限後も基底になります。

$d\ge1$ 次元の整閉部分スキーム $V$ の [関数体](../CYC1/index.md#def-cyc1-rational-function) を $k(V)$ とします。制限線束の生成点で非零ベクトルを選ぶと、$k(V)$ 上の一次元ベクトル空間の非零元、すなわち非零有理切断 $s$ が得られます。

$V$ の余次元1部分 $P$ の生成点 $\eta_P$ で基底 $e_P$ を選び、$s=a_Pe_P$ と書きます。

$*$ は非零元の乗法群を表すので $a_P\in k(V)^*$ です。

[長さによる位数](../CYC1/index.md#def-cyc1-length-order) を $B_P=\mathcal O_{V,\eta_P}$ に適用します。これは一次元Noether局所整域です。$\ell_{B_P}$ は $B_P$ 加群の長さとし、非零元 $b,c\in B_P$ で $a_P=b/c$ と書くと

$$
\operatorname{ord}_{B_P}(a_P)
=\ell_{B_P}(B_P/bB_P)-\ell_{B_P}(B_P/cB_P).
$$

基底を $e'_P=u e_P$（$u\in B_P^*$ は単元）に変えると係数は $a'_P=a_P/u$ です。[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity) によって $\operatorname{ord}_{B_P}(a_P/u)=\operatorname{ord}_{B_P}(a_P)$ となります。有限個のアフィン自明化開上で係数を分数に表示し、[関数の因子の有限性](../CYC1/index.md#prop-cyc1-divisor-finite) を適用すると、非零係数を持つ余次元1成分は有限個です。そこで因子サイクルを

$$
\operatorname{div}_{L|_V}(s)
=\sum_P\operatorname{ord}_{B_P}(a_P)[P]
\in Z_{d-1}(V)
$$

と書きます。添字 $P$ は $V$ の余次元1の整閉部分スキームを動きます。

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

切断 $s'$ も非零なら $s'=fs$ となる $f\in k(V)^*$ が一意に存在します。各 $P$ で $s'=fa_Pe_P$ となるので、[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity) により差の係数は $\operatorname{ord}_{B_P}(f)$ です。[整部分スキーム上の関数の因子](../CYC1/index.md#def-cyc1-cycle-divisor) はこの係数を持つサイクルなので

$$
\operatorname{div}_{L|_V}(s')-\operatorname{div}_{L|_V}(s)
=\operatorname{div}_V(f).
$$

[有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence) では右辺の包含による像が零です。従って出力の類は選択によらず、定義はサイクル群からの準同型になります。入力をChow類に替えられることは第3節で証明します。これは前講までの $D_L$ と同じ構成です。

<!-- definition-example-start: def-cyc5-line-intersection -->
**定義の確認**。$X=V=\mathbb P^1_k$、$L=\mathcal O(1)$ とします。

同次座標 $[S:T]$ の標準チャートを $U_S=\{S\ne0\}$、$U_T=\{T\ne0\}$ とし、座標をそれぞれ $t=T/S$、$w=S/T$ とします。

原点 $0=[1:0]$、無限遠 $\infty=[0:1]$ です。

[$\mathcal O(1)$ の局所基底](../../AG/AG2-06/index.md#def-ag2-06-twisting-sheaf) を $e_S,e_T$（略記 $S,T$）とすると、重なりで

$$
e_T=t e_S
$$

です。[斉次式から作る大域切断](../../AG/AG2-06/index.md#prop-ag2-06-homogeneous-sections) $s_T$ は

$$
s_T|_{U_S}=t e_S,\qquad s_T|_{U_T}=e_T.
$$

二つの表示は重なりで一致し、生成点では $t$ は関数体の非零元なので非零有理切断です。局所係数の零・極を調べるのは、この係数の位数が定義の交叉係数になるからです。

原点の局所環 $k[t]_{(t)}$ では商 $k[t]_{(t)}/(t)=k$ の長さが1、他の点では係数が単元です。

従って $D_L([\mathbb P^1])=\overline{[0]}$ です。

切断 $S$ を選ぶと無限遠の係数 $S/T$ が一次零点を持つので $\overline{[\infty]}$ になります。

切断の比は $s_T/s_S=t$ です。

$0$ で $t$ の位数は1、$\infty$ では $t=1/w$ なので位数は $-1$ です。

[有理同値](../CYC1/index.md#def-cyc1-rational-equivalence) により $\operatorname{div}_{\mathbb P^1}(t)=[0]-[\infty]$ の類は零で、切断の選択独立性を確認できます。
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

局所基底 $1/h$ を $V$ へ制限した基底を $e$ とします。

方程式の $V$ 上の像を $h_V$ と書くと、制限切断は $h_Ve$ です。

$e$ は線束の基底であって、零点で $h_V$ の逆元を環の中に取る操作ではありません。

$V\not\subset |D|$ なので $h_V$ は生成点で非零であり、整域である $V$ の局所環でも非零因子です。

以下の商では $h_V$ を略して $h$ と書きます。

$B=\mathcal O_{V,\eta_P}$ では [長さによる位数](../CYC1/index.md#def-cyc1-length-order) により

$$
\operatorname{ord}_B(h)=\ell_B(B/hB)-\ell_B(B/B)
=\ell_B(B/hB).
$$

$P$ が交叉の台の外なら $h$ は単元で長さ零です。台の各既約成分は非零主イデアルの極小素点なので、高さは1以下です。整域で $h\ne0$ なので零素イデアルではなく、高さはちょうど1です（[Krullの主イデアル定理](https://stacks.math.columbia.edu/tag/00KV)）。従って上式を全成分について足し、[線束との交叉演算](#def-cyc5-line-intersection) に代入すれば結論を得ます。
<!-- proof-end -->

整数 $m\ge1$ とし、$X=\mathbb A^2$、$V=V(y)$、$D=V(y-x^m)$ とします。

$V(g)$ は方程式 $g=0$ の閉部分スキームです。

$y-x^m$ は整域 $k[x,y]$ の非零元、制限 $-x^m$ も非零なので命題の仮定を満たします。

原点で $B=k[x]_{(x)}$、$h=-x^m$ です。

商 $k[x]/(x^m)$ では原点で消えない多項式は定数項が非零であり、有限幾何級数で逆元を持つので局所化は商を変えません。

商の濾過

$$
0\subset (x^{m-1})\subset\cdots\subset (x)\subset k[x]/(x^m)
$$

の各商は $k$ です。従って局所長は $m$ です。これは [孤立交点の局所交叉重複度](../../AG/AG3-13/index.md#def-ag3-13-local-intersection) の商環 $k[x,y]_{(x,y)}/(y,y-x^m)$ と同じです。

横断する $m=1$ と接する $m=2$ の違いが係数として残ります。

[アフィン空間のChow群](../CYC4/index.md#cor-cyc4-affine-chow) によりアフィン平面の $CH_0$ 自体は零なので、局所係数と最終的な類を区別しましょう。

一方、$X=\mathbb P^2$、$D=V=H$ を直線とします。標準切断は $H$ 上で零です。

$H$ の一次斉次方程式を $h$ とすると、チャート $X_i\ne0$ での局所方程式は $h/X_i$ です。付随線束の基底には次の関係があります。

$$
\frac{X_j}{h}=\frac{X_j}{X_i}\frac{X_i}{h}.
$$

この変換比は [$\mathcal O(1)$ の定義](../../AG/AG2-06/index.md#def-ag2-06-twisting-sheaf) と一致します。

直線 $H$ を射影直線として座標化しても同じ変換則が成り立ち、$L|_H\simeq\mathcal O_H(1)$ には別の非零切断があります。$H\simeq\mathbb P^1$ 上で第1節の計算を適用すれば

$$
D_{\mathcal O_X(H)}([H])=\overline{[p]},
\qquad p\in H(k).
$$

これが直線の自己交叉です。直線を自身と交わらせても、交叉の類は零次元になります。

負の交叉もあります。

[$\mathcal O(1)$ の双対](../../AG/AG2-06/index.md#prop-ag2-06-tensor-dual) が $\mathcal O(-1)$ です。

$1/T$ は $s_T$ に値1を返す双対有理切断を表します。

$s_T=t e_S$ なので双対基底 $e_S^\vee$（略記 $1/S$）に対する係数は $t^{-1}$ です。

原点で極の位数1、無限遠では係数1なので因子は $-[0]$ になります。

## 3. 入力の有理同値を保つ仕組み

二つの線束を順番に作用させたいとき、先に取った因子の代表を替えても結果が変わらない必要があります。まず整スキーム上で二つの有理切断から得られる交叉を比較します。局所的には二つの有理関数の零・極の情報を剰余体の非零元へ集め、それらの因子の和が消えることを使います。

### 局所代数から借りる結果

一次元Noether局所整域 $B$ の分数体を $K$、剰余体を $\kappa$ とします。

[Stacks Project, §42.5, Lemma 42.5.2](https://stacks.math.columbia.edu/tag/0EAH) の tame symbol（剰余体に値を取る乗法的な記号）を $\partial_B(a,b)\in\kappa^*$ と書きます。$a,b\in K^*$ で、$\bar u$ は単元 $u\in B^*$ の [剰余体](../../AG/AG3-01/index.md#def-ag3-01-residue-field) への像です。ここでの上線はChow類ではありません。$\partial_B$ は微分ではなく、二つの非零分数を入力とする写像です。各変数について乗法的で、単元 $u$ に対して

$$
\partial_B(u,b)=\bar u^{\operatorname{ord}_B(b)},
\qquad
\partial_B(a,u)=\bar u^{-\operatorname{ord}_B(a)}.
$$

離散付値環（極大イデアルを素元 $\pi$ 一つで生成し、非零分数がその整数冪と単元の積に一意に分かれる局所整域）の場合、$a=\pi^m u$、$b=\pi^n v$ と分解します。$m,n\in\mathbb Z$ は位数、$u,v$ は単元です。すると

$$
\partial_B(a,b)=(-1)^{mn}\bar u^n\bar v^{-m}.
$$

例えば $B=k[t]_{(t)}$ で $a=2t^2,b=t^3$（$k=\mathbb C$）なら $m=2,n=3$、$u=2,v=1$ なので値は8です。一般の一次元局所整域に対する構成は上記文献に委ねます。滑らかでない部分スキーム上でも適用するため、離散付値環だけに限定しません。

もう一つの入力は [Stacks Project, Lemma 42.6.3](https://stacks.math.columbia.edu/tag/0EAX) です。$\operatorname{ht}\mathfrak p$ は素イデアルの高さ（その下の素イデアル鎖の最大長）です。二次元Noether局所整域 $A$ とその分数体の非零元 $a,b$ に対し

$$
\sum_{\operatorname{ht}\mathfrak p=1}
\operatorname{ord}_{A/\mathfrak p}
(\partial_{A_{\mathfrak p}}(a,b))=0.
$$

$A/\mathfrak p$ は一次元局所整域で、$\kappa(\mathfrak p)=\operatorname{Frac}(A/\mathfrak p)$ が $A_{\mathfrak p}$ の剰余体です。したがって記号の値に $A/\mathfrak p$ での位数を適用できます。両方の関数が単元である素点で記号は1なので、有限和です。これら二つの局所代数の結果を引用し、以下で大域的な交叉の等式を導きます。引用する局所相互律は、交叉演算の存在を仮定せずに証明される環論の結果です。

例として $A=k[x,y]_{(x,y)}$、$a=x$、$b=y$ とします。

$(x)$ では $m=1,n=0$ なので記号は $1/y$、$(y)$ では $m=0,n=1$ なので $x$ です。

剰余環での位数は $-1$ と $1$ で、和は零です。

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

$s,t$ のいずれかが基底にならない余次元1部分を有限個集めて $P_i$ とします（位数が零でも基底でなければ含めます）。

$P_i$ の生成点を $\eta_i$、$B_i=\mathcal O_{W,\eta_i}$ とし、$L,M$ の $B_i$ 上の基底 $e_i,h_i$ を選びます。

$$
s=a_i e_i,\qquad t=b_i h_i,\qquad
m_i=\operatorname{ord}_{B_i}(a_i),\quad
n_i=\operatorname{ord}_{B_i}(b_i).
$$

局所自由加群の基底を剰余体 $k(P_i)$ に移すと、基底は非零のままです。この像を $\bar e_i,\bar h_i$ と書き、$P_i$ 上の制限線束の有理切断に選びます。以降、$P_i$ 上のサイクルは包含で $W$ に送るものとします。交叉の差の代表は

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

$\bar e,\bar h$ は $Q$ の近傍で基底なので、$\bar h_i=\bar v_i\bar h$ と $\bar e_i=\bar u_i\bar e$ の局所係数はそれぞれ $\bar v_i,\bar u_i$ です。

$P_i$ の $Q$ での局所環は $A/\mathfrak p_i$ なので、[線束の因子サイクルの構成](#def-cyc5-line-intersection) による $E$ の $Q$ 係数は

$$
E_Q=\sum_{Q\subset P_i}
\big(m_i\operatorname{ord}_{A/\mathfrak p_i}(\bar v_i)
-n_i\operatorname{ord}_{A/\mathfrak p_i}(\bar u_i)\big).
$$

記号の乗法性により

$$
\partial_{B_i}(a/u_i,b/v_i)
=\frac{\partial_{B_i}(a,b)\partial_{B_i}(u_i,v_i)}
{\partial_{B_i}(a,v_i)\partial_{B_i}(u_i,b)}.
$$

[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity) から $\operatorname{ord}_{B_i}(a)=m_i$、$\operatorname{ord}_{B_i}(b)=n_i$ です。単元公式を分母へ適用するとそれぞれ $\bar v_i^{-m_i}$ と $\bar u_i^{n_i}$ で、分子の単元同士の記号は1です。従って

$$
\partial_{B_i}(a_i,b_i)
=\partial_{B_i}(a,b)\bar v_i^{m_i}\bar u_i^{-n_i}.
$$

[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity) を $A/\mathfrak p_i$ で適用すると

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

$d=0$ なら行き先は零群です。$d\ge1$ とし、[有理同値の関係部分群](../CYC1/index.md#def-cyc1-rational-equivalence) の生成元 $i_*\operatorname{div}_W(f)$ を取ります。$i:W\hookrightarrow X$ は $d+1$ 次元の整閉部分スキーム、$f\in k(W)^*$ です。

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

右辺の各整成分上で自明線束の基底1を選べば、その因子は零です。右辺も零となり、全生成関係が零に移ります。従って商群からの準同型が存在し、サイクル群からの全射により一意です。以降は入力がサイクルでもChow類でも同じ $D_L$ と書きますが、後者は前者が関係部分群を零に送ることにより得た写像です。同じ基底1の選択で自明線束の演算自体が零となります。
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

Chow群を生成する $\overline{[V]}$ で確認します。$L|_V,M|_V$ の非零有理切断をそれぞれ $s,t$ とし、余次元1点の基底 $e,h$ に関する局所係数を $a,b$ とします。テンソル積の係数 $ab$ に [位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity) を適用すると

$$
\operatorname{ord}(ab)=\operatorname{ord}(a)+\operatorname{ord}(b).
$$

各余次元1成分で係数が一致するので、包含で送って類を取れば第一式を得ます。

$d\ge2$ のとき、包含 $i:V\hookrightarrow X$ は固有です。[線束による因子版射影公式](../CYC3/index.md#thm-cyc3-projection) をこの射に適用すると

$$
D_LD_M(\overline{[V]})
=i_*D_{L|_V}(\operatorname{div}_{M|_V}(t)).
$$

[因子交叉の対称性](#thm-cyc5-two-divisors) で $L,M$ を交換でき、再び [線束による因子版射影公式](../CYC3/index.md#thm-cyc3-projection) を適用して $D_MD_L(\overline{[V]})$ を得ます。$d<2$ では両辺零です。

第三式については、まずサイクル代表を考えます。[線束による因子版射影公式](../CYC3/index.md#thm-cyc3-projection) がその代表に適用できます。[固有pushforwardと有理同値](../CYC3/index.md#thm-cyc3-push-rational) および [交叉のChow群への降下](#thm-cyc5-rational) により両辺とも入力のChow類だけで決まります。任意の類のサイクル代表に既習公式を適用すればよいことが分かります。
<!-- proof-end -->

双対線束 $L^{-1}$ の基底は $L$ の基底に値1を返す双対基底です。評価による同型 $L\otimes L^{-1}\simeq\mathcal O_X$ に [線束との交叉演算の加法性・可換性・射影公式](#prop-cyc5-operations) の第一式と [自明線束の零作用](#thm-cyc5-rational) を適用すると $D_{L^{-1}}=-D_L$ です。

以降 $D_L$ を線束の第一Chern類の作用 $c_1(L)\cap-$ とも書き、空欄にChow類 $\alpha$ を入れた $c_1(L)\cap\alpha$ は $D_L(\alpha)$ を表します。これは次数を1下げる演算であり、任意のサイクル同士の交叉積はまだ構成していません。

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

$\mathbb P^1$ 上の $L=\mathcal O(-3)$ について $D_L([\mathbb P^1])$ を求めよ。

- Level: A
- ID: CYC5-A2

<!-- solution-start -->
### 詳細解答

有理切断 $1/T^3$ を選びます。$S\ne0$ では基底 $1/S^3$ に対する係数は $t^{-3}$、$T\ne0$ では1です。

[長さによる位数](../CYC1/index.md#def-cyc1-length-order) において $t^{-3}=1/t^3$ と書けば、分子による商は零、分母による商は $1,t,t^2$ の剰余類を基底とし長さ3です。原点での位数は $0-3=-3$、他の点では位数零です。

[線束との交叉演算](#def-cyc5-line-intersection) から $-3\overline{[0]}$ です。
<!-- solution-end -->

### A3. 自己交叉と重複

$\mathbb P^2$ の直線 $H$ に対し、$D_{\mathcal O(2H)}([H])$ を求めよ。

- Level: A
- ID: CYC5-A3

<!-- solution-start -->
### 詳細解答

第2節の直線の自己交叉で確認した $\mathcal O(H)|_H\simeq\mathcal O_H(1)$ と [ねじれ層のテンソル積](../../AG/AG2-06/index.md#prop-ag2-06-tensor-dual) により、制限線束は $\mathcal O_H(2)$ です。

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

$(x)$ で局所化すると $x$ が素元、$y$ は単元です。$m=2,n=0,u=1,v=y^3$ を第3節の tame symbol の公式に代入すると

$$
\partial_{A_{(x)}}(x^2,y^3)=(-1)^0 1^0(y^3)^{-2}=y^{-6}.
$$

$A/(x)=k[y]_{(y)}$ で位数 $-6$ です。$(y)$ では $y$ が素元、$x$ は単元で、$m=0,n=3,u=x^2,v=1$ だから

$$
\partial_{A_{(y)}}(x^2,y^3)=(-1)^0(x^2)^3 1^0=x^6.
$$

$A/(y)$ で位数6です。他の高さ1素点は $x,y$ のいずれも含まないので両方が単元、記号1、位数0です。合計 $-6+6=0$ になります。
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

$H$ の一次斉次方程式を $h=0$ とします。

$\mathcal O(3H)$ の標準切断はチャート $X_i\ne0$ で $(h/X_i)^3$ を局所係数とします。

$H$ の生成点では $h/X_i$ は一次の局所方程式なので、[位数の加法性](../CYC1/index.md#prop-cyc1-order-additivity) からその三乗の位数は3、他の余次元1点では単元で位数零です。

従って因子は $3[H]$ です。

$H$ 上の $\mathcal O(2H)$ の制限は $\mathcal O_H(2)$ で、A3の長さ計算により $2\overline{[p]}$ です。線形性から最初の順序は

$$
D_{\mathcal O(2H)}D_{\mathcal O(3H)}([\mathbb P^2])
=3\cdot2\overline{[p]}.
$$

逆順では局所係数 $(h/X_i)^2$ により因子は $2[H]$ です。その上の $\mathcal O_H(3)$ では係数 $t^3$ の商の長さが3なので

$$
D_{\mathcal O(3H)}D_{\mathcal O(2H)}([\mathbb P^2])
=2\cdot3\overline{[p]}.
$$

どちらも $6\overline{[p]}$ で [可換性](#prop-cyc5-operations) を確認できます。
<!-- solution-end -->

### B3. 有理同値な直線

$X=\mathbb P^2$、異なる直線 $H,H'$ とし、$L=\mathcal O(H)$ とする。$D_L([H]-[H'])=0$ を具体的な切断で確認せよ。

- Level: B
- ID: CYC5-B3

<!-- solution-start -->
### 詳細解答

$H,H'$ の方程式を $h,h'$ とすると比 $h/h'$ は有理関数で、位数は $H$ で1、$H'$ で $-1$、他で零です。従って [有理同値](../CYC1/index.md#def-cyc1-rational-equivalence) により差のChow類は零です。

交点を $p$ とすると、$H'$ 上の $h$ は非零切断で $p$ で一次零点を持つため [局所長表示](#prop-cyc5-local-length) から $\overline{[p]}$ です。

$H$ 上では $h'$ を $\mathcal O_H(1)$ の切断として選べば、同じ点 $p$ で一次零点を持ち、他に零点はありません。

従って [線束との交叉演算](#def-cyc5-line-intersection) でこちらも $\overline{[p]}$ です。

差は零で [Chow群への降下](#thm-cyc5-rational) を具体的に確認できました。
<!-- solution-end -->

### C1. 射影公式と含有成分

$X=\mathbb P^1_u\times\mathbb P^1_v$、$Y=\mathbb P^1_t$、$f(u,v)=u^3$ とする。

$N=\mathcal O_Y(2)$、$H=\mathbb P^1_u\times\{1\}$、$F=\{0\}\times\mathbb P^1_v$ とし、$\alpha=2[H]-3[F]$ を取る。

両順序の交叉と固有pushforwardを求めよ。

- Level: C
- ID: CYC5-C1

<!-- solution-start -->
### 詳細解答

座標 $u,t$ はそれぞれの射影直線の有限チャートの座標です。

三乗写像は同次座標で $[S:T]\mapsto[S^3:T^3]$ と表され、逆座標のチャートでも三乗写像です。

各チャートで $k[u]$ は $k[t]$（$t=u^3$）上 $1,u,u^2$ を基底とする自由加群です。

多項式の指数を3で割った余りごとに分ければ生成され、異なる余りの冪は重ならないので独立です。

従って三乗写像は有限射です。

第一射影は射影射で、両方とも [固有射](../CYC3/index.md#def-cyc3-proper) なので合成 $f$ も固有です。

$H$ は $Y$ を支配します。

多項式の分解を $k(t)$ 上に移すと $k(u)$ の基底も $1,u,u^2$ です。

実際、係数の分母を払えば独立性は上の多項式の場合に帰着し、$k(t)[u]$ は有限次元の整域なので体、従って $k(u)$ に一致します。

よって $[k(u):k(u^3)]=3$ です。

$F$ は点へ縮約されます。

[固有pushforward](../CYC3/index.md#def-cyc3-push) で $f_*\alpha=6[Y]$ です。

$Y$ の $N$ に切断 $T^2$ を選ぶと、原点で係数 $t^2$ の商は $1,t$ の剰余類で生成され長さ2、他の点では係数が単元です。[線束との交叉演算](#def-cyc5-line-intersection) と線形性から

$$
D_N(f_*\alpha)=6D_N([Y])=12\overline{[0]}.
$$

$H$ 上では引き戻しの係数 $(u^3)^2=u^6$、原点の商の長さ6です。従って $D_{f^*N}([H])=6\overline{[(0,1)]}$ です。

$F$ 上では元の切断が零になる一方、$f|_F$ は点 $0$ を経由するので $f^*N|_F\simeq\mathcal O_F\otimes_k N|_0$ です。$N|_0$ は点 $0$ での一次元ファイバーなので、この線束は自明です。非零ベクトルを全域の基底に選べば因子零です。従って

$$
D_{f^*N}(\alpha)=12\overline{[(0,1)]}.
$$

$(0,1)$ と像 $0$ はともに $k$ 有理点です。[固有pushforward](../CYC3/index.md#def-cyc3-push) で剰余体拡大次数は1なので、$(0,1)$ は係数1で $0$ に送られます。よって左辺も $12\overline{[0]}$ で、[射影公式](#prop-cyc5-operations) と一致します。
<!-- solution-end -->

## 6. 次講への接続

局所商の長さは交叉係数を与え、線束の有理切断は含有成分も扱える演算を与えます。局所相互律によって入力のChow類だけで演算が決まり、固有pushforwardとも両立します。次講ではこの作用を使って射影束と高次Chern類を学びます。

参考：William Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, §§2.1–2.4。局所代数の引用と大域的な証明の構成は Stacks Project, §§42.5–6, 42.25–28（本文の各リンク）に基づきます。
