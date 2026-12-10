# HCP12 次元4の中間次数・既知例・Tate予想／モチーフとの接点と未解決性

三次元までは、因子の代数性を高い余次元へ移すことで有理Hodge予想を証明できた。四次元では曲面の類が中央に位置し、因子の積だけでは取り出せない成分が現れる。ここではその成分を実際に計算する方法を作り、既知の成立例が何を保証するかを調べる。最後に係数体を変えた類似問題を見渡す。

直接前提：[HCP4](../HCP4/index.md)、[HCP5](../HCP5/index.md)、[HCP8](../HCP8/index.md)、[HCP10](../HCP10/index.md)、[HCP11](../HCP11/index.md)、[ETO12](../../ETO/ETO12/index.md)（有限体との比較）。

## 1. 四次元のどの部分が未解決なのか

以下 $X$ は滑らかな連結複素射影四次元多様体、$H^k=H^k(X;\mathbb Q)$ は解析化の特異コホモロジーとする。射影埋込みの超平面類を $h\in H^2$、$L$ を $h$ とのcup積とする。$L:H^k\to H^{k+2}$ は次数を2増やす。$L^j$ はこの作用を $j$ 回合成したもので、$L^0$ は恒等写像である。

整数 $0\le p\le4$ に対し、[有理Hodge類](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-hodge-class)の空間を $\operatorname{Hdg}^p(X)=H^{2p}\cap H^{p,p}(X)$ と書く。交わりでは有理類を複素化している。

