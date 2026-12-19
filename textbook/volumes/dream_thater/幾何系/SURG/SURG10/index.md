# SURG10 手術障害・零障害とホモトピー同値への手術

## 1. 零にしたいものは核そのものか、その安定同値類か

[SURG7 の中間次元核の整数格子](../SURG7/index.md#thm-surg7-middle) は、偶数次元の法写像の問題を一つの自由整数格子に集約しました。[偶数次元の二次L群](../SURG9/index.md#def-surg9-lgroup) では双曲平面を加えても変わらない類を作りました。核が残っている写像でも、核が双曲平面だけなら、適切な手術で消せることが期待されます。

本講では閉連結向き付き単連結な滑らかな $n$ 次元多様体 $M,X$、$n\ge6$ と [次数1法写像](../SURG6/index.md#def-surg6-normal-map) $(f,b,\xi)$ を対象にします。二つの法写像が法コボルディックである条件は [法不変量の定義](../SURG6/index.md#def-surg6-invariant) で学びました。

ここでは $I=[0,1]$、$\operatorname{pr}_X:X\times I\to X$ は時間座標を忘れる射影です。向き付きコボルディズム $W$ の境界を $-M\sqcup M'$（入口の向きを反転）とし、対の写像 $F:W\to X\times I$ が両端の写像を延長します。標的上の束を $\operatorname{pr}_X^*\xi$ とする場合には安定法同型 $\nu_W\simeq F^*\operatorname{pr}_X^*\xi$ が両端と適合し、端のカラーでは積になり、相対基本類について

$$
F_*[W,\partial W]=[X\times I,X\times\partial I]
$$

が成立することも必要です。

手術で核を消し切れるかどうかを、一つの群の元で判定したいと考えます。偶数次元 $n=2k$ では [中間次元未満の法手術](../SURG7/index.md#thm-surg7-low) により $k$ 連結な写像 $g:N\to X$ に変更できます。ここで $k$ 連結とはホモトピー群の誘導写像が次数 $i<k$ で同型、次数 $k$ で全射になることです。整数ホモロジーの中間核を

$$
K=K_k(g)=\ker(g_*:H_k(N;\mathbb Z)\to H_k(X;\mathbb Z))
$$

と書きます。[中間次元核の整数格子](../SURG7/index.md#thm-surg7-middle) と [整数格子の二次精密化](../SURG8/index.md#def-surg8-quadratic) から、法データに由来する非退化二次形式 $(K,\lambda,\mu)$ が得られます。奇数次元では中間付近の核を二次 formation（非退化二次形式と二つのラグランジュ部分群を指定したもの）で記録します。偶奇で異なる安定化を用いることは [L群の計算](../SURG9/index.md#thm-surg9-period) につながります。

<a id="def-surg10-obstruction"></a>

<!-- formal-statement-start -->
> **定義（手術障害）**
> 閉連結向き付き単連結滑らかな $n$ 次元多様体間の次数1法写像 $(f,b,\xi)$ に対し、Wall の手術障害 $\sigma(f,b)\in L_n(\mathbb Z)$ を次のように取る。$n=2k\ge6$ では低次の法手術で $k$ 連結に変更した法写像の中間次元核の非退化二次形式の安定同値類とする。$n=2k+1\ge7$ では中間次元付近の二次 formation の安定コボルディズム類を取る。これらの構成と法コボルディズムによる不変性は Wall の手術理論の定理である。
<!-- formal-statement-end -->
<!-- definition-example-start: def-surg10-obstruction -->
**定義の確認**：$M=X=S^n$（$n\ge6$）とします。閉連結向き付き滑らかな単連結多様体であり、$f=\operatorname{id}_{S^n}$ は基本類を保つので次数1です。$\xi=\nu_{S^n}$ とし、$b$ を恒等安定法同型に取れば [次数1法写像](../SURG6/index.md#def-surg6-normal-map) になります。恒等写像は全てのホモトピー群で同型なので低次手術を要しません。全ての整数ホモロジーの誘導写像も恒等で、核は零です。偶数次元では零群上の唯一の二次形式が整数双対 $0$ への同型を与えるため非退化で、[偶数次元の二次L群](../SURG9/index.md#def-surg9-lgroup) の零類です。奇数次元でも [単連結L群の計算](../SURG9/index.md#thm-surg9-period) により属する群自体が零です。
<!-- definition-example-end -->


幾何的二次形式の構成は SURG8 と同じ法データを使います。任意に精密化を選び直すことはできません。ここでは Ranicki, *Algebraic and Geometric Surgery*, Chapters 10–12 の構成・不変性と幾何的実現を文献入力とし、どのような代数条件を判定するかを証明・計算します。

## 2. 偶数次元の障害の計算

偶数次元 $2k$ の法写像を [中間次元未満の法手術](../SURG7/index.md#thm-surg7-low) によって $k$ 連結に変更したものを $g:N\to X$ と書きます。

$k$ が偶数なら $n$ は4の倍数です。閉向き付き $4j$ 次元多様体 $Y$ の符号数 $\operatorname{sign}(Y)$ はその中間次元実交叉形式の符号数です。

$k$ が奇数なら $Q_{-1}=\mathbb Z/2$ への精密化 $\mu$ を使います。[奇数中間次元の二次精密化の座標表示](../SURG8/index.md#thm-surg8-odd) のように

$$
\mu(x+2y)=\mu(x)+4\mu(y)+[2\lambda(x,y)]=\mu(x)
$$

なので、剰余類 $[x]\in K/2K$ に対して

$$
q([x])=\mu(x)
$$

と定めることができます。この $q$ の [Arf不変量](../SURG8/index.md#def-surg8-arf) が必要になります。

<a id="thm-surg10-even"></a>

<!-- formal-statement-start -->
> **定理（偶数次元障害の検出）**
> $M,X$ を閉連結向き付き単連結滑らかな $n=2k\ge6$ 次元多様体とし、$(f,b,\xi)$ を次数1法写像とする。$g:N\to X$ を低次法手術で $k$ 連結にした法写像、$(K,\lambda,\mu)$ をその中間次元の非退化二次形式とする。$n=4j$ の場合、整数座標で

$$
\sigma(f,b)=\frac{\operatorname{sign}(M)-\operatorname{sign}(X)}8.
$$
> $n=4j+2$ の場合、$\sigma(f,b)=\operatorname{Arf}(q)$ である。ただし $q:K/2K\to\mathbb F_2$ は $\mu$ の誘導する精密化である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

変更後の法同型を $b'$ と書きます。[手術障害](#def-surg10-obstruction) の法コボルディズム不変性により、$L_n(\mathbb Z)$ における等式

$$
\sigma(f,b)=\sigma(g,b')=[K,\lambda,\mu]
$$

を得ます。右辺の角括弧は二次形式の安定同値類を表します。[単連結L群の計算](../SURG9/index.md#thm-surg9-period) を適用すると $n=4j$ では座標は $\operatorname{sign}(\lambda)/8$、$n=4j+2$ では前講の有限体へ降りた精密化の Arf になります。

対称の場合、$g$ は次数1なので [次数1写像の中間ホモロジー核の直交分解](../SURG4/index.md#thm-surg4-degree-one-kernel) を $g:N\to X$ に適用し、実係数へ拡張すると

$$
H_k(N;\mathbb R)=sH_k(X;\mathbb R)\oplus(K\otimes\mathbb R)
$$

を得ます。$s=D_Ng^*D_X^{-1}$ は Poincaré 双対写像 $D_N,D_X$ を使った分裂です。第一因子は $X$ の中間交叉形式と同型です。各因子を正負の平方項に対角化した基底を合わせると、正負の指数はそれぞれ直和で足されるので

$$
\operatorname{sign}(N)=\operatorname{sign}(X)+\operatorname{sign}(\lambda)
$$

となります。

さらに $M,N$ は向き付きコボルディックです。符号数のコボルディズム不変性の根拠を確認します。$W$ は次元 $2k+1$、境界は $Y=-M\sqcup N$ であり、$i:Y\hookrightarrow W$ は包含写像とします。以下のホモロジー・コホモロジーは実係数です。[相対ホモロジーの長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) から

$$
U=\ker(i_*:H_k(Y)\to H_k(W))
=\operatorname{im}(\partial:H_{k+1}(W,Y)\to H_k(Y))
$$

です。境界をもつ多様体の Poincaré–Lefschetz 双対性（外部入力）により $H_{k+1}(W,Y)$ は $H^k(W)$ に対応し、境界写像 $\partial$ は境界への制限 $i^*:H^k(W)\to H^k(Y)$ に符号を除いて対応します。$Y$ の [Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) の写像を $D_Y$ とすると

$$
U=D_Y(\operatorname{im} i^*)
$$

です。境界の交叉形式 $\lambda_Y$ について、$v\in H_k(Y)$ と $a\in H^k(W)$ を取ると

$$
\lambda_Y(v,D_Y i^*a)=\langle i^*a,v\rangle
=\langle a,i_*v\rangle
$$

です。実係数の評価はホモロジーとその双対の間の完全なペアリングなので、全ての $a$ に対して右辺が零となる条件は $i_*v=0$ です。従って $U^\perp=U$。非退化対称実形式でこの条件が成立すれば $\dim U=\dim H_k(Y)/2$ です。$U$ の基底とその交叉双対を選ぶと交叉行列は $\begin{pmatrix}0&I\\I&A\end{pmatrix}$ となり、双対側の基底を $A/2$ だけ $U$ 方向に補正すれば $A$ が零になります。各双曲平面の固有値は $1,-1$ で符号数は零です。従って

$$
0=\operatorname{sign}(Y)
=-\operatorname{sign}(M)+\operatorname{sign}(N).
$$

以上から $\operatorname{sign}(\lambda)=\operatorname{sign}(M)-\operatorname{sign}(X)$ を得て、8で割れば主張の式です。
<!-- proof-end -->


例えば $n=8$ で核の正・負の指数が $10,2$ なら障害の座標は $(10-2)/8=1$。一方、$n=6$ で核が標準交代平面、基底値が $(1,1)$ なら対角交叉数は全て零ですが [Arf不変量](../SURG8/index.md#def-surg8-arf) は1です。符号数だけで両者を扱うことはできません。

## 3. 代数的な核の消去を追跡する

零障害は [偶数次元の二次L群](../SURG9/index.md#def-surg9-lgroup) における安定同値類が零であることです。$H_\varepsilon^s$ は双曲平面 $H_\varepsilon$ の $s$ 個の直交和を表し、$s=0$ の場合は零階数形式です。

安定化後の双曲基底を $e_i,f_i$（$1\le i\le s$）と書くと、交叉は

$$
\lambda(e_i,f_j)=\delta_{ij},\qquad
\lambda(f_i,e_j)=\varepsilon\delta_{ij}
$$

で、同じ種類の基底間の交叉は零です。

[ラグランジュ部分群](../SURG9/index.md#def-surg9-lagrangian) の一部 $U_1=\mathbb Ze_1$ に沿って一つずつ核を減らす計算ができます。直交商 $U_1^\perp/U_1$ とは $U_1$ と直交する元を $U_1$ の元の違いで同一視した群です。まずこの計算を幾何的な実現から分離します。

<a id="thm-surg10-reduction"></a>

<!-- formal-statement-start -->
> **定理（双曲核の逐次消去）**
> 整数上の有限階数自由な非退化 $\varepsilon=(-1)^k$ 二次形式 $F$ の $L_{2k}(\mathbb Z)$ における類が零であるとする。ある $r,s\ge0$ に対し $F\oplus H_\varepsilon^r\cong H_\varepsilon^s$ となる。この双曲基底を $e_i,f_i$ とすると、$U_1=\mathbb Ze_1$ による商 $U_1^\perp/U_1$ に交叉形式と精密化が降り、$H_\varepsilon^{s-1}$ と同型になる（$s>0$）。この操作を $s$ 回行えば零階数形式になる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[偶数次元の二次L群](../SURG9/index.md#def-surg9-lgroup) の安定同値の定義で比較相手を零階数形式とすれば、第一の主張が従います。$v=\sum_i(a_i e_i+b_i f_i)$ と置くと $\lambda(e_1,v)=b_1$。従って $U_1^\perp$ の元では $b_1=0$ です。
$$
U_1^\perp=\mathbb Ze_1\oplus\bigoplus_{i=2}^s(\mathbb Ze_i\oplus\mathbb Zf_i).
$$
商では第一項が消えます。$v,w\in U_1^\perp$ と $u,u'\in U_1$ に対し

$$
\lambda(v+u,w+u')=\lambda(v,w)+\lambda(u,w)+\lambda(v,u')+\lambda(u,u')
=\lambda(v,w)
$$

です。後の三項は直交条件と $\varepsilon$ 対称性によって零です。精密化についても

$$
\mu(v+u)=\mu(v)+\mu(u)+[\lambda(v,u)]=\mu(v)
$$

なので良定義です。

商の元は $e_i,f_i$（$2\le i\le s$）の剰余類で一意に表示できます。残った基底の交叉行列は元の第2平面以降のブロックと一致し、精密化も

$$
\mu(v)=\left[\sum_{i=2}^s a_i b_i\right]
$$

です。各ブロックの行列式が $-\varepsilon=\pm1$ なので積も $\pm1$、整数双対への同型が保たれます。階数は $2s$ から $2(s-1)$ へ減ります。これを繰り返し $s=0$ に達します。
<!-- proof-end -->


この直交商は [中間次元手術の直交商](../SURG4/index.md#thm-surg4-middle-surgery) の代数的模型です。ただし代数的商が計算できるだけでは、実際に埋め込まれた標構付き球面が存在することは分かりません。

低次手術と中間次元手術の違いを表にまとめます。

|  | 低次 $p<k$（$n=2k$） | 中間 $p=k$ |
|---|---|---|
| 球面の次元と余次元 | $p,2k-p$ | $k,k$ |
| 二つの球面の期待交叉次元 | $2p-2k<0$ | $0$ |
| 法データ | 安定範囲で標構を調整 | 自己交叉と精密化を調べる |
| 消去の記述 | ホモトピー群の核を商にする | 双曲対の直交商 |

中間次元では一般位置にしても交叉点が残ることがあります。符号が反対の二つの交叉点を弧でつなぎ、その境界を張る円板を用いて除去する操作が Whitney trick です。単連結性はそのループを零ホモトピックにするために使われます。$k\ge3$ では円板の内部と $k$ 次元球面の期待交叉次元が $2+k-2k=2-k<0$ なので、一般位置によって余分な交叉を避ける余地があります。4次元では $k=2$ なのでこの不等式が成立しません。円板の標構や複数の交叉の同時除去も含めた完全な実現定理は次節で引用します。

## 4. 零障害からホモトピー同値へ

これまでの代数的消去を幾何的に実現するには高次元手術理論の定理が必要です。次の定理で、零障害が必要なだけでなく十分でもあることを確認します。

<a id="thm-surg10-wall"></a>

<!-- formal-statement-start -->
> **定理（単連結手術障害定理）**
> （Wall の手術障害定理の単連結・閉滑らかな場合）$M,X$ を閉連結向き付き単連結滑らかな $n$ 次元多様体、$n\ge6$ とする。次数1法写像 $(f,b,\xi)$ が、法コボルディックな次数1法写像 $(f',b',\xi)$ で $f'$ がホモトピー同値であるものへ変更できることと、$\sigma(f,b)=0$ が同値である。
<!-- formal-statement-end -->


**文献入力と適用の論証**：Wall, *Surgery on Compact Manifolds* および Ranicki, *Algebraic and Geometric Surgery*, Theorem 1.16, Chapters 10–12 の手術障害定理を、上の範囲に制限して用います。必要性は障害の法コボルディズム不変性と、ホモトピー同値の核が零であることから従います。奇数次元の障害群は本講の単連結の場合には零です。

偶数次元の十分性で用いる主要段階を分けます。

1. [中間次元未満の法手術](../SURG7/index.md#thm-surg7-low) を適用し、$k$ 連結な法写像に変更します。単連結、閉、滑らか、$2k\ge6$ なので仮定を満たします。
2. [双曲核の逐次消去](#thm-surg10-reduction) により、必要な双曲安定化の後、消去すべきラグランジュの基底が得られます。
3. **幾何的実現の入力**：高次元手術理論はこの安定化を法コボルディズムで実現し、ラグランジュに対応する核の代表を法データと両立する互いに素な標構付き埋め込みへ取り直して手術できることを保証します。球面に沿う法標構、零ホモトピー円板への写像の延長、交叉除去、手術後の連結性の保持がここで必要です。格子の商の計算だけからこの段階を導いたわけではありません。
4. 得られた $g:N\to X$ は $k$ 連結で $K_k(g)=0$ です。[中間次元核の整数格子](../SURG7/index.md#thm-surg7-middle) により他の次数の核も零、[次数1写像の整数ホモロジー分裂](../SURG7/index.md#thm-surg7-split) により各次数で全射です。従って全整数ホモロジー群で同型です。両空間は単連結CW型なので [単連結CW複体のホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead) を適用して $g$ はホモトピー同値です。

奇数次元の十分性は Ranicki 第12章の formation の幾何的実現を含む手術障害定理をそのまま用います。偶数次元の直交商を奇数次元に流用することはできません。単連結なら $L_{2k+1}(\mathbb Z)=0$ なので本講の範囲では次数1法写像をホモトピー同値へ変更できます。

ここでいう結論は元の $f$ が同値であるという主張ではありません。また、出口の $f'$ が微分同相であるとも主張していません。例えば単連結な8次元で非零の双曲核がある場合、元の中間ホモロジー写像は単射ではありませんが、零障害なら法コボルディックな同値を得られます。どの同値が微分同相から来るか、互いにどう分類されるかは次講の構造集合で扱います。

一般の基本群では群環上の障害群と目標とする同値の種類を対応させなければなりません。単連結の結果を整数係数のホモロジー同値だけで一般化することはできません。5次元の適用は本講の範囲から外し、境界次元との関係を後で個別に扱います。

## 5. 演習

<a id="ex-surg10-a01"></a>

### SURG10-A01 次元の判定

- Level: A

閉向き付き単連結滑らかな多様体の法写像について、次元 $4,6,7,8$ のどれが本講の手術定理の範囲に入り、障害群は何ですか。

<!-- solution-start -->
**詳細解答**

[単連結手術障害定理](#thm-surg10-wall) は本講では $n\ge6$ に限定します。6,7,8 は範囲内で、[単連結L群の計算](../SURG9/index.md#thm-surg9-period) から順に $\mathbb Z/2,0,\mathbb Z$。4 は範囲外です。
<!-- solution-end -->

<a id="ex-surg10-a02"></a>

### SURG10-A02 符号数差

- Level: A

閉連結向き付き単連結滑らかな8次元多様体間の次数1法写像で $\operatorname{sign}(M)=24,\operatorname{sign}(X)=8$ とします。障害の整数座標を求めてください。

<!-- solution-start -->
**詳細解答**

[偶数次元障害の検出](#thm-surg10-even) によって $(24-8)/8=2$。非零なので [単連結手術障害定理](#thm-surg10-wall) により法コボルディックなホモトピー同値は存在しません。
<!-- solution-end -->

<a id="ex-surg10-a03"></a>

### SURG10-A03 双曲核の階数

- Level: A

単連結8次元の中間核が双曲平面3個の直和であるとします。核の階数と障害は何ですか。

<!-- solution-start -->
**詳細解答**

各平面の階数は2なので合計6。双曲平面の符号数は0で、[単連結L群の計算](../SURG9/index.md#thm-surg9-period) により障害は0です。核の階数が6であっても零障害です。
<!-- solution-end -->

<a id="ex-surg10-a04"></a>

### SURG10-A04 法データを確認する理由

- Level: A

球面の埋め込み $e:S^p\to M$ と次数1法写像の基底写像 $f:M\to X$ を取ります。$f\circ e$ が零ホモトピックであることだけで法手術が許されるといえますか。

<!-- solution-start -->
**詳細解答**

零ホモトピーにより円板写像 $h:D^{p+1}\to X$ を取り、境界上で $h|_{S^p}=f\circ e$ とできます。ただしハンドルを取り付けるには [埋め込み球面の手術可能性](../SURG3/index.md#thm-surg3-framed-criterion) の実際の法標構が必要です。さらに既存の安定法同型がハンドル上に延長する必要があります。[中間次元未満の法手術](../SURG7/index.md#thm-surg7-low) では低次の安定範囲がその延長を助けますが、中間次元では核の精密化を調べます。
<!-- solution-end -->

<a id="ex-surg10-b01"></a>

### SURG10-B01 整数核の商

- Level: B

対称双曲平面2個を $e_i,f_i$ で表し、$U_1=\mathbb Ze_1$ に沿う代数的消去を行います。$U_1^\perp/U_1$ の基底と交叉行列を求めてください。

<!-- solution-start -->
**詳細解答**

$v=\sum(a_ie_i+b_if_i)$ について $\lambda(e_1,v)=b_1$ なので $U_1^\perp=\mathbb Ze_1\oplus\mathbb Ze_2\oplus\mathbb Zf_2$。商では $e_1$ が零になり、$e_2,f_2$ が基底です。交叉行列は $\begin{pmatrix}0&1\\1&0\end{pmatrix}$、精密化は $a_2b_2$ で、[双曲核の逐次消去](#thm-surg10-reduction) の1段です。
<!-- solution-end -->

<a id="ex-surg10-b02"></a>

### SURG10-B02 Arf障害

- Level: B

本講の仮定を満たす6次元の次数1法写像が3連結で、中間核の整数交代形式が標準平面2個、順序付き基底 $(e_1,f_1,e_2,f_2)$ における精密化の値が $(1,1,0,0)$ とします。障害と消去可能性を答えてください。

<!-- solution-start -->
**詳細解答**

[Arf不変量](../SURG8/index.md#def-surg8-arf) は $1\cdot1+0\cdot0=1$。よって $L_6(\mathbb Z)=\mathbb Z/2$ の非零類です。第二平面だけなら零値の基底を消去する代数条件を満たしますが、[単連結手術障害定理](#thm-surg10-wall) によると全核を除いて法コボルディックな同値にすることはできません。
<!-- solution-end -->

<a id="ex-surg10-b03"></a>

### SURG10-B03 零の核から同値へ

- Level: B

閉向き付き単連結滑らかな $10$ 次元多様体間の5連結な次数1法写像で $K_5=0$ とします。なぜ有理ホモロジーだけでなく整数ホモロジー同値となるか説明してください。

<!-- solution-start -->
**詳細解答**

[中間次元核の整数格子](../SURG7/index.md#thm-surg7-middle) から $i\ne5$ で $K_i=0$、仮定から $K_5=0$。[整数ホモロジー分裂](../SURG7/index.md#thm-surg7-split) は全次数で全射を保証するので核零と合わせて同型です。閉滑らかな多様体はCW型を持ち、単連結なので [ホモロジー同値判定](../../HTOP/HTOP6/index.md#cor-htop6-homological-whitehead) によりホモトピー同値です。
<!-- solution-end -->

<a id="ex-surg10-c01"></a>

### SURG10-C01 零障害と手術の条件

- Level: C

本講の仮定を満たす8次元の次数1法写像を4連結にしたところ、核の二次形式が $E_8\oplus(-E_8)$ となったとします。障害、代数的消去の回数、幾何的実現に必要な追加の論証、最終的な結論を説明してください。

<!-- solution-start -->
**詳細解答**

[単連結L群の計算](../SURG9/index.md#thm-surg9-period) により $(8-8)/8=0$。[ラグランジュ部分群からの双曲分解](../SURG9/index.md#thm-surg9-split) と [対角部分群の計算](../SURG9/index.md#ex-surg9-c01) から階数16の核は双曲平面8個に分解します。[双曲核の逐次消去](#thm-surg10-reduction) による代数的な商は各回階数を2減らすので8回で零です。ただし格子の基底だけでは実際の埋め込みや法標構の存在を示していません。中間次元の球面代表・法標構・交叉の除去・法同型の延長は [単連結手術障害定理](#thm-surg10-wall) の幾何的入力により保証され、必要な安定化を含む実際の手術の回数を8と断定はできません。結論は法コボルディックなホモトピー同値の存在であって、元の写像のホモトピー同値性や微分同相性ではありません。
<!-- solution-end -->

## 6. まとめ

低次法手術で核を中間次元付近に集め、偶数次元では非退化二次形式から障害を計算します。安定同値類が零なら代数的には双曲平面の消去が可能です。幾何的な実現は高次元の手術障害定理の入力であり、出口の整数ホモロジー同値からホモトピー同値を得るには単連結性を使います。次講は法コボルディズムの類と同値の類の間の関係を考えます。

## 参考文献

- A. Ranicki, *Algebraic and Geometric Surgery*, Oxford University Press, 2002, Theorem 1.16, Chapters 10–12. [出版社](https://academic.oup.com/book/9774)
- C. T. C. Wall, *Surgery on Compact Manifolds*, 2nd ed., AMS, 1999.
