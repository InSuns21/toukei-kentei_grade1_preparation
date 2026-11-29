# RCG5 単射半径・共役半径・Cheeger型下界の証明責務

前提：[RCG4](../RCG4/index.md)。

## 1. 曲率が小さくても座標が重なる

前講の [Bishop–Gromov 体積比較定理](../RCG4/index.md#thm-rcg4-bishop-gromov) の証明では、曲率を制御しても切断時刻で極座標の積分を止める必要がありました。例えば細い平坦円柱では曲率が至るところ0なのに、円周方向へ半周すると反対側から進んだ経路と合流します。幾何的コンパクト性に必要なのは、各点の周囲で重なりなく使える座標の大きさです。

以下、$(M,g)$ は連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体、$p\in M$ とします。接空間の開球を $U_a=\{v\in T_pM:|v|_g<a\}$、多様体上の開距離球を $B_g(p,a)$、その体積を $V_p(a)$ とします。[Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) により指数写像は全接空間で定義され、任意の点へ最短測地線が届きます。

[指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) は初速度を時刻1の到達点に写します。単位初速度 $u$ なら $\gamma_u(t)=\exp_p(tu)$ は弧長 $t$ で進む測地線です。

以下、$\dot\gamma_u(t)=d\gamma_u/dt$ は速度です。

$$
(d\exp_p)_v:T_pM\to T_{\exp_p(v)}M
$$

は入力 $v$ での微分（接空間 $T_pM$ をベクトル空間としてその各点の接空間と同一視）を表します。$|v|_g=\sqrt{g_p(v,v)}$ です。

指数写像が像への微分同相（滑らかな全単射で逆も滑らか）になる開球の半径の上限を調べます。一方、入力の重なりではなく微分の非可逆性だけを測る別の半径も考えます。[共役点の定義](../../GEO/GEO17/index.md#def-geo17-conjugate) と [共役点と指数写像の微分の退化](../../GEO/GEO17/index.md#thm-geo17-conjugate-exp) によれば、時刻 $t>0$ の共役点の存在は $(d\exp_p)_{tu}$ の非可逆性と同値です。

<a id="def-rcg5-injectivity-radius"></a>

<!-- formal-statement-start -->
> **定義（単射半径）**
>
> 完備 Riemann 多様体の点 $p$ における単射半径は
>
$$
i(p)=\sup\{a>0:\exp_p|_{U_a}\text{ が像への微分同相}\}
$$
>
> である。上限が無限なら $i(p)=\infty$ とする。
<!-- formal-statement-end -->

<a id="def-rcg5-conjugate-radius"></a>

<!-- formal-statement-start -->
> **定義（共役半径）**
>
> 完備 Riemann 多様体の点 $p$ における共役半径は、$p$ から出る単位速測地線上の最初の共役点までの時刻の下限
>
$$
c_{\mathrm{conj}}(p)
=\inf\{t>0:\exists u,\ |u|_g=1,\ (d\exp_p)_{tu}\text{ が非可逆}\}
$$
>
> である。集合が空なら無限大とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rcg5-injectivity-radius -->
**定義の確認**：平坦円柱。 円周長 $L>0$ の円周と実直線の積では、弧長座標を使って $M=(\mathbb R/L\mathbb Z)\times\mathbb R$ と書けます。計量は局所的に $dx^2+dy^2$ です。$p=([0],0)$ とします。計量の成分が一定なので [測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation) は局所座標で二階微分が0となる方程式です。初速度 $(x,y)$ から出る曲線 $t\mapsto([tx],ty)$ はこの方程式と初期条件を満たすため、[指数写像の定義](../../GEO/GEO14/index.md#def-geo14-exponential-map) から

$$
\exp_p(x,y)=([x],y).
$$

二つの入力 $(x,y),(x',y')$ の像が等しい条件は $y=y'$ かつ $x-x'\in L\mathbb Z$ です。ここで座標のプライムは別の入力の成分であり、微分ではありません。

半径 $a\le L/2$ の開球内では二入力の差の長さが $2a\le L$ より真に小さいので、等しい像を持つなら差は0です。

また、入力 $(x,y)$ の近くで出力側の弧長座標を $x$ の近傍から選べば、指数写像は局所的に $(x+h,y+k)\mapsto(x+h,y+k)$ と表せます。従って標準基底と局所弧長座標の基底で微分は $I_2$ です。可逆なので [逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) による滑らかな局所逆があり、上で確認した単射性によりそれらは像全体で一致します。

$a>L/2$ なら $(L/2,0)$ と $(-L/2,0)$ がともに球内に入り像が一致します。従って $i(p)=L/2$ です。
<!-- definition-example-end -->

<!-- definition-example-start: def-rcg5-conjugate-radius -->
**定義の確認**：同じ円柱では指数写像の微分は全接空間で恒等行列と表示されます。核は常に0であるため、共役半径の定義中の集合は空です。従って $c_{\mathrm{conj}}(p)=\infty$。共役半径だけでは円柱の厚みを測れません。
<!-- definition-example-end -->

一般には $0<i(p)\le c_{\mathrm{conj}}(p)$ です。正性は [指数写像の原点での微分](../../GEO/GEO14/index.md#prop-geo14-exp-smooth-origin) が恒等写像であり、逆関数定理で得られる開近傍に十分小さな開球が含まれることから従います。後半は微分同相なら微分が可逆であるためです。球面では半径 $a$ に対して両半径が $\pi a$ となります。最短経路は対蹠点で合流し、[球面の対蹠点は共役点](../../GEO/GEO17/index.md#prop-geo17-sphere-conjugate) の計算により共役半径も $\pi a$ です。単射半径の判定を次節で一般化します。

## 2. 切断時刻と単射半径

単射半径が測るのは、微分が退化する前に別の方向から到達する可能性も含めた最初の障害です。[切断時刻](../../GEO/GEO15/index.md#def-geo15-cut-time) を $c_p(u)$ と書きます。有限の切断時刻に達した点を [切断点](../../GEO/GEO15/index.md#def-geo15-cut-point-locus) と呼びます。距離の連続性からその時刻までは最短性が保たれます。

<a id="prop-rcg5-cut-radius"></a>

<!-- formal-statement-start -->
> **命題（単射半径と最近の切断点）**
>
> 完備 Riemann 多様体の点 $p$ について
>
$$
i(p)=\inf_{|u|_g=1}c_p(u).
$$
>
> $i(p)<\infty$ なら距離 $i(p)$ の切断点が存在する。また $0<a\le i(p)$ では $\exp_p|_{U_a}$ は $B_g(p,a)$ への微分同相である。
<!-- formal-statement-end -->

証明の核心は、切断前の最短初速度が一意であり、切断点に達すると一意性または微分の可逆性が失われることです。

<!-- proof-start -->
### 証明

右辺を $b$ とします。$a\le b$ なら半径 $a$ 未満の放射測地線は切断前です。[切断点集合の外での距離の滑らかさ](../RCG2/index.md#thm-rcg2-distance-regularity) の証明により最短初速度が一意かつ微分が可逆です。任意の距離 $a$ 未満の点への最短測地線は $U_a$ から来るので全射でもあります。原点でも微分は恒等写像です。局所逆をつなげると微分同相になります。

逆に $b<a$ ならある方向 $u$ に有限の $c_p(u)<a$ が存在します。時刻 $c_p(u)$ の点では同じ定理により、最短初速度が複数あるか、その最短初速度で微分が退化しています。複数の最短初速度はすべて長さ $c_p(u)$ なので $U_a$ 内で衝突します。いずれの場合も微分同相ではありません。従って $i(p)=b$ です。

有限の場合には、切断時刻が $b$ に収束する方向列を取り、対応する切断点列を $q_j$ とします。距離は切断時刻に等しいので列は有界です。[Hopf--Rinow の定理](../../GEO/GEO15/index.md#thm-geo15-hopf-rinow) によって閉距離球はコンパクトです。部分列の極限 $q$ は $d(p,q)=b>0$ を満たします。切断点集合の外は基点を除いて開であることを [RCG2 の距離の滑らかさの定理](../RCG2/index.md#thm-rcg2-distance-regularity) で示したため、$q$ も切断点です。
<!-- proof-end -->

半径 $a$ が単射半径より小さければ、球全体を一つの正規座標で扱えます。しかしこの段階では座標計量の導関数の一様な評価はまだ得られていません。

## 3. 二本の最短経路から閉じた曲線へ

二本の最短経路をつなぎ合わせて、基点へ戻る曲線を作れるかを調べます。始点と終点はともに $p$ とし、途中は単位速測地線ですが、始点と終点で速度が一致することは要求しません。閉測地線（周期的に滑らかにつながる測地線）より弱い条件を扱います。

<a id="def-rcg5-geodesic-loop"></a>

<!-- formal-statement-start -->
> **定義（測地ループ）**
>
> 点 $p$ を基点とする測地ループは、ある $L>0$ に対して単位速測地線 $\gamma:[0,L]\to M$ が $\gamma(0)=\gamma(L)=p$ を満たすものである。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rcg5-geodesic-loop -->
**定義の確認**：平坦円柱で $\gamma(t)=([t],0)$（$0\le t\le L$）を取ります。局所弧長座標で速度 $(1,0)$ のノルムは1、加速度は0です。計量成分は一定で Christoffel 記号が0なので [測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation) を満たします。従って単位速測地線です。$[L]=[0]$ から端点は一致し、長さは正の $L$ です。この例は端点の速度も一致します。
<!-- definition-example-end -->

<a id="lem-rcg5-klingenberg"></a>

<!-- formal-statement-start -->
> **補題（Klingenberg 型の単射半径と測地ループの関係）**
>
> 完備 Riemann 多様体の点 $p$ で $i(p)<c_{\mathrm{conj}}(p)$ なら、長さ $2i(p)$ の測地ループが $p$ に存在する。さらに $p$ を基点とする測地ループの長さの下限を $\ell_p$（存在しないとき無限大）とすれば
>
$$
i(p)=\min\{c_{\mathrm{conj}}(p),\ell_p/2\}.
$$
<!-- formal-statement-end -->

最近の切断点へ二本の最短経路が到達します。その終速度が反対向きでなければ、二本の逆写像を使って少し短い二経路を作れてしまいます。従って二本を折り返してつなぐと途中に角のないループになります。

<!-- proof-start -->
### 証明

$i=i(p)<c_{\mathrm{conj}}(p)$ とします。[単射半径と最近の切断点](#prop-rcg5-cut-radius) から $d(p,q)=i$ の切断点 $q$ を取ります。[切断点集合の外での距離の滑らかさ](../RCG2/index.md#thm-rcg2-distance-regularity) の同値条件と共役半径の仮定により、$q$ への相異なる単位速最短測地線 $\gamma_1,\gamma_2$ が存在します。

両初速度 $i\dot\gamma_j(0)$ で指数写像の微分は可逆です。[逆関数定理](../../../基礎科目/RA/RA6A/index.md#thm-ra6a-inverse-function) により、互いに交わらない初速度の近傍から共通の終点近傍への局所逆 $\psi_j$ が得られます。添字 $j=1,2$ は局所逆の枝を表し、各枝の放射測地線の長さを $f_j(y)=|\psi_j(y)|_g$ とします。これは切断点近傍で必ずしも距離そのものではありません。$q$ における両方の値は $i$ です。

[指数写像に関する Gauss の補題](../../GEO/GEO14/index.md#thm-geo14-gauss-lemma) によれば、$a_j=\dot\gamma_j(i)$ に対して

$$
df_j(q)[X]=g(a_j,X)
$$

です。実際 $X\in T_qM$、$v=\psi_j(q)$、$w=(d\psi_j)_q X$ とします。$|v|_g=i>0$ なのでノルムを微分でき、連鎖律と $\exp_p\circ\psi_j=\operatorname{id}$ から

$$
df_j(q)[X]=\frac{g_p(v,w)}{i},
\qquad (d\exp_p)_v w=X.
$$

また $v=i\dot\gamma_j(0)$ なので $(d\exp_p)_v v=i a_j$ です。Gauss の補題に代入すると

$$
g_p(v,w)=g_q(i a_j,X).
$$

両辺を $i$ で割れば目的の式になります。

$a_1\ne-a_2$ と仮定し、$X=-(a_1+a_2)$ を取ります。二本とも単位速なので

$$
df_j(q)[X]=-1-g(a_1,a_2)<0
$$

です。ここで $s$ は終点を動かす曲線のパラメータで、測地線の弧長 $t$ とは別です。$y(0)=q,\ y'(0)=dy/ds(0)=X$ と取れば、連鎖律により

$$
\left.\frac{d}{ds}f_j(y(s))\right|_{s=0}=df_j(q)[X]<0.
$$

従って、十分小さい $s>0$ で両方の $f_j(y(s))$ が $i$ 未満になります。しかし $\psi_1(y(s))$ と $\psi_2(y(s))$ は別々の近傍にあって相異なり、同じ点 $y(s)$ に写ります。半径 $i$ 未満での単射性に反します。

従って $a_1=-a_2$。$\gamma_1$ に $\gamma_2$ の逆向きの曲線を接続すると $q$ で速度が一致し、[測地線の初期値一意性](../../GEO/GEO14/index.md#thm-geo14-geodesic-existence) により一つの測地線になります。両端は $p$、長さは $2i$ です。

任意の長さ $L$ の測地ループの中点には、前半と後半を逆向きにした二つの長さ $L/2$ の放射測地線が到達します。これらは相異なります。もし同じなら中点で元の測地線の速度がその負と等しくなり単位速に反します。従って $i(p)\le L/2$ です。下限を取ると $i(p)\le\ell_p/2$。また $i(p)\le c_{\mathrm{conj}}(p)$ でした。両半径が等しい場合はこの二つの不等式で結論が従い、真に小さい場合は今構成したループにより $\ell_p/2\le i(p)$ となります。
<!-- proof-end -->

## 4. 体積から短いループを排除する

$K$ は各点の接二平面に対する [断面曲率](../../GEO/GEO16/index.md#def-geo16-sectional-curvature) を表し、上下界は指定した球内のすべての接二平面に対するものです。曲率上界だけなら [断面曲率上界による共役半径の評価](../../GEO/GEO18/index.md#cor-geo18-conjugate-radius) が使えます。例えば断面曲率 $K\le\Lambda$ が $B_g(p,R)$ 上で成り立ち、$\Lambda>0$ かつ $R<\pi/\sqrt{\Lambda}$ なら、長さ $R$ 未満の放射測地線はその球内を進むので共役点を持ちません。しかし短いループの排除にはもう一つの情報が必要です。

体積が小さすぎないとき短いループが存在できない理由は、指数写像を通して多様体の計量を接空間へ引き戻し、短いループを繰り返すことで生じる逆像の個数を数えることにあります。以下ではこの仕組みを定量化します。

### 引き戻した球と逆像の個数

球 $B_g(p,R)$ 上で $K\le\Lambda$ とします。$\Lambda>0$ のときはさらに

$$
R<\frac{\pi}{\sqrt{\Lambda}}
$$

とし、$\Lambda\le0$ のときは半径に制約を課しません。

共役点がないので $\exp_p$ の微分は $U_R$ で可逆です。そこで指数写像による計量の引き戻し $\widetilde g=\exp_p^*g$ を定めます。

具体的には点 $v\in U_R$ における接ベクトル $w,z\in T_vU_R\simeq T_pM$ の内積を

$$
\widetilde g_v(w,z)=g_{\exp_p(v)}((d\exp_p)_vw,(d\exp_p)_vz)
$$

で与えます。微分の線形性から対称双線形で、$w\ne0$ なら可逆性から $(d\exp_p)_v w\ne0$ となり $\widetilde g_v(w,w)>0$ です。指数写像と $g$ の滑らかさから成分も滑らかです。従って Riemann 計量になります。局所逆を持ち、曲線の速度のノルムを保存するため、指数写像はこの計量について局所等長写像です。大域的な一対一性は要求していません。

[指数写像に関する Gauss の補題](../../GEO/GEO14/index.md#thm-geo14-gauss-lemma) から半径方向の長さはそのままで角度方向と直交します。従って曲線の長さは半径の変化の絶対値以上です。原点から長さ $R$ 未満の曲線を持ち上げると、持ち上げた曲線も同じ長さを持ち、その半径が $R$ に達することはありません。局所逆で持ち上げを続けます。

開始点 $v_0$ と曲線の全長 $b$ が $|v_0|_g+b<R$ を満たせば、持ち上げは半径 $|v_0|_g+b$ の閉球に留まります。この閉球は有限次元のコンパクト集合で、$\widetilde g$ の正定値性と連続性により、そこでの計量ノルムは固定した接空間のノルムの正の定数倍以上です。有限長の曲線の末尾の長さは0へ収束するので、持ち上げの末尾も接空間のノルムについて Cauchy となり閉球内に極限を持ちます。その極限での局所逆から延長できます。

局所逆の一意性から持ち上げも一意です。

この議論はループを繰り返したときの持ち上げにも使えます。ただし、持ち上げの終点が毎回異なることは自明ではありません。例えば抽象的な被覆写像では有限回の繰り返しで出発点に戻ることもあります。

ここで必要となる局所幾何の入力は [Cheeger–Gromov–Taylor, JDG 17 (1982), §4, Lemma 4.6, p.47](https://doi.org/10.4310/jdg/1214436699) です。内容は、$p$ を中心とする半径 $R$ 未満の閉距離球がコンパクトであり、曲率と半径が直前の仮定を満たすとします。

長さ $2l>0$ の測地ループを正の整数 $N$ 回繰り返すとき、全長が

$$
2lN<R/4
$$

なら、原点から持ち上げた第1回から第 $N$ 回までの終点は互いに異なる、という補題です。

同補題では、ループとの連結によって定める局所等長写像が有限周期を持つと、持ち上げの有限軌道を巡回置換することに着目します。軌道の各点への距離二乗の和が十分小さい凸球内で一意な最小点を持つなら、この巡回置換は最小点を固定します。これは非自明な局所持ち上げが固定点を持たないことと矛盾します。長さを制限したホモトピーによる局所等長写像の構成と、正曲率上界の下での有限軌道の中心の存在・一意性は新たな幾何的入力であり、その証明は同論文 §4（Lemma 4.4–4.6）に委ねます。以下ではこの補題だけを外部入力として、逆像の個数から体積評価までを導きます。

<a id="thm-rcg5-local-injectivity"></a>

<!-- formal-statement-start -->
> **定理（Cheeger–Gromov–Taylor 型の局所単射半径下界）**
>
> 連結完備な境界なしの $n\ge2$ 次元 Riemann 多様体の点 $p$ と $r>0$ を取る。$B_g(p,8r)$ 上で断面曲率は $H\le K\le\Lambda$ とする。$\Lambda>0$ の場合は $8r<\pi/\sqrt{\Lambda}$ と仮定する。$v_H(t)$ を同次元の定断面曲率 $H$ の標準模型の半径 $t$ の球体積とする。このとき
>
$$
i(p)\ge \frac r2\frac{V_p(r)}{V_p(r)+v_H(2r)}.
$$
<!-- formal-statement-end -->

この定数は鋭さよりも証明の再現性を優先したものです。曲率上界は引き戻した計量を正定値に保ち、下界はその球の体積を制御します。短いループがあるほど一つの点に多数の逆像が必要となり、引き戻した球の体積を使い切ってしまいます。

<!-- proof-start -->
### 証明

$R=8r$ と置きます。上界と [断面曲率上界による共役半径の評価](../../GEO/GEO18/index.md#cor-geo18-conjugate-radius) により $c_{\mathrm{conj}}(p)\ge R$。$i(p)\ge r/2$ なら右辺は $r/2$ 未満なので成立します。

残る場合 $l=i(p)<r/2$ では [Klingenberg 型補題](#lem-rcg5-klingenberg) により長さ $2l$ の測地ループを取れます。$N$ を $2lN<r$ を満たす最大の非負整数とします。$l<r/2$ なので $N\ge1$ です。最大性から $2l(N+1)\ge r$ であり

$$
N\ge \frac{r}{2l}-1.
$$

$2lN<r<R/4$ ですから前述の CGT Lemma 4.6 により $p$ の相異なる $N$ 個の逆像が $U_r$ にあります。

任意の $q\in B_g(p,r)$ に対して $p$ から $q$ への最短測地線を一つ選びます。

これを各逆像から持ち上げると長さは $r$ 未満で、半径は初期半径とその長さの和より大きくならないので $U_{2r}$ 内に終点ができます。

終点が二つ一致すると、逆向きの持ち上げの一意性によって初期点も一致するため矛盾します。従って $q$ にも $U_{2r}$ 内の逆像が少なくとも $N$ 個あります。

指数写像は $U_{2r}$ 上の局所等長写像です。可算個の微分同相になる座標近傍 $W_j$ で覆い、$E_j=W_j\setminus\bigcup_{k<j}W_k$ として互いに素な可測集合に分けます。各 $E_j$ 上で変数変換すると、引き戻し計量による体積は像の体積に一致します。

各集合 $E_j$ からは高々一つの逆像が来ます。従って点 $q$ での逆像個数は

$$
\sum_{j:\,q\in\exp_p(E_j)}1
$$

です。像の体積を足し合わせると、同じ点が複数の像に含まれる場合はその個数だけ数えます。非負の和と積分を交換すれば

$$
\operatorname{Vol}_{\widetilde g}(U_{2r})
=\int_M \#\{v\in U_{2r}:\exp_p(v)=q\}\,dV_g(q)
\ge N V_p(r).
$$

次にこの左辺を上から押さえます。引き戻し計量は局所等長なので、放射方向の曲率は元の曲率と同じです。特に Ricci 曲率は $(n-1)H$ 以上です。原点からの放射座標は $U_{2r}$ 全体で重ならず、[指数写像に関する Gauss の補題](../../GEO/GEO14/index.md#thm-geo14-gauss-lemma) により半径方向の直線が最短です。

[RCG3 の Laplace 比較定理](../RCG3/index.md#thm-rcg3-laplacian-comparison) の証明は、共役点のない放射区間上の Jacobi 方程式と跡 Riccati 不等式だけを使います。ここでは局所球上で同じ初期条件 $J(0)=0,\ J'(0)=I_{n-1}$ が成立するので、完備性を引き戻した球に仮定する必要はありません。

比較関数 $s_H$ は前講と同じく

$$
s_H''+Hs_H=0,\qquad s_H(0)=0,\qquad s_H'(0)=1
$$

の解です。$J_u(t)$ は方向 $u$ に沿う [放射 Jacobi テンソル](../RCG3/index.md#def-rcg3-jacobi-tensor) で、法空間の平行正規直交基底での $(n-1)$ 次行列です。プライムは $u$ を固定した $t$ 微分です。

$J_u$ は共役点がない区間で可逆であり、$J_u(t)/t\to I_{n-1}$ なので行列式 $D(t,u)=\det J_u(t)$ は小さい正の $t$ で正、非零性と連続性から全区間で正です。[放射体積密度](../RCG4/index.md#def-rcg4-polar-density) の計算と Laplace 比較の証明を用いると

$$
(\log(D/s_H^{n-1}))'\le0,\qquad
\lim_{t\downarrow0} D/s_H^{n-1}=1.
$$

比の対数は $t$ について非増加で、原点側の極限は0です。従って $D(t,u)\le s_H(t)^{n-1}$ です。$H>0$ なら $H\le\Lambda$ なので $2r<\pi/\sqrt H$ であり、この範囲の $s_H$ は正です。[測地極座標の体積積分公式](../RCG4/index.md#prop-rcg4-polar-volume) の体積要素の計算をこの一対一の放射座標へ適用すると

$$
\operatorname{Vol}_{\widetilde g}(U_{2r})
\le \omega_{n-1}\int_0^{2r}s_H(t)^{n-1}\,dt
=v_H(2r).
$$

ここで $\omega_{n-1}$ は接空間の単位球面の面積です。以上から

$$
\left(\frac{r}{2l}-1\right)V_p(r)
\le N V_p(r)\le v_H(2r).
$$

開球の体積は正なので割り算ができます。さらに $l>0$ なので

$$
\frac r{2l}\le 1+\frac{v_H(2r)}{V_p(r)}
\quad\Longrightarrow\quad
l\ge \frac r2\frac{V_p(r)}{V_p(r)+v_H(2r)}.
$$

$l=i(p)$ であり、主張を得ます。
<!-- proof-end -->

この評価は CGT の原論文 Theorem 4.3, (4.22) に対応する、安全側に半径を制限した形です。局所曲率条件は $B_g(p,8r)$、体積条件は $B_g(p,r)$ に課しています。曲率を点 $p$ だけで確認しても適用できません。

## 5. 一様な下界と崩壊する例

<a id="cor-rcg5-uniform-injectivity"></a>

<!-- formal-statement-start -->
> **系（体積下界から一様な単射半径下界）**
>
> 連結完備で境界のない $n\ge2$ 次元 Riemann 多様体の族に共通の定数 $K_0\ge0$ と $v_*>0$ があり、各多様体で $|K|\le K_0$、指定した点 $p$ で $V_p(1)\ge v_*$ とする。$K_0=0$ なら $r=1$、$K_0>0$ なら
>
$$
r=\min\{1,\pi/(16\sqrt{K_0})\}
$$
>
> と置く。$v_{-K_0}$ を同次元の定断面曲率 $-K_0$ の模型球体積とし
>
$$
w=v_*\frac{v_{-K_0}(r)}{v_{-K_0}(1)}
$$
>
> と置けば、すべての指定点で
>
$$
i(p)\ge \frac r2\frac{w}{w+v_{-K_0}(2r)}>0.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) により、任意の単位ベクトル $u$ を含む正規直交基底 $u,e_2,\ldots,e_n$ について

$$
\operatorname{Ric}_g(u,u)
=\sum_{j=2}^n K(\operatorname{span}\{u,e_j\})
\ge -(n-1)K_0.
$$

任意のベクトルへ二次形式の斉次性で拡張すると $\operatorname{Ric}_g\ge-(n-1)K_0g$ です。

[体積下界の小半径への伝播](../RCG4/index.md#cor-rcg4-volume-lower-bound) に $k=-K_0$、大半径1、小半径 $r$ を代入すれば $V_p(r)\ge w$ です。

$r$ の選択から $K_0>0$ なら

$$
8r\le\frac{\pi}{2\sqrt{K_0}}<\frac{\pi}{\sqrt{K_0}}
$$

です。従って [局所単射半径下界](#thm-rcg5-local-injectivity) に $H=-K_0,\Lambda=K_0$ を代入できます。

$A=v_{-K_0}(2r)>0$ とすれば $x/(x+A)$ は正の $x$ で増加します。実際、$x\ge w$ なら

$$
\frac{x}{x+A}-\frac{w}{w+A}
=\frac{A(x-w)}{(x+A)(w+A)}\ge0.
$$

$x=V_p(r)$ として下界を置き換えると結論を得ます。
<!-- proof-end -->

平坦トーラス

$$
M_\varepsilon=(\mathbb R/\varepsilon\mathbb Z)\times(\mathbb R/\mathbb Z),
\qquad 0<\varepsilon<1
$$

では断面曲率は0、全体積は $\varepsilon$ です。指数写像は円柱と同じ局所[測地線方程式](../../GEO/GEO14/index.md#prop-geo14-geodesic-equation)から格子で割る写像になります。

非零格子ベクトル $(\varepsilon m,k)$（$m,k$ は整数）の長さの二乗は

$$
\varepsilon^2m^2+k^2\ge\varepsilon^2
$$

で、$(m,k)=(1,0)$ で等号です。半径 $\varepsilon/2$ 以下の開球内では差が非零格子ベクトルになることはなく、これより大きい開球では $(\pm\varepsilon/2,0)$ が衝突します。

微分は局所的に恒等写像であるため、[単射半径の定義](#def-rcg5-injectivity-radius) から単射半径は $\varepsilon/2$ です。一方、共役半径は無限大です。

$V_p(1)\le\varepsilon\to0$ なので上の系の共通体積下界が失われます。これが曲率を有界に保ったまま幾何が崩壊する最小の例です。

## 6. 演習

<a id="ex-rcg5-a01"></a>
### RCG5-A01 長方形格子のトーラス

- Level: A

平坦トーラス $\mathbb R^2/(3\mathbb Z\times 5\mathbb Z)$ の単射半径と共役半径を求めよ。

<!-- solution-start -->
第1節の [単射半径の定義例](#def-rcg5-injectivity-radius) と同じく、平坦な局所座標では測地線が直線なので、指数写像は格子による商写像で、局所微分は恒等写像です。

整数 $m,k$ がともに0ではない格子ベクトル $(3m,5k)$ の長さの二乗は $9m^2+25k^2\ge9$ であり $(m,k)=(1,0)$ で等号です。

半径 $3/2$ 以下の開球内の二点の差は長さ3未満なので非零格子ベクトルになれません。

半径が $3/2$ を超えると $(3/2,0)$ と $(-3/2,0)$ が衝突します。

従って [単射半径](#def-rcg5-injectivity-radius) は $3/2$。微分がどこでも可逆なので [共役半径](#def-rcg5-conjugate-radius) は無限大です。
<!-- solution-end -->

<a id="ex-rcg5-a02"></a>
### RCG5-A02 球面での共役半径

- Level: A

半径3の標準球面の共役半径と単射半径を求めよ。

<!-- solution-start -->
断面曲率は $1/9$ です。

法方向の [放射 Jacobi テンソル](../RCG3/index.md#def-rcg3-jacobi-tensor) の方程式は $J''+J/9=0$、初期条件は $J(0)=0,\ J'(0)=I_{n-1}$ です。$t$ は弧長でプライムは行列成分の $t$ 微分です。

$$
J(t)=3\sin(t/3)I_{n-1},\qquad
J'(t)=\cos(t/3)I_{n-1},
\qquad J''(t)=-\frac13\sin(t/3)I_{n-1}.
$$

これらを方程式と初期条件に代入するとすべて満たすため、初期値一意性によりこの $J$ が解です。法方向の行列が非可逆になる最初の正の時刻は $3\pi$ で、[球面の対蹠点は共役点](../../GEO/GEO17/index.md#prop-geo17-sphere-conjugate) の計算とも一致します。

共役半径は $3\pi$。大円の短い弧が最短で対蹠点で合流するので各方向の切断時刻も $3\pi$ です。

[単射半径と最近の切断点](#prop-rcg5-cut-radius) から単射半径も $3\pi$ です。
<!-- solution-end -->

<a id="ex-rcg5-a03"></a>
### RCG5-A03 共役点を排除する半径

- Level: A

完備多様体で $B_g(p,2)$ 上の断面曲率が $K\le1$ である。共役半径は2以上か。単射半径も2以上といえるか。

<!-- solution-start -->
時刻 $t<2$ の単位速放射測地線は長さ $t$ なので $B_g(p,2)$ に留まります。$2<\pi$ であるから [断面曲率上界による共役半径の評価](../../GEO/GEO18/index.md#cor-geo18-conjugate-radius) をこの区間に適用して $c_{\mathrm{conj}}(p)\ge2$ を得ます。円周長1の平坦円柱は曲率0なので上界を満たしますが、単射半径は $1/2$。従って単射半径2以上は導けません。
<!-- solution-end -->

<a id="ex-rcg5-a04"></a>
### RCG5-A04 局所下界の代入

- Level: A

完備二次元平坦多様体で $V_p(1)\ge\pi/2$ とする。第4節の定理で得られる単射半径下界を求めよ。

<!-- solution-start -->
$H=\Lambda=0$、$r=1$ なので半径制約はありません。模型球体積は $v_0(2)=4\pi$ です。[局所単射半径下界](#thm-rcg5-local-injectivity) と $x/(x+4\pi)$ の増加性を使うと

$$
i(p)\ge\frac12\frac{\pi/2}{\pi/2+4\pi}
=\frac1{18}.
$$

体積の仮定は下界なので、実際の単射半径はこれより大きくても構いません。
<!-- solution-end -->

<a id="ex-rcg5-b01"></a>
### RCG5-B01 ループにおける中点

- Level: B

長さ $L$ の単位速測地ループから $i(p)\le L/2$ を示せ。ループが最短であることを仮定してはならない。

<!-- solution-start -->
中点 $q=\gamma(L/2)$ を取ります。$\gamma$ の前半の初速度を $u=\dot\gamma(0)$、後半を逆向きにした初速度を $w=-\dot\gamma(L)$ とします。どちらも長さ1であり

$$
\exp_p((L/2)u)=q=\exp_p((L/2)w).
$$

$u=w$ なら [測地線の初期値一意性](../../GEO/GEO14/index.md#thm-geo14-geodesic-existence) により両方の曲線が一致します。中点で速度が $\dot\gamma(L/2)$ と $-\dot\gamma(L/2)$ になるので、これは単位速と矛盾します。従って二つの入力は異なります。任意の $a>L/2$ の開球では両入力が含まれるので指数写像は単射でなく、[単射半径の定義](#def-rcg5-injectivity-radius) から $i(p)\le L/2$ です。最短性は一度も使っていません。
<!-- solution-end -->

<a id="ex-rcg5-b02"></a>
### RCG5-B02 持ち上げの個数を下界へ変換

- Level: B

$r=1$ とし、短い測地ループの半長を $l<1/2$ とする。最大整数 $N$ を $2lN<1$ で定める。$V_p(1)\ge2$、引き戻した半径2の球の体積が高々10で、各点が少なくとも $N$ 個の逆像を持つとき $l$ の下界を求めよ。

<!-- solution-start -->
各逆像は局所等長写像で同じ体積を寄与するので、第4節の [逆像の個数による体積評価](#thm-rcg5-local-injectivity) から $N V_p(1)\le10$。体積は2以上なので $N\le5$ です。最大性により $2l(N+1)\ge1$、すなわち

$$
l\ge \frac1{2(N+1)}\ge\frac1{12}.
$$

等号 $2l(N+1)=1$ も許容されます。持ち上げが開球内にあるための条件 $2lN<1$ を弱い不等号に変えなくても結論が成立します。
<!-- solution-end -->

<a id="ex-rcg5-b03"></a>
### RCG5-B03 スケール変換

- Level: B

計量を $\widehat g=\lambda^2g$（$\lambda>0$）に変更したとき、両半径とループの長さがどう変わるか示せ。

<!-- solution-start -->
[計量の定数倍と球体積比](../RCG4/index.md#prop-rcg4-volume-scaling) で示したように Levi-Civita 接続は変化しません。従って同じ初速度で同じ時刻まで測地線を解けば指数写像は同じです。一方、接空間のノルムは $\lambda$ 倍なので

$$
U_a(\widehat g)=U_{a/\lambda}(g).
$$

微分同相となる半径の上限を取れば $i_{\widehat g}(p)=\lambda i_g(p)$。指数写像の微分が非可逆となる入力集合も同じで、各入力の長さだけ $\lambda$ 倍されるから共役半径も $\lambda$ 倍です。同じ曲線 $\gamma:[0,L_g(\gamma)]\to M$ を元の $g$ の弧長 $t$ で表せば、$\widehat g$ での速さは $\lambda$ です。長さは

$$
L_{\widehat g}(\gamma)
=\int_0^{L_g(\gamma)}\lambda|\dot\gamma(t)|_g\,dt
=\lambda L_g(\gamma).
$$

新しい弧長 $s=\lambda t$ で $\widehat\gamma(s)=\gamma(s/\lambda)$ とすれば、速度は $\dot\gamma(s/\lambda)/\lambda$ で $\widehat g$ のノルムは1です。[測地線のアフィン再パラメータ化](../../GEO/GEO14/index.md#prop-geo14-affine-reparam) により測地線のままで、端点も変わりません。
<!-- solution-end -->

<a id="ex-rcg5-c01"></a>
### RCG5-C01 基点の体積を近傍へ移す

- Level: C

完備三次元多様体で断面曲率は全域で0、$V_p(2)\ge4$ とする。$d_g(p,q)\le1$ を満たす任意の $q$ で単射半径の共通下界を求めよ。体積比較だけでは最後の結論が出ない理由も述べよ。

<!-- solution-start -->
三角不等式から $B_g(p,2)\subset B_g(q,3)$。従って $V_q(3)\ge4$ です。[Ricci 曲率の定義](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) により断面曲率0なら Ricci 曲率も0です。[体積下界の小半径への伝播](../RCG4/index.md#cor-rcg4-volume-lower-bound) を $q$、小半径1、大半径3に適用します。三次元 Euclid 球体積は $v_0(t)=4\pi t^3/3$ なので

$$
V_q(1)\ge4\frac{v_0(1)}{v_0(3)}
=\frac4{27}.
$$

次に [局所単射半径下界](#thm-rcg5-local-injectivity) に $r=1$、$H=\Lambda=0$ を入れます。半径8の球でも曲率条件は成立します。模型球体積は $v_0(2)=32\pi/3$。増加性を使うと

$$
i(q)\ge\frac12\frac{4/27}{4/27+32\pi/3}
=\frac1{2(1+72\pi)}.
$$

この値は $q$ に依存しません。体積比較そのものは球の体積の比を与える定理であり、指数写像が一対一であることを直接与えません。共役半径の評価と短いループに対する逆像の個数の評価を加えて初めて単射半径の下界へ移せます。
<!-- solution-end -->

## 7. 次の講義へ

単射半径の一様下界を得ると、各点の周囲で一定サイズの正規座標を確保できます。次講では、体積と曲率の制御を局所 Sobolev 評価および調和座標での計量の正則性へ結び付けます。

## 参考文献

- J. Cheeger, M. Gromov, M. Taylor, [Finite propagation speed, kernel estimates for functions of the Laplace operator, and the geometry of complete Riemannian manifolds](https://doi.org/10.4310/jdg/1214436699), J. Differential Geometry **17** (1982), 15–53, §4, Theorem 4.3 および Lemma 4.6（pp.46–47）。
