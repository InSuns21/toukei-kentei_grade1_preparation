# GCO8 Cassels–Tate pairingとBSD・RHPへの接続

前講では [Selmer構造の比較完全列](../GCO7/index.md#thm-gco7-comparison) によって有限係数のSelmer群を比較した。有限係数の群からは大域の点の情報と、すべての完備化で消える障害の情報が同時に得られる。しかし、各段の有限性だけでは障害全体の有限性は分からない。本講では障害同士を測るペアリングを導入し、有限性を仮定したときに生じる強い制約を証明する。

直接前提：[GCO7](../GCO7/index.md)、[IWA18](../../IWA/IWA18/index.md)、[EC9](../../EC/EC9/index.md)。GCO7を通じてGCO1–6、IWA18を通じてEC4・EC6の結果を使う。

## 1. 有限段と大域障害を区別する

数体 $F$ と楕円曲線 $E/F$ を固定する。$\bar F$ は代数閉包、$F_v$ は素点 $v$ での完備化、$G_F=\operatorname{Gal}(\bar F/F)$ は絶対Galois群である。各 $v$ について $\bar F$ から $\overline{F_v}$ への埋め込みを固定し、それに対応する局所制限を用いる。

[連続群コホモロジー](../GCO1/index.md#def-gco1-cohomology) を $H^i(F,M)=H^i(G_F,M)$ と略記する。局所でも $G_{F_v}$ を用いて同様に書く。係数が楕円曲線の場合は離散加群 $E(\bar F)$（局所では $E(\overline{F_v})$）を意味する。$D=\operatorname{Sha}(E/F)$ は [楕円曲線の有限係数Selmer群とTate–Shafarevich群](../../IWA/IWA18/index.md#def-iwa18-elliptic-selmer) における、全局所制限で零になる大域一次類の群である。整数 $n$ に対して

$$
D[n]=\{x\in D:nx=0\}
$$

と書く。

素数 $p$ と $n=p^j$（$j\ge1$）について、[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) は

$$
0\to E(F)/nE(F)\to\operatorname{Sel}_n(E/F)
\to D[n]\to0
$$

を与える。左端は有理点の割り算の情報、右端は局所で消える大域障害である。有限係数Selmer群の有限性はIWA18で引用した数体の算術の結果であり、右端はその商なので有限になる。

数体版のMordell–Weil定理（Silverman, The Arithmetic of Elliptic Curves, 第2版, Chapter VIII, Theorem 6.7）を外部入力として用いる。有理数体の場合は [Mordell–Weil定理](../../EC/EC6/index.md#thm-ec6-general-mw) で学んだ。一般数体でも有限生成性と [有限生成Abel群の構造定理](../../MOD/MOD2/index.md#thm-mod2-fg-abelian) により $E(F)\simeq\mathbb Z^r\oplus T$ と書ける。$T$ は有限位数点の群であり、自由部分の生成元数 $r$ を階数とする。$n$ 倍写像は両成分に別々に作用するので

$$
E(F)/nE(F)\simeq(\mathbb Z/n\mathbb Z)^r\oplus T/nT.
$$

有限群 $T$ 上の $n$ 倍写像の核は $T[n]$、像は $nT$ であり、$|T|=|T[n]||nT|$ だから $|T/nT|=|T[n]|$ となる。完全列の位数を取れば

$$
|\operatorname{Sel}_n(E/F)|=n^r|T[n]||D[n]|.
$$

例えば $n=3$、階数1、$T[3]=0$、Selmer群の位数27というデータなら $|D[3]|=27/3=9$。これは $D$ 全体の位数ではない。各段の有限性の反例は [GCO7の演習B04（有限係数と全体の有限性）](../GCO7/index.md) でも見た $\mathbb Z[1/p]/\mathbb Z$ である。

## 2. 根基と可除部分

有限段をいくら調べても、どの元がさらに割り算できるかを別に考える必要がある。可除性は「ある一回の倍数写像で持ち上がる」ことより強い性質である。[整数加群の可除性と入射性](../../../基礎論系/CATB/CATB7-05/index.md#prop-catb7-05-divisible-injective) で学んだ可除性を、ここでは部分群に適用する。

<a id="def-gco8-divisible"></a>

<!-- formal-statement-start -->
> **定義（最大可除部分群）**
>
> 可換群 $B$ の部分群 $V$ が可除であるとは、任意の正整数 $m$ に対して $mV=V$ となることをいう。すべての可除部分群の和を $B_{\rm div}$ と書き、最大可除部分群とする。
<!-- formal-statement-end -->

和の各元は有限個の可除部分群の元の和 $x=x_1+\cdots+x_k$ である。各群の中で $my_i=x_i$ を解けば $y=\sum_i y_i$ は同じ和に属し $my=x$。従ってこの和自身が可除で、任意の可除部分群を含む。

<!-- definition-example-start: def-gco8-divisible -->
**定義の確認**：$B=\mathbb Z[1/3]/\mathbb Z$ とする。

任意の元を $a/3^j+\mathbb Z$ と書く。

正整数 $m=3^s u$（$s\ge0,\ 3\nmid u$）に対し、$\gcd(u,3^j)=1$ なので整数 $h,k$ を $hu+k3^j=1$ と選べる。$b=ha$ と置くと $ub=a-k3^ja\equiv a\pmod{3^j}$ となる。

$y=b/3^{j+s}+\mathbb Z$ と置けば $my=ub/3^j+\mathbb Z=a/3^j+\mathbb Z$。

よって $B$ 自身が可除である。

一方、有限群 $C$ では $|C|C=0$ なので可除部分群は零群だけである。
<!-- definition-example-end -->

次に、双加法写像（各変数を別々に固定したとき群準同型となる写像）で全ての相手に対して値が零となる元を調べる。[有限群のペアリングに関する直交補](../GCO5/index.md#def-gco5-annihilator) を群全体に対して取ると根基になる。ここでは群が有限とは限らない。自分自身との値が常に零になる性質を交代性と呼ぶ。

<a id="def-gco8-radical"></a>

<!-- formal-statement-start -->
> **定義（ペアリングの根基と交代性）**
>
> 可換群 $B$ 上の双加法写像 $b:B\times B\to\mathbb Q/\mathbb Z$ を取る。左根基と右根基はそれぞれ
$$
R_l=\{x\in B:\forall y\in B,\ b(x,y)=0\},
$$
$$
R_r=\{y\in B:\forall x\in B,\ b(x,y)=0\}
$$
> である。両者が零なら非退化、任意の $x$ で $b(x,x)=0$ なら交代的という。
<!-- formal-statement-end -->

交代的なら双加法性により

$$
0=b(x+y,x+y)=b(x,x)+b(x,y)+b(y,x)+b(y,y).
$$

両端の自己ペアリングが零なので $b(x,y)+b(y,x)=0$（反対称性）を得る。この反対称性により左右根基が一致する。逆向きには $2b(x,x)=0$ までしか言えず、2で消える非零値があり得る。

<!-- definition-example-start: def-gco8-radical -->
**定義の確認**：$B=(\mathbb Z/4\mathbb Z)^2$ とし、
$$
b((a,c),(u,w))=(aw-cu)/4+\mathbb Z
$$
とする。座標 $a,c,u,w$ は法4の整数剰余類の代表である。例えば $a$ を $a+4k$ に替えると値は整数 $kw$ だけ変わるので同じ剰余類になる。他の三座標でも差は整数である。分子の分配則で各変数について加法性が成り立つ。自己との値は $(ac-ca)/4+\mathbb Z=0+\mathbb Z$ である。

任意の相手は $y=u(1,0)+w(0,1)$ と書け、双加法性から

$$
b(x,y)=u\,b(x,(1,0))+w\,b(x,(0,1)).
$$

従って全ての相手との値が零である条件は、この二つの生成元との値が零であることと同値である。$x=(a,c)$ に対して

$$
b(x,(1,0))=-c/4+\mathbb Z,\qquad
b(x,(0,1))=a/4+\mathbb Z.
$$

両方が零となるのは $4\mid a,\ 4\mid c$ のとき、すなわち $x=0$ のときだけである。反対称性から右根基も零。従って非退化かつ交代的である。
<!-- definition-example-end -->

ねじれ群（各元がある正整数倍で零となる群）の上では可除部分群はどんな双加法ペアリングからも検出できない。実際、$x\in B_{\rm div}$、$my=0$ に対して $x=mz$ を可除部分群の中で解けば $b(x,y)=b(z,my)=0$。右側も同じ計算で零となる。逆包含は一般のペアリングには成立せず、算術双対の定理が必要である。

## 3. Cassels–Tateペアリング：局所補正から大域双対へ

### 3.1 局所で消える類から二次の局所類を作る

$D$ はねじれ群である。実際、$x\in D$ を表す一次余サイクル $z:G_F\to E(\bar F)$ は連続で値域が離散である。零の逆像は開集合であり、余サイクル式 $z(gh)=z(g)+g z(h)$ と $z(1)=0$ から積と逆元で閉じるので開部分群である。そこへの制限は零となる。その部分群の有限指数倍で元の類が零になることは [余制限と制限の合成](../GCO1/index.md#thm-gco1-transfer-composition) から従う。

二つの類 $x,y\in D$ に対し、両方を消す正整数 $m$ を選ぶ。[楕円曲線のKummer完全列](../../IWA/IWA18/index.md#thm-iwa18-kummer-exact) により $E[m]$ 値の一次余サイクル $a,b$ に持ち上げられる。

Kummer完全列は標数0で任意の正整数 $m$ に対して成立する。このとき倍数写像は代数閉包上で全射である（[標数とtorsionの構造](../../EC/EC4/index.md#thm-ec4-torsion-structure)）。

ここから $a,b$ は一次余サイクルの名前として用いる。添字 $v$ は局所制限を表し、例えば $a_v,b_v$ はそれぞれの局所余サイクルである。

$d$ は微分積分の微分ではなく [Galois余鎖の微分](../GCO1/index.md#def-gco1-cochains) である。零次余鎖 $P$ の微分は

$$
(dP)(g)=gP-P.
$$

一次余鎖 $s$ の微分は

$$
(ds)(g,h)=g s(h)-s(gh)+s(g).
$$

ここで $g,h$ は大域または局所のGalois群の元であり、$d$ と局所制限は可換である（[制限写像](../GCO1/index.md#thm-gco1-restriction)）。

以下は Poonen–Stoll, [The Cassels–Tate pairing on polarized abelian varieties](https://math.mit.edu/~poonen/papers/sha.pdf), Annals of Mathematics 150 (1999), §12.2, pp.1143–1144 のWeilペアリングによる構成を楕円曲線に適用したもの。$\mu_m=\{\zeta\in\bar F^\times:\zeta^m=1\}$ は [1のべき根の群](../GCO4/index.md#def-gco4-roots) である。

Weilペアリング $e_m:E[m]\times E[m]\to\mu_m$ はGalois作用と両立する完全な交代的双加法写像（値域では乗法）であるという事実をここでは引用する。

完全とは各側から他方の $\mu_m$ 値指標群への写像が同型となることをいう。符号は引用文献のWeilペアリングの規約を採用する。

$\smile$ はこれを係数の写像として用いた [Galois余鎖のカップ積](../GCO5/index.md#def-gco5-cup) を表し、乗法群 $\bar F^\times$ の演算も計算中は加法表記にする。

1. $m s=a$ となる連続一次余鎖 $s$ を $E[m^2]$ に値を取るように選ぶ。$a$ の有限値域上で点ごとの持ち上げを選べば連続になる。$m\,ds=da=0$ だから $ds$ は $E[m]$ 値である。
2. $ds\smile b$ は三次余サイクルである。実際 [カップ積の微分則](../GCO5/index.md#thm-gco5-leibniz) により $d(ds\smile b)=d^2s\smile b+ds\smile db=0$。数体について $H^3(F,\bar F^\times)=0$ という外部結果を用い、二次余鎖 $\epsilon$ を $d\epsilon=ds\smile b$ となるように取る。
3. $x$ の局所制限は零なので、ある $P_v\in E(\overline{F_v})$ に対し $a_v=dP_v$ である。$mQ_v=P_v$ と選び、$r_v=dQ_v$ と置く。$mr_v=a_v$ かつ $m^2r_v=ma_v=0$ だから、$r_v$ は $E[m^2]$ 値の一次余サイクル。$s_v-r_v$ は $E[m]$ 値になる。
4. 局所二次余鎖を次で作る。

$$
c_v=(s_v-r_v)\smile b_v-\epsilon_v.
$$

$dr_v=d^2Q_v=0$、$db_v=0$ である。[カップ積の微分則](../GCO5/index.md#thm-gco5-leibniz) を次数1の $s_v-r_v$ と $b_v$ に適用すると

$$
\begin{aligned}
dc_v
&=(ds_v-dr_v)\smile b_v
 -(s_v-r_v)\smile db_v-d\epsilon_v\\
&=ds_v\smile b_v-(ds\smile b)_v=0.
\end{aligned}
$$

ここでは $s_v$ 単独ではなく差 $s_v-r_v$ が $E[m]$ 値であることを使った。従って $c_v$ は局所Brauer類を与える（[Brauer群と二次Galoisコホモロジーの同定](../GCO4/index.md#thm-gco4-brauer-cohomology)）。有限素点では [局所不変写像](../GCO4/index.md#thm-gco4-local-invariant)、無限素点では [無限素点修正局所項](../GCO6/index.md#def-gco6-modified) で用いた不変写像で数値にし、全素点で足す：

$$
\langle x,y\rangle_{\rm CT}
=\sum_v\operatorname{inv}_v([c_v]).
$$

無限素点では複素素点の寄与は零、実素点の値は $0,1/2+\mathbb Z$ である。ほとんどすべての素点で項が零になること、および持ち上げの全選択に関する独立性・双加法性は外部構成の一部である。次に、二つの選択に関して値が変わらない仕組みを具体的に確認する。

### 3.2 局所の選択はどこで消えるか

$P_v,Q_v$ を別の $P'_v,Q'_v$ に変更する。$d(P'_v-P_v)=0$ なので $U_v=P'_v-P_v\in E(F_v)$。また $m(Q'_v-Q_v)=U_v$ である。従って

$$
r'_v-r_v=d(Q'_v-Q_v)
$$

は [楕円曲線のKummer写像](../../IWA/IWA18/index.md#def-iwa18-kummer) で $U_v$ から得られる局所Kummer類の代表となる。$y_v=0$ なので $[b_v]$ も局所Kummer像に入る。局所Kummer像はWeilペアリングによる一次局所双対の下で自己直交補になるという算術的事実を引用する（Milne, *Arithmetic Duality Theorems*, 第2版, I §3, Remarks 3.5–3.7 の双対完全列と実素点版）。従って

$$
\operatorname{inv}_v([c'_v-c_v])
=-\operatorname{inv}_v([(r'_v-r_v)\smile b_v])=0.
$$

この性質は有限Galois加群の局所双対が完全であるという主張だけからは従わない。Kummer像と双対の互換性が必要である。

また、$d\epsilon'=d\epsilon$ なら $\epsilon'-\epsilon$ は大域二次余サイクルであり、対応する大域Brauer類の局所不変量の総和は零になる（Brauer–Hasse–Noetherの相互律、Milne, Arithmetic Duality Theorems, 第2版, I §4）。各局所値は変わり得るが総和は変わらない。

$s$ の変更を $s'=s+t$（$t$ は $E[m]$ 値）と書く。これに合わせて補正余鎖を

$$
\epsilon'=\epsilon+t\smile b
$$

と選ぶ。[カップ積の微分則](../GCO5/index.md#thm-gco5-leibniz) と $db=0$ により $d\epsilon'=ds\smile b+dt\smile b=ds'\smile b$ なので許される補正である。さらに

$$
c'_v-c_v=t_v\smile b_v-(t\smile b)_v=0.
$$ここでは $a,b$ の持ち上げの変更や $m$ の変更を含む一般の構成全体は証明せず、上記文献 §12.2 に委ねる。

### 3.3 何が非退化性を保証するのか

局所選択が消えることと、すべての非零大域類を検出できることは別の問題である。次に述べる双対性は、可除部分群を除いたときの検出可能性を保証する。

<a id="thm-gco8-ct"></a>

<!-- formal-statement-start -->
> **定理（楕円曲線のCassels–Tate双対性）**
>
> 数体 $F$ 上の楕円曲線 $E$ のTate–Shafarevich群を $D$ とする。Cassels–Tateペアリングは交代的な双加法写像
$$
D\times D\to\mathbb Q/\mathbb Z
$$
> を与え、その左右根基はいずれも最大可除部分群 $D_{\rm div}$ に一致する。従って $D/D_{\rm div}$ 上に非退化交代ペアリングが誘導される。
<!-- formal-statement-end -->

出典：Milne, [Arithmetic Duality Theorems](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf), 第2版 (2006), Chapter I §6, Theorem 6.26(a)（各素数成分の根基）、Poonen–Stoll (1999), §1 および §5, Theorem 5, Corollary 7（交代性の条件）。深い根基の等式と交代性を外部定理として用いる。ねじれ可換群は素数べきで消える成分の直和であり、互いに異なる素数成分の間の値は互いに素な整数倍でともに消えるため零である。従って各素数成分の根基の直和が全体の根基となる。最大可除部分群についても同じ分解が成立する。可除部分群を各素数成分へ射影すると、任意の倍数写像が射影と可換なので像は可除である。逆に各成分の可除部分群の直和は、有限個の非零成分ごとに割り算をすれば可除である。これで各素数成分の根基の等式から全体の等式が従う。商への降下は、代表を $x+u,y+w$（$u,w$ は根基）に変えたとき増える三項 $b(u,y),b(x,w),b(u,w)$ がすべて零であることから確認できる。商で全ての相手に対して値が零なら元は根基に属するので商では零となる。

一般のアーベル多様体 $A$（射影的な代数群の高次元版）では相手は双対アーベル多様体 $A^\vee$ である。主偏極とはこの双対への同型を与える偏極（豊富な因子から幾何学的に得られる写像）である。主偏極だけでは誘導された自己ペアリングの交代性は保証されない。偏極が $F$ 上の因子から来ることは十分条件で、楕円曲線では有理原点の因子がそれを与える。一般の主偏極の場合には反対称性はあっても2で消える自己との値が残り得る（同文献 §5–6）。本講の平方数の結論を一般の主偏極へ無条件に拡張しない。

## 4. 有限完全交代ペアリングから平方数を導く

有限可換群 $B$ に対し指標群 $B^*=\operatorname{Hom}(B,\mathbb Q/\mathbb Z)$ は加法的な指標全体の群である。完全とは $x\mapsto b(x,-)$ と $y\mapsto b(-,y)$ がともに $B$ から $B^*$ への同型となることをいう。ここで $-$ は指標の引数を動かす位置である。[ペアリングの根基と交代性](#def-gco8-radical) の左右根基はそれぞれこの写像の核だから、有限可換群の場合、非退化なら完全である。実際、左側から指標群への写像は単射であり、指標群の位数は元の群の位数と等しい（[完全ペアリングの直交補の位数と二重直交補](../GCO5/index.md#thm-gco5-annihilator-size) の指標群の議論）。有限集合の同位数の単射は全射である。右側も同じ理由で同型となる。

<a id="thm-gco8-square"></a>

<!-- formal-statement-start -->
> **定理（有限完全交代ペアリングの位数平方性）**
>
> 有限可換群 $B$ が完全交代ペアリング $b:B\times B\to\mathbb Q/\mathbb Z$ を持つなら、$B$ は同じ位数の巡回群二つずつの直和に分解され、特に $|B|$ は平方数となる。
<!-- formal-statement-end -->

見取り図：最大位数の元を一つ選び、その元を完全に検出する相手を見つける。二元が生成する部分群は非退化で、残りの直交補を分離できる。

<!-- proof-start -->
### 証明

$B=0$ なら位数1で空の直和とする。そうでない場合、[有限生成Abel群の構造定理](../../MOD/MOD2/index.md#thm-mod2-fg-abelian) による有限可換群の巡回群分解から、全ての元の位数の最小公倍数である群の指数 $n$ を位数に持つ元 $x$ が取れる（各素数の最大のべき位数の元を足せば、その位数はそれらの互いに素な位数の積となる）。

完全性で $x\mapsto b(x,-)$ は同型なので、指標 $b(x,-)$ も位数 $n$ を持つ。

値域の像は $(1/n)\mathbb Z/\mathbb Z$ の部分群であり、この指標の位数が $n$ であることから像の位数も $n$。

従って $b(x,y)=1/n+\mathbb Z$ となる $y$ が存在する。

$y$ の位数は $n$ の約数である一方、$b(x,y)$ の位数 $n$ の倍数でもあるのでちょうど $n$ となる。

$ax+cy=0$ と仮定して $y$ とペアを取ると $a/n=0$、$x$ と取ると $-c/n=0$。よって $n$ は $a,c$ の両方を割る。この逆も成立するので $H=\langle x,y\rangle\simeq(\mathbb Z/n\mathbb Z)^2$。同じ計算は $H$ に制限したペアリングの根基が零であることも示す。

任意の $z\in B$ について、$b(z,y)=a/n$、$b(z,x)=-c/n$（いずれも整数を法とする）となる整数 $a,c$ を取る。これは $nx=ny=0$ なので可能である。$z_0=z-ax-cy$ とすると

$$
b(z_0,y)=a/n-a/n=0,
$$
$$
b(z_0,x)=-c/n+c/n=0.
$$

従って $z_0\in H^\perp$（[有限群のペアリングに関する直交補](../GCO5/index.md#def-gco5-annihilator)）。$H\cap H^\perp=0$ だから $B=H\oplus H^\perp$。$H^\perp$ 内で全ての $H^\perp$ と直交する元は $H$ とも直交するので、$B$ 全体と直交し零になる。よって残りにも完全交代ペアリングがある。

$|H|=n^2>1$ なので直交補の位数は小さくなる。この手順を有限回反復して同位数の巡回群の対の直和を得る。各対の位数が平方数だから全体の位数も平方数である。
<!-- proof-end -->

例えば位数36の有限群なら、$(\mathbb Z/6\mathbb Z)^2$ は $(aw-cu)/6$ で完全交代ペアリングを持つが、$\mathbb Z/36\mathbb Z$ は生成元 $g$ について $b(ag,cg)=acb(g,g)=0$ となるため完全交代ペアリングを持てない。平方位数は必要条件であり十分条件ではない。

<a id="cor-gco8-sha-square"></a>

<!-- formal-statement-start -->
> **系（有限なTate–Shafarevich群の位数平方性）**
>
> 数体 $F$ 上の楕円曲線 $E$ について $\operatorname{Sha}(E/F)$ が有限なら、その位数は平方数である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

有限性から [最大可除部分群](#def-gco8-divisible) は零である。[楕円曲線のCassels–Tate双対性](#thm-gco8-ct) によりペアリングの左右根基は零。有限性を使って指標群への単射を同型にできるため完全であり、[有限完全交代ペアリングの位数平方性](#thm-gco8-square) が適用できる。
<!-- proof-end -->

さらに有限性の下では $D[p^j]$ の位数も平方数となる。巡回群 $\mathbb Z/n\mathbb Z$ の $p^j$ で消える部分は位数 $\gcd(n,p^j)$ で、各巡回群が対で現れるからである。ただし $D[p^j]$ 上の制限ペアリング自体が完全とは限らない。

## 5. BSDと解析的な問題への接続

Birch–Swinnerton-Dyer（BSD）の問題では、階数と $L(E,s)$ の中心での零点の位数との一致、およびTate–Shafarevich群の有限性と先頭係数の公式を扱う。本講が与えるのは算術側の構造的制約であり、零点の解析や有限性の証明ではない。解析的位数とは、中心 $s=1$ での展開において最初の非零係数が現れる次数である。例えば $L(E,s)=c(s-1)^2+\cdots$、$c\ne0$ なら解析的位数は2である。

有限性を仮定し、3-Selmer群の位数が81、$T[3]=0$ と分かった場合を考える。第1節の位数式は $|D[3]|=3^{4-r}$ を与え、第4節より指数 $4-r$ は非負の偶数である。従って階数候補は $0,2,4$ に絞られるが、一意には決まらない。この制約は有限性そのものも証明しない。

解析側で現れる局所データには [良い還元・悪い還元](../../EC/EC9/index.md#def-ec9-good-reduction) や [導手指数・導手](../../EC/EC9/index.md#def-ec9-conductor) がある。これらはどの素点で局所因子をどう扱うかを決める入口である。算術側の局所条件はGCO5–7の双対性を使って比較できるが、両側のデータを結び付ける先頭係数の等式には別の定理が必要となる。

RHP系列へは局所Galois条件と双対性の比較、岩澤理論へは [円分塔のp無限Selmer群](../../IWA/IWA18/index.md#def-iwa18-tower-selmer) の有限段と極限の区別を引き渡す。ゼータ関数・L関数の零点の位置を問う問題と、楕円曲線の有理点の階数や局所大域障害の有限性を問う問題は異なる。ここで得た平方数の制約から零点の位置は導かれない。

## 6. 演習と詳細解答

### GCO8-A01 有限段の位数

- Level: A

$E(F)$ の階数が2、$|T[5]|=5$、$|\operatorname{Sel}_5(E/F)|=3125$ であると仮定する。$|D[5]|$ を求めよ。

<!-- solution-start -->
**詳細解答。** [有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) の左端の位数は第1節の計算で $5^2\cdot5=125$。右端は中央の商だから $3125/125=25$。$D$ 全体についてはこの値だけでは分からない。
<!-- solution-end -->

### GCO8-A02 可除性の確認

- Level: A

$B=\mathbb Q/\mathbb Z$ と $C=\mathbb Z/9\mathbb Z$ の最大可除部分群を求めよ。

<!-- solution-start -->
**詳細解答。** [最大可除部分群](#def-gco8-divisible) の条件を確認する。任意の $a/b+\mathbb Z\in B$（$b>0$）と正整数 $m$ に対し $a/(bm)+\mathbb Z$ を $m$ 倍すれば元の類になる。従って $B_{\rm div}=B$。$C$ の任意の部分群は9倍で零になる。可除なら9倍が全射なのでその部分群は零群だけである。$C_{\rm div}=0$。
<!-- solution-end -->

### GCO8-A03 根基を計算する

- Level: A

$B=(\mathbb Z/6\mathbb Z)^2$ 上の $b((a,c),(u,w))=2(aw-cu)/6+\mathbb Z$ の根基を求めよ。

<!-- solution-start -->
**詳細解答。** 代表を6ずらした差は整数、双加法性は積の分配則、自己との値は零なので交代的である。[ペアリングの根基と交代性](#def-gco8-radical) に従い $(u,w)=(0,1),(1,0)$ を代入すると $2a/6,-2c/6$ が零となる条件は $3\mid a,3\mid c$。逆にその条件なら任意の $(u,w)$ に対して $2(aw-cu)/6$ は整数。左根基は $\{0,3\}^2$ で位数4、交代性から右根基も同じ。従って完全ではない。
<!-- solution-end -->

### GCO8-A04 反対称と交代の違い

- Level: A

$\mathbb Z/2\mathbb Z$ 上で $b(a,c)=ac/2+\mathbb Z$ が完全か、反対称か、交代的か判定せよ。

<!-- solution-start -->
**詳細解答。** 代表を2ずらした差は整数で、分配則により双加法的。生成元1に対し $b(1,1)=1/2+\mathbb Z\ne0$ だから根基は零であり、指標群への単射は位数2の群同士なので同型、完全である。$b(a,c)+b(c,a)=ac+\mathbb Z=0$ なので反対称的。一方 $b(1,1)\ne0$ なので交代的ではない。位数2が平方でないことは [有限完全交代ペアリングの位数平方性](#thm-gco8-square) に矛盾しない。
<!-- solution-end -->

### GCO8-B01 部分群とその直交補への分解を実行する

- Level: B

$B=(\mathbb Z/4\mathbb Z)^2\oplus(\mathbb Z/2\mathbb Z)^2$ 上のペアリングを
$$
b((a,c,d,e),(u,w,f,g))=(aw-cu)/4+(dg-ef)/2+\mathbb Z
$$
とする。$x=(1,0,0,0),y=(0,1,0,0)$ に対して $H=\langle x,y\rangle$ と $H^\perp$ を求め、$z=(3,2,1,1)$ を分解せよ。

<!-- solution-start -->
**詳細解答。** 各座標の法に従う代表変更は値を整数だけ変え、双加法的で自己との値は零である。第2節の [根基の定義](#def-gco8-radical) と同じく、任意の相手は四つの標準生成元の整数係数の和だから、各生成元との値だけを調べれば十分である。相手を第1、第2、第3、第4成分の生成元とすると順に $-c/4,a/4,-e/2,d/2$（整数を法とする）が得られる。これらが全て零なら各座標はその法で零なので根基は零、有限だから完全である。

[有限完全交代ペアリングの位数平方性](#thm-gco8-square) の証明の手順を用いる。$b(x,y)=1/4$、$H$ は最初の二成分全体で位数16。次の二つの値を調べる。

$$
b(z',y)=a'/4,\qquad b(z',x)=-c'/4.
$$

両方が零となる条件は最初の二成分が零である。従って

$$
H^\perp=0\oplus0\oplus(\mathbb Z/2\mathbb Z)^2.
$$

$z$ については $b(z,y)=3/4$、$b(z,x)=-2/4$ だから

$$
z-3x-2y=(0,0,1,1).
$$

位数は $16\cdot4=64=8^2$。
<!-- solution-end -->

### GCO8-B02 局所選択の変更

- Level: B

第3節の構成で、局所の $P_v,Q_v$ を $P'_v,Q'_v$ に変更し、$mQ'_v=P'_v$、$dP'_v=a_v$ とする。$c'_v-c_v$ の不変量が零になる理由を、Kummer像の直交性を入力として示せ。

<!-- solution-start -->
**詳細解答。** 

$$
d(P'_v-P_v)=a_v-a_v=0
$$

より $U=P'_v-P_v$ は $F_v$ 上の点である。$m(Q'_v-Q_v)=U$ だから [楕円曲線のKummer写像](../../IWA/IWA18/index.md#def-iwa18-kummer) の定義で

$$
r'_v-r_v=d(Q'_v-Q_v)
$$

は $U$ のKummer類を表す。$[b_v]$ も $y_v=0$ と [楕円曲線のKummer完全列](../../IWA/IWA18/index.md#thm-iwa18-kummer-exact) の局所版の完全性からKummer像の元である。二次余鎖の式を引くと

$$
c'_v-c_v=-(r'_v-r_v)\smile b_v.
$$

第3節で引用した局所Kummer像の自己直交性よりこのカップ積の不変量は零であり、負号を付けても零である。
<!-- solution-end -->

### GCO8-B03 有限な群の部分群に制限する

- Level: B

第2節の $(\mathbb Z/4\mathbb Z)^2$ 上の完全交代ペアリングを $B[2]$ に制限せよ。制限は完全か。位数平方性との関係を説明せよ。

<!-- solution-start -->
**詳細解答。** $B[2]=\{0,2\}^2$ の元は $(2a,2c)$（$a,c\in\{0,1\}$）。相手も $(2u,2w)$ とすると値は $(4aw-4cu)/4+\mathbb Z=0$。全ての元が根基となるので制限は完全でない。それでも位数4は平方数である。これは [有限完全交代ペアリングの位数平方性](#thm-gco8-square) による元の群の巡回群の対の分解から説明できるのであり、部分群の制限ペアリングの完全性からではない。
<!-- solution-end -->

### GCO8-B04 有限性を誤って推論しない

- Level: B

$D_0=\mathbb Z[1/3]/\mathbb Z$ とし、その上の任意の双加法写像 $D_0\times D_0\to\mathbb Q/\mathbb Z$ が零であることを示せ。全ての $D_0[3^j]$ の位数と $D_0$ の有限性も判定せよ。

<!-- solution-start -->
**詳細解答。** 第2節の [最大可除部分群](#def-gco8-divisible) の直接例から $D_0$ は可除。

任意の $y$ はある $3^j$ 倍で零となる。

任意の $x$ について $3^jz=x$ を解けば双加法性から $b(x,y)=b(z,3^jy)=0$。

従ってペアリングは零である。

$D_0[3^j]$ は $3^{-j}\mathbb Z/\mathbb Z$ なので位数 $3^j$。

一方、元 $1/3^j+\mathbb Z$ の位数は $3^j$ と無制限に増えるので $D_0$ は無限。

可除部分群を除いた商が零でも元の群の有限性は結論できない。
<!-- solution-end -->

### GCO8-C01 階数候補と有限段の整合性

- Level: C

楕円曲線 $E/F$ について $|T[3]|=1$、$|\operatorname{Sel}_3(E/F)|=3^4$、$|\operatorname{Sel}_9(E/F)|=3^6$ と仮定する。さらに $D$ の有限性を仮定して、階数候補と $D[3],D[9]$ の位数を決めよ。各候補が有限完全交代群の3-primary成分の模型として実現可能かも調べよ。

<!-- solution-start -->
**詳細解答。** $T[3]=0$ なら $T[9]=0$。実際 $9t=0$ なら $3t\in T[3]=0$ で、さらに $t\in T[3]=0$。[有限係数Selmer完全列](../../IWA/IWA18/index.md#thm-iwa18-selmer-exact) の位数式を $n=3,9$ に適用して
$$
|D[3]|=3^{4-r},\qquad |D[9]|=3^{6-2r}.
$$
$D[3]\subseteq D[9]$ だから $4-r\le6-2r$、すなわち $r\le2$。また有限性と [楕円曲線のCassels–Tate双対性](#thm-gco8-ct)、[有限完全交代ペアリングの位数平方性](#thm-gco8-square) による巡回群の対の分解から $4-r$ は偶数でなければならない。非負の階数の候補は $r=0,2$。

$r=0$ なら位数は $3^4,3^6$。$(\mathbb Z/3\mathbb Z)^2\oplus(\mathbb Z/9\mathbb Z)^2$ では3で消える部分の位数は $3^2\cdot3^2=3^4$、9で消える部分の位数は $3^2\cdot9^2=3^6$。各対に分母3または9の第2節と同じ交代ペアリングを置けば完全である。

$r=2$ なら両方 $3^2$。$(\mathbb Z/3\mathbb Z)^2$ に分母3の完全交代ペアリングを置けば位数条件を満たす。従って群論的条件だけではどちらの階数も除けない。これらは群の模型であり、指定データを持つ楕円曲線の実在を証明してはいない。また有限性の仮定を外しても位数式と包含は使えるが、平方性による絞り込みには別途根基の制御が必要である。
<!-- solution-end -->

## 7. 系列のまとめ

GCO1–3で連続コホモロジーの計算、GCO4–5で局所Brauer不変量と双対性、GCO6–7で大域局所化とSelmer条件の比較を学んだ。本講では有限段の情報をTate–Shafarevich群の構造へ接続した。算術の双対定理が保証する根基の等式と、有限群論で証明できる平方性を分けておくことが、BSDや後続の解析理論を学ぶ際の重要な準備である。