[余次元1の有理Hodge予想](../HCP3/index.md#thm-hcp3-rational-divisors)と[余次元のLefschetz移送](../HCP4/index.md#prop-hcp4-transfer)を $n=4,p=1$ に適用すると、$L^2$ が余次元1から3へ代数性を移す。

余次元0では連結性から $H^0=\mathbb Q$ であり、全空間の類は単位元1である。

余次元4では複素向きと[Poincaré双対性](../../../幾何系/ATOP/ATOP36/index.md#thm-atop36-poincare-duality)の有理係数版により $H^8\cong\mathbb Q$ であり、点の類は基本類への評価が1なので生成元となる。この議論は[低次元の場合の端次数の証明](../HCP4/index.md#thm-hcp4-low-dimension)と同じく任意の次元で使える。従って残るのは余次元2である。

| 余次元 | コホモロジー次数 | 代数性の根拠 |
| --- | --- | --- |
| 0 | 0 | 全空間 |
| 1 | 2 | Lefschetz (1,1)定理 |
| 2 | 4 | 原始成分の代数性が残る |
| 3 | 6 | 余次元1から $L^2$ |
| 4 | 8 | 点 |

[原始コホモロジー](../../../幾何系/HOD/HOD1-12/index.md#def-hod1-12-primitive-cohomology)では指数が $n-k+1$ である。$n=k=4$ なら指数は1で、超平面類とKähler類の非零定数倍による違いは核を変えない（[四次元の中央Hodge類の分解](../HCP4/index.md#prop-hcp4-middle-obstruction)）。従って $P=\ker(L:H^4\to H^6)$ である。さらに $P_H=P\cap\operatorname{Hdg}^2(X)$ と書く。[四次元の中央Hodge類の分解](../HCP4/index.md#prop-hcp4-middle-obstruction)は

$$
\operatorname{Hdg}^2(X)=L\operatorname{Hdg}^1(X)\oplus P_H
$$

を与える。第一成分はすべて代数的である。第二成分について、どの曲面の有理線形結合を作ればよいかを考えるため、任意の四次類を原始部分へ射影する写像を導入する。

## 2. 原始成分を取り出す計算

射影とは、直和の片方の成分を取り出す線形写像である。ここでは[超平面類による有理Lefschetz同型](../HCP4/index.md#prop-hcp4-rational-lefschetz)を $n=4,k=2$ に適用して $L^2:H^2\to H^6$ が可逆となる。四次類に一度 $L$ を作用させ、二次類へ逆に戻してから引き算すればよい。

$I$ は $H^4$ の恒等写像、$(L^2)^{-1}$ は $H^6$ から $H^2$ への逆写像であり、合成は右から順に作用させる。

<a id="prop-hcp12-primitive-projection"></a>

<!-- formal-statement-start -->
> **命題（中央次数の原始射影）**
> 滑らかな連結複素射影四次元多様体 $X$ と超平面類のcup積作用 $L$ について、
>
$$
\pi=I-L(L^2)^{-1}L:H^4(X;\mathbb Q)\to H^4(X;\mathbb Q)
$$
>
> は冪等、すなわち $\pi^2=\pi$ であり、像は $P=\ker L$、核は $LH^2(X;\mathbb Q)$ である。さらに有理Hodge類の空間を保ち、その上で像は $P_H=P\cap\operatorname{Hdg}^2(X)$ となる。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[超平面類による有理Lefschetz同型](../HCP4/index.md#prop-hcp4-rational-lefschetz)を $n=4,k=2$ に適用すると $L^2:H^2\to H^6$ は有理線形同型である。$\beta\in H^4$ に対して $\alpha=(L^2)^{-1}L\beta\in H^2$ と置く。この順番なら各写像の定義域と到着空間が一致する。

$$
L\pi\beta=L\beta-L^2\alpha
=L\beta-L\beta=0.
$$

従って像は $P$ に含まれる。逆に $\gamma\in P$ なら $L\gamma=0$ だから $\pi\gamma=\gamma$ であり、像は $P$ 全体となる。$\pi\beta\in P$ にもう一度作用させると $\pi(\pi\beta)=\pi\beta$ である。

また $\pi\beta=0$ なら $\beta=L\alpha$。逆に $\beta=L a$（$a\in H^2$）なら

$$
\pi(La)=La-L(L^2)^{-1}L^2a=0.
$$

これで核も確定した。$\beta$ が有理Hodge類なら $L\beta$ は有理 $(3,3)$ 型である。[型を保つ有理Lefschetz同型](../HCP4/index.md#prop-hcp4-rational-lefschetz)の逆写像で $\alpha$ は有理 $(1,1)$ 型となる。従って $\beta-L\alpha$ は有理 $(2,2)$ 型であり、像は $P_H$ に含まれる。$P_H$ の各元を固定するので逆包含も成立する。
<!-- proof-end -->

この操作はコホモロジー上の線形写像である。任意のコホモロジー類に対して $(L^2)^{-1}$ が代数的対応で実現されると主張しているわけではない。次に、Hodge類に限って代数的サイクルの像がどう変わるかを証明する。

## 3. 原始部分の基底をサイクルで埋める

$CH^2(X)_{\mathbb Q}=CH^2(X)\otimes_{\mathbb Z}\mathbb Q$ は余次元2のサイクルを有理同値で割り、有理係数を許した空間である。[サイクル類写像](../../CYC/CYC10/index.md#def-cyc10-cycle-class)の有理係数版を $\operatorname{cl}_{\mathbb Q}$ とし、像を $A=\operatorname{im}\operatorname{cl}_{\mathbb Q}$ と書く。[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)から $A\subset\operatorname{Hdg}^2(X)$ である。

原始射影を施した曲面の類が $P_H$ を何次元埋めるかを調べれば、一般のHodge類についての全射性を判定できる。

<a id="prop-hcp12-primitive-span"></a>

<!-- formal-statement-start -->
> **命題（原始成分の生成判定）**
> 滑らかな連結複素射影四次元多様体 $X$ と超平面類に対し、$L$ を超平面類とのcup積作用とする。$H^k=H^k(X;\mathbb Q)$、$A=\operatorname{im}(\operatorname{cl}_{\mathbb Q}:CH^2(X)_{\mathbb Q}\to H^4)$、$P_H=\ker(L:H^4\to H^6)\cap\operatorname{Hdg}^2(X)$ と置く。中央次数の原始射影 $\pi=I-L(L^2)^{-1}L$ は
>
$$
\pi(A)=A\cap P_H
$$
>
> を満たし、余次元2の有理Hodge予想は $\pi(A)=P_H$ と同値である。特に $m=\dim_{\mathbb Q}P_H$ とし、$m$ 個の曲面サイクルの射影像が一次独立なら予想はその $X$ 上で成立する。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$z\in CH^2(X)_{\mathbb Q}$ とし、$\beta=\operatorname{cl}_{\mathbb Q}(z)$ とする。[中央次数の原始射影](#prop-hcp12-primitive-projection)の証明で得た $\alpha=(L^2)^{-1}L\beta$ は有理 $(1,1)$ 型である。[余次元1の有理Hodge予想](../HCP3/index.md#thm-hcp3-rational-divisors)から $\operatorname{cl}_{\mathbb Q}(d)=\alpha$ となる $d\in CH^1(X)_{\mathbb Q}$ が存在する。

超平面因子を $D\in CH^1(X)$ とすれば、[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)により

$$
\pi\beta=\beta-L\alpha
=\operatorname{cl}_{\mathbb Q}(z-Dd).
$$

$Dd$ は余次元2である。よって $\pi\beta\in A$ であり、射影の像の条件から $\pi\beta\in P_H$。逆に $\gamma\in A\cap P_H$ なら $\pi\gamma=\gamma$ なので $\gamma\in\pi(A)$。

予想が成立すれば $A=\operatorname{Hdg}^2(X)$ だから $\pi(A)=P_H$ である。逆に $\pi(A)=P_H$ と仮定すると、任意の $\beta\in\operatorname{Hdg}^2(X)$ について $\pi\beta$ は $A$ に属する。残りの成分 $L(L^2)^{-1}L\beta$ も上と同じ因子の積で実現できる。二成分を足せば $\beta\in A$ となる。

最後に一次独立な $m$ 個の射影像は $m$ 次元空間 $P_H$ の基底になる。これらがすべて $\pi(A)$ に属するので $\pi(A)=P_H$ を得る。$m=0$ の場合も零空間の等号が成立する。
<!-- proof-end -->

重要なのは $m$ が複素型部分空間の次元ではなく、有理構造との交わりの次元だという点である。[楕円曲線の積の具体例](../HCP5/index.md#thm-hcp5-jacobian-hom)でも、この交わりを調べる必要があった。複素空間 $H^{2,2}$ の大きさだけから、必要な曲面の個数は確定しない。

## 4. 既知例で判定を実行する

### 4.1 射影空間の積

$X=\mathbb P^1\times\mathbb P^3$ とし、二因子の超平面類の引き戻しを $u,v$ とする。Segre埋込みの座標は二因子の斉次座標の積であり、超平面方程式を引き戻すと各因子について一次となる。したがって超平面束の引き戻しは各因子の超平面束のテンソル積である。[解析的指数完全列と第一Chern類](../../CAG/CAG1-10/index.md#thm-cag1-10-exponential)の群準同型性から $h=u+v$ となる。

[射影空間の積のChow環と比較](../../CYC/CYC12/index.md#thm-cyc12-projective-product)により

$$
H^{2*}(X)=\mathbb Q[u,v]/(u^2,v^4).
$$

$u,v$ の次数は2であり、[cup積の次数付き可換性](../../../幾何系/ATOP/ATOP31/index.md#thm-atop31-graded-commutativity)の符号は $(-1)^{2\cdot2}=1$ である。$H^4$ の基底は $uv,v^2$、$H^6$ の基底は $uv^2,v^3$ である。$L$ を前者の基底へ作用させると

$$
L(uv)=uv^2,\qquad
L(v^2)=uv^2+v^3.
$$

原始条件を確かめるため、$\gamma=a uv+bv^2$ と置く。線形性により

$$
L\gamma=(a+b)uv^2+bv^3.
$$

後者の二つの単項式は基底なので、$L\gamma=0$ は $a+b=0,b=0$ と同値である。この連立一次方程式を表す、列を像の座標とする行列は

$$
\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

行列式は1で、上の連立方程式の唯一の解は $a=b=0$ である。従って核は零である。ここでは $P_H=0$ であり、[原始成分の生成判定](#prop-hcp12-primitive-span)から余次元2の予想が成立する。

対照的に $X=\mathbb P^2\times\mathbb P^2$ では $u^3=v^3=0$、$H^4$ の基底は $u^2,uv,v^2$ である。$L$ の像はそれぞれ $u^2v,u^2v+uv^2,uv^2$。核の条件は係数 $(a,b,c)$ に対して $a+b=b+c=0$ だから

$$
P=\mathbb Q(u^2-uv+v^2).
$$

各基底の元は二つの超平面因子の積であり、[代数的サイクル類のHodge型](../HCP1/index.md#thm-hcp1-cycle-type)から全て有理 $(2,2)$ 型である。原始部分の基底は点と射影平面の積、直線二本の積、射影平面と点の積を係数 $1,-1,1$ で足せば実現される。原始部分が非零であっても予想は成立する。

### 4.2 滑らかな三次超曲面

複素射影空間 $\mathbb P^5$ の斉次三次方程式の零点集合が滑らかなら、複素次元4の三次超曲面となる。射影空間の積とは異なる成立例がある。

[整数Hodge類](../HCP11/index.md#def-hcp11-integral-class)は、整数コホモロジー類のうち複素係数への像が $(p,p)$ 型となるものである。次の定理はこの整数係数でも成立する。

<a id="ref-hcp12-cubic-fourfold"></a>

#### 三次超曲面の整数Hodge予想（引用定理）

<!-- formal-statement-start -->
> **定理（三次超曲面の整数Hodge予想）**
> 滑らかな複素射影三次超曲面 $X\subset\mathbb P^5$ と $0\le p\le4$ に対し、任意の整数Hodge類 $b\in H^{2p}(X;\mathbb Z)$ は余次元 $p$ の整数係数代数的サイクルの類である。
<!-- formal-statement-end -->

Voisinの引用定理。出典は [C. Voisin, Some aspects of the Hodge conjecture, Japanese Journal of Mathematics 2 (2007), Theorem 18](https://www.cmls.polytechnique.fr/perso/voisin/Articlesweb/takagifinal.pdf)。

ここでは定理を外部入力とする。証明には超平面切断の族と[中間Jacobian](../HCP7/index.md#def-hcp7-intermediate-jacobian)を使い、族の曲線から元の四次元多様体上の曲面を作る議論が必要になる。原典では有理係数の場合の有限多価の持ち上げと、整数係数の場合に次数の余分な倍数を除く議論が区別される。[通常関数](../HCP8/index.md#def-hcp8-normal-function)はその族の中間Jacobianの切断として現れるが、族のモジュライ空間から曲線を構成する定理は本講の前提外なので引用の範囲にとどめる。

有理版への帰結は本講の範囲で導ける。任意の有理Hodge類 $\beta$ について[有理Hodge予想と整数余核の有限性](../HCP11/index.md#prop-hcp11-rational-criterion)の分母払いを使い、正整数 $N$ と整数Hodge類 $b$ を $b_{\mathbb Q}=N\beta$ となるように選ぶ。[三次超曲面の整数Hodge予想](#ref-hcp12-cubic-fourfold)により $b=\operatorname{cl}(z)$ となる整数サイクルがある。係数変更と線形性から

$$
\operatorname{cl}_{\mathbb Q}(z/N)
=\frac{1}{N}b_{\mathbb Q}=\beta.
$$

こうして三次超曲面では原始部分も代数的になる。一般の四次元多様体を三次超曲面として表せるわけではないので、ここから全四次元へ結論を延長することはできない。

## 5. 型を固定する問題から、作用を固定する問題へ

[有理Hodge構造のTate twist](../HCP1/index.md#def-hcp1-tate-twist)では重み $2p$ の $(p,p)$ 型を重み0の $(0,0)$ 型に移した。[Tate twistによる有理Hodge類の表示](../HCP1/index.md#prop-hcp1-hom)によれば、複素数上の予想は型を保つ射

$$
\operatorname{Hom}_{\mathrm{HS}}
  (\mathbb Q(0),H^{2p}(X;\mathbb Q)(p))
$$

のすべてがサイクルから来るという問いである。$\mathrm{HS}$ は有理純Hodge構造とその型保存射の圏であり、$\mathbb Q(0)$ は $(0,0)$ 型の一次元空間である。

有限体上では複素共役や正則型の代わりに、体の自己同型がコホモロジーへ作用する。以下は比較のための定式化であり、エタールコホモロジーの構成や比較定理は扱わない。

有限体 $k=\mathbb F_q$ の代数閉包を $\bar k$、$X$ を $k$ 上の滑らかな幾何的連結射影多様体とする。

$\ell$ は $k$ の標数と異なる素数で、$\mathbb Q_\ell$ は $\ell$ 進数体である。

$X_{\bar k}$ は係数を $\bar k$ に拡大した多様体、$H^{2p}_{\mathrm{\acute et}}(X_{\bar k},\mathbb Q_\ell)$ はその [$\ell$ 進エタールコホモロジー](../../ETO/ETO8/index.md#def-eto8-adic-cohomology)である。代数閉包の $k$ 上の自己同型の群 $G_k$ がこの空間に作用する。

[幾何学的Frobenius](../../ETO/ETO7/index.md#def-eto7-field-frobenii) $F$ は、$x\mapsto x^q$ で与えられる算術的Frobeniusの逆元である。

[有限体上のTate twistの作用](../../ETO/ETO5/index.md#prop-eto5-frobenius-twist)に従い、ここでは $F$ が $\mathbb Q_\ell(1)$ に $q^{-1}$ 倍で作用する規約で統一する。

ここで余次元 $p$ は非負整数であり、$(p)$ は $\mathbb Q_\ell(1)$ の $p$ 回テンソル積とのテンソル積によるtwistを表す。$\mathbb Q_\ell(1)$ 上の作用が $q^{-1}$ 倍であるため、その $p$ 回テンソル積上では $q^{-p}$ 倍となる。twist前に $Fv=\lambda v$ なら、係数直線の基底 $e$ に対して

$$
F(v\otimes e)=Fv\otimes Fe=q^{-p}\lambda(v\otimes e).
$$

従ってtwist前の固有値 $q^p$ はtwist後に1となる。

<a id="ref-hcp12-tate"></a>

### 有限体上のTate予想の定式化

[有限体上のTate類の空間](../../ETO/ETO12/index.md#def-eto12-tate-classes)に対するTate予想のサイクル類の全射性（再掲）：$k,X,\ell$ を上の通りとし、$0\le p\le\dim X$ とすると

$$
CH^p(X)\otimes_{\mathbb Z}\mathbb Q_\ell
\longrightarrow
H^{2p}_{\mathrm{\acute et}}(X_{\bar k},\mathbb Q_\ell(p))^{G_k}
$$

が全射であるという主張である。右上の $G_k$ は全ての群元で固定される部分空間を表す。有限体の場合、連続作用での不変部分は幾何学的Frobeniusの固定部分と一致する。ここで述べるのは基礎体上のサイクルを対象とする有理係数の全射性で、整数係数版や他の同値・関連定式化まで仮定しない。$k$ 上のサイクルの類は、係数拡大しても $G_k$ の作用で固定される（[エタールサイクル類写像](../../ETO/ETO9/index.md#thm-eto9-cycle)の自然性）。逆に固定類がサイクルから来るという方向が予想である。

例えば twist前の作用の行列が $\operatorname{diag}(q^2,q,q^2)$ である模型を考える。$p=2$ のtwist後は $\operatorname{diag}(1,q^{-1},1)$ である。上付きの $t$ は転置で、$(a,b,c)^t$ は選んだ基底における座標列である。固定条件は作用後の座標列が元の座標列に一致することなので、

$$
(a,q^{-1}b,c)^t=(a,b,c)^t.
$$

従って $(q^{-1}-1)b=0$ を満たす。$q\ge2$ より $b=0$ なので不変部分は第一・第三基底の張る二次元空間となる。これは線形作用の模型であって、実際の滑らかな射影多様体の次数4のFrobenius作用を指定したものではない。また、その二基底を実現する代数的サイクルの存在証明でもない。

複素数上のHodge予想と有限体上のTate予想は、異なる実現の中で代数的サイクルの像を問う。係数体の変更には別途、還元・比較とサイクルの移送の議論が必要であり、定式化の類似だけで一方から他方を証明することはできない。参考：J. S. Milne, [The Tate conjecture over finite fields](https://www.jmilne.org/math/xnotes/TateAim.pdf), 2007年10月10日版、§1, p.2。

### モチーフとの接点

多様体そのものの写像だけでなく、積 $X\times Y$ 上の代数的サイクルを使って二つの多様体の間の情報を移す考え方が代数的対応である。モチーフは、こうした対応を射に使い、コホモロジーに現れる共通の代数幾何学的な構造を扱おうとする枠組みである。

例えば点から $X$ への余次元 $p$ の対応は、積 $\{\mathrm{pt}\}\times X$ を $X$ と同一視すると余次元 $p$ のサイクルそのものである。従ってその複素数上の実現は、[Hodge予想の同値定式化](../HCP1/index.md#prop-hcp1-equivalence)に現れた $\mathbb Q(0)$ からの型保存射になる。有限体側ではtwist後の固定ベクトルを選ぶ射に対応する。どの実現の射が代数的対応から来るのか、という共通の問いが見える。

モチーフの圏を実際に構成するには、対応の合成、同値関係、射影子による直和因子などを定める必要がある。本講ではその構成や一般の充満性を主張しない。

## 6. 演習

### Level A

<a id="ex-hcp12-a1"></a>

#### HCP12-A1 四次元の次数表

- Level: A

滑らかな連結複素射影四次元多様体で、Hard Lefschetz同型を $k=0,2,4$ に適用し、指数と到着次数を求めよ。

<!-- solution-start -->
### 詳細解答

[超平面類による有理Lefschetz同型](../HCP4/index.md#prop-hcp4-rational-lefschetz)の指数は $4-k$、到着次数は $8-k$ である。$k=0$ なら $L^4:H^0\to H^8$、$k=2$ なら $L^2:H^2\to H^6$、$k=4$ なら $L^0:H^4\to H^4$ となる。最後は恒等写像で、$L:H^2\to H^4$ の全射性は述べていない。
<!-- solution-end -->

<a id="ex-hcp12-a2"></a>

#### HCP12-A2 射影四次元空間

- Level: A

$X=\mathbb P^4$ とし、超平面類を $h$ とする。$H^4$ の基底 $h^2$ に対する $L:H^4\to H^6$ の核を求め、$7h^2/3$ をサイクルで実現せよ。

<!-- solution-start -->
### 詳細解答

[射影空間の積のChow環と比較](../../CYC/CYC12/index.md#thm-cyc12-projective-product)で一方の因子を一点とすると $H^{2*}=\mathbb Q[h]/(h^5)$ である。$L(ah^2)=ah^3$ で、$h^3$ は基底なので核は $a=0$ のみ。独立な超平面二枚の交叉は $\mathbb P^2$ であり、そのサイクル類が $h^2$ である。従って $(7/3)[\mathbb P^2]$ の類が求める元である。
<!-- solution-end -->

<a id="ex-hcp12-a3"></a>

#### HCP12-A3 固定部分とtwist

- Level: A

$\mathbb Q_\ell^3$ 上のFrobenius作用の模型を $\operatorname{diag}(q,q^2,-q^2)$（$q\ge2$）とする。$p=2$ のtwist後の固定部分を求めよ。

<!-- solution-start -->
### 詳細解答

[有限体上のTate twistの作用](../../ETO/ETO5/index.md#prop-eto5-frobenius-twist)に従い行列全体を $q^{-2}$ 倍する。すると $\operatorname{diag}(q^{-1},1,-1)$ となる。固定条件は

$$
(q^{-1}-1)a=0,\qquad 0b=0,\qquad -2c=0.
$$

$\mathbb Q_\ell$ は標数0なので $\ell=2$ であっても $-2\ne0$。従って $a=c=0$、$b$ は任意であり、固定部分は第二基底の張る一次元空間である。ここでも線形作用の模型として計算している。
<!-- solution-end -->

<a id="ex-hcp12-a4"></a>

#### HCP12-A4 既知結果の範囲

- Level: A

滑らかな複素三次超曲面で整数Hodge予想が成立するという引用定理から、有理Hodge予想がその超曲面で成立することを導け。一般の四次元多様体について同じ結論が出るか。

<!-- solution-start -->
### 詳細解答

[有理Hodge予想と整数余核の有限性](../HCP11/index.md#prop-hcp11-rational-criterion)により、有理Hodge類 $\beta$ に対し正整数 $N$ と整数Hodge類 $b$ を $b_{\mathbb Q}=N\beta$ となるように取れる。[三次超曲面の整数Hodge予想](#ref-hcp12-cubic-fourfold)により整数サイクル $z$ が $\operatorname{cl}(z)=b$ を満たす。

$$
\operatorname{cl}_{\mathbb Q}(z/N)=b_{\mathbb Q}/N=\beta.
$$

$X$ が滑らかな三次超曲面であることを定理の適用で使ったので、一般の四次元多様体についての結論は得られない。
<!-- solution-end -->

### Level B

<a id="ex-hcp12-b1"></a>

#### HCP12-B1 超平面の選択と射影

- Level: B

四次元多様体で超平面類 $h$ を正整数 $s$ 倍した類 $h'=sh$ とする。対応する積作用 $L'=sL$ による中央次数の原始射影 $\pi'$ が $\pi$ に等しいことを示せ。

<!-- solution-start -->
### 詳細解答

$L'=sL$ なので $(L')^2=s^2 L^2$ である。$s\ne0$ と [有理Lefschetz同型](../HCP4/index.md#prop-hcp4-rational-lefschetz)により逆写像は $s^{-2}(L^2)^{-1}$ となる。実際、これを $s^2L^2$ と合成すると恒等写像になる。[中央次数の原始射影](#prop-hcp12-primitive-projection)へ代入して

$$
\pi'=I-sL\,s^{-2}(L^2)^{-1}sL
=I-L(L^2)^{-1}L=\pi.
$$

比例する類についての結論であり、比例しない偏極で常に同じ射影になるという主張ではない。
<!-- solution-end -->

<a id="ex-hcp12-b2"></a>

#### HCP12-B2 射影像の生成

- Level: B

滑らかな連結複素射影四次元多様体で $P_H$ が基底 $e_1,e_2$ を持つと仮定する。二つの代数的曲面サイクルの原始射影像が $2e_1+e_2$ と $e_1+3e_2$ であるとき、$e_1,e_2$ を代数的に実現できることを示せ。

<!-- solution-start -->
### 詳細解答

射影像を $w_1,w_2$ と置く。[原始成分の生成判定](#prop-hcp12-primitive-span)によって両者は代数的サイクル類である。基底係数を列に並べると

$$
B=\begin{pmatrix}2&1\\1&3\end{pmatrix},
\qquad \det B=6-1=5.
$$

$3w_1-w_2=5e_1$、$-w_1+2w_2=5e_2$ なので

$$
e_1=(3w_1-w_2)/5,\qquad
e_2=(-w_1+2w_2)/5.
$$

有理線形結合が許されるため双方は代数的であり、$P_H$ 全体を生成する。従って余次元2の予想も成立する。
<!-- solution-end -->

<a id="ex-hcp12-b3"></a>

#### HCP12-B3 複素型と有理性

- Level: B

有理空間 $V=\mathbb Q^2$ の複素化に実数 $\sqrt2$ を使って直線 $W=\mathbb C(1,\sqrt2)$ を取る。$V\cap W$ を求めよ。この模型がHodge数だけでは有理Hodge類の次元を決められない理由を説明せよ。

<!-- solution-start -->
### 詳細解答

$(a,b)\in\mathbb Q^2$ が $W$ に属するなら $(a,b)=t(1,\sqrt2)$ となる $t\in\mathbb C$ が存在する。第一座標から $t=a$ は有理数である。もし $a\ne0$ なら $b/a=\sqrt2$ が有理数となって矛盾する。よって $a=0$、さらに $b=0$ である。

$$
\dim_{\mathbb C}W=1,\qquad
\dim_{\mathbb Q}(V\cap W)=0.
$$

これは有理構造との交わりを調べる線形代数の模型であって、実際の純Hodge構造全体を指定した例ではない。[有理Hodge類の定義](../../../幾何系/HOD/HOD1-15/index.md#def-hod1-15-hodge-class)も複素型空間と有理空間の交わりを取るので、その複素型空間の次元だけでは判定できない。
<!-- solution-end -->

<a id="ex-hcp12-b4"></a>

#### HCP12-B4 型の成立場所とサイクルの存在

- Level: B

ある滑らかな射影族の固定有理類が $(2,2)$ 型になるパラメータの集合について、Hodge locusの代数性が分かったと仮定する。その集合に属する点の上で当該類を代数的サイクルとして実現できるかを、定理の結論から判定せよ。

<!-- solution-start -->
### 詳細解答

[Hodge locusの代数性の引用定理](../HCP10/index.md#thm-hcp10-cdk)が扱うのは、固定類が型条件を満たすパラメータの場所である。その場所に属する点 $s$ では類 $\beta_s$ が有理Hodge類であることは分かる。しかし必要なのは

$$
\beta_s\in\operatorname{im}
(\operatorname{cl}_{\mathbb Q}:CH^2(X_s)_{\mathbb Q}\to H^4(X_s;\mathbb Q))
$$

という別の条件である。代数性が示された対象は底空間上の集合であって、$X_s$ 上の曲面ではない。従ってHodge locusの代数性だけからサイクルの存在は導けない。
<!-- solution-end -->

### Level C

<a id="ex-hcp12-c1"></a>

#### HCP12-C1 四次元の積と異なる偏極

- Level: C

$X=\mathbb P^2\times\mathbb P^2$、超平面の引き戻しを $u,v$ とし、$u^3=v^3=0$ とする。偏極を $h=u+2v$ とする（第二因子の二次Veronese埋込みとSegre埋込みの合成から得られる）。

1. $L:H^4\to H^6$ と $L^2:H^2\to H^6$ の行列を求めよ。基底は順に $(u^2,uv,v^2)$、$(u^2v,uv^2)$、$(u,v)$ とする。
2. $\beta=u^2+2uv+v^2$ の原始射影を計算し、核条件を直接確認せよ。
3. 原始部分全体が代数的であることと、そのことが一般の四次元の予想を証明しない理由を述べよ。

<!-- solution-start -->
### 詳細解答

1. [射影空間の積のChow環と比較](../../CYC/CYC12/index.md#thm-cyc12-projective-product)で指定の単項式は基底となり、三乗が零である。$L$ は $u+2v$ との積だから

$$
L(u^2)=2u^2v,\quad
L(uv)=u^2v+2uv^2,\quad
L(v^2)=uv^2.
$$

これらの座標列を並べて

$$
M=\begin{pmatrix}2&1&0\\0&2&1\end{pmatrix}.
$$

また $h^2=u^2+4uv+4v^2$ なので

$$
L^2u=4u^2v+4uv^2,\qquad
L^2v=u^2v+4uv^2.
$$

従って行列は

$$
B=\begin{pmatrix}4&1\\4&4\end{pmatrix},
\qquad \det B=16-4=12.
$$

2. $L\beta=(2+2)u^2v+(4+1)uv^2=4u^2v+5uv^2$。逆像を $\alpha=au+bv$ と置くと $4a+b=4$、$4a+4b=5$ である。第二式から第一式を引いて $3b=1$、従って $b=1/3$、$a=11/12$ となる。

$$
L\alpha=\frac{11}{12}u^2+
\frac{13}{6}uv+\frac23v^2.
$$

[中央次数の原始射影](#prop-hcp12-primitive-projection)に従って引き算すると

$$
\pi\beta=\frac1{12}u^2-\frac16uv+\frac13v^2
=\frac1{12}(u^2-2uv+4v^2).
$$

$M$ に係数列 $(1,-2,4)^t$ を掛けると $(2-2,-4+4)^t=(0,0)^t$。よって原始条件が直接確認できた。

3. 核の係数 $(x,y,z)$ は $2x+y=0$、$2y+z=0$ を満たす。従って $y=-2x$、$z=4x$ となり、原始部分は上の非零ベクトルの張る一次元空間である。各基底は二因子の超平面因子 $U,V$ の積のサイクル類なので、[サイクル類写像の積との両立](../../CYC/CYC10/index.md#thm-cyc10-ring-map)から

$$
\operatorname{cl}_{\mathbb Q}(U^2-2UV+4V^2)
=u^2-2uv+4v^2.
$$

[原始成分の生成判定](#prop-hcp12-primitive-span)によりこの $X$ では予想が成立する。一般の四次元多様体で四次群が因子の積の基底を持つとは限らず、原始Hodge類を生成するサイクルが存在することこそ未解決の問いである。
<!-- solution-end -->

## 7. 系列のまとめ

Hodge予想の必要条件はサイクル類が有理 $(p,p)$ 型となることだった。低次元では指数完全列・線束・Hard Lefschetzの同型をつなぐことで十分性も証明した。中間Jacobianや通常関数はサイクルの差を検出し、混合Hodge構造とHodge構造の変動は開多様体や族へ視野を広げた。整数係数では捩れによる反例があり、係数を区別する必要がある。

四次元で残る原始Hodge類の代数性は、特殊な多様体では証明できても一般には未解決である（[Clay Mathematics Instituteの公式問題ページ](https://www.claymath.org/millennium/hodge-conjecture/)、2026年12月10日確認）。型条件を固定するHodge予想、Galois作用の固定部分を扱うTate予想、代数的対応を用いるモチーフの考え方は、異なる実現で代数的サイクルがどこまで情報を尽くすかという問いでつながる。
