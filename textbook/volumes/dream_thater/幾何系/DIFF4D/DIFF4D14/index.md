# DIFF4D14 SWモジュライのコンパクト性・摂動・正則性

前講の[SW期待次元公式](../DIFF4D13/index.md#thm-diff4d13-index) は既約正則解の近傍の次元を教えてくれました。これだけでは解が無限に遠くへ逃げないか、実際に正則になるかは分かりません。今回は自己双対曲率方程式に小さな外部項を加え、解全体を調べます。非可換ASDの場合と異なり、線束の接続差が線形方程式を満たすことが重要です。

以下 $M$ は閉連結向き付き滑らかなRiemann 4多様体、$L$ は固定Spinᶜ構造の [行列式線束](../DIFF4D2/index.md#def-diff4d2-det-line) です。

$A$ はそのユニタリ接続、$\psi$ は正スピノル、$s$ はスカラー曲率です。

$F_A^+$ は曲率の [自己双対成分](../DIFF4D1/index.md#prop-diff4d1-splitting)、$D_A^\pm$ は [Dirac作用素の正負の制限](../DIFF4D3/index.md#def-diff4d3-dirac)、$q$ は [SW二次写像](../DIFF4D11/index.md#def-diff4d11-quadratic) です。

$\|\cdot\|_p$ は $L^p$ ノルム、$W^{j,p}$ は弱微分を $j$ 階まで $L^p$ で測るSobolev空間です。

$H^j=W^{j,2}$ とします。

<!-- definition-example-audit: strict -->

## 1. 曲率方程式の右辺を動かす

[非摂動SW方程式](../DIFF4D11/index.md#def-diff4d11-equations) の曲率側に虚数値自己双対2形式 $\eta$ を足します。これは解に依存しない外部から指定する項です。$\eta=0$ は既習の場合に戻ります。滑らかな円周値関数 $g:M\to U(1)$ による [SWゲージ作用](../DIFF4D11/index.md#prop-diff4d11-covariance) は $(A,\psi)\mapsto(A-2g^{-1}dg,g\psi)$ です。同じ軌道に属する解を同一視し、配置の全ての階数の微分の一様収束で定まる $C^\infty$ 位相から商位相を入れます。すなわち商の部分集合が開であるとは、その逆像が解集合で開となることです。

<a id="def-diff4d14-moduli"></a>

<!-- formal-statement-start -->
> **定義（摂動SWモジュライ空間）**  
> 閉連結向き付きRiemann 4多様体 $M$ の固定Spinᶜ構造と滑らかな虚数値自己双対2形式 $\eta$ に対して、

$$
D_A^+\psi=0,\qquad F_A^+=q(\psi)+\eta
$$

> の滑らかな解を円周値ゲージ群の作用で割った商を $\mathcal M_\eta$ とする。商には滑らかな配置の $C^\infty$ 位相から定まる商位相を入れる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d14-moduli -->
**定義の確認**。

周期的スピン構造を持つ標準平坦4トーラス $\mathbb R^4/\mathbb Z^4$ の自明線束で $\eta=0$、$A_0$ を自明接続とします。

$D_{A_0}^+0=0$、$F_{A_0}^+=q(0)+\eta=0$ です。

第一座標を周期1とすると $g=e^{2\pi i x_1}$ は大域的な滑らかな円周値関数で、$g^{-1}dg=2\pi i\,dx_1$ です。

従って $(A_0-4\pi i\,dx_1,0)$ は異なる配置ですが、[SWゲージ共変性](../DIFF4D11/index.md#prop-diff4d11-covariance) により同じ解の軌道に属し、商の一点を与えます。
<!-- definition-example-end -->

曲率と二次写像はいずれもゲージ不変で、Dirac項は位相倍されるので固定した $\eta$ について方程式はゲージ不変です。解で線形化すると、$\eta$ は定数項なので[SW変形複体](../DIFF4D13/index.md#def-diff4d13-complex) と同じ $P,Q$ が現れます。従って指数も変わりません。

## 2. 摂動を入れてもスピノルが発散しない

前講までの評価のどこが変わるかを調べます。$u=|\psi|^2$ と置き、$\Delta=d^*d$ とします。ここで $d^*=\delta$ は [余微分](../../GA/GA6/index.md#def-ga6-codifferential) で、$\Delta$ は関数に作用する非負符号規約のLaplacianです。摂動の寄与はWeitzenböck公式の曲率項にだけ加わります。

<a id="thm-diff4d14-bound"></a>

<!-- formal-statement-start -->
> **定理（摂動SWスピノルの上界）**  
> 上記の摂動SW解について $S=\max_M\max(0,-s)$、$K=\sup_M|\eta|$ とおくと

$$
\sup_M|\psi|^2\le S+2\sqrt2 K.
$$
<!-- formal-statement-end -->

### 証明の見取り図

非摂動の四次項は正のままです。摂動項は $u$ に比例する項で上から抑えられるので、最大値の議論が再び使えます。

<!-- proof-start -->
### 証明

[Spinᶜ Weitzenböck公式](../DIFF4D3/index.md#thm-diff4d3-weitzenbock) に $F_A^+=q(\psi)+\eta$ を代入し、[SW二次写像の固有値とノルム](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) の $c_+(q(\psi))\psi=u\psi/2$ を使います。[スカラー恒等式](../DIFF4D12/index.md#prop-diff4d12-scalar-identity) と同じノルム微分により

$$
0=\tfrac12\Delta u+|\nabla^A\psi|^2
+\tfrac14 su+\tfrac14u^2
+\tfrac12\operatorname{Re}\langle\psi,c_+(\eta)\psi\rangle.
$$

一点の実自己双対形式の正規直交基底 $(v_1,v_2,v_3)$ で $\eta=i\sum_{j=1}^3 t_jv_j$ と書きます（$t_j$ は実数、$|\eta|^2=\sum_j t_j^2$）。

$c_+$ は [自己双対形式の正スピノルへのClifford作用](../DIFF4D2/index.md#prop-diff4d2-dual-action) です。

すると [二次写像のノルム計算](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) のClifford行列の二乗は $c_+(\eta)^2=2\sum_jt_j^2 I$ です。

Hermitian性から固有値の絶対値は $\sqrt2|\eta|$ であり、作用素ノルムもこの値です。

[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz) を使えば

$$
|\langle\psi,c_+(\eta)\psi\rangle|
\le|\psi|\,|c_+(\eta)\psi|
\le\sqrt2|\eta|u.
$$

従って最後の項は $-\tfrac{\sqrt2}2|\eta|u$ 以上です。

閉多様体上の滑らかな関数 $u$ は最大点 $p$ を持ちます。[非摂動の上界の証明](../DIFF4D12/index.md#thm-diff4d12-spinor-bound) と同じく、その点の正規座標では $\Delta u(p)=-\sum_{j=1}^4\partial_j^2u(p)\ge0$ です。$u(p)>0$ のとき

$$
0\ge \tfrac14u(p)(s(p)+u(p)-2\sqrt2|\eta(p)|).
$$

正の $u(p)/4$ で割ると $u(p)\le-s(p)+2\sqrt2|\eta(p)|\le S+2\sqrt2 K$。$u(p)=0$ の場合も非負性から結論が成立します。
<!-- proof-end -->

この上界と [二次写像のノルム公式](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) の $|q(\psi)|=u/(2\sqrt2)$ から

$$
|F_A^+|\le\frac{S+2\sqrt2 K}{2\sqrt2}+K.
$$

全曲率の $L^2$ ノルムも [SW曲率のL²評価](../DIFF4D12/index.md#prop-diff4d12-curvature-bound) の位相的等式 $\|F_A\|_2^2=2\|F_A^+\|_2^2-4\pi^2c_1(L)^2[M]$ で制御できます。ただしコンパクト性には接続そのものを適切なゲージで制御する必要があります。

## 3. 大域的にゲージを固定して収束させる

基準接続 $A_0$ を固定し、任意の接続を $A=A_0+a$ と書きます。

$a$ は大域的な虚数値1形式です。

[Hodge直交分解](../../GA/GA6/index.md#thm-ga6-hodge-decomposition) で $a=df+h+b$、$h$ は調和1形式、$b$ は余完全1形式とできます。

$f$ は虚数値関数です。

$g=e^{f/2}$ なら $g^{-1}dg=df/2$ なので、接続差は $a-2g^{-1}dg=h+b$ となります。

調和性から $d^*h=0$、余完全性 $b=d^*\beta$ から [余微分の二乗零](../../GA/GA6/index.md#prop-ga6-adjoint) により $d^*b=0$ です。

従って $d^*a=0$ にできます。

調和成分はまだ自由です。

閉1形式 $\theta$ が全閉曲線に沿って $2\pi i$ の整数倍の周期を持つなら、基点からの道に沿って積分し $g(x)=\exp(\int_{x_0}^x\theta)$ とすれば、道の選択に依存せず $g^{-1}dg=\theta$ となります。

逆に任意の円周値関数 $g$ を閉曲線 $\gamma:[0,1]\to M$ に沿って局所位相で持ち上げ、$g(\gamma(t))=e^{i\vartheta(t)}$ と書けば、$\vartheta(1)-\vartheta(0)\in2\pi\mathbb Z$ です。

積分は $i(\vartheta(1)-\vartheta(0))$ となります。

特に調和形式 $\theta$ 自体がこの周期条件を満たせば、その $\theta$ を実現するゲージ変換で接続差を $-2\theta$ だけ変えられます。

$d^*\theta=0$ なのでCoulomb条件は保たれます。

従って調和成分は $4\pi i$ 倍の整数コホモロジーの格子だけ変えられます。

実係数への像は調和1形式空間の全階数の格子です（整数係数第一コホモロジーの自由部分の基底をHodge代表に移す）。

基底方向の係数を整数だけずらして区間 $[0,1]$ に入れれば、調和成分を有界な基本平行六面体に選べます。

以下ではこのゲージを選びます。

<a id="thm-diff4d14-compact"></a>

<!-- formal-statement-start -->
> **定理（固定計量でのSWコンパクト性）**  
> 閉連結向き付きRiemann 4多様体とSpinᶜ構造を固定する。滑らかな摂動列 $\eta_n$ が $\eta$ に $C^\infty$ 収束し、各 $(A_n,\psi_n)$ が $\eta_n$ に対するSW解なら、ゲージ変換を施した部分列は $\eta$ の滑らかな解へ $C^\infty$ 収束する。特に固定摂動のモジュライ空間はコンパクトである。
<!-- formal-statement-end -->

### 証明の見取り図

自己双対曲率の点ごとの上界を、ゲージ固定した接続差の微分評価に変えます。その接続差が分かるとDirac方程式も基準接続に関する線形微分方程式として扱えます。二つの評価を交互に使うと高階微分まで制御できます。

<!-- proof-start -->
### 証明

上記のゲージを選び、$a_n=h_n+b_n$、$d^*a_n=0$ とします。$h_n$ は固定有限次元空間内で有界です。曲率方程式は

$$
d^+b_n=q(\psi_n)+\eta_n-F_{A_0}^+.
$$

右辺は前節の上界から $L^\infty$ で一様有界です。$d^*\oplus d^+$ の楕円性と核が調和1形式であることは[SW期待次元公式の導出](../DIFF4D13/index.md#thm-diff4d13-index) で確認しました。

ここでは一般の束上の楕円 $L^p$ 評価を外部入力とします。閉多様体上の滑らかな係数の一階楕円作用素 $B$ と $1<p<\infty$ に対し、整数 $j\ge0$ について

$$
\|v\|_{W^{j+1,p}}\le C_{j,p}
(\|Bv\|_{W^{j,p}}+\|v\|_p)
$$

が成り立ちます。

さらに核に $L^2$ 直交する切断では $j=0$ の右辺の第二項を省けます。

後者は、そうでなければノルム1で $Bv_n\to0$ の列があり、Rellichコンパクト性で $L^p$ に収束する部分列を得て、弱い極限が核に入り直交性から零となるのに評価がノルム1と矛盾することから従います。

この議論で必要な $W^{1,p}$ から $L^p$ へのコンパクト埋め込みも、[Rellichの定理](../../GA/GA2/index.md#thm-ga2-rellich) と同じ局所化に基づく一般の $L^p$ 版を用います。

ここでは $p>4$ の場合を使うため、$L^p$ 収束から $L^2$ 収束も従い、核への直交条件が極限に保たれます。

[Donaldson–Kronheimer, The Geometry of Four-Manifolds, §4.2](https://academic.oup.com/book/52942) の楕円解析、および [Morgan, The Seiberg–Witten Equations and Applications to the Topology of Smooth Four-Manifolds, 第3章・第4章](https://press.princeton.edu/books/paperback/9780691025971/the-seiberg-witten-equations-and-applications-to-the-topology-of) のSW解析を参照します。

$p>4$ を固定します。

$b_n$ は調和形式に直交し、$d^*b_n=0$ なので上の評価を適用すると $W^{1,p}$ 有界です。

$h_n$ も全ての高階ノルムで有界なので $a_n$ は $W^{1,p}$ 有界です。

Sobolev埋め込みにより $C^0$ でも有界です。

Dirac方程式を

$$
D_{A_0}^+\psi_n=-\tfrac12c(a_n)\psi_n
$$

と書くと、右辺は $L^p$ 有界で $\psi_n$ 自身も $L^p$ 有界です。楕円評価により $\psi_n$ も $W^{1,p}$ 有界になります。

4次元で $p>4$ なら $W^{j,p}$（整数 $j\ge1$）は積に閉じ、積のノルムは各因子のノルムの積で評価されます。これはSobolev埋め込みとLeibniz則による標準的な積評価です。一次の場合は $W^{1,p}\hookrightarrow L^\infty$ なので

$$
\|uv\|_{W^{1,p}}\le C
(\|u\|_\infty\|v\|_{W^{1,p}}+
\|v\|_\infty\|u\|_{W^{1,p}}).
$$

高階の場合も積の各微分項で少なくとも一方の微分次数は $j-1$ 以下、従ってその因子が $L^\infty$ に入ります。

局所自明化と有限被覆で束の積にも同じ評価を使えます。

$a_n,\psi_n$ が $W^{j,p}$ 有界なら、二次写像と $c(a_n)\psi_n$ も $W^{j,p}$ 有界です。

$\eta_n$ は滑らかに収束するため全高階ノルムで有界です。

二つの楕円方程式を再び適用すると $b_n,\psi_n$ が $W^{j+1,p}$ 有界になり、$a_n$ も同じです。

帰納法で全次数の一様評価を得ます。

Sobolev埋め込みとコンパクト埋め込みにより任意の整数 $m$ で $C^m$ 収束部分列を取れます。

$m=0,1,2,\ldots$ と入れ子に取り、対角部分列を選ぶと同一の列が全ての $C^m$ で収束します。

特に一階微分と二次写像が収束するので極限は $\eta$ に対する滑らかな解です。

固定摂動の場合、ゲージ固定し調和成分を閉基本平行六面体に入れた解全体は上の一様評価を持ちます。この集合は滑らかな位相で閉じています（方程式、余微分条件、調和成分の条件が連続）。滑らかな位相は各 $C^m$ ノルムを用いる可距離化可能な位相ですから、示した点列コンパクト性はコンパクト性を意味します。商写像は連続でこの集合から全モジュライ空間へ全射なので、連続像としてコンパクトです。
<!-- proof-end -->

この証明ではASDの場合のように曲率が集中する点を除外する必要がありません。曲率の自己双対成分の点ごとの上界を使い、線形の $d^*\oplus d^+$ を通じて大域的な高階評価へ進めることが、非可換ASD理論との重要な違いです。

## 4. 可約解が出現する摂動を特定する

[SW解の安定化群](../DIFF4D11/index.md#prop-diff4d11-stabilizer) から、零スピノルの解だけが非自明な定数位相を持ちます。この可約解があると自由なゲージ作用を使った局所多様体の議論ができません。零スピノルなら方程式は $d^+a=\eta-F_{A_0}^+$ になります。右辺が $d^+$ の像に入るかどうかを判定します。

<a id="prop-diff4d14-wall"></a>

<!-- formal-statement-start -->
> **命題（SW可約解の存在条件）**  
> 固定計量・Spinᶜ構造・滑らかな摂動 $\eta$ に対し、基準接続 $A_0$ を選ぶ。虚数値調和自己双対形式への $L^2$ 直交射影を $\Pi_+$ とすると、零スピノル解が存在することと

$$
\Pi_+\eta=\Pi_+F_{A_0}^+
$$

> は同値である。右辺は基準接続の選び方によらない。
<!-- formal-statement-end -->

### 証明の見取り図

調和自己双対形式は $d^+$ の像と直交します。逆にこの直交条件だけが可解性の障害です。

<!-- proof-start -->
### 証明

虚数値調和自己双対形式 $\omega$ について $(d^+a,\omega)=(a,d^*\omega)=0$ なので必要条件が得られます。

逆に $\zeta=\eta-F_{A_0}^+$ が調和自己双対形式に直交するとします。[SW期待次元公式の導出](../DIFF4D13/index.md#thm-diff4d13-index) で求めた $d^*\oplus d^+$ の余核は虚数定数と調和自己双対形式の直和でした。

従って $(0,\zeta)$ は余核に直交し、閉じた像に入ります。$d^*a=0,\ d^+a=\zeta$ を満たす $a$ が存在し、楕円正則性から滑らかです。$(A_0+a,0)$ は要求した解です。

基準接続の変更による曲率差は $d^+a$ なのでその調和射影は零、従って条件は基準接続に依存しません。
<!-- proof-end -->

[調和2形式と交叉形式の慣性指数](../DIFF4D1/index.md#thm-diff4d1-betti-sign) によれば調和自己双対形式の次元は $b_2^+$ です。従って可約解を許す摂動は、摂動空間内の余次元 $b_2^+$ の閉アフィン部分空間（壁）を作ります。$b_2^+>0$ なら壁の外が開かつ稠密です。$b_2^+=0$ なら固定計量では全ての摂動が可約解を許します。

例えば平坦4トーラスの自明線束で $\eta$ を零でない定数自己双対形式とすれば、調和射影は $\eta$ 自身であり基準曲率の射影は零なので可約解はありません。これは既約解の存在を保証するものではありません。

## 5. 摂動が線形化の障害を消す

既約性だけではまだ $H^2=0$ とは限りません。[既約正則SW解の局所次元](../DIFF4D13/index.md#thm-diff4d13-local) の線形化の全射性を満たす摂動を探します。[横断性](../../MORS/MORS2/index.md#def-mors2-transversality) を零点への横断性に特殊化すると、写像の微分が方程式の値域へ全射となる条件です。摂動も変数に加えると、曲率成分へ任意の変化を直接入れられます。

<a id="thm-diff4d14-regular"></a>

<!-- formal-statement-start -->
> **定理（SW摂動による既約解の正則性）**  
> 固定計量・Spinᶜ構造を持つ閉連結向き付きRiemann 4多様体で $b_2^+>0$ とする。滑らかな自己双対摂動の空間には開かつ稠密な部分集合が存在し、その各摂動について全SW解が既約かつ正則である。従って対応するモジュライ空間はコンパクトな期待次元の滑らかな多様体（または空集合）である。
<!-- formal-statement-end -->

### 証明の見取り図

まず摂動方向を含む線形化が既約解で全射になることを示します。その後、[パラメータ付き横断性](../../MORS/MORS2/index.md#thm-mors2-parametric-transversality) の証明と同じ射影の議論で固定摂動に戻します。

<!-- proof-start -->
### 証明

整数 $k\ge3$ の配置空間を使い、摂動の変化 $\nu$ を自己双対形式とします。実線形微分は

$$
(a,\phi,\nu)\longmapsto Q(a,\phi)-(\nu,0)
$$

です。

まず [変形複体の楕円性](../DIFF4D13/index.md#thm-diff4d13-symbol) を $H^1\to L^2$ の間で使い、[変形コホモロジーの余核表示](../DIFF4D13/index.md#def-diff4d13-cohomology) によって $Q$ の像は閉じて有限余次元であることに注意します。

$L^2$ 内積で全微分の値域に直交する $(\omega,\xi)$ を取ります（$\xi$ は負スピノルで、余接ベクトルではありません）。

$\nu$ は任意なので $\omega=0$。

$\phi$ を任意に取ると [Dirac作用素の形式随伴](../DIFF4D3/index.md#prop-diff4d3-symbol) により $(D_A^+\phi,\xi)=(\phi,D_A^-\xi)=0$、すなわち $D_A^-\xi=0$ が弱い意味で得られ、楕円正則性により $\xi$ は滑らかです。

さらに $a$ を任意に取ると各点で

$$
\operatorname{Re}\langle \xi,c(a)\psi\rangle=0
$$

です。

これは積分の等式に局所的な試験関数を掛けて従います。

$\psi(p)\ne0$ なら実線形写像 $iT_p^*M\to W_p^-$、$a\mapsto c(a)\psi(p)$ は単射です。

実際 $a=i\alpha$（$\alpha$ は実余接ベクトル）と書きます。

[Clifford関係](../DIFF4D2/index.md#prop-diff4d2-clifford-relations) から $c(\alpha)^*=-c(\alpha)$、$c(\alpha)^2=-|\alpha|^2 I$ なので

$$
c(i\alpha)^*c(i\alpha)=-c(\alpha)^2=|\alpha|^2 I.
$$

従って $|c(a)\psi|^2=|\alpha|^2|\psi|^2$ です。$\psi(p)\ne0$ なら左辺が零となるには $\alpha=0$ が必要です。両空間の実次元は4なので全射です。従って $\xi=0$ が非零スピノルの点の開近傍で成立します。

ここでDirac型作用素の弱一意接続性を外部入力とします。連結多様体上の滑らかな接続に関するDirac型方程式の解が非空開集合上で零なら全体で零です。既約性によりそのような開集合が存在するので $\xi=0$。この結果とSWの摂動横断性の標準的な扱いは [Morgan, The Seiberg–Witten Equations and Applications to the Topology of Smooth Four-Manifolds, 第4章](https://press.princeton.edu/books/paperback/9780691025971/the-seiberg-witten-equations-and-applications-to-the-topology-of) を参照します。

従って有限次元余核への滑らかな摂動方向の射影は全射です。

その像が真部分空間なら、余核内に像に直交する非零ベクトルがあり、先ほどの結論に矛盾します。

余核の基底を張るよう有限個の滑らかな摂動方向を選べば、$H^1\to L^2$ で全射になります。

右辺が $H^{k-1}$ なら、ゲージ方向を除いた解に楕円正則性を適用して $H^k$ の解が得られます。

よって同じ有限個の方向で高階Sobolev空間の間でも全射です。

これは切片上でも成立します。

ゲージ方向を引いても $Q$ の値が変わらないためです。

任意の壁の外の固定滑らかな $\eta_0$ を選びます。

コンパクト性によりその解の商はコンパクトです。

各解の近傍で、先ほど選んだ有限個の方向を加えた線形化は全射のままです（分裂全射は作用素ノルムでの小変化に安定）。

有限部分被覆を取り、それらの方向を全て含む有限次元の滑らかな摂動空間 $V$ を選びます。

必要なら任意の非零の滑らかな自己双対形式を一つ加えて $\dim V\ge1$ としておきます（全射性は失われません）。

$\eta_0+v$ の $v$ が十分小さければ、全ての解がこの近傍の合併に属します。

そうでなければ $v_n\to0$ で近傍外の解があり、[固定計量でのSWコンパクト性](#thm-diff4d14-compact) が基準摂動の解への収束部分列を与えて矛盾します。

空のモジュライについても同じ議論で近傍では空です。

局所切片で陰関数定理を適用します。

固定摂動での切片上の $Q$ はFredholmであり、有限次元の $V$ を加えた微分もFredholmです。

その全射性から核は有限次元で、解集合の商は局所的にその核上の滑らかなグラフとなります。

[既約解の局所切片の証明](../DIFF4D13/index.md#thm-diff4d13-local) と同じ正則性の議論で、滑らかな解の商が有限次元の滑らかな多様体になります。

射影を $\pi:(A,\psi,v)\mapsto v$ とします。

接空間では $Qw=(\nu,0)$ が成り立ち、射影の微分は $(w,\nu)\mapsto\nu$ です。

全微分が全射なので、$d\pi$ が全射であることと固定摂動の $Q$ が全射であることは同値です。

実際前者なら任意の $(y_1,y_2)$ を $Qw-(\nu,0)$ と書き、同じ $\nu$ で $Qw'=(\nu,0)$ を解けば $Q(w-w')=(y_1,y_2)$ となります。

逆は直ちに従います。

有限次元の[Sard の定理](../../MORS/MORS1/index.md#thm-mors1-sard)（滑らかな写像の臨界値は測度零）を $\pi$ に適用します。Sobolev配置空間は可分Hilbert空間に有限次元の $V$ を加えた空間であり、第二可算です。解集合の部分空間も第二可算で、群作用の商写像は開写像（開集合の飽和はそのゲージ変換の合併）なので商も第二可算です。従ってSardの定理を適用でき、任意に小さい $v$ に正則値が存在します。壁を避けたまま選べば全解が既約正則です。これで滑らかな摂動の空間で稠密性が従います。開性もコンパクト性と線形化の全射性の安定性によります。正則な摂動に滑らかに収束する非正則な摂動列があれば、その非正則解の部分列はゲージを除いて正則解へ収束し、作用素ノルムの収束から十分後の線形化も全射になって矛盾します。壁の外は開なので既約性も保たれます。

最後に[既約正則SW解の局所次元](../DIFF4D13/index.md#thm-diff4d13-local) は固定摂動でも同じ微分・切片で適用でき、コンパクト性は既に証明しました。
<!-- proof-end -->

$b_2^+=1$ と $b_2^+>1$ では、固定摂動で壁を避けられる点は同じです。しかし二つの摂動を結ぶ道については、余次元1の壁は空間を分け、余次元2以上の壁は回り込めます。次講でこの差と不変量との関係を調べます。

## 6. 演習と詳細解答

<a id="ex-diff4d14-a1"></a>

### DIFF4D14-A1 摂動上界
- Level: A

$s\ge-4$、$|\eta|\le\sqrt2$ とする。スピノルと自己双対曲率の上界を求めよ。

<!-- solution-start -->
**詳細解答**。[摂動SWスピノルの上界](#thm-diff4d14-bound) から $u\le4+2\sqrt2\sqrt2=8$、従って $|\psi|\le2\sqrt2$。曲率は $|F_A^+|\le u/(2\sqrt2)+|\eta|\le 8/(2\sqrt2)+\sqrt2=3\sqrt2$ です。
<!-- solution-end -->

<a id="ex-diff4d14-a2"></a>

### DIFF4D14-A2 調和成分の格子
- Level: A

平坦4トーラスで $a=7\pi i\,dx_1$ とする。$g=e^{2\pi i x_1}$ で変換した接続差を求め、$[0,4\pi]$ の係数範囲に入ることを確認せよ。

<!-- solution-start -->
**詳細解答**。第一座標の周期は1とします。[SWゲージ作用](../DIFF4D11/index.md#prop-diff4d11-covariance) で $g^{-1}dg=2\pi i\,dx_1$ なので $a-2g^{-1}dg=(7\pi-4\pi)i\,dx_1=3\pi i\,dx_1$。係数は指定範囲内です。外微分は両方零で曲率は変わりません。
<!-- solution-end -->

<a id="ex-diff4d14-a3"></a>

### DIFF4D14-A3 最大値の符号
- Level: A

$s\ge6$、$|\eta|\le1$ の閉4多様体で任意の摂動SW解のスピノルが零であることを示せ。

<!-- solution-start -->
**詳細解答**。最大点で $u>0$ と仮定すると[上界の証明](#thm-diff4d14-bound) の不等式 $u\le-s(p)+2\sqrt2|\eta(p)|\le-6+2\sqrt2<0$ に矛盾します。従って最大値は零です。可約解があるかは曲率の可解性で別に判定します。
<!-- solution-end -->

<a id="ex-diff4d14-a4"></a>

### DIFF4D14-A4 可約性の判定
- Level: A

自明線束の平坦トーラスで $\eta=2i(dx_1\wedge dx_2+dx_3\wedge dx_4)$ とする。可約解はあるか。

<!-- solution-start -->
**詳細解答**。定数形式なので閉かつ余閉で、自己双対です。従って $\Pi_+\eta=\eta\ne0$。基準接続を自明接続に取ると $F_{A_0}=0$ です。[SW可約解の存在条件](#prop-diff4d14-wall) の等式が成立しないので可約解はありません。
<!-- solution-end -->

<a id="ex-diff4d14-b1"></a>

### DIFF4D14-B1 全曲率の上界
- Level: B

体積 $V$、$s\ge-2$、$|\eta|\le1$、$c_1(L)^2[M]=-1$ とする。$\|F_A\|_2^2$ の上界を求めよ。

<!-- solution-start -->
**詳細解答**。[摂動SWスピノルの上界](#thm-diff4d14-bound) より $u\le2+2\sqrt2$。曲率方程式に二次写像のノルムを代入します。[SW二次写像の固有値とノルム](../DIFF4D11/index.md#prop-diff4d11-quadratic-norm) により

$$
|F_A^+|\le\frac{2+2\sqrt2}{2\sqrt2}+1=2+\frac{1}{\sqrt2}.
$$

二乗して体積積分すれば $\|F_A^+\|_2^2\le V(2+1/\sqrt2)^2$。[曲率の位相的等式](../DIFF4D12/index.md#prop-diff4d12-curvature-bound) に代入して $\|F_A\|_2^2\le2V(2+1/\sqrt2)^2+4\pi^2$ です。
<!-- solution-end -->

<a id="ex-diff4d14-b2"></a>

### DIFF4D14-B2 一段の正則性向上
- Level: B

$p>4$ とし、ゲージ固定済み接続差 $a$ とスピノル $\psi$ の $W^{1,p}$ ノルムが一様有界、摂動が $W^{1,p}$ 有界とする。$W^{2,p}$ 有界性を導け。

<!-- solution-start -->
**詳細解答**。

埋め込みにより両者は $L^\infty$ 有界です。

局所行列表示で $q(\psi)$ の一階微分は $\nabla\psi$ と $\psi$ の積の和であり、$L^p$ は $\|\psi\|_\infty\|\nabla\psi\|_p$ の定数倍以下。

$c(a)\psi$ の微分も $\nabla a$ と $\psi$、$a$ と $\nabla\psi$ の積です。

例えばClifford作用の両立性により

$$
\nabla_X(c(a)\psi)=c(\nabla_X a)\psi+c(a)\nabla_X\psi.
$$

従ってその $L^p$ ノルムは $C(\|\nabla a\|_p\|\psi\|_\infty+\|a\|_\infty\|\nabla\psi\|_p)$ 以下です。

[固定計量でのSWコンパクト性](#thm-diff4d14-compact) の証明で用いた楕円評価に $d^*\oplus d^+$ と $D_{A_0}^+$ を入れ、右辺の $W^{1,p}$ と入力の $L^p$ を評価すれば $W^{2,p}$ 有界になります。
<!-- solution-end -->

<a id="ex-diff4d14-b3"></a>

### DIFF4D14-B3 壁の余次元
- Level: B

調和自己双対形式の次元が2の場合、調和射影の座標を $(x,y)$ とし壁が $(1,0)$ にあるとする。$(0,0)$ から $(2,0)$ へ壁を通らない区分線形の道を構成せよ。

<!-- solution-start -->
**詳細解答**。

[可約解の存在条件](#prop-diff4d14-wall) により避けるべき調和射影は $(1,0)$ です。

直線は $(1,0)$ を通ります。

代わりに $(0,0)\to(0,1)\to(2,1)\to(2,0)$ と進めば、最初と最後の区間の $x$ は0または2であり、中間では $y=1$。

どの区間も $(1,0)$ を通りません。

調和成分以外を一定に保てば摂動空間に持ち上がります。
<!-- solution-end -->

<a id="ex-diff4d14-c1"></a>

### DIFF4D14-C1 負の期待次元と一般の摂動
- Level: C

閉連結向き付きRiemann 4多様体で $b_2^+=2$、$b_2^-=4$、$b_1=0$、固定Spinᶜ構造の $c_1(L)^2[M]=-2$ とする。一般の摂動で解が存在するか判定せよ。

<!-- solution-start -->
**詳細解答**。

$\chi=2+2+4=8$、$\sigma=2-4=-2$。

[SW期待次元公式](../DIFF4D13/index.md#thm-diff4d13-index) へ代入すると $d=(-2-16+6)/4=-12/4=-3$ です。

$b_2^+=2>0$ なので[SW摂動による既約解の正則性](#thm-diff4d14-regular) により開かつ稠密な摂動では全解が既約正則です。

仮に解があればその局所次元は $-3$ になりますが、滑らかな多様体の次元は非負です。

従ってその摂動では空集合です。

例外的摂動での可約解や非正則解を排除したわけではありません。
<!-- solution-end -->

## 7. 次の問い

コンパクトで正則なモジュライ空間を得るための条件が揃いました。次講では向きを入れ、零次元なら符号付きで数え、計量や摂動を動かしたときにその数がいつ保存されるかを調べます。
