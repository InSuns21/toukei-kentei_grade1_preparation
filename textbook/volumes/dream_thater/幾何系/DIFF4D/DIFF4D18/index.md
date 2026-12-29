# DIFF4D18 Kähler曲面・K3・blow-upと基本類の例（HOD1等を再利用）

[SW随伴不等式](../DIFF4D17/index.md#thm-diff4d17-adjunction) は基本類を知れば曲面の種数を制約します。しかし期待次元の計算だけでは不変量の非零性は分かりません。[SW基本類の定義](../DIFF4D17/index.md#def-diff4d17-basic-class)では、あるSpinᶜ構造の行列式第一Chern類であることに加え、その構造のSW不変量が非零であることを要求します。本講ではKähler幾何から非零性を得る方法と、曲面のブローアップに伴う基本類の変化を学びます。

## 1. Kähler曲面の向きと標準類

複素次元2の閉連結Kähler多様体 $X$ を考えます。[Kähler構造](../../KAH/KAH1-01/index.md#def-kah1-01-kahler-structure) から閉じた非退化実2形式 $\omega$ が得られ、$\omega^2/2$ が複素向きの体積形式になります。従って $(X,\omega)$ はシンプレクティック4多様体です。

[Kähler標準束](../../KAH/KAH1-12/index.md#def-kah1-12-canonical) は $K_X=\bigwedge^2(T^{1,0}X)^*$ という正則線束です。本講ではその第一Chern類を $\kappa=c_1(K_X)$ と書き、線束自体と区別します。[標準束の符号と第一Chern類](../../KAH/KAH1-12/index.md#cor-kah1-12-canonical-sign) から $\kappa=-c_1(T^{1,0}X)$ です。

複素構造が定める自然な[Spinᶜ構造](../DIFF4D2/index.md#def-diff4d2-spinc-structure)では、$\Lambda^{p,q}$ は型 $(p,q)$ の複素微分形式の束を表し、$\Lambda^{0,0}$ は自明な複素線束です。正・負の[スピノル束](../DIFF4D2/index.md#def-diff4d2-spinor-bundles)は

$$
W^+=\Lambda^{0,0}\oplus\Lambda^{0,2},\qquad
W^-=\Lambda^{0,1}.
$$

$\Lambda^{0,2}=\overline{K_X}$ です。Hermite計量（第1変数を複素線形とする規約）から、$\bar v\mapsto(w\mapsto h(w,v))$ により共役線束 $\overline{K_X}$ は双対線束 $K_X^{-1}$ と滑らかに複素線形同型になります。正スピノル束は二つの線束の直和なので、その[行列式線束](../DIFF4D2/index.md#def-diff4d2-det-line)は

$$
\det W^+=\Lambda^{0,0}\otimes\Lambda^{0,2}
\simeq K_X^{-1}.
$$

その第一Chern類は $-\kappa$、共役Spinᶜ構造では $\kappa$ となります。

Hodge数 $h^{p,q}$ は型 $(p,q)$ の複素調和形式の空間の複素次元です。一方、[実二次コホモロジー全体の符号](../../HOD/HOD1-13/index.md#cor-hod1-13-full-signature) は

$$
b^+=1+2h^{2,0},\qquad b^-=h^{1,1}-1
$$

です。特に正則2形式が1個以上独立に存在すれば $b^+\ge3$ となり、SWのchamber依存性がなくなります。Kähler曲面でも $h^{2,0}=0$ なら $b^+=1$ です。

<a id="thm-diff4d18-canonical-basic"></a>

<!-- formal-statement-start -->
> **定理（Kähler標準類のSW非零性）**  
> 閉連結Kähler曲面 $X$ を複素向きで考え、$b_2^+(X)>1$ とする。複素構造から定まるSpinᶜ構造とその共役構造のSW不変量の絶対値はともに1である。特に $\pm c_1(K_X)$ はSW基本類である。
<!-- formal-statement-end -->

これはTaubesのシンプレクティック4多様体に対する非零性定理の適用です。[Stipsicz, Symplectic 4–manifolds, Stein domains, Seiberg–Witten theory and mapping class groups, Theorem 2.3, p.176](https://msp.org/gtm/2015/19-1/gtm-v19-n1-p07-s.pdf)。符号はホモロジー向きに依存します。$\kappa=0$ の場合に異なる二つの基本類があるという主張ではありません。

Kählerの場合の方程式との接続を説明します。任意の複素線束 $D$ で自然なSpinᶜ構造をねじると $W^+=D\oplus(\Lambda^{0,2}\otimes D)$、行列式線束は $K_X^{-1}\otimes D^2$。従ってスピノルを $(\alpha,\beta)$（$\alpha$ は $D$ の切断、$\beta$ は $D$ 値の $(0,2)$ 形式）、$c_1(D)=a$ とすれば行列式のChern類は

$$
c_1(L)=-\kappa+2a.
$$

ここで $\bar\partial_D$ は $D$ の接続の $(0,1)$ 成分、$\bar\partial_D^*$ はKähler計量と束計量に関する $L^2$ 随伴です。Dirac方程式はKähler計量の自然な接続と $D$ の接続を用いると

$$
\sqrt2(\bar\partial_D\alpha+\bar\partial_D^*\beta)=0
$$

の形になります。曲率方程式とKähler恒等式を合わせて正則切断を持つ枝に還元するのがKählerでの計算の機構です。

自然な構造では $D$ が自明で $\alpha$ を非零定数にできる枝を調べますが、これだけで解の個数や正則性は確定しません。非零性定理は適切な摂動、ゲージ同値、正則性と向きの計数まで含む外部入力です。

## 2. K3曲面の基本類

Kähler K3曲面とは、ここでは単連結で標準束が正則自明な閉連結Kähler曲面をいいます。具体例は滑らかな4次超曲面 $X\subset\mathbb{CP}^3$ です。例えば $\sum_{j=0}^3z_j^4=0$ の偏微分は $4z_j^3$ で共通零点は射影空間に存在しないため滑らかです。超曲面の単連結性はLefschetz超平面定理を入力します。[解析的随伴公式](../../../代数系/CAG/CAG1-11/index.md#thm-cag1-11-analytic-adjunction) に $n=3,d=4$ を代入すると $K_X\simeq\mathcal O_X(4-3-1)=\mathcal O_X$。射影空間のKähler計量の制限は正かつ閉なのでKählerです。

K3の位相データ $b_1=0,b_2=22$ は標準的なK3の位相計算を用います（[Fintushel, A Course on Smooth 4-Manifolds, Lecture 1, §4–5, pp.6–8](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf)）。標準束の自明性とコンパクト連結性から、大域正則2形式は自明化の非零切断の定数倍であり $h^{2,0}=1$。Hodge分解で $h^{0,2}=1$、$h^{1,1}=22-1-1=20$ なので、[実二次コホモロジー全体の符号](../../HOD/HOD1-13/index.md#cor-hod1-13-full-signature) に代入して

$$
b^+=1+2=3,\quad b^-=20-1=19.
$$

[符号数とEuler標数の関係](../../TOP4D/TOP4D1/index.md#prop-top4d1-signature-relations) から $\chi=2-2b_1+b_2=24$、$\sigma=3-19=-16$。$\kappa=0$ なので [SW期待次元公式](../DIFF4D13/index.md#thm-diff4d13-index) は

$$
d(0)=\frac{0-2\cdot24-3(-16)}4=0
$$

を与えます。[Kähler標準類のSW非零性](#thm-diff4d18-canonical-basic) の $b^+>1$ を確認したので $|SW(0)|=1$ です。

<a id="thm-diff4d18-k3-basic"></a>

<!-- formal-statement-start -->
> **定理（K3曲面のSW基本類）**  
> Kähler K3曲面 $X$ を複素向きで考えると、SW基本類の集合は $\{0\}$ であり、零類に対応するSW不変量は絶対値1である。
<!-- formal-statement-end -->

### 証明の見取り図

非零性は上で確認しました。別の基本類が存在すると仮定し、シンプレクティック面積の正値性により排除します。

<!-- proof-start -->
### 証明

$K$ を任意のSW基本類とします。単連結なので整数係数の二次コホモロジーはねじれを持ちません（普遍係数定理で $\operatorname{Ext}(H_1,\mathbb Z)=0$）。Spinᶜ構造の線束によるねじりは第一Chern類をその線束の第一Chern類の2倍だけ変化させるので、この場合は第一Chern類で構造を区別できます。

外部入力として、[Taubesの単純型定理（Fintushel, Lecture 2, §5, p.14）](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf) を用います。この定理は $b^+>1$ の閉シンプレクティック4多様体では非零のSW不変量を与える構造の期待次元が0であることを保証します。従ってK3では点挿入が不要な零次元の不変量について議論すれば、前講で定義した全SW基本類を扱えます。

次にTaubesのSWと正則曲線の対応（[Stipsicz, Theorem 2.4, p.177](https://msp.org/gtm/2015/19-1/gtm-v19-n1-p07-s.pdf)）を用います。基本類 $K$ について、その対応する曲線のPoincaré双対は自然なSpinᶜ構造との差の半分です。この曲面では自然な構造のChern類が0なので、整数類 $a$ に対して $K=2a$ と書けます。曲線の双対類が $a=K/2$ です。非零の類なら、一般的な適合概複素構造 $J$ に関する非空の擬正則曲線の正の重み付き和で表され、そのシンプレクティック面積は正です。従って

$$
K\ne0\quad\Longrightarrow\quad \langle K\smile[\omega],[X]\rangle>0.
$$

ここで擬正則曲線とは、接写像が曲面の複素構造と適合概複素構造 $J$ を保つ曲線です。接ベクトル $v\ne0$ と $Jv$ について $\omega(v,Jv)>0$ なので、非定数の曲線のシンプレクティック面積は正です。各成分 $C_j$ の重み $n_j$ は正整数であり、$K=2\operatorname{PD}(\sum_j n_j[C_j])$ から

$$
\langle K\smile[\omega],[X]\rangle
=2\sum_j n_j\int_{C_j}\omega>0.
$$

共役Spinᶜ構造によるSWの符号関係（[Fintushel, Lecture 2, §4, p.13](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf)）により $-K$ も基本類です。同じ議論で $-K$ の $\omega$ との積も正ですが、

$$
\langle(-K)\smile[\omega],[X]\rangle
=-\langle K\smile[\omega],[X]\rangle<0
$$

となり矛盾します。よって $K=0$。上の計算で零類の不変量は絶対値1でした。Taubesの曲線対応の解析的証明と共役の向き符号の導出は外部入力であり、ここではそれらから基本類の一意性を導きました。
<!-- proof-end -->

### 実現する種数下界

先の4次曲面と超平面 $z_3=0$ の交わり $C$ は滑らかな平面4次曲線です。$\mathbb{CP}^3$ の超平面類を $h$ とすると $A=[C]$ のPoincaré双対は $h|_X$。[複素射影空間のコホモロジー環](../../ATOP/ATOP42/index.md#thm-atop42-complex-projective-ring) で4次超曲面の双対類は $4h$ であり、$\int_{\mathbb{CP}^3} h^3=1$ なので

$$
A^2=\int_X(h|_X)^2=4\int_{\mathbb{CP}^3} h^3=4.
$$

[CAGの平面曲線の種数計算](../../../代数系/CAG/CAG1-12/index.md#prop-cag1-12-plane-genus) で $g(C)=(4-1)(4-2)/2=3$。$A^2>0$ より非ねじれで、[SW種数下界](../DIFF4D17/index.md#prop-diff4d17-genus-bound) は $g\ge1+4/2=3$ を与えます。種数0も取っ手追加で排除できるので、この類の最小種数は3です。

## 3. ブローアップの交叉形式

複素曲面の1点をブローアップする操作を局所的に書きます。原点近傍の $\mathbb C^2$ で

$$
\widetilde{\mathbb C^2}
=\{((z,w),[u:v])\mid zv=wu\}
$$

とし、射影 $\pi((z,w),[u:v])=(z,w)$ を取ります。原点以外では方向 $[u:v]=[z:w]$ が一意で、原点の逆像は $\mathbb{CP}^1$ です。この逆像を例外曲線 $E$ と呼びます。

二つの局所座標を使います。

$$
\begin{aligned}
u\ne0:&\quad z=x,\quad w=xt,\quad t=v/u,\\
v\ne0:&\quad z=ys,\quad w=y,\quad s=u/v.
\end{aligned}
$$

重なりで $s=1/t$、$y=xt$ なので、例外曲線上の法方向は $x,y$ がこの遷移で貼り合わされます。これは tautological line bundle $\mathcal O_{\mathbb{CP}^1}(-1)$（方向 $[u:v]$ の複素直線そのものをファイバーにする束）です。

この線束の双対 $\mathcal O(1)$ は超平面線束であり、$\mathbb{CP}^1$ 上で一次斉次式の切断は単純零点を1個持ちます。従って $\langle c_1(\mathcal O(1)),[E]\rangle=1$。双対を取ると第一Chern類の符号は反転するので、

$$
\langle c_1(\mathcal O(-1)),[E]\rangle=-1.
$$

実向き付き2平面束としてのEuler類は複素線束の第一Chern類です。[幾何的交叉と双対類の評価](../../ATOP/ATOP42/index.md#thm-atop42-geometric-intersection) と前講の法束のEuler数の計算により、$[E]^2=-1$ が従います。

元の球近傍はこの線束の円板束へ置き換わり、向き付き滑らかな多様体として $\widetilde X=X\#\overline{\mathbb{CP}^2}$ となります（[Fintushel, Lecture 2, §5, pp.13–14](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf)）。$e=\operatorname{PD}[E]\in H^2(\widetilde X;\mathbb Z)$ とし、元のコホモロジーの引戻し $\pi^*c$ と区別します。二次コホモロジー類 $c,d$ の積 $c\cdot d$ は $\langle c\smile d,[\widetilde X]\rangle$（平方は $c^2=c\cdot c$）を表します。

<a id="prop-diff4d18-blowup-data"></a>

<!-- formal-statement-start -->
> **命題（一点ブローアップの交叉形式と標準類）**  
> 閉連結複素曲面 $X$ の一点ブローアップ $\pi:\widetilde X\to X$ について、$e=\operatorname{PD}[E]$、$\kappa=c_1(K_X)$、$c\in H^2(X;\mathbb Z)$ とすると二次交叉形式は $Q_{\widetilde X}=Q_X\oplus(-1)$ であり、$\pi^*c\cdot e=0$、$e^2=-1$ が成り立つ。さらに

$$
\chi(\widetilde X)=\chi(X)+1,\qquad
\sigma(\widetilde X)=\sigma(X)-1,\qquad
c_1(K_{\widetilde X})=\pi^*\kappa+e.
$$
<!-- formal-statement-end -->

### 証明の見取り図

連結和で位相量を計算し、正則2形式の引戻しの零点から標準束の差を求めます。

<!-- proof-start -->
### 証明

[連結和の交叉形式とEuler標数の計算](../DIFF4D16/index.md#prop-diff4d16-sum-dimension) を用います。$\overline{\mathbb{CP}^2}$ は $\chi=3,\sigma=-1$、交叉形式 $(-1)$ です。二つの4球を取り除いて境界の3球面で貼り合わせると、Euler標数は各4球の分だけ2減少し、境界のEuler標数は0なので

$$
\chi(\widetilde X)=\chi(X)+3-2=\chi(X)+1.
$$

二次コホモロジーの直和では異なる成分の交叉は零であり、負方向を1個追加するので

$$
\sigma(\widetilde X)=\sigma(X)-1.
$$

特に $b^+$ は変わりません。

標準束を局所座標で計算します。最初のチャートの独立変数は $(x,t)$ です。$z=x,w=xt$ の全微分（ここで $d$ は外微分）を積の法則で計算すると $dz=dx,dw=t\,dx+x\,dt$ です。従って

$$
\pi^*(dz\wedge dw)=dx\wedge(t\,dx+x\,dt)=x\,dx\wedge dt.
$$

第二チャートでは独立変数が $(y,s)$ に変わり、$z=ys,w=y$ の全微分は $dz=s\,dy+y\,ds$、$dw=dy$ です。外積の交代性 $ds\wedge dy=-dy\wedge ds$ を使うと

$$
\pi^*(dz\wedge dw)=(s\,dy+y\,ds)\wedge dy=-y\,dy\wedge ds.
$$

両方で引戻した2形式は例外曲線に沿って1次で零になり、それ以外では射影が局所同型なので零を追加しません。よって線束の射 $\pi^*K_X\to K_{\widetilde X}$ の零因子は $E$ であり、$K_{\widetilde X}\simeq\pi^*K_X\otimes\mathcal O(E)$。第一Chern類を取ると結論が得られます。符号が $+e$ なのは零点が1次であり極ではないからです。
<!-- proof-end -->

## 4. SWブローアップ公式

期待次元が0となる基本類だけが存在するとき、一般の挿入を使わずに非零性を一覧できます。ここで $d(K)$ は第一Chern類が $K$ となるSpinᶜ構造の実指数であり、[SW期待次元公式](../DIFF4D13/index.md#thm-diff4d13-index)によって $K$ と4多様体の位相量から計算できます。

<a id="def-diff4d18-simple-type"></a>

<!-- formal-statement-start -->
> **定義（SW単純型）**  
> 閉連結向き付き滑らかな4多様体 $X$ が $b^+>1$ を満たすとする。すべてのSW基本類 $K$ について

$$
d(K)=\frac{K^2-2\chi(X)-3\sigma(X)}4=0
$$

> となるとき、$X$ はSW単純型であるという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d18-simple-type -->
**定義の確認**。Kähler K3曲面では [K3曲面のSW基本類](#thm-diff4d18-k3-basic) により基本類は $K=0$ のみであり、$\chi=24,\sigma=-16$ なので $d(0)=(0-48+48)/4=0$。全基本類で条件を確認できたためSW単純型です。一つの基本類で期待次元0を確認するだけでは一般にSW単純型とは言えません。
<!-- definition-example-end -->

<a id="thm-diff4d18-blowup"></a>

<!-- formal-statement-start -->
> **定理（単純型のSWブローアップ公式）**  
> $X$ を閉連結単連結向き付き滑らかな4多様体、$b_2^+(X)>1$、SW単純型とする。$\widetilde X=X\#\overline{\mathbb{CP}^2}$、$e$ を平方 $-1$ の例外曲線のPoincaré双対とする。$\widetilde X$ はSW単純型で、その基本類はちょうど

$$
\{\pi^*K+e,\ \pi^*K-e: K\text{ は }X\text{ のSW基本類}\}
$$

> である。対応するホモロジー向きを選べば $SW_{\widetilde X}(\pi^*K\pm e)=SW_X(K)$ であり、少なくとも絶対値は等しい。ここで $\pi:\widetilde X\to X$ は例外球面を一点に縮める写像であり、$\pi^*$ はその引戻し、すなわち元のコホモロジー直和成分への包含を表す。
<!-- formal-statement-end -->

これは外部の貼り合わせ定理です。[Fintushel, A Course on Smooth 4-Manifolds, Lecture 2, §5, pp.13–14](https://www.dm.ufscar.br/profs/ebt/history/2010/files/Fintushel.pdf)。単連結性によって第一Chern類とSpinᶜ構造の対応にねじれの曖昧さがありません。

指数側の機構を計算します。新しい候補 $K_m=\pi^*K+m e$ は、[Spinᶜ構造の整数持ち上げ条件](../DIFF4D2/index.md#thm-diff4d2-lift-obstruction) とWuの公式による特性条件 $\langle K_m,[E]\rangle=-m\equiv -1\pmod2$ により $m$ が奇数です。直交性から $K_m^2=K^2-m^2$、[一点ブローアップの交叉形式と標準類](#prop-diff4d18-blowup-data) の位相量を使うと

$$
\begin{aligned}
4d(K_m)&=K^2-m^2-2(\chi+1)-3(\sigma-1)\\
&=4d(K)+1-m^2.
\end{aligned}
$$

元の $K$ が基本類でSW単純型なら $d(K)=0$。$m=\pm1$ では新しい期待次元も0、$|m|\ge3$ なら $d(K_m)\le-2$ で正則な解は存在しません。ただしこの計算だけでは元の非基本類から新しい基本類が生じないことや $\pm1$ の非零性は証明できません。そこがブローアップ公式の解析的内容です。例外方向の2通りの延長が解の計数を保つという貼り合わせの主張を使います。

K3を1回ブローアップすると $\chi=25,\sigma=-17,b^+=3,b^-=20$。基本類は $e,-e$ の二つで、両方とも $K^2=-1$。期待次元を直接計算すると

$$
d=\frac{-1-50+51}{4}=0.
$$

標準類は $0+e=e$ です。例外曲線への評価は $e([E])=e^2=-1$。反対の基本類では $(-e)([E])=1$ です。$E$ は種数0かつ自己交叉 $-1$ なので [SW随伴不等式](../DIFF4D17/index.md#thm-diff4d17-adjunction) の適用外です。

二回ブローアップすると、互いに直交する平方 $-1$ の類 $e_1,e_2$ を使い、基本類は $\pm e_1\pm e_2$ の4つとなります。元の $K=0$ と各例外方向の符号は独立です。これらの平方はいずれも $-2$、$\chi=26,\sigma=-18$ から $d=(-2-52+54)/4=0$。同じ操作を繰り返してもSW単純型が保存されることは、定理の各回の適用条件を満たすためです。

## 5. 演習と詳細解答

<a id="ex-diff4d18-a1"></a>

### DIFF4D18-A1 Hodge数と正の慣性指数
- Level: A

閉連結Kähler曲面で $h^{2,0}=2,h^{1,1}=11$ とする。$b^+,b^-$、$\sigma$ を求めよ。

<!-- solution-start -->
**詳細解答**。[実二次コホモロジー全体の符号](../../HOD/HOD1-13/index.md#cor-hod1-13-full-signature) より $b^+=1+2\cdot2=5$、$b^-=11-1=10$。$\sigma=5-10=-5$。$b^+>1$ も満たします。
<!-- solution-end -->

<a id="ex-diff4d18-a2"></a>

### DIFF4D18-A2 標準束の符号
- Level: A

$\kappa=c_1(K_X)$、$a=c_1(D)$ とするとき、自然なSpinᶜ構造を $D$ でねじった構造の行列式第一Chern類を求めよ。

<!-- solution-start -->
**詳細解答**。正スピノル束は複素階数2で、$D$ でねじると行列式には $D^{\otimes2}$ が掛かります。元の行列式は $K_X^{-1}$ なので $c_1(L)=-\kappa+2a$。$D$ 自明なら $-\kappa$ です。
<!-- solution-end -->

<a id="ex-diff4d18-a3"></a>

### DIFF4D18-A3 例外曲線の評価
- Level: A

K3の一点ブローアップの基本類 $+e,-e$ を例外曲線に評価せよ。

<!-- solution-start -->
**詳細解答**。[一点ブローアップの交叉形式と標準類](#prop-diff4d18-blowup-data) より $e^2=-1$。$e=\operatorname{PD}[E]$ なので $\langle e,[E]\rangle=e^2=-1$、$\langle-e,[E]\rangle=1$。
<!-- solution-end -->

<a id="ex-diff4d18-a4"></a>

### DIFF4D18-A4 K3の期待次元
- Level: A

K3で $c_1(L)=0,\chi=24,\sigma=-16$ とする。期待次元を求め、これだけで基本類か判定できるか答えよ。

<!-- solution-start -->
**詳細解答**。[SW期待次元公式](../DIFF4D13/index.md#thm-diff4d13-index) に代入して $(0-48+48)/4=0$。期待次元0は非零性の証明ではありません。[Kähler標準類のSW非零性](#thm-diff4d18-canonical-basic) を使うとK3では実際に絶対値1になります。
<!-- solution-end -->

<a id="ex-diff4d18-b1"></a>

### DIFF4D18-B1 例外方向の奇数係数
- Level: B

K3を一点ブローアップした曲面で $K_m=me$、$m=1,3,5$ の期待次元を求めよ。

<!-- solution-start -->
**詳細解答**。平方は $-m^2$、$\chi=25,\sigma=-17$。 [SW期待次元公式](../DIFF4D13/index.md#thm-diff4d13-index) は $d=(1-m^2)/4$ を与えます。$m=1,3,5$ で順に $0,-2,-6$。後二者は負次元なのでSW値は零。最初の非零性は [単純型のSWブローアップ公式](#thm-diff4d18-blowup) で確認します。
<!-- solution-end -->

<a id="ex-diff4d18-b2"></a>

### DIFF4D18-B2 超平面切断の種数
- Level: B

滑らかな4次曲面 $X\subset\mathbb{CP}^3$ と滑らかな超平面切断 $C$ を考える。$C$ の自己交叉、種数、最小種数を求めよ。

<!-- solution-start -->
**詳細解答**。超平面類 $h$ について $[C]$ の双対は $h|_X$ です。超平面切断は横断的な零点集合であり、[幾何的交叉と双対類の評価](../../ATOP/ATOP42/index.md#thm-atop42-geometric-intersection)によってこの双対類の積が自己交叉を計算します。$[X]$ の双対が $4h$ なので

$$
[C]^2=\int_X h^2=4\int_{\mathbb{CP}^3}h^3=4.
$$

[平面曲線の種数](../../../代数系/CAG/CAG1-12/index.md#prop-cag1-12-plane-genus) により $g=(4-1)(4-2)/2=3$。

$X$ は単連結（Lefschetz超平面定理）で、[解析的随伴公式](../../../代数系/CAG/CAG1-11/index.md#thm-cag1-11-analytic-adjunction) に $n=3,d=4$ を代入すると標準束が自明なKähler曲面です。従ってK3であり、[K3曲面のSW基本類](#thm-diff4d18-k3-basic)により $K=0$ が基本類です。第2節の計算から $b^+=3$ です。$A^2=4>0$ なので非ねじれであり、[SW種数下界](../DIFF4D17/index.md#prop-diff4d17-genus-bound) から正種数代表は $g\ge3$ です。

種数0も取っ手追加で排除されます。$C$ 自身が種数3なので最小種数は3です。
<!-- solution-end -->

<a id="ex-diff4d18-b3"></a>

### DIFF4D18-B3 三回ブローアップ
- Level: B

K3の三回ブローアップの基本類の数と平方、$\chi,\sigma$、期待次元を求めよ。

<!-- solution-start -->
**詳細解答**。[単純型のSWブローアップ公式](#thm-diff4d18-blowup) をSW単純型が保存されるので3回適用し、各符号が独立な $\epsilon_1e_1+\epsilon_2e_2+\epsilon_3e_3$ を得ます。直和成分が独立なので全 $2^3=8$ 個は異なり、平方は $-1-1-1=-3$。位相量は $\chi=24+3=27,\sigma=-16-3=-19$。期待次元は $(-3-54+57)/4=0$ です。
<!-- solution-end -->

<a id="ex-diff4d18-c1"></a>

### DIFF4D18-C1 曲面上の点をブローアップする
- Level: C

滑らかな4次超曲面であるK3曲面上の滑らかな超平面切断 $C$ の1点をブローアップする。元の曲面の類を $A=[C]$ とする。新しい曲面 $\widetilde C$ の類を $A'=A-[E]$ と書く（ここで右辺の $A$ は元のホモロジー直和成分への包含であり、コホモロジーの引戻し $\pi^*$ ではない）。自己交叉、$\pm e$ での評価、種数下界と最小種数を求めよ。

<!-- solution-start -->
**詳細解答**。$A^2=4$、元の成分と例外成分は直交するので

$$
(A')^2=4-1=3,\qquad e(A')=0-e([E])=1.
$$

従って $(-e)(A')=-1$ です。[単純型のSWブローアップ公式](#thm-diff4d18-blowup) で両類は基本類、$b^+=3$ は不変で $A'$ は非ねじれ（平方3）です。

[SW随伴不等式](../DIFF4D17/index.md#thm-diff4d17-adjunction) より

$$
2g-2\ge3+1=4,\qquad g\ge3.
$$

種数0も取っ手追加で排除されます。局所座標で $C$ を $w=0$ と選ぶと、ブローアップの最初のチャートで厳密変換は $t=0$ です。写像 $x\mapsto(z=x,w=0)$ により曲面の局所円板と同型です。

従って $\widetilde C$ は $C$ と微分同相で種数3。実現と下界が一致して最小種数は3です。
<!-- solution-end -->

## 6. 次の問い

基本類は単なる交叉形式の数値ではなく、非零のモジュライ空間計数によって決まります。次は同じ位相的交叉形式を持ちながらSW不変量が異なる滑らかな多様体を比較します。
