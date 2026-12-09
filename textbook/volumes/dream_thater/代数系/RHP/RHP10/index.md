# RHP10 Weil表現とtheta核の整数構造

## 1. 複素側の変換則から整数側の問題へ

[RHP9の局所消失とジェット付値](../RHP9/index.md#thm-rhp9-local-vanishing) は、適切な指数部をもつ級数に対して、方向制限が微分値の付値を改善することを示した。では、保型形式を持ち上げる核がなぜそのような級数になるのか。今回は複素側での核の構成、局所での測度、そして $p$ 進整数構造を結ぶ。複素数としての等式、代数的係数を持つこと、整数環への所属は別々の条件である。

[実Weil表現の構成](../../AFR/AFR19/index.md#thm-afr19-real-weil) では平行移動と変調を組み合わせた作用を使った。今回は正則関数の模型でその作用を記述する。[大域theta核](../../AFR/AFR20/index.md#def-afr20-global-theta-kernel) は大域試験関数の和から作られるが、ここで扱う再構成稿ではCM楕円曲線の冪の上の正則theta関数を使う。両者の同定と位相の選択には注意する。

## 2. 正則関数上の平行移動と位相

$V=\mathbb C^d$ とし、$H$ は第一変数で複素線形、第二変数で共役線形、かつ $H(w,z)=\overline{H(z,w)}$ を満たすHermitian形式とする。正定値とは非零の $z$ に対して $H(z,z)>0$ となることである。例えば

$$
H(z,w)=\sum_{j=1}^d z_j\bar w_j
$$

であり、棒は複素共役を表す。

[CM数体上のHermitian空間](../RHP7/index.md#def-rhp7-cm-hermitian) では第二変数を線形とした。正定値の複素埋め込みで得る形式を $h_{\mathbb C}$ と書けば、この講の規約は $H(z,w)=h_{\mathbb C}(w,z)$ に対応する。

虚部 $E_H=\operatorname{Im}H$ は実双線形であり、Hermitian形式の共役対称性から

$$
E_H(w,z)=-E_H(z,w),\qquad E_H(z,z)=0
$$

となる交代形式である。$E_H(z,w)=0$ が全ての $w$ について成立すると仮定する。特に $w=iz$ に対して

$$
H(z,iz)=-iH(z,z),\qquad E_H(z,iz)=-H(z,z)=0
$$

となる。正定値性から $z=0$ である。これは [双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form) の実双線形形式への適用である。

ここでは $V$ 全体で正則な関数（各点の近傍で収束する複素多変数冪級数をもつ関数）を扱う。単純な平行移動に指数因子を掛けると、合成が交代形式に支配される。Fock模型とはここでは正則関数を使う作用の模型を指す。$z$ は関数の変数、$x$ は固定した移動量であり、$U_xU_yG$ は先に $U_y$、次に $U_x$ を作用させる。

<a id="def-rhp10-fock-translation"></a>

<!-- formal-statement-start -->
> **定義（Fock模型のHeisenberg移動）**
> 正定値Hermitian空間 $(V,H)$ 上の全域正則関数 $G$ と $x\in V$ に対し、作用素 $U_x$ を

$$
(U_xG)(z)=G(z+x)\exp(-\pi H(z,x)-\pi H(x,x)/2)
$$

> とする。ここで $H$ は第一変数を線形とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp10-fock-translation -->
**定義の確認**。 $V=\mathbb C$、$H(z,w)=z\bar w$、$G=1$、$x=i$ なら $U_iG(z)=\exp(\pi iz-\pi/2)$ である。$H(z,i)=-iz$ は $z$ の一次式なので指数関数は全域正則である。$x=0$ では元の関数に戻る。一般にも固定した $x$ に対し $H(z,x)$ は複素線形なので正則性を保つ。
<!-- definition-example-end -->

<a id="prop-rhp10-fock-product"></a>

<!-- formal-statement-start -->
> **命題（Fock移動の積と交換因子）**
> [Fock移動](#def-rhp10-fock-translation) と $E_H=\operatorname{Im}H$ について任意の $x,y\in V$ で

$$
U_xU_y=e^{-\pi iE_H(x,y)}U_{x+y},\qquad
U_xU_y=e^{-2\pi iE_H(x,y)}U_yU_x
$$

> が成立し、$U_x^{-1}=U_{-x}$ である。
<!-- formal-statement-end -->

### 証明の見取り図

二回の移動を展開し、合計の移動と比較する。実部は二次項に吸収され、虚部のみが残る。

<!-- proof-start -->
### 証明

合成を関数に適用すると

$$
(U_xU_yG)(z)=G(z+x+y)e^{-\pi H(z,x+y)}
 e^{-\pi H(x,x)/2-\pi H(y,y)/2-\pi H(x,y)}.
$$

一方 $H(x+y,x+y)=H(x,x)+H(y,y)+2\operatorname{Re}H(x,y)$ である。したがって $U_{x+y}$ との指数の差は

$$
-\pi H(x,y)+\pi\operatorname{Re}H(x,y)=-\pi i E_H(x,y).
$$

$x,y$ を交換すると虚部の符号が変わるから交換因子が得られる。$y=-x$ なら $E_H(x,-x)=0$ かつ $U_0$ は恒等作用である。
<!-- proof-end -->

例えば $x=1$、$y=i/2$ なら $E_H(x,y)=-1/2$ なので交換因子は $-1$ となる。位相を無視して加法群の通常の表現とみなすことはできない。この現象は [Weyl作用の積公式](../../AFR/AFR19/index.md#prop-afr19-weyl-product) の正則関数版である。一般のWeil表現の構成は既習の実模型と区別し、以下ではこの積公式を直接使う。

## 3. 格子上の位相を打ち消す

$V$ の実次元を $2d$ とし、その実基底の整数係数結合全体を格子 $\Lambda$ とする。交代形式 $E_H$ に関する格子の双対は $E_H(x,\Lambda)\subset\mathbb Z$ となる $x$ 全体である。これは [Hermitian格子とその双対](../RHP7/index.md#def-rhp7-integral-dual) のように $h$ の値が数体の整数環に入ることを要求する双対とは異なる。

$E_H$ の双対条件は実基底の各格子生成元に対して確認すれば十分である。実際、基底を $b_1,\ldots,b_{2d}$ とすれば、格子元 $\lambda$ は整数 $m_j$ を用いて

$$
\lambda=\sum_j m_j b_j,\qquad E_H(x,\lambda)=\sum_j m_j E_H(x,b_j)
$$

と書ける。自己双対なら $E_H(\Lambda,\Lambda)\subset\mathbb Z$ となるので、交換因子は1になる。しかし積の因子には符号が残る。これを補正する関数を導入する。

<a id="def-rhp10-semicharacter"></a>

<!-- formal-statement-start -->
> **定義（格子の半指標とtheta関数空間）**
> 正定値Hermitian空間 $(V,H)$ の格子 $\Lambda$ が $E_H=\operatorname{Im}H$ に関して自己双対とする。半指標とは写像 $\alpha:\Lambda\to\{1,-1\}$ で

$$
\alpha(x+y)=\alpha(x)\alpha(y)e^{\pi iE_H(x,y)}
$$

> を満たすものをいう。このときtheta関数空間を

$$
\Theta(\Lambda,\alpha)=\{G:V\to\mathbb C\text{ 全域正則}:
                  \alpha(x)U_xG=G\ (x\in\Lambda)\}
$$

> とする。$U_x$ は [Fock移動](#def-rhp10-fock-translation) である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp10-semicharacter -->
**定義の確認**。 $V=\mathbb C$、$H(z,w)=z\bar w$、$\Lambda=\mathbb Z+i\mathbb Z$ とする。$x=a+ib$ に対し $E_H(x,1)=b$、$E_H(x,i)=-a$ なので双対は $\Lambda$ 自身である。$m,n\in\mathbb Z$ に対し $\alpha(m+in)=(-1)^{mn}$ と取る。二元 $m+in,m'+in'$ について

$$
(m+m')(n+n')-mn-m'n'=mn'+m'n
\equiv nm'-mn'\pmod2.
$$

実際、$(m+in)(m'-in')=mm'+nn'+i(nm'-mn')$ なので右端は $E_H(m+in,m'+in')$ に等しい。指数が法2で等しいため半指標の条件を満たす。

非零のtheta関数も作れる。

$$
G(z)=e^{\pi z^2/2}\sum_{k\in\mathbb Z}e^{-\pi k^2+2\pi ikz}.
$$

$|\operatorname{Im}z|\le B$ では各項の絶対値が $e^{-\pi k^2+2\pi |k|B}$ 以下で、$|k|\ge4B$ なら $e^{-\pi k^2/2}$ 以下となる。従って和はコンパクト集合上で一様絶対収束し、全域正則である。$G(0)>0$ なので零関数ではない。整数周波数より $G(z+1)=e^{\pi z+\pi/2}G(z)$。また $-\pi k^2-2\pi k=-\pi(k+1)^2+\pi$ とし、和の添字を $l=k+1$ に置き換えると
$$
\begin{aligned}
G(z+i)
&=e^{\pi(z+i)^2/2}\sum_{l\in\mathbb Z}e^{-\pi l^2+\pi+2\pi i(l-1)z}\\
&=e^{\pi iz-\pi/2+\pi-2\pi iz}
   e^{\pi z^2/2}\sum_{l\in\mathbb Z}e^{-\pi l^2+2\pi ilz}.
\end{aligned}
$$
従って

$$
G(z+i)=e^{-\pi iz+\pi/2}G(z).
$$

よって $U_1G=U_iG=G$。格子上で $A_x=\alpha(x)U_x$ と置く。[Fock移動の積と交換因子](#prop-rhp10-fock-product) を適用すると、

$$
A_xA_y=\alpha(x)\alpha(y)e^{-\pi iE_H(x,y)}U_{x+y}
=\alpha(x+y)U_{x+y}=A_{x+y}.
$$

ここで $E_H(x,y)$ は整数なので二つの符号 $e^{\pm\pi iE_H(x,y)}$ は等しい。したがって基底の二つの条件で全格子の条件が従う。
<!-- definition-example-end -->

固定稿で定める許容格子について $\Theta$ が一次元であること（W1）は深い外部入力である。上の例は非零元を具体的に作るが、一般の一次元性の証明ではない。

## 4. 格子の間を移る有限和

二つの格子が共通部分を有限指数で含むとき、互いに可換な格子作用を平均して新しい変換則へ移す。指数 $[\Lambda:L]$ は商加法群 $\Lambda/L$ の元の個数である。平均に入る因子を変えると同じ複素直線を得ても、整数性の結果は変わる。

<a id="def-rhp10-lattice-intertwiner"></a>

<!-- formal-statement-start -->
> **定義（格子間theta移送）**
> 二つの自己双対格子 $\Lambda_1,\Lambda_2$ と半指標 $\alpha_1,\alpha_2$ を取り、$L=\Lambda_1\cap\Lambda_2$ が双方で有限指数、半指標の制限が $L$ 上で一致するとする。$n=[\Lambda_2:L]$ とし、

$$
I_{12}G=n^{-1/2}\sum_{y\in\Lambda_2/L}\alpha_2(y)U_yG
$$

> を $G\in\Theta(\Lambda_1,\alpha_1)$ の格子間theta移送とする。平方根は正の実数を取る。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp10-lattice-intertwiner -->
**定義の確認**。 前節の $\Lambda_1$ に対し $\Lambda_2=2\mathbb Z+(i/2)\mathbb Z$ とする。$E_H(a+ib,2)=2b$、$E_H(a+ib,i/2)=-a/2$ より双対条件は $a\in2\mathbb Z,\ b\in(1/2)\mathbb Z$ で、自己双対である。$\alpha_2(2m+in/2)=(-1)^{mn}$ とする。二元 $2m+in/2,2m'+in'/2$ の $E_H$ は $(n/2)2m'-(2m)n'/2=nm'-mn'$ である。指数差 $mn'+m'n$ と法2で一致するので [半指標](#def-rhp10-semicharacter) の法則を満たす。共通部分は $L=2\mathbb Z+i\mathbb Z$、$2m+in$ に対する両半指標はそれぞれ $(-1)^{2mn}$ と $(-1)^{2mn}$ であり、ここで1となり一致する。指数は双方とも2である。従って

$$
I_{12}G=2^{-1/2}(G+U_{i/2}G).
$$

$G$ を前節の関数とすると $G(0)>0$ であり、$G(i/2)=e^{-\pi/8}\sum_k e^{-\pi k^2-\pi k}>0$ でもある。$U_{i/2}G(0)=e^{-\pi/8}G(i/2)>0$。よって移送は非零である。
<!-- definition-example-end -->

<a id="thm-rhp10-intertwiner-covariance"></a>

<!-- formal-statement-start -->
> **定理（格子間移送の代表元独立性と共変性）**
> [格子間theta移送](#def-rhp10-lattice-intertwiner) の仮定の下で $I_{12}$ は商の代表元に依存せず、$\Theta(\Lambda_2,\alpha_2)$ に値を取る。また $H$ を保つ複素線形可逆写像 $R$ により格子・半指標も移すと、移送は $G\mapsto G\circ R^{-1}$ と可換である。
<!-- formal-statement-end -->

### 証明の見取り図

半指標付き作用が格子上で本当の加法群作用になるため、商の有限和は代表元の変更と平行移動を吸収する。

<!-- proof-start -->
### 証明

$A_y=\alpha_2(y)U_y$ とすると [積公式](#prop-rhp10-fock-product) と [半指標の条件](#def-rhp10-semicharacter) より $A_yA_t=A_{y+t}$。$\lambda\in L$ では $\alpha_2(\lambda)=\alpha_1(\lambda)$ だから $A_\lambda G=G$。従って $A_{y+\lambda}G=A_yG$ となる。和は有限なので全域正則であり、任意の $t\in\Lambda_2$ について

$$
A_t I_{12}G=n^{-1/2}\sum_{y\in\Lambda_2/L}A_{t+y}G
=I_{12}G.
$$

最後の等号は商の置換による。よって目標のtheta条件を満たす。

次に $R$ による移送先の半指標を $\alpha'_i(Rx)=\alpha_i(x)$ とする（添字 $i=1,2$）。$R$ は $E_H$ も保つので $E_H(Rx,R\Lambda_i)\subset\mathbb Z$ と $E_H(x,\Lambda_i)\subset\mathbb Z$ は同値であり、移した格子も自己双対である。半指標の法則も保たれる。共通部分は $RL$ で、そこへの制限も一致する。$H(Rx,Ry)=H(x,y)$ から

$$
U_{Rx}(G\circ R^{-1})(z)
=G(R^{-1}z+x)e^{-\pi H(R^{-1}z,x)-\pi H(x,x)/2}
=(U_xG)(R^{-1}z).
$$

$R$ は $\Lambda_2/L$ と $R\Lambda_2/RL$ の全単射を与えるので指数は変わらない。各項にこの等式を適用すると $I_{R\Lambda_1,R\Lambda_2}(G\circ R^{-1})=(I_{12}G)\circ R^{-1}$ が従う。ここで移した半指標を暗黙に含めた。
<!-- proof-end -->

固定稿 §7 はこの移送を使い、基準のtheta直線から格子対に応じた基底ベクトルを作る。さらにW3と呼ぶWeilの定数公式、移送の合成の規格化、行列式指標による位相補正を使う。上の共変性だけからそれらの定数が単元になるとは結論しない。

例えば $N\subset E^r,N'\subset E^{r'}$ をCM数体 $E$ 上の自己双対格子とする。$\operatorname{Hom}(N,N')$ は整数環線形写像 $N\to N'$ の加群である。これを $E$ に拡張し、$E^r,E^{r'}$ の基底を選ぶと $r'\times r$ 行列で表せる。複素埋め込み $\tau$ ごとにその複素行列空間を考える。$R(z)_\tau=\tau(\gamma')z_\tau\tau(\gamma)^{-1}$ とすれば、両行列がユニタリ（$Q^*Q=QQ^*=I$、$*$ は共役転置）である場合、$R$ は $\sum_\tau\operatorname{tr}(z_\tau w_\tau^*)$ を保つ。$\operatorname{tr}$ は正方行列の対角成分の和である。各埋め込みで $P=\tau(\gamma')$、$Q=\tau(\gamma)$、$z=z_\tau$、$w=w_\tau$ と略記すると
$$
(PzQ^{-1})(PwQ^{-1})^*
=PzQ^{-1}(Q^{-1})^*w^*P^*
=Pzw^*P^{-1}.
$$
跡の巡回性から $\operatorname{tr}(Pzw^*P^{-1})=\operatorname{tr}(zw^*)$ となる。固定稿ではさらに分数イデアルを掛けた格子を取り、異なる埋め込みの寄与を足して自己双対性を得ている。その算術的な仮定はここでの抽象格子条件に対応する。

## 5. 測度を変えるとFourier変換の整数性が変わる

[球のFourier変換](../../AFR/AFR9/index.md#thm-afr9-ball-transform) では加法指標を自明にする周波数の範囲と測度因子が現れた。加法指標とは加法群から複素単位円への連続準同型で、$\psi(x+y)=\psi(x)\psi(y)$ を満たす。

最小の例として $\mathbb Q_p$ 上の加法指標 $\psi$ を、$\mathbb Z_p$ 上で1だが $p^{-1}\mathbb Z_p$ 上では恒等的に1でないものとする。[p進加法Haar測度の規格化](../../AFR/AFR9/index.md#prop-afr9-local-measure) で構成した平行移動不変な測度を使う。これを $dx$ と書き、$\operatorname{vol}(\mathbb Z_p)=1$ と規格化する。

$\mathbf 1_L$ は集合 $L$ の指示関数である。Fourier変換の帽子は

$$
\widehat f(y)=\int f(x)\psi(-xy)\,dx
$$

を表す。積分変数は $x$、周波数 $y$ は固定する。AFR9では正符号の指標を使ったが、ここでは負符号を選ぶ。原点中心の球の双対は符号反転で不変なので変換結果は同じである。

<a id="thm-rhp10-local-fourier"></a>

<!-- formal-statement-start -->
> **定理（局所格子のFourier変換と測度因子）**
> $\psi$ を $\mathbb Q_p$ 上の連続加法指標で、$\mathbb Z_p$ 上で自明、$p^{-1}\mathbb Z_p$ 上で非自明なものとする。$dx$ は $\operatorname{vol}(\mathbb Z_p)=1$ のHaar測度とする。整数 $a$ に対し $L=p^a\mathbb Z_p$ とする。Fourier変換の符号を負とすると

$$
\widehat{\mathbf1_L}(y)
=\int_L\psi(-xy)\,dx
=p^{-a}\mathbf1_{p^{-a}\mathbb Z_p}(y).
$$

> 測度を正定数 $c$ 倍すれば右辺も $c$ 倍となる。
<!-- formal-statement-end -->

### 証明の見取り図

指標が格子上で自明な場合だけ積分が残る。非自明なら平行移動して同じ積分に1でない位相を掛ける。

<!-- proof-start -->
### 証明

指数 $[\mathbb Z_p:p\mathbb Z_p]=p$ の各剰余類が同じ測度を持つため $\operatorname{vol}(p\mathbb Z_p)=p^{-1}$ である。これを $p^a\mathbb Z_p$ と $p^{a+1}\mathbb Z_p$ の間で繰り返せば負の $a$ も含めて体積は $p^{-a}$ となる。

$y\in p^{-a}\mathbb Z_p$ なら $xy\in\mathbb Z_p$ で被積分関数は1となる。そうでなければ $yL=p^{-b}\mathbb Z_p$ となる正整数 $b$ が存在し、$p^{-1}\mathbb Z_p\subset yL$ なので $\psi(-ty)\ne1$ となる $t\in L$ がある。$J=\int_L\psi(-xy)\,dx$ と置いて $x$ を $x+t$ へ変えると

$$
J=\psi(-ty)J.
$$

従って $J=0$。積分はコンパクトな $L$ 上の有界関数の積分なので全て有限である。測度を $c$ 倍したときの式は積分の線形性から従う。
<!-- proof-end -->

$p=3,a=1$ なら $\widehat{\mathbf1_{3\mathbb Z_3}}$ の値は $1/3$ または0であり、もとの関数の値は整数でもFourier変換はそうならない。さらに二回変換すると $p^{-a}p^a\mathbf1_L=\mathbf1_L$ で、自己双対規格化が効いている。

低ランクのPoisson計算として、実変数のGauss関数 $f_t(x)=e^{-\pi tx^2}$ ($t>0$) を使う。[有理基本変換に対するtheta和の不変性](../../AFR/AFR19/index.md#thm-afr19-rational-invariance) と [複素theta級数の基本変換](../../AFR/AFR19/index.md#thm-afr19-theta) の背景にある計算を格子 $b\mathbb Z$ ($b>0$) に対して行う。

実数上では通常のLebesgue測度で $\widehat f(y)=\int_{\mathbb R}f(x)e^{-2\pi ixy}\,dx$ とする。[Gauss関数のFourier変換](../../../解析系/FOU/FOU3/index.md#lem-fou3-gaussian-transform) に $a=\pi t$、角周波数 $\xi=2\pi y$ を代入すると

$$
\widehat f_t(y)=t^{-1/2}e^{-\pi y^2/t}.
$$

$g(x)=f_t(bx)$ は $tb^2>0$ のGauss関数なので [theta変換](../../../解析系/CA/CA12/index.md#thm-ca12-theta-transformation) の証明で示したGauss関数の場合のPoisson和公式を適用できる。積分で $u=bx$ と置くと $dx=du/b$（$b>0$、積分範囲は全実数のまま）であり、

$$
\widehat g(y)=\frac1b\int_{\mathbb R}f_t(u)e^{-2\pi iuy/b}\,du
=b^{-1}\widehat f_t(y/b).
$$

したがって

$$
\sum_{k\in\mathbb Z} e^{-\pi tb^2k^2}
=\frac1{b\sqrt t}\sum_{l\in\mathbb Z}e^{-\pi l^2/(tb^2)}.
$$

両級数はGauss減衰により絶対収束する。$b=2,t=1$ なら右辺の因子は $1/2$ である。格子の双対は $(1/b)\mathbb Z$ であるが、双対への置換だけでなく共体積 $b$ の逆数も必要になる。共体積とは基本領域の測度であり、この場合は区間 $[0,b)$ の長さである。

## 6. 複素theta関数から局所の核へ

ここまでは複素関数としての変換則である。係数の代数性を確かめ、数体から $p$ 進体への埋め込みを選んで初めて係数の付値を測れる。再構成稿 §7 の核は、二つの補助格子 $M^A,M^B$ を用い、共通部分 $M^A\cap M^B$ に関して周期的な係数関数 $\Xi$ による有限和である。

$$
\theta[\Xi]=\sum_{x\in M^A/(M^A\cap M^B)}\Xi(x)\theta[c,x].
$$

具体的に $A,B$ を $M^A,M^B$ の複素側の像とし、$\Lambda$ を基準の格子、$e\in\Theta(\Lambda,\alpha)$ をその基底ベクトルとする。三つの格子は同じ正定値Hermitian空間内の自己双対格子で、対ごとの共通部分が双方で有限指数を持ち、半指標は各対の共通部分で一致すると仮定する。$\alpha$ はこれらの半指標を所属する格子に応じて表す記号である。固定稿の規格化では

$$
G_c=\frac{\sum_{y\in B/(\Lambda\cap B)}\alpha(y)U_ye}
{[\Lambda\cap A:\Lambda\cap A\cap B]}.
$$

分子は [格子間移送](#def-rhp10-lattice-intertwiner) の分子であり、分母は有限指数で非零なので、[格子間移送の代表元独立性と共変性](#thm-rhp10-intertwiner-covariance) より $G_c\in\Theta(B,\alpha)$ となる。

$x$ を複素側の像と同一視して $\theta[c,x]=\alpha(x)U_{-x}G_c$ とする。$A_z=\alpha(z)U_z$ を格子 $A$ 上の作用とする。$m\in A\cap B$ なら $A_{-m}=\alpha(-m)U_{-m}$ が $G_c$ を固定する。

[半指標の条件](#def-rhp10-semicharacter) にまず $x=y=0$ を入れると $\alpha(0)=1$ となる。次に $x,-x$ を入れると、交代形式の値が零なので

$$
\alpha(x)\alpha(-x)=1,\qquad \alpha(-x)=\alpha(x)
$$

を得る。[積公式](#prop-rhp10-fock-product) と半指標の法則で $A_{-(x+m)}=A_{-x}A_{-m}$ だから、

$$
\theta[c,x+m]=A_{-x}A_{-m}G_c=A_{-x}G_c=\theta[c,x].
$$

従って周期的な係数 $\Xi$ と組み合わせた和は代表元に依存しない。分母は正の整数だが $p$ の倍数になり得るため、規格化後の付値は分子の整数性だけでは決まらない。§7 の式 datumkernel と stepkernel では、後者のTaylorジェットを取り、指標・枠・行列式因子を掛けて写像の成分を作る。有限和であることは収束を保証するが、規格化後の係数の整数性を保証しない。

局所側で、[p進付値](../../ANF/ANF9/index.md#def-anf9-p-adic-valuation) を $v(p)=1$ とする。付値環を $\mathcal O=\{a:v(a)\ge0\}$ と書く。$v(0)=+\infty$ とする。以下 $C$ はこの付値を持つ体、$C^\times=C\setminus\{0\}$ とする。

多変数形式級数に対する条件は係数ごとに判定する。$X=(X_1,\ldots,X_d)$ は形式変数組、$\alpha=(\alpha_1,\ldots,\alpha_d)$ は非負整数の多重指数（半指標とは別の記号）で、$X^\alpha=\prod_jX_j^{\alpha_j}$ と書く。

$C[[X]]$ はこの形式級数環であり、$\mathcal O[[X]]$ は全係数が付値環に入る級数の全体である。非零の $c$ に対し

$$
v(c^{-1}a_\alpha)=v(a_\alpha)-v(c)
$$

だから、全係数の付値が $v(c)$ 以上かを確認すればよい。

<a id="def-rhp10-bounded-kernel"></a>

<!-- formal-statement-start -->
> **定義（核級数の有界整数構造）**
> 付値体 $C$ の付値環を $\mathcal O$ とし、形式級数 $F=\sum_\alpha a_\alpha X^\alpha$ を取る。ある非零定数 $c\in C$ に対して

$$
c^{-1}F\in\mathcal O[[X]]
$$

> となるとき、係数の付値が一様に下から有界であるという。指定された非零定数 $c_0$ に対して

$$
c_0^{-1}F\in\mathcal O[[X]]
$$

> となる条件は、その規格化での整係数性という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp10-bounded-kernel -->
**定義の確認**。 $F=p^{-2}+p^{-1}X+X^2$ なら $c=p^{-2}$ に対し $c^{-1}F=1+pX+p^2X^2$ の全係数が整係数となる。一方 $c_0=1$ では定数項が整係数でない。$G=\sum_{n\ge0}p^{-n}X^n$ では $v(p^{-n})=-n$ が任意の下界を下回るので、どの非零 $c$ でも整係数化できない。
<!-- definition-example-end -->

核の有界性は係数を一様に抑えることであり、決められた規格化の整係数性とは違う。さらにtheta関数には指数因子が付くので、核そのものの有界性を主張する前に指数部を取り除く必要がある。

## 7. 双曲基底で指数部を取り出す

惰性奇素数 $p$ の局所二次不分岐拡大の整数環を $R$ とし、共役を $\sigma$ とする。不分岐二次拡大の意味は [高さ2の対数モデル](../RHP9/index.md#thm-rhp9-lt-model) の直前で導入した通りである。$R^\times$ は逆元も $R$ に属する単元の集合である。

ここでも第一変数線形、第二変数 $\sigma$-共役線形のHermitian形式 $h$ を使う。条件

$$
h(f,f)=h(f',f')=0,\qquad h(f,f')=1
$$

を満たす組を双曲対という。ここで長さ0とは自己内積が0という意味であり、正定値性は要求しない。

[RHP7のHermitian格子の行列表示](../RHP7/index.md#thm-rhp7-dual-matrix) と同様に基底 $f,f'$ との内積を調べるが、この講では線形な変数が逆である。$u=af+bf'$、$w=cf+df'$ に対して
$$
h(u,w)=a\sigma(d)+b\sigma(c).
$$
従って $h(u,f)=b$、$h(u,f')=a$ であり、全ての相手との内積が零なら $a=b=0$ となる。基底に関するGram行列（成分が基底同士の内積である行列）は $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ で、行列式は $-1$、逆行列は自分自身である。これは自己内積が零の非零ベクトルがあっても非退化である例である。正規直交基底とは基底であって、各自己内積が1、異なる基底元の内積が0となるものをいう。

<a id="prop-rhp10-hyperbolic-basis"></a>

<!-- formal-statement-start -->
> **命題（双曲対から正規直交基底へ）**
> $p$ を奇素数とし、$R$ を $\mathbb Q_p$ の不分岐二次拡大の整数環、$\sigma$ をその非自明な共役とする。$R$ 上の自由階数2のHermitian格子（第一変数線形）が基底 $f,f'$ を持ち、

$$
h(f,f)=h(f',f')=0,\quad h(f,f')=1
$$

> とする。$\kappa\in R^\times$ が $\kappa\sigma(\kappa)=-1$ を満たすとき

$$
e_1=f+f'/2,\qquad e_2=\kappa(f-f'/2)
$$

> は同じ格子の正規直交基底になる。
<!-- formal-statement-end -->

### 証明の見取り図

和と差で長さを $1,-1$ に分け、ノルム $-1$ の元を後者に掛ける。基底の行列式が単元であることも確認する。

<!-- proof-start -->
### 証明

第一変数線形の規約で

$$
h(f+f'/2,f+f'/2)=1/2+1/2=1,
$$

$$
h(f-f'/2,f-f'/2)=-1/2-1/2=-1.
$$

交差項は $h(f+f'/2,f-f'/2)=-1/2+1/2=0$。従って $h(e_2,e_2)=-\kappa\sigma(\kappa)=1$ となる。$f,f'$ に関する $e_1,e_2$ の座標を列に並べた基底変換行列は
$$
P=\begin{pmatrix}1&\kappa\\1/2&-\kappa/2\end{pmatrix},
\qquad \det P=-\kappa.
$$
$2$ と $\kappa$ は単元であり、逆変換を直接書くと
$$
f=\frac{e_1+\kappa^{-1}e_2}{2},\qquad
f'=e_1-\kappa^{-1}e_2.
$$
両方向の変換の係数が $R$ に属するので同じ格子を張る。交差項は共役対称性により逆順でも零だから、正規直交基底の全条件を満たす。
<!-- proof-end -->

例えば $p=3$ で $R=\mathbb Z_3[i]$、$\sigma(i)=-i$ とする。$i^2=-1$ であり、$Z^2+1$ は法3で根を持たないため、この拡大の剰余体は9元体となる。$u^2=-2$ を満たす $u\in\mathbb Z_3$ を以下の持ち上げで求める。

$$
u_n^2+2\equiv0\pmod{3^n},\qquad u_n\equiv1\pmod3.
$$

この条件を満たす $u_n$ に対し $u_{n+1}=u_n+3^nt$ と置く。二乗して $3^n$ で割ると

$$
\frac{u_{n+1}^2+2}{3^n}
=\frac{u_n^2+2}{3^n}+2u_nt+3^nt^2.
$$

最後の項は法3で零であり、$2u_n$ は法3で可逆なので $t\in\{0,1,2\}$ を一意に選べる。$u_1=1$ からの互換列は $u_{n+1}-u_n\in3^n\mathbb Z_3$ よりCauchy列である。$\mathbb Z_3$ の完備性から極限 $u$ が存在し、二乗の連続性と $u_n^2+2\in3^n\mathbb Z_3$ より $u^2+2=0$ を満たす。

$\kappa=u+i$ ならノルムは $u^2+1=-1$ で、命題の条件を満たす。一般の不分岐二次拡大でノルム写像が単元上全射となることを固定稿は用いるが、命題では $\kappa$ の存在を仮定として明記した。

固定稿 §8 の orthint では、代数的Taylor係数をもつtheta関数 $G$ を正規直交座標に移し、指数で補正した級数を $\Psi_G$ と書く。その二つの独立な変数組での積を、有限個の整係数級数の線形結合として表す段階がある。

ここで $\Psi_G(X)=\sum_\mu a_\mu X^\mu$ と書く。独立な変数組 $Y$ を使えば $\Psi_G(X)\Psi_G(Y)$ の $X^\mu Y^\nu$ の係数はちょうど $a_\mu a_\nu$ である。有限個の線形結合係数の付値の下界を $b$ とする。積の各係数は付値が $b$ 以上の項の有限和である。付値の公理 $v(s+t)\ge\min(v(s),v(t))$ を繰り返し適用して

$$
v(a_\mu a_\nu)\ge b
$$

となる。特に $\nu=\mu$ を取れば

$$
2v(a_\mu)\ge b,\qquad v(a_\mu)\ge b/2.
$$

例えば $b=-6$ なら全係数の付値は $-3$ 以上となる。この段階では有限線形結合を実際に構成するtheta関数の張り合わせと一変数整係数化を入力とする。

固定稿 §8 の kernel law はこの基底変換を、[高さ2の対数モデル](../RHP9/index.md#thm-rhp9-lt-model) と両立する形式座標の変換に適用する。ここで $T_i$ を定数項0の整係数級数、$A=\sum_i\Upsilon(T_i)$ を正規直交座標の指数部、$B=\sum_e\beta(x_e,y_e)$ を双曲座標の指数部とする。$\Upsilon,\beta$ は定数項0の形式級数で、具体的なCM構成は引用文献の入力である。

以下、$Z=(Z_1,\ldots,Z_n)$ を独立な形式変数組とし、$U_0(T)$ は級数 $U_0(Z)$ に $Z_i=T_i(X)$ を代入したものを表す。定数項零の級数 $P$ に対する $e^P$ は形式指数 $\sum_{k\ge0}P^k/k!$ である。各係数を求める際は有限個の項だけが寄与する。

<a id="thm-rhp10-kernel-law-transfer"></a>

<!-- formal-statement-start -->
> **定理（指数補正による核の整数構造の移送）**
> 標数零の付値体 $C$ の付値環を $\mathcal O$ とする。$T_1,\ldots,T_n$ は変数組 $X$ の定数項零の整係数級数とする。$A,B\in C[[X]]$ は定数項零とする。核 $\Theta\in C[[X]]$ について

$$
c^{-1}e^A\Theta=U_0(T),\quad
U_0\in\mathcal O[[Z_1,\ldots,Z_n]],\quad c\in C^\times
$$

> とする。ここで $Z_i$ は独立な形式変数、$U_0(T)$ は $Z_i$ に $T_i(X)$ を代入した級数、$e^P=\sum_{k\ge0}P^k/k!$ は定数項零の $P$ に対する形式指数である。さらに $e^{B-A}\in\mathcal O[[X]]$ が成立すれば、

$$
\Theta=c\,e^{-B}U,\qquad U\in\mathcal O[[X]]
$$

> と書ける。$c$ が付値環 $\mathcal O$ の単元（$v(c)=0$）なら $e^B\Theta$ 自体が整係数となる。
<!-- formal-statement-end -->

### 証明の見取り図

座標変換による整係数性と、指数部の差の整係数性を別々に用いる。最後に残った定数の付値を忘れない。

<!-- proof-start -->
### 証明

$T_i(0)=0$ なので固定全次数 $m$ の係数には $U_0$ の全次数 $m$ 以下の有限個の項しか寄与しない。各項は整係数の積と和であるから $U_0(T)\in\mathcal O[[X]]$。指数関数も定数項零の級数への代入として各係数が有限和となる。形式指数の積を展開すると、各全次数で有限個の項しか寄与しないため、二項展開により

$$
e^Pe^Q=\sum_{n\ge0}\sum_{k=0}^{n}\frac{P^kQ^{n-k}}{k!(n-k)!}
=\sum_{n\ge0}\frac{(P+Q)^n}{n!}
$$

となる（$P,Q$ は定数項零）。これを $P=B-A,Q=A$ に適用して

$$
c^{-1}e^B\Theta=e^{B-A}(c^{-1}e^A\Theta)
=e^{B-A}U_0(T).
$$

両因子が整係数なのでその積 $U$ も整係数である。$c$ が単元なら $cU$ は整係数である。$c$ が任意の非零元の場合、この最後の結論は自動的には従わない。
<!-- proof-end -->

例えば $A=X/p$、$B=X/p+pX$、付値は $v(p)=1$、$p$ は奇素数、$T=X+X^2$、$U_0(Y)=1+Y$ とする。$\exp(pX)$ の $n$ 次係数の付値は $n-v(n!)\ge n-n/(p-1)\ge0$ である（[階乗の素数付値](../RHP5/index.md#thm-rhp5-binomial-valuation)）。$\Theta=p^{-1}e^{-A}(1+T)$ とすれば仮定が成立し、$U=e^{pX}(1+X+X^2)$ は整係数である。しかし $e^B\Theta$ の定数項は $p^{-1}$ で整係数ではない。存在する規格化 $c=p^{-1}$ と指定した規格化 $1$ の区別が現れる。

## 8. 原証明で必要な入力とこの講で得た結果

自然言語稿は11月24日固定版を使う。ここでは核を作る一般操作と付値の移送を再現した。実際の算術的核で特定の定数が単元になること、全ての格子対とレベルで一様に成立することは別の証明責務である。

| 固定資料 | 本講での対応 |
| --- | --- |
| [§7 sec:fock, latticeF1](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec7_chain.tex) | 第2〜4節で移動の積・半指標・移送の基本法則を証明。実際の分数イデアルからの自己双対性、W1（一次元性）とW3（Weil定数公式）は入力。 |
| 同 §7 basevec, datumkernel, stepkernel, transport | 第4・6節で格子対・有限和・変換則を追跡。移送の合成と指標の完全な規格化は未照合。 |
| [§8 hypplane, kernellaw, kernelclass](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec8_kernel.tex) | 双曲基底の変換と指数補正の導出を再現。orthint、hypshape、ltiso の実際の仮定を一般の級数条件として分離。 |
| [§11 r1:def:kseries, r1:def:lift](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec11_lifts.tex) | 規格化した核と写像の係数、二つの相殺する $p$ 冪を区別。次講以降で奇数位置と各段の整数構造を扱う。 |

固定稿の kernel law の結論は非零 $c$ と整係数 $U$ の存在であり、全ての核に対してあらかじめ指定した単元 $c$ を与える主張ではない。正規化した核の整数性を反復写像に使う際には、その $c$ の制御と実際のジェットの方向を別途調べる必要がある。ここで用いた一般の級数条件とLean宣言の逐語対応は確定していない。

## 9. 演習

### Level A

<a id="ex-rhp10-a1"></a>

#### A1. 移動の符号

$H(z,w)=z\bar w$、$x=1/2$、$y=i$ とする。$U_xU_y$ と $U_yU_x$ を $U_{x+y}$ の定数倍として表せ。

- Level: A
- ID: RHP10-A1

<!-- solution-start -->
**詳細解答。** $H(x,y)=-i/2$ だから $E_H(x,y)=-1/2$。[積公式](#prop-rhp10-fock-product) により $U_xU_y=e^{\pi i/2}U_{x+y}=iU_{x+y}$。逆順では $E_H(y,x)=1/2$ なので $U_yU_x=e^{-\pi i/2}U_{x+y}=-iU_{x+y}$。従って交換因子は $-1$ である。
<!-- solution-end -->

<a id="ex-rhp10-a2"></a>

#### A2. 長方形格子の双対と半指標

$H(z,w)=z\bar w$、$\Lambda=3\mathbb Z+(i/3)\mathbb Z$ とする。自己双対性を確認し、$\alpha(3m+in/3)=(-1)^{mn}$ が半指標であることを示せ。

- Level: A
- ID: RHP10-A2

<!-- solution-start -->
**詳細解答。** $z=a+ib$ に対し $E_H(z,3)=3b$、$E_H(z,i/3)=-a/3$ なので双対条件は $b\in\frac13\mathbb Z,\ a\in3\mathbb Z$。これは $\Lambda$ 自身である。二元 $3m+in/3,3m'+in'/3$ の交代形式は $(n/3)(3m')-(3m)(n'/3)=nm'-mn'$。指数差は $(m+m')(n+n')-mn-m'n'=mn'+m'n$ で、法2で $nm'-mn'$ と等しい。[半指標](#def-rhp10-semicharacter) の条件が成立する。
<!-- solution-end -->

<a id="ex-rhp10-a3"></a>

#### A3. 球の変換

$p=5$、$L=5^{-2}\mathbb Z_5$ とする。第5節の測度で $\widehat{\mathbf1_L}$ を求め、さらにもう一回変換せよ。

- Level: A
- ID: RHP10-A3

<!-- solution-start -->
**詳細解答。** [局所格子のFourier変換](#thm-rhp10-local-fourier) で $a=-2$ を入れると体積は $5^2=25$、双対は $5^2\mathbb Z_5$。従って $\widehat{\mathbf1_L}=25\mathbf1_{25\mathbb Z_5}$。次は $a=2$ なので $25\cdot5^{-2}\mathbf1_{5^{-2}\mathbb Z_5}=\mathbf1_L$。反転による台の変化もない。
<!-- solution-end -->

<a id="ex-rhp10-a4"></a>

#### A4. 規格化の選択

$p$ を素数、付値を $v(p)=1$ とする。$F=p^{-3}X+p^{-1}X^2$ に対し、$c=p^{-2},p^{-3},p^{-4}$ の各場合で $c^{-1}F$ が整係数か判定せよ。

- Level: A
- ID: RHP10-A4

<!-- solution-start -->
**詳細解答。** [有界整数構造の定義](#def-rhp10-bounded-kernel) に従って各 $c^{-1}$ を掛けると、順に $p^{-1}X+pX^2$、$X+p^2X^2$、$pX+p^3X^2$ となる。最初の一次係数の付値は $-1$ で失敗し、後の二つは全係数の付値が非負で成功する。存在する $c$ は一意ではない。
<!-- solution-end -->

### Level B

<a id="ex-rhp10-b1"></a>

#### B1. 三つの剰余類による移送

$H(z,w)=z\bar w$、$\Lambda_1=\mathbb Z+i\mathbb Z$、$\Lambda_2=3\mathbb Z+(i/3)\mathbb Z$ とし、半指標はそれぞれ標準整数座標の $(-1)^{mn}$ とする。$G\in\Theta(\Lambda_1,\alpha_1)$ とし、$A_y=\alpha_2(y)U_y$（$y\in\Lambda_2$）と置く。共通部分・両指数・移送を求め、$A_{i/3}$ が移送後の関数を固定することを直接確かめよ。

- Level: B
- ID: RHP10-B1

<!-- solution-start -->
**詳細解答。** 第3節の定義例とA2の計算で、二つの格子は自己双対で半指標の法則を満たす。共通部分は $3\mathbb Z+i\mathbb Z$ で、両指数は3である。$\Lambda_1$ の座標では第一座標が3の倍数、$\Lambda_2$ では第二座標が3の倍数であり、両半指標はここで $(-1)^{3mn}$ に一致する。従って [格子間theta移送](#def-rhp10-lattice-intertwiner) が定義できる。

剰余類は $0,i/3,2i/3$ で半指標は全て1。よって

$$
I_{12}G=\frac{G+U_{i/3}G+U_{2i/3}G}{\sqrt3}.
$$

$\alpha_2(i/3)=1$ なので $A_{i/3}=U_{i/3}$ である。[Fock移動の積と交換因子](#prop-rhp10-fock-product) を使う。虚軸上の元同士の $E_H$ は零だから、

$$
U_{i/3}I_{12}G=\frac{U_{i/3}G+U_{2i/3}G+U_iG}{\sqrt3}.
$$

$\alpha_1(i)=1$ から $U_iG=G$。従って元の移送と一致する。
<!-- solution-end -->

<a id="ex-rhp10-b2"></a>

#### B2. Poisson和と尺度

$t=4,b=3$ に対して第5節のPoisson計算を行い、周波数側の格子と先頭の定数を求めよ。さらに測度を2倍したFourier変換をそのまま同じPoisson公式に使うと何が壊れるか。

- Level: B
- ID: RHP10-B2

<!-- solution-start -->
**詳細解答。** $g(x)=f_4(3x)=e^{-36\pi x^2}$ であり、[Gauss関数のFourier変換](../../../解析系/FOU/FOU3/index.md#lem-fou3-gaussian-transform) に $a=36\pi,\xi=2\pi y$ を代入すると $\widehat g(y)=\frac16e^{-\pi y^2/36}$ となる。[theta変換](../../../解析系/CA/CA12/index.md#thm-ca12-theta-transformation) を $tb^2=36$ に適用する。従って

$$
\sum_{k\in\mathbb Z}e^{-36\pi k^2}
=\frac16\sum_{l\in\mathbb Z}e^{-\pi l^2/36}.
$$

元の格子 $3\mathbb Z$ の双対は $\frac13\mathbb Z$。共体積の逆数 $1/3$ とGauss変換の定数 $1/2$ が掛かり $1/6$ となる。測度を2倍すると変換の各項も2倍になり、右辺は正しい左辺の2倍となる。測度とPoisson公式の前置係数は独立に変更できない。
<!-- solution-end -->

<a id="ex-rhp10-b3"></a>

#### B3. 双曲座標の逆変換

[双曲基底の命題](#prop-rhp10-hyperbolic-basis) の仮定で $f,f'$ を $e_1,e_2$ の線形結合として表し、整数環上の係数になること、元の内積を回復することを確かめよ。

- Level: B
- ID: RHP10-B3

<!-- solution-start -->
**詳細解答。** $e_1=f+f'/2$、$\kappa^{-1}e_2=f-f'/2$ を加減して

$$
f=(e_1+\kappa^{-1}e_2)/2,\qquad f'=e_1-\kappa^{-1}e_2.
$$

$2,\kappa$ は単元なので係数は整数環に属する。$e_1,e_2$ が正規直交であり $\kappa^{-1}\sigma(\kappa^{-1})=-1$ だから $h(f,f)=(1-1)/4=0$、$h(f',f')=1-1=0$。さらに第二変数が共役線形なので
$$
h(f,f')=\frac{h(e_1,e_1)-\kappa^{-1}\sigma(\kappa^{-1})h(e_2,e_2)}2
=\frac{1-(-1)}2=1.
$$
共役対称性で逆順も1となり、元の内積を回復した。
<!-- solution-end -->

### Level C

<a id="ex-rhp10-c1"></a>

#### C1. 指数補正と有限和の分母

$p=3$、付値を $v_3(3)=1$ とする。$X,Y$ を独立な形式変数とし、$T=X+Y^2$、$A=XY/3$、$B=XY/3+3Y$ とし、

$$
\Theta_1=3e^{-A}(1+T),\qquad
\Theta_2=3e^{-A}(1-T)
$$

と置く。両方の $3^{-1}e^B\Theta_i$ の整係数性を証明せよ。次に $K=(\Theta_1+\Theta_2)/9$ として $e^BK$ の定数項の付値を求め、$3e^BK$ が整係数か判定せよ。最後に $9$ を $3$ に変更した場合を比較せよ。

- Level: C
- ID: RHP10-C1

<!-- solution-start -->
**詳細解答。** $T$ は定数項零の整係数級数、$U_{0,1}(Z)=1+Z$、$U_{0,2}(Z)=1-Z$ である。$B-A=3Y$。指数の $Y^n$ の係数は $3^n/n!$ で、[階乗の素数付値](../RHP5/index.md#thm-rhp5-binomial-valuation) の評価 $v_3(n!)\le n/2$ より $v_3(3^n/n!)\ge n/2\ge0$。従って [指数補正による核の整数構造の移送](#thm-rhp10-kernel-law-transfer) を $c=3$ として適用できる。具体的には

$$
3^{-1}e^B\Theta_1=e^{3Y}(1+X+Y^2),\qquad
3^{-1}e^B\Theta_2=e^{3Y}(1-X-Y^2)
$$

となり両方整係数である。和では $T$ の項が相殺し $\Theta_1+\Theta_2=6e^{-A}$。従って

$$
e^BK=(2/3)e^{3Y}.
$$

定数項の付値は $-1$ で整係数性が失敗するが、$3e^BK=2e^{3Y}$ は整係数である。分母を3にすると $e^B(\Theta_1+\Theta_2)/3=2e^{3Y}$ となり、追加の3倍は不要になる。個々の核の利得と和の分母の損失を別々に管理する理由である。
<!-- solution-end -->

## 10. 次講へ

複素側では格子の変換則を有限和で移せる。局所側では双曲座標の指数部を取り出し、その補正済み級数を整係数化する。ただし、各段のジェット写像に必要な規格化の付値は追加の算術的情報である。次講ではFrobeniusの奇数位置、双対重み、反復theta持ち上げに進む。
