# AQG37 量子的集束と時計のスペクトル制限

## 1. 時計の上限は何を制限するか

[AQG10の平均重力時計と面積の下界](../AQG10/index.md#prop-aqg10-average-bound)では、光線に沿うせん断が時計の読みを増加させることから、時計の上限を面積の上限に変換しました。[AQG36の二粒子励起](../AQG36/index.md#prop-aqg36-pair-vector)では短波長モードが無限個あっても特定の振幅が収束することを示しました。今回は、振幅が有限値を持つかどうかではなく、どの状態が所定の時計の範囲に入るかを調べます。

参照する研究は [Chandrasekaran, arXiv:2611.34924v1](https://arxiv.org/html/2611.34924v1) の式(4.26)–(4.27)、(5.21)、付録C.2、D.3です。古典解の背景は4次元真空重力で計量符号は $(-,+,+,+)$ とします。$0<\epsilon<1$ は先端を除くための無次元の下端、$v\in[\epsilon,1]$ は径方向の無次元座標です。角ラベル面 $S$ の基準測度を $d\mu$ とし、$\mu(S)=4\pi$ とします。

## 2. 非可換でも成立する集束の下界

固定した正の面積 $\mathscr A$ のHilbert空間 $K_{\mathscr A}$ を考えます。古典的な[面積半径密度](../AQG10/index.md#def-aqg10-area-shape)に対応する正の作用素を $R_y$ とし、面積の規格化を

$$
\int_S\|R_y\xi\|^2d\mu(y)=\mathscr A\|\xi\|^2
$$

とします。以下ではまず可測な有界作用素の族を取り、$a=\int_S R_y d\mu(y)$ は有界で単射な正の作用素と仮定します。積分はベクトルへの作用で定義します。単射性はこの模型では規格化からも確認できます。$a\xi=0$ なら $\int\langle\xi,R_y\xi\rangle d\mu=0$ です。各項は $\|R_y^{1/2}\xi\|^2$ なのでほとんど至る所で零となり、$R_y\xi=0$ です。規格化に戻ると $\mathscr A\|\xi\|^2=0$、従って $\xi=0$ です。

逆平方根 $a^{-1/2}$ は[非有界自己共役作用素のスペクトル定理](../../../解析系/QM/QM6/index.md#thm-qm6-unbounded-self-adjoint-spectral)で正のスペクトル値 $\lambda$ に $\lambda^{-1/2}$ を対応させます。ここで $\mu_\psi(I)=\|E_a(I)\psi\|^2$ はスペクトル射影から得る測度です。[非有界スペクトル積分の定義域とノルム](../../../解析系/QM/QM6/index.md#prop-qm6-unbounded-integral-domain)により、$D(a^{-1/2})$ は $\int_{(0,\infty)}\lambda^{-1}d\mu_\psi(\lambda)$ が有限となるベクトルの集合です。定義域は全空間とは限りません。

光線の集束を表す正の自己共役作用素 $X_y(v)$ に上限 $M\ge0$ を課した $X_{y,M}(v)=\min(X_y(v),M)$ をスペクトルで定めます。$R_y$ と $X_y(v)$ が可換であるとは仮定しません。角方向の和も含めた時計の順序を、[AQG31の切断した時計形式の閉性](../AQG31/index.md#prop-aqg31-normalized-clock)を踏まえ、原論文(4.27)のようにノルム二乗で表します。

<a id="prop-aqg37-form-bound"></a>

<!-- formal-statement-start -->
> **命題（量子集束の時計形式の下界）**
> Hilbert空間 $K_{\mathscr A}$、固定面積 $\mathscr A>0$、$0<\epsilon<1$、$\mu(S)=4\pi$ とする。正の有界作用素 $R_y$ が $\int_S\|R_y\xi\|^2d\mu=\mathscr A\|\xi\|^2$ を満たし、$a=\int_S R_y d\mu$ は正の単射とする。
> 正自己共役な $X_y(v)\ge0$ とそのスペクトル切断 $X_{y,M}=\min(X_y,M)$（$M\ge0$）を取り、以下の積分が可測であるとする。$\psi\in D(a^{-1/2})$ に対する形式

$$
q_M[\psi]=\int_S d\mu(y)\int_\epsilon^1
\|e^{X_{y,M}(v)/2}R_ya^{-1/2}\psi\|^2dv
$$

> は

$$
(1-\epsilon)\mathscr A\|a^{-1/2}\psi\|^2
\le q_M[\psi]\le
e^M(1-\epsilon)\mathscr A\|a^{-1/2}\psi\|^2
$$

> を満たし、さらに

$$
q_M[\psi]\ge (1-\epsilon)\sqrt{\mathscr A/(4\pi)}\|\psi\|^2
$$

> が成立する。$M$ を増やした極限形式が有限なベクトルにも同じ下界が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

指数作用素が各ベクトルのノルムを減らさないことを使い、最後に角積分に対する[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)で $a$ の大きさを抑えます。

<!-- proof-start -->
### 証明

[非有界自己共役作用素のスペクトル定理](../../../解析系/QM/QM6/index.md#thm-qm6-unbounded-self-adjoint-spectral)により、$X_{y,M}$ のスペクトルは $[0,M]$ にあります。したがって任意のベクトル $\eta$ に対し

$$
\|\eta\|^2\le \|e^{X_{y,M}/2}\eta\|^2\le e^M\|\eta\|^2.
$$

ここで $\eta=R_ya^{-1/2}\psi$ と置きます。角について積分すると規格化により $\mathscr A\|a^{-1/2}\psi\|^2$、$v$ について積分すると区間の長さ $1-\epsilon$ が掛かります。これが第一の二つの評価です。

次に、Hilbert空間値の積分について三角不等式とスカラーの[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)を適用すると、

$$
\begin{aligned}
\|a\xi\|^2
&\le \left(\int_S\|R_y\xi\|d\mu\right)^2\\
&\le 4\pi\int_S\|R_y\xi\|^2d\mu\\
&=4\pi\mathscr A\|\xi\|^2.
\end{aligned}
$$

ゆえに $0\le a\le\sqrt{4\pi\mathscr A}I$ です。単射性により零のスペクトル射影は零であり、$a$ のスペクトル測度で $t^{-1}\ge (4\pi\mathscr A)^{-1/2}$ を積分すれば

$$
\|a^{-1/2}\psi\|^2\ge
(4\pi\mathscr A)^{-1/2}\|\psi\|^2.
$$

第一の下界に代入して結論を得ます。$M$ を増やすと、各 $X_y(v)$ に対する同じスペクトル上で指数の値が増加するので $q_M[\psi]$ は単調増加します。上限を取っても下界は保存されます。
<!-- proof-end -->

例えば角を二つの等面積セルに分け、$K_{\mathscr A}=\mathbb C^2$、$R_1=R_2=bI$、$b>0$ とします。このとき $\mathscr A=4\pi b^2$、$a=4\pi bI$ です。$\epsilon=1/2$、両セルの $X_{y,M}$ が標準正規直交基底で $\operatorname{diag}(0,\log 3)$（$M\ge\log 3$）のとき、$R_ya^{-1/2}=\sqrt{b/(4\pi)}I$ です。従って時計形式は

$$
q_M[\psi]=\frac b2(|\psi_1|^2+3|\psi_2|^2)
$$

となり、時計行列は

$$
T_M=\frac b2\operatorname{diag}(1,3).
$$

両固有値は下界 $b/2$ 以上です。同じ面積でも第二成分の時計は長くなります。一般には $a$ と $X_{y,M}$ を交換してこのような対角表示を作ることはできませんが、証明した評価は使えます。

連続角積分の模型でも、命題の可測性と規格化の仮定のもとで各 $q_M$ は稠密な定義域上の閉形式です。まず $a$ は単射なので $E_a([1/n,\infty))$ は恒等作用素へ強収束します。その像は逆平方根の定義域に含まれるため $D(a^{-1/2})$ は稠密です。次に命題の両側評価で $B=(1-\epsilon)\mathscr A>0$ と書くと、

$$
\min(1,B)(\|\psi\|^2+\|a^{-1/2}\psi\|^2)
\le \|\psi\|^2+q_M[\psi]
$$

$$
\|\psi\|^2+q_M[\psi]
\le\max(1,Be^M)(\|\psi\|^2+\|a^{-1/2}\psi\|^2).
$$

$q_M$ の半双線形形式は被積分ベクトルの内積を積分して得られます。両側評価により、その形式ノルムは $a^{-1/2}$ のグラフノルムと同値です。逆平方根はスペクトル積分で得た閉作用素なので、[閉作用素のグラフノルムの完備性](../../../解析系/EVOL/EVOL1/index.md#thm-evol1-graph-norm-complete)から形式ノルムでも完備になります。[AQG31の切断した時計形式の閉性](../AQG31/index.md#prop-aqg31-normalized-clock)で用いた閉形式の表現定理を適用すれば、$q_M$ を表す正自己共役な時計 $T_M$ が得られます。

切断を外す場合、増加する閉形式の極限の定義域の閉包を $K_0$ とします。閉形式の表現定理を適用できる条件のもとでは極限時計 $T$ は $K_0$ 上の正自己共役作用素となります。$K_0=K_{\mathscr A}$ かどうかはこの下界からは分かりません。これについては [AQG31のレゾルベントの議論](../AQG31/index.md#prop-aqg31-clock-resolvent)を使い、次講で検討します。

## 3. 許される面積の上限

[AQG33の面積と時計で制限した準備空間](../AQG33/index.md#def-aqg33-area-clock-sector)のように、面積作用素 $\widehat A$ と時計 $T$ のスペクトル射影が可換であることを前提とします。有限の許容時計読みを $\ell>0$ とし、$P=E_T([0,\ell])$ と置きます。このように全てのスペクトル射影が可換なことを強可換性と呼びます。二つの測定値を同時スペクトル変数 $(a,t)$ で表し、矩形 $I\times J$ に対応する射影は $E_A(I)E_T(J)$ です。面積と時計を同時に測ったときの分布が、先ほどの下界より下側の領域に質量を持たない場合を考えます。

<a id="prop-aqg37-area-cap"></a>

<!-- formal-statement-start -->
> **命題（許容時計からの面積スペクトル上限）**
> Hilbert空間 $H$ 上の正の自己共役作用素 $\widehat A,T$ が強可換で、$0<\epsilon<1$、$\ell>0$ とする。同時スペクトル測度が $t\ge c\sqrt{a}$（$c=(1-\epsilon)/\sqrt{4\pi}$）に支持されるとする。$P=E_T([0,\ell])$ に対し、$PH$ は $\widehat A$ の定義域に含まれ、

$$
0\le P\widehat A P\le
\frac{4\pi\ell^2}{(1-\epsilon)^2}P
$$

> が全空間上の有界作用素の不等式として成立する。
<!-- formal-statement-end -->

### 証明の見取り図

同時に測れる二つの量の許容領域を交差させ、時計読みの上限を面積の上限に変えます。

<!-- proof-start -->
### 証明

同時スペクトル変数を $(a,t)$ とします。$P$ は $0\le t\le\ell$ の部分だけを残すので、残る領域では

$$
c\sqrt a\le t\le\ell,\qquad
0\le a\le (\ell/c)^2=:A_*.
$$

任意の $\psi\in H$ に対し同時スペクトル測度のスカラー化を $\nu_\psi$ と置けば

$$
\|\widehat A P\psi\|^2
=\int_{t\le\ell}a^2d\nu_\psi
\le A_*^2\|P\psi\|^2.
$$

この有限性は $\widehat A$ の定義域条件そのものです。強可換性で $\widehat A P\psi$ は $PH$ に属します。さらに

$$
0\le\langle\psi,P\widehat A P\psi\rangle
=\int_{t\le\ell}a\,d\nu_\psi
\le A_*\|P\psi\|^2.
$$

$c$ を代入して所望の上限になります。
<!-- proof-end -->

固定面積ごとの形式の下界からこの同時支持条件へ進むには、面積による分解が時計を保存し、各固定面積上の時計がその下界を満たすことが必要です。単に共通定義域上の交換子が零というだけでは強可換性は保証されません。原論文(5.21)の面積上限は、これらの条件のもとで得られます。

時計を制限しても固有空間の重複度が無限なら状態空間は無限次元です。例えば $\widehat A=4\pi I$、$T=I$ を $\ell^2(\mathbb N)$ 上で取ると、$\epsilon=1/2$、$\ell=1$ で両作用素の条件を満たしますが $P=I$ です。次に、放射の励起自体が時計を増やす効果を調べます。

## 4. 1ループの放射モードを数える

原論文付録D.3では球対称の角を持つ背景の二次の摂動を扱います。角方向のテンソル調和関数の番号を $j\ge2$、磁気番号を $-j\le m\le j$、偏極を2種類とします。一つの調和関数に沿う実数値の摂動を $h(v)$ とし、両端で $h(\epsilon)=h(1)=0$ を課します。法線接続の摂動を $w(v)$ と書きます。以下、プライムは角番号・偏極を固定した $v$ による常微分（例えば $h'=dh/dv$）です。滑らかな摂動を考えます。

線形化した角制約(D.39)は次式です。

$$
(v^2w)'=-\frac{t_j}{2}v^2h',\qquad
t_j=\sqrt{(j-1)(j+2)/2}.
$$

初期値 $w(\epsilon)$ を指定して積分すると

$$
w(v)=\frac{\epsilon^2w(\epsilon)}{v^2}
-\frac{t_j}{2v^2}\int_\epsilon^v r^2h'(r)dr.
$$

以下の二次形式の例では $w(\epsilon)=0$ として $w=w_h$ を $h$ の線形関数として定めます。これは初期値の選択であり、一般の初期値を零と断定するものではありません。初期値も独立な摂動データとするなら、二次形式は $h$ と初期値の組に対して定められ、以下の不等式はその組にも成立します。二次の集束量を

$$
Q[h]=\int_\epsilon^1\left(|w_h|^2+\frac{v^2|h'|^2}{8}\right)dv
$$

と定めます。両項とも非負です。以下、二乗可積分ノルムは

$$
\|f\|_2^2=\int_\epsilon^1|f(v)|^2dv
$$

とします。

$g$ も同じ端点条件を満たし、$Q[g]$ は対応する解 $w_g$ で定めます。角制約に $g$ を掛けて積分すると、部分積分により

$$
\int_\epsilon^1 v^2h'g\,dv
=-\frac{2}{t_j}[v^2w_hg]_\epsilon^1
+\frac{2}{t_j}\int_\epsilon^1 v^2w_hg'\,dv
=\frac{2}{t_j}\int_\epsilon^1 v^2w_hg'\,dv.
$$

境界項が零です。$v\ge\epsilon$ なので $\|w_h\|_2\le\sqrt{Q[h]}$、$\|g'\|_2\le\sqrt{8Q[g]}/\epsilon$ です。$v^2\le1$ とCauchy–Schwarzにより

$$
\left|\int_\epsilon^1 v^2 h'g\,dv\right|
\le \frac{2}{t_j}\|w_h\|_2\|g'\|_2
\le\frac{2\sqrt8}{\epsilon t_j}\sqrt{Q[h]Q[g]}.
$$

$h,g$ を交換して引けば、原論文(D.42)のシンプレクティック形式の積分部分は $1/t_j$ で抑えられます。

径方向について $x=vh,\ y=vg$ と置きます。積の微分を展開すると、次の恒等式を得ます。

$$
x'y-y'x=v^2(h'g-g'h).
$$

境界条件 $h(\epsilon)=0$ から

$$
h(v)=\int_\epsilon^v h'(r)\,dr
$$

です。[Cauchy–Schwarzの不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)で積分を評価すると、

$$
|h(v)|^2\le (v-\epsilon)\int_\epsilon^v|h'(r)|^2\,dr
\le(1-\epsilon)\|h'\|_2^2
$$

となります。区間全体で積分して平方根を取れば、

$$
\|h\|_2\le(1-\epsilon)\|h'\|_2
$$

を得ます。積の微分 $x'=h+vh'$ と $v\le1$ を使うと、

$$
\|x'\|_2\le\|h\|_2+\|h'\|_2
\le(2-\epsilon)\frac{\sqrt{8Q[h]}}{\epsilon}
$$

です。

長さ $d=1-\epsilon$ の区間で、$x,y$ が第 $N$ 以降のDirichlet正弦モードのみからなるとします。有限正弦和を

$$
x=\sum_{n\ge N}a_n\sqrt{2/d}\sin(n\pi(v-\epsilon)/d)
$$

と書けば、正弦と余弦の直交性から

$$
\|x\|_2^2=\sum_{n\ge N}|a_n|^2,\qquad
\|x'\|_2^2=\sum_{n\ge N}(n\pi/d)^2|a_n|^2.
$$

よって $\|x\|_2\le d\|x'\|_2/(\pi N)$ で、微分も二乗可積分な極限に同じ評価が続きます。$y$ にも適用し、$\left|\int(x'y-y'x)dv\right|\le 2d\|x'\|_2\|y'\|_2/(\pi N)$ を得ます。

以上が(D.42)–(D.44)の角・径方向の抑制です。第 $J$ 径方向モードまで、かつ $j\le J$ の方向数は

$$
2J\sum_{j=2}^{J}(2j+1)
=2J((J+1)^2-4).
$$

この数は $J^3$ の定数倍で抑えられます。論文ではこの評価から二次の集束量で規格化した正準モードを選び、一粒子の集束コスト $\nu_i>0$ の個数評価(D.45a)を導きます。以下ではそのモード分解と個数評価を入力として、状態数の結論を独立に証明します。一般の非線形・非可換な時計に対する占有数表示をここから仮定してはいけません。

Newton定数 $G_N>0$ と換算Planck定数 $\hbar>0$ を用いて $s=\mathscr A/(4G_N\hbar)>0$ と置き、集束コストの予算を $Q_*\ge0$ とします。

<a id="prop-aqg37-mode-count"></a>

<!-- formal-statement-start -->
> **命題（二次集束コストによる占有数の上界）**
> 可算な正のコスト列 $(\nu_i)$ があり、$N(u)=\#\{i:\nu_i\le u\}\le C(su)^3$ がすべての $u>0$ で成立するとする（$C,s>0$）。有限支持の非負整数列 $(n_i)$ で $\sum_i n_i\nu_i\le Q_*$ を満たすものの数を $D$ とする。このとき $D$ は有限で、$Q_*>0$ なら

$$
\log D\le (1+6C\sum_{m=1}^\infty m^{-4})(sQ_*)^{3/4}.
$$

> $Q_*=0$ では $D=1$ である。
<!-- formal-statement-end -->

### 証明の見取り図

各許容占有数に指数重みを付け、全占有数の幾何級数の積を個数関数で評価します。

<!-- proof-start -->
### 証明

予算以下のコストを持つモードは $N(Q_*)$ 個以下で、各モードの占有数は $\lfloor Q_*/\nu_i\rfloor$ 以下です。このため $D$ は有限です。

$\beta>0$ とし、許容占有数には $1\le e^{\beta Q_*}e^{-\beta\sum_i n_i\nu_i}$ が成立します。最初の $K$ モードに制限した数を $D_K$ とすれば、

$$
D_K\le e^{\beta Q_*}\prod_{i=1}^{K}(1-e^{-\beta\nu_i})^{-1}.
$$

各因子は $n_i=0,1,\ldots$ の幾何級数の和です。対数を取り、$-\log(1-z)=\sum_{m\ge1}z^m/m$（$0\le z<1$）を使います。この級数は幾何級数の積分で得られます。

任意の $t>0$ で $e^{-t\nu_i}=\int_{\nu_i}^\infty t e^{-tu}du$ です。非負の有限和を積分して

$$
\sum_{i=1}^K e^{-t\nu_i}
\le t\int_0^\infty e^{-tu}C(su)^3du
=\frac{6Cs^3}{t^3}.
$$

最後の積分は $z=tu$ と置き、$\int_0^\infty e^{-z}z^3dz=3!=6$ を部分積分で得ています。$t=m\beta$ を代入して

$$
\log D_K\le \beta Q_*+
6C(s/\beta)^3\sum_{m\ge1}m^{-4}.
$$

$K$ を増やすと許容占有数を全て含むので同じ上界が $D$ に成立します。$Q_*>0$ のとき $\beta=(s^3/Q_*)^{1/4}$ を代入すると $\beta Q_*=(sQ_*)^{3/4}$、$(s/\beta)^3=(sQ_*)^{3/4}$ となります。$Q_*=0$ では全コストが正なので零占有数しかありません。
<!-- proof-end -->

これは(D.45)–(D.46)の条件付き状態数評価です。線形化した正準モードの構成、予算 $Q_*$ と時計制限の対応、および非線形な状態への拡張は別の問題です。面積上限のみから有限次元性は導けません。

## 5. 演習

<a id="ex-aqg37-a01"></a>

### 演習 AQG37-A1：一様な時計
- Level: A
- 問題: $R_y=2I$, $X_y(v)=0$, $\epsilon=1/4$ のとき面積と時計を求めよ。

<!-- solution-start -->
**詳細解答。** $\mathscr A=4\pi\cdot2^2=16\pi$、$a=8\pi I$ です。原論文の時計形式で $X=0$ を代入すると $T=(1-\epsilon)\mathscr A a^{-1}=(3/4)\cdot2I=3I/2$。下界と一致します。
<!-- solution-end -->


<a id="ex-aqg37-a02"></a>

### 演習 AQG37-A2：面積上限
- Level: A
- 問題: $\epsilon=1/2,\ell=3$ のとき許容面積の上限を求めよ。

<!-- solution-start -->
**詳細解答。** [面積スペクトル上限](#prop-aqg37-area-cap)により $4\pi\cdot 3^2/(1/2)^2=144\pi$ です。
<!-- solution-end -->


<a id="ex-aqg37-a03"></a>

### 演習 AQG37-A3：角調和関数の個数
- Level: A
- 問題: $J=3$ のとき第3径方向モードまでの方向数を求めよ。

<!-- solution-start -->
**詳細解答。** $j=2$ では5個、$j=3$ では7個の磁気番号があります。偏極2種類、径方向3種類なので $2\cdot3(5+7)=72$ です。
<!-- solution-end -->


<a id="ex-aqg37-a04"></a>

### 演習 AQG37-A4：正のコスト
- Level: A
- 問題: コストが $1,2,4$ の3モードで $Q_*=2$ のとき占有数を全て列挙せよ。

<!-- solution-start -->
**詳細解答。** 第三モードは励起できません。$n_1+2n_2\le2$ なので $n_2=0$ なら $n_1=0,1,2$、$n_2=1$ なら $n_1=0$ です。4状態です。
<!-- solution-end -->


<a id="ex-aqg37-b01"></a>

### 演習 AQG37-B1：非可換な指数の評価
- Level: B
- 問題: $R=\operatorname{diag}(2,1)$, $X=(\log2)\begin{pmatrix}1&1\\1&1\end{pmatrix}/2$, $\eta=(1,0)^{\mathsf T}$ とする。$\|e^{X/2}R\eta\|^2$ を求め、上下界を確認せよ。

<!-- solution-start -->
**詳細解答。** $F=\begin{pmatrix}1&1\\1&1\end{pmatrix}/2$ は $F^*=F,F^2=F$ を満たす直交射影です。$F$ はその像で恒等作用素、核で零作用素なので $e^X=(I-F)+2F=I+F$ です。$R\eta=(2,0)^{\mathsf T}$ から $\|e^{X/2}R\eta\|^2=\langle R\eta,(I+F)R\eta\rangle=4+2=6$。固有値は $1,2$ なので [時計形式の下界](#prop-aqg37-form-bound) の点ごとの評価は $4\le6\le8$ です。実際に

$$
RF=\tfrac12\begin{pmatrix}2&2\\1&1\end{pmatrix},\qquad
FR=\tfrac12\begin{pmatrix}2&1\\2&1\end{pmatrix}
$$

なので可換性は使っていません。
<!-- solution-end -->


<a id="ex-aqg37-b02"></a>

### 演習 AQG37-B2：径方向モードの下限
- Level: B
- 問題: $d=1/2$, $x(v)=\sin(4\pi(v-\epsilon)/d)$ に対して $\|x\|_2/\|x'\|_2$ を求めよ。

<!-- solution-start -->
**詳細解答。** 第4モードで、$\int_\epsilon^1\sin^2(4\pi(v-\epsilon)/d)dv=d/2$、余弦の二乗積分も $d/2$ です。微分の係数は $4\pi/d$ なので比は $d/(4\pi)=1/(8\pi)$ です。本文の径方向評価の等号例です。
<!-- solution-end -->


<a id="ex-aqg37-b03"></a>

### 演習 AQG37-B3：同時スペクトルの制限
- Level: B
- 問題: $\epsilon=1/2$、$\widehat A=4\pi\operatorname{diag}(1,4,9)$, $T=\operatorname{diag}(1,1,2)$, $\ell=1$ とする。下界を検査し許容状態を求めよ。

<!-- solution-start -->
**詳細解答。** 共通の正規直交基底 $e_1,e_2,e_3$ で両作用素が対角なので、任意のスペクトル射影も同じ基底で対角となり強可換です。各基底ベクトルに対応する面積値 $a_i=4\pi i^2$ を $c\sqrt{a_i}$ に代入すると、面積からの時計下界は $\operatorname{diag}(1/2,1,3/2)$ です。時計は各対角成分でこれ以上なので条件を満たします。$P=\operatorname{diag}(1,1,0)$ で、$PH=\operatorname{span}(e_1,e_2)$。最大面積 $16\pi$ は [面積スペクトル上限](#prop-aqg37-area-cap) の $4\pi/(1/2)^2$ と一致します。
<!-- solution-end -->


<a id="ex-aqg37-c01"></a>

### 演習 AQG37-C1：個数評価を一般化する
- Level: C
- 問題: [占有数の上界](#prop-aqg37-mode-count) の仮定を $N(u)\le C(su)^2$ に変更し、$Q_*>0$ の場合の対数上界を導け。

<!-- solution-start -->
**詳細解答。** 本文と同じ有限モードの幾何級数を使い、$z=tu$（$t>0$）と置換し、部分積分を2回用いると

$$
t\int_0^\infty e^{-tu}C(su)^2du
=\frac{Cs^2}{t^2}\int_0^\infty e^{-z}z^2dz
=\frac{2Cs^2}{t^2}.
$$

$t=m\beta$ なので

$$
\log D_K\le\beta Q_*+2C(s/\beta)^2\sum_{m\ge1}m^{-3}.
$$

級数は収束します。$N(Q_*)$ が有限で、各占有数が有限だから $D$ は有限で $D_K\to D$ です。

$\beta=(s^2/Q_*)^{1/3}$ を代入すると

$$
\beta Q_*=(sQ_*)^{2/3},\qquad
(s/\beta)^2=(sQ_*)^{2/3}.
$$

従って

$$
\log D\le(1+2C\sum_{m\ge1}m^{-3})(sQ_*)^{2/3}.
$$

角・径方向の有効な個数増加率が変われば状態数の指数も変わります。
<!-- solution-end -->
