# SURG8 中間次元のquadratic refinement・偶奇・Arf不変量

## 1. 交叉数だけで消去を判定できるか

前講の [中間次元核の整数格子](../SURG7/index.md#thm-surg7-middle) では $2k$ 次元の単連結な手術問題を、中間核 $K$ と整数交叉形式 $\lambda$ に集約しました。$k$ が奇数なら [中間交叉格子の符号と単模性](../SURG4/index.md#thm-surg4-parity-duality) により $\lambda(x,x)=0$ が全ての $x$ で成立します。それだけで全ての球面が法同型を保って消せるなら、自己交叉に由来する障害は見えなくなってしまいます。

実際には、二つの異なる球面の交叉の情報とは別に、一つの球面の自己交叉と法標構に関する情報が必要です。二次精密化（quadratic refinement）はこの追加情報を代数的に記録します。まず整数上で偶数中間次元と奇数中間次元を分け、その後、奇数中間次元の二次情報を有限体上で計算します。

$K$ は有限階数の自由アーベル群、$\varepsilon=(-1)^k\in\{1,-1\}$ とします。$\lambda:K\times K\to\mathbb Z$ は $\lambda(y,x)=\varepsilon\lambda(x,y)$ を満たす双線形形式です。これを $\varepsilon$ 対称と呼びます。単模性とは、$x$ を $y\mapsto\lambda(x,y)$ に送る写像が整数双対 $\operatorname{Hom}(K,\mathbb Z)$ への同型になることです（[中間交叉格子の符号と単模性](../SURG4/index.md#thm-surg4-parity-duality)）。整数群を

$$
Q_\varepsilon=\mathbb Z/(1-\varepsilon)\mathbb Z
$$

と置きます。$\varepsilon=1$ なら $Q_\varepsilon=\mathbb Z$、$\varepsilon=-1$ なら $Q_\varepsilon=\mathbb Z/2$ です。整数 $t$ の像を $[t]$ と書きます。写像 $[t]\mapsto(1+\varepsilon)t$ は代表を変えても変わりません。実際 $(1+\varepsilon)(1-\varepsilon)=0$ です。

<a id="def-surg8-quadratic"></a>

<!-- formal-statement-start -->
> **定義（整数格子の二次精密化）**
> $\varepsilon\in\{1,-1\}$、$Q_\varepsilon=\mathbb Z/(1-\varepsilon)\mathbb Z$ とする。自由アーベル群 $K$ の整数値 $\varepsilon$ 対称双線形形式 $\lambda$ に対し、写像 $\mu:K\to Q_\varepsilon$ が二次精密化であるとは、全ての $x,y\in K$ と $a\in\mathbb Z$ について
>
$$
\begin{aligned}
\mu(x+y)&=\mu(x)+\mu(y)+[\lambda(x,y)],\\
\mu(ax)&=a^2\mu(x),\\
\lambda(x,x)&=(1+\varepsilon)\mu(x)
\end{aligned}
$$
> が成立することをいう。第三式は $[t]\mapsto(1+\varepsilon)t$ という $Q_\varepsilon\to\mathbb Z$ の写像によって解釈する。さらに $\lambda$ が単模なら、この組を非退化な $\varepsilon$ 二次形式という。
<!-- formal-statement-end -->
<!-- definition-example-start: def-surg8-quadratic -->
**定義の確認**：$K=\mathbb Z^2$ とし、次の形式を取ります。

$$
\lambda((a,b),(c,d))=ad+bc,\qquad \mu(a,b)=ab.
$$

$\lambda$ は両変数に関して整数係数の一次式なので双線形であり、入力を交換しても値が変わらないため $\varepsilon=1$ です。従って $Q_1=\mathbb Z$ で計算します。これは [双曲対の直交分解](../SURG4/index.md#prop-surg4-hyperbolic-splitting) の対称な平面です。和の値を展開すると

$$
(a+c)(b+d)=ab+cd+ad+bc
$$

となり、精密化の第一条件を満たします。整数 $t$ 倍での値と対角条件は

$$
\mu(ta,tb)=t^2ab,\qquad
\lambda((a,b),(a,b))=2ab=2\mu(a,b)
$$

です。従って全条件が成立します。

単模性の確認では、順序付き基底 $e=(1,0),f=(0,1)$ に関する交叉行列 $G$ を使います。基底を $e_1=e,e_2=f$ と書けば、$G_{ij}=\lambda(e_i,e_j)$ と置く理由は双線形性から

$$
\lambda(x,y)=\sum_{i,j=1}^2 x_iG_{ij}y_j
$$

と展開できるからです。整数双対の双対基底では $x\mapsto\lambda(x,-)$ の行列は $G^{\mathsf T}$ なので、$\det G=\pm1$ が単模性の判定条件になります。この基底を両方の入力に順に代入すると

$$
\lambda(e,e)=\lambda(f,f)=0,\qquad
\lambda(e,f)=\lambda(f,e)=1
$$

なので交叉行列は

$$
\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

です。行列式は $-1$ で整数逆行列を持ち、整数双対への写像が同型なので単模です。
<!-- definition-example-end -->

幾何との接続には、Ranicki, *Algebraic and Geometric Surgery* (2002), §11.2, Definition 11.37, Proposition 11.38 の核形式の構成を用います。閉向き付き単連結な $2k$ 次元多様体間の $k$ 連結な次数1法写像（$k\ge3$）では、中間核に交叉形式と法データ付きの自己交叉情報から上の二次精密化が得られます。自己交叉情報は法データと円板による零ホモトピーを含む幾何的構成であり、任意の格子上の精密化を勝手に選ぶことではありません。ここではこの幾何的構成を文献から入力し、その代数的性質・計算を証明します。中間次元の埋め込みへの変更と手術の実現は後続講で別に扱います。

## 2. 偶数中間次元：自己交叉の半分

$k$ が偶数なら $\lambda$ は対称です。全ての対角値 $\lambda(x,x)$ が偶数になる格子を偶格子と呼びます。例えば整数基底において対角成分が全て偶数なら、展開式の非対角項は対称性により2倍で現れるので偶格子です。

<a id="thm-surg8-even"></a>

<!-- formal-statement-start -->
> **定理（偶数中間次元の二次精密化の判定）**
> $\lambda$ を有限階数自由アーベル群の整数値対称双線形形式とする。整数値二次精密化が存在することと $\lambda(x,x)$ が全ての $x$ で偶数であることは同値である。存在する場合は一意で
>
$$
\mu(x)=\frac{\lambda(x,x)}2
$$
> となる。
<!-- formal-statement-end -->
<!-- proof-start -->
### 証明

二次精密化の対角条件が $2\mu(x)=\lambda(x,x)$ なので、偶性は必要で一意性も従います。逆に偶性を仮定すると上の右辺は整数です。対称性と双線形性から

$$
\begin{aligned}
\mu(x+y)&=\frac{\lambda(x,x)+\lambda(x,y)+\lambda(y,x)+\lambda(y,y)}2\\
&=\mu(x)+\mu(y)+\lambda(x,y).
\end{aligned}
$$

また $\lambda(ax,ax)=a^2\lambda(x,x)$ より $\mu(ax)=a^2\mu(x)$。対角条件も定義式から成立します。
<!-- proof-end -->

階数1の $\lambda(a,b)=ab$ は単模ですが、$\mu(1)=1/2$ が整数でないため精密化を持ちません。一方 $\lambda(a,b)=2ab$ は精密化 $\mu(a)=a^2$ を持ちますが、行列式2なので単模ではありません。二つの判定を混同しないでください。幾何的な核形式が存在するという入力によって、偶数中間次元の手術核では偶性が保証されます。一般の多様体の交叉格子全体が偶格子という意味ではありません。

## 3. 奇数中間次元：二次情報が増える理由

$k$ が奇数なら $\lambda(y,x)=-\lambda(x,y)$。整数には2のねじれがないので $\lambda(x,x)=0$ です。この条件は精密化の第三式を自動的に満たします。第一式と第二式は $\mathbb Z/2$ で計算します。

$V=K/2K$ を2元体 $\mathbb F_2=\mathbb Z/2$ 上のベクトル空間とし、$\bar x$ は整数格子の元 $x$ の商での像とします。形式を

$$
B(\bar x,\bar y)=[\lambda(x,y)]
$$

と置きます。代表を $2z$ だけ変えると交叉数の差が偶数になるので良定義です。整数の交代性と符号の剰余化により

$$
B(v,v)=0,\qquad B(v,w)=B(w,v).
$$

ここで有限体上の非退化性は [双線形形式の非退化性](../../../基礎科目/LA/LA3E/index.md#def-la3e-nondegenerate-bilinear-form) と同じ条件、すなわち全ての $w$ に対し $B(v,w)=0$ となる $v$ は零であることです。

整数基底を剰余化した像は $V$ の基底になり、その基底での行列は整数交叉行列を2で剰余化したものです。単模性を仮定すると整数交叉行列の行列式は $\pm1$ なので2を法とした行列式は1です。[双線形形式の行列表示と非退化性](../../../基礎科目/LA/LA3E/index.md#prop-la3e-bilinear-nondegenerate-matrix) を有限次元の $\mathbb F_2$ 上で適用し、$B$ は非退化と分かります。

$\mu(x+2z)=\mu(x)+4\mu(z)+[2\lambda(x,z)]=\mu(x)$ だから $\mu$ は $V$ 上の写像 $q$ へ降ります。これを以下では有限体上の精密化と呼びます。$q(0)=0$、$q(v+w)=q(v)+q(w)+B(v,w)$ が成立します。逆にこの条件の $q$ を商写像と合成して $\mu(x)=q(\bar x)$ と置きます。整数 $a$ の剰余 $\bar a$ が0なら $q(\bar a\bar x)=0$、1なら $q(\bar a\bar x)=q(\bar x)$ です。$\bar a^2=\bar a$ なので $\mu(ax)=a^2\mu(x)$ が成立します。第三条件は整数交叉形式が交代的であるため自動的に成立し、第一条件は $q$ の加法条件そのものです。

[非退化交代形式](../../SYM/SYM1/index.md#def-sym1-nondegenerate-form) と [シンプレクティック基底](../../SYM/SYM1/index.md#def-sym1-symplectic-basis) の条件は SYM1 の実数体上の定義と同じ形です。ただしここでは標数2であり、奇数次の反対称行列の行列式が零になるという実数体上の証明は使えません。[一対の切り出し](../../SYM/SYM1/index.md#lem-sym1-pair-decomposition) の構成を有限体上で改めて確かめます。

非退化交代形式 $B$ では、まず非零の $e$ を選べば $B(e,f)=1$ となる $f$ が存在します。この二元が張る平面の直交補（平面内の全ての元と交叉値が零になる元の集合）を取ると、任意の $v$ は

$$
v=B(v,f)e+B(v,e)f+v_0,\qquad
v_0=v+B(v,f)e+B(v,e)f
$$

と分解されます。$B(v_0,e)=B(v,e)+B(v,e)=0$、$B(v_0,f)=B(v,f)+B(v,f)=0$ です。平面の元 $ae+bf$ が補空間にも入るなら $B(ae+bf,e)=b=0$、$B(ae+bf,f)=a=0$ です。従って平面との交わりは零で、補空間の形式も非退化です。もし補空間の元が補空間全体に直交すれば、平面にも直交するので全空間と直交するからです。繰り返すと次元は $2m$ となり、$B(e_i,f_j)=\delta_{ij}$、$B(e_i,e_j)=B(f_i,f_j)=0$ を満たす基底が得られます。このような基底をシンプレクティック基底と呼びます。

<a id="thm-surg8-odd"></a>

<!-- formal-statement-start -->
> **定理（奇数中間次元の二次精密化の座標表示）**
> $V$ を有限次元 $\mathbb F_2$ ベクトル空間、$B$ を非退化交代双線形形式とする。シンプレクティック基底 $e_1,f_1,\ldots,e_m,f_m$ を取る。$B$ の精密化 $q$ は、$\alpha_i=q(e_i),\beta_i=q(f_i)$ を任意に指定することで一意に定まり、
>
$$
q\left(\sum_{i=1}^m(a_ie_i+b_if_i)\right)
=\sum_{i=1}^m(a_i\alpha_i+b_i\beta_i+a_ib_i)
$$
> と表される。全係数は $\mathbb F_2$ の元である。
<!-- formal-statement-end -->
<!-- proof-start -->
### 証明

一つの平面では $a,b$ が0または1なので $q(ae_i)=a\alpha_i$、$q(bf_i)=b\beta_i$。加法条件を使うと

$$
q(ae_i+bf_i)=a\alpha_i+b\beta_i+abB(e_i,f_i)
=a\alpha_i+b\beta_i+ab.
$$

異なる平面は直交するため、その和に $q$ を適用すると交叉の項は零となります。これを順に加えて表示式を得ます。

逆に表示式で $q$ を定めると $q(0)=0$。二つのベクトルの座標を $(a_i,b_i),(c_i,d_i)$ とすると、加法条件の差は

$$
\sum_i\{(a_i+c_i)(b_i+d_i)-a_ib_i-c_id_i\}
=\sum_i(a_id_i+c_ib_i)=B(v,w).
$$

線形項は差で消えています。従って精密化の条件を満たし、基底での値も指定値に一致します。
<!-- proof-end -->

最小の平面で $q_0(a,b)=ab$ と $q_1(a,b)=a+b+ab$ を比較します。

| $(a,b)$ | $q_0(a,b)$ | $q_1(a,b)$ |
|---|---:|---:|
| $(0,0)$ | 0 | 0 |
| $(1,0)$ | 0 | 1 |
| $(0,1)$ | 0 | 1 |
| $(1,1)$ | 1 | 1 |

両者の双線形化は [座標表示](#thm-surg8-odd) の計算の通り $B((a,b),(c,d))=ad+bc$ です。しかし $q_0$ では非零の零値ベクトルが二つ、$q_1$ では一つもありません。これが次の不変量の最小例です。

## 4. Arf不変量を座標によらず計算する

二つの平面を直交和にすると、各平面の二次情報の組合せが重要になります。基底の組ごとの値の積を足した量を使います。$A_{\mathcal B}$ の添字 $\mathcal B$ は選んだシンプレクティック基底を表します。基底を変えてもこの値が変わらないことは直後の定理で証明します。

<a id="def-surg8-arf"></a>

<!-- formal-statement-start -->
> **定義（Arf不変量）**
> $B$ を $2m$ 次元 $\mathbb F_2$ ベクトル空間 $V$ 上の非退化交代双線形形式とし、$q$ をその精密化とする。シンプレクティック基底 $\mathcal B=(e_i,f_i)_{i=1}^m$ による量を
>
$$
A_{\mathcal B}(q)=\sum_{i=1}^m q(e_i)q(f_i)\in\mathbb F_2
$$
> とする。次の定理で示す基底に依存しない値を Arf不変量 $\operatorname{Arf}(q)$ と呼ぶ。$m=0$ では空和を零とする。
<!-- formal-statement-end -->
<!-- definition-example-start: def-surg8-arf -->
**定義の確認**：前節の平面では基底 $e=(1,0),f=(0,1)$ の交叉値が1で、両対角値が0なのでシンプレクティック基底です。交叉行列は $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ で、$B((a,b),e)=b$、$B((a,b),f)=a$ です。両方が零なら $a=b=0$ なので非退化です。$q_0$ と $q_1$ は前節の [座標表示](#thm-surg8-odd) における基底値 $(0,0)$ と $(1,1)$ の場合であり、精密化の条件を満たします。従って $A_{\mathcal B}(q_0)=0\cdot0=0$、$A_{\mathcal B}(q_1)=1\cdot1=1$ と計算できます。
<!-- definition-example-end -->

基底を替えても同じ値になることを示すには、全てのベクトルにわたる和を用います。整数値の符号和

$$
S(q)=\sum_{v\in V}(-1)^{q(v)}
$$

は基底を選ばず定まります。$q(v)$ は0か1なので、指数には $q(v)\in\mathbb F_2$ の整数代表0または1を使います。これは零値の元の個数から1値の元の個数を引いたものです。

<a id="thm-surg8-arf"></a>

<!-- formal-statement-start -->
> **定理（Arf不変量の基底独立性）**
> $q$ を $2m$ 次元 $\mathbb F_2$ ベクトル空間 $V$ 上の非退化交代形式の精密化とし、$S(q)=\sum_{v\in V}(-1)^{q(v)}$ とする。任意のシンプレクティック基底 $\mathcal B$ について
>
$$
S(q)=2^m(-1)^{A_{\mathcal B}(q)}
$$
> が成立する。従って $A_{\mathcal B}(q)$ は基底に依存しない。零値の元の個数は
>
$$
|\{v:q(v)=0\}|=\frac{2^{2m}+2^m(-1)^{\operatorname{Arf}(q)}}2.
$$
> 直交和の Arf不変量は各因子の Arf不変量の和である。
<!-- formal-statement-end -->

見取り図：座標表示によって符号和を平面ごとの4項の和の積に分け、4項を全部計算します。

<!-- proof-start -->
### 証明

[奇数中間次元の二次精密化の座標表示](#thm-surg8-odd) を使うと、各座標は独立に0,1を動くので

$$
S(q)=\prod_{i=1}^m\left(
\sum_{a,b\in\mathbb F_2}(-1)^{a\alpha_i+b\beta_i+ab}
\right).
$$

ここで一つの因子を $(\alpha,\beta)$ と書くと、$(a,b)=(0,0),(1,0),(0,1),(1,1)$ の順に

$$
1+(-1)^\alpha+(-1)^\beta-(-1)^{\alpha+\beta}
$$

です。$(\alpha,\beta)=(0,0)$ では $1+1+1-1=2$、$(1,0)$ では $1-1+1+1=2$、$(0,1)$ では $1+1-1+1=2$、$(1,1)$ では $1-1-1-1=-2$。従って因子は $2(-1)^{\alpha\beta}$ です。積を取ると

$$
S(q)=2^m(-1)^{\sum_i\alpha_i\beta_i}.
$$

$m$ と $S(q)$ は基底によらないので右辺の符号、従って $\mathbb F_2$ の指数は一意です。$m=0$ でも積は1、和は原点だけの1です。

零値の個数を $N_0$、1値を $N_1$ と置けば $N_0+N_1=2^{2m}$、$N_0-N_1=S(q)$。加えて2で割ると主張の式を得ます。

直交和 $V_1\oplus V_2$ では基底を連結すればシンプレクティック基底になるので定義式から $\operatorname{Arf}(q_1\oplus q_2)=\operatorname{Arf}(q_1)+\operatorname{Arf}(q_2)$ です。
<!-- proof-end -->

二次元の分類も直接確認できます。基底値が $(1,0)$ なら $e'=e+f,f'=f$ は共に零値で、$B(e',f')=1$ です。$(0,1)$ なら $e'=e,f'=e+f$ が共に零値です。従って Arf 0 の三つの指定は全て $q_0$ の座標表示に直せます。Arf 1 は $(1,1)$ だけで、非零元全てが値1です。零値の個数が異なるので二つは精密化を保つ線形同型で移り合いません。

## 5. 直交商と手術への接続

$0\ne x\in V$ に対し $x^\perp=\{v:B(v,x)=0\}$ と置きます。$x$ は自己交叉零なので $x^\perp/\mathbb F_2 x$ に双線形形式が降ります。精密化については

$$
q(v+x)=q(v)+q(x)+B(v,x)=q(v)+q(x)
\quad(v\in x^\perp)
$$

です。従って精密化がこの商に降りるための必要十分条件は $q(x)=0$ です。必要性は $v=0$ を代入しても得られます。

$q(x)=0$ のとき、非退化性より $B(x,y)=1$ の $y$ を選びます。もし $q(y)=1$ なら $y'=y+x$ と置きます。精密化の加法条件から

$$
q(y')=q(y)+q(x)+B(y,x)=1+0+1=0
$$

であり、$B(x,y')=1$ のままです。よって $x,y'$（元から $q(y)=0$ なら $x,y$）は値が両方0の双曲平面を張ります。

第3節の直交分解によって、$x^\perp/\mathbb F_2x$ はその平面の直交補と同型で、精密化も保存します。実際 $x^\perp$ 内の平面成分は $x$ の倍数だけで、$q(x)=0$ かつ補空間と直交するからです。

双曲平面の Arf は0なので、[Arf不変量の基底独立性と加法性](#thm-surg8-arf) により直交商の Arf は変わりません。

これは中間次元の幾何的手術で求める代数的条件の模型です。$\lambda(x,x)=0$ だけでは、奇数中間次元の精密化が零であることさえ保証しません。実際の標構付き埋め込みの構成には法データと一般位置・交叉除去の条件を使う必要があります。次の講義ではこの二次情報を安定同値で扱う L 群の入口を学びます。

## 6. 演習

<a id="ex-surg8-a01"></a>

### SURG8-A01 偶格子の確認

- Level: A

$L=\mathbb Z^2$、$\lambda$ の行列が $\begin{pmatrix}2&1\\1&-2\end{pmatrix}$ のとき整数値精密化を求めてください。単模ですか。

<!-- solution-start -->
**詳細解答**

$\lambda((a,b),(a,b))=2a^2+2ab-2b^2$ は偶数です。[偶数中間次元の二次精密化の判定](#thm-surg8-even) により $\mu(a,b)=a^2+ab-b^2$。行列式は $2(-2)-1=-5$ なので単模ではありません。精密化の存在と単模性は別条件です。
<!-- solution-end -->

<a id="ex-surg8-a02"></a>

### SURG8-A02 奇格子

- Level: A

$L=\mathbb Z$、$\lambda(a,b)=ab$ の整数値精密化が存在しないことを示してください。

<!-- solution-start -->
**詳細解答**

生成元 $1$ で対角条件は $2\mu(1)=\lambda(1,1)=1$。左辺は偶数、右辺は奇数なので整数解がありません。
<!-- solution-end -->

<a id="ex-surg8-a03"></a>

### SURG8-A03 奇数中間次元の精密化

- Level: A

$\mathbb F_2^2$ の標準交代形式で $q(e)=1,q(f)=0$ とする。$q(e+f)$ と零の個数を求めてください。

<!-- solution-start -->
**詳細解答**

$q(e+f)=q(e)+q(f)+B(e,f)=1+0+1=0$（$\mathbb F_2$ で計算）。$0,e,f,e+f$ の値は $0,1,0,0$ なので零は3個です。
<!-- solution-end -->

<a id="ex-surg8-a04"></a>

### SURG8-A04 同じ交叉行列

- Level: A

標準交代形式を持つ二次元空間上の $q_0(a,b)=ab$、$q_1(a,b)=a+b+ab$ の Arf不変量を求めてください。

<!-- solution-start -->
**詳細解答**

基底 $e=(1,0),f=(0,1)$ は $B(e,f)=1$ なのでシンプレクティック基底です。[Arf不変量](#def-surg8-arf) は基底対の値の積なので $q_0$ では $0\cdot0=0$、$q_1$ では $1\cdot1=1$ です。交代形式だけからは区別できない二次情報です。
<!-- solution-end -->

<a id="ex-surg8-b01"></a>

### SURG8-B01 整数の双線形化

- Level: B

$L=\mathbb Z^2$、$\mu(a,b)=a^2+3ab+2b^2$ とする。$\mu(x+y)-\mu(x)-\mu(y)$ の行列を求め、単模性を判定してください。

<!-- solution-start -->
**詳細解答**

$x=(a,b),y=(c,d)$ とすると、[整数格子の二次精密化](#def-surg8-quadratic) の第一条件の差を展開して

$$
\begin{aligned}
\mu(x+y)-\mu(x)-\mu(y)&=(a+c)^2-a^2-c^2\\
&\quad+3((a+c)(b+d)-ab-cd)\\
&\quad+2((b+d)^2-b^2-d^2)\\
&=2ac+3ad+3bc+4bd.
\end{aligned}
$$
各基底の組に代入すれば行列は $\begin{pmatrix}2&3\\3&4\end{pmatrix}$ であり、行列式は $8-9=-1$。従って単模な偶対称形式です。対角値は $2a^2+6ab+4b^2=2\mu(a,b)$ となり精密化の条件を満たします。
<!-- solution-end -->

<a id="ex-surg8-b02"></a>

### SURG8-B02 二つの精密化の差

- Level: B

有限次元 $\mathbb F_2$ ベクトル空間 $V$ 上の非退化交代形式 $B$ を取ります。二つの精密化 $q,q'$ に対して $q'-q$ が線形汎関数であることと、任意の線形汎関数を加えても精密化であることを示してください。

<!-- solution-start -->
**詳細解答**

$\ell=q'-q$ とすると $\ell(x+y)=q'(x)+q'(y)+B(x,y)-q(x)-q(y)-B(x,y)=\ell(x)+\ell(y)$。$\ell(0)=0$ で、スカラーは0と1だけなので斉次性も成立します。逆に線形 $\ell$ なら $(q+\ell)(x+y)-(q+\ell)(x)-(q+\ell)(y)=B(x,y)$ かつ $(q+\ell)(0)=0$ です。従って精密化の条件を保ちます。
<!-- solution-end -->

<a id="ex-surg8-b03"></a>

### SURG8-B03 基底を替えて計算

- Level: B

$q(a,b)=a^2+ab$ を標準交代形式 $B((a,b),(c,d))=ad+bc$ を持つ $\mathbb F_2^2$ 上で考える。$e=(1,0), f=(0,1)$ から $e'=e+f,f'=f$ に替え、Arf不変量を比較してください。

<!-- solution-start -->
**詳細解答**

$B(e',f')=B(e,f)+B(f,f)=1+0=1$。$B(e',e')=B(f',f')=0$ で基底変換行列の行列式は1です。[Arf不変量](#def-surg8-arf) の定義により旧基底では $q(e)=1,q(f)=0$ より Arf は0。新基底では $q(e')=1+0+1=0,q(f')=0$ なので積はやはり0です。
<!-- solution-end -->

<a id="ex-surg8-b04"></a>

### SURG8-B04 直交和と零の個数

- Level: B

二つの二次元非退化精密化がそれぞれ Arf 1 であるとき、直交和の Arf と零の個数を求めてください。

<!-- solution-start -->
**詳細解答**

各平面で零は原点一つ、非零値を取る元は3個です。直交和では $q(v,w)=q(v)+q(w)$。零になるのは両方0または両方1なので $1\cdot1+3\cdot3=10$ 個です。[Arf不変量の基底独立性](#thm-surg8-arf) の公式で $m=2$ なら $(16+(-1)^{\mathrm{Arf}}4)/2=10$、従って Arf は0です。直交和の基底で直接 $1+1=0$ とも計算できます。
<!-- solution-end -->

<a id="ex-surg8-c01"></a>

### SURG8-C01 二次精密化を保つ消去の条件

- Level: C

$\mathbb F_2^4$ にシンプレクティック基底 $e_1,f_1,e_2,f_2$ があり、$q(e_1)=q(f_1)=1$、$q(e_2)=q(f_2)=0$ とする。$x=e_1+e_2$、$y=e_1+f_1+e_2+f_2$ の値と $B(x,y)$ を計算し、$x$ と $y$ のそれぞれで精密化が直交商に降りるか判定してください。また全空間の Arf を求めてください。

<!-- solution-start -->
**詳細解答**

直交する異なる平面の間では加法的です。各平面での値を先に求めます。

$$
\begin{aligned}
q(x)&=1+0=1,\\
q(e_1+f_1)&=1+1+1=1,\\
q(e_2+f_2)&=0+0+1=1,\\
q(y)&=1+1=0.
\end{aligned}
$$

交叉値は双線形性と異なる平面の直交性から

$$
B(x,y)=B(e_1,f_1)+B(e_2,f_2)=1+1=0
$$

です。$B$ は交代的なので $x$ 自身は $x^\perp$ に属します。しかし $q(x)=1$ であり、零元と同じ剰余類でも値が異なるため降りません。

一方 $y\ne0$ かつ $q(y)=0$ なので任意の $v\in y^\perp$ で

$$
q(v+y)=q(v)+q(y)+B(v,y)=q(v)
$$

となり、直交商に降ります。全空間の [Arf不変量](#def-surg8-arf) は $1\cdot1+0\cdot0=1$ です。この計算は代数的な消去条件であり、実際の標構付き球面の存在は別途確かめます。
<!-- solution-end -->

## 7. まとめ

偶数中間次元では整数値精密化が存在することと偶性が同値であり、存在すれば自己交叉の半分で一意です。奇数中間次元では交代形式に二次情報を追加する必要があります。Arf不変量は符号和によって基底に依存しないことが分かり、値が零のベクトルでの代数的消去に対して保存されます。

## 参考文献

- A. Ranicki, *Algebraic and Geometric Surgery*, Oxford University Press, 2002, §§11.1–11.3, Definition 11.37, Proposition 11.38. [出版社](https://academic.oup.com/book/9774)
- J. Milnor and D. Husemoller, *Symmetric Bilinear Forms*, Springer, 1973.
