# FFT13 フィードバックの時間展開と有限Fourier変換の頑健下界

[二入力線形回路](../FFT5/index.md#def-fft5-binary-linear-circuit) では、計算した値を後のゲートから使いました。今回は逆に後の状態を参照する連立方程式まで許します。それでも [独立リストの階数損失と非零成分の同時評価](../FFT12/index.md#lem-fft12-batch-quotient) を使えば、独立な Fourier 変換を混ぜて計算する場合の下界が得られます。

核心は一つの状態を時間方向に複製し、時間方向の写像を階数1だけ変えて長い依存経路を消すことです。時間は補助座標であり、実際の計算時間ではありません。対数はすべて底2とします。

## 1. 連立方程式としての回路

体 $k$、入力数 $h\ge1$、状態数 $s\ge0$ を固定し、入力を列ベクトル $x\in k^h$、途中の値を $v\in k^s$ とします。各状態を定める式の右辺に他の状態を置ける仕組みをフィードバックと呼びます。例えば有理数体上の $v_1=x_1+v_2/2,\ v_2=v_1/2+x_2$ では互いを参照します。どの入力に対しても解が一意なら、二つの入力に対する状態の線形結合が、入力の同じ線形結合に対する連立方程式を満たします。一意性によりそれがその入力の状態になるため、入力から状態への写像も、状態や入力を固定係数で読み出す出力への写像も線形です。標準基底でこの出力写像を表した行列を伝達行列と呼びます。

<a id="def-fft13-feedback"></a>

<!-- formal-statement-start -->
> **定義（二入力フィードバック線形系）**
>
> 体 $k$、整数 $h\ge1,\ s\ge0$ に対し、各状態 $v_i$ を入力または状態の高々二つの固定係数による線形結合で指定し、各入力 $x\in k^h$ に対して全状態が一意に定まるとする（状態数が零の場合は空の状態列が一意に定まる）。$h$ 個の出力はそれぞれ零、入力一つの定数倍、または状態一つの定数倍とする。この系を二入力フィードバック線形系と呼ぶ。
>
> 入力から出力への行列を伝達行列と呼び、高々 $s$ 状態の系が与える伝達行列の集合を $\mathcal C_s(h;k)$ と書く。
<!-- formal-statement-end -->

<!-- definition-example-start: def-fft13-feedback -->
**定義の確認**

$k=\mathbb Q,\ h=s=2$ として上の例に出力 $y=(v_1,2v_2)^{\mathsf T}$ を付けます。各状態は二項、出力はそれぞれ一つの状態の定数倍です。一つ目の式に二つ目を代入すると

$$
\frac34v_1=x_1+\frac12x_2,\qquad
v_1=\frac43x_1+\frac23x_2.
$$

したがって

$$
v_2=\frac23x_1+\frac43x_2,\qquad
y=\begin{pmatrix}4/3&2/3\\4/3&8/3\end{pmatrix}x.
$$

元の二式に戻すと、右辺はそれぞれ
$$
x_1+\tfrac12v_2=\tfrac43x_1+\tfrac23x_2,\qquad
\tfrac12v_1+x_2=\tfrac23x_1+\tfrac43x_2
$$
となり、求めた状態と一致します。出力の第2成分は $2v_2$ なので、伝達行列の第2行は $v_2$ の係数を2倍したものです。$3/4\ne0$ なので解はすべての入力について一意であり、この行列は $\mathcal C_2(2;\mathbb Q)$ に属します。
<!-- definition-example-end -->

各状態の式における $v_j$ の係数を $C_{ij}$、入力 $x_\ell$ の係数を $A_{i\ell}$ とします。同じ値を二度選んだときは係数を足し、使わない値の係数は零です。標準基底の行列表現では第 $i$ 成分が
$$
v_i=\sum_{j=1}^s C_{ij}v_j+\sum_{\ell=1}^h A_{i\ell}x_\ell
$$
なので、全式をまとめると $v=Cv+Ax$ と書けます。$C$ は $s\times s$、$A$ は $s\times h$ で、横に並べた $[C\ A]$ の各行は非零成分を高々二つ持ちます。出力の選択を $y=Ev+Fx$ と書けば、$E$ は $h\times s$、$F$ は $h\times h$ で $[E\ F]$ の各行は高々一つの非零成分を持ちます。

<a id="prop-fft13-transfer"></a>

<!-- formal-statement-start -->
> **命題（一意解と伝達行列）**
>
> 体 $k$ 上で $v=Cv+Ax$、$y=Ev+Fx$ とし、整数 $h\ge1,s\ge0$ に対して $C\in k^{s\times s}, A\in k^{s\times h}, E\in k^{h\times s}, F\in k^{h\times h}$ とする。すべての $x\in k^h$ に対し状態が一意に定まることは $I_s-C$ が可逆であることと同値であり、そのとき伝達行列は
>
$$
M=E(I_s-C)^{-1}A+F
$$
>
> である。$s=0$ の場合は状態を介する項を零と解釈する。
<!-- formal-statement-end -->

### 証明の見取り図

入力零の解の一意性だけで、係数行列の核が零だと分かります。

<!-- proof-start -->
### 証明

$x=0$ なら $(I_s-C)v=0$ であり、$v=0$ は解です。一意性により核は零です。正方行列なので階数は $s$、従って可逆です。逆に可逆なら任意の入力について

$$
v=(I_s-C)^{-1}Ax
$$

が存在し、同じ式が全解に必要なので一意です。出力式に代入すれば $y=(E(I_s-C)^{-1}A+F)x$ です。
<!-- proof-end -->

$s\ge1$ の非巡回回路では $C$ を厳密な下三角行列にできます。$C^s=0$ であるため $I_s-C$ の逆行列は $I_s+C+\cdots+C^{s-1}$ です。一方、$v=v+x$ は $x\ne0$ で解がなく、$x=0$ では一意でないので許されません。

## 2. 時間方向の写像を作る

$d\ge1$ 個の時間座標を持つ空間 $k^d$ で、標準基底を $e_1,\ldots,e_d$ とします。$D e_i=e_{i+1}$（$i<d$）、$De_d=0$ とし、$R=I_d+D$ とおきます。ある冪が零になる写像を冪零と呼びます。$D^d=0$ ですが、$R$ は標準基底で対角が1の下三角行列なので可逆です。ここで $R$ を階数1だけ変えて冪零にします。

<a id="lem-fft13-shift"></a>

<!-- formal-statement-start -->
> **補題（階数一の変更による冪零化）**
>
> 任意の体 $k$、整数 $d\ge1$ を取り、$k^d$ の標準基底を $e_1,\ldots,e_d$ とする。写像 $D$ を次で定める。

$$
De_i=e_{i+1}\ (1\le i<d),\qquad De_d=0.
$$

> $R=I_d+D$ とすると、次を満たす写像 $R_0:k^d\to k^d$ が存在する。

$$
R_0^d=0,\qquad \operatorname{rank}(R-R_0)=1.
$$
<!-- formal-statement-end -->

### 証明の見取り図

標準基底のまま対角成分を消すのではなく、$R$ の反復で作った基底の最後の像だけを変えます。

<!-- proof-start -->
### 証明

$j=1,\ldots,d$ に対して $b_j=R^{j-1}e_1$ とおきます。二項展開から

$$
b_j=\sum_{i=0}^{j-1}\binom{j-1}{i}e_{i+1}.
$$

第 $j$ 成分は1、第 $j$ 成分より下は零なので、列を並べた基底行列は対角が1の上三角行列です。標数によらず可逆です。

$R_0b_j=b_{j+1}$（$j<d$）、$R_0b_d=0$ と定めます。どの基底ベクトルも高々 $d$ 回作用させると零になるので $R_0^d=0$ です。また $j<d$ では $Rb_j=b_{j+1}$ なので差は零、最後の基底だけ

$$
(R-R_0)b_d=Rb_d\ne0
$$

です。$R$ は対角1の三角行列で可逆なので右辺は非零です。差の像はこの一本が張る空間で、階数は1です。
<!-- proof-end -->

[階数一の変更による冪零化](#lem-fft13-shift) を $d=2$ で実行すると、$b_1=e_1,\ b_2=e_1+e_2$ です。$R_0 e_1=e_1+e_2$、$R_0(e_1+e_2)=0$ から

$$
R=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
R_0=\begin{pmatrix}1&-1\\1&-1\end{pmatrix}.
$$

標準基底で直接掛けると
$$
R_0^2=\begin{pmatrix}0&0\\0&0\end{pmatrix},\qquad
R-R_0=\begin{pmatrix}0&1\\0&2\end{pmatrix}.
$$
差は第二列だけが非零で、その第一成分は1なので階数1です。この計算は標数2でも成立します。

## 3. 時間展開：状態数を階数に変える

行列 $P$ の非零成分の位置の集合を $\operatorname{supp}P$ と書きます。以下では行ごとの非零成分数と行列全体の非零成分数を分けます。また集合の Zariski 閉包とは、その集合上で消えるすべての多項式の共通零点集合です（[階数を保つ商写像の存在](../FFT12/index.md#lem-fft12-closed-quotient) で扱った閉包と同じです）。代数閉体とは、その体上の任意の非定数一変数多項式が根を持つ体です。特に有限体 $k$ では多項式 $\prod_{a\in k}(X-a)-1$ が根を持たないので、代数閉体は無限体です。

<a id="lem-fft13-time-expansion"></a>

<!-- formal-statement-start -->
> **補題（フィードバック系の時間展開）**
>
> 代数閉体 $k$、整数 $h,d\ge1,\ s\ge0$、二入力フィードバック線形系の伝達行列 $M\in\mathcal C_s(h;k)$ に対して、$I_d\otimes M$ は $k^{dh\times dh}$ 内の集合
>
$$
\{B+P:\operatorname{rank}B\le s,\
 \forall i,\ |\{j:P_{ij}\ne0\}|\le d2^{d-1}\}
$$
>
> の Zariski 閉包に属する。
<!-- formal-statement-end -->

### 証明の見取り図

各入力・状態に $d$ 個の時間値を付けます。写像 $R$ を使うと各時間に元の伝達行列が現れます。$R_0$ に替えると依存経路が短くなるため、一行の非零成分が少なくなります。二つの伝達行列の差は状態数以下の階数です。最後に時間の混合を退化で消します。

<!-- proof-start -->
### 証明

状態が $s$ 未満なら零を計算する状態を追加します。$s=0$ なら $M=F$ の各行は高々一つの非零成分なので結論が直ちに成立します。以下 $s\ge1$ とします。

[一意解と伝達行列](#prop-fft13-transfer) の行列 $C,A,E,F$ を固定します。[文字表のKronecker積表示](../FFT2/index.md#thm-fft2-character-table-product) で用いた行列のKronecker積の成分規則を使います。例えば $(C\otimes I_d)_{(a,i),(b,j)}=C_{ab}(I_d)_{ij}$ で、$a,b$ は状態番号、$i,j$ は時間番号です。入力・状態・出力のそれぞれで元の番号を先、時間番号を後に並べ、

$$
C'=C\otimes I_d,\quad A'=A\otimes I_d,\quad
E'=E\otimes I_d,\quad F'=F\otimes I_d
$$

とします。$C'$ は $sd\times sd$、$A'$ は $sd\times hd$、$E'$ は $hd\times sd$、$F'$ は $hd\times hd$ です。時間写像 $S$ を各状態の計算直後に作用させる行列は $Z_S=I_s\otimes S$ です。入力から状態への $sd\times hd$ 行列を $V_S$ とすれば

$$
V_S=Z_S(C'V_S+A'),\qquad M_S=E'V_S+F'
$$

です。

まず $S=R$ とします。時間番号を先に並べ替えると、同じ状態・時間の組を $(a,i)$ から $(i,a)$ の順で番号付けするだけです。対応する成分は
$$
(C\otimes R)_{(a,i),(b,j)}
=C_{ab}R_{ij}
=R_{ij}C_{ab}
=(R\otimes C)_{(i,a),(j,b)}.
$$

従って $Z_RC'=C\otimes R$ は時間番号を先にすると $R\otimes C$ になります。

$R$ は下三角で対角が1なので、$I_{sd}-Z_RC'$ の対角ブロックはすべて $I_s-C$ です。各時間を順に解けるため可逆です。

$V_R$ と $M_R$ は時間について下三角ブロック行列になり、その対角はそれぞれ $(I_s-C)^{-1}A$ と $M$ です。実際、時間番号を先に並べた連立式の第 $(i,j)$ ブロックは

$$
V_{ij}=\sum_{\ell\le i}R_{i\ell}C V_{\ell j}+R_{ij}A.
$$

$i<j$ では $R_{ij}=0$ かつ既に解いた $V_{\ell j}=0$（$\ell<i$）なので $(I_s-C)V_{ij}=0$、従って $V_{ij}=0$ です。$i=j$ ではそれらの項が消えて $(I_s-C)V_{ii}=A$。出力の対角に $E,F$ を適用すると $E(I_s-C)^{-1}A+F=M$ となります。

次に [階数一の変更による冪零化](#lem-fft13-shift) の $S=R_0$ を使います。$Z_{R_0}C'=C\otimes R_0$ なので、その $d$ 乗は $C^d\otimes R_0^d=0$。従って

$$
V_{R_0}=\sum_{j=0}^{d-1}
(C\otimes R_0)^j(A\otimes R_0)
=\sum_{j=0}^{d-2}C^jA\otimes R_0^{j+1}.
$$

$d=1$ の右端は空和（零）です。二つの連立式を引き、$V_R$ を含む項を左へ移すと

$$
\begin{aligned}
V_R-V_{R_0}
&=Z_RC'(V_R-V_{R_0})\\
&\quad+(Z_R-Z_{R_0})(C'V_{R_0}+A'),\\
(I_{sd}-Z_RC')(V_R-V_{R_0})
&=(Z_R-Z_{R_0})(C'V_{R_0}+A').
\end{aligned}
$$

$Z_R-Z_{R_0}=I_s\otimes(R-R_0)$ は階数1のブロックを $s$ 個持つので階数 $s$ です。左の可逆行列を逆に掛けても階数は変わらず、右からの積では増えません。従って

$$
\operatorname{rank}(M_R-M_{R_0})
=\operatorname{rank}(E'(V_R-V_{R_0}))\le s.
$$

次に $M_{R_0}$ の一行を調べます。出力が入力の直接読出しなら非零成分は高々一つです。状態の読出しなら、各状態を定める式を高々二本の枝に展開します。

状態を $q$ 回経由した入力の寄与には $R_0^q$ が掛かるため、$q\ge d$ では零です。実際、上の有限和の第 $j$ 項は $j+1$ 個の状態を経由する経路に対応します。

読出し元の状態を根として、各状態からその式の高々二つの参照先へ枝を伸ばし、入力に着いたらそこで止めます。深さ $d-1$ でまだ状態ならそれより先の寄与は零なので打ち切ります。

深さ0で葉は高々1個、深さを1増やすと各枝の先の葉は高々2倍です。従って深さ $d-1$ までに停止した葉は高々 $2^{d-1}$ 個です。

各葉の元の入力番号に対して $d$ 個の時間座標があるので、一行の非零成分数は高々 $d2^{d-1}$ です。複数経路が同じ入力へ到達しても非零成分数は増えません。

時間を先に並べた $M_R$ を $B+P$ と分解し、$B=M_R-M_{R_0},\ P=M_{R_0}$ とします（両方とも同じ並べ替えを施した行列）。$t\ne0$ に対して出力の第 $i$ 時間ブロックを $t^{i-1}$ 倍、入力の第 $j$ 時間ブロックを $t^{1-j}$ 倍します。この左右の対角行列は可逆なので階数と各行の非零成分数を保ちます。

$M_R$ の $(i,j)$ ブロックは $i<j$ で零、$i\ge j$ では $t^{i-j}(M_R)_{ij}$ となります。全成分は $t$ の多項式で、$t=0$ で対角ブロック $M$ だけが残ります。予算内の和で消える多項式をこの行列に合成すれば、$t\ne0$ のすべてで零です。代数閉体は無限体なので合成多項式は恒等的に零であり、$t=0$ でも零です。従って $I_d\otimes M$ は指定された Zariski 閉包に属します。
<!-- proof-end -->

例えば $d=3$ なら一行の予算は $3\cdot 2^2=12$ です。$d$ を大きくすれば一状態あたりの階数損失は時間複製数で割った値になりますが、疎な部分の予算は指数的に増えます。この競合から $d$ の選択が決まります。

## 4. 有限Fourier変換の頑健下界

$G$ が位数 $N$ の有限可換群であり、体 $K$ で $N$ の像 $N1_K$ が可逆とします。[群の指数](../FFT2/index.md#def-fft2-group-exponent) は全要素の位数の最小公倍数です。その指数を $e$ とし、位数がちょうど $e$ の1の根 $\zeta\in K$ が存在するとします。各巡回因子の位数 $n_i$ は $e$ を割るので、$\zeta^{e/n_i}$ は位数 $n_i$ の根です。

[文字表のKronecker積表示](../FFT2/index.md#thm-fft2-character-table-product) と [対称非退化双文字](../FFT9/index.md#def-fft9-bicharacter) により、巡回因子の文字を用いて対称な文字表 $H$ を選べます。

[有限可換群の文字の直交性と反転](../FFT2/index.md#thm-fft2-group-inversion) から $H^{-1}$ は $H$ の行置換と $1/N$ 倍で得られます。実際、双文字を $b(g,h)$ と書けば $b(g,h)^{-1}=b(-g,h)$ なので、逆変換の成分 $N^{-1}b(g,h)^{-1}$ は行番号 $g$ を $-g$ に置き換えた文字表を $N^{-1}$ 倍したものです。

$J$ 個の位数 $N$ の群について順変換または逆変換を直和し、これを $T$ とします。全次元は $h=JN$ です。誤差は階数の小さい行列 $B$ と非零成分数の小さい行列 $Z$ に分けます。各ブロックが独立でも、誤差や回路はブロックをまたいで構いません。

<a id="thm-fft13-robust"></a>

<!-- formal-statement-start -->
> **定理（有限Fourier変換の頑健下界）**
>
> $N\ge2,\ J\ge1$ とし、$G_1,\ldots,G_J$ は位数 $N$ の有限可換群とする。体 $K$ で $N1_K$ が可逆であり、各群の指数と同じ位数の原始1の根が $K$ に存在するとする。$T$ はこれらの群の順変換または正規化逆変換の直和、$h=JN$、$k$ は $K$ の代数閉包（$K$ を含む代数的拡大で代数閉体となるもの）とする。
>
> $N,J,G_i,K$ の選択に依存しない絶対定数 $c,\beta,\eta>0$ が存在し、非負整数 $s$ について $T$ が $k^{h\times h}$ 内の次の集合の Zariski 閉包に属するなら
>
$$
\{M+B+Z:\ M\in\mathcal C_s(h;k),\
 \operatorname{rank}B\le\beta h,\
 |\operatorname{supp}Z|\le\eta h\,2^{\sqrt{\log_2N}/8}\},
$$
>
> 次の下界が成立する。
>
$$
s\ge cJN\sqrt{\log_2 N}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

時間座標を $d\approx\sqrt{\log_2N}/8$ 個にします。大きな $N$ では [射影後の文字表リストの下界](../FFT11/index.md#lem-fft11-projected-list) が大多数のブロックに残るのに、疎な行からの上界はそれより小さくなります。小さな $N$ では漸近評価を使わず、二つの互いに素な列集合の部分行列の階数を調べます。

<!-- proof-start -->
### 証明

**1. 文字表への正規化と予算の変換。**

行・列の置換と非零スカラーによる行・列の拡大縮小は状態数を増やしません。入力側の係数は各状態を定める式や直接読出しの係数へ、出力側の係数は読出しへ吸収でき、逆操作も可能です。階数と非零成分数も保存されます。これらは可逆線形写像なので Zariski 閉包にも適用できます。従って対称文字表 $H_j$ の直和に帰着します。

$m=\log_2N,\ d=\lceil\sqrt m/8\rceil,\ H_d=dh$ とします（$H_d$ は次元を表す整数で、文字表ではありません）。まず実際の和 $W=M+B+Z$ を取り、[フィードバック系の時間展開](#lem-fft13-time-expansion) を適用します。$I_d\otimes M$ は階数 $s$、各行の非零成分数 $d2^{d-1}$ 以下の和の閉包に入ります。$I_d\otimes B$ は階数が高々 $d\lfloor\beta h\rfloor$、$I_d\otimes Z$ は非零成分数が高々 $d\lfloor\eta h2^{\sqrt m/8}\rfloor$ です。

この和を転置し、左に単位行列を付けるアフィン写像を使います。

$$
W\longmapsto [I_{H_d}\ (I_d\otimes W)^{\mathsf T}].
$$

低階数部分には零の左半分を、疎な部分には単位行列を付けます。転置しても総非零成分数は保存されます。階数と総非零成分の予算は

$$
\begin{aligned}
r&=s+d\lfloor\beta h\rfloor,\\
b&=H_d(1+d2^{d-1})
   +d\lfloor\eta h2^{\sqrt m/8}\rfloor.
\end{aligned}
$$

閉包を扱う際、任意の多項式写像 $f$ に対し

$$
f(\overline X)\subseteq\overline{f(X)}
$$

が成立します。実際、$f(X)$ 上で消える多項式を $f$ と合成すると $X$ 上で消え、$\overline X$ 上でも消えるからです。

これを固定した $B,Z$ の加算と上のアフィン写像に使えば、実際の $W$ での予算内閉包が得られます。さらに目標 $T$ はその $W$ の集合の閉包にあるので、同じ理由で目標のリストも予算内閉包に入ります。

転置後は $H_j^{\mathsf T}=H_j$ なので、列の並べ替えにより $Jd$ 個の $[I_N\ H_j]$ の直和になります。

**2. 大きい群に対する矛盾。**

$\varepsilon=2^{-100}$、$\beta=\varepsilon/400$ とします。$\eta\le1$ とし、$s\le\varepsilon H_d/400$ と仮定します。すると

$$
r\le\varepsilon H_d/200<H_d.
$$

幅1、高さ $L=3/\sqrt m$ の矩形の左上下と中心に配置する [三角形のリスト値](../FFT11/index.md#def-fft11-list-value) を $V=V_-$ とします。半周長 $\delta=(L+\sqrt{1+L^2})/2$、$p=L/\delta$ です。[独立リストの階数損失と非零成分の同時評価](../FFT12/index.md#lem-fft12-batch-quotient) を適用すると、各ブロックに正方行列 $Q_i$ が存在し

$$
\begin{aligned}
\sum_{i=1}^{Jd}(N-\operatorname{rank}Q_i)&\le r,\\
\sum_{i=1}^{Jd}V(Q_i[I_N\ H_i])&\le H_d(b/H_d)^p.
\end{aligned}
$$

ここで $H_i$ は繰り返した群の文字表です。補題の行数 $h$ と列数 $m$ に相当する値はそれぞれ $H_d$ と $2H_d$、階数予算と総非零成分数の予算はそれぞれ上で求めた $r$ と $b$ です。ここでの $m=\log_2 N$ は補題の列数とは異なります。階数損失が $\varepsilon N$ を超えるブロック数を $q$ とすると、$q>0$ の場合は
$$
q\varepsilon N<\sum_i(N-\operatorname{rank}Q_i)\le r
$$
です。従って $q\le Jd/200$（$q=0$ でも成立）です。残りは階数が $(1-\varepsilon)N$ 以上です。[射影後の文字表リストの下界](../FFT11/index.md#lem-fft11-projected-list) は絶対定数 $N_0$ 以上の全 $N$ に適用でき、各良いブロックは $1.8N$ 以上の値を持ちます。悪いブロックの値も非負なので

$$
\sum_i V(Q_i[I_N\ H_i])
\ge 1.8\frac{199}{200}H_d
=1.791H_d.
$$

一方、床関数を外し $\eta\le1$ を使うと

$$
b/H_d\le 1+d2^{d-1}+2^{\sqrt m/8}.
$$

右辺を $A_m$ と書きます。$\sqrt m/8\le d<\sqrt m/8+1$ から

$$
2^{\sqrt m/8}\le A_m
\le (d+2)2^{\sqrt m/8}.
$$

両辺の対数を $\sqrt m$ で割ると、$\log_2(d+2)/\sqrt m\to0$ なので $\log_2 A_m/\sqrt m\to1/8$。また

$$
p\sqrt m=\frac{3}{\delta}\longrightarrow6.
$$

従って

$$
\log_2(A_m^p)
=(p\sqrt m)\frac{\log_2 A_m}{\sqrt m}
\longrightarrow\frac34.
$$

$2^{3/4}<1.79$ です（四乗すると $8<1.79^4$）。ゆえにある絶対整数 $N_*\ge N_0$ 以上では $(b/H_d)^p<1.79$ となり、先の $1.791H_d$ と矛盾します。$N\ge N_*$ について

$$
s>\frac{\varepsilon H_d}{400}
\ge\frac{\varepsilon h\sqrt m}{3200}
$$

を得ました。閾値は $J$ や体によらず選べます。

**3. 小さい群を一様に処理する。**

$2\le N<N_*$ とします。各群の巡回因子分解のうち位数 $e\ge2$ の因子を一つ選び、$\ell=\lfloor e/2\rfloor$ とおきます。文字表のこの因子に対応する行指数を $0,\ldots,\ell-1$ に制限します。列は相異なる根を $\ell$ 個ずつ二組選べます（$2\ell\le e$）。各組の根を $z_1,\ldots,z_\ell$ とすれば部分行列の成分は $z_j^i$ です。行の一次結合が零なら次数 $\ell-1$ 以下の多項式が $\ell$ 個の相異なる根で消えるので零多項式です。従って両方の正方部分行列が可逆です。

残りの巡回因子についてはすべての行・列を残します。[文字表のKronecker積表示](../FFT2/index.md#thm-fft2-character-table-product) により二つの部分行列はそれぞれ $V_a\otimes H'$（$a=1,2$）です。

$V_a$ は上の $\ell$ 次可逆行列です。$H'$ は残りの因子の $N/e$ 次文字表で、[有限可換群の文字の直交性と反転](../FFT2/index.md#thm-fft2-group-inversion) より可逆です。残りの因子がない場合は $H'=(1)$ とします。

逆行列の候補を掛けると
$$
(V_a\otimes H')(V_a^{-1}\otimes(H')^{-1})
=I_\ell\otimes I_{N/e}=I_{\ell N/e}.
$$
従って選んだ $\ell N/e$ 行はそれぞれの列集合上で独立です。

$\ell\ge e/3$（偶数なら $e/2$、奇数なら $(e-1)/2$ で $e\ge3$）です。群ごとの集合を直和して共通の行集合 $U$ と互いに素な列集合 $L_1,L_2$ を得ます。

$$
u=|U|\ge h/3,\qquad
\operatorname{rank}T[U,L_1]=\operatorname{rank}T[U,L_2]=u.
$$

[一意解と伝達行列](#prop-fft13-transfer) から実際の回路の $M$ は $E(I_s-C)^{-1}A+F$ と書けます。各行の $F$ は高々一つの非零成分なので、互いに素な $L_1,L_2$ の少なくとも片方で零です。従って一方の共通列集合 $L_a$ と $U$ の部分集合 $U'$ が存在し、

$$
|U'|\ge\lceil u/2\rceil,\qquad F[U',L_a]=0.
$$

この部分行列では状態を経由する項だけが残るため階数は高々 $s$。誤差を足すと

$$
\operatorname{rank}(M+B+Z)[U',L_a]
\le s+\lfloor\beta h\rfloor+
     \lfloor\eta h2^{\sqrt m/8}\rfloor.
$$

ここでは非零成分一つの行列は階数1以下なので $\operatorname{rank}Z\le|\operatorname{supp}Z|$ を使いました。$U'$ をちょうど $\lceil u/2\rceil$ 行に絞っても不等式は成立します。固定した部分行列の階数が整数 $r'$ 以下という条件は $(r'+1)$ 次小行列式の消滅条件で閉集合です。もし $r'$ が行数以上なら全空間です。$U',a$ の選択肢は有限個なのでその和集合も閉じています。従って目標 $T$ でもいずれかの階数条件が成立します。

$T[U,L_a]$ の行は独立なのでその部分集合の階数は $|U'|$。従って

$$
h/6\le u/2
\le s+\beta h+\eta h2^{\sqrt m/8}.
$$

$\beta<1/12$ なので、有限な範囲 $2\le N<N_*$ 全体で $\beta+\eta 2^{\sqrt m/8}\le1/12$ となるよう、正の $\eta$ を一度だけ小さくできます。例えば

$$
\eta=\min(1,(1/12-\beta)2^{-\sqrt{\log_2 N_*}/8})
$$

で十分です。これにより $s\ge h/12$。最後に

$$
c=\min(\varepsilon/3200,\ 1/(12\sqrt{\log_2 N_*}))
$$

とすれば大きい群、小さい群の双方で $s\ge c h\sqrt m$ です。
<!-- proof-end -->

## 5. 通常の回路に戻る

<a id="cor-fft13-batch-lower"></a>

<!-- formal-statement-start -->
> **系（有限Fourier変換の一括線形回路下界）**
>
> $N\ge2,\ J\ge1$、位数 $N$ の有限可換群 $G_1,\ldots,G_J$、体 $K$ を取り、$N$ が $K$ で可逆で各群の指数次の原始1の根が $K$ に存在するとする。各群の順変換または正規化逆変換の直和を $T$ とする。絶対定数 $c>0$ が存在して、二入力線形回路の最小ゲート数は
>
$$
C_K(T)\ge cJN\sqrt{\log_2N}
$$
>
> を満たす。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

最小サイズ $s=C_K(T)$ の [二入力線形回路](../FFT5/index.md#def-fft5-binary-linear-circuit) を取ります。ゲートの順に各状態を定める式を並べれば各入力で順次一意に解けます。体を $K$ の代数閉包 $k$ に拡大しても同じ順次計算が成立し、読出しも変えません。従って $T\in\mathcal C_s(JN;k)$。誤差 $B=Z=0$ を取り、[有限Fourier変換の頑健下界](#thm-fft13-robust) に代入すると主張を得ます。
<!-- proof-end -->

これは原論文 Theorem 1.1 の下界側です。$J$ 個の独立入力をまとめて一つの回路にしても成り立ちます。上界は次の講義群で構成します。

## 6. 演習

### Level A

<a id="ex-fft13-a01"></a>

#### FFT13-A01 一意解と係数
- Level: A
- ID: FFT13-A01

有理数体上で $v_1=x_1+v_2,\ v_2=2v_1+x_2$、出力 $y=(v_1,v_2)$ とする。一意解を求めよ。

<!-- solution-start -->
##### 詳細解答

[一意解と伝達行列](#prop-fft13-transfer) に従い、状態 $v_1,v_2$ の係数を各行に並べる。入力係数行列は $I_2$ なので、連立方程式は
$$
C=\begin{pmatrix}0&1\\2&0\end{pmatrix},\qquad
(I_2-C)v=x.
$$
$\det(I_2-C)=1-2=-1\ne0$ なので、任意の入力に対して一意である。代入すると $v_1=x_1+2v_1+x_2$、よって $v_1=-x_1-x_2$、$v_2=-2x_1-x_2$。伝達行列は $\begin{pmatrix}-1&-1\\-2&-1\end{pmatrix}$ である。元の二式に戻すと右辺はそれぞれ $-x_1-x_2,-2x_1-x_2$ になる。
<!-- solution-end -->

<a id="ex-fft13-a02"></a>

#### FFT13-A02 標数2の時間基底
- Level: A
- ID: FFT13-A02

$\mathbb F_2$ 上で $d=3$ とし、$De_1=e_2,De_2=e_3,De_3=0$、$R=I+D$ とする。$b_j=R^{j-1}e_1$ を求め、基底であることを示せ。

<!-- solution-start -->
##### 詳細解答

[階数一の変更による冪零化](#lem-fft13-shift) の構成から $b_1=e_1,\ b_2=e_1+e_2$。$R^2=I+2D+D^2=I+D^2$ なので $b_3=e_1+e_3$。基底行列は
$$
\begin{pmatrix}1&1&1\\0&1&0\\0&0&1\end{pmatrix}
$$
で行列式1。標数2でも基底となる。
<!-- solution-end -->

<a id="ex-fft13-a03"></a>

#### FFT13-A03 深さと非零成分数
- Level: A
- ID: FFT13-A03

[フィードバック系の時間展開](#lem-fft13-time-expansion) の $d=4,\ h=5$ の場合、一行と行列全体の非零成分数の上界を求めよ。行列の大きさも利用してよい。

<!-- solution-start -->
##### 詳細解答

一行の経路からの上界は $4\cdot2^3=32$。行列は $dh=20$ 次なので実際には一行20以下であり、全体は $20\cdot20=400$ 以下。経路の数と相異なる入力座標の数は同じとは限らない。
<!-- solution-end -->

<a id="ex-fft13-a04"></a>

#### FFT13-A04 退化で時間混合を消す
- Level: A
- ID: FFT13-A04

$2\times2$ 行列 $M,U,V,W$ を取り、$P=\begin{pmatrix}M&0&0\\U&M&0\\V&W&M\end{pmatrix}$ とする。時間ブロックの左倍率 $(1,t,t^2)$ と右倍率 $(1,t^{-1},t^{-2})$ を適用し、$t=0$ での特殊化を求めよ。

<!-- solution-start -->
##### 詳細解答

各 $(i,j)$ ブロックには $t^{i-j}$ が掛かるので
$$
P(t)=\begin{pmatrix}M&0&0\\tU&M&0\\t^2V&tW&M\end{pmatrix}.
$$
$t\ne0$ では左右の倍率が可逆である。全成分は多項式で、$t=0$ では $I_3\otimes M$。これは [フィードバック系の時間展開](#lem-fft13-time-expansion) の退化操作である。
<!-- solution-end -->

### Level B

<a id="ex-fft13-b01"></a>

#### FFT13-B01 一状態の時間展開を実算
- Level: B
- ID: FFT13-B01

$\mathbb Q$ 上で $v=x+v/2,\ y=v$、$d=2$ とする。$R=\begin{pmatrix}1&0\\1&1\end{pmatrix}$、$R_0=\begin{pmatrix}1&-1\\1&-1\end{pmatrix}$ を用いて $M_R,M_{R_0}$ と差の階数を求めよ。

<!-- solution-start -->
##### 詳細解答

[フィードバック系の時間展開](#lem-fft13-time-expansion) の式から $M_R=(I-R/2)^{-1}R$。
$$
I-R/2=\begin{pmatrix}1/2&0\\-1/2&1/2\end{pmatrix},
\quad (I-R/2)^{-1}=\begin{pmatrix}2&0\\2&2\end{pmatrix}.
$$
右から $R$ を掛けると
$$
M_R=\begin{pmatrix}2&0\\2&2\end{pmatrix}
\begin{pmatrix}1&0\\1&1\end{pmatrix}
=\begin{pmatrix}2&0\\4&2\end{pmatrix}.
$$

$R_0^2=0$ だから $(I-R_0/2)^{-1}R_0=(I+R_0/2)R_0=R_0$。差は
$$
M_R-M_{R_0}=\begin{pmatrix}1&1\\3&3\end{pmatrix}
$$
で階数1。時間対角は元の伝達係数2である。
<!-- solution-end -->

<a id="ex-fft13-b02"></a>

#### FFT13-B02 階数損失の配分
- Level: B
- ID: FFT13-B02

$Jd=400$、$N\ge N_0$（[射影後の文字表リストの下界](../FFT11/index.md#lem-fft11-projected-list) の閾値）、$\varepsilon=2^{-100}$、$r\le\varepsilon(400N)/200$ とする。各 $Q_i$ は $N$ 次正方行列、$U_i=[I_N\ H_i]$ は対称な文字表 $H_i$ を用いたリストとする。幅1、高さ $3/\sqrt{\log_2N}$ の矩形の左上下と中心に配置するリスト値 $V_-$ を用いる。階数損失 $N-\operatorname{rank}Q_i$ の合計が $r$ 以下なら、階数が $(1-\varepsilon)N$ 未満のブロック数とリスト値の下界を求めよ。

<!-- solution-start -->
##### 詳細解答

悪いブロック数を $q$ とする。$q>0$ なら $q\varepsilon N<r\le2\varepsilon N$ なので $q<2$、従って高々1個である。$q=0$ でもこの上界は成立する。少なくとも399個に [射影後の文字表リストの下界](../FFT11/index.md#lem-fft11-projected-list) を適用でき、和は $399\cdot1.8N=718.2N$ 以上である。一般の比率評価 $1.791\cdot400N=716.4N$ より少し強い。
<!-- solution-end -->

<a id="ex-fft13-b03"></a>

#### FFT13-B03 小さい位数の二列集合
- Level: B
- ID: FFT13-B03

複素数体上の位数5の巡回群の文字表 $H_{ij}=\zeta^{ij}$（$0\le i,j<5,\ \zeta$ は原始5乗根）について行集合 $\{0,1\}$、列集合 $\{0,1\},\{2,3\}$ の部分行列の階数を確認せよ。直接読出しだけでは両方に同時に全行階数を持てない理由も示せ。

<!-- solution-start -->
##### 詳細解答

二つの部分行列は
$$
\begin{pmatrix}1&1\\1&\zeta\end{pmatrix},
\quad
\begin{pmatrix}1&1\\\zeta^2&\zeta^3\end{pmatrix}.
$$
行列式はそれぞれ $\zeta-1$ と $\zeta^2(\zeta-1)$ であり、非零なので階数2。直接読出しのみなら各出力行の非零成分は高々一つで、二つの互いに素な列集合の少なくとも一方にはその行の成分がない。従ってどちらかの部分行列には零行があり、両方が全行階数を持つことはない。これは [有限Fourier変換の頑健下界](#thm-fft13-robust) の小さい位数の議論で使う性質である。
<!-- solution-end -->

### Level C

<a id="ex-fft13-c01"></a>

#### FFT13-C01 時間幅の定数を選ぶ
- Level: C
- ID: FFT13-C01

$m\to\infty,\ a>0,\ d=\lceil a\sqrt m\rceil$、$L=3/\sqrt m$、$\delta=(L+\sqrt{1+L^2})/2,\ p=L/\delta$ とする。誤差の非零成分予算は本文と同じ指数 $\sqrt m/8$ を使う。$(1+d2^{d-1}+2^{\sqrt m/8})^p$ の極限を求め、$a=1/8$ と $a=1/4$ のどちらなら $1.791$ の下界と矛盾するか判定せよ。

<!-- solution-start -->
##### 詳細解答

$b=\max(a,1/8)$ と置く。$a\sqrt m\le d<a\sqrt m+1$ なので $d2^{d-1}\le d2^{a\sqrt m}$、また十分大きな $m$ では $d\ge2$ なので $d2^{d-1}\ge 2^{a\sqrt m}$。従って
$$
2^{b\sqrt m}\le 1+d2^{d-1}+2^{\sqrt m/8}
\le(d+2)2^{b\sqrt m}.
$$
底2の対数を取って $\sqrt m$ で割ると、下界は $b$、上界は $b+\log_2(d+2)/\sqrt m$。$d<a\sqrt m+1$ より追加項は零に収束するので、はさみうちにより極限は $b$。$\delta\to1/2$ から $p\sqrt m\to6$。よって求める極限は $2^{6b}$。$a=1/8$ では $2^{3/4}<1.791$ となるが、$a=1/4$ では $2^{3/2}>1.791$ なのでこの評価だけでは矛盾しない。[有限Fourier変換の頑健下界](#thm-fft13-robust) では時間幅を増やすと階数予算が有利になる一方、非零成分予算が不利になる。
<!-- solution-end -->

## 7. 次講への接続

本講で原論文の Lemma 3.3、Theorem 1.2 および Theorem 1.1 の下界を導きました。次講からは固定素数を基数として文字表のテンソル冪を計算する上界の構成に移ります。

## 参考文献

- OpenAI, *The logarithmic exponent of finite Fourier transforms* (2026-11-24), [§3.3–3.4 の原稿](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/quotient.tex), [定理の主張](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex)。
