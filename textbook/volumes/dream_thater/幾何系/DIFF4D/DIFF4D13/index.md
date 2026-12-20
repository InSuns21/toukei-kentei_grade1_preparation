# DIFF4D13 SW変形複体・指数・expected dimension

前講では[SWスピノルの一様上界](../DIFF4D12/index.md#thm-diff4d12-spinor-bound)を得ました。今回は一つの解を少し動かすとき、何方向へ動かせるかを調べます。方程式の微分だけを取ると、物理的に同じ解を表す位相変更まで数えてしまいます。そこでゲージ方向を引き、さらに線形方程式の障害を数えます。この三つの空間の次元差は、計量や接続によらない整数になります。

以下 $M$ は閉連結向き付き滑らかなRiemann 4多様体です。Spinᶜ構造を固定し、[半スピノル束](../DIFF4D2/index.md#def-diff4d2-spinor-bundles) を $W^\pm$、[行列式線束](../DIFF4D2/index.md#def-diff4d2-det-line) を $L$ とします。$A$ は $L$ のユニタリ接続、$\psi$ は正スピノルです。

$\Omega^j(i\mathbb R)$ は虚数値滑らかな $j$ 形式の空間、$\Omega^+(i\mathbb R)$ は [自己双対2形式](../DIFF4D1/index.md#def-diff4d1-dual-forms) の虚数値版、$\Gamma(E)$ は束 $E$ の滑らかな切断の空間を表します。

$d^*=\delta$ は [余微分](../../GA/GA6/index.md#def-ga6-codifferential) です。

$c(a)$ は [Clifford作用](../DIFF4D2/index.md#def-diff4d2-clifford-action) を余接ベクトルから計量で対応する接ベクトルへ移し、複素線形に延長したものです。

複素束も実ベクトル束として扱い、内積の実部を用います。

<!-- definition-example-audit: strict -->

## 1. 解とゲージ軌道を微分する

[Seiberg–Witten方程式](../DIFF4D11/index.md#def-diff4d11-equations) の左辺を零になるように並べた写像を

$$
\mathcal F(A,\psi)=(F_A^+-q(\psi),D_A^+\psi)
$$

とします。接続を $A+ta$、スピノルを $\psi+t\phi$ と動かします。線束では $F_{A+ta}=F_A+t\,da$ です。$d^+a$ は $da$ を自己双対側に射影したものです。[Dirac作用素の接続依存性](../DIFF4D3/index.md#def-diff4d3-dirac) により

$$
D_{A+ta}^+(\psi+t\phi)
=D_A^+\psi+t(D_A^+\phi+\tfrac12c(a)\psi)
+t^2\tfrac12c(a)\phi.
$$

[SW二次写像](../DIFF4D11/index.md#def-diff4d11-quadratic) は正スピノル束のユニタリ枠において $c_+(q(\psi))=\psi\psi^*-\frac12|\psi|^2I_2$ で定まります。

$c_+$ は自己双対2形式の正スピノルへのClifford作用、$*$ を列ベクトルにつけた場合は共役転置、$I_2$ は複素2次元の恒等写像です。

微分 $dq_\psi(\phi)$ は基点 $\psi$ を固定し、実変数 $t$ について $\left.\frac{d}{dt}q(\psi+t\phi)\right|_{t=0}$ を取るものです。

積を展開すると

$$
(\psi+t\phi)(\psi+t\phi)^*
=\psi\psi^*+t(\phi\psi^*+\psi\phi^*)+t^2\phi\phi^*.
$$

$$
|\psi+t\phi|^2=|\psi|^2+2t\operatorname{Re}\langle\psi,\phi\rangle+t^2|\phi|^2.
$$

従って一次係数は

$$
c_+(dq_\psi(\phi))=
\phi\psi^*+\psi\phi^*-\operatorname{Re}\langle\psi,\phi\rangle I.
$$

従って方程式の微分を $Q$ とします。

一方、虚数値関数 $f$ に対し $g_t=e^{tf}$ とおきます。

$d$ は多様体上の変数についての外微分で、ここでは $t$ を固定するので $g_t^{-1}dg_t=t\,df$ です。

これを $t$ で微分して $t=0$ とする操作とは区別します。

[SW方程式のゲージ共変性](../DIFF4D11/index.md#prop-diff4d11-covariance) の作用式を微分したものが $P$ です。

<a id="def-diff4d13-complex"></a>

<!-- formal-statement-start -->
> **定義（SW変形複体）**  
> 閉連結向き付きRiemann 4多様体上の固定Spinᶜ構造のSW解 $(A,\psi)$ において、以下の実線形作用素の列を考える。

$$
0\longrightarrow E^0\xrightarrow{P}E^1
\xrightarrow{Q}E^2\longrightarrow0.
$$

> ここで $E^0=\Omega^0(i\mathbb R)$、$E^1=\Omega^1(i\mathbb R)\oplus\Gamma(W^+)$、$E^2=\Omega^+(i\mathbb R)\oplus\Gamma(W^-)$ とし、

$$
P(f)=(-2df,f\psi),
$$

$$
Q(a,\phi)=
(d^+a-dq_\psi(\phi),D_A^+\phi+\tfrac12 c(a)\psi).
$$

> $dq_\psi$ は二次写像の実微分である。合成 $QP=0$ を満たすこの列をSW変形複体とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d13-complex -->
**定義の確認**。

周期的スピン構造を持つ標準平坦4トーラス $\mathbb R^4/\mathbb Z^4$ の自明線束で自明接続 $A_0$ と $\psi=0$ を選びます。

$F_{A_0}=0$、$q(0)=0$、$D_{A_0}^+0=0$ なので [SW方程式](../DIFF4D11/index.md#def-diff4d11-equations) を満たします。

$dq_0=0$ なので $P(f)=(-2df,0)$、$Q(a,\phi)=(d^+a,D_{A_0}^+\phi)$。

任意の $f$ に対し $QP(f)=(-2(d^2f)^+,0)=(0,0)$ です。

たとえば $f=i\sin(2\pi x_1)$ は非零のゲージ方向を与えますが、その方向で方程式の一次変化は零です。
<!-- definition-example-end -->

一般の解でも $QP=0$ を確かめます。$dq_\psi(f\psi)=0$ です。実際、$\bar f=-f$ なので行列の一次係数の最初の二項が相殺し、内積の実部も零です。Dirac項は積の微分で

$$
D_A^+(f\psi)+\tfrac12 c(-2df)\psi
=fD_A^+\psi+c(df)\psi-c(df)\psi=0.
$$

曲率項も $d^+df=0$ です。解であることは最後のDirac項を零にするために使いました。

## 2. 最高階の微分がすべての方向を検出する

変形複体が楕円かどうかは、微分作用素の最高階部分で判定できます。[ASD変形複体の主記号](../DIFF4D6/index.md#thm-diff4d6-symbol) と同様に、点を固定し、主記号では微分を $i\xi$ 倍に置き換え、零階項を捨てます。記号列が完全とは最初の写像が単射、最後の写像が全射で、中間で像と核が一致することです。Fredholm作用素の意味は [ゲージ固定ASD作用素](../DIFF4D6/index.md#def-diff4d6-operator) と同じく、像が閉じて核と余核が有限次元となる有界線形作用素です。$P^*$ は実 $L^2$ 内積での形式随伴です。$P^*v=0$ はゲージ方向と直交する切片条件です。

<a id="thm-diff4d13-symbol"></a>

<!-- formal-statement-start -->
> **定理（SW変形複体の楕円性）**  
> 上記のSW変形複体の主記号列は任意の非零余接ベクトルで完全である。したがってゲージ固定作用素 $T=P^*\oplus Q$ は楕円であり、整数 $k\ge1$ に対しSobolev次数 $k$ から $k-1$ へのFredholm作用素になる。
<!-- formal-statement-end -->

### 証明の見取り図

1形式の $\xi$ に平行な成分はゲージ方向です。直交する三成分は自己双対2形式へ一対一に写ります。スピノル側はClifford作用の可逆性で処理できます。

<!-- proof-start -->
### 証明

主記号を計算すると、共通の微分の因子 $i$ を除き、最初の写像は $f\mapsto(-2\xi f,0)$、次の写像は

$$
(a,\phi)\mapsto((\xi\wedge a)^+,c(\xi)\phi).
$$

向きに適合する正規直交余標構を $\xi=|\xi|e^1$ となるよう選びます。$j=2,3,4$ に対し $v_j=(e^1\wedge e^j+*(e^1\wedge e^j))/\sqrt2$ は自己双対側の正規直交基底です。$a=\sum a_j e^j$ とおくと

$$
(\xi\wedge a)^+=\frac{|\xi|}{\sqrt2}\sum_{j=2}^4 a_j v_j.
$$

従って第一成分は全射で核は $\xi$ 方向です。[Dirac作用素の主記号](../DIFF4D3/index.md#prop-diff4d3-symbol) により $c(\xi)$ は逆写像 $-c(\xi)/|\xi|^2$ を負スピノル側に持ちます。よって第二成分は全単射です。

零階項を除いた $Q$ の核はちょうど $P$ の記号の像であり、$P$ の記号は単射です。$P^*$ の記号は共通因子を除いて $2\iota_{\xi^\sharp}$ であり、残る $a_1$ を検出します。従って $T$ の記号は可逆です。

[ASDのゲージ固定作用素の核・余核](../DIFF4D6/index.md#thm-diff4d6-fredholm) で用いた閉多様体上の楕円Fredholm定理を、今度は実階数8の入力束と実階数8の出力束の間の $T$ に適用します。像は閉じ、核・余核は有限次元です。
<!-- proof-end -->

## 3. 三つの有限次元空間

$P$ の核は解を無限小に固定する位相、$Q$ の核は一次方程式を満たす変化です。その中のゲージ方向を商にすると実質的な一次変形が残ります。最後に $Q$ の像で届かない方向が、線形方程式を解くための障害になります。

<a id="def-diff4d13-cohomology"></a>

<!-- formal-statement-start -->
> **定義（SW変形コホモロジー）**  
> 滑らかなSW解における変形複体について

$$
H^0=\ker P,\quad H^1=\ker Q/\operatorname{im}P,
$$

$$
H^2=E^2/\operatorname{im}Q
$$

> をSW変形コホモロジーとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d13-cohomology -->
**定義の確認**。

前節の平坦4トーラスの零スピノル解では、$P(f)=0$ は $df=0$ と同値で、連結性から虚数定数全体です。

よって $H^0$ は実1次元です。

$a=i\,dx_1$、$\phi=0$ は $da=0$ から $Q$ の核に入ります。

一方 $a=-2df$ なら第一座標円上の積分は零ですが、$a$ の積分は $i$ です。

従ってこの変形はゲージ方向でなく $H^1$ の非零類を与えます。

定数自己双対形式 $\eta=i(dx_1\wedge dx_2+dx_3\wedge dx_4)$ は $d^*\eta=0$ で、任意の $a$ に対し $(\eta,d^+a)_{L^2}=0$。

従って $(\eta,0)$ は非零の余核類です。
<!-- definition-example-end -->

$H^1$ と $T$ の核の対応を確かめます。

$P^*P$ は主記号 $4|\xi|^2$ の自己共役楕円作用素です。

その核は $(f,P^*Pf)=\|Pf\|^2$ により $\ker P$。

$P^*v$ はこの核に直交するため、[前節の楕円性とFredholm性の議論](#thm-diff4d13-symbol) で用いた一般楕円解析を $P^*P$ に適用すると $P^*Pf=P^*v$ を解けます。

$Qv=0$ なら $v-Pf$ は $Q$ と $P^*$ の両方の核に入ります。

この代表の差が $Pg$ なら $\|Pg\|^2=(g,P^*Pg)=0$ なので一意です。

余核は $L^2$ での随伴の核として計算します。

$T^*(f,w)=Pf+Q^*w$ で、交差項は $(QPf,w)=0$。

したがって $T^*(f,w)=0$ と $Pf=0,\ Q^*w=0$ は同値です。

楕円正則性で代表は滑らかです。

ここでは $T:H^1\to L^2$ の像を $L^2$ で直交分解します。

任意の滑らかな $w$ について $(0,w)=Tv+(f_0,w_0)$ と書き、$(f_0,w_0)\in\ker T^*$ とします。

楕円正則性から $v,f_0,w_0$ は滑らかです。

第二成分は $w=Qv+w_0$ で、$Q^*w_0=0$ です。

二つの代表の差が $Qv'$ かつ $\ker Q^*$ に属すれば、そのノルム二乗は $(v',Q^*Qv')=0$ となるので代表は一意です。

高いSobolev次数でも楕円正則性で同じ代表になります。

従って $h^j=\dim_{\mathbb R}H^j$ とすると

$$
\operatorname{ind}_{\mathbb R} T=h^1-h^0-h^2.
$$

この整数を期待次元と考えます。$h^1$ 自体とは一致しない場合があります。

## 4. 期待次元を位相不変量から求める

$C=c_1(L)^2[M]$ と略記します。

ここで二乗は第一Chern類のカップ積を基本類 $[M]$ で評価することです。

解が存在しない場合にも、任意の滑らかな配置 $(A,\psi)$ における同じ微分の式から $T=P^*\oplus Q$ は定義できます。

このとき複体条件は要求せず、主記号の可逆性と指数だけを用います。

$b_1$ は第一Betti数、$b_2^\pm$ は交叉形式の正負の慣性指数です。

$\sigma=b_2^+-b_2^-$、$\chi=2-2b_1+b_2^++b_2^-$ です。

$T$ の零階項だけを連続的に消しても主記号は変わりません。

<a id="thm-diff4d13-index"></a>

<!-- formal-statement-start -->
> **定理（SW期待次元公式）**  
> 閉連結向き付き滑らかなRiemann 4多様体 $M$ の固定Spinᶜ構造の行列式線束を $L$ とする。SW変形問題の実指数は

$$
d(L)=\frac{c_1(L)^2[M]-2\chi(M)-3\sigma(M)}4.
$$

> ここで $\chi$ はEuler標数、$\sigma$ は符号数である。解の存在や正則性を仮定せずこの指数を計算できる。
<!-- formal-statement-end -->

### 証明の見取り図

ゲージと曲率の部分は虚数値1形式の作用素、スピノル部分は複素Dirac作用素です。前者は調和形式の次元差、後者は複素指数の2倍を使います。

<!-- proof-start -->
### 証明

$T$ の零階項に $t\in[0,1]$ を掛けると、全ての $t$ で同じ可逆な主記号を持つ楕円作用素になります。Fredholm指数の連続変形不変性を使い、$t=0$ で指数を計算します。その作用素は

$$
T_0=(-2d^*,d^+)\oplus D_A^+
$$

です。係数 $-2$ は出力の第一成分の可逆な定数倍なので指数に影響しません。

$d^*a=d^+a=0$ なら $da$ は反自己双対です。[余微分の定義](../../GA/GA6/index.md#def-ga6-codifferential) を2形式に適用すると4次元では $d^*=-*d*$ です。従って

$$
d^*da=-*d(*da)=*d(da)=0.
$$

[余微分の随伴関係](../../GA/GA6/index.md#prop-ga6-adjoint) により

$$
\|da\|_2^2=(a,d^*da)_{L^2}=0.
$$

従って $da=0$。もともと $d^*a=0$ なので核は調和1形式です。逆も成り立ちます。

随伴の核は $df+(d^+)^*\eta=0$ の解です。交差項は $d^+df=0$ により零なので $df=0$ と $d^*\eta=0$ に分離します。自己双対性から後者は $d\eta=0$ も意味し、$\eta$ は調和自己双対2形式です。

[Hodge–de Rham同型](../../GA/GA6/index.md#thm-ga6-hodge-de-rham) と [調和2形式と交叉形式の慣性指数](../DIFF4D1/index.md#thm-diff4d1-betti-sign) から実指数は $b_1-1-b_2^+$ です。

[4次元Spinᶜ Dirac指数公式](../DIFF4D3/index.md#thm-diff4d3-index) の複素指数は $(C-\sigma)/8$ です。実次元は複素次元の2倍なので、直和の実指数は

$$
d(L)=b_1-1-b_2^++\frac{C-\sigma}4.
$$

[符号数とEuler標数の関係](../../TOP4D/TOP4D1/index.md#prop-top4d1-signature-relations) から $\chi+\sigma=2-2b_1+2b_2^+$。これを代入すると

$$
4d(L)=-2(\chi+\sigma)+C-\sigma
=C-2\chi-3\sigma.
$$

これで結論を得ます。
<!-- proof-end -->

複素向きの $\mathbb{CP}^2$ では $b_1=0,b_2^+=1,b_2^-=0$、従って $\chi=3,\sigma=1$ です。

[Spinᶜ構造の持ち上げ条件](../DIFF4D2/index.md#thm-diff4d2-lift-obstruction) を満たす $c_1(L)=3h$（$h^2[M]=1$）なら $C=9$、$d(L)=(9-6-3)/4=0$。

K3のスピン構造から作った $c_1(L)=0$ の場合は $b_1=0,b_2^+=3,b_2^-=19$、$\chi=24,\sigma=-16$ より $d(L)=(0-48+48)/4=0$ です。

## 5. 指数が実際の局所次元になる条件

解のゲージ同値類の空間を考えます。既約解は $\psi\not\equiv0$ の解で、[SW解の安定化群](../DIFF4D11/index.md#prop-diff4d11-stabilizer) が自明です。ここでは線形化の余核が零となる解を正則とします。これは非線形方程式の局所解集合を多様体にする条件です。

<a id="thm-diff4d13-local"></a>

<!-- formal-statement-start -->
> **定理（既約正則SW解の局所次元）**  
> 閉連結向き付きRiemann 4多様体の固定Spinᶜ構造の滑らかなSW解が $\psi\not\equiv0$ かつ $H^2=0$ を満たすなら、そのゲージ同値類の近傍の解の商は滑らかな実多様体であり、次元は $d(L)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

切片上ではゲージ方向を取り除けます。その上で線形化が全射なら陰関数定理が使えます。

<!-- proof-start -->
### 証明

整数 $k\ge3$ で $H^k$ の配置空間と $H^{k+1}$ のゲージ群を使います。

[Sobolev完備化](../DIFF4D4/index.md#def-diff4d4-sobolev-gauge) と同じ積の連続性により方程式とゲージ作用は滑らかです。

既約性から $P$ の核は零です。

実際 $df=0$ で定数となり、非零スピノルの点で $f\psi=0$ から $f=0$。

従って $P^*P:H^{k+1}\to H^{k-1}$ は楕円Fredholm定理と自己共役性から可逆です。

基準解からの差を $v$ とし、ゲージ変換後の差に $P^*$ を作用させた方程式を解きます。ゲージ指数座標での微分は $P^*P$ なので [局所Coulomb切片](../DIFF4D4/index.md#thm-diff4d4-local-slice) の陰関数定理の議論と同じく局所切片 $\ker P^*$ が得られます。

離れたゲージ変換による局所同一視も排除できます。二つの配置が基準解へ収束し $g_n$ が両者を結ぶなら、接続差の式から $g_n^{-1}dg_n\to0$ が $H^k$ で成立します。円周値写像の周期は $2\pi i$ の整数倍なので、十分大きい $n$ では全周期が零です。

従って $g_n=z_n e^{f_n}$（$f_n$ は平均零の虚数値関数）と書け、[平均零Poincaré不等式](../../GA/GA2/index.md#thm-ga2-poincare) と高階微分の評価から $f_n\to0$ が $H^{k+1}$ で成立します。

定数 $z_n$ は非零スピノルを固定する必要があるため $z_n\to1$ です。従って小さい指数座標での一意性が使えます。

$H^2=0$ から $Q$ は全射です。任意の $Qv=w$ の解を $v-P(P^*P)^{-1}P^*v$ に置き換えれば、$QP=0$ により同じ右辺を持つ切片上の解です。

よって切片に制限した方程式の微分も全射です。その核は有限次元の $H^1$ であり、Hilbert空間の直交補を持ちます。Banach空間の陰関数定理をその補空間に適用すると、解集合は核の開近傍上の滑らかなグラフになります。

滑らかな解の商に戻るため、切片上の正則性も確認します。基準解が滑らかなので、切片条件と方程式を合わせた式は

$$
Tv=N(v)
$$

と書けます。

$N$ は微分を含まない二次項です（切片条件の成分では零）。

$k\ge3$ の4次元では $H^k$ は積に閉じるので $v\in H^k$ なら $N(v)\in H^k$。

楕円正則性で $v\in H^{k+1}$ となり、繰り返すと滑らかになります。

また切片内の解列が $H^k$ で収束すると、$N$ の積の連続性と楕円評価を差に適用して順次 $H^{k+1},H^{k+2},\ldots$ でも収束します。

Sobolev埋め込みによりこれは $C^\infty$ 収束を与えます。

滑らかな配置を切片に移すSobolevゲージも、接続差の式 $dg=\frac12g(A-A')$ と滑らかな係数から逐次正則性を上げれば滑らかです。

局所ゲージ切片の一意性とこの正則性から滑らかな商も同じ局所次元です。$h^0=h^2=0$ を指数等式へ入れれば $h^1=d(L)$ です。
<!-- proof-end -->

例えば期待次元が負なら既約正則解は存在しません。しかし非正則解や可約解の存在はこの推論だけで排除できません。

## 6. 演習と詳細解答

<a id="ex-diff4d13-a1"></a>

### DIFF4D13-A1 ゲージ方向
- Level: A

局所座標 $x_1$ を用いて虚数値関数 $f=2i\sin x_1$ に対して $P(f)$ を求めよ。

<!-- solution-start -->
**詳細解答**。[変形複体](#def-diff4d13-complex) の式に $df=2i\cos x_1\,dx_1$ を代入すると $P(f)=(-4i\cos x_1\,dx_1,2i\sin x_1\psi)$ です。
<!-- solution-end -->

<a id="ex-diff4d13-a2"></a>

### DIFF4D13-A2 二次写像の微分
- Level: A

一点のユニタリ枠で $\psi=(1,0)^t,\phi=(0,1)^t$ とする。上付きの $t$ は転置（微分のパラメータではない）。$c_+(dq_\psi(\phi))$ を求めよ。

<!-- solution-start -->
**詳細解答**。[二次写像の微分を含むSW変形複体](#def-diff4d13-complex) の導入で求めた一次係数を使います。共役転置との積は

$$
\phi\psi^*=\begin{pmatrix}0&0\\1&0\end{pmatrix},\qquad
\psi\phi^*=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
$$

内積は零なので和を取れば

$$
c_+(dq_\psi(\phi))=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

この行列は共役転置で変わらず、跡は零です。
<!-- solution-end -->

<a id="ex-diff4d13-a3"></a>

### DIFF4D13-A3 主記号の核
- Level: A

向きに適合する正規直交余標構 $(e^1,e^2,e^3,e^4)$ で $\xi=e^1$、$a=i(2e^1+3e^2)$ に対し $(\xi\wedge a)^+$ を求めよ。

<!-- solution-start -->
**詳細解答**。外積は $3i e^1\wedge e^2$。[自己双対分解](../DIFF4D1/index.md#prop-diff4d1-splitting) の射影は $(1+*)/2$ なので $3i(e^1\wedge e^2+e^3\wedge e^4)/2$ です。$2ie^1$ の部分は外積で消えます。
<!-- solution-end -->

<a id="ex-diff4d13-a4"></a>

### DIFF4D13-A4 次元差
- Level: A

$h^0=1,h^1=5,h^2=2$ とする。指数を求めよ。

<!-- solution-start -->
**詳細解答**。[変形コホモロジー](#def-diff4d13-cohomology) の次元差の式から $h^1-h^0-h^2=5-1-2=2$ です。一次変形の次元5から安定化方向と障害の次元を差し引きます。
<!-- solution-end -->

<a id="ex-diff4d13-b1"></a>

### DIFF4D13-B1 射影平面の期待次元
- Level: B

複素向きの $\mathbb{CP}^2$ で $c_1(L)=5h$、$h^2[M]=1$ とする。期待次元を求めよ。

<!-- solution-start -->
**詳細解答**。$\chi=3,\sigma=1$、$C=25$ です。[SW期待次元公式](#thm-diff4d13-index) により $(25-6-3)/4=16/4=4$ です。複素Dirac指数は $(25-1)/8=3$、実指数6から形式側の $1+b_2^+=2$ を引いても4です。
<!-- solution-end -->

<a id="ex-diff4d13-b2"></a>

### DIFF4D13-B2 ホモトピー4球面
- Level: B

閉向き付き滑らかな[ホモトピー4球面](../../TOP4D/TOP4D19/index.md#def-top4d19-homotopy-four-sphere)上のSpinᶜ構造の期待次元を計算し、解の存在について言えることを述べよ。

<!-- solution-start -->
**詳細解答**。[ホモトピー4球面の分類データ](../../TOP4D/TOP4D19/index.md#prop-top4d19-sphere-data) にある球面と同じBetti数から $b_1=b_2=0,\chi=2,\sigma=0$。整数二次コホモロジーが零なので $C=0$。[SW期待次元公式](#thm-diff4d13-index) で $d=-4/4=-1$。 [局所次元定理](#thm-diff4d13-local) によれば既約正則解はないですが、非正則・可約解までは排除できず、滑らかな標準球面との同一性も決まりません。
<!-- solution-end -->

<a id="ex-diff4d13-b3"></a>

### DIFF4D13-B3 随伴の直交性
- Level: B

変形複体で $Pf+Q^*w=0$ とする。$Pf=Q^*w=0$ を導け。

<!-- solution-start -->
**詳細解答**。両辺のノルムを二乗すると $\|Pf\|^2+\|Q^*w\|^2+2(Pf,Q^*w)=0$。随伴関係と [SW変形複体の合成零](#def-diff4d13-complex) により $(Pf,Q^*w)=(QPf,w)=0$。非負の二項がともに零です。従って $f$ と $w$ は各作用素の核に入ります。
<!-- solution-end -->

<a id="ex-diff4d13-c1"></a>

### DIFF4D13-C1 平坦トーラスの実次元
- Level: C

周期的スピン構造の標準平坦4トーラス $\mathbb R^4/\mathbb Z^4$ で自明線束の自明接続 $A_0$、零スピノルの解を考える。$h^0,h^1,h^2$ を求め、期待次元と比較せよ。さらに一般の平坦接続に替えたとき、誘導スピノル接続のホロノミー（閉曲線に沿う平行移動）が非自明ならどう変わるか。

<!-- solution-start -->
**詳細解答**。

[SW変形複体](#def-diff4d13-complex) は形式側とDirac側に分かれます。

$H^0$ は虚数定数で実1次元です。

形式側の一次変形は調和1形式で実4次元。

[全スピノル束のWeitzenböck公式](../DIFF4D3/index.md#thm-diff4d3-weitzenbock) は平坦計量・平坦接続では $D_A^2=(\nabla^A)^*\nabla^A$ です。

正負どちらの半スピノル $\zeta$ でも、$D_A\zeta=0$ なら積分して $\|\nabla^A\zeta\|_2^2=0$。

逆に平行ならDirac作用素の定義から核に入ります。

自明接続では平行切断は定数切断なので正負の核は各複素2次元、実4次元です。

形式側の余核は調和自己双対2形式で実3次元。

従って自明接続では

$$
(h^0,h^1,h^2)=(1,4+4,3+4)=(1,8,7).
$$

指数は $8-1-7=0$ です。

一般の平坦接続では、周期的スピン構造の標準枠で接続差を $a$ とすると、[スピノル接続の局所式](../DIFF4D3/index.md#def-diff4d3-dirac) により接続項は $a/2$ です。

閉曲線 $\gamma:[0,1]\to M$ 上の平行切断の成分 $v(t)$ は $\frac{dv}{dt}=-\frac12 a_{\gamma(t)}(\dot\gamma(t))v(t)$ を満たします。

係数がスカラーなので積分因子で解けて、

$$
v(1)=\exp\left(-\frac12\int_\gamma a\right)v(0).
$$

従って閉曲線に沿う平行移動はこの指数因子のスカラー倍です。全ての閉曲線でこの値が1なら任意の初期値が大域的な平行切断を与え、同じ次元になります。一つでも1でないなら、そのスカラー倍で固定されるベクトルは零だけなので正負の平行切断はともに零となり $(1,4,3)$ です。後者の指数も $4-1-3=0$ です。どちらも $\chi=\sigma=C=0$ を [SW期待次元公式](#thm-diff4d13-index) に入れた値0と一致します。可約なので [局所次元定理](#thm-diff4d13-local) の仮定は満たしません。
<!-- solution-end -->

## 7. 次の問い

期待次元は位相から決まりました。次講では実際の解の商がコンパクトか、また摂動によって既約解を正則にできるかを調べます。
