# RHP56 一シフト経路の閉包・残責務の再判定

## 1. 何が閉じれば何が従うか

[RHP55の同一周期データによる一シフト予算](../RHP55/index.md#thm-rhp55-node-budget)は、局所行列式の利得と傾きの損失を一つの式にまとめました。本講では、もう一つの会計である [JustRH §18](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/JustRH/sec18_assembly.tex) の誤差評価を導き、両者の条件付き帰結と残る存在問題を区別します。

同じ点 $x$ における有限非空な語集合 $W$ の平均を、正の階数 $d_u=\operatorname{rk}N_u$ を重みとして

$$
\langle f_u\rangle=\frac{\sum_{u\in W}d_u f_u}{\sum_{u\in W}d_u}
$$

とします。以下の $e_i$ は JustRH の非負の誤差上界であり、Paper 2 の符号付き会計項 $E_i$ と同一ではありません。$D_{u_0}$ は [RHP50の一シフト判定](../RHP50/index.md#thm-rhp50-conditional-rh) に使う許容シフト $u_0$ の算術的超過量です。

## 2. 源格子の広がりと粗い予算

$x>1,\varepsilon>0,y=x^\varepsilon$ とします。$\mathcal B>0$ は [RHP50の一シフト尺度](../RHP50/index.md#prop-rhp50-one-shift-budget) です。

$e_{2,u}$ は語ごとの源格子損失の上界で、その階数加重平均を $\bar e_2=\langle e_{2,u}\rangle$ と書きます。

各語の基準格子を $M_u$、[平均傾きと最大傾き](../RHP19/index.md#def-rhp19-extreme-slopes) を $\mu^M_u,\mu_{\max}(M_u)$ とします。

正のスカラーを $T_u$、高さの会計係数を $A\ge0$ として

$$
V_M=\max_u(\mu_{\max}(M_u)+A\log T_u)
-\langle\mu^M_u+A\log T_u\rangle
$$

と置きます。これは最大傾きが全語の平均よりどれだけ大きいかを表します。最大値が平均以上なので $V_M\ge0$ です。

第55講の源格子の会計と同様に、JustRH §13 の式 period-spread が使える状況を仮定します。$E_u$ は語ごとの補正、$m,A,g$ は共通の会計パラメータ、$R_u\ge0$ は丸め損失、$h_u=h_*-A\log T_u$ は高さの上界です。補正後の上端と平均の差を $U\ge0$ とします。源格子評価から

$$
U\le\max_u(\mu_{\max}(M_u)-E_u-h_u-R_u)
-\langle\mu^M_u-E_u-h_u\rangle+\bar e_2
$$

を得ているとします。ここでは $\bar e_2$ がこの平均比較に必要な全費用を抑えていることが必要です。$\xi_u=E_u-mAg$ が $|\xi_u|\le e_5$ を満たせば、共通の $mAg,h_*$ は差で消えます。$R_u\ge0$ を最大値の上界で落とすと

$$
U\le V_M+\bar e_2+\langle\xi_u\rangle-\min_u\xi_u
\le V_M+\bar e_2+2e_5
$$

です。第一の不等式では、上端を大きくする最大側の補正を $-\min\xi_u$ で抑え、平均側の補正をその平均で評価しています。$\langle\xi_u\rangle\le e_5$、$\min_u\xi_u\ge-e_5$ なので最後の二項の差は $2e_5$ 以下です。

<a id="prop-rhp56-coarse-budget"></a>

<!-- formal-statement-start -->
> **命題（一シフトの粗い誤差予算）**
>
> $x>1,\varepsilon>0,y=x^\varepsilon,\mathcal B>0$ とする。全ての誤差上界 $e_i,\bar e_2,V_M$、源格子評価の尺度 $b$ は非負、$U\ge0,A\ge0$ とし、同一の許容データで
>
$$
D_{u_0}\le e_1+\bar e_2+e_3+e_4+e_5+Ae_6+e_7,
$$
>
$$
e_3\le8U+12b,\qquad U\le V_M+\bar e_2+2e_5
$$
>
> を仮定する。$17e_5+12b+e_4+Ae_6+e_7=O_\varepsilon(y\mathcal B)$ なら
>
$$
D_{u_0}\le e_1+9\bar e_2+8V_M+O_\varepsilon(y\mathcal B).
$$
>
> さらに $V_M=O_\varepsilon(y\mathcal B)$ なら $8V_M$ も誤差へ吸収できる。全ての $O_\varepsilon$ の定数は窓とメッシュ点に独立とする。
<!-- formal-statement-end -->

### 証明の見取り図

第三の誤差に広がりの上界を代入すると、第二の誤差が追加で八回現れます。

<!-- proof-start -->
### 証明

$$
e_3\le8V_M+8\bar e_2+16e_5+12b.
$$

これを最初の会計不等式へ代入すると

$$
D_{u_0}\le e_1+9\bar e_2+8V_M+
17e_5+12b+e_4+Ae_6+e_7.
$$

仮定された一様上界で最後の五項をまとめます。$V_M$ についても同じ一様上界があれば吸収できます。
<!-- proof-end -->

例えば原典で使う源格子評価では、$N_T$ は重み集合の大きさ、$m$ は持上げ回数、$k$ は重みパラメータ、$a$ は算術的な規模のパラメータです（次節以降の保持率 $a=D/D'$ とは別です）。原典の上界が $\max\mu_{\max}(M_u)=O_\varepsilon(N_Tay)$、$-\langle\mu^M_u\rangle=O_\varepsilon(N_Tay(1+m/k))$ を上から抑え、$m/k\le1/x$、$A\le2N_Ta$、$\log(T_{\max}/T_{\min})=O(\log k)$、$\log k=O_\varepsilon(y)$、$N_Ta\le\mathcal B$ なら

$$
V_M\le\max\mu_{\max}(M_u)-\langle\mu^M_u\rangle+
A\log(T_{\max}/T_{\min})
=O_\varepsilon(y\mathcal B).
$$

ここでは各上界を仮定として使っています。深いレベルで高さの定数が一様かどうかは[RHP44の一様高さの証人](../RHP44/index.md#def-rhp44-uniform-height)と照合する必要があります。

## 3. 有理周期写像の整数像費用

[RHP53の整数像部分格子と正規化指数費用](../RHP53/index.md#def-rhp53-integral-source)により、元の $N_u$ を整数像を持つ部分格子に制限する費用を $\ell_u^{\rm int}\ge0$ とし、$\bar\ell^{\rm int}=\langle\ell_u^{\rm int}\rangle$ とします。

JustRH §18 の粗い評価では、この代替を平均傾き評価だけに用いる場合、追加費用は $8\bar\ell^{\rm int}$ です。元の会計の他の項を同時に変更してよいわけではありません。

別の代替として、分母を払うスカラーが語ごとに異なり、高さの変化が $c_u\ge0$ とします。高さを $c_u$ だけ増やすと高さを引いた各傾きは $c_u$ だけ減ります。

平均は $\bar c=\langle c_u\rangle$ だけ下がり、上端の変化は高々 $-c_{\min}$（$c_{\min}=\min c_u$）です。

従って広がりの増加は高々 $\bar c-c_{\min}$。粗い第三誤差の係数8と、元の平均への復元費用 $\bar c$ から追加費用は

$$
8(\bar c-c_{\min})+\bar c=9\bar c-8c_{\min}.
$$

一律の分母なら $c_u=c$、追加費用は $c$ です。指数費用の方法とスカラー分母の方法のいずれかを採るなら、選んだ方法に応じた仮定と追加費用を一貫して使います。

## 4. 全区間評価による小さい係数

粗い係数9は、下側の欠損を大きく見積もった結果です。[全区間の傾き欠損評価](../RHP54/index.md#thm-rhp54-full-interval)は上側の寄与も使います。

以下では記号 $a$ を切り替えます。終域の階数 $D$ と中間空間の次元 $D'$ の比（保持率）を $a=D/D'\ge1/2$ とします。

元の高さを引いた始域傾きの平均を $s$、整数像への制限後の平均を $s-\ell$ とします。$\ell\ge0$ は階数加重平均した指数費用で、制限不要の場合は0です。

元の上側の広がりは $U$、終域の傾きの下端は $s-H$ 以上です。$v$ と $\eta$ は [RHP54の中心化射影の評価](../RHP54/index.md#lem-rhp54-centered-projector) に現れるGram誤差です。

<a id="thm-rhp56-refined-budget"></a>

<!-- formal-statement-start -->
> **定理（全区間評価による一シフト予算の改善）**
>
> $x\to\infty$、$y=x^\varepsilon$（固定 $\varepsilon>0$）、$\mathcal B>0$ とする。[粗い誤差予算](#prop-rhp56-coarse-budget)の第一会計不等式と広がりの評価を仮定し、$V_M,e_5,e_4,Ae_6,e_7=O_\varepsilon(y\mathcal B)$、$0\le b\le\mathcal B$ とする。
> $U,\ell\ge0$、$P=U+\ell$、$L=H+U$、$M=\min(L,P)$ とし、$H\ge0,\ 0\le v<1,\eta\ge0$ とする。全区間評価により
>
$$
e_3\le\frac1a
\left(\frac{\sqrt{\eta L}+\sqrt{\eta L+4B}}2\right)^2-U,\qquad
B=\frac{M+v\sqrt{LM}}{1-v},\qquad 1/2\le a\le1
$$
>
> を満たす第三誤差の上界が得られるとする。
> 一様に $0<\sigma\le1,\ \sigma\to0,\ H\le b/\sigma,\ v=o(\sigma),\eta=O(\sigma)$ とし、固定 $0<\delta<1$ について
>
$$
e_1+2\bar e_2+2\ell\le(1-\delta)y^5\mathcal B
$$
>
> が成り立つなら、十分大きい $x$ で $D_{u_0}\le y^5\mathcal B$ となる。定数と小さい $o$ の収束は全て許容窓・点について一様とする。
<!-- formal-statement-end -->

### 証明の見取り図

全区間の上側補正 $-U$ を残し、平方根の項を小さい誤差にまとめます。最後に固定された余裕 $\delta$ でその誤差を吸収します。

<!-- proof-start -->
### 証明

$M\le L$ だから $\sqrt{LM}\le L$ であり、

$$
v\sqrt{LM}\le v(H+U)\le (v/\sigma)b+vP .
$$

$v=o(\sigma)$ かつ $\sigma\to0$ より $v=o(1)$、従って

$$
B\le(1+o(1))P+O(b).
$$

また $\eta L=O(\sigma P+b)$ です。$c=\sqrt{\eta L}$ と書くと平方根を含む二乗は

$$
\left(\frac{c+\sqrt{c^2+4B}}2\right)^2
=B+\frac{c^2+c\sqrt{c^2+4B}}2
\le B+c^2+c\sqrt B .
$$

最後は $\sqrt{c^2+4B}\le c+2\sqrt B$ を用いました。$c\sqrt B=O(\sqrt{(\sigma P+b)(P+b)})$ です。積を展開して非負の各項の平方根の和で抑えると

$$
\sqrt{(\sigma P+b)(P+b)}
\le\sqrt{\sigma}P+\sqrt{\sigma bP}+\sqrt{bP}+b.
$$

$0<\sigma\le1$、$\sigma\to0$ より第一項は $o(P)$、第二項は $\sqrt{bP}$ 以下です。従って全体は $o(P)+O(b+\sqrt{bP})$ となります。ゆえに $1/a\le2$ と $P=U+\ell$ により

$$
e_3\le U+2\ell+o(P)+O(b+\sqrt{bP}).
$$

これを会計不等式に戻し、$U\le V_M+\bar e_2+2e_5$ と仮定された他の一様上界を使うと

$$
D_{u_0}\le e_1+2\bar e_2+2\ell+
o(P)+O(y\mathcal B+b+\sqrt{bP}).
$$

誤差予算の非負性から $\bar e_2,\ell=O(y^5\mathcal B)$。広がりの上界から $U=O_\varepsilon(y^5\mathcal B)$、従って $P=O_\varepsilon(y^5\mathcal B)$ です。$b\le\mathcal B$ と $y\to\infty$ より

$$
\frac{y\mathcal B}{y^5\mathcal B}=y^{-4},\quad
\frac b{y^5\mathcal B}\le y^{-5},\quad
\frac{\sqrt{bP}}{y^5\mathcal B}=O_\varepsilon(y^{-5/2}).
$$

全て0へ収束し、$o(P)/(y^5\mathcal B)$ も0へ収束します。従って残りの誤差の和を十分大きい $x$ で $\delta y^5\mathcal B$ 以下にできます。仮定した余裕と足せば結論です。
<!-- proof-end -->

JustRH §18 の小さい十分予算が $e_1+2\bar e_2$ または $e_1+2\bar e_2+2\bar\ell^{\rm int}$ となる理由です。上の証明は実際のtheta族の $v,\eta,H$ の一様評価を供給するものではありません。特に全区間を使う仮定を Paper 2 の切断評価だけで置き換えることはできません。

## 5. Paper 2 の予算を逆に解く

[単位上限付き周期の傾き移送](../RHP55/index.md#thm-rhp55-cap-transfer)で使った $F_\eta$ を用います。局所利得などを先に固定すると、残された傾き損失の許容値から必要なGram誤差を逆算できます。

<a id="prop-rhp56-inverse-budget"></a>

<!-- formal-statement-start -->
> **命題（傾き予算の逆判定）**
>
> $H>0,\ q\ge1,\ 0<\chi\le1,\ J,\eta\ge0$ とし、$j=\min(1,J/(\chi H))$、$D_{\rm fil}=H\min(1,qF_\eta(j))$ とする。許容値 $0<E<H$ について $z=E/(qH)$ と置けば
>
$$
D_{\rm fil}\le E
\quad\Longleftrightarrow\quad
j\le z,\qquad \eta z(1-z)\le(z-j)^2 .
$$
>
> $E=0$ なら条件は $J=\eta=0$ と同値で、$E\ge H$ なら常に成立し、$E<0$ なら成立しない。
<!-- formal-statement-end -->

### 証明の見取り図

切断が働かない範囲に戻し、大きい根の位置を二次式の符号で判定します。

<!-- proof-start -->
### 証明

$0<E<H$ だから $0<z<1$ で、$D_{\rm fil}\le E$ は $F_\eta(j)\le z$ と同値です。$F_\eta(j)\ge j$ なので $j\le z$ が必要です。$\eta=0$ では $F_0(j)=j$ で結論が従います。

$\eta>0$ では $F_\eta(j)$ は

$$
f(t)=(t-j)^2-\eta t(1-t)
$$

の大きい根です。

$0<j<1$ なら $f(j)<0$ なので、$t\ge j$ で $f(t)\ge0$ となるのは大きい根以上のときです。

$j=0$ なら根は $0$ と $\eta/(1+\eta)$ であり、$z>0$ なので同じ結論になります。

$j=1$ は $j\le z$ を満たせず $F_\eta(1)=1>z$ です。以上から二条件が必要十分です。

$E=0$ では $F_\eta(j)=0$ が必要十分であり、$F_\eta(j)\ge j$ と $F_\eta(0)=\eta/(1+\eta)$ から $j=\eta=0$。$H,\chi>0$ なので $J=0$ です。最後の二場合は $0\le D_{\rm fil}\le H$ から従います。
<!-- proof-end -->

例えば $H=4,q=1,\chi=1,J=1,E=2$ なら $j=1/4,z=1/2$ で、$\eta/4\le1/16$、つまり $\eta\le1/4$ が必要十分です。これは Paper 2 p.55 の逆判定の再構成です。

## 6. 窓の量化と解析への接続

固定した $\varepsilon$ ごとに、まず $J_{\rm win},K_{\rm mesh},c_\Delta,\kappa,\delta$ と誤差評価の定数を選びます。次に任意に大きい $Y$ で一組の素数対 $q,d$ を窓全体に選び、両端を含むメッシュ $Y=x_0<\cdots<x_\nu=Y^{3/2}$ を

$$
x_{i+1}-x_i\le K_{\rm mesh}x_i^{1-\kappa}
$$

で選びます。最後に各点 $x_i$ で許容データと一シフト $u_0$ を選びます。その点の全ての語・lift・局所評価は同じデータを使います。この順序が[RHP35の同一許容データの結合](../RHP35/index.md#prop-rhp35-uniform-conjunction)と[RHP50の疎メッシュ](../RHP50/index.md#def-rhp50-window-mesh)を両立させます。

粗い予算の場合に $e_1+9\bar e_2\le(1-\delta)x^{5\varepsilon}\mathcal B$、残りが $C_\varepsilon x^\varepsilon\mathcal B$ 以下なら、

$$
Y\ge(C_\varepsilon/\delta)^{1/(4\varepsilon)}
$$

の窓を取ることで、全ての点で $C_\varepsilon x^\varepsilon\le\delta x^{5\varepsilon}$ です。全区間の改善予算なら[改善定理](#thm-rhp56-refined-budget)の一様収束から同じ結論になります。

[RHP50の一シフト尺度比較](../RHP50/index.md#prop-rhp50-one-shift-budget)に戻します。ここでは同講の記法に戻り、$b=\exp(x^\varepsilon)$、$N_T=|T|$ は重み集合の大きさ、$n=|H|$ は円分方向の有限群の位数、$\delta_2=|T_2|/n$ は厚い節点の割合とします。第4節の $H$（傾きの下端幅）とは別です。$m$ は持上げ回数、$k$ は重みパラメータです。

$$
\mathcal B=N_Txb(1+m^2/k)+2nm^2bx^\varepsilon
$$

を解析側の正規化因子 $Q_{\rm an}=N_Tmb\delta_2/2>0$ で割ります。$Q_{\rm an}$ はRHP55で局所行列式の分母を払う整数 $Q_{\rm den}$ とは異なります。

$$
\frac{\mathcal B}{Q_{\rm an}}
=\frac{2x}{m\delta_2}+\frac{2xm}{k\delta_2}
+\frac{4nmx^\varepsilon}{N_T\delta_2}.
$$

同講の尺度条件は

$$
x^{1/2-\varepsilon}\le m\le x^{1/2+\varepsilon/2},\quad k\ge xm,
$$

$$
\delta_2\ge x^{-\varepsilon},\quad n/N_T\le2x^{\varepsilon/8}
$$

です。これらを適用すると第一項は $2x^{1/2+2\varepsilon}$ 以下、第二項は $2x^\varepsilon$ 以下です。

第三項は $8x^{1/2+21\varepsilon/8}$ 以下です。全て $x^{1/2+3\varepsilon}$ の倍数で抑えられるので、$D_{u_0}\le x^{5\varepsilon}\mathcal B$ から

$$
D_{u_0}/Q_{\rm an}\le12x^{1/2+8\varepsilon}.
$$

Paper 1 の他の一様条件も満たせば、解析的な誤差を含めた $G(x)\le16x^{1/2+8\varepsilon}$ がメッシュ上で成立します。任意に小さい $\varepsilon$ についてのこの評価と[RHP50の一シフト判定](../RHP50/index.md#thm-rhp50-conditional-rh)が RH を導きます。単一の $\varepsilon$ に対する有限個の数値実験ではこの結論は得られません。

## 7. 証明経路と残責務

同じ最終主張に至ることと、同じ証明を検証することは異なります。[RHP34の証明責務の消去](../RHP34/index.md#prop-rhp34-discharge)に照らして、前提が証明済みか仮定のままかを分けます。

| 経路 | 確認できる帰結 | 残る確認 |
| --- | --- | --- |
| 原版・可読版・compact版の形式証明 | 対象となる RH・Dirichlet GRH の形式命題。先行講で記録した独立検証報告の範囲 | 数学的再構成の全証明責務、外部定理の原典と実使用条件 |
| [Paper 1](https://arxiv.org/abs/2612.19682) | 仮説6.1からRHへの解析的帰着 | 一様な算術入力の供給 |
| [Paper 2（固定版）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/Paper_2_Automorphic_Periods/Paper_2_Automorphic_Periods.pdf) | 仮説7.9から定理7.10、Paper 1仮説6.1へ | 実際のtheta族、局所利得と終端包含、全条件の同時性 |
| [JustRH §18（固定版）](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/JustRH/sec18_assembly.tex) | 粗い予算・全区間予算から同じ算術的不等式へ | 一様な全区間条件と指数費用、窓全体での選択 |

[Paper 1のLeanリポジトリの固定版](https://github.com/jimjamzola/JustRH-Lean/tree/288e5cf1ae313f04122e1276fb7ada73cf6c1939) の条件付き含意と Paper 2 付録Bの非圧縮・単位上限・下端付きの形式化は、その前提を算術的に作る定理とは異なります。Paper 2 は一般重み付き圧縮や双対次数の評価も扱いますが、付録の形式化と同じ範囲ではありません。ここでは外部Lean環境を再ビルドしたという主張はしません。

五つの責務を再判定します。

| 責務 | 本講までで再構成した部分 | 未閉鎖の部分 |
| --- | --- | --- |
| 局所鎖・Hecke（RHP10–15） | [層による余長評価](../RHP15/index.md#prop-rhp15-length-layers)、局所行列式への移送 | 具体的な係数・像の利得・終端包含を同一データで証明 |
| 周期・重複度（RHP16–17） | [単位上限付き傾き移送](../RHP55/index.md#thm-rhp55-cap-transfer)、Gram条件から階数評価 | 実際のBessel因子分解、行空間・列空間と測度、全点での同時評価 |
| 高さ・局所項（RHP18–22） | [整数像費用](../RHP53/index.md#thm-rhp53-index-slope)、[全区間傾き評価](../RHP54/index.md#thm-rhp54-full-interval) | 深いレベルの一様性、元の計量と局所行列式・指数の同時評価 |
| twisted places（RHP23–29） | [局所損失の大域許容値](../RHP48/index.md#prop-rhp48-global-allowance)などの既習計算 | 環比較、局所仮定、Kato等の原典確認。旧K1代替案を原版に採用したとみなさない |
| 組立て・外部入力（RHP30–34） | 一シフト予算、量化順、条件付き解析帰着 | 上四責務と素数窓条件の同時充足、自然言語証明全体の独立再計算 |

外部原典の照合状況は[RHP51](../RHP51/index.md)、同一許容データの完成判定は[RHP52](../RHP52/index.md)と接続します。局所条件の候補名を列挙することは、それらが証明されたことを意味しません。逆に、別の形式証明の成立を否定する理由にもなりません。

## 8. 以後の比較課題

拡張Riemann予想（ERH）や Artin $L$ 関数の正則性（AHL）を学ぶ際には、零点の位置を抑えるための解析入力と、極の消失を含む整関数性の証明を別々に照合します。ここでの一シフト判定は $\zeta$ に対するものです。対象関数のEuler因子、素数和、許される極、規格化された誤差、量化された算術入力を特定してから、どの移送が再利用できるか判断します。新しい対象にRHの結論をそのまま移すことはできません。

RHPの予定講義は本講までです。ここで閉じたのは条件付き帰着の数学的な接続であり、未閉鎖の算術的存在問題が解けたという結論ではありません。

## 9. 演習

<a id="ex-rhp56-a1"></a>
### RHP56-A1 固定余裕
- Level: A

$C_\varepsilon=2,\delta=1/2,\varepsilon=1/100$ の粗い予算で十分な $Y$ の下界を求めてください。

<!-- solution-start -->
$2Y^{-4/100}\le1/2$、すなわち $Y^{1/25}\ge4$。従って $Y\ge4^{25}$ で全ての $x\ge Y$ に対する吸収が成立します。
<!-- solution-end -->

<a id="ex-rhp56-a2"></a>
### RHP56-A2 語ごとの分母
- Level: A

$\bar c=3,c_{\min}=1$ の粗い追加費用を求めてください。

<!-- solution-start -->
広がりの追加上界は $3-1=2$。係数8を掛けた16に元の平均への復元費用3を足して19です。
<!-- solution-end -->

<a id="ex-rhp56-a3"></a>
### RHP56-A3 係数の比較
- Level: A

$e_1=3,\bar e_2=2,\ell=1$ の場合、整数像費用を含む粗い予算の主要項と改善予算の主要項を比較してください。

<!-- solution-start -->
粗い式は $3+9\cdot2+8\cdot1=29$、[改善定理](#thm-rhp56-refined-budget)の式は $3+2\cdot2+2\cdot1=9$。ただし両者の残りの誤差と仮定は異なるので、この数値比較だけで改善定理の適用は保証されません。
<!-- solution-end -->

<a id="ex-rhp56-a4"></a>
### RHP56-A4 非一様な定数
- Level: A

誤差が $C_x x^\varepsilon\mathcal B$、$C_x=x^{4\varepsilon}$ のとき、固定した $\delta<1$ で吸収できるでしょうか。

<!-- solution-start -->
目標尺度で割ると $C_x x^{-4\varepsilon}=1$。$x$ を大きくしても0へ収束せず、$\delta<1$ にはなりません。定数の一様性が必要です。
<!-- solution-end -->

<a id="ex-rhp56-b1"></a>
### RHP56-B1 広がりの係数
- Level: B

$V_M=3,\bar e_2=2,e_5=1,b=1$ で、$U$ と $e_3$ の粗い上界を求めてください。$e_1=4,e_4=Ae_6=e_7=0$ なら全誤差はいくら以下ですか。

<!-- solution-start -->
$U\le3+2+2=7$。$e_3\le8\cdot7+12=68$。第一会計に代入すると $D_{u_0}\le4+2+68+1=75$。[粗い誤差予算](#prop-rhp56-coarse-budget)を展開しても $4+18+24+17+12=75$ です。
<!-- solution-end -->

<a id="ex-rhp56-b2"></a>
### RHP56-B2 Gram誤差の逆算
- Level: B

$H=4,\chi=q=1,J=1,E=2$ とします。$\eta=1/4$ と $\eta=1/2$ の場合を比較してください。

<!-- solution-start -->
[傾き予算の逆判定](#prop-rhp56-inverse-budget)より $j=1/4,z=1/2$。右側の二乗は $(1/2-1/4)^2=1/16$。$\eta z(1-z)$ は前者で $1/16$、後者で $1/8$。前者は等号で許容されますが後者は不成立です。

後者では予算上界が2を超えるという意味であり、実際の傾き損失が2を超えることまでは示していません。
<!-- solution-end -->

<a id="ex-rhp56-b3"></a>
### RHP56-B3 解析尺度の指数
- Level: B

$0<\varepsilon<1/52$ とし、第6節の尺度条件のもとで第三項 $4nmx^\varepsilon/(N_T\delta_2)$ の指数を計算してください。さらに全体へ $x^{5\varepsilon}$ を掛けた上界を求めてください。

<!-- solution-start -->
$n/N_T\le2x^{\varepsilon/8},m\le x^{1/2+\varepsilon/2},1/\delta_2\le x^\varepsilon$ なので係数は8、指数は $1/2+(\frac18+\frac12+1+1)\varepsilon=1/2+21\varepsilon/8$。第一項と第二項も含め $x\ge1$ で $12x^{1/2+3\varepsilon}$ 以下。$x^{5\varepsilon}$ を掛けて $12x^{1/2+8\varepsilon}$ です。
<!-- solution-end -->

<a id="ex-rhp56-c1"></a>
### RHP56-C1 一様予算と証明の到達点
- Level: C

$P\le3y^5\mathcal B,\ b\le\mathcal B$ とし、残りの誤差が $2y\mathcal B+4\sqrt{bP}$ 以下であるとします。改善予算に $\delta=1/2$ の余裕があるとき、十分な $y$ の条件を一つ示してください。この上界を一つの点で確認しただけで RH が得られるかも説明してください。

<!-- solution-start -->
目標尺度で割った残りの誤差は

$$
2y^{-4}+4\sqrt3\,y^{-5/2}
$$

以下です。各項を $1/4$ 以下にするには

$$
y^4\ge8,\qquad y^{5/2}\ge16\sqrt3
$$

で十分です。例えば $y\ge4$ なら $y^4\ge256$、$y^{5/2}\ge32>16\sqrt3$ なので両条件を満たします。

すると残りが目標尺度の半分以下で、主要項と合わせ目標尺度以下になります。

しかし一つの点の検算では素数対の窓全体の条件、全メッシュ点での同時許容データ、任意に小さい $\varepsilon$ と任意に大きい $Y$ の量化を満たしません。[RHP50の一シフト判定](../RHP50/index.md#thm-rhp50-conditional-rh)を適用するにはそれらが必要です。
<!-- solution-end -->
