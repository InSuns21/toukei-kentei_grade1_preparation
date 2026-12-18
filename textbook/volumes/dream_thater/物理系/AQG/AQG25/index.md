# AQG25 JT＋質量なしスカラーの重力時計

[AQG10の光的境界の重力時計](../AQG10/index.md#def-aqg10-clock)では、四次元の光線の集束が時計の読みと結び付きました。[AQG24の古典データの貼り合わせ](../AQG24/index.md#prop-aqg24-overlap-frame)では、共通部分の幾何を一致させました。では、幾何の大きさを制限すると、その領域で変えられる物理データもすべて制限されるのでしょうか。

二次元のJackiw–Teitelboim（JT）重力では、計量の曲率を固定しても、物質によって別の場が変化します。この違いを具体的な光線で計算し、角のデータを固定しても残る時計の共役運動量を調べます。四次元真空重力を証明するための模型ではなく、その量子化を比較するための模型です。研究読解は [Chandrasekaran, arXiv:2611.34924v1, §2.1](https://arxiv.org/abs/2611.34924v1) の式(2.2)–(2.9)を対象とします。

## 1. 計量を固定しても変わる場

[BHI19のJT重力のdilaton場](../../BHI/BHI19/index.md#def-bhi19-dilaton)は二次元時空上の実スカラー場です。BHI19のdilatonを $D$ と書き、本講では結合定数を吸収した $\Phi=D/(8\pi G_2)$ を用います。$G_2>0$、曲率半径 $L>0$、計量符号 $(-,+)$ とします。実数値の質量なしスカラー $\varphi$ はdilatonと直接結合しない物質です。

添字 $a,b,c,d$ は二つの時空座標を走り、上下に反復する添字は和を取ります。体積要素 $\sqrt{-g}$ の中の $g$ は $\det(g_{ab})$ の略記で、$g^{ab}$ は計量行列の逆行列の成分、$R$ はスカラー曲率です。$\partial_a$ は他の座標を固定した偏微分、$\nabla_a$ は計量の共変微分、$\Box_g=g^{ab}\nabla_a\nabla_b$ とします。

境界値を固定した内部変分に用いる作用は

$$
I_{\mathrm{bulk}}=\int \sqrt{-g}\left[
\frac{\Phi}{2}(R+2/L^2)
-\frac12g^{ab}\partial_a\varphi\partial_b\varphi
\right]d^2x.
$$

[BHI19の一定負曲率の方程式](../../BHI/BHI19/index.md#prop-bhi19-curvature-eom)と[物質を含むJT計量方程式](../../BHI/BHI19/index.md#prop-bhi19-metric-eom)にこの規格化を代入します。[BHI19の物質応力テンソルの定義](../../BHI/BHI19/index.md#def-bhi19-stress-source)をこの物質作用に適用すると、物質の応力テンソルは

$$
T_{ab}=\partial_a\varphi\partial_b\varphi
-\tfrac12g_{ab}g^{cd}\partial_c\varphi\partial_d\varphi.
$$

二次元では $g^{ab}g_{ab}=2$ なので $T=g^{ab}T_{ab}=0$ です。[トレース方程式と真空のHessian形](../../BHI/BHI19/index.md#prop-bhi19-trace-hessian)を使うと、内部方程式は

$$
R=-2/L^2,\qquad
\nabla_a\nabla_b\Phi=g_{ab}\Phi/L^2-T_{ab}.
$$

物質を変分すると、境界項を除いて $\int\sqrt{-g}\,\delta\varphi\,\Box_g\varphi\,d^2x$ が残るので $\Box_g\varphi=0$ です。以下では滑らかな解を比較します。$R$ の式に物質源は現れませんが、$\Phi$ の式には $T_{ab}$ が残ります。

## 2. 時計の読みを幅から求める

曲率一定の幾何として、二次元反de Sitter時空の座標パッチ

$$
g=L^2\sec^2\sigma(-d\tau^2+d\sigma^2),
\qquad |\sigma|<\pi/2
$$

を取ります。$\tau,\sigma$ は無次元座標です。中央の空間的測地線 $\tau=0$ の端点を $S_L=(0,-s)$、$S_R=(0,s)$、$0<s<\pi/2$ とします。距離座標は $\lambda(\sigma)=L\int_0^\sigma\sec z\,dz$ で、全幅は $w=2\lambda(s)$ です。右側の過去頂点からの光線は $\tau=\sigma-s$ です。過去頂点を切り落とす空間的切断面の右端を $\lambda_c=\epsilon w/2$、$0<\epsilon<1$ とします。

光線のアフィンパラメータの原点をこの右端に置き、そこで $d\lambda/du=1$ と規格化します。この規格化によって座標を取り替えても同じ初期接ベクトルを指定できます。時計の読み $U$ は $S_R$ に到達したときの $u$ の値です。これは光線に沿った固有時（常に零）ではありません。

<a id="prop-aqg25-clock-width"></a>

<!-- formal-statement-start -->
> **命題（JT光線の時計と幅の対応）**
> 曲率半径 $L>0$ の二次元計量 $g=L^2\sec^2\sigma(-d\tau^2+d\sigma^2)$ を取る。幅 $w>0$ の対称ダイヤモンドで、切断面の外向き距離を $\lambda_c=\epsilon w/2$、$0<\epsilon<1$ とする。そこで $u=0$、$d\lambda/du=1$ と規格化したアフィン光線の角での読みは

$$
U(w)=L\frac{\sinh x-\sinh(\epsilon x)}{\cosh(\epsilon x)},
\qquad x=w/(2L).
$$

> この関数は $(0,\infty)$ から $(0,\infty)$ への滑らかな全単射で、微分は正である。
<!-- formal-statement-end -->

### 証明の見取り図

光線の[測地線方程式](../../../幾何系/GEO/GEO14/index.md#prop-geo14-geodesic-equation)からアフィンパラメータを積分します。次に切断面でその尺度を決め直し、幅による微分を評価します。

<!-- proof-start -->
### 証明

計量の非零成分は $g_{\tau\tau}=-L^2\sec^2\sigma$、$g_{\sigma\sigma}=L^2\sec^2\sigma$ です。接続係数は

$$
\Gamma^\tau_{\tau\sigma}=\Gamma^\tau_{\sigma\tau}
=\Gamma^\sigma_{\tau\tau}=\Gamma^\sigma_{\sigma\sigma}
=\tan\sigma.
$$

例えば $\Gamma^\sigma_{\tau\tau}=-\tfrac12g^{\sigma\sigma}\partial_\sigma g_{\tau\tau}=\tan\sigma$ です。点は仮のアフィンパラメータ $a$ による微分を表します。右向き光線では $\dot\tau=\dot\sigma$ なので、$\sigma$ の測地線方程式は

$$
\ddot\sigma+2\tan\sigma\,\dot\sigma^2=0
$$

です。ここで $a$ はパラメータ名で、時空添字ではありません。測地線方程式の座標表示はLorentz計量でも同じ接続の定義から成立します。積の微分により

$$
\frac{d}{da}(\sec^2\sigma\,\dot\sigma)
=\sec^2\sigma(\ddot\sigma+2\tan\sigma\,\dot\sigma^2).
$$

従って

$$
\frac{d}{da}(\sec^2\sigma\,\dot\sigma)=0.
$$

頂点 $\sigma=0$ で $a=0$、$d\lambda/da=1$ とします。連鎖律 $d\lambda/da=L\sec\sigma\,\dot\sigma$ から $\dot\sigma(0)=1/L$ です。従って保存量は $1/L$、すなわち $\dot\sigma=\cos^2\sigma/L>0$ です。光線の内部では逆関数の微分が使えるので $da/d\sigma=L\sec^2\sigma$ となり、積分して $a=L\tan\sigma$ を得ます。距離の積分から

$$
\lambda=L\log(\sec\sigma+\tan\sigma),
\quad \tan\sigma=\sinh(\lambda/L).
$$

最後の等式は $(\sec\sigma+\tan\sigma)^{-1}=\sec\sigma-\tan\sigma$ を使いました。従って $a=L\sinh(\lambda/L)$、$d\lambda/da=1/\cosh(\lambda/L)$ です。切断面で原点と尺度を変え、

$$
u=\frac{a-a(\lambda_c)}{\cosh(\lambda_c/L)}
$$

とすれば $u(\lambda_c)=0$、$d\lambda/du|_{\lambda_c}=1$ が確かめられます。$\lambda=w/2$ を代入して所望の式を得ます。左側は $\sigma$ を $-\sigma$ に反転し外向き距離を使うので同じ値です。

$x$ に関する微分を計算すると

$$
\frac{1}{L}\frac{dU}{dx}
=\frac{\cosh x\cosh(\epsilon x)
-\epsilon\sinh x\sinh(\epsilon x)-\epsilon}
{\cosh^2(\epsilon x)}.
$$

分子は $\cosh((1-\epsilon)x)+(1-\epsilon)\sinh x\sinh(\epsilon x)-\epsilon$ です。第一項は1以上、第二項は非負で、$1-\epsilon>0$ なので正です。$dU/dw=(dU/dx)/(2L)>0$。$w\downarrow0$ で $U\to0$、$x\to\infty$ では $\sinh x/\cosh(\epsilon x)\to\infty$ かつ $\tanh(\epsilon x)\leq1$ なので $U\to\infty$ です。逆関数も微分可能です。
<!-- proof-end -->

例えば $L=1$、$\epsilon=1/2$、$w=4\log 2$ とすると $x=2\log 2$、$\epsilon x=\log 2$。双曲線関数は $\sinh x=15/8$、$\sinh(\epsilon x)=3/4$、$\cosh(\epsilon x)=5/4$ なので $U=9/10$ です。曲率はどの幅でも $-2$ のままです。

## 3. 光線上の物質源

幅を変えなくてもdilatonを変えられるか調べます。光線上の接ベクトル $k^a=dx^a/du$ は $g_{ab}k^ak^b=0$ と $\nabla_k k=0$ を満たします。Hessian はスカラー場の二階共変微分です。光線に制限した場にはプライムを用い、$\Phi'(u)=d(\Phi(x(u)))/du=k^a\partial_a\Phi$ とします。座標に沿ってもう一度微分すると

$$
\Phi''=\frac{dk^b}{du}\partial_b\Phi+k^ak^b\partial_a\partial_b\Phi.
$$

Hessian の座標表示 $\nabla_a\nabla_b\Phi=\partial_a\partial_b\Phi-\Gamma^c_{ab}\partial_c\Phi$ と接ベクトルの共変微分 $(\nabla_k k)^c=dk^c/du+\Gamma^c_{ab}k^ak^b$ を代入し直すと、接続係数の項が相殺します。よって

$$
\Phi''(u)=k^ak^b\nabla_a\nabla_b\Phi+(\nabla_k k)^b\partial_b\Phi.
$$

アフィン条件により第二項が零になるので、Hessian の縮約は $\Phi''(u)$ です。$\varphi'$ にも同じ規約を用います。

<a id="prop-aqg25-dilaton-flux"></a>

<!-- formal-statement-start -->
> **命題（JT光的dilaton制約の積分解）**
> $0\leq u\leq U$ のアフィン光線上で $\varphi$ が滑らかで、$\Phi(0)=A$、$\Phi'(0)=B$ とする。JT計量方程式が成立するなら

$$
\Phi(u)=A+Bu-\int_0^u(u-v)(\varphi'(v))^2\,dv.
$$

> この式は光的制約と初期条件の一意解であり、同じ初期値の無流束解との差は非正である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[物質を含むJT計量方程式](../../BHI/BHI19/index.md#prop-bhi19-metric-eom)のHessian形を $k^ak^b$ で縮約すると計量に比例する項は消えます。応力テンソルの縮約は $(k^a\partial_a\varphi)^2$ なので $\Phi''=-(\varphi')^2$ です。一度積分して

$$
\Phi'(u)=B-\int_0^u(\varphi'(v))^2\,dv.
$$

もう一度積分する代わりに候補の積分解を微分すると、上端の係数 $u-u$ が零なのでこの一階式を得ます。さらに微分すると元の二階式となり、$u=0$ で値と微分が指定値です。二解の差は二階微分が零で初期値と初期微分も零なので恒等的に零です。$u-v\geq0$、$(\varphi')^2\geq0$ より差は非正です。
<!-- proof-end -->

例えば $\varphi(u)=qu$ なら $\Phi(U)=A+BU-q^2U^2/2$ です。$A=5,B=0,q=1,U=2$ では $\Phi(U)=3$、無流束では5です。これは光線上の制約計算です。完全な二次元解を指定するには他の成分と切断面のデータも整合させます。

物質場の内部方程式は、$\sqrt{-g}=L^2\sec^2\sigma$ と逆計量を発散表示 $\Box_g\varphi=(\sqrt{-g})^{-1}\partial_a(\sqrt{-g}g^{ab}\partial_b\varphi)$ に代入すると

$$
\Box_g\varphi=L^{-2}\cos^2\sigma(-\partial_\tau^2+\partial_\sigma^2)\varphi=0
$$

となります。

$x^\pm=\tau\pm\sigma$ と置き、$\partial_\pm$ を反対側の光的座標を固定した偏微分とします。逆変換と連鎖律による微分演算子の対応は

$$
\tau=(x^++x^-)/2,\qquad \sigma=(x^+-x^-)/2,
$$

$$
\partial_\tau=\partial_++\partial_-,\qquad
\partial_\sigma=\partial_+-\partial_-.
$$

滑らかな場では混合偏微分が交換するため、これらを二乗して差を取ると

$$
-\partial_\tau^2+\partial_\sigma^2=-4\partial_+\partial_-
$$

です。従って $\partial_+\partial_-\varphi=0$ ですから、座標長方形では $\varphi=f(x^+)+h(x^-)$ と書けます。実際、$\partial_-\partial_+\varphi=0$ から $\partial_+\varphi$ は $x^+$ だけの関数となり、積分の定数が $x^-$ の関数になります。右光線では $x^-$ が一定なので、指定された滑らかな光線プロファイルを局所的に物質方程式へ延長できます。

## 4. 角の値を固定しても残るdilaton

次は物質源まで固定します。同じ計量と物質場を持つ二つの解の差を $H=\Delta\Phi$ とすると、[JTのHessian方程式](../../BHI/BHI19/index.md#prop-bhi19-trace-hessian)から $\nabla_a\nabla_bH=g_{ab}H/L^2$ です。この差の方程式は元の解が真空でなくても成立します。

<a id="prop-aqg25-fixed-corner-mode"></a>

<!-- formal-statement-start -->
> **命題（両角固定のJT同次モード）**
> 上記の座標で連結な因果ダイヤモンドの内部と両角まで滑らかな $H$ が $\nabla_a\nabla_bH=g_{ab}H/L^2$ を満たすとする。$H(0,\pm s)=0$ なら、ある $c\in\mathbb R$ によって

$$
H=c\sin\tau\,\sec\sigma
$$

> と書ける。逆にこの形の関数は差の方程式と両角の零条件を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

三つの候補解を成分ごとに確かめます。二階方程式が値と二つの一階微分から一意に解を決めることを使って候補が全解を尽くすと示し、角の二条件を課します。

<!-- proof-start -->
### 証明

添字 $\tau,\sigma$ を付けた $H_\tau,H_{\tau\sigma}$ はそれぞれ $\partial_\tau H,\partial_\tau\partial_\sigma H$ を表します。Hessian の座標成分は $\nabla_a\nabla_b H=\partial_a\partial_b H-\Gamma^c_{ab}\partial_cH$ です。対称性により独立な三成分を取れば十分です。[時計と幅の対応](#prop-aqg25-clock-width)で求めた接続係数を使うと方程式の三成分は

$$
H_{\tau\tau}-\tan\sigma H_\sigma=-\sec^2\sigma H,
$$

$$
H_{\tau\sigma}-\tan\sigma H_\tau=0,
\qquad H_{\sigma\sigma}-\tan\sigma H_\sigma=\sec^2\sigma H.
$$

時間だけの関数 $b(\tau)$ を取り、$H=b(\tau)\sec\sigma$ と置きます。この段落のプライムは $\tau$ に関する常微分です。混合成分は $b'\sec\sigma\tan\sigma-\tan\sigma b'\sec\sigma=0$。空間成分の左辺は $b\sec\sigma(\tan^2\sigma+\sec^2\sigma)-b\sec\sigma\tan^2\sigma=b\sec^3\sigma$ です。時間成分は $b''\sec\sigma-b\sec\sigma\tan^2\sigma$ なので $b''=-b$ のとき右辺と一致します。従って $b=\cos\tau,\sin\tau$ の二解が得られます。

第三の解 $H=\tan\sigma$ では混合成分は零、時間成分は $-\tan\sigma\sec^2\sigma$、空間成分は $2\sec^2\sigma\tan\sigma-\tan\sigma\sec^2\sigma=\sec^2\sigma\tan\sigma$ です。

この三解は原点での $(H,H_\tau,H_\sigma)$ が順に $(1,0,0),(0,1,0),(0,0,1)$ です。任意の解と同じ初期三成分を持つ線形結合を作り、その差を取ります。曲線に沿って $H$ と $V_b=\partial_bH$ を追うと

$$
\frac{dH}{dt}=\dot x^a V_a,\qquad
\frac{dV_b}{dt}=\dot x^a(\Gamma^c_{ab}V_c+g_{ab}H/L^2).
$$

これは滑らかな係数を持つ線形常微分方程式です。零初期値の解は零なので連結領域内の曲線をたどれば差は零です。よって一般解は $a\cos\tau\sec\sigma+c\sin\tau\sec\sigma+b\tan\sigma$ です。

両角では $a\sec s\pm b\tan s=0$ となります。足すと $2a\sec s=0$、引くと $2b\tan s=0$。$s>0$ なので $a=b=0$ です。残る $c$ は任意で、既に三成分を確かめた解の一つです。
<!-- proof-end -->

例えば $c=2$ と $c=0$ の差は原点で値0、時間微分2です。両角で値が同じでも内部で一致するわけではありません。

## 5. 残るモードは何に共役か

値を固定した角でのブースト電荷に加え、動く切断面に対する変分を考えます。[AQG20の面積密度とブーストの角形式](../AQG20/index.md#prop-aqg20-area-boost-form)の二次元版では、角は点であり、dilatonがブーストの係数になります。

[AQG5の捩率2形式](../AQG5/index.md#def-aqg5-torsion-form)と同じ構成を内部計量 $\operatorname{diag}(-1,1)$ の二脚で行います。二脚は $g=-(e^0)^2+(e^1)^2$ を再現する余枠で、$\omega$ はその計量を保存する接続の独立なブースト成分です。一次形式では $e^0=L\sec\sigma\,d\tau$、$e^1=L\sec\sigma\,d\sigma$、$\omega=\omega^{01}=\tan\sigma\,d\tau$ です。捩率を $T^0=de^0+\omega\wedge e^1$、$T^1=de^1+\omega\wedge e^0$ とすれば、$de^0=-L\sec\sigma\tan\sigma\,d\tau\wedge d\sigma$ は $\omega\wedge e^1$ と相殺し、$de^1=0=\omega\wedge e^0$ なので両方とも零です。曲率は $d\omega=-\sec^2\sigma\,d\tau\wedge d\sigma=-e^0\wedge e^1/L^2$。一次作用の内部2形式は

$$
Y_\mu T^\mu+\Phi(d\omega+e^0\wedge e^1/L^2)
-\tfrac12d\varphi\wedge *d\varphi.
$$

$Y_\mu$ は捩率零を課す補助場、$*$ は計量と向きから定まるHodge作用素です。$\omega$ の変分で $\Phi d(\delta\omega)=d(\Phi\delta\omega)-d\Phi\wedge\delta\omega$ と分けると、内部係数から $d\Phi+Y_0e^1+Y_1e^0=0$ を得ます。同じ積の微分を $Y_\mu d(\delta e^\mu)$ に用い、物質の変分でも部分積分すると境界の1形式は

$$
\theta=Y_\mu\delta e^\mu+\Phi\delta\omega-(*d\varphi)\delta\varphi.
$$

ここで $\delta$ は解の族での変分です。角で局所枠をブーストする変分を $\delta\Gamma_i$ と記すと、接続のゲージ微分に対する境界項は、向きを含む角変数の規約で $\Phi(S_i)\delta\Gamma_i$ となります。固定角電荷ではその差は零です。以下では枠を固定した座標変位の差を直接計算します。

<a id="prop-aqg25-clock-momentum-shift"></a>

<!-- formal-statement-start -->
> **命題（固定角のdilatonモードと時計運動量の変化）**
> 上記の座標枠で $H=c\sin\tau\sec\sigma$ だけdilatonを変え、計量・物質・両角の値を変えないとする。左角から右角へ向かう初期曲線上で、幅 $w$ の変分に伴う引き戻しを比較する。ポテンシャルの差は

$$
\Delta\Theta=-\frac{c}{L}\delta w
=-\frac{c}{L U'(w)}\delta U.
$$

> 従って同じ時計値での時計共役運動量の差は $-c/(LU'(w))$ であり、実数値のdilatonを許すこの解の族では全実数を取れる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

補助場の式の $d\tau,d\sigma$ 成分を比較して

$$
\Delta Y_0=-c\sin\tau\tan\sigma/L,\qquad
\Delta Y_1=-c\cos\tau/L
$$

を得ます。初期曲線上の固定ラベルでの座標変位を $\delta\tau,\delta\sigma$ とします。引き戻しの積の微分から

$$
\delta e^0=L\sec\sigma(d\delta\tau+\tan\sigma\,\delta\sigma\,d\tau),
$$

$$
\delta e^1=L\sec\sigma(d\delta\sigma+\tan\sigma\,\delta\sigma\,d\sigma),
$$

$$
\delta\omega=\tan\sigma\,d\delta\tau+\sec^2\sigma\,\delta\sigma\,d\tau.
$$

$\Delta\theta=\Delta Y_0\delta e^0+\Delta Y_1\delta e^1+H\delta\omega$ へ代入します。$d\delta\tau$ の係数は $-c\sin\tau\sec\sigma\tan\sigma+c\sin\tau\sec\sigma\tan\sigma=0$。$d\tau$ の係数は $c\sin\tau\sec\sigma(\sec^2\sigma-\tan^2\sigma)\delta\sigma$ です。残りを加えると

$$
\Delta\theta=c\sin\tau\sec\sigma\,\delta\sigma\,d\tau
-c\cos\tau\sec\sigma\tan\sigma\,\delta\sigma\,d\sigma
-c\cos\tau\sec\sigma\,d\delta\sigma.
$$

従って $\Delta\theta=-c\,d(\cos\tau\sec\sigma\,\delta\sigma)$ です。曲線を左から右に積分すると、両角で $\tau=0$、変位は $\delta\sigma_R=\delta s$、$\delta\sigma_L=-\delta s$ なので $\Delta\Theta=-2c\sec s\,\delta s$。一方 $w=2L\int_0^s\sec z\,dz$ より $\delta w=2L\sec s\,\delta s$ です。さらに[時計と幅の対応](#prop-aqg25-clock-width)により $\delta U=U'(w)\delta w$、$U'(w)>0$ なので結論を得ます。
<!-- proof-end -->

この計算は共役運動量の差を特定しています。$c$ を独立な解のパラメータとして動かすと、解空間の外微分 $\delta$ により

$$
\delta(\Delta\Theta)=-\frac1L\delta c\wedge\delta w
=-\frac1{LU'(w)}\delta c\wedge\delta U.
$$

ここでは $L,\epsilon$ は固定です。係数が零でないため時計とこのモードの二方向は非退化な共役対をなします。絶対値はポテンシャルに加える完全変分の選択に依存し得ますが、$\delta\Theta$ の共役方向は失われません。例えば $c=0$ から $c=LU'(w)$ だけ変えると運動量の差は $-1$ です。両角のdilatonと物質を固定しても時計の位相空間が一点にはなりません。dilatonの正値制約や追加境界条件を別途課す模型では、任意の $c$ が許されるかを再確認する必要があります。

## 6. 演習

<a id="ex-aqg25-a01"></a>
### 演習 AQG25-A1：物質の跡
- Level: A
- 問題: 質量なしスカラーの応力テンソルを縮約し、光的方向での縮約との違いを示せ。

<!-- solution-start -->
**詳細解答。** $K=g^{ab}\partial_a\varphi\partial_b\varphi$ と置くと $T=K-\frac12(2)K=0$。光的 $k$ では $g_{ab}k^ak^b=0$ なので $T_{ab}k^ak^b=(k^a\partial_a\varphi)^2$ です。後者は $\varphi$ が光線上で変化すれば正になり得ます。従って跡零から物質源零とは結論できません。
<!-- solution-end -->

<a id="ex-aqg25-a02"></a>
### 演習 AQG25-A2：切断面で時計を規格化する
- Level: A
- 問題: $a=L\sinh(\lambda/L)$、切断点 $\lambda_c$ に対し $u(\lambda_c)=0$、$d\lambda/du=1$ となるアフィン変換を求めよ。

<!-- solution-start -->
**詳細解答。** $da/d\lambda=\cosh(\lambda/L)$。$u=\alpha(a-a(\lambda_c))$ とすれば $du/d\lambda|_c=\alpha\cosh(\lambda_c/L)$ です。これを1に等置して $\alpha=1/\cosh(\lambda_c/L)$。正なので向きも保存されます。
<!-- solution-end -->

<a id="ex-aqg25-a03"></a>
### 演習 AQG25-A3：線形物質プロファイル
- Level: A
- 問題: $\varphi'=2,\Phi(0)=10,\Phi'(0)=1,U=2$ の角の値と角での微分を求めよ。

<!-- solution-start -->
**詳細解答。** [光的制約の積分解](#prop-aqg25-dilaton-flux)では $\Phi''=-4$。積分して $\Phi'=1-4u$、さらに $\Phi=10+u-2u^2$。$u=2$ で $\Phi=4$、$\Phi'=-7$ です。無流束なら値12なので差は $-8$ です。
<!-- solution-end -->

<a id="ex-aqg25-a04"></a>
### 演習 AQG25-A4：固定角条件
- Level: A
- 問題: $a\cos\tau\sec\sigma+b\tan\sigma+c\sin\tau\sec\sigma$ が両角 $(0,\pm s)$ で零なら $a,b$ を求めよ。

<!-- solution-start -->
**詳細解答。** 角では $\sin0=0,\cos0=1$。二式は $a\sec s+b\tan s=0$、$a\sec s-b\tan s=0$。和と差から $2a\sec s=2b\tan s=0$。$0<s<\pi/2$ より $a=b=0$ です。$c$ の制限はありません。
<!-- solution-end -->

<a id="ex-aqg25-b01"></a>
### 演習 AQG25-B1：小さい幅の時計
- Level: B
- 問題: $L,\epsilon$ を固定し、$w\to0^+$ で $U(w)/w$ の極限を求めよ。

<!-- solution-start -->
**詳細解答。** [時計と幅の対応](#prop-aqg25-clock-width)で $x=w/(2L)$ とします。$\sinh x=x+O(x^3)$、$\sinh(\epsilon x)=\epsilon x+O(x^3)$、$\cosh(\epsilon x)=1+O(x^2)$。従って $U=L((1-\epsilon)x+O(x^3))/(1+O(x^2))=(1-\epsilon)w/2+O(w^3/L^2)$。比の極限は $(1-\epsilon)/2$ です。切断点から角までの平坦な距離と一致します。
<!-- solution-end -->

<a id="ex-aqg25-b02"></a>
### 演習 AQG25-B2：流束の位置
- Level: B
- 問題: $U>0$、非負の連続な流束 $J(v)=(\varphi'(v))^2$ が $[a,b]\subset[0,U]$ に支持を持ち、$\int J=E$ とする。同じ初期値の無流束解との差の上下界を求めよ。

<!-- solution-start -->
**詳細解答。** [光的制約の積分解](#prop-aqg25-dilaton-flux)で $\Delta\Phi(U)=-\int_a^b(U-v)J(v)\,dv$。区間内では $U-b\leq U-v\leq U-a$。非負の $J$ を掛けて積分し負号を付けると

$$
-(U-a)E\leq\Delta\Phi(U)\leq-(U-b)E.
$$

同じ $E$ の流束でも早い位置では重みが大きく、より大きく値を下げ得ます。
<!-- solution-end -->

<a id="ex-aqg25-b03"></a>
### 演習 AQG25-B3：補助場を復元する
- Level: B
- 問題: $H=c\sin\tau\sec\sigma$、$e^0=L\sec\sigma\,d\tau,e^1=L\sec\sigma\,d\sigma$ から $dH+\Delta Y_0e^1+\Delta Y_1e^0=0$ の解を求めよ。原点での値も示せ。

<!-- solution-start -->
**詳細解答。** $dH=c\cos\tau\sec\sigma\,d\tau+c\sin\tau\sec\sigma\tan\sigma\,d\sigma$。$d\tau$ の係数を零として $\Delta Y_1=-c\cos\tau/L$、$d\sigma$ から $\Delta Y_0=-c\sin\tau\tan\sigma/L$。原点では $(\Delta Y_0,\Delta Y_1)=(0,-c/L)$ です。非退化な二脚なので解は一意です。
<!-- solution-end -->

<a id="ex-aqg25-c01"></a>
### 演習 AQG25-C1：同じ時計・同じ物質・異なる運動量
- Level: C
- 問題: $0<s<\pi/2$ のダイヤモンドで物質と計量を固定した滑らかなJT解が一つ存在するとする。追加のdilaton正値条件は課さず、実数値の場を許す。両角のdilatonを保存しつつ時計運動量を任意の実数 $r$ だけ変える解を構成せよ。なぜ単に曲率の式からはこの結論が出ないか説明せよ。

<!-- solution-start -->
**詳細解答。** 同じ物質を固定すると差のHessian方程式は同次になります。[両角固定の同次モード](#prop-aqg25-fixed-corner-mode)より $H=c\sin\tau\sec\sigma$ は両角で零で、全成分の同次方程式を満たします。元の $\Phi$ に加えれば線形な計量方程式を満たし、物質の波動方程式も曲率方程式も変更されません。幅は計量の距離から求めるので同じです。[時計運動量の変化](#prop-aqg25-clock-momentum-shift)は $\Delta p_U=-c/(LU'(w))$。$U'(w)>0$ より $c=-rLU'(w)$ とすれば $\Delta p_U=r$ です。曲率方程式は計量の条件であって、dilatonのHessian方程式と境界ポテンシャルの情報を持ちません。後二者を用いなければ共役運動量の自由度は分かりません。
<!-- solution-end -->

次講ではこの自由度を波動関数の位相に反映させ、時計の範囲と物質状態を固定しても直交状態を無限個構成できることを調べます。
