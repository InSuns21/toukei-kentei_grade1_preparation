# RFL14 Hamiltonコンパクト性定理：時空間極限と単射半径

## 1. 拡大したフローの列から一つの解を取り出す

[有限時間特異点からの後方拡大列](../RFL13/index.md#cor-rfl13-backward-rescaling) では、異なる時刻を中心とした Ricci フローを拡大し、基点の曲率ノルムを1にそろえました。曲率の上界があれば [Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) により曲率の空間微分も抑えられます。しかし曲率が抑えられていても、短い閉測地線が縮んで空間の次元が失われることがあります。さらに一つの時刻で空間が収束しても、時刻ごとに比較写像を選び直したのではフローの時間微分を比較できません。

本講では、ある時刻の基点の [単射半径](../../RCG/RCG5/index.md#def-rcg5-injectivity-radius)（指数写像で接空間の球を重なりなく写せる半径の上限）を下から抑え、同じ比較写像で全時刻を比較することで、滑らかな極限のフローを作ります。

以下、各多様体は連結、境界なし、同じ次元 $n\ge2$ とし、各時刻の Riemann 計量が完備な [非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) を扱います。$\partial_t=\partial/\partial t$ は空間点と座標基底を固定した時間微分です。フロー方程式は

$$
\partial_t g=-2\mathrm{Ric}(g).
$$

$\mathrm{Rm}$ は [4共変曲率テンソル](../../GEO/GEO16/index.md#def-geo16-curvature)、$\mathrm{Ric}$ は [Ricci 曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar)、$|\cdot|_g$ はその時刻の計量によるテンソルノルムです。$\nabla^m$ はその計量の Levi-Civita 接続で空間方向に $m$ 回共変微分する演算子です。点 $p$ の [単射半径](../../RCG/RCG5/index.md#def-rcg5-injectivity-radius) $i_g(p)$ は、接空間の原点中心の開球上で指数写像が像への微分同相となる半径の上限です。

[基点付き滑らかな Cheeger–Gromov 収束](../../RCG/RCG7/index.md#def-rcg7-pointed-smooth-convergence) では、極限多様体の増大する開集合 $U_j$ から各多様体 $M_j$ への埋込み $\Phi_j$ を使い、引き戻し計量を比較しました。時空間の場合にはその写像を固定して、空間・時間の任意階の偏微分が局所一様に収束することを要求します。時間区間の右端を含む場合は、端点までの連続な片側微分を意味します。

<a id="def-rfl14-spacetime-convergence"></a>

<!-- formal-statement-start -->
> **定義（基点付き滑らかな時空間収束）**
>
> 各時刻で完備な基点付き Ricci フロー $(M_j,g_j(t),p_j)$ の時間区間を $I_j$ とする。区間 $I$ の任意のコンパクト部分区間が十分大きな $j$ の $I_j$ に含まれるとする。極限候補を同じ次元の各時刻完備な基点付き Ricci フロー $(M_\infty,g_\infty(t),p_\infty)$（$t\in I$）とする。
> $M_\infty$ の増大する開集合 $U_j$ と時間に依存しない滑らかな埋込み $\Phi_j:U_j\to M_j$ が存在し、各 $U_j$ は基点を含み、任意のコンパクト集合を最終的に含み、次を満たすとき基点付き滑らかな時空間収束という。

$$
\Phi_j(p_\infty)=p_j,\qquad
\Phi_j^*g_j(t)\longrightarrow g_\infty(t)
$$

> 収束は任意のコンパクト空間集合とコンパクト時間部分区間の積上で、固定座標による全ての空間・時間混合偏微分について一様である。端点を含む場合は片側微分を用いる。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl14-spacetime-convergence -->
**定義の確認**：$M_j=\mathbb R^n$、$p_j=0$、$g_j(t)=j^2 I_n$（$j\ge1$、$t\in\mathbb R$）を取ります。$I_n$ は Euclid 計量の行列です。

任意の非零ベクトル $v$ に対して $j^2v^Tv>0$ なので、滑らかな正定値計量です。係数は空間一定です。[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) に全て0の計量成分微分を代入すると接続係数は0です。[曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) の微分項と積の項も0です。時間微分0と Ricci フローの右辺0が一致します。距離は Euclid 距離の $j$ 倍なので完備です。

極限候補は Euclid 空間の静止フローとし、$U_j=B(0,j)$、$\Phi_j(x)=x/j$ とします。開球は増大し全コンパクト集合を最終的に含み、写像は像への微分同相で原点を保ちます。標準座標基底で $d\Phi_j=I_n/j$ です。引き戻しは、極限側の点 $x$ の接ベクトル $v,w$ を像側へ移して元の計量で測る操作です。[Riemann 等長写像](../../GEO/GEO12/index.md#def-geo12-isometry) で用いた計量の引き戻しの等式を接ベクトルに適用します。

$$
(\Phi_j^*g_j)_x(v,w)
=(g_j)_{\Phi_j(x)}(d\Phi_j(v),d\Phi_j(w))
=v^T(I_n/j)^T(j^2I_n)(I_n/j)w.
$$

任意の $v,w$ について成り立つので、行列の一致は双線形形式の一致を意味します。従って

$$
\Phi_j^*(j^2I_n)=(I_n/j)^T(j^2I_n)(I_n/j)=I_n.
$$

全ての時刻で計量が一致し、全混合偏微分の差も0です。時間区間はともに全実数であり、極限も連結完備です。従って定義の条件が全て成立します。
<!-- definition-example-end -->

時刻ごとに写像を取り替えてはいけない理由は、例えば Euclid 空間の静止計量 $I_n$ を $\Phi_t(x)=e^t x$ で引き戻すと分かります。ここで下付きの $t$ は写像の時間パラメータで、微分を表しません。$x$ を固定した $\partial_t\Phi_t(x)=e^t x$ と、空間微分 $d_x\Phi_t=e^t I_n$ は別の量です。引き戻し計量は

$$
\Phi_t^*I_n=(e^t I_n)^T I_n(e^t I_n)=e^{2t}I_n,
\qquad
\partial_t(\Phi_t^*I_n)=2e^{2t}I_n.
$$

曲率0にもかかわらず時間微分が0でなくなります。[時間依存の引き戻し](../RFL4/index.md#rfl4-time-dependent-pullback) では写像自身の時間変化が加わるためです。

## 2. Hamilton のコンパクト性定理

時刻0に空間を比較する写像を作り、他の時刻にもその写像を使います。曲率が時間区間で抑えられれば、長さは指数関数の範囲内でしか変化しません。この事実と導関数評価が、固定した座標のまま全時刻を扱う鍵になります。

<a id="thm-rfl14-hamilton-compactness"></a>

<!-- formal-statement-start -->
> **定理（Hamilton のコンパクト性定理）**
>
> 各時刻完備な滑らかな基点付き Ricci フロー $(M_j^n,g_j(t),p_j)$ の時間区間を $I_j$ とする。$M_j$ は連結で境界なし、次元は固定する。$I$ は0を含む区間で、0より前の時刻を含み、左端がある場合は含まない。右端を含んでもよい。任意のコンパクト部分区間 $J\subset I$ は十分大きな $j$ について $I_j$ に含まれるとする。
> その各 $J$ に対して有限な $K_J>0$ があり、十分大きな $j$ について

$$
\sup_{M_j\times J}|\mathrm{Rm}(g_j(t))|_{g_j(t)}\le K_J
$$

> とする。また、ある $i_0>0$ について十分大きな $j$ で

$$
i_{g_j(0)}(p_j)\ge i_0
$$

> と仮定する。このとき、部分列は区間 $I$ 上の各時刻完備な滑らかな基点付き Ricci フロー $(M_\infty^n,g_\infty(t),p_\infty)$ に基点付き滑らかな時空間収束をする。
<!-- formal-statement-end -->

### 証明の見取り図

まず0より前の小区間の曲率上界を Shi 評価へ入れ、時刻0で空間の全階導関数をそろえます。次に [基点付き滑らかな幾何的コンパクト性](../../RCG/RCG7/index.md#thm-rcg7-pointed-compactness) で比較写像を得ます。計量と接続の時間変化を使って同じ写像上で全時刻の空間導関数を抑え、フロー方程式から時間微分を抑えます。最後に対角抽出と計量比較により、方程式と完備性を極限へ移します。

<!-- proof-start -->
### 証明

**段階1：時刻0で空間を抽出する。**

$\delta>0$ を $[-\delta,0]\subset I$ となるよう選び、$K=K_{[-\delta,0]}$ とします。[Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) に時間変数 $u=t+\delta$、評価時刻 $u=\delta$ を入れます。各計量は完備なので全空間で

$$
|\nabla^m\mathrm{Rm}(g_j(0))|
\le C_{n,m}K(1/\delta+K)^{m/2}
\quad(m\ge1).
$$

$m=0$ は仮定の曲率上界です。時刻0の列に [基点付き滑らかな幾何的コンパクト性](../../RCG/RCG7/index.md#thm-rcg7-pointed-compactness) を適用します。固定次元、完備性、全階曲率評価および基点単射半径の下界がそろっているので、部分列、完備計量 $b$ を持つ基点付き極限多様体、比較写像 $\Phi_j$ が得られます。

$$
b_j=\Phi_j^*g_j(0)\longrightarrow b
\quad\text{in }C^\infty_{\mathrm{loc}}.
$$

以下はこの部分列を使い、$h_j(t)=\Phi_j^*g_j(t)$ とします。引き戻し写像は時間に依存せず、局所微分同相なので [Ricci フロー作用素の微分同相共変性](../RFL4/index.md#prop-rfl4-ricci-naturality) により $h_j$ もフロー方程式を満たします。$U_j$ 上の $h_j$ は完備である必要はありません。Shi 評価は完備な元の $M_j$ 上で先に使います。

**段階2：全時刻で正定値性を一様に守る。**

コンパクト区間 $[a,b_1]\subset I$（$a\le0\le b_1$）を任意に固定します。$a'<a$ で $[a',b_1]\subset I$ を取ります。$K=K_{[a',b_1]}$、$c=2\sqrt n K$ とします。

正規直交基底で [Ricci 曲率の縮約](../../GEO/GEO16/index.md#def-geo16-ricci-scalar) を用います。添字 $r,s,k$ は $1,\ldots,n$ を走り、ノルムの二乗は成分の二乗和です。[Cauchy–Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)から

$$
|\mathrm{Ric}|^2
=\sum_{r,s}\left(\sum_k \mathrm{Rm}_{krsk}\right)^2
\le n|\mathrm{Rm}|^2.
$$

固定した点の非零接ベクトル $v$ について、時刻によって $v$ を変えず、正定値性により対数を取れるので、$\partial_t h_j=-2\mathrm{Ric}(h_j)$ を使うと

$$
\left|\partial_t\log h_j(t)(v,v)\right|
=\frac{2|\mathrm{Ric}(h_j)(v,v)|}{h_j(t)(v,v)}
\le c.
$$

時刻0から時刻 $t$ まで積分し、指数を取ります。$t<0$ の場合も絶対値を取った評価なので

$$
e^{-c|t|}b_j\le h_j(t)\le e^{c|t|}b_j.
$$

これは各点の任意のベクトルに対する二次形式の大小です。固定コンパクト集合では $b_j\to b$ なので、大きな $j$ で $b/2\le b_j\le2b$ となります。従って $h_j$ と $b$ のノルムは各固定テンソル階数で一様に同値です。

**段階3：固定接続で空間の全階数を抑える。**

時間 $u=t-a'$ を [Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) に入れると $u\ge a-a'>0$ です。元の完備多様体の上で

$$
|\nabla^m\mathrm{Rm}(g_j(t))|
\le C_{n,m}K(1/(a-a')+K)^{m/2}.
$$

引き戻し後にも同じ評価が成立します。接続を時刻ごとに変えると座標微分の評価が得られないため、$D=\nabla^b$ を固定し、$A_j(t)=\nabla^{h_j(t)}-D$ と置きます。[二つの接続の差はテンソル場](../../GEO/GEO13/index.md#prop-geo13-connection-difference) なので、関数の微分項が相殺される $(1,2)$ 型テンソルとして扱えます。

時刻0では $b_j\to b$ が全階数で成立しているので、[Levi-Civita 接続の Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) を $b_j$ と $b$ に適用すると $D^r A_j(0)$ は全ての $r$ で局所一様に有界です。[Ricci フローにおける変分公式](../RFL2/index.md#cor-rfl2-flow-variations) により $B_j=\partial_t A_j$ は

$$
(B_j)^k_{il}
=-h_j^{kq}(\nabla_i\mathrm{Ric}_{lq}
+\nabla_l\mathrm{Ric}_{iq}-\nabla_q\mathrm{Ric}_{il}).
$$

ここで $\nabla=\nabla^{h_j(t)}$ は時刻 $t$ の空間接続、$h_j^{kq}$ は計量行列の逆行列成分です。$i,l,k,q$ は空間添字で、繰り返す $q$ は $1,\ldots,n$ の和を取ります。$\nabla h_j^{-1}=0$ なので $\nabla^r B_j$ は $\nabla^{r+1}\mathrm{Rm}$ の縮約であり、段階2のノルム比較と Shi 評価により $b$ ノルムで有界です。

[テンソル場の共変微分の座標表示](../../GEO/GEO13/index.md#prop-geo13-tensor-coordinate) を両接続について引き算します。接続の差の作用を $*$ で略記します。これは固定されたテンソル型での有限個の添字置換・縮約の和です。共変2テンソル $S$ の場合は

$$
(D_iS)_{kl}=(\nabla_iS)_{kl}
+(A_j)^q_{ik}S_{ql}+(A_j)^q_{il}S_{kq}.
$$

従って任意の型のテンソルでも符号を含めて $DS=\nabla S+A_j*S$ と書けます。$B_j$ を時間積分すると $A_j$ の上界を得ます。

帰納的に $D^i A_j$ が $i<r$ で有界と仮定します。$D^r B_j$ を展開すると、$\nabla^k B_j$（$k\le r$）と $D^i A_j$（$i<r$）の有限個の積の和になります。実際、$DB_j=\nabla B_j+A_j*B_j$ から出発し、$D(\nabla^kB_j)=\nabla^{k+1}B_j+A_j*\nabla^kB_j$ と積の微分を繰り返します。$A_j$ が現れるまでに微分を少なくとも一回使うため、$A_j$ にかかる微分階数は最大 $r-1$ です。帰納仮定から $D^rB_j$ が有界です。$D$ は固定されているので

$$
D^rA_j(t)=D^rA_j(0)+\int_0^tD^rB_j(s)\,ds.
$$

初期値と被積分関数の上界から $D^rA_j$ も有界となります。負の時刻では積分の向きが逆になるだけです。これで全階数が抑えられました。

さらに $\nabla h_j=0$ より $Dh_j=A_j*h_j$ です。積を順次微分すれば、$D^r h_j$ は $D^i A_j$（$i<r$）と $h_j$ の積の和になり、全階で有界です。固定座標で $D$ と偏微分の差は $b$ の接続係数を掛けた低階の項なので、座標偏微分も全階で有界になります。

**段階4：時間微分と対角抽出。**

固定座標で $x=(x^1,\ldots,x^n)$ とします。[Christoffel 係数公式](../../GEO/GEO13/index.md#prop-geo13-levi-civita-christoffel) と [曲率作用素の座標表示](../../GEO/GEO16/index.md#prop-geo16-tensoriality-coordinate) を縮約すると、Ricci 成分は逆計量と計量の一階・二階空間微分で表されます。$\partial$ を一つの座標 $x^k$ または時刻 $t$ による偏微分とすると、まず積の微分により

$$
0=\partial(h_jh_j^{-1})
=(\partial h_j)h_j^{-1}+h_j\partial(h_j^{-1}).
$$

第二項を残して左から $h_j^{-1}$ を掛けると

$$
\partial(h_j^{-1})=-h_j^{-1}(\partial h_j)h_j^{-1}.
$$

時間の場合は [逆計量の時間微分](../RFL2/index.md#prop-rfl2-inverse-variation) に一致します。段階2により逆行列も一様有界なので、$\partial_t h_j=-2\mathrm{Ric}(h_j)$ の右辺は全ての空間微分とともに有界です。

時間微分をさらに一回行うと、計量、逆計量、空間微分の各因子に時間微分が作用します。計量にはフロー方程式、逆計量には上の逆行列の微分、空間微分には $\partial_t\partial_x^\alpha h_j=\partial_x^\alpha\partial_t h_j$ を代入します。ここで $\alpha=(\alpha_1,\ldots,\alpha_n)$ は非負整数の組で、$\partial_x^\alpha=\partial_1^{\alpha_1}\cdots\partial_n^{\alpha_n}$ です。滑らかな成分関数なので偏微分を交換できます。従って一回の時間微分は高々二階分の空間微分を追加した有限個の積へ書き直せます。帰納的に全ての混合微分が局所有界です。

コンパクト集合の近傍を有限個の相対コンパクトな座標箱で覆い、その内部の小さい閉座標箱を取ります。各成分の各混合偏微分について、一階上の空間・時間偏微分の上界から座標線分に沿う平均値の評価で等連続性を得ます。[Arzela-Ascoli定理](../../../基礎科目/RA/RA8/index.md#thm-ra8-arzela-ascoli) により各箱と時間区間で一様収束する部分列を抽出できます。空間をコンパクト集合で、時間を0を含むコンパクト区間で増大被覆し、箱と微分階数の組を可算個に並べ、順番に部分列を取ります。第 $r$ 段階の部分列の第 $r$ 項を選ぶ対角列は、どの固定段階でも最終的にその部分列に含まれます。選んだ元の添字を $j_r$ とすると $j_r$ は狭義増加し、比較写像も対応する $\Phi_{j_r}:U_{j_r}\to M_{j_r}$ を選びます。開集合の増大性と全コンパクト集合を最終的に含む条件はこの部分列で保たれます。

座標線分上の微分の積分公式

$$
f_j(x+se_k)-f_j(x)=\int_0^s\partial_k f_j(x+ve_k)\,dv
$$

に一様極限を通すと、極限の微分は微分の極限になります。時間方向でも同じ積分公式が成立します。これを全階で繰り返すので、引き戻し計量の極限は滑らかです。座標変換は固定されているため重なりでも極限が一致し、一つのテンソル $g_\infty(t)$ になります。

**段階5：方程式と完備性を極限に移す。**

段階2の二次形式の不等式に点ごとの極限を通すと、全ての点と接ベクトルで

$$
e^{-c|t|}b\le g_\infty(t)\le e^{c|t|}b.
$$

下界で正定値性が保たれます。曲率の座標表示は計量・逆計量・二階空間微分の連続な式なので、$\partial_t h_j=-2\mathrm{Ric}(h_j)$ の両辺を極限に通せます。従って $\partial_t g_\infty=-2\mathrm{Ric}(g_\infty)$、$g_\infty(0)=b$ です。

[曲線の長さ](../../GEO/GEO12/index.md#def-geo12-length-energy) の定義で平方根を取り曲線に沿って積分し、[Riemann 距離](../../GEO/GEO12/index.md#def-geo12-distance) の定義に従って全曲線の下限を取ると

$$
e^{-c|t|/2}d_b\le d_{g_\infty(t)}
\le e^{c|t|/2}d_b.
$$

$g_\infty(t)$ に関する Cauchy 列 $(x_k)$ を取ります。上の距離比較を書き換えると

$$
d_b(x_k,x_l)\le e^{c|t|/2}d_{g_\infty(t)}(x_k,x_l).
$$

右辺は $k,l\to\infty$ で0へ近づくので $(x_k)$ は $b$ に関する Cauchy 列です。$b$ は完備なのである点 $x$ へ収束します。さらに

$$
d_{g_\infty(t)}(x_k,x)\le e^{c|t|/2}d_b(x_k,x)\to0.
$$

従って同じ点へ $g_\infty(t)$ の距離でも収束します。各時刻の完備性を得ました。時刻0の比較写像を最後まで使っているので、[基点付き滑らかな時空間収束](#def-rfl14-spacetime-convergence) の全条件が成立します。
<!-- proof-end -->

重要なのは、単射半径を全時刻で仮定していないことです。時刻0だけで比較写像を作り、有限の時間幅内の計量比較と微分評価で他の時刻へ運びます。

## 3. 特異点の拡大列に適用する

点選択で曲率ノルムを1にそろえることと、拡大後の空間が崩壊しないことは別の条件です。ここで非崩壊とは、拡大後の時刻0の基点単射半径が一様な正の下界を持つという本講の条件を指します。前講で得た後方または両側時間区間の拡大列に、ここで必要な単射半径の条件を追加します。

<a id="cor-rfl14-blowup-limit"></a>

<!-- formal-statement-start -->
> **系（非崩壊条件付きの特異点拡大極限）**
>
> 閉多様体上の有限最大存在時刻 $T$ を持つ Ricci フローから、点 $p_j$、時刻 $\tau_j\to T$、尺度 $P_j\to\infty$ を選び、拡大フローを

$$
g_j(s)=P_jg(\tau_j+s/P_j)
$$

> とする。ある $L_j\to\infty$ について、区間 $[-L_j,0]$（または $[-L_j,L_j]$）の全空間で曲率ノルムが2以下、かつ $(p_j,0)$ の曲率ノルムが1であるとする。さらにある $i_0>0$ について

$$
\sqrt{P_j}\,i_{g(\tau_j)}(p_j)\ge i_0
$$

> とする。このとき部分列は $(-\infty,0]$（それぞれ $\mathbb R$）上の各時刻完備な非平坦 Ricci フローへ基点付き滑らかな時空間収束をする。極限の曲率ノルムは全時空間で2以下、基点の時刻0で1である。
<!-- formal-statement-end -->

### 証明の見取り図

時間の幅と曲率の上界は点選択で確保済みです。単射半径の尺度変換で Hamilton の定理の残りの仮定を確認し、基点の曲率値を極限に移します。

<!-- proof-start -->
### 証明

[放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) に倍率 $P_j$、時間原点 $\tau_j$ を入れた $g_j$ は Ricci フローです。各時刻の多様体は閉じているため完備です。[単射半径の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-injectivity-scaling) に $c=P_j$、$g=g(\tau_j)$ を入れると

$$
i_{g_j(0)}(p_j)=\sqrt{P_j}i_{g(\tau_j)}(p_j)\ge i_0.
$$

任意のコンパクト時間部分区間は $L_j\to\infty$ により最終的に拡大列の時間区間に含まれ、共通の曲率上界は $K=2$ です。[Hamilton のコンパクト性定理](#thm-rfl14-hamilton-compactness) によって所定の時間区間上で部分列が収束します。

各時刻で [引き戻し計量の収束と幾何量](../../RCG/RCG7/index.md#prop-rcg7-local-geometric-convergence) を適用できます。計量の二階空間微分と逆計量が収束し、曲率の成分も収束するため、曲率ノルムも各点で収束します。比較写像は基点を保つため

$$
|\mathrm{Rm}(g_\infty(0))|(p_\infty)
=\lim_j|\mathrm{Rm}(g_j(0))|(p_j)=1.
$$

全点・全時刻の上界2も極限へ通り、曲率1の点があるので非平坦です。
<!-- proof-end -->

任意に昔まで続くフローを古代解（ancient solution）、全実数時刻に存在するフローを永遠解（eternal solution）と呼びます。上の系の後方の場合は古代解、両側の場合は永遠解です。[有限時間特異点からの後方拡大列](../RFL13/index.md#cor-rfl13-backward-rescaling) および [Type II の両側時間区間の点選択](../RFL13/index.md#thm-rfl13-type-ii-picking) はそれぞれ時間と曲率の条件を与えますが、単射半径の下界までは与えません。

## 4. 球面の拡大と崩壊する平坦トーラス

単位丸球面の計量を $\sigma$ とすると、[Einstein 計量からの Ricci フロー](../RFL1/index.md#prop-rfl1-einstein-flow) により

$$
g(t)=2(n-1)(T-t)\sigma,\qquad t<T
$$

は縮小する丸球面のフローです。$a(t)=2(n-1)(T-t)$ と置きます。[定断面曲率の縮約](../../GEO/GEO16/index.md#cor-geo16-constant-curvature-contractions) により単位丸球面の Ricci 曲率は $(n-1)\sigma$ であり、[定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) によって $a(t)>0$ の全時刻で $\mathrm{Ric}(g(t))=(n-1)\sigma$ です。従って $\partial_t g=-2(n-1)\sigma$ は $t<T$ の全範囲でフロー方程式を満たし、断面曲率は $1/a(t)$ です。

[定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) を $g(t)$ の正規直交基底に適用します。異なる二つの添字 $i,j$ に対して、非零成分の添字の組は $(i,j,i,j)$ と $(i,j,j,i)$ の二種類で、絶対値はともに $1/a(t)$ です。順序付きの $(i,j)$ は $n(n-1)$ 組あるので

$$
|\mathrm{Rm}|^2=\frac{2n(n-1)}{a(t)^2}.
$$

$c_n=\sqrt{2n(n-1)}$、$\tau_j\uparrow T$、$P_j=c_n/a(\tau_j)$ と取ります。すると

$$
P_jg(\tau_j+s/P_j)
=(c_n-2(n-1)s)\sigma.
$$

全ての $j$ で恒等写像によって比較できる同じ計量族となります。$s\le0$ で曲率ノルムは

$$
\frac{c_n}{c_n-2(n-1)s}\le1
$$

となり、時刻0では1です。

丸球面では最短の大円弧が対蹠点で初めて合流するので、[単射半径と最近の切断点](../../RCG/RCG5/index.md#prop-rcg5-cut-radius) により単位球面の単射半径は $\pi$ です。[単射半径の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-injectivity-scaling) を元の時刻 $\tau_j$ と拡大計量に順に適用すると

$$
i_{g(\tau_j)}(p_j)=\pi\sqrt{a(\tau_j)},\qquad
i_{g_j(0)}(p_j)=\pi\sqrt{P_j a(\tau_j)}=\pi\sqrt{c_n}.
$$

任意の正の $L_j\to\infty$ を選んでも $[-L_j,0]$ 上で定義されます。従って [非崩壊条件付きの特異点拡大極限](#cor-rfl14-blowup-limit) の仮定がそろいます。極限は平面ではなく、縮小する丸球面そのものです。

一方、整数 $j\ge1$ に対し $M_j=\mathbb R^n/(\mathbb Z^{n-1}\times j^{-1}\mathbb Z)$ とし、Euclid 計量から誘導した平坦計量の静止フローを考えます。どの時刻でも曲率とその全導関数は0、空間はコンパクトで完備です。[指数写像](../../GEO/GEO14/index.md#def-geo14-exponential-map) は接空間から格子で割る局所微分同相なので、最短格子ベクトルの長さ $1/j$ の半分より小さい球では単射ですが、それより大きい球では $\pm e_n/(2j)$ の像が一致します。従って単射半径は $1/(2j)$ です。

この列には同じ次元の滑らかな時空間極限がありません。仮に時刻0で滑らかに収束すると、極限内の相対コンパクトな非空座標球 $V$ の閉包上で引き戻し計量が正定値計量に一様収束します。[体積要素の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) により体積密度は固定座標での計量行列の $\sqrt{\det h_j}$ です。行列式の連続性と極限計量の正定値性から正の極限密度へ一様収束するので $\operatorname{Vol}_{h_j}(V)$ は正の数に収束します。基本領域は辺長 $1,\ldots,1,1/j$ の直方体で体積 $1/j$ です。埋込みは単射で像上では微分同相なので、体積の変数変換により

$$
\operatorname{Vol}_{h_j}(V)
=\operatorname{Vol}_{g_j}(\Phi_j(V))
\le\operatorname{Vol}_{g_j}(M_j)=1/j.
$$

右辺は0へ収束し矛盾です。曲率条件をどれほど強くしても、短い周期の縮退を防げなければ Hamilton の定理の結論は得られません。

## 5. 演習

<a id="ex-rfl14-a01"></a>

### RFL14-A01 時間区間の余裕

- Level: A

区間 $[-3,2]$ 上の完備フローに曲率上界 $K=2$ がある。Shi の高階大域評価を使って $[-1,2]$ での二階曲率微分の上界を次元依存定数で表せ。

<!-- solution-start -->
**詳細解答**

[Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) に $u=t+3$、$m=2$ を代入する。$t\ge-1$ なら $u\ge2$ なので

$$
|\nabla^2\mathrm{Rm}|
\le C_{n,2}\,2(1/u+2)
\le5 C_{n,2}.
$$

初期時刻 $-3$ でなく $-1$ 以降を評価することで、$1/u$ の発散を避けた。
<!-- solution-end -->

<a id="ex-rfl14-a02"></a>

### RFL14-A02 単射半径と拡大倍率

- Level: A

ある基点の単射半径が $2/j$、計量の拡大倍率が $j^2$（$j\ge1$）である。拡大後の単射半径を求めよ。

<!-- solution-start -->
**詳細解答**

[単射半径の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-injectivity-scaling) の倍率を $c=j^2$ とすると長さの倍率は $\sqrt c=j$ である。従って

$$
i_{j^2g}(p)=j(2/j)=2.
$$

元の半径は0へ収束するが、拡大後は一様下界2がある。
<!-- solution-end -->

<a id="ex-rfl14-a03"></a>

### RFL14-A03 距離の比較

- Level: A

$g(t)$ の曲率ノルムが時間区間 $[-2,2]$ で $K$ 以下である。$t=-2$ と時刻0の距離の比の上下界を求めよ。

<!-- solution-start -->
**詳細解答**

[Hamilton のコンパクト性定理の証明](#thm-rfl14-hamilton-compactness) の計量比較に $c=2\sqrt n K$、$|t|=2$ を入れる。

$$
e^{-4\sqrt n K}g(0)\le g(-2)
\le e^{4\sqrt n K}g(0).
$$

曲線の速度ノルムは二次形式の平方根なので、曲線長の倍率は $e^{-2\sqrt n K}$ と $e^{2\sqrt n K}$ の間にある。全曲線の長さの下限を取ると異なる点 $x,y$ について

$$
e^{-2\sqrt n K}\le\frac{d_{g(-2)}(x,y)}{d_{g(0)}(x,y)}
\le e^{2\sqrt n K}.
$$
<!-- solution-end -->

<a id="ex-rfl14-a04"></a>

### RFL14-A04 時刻ごとの写像

- Level: A

$\mathbb R^n$ の静止 Euclid フローを $\Phi_t(x)= (1+t)x$（$t>-1$）で引き戻す。得られた計量が Ricci フローか判定せよ。

<!-- solution-start -->
**詳細解答**

空間微分は $d_x\Phi_t=(1+t)I_n$ であり、$t>-1$ なので各時刻で可逆。任意の接ベクトル $v,w$ に対して

$$
(d_x\Phi_t v)^T I_n(d_x\Phi_t w)=(1+t)^2v^Tw.
$$

従って計量行列は $(1+t)^2I_n$ となる。空間成分は一定のため Christoffel 記号と Ricci 曲率は0である。一方

$$
\partial_t((1+t)^2I_n)=2(1+t)I_n\ne0.
$$

従ってフロー方程式に反する。[時間依存の引き戻し](../RFL4/index.md#rfl4-time-dependent-pullback) の例であり、各時刻で平坦な計量でも、時間依存写像で引き戻した族は元のフローと同じ方程式を満たすとは限らない。
<!-- solution-end -->

<a id="ex-rfl14-b01"></a>

### RFL14-B01 固定接続の二階評価

- Level: B

接続の差を $A=\nabla-D$、$B=\partial_t A$ とし、$D$ は固定とする。$D^2B$ が $\nabla^kB$（$k\le2$）、$A$、$DA$ の積で評価できる理由を展開せよ。また $A(0)=0$ とし、これらの因子に一様上界があるとき $D^2A(t)$ を評価せよ。

<!-- solution-start -->
**詳細解答**

$*$ を接続差の作用に対応する有限個の縮約の和とする。$DB=\nabla B+A*B$ をもう一度微分する。第一項では $D(\nabla B)=\nabla^2 B+A*\nabla B$、第二項では積の微分が働くので、項の種類を列挙すると

$$
D^2B=\nabla^2B+A*\nabla B
\qquad {}+(DA)*B+A*(\nabla B+A*B).
$$

各 $*$ はテンソル型に応じた作用なので係数が同じという意味ではない。ノルムはある定数 $C$ で

$$
|D^2B|\le C\bigl(
|\nabla^2B|+|A||\nabla B|
+|DA||B|+|A|^2|B|\bigr).
$$

固定した背景計量のノルムで右辺の上界を $H$ とする。固定接続は時間微分と交換し、$A(0)=0$ から $D^2A(0)=0$ である。

$$
D^2A(t)=\int_0^tD^2B(u)\,du.
$$

従って $|D^2A(t)|\le H|t|$。二階の $A$ を右辺で仮定せずに評価できた。
<!-- solution-end -->

<a id="ex-rfl14-b02"></a>

### RFL14-B02 平坦トーラスの縮退

- Level: B

整数 $j\ge1$ に対し $M_j=\mathbb R^3/(\mathbb Z^2\times j^{-2}\mathbb Z)$ の平坦静止フローを取る。単射半径と全体積を計算し、3次元の滑らかな基点付き極限が存在しないことを示せ。

<!-- solution-start -->
**詳細解答**

$j\ge1$ とする。指数写像は Euclid 接空間から格子で割る写像であり、[単射半径の定義](../../RCG/RCG5/index.md#def-rcg5-injectivity-radius) に従って判定する。最短非零格子ベクトルは長さ $j^{-2}$。半分未満の開球の二点間の距離は $j^{-2}$ 未満で格子差を持たず、半分を越えると最短ベクトルの正負半分の像が一致する。従って単射半径は $1/(2j^2)$。基本領域は辺長 $1,1,j^{-2}$ の直方体なので体積は $j^{-2}$。

もし滑らかな極限が存在すれば、その時刻0の正定値計量を持つ非空の相対コンパクト座標球 $V$ の体積は正である。[体積要素の座標表示](../../GEO/GEO12/index.md#prop-geo12-volume-coordinate) により、引き戻し計量の一様収束から行列式の平方根も一様収束するため、$V$ の引き戻し体積はこの正の値へ収束する。しかしその体積は単射な像の体積であり、全体積 $j^{-2}$ 以下である。極限0となるので矛盾する。曲率は0でも単射半径の下界を欠く。
<!-- solution-end -->

<a id="ex-rfl14-b03"></a>

### RFL14-B03 3次元球面の正規化

- Level: B

$g(t)=4(T-t)\sigma$ を単位3次元丸球面上で考える。$\tau_j<T$ で曲率ノルムを1にする倍率 $P_j$、拡大後のフロー、時刻0の単射半径を求めよ。$s\le0$ で曲率上界を確認せよ。

<!-- solution-start -->
**詳細解答**

定断面曲率 $1/[4(T-t)]$ の3次元テンソルノルムは [定断面曲率の曲率テンソル](../../GEO/GEO16/index.md#prop-geo16-constant-curvature-tensor) の $2\cdot3\cdot2=12$ 個の非零成分の二乗和から

$$
|\mathrm{Rm}(t)|=\frac{\sqrt{12}}{4(T-t)}.
$$

[曲率と曲率導関数の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-curvature-derivative-scaling) では曲率ノルムは倍率の逆数倍になるので $P_j=\sqrt{12}/[4(T-\tau_j)]$ と取る。[放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) で

$$
g_j(s)=P_j4(T-\tau_j-s/P_j)\sigma
=(\sqrt{12}-4s)\sigma.
$$

従って $s\le0$ で曲率ノルムは $\sqrt{12}/(\sqrt{12}-4s)\le1$。時刻0の計量は $\sqrt{12}\sigma$ なので [単射半径の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-injectivity-scaling) から $\pi\,12^{1/4}$。どの $j$ でも同じ正の値である。
<!-- solution-end -->

<a id="ex-rfl14-b04"></a>

### RFL14-B04 時刻方向の滑らかさ

- Level: B

固定座標上で計量と逆計量、および計量の全空間偏微分が一様有界な滑らかな Ricci フローの列を取る。二階時間微分が有界になる仕組みを説明せよ。

<!-- solution-start -->
**詳細解答**

[Hamilton のコンパクト性定理の証明](#thm-rfl14-hamilton-compactness) の段階4と同じ固定座標の計算を行う。Ricci 成分は逆計量と一階・二階空間微分から作る有限個の積の和である。フロー方程式から $\partial_t h=-2\mathrm{Ric}(h)$ は有界で、空間偏微分を任意階取っても有界となる。[逆計量の時間微分](../RFL2/index.md#prop-rfl2-inverse-variation) は空間座標を固定して $hh^{-1}=I_n$ を微分し、左から $h^{-1}$ を掛けて

$$
\partial_t h^{-1}=-h^{-1}(\partial_t h)h^{-1}.
$$

これも有界である。$\partial_t^2h=-2\partial_t\mathrm{Ric}(h)$ の右辺は積の微分により、元の Ricci の各因子のうち一つを $\partial_t h^{-1}$、$\partial_x\partial_t h$、$\partial_x^2\partial_t h$ などに置き換えた和となる。これらは上の逆計量公式およびフロー方程式を代入すると、高々四階の空間微分と逆計量の有限個の積で表される。各因子は仮定で有界だから二階時間微分も有界である。
<!-- solution-end -->

<a id="ex-rfl14-c01"></a>

### RFL14-C01 Type II 拡大列と永遠解

- Level: C

閉多様体上の有限時間特異点が [Type II](../RFL13/index.md#def-rfl13-singularity-type) であり、前講の両側点選択で得た点 $p_j$、時刻 $\tau_j$、曲率尺度 $P_j$ に対して $i_{g(\tau_j)}(p_j)\ge 3/\sqrt{P_j}$ と仮定する。任意の $A>0$ と $m\ge1$ について拡大後の $[-A,A]$ での曲率微分の一様上界を与え、永遠解の抽出と非平坦性を証明せよ。単射半径の仮定を除いた場合にどの段階が失敗するかも説明せよ。

<!-- solution-start -->
**詳細解答**

[Type II の両側時間区間の点選択](../RFL13/index.md#thm-rfl13-type-ii-picking) から $L_j\to\infty$ で、$g_j(s)=P_jg(\tau_j+s/P_j)$ は $[-L_j,L_j]$ 上で曲率ノルム2以下、基点の時刻0で1となる。

$L_j\ge A+1$ となる十分大きな $j$ を考え、$u=s+A+1$ と置く。$[-A-1,A]$ 上の元の拡大フローは完備で曲率上界2を持ち、$[-A,A]$ では $u\ge1$。 [Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) へ $K=2$ を代入すると

$$
|\nabla^m\mathrm{Rm}(g_j(s))|
\le 2C_{n,m}(1/u+2)^{m/2}
\le2C_{n,m}3^{m/2}.
$$

[単射半径の定数倍変換](../../RCG/RCG8/index.md#prop-rcg8-injectivity-scaling) から

$$
i_{g_j(0)}(p_j)
=\sqrt{P_j}i_{g(\tau_j)}(p_j)\ge3.
$$

任意の有限時間区間が最終的に $[-L_j,L_j]$ に入ること、曲率上界2、完備性、次元固定、単射半径下界3を確認した。従って [非崩壊条件付きの特異点拡大極限](#cor-rfl14-blowup-limit) を両側の場合に適用でき、部分列が全実数時刻で定義された完備フローに収束する。基点を保つ写像のもとで二階空間微分まで収束するので、極限の時刻0・基点の曲率ノルムは1、全時空間の曲率は2以下となる。

単射半径の仮定を除くと、Shi 評価自体は維持される。しかし時刻0に [基点付き滑らかな幾何的コンパクト性](../../RCG/RCG7/index.md#thm-rcg7-pointed-compactness) を適用する段階で下界が欠けるため、比較写像と同次元の完備極限の存在を保証できない。曲率微分の上界だけをいくら増やしても、平坦トーラスの反例にある短い周期を排除できない。
<!-- solution-end -->

## 6. 次講への接続

時空間極限は条件がそろえば特異点付近の Ricci フローを一つの滑らかな解として記述します。次講では、形を保ったままスケールと微分同相だけで変化する自己相似解、Ricci soliton を調べます。

## 参考文献

- R. S. Hamilton, A compactness property for solutions of the Ricci flow, American Journal of Mathematics 117 (1995), 545–572.
- B. Chow, P. Lu, L. Ni, Hamilton's Ricci Flow, Graduate Studies in Mathematics 77, AMS, 2006.
