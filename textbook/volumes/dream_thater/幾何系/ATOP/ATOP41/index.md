# ATOP41 de Rham比較定理

円周上の正規化された角度1形式を積分すると、何周したかが数値になります。[GEO9の円周の計算](../../GEO/GEO9/index.md#thm-geo9-h1-circle) では微分形式の側だけで1次の障害を測りました。一方、[ATOP28の特異コホモロジー](../ATOP28/index.md#def-atop28-cohomology) は連続単体への評価から同じ空間を調べます。この二つの計算が偶然一致したのではなく、積分によって自然に同一視できることを証明します。

直接の前提は [GEO9](../../GEO/GEO9/index.md)、[ATOP28](../ATOP28/index.md)、[ATOP31](../ATOP31/index.md) です。以下、係数は実数、$M$ はHausdorff・第二可算な境界なし滑らかな多様体とします。多様体全体に [向き](../../GEO/GEO8/index.md#def-geo8-oriented-atlas) が選べるという仮定も、コンパクト性も要求しません。積分の向きは定義域の標準単体だけに指定します。負次数の群は零とします。

## 1. 積分するための鎖

[特異単体](../ATOP16/index.md#def-atop16-singular-simplex) は標準単体からの連続写像です。連続な単体には微分形式を引き戻して積分できないことがあります。そこで定義域を含む開近傍への[滑らかな写像](../../GEO/GEO1/index.md#def-geo1-smooth-map) としての延長を持つものだけを選びます。

標準単体 $\Delta^k$ は重心座標 $(t_0,\ldots,t_k)$ が非負で総和が1となる集合です。延長は非負条件を外した超平面 $\sum_{i=0}^k t_i=1$ 内の開集合で考えます。$t_0=1-\sum_{i=1}^k t_i$ を代入すれば、この超平面は $(t_1,\ldots,t_k)$ によって $\mathbb R^k$ と同一視できます。頂点順序はこの座標の標準の向きを定めます。

<a id="def-atop41-smooth-simplex"></a>

<!-- formal-statement-start -->
> **定義（滑らかな特異単体）**
>
> 非負整数 $k$ を取る。標準単体 $\Delta^k$ から $M$ への写像 $\sigma$ が、超平面 $\sum_{i=0}^k t_i=1$ 内の $\Delta^k$ の開近傍に滑らかに延長できるとき、$\sigma$ を滑らかな特異単体という。これらを基底とする実ベクトル空間を $C_k^\infty(M)$ とする。$k\ge1$ で通常の特異境界
>
$$
\partial\sigma=\sum_{i=0}^k(-1)^i\sigma\circ d_i
$$
>
> を用いる。ここで $d_i:\Delta^{k-1}\to\Delta^k$ は第 $i$ 頂点を除く面のアフィン包含（[面写像](../ATOP16/index.md#def-atop16-face-map) の $\delta_i^k$）である。$k=0$ では境界は零とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atop41-smooth-simplex -->
**定義の確認**：円周上の滑らかな特異1単体を具体的に作ります。例えば

$$
\gamma(t)=(\cos 2\pi t,\sin 2\pi t),\qquad 0\le t\le1
$$

は $\cos^2(2\pi t)+\sin^2(2\pi t)=1$ により実数全体で円周に値を持ちます。円周には [球面の標準滑らかな構造](../../GEO/GEO1/index.md#prop-geo1-sphere-smooth) を入れています。北極または南極を除く立体射影の座標はそれぞれ $x/(1-y)$、$x/(1+y)$ です。任意の時刻の像を含む方の座標を選べば、分母が非零の近傍で座標表示は滑らかな三角関数の商となります。従って実数全体への延長は円周への滑らかな写像であり、滑らかな特異単体です。ここでは区間座標 $t=t_1$ を使っています。両端が同じ点なので

$$
\partial\gamma=\gamma(1)-\gamma(0)=0.
$$

この例は定義域が標準1単体で、開近傍への滑らかな延長があり、値がすべて円周にあるという条件を満たします。境界の計算から、さらに1サイクルでもあります。
<!-- definition-example-end -->

面への制限はアフィン写像との合成なので滑らかです。[特異鎖の境界](../ATOP16/index.md#def-atop16-singular-boundary) と同じ面の相殺により $\partial^2=0$ となります。

[特異コチェイン](../ATOP28/index.md#def-atop28-cochain) と同じように、滑らかな鎖への実線形評価をコチェインとし、[特異余境界作用素](../ATOP28/index.md#def-atop28-coboundary) を入れます。

$$
C_\infty^k(M)=\operatorname{Hom}_{\mathbb R}(C_k^\infty(M),\mathbb R),\qquad
\delta c=c\circ\partial.
$$

![円周を反時計回りに一周する単体と角度形式の積分](assets/circle-integral.svg)

[図を拡大](assets/circle-integral.svg)

$\Omega^k(M)$ を [滑らかな $k$ 形式](../../GEO/GEO7/index.md#def-geo7-differential-form) の空間とします。[微分形式の引き戻し](../../GEO/GEO7/index.md#def-geo7-pullback-form) は、定義域の接ベクトルを写像の微分で移してから形式を評価する操作です。円周上の1形式 $\omega=(x\,dy-y\,dx)/(2\pi)$ を一周する単体 $\gamma$ で引き戻します。$x,y$ は円周への座標関数の制限で、$dx,dy$ はその外微分です。[引き戻しと外微分の可換性](../../GEO/GEO7/index.md#thm-geo7-pullback-commutes-d) により

$$
\begin{gathered}
\gamma^*dx=d(x\circ\gamma)
=\frac{d}{dt}\cos(2\pi t)\,dt
=-2\pi\sin(2\pi t)\,dt,\\
\gamma^*dy=d(y\circ\gamma)
=\frac{d}{dt}\sin(2\pi t)\,dt
=2\pi\cos(2\pi t)\,dt.
\end{gathered}
$$

ここで $d/dt$ は区間の変数 $t$ による常微分です。座標関数の値も代入すると

$$
\begin{gathered}
\gamma^*\omega=
\frac{\cos(2\pi t)2\pi\cos(2\pi t)
+\sin(2\pi t)2\pi\sin(2\pi t)}{2\pi}\,dt\\
=(\cos^2(2\pi t)+\sin^2(2\pi t))\,dt=dt.
\end{gathered}
$$

単体上の積分を $\int_\gamma\omega=\int_{\Delta^1}\gamma^*\omega$ と略記すると、$\int_\gamma\omega=1$ です。逆向きに一周する単体 $t\mapsto\gamma(1-t)$ の引き戻しは $d(1-t)=-dt$ なので積分は $-1$ です。こうして各滑らかな単体に実数を割り当て、有限鎖に線形に拡張する写像を定義します。

<a id="def-atop41-integration-map"></a>

<!-- formal-statement-start -->
> **定義（de Rham積分写像）**
>
> 各 $k\ge0$ で $I_M:\Omega^k(M)\to C_\infty^k(M)$ を
>
$$
(I_M\omega)(\sigma)=\int_{\Delta^k}\sigma^*\omega
$$
>
> と定め、鎖に線形に延長する。単体の向きは頂点順序から定まり、0次では点での関数値を取る。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atop41-integration-map -->
**定義の確認**：先ほどの円周の単体と1形式を入力とします。滑らかな単体なので引き戻しが定義でき、次数も1で一致しています。先ほどの計算から

$$
(I_{S^1}\omega)(\gamma)=\int_0^1dt=1.
$$

例えば鎖 $2\gamma$ への値は線形延長により2です。一般の有限鎖 $c=\sum_i a_i\sigma_i$ でも

$$
(I_M\omega)(c)=\sum_i a_i\int_{\Delta^k}\sigma_i^*\omega
$$

と定まり、基底表示の一意性と積分の線形性により鎖にも形式にも線形です。

0次での評価も確認しましょう。円周上の関数 $f(x,y)=x$ と点単体 $\sigma=(1,0)$ では $(I_{S^1}f)(\sigma)=1$ です。
<!-- definition-example-end -->

引き戻しは単体内部の値から決まり、境界でも連続に延長されるので延長の選択に依存しません。単体の境界面は角を持ちますが、標準単体におけるStokesの公式は座標での反復積分を使って証明できます。

具体的に標準単体

$$
\Delta^m=\{(t_1,\ldots,t_m):t_i\ge0,\ \sum_i t_i\le1\}
$$

上の $(m-1)$ 形式を（$m\ge1$、$a_j$ は滑らかな係数関数、帽子 $\widehat{dt_j}$ はその因子を除くことを表す）

$$
\eta=\sum_j(-1)^{j-1}a_j\,dt_1\wedge\cdots\widehat{dt_j}\cdots\wedge dt_m
$$

と書けば、外微分は

$$
d\eta=\left(\sum_j\partial_j a_j\right)dt_1\wedge\cdots\wedge dt_m
$$

となります。ここで $\partial_j a_j=\partial a_j/\partial t_j$ は他の座標を固定した偏微分です。[外微分の座標表示](../../GEO/GEO7/index.md#def-geo7-exterior-derivative) では $da_j$ の $dt_j$ 成分だけが残り、$dt_j$ を第 $j$ 位置へ動かす符号が係数の $(-1)^{j-1}$ と相殺します。

各 $j$ について残りの座標を $\widehat t_j$、その標準単体領域を $E_j=\{\widehat t_j\ge0:\sum_{i\ne j}t_i\le1\}$ と書きます。単体の境界は有限個の超平面の一部でありJordan内容が零なので、[Jordan可測集合上のRiemann積分](../../../基礎科目/RA/RA7/index.md#def-ra7-domain-integral) の三角形の計算と同じく、外を零とした矩形上の積分を断面ごとに計算できます。具体的には、単体の境界に触れる格子片の体積の和が分割幅とともに零に近づき、残りは連続関数のRiemann和になるためです。各断面では係数関数が滑らかなので [微積分学の基本定理II](../../../基礎科目/RA/RA4/index.md#thm-ra4-ftc2) を適用すると

$$
\begin{gathered}
\int_{\Delta^m}\partial_j a_j\,dt_1\cdots dt_m\\
=\int_{E_j}
\left(a_j\big|_{t_j=1-\sum_{i\ne j}t_i}
-a_j\big|_{t_j=0}\right)\,d\widehat t_j.
\end{gathered}
$$

$d\widehat t_j$ は残りの座標の通常の積分測度です。下面 $t_j=0$ は第 $j$ 面（$j\ge1$）で、引き戻しでは $dt_j=0$ となるため $\eta$ の第 $j$ 項だけが残ります。面の係数 $(-1)^j$ と合わせると $(-1)^j(-1)^{j-1}=-1$ で下端の負号と一致します。

上面 $\sum_i t_i=1$ は第0面です。頂点順序に従い $(t_2,\ldots,t_m)$ を座標とすれば $dt_1=-\sum_{i=2}^m dt_i$ です。第1項はそのまま残り、第 $j$ 項（$j\ge2$）では $dt_1$ から $-dt_j$ だけが残ります。それを正しい位置に移す符号は $(-1)^{j-2}$ なので係数は

$$
(-1)^{j-1}(-1)(-1)^{j-2}=1.
$$

従って上面での引き戻しは $(\sum_j a_j)\,dt_2\wedge\cdots\wedge dt_m$ です。上端の各積分に使った残りの座標からこの座標への変換は、和が1という関係で一つの座標を消すアフィン変換で、Jacobi行列式の絶対値は1です（置換する座標の係数が $-1$、他の座標はそのまま）。従って上端の和は第0面の正の積分になります。$m=1$ の面積分は端点の値と読みます。

以上を足すと、頂点順序に対応する符号付きの面積分が得られます。

$$
\int_{\Delta^m}d\eta
=\sum_{i=0}^m(-1)^i\int_{\Delta^{m-1}}d_i^*\eta.
$$

<a id="thm-atop41-stokes-chain"></a>

<!-- formal-statement-start -->
> **定理（積分写像の余境界との可換性）**
>
> 境界なし滑らかな多様体 $M$ 上の任意の滑らかな $k$ 形式 $\omega$ に対して
>
$$
\delta I_M\omega=I_M(d\omega)
$$
>
> が成立する。境界なし滑らかな多様体間の滑らかな写像 $f:M\to N$ と $N$ 上の形式 $\omega$ に対しても
>
$$
I_M(f^*\omega)=f^*(I_N\omega)
$$
>
> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

面ごとの積分の符号は境界の符号と一致します。従って外微分した形式の積分と、元の形式の境界上での積分が一致します。

<!-- proof-start -->
### 証明

滑らかな $(k+1)$ 単体 $\sigma$ で評価し、上の単体版Stokesと [引き戻しと外微分の可換性](../../GEO/GEO7/index.md#thm-geo7-pullback-commutes-d) を使うと

$$
\begin{gathered}
(\delta I_M\omega)(\sigma)
=\sum_{i=0}^{k+1}(-1)^i\int_{\Delta^k}(\sigma\circ d_i)^*\omega\\
=\int_{\partial\Delta^{k+1}}\sigma^*\omega
=\int_{\Delta^{k+1}}d(\sigma^*\omega)
=\int_{\Delta^{k+1}}\sigma^*(d\omega).
\end{gathered}
$$

全ての基底単体で一致するためコチェインとして等しい。滑らかな $f$ については左辺の $f^*$ は形式の引き戻し、右辺の $f^*$ は [コチェインの引き戻し](../ATOP28/index.md#thm-atop28-pullback) と同じく $(f^*c)(\sigma)=c(f\circ\sigma)$ である。従って

$$
\begin{gathered}
(I_M(f^*\omega))(\sigma)=\int_{\Delta^k}\sigma^*f^*\omega\\
=\int_{\Delta^k}(f\circ\sigma)^*\omega
=(f^*I_N\omega)(\sigma).
\end{gathered}
$$
<!-- proof-end -->

従って閉形式はコサイクルに、完全形式はコバウンダリになります。ここから [de Rham コホモロジー](../../GEO/GEO9/index.md#def-geo9-de-rham-cohomology) から滑らかな鎖のコホモロジーへの写像 $I_*$ が得られます。

## 2. 小さい鎖と二つの開集合

滑らかな単体だけに制限しても位相的な情報が失われないことを示します。包含 $j:C_*^\infty(M)\to C_*(M;\mathbb R)$ の双対を $r=j^*$ とします。最終的には $r_*$ と $I_*$ の両方が同型になることを証明します。添字の $*$ はここではコホモロジーに誘導された写像を表し、$j^*$ のような上付きの $*$ は引き戻しを表します。

まず開被覆に対し、各単体が被覆のどれか一つに収まる鎖を小さい鎖と呼びます。[小さい鎖のホモロジー同型](../ATOP19/index.md#thm-atop19-small-chain-isomorphism) の証明は、滑らかな鎖でも成立します。実際、重心細分の各項は元の単体とアフィン単体写像との合成です。細分と恒等の鎖ホモトピーも標準単体内のアフィン錐を後合成して作るため滑らかさを保存します。コンパクトな単体の逆像被覆に対する細分回数の議論も連続性だけを使います。

具体的に [特異鎖の細分作用素](../ATOP19/index.md#def-atop19-singular-subdivision) を $S$、[細分と恒等の鎖ホモトピー](../ATOP19/index.md#thm-atop19-subdivision-homotopy) の符号を $\partial T+T\partial=1-S$ と取ります（既習の恒等式が $S-1$ の向きなら作用素を $-1$ 倍します）。有限鎖 $c$ を十分細分すれば $S^Nc$ は小さい鎖になり、

$$
c-S^Nc=\partial T_Nc+T_N\partial c,\qquad
T_N=\sum_{l=0}^{N-1}TS^l.
$$

サイクルなら右辺は境界なので全射。小さいサイクル $z=\partial c$ が全体で境界なら、十分大きい $N$ で $z=\partial(S^Nc+T_Nz)$ です。$T_N$ は元の単体の像から出ないので括弧内は小さい鎖です。これで単射も得られます。

実数係数では鎖複体のコホモロジーはホモロジーの線形双対です。[体係数の評価同型](../ATOP28/index.md#thm-atop28-field-duality) の証明は鎖群の基底の種類に依存しません。サイクル上の線形汎関数を鎖群へ延長でき、境界上で消えるという条件がコサイクル条件に対応します。このため通常・滑らかな鎖とも、小さい鎖への制限はコホモロジー同型です。

<a id="lem-atop41-two-open"></a>

<!-- formal-statement-start -->
> **補題（二開集合での比較の貼り合わせ）**
>
> $W=U\cup V$ を滑らかな多様体の二開集合による被覆とする。$U,V,U\cap V$ で $r_*$ が全次数同型なら $W$ でも同型である。$I_*$ についても同じ主張が成立する。
<!-- formal-statement-end -->

![二開集合の重なりと積分写像を含む比較図式](assets/comparison.svg)

下段の $C^*_{\rm small}(W)$ は二開集合の小さい滑らかな鎖の双対です。左から制限、差の制限を取り、縦の積分写像はその操作と可換します。[図を拡大](assets/comparison.svg)

### 証明の見取り図

重なりでの差を1の分割によって持ち上げ、短完全列を作ります。コチェインの側は小さい鎖に制限してから比較することで、同じ完全列の形になります。

<!-- proof-start -->
### 証明

通常または滑らかな小さい鎖を $C_*^{\rm small}(W)$ とする。基底単体ごとの所属により

$$
0\to C_*(U\cap V)\xrightarrow{(1,-1)}
C_*(U)\oplus C_*(V)\xrightarrow{+}C_*^{\rm small}(W)\to0
$$

は各次数で完全である。線形双対を取ると矢印が逆になり、左から制限、差の制限となる短完全列を得る。差の制限は全射である（重なりの基底への評価を一方の鎖群へ零で延長できる）。

形式については

$$
0\to\Omega^*(W)\to\Omega^*(U)\oplus\Omega^*(V)
\xrightarrow{\mathrm{res}_U-\mathrm{res}_V}\Omega^*(U\cap V)\to0
$$

である。最初の核条件は局所形式の一致による貼り合わせ。最後の全射は [滑らかな1の分割](../../GEO/GEO4/index.md#thm-geo4-partition-of-unity) を用いる。

$$
\rho_U+\rho_V=1,\qquad
\operatorname{supp}\rho_U\subset U,\quad
\operatorname{supp}\rho_V\subset V.
$$

重なり上の形式 $\eta$ に対し、$U$ 上で $\rho_V\eta$、$V$ 上で $-\rho_U\eta$ を重なりの外へ零で延長する。

例えば $x\in U\setminus V$ では $x$ は $\operatorname{supp}\rho_V$ の外にあり、ある近傍で $\rho_V=0$ なので零延長は滑らかである。$V$ 側も同じ理由で滑らかであり、重なり上での差は

$$
(\rho_V+\rho_U)\eta=\eta
$$

となる。

いずれも余境界と可換な短完全列なので、[コホモロジー長完全列](../ATOP28/index.md#thm-atop28-relative-exact) と同じ持上げ・余境界の構成を適用する。積分・制限はそれぞれの短完全列を可換に結び、接続準同型も可換になる。例えば右端のコサイクルを中央へ持ち上げ、余境界を取り左端へ戻す操作は、比較写像で移しても同じ類になる。

長完全列の部分

$$
H^{k-1}(U)\oplus H^{k-1}(V)\to H^{k-1}(U\cap V)
\to H^k(W)\to H^k(U)\oplus H^k(V)\to H^k(U\cap V)
$$

で中央以外の縦写像が同型なら中央も同型となる。単射を確認するには、像が零の中央元を右側へ送ると零なので左隣から持ち上げる。その持上げの比較像は下段でさらに左から来る。左端の全射で引き戻して差し引けば、左隣の単射から持上げが零となる。全射では下段中央元の右への像を上段の右隣へ引き戻し、右端の単射でその次の像が零と確認する。完全性で上段中央へ持ち上げ、下段で残る差を左隣から持ち上げ、左隣の全射で補正する。小さい鎖の同型を介して $W$ の通常のコホモロジーへ戻れば主張が得られる。
<!-- proof-end -->

**具体例（円周の二つの弧）**：円周からそれぞれ異なる一点を除いた開集合を $U,V$ とします。各々は開区間と微分同相ですが、重なりは二つの開区間に分かれます。形式側では [微分形式の Poincaré の補題](../../GEO/GEO9/index.md#thm-geo9-poincare-lemma) により各区間の正次数が零で、0次の群は定数関数 $\mathbb R$ です。重なりの0次の群は $\mathbb R^2$ なので、長完全列の該当部分は

$$
0\to H_{\rm dR}^0(S^1)\to\mathbb R^2
\xrightarrow{(a,b)\mapsto(a-b,a-b)}\mathbb R^2
\to H_{\rm dR}^1(S^1)\to0.
$$

差の写像の核は対角直線、像も対角直線です。従って $H_{\rm dR}^0(S^1)\cong\mathbb R$、$H_{\rm dR}^1(S^1)\cong\mathbb R^2/\{(c,c):c\in\mathbb R\}\cong\mathbb R$。最後の同型は $(x,y)\mapsto x-y$ です。小さい鎖の双対でも同じ差の写像になり、0次の比較は定数関数を定数評価へ送るので恒等です。局所的には零だった1次の群が、重なりの二成分から生まれることが分かります。

## 3. 無限個の開集合にも貼り合わせる

コンパクトな空間だけを扱うなら有限被覆が便利ですが、一般の多様体は可算個の座標近傍を必要とします。増大する開集合列での比較を保証します。コチェインの制限は全射ですが、形式の制限は全射とは限らないことに注意してください。形式をそのまま延長すると境界近くで発散することもあります。

<a id="lem-atop41-increasing"></a>

<!-- formal-statement-start -->
> **補題（増大開集合列での比較）**
>
> 滑らかな多様体の開集合の増大列 $W_i$ を取り、
>
$$
W_i\subset W_{i+1},\qquad W=\bigcup_{i\ge1}W_i
$$
>
> とする。各 $W_i$ で制限から誘導される $r_*$ が全次数同型なら、$W$ でも同型である。
> 積分から誘導される $I_*$ についても同じ主張が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

増大列での整合条件を隣接項の差が零という形に書き直します。形式の場合も局所有限な1の分割で差写像を全射にできることが核心です。

<!-- proof-start -->
### 証明

$F^*$ を形式、通常コチェイン、滑らかなコチェインのいずれかとする。差写像 $D(a)_i=a_i-a_{i+1}|_{W_i}$ を用いて

$$
0\to F^*(W)\to\prod_i F^*(W_i)
\xrightarrow{D}\prod_i F^*(W_i)\to0
$$

が完全であることを示す。核は整合する列である。形式は局所的に貼り合わせられ、コチェインでは各単体のコンパクトな像が増大列のある一項に含まれるため、整合する評価が全体の評価を一意に定める。

コチェインの制限は基底への値を零で延長すれば全射。従って $a_1=0$ として $a_{i+1}|_{W_i}=a_i-b_i$ を順に解けば $D(a)=b$ となる。

形式では [滑らかな1の分割](../../GEO/GEO4/index.md#thm-geo4-partition-of-unity) を被覆 $(W_j)$ に適用する。局所有限な分割を対応する $W_j$ ごとにまとめて $\rho_j$ とする。

$$
\operatorname{supp}\rho_j\subset W_j,\qquad\sum_j\rho_j=1.
$$

局所有限性により支持の和集合は閉じる。任意の列 $b_i\in\Omega^k(W_i)$ を取る。各 $j$ に対して $u_i^{(j)}$ を $W_i\cap W_j$ 上に

$$
u_i^{(j)}=
\begin{cases}
\sum_{l=i}^{j-1} b_l|_{W_i},&i<j,\\
0,&i=j,\\
-\sum_{l=j}^{i-1} b_l|_{W_j},&i>j
\end{cases}
$$

と定める。定義域は増大性から正しい。隣接差を取ると、$i<j$ では和の先頭の $b_i$ だけが残る（次の添字が $j$ のとき次項は零）。

$i=j$ では差は $0-(-b_j)=b_j$ である。$i>j$ では負の和の末尾に追加された $-b_i$ を差し引くので $b_i$ が残る。いずれも $W_i\cap W_j$ 上の等式である。

$\rho_j u_i^{(j)}$ を $W_i$ へ零延長して

$$
a_i=\sum_j\rho_j u_i^{(j)}
$$

と置く。支持条件と局所有限性により滑らかであり、

$$
a_i-a_{i+1}|_{W_i}=\sum_j\rho_j b_i=b_i
$$

となる。これで全射が示された。$D$ 自身は制限の差なので余境界と可換である（全射の持上げが余境界と可換である必要はない）。

直積複体のコホモロジーは各コホモロジーの直積である。核は成分ごとの核、像も各成分で原像を選べるため成分ごとの像である。従って長完全列を比較すると $W$ の項の左右にある直積の項が全て同型となり、[二開集合での比較の貼り合わせ](#lem-atop41-two-open) の完全列の論証により $W$ でも同型である。
<!-- proof-end -->

## 4. 局所計算から大域同型へ

<a id="thm-atop41-de-rham"></a>

<!-- formal-statement-start -->
> **定理（de Rham比較定理）**
>
> $M$ をHausdorff・第二可算な境界なし滑らかな多様体とする。全次数 $k\ge0$ において
>
$$
H_{\mathrm{dR}}^k(M)\xrightarrow{I_*}
H^k(C_\infty^*(M))\xleftarrow{r_*}H^k(M;\mathbb R)
$$
>
> はともに同型である。従って $\mathcal D_M=r_*^{-1}I_*$ は滑らかな写像に関して自然な同型である。
<!-- formal-statement-end -->

### 証明の見取り図

まず凸開集合で両側の正次数を零と計算し、有限和、可算和の順に広げます。異なる座標近傍の共通部分は凸とは限りませんが、任意のEuclid開集合で比較を済ませてから座標近傍を貼り合わせます。

<!-- proof-start -->
### 証明

空集合では全群が零。非空凸開集合 $B\subset\mathbb R^n$ では点 $b\in B$ を選び、

$$
H(x,t)=(1-t)x+tb
$$

で収縮する。通常鎖には [特異コホモロジーのホモトピー不変性](../ATOP28/index.md#thm-atop28-homotopy) を使う。

滑らかな鎖でも、プリズムをアフィン単体に分割し $H(\sigma(x),t)$ を後合成する [プリズム恒等式](../ATOP17/index.md#thm-atop17-prism-identity) がそのまま使える。各単体がコンパクトであり、滑らかな延長の値が $B$ に留まるよう近傍を縮められるためである。両鎖のコホモロジーは点と同じで、正次数は零、0次は定数値 $\mathbb R$。

形式側も [微分形式の Poincaré の補題](../../GEO/GEO9/index.md#thm-geo9-poincare-lemma) と連結性から同じ群になる。$r_*$ は定数評価を保ち、$I_*$ は定数関数を点で評価するので0次でも恒等である。

次に凸開集合の有限和を考える。有限個の凸開集合の共通部分は空または凸である。$m$ 個の和に対し帰納法を使い、$U$ を最初の $m-1$ 個の和、$V$ を最後の集合とすれば $U\cap V$ は $m-1$ 個以下の凸開集合の和である。帰納仮定と [二開集合での比較の貼り合わせ](#lem-atop41-two-open) で両写像は同型となる。

任意のEuclid開集合は、有理座標の中心・有理半径を持ちその内部に収まる開球の可算和である。最初の $i$ 個の和を $W_i$ とし、[増大開集合列での比較](#lem-atop41-increasing) を適用すれば任意のEuclid開集合で同型が得られる。

最後に $M$ は第二可算性により座標近傍の可算被覆を持つ。実際、可算基底の各元でどれかの座標近傍に含まれるものに対し、一つずつその座標近傍を選べば全体を覆う。有限個の座標近傍の和に対して再び帰納する。$V$ を最後の座標近傍とすると $U\cap V$ は $V$ の開部分集合であるためEuclid開集合と微分同相である。既にその場合の同型を示したので、二開集合の補題で帰納できる。可算被覆の有限部分和に [増大開集合列での比較](#lem-atop41-increasing) を適用して全体へ至る。

積分の自然性は [積分写像の余境界との可換性](#thm-atop41-stokes-chain) で確認済みであり、$r$ は包含と滑らかな写像による単体の後合成が可換なので自然である。逆同型を取っても可換図式は保たれる。
<!-- proof-end -->

閉形式が完全かどうかは、全ての滑らかなサイクルに対する積分が零かどうかで判定できます。必要性はStokes、十分性は比較定理と [体係数の評価同型](../ATOP28/index.md#thm-atop28-field-duality) によります。整数係数でのねじれは実数値の積分では検出できません。

## 5. wedge積とcup積

積分写像はコチェインの段階では一般に積を保存しません。例えば境界なし多様体 $\mathbb R$ 上で $f(t)=t$、$\eta=dt$ とし、標準1単体 $\sigma:[0,1]\to\mathbb R,\ \sigma(t)=t$ で評価すると

$$
I(f\eta)(\sigma)=\int_0^1 t\,dt=\frac12
$$

ですが、[cup積の前面・後面評価](../ATOP31/index.md#def-atop31-cup) では

$$
(If\smile I\eta)(\sigma)=f(0)\int_0^1dt=0.
$$

ここでは $df=dt\ne0$ で $f$ が閉0形式でないため、コホモロジーでの反例にはなりません。滑らかな単体の面への制限は滑らかさを保つので、[cup積のLeibniz則](../ATOP31/index.md#thm-atop31-leibniz) と [コホモロジーへの降下](../ATOP31/index.md#thm-atop31-descend) の面の計算は滑らかなコチェインにも適用できます。

<a id="thm-atop41-ring"></a>

<!-- formal-statement-start -->
> **定理（de Rham比較の積との整合性）**
>
> $M$ をHausdorff・第二可算な境界なし滑らかな多様体とし、$\mathcal D_M$ をde Rham比較同型とする。任意の閉形式 $\alpha\in\Omega^p(M)$、$\beta\in\Omega^q(M)$ について
>
$$
\mathcal D_M([\alpha\wedge\beta])
=\mathcal D_M([\alpha])\smile\mathcal D_M([\beta])
$$
>
> が成立する。従って $\mathcal D_M$ は次数付き実代数の同型である。
<!-- formal-statement-end -->

### 証明の見取り図

積多様体で積分の積とshuffleによる積単体の積分を比較します。Alexander–Whitney写像でcup積に戻し、最後に対角写像で元の多様体のwedge積を取り出します。

<!-- proof-start -->
### 証明

まず境界なし滑らかな多様体 $X,Y$ の射影を

$$
p_X:X\times Y\to X,\qquad p_Y:X\times Y\to Y
$$

とする。$X$ 上の閉 $p$ 形式 $\alpha$ と $Y$ 上の閉 $q$ 形式 $\beta$ を取る。[外微分のLeibniz則](../../GEO/GEO7/index.md#thm-geo7-graded-leibniz) により

$$
\eta=p_X^*\alpha\wedge p_Y^*\beta
$$

は閉じている。

[shuffle写像](../ATOP30/index.md#def-atop30-shuffle) $S$ は積単体を頂点順序の符号付きで三角形分割する。滑らかな $a$ 次単体 $\sigma$、$b$ 次単体 $\tau$（$a+b=p+q$）に対して

$$
(I\eta)(S(\sigma\otimes\tau))=
\int_{\Delta^a\times\Delta^b}
p_1^*\sigma^*\alpha\wedge p_2^*\tau^*\beta.
$$

ここで $p_1,p_2$ は標準単体の積の各因子への射影である。左辺は分割した各単体上の積分の和であり、符号は積の向きと一致させるために入る。各shuffle単体はアフィン写像と $\sigma\times\tau$ の合成なので滑らかである。$a<p$ なら第一因子への引き戻しが零、$a>p$ なら $b<q$ で第二因子が零。$a=p,b=q$ なら第一座標群の微分を先に並べる積の向きで、反復積分から

$$
(I\eta)(S(\sigma\otimes\tau))
=\left(\int_{\Delta^p}\sigma^*\alpha\right)
 \left(\int_{\Delta^q}\tau^*\beta\right).
$$

従って $S^*I\eta=I\alpha\boxtimes I\beta$。ここで右辺は二重次数 $(p,q)$ の評価の積、他の成分では零である。

[Alexander–Whitney写像](../ATOP30/index.md#def-atop30-aw) を $A$ とする。[Eilenberg–Zilber定理](../ATOP30/index.md#thm-atop30-eilenberg-zilber) の $SA-1=\partial H+H\partial$ の証明は、模型の凸単体積内で次数を上げる鎖ホモトピー $H$ を構成する。滑らかな鎖にも適用できる理由を確認する。模型の生成元 $u:\Delta^n\to\Delta^n\times\Delta^n$ は対角のアフィン単体である。$H_0=0$ とし、低次数でアフィン単体の有限和を使ったと仮定すると

$$
z=(SA-1)u-H_{n-1}\partial u
$$

の各項もアフィン単体である。帰納仮定と [積鎖写像の境界との可換性](../ATOP30/index.md#thm-atop30-product-chain-maps) から

$$
\partial z=(SA-1)\partial u-(SA-1)\partial u
+H_{n-2}\partial^2u=0.
$$

$n=1$ では最後の項を零と読む。$n>0$ で模型内の一点を先頭頂点に加えた錐 $hz$ は $\partial(hz)=z$ を満たす。一般の連続単体の錐は頂点で滑らかとは限らないが、ここで錐を取る単体はアフィンなので、錐自体も頂点のアフィン補間となる。従って滑らかである。実際の滑らかな単体 $(\sigma,\tau)$ へは $\sigma\times\tau$ を後合成するので、各項は滑らかな延長を持つ。これで帰納的に滑らかな鎖上の $H$ が得られる。

[積分写像の余境界との可換性](#thm-atop41-stokes-chain) により $d\eta=0$ から $\delta I\eta=0$ である。この閉コチェイン $I\eta$ に対して

$$
A^*S^*I\eta-I\eta
=I\eta\circ\partial H+I\eta\circ H\partial
=\delta(I\eta\circ H).
$$

従って $[I\eta]=[A^*(I\alpha\boxtimes I\beta)]$。$A$ の次数 $(p,q)$ 成分は積空間の単体の第一射影の前 $p$ 面と第二射影の後 $q$ 面であり、これは [cup積の定義](../ATOP31/index.md#def-atop31-cup) による $(p_X^* I\alpha)\smile(p_Y^* I\beta)$ の評価そのものである。

$X=Y=M$ として対角写像 $\Delta:M\to M\times M,\ \Delta(x)=(x,x)$ で引き戻すと、$p_X\Delta=p_Y\Delta=1_M$ なので $\Delta^*\eta=\alpha\wedge\beta$。積分の自然性と [cup積の自然性](../ATOP31/index.md#thm-atop31-naturality) から滑らかなコホモロジー上で $[I(\alpha\wedge\beta)]=[I\alpha]\smile[I\beta]$。通常の鎖からの制限 $r$ も面制限と可換なのでcup積を保存する。$r_*$ が同型であることから結論が従う。単位元は定数関数1と定数0コチェイン1の対応である。
<!-- proof-end -->

[有限型コホモロジーのKünneth公式](../ATOP30/index.md#thm-atop30-kunneth-cohomology) の有限生成性はこの証明には必要ないので、ここでは有限次元性も不要です。鎖の外積とコチェインの評価だけを使いました。

## 6. 演習

<a id="ex-atop41-a1"></a>

### ATOP41-A1 円周の周期
- Level: A

$\gamma_m(t)=(\cos 2\pi mt,\sin 2\pi mt)$、$m\in\mathbb Z$ とし、$\omega=(x\,dy-y\,dx)/(2\pi)$ の積分を求めよ。$m<0$ も含めよ。

<!-- solution-start -->
$\gamma_m$ は全実数へ延長でき、端点が一致するので滑らかな1サイクルである。第1節と同じ引き戻しの計算で、$t$ を微分変数として

$$
\begin{gathered}
\gamma_m^*dx=-2\pi m\sin(2\pi mt)\,dt,\\
\gamma_m^*dy=2\pi m\cos(2\pi mt)\,dt,\\
\gamma_m^*\omega=m(\cos^2(2\pi mt)+\sin^2(2\pi mt))\,dt=m\,dt.
\end{gathered}
$$

従って [積分写像](#def-atop41-integration-map) の値は $\int_0^1m\,dt=m$。負の $m$ では向きが反転し、$m=0$ では定値単体なので零になる。
<!-- solution-end -->

<a id="ex-atop41-a2"></a>

### ATOP41-A2 完全形式の評価
- Level: A

$\mathbb R^2$ の $f(x,y)=xy$ と道 $\sigma(t)=(t,t^2)$（$0\le t\le1$）に対して $I(df)(\sigma)$ と $(\delta If)(\sigma)$ を直接求めよ。

<!-- solution-start -->
外微分は $df=y\,dx+x\,dy$ である。[微分形式の引き戻し](../../GEO/GEO7/index.md#def-geo7-pullback-form) により、$x=t,y=t^2$ という座標関数を代入して $dx$ は $dt$ に、$dy$ は $2t\,dt$ に引き戻される。従って

$$
\begin{gathered}
\sigma^*(df)=t^2\,dt+t(2t\,dt)=3t^2\,dt,\\
I(df)(\sigma)=\int_0^1 3t^2\,dt=[t^3]_0^1=1.
\end{gathered}
$$

一方 $\partial\sigma=(1,1)-(0,0)$ なので $(\delta If)(\sigma)=f(1,1)-f(0,0)=1$。これは [積分写像の余境界との可換性](#thm-atop41-stokes-chain) の0次の具体例である。
<!-- solution-end -->

<a id="ex-atop41-a3"></a>

### ATOP41-A3 局所比較
- Level: A

開球 $B(0,1)\subset\mathbb R^3$ の全次数のde Rhamコホモロジーと実数係数特異コホモロジーを求め、0次の比較写像も求めよ。

<!-- solution-start -->
球は原点について星型なので [微分形式の Poincaré の補題](../../GEO/GEO9/index.md#thm-geo9-poincare-lemma) により正次数は零。$df=0$ の関数は直線に沿って導関数が零なので定数となり0次は $\mathbb R$。$H(x,t)=(1-t)x$ は球内に留まる収縮であり、[特異コホモロジーのホモトピー不変性](../ATOP28/index.md#thm-atop28-homotopy) で点と同じ群になる。点単体に定数 $c$ を評価すると $c$ なので比較は0次で恒等。
<!-- solution-end -->

<a id="ex-atop41-a4"></a>

### ATOP41-A4 コチェインの積は一致するか
- Level: A

区間の単体 $\sigma(t)=t$ を $\mathbb R$ に写し、$f(t)=t^2$、$\eta=dt$ とする。$I(f\eta)(\sigma)$ と $(If\smile I\eta)(\sigma)$ を求めよ。

<!-- solution-start -->
左辺は $\int_0^1t^2dt=1/3$。右辺は [cup積の定義](../ATOP31/index.md#def-atop31-cup) で前0面の $f(0)=0$ と後1面の積分 $1$ の積なので零。$df=2t\,dt\ne0$ だから $[f]$ はde Rhamコホモロジー類を定めない。積の整合性定理とは矛盾しない。
<!-- solution-end -->

<a id="ex-atop41-b1"></a>

### ATOP41-B1 重なりの形式を持ち上げる
- Level: B

二開集合 $U,V$ を覆いとし、支持条件を満たす1の分割 $\rho_U,\rho_V$ が与えられている。重なりの1形式 $\eta$ が閉じているとき、差の制限への持上げとその外微分を求め、接続準同型の代表を説明せよ。

<!-- solution-start -->
[二開集合での比較の貼り合わせ](#lem-atop41-two-open) で次の形式を零延長する。

$$
\alpha_U=\rho_V\eta,\qquad \alpha_V=-\rho_U\eta.
$$

差は $(\rho_U+\rho_V)\eta=\eta$。$d\eta=0$ だから

$$
d\alpha_U=d\rho_V\wedge\eta,\qquad
d\alpha_V=-d\rho_U\wedge\eta.
$$

$d\rho_U+d\rho_V=0$ により重なりで一致する。従ってこれらは $W=U\cup V$ の2形式 $\theta$ に貼り合わされる。

$d\theta=0$ は各開集合で [外微分の二乗の消滅](../../GEO/GEO7/index.md#thm-geo7-d-square-zero) から従い、[コホモロジー長完全列の接続準同型](../ATOP28/index.md#thm-atop28-relative-exact) と同じ持上げ・外微分の構成により接続像は $[\theta]$ である。
<!-- solution-end -->

<a id="ex-atop41-b2"></a>

### ATOP41-B2 非コンパクト空間の例
- Level: B

$W_i=(-i,i)$ の増大和で $\mathbb R$ を覆う。各 $W_i$ 上の滑らかな関数 $b_i(t)=it$ に対して差写像 $D(a)=b$ を満たす列を具体的に作り、比較定理の増大列の議論で $\mathbb R$ のコホモロジーを確認せよ。

<!-- solution-start -->
$a_1=0$ として、次の多項式を取る。

$$
a_i(t)=-\frac{i(i-1)}2t.
$$

すると

$$
a_i-a_{i+1}=\frac{-i(i-1)+i(i+1)}2t=it=b_i.
$$

各 $W_i$ で正次数の両コホモロジーは零、0次は $\mathbb R$ で比較は恒等。直積の0次の差写像の核は $c_i=c_{i+1}$ を満たす定数列、すなわち $\mathbb R$。

差写像は $c_{i+1}=c_i-d_i$ と再帰すれば任意の列 $(d_i)$ を実現できるため余核は零。[増大開集合列での比較](#lem-atop41-increasing) の長完全列で0次は $\mathbb R$、1次は余核の零、2次以上も零となる。
<!-- solution-end -->

<a id="ex-atop41-b3"></a>

### ATOP41-B3 トーラスの積
- Level: B

$T=S^1\times S^1$、各因子の正規化角度形式を $\omega$ とし $\alpha=p_1^*\omega,\ \beta=p_2^*\omega$ とする。二つの1サイクル $\gamma(t)$（A1の $m=1$）の外積で $\alpha\wedge\beta$ を評価し、$\alpha\wedge\beta$ が完全でないことを示せ。

<!-- solution-start -->
第一因子の変数を $t$、第二因子の変数を $s$ とする。[A1](#ex-atop41-a1) の計算からそれぞれの引き戻しは $dt,ds$ である。従って

$$
(\gamma\times\gamma)^*(\alpha\wedge\beta)=dt\wedge ds.
$$

積の向きに合わせて二つの三角形に分割する [shuffle写像](../ATOP30/index.md#def-atop30-shuffle) で $z=S(\gamma\otimes\gamma)$ を取る。[テンソル積鎖複体の境界](../ATOP30/index.md#def-atop30-tensor-complex) と鎖写像性により

$$
\partial z=S(\partial\gamma\otimes\gamma-\gamma\otimes\partial\gamma)=0.
$$

二つのshuffle単体の模型は頂点を順に

$$
\begin{gathered}
(0,0),(1,0),(1,1),\\
(0,0),(0,1),(1,1)
\end{gathered}
$$

と取る。それぞれのアフィン写像は標準2単体の座標 $(u,v)$ に対して

$$
(t,s)=(u+v,v),\qquad (t,s)=(v,u+v).
$$

引き戻した2形式は順に $du\wedge dv$ と $-du\wedge dv$。shuffle係数は順に $+1,-1$ なので

$$
\int_z\alpha\wedge\beta=\frac12-(-\frac12)=1.
$$

ここで標準2単体の面積は $\int_0^1(1-u)\,du=1/2$ である。完全なら [積分写像の余境界との可換性](#thm-atop41-stokes-chain) から任意のサイクルへの評価が零になるので矛盾。さらに [de Rham比較の積との整合性](#thm-atop41-ring) によれば対応するcup積も非零である。
<!-- solution-end -->

<a id="ex-atop41-b4"></a>

### ATOP41-B4 周期による完全性の判定
- Level: B

$M$ 上の閉 $k$ 形式 $\alpha$ の全滑らかな $k$ サイクルへの積分が零であるとする。$\alpha$ が完全であることを、評価同型と比較写像を用いて示せ。

<!-- solution-start -->
$I\alpha$ は [積分写像の余境界との可換性](#thm-atop41-stokes-chain) によりコサイクル。サイクルへの評価が零なので $C_k^\infty$ の $\ker\partial$ 上で消える。

$k>0$ では境界上の汎関数を

$$
\ell(\partial c)=I\alpha(c)
$$

で定める。もし $\partial c=\partial c'$ なら $c-c'$ はサイクルなので、

$$
I\alpha(c)-I\alpha(c')=I\alpha(c-c')=0.
$$

従ってこれは $\operatorname{im}\partial$ 上の線形写像である。これを $C_{k-1}^\infty$ へ線形に延長して $\tilde\ell$ とすれば

$$
(\delta\tilde\ell)(c)=\tilde\ell(\partial c)=I\alpha(c).
$$

$k=0$ なら全ての点鎖がサイクルなので $I\alpha=0$。いずれも $[I\alpha]=0$ となる。

[de Rham比較定理](#thm-atop41-de-rham) の $I_*$ は単射だから $[\alpha]=0$、すなわち完全である。
<!-- solution-end -->

<a id="ex-atop41-c1"></a>

### ATOP41-C1 穴あき平面の周期と写像の次数
- Level: C

$M=\mathbb R^2\setminus\{0\}$、$\eta=(x\,dy-y\,dx)/(2\pi(x^2+y^2))$ とする。$\eta$ が閉じていること、円周の一周に対する周期、任意の閉1形式 $\alpha$ が $\alpha=c\eta+df$ と書けることを示せ。さらに複素数表示の滑らかな写像 $g_m(z)=z^m$（整数 $m$）による1次コホモロジーの作用を求めよ。

<!-- solution-start -->
$r^2=x^2+y^2>0$ と置く。$\eta=Pdx+Qdy$ の $P=-y/(2\pi r^2)$、$Q=x/(2\pi r^2)$ は穴あき平面全体で滑らかである。[外微分の座標表示](../../GEO/GEO7/index.md#def-geo7-exterior-derivative) によれば

$$
d\eta=(\partial_x Q-\partial_y P)\,dx\wedge dy.
$$

ここで $\partial_x$ は $y$ を固定して $x$ で微分し、$\partial_y$ は $x$ を固定して $y$ で微分する。商の微分を使うと

$$
\begin{gathered}
\partial_x Q=\frac{r^2-2x^2}{2\pi r^4},\\
\partial_y P=\frac{-r^2+2y^2}{2\pi r^4},\\
\partial_x Q-\partial_y P
=\frac{2r^2-2x^2-2y^2}{2\pi r^4}=0.
\end{gathered}
$$

従って $\eta$ は閉じている。単位円周 $\gamma$ では $r^2=1$ なので [A1](#ex-atop41-a1) から周期は1。

ホモトピーを

$$
H(z,t)=\left((1-t)+\frac{t}{|z|}\right)z
$$

と取る。$0\le t\le1$ で係数は正だから $H(z,t)\ne0$ であり、$|z|>0$ なので滑らかである。端点での値は

$$
H(z,0)=z,\qquad H(z,1)=z/|z|.
$$

円周上では $|z|=1$ なので全時刻で $H(z,t)=z$。従って円周への滑らかな変形レトラクトである。

[GEO9の滑らかなホモトピー不変性](../../GEO/GEO9/index.md#thm-geo9-homotopy-invariance) と [円周の1次de Rhamコホモロジー](../../GEO/GEO9/index.md#thm-geo9-h1-circle) により $H_{\rm dR}^1(M)$ は1次元。

$\eta$ の周期は1だから $[\eta]$ が基底。$c=\int_\gamma\alpha$ と置くと

$$
\int_\gamma(\alpha-c\eta)=c-c\cdot1=0.
$$

この1次元空間では周期が基底の係数を与えるため、$[\alpha-c\eta]=0$。定義により滑らかな関数 $f$ が存在して

$$
\alpha=c\eta+df
$$

となる。

$g_m(z)=z^m$ は負の指数でも $z\ne0$ なので滑らかであり、値も非零である。$g_m\circ\gamma=\gamma_m$ なので引き戻しの合成と [A1](#ex-atop41-a1) から

$$
\int_\gamma g_m^*\eta
=\int_{\Delta^1}(g_m\circ\gamma)^*\eta
=\int_{\gamma_m}\eta=m.
$$

また引き戻しと外微分の可換性により $g_m^*\eta$ も閉形式である。従って $[g_m^*\eta]=m[\eta]$。 [de Rham比較定理](#thm-atop41-de-rham) の自然性で特異コホモロジーの作用も $m$ 倍になる。
<!-- solution-end -->

## 7. 次に進むための確認

- 滑らかな特異単体の境界とStokesから積分写像がコチェイン写像になることを説明できる。
- 二開集合と増大開集合列の完全列を区別し、非コンパクトな多様体にも局所比較を貼り合わせられる。
- コチェインの積とコホモロジーの積の違いを説明し、周期を用いて閉形式の類を判定できる。

次講では双対性と積を組み合わせ、交叉形式を調べます。
