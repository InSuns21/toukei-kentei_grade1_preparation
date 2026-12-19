# DIOG1 絶対値の規格化と積公式

有理数 $1/1000$ は実数として小さい一方、分母には $2^3$ と $5^3$ が現れます。有理点の複雑さを測るには、実数での大きさだけでなく分母も同時に追う必要があります。本系列では、その情報を射影座標の代表元に依存しない量へまとめます。

ここでいう素点とは、通常の実絶対値や $p$ 進絶対値を数体に延長して得られる絶対値の種類を表すものです。数体での具体的な分類は第2節で行います。

本講では既習の [数体の大域積公式](../../ANF/ANF19/index.md#thm-anf19-product-formula) を、絶対値と重みを分ける形に書き直します。さらに数体を拡大したときに重みがどう配分されるかを証明します。次講の射影高さの構成にはこの二つが必要です。

## 1. 有理数の分子と分母を同時に測る

非零有理数 $x$ を $x=\pm\prod_p p^{k_p}$ と書きます。$p$ は有理素数全体を動き、$k_p$ はその素数の分子での指数から分母での指数を引いた整数です。素因数分解により非零の指数は有限個だけです。

[p進付値](../../ANF/ANF9/index.md#def-anf9-p-adic-valuation) は $v_p(x)=k_p$ であり、[p進絶対値](../../ANF/ANF9/index.md#def-anf9-p-adic-absolute) は $|x|_p=p^{-k_p}$ です。

通常の実絶対値は $|x|_\infty=\prod_p p^{k_p}$ なので、

$$
|x|_\infty\prod_p |x|_p
=\prod_p p^{k_p}\prod_p p^{-k_p}=1.
$$

例えば $x=-15/14$ の場合は次のようになります。

| 素点 | 値 | 理由 |
| --- | ---: | --- |
| 実 | $15/14$ | 通常の絶対値 |
| $2$ | $2$ | 分母の指数1 |
| $3$ | $1/3$ | 分子の指数1 |
| $5$ | $1/5$ | 分子の指数1 |
| $7$ | $7$ | 分母の指数1 |

他の素数での値は1です。全体を掛けると $(15/14)\cdot 2\cdot(1/3)\cdot(1/5)\cdot7=1$ です。分母を表す絶対値と、実数の大きさや分子を表す絶対値が釣り合います。

## 2. 数体上では重みを分離する

[数体](../../ANF/ANF1/index.md#def-anf1-number-field) $K$ の次数を $d=[K:\mathbb Q]$ とします。

[Minkowski埋め込み](../../ANF/ANF5/index.md#def-anf5-minkowski-embedding) の数え方に従い、実埋め込み一つを実素点、非実埋め込みの複素共役対一つを複素素点とします。それらを無限素点と総称します。

有限素点は [数体の整数環](../../ANF/ANF1/index.md#def-anf1-ring-of-integers) $\mathcal O_K$ の非零素イデアル $\mathfrak p$ に対応し、ある有理素数 $p$ の上にあります。

[数体の素イデアル付値と局所完備化](../../ANF/ANF9/index.md#def-anf9-prime-valuation) の付値 $v_{\mathfrak p}$ を本講では $\operatorname{ord}_{\mathfrak p}$、完備化 $K_{\mathfrak p}$ を $K_v$ と書きます。$v$ は素点の添字であり、付値そのものではありません。

局所環 $R=\mathcal O_{K,\mathfrak p}$ の極大イデアルを生成する元を一様化元 $\pi$ と呼びます。非零元を次の形に表します。

$$
x=u\pi^m,\qquad u\in R^\times,\quad m\in\mathbb Z.
$$

ここで $R^\times$ は単元全体です。指数を読むと $\operatorname{ord}_{\mathfrak p}(x)=m$ です。

有限素点では [局所拡大の分岐指数・剰余次数](../../ANF/ANF11/index.md#def-anf11-e-f) を

$$
e_v=\operatorname{ord}_{\mathfrak p}(p),\qquad
f_v=[\mathcal O_K/\mathfrak p:\mathbb F_p]
$$

と書きます。

完備化 $K_v$ が $\mathbb Q_p$ の有限拡大になる理由を確認します。まず $\operatorname{ord}_{\mathfrak p}(p)=e_v$ なので、有理数上の付値を $e_v$ で割ると $p$ 進付値になります。

この規格化は完備化の位相を変えません。従って $K_v$ 内で $\mathbb Q$ の閉包を取ると $\mathbb Q_p$ が得られます。

$K$ の有限個の代数的生成元を $\mathbb Q_p$ に添加した部分体 $F=\mathbb Q_p(K)$ は有限拡大です。[局所拡大の次数公式と絶対値の一意延長](../../ANF/ANF11/index.md#thm-anf11-ef-degree) と [局所体の整数環と完備性](../../ANF/ANF11/index.md#thm-anf11-local-dvr) により、$F$ は $K_v$ から制限した絶対値について完備です。

従って $F$ は $K_v$ の閉部分体です。しかも $K$ を含み、$K$ は完備化に稠密なので $F=K_v$ です。これで有限拡大という仮定が確認できました。

[局所体へ向かう基本構造](../../ANF/ANF9/index.md#prop-anf9-number-field-completion) により完備化は剰余体と規格化付値を保ちます。実際、$n=1$ の商環の同型から、完備化の整数環を極大イデアルで割った剰余体は $\mathcal O_K/\mathfrak p$ です。$\operatorname{ord}_{\mathfrak p}(p)$ も元の付値のままです。

[局所拡大の次数公式](../../ANF/ANF11/index.md#thm-anf11-ef-degree) により $[K_v:\mathbb Q_p]=e_v f_v$ です。ここで $e_v$ は正整数、$f_v$ は剰余体の $\mathbb F_p$ 上の次元です。そこで、基礎体の絶対値をそのまま延長する値と、局所次数による重みを別々に扱います。以下では $a_v:K\to\mathbb R_{\ge0}$ を絶対値、$n_v$ を局所次数と呼びます。

<a id="def-diog1-place-weight"></a>

<!-- formal-statement-start -->
> **定義（素点ごとの局所重み）**
>
> 数体 $K$ の各素点 $v$ に対し、絶対値 $a_v$ と正整数 $n_v$ を次のように取る。実素点では $a_v(x)=|\sigma(x)|$、$n_v=1$。複素素点では共役対の片方 $\tau$ に対し $a_v(x)=|\tau(x)|$、$n_v=2$。有限素点では、非零元について

$$
a_v(x)=p^{-\operatorname{ord}_{\mathfrak p}(x)/e_v},
\qquad n_v=e_v f_v.
$$

> ここで $e_v$ は分岐指数、$f_v$ は剰余次数である。零元には $a_v(0)=0$ とする。次数 $d=[K:\mathbb Q]$ で割った $n_v/d$ を局所重みとする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-diog1-place-weight -->
**定義の確認**：$K=\mathbb Q(i)$ では $d=2$、複素素点は一つで、$a_v(i)=1$、$n_v/d=2/2=1$ です。

[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) より $\mathcal O_K=\mathbb Z[i]$ です。2の上の付値を調べるには、まず $(1+i)^2=2i$ を使います。$i$ は単元なのでイデアルとして $(2)=(1+i)^2$ です。

さらに剰余体を確認します。$\mathbb Z[i]\cong\mathbb Z[T]/(T^2+1)$ であり、$1+i$ を零にすることは $T=-1$ と置くことです。関係式 $T^2+1=0$ から $2=0$ が従うため、

$$
\mathbb Z[i]/(1+i)\cong\mathbb Z/(2)=\mathbb F_2.
$$

商が体なので $(1+i)$ は素イデアルです。[素イデアル分解の一意性](../../ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization) により2の上の素イデアルはこれだけです。局所環では $1+i$ が一様化元になるので、

$$
\operatorname{ord}_{(1+i)}(1+i)=1,\qquad
e_v=\operatorname{ord}_{(1+i)}(2)=2,\qquad f_v=1.
$$

従って定義式に代入すると $a_v(1+i)=2^{-1/2}$、$n_v=e_vf_v=2$、$n_v/d=1$ です。

実素点の例は $K=\mathbb Q$ で $a_\infty(-3)=3$、$n_\infty/d=1$ です。どの例も絶対値は共役の選択や一様化元の選択に依存しません。
<!-- definition-example-end -->

有限素点で $t\in\mathbb Q^\times$ なら [局所拡大の次数公式](../../ANF/ANF11/index.md#thm-anf11-ef-degree) の制限則により $\operatorname{ord}_{\mathfrak p}(t)=e_v v_p(t)$ です。したがって $a_v(t)=p^{-v_p(t)}$ となり、基礎体の絶対値を延長します。有限素点で絶対値の乗法性と強三角不等式が成立するのは、[局所体へ向かう基本構造](../../ANF/ANF9/index.md#prop-anf9-number-field-completion) の付値の積・和の評価を使うからです。非零元の積について

$$
a_v(xy)=p^{-(\operatorname{ord}_{\mathfrak p}(x)+\operatorname{ord}_{\mathfrak p}(y))/e_v}
=a_v(x)a_v(y).
$$

和の付値は二つの付値の最小値以上なので $a_v(x+y)\le\max(a_v(x),a_v(y))$ です。零元を含む場合も定義から成立します。複素素点も通常の複素絶対値を使うので三角不等式を満たします。二乗した複素絶対値は一般には三角不等式を満たさないことに注意します。

## 3. 積公式の三つの表記

[数体の大域積公式](../../ANF/ANF19/index.md#thm-anf19-product-formula) では、有限素点の因子は $(N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}(x)}$、複素素点の因子は絶対値の二乗でした。今回の記法では有限素点について

$$
a_v(x)^{n_v}
=(p^{-\operatorname{ord}_{\mathfrak p}(x)/e_v})^{e_v f_v}
=(p^{f_v})^{-\operatorname{ord}_{\mathfrak p}(x)}.
$$

[イデアルノルム](../../ANF/ANF4/index.md#def-anf4-ideal-norm) $N\mathfrak p$ は剰余体の元の個数です。剰余体は $\mathbb F_p$ 上 $f_v$ 次元なので $N\mathfrak p=p^{f_v}$ となり、ANF19での因子と一致します。実・複素素点についても $n_v=1,2$ により一致します。つまり ANF19 の記法と本講の記法の対応は

$$
|x|_v=a_v(x)^{n_v}
$$

です。従って非零元 $x$ に対して

$$
\prod_v a_v(x)^{n_v}=1,
\qquad
\prod_v a_v(x)^{n_v/d}=1.
$$

対数を取れば

$$
\sum_v \frac{n_v}{d}\log_2 a_v(x)=0.
$$

非自明な有限因子が有限個であることも [数体の大域積公式](../../ANF/ANF19/index.md#thm-anf19-product-formula) の主張です。ここでは同じ定理を別の規格化で書いたのであり、積公式の証明そのものはANF19で学んだものを再利用しています。[ATG5のスカラー高さ](../../../計算系/ATG/ATG5/index.md#def-atg5-scalar-height) でもこの重みと底2の対数を使用しています。

### 実二次体の計算

$K=\mathbb Q(\sqrt2)$、$x=3/\sqrt2$ とします。[二次体の整数環](../../ANF/ANF1/index.md#thm-anf1-quadratic-integers) より $\mathcal O_K=\mathbb Z[\sqrt2]$ です。

2の上の素イデアルは $(\sqrt2)$ だけです。実際、$(\sqrt2)^2=(2)$ であり、$\mathbb Z[T]/(T^2-2,T)\cong\mathbb F_2$ なので $(\sqrt2)$ は素イデアルです。[素イデアル分解の一意性](../../ANF/ANF3/index.md#thm-anf3-prime-ideal-factorization) から他の素イデアルはなく、$e_v=2,f_v=1$ です。

3の上では $T^2-2$ は法3で根を持たず、[整数環が単項生成されるときの素イデアル分解](../../ANF/ANF4/index.md#thm-anf4-monogenic-factorization) より $(3)$ は素イデアルで $e=1,f=2$ です。従って2の上では3が単元であり、3の上では $\sqrt2$ が単元です。後者は $(\sqrt2)^2=2$ で2が3の上の素イデアルに入らないことから分かります。各付値は

$$
\operatorname{ord}_{(\sqrt2)}(3/\sqrt2)=0-1=-1,\qquad
\operatorname{ord}_{(3)}(3/\sqrt2)=1-0=1.
$$

第2節の [局所重みの定義](#def-diog1-place-weight) に代入すると次の表を得ます。

| 素点 | $a_v(x)$ | $n_v$ |
| --- | ---: | ---: |
| 実埋め込み二つ（各々） | $3/\sqrt2$ | 1 |
| 2の上 | $\sqrt2$ | 2 |
| 3の上 | $1/3$ | 2 |
| 他の有限素点 | 1 | — |

積は $(3/\sqrt2)^2(\sqrt2)^2(1/3)^2=1$ です。全分岐と惰性はどちらも局所次数2ですが、絶対値の計算に使う $e$ は異なります。

## 4. 拡大した数体に重みを配る

同じ有理数を $\mathbb Q$ と $\mathbb Q(i)$ の両方で測れるように、一般の数体拡大 $L/K$ でも値を比較します。

$L$ の素点 $w$ が $K$ の素点 $v$ の上にあることを $w\mid v$ と書きます。

有限素点の場合は、上の素イデアルを $\mathcal O_K$ に縮約すると下の素イデアルになることを意味します。

無限素点の場合は、上の素点を表す埋め込みを $K$ に制限すると下の素点を表す埋め込み（またはその複素共役）になることを意味します。この対応のもとで規格化した絶対値が等しくなることも、以下で示します。

<a id="thm-diog1-weight-refinement"></a>

<!-- formal-statement-start -->
> **定理（数体拡大における局所重みの保存）**
>
> 数体の有限拡大 $L/K$ と $K$ の任意の素点 $v$ を取る。$a_v,n_v$ および $a_w,n_w$ は、それぞれの数体について前節の規格化で定めたものとする。すべての $w\mid v$ と $x\in K$ について $a_w(x)=a_v(x)$ であり、

$$
\sum_{w\mid v}n_w=[L:K]n_v,\qquad
\sum_{w\mid v}\frac{n_w}{[L:\mathbb Q]}
=\frac{n_v}{[K:\mathbb Q]}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

各素点の局所次数は、有理数体の絶対値を延長する埋め込みの個数です。$K$ の各埋め込みは $L$ の埋め込みへちょうど $[L:K]$ 通り延長されるため、重みを合計すれば元の重みが回復します。

<!-- proof-start -->
### 証明

有理数体の素点 $u$ を固定し、無限素点なら $\Omega=\mathbb C$、有限素点 $p$ なら $\Omega$ を $\mathbb Q_p$ の代数閉包とします。

有限素点の場合は [局所拡大の次数公式と絶対値の一意延長](../../ANF/ANF11/index.md#thm-anf11-ef-degree) により、$\mathbb Q_p$ の各有限拡大での絶対値は共通の部分体上で一致します。そのため代数閉包上でも整合的に絶対値を定められます。

ここで、有限素点側の埋め込みが本当に上の表の絶対値のどれかを誘導することを確認します。$\iota:K\to\Omega$ を有理数体上の埋め込みとし、$b(x)=|\iota(x)|_p$ と書きます。

$x\in\mathcal O_K$ ならモニック整数係数方程式を満たすので $b(x)\le1$ です。実際、$b(x)>1$ なら最高次項の絶対値が他の全項より真に大きく、非Archimedes三角不等式に反して和が零になれません。従って

$$
\mathfrak p=\{x\in\mathcal O_K:b(x)<1\}
$$

は真の素イデアルです。和について閉じ、整元との積について閉じ、$b(xy)<1$ なら $b(x)<1$ または $b(y)<1$ だからです。

また $p$ を含むので非零で、$p$ の上にあります。

$\mathcal O_K$ の $\mathfrak p$ における局所化では、分母に許す元の絶対値は1です。従って局所整数環の元は $b\le1$、その単元は逆元も局所整数環に属するので $b=1$ です。

[数体の素イデアル付値と局所完備化](../../ANF/ANF9/index.md#def-anf9-prime-valuation) で使った離散付値環で一様化元を $\pi$ とすると、$p=u\pi^{e_v}$（$u$ は単元）だから $p^{-1}=b(\pi)^{e_v}$ です。

任意の非零元は $x=u'\pi^m$ と書けるため

$$
b(x)=b(\pi)^m=p^{-m/e_v}=a_v(x).
$$

よって誘導する有限素点と規格化絶対値が確定します。

まず $K$ の $u$ 上の素点 $v$ に対応する埋め込み $K\to\Omega$ の個数を数えます。無限素点では実埋め込み一つ、または複素共役二つなので、個数は $n_v$ です。

有限素点では、$K_v$ は第2節で確認した $\mathbb Q_p$ の次数 $n_v$ の有限拡大です。標数0なので分離的（各最小多項式に重根がない）であり、$\mathbb Q_p$ 上の埋め込み $K_v\to\Omega$ は $n_v$ 個あります。

これを数えるには有限個の生成元を一つずつ加えれば十分です。各段階で最小多項式の次数だけ相異なる根が $\Omega$ にあり、各根が延長を一つ定めます。段階ごとの次数の積は全拡大次数です。

各埋め込みは絶対値の一意性により等長で、$K$ への制限は素点 $v$ を誘導します。

逆に、素点 $v$ を誘導する埋め込み $\iota:K\to\Omega$ の像は、$\mathbb Q_p$ と有限個の代数的生成元 $\iota(K)$ が生成する有限拡大に入ります。

この拡大は [局所体の整数環と完備性](../../ANF/ANF11/index.md#thm-anf11-local-dvr) により完備です。従って $\iota$ は $K_v$ へ一意に連続延長されます。

具体的には $K_v$ の元を $K$ のCauchy列の極限として表し、$\iota$ を施した列の極限を取ります。等長性により列の選択には依存せず、和・積も保存します。よって埋め込みの制限と延長は互いに逆で、個数は $n_v$ です。

次に $K$ の埋め込み一つを固定します。$L/K$ の有限個の生成元を順に追加し、各段階の最小多項式の相異なる根を選ぶことで、先ほどと同じ次数の積の数え方から、$L$ への延長はちょうど $[L:K]$ 個です。

この操作で $v$ に属する全埋め込みの延長を数えると $n_v[L:K]$ 個になります。

一方、それらを $L$ の素点 $w\mid v$ ごとに分けると各組は $n_w$ 個です。無限素点では共役対の制限、有限素点では絶対値の制限によって組分けされます。

有限素点について、$w$ を誘導する埋め込みを $L\to\Omega$ として選びます。その $K$ への制限は縮約した素イデアルに対応します。上で示した絶対値の同定を $L$ と $K$ の双方に適用すると、両方の値は同じ像の $p$ 進絶対値です。従って $a_w|_K=a_v$ です。

無限素点では埋め込みを制限しても通常の絶対値は変わらず、複素共役の選択にも依存しません。従って個数を比較すると

$$
\sum_{w\mid v} n_w=n_v[L:K].
$$

さらに $[L:\mathbb Q]=[L:K][K:\mathbb Q]$ で両辺を割れば第二式を得ます。
<!-- proof-end -->

例えば $\mathbb Q\subset\mathbb Q(\sqrt2)$ では3の上は惰性で重み1の素点一つ、実素点の上は重み $1/2$ の素点二つです。どちらも合計は $\mathbb Q$ での重み1に一致します。

## 5. 演習

<a id="ex-diog1-a01"></a>

### DIOG1-A01

- Level: A

$x=-28/45$ の全非自明な絶対値を求め、積公式を検算してください。

<!-- solution-start -->
**詳細解答**

$28=2^2\cdot7$、$45=3^2\cdot5$ より、有限素点 $2,3,5,7$ の値は順に $1/4,9,5,1/7$ です。他は1、実素点は $28/45$ です。積は $(28/45)(1/4)9\cdot5/7=1$ です。
<!-- solution-end -->

<a id="ex-diog1-a02"></a>

### DIOG1-A02

- Level: A

$\mathbb Q(i)$ で $x=(1+i)^{-1}$ とし、無限素点と2の上の局所絶対値、局所次数を求めてください。

<!-- solution-start -->
**詳細解答**

第2節の [素点ごとの局所重み](#def-diog1-place-weight) の例より2の上は一様化元 $1+i$、$e=2,f=1$。従って付値は $-1$、絶対値は $\sqrt2$、局所次数は2です。

複素絶対値は $1/\sqrt2$、局所次数2です。$(1+i)$ が2の上の素イデアルなので、その逆数の他の有限素点での付値は0です。積は $(\sqrt2)^2(1/\sqrt2)^2=1$ です。
<!-- solution-end -->

<a id="ex-diog1-a03"></a>

### DIOG1-A03

- Level: A

$\mathbb Q(\sqrt2)$ の3の上の素点と、そこでの $3/2$ の絶対値を求めてください。

<!-- solution-start -->
**詳細解答**

$T^2-2$ の法3での値は $1,2,2$（$T=0,1,2$）なので根がありません。

[整数環が単項生成されるときの素イデアル分解](../../ANF/ANF4/index.md#thm-anf4-monogenic-factorization) により $(3)$ は素イデアルで $e=1,f=2$。

2はそこで単元なので $\operatorname{ord}(3/2)=1$。従って $a_v=1/3$、$n_v=2$ です。
<!-- solution-end -->

<a id="ex-diog1-a04"></a>

### DIOG1-A04

- Level: A

複素絶対値の二乗が三角不等式を満たさない例を示してください。

<!-- solution-start -->
**詳細解答**

$x=y=1$ とすると $|x+y|^2=4$ に対して $|x|^2+|y|^2=2$ です。したがって二乗した値は三角不等式を満たしません。通常の絶対値と重みを分ける理由です。
<!-- solution-end -->

<a id="ex-diog1-b01"></a>

### DIOG1-B01

- Level: B

$\mathbb Q(\sqrt2)$ で $u=1+\sqrt2$ の有限素点の絶対値と二つの実絶対値の積を求めてください。

<!-- solution-start -->
**詳細解答**

$u$ と $u^{-1}=\sqrt2-1$ はどちらも $\mathbb Z[\sqrt2]$ の元で、積は $2-1=1$。従って有限素点では単元で付値0、絶対値1です。

二つの実埋め込みでは $1+\sqrt2$ と $1-\sqrt2$。絶対値の積は $(1+\sqrt2)(\sqrt2-1)=1$ です。有限素点で何も寄与しなくても、実素点間で大きさが釣り合います。
<!-- solution-end -->

<a id="ex-diog1-b02"></a>

### DIOG1-B02

- Level: B

$\mathbb Q(\sqrt2)$ の7の上の分解型を求め、$x=7$ の積公式を検算してください。

<!-- solution-start -->
**詳細解答**

$3^2=9\equiv2\pmod7$ なので $T^2-2=(T-3)(T+3)$ が法7で相異なる二根を持ちます。

[単項生成の場合の素イデアル分解](../../ANF/ANF4/index.md#thm-anf4-monogenic-factorization) により二素点とも $e=f=1$。各 $a_v(7)=1/7$、$n_v=1$ です。

実素点二つの値は各7。他の有限素点は1なので $7^2(1/7)^2=1$ です。
<!-- solution-end -->

<a id="ex-diog1-b03"></a>

### DIOG1-B03

- Level: B

$\mathbb Q\subset\mathbb Q(\sqrt2)$ における2、3、7と実素点の局所重みの保存を計算してください。

<!-- solution-start -->
**詳細解答**

第3節の計算と [B02の分解計算](#ex-diog1-b02) から、2は $n_v=2$ の素点一つ、3も $n_v=2$ の素点一つ、7は $n_v=1$ の素点二つ。実素点も $n_v=1$ の素点二つです。

次数2で割ると順に $1,1,1/2+1/2,1/2+1/2$ です。[局所重みの保存](#thm-diog1-weight-refinement) の右辺は有理数体で全て1なので一致します。
<!-- solution-end -->

<a id="ex-diog1-c01"></a>

### DIOG1-C01

- Level: C

数体の有限拡大 $L/K$ と非零元 $x\in K$ を取ります。固定した素点 $v$ の正規化対数寄与

$$
\frac{n_v}{[K:\mathbb Q]}\log_2 a_v(x)
$$

が、上の素点の同じ形式の寄与の和に等しいことを示してください。さらに $K\subset L\subset E$ の二段階で同じ結論になることを示してください。

<!-- solution-start -->
**詳細解答**

[局所重みの保存](#thm-diog1-weight-refinement) から $a_w(x)=a_v(x)$、$\sum_{w\mid v}n_w/[L:\mathbb Q]=n_v/[K:\mathbb Q]$。従って
$$
\sum_{w\mid v}\frac{n_w}{[L:\mathbb Q]}\log_2 a_w(x)
=\frac{n_v}{[K:\mathbb Q]}\log_2 a_v(x).
$$
$E$ の素点 $z$ をまず $L$ の素点 $w$ ごとにまとめます。上の式を $E/L$ と $w$ に適用すると内側の和は $n_w\log_2 a_w(x)/[L:\mathbb Q]$。

これを $w\mid v$ で足し、再度上の式を使うと $n_v\log_2 a_v(x)/[K:\mathbb Q]$ を得ます。各固定素点の上の個数は有限なので和の順序の問題はありません。
<!-- solution-end -->

次講では、積公式で共通スカラー倍を消し、局所重みの保存で数体の選択を消します。
