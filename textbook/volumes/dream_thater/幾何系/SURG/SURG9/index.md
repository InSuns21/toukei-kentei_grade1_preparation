# SURG9 群環上のL群・単連結L群の主張と具体例

## 1. 交叉を記録する係数を増やす

[整数格子の二次精密化](../SURG8/index.md#def-surg8-quadratic) では、二つの球面の交叉を整数で数えました。[群環交叉係数](../../CBO/CBO8/index.md#def-cbo8-group-ring-intersection) で学んだように、基本群が非自明な場合、交叉点へ向かう二つの道の差がループを作り、同じ符号の交叉でも異なる基本群の元を持つことがあります。符号付き個数を単に足すとこの情報が失われます。普遍被覆に持ち上げたときの被覆変換を係数に含めることで、交叉の相手を区別します。

群の単位元を $1$ とし、[整数群環](../../CBO/CBO8/index.md#def-cbo8-integral-group-ring) $\mathbb Z[\pi]$ を用います。その元は群の元を記号とする整数係数の有限和で、積は群の積を分配して計算します。二つの道を逆にするとループの元は逆元になります。ループに沿って局所的な向きを運ぶと、元の向きに戻る場合は $+1$、反転する場合は $-1$ を対応させます。この群準同型を向き指標と呼び、向き付き多様体では常に $+1$ です。

<a id="def-surg9-group-ring"></a>

<!-- formal-statement-start -->
> **定義（群環の反転）**
> 群 $\pi$ の [整数群環](../../CBO/CBO8/index.md#def-cbo8-integral-group-ring) $\mathbb Z[\pi]$ を取る。向き指標（群準同型） $w:\pi\to\{1,-1\}$ に対し反転を

$$
\overline{\sum_g a_g g}=\sum_g a_g w(g)g^{-1}
$$
> と定める。これは加法を保ち、$\overline{ab}=\bar b\bar a$、$\overline{\bar a}=a$ を満たす。
<!-- formal-statement-end -->
<!-- definition-example-start: def-surg9-group-ring -->
**定義の確認**：$\pi=C_2=\{1,t\}$、$t^2=1$、$w(t)=1$ なら $(1+t)^2=2+2t$ で、$\overline{1+t}=1+t$。反転の積の条件は各群元について $w(gh)(gh)^{-1}=w(h)h^{-1}w(g)g^{-1}$、二回反転の条件は $w(g)w(g^{-1})=1$ から成立し、有限和にも分配して成立します。$\pi=\{1\}$ なら群環は $\mathbb Z$ です。
<!-- definition-example-end -->


例えば向き付きの場合に交叉が $1$ と $-t$ の二つなら、群環の値は $1-t$ です。[増大写像](../../CBO/CBO8/index.md#prop-cbo8-augmentation) では値0になりますが、$t\ne1$ なら群環の元は零ではありません。

以下の整数格子の計算では $\pi=\{1\}$ とします。一般の群環 $R=\mathbb Z[\pi]$ については、中間次元を $k$、符号を $\varepsilon=(-1)^k$ とします。右加群ではベクトルに環の元を右から掛け、$(xr)s=x(rs)$ が成立します。その上の交叉形式は、$r,s\in R$ に対して

$$
\lambda(xr,ys)=\bar r\lambda(x,y)s,\qquad
\lambda(y,x)=\varepsilon\overline{\lambda(x,y)}
$$

を満たします。二次精密化の値は加法群の商 $R/\langle a-\varepsilon\bar a:a\in R\rangle_{\mathbb Z}$ に入ります。分母は表示した元の整数線形結合からなる加法部分群であり、$[a]$ は $a$ の類です。[整数格子の二次精密化](../SURG8/index.md#def-surg8-quadratic) を拡張して、$\mu(x)=[a]$ のとき

$$
\lambda(x,x)=a+\varepsilon\bar a,\qquad
\mu(xr)=[\bar r a r]
$$

とし、和については

$$
\mu(x+y)=\mu(x)+\mu(y)+[\lambda(x,y)]
$$

とします。対角条件では代表を $a+b-\varepsilon\bar b$ に変えても増分は $b-\varepsilon\bar b+\varepsilon\bar b-b=0$ です。スカラー倍の右辺も代表の選択に依存しません。例えば $\bar r(a-\varepsilon\bar a)r=b-\varepsilon\bar b$（$b=\bar rar$）です。整数の場合には反転が恒等で、前講の定義に戻ります。

## 2. 消してもよい二次形式

[整数格子の二次精密化](../SURG8/index.md#def-surg8-quadratic) でいう非退化性は、有限階数自由アーベル群 $K$ から整数双対への写像 $x\mapsto\lambda(x,-)$ が同型であること（単模性）です。精密化の値域は $Q_\varepsilon=\mathbb Z/(1-\varepsilon)\mathbb Z$、整数の類は $[a]$ と書きます。

手術で消去できる最小模型は、基底 $e,f$ の交叉が1で、それぞれの自己交叉と二次精密化が零となる平面です。これを符号 $\varepsilon$ の双曲平面 $H_\varepsilon$ と呼びます。順序付き基底 $(e,f)$ で行列の $(i,j)$ 成分を $\lambda(e_i,e_j)$（$e_1=e,e_2=f$）と置きます。交叉行列と精密化は
$$
\lambda_H=\begin{pmatrix}0&1\\\varepsilon&0\end{pmatrix},
\qquad \mu_H(ae+bf)=[ab].
$$
$x=ae+bf,\ y=ce+df$ とすれば、双線形性から

$$
\lambda_H(x,y)=ad+\varepsilon bc.
$$

従って $\lambda_H(y,x)=\varepsilon\lambda_H(x,y)$ です。整数双対の双対基底では $x\mapsto\lambda_H(x,-)$ の座標は $(\varepsilon b,a)^{\mathsf T}$ です。この写像は $(u,v)^{\mathsf T}\mapsto(v,\varepsilon u)^{\mathsf T}$ で逆に戻せます。行列式 $-\varepsilon=\pm1$ はこの整数上の可逆性を表します。

精密化の和、対角、整数倍の条件はそれぞれ

$$
\mu_H(x+y)-\mu_H(x)-\mu_H(y)=[ad+bc],
$$

$$
\lambda_H(x,x)=(1+\varepsilon)ab,\qquad
\mu_H(tx)=[t^2ab]=t^2\mu_H(x)
$$

から確認できます（$t\in\mathbb Z$）。$\varepsilon=-1$ では差の $bc$ と $-bc$ は2を法として一致します。

一般に、交叉と二次情報がともに消える半階数の部分群を探します。部分群 $U$ の直交補を $U^\perp=\{x\in K:\lambda(u,x)=0\ \forall u\in U\}$ と書きます。直和因子とは、別の部分群 $V$ が存在して $K=U\oplus V$ となること、$\mu|_U=0$ とは $U$ 上の全ての元で精密化が零になることです。

<a id="def-surg9-lagrangian"></a>

<!-- formal-statement-start -->
> **定義（ラグランジュ部分群）**
> $(K,\lambda,\mu)$ を整数上の非退化な $\varepsilon$ 二次形式とする。部分群 $U$ がラグランジュ部分群であるとは、$U$ が直和因子であり、$U^\perp=U$ かつ $\mu|_U=0$ であることをいう。
<!-- formal-statement-end -->
<!-- definition-example-start: def-surg9-lagrangian -->
**定義の確認**：$H_\varepsilon$ の $U=\mathbb Ze$ では $\lambda(e,ae+bf)=b$ なので $U^\perp=U$。$\mu(ae)=0$ で、$\mathbb Zf$ が補部分群となります。
<!-- definition-example-end -->


ラグランジュ部分群がある形式を metabolic（代謝的）と呼ぶことがあります。整数上ではこれを双曲平面の直和に分解できます。これが「消せる半分」の存在を基底による計算に直す鍵です。

<a id="thm-surg9-split"></a>

<!-- formal-statement-start -->
> **定理（ラグランジュ部分群からの双曲分解）**
> 整数上の有限階数自由な非退化 $\varepsilon$ 二次形式 $(K,\lambda,\mu)$ がラグランジュ部分群 $U$ を持つなら、$K$ は $H_\varepsilon$ の直交和に二次形式として同型である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

[ラグランジュ部分群](#def-surg9-lagrangian) $U$ の基底 $e_1,\ldots,e_m$ を選びます。$U^*=\operatorname{Hom}(U,\mathbb Z)$ を整数双対とします。

直和因子なので $K=U\oplus V$ と書き、$U$ の任意の整数汎関数を $V$ 上で零とすれば $K$ へ延長できます。$\lambda$ の単模性から次の写像は全射です。

$$
K\longrightarrow U^*,\qquad x\longmapsto\lambda(-,x)|_U.
$$

核は $U^\perp=U$ です。各双対基底を持ち上げて $f_j$ を選ぶと

$$
\lambda(e_i,f_j)=\delta_{ij}.
$$

従って任意の $x$ について

$$
\lambda\left(e_j,x-\sum_i\lambda(e_i,x)f_i\right)=0.
$$

この差は核である $U$ に入ります。これで全体が基底候補により生成されることが分かります。一次関係式を各 $e_i$ と交叉させると $f_i$ の係数が全て零となり、残りも $U$ の基底の独立性から零です。従って $e_i,f_i$ は整数基底です。

$A_{ij}=\lambda(f_i,f_j)$ とし、整数行列 $C=(C_{ij})$ を使って $f'_j=f_j+\sum_{i=1}^m e_i C_{ij}$ と変えます（添字 $i,j$ は $1,\ldots,m$）。逆変換は $f_j=f'_j-\sum_i e_i C_{ij}$ なので整数基底を保ちます。$\lambda(e_i,e_j)=0$、$\lambda(f_i,e_j)=\varepsilon\delta_{ij}$ を用いて展開すると
$$
\lambda(f'_i,f'_j)
=A_{ij}+\sum_{\ell=1}^m\varepsilon\delta_{i\ell}C_{\ell j}
+\sum_{\ell=1}^m C_{\ell i}\delta_{\ell j}
=A_{ij}+\varepsilon C_{ij}+C_{ji}.
$$
$\varepsilon=1$ なら $A$ は対称で対角は偶数です（[偶数中間次元の二次精密化の判定](../SURG8/index.md#thm-surg8-even)）。$C_{ii}=-A_{ii}/2$、$i<j$ に対し $C_{ij}=-A_{ij}, C_{ji}=0$ と取れば全成分が零になります。従って $\mu(f'_j)=0$ も対角条件から従います。

$\varepsilon=-1$ なら $A$ は交代行列です。$i<j$ で $C_{ij}=A_{ij},C_{ji}=0$ とし、対角を後で選びます。これで非対角成分が零、対角は常に零です。

ラグランジュ部分群上で精密化が零であることから、

$$
\mu(f'_j)=\mu(f_j)+[\lambda(f_j,\sum_i e_i C_{ij})]
=\mu(f_j)-[C_{jj}].
$$

従って $C_{jj}$ を $\mu(f_j)$ の整数代表に取れば精密化も零です。$e_i$ の精密化はもともと零であり、$\lambda(e_i,f'_j)=\delta_{ij}$ は保存されます。

これで $e_i,f'_i$ が張る各平面は互いに直交します。精密化の和と整数倍の条件を用いれば各平面で $\mu(ae_i+bf'_i)=[ab]$ となります。従って全体は双曲平面の直交和です。
<!-- proof-end -->


## 3. 安定同値とL群

双曲平面の個数だけが違う形式を別の障害と数える必要はありません。二つの形式に必要な数の双曲平面を加えた結果が同型になることを安定同値と呼びます。形式の同型は整数格子の同型で、交叉形式と精密化の双方を保つものです。

<a id="def-surg9-lgroup"></a>

<!-- formal-statement-start -->
> **定義（偶数次元の二次L群）**
> 整数上の有限階数自由な非退化 $\varepsilon=(-1)^k$ 二次形式 $F,G$ に対して、ある $r,s\ge0$ により $F\oplus H_\varepsilon^r\cong G\oplus H_\varepsilon^s$ となるとき同値とする。これらの安定同値類を直交和で加える群を $L_{2k}(\mathbb Z)$ と呼ぶ。零元は零階数形式の類である。
<!-- formal-statement-end -->
<!-- definition-example-start: def-surg9-lgroup -->
**定義の確認**：$H_\varepsilon$ と零階数形式にはそれぞれ0個、1個の双曲平面を加えると同型です。従って $H_\varepsilon$ は零類です。一方、$\varepsilon=-1$ の平面で $\mu(e)=\mu(f)=1$ とすると [Arf不変量の基底独立性](../SURG8/index.md#thm-surg8-arf) と加法性により、双曲平面をいくつ加えても Arf 1 であり零類になりません。
<!-- definition-example-end -->


群であることも確認します。同値関係の推移性は $F\oplus H^r\cong G\oplus H^s$ と $G\oplus H^t\cong J\oplus H^u$ の双方に不足する平面を加えて $F\oplus H^{r+t}\cong J\oplus H^{s+u}$ とすれば従います。反射・対称性は同型の恒等・逆写像から従います。直交和は同値を保ち、結合・交換は成分の並べ替えで同型となります。

逆元は $-F=(K,-\lambda,-\mu)$ です。$F\oplus(-F)$ の対角 $U=\{(x,x):x\in K\}$ は $(a,b)=(b,b)+(a-b,0)$ という一意な分解により直和因子であり、精密化は $\mu(x)-\mu(x)=0$ です。$(a,b)$ が直交する条件は $\lambda(a-b,x)=0$（全ての $x$）と同値で、単模性から $a=b$ です。従って [ラグランジュ部分群からの双曲分解](#thm-surg9-split) で双曲平面の直交和、すなわち零類になります。

一般の群環 $R=\mathbb Z[\pi]$ でも、双対への同型を持つ二次形式を安定化して偶数次元L群を構成します。自由加群か射影加群か、基底変更に単純性条件を課すかで異なる版があり、Wall の $L^s$ は単純ホモトピー同値を目標とします（単純性とは [Whitehead torsion](../../CBO/CBO9/index.md#def-cbo9-torsion) が零という条件です）。$L^h$ はホモトピー同値を目標とする版です。整数係数の単連結の場合、自由・射影の区別がなく、[Whitehead群](../../CBO/CBO9/index.md#def-cbo9-whitehead-group) が零なのでこれらの区別が消えます。

奇数次元には一つの中間交叉形式がないため、形式だけでは群を定義できません。代わりに非退化二次形式に二つのラグランジュを指定した二次 formation を用い、その安定コボルディズム類で $L_{2k+1}$ を定義します。これは中間次元付近の二通りの充填を比較する代数的対象です。一般群環での安定化・コボルディズム関係の完全な定義と分類は Ranicki 第11・12章に委ねます。以下の周期表は整数係数の二次L群に限ったものです。

## 4. 単連結の場合の周期表

対称な非退化実双線形形式の正の平方項の個数を $p$、負の平方項の個数を $q$ とすると、符号数は $p-q$ です。整数形式を実数へ拡張してこの数を計算します。双曲平面の符号数は0です。一方、交代形式の二次精密化には前講の [Arf不変量](../SURG8/index.md#def-surg8-arf) がありました。これらが単連結L群の座標になります。

<a id="thm-surg9-period"></a>

<!-- formal-statement-start -->
> **定理（単連結L群の計算）**
> 整数環に恒等反転を入れた二次L群は4周期であり、$j\ge0$ に対し

$$
L_{4j}(\mathbb Z)\cong\mathbb Z,\quad L_{4j+1}(\mathbb Z)=0,
$$

$$
L_{4j+2}(\mathbb Z)\cong\mathbb Z/2,\quad L_{4j+3}(\mathbb Z)=0.
$$
> 偶数次元の同型はそれぞれ偶単模対称形式の符号数を8で割った値、および二次精密化の Arf不変量で与えられる。
<!-- formal-statement-end -->


**文献から用いる部分**：Ranicki, *Algebraic and Geometric Surgery*, Example 1.17 および第11・12章の[単連結L群の計算](#thm-surg9-period)を使います。偶単模整数対称形式の符号数の8による可除性、符号数による安定分類、奇数次元 formation の零群の証明はここでは引用します。以下では Arf による分類の代数的核心と、符号数の具体計算を確かめます。

奇数中間次元では、まず精密化を忘れた整数単模交代形式について双曲基底を構成します。階数が正なら整数基底の一員 $e$ を選びます。$e$ は整数で2以上の倍数に書けない原始元です。単模性による同型で $\lambda(e,-)$ も整数双対の原始元となります。その基底成分の最大公約数は1なので、Bézoutの等式により値1を持つ $f$ を取れます。任意の $v$ に対し

$$
v_0=v-\lambda(v,f)e-\lambda(e,v)f
$$

と置くと $\lambda(e,v_0)=\lambda(e,v)-\lambda(e,v)=0$、$\lambda(v_0,f)=\lambda(v,f)-\lambda(v,f)=0$ です。$e,f$ の張る平面と直交補との共通元は、$e,f$ との交叉を取ると両係数が零と分かります。従って整数上の直交直和です。平面の行列式は1で、全体の行列式は $\pm1$ なので補空間も整数単模交代形式です。階数を2ずつ減らして基底を得ます。

各平面の精密化は [奇数中間次元の二次精密化の座標表示](../SURG8/index.md#thm-surg8-odd) により基底値で決まります。基底値 $(1,0)$ は $e'=e+f,f'=f$ に、$(0,1)$ は $e'=e,f'=f+e$ に変えると双方零になり、交叉値は1のままです。$(0,0)$ は双曲平面です。

$(1,1)$ の平面が二つある場合には $u=e_1+e_2,v=f_1-f_2$ を取ります。交叉値は $1-1=0$、精密化はそれぞれ $1+1=0$。

$x=a_1e_1+a_2e_2+b_1f_1+b_2f_2$ と置くと $\lambda(u,x)=b_1+b_2$、$\lambda(v,x)=-a_1+a_2$ です。直交元の座標は $a_1=a_2,b_1=-b_2$ を満たすので $\mathbb Zu+\mathbb Zv$ は自分自身に直交し、$e_2,f_2$ を加えると基底になります。[ラグランジュ部分群からの双曲分解](#thm-surg9-split) によりこの二平面は双曲平面の直交和です。

従って残るのは $(1,1)$ の平面が0個または1個の場合だけです。[Arf不変量の基底独立性](../SURG8/index.md#thm-surg8-arf) によりこの二つは安定同値でなく、$\mathbb Z/2$ が得られます。

## 5. 符号数8をもつ格子を作る

$E_8$ 格子の交叉行列は、中心から長さ1、2、4の三本の鎖を伸ばした8頂点のグラフで、対角を2、辺で結ばれた成分を $-1$、その他を0としたものです。各鎖の長さ $\ell$ の行列 $T_\ell$ は三重対角です。行列式を $D_\ell$ とすると端で余因子展開して
$$
D_0=1,\quad D_1=2,\quad D_\ell=2D_{\ell-1}-D_{\ell-2}.
$$
帰納的に $D_\ell=\ell+1$。各先頭主小行列式も正なので各鎖は正定値です。中心に隣接する成分の逆行列の対角を求めるため、$T_\ell y=e_1$ を解きます。候補は
$$
y_i=\frac{\ell+1-i}{\ell+1}\quad(1\le i\le\ell).
$$
$\ell\ge2$ なら第一行は $2y_1-y_2=1$、内部は $2y_i-y_{i-1}-y_{i+1}=0$、末行は $2y_\ell-y_{\ell-1}=0$ です。$\ell=1$ でも $2y_1=1$ です。可逆性からこの解が一意で、$y_1=\ell/(\ell+1)$ が求める値です。

中心座標を $z$、鎖の座標を $x$ とすると、鎖と中心の交叉項を含む式を平方完成できます。
$$
x^TT_\ell x-2zx_1
=(x-zy)^TT_\ell(x-zy)-z^2y_1.
$$
ここで $T_\ell y=e_1$ と $y^TT_\ell y=y_1$ を使いました。従って中心の残る係数は
$$
2-\frac12-\frac23-\frac45=\frac1{30}>0.
$$
平方完成に対応する実座標変換 $(z,x)\mapsto(z,x-zy)$ を三本の鎖それぞれに行うと、逆変換は $(z,u)\mapsto(z,u+zy)$ です。変換行列は対角が全て1の三角行列なので行列式は1であり、交叉行列の行列式はこの変換で変わりません。変換後の行列は中心の係数 $1/30$ と三つの鎖の行列のブロック対角です。従って元の行列式は

$$
\det G=\frac1{30}D_1D_2D_4=\frac{2\cdot3\cdot5}{30}=1.
$$

全ブロックが正定値なので全体は正定値です。ここで $G$ は $E_8$ の交叉行列です。各対角は2、非対角項は二倍で現れるので偶格子です。[偶数中間次元の二次精密化の判定](../SURG8/index.md#thm-surg8-even) により精密化が存在し、単模なので二次L群の元を与えます。正指数8、負指数0なので符号数は8、[単連結L群の計算](#thm-surg9-period) による整数座標は1です。

この格子を幾何的手術核として実現できるかは別の問いです。L群の元を計算することと、特定の滑らかな多様体上で実現することは区別します。

## 6. 演習

<a id="ex-surg9-a01"></a>

### SURG9-A01 群環の積

- Level: A

$\pi=C_2=\{1,t\}$、$t^2=1$ とする。$(2+t)(1-t)$ を求め、向き指標が $w(t)=1$ の場合と $w(t)=-1$ の場合の反転をそれぞれ求めてください。

<!-- solution-start -->
**詳細解答**

分配すると $2-2t+t-t^2=1-t$ です。[群環の反転](#def-surg9-group-ring) により、$t^{-1}=t$ なので $\overline{1-t}=1-w(t)t$ です。従って $w(t)=1$ なら $1-t$、$w(t)=-1$ なら $1+t$ です。どちらも $w(t)^2=1$ のため群準同型として許されます。
<!-- solution-end -->

<a id="ex-surg9-a02"></a>

### SURG9-A02 対称な双曲平面

- Level: A

$H$ の交叉行列 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ の符号数と二次精密化を求めてください。

<!-- solution-start -->
**詳細解答**

交叉行列を $G$ と書くと $G(1,1)^{\mathsf T}=(1,1)^{\mathsf T}$、$G(1,-1)^{\mathsf T}=-(1,-1)^{\mathsf T}$ です。二つの固有ベクトルは独立なので固有値は $1,-1$、正負の指数は各1、符号数は $1-1=0$ です。 [偶数中間次元の二次精密化の判定](../SURG8/index.md#thm-surg8-even) から $\mu(a,b)=(2ab)/2=ab$。従って双曲平面の類は零です。
<!-- solution-end -->

<a id="ex-surg9-a03"></a>

### SURG9-A03 交代形式とArf

- Level: A

標準交代形式の基底 $e,f$ で $\mu(e)=\mu(f)=1$ とする。$L_6(\mathbb Z)$ の類を求めてください。

<!-- solution-start -->
**詳細解答**

$6=4+2$ なので [単連結L群の計算](#thm-surg9-period) の Arf を使います。[Arf不変量](../SURG8/index.md#def-surg8-arf) は $1\cdot1=1$。従って非零類です。
<!-- solution-end -->

<a id="ex-surg9-a04"></a>

### SURG9-A04 周期表

- Level: A

$L_7(\mathbb Z),L_8(\mathbb Z),L_{10}(\mathbb Z),L_{11}(\mathbb Z)$ を求めてください。

<!-- solution-start -->
**詳細解答**

[単連結L群の計算](#thm-surg9-period) で剰余は順に $3,0,2,3$。従って $0,\mathbb Z,\mathbb Z/2,0$ です。
<!-- solution-end -->

<a id="ex-surg9-b01"></a>

### SURG9-B01 半階数部分群

- Level: B

対称双曲平面2個の直和で $U=\mathbb Ze_1\oplus\mathbb Ze_2$ がラグランジュ部分群であることを示してください。

<!-- solution-start -->
**詳細解答**

任意の $u=a_1e_1+a_2e_2$ について $\mu(u)=0$。$v=\sum(a_ie_i+b_if_i)$ に対し $\lambda(e_i,v)=b_i$ なので $U^\perp=U$。$f_1,f_2$ が補基底を与えるため直和因子です。[ラグランジュ部分群](#def-surg9-lagrangian) の全条件を満たします。
<!-- solution-end -->

<a id="ex-surg9-b02"></a>

### SURG9-B02 二つの非零類の和

- Level: B

Arf 1 の平面を二つ直交和にしたとき、$u=e_1+e_2,\ v=f_1+f_2$ が張る部分群の二次情報を調べてください。整数交代形式で $\lambda(e_i,f_i)=1$ とし、ラグランジュ部分群を得るにはどう直せばよいですか。

<!-- solution-start -->
**詳細解答**

$\mu(u)=1+1=0$、$\mu(v)=1+1=0$ ですが整数交叉数は $\lambda(u,v)=2$ で零ではありません。$v'=f_1-f_2$ とすれば

$$
\lambda(u,v')=1-1=0,\qquad \mu(v')=1+1=0.
$$

$u,e_2,v',f_2$ は整数基底です。実際、逆に $e_1=u-e_2,f_1=v'+f_2$ と書けます。

任意の元を

$$
x=a_1e_1+a_2e_2+b_1f_1+b_2f_2
$$

とすると、$u,v'$ に直交する条件は $b_1+b_2=0,\ a_1-a_2=0$ です。従って $x=a_1u+b_1v'$ となります。精密化は $U=\mathbb Zu+\mathbb Zv'$ 上零であり、[ラグランジュ部分群](#def-surg9-lagrangian) の条件を満たします。
<!-- solution-end -->

<a id="ex-surg9-b03"></a>

### SURG9-B03 符号数の正規化

- Level: B

8次元の二次核の実対称形式の正・負の指数が $12,4$ と分かったとする。$L_8(\mathbb Z)$ の整数座標を求めてください。双曲平面を2個加えるとどうなりますか。

<!-- solution-start -->
**詳細解答**

符号数は $12-4=8$。[単連結L群の計算](#thm-surg9-period) により座標は $8/8=1$。双曲平面2個は指数を両方2増やすので $(14,6)$ となり、$(14-6)/8=1$。階数は変わっても類は同じです。
<!-- solution-end -->

<a id="ex-surg9-c01"></a>

### SURG9-C01 E8格子と逆元

- Level: C

本文の $E_8$ と符号反転 $-E_8$ の直和を考えます。整数座標と零類になる理由を、単なる符号数計算に加えてラグランジュ部分群によって確認してください。

<!-- solution-start -->
**詳細解答**

[単連結L群の計算](#thm-surg9-period) により座標は $8/8+(-8)/8=0$。$K=E_8$ の対角部分群 $U=\{(x,x):x\in K\}$ では精密化は $\mu(x)-\mu(x)=0$。$(a,b)$ が対角全体に直交する条件は $\lambda(a-b,x)=0$ が全ての $x$ で成立することです。単模性から $a=b$、従って $U^\perp=U$。任意の $(a,b)=(b,b)+(a-b,0)$ と一意に書けるので直和因子です。[ラグランジュ部分群からの双曲分解](#thm-surg9-split) によって直和は双曲平面の直交和になります。
<!-- solution-end -->

## 7. まとめ

群環は基本群の交叉情報を保持します。単連結な偶数次元では二次形式の安定同値が障害を記録し、符号数を8で割った値と Arf によって計算できます。奇数次元では異なる代数的構成を使います。次講はこの類が零であることと、実際に法手術を行って同値を得られることを結び付けます。

## 参考文献

- A. Ranicki, *Algebraic and Geometric Surgery*, Oxford University Press, 2002, Example 1.17, Chapters 11–12. [出版社](https://academic.oup.com/book/9774)
- A. Ranicki, [An introduction to algebraic surgery](https://www.maths.ed.ac.uk/~v1ranick/papers/ranicki.pdf), §§3–8.
- C. T. C. Wall, *Surgery on Compact Manifolds*, 2nd ed., AMS, 1999.
