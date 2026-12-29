# SAC3 導来複体・長さ・行列式線

[前講の二元Koszul複体](../SAC2/index.md#def-sac2-two-element-koszul) では商だけでなく負次数の群も計算しました。二つの条件を比較するとき、各次数の差を別々に取るのではなく、比較写像を組み込んだ一つの複体を使うと、失われた情報を全次数で追跡できます。本講ではその情報を整数値の長さに圧縮し、さらに行列式線の格子として記録します。

固定した素数 $p$ に対して $R=\mathbb Z_{(p)}$、$K=\mathbb Q$ とします。$R$ は分母が $p$ で割れない有理数の環であり、非零元は $p^m u$（$m\ge0$、$u$ は $R$ の単元）と一意な指数 $m$ を用いて書けます。非零有理数にも指数を拡張したものを $v_p$ とします。

非零イデアルに属する非零元の付値の最小値を $m$ とすると、その元は単元倍で $p^m$ となり、他の全ての元は $p^m$ の倍数です。従ってそのイデアルは $p^mR$ であり、$R$ は単項イデアル整域です。

複体は次数が増える余鎖複体とし、非零項が有限個で各項が有限階数の自由 $R$ 加群である場合を主に扱います。原稿Iの算術切断そのものを仮定せず、後に比較写像を扱うための古典的な局所代数を準備します。

## 1. 写像の誤差を複体で記録する

[余鎖複体](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-complex) $C$ の微分を $d_C^i:C^i\to C^{i+1}$ とし、[余鎖写像](../../../基礎論系/CATB/CATB7-01/index.md#def-catb7-01-cochain-map) $f:C\to D$ は $d_D^if^i=f^{i+1}d_C^i$ を満たすとします。比較に使う [余鎖写像の写像錐](../../../基礎論系/CATB/CATB7-02/index.md#def-catb7-02-cone)を $E$ とすると、

$$
E^i=D^i\oplus C^{i+1},\qquad
d_E^i(y,x)=(d_D^iy+f^{i+1}x,-d_C^{i+1}x).
$$

第二成分の負号には理由があります。次の微分を適用した第一成分は

$$
d_D^{i+1}d_D^iy+
d_D^{i+1}f^{i+1}x-f^{i+2}d_C^{i+1}x=0.
$$

最後の二項は余鎖写像の条件によって相殺されます。第二成分も $d_C^{i+2}d_C^{i+1}x=0$ です。例えば $C=D=R[0]$（次数0だけに $R$ を置く複体）、$f=p^2$ なら $E$ は次数 $-1,0$ の二項複体

$$
R\xrightarrow{p^2}R
$$

となり、$H^{-1}(E)=0$、$H^0(E)=R/p^2R$ です。整数加群としては同型でない写像が、有理数上では同型になる例です。

[写像錐の複体条件と短完全列](../../../基礎論系/CATB/CATB7-02/index.md#prop-catb7-02-cone-complex) によって包含 $y\mapsto(y,0)$ と射影 $(y,x)\mapsto x$ は $0\to D\to E\to C[1]\to0$ を与えます。

ここで $C[1]^i=C^{i+1}$、微分には負号が付くという [シフトの規約](../../../基礎論系/CATB/CATB7-02/index.md#def-catb7-02-shift) を使っています。

[コホモロジー長完全列](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-long-exact) における接続射を具体的に求めると、$H^i(C)$ の元 $[x]$ を $E^{i-1}$ の $(0,x)$ に持ち上げ、その微分 $(f^ix,0)$ を取るので $H^i(f)$ です。

$$
\begin{gathered}
\cdots\to H^i(C)\xrightarrow{H^i(f)}H^i(D)
\to H^i(E)\\
\to H^{i+1}(C)\xrightarrow{H^{i+1}(f)}H^{i+1}(D)\to\cdots.
\end{gathered}
$$

従って $H^i(E)$ は、同じ次数の余核と次の次数の核の両方を含みます。完全性を各位置で使えば

$$
0\to\operatorname{coker}H^i(f)\to H^i(E)
\to\ker H^{i+1}(f)\to0
$$

となります。この短完全列は一般には分裂しません。

[写像錐による擬同型判定](../../../基礎論系/CATB/CATB7-03/index.md#thm-catb7-03-cone-test) によれば、全次数で $H^i(E)=0$ となることは $f$ が全てのコホモロジーに同型を誘導することと同値です。[導来圏](../../../基礎論系/CATB/CATB7-04/index.md#def-catb7-04-derived-category) でこのような写像を逆にできるため、項の表示が異なる複体を同じ対象として比較できます。

## 2. コホモロジーの長さを交代和で読む

有限生成の捩れ $R$ 加群 $M$ には、[PID上有限生成加群の構造定理](../../MOD/MOD2/index.md#thm-mod2-pid-structure) により有限個の $R/p^{a_j}R$（$a_j\ge1$）の直和表示があります。捩れとは各元がある非零元の乗法で零になることです。一つの巡回加群の列

$$
0\subset p^{a-1}R/p^aR\subset\cdots
\subset R/p^aR
$$

の隣接商は全て $R/pR\simeq\mathbb F_p$ です。組成長 $\ell_R(R/p^aR)$ は $a$ で、位数は $p^a$（分母は $p^a$ を法として可逆なので $R/p^aR\simeq\mathbb Z/p^a\mathbb Z$）です。従って有限生成捩れ加群では $\ell_R(M)=\log_p|M|$ です。短完全列では中間の加群の各商の元に核の位数と同数の逆像があるので、位数が積になり長さが和になります。

複体には複数の次数があるので、負次数と正次数を同じ重みで足すとシフトでの相殺ができません。偶数次数を正、奇数次数を負とした量を導入します。

<a id="def-sac3-euler-length"></a>

<!-- formal-statement-start -->
> **定義（Euler長）**  
> $C$ を有界な $R$ 加群の余鎖複体とし、全ての $H^i(C)$ は有限生成捩れ加群とする。その Euler長を

$$
\chi_\ell(C)=\sum_i(-1)^i\ell_R(H^i(C))
$$

> と定める。
<!-- formal-statement-end -->

<!-- definition-example-start: def-sac3-euler-length -->
**定義の確認**。先の $E=\operatorname{Cone}(p^2:R[0]\to R[0])$ では $H^0(E)=R/p^2R$、他の群は零であり、有限生成捩れ条件を満たします。従って $\chi_\ell(E)=2$。$E[1]$ では唯一の非零群が次数 $-1$ に移るので $\chi_\ell(E[1])=-2$ です。
<!-- definition-example-end -->

正の階数の有限自由加群自体の組成長は有限ではありません。従って有限長の仮定を置く場所は各項ではなくコホモロジーです。例えば $R[0]$ の Euler長は定義できません。

<a id="thm-sac3-cone-length"></a>

<!-- formal-statement-start -->
> **定理（写像錐のEuler長の加法性）**  
> $f:C\to D$ を有界な $R$ 加群の余鎖複体の写像とし、$C,D$ の全コホモロジーが有限生成捩れであるとする。$E=\operatorname{Cone}(f)$ の全コホモロジーも有限生成捩れであり、

$$
\chi_\ell(E)=\chi_\ell(D)-\chi_\ell(C)
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

長完全列を核と像に分解すれば、同じ像の長さが隣り合う項で逆の符号を持ちます。ここでは余核と次次数の核に分けて直接計算します。

<!-- proof-start -->
### 証明

$k_i=\ker H^i(f)$、$q_i=\operatorname{coker}H^i(f)$ と置きます。これらは有限な $R$ 加群です。[写像錐の短完全列と長完全列](../../../基礎論系/CATB/CATB7-02/index.md#thm-catb7-02-long-exact) を第1節の接続射の計算と組み合わせると、$0\to q_i\to H^i(E)\to k_{i+1}\to0$ は短完全です。両端が有限なので中央も有限です。従って

$$
\ell_R(H^i(E))=\ell_R(q_i)+\ell_R(k_{i+1}).
$$

さらに $H^i(C)\to H^i(D)$ の像を $I_i$ と置けば

$$
\begin{aligned}
\ell_R(H^i(C))&=\ell_R(k_i)+\ell_R(I_i),\\
\ell_R(H^i(D))&=\ell_R(I_i)+\ell_R(q_i).
\end{aligned}
$$

差は $\ell_R(q_i)-\ell_R(k_i)$ です。最初の等式を交代和にし、第二項で $j=i+1$ と置き換えると

$$
\begin{aligned}
\chi_\ell(E)
 &=\sum_i(-1)^i\ell_R(q_i)
   +\sum_j(-1)^{j-1}\ell_R(k_j)\\
 &=\sum_i(-1)^i
    (\ell_R(H^i(D))-\ell_R(H^i(C))) .
\end{aligned}
$$

和は有限なので添字の変更に収束の問題はありません。これが主張です。
<!-- proof-end -->

例えば次数0に $C=R/p^2R$、$D=R/p^3R$ を置き、$f([x])=[px]$ とします。$px\in p^3R$ は $x\in p^2R$ と同値なので単射。余核は $R/pR$ です。錐の Euler長は $3-2=1$ となり、余核の長さと一致します。$f=0$ に変えると $H^{-1}=R/p^2R$、$H^0=R/p^3R$ になり、Euler長は同じ1です。従って Euler長だけから比較写像の核と余核を復元することはできません。

## 3. 行列式線で基底の変化を記録する

行列の行列式は基底を指定して初めて数になります。複体では次数ごとに基底が異なるため、まず基底の変化を受け止める階数1の加群を作ります。

階数 $r$ の有限自由 $R$ 加群 $F$ について、最高次の交代積 $\bigwedge^r_R F$ は、基底 $e_1,\ldots,e_r$ の積 $e_1\wedge\cdots\wedge e_r$ が生成する階数1の自由加群です。ここで外積は多重線形で、二つの引数が等しければ零とする関係で作ったものです。

体上の [最高次外積と基底の取り替え](../../../基礎科目/LA/LA3E/index.md#thm-la3e-top-form-change-of-basis) と同じ展開が自由加群にも成り立ちます。実際、$e_j'=\sum_i e_i A_{ij}$ を積に代入すると、添字が重複する項は零になり、置換の項だけが残ります。その符号付き係数和は $\det A$ です。

基底を選べばこの積の係数を求める交代多重線形写像が通常の行列式として存在するので、生成元は零でなく、自由に $R$ 倍できます。$r=0$ では空の積を1として $R$ を取ります。

階数1の自由加群 $L$ の逆の役をするものは双対 $L^\vee=\operatorname{Hom}_R(L,R)$ です。生成元 $e$ に対し $e^\vee(e)=1$ とすると、$ae$（$a$ は単元）の双対生成元は $a^{-1}e^\vee$。従ってテンソル積 $L\otimes_R L^\vee$ の評価は $e\otimes e^\vee\mapsto1$ を与え、基底の変更に依存しません。

<a id="def-sac3-determinant-line"></a>

<!-- formal-statement-start -->
> **定義（有限自由複体の行列式線）**  
> $C$ を有界な有限自由 $R$ 加群の余鎖複体とする。$r_i=\operatorname{rank}_R C^i$、$L_i=\bigwedge_R^{r_i}C^i$ とおき、

$$
\det_R C=\bigotimes_i L_i^{(-1)^i}
$$

> と定める。指数 $+1$ は $L_i$、指数 $-1$ は $L_i^\vee$ を表し、因子を次数の昇順に並べる。ここでは通常の加群のテンソル積として扱う。
<!-- formal-statement-end -->

<!-- definition-example-start: def-sac3-determinant-line -->
**定義の確認**。$C^{-1}=R^2$、$C^0=R^2$、他は零とし、微分を $\operatorname{diag}(p,p^3)$ とします。各項は有限自由で、非零項は2個なので隣接微分の合成は零です。基底を $(a_1,a_2)$、$(b_1,b_2)$ とすると、定義通りに奇数次数を双対にして

$$
e=(a_1\wedge a_2)^\vee\otimes(b_1\wedge b_2)
$$

が $\det_R C$ の生成元です。例えば $a_1$ を単元 $u$ 倍すれば第一因子が $u^{-1}$ 倍となり、$e$ は $u^{-1}e$ になります。微分の係数によらず階数1の自由加群が得られます。
<!-- definition-example-end -->

微分は行列式線の定義にまだ登場していません。微分を使えば、有理数上でコホモロジーが消える場合にこの線の中の特別な有理元を選べます。その格子に対する位置が Euler長を記録します。

## 4. 有理数上の完全性から長さを取り出す

$Z^i=\ker d_C^i$、$B^i=\operatorname{im}d_C^{i-1}$ と書きます。$R$ は PID なので [PID上自由加群の部分加群は自由](../../MOD/MOD2/index.md#thm-mod2-submodule-free) により、両者は有限自由です。$H^i=Z^i/B^i$ が有限なら両者の階数は同じです。実際、商の各生成元を殺す $p$ の冪を共通に選べば $p^N Z^i\subset B^i\subset Z^i$ となり、有理数上の張る空間が一致するからです。

$C^i_K=K\otimes_R C^i$、$Z^i_K=K\otimes_R Z^i$、$B^i_K=K\otimes_R B^i$ と書きます。有理係数の元は共通分母を払えば整数格子の元に戻せるため、延長した微分の核と像はそれぞれ $Z^i_K,B^{i+1}_K$ です。先の階数の議論より $Z^i_K=B^i_K$ となり、有理数上の複体は完全です。

$B^i_K$ の順序付き基底を $\beta^i$ とし、$\beta^{i+1}$ を $C^i_K$ に持ち上げた列を $\widetilde\beta^{i+1}$ とします。$d^i$ は持ち上げを元の基底に送るので、次の結合列は $C^i_K$ の基底です。

$$
(\beta^i,\widetilde\beta^{i+1}).
$$

独立性は微分をかけて後半の係数を零にし、前半の独立性を使えば確認できます。任意の元も、微分の像を後半で表し、その差を前半で表せるので張ります。この基底の最高次外積を $w_i$ とします。$w_i$ の交代テンソル積は有理数上の行列式線の非零元となります。

<a id="thm-sac3-determinant-length"></a>

<!-- formal-statement-start -->
> **定理（行列式線の有理元とEuler長）**  
> $C$ を有界な有限自由 $R$ 加群の余鎖複体とし、全コホモロジーが有限生成捩れとする。$B^i_K=K\otimes_R\operatorname{im}d_C^{i-1}$ とおく。各次数で $B^i_K$ の順序付き基底 $\beta^i$ と $\beta^{i+1}$ の微分による持ち上げ $\widetilde\beta^{i+1}$ を取り、結合基底の最高次外積を $w_i$ とする。このとき

$$
s_C=\bigotimes_i w_i^{(-1)^i}\in K\otimes_R\det_R C
$$

> は基底と持ち上げに依存しない。$\det_R C$ の任意の生成元 $e$ に対して $s_C=\lambda e$ と書けば

$$
v_p(\lambda)=\chi_\ell(C).
$$
<!-- formal-statement-end -->

### 証明の見取り図

各境界の基底は隣り合う二次数で一度ずつ使われ、偶奇の符号が反対なので基底変更の行列式が相殺されます。格子内の指数は $B^i\subset Z^i$ の有限な商から得られます。

<!-- proof-start -->
### 証明

持ち上げを変更した差は微分の核 $Z^i_K=B^i_K$ に属します。従って後半の基底ベクトルに前半の線形結合を加えただけであり、結合基底の行列式は変わりません。

$\beta^i$ の基底の取り替えを表す行列を $A_i$ とすると、$w_i$ は $\det A_i\det A_{i+1}$ 倍されます。これは変更後の持ち上げを元の持ち上げの $A_{i+1}$ による線形結合として選べるためです。

積に現れる $\det A_i$ の指数は $(-1)^i+(-1)^{i-1}=0$。よって $s_C$ は不変です。

次に $R$ 上の $Z^i$ の基底 $z^i$ と $B^i$ の基底 $b^i$ を取ります。$B^{i+1}$ は自由なので、その各基底元の持ち上げ $c^{i+1}$ を $C^i$ に取れます。微分で持ち上げの係数を決定し、残りを核の基底で表せるので $(z^i,c^{i+1})$ は $C^i$ の $R$ 基底です。$b^i=z^i T_i$（列ベクトルを並べた記法）とすると、$(b^i,c^{i+1})$ の最高次外積は前の基底の最高次外積の $\det T_i$ 倍です。

$T_i$ は同階数の自由加群間の単射を表します。[Smith標準形定理](../../MOD/MOD2/index.md#thm-mod2-smith-normal-form) を適用すると、可逆行列による左右の変換で対角成分を $p^{a_{ij}}$（$a_{ij}\ge0$）にできます。従って

$$
\begin{aligned}
H^i(C)&\simeq\bigoplus_j R/p^{a_{ij}}R,\\
v_p(\det T_i)&=\sum_j a_{ij}
=\ell_R(H^i(C)).
\end{aligned}
$$

指数0の成分は零加群です。前の結合 $R$ 基底の交代テンソル積を $e_0$ とすれば

$$
s_C=\left(\prod_i(\det T_i)^{(-1)^i}\right)e_0.
$$

任意の生成元 $e$ と $e_0$ の比は $R$ の単元で付値0なので、$v_p(\lambda)$ は上の各付値の交代和に等しくなります。
<!-- proof-end -->

例えば第3節の二項複体の境界の基底を $(p b_1,p^3 b_2)$、持ち上げを $(a_1,a_2)$ とすれば

$$
s_C=p^4(a_1\wedge a_2)^\vee\otimes(b_1\wedge b_2)=p^4 e.
$$

余核の長さ $1+3=4$ と一致します。これを次数0,1へ移すと $s$ の係数は $p^{-4}$ になり、Euler長も $-4$ です。ここでは有理元を格子の生成元で割った係数の付値を採用しました。逆に有理元を1とする同型で格子の生成元を数に直せば付値の符号が逆になります。

[写像錐のEuler長の加法性](#thm-sac3-cone-length) と組み合わせれば、コホモロジーが有限な比較写像について、錐の有理元の付値は元の二複体の付値の差になります。これは長さの等式です。行列式線間の同型や符号まで指定する一般の行列式関手は別途構成が必要です。

## 5. 演習

以下、$R=\mathbb Z_{(p)}$ とする。

### A1. 次数を追う

次数0だけの $R^2$ から $R^2$ への行列 $\operatorname{diag}(p^2,p^5)$ の写像錐を作り、コホモロジーとEuler長を求めよ。

- Level: A
- ID: SAC3-A1

<!-- solution-start -->
**詳細解答。** [余鎖写像の写像錐](../../../基礎論系/CATB/CATB7-02/index.md#def-catb7-02-cone) により次数 $-1$ に始域、次数0に終域があり、微分は指定行列です。$R$ は整域で対角成分が非零なので核は零です。余核は $R/p^2R\oplus R/p^5R$。位数は $p^7$、長さ7で、[Euler長](#def-sac3-euler-length) は7です。
<!-- solution-end -->

### A2. シフト

次数 $-1,0$ に $R$ を置く微分 $p^3$ の複体を $C$ とする。$C[1]$ の非零項・微分・Euler長を求めよ。

- Level: A
- ID: SAC3-A2

<!-- solution-start -->
**詳細解答。** [余鎖複体のシフト](../../../基礎論系/CATB/CATB7-02/index.md#def-catb7-02-shift) によって非零項は $-2,-1$ に移り、微分は $-p^3$ です。単射性は保たれ、像は $p^3R$ のまま。唯一の非零群は $H^{-1}=R/p^3R$ です。奇数次数なので $\chi_\ell(C[1])=-3$。
<!-- solution-end -->

### A3. 有理元の符号

次数0,1の $R\xrightarrow{p^4}R$ の複体について、標準基底で行列式線の生成元と有理元を求めよ。

- Level: A
- ID: SAC3-A3

<!-- solution-start -->
**詳細解答。** 次数0の基底を $a$、次数1の基底を $b$ とすると [行列式線](#def-sac3-determinant-line) の生成元は $e=a\otimes b^\vee$。境界の基底を $p^4b$ と選び、その持ち上げが $a$ です。従って $s_C=a\otimes(p^4b)^\vee=p^{-4}e$。付値 $-4$ は次数1の余核の長さ4に負号を付けた値と一致します。
<!-- solution-end -->

### A4. 加法性

次数0だけに $R/p^4R$ と $R/p^2R$ を置いた二複体の間の自然な商写像について、錐のEuler長を二通りで求めよ。

- Level: A
- ID: SAC3-A4

<!-- solution-start -->
**詳細解答。** 商写像は全射で核は $p^2R/p^4R\simeq R/p^2R$。錐では核は次数 $-1$ に来るため Euler長は $-2$。[写像錐のEuler長の加法性](#thm-sac3-cone-length) の仮定も満たし、終域と始域の長さの差は $2-4=-2$ です。
<!-- solution-end -->

### B1. 負号の必要性

$C=D$ を次数0,1の $R\xrightarrow p R$ とし、$f=1_C$ とする。錐の各微分を計算し、そのコホモロジーが全て零になることを元の計算で示せ。

- Level: B
- ID: SAC3-B1

<!-- solution-start -->
**詳細解答。** 錐の次数 $-1,0,1$ は順に $R,R^2,R$。微分は

$$
x\mapsto(x,-px),\qquad (y,z)\mapsto py+z.
$$

合成は $px-px=0$。第一微分は第一成分が恒等なので単射。第二微分の核は $(y,-py)$ の全体で第一微分の像と一致します。第二微分は $(0,z)$ を $z$ へ送るので全射です。従って全ての群は零です。第一微分の第二成分を $+px$ とすると合成が $2px$ になり、複体でなくなります。
<!-- solution-end -->

### B2. 余核と行列式

次数 $-1,0$ の自由複体の微分が次の行列で与えられるとする。コホモロジーの長さ、有理元の付値を求めよ。

$$
T=\begin{pmatrix}p^2&p\\0&p^3\end{pmatrix}.
$$

- Level: B
- ID: SAC3-B2

<!-- solution-start -->
**詳細解答。** 行列式は $p^5$ で非零なので有理数上で可逆、$R^2$ 上で単射です。

列を交換し、第2行から $p^2$ 倍の第1行を引きます。さらに第2列から $p$ 倍の第1列を引き、第2行の符号を変えます。

$$
\begin{aligned}
T&\longrightarrow \begin{pmatrix}p&p^2\\p^3&0\end{pmatrix}
\longrightarrow\begin{pmatrix}p&p^2\\0&-p^4\end{pmatrix}\\
&\longrightarrow\begin{pmatrix}p&0\\0&-p^4\end{pmatrix}
\longrightarrow\begin{pmatrix}p&0\\0&p^4\end{pmatrix}.
\end{aligned}
$$

操作は全て $R$ 上可逆なので [行列の同値と余核](../../MOD/MOD2/index.md#prop-mod2-equivalence-cokernel) により余核は $R/pR\oplus R/p^4R$、長さ5です。

$H^{-1}=0$ で、[行列式線の有理元とEuler長](#thm-sac3-determinant-length) により有理元の付値は $+5$。元の基底で境界を微分の列と選べば係数は実際に $\det T=p^5$ です。
<!-- solution-end -->

### B3. 三項複体

次数 $-1,0,1$ に $R,R^2,R$ を置き、微分を $x\mapsto(p^2x,0)$ と $(y,z)\mapsto p^5z$ とする。全コホモロジーと、標準基底に対する有理元の係数を求めよ。

- Level: B
- ID: SAC3-B3

<!-- solution-start -->
**詳細解答。** 合成は零です。第一微分は単射。第二微分の核は $R(1,0)$、第一微分の像は $p^2R(1,0)$ なので $H^0=R/p^2R$。末尾の余核は $R/p^5R$。従って Euler長は $2-5=-3$ です。

各標準基底を $a,(b_1,b_2),c$ とすると、$B^0$ の基底を $p^2b_1$、持ち上げを $a$、$B^1$ の基底を $p^5c$、持ち上げを $b_2$ と選べます。[有理元の構成](#thm-sac3-determinant-length) から

$$
s_C=a^\vee\otimes(p^2b_1\wedge b_2)\otimes(p^5c)^\vee
=p^{-3}a^\vee\otimes(b_1\wedge b_2)\otimes c^\vee.
$$

係数の付値も $-3$ です。
<!-- solution-end -->

### C1. 比較写像の錐と整数格子

次数 $-1,0$ の二項複体 $C=(R\xrightarrow{p^2}R)$、$D=(R\xrightarrow{p^5}R)$ に対し、$f^{-1}=1$、$f^0=p^3$ とする。余鎖写像条件を確認し、錐の全群を微分から求め、行列式線の有理元の付値を計算せよ。

- Level: C
- ID: SAC3-C1

<!-- solution-start -->
**詳細解答。** $d_D f^{-1}=p^5=f^0d_C$ なので余鎖写像です。[余鎖写像の写像錐](../../../基礎論系/CATB/CATB7-02/index.md#def-catb7-02-cone) は次数 $-2,-1,0$ の

$$
R\xrightarrow{x\mapsto(x,-p^2x)}R^2
\xrightarrow{(y,z)\mapsto p^5y+p^3z}R
$$

となります。合成は $p^5x-p^5x=0$。第一微分は単射で、第二微分の核は $p^3(p^2y+z)=0$ より $(y,-p^2y)$ の全体。従って負次数は零です。第二微分の像は $p^3R$（$y=0$ とすれば全て得られる）で、$H^0=R/p^3R$。

次数 $-2,-1,0$ の標準基底を $a,(b_1,b_2),c$ とし、$B^{-1}$ の基底を $b_1-p^2b_2$、持ち上げを $a$、$B^0$ の基底を $p^3c$、持ち上げを $b_2$ と選びます。結合基底の中間の外積は $(b_1-p^2b_2)\wedge b_2=b_1\wedge b_2$。有理元は

$$
s_E=p^3a\otimes(b_1\wedge b_2)^\vee\otimes c.
$$

係数の付値は3。[写像錐のEuler長の加法性](#thm-sac3-cone-length) による $5-2=3$ とも一致します。個々の整数格子を有理数上で同一視しただけでは、この3という欠損は見えません。
<!-- solution-end -->

## 参考文献

- C. A. Weibel, An Introduction to Homological Algebra, Cambridge University Press, 1994, Chapter 1, Chapter 10.
- [OpenAI, Synthetic arithmetic cohomology I. Construction and Riemann–Roch（2026年12月25日版）](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex). 本講は算術的な長さの構成ではなく、局所代数における比較の準備である。
