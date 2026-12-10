# BSD18 Euler系の関係式・Selmer階数制御・有限性への論理

## 1. 一つの無限位数点から階数を決める

[中心導関数によるHeegner点の無限位数判定](../BSD16/index.md#thm-bsd16-nontorsion) は階数の下界を与えました。本講では、別の独立な点があると仮定すると、前講で作ったコホモロジー類の局所条件と衝突する仕組みを学びます。

$E/\mathbb Q$ は導手 $N$ の楕円曲線、$\phi:X_0(N)\to E$ は無限遠 cusp を零点に送るモジュラー写像とします。

$K$ は基本判別式 $d<-4$ の虚二次体で、$N$ の全素因数が分裂する [Heegner仮定](../BSD13/index.md#def-bsd13-heegner) を満たすとします。

[環類体](../BSD13/index.md#def-bsd13-ring-class-field) $H_n$ 上のCM点の像を $y_n\in E(H_n)$ とし、各導手で向きを整合的に選びます。[Heegner点とそのトレース](../BSD14/index.md#def-bsd14-heegner-trace) に従い、基本の点を

$$
P_K=\operatorname{Tr}_{H_1/K}y_1
=\sum_{g\in\operatorname{Gal}(H_1/K)}gy_1
$$

と書きます。加算は楕円曲線の群法です。

## 2. 点の族を局所制約へ変換する

奇素数 $p\nmid Nd$ を固定し、導手 $m$ を相異なる [Kolyvagin補助素数](../BSD17/index.md#def-bsd17-prime) の積（空積1を許す）とします。$\ell$ は $m$ を割らない補助素数です。$a_\ell=\ell+1-\#E(\mathbb F_\ell)$ は良還元での点数から得る整数です。

導手 $n=m\ell$ を変えると [Heegner点の導手間トレース関係](../BSD17/index.md#thm-bsd17-norm) により

$$
\operatorname{Tr}_{H_n/H_m}y_n=a_\ell y_m
$$

となります。補助素数の条件から $p\mid a_\ell$ かつ $p\mid\ell+1$ です。$\sigma_\ell$ は位数 $\ell+1$ の $\operatorname{Gal}(H_n/H_m)$ の生成元とします。[派生作用素](../BSD17/index.md#def-bsd17-derivative) の記法で

$$
T_\ell=\sum_{i=0}^{\ell}\sigma_\ell^i,\qquad
D_\ell=\sum_{i=1}^{\ell}i\sigma_\ell^i,\qquad
D_m=\prod_{q\mid m}D_q
$$

です（$D_1=1$）。$T_\ell$ を点に作用させることは点のトレースを取ることです。[派生作用素の恒等式](../BSD17/index.md#thm-bsd17-identity) は

$$
(\sigma_\ell-1)D_\ell=(\ell+1)-T_\ell
$$

です。$D_m y_n$ に作用させれば、トレースと $D_m$ が可換なので

$$
(\sigma_\ell-1)D_\ell D_m y_n
=(\ell+1)D_my_n-a_\ell D_my_m.
$$

右辺は

$$
p\left(\frac{\ell+1}{p}D_my_n-\frac{a_\ell}{p}D_my_m\right)
$$

なので $pE(H_n)$ に入ります。

環類体のGalois群は可換で、$D_m$ の $E(H_m)$ への作用は制限で与えられます。

全ての導手因子に同じ計算を行い、[派生点の剰余類の不変性](../BSD17/index.md#thm-bsd17-invariance) に従って $G_n=\operatorname{Gal}(H_n/K)$ の $\Gamma_n=\operatorname{Gal}(H_n/H_1)$ に関する剰余類代表集合 $R_n$ を取り、

$$
P_n=\sum_{s\in R_n}sD_ny_n
$$

を作ります。$G_n$ が固定するのは点そのものではなく $[P_n]\in E(H_n)/pE(H_n)$ です。

さらに $E(H_n)[p]=0$ と仮定して [Kolyvagin類の降下](../BSD17/index.md#thm-bsd17-descent) を使うと $\kappa_n\in H^1(K,E[p])$ を得ます。

ここで $H^1$ は連続Galoisコホモロジー、$\delta=\delta_p$ は [Kummer写像](../../IWA/IWA18/index.md#def-iwa18-kummer) で、点の剰余類を一次類へ送ります。以下では点 $P$ に対する $\delta([P])$ を $\delta(P)$ とも略記します。
$\kappa_1=\delta([P_K])$ です。

このように導手の異なる点がトレース関係で結ばれる族を、ここではEuler系型の点の族と呼びます。重要なのは導手を変えても類が無関係にはならないことです。良還元の補助素点 $v\mid\ell$ では非分岐条件と横断条件を比較します。[非分岐一次コホモロジー](../../GCO/GCO6/index.md#def-gco6-unramified) の部分群（慣性群への制限が零）を $U_v$、[補助素点の横断局所条件](../BSD17/index.md#def-bsd17-local) を $T_v$ とします。

前講の [Kolyvagin類の局所制限](../BSD17/index.md#thm-bsd17-local) の下で、$\kappa_m$ は $U_v$ に、$\kappa_{m\ell}$ は $T_v$ に局所化されます。

ここでトレース関係だけから両方の局所化が等しいとは言えません。異なる部分群に属するからです。Kolyvaginの局所比較（Gross, *Kolyvagin's work on modular elliptic curves*, §6, Proposition 6.2）では、適切な補助素点・係数・局所条件の下で、導手を一つ増やす前の局所Kummer類の位数と増やした後の局所障害の位数が一致します。

以下の位数比較は引用する算術定理の設定で用います。ここでは $p\ge5$ とし、$E[p]$ の基底で表した [Galois表現](../BSD8/index.md#def-bsd8-galois-representation) が $\operatorname{GL}_2(\mathbb F_p)$ へ全射である場合に限定して、Grossの法 $p$ の比較を用います。

$P_m$ は上で作った導手 $m$ の派生点です。

補助素点 $v$ が $H_m/K$ で完全分裂するため、その上の素点を一つ選ぶと完備化は $K_v$ に一致し、$P_m$ を $E(K_v)$ の点と見なせます。

$\operatorname{loc}_v$ は大域類を完備化 $K_v$ へ制限する写像です。$\bar\kappa_{m\ell,v}$ を [楕円曲線のKummer完全列](../../IWA/IWA18/index.md#thm-iwa18-kummer-exact) で $\operatorname{loc}_v\kappa_{m\ell}$ を $H^1(K_v,E)[p]$ に送った像とすると、引用した局所比較の結論は

$$
\operatorname{ord}(\bar\kappa_{m\ell,v})
=\operatorname{ord}([P_m]\in E(K_v)/pE(K_v))
$$

です（Stein, *The Birch and Swinnerton-Dyer Conjecture*, Proposition 3.27）。ここで位数は群の元の加法位数で、零元の位数は1です。例えば右辺が $p$ なら左辺も $p$、従って導手を増やした類を局所Kummer像で割った商における像が非零です。これはノルム関係に加えて還元点の合同関係を使う算術的入力です。悪還元や $v\mid p$ の条件を含む一般の制御は以下の引用定理に委ねます。

## 3. 局所直交性で大域クラスを検出する

有限次元のベクトル空間の間の完全な双線形ペアリングでは、どちらの側からも相手の双対空間への写像が同型になります。

有限の離散連続Galois加群 $M$（$pM=0$）に対し、[Cartier双対](../../GCO/GCO5/index.md#def-gco5-cartier-dual) を $M^*=\operatorname{Hom}(M,\mu_p)$ と書きます。

ここで $\mu_p$ は1の $p$ 乗根の群で、双対の作用は元と値の双方のGalois作用から定まります。
[局所Tate双対性](../../GCO/GCO5/index.md#thm-gco5-local-duality) の値は $\mathbb Q/\mathbb Z$ に入ります。双加法性と $pM=0$ により $p$ 倍で消えるので、

$$
(\mathbb Q/\mathbb Z)[p]\longrightarrow\mathbb F_p,\qquad
a/p+\mathbb Z\longmapsto a\bmod p
$$

という加法群の同型で値を読み替えます。$E[p]$ とそのCartier双対は [Weil pairingの完全性とGalois同変性](../BSD8/index.md#thm-bsd8-weil-properties) により同一視できます。無限素点の一次群は奇素数係数なら零です（複素素点の群は自明、実素点のGalois群の位数2は $p$ と互いに素）。

例えば大域類 $c$ が通常の局所条件を満たし、$b$ が一つの補助素点以外でその直交条件を満たせば、その一つの素点にも制約がかかります。

<a id="prop-bsd18-isolation"></a>

<!-- formal-statement-start -->
> **命題（単一素点の直交制約）**
>
> 数体 $K$、奇素数 $p$、$pM=0$ を満たす有限Galois加群 $M$ とそのCartier双対 $M^*$ をとる。大域類

$$
c\in H^1(K,M),\qquad b\in H^1(K,M^*)
$$

> の局所Tateペアリングがある素点 $w$ 以外ですべて零なら

$$
\langle\operatorname{loc}_w c,\operatorname{loc}_w b\rangle_w=0.
$$
<!-- formal-statement-end -->

### 証明の見取り図

大域相互直交性による和の消滅から、既に零と分かる項を取り除きます。

<!-- proof-start -->
### 証明

係数と両類が分岐する素点は有限個です。[S外非分岐Galois群](../../GCO/GCO6/index.md#def-gco6-s) の条件を満たすよう、これらと $w$、無限素点、$p$ の上の素点を含む有限集合 $S$（少なくとも一つの有限素点を含む）を取ります。$S$ の外では [非分岐類同士のペアリングの消滅](../../GCO/GCO5/index.md#thm-gco5-unramified-pairing) により局所不変量は零です。$S$ に対し次数1の [大域局所化像の相互直交性](../../GCO/GCO6/index.md#thm-gco6-image) を適用すると

$$
0=\sum_v\langle\operatorname{loc}_v c,\operatorname{loc}_v b\rangle_v
=\langle\operatorname{loc}_w c,\operatorname{loc}_w b\rangle_w.
$$

これが結論です。
<!-- proof-end -->

例として $V=W=\mathbb F_5^2$ とし、標準基底の座標でペアリング $B((x,y),(u,v))=xu+yv$ を定めます。両変数で線形であり、相手の基底 $(1,0),(0,1)$ に順にペアリングすれば二つの座標が復元されます。従って両側で非退化、同次元なので完全です。[直交補の定義](../../GCO/GCO5/index.md#def-gco5-annihilator) から、通常の条件 $U=\mathbb F_5(1,0)$ に対し

$$
(u,v)\in U^\perp
\ \Longleftrightarrow\ 
B((a,0),(u,v))=au=0\quad(\forall a\in\mathbb F_5).
$$

$a=1$ を代入すれば $u=0$ が必要であり、逆に $u=0$ なら任意の $a$ に対して零です。

従って $U^\perp=\mathbb F_5(0,1)$ です。

局所化がそれぞれ $(a,0),(0,b)$ ならペアリングは零です。

一つの素点だけ後者が $(2,0)$ なら値は $2a$ となり、大域和の零から $2a=0$、逆元 $3$ を掛けて $a=0$ が従います。

この例は実際の局所コホモロジーを置き換えたものではなく、制約の線形代数を抽出したモデルです。実際の局所比較では大域類を検出する補助素点をČebotarev密度定理で選び、条件を変更するたびに [Selmer構造の比較完全列](../../GCO/GCO7/index.md#thm-gco7-comparison) を適用します。任意の類を一つの素点で必ず検出できるという仮定を勝手に追加してはいけません。Galois表現の像・局所条件・複数の導手の比較がこの選択を支えます。

## 4. 有限係数の計算から階数を得る

[楕円曲線の有限係数Selmer群とTate–Shafarevich群](../../IWA/IWA18/index.md#def-iwa18-elliptic-selmer) に戻ります。$A=E(K)$、$S_n=\operatorname{Sel}_{p^n}(E/K)$、$X=\operatorname{Sha}(E/K)$ と略記します。

[Shaの素数成分](../BSD10/index.md#def-bsd10-primary) として $X[p^\infty]=\bigcup_{n\ge1}X[p^n]$ を使います。

数体上のMordell–Weil定理（Silverman, *The Arithmetic of Elliptic Curves*, 第2版, VIII.6.7；有理数体版は [EC6](../../EC/EC6/index.md#thm-ec6-general-mw)）により $A$ は有限生成です。[有限生成Abel群の構造定理](../../MOD/MOD2/index.md#thm-mod2-fg-abelian) から

$$
A\simeq\mathbb Z^r\oplus F,\qquad F=E(K)_{\rm tors}
$$

で $r$ は自由部分の階数、$F$ は有限位数点の有限群です。

$B[p^n]$ は可換群 $B$ の $p^n$ 倍写像の核、$\#B$ は有限群の位数（元の数）を表します。

$S_n$ は有限です。実際、良還元で剰余標数が $p$ と異なる素点では局所Kummer像は非分岐部分群に一致します（[Kolyvagin類の局所制限](../BSD17/index.md#thm-bsd17-local) の証明(1)の $p$ 分点の構成を $p^n$ 分点に置き換えればよい；Jetchev, Proposition 3.1）。

従って $p$ の上の素点、悪還元素点、無限素点を含む有限集合について [有限SのPoitou–Tate九項完全列](../../GCO/GCO6/index.md#thm-gco6-poitou-tate) の有限大域一次群に入ります。この議論は一般の数体上の曲線にも適用できます。

<a id="thm-bsd18-dimension"></a>

<!-- formal-statement-start -->
> **定理（有限Selmer次元による階数制御）**
>
> 数体 $K$ 上の楕円曲線 $E$ と素数 $p$ に対し、階数を $r$、$E(K)[p]$ の $\mathbb F_p$ 次元を $t$ とする。$S_1=\operatorname{Sel}_p(E/K)$、$X=\operatorname{Sha}(E/K)$ と書けば

$$
\dim_{\mathbb F_p}S_1=r+t+\dim_{\mathbb F_p}X[p].
$$

> 特に $P\in E(K)$ が無限位数で $\dim_{\mathbb F_p}S_1\le1$ なら、$r=1$、$t=0$、$X[p^\infty]=0$。
<!-- formal-statement-end -->

### 証明の見取り図

自由部分と有限部分を別々に $p$ で割り、完全列の次元を足します。最後に $p$ べき位数の元から位数 $p$ の元を作ります。

<!-- proof-start -->
### 証明

$A/pA\simeq(\mathbb Z/p)^r\oplus F/pF$ です。有限群 $F$ 上の $p$ 倍写像の核は $F[p]$、像は $pF$ なので

$$
\#(F/pF)=\frac{\#F}{\#pF}=\#F[p].
$$

$F[p]=A[p]$ であり、$F/pF$ と $F[p]$ はともに $p$ 倍で零になるので $\mathbb F_p$ ベクトル空間です。
有限次元 $d$ の空間の位数は $p^d$ だから、上の位数の等式から $\dim_{\mathbb F_p}(F/pF)=t$ です。
[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) は

$$
0\longrightarrow A/pA\longrightarrow S_1\longrightarrow X[p]\longrightarrow0.
$$

従って次元を足すと主張の等式になります。無限位数点 $P$ があれば $r\ge1$。三項は非負なので $\dim S_1\le1$ なら $r=1,t=0,X[p]=0$ です。

仮に $X[p^\infty]$ に非零元 $x$ があれば、その位数を $p^k$ として $p^{k-1}x$ が位数 $p$ の元になります。これは $X[p]=0$ に反します。
<!-- proof-end -->

### 適用例

$p=5$、$P$ が無限位数、$S_1$ が一次元と分かれば $r=1$、$X[5^\infty]=0$ です。

逆に $\dim S_1=2$ なら、$r=2,t=0,X[p]=0$ と $r=1,t=0,\dim X[p]=1$ の区別がこの等式だけではできません（これは次元等式単独の可能性の比較であり、曲線の実在を主張しません）。

## 5. Kolyvaginの算術的入力

まず、非零の基本Heegner点のKummer類から一段のSelmer群を制御する具体的な版を引用します。

$\rho_{E,p}$ は [Galois表現](../BSD8/index.md#def-bsd8-galois-representation) の法 $p$ 版で、絶対Galois群 $G_{\mathbb Q}$ の $E[p]$ 上の作用を表します。

$E[p]$ の $\mathbb F_p$ 基底を一つ選んで作用を行列にすれば $\operatorname{GL}_2(\mathbb F_p)$ への準同型となります。全射性とはすべての可逆行列が作用として実現されることです。

<a id="thm-bsd18-modp"></a>

<!-- formal-statement-start -->
> **定理（Kolyvaginの一段Selmer制御：引用）**
>
> 導手 $N$ のモジュラー楕円曲線 $E/\mathbb Q$、Heegner仮定を満たす基本判別式 $d<-4$ の虚二次体 $K$、基点付きモジュラー写像から得る基本Heegnerトレース $P_K$ をとる。
> 素数 $p$ は $6Nd$ を割らず、$E[p]$ 上のGalois表現 $\rho_{E,p}:G_{\mathbb Q}\to\operatorname{GL}_2(\mathbb F_p)$ が全射であるとする。さらにすべての $v\mid N$ で

$$
E(K_v)/pE(K_v)=0
$$

> とする。$P_K$ の $E(K)/pE(K)$ における像が非零なら

$$
\operatorname{Sel}_p(E/K)=\mathbb F_p\delta(P_K).
$$
<!-- formal-statement-end -->

出典は Darmon, *Rational Points on Modular Elliptic Curves*, CBMS 101 (2004), Theorem 10.2 とその直前の仮定。ここでは $p\nmid d$ も課す安全な特殊化を用いました。[楕円曲線のKummer完全列](../../IWA/IWA18/index.md#thm-iwa18-kummer-exact) の単射性によって右辺は一次元です。無限位数という仮定も別途あるとき、[有限Selmer次元による階数制御](#thm-bsd18-dimension) により $r=1$、$X[p^\infty]=0$ になります。

例えば自由アーベル群 $E(K)/E(K)_{\rm tors}\simeq\mathbb Z^r$ の基底を選び、$P_K$ の像の整数座標を $(b_1,\ldots,b_r)$ とします（無限位数なら少なくとも一つ非零）。

$P_K=pQ$ なら各 $b_i$ は $p$ の倍数です。

従って $g=\gcd(b_1,\ldots,b_r)>0$ に対して $p\nmid g$ なら $P_K$ の剰余類は非零です。ただし局所条件や表現の全射性は座標からは判定できません。

一段の制御が適用できない素数を含む結果として、古典的な全素数版を独立に引用します。

<a id="thm-bsd18-kolyvagin"></a>

<!-- formal-statement-start -->
> **定理（Kolyvaginの階数一・有限性定理：引用）**
>
> 導手 $N$ のモジュラー楕円曲線 $E/\mathbb Q$、Heegner仮定を満たす基本判別式 $d<-4$ の虚二次体 $K$、基点付きモジュラー写像から得る基本Heegnerトレース $P_K$ をとる。$P_K$ が無限位数なら

$$
\operatorname{rank}E(K)=1,\qquad \#\operatorname{Sha}(E/K)<\infty.
$$
<!-- formal-statement-end -->

出典：Darmon, 同書 Theorems 3.21, 10.1（古典的な虚二次体上のHeegner点の設定）。この全素数版には一段版の素数ごとの仮定はありません。従って $p=2$、悪還元の素数、残余表現が全射でない素数も有限性の結論に含まれます。一段版の有限個の例外を無視して証明したことにするのではなく、全素数版を外部定理として使います。

## 6. 指数と長さの評価

有限指数 $I=[E(K):\mathbb ZP_K]$ は部分群 $\mathbb ZP_K$ の剰余類の個数です。$I$ が有限のとき $\operatorname{ord}_p I$ は $p^m\mid I$ となる最大の非負整数 $m$ を表します。以下の評価は基点付きモジュラー写像で構成した点について引用します。

位数が $p$ のべきである有限アーベル群 $B$ の長さを $\log_p\#B$ と書きます。例えば $B=\mathbb Z/p^2\oplus\mathbb Z/p$ なら長さは $2+1=3$ です。完全列 $0\to B_1\to B_2\to B_3\to0$ では $\#B_2=\#B_1\#B_3$ なので長さが加法的です。

<a id="thm-bsd18-index"></a>

<!-- formal-statement-start -->
> **定理（Heegner点指数による素数成分の上界：引用）**
>
> 導手 $N$ のモジュラー楕円曲線 $E/\mathbb Q$、Heegner仮定を満たす基本判別式 $d<-4$ の虚二次体 $K$、無限遠 cusp を零点に送るモジュラー写像から得る無限位数の基本Heegnerトレース $P_K$ をとる。
> 素数 $p$ は $2Nd$ を割らず、$E[p]$ 上の有理数体のGalois表現は全射とする。Heegner点の指数の $p$ 進付値を

$$
m=\operatorname{ord}_p[E(K):\mathbb ZP_K]
$$

> とすると

$$
\#\operatorname{Sha}(E/K)[p^\infty]\le p^{2m}.
$$
<!-- formal-statement-end -->

指数 $I=[E(K):\mathbb ZP_K]$ が有限なのは [Kolyvaginの階数一・有限性定理](#thm-bsd18-kolyvagin) によります。

出典は Jetchev, *Global divisibility of Heegner points and Tamagawa numbers*, Compositio Math. 144 (2008), §1, Hypothesis (*) と式 (1)、§4.1.4（Kolyvaginの評価）。同論文 §4.1.4 での指数の付値を $m_0=m$ とし、非負整数 $m_\infty$ を用いる式 (1) から $p^{2(m_0-m_\infty)}\le p^{2m}$ となります。

$m$ は指数そのものではなくその $p$ 進付値です。

例えば $I=45=3^2\cdot5$ なら $p=3$ について $m=2$ で上界は $3^4=81$。

$p=7$ なら $m=0$ で上界は $1$ です。ただしいずれも表現などの仮定を確認した場合に限ります。

この評価から有限段の長さを再構成できます。

<a id="prop-bsd18-length"></a>

<!-- formal-statement-start -->
> **命題（Selmer長さから素数成分への移行）**
>
> 数体 $K$ 上の楕円曲線 $E$ で $E(K)\simeq\mathbb Z^r\oplus F$（$F$ 有限）とする。素数 $p$ に対し $S_n=\operatorname{Sel}_{p^n}(E/K)$、$X=\operatorname{Sha}(E/K)$ とする。
> 整数 $C\ge0$ が存在し、すべての整数 $n\ge1$ について

$$
\log_p\# S_n-nr-\log_p\#F[p^n]\le C
$$

> なら $X[p^\infty]$ は有限で $\#X[p^\infty]\le p^C$。
<!-- formal-statement-end -->

### 証明の見取り図

有限係数の完全列から自由部分と有限位数部分を引きます。増大する群の位数が一様に有界なら、増大は有限段で停止します。

<!-- proof-start -->
### 証明

$A/p^nA\simeq(\mathbb Z/p^n)^r\oplus F/p^nF$ です。有限群 $F$ 上の $p^n$ 倍写像の核は $F[p^n]$、像は $p^nF$ なので

$$
\#(F/p^nF)=\frac{\#F}{\#p^nF}=\#F[p^n].
$$
従って [有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) の位数を取ると

$$
\#S_n=p^{nr}\#F[p^n]\#X[p^n].
$$

仮定の左辺は $\log_p\#X[p^n]$ そのものです。$X[p^n]\subseteq X[p^{n+1}]$ で位数は $p^C$ 以下です。

真の包含が起こるたびに位数は少なくとも $p$ 倍になるので、真の包含は高々 $C$ 回です。

最後の真の包含以降すべて等しくなり、和集合 $X[p^\infty]$ の位数も $p^C$ 以下となります。
<!-- proof-end -->

全素数への移行にはさらに条件が要ります。$X$ はねじれ群です（[Shaの素数成分](../BSD10/index.md#def-bsd10-primary) の前後で示したねじれ性と素数成分分解）。各元の位数を素数べきに分解してBézoutの等式を適用すると $X=\bigoplus_q X[q^\infty]$ となります。各成分が有限でも、例えば $\bigoplus_q\mathbb Z/q$（$q$ は全素数）は無限群です。従って全体の有限性には、有限個を除く成分が零であり、残る各成分が有限であることが必要です。

また $X=\mathbb Q_p/\mathbb Z_p$ という群の模型では $\#X[p^n]=p^n$。各有限段が有限でも一様有界ではありません。[素数成分の停止判定](../BSD10/index.md#thm-bsd10-stabilization) もこの違いを検出します。

## 7. 演習

<a id="bsd18-a1"></a>

### BSD18-A1. ノルム関係と派生作用素

- Level: A

$p=5$、$\ell+1=30$、$a_\ell=5$ とする。導手 $m\ell$ の点に対し派生作用素の差が5倍群に入ることを示せ。

<!-- solution-start -->
### 詳細解答

[派生作用素の恒等式](../BSD17/index.md#thm-bsd17-identity) と [Heegner点の導手間トレース関係](../BSD17/index.md#thm-bsd17-norm) を代入すると

$$
(\sigma_\ell-1)D_\ell D_my_{m\ell}=30D_my_{m\ell}-5D_my_m
=5(6D_my_{m\ell}-D_my_m).
$$

括弧内は $E(H_{m\ell})$ の点なので差は5倍群に属する。
<!-- solution-end -->

<a id="bsd18-a2"></a>

### BSD18-A2. 局所直交補

- Level: A

$\mathbb F_7^2$ の標準内積で $U=\mathbb F_7(1,2)$ の直交補を求めよ。

<!-- solution-start -->
### 詳細解答

$(x,y)$ が直交補に入る条件は、すべての $a$ に対し $a(x+2y)=0$。$a=1$ を取ると $x=-2y$ であり、逆にこれなら全 $a$ で零。従って $U^\perp=\mathbb F_7(-2,1)$。位数は7で、元の部分空間との位数の積は49である。
<!-- solution-end -->

<a id="bsd18-a3"></a>

### BSD18-A3. 有限位数部分を引く

- Level: A

次元等式の計算モデルとして $E(K)\simeq\mathbb Z^2\oplus\mathbb Z/15$、$\dim_{\mathbb F_3}\operatorname{Sel}_3(E/K)=5$ と仮定する（具体的な曲線の実在を主張しない）。次元等式が与える $\dim_{\mathbb F_3}X[3]$ を求めよ。

<!-- solution-start -->
### 詳細解答

$\mathbb Z/15$ で $3x=0$ となる元は $0,5,10$。従って $t=1$。 [有限Selmer次元による階数制御](#thm-bsd18-dimension) から

$$
5=2+1+\dim_{\mathbb F_3}X[3].
$$

よって次元 $5-2-1=2$、位数 $3^2=9$ である。
<!-- solution-end -->

<a id="bsd18-a4"></a>

### BSD18-A4. 指数の付値

- Level: A

指数が $I=72$ のとき、[Heegner点指数による素数成分の上界](#thm-bsd18-index) の仮定が $p=3,5$ で成立すると仮定して各上界を求めよ。$p=2$ にも適用できるか。

<!-- solution-start -->
### 詳細解答

$72=2^3\cdot3^2$ なので $p=3$ では $m=2$、上界 $3^{2\cdot2}=81$。$p=5$ では $m=0$、上界1なので成分は零。$p=2$ は $p\nmid 2Nd$ に反し、この版からは上界を出せない。
<!-- solution-end -->

<a id="bsd18-b1"></a>

### BSD18-B1. 大域和による検出

- Level: B

全局所ペアリングの和が零の二つの大域類が、二つの素点以外では直交するとする。残る値が $\mathbb F_5$ の $2a$ と $3b$ の場合、$a,b$ の関係を求めよ。$b=0$ ならどうなるか。

<!-- solution-start -->
### 詳細解答

[大域局所化像の相互直交性](../../GCO/GCO6/index.md#thm-gco6-image) から $2a+3b=0$。

$\mathbb F_5$ では $3=-2$ なので $2(a-b)=0$。

$2^{-1}=3$ を掛けて $a=b$。$b=0$ なら $a=0$ となる。両方が未知なら例えば $a=b=1$ も許され、各項が個別に零とは言えない。
<!-- solution-end -->

<a id="bsd18-b2"></a>

### BSD18-B2. 一様な長さ評価

- Level: B

$r=1$、$F=\mathbb Z/9$、$p=3$ とする。全 $n\ge1$ で $\log_3\#S_n\le n+\min(n,2)+4$ と仮定する。$X[3^\infty]$ の上界と $n=1,2$ の $A/3^nA$ の位数を求めよ。

<!-- solution-start -->
### 詳細解答

$F=\mathbb Z/9$ の元 $x\bmod9$ について $3^nx=0$ は $9\mid3^nx$ と同値である。
$n=1$ なら $x$ は3の倍数で3個、$n\ge2$ なら全9個である。
従って $\#F[3^n]=3^{\min(n,2)}$ である。[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) の左端の位数は $3^{n+\min(n,2)}$。

$n=1$ なら9、$n=2$ なら81。

仮定から $\log_3\#S_n-n-\min(n,2)\le4$ がすべての $n$ で成立する。[Selmer長さから素数成分への移行](#prop-bsd18-length) を $C=4$ で適用して $\#X[3^\infty]\le81$。
<!-- solution-end -->

<a id="bsd18-b3"></a>

### BSD18-B3. 一段の情報の限界

- Level: B

ねじれ群 $X_1=\mathbb Z/25$ と $X_2=\mathbb Q_5/\mathbb Z_5$ の $5^n$-torsion の位数を求め、一段のデータでは有限性を判定できないことを示せ。

<!-- solution-start -->
### 詳細解答

$X_1[5^n]$ の元 $x\bmod25$ は $25\mid5^nx$ を満たす。$n=1$ では5の倍数で5個、$n\ge2$ ではすべての25個なので位数は $5^{\min(n,2)}$。

$x+\mathbb Z_5$ が $X_2[5^n]$ に入る条件は $5^nx\in\mathbb Z_5$、すなわち $x\in 5^{-n}\mathbb Z_5$ である。従って

$$
X_2[5^n]=5^{-n}\mathbb Z_5/\mathbb Z_5.
$$

写像 $x+\mathbb Z_5\mapsto 5^nx+5^n\mathbb Z_5$ は代表元を変えても値が変わらず、逆写像は $z+5^n\mathbb Z_5\mapsto 5^{-n}z+\mathbb Z_5$ である。従って $\mathbb Z_5/5^n\mathbb Z_5$ と同型で、位数は $5^n$。

$n=1$ はどちらも5だが、前者は $n=2$ で25に停止し後者は増大し続ける。有限性を示すには一様な上界など追加情報が要る。
<!-- solution-end -->

<a id="bsd18-b4"></a>

### BSD18-B4. 全射性と例外素数

- Level: B

$P_K$ が無限位数で、一段Selmer制御の全仮定が $p=7$ で成立する。一方 $p=2,3$ では仮定が確認できていない。何が結論できるか。

<!-- solution-start -->
### 詳細解答

[Kolyvaginの一段Selmer制御](#thm-bsd18-modp) により $S_1$ は $p=7$ で一次元である。

[有限Selmer次元による階数制御](#thm-bsd18-dimension) から $r=1$ と $X[7^\infty]=0$ が従う。$2,3$ についてこの論証は何も与えない。

第1節の仮定と無限位数性を使い [Kolyvaginの階数一・有限性定理](#thm-bsd18-kolyvagin) を別に適用すれば、両成分を含め全体の有限性が従うが、その位数はまだ分からない。
<!-- solution-end -->

<a id="bsd18-c1"></a>

### BSD18-C1. 基本点・階数・有限性をつなぐ

- Level: C

第1節の設定とし、[最適モジュラー写像](../BSD12/index.md#def-bsd12-optimal) を用いる。Gross–Zagier公式の仮定が成立して $L'(E/K,1)\ne0$ とする。ここでプライムは複素変数 $s$ に関する微分を $s=1$ で評価した値である。

$p=5$ で一段Selmer制御の全仮定が成立し、階数を求めた後で指数 $I=63$ と判明した。

$p=7$ ではHeegner点指数による上界の仮定が成立するが $p=2$ では不明とする。階数、5成分、7成分の上界、全体の有限性をそれぞれ導き、精密BSDの等式が得られるか答えよ。

<!-- solution-start -->
### 詳細解答

[中心導関数によるHeegner点の無限位数判定](../BSD16/index.md#thm-bsd16-nontorsion) により $P_K$ は無限位数で $r\ge1$。

次に [Kolyvaginの一段Selmer制御](#thm-bsd18-modp) を $p=5$ に適用して $\dim S_1=1$。

[有限Selmer次元による階数制御](#thm-bsd18-dimension) では $1=r+t+\dim X[5]$ なので $r=1,t=0,X[5]=0$。

非零の5べき位数の元は5倍を繰り返せば位数5の元を生むため $X[5^\infty]=0$。

$63=3^2\cdot7$ で $m=\operatorname{ord}_7(I)=1$。[Heegner点指数による素数成分の上界](#thm-bsd18-index) によって $\#X[7^\infty]\le7^2=49$。上界は等式とは限らない。

最後に [Kolyvaginの階数一・有限性定理](#thm-bsd18-kolyvagin) を直接適用すると $X$ は有限である。これは2成分も含む。周期・高さ・成分群・有限位数点を含む精密BSDの先頭係数の等式は、ここで得た階数と有限性および片側の上界からは導けない。
<!-- solution-end -->

## 8. 次講への接続

基本Heegner点の無限位数性から $K$ 上の階数1と全Shaの有限性が得られました。次講は二次捻りと非消滅定理を用いて、解析的階数0または1の曲線について、この結論を $\mathbb Q$ 上へ移します。

## 参考文献

- H. Darmon, [Rational Points on Modular Elliptic Curves](https://math.mcgill.ca/darmon/pub/Articles/Research/36.NSF-CBMS/chapter.pdf), CBMS 101, AMS, 2004, §§3.8, 10.1–10.3, Theorems 3.21, 10.1, 10.2.
- W. Stein, [The Birch and Swinnerton-Dyer Conjecture, §3.4](https://wstein.org/books/bsd/bsd/node44.html), Propositions 3.26–3.27.
- B. H. Gross, Kolyvagin's work on modular elliptic curves, in *L-functions and arithmetic*, LMS Lecture Note Series 153, Cambridge University Press, 1991, pp.235–256, §6.
- D. Jetchev, [Global divisibility of Heegner points and Tamagawa numbers](https://doi.org/10.1112/S0010437X08003497), Compositio Math. 144 (2008), 811–826, §§1, 4.1.4.
