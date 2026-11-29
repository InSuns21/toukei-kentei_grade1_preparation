# HTOP12 Eilenberg–Mac Lane空間・Postnikov塔

[Whitehead定理](../HTOP5/index.md#thm-htop5-whitehead) は全ホモトピー群の同型を誘導する写像から空間の同値を判定します。しかし群の一覧だけでは、そのような写像が存在するとは限りません。今回は高次の群を順に忘れる空間を作り、逆に一つの群を付け加えるときに必要な接着情報を調べます。

## 1. 一つの次数だけを残す

例えば円周の基本群は整数群ですが、二次以上の球面写像はすべて縮められます。このように特定の次数だけに情報を集中させる空間を考えます。以下、[CW複体](../HTOP4/index.md#def-htop4-cw) の基点は零胞体に取り、$n$ は正整数とします。[高次ホモトピー群](../HTOP1/index.md#def-htop1-absolute) を $\pi_i(X)$ と略記し、基点は文脈で固定します。[群構造](../HTOP1/index.md#thm-htop1-group) により $i\ge2$ ではアーベル群です。$\pi_i(X)=0$ は一次の非可換群の場合も含め自明群を表します。

<a id="def-htop12-em"></a>

<!-- formal-statement-start -->
> **定義（Eilenberg–Mac Lane空間）**
>
> $n=1$ なら群 $A$、$n\ge2$ ならアーベル群 $A$ を取る。道連結な基点付きCW複体 $K$ が次の条件を満たすとき、Eilenberg–Mac Lane空間 $K(A,n)$ とする。
>
> - $\pi_n(K)\cong A$。
> - 正整数 $i\ne n$ に対し $\pi_i(K)=0$。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop12-em -->
**定義の確認**：円周 $S^1$ は一つの零胞体と一つの一次胞体を持つ道連結なCW複体です。[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) は整数群です。二次以上の球面写像とそのホモトピーは実直線の被覆へ持ち上げられ、実直線は可縮なので、[円周の高次ホモトピー群の消滅](../HTOP2/index.md#ref-htop2-circle-higher-groups) により $\pi_i(S^1)=0$ ($i\ge2$) です。従って $S^1$ は $K(\mathbb Z,1)$ の模型です。
<!-- definition-example-end -->

$A=0$ なら一点がどの次数についても模型になります。一般の群をどう実現するかを考えるため、先に余分な次数を消す方法を作ります。

## 2. 高次の球面写像だけを消す

例えば $S^2$ から三次のホモトピー群を消したければ、三次球面の写像を境界とする四次円板を貼ればよいと考えられます。四次以上の胞体の付着は二次以下の群を変えません。この性質を繰り返します。

<a id="def-htop12-section"></a>

<!-- formal-statement-start -->
> **定義（Postnikov切断）**
>
> 道連結な基点付きCW複体 $X$ と整数 $n\ge1$ に対し、道連結なCW複体 $P_nX$ と基点を保つ写像 $j_n:X\to P_nX$ が
>
> - $1\le i\le n$ で $(j_n)_*:\pi_i(X)\to\pi_i(P_nX)$ が同型、
> - $i>n$ で $\pi_i(P_nX)=0$
>
> を満たすとき、この組を第 $n$ Postnikov切断とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop12-section -->
**定義の確認**：$X=S^1$ の場合はすべての $n\ge1$ について $P_nX=S^1$、$j_n=\mathrm{id}$ と取れます。上で確認した通り一次は整数群、二次以上は零群です。恒等写像はすべての群上で同型であり、$i>n$ なら $i\ge2$ なので消滅条件も成立します。
<!-- definition-example-end -->

<a id="thm-htop12-section-existence"></a>

<!-- formal-statement-start -->
> **定理（Postnikov切断の胞体構成）**
>
> 道連結な基点付きCW複体 $X$ と整数 $n\ge1$ に対し、$X$ に次元 $n+2$ 以上の胞体を付着して第 $n$ Postnikov切断を構成できる。
<!-- formal-statement-end -->

見取り図は、$m=n+1$ から始めて次数 $m$ の全元を円板の境界にし、次の次数へ移ることです。付着で新しい高次の群が生じても、次の段で処理できます。

<!-- proof-start -->
### 証明

$Y_{n+1}=X$ とし、各 $m\ge n+1$ で $\pi_m(Y_m)$ の全元 $a$ について基点付き代表 $f_a:S^m\to Y_m$ を一つ選びます。これを境界写像として

$$
Y_{m+1}=Y_m\cup_{\{f_a\}}\coprod_a D^{m+1}
$$

を作ります。ここで $\coprod$ は非交和、添字 $a$ は選んだ代表の属する群の元です。

代表 $f_a$ は [胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) により基点を固定して胞体写像に選び直せます。従って境界は $Y_m$ の $m$ 次骨格に入ります。付着後も元の複体は部分複体です。

[相対胞体の次元と相対群の消滅](../HTOP4/index.md#thm-htop4-relative-vanishing) により

$$
\pi_i(Y_{m+1},Y_m)=0\qquad(1\le i\le m).
$$

[相対ホモトピー長完全列](../HTOP1/index.md#thm-htop1-exact) の部分

$$
\pi_{i+1}(Y_{m+1},Y_m)\to\pi_i(Y_m)
\to\pi_i(Y_{m+1})\to\pi_i(Y_{m+1},Y_m)
$$

で $i<m$ なら両端が零なので中央の写像は同型です。$i=m$ なら右端が零なので全射です。一方どの $f_a$ も付着した円板上へ延長されます。円板を境界の基点へ線形に縮め、その収縮と延長写像を合成すれば基点固定の零ホモトピーが得られるので、中央の写像は全元を零へ送ります。よって $\pi_m(Y_{m+1})=0$ です。

$P_nX$ をこの増大列の和にCW位相を入れたものとします。[CW複体のコンパクト部分集合](../HTOP4/index.md#lem-htop4-compact) により、球面または球面と区間の積からの写像の像は有限部分複体に収まります。その有限個の胞体はある有限段にすべて含まれます。従って各 $\pi_i(P_nX)$ の代表は有限段で現れ、二つの代表のホモトピーも有限段で検出されます。$i\le n$ ではどの段も同型を誘導し、$i>n$ では $m=i$ の段で零になって以後も零です。これで両条件を満たします。
<!-- proof-end -->

この胞体構成で得た模型は、他のCW模型とも比較できます。別の第 $n$ 段 $j'_n:X\to Q$ が与えられたとき、$j'_n$ を付着胞体へ順に延長します。次元 $d\ge n+2$ の胞体の境界は $S^{d-1}$ です。その像の基点が $Q$ の指定基点と異なっても、道連結性と [基点変更による同型](../HTOP1/index.md#thm-htop1-action) によって $\pi_{d-1}(Q)=0$ です。従って境界写像は零ホモトピックであり、球面の錐である円板へ延長できます。

得られた写像 $P_nX\to Q$ は $X$ 上で $j'_n$ に一致します。従って $i\le n$ では両方の切断写像が同型であることから同型を誘導し、$i>n$ では両側の群が零です。[Whiteheadの定理](../HTOP5/index.md#thm-htop5-whitehead) により、この写像はホモトピー同値です。

ここから、$n\ge2$ の任意のアーベル群 $A$ に対する $K(A,n)$ の存在も分かります。自由アーベル群 $F$ から $A$ への全射を取り、核を $R$ とします。

$F$ の基底に対応する $n$ 次球面の一点和 $W$ は、[胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) により $(n-1)$ 連結です。

[胞体鎖群と胞体境界](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) を使います。ここで有限CW複体の計算を任意のCW複体にも使える理由は、特異鎖とその境界が有限個の特異単体からなり、それらのコンパクトな像が有限部分複体に収まるためです。胞体鎖も有限個の胞体の有限和なので、[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) の比較を有限部分複体の包含に沿って適用できます。

$W$ の胞体鎖の $n$ 次群は $F$ であり、上下の次数は零です。[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) により $\pi_n(W)\cong H_n(W)\cong F$ です。

$R$ の各元に対応する球面写像に沿って $(n+1)$ 胞体を付着した空間を $V$ とします。

[胞体境界の係数公式](../../ATOP/ATOP22/index.md#thm-atop22-incidence) によって、新しい胞体の境界は各 $n$ 胞体への写像度を係数とします。[Hurewicz準同型](../HTOP6/index.md#def-htop6-hurewicz-map) で球面写像が表すホモロジー類は、まさにこの係数を並べた $F$ の元です。

関係元 $r\in R$ に対応する胞体の基底元を $e_r$ とすると、

$$
d_{n+1}(e_r)=r,\qquad d_n=0.
$$

従って胞体境界の像が $R$ なので

$$
H_n(V)=F/R\cong A.
$$

$V$ は $n$ 次未満の正次元胞体を持たないため、[胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) により依然として $(n-1)$ 連結です。[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) から $\pi_n(V)\cong A$ です。

[胞体構成](#thm-htop12-section-existence) を $V$ に適用すれば $P_nV$ が目的の空間となります。

$n=1$ の任意の群については群表示の生成元を円周、関係式を二次胞体で実現してから $P_1$ を取れます（Hatcher, *Algebraic Topology*, Corollary 1.28 および Example 4.16）。

## 3. 二次の整数群を実現する射影空間

[複素射影空間](../../CM/CM1-10/index.md#def-cm1-10-projective-space) $\mathbb{CP}^m$ は $\mathbb C^{m+1}$ の複素直線全体です。単位ベクトルで直線を表すと、同じ直線を表すベクトルは位相因子だけ異なります。$\mathbb{CP}^{m-1}$ は最後の座標が零の直線に対応し、補集合は最後の座標を1とした $\mathbb C^m$ です。閉円板からの写像

$$
z\longmapsto [z:\sqrt{1-\|z\|^2}],\qquad
z\in D^{2m}
$$

を考えます。$D^{2m}$ は $\mathbb C^m$ の閉単位円板で、$[z:w]$ は同次座標です。内部では [標準アフィン座標](../../CM/CM1-10/index.md#def-cm1-10-standard-chart) を取ると

$$
v=\frac{z}{\sqrt{1-\|z\|^2}},
\qquad z=\frac{v}{\sqrt{1+\|v\|^2}}
$$

という互いに逆の連続写像が得られます。従って内部は補集合へ同相であり、境界では最後の座標が零なので $\mathbb{CP}^{m-1}$ に入ります。[複素射影空間の位相的性質](../../CM/CM1-10/index.md#thm-cm1-10-projective-topology) により有限次元の射影空間はコンパクトHausdorffであることから、この円板の付着は射影空間を与えます。従って零次から $2m$ 次までの各偶数次数に一枚ずつ胞体があります。

これらを包含でつないでCW位相を入れた和を $\mathbb{CP}^{\infty}$ とします。有限段では [Hopfファイブレーション](../HTOP3/index.md#thm-htop3-local-product) と同じ位相因子の選び方により

$$
S^1\longrightarrow S^{2m+1}\longrightarrow \mathbb{CP}^m
$$

が局所積になります。実際、$j$ 番目の座標が零でない開集合では、単位代表を $j$ 番目の座標が正実数になるよう一意に選び、元の位相因子を円周座標とします。逆写像は選んだ代表に円周座標を掛けるものです。

[ファイブレーションのホモトピー長完全列](../HTOP2/index.md#thm-htop2-long-exact) で $2\le i<2m+1$ と取ると、

$$
0\to\pi_i(\mathbb{CP}^m)\to\pi_{i-1}(S^1)\to0
$$

となります。両端の零は [胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) による球面の低次群の消滅です。一次の群も全空間の一次群とファイバーの成分集合が自明なので零です。

任意の固定次数 $i$ について十分大きい $m$ を取ればこの範囲に入ります。[コンパクト部分集合の性質](../HTOP4/index.md#lem-htop4-compact) により、極限空間への球面写像とホモトピーは有限段に収まります。二次の同型はファイブレーションの包含に関する自然性により、どの段でも円周の基本群の同じ元に対応します。実際、接続写像を $\partial_m:\pi_2(\mathbb{CP}^m)\to\pi_1(S^1)$、包含を $i_m:\mathbb{CP}^m\to\mathbb{CP}^{m+1}$ とすると、ファイバー上の写像は恒等写像なので

$$
\partial_{m+1}\circ(i_m)_*=\partial_m.
$$

$m\ge1$ で両方の接続写像が同型であるため、$(i_m)_*=\partial_{m+1}^{-1}\circ\partial_m$ も同型です。よって

$$
\pi_i(\mathbb{CP}^{\infty})=
\begin{cases}
\mathbb Z & i=2,\\
0 & i\ne2,\ i\ge1
\end{cases}
$$

であり、$\mathbb{CP}^{\infty}$ は道連結なCW複体なので $K(\mathbb Z,2)$ の模型です。有限の $\mathbb{CP}^m$ では高次の群が残ることに注意します。

## 4. コホモロジーを写像で表す

[特異コホモロジー群](../../ATOP/ATOP28/index.md#def-atop28-cohomology) の一つの元はコサイクルの類です。Eilenberg–Mac Lane空間を使うと、その元を空間からの写像のホモトピー類として扱えます。$[T,K]$ は連続写像 $T\to K$ の自由ホモトピー類（基点を固定しないホモトピーによる同値類）の集合とします。写像 $f:T\to K$ に対する $f_*$ はホモトピー群やホモロジー群の共変な誘導写像を表し、$f^*$ は [特異コホモロジーの誘導準同型](../../ATOP/ATOP28/index.md#thm-atop28-pullback) で定義した逆向きの引戻しを表します。

<a id="thm-htop12-representability"></a>

<!-- formal-statement-start -->
> **定理（コホモロジーの表現定理）**
>
> CW複体 $T$、アーベル群 $A$、整数 $n\ge1$ に対して、同型 $\pi_n(K(A,n))\cong A$ を固定すると、普遍類 $u\in H^n(K(A,n);A)$ があり、
>
$$
[T,K(A,n)]\longrightarrow H^n(T;A),\qquad
[f]\longmapsto f^*u
$$
>
> は自然な全単射である。定値写像は零類に対応する。
<!-- formal-statement-end -->

一般の表現定理は Hatcher, *Algebraic Topology*, §4.3, Theorem 4.57 を用います。同書では写像のホモトピー類がコホモロジー理論の公理を満たすことを示し、胞体の次数ごとの比較から通常のコホモロジーと同定しています。ここではその一般比較定理を入力とします。

同書の基点付きの記述から自由ホモトピー類に移る際には、各道連結成分で基点を選びます。基点を動かすことによる同一視は基本群の作用です。$n\ge2$ なら値域が単連結であり、$n=1$ なら基本群はアーベル群なので共役が自明です。従ってこの同一視によって新たに異なる類が等しくなることはありません（同書 p.394）。

普遍類の正規化は次のように理解できます。$K=K(A,n)$ と置くと、$n\ge2$ では [絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) により

$$
H_n(K;\mathbb Z)\cong A,\qquad H_{n-1}(K;\mathbb Z)=0.
$$

$n=1$ では [次数1のHurewicz定理](../../ATOP/ATOP26/index.md#thm-atop26-hurewicz-one) と $A$ の可換性から

$$
H_1(K;\mathbb Z)\cong A,\qquad H_0(K;\mathbb Z)=\mathbb Z.
$$

いずれの場合も前の次数のホモロジー群は自由アーベル群です。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) の $\operatorname{Ext}$ 項が零になるので、評価による同型

$$
H^n(K;A)\cong\operatorname{Hom}(H_n(K;\mathbb Z),A)
$$

を得ます。固定した $\pi_n(K)\cong A$ に対応する準同型を $u$ に選びます。任意の $f:T\to K$ に対する自然性は

$$
\langle f^*u,z\rangle=\langle u,f_*z\rangle
$$

という [ホモロジー類への評価](../../ATOP/ATOP28/index.md#prop-atop28-evaluation) の関係にも現れます。ただし一般の $T$ で評価だけから全単射が従うわけではなく、その部分が上記の比較定理です。

具体的に $T=S^1$、$A=\mathbb Z$、$n=1$ のとき、写像 $z\mapsto z^d$ は円周の基本群で整数 $d$ に対応します。[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) では $H_0(S^1)=H_1(S^1)=\mathbb Z$ なので Ext 項は零で、$H^1(S^1;\mathbb Z)\cong\operatorname{Hom}(\mathbb Z,\mathbb Z)$ です。普遍類を正向きに一周するループの生成元に対応させると、引戻しはその $d$ 倍です。

二次でも $H^2(S^2;\mathbb Z)\cong\mathbb Z$ なので $S^2\to\mathbb{CP}^{\infty}$ の類は整数で分類されます。写像を指定する代わりに、コホモロジー類を指定できることが次節で重要になります。

## 5. 切断を塔につなぐ

各切断は独立に作れますが、$P_nX$ から $P_{n-1}X$ へ情報を忘れる写像も欲しくなります。

<a id="def-htop12-tower"></a>

<!-- formal-statement-start -->
> **定義（Postnikov塔）**
>
> 道連結な基点付きCW複体 $X$ の各正整数 $n$ に対し、Postnikov切断 $(P_nX,j_n)$ を取る。さらに $n\ge2$ に対し基点付き写像
>
$$
p_n:P_nX\to P_{n-1}X,\qquad p_nj_n=j_{n-1}
$$
>
> が存在するこの系をPostnikov塔とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop12-tower -->
**定義の確認**：$X=S^1$ なら全段を $S^1$ とし、すべての $j_n,p_n$ を恒等写像にします。各段は既に確認した切断であり、恒等写像の合成は恒等写像なので可換条件も満たします。
<!-- definition-example-end -->

<a id="prop-htop12-tower"></a>

<!-- formal-statement-start -->
> **命題（切断間の写像の構成）**
>
> 道連結な基点付きCW複体 $X$ に対して、胞体付着で得たPostnikov切断をPostnikov塔につなげられる。
<!-- formal-statement-end -->

核心は、$P_nX$ を作る際に貼った胞体の境界の次元が $n+1$ 以上なので、既にその次数を消した $P_{n-1}X$ への写像を延長できることです。

<!-- proof-start -->
### 証明

$X\subset P_nX$ において $X$ 上では $j_{n-1}$ を用います。相対胞体の次元を $d\ge n+2$ とすると、すでに定義した写像と付着写像の合成は $S^{d-1}\to P_{n-1}X$ です。$d-1>n-1$ なので $\pi_{d-1}(P_{n-1}X)=0$ です。底空間は道連結であり、どの基点でもこの群は零です。従って合成は円板へ延長できます。次元順に延長しCW位相により連続写像 $p_n$ を得ます。初めの制限を変えていないので $p_nj_n=j_{n-1}$ です。
<!-- proof-end -->

次の図は下へ行くほど高い次数の情報を忘れることを表しています。右側は各段で最後に保持される群です。$p_3$ は三次の群を、$p_2$ は二次の群を忘れます。

$$
\begin{array}{ccc}
P_3X & & \pi_3(X)\\
\downarrow p_3 & & \\
P_2X & & \pi_2(X)\\
\downarrow p_2 & & \\
P_1X & & \pi_1(X)
\end{array}
$$

## 6. 切断の差をファイバーで測る

一般の写像 $f:B\to Y$ はファイブレーションとは限りません。そこで点 $b$ と、基点 $y_0$ から $f(b)$ までの道を一緒に記録した空間を考えます。道の空間にはコンパクト開位相を入れます。これは、区間のコンパクト部分集合の像が指定した開集合に入るという条件で開近傍を生成する位相です。

<a id="def-htop12-hofiber"></a>

<!-- formal-statement-start -->
> **定義（ホモトピーファイバー）**
>
> 連続写像 $f:B\to Y$ と点 $y_0\in Y$ に対し、$y_0$ 上のホモトピーファイバーを
>
$$
\operatorname{hofib}(f)=
\{(b,\gamma)\mid b\in B,\ \gamma:[0,1]\to Y,
\ \gamma(0)=y_0,\ \gamma(1)=f(b)\}
$$
>
> とし、直積の部分空間位相を入れる。$B$ に基点 $b_0$ があり $f(b_0)=y_0$ なら、$(b_0,\mathrm{const}_{y_0})$ を基点とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop12-hofiber -->
**定義の確認**：$f$ が一点 $y_0$ への定値写像なら、道の両端は $y_0$ です。そのような道全体をループ空間 $\Omega Y$ と書くと、対 $(b,\gamma)$ の条件は独立になり、部分空間位相も積位相です。従って $\operatorname{hofib}(f)=B\times\Omega Y$ です。特に $Y$ が一点ならこれは $B$ そのものです。
<!-- definition-example-end -->

始点を $y_0$ に固定した道の空間を $PY$ と書きます。終点評価 $e(\gamma)=\gamma(1)$ は [Serreファイブレーション](../HTOP2/index.md#def-htop2-serre) になります。これを一般の写像でも確かめます。

$$
E_f=\{(b,\eta)\mid\eta(0)=f(b)\},
\qquad e_f(b,\eta)=\eta(1).
$$

ここで $\eta$ は $[0,1]\to Y$ の連続な道です。$E_f$ の点の連続族 $(b_x,\eta_x)$ と、終点から始まるホモトピー $H(x,t)$（$H(x,0)=\eta_x(1)$）が与えられたとします。道の変数を $s$、ホモトピーの変数を $t$ と区別し、

$$
\eta_{x,t}(s)=
\begin{cases}
\eta_x((1+t)s),& (1+t)s\le1,\\
H(x,(1+t)s-1),& (1+t)s\ge1
\end{cases}
$$

と置きます。境界 $(1+t)s=1$ で両式は $\eta_x(1)=H(x,0)$ に一致し、始点は $f(b_x)$、終点は $H(x,t)$、$t=0$ では元の道です。貼り合わせとコンパクト開位相の指数法則（区間が局所コンパクトHausdorff）により $(b_x,\eta_{x,t})$ は連続な持上げです。特にパラメータ空間を円板に取ればSerreの持上げ条件を満たします。

また次の包含を考えます。

$$
B\longrightarrow E_f,\qquad b\longmapsto(b,\mathrm{const}_{f(b)}).
$$

道 $\eta(s)$ を $\eta(ts)$（$t$ を1から0へ動かす）に置き換えてこの部分空間へ強変形レトラクトできます。終点評価とこの包含との合成は $f$ です。

終点が $y_0$ のファイバーは道の逆走 $\eta(s)\mapsto\eta(1-s)$ により上の定義と同相です。従って [ファイブレーションのホモトピー長完全列](../HTOP2/index.md#thm-htop2-long-exact) を元の写像 $f$ に対して使えます（Hatcher, §4.3, Proposition 4.64）。

<a id="prop-htop12-layer"></a>

<!-- formal-statement-start -->
> **命題（Postnikov塔の一段のファイバー）**
>
> 道連結な基点付きCW複体 $X$ のPostnikov塔について、整数 $n\ge2$ とする。写像 $p_n:P_nX\to P_{n-1}X$ のホモトピーファイバーは道連結であり、そのCW近似は $K(\pi_n(X),n)$ である。
<!-- formal-statement-end -->

見取り図は $p_n$ が $n-1$ 次以下で同型を誘導し、底では $n$ 次以上が消えていることを長完全列に代入することです。

<!-- proof-start -->
### 証明

$F=\operatorname{hofib}(p_n)$ とします。可換条件より、$i\le n-1$ では

$$
(p_n)_*=(j_{n-1})_*\circ(j_n)_*^{-1}
$$

が同型です。[ファイブレーションのホモトピー長完全列](../HTOP2/index.md#thm-htop2-long-exact) の一部は

$$
\pi_{i+1}(P_nX)\to\pi_{i+1}(P_{n-1}X)
\to\pi_i(F)\to\pi_i(P_nX)\to\pi_i(P_{n-1}X)
$$

です。$1\le i<n$ では左端の写像が全射（$i=n-1$ のとき終域が零）、右端の写像が単射です。従って $\pi_i(F)=0$ です。

$i=n$ では底の二つの群が零なので $\pi_n(F)\cong\pi_n(P_nX)\cong\pi_n(X)$ です。

$i>n$ では $\pi_{i+1}(P_{n-1}X)$ と $\pi_i(P_nX)$ がともに零なので $\pi_i(F)=0$ です。

一次の写像が全射であり両空間は道連結です。長完全列の成分部分では $\pi_1(P_{n-1}X)\to\pi_0(F)\to\pi_0(P_nX)$ が完全であり、前者の写像は全射かつその像は前段の全射性により基点成分だけです。従って $F$ も道連結です。ここで $\pi_0$ は道連結成分の基点付き集合です。[CW近似定理](../HTOP4/index.md#thm-htop4-cw-approximation) でCW模型を取れば定義の全条件が成立します。
<!-- proof-end -->

## 7. 接着情報を記録する

ここから $X$ を単連結とします。第 $n$ 段を作るには、底 $B=P_{n-1}X$ の上に $K(A,n)$（$A=\pi_n(X)$）を付け加える必要があります。単なる積なら底の各点で同じファイバーを独立に選べます。しかし道の条件を課すと、底の写像に応じて全空間を変えられます。

まず $Y=K(A,n+1)$ とします。道の空間 $PY$ は $\gamma(t)\mapsto\gamma(st)$ ($0\le s\le1$) によって定値道へ縮むので可縮です。終点評価のファイバー $\Omega Y$ について長完全列を取ると、正整数 $i$ に対して

$$
\pi_i(\Omega Y)\cong\pi_{i+1}(Y)
$$

です。$\pi_1(Y)=0$ なので $\Omega Y$ は道連結で、そのCW近似は $K(A,n)$ です。従って写像 $c:B\to K(A,n+1)$ のホモトピーファイバーから、所望のファイバーを持つ段を作れます。

単連結CW複体については、各段をこの方式で実現するようにPostnikov塔の模型を選べるという定理を用います（Hatcher, §4.3, Theorem 4.69 およびその直前の記述）。単連結性により [基本群の高次群への作用](../HTOP1/index.md#thm-htop1-action) が自明であり、同定したファイバーの群に定数係数を使えます。非自明な作用を許す一般の塔には、この定数係数による説明をそのまま適用できません。

<a id="def-htop12-k-invariant"></a>

<!-- formal-statement-start -->
> **定義（Postnikovのk不変量）**
>
> 単連結な基点付きCW複体 $X$ について、Postnikov塔の第 $n$ 段 ($n\ge2$) を、底への射影と整合するように写像
>
$$
c_n:P_{n-1}X\to K(\pi_n(X),n+1)
$$
>
> のホモトピーファイバーのCW模型として実現する。係数群の同定と底の模型を固定し、[コホモロジーの表現定理](#thm-htop12-representability) の普遍類を $u$ としたとき、この段のk不変量は
>
$$
\kappa_n=c_n^*u\in H^{n+1}(P_{n-1}X;\pi_n(X))
$$
>
> である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-htop12-k-invariant -->
**定義の確認**：$X=K(\mathbb Z,2)$ なら $P_1X$ は一点、$P_2X=X$ と取れます。$n=2$、$A=\mathbb Z$、$c_2:*\to K(\mathbb Z,3)$ を基点への写像とします。そのホモトピーファイバーはループ空間で、上の計算によりCW模型は $K(\mathbb Z,2)$ です。第3コホモロジー群 $H^3(*;\mathbb Z)$ は零なので $\kappa_2=0$ です。
<!-- definition-example-end -->

添字 $n$ はここでは追加する群の次数です。Hatcher の記法では底の段を添字とするため、同書の $k_{n-1}$ がここでの分類写像 $c_n$ に対応します。係数群の同型を変更すると類の表示も変わり得るため、模型と同定を明示して比較します。

<a id="prop-htop12-lift"></a>

<!-- formal-statement-start -->
> **命題（k不変量による持上げ判定）**
>
> $B,T$ をCW複体、$A$ をアーベル群、$n\ge2$ とする。写像 $c:B\to K(A,n+1)$ のホモトピーファイバーから $B$ への射影を $q$ とする。写像 $g:T\to B$ に対し、$q\ell=g$ を満たす連続写像 $\ell:T\to\operatorname{hofib}(c)$ が存在するための必要十分条件は
>
$$
g^*(c^*u)=0\quad\text{in }H^{n+1}(T;A)
$$
>
> である。
<!-- formal-statement-end -->

点 $t$ の上にある道を連続的に選ぶことが、合成写像の零ホモトピーを作ることと一致します。

<!-- proof-start -->
### 証明

$\ell(t)=(g(t),\gamma_t)$ と書けば、$\gamma_t(0)=y_0$、$\gamma_t(1)=c(g(t))$ です。コンパクト開位相と区間の局所コンパクト性により、この道の連続族は連続写像 $H:T\times[0,1]\to K(A,n+1)$、$H(t,s)=\gamma_t(s)$ と同値です。つまり $\ell$ の存在は $c\circ g$ が定値写像にホモトピックであることと同値です。

[コホモロジーの表現定理](#thm-htop12-representability) により、これは $(c\circ g)^*u=0$ と同値です。[特異コホモロジーの誘導準同型](../../ATOP/ATOP28/index.md#thm-atop28-pullback) の反変性により $(c\circ g)^*u=g^*c^*u$ なので結論を得ます。
<!-- proof-end -->

特に $g=\mathrm{id}_B$ と置けば、射影に切断（右逆写像）が存在することと $\kappa_n=0$ は同値です。これはPostnikov切断とは別の意味の切断です。

零類なら $c$ は基点 $y_0$ への定値写像にホモトピックです。各 $b$ に対して、そのホモトピーが与える $y_0$ から $c(b)$ への道を $\alpha_b$ とします。$\star$ を先に左側の道をたどる連結、$\bar\alpha_b$ を逆走と書くと、

$$
(b,\gamma)\longmapsto(b,\gamma\star\bar\alpha_b),
\qquad
(b,\omega)\longmapsto(b,\omega\star\alpha_b)
$$

はホモトピーファイバーと積 $B\times\Omega K(A,n+1)$ の間の写像です。両合成では $\alpha_b\star\bar\alpha_b$ または $\bar\alpha_b\star\alpha_b$ が末尾に現れます。往復する区間を連続的に短くして定値道にし、道の再パラメータ化を行えば元の道に戻ります。よって底の点を変えないホモトピー同値です。

### 7.1 球面の第三段は積ではない

[球面の低次ホモトピー群](../HTOP3/index.md#thm-htop3-low-groups) により $\pi_2(S^2)=\pi_3(S^2)=\mathbb Z$ です。第二段の模型を $\mathbb{CP}^{\infty}$ と取れます。実際、包含 $S^2=\mathbb{CP}^1\to\mathbb{CP}^{\infty}$ は二次群を円周の基本群の同じ元に対応させるので同型を誘導します。

仮に第三段のk不変量が零なら、そのCW模型は $\mathbb{CP}^{\infty}\times K(\mathbb Z,3)$ と弱ホモトピー同値です。[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) により $H_3(K(\mathbb Z,3))\cong\mathbb Z$。積の射影と基点を使った包含の合成は恒等写像なので、積の第三ホモロジーは整数群を直和因子として持ちます。弱ホモトピー同値は特異ホモロジー同型を誘導します（Hatcher, §4.1, Proposition 4.21）。

しかし [Postnikov切断の胞体構成](#thm-htop12-section-existence) による $P_3S^2$ は $S^2$ に五次以上の胞体だけを貼ったものです。第第三次の胞体鎖群が零であるため、[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) により $H_3(P_3S^2)=0$ です。有限部分複体からの移行は第2節と同じです。矛盾するので第三段のk不変量は非零です。

[Serreスペクトル系列の球面ファイブレーションの例](../HTOP11/index.md#prop-htop11-sphere-differential) でも、底とファイバーが同じでも接着によって微分と全空間のホモロジーが変わりました。ここでは、接着を写像のコホモロジー類で記述する道具を得ました。

## 8. 演習

### 演習 HTOP12-A1：一つの次数

- Level: A

$K(\mathbb Z,1)$ と $K(\mathbb Z,2)$ の模型を一つずつ挙げ、一次から三次までのホモトピー群を求めよ。

<!-- solution-start -->
**詳細解答**

[定義](#def-htop12-em) と第1・3節の計算より、模型は $S^1$ と $\mathbb{CP}^{\infty}$ である。順に $(\mathbb Z,0,0)$ と $(0,\mathbb Z,0)$ となる。いずれも道連結なCW複体であり、三次より上も零なので模型の全条件を満たす。
<!-- solution-end -->

### 演習 HTOP12-A2：付着の次元

- Level: A

$P_4X$ を胞体構成で作るとき最初に貼る胞体の次元は何か。なぜ四次群が変わらないか。

<!-- solution-start -->
**詳細解答**

[胞体構成](#thm-htop12-section-existence) で $n=4$、$m=5$ であるから六次胞体を貼る。[相対胞体の次元と相対群の消滅](../HTOP4/index.md#thm-htop4-relative-vanishing) により相対群は $i\le5$ で零である。付着後の空間を $Y$ とすると、[相対ホモトピー長完全列](../HTOP1/index.md#thm-htop1-exact) から

$$
0=\pi_5(Y,X)\to\pi_4(X)\to\pi_4(Y)\to\pi_4(Y,X)=0
$$

となり、四次群の写像は単射かつ全射である。以後の付着次元はさらに大きいので四次群は保存される。
<!-- solution-end -->

### 演習 HTOP12-A3：表現される類

- Level: A

写像 $S^1\to S^1$、$z\mapsto z^{-3}$ が表す整数係数一次コホモロジー類を求めよ。正向き一周に対する評価が1である生成元を $u$ とする。

<!-- solution-start -->
**詳細解答**

与えられた写像を $f$ と書く。正向きのループ $z(t)=e^{2\pi it}$ を合成すると

$$
f(z(t))=e^{-6\pi it},\qquad 0\le t\le1.
$$

実直線での持上げは $-3t$、終点と始点の差は $-3$ である。従って [円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) 上で $-3$ 倍を誘導する。

[次数1のHurewicz同型の自然性](../../ATOP/ATOP26/index.md#prop-atop26-naturality) により一次ホモロジーの生成元 $z_1$ も $-3$ 倍される。[評価と引戻し](../../ATOP/ATOP28/index.md#prop-atop28-evaluation) により

$$
\langle f^*u,z_1\rangle=\langle u,-3z_1\rangle=-3.
$$

第4節の評価同型から $f^*u=-3u$ である。
<!-- solution-end -->

### 演習 HTOP12-A4：k不変量の次数

- Level: A

単連結な $X$ の第5段で $\pi_5(X)=\mathbb Z/2\mathbb Z$ とする。分類写像の始域・終域とk不変量の属する群を書け。

<!-- solution-start -->
**詳細解答**

[定義](#def-htop12-k-invariant) で $n=5$、$n-1=4$、$n+1=6$、$A=\mathbb Z/2\mathbb Z$ と代入する。写像の始域は $P_4X$、終域は $K(\mathbb Z/2\mathbb Z,6)$ である。普遍類は六次なので、引戻しは $H^6(P_4X;\mathbb Z/2\mathbb Z)$ に属する。
<!-- solution-end -->

### 演習 HTOP12-B1：巡回群の実現

- Level: B

$S^3$ に写像度4の写像で四次胞体を一枚貼ったCW複体 $V$ から $K(\mathbb Z/4\mathbb Z,3)$ を構成せよ。

<!-- solution-start -->
**詳細解答**

一次・二次胞体がないため [胞体近似定理](../HTOP4/index.md#thm-htop4-cellular-approximation) により $V$ は二連結である。[胞体鎖群](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) の三次と四次はそれぞれ胞体一枚を基底とする整数群である。三次の境界は終域の二次鎖群が零なので零、四次の境界は [胞体境界の係数公式](../../ATOP/ATOP22/index.md#thm-atop22-incidence) と写像度4の仮定から4倍である。従って

$$
H_3(V)=\ker(0)/4\mathbb Z=\mathbb Z/4\mathbb Z.
$$

[絶対Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) で $\pi_3(V)$ もこの群である。[胞体構成](#thm-htop12-section-existence) で $P_3V$ を作ると、五次以上の胞体だけを貼るため一次・二次は零、三次は巡回群のまま、四次以上はすべて零となる。これが目的の模型である。
<!-- solution-end -->

### 演習 HTOP12-B2：ファイバーの群

- Level: B

単連結な $X$ で $\pi_2(X)=\mathbb Z$、$\pi_3(X)=\mathbb Z/2\mathbb Z$ とする。$p_3:P_3X\to P_2X$ のホモトピーファイバー $F$ の一次から四次までの群を長完全列で求めよ。

<!-- solution-start -->
**詳細解答**

[ファイバーの長完全列](../HTOP2/index.md#thm-htop2-long-exact) の四次では $\pi_5(P_2X)=\pi_4(P_3X)=0$ なので $\pi_4(F)=0$。三次では

$$
0\to\pi_3(F)\to\mathbb Z/2\mathbb Z\to0
$$

となる。二次から一次については

$$
0\to\pi_2(F)\to\mathbb Z
\xrightarrow{\cong}\mathbb Z\to\pi_1(F)\to0
$$

となるので同型の核も余核も零である。従って一次・二次・四次は零、三次は $\mathbb Z/2\mathbb Z$ である。一次の写像は全射で底と全空間は道連結なのでファイバーも道連結である。
<!-- solution-end -->

### 演習 HTOP12-B3：持上げの可否

- Level: B

$B=K(\mathbb Z,3)$ とし、$c:B\to K(\mathbb Z,3)$ は恒等写像とする。基点への定値写像 $g_0:S^3\to B$ と、三次群の生成元を表す写像 $g_1:S^3\to B$ のうち、$\operatorname{hofib}(c)$ へ持ち上がるのはどちらか。

<!-- solution-start -->
**詳細解答**

$c$ は恒等写像なので $c\circ g_j=g_j$ である。[表現定理](#thm-htop12-representability) により $g_0^*u=0$ である。一方 $g_1$ は非零のホモトピー類である。$B$ は単連結なので自由ホモトピーでも非零のままであり、全単射により $g_1^*u\ne0$ である。[持上げ判定](#prop-htop12-lift) に $n=2$、$T=S^3$ を代入すると、$g_0$ だけが持ち上がる。実際、$g_0$ には各点で定値道を選べばよい。
<!-- solution-end -->

### 演習 HTOP12-C1：群だけでは段を分類できない

- Level: C

$Y=P_3S^2$ と $Z$ を $\mathbb{CP}^{\infty}\times K(\mathbb Z,3)$ のCW近似とする。両者の全ホモトピー群を比較し、ホモトピー同値ではないことを示せ。さらに $Y$ の第三段のk不変量について結論せよ。

<!-- solution-start -->
**詳細解答**

まず[球面の低次ホモトピー群](../HTOP3/index.md#thm-htop3-low-groups) により $S^2$ は単連結で二次・三次の群が整数群である。[Postnikov切断](#def-htop12-section) では三次以下が保存され、四次以上は零になる。従って $Y$ は単連結で二次・三次の群が整数群、四次以上は零である。積への球面写像とそのホモトピーは座標ごとの写像に分解されるので、積の各ホモトピー群は因子の群の直積である。CW近似は全次数で同型を誘導するため $Z$ の群も同じ一覧になる。

[Postnikov切断の胞体構成](#thm-htop12-section-existence) により $Y$ は二次球面に五次以上の胞体を付着したものを選べる。第三次の胞体鎖群が零なので [胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) により $H_3(Y)=0$ である。他方、積の第二因子への射影と包含の合成は恒等写像なので、ホモロジー上でも合成は恒等写像となる。第二因子の第三群は [Hurewicz定理](../HTOP6/index.md#thm-htop6-hurewicz) により整数群であり、積の第三ホモロジーへ単射で入る。CW近似も弱ホモトピー同値なので特異ホモロジー同型を誘導する（Hatcher, §4.1, Proposition 4.21）。従って $H_3(Z)$ は非零で、$Y,Z$ はホモトピー同値ではない。

もし $Y$ の第三段のk不変量が零なら、[持上げ判定](#prop-htop12-lift) の後で示した積への分裂により $Y$ は $Z$ と弱ホモトピー同値となり、第三ホモロジーが一致するはずである。従ってその類は $H^4(\mathbb{CP}^{\infty};\mathbb Z)$ の非零元である。ホモトピー群の一覧に加え、段を接着する類が必要だと分かる。
<!-- solution-end -->

## 9. 次に学ぶこと

写像をコホモロジー類として分類できることを見ました。次は空間上のベクトル束を分類空間への写像で捉え、束の安定化に進みます。

## 参考文献

- Allen Hatcher, [Algebraic Topology, Chapter 4](https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf), Example 4.16, Examples 4.29・4.44・4.50, Theorem 4.57, Propositions 4.62・4.64, Theorem 4.69.
- Allen Hatcher, Algebraic Topology, §1.2, Corollary 1.28（群表示の実現）。
