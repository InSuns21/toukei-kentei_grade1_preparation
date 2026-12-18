# PCP13 非コンパクトkappa解の漸近縮小解・体積比

## 1. 過去へ向かう拡大と空間無限遠

[3次元κ解](../PCP11/index.md#def-pcp11-kappa-solution) は全ての負の時刻に存在する非平坦な解です。[κ解の有界距離での曲率上界](../PCP12/index.md#thm-pcp12-distance) は一点の曲率を単位にして近傍を調べる道具でした。今回は遠い過去を観察するために、曲率ではなく経過時間を単位にします。さらに一つの時刻で空間の遠方へ向かう別の極限も扱います。

[向き付け](../../ATOP/ATOP34/index.md#def-atop34-orientation) を持つ連結な3次元κ解を考えます。基準時刻を0とし、後退時間を $\tau=-t>0$ とします。$R$ はスカラー曲率、$d_\tau$ は $g(-\tau)$ の距離です。

## 2. 漸近縮小解

[簡約距離](../PCP7/index.md#def-pcp7-reduced-distance) $l(q,\tau)$ は固定基点 $(p,0)$ から過去の点 $(q,-\tau)$ へ至る費用です。遠い過去でも費用の小さな点を選び、時間幅 $\tau$ を1に合わせると、極限の自己相似性を調べられます。

各固定時刻で $\operatorname{Ric}+\nabla^2 f=\lambda g$、$\lambda>0$ を満たすものは [縮小型の勾配 Ricci soliton](../../RFL/RFL15/index.md#def-rfl15-gradient-soliton) です。$\nabla^2 f$ はその時刻の計量による空間 Hessian です。

ここでは規格化後の後退時間 $s=\tau/\tau_i$ に対して $\lambda=1/(2s)$ となる極限を扱います。[基点付き滑らかな時空間収束](../../RFL/RFL14/index.md#def-rfl14-spacetime-convergence) では、極限の基点を含む各コンパクト領域からの時間に依存しない比較埋込みを通じて、計量とその空間・時間微分が収束することです。

<a id="def-pcp13-asymptotic-shrinker"></a>

<!-- formal-statement-start -->
> **定義（漸近縮小解）**
>
> 3次元κ解に対し $\tau_i\to\infty$ とし、点 $q_i$ を $l(q_i,\tau_i)\le3/2$ となるように選ぶ。後退時間の変数 $s$ で

$$
g_i(s)=\tau_i^{-1}g(-s\tau_i),\qquad 1/2<s<1
$$

> と置く。この基点付きフローの滑らかな極限が非平坦で、滑らかな関数 $f$ とともに

$$
\operatorname{Ric}_{g_\infty(s)}
+\nabla^2 f=\frac{1}{2s}g_\infty(s)
$$

> を満たすとき、この極限を漸近縮小解とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp13-asymptotic-shrinker -->
**定義の確認**：単位球面計量を $\sigma_2$ とし、前講の円柱 $g(t)=(b-2t)\sigma_2+dy^2$（$b>0$）を用います。基点 $p=(a,0)$ に対して $q_i=p$ を選びます。定点曲線の運動項は零、曲率は $2/(b+2\tau)\le1/\tau$ なので

$$
l(p,\tau)\le\frac{1}{2\sqrt\tau}\int_0^\tau u^{-1/2}du=1.
$$

ここで $q_i=p$ が基点の条件を満たします。直線座標 $y$ をそのまま使うと直線成分は $\tau_i^{-1}dy^2$ となり零へ退化するため、新しい座標 $z$ から $y=\sqrt{\tau_i}z$ と写します。各 $\tau_i>0$ でこれは微分同相です。引き戻しでは次の関係が成り立ちます。

$$
dy=\sqrt{\tau_i}dz,\qquad \tau_i^{-1}dy^2=dz^2.
$$

球面座標を変えず、同じ写像を全時刻で使うと

$$
g_i(s)=(b/\tau_i+2s)\sigma_2+dz^2
\longrightarrow 2s\sigma_2+dz^2.
$$

係数が正の時間区間では全階の微分も収束します。[勾配 Ricci soliton の定義](../../RFL/RFL15/index.md#def-rfl15-gradient-soliton) のテンソル方程式を積の各方向で検査します。[積の曲率](../../RCG/RCG1/index.md#ref-rcg1-product-curvature) と [定断面曲率空間の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) から球面方向の Ricci テンソルは $\sigma_2$、直線・混合方向は零です。$f(z,s)=z^2/(4s)+1$ は $s>0$ で滑らかで、積接続では球面方向・混合方向の Hessian は零、固定した $s$ で $\partial_z^2 f=1/(2s)$ です。従って任意の接ベクトルに対してテンソルの和は

$$
\operatorname{Ric}+\nabla^2 f=\sigma_2+(2s)^{-1}dz^2
=\frac{g_\infty(s)}{2s}.
$$

となります。スカラー曲率は $1/s>0$ で、非平坦性も確認できます。
<!-- definition-example-end -->

この定義は部分列の存在を問題にしており、全ての選択で同じ極限になるとは要求していません。

## 3. 小さい簡約距離から縮小極限を得る

以下の解析的入力は Kleiner–Lott, *Notes on Perelman's papers*, Geometry & Topology 12 (2008), §24、式(25.5)、Proposition 39.1 の証明（pp.2671–2673、式(39.6)）に従います。論文では簡約体積の規格化が $(4\pi)^{3/2}$ 倍異なるため、ここでは [Perelmanの簡約体積](../PCP9/index.md#def-pcp9-reduced-volume) の規格化を使います。

- 完備・古代・非負曲率作用素・各有限時間区間で曲率有界・全尺度κ非崩壊の下で、簡約距離は正時間で局所 Lipschitz であり、各 $\tau>0$ に $q(\tau)$ があり $0\le l(q(\tau),\tau)\le3/2$。
- 同じ仮定の下で、ある有限定数 $C$ により $\tau R\le Cl$、$\tau|\nabla l|^2\le Cl$ が成立し、簡約距離の時間微分はほとんど至る所で

$$
2\partial_\tau l=R-|\nabla l|^2-l/\tau
$$

を満たします。また正定数 $c$ で

$$
l(y,\tau)\ge c\,d_\tau(y,q(\tau))^2/\tau-5/2.
$$

- 同 Proposition 39.1 の極限通過の議論では、規格化後の簡約距離が局所一様に収束し、簡約密度の分布不等式が極限でも成立します。簡約体積が一定の場合、極限の簡約密度を表す正値関数は共役熱方程式の弱解となり、放物型正則性から滑らかとなります。さらに同論文の式(24.8)の等号から、極限の関数 $f$ に対し $s(2\Delta f-|\nabla f|^2+R)+f-3=0$ を得ます。元の時刻0を含まない極限に新しい基点からの簡約距離を仮定する必要はありません。

これらの大域的な簡約距離評価と分布の極限通過を外部入力とし、その適用による局所曲率制御・コンパクト性・質量の極限を以下で追います。

<a id="thm-pcp13-asymptotic-existence"></a>

<!-- formal-statement-start -->
> **定理（漸近縮小解の存在）**
>
> 向き付けられた3次元κ解と基点 $(p,0)$ に対し、漸近縮小解が存在する。
<!-- formal-statement-end -->

小さい費用の点の周囲を規格化すると曲率が抑えられます。非崩壊により局所極限を作り、簡約体積の減少量が零へ向かうことを使います。

<!-- proof-start -->
### 証明

$T>0$ を固定し $q_T=q(T)$ とします。$\sqrt{l+\delta}$ の勾配は任意の $\delta>0$ について

$$
|\nabla\sqrt{l+\delta}|
=\frac{|\nabla l|}{2\sqrt{l+\delta}}
\le\sqrt{C/(4T)}
$$

です。最短測地線に沿って積分し $\delta\downarrow0$ とすると

$$
l(y,T)\le
\left(\sqrt{3/2}+\sqrt{C/(4T)}\,d_T(y,q_T)\right)^2.
$$

ここで空間勾配は時刻 $-\tau$ の計量で取り、$\partial_\tau$ は空間点 $y$ を固定した後退時間微分です。局所 Lipschitz 性と [Fubini の定理](../../../解析系/F0/F0-00D2C/index.md#thm-f0-00d2c-02)により、ほとんど全ての空間点で時間評価を絶対連続な関数の積分として用い、得た不等式を空間連続性で全ての点へ延長します。

時間微分の式と $R\ge0$ から $\partial_\tau l\ge-(1+C)l/(2\tau)$ です。$a=(1+C)/2$ として $\partial_\tau(\tau^a l)\ge0$ を積分すると、$T/2\le\tau\le T$ において

$$
l(y,\tau)\le(T/\tau)^a l(y,T).
$$

従って $d_T(y,q_T)\le L\sqrt T$ の領域では

$$
TR(y,\tau)\le (T/\tau)Cl(y,\tau)
\le 2^{a+1}C(\sqrt{3/2}+\sqrt C L/2)^2.
$$

非負曲率作用素の固有値の非負性から曲率テンソルのノルムはスカラー曲率以下となり、同じ上界で制御されます。$T^{-1}g$ による距離は $T^{-1/2}$ 倍、スカラー曲率は $T$ 倍なので、これは規格化した半径 $L$ の領域上の一様曲率上界です。非崩壊は放物スケール不変であり、小さい固定半径の球に適用して単射半径を下から抑えられます。Kleiner–Lott Appendix E の局所コンパクト性（同 Proposition 39.1 の適用）から、$T_i\to\infty$ の部分列について完備な滑らかな基点付き極限を得ます。

次に簡約密度の積分を考えます。基点 $q_T$ と各時刻の小費用点 $q(sT)$ の距離は同じ時刻で $O(\sqrt T)$ です。実際、時間評価に $y=q_T$ を入れると $l(q_T,sT)\le2^a(3/2)$ となり、上記の二次下界から

$$
c\,d_{sT}(q_T,q(sT))^2/(sT)
\le 2^a(3/2)+5/2.
$$

よって規格化距離で小費用点は有界距離に留まります。非負Ricci曲率の [Bishop–Gromov体積比較定理](../../RCG/RCG4/index.md#thm-rcg4-bishop-gromov) により半径 $j+1$ の球の体積は $(4\pi/3)(j+1)^3$ 以下です。小費用点を中心とした半径 $j$ から $j+1$ の殻では密度の指数は定数倍の $\exp(-cj^2/s)$ 以下です。このため積分の尾部は定数倍の

$$
\sum_{j\ge N}(j+1)^3 e^{-cj^2}
$$

で抑えられ、$N\to\infty$ で一様に零になります。局所収束で有界領域の積分を移し、尾部を足せば極限密度の総量は元の簡約体積の $\tau\to\infty$ の極限に等しくなります。実際、$dV_{g_i(s)}=T_i^{-3/2}dV_{g(-sT_i)}$ なので、$(4\pi s)^{-3/2}e^{-l(\cdot,sT_i)}dV_{g_i(s)}$ は元の $(4\pi sT_i)^{-3/2}e^{-l(\cdot,sT_i)}dV_{g(-sT_i)}$ に一致します。

簡約体積は非増加で、非負です。[簡約体積の単調性](../PCP9/index.md#thm-pcp9-monotonicity) は閉多様体について証明しましたが、ここでは非コンパクトなκ解にも適用できる Kleiner–Lott §24・Proposition 39.1 の単調性を用います。時刻 $T$ の規格化計量で小費用点を中心とする十分小さい固定半径 $\rho>0$ の球を取ります。上で得た $L=1$ の曲率上界を $K>0$ とすれば、

$$
\rho\le\min(1,K^{-1/2})
$$

のとき非崩壊が使え、体積は $\kappa\rho^3$ 以上です。球上で $l\le M=(\sqrt{3/2}+\sqrt C/2)^2$ なので、簡約体積には次の下界があります。

$$
\widetilde V(T)\ge (4\pi)^{-3/2}e^{-M}\kappa\rho^3>0.
$$

元のフローは非平坦であり、Kleiner–Lott §24 の等号剛性により簡約体積の極限は1未満です（平坦Euclid空間の規格化値は1）。

任意の $s\in(1/2,1)$ で $sT_i\to\infty$ となるので、極限の総量は $s$ に依らない同じ正の定数です。

極限の簡約密度を表す正値関数と、その後退時間での共役熱方程式を次のように書きます。

$$
u=(4\pi s)^{-3/2}e^{-f},\qquad \partial_s u=\Delta u-Ru.
$$

$\Delta$ と $\nabla$ は固定した $s$ の計量の空間作用素です。$u>0$ なので $u$ で割って、

$$
\frac{\partial_s u}{u}=-\frac{3}{2s}-\partial_s f,\qquad
\frac{\Delta u}{u}=|\nabla f|^2-\Delta f
$$

を代入すると

$$
\partial_s f=\Delta f-|\nabla f|^2+R-3/(2s).
$$

次の補助関数と作用素を使います。

$$
P=2\Delta f-|\nabla f|^2+R,\qquad H=sP+f-3,
$$

$$
\mathcal B=\partial_s-\Delta+2\nabla f\cdot\nabla.
$$

[Wの補助関数の発展式](../PCP3/index.md#prop-pcp3-p-evolution) の証明は点ごとの微分恒等式であり、閉多様体上の積分や境界条件を使っていません。従って滑らかな非コンパクト極限でも局所的に成立します。$t=-s$ として $\partial_t=-\partial_s$ を代入し、移流項を左辺に移すと（点ごとの発展式の左辺 $\partial_t P-\Delta P$ を展開し、$\partial_t P=-\partial_s P$ を使います）

$$
\mathcal BP=-2|\operatorname{Ric}+\nabla^2f|^2,\qquad
\mathcal Bf=|\nabla f|^2+R-3/(2s).
$$

従って $A=\operatorname{Ric}+\nabla^2f$ と書けば

$$
\mathcal BH=P-2s|A|^2+|\nabla f|^2+R-3/(2s).
$$

$P$ の定義を代入すると $\operatorname{tr}A=R+\Delta f$ により

$$
\mathcal BH=-2s|A|^2+2\operatorname{tr}A-3/(2s).
$$

$|g|^2=3$、$\langle A,g\rangle=\operatorname{tr}A$ を使い平方完成します。

$$
\mathcal BH=-2s|A-g/(2s)|^2.
$$

外部入力で得た $H=0$ を代入すると左辺は零です。$s>0$ なので $A=g/(2s)$ が従います。もし平坦なら、全尺度非崩壊の平坦極限は Euclid 空間です（同 Proposition 39.1 最終段落）。縮小方程式を積分すると $f=|z-z_0|^2/(4s)+c_0$ となり、$H=0$ は $c_0=0$ を与えます。Gaussian 積分から簡約体積は1となりますが、これは1未満であることと矛盾します。
<!-- proof-end -->

この議論で重要なのは局所収束だけで積分の収束を主張せず、Gaussian 型の尾部評価を別に使う点です。

## 4. 空間無限遠の体積

時間を固定します。3次元Euclid空間の球の体積は $(4\pi/3)r^3$ です。曲がった空間の球がこの三次の増大を保つか調べます。

<a id="def-pcp13-avr"></a>

<!-- formal-statement-start -->
> **定義（漸近体積比）**
>
> 完備な連結3次元Riemann多様体でRicci曲率が非負とする。任意の点 $p$ に対して

$$
\mathcal V=\lim_{r\to\infty}r^{-3}\operatorname{Vol}B(p,r)
$$

> を漸近体積比とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pcp13-avr -->
**定義の確認**：Euclid空間は完備・連結・Ricci曲率零であり、$r^{-3}\operatorname{Vol}B(p,r)=4\pi/3$ なので極限もこの値です。一方、固定時刻の円柱 $S^2(a)\times\mathbb R$ は完備・連結・Ricci曲率非負で、半径 $r$ の球は $S^2(a)\times(-r,r)$ に含まれます。球面積は $4\pi a^2$ なので

$$
0\le r^{-3}\operatorname{Vol}B(p,r)
\le8\pi a^2/r^2\to0.
$$

非コンパクトでも漸近体積比は零になり得ます。
<!-- definition-example-end -->

<a id="prop-pcp13-avr-invariance"></a>

<!-- formal-statement-start -->
> **命題（漸近体積比の不変性）**
>
> 完備連結3次元Riemann多様体でRicci曲率が非負なら漸近体積比は存在し、基点と正の定数による計量の拡大に依らない。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Bishop–Gromov体積比較定理](../../RCG/RCG4/index.md#thm-rcg4-bishop-gromov) により規格化体積は非増加で非負なので極限が存在します。$D=d(p,q)$ とすると $r>D$ に対し

$$
B(p,r-D)\subset B(q,r)\subset B(p,r+D).
$$

各体積を $r^3$ で割ったとき両端は $(1\pm D/r)^3$ と中心 $p$ の規格化体積の積です。双方が同じ極限に収束するため基点は任意です。

[計量の定数倍と球体積比](../../RCG/RCG4/index.md#prop-rcg4-volume-scaling) に尺度 $\sqrt\lambda$ を代入します。計量 $g'=\lambda g$ では $B_{g'}(p,r)=B_g(p,r/\sqrt\lambda)$、体積要素は $\lambda^{3/2}$ 倍です。従って

$$
r^{-3}\operatorname{Vol}_{g'}B_{g'}(p,r)
=(r/\sqrt\lambda)^{-3}\operatorname{Vol}_g B_g(p,r/\sqrt\lambda).
$$

$r/\sqrt\lambda\to\infty$ なので極限は変わりません。
<!-- proof-end -->

<a id="thm-pcp13-avr-zero"></a>

<!-- formal-statement-start -->
> **定理（非コンパクトκ解の漸近体積比零）**
>
> 向き付けられた非コンパクト3次元κ解の任意の時刻の漸近体積比は零である。
<!-- formal-statement-end -->

これは PCP12 で使った体積・曲率比較の証明にも必要な結果です。従ってその比較を逆向きに用いることはしません。Kleiner–Lott Proposition 41.13（p.2678）の独立の次元降下を追います。

<!-- proof-start -->
### 証明

外部入力は同論文 §41、Appendix G の無限遠での点選択・直線分裂です。以下では2次元にも同じ定義を用い、体積の規格化指数を次元 $n$ に合わせます。前命題の包含・拡大の計算も指数を $n$ に替えれば成立します。

正の漸近体積比を持つ非コンパクトκ解（次元 $n=2,3$）では、調べたい時刻 $t_0$ を [κ解の放物スケール不変性](../PCP11/index.md#prop-pcp11-scaling) の倍率1で時刻0に移しておきます。固定時刻0に $x_i\to\infty$ と $s_i>0$ があり、$Q_i=R(x_i,0)$ として

$$
s_i/d_0(p,x_i)\to0,\quad Q_i s_i^2\to\infty,\quad
R(y,0)\le 2Q_i\quad(y\in B_0(x_i,s_i))
$$

となります。さらにこれらの球の規格化極限は直線因子を持ちます（同 Proposition 41.13 が用いる §41 の漸近スカラー曲率比無限大と Appendix G の分裂、Appendix A の過去への分裂保存）。

[古代解の微分Harnack評価](../../RFL/RFL16/index.md#thm-rfl16-ancient-harnack) に $V=0$ を入れると固定点で $R_t\ge0$ です。計量 $Q_i g(t/Q_i)$ では基点曲率1、終端球の半径 $\sqrt{Q_i}s_i\to\infty$、全過去でその球の曲率は2以下です。非崩壊と局所コンパクト性により基点付き古代極限を得ます。曲率1を保つので非平坦です。任意の固定半径で曲率上界2が成立していたので、極限は全空間・全過去でも同じ上界を持ちます。

漸近体積比を $v>0$ と仮定すると、Bishop–Gromov体積比較と基点・拡大不変性により各規格化球の体積は半径 $r$ に対し $vr^n$ 以上です。固定半径で極限へ移すと極限もこの下界を持ちます。分裂した極限を $\mathbb R\times N$ とします。積球の包含より

$$
vr^n\le\operatorname{Vol}B_{\mathbb R\times N}((0,z),r)
\le2r\operatorname{Vol}_N B_N(z,r).
$$

両辺を $2r^n$ で割ると

$$
r^{-(n-1)}\operatorname{Vol}_N B_N(z,r)\ge v/2.
$$

$n=3$ なら積因子 $N$ は完備な2次元多様体で非負 Ricci 曲率を持ち、Bishop–Gromov により極限が存在するので正の2次元漸近体積比を持ちます。$n=2$ では次元1の体積比の極限を必要としません。積の曲率は $N$ の曲率であり非平坦です。

次元降下で全尺度非崩壊も保存されます。実際、$N$ の曲率条件を満たす球と時間区間に対し積の同半径球は同じ曲率条件を満たし、積の体積下界を使うと、

$$
\operatorname{Vol}_N B_N(z,r)\ge \frac{\kappa r^n}{2r}=\frac{\kappa}{2}r^{n-1}.
$$

従って積因子にも非崩壊条件が成立します。

$n=2$ なら $N$ は1次元で曲率零ですから、積の基点曲率1に矛盾します。$n=3$ なら $N$ は2次元の非平坦κ解であり、正の漸近体積比を持つという同じ問題が2次元に帰着し、先ほどの矛盾が生じます。
<!-- proof-end -->

この体積比は固定時刻の空間的な球の極限です。簡約体積の時間極限が正であることとは矛盾しません。

## 5. 演習


<a id="ex-pcp13-a01"></a>
### PCP13-A01 時間の規格化

- Level: A

$T=16$ の後退時間規格化で元の距離8、スカラー曲率 $1/4$、時刻 $t=-12$ は何に移るか。

<!-- solution-start -->
計量は $1/16$ 倍なので距離は $8/4=2$、曲率は $16/4=4$、後退時間は $s=12/16=3/4$ です。
<!-- solution-end -->


<a id="ex-pcp13-a02"></a>
### PCP13-A02 円柱の漸近体積比

- Level: A

半径2の球面と直線の積で、半径 $r$ の球の規格化体積の上界を求めよ。

<!-- solution-start -->
球面積は $16\pi$、直線区間の長さは $2r$ です。積球はその直積に含まれるので体積は $32\pi r$ 以下、規格化体積は $32\pi/r^2$ 以下です。極限は零です。
<!-- solution-end -->


<a id="ex-pcp13-a03"></a>
### PCP13-A03 基点変更

- Level: A

中心間距離3、半径10で球の包含を示し、規格化体積の比較式を書け。

<!-- solution-start -->
三角不等式から $B(p,7)\subset B(q,10)\subset B(p,13)$。体積を $10^3$ で割ると下界は $(7/10)^3$ と半径7の規格化体積の積、上界は $(13/10)^3$ と半径13の規格化体積の積です。
<!-- solution-end -->


<a id="ex-pcp13-a04"></a>
### PCP13-A04 簡約距離の時間評価

- Level: A

$C=3$、$l(y,T)=2$ とする。$\tau=T/2$ での上界を求めよ。

<!-- solution-start -->
[漸近縮小解の存在の証明](#thm-pcp13-asymptotic-existence) の時間評価で $a=(1+C)/2=2$ です。$\tau^a l$ が非減少なので $l(y,T/2)\le (T/(T/2))^2\cdot2=8$ です。
<!-- solution-end -->


<a id="ex-pcp13-b01"></a>
### PCP13-B01 球面方向と直線方向

- Level: B

$g(s)=2s\sigma_2+dz^2$ と $f=z^2/(4s)+1$ が縮小方程式を満たすことを確認せよ。

<!-- solution-start -->
[漸近縮小解の定義例](#def-pcp13-asymptotic-shrinker) と同じ積計量です。球面方向の Ricci テンソルは $\sigma_2$、直線方向は零です。積接続のため混合Hessianは零、直線成分は $\partial_z^2 f=1/(2s)$ です。和は $\sigma_2+(2s)^{-1}dz^2=g(s)/(2s)$ です。
<!-- solution-end -->


<a id="ex-pcp13-b02"></a>
### PCP13-B02 Gaussian尾部

- Level: B

$c>0$ に対して $\sum_{j\ge N}(j+1)^3e^{-cj^2}$ の尾部が零へ向かうことを示せ。

<!-- solution-start -->
隣接項の比は $((j+2)/(j+1))^3 e^{-c(2j+1)}$ で零へ収束します。十分大きな $j$ で比が $1/2$ 以下となり、尾部は初項の2倍以下です。初項も零へ向かいます。
<!-- solution-end -->


<a id="ex-pcp13-b03"></a>
### PCP13-B03 次元降下の体積

- Level: B

$\mathbb R\times N^2$ の球が $vr^3$ 以上の体積を持つとき、$N$ の規格化体積を下から抑えよ。

<!-- solution-start -->
[次元降下の体積比較](#thm-pcp13-avr-zero) で使う積距離により積球は $(-r,r)\times B_N(z,r)$ に含まれます。従って $vr^3\le 2r\operatorname{Vol}_N B_N(z,r)$。$2r^3$ で割り、$r^{-2}\operatorname{Vol}_N B_N(z,r)\ge v/2$ を得ます。
<!-- solution-end -->


<a id="ex-pcp13-c01"></a>
### PCP13-C01 二種類の極限

- Level: C

円柱 $g(t)=(4-2t)\sigma_2+dy^2$ を後退時間 $T_i\to\infty$ で規格化し、縮小解の曲率と固定時刻の漸近体積比を計算せよ。極限が一意であるという一般命題がこの計算から従うか。

<!-- solution-start -->
$y=\sqrt{T_i}z$ と置くと規格化計量は $(4/T_i+2s)\sigma_2+dz^2$。極限は $2s\sigma_2+dz^2$ でありスカラー曲率は $2/(2s)=1/s$ です。

固定時刻 $t$ の球面半径の二乗は $4-2t$ なので規格化体積は $8\pi(4-2t)/r^2$ 以下、極限は零です。この計算は円柱の特別な積構造を使用しています。[漸近縮小解の存在](#thm-pcp13-asymptotic-existence) は部分列を保証するだけで、一般の選択独立性や一意性は別の証明を要します。
<!-- solution-end -->

## 6. 次講への接続

遠い過去の縮小極限と、固定時刻の空間無限遠における分裂極限は別の構成です。次講ではκ解の構造を使い、各点の周りを円柱状・端部・閉多様体のいずれかとして制御します。

参考：[Kleiner–Lott, Notes on Perelman's papers](https://msp.org/gt/2008/12-5/gt-v12-n5-p03-p.pdf), Proposition 39.1, Definition 41.12, Proposition 41.13。Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), §11。
