# PCP5 閉多様体の局所非崩壊 I：テスト関数と対数Sobolev

## 1. 小さな球をエントロピーで検出する

前講では [mu汎関数の初期計量における有限尺度一様下界](../PCP4/index.md#thm-pcp4-uniform-lower) を得ました。今度は半径 $r$ の球の体積が $r^n$ に比べて小さいとき、その球に集中した試験関数を使って mu の上界を作ります。下界と上界が衝突すれば、そのような球は存在できません。

以下 $(M,g)$ は連結な向き付き滑らかな閉（コンパクトで境界のない）Riemann 多様体、次元 $n\ge3$ とします。点 $x$ を固定し、$d_g(x,y)$ を [Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance)、$dV_g$ を [Riemann 体積形式](../../GEO/GEO12/index.md#def-geo12-volume) による体積要素とします。開球とその体積は

$$
B(x,r)=\{y\in M:d_g(x,y)<r\},\qquad
V(r)=\int_{B(x,r)}dV_g
$$

です。$\nabla$ は点 $y$ に関する [計量勾配](../../GEO/GEO12/index.md#def-geo12-gradient)、その長さは計量 $g$ で測ります。$R$ は [スカラー曲率](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) です。$\mu(g,\tau)$ は [mu 汎関数](../PCP4/index.md#def-pcp4-mu) で、正の尺度 $\tau$ を固定して W の下限を取った値です。

尺度に対する体積の大きさは $V(r)/r^n$ で比較します。[計量の定数倍と球体積比](../../RCG/RCG4/index.md#prop-rcg4-volume-scaling) に $\lambda=1/r$、新しい半径1を代入すると、$r^{-2}g$ の単位球体積は $r^{-n}V(r)$ です。

例えば Euclid 空間では $V(r)=\omega_n r^n$（$\omega_n$ は単位球体積）なので、半径を変えてもこの比は一定です。一方、[平坦トーラスの計量と曲率の計算](../PCP4/index.md#def-pcp4-mu) と同じ局所 Euclid 計量を持つ長方形トーラスを考えます。一つの座標の周期を $\ell>0$、残りの周期を $L>2r$ とします。球内では残りの各座標の中心からの周期距離が $r$ 未満なので、それぞれ長さ $2r$ の区間に入ります。短い周期の座標は全周でも長さ $\ell$ です。体積密度は1なので

$$
V(r)\le\ell(2r)^{n-1},\qquad
\frac{V(r)}{r^n}\le2^{n-1}\frac{\ell}{r}.
$$

$r$ を固定して $\ell\downarrow0$ とすれば、曲率は零のまま体積比が零に近づきます。

## 2. 距離で切断し、二乗積分を1にする

球の内側で1、外側で0になる関数を作ります。急に0にすると勾配の費用が大きくなるので、半径 $r/2$ と $r$ の間で直線的に減らします。距離関数は [切断点集合の外での距離の滑らかさ](../../RCG/RCG2/index.md#thm-rcg2-distance-regularity) が示すように、基点や切断点（最短測地線を最短のまま延ばせなくなる点）では滑らかとは限りません。そこで [多様体上のSobolev空間](../../GA/GA2/index.md#def-ga2-sobolev) の弱微分を使います。$H^1(M)=W^{1,2}(M)$ は関数と一階弱微分が局所切断座標で二乗可積分になる空間です。[Lipschitz連続](../../../基礎科目/RA/RA2/index.md#def-ra2-lipschitz) の条件を距離空間に移し、ある定数 $L\ge0$ に対して $|u(y)-u(z)|\le Ld_g(y,z)$ がすべての $y,z\in M$ で成り立つことを用います。

<a id="lem-pcp5-cutoff"></a>

<!-- formal-statement-start -->
> **補題（距離による規格化試験関数）**
>
> 連結な向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$（$n\ge2$）と点 $x$、$r>0$ を取る。$V(s)$ を中心 $x$ の開球の体積とする。
> 次の関数を取る。

$$
\chi(y)=\max(0,\min(1,2-2d_g(x,y)/r)).
$$

> $N=\int_M\chi^2dV_g$、$v=\chi/\sqrt N$ と置くと、$v$ は非負の連続な $H^1(M)$ 関数であり、球の外では零である。

$$
\begin{gathered}
V(r/2)\le N\le V(r),\qquad \int_M v^2dV_g=1,\\
r^2\int_M|\nabla v|^2dV_g
\le 4\frac{V(r)}{V(r/2)}.
\end{gathered}
$$
<!-- formal-statement-end -->

中心付近で一定値1を取るため、規格化の分母は内球の体積で下から抑えられます。勾配は半径方向の変化率 $2/r$ で抑えられるので、分子は外球の体積で上から抑えられます。

<!-- proof-start -->
### 証明

[Riemann 距離は距離である](../../GEO/GEO12/index.md#thm-geo12-distance-metric) の第4条件を二通りに適用すると、$d_g(x,y)\le d_g(x,z)+d_g(z,y)$ と $d_g(x,z)\le d_g(x,y)+d_g(y,z)$ です。対称性と合わせて $|d_g(x,y)-d_g(x,z)|\le d_g(y,z)$ を得ます。したがって $\chi$ は距離に関して Lipschitz（差の絶対値が距離の定数倍以下）で、局所座標のコンパクトな小球上では計量の上界により Euclid 距離についても Lipschitz です。

[切断点集合の外での距離の滑らかさ](../../RCG/RCG2/index.md#thm-rcg2-distance-regularity) によって基点・切断点以外で $|\nabla d_g(x,\cdot)|=1$ です。[測地極座標の体積積分公式](../../RCG/RCG4/index.md#prop-rcg4-polar-volume) により切断点集合の体積は零です。また各固定距離の球面は極座標で半径が一つの集合なので体積零です。従って半径 $r/2,r$ の球面も除外できます。

座標上で Lipschitz 関数は座標軸に平行な線分上で絶対連続です。座標像を $z=(z^1,\ldots,z^n)$、座標表示した関数を $w$ とし、$\partial_a$ は他の座標を固定した $z^a$ による偏微分とします。各線分で一変数の部分積分を行い、他の座標で積分すると、コンパクト台の滑らかな試験関数 $\varphi$ に対して

$$
\int w\,\partial_a\varphi\,dz
=-\int (\partial_a w)\varphi\,dz
$$

が成り立ちます。これが弱微分を判定する積分恒等式です。右辺の古典微分は零集合上で任意の値を取ってよく、局所 Lipschitz 定数で有界です。有限個の滑らかな切断関数を掛けても積の微分は有界で、台はコンパクトです。したがって関数と一階弱微分は二乗可積分となり、[多様体上のSobolev空間](../../GA/GA2/index.md#def-ga2-sobolev) の定義から $\chi\in H^1(M)$ です。

弱勾配はこの弱微分から作ります。[計量勾配の座標表示](../../GEO/GEO12/index.md#prop-geo12-gradient-coordinate) と同じく、計量行列の逆行列の成分を $g^{ab}$ とすれば、第 $a$ 成分は $\sum_b g^{ab}\partial_b w$ です。滑らかな点では通常の計量勾配と一致し、零集合上の値は積分に影響しません。

球面・切断点・基点を除いたところでは連鎖律により

$$
\nabla\chi=
\begin{cases}
-(2/r)\nabla d_g(x,\cdot)&r/2<d_g(x,\cdot)<r,\\
0&\text{それ以外}.
\end{cases}
$$

内球では $\chi=1$、外球では $\chi=0$、全体で $0\le\chi\le1$ です。積分して $V(r/2)\le N\le V(r)$。内球は空でない開集合なので $N>0$ です。

規格化から $\int v^2dV_g=N/N=1$ であり、弱勾配も定数倍されます。従って

$$
\begin{aligned}
\int_M|\nabla v|^2dV_g
&=\frac{1}{N}\int_M|\nabla\chi|^2dV_g\\
&\le\frac{4V(r)}{r^2N}
\le\frac{4V(r)}{r^2V(r/2)}.
\end{aligned}
$$
<!-- proof-end -->

例えば $V(r)=8V(r/2)$ なら $r^2\int|\nabla v|^2\le32$ です。体積の絶対値が小さくても、二つの半径での体積比が制御されていれば勾配項は有界です。

## 3. 小さな台は対数積分を大きくする

前講の [規格化密度の対数積分評価](../PCP4/index.md#lem-pcp4-entropy-bound) は対数積分を上から抑え、W の下界を作りました。今は逆向きに、体積の小さい領域に支えられた確率密度の対数積分を下から抑えます。

<a id="lem-pcp5-support-entropy"></a>

<!-- formal-statement-start -->
> **補題（台の体積による対数積分の下界）**
>
> Riemann 多様体 $(M,g)$ の有限体積の可測集合 $U$ の体積を $V>0$ とする。非負の有界可測関数 $v$ が $U$ の外で零、かつ二乗積分が1であるとする。$0\log0=0$ とすると

$$
\int_M v^2\log v^2dV_g\ge-\log V.
$$

> 等号は $v^2=1/V$ が $U$ 上ほとんど至る所成立するとき、かつそのときに限る。
<!-- formal-statement-end -->

一様に質量を配っても対数積分は $-\log V$ です。さらに偏らせればこの値は増加します。

<!-- proof-start -->
### 証明

$s>0$ で $h(s)=s\log s-s+1$ と置きます。導関数は $\log s$ なので $s=1$ で最小値0を取り、それ以外では正です。$h(0)=1$ と連続延長しても非負です。

$U$ 上で $s=Vv^2$ を代入し、$V^{-1}dV_g$ で積分します。

$$
\begin{aligned}
0&\le\frac1V\int_U h(Vv^2)dV_g\\
&=\int_U v^2\log(Vv^2)dV_g-1+1\\
&=\log V+\int_U v^2\log v^2dV_g.
\end{aligned}
$$

零点での約束により展開は零点でも成立します。$h$ は1以外で正なので、積分が零になる条件は $Vv^2=1$ がほとんど至る所成立することです。
<!-- proof-end -->

体積 $1/100$ の領域に一様に質量を置くと $v^2=100$ で、対数積分は $\log100$。W ではこの項を引くので、集中は W を下げる方向に働きます。

## 4. 滑らかでない試験関数を使える理由

[mu 汎関数](../PCP4/index.md#def-pcp4-mu) は滑らかな正密度に対して定義されました。以下、$W_\tau(v)$ は密度を $v^2$ と書いた W の平方根表示です。$\|w\|_2=(\int_M|w|^2dV_g)^{1/2}$ とし、ベクトル場では絶対値の代わりに計量による長さを用います。[非負試験関数によるmuの上界](../PCP4/index.md#prop-pcp4-nonnegative-test) では滑らかな非負関数まで拡張しました。距離で作った関数にはさらに近似が必要です。

<a id="prop-pcp5-lipschitz-test"></a>

<!-- formal-statement-start -->
> **命題（Lipschitz試験関数によるmuの上界）**
>
> 空でない向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$（$n\ge2$）上の非負 Lipschitz 関数 $v$ が二乗積分1を満たすとする。連結でない場合は各連結成分で Lipschitz とする。任意の $\tau>0$ に対して

$$
\begin{aligned}
\mu(g,\tau)\le W_\tau(v)
={}&4\tau\int_M|\nabla v|^2dV_g
+\tau\int_M Rv^2dV_g\\
&-\int_M v^2\log v^2dV_g\\
&-\frac n2\log(4\pi\tau)-n.
\end{aligned}
$$

> ここで $R$ はスカラー曲率、勾配は弱勾配であり、零点では $0\log0=0$ とする。
<!-- formal-statement-end -->

近似に必要なのは関数の値と一階微分の収束です。曲率項・対数項は関数の一様収束で、勾配項は $H^1$ 収束で極限に移せます。ここで一様収束は零点を含む対数項にも必要な有界性を与えます。

<!-- proof-start -->
### 証明

連結でない場合、各連結成分は開集合であり、コンパクト性から成分は有限個です。以下の Sobolev 空間の結果は各成分に適用し、積分とノルムの二乗は成分ごとに足します。第2節と同じ弱微分の判定により $v\in H^1(M)$ です。非負の滑らかな1の分割 $\eta_i$（$\sum_i\eta_i=1$）を有限個の座標近傍に従属させます。各 $\eta_i v$ を座標に移して零延長した関数を $w_i$ とします。これはコンパクト台の非負 Lipschitz 関数です。非負の積分1の平滑化核 $\rho_\varepsilon$（台は半径 $\varepsilon$ の球内）を使って

$$
(\rho_\varepsilon*w_i)(z)
=\int_{\mathbb R^n}\rho_\varepsilon(h)w_i(z-h)\,dh
$$

と畳み込みます。ここで $z$ は評価する座標、$h$ は積分変数です。台と座標境界の距離より小さい $\varepsilon$ を選ぶと座標内に台が残り、核と関数が非負なので畳み込みも非負です。

[多様体Sobolev空間の完備性と滑らかな関数の密度](../../GA/GA2/index.md#thm-ga2-complete-density) の証明と同じ局所平滑化により、各座標で関数と弱一階微分は $L^2$ で収束します。また局所 Lipschitz 定数を $L_i$ とすれば

$$
|(\rho_\varepsilon*w_i)(z)-w_i(z)|
\le L_i\int |h|\rho_\varepsilon(h)dh
\le L_i\varepsilon
$$

です。最初の不等式では積分1の条件から $w_i(z)$ を積分の中に入れ、Lipschitz 条件 $|w_i(z-h)-w_i(z)|\le L_i|h|$ を使いました。

各平滑化を多様体へ戻して有限和 $u_\varepsilon$ を作ると、滑らかで非負、一様に $v$ に収束し、[共変微分によるSobolevノルム](../../GA/GA2/index.md#prop-ga2-intrinsic-h1) により勾配も $L^2$ で収束します。

有限体積なので一様収束は $L^2$ 収束を導きます。$L^2$ ノルムに [逆三角不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-reverse-triangle-inequality) を適用すると

$$
|a_\varepsilon-1|
=\big|\|u_\varepsilon\|_2-\|v\|_2\big|
\le\|u_\varepsilon-v\|_2
\longrightarrow0
$$

です。ただし $a_\varepsilon=\|u_\varepsilon\|_2$ です。従って小さい $\varepsilon$ では $a_\varepsilon>0$ です。$v_\varepsilon=u_\varepsilon/a_\varepsilon$ とすれば二乗積分は1です。差を

$$
v_\varepsilon-v
=a_\varepsilon^{-1}(u_\varepsilon-v)
+(a_\varepsilon^{-1}-1)v
$$

と分けます。右辺の一様ノルムは零に収束します。また $a_\varepsilon$ は空間変数によらない定数なので、弱勾配を取って

$$
\begin{aligned}
\|\nabla v_\varepsilon-\nabla v\|_2
&\le a_\varepsilon^{-1}\|\nabla u_\varepsilon-\nabla v\|_2\\
&\quad+|a_\varepsilon^{-1}-1|\|\nabla v\|_2
\longrightarrow0
\end{aligned}
$$

を得ます。

コンパクト性により $R$ は有界であり、$v_\varepsilon^2$ は共通の有界区間に入ります。$s\log s$ の連続延長はその区間で一様連続です。したがって曲率・対数の各積分は収束します。勾配項は $L^2$ ノルムの収束から収束します。

[非負試験関数によるmuの上界](../PCP4/index.md#prop-pcp4-nonnegative-test) を $v_\varepsilon$ に適用し、$\varepsilon\downarrow0$ とすれば結論です。
<!-- proof-end -->

## 5. 体積比と W の上界を結ぶ

曲率の寄与を抑えるために球の内部でスカラー曲率の上界を仮定します。下界ではありません。さらに外球と内球の体積の比を抑えられる半径を選べば、残る項は体積比の対数だけになります。

<a id="thm-pcp5-local-test-bound"></a>

<!-- formal-statement-start -->
> **定理（局所体積比によるmuの上界）**
>
> 連結な向き付き滑らかな閉 $n$ 次元 Riemann 多様体 $(M,g)$（$n\ge2$）、点 $x$、半径 $r>0$ を取る。$V(s)$ を中心 $x$ の開球体積、$R$ をスカラー曲率とする。有限定数 $K\ge0$、$D\ge1$ について

$$
R\le Kr^{-2}\quad\text{on }B(x,r),
\qquad V(r)\le D V(r/2)
$$

> が成立するなら

$$
\begin{aligned}
\mu(g,r^2)&\le\log\frac{V(r)}{r^n}+C,\\
C&=16D+K-\frac n2\log(4\pi)-n.
\end{aligned}
$$
<!-- formal-statement-end -->

勾配項は $16D$ 以下、曲率項は $K$ 以下、対数項と規格化定数を合わせると $\log(V(r)/r^n)$ が現れます。

<!-- proof-start -->
### 証明

[距離による規格化試験関数](#lem-pcp5-cutoff) の $v$ を選び、[Lipschitz試験関数によるmuの上界](#prop-pcp5-lipschitz-test) に $\tau=r^2$ を代入します。勾配項は

$$
4r^2\int_M|\nabla v|^2dV_g
\le16\frac{V(r)}{V(r/2)}\le16D.
$$

$v$ は球の外で零であり、二乗積分は1です。よって

$$
r^2\int_M Rv^2dV_g
=r^2\int_{B(x,r)}Rv^2dV_g\le K.
$$

[台の体積による対数積分の下界](#lem-pcp5-support-entropy) を $U=B(x,r)$ に適用すれば

$$
-\int_M v^2\log v^2dV_g\le\log V(r).
$$

三つの評価を合わせて

$$
\begin{aligned}
\mu(g,r^2)
&\le16D+K+\log V(r)
-\frac n2\log(4\pi r^2)-n\\
&=16D+K-\frac n2\log(4\pi)-n
+\log\frac{V(r)}{r^n}.
\end{aligned}
$$

最後は $\log(r^2)=2\log r$ を用いました。
<!-- proof-end -->

$n,K,D$ を固定した列で体積比が零に向かえば、上界は負の無限大に向かいます。逆に $\mu(g,r^2)\ge B$ なら

$$
V(r)/r^n\ge\exp(B-C)
$$

です。これが非崩壊の証明の解析的な核心です。ただし、任意の局所曲率上界球で二つの半径の体積比が一様に抑えられることを今の証明は主張していません。次講で半径の選択を行います。閉 Ricci フローにおける mu の下界には [時間単調性](../PCP4/index.md#thm-pcp4-time-comparison) と [初期計量の一様下界](../PCP4/index.md#thm-pcp4-uniform-lower) を用います。

## 6. 演習

<a id="ex-pcp5-a01"></a>
### PCP5-A01 切断関数の値

- Level: A

半径 $r$ の球に対して第2節の $\chi$ を用いる。距離 $r/4,3r/4,5r/4$ での値と、減少区間の傾きを求めよ。

<!-- solution-start -->
[距離による規格化試験関数](#lem-pcp5-cutoff) の式に距離 $s=d_g(x,y)$ を代入します。$r/4$ は内球なので1です。$3r/4$ では $2-2(3r/4)/r=1/2$。$5r/4$ では直線部分が $-1/2$ ですが最大値0を取るため0です。

減少区間では半径 $r$ を固定し、距離 $s$ を変数として

$$
\frac{d}{ds}(2-2s/r)=-2/r.
$$

点 $y$ に関する勾配は連鎖律で $-(2/r)\nabla_y d_g(x,y)$ となります。添字 $y$ は中心 $x$ を固定した空間微分を表します。距離勾配が長さ1であるところでノルムは $2/r$、それ以外の一定区間では0です。従って弱勾配ノルムの上界は $2/r$ です。
<!-- solution-end -->

<a id="ex-pcp5-a02"></a>
### PCP5-A02 規格化と勾配費用

- Level: A

$r=2$、$V(r/2)=3$、$V(r)=12$ とする。[距離による規格化試験関数](#lem-pcp5-cutoff) の $N$ の範囲と $4r^2\int|\nabla v|^2$ の上界を求めよ。

<!-- solution-start -->
[距離による規格化試験関数](#lem-pcp5-cutoff) では内球で $\chi=1$、外球の外で $\chi=0$、全体で $0\le\chi\le1$ なので $3\le N\le12$。勾配ノルムは $2/r=1$ 以下で、球の外では零なので二乗積分は12以下です。規格化後は

$$
\int_M|\nabla v|^2dV_g
=\frac1N\int_M|\nabla\chi|^2dV_g
\le\frac{12}{N}\le4.
$$

従って $4r^2\int_M|\nabla v|^2dV_g\le4\cdot4\cdot4=64$ です。
<!-- solution-end -->

<a id="ex-pcp5-a03"></a>
### PCP5-A03 一様密度の対数積分

- Level: A

体積 $1/8$ の領域に一様に二乗積分1の非負関数を置き、領域外を0とする。その値と対数積分を求めよ。

<!-- solution-start -->
領域内で定数 $a$ とすると $a^2/8=1$ から $a=\sqrt8$。対数積分は $(1/8)\cdot8\log8=\log8$。[台の体積による対数積分の下界](#lem-pcp5-support-entropy) の等号を実現します。関数が滑らかであるとは仮定していません。
<!-- solution-end -->

<a id="ex-pcp5-a04"></a>
### PCP5-A04 尺度の対数

- Level: A

$n=3$、$r=1/4$、$V(r)=1/640$ とする。$\log V(r)-(n/2)\log(4\pi r^2)$ を体積比を使って表せ。

<!-- solution-start -->
$r^3=1/64$ なので $V(r)/r^3=1/10$。また $(3/2)\log(4\pi r^2)=(3/2)\log(4\pi)+3\log r$ です。従って求める値は $-\log10-(3/2)\log(4\pi)$ です。
<!-- solution-end -->

<a id="ex-pcp5-b01"></a>
### PCP5-B01 一様密度からのずれ

- Level: B

$V>0$ とし、互いに交わらない体積 $V/2$ の二領域に質量 $3/4,1/4$ をそれぞれ一様に配置し、領域外の密度を零とする。二乗密度の対数積分と、一様密度の場合との差を求めよ。

<!-- solution-start -->
密度はそれぞれ $(3/4)/(V/2)=3/(2V)$、$1/(2V)$ です。積分は

$$
\begin{aligned}
I&=\frac34\log\frac{3}{2V}
+\frac14\log\frac1{2V}\\
&=-\log V+\frac34\log3-\log2.
\end{aligned}
$$

差は $(3/4)\log3-\log2=(1/4)\log(27/16)>0$。これは [台の体積による対数積分の下界](#lem-pcp5-support-entropy) の厳密な不等号の例です。
<!-- solution-end -->

<a id="ex-pcp5-b02"></a>
### PCP5-B02 曲率上界と符号

- Level: B

$n=3$、$R\le6/r^2$、$V(r)/V(r/2)\le8$、$V(r)/r^3=1/100$ とする。mu の上界を計算せよ。曲率の下界 $R\ge-6/r^2$ だけで同じ議論が可能か。

<!-- solution-start -->
[局所体積比によるmuの上界](#thm-pcp5-local-test-bound) に $D=8,K=6,n=3$ を入れると

$$
\mu(g,r^2)\le131-\tfrac32\log(4\pi)-\log100.
$$

定数131は $16\cdot8+6-3$ です。曲率の下界のみなら $r^2\int Rv^2\ge-6$ という逆向きの評価しか得られません。W の上界を作るには上向きの評価が必要です。
<!-- solution-end -->

<a id="ex-pcp5-b03"></a>
### PCP5-B03 規格化した近似列

- Level: B

閉多様体 $(M,g)$ 上で非負滑らかな $u_j$ が $v\in H^1(M)$ に一様収束し、$\nabla u_j\to\nabla v$ が $L^2$ で成り立つとする。$\int_M v^2dV_g=1$ とし、十分大きい $j$ で $v_j=u_j/\|u_j\|_2$ の勾配収束を直接示せ。

<!-- solution-start -->
有限体積なので一様収束から $\|u_j-v\|_2\to0$。$a_j=\|u_j\|_2$ と置きます。$u_j=(u_j-v)+v$ と $v=(v-u_j)+u_j$ に対する $L^2$ ノルムの劣加法性から、$a_j\le\|u_j-v\|_2+1$ と $1\le\|u_j-v\|_2+a_j$ を得ます。よって $|a_j-1|\le\|u_j-v\|_2$ です。十分大きい $j$ では $a_j\ge1/2$ です。

$$
\begin{aligned}
\|\nabla v_j-\nabla v\|_2
&\le a_j^{-1}\|\nabla u_j-\nabla v\|_2\\
&\quad+|a_j^{-1}-1|\|\nabla v\|_2
\longrightarrow0.
\end{aligned}
$$

このため規格化しても [Lipschitz試験関数によるmuの上界](#prop-pcp5-lipschitz-test) に必要な勾配積分の極限は変わりません。
<!-- solution-end -->

<a id="ex-pcp5-c01"></a>
### PCP5-C01 有限時間フローの条件付き体積下界

- Level: C

連結な向き付き閉 $n\ge3$ 次元多様体上の滑らかな非正規化 Ricci フローが $0\le t<T<\infty$ で与えられている。$r_0>0$、$K\ge0$、$D\ge1$ は固定された有限定数、$0<r\le r_0$ とする。$V_t(s)$ は時刻 $t$ の計量 $g(t)$ で測った中心 $x$、半径 $s$ の球体積とする。時刻 $t$ の球で $R\le K/r^2$、$V_t(r)\le D V_t(r/2)$ が成立するとき、$t,r,x$ に依存しない正の体積比下界を導け。またこの論証だけで任意の曲率上界球を扱えるか説明せよ。

<!-- solution-start -->
[muの時間単調性](../PCP4/index.md#thm-pcp4-time-comparison) に始点0、終点 $t$、尺度 $s=r^2$ を入れます。

$$
\mu(g(t),r^2)\ge\mu(g(0),r^2+t).
$$

$A=r_0^2+T$ とすれば $0<r^2+t\le A$ です。[初期計量の有限尺度一様下界](../PCP4/index.md#thm-pcp4-uniform-lower) から初期計量と $A$ にのみ依存する有限の $B$ が得られます。

一方、時刻 $t$ の計量で [局所体積比によるmuの上界](#thm-pcp5-local-test-bound) を適用します。$C=16D+K-(n/2)\log(4\pi)-n$ と置けば

$$
B\le\mu(g(t),r^2)
\le\log(V_t(r)/r^n)+C.
$$

$C$ を引いて指数を取ると $V_t(r)/r^n\ge e^{B-C}>0$。定数は初期計量、次元、$T,r_0,K,D$ に依存し、中心・時刻・個別の半径には依存しません。

ただし仮定に二半径間の体積比 $D$ が含まれています。曲率上界だけからこの仮定を消したとは言えません。適切な半径への縮小とその時の体積比の比較が次の課題です。
<!-- solution-end -->

## 7. 次講への接続

小さい台から対数積分の下界を作り、距離による試験関数で勾配の費用を抑えることで、mu の下界を球体積の下界へ翻訳できました。次講では二半径間の体積比が制御された尺度を選び、閉 Ricci フローの局所非崩壊へ進みます。

参考：Perelman, [The entropy formula for the Ricci flow and its geometric applications](https://arxiv.org/abs/math/0211159), §4.1。W による非崩壊の方法の出発点です。
