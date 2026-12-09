# HCP6 K3曲面のPicard格子・有理(1,1)とHodge数の区別

## 1. 同じHodge数でも独立な代数的曲線類の数は違う

前講の[曲線積の混合Hodge類の表示](../HCP5/index.md#prop-hcp5-mixed-hom)では、複素型の次元と有理係数で実現できる類の次元が違うことを見た。ここで[有理Hodge類](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-hodge-class)とは、本講の次数2の場合、有理二次類のうち複素係数像が $(1,1)$ 型であるものを指す。本講ではこの違いを、二次コホモロジーの交叉形式も含めて調べる。主役はK3曲面である。ここでは複素射影的なものだけを扱う。

既習の[K3曲面の定義](../../../幾何系/CYG/CYG1-05/index.md#def-cyg1-05-k3)では、滑らかで連結・コンパクトな複素曲面が単連結かつ標準束が正則自明であることを要求した。本講ではそのうち射影的なものを射影K3曲面と呼ぶ。

標準束 $K_X$ は正則二形式の線束であり、自明性から至る所で零にならない大域正則二形式が得られる。単連結性から一次整数ホモロジーは零（一次Hurewicz同型による基本群のAbel化）である。従って一次有理コホモロジーも零である。射影性によるKähler性と[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)から $H^{0,1}(X)=0$ となる。Dolbeaultの同型でこれは $H^1(X,\mathcal O_X)=0$ を意味する。ここで $\mathcal O_X$ は正則関数の層である。この消滅が後でPicard群への第一Chern類の単射性を与える。

具体例は射影三次元空間の滑らかな四次超曲面である。例えば既習の[Fermat四次曲面がK3であること](../../../幾何系/CYG/CYG1-05/index.md#prop-cyg1-05-k3)は、次の方程式から滑らかさ、標準束、単連結性をそれぞれ検証して得た。

$$
X_F=\{[z_0:z_1:z_2:z_3]\in\mathbb P^3:
z_0^4+z_1^4+z_2^4+z_3^4=0\}
$$

一般の滑らかな四次超曲面にも同じ随伴公式と[Lefschetz超平面定理](../../../幾何系/CYG/CYG1-05/index.md#thm-cyg1-05-lefschetz-input)が適用できるためK3になる。

Fermat四次の二次群の階数22は[既習のBetti数とHodge数の計算](../../../幾何系/CYG/CYG1-05/index.md#prop-cyg1-05-hodge)から分かる。本講ではその一般化として次の整数係数の古典的事実を外部入力とする（Huybrechts, *Lectures on K3 Surfaces*, 2016, 第1章 §1–3、[著者公開講義録](https://www.math.uni-bonn.de/people/huybrech/K3.html)）。射影K3曲面について $H^2(X;\mathbb Z)$ は階数22の自由Abel群で、その交叉形式は偶かつユニモジュラーである（格子用語は第3節で定義する）。この一般的な位相・整数格子の構造定理は引用範囲とし、Hodge数とPicard部分格子の議論を自力で組み立てる。

## 2. 二次群の22方向を分ける

[Hodge数の定義](../../../幾何系/HOD/HOD1-07/index.md#def-hod1-07-hodge-numbers)に従い、$H^{p,q}(X)$ は複素二重次数 $(p,q)$ のHodge型部分空間、$h^{p,q}$ はその複素次元とする。$b_k$ は $H^k(X;\mathbb Q)$ の有理次元であり、係数拡張とde Rham同型により複素de Rhamコホモロジーの次元とも等しい。ここで $0\le p,q\le2$、$0\le k\le4$ である。K3曲面では二次群のうち正則二形式とその共役が各1方向を占める。

<a id="prop-hcp6-k3-hodge-numbers"></a>

<!-- formal-statement-start -->
> **命題（射影K3曲面のHodge数）**
>
> 射影K3曲面 $X$ の二次Hodge数は $h^{2,0}=h^{0,2}=1$、$h^{1,1}=20$ である。さらに $h^{0,0}=h^{2,2}=1$ であり、$p+q$ が奇数のHodge数は零である。
<!-- formal-statement-end -->

### 証明の見取り図

標準束の自明性と正則関数の定数性で正則二形式の次元を決め、二次群の階数22から中央の次元を引き算する。

<!-- proof-start -->
### 証明

$K_X\simeq\mathcal O_X$ であるから、大域正則二形式は固定した非零の大域枠 $\sigma$ に正則関数を掛けた形 $f\sigma$ で一意に書ける。連結コンパクト複素多様体上の正則関数 $f$ は絶対値の最大点を持つ。その点を通る局所座標内の複素直線に制限すると[最大値原理](../../../解析系/CA/CA3/index.md#thm-ca3-maximum-modulus)により各直線上で定数になる。従って最大点の近傍で定数であり、最大値を取る点の集合は開かつ閉なので連結性から全体で定数である（局所的に定数なら連結性から同じ値になる）。よって $h^{2,0}=1$ となる。

[射影埋め込みからKähler形式を作る定理](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)により $X$ はコンパクトKählerである。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)と[Hodge数の共役対称性](../../../幾何系/HOD/HOD1-07/index.md#thm-hod1-07-hodge-conjugation)により $h^{0,2}=h^{2,0}=1$ である。第1節の整数コホモロジーの入力を有理化すると $b_2=22$ であるから、

$$
22=h^{2,0}+h^{1,1}+h^{0,2}=1+h^{1,1}+1
$$

となり $h^{1,1}=20$ を得る。

$H^1(X,\mathcal O_X)$ は $(0,1)$ 成分に対応するので、第1節の消滅から $h^{0,1}=0$、[Hodge数の共役対称性](../../../幾何系/HOD/HOD1-07/index.md#thm-hod1-07-hodge-conjugation)から $h^{1,0}=0$ であり $b_1=0$。

$X$ は連結なコンパクトKähler曲面なので、[Betti数に対するKähler制約](../../../幾何系/HOD/HOD1-07/index.md#thm-hod1-07-betti-constraints)に $n=2$ を代入すると $b_3=b_1=0$、$b_4=b_0=1$ である。位相的にも実次元4の閉向き付け可能多様体への[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)を有理化して同じ結論を得る。

Hodge分解の次元は非負整数なので三次の各型は零、零次と四次ではそれぞれ唯一の型 $(0,0),(2,2)$ の次元が1となる。
<!-- proof-end -->

ここで得た20は複素係数の型空間の次元であり、20本の独立な代数的因子が存在することはまだ意味しない。

## 3. 整数格子とPicard群を重ねる

二次の整数類を $\Lambda=H^2(X;\mathbb Z)$ と書く。複素向きの基本類でcup積を評価することで、整数値の対称双線形形式

$$
I(a,b)=\int_X a\smile b
$$

が定まる。二つの次数はともに2なので次数付き可換性の符号は $(-1)^4=1$ である。

ここで $\int_X$ は四次コホモロジー類を基本類 $[X]$ で評価する記号である。以下では交叉数を短く $ab=I(a,b)$、$a^2=I(a,a)$ とも書く。二次類そのもののcup積（四次類）と、その評価値である交叉数を区別する。

前講の複素トーラスでは格子を実基底の整数線形結合として扱った。本講ではその整数群に交叉形式という追加構造を持たせる。有限階数の自由Abel群に非退化な整数値対称双線形形式を付けたものを格子という。非退化とは有理化した形式で、すべての相手と直交する元が零に限られることである。非退化な形式でも、平方が零となる非零元は存在し得る（後述の格子 $U$ の基底元がその例である）。基底 $u_1,\ldots,u_r$ を取り、$G_{ij}=I(u_i,u_j)$ と定める。有理座標の列ベクトルを $x=(x_j)$、$v=\sum_jx_ju_j$ とすると、双線形性から

$$
I(u_i,v)=\sum_{j=1}^r G_{ij}x_j.
$$

基底の全てと直交すれば任意の相手とも直交するので、形式の核は連立方程式 $Gx=0$ の解空間に対応する。従って有限階数のこの場合、非退化であることと $\det G\ne0$ は同値である。

偶格子とは全ての元 $v$ で $I(v,v)$ が偶数になる格子、ユニモジュラーとは $\det G=\pm1$ の格子である。符号 $(s_+,s_-)$ は実係数に拡張した形式の正・負方向の次元を表す。

例えば二つの基底 $e,f$ の積が $e^2=f^2=0$、$I(e,f)=1$ である格子 $U$ では、$v=ae+bf$ に対し $v^2=2ab$ なので偶である。行列と行列式は

$$
G=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad \det G=-1.
$$

したがって非退化かつユニモジュラーである。$e+f,e-f$ は互いに直交し平方が $2,-2$ なので符号は $(1,1)$ である。

第1節の入力と[全二次交叉形式の符号](../../../幾何系/HOD/HOD1-13/index.md#cor-hod1-13-full-signature)に $h^{2,0}=1,h^{1,1}=20$ を代入すると、K3曲面の全格子 $\Lambda$ の符号は $(3,19)$ になる。

正方向3本のうち2本は正則二形式とその共役から来ており、因子の方向ではない。

さらに偶ユニモジュラー不定値格子の分類定理（Huybrechts 第14章 §1）を引用すると、全格子は $U^{\oplus3}\oplus E_8(-1)^{\oplus2}$ と同型である。

ここで $E_8$ は階数8の正定値偶ユニモジュラー格子、$E_8(-1)$ はその形式を負にしたものである。

階数は $3\cdot2+2\cdot8=22$、符号は $(3,3+16)=(3,19)$ と検算できる。この分類定理は本講の残りの証明には不要である。

代数的線束の同型類の群を $\operatorname{Pic}(X)$、[正則線束の同型類の群](../../CAG/CAG1-10/index.md#def-cag1-10-analytic-picard)を $\operatorname{Pic}_{\rm hol}(X)$ と書く。群演算はテンソル積であり、射影性の下では[射影GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)により両者を同一視できる。$c_1$ はその線束を二次整数類へ送る第一Chern類の写像である（[第一Chern類の存在障害と逆像](../HCP2/index.md#prop-hcp2-obstruction-fibers)）。一般の滑らかな複素射影多様体のNéron–Severi群はPicard群を代数的に自明な線束（代数同値で自明束に移る線束）の部分群で割ったものである。複素射影多様体ではその部分群は第一Chern類の核、すなわち $\operatorname{Pic}^0(X)$ に一致するという標準的なPicard理論を引用する（Huybrechts 第17章 §1）。K3曲面ではこの核が零であることを指数列から直接確認できる。

<a id="def-hcp6-picard-lattice"></a>

<!-- formal-statement-start -->
> **定義（K3曲面のPicard格子とPicard数）**
>
> 射影K3曲面 $X$ について、$\operatorname{NS}(X)$ を第一Chern類の像 $c_1(\operatorname{Pic}(X))\subset H^2(X;\mathbb Z)$ と同一視する。これに交叉形式 $I$ を制限したものをPicard格子といい、その自由Abel群としての階数をPicard数 $\rho(X)$ という。
<!-- formal-statement-end -->

この像が本当に非退化な格子となることは第5節で証明する。まず像の要素を判定する方法を求める。

<!-- definition-example-start: def-hcp6-picard-lattice -->
**定義の確認**（非常に一般の四次曲面）。 「非常に一般」とは、滑らかな四次曲面のパラメータ空間の可算個の真の閉代数部分集合を除いたところで成立するという意味である。第4節で明記する外部入力により、そのような曲面では超平面線束の類がPicard群を生成する。超平面線束の第一Chern類を $h=c_1(\mathcal O_X(1))$ とすると、[超曲面の次数計算](../../../幾何系/CYG/CYG1-05/index.md#thm-cyg1-05-chern-input)に $d=4$ を代入して $I(h,h)=4$ となる。

従って $h$ は無限位数であり、第一Chern類の像は自由階数1の群 $\mathbb Z h$ になる。二つの元に制限した交叉形式は $I(mh,nh)=4mn$ であり、交叉行列 $(4)$ は非退化である。

以上からこの曲面のPicard格子は階数1の偶格子であり、Picard数は1である。Hodge数20との比較は第4節で行う。
<!-- definition-example-end -->

<a id="thm-hcp6-picard-hodge"></a>

<!-- formal-statement-start -->
> **定理（K3曲面の整数・有理Hodge類とPicard群）**
>
> 射影K3曲面 $X$ について、第一Chern類は単射であり、

$$
\operatorname{Pic}(X)\simeq\operatorname{NS}(X)
=\Lambda\cap H^{1,1}(X).
$$

> 交わりは $H^2(X;\mathbb C)$ の中で取る。$\Lambda$ が自由であるため、整数類と有理類は係数拡張でこの空間に単射で入る。さらに

$$
\operatorname{NS}(X)\otimes_{\mathbb Z}\mathbb Q
=H^2(X;\mathbb Q)\cap H^{1,1}(X).
$$

> $\operatorname{NS}(X)$ は $\Lambda$ の原始部分群（商群に零以外の有限位数元がない部分群）であり、

$$
1\le \rho(X)\le 20.
$$
<!-- formal-statement-end -->

### 証明の見取り図

指数列で核を消し、Lefschetz (1,1) 定理で像を決定する。有理類は分母を払って整数類に戻し、原始性は非零整数による乗法で型が変わらないことから示す。

<!-- proof-start -->
### 証明

[第一Chern類の存在障害と逆像](../HCP2/index.md#prop-hcp2-obstruction-fibers)で用いた指数列の部分は

$$
H^1(X,\mathcal O_X)\longrightarrow
\operatorname{Pic}_{\rm hol}(X)
\xrightarrow{c_1} H^2(X;\mathbb Z)
$$

である。左端は第1節で示した消滅により零であり、完全性から $\ker c_1=0$。射影性から[射影GAGAによるPicard群の比較](../../CAG/CAG1-10/index.md#thm-cag1-10-picard-gaga)で正則線束を代数的線束と同一視できる。

[Lefschetz (1,1)定理](../HCP3/index.md#thm-hcp3-lefschetz-11)をこのコンパクトKähler曲面に適用すると、整数二次類が第一Chern類になることと、その複素係数像が $(1,1)$ 型であることが同値になる。$\Lambda$ は自由なので複素化への写像も単射であり、整数の交わりの等式を得る。

次に $a\in H^2(X;\mathbb Q)\cap H^{1,1}(X)$ とする。整数基底で $a$ の有理係数の分母を全て払う正整数 $m$ を取る。$ma\in\Lambda$ かつ $ma\in H^{1,1}(X)$ なので、整数の等式から $ma\in\operatorname{NS}(X)$。したがって $a=(ma)/m$ は $\operatorname{NS}(X)\otimes\mathbb Q$ に属する。逆包含は整数の等式と型空間の線形性から成立する。

原始性を確かめる。$v\in\Lambda$ と非零整数 $m$ に対し $mv\in\operatorname{NS}(X)$ なら $mv\in H^{1,1}(X)$ であり、複素数 $1/m$ を掛けて $v\in H^{1,1}(X)$。よって $v\in\operatorname{NS}(X)$。商の元 $v+\operatorname{NS}(X)$ が有限位数なら零になることが示された。

整数基底に関する有理行列の階数は、複素化しても変わらない（非零小行列式がそのまま非零であるため）。従って $\operatorname{NS}(X)$ の独立な $\rho$ 本の元は複素化後も独立で、全て20次元の $H^{1,1}(X)$ に入るので $\rho\le20$。

一方、射影埋め込みの超平面線束の第一Chern類を $h$ とする。[射影埋め込みのKähler類](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)から $h$ は正の定数倍を除いてKähler形式の類であり、$\int_X h^2>0$。

特に $h\ne0$ なので $\rho\ge1$ となる。
<!-- proof-end -->

## 4. 四次曲面で20と1を区別する

滑らかな四次曲面の超平面類 $h$ は $h^2=4$ を満たす。ここで平方は最上次の評価値を表す。実際、二つの一般超平面を取ると交わりは射影直線となり、その直線に四次方程式を制限して得る零点は重複度込みで4個である（[超曲面の次数計算](../../../幾何系/CYG/CYG1-05/index.md#thm-cyg1-05-chern-input)で $d=4$）。[因子のサイクル類と第一Chern類](../HCP3/index.md#prop-hcp3-divisor-chern)および[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)から、この数は $\int_X h\smile h$ である。

次の二つのPicard数の計算を外部定理として使う。Huybrechts 第17章 §1（Fermat の格子については第3章 §2.6）を参照。一般性の証明にはNoether–Lefschetz理論が必要である。

- 非常に一般の滑らかな複素四次曲面では 超平面線束がPicard群を生成する。[整数・有理Hodge類とPicard群の定理](#thm-hcp6-picard-hodge)で第一Chern類に移すと $\operatorname{NS}(X)=\mathbb Z h$ であり、$\rho=1$。
- 第1節のFermat四次曲面では $\rho=20$ である。

第一の場合、Picard格子の交叉行列は $(4)$ であり、非退化、偶、符号 $(1,0)$ である。有理Hodge類は $\mathbb Q h$ なので、その複素線形包は20次元の型空間のうち1次元しか占めない。

例えば $h/2$ は有理Hodge類だが整数類ではない。もし整数なら第3節の等式から $\operatorname{NS}(X)=\mathbb Z h$ に入ることになり矛盾する。

Fermat曲面では独立な20本の整数Hodge類が型空間を複素線形に張る。

どちらも $h^{1,1}=20$ である。違うのは20次元の型空間が固定された有理構造に対してどれだけ有理方向を含むかである。

## 5. Picard格子の符号と直交補空間

偏極とはここでは豊富線束 $L$（ある正のテンソル冪 $L^{\otimes m}$ が射影埋め込みを与える線束）を選ぶことであり、その第一Chern類を $h=c_1(L)$ とする。$c_1(L^{\otimes m})=mh$ は[射影埋め込みのKähler類](../../../幾何系/KAH/KAH1-14/index.md#thm-kah1-14-projective-integral)の正の定数倍だから、$h$ もKähler類の正の定数倍である。従って $h^2>0$ である。K3曲面のPicard格子はこの正方向を持つので、[複素曲面のHodge指数定理](../../../幾何系/HOD/HOD1-13/index.md#thm-hod1-13-hodge-index)を使って残りの符号を確定できる。

<a id="thm-hcp6-picard-signature"></a>

<!-- formal-statement-start -->
> **定理（Picard格子の符号）**
>
> 射影K3曲面のPicard格子は偶かつ非退化で、符号は $(1,\rho-1)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

偏極方向を取り除くと実 $(1,1)$ 空間の中で偏極と直交する元だけが残る。この部分の非零元の平方は全て負である。

<!-- proof-start -->
### 証明

$N=\operatorname{NS}(X)\otimes\mathbb R$ と置く。[K3曲面の整数・有理Hodge類とPicard群](#thm-hcp6-picard-hodge)から、これは実 $(1,1)$ 空間 $H^2(X;\mathbb R)\cap H^{1,1}(X)$ の部分空間であり、偏極類 $h$ を含む。$h^\perp$ は $I(v,h)=0$ を満たす実類 $v$ の空間を表す。任意の $a\in N$ に対し

$$
a=\frac{I(a,h)}{I(h,h)}h+v,\qquad
v=a-\frac{I(a,h)}{I(h,h)}h
$$

と置くと $v\in N$ かつ

$$
I(v,h)=I(a,h)-\frac{I(a,h)}{I(h,h)}I(h,h)=0.
$$

分母は $I(h,h)>0$ なので割れる。従って $N=\mathbb Rh\oplus(N\cap h^\perp)$ は直交直和である。

[複素曲面のHodge指数定理](../../../幾何系/HOD/HOD1-13/index.md#thm-hod1-13-hodge-index)をKähler類の正の定数倍である $h$ に適用すると、実 $(1,1)$ 空間で $h$ に直交する非零元 $v$ の平方は厳密に負となる。

従って第一成分は正1方向、第二成分は負 $\rho-1$ 方向であり、核はない。

整数類の平方は第1節の全格子の偶性を引き継ぐ。以上で主張が成立する。
<!-- proof-end -->

例えば独立な二つの因子類 $h,c$ の交叉数が $h^2=4$、$hc=1$、$c^2=-2$ であれば、それらの張る部分格子の行列は

$$
G=\begin{pmatrix}4&1\\1&-2\end{pmatrix}.
$$

行列は整数値対称であり、$(ah+bc)^2=4a^2+2ab-2b^2$ は偶数である。行列式は $-9\ne0$ なので非退化である。

$c-h/4$ は $h$ と直交し平方は $-2-1/4=-9/4$。従って符号は $(1,1)$ である。この計算は与えられた二類の部分格子についてのもので、全Picard格子を決めたことにはならない。

残った整数方向を記録するため、全格子でPicard格子に直交する部分を取る。

<a id="def-hcp6-transcendental-lattice"></a>

<!-- formal-statement-start -->
> **定義（K3曲面の超越格子）**
>
> 射影K3曲面 $X$ の超越格子を

$$
T(X)=\{t\in H^2(X;\mathbb Z):I(t,n)=0
\quad(\forall n\in\operatorname{NS}(X))\}
$$

> と定め、交叉形式を制限して用いる。
<!-- formal-statement-end -->

例えば $U$ で $h=e+2f$ とする。整数 $a,b$ に対し双線形性と $I(e,e)=I(f,f)=0$、$I(e,f)=I(f,e)=1$ から

$$
I(ae+bf,h)=2a+b.
$$

従って直交条件は $b=-2a$ であり、$\mathbb Z h$ の直交補は $\mathbb Z(e-2f)$ である。平方は $-4$ で非退化であり、これは直交補を整数方程式から取り出す手順の小さな模型である。

<!-- definition-example-start: def-hcp6-transcendental-lattice -->
**定義の確認**（Picard数1の四次曲面）。 第4節の非常に一般の四次曲面を取り、Picard格子の生成元を $h$ とする。任意の整数二次類 $t$ に対し、全ての整数 $m$ について $I(t,mh)=mI(t,h)$ となる。

従って $t$ が超越格子に属することと $I(t,h)=0$ は同値である。例えば整数二次類 $a$ に対して $t=4a-I(a,h)h$ は整数二次類であり、

$$
I(t,h)=4I(a,h)-I(a,h)I(h,h)=0
$$

となるから超越格子に入る。一方 $I(h,h)=4$ なので $h$ 自身は入らない。ここでは定義の全称条件を一つの整数方程式に帰着した。階数と非退化性は次の命題で求める。
<!-- definition-example-end -->

<a id="prop-hcp6-transcendental-signature"></a>

<!-- formal-statement-start -->
> **命題（超越格子の階数と符号）**
>
> 射影K3曲面では $T(X)$ の階数は $22-\rho$、符号は $(2,20-\rho)$ である。また

$$
H^2(X;\mathbb Q)=
(\operatorname{NS}(X)\otimes\mathbb Q)
\oplus (T(X)\otimes\mathbb Q).
$$

> この直交直和は一般には整数係数で成立しない。
<!-- formal-statement-end -->

### 証明の見取り図

Picard格子の非退化性で有理直交分解を作り、整数直交補の有理化と比較する。全格子の符号からPicard格子の符号を引く。

<!-- proof-start -->
### 証明

$\operatorname{NS}(X)$ の整数基底を $n_1,\ldots,n_\rho$ とし、$G_{ij}=I(n_i,n_j)$ と置く。[Picard格子の符号](#thm-hcp6-picard-signature)により $G$ は可逆である。

任意の有理類 $a$ に対し $b_i=I(n_i,a)$ とおき $Gx=b$ を解くと、$x=G^{-1}b$ は有理係数になる。ここで $G$ は $\rho\times\rho$ 行列、$x,b$ は長さ $\rho$ の列ベクトルであり、整数行列 $G$ の行列式が非零なので逆行列の成分は有理数である。

$n=\sum_jx_jn_j$ と $t=a-n$ と置けば

$$
I(n_i,t)=b_i-\sum_jG_{ij}x_j=0
$$

である。従って全有理空間はPicard部分とその直交補の和であり、共通部分は $G$ の非退化性から零である。有理直交補の任意の元は正整数で分母を払うと整数直交補 $T(X)$ に入るので、直交補はちょうど $T(X)\otimes\mathbb Q$ である。

直交直和の次元は加算されるから階数は $22-\rho$。全空間の符号 $(3,19)$ からPicard部分の $(1,\rho-1)$ を引き、補空間の符号は $(2,20-\rho)$ となる。特に非退化である。

整数直和については、上の $G^{-1}$ が整数行列とは限らない。例えば $\rho=1$ で超平面類 $h$ が基底、$h^2=4$ の非常に一般の四次曲面を考える。

$h$ は第3節の原始性から全整数格子でも原始元である。全格子はユニモジュラーなので $I(h,a)=1$ となる整数類 $a$ が存在する。

実際、$h$ の整数座標の最大公約数は1であり、全格子の交叉行列は整数逆行列を持つため、$I(h,-)$ の座標の最大公約数も1である。Bézoutの等式から値1を実現できる。

この $a$ が整数直和 $a=kh+t$ に入るなら $I(h,a)=4k$ となり1にはならない。したがって整数直和には入らない。
<!-- proof-end -->

Picard数1の四次曲面では超越格子の階数21、符号 $(2,19)$。Fermat四次曲面では階数2、符号 $(2,0)$ である。前者には因子で説明できない有理方向が多く、後者でも正則二形式を支える二方向は残る。

## 6. 演習

### Level A

<a id="ex-hcp6-a1"></a>

#### HCP6-A1 Hodge数の復元

- Level: A

射影K3曲面の $b_2=22$、$h^{2,0}=1$ と共役対称性から $h^{1,1}$ を求めよ。これはPicard数を決めるか。

<!-- solution-start -->
### 詳細解答

[Hodge数の共役対称性](../../../幾何系/HOD/HOD1-07/index.md#thm-hod1-07-hodge-conjugation)から $h^{0,2}=1$。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)の直和の次元を足すと $22=1+h^{1,1}+1$ なので $h^{1,1}=20$。Picard数は型空間に入る整数類の階数であり、型空間の複素次元だけでは決まらない。非常に一般の四次曲面では1、Fermat四次曲面では20という第4節の二例がその違いを示す。
<!-- solution-end -->

<a id="ex-hcp6-a2"></a>

#### HCP6-A2 一つの偏極の平方

- Level: A

Picard格子が $\mathbb Zh$、$h^2=6$ であると仮定する。$3h,-2h$ の交叉数と $3h$ の平方を求め、格子が偶であることを確かめよ。

<!-- solution-start -->
### 詳細解答

双線形性から $I(3h,-2h)=3(-2)6=-36$、$I(3h,3h)=9\cdot6=54$。任意の整数 $m$ に対し $I(mh,mh)=6m^2$ は偶数である。基底 $h$ の行列は $(6)$ で非退化、正方向のみなので符号は $(1,0)$ である。
<!-- solution-end -->

<a id="ex-hcp6-a3"></a>

#### HCP6-A3 整数類と有理類

- Level: A

$\operatorname{NS}(X)=\mathbb Zh$ である射影K3曲面について、$a=3h/5$ は有理Hodge類か。整数類か。

<!-- solution-start -->
### 詳細解答

[K3曲面の整数・有理Hodge類とPicard群](#thm-hcp6-picard-hodge)から有理Hodge類は $\mathbb Q h$ であり、$a$ はこの中に入る。

もし整数類なら $(1,1)$ 型でもあるので $\operatorname{NS}(X)$ に属し、ある整数 $m$ で $a=mh$ となる。

$h\ne0$ から $m=3/5$ となり整数性に反する。よって整数類ではない。
<!-- solution-end -->

<a id="ex-hcp6-a4"></a>

#### HCP6-A4 格子の符号

- Level: A

射影K3曲面のPicard数が7であるとする。Picard格子と超越格子の階数と符号を求めよ。

<!-- solution-start -->
### 詳細解答

[Picard格子の符号](#thm-hcp6-picard-signature)から階数7、符号 $(1,7-1)=(1,6)$。

[超越格子の階数と符号](#prop-hcp6-transcendental-signature)から超越格子の階数は $22-7=15$、符号 $(2,20-7)=(2,13)$。階数の和は22、符号の和は $(3,19)$ となり、全格子の値と一致する。
<!-- solution-end -->

### Level B

<a id="ex-hcp6-b1"></a>

#### HCP6-B1 偏極に直交する成分

- Level: B

射影K3曲面上の独立な整数因子類 $h,c$ が $h^2=8,hc=2,c^2=-2$ を満たし、$h$ は偏極類とする。$v=c-\lambda h$ が $h$ と直交するよう $\lambda$ を選び、$v^2$ と二類の張る格子の符号を求めよ。

<!-- solution-start -->
### 詳細解答

$I(c-\lambda h,h)=2-8\lambda$ だから $\lambda=1/4$。平方は

$$
v^2=-2-2(1/4)2+(1/16)8=-5/2.
$$

$h,v$ は独立で直交し、平方はそれぞれ8と $-5/2$ なので実空間で符号は $(1,1)$。

$h,c$ の張る格子の基底 $h,c$ に関する交叉行列の行列式も $8(-2)-2^2=-20$ と非零である。これは[Picard格子の符号](#thm-hcp6-picard-signature)で用いた直交化を具体的に実行したものである。
<!-- solution-end -->

<a id="ex-hcp6-b2"></a>

#### HCP6-B2 整数直交補と指数

- Level: B

格子 $U=\mathbb Ze\oplus\mathbb Zf$ で $e^2=f^2=0, I(e,f)=1$ とする。$h=e+3f$ の整数直交補を求めよ。$\mathbb Zh$ と直交補の和は $U$ に等しいか。

<!-- solution-start -->
### 詳細解答

$a e+b f$ と $h$ の積は $3a+b$ なので、直交条件は $b=-3a$。従って直交補は $\mathbb Z(e-3f)$。$h^2=6$、$(e-3f)^2=-6$ である。和の任意の元は

$$
m(e+3f)+n(e-3f)=(m+n)e+3(m-n)f.
$$

$f$ の係数は3の倍数なので $f$ 自身は和に入らない。有理係数なら $e=(h+(e-3f))/2$、$f=(h-(e-3f))/6$ なので全空間を張る。整数格子の指数（商群の元の個数）も求められる。座標 $(a,b)$ が上の和に入る条件は

$$
b-3a=-6n
$$

を満たす整数 $n$ が存在することである。逆に $b-3a$ が6の倍数なら $n=(3a-b)/6$、$m=a-n$ は整数となり、上の表示を得る。よって準同型 $(a,b)\mapsto b-3a\bmod 6$ の核がこの和である。この写像は $(0,1)$ を1へ送るので全射であり、商群は $\mathbb Z/6\mathbb Z$、指数は6である。二つの生成元を列とする行列の行列式 $-6$ とも一致する。
<!-- solution-end -->

<a id="ex-hcp6-b3"></a>

#### HCP6-B3 有理方向と複素方向の違い

- Level: B

有理空間 $V=\mathbb Q^3$ の複素化の中の部分空間 $W=\{(x,y,z)\in\mathbb C^3:y=\sqrt2\,x\}$ を考える。$\dim_{\mathbb C}W$ と $\dim_{\mathbb Q}(V\cap W)$ を求めよ。これはK3の何の違いを説明する模型か。

<!-- solution-start -->
### 詳細解答

$x,z$ が任意の複素数で $y$ が決まるので、$(1,\sqrt2,0),(0,0,1)$ が複素基底となり $\dim_{\mathbb C}W=2$。

一方、有理座標を仮定して $x\ne0$ なら $y/x=\sqrt2$ となり有理数の商が無理数になる矛盾を得る。

従って $x=0,y=0$ であり $V\cap W=\mathbb Q(0,0,1)$、次元は1。

K3曲面の型空間の複素次元 $h^{1,1}$ と有理Hodge類の次元 $\rho$ が一致しない機構を示す線形代数模型である。この模型自体をK3曲面のHodge構造だと主張しているわけではない。
<!-- solution-end -->

<a id="ex-hcp6-b4"></a>

#### HCP6-B4 Hodge指数定理による候補の排除

- Level: B

ある射影K3曲面で偏極 $h$ と独立な因子類 $c$ が $h^2=4,hc=2,c^2=2$ を満たすと仮定する。この仮定が矛盾することを示せ。

<!-- solution-start -->
### 詳細解答

$v=c-h/2$ と置くと $I(v,h)=2-4/2=0$。独立性より $v\ne0$ であり実 $(1,1)$ 型である。ところが

$$
v^2=2-2(1/2)2+(1/4)4=1>0.
$$

[複素曲面のHodge指数定理](../../../幾何系/HOD/HOD1-13/index.md#thm-hod1-13-hodge-index)は偏極に直交する非零の実 $(1,1)$ 類の平方を負にするので矛盾する。全二次空間には正方向が3本あることと、因子の張る空間に正方向が1本しかないことを混同してはいけない。
<!-- solution-end -->

### Level C

<a id="ex-hcp6-c1"></a>

#### HCP6-C1 二種類の四次曲面を比較する

- Level: C

非常に一般の滑らかな複素四次曲面 $X$ とFermat四次曲面 $Y$ について、第4節のPicard数の入力を使い、(i) 両者の有理Hodge類の次元、(ii) 超越格子の階数と符号、(iii) 有理Hodge類の複素線形包が $H^{1,1}$ に等しいか、を求めよ。

(iv) $X$ の超平面類 $h$ に対して $H^2(X;\mathbb Z)=\mathbb Zh\oplus T(X)$ が成立するかも理由付きで答えよ。

<!-- solution-start -->
### 詳細解答

(i) 第4節から $\rho(X)=1,\rho(Y)=20$。[K3曲面の整数・有理Hodge類とPicard群](#thm-hcp6-picard-hodge)で有理Hodge類の空間はPicard格子の有理化なので、次元は順に1と20。

(ii) [超越格子の階数と符号](#prop-hcp6-transcendental-signature)を各 $\rho$ に適用すると、$T(X)$ の階数は21で符号 $(2,19)$、$T(Y)$ の階数は2で符号 $(2,0)$。

(iii) 有理基底の複素化は独立性を保つので、線形包の複素次元はそれぞれ1と20。両曲面とも[射影K3曲面のHodge数](#prop-hcp6-k3-hodge-numbers)により $h^{1,1}=20$ だから、$X$ では真部分空間、$Y$ では全空間となる。

(iv) $h^2=4$、$\operatorname{NS}(X)=\mathbb Zh$ であり、[K3曲面の整数・有理Hodge類とPicard群](#thm-hcp6-picard-hodge)の原始性から $h$ は全格子の原始元である。

全格子はユニモジュラーなので $h$ との積が1となる整数類 $a$ が存在する（[超越格子の階数と符号](#prop-hcp6-transcendental-signature)の証明で示した座標の最大公約数の議論）。

整数直和が成立するなら $a=kh+t$、$k\in\mathbb Z,t\in T(X)$ と書け、$I(h,a)=4k+0$。

これは1と等しくならない。よって有理直交直和は成立するが、整数直和は成立しない。
<!-- solution-end -->

## 7. 次講への接続

二次の整数Hodge類は線束によって記述でき、射影K3曲面のPicard数は複素Hodge数とは別の量であることを見た。次講では、サイクル類が零であっても残る幾何的情報を取り出すために中間JacobianとAbel–Jacobi写像を導入する。境界鎖の選び方を変えたときに積分が周期だけ変わることが構成の鍵となる。

## 参考文献

- Daniel Huybrechts, *Lectures on K3 Surfaces*, Cambridge University Press, 2016, 第1章 §1–3（定義・基本不変量）、第3章 §2.6（Fermat四次曲面）、第14章（格子）、第17章 §1（複素K3のPicard群）。[著者公開の草稿](https://www.math.uni-bonn.de/people/huybrech/K3.html)。
