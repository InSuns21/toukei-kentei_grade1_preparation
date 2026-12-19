# SURG7 次数1法写像から手術問題を構成する

## 1. 写像をホモトピー同値に近づける

[次数1法写像](../SURG6/index.md#def-surg6-normal-map) では、閉向き付き多様体の写像 $f:M\to X$ と標的上の束 $\xi$、源の安定法束を $f^*\xi$ に同一視する法同型 $b$ を組にしました。ここでは $M,X$ を単連結、滑らか、同じ偶数次元 $n=2k\ge6$ とします。奇数次元の中間付近は別の計算を要するため、今回は偶数次元に集中します。

目標は、法データを保持したまま $f$ が消してしまう球面を順番に消し、最後に中間次元だけに問題を集めることです。例えば $S^2\times S^4$ から円板の外側を一点に潰す次数1写像 $S^2\times S^4\to S^6$ では、標的の $H_2$ は零ですが源には第一因子から来る $\mathbb Z$ が残っています。

以後、係数を省略したホモロジー・コホモロジーは整数係数です。$f_*$ は $f$ が誘導するホモロジー準同型、$f^*$ はコホモロジーの引戻しを表します。次数 $i$ のホモロジーのうち $f_*$ が零へ送る部分を記録します。
<a id="def-surg7-kernel"></a>

<!-- formal-statement-start -->
> **定義（手術核）**
> $f:M\to X$ を閉向き付き連結同次元多様体の次数1法写像の基底写像とする。各 $i\ge0$ に対し
>
$$
K_i(f)=\ker(f_*:H_i(M)\to H_i(X))
$$
> を次数 $i$ の手術核という。
<!-- formal-statement-end -->
<!-- definition-example-start: def-surg7-kernel -->
**定義の確認**：上の積の例では、球面の接束は外向き法方向を一つ加えると自明になります。積の接束は両因子の接束の引戻しの直和なので、

$$
T(S^2\times S^4)\oplus\varepsilon^2\cong\varepsilon^8
$$

となります。従って安定法束も自明です（[安定法束の一意性](../SURG6/index.md#thm-surg6-normal-unique)）。標的の球面も同様で、$\xi$ を自明束に取り、向きを合わせた安定法同型を選べます。円板の外側を一点に潰す写像は、円板の内部にある正則値の逆像が向きを保つ一点なので次数1です。滑らかな代表を取るため、円板の境界付近を一点へ送るように平滑化し、内部の正則値の近傍では向きを保つ局所微分同相を残します。従って向き付きの安定法同型と合わせて [次数1法写像](../SURG6/index.md#def-surg6-normal-map) の条件を満たします。

整数係数の[Künneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology) では球面のホモロジーは自由なので Tor 項は零です。次数2のテンソル積は

$$
H_2(S^2)\otimes H_0(S^4)\cong\mathbb Z
$$

だけです。従って $H_2(M)=\mathbb Z$、$H_2(X)=0$ なので $K_2=\mathbb Z$ です。$H_0$ と $H_6$ では写像は同型なので核は零です。
<!-- definition-example-end -->

## 2. 次数1が与える整数係数の分裂

[SURG4 の次数1写像の中間ホモロジー核の直交分解](../SURG4/index.md#thm-surg4-degree-one-kernel) では有理係数で交叉形式を比較しました。低次手術では有限位数の類も消す必要があるため、まず整数係数の全次数で右逆を作ります。右逆とは $f_*s$ が恒等写像になる写像 $s$ のことです。$[Y]$ は $Y$ の向きで定まる基本類、$\frown$ はcap積です。[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) による $D_Y(a)=a\frown[Y]$ でホモロジーとコホモロジーを行き来します。
<a id="thm-surg7-split"></a>

<!-- formal-statement-start -->
> **定理（次数1写像の整数ホモロジー分裂）**
> $f:M^n\to X^n$ を閉連結向き付き滑らかな多様体の次数1写像とする。$D_Y:H^{n-i}(Y)\to H_i(Y)$ を基本類による双対同型とし、$s_i=D_M f^*D_X^{-1}$ と定める。このとき
>
$$
f_*s_i=1,\qquad H_i(M)=s_i H_i(X)\oplus\ker f_*
$$
> が全ての $0\le i\le n$ で成立する。
<!-- formal-statement-end -->

見取り図：標的のホモロジー類を双対性でコホモロジーへ移すと引戻しが使えます。源の基本類でホモロジーに戻し、次数1を用います。

<!-- proof-start -->
### 証明

[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) は閉向き付き多様体なので整数係数で適用でき、$D_M,D_X$ は同型です。$u\in H_i(X)$ とし $a=D_X^{-1}u$ と置きます。[cap積の自然性](../../ATOP/ATOP35/index.md#thm-atop35-naturality) により

$$
f_*s_i(u)=f_*(f^*a\frown[M])
=a\frown f_*[M]=a\frown[X]=u.
$$

ここで第三の等号が次数1です。任意の $v\in H_i(M)$ は

$$
v=s_i(f_*v)+(v-s_i(f_*v))
$$

と書け、第二項を $f_*$ に送ると $f_*v-f_*v=0$。また $s_i(u)$ が核に入るなら $u=f_*s_i(u)=0$ なので二つの部分群の交わりは零です。従って直和です。
<!-- proof-end -->

この分裂は整数係数のねじれを含みます。例えば $H_i(M)=\mathbb Z^2\oplus\mathbb Z/3$、$H_i(X)=\mathbb Z$ で写像が第一成分への射影なら、消すべき核は $\mathbb Z\oplus\mathbb Z/3$ です。有理化だけでは位数3の元が見えません。

## 3. 相対ホモトピー群による核の検出

[写像円柱](../../HTOP/HTOP5/index.md#def-htop5-mapping-cylinder)（写像柱）をこの講では $C_f$ と書きます。$C_f$ は $M\times[0,1]$ と $X$ を、$(x,1)$ と $f(x)$ を同一視して貼り合わせた空間です。$M$ は時刻0に入ります。

[写像柱の縮約](../../HTOP/HTOP5/index.md#prop-htop5-cylinder-retraction) により $C_f$ は $X$ へ縮約され、$M$ の包含は $f$ に対応します。

[対の高次の連結性](../../HTOP/HTOP6/index.md#def-htop6-connectivity) を用い、$f$ が $p$ 連結とは、対の相対ホモトピー群について

$$
\pi_i(C_f,M)=0\qquad (1\le i\le p)
$$

となることとします。[対のホモトピー長完全列](../../HTOP/HTOP1/index.md#thm-htop1-exact) により、これは $i<p$ の $\pi_i$ の同型と $i=p$ の全射を意味します。

滑らかな閉多様体は有限CW型を持ちます（滑らかな三角形分割定理）。写像を [胞体近似定理](../../HTOP/HTOP4/index.md#thm-htop4-cellular-approximation) により胞体写像に変形し [写像柱のCW対](../../HTOP/HTOP5/index.md#lem-htop5-cylinder-cw) として扱えます。従って相対Hurewicz定理の適用条件を満たせます。

[相対ホモロジーの長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の部分列は

$$
H_{i+1}(M)\to H_{i+1}(X)\to
H_{i+1}(C_f,M)\xrightarrow{\delta}H_i(M)\to H_i(X)
$$

です。[整数分裂](#thm-surg7-split) により最初の矢印は全射なので $\delta$ は単射で、像は $K_i(f)$ です。よって $H_{i+1}(C_f,M)\cong K_i(f)$。$f$ が $p$ 連結なら [単連結な部分空間に対する相対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-relative-hurewicz) により

$$
\pi_{p+1}(C_f,M)\cong H_{p+1}(C_f,M)\cong K_p(f).
$$

特に相対群は有限生成です。閉滑らかな多様体は有限CW型なので $H_p(M)$ は有限生成アーベル群であり、その部分群 $K_p(f)$ も有限生成だからです。[対のホモトピー長完全列](../../HTOP/HTOP1/index.md#thm-htop1-exact) の境界から $\ker(\pi_p(M)\to\pi_p(X))$ へ全射します。相対類の代表は球面写像 $e:S^p\to M$ と、その合成 $f\circ e$ を埋める円板写像 $h:D^{p+1}\to X$ の組として読めます。

## 4. 法同型を保つ手術

低次元では、球面写像を埋め込みにできるだけでなく、法同型を円板上へ延長するように標構を調整できます。ここで標構とは法束の各ファイバーに滑らかに基底を選ぶことです。[法コボルディックである条件](../SURG6/index.md#def-surg6-invariant) は、手術跡上への基底写像と安定法同型の延長をともに要求します。

<a id="thm-surg7-low"></a>

<!-- formal-statement-start -->
> **定理（中間次元未満の法手術）**
> $M,X$ を閉連結向き付き単連結滑らかな $2k$ 次元多様体（$k\ge3$）とし、$(f,b,\xi)$ を次数1法写像とする。$2\le p<k$ とし、$f$ は $p$ 連結とする。$\ker(\pi_p(M)\to\pi_p(X))$ の任意の元 $x$ は法データを延長する $p$ 次元手術で消せる。
> 出口を $N$ とすると、法コボルディックな次数1法写像 $f':N\to X$ が得られ、$\pi_i$ の標的への写像は $i<p$ では変わらず、$\pi_p(N)\cong\pi_p(M)/\mathbb Zx$ のもとで $f'_*$ は $f_*$ から誘導される。有限回のこの手術により $f$ を $k$ 連結な次数1法写像へ変更できる。
<!-- formal-statement-end -->

見取り図：$q=2k-p$ と置くと $q\ge p+2$ です。一般位置、安定法束の自明化、標構の調整、出口のホモトピー群の比較をこの順に行います。

<!-- proof-start -->
### 証明

**1. 埋め込みと円板。** $x$ の代表 $S^p\to M$ は $2p<2k$ なので [球面写像の一般位置による埋め込み](../SURG3/index.md#thm-surg3-general-position) により埋め込み $e$ にできます。$f_*x=0$ から $f\circ e$ を境界とする円板写像 $h:D^{p+1}\to X$ を取れます。ホモトピーで代表を変更した分は円板の外周に円筒を貼ればよいです。

**2. 実際の法束。** $e^*f^*\xi$ は $h^*\xi$ の境界への制限です。円板上の束は自明です。法同型 $b$ と [安定法束の一意性](../SURG6/index.md#thm-surg6-normal-unique) より $e^*TM$ は安定自明です。$TS^p\oplus\varepsilon^1\cong\varepsilon^{p+1}$ なので $e^*TM=TS^p\oplus\nu_e$ から $\nu_e$ も安定自明です。

安定自明性を階数 $q$ の自明性に戻します。$SO(j)$ は行列式1の実 $j$ 次直交行列の群です。$SO(j+1)$ の最後の列を取り出す写像は単位球面 $S^j$ への束で、ファイバーは $SO(j)$ です。局所的には最後の列を近傍の単位ベクトルへ回転させることで標構を取れます。この束のホモトピー長完全列の部分

$$
\pi_{i+1}(S^j)\to\pi_i(SO(j))\to
\pi_i(SO(j+1))\to\pi_i(S^j)
$$

を $j\ge q$、$i=p-1,p$ に適用します。$i+1\le p+1<q$ なので両端は零です（[相対胞体の次元と相対群の消滅](../../HTOP/HTOP4/index.md#thm-htop4-relative-vanishing) を一点に $j$ 次胞体を付ける球面に適用）。中央は同型であり、何度階数を上げてもこの二つの次数では情報が失われません。[球面上の法束の貼付判定](../SURG3/index.md#prop-surg3-clutching) の貼付写像は安定化すると零なので、元の $\pi_{p-1}(SO(q))$ でも零です。従って法束は自明です。

**3. 法同型の延長。** 任意の標構で [埋め込み球面の手術可能性](../SURG3/index.md#thm-surg3-framed-criterion) により手術跡 $W$ を作れます。近傍の小さい部分で基底写像を芯へ縮約します。この変形は元の法写像と法コボルディックです。実際、変形を $f_t$ とすれば積 $M\times I$ 上の引戻し束は時刻0の束の引戻しに同型です。束の計量接続に沿う時間方向の平行移動を用いて $b$ を時刻1まで延長できます。縮約後に小さい方の近傍を手術データに取り直し、ハンドル $D^{p+1}\times D^q$ 上で $(z,v)\mapsto h(z)$ と置きます。付着面では両者が $f(e(u))$ に一致します。時間座標は入口0・出口1とし、両端のカラーで積となるように延長します。

ここで法束の延長は別に確認します。ハンドルと標的円板上では束は自明です。付着面 $S^p\times D^q$ は芯球面へ縮約されるため、境界の二つの安定標構の差は $S^p\to SO(R)$（$R$ は十分大きい階数）で表されます。差が零ホモトピックなら円板に延長できるので、ハンドル全体へ延長できます。法束標構を $g:S^p\to SO(q)$ で変更すると、接方向は固定され、法方向だけが回転するため、この差の安定類に $g$ の安定化（向きの取り方によってはその逆元）が加わります。先ほどの $i=p$ の同型を用いて差を打ち消す $g$ を選びます。これが法データに適合する標構です。このハンドル上の法同型の貼付は Ranicki, *Algebraic and Geometric Surgery* (2002), §10.1, §10.4 Proposition 10.25 の低次手術の構成です。ここでは安定範囲で障害が消える機構を使っています。

従って $F:W\to X\times I$ と $\operatorname{pr}_X^*\xi$ への安定法同型が得られます。時間方向を先に取ると $\partial[W,\partial W]=-[M]+[N]$。境界の自然性により $F_*[W,\partial W]$ の入口成分は $-[X]$ です。標的の相対基本類の整数倍を $d$ 倍とすると入口成分は $-d[X]$ なので $d=1$。出口成分から $f'_*[N]=[X]$ も従います。[法不変量](../SURG6/index.md#def-surg6-invariant) の条件が成立します。

**4. 消える群。** $q=2k-p\ge p+2$ より $p<q-1$ です。[単連結低次手術の核](../SURG2/index.md#thm-surg2-kernel) を適用し $\pi_p(N)\cong\pi_p(M)/\mathbb Zx$、$i<p$ では同型を得ます。手術跡上の $F$ によって両端の写像は同じ標的写像を誘導するので、出口からの写像はこの商を通る $f_*$ です。

**5. 有限回の反復。** 最初は $M,X$ が単連結で、[絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz) の次数2と [整数分裂](#thm-surg7-split) によって $\pi_2(M)\to\pi_2(X)$ は全射です。従って $f$ は2連結です。

$p$ 連結の段階では第3節により $\pi_{p+1}(C_f,M)$ は有限生成、従ってその境界の像である $\pi_p$ の核も有限生成です。有限個の生成元の現在の像を順に消すと $\pi_p$ も同型となります。出口は単連結のままです。

この時点で出口を新たに $M$、出口写像を $f$ と書き直します。低次では同型であり、次数 $p$ でも核が零になって全射性を保つため、対の相対群は次数 $p$ 以下で零です。

長完全列で相対ホモトピー境界の像は

$$
\ker(\pi_p(M)\to\pi_p(X))=0
$$

なので、次の相対群の境界も零です。[Hurewicz準同型の性質](../../HTOP/HTOP6/index.md#prop-htop6-hurewicz-properties) により、相対Hurewicz同型とホモロジー境界の合成は、相対ホモトピー境界と絶対Hurewicz写像の合成に符号を除き一致します。

後者は零ですが、前者のホモロジー境界は第3節の整数分裂により単射です。従って $\pi_{p+1}(C_f,M)=0$ であり、写像は $(p+1)$ 連結になります。

$p=2,3,\ldots,k-1$ と反復すると $k$ 連結になります。
<!-- proof-end -->

例えば $n=8$ なら $p=2,3$ の核を消します。$p=3$ のとき法束の階数は5で、入口指数4・出口指数5です。ところが $p=k=4$ に進むと $q=4$ となり、標構調整に用いた $p+1<q$ と出口の同型条件がともに失われます。ここで低次手術とは異なる道具が必要になります。

## 5. 残る整数格子

低次手術を終えた写像について、核は中間次元だけに集約できます。この段階では有理化しない整数格子が重要です。有限階数自由アーベル群上の双線形形式を単模と呼ぶ条件は、各元を交叉数の整数値汎関数へ送る写像が整数双対への同型となることです（[中間交叉格子の符号と単模性](../SURG4/index.md#thm-surg4-parity-duality)）。

<a id="thm-surg7-middle"></a>

<!-- formal-statement-start -->
> **定理（中間次元核の整数格子）**
> $M,X$ を閉連結向き付き単連結滑らかな $2k$ 次元多様体（$k\ge3$）とする。
> $f:M\to X$ を $k$ 連結な次数1法写像とし、各次数の核を
>
$$
K_i=\ker(f_*:H_i(M)\to H_i(X))
$$
> と置く。すると $i\ne k$ では $K_i=0$ であり、$K_k$ は有限階数の自由アーベル群である。
> さらに [中間交叉格子](../SURG4/index.md#def-surg4-middle-pairing) の形式を $K_k$ に制限すると、$(-1)^k$ 対称で単模な整数双線形形式となる。
<!-- formal-statement-end -->

見取り図：低次の同型を相対Hurewicz定理で確認し、高次へは双対性と普遍係数定理で移します。中間ではねじれ部分の位数が標的と等しいことを使います。

<!-- proof-start -->
### 証明

[単連結な部分空間に対する相対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-relative-hurewicz) を $k+1$ 次に適用すると $H_j(C_f,M)=0$ が $j\le k$ で成立します。第3節から $K_i=0$ が $i<k$ で得られ、整数分裂によって $f_*$ はその次数で同型です。

$k<i\le2k$ と置き $j=2k-i<k$ とします。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) の自然な短完全列

$$
0\to\operatorname{Ext}^1(H_{j-1}(Y),\mathbb Z)
\to H^j(Y)\to\operatorname{Hom}(H_j(Y),\mathbb Z)\to0
$$

で $Y=M,X$ を比較します。$j=0$ では負次数を零とします。両端の写像は低次ホモロジーの同型により同型であるため、中央 $f^*$ が単射であることは、零に写る元の Hom 成分が零であり、残った Ext 成分も単射性で零になることから従います。全射性は、目的の元の Hom 成分を標的側から持ち上げて差を取り、その差を Ext 成分としてさらに持ち上げることで従います。従って中央 $f^*$ も同型です。[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) で $s_i=D_M f^*D_X^{-1}$ は同型となり、$f_*s_i=1$ から $K_i=0$ です。

$i=k$ では普遍係数定理により $H_k(Y)\cong H^k(Y)$ のねじれ部分は $\operatorname{Ext}^1(H_{k-1}(Y),\mathbb Z)$ に一致します。右端の Hom は自由群であり、左端の Ext は有限群だからです。$H_{k-1}(M)\cong H_{k-1}(X)$ なのでねじれ部分の位数は等しいです。整数分裂で $\operatorname{Tor}H_k(M)\cong\operatorname{Tor}H_k(X)\oplus\operatorname{Tor}K_k$ ですから $\operatorname{Tor}K_k=0$。有限生成であるため $K_k$ は自由群です。

ねじれを割った中間格子は $L_M=s_k L_X\oplus K_k$ となります。[次数1写像の中間ホモロジー核の直交分解](../SURG4/index.md#thm-surg4-degree-one-kernel) の評価式は整数係数でも成立します。実際 $\lambda_M(v,s_ku)=\lambda_X(f_*v,u)$ および $f_*s_k=1$ によって、$K_k$ は $s_kL_X$ に直交し、$s_kL_X$ 上の形式は $L_X$ の形式に一致します。

[中間交叉格子の符号と単模性](../SURG4/index.md#thm-surg4-parity-duality) により $L_M,L_X$ の基底での行列式は $\pm1$ です。直交直和の基底を取ります。

交叉行列 $G$ は基底の第 $a$ 元と第 $b$ 元の交叉数を $(a,b)$ 成分とする行列です。双線形性から、座標列 $v,w$ に対する値は

$$
v^{\mathsf T}Gw
$$

となり、整数双対への写像の行列は $G^{\mathsf T}$ です。整数行列の逆行列が整数となることは行列式が $\pm1$ であることと同値です。

異なる直和成分の交叉数は零なので交叉行列は二つのブロックの直和となり、

$$
\det\lambda_M=\det\lambda_X\cdot\det(\lambda_M|_{K_k}).
$$

従って最後の行列式も $\pm1$ で、$K_k$ の形式は単模です。交換符号は制限しても $(-1)^k$ のままです。$i>2k$ では両多様体の次元からホモロジー群が零です。
<!-- proof-end -->

$K_k=0$ なら全次数でホモロジー同型になり、[単連結CW複体のホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead) によって $f$ はホモトピー同値になります。

小さい鎖模型として、標的の中間鎖群が零、源の中間鎖群が $\mathbb Z a\oplus\mathbb Z b$ で、その上下の境界写像が零とします。写像は零であり、$K_k=\mathbb Z^2$。交叉行列を

$$
\begin{pmatrix}0&1\\(-1)^k&0\end{pmatrix}
$$

と置けば行列式は $-(-1)^k=\pm1$ です。この模型では核の抽出と単模性を計算できます。ただし、行列だけで法データに適合する手術の存在はまだ判定できません。次講はそのための二次情報を扱います。

## 6. 演習

<a id="ex-surg7-a01"></a>

### SURG7-A01 分裂の計算

- Level: A

$H_3(M)=\mathbb Z^3$、$H_3(X)=\mathbb Z$、$f_*(u,v,w)=u+v$ とする。右逆と核の基底を求めてください。

<!-- solution-start -->
**詳細解答**

$s(t)=(t,0,0)$ と取れば $f_*s(t)=t$。核の条件は $v=-u$ なので $(u,-u,w)=u(1,-1,0)+w(0,0,1)$ です。二つの生成元は第一・第三成分を比較すると独立です。実際 $(u,v,w)=(u+v,0,0)+(-v,v,w)$ と分解できます。
<!-- solution-end -->

<a id="ex-surg7-a02"></a>

### SURG7-A02 手術の次元

- Level: A

$n=10$ で $p=4$ の球面を消す手術の余次元と両側の指数を求め、$p=5$ と比較してください。

<!-- solution-start -->
**詳細解答**

$q=10-4=6$、入口指数 $p+1=5$、出口指数 $q=6$ です。$4<6-1$ なので [低次ホモトピー群の安定範囲](../SURG2/index.md#thm-surg2-stable-range) により出口からの $\pi_4$ は同型です。$p=5$ なら $q=5$、指数は6と5で、$5<4$ は成立しません。従って同じ商の議論は使えません。
<!-- solution-end -->

<a id="ex-surg7-a03"></a>

### SURG7-A03 相対鎖模型

- Level: A

鎖複体 $C$ は次数3に $\mathbb Z^2$、次数2に $\mathbb Z^2$ を持ち、境界は $(u,v)\mapsto(2u,0)$、他の鎖群は零とする。$H_2(C),H_3(C)$ を求めてください。

<!-- solution-start -->
**詳細解答**

次数2の境界は零なので $Z_2=\mathbb Z^2$、境界の像 $B_2=2\mathbb Z\oplus0$。よって $H_2=\mathbb Z/2\oplus\mathbb Z$。次数3のサイクルは $2u=0$ を満たすので $(0,v)$ 全体、次数4が零なので $H_3=\mathbb Z$。整数ねじれを捨てると最初の核の一部を失います。
<!-- solution-end -->

<a id="ex-surg7-a04"></a>

### SURG7-A04 安定化の範囲

- Level: A

$p=3$、$q=5$ のとき $S^q$ のホモトピー群の消滅範囲から $\pi_{p-1}$ と $\pi_p$ の $SO(q)$ の安定化を確認してください。

<!-- solution-start -->
**詳細解答**

$SO(j)\to SO(j+1)\to S^j$ の長完全列で $j\ge5$ とすると、$\pi_i(S^j)=\pi_{i+1}(S^j)=0$ が $i=2,3$ で成立します（$i+1\le4<j$；[相対胞体の次元と相対群の消滅](../../HTOP/HTOP4/index.md#thm-htop4-relative-vanishing) を球面に適用）。両端が零なので各段で $\pi_i(SO(j))\to\pi_i(SO(j+1))$ は同型です。合成も同型であり、安定な貼付障害の消滅と標構の調整をともに実際の階数5で行えます。
<!-- solution-end -->

<a id="ex-surg7-b01"></a>

### SURG7-B01 相対群と核

- Level: B

$M,X$ を閉連結向き付き単連結な同次元滑らかな多様体、$f$ を次数1写像とし、写像柱の対が2連結であるとします。$H_2(M)=\mathbb Z^2\oplus\mathbb Z/3$、$H_2(X)=\mathbb Z$、$f_*(a,b,c)=a$ のとき $\pi_3(C_f,M)$ と消すべき $\pi_2$ の核を求めてください。

<!-- solution-start -->
**詳細解答**

[次数1写像の整数ホモロジー分裂](#thm-surg7-split) により $H_3(M)\to H_3(X)$ は全射なので相対ホモロジーの境界は $H_3(C_f,M)\cong\ker f_*=\mathbb Z\oplus\mathbb Z/3$ です。[相対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-relative-hurewicz) を次数3に適用できるので相対ホモトピー群もこの群です。絶対Hurewicz定理（[次数2の場合](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz)）で $\pi_2$ の写像は $H_2$ の写像に対応します。従って核は自由生成元 $(0,1,0)$ と位数3の元 $(0,0,1)$ で生成されます。
<!-- solution-end -->

<a id="ex-surg7-b02"></a>

### SURG7-B02 法写像の円板への延長

- Level: B

閉滑らかな $n$ 次元多様体 $M$ と滑らかな写像 $f:M\to X$ を取り、$e:S^p\hookrightarrow M$ が標構付き近傍を持ち、$f\circ e$ が零ホモトピックとします。$q=n-p$ とします。近傍で $f$ を芯に依存する写像へ変形し、ハンドル上の写像を貼る手順を示してください。写像の延長だけで法コボルディズムになりますか。

<!-- solution-start -->
**詳細解答**

近傍 $S^p\times D^q$ の半径方向に、芯へ縮む写像を内側で取り、境界近くでは恒等にする滑らかな切断関数を使います。これを $f$ に合成すると小さい近傍では $(u,v)\mapsto f(e(u))$ になります。零ホモトピーを $h:D^{p+1}\to X$ とすればハンドル上は $(z,v)\mapsto h(z)$。付着面 $S^p\times D^q$ で $h(u)=f(e(u))$ なので貼れます。法同型の境界値まで円板上の同型として延長しなければ法コボルディズムではありません。低次元では [中間次元未満の法手術](#thm-surg7-low) の標構調整によりこの条件を満たします。
<!-- solution-end -->

<a id="ex-surg7-b03"></a>

### SURG7-B03 ねじれを含まない核

- Level: B

閉連結向き付き単連結な滑らかな8次元多様体 $M,X$ の4連結な次数1法写像で $H_3(M)\cong H_3(X)\cong\mathbb Z/5$ とする。$H_4(X)\cong\mathbb Z^2\oplus\mathbb Z/5$、$H_4(M)\cong\mathbb Z^6\oplus\mathbb Z/5$ なら中間核の階数とねじれを求めてください。

<!-- solution-start -->
**詳細解答**

[次数1写像の整数ホモロジー分裂](#thm-surg7-split) で $H_4(M)\cong H_4(X)\oplus K_4$ です。自由階数を比較すると $6=2+\operatorname{rank}K_4$、よって4。ねじれ部分の位数を比較すると $5=5|\operatorname{Tor}K_4|$ なのでねじれは零です。[中間次元核の整数格子](#thm-surg7-middle) によりこの自由群の交叉形式は単模な対称形式です。
<!-- solution-end -->

<a id="ex-surg7-c01"></a>

### SURG7-C01 低次の消去から中間格子へ

- Level: C

$n=8$、$M,X$ は閉連結向き付き単連結滑らかな多様体とし、次数1法写像 $f:M\to X$ を取ります。最初に $\pi_2$ の核が $\mathbb Z^2$ とします。2次手術で消した後の $\pi_3$ の核が $\mathbb Z/2$ なら、必要な手術の次元と回数の上界、最後に残るホモロジー核の次数を求めてください。

<!-- solution-start -->
**詳細解答**

単連結かつ次数1なので [次数1写像の整数ホモロジー分裂](#thm-surg7-split) と次数2の [絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz) により最初から2連結です。$p=2,q=6$ なので $2<5$。核の二生成元を順に表す球面を選び、[中間次元未満の法手術](#thm-surg7-low) により各手術でその生成元の像を消せます。高々2回です。次の段階では $p=3,q=5$、$3<4$。位数2の生成元一つを消せば高々1回で済みます。法データを保持しているので各段で次数1の分裂を使えます。従って高々3回で4連結になります。[中間次元核の整数格子](#thm-surg7-middle) により全ての $i\ne4$ で $K_i=0$ となり、$K_4$ だけが残り得ます。この核が零になるとは低次手術だけからは言えません。
<!-- solution-end -->

## 7. まとめ

次数1から整数ホモロジーの分裂が得られ、相対ホモトピー群で消すべき核を取り出せます。中間次元未満では法データに適合する標構を選び、有限回の手術で中間次元の整数格子だけを残せます。

## 参考文献

- A. Ranicki, *Algebraic and Geometric Surgery*, Oxford University Press, 2002, §§10.1, 10.3–10.5, Proposition 10.25. [出版社](https://academic.oup.com/book/9774)
- C. T. C. Wall, *Surgery on Compact Manifolds*, 2nd ed., AMS, 1999, Chapters 1–2.
