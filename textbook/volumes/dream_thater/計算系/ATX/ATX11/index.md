# ATX11 消失誤差と極限計算

前講では角度ごとにプローブを接合できました。しかし、残りのtapの温度を無限に上げたり、群の大きさを増やしたりすると、自由portの錐値も補助変数の基準値も発散することがあります。二つの値を別々に無限大としてから引けば、有限な読み出し増分まで失われます。本講では差を先に作り、誤差だけを消す順序付きの計算空間を構成します。さらに、近似列から実際に付着可能なプローブ列を作ります。

一次資料：[同時アデール比較 D5–D6](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L3850-L4109)。

## 1. 何を無視してよいか

正整数の集合 $\mathbb N$ 上の非単項超フィルター $\mathscr U$ を一つ固定します。添字 $i$ は $\mathbb N$ を動きます。ここでは存在を仮定し、その性質から議論します。集合が「大きい」とはその超フィルターに属することです。全体は大きく、空集合は大きくありません。大きい集合を含む集合は大きく、大きい集合の有限個の共通部分も大きく、任意の集合とその補集合のちょうど片方が大きいものとします。有限集合は大きくありません。従って有限個の添字を除いた集合は大きいです。普通の収束はこの意味でも収束しますが、例えば交互に0と1をとる列では、偶数または奇数の片方が選ばれます。

差が小さくなることだけを要求し、元の値が有界であることは要求しません。$i+1$ と $i$ はともに発散しますが、差は1のままです。

<a id="def-atx11-vanishing-cone-classes"></a>

<!-- formal-statement-start -->
> **定義（消失誤差による錐値の類）**
>
> 実数列 $a=(a_i)$ に対し、全ての実数 $\epsilon>0$ で $\{i:|a_i|<\epsilon\}$ が大きいとき、$a$ は消失列とする。消失列全体を $N_{\mathscr U}$ と書く。商 $\mathbb R^{\mathbb N}/N_{\mathscr U}$ の類を $[a]$ とし、順序を
     
$$
[a]\le[b]\quad\Longleftrightarrow\quad
(a_i-b_i)_+\in N_{\mathscr U}
$$

> で定める。ここで $t_+=\max(t,0)$。加法・実数によるスカラー倍は添字ごとに行う。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx11-vanishing-cone-classes -->
**定義の確認**。$a_i=i+1,\ b_i=i,\ c_i=i+1/i$ とします。$c_i-b_i=1/i$ は任意の正の許容誤差を十分大きい添字で下回るので $[c]=[b]$ です。一方 $a_i-b_i=1$ は消失せず、$[a]=[b]+1>[b]$。元の列が発散していても差と順序が判定できます。
<!-- definition-example-end -->

<a id="prop-atx11-vanishing-cone-order"></a>

<!-- formal-statement-start -->
> **命題（錐値の商の全順序）**
>
> 消失列の商は全順序付き実ベクトル空間である。実数定数で上下から挟まれる類は一意の実数定数の類に等しい。
<!-- formal-statement-end -->

### 証明の見取り図

誤差を足しても消えることと、超フィルターが任意の二分割の片方を選ぶことを使います。

<!-- proof-start -->
### 証明

消失列 $a,b$ と実数 $\lambda$ を取ります。$|a_i+b_i|\le |a_i|+|b_i|$ より、両方が $\epsilon/2$ 未満となる大きい集合上で和は $\epsilon$ 未満です。$\lambda\ne0$ なら $|a_i|<\epsilon/|\lambda|$ を用いればよく、$\lambda=0$ も成立します。従って商ベクトル空間が定まります。

正部分は $|x_+-y_+|\le |x-y|$ を満たすので、代表の変更によって順序は変わりません。$(a_i-c_i)_+\le(a_i-b_i)_++(b_i-c_i)_+$ から推移性、$(a_i-b_i)_++(b_i-a_i)_+=|a_i-b_i|$ から反対称性が得られます。反射性は差0です。順序は平行移動と非負実数倍で保たれます。集合 $\{i:a_i\le b_i\}$ またはその補集合が大きいので、いずれかの正部分は大きい集合上で0です。よって全順序です。

