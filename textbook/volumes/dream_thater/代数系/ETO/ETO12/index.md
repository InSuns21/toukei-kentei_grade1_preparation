# ETO12 高次元Weil予想の定理とDeligneの証明構造・Tate予想／RHPへの境界

[曲線のWeil境界とゼータ零点](../ETO11/index.md#thm-eto11-curve-weil) では、Jacobian の自己準同型から次数1の固有値の大きさを求めました。曲面では次数2にも大きなコホモロジー群が現れます。一般の次元で、どの次数がどの大きさの点数誤差を生むのかを知りたいのです。

以下、$p$ を素数、$a\ge1$ を整数とし、$q=p^a$、$k=\mathbb F_q$ とします。別の素数 $\ell\ne p$ を選び、$L=\mathbb Q_\ell$ とします。

$X/k$ は滑らかな幾何的連結射影多様体、$d=\dim X$、$\bar X=X_{\bar k}$ とします。

[有理 $\ell$ 進コホモロジー](../ETO8/index.md#def-eto8-adic-cohomology) を $H^i=H^i(\bar X,L)$ と略記し、その次元を $b_i=\dim_L H^i$ とします。

$A_i$ は次数 $i$ の幾何 Frobenius の作用であり、基底を選んだ場合はその行列も同じ記号で表します。

点数を $N_m=\#X(\mathbb F_{q^m})$（$m\ge1$）とし、[有限体上のゼータ関数](../ETO10/index.md#def-eto10-zeta) の変数を $t$ とします。[幾何 Frobenius と引き戻しの対応](../ETO7/index.md#thm-eto7-geometric-action) の規約を用います。

## 1. 次数を固有値の大きさに変える

[有限体ゼータの行列式表示と有理性](../ETO10/index.md#thm-eto10-rationality) では、次数 $i$ の恒等作用を $I$ として $P_i(t)=\det(I-tA_i)$ とおくと、偶数次の因子が分母、奇数次の因子が分子に現れました。代数閉包上の固有値を重複度込みで $\alpha_{ij}$（$1\le j\le b_i$）と書けば、[跡と行列式の形式的対数恒等式](../ETO10/index.md#prop-eto10-logdet) の三角化により

$$
P_i(t)=\prod_{j=1}^{b_i}(1-\alpha_{ij}t).
$$

ただし、この段階では次数が異なる固有値の絶対値は区別できません。

$\ell$ 進係数の数をそのまま複素数の絶対値で測るのではなく、有理数上代数的な固有値を取り出し、それを複素数に埋め込んで測ります。例えば $\sqrt{-5}$ の複素共役は $\pm i\sqrt5$ で、いずれも大きさが $\sqrt5$ です。このように全ての埋め込みで同じ大きさになる性質を使います。

<a id="def-eto12-pure-weight"></a>

<!-- formal-statement-start -->
> **定義（有限体Frobeniusの純粋な重み）**
>
> $q>1$ を素数冪、$w$ を整数とする。標数0の体 $L$ 上の有限次元線形空間の可逆線形作用 $A$ の固有値が全て $\mathbb Q$ 上代数的であり、各固有値 $\alpha$ と各体埋め込み $\sigma:\mathbb Q(\alpha)\hookrightarrow\mathbb C$ について
$$
|\sigma(\alpha)|=q^{w/2}
$$
> となるとき、作用は重み $w$ で純粋であるとする。零空間では条件は空虚に成立する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto12-pure-weight -->
**定義の確認**。$q=5$ とし、$L^2$ の標準基底 $e_1,e_2$ に対して $Ae_1=e_2$、$Ae_2=-5e_1$ と定めます。列を基底の像の座標とするため、この線形作用の行列は

$$
A=\begin{pmatrix}0&-5\\1&0\end{pmatrix}.
$$

基底に関する逆作用は $e_1\mapsto-e_2/5$、$e_2\mapsto e_1$ なので可逆です。代数閉包上で $Av=xv$ を満たす非零ベクトルが存在する条件は、$xI-A$ が可逆でないことです。[固有値と特性多項式の根の関係](../../../基礎科目/LA/LA4/index.md#thm-la4-eigenvalue-characteristic-root) から

$$
\det(xI-A)=\det\begin{pmatrix}x&5\\-1&x\end{pmatrix}=x^2+5.
$$

固有値はこの有理係数多項式の根なので有理数上代数的です。各体埋め込みは根を同じ方程式の根に移すため、複素数での像は $\pm i\sqrt5$ のいずれかです。絶対値はどちらも $5^{1/2}$。可逆性、代数性、全埋め込みでの大きさという三条件がそろい、重み1で純粋です。

対して標準基底をそれぞれ1倍と5倍する作用の行列 $\operatorname{diag}(1,5)$ は、可逆で行列式も同じ5です。しかし有理数の固有値1と5は絶対値が異なり、どの一つの重みでも純粋ではありません。
<!-- definition-example-end -->

この定義には半単純性（代数閉包上での対角化可能性）は含まれません。例えば標準基底での行列が

$$
\begin{pmatrix}5&1\\0&5\end{pmatrix}
$$

の作用は可逆で、固有値は5だけなので重み2です。しかし固有ベクトルの座標 $(u,v)^{\mathsf T}$ は $(A-5I)(u,v)^{\mathsf T}=(v,0)^{\mathsf T}=0$ を満たし、固有空間は一次元です。

[有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) を逆極限から有理化した作用では、$L(r)$ の幾何 Frobenius は $q^{-r}$ 倍です。従って $A$ の固有値が $\alpha$ ならねじった空間の対応する固有値は $q^{-r}\alpha$。その絶対値は

$$
q^{-r}q^{w/2}=q^{(w-2r)/2}.
$$

重みは $w-2r$ に移ります。次数と重みの違いに注意してください。ねじってもコホモロジーの次数は変わりません。

<a id="thm-eto12-deligne"></a>

<!-- formal-statement-start -->
> **定理（Deligneの純性定理）**
>
> $X$ を $\mathbb F_q$ 上の滑らかな幾何的連結射影多様体、$d=\dim X$、$\ell\nmid q$ を素数とする。$0\le i\le 2d$ に対して
$$
A_i=F^*|_{H^i(X_{\overline{\mathbb F_q}},\mathbb Q_\ell)},
\qquad P_i(t)=\det(I-tA_i)
$$
> とする。ここで $F^*$ は幾何 Frobenius の作用である。$P_i$ は整数係数で $\ell$ に依存しない。また $A_i$ は重み $i$ で純粋である。
<!-- formal-statement-end -->

引用：Deligne, *La conjecture de Weil I*, Publ. Math. IHÉS 43 (1974), 273–307, (1.6), (1.7)（[英訳](https://www.jmilne.org/math/Documents/DeligneWeilI.pdf)）。以下の第3節ではこの定理の証明構造を学びます。消滅サイクルの理論とその評価自体は同論文の外部入力です。

定理から $P_i$ の相反根（$P_i(t)$ を $\prod_j(1-\alpha_{ij}t)$ と分解したときの $\alpha_{ij}$）は絶対値 $q^{i/2}$、多項式の零点は絶対値 $q^{-i/2}$ です。両者は逆数です。

## 2. Weil予想の四つの主張

古典的な四項を区別して整理します。

| 主張 | 内容 | 根拠 |
| --- | --- | --- |
| 有理性 | $Z(X,t)$ は有理関数 | [行列式表示](../ETO10/index.md#thm-eto10-rationality) |
| 関数等式 | $t$ と $1/(q^dt)$ の変換 | [双対行列](../ETO9/index.md#prop-eto9-frobenius-dual) と下の命題 |
| Riemann予想型評価 | 相反根の大きさが次数で決まる | [Deligneの純性定理](#thm-eto12-deligne) |
| Betti数との比較 | 因子の次数がコホモロジーの次元、適切な複素持ち上げがあるとき複素側のBetti数 | 行列式、比較定理 |

最後の項については、例えば $X$ が離散付値環（非零元の付値が整数値を取り、極大イデアルが一つの一様化元で生成される局所環）上の滑らかで射影的な族の特殊ファイバーであり、剰余体が $k$、標数0の分数体が $\mathbb C$ に埋め込める場合を考えます。$\ell$ は環で可逆です。滑らか固有な族の有限係数コホモロジーが局所定数の有限層であること（Milne, *Lectures on Etale Cohomology*, v2.21, §20）と [固有射の幾何ファイバーと茎の同定](../ETO6/index.md#prop-eto6-fiber-stalk) により、厳密Hensel化した基底上で互換な各有限係数群を比較できます。逆極限と有理化を経て幾何的な特殊・一般ファイバーの $b_i$ が一致します。複素側では比較定理（Milne §21, Theorem 21.1）により特異コホモロジーの次元、すなわちBetti数に一致します。一般の正標数の $X$ に複素持ち上げがあるとは仮定できません。

### 2.1 関数等式の導出

双対性では $\alpha$ と $q^d/\alpha$ が次数 $i$ と $2d-i$ の間で対応します。これを全次数の積に移します。ここで $\chi=\sum_{i=0}^{2d}(-1)^ib_i$ はコホモロジーのEuler標数です。

<a id="prop-eto12-functional-equation"></a>

<!-- formal-statement-start -->
> **命題（高次元有限体ゼータの関数等式）**
>
> $X$ を $\mathbb F_q$ 上の滑らかな幾何的連結射影多様体、$d=\dim X$、$\ell\nmid q$ を素数とする。$\chi$ をその有理 $\ell$ 進コホモロジーのEuler標数とすると、ある符号 $\varepsilon\in\{1,-1\}$ に対して
$$
Z(X,1/(q^dt))=\varepsilon q^{d\chi/2}t^\chi Z(X,t).
$$
<!-- formal-statement-end -->

### 証明の見取り図

因子ごとに変数を置換し、双対次数の因子と単項式に分けます。二度置換すると元に戻るので、単項式の係数の絶対値も求まります。

<!-- proof-start -->
### 証明

[Frobeniusと双対行列](../ETO9/index.md#prop-eto9-frobenius-dual) により $A_{2d-i}$ は $q^d(A_i^{\mathsf T})^{-1}$ と同じ固有値を持ち、$b_{2d-i}=b_i$ です。各因子について
$$
\begin{aligned}
P_i(1/(q^dt))
&=\prod_{j=1}^{b_i}\left(1-\frac{\alpha_{ij}}{q^dt}\right)\\
&=\det(-A_i)(q^dt)^{-b_i}
\prod_{j=1}^{b_i}\left(1-\frac{q^d}{\alpha_{ij}}t\right)\\
&=\det(-A_i)(q^dt)^{-b_i}P_{2d-i}(t).
\end{aligned}
$$

$e_i=(-1)^{i+1}$ とおき、[有限体ゼータの行列式表示と有理性](../ETO10/index.md#thm-eto10-rationality) にこの式を代入します。$e_{2d-i}=e_i$、$\sum_i e_i b_i=-\chi$ なので
$$
Z(X,1/(q^dt))=D q^{d\chi} t^\chi Z(X,t),
\qquad D=\prod_i\det(-A_i)^{e_i}.
$$

$D$ は零でありません。ゼータは有理係数の有理関数なので、上の等式を $q^{d\chi}t^\chi Z(X,t)$ で割った比は有理係数の有理関数です。この比は定数 $D$ なので、極や零点を避けた有理数の $t$ で評価すれば $D\in\mathbb Q$ と分かります。この導出には純性を使いません。

$C=Dq^{d\chi}$ と置き、同じ等式で $t$ を $1/(q^dt)$ に取り替えると
$$
Z(X,t)=C(q^dt)^{-\chi}C t^\chi Z(X,t)
=C^2 q^{-d\chi} Z(X,t).
$$
定数項1のゼータは零関数ではないので $C^2=q^{d\chi}$。従って実数として $C=\varepsilon q^{d\chi/2}$ となります。
<!-- proof-end -->

曲線では $\chi=2-2g$。$d=1$ を代入すると絶対値部分は $q^{1-g}$ となり、[曲線ゼータの関数等式](../ETO11/index.md#prop-eto11-functional-equation) に合います。曲線での符号が正になるのは、次数1の交代形式を使って行列式をさらに確定できるからです。

### 2.2 点数の評価

曲線の評価を一般化するには、最高次の寄与を主要項として取り出し、残りの次数の固有値を一つずつ評価します。

<a id="cor-eto12-point-bound"></a>

<!-- formal-statement-start -->
> **系（高次元の点数誤差評価）**
>
> $X$ を $\mathbb F_q$ 上の滑らかな幾何的連結射影多様体、$d=\dim X\ge1$、$\ell\nmid q$ を素数とする。$b_i=\dim_{\mathbb Q_\ell}H^i(X_{\overline{\mathbb F_q}},\mathbb Q_\ell)$ とする。任意の整数 $m\ge1$ に対して
$$
\left|\#X(\mathbb F_{q^m})-q^{dm}\right|
\le\sum_{i=0}^{2d-1} b_i q^{im/2}.
$$
<!-- formal-statement-end -->

最高次は一点分の次元を持ち、幾何 Frobenius は $q^d$ 倍です。他の次数の寄与を絶対値で押さえれば点数の誤差が求まります。

<!-- proof-start -->
### 証明

[エタールPoincaré双対性](../ETO9/index.md#thm-eto9-duality) で最高次は $L(-d)$ であり、[Tate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) からその固有値は $q^d$ です。[有限体上のLefschetz跡公式](../ETO10/index.md#thm-eto10-trace) と [跡と行列式の形式的対数恒等式](../ETO10/index.md#prop-eto10-logdet) の三角化による跡の計算を用いると
$$
N_m=q^{dm}+\sum_{i=0}^{2d-1}(-1)^i\sum_{j=1}^{b_i}\alpha_{ij}^m.
$$
[Deligneの純性定理](#thm-eto12-deligne) により各相反根の複素絶対値は $q^{i/2}$ です。すべての根が生成する有理数上の有限拡大を一つの体として複素数体へ埋め込みます。整数 $N_m$ と $q^{dm}$ はその埋め込みで不変なので、次の三角不等式で評価できます。

$$
\begin{aligned}
|N_m-q^{dm}|&\le\sum_{i=0}^{2d-1}\sum_{j=1}^{b_i}|\alpha_{ij}|^m\\
&=\sum_{i=0}^{2d-1}b_iq^{im/2}.
\end{aligned}
$$

これが求める評価です。
<!-- proof-end -->

曲面で $b_1=b_3=0$ なら、次数0の寄与は1、次数4は $q^{2m}$ なので $|N_m-1-q^{2m}|\le b_2q^m$ とさらに絞れます。点数評価の主要項と誤差の次数は異なります。

## 3. Deligneの証明構造

曲線で使ったRosati正値性の議論は、そのまま一般の中間次数には適用できません。Deligneの1974年の証明は、次元を下げる幾何学と、直積で評価を増幅する操作を組み合わせます。

### 3.1 超平面の族を作る

射影埋め込みに対し、二つの超平面の方程式 $h_0,h_1$ の線形結合 $u h_0+v h_1=0$ を考えます。パラメータ $[u:v]$ は射影直線の点です。共通の切断 $h_0=h_1=0$ においては全ての超平面が通るので、そこをブローアップ（共通部分の周囲の方向を記録する射影的な置き換え）して族の射を得ます。

適切な埋め込みと有限体拡大の後、特異ファイバーが制御されたこのような超平面の族をLefschetz pencilとして選べます。滑らかなファイバーのコホモロジーは基底の滑らかな開部分上の局所定数層となります。[固有射の幾何ファイバーと茎の同定](../ETO6/index.md#prop-eto6-fiber-stalk) はこの見方の出発点です。

特異ファイバーに近づくと消えるコホモロジーの成分を消滅サイクルと呼びます。基底の特異点を避ける閉じた道に沿ってファイバーのコホモロジーが変換される作用（エタール基本群によるモノドロミー）を調べることで、この成分を制御します。Deligne I §§3–6 では、交代形式、モノドロミー、テンソル冪の $L$ 関数、跡公式を用いて評価に必要な補題を証明します。

滑らかなファイバーの中間次数で、消滅サイクルの張る部分空間を $E$ とします。原論文の偶数次元の全空間に対してファイバーは奇数次元なので、中間次数の [エタールcup積の基本性質](../ETO9/index.md#thm-eto9-cup) と [エタールPoincaré双対性](../ETO9/index.md#thm-eto9-duality) から交代形式が得られます。その形式で $E$ の全元と直交するベクトルの空間を $E^\perp$ と書きます。

$E\cap E^\perp$ は制限した形式で $E$ の全元と直交する退化部分です。Deligneはこの部分も処理し、後に得られる強Lefschetz定理による非退化性を前提にしません。

引用する中間結果は Deligne I (7.1) です。滑らかな幾何的既約射影多様体の次元 $D$ が偶数のとき、中間次数 $D$ の固有値 $\gamma$ は代数的で、全ての複素共役が
$$
q^{D/2-1/2}\le|\gamma|\le q^{D/2+1/2}
$$
を満たします。論文 §7 は超平面族のコホモロジーを全空間の群に組み立て、次元に関する帰納法でこの評価を得ます。この部分の完全証明には消滅サイクル、Lerayスペクトル系列（族のファイバーと基底のコホモロジーから全空間の群を段階的に求める道具）の理論が必要です。

### 3.2 直積によって評価の幅を消す

粗い評価に残った指数の誤差 $1/2$ は、直積の回数に比例しません。ここが重要です。

<a id="prop-eto12-power-trick"></a>

<!-- formal-statement-start -->
> **命題（直積による中間次数の純性の導出）**
>
> $X/\mathbb F_q$ を滑らかな幾何的連結射影多様体、$d=\dim X$ とする。全ての正の偶数 $n$ について $X^n$ の中間次数 $nd$ の固有値が代数的で、全ての複素共役が
$$
q^{nd/2-1/2}\le|\gamma|\le q^{nd/2+1/2}
$$
> を満たすと仮定する。このとき $X$ の中間次数 $d$ の作用は重み $d$ で純粋である。
<!-- formal-statement-end -->

### 証明の見取り図

固有値 $\alpha$ の $n$ 乗を $X^n$ の固有値として実現します。評価の両辺で $n$ 乗根を取ると指数の誤差が $1/(2n)$ になります。

<!-- proof-start -->
### 証明

$A_d$ の固有値 $\alpha$ に対する非零固有ベクトル $v$ を $L$ の代数閉包上で取ります。[エタールKünneth公式](../ETO9/index.md#thm-eto9-kunneth) を $n$ 回の直積に反復適用すると、$H^d(\bar X,L)^{\otimes n}$ は $H^{nd}(\bar X^n,L)$ の直和因子として現れます。この同型は幾何 Frobenius と可換です。

テンソル積の作用は $v^{\otimes n}$ を $(\alpha v)^{\otimes n}=\alpha^nv^{\otimes n}$ に移します。$v^{\otimes n}$ は、$v$ を基底の先頭に選べばテンソル積の基底元となるので零でありません。従って $\alpha^n$ は固有値です。

$n=2$ から $\alpha^2$ は代数的です。$\alpha$ は $\mathbb Q(\alpha^2)$ 上の二次方程式 $x^2-\alpha^2=0$ の根なので $\mathbb Q$ 上代数的です。

任意の埋め込み $\sigma:\mathbb Q(\alpha)\hookrightarrow\mathbb C$ を固定すると $\sigma(\alpha)^n=\sigma(\alpha^n)$ は仮定の評価を満たします。
$$
q^{nd/2-1/2}\le|\sigma(\alpha)|^n\le q^{nd/2+1/2}.
$$
正の $n$ 乗根を取れば
$$
q^{d/2-1/(2n)}\le|\sigma(\alpha)|\le q^{d/2+1/(2n)}.
$$
偶数 $n$ を無限に大きくすると両端は $q^{d/2}$ に収束するので $|\sigma(\alpha)|=q^{d/2}$ です。どの固有値・埋め込みにも成立します。
<!-- proof-end -->

$X^n$ は滑らかで射影的です。滑らかな多様体では代数閉包上の局所環が整域なので異なる既約成分は交わらず、幾何的連結性から $\bar X$ は既約です。代数閉体上では多様体の既約性は直積で保たれます（ここでの既約性はZariski位相についての性質です）。よって $X^n$ は幾何的既約です。偶数 $n$ なら次元 $nd$ も偶数です。従って (7.1) がこの命題の仮定を満たします。これが原論文 (7.3) の増幅です。

残る次数は弱Lefschetz定理（Deligne I §7、SGA 4 XIV (3.2)）を使って扱います。滑らかな超平面切断 $Y$ への制限写像は

$$
H^i(X_{\overline{\mathbb F}_q},\mathbb Q_\ell)
\longrightarrow H^i(Y_{\overline{\mathbb F}_q},\mathbb Q_\ell)
$$

について、$i<d-1$ で同型、$i=d-1$ で単射です。必要なら有限体拡大を行って切断を選びます。次数 $0<i<d$ では、次元 $d-1,d-2,\ldots,i$ の滑らかな超平面切断を順に取ります。各切断の元の次元を $e$ とすると $i\le e-1$ なので制限は単射です。最後の切断の次元は $i$ であり、その中間次数に先ほどの純性を適用できます。次数0は幾何的連結性から定数類の一次元空間であり作用は恒等です。

各単射は Frobenius と可換なので固有値は切断側の固有値に含まれます。[有限体拡大とFrobeniusの冪](../ETO7/index.md#prop-eto7-extension-power) により、拡大次数 $h$ では $q$ と $\alpha$ がそれぞれ $q^h$ と $\alpha^h$ に変わります。

$\alpha^h$ が代数的なら $\alpha$ も代数的です。任意の複素埋め込みについて、中間次数で得た評価から

$$
|\sigma(\alpha)|^h=|\sigma(\alpha^h)|=(q^h)^{i/2},
\qquad
|\sigma(\alpha)|=q^{i/2}.
$$

最後に $i>d$ では [Frobeniusと双対行列](../ETO9/index.md#prop-eto9-frobenius-dual) によって、次数 $2d-i$ の固有値 $\beta$ から対応する固有値 $q^d/\beta$ を得ます。従って

$$
\left|\sigma\left(\frac{q^d}{\beta}\right)\right|
=\frac{q^d}{q^{(2d-i)/2}}
=q^{i/2}.
$$

以上で全次数の評価が得られます。

原論文 (1.7) から (1.6) への最後の段階では、有理なゼータ関数の既約な分子・分母の根を絶対値 $q^{-i/2}$ で分類します。$q>1$ なので異なる次数の因子は互いに素です。全ての複素共役の絶対値が同じという条件は有理数上のGalois作用で保存されるため、次数ごとの因子は有理係数です。[有限体ゼータのEuler積](../ETO10/index.md#prop-eto10-euler) からゼータの展開係数は整数です。ここでFatouの補題（整数係数冪級数を表す有理関数の互いに素な整数係数分子・分母は、定数項1に正規化できる）を使います。分子と分母をそれぞれ次数別の有理係数因子に分解しても、各因子は整数係数になります。その理由を確認します。

定数項1の整数係数多項式を、定数項1の有理係数多項式 $U,V$ の積に分けたとします。分母を払って係数の最大公約数を除き、$U=u/a,\ V=v/b$ と書きます。ここで $u,v$ は整数係数で係数全体の最大公約数が1、$a,b$ は正整数です（定数項1から $u(0)=a,\ v(0)=b$）。

任意の素数 $p$ で係数を還元すると、$u,v$ はいずれも零多項式ではありません。体 $\mathbb F_p$ 上では零でない多項式の積は零ではないので、$uv$ の全係数を割る素数は存在しません。

一方、$uv/(ab)=UV$ は整数係数です。従って $ab$ は $uv$ の全係数を割ります。係数の最大公約数が1なので $ab=1$、よって $a=b=1$ です。これを各因子に適用すると整数係数性が従います。

ゼータとこの次数別分類は $\ell$ に依存しません。Fatouの補題を含むこの段階の詳細は原論文 (1.6) の直後を参照してください。

## 4. 曲面のゼータを計算する

### 4.1 射影平面

$Q=q^m$ と置きます。$\mathbb F_Q^3$ の非零ベクトルは $Q^3-1$ 本あり、一つの射影点は非零スカラー倍 $Q-1$ 本に対応します。従って
$$
N_m=\frac{Q^3-1}{Q-1}=1+Q+Q^2.
$$
[有限体上のゼータ関数](../ETO10/index.md#def-eto10-zeta) に代入して対数を取ると
$$
\log Z=-\log(1-t)-\log(1-qt)-\log(1-q^2t).
$$
よって
$$
Z(\mathbb P^2,t)=\frac1{(1-t)(1-qt)(1-q^2t)}.
$$
[Deligneの純性定理](#thm-eto12-deligne) によれば各次数の零点の円は異なるため、[行列式表示](../ETO10/index.md#thm-eto10-rationality) において次数をまたぐ約分はありません。三つの極は次数0,2,4に一つずつ、零点はないので $b_0=b_2=b_4=1$、$b_1=b_3=0$ です。$\chi=3$。ここで $t'=1/(q^2t)$ とおくと、三つの因子は

$$
\begin{aligned}
1-t'&=-\frac{1-q^2t}{q^2t},\\
1-qt'&=-\frac{1-qt}{qt},\\
1-q^2t'&=-\frac{1-t}{t}
\end{aligned}
$$

に移ります。積の倍率は $-q^{-3}t^{-3}$ なので、逆数を取れば $Z(1/(q^2t))=-q^3t^3Z(t)$ となります。

### 4.2 楕円曲線二本の積

前講の具体例と同じ $\mathbb F_5$ 上の楕円曲線 $E:y^2=x^3+x+1$ を用います。右辺の値は $x=0,\ldots,4$ で $1,3,1,1,4$。無限遠点込みで9点、跡は $a=6-9=-3$ です。[楕円曲線のゼータと点数漸化式](../ETO10/index.md#thm-eto10-elliptic) から次数1の相反根 $\alpha,\beta$ は $\alpha+\beta=-3,\alpha\beta=5$ を満たします。

$X=E\times E$ とおき、[エタールKünneth公式](../ETO9/index.md#thm-eto9-kunneth) を適用します。各因子の次数0,1,2の固有値は $1$、$\alpha,\beta$、$5$ です。積の次数 $i+j$ の固有値は両因子の積です。

| 次数 | 固有値（重複を含む） | 次元 |
| --- | --- | ---: |
| 0 | $1$ | 1 |
| 1 | $\alpha,\beta$ 各2個 | 4 |
| 2 | $\alpha^2,\beta^2,5$（5は4個） | 6 |
| 3 | $5\alpha,5\beta$ 各2個 | 4 |
| 4 | $25$ | 1 |

次数2の5の四つは、$(0,2),(2,0)$ の二つと $(1,1)$ 内の $\alpha\beta,\beta\alpha$ です。$\alpha^2+\beta^2=(-3)^2-2\cdot5=-1$、$\alpha^2\beta^2=25$ なので
$$
\begin{aligned}
P_1(t)&=(1+3t+5t^2)^2,\\
P_2(t)&=(1-5t)^4(1+t+25t^2),\\
P_3(t)&=(1+15t+125t^2)^2.
\end{aligned}
$$
[行列式表示](../ETO10/index.md#thm-eto10-rationality) は
$$
Z(X,t)=\frac{P_1(t)P_3(t)}
{(1-t)P_2(t)(1-25t)}.
$$
点数を独立に求めると $N_1=9^2=81$。拡大次数2では $E$ の点数は $1+25-(-1)=27$ なので $N_2=729$。[有限体上のLefschetz跡公式](../ETO10/index.md#thm-eto10-trace) の計算でも $s_m=\alpha^m+\beta^m$ として
$$
1-2s_m+(2\cdot5^m+s_m^2)-2\cdot5^ms_m+25^m
=(1+5^m-s_m)^2.
$$
これは積の点数と一致します。中間次数の固有値は全て絶対値5ですが、全てが数そのものとして5ではありません。

## 5. Tate予想と数体のゼータとの違い

余次元 $r$ の代数的サイクルは [エタールサイクル類写像](../ETO9/index.md#thm-eto9-cycle) によって $H^{2r}(\bar X,L(r))$ の元を与えます。$k$ 上で定義されたサイクルなら、幾何 Frobenius でねじった類は固定されます。作用 $F$ の固定部分とは、$Fv=v$ を満たすベクトルの空間、すなわち $\ker(F-I)$ です。上付きの $F=1$ はこの部分空間を取る操作を表します。固定された類がどれだけ代数的サイクルから得られるかが次の問いです。

<a id="def-eto12-tate-classes"></a>

<!-- formal-statement-start -->
> **定義（有限体上のTate類の空間）**
>
> $X/\mathbb F_q$ を滑らかな幾何的連結射影多様体、$\ell\nmid q$ を素数、$0\le r\le\dim X$ とする。$F$ を幾何 Frobenius の作用とし、次の固定部分空間を考える。
$$
T_\ell^r(X)=H^{2r}(X_{\overline{\mathbb F_q}},\mathbb Q_\ell(r))^{F=1}.
$$
> ここでは基礎体 $\mathbb F_q$ 上の固定部分を扱う。
<!-- formal-statement-end -->

<!-- definition-example-start: def-eto12-tate-classes -->
**定義の確認**。$X=\mathbb P^2_k$、$r=1$ とします。第4.1節で求めた次数2の空間は一次元で、ねじる前の作用は $q$。[有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) により、ねじった後は $q^{-1}q=1$ 倍です。

基底 $e$ を一つ取ると任意の元 $ce$ は $F(ce)=ce$ を満たすので、固定部分は一次元の空間全体です。

$k$ 上の直線のサイクル類は零ではありません。二本の異なる直線は横断的に一点で交わるため、[サイクル類写像](../ETO9/index.md#thm-eto9-cycle) から両者の類の積のトレースは1です。よって直線の類は一次元の固定部分を生成します。
<!-- definition-example-end -->

Tate予想のサイクル類に関する形は、$k$ 上の余次元 $r$ のサイクルの類の $L$ 線形包が $T_\ell^r(X)$ に等しいという主張です（Milne v2.21 §24）。ここではこの全射性の形を扱い、ゼータの極の位数との同値を一般には仮定しません。幾何 Frobenius の生成する巡回群は有限体のGalois群で稠密であり、作用の連続性からその固定部分はGalois固定部分と一致します。

[Deligneの純性定理](#thm-eto12-deligne) は $H^{2r}$ の重みを $2r$ と確定するので、ねじった後の固有値の絶対値は1です。しかし絶対値1と固有値1は違います。さらに固有値1であっても、代数的サイクルから来るという情報は絶対値の評価には含まれません。例えば $q=5$ で $\alpha=(-3+i\sqrt{11})/2$ なら $|\alpha^2/5|=1$ ですが $\alpha^2/5\ne1$（虚部が $-3\sqrt{11}/10$）です。固有値1の代数的重複度と固定空間の次元も、Jordanブロックがあると異なり得ます。

最後に $t=q^{-s}$ と置くと、次数 $i$ の因子の零点は $q^{-\operatorname{Re}s}=q^{-i/2}$、すなわち $\operatorname{Re}s=i/2$ 上にあります。奇数次ならゼータの零点、偶数次なら極です。[有限体ゼータのEuler積](../ETO10/index.md#prop-eto10-euler) は有限体の一つの $q$ に対し点数から構成されます。対して整数の素数全体を扱う Riemann ゼータでは Euler 積の因子ごとに素数が変わり、全体をここでの有限個の $P_i$ の商とする表示は得られていません。数体の RH/GRH の研究へは類比を持ち込めますが、有限体での純性定理をそのまま数体へ適用することはできません。

## 6. 演習

<a id="eto12-a1"></a>

### ETO12-A1 重みとねじり

- Level: A

$q=9$、固有値 $27i,-27i$ の作用の重みを求め、$L(2)$ でねじった固有値と重みを求めよ。

<!-- solution-start -->
**詳細解答**。[有限体Frobeniusの純粋な重み](#def-eto12-pure-weight) の条件は、代数的な二つの根の全ての複素共役で確認できる。絶対値27は $9^{3/2}$ だから重み3。[有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) により、ねじりでは $9^{-2}=1/81$ 倍され、根は $\pm i/3$、絶対値は $9^{-1/2}$。従って重みは $3-4=-1$。
<!-- solution-end -->

<a id="eto12-a2"></a>

### ETO12-A2 零点と相反根

- Level: A

$q=4$、次数3の因子 $1+64t^2$ の相反根、零点の絶対値、および $t=q^{-s}$ での実部を求めよ。

<!-- solution-start -->
**詳細解答**。零点 $t$ の逆数である相反根を $x=1/t$ として代入し、$x^2$ を掛けると

$$
0=x^2(1+64/x^2)=x^2+64.
$$

根は $\pm8i$。絶対値8は $4^{3/2}$ で [Deligneの純性定理](#thm-eto12-deligne) の大きさと一致する。零点はその逆数で絶対値 $1/8$。

$t=4^{-s}$ の絶対値を取ると

$$
4^{-\operatorname{Re}s}=1/8=4^{-3/2}
$$

となるので実部は $3/2$。
<!-- solution-end -->

<a id="eto12-a3"></a>

### ETO12-A3 曲面の点数範囲

- Level: A

$\mathbb F_7$ 上の滑らかな幾何的連結射影曲面で $b_1=b_3=0,b_2=4$ とする。$m=1,2$ の点数の範囲を求めよ。

<!-- solution-start -->
**詳細解答**。[高次元の点数誤差評価](#cor-eto12-point-bound) の証明で次数0の寄与1も主要項に入れる。$|N_m-(1+7^{2m})|\le4\cdot7^m$。$m=1$ では中心50、誤差28なので $22\le N_1\le78$。$m=2$ では中心2402、誤差196なので $2206\le N_2\le2598$。これらは必要条件であり実現性を保証しない。
<!-- solution-end -->

<a id="eto12-a4"></a>

### ETO12-A4 固定部分と重み

- Level: A

$q=5$、ある次数2の空間上の作用の行列が $\begin{pmatrix}5&1\\0&5\end{pmatrix}$ であると仮定する。この行列の重み、ねじり1の後の固有値1の重複度、固定部分の次元を求めよ。実際にこの行列が多様体から得られるとは仮定しない。

<!-- solution-start -->
**詳細解答**。固有値5は有理数で重み2。[有限体上のTate twistの作用](../ETO5/index.md#prop-eto5-frobenius-twist) により、ねじり後の行列は $\begin{pmatrix}1&1/5\\0&1\end{pmatrix}$。特性多項式は $(x-1)^2$ だから重複度2。しかし固定ベクトル $(u,v)^{\mathsf T}$ は $(F-I)(u,v)^{\mathsf T}=(v/5,0)^{\mathsf T}=0$ を満たす必要があり、$v=0$。固定部分は一次元である。[有限体上のTate類の空間](#def-eto12-tate-classes) の次元を求めるときは固有値の個数だけでなく核を計算する。
<!-- solution-end -->

<a id="eto12-b1"></a>

### ETO12-B1 双対性と純性の違い

- Level: B

$q=4,d=2$ の中間次数の可逆行列を $A=\operatorname{diag}(2,8)$、対称形式の行列を $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ とする。$A^{\mathsf T}SA$ を求め、双対性の行列条件と重み2の条件を比較せよ。

<!-- solution-start -->
**詳細解答**。行列の積を順に計算すると

$$
SA=\begin{pmatrix}0&8\\2&0\end{pmatrix},
\qquad A^{\mathsf T}SA=\begin{pmatrix}0&16\\16&0\end{pmatrix}=16S=q^dS.
$$

$S$ は標準基底で双線形形式 $B(u,v)=u^{\mathsf T}Sv$ を表す。もし $B(u,v)=0$ が全ての $v$ で成立すれば、基底ベクトルを代入して $u^{\mathsf T}S=0$ を得る。

$S^2=I$ なので $u=0$。従ってこの対称形式は非退化である。以上から [Frobeniusと双対行列](../ETO9/index.md#prop-eto9-frobenius-dual) に相当する条件は成立し、固有値も $2\cdot8=16$ で対になる。しかし重み2なら各固有値の絶対値は4のはずで、2と8は異なる。双対性だけから純性を導くことはできない。
<!-- solution-end -->

<a id="eto12-b2"></a>

### ETO12-B2 直積の増幅

- Level: B

$q=16,d=3$ とし、全ての正の偶数 $n$ について $|\alpha|^n$ が $16^{3n/2-1/2}$ と $16^{3n/2+1/2}$ の間にあるとする。$n=2$ の評価を求め、偶数 $n$ を大きくしたときの結論を導け。

<!-- solution-start -->
**詳細解答**。正の $n$ 乗根を取ると

$$
16^{3/2-1/(2n)}\le|\alpha|\le16^{3/2+1/(2n)}.
$$

$n=2$ では $16^{5/4}=32$ と $16^{7/4}=128$ が両端。偶数 $n$ を無限大にすると両端とも $16^{3/2}=64$ に収束するから $|\alpha|=64$。

[直積による中間次数の純性の導出](#prop-eto12-power-trick) では Künneth 公式がこの $\alpha^n$ を実際の中間次数の固有値として実現する。単に一つの粗い評価を累乗しただけでは誤差も累乗されるため、この結論は得られない。
<!-- solution-end -->

<a id="eto12-b3"></a>

### ETO12-B3 射影直線の積で関数等式を確かめる

- Level: B

$X=\mathbb P^1\times\mathbb P^1$ のゼータと関数等式の符号を、点数と変数置換から求めよ。

<!-- solution-start -->
**詳細解答**。射影直線はアフィン直線の $q^m$ 点と無限遠点からなるので、積の点数は

$$
N_m=(1+q^m)^2=1+2q^m+q^{2m}.
$$

[有限体上のゼータ関数](../ETO10/index.md#def-eto10-zeta) の対数に入れて各等比級数を対数に戻すと
$$
Z(t)=\frac1{(1-t)(1-qt)^2(1-q^2t)}.
$$
$D(t)$ を分母とする。$t'=1/(q^2t)$ と置くと
$$
1-t'=-\frac{1-q^2t}{q^2t},\quad
1-qt'=-\frac{1-qt}{qt},\quad
1-q^2t'=-\frac{1-t}{t}.
$$
積を取ると符号は $(-1)^4=1$、$D(t')=q^{-4}t^{-4}D(t)$。従って $Z(t')=q^4t^4Z(t)$。次数0,2,4の次元は [エタールKünneth公式](../ETO9/index.md#thm-eto9-kunneth) で1,2,1、$\chi=4$ だから [高次元有限体ゼータの関数等式](#prop-eto12-functional-equation) の係数 $q^{2\cdot4/2}$ と一致する。
<!-- solution-end -->

<a id="eto12-b4"></a>

### ETO12-B4 Tate類を生成する

- Level: B

$X=\mathbb P^1\times\mathbb P^1$ とする。両因子の $k$ 有理点 $P,Q$ から作る $D_1=P\times\mathbb P^1$、$D_2=\mathbb P^1\times Q$ が $T_\ell^1(X)$ を生成することを示せ。

<!-- solution-start -->
**詳細解答**。[曲線のl進コホモロジーとTate加群の比較](../ETO8/index.md#thm-eto8-curve-ranks) により各射影直線の $H^2$ は $L(-1)$。[エタールKünneth公式](../ETO9/index.md#thm-eto9-kunneth) により $H^2(\bar X,L)=L(-1)\oplus L(-1)$ で、幾何 Frobenius は両成分で $q$ 倍。ねじり1により恒等になり固定部分は二次元。

[エタールサイクル類写像](../ETO9/index.md#thm-eto9-cycle) の引き戻しとの整合性から $D_1$ の類は第一因子の点の類と単位元の外積、$D_2$ は逆である。各点の類は [エタールPoincaré双対性](../ETO9/index.md#thm-eto9-duality) のトレースで1に移るので非零である。両者は Künneth 直和の異なる一次元成分を生成する。従って二つの代数的な類の線形包が固定部分全体になる。
<!-- solution-end -->

<a id="eto12-c1"></a>

### ETO12-C1 楕円曲線と射影直線の積

- Level: C

$\mathbb F_5$ 上の楕円曲線 $E:y^2=x^3+x$ と $X=E\times\mathbb P^1$ を考える。$E$ の点数は4とする。各次数の因子、$Z(X,t)$、$N_1,N_2$、Euler標数、関数等式、Tate類の空間の次元を求めよ。

<!-- solution-start -->
**詳細解答**。[楕円曲線のゼータと点数漸化式](../ETO10/index.md#thm-eto10-elliptic) から $a=6-4=2$、次数1の根 $\alpha,\beta$ は和2、積5。方程式 $x^2-2x+5=0$ を平方完成すると $(x-1)^2=-4$。根は $1\pm2i$ で絶対値 $\sqrt5$。

[エタールKünneth公式](../ETO9/index.md#thm-eto9-kunneth) により $E$ の次数0,1,2の根 $1; \alpha,\beta;5$ と $\mathbb P^1$ の根 $1;5$（次数0,2）を掛ける。次数0から順に根は
$$
1;\quad\alpha,\beta;\quad5,5;\quad5\alpha,5\beta;\quad25.
$$
従って $P_0=1-t$、$P_1=1-2t+5t^2$、$P_2=(1-5t)^2$、$P_3=1-10t+125t^2$、$P_4=1-25t$。[行列式表示](../ETO10/index.md#thm-eto10-rationality) から
$$
Z(t)=\frac{(1-2t+5t^2)(1-10t+125t^2)}
{(1-t)(1-5t)^2(1-25t)}.
$$
点数は $N_1=4(1+5)=24$。[楕円曲線のゼータと点数漸化式](../ETO10/index.md#thm-eto10-elliptic) の和を $s_m=\alpha^m+\beta^m$ とすると

$$
s_2=(\alpha+\beta)^2-2\alpha\beta=2^2-2\cdot5=-6.
$$

従って $E(\mathbb F_{25})$ は $1+25+6=32$ 点、$N_2=32\cdot26=832$。次数ごとの次元は1,2,2,2,1なので $\chi=1-2+2-2+1=0$。

$t'=1/(25t)$ と置くと
$$
P_1(t')=\frac{P_3(t)}{125t^2},\qquad
P_3(t')=\frac{P_1(t)}{5t^2}.
$$
分子は元の $1/(625t^4)$ 倍。[B3の計算](#eto12-b3) と同じ分母に $q=5$ を代入すると、分母の倍率は $5^{-4}t^{-4}=1/(625t^4)$ です。従って $Z(t')=Z(t)$。これは [高次元有限体ゼータの関数等式](#prop-eto12-functional-equation) で $\chi=0$、正符号の例である。

次数2の二つの一次元直和成分では $F=5I$ なので $L(1)$ でねじると $I$。[有限体上のTate類の空間](#def-eto12-tate-classes) は二次元となる。$E$ の原点と射影直線の有理点の各引き戻しのサイクル類が、[B4の計算](#eto12-b4) と同じ Künneth の二成分を生成するため、この例では代数的サイクルの類が全空間を張る。
<!-- solution-end -->

## 7. まとめ

跡公式は点数からゼータを組み立て、双対性は関数等式を導き、純性は次数ごとの根の大きさを決めます。Deligneの証明で直積が果たす役割は、指数の一定幅の誤差を消すことでした。Tate予想で問うサイクル類の全射性は、固有値の大きさとは別の問題です。

## 参考文献

- P. Deligne, *La conjecture de Weil I*, Publ. Math. IHÉS 43 (1974), 273–307, (1.6), (1.7), §§3–7, 特に (7.1)–(7.3)。[英訳](https://www.jmilne.org/math/Documents/DeligneWeilI.pdf)
- J. S. Milne, [Lectures on Etale Cohomology](https://www.jmilne.org/math/CourseNotes/lec.html), v2.21 (2013), §§20–24, 28–33。
