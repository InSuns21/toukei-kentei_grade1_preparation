# DIFF4D10 Donaldson多項式不変量・μ写像・同相と微分同相の区別

## 1. モジュライから数を取り出す

[前講の境界構成](../DIFF4D9/index.md#thm-diff4d9-charge-one-boundary) はASDモジュライの位相から交叉形式への制約を得ました。しかし同じ交叉形式を持つ二つの滑らかな多様体を識別するには、解の空間から別の数を作る必要があります。

以下 $X$ は連結な閉向き付き単連結滑らかな4多様体とします。

第二Chern数 $k>0$ の主 $SU(2)$ 束 $P$ を固定し、その既約接続の空間を $\mathcal A^*$、ゲージ群を $\mathcal G$ とします。

[既約接続と可約接続](../DIFF4D4/index.md#def-diff4d4-stabilizer) により既約接続の安定化群は中心 $\{\pm I\}$ です。

既約接続のゲージ商を $\mathcal B^*=\mathcal A^*/\mathcal G$ と書きます。

これはASD解だけを集めた空間ではありません。

## 2. 多様体と解の空間の両方に依存する束

一点の接続について曲率や特性類を扱うだけでは、その接続がモジュライの中をどう動くかを記録できません。そこで $X$ と接続のゲージ商の直積上に束を作ります。

$P$ の随伴実3次元束を $\operatorname{ad}P$ とします。これは各点のファイバーがLie環 $\mathfrak{su}(2)$ で、枠の変更に共役作用を用いるベクトル束です。

ゲージ変換は接続と随伴束の元に同時に作用します。以下 $gA$ と $gv$ は、同じゲージ作用（第4講の右作用を左作用として書くなら $gA=A^{g^{-1}}$）による像を表します。中心の作用は接続を固定し、随伴束上でも共役が恒等写像になります。

商の底への射影は、$v\in(\operatorname{ad}P)_y$ に対して

$$
[(v,A)]\mapsto(y,[A])
$$

です。[滑らかな基準接続での局所Coulomb切片](../DIFF4D4/index.md#thm-diff4d4-local-slice) とSobolev完備化を用いて、既約接続の商が局所自明なベクトル束になることを外部入力とします（Donaldson–Kronheimer, The Geometry of Four-Manifolds, §5.1）。

<a id="def-diff4d10-universal-adjoint"></a>

<!-- formal-statement-start -->
> **定義（普遍随伴束）**
>
> 閉滑らかな4多様体 $X$ 上の $SU(2)$ 束 $P$ と既約接続のゲージ商 $\mathcal B^*$ に対し、ゲージ群の対角作用で商を取った実3次元ベクトル束
>
$$
\mathbb V=(\operatorname{ad}P\times\mathcal A^*)/\mathcal G
\longrightarrow X\times\mathcal B^*
$$
>
> を普遍随伴束とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d10-universal-adjoint -->
**定義の確認**。

既約接続 $A$ を一つ選び、$x\in X$ を固定します。

$(v,A)$ と $(w,A)$ が同じ商の元を表すには $A$ を固定するゲージ変換で $v$ から $w$ へ移る必要があります。

その変換は中心であり随伴束上では恒等なので $v=w$。

逆に底の点 $(x,[A])$ 上の任意の元は $(w,gA)$ と書け、逆のゲージ変換で $(g^{-1}w,A)$ に移せます。従って $v\mapsto[(v,A)]$ はファイバー上の全単射です。ゲージ変換は随伴束のファイバーで線形なので、この同定は加法と実数倍を保ち、別の代表に変えても $(gv,gA)$ を使えば同じ商の元を表します。

従って $X\times\{[A]\}$ 上への引戻しは $\operatorname{ad}P$ と同型です。

中心が元の複素階数2束に符号を作用させる点とは異なります。
<!-- definition-example-end -->

## 3. μ写像の構成と次数

$c\in H^4(X\times\mathcal B^*;\mathbb Q)$ を、$X$ 上の $i$ 次ホモロジー類に沿って評価し、残りの次数を $\mathcal B^*$ 上のコホモロジー類にします。この操作はスラント積と呼ばれ、$c/\alpha$ と書きます。斜線は数の割り算ではありません。具体的には、整数 $0\le i\le4$ を固定し、$\alpha\in H_i(X;\mathbb Q)$、$z\in H_{4-i}(\mathcal B^*;\mathbb Q)$ とします。$\times$ はホモロジーの直積、$\langle\ ,\ \rangle$ はコホモロジー類のホモロジー類への評価です。このとき

$$
\langle c/\alpha,z\rangle=\langle c,\alpha\times z\rangle.
$$

右辺の直積ホモロジー類は $i+(4-i)=4$ 次であり、$c$ と評価できます。固定した $c,\alpha$ に対して右辺は $z$ の線形汎関数です。次に、それが一意なコホモロジー類を定めることを確かめます。

<a id="ref-diff4d10-rational-evaluation"></a>

### 有理係数での評価の一意性

有理係数の鎖複体では、コホモロジー類とホモロジー類への線形評価が一対一に対応します。

これは[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct)の体係数版であり、次のように直接確かめられます。

$\mathcal B^*$ の有理係数特異鎖複体を考え、$j$ 次の鎖、サイクル、境界の空間をそれぞれ $C_j,Z_j,B_j$ とします。$\partial_j:C_j\to C_{j-1}$ は鎖の境界作用素、$\delta$ は双対の余境界作用素で、$(\delta\psi)(v)=\psi(\partial_j v)$ とします。$C_{-1}=0$ とします。

$Z_j/B_j$ 上の線形汎関数を $Z_j$ に引き戻すと、$B_j$ 上で零になります。

$C_j$ における $Z_j$ の補空間上で零と定めて線形に延長し、その延長を $\varphi$ とします。任意の $(j+1)$ 次の鎖 $w$ に対し $\partial_{j+1}w\in B_j$ なので $(\delta\varphi)(w)=\varphi(\partial_{j+1}w)=0$ です。従って $\varphi$ は $j$ 次コサイクルです。

逆に、評価が零であるコサイクル $\varphi$ は $Z_j=\ker\partial_j$ 上で零です。$B_{j-1}=\operatorname{im}\partial_j$ 上で $\psi(\partial_j v)=\varphi(v)$ と定めます。もし $\partial_j v=\partial_j v'$ なら $v-v'\in Z_j$ なので $\varphi(v)=\varphi(v')$ となり、代表の選び方に依存しない線形汎関数です。

これを $C_{j-1}$ に延長すれば $\varphi=\delta\psi$ となり、コホモロジー類は零です。

したがって全ての $z$ への評価がコホモロジー類を一意に定めます。

普遍随伴束は実階数3の束なので、その第一Pontryagin類 $p_1(\mathbb V)=-c_2(\mathbb V\otimes_{\mathbb R}\mathbb C)$ は4次の整数コホモロジー類です（[随伴束のPontryagin数](../DIFF4D6/index.md#prop-diff4d6-adjoint-p1) の規格化）。有理係数に移してスラント積を取り、係数 $-1/4$ を掛けると次の写像を得ます。

<a id="def-diff4d10-mu-map"></a>

<!-- formal-statement-start -->
> **定義（Donaldsonのμ写像）**
>
> 上記の普遍随伴束 $\mathbb V$ の第一Pontryagin類を $p_1(\mathbb V)$ とする。$0\le i\le4$ に対し、有理係数の線形写像
>
$$
\mu:H_i(X;\mathbb Q)\to H^{4-i}(\mathcal B^*;\mathbb Q),
\qquad
\mu(\alpha)=-\frac14 p_1(\mathbb V)/\alpha
$$
>
> をDonaldsonのμ写像とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diff4d10-mu-map -->
**定義の確認**。$\alpha=[X]$ とし、既約接続の点 $[A]$ を選びます。$z$ をその点の0次ホモロジー類とすると $\alpha\times z$ は $X\times\{[A]\}$ の基本類です。

[普遍随伴束の一点制限](#def-diff4d10-universal-adjoint) によりこの制限は $\operatorname{ad}P$ です。特性類の引戻しに関する自然性から $p_1(\mathbb V)$ の制限は $p_1(\operatorname{ad}P)$ になります。[SU(2)随伴束のPontryagin数](../DIFF4D6/index.md#prop-diff4d6-adjoint-p1) から

$$
\langle\mu([X]),z\rangle
=-\frac14\langle p_1(\operatorname{ad}P),[X]\rangle
=-\frac14(-4k)=k.
$$

従って $i=4$ の像は既約商上の定数 $k$ を表す0次コホモロジー類です。符号と係数 $-1/4$ の規格化が確認できました。
<!-- definition-example-end -->

多項式の構成では主に $i=2,0$ を使います。$h\in H_2(X;\mathbb Q)$ に対して $\mu(h)$ は2次、点の類 $x\in H_0(X;\mathbb Q)$ に対して $\mu(x)$ は4次です。2次の類は幾何学的には余次元2の条件、4次の類は余次元4の条件を表すと考えられます。

<a id="prop-diff4d10-mu-linearity"></a>

<!-- formal-statement-start -->
> **命題（μ写像の線形性）**
>
> 同じ次数 $i$ の $\alpha,\beta\in H_i(X;\mathbb Q)$ および $a,b\in\mathbb Q$ に対し、$\mu(a\alpha+b\beta)=a\mu(\alpha)+b\mu(\beta)$ である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

任意の $z\in H_{4-i}(\mathcal B^*;\mathbb Q)$ に対し、ホモロジーの直積の双線形性を適用します。

$$
(a\alpha+b\beta)\times z
=a(\alpha\times z)+b(\beta\times z).
$$

従って評価の線形性から

$$
\langle\mu(a\alpha+b\beta),z\rangle
=a\langle\mu(\alpha),z\rangle+b\langle\mu(\beta),z\rangle.
$$

任意の $z$ に対して等しく、[有理係数での評価の一意性](#ref-diff4d10-rational-evaluation)からコホモロジー類としても等しいです。
<!-- proof-end -->

## 4. 次数をそろえて不変量を作る

$b_2^+$ を奇数かつ3以上とします。単連結なので $b_1=0$ です。[SU(2) ASD変形問題の仮想次元](../DIFF4D6/index.md#thm-diff4d6-index) より

$$
d=8k-3(1+b_2^+).
$$

$b_2^+$ が奇数なら $1+b_2^+$ は偶数なので $d$ は偶数です。以下 $d\ge0$ の場合を考えます。

$\mathcal M_k$ は第二Chern数 $k$ のASD接続のゲージ商、$\mathcal M_k^*$ はその既約部分です。

包含写像 $j:\mathcal M_k^*\hookrightarrow\mathcal B^*$ によって $j^*\mu(h)$ などの類が得られます。モジュライ上の式ではこの引戻しを省略して $\mu(h)$ と書きます。

[SU(2) ASDモジュライの向き付け](../DIFF4D8/index.md#thm-diff4d8-orientation) のホモロジー向きを一つ固定します。

<a id="prop-diff4d10-degree"></a>

<!-- formal-statement-start -->
> **命題（挿入類の次数整合）**
>
> 仮想次元 $d$ の $SU(2)$ ASDモジュライについて、$r$ 個の2次ホモロジー類と $s$ 個の0次ホモロジー類のμ写像によるカップ積の次数が $d$ に一致する条件は
>
$$
2r+4s=d
$$
>
> である。ここで $r,s$ は非負整数とする。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[Donaldsonのμ写像](#def-diff4d10-mu-map) により2次ホモロジー類の像は $4-2=2$ 次、0次ホモロジー類の像は $4-0=4$ 次です。カップ積の次数は各因子の次数の和なので $2r+4s$ です。正則既約の部分では実次元が $d$ なので、最高次の評価には次数が $d$ に一致する必要があります。これは評価の次数条件であり、不変量が非零であることまでは保証しません。
<!-- proof-end -->

例えば $b_2^+=3,k=2$ では $d=16-12=4$ です。二つの2次ホモロジー類を挿入するか、点の類を一つ挿入するかの二通りが次数条件を満たします。

この次数条件に従ってモジュライを切り取ると、一般位置では0次元の符号付き点の計数になります。積分という記号は、非コンパクトな既約部分への通常積分ではなく、コンパクト化や可約点処理を含むDonaldsonの幾何学的評価を表します。以下の積 $h_1\cdots h_r x^s$ はホモロジー類の対称積を表す形式的な記号で、$X$ の中で次々に交叉を取ることではありません。

<a id="def-diff4d10-polynomial"></a>

<!-- formal-statement-start -->
> **定義（Donaldson多項式不変量）**
>
> $X$ を閉向き付き単連結滑らかな4多様体で $b_2^+$ が奇数かつ3以上とする。ホモロジー向きを選び、$SU(2)$ 束の第二Chern数 $k>0$ と仮想次元 $d\ge0$ を固定する。$2r+4s=d$ のとき
>
$$
D_{X,k}(h_1\cdots h_r x^s)
=\int_{\mathcal M_k}\mu(h_1)\cdots\mu(h_r)\mu(x)^s
$$
>
> をDonaldsonの構成による評価とする。$h_j\in H_2(X;\mathbb Q)$、$x$ は点の0次ホモロジー類である。積分記号は幾何学的代表と適切なコンパクト化・可約点処理を用いる不変量の評価を表す。
<!-- formal-statement-end -->

ここでの積分は非コンパクトな滑らかな部分への無条件の通常積分ではありません。$SU(2)$ の自明行列式の場合には可約点の問題を処理するためにblow-upを利用する構成もあります。構成と点挿入を含む定義は Donaldson–Kronheimer, [The Geometry of Four-Manifolds](https://academic.oup.com/book/52942), 第5・9章、および Kronheimer–Mrowka, [Embedded surfaces and the structure of Donaldson's polynomial invariants](https://people.math.harvard.edu/~kronheim/structhm.pdf), §2 に委ねます。ここでは有理係数の規格化で扱います。

<!-- definition-example-start: def-diff4d10-polynomial -->
**定義の確認**。

$b_2^+=3,k=2$ のとき $d=4$ です。

任意の二つの2次類 $h_1,h_2$ から $\mu(h_1)\smile\mu(h_2)$ を作ると次数は4であり、定義の評価ができる次数です。

点一個の $\mu(x)$ も次数4です。

仮にこの評価が $D(h_1h_2)=a$ と求まったなら $D((2h_1)h_2)=2a$ となります。

ここでの $a$ は任意の実例の計算結果を仮置きした記号であり、特定の多様体での値を主張しているわけではありません。
<!-- definition-example-end -->

<a id="prop-diff4d10-polynomiality"></a>

<!-- formal-statement-start -->
> **命題（対称多重線形性と斉次性）**
>
> [Donaldson多項式不変量](#def-diff4d10-polynomial) の仮定の下で、点の挿入数 $s$ を固定した $D_{X,k}(h_1\cdots h_r x^s)$ は2次ホモロジー類について対称多重線形であり、$q(h)=D_{X,k}(h^r x^s)$ は次数 $r$ の斉次多項式である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

まず $r\ge1$ とします。$r=0$ なら挿入する2次類がなく、$q(h)$ は定数なので次数0の斉次成分です。

第一の2次ホモロジー類を $ah+bh'$（$a,b\in\mathbb Q$）に変え、残りの挿入類を固定します。[μ写像の線形性](#prop-diff4d10-mu-linearity) により最初の因子は $a\mu(h)+b\mu(h')$ です。カップ積と評価の線形性によって

$$
\begin{aligned}
D_{X,k}((ah+bh')h_2\cdots h_r x^s)
&=aD_{X,k}(hh_2\cdots h_r x^s)\\
&\quad+bD_{X,k}(h'h_2\cdots h_r x^s).
\end{aligned}
$$

他の変数でも各因子を同じように独立に展開できるので多重線形です。

二つの2次コホモロジー類を交換すると、カップ積の次数付き可換性による符号は $(-1)^{2\cdot2}=1$ です。隣接する二因子の交換で任意の置換を実現できるので対称です。

$H_2(X;\mathbb Q)$ の基底を $e_1,\ldots,e_N$ とし、$h=\sum_j t_j e_j$ と書きます。多重線形性により

$$
q(h)=\sum_{j_1,\ldots,j_r=1}^N
t_{j_1}\cdots t_{j_r}
D_{X,k}(e_{j_1}\cdots e_{j_r}x^s).
$$

各項は $r$ 個の座標係数の積なので、零多項式を含め次数 $r$ の斉次成分をなします。特に $q(th)=t^r q(h)$ です。
<!-- proof-end -->

## 5. 計量を変えても数が変わらない仕組み

<a id="thm-diff4d10-invariance"></a>

<!-- formal-statement-start -->
> **定理（Donaldson多項式の微分同相不変性）**
>
> 閉向き付き単連結滑らかな4多様体で $b_2^+$ が奇数かつ3以上とし、ホモロジー向きと第二Chern数を固定する。Donaldson多項式不変量は適切な計量・摂動・幾何学的代表の選択に依存せず、ホモロジー向きを保つ向き付き微分同相 $f:X\to Y$ に対し
>
$$
D_{X,k}(h_1\cdots h_r x^s)
=D_{Y,k}(f_*h_1\cdots f_*h_r f_*x^s)
$$
>
> が成り立つ。ホモロジー向きを反転すると値の符号が反転する。
<!-- formal-statement-end -->

外部定理です。Donaldson–Kronheimer 第9章、および Kronheimer, [Four-manifold invariants from higher-rank bundles](https://people.math.harvard.edu/~kronheim/higherrank.pdf), §1(i) の $SU(2)$ の背景を参照してください。後者の冒頭では $b_2^+-b_1$ が奇数、$b_2^+\ge2$ の場合の多項式を述べています。本講では単連結の場合に限定しています。

### 5.1 一パラメータ族

計量 $g_0,g_1$ の間を $g_t=(1-t)g_0+tg_1$ で結べます。各非零接ベクトルに対する二次形式の値は正の数の凸結合なので、全ての $t\in[0,1]$ で計量です。適切な一般位置の族を取ると、モジュライの仮想次元は $d+1$ になります。同じ挿入条件の合計余次元は $d$ ですから、切り取った族の期待次元は1です。

もしこの族が向き付きコンパクトな1多様体で、両端の0次元の切断モジュライ以外に境界を持たなければ、その符号付き境界点の和は0です。各区間成分の二端は反対の符号を持つためです。従って $D(g_1)-D(g_0)=0$ となります。

この議論を正当化するには、[集中層の次元](../DIFF4D8/index.md#prop-diff4d8-stratum-dimension) の正則既約の候補層が一泡につき少なくとも4次元下がることに加え、挿入類の代表が集中点の層とどのように交わるか、可約層、摂動のコンパクト性を解析しなければなりません。単なる余次元4の計算だけで全ての境界を排除することはできません。

### 5.2 なぜ $b_2^+>1$ が重要か

第9講の[可約分解の第二Chern数](../DIFF4D9/index.md#prop-diff4d9-split-charge) により、可約接続では $Q(u,u)=-k<0$ です。第9講の曲率補正で使った [調和2形式の自己双対分解](../DIFF4D1/index.md#prop-diff4d1-harmonic-splitting) により、可約ASD接続が存在する条件は $u$ の実調和代表の自己双対成分 $u^+$ が零になることです。ここで $u^+$ は実コホモロジー上の正部分空間への $Q$ に関する直交射影でもあります。自己双対調和形式の空間の次元は $b_2^+$ なので、可約になる条件は正方向への射影についての $b_2^+$ 個の条件です。

交叉形式の正負の慣性指数を $(p,q)=(b_2^+,b_2^-)$ と書きます。

実コホモロジー空間を $Q$ に関して直交する正部分空間 $V_+$ と負部分空間 $V_-$ の直和に分けます。それぞれの次元は $p,q$ です。Grassmann 多様体とは固定次元の線形部分空間全体を表す多様体です。$V_+$ に近い $p$ 次元部分空間は、$V_+$ への射影が可逆なので、線形写像 $T:V_+\to V_-$ のグラフ

$$
\{v+Tv:v\in V_+\}
$$

と一意に書けます。$V_\pm$ の正規直交基底をそれぞれ $Q,-Q$ で選ぶと、$Q(v+Tv,v+Tv)=\|v\|^2-\|Tv\|^2$ です。従って $T$ の作用素ノルムが1未満なら正定値になります。正定値な部分空間はこの座標で開集合をなし、$T$ を表す $q$ 行 $p$ 列の実行列の成分数から次元は $pq$ です。

固定した $Q(u,u)<0$ の元 $u$ について、任意の実コホモロジー類 $w$ は

$$
w=\frac{Q(w,u)}{Q(u,u)}u+
\left(w-\frac{Q(w,u)}{Q(u,u)}u\right)
$$

と分解でき、括弧の中は $u$ と直交します。負方向を1本取り除いた直交補空間 $u^\perp$ の慣性指数は $(p,q-1)$ です。$u^+=0$ となる正部分空間は $u^\perp$ に含まれるため、同じグラフ座標の次元計算から $p(q-1)$ 次元です。

よって可約条件の余次元は $pq-p(q-1)=p$ です。

計量から自己双対調和形式の張る正定値部分空間を対応させる周期写像については、固定した非零の負ノルムの整数類に対する可約条件が計量の空間でも余次元 $p$ の部分集合になるという解析的結果を引用します（[Kronheimer, Four-manifold invariants from higher-rank bundles, §2(iii), Corollary 5 の証明](https://arxiv.org/abs/math/0407518)、同箇所が参照する Donaldson–Kronheimer §4.3）。整数類は可算個なので、$p>1$ なら一般位置の1パラメータ族はこれらの壁を避けられます。$p=1$ では壁の横断が起こり得るため、無条件の計量独立性は主張できません。なお、低階の可約層の処理を含むコンパクト化と不変量の構成全体は引用した構成定理の範囲です。

### 5.3 微分同相が保存するもの

向き付き微分同相 $f:X\to Y$ に対して、$Y$ の計量と束を引き戻して $X$ に入れます。接続 $A$ の曲率とHodge星の自然性から

$$
F_{f^*A}^{+}
=\frac12\left(f^*F_A+*_{f^*g}f^*F_A\right)
=f^*(F_A^{+})
$$

です。ここで $*$ の添字は使用する計量、上付き $+$ は自己双対部分への射影です。従ってASD条件が対応します。

接続の引戻しが誘導する既約商の写像を $F:\mathcal B_Y^*\to\mathcal B_X^*$ とします。$f$ の逆写像による引戻しが逆になるので、この写像は同型です。普遍随伴束 $\mathbb V_X,\mathbb V_Y$ について、$X\times\mathcal B_Y^*$ 上で

$$
(\mathrm{id}_X\times F)^*\mathbb V_X
\cong(f\times\mathrm{id}_{\mathcal B_Y^*})^*\mathbb V_Y.
$$

$\alpha\in H_i(X;\mathbb Q)$ と $z\in H_{4-i}(\mathcal B_Y^*;\mathbb Q)$ に対して、[Donaldsonのμ写像](#def-diff4d10-mu-map) と特性類の自然性を適用すると

$$
\begin{aligned}
\langle F^*\mu_X(\alpha),z\rangle
&=\langle\mu_X(\alpha),F_*z\rangle\\
&=-\tfrac14\langle p_1(\mathbb V_X),\alpha\times F_*z\rangle\\
&=-\tfrac14\langle p_1(\mathbb V_Y),f_*\alpha\times z\rangle\\
&=\langle\mu_Y(f_*\alpha),z\rangle.
\end{aligned}
$$

第三の等号では上の束の同型と、引戻しと押出しの評価の対応を用いました。[有理係数での評価の一意性](#ref-diff4d10-rational-evaluation) により $F^*\mu_X(\alpha)=\mu_Y(f_*\alpha)$ です。ホモロジー向きも合わせれば評価の符号が一致します。向きを反転したホモロジー向きでは切断された0次元モジュライの符号がすべて逆転します。

## 6. 同相と微分同相を区別する判定

同相は整数交叉形式を保存しますが、ASD方程式は滑らかな構造を使います。したがって二つの多様体について同じ交叉形式が得られても、Donaldson不変量の一致は自動的に従いません。

例えば向き付き同相が存在すると分かっている $X,Y$ で、対応する全ての交叉形式の整数等長写像に対してDonaldson多項式がホモロジー向きの符号も含めて一致しないとします。もし向き付き微分同相が存在すれば、その誘導する写像はこの等長写像の一つで、[Donaldson多項式の微分同相不変性](#thm-diff4d10-invariance) に反します。従って向き付き微分同相は存在しません。ある一つの同相の誘導写像で不一致であっても、別の微分同相による写像を排除したとは限りません。また多項式の一致は微分同相の十分条件ではありません。

具体的な同相非微分同相の多様体についての計算は後続講で扱います。

## 7. 演習と詳細解答

<a id="ex-diff4d10-a1"></a>

### DIFF4D10-A1 μ写像の次数
- Level: A

$i=0,2,4$ に対し、μ写像の像の次数を求めよ。

<!-- solution-start -->
**詳細解答**。[Donaldsonのμ写像](#def-diff4d10-mu-map) は4次のPontryagin類を $i$ 次ホモロジー類に沿って評価するので次数は $4-i$。順に4、2、0次です。
<!-- solution-end -->

<a id="ex-diff4d10-a2"></a>

### DIFF4D10-A2 仮想次元
- Level: A

単連結で $b_2^+=5,k=3$ のときの仮想次元と点挿入なしの多項式の次数を求めよ。

<!-- solution-start -->
**詳細解答**。[SU(2) ASD変形問題の仮想次元](../DIFF4D6/index.md#thm-diff4d6-index) から $d=24-3(1+5)=6$。[挿入類の次数整合](#prop-diff4d10-degree) に $s=0$ を入れると $2r=6$、従って $r=3$ です。
<!-- solution-end -->

<a id="ex-diff4d10-a3"></a>

### DIFF4D10-A3 規格化
- Level: A

第二Chern数 $k=4$ の束上の既約接続一点 $[A]$ における $\mu([X])$ の評価を求めよ。

<!-- solution-start -->
**詳細解答**。[普遍随伴束の一点制限](#def-diff4d10-universal-adjoint) により $X\times\{[A]\}$ への制限は随伴束です。[SU(2)随伴束のPontryagin数](../DIFF4D6/index.md#prop-diff4d6-adjoint-p1) は $-4k=-16$。従って [Donaldsonのμ写像](#def-diff4d10-mu-map) の係数を掛けると $(-1/4)(-16)=4$ です。
<!-- solution-end -->

<a id="ex-diff4d10-a4"></a>

### DIFF4D10-A4 向き
- Level: A

ある0次元切断モジュライが正の点5つ、負の点2つからなる。ホモロジー向きを反転する前後の評価を求めよ。

<!-- solution-start -->
**詳細解答**。符号付き個数は $5-2=3$。[Donaldson多項式の微分同相不変性](#thm-diff4d10-invariance) の向きの規則で全点の符号が逆になるため、反転後は $2-5=-3$ です。
<!-- solution-end -->

<a id="ex-diff4d10-b1"></a>

### DIFF4D10-B1 挿入数の選択
- Level: B

単連結、$b_2^+=3,k=3$ のとき、許される非負整数の $(r,s)$ を全て求めよ。

<!-- solution-start -->
**詳細解答**。[SU(2) ASD変形問題の仮想次元](../DIFF4D6/index.md#thm-diff4d6-index) に $k=3,b_1=0,b_2^+=3$ を代入すると $8\cdot3-3(1+3)=12$。[挿入類の次数整合](#prop-diff4d10-degree) で $2r+4s=12$、両辺を2で割り $r=6-2s$。$s\ge0,r\ge0$ から $0\le s\le3$。従って $(6,0),(4,1),(2,2),(0,3)$ の4通りです。
<!-- solution-end -->

<a id="ex-diff4d10-b2"></a>

### DIFF4D10-B2 多項式の展開
- Level: B

対称双線形のDonaldson評価で $D(e^2)=2,D(ef)=3,D(f^2)=-1$ と仮定する。$q(ae+bf)$ を求めよ。ただしこれらは計算練習用の仮の値である。

<!-- solution-start -->
**詳細解答**。[対称多重線形性と斉次性](#prop-diff4d10-polynomiality) より

$$
q(ae+bf)=a^2D(e^2)+abD(ef)+baD(fe)+b^2D(f^2).
$$

対称性から $D(fe)=3$ なので $q=2a^2+6ab-b^2$。例えば $a=1,b=2$ なら $2+12-4=10$ です。
<!-- solution-end -->

<a id="ex-diff4d10-b3"></a>

### DIFF4D10-B3 一パラメータの境界
- Level: B

向き付きコンパクトな1多様体 $W$ の境界の符号付き個数が $D_1-D_0+2$ と表された。$D_0=5$ のとき $D_1$ はいくらか。追加境界がある場合に不変性が従うか説明せよ。

<!-- solution-start -->
**詳細解答**。各区間成分は両端で反対符号を持ち、円成分は境界がないので境界和は0です。従って $D_1-5+2=0$、$D_1=3$ です。追加境界の寄与が零でなければ $D_1=D_0$ とは限らず、可約層や集中層の処理が必要になります。
<!-- solution-end -->

<a id="ex-diff4d10-c1"></a>

### DIFF4D10-C1 同相と微分同相
- Level: C

$X,Y$ は向き付き同相な閉向き付き単連結滑らかな4多様体で $b_2^+=3$ とする。$k=2$ で点の挿入による評価が $D_{X,2}(x)=1,D_{Y,2}(x)=3$ と仮定する。向き付き微分同相の存在を判定せよ。数値は仮定であり実在例を主張しない。

<!-- solution-start -->
**詳細解答**。[SU(2) ASD変形問題の仮想次元](../DIFF4D6/index.md#thm-diff4d6-index) に $k=2,b_1=0,b_2^+=3$ を代入すると $16-3(1+3)=4$ であり、点の挿入一個の次数4と一致します。[挿入類の次数整合](#prop-diff4d10-degree) の仮定を満たします。連結なので $H_0$ の点の生成元は任意の微分同相で点の生成元に移ります。従って向き付き微分同相があれば、[Donaldson多項式の微分同相不変性](#thm-diff4d10-invariance) からホモロジー向きの一致・反転に応じて $1=3$ または $1=-3$ となります。いずれも偽なので向き付き微分同相は存在しません。同相の存在とは矛盾しません。
<!-- solution-end -->

## 8. 次の問い

ASDモジュライを使う不変量は強力ですが、可約接続や集中層の扱いを必要とします。次講からはSpinᶜ構造に基づくSeiberg–Witten方程式を学び、別のモジュライの構成へ進みます。
