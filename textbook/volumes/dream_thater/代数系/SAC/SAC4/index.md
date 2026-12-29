# SAC4 有限Galois層の表現とFourier行列

前講までは一つの加群の比較を扱いました。算術軸を有限Galois拡大でラベル付けすると、関数は一つの数ではなく群の各元ごとに値を持ちます。その全部を平均すれば自明な成分だけが残ります。今回は既約表現を用いて平均を細分し、どの成分に情報があるかを行列として取り出します。

[原稿PのFourier matricesの定義](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L204-L214) は実変数と有限群を同時に扱います。まず有限群だけの部分を導出し、最後に原稿の実変数付きの式へ接続します。

## 1. Galois群から線形作用へ

$L/F$ を [有限Galois拡大](../../FLD/FLD4/index.md#def-fld4-finite-galois) とし、$G=\operatorname{Gal}(L/F)$ をその有限群とします。以下の線形代数は任意の有限群 $G$ に対して成立します。$N=|G|$ とし、群上の平均は $N^{-1}\sum_g$ とします。

[有限次元複素線形表現](../../LREP/LREP1/index.md#def-lrep1-linear-representation) $\rho:G\to GL(V_\rho)$ は積を保存する写像です。例えば $L=\mathbb Q(\sqrt2)$、$F=\mathbb Q$ では $G=\{e,s\}$、$s(\sqrt2)=-\sqrt2$、$s^2=e$ です。一次元複素表現 $\rho_+(s)=1$、$\rho_-(s)=-1$ はどちらも二乗すると1になるので積の関係を満たします。

[有限群の平均化](../../LREP/LREP2/index.md#prop-lrep2-finite-averaging) によって任意の正定値内積から $G$ 不変な内積を作れます。その正規直交基底を取れば $\rho(g)$ はユニタリ行列となり、$\rho(g)^{-1}=\rho(g)^*$ です。不変部分空間の直交補空間も [不変直交補空間](../../LREP/LREP2/index.md#prop-lrep2-orthogonal-complement) によって不変なので、次元に関する帰納法により全ての有限次元複素表現は [既約表現](../../LREP/LREP1/index.md#def-lrep1-irreducible) の直和に分解できます。既約とは零空間と全空間以外に不変部分空間を持たない非零表現です。

群の積を線形結合にも拡張すると、各表現に同じ入力を与えられるようになります。

<a id="def-sac4-group-algebra"></a>

<!-- formal-statement-start -->
> **定義（有限群の複素群環）**  
> 有限群 $G$ に対して複素ベクトル空間 $\mathbb C[G]$ を、形式的な基底 $[g]$（$g\in G$）の張る空間とする。積を

$$
\left(\sum_g a_g[g]\right)\left(\sum_h b_h[h]\right)
=\sum_{g,h}a_gb_h[gh]
$$

> と定める。単位元は $[e]$ である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-sac4-group-algebra -->
**定義の確認**。$G=\{e,s\}$、$s^2=e$ の場合

$$
(a[e]+b[s])(c[e]+d[s])
=(ac+bd)[e]+(ad+bc)[s].
$$

双線形性は係数式から従います。三項の積の各項は群の結合律 $(gh)k=g(hk)$ によって一致し、$[e]$ を掛けても元は変わりません。基底は独立な2元です。
<!-- definition-example-end -->

各表現は $\sum_g a_g[g]\mapsto\sum_g a_g\rho(g)$ と線形に拡張でき、積を保存します。これが群環を行列へ写す基本操作です。

## 2. 行列要素の直交性

異なる既約成分を分離するには、群上の関数として行列の一つ一つの成分を比較します。$\widehat G$ を同値でない既約複素表現から一つずつ取った代表系とし、$d_\rho=\dim V_\rho$ とします。各代表の正規直交基底を固定します。

まず代表系が有限であることを証明できます。$\mathbb C[G]$ に $h[g]=[hg]$ で作用させたものは有限次元の表現です。任意の既約表現 $\rho$ と非零 $v\in V_\rho$ について

$$
T_v:\mathbb C[G]\to V_\rho,\qquad
\sum_g a_g[g]\mapsto\sum_g a_g\rho(g)v
$$

は群作用と可換です。像は不変で $T_v([e])=v\ne0$ なので全射です。核は不変で、その直交補を取れば $T_v$ はその補空間から $V_\rho$ への同型になります。従って任意の既約表現は有限次元の左乗法による正則表現に現れます。よって代表系は有限です。

各代表の行列要素について、次の直交式を得ます。ここで $\delta_{ij}$ は添字が等しいとき1、そうでなければ0です。

<a id="thm-sac4-matrix-orthogonality"></a>

<!-- formal-statement-start -->
> **定理（有限群の既約行列要素の直交関係）**  
> 有限群 $G$ の互いに同値でない既約ユニタリ複素表現の代表系を $\widehat G$ とし、正規直交基底を選ぶ。$\rho,\sigma\in\widehat G$ に対し、各行列要素は

$$
\frac1N\sum_{g\in G}\rho(g)_{ij}\overline{\sigma(g)_{kl}}
=\begin{cases}
d_\rho^{-1}\delta_{ik}\delta_{jl}&\rho=\sigma,\\
0&\rho\ne\sigma
\end{cases}
$$

> を満たす。ただし $N=|G|$、$d_\rho=\dim V_\rho$ である。
<!-- formal-statement-end -->

### 証明の見取り図

任意の線形写像を群作用で平均すると、群作用と可換な写像になります。既約表現同士ではそのような写像は零かスカラー倍に限られるため、行列要素の積の平均が決まります。

<!-- proof-start -->
### 証明

$A:V_\sigma\to V_\rho$ に対し

$$
S(A)=\frac1N\sum_g\rho(g)A\sigma(g)^{-1}
$$

を取ります。$h\in G$ について

$$
\rho(h)S(A)\sigma(h)^{-1}
=\frac1N\sum_g\rho(hg)A\sigma(hg)^{-1}=S(A).
$$

左乗法 $g\mapsto hg$ は全単射です。右から $\sigma(h)$ を掛ければ $\rho(h)S(A)=S(A)\sigma(h)$。従って $S(A)$ は [絡作用素](../../LREP/LREP1/index.md#def-lrep1-intertwiner) です。[Schurの補題](../../LREP/LREP2/index.md#thm-lrep2-schur) により異なる代表なら零で、同じ代表なら $S(A)=cI_{d_\rho}$ です。同じ場合はトレースの巡回性により

$$
d_\rho c=\operatorname{tr}S(A)
=\frac1N\sum_g\operatorname{tr}A=\operatorname{tr}A.
$$

ここで $A$ を行 $j$、列 $l$ の成分だけが1の行列に選びます。このとき $S(A)$ の行 $i$、列 $k$ の成分は

$$
\frac1N\sum_g\rho(g)_{ij}\sigma(g)^{-1}_{lk}
=\frac1N\sum_g\rho(g)_{ij}\overline{\sigma(g)_{kl}}.
$$

同じ代表の場合は $\operatorname{tr}A=\delta_{jl}$、$cI$ の成分が $c\delta_{ik}$ です。異なる場合は全成分が零。従って主張が得られます。
<!-- proof-end -->

$G=C_2$ なら二つの一次元表現の積の平均は $(1+(-1))/2=0$、各自との積の平均は $(1+1)/2=1$ です。この場合には行列の添字は全て1であり、定理を直接確認できます。

## 3. 指標と群環の既約分解

各表現の行列の対角成分を全部足した値 $\chi_\rho(g)=\operatorname{tr}\rho(g)$ を指標とします。トレースは基底の取り替えで変わらないため、指標は表現の同値類にのみ依存します。また $\rho(hgh^{-1})$ は $\rho(g)$ の共役行列なので $\chi_\rho(hgh^{-1})=\chi_\rho(g)$ です。このような関数は共役類上で一定です。

行列要素の直交式で対角成分を足すと

$$
\frac1N\sum_g\chi_\rho(g)\overline{\chi_\sigma(g)}
=\delta_{\rho\sigma}.
$$

実際、同じ代表なら二重和の各項は $\delta_{ik}/d_\rho$ となり、$i=k$ の $d_\rho$ 項だけが残って1。異なる代表なら各項が零です。従って表現が既約成分の直和 $\bigoplus_\rho V_\rho^{\oplus m_\rho}$ の場合、その指標は $\sum_\rho m_\rho\chi_\rho$ であり、$\overline{\chi_\sigma}$ との積の平均から $m_\sigma$ を読み出せます。

<a id="thm-sac4-group-algebra-decomposition"></a>

<!-- formal-statement-start -->
> **定理（複素群環の既約行列環分解）**  
> $G$ を位数 $N$ の有限群とし、$\widehat G$ を同値でない既約複素表現の代表系とする。$d_\rho=\dim V_\rho$ とおくと

$$
\sum_{\rho\in\widehat G}d_\rho^2=N.
$$

> さらに線形写像

$$
\Phi:\mathbb C[G]\longrightarrow
\bigoplus_{\rho\in\widehat G}\operatorname{End}_{\mathbb C}(V_\rho),
\quad
a\longmapsto(\rho(a))_\rho
$$

> は複素代数の同型である。ここで $\rho(a)$ は表現の線形拡張、右辺の積は成分ごとの合成である。
<!-- formal-statement-end -->

### 証明の見取り図

左乗法による正則表現の指標は単位元だけで非零です。指標の直交性から各既約表現の出現回数がその次元だと分かります。これが両辺の次元を一致させます。

<!-- proof-start -->
### 証明

左乗法による正則表現 $\lambda(g)[h]=[gh]$ の行列は基底の置換です。$gh=h$ は $g=e$ と同値なので

$$
\chi_\lambda(e)=N,\qquad \chi_\lambda(g)=0\quad(g\ne e).
$$

有限群の完全可約性により $\lambda$ を既約表現の直和に分解できます。[行列要素の直交関係](#thm-sac4-matrix-orthogonality) から得た指標の直交式を適用して、$\rho$ の出現回数は

$$
m_\rho=\frac1N\sum_g\chi_\lambda(g)\overline{\chi_\rho(g)}
=\overline{\chi_\rho(e)}=d_\rho.
$$

全次元は $N$ なので $N=\sum_\rho m_\rho d_\rho=\sum_\rho d_\rho^2$ です。

$\Phi$ は表現の積の保存性と線形拡張により単位元を保つ代数準同型です。$\Phi(a)=0$ なら、各既約表現上で $a$ の作用は零です。左乗法による正則表現はそれらの直和に分解されているので $\lambda(a)=0$。しかし $\lambda(a)[e]=a$ ですから $a=0$。従って $\Phi$ は単射です。右辺の次元は $\sum_\rho d_\rho^2=N$、左辺は基底が $N$ 元なので、単射は全射でもあります。
<!-- proof-end -->

$C_2$ では $a[e]+b[s]$ が $(a+b,a-b)$ に移ります。逆は第一・第二成分を $(u,v)$ として $a=(u+v)/2$、$b=(u-v)/2$。これが群環の分解の最小例です。非可換群では一次元の数だけでは足りず、行列が現れます。

## 4. Fourier行列の規約と反転

原稿Pでは $\rho(g)$ でなく $\rho(g)^{-1}$ を掛け、一様確率測度で平均します。この選択では、反転公式は $\rho(g)$ を掛けたトレースで書けます。有限群上の関数 $u:G\to\mathbb C$ に対して次を採用します。

<a id="def-sac4-finite-fourier"></a>

<!-- formal-statement-start -->
> **定義（有限群Fourier行列）**  
> 位数 $N$ の有限群 $G$ と既約ユニタリ複素表現 $\rho$ に対し、関数 $u:G\to\mathbb C$ の Fourier行列を

$$
\widehat u(\rho)=\frac1N\sum_{g\in G}u(g)\rho(g)^{-1}
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-sac4-finite-fourier -->
**定義の確認**。$C_2$ 上で $u(e)=3,u(s)=1$ とすると、両代表は一次元で逆元の値はそれぞれ $1$ と $\pm1$。平均を取ると $\widehat u(+)=2,\widehat u(-)=1$ です。$d_\rho$ 次の行列を足すので、一般でも結果は $d_\rho\times d_\rho$ の行列になります。
<!-- definition-example-end -->

$\rho(g)^{-1}=\rho(g)^*$ だから、行 $j$、列 $i$ の成分は

$$
\widehat u(\rho)_{ji}
=\frac1N\sum_g u(g)\overline{\rho(g)_{ij}}.
$$

これは行列要素を群上の関数と見たときの内積です。

<a id="thm-sac4-fourier-inversion"></a>

<!-- formal-statement-start -->
> **定理（有限群Fourier反転とPlancherel等式）**  
> $G$ を位数 $N$ の有限群、$\widehat G$ を既約ユニタリ複素表現の代表系とする。任意の $u:G\to\mathbb C$ に対して

$$
u(g)=\sum_{\rho\in\widehat G}d_\rho
\operatorname{tr}(\widehat u(\rho)\rho(g)),
$$

$$
\frac1N\sum_g|u(g)|^2
=\sum_{\rho\in\widehat G}d_\rho
\|\widehat u(\rho)\|_{\rm HS}^2.
$$

> ただし $\|A\|_{\rm HS}^2=\sum_{i,j}|A_{ij}|^2=\operatorname{tr}(A^*A)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

群上の関数空間の次元は $N$ です。直交する行列要素も全部で $N$ 個あるため、正規化すれば基底になります。その展開係数が Fourier行列の転置された添字です。

<!-- proof-start -->
### 証明

関数空間に $\langle u,v\rangle=N^{-1}\sum_g u(g)\overline{v(g)}$ と、第一変数に線形な内積を置きます。[行列要素の直交関係](#thm-sac4-matrix-orthogonality) によって

$$
\varphi_{\rho,ij}(g)=\sqrt{d_\rho}\rho(g)_{ij}
$$

は正規直交系です。[複素群環の既約行列環分解](#thm-sac4-group-algebra-decomposition) で示した次元等式から要素数は $N$。よって関数空間全体の基底です。展開係数は

$$
\langle u,\varphi_{\rho,ij}\rangle
=\sqrt{d_\rho}\widehat u(\rho)_{ji}.
$$

基底展開を代入すると

$$
\begin{aligned}
u(g)&=\sum_{\rho,i,j}
d_\rho\widehat u(\rho)_{ji}\rho(g)_{ij}\\
&=\sum_\rho d_\rho
\operatorname{tr}(\widehat u(\rho)\rho(g)).
\end{aligned}
$$

最後の等式はトレースを対角成分の和として展開したものです。正規直交基底でノルム平方を取ると異なる基底の交差項は零になるため

$$
\|u\|^2
=\sum_{\rho,i,j}|\langle u,\varphi_{\rho,ij}\rangle|^2
=\sum_\rho d_\rho\sum_{i,j}|\widehat u(\rho)_{ji}|^2.
$$

これが第二式です。
<!-- proof-end -->

例えば $C_2$ の上の $(3,1)$ は Fourier行列が $(2,1)$ なので、反転で $u(e)=2+1=3$、$u(s)=2-1=1$。ノルム平方は $(9+1)/2=5$ と $4+1=5$ で一致します。一般に次元係数 $d_\rho$ を落としてはいけません。

## 5. 左右の順序とGalois層の変更

$u*v$ を、平均を使った積

$$
(u*v)(g)=\frac1N\sum_h u(h)v(h^{-1}g)
$$

とします。これは群環の積を関数で表す一つの規約です。逆行列を使った Fourier行列では行列積の順序が逆になります。群が非可換なら、単に因子の順を入れ替えることはできません。

<a id="prop-sac4-fourier-action"></a>

<!-- formal-statement-start -->
> **命題（有限群Fourier行列の積と移動）**  
> 有限群 $G$ 上の関数 $u,v:G\to\mathbb C$ に対し、積を

$$
(u*v)(g)=\frac1{|G|}\sum_h u(h)v(h^{-1}g)
$$

> と定める。また $a\in G$ について左移動を $(L_a u)(g)=u(a^{-1}g)$、右移動を $(R_a u)(g)=u(ga)$ とする。任意の既約ユニタリ表現 $\rho$ に対し

$$
\widehat{u*v}(\rho)=\widehat v(\rho)\widehat u(\rho),
$$

$$
\widehat{L_a u}(\rho)=\widehat u(\rho)\rho(a)^{-1},
\qquad
\widehat{R_a u}(\rho)=\rho(a)\widehat u(\rho).
$$
<!-- formal-statement-end -->

### 証明の見取り図

有限和で群要素を置き換えます。$g=hk$ の逆行列が $\rho(k)^{-1}\rho(h)^{-1}$ となることが順序を決めます。

<!-- proof-start -->
### 証明

[有限群Fourier行列](#def-sac4-finite-fourier) の定義へ代入し、固定した $h$ ごとに $k=h^{-1}g$ とします。すると

$$
\begin{aligned}
\widehat{u*v}(\rho)
&=\frac1{N^2}\sum_{h,k}
u(h)v(k)\rho(hk)^{-1}\\
&=\left(\frac1N\sum_k v(k)\rho(k)^{-1}\right)
\left(\frac1N\sum_h u(h)\rho(h)^{-1}\right).
\end{aligned}
$$

全て有限和であり、二重和を分離できます。左移動では $g=ak$ と置けば

$$
\widehat{L_a u}(\rho)=\frac1N\sum_k u(k)\rho(k)^{-1}\rho(a)^{-1}.
$$

右移動では $k=ga$、すなわち $g=ka^{-1}$ なので

$$
\widehat{R_a u}(\rho)=\frac1N\sum_k u(k)\rho(a)\rho(k)^{-1}.
$$

定数行列をそれぞれ右・左へ出せば残る二式を得ます。
<!-- proof-end -->

群の単位元 $e$ のみに値 $N$ を持つ関数を $\epsilon_e$、一般の $a$ に集中するものを $\epsilon_a$ とすると $\epsilon_a*\epsilon_b=\epsilon_{ab}$、$\widehat{\epsilon_a}(\rho)=\rho(a)^{-1}$ です。積の順序は逆行列の積として確かめられます。

さらに有限Galois拡大を大きくすると、群の商写像 $q:G'\to G$ を通じて同じ関数を $G'$ 上に引き戻せます。より大きな群で出現する新しい既約成分は、もとの関数に対してどうなるでしょうか。

<a id="prop-sac4-fourier-inflation"></a>

<!-- formal-statement-start -->
> **命題（有限群の商に沿うFourier行列）**  
> $q:G'\to G$ を有限群の全射準同型、$J=\ker q$ とする。$u:G\to\mathbb C$、$u'=u\circ q$ とする。$G'$ の既約ユニタリ表現 $\pi$ が $J$ 上自明なら、商の表現 $\rho$ を $\pi=\rho\circ q$ により定めると

$$
\widehat {u'}(\pi)=\widehat u(\rho).
$$

> $\pi$ が $J$ 上自明でないなら $\widehat {u'}(\pi)=0$ である。
<!-- formal-statement-end -->

### 証明の見取り図

商の各元の逆像は同じ大きさです。核について先に平均すると核の固定ベクトルだけが残りますが、核が正規なので固定空間は群全体で不変です。

<!-- proof-start -->
### 証明

$P_J=|J|^{-1}\sum_{j\in J}\pi(j)^{-1}$ とします。$j_0\in J$ について $\pi(j_0)P_J=P_J$ は和の添字の置換から従います。逆に全ての $j$ で固定される $v$ なら $P_Jv=v$。よって像は固定空間 $V_\pi^J$ です。$J$ は正規なので固定ベクトル $v$ に対して

$$
\pi(j)\pi(a)v=\pi(a)\pi(a^{-1}ja)v=\pi(a)v
$$

が全ての $a\in G'$ で成立します。従って固定空間は $G'$ 不変であり、既約性から零または全空間。後者の場合は $\pi|_J$ が自明で、前者の場合は $P_J=0$ です。

各 $g\in G$ に対し代表 $a_g\in G'$ を選ぶと、逆像は $a_gJ$ です。全射なので $|G'|=|G||J|$。従って

$$
\begin{aligned}
\widehat{u'}(\pi)
&=\frac1{|G'|}\sum_{g\in G}\sum_{j\in J}
u(g)\pi(a_gj)^{-1}\\
&=\frac1{|G|}\sum_g u(g)P_J\pi(a_g)^{-1}.
\end{aligned}
$$

固定空間が零ならこの和も零です。固定空間が全空間なら $P_J=I$ であり、$\rho(g)=\pi(a_g)$ は代表の選び方に依存せず、群の積を保存します。$\rho$ の不変部分空間は $\pi$ の不変部分空間でもあるため既約です。最後の和は [有限群Fourier行列](#def-sac4-finite-fourier) に一致します。
<!-- proof-end -->

例えば $C_4\to C_2$ で生成元を生成元へ送ります。$u(e)=3,u(s)=1$ を引き戻すと値は $(3,1,3,1)$。$C_4$ の指標 $r\mapsto i^k$（$k=0,1,2,3$）では平均が順に $2,0,1,0$ です。核 $\{e,r^2\}$ 上で自明な $k=0,2$ だけに元の Fourier行列が残ります。

## 6. 実変数付きの行列へ

原稿Pの対象は $\mathbb R\times G$ 上の関数 $h(x,g)$ です。コンパクトな $x$ 支持を持つ連続関数なら、各複素数 $s$ について積分が絶対収束します。実際、$x$ の範囲が有界なので指数因子は有界であり、群の和は有限です。原稿と同じ規約で

$$
F_\rho(s;h)=\int_{\mathbb R}e^{(s-1/2)x}
\widehat {h(x,\cdot)}(\rho)\,dx
$$

と置くと、有限群の部分を代入して

$$
F_\rho(s;h)=\frac1N\sum_g
\int_{\mathbb R} e^{(s-1/2)x}h(x,g)\rho(g)^{-1}\,dx.
$$

$s=1/2+iy$（$y\in\mathbb R$）では指数が $e^{iyx}$ になります。もし $h(x,g)=a(x)u(g)$ なら

$$
F_\rho(1/2+iy;h)
=\left(\int_{\mathbb R}e^{iyx}a(x)\,dx\right)\widehat u(\rho).
$$

例えば $C_2$ で $(u(e),u(s))=(3,1)$ とし、$a$ を区間 $[0,1]$ の指示関数に取ると、この分離式は連続でなくても絶対積分可能性によって成立します。$y\ne0$ なら積分は $(e^{iy}-1)/(iy)$、$y=0$ なら1。従って自明成分はこの積分の2倍、非自明成分はそのままです。

ここまでで有限Galois層の成分分離と正規化が確定しました。次講では各 $\rho$ に対応する Artin $L$ 関数を完備化して、どの零点でこの行列を指定するのかを調べます。なお、有限群Fourier反転だけでは、半直線支持と非負性を同時に保つ補間の存在は結論できません。

## 7. 演習

### A1. 二次拡大の成分

$G=C_2=\{e,s\}$、$u(e)=7,u(s)=-1$ とする。二つの Fourier行列を求め、反転で元の値を復元せよ。

- Level: A
- ID: SAC4-A1

<!-- solution-start -->
**詳細解答。** [有限群Fourier行列](#def-sac4-finite-fourier) により自明成分は $(7-1)/2=3$、符号成分は $(7+1)/2=4$。両次元は1なので [Fourier反転](#thm-sac4-fourier-inversion) は $u(e)=3+4=7$、$u(s)=3-4=-1$ を与えます。ノルム平方も $(49+1)/2=25=3^2+4^2$ です。
<!-- solution-end -->

### A2. 指標の直交

$C_3=\langle r\mid r^3=e\rangle$ と $\omega=e^{2\pi i/3}$ に対し、三つの一次元表現 $\rho_j(r)=\omega^j$（$j=0,1,2$）が互いに直交することを直接示せ。また他の既約表現がないことを説明せよ。

- Level: A
- ID: SAC4-A2

<!-- solution-start -->
**詳細解答。** $\omega^3=1$ なので群の関係を保ちます。一つずつ次元1で既約です。指標の積の平均は

$$
\frac13\sum_{m=0}^2\omega^{(j-k)m}.
$$

$j=k$ なら3項とも1。$j\ne k$ なら $z=\omega^{j-k}\ne1$、$z^3=1$ なので $1+z+z^2=(1-z^3)/(1-z)=0$ です。従って直交します。[群環の既約分解](#thm-sac4-group-algebra-decomposition) による次元平方和は3であり、この三つだけで $1+1+1=3$ を使い切るため他の既約表現はありません。
<!-- solution-end -->

### A3. 非自明な核

$C_4\to C_2$ を生成元を生成元へ送る全射とする。$C_2$ 上の関数 $(2,-2)$ の引き戻しの全 Fourier成分を求めよ。

- Level: A
- ID: SAC4-A3

<!-- solution-start -->
**詳細解答。** 元の自明成分は $(2-2)/2=0$、符号成分は $(2+2)/2=2$。

$C_4$ の一次元表現 $\pi_k(r)=i^k$（$k=0,1,2,3$）は互いに異なり、平方和が4なので [群環の既約分解](#thm-sac4-group-algebra-decomposition) によりこれで全てです。

各表現は核の生成元 $r^2$ を $(-1)^k$ に送ります。[商に沿うFourier行列](#prop-sac4-fourier-inflation) により奇数 $k$ は零。

$k=0$ は自明成分、$k=2$ は符号成分に対応するので $(0,0,2,0)$ です。
<!-- solution-end -->

### A4. 群環の積

$C_2$ の群環で $(2[e]+3[s])([e]-[s])$ を求めよ。二つの既約成分の積と照合せよ。

- Level: A
- ID: SAC4-A4

<!-- solution-start -->
**詳細解答。** $s^2=e$ を使うと積は $(2-3)[e]+(3-2)[s]=-[e]+[s]$。第一因子の既約成分は $(5,-1)$、第二因子は $(0,2)$ です。成分ごとの積は $(0,-2)$。得た群環の元も $(-1+1,-1-1)=(0,-2)$ となり、[群環の既約行列環分解](#thm-sac4-group-algebra-decomposition) と一致します。
<!-- solution-end -->

### B1. 非可換群での順序

$G=S_3$、$a=(12)$、$b=(23)$ とし、置換の積は右側を先に作用させる。$\mathbb C^3$ の置換表現の中の平面 $x_1+x_2+x_3=0$ 上の表現 $\rho$ で、集中関数 $\epsilon_a,\epsilon_b$ の積の Fourier行列が逆順の積になることをベクトル $(1,-1,0)$ に作用させて確かめよ。

- Level: B
- ID: SAC4-B1

<!-- solution-start -->
**詳細解答。** この平面は座標置換で不変です。通常の内積も不変で、二つの互換の作用は自己逆です。集中関数の値は $N=6$ なので Fourier行列は $\rho(a)^{-1}=\rho(a)$、$\rho(b)^{-1}=\rho(b)$ です（式自体は任意の表現に対し成立します）。$w=(1,-1,0)$ に $\rho(a)$ を作用させると $(-1,1,0)$、次に $\rho(b)$ を作用させると $(-1,0,1)$ です。逆順なら先に $\rho(b)w=(1,0,-1)$、次に $\rho(a)$ で $(0,1,-1)$ となり異なります。

積の集中位置は $ab$、逆は $ba$ なので $\widehat{\epsilon_a*\epsilon_b}=\rho(ba)$。これは前者の $(-1,0,1)$ を与え、[積と移動の命題](#prop-sac4-fourier-action) の逆順の積と一致します。
<!-- solution-end -->

### B2. 非可換群の既約次元

$S_3$ の自明表現、符号表現と、$\mathbb C^3$ の座標和が零の平面上の表現が互いに同値でなく既約であることを示し、全既約表現を確定せよ。

- Level: B
- ID: SAC4-B2

<!-- solution-start -->
**詳細解答。** 符号表現は座標を置換する線形写像の行列の行列式を取った準同型です。自明と符号は互換の値が異なるので同値でない一次元表現です。平面は次元2。

もし可約なら不変な一次元部分空間が存在し、その上で二つの互換 $a,b$ がそれぞれ $\pm1$ 倍として作用します。互換は群内で共役なので一次元表現の値は等しく、両方の値が $+1$ なら座標交換に固定され $x_1=x_2=x_3$。和が零だから零ベクトルだけです。

両方の値が $-1$ なら $a$ の反固定条件から $x_3=0,x_2=-x_1$、$b$ の反固定条件から $x_1=0,x_3=-x_2$ となり、やはり零だけです。よって平面は既約です。

次元2なので一次元の二つとは同値でありません。[群環の既約分解](#thm-sac4-group-algebra-decomposition) の平方和は $1+1+4=6=|S_3|$ なので、以上が全てです。
<!-- solution-end -->

### B3. 共役類上の関数

$S_3$ の関数 $u$ が単位元で2、各互換で1、各3-cycleで $-1$ とする。B2で求めた自明・符号・平面表現の三つの既約成分の Fourier行列を求め、Plancherel等式を検算せよ。

- Level: B
- ID: SAC4-B3

<!-- solution-start -->
**詳細解答。** $u$ は共役類上で一定です。$\rho(a)\widehat u(\rho)\rho(a)^{-1}$ の和で $g\mapsto aga^{-1}$ と置換すれば $\widehat u(\rho)$ に等しくなるため、[Schurの補題](../../LREP/LREP2/index.md#thm-lrep2-schur) より各行列は $c_\rho I$ です。トレースを取ると

$$
d_\rho c_\rho=\frac16\sum_g u(g)\overline{\chi_\rho(g)}.
$$

自明指標は $(1,1,1)$、符号指標は $(1,-1,1)$。平面表現では全置換表現のトレース（固定座標数）から定数ベクトルの成分1を引くので $(2,0,-1)$ です。共役類の大きさは $1,3,2$。従って

$$
c_+=\frac{2+3-2}{6}=\frac12,\qquad
c_-=\frac{2-3-2}{6}=-\frac12,
$$

$$
2c_{\rm std}=\frac{4+0+2}{6}=1.
$$

よって平面成分は $\tfrac12 I_2$ です。関数の平均二乗は $(4+3+2)/6=3/2$。行列側は

$$
\frac14+\frac14+2\left(2\cdot\frac14\right)=\frac32.
$$

[Plancherel等式](#thm-sac4-fourier-inversion) を満たし、次元2の係数を省くと一致しません。
<!-- solution-end -->

### C1. Galois層を上げる実変数付きデータ

$C_4\to C_2$ とし、$C_2$ 上の $u(e)=4,u(s)=2$ を引き戻す。$h(x,g)=e^{-x}\mathbf1_{[0,\infty)}(x)u(g)$ を考える（引き戻し先では $u$ を $u\circ q$ に替える）。$F_{\pi_k}(s;h)$ の絶対収束域と値を求め、元の二成分を復元できることを確認せよ。

- Level: C
- ID: SAC4-C1

<!-- solution-start -->
**詳細解答。** 有限群上の行列の各ノルムは有限です。元の関数は非零なので群と実変数を合わせた絶対積分は、指数 $e^{(\operatorname{Re}s-3/2)x}$ の $[0,\infty)$ 上の積分が有限であることと同値です。従って $\operatorname{Re}s<3/2$。この領域では $e^{(s-3/2)T}\to0$ なので

$$
\int_0^\infty e^{(s-3/2)x}\,dx
=\lim_{T\to\infty}\frac{e^{(s-3/2)T}-1}{s-3/2}
=\frac1{3/2-s}.
$$

$\pi_k(r)=i^k$（$k=0,1,2,3$）は互いに異なる一次元表現で、A3と同じ平方和の確認により全ての既約表現を尽くします。元の群上の Fourier成分は $(4+2)/2=3$、$(4-2)/2=1$。[商に沿うFourier行列](#prop-sac4-fourier-inflation) により、$C_4$ では $k=0,2$ がこれらに対応し $k=1,3$ は零です。従って $k=0,1,2,3$ の順に

$$
\left(\frac3{3/2-s},0,\frac1{3/2-s},0\right).
$$

特に $s=1/2$ で $(3,0,1,0)$ を得ます。元の $C_2$ の成分 $(3,1)$ に [Fourier反転](#thm-sac4-fourier-inversion) を適用すると $(4,2)$ を復元します。引き戻しによって新しい既約成分が生まれるのではなく、元の二成分だけが同じ正規化で残ります。$\operatorname{Re}s\ge3/2$ では有限群で先に相殺する成分があっても、原稿の絶対収束という仮定を満たしません。
<!-- solution-end -->

## 参考文献

- J.-P. Serre, Linear Representations of Finite Groups, Springer, 1977, Part I, Chapters 1–2.
- [OpenAI, Artin holomorphy and positive interpolation（2026年12月25日版）](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L204-L214), Fourier matrices.
- [OpenAI, Synthetic arithmetic cohomology I（2026年12月25日版）](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L1894-L1954), Fourier packet and quadratic form.
