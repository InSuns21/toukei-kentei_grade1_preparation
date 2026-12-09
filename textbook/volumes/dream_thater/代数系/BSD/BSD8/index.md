# BSD8 Tate module・Weil pairing・局所Galois表現

## 1. 有限位数点を一段ずつつなぐ

有限体上の点数は [EC7の有理点とFrobenius固定点](../../EC/EC7/index.md#thm-ec7-fixed-points) で数えました。今回は点数を作る Frobenius を、二次元の行列として読む方法を作ります。一つの素数の冪で消える点だけでは整数のトレースを復元できませんが、全ての冪を矛盾なくつなげれば $\ell$ 進整数の行列が得られます。

体 $K$（標数0も許す）の標数と異なる素数 $\ell$ を固定し、分離閉包を $K^{\mathrm{sep}}$ とします。楕円曲線 $E/K$ の原点を $O$、点 $P$ の整数 $m$ 倍を $[m]P$ と書きます。$n$ は1以上の整数です。[n-torsion](../../EC/EC4/index.md#def-ec4-torsion) の定義により

$$
E[\ell^n]=\{P\in E(K^{\mathrm{sep}}):[\ell^n]P=O\}.
$$

[標数とtorsionの構造](../../EC/EC4/index.md#thm-ec4-torsion-structure) より、この群は $(\mathbb Z/\ell^n\mathbb Z)^2$ と同型です。標数と互いに素な倍数写像は [倍数写像の次数と分離性](../../EC/EC4/index.md#thm-ec4-multiplication-degree) により分離的で、各ねじれ点の座標は分離閉包内にあります。

$n+1$ 段の点を $\ell$ 倍すると $n$ 段の点になります。実際、$[\ell^n]([\ell]P)=[\ell^{n+1}]P=O$ です。この写像の核は $E[\ell]$ で位数 $\ell^2$ なので、像の位数は $\ell^{2(n+1)}/\ell^2=\ell^{2n}$。従って像は $E[\ell^n]$ 全体です。

各段を独立に選ぶのでなく、前の段へ戻る条件を課します。この互換な列全体を逆極限（記号 $\varprojlim$）と呼びます。係数環 $\mathbb Z_\ell$ は [進整数の有限商](../../IWA/IWA1/index.md#prop-iwa1-residue-quotients) と同じく、$a_{n+1}\equiv a_n\pmod{\ell^n}$ を満たす互換な剰余類 $a_n\in\mathbb Z/\ell^n\mathbb Z$ の列として扱います。整数倍が各段で定まるため、これらの係数列で点の列に作用できます。

<a id="def-bsd8-tate-module"></a>

<!-- formal-statement-start -->
> **定義（Tate加群）**
> 標数と異なる素数 $\ell$ に対して、楕円曲線 $E/K$ の $\ell$ 進Tate加群を

$$
T_\ell E=\varprojlim_{n\ge1} E[\ell^n]
=\{(P_n)_{n\ge1}:P_n\in E[\ell^n],\ [\ell]P_{n+1}=P_n\}
$$

> と定める。ここで $E[\ell^n]$ は $K^{\mathrm{sep}}$ 上の点からなる。遷移写像は倍数写像 $[\ell]$ とする。加法は成分ごと、$\mathbb Z_\ell$ の元 $a=(a_n)_n$ の作用は $a(P_n)_n=([a_n]P_n)_n$ とする。
<!-- formal-statement-end -->

作用が定義できるのは、剰余類の代表を変えても $[\ell^n]P_n=O$ なので $[a_n]P_n$ が変わらず、また

$$
[\ell][a_{n+1}]P_{n+1}
=[a_{n+1}]P_n=[a_n]P_n
$$

となるからです。最後の等号に $a_{n+1}\equiv a_n\pmod{\ell^n}$ を使いました。加法や係数の積についての加群の公理は各段の整数倍の公理から成分ごとに従います。位相は各有限段を離散とした積位相の部分位相とし、有限個の成分を固定する条件で近傍を作ります。

<!-- definition-example-start: def-bsd8-tate-module -->
**定義の確認**。複素格子 $\Lambda=\mathbb Z+i\mathbb Z$ に対応する曲線を考えます。[複素一様化](../../EC/EC3/index.md#thm-ec3-converse-uniformization) で $E(\mathbb C)=\mathbb C/\Lambda$ と表示します。

$\ell=2$ とし、$P_n=1/2^n+\Lambda$ と置きます。$2^nP_n=1+\Lambda=O$ であり、$2P_{n+1}=P_n$ です。従って列は $T_2E$ の元です。

係数 $a=-1$ の剰余は $a_n=2^n-1$ で、$[a_n]P_n=-P_n$ となります。

これに対して全ての段で $P_n=1/2+\Lambda$ と固定した列は $2P_2=O\ne P_1$ なので元になりません。
<!-- definition-example-end -->

<a id="thm-bsd8-tate-rank"></a>

<!-- formal-statement-start -->
> **定理（Tate加群の階数と有限商）**
> $\operatorname{char}K\ne\ell$ とする。このとき $T_\ell E$ は階数2の自由 $\mathbb Z_\ell$ 加群であり、第 $n$ 成分への射影は次の同型を誘導する。

$$
T_\ell E/\ell^nT_\ell E \simeq E[\ell^n].
$$
<!-- formal-statement-end -->

### 証明の見取り図

最初の段で選んだ基底を全ての段へ持ち上げます。持ち上げた二点が本当に基底になることを、関係式を下の段に移すことで確かめます。

<!-- proof-start -->
### 証明

$E[\ell]$ の基底 $U_1,V_1$ を選びます。遷移写像の全射性より、$[\ell]U_{n+1}=U_n,\ [\ell]V_{n+1}=V_n$ と逐次選べます。

$U_n,V_n$ が基底であると仮定し、

$$
[a]U_{n+1}+[b]V_{n+1}=O
$$

とします。$\ell$ 倍して第 $n$ 段に移せば $a,b$ は $\ell^n$ の倍数です。$a=\ell^nc,\ b=\ell^nd$ と書くと、元の関係は

$$
[c]U_1+[d]V_1=O
$$

です。第1段の基底性より $\ell\mid c,d$。従って $\ell^{n+1}\mid a,b$ であり、二点の張る群は $\ell^{2(n+1)}$ 個の元を持ちます。[標数とtorsionの構造](../../EC/EC4/index.md#thm-ec4-torsion-structure) による全体の位数と等しいので基底です。帰納法が閉じます。

任意の互換列 $(P_n)_n$ を $P_n=[a_n]U_n+[b_n]V_n$ と一意に表示します。遷移写像と基底の一意性から $a_{n+1}\equiv a_n,\ b_{n+1}\equiv b_n\pmod{\ell^n}$。従って係数列は二つの進整数を与えます。逆にその二つの進整数から互換列を構成できるので、$T_\ell E\simeq\mathbb Z_\ell^2$ です。

第 $n$ 成分への射影はこの表示で係数を $\ell^n$ で割った剰余へ移す写像です。全射であり、核は両係数が $\ell^n$ の倍数である列、すなわち $\ell^nT_\ell E$ です。
<!-- proof-end -->

複素格子の例なら $V_n=i/2^n+\Lambda$ と取れます。$U_n,V_n$ の任意の整数係数線形結合が原点になるには実部と虚部がともに整数である必要があり、係数はともに $2^n$ の倍数です。従って全段の基底が見えます。

## 2. Galois作用を行列にする

$G_K=\operatorname{Gal}(K^{\mathrm{sep}}/K)$ は点の座標に作用します。曲線の方程式と群則は $K$ 上で定義されているので、$\sigma(P+Q)=\sigma P+\sigma Q$、$\sigma O=O$ です。従って各 $E[\ell^n]$ を保ちます。

有限段では [離散連続Galois加群](../../GCO/GCO1/index.md#def-gco1-discrete-module) として扱えます。全点の座標を生成する有限分離拡大を取れば、これらの点を同時に固定する開部分群が得られます。次にその有限段の作用を互換に並べます。[Tate加群の階数と有限商](#thm-bsd8-tate-rank) により互換基底 $U,V$ を一組固定できます。$\sigma U=aU+cV,\ \sigma V=bU+dV$ と書けば、任意の係数 $x,y\in\mathbb Z_\ell$ に対し

$$
\sigma(xU+yV)=(ax+by)U+(cx+dy)V.
$$

従って作用を係数列で表す行列は $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ です。逆の作用 $\sigma^{-1}$ も同じ係数環上で表せるので、行列は可逆です。可逆な二行二列の行列全体を $\operatorname{GL}_2(\mathbb Z_\ell)$ と書き、有限段への還元で位相を定めます。

<a id="def-bsd8-galois-representation"></a>

<!-- formal-statement-start -->
> **定義（Tate加群のGalois表現）**
> $\operatorname{char}K\ne\ell$ とし、Tate加群の元への作用を

$$
\rho_{E,\ell}(\sigma)(P_n)_n=(\sigma P_n)_n
$$

> と定める。この作用を基底で表した連続準同型を

$$
\rho_{E,\ell}:G_K\longrightarrow\operatorname{GL}_2(\mathbb Z_\ell)
$$

> と呼ぶ。行列は基底ベクトルの像を列に並べる約束とする。
<!-- formal-statement-end -->

$\sigma[\ell]P=[\ell]\sigma P$ なので作用後も互換列です。$\sigma^{-1}$ が逆写像を与え、加法と進整数作用を保ちます。任意の互換列に対し $\sigma(\tau P_n)=(\sigma\tau)P_n$ なので $\rho_{E,\ell}(\sigma\tau)=\rho_{E,\ell}(\sigma)\rho_{E,\ell}(\tau)$ です。各段の行列は次の段を法 $\ell^n$ で還元した行列に一致するため、有限段の核が開であることから逆極限の作用も連続です。基底を変えれば全行列が同時に共役変換され、トレースと行列式は変わりません。

<!-- definition-example-start: def-bsd8-galois-representation -->
**定義の確認**。先ほどの複素格子の曲線を実数上で取り、複素共役が $z+\Lambda\mapsto\bar z+\Lambda$ となる一様化を使います。$U_n=1/2^n+\Lambda,\ V_n=i/2^n+\Lambda$ なら共役は $U_n$ を固定し、$V_n$ を $-V_n$ に写します。両方とも遷移条件を保つので全段に同時に作用します。従って複素共役の行列は $\operatorname{diag}(1,-1)$ で、その二乗は恒等行列、逆行列も自身です。有限段では係数を法 $2^n$ で還元します。$G_{\mathbb R}$ は二元の有限離散群なので連続性も満たします。
<!-- definition-example-end -->

有理数上の $E:y^2=x^3-2x$ の第1段 $\ell=2$ を見ましょう。$P=(0,0),\ Q=(\sqrt2,0)$ とします。$y=0$ の三点は自分自身の逆元であり、[割線・接線による加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) で直線 $y=0$ 上の三点の和が $O$ なので、第三の点は $P+Q=(-\sqrt2,0)$ です。相異なる二つの非零点 $P,Q$ が基底です。$\sqrt2$ を $-\sqrt2$ に送る自己同型の行列は

$$
\begin{pmatrix}1&1\\0&1\end{pmatrix}\quad(\bmod\ 2).
$$

ここで行列式は1です。有限段が自明であっても全段が自明とは限りません。先ほどの複素共役の例で法2と法4を比較すると、$-1\equiv1\pmod2$ だが $-1\not\equiv1\pmod4$ です。

## 3. Weilペアリング：基底を選ばず行列式を読む

二次元の加群には行列式があります。しかし任意の基底を選んだ数値の行列式だけでは、点を動かす自己同型が1の冪根をどう動かすか分かりません。点二つから1の冪根を作る、曲線自身に由来する写像を構成します。

以下では $m\ge2$、$\operatorname{char}K\nmid m$ とし、必要な因子計算は代数閉包上で行います。分離閉包の自己同型は代数閉包に一意に延長されます。[1のn乗根のGalois加群](../../GCO/GCO4/index.md#def-gco4-roots) と同じく $\mu_m=\{\zeta:\zeta^m=1\}$ と書きます。

[有理関数と位数](../../EC/EC4/index.md#def-ec4-rational-function) の記法を用います。$(P)$ は点 $P$ を係数1で含む因子、$\operatorname{div}(g)$ は非零有理関数 $g$ の零点・極を位数付きで記録した主因子です。$[m]^*$ は点因子を倍数写像 $[m]$ の逆像（重複度付きの和）へ移す引き戻しです。関数の合成について $\operatorname{div}(h\circ[m])=[m]^*\operatorname{div}(h)$ が成り立ちます。局所座標で位数が写像の重複度倍になるためです。

$T\in E[m]$ に対し、点因子の差 $D_T=(T)-(O)$ を作ります。[次数0の因子と群の点](../../EC/EC4/index.md#lem-ec4-divisor-sum) より $mD_T$ は主因子です。さらに引き戻しも主因子になることを確認します。

実際、$[m]R=T$ を満たす点 $R$ を一つ取ると、逆像はそれぞれ

$$
[m]^{-1}(T)=R+E[m],\qquad [m]^{-1}(O)=E[m]
$$

です。

[倍数写像の次数と分離性](../../EC/EC4/index.md#thm-ec4-multiplication-degree) と [標数とtorsionの構造](../../EC/EC4/index.md#thm-ec4-torsion-structure) により、両繊維は重複度1の $m^2$ 点からなります。実際、平行移動で全ての繊維を移せるので各点の重複度は同じであり、全次数と点数が一致します。

因子の次数は0で、群則による点の和の差は

$$
\sum_{A\in E[m]}(R+A)-\sum_{A\in E[m]}A
=[m^2]R=[m]T=O.
$$

従って再び [次数0の因子と群の点](../../EC/EC4/index.md#lem-ec4-divisor-sum) を適用できます。

従って零でない有理関数 $g_T$ を

$$
\operatorname{div}(g_T)=[m]^*D_T
$$

となるよう取れます。$g_T$ は非零定数倍を除き一意です。

<a id="def-bsd8-weil-pairing"></a>

<!-- formal-statement-start -->
> **定義（Weilペアリング）**
> 標数が $m$ を割らない体上の楕円曲線を考える。$m\ge2$、$S,T\in E[m]$ とし、代数閉包上で次を満たす非零有理関数 $g_T$ を取る。

$$
\operatorname{div}(g_T)=[m]^*((T)-(O)).
$$

> このとき

$$
e_m(S,T)=\frac{g_T(X+S)}{g_T(X)}
$$

> と定める。$X$ は分子と分母がともに有限かつ非零となる任意の点とする。
<!-- formal-statement-end -->

$S$ で平行移動しても $[m](X+S)=[m]X$ なので $g_T(X+S)$ と $g_T(X)$ の因子は同じです。その商は零も極も持たず定数になります。$g_T$ を定数倍しても商は変わりません。$S$ を $m$ 回加えると元の点 $X$ へ戻るため、その定数の $m$ 乗は1です。これで値が $\mu_m$ に入り、定義が選択に依存しないことまで分かりました。

<!-- definition-example-start: def-bsd8-weil-pairing -->
**定義の確認**。$T=O$ なら $D_O=0$ なので $g_O=1$ を取れ、任意の $S$ に対し $e_m(S,O)=1\in\mu_m$ です。

非自明な例として標数0の体 $\mathbb C$ 上で次の曲線と点を取ります。

$$
E:y^2=x^3-x,\qquad m=2,\qquad T=(0,0),\qquad S=(1,0).
$$

$X=(x,y)$ は計算用に動かす曲線上の点で、点の加法 $X+S$ の座標を $(x',y')$ と書きます（プライムは微分ではありません）。

$y\ne0$ の一般点で曲線式を $x$ について微分し、接線の傾き $s$ を求めます。

$$
2y\frac{dy}{dx}=3x^2-1,\qquad s=\frac{dy}{dx}=\frac{3x^2-1}{2y}.
$$

[割線・接線による加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) により $x([2]X)=s^2-2x$ なので

$$
x([2]X)
=\frac{(3x^2-1)^2-8x^2(x^2-1)}{4y^2}
=\frac{(x^2+1)^2}{4y^2}
=\left(\frac{x^2+1}{2y}\right)^2.
$$

$T$ では曲線式の $x$ 偏微分が非零なので $y$ が局所座標です。

$$
x=\frac{y^2}{x^2-1}
$$

の分母はその点で $-1$ となり、零点の位数は2です。この有限零点は一つだけです。

$O$ では [複素一様化の局所座標](../../EC/EC3/index.md#thm-ec3-group-uniformization) の $t=-x/y$ を使い、$x$ は2位の極を持ちます。従って $\operatorname{div}(x)=2D_T$ です。

上の平方の等式は曲線の有理関数の恒等式なので

$$
2\operatorname{div}\left(\frac{x^2+1}{2y}\right)
=\operatorname{div}(x\circ[2])
=2[2]^*D_T.
$$

因子は整数係数の形式和なので2を消去でき、$g_T=(x^2+1)/(2y)$ が [Weilペアリングの定義](#def-bsd8-weil-pairing) の条件を満たすことが確認できます。

$S$ による加法では $x\ne1$ の一般点で割線の傾きが $y/(x-1)$ です。[割線・接線による加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) の式

$$
x'=s^2-x-1,\qquad y'=-y+s(x-x')
$$

に割線の傾き $s=y/(x-1)$ を代入し、曲線式を使うと

$$
x'=\frac{x+1}{x-1},\qquad y'=-\frac{2y}{(x-1)^2}.
$$

実際、$x'=y^2/(x-1)^2-x-1=(x+1)/(x-1)$ であり、$x-x'=(x^2-2x-1)/(x-1)$ を $y'$ に代入すると上の式を得ます。さらに

$$
g_T(X+S)=
\frac{(x+1)^2+(x-1)^2}{(x-1)^2}\frac{(x-1)^2}{-4y}
=-\frac{x^2+1}{2y}=-g_T(X).
$$

商は $-1\in\mu_2$ で、例えば $x=2,\ y=\sqrt6$ では両方の値が有限かつ非零です。計算を $g_T$ の定数倍で行っても答えは変わりません。
<!-- definition-example-end -->

ここで積を使う双線形性とは、各変数の加法を値の乗法に送る性質です。通常の線形代数の数値を値とする双線形形式とは異なり、値の群 $\mu_m$ の演算は乗法、単位元は1です。従って交代性は $e_m(S,S)=1$、非退化性は全ての $T$ に対し値が1となる $S$ は $O$ だけという性質です。単なる基底依存の行列式と違い、Galois作用は値の根にも作用します。

<a id="thm-bsd8-weil-properties"></a>

<!-- formal-statement-start -->
> **定理（Weilペアリングの性質）**
> $\operatorname{char}K\nmid m$ とする。$e_m:E[m]\times E[m]\to\mu_m$ は双線形・交代・非退化であり、任意の $\sigma\in G_K$ に対して

$$
e_m(\sigma S,\sigma T)=\sigma(e_m(S,T))
$$

> が成り立つ。また $a,b\ge1$、$\operatorname{char}K\nmid ab$、$S,T\in E[ab]$ に対し

$$
e_b([a]S,[a]T)=e_{ab}(S,T)^a
$$

> が成り立つ（$e_1$ は自明な写像とする）。
<!-- formal-statement-end -->

### 証明の見取り図

第1変数の加法は平行移動の合成です。第2変数の加法は因子の加法へ帰着します。非退化性は平行移動で不変な関数が下の曲線に降りることを使い、交代性は一点が生成する巡回群による商を使います。互換性は二種類の引き戻し因子を比較して示します。

<!-- proof-start -->
### 証明

**第1変数。** $S,S'\in E[m]$ に対して、商を途中の $g_T(X+S')$ で分ければ

$$
\frac{g_T(X+S'+S)}{g_T(X)}
=\frac{g_T(X+S'+S)}{g_T(X+S')}
 \frac{g_T(X+S')}{g_T(X)}
=e_m(S,T)e_m(S',T).
$$

**第2変数。** [次数0の因子と群の点](../../EC/EC4/index.md#lem-ec4-divisor-sum) より $D_{T+T'}-D_T-D_{T'}$ は主因子です。これを $\operatorname{div}(h)$ と置くと、因子の一致から

$$
g_{T+T'}=c\,g_Tg_{T'}(h\circ[m])
$$

となる非零定数 $c$ が存在します。$X$ と $X+S$ での商を取り、$[m](X+S)=[m]X$ を使うと $h$ と $c$ が消え、$e_m(S,T+T')=e_m(S,T)e_m(S,T')$ を得ます。

**非退化性。** まず全ての $S$ に対し $e_m(S,T)=1$ と仮定します。これは $g_T$ が全ての $E[m]$ の平行移動で不変ということです。

代数閉包を $\bar K$ と書きます。[倍数写像の次数と分離性](../../EC/EC4/index.md#thm-ec4-multiplication-degree) より、関数体の拡大 $\bar K(E)/[m]^*\bar K(E)$ は分離次数 $m^2$ で、相異なる $m^2$ 個の平行移動が下の関数体を固定します。

従って拡大はGalois拡大であり、固定体は $[m]^*\bar K(E)$ です。$g_T=h\circ[m]$ と書けるので

$$
[m]^*\operatorname{div}(h)=[m]^*D_T.
$$

引き戻しは点の逆像が空でなく互いに素であるため因子上で単射です。$\operatorname{div}(h)=D_T$ となり、[次数0の因子と群の点](../../EC/EC4/index.md#lem-ec4-divisor-sum) より $T=O$ です。

**交代性。** $T$ の位数を $d$ とします。$d\mid m$ です。Silverman, III.4, Corollary 4.12 では、標数と互いに素な位数の有限部分群 $H$ に対し、核が $H$ の分離的同種写像

$$
\pi:E\to E/H
$$

が存在し、次数は $\#H$ であることが示されています。ここではこの存在結果を引用し、$H=\langle T\rangle$ とします。

$[m]$ は $\pi$ を経由して $\psi:E/H\to E$ と分解されます。実際、$H$ の平行移動は $[m]$ を不変にします。次数 $d$ の商写像の関数体の像は $H$ の固定体なので、倍数写像の座標関数はその固定体に入ります。

$\psi$ は分離的で、その次数は $m^2/d$ です。

$[m]R=T$ とすると $\psi(\pi R)=T$。従って $\psi^{-1}(T)=\pi R+\ker\psi$ です。$\psi^*D_T$ の次数は0、点の和は

$$
[m^2/d]\pi R=[m/d]\pi([m]R)=[m/d]\pi T=O.
$$

[次数0の因子と群の点](../../EC/EC4/index.md#lem-ec4-divisor-sum) を商曲線に適用すると $\psi^*D_T=\operatorname{div}(h)$ と書けます。$\pi$ で引き戻すと $g_T=c(h\circ\pi)$ です。$\pi(X+T)=\pi X$ なので $e_m(T,T)=1$ を得ます。双線形性から $1=e_m(S+T,S+T)=e_m(S,T)e_m(T,S)$ であり、非退化性は第1変数にも従います。

**Galois作用との両立。** $[m]$ と加法は $K$ 上で定義されるので、$\sigma(g_T)$ の因子は $[m]^*D_{\sigma T}$ です。従って $\sigma(g_T)$ は $g_{\sigma T}$ の非零定数倍です。商では定数倍が消え、$X$ を $\sigma X$ へ移して $e_m(\sigma S,\sigma T)=\sigma e_m(S,T)$ を得ます。

**段の両立。** $T'=[a]T$ と置きます。$aD_T-D_{T'}$ は次数0で点の和が $[a]T-T'=O$ なので、[次数0の因子と群の点](../../EC/EC4/index.md#lem-ec4-divisor-sum) によりある $h$ の主因子です。ここでは $b\ge2$ とし、$g_T$ を $ab$ 段の関数、$g_{T'}$ を $b$ 段の関数とします（同じ記号でも対応する倍数写像が違います）。$[b]\circ[a]=[ab]$ なので

$$
\operatorname{div}\left(\frac{g_T^a}{g_{T'}\circ[a]}\right)
=[ab]^*(aD_T-D_{T'}).
$$

従って $g_T^a=c(g_{T'}\circ[a])(h\circ[ab])$ と書けます。$X+S$ と $X$ での商を取れば $h\circ[ab]$ が消えます。残る商は $g_{T'}([a]X+[a]S)/g_{T'}([a]X)$ なので主張を得ます。$b=1$ なら $e_{ab}^a=e_a^a=1$ です。
<!-- proof-end -->

[Weilペアリングの性質](#thm-bsd8-weil-properties) により、任意の基底 $U,V$ に対し $\zeta=e_m(U,V)$ は原始 $m$ 乗根になります。もし位数が $d<m$ なら、双線形性と交代性より $[d]U$ は全ての $[a]U+[b]V$ と値1を与えます。非退化性により $[d]U=O$ となりますが、$U$ の位数が $m$ なので矛盾です。

この両立式を $a=\ell,\ b=\ell^n$ に適用すると、Tate加群の二つの元 $U=(U_n)_n,V=(V_n)_n$ に対し

$$
\big(e_{\ell^n}(U_n,V_n)\big)_{n\ge1}\in\varprojlim_n\mu_{\ell^n}
$$

となります。右辺の遷移写像は $\ell$ 乗です。これがTate加群上のペアリングで、値は単なる進整数ではなく互換な1の冪根の列です。

第2節の複素共役の例では、位数が4の1の冪根（原始4乗根）$i$ は $-i$ に移ります。これは指数 $-1$ の作用であり、共役の行列式 $-1$ と一致します。

## 4. 行列式は円分指標になる

1の冪根への作用を指数で記録します。各段で原始 $\ell^n$ 乗根 $\zeta_n$（位数が $\ell^n$ の根）を取り、$\zeta_{n+1}^{\ell}=\zeta_n$ と互換に選びます。これは前節の互換基底のペアリングの値でも構成できます。$\sigma$ は原始根を原始根へ送るので、$\sigma(\zeta_n)=\zeta_n^{c_n(\sigma)}$ となる指数は法 $\ell^n$ の単元です。

<a id="def-bsd8-cyclotomic-character"></a>

<!-- formal-statement-start -->
> **定義（円分指標）**
> $\operatorname{char}K\ne\ell$ とする。1の $\ell^n$ 乗根のGalois作用を表す指数 $c_n(\sigma)$ に対し

$$
\chi_\ell(\sigma)=(c_n(\sigma))_{n\ge1}
\in\mathbb Z_\ell^\times
$$

> を $\ell$ 進円分指標という。
<!-- formal-statement-end -->

原始根を $\zeta_n^u$（$u$ は単元）へ変えても、$\sigma(\zeta_n^u)=(\zeta_n^u)^{c_n(\sigma)}$ なので指数は不変です。$\sigma(\zeta_{n+1})=\zeta_{n+1}^{c_{n+1}(\sigma)}$ の両辺の $\ell$ 乗を取ると

$$
\sigma(\zeta_n)=\zeta_n^{c_{n+1}(\sigma)}
=\zeta_n^{c_n(\sigma)}.
$$

$\zeta_n$ の位数から $c_{n+1}(\sigma)\equiv c_n(\sigma)\pmod{\ell^n}$ です。作用の合成では $\sigma(\tau\zeta_n)=\zeta_n^{c_n(\sigma)c_n(\tau)}$ となり、各有限段の核が開なので連続準同型です。

<!-- definition-example-start: def-bsd8-cyclotomic-character -->
**定義の確認**。$K=\mathbb R,\ \ell=2$ とし、$\zeta_n=\exp(2\pi i/2^n)$ と取ります。複素共役では $\bar\zeta_n=\zeta_n^{-1}$。指数は $2^n-1$ で各段の単元になり、互換条件も $2^{n+1}-1\equiv2^n-1\pmod{2^n}$ を満たします。従って $\chi_2$ の複素共役での値は $-1$ です。
<!-- definition-example-end -->

<a id="thm-bsd8-determinant"></a>

<!-- formal-statement-start -->
> **定理（Galois表現の行列式と円分指標）**
> $\operatorname{char}K\ne\ell$ とし、楕円曲線 $E/K$ のTate加群の表現を考える。全ての $\sigma\in G_K$ に対し

$$
\det\rho_{E,\ell}(\sigma)=\chi_\ell(\sigma)
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

有限段の基底の像をペアリングに代入します。指数に二次の行列式が現れ、Galois作用との両立性がその値を円分指標と同定します。

<!-- proof-start -->
### 証明

$U,V$ を第 $n$ 段の基底とし、$\zeta=e_{\ell^n}(U,V)$ と置きます。上の議論より $\zeta$ は原始根です。列表示で $\sigma U=[a]U+[c]V,\ \sigma V=[b]U+[d]V$ とします。

[Weilペアリングの性質](#thm-bsd8-weil-properties) により

$$
e_{\ell^n}(\sigma U,\sigma V)
=e_{\ell^n}(U,U)^{ab}e_{\ell^n}(U,V)^{ad}
e_{\ell^n}(V,U)^{cb}e_{\ell^n}(V,V)^{cd}
=\zeta^{ad-bc}.
$$

他方、Galois作用との両立性からこの値は $\sigma(\zeta)=\zeta^{c_n(\sigma)}$ です。原始根の位数が $\ell^n$ であるため、指数は法 $\ell^n$ で一致します。よって全ての段で

$$
\det\rho_{E,\ell}(\sigma)\equiv c_n(\sigma)\pmod{\ell^n}.
$$

全ての剰余が一致する進整数は同じ元なので、結論を得ます。
<!-- proof-end -->

特に $E[\ell^n]$ の点が全て $K$ 上で有理なら、作用行列は恒等行列です。このとき $\chi_\ell$ の有限段が自明なので $\mu_{\ell^n}\subset K$ となります。逆向きには、行列式1の非自明な行列があるため一般には成立しません。

## 5. 良還元と局所Frobenius

ここから $K=\mathbb Q_p$ とし、$p$ と $\ell$ を区別します。有限局所拡大の [惰性群と剰余次数の完全列](../../ANF/ANF13/index.md#thm-anf13-inertia-exact) を全有限Galois拡大へ適用すると

$$
1\to I_p\to G_{\mathbb Q_p}\to
\operatorname{Gal}(\overline{\mathbb F}_p/\mathbb F_p)\to1
$$

を得ます。$I_p$ は全有限段で剰余体を固定する作用の群です。表現で $I_p$ の全ての元が恒等行列になるとき、その表現を非分岐ということにします。

[算術的 Frobenius](../../ANF/ANF15/index.md#def-anf15-arithmetic-frobenius) は剰余体で $x\mapsto x^p$ を行う元です。その持ち上げを $F_p$ と書きます。持ち上げの違いは $I_p$ の元なので、非分岐表現では行列が一意に定まります。

ここで [良い還元・悪い還元](../../EC/EC9/index.md#def-ec9-good-reduction) のうち良い還元に絞ります。滑らかな還元曲線を $\widetilde E/\mathbb F_p$ と書きます。

<a id="thm-bsd8-good-unramified"></a>

<!-- formal-statement-start -->
> **定理（良還元におけるTate加群の非分岐性）**
> $E/\mathbb Q_p$ は良い還元を持ち、$\ell\ne p$ とする。このとき還元写像は各 $n\ge1$ に対し

$$
E[\ell^n]\simeq\widetilde E[\ell^n]
$$

> を与え、遷移写像および剰余体へのGalois作用と両立する。特に $\rho_{E,\ell}$ は非分岐で、算術的 Frobenius の作用は還元曲線の $p$ 乗 Frobenius の作用に対応する。
<!-- formal-statement-end -->

これは良還元下の標数と互いに素なねじれ点の還元定理を引用しています（Silverman, VII.3, Proposition 3.1 および VII.7, Theorem 7.1）。根拠となる機構を記します。滑らかな整モデルの還元で群則が保たれ、原点近くの形式群では $\ell$ 倍の一次係数が単元 $\ell$ です。従って原点に還元される $\ell$ べき位数の非零点は存在せず、還元は単射です。両側の点の位数が $\ell^{2n}$ なので全射でもあります。還元は座標に対するGalois作用と両立するため、惰性群は還元先で恒等作用となり、単射性より元の点にも恒等作用です。厳密な整モデル・形式群の還元定理の証明は上記文献に委ねます。

$\ell=p$ では一次係数が単元でなくなり、特殊ファイバーの $p$ べきねじれ点の個数も一般には一致しません。従ってこの議論は使えません。

ここで [特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial) は線形代数の意味で使います。係数環を $\mathbb Z_\ell$ とし、二行二列の行列 $M$ に対しても同じ行列式 $\det(XI-M)$ を考えます。

<a id="thm-bsd8-frobenius-matrix"></a>

<!-- formal-statement-start -->
> **定理（良還元Frobenius行列の特性多項式）**
> $E/\mathbb Q_p$ は良い還元を持ち、$\ell\ne p$ とする。算術的 Frobenius の行列を $M=\rho_{E,\ell}(F_p)$ と置き、

$$
a_p=p+1-\#\widetilde E(\mathbb F_p)
$$

> と定める。このとき

$$
\det M=p,\qquad \operatorname{tr}M=a_p,
\qquad \det(XI-M)=X^2-a_pX+p.
$$
<!-- formal-statement-end -->

### 証明の見取り図

円分指標で行列式を決め、既習の Frobenius の二次関係式を行列に移します。Cayley–Hamiltonの恒等式との差を取ればトレースが決まります。

<!-- proof-start -->
### 証明

[良還元におけるTate加群の非分岐性](#thm-bsd8-good-unramified) より、$M$ は還元曲線の $p$ 乗 Frobenius のTate加群上での行列です。

剰余標数 $p$ と互いに素な $\ell^n$ 乗根も非分岐拡大に属し、還元で同じ位数を保ちます。実際、剰余体の根 $u$ について

$$
u^{\ell^n}=1,\qquad \ell^n u^{\ell^n-1}\ne0
$$

が成り立ちます。後者は多項式の導関数の値であり、根が非零で $\ell\ne p$ だからです。

根を全て含む有限剰余体拡大に対応する非分岐局所拡大の整数環で [Henselの補題（単根）](../../ANF/ANF10/index.md#thm-anf10-hensel-simple) を適用すると、各根が一意に持ち上がります。

算術的 Frobenius はその根を $p$ 乗した根へ送ります。従って $\chi_\ell(F_p)=p$。 [Galois表現の行列式と円分指標](#thm-bsd8-determinant) より $\det M=p$ です。

[EC8のFrobeniusの二次関係式](../../EC/EC8/index.md#thm-ec8-frobenius-polynomial) を還元曲線の Frobenius $\pi$ に適用します。

$$
\pi^2-[a_p]\pi+[p]=0.
$$

これを [良還元におけるTate加群の非分岐性](#thm-bsd8-good-unramified) の同型で各 $\widetilde E[\ell^n]$ への作用から $E[\ell^n]$ へ移し、次いで逆極限を取ると

$$
M^2-a_pM+pI=0.
$$

一方、二行二列の行列 $M=\begin{pmatrix}u&v\\w&z\end{pmatrix}$ について、直接積を計算すれば

$$
M^2-(u+z)M+(uz-vw)I=0
$$

です。例えば左上成分は $u^2+vw-(u+z)u+uz-vw=0$、右上は $uv+vz-(u+z)v=0$ となり、下二成分も $wu+zw-(u+z)w=0$ と $wv+z^2-(u+z)z+uz-vw=0$ です。

$\det M=p$ を代入し、二つの式を引くと $(\operatorname{tr}M-a_p)M=0$。$p$ は $\mathbb Z_\ell$ の単元なので $M$ は可逆です。右から逆行列を掛けると $(\operatorname{tr}M-a_p)I=0$ となり、トレースが一致します。行列式の二行二列の展開から最後の式が従います。
<!-- proof-end -->

### 点数から行列を検算する

$E:y^2=x^3-x$ は [Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) より判別式64なので [良還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) により $p=5$ で良い還元です。法5で $x=0,1,2,3,4$ に対する $x^3-x$ は順に $0,0,1,4,0$。各値に対する $y$ の個数は $1,1,2,2,1$。無限遠点を加えると8点です。

従って $a_5=5+1-8=-2$ で、$\ell\ne5$ のどのTate加群上でも算術的 Frobenius 行列の特性多項式は $X^2+2X+5$。例えば $\ell=2$ では法2で $X^2+1=(X-1)^2$ となります。この曲線の全2位数点は $O,(0,0),(1,0),(-1,0)$ と有理なので、第1段の作用は実際に恒等行列です。ただしこの多項式だけから恒等行列とは判定できません。

幾何的 Frobenius（算術的 Frobenius の逆元）を用いる場合、行列は $M^{-1}$、行列式は $1/p$、トレースは $a_p/p$ です。これは二行二列の逆行列の対角成分を足すと $(u+z)/(uz-vw)$ になるためです。整数の $a_p,p$ を用いる本講では算術的 Frobenius に統一します。

## 6. 演習

<a id="bsd8-a1"></a>

### A1. 遷移写像の核

- Level: A

標数0の楕円曲線で $[3]:E[27]\to E[9]$ の核の位数と像の位数を求めよ。

<!-- solution-start -->
### 詳細解答

$[3]P=O$ となる元はちょうど $E[3]$ です。[標数とtorsionの構造](../../EC/EC4/index.md#thm-ec4-torsion-structure) により核は9個、定義域は $27^2=729$ 個です。像は $729/9=81$ 個で、値域 $E[9]$ の位数 $9^2=81$ に一致します。従って全射です。
<!-- solution-end -->

<a id="bsd8-a2"></a>

### A2. 互換列と有限商

- Level: A

標数が3でない体上の楕円曲線の $T_3E$ の互換基底 $U=(U_n),V=(V_n)$ に対し、$P=10U-4V$ の第1段、第2段の係数を求めよ。$P$ は $3T_3E$ に属するか。

<!-- solution-start -->
### 詳細解答

[有限商の同型](#thm-bsd8-tate-rank) より、法3では $10\equiv1,-4\equiv2$ なので $P_1=U_1+2V_1$。法9では $10\equiv1,-4\equiv5$ なので $P_2=U_2+5V_2$。3倍すると $U_1+5V_1=U_1+2V_1$ となり遷移条件に一致します。第1段の係数がともに0ではないので、$P\notin3T_3E$ です。
<!-- solution-end -->

<a id="bsd8-a3"></a>

### A3. ペアリングの指数

- Level: A

標数が5でない体上の楕円曲線の $E[5]$ の基底 $U,V$ に対し $\zeta=e_5(U,V)$ とする。$e_5(2U+V,U+3V)$ を求めよ。

<!-- solution-start -->
### 詳細解答

[Weilペアリングの性質](#thm-bsd8-weil-properties) により自己ペアリングは1、$e_5(V,U)=\zeta^{-1}$ です。各項を展開すると

$$
e_5(2U+V,U+3V)
=1^2\zeta^6\zeta^{-1}1^3=\zeta^5=1.
$$

二つ目の点は一つ目の3倍です（係数は法5）。実際 $3(2U+V)=6U+3V=U+3V$。交代性からも同じ値になります。
<!-- solution-end -->

<a id="bsd8-a4"></a>

### A4. 法4の円分指標

- Level: A

標数0の体上の楕円曲線の $\rho_{E,2}(\sigma)$ の法4での行列が

$$
\begin{pmatrix}1&2\\1&1\end{pmatrix}
$$

とする。$\sigma$ は原始4乗根 $i$ をどこへ送るか。

<!-- solution-start -->
### 詳細解答

行列式は $1-2=-1\equiv3\pmod4$ で単元です。[Galois表現の行列式と円分指標](#thm-bsd8-determinant) により指数は3です。従って $\sigma(i)=i^3=-i$ です。法2に落とすと行列式は1ですが、法4では1ではないので、4乗根への作用は非自明です。
<!-- solution-end -->

<a id="bsd8-b1"></a>

### B1. 2位数点の置換と行列

- Level: B

有理数体上の $E:y^2=x^3-3x$ について $E[2]$ の全点と、その点を定義する体を求めよ。$\sqrt3\mapsto-\sqrt3$ の作用を基底 $U=(\sqrt3,0),V=(0,0)$ で表し、行列式を確認せよ。

<!-- solution-start -->
### 詳細解答

[Weierstrass曲線上の反転](../../EC/EC2/index.md#def-ec2-inverse) により逆元は $(x,-y)$ なので有限の2位数点は $y=0$ を満たします。$x(x^2-3)=0$ より $V,U,W=(-\sqrt3,0)$ と原点の4個です。

$U,V$ は相異なる非零点なので $\mathbb F_2$ 上の独立な基底です。

[割線・接線による加法](../../EC/EC2/index.md#def-ec2-chord-tangent-addition) で直線 $y=0$ の三交点から $U+V+W=O$、$W=-W$ より $W=U+V$ です。

全点の座標は $\mathbb Q(\sqrt3)$ に入り、$U$ の座標から逆に $\sqrt3$ が必要です。非自明な自己同型は $U\mapsto U+V,\ V\mapsto V$ なので行列は

$$
\begin{pmatrix}1&0\\1&1\end{pmatrix}.
$$

行列式は1で、$\mu_2=\{1,-1\}$ の作用が自明であることと [行列式と円分指標](#thm-bsd8-determinant) によって一致します。行列式が1でも行列が恒等とは限らない例です。
<!-- solution-end -->

<a id="bsd8-b2"></a>

### B2. ペアリングの段の整合性

- Level: B

標数が3でない体上の楕円曲線の $E[9]$ の基底 $U,V$ で $e_9(U,V)=\zeta$ とする。$e_3(3U,3V)$ の位数、および $e_3(6U,3V)$ を $\zeta$ で表せ。

<!-- solution-start -->
### 詳細解答

[Weilペアリングの性質](#thm-bsd8-weil-properties) の両立式に $a=b=3$ を適用すると $e_3(3U,3V)=\zeta^3$ です。$\zeta$ は基底のペアリングの値なので位数9です。$(\zeta^3)^k=1$ は $9\mid3k$ と同値で、最小正整数 $k$ は3です。

$6U=2(3U)$ であるから双線形性により

$$
e_3(6U,3V)=e_3(3U,3V)^2=\zeta^6.
$$

$9\mid6k$ の最小正整数 $k$ は3なので、この値も位数3です。
<!-- solution-end -->

<a id="bsd8-b3"></a>

### B3. Frobenius の向き

- Level: B

$E:y^2=x^3-x$ の $p=3$ における点数を数え、$\ell=5$ のTate加群上で算術的および幾何的 Frobenius 行列の特性多項式を求めよ。

<!-- solution-start -->
### 詳細解答

[Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) から判別式は64で、3で単元なので [良還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) により良い還元です。$x=0,1,2$ について $x^3-x$ は法3で全て0。各 $x$ に対して $y=0$ の1個と、無限遠点を合わせて4点です。$a_3=3+1-4=0$。

[良還元Frobenius行列の特性多項式](#thm-bsd8-frobenius-matrix) より算術的 Frobenius の多項式は $X^2+3$ です。その行列の逆行列は行列式 $1/3$、トレース $0/3=0$ なので幾何的 Frobenius の多項式は $X^2+1/3$。$3$ は $\mathbb Z_5$ の単元で逆数が存在します。両者は異なるので向きの確認が必要です。
<!-- solution-end -->

<a id="bsd8-c1"></a>

### C1. 点数、有限段、拡大体を往復する

- Level: C

$E:y^2=x^3-x$ を $p=7$ で還元し、$\ell=3$ とする。次の問いに答えよ。

1. 還元の良さを判定し、点数を直接数えよ。
2. 算術的 Frobenius 行列の特性多項式を求めよ。
3. その法3での行列の位数を決定せよ。
4. $\mathbb F_{49}$ 上の点数を求め、トレースとの関係を確認せよ。

<!-- solution-start -->
### 詳細解答

1. [Weierstrass不変量](../../EC/EC1/index.md#def-ec1-invariants) の式 $\Delta=-16(4A^3+27B^2)$ に $A=-1,\ B=0$ を代入すると判別式は64で7に割り切れないので [良還元判定](../../EC/EC9/index.md#prop-ec9-minimal-criterion) より良い還元です。法7の平方は $0,1,2,4$。$x=0,1,2,3,4,5,6$ に対する $x^3-x$ は順に

$$
0,\ 0,\ 6,\ 3,\ 4,\ 1,\ 0.
$$

対応する $y$ の個数は $1,1,0,0,2,2,1$。和は7であり、無限遠点を加えると8点です。

2. $\ell=3\ne7$ なので [良還元Frobenius行列の特性多項式](#thm-bsd8-frobenius-matrix) を適用できます。$a_7=7+1-8=0$ より $X^2+7$ です。

3. 行列を $M$ とすれば $M^2+7I=0$。法3の行列を $\bar M$ とすると $\bar M^2=-I$。法3で $-I\ne I$ ですが $\bar M^4=I$ です。行列の位数は4の約数であり、1と2が除外されるので4です。

4. [拡大体上の点数公式](../../EC/EC8/index.md#thm-ec8-extension-counts) において二根を $\alpha,\beta$ とすると $\alpha+\beta=0,\ \alpha\beta=7$ です。

$$
\alpha^2+\beta^2=(\alpha+\beta)^2-2\alpha\beta=-14.
$$

従って $\#\widetilde E(\mathbb F_{49})=49+1-(-14)=64$。一方 $M^2=-7I$ のトレースは $-14$、行列式は49です。$\mathbb F_{49}$ の算術的 Frobenius は $\mathbb F_7$ の作用の二乗であり、点数公式と行列の計算が一致します。
<!-- solution-end -->

## 7. 次講への接続

ねじれ点の各段は有限Galois加群で、その全段を集めるとTate加群になります。Weilペアリングは有限段の双対性を与え、局所Frobenius の行列を点数へ結び付けました。次講では $E[2]$ に値を取るGalois余サイクルのうち、各局所体で点の2倍分の持ち上げから得られるものを選び、Selmer群の計算へ進みます。

## 参考文献

- J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Springer, 2009, Chapter III §§4, 7–8（同種写像、Tate加群、Weilペアリング）、Chapter V（有限体）、Chapter VII §§3, 7（還元と非分岐性）。
