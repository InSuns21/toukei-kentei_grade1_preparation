# ETO11 曲線のWeil予想：Jacobian・Frobenius・正値性による証明

前講の[有限体上のLefschetz跡公式](../ETO10/index.md#thm-eto10-trace)は、曲線の点数を次数1の行列の冪の跡に帰着しました。しかし行列の固有値がどの程度大きいかは跡公式だけでは分かりません。例えば種数1で行列式が5でも、固有値1と5を持つ行列では点数の誤差は5の冪と同じ程度です。曲線ではこのような組はなぜ排除されるのでしょうか。楕円曲線の[Hasse評価](../../EC/EC8/index.md#thm-ec8-hasse)で次数の正値性を使ったように、一般の曲線でも正値性を利用します。ただし今度は曲線そのものではなく、その Jacobian の自己準同型を扱います。

以下、$k=\mathbb F_q$、$q=p^r$、$K=\bar k$、$\ell\ne p$ を素数とします。$C/k$ は滑らかな幾何的連結射影曲線、$g$ はその種数、$\bar C=C_K$ です。

## 1. Jacobian と偏極

[曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks)により、曲線の次数1の群は Jacobian $J=\operatorname{Pic}^0_{C/k}$ の等分点から作れます。Jacobian は次元 $g$ のアーベル多様体（滑らかで射影的な幾何的連結代数群）で、幾何点は次数0の直線束の同型類です。加法は直線束のテンソル積です。$g=0$ なら次数1は零なので、以下の自己準同型の議論では $g>0$ とします。

一般にアーベル多様体 $A$ の双対 $A^\vee$ は、代数的に自明な直線束（直線束の族を通じて自明な直線束と結ばれるもの）の同型類を表すアーベル多様体です。群準同型 $u:A\to B$ の双対 $u^\vee:B^\vee\to A^\vee$ は直線束の引き戻しで定まります。引き戻しの合成順が逆なので $(uv)^\vee=v^\vee u^\vee$ です。ここでは双対の存在、標準的な二重双対同型 $A\simeq A^{\vee\vee}$ を引用します。

射影空間への埋め込みを与える直線束の正の冪を持つ直線束を豊富な直線束といいます。豊富な直線束 $\mathcal L$ があれば、点 $a$ による平行移動 $t_a(x)=x+a$ と元の直線束を比較できます。こうして $A$ と $A^\vee$ を関連付けるのが偏極です。有限な核スキームを持つ全射の群準同型を同種写像といいます。楕円曲線での[同種写像](../../EC/EC4/index.md#def-ec4-isogeny)の高次元版です。幾何点としての核が一点でも、非分離の場合には核スキームが自明とは限りません。

<a id="def-eto11-polarization"></a>

<!-- formal-statement-start -->
> **定義（アーベル多様体の偏極）**
>
> 体 $k$ 上のアーベル多様体 $A$ から双対 $A^\vee$ への同種写像 $\lambda$ で、代数閉包上のある豊富な直線束 $\mathcal L$ に対し
$$
\lambda(a)=[t_a^*\mathcal L\otimes\mathcal L^{-1}]
$$
> と表されるものを偏極とする。$\lambda$ が同型である場合は主偏極という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto11-polarization -->
**定義の確認**。楕円曲線 $E$ の原点を $O$ とし、$\mathcal L=\mathcal O_E([O])$ を取ります。次数1なので豊富です（曲線上では正次数の直線束は豊富）。

$[P]$ を点 $P$ の因子、$\mathcal O_E(D)$ を因子 $D$ に対応する直線束とします。ここで $t_a^*$ は直線束の引き戻しです。$t_a$ は逆写像 $t_{-a}$ を持つので、点因子の引き戻しには重複度1で $-a$ が現れます。従って

$$
t_a^*\mathcal L=\mathcal O_E([-a]),\qquad
t_a^*\mathcal L\otimes\mathcal L^{-1}
=\mathcal O_E([-a]-[O]).
$$

[次数0の因子と群の点](../../EC/EC4/index.md#lem-ec4-divisor-sum) による楕円曲線の点と次数0の直線束の対応 $b\mapsto[\mathcal O_E([b]-[O])]$ は群同型であるという Jacobian の種数1の比較を使うと、この写像はその同型と $a\mapsto-a$ の合成です。ここで用いる種数1の比較は幾何点の群同型だけでなく、原点を持つ楕円曲線とその双対のアーベル多様体としての同型です。逆写像も射なので核スキームは自明、全射かつ同型であり、主偏極です。
<!-- definition-example-end -->

一般の Jacobian にも $k$ 上の標準主偏極があります。これは Jacobian の存在と偏極に関する外部定理です。以下ではこの構成の証明を引用し、偏極から固有値評価までを導出します。種数1の点の対応と一般の Jacobian の構成については Milne, *Abelian Varieties*, §6, Part III および [Kedlaya, Weil cohomology, 6.0.2](https://kskedlaya.org/weil-cohom/chapter-6.html) を参照してください。

## 2. 自己準同型の随伴を作る

群準同型 $A\to A$ の集合は点ごとの加法と写像の合成を積として環 $\operatorname{End}_k(A)$ になります。整数 $n$ は $n$ 倍写像 $[n]$ として作用します。

積 $uv$ は $u\circ v$（先に $v$、次に $u$）、$1=[1]$ は恒等写像です。有理係数で線形結合できるように
$$
D=\operatorname{End}_k(A)\otimes_{\mathbb Z}\mathbb Q
$$
を取ります。同種写像は有理係数の準同型空間では逆を持ちます。実際、核を消す正整数 $n$ を選ぶと $[n]$ は同種写像を経由して因子化するので、その因子を $n$ で割った写像が逆です。

通常の内積空間では転置や随伴を使います。ここでは偏極を介して双対写像を $A$ から $A$ への写像に戻すことで随伴を作ります。

<a id="def-eto11-rosati"></a>

<!-- formal-statement-start -->
> **定義（Rosati対合）**
>
> 体 $k$ 上の正次元アーベル多様体 $A$ と $k$ 上の偏極 $\lambda:A\to A^\vee$ に対し、$D=\operatorname{End}_k(A)\otimes_{\mathbb Z}\mathbb Q$ 上の写像
$$
u^\dagger=\lambda^{-1}u^\vee\lambda
$$
> を Rosati 対合とする。双対写像は有理係数へ線形に延長して用いる。
<!-- formal-statement-end -->

偏極は二重双対との同一視の下で $\lambda^\vee=\lambda$ を満たします（偏極の標準性質を引用）。従って
$$
\begin{aligned}
(uv)^\dagger&=\lambda^{-1}v^\vee u^\vee\lambda
=v^\dagger u^\dagger,\\
(u^\dagger)^\dagger
&=\lambda^{-1}\lambda^\vee u^{\vee\vee}
(\lambda^{-1})^\vee\lambda=u .
\end{aligned}
$$
加法・有理数倍は双対と可換であるため、この写像は有理線形で、積の順を逆にする対合です。

<!-- definition-example-start: def-eto11-rosati -->
**定義の確認**。任意の偏極付き正次元 $A$ に対して $u=[2]$ を取ると、双対写像は $[2]$（双対への加法を保つ）です。偏極は群準同型なので $[2]\lambda=\lambda[2]$。よって

$$
\lambda^{-1}[2]\lambda=[2].
$$

有理数倍 $[1/2]=\tfrac12[1]$ も有理自己準同型として同じ理由で自分自身に移ります。これは標数2でも $D$ の中での等式であって、通常の射としての半分を定義しているわけではありません。整数倍が中心にあること、双対の定義と逆写像を使って実際に随伴を計算しました。
<!-- definition-example-end -->

### 2.1 正値性はどの空間で成立するのか

[Jacobianのl進Tate加群](../ETO8/index.md#def-eto8-jacobian-tate)と同じ等分点の逆極限で、任意のアーベル多様体 $A/k$ に対して

$$
T_\ell A=\varprojlim_n A(\bar k)[\ell^n],\qquad
V_\ell A=T_\ell A\otimes_{\mathbb Z_\ell}\mathbb Q_\ell
$$

を作ります。遷移写像は $[\ell]$ です。$\ell$ は体 $k$ で可逆とし、等分点群の構造定理（Kedlaya 6.0.3–8）により次元は $2\dim A$ です。自己準同型の各等分点群への作用は遷移写像と可換なので $D$ の線形表現を得ます。

この表現が自己準同型の情報を失わず、異なる素数で作った加群から同じ特性多項式を得られることが次の入力です。

<a id="thm-eto11-tate-representation"></a>

<!-- formal-statement-start -->
> **定理（アーベル多様体のTate表現と特性多項式）**
>
> 体 $k$ 上の正次元アーベル多様体 $A$ に対して、$D=\operatorname{End}_k(A)\otimes_{\mathbb Z}\mathbb Q$ は有限次元有理代数である。$k$ で可逆な素数 $\ell$ に対し
>
$$
D\longrightarrow\operatorname{End}_{\mathbb Q_\ell}(V_\ell A)
$$
>
> は単射である。任意の $u\in\operatorname{End}_k(A)$ の Tate 加群上の特性多項式は整数係数であり、$\ell$ に依存しない。
<!-- formal-statement-end -->

これは Milne, *The Riemann Hypothesis over Finite Fields*, 2015, §1, Proposition 1.26 およびその前の特性多項式の構成、Kedlaya 6.0.4–5, 6.0.10 を引用したものです。整数係数の自己準同型の作用の跡は整数になります。有理自己準同型の場合も分母を払って整数係数の自己準同型に帰着できるので、その跡は有理数です。

以下では自己準同型 $u$ の Tate 加群への線形作用を $\rho_\ell(u)$ と書き、$\operatorname{Tr}(u)=\operatorname{tr}(\rho_\ell(u))$ とします。すなわち自己準同型代数そのものの左乗算の跡ではありません。

双線形とは各引数について線形、対称とは $B(u,v)=B(v,u)$、正定値とは非零の $u$ について $B(u,u)>0$ となることです。

<a id="thm-eto11-rosati-positive"></a>

<!-- formal-statement-start -->
> **定理（Rosati正値性）**
>
> 体 $k$ 上の正次元アーベル多様体 $A$ に $k$ 上の偏極 $\lambda$ を与える。$\ell$ を $k$ で可逆な素数とする。$D=\operatorname{End}_k(A)\otimes_{\mathbb Z}\mathbb Q$ とし、$u^\dagger$ をその Rosati 対合、$\operatorname{Tr}$ を有理 Tate 加群への作用の跡とする。このとき
$$
B(u,v)=\operatorname{Tr}(uv^\dagger)
$$
> は $D$ 上の対称な有理双線形形式であり、$u\ne0$ なら $B(u,u)>0$ である。
<!-- formal-statement-end -->

これは Milne, 同論文 Theorem 1.27 および Kedlaya, Theorem 6.0.14 の正値性定理を引用したものです。幾何学的な証明では豊富な因子の交叉数が正であることを用います。本講ではその交叉理論による証明を前提とします。重要なのは $\mathbb Q_\ell$ 上の符号ではなく、有理数である跡を実数とみなしたときの符号です。

例えば $u=[a]$、$v=[b]$（$a,b\in\mathbb Q$）では $v^\dagger=v$ で、$uv^\dagger$ の Tate 加群への作用は $ab$ 倍です。$d=\dim A>0$ なら
$$
B([a],[b])=2dab,\qquad B([a],[a])=2da^2.
$$
非零の有理数 $a$ では確かに正です。これが全ての自己準同型へ拡張されることが正値性定理の内容です。

## 3. Frobenius とその随伴

$A$ を $k=\mathbb F_q$ 上のアーベル多様体とし、$\pi:A\to A$ を [有限体上のFrobenius射](../ETO7/index.md#def-eto7-scheme-frobenius) とします。

幾何点上では座標を $q$ 乗するので Tate 加群には算術 Frobenius $\sigma:a\mapsto a^q$ として作用します。以下では Tate 加群上の作用を

$$
\pi x=\rho_\ell(\pi)x
$$

と略記します。ここで必要な入力は、偏極が $k$ 上に定義されていることです。

偏極付き Weil pairing は、Tate 加群の二つの元を $\mathbb Q_\ell(1)$ に移す双線形写像です。有限段階の等分点とその双対の評価写像から作られ、極限を取って有理係数に拡大します。以下ではその非退化性（全ての相手との値が零なら元は零）、交代性、$k$ 上の Galois 作用との可換性、および双対写像との随伴関係を引用します（Milne 同論文 Theorem 1.30 の証明）。

交代性は $e(x,x)=0$ を意味し、正値性とは異なります。双対との随伴関係は、[Rosati対合](#def-eto11-rosati) によって $e(ux,y)=e(x,u^\dagger y)$ と書けます。

値域の $\mathbb Q_\ell(1)$ 上の算術作用は [有限係数のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) を極限へ移すと $q$ 倍です。

<a id="thm-eto11-frobenius-adjoint"></a>

<!-- formal-statement-start -->
> **定理（FrobeniusとRosati随伴の積）**
>
> 有限体 $\mathbb F_q$ 上の正次元アーベル多様体 $A$ とその体上の偏極 $\lambda$ に対し、$\pi$ を $q$ 乗 Frobenius 射とすると
$$
\pi^\dagger\pi=\pi\pi^\dagger=[q]
$$
> が $\operatorname{End}_{\mathbb F_q}(A)\otimes_{\mathbb Z}\mathbb Q$ で成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

Weil pairing では Frobenius を両方の引数に作用させると値が $q$ 倍になります。一方、一方の引数の作用を随伴として移動すると積 $\pi^\dagger\pi$ が現れます。この二つの計算を比較します。

<!-- proof-start -->
### 証明

$V=V_\ell A$ とし、偏極付き Weil pairing を $e:V\times V\to\mathbb Q_\ell(1)$ とします。$x,y\in V$ に対し、随伴関係と Galois 作用との可換性から
$$
\begin{aligned}
e(x,\pi^\dagger\pi y)
&=e(\pi x,\pi y)\\
&=\sigma e(x,y)\\
&=q e(x,y)=e(x,qy).
\end{aligned}
$$
従って $e(x,(\pi^\dagger\pi-q)y)=0$ が全ての $x,y$ に成り立ちます。非退化性により $(\pi^\dagger\pi-q)y=0$。[アーベル多様体のTate表現と特性多項式](#thm-eto11-tate-representation) の単射性から $D$ でも $\pi^\dagger\pi=[q]$ です。

有限次元代数 $D$ で $q^{-1}\pi^\dagger$ は $\pi$ の左逆です。左から $\pi$ を掛ける線形写像は単射（左逆がある）なので全射です。

従って $\pi b=1$ となる $b\in D$ があり、左逆を $a=q^{-1}\pi^\dagger$ と書けば

$$
a=a(\pi b)=(a\pi)b=b.
$$

右逆と左逆は一致します。よって $\pi\pi^\dagger=[q]$ も成立します。
<!-- proof-end -->

$q$ 乗 Frobenius に対応する Verschiebung（移送写像）$V_q:A\to A$ は、相対 Frobenius と双対の相対 Frobenius を用いて作る群準同型です。

$q=p^r$ では $r$ 段の相対移送写像の合成であり、$V_q\pi=[q]=\pi V_q$ を満たします。この存在はアーベル多様体の Frobenius と移送写像の標準定理として引用します。

従って上の定理により $D$ では $V_q=q\pi^{-1}=\pi^\dagger$ です（[FrobeniusとRosati随伴の積](#thm-eto11-frobenius-adjoint)）。Frobenius 自体が非分離でも有理自己準同型として逆を使えることと、射として逆同型を持つことは別です。

## 4. 正値性から複素固有値の絶対値へ

随伴との積が $q$ であるだけでは絶対値は決まりません。例えば実二次元で $M=\operatorname{diag}(1,4)$、交代形式の行列を
$$
S=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
$$
とすると、列ベクトル $x,y$ に対する形式は $x^{\mathsf T}Sy$ であり、両方に $M$ を作用させると $x^{\mathsf T}M^{\mathsf T}SMy$ となります。実際、

$$
SM=\begin{pmatrix}0&4\\-1&0\end{pmatrix},\qquad
M^{\mathsf T}SM=\begin{pmatrix}0&4\\-4&0\end{pmatrix}=4S.
$$

しかし固有値は1と4です。交代形式は正定値な内積ではないためです。そこで [Rosati正値性](#thm-eto11-rosati-positive) を使い、点の空間ではなく自己準同型の空間に正定値内積を作ります。

<a id="thm-eto11-absolute-value"></a>

<!-- formal-statement-start -->
> **定理（Frobenius固有値の絶対値）**
>
> 有限体 $\mathbb F_q$ 上の正次元アーベル多様体 $A$ とその体上の偏極を考える。$\pi$ を $q$ 乗 Frobenius 射、$\ell$ を標数と異なる素数とする。$\pi$ の $V_\ell A$ 上の特性多項式を整数係数多項式として複素数体上で分解する。このとき全ての根 $\alpha$ は
$$
|\alpha|=\sqrt q
$$
> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

自己準同型に左から $\pi$ を掛ける操作は、正値な長さを $\sqrt q$ 倍にします。その操作の複素固有値は全て半径 $\sqrt q$ の円上にあります。さらに $\pi$ 自身の Tate 加群上の作用は、この操作が満たす多項式を同じく満たします。これが二つの空間を結ぶ橋です。

<!-- proof-start -->
### 証明

$D$ を有理自己準同型代数とし、$D_{\mathbb R}=D\otimes_{\mathbb Q}\mathbb R$ とします。[Rosati正値性](#thm-eto11-rosati-positive) の形式 $B$ はここへ実双線形に延長できます。

実数係数のベクトルは有理数係数のベクトルで近似できるので $B(x,x)\ge0$ です。

さらに、有理基底 $d_1,\ldots,d_n$ を選び、$G_{ij}=B(d_i,d_j)$ と置きます。これが Gram 行列です。$B$ の対称性と有理数値性から $G$ は有理対称行列です。$x=\sum_i a_i d_i$ なら双線形性により

$$
B(x,x)=\sum_{i,j}a_i a_jG_{ij}=a^{\mathsf T}Ga.
$$

従って元の形式の正値性を座標行列の正値性として判定できます。

もし $G$ が特異なら有理数上の掃き出しによって非零の有理核ベクトル $w$ が得られ、$w^{\mathsf T}Gw=0$ となって正値性に反します。

従って $G$ は非特異かつ半正定値です。実対称行列の正規直交固有基底での固有値は半正定値性から非負、非特異性から非零です。全て正なので、任意の非零ベクトルの二次式も正となります。

左乗算 $L_\pi(x)=\pi x$ を考えます。[Rosati対合](#def-eto11-rosati) の積の反転則により $(\pi y)^\dagger=y^\dagger\pi^\dagger$ です。跡の巡回性と [FrobeniusとRosati随伴の積](#thm-eto11-frobenius-adjoint) を用いると
$$
\begin{aligned}
B(L_\pi x,L_\pi y)
&=\operatorname{Tr}(\pi xy^\dagger\pi^\dagger)\\
&=\operatorname{Tr}(xy^\dagger\pi^\dagger\pi)\\
&=q B(x,y).
\end{aligned}
$$
従って $q^{-1/2}L_\pi$ は実内積の等長写像です。正規直交基底においてその行列は直交行列になります。

複素係数へ延長したとき、実内積から得られる Hermitian ノルムは $z=x+iy$（$x,y\in D_{\mathbb R}$）に対して $\|z\|^2=B(x,x)+B(y,y)$ です。$\beta=a+ib$（$a,b\in\mathbb R$）とすれば $\beta z=(ax-by)+i(bx+ay)$ であり、対称性により交差項が相殺されます。

$$
\begin{aligned}
\|\beta z\|^2
&=B(ax-by,ax-by)+B(bx+ay,bx+ay)\\
&=(a^2+b^2)(B(x,x)+B(y,y)).
\end{aligned}
$$$L_\pi z=\beta z$ で $z\ne0$ なら
$$
|\beta|^2\|z\|^2=\|L_\pi z\|^2=q\|z\|^2.
$$
正値性により $\|z\|^2>0$ なので $|\beta|^2=q$。

次に、有理基底での $L_\pi$ の特性多項式を $f(X)\in\mathbb Q[X]$ とします。[Cayley–Hamilton の定理](../../../基礎科目/LA/LA4/index.md#thm-la4-cayley-hamilton) により $f(L_\pi)=0$。

$D$ の単位元 $1$ に作用させると $L_\pi^j(1)=\pi^j$ なので $f(\pi)=0$ です。

Tate 加群への代数表現を適用しても $f(\pi|V_\ell A)=0$ が成立します。

その Tate 加群上の特性多項式 $h(X)$ は [アーベル多様体のTate表現と特性多項式](#thm-eto11-tate-representation)により整数係数です。$\mathbb Q_\ell$ の代数閉包上の全固有値は $f$ の根です。

従って重複度を含めれば $h$ は $f^{2\dim A}$ を割ります。この割り算は有理数係数で行っても余りが零です（係数体の拡大で余りが変わらないため）。

よって複素数上の $h$ の根も $f$ の根です。前段で示した $f$ の根の絶対値から結論が従います。
<!-- proof-end -->

この議論は $\mathbb Q_\ell$ を複素数体の部分体とみなしていません。共通の有理数係数多項式を通して複素固有値に移ることが必要です。

## 5. 曲線の点数とゼータ関数

$\pi$ を Jacobian の Frobenius とします。[曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) とその後の twist の計算により、$V_\ell J$ の算術作用を $M$ とすると、$H^1(\bar C,\mathbb Q_\ell)$ の幾何作用の行列は $U=qM^{-1}$ です。具体的には $H^1(\bar C,\mathbb Q_\ell(1))\simeq V_\ell J$ なので、twist なしの群の算術作用は、twist の算術作用 $q$ を除いた $q^{-1}M$ です。[算術・幾何Frobeniusの規約](../ETO7/index.md#def-eto7-field-frobenii) に従って逆作用を取ると

$$
U=(q^{-1}M)^{-1}=qM^{-1}.
$$

ここでは同型に対応する基底で両方の作用を表示しています。

従って Tate 加群の複素固有値が $\alpha_j$ なら次数1の幾何作用の固有値は $q/\alpha_j$ です。[Frobenius固有値の絶対値](#thm-eto11-absolute-value) によってこれも $\sqrt q$ となります。

<a id="thm-eto11-curve-weil"></a>

<!-- formal-statement-start -->
> **定理（曲線のWeil境界とゼータ零点）**
>
> $C$ を有限体 $\mathbb F_q$ 上の滑らかな幾何的連結射影曲線、$g$ をその種数とする。任意の整数 $m\ge1$ に対し、$N_m=\#C(\mathbb F_{q^m})$ とすると
$$
|N_m-(q^m+1)|\le 2gq^{m/2}.
$$
> またその有限体ゼータ関数は
$$
Z(C,t)=\frac{P(t)}{(1-t)(1-qt)},\qquad
P(t)=\prod_{j=1}^{2g}(1-\beta_jt)
$$
> と表され、$P$ は整数係数で、全ての相反根 $\beta_j$ が $|\beta_j|=\sqrt q$ を満たす。種数0では空積を1とする。
<!-- formal-statement-end -->

### 証明の見取り図

次数0と2の寄与は $1$ と $q^m$、次数1の寄与は $2g$ 個の固有値の冪の和です。各項の長さが $q^{m/2}$ なので和の絶対値を三角不等式で評価します。

<!-- proof-start -->
### 証明

$g>0$ の場合、[Frobenius固有値の絶対値](#thm-eto11-absolute-value) を $A=J$ とその標準主偏極に適用します。

比較の行列 $U=qM^{-1}$ の根を $\beta_j=q/\alpha_j$ と置くと $|\beta_j|=\sqrt q$ です。

[FrobeniusとRosati随伴の積](#thm-eto11-frobenius-adjoint) により $qM^{-1}$ は整数係数の自己準同型 $V_q$ の作用なので、[アーベル多様体のTate表現と特性多項式](#thm-eto11-tate-representation)からその特性多項式は整数係数です。

ゆえに $P(t)=\det(I-tU)$ も整数係数です。

[曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) により次数は0,1,2だけで、幾何作用はそれぞれ $1,U,q$ です。従って [有限体上のLefschetz跡公式](../ETO10/index.md#thm-eto10-trace) と複素根を用いた跡の計算から
$$
N_m=1-\operatorname{tr}(U^m)+q^m
=1+q^m-\sum_{j=1}^{2g}\beta_j^m.
$$
三角不等式により
$$
|N_m-(1+q^m)|
\le\sum_{j=1}^{2g}|\beta_j|^m
=2gq^{m/2}.
$$
[有限体ゼータの行列式表示と有理性](../ETO10/index.md#thm-eto10-rationality) で各次数の行列式を代入すれば、分子 $P(t)$、分母 $(1-t)(1-qt)$ となります。$g=0$ では次数1が零なので、同じ跡公式から $N_m=1+q^m$、$P=1$ です。
<!-- proof-end -->

$t=q^{-s}=\exp(-s\log q)$ と置くと、分子の零点は $q^{-s}=1/\beta_j$ を満たします。絶対値を取れば
$$
q^{-\operatorname{Re}s}=q^{-1/2},
\qquad \operatorname{Re}s=\tfrac12.
$$
分母の零点は $|t|=1$ または $q^{-1}$ で、分子の零点の絶対値 $q^{-1/2}$ とは違います。従って約分で消えることはありません。これが有限体上の曲線に対する Riemann 予想です。数体のゼータ関数の零点について直接結論するものではありません。

### 5.1 相反性と関数等式

相反根の絶対値だけでなく、双対性がゼータ関数の変数変換を制御します。

<a id="prop-eto11-functional-equation"></a>

<!-- formal-statement-start -->
> **命題（曲線ゼータの関数等式）**
>
> 有限体 $\mathbb F_q$ 上の滑らかな幾何的連結射影曲線 $C$ の種数を $g$、ゼータ関数を $Z(C,t)$、その分子を $P(t)$ とすると

$$
P(t)=q^gt^{2g}P(1/(qt)),\qquad Z(C,1/(qt))=q^{1-g}t^{2-2g}Z(C,t).
$$
<!-- formal-statement-end -->

### 証明の見取り図

次数1の交代形式から相反根の対と行列式を求め、分子と分母をそれぞれ変換します。

<!-- proof-start -->
### 証明

[エタールPoincaré双対性](../ETO9/index.md#thm-eto9-duality) と [エタールcup積の基本性質](../ETO9/index.md#thm-eto9-cup) を次数1に適用すると、非退化な交代形式（値域は次数2の一次元空間）が得られます。

次数1の基底 $b_1,\ldots,b_{2g}$ と次数2の基底 $\eta$ を選び、$b_i\cup b_j=S_{ij}\eta$ と定めます。$x,y$ を次数1の類の座標列とすると、双線形性からその cup 積は $(x^{\mathsf T}Sy)\eta$ です。非退化性により $S$ は可逆です。幾何 Frobenius は次数1で $U$、次数2で $q$ 倍なので

$$
(x^{\mathsf T}U^{\mathsf T}SUy)\eta
=q(x^{\mathsf T}Sy)\eta.
$$

全ての $x,y$ で成立するため、座標単位ベクトルを代入して $U^{\mathsf T}SU=qS$ を得ます。これは [Frobeniusと双対行列](../ETO9/index.md#prop-eto9-frobenius-dual) を同じ基底の形式行列で表した関係です。

左から $S^{-1}$、右から $U^{-1}$ を掛けると $S^{-1}U^{\mathsf T}S=qU^{-1}$。

従って $U$ と $qU^{-1}$ の特性多項式は一致し、相反根は重複度込みで $\beta\leftrightarrow q/\beta$ の対応を持ちます。

$g=0$ では空積により $P(t)=1$ であるため分子の等式は成立します。

$g>0$ では、交代形式を二次外積 $\omega$ とみなします。ここで $U^*$ は双対空間への引き戻しであり、$(U^*\omega)(x,y)=\omega(Ux,Uy)$ と定めます。従って $U^*\omega=q\omega$。

非退化な交代形式には対をなす基底が存在します。実際、非零の $e_1$ に対し非退化性から $\omega(e_1,f_1)\ne0$ となる $f_1$ を選べ、定数倍で値を1にできます。任意の $v$ から

$$
v_0=v-\omega(v,f_1)e_1+\omega(v,e_1)f_1
$$

を作ると $\omega(v_0,e_1)=\omega(v_0,f_1)=0$ です。従って全空間はこの2次元部分空間とその直交補空間との直和です。直交補空間で全ての相手との値が零なら元の全空間でも零になるため、制限した形式も非退化です。次元を2ずつ減らして繰り返せば、各対の値が1、異なる対の間の値が零の基底 $e_i,f_i$ が得られます。その基底で $\omega=\sum_{i=1}^g e_i^*\wedge f_i^*$ と書けます。

ここで $e_i^*,f_i^*$ は対をなす基底の双対基底です。同じ対の項を二度選ぶと外積が零になり、次数2の項同士は交換しても符号が変わらないので

$$
\omega^g=g!\,e_1^*\wedge f_1^*\wedge\cdots\wedge e_g^*\wedge f_g^*.
$$

係数体は標数0であり、右辺は非零な最高次形式です。最高次の作用は行列式なので
$$
(\det U)\omega^g=U^*(\omega^g)=q^g\omega^g.
$$
よって $\det U=q^g$ です。[曲線のWeil境界とゼータ零点](#thm-eto11-curve-weil) の分子表示とこれらの関係を使って
$$
\begin{aligned}
q^gt^{2g}P(1/(qt))
&=q^g\prod_j(t-\beta_j/q)\\
&=q^g\prod_j(-\beta_j/q)\prod_j(1-qt/\beta_j)\\
&=P(t)
\end{aligned}
$$
を得ます。最後の等号では積の定数因子が $q^g q^{-2g}\det U=1$ であることと相反根の対応を使いました。分母は変数を置換すると

$$
\begin{aligned}
(1-1/(qt))(1-1/t)
&=\frac{(qt-1)(t-1)}{qt^2}\\
&=\frac{(1-t)(1-qt)}{qt^2}.
\end{aligned}
$$

分子は $P(1/(qt))=q^{-g}t^{-2g}P(t)$ なので、分子をこの分母で割ると
$$
Z(C,1/(qt))=q^{1-g}t^{2-2g}Z(C,t).
$$
<!-- proof-end -->

相反性は双対性からも分かりますが、相反根が同じ円上にあることには正値性が必要でした。

### 5.2 楕円曲線での具体計算

前講の曲線とは異なる例として、$\mathbb F_5$ 上の $E:y^2=x^3+x+1$ を考えます。判別式の因子 $4+27=31$ は5の倍数でないので [Weierstrass方程式の判別式判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion) により滑らかです。

$x=0,1,2,3,4$ で右辺は順に $1,3,1,1,4$、平方根の個数は $2,0,2,2,2$。無限遠点を加えて $N_1=9$ です。

[楕円曲線のゼータと点数漸化式](../ETO10/index.md#thm-eto10-elliptic) により $a=5+1-9=-3$、$P(t)=1+3t+5t^2$。相反根は二次方程式 $X^2+3X+5=0$ の解
$$
\beta_\pm=\frac{-3\pm i\sqrt{11}}2.
$$
絶対値の二乗は $(9+11)/4=5$。さらに根の和が $-3$、積が5であることから

$$
\beta_+^2+\beta_-^2=(\beta_++\beta_-)^2-2\beta_+\beta_-=9-10=-1.
$$

[楕円曲線のゼータと点数漸化式](../ETO10/index.md#thm-eto10-elliptic) に戻すと $N_2=1+25-(-1)=27$ です。Weil 境界は $|27-26|=1\le10$ となり、基礎体上での直接計数から拡大体上の点数を得られます。

## 6. 演習

<a id="eto11-a1"></a>

### ETO11-A1 偏極と整数倍

- Level: A

偏極付き次元3のアーベル多様体に対し $u=[-2]$ とする。Rosati 随伴と $B(u,u)$ を求めよ。

<!-- solution-start -->
**詳細解答**。[Rosati対合](#def-eto11-rosati) では整数倍の双対は同じ整数倍で、偏極と可換なので $u^\dagger=[-2]$ です。積は $[4]$、Tate 加群の次元は6なので、任意の基底でその作用行列は $4I_6$（$I_6$ は6次単位行列）です。[Rosati正値性](#thm-eto11-rosati-positive) の形式はこの作用の跡を取ります。従って $B(u,u)=6\cdot4=24>0$ です。
<!-- solution-end -->

<a id="eto11-a2"></a>

### ETO11-A2 交代形式だけでは足りない

- Level: A

$M=\operatorname{diag}(2,8)$、$S=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ とする。$M^{\mathsf T}SM$ と固有値の絶対値を計算し、$q=16$ の場合に正値性が必要な理由を述べよ。

<!-- solution-start -->
**詳細解答**。両引数に $M$ を作用させた交代形式の行列は、列ベクトル表示から $M^{\mathsf T}SM$ です。

$$
SM=\begin{pmatrix}0&8\\-2&0\end{pmatrix},\qquad
M^{\mathsf T}SM=\begin{pmatrix}0&16\\-16&0\end{pmatrix}=16S.
$$しかし固有値は2と8で、どちらも4ではありません。交代形式では $x^{\mathsf T}Sx=0$ が全ての $x$ について成立するため、非零固有ベクトルの長さで割ることができません。
<!-- solution-end -->

<a id="eto11-a3"></a>

### ETO11-A3 twist の向き

- Level: A

$q=9$ で Jacobian の算術 Frobenius の複素根の一つが $3i$ であるとする。次数1の幾何作用の対応する根とその絶対値を求めよ。

<!-- solution-start -->
**詳細解答**。[曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) の twist 付き同型から、幾何作用は $qM^{-1}$。従って根は $9/(3i)=-3i$、絶対値は3です。逆作用だけなら $-i/3$ となり twist の $q$ 倍を落としています。
<!-- solution-end -->

<a id="eto11-a4"></a>

### ETO11-A4 点数の整数範囲

- Level: A

$\mathbb F_7$ 上の滑らかな幾何的連結射影曲線で $g=2$ とする。$m=1,2$ の点数の範囲を整数で求めよ。

<!-- solution-start -->
**詳細解答**。[曲線のWeil境界とゼータ零点](#thm-eto11-curve-weil) では $m=1$ の中心は8、誤差は $4\sqrt7$。$10^2<112<11^2$ なので整数の誤差は最大10。点数は非負だから $0\le N_1\le18$。

$m=2$ の中心は50、誤差は $4\cdot7=28$、従って $22\le N_2\le78$ です。これらは必要条件で、全ての整数が実現するとは限りません。
<!-- solution-end -->

<a id="eto11-b1"></a>

### ETO11-B1 正値性の実係数への延長

- Level: B

有理対称行列 $G$ に対し、有理数ベクトル $x\ne0$ なら $x^{\mathsf T}Gx>0$ と仮定する。実ベクトルでも正定値であることを、連続性だけに頼らず示せ。

<!-- solution-start -->
**詳細解答**。実ベクトル $y$ に収束する有理ベクトル列 $x_n$ を取り、二次式の連続性から

$$
y^{\mathsf T}Gy=\lim_{n\to\infty}x_n^{\mathsf T}Gx_n\ge0.
$$

もし $G$ が特異なら有理数上の斉次連立方程式 $Gx=0$ は非零有理解を持ち、その $x$ で二次式が0となって仮定に矛盾します。

実対称行列の正規直交固有基底を選ぶと、固有ベクトル $w_i$ について $w_i^{\mathsf T}Gw_i=\lambda_i$ です。半正定値性により $\lambda_i\ge0$、非特異性により $\lambda_i\ne0$ なので全て正です。任意の実ベクトルを $y=\sum_i a_iw_i$ と展開すると

$$
y^{\mathsf T}Gy=\sum_i\lambda_i a_i^2.
$$

非零のベクトルでは少なくとも一つの係数が非零なので、実数上でも正定値となります。
<!-- solution-end -->

<a id="eto11-b2"></a>

### ETO11-B2 左乗算の多項式

- Level: B

有限次元単位的有理代数 $D$ の元 $u$ に対し $L_u(x)=ux$ とする。$f\in\mathbb Q[X]$ が $f(L_u)=0$ を満たすなら任意の単位的有理代数表現 $\rho:D\to\operatorname{End}(W)$ に対して $f(\rho(u))=0$ であることを示せ。$W$ は標数0の係数体上の有限次元空間とする。

<!-- solution-start -->
**詳細解答**。$f(X)=\sum_{j=0}^n c_j X^j$ と書くと、$L_u^j(1)=u^j$ が帰納法で成立します。従って $0=f(L_u)(1)=\sum_j c_ju^j=f(u)$。表現は積・有理数倍・単位を保つから $\rho(f(u))=\sum_j c_j\rho(u)^j=f(\rho(u))=0$ です。$D$ の左乗算行列と $W$ の行列の次元は同じでなくても結論は成り立ちます。
<!-- solution-end -->

<a id="eto11-b3"></a>

### ETO11-B3 種数1の境界と漸化式

- Level: B

$\mathbb F_{11}$ 上の楕円曲線の点数が8とする。相反根と $N_2,N_3$ を求め、$m=3$ の Weil 境界を確認せよ。

<!-- solution-start -->
**詳細解答**。[楕円曲線のゼータと点数漸化式](../ETO10/index.md#thm-eto10-elliptic) により $a=12-8=4$、二次式は $X^2-4X+11$。根は $2\pm i\sqrt7$、絶対値は $\sqrt{4+7}=\sqrt{11}$。

冪和 $s_m$ は $s_0=2,s_1=4$ から $s_2=4s_1-11s_0=-6$、$s_3=4(-6)-11\cdot4=-68$。

よって $N_2=122+6=128$、$N_3=1332+68=1400$。

[曲線のWeil境界とゼータ零点](#thm-eto11-curve-weil) では誤差68に対し上限 $2\cdot11^{3/2}=22\sqrt{11}$。両辺を二乗すると $4624\le5324$ で成立します。
<!-- solution-end -->

<a id="eto11-b4"></a>

### ETO11-B4 相反多項式の必要条件

- Level: B

$q=5$、$g=2$ とし、ある曲線の分子 $P(t)=1+at+bt^2+ct^3+dt^4$ を考える。相反性から $c,d$ を $a,b$ で表せ。

<!-- solution-start -->
**詳細解答**。[曲線ゼータの関数等式](#prop-eto11-functional-equation) に従って $25t^4P(1/(5t))$ を展開します。
$$
25t^4+5at^3+bt^2+(c/5)t+d/25.
$$
これが $P(t)$ と等しいので、定数項から $d=25$、一次項から $c=5a$。三次と四次の係数もそれぞれ $5a=c$、$25=d$ で一致します。$b$ はこの条件だけでは決まりません。相反性が成り立っても Weil 境界が自動的に従うわけではありません。
<!-- solution-end -->

<a id="eto11-c1"></a>

### ETO11-C1 種数2の候補多項式と点数

- Level: C

$q=4$ で種数2の曲線のゼータ分子の候補が
$$
P(t)=(1-2t+4t^2)(1+3t+4t^2)
$$
であるとする。相反根の絶対値、相反性、$N_1,N_2,N_3$ を計算し、点数境界を確認せよ。この計算から曲線の存在まで結論できるか。

<!-- solution-start -->
**詳細解答**。第一の二次式の相反根は $X^2-2X+4=0$ の解 $1\pm i\sqrt3$。第二は $X^2+3X+4=0$ の解 $(-3\pm i\sqrt7)/2$。絶対値の二乗はそれぞれ $1+3=4$ と $(9+7)/4=4$。各組の積が4なので相反根の対応 $z\mapsto4/z$ は各組を入れ替えます。

積を展開すると $P(t)=1+t+2t^2+4t^3+16t^4$。従って $16t^4P(1/(4t))=P(t)$ です。

第一組の冪和を $u_m$、第二組を $v_m$ とすると、二次方程式を各根について $m-2$ 乗倍して加えることにより
$$
u_m=2u_{m-1}-4u_{m-2},\qquad
v_m=-3v_{m-1}-4v_{m-2}.
$$
初期値は $u_0=v_0=2,u_1=2,v_1=-3$。漸化式の適用範囲は $m\ge2$ です。よって

$$
\begin{aligned}
u_2&=2\cdot2-4\cdot2=-4,\\
v_2&=(-3)(-3)-4\cdot2=1,\\
u_3&=2(-4)-4\cdot2=-16,\\
v_3&=(-3)\cdot1-4(-3)=9.
\end{aligned}
$$

[有限体上のLefschetz跡公式](../ETO10/index.md#thm-eto10-trace) によりこの候補が実現した場合は $N_m=1+4^m-u_m-v_m$ なので

$$
\begin{aligned}
N_1&=1+4-2-(-3)=6,\\
N_2&=1+16-(-4)-1=20,\\
N_3&=1+64-(-16)-9=72.
\end{aligned}
$$

中心 $1+4^m$ からの誤差は順に1,3,7であり、[曲線のWeil境界とゼータ零点](#thm-eto11-curve-weil) の上限8,16,32をいずれも満たします。

しかしこれは候補多項式の必要条件を確認しただけです。偏極付きアーベル多様体、さらに曲線の Jacobian として実現することは証明していません。数値条件から曲線の存在へ逆向きに推論してはいけません。
<!-- solution-end -->

## 7. まとめ

曲線の点数を評価する鍵は、Jacobian の偏極から自己準同型の空間へ正値な形式を入れることでした。Frobenius とその随伴の積が $q$ 倍であり、左乗算が長さを $\sqrt q$ 倍するため、Tate 加群の特性多項式の根にも同じ絶対値が強制されます。跡公式に戻せば全ての拡大次数の点数境界とゼータ関数の零点の位置が得られます。次講では高次元で各コホモロジー次数に応じて異なる絶対値が現れる理由を学びます。

## 参考文献

- J. S. Milne, [The Riemann Hypothesis over Finite Fields](https://www.jmilne.org/math/xnotes/pRH.pdf), 2015, §1, Proposition 1.26, Theorems 1.27, 1.30.
- J. S. Milne, [Abelian Varieties](https://www.jmilne.org/math/CourseNotes/av.html), v2.00, §§6, 10, 14, Part III（双対・偏極・Rosati 対合・Jacobian）。
- K. S. Kedlaya, [Weil cohomology, Chapter 6: RH for abelian varieties](https://kskedlaya.org/weil-cohom/chapter-6.html), 2019, 6.0.2, 6.0.4, 6.0.10, 6.0.13–15.