$[A]\le[a]\le[B]$ とします。大きい集合上で $a_i\in[A-1,B+1]$ です。その閉区間を二分し、$a_i$ が入る側の添字集合が大きい半区間を選びます。これを繰り返すと入れ子の閉区間の長さが0へ収束し、唯一の共通点 $L$ を持ちます。任意の $\epsilon>0$ に対し長さが $\epsilon$ 未満の区間を選べば、大きい集合上で $|a_i-L|<\epsilon$ です。従って $[a]=[L]$。異なる定数の差は消失しないので一意です。
<!-- proof-end -->

実数倍は許されますが、二つの類の積は一般には定義できません。$[1/i]=[0]$ でも $i(1/i)=1$ だからです。以下では[角度質量](../ATX10/index.md#def-atx10-probe-angular-mass)を $\omega(I)$、固定した縦方向 $e$ の地点 $he$ のtapを $T_h$ と略記します。

群 $X_i$ の大きさも変化する場合、[角度マスクの欠損式](../ATX10/index.md#prop-atx10-probe-mask-calculus)で温度差 $1/\ln|X_i|$ を先に掛ければ、固定sector $I$ の欠損は常に $\omega(I)$ です。温度差だけを先に消してはいけません。

## 2. 全ての拡張で誤差を抑える

添字ごとに付値付きテンソル汎関数、[context](../ATX5/index.md#def-atx5-context)、群、sector、値、[プローブ](../ATX7/index.md#def-atx7-probe)を選びます。値 $f_i$ はプローブのport群に値を取り、その型に適合する割当ての関数です。[拡張](../ATX6/index.md#def-atx6-extension)は元の変数・因子を保持します。各添字の読み出し増分 $c_{\mathcal E_i}(F_i(f_i))$ と有向欠損 $D(G_i\mid F_i)$ はそれぞれ[読み出し増分](../ATX7/index.md#def-atx7-reading-increment)、[結合と欠損](../ATX8/index.md#def-atx8-probe-joint-defect)で定義した非負量です。後者は $F_i$ 自身のportで $G_i$ を読む費用であり、[比較順序](../ATX8/index.md#def-atx8-probe-order)では $G_i$ が左辺、$F_i$ が右辺になります。有限個の条件は大きい集合の共通部分で同時に満たせます。以下、長さ、欠損、増分などの数値は添字ごとに計算した後の類です。

<a id="def-atx11-limit-reading-supply"></a>

<!-- formal-statement-start -->
> **定義（極限での読み出し供給）**
>
> context列 $(\mathcal C_i)$ と適合する読み出し列 $F_i(f_i)$ に対し、任意の拡張列 $(\mathcal E_i)$（元のcontextを含む）について
     
$$
[c_{\mathcal E_i}(F_i(f_i))]=0
$$

> のとき供給されるとする。同じport群・sectorの列を持つプローブ $F,G$ では $G\le F$ を $[D(G_i\mid F_i)]=0$ で定め、相互比較で同一視する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx11-limit-reading-supply -->
**定義の確認**。固定された非自明群 $X$ とsector $I$ で $T_0$ のportを取り、$T_{1/i}$ を読み出します。portの値を $f_i$ とします。

[有向欠損による増分上界](../ATX8/index.md#prop-atx8-probe-defect-bound)と[角度マスクの欠損式](../ATX10/index.md#prop-atx10-probe-mask-calculus)により、任意の拡張 $\mathcal E_i$ で

$$
0\le c_{\mathcal E_i}(T_{1/i}(f_i))
\le D(T_{1/i}\mid T_0)
=\frac{\omega(I)\ln|X|}{i}.
$$

任意の $\epsilon>0$ に対して $i>\omega(I)\ln|X|/\epsilon$ ならこの上界は $\epsilon$ 未満です。従って全拡張列で消失し、読み出しが供給されます。

同じ欠損式で逆向きの欠損は0なので、二つのプローブ列は相互比較により同じ類です。一方元のportでは正の上界を達成するため、有限段の供給とは異なります。
<!-- definition-example-end -->

<a id="lem-atx11-limit-uniform-supply"></a>

<!-- formal-statement-start -->
> **補題（極限供給の一様判定）**
>
> 読み出し列が供給されることは、各実数 $\epsilon>0$ に対し、大きい添字集合上の全ての拡張で増分が $\epsilon$ 未満となることと同値である。
<!-- formal-statement-end -->

### 証明の見取り図

拡張ごとの悪い添字を除くだけでは足りません。もし一様性が破れるなら、各添字で反例となる拡張を選んで一つの拡張列を作れます。

<!-- proof-start -->
### 証明

一様判定が成立すれば任意の拡張列で増分は大きい集合上で $\epsilon$ 未満であり、非負性から消失します。逆に、ある $\epsilon>0$ について全拡張で $\epsilon$ 未満となる添字集合が大きくないとします。その補集合は大きく、各添字で増分が $\epsilon$ 以上の拡張が存在します。そこではその拡張を選び、残りでは元のcontextを選びます。この拡張列の増分は大きい集合上で $\epsilon$ 以上なので消失せず、供給に矛盾します。
<!-- proof-end -->

リストの項数は添字によらず固定します。$i$ 個の項それぞれに $1/i$ の誤差がある場合、和は1です。個々の誤差が小さいことだけでは、増える項数のリストを無償とすることはできません。

## 3. 有限段の計算を極限でも使う

各添字で無条件に成立する不等式はそのまま商で成立します。しかし「供給されるなら」という条件は、各添字で成り立つとは限りません。そこで付着して実際の出現を作り、最後に余分な付着を取り除きます。

<a id="prop-atx11-limit-probe-calculus"></a>

<!-- formal-statement-start -->
> **命題（消失誤差の下でのプローブ計算）**
>
> リスト・分割・準同型族の大きさを固定する。極限供給に対して供給の推論、欠損上界、格子演算、床付き引き戻し、移送、角度接合、マスクの計算が成立する。上下の床は添字ごとに選んでよい。積や錐値の差は添字ごとに評価する。
<!-- formal-statement-end -->

### 証明の見取り図

比較式は点ごとに成立するので直接移せます。出現を必要とする推論では、供給されたものを付着した拡張で有限段の計算を実行します。

<!-- proof-start -->
### 証明

**供給と加算。** [増分の非負性](../ATX7/index.md#prop-atx7-reading-nonnegativity)と[結合増分](../ATX8/index.md#def-atx8-probe-reading-list)より、二つの読み出しをどちらの順で付着しても増分の和は同じです。第一の読み出しが供給され、その付着後に第二が供給されるなら、一つ目の順での和は類として0です。逆順の各項は非負なので各項が0となります。任意の拡張で行えるため、[cut rule](../ATX7/index.md#lem-atx7-reading-cut)が成立します。固定有限リストについて繰り返せます。

供給された $F(f)$ を付着すれば各添字で出現が得られます。[加算則](../ATX7/index.md#prop-atx7-supplied-reading-addition)をその拡張で $F(g)$ と $F(g+f)$ に使うと両増分が等しく、元の値に関する二つの比較から付着をcutできます。具体的に先に $F(f)$ を付着する費用は0であり、後から付着しても供給の持続性で0です。順序独立性により元のcontextの各増分が拡張後と等しいのです。符号反転は各添字で成立します。[エントロピーtap上界](../ATX6/index.md#prop-atx6-entropy-copy)も先に供給tapを付着して使います。付着は独立な補助変数を加えるので旧値の分布は変わりません。幅とエントロピーの積を各添字で求めてから類を取ります。

**欠損と格子。** [リスト置換上界](../ATX8/index.md#prop-atx8-probe-list-comparison)は各添字で

$$
c_{\mathcal C_i}(G_i(f_i))
\le c_{\mathcal C_i}(F_i(f_i))+D(G_i\mid F_i)
$$

を与えます。$F$ が供給されれば任意の拡張で第一項は消失します。逆に、$F_i$ 自身のportでは $F_i$ が出現し、$G_i$ の増分は欠損を達成します。このcontext列で供給の含意を試せば欠損が0です。従って供給の含意と順序は同値です。リストの比較は固定有限回のcutで従います。

[結合と最大下界の欠損収縮](../ATX9/index.md#cor-atx9-probe-lattice-contraction)から、代表を相互欠損0のものに替えても演算の結果は同値です。格子恒等式も各添字で成立するので商で成立します。$G\le F$ と $F\vee G=F$ は欠損の定義から同値です。また比較可能な類では $\ell(F)-\ell(G)=D(F\mid G)$ です。異なる類なら右辺は正です。[モジュラー格子の長さ等式](../ATX9/index.md#prop-atx9-probe-modular-lattice)を商へ移せばモジュラー性も従います。

**証人、引き戻し、移送。** [証人の推論則](../ATX9/index.md#prop-atx9-witness-rules)の出現が必要な向きでは、複合プローブを付着して各添字の証人を取ります。逆向きでは証人の読み出しを有限回付着して複合プローブを出現させ、元の値の結論からcutで除きます。従って同値な構成要素への交換ができます。床条件 $T_a\le F$ が商でしか成立しないときも、$F\vee T_a$ は $F$ と同値で各添字で床条件を満たします。この代表に[引き戻しの欠損評価](../ATX9/index.md#prop-atx9-probe-pull-contraction)と[移送の長さ公式](../ATX9/index.md#prop-atx9-probe-transfer-maximal)を適用します。床変更では新床が各添字で旧床以上であることを要求します。床tap済みの値に対しては余分な床の付着をcutできます。

移送 $C$ の最大性を確認します。準同型 $\alpha:X\to Y$ と入力側プローブ $B$、出力側上限 $F$ の移送を考え、$T_a\le G\le F$ および $\alpha^*G\le B$ を商で仮定します。

$C(y)$ を付着すると証人 $x$ に対して $B(x),F(y-\alpha x)$ が供給されます。

前者と床から $G(\alpha x)$、後者から $G(y-\alpha x)$ が供給され、加算則で $G(y)$ が供給されます。cutにより $G\le C$ です。これで点ごとの比較が失敗する場合の最大性も得られます。

[引き戻しの区間同型](../ATX9/index.md#lem-atx9-probe-pull-interval)の証明に使われる結合保存・収縮・移送の最大性が全て成立するため、同じ両側の逆写像が商で得られます。

**角度計算。** [角度加法性](../ATX10/index.md#thm-atx10-probe-angular-additivity)は固定有限個の非負欠損の和です。その類が0であることと全項が0であることは、各項が和以下であることから同値です。各添字で高い共通tapを取って[角度接合](../ATX10/index.md#thm-atx10-probe-angular-product)を構成すれば全射性が成立します。指定した高いtapが商でのみ上界となる場合でも、接合証明の自由portの値と基準値の上界は、各結合の長さがtapの長さに等しいという商の等式だけで得られます。比較の非負な差の和が0なので各制限が一致し、基準値の式も等号です。[マスクの演算](../ATX10/index.md#prop-atx10-probe-mask-calculus)と[準同型の読み出し](../ATX10/index.md#prop-atx10-probe-mask-homomorphisms)は、各添字で十分低い床を用いた比較を移せば成立します。
<!-- proof-end -->

例えばマスクの順序 $T[g]\le T[h]$ は、次の数値列が消失することです。

$$
(\ln|X_i|)\int_{I_i}(g_i-h_i)_+\,d\omega_i.
$$

温度差が全添字で正でも成立し得ます。逆に群サイズが増えれば小さな温度差でも欠損が残ります。

また、[錐値の基本性質](../ATX6/index.md#prop-atx6-existence)の平行移動則と[三角変換の不変性](../ATX6/index.md#lem-atx6-reindex)は添字ごとの恒等式なので類へ移ります。固定実数の重みでの凸性も同様です。例えば錐値の類を値とする凸関数 $v$ が $s<t$ で $v(s)=v(t)$ を満たすとします。$r<s$ に対し $\lambda=(t-s)/(t-r)$ と置けば $0<\lambda<1$ で $s=\lambda r+(1-\lambda)t$ です。従って

$$
v(s)\le\lambda v(r)+(1-\lambda)v(t).
$$

$v(s)=v(t)$ を代入して $\lambda v(s)\le\lambda v(r)$、正の実数 $\lambda$ で割れば $v(r)\ge v(s)$ です。個々の値が無界な類でも、この差と固定実数倍の論証は有効です。

## 4. 近似列の極限を一つのプローブ列で表す

近似の次数を上げて得たプローブが互いに近づいても、形式的な極限しかなければ付着できません。代表を対角的に選ぶことで実際の列を作ります。有限段の距離 $d_i$ は[供給による順序と距離](../ATX8/index.md#prop-atx8-probe-order-metric)で定めた両向きの欠損の和です。以下、$\lim_{\mathscr U}$ は非負数列の超フィルターに沿う極限で、有界な大きい集合があればその実数極限、なければ $+\infty$ を表します。拡張距離のコーシー条件は、任意の $\epsilon>0$ に対し十分後ろの任意の2項の距離が $\epsilon$ 未満となることです。

<a id="thm-atx11-limit-probe-completeness"></a>

<!-- formal-statement-start -->
> **定理（極限プローブ空間の距離完備性）**
>
> port群とsectorの列を固定する。極限プローブ類上で拡張距離を
     
$$
d(F,G)=\lim_{\mathscr U}\bigl(D(F_i\mid G_i)+D(G_i\mid F_i)\bigr)
$$

> とする。極限値は $[0,+\infty]$ に取り、コーシー列は収束する。順序および固定context・値での供給は距離に関して閉じている。固定した補助データの下で平行移動、制限、結合、最大下界、床付き引き戻しは連続である。
<!-- formal-statement-end -->

### 証明の見取り図

有限個の近接条件を同時に満たす添字集合を作り、各添字でその条件の数に応じて近似列から代表を選びます。

<!-- proof-start -->
### 証明

非負数列の拡張実数超極限は、ある定数で上から抑えられる大きい集合があれば[錐値の商の全順序](#prop-atx11-vanishing-cone-order)で得られる実数、そうでなければ $+\infty$ とします。[距離の三角不等式](../ATX8/index.md#prop-atx8-probe-order-metric)を添字ごとに適用すれば三角不等式が得られ、距離0なら両欠損が消失するので同じ類です。

コーシー列 $(H^{(m)})_{m\ge1}$ から部分列 $F^{(j)}$ を選び $d(F^{(j)},F^{(j+1)})<2^{-j}$ とします。各代表を全添字で選びます。$E_k$ を $i>k$ かつ最初の $k$ 個の点ごとの距離がそれぞれ $2^{-j}$ 未満となる添字集合とします。距離の超極限がその閾値未満なので各条件は大きく、有限共通部分も大きいです。$E_0=\mathbb N$ とすると $E_k$ は減少し、$i>k$ により全共通部分は空です。従って各 $i$ に対し

$$
k(i)=\max\{k:i\in E_k\},\qquad F_i=F_i^{(k(i)+1)}
$$

と選べます。$i\in E_j$ なら $k(i)\ge j$ で、[供給による順序と距離](../ATX8/index.md#prop-atx8-probe-order-metric) で得た距離評価を各添字で繰り返すと

$$
d_i(F_i,F_i^{(j)})\le\sum_{r=j}^{k(i)}2^{-r}<2^{1-j}.
$$

$E_j$ は大きいので $d(F,F^{(j)})\le 2^{1-j}$ です。部分列は $F$ に収束します。

任意の $\epsilon>0$ に対し、元のコーシー列の十分後ろの2項間の距離は $\epsilon/2$ 未満です。その範囲にある部分列の項で、極限との距離も $\epsilon/2$ 未満となるものを選びます。十分大きい $m$ について、

$$
d(H^{(m)},F)\le d(H^{(m)},F^{(j)})+d(F^{(j)},F)<\epsilon
$$

が成立するので、元の列も収束します。

順序の閉性には $F^{(j)}\le G^{(j)}$ および $F^{(j)}\to F,G^{(j)}\to G$ を仮定します。[極限順序の定義](#def-atx11-limit-reading-supply)により示すべきは $D(F\mid G)=0$ です。ここから $D$ は添字ごとの欠損の類を表します。[有向三角不等式](../ATX8/index.md#prop-atx8-probe-order-metric)を二度適用すると

$$
D(F\mid G)\le D(F\mid F^{(j)})+
D(F^{(j)}\mid G^{(j)})+D(G^{(j)}\mid G).
$$

中央項は $F^{(j)}\le G^{(j)}$ により0です。十分大きい $j$ では残りの二項は有限距離以下なので実数定数の類であり、

$$
0\le D(F\mid G)\le d(F,F^{(j)})+d(G^{(j)},G).
$$

右辺は0へ近づくため、[錐値の商の全順序](#prop-atx11-vanishing-cone-order)より左辺は0です。従って $F\le G$ です。

有限距離の二類では両欠損の和が実数 $d(F,G)$ に等しいため、長さ差の恒等式と[リスト置換上界](../ATX8/index.md#prop-atx8-probe-list-comparison)を両方向に用いて

$$
|\ell(F)-\ell(G)|\le d(F,G),
$$

$$
|c_{\mathcal C}(F(x))-c_{\mathcal C}(G(x))|\le d(F,G)
$$

を得ます。個々の値が発散しても差は有限な実数の類です。供給される $F^{(j)}$ が $F$ に収束すると、任意の拡張で $F$ の非負増分は $d(F,F^{(j)})$ 以下となり0です。

[平行移動欠損公式](../ATX10/index.md#lem-atx10-probe-translation-defect)の共通移動不変性、[制限の欠損評価](../ATX10/index.md#prop-atx10-probe-restriction-contraction)、[格子演算の収縮](../ATX9/index.md#cor-atx9-probe-lattice-contraction)、[引き戻しの収縮](../ATX9/index.md#prop-atx9-probe-pull-contraction)はいずれも各添字で距離を増やさず、商で同じ評価が成立します。二変数の格子演算は一変数ずつ交換して距離の和で抑えられるので連続です。
<!-- proof-end -->

## 5. 内側と外側の極限を分ける

あるパラメータを固定したまま近似精度を上げ、次にそのパラメータも変える場合を考えます。内側で残った正の誤差が外側で消えることはありますが、逆向きには使えません。

<a id="def-atx11-iterated-cone-limit"></a>

<!-- formal-statement-start -->
> **定義（反復超フィルターと最終錐値空間）**
>
> 外側添字 $i$ と各 $i$ の内側添字 $j$ に非単項超フィルターを固定する。集合 $A$ が対の反復超フィルターで大きいとは
     
$$
\{i:\{j:(i,j)\in A\}\text{ が大きい}\}
$$

> が外側で大きいこととする。この対の超フィルターで消失誤差の商を作ったものを最終錐値空間とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx11-iterated-cone-limit -->
**定義の確認**。$a_{ij}=1/i$ とします。任意の $\epsilon>0$ について $i>1/\epsilon$ のとき内側の全添字で $a_{ij}<\epsilon$ です。外側ではこれらの $i$ が大きいので最終類は0ですが、各 $i$ の内側の類は正の定数 $1/i$ です。
<!-- definition-example-end -->

<a id="prop-atx11-iterated-limit-supply"></a>

<!-- formal-statement-start -->
> **命題（反復極限への供給の移行）**
>
> 大きい外側添字集合上で内側の等式・弱不等式が成立し、追加の非負実誤差 $\delta_i$ が外側で消失するなら、その等式・弱不等式は誤差を除いて最終空間へ移る。全内側拡張で増分が $\delta_i$ 以下の類となる読み出しは最終空間で供給される。逆向きは一般に成立しない。
<!-- formal-statement-end -->

### 証明の見取り図

許容誤差を半分ずつ外側と内側に割り当てます。逆向きに必要な出現は最終空間で先に作ります。

<!-- proof-start -->
### 証明

反復での大きさは、内側・外側それぞれの有限共通部分と補集合の性質から超フィルターの条件を満たします。例えば二集合の共通部分が大きいことは、両方の内側断面が大きい外側添字の共通部分で従います。有限集合は大きくありません。

弱不等式 $a\le b+\delta_i$ が内側で成立するなら $(a_{ij}-b_{ij}-\delta_i)_+$ は内側で消失します。任意の $\epsilon>0$ に対し、外側の大きい集合で $\delta_i<\epsilon/2$ かつ内側の大きい集合で正部分が $\epsilon/2$ 未満です。この対の集合は反復で大きく、$(a_{ij}-b_{ij})_+<\epsilon$ です。等式は両方向を適用します。

任意の最終拡張を選びます。その拡張は大きい外側添字について内側の拡張となるので、仮定により増分の類は $\delta_i$ 以下です。上の評価と非負性から最終増分は0です。任意の拡張について成立するので供給です。逆向きの反例を読み出しでも確認します。固定された非自明群 $X$、正の角度質量 $\omega(I)$ のsector上で、$T_0$ のportから温度 $1/i$ のtapを読むとします。内側添字 $j$ に依存しないため、[マスクの欠損式](../ATX10/index.md#prop-atx10-probe-mask-calculus)より元のportでの内側増分は正の定数 $\omega(I)\ln|X|/i$ です。一方全拡張でこの値以下なので、外側で消失し最終空間では供給されます。

内側の議論で供給された固定有限リストの出現が必要で、供給が最終空間でしか判明していない場合は、最終contextでそのリストを先に付着します。大きい外側添字について内側contextに実際の出現ができ、内側での結論を最終空間へ移せます。その結論が元の値の読み出しなら[極限でのcut](#prop-atx11-limit-probe-calculus)で余分な付着を除けます。
<!-- proof-end -->

次講ではこの最後の操作を利用し、指定sectorだけに依存する証人を作って乗法回路の出力とします。

## 演習

<a id="ex-atx11-a01"></a>

### ATX11-A01

- Level: A

**問題**

$a_i=i^2+2,\ b_i=i^2+1/i$ とします。$[a]-[b]$ と順序を求めてください。

<!-- solution-start -->
**詳細解答**

差は $2-1/i$ です。定数2との差の絶対値は $1/i$ であり、任意の $\epsilon>0$ に対し $i>1/\epsilon$ で消えます。[商の定義](#def-atx11-vanishing-cone-classes)から $[a]-[b]=2>0$。従って $[b]<[a]$ です。
<!-- solution-end -->

<a id="ex-atx11-a02"></a>

### ATX11-A02

- Level: A

**問題**

固定sectorの質量を $1/2$、群の大きさを $2^i$、温度差を $1/i$ とします。欠損の類を求めてください。

<!-- solution-start -->
**詳細解答**

[マスクの欠損式](../ATX10/index.md#prop-atx10-probe-mask-calculus)で $(i\ln2)(1/i)(1/2)=\ln2/2$ です。各添字でこの値なので類も $\ln2/2$。温度差の類だけは0ですが、増分は0ではありません。
<!-- solution-end -->

<a id="ex-atx11-a03"></a>

### ATX11-A03

- Level: A

**問題**

全拡張で増分が $3/i$ 以下なら供給されることを示してください。

<!-- solution-start -->
**詳細解答**

任意の $\epsilon>0$ に対し $i>3/\epsilon$ で全拡張の非負増分が $\epsilon$ 未満です。この添字集合は補集合が有限なので大きいです。[一様判定](#lem-atx11-limit-uniform-supply)より供給されます。
<!-- solution-end -->

<a id="ex-atx11-a04"></a>

### ATX11-A04

- Level: A

**問題**

$a_{ij}=1/j+2/i$ の内側の類と最終類を求めてください。

<!-- solution-start -->
**詳細解答**

各固定 $i$ で $1/j$ が消失するので内側の類は $2/i$。外側で $2/i<\epsilon/2$ となる大きい集合を取り、内側で $1/j<\epsilon/2$ とすれば和は $\epsilon$ 未満です。[反復極限への移行](#prop-atx11-iterated-limit-supply)から最終類は0です。
<!-- solution-end -->

<a id="ex-atx11-b01"></a>

### ATX11-B01

- Level: B

**問題**

二つの非負増分の合計が消失し、逆順でも合計が等しいとき、逆順の各増分が消失することを示してください。項数が増える場合の逆向きの反例も挙げてください。

<!-- solution-start -->
**詳細解答**

逆順の増分を $u_i,v_i\ge0$ とすると $0\le u_i,v_i\le u_i+v_i$ です。合計が $\epsilon$ 未満の大きい集合上で各項も $\epsilon$ 未満なので消失します。逆に $i$ 項で各項 $1/i$ とすれば最大の項でも消失しますが合計は1です。固定有限項という[極限計算](#prop-atx11-limit-probe-calculus)の仮定が必要です。
<!-- solution-end -->

<a id="ex-atx11-b02"></a>

### ATX11-B02

- Level: B

**問題**

$F_i,G_i$ の有向欠損がそれぞれ $2+1/i$ と $1/i$ であるとします。$d(F,G)$、$\ell(F)-\ell(G)$、比較順序を求めてください。前者を $D(F_i\mid G_i)$ とします。

<!-- solution-start -->
**詳細解答**

和は $2+2/i$ なので[拡張距離](#thm-atx11-limit-probe-completeness)は2です。[欠損の定義](../ATX8/index.md#def-atx8-probe-joint-defect)より共通の結合の長さが差で相殺されるため、

$$
\ell(F_i)-\ell(G_i)=D(F_i\mid G_i)-D(G_i\mid F_i)=2.
$$

従って長さ差の類も2。後者の欠損が消失するため $G\le F$ ですが、前者は消失しないので $F\le G$ は不成立です。
<!-- solution-end -->

<a id="ex-atx11-b03"></a>

### ATX11-B03

- Level: B

**問題**

完備性の証明で $i\in E_4$、$k(i)=6$ とします。選んだ代表の $F_i^{(4)}$ からの距離上界を求めてください。条件 $i>k$ を課す理由も述べてください。

<!-- solution-start -->
**詳細解答**

[対角選択](#thm-atx11-limit-probe-completeness)より選んだ代表は $F_i^{(7)}$ です。三角不等式で距離は $2^{-4}+2^{-5}+2^{-6}=7/64$ 未満です。無限尾の和 $2^{1-4}=1/8=8/64$ 以下になります。$i>k$ がなければ全ての $E_k$ に入る添字で最大 $k(i)$ が存在しない可能性があります。各有限共通部分の大きさを損なわず対角選択を有限にする条件です。
<!-- solution-end -->

<a id="ex-atx11-c01"></a>

### ATX11-C01

- Level: C

**問題**

固定sectorの質量 $\omega(I)=1/2$、$|X_i|=2^i$ とし、マスク $F_i^{(j)}$ の温度を全方向で $2+1/(ij)$、$G_i$ を温度2とします。距離 $d(F^{(j)},G)$ を求め、$j\to\infty$ の収束と、各固定 $j$ では $G$ のportが $F^{(j)}$ を供給しないことを示してください。最後に反復極限で $j$ を内側に取る場合を確認してください。

<!-- solution-start -->
**詳細解答**

[マスクの欠損式](../ATX10/index.md#prop-atx10-probe-mask-calculus)から
    
$$
D(F_i^{(j)}\mid G_i)=\frac{\ln2}{2j},\qquad
D(G_i\mid F_i^{(j)})=0.
$$

従って[距離の定義](#thm-atx11-limit-probe-completeness)で $d(F^{(j)},G)=\ln2/(2j)$。これは $j\to\infty$ で0なので $G$ が距離極限です。しかし固定 $j$ では第一の欠損は正の定数であり、[極限供給](#def-atx11-limit-reading-supply)の順序判定から供給されません。反復極限で $i$ を固定して内側 $j\to\infty$ を取れば欠損の内側の類は0です。[反復極限への移行](#prop-atx11-iterated-limit-supply)より最終空間でも供給されます。群の大きさと温度差を先に掛けることが必要です。
<!-- solution-end -->

