# TOP4D6 境界3多様体・Dehn surgery・homology sphere・Rokhlin不変量

前講の[絡み行列の合同変換](../TOP4D5/index.md#thm-top4d5-slide-congruence)では、ハンドル図を変えても4次元多様体の交叉形式が保たれる仕組みを学びました。今回は4次元多様体そのものではなく、その境界を観察します。例えば標構が $2$ の円と標構が $1$ の円では、境界の中で何周すれば円がホモロジー的に消えるかが違います。

係数は特記しなければ整数とします。$W$ は一個の0ハンドル $D^4$ に有限個の2ハンドルだけを付けたコンパクトな向き付き滑らかな4次元多様体、$Y=\partial W$ は外向き法方向を先に取る誘導向きの境界です。

$H_k$ と $H^k$ はそれぞれ第 $k$ ホモロジー群とコホモロジー群、係数を省略した場合は $\mathbb Z$ です。

成分数を $m$ とし、付着円を $K_i$、整数標構を $n_i$、[絡み行列](../TOP4D4/index.md#def-top4d4-linking-matrix) を $L$ と書きます。終盤では一般の滑らかなスピン4次元多様体も扱います。

## 1. 4次元の貼り付けが境界では手術になる

2ハンドルは $D^2_x\times D^2_y$ です。添字は二つの円板の座標を区別するためのものです。その境界は二つの中実トーラスからなります。

$$
\partial(D^2_x\times D^2_y)
=(S^1_x\times D^2_y)\cup(D^2_x\times S^1_y).
$$

前者は付着領域、後者は付着後に境界へ露出する領域です。共通境界は $S^1_x\times S^1_y$ です。標構付き絡み目の各成分の管状近傍を $N_i$ と書きます。$S^3$ からその内部を除いた外部を

$$
E=S^3\setminus\bigcup_{i=1}^m\operatorname{int}N_i
$$

とすると、$Y$ は $E$ に新しい中実トーラスを貼った空間です。角を丸めてもこの記述は変わりません。

~~~text
旧境界の付着領域       共通境界          新境界に現れる領域
 S^1_x × D^2_y       S^1_x × S^1_y        D^2_x × S^1_y
       ────────────────┬──────────────────
 y の円周が円板を張る   │       x の円周が円板を張る
~~~

[M3T6のDehn手術](../../M3T/M3T6/index.md#def-m3t6-dehn-surgery)では、境界トーラス上でどの円を新しい円板の境界にするかを指定しました。[子午線と経度方向の曲線](../../M3T/M3T2/index.md#def-m3t2-meridian-longitude) のうち、付着円の向きに沿う零標構の経線を $\lambda_i$（Seifert経線）、絡み数 $+1$ の子午線を $\mu_i$ とすると、標構付き絡み目の[零標構と整数標構](../TOP4D4/index.md#def-top4d4-framed-link) の規約を使います。$\mu_i,\lambda_i$ は曲線そのものと境界トーラス上の整数ホモロジー類の両方を表すことにします。標構 $n_i$ の平行円の類は

$$
\lambda_i+n_i\mu_i
$$

を表します。実際、付着写像の $x$ 方向の周回は付着円に沿う一周であり、その間に法円板が $n_i$ 回回転するからです。新しい中実トーラス内では、$y$ を境界円周上の一点に固定した $D^2_x$ がこの円を張ります。したがって $n_i$ の整数手術は $n_i\mu_i+\lambda_i$ を新しい子午線とする Dehn 充填です。

例えば標準的な結び目（unknot）に標構 $3$ を指定すると、経線一周と子午線三周の和が円板の境界になります。外部も中実トーラスなので、[レンズ空間](../../M3T/M3T6/index.md#def-m3t6-lens-space) の構成に一致します（向きと記法は同講の貼付規約によります）。次はこの境界の第1ホモロジー群を4次元側から求めます。

## 2. 絡み行列の余核が境界を測る

整数行列 $L$ は列ベクトルに作用する準同型です。その余核とは、標的の自由アーベル群を像で割った商群 $\mathbb Z^m/L\mathbb Z^m$ です。例えば $L=(3)$ なら像は $3\mathbb Z$ なので、商群では生成元を三回加えると零になります。

4次元側には二種類の円板があります。芯円板 $D^2_x\times\{0\}$ は付着円に沿って旧0ハンドル内の曲面で閉じられます。一方、余芯円板 $\{0\}\times D^2_y$ の境界は新しい境界 $Y$ 内にあります。芯を閉じた曲面を $\Sigma_i$、余芯円板を $C_i$ と書きます。$C_i$ の向きは $\Sigma_i$ との局所交叉が $+1$ になるよう選びます。

<a id="thm-top4d6-boundary-cokernel"></a>

<!-- formal-statement-start -->
> **定理（絡み行列による境界の第1ホモロジー群）**
>
> $W$ を一個の0ハンドルに $m$ 個の整数標構付き2ハンドルだけを付けた向き付き滑らかな4次元多様体、$Y=\partial W$ とする。絡み行列を $L$ とすると、整数係数で

$$
H_1(Y;\mathbb Z)\cong\operatorname{coker} L
=\mathbb Z^m/L\mathbb Z^m,
\qquad
H_2(Y;\mathbb Z)\cong\ker L.
$$

> 第1ホモロジー群の表示における生成元は、各余芯円板の境界の類である。
<!-- formal-statement-end -->

### 証明の見取り図

絶対2次群の基底と相対2次群の基底は違います。両者を交叉で双対に取れば、絶対から相対への写像は交叉行列そのものになります。$(W,Y)$ に対する[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の核・像を読むと、境界の群が得られます。

<!-- proof-start -->
### 証明

[1ハンドルなしの2ハンドル体の基底](../TOP4D4/index.md#thm-top4d4-handle-basis) により $H_1(W)=0$、かつ $H_2(W)=\mathbb Z^m$ の基底は $e_i=[\Sigma_i]$ です。

さらに同定理の証明で切除した対は $m$ 個の $(D^2,S^1)$ の和です。したがって $H_3(W,D^4)=0$ であり、$(W,D^4)$ に対する[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) から $H_3(W)=0$ です。

[Poincaré–Lefschetz双対性](../../ATOP/ATOP37/index.md#thm-atop37-pl-duality) を $W$ と整数係数に適用すると

$$
H_2(W,Y)\cong H^2(W),\qquad
H_3(W,Y)\cong H^1(W).
$$

[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) では $H_1(W)=0$ と $H_0(W)=\mathbb Z$ から、それぞれの Ext 項が零です。従って

$$
H_2(W,Y)\cong\operatorname{Hom}(H_2(W),\mathbb Z),
\qquad H_3(W,Y)=0.
$$

最初の同型は、相対2サイクルとの交叉数を各絶対2サイクルに評価する写像です。具体的に相対基本類を $[W,Y]$、相対2次類を $f=a\frown[W,Y]$（$a\in H^2(W)$）と書くと、絶対2次類 $e$ に対する値は $e\cdot f=\langle a,e\rangle$ です。$\frown$ はcap積、山括弧はコホモロジー類のホモロジー類への評価です。余芯円板の場合、法円板の相対双対類を各横断交点の小円板へ制限すると、その評価は局所交叉符号です。[横断交叉とcup積の一致](../../ATOP/ATOP42/index.md#thm-atop42-geometric-intersection) の証明と同じ局所計算であり、絶対サイクルは境界から離れているので相対サイクルの境界からの寄与はありません。

余芯円板 $C_i$ は境界が $Y$ にあるので相対2サイクルです。$\Sigma_j$ は $j$ 番目のハンドルの芯と0ハンドル内の曲面だけから成ります。$i\ne j$ なら $C_i$ と交わらず、$i=j$ なら二つの円板は原点で横断的に交わります。向きを上で選んだので

$$
e_j\cdot[C_i]=\delta_{ji}.
$$

ここで $\delta_{ji}$ は添字が等しければ1、そうでなければ0です。従って $f_i=[C_i]$（対 $(W,Y)$ における相対ホモロジー類）は上の評価同型で双対基底に対応し、$H_2(W,Y)$ の基底です。

絶対サイクルを相対サイクルとみなす写像を $j:H_2(W)\to H_2(W,Y)$ とします。$j(e_k)=\sum_i a_{ik}f_i$ と置いて、$e_\ell$ との交叉数を取ると

$$
e_\ell\cdot j(e_k)
=\sum_i a_{ik}\delta_{\ell i}=a_{\ell k}.
$$

一方、$j$ は代表サイクルを変えません。[2ハンドル体の交叉行列](../TOP4D4/index.md#thm-top4d4-intersection-matrix) により、左辺は $Q_W(e_\ell,e_k)=L_{\ell k}$ です。よって $a_{\ell k}=L_{\ell k}$、つまり $j$ の行列は $L$ です。

[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の該当部分は

$$
0=H_3(W,Y)\longrightarrow H_2(Y)
\longrightarrow H_2(W)\xrightarrow{j}H_2(W,Y)
\xrightarrow{\partial}H_1(Y)\longrightarrow H_1(W)=0.
$$

完全性より $H_2(Y)\to H_2(W)$ は単射で像は $\ker j$ です。また $\partial$ は全射で核は $\operatorname{im}j$ です。従って求める二つの群はそれぞれ $\ker L$ と $\operatorname{coker}L$ です。接続写像は相対サイクルをその境界へ送るので、$f_i$ の像は $[\partial C_i]$ になります。
<!-- proof-end -->

### 2.1 一成分の計算

一成分の場合は $L=(n)$ です。[絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) から、$n\ne0$ なら

$$
H_1(Y)=\mathbb Z/|n|\mathbb Z,\qquad H_2(Y)=0.
$$

$n=0$ なら零写像なので両群とも $\mathbb Z$ です。標準的な結び目の手術では [レンズ空間の基本群と第1ホモロジー群](../../M3T/M3T6/index.md#thm-m3t6-lens-invariants) の計算とも整合します。任意の結び目でもこのホモロジー計算は成立しますが、境界の基本群まで同じになるとは限りません。

### 2.2 二成分の計算と基底の変更

絡み数 $1$ の二成分に標構 $2,2$ を付けます。[絡み行列](../TOP4D4/index.md#def-top4d4-linking-matrix) の対角には標構、非対角には絡み数が入るので

$$
L=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$

[絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) により、余芯の境界の類を $u=[\partial C_1],v=[\partial C_2]$ とすると、$L$ の各列が余核の関係式を与えます。関係式は

$$
2u+v=0,\qquad u+2v=0.
$$

第1式から $v=-2u$、第2式に代入すると $-3u=0$ です。逆に $\mathbb Z/3$ の元 $1,-2$ を $u,v$ に対応させれば両式を満たすので、$H_1(Y)\cong\mathbb Z/3$ です。行列式 $4-1=3$ は非零なので $H_2(Y)=0$ です。

[絡み行列の合同変換](../TOP4D5/index.md#thm-top4d5-slide-congruence) で $L'=P^{\mathsf T}LP$、$P$ は整数逆行列を持つとします。$P\mathbb Z^m=\mathbb Z^m$ ですから

$$
L'\mathbb Z^m=P^{\mathsf T}L\mathbb Z^m.
$$

従って $[x]\mapsto[P^{\mathsf T}x]$ は $\operatorname{coker}L$ から $\operatorname{coker}L'$ への同型です。逆写像は $(P^{\mathsf T})^{-1}$ から作れます。境界を変えないスライドと整合しています。

## 3. ホモロジー球面は何を意味するか

[HTOP6の整数ホモロジー球面](../../HTOP/HTOP6/index.md#def-htop6-homology-sphere) はCW複体一般の概念でした。ここでは[閉3多様体](../../M3T/M3T1/index.md#def-m3t1-closed-three-manifold) のうち連結で向き付きのものに対象を限定し、その定義で $n=3$ とします。本講で実際に扱う多様体は滑らかで、有限CW構造を持つので、先の定義を適用できます。判定するのは空間の同相型ではなく、整数ホモロジー群の一致です。

<a id="def-top4d6-homology-sphere"></a>

<!-- formal-statement-start -->
> **定義（整数ホモロジー3球面）**
>
> 閉連結向き付き3次元多様体 $Y$ が、全次数の整数係数ホモロジーについて

$$
H_k(Y;\mathbb Z)\cong
\begin{cases}
\mathbb Z & k=0,3,\\
0 & k\ne0,3
\end{cases}
$$

> を満たすとき、整数ホモロジー3球面という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-top4d6-homology-sphere -->
**直接例。** 標準的な結び目に $+1$ 標構を与えた一成分手術を考えます。

**定義の確認**：外部は連結な中実トーラスで、別の中実トーラスをその境界に貼るので境界全体は閉連結向き付き3次元多様体です。[絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) に $L=(1)$ を代入すると $\ker L=\operatorname{coker}L=0$ です。この行列は整数群 $\mathbb Z$ の恒等写像を表すため、核も商も零です。従って $H_1(Y)=H_2(Y)=0$。連結性から $H_0=\mathbb Z$、閉向き付き3次元多様体の [Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) により $H_3\cong H^0=\mathbb Z$ であり、3次元より上の群は零です。以上が定義の全条件です。
<!-- definition-example-end -->

一般の $Y=\partial W$ も連結です。有限個の円の管状近傍を除いた外部は連結であり（任意の二点を結ぶ道を円から避け、管状近傍の内部を通る部分はその境界トーラス上の道に置き換えられる）、中実トーラスを各境界成分に貼っても連結です。

<a id="prop-top4d6-homology-sphere-test"></a>

<!-- formal-statement-start -->
> **命題（境界が整数ホモロジー3球面となる行列条件）**
>
> 一個の0ハンドルに整数標構付き2ハンドルだけを付けた向き付き滑らかな4次元多様体 $W$ の絡み行列を $L$ とする。境界 $\partial W$ が整数ホモロジー3球面であることと $\det L=\pm1$ は同値である。空行列の行列式は1とする。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$Y$ が整数ホモロジー3球面なら $H_1(Y)=0$ です。[絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) から $L:\mathbb Z^m\to\mathbb Z^m$ は全射です。各標準基底の逆像を列に並べれば整数行列 $B$ で $LB=I$ となり、$\det L\det B=1$ から $\det L=\pm1$ です。

逆に $\det L=\pm1$ なら随伴行列を $\det L$ で割った逆行列は整数行列です。従って核も余核も零で、$H_1(Y)=H_2(Y)=0$ です。上で確認した閉性・連結性・誘導向きから $H_0(Y)=H_3(Y)=\mathbb Z$、3次元より上は零です。従って[整数ホモロジー3球面](#def-top4d6-homology-sphere) です。
<!-- proof-end -->

整数ホモロジーが一致しても、基本群は可換化した情報しか第1ホモロジー群に残しません。境界を本当に球面と識別したいなら別の情報が必要です。次の不変量は、境界を埋める4次元多様体の符号数を利用します。

## 4. スピン構造を保ったまま境界を埋める

[スピン構造](../../GBG/GBG29/index.md#def-gbg29-spin-structure) は向き付き直交枠束を二重被覆へ持ち上げる構造でした。存在障害は[第二Stiefel–Whitney類](../../GBG/GBG29/index.md#def-gbg29-w2) $w_2$ です。整数ホモロジー3球面 $Y$ では、[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) に係数 $\mathbb Z/2$ を入れると $H^1(Y;\mathbb Z/2)=H^2(Y;\mathbb Z/2)=0$ です。次数1では $H_0=\mathbb Z$ の Ext 項と $H_1=0$ の Hom 項が、次数2では $H_1=H_2=0$ による両項が零だからです。[スピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction) で存在し、[スピン構造の選択と一次コホモロジー](../../GBG/GBG29/index.md#thm-gbg29-classification) により同型を除き一意です。

境界付き多様体のスピン構造は外向き単位法ベクトルを枠の最初に固定することで境界に誘導されます。境界を指定してそのスピン構造を延長する滑らかなコンパクト4次元多様体をスピン充填と呼びます。境界のない場合のスピン存在障害を境界付きの場合に用いるには、カラー近傍を外側へ延長した境界なし多様体を取ります。これは元の多様体に変形収縮し、接束も元の接束に制限されます。従って自然性とコホモロジー同型から、延長先の第二Stiefel–Whitney類が零であることと元の類が零であることは同値です。延長先のスピン構造を制限すれば十分性が従い、必要性は局所枠の持ち上げから従います。

[閉4多様体の符号数](../TOP4D1/index.md#def-top4d1-signature) の定義を、零固有値を許す場合にも使います。境界付き $W$ の符号数 $\sigma(W)$ は、実係数の絶対2次ホモロジー上の対称交叉形式の正方向数から負方向数を引いたものです。零固有値は数えません。[2ハンドル体の交叉行列](../TOP4D4/index.md#thm-top4d4-intersection-matrix) が使える場合には $L$ の符号数です。

ここで二つの深い外部結果を用います。

- 次元3のスピン境界の存在定理：任意の閉向き付き滑らかなスピン3次元多様体はコンパクトな向き付き滑らかなスピン4次元多様体の境界となり、指定したスピン構造が誘導されます。これは $\Omega_3^{\mathrm{Spin}}=0$ という形で表されます。
- Rokhlinの定理：閉向き付き滑らかなスピン4次元多様体 $X$ の符号数は16の倍数です。単連結性は要求しません。

最初の結果の出典は [Gompf–Stipsicz, 4-Manifolds and Kirby Calculus (1999)](https://doi.org/10.1090/gsm/020), Theorem 5.7.14 です。単連結の場合の Rokhlin の定理は同書 Theorem 1.2.29 にあります。ここで必要な一般の場合は、単連結性を仮定しない [位相スピン4多様体のKSと符号数](../TOP4D3/index.md#thm-top4d3-ks-signature) からも従います。滑らかなら安定接束もスピンであり、Kirby–Siebenmann不変量は零です。従って $\sigma/8$ は偶整数で、$\sigma\in16\mathbb Z$ です。非連結の場合は各連結成分について適用して加えます。これら外部結果そのものの証明ではなく、以下では境界の不変量が得られる論証を行います。

### 4.1 充填の符号数が境界だけで決まる合同式

整数ホモロジー3球面では、[ホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-homology-uct) により $H_2(Y;\mathbb R)=H_1(Y;\mathbb R)=0$ です。整数係数の $H_1,H_2$ は零、$H_0=\mathbb Z$ は自由なのでテンソル項と Tor 項は零です。従って [対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) で $H_2(W;\mathbb R)\to H_2(W,Y;\mathbb R)$ が同型です。[Poincaré–Lefschetz双対性](../../ATOP/ATOP37/index.md#thm-atop37-pl-duality) と体係数での評価同型から、相対群は絶対群の双対ベクトル空間と同型です。これらを合成する写像が交叉形式の評価写像なので、交叉形式は非退化です。

<a id="thm-top4d6-spin-filling-congruence"></a>

<!-- formal-statement-start -->
> **定理（整数ホモロジー3球面のスピン充填の符号数合同式）**
>
> $Y$ を滑らかな整数ホモロジー3球面とする。同じ誘導向きとスピン構造を持つ $Y$ を境界とする任意のコンパクト向き付き滑らかなスピン4次元多様体 $W_0,W_1$ について

$$
\sigma(W_0)\equiv\sigma(W_1)\pmod{16}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

二つの充填の向きが揃っているので片方の向きを反転して貼り合わせます。境界の第1・第2実ホモロジー群が消えていることを使うと、閉多様体の交叉形式が充填二つの直和になります。

<!-- proof-start -->
### 証明

$X=W_0\cup_Y(-W_1)$ とします。境界の[カラー近傍](../../ATOP/ATOP37/index.md#def-atop37-collar)で境界の法方向を逆に対応させると、閉向き付き滑らかな4次元多様体になります。境界に誘導されるスピン構造が同型なので、その同型で持ち上げた枠束をカラー上で貼り合わせられます。詳しくは、カラー上で計量を積計量に揃え、両側の正の枠を共通のカラー座標の正の枠として表します。向き反転側のスピン構造は、向き反転した枠と被覆群を反射による共役で読み替えたものです。境界のスピン枠を法方向で拡張すると、共通部分の遷移関数は同じ $\operatorname{Spin}(3)$ の遷移関数を $\operatorname{Spin}(4)$ に含めたものになります。この一致によって持ち上げた枠束を貼ることができ、$X$ はスピンです。

[Mayer–Vietoris完全列](../../ATOP/ATOP20/index.md#thm-atop20-mayer-vietoris) を両側のカラーで厚くした開集合に実係数で適用します。交わりは $Y$ に変形収縮し、両側はそれぞれ $W_0,W_1$ に変形収縮します。該当部分は

$$
0=H_2(Y;\mathbb R)\longrightarrow
H_2(W_0;\mathbb R)\oplus H_2(W_1;\mathbb R)
\longrightarrow H_2(X;\mathbb R)
\longrightarrow H_1(Y;\mathbb R)=0.
$$

従って中央の写像は同型です。両側の絶対サイクルはカラーを内側に押すことでそれぞれの内部に代表を取れます。別々の側の代表は交わらないので混合交叉は零。同じ側の交叉は元の交叉と一致し、第2側では向きの反転で全交点の符号が逆転します。よって

$$
Q_X\cong Q_{W_0}\oplus(-Q_{W_1}).
$$

符号数は直和で加算し、負号を付けると正負の方向数が入れ替わります。従って

$$
\sigma(X)=\sigma(W_0)-\sigma(W_1).
$$

$X$ は閉・向き付き・滑らか・スピンなので Rokhlin の定理により右辺は $16\mathbb Z$ に属します。必要な合同式が得られます。
<!-- proof-end -->

充填ごとの符号数そのものは変わっても、16で割った余りは変わりません。この余りを境界の向き付き微分同相型に付随する量として取り出します。整数 $s$ の合同類を $[s]\in\mathbb Z/16\mathbb Z$ と書きます。ここでの角括弧はホモロジー類ではなく、16の倍数だけ異なる整数を同一視した類です。

<a id="def-top4d6-rokhlin"></a>

<!-- formal-statement-start -->
> **定義（Rokhlin不変量）**
>
> 滑らかな整数ホモロジー3球面 $Y$ にその一意なスピン構造を入れる。これを境界に誘導するコンパクト向き付き滑らかなスピン4次元多様体 $W$ を一つ選ぶ。本講では

$$
R(Y)=[\sigma(W)]\in\mathbb Z/16\mathbb Z
$$

> を Rokhlin 不変量と呼ぶ。
<!-- formal-statement-end -->

充填の存在は次元3のスピン境界の存在定理で、選択独立性は [符号数合同式](#thm-top4d6-spin-filling-congruence) で保証されます。文献では整数ホモロジー球面に対し $\mu(Y)=\sigma(W)/8\bmod2$ と正規化することもあります（この場合の8による可除性は偶単模形式の符号数の定理によります）。本講の計算は16を法とした $R$ の規約で統一します。 向きを保つ微分同相で境界を同一視すると一意なスピン構造も対応し、同じ充填をその同一視で使えるので値は不変です。

<!-- definition-example-start: def-top4d6-rokhlin -->
**直接例。** $Y=S^3$ は $D^4$ の誘導向きの境界です。

**定義の確認**：$S^3$ は標準的な閉連結向き付き滑らかな3次元多様体で、0次と3次の整数ホモロジーは $\mathbb Z$、その他は零です。従って [整数ホモロジー3球面](#def-top4d6-homology-sphere) です。

コンパクトな $D^4$ の接束には標準座標枠があり $w_2=0$、[スピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction) と上のカラー延長の議論からスピンです。$S^3$ のスピン構造は一意なので、誘導されたものが必要な構造です。

$D^4$ は可縮で第2ホモロジー群は零、交叉形式は零次元です。正負方向とも0個で $\sigma(D^4)=0$。従って $R(S^3)=[0]$ です。
<!-- definition-example-end -->

### 4.2 偶標構ならスピンか

任意の整数手術表示に対して符号数をそのまま不変量にしてはいけません。充填がスピンであることを確認する必要があります。この章の2ハンドル体ならその確認を行列でできます。

<a id="prop-top4d6-even-framing-spin"></a>

<!-- formal-statement-start -->
> **命題（1ハンドルなしの2ハンドル体のスピン判定）**
>
> 一個の0ハンドルと整数標構付き2ハンドルだけからなる向き付き滑らかな4次元多様体 $W$ がスピン構造を持つことと、絡み行列の全対角成分が偶数であることは同値である。
<!-- formal-statement-end -->

### 証明の見取り図

閉多様体について学んだ Wu 公式を境界付き多様体に直接使わず、二重化してから各基底の自己交叉を評価します。

<!-- proof-start -->
### 証明

$D=W\cup_Y(-W)$ を滑らかな二重化とします。$D$ は連結閉向き付き4次元多様体です。$W$ の内部への包含で $TD$ は $TW$ に一致します。カラーを押して $W$ を内部に移す写像は包含とホモトピックなので、第二Stiefel–Whitney類の自然性により $w_2(TD)$ の $W$ への制限は $w_2(TW)$ です。

[2ハンドル体の基底定理](../TOP4D4/index.md#thm-top4d4-handle-basis) の $e_i=[\Sigma_i]$ の係数を $\mathbb Z/2$ に還元し $D$ へ送った類を $z_i$ とします。

$[D]_2$ は $\mathbb Z/2$ 係数の基本類、$\smile$ はcup積です。

[Poincaré双対性](../../ATOP/ATOP36/index.md#thm-atop36-poincare-duality) により $a_i\frown[D]_2=z_i$ となる $a_i\in H^2(D;\mathbb Z/2)$ が存在します。cap 積の評価式と [Wu公式の次数2の形](../TOP4D3/index.md#thm-top4d3-wu-degree-two) により

$$
\begin{gathered}
\langle w_2(TW),e_i\bmod2\rangle
=\langle w_2(TD),z_i\rangle\\
=\langle w_2(TD)\smile a_i,[D]_2\rangle\\
=\langle a_i\smile a_i,[D]_2\rangle\\
=Q_W(e_i,e_i)\bmod2=n_i\bmod2.
\end{gathered}
$$

最後の等式は、$z_i$ が整数類の還元であり、整数の交叉数を2で還元してもcup積・基本類による評価と可換であることによります。[2ハンドル体の交叉行列](../TOP4D4/index.md#thm-top4d4-intersection-matrix) は二重化での整数交叉数を与えるため、その値は $L_{ii}=n_i$ です。

[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) を $W$ に適用すると $H_1(W)=0$ のため

$$
H^2(W;\mathbb Z/2)\cong
\operatorname{Hom}(\mathbb Z^m,\mathbb Z/2).
$$

よって $w_2(TW)$ が零であることと整数基底 $e_i$ の各還元への評価が零であることは同値です。[スピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction) は境界付きの場合にも局所枠の持ち上げにより適用できるので、結論が得られます。
<!-- proof-end -->

例えば標構 $+1$ の一成分手術は境界のホモロジー群を消しますが、この充填はスピンではありません。符号数1を $R(Y)$ として読むことはできません。

### 4.3 E8 型の境界と滑らかさの障害

次の木の各頂点を標構 $-2$ の円、各辺を絡み数 $+1$ の局所的な Hopf 絡みとして実現します。隣接しない成分は絡み数0とします。

~~~text
1 — 2 — 3 — 4 — 5 — 6 — 7
        |
        8
各頂点の標構：-2
各辺の絡み数：+1
~~~

この絡み目は、根から順に新しい小円を親の成分の短い弧の近くの小球内に置き、その弧の周りを一回まわる子午円とすることで作れます。異なる子の小球は互いに素に取ります。新しい小円が張る円板は親の弧を一回だけ横切り、他成分と交わりません。小円の向きは交点が正になるよう選びます。従って [絡み数](../TOP4D4/index.md#def-top4d4-linking-number) の定義から、各追加時に親との絡み数だけが $+1$ になります。この木は閉路を持たないため、これで全辺を実現できます。

この2ハンドル体を $W_E$ とし、その境界を $Y_E$ とします。[E8形式](../TOP4D2/index.md#def-top4d2-e8) の行列を $E$ と書けば $L=-E$ です。[E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) より

$$
\det L=(-1)^8\det E=1,\qquad
\sigma(W_E)=-8.
$$

[境界が整数ホモロジー3球面となる行列条件](#prop-top4d6-homology-sphere-test) により $Y_E$ は整数ホモロジー3球面です。[スピン判定](#prop-top4d6-even-framing-spin) で全対角成分が $-2$ なので $W_E$ はスピンです。従って

$$
R(Y_E)=[-8]=[8]\ne[0].
$$

$R(S^3)=0$ でしたから、$Y_E$ は $S^3$ と向き付き微分同相ではありません。向きを逆転すると符号数の符号は逆転しますが、$[8]=[-8]$ なので向きを忘れても微分同相ではありません。

さらに $Y_E$ を境界に持つ滑らかな整数ホモロジー4球は存在しません。整数ホモロジー4球とは $D^4$ と同じ整数ホモロジーを持つコンパクト向き付き4次元多様体です。もしそのような滑らかな $V$ があれば、

$$
H_1(V;\mathbb Z)=H_2(V;\mathbb Z)=0
$$

なので、[コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) で $H^2(V;\mathbb Z/2)=0$ となり、[スピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction) によりスピンです。また [ホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-homology-uct) により第2実ホモロジー群も零なので符号数は0です。[符号数合同式](#thm-top4d6-spin-filling-congruence) を適用すると、

$$
-8=\sigma(W_E)\equiv\sigma(V)=0\pmod{16}
$$

となるはずですが、これは成り立ちません。滑らかな閉スピン4次元多様体と、境界のあるスピン4次元多様体では許される符号数が異なることが重要です。

## 5. 演習

<a id="ex-top4d6-a1"></a>

### TOP4D6-A1 新しい子午線

- Level: A

標構 $-3$ の一成分2ハンドルを付ける。境界で円板を張る斜率を $\mu,\lambda$ で表せ。どちらの円板因子がこれを張るか。

<!-- solution-start -->
**詳細解答。** 付着写像では $x$ の周回が経線一周、標構 $-3$ が子午線方向の負の三周を与える。第1節と[整数標構の規約](../TOP4D4/index.md#def-top4d4-framed-link) により、新しい子午線は $\lambda-3\mu$ である。新境界 $D^2_x\times S^1_y$ 内で $y$ を固定した $D^2_x$ がこの曲線を張る。余芯の $D^2_y$ とは役割が異なる。
<!-- solution-end -->

<a id="ex-top4d6-a2"></a>

### TOP4D6-A2 退化した行列

- Level: A

二成分の絡み数が1で、両標構が1である。境界の第1・第2ホモロジー群を求めよ。

<!-- solution-start -->
**詳細解答。** [標構付き絡み目の絡み行列](../TOP4D4/index.md#def-top4d4-linking-matrix) から $L$ の全成分は1である。[絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) により余芯の境界の類を $u,v$ と置くと、列の関係はどちらも同じである。

$$
u+v=0.
$$

従って $v=-u$ で、$u$ に他の関係はない。実際、商から整数群への写像は生成元をそれぞれ1と負の1へ送り、その逆は1を $u$ に送る。従って第1ホモロジー群は整数群である。

核を求めるためには、行列を列ベクトルに作用させる。

$$
L\begin{pmatrix}a\\b\end{pmatrix}
=\begin{pmatrix}a+b\\a+b\end{pmatrix}
=\begin{pmatrix}0\\0\end{pmatrix}.
$$

従って $(a,b)=(t,-t)$（$t\in\mathbb Z$）である。[絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) から、結論は

$$
H_1(Y;\mathbb Z)\cong H_2(Y;\mathbb Z)\cong\mathbb Z
$$

となる。
<!-- solution-end -->

<a id="ex-top4d6-a3"></a>

### TOP4D6-A3 一成分の三通り

- Level: A

標準的な結び目に $-1,0,4$ の標構をそれぞれ与えた場合、整数ホモロジー3球面となるものを判定し、$H_1$ を求めよ。

<!-- solution-start -->
**詳細解答。** [絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) で一成分の行列は標構そのもの。$-1$ では像が $\mathbb Z$ 全体なので商は0。$0$ では像0なので商は $\mathbb Z$。$4$ では像 $4\mathbb Z$ なので商は $\mathbb Z/4$。また [行列条件](#prop-top4d6-homology-sphere-test) で行列式の絶対値が1なのは $-1$ だけである。
<!-- solution-end -->

<a id="ex-top4d6-a4"></a>

### TOP4D6-A4 スピンの仮定

- Level: A

一個の0ハンドルに $-1$ 標構の2ハンドル一個を付けた $W$ を考える。境界は整数ホモロジー3球面か。$\sigma(W)=-1$ をそのまま Rokhlin 不変量として使えるか。

<!-- solution-start -->
**詳細解答。** $L=(-1)$ なので [行列条件](#prop-top4d6-homology-sphere-test) から境界は整数ホモロジー3球面。固有値は $-1$ のみで符号数は $0-1=-1$。しかし [2ハンドル体のスピン判定](#prop-top4d6-even-framing-spin) の対角成分が奇数であるため、$w_2(TW)$ は基底に1と評価され零ではない。従って $W$ はスピンでなく、[Rokhlin不変量](#def-top4d6-rokhlin) の定義に使えない。
<!-- solution-end -->

<a id="ex-top4d6-b1"></a>

### TOP4D6-B1 同じ行列式でも群が異なる

- Level: B

二つの絡み行列を比較する。

$$
L_1=\begin{pmatrix}2&0\\0&2\end{pmatrix},
\qquad
L_2=\begin{pmatrix}2&2\\2&4\end{pmatrix}.
$$

両方の $H_1$ を求めよ。さらに $L_3=(4)$ の境界の $H_1$ と比較せよ。

<!-- solution-start -->
**詳細解答。** [絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) で各列を関係式と読む。第1の行列については関係が

$$
2u=0,\qquad 2v=0
$$

なので、第1ホモロジー群は $\mathbb Z/2\oplus\mathbb Z/2$ である。

第2の行列では次の関係がある。

$$
2u+2v=0,\qquad 2u+4v=0.
$$

第2式から第1式を引くと $2v=0$、それを第1式に代入すると $2u=0$ となる。逆にこれら二つの関係から元の両式が従うので、同じ商群である。第3の行列は一成分の関係 $4u=0$ を与え、商群は $\mathbb Z/4$ である。

全行列式は4だが、前二者の全ての元は2倍すると零であり、後者は位数4の元を持つ。従って同型ではない。
<!-- solution-end -->

<a id="ex-top4d6-b2"></a>

### TOP4D6-B2 スライドと境界の関係式

- Level: B

$$
L=\begin{pmatrix}2&1\\1&0\end{pmatrix},
\qquad P=\begin{pmatrix}1&0\\1&1\end{pmatrix}
$$

について $L'=P^{\mathsf T}LP$ を求め、二つの余核を計算せよ。

<!-- solution-start -->
**詳細解答。** [絡み行列の合同変換](../TOP4D5/index.md#thm-top4d5-slide-congruence) に従いまず右から掛ける。

$$
LP=\begin{pmatrix}3&1\\1&0\end{pmatrix}.
$$

次に左から掛けると

$$
L'=\begin{pmatrix}1&1\\0&1\end{pmatrix}
\begin{pmatrix}3&1\\1&0\end{pmatrix}
=\begin{pmatrix}4&1\\1&0\end{pmatrix}.
$$

$L$ の関係式は $2u+v=0,\ u=0$ なので $v=0$。$L'$ の関係式は $4u'+v'=0,\ u'=0$ なので $v'=0$。[絡み行列による境界の第1ホモロジー群](#thm-top4d6-boundary-cokernel) の余核表示に従い、双方の余核は零である。また

$$
P^{-1}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}
$$

であり、$PP^{-1}=P^{-1}P=I_2$ を満たす。従って一般の余核同型の条件も満たす。
<!-- solution-end -->

<a id="ex-top4d6-b3"></a>

### TOP4D6-B3 充填の取り替えと向き

- Level: B

同じ整数ホモロジー3球面 $Y$ を境界とする滑らかな向き付きスピン充填 $W_0,W_1$ があり、$\sigma(W_0)=8$、$\sigma(W_1)=-24$ とする。$X=W_0\cup_Y(-W_1)$ の符号数と $R(Y),R(-Y)$ を求めよ。

<!-- solution-start -->
**詳細解答。** [符号数合同式の証明](#thm-top4d6-spin-filling-congruence) の直和分解では第2側の形式が負になる。よって

$$
\sigma(X)=8-(-24)=32=2\cdot16.
$$

従って両充填は合同式と整合し、[Rokhlin不変量](#def-top4d6-rokhlin) は $R(Y)=[8]=[-24]$ である。$-W_0$ は $-Y$ を境界とするスピン充填で符号数は $-8$。よって $R(-Y)=[-8]=[8]$。向きの反転と合同類の一致は別々に理由付ける必要がある。
<!-- solution-end -->

<a id="ex-top4d6-c1"></a>

### TOP4D6-C1 E8 と双曲形式による境界障害

- Level: C

一個の0ハンドルと2ハンドルのみを持つ向き付き滑らかな4次元多様体 $W$ があり、その絡み行列が

$$
L=(-E_8)\oplus(-E_8)\oplus E_8\oplus H
$$

とする。$E_8$ は [E8形式](../TOP4D2/index.md#def-top4d2-e8) の行列 $E$ と同じもの、$H$ は [双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) の行列である。$\oplus$ はブロック対角行列を作る直和を表す。境界の整数ホモロジー、$W$ のスピン条件、符号数、境界の Rokhlin 不変量を計算せよ。境界を滑らかな整数ホモロジー4球で埋められるか。また $R(Y)=0$ だった場合にそのような充填の存在を結論できるか。

<!-- solution-start -->
**詳細解答。** [E8の偶単模性と符号数](../TOP4D2/index.md#prop-top4d2-e8-properties) により各8次ブロックの行列式は1。符号数は負のブロックが $-8$、正のブロックが $8$。[双曲形式](../TOP4D2/index.md#def-top4d2-hyperbolic) の行列は

$$
H=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

行列式は $-1$ である。固有値の候補を $t$ とすると、$\det(tI-H)=t^2-1$ なので固有値は $+1,-1$ である。全体の階数は $8+8+8+2=26$、行列式は $1\cdot1\cdot1\cdot(-1)=-1$ なので [境界の行列条件](#prop-top4d6-homology-sphere-test) により整数ホモロジー3球面。第0・第3群が $\mathbb Z$、残りは零である。

各 $E_8$ ブロックの対角は $\pm2$、双曲形式の対角は0なので全て偶数。[2ハンドル体のスピン判定](#prop-top4d6-even-framing-spin) から $W$ はスピンである。正方向は $8+1=9$、負方向は $8+8+1=17$ なので

$$
\sigma(W)=9-17=-8,\qquad R(Y)=[8].
$$

もし滑らかな整数ホモロジー4球 $V$ があれば、向きを選んで $\partial V=Y$ とできる。$H_1(V)=H_2(V)=0$ なので [コホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-cohomology-uct) から $H^2(V;\mathbb Z/2)=0$、従って [スピン構造の存在障害](../../GBG/GBG29/index.md#thm-gbg29-obstruction) でスピンである。[ホモロジーの普遍係数定理](../../ATOP/ATOP29/index.md#thm-atop29-homology-uct) から第2実ホモロジーが零で $\sigma(V)=0$。しかし [符号数合同式](#thm-top4d6-spin-filling-congruence) に反するため存在しない。逆に $R(Y)=0$ はこの矛盾が出ないという必要条件であり、4球を構成したわけではないので、それだけからそのような充填が存在するとはいえない。
<!-- solution-end -->

## 6. 次の問い

絡み行列から境界のホモロジーを求め、スピン充填の符号数からさらに境界の滑らかな充填を制約できました。ここで重要なのは、滑らかな構造の仮定です。次講では埋め込みの局所モデルを学び、位相的に標準的な埋め込みと滑らかな埋め込み、そして局所的にさえ標準的でない埋め込みの違いを調べます。
