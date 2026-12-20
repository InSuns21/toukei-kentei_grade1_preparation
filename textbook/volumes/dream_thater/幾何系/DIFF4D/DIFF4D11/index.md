# DIFF4D11 Seiberg–Witten方程式・二次写像・ゲージ共変性

Donaldson理論では非可換な接続の曲率を制御しました。ここでは複素線束の接続とスピノルを同時に未知量にします。線束の曲率の自己双対成分をスピノルの二次式で指定すると、Dirac方程式と曲率方程式が連結します。次講ではこの連結から解の大きさを評価します。

$M$ は連結・閉・向き付き滑らかな4次元Riemann多様体とし、[Spinᶜ構造](../DIFF4D2/index.md#def-diff4d2-spinc-structure) を固定します。

[半スピノル束](../DIFF4D2/index.md#def-diff4d2-spinor-bundles) を $W^\pm$、[行列式線束](../DIFF4D2/index.md#def-diff4d2-det-line) を $L$ とします。

$A$ は $L$ の滑らかなユニタリ接続、$\psi$ は $W^+$ の滑らかな切断です。Hermitian内積は第一変数で共役線形とします。$F_A$ は虚数値2形式、$F_A^+$ はその自己双対成分です。

<!-- definition-example-audit: strict -->

## 1. スピノルから自己双対曲率を作る

一点で正スピノルを複素2成分の列 $\psi=(a,b)^t$ と表します。列とその共役転置の積は Hermitian 行列ですが、跡は $|\psi|^2$ です。[自己双対2形式と半スピノル](../DIFF4D2/index.md#prop-diff4d2-dual-action) では実自己双対2形式のClifford作用は跡零反自己共役行列全体への実線形同型でした。虚数倍すると跡零Hermitian行列全体になります。この同型を $c_+:i\Lambda^+\to\operatorname{Herm}_0(W^+)$ と書きます。ここで $\operatorname{Herm}_0$ は跡零Hermitian自己準同型の実ベクトル束です。跡成分を引けばスピノルから曲率と同じ型の量を作れます。

<a id="def-diff4d11-quadratic"></a>

<!-- formal-statement-start -->
> **定義（SW二次写像）**  
> 上のSpinᶜ構造について、正スピノル $\psi$ のファイバーごとの二次写像 $q:W^+\to i\Lambda^+$ を

$$
c_+(q(\psi))=\psi\psi^*-\tfrac12|\psi|^2 I_2
$$

> により定める。$\psi\psi^*$ は $v\mapsto\psi\langle\psi,v\rangle$ を表す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d11-quadratic -->
**定義の確認。** DIFF4D2 の正規直交自己双対基底 $u_j^+$ では $c_+(u_j^+)=\sqrt2 J_j$ でした。特に $J_1=\operatorname{diag}(i,-i)$ です。$\psi=(2,0)^t$ のとき外積行列は $\operatorname{diag}(4,0)$ で、跡を除くと $\operatorname{diag}(2,-2)$ です。

$$
c_+(-i\sqrt2\,u_1^+)=-2iJ_1
=\operatorname{diag}(2,-2).
$$

従って $q(\psi)=-i\sqrt2\,u_1^+$ です。これは虚数値かつ自己双対であり、指定した行列に写るので、同型の単射性によって唯一の値です。
<!-- definition-example-end -->

一般の列に対して跡零部分は

$$
T_\psi=\begin{pmatrix}
(|a|^2-|b|^2)/2&a\bar b\\
b\bar a&(|b|^2-|a|^2)/2
\end{pmatrix}.
$$

これは共役転置で不変で、対角成分の和は零です。局所枠をユニタリ行列 $U$ で変えると列は $U^{-1}\psi$ となり、$T$ は $U^{-1}T_\psi U$ と変換します。Clifford作用の同変性により逆像も対応する2形式の枠変更で変換されるので、$q$ は大域的に定まります。

<a id="prop-diff4d11-quadratic-norm"></a>

<!-- formal-statement-start -->
> **命題（SW二次写像の固有値とノルム）**  
> 正スピノル $\psi$ に対し、$T_\psi=c_+(q(\psi))$ は次を満たす。

$$
T_\psi\psi=\tfrac12|\psi|^2\psi,\qquad
|q(\psi)|^2=\tfrac18|\psi|^4.
$$

> ノルムは微分形式のRiemann計量によるノルムであり、虚数値形式では虚数単位を除いた実形式のノルムとする。特に $q(\psi)=0$ と $\psi=0$ は同値である。
<!-- formal-statement-end -->

### 証明の見取り図

スピノル自身の張る複素直線とその直交補空間に分けると固有値が決まります。Clifford作用はノルムをそのまま保つのではなく、Hilbert–Schmidtノルムを2倍にします。

<!-- proof-start -->
### 証明

$u=|\psi|^2$ と置きます。$\psi\psi^*\psi=u\psi$ なので $T_\psi\psi=(u-u/2)\psi$ です。$\psi\ne0$ の場合、その直交補空間では $\psi^*v=0$ なので $T_\psi v=-uv/2$。従って固有値は $u/2,-u/2$ です。$\psi=0$ なら両辺とも零です。

$|H|_{\rm HS}^2=\operatorname{tr}(H^*H)$ とします。上の固有値から $|T_\psi|_{\rm HS}^2=u^2/2$ です。一方、[自己双対2形式と半スピノル](../DIFF4D2/index.md#prop-diff4d2-dual-action) の基底で $q=i\sum_j t_j u_j^+$ と書くと $t_j$ は実数です。

$$
c_+(q)=i\sqrt2\sum_j t_j J_j,\qquad
c_+(q)^2=2\sum_j t_j^2 I_2.
$$

二番目の式は $J_j^2=-I_2$ と異なる添字の反交換関係から得られます。従って

$$
|c_+(q)|_{\rm HS}^2=4\sum_j t_j^2=4|q|^2.
$$

これを $u^2/2$ と等置して $|q|^2=u^2/8$ を得ます。零条件も従います。
<!-- proof-end -->

## 2. 二つの方程式

[Spinᶜ Dirac作用素](../DIFF4D3/index.md#def-diff4d3-dirac) は $D_A^+:\Gamma(W^+)\to\Gamma(W^-)$ です。$\Gamma$ は滑らかな切断の空間を表します。固定した接続についての線形方程式に、スピノルが接続の曲率を指定する非線形方程式を加えます。

<a id="def-diff4d11-equations"></a>

<!-- formal-statement-start -->
> **定義（Seiberg–Witten方程式）**  
> 閉向き付きRiemann 4多様体の固定Spinᶜ構造に対し、行列式線束の滑らかなユニタリ接続 $A$ と滑らかな正スピノル $\psi$ の満たす非摂動方程式

$$
D_A^+\psi=0,\qquad F_A^+=q(\psi)
$$

> を Seiberg–Witten方程式（SW方程式）とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d11-equations -->
**定義の確認。** 周期的なスピン構造の平坦4トーラス $M=\mathbb R^4/\mathbb Z^4$ で、行列式線束を自明とし平坦接続 $A_0$ を取ります。$\psi=0$ とすれば $D_{A_0}^+0=0$ は線形性から従い、$F_{A_0}^+=0=q(0)$ も成り立ちます。逆に非零の定数切断を選ぶと Dirac 方程式は満たしますが、[SW二次写像の固有値とノルム](#prop-diff4d11-quadratic-norm) により $q(\psi)\ne0$ なので第二式を満たしません。
<!-- definition-example-end -->

零スピノルを持つ解はちょうど $F_A^+=0$ の接続との組です。一般の解では接続の変化がDirac作用素にも影響します。行列式接続を $A+a$（$a$ は虚数値1形式）に変えると [Spinᶜ Dirac作用素の局所式](../DIFF4D3/index.md#def-diff4d3-dirac) の位相接続が $a/2$ だけ変わり、

$$
D_{A+a}^+\psi=D_A^+\psi+\tfrac12 c(a)\psi
$$

となります。ここで $c(a)$ は余接ベクトルを計量で接ベクトルに対応させて複素線形に延長した作用です。線束の曲率は局所接続1形式の外微分なので $F_{A+a}=F_A+da$ です。

## 3. 位相を変えても方程式は変わらない

滑らかな関数 $g:M\to U(1)$ をスピノルに $g$ 倍として作用させます。[Spinᶜ群の行列式指標](../DIFF4D2/index.md#prop-diff4d2-double-cover) は位相の二乗なので、行列式線束では $g^2$ が作用します。これは [局所ゲージ作用](../../GBG/GBG8/index.md#thm-gbg8-local-transform) の右作用表示を逆元で書いた左作用の規約です。従って接続と切断の組への作用を

$$
g\cdot(A,\psi)=(A-2g^{-1}dg,g\psi)
$$

とします。$g^{-1}dg$ は $|g|=1$ を微分すると実部が零になるため虚数値1形式です。局所的に $g=e^{if}$ と書くと $g^{-1}dg=i\,df$。位相 $f$ が大域的に存在しなくてもこの1形式は大域的に定まります。

<a id="prop-diff4d11-covariance"></a>

<!-- formal-statement-start -->
> **命題（SW方程式のゲージ共変性）**  
> 上記の作用は滑らかな円周値関数の点ごとの積による群作用である。$A'=A-2g^{-1}dg$ とすると

$$
D_{A'}^+(g\psi)=gD_A^+\psi,\quad
F_{A'}^+=F_A^+,\quad q(g\psi)=q(\psi).
$$

> 従ってSW方程式の解はこの群作用で解に移る。
<!-- formal-statement-end -->

### 証明の見取り図

積の微分で生じる余分な項を、接続の変化の半分がちょうど相殺します。曲率は局所的に完全微分を足しても変わりません。

<!-- proof-start -->
### 証明

$g,h:M\to U(1)$ に対し可換性と積の微分から

$$
(gh)^{-1}d(gh)=g^{-1}dg+h^{-1}dh
$$

なので接続とスピノルの双方で群作用の合成条件が成立します。定数関数1は恒等作用です。

[Dirac作用素の接続の係数](../DIFF4D3/index.md#def-diff4d3-dirac) により、任意の接ベクトル $X$ について

$$
\nabla_X^{A'}(g\psi)=
X(g)\psi+g\nabla_X^A\psi
-g^{-1}X(g)g\psi=g\nabla_X^A\psi.
$$

これを $c(e_j)$ で作用させて足し合わせると第一の等式です。局所位相 $f$ により $d(g^{-1}dg)=i\,d^2 f=0$。曲率差は $-2d(g^{-1}dg)=0$ です。最後に

$$
(g\psi)(g\psi)^*=|g|^2\psi\psi^*=\psi\psi^*,
\quad |g\psi|^2=|\psi|^2.
$$

[二次写像の定義](#def-diff4d11-quadratic) と同型の単射性から第三の等式を得ます。両方の方程式の左辺・右辺に代入すれば結論です。
<!-- proof-end -->

例えばトーラスの第一座標を $x_1\bmod1$ として $g=e^{2\pi i x_1}$ を選ぶと接続は $-4\pi i\,dx_1$ だけ変化します。$g^{-1}dg=2\pi i\,dx_1$ の第一座標円に沿う積分は $2\pi i$ なので、大域的な実関数の微分ではありません。それでも曲率差は零です。

## 4. 解を固定するゲージ変換

[接続の安定化群](../DIFF4D4/index.md#def-diff4d4-stabilizer) と同じ考え方で、ここでは接続だけでなくスピノルも固定する変換を調べます。接続単独を固定する定数位相も、非零スピノルがあると消えます。

<a id="prop-diff4d11-stabilizer"></a>

<!-- formal-statement-start -->
> **命題（SW解の安定化群）**  
> 連結な $M$ 上の滑らかな組 $(A,\psi)$ を固定する円周値ゲージ変換全体は、$\psi\equiv0$ の場合は定数の $U(1)$、$\psi\not\equiv0$ の場合は恒等変換のみである。
<!-- formal-statement-end -->

### 証明の見取り図

接続を固定すると位相が定数に限られます。その定数は非零スピノルを固定するかどうかで決まります。

<!-- proof-start -->
### 証明

接続の固定条件から $g^{-1}dg=0$。$g$ は各座標球で定数であり、連結性から全体で定数です。$\psi=0$ なら任意の定数がスピノルを固定します。そうでなければ $\psi(p)\ne0$ となる点 $p$ を選べます。$g\psi(p)=\psi(p)$ から $(g-1)\psi(p)=0$、従って $g=1$ です。逆に記した各変換が組を固定することは作用式への代入で確認できます。
<!-- proof-end -->

SW理論では零スピノルを持つ解を可約解、非零スピノルを持つ解を既約解として区別します。接続単独の可約性とは判定対象が異なります。次のモジュライ理論ではこの安定化群の違いが重要です。

## 5. 演習と詳細解答

<a id="ex-diff4d11-a1"></a>

### DIFF4D11-A1 跡零部分
- Level: A

$\psi=(1,i)^t$ に対して $T_\psi$ を求めよ。

<!-- solution-start -->
**詳細解答**。$|\psi|^2=1+1=2$。$\psi\psi^*=\begin{pmatrix}1&-i\\i&1\end{pmatrix}$ なので [SW二次写像](#def-diff4d11-quadratic) の右辺は $\begin{pmatrix}0&-i\\i&0\end{pmatrix}$ です。対角和は零で、共役転置しても不変です。
<!-- solution-end -->

<a id="ex-diff4d11-a2"></a>

### DIFF4D11-A2 ノルム
- Level: A

$|\psi|=2$ のとき $T_\psi$ の固有値と $|q(\psi)|^2$ を求めよ。

<!-- solution-start -->
**詳細解答**。$u=4$。[SW二次写像の固有値とノルム](#prop-diff4d11-quadratic-norm) から固有値は $2,-2$、形式ノルムの二乗は $2^4/8=2$ です。行列のHilbert–Schmidtノルムの二乗は $4+4=8$ で、4倍の関係も確認できます。
<!-- solution-end -->

<a id="ex-diff4d11-a3"></a>

### DIFF4D11-A3 接続の変化
- Level: A

滑らかな実関数 $f$ に対して $g=e^{3if}$ とする。接続とスピノルの変換を求めよ。

<!-- solution-start -->
**詳細解答**。$dg=3ie^{3if}df$ なので $g^{-1}dg=3i\,df$。変換後は $A-6i\,df$ と $e^{3if}\psi$ です。曲率差は $-6i\,d^2f=0$ となります。
<!-- solution-end -->

<a id="ex-diff4d11-a4"></a>

### DIFF4D11-A4 定数位相
- Level: A

$g=-1$ は $(A,0)$ と $(A,\psi)$（$\psi\not\equiv0$）のどちらを固定するか。

<!-- solution-start -->
**詳細解答**。$dg=0$ なので接続は両方で不変です。スピノルは $-\psi$ に移るため、零切断は固定しますが非零切断は固定しません。
<!-- solution-end -->

<a id="ex-diff4d11-b1"></a>

### DIFF4D11-B1 位相不変性と方向
- Level: B

$\psi\ne0$ と $\phi$ が同じファイバーにあり、$q(\phi)=q(\psi)$ とする。$\phi=z\psi$ を満たす $z\in U(1)$ が存在することを示せ。

<!-- solution-start -->
**詳細解答**。[ノルム公式](#prop-diff4d11-quadratic-norm) より $|\phi|^4=|\psi|^4$ で、非負性から $|\phi|^2=|\psi|^2=u>0$。二次写像の定義から $\phi\phi^*=\psi\psi^*$。両行列の像はそれぞれ $\mathbb C\phi,\mathbb C\psi$ なので一致し、$\phi=z\psi$ と書けます。ノルムが等しく $\psi\ne0$ なので $|z|=1$ です。これは一点での結論であり、零点を越える滑らかな位相の存在までは主張していません。
<!-- solution-end -->

<a id="ex-diff4d11-b2"></a>

### DIFF4D11-B2 誤った係数
- Level: B

接続を $A-g^{-1}dg$、スピノルを $g\psi$ に変えた場合のDirac方程式の余分な項を求めよ。

<!-- solution-start -->
**詳細解答**。[Dirac作用素の局所式](../DIFF4D3/index.md#def-diff4d3-dirac) により接続の変化は半分だけ作用します。積の微分から

$$
D_A^+(g\psi)=gD_A^+\psi+c(dg)\psi.
$$

接続の変化分は $-\tfrac12 c(g^{-1}dg)g\psi=-c(dg)\psi/2$。従って和は $gD_A^+\psi+c(dg)\psi/2$ です。一般には余分な項が消えません。
<!-- solution-end -->

<a id="ex-diff4d11-b3"></a>

### DIFF4D11-B3 大域的位相
- Level: B

平坦4トーラスで $g=e^{2\pi i(x_1-2x_2)}$ とする。接続の変化を求め、これが大域的実関数の虚数倍の微分ではないことを示せ。

<!-- solution-start -->
**詳細解答**。$g^{-1}dg=2\pi i(dx_1-2dx_2)$ なので接続差は $-4\pi i(dx_1-2dx_2)$。第一座標円 $\gamma(t)=(t,0,0,0)$（$0\le t\le1$）では積分が $-4\pi i$。大域的関数 $f$ なら $\int_\gamma i\,df=i(f(\gamma(1))-f(\gamma(0)))=0$ なので矛盾します。
<!-- solution-end -->

<a id="ex-diff4d11-c1"></a>

### DIFF4D11-C1 方程式と軌道
- Level: C

平坦4トーラスの自明行列式線束の平坦接続 $A_0$ と零スピノルの解に、$g=e^{2\pi ix_1}$ を作用させる。変換後の解の確認、二つの接続が異なること、変換後の安定化群を示せ。

<!-- solution-start -->
**詳細解答**。[SW方程式](#def-diff4d11-equations) で $D_{A_0}^+0=0$、$F_{A_0}^+=q(0)=0$ です。作用後は $(A_0-4\pi i\,dx_1,0)$。外微分差は $-4\pi i\,d(dx_1)=0$ なので曲率条件を満たし、零スピノルなのでDirac条件も満たします。$dx_1$ は第一座標円方向で1を取るので接続差は零ではありません。一方、明示したゲージ変換で結ばれるので同じ軌道に属します。[安定化群の命題](#prop-diff4d11-stabilizer) の連結性の仮定を満たし、スピノルが零のため安定化群は定数の $U(1)$ 全体です。
<!-- solution-end -->

## 6. 次の問い

次講では曲率方程式を Weitzenböck 公式に代入し、スピノルの最大値と曲率の積分を評価します。
