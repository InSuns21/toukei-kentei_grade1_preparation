# PCP9 reduced volume単調性とrigidity

## 1. 曲線の最小費用から空間全体の量へ

[Perelmanの簡約距離](../PCP7/index.md#def-pcp7-reduced-distance) は基点から過去へ向かう曲線の費用を最小化した関数です。前講ではその指数が共役熱方程式の不等式を満たすことを示しました。ここでは指数を空間全体で積分し、後退時間が進むにつれてどのように変化するかを調べます。特に、減少が止まったときに計量の自己相似性を取り出すことが目標です。

- [PCP8：L長さの第二変分とreduced distance不等式](../PCP8/index.md)
- [PCP3：Wエントロピー・規格化・単調性の全計算](../PCP3/index.md)

連結な向きを定めた閉 $n$ 次元多様体 $M$（$n\ge2$）上の滑らかな後退 Ricci フロー $g_\tau$ を $0\le\tau<T_*$ で考え、基点を $(p,0)$ とします。$\partial_\tau g=2\operatorname{Ric}$ です。$dV_\tau$ は現在の計量の体積要素、$\Delta$ は Euclid 空間で $\sum_i\partial_i^2$ となる符号の Laplace 作用素です。非コンパクトな場合は第6節で仮定を追加します。

## 2. 簡約体積

平坦空間の熱核に似た密度を作ります。通常の熱核は質量を保存しますが、曲線最小化で作る密度には同じ規格化を課さず、その質量そのものを幾何の指標にします。この積分量を次のように定めます。

<a id="def-pcp9-reduced-volume"></a>

<!-- formal-statement-start -->
> **定義（Perelmanの簡約体積）**
>
> $n$ 次元の滑らかな後退 Ricci フロー上で基点 $(p,0)$ からの簡約距離 $l(q,\tau)$ が有限で可測であるとする。$\tau>0$ で

$$
u(q,\tau)=(4\pi\tau)^{-n/2}e^{-l(q,\tau)}
$$

> と置き、これを簡約密度とする。積分が有限なら簡約体積を

$$
\widetilde V(\tau)=\int_M u(q,\tau)dV_\tau(q)
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp9-reduced-volume -->
**定義の確認**：静的な $\mathbb R^n$ は Ricci 曲率零なので後退 Ricci フローを満たします。基点を原点とすると [平坦 Euclid 空間の簡約距離](../PCP7/index.md#prop-pcp7-flat-distance) は $l=|q|^2/(4\tau)$。有限で連続です。体積要素は Lebesgue 測度です。$q=2\sqrt\tau\,z$ と置換すると

$$
\widetilde V(\tau)=\pi^{-n/2}
\int_{\mathbb R^n}e^{-|z|^2}dz
=\pi^{-n/2}(\sqrt\pi)^n=1.
$$

各一次元 Gaussian 積分は有限で、非負関数の積分を反復できます。従って全ての正の時刻で定義の条件を満たします。
<!-- definition-example-end -->

閉多様体では [簡約距離と簡約密度の分布不等式](../PCP8/index.md#thm-pcp8-distribution) に付随する局所 Lipschitz 性から、任意の正のコンパクト時間区間で密度が有界かつ正となります。体積も有限なので積分できます。

## 3. 時間に依存する体積と単調性

固定した空間点での密度の時間微分だけでなく、体積要素の増加も勘定に入れます。[Ricci フローにおける変分公式](../../RFL/RFL2/index.md#cor-rfl2-flow-variations) に後退時間の符号を入れると

$$
\partial_\tau dV_\tau=R\,dV_\tau.
$$

<a id="thm-pcp9-monotonicity"></a>

<!-- formal-statement-start -->
> **定理（簡約体積の単調性）**
>
> 連結な向きを定めた閉 $n$ 次元多様体上の滑らかな後退 Ricci フロー $g_\tau$（$0\le\tau<T_*$）と基点 $(p,0)$ に対する簡約体積は、$0<\tau<T_*$ で非増加である。
<!-- formal-statement-end -->

切断点で $l$ は滑らかとは限りません。そこで積分を先に弱い形で扱います。

<!-- proof-start -->
### 証明

[簡約密度の分布不等式](../PCP8/index.md#thm-pcp8-distribution) は

$$
(\partial_\tau-\Delta+R)u\le0.
$$

非負の滑らかな試験関数 $\eta(q,\tau)$ を正の開時間区間にコンパクト台を持つように選びます。時間部分積分で体積要素の微分から $-Ru\eta$ が発生し、作用素の $+Ru\eta$ と相殺します。空間部分積分は境界がないので Laplace 作用素を試験関数に移せます。従って

$$
\int\!\!\int_M u(-\partial_\tau\eta-\Delta\eta)
\,dV_\tau d\tau\le0.
$$

$\eta(q,\tau)=h(\tau)$ と置けば $\Delta\eta=0$ です。よって

$$
-\int \widetilde V(\tau)h'(\tau)d\tau\le0.
$$

密度は正のコンパクト時間区間で一様に Lipschitz、体積密度は滑らかなので $\widetilde V$ も局所 Lipschitz です。この分布不等式はそのほとんど至る所の導関数が非正であることを意味します。絶対連続性より

$$
\widetilde V(b)-\widetilde V(a)
=\int_a^b\widetilde V'(\tau)d\tau\le0
$$

となります。
<!-- proof-end -->

### 小さい時間での値

基点の時刻が滑らかであれば $\widetilde V(\tau)\to1$ です。これを確かめるため $d_0$ を $g_0$ の距離とします。閉多様体上の滑らかさから、十分小さい $\tau$ に対し全点・全時刻 $0\le s\le\tau$ で

$$
(1-C\tau)g_0\le g_s\le(1+C\tau)g_0,\qquad |R|\le C
$$

となる定数 $C$ を選べます。任意の曲線の運動項について、重み付き Cauchy–Schwarz から

$$
d_0(p,q)^2
\le \left(\int_0^\tau \sqrt s\,|\gamma'|_0^2ds\right)
\left(\int_0^\tau s^{-1/2}ds\right).
$$

右端の第二因子は $2\sqrt\tau$ です。逆に $g_0$ の最短測地線を平方根時間で等速に動けばこの下界を達成します。曲率項の絶対値は $2C\tau^{3/2}/3$ 以下なので、費用の最小値を $2\sqrt\tau$ で割って

$$
(1-C\tau)\frac{d_0^2}{4\tau}-\frac{C\tau}{3}
\le l\le
(1+C\tau)\frac{d_0^2}{4\tau}+\frac{C\tau}{3}.
$$

基点の正規座標 $x$ の小球で $d_0=|x|$ とし、$x=2\sqrt\tau\,z$ を代入します。体積密度は $(x,\tau)=(0,0)$ で1、近傍で一様有界です。上の評価により被積分関数は定数倍の $e^{-|z|^2/2}$ で抑えられ、各固定 $z$ で $\pi^{-n/2}e^{-|z|^2}$ に収束します。球外では $d_0\ge\epsilon>0$ なので積分は定数倍の $\tau^{-n/2}e^{-\epsilon^2/(8\tau)}$ 以下となり零に収束します。Gaussian 積分と優収束から極限は1です。従って閉フローでは $0<\widetilde V(\tau)\le1$ です。

## 4. 初速度から見た密度と Jacobian

[平方根時間による L長さの表示](../PCP7/index.md#prop-pcp7-root-time) で $s=\sqrt\tau$ とし、$c'(0)=v\in T_pM$ を初速度とします。終点写像を $F_\tau(v)=c(\sqrt\tau)$ と書きます。終点写像が局所微分同相で最小曲線が一意な開領域では、$J(v,\tau)$ を $g_0(p)$ の接空間体積に対する $F_\tau^*dV_\tau$ の密度とします。すなわち正の Jacobian です。

平坦空間なら $F_\tau(v)=p+\sqrt\tau\,v$、$J=\tau^{n/2}$、$l=|v|^2/4$ です。引き戻した密度は時間に依存しない $(4\pi)^{-n/2}e^{-|v|^2/4}$ になります。

一般の滑らかな最小領域で終点速度は [最小 L長さの終点微分](../PCP7/index.md#prop-pcp7-endpoint) により $X=\nabla l$ です。局所写像 $F_\tau$ の時間微分は $X\circ F_\tau$ なので、体積の引き戻しを微分すると

$$
\partial_\tau\log J
=R+\operatorname{div}X=R+\Delta l.
$$

具体的には座標で $J=\sqrt{\det g_\tau(F_\tau)}|\det dF_\tau|$（接空間の固定体積係数で割る）と書きます。第一因子の対数微分は $R+X(\log\sqrt{\det g_\tau})$。第二因子は $\partial_\tau dF_\tau=(dX)dF_\tau$ より $\partial_i X^i$ です。和は上式になります。

$\rho=(4\pi\tau)^{-n/2}e^{-l(F_\tau,\tau)}J$ とすると

$$
\begin{aligned}
\partial_\tau\log\rho
&=-\frac n{2\tau}-\partial_\tau l
-\langle\nabla l,X\rangle+R+\Delta l\\
&=-\left(\partial_\tau l-\Delta l+
|\nabla l|^2-R+\frac n{2\tau}\right)\le0.
\end{aligned}
$$

最後は [簡約距離の微分不等式](../PCP8/index.md#thm-pcp8-reduced-inequality) です。この計算は最小性を保つ正則な曲線の領域で有効です。切断点を越えた写像を全空間の一対一の座標として使うことはできません。第3節の分布による証明はその問題を回避しています。

## 5. 減少が止まる場合

[勾配 Ricci soliton](../../RFL/RFL15/index.md#def-rfl15-gradient-soliton) の方程式は Ricci テンソルとある関数の Hessian の和が計量の定数倍となるものです。その定数が正のとき縮小型です。ここでは簡約距離がその関数になることを示します。

<a id="thm-pcp9-rigidity"></a>

<!-- formal-statement-start -->
> **定理（簡約体積の等号剛性）**
>
> 簡約体積の単調性定理と同じ閉後退 Ricci フローで $0<a<b<T_*$ とする。$\widetilde V(a)=\widetilde V(b)$ なら $M\times(a,b)$ 上で $l$ は滑らかとなり、

$$
\operatorname{Ric}+\nabla^2l=\frac{1}{2\tau}g_\tau
$$

> が成立する。
<!-- formal-statement-end -->

等号は単に質量が一定だという条件です。非正の分布全体が消えること、簡約距離が滑らかになること、テンソルの平方が零になることの三段階で結論に達します。

<!-- proof-start -->
### 証明

第3節の弱い不等式の左辺を線形汎関数 $D(\eta)$ と書きます。単調性より質量は $(a,b)$ 上で一定です。任意の非負の試験関数 $\eta$ に対し、その時間台を含む区間上で十分大きい非負の滑らかな時間だけに依存する試験関数 $h$ を選んで $0\le\eta\le h$ とできます。$D(h)=0$ であり

$$
0=D(h)=D(\eta)+D(h-\eta),\qquad
D(\eta),D(h-\eta)\le0.
$$

従って $D(\eta)=0$。符号付き試験関数も二つの非負関数の差で書けるので $u$ は弱い意味で共役熱方程式を満たします。

ここで線形一様放物型方程式の内部正則性を用います（外部入力：Ye, *On the l-function and the reduced volume of Perelman I*, Theorem 4.9 の証明で使う弱解から滑らかな解への正則性）。局所座標のコンパクトな部分円柱では主係数 $g^{ij}$ は滑らかで一様正定値、下位係数も滑らか、$u$ は局所 Lipschitz なので局所弱解のエネルギー空間に属します。従って円柱内部で $u$ は滑らかです。正値性により $l=-\log u-\frac n2\log(4\pi\tau)$ も滑らかです。

[簡約距離の微分不等式](../PCP8/index.md#thm-pcp8-reduced-inequality) の直後で導いた時間微分の恒等式と、共役熱方程式を $u$ で割った式はそれぞれ

$$
2\partial_\tau l+|\nabla l|^2-R+l/\tau=0,
$$

$$
\partial_\tau l=\Delta l-|\nabla l|^2+R-n/(2\tau).
$$

第二式を第一式へ代入して

$$
H=\tau P+l-n=0,\qquad P=2\Delta l-|\nabla l|^2+R.
$$

$A=\operatorname{Ric}+\nabla^2 l$ とし、作用素を

$$
B=\partial_\tau-\Delta+2\langle\nabla l,\nabla\,\cdot\,\rangle
$$

と置きます。[Wの補助関数の発展式](../PCP3/index.md#prop-pcp3-p-evolution) に $t=-\tau$、$f=l$ を代入します。同命題は密度の総量1を仮定していないため適用できます。左辺 $(-\partial_\tau-\Delta)P$ と右辺 $-2\Delta P+2\langle\nabla l,\nabla P\rangle+2|A|^2$ を移項すると

$$
BP=-2|A|^2.
$$

さらに共役熱方程式の対数表示より $Bl=|\nabla l|^2+R-n/(2\tau)$ です。$\tau$ は空間に依存しないので積の微分から

$$
\begin{aligned}
BH&=P+\tau BP+Bl\\
&=2(\Delta l+R)-2\tau|A|^2-\frac n{2\tau}\\
&=-2\tau\left|A-\frac{g_\tau}{2\tau}\right|^2.
\end{aligned}
$$

最後の展開は $\langle A,g_\tau\rangle=\operatorname{tr}_{g_\tau}A=\Delta l+R$、$|g_\tau|^2=n$ によります。$H=0$ なので左辺も零。$\tau>0$ かつ正定値計量によるテンソルのノルムであるため、平方が零ならテンソルそのものが零です。
<!-- proof-end -->

等号の方程式を後退 Ricci フローに代入すると

$$
\partial_\tau g_\tau=\frac1\tau g_\tau-2\nabla^2l.
$$

$\mathcal L_{\nabla l}g_\tau=2\nabla^2l$ なので、$\nabla l$ に沿う時間依存の微分同相 $\phi_\tau$（基準時刻 $a_0\in(a,b)$ で恒等写像）を取ると

$$
\partial_\tau(\phi_\tau^*g_\tau)
=\phi_\tau^*(\partial_\tau g_\tau+
\mathcal L_{\nabla l}g_\tau)
=\frac1\tau\phi_\tau^*g_\tau.
$$

閉多様体なので正のコンパクト時間区間でこの常微分方程式の流れが存在します。従って $\phi_\tau^*g_\tau=(\tau/a_0)g_{a_0}$ です。これが後退時間で拡大し、前進時間で縮小する自己相似性です。[ソリトン方程式と自己相似解](../../RFL/RFL15/index.md#thm-rfl15-self-similar) の時間方向と一致します。

平坦 Gaussian では $\nabla^2 l=g/(2\tau)$ であり、Ricci 曲率零なのでこの方程式を直接満たします。一般の共役熱方程式の解の対数密度 $f$ は質量を保存するだけで、この等号を満たすとは限りません。例えば平坦トーラス上の空間定数の正規化密度は $f$ の Hessian が零です。$l$ には曲線最小化による時間微分の恒等式が追加されることが本質です。

## 6. 非コンパクトな空間では何を確認するか

空間全体を試験関数の台とすることは一般にはできません。そこで $0<a<b$ の時間区間で、簡約密度の局所 Lipschitz 性と分布不等式が成立し、$\widetilde V$ が有限かつ連続であると仮定します。空間的にコンパクト台の滑らかな関数 $\chi_j(q)$ を $0\le\chi_j\le1$、$\chi_j\to1$ と取ります。弱い不等式に $\eta=\chi_j h$ を代入すると

$$
-\int h'\int_M u\chi_j\,dV_\tau d\tau
\le\int h\int_M u\Delta_\tau\chi_j\,dV_\tau d\tau.
$$

全質量がコンパクト時間区間で有界なので左辺は優収束で全質量の分布微分へ収束します。右辺の絶対値が零へ収束すれば、閉多様体と同じ単調性を得ます。例えば $\sup_{[a,b]\times M}|\Delta_\tau\chi_j|\to0$ なら右辺は $\sup|\Delta_\tau\chi_j|\int h\widetilde V\,d\tau$ 以下です。

等号の場合も、任意の固定した非負試験関数を $h\chi_j$ で上から抑えられるよう、$\chi_j$ が任意の固定コンパクト集合上でやがて1となるものを取れば、第5節の分布の消滅を極限で再現できます。以後の正則性と平方の計算は局所的です。ただし非コンパクトな場合の自己相似写像を全空間に延長するには、そのベクトル場の流れの完備性も確認する必要があります。

**完備フローに適用する際の外部入力。** Rugang Ye, [On the l-function and the reduced volume of Perelman I](https://arxiv.org/abs/math/0609320), Theorems 2.20, 3.3, 4.9 を参照します。滑らかな完備後退フローで各 $[0,\tau]$ 上の断面曲率が一様有界、または曲率作用素が非負という仮定の下で、簡約距離の弱い不等式、積分に使える減衰条件と簡約体積の有限性・単調性、二時刻で等号の場合の滑らかさと勾配縮小ソリトン方程式を与えます。ここでは閉の場合の計算と、非コンパクトで境界項を消すための十分条件を導出しました。曲率仮定からの大域的減衰評価は同文献の入力とし、任意の完備フローに無条件で積分公式を適用しません。

## 7. 演習

<a id="ex-pcp9-a01"></a>

### PCP9-A01 Gaussian の規格化

- Level: A

平坦二次元空間で簡約体積を極座標で求めよ。

<!-- solution-start -->
[簡約体積](#def-pcp9-reduced-volume) に $n=2$、$l=r^2/(4\tau)$、$dV=r\,dr\,d\theta$ を代入します。

$$
\widetilde V=(4\pi\tau)^{-1}2\pi
\int_0^\infty r e^{-r^2/(4\tau)}dr.
$$

$z=r^2/(4\tau)$ と置くと $r\,dr=2\tau dz$ です。従って $\widetilde V=\int_0^\infty e^{-z}dz=1$ となります。
<!-- solution-end -->

<a id="ex-pcp9-a02"></a>

### PCP9-A02 体積要素の符号

- Level: A

$g_\tau=(c+2\tau)g_{\rm unit}$ の二次元球面で $c>0$ とする。体積要素の時間微分が $R\,dV_\tau$ となることを確かめよ。

<!-- solution-start -->
二次元では計量を $b=c+2\tau$ 倍すると行列式は $b^2$ 倍、体積密度は $b$ 倍です。従って $dV_\tau=b\,dV_{\rm unit}$、$\partial_\tau dV_\tau=2dV_{\rm unit}$。単位球のスカラー曲率は2で、尺度変更により $R=2/b$。よって $R\,dV_\tau=(2/b)b\,dV_{\rm unit}$ となり一致します。
<!-- solution-end -->

<a id="ex-pcp9-a03"></a>

### PCP9-A03 二つの時間方向

- Level: A

$\widetilde V$ が後退時間 $\tau=T-t$ に関し微分可能で $\widetilde V'(\tau)=-3$ のとき、前進時間での導関数を求めよ。

<!-- solution-start -->
連鎖律により $d\widetilde V(T-t)/dt=\widetilde V'(T-t)(-1)=3$。従って後退時間に関する非増加は、基準時刻 $T$ を固定した前進時間では非減少を意味します。
<!-- solution-end -->

<a id="ex-pcp9-a04"></a>

### PCP9-A04 平坦初速度の密度

- Level: A

平坦 $n$ 次元空間で $c(s)=p+sv$ とする。接空間への密度の引き戻しを求めよ。

<!-- solution-start -->
$F_\tau(v)=p+\sqrt\tau\,v$ なので微分行列は $\sqrt\tau I_n$、行列式は $\tau^{n/2}$。[平坦 Euclid 空間の簡約距離](../PCP7/index.md#prop-pcp7-flat-distance) より $l=|\sqrt\tau v|^2/(4\tau)=|v|^2/4$。これを積分密度に代入すると

$$
\rho=(4\pi\tau)^{-n/2}e^{-|v|^2/4}\tau^{n/2}
=(4\pi)^{-n/2}e^{-|v|^2/4}.
$$

時間因子は完全に相殺します。
<!-- solution-end -->

<a id="ex-pcp9-b01"></a>

### PCP9-B01 平坦トーラスでの厳密な減少

- Level: B

辺の長さ $2L$ の平坦 $n$ 次元トーラスで基点を原点とする。基本領域 $[-L,L]^n$ を使って簡約体積が厳密に減少することを示せ。

<!-- solution-start -->
この領域で最短距離は $|x|$ であり、平坦な運動項の最小化により $l=|x|^2/(4\tau)$。境界の重複は零測度です。積分を各座標へ分離し $z=x_i/(2\sqrt\tau)$ と置くと

$$
\widetilde V(\tau)=
\left(\frac2{\sqrt\pi}\int_0^{L/(2\sqrt\tau)}
 e^{-z^2}dz\right)^n.
$$

括弧の値を $I(\tau)>0$ とします。上端の微分は $-L/(4\tau^{3/2})$ なので

$$
I'(\tau)=-\frac{L}{2\sqrt\pi\,\tau^{3/2}}
e^{-L^2/(4\tau)}<0.
$$

従って $\widetilde V'=nI^{n-1}I'<0$。局所的には平坦でも切断点を含めた積分は減少します。
<!-- solution-end -->

<a id="ex-pcp9-b02"></a>

### PCP9-B02 放物拡大

- Level: B

$\widehat g_\sigma=\lambda g_{\sigma/\lambda}$、$\lambda>0$ とする。基点を同じとした簡約距離と簡約体積の変換を求めよ。

<!-- solution-start -->
$\sigma=\lambda\tau$、$\widehat\gamma(s)=\gamma(s/\lambda)$ と置きます。曲線速度は $\lambda^{-1}\gamma'$、計量は $\lambda$ 倍なので速度二乗は $\lambda^{-1}|\gamma'|^2$。スカラー曲率も $\lambda^{-1}R$ です。積分変数を $s=\lambda r$ と換えると

$$
\widehat{\mathcal L}(\widehat\gamma)
=\int_0^\tau\sqrt{\lambda r}\,
\lambda^{-1}(R+|\gamma'|^2)\lambda\,dr
=\sqrt\lambda\,\mathcal L(\gamma).
$$

曲線の対応は全単射なので最小値も $\sqrt\lambda$ 倍です。分母 $2\sqrt\sigma$ も同じ倍数を持つため $\widehat l(q,\lambda\tau)=l(q,\tau)$。体積要素は $\lambda^{n/2}$ 倍、密度の前因子は $\lambda^{-n/2}$ 倍なので $\widehat{\widetilde V}(\lambda\tau)=\widetilde V(\tau)$ です。
<!-- solution-end -->

<a id="ex-pcp9-b03"></a>

### PCP9-B03 消える境界項

- Level: B

非コンパクトな場合に $\sup|\Delta_\tau\chi_j|\le C/j^2$、$a\le\tau\le b$ で $\widetilde V(\tau)\le K$ と仮定する。第6節の境界項を評価せよ。

<!-- solution-start -->
$h\ge0$ を時間区間 $(a,b)$ に台を持つ試験関数とします。$u\ge0$ より

$$
\left|\int h\int_M u\Delta_\tau\chi_j\,dV_\tau d\tau\right|
\le \frac C{j^2}\int_a^b h(\tau)\widetilde V(\tau)d\tau
\le \frac{CK}{j^2}\int_a^b h(\tau)d\tau.
$$

右辺は零に収束します。$\chi_j\to1$ と $0\le\chi_j\le1$ も仮定すれば、優収束によって時間微分の分布不等式が得られます。単なる点ごとの $\chi_j\to1$ だけでは Laplace 項を制御していない点が重要です。
<!-- solution-end -->

<a id="ex-pcp9-b04"></a>

### PCP9-B04 一般の共役熱解との違い

- Level: B

静的平坦トーラス（体積 $V$）上で $u=1/V$ とする。対数表示の $f$ が第5節の時間微分恒等式を満たすか調べよ。

<!-- solution-start -->
$u$ は時間・空間定数で $R=0$ なので共役熱方程式を満たします。対数表示から

$$
f=\log V-\frac n2\log(4\pi\tau),
\qquad
\partial_\tau f=-\frac n{2\tau}.
$$

空間勾配は零です。従って簡約距離に固有の恒等式の左辺へ代入すると

$$
2\partial_\tau f+|\nabla f|^2-R+f/\tau
=(f-n)/\tau.
$$

$f$ は時間とともに変化するので、この量は開時間区間全体では零になりません。質量保存だけでは等号剛性の仮定を満たさないことが分かります。
<!-- solution-end -->

<a id="ex-pcp9-c01"></a>

### PCP9-C01 平方完成と自己相似性

- Level: C

第5節と同じ記号で、滑らかな $l$ が時間微分の恒等式と共役熱方程式の対数表示を満たすとする。補助関数 $P$ の発展式を用いて等号方程式を再構成し、計量を引き戻して尺度を求めよ。

<!-- solution-start -->
まず二式を組み合わせます。

$$
0=2(\Delta l-|\nabla l|^2+R-n/(2\tau))
+|\nabla l|^2-R+l/\tau.
$$

整理して $\tau(2\Delta l-|\nabla l|^2+R)+l-n=0$、すなわち $H=0$ です。[Wの補助関数の発展式](../PCP3/index.md#prop-pcp3-p-evolution) の後退時間表示は $BP=-2|A|^2$ です。$Bl=|\nabla l|^2+R-n/(2\tau)$ と $B\tau=1$ を使うと

$$
0=BH=2\operatorname{tr}_g A-2\tau|A|^2-n/(2\tau).
$$

正規直交基底で $g_{ij}=\delta_{ij}$ なので

$$
\sum_{i,j}(A_{ij}-\delta_{ij}/(2\tau))^2
=|A|^2-\operatorname{tr}_g A/\tau+n/(4\tau^2).
$$

これに $-2\tau$ を掛けると直前の式に一致します。$\tau>0$ なので全成分が零となり $A=g/(2\tau)$。従って

$$
\partial_\tau g=2\operatorname{Ric}=g/\tau-2\nabla^2l.
$$

$\nabla l$ の時間依存流れを $\phi_\tau$ とし、$\phi_{a_0}=\mathrm{id}$ とします。Lie 微分が $2\nabla^2l$ なので

$$
\partial_\tau(\tau^{-1}\phi_\tau^*g_\tau)
=-\tau^{-2}\phi_\tau^*g_\tau+
\tau^{-1}\phi_\tau^*(g_\tau/\tau)=0.
$$

初期値は $a_0^{-1}g_{a_0}$。従って $\phi_\tau^*g_\tau=(\tau/a_0)g_{a_0}$ となります。ここで閉多様体という条件は正のコンパクト時間区間で流れを全空間に定義する際に使っています。
<!-- solution-end -->

## 8. 次の講義へ

簡約体積は尺度変更に不変（[PCP9-B02](#ex-pcp9-b02)）で、後退時間に関して単調です。減少が止まると簡約距離が縮小型の方程式を満たします。次講では曲率の大きな領域を放物拡大し、極限を取るために必要な曲率と非崩壊の条件を調べます。

参考文献：Perelman, *The entropy formula for the Ricci flow and its geometric applications*, §7（[arXiv:math/0211159](https://arxiv.org/abs/math/0211159)）；Kleiner–Lott, *Notes on Perelman's papers*, §§22–24（[arXiv:math/0605667](https://arxiv.org/abs/math/0605667)）；Ye, 上掲論文 §§2–4。
