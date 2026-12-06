# CYC10 複素サイクルの基本類・Gysin・cycle class写像と積の整合性

前講の[Chow環](../CYC9/index.md#thm-cyc9-chow-ring)では、二つの代数的部分を交叉させました。複素数上では同じ部分を位相空間としても眺められます。例えば射影平面の直線は実2次元の球面であり、二つの直線の交点は実0次元の点です。交叉をホモロジーとコホモロジーに移しても、代数的な重複度まで記録できるのでしょうか。

直接前提：[CYC9](../CYC9/index.md)、[ATOP42](../../../幾何系/ATOP/ATOP42/index.md)、[CAG1-02](../../CAG/CAG1-02/index.md)。これらの先行講座を含め、以下の位相群の係数は $\mathbb Z$ とします。スキームは複素数体上の有限型分離スキームとし、主要な比較は射影スキームおよび滑らかな射影多様体に限定します。$X^{an}$ は[解析化](../../CAG/CAG1-02/index.md#thm-cag1-02-analytification-functor)の位相空間です。

## 1. 複素次元から実次元へ

複素座標 $z_j=x_j+iy_j$ の順序を使えば、複素 $d$ 次元の滑らかな空間に実 $2d$ 次元の向きを指定できます。ここで重要なのは座標を取り替えても向きが逆にならないことです。複素基底を実基底へ展開し、旧実基底に対する新実基底の座標列を並べた実基底の取り替えを表す行列の行列式が正かどうかで判定します。

<a id="def-cyc10-complex-orientation"></a>

<!-- formal-statement-start -->
> **定義（複素向き）**
> 複素 $d$ 次元多様体の各点で、複素接空間の任意の複素基底 $(v_1,\ldots,v_d)$ に対応する実基底
>
$$
(v_1,iv_1,\ldots,v_d,iv_d)
$$

> を正とする[向き付け](../../../幾何系/ATOP/ATOP34/index.md#def-atop34-orientation)を複素向きとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc10-complex-orientation -->
**定義の確認**。複素直線で基底 $1$ を $2+i$ に替えます。新しい複素基底は非零です。対応する実基底の二つのベクトルは

$$
2+i=2\cdot1+1\cdot i,\qquad i(2+i)=-1\cdot1+2\cdot i.
$$

旧実基底 $(1,i)$ に対する係数を列に並べると、

$$
\begin{pmatrix}2&-1\\1&2\end{pmatrix},\qquad
\det=2\cdot2-(-1)\cdot1=5>0.
$$

非零行列式により実基底であることが分かり、正符号により同じ向きと判定できます。
<!-- definition-example-end -->

<a id="prop-cyc10-orientation"></a>

<!-- formal-statement-start -->
> **命題（複素向きの整合性）**
> 複素多様体の複素向きは複素基底と正則座標の選択によらない。二つの同じ複素多様体内の複素部分多様体が補次元で横断する交点の局所交叉符号は $+1$ である。
<!-- formal-statement-end -->

見取り図：複素基底の取り替えを表す実行列の行列式は複素行列式の絶対値の二乗です。従って複素直線の例が任意次元に延びます。

<!-- proof-start -->
### 証明

複素基底の変換を可逆な $d\times d$ 複素行列 $A=B+iC$（$B,C$ は実行列）とします。複素座標 $z=x+iy$（$x,y\in\mathbb R^d$）に作用させると

$$
Az=(Bx-Cy)+i(Cx+By).
$$

従って実座標を実部全体・虚部全体の順に並べると、対応する行列は

$$
R(A)=\begin{pmatrix}B&-C\\C&B\end{pmatrix}.
$$

ここから行列式を求める間だけ $x,y$ の成分を複素数に拡張します。$w_+=x+iy$、$w_-=x-iy$ と置くと、

$$
x=(w_++w_-)/2,\qquad y=(w_+-w_-)/(2i)
$$

なのでこの座標変換は可逆です。$R(A)$ による新座標を $x'=Bx-Cy$、$y'=Cx+By$ と書けば、

$$
x'+iy'=A(x+iy),\qquad x'-iy'=\bar A(x-iy).
$$

ここで $\bar A=B-iC$ は成分ごとの複素共役です。従って新座標での行列は $\operatorname{diag}(A,\bar A)$（二つの対角ブロック）となります。実行列の行列式は複素数上で計算しても同じ値なので、

$$
\det_{\mathbb R} R(A)=\det_{\mathbb C} A\,\overline{\det_{\mathbb C}A}=|\det_{\mathbb C}A|^2>0.
$$

実部・虚部を交互に並べる場合は両側に同じ置換を行うので行列式は変わりません。正則座標変換の微分も可逆複素線形であるため、局所向きが貼り合わさります。

補次元で横断する部分 $V,W$ の交点 $x$ では $T_xV\oplus T_xW\to T_xX$ が複素線形同型です。複素基底を順に連結した実基底は上で証明した向きを保つので、[補次元の横断交叉の符号](../../../幾何系/ATOP/ATOP42/index.md#def-atop42-intersection-sign)は $+1$ です。
<!-- proof-end -->

## 2. 特異点があっても基本類を作る

滑らかなコンパクト多様体には[基本類の存在一意性](../../../幾何系/ATOP/ATOP34/index.md#thm-atop34-fundamental-class)があります。しかし特異曲線では特異点を取り除くと非コンパクトになり、通常の有限鎖では曲線全体を表せなくなります。

ここで通常の[特異鎖群](../../../幾何系/ATOP/ATOP16/index.md#def-atop16-singular-chains)を拡張し、無限個の単体を許しながら各コンパクト集合と交わる単体は有限個という条件を課した鎖を使います。

<a id="def-cyc10-bm-homology"></a>

<!-- formal-statement-start -->
> **定義（局所有限ホモロジー）**
> 局所コンパクトな Hausdorff 空間 $T$（ここでは主に複素代数集合の解析化）上の局所有限特異鎖群を $C_j^{\mathrm{lf}}(T)$ とする。元は特異 $j$ 単体の整数係数の形式和で、各コンパクト集合と交わる非零係数の単体は有限個である。通常の境界演算 $\partial_j$ を各単体に適用し、
>
$$
H_j^{BM}(T)=\ker\partial_j/\operatorname{im}\partial_{j+1}
$$

> を局所有限ホモロジー（Borel–Mooreホモロジー）とする。
<!-- formal-statement-end -->

境界の単体がコンパクト集合と交われば元の単体も交わるため、境界も局所有限です。二重境界は各単体で打ち消し合います。コンパクト空間では鎖が有限になるので通常の特異ホモロジーと一致します。

<!-- definition-example-start: def-cyc10-bm-homology -->
**定義の確認**。実直線（同じ鎖模型を用いる局所コンパクト空間）では、例えば整数 $k$ から $k+1$ への向き付き区間 $\sigma_k$ の和 $\sum_{k\in\mathbb Z}\sigma_k$ を取ります。コンパクト集合は有界なので有限個の区間としか交わりません。各整数点で境界の係数は $+1-1=0$ です。従って局所有限1サイクルであり、有限鎖ではこの全体を表せません。
<!-- definition-example-end -->

次の位相的事実を外部入力とします。複素代数集合は特異部分を部分複体とする局所有限三角形分割を持ち、複素次元 $e$ の集合では $H_j^{BM}=0$（$j>2e$）です。閉集合 $S\subset T$ と補集合 $U$ について局所有限ホモロジーの完全列

$$
H_j^{BM}(S)\to H_j^{BM}(T)\to H_j^{BM}(U)\to H_{j-1}^{BM}(S)
$$

があり、向き付けられた実 $m$ 次元多様体の各連結成分には局所向きに対応する最上次数の局所有限基本類があります。有限型複素代数集合についてのこれらの事実は Fulton, *Intersection Theory*, 2nd ed. (1998), §19.1 と Example 19.1.1（同節が参照する局所有限ホモロジーの理論）を用います。鎖モデルの同値や三角形分割定理自体はここでは証明しません。

<a id="def-cyc10-fundamental-class"></a>

<!-- formal-statement-start -->
> **定義（複素サイクルの基本類）**
> 整な複素射影多様体 $V$ の複素次元を $d$ とし、滑らかな部分を $U$ とする。複素向きによる $U^{an}$ の局所有限基本類を制限として持つ唯一の類（存在と一意性は直後の定理で示す）
>
$$
[V]_{\mathrm{top}}\in H_{2d}(V^{an};\mathbb Z)
$$

> を $V$ の基本類とする。射影スキーム $X$ 上の $d$ 次元[サイクル](../CYC1/index.md#def-cyc1-cycle) $z=\sum_i m_i[V_i]$ に対して、包含 $j_i:V_i^{an}\hookrightarrow X^{an}$ を用い、
>
$$
c_X(z)=\sum_i m_i(j_i)_*[V_i]_{\mathrm{top}}
\in H_{2d}(X^{an};\mathbb Z)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc10-fundamental-class -->
**定義の確認**。射影直線 $L$ は滑らかなので $U=L$、制限は恒等写像です。複素向きで $[L]_{\mathrm{top}}$ は $H_2(L^{an})=\mathbb Z$ の正の生成元です。$X=\mathbb P^2$ に含まれるサイクル $2[L]$ では、同じ直線を二度加えることから $c_X(2[L])=2j_*[L]_{\mathrm{top}}$ です。非被約な二重直線の[基本サイクル](../CYC3/index.md#def-cyc3-fundamental-cycle)の係数も2であり、位相空間だけから重複度を復元するわけではありません。
<!-- definition-example-end -->

<a id="thm-cyc10-fundamental-class"></a>

<!-- formal-statement-start -->
> **定理（特異部分を越える基本類の延長）**
> 整な複素射影多様体 $V$ の次元を $d$ とする。滑らかな部分 $U$ への制限は同型
>
$$
H_{2d}(V^{an};\mathbb Z)\longrightarrow H_{2d}^{BM}(U^{an};\mathbb Z)
$$

> であり、複素向きの基本類は一意に延長される。
<!-- formal-statement-end -->

見取り図：特異部分の実次元は少なくとも2だけ小さいので、完全列の両隣の群が消えます。これが特異点を許せる理由です。

<!-- proof-start -->
### 証明

$S=V\setminus U$ とします。標数0の整多様体の滑らかな部分は稠密開集合なので、$S$ が空でなければ $\dim_{\mathbb C} S\le d-1$ です。したがって $2d$ 次数と $2d-1$ 次数の局所有限ホモロジーはともに零です。空の場合にも両群は零です。

上の完全列で $j=2d$ と置くと

$$
0\to H_{2d}^{BM}(V^{an})\to H_{2d}^{BM}(U^{an})\to0.
$$

$V^{an}$ はコンパクトなので左側の $H_{2d}^{BM}(V^{an})$ は通常のホモロジーです。中央の制限が同型となり、[複素向きの整合性](#prop-cyc10-orientation)により得た $U^{an}$ の基本類の逆像は唯一です。
<!-- proof-end -->

例えば節点を持つ整な射影曲線では $d=1$、特異点は有限集合です。$H_2(S)=H_1(S)=0$ なので、滑らかな部分の向きを指定するだけで曲線の基本類が決まります。曲線全体を滑らかな実2次元多様体と仮定する必要はありません。

## 3. 有理同値で変わらないことを確かめる

[有理同値とChow群](../CYC1/index.md#def-cyc1-rational-equivalence)では、整部分の有理関数の零点と極の差を零とします。位相側でも同じ差が消えれば、サイクルの代表元を選ぶ必要がなくなります。

以下の二つの比較事実を Fulton, §19.1（特に固有射との両立および Lemma 19.1.3）から用います。

- [固有射のサイクルの押し出し](../CYC3/index.md#def-cyc3-push)を用いると、射影スキーム間の固有射 $g:T\to X$ とサイクル $z$ について $c_X(g_*z)=g_*c_T(z)$。等次元の支配射では一般点上の写像度が関数体の拡大次数に等しく、次元が落ちれば像の閉部分の該当ホモロジーが消え、そこを経由する押し出しが零になります。
- 整な射影多様体 $T$ から滑らかな射影曲線 $B$ への支配射 $f$ に対し、点 $b$ のファイバーの基本サイクルを $[T_b]$ とすると、その $T$ 内のホモロジー類は

  $$
  f^*\eta_b\frown[T]_{\mathrm{top}}
  $$

  です。ここで $\eta_b\in H^2(B^{an})$ は点の双対類（[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)の逆で点のホモロジー類を移したもの）であり、$f^*$ は解析化した射によるコホモロジーの引き戻し、$\frown$ は[cap積](../../../幾何系/ATOP/ATOP35/index.md#def-atop35-cap)です。

  非被約ファイバーも長さの係数を持ちます。局所モデル $t=z^m$ では小円上の写像が $m$ 回巻くため係数 $m$ が現れます。一般の特異ファイバーについての比較補題は引用とし、次の降下の論証を示します。

<a id="thm-cyc10-rational-descent"></a>

<!-- formal-statement-start -->
> **定理（基本類の有理同値への降下）**
> 複素射影スキーム $X$ と整数 $d\ge0$ に対し、複素サイクルの基本類は群準同型
>
$$
c_X:CH_d(X)\longrightarrow H_{2d}(X^{an};\mathbb Z)
$$

> を誘導する。固有射の押し出しと両立する。
<!-- formal-statement-end -->

見取り図：有理関数を射影直線への射に直した空間で、零点と極を二つのファイバーとして読みます。射影直線の任意の点の双対類は同じです。

<!-- proof-start -->
### 証明

整閉部分 $V\subset X$ の次元を $d+1$ とし、非零有理関数 $r$ を取ります。定数なら因子は零です。非定数なら有理写像 $V\dashrightarrow\mathbb P^1$ のグラフの閉包を $T\subset V\times\mathbb P^1$ とし、射影を $g:T\to V$、$f:T\to\mathbb P^1$ とします。$T$ は整かつ射影、$g$ は固有双有理、$f$ は支配的です。

Fulton, §1.6 の有理同値のファイバー表示をこのグラフに適用すると、次式が成り立ちます。

$$
\operatorname{div}_V(r)=g_*([T_0]-[T_\infty]).
$$

これは $f$ の有理関数 $t$ の主因子が零ファイバーと極ファイバーの差であり、固有双有理射で関数の主因子を押し出すと元の主因子に戻ることによります。ファイバーは Cartier 因子であり、$t$ または $1/t$ の長さによる係数を持ちます。

[複素射影空間の整数係数コホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)を $B=\mathbb P^1$ に適用すると $\eta_0=\eta_\infty$ です。上のファイバー比較から

$$
c_T([T_0]-[T_\infty])=f^*(\eta_0-\eta_\infty)\frown[T]_{\mathrm{top}}=0.
$$

固有射との比較を $g$ と $V\hookrightarrow X$ に順に適用すれば、$c_X(\operatorname{div}_V r)=0$ です。主因子が有理同値の部分群を生成するため、加法的な $c_X$ は商に降下します。固有射との両立はサイクルで成立した等式を商へ移せば得られます。
<!-- proof-end -->

## 4. コホモロジーへ移して積を比較する

$X$ を滑らかな連結複素射影多様体、$n=\dim_{\mathbb C}X$ とします。$X^{an}$ は実 $2n$ 次元のコンパクト向き付き多様体です。[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)によって

$$
D_X:H^j(X^{an})\xrightarrow{\sim}H_{2n-j}(X^{an}),\qquad
D_X(u)=u\frown[X]_{\mathrm{top}}
$$

が得られます。ここで $H_j$ はホモロジー、$H^j$ はコホモロジーの次数を表し、係数を省略した場合は整数係数です。負次数の群は零とします。従って $d=n-p$ 次元のサイクルは $2(n-d)=2p$ 次数のコホモロジー類に移ります。

<a id="def-cyc10-cycle-class"></a>

<!-- formal-statement-start -->
> **定義（サイクル類写像）**
> 滑らかな連結複素射影多様体 $X$ の複素次元を $n$ とする。整数 $0\le p\le n$ に対し、サイクル類写像（cycle class写像）を
>
$$
\operatorname{cl}_X:CH^p(X)=CH_{n-p}(X)\longrightarrow H^{2p}(X^{an};\mathbb Z),
\qquad
\operatorname{cl}_X(a)=D_X^{-1}c_X(a)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cyc10-cycle-class -->
**定義の確認**。$X=\mathbb P^2$ とし、直線 $L$ と点 $P$ を取ります。$h=D_X^{-1}j_*[L]_{\mathrm{top}}$ は[射影空間のコホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)の次数2の生成元です。同定理より

$$
h^2\frown[X]_{\mathrm{top}}=[P]_{\mathrm{top}}
$$

です。従って

$$
\operatorname{cl}_X([L])=h,\qquad
\operatorname{cl}_X([P])=h^2.
$$

それぞれ $CH^1$ から $H^2$ へ、$CH^2$ から $H^4$ への写像です。元の曲線の実次元2と点の実次元0を双対で余次元に直したことになります。
<!-- definition-example-end -->

### 4.1 Gysin写像はどちらの次元を下げるか

滑らかな複素射影多様体 $Y$ の滑らかな閉部分 $S$ の一定の複素余次元を $r$ とします。まず $r>0$ の場合を考えます。位相側では法方向の実次元 $2r$ を使います。[部分多様体の相対双対類](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-relative-dual)は小さな法円板で評価が1となる類

$$
u_i\in H^{2r}(Y^{an},Y^{an}\setminus S^{an})
$$

を与えます。

射影スキームからの射 $f:T\to Y$ を取り、$T_S=S\times_Y T$ とします。この射に沿って相対類を引き戻し、その後に cap 積を取ります。

支持付きcap積は相対コホモロジー類と局所有限ホモロジーの組から閉集合上の局所有限ホモロジー類を作る演算であり、ここでは Fulton, §19.1 の演算と自然性を使います。ここでは $f^{-1}(S^{an})=T_S^{an}$ なので、相対コホモロジーの引き戻しの型は

$$
f^*:H^{2r}(Y^{an},Y^{an}\setminus S^{an})
\to H^{2r}(T^{an},T^{an}\setminus T_S^{an})
$$

です（$f$ は解析化した連続写像も表します）。全空間に押し出すと通常のcap積になります。$r=0$ なら $S$ は $Y$ の開閉部分であり、相対類は $S$ 上で1、補集合上で0となる0次類とします。この場合のGysin写像は対応する開閉部分への制限です。

<a id="def-cyc10-top-gysin"></a>

<!-- formal-statement-start -->
> **定義（位相的refined Gysin写像）**
> 滑らかな複素射影多様体間の閉埋込み $i:S\hookrightarrow Y$ の一定の複素余次元を $r\ge0$ とする。射影スキームからの射 $f:T\to Y$ と $T_S=S\times_Y T$ に対し、相対双対類 $u_i$ を引き戻して支持付きcap積を取る写像
>
$$
i_{\mathrm{top}}^!:H_j(T^{an})\longrightarrow H_{j-2r}(T_S^{an}),
\qquad
b\longmapsto f^*u_i\frown b
$$

> を位相的refined Gysin写像とする。
<!-- formal-statement-end -->



<!-- definition-example-start: def-cyc10-top-gysin -->
**定義の確認**。$Y=T=\mathbb P^1$、$f=\operatorname{id}$、$S=\{P\}$ とします。$r=1$、小円板における $u_i$ の評価は複素向きで1です。[相対双対類とcapによる復元](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-relative-dual)により $u_i\frown[Y]_{\mathrm{top}}=[P]_{\mathrm{top}}\in H_0(P)$。実次数が2下がることと符号が正であることを確認できました。
<!-- definition-example-end -->

<a id="thm-cyc10-gysin-comparison"></a>

<!-- formal-statement-start -->
> **定理（代数的Gysin写像と位相的Gysin写像の比較）**
> 滑らかな複素射影多様体間の一定の複素余次元 $r$ の閉埋込み $i:S\hookrightarrow Y$、射影スキームからの射 $T\to Y$ を取る。代数側の $i^!$ は[refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin)、位相側は直前の[定義](#def-cyc10-top-gysin)による。$T_S=S\times_Y T$ とし、$a\in CH_d(T)$ とする。次式は $H_{2d-2r}(T_S^{an})$ で成立する。
>
$$
c_{T_S}(i^!a)=i_{\mathrm{top}}^!c_T(a).
$$
<!-- formal-statement-end -->

この定理は Fulton, *Intersection Theory*, 2nd ed., §19.2, Theorem 19.2 の滑らかな埋込みの場合です。代数側の $i^!$ は[refined Gysin写像](../CYC8/index.md#def-cyc8-refined-gysin)です。一般の比較証明は法錐への変形と局所有限ホモロジーの特殊化の比較を要するので引用します。代数側の変形は元の部分の類を法錐へ移し、束の引き戻しを逆にします。位相側で対応する法方向の演算が相対双対類とのcap積です。交叉が横断しないときにも定理を使用できる点が本質です。

$T=Y$ で $S,Y$ が滑らかな場合、任意の $b=D_Y(v)$ に対し、[cap積の自然性](../../../幾何系/ATOP/ATOP35/index.md#thm-atop35-naturality)と支持付きcap積の結合性、および[相対双対類による基本類の復元](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-relative-dual)（正余次元の場合）から

$$
i_{\mathrm{top}}^!b
=u_i\frown(v\frown[Y]_{\mathrm{top}})
=i^*v\frown(u_i\frown[Y]_{\mathrm{top}}).
$$

支持付きcap積 $u_i\frown[Y]_{\mathrm{top}}$ は $S$ 上の基本類そのものです。従って

$$
i_{\mathrm{top}}^!b=i^*v\frown[S]_{\mathrm{top}}=D_S(i^*v).
$$

$u_i$ は偶数次数なので順序交換の符号は正です。つまりホモロジーでは $2r$ 次数下がりますが、双対で見れば通常の引き戻しは次数を変えません。余次元0でも開閉部分への制限で同じ式が成り立ちます。ここで引用した一般比較は、この滑らかな場合の計算だけからは従いません。

### 4.2 対角に適用する

<a id="thm-cyc10-ring-map"></a>

<!-- formal-statement-start -->
> **定理（サイクル類写像の積との両立）**
> 滑らかな連結複素射影多様体 $X$ の整数 $0\le p,q\le n=\dim_{\mathbb C}X$ と任意の $a\in CH^p(X)$、$b\in CH^q(X)$ に対し、
>
$$
\operatorname{cl}_X(a\cdot b)=
\operatorname{cl}_X(a)\smile\operatorname{cl}_X(b).
$$

> さらに $\operatorname{cl}_X([X])=1$ であり、余次元 $p$ を次数 $2p$ に対応させた次数付き環準同型を得る。
<!-- formal-statement-end -->

見取り図：外積を作った後、対角で代数的に引き戻すのが前講の交叉積です。位相側では外積をコホモロジーへ移し、対角で通常の引き戻しをするとcup積になります。

<!-- proof-start -->
### 証明

$u=\operatorname{cl}_X(a)$、$v=\operatorname{cl}_X(b)$ と置きます。複素多様体の積の向きは因子の向きを並べたものです。整部分の滑らかな部分で局所有限基本類の外積が積の基本類となり、[特異部分を越える延長の一意性](#thm-cyc10-fundamental-class)と[固有包含への自然性](#thm-cyc10-rational-descent)から、任意のサイクルの外積について

$$
c_{X\times X}(a\times b)=c_X(a)\times c_X(b).
$$

ここで局所有限鎖の外積とcap積の両立は Fulton, §19.1 の外積・双対性の性質を使用しています。複素次元から来る次数はすべて偶数なので、cap積と外積の交換符号は正です。射影を $p_1,p_2:X\times X\to X$ とすると

$$
c_X(a)\times c_X(b)
=D_{X\times X}(p_1^*u\smile p_2^*v).
$$

[滑らかな対角の正則性](../CYC9/index.md#prop-cyc9-regular-diagonal)より、対角 $\Delta:X\hookrightarrow X\times X$ の複素余次元は $n$ です。[対角による交叉積](../CYC9/index.md#def-cyc9-intersection-product)と[Gysin写像の比較](#thm-cyc10-gysin-comparison)を $i=\Delta,T=Y=X\times X$ に適用すると

$$
c_X(a\cdot b)=\Delta_{\mathrm{top}}^!D_{X\times X}(p_1^*u\smile p_2^*v).
$$

前節の滑らかな場合の計算から、右辺は $D_X(\Delta^*(p_1^*u\smile p_2^*v))$ です。[cup積の自然性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-naturality)と $p_1\Delta=p_2\Delta=\operatorname{id}_X$ により

$$
\Delta^*(p_1^*u\smile p_2^*v)=u\smile v.
$$

$D_X^{-1}$ を作用させれば主張を得ます。次数も $2(2n-p-q)-2n=2(n-p-q)$ のホモロジーから $2(p+q)$ のコホモロジーとなります。$p+q>n$ では負次元のChow群とホモロジー群が零で、$H^{2(p+q)}(X^{an})$ も実次元 $2n$ を超えるため零です。最後に $D_X(1)=[X]_{\mathrm{top}}$ なので単位元が保たれます。
<!-- proof-end -->

この論証は Fulton, §19.2, Corollary 19.2(b) の環準同型性を、対角の構成を通して導出したものです。特異な周囲空間では $D_X$ が同型とは限らないので、同じ定義でコホモロジー環への写像を得ることはできません。例えば二直線が交わる射影曲線の $H_2$ は $\mathbb Z^2$（二つの球面の一点和）ですが $H^0=\mathbb Z$ です。

## 5. 次数と交叉を計算する

$X$ が滑らかな連結複素射影 $n$ 次元多様体なら、零次元サイクルの[次数](../CYC3/index.md#def-cyc3-degree)は点の係数の総和です。点の複素向きは正なので

$$
\deg z=\langle\operatorname{cl}_X(z),[X]_{\mathrm{top}}\rangle,\qquad z\in CH^n(X).
$$

<a id="prop-cyc10-plane-degree"></a>

<!-- formal-statement-start -->
> **命題（射影平面の曲線のサイクル類）**
> 複素射影平面の次数 $m$ の非零斉次多項式が定める有効因子 $C$ と、直線の双対類 $h\in H^2(\mathbb P^{2,an})$ に対し、
>
$$
\operatorname{cl}_{\mathbb P^2}([C])=mh.
$$

> 特に次数 $m,l$ の二つの有効因子の交叉の次数は $ml$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$F$ を $C$ の斉次方程式、$L$ を非零一次形式とします。商 $F/L^m$ は次数0なので射影平面の有理関数です。その因子は $[C]-m[V(L)]$ です。例えば共通因子 $L$ があっても零点と極の次数を差し引くのでこの式は成立します。

[基本類の有理同値への降下](#thm-cyc10-rational-descent)より $[C]$ と $m[V(L)]$ の像は等しく、定義から $mh$ です。第二の曲線を $C'$ とすると[積との両立](#thm-cyc10-ring-map)によって

$$
\operatorname{cl}([C]\cdot[C'])=(mh)\smile(lh)=mlh^2.
$$

[射影空間のコホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)では $h^2$ の基本類上の評価は1です。零サイクルの次数の評価式に代入すると $ml$ です。
<!-- proof-end -->

例えば二次曲線と三次曲線の交叉類の次数は6です。二次曲線が二重直線であっても同じです。集合として交点を数えるのではなく、代数的交叉の係数を保持しているためです。

## 6. 演習

<a id="ex-cyc10-a1"></a>

### CYC10-A1 複素向きの判定

- Level: A

複素直線の基底を $1$ から $-3+4i$ に替える。実行列と行列式を求め、向きを判定せよ。

<!-- solution-start -->
**詳細解答**

新しい複素基底は非零であり、

$$
-3+4i=-3\cdot1+4\cdot i,\qquad
i(-3+4i)=-4\cdot1-3\cdot i.
$$

旧実基底 $(1,i)$ に対する係数を列として並べると

$$
\begin{pmatrix}-3&-4\\4&-3\end{pmatrix}.
$$

行列式は $9+16=25>0$ です。[複素向きの整合性](#prop-cyc10-orientation)の一般式でも $|-3+4i|^2=25$ となり、向きは同じです。
<!-- solution-end -->

<a id="ex-cyc10-a2"></a>

### CYC10-A2 次数の変換

- Level: A

滑らかな連結複素射影5次元多様体内の複素2次元の整部分の基本類とサイクル類の次数を求めよ。

<!-- solution-start -->
**詳細解答**

複素2次元なので基本類は実4次元、すなわち $H_4$ に属します。周囲の実次元は10なので[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)の逆で $H^{10-4}=H^6$ に移ります。余次元 $5-2=3$ の2倍と一致します。
<!-- solution-end -->

<a id="ex-cyc10-a3"></a>

### CYC10-A3 特異曲線

- Level: A

整な射影曲線 $V$ の特異集合が3点であるとする。滑らかな部分を $U$ とし、$H_2(V^{an})\to H_2^{BM}(U^{an})$ が同型となることを完全列から示せ。

<!-- solution-start -->
**詳細解答**

特異集合 $S$ は有限集合で、$H_2(S)=H_1(S)=0$ です。第2節の局所有限ホモロジーの完全列を次数2で書くと

$$
0\to H_2(V^{an})\to H_2^{BM}(U^{an})\to0.
$$

$V^{an}$ はコンパクトなので通常のホモロジーを使えます。左の零から単射、右の零から全射が従い、[基本類の延長](#thm-cyc10-fundamental-class)のこの場合が確認できました。
<!-- solution-end -->

<a id="ex-cyc10-a4"></a>

### CYC10-A4 主因子

- Level: A

射影直線の座標 $t$ に対し $r=(t-1)^3/(t+2)^2$ の因子とそのサイクル類を計算せよ。

<!-- solution-start -->
**詳細解答**

$t=1$ で零点の位数3、$t=-2$ で極の位数2です。無限遠点では $s=1/t$ とすると

$$
r=s^{-1}\frac{(1-s)^3}{(1+2s)^2}.
$$

右の分数は $s=0$ で1なので極の位数1です。従って[主因子](../CYC1/index.md#def-cyc1-cycle-divisor)は $3[1]-2[-2]-[\infty]$。各点の双対類は[射影空間のコホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)により同じ $h\in H^2(\mathbb P^{1,an})$ なので像は $(3-2-1)h=0$ です。[有理同値への降下](#thm-cyc10-rational-descent)を具体的に確認しました。
<!-- solution-end -->

<a id="ex-cyc10-b1"></a>

### CYC10-B1 重複度と位相

- Level: B

$\mathbb P^2$ 上の直線 $L$ の二重化 $D$ と $L$ は同じ点集合を持つ。基本サイクルとサイクル類、および別の直線 $M$ との交叉の次数を比較せよ。

<!-- solution-start -->
**詳細解答**

$L$ の生成点で局所方程式を $u=0$ とすれば $D$ は $u^2=0$ です。$R=\mathcal O_{\mathbb P^2,\eta_L}$（$\eta_L$ は直線の生成点）と置きます。$u$ はその局所方程式であり、$D$ の生成点の局所環は $R/(u^2)$ です。組成列

$$
0\subset (u)/(u^2)\subset R/(u^2)
$$

の二つの商はともに剰余体 $R/(u)$ と同型なので長さ2です。

[基本サイクル](../CYC3/index.md#def-cyc3-fundamental-cycle)は $[D]=2[L]$。定義から $\operatorname{cl}([D])=2h$、$\operatorname{cl}([L])=h$ です。

[積との両立](#thm-cyc10-ring-map)によって $D$ と $M$ の交叉類の像は $2h^2$、$L$ と $M$ では $h^2$ です。基本類への評価はそれぞれ2と1。位相空間が同じでもサイクルの係数を落とせないと分かります。
<!-- solution-end -->

<a id="ex-cyc10-b2"></a>

### CYC10-B2 滑らかな埋込みのGysin

- Level: B

$i:\mathbb P^1\hookrightarrow\mathbb P^2$ を直線の包含とする。$\mathbb P^2$ の直線のホモロジー類に $i_{\mathrm{top}}^!$ を作用させよ。

<!-- solution-start -->
**詳細解答**

周囲の双対写像で直線の類は $D_{\mathbb P^2}(h)$ です。第4.1節で得た式を $v=h$ に適用すると

$$
i_{\mathrm{top}}^!D_{\mathbb P^2}(h)=D_{\mathbb P^1}(i^*h).
$$

$i^*h$ は $\mathbb P^1$ の点の双対類です。実際、別の直線 $M$ を取れば $M$ は $i(\mathbb P^1)$ と一点で横断し、[複素向きの整合性](#prop-cyc10-orientation)で交点符号は正です。法円板上の相対双対類を引き戻すとその点の双対類となります。従って $D_{\mathbb P^1}(i^*h)=[P]_{\mathrm{top}}$。入力は $H_2$、出力は $H_0$ で、同じ直線の自己交叉も一点の類になります。
<!-- solution-end -->

<a id="ex-cyc10-b3"></a>

### CYC10-B3 積空間の二つの因子

- Level: B

$X=\mathbb P^1\times\mathbb P^1$ とし、$A=[P\times\mathbb P^1]$、$B=[\mathbb P^1\times Q]$ とする。$h$ を $\mathbb P^1$ の点の双対類とし、$u=p_1^*h,v=p_2^*h$ とする。$(2A+3B)(4A-B)$ のサイクル類と次数を求めよ。

<!-- solution-start -->
**詳細解答**

$A,B$ はそれぞれ一方の点の逆像です。法円板は対応する因子の小円板なので、[相対双対類の復元](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-relative-dual)から $\operatorname{cl}(A)=u$、$\operatorname{cl}(B)=v$ です。

[射影直線のコホモロジー環](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring)では $h^2=0$ なので[cup積の自然性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-naturality)から $u^2=v^2=0$。二つの因子は一点で横断し、[複素向きの整合性](#prop-cyc10-orientation)で符号は正なので、[横断交叉とcup積の一致](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-geometric-intersection)により $uv$ の評価は1です。

[積との両立](#thm-cyc10-ring-map)により

$$
(2u+3v)(4u-v)=8u^2-2uv+12vu-3v^2=10uv.
$$

$u,v$ の次数は2で、[次数付き可換性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)の符号は $(-1)^{2\cdot2}=1$、従って $vu=uv$。基本類への評価は10、従って次数も10です。
<!-- solution-end -->

<a id="ex-cyc10-c1"></a>

### CYC10-C1 対角の類を決める

- Level: C

$X=\mathbb P^1$ とし、$X\times X$ の対角を $\Delta$ とする。$u,v$ を前問と同じ記号とし、$\operatorname{cl}([\Delta])$ を $u,v$ の一次結合として求めよ。対角の自己交叉の次数と、対角の通常の引き戻し $\Delta^*(u\smile v)$ を計算し、それらが異なる演算である理由を説明せよ。

<!-- solution-start -->
**詳細解答**

[コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)では各因子のコホモロジーは自由なので $H^2(X\times X)=\mathbb Zu\oplus\mathbb Zv$ です。$\operatorname{cl}([\Delta])=au+bv$ と置きます。

対角と $P\times X$ は $(P,P)$ で横断します。接空間で対角方向は $(w,w)$、第一座標固定方向は $(0,z)$ です。和が零なら $w=0$、続いて $z=0$、両者は複素1次元なので直和が周囲全体です。従って[複素向きの整合性](#prop-cyc10-orientation)で交点の符号は正で、[横断交叉とcup積の一致](../../../幾何系/ATOP/ATOP42/index.md#thm-atop42-geometric-intersection)から

$$
1=\langle(au+bv)u,[X\times X]_{\mathrm{top}}\rangle=b.
$$

ここで $u^2=0$、$uv$ の評価は1です（[B3の計算](#ex-cyc10-b3)）。$X\times Q$ との交叉も $(Q,Q)$ で横断します（方向 $(w,w)$ と $(z,0)$ の直和）。こちらも交点符号は正です。今度は $v$ を掛けると、

$$
1=\langle(au+bv)v,[X\times X]_{\mathrm{top}}\rangle
=a\langle uv,[X\times X]_{\mathrm{top}}\rangle=a.
$$従って $\operatorname{cl}([\Delta])=u+v$ です。

[積との両立](#thm-cyc10-ring-map)を対角の自己交叉に使うと

$$
\operatorname{cl}([\Delta]^2)=(u+v)^2=2uv.
$$

よって自己交叉の次数は2です。一方 $p_1\Delta=p_2\Delta=\operatorname{id}_X$ なので[cup積の自然性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-naturality)から

$$
\Delta^*(u\smile v)=h\smile h=0
$$

です。後者は次数4を保つ引き戻しで、$H^4(\mathbb P^{1,an})=0$ へ行きます。自己交叉は周囲の $CH^2(X\times X)$ での積であり、対角のクラスそのものを引き戻すなら $\Delta^*(u+v)=2h$ となります。この $2h$ の評価が自己交叉の次数2に対応します。入力と出力の空間・次数を明示すれば矛盾はありません。
<!-- solution-end -->

## 7. 次講への接続

代数的交叉と位相的cup積を同じ計算に載せられるようになりました。ただし、サイクル類写像が一般に単射や全射であるとは限りません。次講では、どのサイクルを同じとみなすかという問題を、有理同値・代数的同値・ホモロジー的同値・数値的同値の違いとして扱います。

参考文献：W. Fulton, [Intersection Theory](https://link.springer.com/book/10.1007/978-1-4612-1700-8), 2nd ed., Springer, 1998, §1.6, §§19.1–19.2（pp. 370–383、特に Lemma 19.1.3、Theorem 19.2、Corollary 19.2）。
