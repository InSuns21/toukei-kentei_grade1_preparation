# RHP40 内形式の跡比較と貪欲な次元充填

前提講座：[RHP17 ほぼ直交性と次元評価](../RHP17/index.md)、[RHP39 有限・無限軌道積分と二つのモーメント](../RHP39/index.md)。

## 1. なぜ跡を比較するのか

前講では同一の規格化周期写像 $A:X\to Y$ を使い、良い型への直交射影 $Q$、有限群 $G$ のユニタリ作用 $\rho$ に対して次の二つの評価を導きました。$d_X=\dim X>0$、$Y_T=QY$、$d_T=\dim Y_T$、$b\ge1000$ とします。$q_g=A^*\rho(g)A:X\to X$ と書きます。随伴と Hilbert–Schmidt ノルムは前講と同じ規約です。

$$
\|QA\operatorname{pr}_Z\|_{\rm HS}^2\ge\dim Z-5b^{-4}d_X
\quad(Z\subset X),
$$

$$
\sum_{g\in G}\|A^*\rho(g)A\|_{\rm HS}^2
\le(1+9b^{-4})\frac{d_X^2}{\delta\mu}.
$$

第一式は [良い型の射影後の下側評価](../RHP39/index.md#prop-rhp39-projected-moment)、第二式は [固定部分群からの全体モーメント](../RHP39/index.md#thm-rhp39-global-moment) の帰結です。$\delta$ は指定の局所形式次数の積、$\mu$ は定値格子の種の質量です。これらが正であり $d_T\le |G|\delta\mu$ を示せれば、第二式に $d_T$ を掛けたとき分母が相殺されます。

しかし $Y_T$ が属する実群は一般に非コンパクトで、そこで直接次元を数えるのは容易ではありません。そこで有限素点の群とレベルを揃えた定値の群へ移します。そのために必要なのが跡比較です。次元は恒等作用素の跡ですが、次講以降の行列式の比較では恒等作用素以外の情報も必要です。

## 2. 内形式と共通の作用素

同じ階数 $r$ の Hermitian 空間 $V_s,V_{s'}$ を考えます。ここで Hermitian 形式は複素共役を伴う半双線形形式で、対称性は $h(y,x)=\overline{h(x,y)}$ です。実素点での行列は [Hermitian 行列](../../../基礎科目/LA/LA5/index.md#def-la5-hermitian) で表されますが、正定値とは限りません。添字は実素点での正負の符号の個数を表します。固定稿では有限アデール点のユニタリ群を指定の枠で同定し、同じ有限レベル $K$ と二倍された Harish–Chandra パラメータ $l$（無限素点の表現を指定する重み）を採用します。実素点では符号が異なり得ます。このように代数閉体上では同じ型の群であっても、基礎体上の形が異なります。ここで比較するのはこの固定された二つの内形式です。

各群の保型形式空間を $M_s,M_{s'}$、前講の良い型の冪等元を $e_0$、良い部分空間を $M_s^g=e_0M_s$ とします。選択素点の外の球 Hecke 作用素（固定ベクトル上で二重剰余類を平均する作用素）の代数 $\mathcal H$ は、有限群の同定を通じ両空間に作用します。

一般に複素単位的代数とは、複素ベクトル空間に双線形で結合的な積と単位元 $1$ があるものです。その表現は各代数元を線形作用素へ送り、和・複素スカラー倍・積・単位元を保つ写像です。作用素の跡は任意の基底での表現行列の対角成分の和です。以下、代数元 $T$ とその作用 $T_M$ は区別します。

例えば $M_s=\mathbb C^2,M_{s'}=\mathbb C^2$ の次元が等しくても、同じ記号 $T$ がそれぞれ $\operatorname{diag}(1,2),\operatorname{diag}(1,3)$ として作用するなら跡は3と4です。次元の等しさは作用素の跡の等しさを保証しません。

<a id="def-rhp40-common-trace"></a>

<!-- formal-statement-start -->
> **定義（共通代数の跡一致）**
>
> 複素単位的代数 $\mathcal H$ と、その単位元を恒等作用素へ送る有限次元複素表現 $M,N$ を考える。各 $T\in\mathcal H$ が誘導する作用素を $T_M,T_N$ と書く。全ての $T$ について

$$
\operatorname{tr}(T_M)=\operatorname{tr}(T_N)
$$

> が成立するとき、二つの表現は共通代数の跡が一致するという。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp40-common-trace -->
**定義の確認**

$\mathcal H=\mathbb C[t]$ とし、$M=N=\mathbb C^2$ で $t_M=\operatorname{diag}(1,2)$、$t_N=\operatorname{diag}(2,1)$ とします。両空間で標準基底を使います。多項式 $p(t)=\sum_{j=0}^m c_jt^j$ の作用を $p(t_M)=\sum_j c_j(t_M)^j$（$N$ も同様）と定めます。同じ行列の冪の積は $(t_M)^i(t_M)^j=(t_M)^{i+j}$ なので、多項式の和・スカラー倍・積・単位元を保ちます。対角行列の各冪を計算すると

$$
p(t_M)=\operatorname{diag}(p(1),p(2)),
\qquad
p(t_N)=\operatorname{diag}(p(2),p(1)).
$$

跡は対角成分の和なので、任意の $p$ で両跡は $p(1)+p(2)$。生成元だけでなく全ての代数元について確認できました。$t_N=\operatorname{diag}(1,3)$ なら $T=t$ で失敗します。
<!-- definition-example-end -->

<a id="prop-rhp40-common-determinant"></a>

<!-- formal-statement-start -->
> **命題（跡一致からの行列式比較）**
>
> 複素単位的代数の有限次元表現 $M,N$ が [共通代数の跡一致](#def-rhp40-common-trace) を満たすなら、両次元は等しく、全ての $T\in\mathcal H$ について作用素の[特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial)と行列式が等しい。
<!-- formal-statement-end -->

### 証明の見取り図

単位元で次元を読み取り、同じ代数元の冪で固有値のべき和を読み取ります。べき和から[特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial)の係数を順に復元します。

<!-- proof-start -->
### 証明

$T=1$ を使うと $n=\dim M=\dim N$。$n=0$ なら[特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial)と行列式はともに1です。

$n>0$ とし、一方の固有値を代数的重複度込みで $\lambda_i$ とします。[Schur の三角化](../../../基礎科目/LA/LA5/index.md#thm-la5-schur) により、複素行列 $T_M$ はユニタリ相似変換で対角成分 $\lambda_i$ を持つ上三角行列になります。

その $j$ 乗の対角成分は $\lambda_i^j$ なので

$$
p_j=\operatorname{tr}((T_M)^j)=\sum_{i=1}^n\lambda_i^j.
$$

表現が積を保つため $(T^j)_M=(T_M)^j$、$N$ についても同様です。跡一致を代数元 $T^j$ に適用すると両表現の $p_j$ が一致します。

$P(z)=\prod_{i=1}^n(1-\lambda_i z)=\sum_{j=0}^n a_j z^j$ とすると $a_0=1$。ここで $\lambda_i$ は固定し、形式変数 $z$ だけを動かします。$P'(z)=dP/dz$ は形式微分で、$z^m$ を $mz^{m-1}$ に送る線形操作です。定数項が1の各因子 $1-\lambda_i z$ は形式的べき級数として可逆で、その逆元は $\sum_{m\ge0}\lambda_i^m z^m$ です。積の微分則とこの逆元を用いると

$$
P'(z)=P(z)\sum_i\frac{-\lambda_i}{1-\lambda_i z}
=-P(z)\sum_{j\ge1}p_j z^{j-1}.
$$

$z^{j-1}$ の係数を比べると $j a_j=-\sum_{i=1}^j p_i a_{j-i}$。$j=1,\ldots,n$ の順に一意に $a_j$ を求められます。[特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial)は $u^nP(1/u)$、行列式は $(-1)^na_n$ なので一致します。
<!-- proof-end -->

この結論を使うには、比較する二つの作用素が単一の $T$ の作用であると確かめる必要があります。固定稿の Rallis 作用素では、各項の有限真空係数と剰余体の位数による規格化が一致し、行列係数に現れる群元が選択素点の外にあることを使います。コンパクト部分群 $K^0$ の固定ベクトル $y,z$ について、有限剰余集合 $K^0/(K^0\cap\gamma K^0\gamma^{-1})$ の代表 $k$ を選ぶと $\langle\rho(k\gamma)y,z\rangle=\langle\rho(\gamma)y,z\rangle$。従って代表について平均した球作用素の行列係数も同じです。両空間で共通の平均を取るため、有限部分和は $\mathcal H$ の二つの作用の同時像に属します。有限次元空間の線形部分空間は閉じているので、収束した和も同時像に属します。これは共通作用素を作る論証であって、Rallis 作用素と持ち上げの随伴合成の解析的同定は別途必要です。

## 3. 幾何学的な跡比較の入力

固定稿 canonical/sections/trace.tex では、良い型に含まれる原始ラベルが一つの選択素点で尖点的な有限指標を与えることから始めます。原始ラベルの根は位数 $q^r-1$ を持ち、$0<a<r$ に対し $q^a-1<q^r-1$ なので Frobenius 軌道の長さは $r$ です。Green の有限指標対応を使うとこの軌道の一箱分割に対応する指標は尖点的です。ここで尖点的とは、この有限群の真の座標放物型部分群のユニポテント根基 $U$ による不変部分空間が0となる性質を指します。

表現 $\pi$ の $U$ 不変部分空間への平均は $|U|^{-1}\sum_{u\in U}\pi(u)$ です。実際にこれを左から $\pi(v)$（$v\in U$）で掛けても和が変わらず、不変ベクトルには恒等として作用します。尖点性でこの平均が0なら、任意の $a,b$ に対して

$$
\sum_{u\in U}\chi(aub)
=\operatorname{tr}\left(\pi(a)\sum_{u\in U}\pi(u)\,\pi(b)\right)=0 .
$$

従って中心冪等元の係数 $\chi(1)\overline{\chi(g)}/|G_w|$ の同様の和も0です。レベルへの持ち上げは有限剰余ごとにこの係数を与えるため、放物型方向の積分も消えます。Green 対応と尖点性は引用する表現論の入力ですが、この消滅への移行は有限群の平均で確認できます。

固定稿の幾何学的な論証は、次の条件を満たす試験作用素に対し、[特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial) $R$ ごとの寄与 $I_s(R)$ を比較します。

| 分類 | 必要な入力と帰結 |
| --- | --- |
| 可約 $R$ | 補助素点の剰余体上での行列の[特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial)に零が単根として現れるので固有の冪を除く。互いに素な非定数因子に分解し、放物型降下による消滅を適用する。 |
| 既約・非楕円的 $R$ | ある実素点の根 $z$ が $|z|\ne1$。畳み込み冪等核の三重積分と対数ノルム増分の可積分性により消滅する。 |
| 既約・楕円的 $R$ | 全実素点で根が単位円上にある。有限中心化群の測度の一致、実軌道積分の指標公式、符号配置の対応を使用する。 |

可約な場合に冪を除く理由を確認します。$R=H^a$（$a>1$）で $R$ がモニック整係数なら、根は整であり、モニック因子 $H$ の係数も整閉な局所整数環に入ります。剰余でも $\bar R=\bar H^a$ となるため、零根の重複度は $a$ の倍数で、単根になれません。複数の既約因子を持つ場合は互いに素な二つの非定数因子に分け、固定稿の局所放物型降下を用います。

非楕円的な場合、左固有ベクトル $v$ を取り、$h(x)=\log\|vx\|$ と置きます。固有値を $z$ とすると、

$$
h(\gamma x)-h(x)=\log|z|=\ell\ne0.
$$

畳み込み冪等核 $p*p=p$ の三重積分では、始点から終点までの三つの増分の和が $\ell$ です。巡回対称性により三つの増分の積分値は等しいとします。

最初の二つの増分を足した積分は二つの核を畳み込むことで一つの増分の積分と一致します。共通値を $J$ とすれば $2J=J$、よって $J=0$。三つの和を積分すると

$$
\ell I_s(R)=3J=0
$$

となり寄与が消えます。ここでは三重核と増分を掛けた積分が絶対可積分で、巡回変数変換が許されることが不可欠です。

楕円的な場合は正負の個数を $n_+,n_-$ とします。固定稿が用いる実素点の軌道積分公式は、根の順序を全て加えたとき

$$
(-1)^{n_+n_-}\sum_{\sigma\in S_r}O_s(z\circ\sigma)
=n_+!n_-!\,\overline{\chi_{l,\mathrm{cpt}}(z)}
$$

となるものです。$O_s$ は形式次数で規格化した核の軌道積分、右辺は定値形の指標です。同じ符号配置の順序の重複が $n_+!n_-!$ 個なのでこれが相殺されます。同じ符号型を $f$ 個の実素点で比較し $f$ が偶数なら全符号は $(-1)^{fn_+n_-}=1$。有限因子が変わらないという入力と合わせて $I_s(R)=I_{s'}(R)$ になります。最後に pre-trace の絶対収束と共通の正のレベル体積を用いて全跡を比較します。[RHP17のpre-traceによる重複度誤差の還元](../RHP17/index.md#prop-rhp17-pretrace-multiplicity-error) の場合と同じく、核展開を積分する段階で収束を確認する必要があります。

固定稿の条件は、$r\ge2$、実素点数の偶数性、パラメータの相異と合同 $l_i\equiv r-1\pmod2$、異符号間の差が $2(500r^3+10r^5)$ 以上となることなどです。実軌道積分公式と有限測度の照合、尖点減衰と重み付き積分の可積分性は固定稿が明示する入力です。

### 補助素点を外す有限次元の論証

補助素点でレベルを一つの直線の安定化群へ切り下げ、元のレベルへの平均射影を $E_0$ とします。固定稿ではこの細かいレベル上で、一方向の二重剰余類作用素 $P$ と逆方向の $P^*$ を作ります。剰余体の位数を $q$ とし、$u$ を細かいレベルの固定ベクトル、$u_z$ を直線 $\mathbb F_qz$ への移動とします。

$P$ の右剰余類は $\xi(e_1)=1$ を満たす線形形式 $\xi$、$P^*$ の右剰余類は第一座標が1の列で添字づけます。行と列の積で、固定した $\xi$ に対して $\xi(z)=1$ の列が一度ずつ現れます。$z=e_1$ では $\xi$ の選択数は $q^{r-1}$、他の非零倍では0、第一直線の外では独立な二つの線形条件により $q^{r-2}$ です。全非零列の和は $(q^r-1)E_0u$ なので

$$
\begin{aligned}
PP^*u
&=q^{r-1}u+q^{r-2}\left((q^r-1)E_0u-(q-1)u\right)\\
&=q^{r-2}\left(u+(q^r-1)E_0u\right).
\end{aligned}
$$

この恒等式は細レベルでの二重剰余類代表と同定した場合のものです。一般の Hecke 作用素には自動的に成り立ちません。$P$ の正冪が補助素点で零を単根として持つ剰余形に支えられること、および他の素点の作用素 $L$ と $P,P^*,E_0$ が可換することを用いると、前述の二素点比較は全 $a,j\ge1$ について $\operatorname{tr}(L^aP^j)$ の一致を与えます。ここから元のレベルでの跡を復元します。

<a id="prop-rhp40-level-trace"></a>

<!-- formal-statement-start -->
> **命題（細レベルの跡から元の跡の復元）**
>
> 二つの有限次元複素内積空間上に、それぞれ作用素 $L,P$ と直交射影 $E_0$ があるとする。$L$ は $P,P^*,E_0$ と可換し、共通の $q>1,r\ge2$ に対し

$$
PP^*=q^{r-2}(I+(q^r-1)E_0)
$$

> を満たすとする。全ての正整数 $a,j$ で両空間の $\operatorname{tr}(L^aP^j)$ が一致するなら、$\operatorname{tr}(LE_0)$ も一致する。
<!-- formal-statement-end -->

### 証明の見取り図

$L$ の固有値ごとに跡を取り出し、各部分空間上の $P$ の行列式から $E_0$ の階数を取り出します。零固有値の部分は元の跡に寄与しません。

<!-- proof-start -->
### 証明

両空間の $L$ の非零固有値の和集合を $\alpha_1,\ldots,\alpha_n$ とします。[一般化固有空間](../../../基礎科目/LA/LA4/index.md#def-la4-generalized-eigenspace)

$$
B_\alpha=\ker(L-\alpha I)^m
$$

（$m$ は空間の次元以上）を考えます。[一般化固有空間の直和分解](../../../基礎科目/LA/LA4/index.md#thm-la4-generalized-decomposition) により全空間をこれらの直和として扱えます。

$B_\alpha$ 上で $L=\alpha I+N$ と書けば $N^m=0$ です。$P$ は $L$ と可換なので $N$ とも可換します。

$i\ge1$ では

$$
(N^iP^j)^m=N^{im}P^{jm}=0
$$

となるので $N^iP^j$ は冪零です。その跡は0なので二項展開から

$$
\operatorname{tr}(L^aP^j|_{B_\alpha})
=\alpha^a\operatorname{tr}(P^j|_{B_\alpha}).
$$

零固有値部分も $a\ge1$ なら寄与0です。よって固定した $j$ で跡一致を差し引けば、非零固有値ごとの跡の差 $v_i$ は

$$
\sum_{i=1}^n \alpha_i^a v_i=0\quad(a=1,\ldots,n)
$$

を満たします。係数行列は各列から $\alpha_i$ を括ると Vandermonde 行列となり、その行列式は $\prod_{i<j}(\alpha_j-\alpha_i)\prod_i\alpha_i\ne0$ です。従って各 $v_i=0$。存在しない固有空間は零空間とします。

$PP^*$ は全空間で正定値なので $P$ は可逆です。$P,P^*,E_0$ は $L$ と可換なので

$$
(L-\alpha I)^m B=B(L-\alpha I)^m
\qquad(B=P,P^*,E_0)
$$

が成り立ちます。従ってこれらの作用素は $B_\alpha$ を保ちます。

このため、制限された $P^*$ は制限された $P$ の随伴であり、制限上でも同じ正定値恒等式が成り立ちます。従って制限された $P$ は非零固有値しか持ちません。

二つの制限の固有値の和集合について同じ Vandermonde の議論を $j$ に適用すれば、全非零固有値の代数的重複度が一致します。従って両 $B_\alpha$ の次元 $n_\alpha$ と $P$ の行列式が一致します。

$E_0|_{B_\alpha}$ の階数を $m_\alpha$ とすると、恒等式の行列式を取って

$$
|\det(P|_{B_\alpha})|^2
=q^{(r-2)n_\alpha}q^{rm_\alpha}.
$$

実際、直交射影の像では $E_0=I$、核では $E_0=0$ です。従って右辺の作用素は像の $m_\alpha$ 方向で $q^{r-2}q^r$、核の $n_\alpha-m_\alpha$ 方向で $q^{r-2}$ を掛けるため、その積が上式です。左辺は制限上の随伴が共役転置であることから $\det(PP^*)=\det(P)\overline{\det(P)}$ です。$q>1,r>0$ より右辺から $m_\alpha$ が一意に決まり、両空間で一致します。$N$ と $E_0$ も可換するので $\operatorname{tr}(NE_0)=0$。従って $\operatorname{tr}(LE_0)=\sum_{\alpha\ne0}\alpha m_\alpha$ は一致します。
<!-- proof-end -->

これで二素点で比較できた跡を元のレベルの跡に戻せます。固定稿では $L$ を共通 Hecke 元と個々の良い型冪等元の作用として取り、全ての良い型について加えます。$T$ が $e_0$ と可換なら $\operatorname{tr}(Te_0|M_s)=\operatorname{tr}(T|M_s^g)$ です。射影の核上では $Te_0=0$、像上では $Te_0=T$ だからです。こうして幾何学的・局所的入力の下で [共通代数の跡一致](#def-rhp40-common-trace) が得られます。

## 4. 定値群で次元を数える

定値の Hermitian 空間の最大レベルの類の集合を $C$、各類の有限安定化群を $H_c$ とします。質量 $\mu=\sum_{c\in C}|H_c|^{-1}$ は [RHP38の安定化群付き軌道重み](../RHP38/index.md#def-rhp38-orbit-weight) と同じ重みで類を数えたものです。最大レベルから主レベルへの剰余群が $G$ で、各 $H_c$ が $G$ に自由に作用すれば細レベルの類数は $\sum_c|G|/|H_c|=|G|\mu$ です。

<a id="prop-rhp40-free-level-mass"></a>

<!-- formal-statement-start -->
> **命題（自由レベルでの質量と次元）**
>
> 有限集合 $C$ の各 $c$ に有限群 $H_c$ が付随し、有限集合 $G$ 上に自由に作用するものとする。細レベルの類がそれらの軌道の直和で、各類に共通の $\delta$ 次元の重み空間が付随するとき、全重み空間の直和の次元は

$$
|G|\delta\mu,\qquad \mu=\sum_{c\in C}\frac1{|H_c|}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

自由作用で各軌道の元数が安定化群の位数ではなく作用群の位数そのものになります。類数に共通の重み空間の次元を掛けます。

<!-- proof-start -->
### 証明

固定した $c$ と $g$ で写像 $h\mapsto hg$ が単射で、その像は軌道全体なので軌道の元数は $|H_c|$ です。互いに素な軌道で $G$ を分割するため軌道数は $|G|/|H_c|$。異なる $c$ の細レベル類は区別されるので総数は $|G|\mu$。各類の重み空間の直和には各空間の基底を合わせた基底があり、次元はその総数に $\delta$ を掛けた値になります。
<!-- proof-end -->

例えば $G$ の位数が12、最大レベルの二つの類の安定化群の位数が2と3なら、自由作用の細レベル類は6と4、質量は $1/2+1/3=5/6$。重み次元が4なら全次元は40です。質量を最大レベルの類数2で置き換えると96となり誤ります。

### 固定稿の自由性と重み

固定稿では定値群の主レベルの有理安定化群元 $\gamma$ が各有限素点で共役を除いて整で、$p_0$ 上の指定 $f$ 箇所で恒等に合同とします。基礎の CM 体の次数を $2f$ とすると $a=\operatorname{tr}\gamma-r$ は代数的整数です。

全複素埋め込み $\sigma$ で固有値は単位円上なので、

$$
|\sigma(a)|\le 2r,\qquad
|N_{E/\mathbb Q}(a)|\le (2r)^{2f}.
$$

ここで $E$ は基礎の CM 体です。一方、指定素イデアルで割り切れるため $a\ne0$ なら体ノルムは $p_0^f$ の倍数。尺度条件 $(2r)^{2f}<p_0^f$ と矛盾します。従って $\operatorname{tr}\gamma=r$ です。

単位円上の $r$ 個の固有値の実部は各々1以下で、和が $r$ なので全て1です。定値のユニタリ行列は正規行列なので [複素正規作用素のスペクトル定理](../../../基礎科目/LA/LA5/index.md#thm-la5-normal-spectral) によりユニタリ対角化でき、$\gamma=I$ となります。これで自由性を得ます。

局所の定値重み表現の最高重みを $\lambda_1\ge\cdots\ge\lambda_r$ とすると Weyl の次元公式は

$$
\dim V_\lambda=\prod_{1\le i<j\le r}
\frac{\lambda_i-\lambda_j+j-i}{j-i}
$$

です。例えば $r=3,\lambda=(2,1,0)$ なら三因子は $2,2,2$ で次元8です。固定稿 F7 では非定値側の離散系列（平方可積分な既約表現）の局所形式次数も、指定の Haar 測度とパラメータの照合の下で同じ積になることを用います。形式次数は規格化された行列係数の直交積分の逆比例定数であり、一般には測度の倍率を変えれば変化します。従って Weyl の公式だけでこの等式を結論してはいけません。

各素点の重み次元の積を取ると、F7 の照合からそれが前講の $\delta$ になります。[自由レベルでの質量と次元](#prop-rhp40-free-level-mass) により定値群の全主レベル空間の次元は $|G|\delta\mu$。恒等元の跡比較で $d_T$ は定値群の良い部分空間の次元に等しいので

$$
d_T\le |G|\delta\mu.
$$

ここで初めて前講の [固定部分群からの全体モーメント](../RHP39/index.md#thm-rhp39-global-moment) を

$$
d_T\sum_g\|A^*\rho(g)A\|_{\rm HS}^2
\le|G|(1+9b^{-4})d_X^2
$$

の形にできます。作用素の比較に必要な共通元の同定は、この次元上界だけからは得られません。

## 5. 一つの移動で新しい方向をどれだけ得るか

以下は二つのモーメントを入力とする有限次元の論証です。$F\subset Y_T$ は既に埋めた部分空間です。$d_T>0$ と分かった後で $\alpha=\dim F/d_T$ を用います。$C_g=\rho(g)AA^*\rho(g)^*$ は半正定値作用素です。

<a id="prop-rhp40-new-translate"></a>

<!-- formal-statement-start -->
> **命題（二つのモーメントによる一回の次元増加）**
>
> 非零有限次元複素内積空間 $X$、有限次元複素内積空間 $Y$、線形写像 $A:X\to Y$、有限群 $G$ のユニタリ表現 $\rho$ を考える。$Q$ は全 $\rho(g)$ と可換する直交射影、$Y_T=QY$、$d_X=\dim X$、$d_T=\dim Y_T$ とする。$0<\epsilon<1/16$ とし、全 $Z\subset X$ で

$$
\|QA\operatorname{pr}_Z\|_{\rm HS}^2\ge\dim Z-\epsilon d_X,
$$

$$
d_T\sum_g\|A^*\rho(g)A\|_{\rm HS}^2
\le|G|(1+\epsilon)d_X^2
$$

> が成立するとする。$d_T>0$ であり、任意の $F\subset Y_T$ に対して、ある $g\in G$ は

$$
\dim (Q\rho(g)A)^{-1}(F)
\le\left(\frac{1+\alpha}{2}+\frac32\epsilon\right)d_X,
\quad \alpha=\dim F/d_T
$$

> を満たす。
<!-- formal-statement-end -->

### 証明の見取り図

全移動の像の相関を平均し、既に埋めた部分空間に落ちるノルムが小さい移動を選びます。次に下側評価を、その部分空間の逆像に適用します。

<!-- proof-start -->
### 証明

$Z=X$ とすれば $\|QA\|_{\rm HS}^2\ge(1-\epsilon)d_X>0$ なので $d_T>0$ です。$C_g$ を上記のように置くと、[RHP39の全体モーメントの準備](../RHP39/index.md#ref-rhp39-positive-type) で見た相関の恒等式と同じ計算により

$$
\begin{aligned}
\left\|\sum_g C_g\right\|_{\rm HS}^2
&=\sum_{g,h}\operatorname{tr}(C_g C_h)\\
&=\sum_{g,h}\|A^*\rho(g^{-1}h)A\|_{\rm HS}^2\\
&=|G|\sum_g\|A^*\rho(g)A\|_{\rm HS}^2 .
\end{aligned}
$$

ここで最後の等号は固定した $g$ について $h\mapsto g^{-1}h$ が全群を走るためです。さらに $P_F=\operatorname{pr}_F$ とおけば

$$
\operatorname{tr}(P_F C_g)
=\operatorname{tr}(A^*\rho(g)^*P_F\rho(g)A)
=\|P_F\rho(g)A\|_{\rm HS}^2.
$$

Hilbert–Schmidt 内積の Cauchy–Schwarz と第二の仮定から

$$
\begin{aligned}
\left(\frac1{|G|}\sum_g\|P_F\rho(g)A\|_{\rm HS}^2\right)^2
&\le\frac{\dim F}{|G|^2}\left\|\sum_g C_g\right\|_{\rm HS}^2\\
&\le\alpha(1+\epsilon)d_X^2.
\end{aligned}
$$

従って少なくとも一つの $g$ でノルム二乗は $\sqrt{\alpha(1+\epsilon)}d_X$ 以下。$2\sqrt{\alpha(1+\epsilon)}\le\alpha+1+\epsilon$ は非負の平方 $(\sqrt\alpha-\sqrt{1+\epsilon})^2\ge0$ から従います。

この $g$ を固定して $Z=(Q\rho(g)A)^{-1}(F)$ とします。$Z$ 上で $Q\rho(g)A$ は $P_F\rho(g)A$ と一致します。なぜなら $F\subset Y_T$ で $P_FQ=P_F$、$Q\rho(g)Ax\in F$ なら $P_FQ\rho(g)Ax=Q\rho(g)Ax$ だからです。また $Q$ は $\rho(g)$ と可換で、$\rho(g)$ はノルムを保ちます。よって

$$
\begin{aligned}
\dim Z-\epsilon d_X
&\le\|QA\operatorname{pr}_Z\|_{\rm HS}^2\\
&=\|P_F\rho(g)A\operatorname{pr}_Z\|_{\rm HS}^2\\
&\le (1+\alpha+\epsilon)d_X/2 .
\end{aligned}
$$

最後に $\epsilon d_X$ を右辺へ足せば主張です。
<!-- proof-end -->

例えば $X=\mathbb C$、$Y_T=\mathbb C^2$、$G$ が二つの座標を交換し $A$ が第一座標への等長埋め込みなら、$A^*\rho(1)A=1$、交換では0です。第二モーメントの左辺は $2\cdot1=2$ で右辺の $2(1+\epsilon)$ 以下です。第一座標が埋まった後は交換を選べば新しい一次元を得ます。全移動が恒等なら第二モーメント左辺は4、$\epsilon<1/16$ の右辺を超えます。

## 6. 貪欲選択と個数の会計

元の固定稿に戻って $\epsilon=(8b^2)^{-1}$ とします。$b\ge1000$ では $5b^{-4},9b^{-4}\le\epsilon$ です（例えば後者は $b^2\ge72$ と同値）。[二つのモーメントによる一回の次元増加](#prop-rhp40-new-translate) を繰り返せます。

<a id="thm-rhp40-greedy-spreading"></a>

<!-- formal-statement-start -->
> **定理（平行移動の貪欲な次元充填）**
>
> [二つのモーメントによる一回の次元増加](#prop-rhp40-new-translate) の設定で $b\ge1000$、$\epsilon=(8b^2)^{-1}$ とする。さらに部分空間 $S\subset X$ が

$$
d_X-d_S\le b^{-8}d_X,\quad d_S=\dim S
$$

> を満たすとする。このとき有限部分集合 $t\subset G$ が存在し、同じ $t$ で

$$
|t|d_S\le5d_T\log(1+2b^2),
$$

$$
\dim\sum_{g\in t}Q\rho(g)A(S)\ge(1-4/b^2)d_T
$$

> が成立する。
<!-- formal-statement-end -->

### 証明の見取り図

未被覆次元がある閾値より大きい間だけ移動を追加し、減少率を積み重ねます。切り上げた回数を費用に換算し、同じ移動のまま源空間を制限したときの損失を加えます。

<!-- proof-start -->
### 証明

まず $S$ ではなく全 $X$ を使います。$F$ の余次元を $c=d_T-\dim F$、$\alpha=\dim F/d_T$ と置きます。

$Q\rho(g)A:X\to Y_T$ に商写像を合成した写像を $B:X\to Y_T/F$ と書きます。その核は

$$
\ker B=(Q\rho(g)A)^{-1}(F)
$$

です。[線形写像の第一同型定理](../../../基礎科目/LA/LA2/index.md#thm-la2-first-isomorphism) により

$$
X/\ker B\cong\operatorname{Im}B
$$

です。[商空間の次元公式](../../../基礎科目/LA/LA2/index.md#thm-la2-quotient-dimension) を使うと、新たに増える次元は

$$
\begin{aligned}
\dim(F+Q\rho(g)A(X))-\dim F
&=d_X-\dim (Q\rho(g)A)^{-1}(F)\\
&\ge\left(\frac{1-\alpha}{2}-\frac32\epsilon\right)d_X .
\end{aligned}
$$

$c>16\epsilon d_T$ の間は $1-\alpha>16\epsilon$ なので括弧は $(1/2-3/32)(1-\alpha)=13(1-\alpha)/32$ より大きく、さらに $(2/5)(1-\alpha)$ 以上です。$\lambda=2d_X/(5d_T)>0$ とすると、余次元の次の値は $(1-\lambda)c$ 以下。最初の $F=0$ で増加が $d_T$ を超えられないため $\lambda\le1$ です。増加が正なら既に使った群元ではあり得ず、新しい群元を追加できます。

$1-\lambda\le e^{-\lambda}$ から、閾値に達していない間の $j$ 回後の余次元は $d_Te^{-j\lambda}$ 以下です。従って

$$
j_0=\left\lceil\lambda^{-1}\log(1/(16\epsilon))\right\rceil
$$

回以内で余次元が $16\epsilon d_T$ 以下となります。群が有限であることは問題になりません。閾値より上なら必ず未選択の元が得られるので、全て選んでも閾値に届かないという状況は仮定と矛盾します。

$|t|\le j_0$、$j_0\lambda\le1+\log(1/(16\epsilon))$ を使うと

$$
\begin{aligned}
|t|d_X
&\le\frac52(1+\log(b^2/2))d_T\\
&\le 5d_T\log(1+2b^2).
\end{aligned}
$$

最後は $b^2/2\le1+2b^2$ と $\log(1+2b^2)\ge1$ によります。余次元の閾値は $16\epsilon d_T=(2/b^2)d_T$ なので、全 $X$ では少なくとも $(1-2/b^2)d_T$ が埋まっています。

次に補空間 $C$ を選んで $X=S\oplus C$ とします。各 $g$ で像の次元は $\dim Q\rho(g)A(C)\le \dim C=d_X-d_S$。従って

$$
\begin{aligned}
\dim\sum_{g\in t} Q\rho(g)A(X)
&\le \dim\sum_{g\in t}Q\rho(g)A(S)\\
&\qquad+|t|(d_X-d_S).
\end{aligned}
$$

後者の損失は

$$
\begin{aligned}
|t|(d_X-d_S)
&\le 5b^{-8}\log(1+2b^2)d_T\\
&\le 10b^{-6}d_T\le2b^{-2}d_T .
\end{aligned}
$$

$\log(1+x)\le x$ と $b^4\ge5$ を使いました。全空間での下界からこの損失を引けば $(1-4/b^2)d_T$。$d_S\le d_X$ なので個数の上界も同じ $t$ で成り立ちます。
<!-- proof-end -->

固定稿の分岐制限は $d_X-d_S\le f d_X/(N-1)\le b^{-8}d_X$ です。ここでは $N-1\ge b^9,f\le b$、自由レベルでの各スカラー作用の次元計数を使用します。源の制限と平行移動の選択は別々の操作ですが、同じ $t$ を保つことが重要です。

[RHP38の体積規格化周期写像](../RHP38/index.md#def-rhp38-scaled-map) の $A=(v\nu)^{-1/2}\Pi$ と実際に使う $P_g=(c_B/c_{\rm ss})|G|Q\rho(g)\Pi|_S$ の差は非零スカラーです。従って $P_g(S)=Q\rho(g)A(S)$ で、上の二結論をそのまま固定稿 Theorem B に戻せます。形式証明の可読版の宣言 New.enough_forms は同じ役割を持ちますが、定数や許容データの型は版ごとに確認する必要があります。ここで証明した定理は固定稿の二モーメントと分岐制限からの帰結です。

## 7. 演習

### Level A

<a id="ex-rhp40-a1"></a>

#### A1. 次元と跡
- Level: A
- ID: RHP40-A1

二次元空間上の $L=\operatorname{diag}(1,3)$ と $L'=\operatorname{diag}(2,2)$ について、恒等元、$L$ と $L'$、および二乗の跡を計算してください。次元と一回の跡の一致だけで行列式が等しいか判定してください。

<!-- solution-start -->
**詳細解答。** 恒等元の跡は両方2、一次の跡も $1+3=2+2=4$。二乗の跡は $1+9=10$ と $4+4=8$ で異なります。行列式は3と4です。[跡一致からの行列式比較](#prop-rhp40-common-determinant) で一次だけでなく高次のべきの跡を使う理由が分かります。
<!-- solution-end -->

<a id="ex-rhp40-a2"></a>

#### A2. 放物型方向の平均
- Level: A
- ID: RHP40-A2

位数2の群の符号表現 $\pi(1)=1,\pi(t)=-1$ で平均作用素を計算してください。$a=t,b=1$ のとき $\sum_u\pi(aub)$ は何ですか。

<!-- solution-start -->
**詳細解答。** 平均は $(1-1)/2=0$、従って不変空間は零です。$u=1,t$ を代入すると $\pi(t)+\pi(t^2)=-1+1=0$。一般の $a,b$ でも $\pi(a)(1+\pi(t))\pi(b)=0$ となります。本文の尖点的指標の消滅と同じ平均の機構です。
<!-- solution-end -->

<a id="ex-rhp40-a3"></a>

#### A3. 質量による次元
- Level: A
- ID: RHP40-A3

$|G|=24$、三つの最大レベル類の安定化群位数が $2,4,6$、各作用は自由とします。重み次元3のとき、細レベル類数と全次元を求めてください。

<!-- solution-start -->
**詳細解答。** [自由レベルでの質量と次元](#prop-rhp40-free-level-mass) によると各類は $24/2=12,24/4=6,24/6=4$ に分かれ、総数22。質量は $1/2+1/4+1/6=11/12$ で $24\mu=22$。全次元は $22\cdot3=66$ です。
<!-- solution-end -->

<a id="ex-rhp40-a4"></a>

#### A4. 固有値と重み
- Level: A
- ID: RHP40-A4

階数3で最高重み $\lambda=(3,1,0)$ を Weyl の次元公式へ代入してください。また局所形式次数がこの値と等しいと結論するのに追加で何が必要ですか。

<!-- solution-start -->
**詳細解答。** 対 $(1,2)$ は $(3-1+1)/1=3$、$(1,3)$ は $(3-0+2)/2=5/2$、$(2,3)$ は $(1-0+1)/1=2$。積は $3\cdot(5/2)\cdot2=15$。形式次数との一致には離散系列のパラメータがこの重みと対応すること、および直交積分の Haar 測度が固定稿 F7 の規格化と一致することが必要です。
<!-- solution-end -->

### Level B

<a id="ex-rhp40-b1"></a>

#### B1. 細レベルの行列式
- Level: B
- ID: RHP40-B1

$q=3,r=2$、ある非零一般化固有空間の次元5とします。そこで $|\det P|^2=81$ なら $E_0$ の階数を求めてください。$|\det P|^2=27$ は同じ仮定で可能ですか。

<!-- solution-start -->
**詳細解答。** [細レベルの跡から元の跡の復元](#prop-rhp40-level-trace) の証明の式は $|\det P|^2=3^{(2-2)5}3^{2m}=3^{2m}$。81は $3^4$ なので $m=2$。27は $3^3$ で $m=3/2$ となり階数は整数なので不可能です。
<!-- solution-end -->

<a id="ex-rhp40-b2"></a>

#### B2. 共通作用素の行列式
- Level: B
- ID: RHP40-B2

二つの三次元表現で同一の $T$ の一次、二次、三次の跡が $p_1=6,p_2=14,p_3=36$ と一致します。[特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial)を計算してください。

<!-- solution-start -->
**詳細解答。** [跡一致からの行列式比較](#prop-rhp40-common-determinant) の係数再帰で $a_0=1,a_1=-6$。
$$
2a_2=-(6(-6)+14)=22,\quad a_2=11 .
$$
$$
3a_3=-(6\cdot11+14(-6)+36)=-18,\quad a_3=-6 .
$$
従って両作用素の[特性多項式](../../../基礎科目/LA/LA4/index.md#def-la4-characteristic-polynomial)は $u^3-6u^2+11u-6$、行列式は6です。行列式を求めるには三次までの跡の一致を使いました。
<!-- solution-end -->

<a id="ex-rhp40-b3"></a>

#### B3. 相関と像
- Level: B
- ID: RHP40-B3

$X=\mathbb C$、$Y_T=\mathbb C^3$、位数3の巡回群が標準基底を巡回し、$Q=I,A(1)=e_1$ とします。$C_g$ の総和と第二モーメントを計算し、$F=\langle e_1,e_2\rangle$ から次元を増やす元を選んでください。

<!-- solution-start -->
**詳細解答。** 各 $C_g$ は $e_1,e_2,e_3$ への直交射影のいずれかなので総和は $I$、その Hilbert–Schmidt 二乗ノルムは3。$A^*\rho(g)A$ は恒等元で1、他は0で二乗和は1です。$d_T=3,|G|=3,d_X=1$ だから第二モーメントは $3\le3(1+\epsilon)$。二回巡回させる元は $e_3$ を与え、$F$ への射影ノルムは0。$F$ と合わせた像の次元は3になります。
<!-- solution-end -->

<a id="ex-rhp40-b4"></a>

#### B4. 切り上げの効果
- Level: B
- ID: RHP40-B4

一段で余次元を $(1-\lambda)$ 倍以下にできるとし、$\lambda=1/5$、停止閾値が初期余次元の $1/100$ とします。指数による回数の上界を計算してください。

<!-- solution-start -->
**詳細解答。** $j_0=\lceil5\log100\rceil=\lceil23.0258\ldots\rceil=24$。$e^{-24/5}=e^{-4.8}\approx0.00823<0.01$ です。23回では指数上界 $e^{-4.6}\approx0.01005$ なので、その上界からは閾値以下を保証できません。実際の $(4/5)^j$ はより早く減少し得ますが、[平行移動の貪欲な次元充填](#thm-rhp40-greedy-spreading) は保守的な指数上界を使います。
<!-- solution-end -->

### Level C

<a id="ex-rhp40-c1"></a>

#### C1. 二モーメントから分岐部分の像へ
- Level: C
- ID: RHP40-C1

$b\ge1000$ とし、第1節の二モーメント、$d_T\le|G|\delta\mu$、$d_X-d_S\le b^{-8}d_X$ を仮定します。平行移動の集合を同じに保ちながら、個数と分岐部分の像の二つの上限・下限を再現してください。次元の上界だけで非恒等 Hecke 元の行列式比較が可能かも答えてください。

<!-- solution-start -->
**詳細解答。** 次元上界を第二モーメントに掛けると
$$
d_T\sum_g\|q_g\|_{\rm HS}^2
\le|G|(1+9b^{-4})d_X^2 .
$$
$\epsilon=(8b^2)^{-1}$ なら $9b^{-4}\le\epsilon$ かつ $5b^{-4}\le\epsilon$。第一の評価を $Z=X$ で使い $d_T>0$ を得ます。[二つのモーメントによる一回の次元増加](#prop-rhp40-new-translate) によって、余次元割合 $1-\alpha>16\epsilon$ の間に増える次元は
$$
d_X\left((1-\alpha)/2-3\epsilon/2\right)
\ge(2/5)(1-\alpha)d_X .
$$
$\lambda=2d_X/(5d_T)$ と置くと余次元は一回ごとに $(1-\lambda)$ 倍以下、最初の増加が $d_T$ を超えないので $\lambda\le1$ です。高々 $\lceil\lambda^{-1}\log(b^2/2)\rceil$ 回で $2d_T/b^2$ 以下になります。切り上げを含めて
$$
|t|d_X\le(5/2)(1+\log(b^2/2))d_T
\le5d_T\log(1+2b^2).
$$
同じ $t$ を使い、$X=S\oplus C$ の各 $C$ の像の次元を加えると制限の損失は $|t|(d_X-d_S)$ 以下。これを $5b^{-8}\log(1+2b^2)d_T\le10b^{-6}d_T\le2d_T/b^2$ で抑え、全 $X$ の下界 $(1-2/b^2)d_T$ から引きます。従って像の次元は $(1-4/b^2)d_T$ 以上で、$d_S\le d_X$ なので個数の上界も成立します。

非恒等元の行列式には [跡一致からの行列式比較](#prop-rhp40-common-determinant) のべき跡が必要です。次元の上界は単位元についての情報だけなので、同一の Hecke 元に関する固有値の情報を与えません。
<!-- solution-end -->

## 8. 原資料と到達点

- [Adriazola 固定稿 canonical/sections/b.tex](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/b.tex)：B:one、B:greedy、B:ramification、B:theorem。
- [同 canonical/sections/trace.tex](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/trace.tex)：tr:label、tr:geometry、tr:line、tr:parahoric、tr:uses。
- [Liu, arXiv:2611.38136v2](https://arxiv.org/abs/2611.38136v2)：Part II の関連読解資料。

固定稿の F7 の幾何学的・局所的な入力と、そこから次元を得て二モーメントで像を埋める有限次元の論証を区別しました。固定稿の実軌道積分公式、有限中心化群の測度、尖点減衰、形式次数の照合を独立に全て証明したという意味ではありません。次講ではこの次元情報と、共通作用素として比較する必要がある行列式の情報を積公式へ接続します。
