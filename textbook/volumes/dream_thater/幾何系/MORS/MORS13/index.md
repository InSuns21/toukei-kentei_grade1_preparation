# MORS13 Morse ホモロジーと胞体／特異ホモロジーの比較・Morse 不等式

前講では [Morse 境界作用素](../MORS12/index.md#def-mors12-morse-chain) を作り、その二乗が零になることを示しました。しかし、この計算から得られる群が多様体自身の穴を測ることはまだ証明していません。今回は、ハンドルの芯を胞体に置き換え、下降軌道の数と胞体の付着係数を結び付けます。その後、境界行列を完全に計算しなくても臨界点の個数を制約できることを示します。

以下、$M$ はコンパクトで境界のない滑らかな $n$ 次元多様体とし、[Morse–Smale 条件](../MORS12/index.md#def-mors12-morse-smale) を満たす組 $(f,g)$ を固定します。ここで $f$ は [Morse 関数](../MORS6/index.md#def-mors6-morse-function)、$g$ は [Riemann 計量](../../GEO/GEO12/index.md#def-geo12-riemannian-metric) です。$X=-\nabla_g f$ は負勾配ベクトル場、$\lambda(p)$ は臨界点 $p$ の指数、すなわち [臨界点での Hessian](../MORS6/index.md#def-mors6-critical-hessian) が負定値となる部分空間の最大次元です。各 [不安定多様体](../MORS12/index.md#def-mors12-stable-unstable) の向きも固定します。特に $M$ 全体の向きは仮定しません。

## 1. ハンドルの厚みを忘れて芯を見る

$D^j$ は閉単位円板、$S^{j-1}=\partial D^j$ はその境界です。$D^0$ は一点、$S^{-1}=\varnothing$ とします。[MORS8 のハンドル付着定理](../MORS8/index.md#thm-mors8-handle-attachment) の一つの臨界点を通過する局所模型では、指数 $k$ に対してハンドルと付着領域はそれぞれ

$$
H=D^k\times D^{n-k},\qquad A=S^{k-1}\times D^{n-k}
$$

です。

[相対ホモロジー群](../../ATOP/ATOP18/index.md#def-atop18-relative-homology) を使うのは、古い部分に含まれる鎖を零とし、新しく増えた情報だけを残したいからです。芯 $D^k\times\{0\}$ は $k$ 次元で、厚みの方向を縮める写像

$$
R_t(u,v)=(u,(1-t)v),\qquad 0\le t\le1
$$

は $A$ を $A$ に送ります。実際、$u\in S^{k-1}$ なら $u$ は変わりません。芯上では常に恒等写像で、$t=1$ には像が芯に入ります。従って対の変形レトラクションであり、対の包含と射影は互いにホモトピー逆になります。

[円板と境界の相対群](../../ATOP/ATOP22/index.md#lem-atop22-disk-relative) を使うと

$$
H_j(H,A;\mathbb Z)\cong
H_j(D^k,S^{k-1};\mathbb Z)
=
\begin{cases}
\mathbb Z & j=k,\\
0 & j\ne k.
\end{cases}
$$

となります。対のホモトピー不変性は、特異鎖のホモトピー作用素が部分空間の鎖も部分空間内へ送るため相対鎖へ降りることから従います。ここで縮めたのはハンドル単体の対であり、付着先を固定したまま全多様体を同じ式で変形できると主張しているわけではありません。

例えば二次元の1ハンドルは長方形です。左右の短辺が付着領域で、それを相対鎖で消すと、芯の区間が一本の1次生成元になります。2ハンドルなら芯は円板全体で、境界を古い部分に送る2次生成元です。

この局所計算は [胞体ごとの相対群の分解](../../ATOP/ATOP22/index.md#thm-atop22-relative-cells) と同じ群を与えます。ただし群の次数が一致するだけでは境界行列の一致は保証されません。さらに、臨界値が指数順に並ぶとも限りません。そこで元の負勾配流を使って、指数順の骨格を直接作ります。

## 2. 不安定多様体から骨格を作る

[Morse 負勾配流の安定多様体定理](../MORS12/index.md#thm-mors12-stable-manifold) により、出発点 $p$ の不安定多様体 $W^u(p)$ は指数 $k=\lambda(p)$ の局所不安定円板を流れで延長した $k$ 次元多様体です。これを開円板として含む閉円板を作るのが、以下のコンパクト化です。これを開胞体の候補にします。単なる閉包が閉円板になるとは限りません。円周の最大点から出る二本の弧は同じ最小点に着くので、その不安定多様体の閉包は円周です。

閉円板の境界上で、二本の弧の到着を別の点として記録するには、途中で止まった軌道も含めて記録する必要があります。途中で止まった臨界点からさらに下降した軌道の列を折れた軌道と呼びました。ここでは最後に到達する点も記録します。$\mathcal M(p,q)$ は [非パラメータ化下降軌道空間](../MORS12/index.md#def-mors12-trajectory-space)、つまり時刻のずれだけが異なる軌道を一つと数えた集合です。指数差1での符号 $\epsilon(\gamma)$ は [下降軌道の符号](../MORS12/index.md#def-mors12-trajectory-sign) に従います。

<a id="thm-mors13-unstable-disks"></a>

<!-- formal-statement-start -->
> **定理（不安定多様体の円板コンパクト化）**
> コンパクトで境界のない滑らかな多様体上の Morse–Smale 組 $(f,g)$ を考え、各不安定多様体の向きを選ぶ。
> 指数 $k$ の臨界点 $p$ に対し、不安定多様体を内部に持つ閉 $k$ 円板と同相な空間 $\widehat W^u(p)$ が存在する。連続な終点評価写像

$$
e_p:\widehat W^u(p)\longrightarrow M
$$

> は内部で元の不安定多様体の包含である。境界は折れた下降軌道と最後の不安定多様体上の点からなり、評価は最後の点を返す。
> 特に指数差1の臨界点 $p,q$ に対し、境界で $W^u(q)$ へ写る部分は

$$
\mathcal M(p,q)\times W^u(q)
$$

> であり、境界の開部分をなす。各軌道に対応する部分上で評価は第二因子への射影であり、境界の向きと $W^u(q)$ の向きとの比較符号は前講の下降軌道の符号に一致する。
<!-- formal-statement-end -->

この幾何学的入力は Lizhen Qin, [An application of topological equivalence to Morse theory](https://arxiv.org/abs/1102.2838v2), arXiv v2 の Theorems 7.8, 8.1(2)（終点評価と向き）を引用します。前講の低次元軌道空間のコンパクト化だけでは、任意の指数の不安定多様体全体の円板性は従いません。一般の計量に対するこの構成には、流れの位相的同値による局所模型への還元と多段の折れた軌道の解析が必要です。

適用条件を確認します。コンパクト性から $f$ は固有写像（コンパクト集合の逆像がコンパクト）で、下に有界です。$\phi_t(x)$ は初期点 $x$ を固定して時刻 $t$ だけを動かす負勾配流です。軌道が臨界点でないとき、[多様体上の連鎖律](../../GEO/GEO2/index.md#thm-geo2-composition-differential) と [勾配の定義](../../GEO/GEO12/index.md#def-geo12-gradient) から

$$
\frac{d}{dt}f(\phi_t(x))
=df_{\phi_t(x)}(X_{\phi_t(x)})
=-g_{\phi_t(x)}(\nabla_g f,\nabla_g f)<0
$$

となります。最後の内積の勾配はすべて $\phi_t(x)$ で評価しています。臨界点の近傍でも $X=-\nabla_g f$ そのものなので、Qin の Definition 2.1 の負勾配型の場の条件（臨界点以外で関数値を減少させ、臨界点近傍ではある計量の負勾配）を満たします。横断性は [Morse–Smale 条件](../MORS12/index.md#def-mors12-morse-smale) そのものです。境界の向きは外向きの方向を最初に置く規約です。前講の [下降軌道の符号](../MORS12/index.md#def-mors12-trajectory-sign) も流れを先頭、到着点の不安定方向を後に置くので、指数差1の境界成分の符号と対応します。

ここで [有限 CW 複体](../../ATOP/ATOP22/index.md#def-atop22-cw) を思い出します。閉円板の境界だけを古い空間へ貼り、内部を新しい開胞体とします。各段までに得た空間が骨格、円板全体からの写像が特性写像です。

任意の非定数下降軌道は [下降軌道空間の次元定理](../MORS12/index.md#thm-mors12-trajectory-dimension) により指数を少なくとも1下げます。従って境界の評価先は必ず低い指数の開胞体です。折れた軌道が二段以上なら指数は少なくとも2下がります。

<a id="thm-mors13-flow-cw"></a>

<!-- formal-statement-start -->
> **定理（下降流による胞体分解）**
> コンパクトで境界のない滑らかな多様体上の Morse–Smale 組の不安定多様体は、$M$ の有限 CW 複体の開胞体をなす。指数 $k$ 以下の不安定多様体の合併が $k$ 次骨格であり、指数 $k$ の臨界点のコンパクト化円板からの評価が特性写像である。
<!-- formal-statement-end -->

### 証明の見取り図

閉円板の境界を一段下の骨格に送ります。全ての点がいずれかの不安定多様体に属し、内部同士が重ならないことを使えば、円板の貼り合わせと元の空間を同一視できます。

<!-- proof-start -->
### 証明

負勾配の流れはコンパクト多様体上で全時刻に定義されます。初期点 $x$ を固定し、逆時間軌道を $z(t)=\phi_{-t}(x)$（$t\ge0$）と書きます。先ほどの式で時刻を $-t$ に置き換え、連鎖律で $d(-t)/dt=-1$ を掛けると

$$
\frac{d}{dt} f(z(t))=g_{z(t)}(\nabla_g f,\nabla_g f)\ge0.
$$

従って $f(z(t))$ は単調非減少かつ有界なので極限値を持ちます。逆時間での集積点 $y$ が非臨界点なら、逆流の短い正時間 $s$ で $f$ が厳密に増えることになります。$y$ に近づく時刻列を $t_i\to+\infty$ として、流れの連続性から時刻 $t_i+s$ の点も $y$ の逆流像に収束します。両時刻列の関数値は同じ極限値を持つので矛盾です。

集積点集合は、各 $T$ 以降の逆時間軌道の閉包の減少共通部分です。各閉包はコンパクトで連結（区間の連続像の閉包）です。この共通部分は非空で連結です。実際、もし二つの互いに素な開近傍で分離できれば、コンパクト性から十分後の閉包がその開近傍の和に含まれ、しかも両方と交わるため連結性に反します。非退化臨界点は孤立し、臨界集合はコンパクトなので有限です。従って連結な集積点集合は一つの臨界点だけになります。軌道がその点に収束しないなら、近傍の外に集積点が存在して矛盾するので、逆時間極限は存在します。

従って各点はちょうど一つの $W^u(p)$ に属します。

$$
M^k=\bigcup_{\lambda(p)\le k}W^u(p),
\qquad M^{-1}=\varnothing
$$

と置きます。[不安定多様体の円板コンパクト化](#thm-mors13-unstable-disks) によれば、$M^k$ は指数 $k$ 以下の有限個のコンパクト円板の評価像の合併で、コンパクトです。境界が低い指数へ写るので、$M^{k-1}$ に指数 $k$ の円板を境界評価写像で付着できます。

得られた商から $M^k$ への評価写像は連続全射です。各円板の内部では単射で、異なる臨界点の内部は互いに素です。残る同一視はすべて境界評価によって指定したものです。従って全単射になります。商はコンパクト、$M^k$ は Hausdorff なので同相です。

$M^0$ は有限個の極小点であり、$M^n=M$ です。以上は [有限 CW 複体の定義](../../ATOP/ATOP22/index.md#def-atop22-cw) の順次付着を満たします。
<!-- proof-end -->

円周では最小点が0骨格、最大点から出る開区間が1胞体です。最大点のコンパクト化区間の両端は最小点に写り、区間内部は一対一です。閉包そのものと特性写像の定義域が異なることがここで確認できます。

## 3. 境界係数が一致する理由

$C_k^{\rm cell}=H_k(M^k,M^{k-1};\mathbb Z)$ を [胞体鎖群](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) とします。各臨界点のコンパクト化円板の向きから対応する胞体基底 $u_p$ を選びます。[胞体ごとの相対群の分解](../../ATOP/ATOP22/index.md#thm-atop22-relative-cells) により、指数 $k$ の臨界点と胞体基底は一対一です。

[胞体境界](../../ATOP/ATOP22/index.md#def-atop22-cellular-chain) を $d_k$、[Morse 境界](../MORS12/index.md#def-mors12-morse-chain) を $\partial_k$ と区別します。$H_k^M(f,g)$ は [Morse ホモロジー群](../MORS12/index.md#def-mors12-morse-homology) です。鎖同型とは各次数で同型であり、境界を取る操作とも可換になる写像です。$p$ を $u_p$ に送るだけでは、まだ鎖複体の同型とは言えません。$d_k u_p$ の各係数が、$\partial_k p$ の係数と一致することを確かめます。

<a id="thm-mors13-comparison"></a>

<!-- formal-statement-start -->
> **定理（Morse ホモロジーと特異ホモロジーの比較）**
> コンパクトで境界のない滑らかな多様体上の Morse–Smale 組 $(f,g)$ に対し、各不安定多様体を向き付ける。臨界点 $p$ を対応する向き付き胞体基底 $u_p$ に送る写像は Morse 複体から下降流による胞体鎖複体への鎖同型である。従って全次数で整数係数の同型

$$
H_k^M(f,g)\cong H_k(M;\mathbb Z)
$$

> が得られる。
<!-- formal-statement-end -->

### 証明の見取り図

付着球面で、特定の一つ下の開胞体に着く部分を探します。各下降軌道がその開胞体のコピーを一つ与えます。コピーの向きが正なら $+1$、負なら $-1$ です。これは [胞体境界の係数公式](../../ATOP/ATOP22/index.md#thm-atop22-incidence) で使った写像度の計算になります。写像度とは、向き付き球面の最高次ホモロジーの生成元が、値域の生成元の何倍に写るかを表す整数です。

<!-- proof-start -->
### 証明

$k\ge2$ として指数 $k$ の臨界点 $p$ と指数 $k-1$ の臨界点 $q$ を取ります。付着写像を $\varphi_p=e_p|_{\partial\widehat W^u(p)}$ とし、$q$ 以外の同次数胞体と $M^{k-2}$ を一点に潰す写像を $\pi_q$ とします。[胞体境界の係数公式](../../ATOP/ATOP22/index.md#thm-atop22-incidence) により $u_q$ の係数は

$$
\deg(\pi_q\circ\varphi_p)
$$

です。定義域は向き付き $(k-1)$ 球面、値域は $q$ の閉円板の境界を潰した $(k-1)$ 球面です。

$W^u(q)$ 内の一点 $y$ を取り、その商での像を $\bar y$ とします。$y$ に着く境界点では折れが二段以上あることはできません（指数差1だからです）。[不安定多様体の円板コンパクト化](#thm-mors13-unstable-disks) の境界表示を適用すると、

$$
(\pi_q\circ\varphi_p)^{-1}(\bar y)
=\{(\gamma,y):\gamma\in\mathcal M(p,q)\}.
$$

この集合は [低次元下降軌道空間のコンパクト化](../MORS12/index.md#thm-mors12-compactification) により有限です。指数差1の部分は境界で開いており、軌道空間は有限離散集合です。従って各逆像点の近くでは評価写像は $W^u(q)$ の近傍への同相で、向きの比較符号が $\epsilon(\gamma)$ です。ここで値域の向きは $u_q$ の向きから取ります。

この局所情報が全体の写像度になる理由も確認します。$m=k-1\ge1$ とし、定義域と値域の球面をそれぞれ $S,T$、その向き付き最高次生成元を $[S],[T]$ と書きます。球面写像を $F=\pi_q\circ\varphi_p$、逆像の有限集合を $P=F^{-1}(\bar y)$ とします。まず $P$ が空でない場合を考えます。

球面から一点 $a$ を除くと可縮です。[対の長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) において、$H_m(S\setminus\{a\})=0$ であり、$H_{m-1}(S\setminus\{a\})\to H_{m-1}(S)$ は $m>1$ なら零群間の写像、$m=1$ なら連結空間の零次群間の同型です。従って

$$
H_m(S;\mathbb Z)\longrightarrow H_m(S,S\setminus\{a\};\mathbb Z)
$$

は同型です。右辺は点 $a$ における局所相対群で、$[S]$ の像が向きに対応する生成元です。

各 $a\in P$ に互いに素な小さい開円板近傍 $U_a$ を取り、$F|_{U_a}$ がその像への同相になるようにします。[切除定理](../../ATOP/ATOP19/index.md#thm-atop19-excision) で $S\setminus\bigcup_{a\in P}U_a$ を取り除けます。この閉集合は $S\setminus P$ の内部に含まれるからです。非交和の特異鎖群は各成分の直和になるので

$$
H_m(S,S\setminus P;\mathbb Z)
\cong\bigoplus_{a\in P}H_m(U_a,U_a\setminus\{a\};\mathbb Z).
$$

各成分は再び切除で一点だけの局所相対群と同型です。$[S]$ をこの直和へ送ると、各成分にはその点での向きに対応する生成元が一つずつ現れます。実際、対の包含 $(S,S\setminus P)\to(S,S\setminus\{a\})$ が誘導する写像は、切除の直和から $a$ 成分を取り出す射影です。

値域でも $H_m(T;\mathbb Z)\to H_m(T,T\setminus\{\bar y\};\mathbb Z)$ は同型です。その向き付き生成元を $\bar u$ とすると、各 $a=(\gamma,y)$ の局所生成元の像は $\epsilon(\gamma)\bar u$ です。[対の写像による誘導準同型](../../ATOP/ATOP18/index.md#thm-atop18-relative-map) の加法性と、絶対群から相対群への写像との可換性を使います。$d=\deg F$ とすると、

$$
F_*[S]=d[T]
\quad\Longrightarrow\quad
d\bar u=\sum_{\gamma\in\mathcal M(p,q)}\epsilon(\gamma)\bar u.
$$

$\bar u$ は無限位数の生成元なので、係数を比較して

$$
\deg(\pi_q\circ\varphi_p)
=\sum_{\gamma\in\mathcal M(p,q)}\epsilon(\gamma)
=n(p,q)
$$

となります。逆像が空の場合には写像が一点を除いた可縮な球面を経由するので次数は零です。

$k=1$ の場合は区間の境界が終点から始点を引いた零次鎖になります。両端の評価先が同じなら二つの寄与は相殺されます。到着する0胞体の向きを反転していれば対応する係数の符号も反転します。これはまさに [符号付き下降軌道数](../MORS12/index.md#def-mors12-morse-chain) です。$k=0$ の境界は両方とも零です。

従って全ての $p$ について

$$
d_k u_p
=\sum_{\lambda(q)=k-1}n(p,q)u_q.
$$

ここで $\Phi_k$ の添字は流れの時刻ではなく鎖群の次数です。$\Phi_k:C_k^M(f,g)\to C_k^{\rm cell}$ を $\Phi_k(p)=u_p$ と定めて整数線形に延長すれば、基底の全単射から $\Phi_k$ は同型です。[Morse 境界の定義](../MORS12/index.md#def-mors12-morse-chain) と上の式を照合すると、各生成元で

$$
\Phi_{k-1}(\partial_k p)
=\sum_{\lambda(q)=k-1}n(p,q)u_q=d_k\Phi_k(p).
$$

従って

$$
d_k\Phi_k=\Phi_{k-1}\partial_k.
$$

特に $\Phi_k$ は核を核へ、$\Phi_k$ は $\partial_{k+1}$ の像を $d_{k+1}$ の像へ同型に送ります。従って商上の同型が定まり、[胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) を有限 CW 複体 $M$ に適用すると、所望の特異ホモロジー群を得ます。
<!-- proof-end -->

この証明は整数係数で成立します。係数を法2で数えるだけでは整数のねじれ部分を復元できないので、向きが重要でした。なお、異なる Morse 関数の鎖群そのものは同型とは限りません。臨界点を二つ増やしても最終的なホモロジー群は変わらないことがあります。

## 4. 臨界点の数だけでどこまで分かるか

ここからは行列を有理数上で考えます。$m_k$ を指数 $k$ の臨界点数とし、範囲外では零とします。指数 $k$ の臨界点を $p_1,\ldots,p_{m_k}$、指数 $k-1$ の臨界点を $q_1,\ldots,q_{m_{k-1}}$ と順序付けます。$D_k$ をこの順序の基底に関する Morse 境界行列とすると、[Morse 境界の定義](../MORS12/index.md#def-mors12-morse-chain) より

$$
\partial_k p_j=\sum_{i=1}^{m_{k-1}}n(p_j,q_i)q_i.
$$

すなわち $D_k$ は $m_{k-1}$ 行 $m_k$ 列で、第 $(i,j)$ 成分は $n(p_j,q_i)$ です。整数係数の鎖 $\sum_j x_jp_j$ の係数列を $x=(x_j)_j$ と書くと、その境界は

$$
\partial_k\left(\sum_jx_jp_j\right)
=\sum_i\left(\sum_j n(p_j,q_i)x_j\right)q_i.
$$

従って境界の係数列は $D_kx$ です。この同じ行列で有理数係数の鎖空間 $\mathbb Q^{m_k}$ 上の線形写像を定めます。整数境界行列の積 $D_{k-1}D_k=0$ は [Morse 境界の二乗零](../MORS12/index.md#thm-mors12-boundary-square) によるので、有理数上でも成立します。以下この拡張された写像も $\partial_k$ と略記します。整数の核を有理数に広げると有理数行列の核になります。実際、有理数解の分母の公倍数を掛ければ整数解になるからです。像も整数行列の列の有理数線形包です。[Smith 標準形による単体ホモロジーの計算](../../ATOP/ATOP14/index.md#thm-atop14-smith-computation) の整数行列の議論は Morse 複体にも適用できます。核の整数基底に関して像の生成元を列に並べ、整数基本変形で対角化すると、非零対角成分の数だけ商の自由階数が減ります。有理数上でも同じ変形が可逆であるため、その数は像の階数に等しく、整数ホモロジー群の自由部分の階数は有理数上の商空間の次元と一致します。有限生成アーベル群の有限位数の元は、有理数に広げると消えます。

$b_k$ を $H_k(M;\mathbb Z)$ の自由部分の階数（Betti 数）、$r_k$ を $D_k$ の有理数上の階数（像の次元）とします。範囲外の鎖群は零なので $r_0=r_{n+1}=0$ です。

<a id="thm-mors13-rank-identity"></a>

<!-- formal-statement-start -->
> **定理（Morse 鎖群の階数恒等式）**
> コンパクトで境界のない滑らかな $n$ 次元多様体上の Morse–Smale 組について、$m_k,b_k,r_k$ をそれぞれ指数 $k$ の臨界点数、整数特異ホモロジー群の階数、Morse 境界の有理数行列の階数とする。このとき

$$
m_k=b_k+r_k+r_{k+1}\qquad(0\le k\le n).
$$
<!-- formal-statement-end -->

核の次元を階数から求め、さらに境界の像の次元を引くことが核心です。

<!-- proof-start -->
### 証明

有理数係数の鎖空間の次元は $m_k$ です。階数・退化次数の関係より

$$
\dim\ker\partial_k=m_k-r_k.
$$

[Morse 境界の二乗零](../MORS12/index.md#thm-mors12-boundary-square) により $\operatorname{im}\partial_{k+1}\subseteq\ker\partial_k$ です。商空間の次元は

$$
\dim(\ker\partial_k/\operatorname{im}\partial_{k+1})
=m_k-r_k-r_{k+1}.
$$

分母を払う議論と [Morse ホモロジーと特異ホモロジーの比較](#thm-mors13-comparison) により左辺は $b_k$ に等しいので移項すれば結論を得ます。
<!-- proof-end -->

例えば円周で極大2個・極小2個が交互に並ぶ場合を考えます。極小を $v,w$、極大を $a,b$ とし、向きを選んで

$$
\partial_1 a=w-v,\qquad
\partial_1 b=v-w
$$

とします。定義域の順序付き基底は $(a,b)$、値域は $(v,w)$ です。各生成元の境界の係数をこの順序で列に並べると境界行列は

$$
D_1=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}
$$

です。実際、任意の係数列 $(x,y)^{\mathsf T}$ に対して

$$
D_1\begin{pmatrix}x\\y\end{pmatrix}
=\begin{pmatrix}-x+y\\x-y\end{pmatrix}
$$

は $\partial_1(xa+yb)$ の係数列です。第2列は第1列の負で第1列は非零なので $r_1=1$ です。$r_0=r_2=0$ と [Morse 鎖群の階数恒等式](#thm-mors13-rank-identity) から $b_0=2-0-1=1$、$b_1=2-1-0=1$ です。臨界点数はどちらの次数でも2ですが、穴の数は変わりません。

[胞体数の Euler 標数](../../ATOP/ATOP22/index.md#thm-atop22-euler) では $\chi(M)$ を胞体数の交互和で計算し、Betti 数の交互和とも一致することを示しました。次の不等式では、臨界点数の途中までの交互和にも制約が掛かります。

<a id="thm-mors13-inequalities"></a>

<!-- formal-statement-start -->
> **定理（Morse 不等式）**
> コンパクトで境界のない滑らかな $n$ 次元多様体上の Morse 関数 $f$ に対し、$m_k$ を指数 $k$ の臨界点数、$b_k$ を整数特異ホモロジー群の階数とする。
>
> 弱 Morse 不等式：

$$
m_k\ge b_k\qquad(0\le k\le n).
$$

> 強 Morse 不等式：

$$
\sum_{j=0}^k(-1)^{k-j}m_j
\ge\sum_{j=0}^k(-1)^{k-j}b_j
\qquad(0\le k\le n).
$$

> $k=n$ では等号が成立し、両辺に $(-1)^n$ を掛ければ Euler 標数

$$
\sum_{j=0}^n(-1)^jm_j=\chi(M)
$$

> が得られる。
<!-- formal-statement-end -->

### 証明の見取り図

弱不等式は階数の非負性です。強不等式では隣り合う次数の境界写像の階数が交互和の中で相殺し、最後の一つだけが残ります。

<!-- proof-start -->
### 証明

[Morse–Smale の正則化定理](../MORS12/index.md#thm-mors12-morse-smale-regularization) により与えられた $f$ に対して条件を満たす計量を選べます。従って [Morse 鎖群の階数恒等式](#thm-mors13-rank-identity) を使えます。階数は非負なので $m_k-b_k=r_k+r_{k+1}\ge0$ です。

強不等式について、差を $S_k$ と置きます。

$$
S_k=\sum_{j=0}^k(-1)^{k-j}(m_j-b_j)
$$

$$
=\sum_{j=0}^k(-1)^{k-j}r_j+
\sum_{i=1}^{k+1}(-1)^{k+1-i}r_i.
$$

第2和では添字を $i=j+1$ に置き換えました。$1\le i\le k$ の係数は

$$
(-1)^{k-i}+(-1)^{k+1-i}=0
$$

です。両端だけが残るので

$$
S_k=(-1)^kr_0+r_{k+1}=r_{k+1}\ge0.
$$

$k=n$ では $r_{n+1}=0$ だから等号です。[胞体数の Euler 標数](../../ATOP/ATOP22/index.md#thm-atop22-euler) により有限 CW 複体の Betti 数の交互和は Euler 標数なので、所望の等式を得ます。
<!-- proof-end -->

例えばトーラスでは [MORS12 の積流の計算（第6節）](../MORS12/index.md) と [Morse ホモロジーと特異ホモロジーの比較](#thm-mors13-comparison) から $(b_0,b_1,b_2)=(1,2,1)$ です。従ってどんな Morse 関数にも少なくとも4個の臨界点があります。弱不等式を満たす $(m_0,m_1,m_2)=(2,2,1)$ は Euler 標数が $2-2+1=1$ となり、トーラスの $1-2+1=0$ と異なるので実現できません。

強不等式は Euler 標数だけよりも強い条件です。例えば球面 $S^2$ の Betti 数を $(1,0,1)$ とし、候補を $(3,1,1)$ とすると、$k=1$ の差は $(1-3)-(0-1)=-1$ で不適合です。さらに高次元では Euler 標数が一致していても途中の交互和で排除できる候補があります。

## 5. 等号と整数係数で残る情報

[Morse 鎖群の階数恒等式](#thm-mors13-rank-identity) を全次数について足すと

$$
\sum_{k=0}^n m_k-\sum_{k=0}^n b_k
=2\sum_{k=1}^n r_k.
$$

従って臨界点総数と Betti 数の総和が等しいとき、全ての境界行列の階数は零です。整数行列が有理数上で零写像なら各成分も零なので、整数ホモロジー群は自由アーベル群になります。

トーラスの積流では四つの臨界点の個数が Betti 数に一致し、実際に各境界行列は零です。一方、実射影平面は [ATOP22 の実射影空間の胞体境界](../../ATOP/ATOP22/index.md#prop-atop22-projective-boundary) により2次から1次への境界が2倍写像です。整数係数では1次に $\mathbb Z/2\mathbb Z$ が残りますが、有理数上では2倍写像が同型なので $b_1=0$ です。Betti 数だけで整数ホモロジー全体を識別できない理由です。

## 6. 演習

<a id="ex-mors13-a01"></a>

### MORS13-A01 ハンドルの相対群

- Level: A

4次元の指数2ハンドルと付着領域を具体的に書き、対の変形レトラクションと全次数の相対群を求めよ。

<!-- solution-start -->
**詳細解答**

$H=D^2\times D^2$、$A=S^1\times D^2$ です。$R_t(u,v)=(u,(1-t)v)$ は第1座標を変えないので $A$ を $A$ へ送り、芯上では全時刻で恒等です。$t=1$ で対の像は $(D^2\times\{0\},S^1\times\{0\})$ となります。従って [円板と境界の相対群](../../ATOP/ATOP22/index.md#lem-atop22-disk-relative) により $H_2(H,A;\mathbb Z)=\mathbb Z$、他の非負次数では零です。厚みの2次元を加えて4次生成元とするのは誤りです。
<!-- solution-end -->

<a id="ex-mors13-a02"></a>

### MORS13-A02 骨格と折れた軌道

- Level: A

指数3の臨界点から指数1の臨界点まで下降し、その臨界点の不安定多様体上の点に達する軌道（途中で折れていてもよい）を考える。終点の不安定多様体が属する骨格の上限を求め、指数3の胞体から指数2の胞体への境界係数には寄与しない理由を述べよ。

<!-- solution-start -->
**詳細解答**

最後の臨界点の指数は1なので、評価先はその1次元不安定多様体です。[下降軌道空間の次元定理](../MORS12/index.md#thm-mors12-trajectory-dimension) により途中の各軌道は指数を1以上下げます。例えば二段に折れたときの指数列は $3,2,1$ です。従って評価先は1骨格に含まれます。[胞体境界の係数公式](../../ATOP/ATOP22/index.md#thm-atop22-incidence) で3胞体から2胞体への係数を読む商では1骨格を一点へ潰すため、この部分は2胞体内部の点への逆像にならず、係数に寄与しません。
<!-- solution-end -->

<a id="ex-mors13-a03"></a>

### MORS13-A03 符号付き係数

- Level: A

指数2の臨界点 $p$ から指数1の $q$ へ三本の軌道があり、符号は $+1,+1,-1$ とする。胞体境界の $q,p$ 成分を求め、$q$ の向きだけ反転した場合も求めよ。

<!-- solution-start -->
**詳細解答**

[比較定理](#thm-mors13-comparison) により係数は $1+1-1=1$ です。$q$ の不安定方向の向きを反転すると、商の向きが逆になるため各交叉の向きも逆になります。軌道の符号は $-1,-1,+1$ に変わり、係数は $-1-1+1=-1$ です。胞体側でも基底 $u_q$ を $-u_q$ に変えたので同じ結果になります。
<!-- solution-end -->

<a id="ex-mors13-a04"></a>

### MORS13-A04 階数から Betti 数へ

- Level: A

2次元の Morse 複体で $m_0=2,m_1=4,m_2=2$、$r_1=r_2=1$ とする。Betti 数と Euler 標数を求めよ。

<!-- solution-start -->
**詳細解答**

$r_0=r_3=0$ です。[階数恒等式](#thm-mors13-rank-identity) から

$$
b_0=2-0-1=1,\quad b_1=4-1-1=2,
$$

$$
b_2=2-1-0=1.
$$

従って $\chi=1-2+1=0$ です。臨界点側でも $2-4+2=0$ となります。これはトーラスの Betti 数と一致しますが、この計算だけで多様体の同相型を決めることはできません。
<!-- solution-end -->

<a id="ex-mors13-b01"></a>

### MORS13-B01 円周での比較

- Level: B

円周で極小点 $v,w$ と極大点 $a,b$ が交互にある。$a$ の開胞体を $v$ から $w$、$b$ を $w$ から $v$ へ向き付ける。$v,w$ の零次元の向きはいずれも正とする。整数胞体鎖群、境界、ホモロジーを求め、Morse 境界との一致を確認せよ。

<!-- solution-start -->
**詳細解答**

二つの区間の始点と終点から、$C_1=\mathbb Z a\oplus\mathbb Z b$、$C_0=\mathbb Z v\oplus\mathbb Z w$ です。区間の境界は終点から始点を引くので

$$
d_1a=w-v,\qquad d_1b=v-w.
$$

任意の $xa+yb$ の境界は $(x-y)(w-v)$ です。従って核は $\mathbb Z(a+b)$、像は $\mathbb Z(w-v)$ です。2次鎖群は零なので $H_1=\mathbb Z(a+b)$ です。0次では $w=v$ という関係だけが入り、$H_0\cong\mathbb Z$ になります。具体的には係数の和 $sv+tw\mapsto s+t$ の核が $\mathbb Z(w-v)$ です。

各極大点から左右の極小点へ向かう二本の軌道は、向き付き区間の始点では負、終点では正の符号を持ちます。[下降軌道の符号](../MORS12/index.md#def-mors12-trajectory-sign) の定義に従うと、$a$ から $v,w$ への係数は順に $-1,+1$、$b$ では逆です。従って $d_1$ と Morse 境界が一致します。
<!-- solution-end -->

<a id="ex-mors13-b02"></a>

### MORS13-B02 強不等式による排除

- Level: B

3次元球面の Betti 数は $(1,0,0,1)$ とする。臨界点数の候補 $(3,1,1,3)$ が弱不等式と Euler 標数の等式を満たすことを確認し、強不等式で判定せよ。

<!-- solution-start -->
**詳細解答**

[弱 Morse 不等式](#thm-mors13-inequalities) について、各成分の差は $(2,1,1,2)$ なので全て非負です。交互和は $3-1+1-3=0$ で、Betti 数の交互和 $1-0+0-1=0$ と一致します。

しかし $k=1$ の [強 Morse 不等式](#thm-mors13-inequalities) の差は

$$
S_1=(1-3)-(0-1)=-1.
$$

これは非負であるべきです。[階数恒等式](#thm-mors13-rank-identity) を直接使っても $r_1=3-1=2$、次に $r_2=1-0-2=-1$ となります。階数が負になることはないので候補は不可能です。
<!-- solution-end -->

<a id="ex-mors13-b03"></a>

### MORS13-B03 ねじれと階数

- Level: B

整数鎖複体 $C_2=C_1=C_0=\mathbb Z$ で $\partial_2$ が2倍写像、$\partial_1=0$ とする。整数ホモロジー群、各 Betti 数、各境界写像の階数を求めよ。

<!-- solution-start -->
**詳細解答**

$\partial_1\partial_2=0$ なので鎖複体です。$\partial_2 x=2x$ は整数上で単射、像は $2\mathbb Z$ です。$\partial_1$ の核は全体、像は零です。従って

$$
H_2=0,\qquad H_1=\mathbb Z/2\mathbb Z,\qquad H_0=\mathbb Z.
$$

有理数上では2倍写像の逆が $x\mapsto x/2$ なので $r_2=1$ です。$r_1=0$ ですから [階数恒等式](#thm-mors13-rank-identity) と同じ代数計算で

$$
b_0=1,\qquad b_1=1-1=0,\qquad b_2=1-1=0.
$$

有限位数の類があるため、$b_1=0$ は整数ホモロジー群が零という意味ではありません。
<!-- solution-end -->

<a id="ex-mors13-b04"></a>

### MORS13-B04 最小個数と境界

- Level: B

閉多様体の Morse 関数で、すべての指数の臨界点数が対応する Betti 数に等しいとする。整数 Morse 境界が全て零になることを示し、整数特異ホモロジーにねじれが存在する場合にこの等号が成立しない理由を述べよ。

<!-- solution-start -->
**詳細解答**

[Morse–Smale の正則化定理](../MORS12/index.md#thm-mors12-morse-smale-regularization) により計量を選びます。[階数恒等式](#thm-mors13-rank-identity) で $m_k=b_k$ とすると $r_k+r_{k+1}=0$ です。両項は非負整数なので両方が零になります。各境界行列の有理数階数が零なら全成分が零で、整数上でも零写像です。

従って核は鎖群全体、像は零で、各 Morse ホモロジー群は $\mathbb Z^{m_k}$ になります。[比較定理](#thm-mors13-comparison) は整数係数でも成立するため、特異ホモロジー群も自由アーベル群です。もし非零の有限位数の元を持つ次数があれば矛盾します。
<!-- solution-end -->

<a id="ex-mors13-c01"></a>

### MORS13-C01 トーラス上の臨界点数を制約する

- Level: C

トーラスの Morse 関数の指数0の臨界点数を $a$、指数2を $c$ とする。指数1の臨界点数、各境界写像の階数、臨界点総数を $a,c$ で表せ。総数が10であれば可能な $(a,c)$ をすべて列挙せよ（必要条件として）。

<!-- solution-start -->
**詳細解答**

[ATOP22 の胞体境界の係数公式とトーラスの計算](../../ATOP/ATOP22/index.md#thm-atop22-incidence) では $d_1=d_2=0$、胞体数は $(1,2,1)$ なので、トーラスの Betti 数は $(1,2,1)$ です。指数1の個数を $m_1$ とすると [Morse 不等式の等号](#thm-mors13-inequalities) により

$$
a-m_1+c=1-2+1=0.
$$

従って $m_1=a+c$ です。[階数恒等式](#thm-mors13-rank-identity) の次数0と2では

$$
a=1+r_1,\qquad c=1+r_2.
$$

従って $r_1=a-1$、$r_2=c-1$ です。次数1では

$$
2+r_1+r_2=2+(a-1)+(c-1)=a+c=m_1
$$

となり整合します。階数は非負だから $a,c\ge1$ です。総数は

$$
a+m_1+c=2(a+c).
$$

総数10なら $a+c=5$ であり、正整数の組は $(1,4),(2,3),(3,2),(4,1)$ の四つです。各組について $m_1=5$、$r_1+r_2=3$ です。ここで得られた条件は必要条件であり、指定した臨界点数の関数を実際に構成したわけではありません。
<!-- solution-end -->

## 7. まとめ

ハンドルの芯は臨界点の指数に対応する相対生成元を与えます。[不安定多様体の円板コンパクト化](#thm-mors13-unstable-disks)を使うと、下降軌道の符号付き個数を胞体境界の係数として読めます。整数係数の鎖同型から特異ホモロジーとの一致が従い、階数の恒等式から弱・強 Morse 不等式と Euler 標数の等式が従いました。

臨界点数を減らすためには代数的な階数だけでなく、実際の付着球とベルト球の幾何学的交叉を制御する必要があります。次講では Whitney 円板を使う交点の消去と、周囲の次元がその操作に与える制約を調べます。

## 参考文献

- L. Qin, [An application of topological equivalence to Morse theory](https://arxiv.org/abs/1102.2838), Journal of Fixed Point Theory and Applications, 2021（arXiv 版 Theorems 7.8, 8.1, 9.1–9.3）。
- M. Audin and M. Damian, Morse Theory and Floer Homology, Springer, 2014, §4.9.
- J. Milnor, Morse Theory, Princeton University Press, 1963.
