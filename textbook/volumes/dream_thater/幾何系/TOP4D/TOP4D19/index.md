# TOP4D19 ホモトピー4球面の交叉形式0・KS=0・S^4同相の導出

前講の[Freedmanの分類定理](../TOP4D18/index.md#thm-top4d18-freedman-classification)は、閉向き付き単連結位相4多様体を交叉形式とKirby–Siebenmann不変量（KS）で分類しました。今回はその最小の入力、階数0の形式を調べます。球面とホモトピー同値であるという情報から、点を一対一に対応させる同相写像の存在まで進めるでしょうか。

## 1. 球面に似ていることと球面そのものであること

$S^4=\{x\in\mathbb R^5:\|x\|=1\}$ とします。閉（コンパクトで境界なし）位相4多様体 $M$ と $S^4$ の間に連続写像 $f:M\to S^4$ および $g:S^4\to M$ があるとします。

さらに次の二式を仮定します。

$$
gf\simeq\mathrm{id}_M,\qquad fg\simeq\mathrm{id}_{S^4}.
$$

ここで $\simeq$ は写像のホモトピーを表し、合成が恒等写像と等しいことまでは要求しません。これは[ホモトピー同値](../../ATOP/ATOP2/index.md#def-atop2-homotopy-equivalence)の条件です。このような球面と同じホモトピー型を持つ閉多様体が本講の対象です。

<a id="def-top4d19-homotopy-four-sphere"></a>

<!-- formal-statement-start -->
> **定義（ホモトピー4球面）**
>
> 閉連結位相4次元多様体 $M$ が標準球面 $S^4$ とホモトピー同値であるとき、$M$ をホモトピー4球面という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-top4d19-homotopy-four-sphere -->
**定義の確認**。標準球面自身を取ります。単位球面は各点で零でない座標を一つ選び、その座標を残りの四座標の平方和から正または負の平方根として復元できます。この局所座標で4次元多様体となり、境界はありません。閉有界なのでコンパクト、任意の二点は球面上の弧で結べるので連結です。$f=g=\mathrm{id}_{S^4}$ と選べば合成は両方とも恒等写像で、定数ホモトピーが使えます。従って定義の全条件を満たします。
<!-- definition-example-end -->

この定義は多様体であることも要求します。例えば $S^4\times[0,1]$ は $(x,t)\mapsto(x,(1-s)t)$（$0\le s\le1$）で $S^4\times\{0\}$ に変形収縮します。[変形収縮によるホモトピー同値](../../ATOP/ATOP3/index.md#thm-atop3-deformation-equivalence)が成立しますが、境界を持つ5次元多様体なので本講の定義には入りません。

ホモトピー型だけで局所次元や境界を決めてはいけません。

## 2. 分類に必要な入力を求める

ホモトピー同値な空間はホモロジー群も基本群も同型になります。球面は0胞体と4胞体だけからなるCW複体なので、[胞体近似定理](../../HTOP/HTOP4/index.md#thm-htop4-cellular-approximation)でループを1次骨格の一点へ変形でき、[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison)で整数ホモロジーも計算できます。

<a id="prop-top4d19-sphere-data"></a>

<!-- formal-statement-start -->
> **命題（ホモトピー4球面の分類データ）**
>
> ホモトピー4球面 $M$ は単連結かつ向き付け可能である。任意の向きを選ぶと、整数交叉形式は階数0の形式であり、符号数、KS、Euler標数はそれぞれ
>
$$
\sigma(M)=0,\quad\operatorname{ks}(M)=0,\quad\chi(M)=2
$$
>
> となる。
<!-- formal-statement-end -->

### 証明の見取り図

球面の鎖群から第二ホモロジーの消滅を読み取り、普遍係数で第二コホモロジーも零にします。形式の定義域が零群なので符号数は0です。二元係数でも第二コホモロジーが零なので位相的スピン条件を満たし、KSの合同式に代入できます。

<!-- proof-start -->
### 証明

[基本群の誘導準同型](../../ATOP/ATOP4/index.md#thm-atop4-induced-homomorphism)の合成則をホモトピー逆を持つ二写像に適用すると基本群の同型を得ます（基点が動く場合は[基点変更](../../ATOP/ATOP4/index.md#thm-atop4-basepoint-change)の同型を挟みます）。従って $\pi_1(M)\cong\pi_1(S^4)=0$ です。[向きの局所系](../../ATOP/ATOP34/index.md#def-atop34-orientation-local-system)では局所向きを道に沿って移せます。基点の局所向きを一つ固定すると、任意の二つの道の差は閉路です。基本群が自明なので閉路による向きの反転は起こらず、各点の局所向きが道の選択によらず定まります。よって向き付け可能です。

球面の胞体鎖群は $C_0=C_4=\mathbb Z$、他は0であり、各境界写像は零です。従って $H_i(S^4)=\mathbb Z$（$i=0,4$）、それ以外は0です。

[ホモトピー同値と特異ホモロジー群](../../ATOP/ATOP17/index.md#cor-atop17-equivalence)を $f,g$ に適用すれば $M$ にも同じ計算結果が移ります。

[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)を、自由アーベル群からなる特異鎖複体に次数2、係数群 $A=\mathbb Z$ または $\mathbb Z/2$ を指定して用います。

$$
0\to\operatorname{Ext}(H_1(M),A)
\to H^2(M;A)\to\operatorname{Hom}(H_2(M),A)\to0.
$$

$H_1(M)=H_2(M)=0$ なので両端は零となり、$H^2(M;\mathbb Z)=H^2(M;\mathbb Z/2)=0$ です。

[中間次数交叉形式](../../ATOP/ATOP42/index.md#def-atop42-middle-intersection-form)の定義域は整数第二コホモロジーの自由格子です。ここでは零群なので、唯一の組 $(0,0)$ に対して $Q_M(0,0)=0$ です。第二ホモロジー上の表示も同じ零群になります。

空行列の行列式は1で、零群からその整数双対への唯一の写像は同型なので、この形式は単模です。全ての自己交叉値は0で偶形式です。

[符号数](../TOP4D1/index.md#def-top4d1-signature)の正・負方向数はいずれも0なので $\sigma(M)=0-0=0$ です。

位相的接束の第二Stiefel–Whitney類 $w_2$ は $H^2(M;\mathbb Z/2)=0$ の元なので零です。[位相スピン4多様体のKSと符号数](../TOP4D3/index.md#thm-top4d3-ks-signature)に、閉・向き付き・連結・$w_2=0$ の条件を確認して適用すると

$$
\operatorname{ks}(M)=\frac{\sigma(M)}8\bmod2
=\frac08\bmod2=0.
$$

最後に[閉向き付き4次元多様体のEuler標数](../TOP4D1/index.md#prop-top4d1-euler-duality)を使うと $\chi(M)=1-0+0-0+1=2$ です。
<!-- proof-end -->

ここでKSをホモトピー不変量と仮定したわけではありません。[偶形式と奇形式の実現同相型の個数](../TOP4D18/index.md#cor-top4d18-classification-count)によれば、奇単模形式では同じ形式でもKSが0と1の二つの実現がありました。今回は零形式が偶であること、また二元係数の二次類が消えることによってKSを決定できました。

## 3. 位相的4次元Poincaré定理

分類の入力が揃ったので、標準球面と比べます。

<a id="thm-top4d19-topological-poincare"></a>

<!-- formal-statement-start -->
> **定理（位相的4次元Poincaré定理）**
>
> 任意のホモトピー4球面 $M$ は標準球面 $S^4$ と同相である。両者に向きを選べば、向き保存同相を取ることができる。
<!-- formal-statement-end -->

### 証明の見取り図

両方の第二ホモロジーが零なので、その間の唯一の群同型は交叉形式の等長です。KSも双方0なので、Freedmanの分類定理の入力が完全に一致します。

<!-- proof-start -->
### 証明

[ホモトピー4球面の分類データ](#prop-top4d19-sphere-data)により $M$ は閉向き付き単連結位相4多様体であり、$H_2(M;\mathbb Z)=0$、$\operatorname{ks}(M)=0$ です。

標準球面も[ホモトピー4球面の定義と例](#def-top4d19-homotopy-four-sphere)からホモトピー4球面なので、同じ命題により $H_2(S^4;\mathbb Z)=0$、$\operatorname{ks}(S^4)=0$ です。

唯一の群写像 $\phi:0\to0$ は逆写像を持ちます。任意の入力は $x=y=0$ だけなので

$$
Q_{S^4}(\phi x,\phi y)=0=Q_M(x,y).
$$

従って $\phi$ は整数交叉形式の等長です。

KSの一致と両者の閉・向き付き・単連結という仮定を合わせて、[Freedmanの分類定理](../TOP4D18/index.md#thm-top4d18-freedman-classification)を $M,N=S^4$、等長 $\phi$ に適用します。向き保存同相 $h:M\to S^4$ が存在します。
<!-- proof-end -->

この導出では前講の分類定理を入力としています。その分類定理には円板埋込みと4次元位相手術の深い議論が含まれます。本講で完結したのは分類定理から球面の同相を導く部分です。

## 4. より少ない情報から球面を判定する

実際にはホモトピー同値の写像を最初から構成しなくても分類を使えます。

<a id="cor-top4d19-zero-form-sphere"></a>

<!-- formal-statement-start -->
> **系（単連結閉4多様体の球面判定）**
>
> $M$ を閉単連結位相4次元多様体とする。次の三条件は同値である。
>
> 1. $H_2(M;\mathbb Z)=0$。
> 2. $\chi(M)=2$。
> 3. $M$ は $S^4$ と同相である。
<!-- formal-statement-end -->

### 証明の見取り図

単連結性で第一ホモロジーが消え、第二ホモロジーは自由群になります。従ってEuler標数2は第二ホモロジーの消滅と同値です。KSの許容値も偶形式の合同式で固定されます。

<!-- proof-start -->
### 証明

単連結性から[分類データの命題の証明](#prop-top4d19-sphere-data)と同じ局所向きの移動で向きを選べます。[次数1のHurewicz定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one)によって $H_1(M)=\pi_1(M)_{\mathrm{ab}}=0$ です。[単連結4次元多様体の係数還元](../TOP4D3/index.md#prop-top4d3-integral-reduction)で用いた[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)と[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality)により $H_2(M)$ は有限階数自由群です。その階数を $b_2$ とすると、[閉向き付き4次元多様体のEuler標数](../TOP4D1/index.md#prop-top4d1-euler-duality)により

$$
\chi(M)=2-2b_1+b_2=2+b_2.
$$

よって条件1と2は同値です。条件1なら零群上の零形式であり、単模かつ偶、符号数0です。[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)をこの既に存在する多様体に適用すると $\operatorname{ks}(M)=0/8\bmod2=0$ です。[ホモトピー4球面の分類データ](#prop-top4d19-sphere-data)により標準球面の分類データも同じなので[Freedmanの分類定理](../TOP4D18/index.md#thm-top4d18-freedman-classification)に零群間の唯一の等長を入れると条件3を得ます。

条件3なら同相がホモロジー同型を誘導するため $H_2(M)=H_2(S^4)=0$ で条件1に戻ります。
<!-- proof-end -->

別の道として、単連結な整数ホモロジー球面であるCW複体なら[単連結ホモロジー球面の判定](../../HTOP/HTOP6/index.md#thm-htop6-homology-sphere)を $n=4$ で使ってホモトピー同値を作れます。ただしこの定理の仮定はCW複体です。一般の位相4多様体に三角形分割が存在することを仮定してはいけません。本節の判定は胞体分割を多様体自身に要求しません。

単連結性は欠かせません。例えば球面の積 $S^1\times S^3$ は閉向き付き4多様体で、[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology)により $H_2=0$ です。

しかし第一因子への射影と $x\mapsto(x,p)$（$p\in S^3$ 固定）の合成は恒等写像なので、基本群にも $\mathbb Z$ が単射で入ります。従って単連結でなく、球面と同相ではありません。

## 5. 位相的結論と滑らかな結論

滑らかな4多様体がホモトピー4球面であれば、滑らかな構造を忘れて上の定理を適用できます。得られる写像 $h$ とその逆は連続です。しかし滑らかな座標で両方が微分可能であるという条件は、分類定理の結論にはありません。位相同相と微分同相は別の判定です。

例えば実直線上の $t\mapsto t^3$ は連続な全単射で連続な逆 $u\mapsto\sqrt[3]{u}$ を持ちます。しかし逆の原点での差商は $u^{-2/3}$ となり、有限の微分係数を持ちません。この例は球面の滑らかな構造の分類に対する反例ではなく、同相写像の存在だけでは微分同相の存在を証明していないことを示します。

KSが0であることも、指定された滑らかな構造同士を比較する不変量ではありません。ここでの結論は位相的な球面認識であり、滑らかな4次元Poincaré問題には別の議論を要します。

## 6. 演習

<a id="ex-top4d19-a1"></a>

### TOP4D19-A1 球面のホモロジー

- Level: A

標準球面の胞体鎖群から全ての整数ホモロジー群とEuler標数を求めよ。

<!-- solution-start -->
**詳細解答**

0胞体と4胞体が各一つで他はありません。従って $C_0=C_4=\mathbb Z$、他の $C_i=0$ です。各境界写像の定義域または値域が零なので全て零写像です。

[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison)により $H_i=\ker d_i/\operatorname{im}d_{i+1}$ は $i=0,4$ で $\mathbb Z$、その他で0です。Euler標数は階数の交代和 $1-0+0-0+1=2$ です。
<!-- solution-end -->

<a id="ex-top4d19-a2"></a>

### TOP4D19-A2 空行列の単模性

- Level: A

零群上の整数対称双線形形式が偶単模であることと符号数が0であることを確認せよ。

<!-- solution-start -->
**詳細解答**

定義域の零群には元0だけがあります。双線形性により $Q(0,0)=0$ なので[整数形式の偶奇](../TOP4D2/index.md#def-top4d2-parity)の全自己交叉値が偶数という条件を満たします。

整数双対 $\operatorname{Hom}(0,\mathbb Z)=0$ への写像 $x\mapsto Q(x,\cdot)$ は零群の唯一の自己同型なので単模です。

実数へ係数拡大しても零次元なので正方向0、負方向0、[符号数](../TOP4D1/index.md#def-top4d1-signature)は $0-0=0$ です。1行1列の零行列とは異なり、空行列の行列式は1です。
<!-- solution-end -->

<a id="ex-top4d19-a3"></a>

### TOP4D19-A3 KSの計算

- Level: A

閉向き付き位相4多様体 $M$ について $H_1(M;\mathbb Z)=H_2(M;\mathbb Z)=0$ とする。第二Stiefel–Whitney類とKSを求めよ。$M$ は連結とする。

<!-- solution-start -->
**詳細解答**

[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)を次数2、係数 $A=\mathbb Z/2$ で適用すると、左端 $\operatorname{Ext}(0,A)=0$、右端 $\operatorname{Hom}(0,A)=0$ なので $H^2(M;A)=0$ です。

従ってそこに属する $w_2$ は0です。整数係数でも同じ両端の消滅から $H^2(M;\mathbb Z)=0$ となり交叉形式は階数0、符号数0です。

[位相スピン4多様体のKSと符号数](../TOP4D3/index.md#thm-top4d3-ks-signature)の全仮定を満たすので $\operatorname{ks}(M)=0/8\bmod2=0$ です。この計算に単連結性は使っていません。
<!-- solution-end -->

<a id="ex-top4d19-a4"></a>

### TOP4D19-A4 向きと分類

- Level: A

ホモトピー4球面 $M$ の向きを逆にした多様体と、標準向きの $S^4$ の間に向き保存同相は存在するか。

<!-- solution-start -->
**詳細解答**

向きの反転は閉性、単連結性、第二ホモロジーを変えません。[向きを指定しない同相の判定](../TOP4D18/index.md#cor-top4d18-unoriented)の導出にある通り交叉形式は符号反転し、KSは変わりません。零形式の負号は零形式、KSも0です。従って[Freedmanの分類定理](../TOP4D18/index.md#thm-top4d18-freedman-classification)を逆向きの $M$ と標準向きの球面に適用でき、指定された向きで向き保存同相が存在します。
<!-- solution-end -->

<a id="ex-top4d19-b1"></a>

### TOP4D19-B1 Euler標数による判定

- Level: B

閉単連結位相4多様体 $M$ のEuler標数が2である。第二ホモロジー、符号数、KSを求め、球面との同相を判定せよ。

<!-- solution-start -->
**詳細解答**

[次数1のHurewicz定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one)で $H_1=0$ です。

単連結なので向きを選べます。[閉向き付き4次元多様体のEuler標数](../TOP4D1/index.md#prop-top4d1-euler-duality)により $2=2-2\cdot0+b_2$、従って $b_2=0$ です。

階数0だけでは一般の有限生成群が零とはいえませんが、ここでは[単連結4次元多様体の係数還元](../TOP4D3/index.md#prop-top4d3-integral-reduction)の自由性の議論が使えるため $H_2=0$ です。

零形式の符号数は0、[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)からKSは0です。[Freedmanの分類定理](../TOP4D18/index.md#thm-top4d18-freedman-classification)で球面との等長 $0\to0$ を実現する同相を得ます。
<!-- solution-end -->

<a id="ex-top4d19-b2"></a>

### TOP4D19-B2 ホモロジー球面からの写像

- Level: B

単連結CW複体 $X$ の整数ホモロジーが $S^4$ と同じであるとする。$\pi_2(X),\pi_3(X),\pi_4(X)$ を求め、ホモトピー同値な球面写像を構成する手順を説明せよ。

<!-- solution-start -->
**詳細解答**

$\pi_1(X)=0$ が出発点です。

[絶対Hurewicz定理](../../HTOP/HTOP6/index.md#thm-htop6-hurewicz)を次数2で適用すると 次を得ます。

$$
\pi_2(X)\cong H_2(X)=0.
$$

次に2連結性が確認できたので次数3で

$$
\pi_3(X)\cong H_3(X)=0.
$$

これで3連結となり、次数4では

$$
\pi_4(X)\cong H_4(X)=\mathbb Z.
$$

整数4次ホモロジーの生成元を $u$ とし、そのHurewicz逆像を代表する写像 $f:S^4\to X$ を選ぶと $f_*[S^4]=u$ となります。

次数4で生成元を生成元に送り、次数0でも両者が道連結なので同型、残りの次数は零群間の同型です。[単連結CW複体のホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead)を適用でき、$f$ はホモトピー同値です。多様体の仮定がないため、ここから同相とは結論できません。
<!-- solution-end -->

<a id="ex-top4d19-b3"></a>

### TOP4D19-B3 単連結性を落とすとどうなるか

- Level: B

$N=S^1\times S^3$ の第二ホモロジー、Euler標数、KSを求め、球面判定を適用できるか説明せよ。

<!-- solution-start -->
**詳細解答**

両因子の整数ホモロジーは自由群なので[ホモロジーのKünneth公式](../../ATOP/ATOP30/index.md#thm-atop30-kunneth-homology)のTor項は全て零です。

非零のテンソル積が生じる次数は 次の4つで、それぞれ $\mathbb Z$ を与えます。

$$
0+0=0,\quad 1+0=1,\quad 0+3=3,\quad 1+3=4.
$$

従って

$$
H_2(N)=0,\qquad \chi(N)=1-1+0-1+1=0.
$$

積は標準的な滑らかな構造を持つので[Kirby–Siebenmann不変量](../TOP4D3/index.md#def-top4d3-ks)は0です。

しかし第一因子への射影が包含の左逆となるので $\pi_1(S^1)=\mathbb Z$ は $\pi_1(N)$ に単射で入ります。[単連結閉4多様体の球面判定](#cor-top4d19-zero-form-sphere)の単連結条件が失われ、Freedman分類の適用もできません。球面との同相は基本群の相違により否定されます。
<!-- solution-end -->

<a id="ex-top4d19-c1"></a>

### TOP4D19-C1 入力と結論の境界を整理する

- Level: C

閉向き付き単連結位相4多様体 $M$ について、次の三つの候補を別々に調べよ。

1. $Q_M$ は階数0の形式、KSは1。
2. $Q_M=E_8\oplus E_8$、KSは0。
3. $M$ が滑らかな構造を持ち、$Q_M$ が階数0の形式である。

各候補の実現可能性、球面との同相、滑らかな構造に関する結論を述べよ。

<!-- solution-start -->
**詳細解答**

1. 零形式は単模かつ偶で符号数0です。[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)でKSは $0/8\bmod2=0$ に固定されるため、指定されたKS=1は矛盾し、実現できません。
2. [E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties)により各ブロックは階数8、行列式1、正定値の偶形式です。

   直和は階数16、行列式 $1\cdot1=1$、符号数 $8+8=16$。KSは $16/8\bmod2=0$ で指定と一致します。

   従って[交叉形式とKSの実現条件](../TOP4D17/index.md#prop-top4d17-realizable-pairs)から位相的実現は存在します。第二ホモロジーの階数16は球面の0と異なるため同相ではありません。

   仮に滑らかな構造があれば[Donaldsonの対角化定理](../TOP4D17/index.md#thm-top4d17-donaldson-diagonalization)により正定値形式は整数合同で $I_{16}$ となります。

   しかし直和の全ての自己交叉値は偶数で、$I_{16}$ の第一基底元の自己交叉値は1です。[整数合同と不変量](../TOP4D2/index.md#prop-top4d2-congruence)の偶奇保存に反するので滑らかな構造はありません。
3. 標準球面が実現例です。任意のこのような $M$ について、第二ホモロジーは有限階数自由群で形式の階数が0なので $H_2=0$ です。[単連結閉4多様体の球面判定](#cor-top4d19-zero-form-sphere)で位相同相を得ます。ただしその同相が指定された滑らかな構造に関して微分同相であるとは主張できません。滑らかな構造は仮定により既に存在しており、その一意性が別の問題です。
<!-- solution-end -->

## 7. まとめ

球面とのホモトピー同値から単連結性と第二ホモロジーの消滅を得て、階数0の偶単模形式、符号数0、KS=0を確認しました。これらを分類定理に入力することで位相的な球面認識が完結します。次講では階数が正である $E_8$ などを使い、位相的な実現可能性と滑らかな実現可能性が分かれる仕組みを整理します。

## 参考文献

- Freedman, [The topology of four-dimensional manifolds](https://doi.org/10.4310/jdg/1214437136), J. Differential Geom. 17 (1982), Theorem 1.5.
- Freedman–Quinn, [Topology of 4-Manifolds](https://www.jstor.org/stable/j.ctt7ztz2d), Princeton Mathematical Series 39 (1990), Theorem 10.1.
- Friedl–Nagel–Orson–Powell, [The foundations of four-manifold theory in the topological category](https://nyjm.albany.edu/m/2025/6.htm), NYJM Monographs 6 (2025), Theorem 9.2(4), Theorem 12.2.
