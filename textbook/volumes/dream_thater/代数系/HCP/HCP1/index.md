# HCP1 有理Hodge類・Tate twist・Hodge予想の同値定式化

Hodge理論では、複素係数コホモロジーを正則方向と反正則方向の次数で分解した。一方、交叉理論では代数方程式で切り出した部分多様体をコホモロジー類に変換した。二つの理論を結ぶ問いは、**どの有理コホモロジー類が代数的サイクルから来るか**である。

直接前提：[HOD1-15](../../../幾何系/HOD/HOD1-15/index.md)、[CYC10](../../CYC/CYC10/index.md)、[KAH1-14](../../../幾何系/KAH/KAH1-14/index.md)。

以下、$X$ は滑らかな連結複素射影多様体、$n=\dim_{\mathbb C}X$、$p$ は $0\le p\le n$ の整数とする。

$\mathbb P^N$ は複素射影空間を表す。$H^k(X;R)$ は解析化した空間の特異コホモロジー（係数 $R$）とする。

$n\ge1$ なら射影空間のFubini–Study形式を制限すると[射影的複素多様体のKähler形式](../../../幾何系/KAH/KAH1-14/index.md#prop-kah1-14-projective-restriction)が得られ、$X$ はコンパクトKähler多様体である。

$n=0$ では連結性から $X$ は一点であり、零次元のKähler条件を満たす。

## 1. 有理性と複素型の二つの条件

[純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-pure-hodge)の定義は有限次元の有理ベクトル空間と、その複素化の直和分解を組み合わせたものだった。[Kähler多様体の純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#thm-hod1-15-kahler-pure-hodge)を $k=2p$ に適用すると

$$
H^{2p}(X;\mathbb C)=\bigoplus_{a+b=2p}H^{a,b}(X),\qquad \overline{H^{a,b}}=H^{b,a}.
$$

[有理コホモロジーの複素化](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-rational-complexification)により、係数の拡大で $H^{2p}(X;\mathbb Q)$ を左辺に埋め込む。

有理元 $v$ は $v\otimes1$ に対応するので、複素共役は $\bar v=v$ となる。

ここで $H^{a,b}$ は $(a,b)$ 型の調和代表を持つコホモロジー類の部分空間である。

一方、整数係数群のtorsion（ある非零整数倍で零になる元）は有理化で消えるので、整数係数群そのものを複素係数群の部分群とはみなさない。

[有理Hodge類](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-hodge-class)の全体を以下の記号で表す。

$$
\operatorname{Hdg}^p(X)=H^{2p}(X;\mathbb Q)\cap H^{p,p}(X).
$$

これは有理ベクトル空間である。$H^{p,p}$ は複素ベクトル空間だが、有理元だけを選び出しているので、一般にその複素次元 $h^{p,p}$ と $\dim_{\mathbb Q}\operatorname{Hdg}^p(X)$ は一致するとは限らない。

型別の全成分を求めなくても、有理性と第一添字の下限だけで判定できる。[Hodgeフィルトレーション](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration)の $F^j$ は、次数 $2p$ を固定して第一添字 $a\ge j$ の成分を集めた複素部分空間である。

<a id="prop-hcp1-filtration-test"></a>

<!-- formal-statement-start -->
> **命題（有理Hodge類のフィルトレーション判定）**
> 滑らかな連結複素射影多様体 $X$ と整数 $0\le p\le\dim_{\mathbb C}X$ を取る。次数 $2p$ のHodgeフィルトレーションを $F^j$ とすると、
>
$$
\operatorname{Hdg}^p(X)=H^{2p}(X;\mathbb Q)\cap F^p.
$$
<!-- formal-statement-end -->

見取り図：第一添字が $p$ 以上という片側の条件に、共役不変性を加えて第二添字にも同じ制約を課す。

<!-- proof-start -->
### 証明

[Hodgeフィルトレーション](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration)の定義から $F^p=\bigoplus_{a\ge p}H^{a,2p-a}$ であり、$H^{p,p}\subset F^p$ だから左辺は右辺に含まれる。逆に右辺の元 $v$ は有理なので $\bar v=v$ である。$v\in F^p$ を共役にすると

$$
v\in\overline{F^p}=\bigoplus_{b\ge p}H^{2p-b,b}.
$$

直和分解の一意性から $v\in F^p\cap\overline{F^p}$ の各非零成分の添字は $a\ge p$、$b\ge p$、$a+b=2p$ を満たす。

$a+b$ が $2p$ なので $a=b=p$ に限られる。従って $v\in H^{p,p}$ である。
<!-- proof-end -->

有理性を外すと判定は変わる。たとえば $p=1$ のとき $(2,0)$ 成分は $F^1$ に入るが $H^{1,1}$ には入らない。共役で固定されることが片側条件を両側条件に変えたのである。

## 2. Tate twist：重さをずらして型を比較する

余次元 $p$ のサイクル類は[CYC10のサイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)によって次数 $2p$ に入る。

すべての $p$ で同じ型 $(0,0)$ を探す形にすると、Hodge構造を保つ有理線形写像として統一的に扱える。そのために型の添字を一緒にずらす操作をTate twistという。

[純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-pure-hodge)の有理空間 $V$ の複素化を $V_{\mathbb C}=V\otimes_{\mathbb Q}\mathbb C$、元の型別成分を $V^{a,b}$ と書く。重さ $k$ とは非零型の添字和 $a+b=k$ のことである。

<a id="def-hcp1-tate-twist"></a>

<!-- formal-statement-start -->
> **定義（有理Hodge構造のTate twist）**
> 重さ $k$ の有理純Hodge構造 $V$ と整数 $m$ に対し、有理ベクトル空間をそのままにして、複素化上の型を
>
$$
V(m)^{a,b}=V^{a+m,b+m},\qquad a+b=k-2m
$$
>
> と置いたものを $V(m)$ とする。特に $\mathbb Q(m)$ は有理直線で、複素化の唯一の非零成分が型 $(-m,-m)$ のものとする。
<!-- formal-statement-end -->

ここではTate twistの符号を重さが $2m$ 減る規約に固定する。文献によって符号を逆に採る場合がある。例えば $\mathbb Q(-1)$ は重さ2、型 $(1,1)$ の直線である。有理直線の基底を1とした抽象的な模型を用いる。比較同型の別の規格化では $\mathbb Q(m)$ を $(2\pi i)^m\mathbb Q$ と表すが、本講では有理基底の選択と型の移動を分離する。

<!-- definition-example-start: def-hcp1-tate-twist -->
**定義の確認**。[射影直線のHodge型](../../../幾何系/HOD/HOD1-09/index.md#prop-hod1-09-projective-line)より $V=H^2(\mathbb P^1;\mathbb Q)$ の複素化は型 $(1,1)$ の1次元空間である。

点のサイクル類を $h$ とすると、[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)により $\int_{\mathbb P^1}h=1$ で非零なので $V=\mathbb Qh$、$V_{\mathbb C}=\mathbb Ch$ である。$m=1$ のとき

$$
V(1)^{0,0}=V^{1,1}=\mathbb Ch,\qquad
V(1)^{a,b}=0\quad ((a,b)\ne(0,0)).
$$

唯一の非零成分で複素化全体を張るため直和条件を満たす。$h$ は有理元なので $\overline{\lambda h}=\bar\lambda h$（$\lambda\in\mathbb C$）となり、共役条件も満たす。重さは $2-2=0$、有理ベクトル空間の次元は1のままである。
<!-- definition-example-end -->

一般にも添字の平行移動は全成分の直和を保ち、共役は

$$
\overline{V(m)^{a,b}}=\overline{V^{a+m,b+m}}
=V^{b+m,a+m}=V(m)^{b,a}
$$

となるので、重さ $k-2m$ の純Hodge構造を与える。元の[Hodgeフィルトレーション](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration)との関係は

$$
F^j(V(m))=\bigoplus_{a\ge j}V^{a+m,k-m-a}.
$$

添字 $r=a+m$ と置けば $a\ge j$ は $r\ge j+m$ と同値で、第二添字は $k-m-a=k-r$ となる。従って

$$
F^j(V(m))=\bigoplus_{r\ge j+m}V^{r,k-r}=F^{j+m}(V).
$$

従って $H^{2p}(X;\mathbb Q)(p)$ の型 $(0,0)$ の有理元は、元の $\operatorname{Hdg}^p(X)$ と同じ有理元である。

有理線形写像の中で型を保つものだけを選びたい。これを純Hodge構造の射という。$f_{\mathbb C}=f\otimes\mathrm{id}_{\mathbb C}$ は複素線形拡張、すなわち $v\otimes\lambda$ を $f(v)\otimes\lambda$ に送る写像である。

次の記号 $\operatorname{Hom}_{\mathrm{HS}}$ はそのような射の全体を表す。加法と有理スカラー倍で型保存条件が維持されるので有理ベクトル空間になる。

<a id="def-hcp1-hodge-morphism"></a>

<!-- formal-statement-start -->
> **定義（有理純Hodge構造の射）**
> 同じ重さの有理純Hodge構造 $V,W$ の間の有理線形写像 $f:V\to W$ で、その複素線形拡張が
>
$$
f_{\mathbb C}(V^{a,b})\subseteq W^{a,b}
$$
>
> をすべての型について満たすものを射とする。その全体を $\operatorname{Hom}_{\mathrm{HS}}(V,W)$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-hcp1-hodge-morphism -->
**定義の確認**。$V=\mathbb Q(0)$、$W=H^2(\mathbb P^1;\mathbb Q)(1)$ として、点の双対類を $h$ とする。[有理Hodge構造のTate twist](#def-hcp1-tate-twist)より両者の重さは0である。

$f(t)=2th$（$t\in\mathbb Q$）は有理線形で、その複素線形拡張は

$$
f_{\mathbb C}(\lambda\cdot1)=2\lambda h\in W^{0,0}
\qquad(\lambda\in\mathbb C).
$$

唯一の非零成分 $V^{0,0}=\mathbb C\cdot1$ が $W^{0,0}=\mathbb Ch$ に写る。他の型は始域が零なので、全ての型について条件を確認できた。
<!-- definition-example-end -->

<a id="prop-hcp1-hom"></a>

<!-- formal-statement-start -->
> **命題（Tate twistによる有理Hodge類の表示）**
> 滑らかな連結複素射影多様体 $X$ と整数 $0\le p\le\dim_{\mathbb C}X$ に対して、1での評価は有理線形同型
>
$$
\operatorname{Hom}_{\mathrm{HS}}(\mathbb Q(0),H^{2p}(X;\mathbb Q)(p))
\xrightarrow{\ \sim\ }\operatorname{Hdg}^p(X)
$$
>
> を与える。
<!-- formal-statement-end -->

見取り図：有理直線からの写像は1の像だけで決まり、型保存がその像の型を決める。

<!-- proof-start -->
### 証明

$f$ は有理線形なので $f(t)=tf(1)$。従って1での評価は単射である。

[有理純Hodge構造の射](#def-hcp1-hodge-morphism)より $f(1)$ はtwist後に $(0,0)$ 型であり、[有理Hodge構造のTate twist](#def-hcp1-tate-twist)よりtwist前は $(p,p)$ 型である。有理性も満たすので評価の像は $\operatorname{Hdg}^p(X)$ に入る。

逆に $v\in\operatorname{Hdg}^p(X)$ に対して $f_v(t)=tv$ と置くと有理線形であり、複素化しても $(0,0)$ 成分を $(0,0)$ に写す。他の型の始域は零だから全条件を満たす。$f_v(1)=v$ により全射である。評価と逆写像は加法と有理スカラー倍を保つ。
<!-- proof-end -->

## 3. 代数的サイクルがHodge類を与える理由

[代数的サイクル](../../CYC/CYC1/index.md#def-cyc1-cycle)の生成元となる整閉部分多様体とは、整（既約かつ被約）な閉部分多様体のことであり、正規性を要求しない。

複素余次元 $p$ の整閉部分多様体 $Z$ を、サイクルとしては $[Z]$ と書く。

[有理同値とChow群](../../CYC/CYC1/index.md#def-cyc1-rational-equivalence)により、余次元 $p$ のサイクルを有理同値で割った群が $CH^p(X)$ である。

[CYC10のサイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)は $[Z]$ を実余次元 $2p$ のPoincaré双対類に移す。

整数係数の写像を有理係数に拡張し、$CH^p(X)_{\mathbb Q}=CH^p(X)\otimes_{\mathbb Z}\mathbb Q$ と書く。拡張した写像を $\operatorname{cl}_{\mathbb Q}$ とする。

以下、サイクルとそのChow類は文脈に応じて同じ $[Z]$ で表す。

滑らかな $Z$ では正則座標によって、$Z$ に制限した微分形式の正則・反正則方向は各々高々 $n-p$ 個である。これが型を制限する。特異な $Z$ にも対応するため、以下で特異点解消の存在だけを外部入力とする。

標数0の特異点解消定理（Hironaka）：整な複素射影多様体 $Z$ に対し、滑らかな整複素射影多様体 $\widetilde Z$ と固有双有理射 $\pi:\widetilde Z\to Z$ が存在する。ここで双有理とは稠密開部分で同型となることをいい、解消の構成そのものは扱わない。出典：[Arapura, Introduction to the Hodge Theory of Algebraic Varieties, §5](https://www.math.purdue.edu/~arapura/preprints/hodgeintro.pdf) の特異サイクルの扱い（射影的な解消を用いる）。

<a id="thm-hcp1-cycle-type"></a>

<!-- formal-statement-start -->
> **定理（代数的サイクル類のHodge型）**
> $X$ を滑らかな連結複素射影多様体、$p$ を $0\le p\le\dim_{\mathbb C}X$ の整数とする。有理係数に拡張したサイクル類写像は
>
$$
\operatorname{cl}_{\mathbb Q}:CH^p(X)_{\mathbb Q}\longrightarrow\operatorname{Hdg}^p(X)
$$
>
> を誘導する。すなわち各余次元 $p$ の代数的サイクルの類は有理かつ型 $(p,p)$ である。
<!-- formal-statement-end -->

### 証明の見取り図

双対類の値は、補次数の形式を部分多様体に引き戻して積分することで測れる。特異点があれば滑らかな解消上に引き戻す。補次数の型が $(n-p,n-p)$ 以外なら積分は零となり、双対類の非対角型の成分も零でなければならない。

<!-- proof-start -->
### 証明

まず整な $Z\subset X$ を一つ取る。$d=n-p$ とし、上記の解消 $\pi$ と包含 $j:Z\hookrightarrow X$ の合成を $f=j\circ\pi$ とする。$\widetilde Z$ の複素次元は $d$ である。

$Z$ が滑らかなら $\pi=\mathrm{id}$ としてよい。

固有双有理射は関数体の拡大次数が1なので、[固有射のサイクルの押し出し](../../CYC/CYC3/index.md#def-cyc3-push)から $\pi_*[\widetilde Z]=[Z]$ である。ここで $\pi_*$ は代数的サイクルの押し出しである。

次に $[Z]_{\mathrm{top}}$ を[複素サイクルの基本類](../../CYC/CYC10/index.md#def-cyc10-fundamental-class)とし、[基本類の固有射との両立](../../CYC/CYC10/index.md#thm-cyc10-rational-descent)を $\pi$ に適用すると $\pi_*[\widetilde Z]_{\mathrm{top}}=[Z]_{\mathrm{top}}$。

従って $f_*[\widetilde Z]_{\mathrm{top}}=j_*[Z]_{\mathrm{top}}$ である。

[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)で $c=\operatorname{cl}_{\mathbb Q}([Z])$ と置く。$c$ は整数係数類の像なので有理である。

次数 $2d$ の閉複素形式 $\eta$ を取る。

$[\eta]$ はde Rham類を特異コホモロジーと同定したもの、$\smile$ はcup積、$\langle e,b\rangle$ はコホモロジー類 $e$ のホモロジー類 $b$ への評価である。

まずサイクル類の定義と[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)から

$$
c\frown[X]_{\mathrm{top}}=f_*[\widetilde Z]_{\mathrm{top}}.
$$

[cup積とcap積の評価関係](../../../幾何系/ATOP/ATOP35/index.md#thm-atop35-cup-evaluation)（鎖レベルの式は複素係数でも成立）と[特異コホモロジーの引き戻し](../../../幾何系/ATOP/ATOP28/index.md#thm-atop28-pullback)による評価の自然性を用いる。de Rham比較で基本類への評価を積分で表すと、

$$
\int_X c\smile[\eta]=\langle[\eta],f_*[\widetilde Z]_{\mathrm{top}}\rangle
=\langle f^*[\eta],[\widetilde Z]_{\mathrm{top}}\rangle
=\int_{\widetilde Z}f^*\eta.
$$

左端はコホモロジー積の基本類上での評価を積分記号で表したものである。$c$ の次数は $2p$ なので積の順序交換で負号は生じない。

$\eta$ が $(r,s)$ 型で $r+s=2d$ とする。

$f$ は正則なので、像の近傍の正則座標を $z_1,\ldots,z_n$、始域の正則座標を $w_1,\ldots,w_d$ とし、$f_i=z_i\circ f$ と書く。

$f_i$ の正則性により $\bar w_j$ に関する偏微分は零である。引き戻しの定義と連鎖律から、

$$
f^*(dz_i)=df_i=\sum_{j=1}^d\frac{\partial f_i}{\partial w_j}\,dw_j.
$$

ここで $\partial/\partial w_j$ は $w_j=x_j+iy_j$ に関する複素偏微分であり、他の座標を固定する。反正則形式 $d\bar z_i$ の引き戻しはこの式の共役である。

従って型 $(r,s)$ は保存される。$r>d$ または $s>d$ の場合は $d$ 個の独立な正則方向または反正則方向しかないので外積が零となる。

$r+s=2d$ で $(r,s)\ne(d,d)$ なら少なくとも一方が $d$ を超え、従って上の積分は零である。

ここで[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)によって $c=\sum_{a+b=2p}c_{a,b}$ と書く。

非零成分では $0\le a,b\le n$。$a\ne b$ の一組を固定する。補型 $(r,s)=(n-a,n-b)$ は $r+s=2d$、しかも $(r,s)\ne(d,d)$ である。

この型の任意の類 $e$ を調和代表 $\eta$ で表すと、先ほどの積分の消滅から $\int_X c\smile e=0$ である。

積の型は[de Rham類の積](../../../幾何系/HOD/HOD1-10/index.md#def-hod1-10-de-rham-product)の閉代表の外積で足し合わされる。$c_{a',b'}$ と $e$ の積の型は $(a'+n-a,b'+n-b)$ であり、和は $2n$。

$(a',b')\ne(a,b)$ ならこのうち一方は $n$ より大きくなるので外積が零である。従って

$$
\int_X c_{a,b}\smile e=\int_X c\smile e=0.
$$

さらに $c_{a,b}$ と補型以外の次数 $2d$ の類との積分も同じ型の計算で零となる。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)で任意の次数 $2d$ の類は型別成分の和になるから、$c_{a,b}$ は全ての補次数の類との積分が零である。

ここで[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)の整数係数の同型は、コンパクト滑らかな多様体の有限三角形分割の鎖・余鎖と複素数への係数拡大（平坦性）により複素係数でも同型となる。

[体係数の評価同型](../../../幾何系/ATOP/ATOP28/index.md#thm-atop28-field-duality)と組み合わせれば、補次数のcup積の評価は非退化である。従って $c_{a,b}=0$ と結論する。

これで $a\ne b$ の成分が全て消え、$a+b=2p$ なので残るのは $c_{p,p}$ だけとなる。有理性と合わせて $c\in\operatorname{Hdg}^p(X)$ である。

任意の有理サイクルは整閉部分多様体の有限有理線形結合であり、サイクル類は加法的である。[基本類の有理同値への降下](../../CYC/CYC10/index.md#thm-cyc10-rational-descent)により代表元によらず、像が有理Hodge類に入る写像が得られる。
<!-- proof-end -->

この定理の重要な点は、特異な部分も許すことと、複素型だけでなく有理性も保証することである。逆向きには、どの代数方程式を用いれば指定されたHodge類を作れるのかという新たな問題が残る。

## 4. Hodge予想の三つの表現

一般の予想は未解決である。以下は[Deligneによる公式問題記述, §1](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf)の主張を、サイクル類写像で表し直したものとなる。

<a id="ref-hcp1-conjecture"></a>

### Hodge予想（有理係数版）

任意の滑らかな連結複素射影多様体 $X$ と整数 $0\le p\le\dim_{\mathbb C}X$ について、任意の有理Hodge類は複素余次元 $p$ の整閉部分多様体のサイクル類の有限有理線形結合で表される。

代数的に表せる類の全体は線形空間であり、写像の像やTate twistの重さ0の射としても同じ問いを記述できる。

<a id="prop-hcp1-equivalence"></a>

<!-- formal-statement-start -->
> **命題（Hodge予想の同値定式化）**
> 滑らかな連結複素射影多様体 $X$ と整数 $0\le p\le\dim_{\mathbb C}X$ を固定する。以下は互いに同値である。
>
> (i) 任意の $v\in\operatorname{Hdg}^p(X)$ が複素余次元 $p$ の整閉部分多様体のサイクル類の有限有理線形結合で表される。
>
> (ii) 次の写像が全射である。
>
$$
\operatorname{cl}_{\mathbb Q}:CH^p(X)_{\mathbb Q}\to\operatorname{Hdg}^p(X).
$$
>
> (iii) 次の写像が全射である。
>
$$
CH^p(X)_{\mathbb Q}\to
\operatorname{Hom}_{\mathrm{HS}}(\mathbb Q(0),H^{2p}(X;\mathbb Q)(p)),
\quad z\mapsto(t\mapsto t\operatorname{cl}_{\mathbb Q}(z)).
$$
<!-- formal-statement-end -->

見取り図：[サイクル類の型の定理](#thm-hcp1-cycle-type)で像がHodge類に入ることは既に示した。残る問いを線形写像の全射性に変え、さらに1での評価を使って表現を移す。

<!-- proof-start -->
### 証明

有理係数のサイクル $z=\sum_j q_j[Z_j]$ の類を $CH^p(X)_{\mathbb Q}$ に取れば、[サイクル類の型の定理](#thm-hcp1-cycle-type)によって $\operatorname{cl}_{\mathbb Q}(z)=\sum_j q_j\operatorname{cl}_{\mathbb Q}([Z_j])\in\operatorname{Hdg}^p(X)$ である。従って (i) なら全ての $v$ にこのような $z$ が存在し、(ii) が成立する。

逆に (ii) なら任意の $v$ の逆像 $z$ が存在する。$CH^p(X)_{\mathbb Q}$ は有理サイクル群の商だから $z$ の代表を有限和 $\sum_j q_j[Z_j]$ と取れ、同じ式で $v$ が表される。従って (i) が成立する。

(iii) の写像を $\Phi$、[1での評価同型](#prop-hcp1-hom)を $E$ とすると、任意の $z$ に対し

$$
(E\circ\Phi)(z)=\Phi(z)(1)=\operatorname{cl}_{\mathbb Q}(z).
$$

$E$ は同型なので、$\Phi$ が全射であることと $E\circ\Phi$ が全射であることは同値である。これが (ii) と (iii) の同値性を示す。
<!-- proof-end -->

この命題が証明したのは三つの条件の同値性であって、条件自体の成立ではない。特に全射と単射を取り違えない。代数的サイクルの異なるChow類が同じコホモロジー類に移っても、全射性は妨げられない。整数係数版の全射性や、一つの有効サイクル（非負整数係数の和）だけで表せることも、一般の有理係数版の主張ではない。

## 5. 曲線と射影直線の積で確かめる

### 5.1 滑らかな連結射影曲線

$C$ を複素次元1の滑らかな連結射影曲線とする。[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)と[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)より $H^0(C;\mathbb C)=H^{0,0}$、$H^2(C;\mathbb C)=H^{1,1}$ であり、対応する有理係数群の次元はそれぞれ1である。

第一コホモロジーの複素型は $(1,0),(0,1)$ である。$g=\dim_{\mathbb C}H^{1,0}$ とすると共役対称性から $h^{0,1}=g$ である。

| 全次数 | 左から型の順に並べたHodge数 |
|---|---|
| 0 | $h^{0,0}=1$ |
| 1 | $h^{1,0}=g$、$h^{0,1}=g$ |
| 2 | $h^{1,1}=1$ |

余次元0では $[C]$ の双対類が1、余次元1では点 $P$ の双対類 $u$ が $\int_C u=1$ を満たす正の生成元である（[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)）。従って各次数の有理Hodge類は $q[C]$ または $q[P]$ の像として表せる。曲線については全ての余次元で予想の条件が成立する。

### 5.2 射影直線の積

$X=\mathbb P^1\times\mathbb P^1$ とする。$u,v$ を第一・第二射影による点の双対類の引き戻しとする。$D_1=\{P\}\times\mathbb P^1$、$D_2=\mathbb P^1\times\{P\}$ はそれぞれの双対類が $u,v$ となる因子である。[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)と[CYC10の積空間の計算](../../CYC/CYC10/index.md#ex-cyc10-b3)から

$$
u^2=v^2=0,\qquad \int_X uv=1.
$$

[積のHodge数とHodge多項式](../../../幾何系/HOD/HOD1-09/index.md#thm-hod1-09-product-hodge)に各因子の多項式 $1+st$ を代入すると

$$
(1+st)^2=1+2st+s^2t^2.
$$

Hodge数の配置は次のようになる。

$$
\begin{array}{ccccc}
&&1&&\\
&0&&0&\\
0&&2&&0\\
&0&&0&\\
&&1&&
\end{array}
$$

ここで中央の2は $h^{1,1}=2$ である。有理係数のKünneth公式（[コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)）により $H^2(X;\mathbb Q)=\mathbb Qu\oplus\mathbb Qv$。[サイクル類の型の定理](#thm-hcp1-cycle-type)によって $u,v$ は $(1,1)$ 型だから全ての有理二次類がHodge類となる。

余次元1で $a u+b v$ を指定すれば $a[D_1]+b[D_2]$ が逆像となる。余次元2では $uv$ が点の双対類であり、余次元0では $[X]$ の類が1である。従ってこの曲面では全余次元について全射性を直接確認できる。

## 6. 演習

### Level A

<a id="ex-hcp1-a1"></a>

#### HCP1-A1 型の移動

- Level: A

重さ4の有理純Hodge構造 $V$ の非零型が $(3,1),(2,2),(1,3)$ であるとする。$V(2)$ の重さと非零型を求め、$V(2)$ の共役条件を確認せよ。

<!-- solution-start -->
### 詳細解答

[有理Hodge構造のTate twist](#def-hcp1-tate-twist)では両添字から2を引くので、新しい型は $(1,-1),(0,0),(-1,1)$ である。各添字の和は0で、重さは $4-2\cdot2=0$。

元の $(3,1)$ と $(1,3)$ は共役で交換し、$(2,2)$ は共役で保存される。

新しい型でも $(1,-1)$ と $(-1,1)$ が交換され、$(0,0)$ が保存されるから共役条件を満たす。
<!-- solution-end -->

<a id="ex-hcp1-a2"></a>

#### HCP1-A2 有理性が働く箇所

- Level: A

重さ2の純Hodge構造 $V$ の有理元 $a\in V$ が $F^1$ に入るとする。型別に $a=a_{2,0}+a_{1,1}$ と書ける場合、$a_{2,0}=0$ を示せ。

<!-- solution-start -->
### 詳細解答

有理元は共役で不変なので $a=\bar a=\overline{a_{2,0}}+\overline{a_{1,1}}$。右辺の型は順に $(0,2),(1,1)$ である。

左辺の $(2,0)$ 成分は $a_{2,0}$、右辺の $(2,0)$ 成分は零であり、[純Hodge構造](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-pure-hodge)の直和性から $a_{2,0}=0$。従って $a=a_{1,1}$。
<!-- solution-end -->

<a id="ex-hcp1-a3"></a>

#### HCP1-A3 射影直線の射

- Level: A

$h$ を $\mathbb P^1$ の一点の双対類とし、$f(1)=\frac32 h$ で定める有理線形写像 $f:\mathbb Q(0)\to H^2(\mathbb P^1;\mathbb Q)(1)$ が純Hodge構造の射となるか判定せよ。

<!-- solution-start -->
### 詳細解答

[射影直線のHodge型](../../../幾何系/HOD/HOD1-09/index.md#prop-hod1-09-projective-line)より $h$ は $(1,1)$ 型で、[有理Hodge構造のTate twist](#def-hcp1-tate-twist)によってtwist後は $(0,0)$ 型、重さ0となる。

始域も重さ0である。$f(t)=\frac32 th$（$t\in\mathbb Q$）は有理線形であり、複素化すると

$$
f_{\mathbb C}(\lambda)=\frac32\lambda h
\qquad(\lambda\in\mathbb C)
$$

となり、唯一の非零型 $(0,0)$ を $(0,0)$ へ写す。

他の型は始域が零だから、[有理純Hodge構造の射](#def-hcp1-hodge-morphism)の全条件を満たす。
<!-- solution-end -->

<a id="ex-hcp1-a4"></a>

#### HCP1-A4 次数と型

- Level: A

複素次元5の滑らかな連結複素射影多様体の中に複素次元2の整閉部分多様体 $Z$ がある。サイクル類の次数と型を求め、$Z$ の滑らかな解消上で $(3,1)$ 型の補次数の形式を積分した値を求めよ。

<!-- solution-start -->
### 詳細解答

$p=5-2=3$ なので、[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)の像は次数 $2p=6$、[型の定理](#thm-hcp1-cycle-type)から型 $(3,3)$ である。補次数は $2(5-3)=4$。解消の複素次元は2で、引き戻された $(3,1)$ 形式は正則方向が3個必要となる。正則余接空間の次元は2だからその外積は零であり、積分も0となる。
<!-- solution-end -->

### Level B

<a id="ex-hcp1-b1"></a>

#### HCP1-B1 フィルトレーションも移動する

- Level: B

重さ4の純Hodge構造が型 $(3,1),(2,2),(1,3)$ のみを持ち、それぞれの複素次元が $2,3,2$ とする。$V(2)$ の $F^1,F^0,F^{-1}$ の次元を求め、元の $V$ の対応するフィルトレーションの次元と照合せよ。

<!-- solution-start -->
### 詳細解答

[有理Hodge構造のTate twist](#def-hcp1-tate-twist)後の第一添字は順に $1,0,-1$ となる。[Hodgeフィルトレーションの定義](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-filtration)で第一添字が指定値以上の成分を加えるので、$F^1$ は次元2、$F^0$ は次元 $2+3=5$、$F^{-1}$ は次元 $2+3+2=7$ である。

元の第一添字は $3,2,1$ なので $F^3,F^2,F^1$ の次元は同じ順に $2,5,7$。これらはすべて複素次元である。

実際に $F^j(V(2))=F^{j+2}(V)$ と対応する。
<!-- solution-end -->

<a id="ex-hcp1-b2"></a>

#### HCP1-B2 双対性が型別成分を検出する理由

- Level: B

複素次元3の滑らかな連結複素射影多様体で $c\in H^2(X;\mathbb C)$ とする。任意の $e\in H^{1,3}(X)$ に対し $\int_X c\smile e=0$ と仮定する。$c$ の $(2,0)$ 成分が零であることを示せ。

<!-- solution-start -->
### 詳細解答

[Hodge分解](../../../幾何系/HOD/HOD1-06/index.md#thm-hod1-06-hodge-decomposition)から $c=c_{2,0}+c_{1,1}+c_{0,2}$。[de Rham類の積](../../../幾何系/HOD/HOD1-10/index.md#def-hod1-10-de-rham-product)で $e$ の型を加えると、それぞれ $(3,3),(2,4),(1,5)$ となる。後二者は第二添字が3を超えるので外積が零である。従って $\int_X c_{2,0}\smile e=0$。

次数4の類は型 $(1,3),(2,2),(3,1)$ の和である。後二者と $c_{2,0}$ の積の型は $(4,2),(5,1)$ で今度は第一添字が3を超え、やはり零となる。従って $c_{2,0}$ はすべての次数4の類との積分が零である。[サイクル類の型の証明](#thm-hcp1-cycle-type)で確認した複素係数の完全対（Poincaré双対性と体係数の評価同型）より $c_{2,0}=0$。
<!-- solution-end -->

<a id="ex-hcp1-b3"></a>

#### HCP1-B3 有理係数と整数係数の差

- Level: B

同じ余次元の整閉部分多様体 $Z_1,Z_2$ を取る。この問では $\operatorname{cl}$ を整数サイクル類の有理係数への像とする。有理線形結合 $\frac23\operatorname{cl}([Z_1])-\frac54\operatorname{cl}([Z_2])$ で与えられる類 $a$ を考える。整数係数のサイクルで $12a$ を表せ。この計算から $a$ 自体が整数サイクルの類であると結論できるか。

<!-- solution-start -->
### 詳細解答

分母3と4の公倍数12を掛けると

$$
12a=8\operatorname{cl}([Z_1])-15\operatorname{cl}([Z_2])
=\operatorname{cl}(8[Z_1]-15[Z_2]).
$$

従って $12a$ は整数サイクルの類である。これは有理係数に移した等式であり、元の整数係数群のtorsionは検出しない。また整数係数のサイクル類の像が12で割れるとは限らない。例えば整数群 $\mathbb Z$ の部分群 $2\mathbb Z$ は2を含むが1を含まない。従って分母払いだけでは $a$ の整数サイクルによる表示は結論できない。

実際、射影直線の同じ点を $Z_1=Z_2=P$ として選べば $a=(2/3-5/4)h=-7h/12$。点の整数サイクル類は整数倍の $h$ なので、これは整数サイクル類の有理像に入らない。
<!-- solution-end -->

### Level C

<a id="ex-hcp1-c1"></a>

#### HCP1-C1 曲面上の逆問題

- Level: C

$X=\mathbb P^1\times\mathbb P^1$、$D_1,D_2,u,v$ を第5節のものとする。$a\in H^2(X;\mathbb Q)$ が

$$
\int_X a u=3,\qquad \int_X a v=-\frac12
$$

を満たすとき、次を求めよ。

1. $a$ を求めよ。
2. Hodge類である理由を示せ。
3. $a$ の逆像となる有理サイクルと、twist後に対応する純Hodge構造の射を与えよ。
4. 自己交叉 $\int_X a^2$ を計算せよ。

<!-- solution-start -->
### 詳細解答

(1) [コホモロジーのKünneth公式](../../../幾何系/ATOP/ATOP30/index.md#thm-atop30-kunneth-cohomology)による第5節の基底 $u,v$ に関して $a=xu+yv$（$x,y\in\mathbb Q$）と一意に表される。[CYC10の積空間の計算](../../CYC/CYC10/index.md#ex-cyc10-b3)により $u^2=v^2=0$、$\int_X uv=1$ で、偶次数なので $vu=uv$。従って

$$
\int_X au=x\int_X u^2+y\int_X vu=y,
\qquad
\int_X av=x\int_X uv+y\int_X v^2=x.
$$

条件を代入して $y=3,x=-1/2$、よって

$$
a=-\frac12 u+3v.
$$

(2) $u,v$ はそれぞれ余次元1の代数的サイクル類だから[型の定理](#thm-hcp1-cycle-type)により $(1,1)$ 型である。係数は有理数であるから $a\in H^2(X;\mathbb Q)\cap H^{1,1}(X)$。

(3) $z=-\frac12[D_1]+3[D_2]$ と置くと、線形性から $\operatorname{cl}_{\mathbb Q}(z)=a$。twist後の $a$ は型 $(0,0)$ なので、[1での評価同型](#prop-hcp1-hom)の逆写像を適用して $f:\mathbb Q(0)\to H^2(X;\mathbb Q)(1)$、$f(t)=ta$ が対応する。

(4) 積を展開すると

$$
a^2=\frac14u^2-\frac32(uv+vu)+9v^2=-3uv.
$$

従って $\int_X a^2=-3$ である。負の自己交叉を持つことはHodge類であることと矛盾しない。ここでは符号付きの有理サイクルを許している。
<!-- solution-end -->

## 7. 次に何を証明するか

本講は代数的サイクルからHodge類への包含と、逆向きの問いの同値な表現を与えた。次講では余次元1のサイクルに着目し、線束を記述する遷移関数と指数完全列を結び付ける。その先で $(1,1)$ 型の有理類に対する全射性を証明する。
