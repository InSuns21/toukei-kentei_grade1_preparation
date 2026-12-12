# CBO11 ホモトピー球面から二円板の貼り合わせへ（n>=6）

## 1. 球面を認識するために二つの円板を取り除く

[CBO7 の Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) では、単連結なコボルディズムの両端が全体とホモトピー同値なら、次元6以上で滑らかな積が得られました。しかし閉多様体には入口も出口もありません。そこで内部の二つの点の周りから小円板を取り除き、入口と出口を作ります。

本講では $D^n=\{x\in\mathbb R^n:\|x\|\le1\}$、$S^{n-1}=\partial D^n$ とし、ホモロジー係数は全て整数とします。閉多様体とはコンパクトで境界がない多様体です。[滑らかな多様体](../../GEO/GEO1/index.md#def-geo1-smooth-structure) の座標変換は滑らかであり、[微分同相](../../GEO/GEO1/index.md#def-geo1-diffeomorphism) は写像も逆写像も滑らかな全単射です。以下、添字の $-$ と $+$ は二つの穴を区別するラベルです。

球面と連続変形の意味で同じ型を持っていても、最初から微分同相であるとは限りません。そこで [ホモトピー同値](../../ATOP/ATOP2/index.md#def-atop2-homotopy-equivalence) の条件だけを出発点にします。

<a id="def-cbo11-homotopy-sphere"></a>

<!-- formal-statement-start -->
> **定義（滑らかなホモトピー球面）**
> 閉連結滑らかな $n$ 次元多様体 $\Sigma$ が標準球面 $S^n$ とホモトピー同値であるとき、$\Sigma$ を滑らかなホモトピー球面という。
<!-- formal-statement-end -->

<!-- definition-example-start: def-cbo11-homotopy-sphere -->
**定義の確認**

標準球面は $\mathbb R^{n+1}$ の単位球面です。[球面の滑らかな多様体構造](../../GEO/GEO1/index.md#prop-geo1-sphere-smooth) により滑らかな $n$ 次元多様体であり、閉有界なのでコンパクト、境界はありません。$n\ge1$ なら道連結です。[ホモトピー同値の定義](../../ATOP/ATOP2/index.md#def-atop2-homotopy-equivalence) の二つの写像を $f=g=\operatorname{id}_{S^n}$ と取ります。

$$
g\circ f=f\circ g=\operatorname{id}_{S^n}.
$$

従って両合成は定数時間のホモトピーで恒等写像につながり、ホモトピー同値の条件も満たします。従って標準球面は滑らかなホモトピー球面の一例です。
<!-- definition-example-end -->

[単連結](../../ATOP/ATOP4/index.md#def-atop4-simply-connected) とは道連結で基本群が自明であることです。$n\ge2$ なら $S^n$ は単連結です。北極を除いた開集合と南極を除いた開集合はそれぞれ立体射影で $\mathbb R^n$ と同相で、重なりは $S^{n-1}\times\mathbb R$ と同相（緯度は開区間に値を取り、その区間を実数直線へ同相で移す）なので道連結です。

[van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) により、全体の基本群は二つの自明群から生成されるため自明です。

[ホモトピー同値から弱ホモトピー同値](../../HTOP/HTOP5/index.md#prop-htop5-homotopy-implies-weak) により基本群の同型が得られるので $\Sigma$ も単連結です。

また [胞体ホモロジー定理](../../ATOP/ATOP22/index.md#thm-atop22-cellular-comparison) で $S^n$ の一点と $n$ 胞体の構成を使うと、$n\ge2$ では境界写像の始域または終域が零です。

[ホモトピー同値と特異ホモロジー群](../../ATOP/ATOP17/index.md#cor-atop17-equivalence) を $\Sigma$ と球面に適用して

$$
H_q(\Sigma)=
\begin{cases}
\mathbb Z & q=0,n,\\
0 & \text{その他}
\end{cases}
$$

を得ます。特に最高次が整数群なので、[基本類の存在一意性](../../ATOP/ATOP34/index.md#thm-atop34-fundamental-class) の非向き付け可能な場合の結論と矛盾し、$\Sigma$ は向き付け可能です。以下で向きを一つ固定します。

この段階で分かるのはホモトピー型とホモロジーです。円板を除いても欲しい情報が残るかを次に検証します。

## 2. 二円板の除去と基本群

$\Sigma$ の相異なる二点 $p_-,p_+$ を選び、それぞれの座標近傍の中に閉単位円板の像 $D_-,D_+$ を取ります。座標を拡大縮小すれば、半径 $2$ の開球の像 $V_-,V_+$ まで互いに素に取れます。$S_\pm=\partial D_\pm$ と書き、

$$
W=\Sigma\setminus(\operatorname{int}D_-\cup\operatorname{int}D_+)
$$

と置きます。

座標球の中心を原点として、点を $ru$（$r=\|x\|>0$、$u=x/\|x\|$）と表します。境界付近では $r\ge1$ なので、球面上の局所座標と非負の法線座標 $r-1$ が [境界付き多様体](../../GEO/GEO8/index.md#def-geo8-manifold-with-boundary) の半空間座標を与えます。従って $W$ は滑らかな境界付き $n$ 次元多様体です。

境界は $S_-\sqcup S_+$ であり、閉部分集合なのでコンパクトです。$W$ の向きは $\Sigma$ から制限し、[境界の向き](../../GEO/GEO8/index.md#def-geo8-boundary-orientation) に従い、入口には誘導境界向きの反対、出口には誘導境界向きを指定します。

標準球面の場合、二つの極を中心に球冠を取り除くと緯度がある閉区間に限られ、経度に相当する $S^{n-1}$ の座標はそのまま残ります。一般の $\Sigma$ に対してもこのような積を得たいのですが、先に基本群を計算する必要があります。

<a id="lem-cbo11-punctures-pi1"></a>

<!-- formal-statement-start -->
> **補題（二円板除去後の基本群）**
> $n\ge3$ とし、閉連結滑らかな $n$ 次元多様体 $X$ の互いに素な拡大座標球内に閉円板 $D_-,D_+$ を取る。
> その内部を除いた部分多様体 $W$ は道連結であり、包含 $W\hookrightarrow X$ は基本群の同型を誘導する。
<!-- formal-statement-end -->

見取り図：中心だけを除いた開集合から、残した円板境界へ半径方向に変形します。その後、二つの中心を開球で埋め戻しても、重なりが単連結なので基本群が変わらないことを示します。

<!-- proof-start -->
### 証明

$W$ は局所道連結なコンパクト多様体なので道連結成分は開集合であり、それらは有限個で全体を覆います。各 $S_\pm$ は道連結なのでただ一つの成分に含まれます。各成分に、それが境界を含む円板を貼り戻します。こうして得た集合は互いに素で、有限個の閉集合として $X$ を覆います（成分は $W$ で閉じ、円板も閉じています）。

一つを除いた残りの和も閉じているので、それぞれ開集合でもあります。$X$ は連結だから成分は一つです。

$U=X\setminus\{p_-,p_+\}$ とします。円板内で $x=ru$（$0<r\le1$、$u\in S^{n-1}$）と書き、$0\le s\le1$ に対して

$$
H_s(ru)=((1-s)r+s)u
$$

とします。二円板の外では恒等写像とします。$r=1$ で常に $H_s(u)=u$ なので貼り合わせは連続であり、中心は除かれているため新しい半径は正です。

$H_0$ は恒等、$H_1(U)=W$、全時刻で $W$ を固定します。従って強変形レトラクトです。[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) により、包含の誘導写像

$$
\pi_1(W)\longrightarrow\pi_1(U)
$$

は同型です。$U$ の各点はこの変形の軌跡で $W$ と結ばれるため、$U$ は道連結です。

まず開被覆 $U\cup V_-$ を考えます。$V_-$ は開球で可縮、交わり $U\cap V_-$ は中心を除いた開球で $S^{n-1}$ に強変形レトラクトします（同じ式で半径を1に移します）。$n-1\ge2$ なので第1節の球面の計算から交わりも単連結です。

交わりに基点を取った [van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) では $\pi_1(V_-)=1$、$\pi_1(U\cap V_-)=1$ だから、

$$
\pi_1(U\cup V_-)\cong \pi_1(U)*1\cong\pi_1(U)
$$

となり、この表示の左から右への同型の逆、すなわち基本群を $U$ から $U\cup V_-$ へ送る同型は包含から誘導されます。

次に $U'=U\cup V_-$ と $V_+$ の開被覆を使います。$V_-\cap V_+=\varnothing$ なので $U'\cap V_+=U\cap V_+$ は再び単連結な穴あき開球です。

同じ定理を適用して $\pi_1(U')\to\pi_1(X)$ が同型です。基点を移す必要があるときは [基本群の基点変更](../../ATOP/ATOP4/index.md#thm-atop4-basepoint-change) の道を $U$ 内に取り、包含が同じ道を送ることから同型性は保たれます。

従って $W\hookrightarrow U\hookrightarrow U'\hookrightarrow X$ の合成が基本群の同型を誘導します。
<!-- proof-end -->

$\Sigma$ に適用すれば $\pi_1(W)=1$ となります。ただしこれはホモトピー同値の証明の一部に過ぎません。次は高次の情報をホモロジーで調べます。

## 3. 切除で二つの穴を数える

二円板の境界が $W$ の中でどのように関係するかが重要です。群が整数群になるだけでなく、各境界球面の生成元がその整数群の生成元に送られることを確かめます。

<a id="prop-cbo11-punctures-homology"></a>

<!-- formal-statement-start -->
> **命題（二円板除去後のホモロジーと境界包含）**
> $n\ge3$、$\Sigma$ を滑らかな $n$ 次元ホモトピー球面とする。互いに素な拡大座標球内に閉円板 $D_\pm$ を取り、それぞれの境界を $S_\pm$、両円板の内部を除いた部分多様体を $W$ とする。
> $W$ の整数ホモロジーは
>
$$
H_q(W)=
\begin{cases}
\mathbb Z & q=0,n-1,\\
0 & \text{その他}
\end{cases}
$$
>
> である。さらに両方の境界包含 $i_\pm:S_\pm\hookrightarrow W$ は全非負次数で整数ホモロジーの同型を誘導する。
<!-- formal-statement-end -->

見取り図：$\Sigma$ に戻すために埋める二つの穴を相対ホモロジーで記録します。閉多様体の基本類は両方の穴に一回ずつ現れるため、二つの生成元の和が零という関係が生まれます。ここで [相対ホモロジー](../../ATOP/ATOP18/index.md#def-atop18-relative-homology) $H_q(X,A)$ は $A$ 内の鎖を零とみなした鎖複体のホモロジーで、$q$ は鎖の次数です。これが、どちらの境界も生成元になる理由です。

<!-- proof-start -->
### 証明

**(1) 相対群。** $V_\pm$ を第2節の拡大座標球とし、$Z=\Sigma\setminus(V_-\cup V_+)$ と置きます。

$Z$ は閉集合で、各 $D_\pm$ は対応する $V_\pm$ の内部にあるので $Z\subset\operatorname{int}_\Sigma W$ です。

[切除定理](../../ATOP/ATOP19/index.md#thm-atop19-excision) に $(X,A,Z)=(\Sigma,W,Z)$ を代入すると

$$
H_q(V_-\sqcup V_+, (V_-\sqcup V_+)\cap W)
\ \cong\ H_q(\Sigma,W)
$$

です。各特異単体の始域は連結だから、その像は二つの開球のいずれか一方に含まれます。従って相対鎖群は二つの開球対の直和となり、境界も成分ごとに作用します。

座標半径 $r<2$ を $r_s=(1-s)r+s\min(r,1)$ に変える変形は、$r\le1$ を固定し、$r\ge1$ なら最後まで $r_s\ge1$ です。

原点の近くは恒等なので連続です。従って対 $(V_\pm,V_\pm\cap W)$ は $(D_\pm,S_\pm)$ へ強変形レトラクトします。

相対群で同型になる理由も確認します。[ホモトピー不変性のプリズム恒等式](../../ATOP/ATOP17/index.md#thm-atop17-prism-identity) では、ホモトピーが誘導する鎖ホモトピーを $P$ とすると

$$
g_\#-f_\#=\partial P+P\partial
$$

となります。ここで $f,g$ は変形の両端の写像、$\#$ は鎖上の誘導写像、$\partial$ は鎖の境界です。変形が対の第二成分をその中に保つので、その成分に入る特異単体のプリズムも同じ成分に入ります。従って $P$ は相対鎖の商へ降り、同じ恒等式が成立します。包含と収縮の合成は対の恒等写像とホモトピックなので、相対ホモロジー上の誘導写像も互いに逆です。

従って包含から得る次の写像は全次数で同型です。

$$
H_q(D_-,S_-)\oplus H_q(D_+,S_+)
\xrightarrow{\ \cong\ }H_q(\Sigma,W).
$$

[円板と境界の相対群](../../ATOP/ATOP22/index.md#lem-atop22-disk-relative) により各成分は $q=n$ で整数群、それ以外で零です。従って $H_n(\Sigma,W)\cong\mathbb Z^2$、他は零です。

**(2) 基本類の像。** 選んだ向きに対応する $H_n(\Sigma)$ の生成元、すなわち基本類 $[\Sigma]$ を固定します。絶対鎖を相対鎖へ送る商写像が誘導する準同型を $j_*:H_n(\Sigma)\to H_n(\Sigma,W)$ と書きます。[基本類の存在一意性](../../ATOP/ATOP34/index.md#thm-atop34-fundamental-class) より、任意の点 $p_\pm$ への制限

$$
H_n(\Sigma)\longrightarrow H_n(\Sigma,\Sigma\setminus\{p_\pm\})
$$

は同型です。$W\subset\Sigma\setminus\{p_\pm\}$ なのでこの写像は $H_n(\Sigma,W)$ を経由します。

例えば $p_-$ への制限では、$D_+$ は全体が $\Sigma\setminus\{p_-\}$ 内にあるので、その相対鎖の像は零です。一方 $D_-$ 側の写像

$$
H_n(D_-,S_-)\longrightarrow H_n(\Sigma,\Sigma\setminus\{p_-\})
$$

は同型です。

実際、$D_-\setminus\{p_-\}$ は $S_-$ へ第2節の半径変形で収縮するため、対の長完全列で $H_n(D_-,S_-)\to H_n(D_-,D_-\setminus\{p_-\})$ は同型になります（$D_-$ の正次数群は零なので両相対群は境界側の $H_{n-1}$ と同型）。

拡大球を単位円板に縮める上の変形は中心以外を中心に送らないので、穴あき円板対と穴あき拡大球対の相対群も同型です。最後に点 $p_-$ は Hausdorff 多様体の閉点なので、[局所ホモロジーの近傍不変性](../../ATOP/ATOP25/index.md#thm-atop25-neighborhood) を拡大球へ適用します。

よって $H_n(\Sigma,W)$ の二成分への基本類の係数はそれぞれ $\pm1$ です。各円板の相対生成元 $e_\pm$ の符号を、対応する局所基本類に送られるように選ぶと、写像 $j_*$ は

$$
j_*[\Sigma]=e_-+e_+
$$

となります。符号の選び方は重要であり、ここで $S_\pm$ の向きを $W$ の誘導境界向きと同一視してはいません。

**(3) 長完全列。** [対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) に $(\Sigma,W)$ を代入します。$H_{n+1}(\Sigma,W)=0$、$H_{n-1}(\Sigma)=0$ より

$$
0\longrightarrow H_n(W)\longrightarrow
\mathbb Z\xrightarrow{j_*}\mathbb Z^2
\xrightarrow{\delta}H_{n-1}(W)\longrightarrow0 .
$$

$j_*:k\mapsto(k,k)$ は単射なので $H_n(W)=0$ です。完全性から

$$
H_{n-1}(W)\cong\mathbb Z^2/\mathbb Z(1,1).
$$

写像 $(a,b)\mapsto a-b$ は全射で、核がちょうど $\mathbb Z(1,1)$ だからこの商は整数群です。他の $q>0$ で $q\ne n,n-1$ なら $H_{q+1}(\Sigma,W)=H_q(\Sigma,W)=0$ なので、長完全列のその二群に挟まれた $H_q(W)\to H_q(\Sigma)$ は同型で、右辺は零です。次数0では第2節の道連結性から $H_0(W)=\mathbb Z$ です。

**(4) 包含の作用。** 円板対の長完全列で $H_n(D_\pm)=H_{n-1}(D_\pm)=0$ だから

$$
\partial_\pm:H_n(D_\pm,S_\pm)\xrightarrow{\ \cong\ }H_{n-1}(S_\pm)
$$

は同型です。$u_\pm=\partial_\pm e_\pm$ と取ります。[対の長完全列の自然性](../../ATOP/ATOP18/index.md#thm-atop18-naturality) を対の包含 $(D_\pm,S_\pm)\hookrightarrow(\Sigma,W)$ に適用すると

$$
(i_\pm)_*u_\pm=\delta(e_\pm).
$$

(3) の商の座標 $a-b$ で計算すれば $\delta(e_-)$ は $1$、$\delta(e_+)$ は $-1$ です。

従ってどちらの包含も $H_{n-1}$ で同型です。次数0では両空間とも非空道連結なので包含は成分の生成元を成分の生成元に送り、同型です。残りの次数は両側とも零群なので同型です。
<!-- proof-end -->

例えば $n=6$ なら二円板対の相対群は次数6で $\mathbb Z^2$、$W$ の正次数群は次数5の $\mathbb Z$ だけです。境界の二つの生成元は互いに反対符号になりますが、片方の包含だけが零になるわけではありません。符号は両円板から測った境界の向きに対応しています。

## 4. 両境界のホモトピー同値から滑らかな積へ

[境界包含と相対ホモロジーの判定](../CBO2/index.md#prop-cbo2-relative-homology-criterion) が使えるのは単連結な CW 型の空間でした。ここでは次の標準的な滑らかな多様体の三角形分割定理を外部入力とします。コンパクトな滑らかな多様体（境界付きも含む）は有限単体複体の台と同相で、境界も部分複体にできるため、有限 CW 複体の型を持ちます。J. R. Munkres, *Elementary Differential Topology*, Annals of Mathematics Studies 54, Princeton University Press, 1966, [第II章（滑らかな多様体の三角形分割）](https://www.jstor.org/stable/j.ctt1bgzbdf.5) を参照してください。この入力は [CBO2 の CW 型に関する説明](../CBO2/index.md#prop-cbo2-relative-homology-criterion) と同じものです。

<a id="thm-cbo11-punctures-product"></a>

<!-- formal-statement-start -->
> **定理（ホモトピー球面の穿孔部分の積構造）**
> $n\ge6$ とする。滑らかな $n$ 次元ホモトピー球面 $\Sigma$ の互いに素な拡大座標球内に閉円板 $D_\pm$ を取る。境界を $S_\pm$、両円板の内部を除いた部分多様体を $W$ とする。このとき微分同相
>
$$
\Phi:S_-\times[0,1]\longrightarrow W
$$
>
> が存在する。$\Phi(x,0)=x$ であり、$\Phi(S_-\times\{1\})=S_+$ である。
<!-- formal-statement-end -->

見取り図：相対群が消えることからホモトピー同値を回復し、最後に [Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) を適用して積を得ます。

<!-- proof-start -->
### 証明

第1節から $\Sigma$ は単連結であり、[二円板除去後の基本群](#lem-cbo11-punctures-pi1) によって $W$ も単連結です。各 $S_\pm$ は $S^{n-1}$ と微分同相なので単連結です。上記の CW 型の条件も満たします。

[二円板除去後のホモロジーと境界包含](#prop-cbo11-punctures-homology) により、両包含は全次数でホモロジーの同型を誘導します。各対 $(W,S_\pm)$ の [ホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の部分

$$
H_q(S_\pm)\to H_q(W)\to H_q(W,S_\pm)
\to H_{q-1}(S_\pm)\to H_{q-1}(W)
$$

では左端の写像が全射なので $H_q(W)\to H_q(W,S_\pm)$ の核は全体、つまりこの写像は零です。完全性から次の接続準同型は単射です。一方、右端の写像が単射なので接続準同型の像は零です。単射で像が零の準同型の始域は零だから $H_q(W,S_\pm)=0$ です。$q=0$ でも負次数は零とすれば同じ結論です。

[境界包含と相対ホモロジーの判定](../CBO2/index.md#prop-cbo2-relative-homology-criterion) の逆向きを各対に適用して、$i_-,i_+$ はホモトピー同値です。$W$ は第2節で構成した境界付きコンパクト滑らかな多様体で、両境界が非空連結なので [h-cobordism](../CBO2/index.md#def-cbo2-h-cobordism) です。

ここで全体の次元は $n$、境界の次元は $n-1$ です。仮定 $n\ge6$ は [Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) の $d\ge6$ に一致します。

その定理の入口を $S_-$、出口を $S_+$ とすれば入口相対の微分同相 $\Phi$ を得ます。
<!-- proof-end -->

$n=5$ でも第2・3節の計算は成立し、両境界包含はホモトピー同値です。しかし $W$ の次元が5なのでここでの Smale の定理を使えません。ホモトピー同値の判定と滑らかな積の存在は別の段階です。

## 5. 二つの円板の貼り合わせ

積座標が得られたので、一方の円板を円筒の反対側まで膨らませます。継ぎ目で座標の微分が一致することを仮定して単純に円筒を貼るのではなく、周囲の多様体の微分同相として変形を実現します。カラーとは境界の近傍を境界と非負の内向き法線座標の積で表す座標です。貼り合わせの両側で法線座標を反対符号にして一つの座標を作ります。

<a id="thm-cbo11-two-disks"></a>

<!-- formal-statement-start -->
> **定理（高次元ホモトピー球面の二円板表示）**
> $n\ge6$ とする。任意の滑らかなホモトピー球面 $\Sigma$ は、ある境界球面の微分同相 $f:S^{n-1}\to S^{n-1}$ に沿って二つの標準閉円板を貼り合わせた形で表せる。
> すなわち二つの滑らかに埋め込まれた円板が $\Sigma$ を覆い、その交わりは両者の共通境界である。円板座標による貼り合わせ写像が $f$ であり、適合するカラーで滑らかに貼り合わせた多様体は $\Sigma$ と微分同相になる。
<!-- formal-statement-end -->

見取り図：積座標の各切片は埋め込まれた球面です。入口の球面を出口まで動かす変形を全体へ延長し、円板の像が残りの円板以外を埋め尽くすことを確かめます。

<!-- proof-start -->
### 証明

[ホモトピー球面の穿孔部分の積構造](#thm-cbo11-punctures-product) の $\Phi$ を用いて

$$
e_t:S_-\longrightarrow\Sigma,\qquad e_t(x)=\Phi(x,t)
$$

とします。$t\in[0,1]$ は変形の時刻で、$e_t$ は $t$ を固定した写像です。

切片への包含と積座標の合成として、

$$
S_-\longrightarrow S_-\times[0,1]\xrightarrow{\Phi} W\hookrightarrow\Sigma,\qquad
x\longmapsto(x,t)\longmapsto\Phi(x,t)
$$

と表せます。従って各時刻の写像は [滑らかな埋め込み](../../GEO/GEO3/index.md#def-geo3-embedding) です。変数 $(x,t)$ を共に動かした写像も滑らかです。

以上から [イソトピー](../../MORS/MORS5/index.md#def-mors5-isotopy) の二条件を満たします。全時刻の像の和は $W$ であり、二円板の中心 $p_\pm$ を含みません。

[イソトピー拡張定理](../../MORS/MORS5/index.md#thm-mors5-isotopy-extension) を始域 $S_-$、周囲の境界なし多様体 $\Sigma$、開集合 $U=\Sigma\setminus\{p_-,p_+\}$ に適用します。始域はコンパクトで、イソトピーの全像は $U$ に含まれます。

全時刻で $p_\pm$ を固定する周囲の微分同相 $H_t$ が得られ、

$$
H_t(x)=e_t(x)\quad(x\in S_-),\qquad H_0=\operatorname{id}_\Sigma
$$

です。特に $H_1(S_-)=S_+$ です。

$E=\Sigma\setminus\operatorname{int}D_+=D_-\cup W$ と置きます。$\Sigma\setminus S_+$ の二つの部分 $\operatorname{int}D_+$ と $\operatorname{int}_\Sigma E$ は互いに素な開集合で、いずれも連結です。

後者の連結性は、$D_-$ に $S_-\times[0,1)$ の円筒を境界に沿ってつないだ形であることから従います。具体的には円筒の点を積座標で時刻0まで動かし、そこから $D_-$ 内を中心へ結べます。従ってこの二部分がちょうど連結成分です。

$\operatorname{int}D_-$ は $\Sigma\setminus S_-$ の一つの連結成分です（開かつその補集合の中で閉であり、連結）。$H_1$ は補集合の間の同相なので成分を成分へ送ります。$p_-$ を固定しており、$p_-\in\operatorname{int}_\Sigma E$ だから

$$
H_1(\operatorname{int}D_-)=\operatorname{int}_\Sigma E.
$$

閉包を取ると $H_1(D_-)=E$ です。この制限は周囲の微分同相の制限なので $E$ は滑らかな閉円板です。

元の座標埋め込みを $b_\pm:D^n\to D_\pm$ と書けば、$a=H_1\circ b_-:D^n\to E$、$b=b_+:D^n\to D_+$ は微分同相です。両制限 $a|_{S^{n-1}}$、$b|_{S^{n-1}}$ の値域は共に $S_+$ なので、境界写像

$$
f=(b|_{S^{n-1}})^{-1}\circ(a|_{S^{n-1}})
$$

は微分同相です。二つの $D^n$ の直和を $D^n_1\sqcup D^n_2$ と書き、第一円板の境界点 $u$ と第二円板の境界点 $f(u)$ を同一視します。

境界上で $a(u)=b(f(u))$ なので、二つの写像から商空間から $\Sigma$ への連続写像が降ります。$E\cup D_+=\Sigma$ なので全射です。各円板内で単射であり、両円板の交わりが共通境界だけなので商上でも単射です。

商はコンパクト、$\Sigma$ は Hausdorff なので連続全単射は同相です。

滑らかさも確認します。[向き付きコボルディズムの貼り合わせ](../CBO1/index.md#thm-cbo1-gluing) で用いたカラーによる継ぎ目の座標を、ここでの二円板に対して具体的に作ります。

$0<\varepsilon<1$ を取り、$D_+$ の拡大座標球で半径 $r$ の近傍

$$
1-\varepsilon<r<1+\varepsilon
$$

を取ると、境界点 $u$ と符号付き法線座標 $r-1$ が共通境界を横切る座標になります。$r\ge1$ の半分は $E$、$r\le1$ の半分は $D_+$ 内です。

具体的に拡大座標球の埋め込みを $B_+$ と書き、$v\in S^{n-1}$、$0\le h<\varepsilon$ とします。二つの標準円板の内向きカラーを

$$
\begin{aligned}
c_1(v,h)&=a^{-1}(B_+((1+h)f(v))),\\
c_2(v,h)&=b^{-1}(B_+((1-h)v))
\end{aligned}
$$

と取れます。$B_+$ は半径2の開球上の座標の逆写像であり、単位円板上で $b$ と一致します。

両カラーが境界を固定することは

$$
c_1(v,0)=a^{-1}(b(f(v)))=v,\qquad
c_2(v,0)=b^{-1}(b(v))=v
$$

から分かります。両カラーは座標写像と微分同相の合成であり、逆も境界近傍で滑らかです。

商の継ぎ目の座標を $(u,\rho)$ とし、第一円板側の $c_1(f^{-1}(u),\rho)$（$\rho\ge0$）と第二円板側の $c_2(u,-\rho)$（$\rho\le0$）を対応させます。両側とも $\Sigma$ への写像の値は

$$
B_+((1+\rho)u)
$$

です。従って $\Sigma$ の元の $(u,r-1)$ 座標で書けば恒等写像になり、逆写像も滑らかです。継ぎ目以外では $a,b$ が微分同相なので、全体でも微分同相になります。
<!-- proof-end -->

標準球面であれば、二つの半球の円板座標を共通境界で同じに取って $f=\operatorname{id}$ とできます。一般には $f$ が恒等であるとは分かっていません。円板の内部まで境界写像をどう延ばすかによって、位相的な結論と滑らかな結論が分かれます。次講ではこの延長を考えます。

## 6. 演習

<a id="ex-cbo11-a01"></a>

### CBO11-A01 次元の台帳
- Level: A

$n=5,6,7$ のホモトピー球面から二円板を除く。円板、境界球面、残る全体の次元と Smale の定理の適用可否を答えよ。

<!-- solution-start -->
**詳細解答**

円板は元の座標近傍から取るので次元 $n$、境界は次元 $n-1$、補部分多様体は内部で元の多様体と同じ座標を持つので次元 $n$ である。順に $(5,4,5),(6,5,6),(7,6,7)$。

両境界包含のホモトピー同値は [二円板除去後の基本群](#lem-cbo11-punctures-pi1) と [二円板除去後のホモロジーと境界包含](#prop-cbo11-punctures-homology) および第4節のCW型の判定により $n\ge3$ について成立する。

しかし [Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) は全体の次元6以上を要求するため、最初だけ適用不可、後二つは適用できる。
<!-- solution-end -->

<a id="ex-cbo11-a02"></a>

### CBO11-A02 半径変形の確認
- Level: A

穴あき単位円板を境界へ変形する $H_s$ を書き、半径 $r=1/4$ の点が時刻 $s=2/3$ に持つ半径を求めよ。境界を固定することも確認せよ。

<!-- solution-start -->
**詳細解答**

$H_s(ru)=((1-s)r+s)u$ とする。$0<r\le1$、$0\le s\le1$ では $r\le(1-s)r+s\le1$ なので始域内である。$r=1$ なら新しい半径は1で方向も不変。$s=0$ は恒等、$s=1$ は境界への写像である。指定値では

$$
(1-2/3)/4+2/3=1/12+8/12=3/4.
$$

原点は始域に含まれないので方向 $u=x/\|x\|$ は連続に定まる。このため [二円板除去後の基本群](#lem-cbo11-punctures-pi1) で使った強変形レトラクトを与える。
<!-- solution-end -->

<a id="ex-cbo11-a03"></a>

### CBO11-A03 相対群の商
- Level: A

$\mathbb Z^2/\mathbb Z(1,1)$ が整数群であることを示し、$(3,5)$、$(1,0)$、$(0,1)$ の類を整数で表せ。

<!-- solution-start -->
**詳細解答**

$\psi(a,b)=a-b$ は準同型で $\psi(k,0)=k$ だから全射。

$\psi(a,b)=0$ と $a=b$ は同値なので核は $\mathbb Z(1,1)$ である。従って商から整数群への同型を誘導する。

各類は $3-5=-2$、$1$、$-1$ となる。後二つはともに整数群の生成元であり、[二円板除去後のホモロジーと境界包含](#prop-cbo11-punctures-homology) の境界の計算と一致する。
<!-- solution-end -->

<a id="ex-cbo11-a04"></a>

### CBO11-A04 標準球面の積座標
- Level: A

$S^n\subset\mathbb R^n\times\mathbb R$ で $-c\le z\le c$（$0<c<1$）の部分を $W$ とする。$S^{n-1}\times[-c,c]$ との微分同相を与えよ。

<!-- solution-start -->
**詳細解答**

$$
F(u,z)=(\sqrt{1-z^2}\,u,z)
$$

と置く。$\|u\|=1$ なので $\|F(u,z)\|^2=1-z^2+z^2=1$。逆は $(x,z)\mapsto(x/\sqrt{1-z^2},z)$ である。分母は $\sqrt{1-c^2}>0$ 以上なので、両写像とも端点を含めて滑らかであり、合成は両方向で恒等となる。

両境界は $z=\pm c$ に対応する。$z=-c+2ct$ とすれば時間区間を $[0,1]$ に変更できる。

実際の入口を固定する座標が必要なら $u$ を入口点の第一成分を $\sqrt{1-c^2}$ で割った値に取る。
<!-- solution-end -->

<a id="ex-cbo11-b01"></a>

### CBO11-B01 二次元で基本群の議論はどう変わるか
- Level: B

$S^2$ の二極の周りの二円板を除くとき、$W$ の基本群を求め、第2節の van Kampen の議論が成立しない箇所を特定せよ。

<!-- solution-start -->
**詳細解答**

A04 の $n=2$ の座標を用いると $W\cong S^1\times[-c,c]$。区間座標を $(1-s)z$（$s\in[0,1]$）に変える強変形レトラクトで $S^1\times\{0\}$ に移る。[強変形レトラクトと基本群](../../ATOP/ATOP4/index.md#prop-atop4-deformation-fundamental-group) によりこの変形は基本群を保つ。

[円周の基本群](../../ATOP/ATOP6/index.md#thm-atop6-fundamental-group-circle) から $\pi_1(W)\cong\mathbb Z$ である。$S^2$ は単連結なので包含は同型を誘導しない。

第2節の開被覆の交わりは穴あき二次元開球で、$S^1$ に収縮する。その基本群は $\mathbb Z$ であるから、[van Kampen定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) で交わりの群を自明とした段階が失敗する。円板の貼り戻しによって交わりのループが縮むという関係が加わる。従って基本群を変えないという結論は出ない。
<!-- solution-end -->

<a id="ex-cbo11-b02"></a>

### CBO11-B02 三つの穴
- Level: B

$n\ge3$ の滑らかなホモトピー球面から互いに素な拡大座標球内の三円板の内部を除いた空間を $W_3$ とする。$H_{n-1}(W_3)$ と三つの境界包含のこの次数での作用を計算せよ。

<!-- solution-start -->
**詳細解答**

[二円板除去後のホモロジーと境界包含](#prop-cbo11-punctures-homology) の切除の構成を三円板に適用する。三つの拡大球の外は $W_3$ の内部に含まれる閉集合で、残る対は三つの円板対に変形レトラクトする。従って $H_n(\Sigma,W_3)=\mathbb Z^3$、他の次数は零である。基本類は各中心への制限が生成元なので、各相対生成元の符号を合わせれば $j_*(1)=(1,1,1)$ である。

[対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) によって

$$
H_{n-1}(W_3)\cong\mathbb Z^3/\mathbb Z(1,1,1).
$$

$\psi(a,b,c)=(a-c,b-c)$ は全射（$(a,b,0)$ が原像）で、核は $a=b=c$ を満たす整数の三つ組である。従って右辺は $\mathbb Z^2$ と同型である。

各円板対の接続準同型で選んだ境界生成元は、[対の長完全列の自然性](../../ATOP/ATOP18/index.md#thm-atop18-naturality) により標準基底の商の像へ送られる。$\psi$ で表せば順に $(1,0),(0,1),(-1,-1)$ である。いずれも階数1の部分群を生成するだけで、全体の階数2の群へ全射ではない。二円板の場合に成立した境界包含の同型性はここでは成立しない。
<!-- solution-end -->

<a id="ex-cbo11-b03"></a>

### CBO11-B03 符号の変更と境界の作用
- Level: B

二円板対の生成元の片方を反対向きに取った結果、基本類が $(1,-1)$ に送られた。$H_{n-1}(W)$ の表示を求め、各境界包含が同型であることを確かめよ。

<!-- solution-start -->
**詳細解答**

[二円板除去後のホモロジーと境界包含](#prop-cbo11-punctures-homology) の長完全列では、像だけが $\mathbb Z(1,-1)$ に変わる。よって商は $\mathbb Z^2/\mathbb Z(1,-1)$ である。

写像 $\psi(a,b)=a+b$ は全射で、核が $b=-a$ を満たす組、すなわち $\mathbb Z(1,-1)$ なので整数群との同型を誘導する。

境界生成元を円板の相対生成元の境界として選ぶと [対の長完全列の自然性](../../ATOP/ATOP18/index.md#thm-atop18-naturality) からそれぞれ標準基底の類に送られる。$\psi(1,0)=\psi(0,1)=1$ である。従って両包含が生成元を生成元に送ることに変わりはない。以前の $1,-1$ という組との差は生成元の選択の差である。
<!-- solution-end -->

<a id="ex-cbo11-b04"></a>

### CBO11-B04 円板の拡大と貼り合わせ写像
- Level: B

第5節の $\Phi$ と $H_t$ が与えられたとする。$H_1(D_-)$ が $D_+$ ではなく $\Sigma\setminus\operatorname{int}D_+$ になる理由を述べよ。また $a,b$ を同節の二円板座標として、境界写像の逆を求めよ。

<!-- solution-start -->
**詳細解答**

$H_1$ は $\Sigma\setminus S_-$ から $\Sigma\setminus S_+$ への同相であり、$\operatorname{int}D_-$ は前者の連結成分である。

後者の連結成分は $\operatorname{int}D_+$ と $\operatorname{int}_\Sigma(D_-\cup W)$ の二つである。

$H_1$ は $p_-$ を固定し、この点は後者の成分に含まれるから、$\operatorname{int}D_-$ の像は後者全体である。同相は閉包を保つため像の閉包は $H_1(D_-)=D_-\cup W$ となる。これは [高次元ホモトピー球面の二円板表示](#thm-cbo11-two-disks) で使った論証である。

境界制限を $a_\partial,b_\partial$ と略記すれば $f=b_\partial^{-1}a_\partial$ なので

$$
f^{-1}=a_\partial^{-1}b_\partial.
$$

両合成では内側の $a_\partial a_\partial^{-1}$ または $b_\partial b_\partial^{-1}$ が共通境界上の恒等となり、残る合成も恒等となる。逆も滑らかである。
<!-- solution-end -->

<a id="ex-cbo11-c01"></a>

### CBO11-C01 整数ホモロジー球面からの出発
- Level: C

閉連結滑らかな7次元多様体 $X$ が単連結で、整数ホモロジーが $S^7$ と同じとする。標準球面とのホモトピー同値を先に仮定せず、次を示せ。

1. $X$ が向き付け可能であること。
2. 二円板を除いた $W$ の相対群 $H_q(X,W)$ と $H_q(W)$ を求め、両境界包含の作用を決めること。
3. $X$ が二円板の貼り合わせで表せること。この時点で標準球面との微分同相を結論してよいか。

<!-- solution-start -->
**詳細解答**

1. $H_7(X)=\mathbb Z$ である。[基本類の存在一意性](../../ATOP/ATOP34/index.md#thm-atop34-fundamental-class) によれば閉連結で整数向き付け不可能なら最高次整数ホモロジーは零だから矛盾する。向きを選び基本類 $[X]$ を取る。
2. 拡大座標球の外を切除し、残った二つの対を半径方向に $(D^7,S^6)$ へ変形する。[切除定理](../../ATOP/ATOP19/index.md#thm-atop19-excision) と [円板と境界の相対群](../../ATOP/ATOP22/index.md#lem-atop22-disk-relative) により $H_7(X,W)=\mathbb Z^2$、他の非負次数は零である。各中心への基本類の制限は生成元で、他方の円板の相対鎖はその制限先で零になる。従って [二円板除去後のホモロジーと境界包含](#prop-cbo11-punctures-homology) の証明(2)と同じ写像の分解を用いて、符号を揃えた基底で $j_*[X]=(1,1)$ となる。この計算ではホモトピー同値そのものは使わず、仮定のホモロジー群と基本類だけを使っている。

   [対のホモロジー長完全列](../../ATOP/ATOP18/index.md#thm-atop18-long-exact) の最高次部分は

   $$
   0\to H_7(W)\to\mathbb Z
   \xrightarrow{k\mapsto(k,k)}\mathbb Z^2
   \xrightarrow{\delta}H_6(W)\to0.
   $$

   対角写像は単射だから $H_7(W)=0$。$H_6(W)$ は商 $\mathbb Z^2/\mathbb Z(1,1)$ で、$(a,b)\mapsto a-b$ により整数群である。残りの正次数は相対群が零なので $H_q(X)$ と同じく零である。第2節の成分の議論で $W$ は道連結だから $H_0(W)=\mathbb Z$。

   各円板対の接続は次数7から6で同型だから、[対の長完全列の自然性](../../ATOP/ATOP18/index.md#thm-atop18-naturality) から各境界生成元の像は $\delta(1,0),\delta(0,1)$、商の整数座標では $1,-1$ となる。従って両包含は次数6で同型、次数0も同型、他次数は両辺零である。
3. [二円板除去後の基本群](#lem-cbo11-punctures-pi1) により $W$ は単連結、境界 $S^6$ も単連結である。コンパクト滑らかな多様体は第4節の外部入力により CW 型を持つ。各包含が全次数で同型なので長完全列から両相対群は零となる。[境界包含と相対ホモロジーの判定](../CBO2/index.md#prop-cbo2-relative-homology-criterion) によって両包含はホモトピー同値である。従って $W$ は単連結な7次元 [h-cobordism](../CBO2/index.md#def-cbo2-h-cobordism) であり、[Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) を適用できる。第5節の [高次元ホモトピー球面の二円板表示](#thm-cbo11-two-disks) の証明の出発点である積座標が得られたので、境界イソトピーを延長し、二円板表示を得る。

   ここから直ちに標準球面との微分同相は結論できない。境界の微分同相が円板の内部に滑らかに延長することは別の問題だからである。
<!-- solution-end -->

## 7. まとめ

二円板を除く操作により、閉多様体の問題を境界付き多様体の問題に移しました。基本群は [van Kampen 定理](../../ATOP/ATOP7/index.md#thm-atop7-van-kampen) で、境界包含のホモロジーは切除・基本類・長完全列で調べました。二つの穴に由来する整数群の対角関係が、各境界包含の同型性を与えます。単連結性と CW 型からホモトピー同値を回復し、全体の次元が6以上であることを確認して、[Smale の h-cobordism 定理](../CBO7/index.md#thm-cbo7-smale-h-cobordism) を適用し、積を得ました。最後にイソトピー拡張で滑らかな二円板表示へ進みました。

次講では残る境界写像を円板の内部へ連続的に延長し、貼り合わせの位相同相型を判定します。滑らかな延長については別の条件が必要です。
