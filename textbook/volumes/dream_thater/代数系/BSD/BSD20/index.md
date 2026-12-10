# BSD20 精密BSDのp部分・岩澤理論・例の数値検算・高階数の停止線

## 1. 階数が一致した後に残る問い

[解析的階数0・1のGross–Zagier–Kolyvagin定理](../BSD19/index.md#thm-bsd19-analytic-rank) によって、解析的階数が0または1なら有理点群の階数が一致し、Tate–Shafarevich群（以下Sha）が有限になることを学びました。有限群の位数を求めることは、有限性の証明とは別の問題です。

以下 $E/\mathbb Q$ を楕円曲線とし、解析的階数と代数的階数が共に $r$、Shaが有限とします。

[Taylor先頭係数の取り出し](../BSD1/index.md#prop-bsd1-leading-coefficient) に従い $L^*(E,1)=L^{(r)}(E,1)/r!$ とします。

微分は曲線 $E$ を固定して複素変数 $s$ に関して行います。特に $L'(E,1)=\left.\frac{d}{ds}L(E,s)\right|_{s=1}$ です。中心を移す変数 $u=s-1$ に対しては $du/ds=1$ なので、$u$ による展開の一次係数はこの導関数に一致します。

実周期 $\Omega_E$ は [全実点上の積分](../BSD1/index.md#def-bsd1-real-period)、$R_E$ は [BSDのレギュレータ](../BSD1/index.md#def-bsd1-regulator)（階数0なら1、階数1なら自由部分の生成元の高さ $2\widehat h(P)$）、$c_\ell$ は [局所Tamagawa数](../BSD1/index.md#def-bsd1-tamagawa) です。

$\#G$ は有限群 $G$ の元の個数を表します。[有理有限位数点の部分群](../../EC/EC5/index.md#def-ec5-rational-torsion) の位数を $t=\#E(\mathbb Q)_{\rm tors}$、Tate–Shafarevich群の位数を $S=\#\operatorname{Sha}(E/\mathbb Q)$ と書きます。積の添字 $\ell$ は有限素数全体を動き、付値を取る素数 $p$ とは区別します。

[精密BSD予想](../BSD1/index.md#ref-bsd1-refined) の等式は

$$
\frac{L^*(E,1)}{\Omega_E R_E}
=\frac{S\prod_\ell c_\ell}{t^2}.
$$

良還元では $c_\ell=1$ なので積は有限個の非自明因子からなります。左辺は実数ですが、素因数の指数として比較するには有理数であることが必要です。階数0の有理性はモジュラー記号による特殊値の定理、階数1の有理性はGross–Zagier公式の帰結として知られています（Jetchev–Skinner–Wan [2], §1.2）。高階数についてその有理性を無条件には仮定しません。

## 2. 素数ごとの等式

非零有理数 $x$ は素数 $p$ に対し $x=p^m a/b$（$a,b$ は $p$ と互いに素な非零整数）と書けます。$v_p(x)=m$ は符号によらず、積について加法的です。分母にある $p$ は負の指数を与えます。

<a id="def-bsd20-p-part"></a>

<!-- formal-statement-start -->
> **定義（精密BSD式のp部分）**
> $E/\mathbb Q$ の解析的階数と代数的階数が一致し、Shaが有限で、$A=L^*(E,1)/(\Omega_E R_E)$ が非零有理数とする。素数 $p$ における精密BSD式のp部分とは
$$
v_p(A)=v_p(S)+\sum_\ell v_p(c_\ell)-2v_p(t)
$$
> という等式をいう。$S=\#\operatorname{Sha}(E/\mathbb Q)$、$t=\#E(\mathbb Q)_{\rm tors}$、$c_\ell$ は局所Tamagawa数、$\Omega_E$ は全実周期、$R_E$ はBSDのレギュレータ、$L^*(E,1)$ は中心のTaylor先頭係数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd20-p-part -->
**定義の確認**：算術データの模型として $A=9/20$、$S=9$、$\prod c_\ell=5$、$t=10$ とします。

すべての分母は非零、積は有限で、$A$ は非零有理数です。実在曲線の階数一致やShaの有限性は、この数値模型では仮定の代わりに検証できるものではありません。

付値は分子の素因数の指数から分母の指数を引けば求まります。

$$
A=\frac{3^2}{2^2\cdot5},\qquad S=3^2,\qquad
\prod_\ell c_\ell=5,\qquad t=2\cdot5.
$$

$p=5$ なら左辺は $-1$、右辺は $0+1-2=-1$ ですから5部分が成立します。$p=3$ では左辺2、右辺 $2+0-0=2$、$p=2$ では左辺 $-2$、右辺 $0+0-2=-2$ です。他の素数で両辺は0です。

この模型は実在曲線のデータと主張しているのではありません。
<!-- definition-example-end -->

<a id="thm-bsd20-prime-reassembly"></a>

<!-- formal-statement-start -->
> **定理（全素数の付値からの精密式の復元）**
> $A,B$ を正の有理数とする。$A=B$ であるための必要十分条件は、すべての素数 $p$ で $v_p(A)=v_p(B)$ となることである。
<!-- formal-statement-end -->

### 証明の見取り図

比を既約分数にすれば、分子または分母が1以外の場合に検出する素数があります。

<!-- proof-start -->
### 証明

$A=B$ なら任意の $p$ で付値は等しくなります。逆に $A/B=u/v$ と既約分数表示し、$u,v$ を互いに素な正整数とします。全素数で

$$
0=v_p(A)-v_p(B)=v_p(u)-v_p(v).
$$

$u>1$ なら素因数 $p$ があり、互いに素なので $v_p(u)>0=v_p(v)$ となって矛盾します。$v>1$ ならその素因数を選ぶと同じ等式の右辺は負になって矛盾します。よって $u=v=1$、$A=B$ です。
<!-- proof-end -->

従って有限個の例外素数を残す結果では、比がそれらの素数の整数冪の積であることまでしか言えません。正値性も必要です。$1$ と $-1$ は全素数で同じ付値を持ちます。

## 3. 岩澤理論が比較する二つの側

[円分塔のp無限Selmer群](../../IWA/IWA18/index.md#def-iwa18-tower-selmer) を $E$ に対し構成します。

円分 $\mathbb Z_p$ 拡大を $\mathbb Q_\infty/\mathbb Q$、そのGalois群を $\Gamma$ とします。

[位相的生成元](../../IWA/IWA1/index.md#def-iwa1-topological-generator) $\gamma$ を一つ選び $T=\gamma-1$ とします。[岩澤代数の冪級数表示](../../IWA/IWA3/index.md#thm-iwa3-power-series-isomorphism) によって次の二つの環を同一視できます。

$$
\Lambda=\mathbb Z_p[[\Gamma]]\simeq\mathbb Z_p[[T]].
$$

ここで $\mathbb Z_p$ は $p$ 進整数環です。非零元 $z\in\mathbb Z_p$ は

$$
z=p^ku,\qquad k\ge0,\quad u\in\mathbb Z_p^\times
$$

と分解できます。$u$ は逆元を持つ単数です。この指数を $v_p(z)=k$ と書きます。有理数上での付値と両立します。

Selmer群は局所条件付きのコホモロジー群で、[Pontryagin双対](../../IWA/IWA18/index.md#def-iwa18-pontryagin) を取った加群

$$
X=\operatorname{Sel}_{p^\infty}(E/\mathbb Q_\infty)^\vee
$$

が算術側です。この加群が[有限生成ねじれ加群](../../IWA/IWA5/index.md#def-iwa5-fg-torsion)（有限個の生成元を持ち、各元が環のある非零元で消える加群）である場合には[特徴イデアル](../../IWA/IWA6/index.md#def-iwa6-characteristic) が定義されます。これは加群の高さ1の素因子における長さを記録するイデアルです。一方、解析側では複素特殊値を周期で割り、局所因子を補正して $p$ 進L関数 $\mathcal L_{E,p}(T)$ を構成します。

例えば[良通常還元](../../IWA/IWA19/index.md#def-iwa19-ordinary)（良還元で点数差 $a_p$ が $p$ で割れない場合）の円分主予想は、適切な局所条件・規格化の下で、これらのイデアルが一致するという形を取ります。超特異還元では通常還元の補間式をそのまま使わず、対応する修正Selmer群と符号付きp進L関数を用いる版を区別します。

$$
\operatorname{char}_\Lambda X=(\mathcal L_{E,p}(T)).
$$

CMの場合の具体的な定理は [CM楕円曲線の円分主予想](../../IWA/IWA19/index.md#thm-iwa19-main) で扱いました。非CMの場合の定理には別の仮定が必要です。例えば [1] の Theorem A は、重さ2の新形式の場合に、奇素数で通常性、残余既約性、別の素数での乗法的還元と残余分岐を要求します。Theorem B, C では基礎体の特殊値へ移ります。

次の単純化した模型で、冪級数の定数項が有限群の位数に関わる仕組みを確認します。$(f)$ は $f$ が生成するイデアル、$TM=\{Tm:m\in M\}$ は $T$ 倍で得られる部分加群です。$M/TM$ を取ることにより、$T$ の作用を零にします。

<a id="prop-bsd20-specialization"></a>

<!-- formal-statement-start -->
> **命題（巡回岩澤加群の定数項特殊化）**
> 素数 $p$ に対し $\Lambda=\mathbb Z_p[[T]]$ とする。$f\in\Lambda$ が $f(0)\ne0$ を満たし、$M=\Lambda/(f)$ とする。このとき
$$
M/TM\simeq\mathbb Z_p/(f(0)),
\qquad
\#(M/TM)=p^{v_p(f(0))}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

$T$ を零にする操作は定数項を取る写像であり、$f$ が生成した関係は $f(0)$ が生成する関係へ移ります。

<!-- proof-start -->
### 証明

定数項を取る環準同型 $\pi:\Lambda\to\mathbb Z_p$ は定数冪級数を像に持つので全射です。定数項が零の級数は $T$ をくくれるため核は $(T)$ です。$M$ をさらに $TM$ で割ると $\Lambda/(f,T)$ になります。

写像 $g\mapsto g(0)\bmod f(0)$ の核を調べます。$g(0)=a f(0)$ なら $g-af$ の定数項は零なので $g-af\in(T)$ です。逆に $g\in(f,T)$ なら定数項は $f(0)$ の倍数です。従って核はちょうど $(f,T)$ であり、商は $\mathbb Z_p/(f(0))$ と同型です。

$f(0)=p^k u$（$k\ge0$、$u$ は単数）と分解すると生成イデアルは $(p^k)$ と一致します。商の剰余類は $0,1,\ldots,p^k-1$ で尽くされ、位数は $p^k$ です。
<!-- proof-end -->

例えば $p=5$、$f=25(T-5)$ なら $f(0)=-125$ なので商の位数は125です。

$f=T$ なら定数項が零で、商は $\mathbb Z_p$、無限となります。

この模型だけで一般のSelmer群の位数が求まるわけではありません。

例えば有限加群 $\Lambda/(p,T)$ は高さ1のどの素イデアルで局所化しても零（$p$ または $T$ の一方が可逆になる）なので特徴イデアルは単位イデアルですが、その $T$ による商は位数 $p$ です。

有限加群の寄与を無視すると特殊化の位数を誤ります。

さらに、[通常還元の単数根](../../IWA/IWA19/index.md#def-iwa19-ordinary) $\alpha_p$ を使う [自明指標の補間式](../../IWA/IWA19/index.md#eq-iwa19-trivial-interpolation) では

$$
\mathcal L_{E,p}(0)
=(1-\alpha_p^{-1})^2 L(E,1)/\Omega_E^+.
$$

$\Omega_E^+$ は正の基本実周期です。実点群が二成分なら全実周期はその2倍です。奇素数の付値では2は単数ですが、$p=2$ ではこの違いは消えません。また $\alpha_p\equiv1\pmod p$ なら補間因子は単数でなく、その寄与を落としてはいけません。

実際の証明では、主予想に加えて基礎体Selmer群との比較（局所条件の核・余核の評価）、補間因子とTamagawa因子、周期の規格化を合わせます。[局所像を含めた有限層の位数公式](../../IWA/IWA20/index.md#prop-iwa20-local-count) でも、局所像の位数を落とすと大域群の位数が変わりました。ただし同命題は局所制限の核についての公式で、楕円曲線のKummer像を許すSelmer条件と同一ではありません。階数1では中心値そのものが零であり、単なる定数項比較に代わり、先頭係数や高さの比較が必要です。これらの深い比較定理は以下で引用します。

## 4. 既知のp部分定理を適用する条件

[良還元](../../EC/EC9/index.md#def-ec9-good-reduction) とは局所最小モデルの法 $p$ の曲線が非特異であることです。良還元で $a_p=p+1-\#E(\mathbb F_p)$ が $p$ で割れないときを良通常還元、割れるときを良超特異還元といいます（[通常還元の単数根の導入](../../IWA/IWA19/index.md#def-iwa19-ordinary)）。ここで $E(\mathbb F_p)$ は還元曲線の無限遠点も含めた点集合です。

[乗法的還元](../../EC/EC9/index.md#def-ec9-reduction-types) は最小モデルの還元が節点を持つ場合です。[半安定](../../EC/EC9/index.md#def-ec9-semistable) とは各有限素数で良還元または乗法的還元のいずれかを持つことです。

$E[p]=\{P\in E(\overline{\mathbb Q}):[p]P=O\}$ は $p$ 倍で原点 $O$ になる点の群です。[Tate加群の階数と有限商](../BSD8/index.md#thm-bsd8-tate-rank) により $T_pE/pT_pE\simeq E[p]$ は二次元 $\mathbb F_p$ ベクトル空間です。[Tate加群のGalois表現](../BSD8/index.md#def-bsd8-galois-representation) をこの商に落とすと、絶対Galois群 $G_{\mathbb Q}=\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)$ の $E[p]$ への作用を得ます。

既約性とはGalois群全体で保存される一次元部分空間がないこと、素数 $q$ で分岐するとは $q$ の慣性群の作用が非自明であることです。

<a id="thm-bsd20-rank-zero"></a>

<!-- formal-statement-start -->
> **定理（Skinnerの解析的階数0のp部分：引用）**
> $E/\mathbb Q$ を楕円曲線、$p\ge3$ を素数とし、$E$ は $p$ で良通常還元または乗法的還元を持つとする。$E[p]$ は既約であり、$q\ne p$ なる素数で $E$ が乗法的還元を持ち、$E[p]$ が $q$ で分岐するとする。さらに $L(E,1)\ne0$ とする。このとき
$$
v_p(L(E,1)/\Omega_E)
=v_p(S)+\sum_\ell v_p(c_\ell).
$$
> ここで $\Omega_E$ は全実周期、$S$ はShaの位数である。
<!-- formal-statement-end -->

出典は Skinner [1], Theorem C (p.173), §3.3。通常還元ではSkinner–UrbanとKatoの主予想の結果を用い、乗法的還元では特殊化の追加の議論を用います。本講は原証明を引用し、精密式との対応を確認します。

[解析的階数0・1のGross–Zagier–Kolyvagin定理](../BSD19/index.md#thm-bsd19-analytic-rank) から $r=0$、Shaは有限です。

既約性のため $E[p]$ に非零の有理点がありません。

実際、[有限群の Cauchy の定理](../../GRP/GRP4/index.md#thm-grp4-cauchy) により、もし $p$ が $t$ を割れば有限アーベル群 $E(\mathbb Q)_{\rm tors}$ に位数 $p$ の点が存在し、その張る一次元空間はGalois群に固定され、既約性に反します。

従って $v_p(t)=0$、また $R_E=1$ です。

引用した等式は [精密BSD式のp部分](#def-bsd20-p-part) そのものになります。

周期の規約で正の基本実周期と全実周期が異なる場合にも、その比は実成分数1または2です。奇素数ではこの違いによる付値の差はありません。

<a id="thm-bsd20-rank-one"></a>

<!-- formal-statement-start -->
> **定理（Jetchev–Skinner–Wanの解析的階数1のp部分：引用）**
> $E/\mathbb Q$ は半安定で解析的階数1とする。$p\ge5$ は良還元素数であり、$E[p]$ は既約とする。このとき
$$
v_p(L'(E,1)/(\Omega_E R_E))
=v_p(S)+\sum_\ell v_p(c_\ell).
$$
> $\Omega_E$ は全実周期、$R_E$ はBSDのレギュレータ、$S$ はShaの位数である。
<!-- formal-statement-end -->

出典は Jetchev–Skinner–Wan [2], Theorem 1.2.1, 式(1.1.a), §7。

ここでは同定理の $p\ge5$ の部分だけを引用します。

階数と有限性は [BSD19の定理](../BSD19/index.md#thm-bsd19-analytic-rank) により、また $v_p(t)=0$ は直前の既約性の議論により従います。

$r=1$ では $1!=1$ なので先頭係数は $L'(E,1)$ です。

この式も [精密BSD式のp部分](#def-bsd20-p-part) です。

無限素点の成分因子が別に記される規約でも、奇素数ではその付値は零です。

階数0の上の引用では通常性（または乗法的還元）と補助素数の分岐が必要でしたが、階数1の上の引用は半安定・良還元・既約性を要求し、超特異還元も含みます。これは両定理の適用範囲の比較であり、他の定理で扱える場合を排除するものではありません。$p=3$ についても [2] に追加の結果がありますが、ここで採用した範囲からは除きます。

## 5. 実在曲線による因子の検算

LMFDB 11.a2（Cremona 11a1）を選びます。

$$
E:y^2+y=x^3-x^2-10x-20.
$$

大域最小モデルの係数は $(a_1,a_2,a_3,a_4,a_6)=(0,-1,1,-10,-20)$ です。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) に代入すると $b_2=-4,\ b_4=-20,\ b_6=-79,\ b_8=-21$ となります。例えば $b_8=4(-1)(-20)+(-1)-100=-21$ です。

$$
\begin{aligned}
c_4&=b_2^2-24b_4=496,\\
\Delta&=-b_2^2b_8-8b_4^3-27b_6^2+9b_2b_4b_6\\
&=336+64000-168507-56880\\
&=-161051=-11^5.
\end{aligned}
$$

全素数で判別式指数が12未満なので [最小判別式の判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) より大域最小です。

11以外では判別式が単数なので [最小判別式による良還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) より良還元です。11では $496\equiv1\pmod{11}$ なので $c_4$ は単数です。[還元型の判定](../../EC/EC9/index.md#def-ec9-reduction-types) により乗法的還元です。

分裂性を判定するため、[幾何学的非特異性の判定](../../EC/EC1/index.md#def-ec1-geometrically-smooth) を使って節点の接線を求めます。方程式を $F(x,y)=0$ と書き、

$$
F(x,y)=y^2+y-x^3+x^2+10x+20
$$

とします。下付き添字は他方の変数を固定した偏微分を表します。

$$
F_x=-3x^2+2x+10,\qquad F_y=2y+1.
$$

$(5,5)$ では $F=0$、$F_x=-55$、$F_y=11$ なので、法11では両偏微分が零です。

この点を原点へ移す可逆な座標変換 $x=5+u,\ y=5+v$ を使います。法11での方程式は

$$
v^2=3u^2+u^3.
$$

実際、左辺は $30+11v+v^2$、右辺は $30+55u+14u^2+u^3$ です。

[還元型の判定](../../EC/EC9/index.md#def-ec9-reduction-types) では、原点での最低次の斉次式が接線方向を与えます。法11で $5^2\equiv3$ なので

$$
v^2-3u^2=(v-5u)(v+5u).
$$

二つの一次因子が法11で相異なり、どちらも $\mathbb F_{11}$ 上にあるので分裂乗法的です。

[Tate曲線の付値と成分群](../BSD6/index.md#prop-bsd6-valuation-component) より成分数は判別式指数5、従って $c_{11}=5$、$\prod c_\ell=5$ です。

有限位数点の群についてはデータベース [3] から巡回群 $\mathbb Z/5\mathbb Z$ を入力とします。

点 $(5,5)$ は $30=125-25-50-20$ によって曲線上にあることを確かめられます。

さらに [弦と接線による加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) で位数を確認できます。

今度は有理数上の点 $P=(5,5)$ に戻ります。$F_y(P)=11\ne0$ なので曲線を局所的に $y=y(x)$ と書けます。$F(x,y(x))=0$ の連鎖律から

$$
F_x+F_y\frac{dy}{dx}=0,\qquad
\frac{dy}{dx}(P)=-\frac{F_x(P)}{F_y(P)}
=\frac{55}{11}=5.
$$

したがって接線の傾きは5です。法11ではこの除法ができないため、先ほどは二次の斉次項から節点の接線を求めました。

直線 $y=5x-20$ を曲線に代入すると

$$
x^3-26x^2+185x-400=(x-5)^2(x-16)=0.
$$

第三交点は $(16,60)$、反転は $(x,y)\mapsto(x,-1-y)$ なので $2P=(16,-61)$ です。$P$ と $2P$ を結ぶ直線は傾き $(-61-5)/(16-5)=-6$、方程式 $y=-6x+35$ です。代入で得る三次式は

$$
x^3-37x^2+416x-1280=(x-5)(x-16)^2.
$$

第三交点は $(16,-61)$、従って $3P=(16,60)=-2P$、$5P=O$ です。

$P\ne O$ で5は素数なので位数は5です。

これで群に5位数点があることは独立に確認できました。

群全体の位数が5であることは [3] のデータを用います。

データベース [3] の階数0という入力に対し、[BSDのレギュレータ](../BSD1/index.md#def-bsd1-regulator) は空行列式1です。

周期は [3] のBSD invariants、中心L値は同ページからたどれる [L関数のデータ](https://www.lmfdb.org/L/2/11/1.1/c1/0/0) の数値を入力として取り、精密式で組み合わせます。

| 因子 | 値 |
|---|---:|
| 全実周期 | 1.269209304279553 |
| 中心L値 | 0.253841860855911 |
| レギュレータ | 1 |
| Tamagawa積 | 5 |
| 有理有限位数点数 | 5 |

精密式の右辺からSha以外の因子を除くと、解析側から予測される位数は

$$
S_{\rm an}
=\frac{0.253841860855911\cdot25}{1.269209304279553\cdot5}
\simeq1.
$$

この計算では $t$ を二乗するのが重要です。二乗しないなら約 $1/5$ になり、有限群の位数として不適切です。表の近似値だけでは正確な有理性や等式を証明したことにはなりません。[3] の analytic order は予測値であり、ここではShaの位数を独立計算した入力とはしません。

この曲線の5部分に [Skinnerの定理](#thm-bsd20-rank-zero) を直接適用できるでしょうか。$E[5]$ には有理な位数5の点があるため、その点が張る一次元部分空間がGalois群で保存されます。既約性が成立しないので、この定理からは5部分を導けません。実在のデータで、定理の仮定が本当に必要な確認項目であることが分かります。

## 6. 高階数の問題へ

階数0・1では、補助虚二次体への基礎体拡大によって中心の単純零点を作り、[BSD16のGross–Zagier公式](../BSD16/index.md#thm-bsd16-nontorsion) が中心の一次導関数から無限位数の点を与え、[BSD18のKolyvagin定理](../BSD18/index.md#thm-bsd18-kolyvagin) がその一つの点から階数とShaの有限性を制御しました。解析的階数が2以上のときは $L'(E,1)=0$ です。補助二次捻りとの積を作っても零点の位数は減りません。実際、二つの正則関数 $f,g$ が中心でそれぞれ位数 $m,n\ge0$ を持つとします（中心値が非零なら位数0）。$u=s-1$ とすると

$$
f(1+u)g(1+u)=u^{m+n}(a+O(u))(b+O(u)),\quad ab\ne0.
$$

従って積の零点の位数は $m+n\ge m$ です。$m\ge2$ なら積の一次微分から非零の高さは得られません。これがBSD19の方法の具体的な限界です。

高階数では階数の一致自体、Shaの有限性、精密式の全素数での成立などを区別して追う必要があります。岩澤理論で得られる個別の主予想や先頭係数の関係だけで、任意の階数の複素BSDが証明されたとは結論できません。

## 7. 演習


<a id="ex-bsd20-a1"></a>

### A1. 付値の会計

- Level: A
- ID: BSD20-A1

模型で $A=27/10$、$S=9$、$\prod c_\ell=30$、$t=10$ とする。2,3,5部分を検査せよ。

<!-- solution-start -->
### 詳細解答

$A=3^3/(2\cdot5)$ なので左辺は順に $-1,3,-1$。右辺は2で $0+1-2=-1$、3で $2+1-0=3$、5で $0+1-2=-1$。三つとも [p部分の定義](#def-bsd20-p-part) の等式を満たす。他の素数ではすべて0である。
<!-- solution-end -->


<a id="ex-bsd20-a2"></a>

### A2. 残った例外素数

- Level: A
- ID: BSD20-A2

正の有理数 $A,B$ の付値が5以外で等しく、$v_5(A)=2,\ v_5(B)=4$ とする。比 $A/B$ を求めよ。

<!-- solution-start -->
### 詳細解答

比の5付値は $2-4=-2$、他は0。$25A/B$ は全素数で付値0なので [全素数の復元定理](#thm-bsd20-prime-reassembly) により1に等しい。従って $A/B=1/25$。
<!-- solution-end -->


<a id="ex-bsd20-a3"></a>

### A3. 冪級数の定数項

- Level: A
- ID: BSD20-A3

$\Lambda=\mathbb Z_3[[T]]$、$M=\Lambda/(3(T+9))$ とする。$M/TM$ の位数を求めよ。

<!-- solution-start -->
### 詳細解答

$f(0)=27=3^3$。 [定数項特殊化](#prop-bsd20-specialization) により商は $\mathbb Z_3/(27)$、位数は27である。
<!-- solution-end -->


<a id="ex-bsd20-a4"></a>

### A4. 既約性と有理点

- Level: A
- ID: BSD20-A4

素数 $p=7$ について、ある楕円曲線の有理有限位数点群の位数が14だったとする。$E[7]$ は既約になり得るか。

<!-- solution-start -->
### 詳細解答

有限アーベル群の位数14は7で割れるので位数7の元 $P$ が存在する。これは[有限群の Cauchy の定理](../../GRP/GRP4/index.md#thm-grp4-cauchy) による。$P$ は有理点なのでどのGalois元も固定する。$\mathbb F_7P$ は次元1で、次元2の $E[7]$ の非零真部分空間である。従って既約でない。
<!-- solution-end -->


<a id="ex-bsd20-b1"></a>

### B1. 補間因子の寄与

- Level: B
- ID: BSD20-B1

模型として $p=5$、$\alpha=6$、$L(E,1)/\Omega_E^+=1/25$ を補間式に代入する。補間値の付値を求め、中心値の比の付値との違いを説明せよ。$\alpha$ は実曲線の単数根とは仮定しない。

<!-- solution-start -->
### 詳細解答

[自明指標の補間式](../../IWA/IWA19/index.md#eq-iwa19-trivial-interpolation) の補間因子に模型の値を代入すると $1-\alpha^{-1}=1-1/6=5/6$ は付値1。補間値は $(5/6)^2/25=1/36$ で付値0である。中心値の比は付値 $-2$ なので差は2。補間因子が単数でないため定数項から中心値の付値へ移るときに補正が必要になる。
<!-- solution-end -->


<a id="ex-bsd20-b2"></a>

### B2. 定理の適用範囲

- Level: B
- ID: BSD20-B2

半安定な解析的階数1の曲線が $p=7$ で良超特異還元を持ち、$E[7]$ は既約とする。第4節のどちらの定理を適用できるか。もし既約性を除けばどうなるか。

<!-- solution-start -->
### 詳細解答

[Jetchev–Skinner–Wanの定理](#thm-bsd20-rank-one) は階数1、半安定、$7\ge5$、良還元、既約性をすべて満たす。通常性は要求されない。[Skinnerの階数0定理](#thm-bsd20-rank-zero) は階数条件も還元条件も満たさない。既約性を除けば前者もそのままでは適用できず、別の定理が必要となる。
<!-- solution-end -->


<a id="ex-bsd20-b3"></a>

### B3. 高さと指数

- Level: B
- ID: BSD20-B3

階数1で自由部分の基底が $P$、$R_E=3/2$ とする。$Q=4P$ を自由部分の部分群の基底に使ったときの高さ行列式と真のレギュレータの比を求めよ。

<!-- solution-start -->
### 詳細解答

[BSD2のレギュレータの指数による評価](../BSD2/index.md#thm-bsd2-regulator-change) では、部分群の指数の二乗が掛かる。

自由部分を $\mathbb Z P$ とすると $\mathbb Z Q=4\mathbb Z P$ で剰余類は4個。

[高さペアリングの双線形性](../BSD2/index.md#thm-bsd2-height-pairing) から $B(4P,4P)=16B(P,P)=24$。

真のレギュレータとの比は $24/(3/2)=16$。

$Q$ は自由部分全体の基底ではない。
<!-- solution-end -->


<a id="ex-bsd20-b4"></a>

### B4. 高階数と積の零点

- Level: B
- ID: BSD20-B4

中心からの変数を $u=s-1$ とし、$f(1+u)=2u^2+3u^3+O(u^4)$、$g(1+u)=4u+O(u^2)$ とする。積の零点の位数と三階微分を求めよ。

<!-- solution-start -->
### 詳細解答

第6節の積の議論に従って、まず最低次の項をくくる。

$$
f(1+u)g(1+u)
=u^2(2+3u+O(u^2))\,u(4+O(u)).
$$

括弧内の積の定数項は $2\cdot4=8\ne0$。したがって積の最小次数は $2+1=3$ である。

従って $(fg)(1+u)=8u^3+O(u^4)$。

[Taylor先頭係数](../BSD1/index.md#prop-bsd1-leading-coefficient) により三階微分は $3!\cdot8=48$。

一次微分は0である。
<!-- solution-end -->


<a id="ex-bsd20-c1"></a>

### C1. 階数0の実データと素数別の判定

- Level: C
- ID: BSD20-C1

第5節の曲線で、数値ではなく正確な入力として $L(E,1)/\Omega_E=1/5$ が別途得られたと仮定する。$c_{11}=5,\ t=5,\ r=0$ とする。(i) 精密式が予測するSha位数、(ii) 5部分にSkinnerの定理を適用できるか、(iii) 5以外の全素数でp部分が証明済みと追加仮定した場合に残る可能性を求めよ。

<!-- solution-start -->
### 詳細解答

(i) [精密BSD式](../BSD1/index.md#ref-bsd1-refined) に $R_E=1$ を代入して $1/5=S\cdot5/25=S/5$、予測は $S=1$ である。

(ii) $E(\mathbb Q)$ の有限位数部分は位数5なので、非零有理5位数点の生成する直線が保存され、$E[5]$ は可約である。[Skinnerの定理](#thm-bsd20-rank-zero) は既約性を要求するため適用できない。

(iii) 5以外では $v_p(1/5)=0$、また $v_p(5)=0$ なので、[p部分の等式](#def-bsd20-p-part) は $v_p(S)=0$ となる。

Shaは [BSD19の定理](../BSD19/index.md#thm-bsd19-analytic-rank) から有限なので、整数 $S$ は $5^k$（$k\ge0$）としか言えない。

5部分を証明すれば

$$
-1=v_5(S)+1-2=k-1
$$

より $k=0$ が従う。既知の全素数の範囲、数値的予測、残った一つの素数の証明を混同してはならない。
<!-- solution-end -->

## 8. 系列のまとめ

BSD1–8では精密式を構成する周期・高さ・局所成分とGalois作用、BSD9–11ではSelmer群・Sha・L関数の中心、BSD12–19ではHeegner点から階数0・1へ至る論理を組み立てました。本講で素数ごとの精密式と岩澤理論の役割をつなぎました。今後の研究講読では、どの局所条件がどの比較定理を支えているかを確認し、引用定理の適用範囲を一つずつ広げていくことが重要です。

## 参考文献

- [1] C. Skinner, [Multiplicative reduction and the cyclotomic main conjecture for GL2](https://doi.org/10.2140/pjm.2016.283.171), Pacific J. Math. 283 (2016), 171–200, Theorems A–C, §3.3.
- [2] D. Jetchev, C. Skinner, X. Wan, [The Birch and Swinnerton-Dyer formula for elliptic curves of analytic rank one](https://arxiv.org/abs/1512.06894), Cambridge J. Math. 5 (2017), 369–434, §1.2, Theorem 1.2.1, §7.
- [3] LMFDB, [11.a2 (Cremona 11a1)](https://www.lmfdb.org/EllipticCurve/Q/11/a/2), BSD invariants and local data.
