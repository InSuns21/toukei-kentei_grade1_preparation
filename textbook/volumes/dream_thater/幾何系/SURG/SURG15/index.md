# SURG15 Kervaire–MilnorのTheta_n・bP群・J準同型・Theta_7の位数28

## 1. 一つの反例から分類へ

[SURG14のMilnorの滑らかな障害](../SURG14/index.md#thm-surg14-obstruction) は、位相的には球面であるのに微分同相ではない7次元多様体を与えました。しかし、不変量が零なら標準とは限りません。すべての滑らかな構造を数えるには、球面同士を、3次元で学んだ [連結和](../../M3T/M3T3/index.md#def-m3t3-connected-sum) を高次元へ拡張した操作で加え、その和を二つの種類の情報に分けます。

以下 $n\ge5$、多様体は閉・向き付き・滑らかとします。[滑らかなホモトピー球面](../../CBO/CBO11/index.md#def-cbo11-homotopy-sphere) は $S^n$ とホモトピー同値な多様体です。連結和 $\Sigma\#\Sigma'$ は各多様体の向き付き座標円板の内部を除き、境界を向き反転する標準の球面同相（滑らかな写像）で襟を介して貼る操作です。ここで任意の境界微分同相を選ぶのではなく、円板座標で固定した反射を使います。例えば標準球面から円板を除くと円板が残り、標準貼り合わせでは元の円板を戻すので $\Sigma\#S^n\cong\Sigma$ です。

[5次元のホモトピー球面のコボルディズム類](../SURG12/index.md#def-surg12-theta-five) を一般の高次元に拡張します。向き付き h-cobordism は、入口と出口の境界包含がいずれもホモトピー同値となる向き付きコボルディズムでした。

<a id="def-surg15-theta"></a>

<!-- formal-statement-start -->
> **定義（ホモトピー球面の群）**
> $n\ge5$ とする。向き付き滑らかなホモトピー $n$ 球面を向き付き h-cobordism で同一視した類の集合を $\Theta_n$ とする。和は連結和、零元は標準球面、逆元は向きを反転した球面の類である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg15-theta -->
**定義の確認**：$S^n$ は恒等写像で標準球面とホモトピー同値であり、$S^n\times[0,1]$ の両境界包含は区間の縮約によるホモトピー同値です。境界向きは $-S^n\sqcup S^n$。この類を零元とし、標準の円板を戻す連結和で $[\Sigma]+[S^n]=[\Sigma]$ となります。
<!-- definition-example-end -->

群構造の成立は [Kervaire–Milnor, Groups of Homotopy Spheres: I](https://doi.org/10.2307/1970128) (1963), Theorem 1.1, §2, Lemmas 2.1–2.4, pp.505–507 の文献入力です。連結和の閉性、選択独立性、結合・交換を含みます。逆元については、円板を一つ除いた部分を $P$ とすると、ホモトピー球面の仮定から $P$ は単連結で縮約可能です（Lemma 2.4）。$P\times[0,1]$ の角を丸めた境界は、$P$ と向きを反転した $P$ を境界の襟で貼った $\Sigma\#(-\Sigma)$ です。積は $P$ に縮むため縮約可能であり、Lemma 2.3 によりこの境界は標準球面と h-cobordant です。これが逆元の幾何学的理由です。

$n\ge5$ なら h-cobordism の次元は $n+1\ge6$ です。入口・出口は単連結で、[Smaleの h-cobordism 定理](../../CBO/CBO7/index.md#thm-cbo7-smale-h-cobordism) の適用範囲です。従って積構造から向き付き微分同相を得ます。逆に向き付き微分同相から積コボルディズムを作れます。よってこの次元範囲では $\Theta_n$ は向き付き微分同相型の集合でもあります。

## 2. 境界として実現できる球面

球面の接束だけでなく、それを境界とする多様体の接束も考えます。平行化可能とは接束が自明束、つまり全点で滑らかに選ばれた基底を持つことです。これは自明束を追加して自明になる安定平行化より強い条件です。

<a id="def-surg15-bp"></a>

<!-- formal-statement-start -->
> **定義（平行化可能多様体の境界部分群）**
> $n\ge5$ とする。$\Theta_n$ のうち、コンパクト向き付き平行化可能な滑らかな $(n+1)$ 次元多様体 $W$ の境界として代表を取れる類の集合を $bP_{n+1}$ とする。境界向きは外向き法線を先に取る。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg15-bp -->
**定義の確認**：$D^{n+1}$ は座標ベクトル $e_1,\ldots,e_{n+1}$ を各点で持ちます。境界を含め接束の基底となるので平行化可能です。境界は向き付き標準 $S^n$ であり、従って $0\in bP_{n+1}$ です。
<!-- definition-example-end -->

これは元が平行化可能な境界を少なくとも一つ持つという条件です。与えられた任意の埋め方が平行化可能という条件ではありません。例えば SURG14 の円板束では第一 Pontryagin 類が非零になり得ます。平行化可能な接束の Pontryagin 類は零なので、この円板束自身が平行化可能とは限りません。

## 3. フレーム選択から独立した安定類

[法束の安定フレーム付けとJの像](../../HTOP/HTOP14/index.md#thm-htop14-framing-change) により、ホモトピー球面には安定法フレームが存在します。選んだフレームから [Pontryagin–Thom対応](../SURG5/index.md#thm-surg5-pt) で安定ホモトピー類 $u\in\pi_n^S$ を得ます。しかしフレームを変えると $u$ は変わります。その変化分が [安定J準同型](../../HTOP/HTOP14/index.md#def-htop14-stable-j) の像です。像で割ることで、フレームを忘れた値を取り出します。

準同型 $J_n:G_n\to\pi_n^S$ の余核は、終域を像で割った商群 $\pi_n^S/\operatorname{im}J_n$ です。例えば $\mathbb Z/12$ の部分群 $\{0,4,8\}$ で割ると、差が4の倍数の元が同一視され、4類が残ります。

<a id="thm-surg15-km-map"></a>

<!-- formal-statement-start -->
> **定理（Kervaire–Milnorの余核写像）**
> $n\ge5$ とする。ホモトピー球面 $\Sigma$ の安定法フレーム $\tau$ に対応する Pontryagin–Thom 類を $u_\tau$ とする。このとき次の写像は選択によらない群準同型である。

$$
\Phi:\Theta_n\longrightarrow\operatorname{coker}J_n,
\qquad [\Sigma]\longmapsto u_\tau+\operatorname{im}J_n.
$$
<!-- formal-statement-end -->

見取り図：フレームの変更は像の分だけずれるので商で消えます。和に関しては二球面の非交和と連結和を結ぶ1ハンドル付きコボルディズムを使います。

<!-- proof-start -->
### 証明

[フレーム変更とJ準同型の像](../../HTOP/HTOP14/index.md#thm-htop14-framing-change) により、二つのフレームから得た値の差は $J_n(v)$ です。従って差は商で零になります。h-cobordism 類の別代表は上節の次元条件で向き付き微分同相なので、埋込みを合成してフレームを運べます。十分高い余次元の埋込みは滑らかなアイソトピーで結ばれること（Kervaire–Milnor, §4, p.510）を使い、フレームを運べばその間の標構付きコボルディズムが得られます。[Pontryagin–Thom対応](../SURG5/index.md#thm-surg5-pt) により同じ安定類です。

二つのフレーム付き球面を離して置き、積コボルディズムの出口に1ハンドルを付けます。入口は非交和、出口は連結和です。Kervaire–Milnor 原論文 Lemma 4.4 のフレーム延長を用います。これは選んだ二つのフレームを、座標円板における自明化を経てハンドル上へ延長し、出口にフレームを誘導するという幾何的入力です。従って対応する安定類は入口の和に等しく、

$$
u_{\tau\#\tau'}=u_\tau+u_{\tau'}.
$$

商群への射影は加法的なので $\Phi([\Sigma]+[\Sigma'])=\Phi([\Sigma])+\Phi([\Sigma'])$ です。
<!-- proof-end -->

## 4. 核を幾何で理解する

余核の値が零なら、安定類そのものが零とは限らず、Jの像に入っているということです。フレームを変更して安定類を零にできます。その零はフレーム付きの埋め方の存在へつながります。

<a id="thm-surg15-km-kernel"></a>

<!-- formal-statement-start -->
> **定理（Kervaire–Milnorの核の定理）**
> $n\ge5$ とし、$\Phi$ を上の余核写像とする。このとき $bP_{n+1}$ は部分群であり、

$$
\ker\Phi=bP_{n+1}.
$$

> 従って次の列は中央の各項で完全である。

$$
0\longrightarrow bP_{n+1}\longrightarrow
\Theta_n\xrightarrow{\Phi}\operatorname{coker}J_n.
$$
<!-- formal-statement-end -->

**文献入力**：Kervaire–Milnor, §4, Lemma 4.2, Lemmas 4.4–4.5, pp.510–512。とくに零のフレーム付き安定類から平行化可能な埋め方を得る段階を引用します。安定法束の自明性から任意の埋め方の接束の自明性を推論するのではありません。

核の条件を展開すると、$\Phi([\Sigma])=0$ なら $u_\tau=J_n(v)$ です。[フレーム変更とJ準同型の像](../../HTOP/HTOP14/index.md#thm-htop14-framing-change) で変化分 $-J_n(v)$ のフレームを選べば $u_{\tau'}=0$。逆に平行化可能な埋め方の境界フレームは零のコボルディズム類を与えます。この両方向を上記の補題が保証します。

したがって核による剰余群は余核の部分群と同型です。ここでは右端に $0$ を置いていません。一般には余核の全ての元がホモトピー球面で代表できるとは限りません。例えば次元6の安定群の余核は $\mathbb Z/2$ ですが、原論文 p.512 の表では $\Theta_6/bP_7=0$ です。中間次元の二次形式に由来する Kervaire 不変量が関わる場合があります。

## 5. 7次元の計算

ここまでで分類の問題は核と余核の二つの群の計算に分かれました。7次元では余核が消えるため、核だけを計算すれば十分です。

<a id="thm-surg15-theta-seven"></a>

<!-- formal-statement-start -->
> **定理（7次元ホモトピー球面群の計算）**
> 向き付き滑らかな7次元ホモトピー球面の群について

$$
\Theta_7=bP_8\cong\mathbb Z/28\mathbb Z.
$$
<!-- formal-statement-end -->

**文献入力**：Kervaire–Milnor, §4 p.512 の二つの表および §7（平行化可能な境界を持つ群の巡回性と符号数による計算）から $\pi_7^S\cong\mathbb Z/240$ と $bP_8\cong\mathbb Z/28$ を用います。これらの安定ホモトピー群の計算と平行化可能な8次元多様体の符号数による周期の決定は引用範囲です。

<!-- proof-start -->
### 証明

[安定J準同型の像の計算](../../HTOP/HTOP14/index.md#thm-htop14-image-j) では $7=4r-1$ に $r=2$ を代入します。Bernoulli 数 $B_4=-1/30$ により

$$
\frac{B_4}{4r}=-\frac1{240}.
$$

従って像の位数は240です。終域 $\pi_7^S$ も位数240なので、部分群 $\operatorname{im}J_7$ は終域に等しく、余核は零です。[Kervaire–Milnorの核の定理](#thm-surg15-km-kernel) で $\ker\Phi=\Theta_7=bP_8$ となります。文献入力の巡回群の計算を代入して結論を得ます。
<!-- proof-end -->

数28は向き付きの類の総数で、標準球面を含みます。非標準な向き付き類は27個です。向きを忘れる場合は逆元も同一視するので、$a=-a$ となる2個と残り26個の対13個、計15類（うち非標準14類）です。

平行化可能な8次元多様体の交叉形式の符号数は、この核を分類する道具になります。[単連結L群の計算](../SURG9/index.md#thm-surg9-period) では8次元の二次形式を符号数の8分の1で測りました。ただし L 群が整数群であることだけでは、その境界の類が28周期になることは分かりません。平行化可能な閉8次元多様体で実現できる符号数の周期を調べる Kervaire–Milnor の追加計算が必要です。

## 演習

<a id="ex-surg15-a01"></a>

### SURG15-A01 零元と逆元

- Level: A

$\Theta_7$ で $a=[\Sigma]$ とする。$a+[-\Sigma]$ と $a+[S^7]$ を求めてください。

<!-- solution-start -->
**詳細解答**

[ホモトピー球面の群](#def-surg15-theta) では向き反転が逆元、標準球面が零元です。従って $a+[-\Sigma]=a-a=0$、$a+[S^7]=a+0=a$ です。
<!-- solution-end -->

<a id="ex-surg15-a02"></a>

### SURG15-A02 自明な境界

- Level: A

$D^8\subset\mathbb R^8$ の接束を座標ベクトルで自明化し、$[S^7]\in bP_8$ を確認してください。

<!-- solution-start -->
**詳細解答**

各点の接空間は境界点を含めて8次元で、標準基底 $e_1,\ldots,e_8$ が滑らかな基底を与えます。よって $TD^8\cong D^8\times\mathbb R^8$。境界は外向き法線を先に取る向きの $S^7$ なので、[平行化可能多様体の境界部分群](#def-surg15-bp) の条件を満たします。
<!-- solution-end -->

<a id="ex-surg15-a03"></a>

### SURG15-A03 Jの像の位数

- Level: A

$B_4=-1/30$ として $|\operatorname{im}J_7|$ を求めてください。

<!-- solution-start -->
**詳細解答**

[安定J準同型の像の計算](../../HTOP/HTOP14/index.md#thm-htop14-image-j) に $7=4r-1$、$r=2$ を代入します。$B_4/(4r)=(-1/30)/8=-1/240$ で分子と分母は互いに素です。従って像の位数は240です。
<!-- solution-end -->

<a id="ex-surg15-a04"></a>

### SURG15-A04 巡回群の元の位数

- Level: A

$\Theta_7\cong\mathbb Z/28$ の元 $[8]$ の位数を求めてください。

<!-- solution-start -->
**詳細解答**

$8m$ が28の倍数となる最小の正整数 $m$ を求めます。$28\mid8m$ は $7\mid2m$ と同値で、7と2は互いに素なので $7\mid m$。従って位数は7です。
<!-- solution-end -->

<a id="ex-surg15-b01"></a>

### SURG15-B01 フレームを変える

- Level: B

$\pi_n^S$ の元 $u$ がフレーム変更で $u+J_n(v)$ になったとします。余核で両者が同じになることを示してください。

<!-- solution-start -->
**詳細解答**

[Kervaire–Milnorの余核写像](#thm-surg15-km-map) の値は $\operatorname{im}J_n$ による剰余類です。差 $(u+J_n(v))-u=J_n(v)$ は像に属します。従って $u+\operatorname{im}J_n=(u+J_n(v))+\operatorname{im}J_n$。代表の違いは消えます。
<!-- solution-end -->

<a id="ex-surg15-b02"></a>

### SURG15-B02 核から位数を得る

- Level: B

ある次元 $n\ge5$ で $|bP_{n+1}|=4$、$|\operatorname{coker}J_n|=6$ と仮定します。$|\Theta_n|$ が取り得る値を求めてください（この数値は群論の仮想模型です）。

<!-- solution-start -->
**詳細解答**

[Kervaire–Milnorの核の定理](#thm-surg15-km-kernel) により $\Theta_n/bP_{n+1}$ は余核の部分群と同型です。その位数は Lagrange の定理により6の約数 $1,2,3,6$。各剰余類は核の平行移動なので4元を含みます。従って候補は $4,8,12,24$ です。全射性がない限り24とは断定できません。
<!-- solution-end -->

<a id="ex-surg15-b03"></a>

### SURG15-B03 向きを忘れる

- Level: B

$\mathbb Z/28$ を $x\sim -x$ で割った集合の元の数を求めてください。

<!-- solution-start -->
**詳細解答**

固定点は $2x=0\pmod{28}$、すなわち $14\mid x$ なので $0,14$ の2個です。他の26個は互いに異なる $x,-x$ の対を13個作ります。従って $2+13=15$。向き付きの28類と向きを忘れた15類の違いです。
<!-- solution-end -->

<a id="ex-surg15-c01"></a>

### SURG15-C01 存在証明と分類

- Level: C

$M_{2,-1}$ を [Milnorの四元数貼り合わせ束](../SURG14/index.md#def-surg14-bundle) の球面束とします。

1. Milnor不変量から非標準性を判定してください。
2. J余核の消滅から $M_{2,-1}$ が平行化可能な多様体の境界になることを示してください。
3. 群の位数28だけからこの元が生成元と断定できるか答えてください。

<!-- solution-start -->
**詳細解答**

(1) $h+j=1$、$h-j=3$。 [Milnorの滑らかな障害](../SURG14/index.md#thm-surg14-obstruction) から $\lambda=3^2-1=8\equiv1\pmod7$。ホモトピー球面であり非標準です。

(2) [7次元ホモトピー球面群の計算](#thm-surg15-theta-seven) で $\operatorname{coker}J_7=0$、[Kervaire–Milnorの核の定理](#thm-surg15-km-kernel) で全ての類が $bP_8$ に属します。従って向き付き h-cobordism 類の代表が平行化可能な8次元多様体の境界です。境界の微分同相型も同じなので、境界の標識を変えれば $M_{2,-1}$ 自体を境界に取れます。元の円板束が平行化可能という主張ではありません。

(3) 位数28の巡回群には位数2の元 $14$ や位数7の元 $4$ もあります。非零というだけでは生成元と断定できません。具体的な元の位数を決めるにはさらに情報が必要です。
<!-- solution-end -->
