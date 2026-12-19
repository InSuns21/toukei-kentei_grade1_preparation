# AQG36 重力子対生成・消滅振幅

## 1. 有限な振幅と摂動展開の発散

前講の[単一切断の絶対収束と尾部評価](../AQG35/index.md#prop-aqg35-single-cut)によれば、中間状態和の両側が有限ノルムなら振幅は有限です。ここでは光円錐の重力波のモードを選び、その条件を実際に確かめます。

固定した角の面積を $\mathscr A>0$、Newton定数を $G_N>0$、Planck定数を $\hbar>0$ とし、無次元の大きさを $s=\mathscr A/(4G_N\hbar)$ と置きます。以下は [Chandrasekaran, arXiv:2611.34924v1, §4.4, 式(4.32)–(4.34)](https://arxiv.org/html/2611.34924v1#S4.SS4) の、一偏極・一実角調和関数を選んだ径方向モードの計算です。角方向全体の和は取っていません。

径方向モードの番号を $k=1,2,\ldots$ とします。振動が細かくなるほど番号が大きくなります。中心零の積Gaussian状態を $\Omega$ とし、無次元座標 $q_k$ の分散を

$$
v_k=(\Delta q_k)^2=\frac{1}{2sk}
$$

と選びます。この幅は原論文の状態の指定です。一般の量子重力の状態がすべてこの分散を持つという主張ではありません。

## 2. 二次挿入が作る二粒子状態

[AQG29の固定面積Gaussian励起の内積](../AQG29/index.md#prop-aqg29-excitation-inner-product)に従い、消滅・生成演算子を $a_k,a_k^\dagger$ と書きます。ここで $a_k=A_k$、$a_k^\dagger=A_k^\dagger$ はAQG29の記号を小文字にしたものです。$\Omega$ はノルム1の真空であり、各モードの粒子数が零の状態です。占有数は各モードの励起の個数を表します。

有限個のモードだけを励起した占有数基底ベクトルの有限線形結合を共通定義域に取ります。$a_k\Omega=0$ とし、二粒子励起の記号を

$$
|2_k\rangle=\frac{(a_k^\dagger)^2}{\sqrt{2!}}\Omega
$$

とします。[励起の内積](../AQG29/index.md#prop-aqg29-excitation-inner-product)によりこのベクトルのノルムは1で、真空とは直交します。座標は $q_k=\sqrt{v_k}(a_k+a_k^\dagger)$ です。これはAQG29の標準偏差 $s_k$ を $\sqrt{v_k}$ と置いた表示です。

座標の二乗を作用させると真空の成分も残るため、二つの挿入の相関から独立な平均の積を除きます。これを連結相関と呼びます。有限切断 $N$ で $B_N=\sum_{k=1}^N q_k^2$ とし、期待値を $\langle B_N\rangle=\langle\Omega,B_N\Omega\rangle$ と書きます。内積は第二変数で線形です。

<a id="def-aqg36-connected-insertion"></a>

<!-- formal-statement-start -->
> **定義（中心化した二次挿入）**
> 上の有限モードGaussian状態に対し、平均を引いた演算子とそれが作るベクトルを

$$
C_N=B_N-\langle B_N\rangle I,\qquad
\xi_N=C_N\Omega
$$

> とする。真空を固定するユニタリ写像 $U$ に対し、二つの挿入の連結相関は

$$
\langle\Omega,U^* B_N U B_N\Omega\rangle-\langle B_N\rangle^2
=\langle\xi_N,U\xi_N\rangle
$$

> である。左辺の非有界演算子を含む積は定義域に属するときに用いる。右辺はベクトルの内積として定義できる。
<!-- formal-statement-end -->

等式を確認します。有限占有数の線形包で $B_N$ は対称です。積が定義できるときには、$U\Omega=\Omega$ により

$$
\langle\Omega,U^*B_NUB_N\Omega\rangle
=\langle B_N\Omega,UB_N\Omega\rangle.
$$

$B_N\Omega=\xi_N+\langle B_N\rangle\Omega$ を両辺のベクトルに代入します。$\langle\Omega,\xi_N\rangle=0$ で、$U^*\Omega=\Omega$ なので交差項は零になります。残る真空の項は実数 $\langle B_N\rangle$ の二乗です。ここで使う有限モード位相回転は有限占有数ベクトルを保つため左辺も定義できます。

### 定義の具体例

<!-- definition-example-start: def-aqg36-connected-insertion -->

$s=2$、$N=1$ とすると分散は $v_1=1/4$ です。[AQG29の固定面積Gaussian励起の内積](../AQG29/index.md#prop-aqg29-excitation-inner-product)で構成した真空と励起の基底を使い、$a=a_1$ と略記します。交換関係 $aa^\dagger-a^\dagger a=I$ と $a\Omega=0$ により、$a^2\Omega=a^\dagger a\Omega=0$、$aa^\dagger\Omega=\Omega$ です。従って消滅・生成作用の積を順に計算すると

$$
q_1^2\Omega=\tfrac14(a+a^\dagger)^2\Omega
=\tfrac14(\Omega+(a^\dagger)^2\Omega).
$$

ここで $|2_1\rangle=(a^\dagger)^2\Omega/\sqrt2$ は規格化された二粒子励起です。真空と二粒子励起は直交するため、$\langle B_1\rangle=1/4$ です。従って

$$
\xi_1=(B_1-\tfrac14 I)\Omega
=\frac{\sqrt2}{4}|2_1\rangle.
$$

ここでは $U=I$ と選びます。真空を固定するユニタリ写像です。有限占有数の線形包上で二次挿入を二回作用させても有限占有数の線形包に留まります。

$$
\langle\Omega,B_1^2\Omega\rangle
=\|B_1\Omega\|^2
=\frac1{16}+\frac2{16}=\frac3{16}.
$$

平均の二乗を引いた相関は $3/16-1/16=1/8$ で、$\|\xi_1\|^2=2/16=1/8$ と一致します。

**定義の確認**：有限モードのGaussian状態で平均を引き、真空との内積が零のベクトルを得ました。選んだ写像は真空を固定し、演算子積は共通定義域上で定義できます。連結相関と中心化ベクトルの内積も一致します。

<!-- definition-example-end -->

<a id="prop-aqg36-pair-vector"></a>

<!-- formal-statement-start -->
> **命題（二粒子励起ベクトルのノルム）**
> 上のGaussian状態と分散 $v_k=1/(2sk)$ に対し、$|2_k\rangle=(a_k^\dagger)^2\Omega/\sqrt2$ と置く。このとき

$$
\xi_N=\sqrt2\sum_{k=1}^N v_k|2_k\rangle,\qquad
\|\xi_N\|^2=\frac{1}{2s^2}\sum_{k=1}^N\frac1{k^2}.
$$

> $\xi_N$ はHilbert空間のベクトルにノルム収束する。
<!-- formal-statement-end -->

### 証明の見取り図

消滅演算子が真空を零にすることと、異なる占有数の状態の直交性を使います。二つの生成演算子が作る状態を正規化すると係数 $\sqrt2$ が現れます。

<!-- proof-start -->
### 証明

[AQG29の励起の構成](../AQG29/index.md#prop-aqg29-excitation-inner-product)で得た交換関係 $a_ka_k^\dagger-a_k^\dagger a_k=I$ を使います。各 $k$ について

$$
q_k^2\Omega
=v_k(a_k^2+a_ka_k^\dagger+a_k^\dagger a_k+(a_k^\dagger)^2)\Omega
=v_k(\Omega+\sqrt2|2_k\rangle).
$$

従って $\langle q_k^2\rangle=v_k$ で、平均を引くと二粒子成分のみになります。これが第1式です。異なる $k$ の $|2_k\rangle$ は異なる占有数を持つ正規直交ベクトルですから

$$
\|\xi_N\|^2=2\sum_{k=1}^N v_k^2
=\frac{1}{2s^2}\sum_{k=1}^N\frac{1}{k^2}.
$$

また $M>N$ に対し

$$
\|\xi_M-\xi_N\|^2
=\frac{1}{2s^2}\sum_{k=N+1}^M\frac1{k^2}
\le\frac{1}{2s^2N}.
$$

最後の評価は単調減少関数 $x^{-2}$ の $[N,\infty)$ 上の積分によります。従ってCauchy列であり、Hilbert空間の完備性により極限が存在します。
<!-- proof-end -->

同じ計算を真空期待値で確認します。共通定義域上で $q_k$ は対称で、$q_k^2\Omega$ もその定義域に属するので

$$
\langle q_k^4\rangle
=\|q_k^2\Omega\|^2
=v_k^2(1+2)=3v_k^2.
$$

従って中心化した二次挿入の分散は $3v_k^2-v_k^2=2v_k^2$ です。この係数2はGaussian四点関数の二つの連結Wick収縮に対応します。異なるモードの平均の積を除くと相関は零になります。

## 3. 位相を与えて対を消滅させる

基礎径方向周波数 $\omega_1>0$ のモードの位相を考えます。原論文では消滅側の源をアフィンパラメータで $1/(s\omega_1)$ ずらし、一粒子に $e^{-ik/s}$ を与える位相回転を選びます。二粒子には位相が二回掛かります。

有限支持占有数列 $n=(n_k)$ の基底に対し

$$
U_s|n\rangle=\exp\left(-\frac{i}{s}\sum_k kn_k\right)|n\rangle
$$

と定めます。各基底の位相の絶対値は1で、逆位相の写像もあるため、有限線形包から完備化にユニタリに延長できます。真空の位相は1です。

複素数 $z$ に対し $|z|\le1$ で級数

$$
\operatorname{Li}_2(z)=\sum_{k=1}^\infty\frac{z^k}{k^2}
$$

を定めます。これは二重対数関数（dilogarithm）と呼ばれます。絶対値は $\sum k^{-2}$ で抑えられるので、単位円上でもこの定義を使えます。

<a id="prop-aqg36-pair-amplitude"></a>

<!-- formal-statement-start -->
> **命題（位相回転した対生成・消滅振幅）**
> $s>0$、上の中心化ベクトル $\xi_N$ と位相回転 $U_s$ に対し

$$
F_N(s)=\langle\xi_N,U_s\xi_N\rangle
=\frac{1}{2s^2}\sum_{k=1}^N\frac{e^{-2ik/s}}{k^2}.
$$

> その無限切断の極限と誤差は

$$
F(s)=\frac{\operatorname{Li}_2(e^{-2i/s})}{2s^2},
\qquad
|F(s)-F_N(s)|\le\frac{1}{2s^2N}
$$

> である。状態和は絶対収束する。
<!-- formal-statement-end -->

### 証明の見取り図

二粒子励起ベクトルの成分と位相回転の対角表示を掛け合わせ、正規直交性で異なるモードの交差項を消します。

<!-- proof-start -->
### 証明

[二粒子励起ベクトルのノルム](#prop-aqg36-pair-vector)の式を代入します。$|2_k\rangle$ の占有数は $n_k=2$ で他は零なので $U_s|2_k\rangle=e^{-2ik/s}|2_k\rangle$ です。従って

$$
F_N(s)
=2\sum_{j,k=1}^N v_jv_k e^{-2ik/s}\langle2_j|2_k\rangle
=2\sum_{k=1}^N v_k^2e^{-2ik/s}.
$$

$v_k=1/(2sk)$ を代入すれば有限和が得られます。[単一切断の絶対収束](../AQG35/index.md#prop-aqg35-single-cut)の有限ノルム条件は、前節のノルム評価と $U_s$ のユニタリ性により成立します。ここでは直接にも各項の絶対値を $1/(2s^2k^2)$ と計算できます。その尾部は $1/(2s^2N)$ 以下です。二重対数関数の定義を代入して結論になります。
<!-- proof-end -->

二つのWick収縮の意味を位相からも確認します。一モードで $q_k'=U_s^*q_kU_s$ と置くと、占有数を一つ減らす作用と一つ増やす作用にはそれぞれ逆向きの位相が掛かります。

$$
q_k'=\sqrt{v_k}(e^{-ik/s}a_k+e^{ik/s}a_k^\dagger).
$$

従って $\langle\Omega,q_k'q_k\Omega\rangle=v_ke^{-ik/s}$ です。四つの座標を二つずつ組にする方法は三通りあり、同じ挿入内の組は平均の積として差し引かれます。残る二通りはともに二つの挿入をまたぐ組で、その寄与は $(v_ke^{-ik/s})^2$ ずつです。連結相関は $2v_k^2e^{-2ik/s}$ となり、上の直接計算とも一致します。

これは原論文の式(4.33)の位相・係数です。$s$ が固定なら、径方向の任意に短い波長まで含めたこの振幅が有限であることが分かります。

## 4. 先に摂動展開すると何が壊れるか

面積と $\hbar$ を固定して $t=1/s=4G_N\hbar/\mathscr A$ と置きます。$t\to0^+$ は $G_N\to0^+$ に対応します。有限切断の式は

$$
f_N(t)=\frac{t^2}{2}\sum_{k=1}^N\frac{e^{-2ikt}}{k^2}.
$$

以下で $O(t^a)$ は、十分小さい正の $t$ に対して絶対値が定数倍の $t^a$ 以下となる誤差を表します。添字 $N$ を付けた $O_N$ では定数が切断数に依存してよいとします。

有限個の指数関数ならTaylor展開できます。しかし無限和で同じ操作ができるとは限りません。以下の $f_N'''(0)$ は切断数 $N$ を固定したまま、実変数 $t$ に関する三階の常微分 $d^3 f_N/dt^3$ を $t=0$ で評価したものです。有限和の式は $t=0$ を含む実数全体で定義できます。

<a id="prop-aqg36-nonuniform-expansion"></a>

<!-- formal-statement-start -->
> **命題（摂動係数の発散と非解析的な補正）**
> $f_N$ を上の有限和、$f(t)=\lim_{N\to\infty}f_N(t)$ とする。固定 $N$ における三次のTaylor係数は

$$
\frac{f_N'''(0)}{3!}=-i\sum_{k=1}^N\frac1k.
$$

> 一方、$t\to0^+$ での無限和は

$$
f(t)=\frac{t^2}{2}\sum_{k=1}^\infty\frac1{k^2}
-it^3\log(1/t)+O(t^3)
$$

> を満たす。従って無限和には有限な三次Taylor係数が存在しない。
<!-- formal-statement-end -->

### 証明の見取り図

有限和での三次係数は指数関数の一次項から出ます。無限和では、位相が小さい範囲と位相が小さいとはいえない範囲を $k\approx1/t$ で分離します。大きい $k$ の尾部も誤差に含めます。

<!-- proof-start -->
### 証明

固定 $k$ で $e^{-2ikt}=1-2ikt+O(t^2)$ です。固定 $N$ なら和は有限なので

$$
f_N(t)=\frac{t^2}{2}\sum_{k=1}^N k^{-2}
-it^3\sum_{k=1}^N k^{-1}+O_N(t^4).
$$

調和和は $\log(N+1)\le\sum_{k=1}^N 1/k\le1+\log N$ と積分比較できるので三次係数は発散します。

次に無限和を調べます。$0<t<1/2$ として $K=\lfloor 1/t\rfloor$ と置きます。実数 $u$ に対して $|e^{-iu}-1+iu|\le u^2/2$ が成り立ちます。実変数 $u$ に関して二階微分は $-e^{-iu}$ です。積分形のTaylor剰余を使うと

$$
e^{-iu}-1+iu=-\int_0^u(u-v)e^{-iv}\,dv.
$$

絶対値を取れば、$u\ge0$ では $\int_0^u(u-v)\,dv=u^2/2$ です。$u<0$ の場合も積分の向きを反転させると同じ上界が得られます。

$k\le K$ で $u=2kt$ を代入すると

$$
\left|\sum_{k=1}^K\frac{e^{-2ikt}-1+2ikt}{k^2}\right|
\le 2Kt^2\le2t.
$$

残りの項は $|e^{-2ikt}-1|\le2$ から

$$
\left|\sum_{k>K}\frac{e^{-2ikt}-1}{k^2}\right|
\le\frac2K\le4t.
$$

最後の不等式は $K\ge1/(2t)$ によります。従って

$$
\sum_{k=1}^\infty\frac{e^{-2ikt}-1}{k^2}
=-2it\sum_{k=1}^K\frac1k+O(t)
=-2it\log(1/t)+O(t).
$$

二番目の等号では積分比較と $1/(2t)\le K\le1/t$ を使っています。全体に $t^2/2$ を掛ければ無限和の式が得られます。二次の項を除いた差を $t^3$ で割ると虚部は $-\log(1/t)+O(1)$ で発散するため、有限な三次Taylor係数はありません。
<!-- proof-end -->

式(4.34)の係数は $-i/s^3$ と調和和の積です。無限和の先の結果では、その調和和に相当する大きさが $\log s$ になります。展開する前の絶対収束は、展開後の各係数の絶対収束を保証しません。

## 5. この計算で残る問題

中心化しないベクトル $B_N\Omega$ の真空成分は $\sum_{k=1}^N v_k$ であり、これは発散します。中心化したベクトルのノルム収束と、非有界演算子 $B_N$ 自体の収束を区別する必要があります。

この振幅は特定のGaussian状態、偏極、角調和関数、挿入、位相の選択のもとでの有限な結果です。他の挿入や全角モードの和、一般の物理状態空間の存在をこの計算だけから結論づけることはできません。次講では重力時計の作用素と、その許されるスペクトルを考えます。

## 6. 演習

<a id="ex-aqg36-a01"></a>

### 演習 AQG36-A1：一モードの分散
- Level: A
- 問題: $s=2,k=3$ のとき $v_k$ と二粒子生成係数を求めよ。

<!-- solution-start -->
**詳細解答。** $v_3=1/(2\cdot2\cdot3)=1/12$ です。[二粒子励起ベクトルのノルム](#prop-aqg36-pair-vector)から生成係数は $\sqrt2\,v_3=\sqrt2/12$ で、ノルム二乗は $2/144=1/72$ です。
<!-- solution-end -->

<a id="ex-aqg36-a02"></a>

### 演習 AQG36-A2：粒子数による位相
- Level: A
- 問題: $s=4$ でモード3に二粒子、モード5に一粒子ある状態に $U_s$ を作用させよ。

<!-- solution-start -->
**詳細解答。** 指数の和は $3\cdot2+5\cdot1=11$ です。従って位相は $e^{-11i/4}$ です。絶対値は1なのでノルムは不変です。
<!-- solution-end -->

<a id="ex-aqg36-a03"></a>

### 演習 AQG36-A3：有限和の誤差
- Level: A
- 問題: $s=2,N=100$ で振幅の尾部誤差の上界を求めよ。

<!-- solution-start -->
**詳細解答。** [位相回転した対生成・消滅振幅](#prop-aqg36-pair-amplitude)から $1/(2\cdot 2^2\cdot100)=1/800$ 以下です。
<!-- solution-end -->

<a id="ex-aqg36-a04"></a>

### 演習 AQG36-A4：中心化の役割
- Level: A
- 問題: 一モードの分散 $v$ に対して $q^2\Omega$ と $(q^2-vI)\Omega$ のノルム二乗を比べよ。

<!-- solution-start -->
**詳細解答。** [二粒子励起の計算](#prop-aqg36-pair-vector)から前者は $v\Omega+\sqrt2v|2\rangle$ です。直交性によりノルム二乗は $v^2+2v^2=3v^2$ になります。後者は真空成分が消えるので $2v^2$ です。
<!-- solution-end -->

<a id="ex-aqg36-b01"></a>

### 演習 AQG36-B1：三次係数の検算
- Level: B
- 問題: $N=3$ で $f_N(t)$ の二次・三次Taylor係数を求めよ。

<!-- solution-start -->
**詳細解答。** [摂動係数の発散と非解析的な補正](#prop-aqg36-nonuniform-expansion)の有限和の展開を使い、$e^{-2ikt}=1-2ikt+O(t^2)$ を代入します。二次は $(1+1/4+1/9)/2=49/72$ です。三次は $-i(1+1/2+1/3)=-11i/6$ です。
<!-- solution-end -->

<a id="ex-aqg36-b02"></a>

### 演習 AQG36-B2：別のモード幅
- Level: B
- 問題: $v_k=c/k^p$（$c>0,p>0$）と変更する。中心化した励起ベクトルがノルム収束するための必要十分条件を求めよ。

<!-- solution-start -->
**詳細解答。** [二粒子励起の計算](#prop-aqg36-pair-vector)の直交性は幅を変更しても成立します。尾部ノルム二乗は $2c^2\sum_{k=N+1}^M k^{-2p}$ です。$\int_1^\infty x^{-2p}dx$ は $2p>1$ のとき有限で、それ以外は発散します。単調減少関数の積分比較により級数も同じ条件です。従って $p>1/2$ が必要十分です。
<!-- solution-end -->

<a id="ex-aqg36-b03"></a>

### 演習 AQG36-B3：中心化しない極限
- Level: B
- 問題: 元の分散 $v_k=1/(2sk)$ に対し $\|B_N\Omega\|^2$ を求め、発散を示せ。

<!-- solution-start -->
**詳細解答。** $B_N\Omega=\xi_N+(\sum_{k=1}^N v_k)\Omega$ で $\xi_N$ は真空と直交します。従って

$$
\|B_N\Omega\|^2
=\frac1{2s^2}\sum_{k=1}^N k^{-2}
+\frac1{4s^2}\left(\sum_{k=1}^N k^{-1}\right)^2.
$$

第二項は $\log^2(N+1)/(4s^2)$ 以上なので発散します。中心化によって除いた成分が原因です。
<!-- solution-end -->

<a id="ex-aqg36-c01"></a>

### 演習 AQG36-C1：別の位相と極限交換
- Level: C
- 問題: 実数 $\alpha\ne0$ とし $g_N(t)=t^2\sum_{k=1}^N e^{-i\alpha kt}/(2k^2)$ と定める。有限和の三次係数を求め、無限和で $t^3\log(1/t)$ の係数を導け。

<!-- solution-start -->
**詳細解答。** 固定 $N$ の指数の一次項は $-i\alpha kt$ なので三次係数は $-i\alpha\sum_{k=1}^N k^{-1}/2$ です。[摂動係数の発散と非解析的な補正](#prop-aqg36-nonuniform-expansion)と同じ分割を具体的に適用します。$K=\lfloor1/t\rfloor$ とすると

$$
\left|\sum_{k=1}^K\frac{e^{-i\alpha kt}-1+i\alpha kt}{k^2}\right|
\le\frac{\alpha^2t^2K}{2}\le\frac{\alpha^2t}{2}.
$$

$k>K$ の差は絶対値の和が $2/K\le4t$ です。従って無限和から定数項を除いた差は

$$
-i\alpha t\sum_{k=1}^K k^{-1}+O(t)
=-i\alpha t\log(1/t)+O(t).
$$

$t^2/2$ を掛けると $t^3\log(1/t)$ の係数は $-i\alpha/2$ です。$\alpha=2$ なら本文の結果に戻ります。どの非零の固定 $\alpha$ でも三次の有限Taylor係数は得られません。
<!-- solution-end -->
