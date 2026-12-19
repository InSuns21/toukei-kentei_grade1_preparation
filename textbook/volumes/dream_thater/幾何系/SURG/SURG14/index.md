# SURG14 MilnorのS^3束から7次元球面を作る・ホモトピー球面判定・微分同相障害

## 1. 位相球面でも滑らかな構造は違い得るか

[次元6以上の滑らかなホモトピー球面の位相同相](../../CBO/CBO12/index.md#thm-cbo12-high-dimensional-poincare) から、7次元の滑らかなホモトピー球面は位相的には標準です。これだけでは滑らかな座標を保つ同相の存在は分かりません。本講では $S^4$ 上の $S^3$ 束を作り、そのホモロジーと、境界を持つ8次元多様体の特性数を別々に計算します。

四元数 $\mathbb H$ は実基底 $1,i,j,k$ を持ち、$i^2=j^2=k^2=ijk=-1$ を満たす実4次元の代数です。四元数の共役を $\bar v$ と書くと $v\bar v=|v|^2$、非零なら $v^{-1}=\bar v/|v|^2$ です。ノルムは $|vw|=|v||w|$ を満たします（$vw\overline{vw}=v(w\bar w)\bar v$）。単位四元数全体は積について群をなし、その空間は $S^3$ です。以下では指数の $j$ と四元数の基底の $j$ は文脈で区別します。$D^r$ は閉単位円板、$S^{r-1}$ はその境界の単位球面を表します。

## 2. 赤道上の貼り合わせを選ぶ

[ベクトル束のGrassmann分類](../../HTOP/HTOP13/index.md#thm-htop13-classification) では大域的な束を分類写像で表しました。球面上では北半球と南半球をそれぞれ自明束とし、赤道でファイバーを同一視する写像を指定する方が計算しやすくなります。この赤道上の clutching 写像（貼り合わせ写像）が束の情報を担います。向き付き実ベクトル束では局所枠を移す線形同型が正の行列式を持つように選びます。ファイバーのノルムを保つ貼り合わせなら、長さ1以下のベクトルだけを集めた単位円板束と、長さ1のベクトルだけを集めた単位球面束も得られます。赤道に沿った襟近傍では赤道座標にだけ依存するようにして滑らかな束を作ります。

<a id="def-surg14-bundle"></a>

<!-- formal-statement-start -->
> **定義（Milnorの四元数貼り合わせ束）**
> 整数 $h,j$ に対し、$S^4$ を二つの4円板に分け、赤道 $S^3$ で二つの自明実4次元ベクトル束を

$$
(u,v)_-\sim(u,u^h v u^j)_+
$$

> により貼り合わせた向き付き実4次元ベクトル束を $\xi_{h,j}$ とする。$u$ は単位四元数、$v\in\mathbb H$ である。単位円板束を $W_{h,j}=D(\xi_{h,j})$、単位球面束を $M_{h,j}=S(\xi_{h,j})$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg14-bundle -->
**定義の確認**：$h=j=0$ では赤道の写像は $v\mapsto v$ で、二つの自明束の枠がそのまま一致します。従って $\xi_{0,0}=S^4\times\mathbb R^4$、$M_{0,0}=S^4\times S^3$、$W_{0,0}=S^4\times D^4$ です。

一般の $h,j$ でも、固定した $u$ に対する線形写像を $T_u(v)=u^hvu^j$ とおきます。四元数の積の実双線形性から $T_u$ は実線形で、逆は $w\mapsto u^{-h}wu^{-j}$ です。第1節で確認した $|vw|=|v||w|$ を二度使うと、

$$
|T_u(v)|=|u^h||v||u^j|=|v|
$$

です。ここで $|u|=|u^{-1}|=1$ なので、負の指数でも各冪のノルムは1です。

実正規直交基底 $1,i,j,k$ における $T_u$ の行列を $A(u)$ とします。任意の実座標列 $z$ に対し $|A(u)z|^2=|z|^2$ です。内積をノルムから復元する式

$$
2\langle v,w\rangle=|v+w|^2-|v|^2-|w|^2
$$

を $T_u(v),T_u(w)$ に適用すると内積も保存されます。従って列ベクトル同士の内積は元の基底と同じです。

$$
A(u)^{\mathsf T}A(u)=I_4,\qquad
(\det A(u))^2=1.
$$

第二式は第一式の行列式を取って得られます。単位四元数の逆元は共役なので、負の指数も含めて $A(u)$ は $u$ に滑らかに依存します。

$S^3$ は連結で $A(1)=I_4$ ですから、連続な行列式は全域で $+1$ となります。これは向きを保つ条件です。ノルム保存により円板と球面はそれぞれ自分自身へ移り、向きと計量を保つ滑らかな遷移写像として貼り合わせられます。
<!-- definition-example-end -->

基底の次元4と球面ファイバーの次元3を足して $M_{h,j}$ は閉滑らかな7次元多様体です。$W_{h,j}$ はコンパクト滑らかな8次元多様体で境界 $M_{h,j}$ を持ちます。ファイバーを $t v$ ($0\le t\le1$) で縮めると、遷移写像が線形なので大域的な変形収縮となり、$W_{h,j}$ は零切断（各ファイバーの原点を集めた $S^4$）とホモトピー同値です。

## 3. Euler数と球面束のホモロジー

向き付き実4次元束の Euler 類は、零切断を避ける切断を作る障害を整数係数4次コホモロジーで測る特性類です。[Euler 形式](../../GBG/GBG24/index.md#def-gbg24-euler) はその実係数の代表でした。球面 $S^4$ 上では正の生成元 $x\in H^4(S^4;\mathbb Z)$ を固定し、Euler 類を $d x$ と書けば整数 $d$ が Euler 数です。向きは赤道の障害の次数が正に数えられる規約に取ります。球面束の切断を南半球で定数 $1$ とすると、北半球で延長すべき赤道の写像は $u\mapsto u^h1u^j=u^{h+j}$ です。Euler 類とこの障害次数の一致を使います（Milnor–Stasheff, *Characteristic Classes* (1974), §§9, 12 の Euler 類・障害の記述）。

<a id="prop-surg14-euler"></a>

<!-- formal-statement-start -->
> **命題（貼り合わせのEuler数）**
> 向きの規約を上のように固定すると $\xi_{h,j}$ の Euler 類は

$$
e(\xi_{h,j})=(h+j)x
$$

> である。
<!-- formal-statement-end -->

指数の加算と写像の位相的次数が一致する理由を確認します。向き付き球面の自己写像 $a$ の次数は、最上次コホモロジーの生成元 $\omega$ に対する引き戻し $a^*\omega=(\deg a)\omega$ の整数係数です。

<!-- proof-start -->
### 証明

$S^3$ の積写像を $m:S^3\times S^3\to S^3$ とし、$\omega\in H^3(S^3;\mathbb Z)$ を生成元とします。[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology) と [コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) により $H^3(S^3\times S^3)$ の基底は二つの射影 $\operatorname{pr}_1,\operatorname{pr}_2$ からの引き戻しです。それぞれ $S^3\times\{1\},\{1\}\times S^3$ に制限すると $m$ は恒等写像ですから、

$$
m^*\omega=\operatorname{pr}_1^*\omega+\operatorname{pr}_2^*\omega.
$$

二つの写像 $a,b:S^3\to S^3$ の点ごとの積 $ab=m\circ(a,b)$ に対して、[引き戻しの合成則](../../ATOP/ATOP28/index.md#thm-atop28-pullback) により

$$
\begin{aligned}
(ab)^*\omega
&=(a,b)^*m^*\omega\\
&=a^*\omega+b^*\omega\\
&=(\deg a+\deg b)\omega.
\end{aligned}
$$

従って $\deg(ab)=\deg a+\deg b$ です。恒等写像は次数1、定数写像は次数0です。逆元写像と恒等写像の積は定数なので逆元写像の次数は $-1$。正負の整数回の積に帰納的に適用すれば $u\mapsto u^d$ の次数は $d$ です。赤道の延長障害に $d=h+j$ を代入すると結論を得ます。
<!-- proof-end -->

Euler 数だけで球面束のホモロジーをどこまで決められるかを、二つの半球に対応する開被覆で計算します。以下ではホモロジー・コホモロジーの係数を、特に断らない限り整数とします。$H_r$ は次数 $r$ のホモロジー、$H^r$ は次数 $r$ のコホモロジーです。

<a id="thm-surg14-homology"></a>

<!-- formal-statement-start -->
> **定理（球面束のホモロジー計算）**
> $d=h+j$ とする。$M_{h,j}$ は単連結で、$H_0=H_7=\mathbb Z$、$H_1,H_2,H_5,H_6$ は零であり、

$$
H_4=\ker(d:\mathbb Z\to\mathbb Z),\qquad
H_3=\mathbb Z/d\mathbb Z.
$$

> 特に $d=\pm1$ なら $M_{h,j}$ は $S^7$ とホモトピー同値である。
<!-- formal-statement-end -->

見取り図：各半球側は $S^3$ に縮み、共通部分は $S^3\times S^3$ に縮みます。共通部分の基底方向の生成元が貼り合わせの次数だけファイバー方向に移ります。

<!-- proof-start -->
### 証明

二つの開半球を赤道の襟まで広げ、その逆像を $A,B$ とします。$A,B$ は $S^3$ に変形収縮し、共通部分は $S^3_u\times S^3_v$ に変形収縮します。三つとも連結で単連結なので [van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) により $\pi_1(M_{h,j})=1$ です。

[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology) による共通部分の非零群は $H_0=\mathbb Z,H_3=\mathbb Z^2,H_6=\mathbb Z$ です。$H_3$ の基底を $(u,1),(1,v)$ の球面の基本類とします。南側の包含を収縮と合成するとファイバー座標 $v$ へ射影するので、この基底は $0,1$ に移ります。北側は $u^hvu^j$ へ移るので、[貼り合わせのEuler数](#prop-surg14-euler) の次数計算により像は $d,1$ です。

[Mayer–Vietoris完全列](../../ATOP/ATOP20/index.md#thm-atop20-mayer-vietoris) の二包含の差を取る写像は、南側の係数を第一成分、北側の係数を第二成分とし、共通部分の二つの基底の係数を $(a,b)$ と書くと

$$
F(a,b)=(b,-da-b).
$$

従って該当する部分は

$$
0\longrightarrow H_4(M)\longrightarrow \mathbb Z^2
\xrightarrow{F}\mathbb Z^2
\longrightarrow H_3(M)\longrightarrow0.
$$

$F(a,b)=0$ なら $b=0$ と $da=0$ なので核は $\ker(d)$ です。余核では $F(0,1)=(1,-1)$ を零とするため、任意の $(x,y)$ は $(0,x+y)$ に等しくなります。残る関係 $F(1,0)=(0,-d)$ により余核は $\mathbb Z/d\mathbb Z$ です。

次数7では $H_7(A)\oplus H_7(B)=H_6(A)\oplus H_6(B)=0$、共通部分の $H_6=\mathbb Z$ なので $H_7(M)\cong\mathbb Z$。次数6では $H_6(A)\oplus H_6(B)=H_5(A\cap B)=0$ なので零です。次数5も前後の群が零です。次数2は両側が零、次数1では共通部分の $H_0$ から各開集合の $H_0$ への写像が $1\mapsto(1,-1)$ で単射なので零です。次数0は連結性から $\mathbb Z$、7より高次は多様体の次元から零です。

$d=\pm1$ なら $H_3=H_4=0$。閉滑らかな多様体は有限CW型を持ちます。小さな座標円板の外を一点に潰す写像 $M\to D^7/\partial D^7=S^7$ は、向きを整えると次数1です。これは基本類を局所相対群 $H_7(D^7,\partial D^7)=\mathbb Z$ の生成元へ送ることから分かります。連結性と上のホモロジー計算により、この写像は全次数で整数ホモロジー同型です。単連結性とCW型を確認済みなので [単連結CW複体のホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead) によりホモトピー同値です。
<!-- proof-end -->

以降 $d=1$ に限定します。$k=h-j$ と置くと $2h=1+k,2j=1-k$ なので $k$ は奇数です。例えば $(h,j)=(2,-1)$ は $d=1,k=3$ です。[次元6以上の滑らかなホモトピー球面の位相同相](../../CBO/CBO12/index.md#thm-cbo12-high-dimensional-poincare) を適用できるため、全てのこの束の全空間は位相球面です。

## 4. 円板束の交叉形式と整数特性数

位相同相の判定には境界のホモロジーを使いました。滑らかさの判定には境界を埋める $W=W_{h,j}$ の中間次数の情報を使います。$\rho:W\to S^4$ を射影、$\alpha=\rho^*x$ とします。零切断への変形収縮から $H^4(W)=\mathbb Z\alpha$ です。

$M=\partial W$ はホモトピー球面なので $H^3(M)=H^4(M)=0$。[相対コホモロジーの長完全列](../../ATOP/ATOP28/index.md#thm-atop28-relative-exact) の該当部分は

$$
0=H^3(M)\longrightarrow H^4(W,M)\xrightarrow{i}H^4(W)\longrightarrow H^4(M)=0
$$

です。$i$ は相対コホモロジーから絶対コホモロジーへの自然な写像で、完全性から単射かつ全射です。向き付き円板束の Thom 類 $U\in H^4(W,M)$ は各ファイバーの相対基本類に評価すると1となる類です。Thom 同型は $a\mapsto\rho^*a\smile U$ であり、零切断での $U$ の絶対類の制限は Euler 類になります。これらは Milnor–Stasheff, *Characteristic Classes*, §§9–10 の文献入力です。従って $i(U)=\rho^*e(\xi_{h,j})=\alpha$ です。

[SURG4の中間交叉格子](../SURG4/index.md#def-surg4-middle-pairing) の境界付き版では、相対4次類の積を相対基本類で評価します。境界の4次・3次コホモロジーが零なので相対類と絶対類が同型に対応することを今確認しました。相対コホモロジー類 $a,b$ の交叉値は $\langle a\smile b,[W,M]\rangle$ です。$\smile$ はカップ積、角括弧はコホモロジー類をホモロジー類に評価する整数値の対です。4次の類の交換符号は $(-1)^{4\cdot4}=1$ なので形式は対称です。実係数へ移し、基底に関する対称行列の正の固有値数から負の固有値数を引いた整数を符号数とし、$\sigma(W)$ と書きます。

<a id="prop-surg14-intersection"></a>

<!-- formal-statement-start -->
> **命題（Milnor円板束の交叉形式）**
> $h+j=1$ とし、$W=W_{h,j}$、$M=\partial W$ とする。$H^4(W,M;\mathbb Z)$ の生成元 $U$ による中間交叉形式は $(1)$ であり、符号数 $\sigma(W)$ は1である。ここで符号数は実対称交叉形式の正の固有値数から負の固有値数を引いた整数である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

Thom 同型により $\langle \rho^*x\smile U,[W,M]\rangle=\langle x,[S^4]\rangle=1$ です。$i(U)=\alpha$ なので相対積 $U\smile U$ の一方の因子を絶対類として読めば、

$$
\langle U\smile U,[W,M]\rangle
=\langle \alpha\smile U,[W,M]\rangle=1.
$$

相対4次群は $U$ による自由階数1なので、$aU,bU$ の交叉値は双線形性から $ab$ です。従って行列 $(1)$ は正の固有値を1個、負を0個持ち、符号数は1です。幾何学的には零切断の自己交叉がその法束 $\xi_{h,j}$ の Euler 数1であることを表します。
<!-- proof-end -->

[Pontryagin 形式](../../GBG/GBG24/index.md#def-gbg24-pontryagin) の実係数類に対応する整数係数の特性類を使います。基底空間 $B$ 上の実束 $E$ の第一・第二 Pontryagin 類は

$$
p_1(E)=-c_2(E\otimes_{\mathbb R}\mathbb C)
\in H^4(B;\mathbb Z),
$$

$$
p_2(E)=c_4(E\otimes_{\mathbb R}\mathbb C)
\in H^8(B;\mathbb Z)
$$

です。ここで $E\otimes_{\mathbb R}\mathbb C$ は各ファイバーを複素化した束です。$c_i$ は整数係数 Chern 類であり、ここでは自然性、安定性、第一類の直和加法性を Milnor–Stasheff, §§14–15 の文献入力とします。ここでは整数係数の特性類を別途用いており、実係数の曲率形式の構成だけでは整数性は保証されません。

Milnor の原論文 [On Manifolds Homeomorphic to the 7-Sphere](https://doi.org/10.2307/1969983), Ann. of Math. 64 (1956), 399–405, Lemma 3 (pp.402–403) の四元数束の計算を引用します。符号は生成元・貼り合わせ規約の選び方に依存しますが、同一規約で

$$
p_1(\xi_{h,j})=\pm2(h-j)x
$$

です。係数2の決定には四元数射影平面の特性類の計算が必要で、本講ではこの補題を外部入力にします。

円板束の接束は、接続を選べば垂直方向と水平方向に分解され、

$$
TW\cong \rho^*\xi_{h,j}\oplus\rho^*TS^4.
$$

垂直接空間はファイバーの実4次元ベクトル空間、水平方向は射影の微分で基底の接空間と同型です。$TS^4\oplus\varepsilon^1\cong\varepsilon^5$ は外向き単位法線を加えた自明化なので $p_1(TS^4)=0$。直和公式と自然性で $p_1(TW)=\rho^*p_1(\xi_{h,j})+\rho^*p_1(TS^4)$ となり、

$$
p_1(TW)=\pm2k\alpha,\qquad k=h-j.
$$

## 5. 境界の滑らかな不変量を作る

境界を持つ多様体の Pontryagin 類の二乗をそのまま絶対基本類に評価できません。そこで相対類への持ち上げを使います。以下、相対4次類 $a$ の二乗 $a^2$ はカップ積 $a\smile a$ を意味します。まず埋め方ごとに整数を計算し、その合同類が埋め方に依存しないことを次の定理で示します。

<a id="def-surg14-lambda"></a>

<!-- formal-statement-start -->
> **定義（Milnor不変量）**
> 閉向き付き滑らかな7次元多様体 $M$ が $H^3(M;\mathbb Z)=H^4(M;\mathbb Z)=0$ を満たし、コンパクト向き付き滑らかな8次元多様体 $W$ の向き付き境界であるとする。$i:H^4(W,M;\mathbb Z)\to H^4(W;\mathbb Z)$ は同型であるから、

$$
q(W)=\langle (i^{-1}p_1(TW))^2,[W,M]\rangle
$$

> とおく。相対4次交叉形式の符号数を $\sigma(W)$ とし、

$$
\lambda(M)=2q(W)-\sigma(W)\pmod 7
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg14-lambda -->
**定義の確認**：$M=S^7$、$W=D^8$ とします。境界の3次と4次コホモロジーは零、円板はコンパクト向き付き滑らかな8次元多様体です。$H^4(D^8)=H^4(D^8,S^7)=0$ なので $q=0$、零次元の交叉形式の符号数も0です。従って $\lambda(S^7)=0$。次の定理で埋め方に依存しないことを確認します。
<!-- definition-example-end -->

次の外部入力は Hirzebruch の符号数定理の8次元の場合です。閉向き付き滑らかな8次元多様体 $V$ に対して

$$
45\sigma(V)=\langle 7p_2(TV)-p_1(TV)^2,[V]\rangle .
$$

出典は Milnor の上記原論文 p.400（Hirzebruch の公式の適用）です。符号数定理の一般証明をここでは要求せず、整数係数の Pontryagin 数と合同式を組み合わせます。

<a id="thm-surg14-invariance"></a>

<!-- formal-statement-start -->
> **定理（Milnor不変量の境界独立性）**
> [Milnor不変量](#def-surg14-lambda) の仮定を満たす $M$ について $\lambda(M)$ は選んだ埋め方に依存せず、向きを保つ微分同相で不変である。
<!-- formal-statement-end -->

見取り図：二つの埋め方を片方の向きを反転して貼ると閉8次元多様体になります。その特性数に符号数定理を適用します。

<!-- proof-start -->
### 証明

$\partial W_1=\partial W_2=M$ として $V=W_1\cup_M(-W_2)$ を作ります。滑らかな襟近傍を通じて貼るので $V$ は閉向き付き滑らかな8次元多様体です。

[相対コホモロジーの長完全列](../../ATOP/ATOP28/index.md#thm-atop28-relative-exact) と $H^3(M)=H^4(M)=0$ により、次の自然な写像はすべて同型です。

$$
H^4(V,M)\longrightarrow H^4(V),
$$

$$
H^4(W_a,M)\longrightarrow H^4(W_a)
\quad (a=1,2).
$$

[切除定理](../../ATOP/ATOP19/index.md#thm-atop19-excision) のコホモロジー版（襟近傍を使用）で

$$
H^4(V,M)\cong H^4(W_1,M)\oplus H^4(W_2,M)
$$

です。相対類の二つの成分の混合積は零です。実際、$M$ を潰した商は $W_1/M$ と $W_2/M$ の一点和となり、異なる成分の正次数の類は両成分への制限で零になるため積も零です。

相対基本類は第一成分の基本類と第二成分の負の基本類に対応します。従って中間交叉形式は $W_1$ の形式と $W_2$ の形式の負の直和です。符号数は

$$
\sigma(V)=\sigma(W_1)-\sigma(W_2).
$$

各側の包含に沿って $TV$ を制限すると、その側の接束と同型です。境界でも襟の法方向を含めて階数8です。従って特性類の自然性から $p_1(TV)$ の各側への制限は $p_1(TW_a)$ です。相対持ち上げが一意であるため、同じ直和計算で

$$
\langle p_1(TV)^2,[V]\rangle=q(W_1)-q(W_2).
$$

これを $q(V)$ と略記します。符号数定理を移項すると $q(V)+45\sigma(V)=7\langle p_2(TV),[V]\rangle$。右辺は7の倍数なので $q(V)+3\sigma(V)\equiv0\pmod7$。両辺を2倍し、$6\equiv-1\pmod7$ を使うと $2q(V)-\sigma(V)\equiv0$ です。上の二つの差の式を代入すれば

$$
2q(W_1)-\sigma(W_1)\equiv
2q(W_2)-\sigma(W_2)\pmod7.
$$

従って埋め方に依存しません。向きを保つ微分同相 $M\to M'$ があれば、境界の標識をその写像で変更して同じ埋め方を用いられるため、不変性が従います。
<!-- proof-end -->

この議論は Milnor の原論文 Theorem 1, Lemma 1 (pp.399–401) の合同式を再構成したものです。向きを反転すると評価する基本類と符号数の符号が逆になるので $\lambda(-M)=-\lambda(M)$ です。

## 6. エキゾチック7球面の具体例

標準球面と同相だが微分同相ではない滑らかな多様体が、ここで構成するエキゾチック球面です。以上の二つの判定を組み合わせます。

<a id="thm-surg14-obstruction"></a>

<!-- formal-statement-start -->
> **定理（Milnorの滑らかな障害）**
> 整数 $h,j$ が $h+j=1$ を満たすとき、$M_{h,j}$ は $S^7$ と位相同相である。さらに $k=h-j$ とすると

$$
\lambda(M_{h,j})=k^2-1\pmod7.
$$

> 従って $k^2\not\equiv1\pmod7$ なら標準 $S^7$ と微分同相ではない。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[球面束のホモロジー計算](#thm-surg14-homology) に $d=1$ を代入し、[次元6以上の滑らかなホモトピー球面の位相同相](../../CBO/CBO12/index.md#thm-cbo12-high-dimensional-poincare) を適用すると位相同相が得られます。

円板束 $W$ はこの球面を境界に持ち、[Milnor円板束の交叉形式](#prop-surg14-intersection) により $\sigma(W)=1$ です。$\alpha=i(U)$ と $p_1(TW)=\pm2k\alpha$ から、相対持ち上げは $\pm2kU$ です。従って

$$
q(W)=4k^2\langle U^2,[W,M]\rangle=4k^2.
$$

[Milnor不変量の境界独立性](#thm-surg14-invariance) により境界の値は

$$
\lambda(M)=8k^2-1\equiv k^2-1\pmod7.
$$

標準球面は円板で埋めると零です。非零類は向きを反転しても非零であり、向きを保つ場合も保たない場合も標準球面との微分同相は存在しません。
<!-- proof-end -->

例えば $(h,j)=(2,-1)$ なら $d=1,k=3$。$q=36,\sigma=1$ なので $2q-\sigma=71\equiv1$ です。これはエキゾチック球面を一つ具体的に与えます。一方 $k^2\equiv1$ の場合は、この障害が零というだけで標準球面だと判定できません。全微分同相型の分類には次講の群構造が必要です。

## 7. 演習

<a id="ex-surg14-a01"></a>

### SURG14-A01 貼り合わせの逆

- Level: A

単位四元数 $u$、整数 $h,j$ に対する $v\mapsto u^hvu^j$ の逆写像を求め、$v$ の長さが保存されることを示してください。

<!-- solution-start -->
**詳細解答**

左に $u^{-h}$、右に $u^{-j}$ を掛けると $v$ が復元されるので逆は $w\mapsto u^{-h}wu^{-j}$ です。四元数のノルムは積で掛け算になり $|u|=1$ なので $|u^hvu^j|=|u|^h|v||u|^j=|v|$。実線形で直交変換です。$u=1$ で恒等写像となり、$S^3$ は連結なので行列式は常に $+1$ です。
<!-- solution-end -->

<a id="ex-surg14-a02"></a>

### SURG14-A02 指数を求める

- Level: A

$h+j=1,\ h-j=5$ を満たす整数 $h,j$ と Euler 数を求めてください。

<!-- solution-start -->
**詳細解答**

二式を加えると $2h=6$ なので $h=3$。引くと $2j=-4$ なので $j=-2$ です。[貼り合わせのEuler数](#prop-surg14-euler) から $h+j=1$ が Euler 数です。
<!-- solution-end -->

<a id="ex-surg14-a03"></a>

### SURG14-A03 球面にならない場合

- Level: A

$h=2,j=1$ の $M_{h,j}$ の $H_3$ を求めてください。

<!-- solution-start -->
**詳細解答**

[球面束のホモロジー計算](#thm-surg14-homology) では $d=h+j=3$ です。$H_3$ は $\mathbb Z/d\mathbb Z=\mathbb Z/3\mathbb Z$。標準 $S^7$ の $H_3$ は零なのでホモトピー同値ではありません。
<!-- solution-end -->

<a id="ex-surg14-a04"></a>

### SURG14-A04 障害の計算

- Level: A

$h+j=1,\ h-j=3$ の場合に $q(W)$ と $\sigma(W)$、$\lambda(M)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[Milnorの滑らかな障害](#thm-surg14-obstruction) の計算で $q=4(3)^2=36$、[Milnor円板束の交叉形式](#prop-surg14-intersection) は $(1)$ なので $\sigma=1$。従って $2q-\sigma=72-1=71\equiv1\pmod7$。非零なので標準球面と微分同相ではありません。
<!-- solution-end -->

<a id="ex-surg14-b01"></a>

### SURG14-B01 完全列を復元する

- Level: B

$d=h+j=0$ とします。本文の Mayer–Vietoris の写像 $(a,b)\mapsto(b,-da-b)$ の核・余核を求め、$H_4(M),H_3(M)$ を計算してください。

<!-- solution-start -->
**詳細解答**

$d=0$ の写像は $(a,b)\mapsto(b,-b)$。核は $b=0$ の組なので $\mathbb Z(1,0)$ です。像は $\mathbb Z(1,-1)$。$(x,y)\mapsto x+y$ は全射で核がその像なので余核は $\mathbb Z$ です。[球面束のホモロジー計算](#thm-surg14-homology) の完全列で前後が零なので $H_4=\ker=\mathbb Z$、$H_3=\operatorname{coker}=\mathbb Z$。Euler 数0のとき標準球面とは異なります。
<!-- solution-end -->

<a id="ex-surg14-b02"></a>

### SURG14-B02 8次元の数の関係

- Level: B

閉向き付き滑らかな8次元多様体 $V$ に対し $45\sigma(V)=7\langle p_2,[V]\rangle-\langle p_1^2,[V]\rangle$ を仮定します。$q(V)=\langle p_1^2,[V]\rangle$ として $2q(V)-\sigma(V)$ が7の倍数であることを示してください。

<!-- solution-start -->
**詳細解答**

移項すると $q(V)+45\sigma(V)=7\langle p_2,[V]\rangle$。右辺は整数の7倍です。$45=42+3$ だから $q+3\sigma\equiv0\pmod7$。2倍すると $2q+6\sigma\equiv0$、$6\equiv-1$ なので $2q-\sigma\equiv0$ です。これは [Milnor不変量の境界独立性](#thm-surg14-invariance) に必要な合同式です。
<!-- solution-end -->

<a id="ex-surg14-b03"></a>

### SURG14-B03 向きを反転する

- Level: B

閉向き付き7次元多様体 $M$ が本文の Milnor 不変量を持つとします。境界向きを反転した $-M$ について $\lambda(-M)=-\lambda(M)$ を示し、非零障害が向きを保たない微分同相も否定する理由を説明してください。

<!-- solution-start -->
**詳細解答**

$W$ が $M$ を境界に持つなら $-W$ が $-M$ を境界に持ちます。接束の Pontryagin 類は向きの選択に依存せず、基本類の符号だけが逆になるので

$$
q(-W)=-q(W).
$$

交叉形式は全成分に $-1$ が掛かるため、正と負の固有値の個数が交換されます。

$$
\sigma(-W)=-\sigma(W).
$$

従って [Milnor不変量](#def-surg14-lambda) に代入すると

$$
\lambda(-M)=-\lambda(M).
$$

標準球面はどちらの向きでも円板で埋められ障害零です。非零類は符号を変えても零にならないので向きを保たない微分同相も存在しません。
<!-- solution-end -->

<a id="ex-surg14-c01"></a>

### SURG14-C01 構成から非標準性まで

- Level: C

$(h,j)=(4,-3)$ とします。

1. $M_{h,j}$ のホモトピー型と位相同相型を判定してください。
2. 円板束の交叉形式と $p_1$ の二乗の相対評価を求めてください。
3. 標準球面との微分同相の可否を判定し、障害零の場合に逆の結論がいえない理由も述べてください。

<!-- solution-start -->
**詳細解答**

(1) $h+j=1$、$h-j=7$ です。[球面束のホモロジー計算](#thm-surg14-homology) により単連結で中間ホモロジーがすべて零、最上次は $\mathbb Z$ なので $S^7$ とホモトピー同値です。[次元6以上の滑らかなホモトピー球面の位相同相](../../CBO/CBO12/index.md#thm-cbo12-high-dimensional-poincare) を次元7で適用し、位相同相を得ます。

(2) $h+j=1$ なので [Milnor円板束の交叉形式](#prop-surg14-intersection) は $(1)$、$\sigma(W)=1$ です。本文の Pontryagin 類の計算に $k=7$ を代入すると

$$
p_1(TW)=\pm14\alpha,\qquad \alpha=\rho^*x
$$

となります。相対生成元 $U$ は $i(U)=\alpha$ を満たすため、

$$
i^{-1}p_1(TW)=\pm14U
$$

です。[Milnor不変量](#def-surg14-lambda) の相対評価は

$$
q(W)=\langle (\pm14U)^2,[W,M]\rangle
=196\langle U^2,[W,M]\rangle=196
$$

となります。

(3) $2q-\sigma=392-1=391=7\cdot55+6$。よって $\lambda=6\ne0$ であり [Milnorの滑らかな障害](#thm-surg14-obstruction) から標準球面とは微分同相でありません。逆に $\lambda=0$ ならこの不変量が区別できないだけです。微分同相の十分条件や全分類は本講の不変量からは得られません。
<!-- solution-end -->
