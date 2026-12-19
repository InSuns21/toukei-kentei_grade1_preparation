# RHP51 外部定理の適用・測度・定数の総合照合

## 1. 定理名の一致から適用の成立へ

[RHP33の外部定理の二方向照合](../RHP33/index.md#prop-rhp33-transfer)を使い、今回は短い形式、軌道積分、長い形式、捻りの各経路を同じデータに結び付けます。既知の定理を引用するだけでは、その仮定が成立し、その結論が欲しい量に移るとは限りません。

原典の入力を $y$、構成中のデータを $x$、翻訳を $f$ とします。原典が $H(y)\Rightarrow C(y)$ を証明するなら、構成の仮定 $P(x)$ から $H(f(x))$ を導き、さらに $C(f(x))$ から欲しい $Q(x)$ を導く必要があります。例えば、二次形式の符号が同じでも、測度の係数が違えばノルムの数値は異なります。

以下では文献に定理があること、定理の仮定を照合したこと、実際の構成で仮定が満たされたことを別々に扱います。

## 2. Haar測度・商測度・形式次数

各点がコンパクトな近傍をもつ位相群を局所コンパクト群といいます。その左平行移動で変わらない非零の正則Borel測度（コンパクト集合上で有限）を左Haar測度といいます。閉部分群 $H$ をもつ局所コンパクト群 $G$ で、左剰余類 $gH=\{gh:h\in H\}$ の集合 $G/H$（群になるとは限りません）上の測度と部分群上の左Haar測度を組み合わせて群上の積分を表せる場合を考えます。ここで商測度の存在や不変性を一般の群について仮定なしに主張するわけではありません。以下では積分分解が成立する場合に限ります。

<a id="prop-rhp51-quotient-scale"></a>
<!-- formal-statement-start -->
> **命題（商測度の倍率の伝播）**
>
> 局所コンパクト群 $G$ とその閉部分群 $H$ を取り、$G,H$ 上の左Haar測度をそれぞれ $\mu,\lambda$、$G/H$ 上の測度を $\nu$ とします。これらが任意のコンパクト台をもつ連続関数 $f:G\to\mathbb C$ に対して積分分解
$$
\int_G f(g)\,d\mu(g)=
\int_{G/H}\int_H f(gh)\,d\lambda(h)\,d\nu(gH)
$$
> を満たすとします。正数 $c,d$ に対し、群と部分群の測度をそれぞれ $c\mu,d\lambda$ に変えると、商測度を $(c/d)\nu$ に変えれば同じ分解が成立します。
<!-- formal-statement-end -->

### 証明の見取り図

内側の積分が $d$ 倍、外側が $c/d$ 倍なら、積分全体は $c$ 倍です。

<!-- proof-start -->
### 証明

内側の積分を $I_f(gH)=\int_H f(gh)\,d\lambda(h)$ とおきます。$g$ を同じ剰余類の代表元 $gh_0$（$h_0\in H$）に変えても、左Haar測度の不変性により $h'=h_0h$ と置換すれば同じ値です。したがって $I_f$ は剰余類の関数であり、新しい内側の積分は $dI_f(gH)$ です。したがって

$$
\int_{G/H}d I_f\,d((c/d)\nu)
=c\int_{G/H}I_f\,d\nu
=c\int_G f\,d\mu.
$$

右端は新しい群上の積分に一致します。
<!-- proof-end -->

有限群 $G$ の位数が12、部分群 $H$ の位数が3とします。両群に計数測度を入れます。剰余類の分割は4個で各剰余類は3元をもちます。各剰余類から代表元を一つ選んだ集合を $S$ とすると、任意の関数 $f$ について

$$
\sum_{g\in G} f(g)=\sum_{s\in S}\sum_{h\in H}f(sh)
$$

です。したがって商の各点の測度を1とすれば積分分解が成立します。群上だけを確率測度にすれば $c=1/12,d=1$ なので商の全質量は $1/3$ です。両群を確率測度にすれば $d=1/3$ となり、商の各点の測度は $1/4$、全質量は1です。群の測度を確率測度にしただけでは商の測度は確率測度にならないことに注意してください。

[RHP40の自由レベルの質量公式](../RHP40/index.md#prop-rhp40-free-level-mass)で質量と次元を対応させるとき、形式次数（行列係数の直交積分に現れる正の定数）の規格化も必要です。ある既約ユニタリ表現 $\pi$ に対し、同じ積分領域で

$$
\int |\langle\pi(g)v,w\rangle|^2\,d\nu(g)
=\frac{\|v\|^2\|w\|^2}{D_\nu}
$$

が成立するとします。$\nu'=s\nu$ なら左辺が $s$ 倍になり、$D_{\nu'}=D_\nu/s$ です。領域の質量 $M_\nu$ も同じ測度で定義されるなら $M_{\nu'}=sM_\nu$、したがって $M_{\nu'}D_{\nu'}=M_\nu D_\nu$ となります。中心で割った群を使う場合は行列係数積分と質量の領域も明示する必要があります。異なる測度を一方だけに使ってはいけません。

[RHP33の測度変更](../RHP33/index.md#prop-rhp33-measure)も参照してください。Kudla–Rapoport, *Special cycles on unitary Shimura varieties II*, §§7–8, p.31 では該当する群のTamagawa測度の全質量2を用い、確率測度による積分には $1/2$ が必要です。この係数を任意の群の商へ移すのではなく、対象の群・中心・商・局所測度を確定します。

## 3. Petersson内積を変えたときの二つのモーメント

周期積分から定義される線形写像の上界を比較する際、始域と終域の内積が別々の倍率で変わる場合があります。Petersson内積は保型形式の積（片方を複素共役します）を所定の商測度に関して積分したものです。

有限次元複素内積空間 $V,W$ と線形写像 $A:V\to W$ を固定します。

以下では [LA5の複素内積](../../../基礎科目/LA/LA5/index.md#def-la5-complex-inner-product) の第2変数線形の規約を複素共役し、RHP39と同じ第1変数線形の規約を用います。[有限次元随伴](../../../基礎科目/LA/LA5/index.md#def-la5-adjoint) を異なる空間間で使い、$A^*:W\to V$ は $\langle Av,w\rangle_W=\langle v,A^*w\rangle_V$ をすべての $v,w$ について満たす写像です。

$V,W$ の正規直交基底をそれぞれ $(e_i),(f_j)$ とし、$Ae_i=\sum_j a_{ji}f_j$ と展開します。Hilbert–Schmidt二乗ノルムは

$$
\|A\|_{\mathrm{HS}}^2
=\sum_i\|Ae_i\|_W^2=\sum_{i,j}|a_{ji}|^2
$$

です（正規直交性により最後の等号が成り立ちます）。右上のプライムは微分ではなく、新しい内積に関する随伴・ノルムを表します。写像 $A$ 自体と後で用いる $U$ は固定します。

<a id="prop-rhp51-moment-scale"></a>
<!-- formal-statement-start -->
> **命題（内積変更によるモーメントの倍率）**
>
> 有限次元複素内積空間 $V,W$ と線形写像 $A:V\to W$ を考えます。$V,W$ の内積を正数 $\alpha,\beta$ 倍したとき、新しい随伴とHilbert–Schmidtノルムは
$$
A^{*'}=(\beta/\alpha)A^*,\qquad
\|A\|_{\mathrm{HS}'}^2=(\beta/\alpha)\|A\|_{\mathrm{HS}}^2
$$
> を満たします。また任意の $W$ 上の線形写像 $U$ に対し
$$
\|A^{*'}UA\|_{\mathrm{HS}'}^2
=(\beta/\alpha)^2\|A^*UA\|_{\mathrm{HS}}^2
$$
> となります。
<!-- formal-statement-end -->

### 証明の見取り図

随伴の定義に倍率を代入し、正規直交基底の長さを調整します。最後のノルムは $V$ から $V$ への写像のノルムなので、$V$ の一様な内積変更自体は影響しません。

<!-- proof-start -->
### 証明

任意の $v\in V,w\in W$ について

$$
\langle Av,w\rangle'_W
=\beta\langle Av,w\rangle_W
=\beta\langle v,A^*w\rangle_V
=\langle v,(\beta/\alpha)A^*w\rangle'_V.
$$

随伴の一意性から第一式を得ます。$V$ の元の正規直交基底を $(e_i)$ とすると、新しい正規直交基底は $(e_i/\sqrt\alpha)$ です。したがって

$$
\sum_i\|A(e_i/\sqrt\alpha)\|_{W}'^2
=\frac{\beta}{\alpha}\sum_i\|Ae_i\|_W^2.
$$

$V$ 上の写像 $T$ では始域も終域も倍率 $\alpha$ なのでHilbert–Schmidtノルムは不変です。$T=A^*UA$ とし、第一式で得た倍率を掛けると第三式が成立します。
<!-- proof-end -->

$V=W=\mathbb C$ に標準内積を入れ、$A=U=1$（恒等写像）、$\alpha=2,\beta=6$ とします。

新しい始域の単位ベクトルは $1/\sqrt2$ であり、その像の新しい二乗ノルムは

$$
\|A\|_{\mathrm{HS}'}^2=6|1/\sqrt2|^2=3.
$$

また $A^{*'}=3$ なので $A^{*'}UA$ は3倍写像です。始域・終域ともに新しい内積を用いると、

$$
\|A^{*'}UA\|_{\mathrm{HS}'}^2=2|3/\sqrt2|^2=9.
$$

元の二乗ノルムはいずれも1なので、それぞれ3倍と9倍です。

[RHP40の新しい平行移動の選択](../RHP40/index.md#prop-rhp40-new-translate)で使用する第一・第二のモーメントは同じ写像を使います。一方を確率測度、他方をTamagawa測度のままで計算すると係数がずれます。

[canonical の構成責務表](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/register.tex)では F6 の周期の倍率と F7 の形式次数・内形式の比較が別の責務です。質量公式の証明から形式次数の一致を結論することも、形式次数の一致から両方のモーメントの上界を結論することもできません。

## 4. 保型性持ち上げの原典と二方向の比較

[RHP46の点における成分消失条件](../RHP46/index.md#def-rhp46-component-condition) は、指定した素イデアル以下のすべての素イデアルに一つのイデアルが含まれるかを問う条件です。素イデアルは商環が整域となる真のイデアルです。ここでは原典と応用で環が異なるため、環準同型に沿ってこの条件を移す必要があります。

Allen–Newton–Thorne, [Automorphy lifting for residually reducible l-adic Galois representations, II, Theorem 4.1](https://doi.org/10.1112/S0010437X20007484)（Compositio Math. 156, 2020）では、所定の大域変形環 $R_{\mathcal S_1}$ の標数 $\ell$ の素イデアル $\mathfrak p$ で $\dim(R_{\mathcal S_1}/\mathfrak p)=1$ となるものを扱います。

原典の第3.2節では、指定された素点での Frobenius の作用行列 $M$ に対して、[行列式で定まる多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial)

$$
\det(XI_n-M)
$$

を考えます。ここで $X$ は不定元、$I_n$ は階数 $n$ の単位行列です。$P_{\mathcal S_1}$ は、これらの多項式の係数が表現変形環の中で位相的に生成する部分環です。

$J_{\mathcal S_1}$ はこの部分環から指定のHecke環への写像の核です。普遍行列式変形環そのものと同一視するには別の根拠が要ります。仮定のもとで、そのイデアルを表現変形環へ拡大したものについて

$$
J_{\mathcal S_1}R_{\mathcal S_1}\subseteq Q
\quad \quad (\text{すべての素イデアル }Q\subseteq\mathfrak p)
$$

を得ます。原典の条件 (i)–(vi) には、$J_{\mathcal S_1}R_{\mathcal S_1}\subseteq\mathfrak p$、genericity、所定の補助素点における局所条件、残余表現のprimitive・Schur条件、円分拡大後の条件、$\ell>3$ と $\ell\nmid n$ が含まれます。ここで $n$ は表現の階数です。補助素点 $v$ の剰余体の位数を $q_v$ とします。補助素点の条件には、$\ell^N$ が $q_v-1$ をちょうど割る場合の $\ell^N>n$ も含まれます。

例えば $n=3,4$ と $\ell=5$ の組は、$5>3$、$5\nmid 3,4$ を満たします。$N=1$ なら $5^N>4$ も満たします。しかし、これらの整数条件だけでは genericity（指定した慣性群の元で要求される指標の乗法的独立性など）や Schur条件（残余表現の自己準同型に関する条件）は確認できません。

原典第4.2節には局所体の拡大次数の条件もあります。各 $\ell$ 上の素点で

$$
[L_v^+:\mathbb Q_\ell]>\frac{n(n-1)}2+1
$$

を要求するため、階数3では4より大きく、階数4では7より大きいことが必要です。

[原典のDefinition 3.7とTheorem 4.1](https://doi.org/10.1112/S0010437X20007484) では、各 $\ell$ 上の素点で指標が相異なるだけでなく、ある一つの慣性群の元で指標値が乗法的に独立であることを要求します。さらに商環が整域で、その分数体上の表現が絶対既約であることも必要です。

例えばある位数無限の指標 $\alpha$ から作った $\alpha,\alpha^2,\alpha^3$ は相異なりますが、任意の元 $s$ で $\alpha^2(s)=\alpha(s)^2$ です。従って一つの元での乗法的独立性を満たしません。単なる指標の相異性では不十分です。

[AdriazolaのPCVB-V15/D-11比較](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/literature/S4-kato-thorne.md)によれば、原版の P1core は通常性・極性を課した行列式変形環（ordinary polarized determinant ring）$B$ のイデアル $J$ と指定の点 $f$ を扱います。

点を与える体への写像の核を $\ker f$ とします。欲しい結論は、

$$
J\subseteq Q
\quad(\text{すべての素イデアル }Q\subseteq\ker f)
$$

です。原典は表現変形環についての結果なので、両者の環の写像と素イデアルの対応を示す必要があります。

環準同型 $\varphi$ によるイデアルの逆像 $\varphi^{-1}(Q')$ は $\varphi(b)\in Q'$ となる元 $b$ 全体です。拡大イデアル $\varphi(J)R$ は $\varphi(j)$（$j\in J$）を生成元とする $R$ のイデアルです。逆像の等式を満たす $Q'$ を選ぶことをここでは持ち上げと呼びます。

<a id="prop-rhp51-prime-descent"></a>
<!-- formal-statement-start -->
> **命題（素イデアル条件の降下）**
>
> 単位元を保つ可換環の準同型 $\varphi:B\to R$、イデアル $J\subseteq B$、素イデアル $p\subseteq B$ と $P\subseteq R$ を考え、$\varphi^{-1}(P)=p$ とします。次の二条件を仮定します。
>
> - 任意の素イデアル $Q\subseteq p$ に対し、$\varphi^{-1}(Q')=Q$ となる素イデアル $Q'\subseteq P$ が存在する。
> - 全ての素イデアル $Q'\subseteq P$ に対し、$\varphi(J)R\subseteq Q'$。
>
> このとき任意の素イデアル $Q\subseteq p$ に対して $J\subseteq Q$ が成立します。
<!-- formal-statement-end -->

### 証明の見取り図

原典を適用できる上の環へ素イデアルを持ち上げ、その結論を逆像で下の環に戻します。

<!-- proof-start -->
### 証明

$Q\subseteq p$ を任意に取り、第一条件で $Q'$ を選びます。任意の $j\in J$ について $\varphi(j)\in\varphi(J)R\subseteq Q'$ です。ゆえに $j\in\varphi^{-1}(Q')=Q$ です。$j,Q$ は任意だったので結論を得ます。
<!-- proof-end -->

成立例として、$B=R=\mathbb Z$、$\varphi$ を恒等写像、$J=(0)$、$p=P=(5)$ とします。

$(5)$ は商が $\mathbb F_5$ なので素イデアルです。$p$ 以下の素イデアルは $(0),(5)$ だけであり、それぞれ自分自身を $Q'$ に取れます。

また $\varphi(J)R=(0)$ はどちらにも含まれます。よって二条件を満たし、下の環で結論が成立します。

第一条件がないと、例えば $B=\mathbb Z,R=\mathbb F_5,p=(5),P=(0),J=(5)$ において $\varphi$ を剰余写像とすれば、上の環では $\varphi(J)R=0$ です。しかし下の素イデアル $(0)\subseteq(5)$ は上へ持ち上がらず、$J\not\subseteq(0)$ です。これが環の比較を省略できない理由です。

ただし原典の二つの環の間では、素イデアルの持ち上げをさらに説明できます。[Allen–Newton–ThorneのProposition 3.2](https://doi.org/10.1112/S0010437X20007484) は、同論文の仮定の下で

$$
P_{\mathcal S}=R_{\mathcal S}^{\mu_2^d}
$$

を与えます。ここでは $R_{\mathcal S}$ は普遍表現変形環、$d$ は残余表現の既約成分数です。$\mu_2^d$ は各成分に符号を掛ける有限群で、右辺はこの作用で不変な元からなる環です。

ここから先では添字を省き、下の環を $P_0=P_{\mathcal S_1}$、上の環を $R=R_{\mathcal S_1}$ とします。上の包含は整拡大です。実際、任意の $b\in R$ に対して

$$
\prod_{\gamma\in\mu_2^d}(X-\gamma b)
$$

はモニック多項式で、その係数は群の作用で不変、従って $P_0$ に属します。恒等元の因子があるため $X=b$ を代入すると零です。

定理4.1を適用する上の環の素イデアルを $\mathfrak p$、その逆像を $\mathfrak q=\mathfrak p\cap P_0$ とします。任意の下の素イデアルの鎖 $Q\subseteq\mathfrak q$ について、まず $Q$ の上に素イデアル $Q'$ を選びます。

その理由を確認します。$P_0$ の $Q$ の外にある元を可逆にした局所環と、同じ元を $R$ で可逆にした環との間にも、整拡大が成立します。後者の極大イデアルを一つ選んで商を取ると、体が下の環の商である整域上整になります。体に整に埋め込まれた整域は体です。実際、その整域の非零元 $a$ の逆元がモニック方程式を満たすので

$$
(a^{-1})^m+c_{m-1}(a^{-1})^{m-1}+\cdots+c_0=0
$$

に $a^{m-1}$ を掛ければ、$a^{-1}$ がその整域に属します。従って極大イデアルの逆像は下の局所環の唯一の極大イデアルです。元の環へ逆像を取ると $Q'\cap P_0=Q$ になります。

次に整拡大 $P_0/Q\subseteq R/Q'$ に同じ議論を適用して、素イデアル $\mathfrak q/Q$ の上に素イデアルを取ります。商写像で戻せば $P'\supseteq Q'$ で $P'\cap P_0=\mathfrak q$ となります。こうして上の鎖が構成できました。

定理4.1のgenericityには分数体上の絶対既約性が含まれるので、原典のProposition 3.2(ii)で $\mathfrak q$ 上の素イデアルには群が推移的に作用します。従ってある群の元 $\gamma$ で $\gamma P'=\mathfrak p$ となり、

$$
\gamma Q'\subseteq\mathfrak p,\qquad
(\gamma Q')\cap P_0=Q
$$

です。最後の等式は群が下の環の元を固定することから従います。このように、原典内の二環の間では指定した素イデアルの下に持ち上げられます。上の[素イデアル条件の降下](#prop-rhp51-prime-descent)で定理4.1の結論を $P_0$ に戻せます。

残るのは応用側の環 $B$ からこの部分環への比較です。点、Hecke写像の核、局所変形条件を対応させなければ、原典内での降下だけでは $B$ 上の結論は得られません。

## 5. Selmer群と相互法則

同じ[比較報告の PCVB-V4/D-12](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/literature/S4-kato-thorne.md)は、Kato の [p-adic Hodge theory and values of zeta functions of modular forms](https://www.numdam.org/item/AST_2004__295__117_0/), Astérisque 295 (2004), Thm 14.2(1), pp.234–235 を候補に挙げます。[原典の第14.1–14.2節（印刷頁234–235）](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=119) で局所条件と定理の仮定・結論を確認します。

原典の仮定には、重さ $k\ge2$ の正規化newform、有限Abel拡大 $K/\mathbb Q$、係数体の有限素点 $\lambda$ でのGalois安定格子が含まれます。整数 $r$ の範囲条件は

$$
1\le r\le k-1,\qquad 2r\ne k.
$$

結論は、その格子 $T$ と捻った表現空間 $V$ について、離散係数 $V/T$ のSelmer群が有限であることです。ほとんどすべての有限素点 $\lambda$ では零になります。非中心捻りを扱う(1)にはL値非消滅や通常性の仮定はありません。偶数重さの中心捻りを扱う(2)とは区別します。

Selmer群はここでは大域コホモロジー類のうち指定した各局所条件を満たす類の群を指します。$\lambda$ の下にある有理素数を $\ell$ とします。係数体の $\lambda$ での完備化は $\mathbb Q_\ell$ 上の有限拡大です。

局所条件は有理係数で先に課します。$\ell$ 以外の有限素点では不分岐拡大への制限の核、$\ell$ 上では結晶周期環 $B_{\rm cris}$ を係数に加える写像の核です。無限素点の有理一次コホモロジーは零です。

離散係数の条件は、これらの有理局所条件を $V\to V/T$ で写した像です。離散係数で独立に不分岐条件を課すことと同一とは限りません。

$k=2e+1,r=e,e\ge1$ を代入すると

$$
1\le e\le2e,\qquad 2e\ne2e+1.
$$

従ってこの範囲条件は満たされますが、係数体、局所条件、Hecke射影の対応は別に示す必要があります。

有理Selmer群の像が有限な群に入る場合も、単に「有限だからゼロ」とはいえません。像の $\ell$ 倍写像が全射であり、かつ像が有限 $\ell$ 冪位数群であるとします。

位数が $\ell^h$ 以下なら $m\ge h$ で $\ell^m$ が群全体を零にします。全射性を繰り返し使えば、任意の像の元 $z$ に対して像の元 $w$ を選んで

$$
z=\ell^m w=0
$$

と書けます。これは [可除群から有限群への像](../RHP46/index.md#prop-rhp46-divisible-finite) のうち $\ell$ 冪位数群の場合です。像の $\ell$ 倍写像が全射であることを用いており、元の余サイクルの消滅には係数比較も要ります。

### 係数体を取り替えても局所条件が保存される理由

同じ古典的newformのFourier係数を $a_j$ とします。原典の数体を $F=\mathbb Q(a_j:j\ge1)$ とします。複素数体と $\overline{\mathbb Q}_\ell$ の間の体同型 $\iota^{-1}$ を $F$ に制限した埋め込みを使います。[係数体の定義](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PublishedTheorems/QuotRepMk.lean) は

$$
E=\mathbb Q_\ell(\iota^{-1}(a_j):j\ge1)
$$

です。$F$ が数体なので有限個の係数だけで生成できます。その像を $\mathbb Q_\ell$ に添加した有限拡大 $E$ は完備です。従って $\iota^{-1}(F)$ の閉包は $E$ に含まれます。

逆にこの閉包には $\mathbb Q$ の閉包である $\mathbb Q_\ell$ と各係数の像が含まれます。従って閉包は $E$ そのものです。これは、$\iota^{-1}$ が定める有限素点での完備化との一致です。別のnewformを使った場合まで係数体が一致するわけではありません。

局所条件の係数拡大について、有限拡大 $E'/E$ 上で見つけた余境界の証人を $E$ へ戻す操作を考えます。表現行列は $E$ に属すると仮定します。

$E'$ の $E$ 基底を $1,b_2,\ldots,b_d$ と選び、第一成分を取る $E$ 線形写像を $r:E'\to E$ とします。

結晶周期環を係数に加えた空間でこの写像を各座標に作用させます。周期環の因子には恒等写像を作用させます。Galois作用を $g\cdot$ と書くと、表現行列の成分が $E$ に属するため、この写像は作用と可換です。

例えば $E'=E(\alpha)$ が二次拡大であれば $r(u+v\alpha)=u$ です。$u,v$ が $E$ 係数の列ベクトルで、表現が $E$ 上の行列 $M$ で作用する場合は

$$
r(M(u+v\alpha))=Mu
$$

です。ここで $r$ は各座標に適用します。元の表現の連続な余サイクルを $c$ とします。したがって、拡大係数の証人 $x'$ に対して

$$
c(g)\otimes1=g\cdot x'-x'
$$

が成り立つなら、第一成分を取った証人 $x$ でも

$$
c(g)\otimes1=g\cdot x-x
$$

が成立します。元の余サイクルの値が $E$ 上にあることが必要です。不分岐局所条件の証人にも同じ第一成分の操作を適用できます。

この比較には、周期環のGalois作用が同じであることも必要です。[具体的な結晶周期環への比較写像](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/AdicCompletionLocal/LocTied.lean) は環の同型 $u$ と、各 $g$ に対する

$$
u(g\cdot b)=g\cdot u(b)
$$

を与えます。スカラーも保存するので、表現空間の因子を固定して周期環の因子へ $u$ を作用させれば、上の余境界の等式をそのまま移せます。逆写像も同じ等式を保ちます。

### 有理係数の消滅までの極限

有限係数体上のGalois安定格子 $T$ を固定します。Katoの有限性定理が適用でき、有理局所条件を満たす類が有限な離散Selmer群へ写るとします。上で確認した可除性により、その像は零です。

連続な余サイクル $c$ の離散係数への像が零であっても、ただちに $c$ が有理係数の余境界だとはいえません。

各整数 $n\ge1$ について $\ell^{-n}c$ も有理局所条件を満たすので、その離散係数の類も零になります。従って離散余境界の証人を持ち上げた $v_n$ が存在して、

$$
\ell^{-n}c(g)-(gv_n-v_n)\in T
$$

となります。両辺を $\ell^n$ 倍して $w_n=\ell^n v_n$ と置けば

$$
c(g)-(gw_n-w_n)\in\ell^nT.
$$

格子は有限生成なのである定数 $C$ で有界です。従って誤差の上限は $C\ell^{-n}$ 以下であり、$g$ に関して一様に零へ収束します。

連続写像の空間で $w\mapsto(g\mapsto gw-w)$ の像を考えます。これは有限次元空間からの線形写像の像であり、有限係数体上の有限次元部分空間なので上限ノルムに関して閉じています。従って一様極限 $c$ も余境界です。

この論証は、同じnewform・表現・局所条件でKatoの有限性を適用できる場合に有理Selmer群の消滅を与えます。Hecke射影の存在をこの消滅から直ちに結論することはできません。

相互法則の正規化では、素点の一様化元に対応するFrobeniusを算術型にするか、その逆の幾何型にするかを区別します。例えば指標 $\chi$ が算術Frobeniusに $\zeta_3=\exp(2\pi i/3)$ を割り当てるなら、幾何Frobeniusでは $\zeta_3^{-1}$ です。これらは異なります。GC-1.9 は Harris–Taylor におけるFrobeniusの向きと構成側の規約の比較であり、[台帳](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/literature/README.md)で未照合事項です。逆元を取ることが必要な場合の式を確認しただけで、実際の対応が確定したわけではありません。

## 6. 絶対定数と固定パラメータ依存

[RHP44の連鎖の高さ評価](../RHP44/index.md#thm-rhp44-chain-height)や[RHP48の局所許容値](../RHP48/index.md#prop-rhp48-global-allowance)を結合するとき、有限個の場所ごとの定数と、変動するデータに依存する定数を区別します。例えば $\eta>0$ を固定すると、固定した $q$ に対する $C(q)x^{-\eta}$ は $x\to\infty$ で零になりますが、$q=x$ と動かして $C(q)=q$ とすると $\eta<1$ では発散します。

また内積を $s>0$ 倍する場合を考えます。[Arakelov次数の基底独立性](../RHP18/index.md#thm-rhp18-degree-independence) で扱ったように、独立なベクトル $v_1,\ldots,v_n$ のGram行列は内積を成分に並べた $K=(\langle v_i,v_j\rangle)_{i,j=1}^n$ です。RHP18の第2変数線形の規約と3節の第1変数線形の規約ではGram行列が互いに複素共役になります。その行列式は正の実数なので、どちらの規約でも同じ二乗共体積を表します。新しい内積では各成分が $s$ 倍なので $K'=sK$ です。行列式の各列から $s$ をくくると

$$
\det K'=s^n\det K,\qquad
\log\det K'-\log\det K=n\log s.
$$

これは二乗共体積の対数への補正です。定数の倍率が深いレベルで変わる場合は、$n\log s$ が許容する誤差の範囲内に入るかを別に調べます。

## 7. Rallis公式の使用範囲の改訂

[Rubinstein v1.5.15, pp.6–7](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf#page=7)（12月11日改訂）の比較表では、Theorem C の各段で必要となる定理を明確にしています。変更は説明上のもので、Lean証明を変更したのではありません。

| 段階 | 今回の版で区別する入力 |
| --- | --- |
| 14(a) | Rallisのtower argument、Tate積分と小さいtheta積分、等階数での強近似 |
| 14(b) | Weilの絶対収束範囲 $m>2n$ のSiegel–Weil公式 |
| 14(c) | この範囲でのdoubling methodによるRallis内積公式 |
| 14(d) | $z>1$ での内積公式と不分岐Euler積、$z=1$ での等階数2の交換恒等式 |
| 14(e) | 相対的な高さを制御するStickelbergerノルム関係とGaussノルム評価 |
| 14(f) | 分母を制御するGalois表現・Selmer群・Euler系・Taylor–Wiles |

例えば $n=2,m=5$ なら $5>4$ で絶対収束範囲内ですが、$m=4$ は境界であり、同じ定理を直接使うことはできません。$z=1$ の恒等式にも別の根拠が必要です。一般の正則化Siegel–Weil公式や$\ell$を法とするL値の非消滅をこの版の必須入力に数えないことも重要です。ただしこの版は A・B・C の証明を概説しており、原典の全適用を証明したものではありません。

## 8. 原典・適用の照合表

| 責務 | 比較する資料・確認できたこと | 残る接続 |
| --- | --- | --- |
| 短い形式と局所利得 | [RHP37の射影評価](../RHP37/index.md#prop-rhp37-projection-bound)、canonical A | 積分格子の選択、局所利得と余長を同じデータで成立させる |
| 次元と周期 | [RHP40の質量公式](../RHP40/index.md#prop-rhp40-free-level-mass)、canonical F6/F7 | 測度の倍率・形式次数・二モーメントの一様評価 |
| 長い形式 | [RHP44の欠損予算](../RHP44/index.md#prop-rhp44-defect-budget)、Liu v2 Prop. 5.2 | 一つの独立族に対する高さ、双対比較、実際の補完ベクトル |
| 整数合同 | [RHP48の分母除去](../RHP48/index.md#prop-rhp48-clearing-once)、Kisin/Wach、Taylor–Wiles–Kisin | 結晶的条件と整数比較、環と素イデアルの対応 |
| K1 | [RHP49の共通整数評価](../RHP49/index.md#prop-rhp49-common-integer) | 旧K理論経路と奇成分経路を別に扱う |
| 解析 | [RHP50の一シフト判定](../RHP50/index.md#thm-rhp50-conditional-rh) | 算術入力の供給。片側判定だけで供給を証明したとはいえない |

文献台帳も母集団を区別します。[原版の文献台帳](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/literature/README.md)は主行180件（子行を含め381件）で、3件は直接一致、56件は導出による一致、1件は修正可能な不一致、10件は外部責務ではなく、12件は専門家確認待ち、98件は原典未取得です。合計は $3+56+1+10+12+98=180$ です。

[community版 REFERENCES](https://github.com/leanprover-community/riemann-hypothesis/blob/d2b019fd1a88c07003e3c33d0c2e890bf5d7190e/REFERENCES.md)の別集計は225件（88件は直接位置確認、7件は位置なし、31件は二次文献で位置確認、99件は著作のみ特定）で、119ファイルは対象外です。旧Sernau版の228件とも別の集計です。引用箇所の特定は、適用の全条件の証明とは異なります。

優先的に閉じるべき適用責務は P1core の環比較、Kato の係数・局所条件の一致、ユニタリ群の定数項公式 PCVB-V13/Fth-2、Taylor–Wiles–Kisin PCVB-D-9、Harris–Taylor GC-1.9、Row0b GC-1.0 です。[Liu v2](https://arxiv.org/abs/2611.38136v2)と[Rubinsteinの解説資料](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)は別の自然言語化の経路として次講で比較します。

## 9. 演習

<a id="ex-rhp51-a1"></a>
### RHP51-A1 商測度の倍率
- Level: A

群の測度を6倍、部分群の測度を2倍にすると商測度は何倍になりますか。

<!-- solution-start -->
[商測度の倍率の伝播](#prop-rhp51-quotient-scale)で $c=6,d=2$ とすると $c/d=3$ です。内側が2倍、外側が3倍で全体は6倍になります。
<!-- solution-end -->

<a id="ex-rhp51-a2"></a>
### RHP51-A2 質量と形式次数
- Level: A

質量が12、形式次数が5である同じ測度を4倍すると、それぞれと積はどうなりますか。

<!-- solution-start -->
質量は $4\cdot12=48$、形式次数は $5/4$ です。行列係数の積分が4倍になるので形式次数はその逆数の倍率です。積は $48\cdot5/4=60=12\cdot5$ です。
<!-- solution-end -->

<a id="ex-rhp51-a3"></a>
### RHP51-A3 階数の仮定
- Level: A

Allen–Newton–Thorne Thm 4.1 の整数条件 $\ell>3,\ell\nmid n$ において、$(n,\ell)=(3,3),(4,5),(4,2)$ を判定してください。

<!-- solution-start -->
$(3,3)$ は $3>3$ が偽で、さらに $3\mid3$ です。$(4,5)$ は $5>3,5\nmid4$ なのでこの二条件を満たします。$(4,2)$ は $2>3$ が偽で、$2\mid4$ です。二条件に合格しても原典の残りの仮定を満たしたとはいえません。
<!-- solution-end -->

<a id="ex-rhp51-a4"></a>
### RHP51-A4 重さの範囲
- Level: A

$k=7$ とし、$r=3,7$ が $1\le r\le k-1,2r\ne k$ を満たすか調べてください。

<!-- solution-start -->
$k-1=6$ です。$r=3$ では $1\le3\le6$ と $6\ne7$ が成立します。$r=7$ は $7\le6$ が偽なので範囲外です。
<!-- solution-end -->

<a id="ex-rhp51-b1"></a>
### RHP51-B1 モーメントのずれ
- Level: B

元の第一の二乗ノルムが10、混合モーメントが7で、$\alpha=3,\beta=2$ とします。新しい値を求めてください。

<!-- solution-start -->
[内積変更によるモーメントの倍率](#prop-rhp51-moment-scale)により第一は $(2/3)10=20/3$ です。混合モーメントは $(2/3)^2 7=28/9$ です。第一の倍率をそのまま第二へ用いると $14/3$ となり誤ります。
<!-- solution-end -->

<a id="ex-rhp51-b2"></a>
### RHP51-B2 素イデアル比較の必要性
- Level: B

$\mathbb Z\to\mathbb F_7$ について $J=(7)$ とします。上の環で $J$ の像が消えることから下の環の全素イデアルが $J$ を含むと推論できない理由を説明してください。

<!-- solution-start -->
上の唯一の素イデアル $(0)$ の逆像は $(7)$ です。下には $(0)\subseteq(7)$ がありますが、上の環にこの逆像をもつ素イデアルはありません。実際 $7\notin(0)$ です。[素イデアル条件の降下](#prop-rhp51-prime-descent)の第一条件が欠けています。
<!-- solution-end -->

<a id="ex-rhp51-b3"></a>
### RHP51-B3 深いレベルでの計量変更
- Level: B

$x>1$、独立族の大きさ $n=8$、内積の倍率 $s=x^3$ とします。Gram行列式の対数への補正が $16\log x$ 以下か判定してください。

<!-- solution-start -->
6節のGram行列の成分比較より、8列のそれぞれが $s=x^3$ 倍されます。行列式の倍率と対数の補正は

$$
s^8=(x^3)^8=x^{24},\qquad \log(s^8)=24\log x.
$$

$x>1$ なので $\log x>0$、従って $24\log x>16\log x$ となり、予算を超えます。各 $x$ で全ベクトルに共通の倍率であっても、$x$ とともに変動するので誤差を無視できません。
<!-- solution-end -->

<a id="ex-rhp51-c1"></a>
### RHP51-C1 適用条件の総合判定
- Level: C

ある論証で Allen–Newton–Thorne Thm 4.1 の適用を検討します。階数4、$\ell=5$ とし、質量8、形式次数3の積を次元の評価に利用するとします。質量の測度だけ2倍になり、変形環間の素イデアルの持ち上げは未確認です。さらにKatoの重さが $k=5,r=2$ です。どの条件を満たし、何が不足していますか。

<!-- solution-start -->
整数条件は $5>3$、$5\nmid4$ です。Katoの原典の範囲は $1\le2\le4$ と $4\ne5$ で満たされます。しかし前者には環と素イデアルの比較、genericity等が、後者には係数格子と局所条件の比較が残ります。

質量だけを2倍すると $16\cdot3=48$ となり、元の積 $8\cdot3=24$ と異なります。同じ測度へそろえれば形式次数も $3/2$ に変わり、$16\cdot3/2=24$ です。したがって測度の整合を示すことと、二つの原典の適用を示すことが別々に必要です。成立した整数条件から全経路の成立を結論することはできません。
<!-- solution-end -->
