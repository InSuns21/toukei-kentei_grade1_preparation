# CBO8 非単連結の場合：群環の交叉係数と基点の道

## 1. 交点が消えるということは何を意味するか

[相対境界係数と交叉数の対応](../CBO5/index.md#prop-cbo5-boundary-intersection) では、上側ハンドルの付着球と下側ハンドルのベルト球の交点を符号付きで数えました。正負一個ずつなら整数の和は零です。しかし、二つの交点の間を片方の球で進み、もう片方の球で戻る道が全体の中で縮められない場合があります。その場合、その閉じた道を境界とする円板は存在しません。整数の交叉数だけではこの違いが見えません。

そこで交点ごとに、符号に加えて基点から見た閉じた道の情報を残します。道の情報を係数に変えれば、[相対ハンドル鎖群と境界](../CBO3/index.md#def-cbo3-handle-chain) の行列を非単連結な場合にも作れます。以下では[向き付きコボルディズム](../CBO1/index.md#def-cbo1-oriented-cobordism) $W$ はコンパクトで連結な向き付き $d$ 次元滑らかな多様体、入口 $M$ と出口 $N$ も空でない連結な滑らかな多様体とします。基点 $o$ は入口に置きます。

## 2. 道の情報を足すための環

[基本群](../../ATOP/ATOP4/index.md#def-atop4-fundamental-group) を $G=\pi_1(W,o)$ とします。

[道の連結・逆走・定値道](../../ATOP/ATOP4/index.md#def-atop4-path-operations) の記法を使い、$\alpha*\beta$ は先に $\alpha$、次に $\beta$ を進む道、$\bar\alpha$ は逆走です。

群の積 $gh$ も先に $g$ の代表、次に $h$ の代表を進む順とします。単位元は $1$ です。

群には積はありますが、一般には足し算がありません。例えば二つの交点のラベルが $g,h$ で正負なら、$g-h$ を係数として扱いたいのです。そこで各群元を独立な記号とし、整数倍と有限和を許します。係数 $a_g$ は群元 $g$ に対応する整数であり、形式和の等しさとは全ての群元で係数が一致することです。こうして足し算と掛け算を備えた [単位元を持つ環](../../../代数系/RNG/RNG1/index.md#def-rng1-ring) を作ります。

<a id="def-cbo8-integral-group-ring"></a>

<!-- formal-statement-start -->
> **定義（整数群環）**
> 群 $G$ に対して、各群元を基底記号とする有限台の整数係数の形式和の集合を整数群環 $R=\mathbb Z[G]$ とする。加法は係数ごとの和、積は次式で定める。

$$
\left(\sum_{g\in G}a_g g\right)
\left(\sum_{h\in G}b_h h\right)
=\sum_{g,h\in G}a_g b_h(gh).
$$

> 有限台とは、零でない係数を持つ群元が有限個であることをいう。整数 $m$ は $m1$ と同一視する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo8-integral-group-ring -->
**定義の確認**

[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) は整数群です。積の記法で書けば一周する元 $t$ を使い、各元は一意に $t^n$（$n\in\mathbb Z$）と表せます。例えば $2t-t^{-1}$ は二つの非零係数だけを持つので整数群環の元です。積は

$$
\begin{aligned}
(2t-t^{-1})(1+t)
&=2t+2t^2-t^{-1}-t^{-1}t\\
&=2t^2+2t-1-t^{-1}.
\end{aligned}
$$

加法では同じ群元の係数だけをまとめます。例えば $(2t-t^{-1})+(t^{-1}-t)=t$ です。積も和も有限台であり、指数が負でも $t^{-1}$ は群元の逆元として許されます。形式和の等しさは各係数の一致で判定できるので、例えば $t$ と $1$ は等しくありません。
<!-- definition-example-end -->

積の非零候補は二つの有限台の積集合に含まれるため有限です。三つの形式和 $a,b,c$ の積の括り方を比較すると、どちらも係数 $a_g b_h c_\ell$ の項を同じ群元 $(gh)\ell=g(h\ell)$ に足します。従って結合律が成立します。分配律は整数係数の分配律から従い、加法は整数の加法に従って結合的かつ可換であり、零元は全係数が零の形式和、加法逆元は各係数の符号反転です。積の単位元は $1$ で、各群元 $g$ は $g^{-1}$ を両側の逆元に持ちます。これで [単位元を持つ環](../../../代数系/RNG/RNG1/index.md#def-rng1-ring) の条件を満たします。群環の元が両側の逆元を持つとき、その元は単元です。

群が非可換なら積の順序は交換できません。例えば [円周二つの花束の基本群](../../ATOP/ATOP8/index.md#thm-atop8-bouquet-group) に対応する自由群の生成元 $a,b$ では $ab$ と $ba$ は異なる群元です。従って環でも $ab-ba\ne0$ です。

## 3. 交点に群元を付ける

指数順の [相対ハンドル分解](../CBO2/index.md#def-cbo2-relative-handle-decomposition) を取り、隣接する指数 $k,k+1$（$2\le k\le d-3$）を考えます。$L$ は指数 $k$ の層を付けた直後の中間境界です。

上側の第 $i$ ハンドルの [付着球](../../MORS/MORS9/index.md#def-mors9-attaching-sphere) を $A_i$、下側の第 $j$ ハンドルの [ベルト球](../../MORS/MORS9/index.md#def-mors9-belt-sphere) を $B_j$ とします。

次元はそれぞれ $k$ と $d-k-1$ で、和は $\dim L=d-1$ です。

横断性と向きの規約は [相対境界係数と交叉数の対応](../CBO5/index.md#prop-cbo5-boundary-intersection) と同じです。交点 $x$ の符号 $\epsilon_x$ は付着球、ベルト球の順に正の接基底を並べた向きと $L$ の向きが一致すれば $+1$、逆なら $-1$ です（[補次元の横断交叉の符号](../../ATOP/ATOP42/index.md#def-atop42-intersection-sign)）。

各球に一点を選び、$o$ からその点まで $W$ 内の道を一本ずつ選びます。$[\gamma]$ は道 $\gamma$ の端点固定ホモトピー類を表し、始点と終点がともに $o$ なら基本群の元です。道は $L$ 内にある必要はありません。その道に球内の道をつなぎ、交点 $x$ まで進んだものを、$A_i$ 側で $\alpha_{i,x}$、$B_j$ 側で $\beta_{j,x}$ とします。どちらの球も次元2以上なので単連結です。球内の道の選び直しは端点固定のホモトピーで吸収できます。

<a id="def-cbo8-group-ring-intersection"></a>

<!-- formal-statement-start -->
> **定義（群環交叉係数）**
> 連結な向き付き $d$ 次元コボルディズム $W$ に基点 $o$ と指数順の相対ハンドル分解を選び、$G=\pi_1(W,o)$、$R=\mathbb Z[G]$ とする。$2\le k\le d-3$ とし、中間境界 $L$ にある指数 $k+1$ の付着球 $A_i$ と指数 $k$ のベルト球 $B_j$ は横断的とする。
> 向き付き芯から [相対境界係数と交叉数の対応](../CBO5/index.md#prop-cbo5-boundary-intersection) の規約で交叉符号 $\epsilon_x$ を定め、各球の指定点と基点からの道を選ぶ。交点 $x$ への球内延長道をそれぞれ $\alpha_{i,x},\beta_{j,x}$ とする。
> 群元ラベルおよび群環交叉係数を次の式で定める。

$$
g_x=[\beta_{j,x}*\bar\alpha_{i,x}]\in G,
\qquad
m_{ij}=\sum_{x\in A_i\cap B_j}\epsilon_x g_x\in R.
$$

> 交点がない場合の和は零とする。交叉行列は上側を行、下側を列として $J=(m_{ij})$ とする。
<!-- formal-statement-end -->

ラベルの順は、下側の球への道を進んで上側の球への道を逆走する、と固定します。後で扱う普遍被覆上の境界行列に合わせた規約です。

球内の延長道の二つの候補の連結と逆走は球内のループです。単連結性からこのループは定値道に変形でき、[道ホモトピー類の演算律](../../ATOP/ATOP4/index.md#thm-atop4-path-laws) により両候補は端点固定でホモトピックです。このため延長の選び方に依存しません。球の横断交叉は孤立点であり、両球がコンパクトで交叉集合が閉なので有限個です。従って和は有限台になります。

<!-- definition-example-start: def-cbo8-group-ring-intersection -->
**定義の確認**

$G=\langle t\rangle\cong\mathbb Z$ の場合に、一組の球の交点データが次のように与えられたとします。これは実際の配置を作る問題ではなく、配置から読み取った道と符号を入力とする計算例です。

| 交点 | 符号 | $\alpha_{i,x}$ と $\beta_{j,x}$ の比較によるラベル |
|---|---|---|
| $x_1$ | $+1$ | $t$ |
| $x_2$ | $-1$ | $1$ |
| $x_3$ | $+1$ | $t$ |
| $x_4$ | $-1$ | $t$ |

例えばラベル $t$ は $\beta_{j,x}$ が $\alpha_{i,x}$ の前に一周する代表ループ $\ell_t$ を加えた道とホモトピックである場合です。[道ホモトピー類の演算律](../../ATOP/ATOP4/index.md#thm-atop4-path-laws) により

$$
[\beta_{j,x}*\bar\alpha_{i,x}]
=[\ell_t*\alpha_{i,x}*\bar\alpha_{i,x}]
=[\ell_t]=t.
$$

ラベル $1$ は二つの延長道が端点固定でホモトピックな場合です。例えば局所的に $T_xL$ の正の基底を $(a_1,\ldots,a_k,b_1,\ldots,b_{d-k-1})$ とし、両球の接空間がそれぞれ前半、後半で張られるとします。この二つの基底を各球の正の基底に取れば補次元で横断的であり、連結した基底の向きは正なので符号は $+1$ です。付着球側だけ第一の基底ベクトルを $-a_1$ にしてその球の向きを反転した局所模型では、連結基底の向きが反転して符号は $-1$ になります。表はこのような符号判定を各点で済ませたデータです（球全体の向きを交点ごとに変えるという意味ではありません）。定義に代入すると

$$
m_{ij}=t-1+t-t=t-1.
$$

整数では $1-1+1-1=0$ ですが、群環の基底記号 $t,1$ は異なるので $m_{ij}\ne0$ です。
<!-- definition-example-end -->

<a id="prop-cbo8-loop-label"></a>

<!-- formal-statement-start -->
> **命題（交点ラベルと二点を結ぶ閉路）**
> [群環交叉係数](#def-cbo8-group-ring-intersection) の条件と道の選択の下で、同じ付着球 $A_i$ とベルト球 $B_j$ の交点 $x,y$ とそのラベル $g_x,g_y$ を取る。$A_i$ 内で $x$ から $y$ への道を $u$、$B_j$ 内で $x$ から $y$ への道を $v$ とする。次は同値である。
>
> 1. $g_x=g_y$。
> 2. 閉路 $u*\bar v$ は $W$ 内で基点 $x$ を固定して定値道にホモトピックである。
<!-- formal-statement-end -->

見取り図：二つのラベルを比較すると基点から球へ向かう道が共通部分として消え、二つの交点間の閉路が残ります。

<!-- proof-start -->
### 証明

延長道の独立性から $\alpha_{i,y}$ は $\alpha_{i,x}*u$、$\beta_{j,y}$ は $\beta_{j,x}*v$ と端点固定でホモトピックです。[道ホモトピー類の演算律](../../ATOP/ATOP4/index.md#thm-atop4-path-laws) を用いると

$$
\begin{aligned}
g_y g_x^{-1}
&=[\beta_{j,x}*v*\bar u*\bar\alpha_{i,x}
       *\alpha_{i,x}*\bar\beta_{j,x}]\\
&=[\beta_{j,x}*v*\bar u*\bar\beta_{j,x}].
\end{aligned}
$$

右辺が単位元であることは [基本群の基点変更](../../ATOP/ATOP4/index.md#thm-atop4-basepoint-change) により $[v*\bar u]=1$ と同値です。その逆元は $[u*\bar v]$ なので、主張が従います。
<!-- proof-end -->

正負の符号が反対で同じラベルを持つ交点の寄与は、群環上でも打ち消せます。しかしこの命題は $W$ 内の閉路に関する判定です。中間境界や他の球を除いた補集合で閉路が縮むこと、円板が埋め込まれること、標構が適合することは別の条件です。従ってここから幾何的な相殺を直ちに結論することはできません。

## 4. 普遍被覆上で境界を読む

[普遍被覆の存在と因子化](../../ATOP/ATOP9/index.md#thm-atop9-universal-existence) を $W$ に適用します。多様体の座標近傍（境界では半空間内の小半球）を可縮に取れるので、[局所弧状連結性](../../ATOP/ATOP9/index.md#def-atop9-locally-path-connected) と [半局所単連結性](../../ATOP/ATOP9/index.md#def-atop9-semilocal) を満たします。さらに $W$ は連結なので弧状連結です。被覆 $p:\widetilde W\to W$ の点は [道類による被覆の構成](../../ATOP/ATOP9/index.md#thm-atop9-path-construction) で $o$ からの道の端点固定ホモトピー類 $[\gamma]$ として表せます。

被覆の点の右から群元を作用させる規約を次のように定めます。

$$
[\gamma]\cdot g=[\ell_g^{-1}*\gamma],
$$

ここで $\ell_g$ は $g$ の代表ループ、$\ell_g^{-1}=\bar\ell_g$ はその逆走です。群の逆元 $g^{-1}$ を代表します。これは道の類で良定義です。[道ホモトピー類の演算律](../../ATOP/ATOP4/index.md#thm-atop4-path-laws) により

$$
([\gamma]\cdot g)\cdot h
=[\ell_h^{-1}*\ell_g^{-1}*\gamma]
=[\gamma]\cdot(gh).
$$

単位元は点を変えません。道類構成のシートでは終点を保って別のシートへ写し、逆は $g^{-1}$ の作用なので、これは [デッキ変換](../../ATOP/ATOP9/index.md#def-atop9-deck) です。点とその移動先は常に同じ底の点にあります。被覆の滑らかな座標と向きは底から引き戻すので、これらの変換は局所座標を保ち、向きも保ちます。

例えば円周の実直線被覆では、$t$ を正の一周とすると $[\gamma]\cdot t$ は実直線上で一つ左へ移る点です。右作用のために逆向きの平行移動を採用しています。

[相対ハンドル鎖群と境界](../CBO3/index.md#def-cbo3-handle-chain) と同じ層を使います。$F_{-1}$ を入口カラー、$F_k$ を指数 $k$ 以下の付着後の部分とし、$\widetilde F_k=p^{-1}(F_k)$ と置きます。ここで $p^{-1}(F_k)$ は逆写像ではなく部分集合の逆像です。

各ハンドルは積円板で可縮です。ハンドル内の一点の持上げを指定し、その点からハンドル内の任意の点への道を持ち上げると、到着点が一意に決まります。実際、二つの道は端点固定でホモトピックであり、道類による被覆の構成では同じ点を与えます。均等被覆近傍ではこの対応がシートの逆写像になるので連続です。従って各持上げは底のハンドルへ同相に投影します。

同じハンドルの持上げは $G$ による右作用で自由かつ推移的に移ります。実際、同じ点を終点とする二つの道類に対して

$$
g=[\beta*\bar\alpha],\qquad [\beta]\cdot g=[\alpha]
$$

となり、この等式を満たす群元はただ一つです。

[右加群](../../../代数系/MOD/MOD1/index.md#def-mod1-module) では係数は元の右に置きます。[加群の基底・自由加群](../../../代数系/MOD/MOD1/index.md#def-mod1-free-module-basis) の一意な有限展開も右側の係数で使います。上側の基底を $f_i$、下側の基底を $e_j$ とし、上側の基底数を $r$、下側を $s$ とします。

右加群の [準同型](../../../代数系/MOD/MOD1/index.md#def-mod1-homomorphism) $T$ は任意の係数 $c\in R$ について

$$
T(f_i c)=T(f_i)c
$$

を満たします。行列成分は基底の像

$$
T(f_i)=\sum_{j=1}^s e_jD_{ji}
$$

によって定まります。従って上側の座標列 $v=(v_i)$ に対し

$$
\begin{aligned}
T\left(\sum_{i=1}^r f_iv_i\right)
&=\sum_{i=1}^r T(f_i)v_i\\
&=\sum_{j=1}^s e_j\left(\sum_{i=1}^r D_{ji}v_i\right).
\end{aligned}
$$

従って $s\times r$ 行列 $D$ を左から座標列 $v$ へ掛ければ、積の順序を保ったまま値の座標を得ます。これを境界写像に用います。鎖が非輪状であるとは [非輪状性](../CBO3/index.md#def-cbo3-acyclic) と同じ核像一致が全次数で成り立つことです。ここでは右加群の鎖について使います。

<a id="thm-cbo8-lifted-chain"></a>

<!-- formal-statement-start -->
> **定理（普遍被覆上の相対ハンドル鎖）**
> 空でない連結な入口 $M$ を持つ連結な滑らかなコンパクトコボルディズム $W:M\to N$ の指数順有限相対ハンドル分解を取る。$F_{-1}$ を入口カラー、$F_k$ を指数 $k$ 以下の付着後の部分、$h_k$ を指数 $k$ のハンドル数とし、同指数の付着面は互いに素とする。
> 基点 $o\in M$ に関する普遍被覆を $p:\widetilde W\to W$、持上げた層を $\widetilde F_k=p^{-1}(F_k)$ とする。$R=\mathbb Z[\pi_1(W,o)]$ の右作用は代表ループの逆走を道の先頭に付けるものとする。各ハンドルの一つの持上げの向き付き芯を選ぶことで、右 $R$ 加群として

$$
\widetilde C_k=H_k(\widetilde F_k,\widetilde F_{k-1};\mathbb Z)
\cong R^{h_k}.
$$

> 境界は $k\ge1$ で次の合成とし、$\widetilde d_0=0$ とする。

$$
\widetilde C_k\to H_{k-1}(\widetilde F_{k-1},\widetilde F_{-1})
\to\widetilde C_{k-1}.
$$

> 第一の写像は三つ組の接続、第二は商誘導写像である。この境界は右加群準同型であり、連続する境界の合成は零である。また鎖のホモロジーは $H_k(\widetilde W,p^{-1}(M);\mathbb Z)$ と同型である。入口包含がホモトピー同値なら全次数で非輪状である。
<!-- formal-statement-end -->

有限個の基底で足りるのは、無限枚の持上げも一つのハンドルと群元の組で記述できるからです。ホモロジー比較には、各層の相対群がその指数だけで非零になるという性質を使います。

<!-- proof-start -->
### 証明

まず各層を計算します。底の付着模型で旧層と全ハンドルの $\|u\|>1/2$ の部分を合わせ、その逆像を $U\subset\widetilde F_k$ とします。ここで $u$ は芯の円板座標です。底でこの集合の補集合は有限個のコンパクトな $\|u\|\le1/2$ の領域の和で閉じているので、$U$ は開です。各持上げで $s\in[0,1]$ に対し

$$
u\longmapsto\bigl((1-s)+s/\|u\|\bigr)u
$$

とし、第二因子を固定します。付着面 $\|u\|=1$ では恒等であり、局所的には被覆のシート内の同じ変形なので、旧層を固定して全体に貼り合います。時刻1で付着面へ到達するため、$U$ は旧層への強変形レトラクトです。指数0では付着面が空なので、旧層近傍に新しいハンドルを含めません。

相対鎖での [プリズム恒等式](../../ATOP/ATOP17/index.md#thm-atop17-prism-identity) により $H_q(U,\widetilde F_{k-1})=0$ です。三つ組の相対完全列から、$H_q(\widetilde F_k,\widetilde F_{k-1})\to H_q(\widetilde F_k,U)$ は同型になります。旧層は $U$ の内部に含まれる閉集合なので、後者の対から切除できます。

[一回のハンドル付着の相対ホモロジー](../CBO2/index.md#prop-cbo2-one-handle-homology) の計算と同じく、[切除定理](../../ATOP/ATOP19/index.md#thm-atop19-excision) を用いて旧層を除くと、各ハンドルについて円板の芯とその外側の領域の対に縮約できます。具体的には $D^k\times D^{d-k}$ の内部側 $u\in\operatorname{int}D^k$ を取り、第二因子を零へ縮めます。残る対は $(\operatorname{int}D^k,\{u:1/2<\|u\|<1\})$ です。円板対 $(D^k,S^{k-1})$ にも同じ切除を施せば同じ対になるため、その相対ホモロジーは [円板と境界の相対群](../../ATOP/ATOP22/index.md#lem-atop22-disk-relative) で次数 $k$ の整数群、それ以外は零です。指数0では一点と空集合の対です。

切除後の各持上げの領域は互いに素な開閉成分となります。特異単体の始域は連結なので、一つの単体は一つの成分に入ります。鎖は有限和なので、その鎖群は成分ごとの鎖群の直和です。境界は成分を変えないため、核と像も成分ごとの直和になり、ホモロジーも直和です。従って

$$
H_q(\widetilde F_k,\widetilde F_{k-1})
\cong
\begin{cases}
\displaystyle\bigoplus_{j=1}^{h_k}\bigoplus_{g\in G}
\mathbb Z(e_j\cdot g)&q=k,\\
0&q\ne k.
\end{cases}
$$

$e_j$ は向き付き芯の選んだ持上げです。右作用を整数の有限和に線形拡張すると、$(e_j\cdot g)\cdot h=e_j\cdot(gh)$ から右加群の法則が成立します。群元ごとの整数係数の一意性はそのまま $R$ 係数の一意性となるので $\widetilde C_k\cong R^{h_k}$ です。

境界は代表鎖の境界を取って商に移す操作です。デッキ変換による誘導写像は特異境界と可換で、層を保つので商でも可換です。従って $\widetilde d_k(e\cdot g)=\widetilde d_k(e)\cdot g$、さらに有限和へ拡張して右加群準同型になります。

ホモロジー比較には [三つ組の相対ホモロジー完全列](../CBO3/index.md#lem-cbo3-triple-exact) を用います。$G_q^m=H_q(\widetilde F_m,\widetilde F_{-1})$ と記します。$G_q^{-1}=0$ であり、$q>m$ なら

$$
G_q^{m-1}\longrightarrow G_q^m
\longrightarrow H_q(\widetilde F_m,\widetilde F_{m-1})
$$

の両端が零となるので帰納的に $G_q^m=0$ です。$j_k:G_k^k\to\widetilde C_k$、$\delta_k:\widetilde C_k\to G_{k-1}^{k-1}$ を商と接続とすると完全性から $\delta_k j_k=0$ です。従って $\widetilde d_k\widetilde d_{k+1}=j_{k-1}\delta_k j_k\delta_{k+1}=0$ です。

$j_k$ は前の群 $G_k^{k-1}=0$ から単射で、像は $\ker\delta_k$ です。$k\ge1$ では $j_{k-1}$ も単射なので $\ker\widetilde d_k=j_k(G_k^k)$ です。$k=0$ は境界を零、$j_0$ を恒等として同じ式になります。次の層の完全列は

$$
\widetilde C_{k+1}\xrightarrow{\delta_{k+1}}
G_k^k\longrightarrow G_k^{k+1}\longrightarrow0
$$

です。これより、単射 $j_k$ を用いて

$$
G_k^{k+1}\cong G_k^k/\operatorname{im}\delta_{k+1}
\cong\ker\widetilde d_k/\operatorname{im}\widetilde d_{k+1}.
$$

$m\ge k+2$ では層の $k,k+1$ 次相対群が零であるため $G_k^{m-1}\to G_k^m$ は同型です。最終層より上では層を変えず、鎖群を零としておけば最高次数でも同じ証明になります。次数が $d$ より大きいときは先の消滅結果から相対ホモロジーも零です。出口カラーと入口カラーの区間方向の縮約を被覆上で行い、入口カラーと入口の相対群は零であることを三つ組の完全列に代入すると、$G_k^d\cong H_k(\widetilde W,p^{-1}(M))$ が得られます。全ての写像はデッキ変換と可換なので右加群としての同型です。

最後に入口包含がホモトピー同値の場合を考えます。[相対ホモトピーによる境界包含の判定](../CBO2/index.md#thm-cbo2-relative-homotopy-criterion) により $M$ を固定する強変形 $H:W\times I\to W$ があり、$H(-,0)=\mathrm{id}$、$H(W,1)\subset M$ です。

各 $\widetilde w$ に対し、道 $s\mapsto H(p(\widetilde w),s)$ を $\widetilde w$ から持ち上げます（[道の持上げ](../../ATOP/ATOP5/index.md#thm-atop5-path-lifting)）。その時刻 $s$ の値を $\widetilde H(\widetilde w,s)$ とします。

この持上げは連続です。任意の固定した点の時間方向の道を有限個の区間に分け、各区間の像が一つの均等被覆近傍に入るようにします。区間のコンパクト性と $H$ の連続性から、始点の十分小さい近傍でも各区間の像が同じ近傍に入ります。最初の区間では始点を含むシートの逆写像で持上げを与えます。区間の接続点の像は連続なので、始点の近傍をさらに縮めて次の区間のシートを固定できます。有限回繰り返せば全区間で連続な持上げを得て、接続点でも値が一致します。各点の近くでこの議論が成立するので全体で連続です。

入口上では定値道の持上げも定値道なので $p^{-1}(M)$ を固定します。終点は $p^{-1}(M)$ に入ります。道の持上げの一意性からデッキ変換とも可換です。この変形に [プリズム恒等式](../../ATOP/ATOP17/index.md#thm-atop17-prism-identity) を相対鎖で適用すれば全相対ホモロジーは零です。上の比較から全次数で $\ker\widetilde d_k=\operatorname{im}\widetilde d_{k+1}$ となります。
<!-- proof-end -->

<a id="prop-cbo8-lifted-intersection-boundary"></a>

<!-- formal-statement-start -->
> **命題（群環交叉係数と持上げ境界の対応）**
> 連結な向き付き $d$ 次元コンパクトコボルディズムの指数順有限相対ハンドル分解で、$2\le k\le d-3$ とする。指数 $k+1$ の付着球と指数 $k$ のベルト球は横断的とし、[群環交叉係数](#def-cbo8-group-ring-intersection) の規約で $m_{ij}$ を定める。
> 各球への基点からの道に対応する普遍被覆上の持上げを選び、それらを含む上側・下側ハンドルの向き付き芯を $f_i,e_j$ とする。[普遍被覆上の相対ハンドル鎖](#thm-cbo8-lifted-chain) の右加群の境界は

$$
\widetilde d_{k+1} f_i=\sum_j e_j m_{ij}.
$$

> 境界行列 $D$ の行を下側、列を上側とすれば $D_{ji}=m_{ij}$ である。
<!-- formal-statement-end -->

見取り図：選んだ上側の持上げが、下側のどの持上げに出会ったかを読むと、群元ラベルがそのまま境界係数に現れます。

<!-- proof-start -->
### 証明

$A_i,B_j$ は単連結なので、指定点の持上げを選べば球全体の持上げが一意に定まります。交点 $x$ の二つの持上げは $[\alpha_{i,x}]$ と $[\beta_{j,x}]$ です。右作用の定義とラベルから

$$
[\beta_{j,x}]\cdot g_x
=[\alpha_{i,x}*\bar\beta_{j,x}*\beta_{j,x}]
=[\alpha_{i,x}].
$$

従って選んだ上側の球は、$x$ の上で下側の球の $g_x$ による移動先と交わります。逆に持上げ上の交点は底の交点に投影され、上側の球が一対一に投影されるので、各底の交点が一度ずつ数えられます。下側の球の移動先も一意です。

第 $j$ ハンドルの持上げを $g$ で動かしたものだけを残して、旧層と他のハンドルを基点へ送る写像を作ります。そのハンドルの積座標 $(u,v)$ では $[u]\in D^k/\partial D^k$ へ送り、付着面では $u\in\partial D^k$ なので基点への写像と一致します。

各持上げハンドルは局所有限な付着模型の閉部分集合であり、旧層と他のハンドルを合わせた閉部分集合との共通部分で値が一致するため連続です。

[相対境界係数と交叉数の対応](../CBO5/index.md#prop-cbo5-boundary-intersection) の写像度による証明をこの一つの持上げへ適用できます。具体的には上側芯の境界からこの球面への写像の写像度が $e_j\cdot g$ の整数係数です。

球面写像は全域で滑らかとは限りませんが、点 $[0]$ の逆像はちょうどその持上げのベルト球との交点で、その近傍では滑らかな芯座標への射影です。射影の微分の核はベルト球の接空間です。横断性と補次元性から付着球の接空間での制限は同型となります。[相対境界係数と交叉数の対応](../CBO5/index.md#prop-cbo5-boundary-intersection) の局所計算では、この制限の行列 $U$ の行列式の符号が局所度に一致します。被覆の一枚のシートでは底の向き付き積座標をそのまま引き戻して使えるので、局所度は底と同じ $\epsilon_x$ です。

従って [局所度の加法性](../../ATOP/ATOP23/index.md#thm-atop23-local-sum) を適用すると整数係数は $\sum_{x:g_x=g}\epsilon_x$ です。全ての $g$ について集めれば

$$
\begin{aligned}
\widetilde d_{k+1}f_i
&=\sum_j\sum_{g\in G}
 (e_j\cdot g)\sum_{\substack{x\in A_i\cap B_j\\g_x=g}}\epsilon_x\\
&=\sum_j e_j\left(\sum_{x\in A_i\cap B_j}\epsilon_xg_x\right).
\end{aligned}
$$

これは主張の式です。ここで $D=J^{\mathsf T}$ は単に添字を交換した表示であり、非可換環の行列積を転置すれば常に積の順序を逆にできるという意味ではありません。
<!-- proof-end -->

## 5. 基点への道を変えるとどうなるか

各ハンドルの持上げは任意に選べます。選び方で係数が変わっても、同じ境界写像を表していることを式で確認します。以下で $\operatorname{diag}(c_i)$ は第 $i$ 対角成分が $c_i$、他の成分が零の正方行列です。

<a id="prop-cbo8-path-change"></a>

<!-- formal-statement-start -->
> **命題（基点の道と向きの変更則）**
> [群環交叉係数](#def-cbo8-group-ring-intersection) の条件で $m_{ij}$ を定め、右加群の境界行列を $D_{ji}=m_{ij}$ とする。上側の第 $i$ 球への基点からの道を群元 $a_i$ の代表ループを先に進む道へ、下側の第 $j$ 球への道を群元 $b_j$ の代表ループを先に進む道へ変更する。上側芯と下側芯の向きの変更をそれぞれ $s_i,t_j\in\{1,-1\}$ とする。
> 変更後の群環交叉係数は

$$
m'_{ij}=t_j s_i\, b_j m_{ij}a_i^{-1}.
$$

> 右加群の境界行列について、上側・下側の基底変更行列を

$$
P=\operatorname{diag}(s_i a_i^{-1}),\qquad
Q=\operatorname{diag}(t_j b_j^{-1})
$$

> とすると、変更後の行列は $D'=Q^{-1}DP$ である。
<!-- formal-statement-end -->

見取り図：群元は左右から別々に変わります。これは境界の出発側と到着側の座標の取り替えを意味します。

<!-- proof-start -->
### 証明

$A_i$ 側の延長道は $a_i$ の代表ループを先に連結した道となり、$B_j$ 側も同様です。[道ホモトピー類の演算律](../../ATOP/ATOP4/index.md#thm-atop4-path-laws) により逆走では順番が逆になるので、変更後のラベルは

$$
g'_x=[\ell_{b_j}*\beta_{j,x}*
           \bar\alpha_{i,x}*\bar\ell_{a_i}]
=b_jg_xa_i^{-1}.
$$

芯の向きを反転するとその境界である付着球、またはその芯方向から向きを決めるベルト球の向きが反転します。従って交点の符号は $s_it_j\epsilon_x$ です。全交点を足すと主張の係数式になります。

被覆の右作用では、新しく選んだ上側芯は $f'_i=f_i(s_i a_i^{-1})$、下側芯は $e'_j=e_j(t_j b_j^{-1})$ です。新しい座標列を $v'$、旧座標を $v$ とすれば、同じ元の基底展開は

$$
\sum_i f_i'v_i'=\sum_i f_i(s_i a_i^{-1}v_i')
$$

となります。旧基底での係数の一意性から $v_i=s_i a_i^{-1}v_i'$、すなわち $v=Pv'$ です。境界の値の新座標 $w'$ と旧座標 $w$ は $w=Qw'$ なので

$$
Qw'=w=DPv',\qquad w'=Q^{-1}DPv'.
$$

対角成分はいずれも逆元を持ち、$Q^{-1}$ の成分は $t_j b_j$ です。よって成分を取り出すと

$$
D'_{ji}=t_j b_j D_{ji}s_i a_i^{-1},
$$

となり、先の係数式と一致します。$-1$ は整数係数なので全ての群元と可換です。
<!-- proof-end -->

基点自体を $o'$ へ移す場合は $o'$ から $o$ への道 $\lambda$ を選び、全ての基点からの道の先頭に $\lambda$ を付けます。[基本群の基点変更](../../ATOP/ATOP4/index.md#thm-atop4-basepoint-change) によりラベルは $g\mapsto[\lambda*\ell_g*\bar\lambda]$ で写ります。この写像は積を保つので形式和にも係数ごとに拡張でき、群環の同型になります。

例えば非可換な群で $m_{ij}=a+b$、上側への道を $a$、下側への道を $b$ で変更すると、符号を変えない場合

$$
m'_{ij}=b(a+b)a^{-1}=b+b^2a^{-1}.
$$

順序を取り違えて $a^{-1}m_{ij}b$ と書くと $b+a^{-1}b^2$ になり、自由群では二つの後半の語は異なります。

### 整数に戻すと何を失うか

全ての群元を整数の $1$ に送る写像を考えます。[環準同型](../../../代数系/RNG/RNG1/index.md#def-rng1-ring-homomorphism) であることを確認してから交叉係数に適用します。係数の総和なので、積についても総和の積になることが期待できます。

<a id="prop-cbo8-augmentation"></a>

<!-- formal-statement-start -->
> **命題（増大写像と整数交叉数）**
> 整数群環 $R=\mathbb Z[G]$ から整数環への写像を

$$
\operatorname{aug}\left(\sum_g a_g g\right)=\sum_g a_g
$$

> と定める。この写像は単位元を保つ環準同型であり、群環交叉係数 $m_{ij}$ を通常の符号付き交叉数へ送る。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

加法については係数ごとの加算の後で総和を取っても、先に総和を取ってから足しても同じです。積については全ての和が有限であるため

$$
\begin{aligned}
\operatorname{aug}\left(
(\sum_g a_g g)(\sum_h b_h h)\right)
&=\sum_{g,h}a_gb_h\\
&=(\sum_g a_g)(\sum_h b_h).
\end{aligned}
$$

単位元は係数1の群単位元なので整数1に写ります。交叉係数へ適用すると

$$
\operatorname{aug}(m_{ij})
=\sum_{x\in A_i\cap B_j}\epsilon_x
=I_L(A_i,B_j)
$$

となります。
<!-- proof-end -->

例えば $t-1$ の増大写像による像は零です。さらに $G=\langle t\rangle\cong\mathbb Z$ では $t-1$ は非零で逆元を持ちません。もし逆元 $q$ があれば増大写像を $(t-1)q=1$ に適用して $0=1$ となるからです。自明な群 $G=\{1\}$ では群環自体が整数環なので CBO5 の計算に戻ります。

## 6. 演習

<a id="ex-cbo8-a01"></a>

### CBO8-A01 群環の積
- Level: A

$G=\langle t\rangle\cong\mathbb Z$ とする。$(1-2t)(t^{-1}+t)$ とその増大写像による像を求めよ。

<!-- solution-start -->
**詳細解答**

[整数群環](#def-cbo8-integral-group-ring) の積では分配し、群元を掛ける。

$$
\begin{aligned}
(1-2t)(t^{-1}+t)
&=t^{-1}+t-2tt^{-1}-2tt\\
&=t^{-1}+t-2-2t^2.
\end{aligned}
$$

[増大写像と整数交叉数](#prop-cbo8-augmentation) により係数の総和は $1+1-2-2=-2$。因子の像は $1-2=-1$ と $1+1=2$ なので積は $(-1)2=-2$ と一致する。
<!-- solution-end -->

<a id="ex-cbo8-a02"></a>

### CBO8-A02 整数に戻す前の交叉係数
- Level: A

$G=\langle t\rangle\cong\mathbb Z$ とする。交点の符号とラベルが $(+,t),(+,1),(-,t),(-,t^2)$ である。群環交叉係数と整数交叉数を求めよ。

<!-- solution-start -->
**詳細解答**

[群環交叉係数](#def-cbo8-group-ring-intersection) で四項を足す。

$$
m=t+1-t-t^2=1-t^2.
$$

$t^2$ と $1$ は異なる群元なので $m\ne0$。[増大写像と整数交叉数](#prop-cbo8-augmentation) より整数交叉数は $1-1=0$。整数の零から群環の零は従わない。
<!-- solution-end -->

<a id="ex-cbo8-a03"></a>

### CBO8-A03 持上げの向き
- Level: A

円周の普遍被覆 $\mathbb R\to S^1$ を $u\mapsto e^{2\pi i u}$ とし、正の一周を $t$ とする。本講の右作用で $u\cdot t^3$ と $(u\cdot t^3)\cdot t^{-2}$ を求めよ。

<!-- solution-start -->
**詳細解答**

[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) により、正向きの一周を $t$ としたとき $t^n$ は符号付きで $n$ 周するループの道ホモトピー類を表す。本講の右作用は代表ループの逆走を先頭に付けるので、$t^3$ は実直線上で $-3$ の移動、$t^{-2}$ は $+2$ の移動である。

$$
u\cdot t^3=u-3,\qquad
(u-3)\cdot t^{-2}=u-3+2=u-1.
$$

$t^3t^{-2}=t$ であり、$u\cdot t=u-1$ と一致する。投影は整数の平行移動で変わらない。
<!-- solution-end -->

<a id="ex-cbo8-a04"></a>

### CBO8-A04 一つの道と向きを変える
- Level: A

$G=\langle t\rangle\cong\mathbb Z$ とする。$m=1-t^2$、上側への道の変更を $a=t$、下側への道の変更を $b=t^{-2}$ とし、下側芯だけ向きを反転する。新しい係数を求めよ。

<!-- solution-start -->
**詳細解答**

[基点の道と向きの変更則](#prop-cbo8-path-change) で $s=1$、下側の符号を $-1$ として代入する。

$$
\begin{aligned}
m'&=-t^{-2}(1-t^2)t^{-1}\\
&=-t^{-3}+t^{-1}.
\end{aligned}
$$

[増大写像と整数交叉数](#prop-cbo8-augmentation) による像は零であり、整数の交叉数が符号反転しても零のままである。異なる指数の項が残るので群環係数は非零。
<!-- solution-end -->

<a id="ex-cbo8-b01"></a>

### CBO8-B01 非可換な係数の変更
- Level: B

$G$ を $a,b$ で生成される自由群とする。$m=ab-ba$、上側への道の変更を $b$、下側への道の変更を $a$ とする。向きを変えないときの係数を求め、積の順序を交換した式と比較せよ。

<!-- solution-start -->
**詳細解答**

[基点の道と向きの変更則](#prop-cbo8-path-change) により

$$
\begin{aligned}
m'&=a(ab-ba)b^{-1}\\
&=a^2bb^{-1}-abab^{-1}\\
&=a^2-abab^{-1}.
\end{aligned}
$$

一方、順序を交換した式は

$$
b^{-1}(ab-ba)a
=b^{-1}aba-a^2.
$$

[自由群の既約語の一意性](../../ATOP/ATOP8/index.md#prop-atop8-reduced-word) により、$a^2,abab^{-1},b^{-1}aba$ は互いに異なる群元である。したがって両式は一致しない。例えば $a^2$ の係数は正しい式では $1$、誤った式では $-1$ である。
<!-- solution-end -->

<a id="ex-cbo8-b02"></a>

### CBO8-B02 閉路の障害
- Level: B

同じ二球の異符号の交点 $x,y$ が $G=\langle t\rangle\cong\mathbb Z$ で $g_x=t^2,g_y=t$ を持つとする。$x$ から $y$ への各球内の道を $u,v$ とする。$v*\bar u$ の基点変更後の群元を求め、これを境界とする $W$ 内の円板写像が存在するか判定せよ。

<!-- solution-start -->
**詳細解答**

[交点ラベルと二点を結ぶ閉路](#prop-cbo8-loop-label) の証明の等式に値を代入する。

$$
[\beta_{j,x}*v*\bar u*\bar\beta_{j,x}]
=g_y g_x^{-1}=t\,t^{-2}=t^{-1}.
$$

$t^{-1}\ne1$ なので [基本群の基点変更](../../ATOP/ATOP4/index.md#thm-atop4-basepoint-change) の同型性から、$v*\bar u$ は $x$ に基づく自明なループではない。円板に延長できれば円板の可縮性から境界のループは自明になるため矛盾する。よってその円板写像は存在しない。なお、逆にラベルが等しい場合でも埋め込まれた Whitney 円板の存在まではこの判定では保証しない。
<!-- solution-end -->

<a id="ex-cbo8-b03"></a>

### CBO8-B03 二つの次数で基底を変える
- Level: B

$R=\mathbb Z[\langle t\rangle]$ とし、下側二個、上側二個の右自由加群の境界行列を

$$
D=\begin{pmatrix}t&1-t\\0&1\end{pmatrix}
$$

とする。上側の第一の道に $t$ を、下側の第二の道に $t^2$ を先に付け、下側の第一の向きを反転する。新しい境界行列を求めよ。

<!-- solution-start -->
**詳細解答**

[基点の道と向きの変更則](#prop-cbo8-path-change) より上側の基底変更と下側の逆基底変更は

$$
P=\begin{pmatrix}t^{-1}&0\\0&1\end{pmatrix},
\qquad
Q^{-1}=\begin{pmatrix}-1&0\\0&t^2\end{pmatrix}.
$$

まず列に対応する積を取る。

$$
DP=\begin{pmatrix}tt^{-1}&1-t\\0&1\end{pmatrix}
=\begin{pmatrix}1&1-t\\0&1\end{pmatrix}.
$$

次に行に対応する積を取る。

$$
D'=Q^{-1}DP
=\begin{pmatrix}-1&t-1\\0&t^2\end{pmatrix}.
$$

上側から下側への写像自体は同じで、座標だけが変わった。[増大写像と整数交叉数](#prop-cbo8-augmentation) を成分ごとに適用すると、元の行列の第一列の像は $(1,0)^{\mathsf T}$、新しい第一列では $(-1,0)^{\mathsf T}$ であり、下側の第一の向きの反転と整合する。
<!-- solution-end -->

<a id="ex-cbo8-b04"></a>

### CBO8-B04 整数で可逆でも群環では非可逆
- Level: B

$R=\mathbb Z[G]$、$G=\{1,t\}$、$t^2=1$ とする。元 $r=2-t$ の増大写像による像を求め、$r$ が $R$ の単元か判定せよ。

<!-- solution-start -->
**詳細解答**

[増大写像と整数交叉数](#prop-cbo8-augmentation) から $\operatorname{aug}(r)=2-1=1$ である。

[整数群環](#def-cbo8-integral-group-ring) の任意の元は $u+vt$（$u,v\in\mathbb Z$）と一意に書ける。右逆元の候補を $u+vt$ とすれば

$$
\begin{aligned}
(2-t)(u+vt)
&=2u+2vt-ut-vt^2\\
&=(2u-v)+(2v-u)t.
\end{aligned}
$$

これが $1$ なら $2u-v=1$、$2v-u=0$ である。第二式から $u=2v$ を第一式へ代入すると $3v=1$ となり、整数解はない。右逆元すら存在しないので単元ではない。整数への写像が可逆な像を持つことは群環での可逆性を保証しない。
<!-- solution-end -->

<a id="ex-cbo8-b05"></a>

### CBO8-B05 持上げのシートから境界を読む
- Level: B

$G$ は $a,b$ を生成元とする自由群とする。上側と下側にそれぞれ二個のハンドルがある。各交点 $x$ で、基点から $x$ への補助道 $\eta_x$ に対して、付着球側の道は $\ell_p*\eta_x$、ベルト球側の道は $\ell_q*\eta_x$ と端点固定でホモトピックであるとする。交点の全データは次の通りである。

| 上側 $i$ | 下側 $j$ | 符号 | $p$ | $q$ |
|---|---|---|---|---|
| 1 | 1 | $+$ | $a$ | $b$ |
| 1 | 1 | $-$ | $1$ | $b$ |
| 1 | 2 | $+$ | $b$ | $ab$ |
| 2 | 2 | $-$ | $a$ | $a$ |

各交点で下側の持上げをどの群元を右から作用させれば上側の持上げに一致するか求め、境界行列とその整数係数への像を求めよ。

<!-- solution-start -->
**詳細解答**

[群環交叉係数](#def-cbo8-group-ring-intersection) のラベルは

$$
g_x=[\ell_q*\eta_x*\bar\eta_x*\bar\ell_p]
=qp^{-1}.
$$

[群環交叉係数と持上げ境界の対応](#prop-cbo8-lifted-intersection-boundary) より下側の持上げを右から $g_x$ で移動すればよい。順に $ba^{-1}$、$b$、$(ab)b^{-1}=a$、$aa^{-1}=1$ となる。符号を付けると

$$
\widetilde d f_1=e_1(ba^{-1}-b)+e_2 a,\qquad
\widetilde d f_2=-e_2.
$$

行は下側、列は上側なので、交点のない組も含めて

$$
D=\begin{pmatrix}ba^{-1}-b&0\\a&-1\end{pmatrix}.
$$

[増大写像と整数交叉数](#prop-cbo8-augmentation) を成分ごとに適用すると第一成分は $1-1=0$ となり、

$$
\operatorname{aug}(D)=\begin{pmatrix}0&0\\1&-1\end{pmatrix}.
$$

群環では $ba^{-1}$ と $b$ は異なるので最初の成分は非零である。この成分は二つの異なる持上げへの寄与を区別している。
<!-- solution-end -->

<a id="ex-cbo8-c01"></a>

### CBO8-C01 非可換な三項鎖
- Level: C

$G$ を $a,b$ で生成される自由群、$R=\mathbb Z[G]$ とし、右加群の三項鎖の候補を

$$
0\to R\xrightarrow{D_4}R^2\xrightarrow{D_3}R\to0,
$$

$$
D_4=\begin{pmatrix}-a\\1\end{pmatrix},
\qquad D_3=\begin{pmatrix}1&a\end{pmatrix}
$$

とする。右端は次数2とする。

1. 鎖複体であり非輪状であることを示せ。
2. 中央の二つの基底への道にそれぞれ $b,a$ を先に付ける。次数2と4の基底は変えない。新しい二つの境界行列を求め、合成を直接検算せよ。
3. 中央の新基底で核を生成する列を求めよ。

<!-- solution-start -->
**詳細解答**

1. 右加群なので座標列に行列を左から作用させる。合成は

$$
D_3D_4=-a+a=0.
$$

また $D_4z=(-az,z)^{\mathsf T}=0$ なら第二成分から $z=0$ で単射である。$D_3(x,y)^{\mathsf T}=x+ay$ が零となる条件は $x=-ay$。従って核は $\{(-ay,y)^{\mathsf T}:y\in R\}$ であり、これは $D_4$ の像そのものである。任意の $r\in R$ に対し $D_3(r,0)^{\mathsf T}=r$ だから全射である。全次数で [非輪状性](../CBO3/index.md#def-cbo3-acyclic) の核像一致が成立する。

2. [基点の道と向きの変更則](#prop-cbo8-path-change) より中央の基底変更行列は

$$
Q=\begin{pmatrix}b^{-1}&0\\0&a^{-1}\end{pmatrix},
\qquad Q^{-1}=\begin{pmatrix}b&0\\0&a\end{pmatrix}.
$$

次数4から中央へは到着側を変えるので

$$
D'_4=Q^{-1}D_4
=\begin{pmatrix}-ba\\a\end{pmatrix}.
$$

中央から次数2へは出発側を変えるので

$$
D'_3=D_3Q=\begin{pmatrix}b^{-1}&1\end{pmatrix}.
$$

積の順序を保って掛けると

$$
D'_3D'_4=-b^{-1}ba+a=-a+a=0.
$$

同じ中央の基底変更が二つの境界へ逆向きに作用したため、合成は依然として零になる。

3. 新しい座標を $(u,v)^{\mathsf T}$ とすれば核の条件は $b^{-1}u+v=0$、両辺を左から $b$ 倍して $u=-bv$ である。核は $(-b,1)^{\mathsf T}$ の右 $R$ 倍全体。$D'_4$ はこの列の右 $a$ 倍であり、$a$ が単元なので二つが生成する右部分加群は一致する。従って新しい座標でも非輪状性が保たれる。

これは群環上の代数的な鎖の計算例であり、この行列がある特定のコボルディズムを実現するとの主張ではない。
<!-- solution-end -->

## 7. まとめ

基点からの道を選ぶと、交点の符号に群元を添えられます。群環での係数は普遍被覆上でどの持上げの芯が境界に現れるかを記録します。基点への道と向きの変更は単元による基底変更であり、整数への増大写像は元の交叉数を回復します。

入口包含がホモトピー同値である場合、普遍被覆上の鎖は有限階数自由加群からなる非輪状な鎖です。しかし非可換環での可逆基底変更を整数の場合の基本変形と同一視することはできません。次講ではその差を記録する代数的な量を構成します。
