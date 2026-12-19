# SURG12 n=5の別処理：Smaleの結果と境界次元を区別、Theta_5=0への文献ルート

## 1. 5次元だけ別に調べる理由

[高次元ホモトピー球面の二円板表示](../../CBO/CBO11/index.md#thm-cbo11-two-disks) と [二円板貼り合わせの位相同相型](../../CBO/CBO12/index.md#thm-cbo12-double-disk-sphere) を組み合わせると、6次元以上の滑らかなホモトピー球面が標準球面と同相であることを示せました。5次元でも同じ結論は成立しますが、二円板を除いた部分に対する積構造定理の次元が不足します。

[滑らかなホモトピー球面](../../CBO/CBO11/index.md#def-cbo11-homotopy-sphere) $\Sigma^5$ を固定します。これは閉連結滑らかな5次元多様体で、$S^5$ とホモトピー同値です。向き付けを一つ選びます。位相同相は連続な逆写像を持つ同相、微分同相は写像と逆写像がともに滑らかな同相です。後者なら前者ですが逆は一般には成立しません。

## 2. 二円板を除く計算のどこまで成立するか

互いに素な拡大座標球にある閉5円板 $D_-,D_+$ の内部を除き、$W$ とします。境界を $S_-,S_+$ と書きます。いずれも標準4球面です。両境界の包含がホモトピー同値なら、$W$ は [h-cobordism](../../CBO/CBO2/index.md#def-cbo2-h-cobordism) です。

以下、$H_i(Y,A)$ は対 $(Y,A)$ の整数係数相対ホモロジー、$H_i(Y)$ は整数係数絶対ホモロジーを表し、添字 $i$ は次数です。

<a id="prop-surg12-punctured"></a>

<!-- formal-statement-start -->
> **命題（5次元の穿孔部分の相対ホモロジー）**
> 滑らかな5次元ホモトピー球面 $\Sigma$ の互いに素な拡大座標球内に取った閉円板の内部二つを除いた部分を $W$、二つの境界を $S_-,S_+$ とする。$W$ は単連結で、両境界包含はホモトピー同値である。特に全次数 $i\ge0$ で
>
$$
H_i(W,S_-;\mathbb Z)=H_i(W,S_+;\mathbb Z)=0.
$$
> しかし、この $W$ は次元5である。
<!-- formal-statement-end -->



見取り図：二つの穴に対応する相対群は最上次で $\mathbb Z^2$ になります。元の球面の基本類の像を除いた商から、残る4次元ホモロジーを求めます。

<!-- proof-start -->
### 証明

[二円板除去後の基本群](../../CBO/CBO11/index.md#lem-cbo11-punctures-pi1) を $n=5$ で適用できます。$\pi_1(\Sigma)=1$ なので $\pi_1(W)=1$ です。

[二円板除去後のホモロジーと境界包含](../../CBO/CBO11/index.md#prop-cbo11-punctures-homology) の計算を $n=5$ に代入します。

切除で $H_i(\Sigma,W)=0$ ($i\ne5$)、$H_5(\Sigma,W)=\mathbb Z^2$ となります。

両円板の向きを $\Sigma$ から選ぶと、基本類からの写像は $1\mapsto(1,1)$ です。

対の長完全列の部分は

$$
0\to H_5(W)\to\mathbb Z
\xrightarrow{1\mapsto(1,1)}\mathbb Z^2
\to H_4(W)\to0.
$$

対角写像は単射なので $H_5(W)=0$ です。

写像 $(a,b)\mapsto a-b$ は全射で核が対角部分群なので $H_4(W)\cong\mathbb Z$ です。

二つの円板の相対基本類が $\mathbb Z^2=H_5(\Sigma,W)$ の基底 $(1,0),(0,1)$ を与えます。長完全列の境界準同型は相対基本鎖をその境界鎖に送るので、これらの像は各境界球面の基本類を $W$ に包含した像です（向きの選択により符号が変わります）。商を $\mathbb Z$ へ同定する写像 $(a,b)\mapsto a-b$ で、それぞれ $1,-1$ になります。

従って両境界の4次ホモロジー包含は同型です。

$1\le i\le3$ では $H_{i+1}(\Sigma,W)=H_i(\Sigma)=0$ なので $H_i(W)=0$、$H_0(W)=\mathbb Z$ は連結性によります。

$i>5$ は次元から零です。

各境界の包含 $j_\pm:S_\pm\hookrightarrow W$ は全次数で整数ホモロジー同型です。各対の長完全列は正の次数 $i$ で次の部分を持ちます。

$$
H_i(S_\pm)\xrightarrow{(j_\pm)_*}H_i(W)
\longrightarrow H_i(W,S_\pm)
\longrightarrow H_{i-1}(S_\pm)
\xrightarrow{(j_\pm)_*}H_{i-1}(W).
$$

左の同型の全射性から $H_i(W,S_\pm)\to H_{i-1}(S_\pm)$ は単射です。右の同型の単射性からその像は零なので、$H_i(W,S_\pm)=0$ です。次数0も $H_0(S_\pm)\to H_0(W)$ の全射性から零です。ここで $(j_\pm)_*$ は包含が誘導するホモロジーの準同型です。

$S_\pm$ と $W$ は単連結で CW 型を持つので、今得た相対群の消滅に [境界包含と相対ホモロジーの判定](../../CBO/CBO2/index.md#prop-cbo2-relative-homology-criterion) の逆向きの主張を適用すると、両包含がホモトピー同値になります。$W$ は5次元多様体の部分多様体で内部を持つため次元は5です。
<!-- proof-end -->

次元の台帳を比較します。

| 出発する球面の次元 | 穿孔部分の次元 | 境界次元 | 積構造定理を適用できるか |
|---|---:|---:|---|
| 5 | 5 | 4 | できない |
| 6 | 6 | 5 | できる |
| 7 | 7 | 6 | できる |

[Smale の h-cobordism 定理](../../CBO/CBO7/index.md#thm-cbo7-smale-h-cobordism) はコボルディズム全体の次元6以上を要求します。$W$ の相対鎖が非輪状であっても、幾何的なハンドル相殺を保証する次元条件は別です。例えば4次元の中間レベルでは、[Whitney 円板の一般位置の次元条件](../../MORS/MORS14/index.md#prop-mors14-whitney-dimension-range) の計算と同じく、2次元 Whitney 円板と2次元の面との横断交叉の次元は $2+2-4=0$ です。交叉が自動的に避けられるとはいえません。5次元の穿孔部分が積でないことをここで証明したわけではなく、引用した定理からは結論を得られないということです。

## 3. 5次元で位相同相を得る

Smale の1961年論文には高次元の一般化 Poincaré 予想そのものを述べた定理があります。これは穿孔部分に上の積構造定理を適用するという論証とは分けて使います。

<a id="thm-surg12-smale-five"></a>

<!-- formal-statement-start -->
> **定理（Smaleの5次元位相球面定理）**
> 閉滑らかな5次元多様体 $\Sigma$ が標準球面 $S^5$ とホモトピー同値であるならば、$\Sigma$ は $S^5$ と位相同相である。
<!-- formal-statement-end -->



**文献入力**：S. Smale, *Generalized Poincaré's Conjecture in Dimensions Greater Than Four*, Ann. of Math. 74 (1961), 391–406, Theorem A, p.391 は滑らかな閉多様体の次元 $n\ge5$ についてこの結論を与えます。本節は $n=5$ を代入しています。論文の全ハンドル論証は引用範囲です。仮定は滑らかな多様体であり、結論は位相同相です。任意の位相多様体に対する分類や微分同相性をこの定理だけから導きません。

## 4. 滑らかな分類には別の入力がある

向き付きホモトピー球面同士が [向き付きコボルディズム](../../CBO/CBO1/index.md#def-cbo1-oriented-cobordism) で結ばれ、しかも両境界包含がホモトピー同値となるとき同値とします。ここでのコボルディズムは二つの球面の間に新たに存在する一つ上の次元の多様体です。二円板を除いた多様体とは別物です。

<a id="def-surg12-theta-five"></a>

<!-- formal-statement-start -->
> **定義（5次元ホモトピー球面のコボルディズム類）**
> 閉向き付き滑らかな5次元ホモトピー球面を向き付き h-cobordism で同一視した類の集合を $\Theta_5$ とする。標準球面の類を $0$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-surg12-theta-five -->
**定義の確認**：$W=S^5\times I$ の二つの境界はともに $S^5$ です。

境界の向きは入口で負、出口で正です。

$I=[0,1]$ とします。射影 $p(x,t)=x$ と包含 $i_0(x)=(x,0)$、$i_1(x)=(x,1)$ について $p\circ i_0=p\circ i_1=\operatorname{id}_{S^5}$ です。逆順の合成を確認するため、$t$ を積の座標、$u\in I$ を変形の時刻として

$$
H_0((x,t),u)=(x,(1-u)t),\qquad
H_1((x,t),u)=(x,(1-u)t+u)
$$

と置きます。$u=0$ では両方とも恒等写像、$u=1$ ではそれぞれ $i_0\circ p,i_1\circ p$ です。従って $p$ は各包含のホモトピー逆です。

従って標準球面は自分自身と h-cobordic で、基点の類を表します。
<!-- definition-example-end -->


Kervaire–Milnor はこの集合が可換群になることを示しました。本講で必要なのは集合の元の個数だけです。群演算の幾何的構成と一般次元の計算は SURG15 で扱います。5次元の計算については必要な結果だけを原典から取ります。

<a id="thm-surg12-km-five"></a>

<!-- formal-statement-start -->
> **定理（Kervaire–Milnorの5次元計算）**
> 5次元の向き付き滑らかなホモトピー球面の h-cobordism 類の群は自明である。すなわち
>
$$
|\Theta_5|=1.
$$
> 従って任意の向き付き滑らかな5次元ホモトピー球面の類は標準球面の類と一致する。
<!-- formal-statement-end -->



**文献入力**：M. A. Kervaire and J. W. Milnor, *Groups of Homotopy Spheres: I*, Ann. of Math. 77 (1963), 504–537, §1, Theorem 1.1 および p.504 の位数表（$n=5$ の列）を用います。この表は原論文の結果の要約です。安定ホモトピー群・平行化可能境界の計算の全再構成はここでは行いません。位数1は群に単位元しか存在しないという意味であって、「標準球面が存在しない」という意味ではありません。

<a id="cor-surg12-smooth-five"></a>

<!-- formal-statement-start -->
> **系（5次元滑らかなホモトピー球面の標準性）**
> 閉滑らかな5次元多様体 $\Sigma$ が $S^5$ とホモトピー同値ならば、$\Sigma$ は $S^5$ と微分同相である。
<!-- formal-statement-end -->



見取り図：位数1から得られる h-cobordism は6次元です。先ほどの5次元の穿孔部分と違い、今度は積構造定理の次元条件を満たします。

<!-- proof-start -->
### 証明

$\Sigma$ は $S^5$ とホモトピー同値なので連結かつ単連結です。

向き付け可能なので一つ向きを選びます。

[Kervaire–Milnorの5次元計算](#thm-surg12-km-five) から $[\Sigma]=[S^5]$。

従って [5次元ホモトピー球面のコボルディズム類](#def-surg12-theta-five) の同値関係により、両者を境界とする向き付き h-cobordism $V$ が存在します。

入口・出口はともに5次元なので $\dim V=6$ です。入口包含がホモトピー同値であるため $\pi_1(V)\cong\pi_1(\Sigma)=1$ です。$V$ はコンパクト滑らかで単連結、次元6、両境界包含が同値という [Smale の h-cobordism 定理](../../CBO/CBO7/index.md#thm-cbo7-smale-h-cobordism) の条件を全て満たします。

従って入口を固定する微分同相 $\Phi:\Sigma\times I\to V$ が存在します。出口への制限 $\Phi|_{\Sigma\times\{1\}}$ は $\Sigma\times\{1\}\cong\Sigma$ から $S^5$ への微分同相です。
<!-- proof-end -->

ここで二つのコボルディズムの比較をまとめます。

| | 穿孔部分 $W$ | 同値類から得た $V$ |
|---|---|---|
| 境界 | $S^4$ と $S^4$ | $\Sigma^5$ と $S^5$ |
| 全体の次元 | 5 | 6 |
| h-cobordism の根拠 | ホモロジー計算と単連結性 | $\Theta_5=0$ |
| 積構造の適用 | 範囲外 | 範囲内 |

[単連結L群の計算](../SURG9/index.md#thm-surg9-period) で $L_5(\mathbb Z)=0$ となることだけから $\Theta_5=0$ を結論してはいけません。障害零は法写像からホモトピー同値を作る問題に関わり、滑らかな構造の一意性とは別です。[滑らかな手術完全列](../SURG11/index.md#thm-surg11-sequence) でも同じ法不変量を持つ構造の違いには一つ上の次元の作用が関わりました（同講の定式化は $n\ge6$）。本講では5次元の計算を独立の文献入力で処理しました。

## 5. 演習

<a id="ex-surg12-a01"></a>

### SURG12-A01 次元の台帳

- Level: A

5次元の球面を二円板除去した場合と、5次元多様体同士の h-cobordism の全体の次元・境界次元を求めてください。

<!-- solution-start -->
**詳細解答**

前者では取り除くだけなので全体は5次元、境界は4次元です。後者の境界は5次元なので全体は6次元です。[Smale の h-cobordism 定理](../../CBO/CBO7/index.md#thm-cbo7-smale-h-cobordism) の次元条件を満たすのは後者です。
<!-- solution-end -->

<a id="ex-surg12-a02"></a>

### SURG12-A02 商の計算

- Level: A

$\mathbb Z^2/\mathbb Z(1,1)$ を計算してください。

<!-- solution-start -->
**詳細解答**

準同型 $\varphi(a,b)=a-b$ は任意の整数 $k$ に対して $\varphi(k,0)=k$ なので全射です。$\varphi(a,b)=0$ なら $a=b$、すなわち $(a,b)=a(1,1)$ なので核は対角部分群です。従って商は $\mathbb Z$ です。
<!-- solution-end -->

<a id="ex-surg12-a03"></a>

### SURG12-A03 位数の意味

- Level: A

$\lvert\Theta_5\rvert=1$ と $\Theta_5=0$ の関係を説明してください。

<!-- solution-start -->
**詳細解答**

群には単位元 $0=[S^5]$ が必ず存在します。元の総数が1なら他の元は存在しないため $\Theta_5=\{0\}$、自明群です。
<!-- solution-end -->

<a id="ex-surg12-a04"></a>

### SURG12-A04 位相と滑らかさ

- Level: A

[Smaleの5次元位相球面定理](#thm-surg12-smale-five) の結論だけで微分同相性も示せたといえますか。

<!-- solution-start -->
**詳細解答**

いいえ。得られる写像は連続な逆写像を持ちますが、写像と逆写像が滑らかだとは述べていません。滑らかな分類には [Kervaire–Milnorの5次元計算](#thm-surg12-km-five) と一つ上の次元の積構造定理を用います。
<!-- solution-end -->

<a id="ex-surg12-b01"></a>

### SURG12-B01 境界の生成元

- Level: B

対角部分群で割った商で $(1,0),(0,1)$ がそれぞれ生成元となることを示してください。

<!-- solution-start -->
**詳細解答**

[A02 の商の同型](#ex-surg12-a02) を用いると像は $1,-1$ です。どちらの整数倍も全整数を与えるので両方とも生成元です。従って [5次元の穿孔部分の相対ホモロジー](#prop-surg12-punctured) の計算で、各境界の4次ホモロジー包含は同型となります。
<!-- solution-end -->

<a id="ex-surg12-b02"></a>

### SURG12-B02 単連結性を使う位置

- Level: B

5次元ホモトピー球面を結ぶ h-cobordism $V$ が存在するとき、$V$ が単連結となる理由と積構造の適用を説明してください。

<!-- solution-start -->
**詳細解答**

入口包含 $i:\Sigma\to V$ はホモトピー同値なので $\pi_1(i)$ は同型です。

$\pi_1(\Sigma)\cong\pi_1(S^5)=1$ から $\pi_1(V)=1$。

境界の次元5に1を足して $\dim V=6$ です。

従ってコンパクト滑らかで両包含が同値という仮定と合わせ [Smale の h-cobordism 定理](../../CBO/CBO7/index.md#thm-cbo7-smale-h-cobordism) を適用できます。
<!-- solution-end -->

<a id="ex-surg12-b03"></a>

### SURG12-B03 期待交叉次元

- Level: B

4次元レベルと5次元レベルで、2次元円板と2次元面の一般位置交叉の期待次元を求め、その差を説明してください。

<!-- solution-start -->
**詳細解答**

[Whitney 円板の一般位置の次元条件](../../MORS/MORS14/index.md#prop-mors14-whitney-dimension-range) と同じ横断交叉の次元計算を用います。期待次元は部分多様体の次元の和から周囲の次元を引いた値です。4次元では $2+2-4=0$ で孤立交点が残り得ます。5次元では $2+2-5=-1$ で一般位置なら交叉しません。この計算は幾何的操作の余地の差を示しますが、円板の法標構など他の条件まで保証するものではありません。
<!-- solution-end -->

<a id="ex-surg12-c01"></a>

### SURG12-C01 二つの論証を組み立てる

- Level: C

閉滑らかな5次元ホモトピー球面 $\Sigma$ に対し、位相同相性と微分同相性をそれぞれ示す文献入力を区別し、二円板除去ルートが使えない理由も説明してください。

<!-- solution-start -->
**詳細解答**

まず [Smaleの5次元位相球面定理](#thm-surg12-smale-five) の仮定は閉滑らか、次元5、$S^5$ とホモトピー同値なので全て満たします。

従って位相同相です。

次に [Kervaire–Milnorの5次元計算](#thm-surg12-km-five) によって $\Sigma$ と $S^5$ は同じ h-cobordism 類です。

両者を結ぶ $V$ が存在し、次元は $5+1=6$、入口包含によって $\pi_1(V)=1$ です。

[Smale の h-cobordism 定理](../../CBO/CBO7/index.md#thm-cbo7-smale-h-cobordism) から $V\cong\Sigma\times I$ となり、出口制限が微分同相を与えます。

一方 [5次元の穿孔部分の相対ホモロジー](#prop-surg12-punctured) は二円板除去後も h-cobordism になることを保証しますが、その全体の次元は5なので積構造定理を適用できません。

二つの $W,V$ の次元と境界を混同しないことが論証の核心です。
<!-- solution-end -->

## 6. まとめ

5次元の位相同相性は Smale の1961年の Theorem A の範囲に含まれます。滑らかな標準性は Kervaire–Milnor の位数表と6次元の h-cobordism によって得られます。次講では滑らか・区分線形・位相というカテゴリーの違いを整理します。

## 参考文献

- S. Smale, *Generalized Poincaré's Conjecture in Dimensions Greater Than Four*, Ann. of Math. 74 (1961), 391–406, Theorem A, p.391. [原論文](https://www.math.uchicago.edu/~shmuel/tom-readings/Smale%2C%20PC.pdf)
- M. A. Kervaire and J. W. Milnor, *Groups of Homotopy Spheres: I*, Ann. of Math. 77 (1963), 504–537, §1, p.504. [原論文](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/kervaire-milnor.pdf)
