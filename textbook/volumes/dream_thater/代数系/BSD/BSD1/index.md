# BSD1 弱BSD予想と精密BSD予想：中心零点と算術因子

## 1. 有理点を数える代わりに何を測るか

楕円曲線 $E/\mathbb Q$ の有理点群には、有限回の加法で単位元（無限遠点）$O$ に戻る[有限位数点](../../EC/EC5/index.md#def-ec5-rational-torsion)と、無限位数点があります。[Mordell–Weil定理](../../EC/EC6/index.md#thm-ec6-general-mw)によって

$$
E(\mathbb Q)\simeq\mathbb Z^r\oplus T,\qquad
T=E(\mathbb Q)_{\mathrm{tors}}
$$

と書けます。$r$ は代数的rank、$t=\#T$ は有限位数点の個数です。$r=0$ なら有理点は有限個、$r>0$ なら一つの無限位数点の整数倍だけでも無限個あります。

例えば $E:y^2=x^3-x$ では、[EC6の降下法](../../EC/EC6/index.md#thm-ec6-special-weak-mw)と[有限生成性](../../EC/EC6/index.md#thm-ec6-general-mw)を使って EC6 第6節（[有理2位数点を持つ曲線のMordell–Weil定理](../../EC/EC6/index.md#cor-ec6-rational-two-torsion-mw)の適用例）で $E(\mathbb Q)=\{O,(-1,0),(0,0),(1,0)\}$ と決定しました。この場合 $r=0,t=4$ です。

別の測り方が[Hasse–Weil L関数](../../EC/EC10/index.md#def-ec10-hasse-weil-l)です。素数 $p$ での[良い還元](../../EC/EC9/index.md#def-ec9-good-reduction)とは、適切な整モデルを法 $p$ で還元しても非特異であることです。

この場合、有限体 $\mathbb F_p$ 上の点の個数（無限遠点を含む）を $\#E(\mathbb F_p)$ と書きます。

$$
a_p=p+1-\#E(\mathbb F_p).
$$

この値を使うと局所因子は

$$
L_p(E,s)=(1-a_pp^{-s}+p^{1-2s})^{-1}.
$$

この局所因子と悪い素数の因子を掛け合わせます。[Euler積の絶対収束と正則性](../../EC/EC10/index.md#thm-ec10-absolute-convergence)により、複素変数 $s$ の実部が $3/2$ より大きい半平面で $L(E,s)$ が得られます。

[解析接続と関数等式](../../EC/EC10/index.md#thm-ec10-modularity-consequences)によって全平面へ延長された関数を中心 $s=1$ で調べます。中心点は最初のEuler積の収束域の外なので、単に $s=1$ を各因子へ代入して積を計算する方法ではありません。

## 2. 零点の位数とTaylor先頭係数

[解析的rank](../../EC/EC10/index.md#def-ec10-analytic-rank) $m$ は中心での零点の位数です。$L(E,s)$ は[絶対収束域で零点を持たない](../../EC/EC10/index.md#thm-ec10-absolute-convergence)ため、恒等的に零ではありません。

[零点の孤立性と一致の定理](../../../解析系/CA/CA3/index.md#thm-ca3-isolated-zeros-identity)を全平面上の正則関数 $L(E,s)$ に適用すると、有限の零点次数 $m\ge0$ が存在します。

一般の正則関数 $f(s)$ についても、$\operatorname{ord}_{s=1}f$ は中心 $s=1$ でのTaylor展開の最初の非零係数の次数を表します。

$u=s-1$ は中心からのずれ、$f^{(k)}$ は複素変数 $s$ に関する $k$ 階導関数（0階なら関数自身）です。プライム一つ、二つ、三つはそれぞれ1、2、3階の微分を表します。

$s=1+u$ と置けば $ds/du=1$ なので、連鎖律を繰り返すと

$$
\frac{d^k}{du^k}f(1+u)=f^{(k)}(1+u).
$$

となります。

<a id="prop-bsd1-leading-coefficient"></a>

<!-- formal-statement-start -->
> **命題（Taylor先頭係数の取り出し）**
> $f$ は $1$ の近傍で正則で、$1$ での零点の位数を $m\ge0$ とする。$m=0$ は $f(1)\ne0$ の場合とする。このとき

$$
\lim_{s\to1}\frac{f(s)}{(s-1)^m}
=\frac{f^{(m)}(1)}{m!}\ne0.
$$

<!-- formal-statement-end -->

中心での展開を最初に零でない次数から書き始めれば、残る高次項は極限で消えます。

<!-- proof-start -->
### 証明

[正則関数のTaylor展開](../../../解析系/CA/CA3/index.md#thm-ca3-taylor)により、ある半径 $\rho>0$ で

$$
f(1+u)=\sum_{k=m}^{\infty}b_ku^k,\qquad
b_k=\frac{f^{(k)}(1)}{k!},\quad b_m\ne0
$$

です。$0<|u|<\rho$ で $u^m$ を除くと

$$
u^{-m}f(1+u)=b_m+u\sum_{j=0}^{\infty}b_{m+1+j}u^j.
$$

右端の級数は $|u|<\rho$ で正則なので $u=0$ で連続かつ近傍で有界です。よって第二項は零へ収束し、極限は $b_m$ です。
<!-- proof-end -->

例えば $f(1+u)=3u^2+5u^3$ なら $m=2$、$f''(1)=6$、先頭係数は $6/2!=3$ です。

<a id="ref-bsd1-weak"></a>

### 弱BSD予想（階数の主張）

すべての楕円曲線 $E/\mathbb Q$ について

$$
\operatorname{ord}_{s=1}L(E,s)=r
$$

が成立する、という主張です。左辺は有限体の点数から構成した解析関数の零点、右辺は有理点群の自由部分の階数であり、両者の一致は定義からは従いません。Clay Mathematics Instituteの[公式問題記述（Wiles）](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)がこの階数の主張を説明しています。本講では予想を証明済みの入力として使いません。

## 3. 精密式に現れる五つの算術因子

階数の一致が分かったとしても、Taylor先頭係数の数値までは決まりません。自由部分の大きさ、実数上の幾何、各素数での還元、局所と大域の差、有限位数点の五つの情報を組み合わせます。

### 3.1 実周期：全実点を測る

[局所最小整モデル](../../EC/EC9/index.md#def-ec9-minimal-model)の概念を全素数で同時に満たす整数係数Weierstrass方程式を取ります。有理数体上でそのような大域最小モデルが存在する事実はここでは外部入力とします（Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter IV）。方程式を

$$
y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6
$$

とします。曲線上の微分とは、局所座標に沿った微小変位を測る1次微分形式です。方程式の左辺から右辺を引いた関数を $F(x,y)$ とします。$F_x,F_y$ はもう一方の座標を固定した偏導関数です。

曲線に沿って $F(x,y)=0$ を微分すると

$$
F_x\,dx+F_y\,dy=0,\qquad F_y=2y+a_1x+a_3.
$$

この関係により、次の二つの局所表示は両方の分母が非零となる場所で一致します。

$$
\omega=\frac{dx}{F_y}\quad(F_y\ne0),\qquad
\omega=-\frac{dy}{F_x}\quad(F_x\ne0).
$$

有限点では[非特異性の判定](../../EC/EC1/index.md#def-ec1-geometrically-smooth)により少なくとも一方を使えます。この微分は無限遠点でも正則に延長され、曲線上で零を持たず、点の加法による平行移動で不変です。

大域最小モデルから得るこの微分が符号を除いてNéron微分です。これらの一般的事実は引用（Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter IV）とし、詳細はBSD7で扱います。

局所的な実変数 $\tau$ で $\omega=g(\tau)\,d\tau$ と書けば、向きによらない積分の密度は

$$
|\omega|=|g(\tau)|\,|d\tau|.
$$

これを実点全体で積分します。

<a id="def-bsd1-real-period"></a>

<!-- formal-statement-start -->
> **定義（BSDの実周期）**
> $E/\mathbb Q$ を楕円曲線とし、大域最小WeierstrassモデルのNéron微分を $\omega_E$ とする。精密BSD式で用いる実周期は

$$
\Omega_E=\int_{E(\mathbb R)}|\omega_E|
$$

> である。積分領域は実点群全体とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd1-real-period -->
**定義の確認**。 $E:y^2=x^3-x$ を考えます。[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants)の定義に短Weierstrass形の係数を代入すると、判別式は

$$
\Delta=-16(4(-1)^3+27\cdot0^2)=64=2^6.
$$

非零なので[判別式による非特異性判定](../../EC/EC1/index.md#thm-ec1-discriminant-criterion)を満たします。$v_p(\Delta)$ は判別式に含まれる素数 $p$ の指数で、$p=2$ では6、他では0です。各指数は非負で12未満なので、[最小判別式による良い還元判定の後半](../../EC/EC9/index.md#prop-ec9-minimal-criterion)（許容変換では指数が12の整数倍だけ変わる）からこの整数モデルは全素数で最小、すなわち大域最小です。

このモデルでは $a_1=a_3=0$ なので $\omega_E=dx/(2y)$ です。実点が存在する条件は

$$
x(x-1)(x+1)\ge0.
$$

三つの単根 $-1,0,1$ で符号が交替するため、有限実点の $x$ の範囲は $[-1,0]$ と $[1,\infty)$ です。後者には無限遠点も加わります。

各区間の内部で $x$ を局所変数に取り、上下の枝 $y=\pm\sqrt{x^3-x}$ を代入すると、各枝の密度は

$$
\frac{dx}{2\sqrt{x^3-x}}
$$

です（座標の増加向きに積分）。二枝分を足すと係数 $1/2$ が消えるので

$$
\Omega_E=
\int_{-1}^{0}\frac{dx}{\sqrt{x^3-x}}
+\int_{1}^{\infty}\frac{dx}{\sqrt{x^3-x}}.
$$

単根 $a$ の近くでは $x^3-x=(x-a)q_a(x)$ となり、$q_a(a)\ne0$ です。十分近い範囲では $|q_a(x)|\ge c>0$ となるので、被積分関数を次のように評価できます。

$$
\frac{1}{\sqrt{x^3-x}}\le c^{-1/2}|x-a|^{-1/2}.
$$

この上界は端点まで積分できます。無限遠でも $x\ge2$ なら $x^3-x\ge x^3/2$ なので、被積分関数は $\sqrt2 x^{-3/2}$ で抑えられます。

両積分は有限で正です。片方だけでは全実点の周期を測れません。
<!-- definition-example-end -->

### 3.2 レギュレータ：自由部分を測る

[正規高さ](../../EC/EC5/index.md#def-ec5-canonical-height)はEC5で、有理点の $x$ 座標の対数的高さ $h_x$ について

$$
2\widehat h(P)=\lim_{n\to\infty}4^{-n}h_x([2^n]P)
=h_x(P)+O_E(1)
$$

となる規格化でした。$[2^n]P$ は点の $2^n$ 倍、$O_E(1)$ は点 $P$ によらず曲線に依存する定数で絶対値が抑えられる誤差です。

BSD式ではこの2倍の高さ

$$
H(P)=2\widehat h(P)
$$

を使います。一般の $E/\mathbb Q$ も[短Weierstrass形](../../EC/EC1/index.md#thm-ec1-short-form)を取り、分母をスケーリングで払ってEC5の整数係数の設定に移せます。

[許容変換](../../EC/EC1/index.md#prop-ec1-admissible-change)では $x$ 座標は非零の有理数倍と有理数の加算で変わります。固定した有理数係数のこの変換とその逆変換は分子・分母の最大値を高々定数倍にするため、対数的高さの差は有界で、$4^{-n}$ 倍した極限では消えます。

自由部分 $E(\mathbb Q)/T$ は $\mathbb Z^r$ と同型なので、整数基底 $P_1,\ldots,P_r$ とは各元が一意的に整数係数の和 $\sum_{i=1}^r n_iP_i$ として表せる基底です。商の基底から有理点の代表を選びます。

高さ $H$ は二次形式として振る舞い、二つの点 $P,Q$ を足した高さから交差項を取り出す偏極によって対称なペアリング $B(P,Q)$（次の定義の式）が得られます。各引数について加法的で整数倍を外に出せるため、自由部分の整数基底を用いて実係数に拡張すると[実双線形形式](../../../基礎科目/LA/LA3E/index.md#def-la3e-bilinear-form)になります。

さらに自由部分を実係数で拡張した空間で、非零のベクトル $v$ に対し $B(v,v)>0$ となる（正定値である）こと、有限位数点を加えても値が変わらないことは正規高さ理論の引用結果です（Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., VIII.9）。BSD2でこの性質と基底不変性の理由を詳しく学びます。

このため代表の選び方に依存せずペアリングを計算できます。

<a id="def-bsd1-regulator"></a>

<!-- formal-statement-start -->
> **定義（BSDのレギュレータ）**
> $E/\mathbb Q$ の有限位数部分群を $T=E(\mathbb Q)_{\mathrm{tors}}$ とし、自由部分 $E(\mathbb Q)/T$ の整数基底を $P_1,\ldots,P_r$ とし、各点を有理点で代表させる。$H=2\widehat h$ として高さのペアリングを

$$
B(P,Q)=\frac{H(P+Q)-H(P)-H(Q)}2
$$

> とする。レギュレータは高さ行列の行列式

$$
R_E=\det(B(P_i,P_j))_{1\le i,j\le r}
$$

> であり、$r=0$ の場合は空行列式 $R_E=1$ とする。
<!-- formal-statement-end -->

高さ行列 $A=(B(P_i,P_j))_{1\le i,j\le r}$ の行番号 $i$ と列番号 $j$ は基底の添字です。[双線形形式の行列表示](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix)のように、自由部分を実係数で拡張した空間で $v=\sum_i x_iP_i$、$w=\sum_j y_jP_j$ とすると

$$
B(v,w)=\sum_{i=1}^r\sum_{j=1}^r x_i y_j B(P_i,P_j)=x^{\mathsf T}Ay.
$$

ここで $x,y$ は基底座標を並べた列ベクトル、上付きの $\mathsf T$ は転置です。正定値性は、すべての非零実座標について次の不等式が成立することと同値です。

$$
x^{\mathsf T}Ax>0.
$$

このとき行列の核に非零のベクトルがあれば、左辺が零となって矛盾します。

$r>0$ では対称正定値行列 $A$ の行列式も正です。実際、$0\le\lambda\le1$ に対して

$$
A_\lambda=(1-\lambda)I_r+\lambda A
$$

と置くと、非零の実座標について

$$
x^{\mathsf T}A_\lambda x
=(1-\lambda)x^{\mathsf T}x+\lambda x^{\mathsf T}Ax>0.
$$

従ってこの行列も正定値で核は零です。[行列式による可逆性判定](../../../基礎科目/LA/LA3C/index.md#thm-la3c-det-invertible)により行列式は零になりません。

行列式は成分の多項式なので連続であり、$\det A_0=1$ から符号が途中で変わることはありません。従って $\det A=\det A_1>0$ です。基底不変性については高さ理論の引用結果を用い、詳しい証明はBSD2で扱います。

<!-- definition-example-start: def-bsd1-regulator -->
**定義の確認**。 $y^2=x^3-x$ は第1節のとおり自由部分が零なので基底は空集合、$R_E=1$ です。

階数1で生成元 $P$ の高さが $\widehat h(P)=h>0$ であれば、[正規高さの倍加則](../../EC/EC5/index.md#thm-ec5-canonical-height)より $H(2P)=4H(P)$ なので

$$
B(P,P)=\frac{4H(P)-2H(P)}2=H(P)=2h.
$$

行列は $1\times1$ の $(2h)$ です。任意の非零実座標 $x$ に対する値 $2hx^2$ は正で、整数基底の変更 $P\mapsto-P$ でも変わりません。従って $R_E=2h>0$ です。この数値の計算は基底と高さ $h$ を既知とした条件付きの確認です。
<!-- definition-example-end -->

EC5の高さそのものを同じ偏極式に入れると行列の各要素が半分になります。[行列式の交代多重線形性](../../../基礎科目/LA/LA3B/index.md#thm-la3b-det-alternating-multilinear)により、各列から $1/2$ を取り出せるので、階数 $r$ では行列式が $2^{-r}$ 倍になります。規約を混ぜてはいけません。[LMFDBの高さ規約](https://www.lmfdb.org/knowledge/show/ec.canonical_height)と[SageMathの点の高さの説明](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_point.html)も参照してください。

### 3.3 Tamagawa数：悪い還元で失う情報

素数 $p$ に対し $\mathbb Q_p$ は $p$ 進完備化、$\mathbb F_p$ は剰余体です。

[局所最小整モデル](../../EC/EC9/index.md#def-ec9-minimal-model)の射影座標を、すべて $p$ 進整数で少なくとも一つが単元となるように同じ非零定数でスケーリングして法 $p$ で還元します。悪い還元では還元曲線に特異点があり、そこへ移る点があり得ます。

非特異点へ還元される部分群を $E_0(\mathbb Q_p)$ とします。指数 $[G:H]$ は部分群 $H$ の剰余類の個数で、ここでは還元後に非特異となる点で割った商群の元の個数です。

この部分群性と有限指数性は局所モデル理論の事実です（Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., VII.2, VII.6）。BSD4–5でモデルと成分の構造を学び直します。

<a id="def-bsd1-tamagawa"></a>

<!-- formal-statement-start -->
> **定義（局所Tamagawa数）**
> 楕円曲線 $E/\mathbb Q$ と素数 $p$ に対し、局所最小整モデルの非特異点に還元される部分群を $E_0(\mathbb Q_p)$ とする。

$$
c_p=[E(\mathbb Q_p):E_0(\mathbb Q_p)]
$$

> を局所Tamagawa数とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-bsd1-tamagawa -->
**定義の確認**。 $y^2=x^3-x$ は $p=3$ で判別式 $64$ が単元なので[良い還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion)により還元曲線の全点が非特異です。

したがって $E_0(\mathbb Q_3)=E(\mathbb Q_3)$、商は一元で $c_3=1$。同じ理由で奇素数ではすべて1です。$p=2$ の指数はこの判定だけからは求まりません。
<!-- definition-example-end -->

良い還元の素数で常に $c_p=1$ となり、悪い還元の素数は整数判別式の素因数に限られるので、積 $\prod_p c_p$ は有限個の1以外の因子の積です。導手の指数とも有限体上の点数とも異なる量です。

### 3.4 Tate–Shafarevich群：局所から大域への障害

[IWA18のTate–Shafarevich群](../../IWA/IWA18/index.md#def-iwa18-elliptic-selmer) $\operatorname{Sha}(E/\mathbb Q)$ は、すべての完備化 $\mathbb Q_v$（実数も含む）への制限で零となる $E$ の大域1次Galoisコホモロジー類の群です。

局所では零でも大域で零とは限らないことを記録します。群が有限ならその位数を $S_E$ とします。零群の位数は0ではなく1です。

[有限係数Selmer群](../../IWA/IWA18/index.md#def-iwa18-elliptic-selmer)は、有限係数のコホモロジー類のうち、各完備化への制限が[楕円曲線のKummer写像](../../IWA/IWA18/index.md#def-iwa18-kummer)の局所的な像に入るものからなる群です。

加法群 $G$ に対し、次の二つを区別します。

$$
G[2]=\{a\in G:2a=0\},\qquad
2G=\{2a:a\in G\}.
$$

前者は2倍で零になる元の部分群、後者は2倍写像の像です。従って $G[2]$ と $G/2G$ は定義が異なります。

[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact)を数体 $F=\mathbb Q$、素数 $p=2$、指数 $m=1$、従って $n=2$ に適用すると

$$
0\to E(\mathbb Q)/2E(\mathbb Q)
\to\operatorname{Sel}_2(E/\mathbb Q)
\to\operatorname{Sha}(E/\mathbb Q)[2]\to0.
$$

ここで[完全列の定義](../../../基礎論系/CATB/CATB1-05/index.md#def-catb1-05-exact)によれば、各中間群で直前の写像の像が直後の写像の核に一致します。[短完全列の特徴づけ](../../../基礎論系/CATB/CATB1-05/index.md#thm-catb1-05-short-exact-test)により、中央から右への写像は全射で、その核は左の商群と同型です。例えば左の商群が4元でSelmer群が8元なら、全射の各ファイバーは核の剰余類なので4元ずつあります。したがって $\#\operatorname{Sha}[2]=8/4=2$ です。ただしこれは完全列の数え上げを説明する条件付きの例であり、特定曲線でこの数値が実現するとは主張しません。有限係数の情報は群全体の有限性や位数を決めません。BSD9–10で計算と有限性の区別を掘り下げます。

### 3.5 有理有限位数点

[有理torsion部分群](../../EC/EC5/index.md#def-ec5-rational-torsion)の位数 $t$ は精密式の分母に二乗で現れます。第1節の曲線なら $t=4$ なので $t^2=16$ です。自由部分のrankとこの有限群の位数は別々に扱います。

<a id="ref-bsd1-refined"></a>

## 4. 精密BSD予想と読み方

精密BSD予想は、階数の一致に加え、$\operatorname{Sha}(E/\mathbb Q)$ の有限性と、次の等式を主張します。

$$
\lim_{s\to1}\frac{L(E,s)}{(s-1)^r}
=\frac{\Omega_E R_E\,\#\operatorname{Sha}(E/\mathbb Q)
\prod_p c_p}{t^2}.
$$

右辺では実周期とレギュレータは正、Shaの位数（有限性を仮定）と局所指数と有限位数部分群の位数は正整数です。この極限式から弱BSDの階数一致も従うことを、この節の後半で示します。

左辺は[完成L関数](../../EC/EC10/index.md#thm-ec10-modularity-consequences)（ガンマ因子や導手の因子を掛けた関数）ではなく $L(E,s)$ 自身です。$L^{(r)}(E,1)$ は曲線を固定して複素変数 $s$ について $r$ 回微分し、中心で評価した値です。

以後 $L(1+u)$、$L''(1)$ などは同じ曲線を省略した記法とします。[Taylor先頭係数の取り出し](#prop-bsd1-leading-coefficient)によって階数の一致を仮定すれば、左辺は

$$
\frac{L^{(r)}(E,1)}{r!}.
$$

となります。

階数0、1、2の場合の対応を並べます。

$$
\begin{array}{c|c|c}
r & \text{先頭係数} & \text{算術側}\\ \hline
0 & L(E,1) & \Omega_E S_E\prod_p c_p/t^2\\
1 & L'(E,1) & \Omega_E R_E S_E\prod_p c_p/t^2\\
2 & L''(E,1)/2 & \Omega_E R_E S_E\prod_p c_p/t^2
\end{array}
$$

階数0では $R_E=1$ を用い、階数2では $2!=2$ で割ります。ここでの等式はすべて精密予想の主張であり、階数が0または1というだけで全因子を含む精密式が自動的に証明されるわけではありません。解析的階数0・1の場合の階数一致とSha有限性はBSD19で、精密式の既知の範囲はBSD20で扱います。

<a id="prop-bsd1-nonzero-limit"></a>

<!-- formal-statement-start -->
> **命題（非零の規格化極限と零点次数）**
> $f$ は $1$ の近傍で正則で恒等的には零でないとする。整数 $r\ge0$ に対して $f(s)/(s-1)^r$ が $s\to1$ で有限の非零極限を持つなら、$f$ の $1$ での零点の位数は $r$ である。
<!-- formal-statement-end -->

有限の非零極限は次数がちょうど一致する場合だけです。

<!-- proof-start -->
### 証明

零点の位数を $m$ とする。[Taylor先頭係数の取り出し](#prop-bsd1-leading-coefficient)の展開を使うと、$u=s-1$ に対して

$$
\frac{f(1+u)}{u^r}=u^{m-r}(b_m+u g(u))
$$

と書け、$g$ は $u=0$ の近傍で正則、$b_m\ne0$ です。$m>r$ なら極限は零です。$m<r$ なら $ug(u)\to0$ なので、十分小さい非零の $u$ に対して $|ug(u)|\le|b_m|/2$ が成立します。[逆三角不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-reverse-triangle-inequality)により

$$
|b_m+ug(u)|\ge |b_m|-|ug(u)|\ge |b_m|/2.
$$

よって

$$
\left|\frac{f(1+u)}{u^r}\right|
\ge \frac{|b_m|}{2|u|^{r-m}}\longrightarrow\infty.
$$

この場合は有限極限を持ちません。有限かつ非零という仮定から残るのは $m=r$ だけです。
<!-- proof-end -->

したがって精密式を有限の正の右辺との等式として証明できれば、階数の予想も同時に従います。逆方向では零点次数だけから係数の値は分からず、例えば $u^2$ と $3u^2$ は同じ次数を持ちます。

## 5. 演習：各因子と次数を混同しない

### A1. 先頭係数と微分

$f(1+u)=7u^3-2u^4$ の零点次数と先頭係数、$f'''(1)$ を求めよ。

- Level: A
- ID: BSD1-A1

<!-- solution-start -->
### 詳細解答

定数、一次、二次の係数は0、三次係数は7なので次数は3です。[Taylor先頭係数の取り出し](#prop-bsd1-leading-coefficient)から

$$
\lim_{u\to0}u^{-3}f(1+u)=\lim_{u\to0}(7-2u)=7,
\qquad f'''(1)=3!\cdot7=42.
$$
<!-- solution-end -->

### A2. 有理点群と空行列式

$E(\mathbb Q)\simeq(\mathbb Z/2\mathbb Z)^2$ と分かっている曲線について $r,t,R_E,t^2$ を求めよ。

- Level: A
- ID: BSD1-A2

<!-- solution-start -->
### 詳細解答

群全体が有限で、自由部分は零なので $r=0$。二つの2元群の直積は4元だから $t=4$。[BSDのレギュレータ](#def-bsd1-regulator)の行列は $0\times0$ で $R_E=1$ です。分母は $t^2=16$ となります。
<!-- solution-end -->

### A3. 良い還元の素数

$E:y^2=x^3-x$ の $p=5$ における $c_5$ を求めよ。判別式は64とする。

- Level: A
- ID: BSD1-A3

<!-- solution-start -->
### 詳細解答

$64\equiv4\pmod5$ なので[良い還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion)を適用できます。全ての還元点は非特異なので $E_0(\mathbb Q_5)=E(\mathbb Q_5)$。[局所Tamagawa数](#def-bsd1-tamagawa)はこの部分群の指数、すなわち1です。
<!-- solution-end -->

### A4. 高さの規格化

階数1の自由部分の基底 $P$ についてEC5の正規高さが $3/20$ と与えられたとする。BSDレギュレータを求めよ。

- Level: A
- ID: BSD1-A4

<!-- solution-start -->
### 詳細解答

$H(P)=2\widehat h(P)=3/10$。[正規高さの倍加則](../../EC/EC5/index.md#thm-ec5-canonical-height)から $H(2P)=4(3/10)=6/5$。よって[BSDのレギュレータ](#def-bsd1-regulator)の唯一の行列要素は

$$
\frac{6/5-3/10-3/10}{2}=\frac{3}{10}.
$$

従って $R_E=3/10$。ここでは基底と高さを与えられたものとして扱っています。
<!-- solution-end -->

### B1. 実周期と二つの枝

$E:y^2=x^3-x$ の $x\ge1$ の部分に無限遠点を加えた成分で、$|\omega_E|$ の積分が有限であることを示せ。

- Level: B
- ID: BSD1-B1

<!-- solution-start -->
### 詳細解答

第3.1節で確かめた大域最小モデルを用い、[実周期の定義](#def-bsd1-real-period)で $\omega_E=dx/(2y)$。$x>1$ で $y=\pm\sqrt{x(x-1)(x+1)}$ の二枝があるので合計は

$$
I=\int_1^\infty\frac{dx}{\sqrt{x(x-1)(x+1)}}.
$$

$1<x\le2$ では $x(x+1)\ge2$ なので

$$
\int_1^2\frac{dx}{\sqrt{x(x-1)(x+1)}}
\le\int_1^2\frac{dx}{\sqrt{2(x-1)}}
=\left[\sqrt{2(x-1)}\right]_1^2=\sqrt2.
$$

左端は広義積分として評価しています。$x\ge2$ では $x-1\ge x/2$、$x+1\ge x$ なので被積分関数は $\sqrt2 x^{-3/2}$ 以下です。この上界の積分は

$$
\int_2^\infty\sqrt2 x^{-3/2}\,dx
=2\sqrt2/\sqrt2=2.
$$

ゆえに $0<I\le\sqrt2+2<\infty$。この値はもう一つの成分の寄与を含まず、全実周期とは異なります。
<!-- solution-end -->

### B2. Selmer完全列の数え上げ

$E(\mathbb Q)\simeq\mathbb Z^2\oplus\mathbb Z/4\mathbb Z$ と $\#\operatorname{Sel}_2(E/\mathbb Q)=32$ が与えられたとする。$\#\operatorname{Sha}[2]$ を求め、Sha全体の位数が決まるか答えよ。

- Level: B
- ID: BSD1-B2

<!-- solution-start -->
### 詳細解答

自由部分の2倍商は $(\mathbb Z/2\mathbb Z)^2$。有限部分の2倍像は $\{0,2\}$ なのでその商は2元です。従って $\#(E(\mathbb Q)/2E(\mathbb Q))=4\cdot2=8$。

[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact)を $p=2,m=1$ に適用すると、右への全射 $\pi$ の核がこの8元の群です。

任意の像 $a$ の一つの逆像を $b$ とすれば

$$
\pi(x)=a
\iff \pi(x-b)=0
\iff x\in b+\ker\pi.
$$

逆像全体は核の剰余類なので8元です。よって

$$
\#\operatorname{Sha}[2]=\frac{32}{8}=4.
$$

これは2で消える元の個数だけであり、高い2べき位数の元や奇素数成分を数えていないため、全体の位数・有限性はこれだけで決まりません。
<!-- solution-end -->

### B3. 階数2の高さ規約

階数2の自由部分の基底について、EC5の高さ $\widehat h$ を偏極した行列が

$$
M=\begin{pmatrix}3&1\\1&2\end{pmatrix}
$$

であるとする。BSD規約の行列とレギュレータを求めよ。正定値性も確認せよ。

- Level: B
- ID: BSD1-B3

<!-- solution-start -->
### 詳細解答

[BSDのレギュレータ](#def-bsd1-regulator)の偏極式に $H=2\widehat h$ を代入すると、基底の各組 $(P_i,P_j)$ について

$$
B(P_i,P_j)=2\frac{\widehat h(P_i+P_j)-\widehat h(P_i)-\widehat h(P_j)}2=2M_{ij}.
$$

したがってBSD規約では

$$
2M=\begin{pmatrix}6&2\\2&4\end{pmatrix}.
$$

ここで $x,y$ は楕円曲線の座標ではなく、自由部分の基底に関する実係数です。[高さ行列の定義](#def-bsd1-regulator)の後で導いた座標表示を、$v=w=xP_1+yP_2$ に適用します。正定値性を調べるには、任意の実数 $x,y$ に対する次の値を調べます。

$$
B(v,v)=(x\ \ y)\begin{pmatrix}6&2\\2&4\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}
=6x^2+4xy+4y^2.
$$

$$
6x^2+4xy+4y^2=6(x+y/3)^2+\frac{10}{3}y^2.
$$

$(x,y)\ne(0,0)$ では正なので正定値です。[BSDのレギュレータ](#def-bsd1-regulator)は $6\cdot4-2^2=20$。元の行列式 $3\cdot2-1=5$ の4倍となり、$2^r=4$ の変換を確認できます。
<!-- solution-end -->

### C1. 精密式の整合性を検査する

ある楕円曲線に対する仮想の入力データを $r=2,\Omega_E=3,R_E=5/2,t=3,\prod_p c_p=6$ とし、解析側で $L(1+u)=20u^2+O(u^3)$ が得られたとする。弱BSDの階数条件を確認し、精密BSDが成立すると仮定したときのShaの位数を求めよ。二階導関数をそのまま代入した場合の違いも示せ。

- Level: C
- ID: BSD1-C1

<!-- solution-start -->
### 詳細解答

ここで $O(u^3)$ は $u=0$ の近傍で絶対値が $C|u|^3$ 以下となる誤差項です。$u=s-1$ なので $u\to0$ が中心への極限に対応します。

正則な $L(E,s)$ のTaylor展開の最初の非零項の次数は2なので解析的rankは2。与えられた代数的rankも2であり、[弱BSD予想](#ref-bsd1-weak)の階数条件には合っています。

[Taylor先頭係数の取り出し](#prop-bsd1-leading-coefficient)によって中心での規格化極限は20で、$L''(1)=40$ です。$S=\#\operatorname{Sha}$ と置き、[精密BSD予想](#ref-bsd1-refined)の成立を仮定すると

$$
20=\frac{3\cdot(5/2)\cdot S\cdot6}{3^2}
=\frac{45S}{9}=5S.
$$

したがって $S=4$ です。誤って $L''(1)=40$ を使うと $40=5S$ から $S=8$ となり、階乗を落とした結果は正しい値の2倍です。これは仮想データについての条件付き推論です。実際の曲線で精密予想やSha有限性を証明したことにはなりません。
<!-- solution-end -->

## 6. 次章への接続

精密BSDの式を読むことができるようになりました。次は自由部分を測る高さ行列について、二次性、偏極、整数基底を変えても行列式が不変である理由を順に証明します。実周期の規格化、悪い還元での指数、局所条件の障害はそれぞれBSD4–10へ進んでから計算します。

## 参考文献

- Andrew Wiles, [The Birch and Swinnerton-Dyer Conjecture](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/), CMI公式問題記述。
- Joseph H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Chapters VII–VIII（局所還元と高さ）。
- Joseph H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter IV（Néronモデル）。
- [LMFDB: Canonical height](https://www.lmfdb.org/knowledge/show/ec.canonical_height), [Regulator](https://www.lmfdb.org/knowledge/show/ec.q.regulator)（高さの規格化）。
