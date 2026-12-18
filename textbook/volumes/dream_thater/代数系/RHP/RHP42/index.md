# RHP42 塔の定数項・交換恒等式と収束範囲

前提：[RHP20 theta核と周期写像の高さ](../RHP20/index.md)、[RHP33 外部定理と原典の仮定](../RHP33/index.md)、[RHP41 積公式と捻り付き格子の行列式比](../RHP41/index.md)。

## 1. 積分を交換する二つの理由

前講の行列式比では、Rallis作用素の比が残りました。theta積分のノルムを計算するには、群上の積分を別の群上の積分やEuler積へ移す必要があります。ここで混同しやすいのが、絶対収束に基づく二重積分の交換と、等階数の塔の定数項を用いた交換です。前者の定理を収束境界へ代入するだけでは後者を得られません。

## 2. 局所Tate積分

局所体 $F$ が非Archimedes体の場合、$O$ を整数環、$\pi$ を一様化元、$v$ を $v(\pi)=1$ とした付値、$q$ を剰余体 $O/\pi O$ の位数とします。

ここでは乗法測度と整合するように絶対値を $|x|=q^{-v(x)}$ と規格化します。[RHP41の素点の絶対値](../RHP41/index.md#def-rhp41-place-normalization) と比較すると、数体の有限素点では $q=p^{f_\lambda}$ なので、

$$
q^{-v(x)}=p^{-f_\lambda v(x)}=|x|_\lambda^{n_\lambda}
$$

です。複素素点では通常の絶対値の二乗 $|z|_{\mathbb C}=|z|^2$ を用います。

$\chi:F^\times\to\mathbb C^\times$ は連続な乗法指標（$\chi(xy)=\chi(x)\chi(y)$）、$\phi$ は急減少する試験関数（有限素点では局所定数かつコンパクト台）です。

乗法Haar測度 $d^\times x$ は $F^\times$ 上の乗法による変数変換で不変な測度です。正の実数 $a$ の複素冪は $a^s=\exp(s\log a)$ とし、絶対値は $a^{\Re s}$ になります。

<a id="def-rhp42-tate-integral"></a>

<!-- formal-statement-start -->
> **定義（局所Tate積分）**
>
> 局所体 $F$、連続な乗法指標 $\chi:F^\times\to\mathbb C^\times$、試験関数 $\phi$、乗法Haar測度 $d^\times x$ を固定し、前述の絶対値の規約を用いる。絶対収束する $s\in\mathbb C$ について
>
$$
Z(\phi,\chi,s)=\int_{F^\times}\phi(x)\chi(x)|x|^s\,d^\times x
$$
>
> を局所Tate積分とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp42-tate-integral -->
**定義の確認**

$F=\mathbb Q_p$、$\phi=1_{\mathbb Z_p^\times}$、$\chi=1$、単元群の乗法測度1とします。$1_A$ は集合 $A$ の指示関数です。単元群はコンパクトかつ開閉なので、その指示関数は局所定数でコンパクト台を持ちます。

定数指標は連続で乗法的です。単元 $u$ は $v(u)=0$ なので $|u|^s=1$、単元の外では $\phi=0$ です。従って

$$
\int_{F^\times}\left|\phi(x)\chi(x)|x|^s\right|\,d^\times x
=\int_{\mathbb Z_p^\times}1\,d^\times x=1.
$$

全 $s$ について絶対収束し $Z=1$ です。台を整数環全体に広げると無限個の付値殻を足す必要があります。
<!-- definition-example-end -->

不分岐指標は $O^\times$ 上で自明な指標、ユニタリ指標は値の絶対値が1の指標です。複素側では $z=x+iy$ とし、$dx\,dy$ は平面のLebesgue測度です。Gamma関数は $\Re s>0$ で $\Gamma(s)=\int_0^\infty e^{-u}u^{s-1}\,du$ と定義します。

<a id="prop-rhp42-tate-factors"></a>

<!-- formal-statement-start -->
> **命題（二種類の局所Tate因子）**
>
> 非Archimedes局所体で $\phi=1_O$、$\chi$ は不分岐ユニタリ指標、$\alpha=\chi(\pi)$、単元群の乗法測度1とする。$\Re s>0$ で
>
$$
Z(\phi,\chi,s)=(1-\alpha q^{-s})^{-1}.
$$
>
> 複素体で $d^\times z=2\,dx\,dy/|z|^2$、$\chi=1$、$\phi(z)=e^{-2\pi|z|^2}$ とする。$\Re s>0$ で
>
$$
Z(\phi,1,s)=(2\pi)^{1-s}\Gamma(s).
$$

<!-- formal-statement-end -->

### 証明の見取り図

有限素点では付値殻に分割し、複素素点では極座標で半径の積分にします。

<!-- proof-start -->
### 証明

有限素点では $O\setminus\{0\}=\bigsqcup_{k\ge0}\pi^k O^\times$。各殻の乗法測度は1、$|\pi^ku|^s=q^{-ks}$、$\chi(\pi^ku)=\alpha^k$ です。絶対値の和は $\sum_{k\ge0}q^{-k\Re s}<\infty$ なので等比級数を足せます。

複素素点では $z=re^{i\theta}$、$dx\,dy=r\,dr\,d\theta$ として

$$
Z=4\pi\int_0^\infty e^{-2\pi r^2}r^{2s-1}\,dr.
$$

半径 $r>0$ を積分変数とし、$s$ を固定します。$u=2\pi r^2$ は $r>0$ から $u>0$ への単調な全単射で、導関数は

$$
\frac{du}{dr}=4\pi r>0,\qquad r^2=\frac{u}{2\pi}.
$$

置換積分で $du=4\pi r\,dr$ と書けるのはこの導関数によります。まず $0<\varepsilon<R$ として $r\in[\varepsilon,R]$ の積分で置換し、その後 $\varepsilon\downarrow0,R\uparrow\infty$ とします。

$$
4\pi r^{2s-1}\,dr
=(r^2)^{s-1}(4\pi r\,dr)
=\left(\frac{u}{2\pi}\right)^{s-1}du.
$$

これを代入して $(2\pi)^{1-s}\int_0^\infty e^{-u}u^{s-1}du$ を得ます。原点では $\Re s>0$ が必要で、無限遠では指数減衰により収束します。
<!-- proof-end -->

## 3. 分岐した指標とGauss積分

有限素点で加法指標 $\psi$（$\psi(x+y)=\psi(x)\psi(y)$、値の絶対値は1）の導手を $O$（$O$ 上で自明、$\pi^{-1}O$ 上で非自明）とし、加法Haar測度の $\operatorname{vol}(O)=1$ とします。

$\chi$ は $O^\times$ 上の導手1のユニタリ指標、すなわち $1+\pi O$ 上で自明、$O^\times$ 上で非自明です。有限剰余体上の指標の相殺が、分岐素点のノルムを決めます。

<a id="prop-rhp42-gauss"></a>

<!-- formal-statement-start -->
> **命題（導手1の局所Gauss積分）**
>
> 上の規約で $a\in F$ に対し
>
$$
I(a)=\int_{O^\times}\chi(u)^{-1}\psi(au)\,du.
$$
>
> $I(a)$ は $v(a)=-1$ の場合を除いて0である（$a=0$ でも0）。$a=\pi^{-1}b$、$b\in O^\times$ なら
>
$$
I(a)=\chi(b)g,\qquad
g=q^{-1}\sum_{x\in\mathbb F_q^\times}\chi(x)^{-1}\psi(\pi^{-1}\tilde x),\quad
|g|=q^{-1/2}.
$$
>
> $\tilde x$ は任意の持ち上げである。
<!-- formal-statement-end -->

### 証明の見取り図

単元を剰余類に分解し、導手と加法指標の直交性で場合分けします。

<!-- proof-start -->
### 証明

$v(a)\ge0$ または $a=0$ では $\psi(au)=1$ です。$\chi$ が非自明なので、ある単元 $b$ で $\chi(b)\ne1$、変数変換 $u=bv$ から $I=\chi(b)^{-1}I$、従って0です。

$v(a)\le-2$ なら、単元剰余類 $u_0+\pi O$（$u_0\in O^\times$）を取ります。各元は

$$
u=u_0+\pi x=u_0(1+\pi x/u_0),\quad x\in O
$$

と表せるため、$\chi(u)=\chi(u_0)$ です。一方、加法指標は

$$
\psi(au)=\psi(au_0)\psi(a\pi x)
$$

と分解されます。後半は $O$ 上で非自明です。実際、$v(a\pi)\le-1$ なら $a\pi O$ は $\pi^{-1}O$ を含みます。

$J=\int_O\psi(a\pi x)\,dx$ とおくと、$\psi(a\pi x_0)\ne1$ となる $x_0\in O$ による平行移動で

$$
J=\int_O\psi(a\pi(x+x_0))\,dx=\psi(a\pi x_0)J
$$

となるため $J=0$ です。変数変換 $u=u_0+\pi x$ の加法測度の係数 $q^{-1}$ を掛けても0です。

$v(a)=-1$ なら両指標が剰余類で一定です。$O$ は $q$ 個の加法的剰余類の非交和で、それぞれ平行移動で同じ測度を持つので、各類の加法測度は $1/q$ です。

$a=\pi^{-1}b$ として $x\mapsto b^{-1}x$ と変数変換すると $I(a)=\chi(b)g$ です。有限体の非自明加法指標を $\Psi(x)=\psi(\pi^{-1}\tilde x)$、$S=qg$ と書けば

$$
|S|^2=\sum_{x,y\ne0}\chi(x/y)^{-1}\Psi(x-y)
=\sum_{t\ne0}\chi(t)^{-1}\sum_{y\ne0}\Psi((t-1)y).
$$

$t=1$ の内和は $q-1$、$t\ne1$ では全体の和0から $y=0$ の1を引いて $-1$ です。$\sum_{t\ne0}\chi(t)^{-1}=0$ なので $|S|^2=q-1+1=q$、$|g|=q^{-1/2}$ です。
<!-- proof-end -->

例えば $q=3$ の二次指標なら $S=e^{2\pi i/3}-e^{4\pi i/3}=i\sqrt3$ です。積分の二乗ノルムは $1/3$ になります。測度を別規約に変えるなら [RHP33の測度変更](../RHP33/index.md#prop-rhp33-measure) に従い係数も変えます。

## 4. 塔の定数項と等階数の条件

ユニタリ群の塔とは、Hermitian空間に双曲平面（等方的な二つの直線が互いに非退化に対をなす二次元空間）を加えていく系列です。Hermitian形式が任意の二元の組について零になる部分空間を固定する放物部分群のうち、そのユニポテント根基（対角ブロックが単位行列になる部分）を $N$ とします。$k$ は基礎数体、$\mathbb A$ はそのアデール環です。

保型関数 $F$ の定数項はこの部分群の有理点で割った商上の平均に相当し、測度 $dn$ を固定して

$$
F_N(g)=\int_{N(k)\backslash N(\mathbb A)}F(ng)\,dn
$$

と書きます。零周波数を取り出すため、非零の指標に沿った項は直交性で消えます。

[Liu §36.1.3](https://arxiv.org/abs/2611.38136v2) では双曲平面を一つ除いた塔について、定数項を

$$
(\Theta_{\rm old}^{+})_N=\gamma_{{\rm plane},\nu}\Theta_{\rm new}^{+},
\qquad
(\Theta_{\rm old}^{-})_N=\kappa_A\Theta_{\rm new}^{-}
$$

の形に整理します。ここで $\Theta^\pm$ は同節で選んだ互いに対応するtheta関数、$\gamma_{{\rm plane},\nu},\kappa_A$ は各平面の積分で現れる係数です。係数の導出では有限素点のブロック行列が三角形に分かれ、行列式が $\det(RG)\,a\,u\,\det[p;Y]$ の形になります。零周波数の積分の質量を1とする測度では余分な三角成分が消え、単元の積分に前節の [導手1の局所Gauss積分](#prop-rhp42-gauss) が適用できます。複素素点のGaussian半径積分は [二種類の局所Tate因子](#prop-rhp42-tate-factors) と同じ方法で評価します。

この手順は、選択した有限データ、指標の導手、固定した実ベクトルに依存します。任意のtheta関数の定数項が同一の係数になるという意味ではありません。

ここから $N$ は先ほどの部分群ではなく固定稿 §36.1 の整数の次元パラメータとします。$a,b$ は同稿の階数パラメータで、$N=a+b$、$a-b=2t$ とし、各空間の負の符号の個数を $q(W),q(V),q(U)$ と書きます。要求される条件は

$$
q(W)=q(V)+q(U),\qquad
2q(W)+2\le N\le2\mu_\tau+2q(W).
$$

ここで $\mu_\tau$ は実データの重みの許容幅を指定する同節の量です。有限素点では指定の単模格子を使用します。指標 $\nu$ から得るHecke指標

$$
\nu^{\rm bc}(z)=\nu(z/\bar z)
$$

は分裂素点の選択集合 $S$ とその共役集合以外で不分岐です。各 $w\in S$ では非自明な剰余体指標から得られるものとします。これらの条件と有限素点の選択を保持して塔を比較します。

### 4.1 一平面の除去に伴う相対因子

同節の正の規格化因子は、非負整数の添字 $j$ と、分岐側の剰余体の位数 $q_w$ を使い、以下の有限な $L$ 値が非零である場合に

$$
M_\nu(j)=\prod_{w\in S}q_w^{j^2}
\prod_{k=1}^j |L^S(k,\nu)|^2,\qquad j\ge0
$$

と表されます。$L^S$ は指定の有限素点を除いたHecke $L$ 関数です。非零性が確認された因子に対して $M_\nu(-j)=M_\nu(j)^{-1}$ と延長します。空積から $M_\nu(0)=1$ です。従って

$$
\frac{M_\nu(j+1)}{M_\nu(j)}
=\prod_{w\in S}q_w^{2j+1}|L^S(j+1,\nu)|^2.
$$

負の整数 $e=-j<0$ では $M_\nu(e+1)/M_\nu(e)=M_\nu(j)/M_\nu(j-1)$ なので、評価に使うMellin指数は $j>0$ です。負の指数のTate積分を絶対収束すると仮定しているわけではありません。

Liu §36.1.3 の一平面除去では大きい側の階数 $a'$ と元の階数 $N'$ が共に2減るので、差 $e=a'-N'/2$ は1減ります。除去後を $e$ とすれば除去前は $e+1$ です。同節の局所積分計算を入力として

$$
|\gamma_{{\rm plane},\nu}|^2 M_\nu(e)
=C_{\rm plane}^2 M_\nu(e+1)
$$

を用います。$C_{\rm plane}>0$ は指標に依存しない規格化係数です。定数項を二方向で取ると、絶対値1の座標変換係数 $\epsilon$ を用いて $c_{\rm new}=\epsilon c_{\rm old}\kappa_A/\gamma_{{\rm plane},\nu}$ です。$\gamma_{{\rm plane},\nu}\ne0$、$\kappa_A\ne0$ を前提として $D_{\rm new}=D_{\rm old} C_{\rm plane}^2/|\kappa_A|^2$ と定めれば

$$
D_{\rm new}|c_{\rm new}|^2 M_\nu(e)^{-1}
=D_{\rm old}|c_{\rm old}|^2 M_\nu(e+1)^{-1}.
$$

実際、左辺に $c_{\rm new},D_{\rm new}$ を代入すると $D_{\rm old}|c_{\rm old}|^2 C_{\rm plane}^2/(|\gamma_{{\rm plane},\nu}|^2 M_\nu(e))$ となり、局所積分の等式を入れると右辺が得られます。これを繰り返せば塔全体で正規化比が保存されます。$c_{\rm old}=0$ の場合にもこの等式は成立します。正規化された比の保存と、基準値の非零性は別の問題です。

### 4.2 等階数の強近似

[Liu §35.1](https://arxiv.org/abs/2611.38136v2) の等階数では、指定した分裂有限素点で $SU(W_0)$ が $SL_{2j}$ 型（$j\ge1$）となります。特殊ユニタリ群はこの設定で単連結・絶対概単純であり、選んだ素点で非コンパクトです。強近似定理を適用する際には、この素点における不変性、有理点による左不変性、他の有限素点の開部分群による右不変性、連続性を合わせます。

具体的には、連続な関数がある稠密部分群の作用で不変なら、その閉包でも不変です。$g_n\to g$ かつ $F(xg_n)=F(x)$ なら連続性から $F(xg)=F(x)$ です。強近似はこの稠密性を供給します。

ただし行列式を持つユニタリ群全体 $U(W_0)$ に同じ定理をそのまま適用することはできません。行列式トーラスの寄与はLevi部分で別に処理します。

## 5. doublingと絶対収束範囲

大きい群のtheta積分の二乗ノルムを展開すると、小さい群の二つの変数を持つ積分が出ます。これを doubled kernel にまとめる操作がdoublingの出発点です。

ここでは [RHP33の測度変更による内積と係数の変換](../RHP33/index.md#prop-rhp33-measure) と同じく、関数の内積を第1変数で線形、第2変数で共役線形とする規約を用います。前講の座標の内積とは引数の順序が逆ですが、二乗ノルムはいずれも同じです。

<a id="prop-rhp42-doubling"></a>

<!-- formal-statement-start -->
> **命題（絶対収束下の二重積分恒等式）**
>
> $\sigma$-有限測度空間 $(X,\mu),(Y,\nu)$ と可測関数 $K:X\times Y\to\mathbb C$ について、可測関数 $f:Y\to\mathbb C$ とする。ほとんど全ての $x$ で $\int_Y|K(x,y)f(y)|\,d\nu(y)<\infty$ とし、さらに
>
$$
\int_X\int_{Y^2}|K(x,y)f(y)\overline{K(x,z)f(z)}|\,d\nu(y)d\nu(z)d\mu(x)<\infty
$$
>
> とする。$Tf(x)=\int_Y K(x,y)f(y)d\nu(y)$ とおくと
>
$$
\|Tf\|_2^2
=\int_{Y^2}f(y)\overline{f(z)}
\left(\int_X K(x,y)\overline{K(x,z)}\,d\mu(x)\right)d\nu(y)d\nu(z).
$$
>
> 内側の積分は重み $f(y)\overline{f(z)}$ が非零の場所で定義すればよく、零の場所では積を0とする。
<!-- formal-statement-end -->

### 証明の見取り図

二乗ノルムを積の形で展開し、絶対可積分性を確かめた上で積分順序を変えます。

<!-- proof-start -->
### 証明

ほとんど全ての $x$ で絶対収束するため、積を展開できます。

$$
|Tf(x)|^2=\int_{Y^2}K(x,y)f(y)
\overline{K(x,z)f(z)}\,d\nu(y)d\nu(z).
$$

右辺の絶対値の積分は $\left(\int_Y|K(x,y)f(y)|\,d\nu(y)\right)^2$ です。仮定によりこれを $X$ 上で積分した値が有限なので $Tf$ は二乗可積分です。

[Fubiniの定理](../../../解析系/F0/F0-00D2C/index.md#thm-f0-00d2c-02) により三重積分で $X$ を最内側に移せます。$f(y)\overline{f(z)}$ は $x$ に依存しないため外へ出せます。重みが非零のほとんど全ての $(y,z)$ では、この定数で絶対積分の上界を割ることにより内側の核積分も絶対収束します。零の場所では積を0とします。
<!-- proof-end -->

### 5.1 Weilの範囲とRallis公式

[Rubinsteinの解説 v1.5.15, Step 14(a)–(d)](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) では、塔の定数項、Siegel–Weil公式、doublingによるRallis公式を順に区別しています。特に同稿の記号では $m>2n$ の収束範囲を用います。$m,n$ は比較するHermitian空間側の次元パラメータであり、境界 $m=2n$ はこの不等式を満たしません。

上の [絶対収束下の二重積分恒等式](#prop-rhp42-doubling) の内側が theta 積分であるとき、収束するSiegel–Weil公式の仮定を満たすセクションと測度を採用してEisenstein級数に置き換えます。doubling積分を局所積分へ分解してRallis内積公式を適用します。定数関数 $1$ はコンパクトな商では二乗可積分で、ノルム二乗は商の体積ですが、非コンパクトな商での適用は別に判定する必要があります。

Step 14(d) の定数関数に対する計算では $z>1$ の範囲に不分岐Euler積を使う経路と、$z=1$ に対して等階数・階数2の交換を使う経路が区別されます。解析接続によって右辺に値が得られることと、元の積分がその値に絶対収束することは別です。[RHP33の外部定理の照合](../RHP33/index.md#prop-rhp33-transfer) と同じく、各適用には範囲・データ・測度の対応が必要です。

例えば $\int_0^1 x^{s-1}dx=1/s$ は $\Re s>0$ で成立します。$s=-1$ では右辺の有理関数は $-1$ ですが、左辺の広義積分 $\int_0^1 x^{-2}dx$ は発散します。

## 6. 等階数における交換恒等式

[Liu §36.1.6](https://arxiv.org/abs/2611.38136v2) は定値側のコンパクトな群の商で二つの積分を比較します。以下ではその最後のノルム計算を、測度と定数の関係まで書き下します。$J$ をその商、$v_J>0$ を体積、$v_0>0$ を共通の規格化体積とします。

$M=M_\nu(k)$ は整数の階数差 $k$ に対応する正の局所・大域因子（反対側は $M_\nu(-k)$）、$B,C$ は正の共通ノルム規格化です。

<a id="thm-rhp42-exchange"></a>

<!-- formal-statement-start -->
> **定理（等階数の交換による相対ノルム）**
>
> 測度 $dh$ を持ち全体積 $0<v_J<\infty$ の空間 $J$ と、その積測度に関して $J^2$ 上で絶対可積分な核 $K$ を取る。$dg$ と $dh$ は同じ測度で、添字は積分変数を表す。複素定数 $c_+,c_-,\zeta_0$、正数 $v_0,B,C,M$、非負数 $R$ が
>
$$
\int_J K(g,h)\,dh=c_+v_0,\qquad
c_-\int_J K(h,g)\,dh=v_0\zeta_0
$$
>
> をほとんど全ての $g$ で満たし、
>
$$
B|c_+|^2=MR,\qquad C|c_-|^2=M^{-1}R
$$
>
> とする。このとき $c_+c_-=\zeta_0$ かつ $R=\sqrt{BC}\,|\zeta_0|$ である。
<!-- formal-statement-end -->

### 証明の見取り図

両方の式を全体積分し、変数交換をしてからノルム式を掛けます。零かもしれない係数で割りません。

<!-- proof-start -->
### 証明

第一式を $g$ について積分すると $\int_{J^2}K(g,h)\,dg\,dh=c_+v_0 v_J$。第二式を積分すると $c_-\int_{J^2}K(h,g)\,dg\,dh=v_0\zeta_0 v_J$ です。絶対可積分性から二つの二重積分は変数名の交換で等しくなります。$v_0v_J>0$ で割れば $c_+c_-=\zeta_0$ です。ノルム式を掛けると

$$
BC|c_+c_-|^2=MM^{-1}R^2=R^2.
$$

$R\ge0$ より結論です。$\zeta_0=0$ の場合でも成立し、$\zeta_0\ne0$ なら $R>0$ です。

例えば体積1の一点空間で $K=2,v_0=1,c_+=2,c_-=1,\zeta_0=2,B=C=1,M=2,R=2$ とすれば全ての仮定を満たします。二つの積分はともに2で、$|c_+|^2=4=MR$、$|c_-|^2=1=M^{-1}R$ です。
<!-- proof-end -->

この計算が捻りに依存しない相対ノルムを与えるためには、$B,C,\zeta_0$ が捻りを変えても固定されることと、二つのノルム式で本当に逆数の因子を使うことが必要です。Liuの固定稿では定値商のコンパクト性と連続な核により二重積分は絶対可積分です。基準側の非零性は別途必要であり、交換恒等式そのものから自動的には出ません。

### 6.1 適用経路の整理

| 入力 | 必要な確認 | 得られる結論 |
| --- | --- | --- |
| 塔の定数項 | 放物部分群、測度、零周波数、指標の導手 | 小さいtheta関数と積分因子 |
| 強近似 | 特殊ユニタリ群、分裂素点、連続性 | 等階数の不変性 |
| Siegel–Weil・doubling | $m>2n$、セクション、絶対収束、測度 | 内積をEisenstein・局所積分で表す |
| 階数2の交換 | 定値商、共通体積、逆数因子、基準非零性 | 等階数端点の相対ノルム |

階数2の端点は最後の行の仮定で扱います。最初の三行を単に同じ記号で書き直したものではありません。原典の個々の群に対する強近似やSiegel–Weil・Rallisの深い定理はここで証明するのではなく、指定された条件下で使う外部入力です。

## 7. 演習

<a id="ex-rhp42-a1"></a>

### A1. 有限素点の等比級数
- Level: A
- ID: RHP42-A1

$q=5,\alpha=1,s=2$ で不分岐Tate積分を求めてください。

<!-- solution-start -->
**詳細解答**

[二種類の局所Tate因子](#prop-rhp42-tate-factors) の殻分解で、乗法測度は各殻で1、$\alpha=1$ なので各殻の寄与は $5^{-2k}$。$\sum_{k\ge0}(1/25)^k=1/(1-1/25)=25/24$。絶対収束します。
<!-- solution-end -->

<a id="ex-rhp42-a2"></a>

### A2. 複素素点のGaussian
- Level: A
- ID: RHP42-A2

複素Tate積分で $s=2$ とします。値を求めてください。

<!-- solution-start -->
**詳細解答**

[二種類の局所Tate因子](#prop-rhp42-tate-factors) より $(2\pi)^{-1}\Gamma(2)$。$u$ について部分積分すると

$$
\Gamma(2)=\lim_{R\to\infty}\left([-u e^{-u}]_0^R+\int_0^R e^{-u}du\right)
=\lim_{R\to\infty}(-R e^{-R}+1-e^{-R})=1.
$$

従って $1/(2\pi)$。
<!-- solution-end -->

<a id="ex-rhp42-a3"></a>

### A3. 導手1のGauss和
- Level: A
- ID: RHP42-A3

$\mathbb F_3$ の非自明二次指標と $\Psi(x)=e^{2\pi ix/3}$ に対して規格化Gauss和 $g$ を計算してください。

<!-- solution-start -->
**詳細解答**

$\chi(1)=1,\chi(2)=-1$ なので $g=(e^{2\pi i/3}-e^{4\pi i/3})/3=i\sqrt3/3$。二乗絶対値は $1/3$ です。
<!-- solution-end -->

<a id="ex-rhp42-a4"></a>

### A4. 収束境界
- Level: A
- ID: RHP42-A4

$m=6,n=3$ と $m=7,n=3$ は本文の収束条件を満たすか判定してください。

<!-- solution-start -->
**詳細解答**

$2n=6$。前者は等号なので $m>2n$ を満たしません。後者は $7>6$ です。ただし後者でもセクションや測度の仮定を別に確認します。
<!-- solution-end -->

<a id="ex-rhp42-b1"></a>

### B1. 有限素点で高い負付値
- Level: B
- ID: RHP42-B1

$v(a)=-2$ で導手1のGauss積分が0になる理由を単元剰余類ごとに説明してください。

<!-- solution-start -->
**詳細解答**

[導手1の局所Gauss積分](#prop-rhp42-gauss) の証明と同じく、$u=u_0+\pi x=u_0(1+\pi x/u_0)$、$x\in O$ とすると指標 $\chi(u)=\chi(u_0)$ は一定です。

加法指標は $\psi(au_0)\psi(a\pi x)$ で $v(a\pi)=-1$。後者は $O$ 上で非自明なので、ある $x_0$ の平行移動で積分が $\psi(a\pi x_0)\ne1$ 倍されます。従って積分は0。全剰余類の和も0です。
<!-- solution-end -->

<a id="ex-rhp42-b2"></a>

### B2. doublingを有限集合で計算
- Level: B
- ID: RHP42-B2

$X=Y=\{1,2\}$ に数え上げ測度、$K=\begin{pmatrix}1&2\\3&4\end{pmatrix},f=(1,-1)$ とします。二通りでノルムを求めてください。

<!-- solution-start -->
**詳細解答**

$Tf$ は各行について $K(x,1)-K(x,2)$ なので $Tf=(-1,-1)$、二乗ノルムは2です。[絶対収束下の二重積分恒等式](#prop-rhp42-doubling) では核の $(y,z)$ 成分を $\sum_x K(x,y)K(x,z)$ で求めます。ここでは全成分が実数なので共役転置は通常の転置と一致し、doubled kernel は

$$
K^TK=\begin{pmatrix}10&14\\14&20\end{pmatrix}
$$

となり、$f^TK^TKf=10-14-14+20=2$ です。有限集合なので絶対可積分です。
<!-- solution-end -->

<a id="ex-rhp42-b3"></a>

### B3. 稠密性と連続性
- Level: B
- ID: RHP42-B3

連続関数 $F:\mathbb R\to\mathbb C$ が全有理数 $q$ について $F(x+q)=F(x)$ を満たすとします。定数であることを示し、連続性を除いた反例を挙げてください。

<!-- solution-start -->
**詳細解答**

任意の $t$ に有理数列 $q_n\to t$ を選ぶと $F(t)=\lim_n F(q_n)=F(0)$。連続性がなければ有理数の指示関数 $1_{\mathbb Q}$ は有理数による平行移動で不変ですが定数ではありません。強近似でも稠密性だけでなく連続性が必要です。
<!-- solution-end -->

<a id="ex-rhp42-c1"></a>

### C1. 交換恒等式の規格化
- Level: C
- ID: RHP42-C1

$B=4,C=9,\zeta_0=2,M=16$ とする。交換恒等式から $R,|c_+|,|c_-|$ を求め、第二ノルム式の $M^{-1}$ を誤って $M$ にした場合と比較してください。

<!-- solution-start -->
**詳細解答**

[等階数の交換による相対ノルム](#thm-rhp42-exchange) の正しい式を掛けると $R^2=4\cdot9\cdot4=144$ なので $R=12$。第一式と第二式から

$$
|c_+|^2=\frac{16\cdot12}{4}=48,\qquad
|c_-|^2=\frac{12}{16\cdot9}=\frac1{12}.
$$

従って $|c_+|=4\sqrt3,|c_-|=1/(2\sqrt3)$、積は2です。誤って両式に $M$ を使うと $M^2R^2=144$ となり、$R=12/16=3/4$ です。捻りに依存しないという結論が失われます。
<!-- solution-end -->

## 8. 参考文献と次講

- [Liu, Part V, §§35.1, 36.1.3, 36.1.6](https://arxiv.org/abs/2611.38136v2)：等階数、定数項、交換恒等式。
- [Rubinstein, v1.5.15, Step 14(a)–(d)](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)：塔、Siegel–Weilの収束範囲、Rallis公式と階数2の端点。

次講ではFock空間のhook数、Hall代数とGiambelli再帰から局所規格化因子を調べます。
