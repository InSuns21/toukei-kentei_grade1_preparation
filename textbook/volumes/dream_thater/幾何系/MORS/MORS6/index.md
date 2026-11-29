# MORS6 Morse 関数・非退化臨界点・Morse 補題の証明

[MORS1](../MORS1/index.md) では正則値の近くでレベル集合を調べました。では微分が零になる点の近くでは何が起こるのでしょうか。山頂・谷底・峠はすべて一次微分が零ですが、値が増減する方向は異なります。本講では二階微分からその違いを判定し、近似ではなく滑らかな座標変換によって関数そのものを平方和と平方差に直します。

## 1. 臨界点で二階微分を取り出す

境界のない $n\ge1$ 次元[滑らかな多様体](../../GEO/GEO1/index.md#def-geo1-smooth-structure) $M$ と[滑らかな関数](../../GEO/GEO1/index.md#def-geo1-smooth-map) $f:M\to\mathbb R$ を考えます。境界がないので各点の座標近傍は $\mathbb R^n$ の開集合で表せます。

[点と値の分類](../../GEO/GEO3/index.md#def-geo3-regular-critical) における臨界点 $p$ では、一次元の値域への微分が全射でないため $df_p=0$ です。

座標 $x$ で $p$ を原点に送り、$g=f\circ x^{-1}$ とします。[微分の座標表示](../../GEO/GEO2/index.md#thm-geo2-differential-coordinate) により、

$$
df_p=0\iff Dg(0)=0
$$

です。ここで $Dg$ は全微分の行列表現です。記号 $\partial_i=\partial/\partial x_i$ は他の座標を固定して第 $i$ 座標だけを動かす偏微分です。

そこで [Hessian](../../../基礎科目/RA/RA6/index.md#def-ra6-hessian) の各成分

$$
H_{ij}=\partial_i\partial_jg(0)
$$

に注目します。$i,j$ は $1,\ldots,n$ を動きます。

二つの座標で二階微分の成分が変わっても、接ベクトル二本に対する値が同じなら、多様体上で意味のある量になります。座標変換を $x=\psi(z)$ とし、$\psi(0)=0$ とします。

以下、$\partial_a,\partial_b$ は新座標 $z_a,z_b$ に関する偏微分です。一方、$\partial_i g,\partial_j g$ は旧座標 $x_i,x_j$ に関する偏微分を表します。

$\psi_i$ は $\psi$ の第 $i$ 成分です。[多変数の連鎖律](../../../基礎科目/RA/RA6/index.md#thm-ra6-chain-rule) を一階ずつ適用すると

$$
\partial_a(g\circ\psi)=\sum_i(\partial_i g)(\psi)\partial_a\psi_i
$$

$$
\partial_b\partial_a(g\circ\psi)
=\sum_{i,j}(\partial_j\partial_i g)(\psi)
\partial_b\psi_j\partial_a\psi_i
+\sum_i(\partial_i g)(\psi)\partial_b\partial_a\psi_i.
$$

原点では $Dg(0)=0$ により後半の和が消えます。$g$ は滑らかなので [混合偏微分の交換](../../../基礎科目/RA/RA6/index.md#thm-ra6-mixed-partials) が成り立ち、$H_{ij}=H_{ji}$ です。

[Jacobian 行列](../../../基礎科目/RA/RA6/index.md#def-ra6-jacobian) $J=D\psi(0)$ の成分は $J_{ia}=\partial_a\psi_i(0)$ です。新座標の Hessian の $(a,b)$ 成分は

$$
\sum_{i,j}J_{ia}H_{ij}J_{jb}
=(J^{\mathsf T}HJ)_{ab}
$$

です。座標変換は滑らかな逆写像を持ち、連鎖律で $D\psi^{-1}(0)J=I_n$ となるので $J$ は可逆です。[接ベクトルの座標表示](../../GEO/GEO2/index.md#thm-geo2-coordinate-expression) と [微分の座標表示](../../GEO/GEO2/index.md#thm-geo2-differential-coordinate) により、接ベクトルの新座標成分を $u,v$（列ベクトル）とすると旧座標成分は $Ju,Jv$ であり、

$$
u^{\mathsf T}(J^{\mathsf T}HJ)v=(Ju)^{\mathsf T}H(Jv).
$$

従って二本の接ベクトルに対する値は座標に依存しません。

ここで、二つの接ベクトルのそれぞれについて線形な実数値の写像を双線形形式と呼びます。さらに二つの引数を交換しても値が同じなら対称です（[対称双線形形式とその指数](../../../解析系/VAR/VAR12/index.md#def-var12-index-nullity)）。接空間の座標基底を $e_i$ とし、$u=\sum_i U_i e_i$、$v=\sum_j V_j e_j$ と書けば、行列 $H$ が定める形式は

$$
\sum_{i,j}U_i H_{ij}V_j=U^{\mathsf T}HV
$$

です。この和は $U$ と $V$ の各々について線形であり、$H_{ij}=H_{ji}$ から対称でもあります。従ってこの行列は、単に二階偏微分を並べただけでなく、接空間上の対称双線形形式を表します。

<a id="def-mors6-critical-hessian"></a>

<!-- formal-statement-start -->
> **定義（臨界点における Hessian）**
> $M$ を境界のない滑らかな多様体、$f:M\to\mathbb R$ を滑らかな関数、$p$ をその臨界点とする。座標 $x$ で $x(p)=0$ とし、$g=f\circ x^{-1}$ とする。接ベクトル $u,v$ の座標成分を $U,V$ とするとき、次の対称双線形形式を臨界点における Hessian とする。

$$
B_p(u,v)=U^{\mathsf T}H_g(0)V.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors6-critical-hessian -->
**定義の確認**

$f(x,y)=2x^2+2xy-y^2$ では一次偏微分は $4x+2y,2x-2y$ であり原点は臨界点です。二階偏微分から

$$
H=\begin{pmatrix}4&2\\2&-2\end{pmatrix}.
$$

任意の座標成分 $U=(a,b)^{\mathsf T}$、$V=(c,d)^{\mathsf T}$ に対して

$$
B_0(u,v)=4ac+2ad+2bc-2bd
$$

です。各引数について線形であり、引数を交換しても同じ式になるので対称です。例えば $u=(1,0)$、$v=(0,1)$ では $B_0(u,v)=2=B_0(v,u)$ です。座標 $x=s+t,y=t$ に変えると関数は $2s^2+6st+3t^2$ となり、新しい Hessian は

$$
\begin{pmatrix}4&6\\6&6\end{pmatrix}
=\begin{pmatrix}1&0\\1&1\end{pmatrix}
H\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

新座標で $u=(1,0)$、$v=(-1,1)$ となるので、双線形形式の値は $-4+6=2$ です。
<!-- definition-example-end -->

臨界点でない場合は上の二階微分の変換式の後半が消えるとは限りません。例えば $g(x)=x$ と $\psi(z)=z+z^2$ では原点で二階微分はそれぞれ $0,2$ です。臨界点という仮定が本質です。

## 2. 二階微分で判定できる臨界点

一次微分だけでは極値と峠を区別できません。二階微分がどの方向にも情報を失わない条件を調べます。対称双線形形式の核とは、どの相手と組み合わせても値が零になるベクトルの集合です（[Morse指数と零化次数](../../../解析系/VAR/VAR12/index.md#def-var12-index-nullity)）。

座標表示では対称性により

$$
U^{\mathsf T}HV=(HU)^{\mathsf T}V
$$

です。これがすべての $V$ で零なら、特に $V=HU$ と置くと

$$
\|HU\|^2=0
$$

を得るので $HU=0$ です。逆に $HU=0$ ならすべての $V$ で値は零です。

従って形式の核は行列 $H$ の核に対応し、正方行列の可逆性と [行列式による可逆性判定](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible) によって

$$
\ker B_p=\{0\}
\iff \ker H=\{0\}
\iff H\text{ が可逆}
\iff \det H\ne0
$$

となります。ここで $\ker B_p$ は上で説明した形式の核を表します。

<a id="def-mors6-nondegenerate"></a>

<!-- formal-statement-start -->
> **定義（非退化臨界点）**
> 境界のない滑らかな多様体上の滑らかな実数値関数 $f$ の臨界点 $p$ が非退化であるとは、その臨界点における Hessian $B_p$ の核が零であることをいう。

$$
\{u\in T_pM:B_p(u,v)=0\text{ for all }v\in T_pM\}=\{0\}.
$$
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors6-nondegenerate -->
**定義の確認**

先ほどの $2x^2+2xy-y^2$ の原点では $\det H=4(-2)-2^2=-12\ne0$ です。よって $HU=0$ の解は零ベクトルだけであり、原点は非退化です。

一方 $x^4+y^2$ の原点は一次偏微分が零で、Hessian は $\operatorname{diag}(0,2)$ です。$u=(1,0)$ がすべての $v$ に対して $B_0(u,v)=0$ を満たすので退化しています。

非退化でも $B_p(u,u)=0$ となる非零方向はあり得ます。$x^2-y^2$ の原点では Hessian は $\operatorname{diag}(2,-2)$ で可逆ですが、$u=(1,1)$ では $B_0(u,u)=0$ です。
<!-- definition-example-end -->

[VAR12 の Morse指数](../../../解析系/VAR/VAR12/index.md#def-var12-index-nullity) を接空間の有限次元の対称双線形形式に適用します。$B_p(u,u)<0$ がすべての非零 $u$ で成り立つ線形部分空間の最大次元を $\lambda$ とします。接空間に座標から実内積を入れれば有限次元の Hilbert 空間になり、$B_p$ は有限個の座標成分の積の和で連続なので、この定義が適用できます。負性の条件自体は内積を使わないため、座標の選択には依存しません。

先ほどの Hessian の固有値を具体的に求めます。固有値 $\mu$ は $HU=\mu U$ を満たす非零の列ベクトル $U$ が存在する数です。$(H-\mu I_2)U=0$ に非零解があることは、[行列式による可逆性判定](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible)から $\det(H-\mu I_2)=0$ と同値です。従って特性方程式は

$$
(4-\mu)(-2-\mu)-4
=\mu^2-2\mu-12=0.
$$

従って $\mu=1\pm\sqrt{13}$ で、一方が負、一方が正です。負固有値 $\mu=1-\sqrt{13}$ に対応する非零ベクトル $U$ を取ると、任意の実数 $t\ne0$ について

$$
(tU)^{\mathsf T}H(tU)=t^2\mu\|U\|^2<0.
$$

従ってこの直線上の非零ベクトルで二次形式は負です。他方、平面全体には $B_0((1,0),(1,0))=4>0$ の方向があるので、負になる部分空間の最大次元は1です。指数は1になります。

すべての臨界点が非退化である関数を選べば、どの臨界点でもこの二階微分による分析が可能になります。

<a id="def-mors6-morse-function"></a>

<!-- formal-statement-start -->
> **定義（Morse 関数）**
> 境界のない滑らかな多様体 $M$ 上の滑らかな実数値関数 $f$ が Morse 関数であるとは、そのすべての臨界点が非退化であることをいう。
<!-- formal-statement-end -->

<!-- definition-example-start: def-mors6-morse-function -->
**定義の確認**

円周 $S^1$ 上の高さ $f(\cos\theta,\sin\theta)=\sin\theta$ を考えます。角度 $\theta$ は各点付近で長さ $2\pi$ 未満の小区間に制限すると局所座標になります。高さは周囲の $\mathbb R^2$ の座標関数の制限であり、この座標で $\sin\theta$ と書けるので滑らかです。

一次微分は $\cos\theta$ で、零点は $2\pi$ を法として $\pi/2,3\pi/2$ だけです。二階微分は $-\sin\theta$ で、それぞれ $-1,1$ です。両点で一次元の Hessian の核は零であり、他の臨界点は存在しないので Morse 関数です。
<!-- definition-example-end -->

## 3. Morse 補題：近似を厳密な等式にする

二階 Taylor 展開では高次の項が残ります。しかし非退化臨界点の近くでは、座標そのものを少し曲げて高次の項を完全に取り込めます。これにより臨界点の周囲のレベル集合を平方差の等高線として調べられます。

<a id="thm-mors6-morse-lemma"></a>

<!-- formal-statement-start -->
> **定理（Morse 補題）**
> $M$ を境界のない $n\ge1$ 次元滑らかな多様体、$f:M\to\mathbb R$ を滑らかな関数とする。$p$ が非退化臨界点で、その Morse指数が $\lambda$ ならば、$p$ の近傍に滑らかな座標 $y$ が存在し、$y(p)=0$ かつ

$$
f=f(p)-\sum_{i=1}^{\lambda}y_i^2
+\sum_{i=\lambda+1}^{n}y_i^2
$$

> が成り立つ。空の和は零とする。
<!-- formal-statement-end -->

### 証明の見取り図

1. 原点で一次微分が零なので、線分上の積分で関数を滑らかな係数の二次式に書きます。
2. 原点での係数行列を定数の基底変換によって対角化し、近傍で零にならない対角係数を順番に選んで平方完成します。
3. 各平方の係数の絶対値を平方根として変数に吸収します。この写像が実際に座標になることを [逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) で確認します。
4. 負の平方の個数が Morse指数と一致することを、負になる部分空間の次元から示します。

<!-- proof-start -->
### 証明

**積分表示**

$p$ を原点に送る座標で関数を $g$ とし、原点中心の開球に定義域を制限します。任意の球内の点 $x$ を固定し、線分上の関数を

$$
h(t)=g(tx),\qquad 0\le t\le1
$$

とします。

$h'$ と $h''$ は固定した $x$ に対する $t$ の一階・二階微分です。一方、$g$ の偏微分 $\partial_i$ はその第 $i$ 引数に作用し、評価点が $tx$ です。

[多変数の連鎖律](../../../基礎科目/RA/RA6/index.md#thm-ra6-chain-rule) により

$$
h'(t)=\frac{d}{dt}g(tx)
=\sum_i x_i\partial_i g(tx).
$$

$x_i$ は定数なので、再び連鎖律を使うと

$$
h''(t)=\sum_{i,j}x_ix_j\partial_j\partial_i g(tx).
$$

$Dg(0)=0$ から $h'(0)=0$ です。

[積の微分則](../../../基礎科目/RA/RA3/index.md#prop-ra3-product-rule) により $((1-t)h'(t))'=-h'(t)+(1-t)h''(t)$ です。これを積分し、[微積分学の基本定理II](../../../基礎科目/RA/RA4/index.md#thm-ra4-ftc2) を使うと（部分積分）

$$
\int_0^1(1-t)h''(t)\,dt
=[(1-t)h'(t)]_0^1+\int_0^1h'(t)\,dt
$$

$$
=g(x)-g(0)-h'(0)=g(x)-g(0).
$$

従って次の対称行列 $A(x)$ を用いて厳密に書けます。

$$
a_{ij}(x)=\int_0^1(1-t)\partial_i\partial_jg(tx)\,dt,
$$

$$
g(x)-g(0)=\sum_{i,j}a_{ij}(x)x_ix_j,\qquad
A(0)=\frac12H_g(0).
$$

$a_{ij}$ は滑らかです。実際、各点の小さな閉球を元の開球内に取り、$t\in[0,1]$ とその閉球の直積上で被積分関数の各階偏微分を考えます。これらは連続で一様連続です。偏微分の差商は [一変数の平均値定理](../../../基礎科目/RA/RA3/index.md#thm-ra3-mvt) により対応する偏微分へ $t$ について一様収束します。差商と偏微分の差の積分の絶対値は、区間の長さ1とその差の最大絶対値の積以下なので零に収束し、積分と極限を交換できます。これを各階で繰り返すと、例えば一階では

$$
\partial_k a_{ij}(x)
=\int_0^1(1-t)t\,\partial_k\partial_i\partial_jg(tx)\,dt
$$

となり、全階の微分が連続です。

**原点での基底の選択**

$A(0)=H_g(0)/2$ は [非退化性](#def-mors6-nondegenerate) により可逆な実対称行列です。その双線形形式を $b(u,v)=u^{\mathsf T}A(0)v$ とします。すべての $v$ に対し $b(v,v)=0$ なら、

$$
2b(u,v)=b(u+v,u+v)-b(u,u)-b(v,v)=0
$$

となり、非退化性に反します。従って $b(e,e)\ne0$ のベクトル $e$ を取れます。任意の $v$ は

$$
v=\frac{b(v,e)}{b(e,e)}e+w,\qquad
b(w,e)=0
$$

と一意に分解できます。実際、$w=v-b(v,e)e/b(e,e)$ と置くと $b(w,e)=0$ です。また $v=\alpha e+w$ なら $b(v,e)=\alpha b(e,e)$ なので $\alpha$ が一意に決まります。$W=\{w:b(w,e)=0\}$ は線形部分空間で、$\mathbb R^n=\mathbb Re\oplus W$ から $\dim W=n-1$ です。その制限も非退化です。

実際 $w\in W$ が $W$ 全体と直交すれば $e$ とも直交し、上の分解から元のベクトル空間の任意のベクトルと直交するので $w=0$ です。

この議論を次元1まで繰り返すと、互いに $b$ に関して直交する基底が得られます。各基底ベクトルを $\sqrt{|b(e,e)|}$ で割って規格化すれば、定数の可逆な座標変換後に

$$
A(0)=\operatorname{diag}(\varepsilon_1,\ldots,\varepsilon_n),
\qquad \varepsilon_i\in\{-1,1\}
$$

とできます。具体的に、規格化した基底を列に並べた可逆行列を $P$ とすれば、旧座標 $x=Pz$ で係数行列は $P^{\mathsf T}A(Pz)P$ になります。原点での非対角成分は直交性から零、対角成分は規格化から $\pm1$ です。変換後も係数は滑らかです。以下、この新しい座標と係数行列を改めて $x,A(x)$ と書きます。

**滑らかな平方完成**

まず $a_{11}(0)=\varepsilon_1$ なので、原点付近で $a_{11}(x)$ は零でなく符号が一定です。各点 $x$ を固定し、二次式の係数を数として平方完成すると

$$
x^{\mathsf T}A(x)x
=a_{11}(x)
\left(x_1+\sum_{j=2}^n\frac{a_{1j}(x)}{a_{11}(x)}x_j\right)^2
+\sum_{i,j=2}^n c_{ij}(x)x_ix_j,
$$

$$
c_{ij}(x)=a_{ij}(x)
-\frac{a_{i1}(x)a_{1j}(x)}{a_{11}(x)}.
$$

第一項を展開すると $a_{11}x_1^2+2\sum_{j=2}^na_{1j}x_1x_j$ と残りの二次項が現れ、後者が $c_{ij}$ の減算項と打ち消し合います。

そこで

$$
y_1(x)=\sqrt{|a_{11}(x)|}
\left(x_1+\sum_{j=2}^n\frac{a_{1j}(x)}{a_{11}(x)}x_j\right)
$$

とします。第一項は $\varepsilon_1 y_1(x)^2$ です。残りの係数行列 $C(x)$ は滑らかかつ対称で、$C(0)=\operatorname{diag}(\varepsilon_2,\ldots,\varepsilon_n)$ です。つまり残りの変数 $x_2,\ldots,x_n$ について同じ条件が保たれます。

この計算を厳密に繰り返すため、段階 $k$ の残りの係数を $a_{ij}^{(k)}(x)$（$i,j\ge k$）とし、初期値を $a_{ij}^{(1)}=a_{ij}$ とします。段階 $k$ の原点での行列は残った $\varepsilon_i$ を対角に持つと仮定します。近傍を縮めて $a_{kk}^{(k)}$ の符号を $\varepsilon_k$ に固定し、

$$
y_k(x)=\sqrt{|a_{kk}^{(k)}(x)|}
\left(x_k+\sum_{j>k}\frac{a_{kj}^{(k)}(x)}{a_{kk}^{(k)}(x)}x_j\right),
$$

$$
a_{ij}^{(k+1)}(x)=a_{ij}^{(k)}(x)
-\frac{a_{ik}^{(k)}(x)a_{kj}^{(k)}(x)}{a_{kk}^{(k)}(x)}
\quad(i,j>k)
$$

と置きます。ここで添字 $(k)$ は平方完成の段階であって微分の次数ではありません。各段階の等式は

$$
\sum_{i,j\ge k}a_{ij}^{(k)}(x)x_ix_j
=\varepsilon_k y_k(x)^2
+\sum_{i,j>k}a_{ij}^{(k+1)}(x)x_ix_j
$$

です。実際、平方を展開すると $a_{kk}^{(k)}x_k^2$、混合項 $2\sum_{j>k}a_{kj}^{(k)}x_kx_j$、および $x_ix_j$ の係数 $a_{ik}^{(k)}a_{kj}^{(k)}/a_{kk}^{(k)}$ が出ます。最後の係数は残りの行列で引いた分と相殺されます。原点の非対角成分は零なので、次段階の原点での行列も残りの対角行列です。有限回の操作で近傍を選べます。各段階では係数を元の $x$ の関数のまま保持しており、未知の逆座標を仮定していません。最後に

$$
g(x)-g(0)=\sum_{k=1}^n\varepsilon_k y_k(x)^2
$$

が得られます。

**座標としての可逆性**

各 $y_k$ は滑らかで原点で零です。係数を次のように書きます。

$$
b_{kk}(x)=\sqrt{|a_{kk}^{(k)}(x)|}
$$

$$
b_{kj}(x)=b_{kk}(x)\frac{a_{kj}^{(k)}(x)}{a_{kk}^{(k)}(x)}
\qquad(j>k)
$$

$j<k$ では $b_{kj}=0$ と置きます。すると

$$
y_k(x)=\sum_{\ell=1}^n b_{k\ell}(x)x_\ell
$$

なので、積の微分則から

$$
\partial_j y_k(x)
=b_{kj}(x)+\sum_{\ell=1}^n(\partial_j b_{k\ell})(x)x_\ell.
$$

原点では和が消えます。係数の原点での値は $b_{kk}(0)=1$、$b_{kj}(0)=0$（$j\ne k$）です。$\delta_{kj}$ は $k=j$ なら1、異なれば0となる [Kronecker のデルタ](../../../基礎科目/LA/LA3A/index.md#notation-la3a-kronecker-delta) なので、

$$
\partial_jy_k(0)=\delta_{kj},\qquad Dy(0)=I_n.
$$

よって [逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) を開集合上の滑らかな写像 $y$ に適用できます。原点付近で $C^1$ 級の逆写像が存在し、その微分は

$$
D(y^{-1})(z)=[Dy(y^{-1}(z))]^{-1}
$$

です。[余因子行列の基本恒等式](../../../基礎科目/LA/LA3C/index.md#thm-la3c-adjugate-identity) から逆行列の成分は成分の多項式を行列式で割ったものであり、行列式が零でない領域で滑らかです。従って逆写像が $C^r$ 級ならこの微分は $C^r$ 級です。帰納的に逆写像は滑らかであり、$y$ は座標になります。

**負の平方の数**

負符号の個数を $m$ とし（平方完成の段階 $k$ とは別です）、座標を並べ替えて最初の $m$ 個に負符号を集めます。新座標の関数は

$$
g(0)-\sum_{i=1}^m y_i^2+\sum_{i=m+1}^n y_i^2
$$

なので、二階偏微分は混合項が零、対角成分が最初の $m$ 個で $-2$、残りで $2$ です。

負座標が張る $m$ 次元部分空間ではすべての非零ベクトルで二次形式は厳密に負です。

一方、$m$ より大きい次元の部分空間 $L$ から最初の $m$ 座標への線形射影 $\pi:L\to\mathbb R^m$ を考えます。$\dim\ker\pi=\dim L-\dim\operatorname{im}\pi\ge\dim L-m>0$ なので、核に非零ベクトル $u$ があります。この $u$ の負座標はすべて零であり、二次形式は $2\sum_{i>m}u_i^2>0$ です。

従って負になる部分空間の次元は $m$ を超えません。[Morse指数の定義](../../../解析系/VAR/VAR12/index.md#def-var12-index-nullity) により $m=\lambda$ です。座標不変性は [臨界点における Hessian](#def-mors6-critical-hessian) の変換式で保証されています。
<!-- proof-end -->

### 具体例：高次項を吸収する

$f(x,y)=-x^2+(1+x)y^2$ の原点では一次偏微分は $-2x+y^2,2(1+x)y$ で零になり、Hessian は $\operatorname{diag}(-2,2)$ です。$|x|<1/2$ で $1+x>0$ なので、新座標

$$
u=x,\qquad v=\sqrt{1+x}\,y
$$

を選ぶと $f=-u^2+v^2$ となります。逆写像は $x=u,y=v/\sqrt{1+u}$ で滑らかです。等式は近似ではありません。

## 4. 臨界点の近くで何が見えるか

<a id="prop-mors6-isolated"></a>

<!-- formal-statement-start -->
> **命題（非退化臨界点の孤立性）**
> 境界のない滑らかな多様体上の滑らかな実数値関数の非退化臨界点は孤立している。すなわち、その点だけを臨界点として含む開近傍が存在する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Morse 補題](#thm-mors6-morse-lemma) の座標を取ります。標準形の一次偏微分は最初の $\lambda$ 個で $-2y_i$、残りで $2y_i$ です。これらがすべて零になるのは $y=0$ のみです。座標の微分は可逆なので、[連鎖律](../../../基礎科目/RA/RA6/index.md#thm-ra6-chain-rule) で $df_q=D(f\circ y^{-1})(y(q))\,dy_q$ と書けば、$df_q=0$ と標準形の微分が零であることは同値です。
<!-- proof-end -->

コンパクトな多様体上の Morse 関数なら臨界点は有限個です。実際、各点が非臨界なら座標で少なくとも一つの一次偏微分が零でなく、その連続性から臨界点を含まない開近傍があり、臨界点なら[非退化臨界点の孤立性](#prop-mors6-isolated) によりその点だけを含む近傍があります。これらの開被覆から有限部分被覆を選べば、その各集合は臨界点を高々一つしか含まないので有限個となります。

二次元では指数の違いが等高線に直接現れます。臨界値との差を $c$ とすると、次の方程式で標準形の等高線を比較できます。近傍内に制限して観察することに注意してください。

| 指数 | 標準形 | $c<0$ | $c=0$ | $c>0$ |
| --- | --- | --- | --- | --- |
| 0 | $u^2+v^2$ | 空 | 原点 | 円 |
| 1 | $-u^2+v^2$ | 左右に開く双曲線 | 直線二本 | 上下に開く双曲線 |
| 2 | $-u^2-v^2$ | 円 | 原点 | 空 |

例えば指数1では $c=0$ の式は $(v-u)(v+u)=0$ なので二直線です。$c>0$ の場合は

$$
v=\pm\sqrt{u^2+c}
$$

となり、$c<0$ の場合は

$$
u=\pm\sqrt{v^2-c}
$$

となります。

十分小さい $c$ のレベルを原点中心の固定した小球内で観察すると、二本の弧の開く方向が入れ替わります。一般の関数では元の座標へ戻すと曲線は曲がりますが、その局所的な交わり方は変わりません。

指数0なら標準形は正の平方和なので厳密な局所最小、指数 $n$ なら厳密な局所最大です。$0<\lambda<n$ では負座標軸と正座標軸に沿って臨界値より小さい値と大きい値を取るため、どちらの極値でもない鞍点です。

退化点ではこの結論は使えません。$f(x)=x^4$ は原点が厳密な局所最小ですが、Hessian は零です。[微分同相](../../GEO/GEO1/index.md#def-geo1-diffeomorphism) によって $f(x)=y(x)^2$、$y(0)=0$ とできるなら、$x$ で二回微分して

$$
f''(x)=2(y'(x))^2+2y(x)y''(x)
$$

となります。逆写像との合成の微分から $y'(0)\ne0$ なので $f''(0)=2(y'(0))^2>0$ となり、元の二階微分零と矛盾します。平方完成で必要な非零係数も存在しません。

## 5. 演習

<a id="ex-mors6-a01"></a>

### MORS6-A01 臨界点と非退化性

- Level: A
- 狙い: 一次微分と二階微分を区別する。

$f(x,y)=x^3-3x+y^2$ のすべての臨界点を求め、非退化性と指数を判定せよ。

<!-- solution-start -->
**詳細解答**

一次偏微分は $3x^2-3,2y$ なので、両者が零になるのは $(1,0),(-1,0)$ のみです。[臨界点における Hessian](#def-mors6-critical-hessian) を計算するため二階偏微分を並べると

$$
H(x,y)=\begin{pmatrix}6x&0\\0&2\end{pmatrix}.
$$

$(1,0)$ では二次形式は $6u^2+2v^2$ で、零でない方向すべてに正、行列も可逆です。従って [Morse指数の定義](../../../解析系/VAR/VAR12/index.md#def-var12-index-nullity) から指数0です。

$(-1,0)$ では $-6u^2+2v^2$ で行列式は $-12\ne0$ です。$u$ 軸は負、平面全体は $v$ 軸の正方向を含むため指数1です。[非退化臨界点](#def-mors6-nondegenerate) の条件を両点で満たし、他に臨界点はないので [Morse 関数](#def-mors6-morse-function) です。
<!-- solution-end -->

<a id="ex-mors6-a02"></a>

### MORS6-A02 零方向と核

- Level: A
- 狙い: 二次形式の値が零になることと核を区別する。

$f(x,y)=xy$ の原点における Hessian を求め、二次形式が零になる方向と双線形形式の核をそれぞれ求めよ。

<!-- solution-start -->
**詳細解答**

一次偏微分は $y,x$ なので原点は臨界点です。Hessian は

$$
H=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

[臨界点における Hessian](#def-mors6-critical-hessian) の座標表示から、$U=(a,b)^{\mathsf T}$ に対し二次形式は $U^{\mathsf T}HU=2ab$ です。零になる集合は $a=0$ または $b=0$、すなわち二本の座標軸です。

一方、任意の $V=(c,d)$ に対し $B(U,V)=ad+bc$ です。

$V=(0,1)$ と $(1,0)$ を順に取ると、核に属するには $a=0,b=0$ が必要です。逆に零ベクトルは核に属します。従って核は零であり、[非退化臨界点の定義](#def-mors6-nondegenerate) から原点は非退化です。
<!-- solution-end -->

<a id="ex-mors6-a03"></a>

### MORS6-A03 Hessian の座標変換

- Level: A
- 狙い: 二階微分の変換が合同変換になることを確かめる。

$f(x,y)=x^2-2y^2$ と $x=s+t,y=t$ に対し、新旧 Hessian を求め、原点での変換式を確認せよ。

<!-- solution-start -->
**詳細解答**

旧 Hessian は $H=\operatorname{diag}(2,-4)$ です。代入すると $f=(s+t)^2-2t^2=s^2+2st-t^2$ なので新 Hessian は

$$
K=\begin{pmatrix}2&2\\2&-2\end{pmatrix}.
$$

[臨界点における Hessian](#def-mors6-critical-hessian) の変換式を確認します。原点は一次偏微分 $2x,-4y$ が零なので臨界点です。座標変換の微分行列と積は

$$
J=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
HJ=\begin{pmatrix}2&2\\0&-4\end{pmatrix},
$$

$$
J^{\mathsf T}HJ
=\begin{pmatrix}2&2\\2&-2\end{pmatrix}=K.
$$

$\det J=1$ なので座標変換は可逆です。旧座標での二次形式を $Q_{\mathrm{old}}$、新座標での二次形式を $Q_{\mathrm{new}}$ とすると $Q_{\mathrm{new}}(U)=Q_{\mathrm{old}}(JU)$ です。従って旧座標での二次形式の負部分空間と新座標での負部分空間は $J$ で一対一に対応し、次元も保存されます。
<!-- solution-end -->

<a id="ex-mors6-a04"></a>

### MORS6-A04 指数と局所形状

- Level: A
- 狙い: 標準形の等高線を読み取る。

$f(u,v)=5-u^2-v^2$ の原点の指数を求め、値が $5-\delta,5,5+\delta$ のレベル集合を分類せよ。ただし $\delta>0$ とする。

<!-- solution-start -->
**詳細解答**

一次偏微分は $-2u,-2v$ で、原点は臨界点です。Hessian は $\operatorname{diag}(-2,-2)$ で可逆、二次形式は平面上のすべての非零ベクトルで負なので [Morse指数](../../../解析系/VAR/VAR12/index.md#def-var12-index-nullity) は2です。方程式を変形すると

$$
u^2+v^2=5-f(u,v).
$$

値 $5-\delta$ では右辺が $\delta$ なので半径 $\sqrt\delta$ の円、値 $5$ では原点だけ、値 $5+\delta$ では右辺が負なので空集合です。原点は厳密な局所最大です。
<!-- solution-end -->

<a id="ex-mors6-b01"></a>

### MORS6-B01 高次項を持つ座標変換

- Level: B
- 狙い: 平方完成と可逆性を自力で確認する。

$f(x,y)=x^2+2x^2y-y^2$ の原点を標準形に直せ。逆写像または逆関数定理で座標の可逆性を示せ。

<!-- solution-start -->
**詳細解答**

一次偏微分は $2x+4xy,2x^2-2y$ で原点で零です。二階偏微分を並べると

$$
H(x,y)=\begin{pmatrix}2+4y&4x\\4x&-2\end{pmatrix}.
$$

原点では $\operatorname{diag}(2,-2)$ なので [非退化](#def-mors6-nondegenerate) で、負になる直線が存在し平面全体は負定値でないため指数1です。

$y$ の項を平方完成します。$-y^2+2x^2y=-(y-x^2)^2+x^4$ なので

$$
f=x^2+x^4-(y-x^2)^2.
$$

ここで $x^2+x^4=x^2(1+x^2)$ であり、$1+x^2>0$ なので

$$
u=y-x^2,\qquad v=x\sqrt{1+x^2}
$$

とすれば $f=-u^2+v^2$ です。[Jacobian 行列](../../../基礎科目/RA/RA6/index.md#def-ra6-jacobian) を、行を $u,v$、列を $x,y$ の順で計算します。$v$ は $x$ のみの関数なので

$$
\frac{\partial v}{\partial x}
=\sqrt{1+x^2}+\frac{x^2}{\sqrt{1+x^2}}
=\frac{1+2x^2}{\sqrt{1+x^2}},
\qquad \frac{\partial v}{\partial y}=0.
$$

従って

$$
D(u,v)=
\begin{pmatrix}
-2x&1\\
(1+2x^2)/\sqrt{1+x^2}&0
\end{pmatrix}.
$$

原点では行列式が $-1$ なので [逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) により局所逆写像が存在します。写像は滑らかで、逆写像の微分公式を繰り返せば逆写像も滑らかです。これで [Morse 補題](#thm-mors6-morse-lemma) の標準形を具体的に構成できました。
<!-- solution-end -->

<a id="ex-mors6-b02"></a>

### MORS6-B02 一変数で積分表示を再構成する

- Level: B
- 狙い: 高次の余りを滑らかな係数に取り込む。

$f(x)=e^x-1-x$ について、$f(x)=x^2a(x)$ となる積分表示を導き、原点付近で正の平方に直せ。

<!-- solution-start -->
**詳細解答**

$f'(x)=e^x-1$ なので $f'(0)=0$ です。$x$ を固定し $h(t)=f(tx)$ と置きます。[連鎖律](../../../基礎科目/RA/RA3/index.md#prop-ra3-chain-rule) により、$t$ で微分すると

$$
h'(t)=x(e^{tx}-1),\qquad
h''(t)=x^2e^{tx}.
$$

[Morse 補題の証明](#thm-mors6-morse-lemma) と同じ部分積分で

$$
\int_0^1(1-t)h''(t)\,dt
=-h'(0)+h(1)-h(0)=f(x)
$$

となるため、

$$
a(x)=\int_0^1(1-t)e^{tx}\,dt,\qquad a(0)=\frac12.
$$

ここからは $x$ を変数、積分変数 $t$ を固定した偏微分を考えます。$x$ の $k$ 階微分（$k\ge0$）を取ると、被積分関数は

$$
(1-t)t^ke^{tx}
$$

です。コンパクトな $x$ 区間と $[0,1]$ の直積上でこれらは一様連続なので、Morse 補題の積分表示の証明と同じ差商の一様収束によって $a$ も滑らかです。

また被積分関数は $0\le t<1$ で正なので $a(x)>0$ です。

$y=x\sqrt{a(x)}$ とすれば $f=y^2$ です。微分は

$$
y'(x)=\sqrt{a(x)}+\frac{xa'(x)}{2\sqrt{a(x)}},
\qquad y'(0)=\frac1{\sqrt2}\ne0.
$$

[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) と逆写像の微分公式によって滑らかな局所座標になります。
<!-- solution-end -->

<a id="ex-mors6-b03"></a>

### MORS6-B03 球面の高さと指数

- Level: B
- 狙い: 周囲の空間ではなく多様体の座標で計算する。

単位球面 $S^2$ 上の高さ $f(x,y,z)=z$ が Morse 関数であることを示し、臨界点の指数を求めよ。

<!-- solution-start -->
**詳細解答**

球面は滑らかな関数 $F(x,y,z)=x^2+y^2+z^2$ のレベル集合 $F^{-1}(1)$ です。球面上の点 $p$ では

$$
DF(p)w=2p\cdot w
$$

であり、$w=p$ なら値が2なので微分は全射です。

従って1は正則値であり、[正則レベル集合の接空間](../../GEO/GEO3/index.md#thm-geo3-level-tangent-kernel) から接空間は $p\cdot w=0$ を満たすベクトル全体です。高さは座標射影の制限なので滑らかです。

高さの微分を直接確認するため、$p=(x,y,z)$ で $w=(0,0,1)-zp$ を取ります。$p\cdot w=z-z\|p\|^2=0$ なので接方向です。

高さの微分は $df_p(w)=1-z^2$ となり、$|z|<1$ では正です。従って臨界点ではありません。両極では接平面が水平で全接方向の高さの微分が零です。

北極近傍では $z>0$ とし、$x^2+y^2<1$ の開円板上の $(x,y)$ を座標に取ると $f=\sqrt{1-x^2-y^2}$ です。ここで $f_x=\partial f/\partial x$、$f_y=\partial f/\partial y$ は座標上の偏微分（もう一方の変数を固定）です。一階偏微分は

$$
f_x=-\frac{x}{\sqrt{1-x^2-y^2}},\qquad
f_y=-\frac{y}{\sqrt{1-x^2-y^2}}.
$$

$f_{xx}=\partial_x f_x$、$f_{xy}=\partial_y f_x$ と書き、$s=1-x^2-y^2>0$ と置くと

$$
f_{xx}=-s^{-1/2}-x^2s^{-3/2},
\qquad f_{xy}=-xys^{-3/2},
$$

$$
f_{yy}=-s^{-1/2}-y^2s^{-3/2}.
$$

原点では $s=1$ なので $f_{xx}=f_{yy}=-1$、$f_{xy}=0$ です。北極の Hessian は $-I_2$ で非退化、指数2です。南極では高さが北極の式の負なので Hessian は $I_2$、非退化で指数0です。臨界点は両極だけなので [Morse 関数](#def-mors6-morse-function) です。
<!-- solution-end -->

<a id="ex-mors6-c01"></a>

### MORS6-C01 退化点を通る関数族

- Level: C
- 狙い: 臨界点・指数・局所標準形・退化の失敗機構をつなぐ。

実数 $a$ に対し $f_a(x,y)=x^4-2ax^2+y^2$ とする。すべての臨界点と指数を $a$ の符号ごとに求め、Morse 関数となる条件を示せ。$a>0$ の原点以外の臨界点で具体的な標準座標を構成し、$a=0$ で同じ構成ができない理由を示せ。

<!-- solution-start -->
**詳細解答**

**1. 臨界点と Hessian**

一次偏微分は

$$
\partial_xf_a=4x(x^2-a),\qquad
\partial_yf_a=2y.
$$

従って $a\le0$ では原点のみ、$a>0$ では原点と $(\pm\sqrt a,0)$ が臨界点です。Hessian は

$$
H=\begin{pmatrix}12x^2-4a&0\\0&2\end{pmatrix}.
$$

$a<0$ では原点の対角成分はともに正なので非退化で指数0です。

$a>0$ では原点の対角成分は $-4a,2$ で非退化、負部分空間の最大次元は1です。残る二点では $12a-4a=8a>0$ なので非退化で指数0です。

$a=0$ の原点では $H=\operatorname{diag}(0,2)$ となり、核は $x$ 軸です。接ベクトルの座標成分を $(u,v)$ とすると二次形式は $2v^2$ で負になる方向がないため、[Morse指数と零化次数](../../../解析系/VAR/VAR12/index.md#def-var12-index-nullity) の定義から指数は0、零化次数（核の次元）は1です。

従って [Morse 関数](#def-mors6-morse-function) になるのは $a\ne0$ の場合に限ります。

**2. 二つの最小点で座標を作る**

$x_0=\pm\sqrt a$ とすると $f_a(x_0,0)=-a^2$ です。平方完成により

$$
f_a(x,y)+a^2=(x^2-a)^2+y^2.
$$

$u=x^2-a,v=y$ と置くと $(x_0,0)$ は $(0,0)$ に移り、微分は

$$
D(u,v)(x_0,0)=
\begin{pmatrix}2x_0&0\\0&1\end{pmatrix}.
$$

行列式 $2x_0$ は零でないので [逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) の可逆性の仮定を満たします。実際、$|u|<a/2$ に制限すれば $u+a>0$ であり、$x=\operatorname{sign}(x_0)\sqrt{u+a},y=v$ という滑らかな逆写像があります。従って厳密な局所標準形は $f_a=-a^2+u^2+v^2$ です。

**3. 退化の場合**

$a=0$ では候補 $u=x^2,v=y$ の微分行列は原点で $\operatorname{diag}(0,1)$ となり、階数1なので逆関数定理の仮定が失われます。他の滑らかな座標でも非退化な平方和には直せません。

[臨界点における Hessian](#def-mors6-critical-hessian) の座標変換式によれば、臨界点では可逆な $J$ による $J^{\mathsf T}HJ$ が Hessian を表します。$H$ の核は非零なので、新座標でも $J^{-1}(\ker H)$ は非零です。ところが非退化な平方和の Hessian の核は零であり、矛盾します。原点が厳密な最小点であっても非退化性は保証されません。
<!-- solution-end -->

## 6. まとめと次講

臨界点では Hessian が接空間上の座標不変な対称双線形形式になります。核が零なら Morse 補題によって関数を厳密な二次標準形に直せます。負の平方の個数は Morse指数であり、臨界値近傍の局所形状を決めます。次講では臨界点が存在しない値の帯で、ベクトル場の流れを使ってレベル集合を互いに対応させます。

## 参考文献

- J. Milnor, *Morse Theory*, Princeton University Press, 1963, Part I, §2 (The Morse Lemma).
- J. M. Lee, *Introduction to Smooth Manifolds*, 2nd ed., Springer, 2013, Chapter 6 (Morse functions).
