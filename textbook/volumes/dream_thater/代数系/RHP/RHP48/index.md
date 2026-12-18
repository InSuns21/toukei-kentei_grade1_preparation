# RHP48 Kisin・Wach加群と整数theta合同

前提：[RHP23 固有射影と合同欠陥](../RHP23/index.md)、[RHP24 Tate twistとGalois表現の局所大域問題](../RHP24/index.md)、[RHP46 可約残余表現・階数3と階数4の保型性](../RHP46/index.md)、[RHP47 Euler系・Stickelberger関係と捻りの同時選択](../RHP47/index.md)。

## 1. 有理的な比較を整数的な比較へ

前講の[捻りの同時特殊化](../RHP47/index.md#thm-rhp47-common-specialization)では同じ指標の冪を使えるようにしました。次の課題は、その捻りを入れた表現の局所余サイクルを整数的に持ち上げ、theta形式の整数合同を評価することです。

[RHP23の固有射影の合同欠陥](../RHP23/index.md#def-rhp23-defect)では分数体上の直和分解が格子を分解するとは限らないことを見ました。局所Galois表現でも同様で、係数の $\ell$ を可逆にすれば持ち上がる類でも、整数上で分母が必要になる場合があります。本講では結晶的条件を記述する加群の仕組み、持上げで失う長さ、全素数の分母予算を分けて調べます。

## 2. 周期環と濾過の次数

$K$ を $\mathbb Q_\ell$ の有限拡大、$G_K=\operatorname{Gal}(\overline K/K)$ をその絶対Galois群とします。$\mathbb Q_\ell$ 上の有限次元連続表現 $V$ に、Galois作用を持つ周期環をテンソルし、不変元を取ります。Fontaineの周期環 $B_{\mathrm{cris}}$ は結晶的比較のための Frobenius 付き環、$B_{\mathrm{dR}}$ は de Rham 比較のための濾過付き体です。$K_0$ を $K$ の最大不分岐部分体とすると

$$
D_{\mathrm{cris}}(V)=(B_{\mathrm{cris}}\otimes_{\mathbb Q_\ell}V)^{G_K}
$$

は $K_0$ 上の空間です。結晶的表現とは $\dim_{K_0}D_{\mathrm{cris}}(V)=\dim_{\mathbb Q_\ell}V$ となる表現です。対応する de Rham 空間 $D_{\mathrm{dR}}(V)=(B_{\mathrm{dR}}\otimes_{\mathbb Q_\ell} V)^{G_K}$ は $K$ 上の下降濾過（$\mathrm{Fil}^{i+1}\subset\mathrm{Fil}^{i}$）を持ち、$\mathrm{gr}^i=\mathrm{Fil}^i/\mathrm{Fil}^{i+1}$ が非零となる整数を濾過次数とします。

符号の規約を確認します。[Tate twist](../RHP24/index.md#def-rhp24-tate-twist)の円分指標を $\chi_\ell$ とすると周期元 $t$ は $g(t)=\chi_\ell(g)t$ で、$\mathrm{Fil}^i B_{\mathrm{dR}}=t^iB_{\mathrm{dR}}^+$ です。$\mathbb Q_\ell(1)$ の基底 $e$ は $g(e)=\chi_\ell(g)e$ を満たします。テンソル積には両因子への対角作用を入れるため、

$$
g(t^{-1}\otimes e)=\chi_\ell(g)^{-1}t^{-1}\otimes\chi_\ell(g)e=t^{-1}\otimes e.
$$

この元は $\mathrm{Fil}^{-1}$ に属しますが $\mathrm{Fil}^{0}$ には属しません（$t^{-1}\notin B_{\mathrm{dR}}^+$）。従って濾過次数は $-1$ です。この章では濾過次数をHodge–Tate重みとする規約を使います。反対符号を採用する文献を読むときには範囲 $[-h,0]$ と $[0,h]$ を交換します。

周期環はここで整数係数の格子を自動的に同定するものではありません。例えば $V=\mathbb Q_\ell$ の二つの格子 $\mathbb Z_\ell,\ell^2\mathbb Z_\ell$ は有理表現が同じでも、包含の商は長さ2です。

## 3. Kisin加群とWach加群

Kisin加群では $K$ の剰余体 $k$ の Witt 環 $W(k)$（この有限体 $k$ に対応する不分岐整数環）、形式変数 $u$ の冪級数環 $S=W(k)[[u]]$ を使います。

環準同型 $\varphi$ は係数上で剰余体の $\ell$ 乗写像を持ち上げる Frobenius、変数上で $\varphi(u)=u^\ell$ とします。

$K/K_0$ の素元の Eisenstein 多項式 $E(u)$ を取り、これで線形化の余核を零化する冪を測ります。

Eisenstein多項式とは首一で最高次以外の係数が $\ell$ で割れ、定数項は $\ell^2$ では割れないものです。

一方、古典的なWach加群は不分岐な $K$ と円分塔を用い、変数 $\pi$ に $\varphi(\pi)=(1+\pi)^\ell-1$、$\Gamma$ の作用に $\gamma(\pi)=(1+\pi)^{\chi_\ell(\gamma)}-1$ を入れます。ここで $\Gamma$ は円分塔のGalois群です。$q=\varphi(\pi)/\pi$ が高さの判定に現れます。正の結晶的表現（上の規約では重みが非正）に対応する整数Wach加群では、$\Gamma$ が $\pi$ を法として自明に作用することも重要です。

両者に共通する線形化をまず調べます。以下では単位元を持つ可換環 $S$ と単位元を保つ自己準同型 $\varphi$ を使います。

有限自由加群とは有限個の基底を持つ加群、非零因子 $a$ とは $ax=0$ なら $x=0$ となる元です。

写像 $\Phi$ の余核 $\operatorname{coker}\Phi$ は終域を像で割った商であり、これを $a^r$ が零化するとは商の全元に $a^r$ を掛けると零になることです。

半線形写像とは $\varphi_M(bx)=\varphi(b)\varphi_M(x)$ を満たす加法写像です。

テンソル積 $S\otimes_{\varphi,S}M$ では $b\varphi(c)\otimes x=b\otimes cx$ という関係があり、これにより半線形写像を通常の線形写像に変えられます。

<a id="def-rhp48-height"></a>

<!-- formal-statement-start -->
> **定義（Frobenius加群の有界高さ）**
>
> 単位元を持つ可換環 $S$、単位元を保つ環自己準同型 $\varphi:S\to S$、非零因子 $a\in S$、整数 $r\ge0$ を取る。有限自由 $S$ 加群 $M$ の半線形写像 $\varphi_M$ の線形化を

$$
\Phi:S\otimes_{\varphi,S}M\longrightarrow M,\qquad
b\otimes x\longmapsto b\varphi_M(x)
$$

> とする。$\Phi$ が単射で、$a^r$ が $\operatorname{coker}\Phi$ を零化するとき、高さが $r$ 以下という。
<!-- formal-statement-end -->


<!-- definition-example-start: def-rhp48-height -->
**定義の確認**

$S=\mathbb Z_3[[u]]$、$\varphi(u)=u^3$、$\varphi$ は $\mathbb Z_3$ 上恒等、$a=u-3$ とします。自由階数1の $M=Se$ に $\varphi_M(be)=\varphi(b)ae$ と置きます。半線形性は $\varphi(cb)=\varphi(c)\varphi(b)$ から従います。テンソル積の関係から $b\otimes ce=b\varphi(c)(1\otimes e)$ となるので、$1\otimes e$ が始域の自由基底です。線形化は

$$
\Phi(b\otimes e)=bae
$$

です。$S$ は整域で $a=u-3\ne0$ なので $ba=0$ なら $b=0$、すなわち単射です。像は $aSe$ なので余核は $S/aS$ に同型であり、任意の剰余類 $[b]$ について $a[b]=[ab]=0$ です。$a$ は極大イデアル $(3,u)$ に含まれる非単元なので余核は零でなく、高さ0では足りません。従って最小の高さは1です。これは高さ条件の確認であり、この条件だけで元の全Galois表現が結晶的だとは主張しません。
<!-- definition-example-end -->

一般に自由基底 $e_1,\ldots,e_d$ を選び、$\varphi_M(e_j)=\sum_{i=1}^d A_{ij}e_i$ と書きます。始域の基底は $1\otimes e_j$、終域の基底は $e_i$ です。従って

$$
\Phi\left(\sum_{j=1}^d x_j\otimes e_j\right)
=\sum_{i=1}^d\left(\sum_{j=1}^d A_{ij}x_j\right)e_i.
$$

つまり $d$ 次正方行列 $A=(A_{ij})$ は半線形写像そのものではなく、通常の $S$ 線形写像 $\Phi$ を表します。$\Phi$ の単射性と $a^rM\subset\Phi(S\otimes_{\varphi,S}M)$ が元の[高さの定義](#def-rhp48-height)の二条件です。整域上で $A$ が分数体上可逆なら第一条件が成立するので、次は第二条件を計算で判定します。

<a id="prop-rhp48-matrix-height"></a>

<!-- formal-statement-start -->
> **命題（有界高さの行列判定）**
>
> 整域 $S$、非零 $a\in S$、正整数 $d$、非負整数 $r$ とする。行列 $A\in M_d(S)$ が分数体上で可逆なら、写像 $A:S^d\to S^d$ の余核が $a^r$ で零化されることと、$a^r A^{-1}$ の全成分が $S$ に属することは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

余核の零化を、各基底ベクトルの持上げを求める連立方程式へ置き換えます。

<!-- proof-start -->
### 証明

余核が零化されるとは、任意の $x\in S^d$ に対し $a^rx$ が $A S^d$ に含まれることです。標準基底 $e_i$ に適用すると $A y_i=a^r e_i$ となる $y_i\in S^d$ が存在します。分数体上で逆を掛ければ $y_i=a^r A^{-1}e_i$ であり、これは $a^r A^{-1}$ の第 $i$ 列です。従って全列が整数的です。

逆に全成分が $S$ にあれば $x\in S^d$ に対して $y=a^r A^{-1}x\in S^d$ と取れ、$Ay=a^rx$。従って余核は零化されます。分数体上で可逆なので $A$ の核は零です。
<!-- proof-end -->


例えば線形化の行列 $A=\operatorname{diag}(a,a^3)$ は $a\ne0$ のとき分数体上可逆です。[有界高さの行列判定](#prop-rhp48-matrix-height)では

$$
a^3 A^{-1}=\operatorname{diag}(a^2,1)
$$

が $S$ 上の行列なので高さ3以下です。$a$ が非単元なら $r=2$ では第二成分が $a^{-1}$ となるため不足します。

Kisinの表現と加群の比較は、指定した素元の $\ell$ 冪根を添加する塔への制限と有限 $E(u)$ 高さを関係付けます。Wach加群は円分塔の $(\varphi,\Gamma)$ 構造と濾過を関係付けます。古典的Wach加群を任意の分岐した $K$ にそのまま使うことはできません。参照として [Kisin, Crystalline representations and F-crystals](https://doi.org/10.1007/978-0-8176-4532-8_7)、[Berger, Limites de représentations cristallines](https://doi.org/10.1112/S0010437X04000707)、[Wach Modules, Regulator Maps, and ε-Isomorphisms in Families](https://academic.oup.com/imrn/article/2019/16/5127/4599188) が扱う基礎体・重み範囲を区別します。実際に必要となる整数格子上の余サイクルの持上げは次の別の問題です。

## 4. 持上げに必要な整数の費用

[RHP24の一次変形と随伴作用の第1コホモロジー](../RHP24/index.md#thm-rhp24-tangent)は局所表現の一次変形を余サイクルで記述します。結晶的局所条件は、例えば有理表現 $V$ では

$$
H_f^1(K,V)=\ker(H^1(K,V)\longrightarrow H^1(K,B_{\mathrm{cris}}\otimes V))
$$

という形で定まります。整数格子 $T\subset V$ ではその逆像を $H_f^1(K,T)$ と取ることができます。ただし有限係数表現の局所条件を、整数格子からの像とするのか有理・周期環の条件から別に定めるのかは問題ごとに指定する必要があります。

局所比較で欲しいのは、指定された条件を満たす類を持ち上げるとき何回 $\ell$ を掛ければよいかという上界です。[局所体の整数環が離散付値環となる定理](../../ANF/ANF11/index.md#thm-anf11-local-dvr)に沿って、係数環 $O$ の極大イデアルの生成元（素元）を $\varpi$ とします。持上げ可能な部分を像として取り除いた商を欠陥とし、その組成長（単純な商の個数）を有限生成の模型で計算します。

<a id="prop-rhp48-lift-defect"></a>

<!-- formal-statement-start -->
> **命題（局所持上げ欠陥の長さ）**
>
> 離散付値環 $O$ の素元を $\varpi$ とし、$B,C$ を $O$ 加群、$f:B\to C$ を線形写像とする。$B_f\subset B$、$C_f\subset C$ は $f(B_f)\subset C_f$ を満たす部分加群とする。$C_f$ が $d$ 個以下で生成され、$\varpi^n C_f\subset f(B_f)$ （$n,d$ は非負整数）なら

$$
\operatorname{length}_O(C_f/f(B_f))\le nd.
$$

> 素数 $\ell$ に対し $\ell O=\varpi^e O$（$e\ge1$）であれば、$v(\ell)=1$ の正規化では上界は $nd/e$ となる。
<!-- formal-statement-end -->

### 証明の見取り図

持上げられない類の商に、有限個の生成元と共通の零化元から全射を作ります。

<!-- proof-start -->
### 証明

$C_f$ の生成元を $c_1,\ldots,c_d$ とし、不足分は0で補います。商 $D=C_f/f(B_f)$ の元はそれらの像の $O$ 線形結合です。しかも $\varpi^n$ が全ての像を零化するので

$$
(O/\varpi^n O)^d\longrightarrow D,\qquad
(a_i)_i\longmapsto\sum_i a_i[c_i]
$$

は well-defined な全射です。$O/\varpi^nO$ は $\varpi^j O/\varpi^{j+1} O$ ($0\le j<n$) という長さ1の商を $n$ 個持つため長さ $n$。長さの加法性から $D$ の長さは高々 $nd$ です。$e$ で割る正規化は [RHP25の係数長さ](../RHP25/index.md#prop-rhp25-coeff-length) と同じであり、$O/\ell O$ の長さを1にします。
<!-- proof-end -->


例えば $B_f=O$、$C_f=O$、$f(x)=\varpi^2x$ なら分数体上は全射ですが、商は $O/\varpi^2O$。正規化前の長さは2です。持上げ定理はこのような $\varpi^n$ と生成元数を、重み・局所次数・係数に依存する具体的な上界に変えるものです。

旧稿 [§17 の局所持上げ](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex) は、重み $[-h,h]$ の結晶的格子の全射に沿った結晶的類の持上げにWach加群を使うとしています。主要損失を $h\ell/(\ell-1)^2$ とし、段数に依存する誤差等を列挙しますが、実際の持上げの上界をこの線形代数から導くことはできません。とりわけ $\ell=2,3$ の扱い、分岐、捩れレベル、有限係数の局所条件を照合する必要があります。

## 5. theta形式の整数合同に移る

[RHP23の成分別合同指数による長さ上界](../RHP23/index.md#prop-rhp23-bound)では、合同イデアルの元を掛けて上側格子を下側格子へ戻しました。[行列式による合同指数のFitting評価](../RHP23/index.md#thm-rhp23-fitting)は、関係行列と同時に必要な整数的消失の仮定を要求します。表現の持上げの欠陥はその関係行列の長さ評価へ入りますが、実際の Hecke 固有系、整数theta格子、捻りの比較写像が一致していることも必要です。

固定版 [finite.tex の central-average](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/finite.tex) では階数1のtheta lift $\phi$ に対する直交射影を使う場合に、中心の有限和で二つの直交条件を結び付けています。ここで必要な計算を取り出します。$P$ は $\phi$ の張る直線への射影で、第一変数が共役線形の内積では $Px=\phi\langle\phi,x\rangle/\langle\phi,\phi\rangle$ です。$S^*$ は複素線形写像 $S$ の随伴、すなわち $\langle Sx,y\rangle=\langle x,S^*y\rangle$ を満たす写像です。以下の絶対値は複素絶対値ではなく、代数的なペアリングの値に適用する非Archimedes絶対値です。

<a id="prop-rhp48-clearing-once"></a>

<!-- formal-statement-start -->
> **命題（中心平均による一回の分母除去）**
>
> 複素内積空間 $V$（第一変数について共役線形）と非零 $\phi\in V$ を取り、$P$ を $\mathbb C\phi$ への直交射影とする。$S:V\to V$ は複素線形で随伴を持ち、$S\phi=N\phi$ ($N$ は正整数) とする。$\Xi,\Xi'\in V$、$\mu\ne0$ とし、全ての関連するペアリング・スカラーが共通の複素数体内の数体に属しているとする。実数 $\gamma$ と、その数体上の非Archimedes絶対値について

$$
|\langle\Xi,\mu P S^*\Xi'\rangle|\le1,\qquad |\mu|\ge e^{-\gamma}
$$

> が成立するなら $|\langle P\Xi,P\Xi'\rangle|\le e^\gamma |N|^{-1}$。
<!-- formal-statement-end -->

### 証明の見取り図

平均の随伴を射影の中に移し、射影した後には平均が整数倍になることを利用します。

<!-- proof-start -->
### 証明

任意の $x$ に対して

$$
P S^*x=\phi\frac{\langle\phi,S^*x\rangle}{\langle\phi,\phi\rangle}
=\phi\frac{\langle S\phi,x\rangle}{\langle\phi,\phi\rangle}
=NPx.
$$

ここで $N$ は実整数なので第一変数の共役でも変わりません。従って $\langle\Xi,\mu P S^*\Xi'\rangle=\mu N\langle\Xi,P\Xi'\rangle$。射影の自己随伴性と $P^2=P$ より $\langle\Xi,P\Xi'\rangle=\langle P\Xi,P\Xi'\rangle$ です。非Archimedes絶対値の乗法性を用い、非零 $\mu N$ で割ると

$$
|\langle P\Xi,P\Xi'\rangle|
\le|\mu|^{-1}|N|^{-1}\le e^\gamma|N|^{-1}.
$$

これで分母に $\mu$ は一度だけ現れます。
<!-- proof-end -->


原稿では $S$ は選んだレベルの $N$ 個の中心平行移動の和です。これらが $\phi$ を固定するため $S\phi=N\phi$ となります。適用には、中心作用とHecke作用が可換で、各代表と逆代表が整数格子を保ち、正規化指標が $\ell$ 進単元であることが必要です。これによって偽の lift に対する二種類の直交条件を移し、分母除去の仮定を一度だけ適用できます。任意の複素内積に非Archimedes絶対値を付けてよいわけではないため、原稿の代数的ペアリングと埋め込みの同定は別の入力です。

## 6. 局所損失の対数和

原稿の局所許容値を整数の付値へ集約する計算を行います。$b$ は主要な整数パラメータ、$M=p_0p_1$ は選んだ二つの素数の積、$h=r^8$ は重みを制御する尺度、$L$ は対数の尺度です。$f,m,k$ は原稿の階数・長さ・比較係数に由来する正のパラメータです。ここではそれらの具体的な算術構成を仮定せず、次の数値条件だけで和を評価します。

<a id="prop-rhp48-global-allowance"></a>

<!-- formal-statement-start -->
> **命題（局所損失許容値の対数和）**
>
> 正整数 $b,h,M$、正実数 $f,m,k$ を取り、$\Pi$ を区間 $(b-30h^3,b+30h^3]$ に入る正整数の積（空積は1）とする。各素数 $\ell$ で

$$
\lambda_\ell=4\cdot10^6\frac{fm}{k}
\bigl[bv_\ell(M)+v_\ell((2b)!\Pi^{h^3})\bigr].
$$

> ここで $v_\ell(\ell)=1$。$L>0$、$M\le b^{22}$、$b\ge60h^6$、$\log(2b)\le2L$、$\log b\le L$ と仮定する。任意の有限素数集合 $F$ について

$$
\sum_{\ell\in F}\lambda_\ell\log\ell
\le 4\cdot10^6\frac{fm}{k}\,28bL.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各局所付値を整数の素因数分解へ戻してから、整数全体の対数を初等的に評価します。

<!-- proof-start -->
### 証明

正整数 $A$ の素因数分解を $A=\prod_\ell\ell^{v_\ell(A)}$ と書き、対数を取ると全素数和は $\log A$ です。各項非負なので部分和は $\log A$ 以下です。これを $A=M,(2b)!,\Pi$ に適用し、$\lambda_\ell$ の括弧内に $\log\ell$ を掛けて $F$ 上で合計した値は、次で上から抑えられます。

$$
b\log M+\log((2b)!)+h^3\log\Pi.
$$

階乗は $2b$ 個の因子が各々 $2b$ 以下なので $\log((2b)!)\le2b\log(2b)$。区間の整数は高々 $60h^3$ 個、各々 $b+30h^3$ 以下なので

$$
h^3\log\Pi\le60h^6\log(b+30h^3).
$$

仮定 $b\ge60h^6$ と $h\ge1$ により $30h^3\le b$。従って右辺は $b\log(2b)\le2bL$。第一項は $22b\log b\le22bL$、階乗の項は $4bL$ なので合計 $28bL$。係数を掛けて主張を得ます。
<!-- proof-end -->


固定稿 [defect-sum](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/finite.tex) はこれを $4\cdot10^6 e^{180}f(m/k)bL$ 以下とする緩い上界で使います。$28<e^{180}$ なので上の命題で十分です。原稿の全体の分母予算を $B_0=fxbL^3/(mk)$ とすると、$m^2\le4x$ のもと、この比は

$$
\frac{4\cdot10^6 e^{180} f(m/k)bL}{B_0}
=\frac{4\cdot10^6 e^{180} m^2}{xL^2}
\le\frac{16\cdot10^6 e^{180}}{L^2}.
$$

この値を $1/2$ 以下にする $L$ の下界を選べば、残る費用に半分の予算が残ります。

ここで足したのは全有理素数に対応する非負の**許容値**です。実際の素点別の長さを入れるには、各局所の係数環で $v(\ell)=1$ に正規化し、[RHP25の係数拡大と正規化長さ](../RHP25/index.md#prop-rhp25-coeff-length)と整合させます。具体的に $\ell O=\varpi^eO$ なら組成長を $e$ で割ります。符号付きの差を欠陥そのものとして扱わず、分母は非負の長さで抑えます。生成元に選ばれた素点だけでなく、非生成素点も含む実際の局所比較を確認しない限り、全体の誤差の上界を得たとは言えません。

| 照合対象 | ここで確認したこと／必要な入力 |
|---|---|
| 周期環と次数 | Tate捻りの濾過の符号、KisinとWachの基礎体・高さの違い |
| 持上げ | 高さの行列判定と零化元からの有限長評価。実際の結晶的類の零化元の供給が必要 |
| theta合同 | 一回の分母除去の計算。整数モデル、Hecke作用、直交条件の比較が必要 |
| 全局所項 | 許容値の対数和。各実際の欠陥と許容値の比較は別の算術的主張 |

Liu Part IVと付録A、固定稿のS4周辺にはこの比較のための候補となる議論があります。異なる周期環の比較定理や有理的な同型を、任意の整数格子間の全射として使うことはできません。本講の数値的結論は、指定された整数比較・局所上界が供給された場合に使えるものです。

## 7. 演習

<a id="ex-rhp48-a1"></a>
### RHP48-A1 高さの計算

- Level: A

$S=\mathbb Z_5[[u]],a=u-5$、線形化の行列を $\operatorname{diag}(1,a^2)$ とする。最小の高さを求めよ。

<!-- solution-start -->
**詳細解答。** [有界高さの行列判定](#prop-rhp48-matrix-height)より $a^r A^{-1}=\operatorname{diag}(a^r,a^{r-2})$ が整数的であることが必要十分。$a$ は非単元で非零なので $r\ge2$ が必要、$r=2$ で十分。
<!-- solution-end -->

<a id="ex-rhp48-a2"></a>
### RHP48-A2 持上げ長さ

- Level: A

$O=\mathbb Z_3$、$C_f=O/27O$、$f(B_f)=9C_f$ とする。商の長さを求めよ。

<!-- solution-start -->
**詳細解答。** $O\to C_f/9C_f$ を $x\mapsto[[x]_{27}]$ とすると全射で、核は $9O+27O=9O$。従って商は $O/9O$ に同型。$9=3^2$ なので長さ2。商は $3^2$ で零化され、1個で生成されるため[局所持上げ欠陥の長さ](#prop-rhp48-lift-defect)の上界 $2\cdot1=2$ と一致する。
<!-- solution-end -->

<a id="ex-rhp48-a3"></a>
### RHP48-A3 規格化

- Level: A

$\ell O=\varpi^3 O$ の係数離散付値環で、商の組成長が7である。$v(\ell)=1$ での長さを求めよ。

<!-- solution-start -->
**詳細解答。** [局所持上げ欠陥の長さ](#prop-rhp48-lift-defect)の正規化により、$O/\ell O$ の組成長は3であるから、それを1にするには3で割る。従って $7/3$。数体の別の局所次数をここで掛けない。
<!-- solution-end -->

<a id="ex-rhp48-a4"></a>
### RHP48-A4 全素数和

- Level: A

$M=72$ とする。$\sum_{\ell\in\{2,3,5\}}v_\ell(M)\log\ell$ を求めよ。

<!-- solution-start -->
**詳細解答。** $72=2^3 3^2$ なので $3\log2+2\log3=\log72$。5の項は0。素因数を全て含むので全素数和に等しい。
<!-- solution-end -->

<a id="ex-rhp48-b1"></a>
### RHP48-B1 非対角の高さ

- Level: B

$S=\mathbb Z_3[[u]]$、$a=u-3$、$A=\begin{pmatrix}a&1\\0&a\end{pmatrix}$ とする。最小の高さを求めよ。

<!-- solution-start -->
**詳細解答。** $a=u-3$ は非零なので $\det(A)=a^2\ne0$、分数体上で可逆です。逆行列は

$$
A^{-1}=\begin{pmatrix}a^{-1}&-a^{-2}\\0&a^{-1}\end{pmatrix}
$$

であり、左から $A$ を掛けると対角成分が1、右上が $-a^{-1}+a^{-1}=0$ になります。$a$ は非単元なので $aA^{-1}$ の右上は $-a^{-1}\notin S$。一方 $a^2A^{-1}=\begin{pmatrix}a&-1\\0&a\end{pmatrix}\in M_2(S)$。[有界高さの行列判定](#prop-rhp48-matrix-height)より高さ2。対角の指数だけを読めば1と誤る。
<!-- solution-end -->

<a id="ex-rhp48-b2"></a>
### RHP48-B2 有理全射と整数欠陥

- Level: B

$B=C=O^2$、$B_f=B,C_f=C$、$O=\mathbb Z_5$ とし $f$ の行列を $\operatorname{diag}(5,25)$ とする。分数体上の全射性、実際の商の長さ、共通零化元からの上界を求めよ。

<!-- solution-start -->
**詳細解答。** 逆行列は $\operatorname{diag}(1/5,1/25)$ なので分数体上で同型。整数上の商は $O/5O\oplus O/25O$ で長さ $1+2=3$。共通零化元は $25$、生成元数2なので[局所持上げ欠陥の長さ](#prop-rhp48-lift-defect)の上界は4。全射性だけから長さ0にはならない。
<!-- solution-end -->

<a id="ex-rhp48-b3"></a>
### RHP48-B3 中心平均の分母

- Level: B

$\ell=3$ の絶対値を $|x|=3^{-v_3(x)}$ とし、$N=9,\mu=27$ とする。[中心平均による一回の分母除去](#prop-rhp48-clearing-once)のペアリング条件を仮定して上界を求めよ。

<!-- solution-start -->
**詳細解答。** $|\mu|=3^{-3}$、$|N|=3^{-2}$。積の逆は $3^{3+2}=243$。従って射影後のペアリングの絶対値は243以下。二重に $\mu$ で割ると $3^8$ となり、この証明に不要な損失を加えてしまう。
<!-- solution-end -->

<a id="ex-rhp48-b4"></a>
### RHP48-B4 素点の欠落

- Level: B

ある局所比較で素点 $w_1,w_2,w_3$ の非負の欠陥が $2,0,5$、重みが $1/2,1/4,1/4$ である。第一・第二素点だけを調べた和と全和を求め、全体の上界1という主張を判定せよ。

<!-- solution-start -->
**詳細解答。** 第一・第二の寄与は $2/2+0/4=1$。第三が $5/4$ なので全和は $1+5/4=9/4>1$。正の重みを持つ未確認素点を省略すると上界を証明したことにならない。生成に使った素点だけの評価は部分和である。
<!-- solution-end -->

<a id="ex-rhp48-c1"></a>
### RHP48-C1 損失を大域予算に入れる

- Level: C

[局所損失許容値の対数和](#prop-rhp48-global-allowance)の仮定を満たし、$m^2\le4x$、$B_0=fxbL^3/(mk)$ とする。固定稿の緩い係数 $4\cdot10^6 e^{180}$ を使い、局所損失の大域予算への比の上界を求めよ。比が $1/2$ 以下となる十分条件を示せ。また、局所欠陥の上界が必要な理由を述べよ。

<!-- solution-start -->
**詳細解答。** 局所許容値の和は $4\cdot10^6 e^{180} f(m/k)bL$ 以下である（$28<e^{180}$）。これを正の $B_0$ で割ると

$$
\frac{4\cdot10^6 e^{180}fmbL/k}{fxbL^3/(mk)}
=\frac{4\cdot10^6 e^{180}m^2}{xL^2}.
$$
$m^2\le4x$ より $16\cdot10^6 e^{180}/L^2$ 以下。従って $L^2\ge32\cdot10^6 e^{180}$ は十分である。これは許容値の和であって、各実際の結晶的余サイクルの欠陥が許容値以下であるという整数比較定理を仮定しなければ、実際の分母をこの予算に入れられない。
<!-- solution-end -->

## 8. 次講へ

次はRHP49で、K理論による指数評価と実際のエタールコホモロジーの経路を区別して比較します。
