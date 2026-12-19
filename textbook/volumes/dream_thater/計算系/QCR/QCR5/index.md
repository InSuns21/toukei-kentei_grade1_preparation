# QCR5 量子サイド情報と不確定性

[BB84の基底照合](../QCR4/index.md#def-qcr4-bb84)では、公開した基底に条件付けても送信ビットは一様でした。しかし、盗聴者が量子メモリを持てば、後から基底を知って測定を選べます。ビット列の周辺分布が一様であることと、盗聴者にとって未知であることは違います。本講では一回の最適推測を数値化し、別々の物理系を持つ二人の予測精度が相補的な測定によってどう制約されるかを調べます。

以下、全ての量子系は正の有限次元を持ち、対数の底は2です。$I_E$ は系 $E$ の恒等作用素、$\operatorname{Tr}$ は作用素のトレースを表します。$A\ge B$ は自己共役行列の差 $A-B$ が非負（任意のベクトルの二次形式が非負）であることを表します。

## 1. ビットと量子メモリを一つの状態にする

古典的な値 $x$ が確率 $p_x$ で選ばれ、その値に応じてEveのメモリ $E$ が [密度演算子](../../../応用系/QINF/QINF2/index.md#def-qinf2-ensemble-density) $\rho_E^x$ になるとします。古典レジスタは互いに直交するラベル用ベクトル $|x\rangle$ で表します。確率で重み付けした行列 $A_x=p_x\rho_E^x$ を使うと、値が0確率の場合も統一して記述できます。

既習の[古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state)を、非空有限集合 $\mathcal X$ のラベルと量子系 $E$ のブロックで表すと

$$
\rho_{XE}=\sum_x |x\rangle\langle x|\otimes A_x,
\qquad A_x=p_x\rho_E^x.
$$

逆に、半正定値の行列 $A_x$ のトレース総和が1なら、$p_x=\operatorname{Tr}A_x$ は確率分布です。$p_x>0$ の場合は $\rho_E^x=A_x/p_x$ が密度演算子となります。$p_x=0$ なら非負の固有値の総和が0なので $A_x=0$ であり、条件付き状態は任意に選べます。したがって、このブロック表示は既習の定義と同値です。

<a id="ref-qcr5-cq-blocks"></a>

### 例：直交記録

公平なビットを直交する状態で記録した場合、$A_0=|0\rangle\langle0|/2$、$A_1=|1\rangle\langle1|/2$ です。各射影の固有値は0または1なので両ブロックは非負であり、各トレースは $1/2$、総和は1です。

全体の行列を次の順の積基底で表示します。

$$
|0\rangle_X|0\rangle_E,\quad |0\rangle_X|1\rangle_E,
\quad |1\rangle_X|0\rangle_E,\quad |1\rangle_X|1\rangle_E.
$$

すると $A_0,A_1$ が対角ブロックに並びます。各積基底ベクトルへの作用を調べると固有値は $1/2,0,0,1/2$ です。したがって全体も非負・トレース1です。

[部分トレース](../../../応用系/QINF/QINF3/index.md#def-qinf3-partial-trace) を古典レジスタに取ると $\rho_E=\sum_x A_x$ になります。古典値だけを見れば上の例は公平ですが、Eveは計算基底で測ると値を確実に復元できます。

## 2. 一回で当てる確率とエントロピー

Eveがどんな測定を選んでもよいとします。測定結果を直接回答 $x$ にまとめれば、各回答を表す非負作用素 $M_x$ の和が恒等作用素となる [POVM](../../../応用系/QINF/QINF5/index.md#def-qinf5-povm) で表せます。結果 $x$ を正解する確率への寄与は、事前確率を含む $\operatorname{Tr}(M_x A_x)$ です。

<a id="def-qcr5-guess"></a>

<!-- formal-statement-start -->
> **定義（量子情報付き推測確率）**
>
> 有限の [古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state) $\rho_{XE}$ に対し、量子情報付き推測確率を

$$
p_{\rm g}(X|E)=\max_{\substack{M_x\ge0\\\sum_x M_x=I_E}}
\sum_x\operatorname{Tr}(M_x A_x)
$$

> と定める。測定の結果を古典値の推測とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-qcr5-guess -->
**定義の確認**：[直交記録の例](#ref-qcr5-cq-blocks) では $M_x=|x\rangle\langle x|$ とすれば非負で総和が $I_2$ です。各寄与が $1/2$ なので成功率は1です。確率は1を超えないため最適です。

対して全ての条件付き状態が同じ $\rho$ なら、$t_x=\operatorname{Tr}(M_x\rho)$ は非負で $\sum_x t_x=\operatorname{Tr}\rho=1$ です。成功率 $\sum_x p_xt_x$ は $\max_x p_x$ 以下であり、最大の事前確率を持つ値にだけ恒等作用素を割り当てれば等号になります。
<!-- definition-example-end -->

一般に $p_{\rm g}\ge\max_x p_x\ge1/|\mathcal X|$ です。測定は $0\le M_x\le I_E$ を満たすので実行可能集合は閉かつ有界、有限次元でコンパクトです。連続な目的関数は最大値を取ります。

[MCR3の最小エントロピー](../../MCR/MCR3/index.md#def-mcr3-min-entropy) は最大点確率をビット数に変換しました。量子情報を持つ相手に対しては、全ブロックを同時に上から覆う行列を探すと同じ役割を担う量が得られます。これは後講の秘密性の評価にも直接使える形です。

<a id="def-qcr5-min"></a>

<!-- formal-statement-start -->
> **定義（量子条件付き最小エントロピー）**
>
> 有限の [古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state) に対し、量子条件付き最小エントロピー（conditional min-entropy）を

$$
H_{\min}(X|E)=-\log_2 m,\qquad
m=\min_{Y\ge A_x\ (\forall x)}\operatorname{Tr}Y
$$

> と定める。最小化の変数 $Y$ は $E$ 上の自己共役行列である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-qcr5-min -->
**定義の確認**：公平ビットと独立な状態 $\rho$ なら $A_0=A_1=\rho/2$ です。$Y=\rho/2$ は両差が0で条件を満たし、任意の実行可能な $Y$ は $Y-\rho/2\ge0$ からトレースが $1/2$ 以上です。よって $m=1/2$、値は1ビットです。
<!-- definition-example-end -->

$Y=\rho_E$ は実行可能であり、任意の実行可能な $Y$ は非負でトレースが $\max_xp_x$ 以上です。トレース1以下に探索を制限しても最適値は変わらず、そこでは固有値が0以上1以下です。閉有界集合上で最小値は達成されます。$Y=m\sigma_E$ と正規化すれば、$\sigma_E$ は密度演算子で $A_x\le m\sigma_E$ です。

<a id="thm-qcr5-guess"></a>

<!-- formal-statement-start -->
> **定理（最小エントロピーの推測確率表示）**
>
> 有限の [古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state) に対して

$$
2^{-H_{\min}(X|E)}=p_{\rm g}(X|E)
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

上界行列 $Y$ はどんな測定の成功率も上から抑えます。逆向きは、測定の完全性と成功率の組が作る閉じた[凸錐](../../../応用系/OPT/OPT1/index.md#def-opt1-convex-cone)に対して、達成不可能な成功率を分離する行列を構成します。

<!-- proof-start -->
### 証明

任意の実行可能な $Y$ と $(M_x)$ について、非負作用素の積のトレースは非負です。実際、$\operatorname{Tr}(PQ)=\operatorname{Tr}(\sqrt P Q\sqrt P)\ge0$ です。従って

$$
\sum_x\operatorname{Tr}(M_x A_x)
\le\sum_x\operatorname{Tr}(M_xY)
=\operatorname{Tr}Y.
$$

最大値を $p$ と書くと $p\le m$ です。逆を示すため、自己共役行列 $S$ と実数 $v$ の組の集合

$$
\mathcal C=\left\{
\left(\sum_xN_x,\ \sum_x\operatorname{Tr}(A_x N_x)-t\right):
N_x\ge0,\ t\ge0
\right\}
$$

を考えます。非負倍と加算に閉じた[凸錐](../../../応用系/OPT/OPT1/index.md#def-opt1-convex-cone)です。収束する組の列を取ると、$0\le N_x\le S$ より各 $N_x$ のトレースは一様有界です。有限次元なので全ての $N_x$ が収束する共通部分列を選べます。$t=\sum_x\operatorname{Tr}(A_xN_x)-v$ もそこで収束し、非負性は極限で保たれます。よって $\mathcal C$ は閉です。

任意の $\eta>0$ に対して $w=(I_E,p+\eta)$ は $\mathcal C$ の外にあります。もし含まれれば $N_x$ は和が $I_E$ の測定となり、成功率が $p+\eta+t>p$ となるからです。

組の実内積を $\langle(S,v),(T,u)\rangle=\operatorname{Tr}(ST)+vu$ とします。

$w$ に最も近い錐の点 $z$ が存在します（距離の最小化を有界な閉集合に制限できるためです）。

任意の $c\in\mathcal C$ に対して線分 $z+s(c-z)$ も錐に入るので、$s\in[0,1]$ を動かし、$z,w,c$ は固定します。距離二乗を展開すると

$$
\|z+s(c-z)-w\|^2
=\|z-w\|^2+2s\langle z-w,c-z\rangle+s^2\|c-z\|^2.
$$

$s=0$ で最小なので、$s>0$ で差を $s$ で割って $s\downarrow0$ とすると $\langle z-w,c-z\rangle\ge0$ を得ます。

$c=0,2z$ を代入すると $\langle z-w,z\rangle=0$。従って $z-w=(Y,-a)$ と書けば、

$$
\langle(Y,-a),c\rangle\ge0,\qquad
\langle(Y,-a),w\rangle=-\|z-w\|^2<0.
$$

$c=(0,-t)$ を取ると $a\ge0$。一つの $N_x=|u\rangle\langle u|$ のみを非零とした点から $\langle u|(Y-aA_x)|u\rangle\ge0$、すなわち $Y\ge aA_x$ です。一方 $w$ との内積は

$$
\operatorname{Tr}Y-a(p+\eta)<0.
$$

$a=0$ なら $Y\ge0$ と $\operatorname{Tr}Y<0$ が矛盾するので $a>0$。$Y/a$ は最小化の実行可能点で $\operatorname{Tr}(Y/a)<p+\eta$ です。任意の $\eta>0$ について成立するので $m\le p$。前半と合わせて等号を得ます。
<!-- proof-end -->

この等式により、推測確率が $2^{-k}$ 以下であることと、最小エントロピーが $k$ ビット以上であることを相互に使えます。例えば等事前確率の $|0\rangle,|+\rangle$ の識別では [二つの純粋状態の識別公式](../../../応用系/QINF/QINF10/index.md#prop-qinf10-pure-states) により成功率は $(1+1/\sqrt2)/2$。条件付き最小エントロピーは約0.228ビットです。

## 3. 相補基底と別々の観測者

Aliceの系を $A$、Bobの系を $B$、Eveの系を $E$ とします。Aliceは二つの正規直交基底のいずれかで測定します。計算基底の結果を $Z$、もう一方の基底の結果を $W$ とします。二基底の重なりの最大値 $c=\max_{z,w}|\langle z|w\rangle|^2$ が小さければ、片方の値が分かる状態でも他方の値は散らばります。

Bobは自分の系を測定し、古典記録 $D$ を得るものとします。$D=d$ が分かっても $W$ の候補が複数なら、候補の広がりを平方根の和で測れます。一様な $L$ 候補ならその和の二乗は $L$ です。

<a id="def-qcr5-max"></a>

<!-- formal-statement-start -->
> **定義（古典条件付き最大エントロピー）**
>
> 有限の古典変数 $W,D$ の同時分布 $p(w,d)$ に対し、古典条件付き最大エントロピーを

$$
H_{\max}(W|D)=\log_2\sum_d
\left(\sum_w\sqrt{p(w,d)}\right)^2
$$

> と定める。正確率の $d$ については対数の中身を $\sum_d p(d)(\sum_w\sqrt{p(w|d)})^2$ とも書ける。
<!-- formal-statement-end -->

<!-- definition-example-start: def-qcr5-max -->
**定義の確認**：$D$ が公平ビットで、各 $d$ において $W=d$ が確率 $3/4$、他方が $1/4$ とします。4点の同時確率は $3/8,1/8,1/8,3/8$ で、非負・総和1です。各条件付き平方根和の二乗は $(\sqrt3/2+1/2)^2=1+\sqrt3/2$、その平均も同じなので値は $\log_2(1+\sqrt3/2)$ です。
<!-- definition-example-end -->

<a id="thm-qcr5-uncertainty"></a>

<!-- formal-statement-start -->
> **定理（測定済み補助情報との相補基底不確定性）**
>
> 有限次元の三部系 $ABE$ の任意の密度演算子を取る。$A$ の二つの正規直交基底での射影測定結果を $Z,W$ とし、$c=\max_{z,w}|\langle z|w\rangle|^2$ とする。$B$ に任意の固定した有限測定を行い、その古典結果を $D$ とする。$ZE$ の状態は $Z$ 測定後の周辺状態、$WD$ は $W$ 測定と $B$ の測定の同時分布とする。このとき

$$
H_{\min}(Z|E)+H_{\max}(W|D)\ge-\log_2 c.
$$

> ここで二つのエントロピーは [量子条件付き最小エントロピー](#def-qcr5-min) と [古典条件付き最大エントロピー](#def-qcr5-max) である。
<!-- formal-statement-end -->

### 証明の見取り図

Bobの結果ごとにAliceとEveの状態を取り出します。Aliceの $W$ 基底展開を使い、Eveの任意の推測測定の成功率の平方根をベクトルの三角不等式で抑えます。最後にBobの結果を平均します。

<!-- proof-start -->
### 証明

Bobの測定効果を $F_d$ とし、$A,E$ 上の非正規化状態を

$$
R_d=\operatorname{Tr}_B[
(I_{AE}\otimes\sqrt{F_d})\rho_{AEB}
(I_{AE}\otimes\sqrt{F_d})]
$$

と置きます（系の順序を $AEB$ と書き直しました）。[部分トレースの局所期待値による一意性](../../../応用系/QINF/QINF3/index.md#thm-qinf3-expectation-uniqueness) とトレースの巡回性から、任意の $AE$ 上の作用素 $L$ について

$$
\sum_d\operatorname{Tr}(LR_d)
=\operatorname{Tr}[(L\otimes\sum_d F_d)\rho_{AEB}]
=\operatorname{Tr}(L\rho_{AE}).
$$

従って $\sum_d R_d=\rho_{AE}$。各 $R_d$ は非負、$p_d=\operatorname{Tr}R_d$ はBobの結果確率です。

$p_d>0$ なら $\rho^d_{AE}=R_d/p_d$ を純粋状態の混合とみなせます。ここではスペクトル分解 $\rho^d=\sum_j r_j|\psi_j\rangle\langle\psi_j|$ から、補助レジスタ $R$ に直交ベクトル $|j\rangle$ を付けて $|\Psi\rangle=\sum_j\sqrt{r_j}|\psi_j\rangle|j\rangle$ と作ります。部分トレースで $R$ を除けば交差項が消え、$\rho^d$ に戻ります。

$|\phi_w\rangle=(\langle w|\otimes I_{ER})|\Psi\rangle$ と置き、$W$ 基底の完全性 $\sum_w|w\rangle\langle w|=I_A$ を使って展開すると

$$
|\Psi\rangle=\sum_w |w\rangle_A|\phi_w\rangle_{ER}.
$$

[POVMの測定確率](../../../応用系/QINF/QINF5/index.md#def-qinf5-povm)から、$\|\phi_w\|^2=p(w|d)$ です。$Z$ 基底の結果が $z$ であるときの非正規化ベクトルを $|\chi_z\rangle$ とすると、

$$
|\chi_z\rangle=(\langle z|\otimes I_{ER})|\Psi\rangle
=\sum_w\langle z|w\rangle|\phi_w\rangle.
$$

Eveの任意の推測測定 $(M_z)$ に対し、Aliceの結果とEveの回答がともに $z$ となる確率は $\langle\chi_z|(M_z\otimes I_R)|\chi_z\rangle$ です。これは $(\sqrt{M_z}\otimes I_R)|\chi_z\rangle$ のノルム二乗なので、条件付き成功率 $s_d$ は

$$
s_d=\sum_z
\left\|\sum_w\langle z|w\rangle
(\sqrt{M_z}\otimes I_R)|\phi_w\rangle\right\|^2.
$$

ここで各 $z$ に対応するベクトルを直和空間の成分とみなし、$w$ ごとのベクトルの和に三角不等式を適用します。

$$
\sqrt{s_d}\le\sum_w
\sqrt{\sum_z |\langle z|w\rangle|^2
\|(\sqrt{M_z}\otimes I_R)\phi_w\|^2}.
$$

重なりは全て $c$ 以下で、測定の完全性から

$$
\sum_z\|(\sqrt{M_z}\otimes I_R)\phi_w\|^2
=\langle\phi_w|(I_E\otimes I_R)|\phi_w\rangle
=p(w|d).
$$

従って $s_d\le c(\sum_w\sqrt{p(w|d)})^2$。Eveの測定は $d$ を知らなくても同じ上界が各 $d$ で成り立ちます。実際の成功率は $\sum_dp_ds_d$ なので、最大化しても

$$
p_{\rm g}(Z|E)\le c\sum_d
\left(\sum_w\sqrt{p(w,d)}\right)^2.
$$

両辺は正であり、[推測確率表示](#thm-qcr5-guess) と[古典条件付き最大エントロピーの定義](#def-qcr5-max) から負の対数を取れば主張を得ます。
<!-- proof-end -->

BB84の二基底では [二基底の測定確率](../QCR4/index.md#prop-qcr4-basis) から $c=1/2$。$n$ 個の積基底では $c=2^{-n}$ です。例えばBobの記録ごとに $W$ の候補が高々 $L$ 個なら、[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)から $(\sum_w\sqrt{p(w|d)})^2\le L\sum_w p(w|d)=L$。従って $H_{\min}(Z|E)\ge n-\log_2 L$ です。

重要なのは、二つの測定を同じ試行で実行するのではなく、共通の測定前状態から生じる別々の分布を比較することです。BobとEveが同一のメモリを自由に共有する設定や、測定基底の選択に依存して測定前状態そのものを取り替える設定にはこの式をそのまま適用できません。また観測した少数の誤りから残りの候補数を確定するには別の標本評価が必要です。

より一般には量子メモリ $B$ を測定せずに量子条件付き最大エントロピーで評価する不確定性関係や、その平滑化版があります。本講で証明した古典記録を用いる版は、Bobが実際に記録した予測値から秘密ビットを評価するための直接的な形です。一般版の文献は [Tomamichel–Renner](https://arxiv.org/abs/1009.2015)、最小エントロピーの操作的意味は [König–Renner–Schaffner](https://ir.cwi.nl/pub/14805/) を参照できます。

## 演習

<a id="qcr5-a01"></a>
### QCR5-A01 ブロック状態
- Level: A

公平ビット $X$ に対して $E$ の状態が $X=0$ なら $|0\rangle$、$X=1$ なら $|+\rangle$ である。非正規化ブロックと周辺状態を求めよ。

<!-- solution-start -->
**詳細解答**

[古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state) の各ブロックは

$$
A_0=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad A_1=\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

各ブロックのトレースは $1/2$、非負性は射影の正の倍数であることから従います。周辺状態は和なので $\rho_E=\frac14\begin{pmatrix}3&1\\1&1\end{pmatrix}$ です。
<!-- solution-end -->

<a id="qcr5-a02"></a>
### QCR5-A02 事前確率だけの推測
- Level: A

ビット $X$ が0である確率は $3/4$ で、両値に対応する $E$ の状態は同じ密度演算子 $\rho$ とする。推測確率と条件付き最小エントロピーを求めよ。

<!-- solution-start -->
**詳細解答**

[推測確率](#def-qcr5-guess) において $t=\operatorname{Tr}(M_0\rho)\in[0,1]$ とおくと、成功率は $(3/4)t+(1/4)(1-t)=1/4+t/2$。$M_0=I$ で $t=1$ となり最大 $3/4$ です。[推測確率表示](#thm-qcr5-guess) より $H_{\min}=\log_2(4/3)$ です。
<!-- solution-end -->

<a id="qcr5-a03"></a>
### QCR5-A03 完全な記録
- Level: A

公平ビット $X$ と直交する二状態 $\rho_x=|x\rangle\langle x|$ を考える。推測確率と最小エントロピーを求め、$X$ 自体の最小エントロピーと比較せよ。

<!-- solution-start -->
**詳細解答**

測定 $M_x=|x\rangle\langle x|$ は非負で和が $I_2$ です。各正答の条件付き確率が1なので [推測確率](#def-qcr5-guess) は1、[推測確率表示](#thm-qcr5-guess) から条件付きの値は0です。一方 [古典的な最小エントロピー](../../MCR/MCR3/index.md#def-mcr3-min-entropy) は $-\log_2(1/2)=1$ ビットです。
<!-- solution-end -->

<a id="qcr5-a04"></a>
### QCR5-A04 相補基底の重なり
- Level: A

$n$ 量子ビットの計算基底とHadamard変換した積基底について、最大内積絶対値二乗 $c$ を求めよ。

<!-- solution-start -->
**詳細解答**

[BB84の二基底の測定確率](../QCR4/index.md#prop-qcr4-basis) から各因子の内積絶対値二乗は $1/2$ です。積ベクトルの内積は各内積の積なので、どの組でも $|\langle z|x\rangle|^2=\prod_{i=1}^n(1/2)=2^{-n}$。最大も $c=2^{-n}$ です。
<!-- solution-end -->

<a id="qcr5-b01"></a>
### QCR5-B01 非直交状態の識別
- Level: B

[A01の状態](#qcr5-a01) について最適推測確率と条件付き最小エントロピーを求めよ。

<!-- solution-start -->
**詳細解答**

[Helstrom界](../../../応用系/QINF/QINF10/index.md#thm-qinf10-helstrom) を事前確率 $1/2$ の二状態に適用します。重み付き差は

$$
\Delta=A_0-A_1=\frac14\begin{pmatrix}1&-1\\-1&-1\end{pmatrix},
\qquad \Delta^2=I_2/8.
$$

自己共役行列なので固有値は実数で、$\Delta^2=I_2/8$ から各固有値の二乗は $1/8$ です。トレース0なので符号は逆で、固有値は $\pm1/(2\sqrt2)$ です。

[有限次元トレースノルム](../../../応用系/QINF/QINF10/index.md#def-qinf10-trace-norm) は固有値の絶対値の和なので $\|\Delta\|_1=1/\sqrt2$。Helstrom界に代入すると $p_{\rm g}=(1+1/\sqrt2)/2$ です。[推測確率表示](#thm-qcr5-guess) に代入して $H_{\min}=-\log_2((1+1/\sqrt2)/2)$ を得ます。
<!-- solution-end -->

<a id="qcr5-b02"></a>
### QCR5-B02 上から覆う行列
- Level: B

二値の古典量子状態のブロックを $A_0=\operatorname{diag}(3/8,1/8)$、$A_1=\operatorname{diag}(1/8,3/8)$ とする。推測確率を達成する測定と最適な上界行列を構成せよ。

<!-- solution-start -->
**詳細解答**

両ブロックは非負でトレース総和1です。$M_0=|0\rangle\langle0|,M_1=|1\rangle\langle1|$ で成功率 $3/8+3/8=3/4$。$Y=(3/8)I_2$ なら $Y-A_0=\operatorname{diag}(0,1/4)$、$Y-A_1=\operatorname{diag}(1/4,0)$ は非負です。[推測確率表示](#thm-qcr5-guess) の上界は $\operatorname{Tr}Y=3/4$ で測定の値と一致し、両方最適です。
<!-- solution-end -->

<a id="qcr5-b03"></a>
### QCR5-B03 補助情報付き二値分布
- Level: B

同一の三部系に対する相補基底測定の一方の結果を $W$、Bobの測定結果を $D$ とする。両者はビットで、$D$ は公平、各 $d$ に対して $\Pr(W=d\mid D=d)=0.9$ とする。古典条件付き最大エントロピーを計算し、相補的な一量子ビット測定の他方の条件付き最小エントロピーの下界を求めよ。

<!-- solution-start -->
**詳細解答**

[古典条件付き最大エントロピー](#def-qcr5-max) の対数の中身は各 $d$ で $(\sqrt{0.9}+\sqrt{0.1})^2=1+2\sqrt{0.09}=1.6$。重み $1/2$ で平均しても1.6です。[相補基底不確定性](#thm-qcr5-uncertainty) の $c=1/2$ に代入すると $H_{\min}\ge1-\log_2 1.6=-\log_2 0.8$、すなわち推測確率は高々0.8です。
<!-- solution-end -->

<a id="qcr5-c01"></a>
### QCR5-C01 完全な相関と情報の分配
- Level: C

AliceとBobの二量子ビットは $(|00\rangle+|11\rangle)/\sqrt2$、Eveの状態はそれらと独立とする。AliceとBobをともにHadamard基底で測ったときの同時分布を求め、Aliceの計算基底結果の条件付き最小エントロピーの下界を示せ。次にBobとEveの役割を交換すると何が変わるか。

<!-- solution-start -->
**詳細解答**

計算基底のベクトルをHadamard基底で展開します。

$$
|0\rangle=(|+\rangle+|-\rangle)/\sqrt2,\quad
|1\rangle=(|+\rangle-|-\rangle)/\sqrt2.
$$

二つの積を展開して足すと交差項が相殺され、

$$
|00\rangle+|11\rangle=|++\rangle+|--\rangle
$$

となります。Hadamard基底の $+$ を0、$-$ を1と記録すれば、同時結果は00と11が各 $1/2$ です。

Bobの結果を知ればAliceのHadamard基底結果が確定し、[古典条件付き最大エントロピー](#def-qcr5-max) は $\log_2(1)=0$ です。[相補基底不確定性](#thm-qcr5-uncertainty) は $H_{\min}(Z|E)\ge1$ を与えます。二値なので最大1、実際にEveは独立で公平ビットを当てる確率は $1/2$ です。

BobとEveを交換すればEveは計算基底測定でAliceの値を確実に知り、条件付き最小エントロピーは0。Bobは独立なのでHadamard基底結果の条件付き最大エントロピーは1、下界は0に変わります。相補性の下界は二人が別の物理系を持つという仮定に依存します。
<!-- solution-end -->

