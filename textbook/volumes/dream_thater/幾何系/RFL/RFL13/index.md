# RFL13 延長条件と有限時間特異点・point picking

## 1. 曲率が抑えられていれば何が続くか

[非正規化 Ricci フロー](../RFL1/index.md#def-rfl1-ricci-flow) $g(t)$ を連結な閉（コンパクトかつ境界のない）$n$ 次元多様体 $M$（$n\ge2$）上で考えます。時間区間は $[0,T)$、$0<T<\infty$ とします。各時刻の曲率テンソルを $\mathrm{Rm}$、その計量ノルムを $q(x,t)=|\mathrm{Rm}(x,t)|_{g(t)}$ とし、

$$
Q(t)=\max_{x\in M}q(x,t)
$$

と置きます。最大値はコンパクト性により存在し、$Q$ は連続です。実際、任意のコンパクト時間区間では $q$ が一様連続なので、二時刻の最大値の差は $\max_x|q(x,t)-q(x,s)|$ 以下です。

前講の [Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) は、曲率の上界から正時刻以降の全階数の共変微分を抑えます。今回は計量自体を時刻 $T$ で復元し、その計量からもう一度フローを始められることを示します。単に計量成分が収束するだけでは、短時間存在に必要な滑らかな正定値計量は得られません。

<a id="thm-rfl13-extension"></a>

<!-- formal-statement-start -->
> **定理（閉多様体上のRicciフローの延長条件）**
>
> 閉多様体 $M$ 上の滑らかな非正規化 Ricci フロー $g(t)$ が有限区間 $[0,T)$ に存在するとする。
> ある定数 $K>0$ について、全点・全時刻で

$$
|\mathrm{Rm}|_{g(t)}\le K
$$

> と仮定する。すると滑らかな正定値計量 $g_T$ が存在する。
> $g(t)$ は $t\uparrow T$ で $g_T$ に全階数の空間微分とともに一様収束する。
> さらにある $\delta>0$ が存在し、フローは $[0,T+\delta)$ へ滑らかに延長できる。
<!-- formal-statement-end -->

### 証明の見取り図

曲率を縮約すれば Ricci 曲率も有界なので、長さが有限時間内に0や無限大になることを防げます。次に時間に依存しない接続を固定し、接続の差の微分を帰納的に制御します。これで Shi 評価の「時刻ごとに異なる接続」という障害を取り除きます。

<!-- proof-start -->
### 証明

$t_0=T/2$ とし、$b=g(t_0)$、$D=\nabla^b$ と置きます。各時刻の正規直交基底では $\mathrm{Ric}_{ij}=\sum_a\mathrm{Rm}_{aiaj}$（符号は既習の曲率規約）なので [Cauchy–Schwarz の不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)から $|\mathrm{Ric}|^2\le n|\mathrm{Rm}|^2$ です。従って固定した非零接ベクトル $v$ について

$$
-2\sqrt n K\le
\frac{d}{dt}\log g(t)(v,v)
\le2\sqrt n K.
$$

$t_0$ から積分して $c=2\sqrt n K$ とすると

$$
e^{-c(t-t_0)}b\le g(t)\le e^{c(t-t_0)}b.
$$

よって $g$ と $b$ のノルムは各固定階数のテンソル上で一様に同値です。$\partial_tg=-2\mathrm{Ric}$ も $b$ ノルムで一様有界なので、任意の $t_0\le s<t<T$ について

$$
\sup_M|g(t)-g(s)|_b\le C(t-s).
$$

成分ごとの一様 Cauchy 性から連続な極限計量が存在し、先ほどの下界が極限でも成立するため正定値です。

次に [Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) を任意の $t_0\le t<T$ に適用します。閉多様体の計量は完備で、区間 $[0,t]$ の曲率上界は同じ $K$ です。各整数 $j\ge1$ で

$$
|\nabla^j\mathrm{Rm}|_{g(t)}
\le C_{n,j}K(1/t_0+K)^{j/2}.
$$

$A=\nabla^{g(t)}-D$ と置きます。接続は個別にはテンソルではありませんが、差では Leibniz 則の関数微分項が消えるため $A(X,Y)=\nabla_XY-D_XY$ は $(1,2)$ 型テンソルです。$A(t_0)=0$ です。[Ricci フローにおける変分公式](../RFL2/index.md#cor-rfl2-flow-variations) から

$$
\partial_t A^k_{ij}
=-g^{ka}(\nabla_i\mathrm{Ric}_{ja}
+\nabla_j\mathrm{Ric}_{ia}-\nabla_a\mathrm{Ric}_{ij}).
$$

右辺を $B=\partial_t A$ と書きます。$\nabla g^{-1}=0$、Ricci が曲率の縮約であることから $\nabla^j B$ は $\nabla^{j+1}\mathrm{Rm}$ の縮約であり、全ての $j\ge0$ で $b$ ノルムの一様上界を持ちます。

固定接続への変換を明示します。任意のテンソル $S$ に対し $DS=\nabla S+A*S$ と略記します。例えば共変2テンソルでは

$$
(D_i S)_{jk}=(\nabla_i S)_{jk}
+A^a_{ij}S_{ak}+A^a_{ik}S_{ja}.
$$

反変添字では差の符号が逆になります。以下の $*$ は添字の置換・縮約の有限線形結合を表し、固定された階数でノルムは積の定数倍以下です。

まず $B$ の一様上界を時間積分して $A$ の上界を得ます。整数 $m\ge1$ とし、$D^i A$ が $0\le i<m$ で一様有界と仮定します。$D^m B$ は $\nabla^j B$ と $D^i A$（$j\le m,\ i\le m-1$）の有限個の積の和です。これを確かめるには $DB=\nabla B+A*B$ から出発し、各積に $D$ を作用させます。$\nabla^j B$ を微分したときは

$$
D(\nabla^j B)=\nabla^{j+1}B+A*\nabla^j B
$$

となり、$D^i A$ を微分したときだけ $i$ が一つ増えます。$m$ 回微分した式では $A$ の最初の出現に少なくとも1回の微分を費やすので $i\le m-1$ です。従って帰納仮定と Shi 評価で $D^m B$ は有界です。

$D$ は時間に依存しないので $\partial_t D^m A=D^m B$。初期値 $D^m A(t_0)=0$ から時間積分すれば $D^m A$ の上界を得ます。帰納法で全階数が有界になります。

$\nabla g=0$ から $Dg=A*g$ です。積の微分と先ほどの $A$ の評価で、$D^m g$ も全階数で有界となります。また $\nabla^j\mathrm{Ric}$ は $\nabla^j\mathrm{Rm}$ の縮約なので、上の接続変換を $\mathrm{Ric}$ に適用すれば $D^m\mathrm{Ric}$ も一様有界です。

$$
D^m g(t)-D^m g(s)
=-2\int_s^t D^m\mathrm{Ric}(u)\,du.
$$

従って左辺の一様ノルムは $C_m(t-s)$ 以下です。有限個の相対コンパクトな座標近傍を取ると、固定接続 $D$ による微分と通常の座標微分との差は $b$ の固定された滑らかな接続係数と低階の微分の積です。全階数の座標微分が一様収束します。座標直線上で微分を積分した恒等式に一様極限を通すと、極限関数の微分は微分の極限になります。これを各階数で繰り返すと $g_T$ は滑らかで、$g(t)\to g_T$ は全階数の収束です。

[閉多様体上のRicciフローの短時間存在](../RFL6/index.md#thm-rfl6-existence) に初期計量 $g_T$ を入れ、$T$ から先の解を作ります。継ぎ目では $\partial_tg=-2\mathrm{Ric}(g)$ の右辺が計量・逆計量・二階までの空間微分の滑らかな式なので、両側の時間微分とその全空間微分が一致します。この式を時間微分すると、時間微分の各因子は同じ方程式と積・連鎖律で空間微分へ置き換えられます。帰納的に全ての時間微分と混合微分が一致し、継いだ解は滑らかです。
<!-- proof-end -->

固定接続を使わず、$\nabla g=0$ だけから「全空間微分が0だから収束する」と推論するのは誤りです。$\nabla$ 自体が時刻によって変わるためです。上の帰納法はこの問題を解消しています。

## 2. 有限時間で終わるならどれほど曲率が大きくなるか

解が $T$ より先へ滑らかな解として延ばせないとき、$T$ を有限最大存在時刻として扱います。例えば丸い球面では半径が0へ縮みます。そこで曲率の発散を定量化します。

<a id="cor-rfl13-blowup-rate"></a>

<!-- formal-statement-start -->
> **系（有限最大存在時刻での曲率下界）**
>
> 閉多様体 $M$ 上の滑らかな Ricci フロー $g(t)$ が有限最大存在時刻 $T$ を持つとする。
> 曲率ノルムの空間最大値を $Q(t)$ とする。
> 次元だけに依存する $c_n>0$ が存在して全ての $0\le t<T$ で

$$
Q(t)\ge\frac{c_n}{T-t}
$$

> が成立する。従って $Q(t)\to\infty$ である。
<!-- formal-statement-end -->

### 証明の見取り図

[延長条件](#thm-rfl13-extension) の対偶は一様上界がないことを示します。しかし、それだけでは全時刻での発散は言えません。曲率の成長速度を最大値原理で抑え、いま小さすぎる曲率なら $T$ を越えるまで発散できないことを使います。

<!-- proof-start -->
### 証明

$u=q^2$ とします。[曲率と一次導関数の発展不等式](../RFL11/index.md#prop-rfl11-norm-evolution) より

$$
(\partial_t-\Delta)u\le C_nu^{3/2}.
$$

任意の時刻 $a<T$ を固定し、$\epsilon>0$ に対し $y(a)=Q(a)+\epsilon$、$y'=(C_n+\epsilon)y^2/2$ を満たす正の関数 $y$ を取ります。

$$
y(t)=\frac{Q(a)+\epsilon}
{1-(C_n+\epsilon)(Q(a)+\epsilon)(t-a)/2}.
$$

分母が正である区間で $(y^2)'=(C_n+\epsilon)y^3$ です。初期には $u-y^2<0$。もし最初に0となる点があれば、閉多様体での最大点において $\partial_t(u-y^2)\ge0$、$\Delta(u-y^2)\le0$ ですが、そこで

$$
(\partial_t-\Delta)(u-y^2)
\le C_n y^3-(C_n+\epsilon)y^3<0
$$

となり矛盾します。従って $Q(t)\le y(t)$ です。

もし $C_n Q(a)(T-a)/2<1$ なら、十分小さい $\epsilon>0$ でも分母は $[a,T]$ で正の下界を持ちます。$[0,a]$ の曲率もコンパクト性で有界なので全区間で一様有界となり、[延長条件](#thm-rfl13-extension) に反します。従って $Q(a)\ge 2/(C_n(T-a))$ です。$a$ は任意なので $c_n=2/C_n$ と取れます。
<!-- proof-end -->

この下界は最小限の発散速度です。上界も同じ次数であるかどうかは別の問いです。

## 3. 発散速度で特異点を分類する

残り時間 $T-t$ に曲率を掛けると、曲率が残り時間の逆数程度か、それより速くなる時刻が存在するかを測れます。

<a id="def-rfl13-singularity-type"></a>

<!-- formal-statement-start -->
> **定義（有限時間特異点の Type I と Type II）**
>
> 閉多様体 $M$ 上の Ricci フロー $g(t)$ が有限最大存在時刻 $T$ を持つとする。
> 曲率ノルムの空間最大値を $Q(t)$ とする。

$$
\sup_{0\le t<T}(T-t)Q(t)<\infty
$$

> なら Type I、上の上限が無限大なら Type II とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rfl13-singularity-type -->
**定義の確認**：単位丸球面 $S^n$ の標準計量を $h$ とします。[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow) により $g(t)=(1-2(n-1)t)h$、$T=1/(2(n-1))$ です。定曲率 $\kappa$ の曲率テンソルは、正規直交基底で各順序付きの異なる添字 $i,j$ に対し絶対値 $|\kappa|$ の二成分を持ち、それ以外は0です。従って二乗和は $2n(n-1)\kappa^2$ です。従って

$$
Q(t)=\frac{\sqrt{2n(n-1)}}{2(n-1)(T-t)}.
$$

$Q(t)\to\infty$ なので滑らかに延長できず、$(T-t)Q(t)=\sqrt{2n(n-1)}/(2(n-1))$ は定数です。よって Type I です。
<!-- definition-example-end -->

[直積解](../RFL1/index.md#prop-rfl1-product-flow) を使えば $S^k\times S^1$（$k\ge2$）で球面だけ縮み、円周方向は平坦で変化しない閉多様体の例が得られます。曲率ノルムは球面因子の値と一致し Type I です。$S^k\times\mathbb R$ の丸い円柱も同じ曲率計算になりますが、非コンパクトなので本講の延長定理をそのまま適用するのではなく、明示解の発散で非延長性を確認します。

Type II の数値的イメージは $Q(t)=(T-t)^{-2}$ です。この関数は Ricci フローの解として構成したものではなく、定義に現れる速度を比較するためのモデルです。曲率が無限大になる事実だけでは Type I と Type II を区別できません。

## 4. 高曲率の点を選んで拡大する

単に $q(x_i,t_i)\to\infty$ となる点を選ぶと、その少し前後にさらに大きな曲率があるかもしれません。曲率が1になるよう拡大したあと、周囲の時間区間で曲率が一定の上界を持つ点を選びたいのです。ここでは閉多様体なので空間全体で最大値を選べます。この時空間の選択を点選択（point picking）と呼びます。

<a id="prop-rfl13-point-picking"></a>

<!-- formal-statement-start -->
> **命題（後方時間区間の点選択）**
>
> 閉多様体 $M$ 上の滑らかな Ricci フロー $g(t)$ を $[0,b]$ で考え、$0\le a<b$ とする。
> 各点の曲率ノルムを $q(x,t)$ とする。
> $M\times[a,b]$ における次の最大値が正であるとする。

$$
H=\max_{(x,t)\in M\times[a,b]}(t-a)q(x,t).
$$

> 最大点を $(p,\tau)$、その曲率ノルムを $P=q(p,\tau)$ とすると $P>0$ であり、

$$
q(x,t)\le 2P,\quad
x\in M,\quad \tau-\frac{\tau-a}{2}\le t\le\tau .
$$

> 放物スケール変換

$$
\widehat g(s)=P\,g(\tau+s/P)
$$

> では基点の時刻0の曲率ノルムが1となり、区間 $[-H/2,0]$ の全空間で曲率ノルムが2以下となる。
<!-- formal-statement-end -->

### 証明の見取り図

重みを掛けて最大化すると、選んだ時刻から少し戻っても重みが急に小さくならない範囲で曲率を比較できます。

<!-- proof-start -->
### 証明

コンパクトな $M\times[a,b]$ で最大点は存在し、$H>0$ なので $\tau>a$、$P>0$、$H=(\tau-a)P$ です。最大性から $(t-a)q(x,t)\le H$。指定の区間では $t-a\ge(\tau-a)/2>0$ なので $q(x,t)\le2H/(\tau-a)=2P$ です。

[放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) により $\widehat g$ は Ricci フローで、曲率ノルムは $P^{-1}q(x,\tau+s/P)$ です。$s=P(t-\tau)$ と置けば左端は $-P(\tau-a)/2=-H/2$ です。時刻0の基点で $P^{-1}P=1$、全区間で $P^{-1}q\le2$ となります。
<!-- proof-end -->

例えば $\tau-a=3$、$P=10$ なら後方の元の時間幅は $3/2$、拡大後は15です。元の曲率上界20は拡大後に2になります。

<a id="cor-rfl13-backward-rescaling"></a>

<!-- formal-statement-start -->
> **系（有限時間特異点からの後方拡大列）**
>
> 閉多様体 $M$ 上の Ricci フロー $g(t)$ が有限最大存在時刻 $T$ を持つとする。
> 点列 $p_i\in M$ と時刻列 $\tau_i\uparrow T$ が存在する。
> 正の尺度 $P_i\to\infty$ と正の数 $L_i\to\infty$ を選べて、拡大したフロー

$$
g_i(s)=P_i g(\tau_i+s/P_i),\qquad -L_i\le s\le0
$$

> は $s=0$ の $p_i$ で曲率ノルム1を持つ。また指定区間の全空間で曲率ノルムが2以下となる。
<!-- formal-statement-end -->

### 証明の見取り図

最大化する時間区間を $T$ へ近づければ、重み付き最大値をいくらでも大きくできます。

<!-- proof-start -->
### 証明

$b_i\uparrow T$、$a=0$ とします。[曲率下界](#cor-rfl13-blowup-rate) から $H_i=\max_{M\times[0,b_i]}tq(x,t)\ge b_i Q(b_i)\to\infty$ です。[後方時間区間の点選択](#prop-rfl13-point-picking) の最大点を選べば $P_i=H_i/\tau_i\ge H_i/T\to\infty$ です。任意の $\eta>0$ に対し $M\times[0,T-\eta]$ では曲率は有界なので $\tau_i\to T$ が従います。$\tau_i<T$ なので必要なら単調増加の部分列を取れます。命題より $L_i=H_i/2$ と取れば $[-L_i,0]$ で曲率ノルムは2以下です。
<!-- proof-end -->

## 5. Type II では前方にも長い時間を確保できる

後方の時間だけでは、拡大した時刻0の先がどの程度続くかは分かりません。両端までの時間距離の小さい方を重みにすると、両側を同時に確保できます。

<a id="thm-rfl13-type-ii-picking"></a>

<!-- formal-statement-start -->
> **定理（Type II の両側時間区間の点選択）**
>
> 閉多様体 $M$ 上の Ricci フロー $g(t)$ が有限最大存在時刻 $T$ で Type II であるとする。
> 点列 $p_i\in M$ と時刻列 $\tau_i\to T$ が存在する。
> 正の尺度 $P_i\to\infty$ と正の数 $L_i\to\infty$ を選べて、

$$
g_i(s)=P_i g(\tau_i+s/P_i),
\qquad -L_i\le s\le L_i
$$

> は基点の時刻0で曲率ノルム1を持ち、全空間・全指定時刻で曲率ノルム2以下となる。
<!-- formal-statement-end -->

### 証明の見取り図

重みが片側だけ小さくなることを防ぐため、時間区間の両端からの距離の最小値を使います。重みは微分する必要がなく、時間変化が時刻差の絶対値以下であることだけを使います。

<!-- proof-start -->
### 証明

[有限時間特異点の Type I と Type II](#def-rfl13-singularity-type) により $(T-t_i)Q(t_i)\to\infty$ となる $t_i\to T$ を取れます。任意の $T-\eta$ 以前ではこの積は有界なので、発散列は必ず $T$ に近づきます。$t_i>T/2$ としてよいので $b_i=(T+t_i)/2$ と置きます。区間 $[0,b_i]$ において

$$
w_i(t)=\min(t,b_i-t),\qquad
H_i=\max_{M\times[0,b_i]} w_i(t)q(x,t).
$$

$t_i>T/2$ なら $t_i>b_i-t_i=(T-t_i)/2$ なので

$$
H_i\ge w_i(t_i)Q(t_i)
=\tfrac12(T-t_i)Q(t_i)\to\infty.
$$

最大点 $(p_i,\tau_i)$ を取り、$P_i=q(p_i,\tau_i)$、$d_i=w_i(\tau_i)>0$ とします。$H_i=d_i P_i$、$d_i\le T$ より $P_i\ge H_i/T\to\infty$。先ほどと同じコンパクト性で $\tau_i\to T$ です。

$|t-\tau_i|\le d_i/2$ なら、$\tau_i$ から両端までの距離はともに $d_i$ 以上なので $t\in[0,b_i]$ かつ $w_i(t)\ge d_i/2$ です。最大性から

$$
q(x,t)\le H_i/w_i(t)\le2P_i.
$$

[放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) で $s=P_i(t-\tau_i)$ とすれば $|s|\le P_i d_i/2=H_i/2$ で曲率ノルムは2以下になります。$L_i=H_i/2$ と取れば主張が成立します。
<!-- proof-end -->

一方 Type I では $P_i(T-\tau_i)\le C$ なので、尺度を基点の曲率 $P_i$ とすると前方に無限の長さを確保することはできません。

長い時間区間の曲率上界は極限を取るための大切な準備です。ただし曲率上界だけでは空間が潰れることを防げません。例えば平坦な長方形トーラスの一辺を0へ近づければ曲率は0のまま短い閉曲線が生じます。次講で空間の極限を保証する追加条件を学びます。

## 6. 演習

<a id="ex-rfl13-a01"></a>

### RFL13-A01 計量比較
- Level: A

Ricci フローが区間 $[t,t+1/4]$ に存在し、その全時刻・全点で任意の接ベクトル $v\ne0$ に対し $|\mathrm{Ric}(v,v)|\le3g(v,v)$ が成立するとする。時間差 $1/4$ の計量比較を求めよ。

<!-- solution-start -->
$f(t)=g(t)(v,v)>0$ と置くと $f'=-2\mathrm{Ric}(v,v)$ なので $-6\le f'/f\le6$。積分すると $-3/2\le\log(f(t+1/4)/f(t))\le3/2$ です。指数を取れば $e^{-3/2}g(t)\le g(t+1/4)\le e^{3/2}g(t)$。これは [延長条件](#thm-rfl13-extension) の最初の計算です。
<!-- solution-end -->

<a id="ex-rfl13-a02"></a>

### RFL13-A02 丸い3次元球面
- Level: A

単位丸球面 $S^3$ の Ricci フローの消滅時刻と $(T-t)Q(t)$ を求めよ。

<!-- solution-start -->
[Einstein 計量からの定数倍解](../RFL1/index.md#prop-rfl1-einstein-flow) で $\mathrm{Ric}(h)=2h$ なので $g(t)=(1-4t)h$、$T=1/4$。曲率ノルムは $\sqrt{2\cdot3\cdot2}/(1-4t)=\sqrt{12}/(4(T-t))$ です。積は $\sqrt3/2$ となり、[型の定義](#def-rfl13-singularity-type) から Type I です。
<!-- solution-end -->

<a id="ex-rfl13-a03"></a>

### RFL13-A03 発散速度の比較
- Level: A

$T=1$ とし、曲率速度のモデル $Q_1(t)=5/(1-t)$ と $Q_2(t)=5/(1-t)^{3/2}$ を比較せよ。

<!-- solution-start -->
$(1-t)Q_1(t)=5$ は有界です。一方 $(1-t)Q_2(t)=5/\sqrt{1-t}$ は $t\uparrow1$ で無限大となります。[型の定義](#def-rfl13-singularity-type) の判定量ではそれぞれ I 型、II 型の速度です。関数だけでは実際のフローの存在を主張していません。
<!-- solution-end -->

<a id="ex-rfl13-a04"></a>

### RFL13-A04 拡大の時間幅
- Level: A

後方点選択で $a=1,\tau=4,P=20$ とする。元の時間区間と拡大後の区間、曲率上界を求めよ。

<!-- solution-start -->
[後方時間区間の点選択](#prop-rfl13-point-picking) により元の区間は $[4-3/2,4]=[5/2,4]$。$s=20(t-4)$ なので拡大区間は $[-30,0]$。$H=(4-1)20=60$ とも一致します。元の上界 $2P=40$ を20で割って拡大後の上界は2です。
<!-- solution-end -->

<a id="ex-rfl13-b01"></a>

### RFL13-B01 固定接続での二階微分
- Level: B

固定接続 $D$、各時刻の Levi-Civita 接続 $\nabla$、その差 $A=\nabla-D$、$B=\partial_t A$ を考える。$DS=\nabla S+A*S$（$*$ は縮約積の略記）を使い、$D^2B$ の各項の構造を示せ。$D^2A$ の上界が未確定でも $D^2B$ を抑えられる理由を述べよ。

<!-- solution-start -->
$DB=\nabla B+A*B$ に $D$ を作用させると

$$
D^2B=\nabla^2B+A*\nabla B
+(DA)*B+A*DB.
$$

最後の $DB$ を最初の式で置換し、$A*\nabla B$ と $A*A*B$ を得ます。各縮約の係数は式によって異なりますが、必要なのは $\nabla^j B$（$j\le2$）、$A$、$DA$ だけです。従って Shi 評価と低階帰納仮定で抑えられます。時間積分 $D^2 A(t)=\int_{t_0}^t D^2 B(u)\,du$ により次の階数を制御できます（[延長条件](#thm-rfl13-extension)）。
<!-- solution-end -->

<a id="ex-rfl13-b02"></a>

### RFL13-B02 成長速度と残り時間
- Level: B

発展不等式の定数が $C_n=4$ で、時刻 $a$ の曲率最大値が2とする。比較 ODE の発散時刻を計算し、有限最大存在時刻 $T=a+1/8$ が可能か判定せよ。

<!-- solution-start -->
[曲率下界](#cor-rfl13-blowup-rate) で使った比較 ODE は極限 $\epsilon\downarrow0$ で $y'=2y^2$、$y(a)=2$ です。$-1/y$ の微分が2なので $1/y=1/2-2(t-a)$、発散は $a+1/4$。$T=a+1/8$ では $Q(a)\ge 2/(4\cdot1/8)=4$ が必要となるので2と矛盾します。厳密には比較の証明のように十分小さい正の $\epsilon$ を取っても分母は $T$ で正です。
<!-- solution-end -->

<a id="ex-rfl13-b03"></a>

### RFL13-B03 両端からの距離
- Level: B

$[0,10]$ の重み $w(t)=\min(t,10-t)$ を掛けた曲率が時刻7、曲率30の点で最大となったとする。元の時間区間と拡大区間を求めよ。

<!-- solution-start -->
$d=w(7)=\min(7,3)=3$、$H=3\cdot30=90$ です。$|t-7|\le3/2$ なら $t\in[5.5,8.5]$ で $w(t)\ge1.5$。最大性から $q(x,t)\le90/1.5=60$。$s=30(t-7)$ だから $[-45,45]$、拡大曲率は2以下です。[両側時間区間の点選択](#thm-rfl13-type-ii-picking) と同じ仕組みです。
<!-- solution-end -->

<a id="ex-rfl13-b04"></a>

### RFL13-B04 曲率上界と空間の縮退
- Level: B

$\mathbb R^2/\mathbb Z^2$ に計量 $g_i=i^{-2}dx^2+dy^2$（整数 $i\ge1$）を入れる。曲率を計算し、$x$ 方向に一周する曲線の長さを求めよ。

<!-- solution-start -->
局所座標で計量成分は定数なので Christoffel 係数の公式に現れる全偏微分は0です。接続係数が0なら曲率の偏微分項も積項も0となり、$\mathrm{Rm}=0$。曲線 $\gamma(u)=(u,0)\bmod\mathbb Z^2$（$0\le u\le1$）の速度ノルムは $1/i$、長さは $\int_0^1du/i=1/i$ です。曲率が一様有界でも短い閉曲線が現れ、空間の非縮退を曲率上界だけからは保証できません。
<!-- solution-end -->

<a id="ex-rfl13-c01"></a>

### RFL13-C01 Type II の点選択と導関数

- Level: C

有限最大存在時刻 $T$ を持つ閉多様体の Type II フローで、任意の $L>0$ に対し、基点で曲率ノルム1、$[-2L,2L]$ 全体で曲率ノルム2以下の拡大解を選び、さらに整数 $m\ge1$ に対して $[-L,L]$ で全空間の $m$ 階曲率共変微分の上界を導け。元の曲率の上界と混同しないこと。

<!-- solution-start -->
[両側時間区間の点選択](#thm-rfl13-type-ii-picking) により $L_i=H_i/2\to\infty$ なので $L_i\ge2L$ となる $i$ を選べます。$g_i(s)=P_i g(\tau_i+s/P_i)$ は $[-2L,2L]$ で曲率2以下です。

時間を $u=s+2L$ と移して $[0,4L]$ の Ricci フロー $\widetilde g_i(u)=g_i(u-2L)$ とします。閉多様体なので各時刻の計量は完備です。[Shi の高階大域導関数評価](../RFL12/index.md#cor-rfl12-shi-global-higher) に $K=2$、時刻 $u$ を代入すると

$$
|\widetilde\nabla^m\widetilde{\mathrm{Rm}}|
\le 2C_{n,m}(1/u+2)^{m/2}.
$$

$-L\le s\le L$ なら $L\le u\le3L$ なので

$$
|\nabla_{g_i(s)}^m\mathrm{Rm}(g_i(s))|_{g_i(s)}
\le 2C_{n,m}(1/L+2)^{m/2}.
$$

右辺は $i$ に依存しません。[放物スケール変換](../RFL1/index.md#prop-rfl1-parabolic-scaling) では元の曲率微分ノルムは拡大後の値の $P_i^{1+m/2}$ 倍です。従って元のノルムの一様上界を得たのではなく、拡大後の空間微分を一様に制御しました。空間の滑らかな極限には別途幾何的な非縮退条件が必要です。
<!-- solution-end -->

## 7. 参考文献と次講

- Peter Topping, [Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/).
- Bennett Chow and Dan Knopf, The Ricci Flow: An Introduction, AMS, 2004.

本講では閉多様体の延長・発散速度・点選択を、既習の短時間存在と曲率導関数評価から導きました。次講では曲率とその導関数を抑えた拡大列から、基点の近傍の時空間極限を取り出すための条件を学びます。
