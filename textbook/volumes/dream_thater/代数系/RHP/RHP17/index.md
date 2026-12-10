# RHP17 ほぼ直交性と次元評価

前提講座：[RHP16 Bessel–Poincaré級数と周期写像](../RHP16/index.md)、[AFR22 Rallis内積公式・相対跡公式への入口](../../AFR/AFR22/index.md)、[LA6 スペクトル・二次形式・極分解・複素特異値分解](../../../基礎科目/LA/LA6/index.md)。

## 1. 周期を測る列は何方向を見ているか

[RHP16のBessel級数の絶対収束と展開](../RHP16/index.md#thm-rhp16-unfold) により、周期の関係式を積分の関係式へ移した。そこで得られるのはまず可積分な関数である。今講では実際に各級数が有限次元の保型形式の内積空間に属するという入力の下で、その列の像が何次元を張るかを調べる。単独の列が非零であっても、多数の列が同じ直線に乗れば広い空間を測れない。

例えば標準基底 $e_1,e_2$ を持つ $\mathbb C^2$ で、二本の単位ベクトル $e_1,e_1$ は同方向だが $e_1,e_2$ は直交する。内積を全組について並べればこの違いが分かる。原資料では、列をまとめるラベル $u$（word、構成で選ぶ有限個の局所データの組）ごとに規格化体積が違うので、まず規格化して比較する。

以下、[複素内積](../../../基礎科目/LA/LA5/index.md#def-la5-complex-inner-product) は第1変数に反線形、第2変数に線形とする。異なる空間の間の線形写像 $A:V\to H$ にも [有限次元随伴](../../../基礎科目/LA/LA5/index.md#def-la5-adjoint) の条件を拡張し、$A^*:H\to V$ を $\langle Ax,y\rangle_H=\langle x,A^*y\rangle_V$ で定める。両空間の正規直交基底を取り、写像とその表現行列を同じ記号 $A$、ベクトルとその座標列を同じ記号 $x,y$ で表すと

$$
\langle Ax,y\rangle_H=(Ax)^*y=x^*A^*y.
$$

従って共役転置行列が随伴の条件を満たす。一意性は二つの候補の差を $B$ として、任意の $x,y$ に対する $\langle x,By\rangle_V=0$ に $x=By$ を入れれば従う。矩形行列 $A=(a_{ij})$ の成分の絶対値の二乗を全て足した量を

$$
\|A\|_{\mathrm{HS}}^2=\sum_{i,j}|a_{ij}|^2
=\operatorname{tr}(A^*A)
$$

と書く。これは Hilbert–Schmidt ノルムの二乗であり、右辺の跡は対角成分の和である。基底の変更がユニタリ行列 $U,V$ で表されるなら、$\operatorname{tr}((UAV)^*(UAV))=\operatorname{tr}(V^*A^*AV)=\operatorname{tr}(A^*A)$ である。最後は $\operatorname{tr}(XY)=\sum_{i,j}X_{ij}Y_{ji}=\operatorname{tr}(YX)$ による。従ってこの量は正規直交基底の選択に依存しない。

各ラベル $u$ に対する級数写像を $\mathcal P_u$、正の規格化係数を $c_u$ とし、$c_u^{-1/2}$ を掛けて列の尺度をそろえる。二つの規格化写像 $L_u,L_v$ の出力の内積は

$$
\langle L_ux,L_vy\rangle_{\mathcal H}
=\langle x,L_u^*L_vy\rangle_{\mathcal C_u}.
$$

このように出力の重なりを入力空間間の写像に戻したものが Gram ブロックである。$u=v$ は同じラベル内、$u\ne v$ は異なるラベル間を測る。

<a id="def-rhp17-normalized-bessel-gram"></a>

<!-- formal-statement-start -->
> **定義（Bessel列の規格化Gram作用素）**
>
> $W$ を有限非空集合、$\mathcal H$ を複素有限次元内積空間とする。各 $u\in W$ について複素有限次元内積空間 $\mathcal C_u$、線形写像 $\mathcal P_u:\mathcal C_u\to\mathcal H$、数 $c_u>0$ を取る。$L_u=c_u^{-1/2}\mathcal P_u$ とおくとき

$$
K_{uv}=L_u^*L_v:\mathcal C_v\longrightarrow\mathcal C_u
$$

> を Bessel列の規格化Gram作用素とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp17-normalized-bessel-gram -->
**定義の確認**

$W=\{1,2\}$、$\mathcal H=\mathbb C^2$、$\mathcal C_1=\mathcal C_2=\mathbb C$ に標準内積を入れる。いずれも有限次元で、$\mathcal P_1(z)=(2z,0)$、$\mathcal P_2(z)=(z,iz)$ は固定ベクトルの複素数倍なので複素線形である。$c_1=4,c_2=2$ は正。入力の基底 $1$ の像を出力の標準基底で座標表示すれば、規格化した写像の列行列は

$$
L_1=\begin{pmatrix}1\\0\end{pmatrix},
\qquad L_2=\frac1{\sqrt2}\begin{pmatrix}1\\i\end{pmatrix}.
$$

先に示した矩形写像の随伴の関係により、各 $K_{uv}$ は $\mathbb C\to\mathbb C$ のスカラー倍写像で、その係数は列行列の共役転置と列行列の積で求まる。

$$
\begin{aligned}
K_{11}&=(1,0)\begin{pmatrix}1\\0\end{pmatrix}=1,\\
K_{22}&=(1,-i)\begin{pmatrix}1\\i\end{pmatrix}/2=1,\\
K_{12}&=(1,0)\begin{pmatrix}1\\i\end{pmatrix}/\sqrt2=1/\sqrt2,\\
K_{21}&=(1,-i)\begin{pmatrix}1\\0\end{pmatrix}/\sqrt2=1/\sqrt2.
\end{aligned}
$$

つまり各列の長さは1だが、列どうしは直交していない。一般にも $\langle x,K_{uu}x\rangle=\|L_ux\|^2$ であり、$K_{vu}=K_{uv}^*$ が成立する。
<!-- definition-example-end -->

## 2. 対角誤差と非消滅

制限前の列空間の次元を $d_u^S=\dim\mathcal C_u$ とする（上付き $S$ は制限前を表すラベルで、べき乗ではない）。$I$ はその空間の恒等作用素、$\ker$ は零に写るベクトルの空間を表す。対角ブロックが恒等作用素に近ければ、零に送られる方向は少ない。零に送る方向は長さ1のはずのものを完全に失うため、二乗誤差を少なくとも1消費する。

<a id="lem-rhp17-poincare-nonvanishing"></a>

<!-- formal-statement-start -->
> **補題（対角Gram誤差による列の非消滅）**
>
> 上の規格化Gram作用素について、$e_0\ge0$ とし

$$
\|K_{uu}-I\|_{\mathrm{HS}}^2\le e_0d_u^S
$$

> とする。このとき $\dim\ker\mathcal P_u\le e_0d_u^S$。特に線形単射 $\iota_u:V_u\to\mathcal C_u$ の像の次元が $e_0d_u^S$ より大きければ、$\mathcal P_u\iota_u$ は零写像ではない。
<!-- formal-statement-end -->

### 証明の見取り図

核に沿う方向では誤差作用素の長さがちょうど1となる。その方向だけ二乗和を取る。

<!-- proof-start -->
### 証明

$L_u$ の核と $\mathcal P_u$ の核は $c_u>0$ により等しい。$L_ux=0$ なら $K_{uu}x=L_u^*L_ux=0$。逆に $K_{uu}x=0$ なら $\|L_ux\|^2=\langle x,K_{uu}x\rangle=0$ だから $L_ux=0$。

核の次元を $h$ とし、核の正規直交基底 $v_1,\ldots,v_h$ を [正規直交系の延長](../../../基礎科目/LA/LA5/index.md#thm-la5-orthonormal-extension) により全空間の基底 $v_1,\ldots,v_{d_u^S}$ に延ばす。最初の $h$ 本について $(K_{uu}-I)v_j=-v_j$ なので

$$
\|K_{uu}-I\|_{\mathrm{HS}}^2
=\sum_{j=1}^{d_u^S}\|(K_{uu}-I)v_j\|^2
\ge h.
$$

従って $\dim\ker\mathcal P_u\le e_0d_u^S$。もし $\mathcal P_u\iota_u=0$ なら $\iota_u(V_u)\subset\ker\mathcal P_u$ となり、次元条件に反する。
<!-- proof-end -->

たとえば $K_{uu}=\operatorname{diag}(1,1,0,1)$ なら誤差二乗和は1、$d_u^S=4$ で $e_0=1/4$ とできる。二次元の部分空間は一次元の核には入り切らない。一方、ちょうど一次元なら核そのものを選べるので、不等号は厳密に大きいことが必要である。

原資料の分岐列の次元については、補助素数 $T_u\ge2$ と実素点数 $f\ge1$（整数）、$d_u^S>0$ に対し、分岐列の次元を $d_u=d_u^S(1-1/(T_u-1))^f$ とする次元比を入力とする。$0\le y\le1$ なら $(1-y)^f\ge1-fy$：$f=1$ は等号で、$f$ から $f+1$ へは $(1-fy)(1-y)=1-(f+1)y+fy^2\ge1-(f+1)y$ で従う。$y=1/(T_u-1)$ を代入すると

$$
d_u^S-d_u\le \frac{f}{T_u-1}d_u^S
\le\frac{2f}{T_u}d_u^S.
$$

よって $T_u>8f$ なら $d_u>3d_u^S/4$、$e_0\le1/2$ なら上の [対角Gram誤差による列の非消滅](#lem-rhp17-poincare-nonvanishing) を適用できる。$T_u$ による次元比自体は分岐表現の計数に由来し、線形代数から出る式ではない。

## 3. 二乗平均から全体の次元へ

各 $u$ の中でほぼ等長であっても、違う $u$ の像が重なれば全体の次元は増えない。そこで $Q=\sum_u L_uL_u^*$ という $\mathcal H$ 上の作用素を使う。例えば $L_1,L_2$ がともに $e_1$ への単位列なら $Q=\operatorname{diag}(2,0)$、$e_1,e_2$ なら $Q=I_2$。跡はどちらも2、二乗の跡は前者4、後者2となり、二乗平均は重なりを検出する。

<a id="prop-rhp17-gram-second-moment"></a>

<!-- formal-statement-start -->
> **命題（Gram二乗平均による像の次元評価）**
>
> $W,\mathcal H,\mathcal C_u,L_u,K_{uv}$ を規格化Gram作用素の設定とする。$Q=\sum_{u\in W}L_uL_u^*$、$E=\sum_{u\in W}L_u(\mathcal C_u)$ と置く。このとき

$$
\begin{aligned}
\operatorname{tr}Q&=\sum_u\operatorname{tr}K_{uu},\\
\operatorname{tr}(Q^2)&=\sum_{u,v}\|K_{uv}\|_{\mathrm{HS}}^2,\\
(\operatorname{tr}Q)^2&\le \dim E\cdot\operatorname{tr}(Q^2).
\end{aligned}
$$

> $Q\ne0$ なら $\dim E\ge(\operatorname{tr}Q)^2/\operatorname{tr}(Q^2)$。
<!-- formal-statement-end -->

### 証明の見取り図

像の直交補空間と作用素の核を一致させ、非零固有値の個数を Cauchy–Schwarz の不等式で下から評価する。

<!-- proof-start -->
### 証明

まず $Q$ は [Hermitian半正定値作用素](../../../基礎科目/LA/LA6/index.md#def-la6-psd) であり、$\langle x,Qx\rangle=\sum_u\|L_u^*x\|^2$。これが零ならすべての $L_u^*x=0$、すなわち全ての像に直交する。逆も成立するため $\ker Q=E^\perp$。よって階数は $\dim E$。

跡の巡回性を矩形行列にも適用すると $\operatorname{tr}(L_uL_u^*)=\operatorname{tr}(L_u^*L_u)$。二乗については

$$
\begin{aligned}
\operatorname{tr}(Q^2)
&=\sum_{u,v}\operatorname{tr}(L_uL_u^*L_vL_v^*)\\
&=\sum_{u,v}\operatorname{tr}(L_v^*L_uL_u^*L_v)\\
&=\sum_{u,v}\operatorname{tr}(K_{uv}^*K_{uv}).
\end{aligned}
$$

[複素正規作用素のスペクトル定理](../../../基礎科目/LA/LA5/index.md#thm-la5-normal-spectral) を $Q=Q^*$ に適用する。非零固有値 $\lambda_1,\ldots,\lambda_h$ は正で、$h=\dim E$。Cauchy–Schwarzの不等式を実数列 $(1,\ldots,1)$ と $(\lambda_j)$ に使うと

$$
(\operatorname{tr}Q)^2=\left(\sum_{j=1}^h\lambda_j\right)^2
\le h\sum_{j=1}^h\lambda_j^2=h\operatorname{tr}(Q^2).
$$

$h=0$ の場合も両辺は0。$Q\ne0$ なら $\operatorname{tr}(Q^2)>0$ で割れる。
<!-- proof-end -->

この評価は $\mathcal H$ の次元を超えられない。$D_{\mathrm{all}}=\dim\mathcal H$ として $D_{\mathrm{all}}>0,\ Q\ne0,\ \eta\ge0$ かつ $\operatorname{tr}(Q^2)\le(1+\eta)(\operatorname{tr}Q)^2/D_{\mathrm{all}}$ なら、像は少なくとも $D_{\mathrm{all}}/(1+\eta)$ 次元を張る。例えば $D_{\mathrm{all}}=100,\eta=0.04$ なら整数性から97次元以上である（$100/1.04=96.15\ldots$）。少しの誤差を許すだけで、すべての方向を張るとは限らない。

### 分岐列への制限

実際には $\mathcal C_u$ の全部を使えるとは限らず、その部分空間 $V_u$ を選ぶ。$J_u:V_u\to\mathcal C_u$ を線形等長埋め込み（内積を保存する単射）とし、$d_u=\dim V_u$。随伴の条件から $\langle x,J_u^*J_uy\rangle=\langle J_ux,J_uy\rangle=\langle x,y\rangle$ なので $J_u^*J_u=I$。また $J_uJ_u^*$ は像の上で恒等作用素、像の直交補空間上で零なので像への直交射影である。$A_u=L_uJ_u$ に置き換えたときの誤差を求める。

<a id="lem-rhp17-gram-compression"></a>

<!-- formal-statement-start -->
> **補題（等長埋め込みによるGram圧縮）**
>
> 複素行列 $X$ を $a\times b$、$J,J'$ をそれぞれ $a\times d,b\times d'$ とし、$J^*J=I_d,\ (J')^*J'=I_{d'}$ とする。
>
> このとき

$$
\|J^*XJ'\|_{\mathrm{HS}}\le\|X\|_{\mathrm{HS}}.
$$

> さらに $a=b,\ J'=J,\ \|X-I\|_{\mathrm{HS}}^2\le e a$（$e\ge0$）なら

$$
|\operatorname{tr}X-\operatorname{tr}(J^*XJ)-(a-d)|
\le\sqrt{(a-d)ea}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

射影するとベクトルの長さは増えない。一方、跡の損失は落とした方向数とその方向での誤差に分解できる。

<!-- proof-start -->
### 証明

$J J^*$ は自己随伴かつ $(JJ^*)^2=J(J^*J)J^*=JJ^*$ である。任意の列 $y$ を $JJ^*y+(I-JJ^*)y$ に分けると内積は0なので、$\|J^*y\|^2=\|JJ^*y\|^2\le\|y\|^2$。これを行列の各列に適用して左側の乗算はノルムを増やさない。右側は共役転置を取って $\|XJ'\|_{\mathrm{HS}}=\|(J')^*X^*\|_{\mathrm{HS}}\le\|X^*\|_{\mathrm{HS}}=\|X\|_{\mathrm{HS}}$。二つを続ければ第1の主張が得られる。

$R=I-JJ^*$ とおく。跡の巡回性から $\operatorname{tr}R=a-\operatorname{tr}(J^*J)=a-d$、また $R^*R=R$ なので $\|R\|_{\mathrm{HS}}^2=a-d$。従って

$$
\begin{aligned}
\operatorname{tr}X-\operatorname{tr}(J^*XJ)
&=\operatorname{tr}(XR)\\
&=(a-d)+\operatorname{tr}((X-I)R).
\end{aligned}
$$

最後の項の絶対値は行列成分に対する Cauchy–Schwarz の不等式で $\|X-I\|_{\mathrm{HS}}\|R\|_{\mathrm{HS}}\le\sqrt{ea(a-d)}$ となる。
<!-- proof-end -->

例えば $X=\operatorname{diag}(1,1,0)$ で $J$ が最初の二成分の埋め込みなら跡の損失は0である。捨てた方向数は1、誤差項は $-1$ であり、上の評価は等号となる。

次の命題は、実際の保型形式の評価から得る三つのGram条件を一つの次元評価へ結び付ける。原資料の §13 の frame 条件に必要な定数もここで計算する。$D^*$ は実際の次元 $D$ と比較する正の基準量（第4・5節で述べる次元の主項）で、上付きの星は随伴ではない。

<a id="prop-rhp17-bessel-frame-estimate"></a>

<!-- formal-statement-start -->
> **命題（ほぼ直交性からの二乗平均評価）**
>
> [Bessel列の規格化Gram作用素](#def-rhp17-normalized-bessel-gram) と上記の線形等長埋め込みの設定で $A_u=L_uJ_u,\ Q=\sum_u A_uA_u^*$、$\Delta^S=\sum_ud_u^S,\ \Delta=\sum_ud_u$、$D=\dim\mathcal H$ とする。$D^*>0,\ 0<\sigma\le1/20,\ 0\le\delta'\le1/4$ とし、$a=\sqrt{e_0}$ は $0\le a\le\sigma/2$、$\eta_0,\eta_1\in[0,\sigma/2]$ とする。次の五条件を仮定する。

$$
\begin{aligned}
\|K_{uv}\|_{\mathrm{HS}}^2&\le(1+\eta_0)d_u^Sd_v^S/D^* &&(u\ne v),\\
\|K_{uu}-I\|_{\mathrm{HS}}^2&\le e_0d_u^S,\\
D&\le(1+\eta_1)D^*,\\
D^*&\le\sigma\Delta^S,\\
\Delta^S-\Delta&\le\delta'\Delta^S.
\end{aligned}
$$

> このとき $\Delta>0,\ D>0$ であり

$$
\begin{aligned}
\sum_u\|A_u^*A_u-I\|_{\mathrm{HS}}^2&\le2e_0\Delta,\\
D\operatorname{tr}(Q^2)&\le(1+5\sigma+3\sqrt{\delta'})(\operatorname{tr}Q)^2.
\end{aligned}
$$

> 特に $\sum_u A_u(V_u)$ の次元は $D/(1+5\sigma+3\sqrt{\delta'})$ 以上である。
<!-- formal-statement-end -->

### 証明の見取り図

全列で跡を下から、二乗の跡を上から評価する。捨てた列方向の数を使って跡の減少を抑え、最後に定数を整理する。

<!-- proof-start -->
### 証明

$t=\sqrt{\delta'}\le1/2$ とおく。$\Delta^S\ge D^*/\sigma>0$、$\Delta\ge(1-t^2)\Delta^S\ge3\Delta^S/4$ である。[等長埋め込みによるGram圧縮](#lem-rhp17-gram-compression) に $X=K_{uu}-I$ を入れると

$$
\sum_u\|A_u^*A_u-I\|_{\mathrm{HS}}^2
\le e_0\Delta^S\le2e_0\Delta.
$$

制限前の $Q^S=\sum_uL_uL_u^*$ を考える。$\operatorname{tr}K_{uu}=d_u^S+\operatorname{tr}(K_{uu}-I)$ であり、対角成分に Cauchy–Schwarz を使うと後者の絶対値は $a d_u^S$ 以下。従って $\operatorname{tr}Q^S\ge(1-a)\Delta^S$。また $\|K_{uu}\|_{\mathrm{HS}}\le(1+a)\sqrt{d_u^S}$。これと非対角条件を [Gram二乗平均による像の次元評価](#prop-rhp17-gram-second-moment) の跡の恒等式へ代入すれば

$$
\begin{aligned}
\operatorname{tr}((Q^S)^2)
&\le (1+\eta_0)\frac{(\Delta^S)^2}{D^*}
+(1+a)^2\Delta^S\\
&\le \bigl(1+\eta_0+(1+a)^2\sigma\bigr)
\frac{(\Delta^S)^2}{D^*}.
\end{aligned}
$$

第1行では非対角和 $\sum_{u\ne v}d_u^Sd_v^S$ を $(\Delta^S)^2$ で上から抑え、第2行では $D^*\le\sigma\Delta^S$ を使った。圧縮後の二乗の跡は $\sum_{u,v}\|J_u^*K_{uv}J_v\|_{\mathrm{HS}}^2$ なので [等長埋め込みによるGram圧縮](#lem-rhp17-gram-compression) により $\operatorname{tr}((Q^S)^2)$ 以下である。

同補題の跡の評価を $X=K_{uu}$ に使い、さらに Cauchy–Schwarz を列番号 $u$ に適用すると

$$
\begin{aligned}
\operatorname{tr}Q^S-\operatorname{tr}Q
&\le \sum_u(d_u^S-d_u)+a\sum_u\sqrt{(d_u^S-d_u)d_u^S}\\
&\le(t^2+at)\Delta^S.
\end{aligned}
$$

よって $\operatorname{tr}Q\ge(1-a-t^2-at)\Delta^S>0$。係数は $1-1/40-1/4-1/80=57/80>0$ 以上なので $D>0$ も従う。

定数を整理する。$D\operatorname{tr}(Q^2)/(\Delta^S)^2$ は

$$
(1+\eta_1)\bigl(1+\eta_0+(1+a)^2\sigma\bigr)
\le (1+\sigma/2)^2(1+\sigma+\sigma^2/2)
$$

以下。右辺について直接展開すると

$$
\begin{aligned}
&(1+5\sigma)(1-\sigma/2)^2\\
&\quad-(1+\sigma/2)^2(1+\sigma+\sigma^2/2)\\
&=\sigma(2-13\sigma/2+\sigma^2/2-\sigma^3/8)>0
\end{aligned}
$$

である。最後の括弧は $\sigma\le1/20$ より $2-13/40-1/(8\cdot20^3)>0$。$a\le\sigma/2$ だから $D\operatorname{tr}(Q^2)\le P B^2(\Delta^S)^2$（$P=1+5\sigma,\ B=1-a$）。

$c=t(t+a)$ とおくと、$P\le5/4$、$t\le1/2$、$a\le1/40$ より

$$
3B-2(P+3t)(t+a)
\ge 3\cdot39/40-2\cdot(11/4)\cdot21/40=3/80>0.
$$

従って

$$
\begin{aligned}
(P+3t)(B-c)^2
&\ge (P+3t)(B^2-2Bc)\\
&=PB^2+tB\{3B-2(P+3t)(t+a)\}\\
&\ge PB^2.
\end{aligned}
$$

先ほどの $\operatorname{tr}Q\ge(B-c)\Delta^S>0$ を使えば第2の結論が得られ、[Gram二乗平均による像の次元評価](#prop-rhp17-gram-second-moment) から次元の下界も従う。
<!-- proof-end -->

## 4. ほぼ直交性の入力を作る

ここまでは有限次元線形代数だった。次は、なぜ非対角ブロックの二乗ノルムが $d_u^Sd_v^S/D^*$ に近くなるかである。$D^*$ は保型空間の実際の次元とは別の主項で、無限素点の形式次数（行列係数の直交関係の規格化定数）、商の体積、有限素点のレベル冪等元の単位元での値の積である。

[RHP16の展開](../RHP16/index.md#thm-rhp16-unfold) に $\theta=\overline{P_T}$ を入れて内積を求めるには、その関数が有界で、再展開した級数も絶対可積分であることを追加で確認する。二つの級数の積を展開すると二重剰余類 $S_u(F)\backslash G(F)/S_v(F)$ ごとの項に分かれる。有限群での [相対跡展開](../../AFR/AFR22/index.md#thm-afr22-relative-expansion) と同じ発想だが、ここでは無限和の交換が新たな問題になる。

原資料 §14 の二乗和は、単位元の項、Gram 値が0で単位元以外の退化項、Gram 値が非零のうち一般位置を満たす項、満たさない項の四つに分ける。一般位置とは、構成が指定する旗と局所座標の非退化条件を満たすことを指す。非零の項を行（共有する局所配置）でまとめ、行が属する有限ラベルごとにベクトル和を作る。相異なる行からの内積が消える条件が重要である。

二つの項が一つの行に入る場合、原資料は対応する行列の余階数（列数から階数を引いた数）$s_0$ で分類する。$s_0=1$ で規格化後にスカラーの関係を持つ一般位置の対が主項、$s_0\ge2$ または $s_0=1$ でもその関係を持たない一般位置の対が閉路型誤差となる。ここで原資料の loop は行の組合せに対する分類名で、位相空間上の閉曲線ではない。余階数そのものやスカラー関係は具体的な局所核の行列から判定するもので、二乗和だけから判定できない。

次はこの分類後の純粋な内積計算である。有限または可算の項集合を使い、作用素とベクトルの絶対和が有限と仮定する。作用素を足す場合には Hilbert–Schmidt 内積を備えた空間を用いる。添字 $t$ は項、$r(t)$ は行、$i(r(t))$ は行に付いた有限ラベルである。Hermitian 行列の不等式 $\Gamma\le P\Gamma_1 I$ は、$P\Gamma_1 I-\Gamma$ が [Hermitian半正定値](../../../基礎科目/LA/LA6/index.md#def-la6-psd) であることを意味する。

<a id="prop-rhp17-bessel-pair-bound"></a>

<!-- formal-statement-start -->
> **命題（主行と閉路型誤差の二乗和評価）**
>
> 一般位置項 $G$ とその他の非退化項 $N$ を互いに素な有限または可算集合とし、各項 $t$ にそれぞれ固定されたHilbert空間の元 $o_t,v_t$、行 $r(t)$ とその有限ラベル $i(r(t))$ を対応させる。$\sum_t\|o_t\|,\sum_t\|v_t\|$ は有限とする。$S=G,N$ について次の和を取る。

$$
O_S=\sum_{t\in S}o_t,\qquad
v_i(S)=\sum_{\substack{t\in S\\i(r(t))=i}}v_t.
$$

>
> $\Gamma_1>0,\ P\ge0$ と Hermitian 行列 $\Gamma$ があり、$\Gamma\le P\Gamma_1 I$（差が半正定値）で、両集合について

$$
\|O_S\|^2=\operatorname{Re}\sum_{i,j}\Gamma_{ij}
\langle v_i(S),v_j(S)\rangle
$$

> が成立するとする。同一ラベルの異なる行のベクトルは直交するものとする。
>
> 同一行の順序付き対の集合 $B$ について、符号付き和と絶対値和を次で定める。

$$
\begin{aligned}
\Sigma(B)&=\Gamma_1\sum_{(t,t')\in B}\operatorname{Re}\langle v_t,v_{t'}\rangle,\\
\Sigma_{\mathrm{abs}}(B)&=\Gamma_1\sum_{(t,t')\in B}|\langle v_t,v_{t'}\rangle|.
\end{aligned}
$$

> $G$ の対が主行 $M$ と二種の閉路型の対 $B_1,B_2$ に分割され、$N$ の対が $C_1,C_2$ に分割されるとする。$d\ge0,\ A,\epsilon,\epsilon'\ge0$ について

$$
\begin{aligned}
\Sigma(M)&\le Ad,\\
\Sigma_{\mathrm{abs}}(B_1\cup C_1)&\le\epsilon d,\quad
\Sigma_{\mathrm{abs}}(B_2)\le\epsilon d,\\
\Sigma(C_2)&\le\epsilon'd
\end{aligned}
$$

> なら

$$
\|O_G+O_N\|^2\le
\left(\sqrt{P(A+2\epsilon)}+\sqrt{P(\epsilon+\epsilon')}\right)^2d.
$$
<!-- formal-statement-end -->

### 証明の見取り図

ラベル間の相関を半正定値の上界で消し、同じラベル内の異なる行を直交性で消す。残った対の二乗和を主行と誤差へ分ける。

<!-- proof-start -->
### 証明

行列 $\Gamma$ は [複素正規作用素のスペクトル定理](../../../基礎科目/LA/LA5/index.md#thm-la5-normal-spectral) によりユニタリ対角化でき、最大固有値は $P\Gamma_1$ 以下。有限個のベクトル $v_i(S)$ が張る空間の正規直交基底を $(b_\ell)$ とし、$v_i(S)=\sum_\ell z_{\ell i}b_\ell$ と書く。列ベクトル $z_\ell=(z_{\ell i})_i$ に対して

$$
\begin{aligned}
\|O_S\|^2
&=\operatorname{Re}\sum_{\ell,i,j}\overline{z_{\ell i}}\Gamma_{ij}z_{\ell j}\\
&=\sum_\ell z_\ell^*\Gamma z_\ell
\le P\Gamma_1\sum_\ell\|z_\ell\|^2\\
&=P\Gamma_1\sum_i\|v_i(S)\|^2.
\end{aligned}
$$

二行目の二次形式は Hermitian 性から実数で、上界は半正定値の仮定による。

$\sum_t\|v_t\|<\infty$ なので二重和の絶対値は $(\sum_t\|v_t\|)^2$ 以下で、和を展開して並べ替えられる。同じラベルの異なる行の内積は0だから

$$
\Gamma_1\sum_i\|v_i(S)\|^2
=\Sigma(\{(t,t')\in S^2:r(t)=r(t')\}).
$$

$S=G$ では分割と仮定から $\Sigma(M)+\Sigma(B_1)+\Sigma(B_2)\le(A+2\epsilon)d$。$S=N$ では $\Sigma(C_1)+\Sigma(C_2)\le(\epsilon+\epsilon')d$。従って $\|O_G\|\le\sqrt{P(A+2\epsilon)d}$、$\|O_N\|\le\sqrt{P(\epsilon+\epsilon')d}$。三角不等式を使って二乗する。符号のある和 $\Sigma$ と絶対値和を区別している点に注意する。
<!-- proof-end -->

例えばラベルが一つ、$\Gamma_1=P=1$、$\Gamma=(1)$、一般位置項が1本で $o_t=v_t=1$、他方が1本で $o_{t'}=v_{t'}=i/10$、$d=1$ とする。各行を別々に取ると実内積の実部は0だが複素内積は0でないので、同一ラベルの異なる行を直交とする仮定には適合しない。二つの項を同じ行にすればこの仮定を満たし、$M=\{(t,t)\},C_2=\{(t',t')\}$、他は空、$A=1,\epsilon=0,\epsilon'=1/100$。評価は $(1+1/10)^2=1.21$、実際は $|1+i/10|^2=1.01$ である。二種の集合を最後に三角不等式で合わせるため、その間の直交性は要求していない。

### 数値の閉じ方

原資料の非対角項では $d=d_u^Sd_v^S/D^*$、大きさのパラメータ $x>0$ と固定指数 $\varepsilon>0$ による $b=e^{x^\varepsilon}\ge16$ として、$P\le e^{6b^{-7}}, A\le(1+b^{-7})e^{b^{-14}},\epsilon,\epsilon'\le b^{-14}$ が目標になる。$t=b^{-7}$ とおくと $t\le16^{-7}<1/1000$。指数関数の級数から $e^s\le1/(1-s)$（$0\le s<1$）なので

$$
\begin{aligned}
P(A+2\epsilon)
&\le \frac{1+t}{1-6t-t^2}+\frac{2t^2}{1-6t}\\
&\le\frac{1+t+2t^2}{1-6t-t^2}
\le1+8t.
\end{aligned}
$$

最後は $(1+8t)(1-6t-t^2)-(1+t+2t^2)=t(1-51t-8t^2)>0$。また $P(\epsilon+\epsilon')\le2t^2/(1-6t)\le3t^2$。従って [主行と閉路型誤差の二乗和評価](#prop-rhp17-bessel-pair-bound) の係数は

$$
1+8t+3t^2+2t\sqrt{3(1+8t)}
\le1+12t\le1+b^{-6}.
$$

ここでは $t\le1/1000$ から $\sqrt{3(1+8t)}<1.75$、$3t^2\le t/2$、$12\le b$ を使った。対角項では $A\le\gamma_B$（$\gamma_B\ge1$）とし、$(\sqrt x+\sqrt y)^2\le2(x+y)$ を用いると係数は $2P(\gamma_B+4t^2)\le6\gamma_B$ となる。実際 $P\le1/(1-6t)<2$、$4t^2<1/2\le\gamma_B/2$ だからである。

有限群に由来する体積係数の一例は $\prod_{j=1}^k(1-g^{-j})^{-1}$ である。$g\ge3$、$y=g^{-1}$ とする。有限積を幾何級数で展開した $y^n$ の係数は $\sum_{j=1}^k j m_j=n$ を満たす非負整数列 $(m_j)$ の個数である。それぞれを $j$ を $m_j$ 回並べた非減少列に対応させれば、$n$ を正の整数の順序付き和で表す方法の数以下となる。後者は $n$ 個の1の間の $n-1$ 個の隙間から切断箇所を選ぶので $2^{n-1}$ 通りである。従って

$$
\prod_{j=1}^k(1-g^{-j})^{-1}
\le1+\sum_{n\ge1}2^{n-1}y^n
=1+\frac{y}{1-2y}\le1+\frac3g.
$$

二つの補助素数 $g_1,g_2$ にそれぞれ $f$ 個の素点があれば、$P\le(1+3/g_1)^f(1+3/g_2)^f$ の形が生じる。$g_i\ge(kb)^8,\ f\le k^8b$ なら $\log P\le3f(g_1^{-1}+g_2^{-1})\le6b^{-7}$。ここで有限群の具体的な核がこの係数で比較できることは別の入力である。

### 退化項の加算

<a id="prop-rhp17-near-orthogonality-assembly"></a>

<!-- formal-statement-start -->
> **命題（ほぼ直交性の誤差の合成）**
>
> $d_u^S>0,\ C_0\ge1,\ \Gamma_0>1,\ D^*>0$ について $C_0^{-1}\le d_u^S\Gamma_0^2/D^*\le C_0$ を仮定する。規格化Gram作用素を $K_{uv}=K^0_{uv}+K^{\mathrm{deg}}_{uv}$ と分け、非負の $\eta_0,\eta_1,\xi$ に対して

$$
\begin{aligned}
K^{\mathrm{deg}}_{uv}&=0 &&(u\ne v),\\
\|K^{\mathrm{deg}}_{uu}\|_{\mathrm{HS}}^2&\le\xi d_u^S,\\
\|K^0_{uv}\|_{\mathrm{HS}}^2&\le(1+\eta_0)d_u^Sd_v^S/D^* &&(u\ne v),\\
\|K^0_{uu}-I\|_{\mathrm{HS}}^2&\le\Gamma_0(d_u^S)^2/D^*,\\
|D_{\mathrm{all}}-D^*|&\le\eta_1D^*
\end{aligned}
$$

> とする。非対角の評価は $K_{uv}$ にも成立し、対角には

$$
\|K_{uu}-I\|_{\mathrm{HS}}^2\le e_0 d_u^S,\qquad
e_0=2C_0/\Gamma_0+2\xi
$$

> が成立する。さらに $D_{\mathrm{all}}\le(1+\eta_1)D^*$。
<!-- formal-statement-end -->

### 証明の見取り図

非対角と対角の退化項を別々に扱う。対角の二乗ノルムを足す際に係数2が現れ、列数の窓で規格化する。

<!-- proof-start -->
### 証明

非対角では退化項が0なので第3の仮定をそのまま使う。対角では $K_{uu}-I=(K^0_{uu}-I)+K^{\mathrm{deg}}_{uu}$。三角不等式と $2xy\le x^2+y^2$ により

$$
\begin{aligned}
\|K_{uu}-I\|_{\mathrm{HS}}^2
&\le2\|K^0_{uu}-I\|_{\mathrm{HS}}^2+
2\|K^{\mathrm{deg}}_{uu}\|_{\mathrm{HS}}^2\\
&\le 2\Gamma_0(d_u^S)^2/D^*+2\xi d_u^S.
\end{aligned}
$$

窓の上界から $\Gamma_0 d_u^S/D^*\le C_0/\Gamma_0$ であるため主張の対角評価を得る。最後の次元上界は絶対値の仮定から $D_{\mathrm{all}}-D^*\le\eta_1D^*$ として従う。窓の下界はこの計算では使わず、構成全体で列数を確保するために必要になる。
<!-- proof-end -->

### 構成で必要な大きさ

原資料では $L=\log b,\ \Gamma_0=e^{C_\Gamma m^5fL}$、$r_S=m/2-1$、$r=k+m-1$ とする。$m,k,r,f$ は構成の階数・体の次数を表す正の整数、$m$ は偶数とする。$C_\Gamma,C_B,C_4$ は正の固定定数とする。S-KE（核展開）、S-MR（主行）、`S-LR`（閉路型の対）、S-NG（非一般位置）、S-DG（退化項）、S-DIM（重複度）、S-SZ（大きさ）を次のように使う。

| 入力 | 具体的な評価と使い道 |
| --- | --- |
| S-KE | 絶対収束する核展開、行の直交性、単位元項は対角で $I$、非対角で0。非対角の退化項も0 |
| S-MR | $A\le(1+b^{-7})\exp(12f2^{-(k-2r_S-2)})$（非対角）、$A\le\gamma_B=e^{C_Bm^5fL}$（対角） |
| `S-LR` | 二種の閉路型の対の絶対値和はそれぞれ $e^{-kf\log k/3}d$ 以下 |
| S-NG | $\epsilon'\le2^{-(k-2r_S-5)}e^{C_4m^5fL}$ |
| S-DG | $\xi\le e^{-kf\log k}$ |
| S-DIM | $\eta_1\le e^{-c rf\log r}$（$c>0$） |
| S-SZ | 上の指数と局所体積係数を所要の誤差に抑える大きさ |

たとえば $k\ge32,\ 4r_S+12\le k,\ f\le k,\ 8C_4m^5fL\le k,\ 70L\le k$ とする。$k-2r_S-2\ge k/2+4$、$k-2r_S-5\ge k/2+1$ だから

$$
\begin{aligned}
12f2^{-(k-2r_S-2)}&\le f2^{-k/2},\\
2^{-(k-2r_S-5)}e^{C_4m^5fL}&\le 2^{-k/2}e^{k/8}.
\end{aligned}
$$

$k\ge32$ では $\log k/k$ は減少し、$\log32/32<(\log2)/2-1/5$ なので $f2^{-k/2}\le e^{-k/5}$。第2行も $(\log2)/2-1/8>1/5$ により $e^{-k/5}$ 以下。$70L\le k$ から両方とも $b^{-14}$ 以下となる。閉路型誤差も $kf\log k/3\ge k/5\ge14L$ で同じ上界になる。

$C_\Gamma\ge C_B+1$ なら $\Gamma_0/\gamma_B\ge e^L=b\ge16$。従って上で得た対角係数 $6\gamma_B$ は $\Gamma_0$ 以下である。以上を [ほぼ直交性の誤差の合成](#prop-rhp17-near-orthogonality-assembly) に代入すれば、$\eta_0=b^{-6}$、$e_0=2C_0/\Gamma_0+2e^{-kf\log k}$、$\eta_1=e^{-crf\log r}$ とできる。さらに $C_0$ を $x$ に依存しない定数とし、$y=x^{\varepsilon/8}$ とおけば $L=y^8$。$C_\Gamma>0$、$k\ge8\log\Gamma_0$ と $crf\log r\ge y$ のもと、十分大きい $y$ に対して

$$
\eta_0\le e^{-y},\qquad
\eta_1\le e^{-y},\qquad
e_0\le 2C_0e^{-C_\Gamma y^8}+2e^{-C_\Gamma y^8}\le e^{-2y}.
$$

第3の評価は $kf\log k\ge\log\Gamma_0$ と $m^5f\ge1$ を使った。これは原資料の近直交定理の誤差の形である。S-KE〜S-DIM の具体的な成立と列数の窓は別途証明が必要で、定数整理からそれらを結論することはできない。

## 5. 重複度を pre-trace から読む

有限次元空間の正規直交基底を $F_1,\ldots,F_D$ とすれば、射影核 $\sum_j F_j(x)\overline{F_j(y)}$ の対角を積分した値は $D$ である。たとえば二点集合に計数測度を入れ、定数方向 $F=(1,1)/\sqrt2$ への射影なら対角は各点 $1/2$、積分は1になる。この数え方を保型空間の右畳み込みによる射影へ広げたものが pre-trace（跡を取る前の核の恒等式）である。

$[G]=G(F)\backslash G(\mathbb A)$、基本領域を $\mathfrak F$、$\varphi$ を形式次数を含む無限素点の行列係数と有限レベル冪等元の積とする。右畳み込みが有限階数の直交射影になること、および次の核の級数がほとんど至る所で絶対収束し、右辺に一致することを入力とする。

$$
K(x)=\sum_{\gamma\in G(F)}\varphi(x^{-1}\gamma x)
=\sum_{j=1}^{D}|F_j(x)|^2 .
$$

単位元の項は $\varphi(1)$。規格化された行列係数は単位元で1であり、有限レベル冪等元の単位元係数は非負なので、$D^*=\varphi(1)\operatorname{vol}\mathfrak F\ge0$ は次元の主項となる。$D^*>0$ の場合に以下を用いる。

<a id="prop-rhp17-pretrace-multiplicity-error"></a>

<!-- formal-statement-start -->
> **命題（pre-traceによる重複度誤差の還元）**
>
> 上記の核恒等式と $0<\operatorname{vol}\mathfrak F<\infty,\ \varphi(1)\ge0,\ D^*>0$ を仮定する。可測部分集合 $M\subset\mathfrak F$ と $\eta,\theta,A\ge0$ が存在して

$$
\begin{aligned}
\operatorname{vol}(\mathfrak F\setminus M)&\le\eta\operatorname{vol}\mathfrak F,\\
\left|\int_M\sum_{\gamma\ne1}\varphi(x^{-1}\gamma x)\,dx\right|&\le A\eta D^*,\\
\left|\int_{\mathfrak F\setminus M}K(x)\,dx\right|&\le A\theta D
\end{aligned}
$$

> とする。$\eta\le1,\ \theta\le\eta,\ A\theta\le1/2$ なら

$$
|D-D^*|\le(1+A+2A(2+A))\,\eta D^*.
$$
<!-- formal-statement-end -->

### 証明の見取り図

通常領域の単位元寄与と深い領域の全核の寄与を分離する。右辺に現れた未知の次元を先に吸収してから誤差へ戻す。

<!-- proof-start -->
### 証明

正規直交基底の各二乗積分は1なので $\int_{\mathfrak F}K=D$。単位元の寄与を分離すると

$$
\begin{aligned}
D-D^*={}&-\varphi(1)\operatorname{vol}(\mathfrak F\setminus M)\\
&+\int_M\sum_{\gamma\ne1}\varphi(x^{-1}\gamma x)\,dx\\
&+\int_{\mathfrak F\setminus M}K(x)\,dx .
\end{aligned}
$$

仮定の三評価により $|D-D^*|\le(1+A)\eta D^*+A\theta D$。右辺に未知の $D$ があるので、まず $D-D^*\le(1+A)\eta D^*+A\theta D$ から

$$
D\le\frac{1+(1+A)\eta}{1-A\theta}D^*
\le2(2+A)D^*
$$

を得る。これを絶対値の評価へ戻し、$\theta\le\eta$ を使えば結論となる。
<!-- proof-end -->

原資料の pre-trace 入力では階数を $n$、体の次数を $f$ とし、$\eta=e^{-c_1nf\log n},\theta=e^{-n^2f}$、$A=A_1$ としている。$n$ が十分大きければ $n\ge c_1\log n$、$A_1\theta\le1/2$ となる。固定定数 $B=1+A_1+2A_1(2+A_1)$ に対し $B e^{-c_1nf\log n}\le e^{-c_1nf\log n/2}$ となるので S-DIM の型が得られる。この吸収計算と、そもそも三つの評価が成立するかは区別する。

### 旗の体積と近・遠の項をどう区別するか

Hermitian形式 $h(v,w)$ は第1変数に反線形、第2変数に線形で、$h(w,v)=\overline{h(v,w)}$ を満たす二変数の形式である。複素数上では標準内積と [Hermitian作用素](../../../基礎科目/LA/LA5/index.md#def-la5-hermitian) $H$ により

$$
h(v,w)=\langle v,Hw\rangle
$$

と表せる。対角 $h(v,v)$ が [Hermitian二次形式](../../../基礎科目/LA/LA6/index.md#def-la6-hermitian-quadratic-form) である。

非退化性とは、次の含意が任意のベクトル $v$ について成立することである。

$$
(\forall w,\ h(v,w)=0)\ \Longrightarrow\ v=0.
$$

非退化性と正定値性は異なる。例えば $\mathbb C^2$ 上の形式

$$
h(v,w)=\overline{v_1}w_1-\overline{v_2}w_2
$$

では $w=e_1,e_2$ をそれぞれ代入すれば、全ての $w$ で $h(v,w)=0$ となるのは $v=0$ の場合だけと分かる。一方、$v=(1,1)^{\mathsf T}$ の張る直線では

$$
h(av,bv)=\overline a b(1-1)=0
\qquad(a,b\in\mathbb C)
$$

となる。非退化な形式にもこのような部分空間が存在し得る。

原資料は $\mathfrak F$ の深い領域を、$h$ が恒等的に消える部分空間（$h(v,w)=0$ がその空間内の任意の $v,w$ で成立する）の入れ子（旗）の格子尺度で制御する。

非退化 Hermitian 形式の階数（空間の次元）を $n$、旗の増分の次元を $j_1,\ldots,j_a\ge1$ とする。増分の総和と残余の階数をそれぞれ

$$
J=\sum_i j_i,\qquad n-2J
$$

と表す。最大の旗部分空間を $U$（次元 $J$）とすると $U\subset U^\perp$ である。

非退化性により $v\mapsto h(v,\cdot)$ は空間から線形双対への反線形同型である。$U^\perp$ はこの同型の下で、$U$ 上消える線形汎関数の空間に対応する。$U$ の基底を全空間の基底に延長したとき、残りの $n-J$ 個の双対基底がこの空間を張る。よって

$$
\dim U^\perp=n-J,\qquad
J=\dim U\le n-J.
$$

従って $2J\le n$ である。

尺度 $0<\tau_1<\cdots<\tau_a<1/2$ は旗がどれほど細いかを表す。固定した旗に適合する格子の Haar 測度は、原資料の規格化で

$$
\begin{aligned}
\mathcal L_f(\tau)={}&
\prod_{i<k}(\tau_i/\tau_k)^{2j_ij_kf}
(\tau_i\tau_k)^{2j_ij_kf}\\
&\cdot\prod_i\tau_i^{2j_i(n-2J)f}(\tau_i^2)^{j_i^2f},\\
D(\tau)={}&\mathcal L_f(\tau)\prod_i\frac{2fj_i}{\tau_i}
\end{aligned}
$$

という密度で比較される。ここで $f$ は体の次数、$D(\tau)$ は尺度に関する密度であり、前節の次元 $D$ とは別の量である。Haar 測度の分解、格子安定化群の共体積、局所体積の積の一様評価は原資料の旗クラス評価の入力である。密度の式そのものを積分して、深い領域が小さくなる仕組みを見よう。

一段の旗 $a=1,j_1=1,n=4,f=2$ では $J=1$、残余階数2。$\mathcal L_2(\tau)=\tau^{8}\tau^{4}=\tau^{12}$、$D(\tau)=4\tau^{11}$。深さ $0<\tau<s\le1/2$ の体積の比較積分は

$$
\int_0^s D(\tau)\,d\tau=\frac{s^{12}}3.
$$

二段以上でも、$i<k$ の因子は $\tau_i^{4j_ij_kf}$ となる。従って $D(\tau)=(\prod_i2fj_i)\prod_i\tau_i^{\alpha_i-1}$ と書け、

$$
\alpha_i=4fj_i\sum_{k>i}j_k+2fj_i(n-2J)+2fj_i^2>0.
$$

全ての尺度を $s$ 以下に制限した領域の積分は、順序条件を外した箱 $(0,s)^a$ 上の積分以下だから

$$
\int_{0<\tau_1<\cdots<\tau_a<s}D(\tau)\,d\tau
\le\prod_i\frac{2fj_i}{\alpha_i}s^{\alpha_i}.
$$

これは固定した旗の密度の計算である。旗の種類の総和や共体積係数の一様性も確かめないと $\mathfrak F\setminus M$ の体積評価にはならない。

遠い軌道では、離散系列（行列係数が二乗可積分となる型のユニタリ表現）の最低型の単位ベクトル同士の行列係数が、原資料の重みギャップ $h$、Cartan 距離 $t$、実 Witt 指数 $r_0$ について

$$
\exp\left(-\frac h8\min(t^2,t/\sqrt{2r_0})\right)
$$

以下となる評価を使う。$r_0\ge1,\ h\ge120nr_0^{3/2}$ がその仮定の一部である。軌道数が増えても減衰がそれを上回れば和は小さい。原資料の二進殻評価では、一つの実素点の第 $j\ge1$ 殻の総寄与を $e^{-T2^{j-1}}$（$T\ge1$）、底の殻を2以下と抑える。$2^{j-1}\ge j$ だから正の番号の和は

$$
\sum_{j\ge1}e^{-T2^{j-1}}
\le\frac{e^{-T}}{1-e^{-T}}\le2e^{-T}.
$$

$f$ 個の実素点のうち少なくとも一つが正の番号なら、そこを選ぶ方法が $f$ 通り、残りの各和が $2+2e^{-T}\le3$ 以下である。従って殻の積和は $2f3^{f-1}e^{-T}$ 以下。実際の減衰と殻の軌道数の上界を確保できた後で、この積和計算が効く。

近い軌道には単位元以外も含まれる。原資料は補助素数 $g_0>4n$ でレベルをユニポテント（固有値が全て1）に制限し、各実素点で近いという条件から有理行列自体がユニポテントになることを示す。

簡単な模型として $A\in\operatorname{GL}_n(\mathbb Z)$、$(A-I)^n\equiv0\bmod g_0$、$g_0$ は素数とし、$|\operatorname{tr}(A^j)-n|<g_0$（$1\le j\le n$）とする。

法 $g_0$ では $A-I$ は冪零なので $A^j-I$ も冪零（$A^j-I=(A-I)(I+\cdots+A^{j-1})$、二因子は可換）。従って $\operatorname{tr}(A^j)\equiv n\bmod g_0$。絶対値条件により $\operatorname{tr}(A^j)=n$。

複素数上で $A$ を [Schurのユニタリ三角化定理](../../../基礎科目/LA/LA5/index.md#thm-la5-schur) で三角化すると、対角に重複度込みの固有値 $\lambda_1,\ldots,\lambda_n$ が並ぶ。その $j$ 乗の対角は $\lambda_i^j$ なので、跡の基底不変性により $\operatorname{tr}(A^j)=\sum_i\lambda_i^j$。このべき和が $n$ 個の1のべき和と最初の $n$ 次まで一致するので、

$$
E(z)=\prod_i(1+\lambda_i z)=\sum_{k=0}^ne_kz^k
$$

とおく。$e_k$ は積の $z^k$ の係数である。以下のプライム $E'(z)$ は $z$ に関する形式微分（係数 $\lambda_i$ を固定して $z^k$ を $kz^{k-1}$ に移す操作）を意味する。各 $1+\lambda_i z$ は定数項1なので形式的に逆元を持つ。積の微分則から

$$
E'(z)=E(z)\sum_i\frac{\lambda_i}{1+\lambda_i z}
$$

であり、各逆元を $\sum_{j\ge0}(-\lambda_i z)^j$ と展開する。右辺は $(\sum_{a=0}^n e_az^a)(\sum_{j\ge0}(-1)^jp_{j+1}z^j)$（$p_j=\sum_i\lambda_i^j$）となる。左辺の $z^{k-1}$ の係数は $ke_k$、右辺では $a+j=k-1$ の項だけを取るので、$1\le k\le n$ について

$$
ke_k=\sum_{i=1}^k(-1)^{i-1}e_{k-i}p_i,\quad p_i=\sum_j\lambda_j^i,\quad e_0=1
$$

となる。従って基本対称式 $e_k$ も順に一致する。特性多項式は $(X-1)^n$、従って [Cayley--Hamilton の定理](../../../基礎科目/LA/LA4/index.md#thm-la4-cayley-hamilton) により $(A-I)^n=0$。

例えば $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ は全べきの跡が2であるが単位行列ではない。近い項をすべて単位元項と同一視できない理由である。

実際の数体では全埋め込みでの跡の上界とイデアルの整除性を使い、例外旗の数と体積も評価する必要がある。深い領域ではカスプ形式の定数項消失を使った評価が別に必要となる。これらと遠軌道の一様な殻計数が pre-trace の三評価を支える。上の模型の整数計算や体積積分だけから原資料の一様誤差を主張してはならない。

## 6. 行の割合を重複度へ変換する

列が多くても、目的の周期写像が測る行が全空間のごく一部であれば困る。$E_{\mathrm{row}}\subset\mathcal H$ を行の像、$D_{\mathrm{rows}}=\dim E_{\mathrm{row}}$ とし、$D_{\mathrm{all}}>0$ のとき $\delta=1-D_{\mathrm{rows}}/D_{\mathrm{all}}$ とおく。

原資料では補助素数 $g$ での有限群 $\operatorname{GL}_N(\mathbb F_g)$ の表現を、半単純共役類の特性多項式で分類する。ラベル $c$ は次数 $N$ のモニック多項式で $c(0)\ne0$。中心冪等元 $E_c$ はそのラベルを持つ既約表現への射影の和である。$E_c^*=E_c=E_c^2$、異なるラベルは直交、$\sum_cE_c=1$ とする。これらの分類・存在は有限群の表現論の入力とする。

群環の元 $a$ の単位元係数を $a(1)$ とし、$e=e^*=e^2$、$e(1)>0$ とする。単位元係数から

$$
w(e,c)=\frac{(eE_c)(1)}{e(1)}
$$

を作る。群環の積は群の積を線形に拡張したもの、$a^*=\sum_g\overline{a_g}g^{-1}$。有限群の各元 $g$ に対応する正規直交基底 $\delta_g$ を取り、群の左乗法作用を $\lambda(h)\delta_g=\delta_{hg}$ と定めて群環へ線形に拡張する。すると $\lambda(a)\delta_1=\sum_g a_g\delta_g$ の単位元成分は $a(1)$。各 $\lambda(h)$ は基底を置換し、随伴は $\lambda(h^{-1})$ だから $\lambda(a^*)=\lambda(a)^*$ である。中心性により $eE_c$ も自己随伴冪等元だから

$$
(eE_c)(1)=\langle\delta_1,\lambda(eE_c)\delta_1\rangle
=\|\lambda(eE_c)\delta_1\|^2\ge0 .
$$

全ラベルを足せば $\sum_c(eE_c)(1)=e(1)$。よって重みは確率分布になる。例えば位数2の群 $\{1,s\}$ では $E_\pm=(1\pm s)/2$、$e=1$ に対して両方の重みは $1/2$、$e=E_+$ なら $1,0$ である。

原資料の Gelfand–Graev 冪等元（上三角ユニポテント群の非自明指標への射影）では、重複因子のないラベル $c=\prod_P P$ の重みは $\prod_P(g^{\deg P}-1)^{-1}$ となる。この公式は Green の指標公式等から得る外部入力である。各素点の重みを積にして悪いラベルの割合を評価する。良いラベル組に課されるのは、重複因子なし、素数 $\ell$ の冪位数成分を取り除いた根の衝突なし、指定指標との衝突なし、全素点に共通する小次数因子の不存在、特定範囲の素数次数因子の存在、の五条件である（原資料の G1–G5）。具体的な除外素数集合と指標衝突条件は原資料 w2:badweight に従う。

例えば各次数 $d$ のモニック既約多項式の個数 $I_d$ は、$X$ を除くと $d I_d\le g^d-1$ となる。互いの根は重ならず、すべて $\mathbb F_{g^d}^\times$ に入るためである。次数 $d$ の因子を $n_d$ 個持つ平方因子のないラベルの総重みは

$$
\prod_d\binom{I_d}{n_d}(g^d-1)^{-n_d}
\le\prod_d(d^{n_d}n_d!)^{-1}.
$$

右辺は $N=\sum_d d n_d$ 個の文字の置換がこの巡回型を持つ割合である。実際、全 $N!$ 通りの並べ方を各巡回の回転 $d$ 通りずつと同じ長さの巡回の並べ替え $n_d!$ ずつで割る。この比較によりラベル計数を有限組合せへ移すことができる。

<a id="prop-rhp17-label-share-to-dimension"></a>

<!-- formal-statement-start -->
> **命題（ラベル重みから行の次元割合への移行）**
>
> $D_{\mathrm{all}}>0,\ D^*>0$ とし、$k=0,1$ の二種類のラベル組を $D_{\mathrm{all}}$ 個の基底ベクトルに割り当てる。それぞれ $f$ 個の素点のラベルの積重み $w_k$ を持ち、各素点の $w_J,w_U$ は同じ有限ラベル集合上の確率重み（非負で総和1）とし、$g_k\ge2$ に対して $w_J$ は $w_J(c)\ge(1-1/g_k)w_U(c)$ を満たすとする。
>
> 任意の組の集合 $S$ の基底ベクトル数を $N_k(S)$ とし、$0\le\varepsilon_C\le1/2$ で

$$
\begin{aligned}
|D_{\mathrm{all}}-D^*|&\le\varepsilon_C D^*,\\
|N_k(S)-D^*w_k(S)|&\le\varepsilon_C D^*w_k(S)
\end{aligned}
$$

> とする。悪い組の集合を $B_k$ とし、$w_U$ の積重みで $B_k$ の質量が $W_k$ 以下とする。行の次元 $D_{\mathrm{rows}}$ が両方の種類で悪くない基底ベクトルの数なら

$$
0\le 1-\frac{D_{\mathrm{rows}}}{D_{\mathrm{all}}}
\le3\left(W_0+\frac f{g_0}+W_1+\frac f{g_1}\right).
$$
<!-- formal-statement-end -->

### 証明の見取り図

局所の重みを確率分布の混合と見て積重みの差を抑え、悪いラベルの和集合の個数を重複度評価から求める。

<!-- proof-start -->
### 証明

各素点で $\nu=g_k(w_J-(1-1/g_k)w_U)$ は仮定から非負であり、両方の重みの総和が1なので $\sum_c\nu(c)=g_k(1-(1-1/g_k))=1$。よって $w_J=(1-1/g_k)w_U+g_k^{-1}\nu$。積を展開し、全素点で $w_U$ を選んだ部分とそれ以外に分ける。それ以外の重みの総和は $1-(1-1/g_k)^f\le f/g_k$（第2節の二項不等式）である。従って $w_k(B_k)\le W_k+f/g_k$。

少なくとも一方で悪い基底ベクトルの個数は、各素数で悪いベクトルの個数の和以下なので

$$
\begin{aligned}
0\le D_{\mathrm{all}}-D_{\mathrm{rows}}
&\le N_0(B_0)+N_1(B_1)\\
&\le(1+\varepsilon_C)D^*(w_0(B_0)+w_1(B_1)).
\end{aligned}
$$

また $D_{\mathrm{all}}\ge(1-\varepsilon_C)D^*>0$。これで割ると係数は $(1+\varepsilon_C)/(1-\varepsilon_C)\le3$。前半の重み比較を代入すればよい。
<!-- proof-end -->

原資料の悪い組の上界は、$g\ge2^{12},N\ge100$、指定された相異なる奇素数 $q_1,d$ が $g-1$ を割り、$m_0=\min(q_1,d)$、$\max(q_1,d)\ge16$ などの条件で

$$
\begin{aligned}
W(g)={}&2f/g+\frac{f\log_2g}{\sqrt g}
\left(1.31+\frac{2.02(1+\log N)}{g^{1/4}}\right)\\
&+2fm\left(\frac1{4m_0}+\frac{1+\log N}{g-1}\right)\\
&+\frac N2(7/8)^f+e^{-f/(5\log N)}
\end{aligned}
$$

である（w2:badweight）。ここで $m$ は指定指標の数。第1項は重複因子、第2・3項は根と指標の衝突、第4・5項は複数素点にわたる因子次数の条件に対応する。

例えば平方因子のないモニック多項式が $g^N-g^{N-1}$ 個という計数結果を用い、定数項0の高々 $g^{N-1}$ 個を除くと平方因子のないラベルは少なくとも $g^N-2g^{N-1}$ 個ある。

それぞれの重みは $\prod_P(g^{\deg P}-1)^{-1}\ge g^{-N}$ なので、単一素点の悪い割合は $2/g$ 以下、$f$ 素点の和集合では $2f/g$ 以下となる。他の四項の一様評価は原資料の根の衝突・巡回型計数を必要とする。

$g_k\ge e^{8x^{\varepsilon_z}},\ x^2\le f\le x^{C_s},\ m,N\le x^{C_s},\ m_0\ge e^{x^{\varepsilon_z/6}}$（$0<\varepsilon_z\le1,\ C_s\ge1$）なら、$W(g_k)+f/g_k$ の各項は多項式因子と $e^{-x^{\varepsilon_z/6}}$ の積で抑えられる。

具体的に $1/(g_k-1)\le2/g_k$、$\log_2g_k/\sqrt{g_k}$ は $g_k\ge e^2$ で減少するので $8x^{\varepsilon_z}e^{-4x^{\varepsilon_z}}/\log2$ 以下。

$(7/8)^f\le e^{-x^2/8}$、$e^{-f/(5\log N)}\le e^{-x^2/(5C_s\log x)}$ も成り立つ。

全ての多項式因子をある $x^C$ に吸収すれば [ラベル重みから行の次元割合への移行](#prop-rhp17-label-share-to-dimension) から $\delta\le C'x^C e^{-x^{\varepsilon_z/6}}$。

最後に $x^{\varepsilon_z/6}-x^{\varepsilon_z/7}$ が $\log C'+C\log x$ より大きくなるので、十分大きい $x$ で $\delta\le e^{-x^{\varepsilon_z/7}}$ となる。二つの補助素数間の独立性は仮定していない。

## 7. 非零性から周期写像に戻る

原資料の呼び方では LinkS が級数のGram評価、PuNZ が列の非消滅、MIstar2 が theta 積分と列・行の対応、BesselId が周期と内積の比例を与える。順序は次の通りである。

1. S-KE〜S-SZ と列数の窓から LinkS のGram評価を得る。
2. [対角Gram誤差による列の非消滅](#lem-rhp17-poincare-nonvanishing) と分岐列の次元を用いて PuNZ を得る。
3. 許された試験行が全空間を供給できる等の MIstar2 の対応を使い、非零の列に非零の内積を持つ行を選ぶ。
4. [条件付きBesselId](../RHP16/index.md#thm-rhp16-bessel-id) の関係式移送と比例を適用する。

第3段は不可欠である。$\mathcal H=\mathbb C^2$ で列が $e_1$、行が $e_2$ なら、列は非零だが内積は0である。許された行が全空間を張る場合には、非零の列がその全てに直交することはない。この追加条件を確認すれば非零対が得られる。第1段は周期写像の内積表示を仮定せず、Poincaré級数そのものの内積を評価する。従って第4段を第1段の前提に置く循環は生じない。

さらに [条件付きBesselId](../RHP16/index.md#thm-rhp16-bessel-id) で得た行の像を $E_{\mathrm{row}}$、列の圧縮後の像の和を $E$ とする。直交射影 $\pi_{\mathrm{row}}:\mathcal H\to E_{\mathrm{row}}$ の $E$ への制限の核は $E\cap E_{\mathrm{row}}^\perp$ なので

$$
\dim\pi_{\mathrm{row}}E\ge\dim E-(D_{\mathrm{all}}-D_{\mathrm{rows}}).
$$

この不等式と [ほぼ直交性からの二乗平均評価](#prop-rhp17-bessel-frame-estimate) から、列が測れる行の次元の下界が得られる。実際の周期写像の整数構造と高さまで評価するには次の講座で学ぶ格子の量が必要である。

### 可読Lean版との接続

Sernau の固定版では、複数の word の対ごとの評価をそのまま用いる代わりに、有限群 $\Gamma$ のユニタリ表現 $\rho$ による一つの列写像 $B$ の平行移動について第二モーメントを評価する。$S,T$ を複素有限次元内積空間、$B:S\to T$ を線形写像、$\rho:\Gamma\to U(T)$ をユニタリ表現（$U(T)$ は $T$ 上のユニタリ作用素の群）とする。$s,t,u$ はここでは群の元で、$A_s=\rho(s)B$ とすると $\rho(s)^*\rho(t)=\rho(s^{-1}t)$ だから

$$
A_s^*A_t=B^*\rho(s^{-1}t)B.
$$

各 $u=s^{-1}t$ は $|\Gamma|$ 組に対応するため、[Gram二乗平均による像の次元評価](#prop-rhp17-gram-second-moment) の恒等式は

$$
\operatorname{tr}\left(\left(\sum_s A_sA_s^*\right)^2\right)
=|\Gamma|\sum_{u\in\Gamma}\|B^*\rho(u)B\|_{\mathrm{HS}}^2
$$

となる。全平行移動を足すだけでなく、少数の平行移動を選び高い割合の次元を張ることが、形式証明の Theorem B の目的である。ここでの Theorem B は列の十分性であり、素数和の補助評価の名称と混同しない。

もし次元 $D$ の目標空間の未被覆次元 $q_j$ が、$q_j>\tau D$ の間、適切な平行移動を一つ加えると $q_{j+1}\le(1-\alpha)q_j$（$0<\alpha\le1,\ 0<\tau<1$）と減るなら、$q_j\le D(1-\alpha)^j\le De^{-\alpha j}$。閾値に達したら追加をやめれば、高々 $\lceil\alpha^{-1}\log(1/\tau)\rceil$ 回で未被覆次元 $\tau D$ 以下になる。この貪欲選択に必要な一段の減少を、可読版の第二モーメントと部分空間ごとの評価が供給する。単なる平均から任意の平行移動が良いとは言えない。

| 固定版の宣言・節 | 内容と本講での位置 |
| --- | --- |
| Adriazola w2:pair, w2:offdiag, w2:assembly, w2:Sproof | 主行・閉路型の対の内積計算、数値整理、対角・非対角の合成。具体的な S-KE〜S-DIM は入力 |
| Adriazola w2x:H-pre, w2x:count | pre-trace の三評価から重複度へ。原資料自体が H-pre を未証明入力として記載 |
| Adriazola w2:Iproof, w2:punz | ラベルの重みから行の割合へ、列の非零性。行の対応は別 |
| Adriazola r3:gram | 圧縮後の二乗平均の評価 |
| Sernau `isSpread_goodPoincare` | 可読版の平行移動族の広がり。第二モーメントから部分空間に対する分散性を得る |
| Sernau `IsSpread.exists_few_le_finrank_iSup_range` | 少数の平行移動で余次元を減らす |
| Sernau `enough_forms` | 分岐列の像について、目標次元 $D$ に対し選択数×列次元は $5D\log(1+2b^2)$ 以下、張る次元は $(1-4/b^2)D$ 以上 |

可読版の最後の二つの定数は自然言語版の $1+5\sigma+3\sqrt{\delta'}$ とは異なる別の評価である。上の貪欲模型だけからその定数は得られない。実際の宣言では有限群の表現、目標射影、局所 Bessel 系、第二モーメントの仮定をたどる必要がある。

参照（固定版）：[Adriazola §14](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec14_bessel.tex)、[§13](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec13_frame.tex)、[Sernau FewTranslates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean)、[SpanningTheorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean)、[ShortAndEnough](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean)。

## 8. 演習

### Level A

<a id="ex-rhp17-a1"></a>

#### A1. 規格化と共役
- Level: A
- ID: RHP17-A1

$\mathcal H=\mathbb C^2,\mathcal C_1=\mathcal C_2=\mathbb C$。$\mathcal P_1(z)=(2z,2iz)$、$\mathcal P_2(z)=(0,3z)$、$c_1=8,c_2=9$ とする。$K_{11},K_{22},K_{12},K_{21}$ と $\|K_{12}\|_{\mathrm{HS}}^2$ を求めよ。

<!-- solution-start -->
**詳細解答。** [Bessel列の規格化Gram作用素](#def-rhp17-normalized-bessel-gram) により $L_1=(1,i)^{\mathsf T}/\sqrt2,\ L_2=(0,1)^{\mathsf T}$。従って $K_{11}=(1+1)/2=1,\ K_{22}=1$。$K_{12}=(1,-i)(0,1)^{\mathsf T}/\sqrt2=-i/\sqrt2$、$K_{21}=i/\sqrt2$。二乗ノルムは $|-i/\sqrt2|^2=1/2$ となる。
<!-- solution-end -->

<a id="ex-rhp17-a2"></a>

#### A2. 核と厳密な不等号
- Level: A
- ID: RHP17-A2

$L:\mathbb C^5\to\mathbb C^3$ を $L(z)=(z_1,z_2,z_3/\sqrt2)$ とする。$K=L^*L$、$\|K-I\|_{\mathrm{HS}}^2$ を求め、何次元以上の部分空間で必ず $L$ の制限が非零か述べよ。

<!-- solution-start -->
**詳細解答。** $K=\operatorname{diag}(1,1,1/2,0,0)$ だから誤差は $0+0+1/4+1+1=9/4$。核は最後の二成分が張る2次元空間である。[対角Gram誤差による列の非消滅](#lem-rhp17-poincare-nonvanishing) の閾値は $9/4$ だから整数次元が3以上なら必ず非零。2次元では核そのものを選べるため保証できない。
<!-- solution-end -->

<a id="ex-rhp17-a3"></a>

#### A3. 二乗の跡
- Level: A
- ID: RHP17-A3

三本の単位列 $e_1,e_1,e_2$ が $\mathbb C^3$ にある。$Q$、$\operatorname{tr}Q$、$\operatorname{tr}(Q^2)$、Gram二乗平均による次元下界を求めよ。

<!-- solution-start -->
**詳細解答。** $Q=e_1e_1^*+e_1e_1^*+e_2e_2^*=\operatorname{diag}(2,1,0)$。跡は3、二乗の跡は $4+1=5$。Gram の対角は3本で3、非対角では最初の二本の順序付き対が2、それ以外は0だから二乗和は5で一致する。[Gram二乗平均による像の次元評価](#prop-rhp17-gram-second-moment) により次元は $9/5$ 以上、整数性から2以上。実際の像は $\operatorname{span}(e_1,e_2)$ である。
<!-- solution-end -->

<a id="ex-rhp17-a4"></a>

#### A4. 退化項の誤差
- Level: A
- ID: RHP17-A4

$\Gamma_0=10,\ C_0=2,\ D^*=5000,\ d_u^S=100,\ \xi=1/100$ とする。ほぼ直交性の誤差の合成の残りの仮定も成立するとして、列数の窓を確認し、対角誤差二乗ノルムの上界を求めよ。

<!-- solution-start -->
**詳細解答。** $d_u^S\Gamma_0^2/D^*=100\cdot100/5000=2$ は $1/2\le2\le2$ を満たす。[ほぼ直交性の誤差の合成](#prop-rhp17-near-orthogonality-assembly) の他の仮定も満たすとすると $e_0=2\cdot2/10+2/100=0.42$、誤差の上界は $0.42\cdot100=42$。これは恒等作用素との誤差の二乗で、作用素の階数そのものではない。
<!-- solution-end -->

### Level B

<a id="ex-rhp17-b1"></a>

#### B1. 圧縮の跡と二乗和
- Level: B
- ID: RHP17-B1

$X=\operatorname{diag}(1,1/2,2)$、$J(z_1,z_2)=(z_1,0,z_2)$ とする。圧縮した行列、跡の損失、誤差の上界を求め、[等長埋め込みによるGram圧縮](#lem-rhp17-gram-compression) を確認せよ。

<!-- solution-start -->
**詳細解答。** $J^*J=I_2$ で $J^*XJ=\operatorname{diag}(1,2)$。二乗ノルムは $1+4=5$ で $\|X\|_{\mathrm{HS}}^2=1+1/4+4=21/4$ 以下。跡は $7/2$ と3だから損失は $1/2$。$a-d=1$、$\|X-I\|_{\mathrm{HS}}^2=1/4+1=5/4$ なので $e=5/12$ と置ける。$|1/2-1|=1/2\le\sqrt{1\cdot(5/12)\cdot3}=\sqrt5/2$。実際、捨てた方向への射影 $R=\operatorname{diag}(0,1,0)$ について $\operatorname{tr}((X-I)R)=-1/2$ である。
<!-- solution-end -->

<a id="ex-rhp17-b2"></a>

#### B2. 主行と誤差の分離
- Level: B
- ID: RHP17-B2

[主行と閉路型誤差の二乗和評価](#prop-rhp17-bessel-pair-bound) の仮定が成立し、$P=1,d=100,A=1,\epsilon=1/100,\epsilon'=3/100$ とする。各集合の作用素和の二乗ノルムと全体の二乗ノルムの上界を求めよ。ラベル内の異なる行の直交性が失われる例も示せ。

<!-- solution-start -->
**詳細解答。** 一般位置の二乗ノルムは $(1+2/100)100=102$ 以下、その他は $(1/100+3/100)100=4$ 以下。全体の二乗ノルムは $(\sqrt{102}+2)^2=106+4\sqrt{102}$ 以下。異なる行で同じラベルの2本に $v_1=v_2=1$ を割り当てると、ベクトル和の二乗ノルムは4なのに同じ行だけの対角和は2。直交性を失うと交差項2を落とすことになる。
<!-- solution-end -->

<a id="ex-rhp17-b3"></a>

#### B3. 重複度の吸収
- Level: B
- ID: RHP17-B3

pre-trace の三評価が成立して $A=2,\eta=1/100,\theta=1/1000,\ D^*=1000$ とする。$D$ が右辺にも現れるので、移項して $D$ の上界と誤差上界を得よ。

<!-- solution-start -->
**詳細解答。** [pre-traceによる重複度誤差の還元](#prop-rhp17-pretrace-multiplicity-error) の途中式は $|D-1000|\le(1+2)10+(2/1000)D=30+0.002D$。従って $0.998D\le1030$、$D\le1030/0.998=515000/499\approx1032.064$。これを右辺へ代入すると $|D-1000|\le30+1030/499=16000/499\approx32.064$。整数性から $968\le D\le1032$。未知の次元を含んだ右辺のままでは数値評価が完了していない。
<!-- solution-end -->

<a id="ex-rhp17-b4"></a>

#### B4. 旗の密度と遠軌道
- Level: B
- ID: RHP17-B4

二段の旗で $n=6,\ f=1,\ j_1=j_2=1$ とする。密度 $D(\tau)$ を単項式にし、$0<\tau_1<\tau_2<s\le1/2$ の積分を求めよ。さらに遠軌道の殻上界で $f=2,T=\log4$ とした場合の積和の上界を求めよ。

<!-- solution-start -->
**詳細解答。** $J=2,n-2J=2$。$\alpha_1=4+4+2=10$、$\alpha_2=0+4+2=6$、従って $D(\tau)=4\tau_1^9\tau_2^5$。順序を保って積分すると

$$
\int_0^s4\tau_2^5\left(\int_0^{\tau_2}\tau_1^9\,d\tau_1\right)d\tau_2
=\frac4{10}\frac{s^{16}}{16}=\frac{s^{16}}{40}.
$$

箱の上界は $(2/10)(2/6)s^{16}=s^{16}/15$ で、順序を外すと緩くなる。遠軌道については $T=\log4>1$ なので本文の積和評価は $2f3^{f-1}e^{-T}=4\cdot3/4=3$ 以下。これは殻の係数部分で、元の全軌道和に掛かる体積・形式次数等を含まない。
<!-- solution-end -->

<a id="ex-rhp17-b5"></a>

#### B5. 重みと行の割合
- Level: B
- ID: RHP17-B5

[ラベル重みから行の次元割合への移行](#prop-rhp17-label-share-to-dimension) の仮定が成立し、$f=4,\ g_0=101,\ g_1=103,\ W_0=1/100,\ W_1=2/100,\ \varepsilon_C=1/10$ とする。係数3で緩める前の上界を使い、$D_{\mathrm{all}}=1000$ のとき $D_{\mathrm{rows}}$ の下界を求めよ。

<!-- solution-start -->
**詳細解答。** 積重みの悪い割合は $w_0(B_0)\le1/100+4/101$、$w_1(B_1)\le2/100+4/103$。係数は $(1+1/10)/(1-1/10)=11/9$。従って欠落割合は

$$
\delta\le\frac{11}{9}\left(\frac3{100}+\frac4{101}+\frac4{103}\right)
\approx0.13254.
$$

欠落次元は $132.54\ldots$ 以下、整数なので132以下。$D_{\mathrm{rows}}\ge868$。二つの素数の悪い組の独立性は使わず和集合の上界だけを用いた。
<!-- solution-end -->

### Level C

<a id="ex-rhp17-c1"></a>

#### C1. 列の圧縮と行の欠落を合わせる
- Level: C
- ID: RHP17-C1

[ほぼ直交性からの二乗平均評価](#prop-rhp17-bessel-frame-estimate) の五条件が成立するとする。$D=1000,\ D^*=1000,\ \sigma=1/50,\ \Delta^S=50000,\ \delta'=1/100,\ e_0=1/10000,\ \eta_0=\eta_1=1/100$ とする。行の欠落次元は高々20。ある列 $u$ で $d_u^S=200,\ d_u=190$ とする。

(1) 数値条件と $\Delta$ の下界を確認せよ。

(2) 圧縮後の像の和の次元下界と、行への射影後の次元下界を求めよ。

(3) この列の非消滅を確認し、非零 pairing を得るために追加で何が必要か説明せよ。

<!-- solution-start -->
**詳細解答。** (1) $\sigma=0.02\le0.05$、$\sqrt{e_0}=0.01=\sigma/2$、$\eta_i=\sigma/2$、$\delta'=0.01\le1/4$。$D=1000\le1010=(1+\eta_1)D^*$、$D^*=\sigma\Delta^S=1000$。従って $\Delta\ge(1-\delta')\Delta^S=49500$。Gramの仮定は問題文の入力である。

(2) 係数は $1+5/50+3/10=1.4$。[ほぼ直交性からの二乗平均評価](#prop-rhp17-bessel-frame-estimate) により $\dim E\ge1000/1.4=714.285\ldots$、整数性から715以上。行の直交補空間は高々20次元である。$\pi_{\mathrm{row}}|_E$ の核は $E\cap E_{\mathrm{row}}^\perp$ なので階数は $\dim E-\dim(E\cap E_{\mathrm{row}}^\perp)\ge715-20=695$。

(3) [対角Gram誤差による列の非消滅](#lem-rhp17-poincare-nonvanishing) の核の上界は $e_0d_u^S=200/10000=0.02$、整数性から核は零。$d_u=190>0.02$ なので分岐列を制限しても非零である。ただし行の供給が不足すれば、この特定の列が行の直交補空間へ入る可能性は残る。許された試験行がこの列の像の非零ベクトルを検出できるという条件（例えば全空間を張ること）が要る。それを得てから [条件付きBesselId](../RHP16/index.md#thm-rhp16-bessel-id) の非零対の仮定を満たす。
<!-- solution-end -->

<a id="ex-rhp17-c2"></a>

#### C2. 平行移動の第二モーメントと貪欲選択
- Level: C
- ID: RHP17-C2

$\Gamma=\mathbb Z/3\mathbb Z$ が $T=\mathbb C^3$ に座標の巡回置換で作用し、$B:\mathbb C\to T,\ B(z)=ze_1$ とする。全平行移動の第二モーメントを計算し、像の和を求めよ。さらに別の模型で目標次元 $D=1200$、各選択で未被覆次元が $1/5$ 以上減ると仮定し、未被覆率 $1/20$ 以下にするのに十分な回数を指数関数による上界から求めよ。

<!-- solution-start -->
**詳細解答。** 巡回置換は基底を置換するのでユニタリ。$B^*\rho(0)B=1$、残り二つは $e_1$ と異なる基底ベクトルとの内積なので0。従って $\sum_u\|B^*\rho(u)B\|_{\mathrm{HS}}^2=1$、これに $|\Gamma|=3$ を掛けると全組の二乗和は3。実際 $A_0,A_1,A_2$ は三つの標準基底への写像で $Q=I_3$、跡も二乗の跡も3。[Gram二乗平均による像の次元評価](#prop-rhp17-gram-second-moment) は $9/3=3$ 次元を与える。

別の模型では $q_j\le1200(4/5)^j\le1200e^{-j/5}$。$e^{-j/5}\le1/20$ を解くと $j\ge5\log20\approx14.979$ なので15回で十分。途中で目標の60次元以下になれば追加は不要である。実際の可読版では一段の減少率が列と目標の次元比に依存するため、この数値をそのまま適用できない。
<!-- solution-end -->

