# AQG24 古典データの貼り合わせ

[AQG23の動く参照写像での計量変分](../AQG23/index.md#prop-aqg23-dressed-variation)では、一つの領域の中で測定点と測定枠を指定しました。しかし光線が交差する場所まで一つの光的座標を延ばせるとは限りません。そこで複数の小領域を用意して、共通部分で同じ時空を記述します。

もう一つの課題は、一つの領域を二つに分けて計算すると、内部の切断面にも境界電荷が現れることです。切断面が物理的な外部境界ではないなら、同時に動かす参照枠に対する電荷は消えるはずです。本講は、計量と接続の一致、電荷の相殺、参照枠の簡約という三つの仕事を分けて解決します。

計量符号は $(-,+,+,+)$、$\kappa_G=8\pi G_N>0$ とします。

場・参照写像の滑らかな族のパラメータに関する外微分を $\mathbb d$、時空や切断面での外微分を $d$ とします。有限次元の族ではどちらも[GEO7の外微分](../../../幾何系/GEO/GEO7/index.md#def-geo7-exterior-derivative)ですが、微分する変数が異なります。

場の変分 $\delta f$ は $\mathbb df$ を一つの許容変分方向に評価した値です。

## 1. 重複領域の四脚と接続を一致させる

二つの領域で同じ点を測っていても、四脚の内部Lorentz枠が一致するとは限りません。[非退化四脚場](../AQG4/index.md#def-aqg4-tetrad)は各点の接空間から内部空間 $\mathbb R^4$ への線形同型です。$e_i(X)$ は接ベクトル $X$ の四脚成分を並べた列です。[四脚場による計量復元](../AQG4/index.md#prop-aqg4-metric)を使い、

$$
g_i(X,Z)=e_i(X)^{\mathsf T}\eta e_i(Z),
\qquad \eta=\operatorname{diag}(-1,1,1,1)
$$

とします。内部添字は $0,1,2,3$、領域の番号は $i,j,k$ です。以下、二つの座標の違いは共通の時空開集合への引き戻しで解消済みとします。

$L_{ij}$ は領域 $j$ の内部成分を領域 $i$ の内部成分に写す滑らかな実4次正方行列です。

[局所Lorentz変換の定義](../AQG4/index.md#def-aqg4-local-lorentz)により、すべての内部ベクトル $v,w$ の内積を保つ条件は

$$
(L_{ij}v)^{\mathsf T}\eta(L_{ij}w)
=v^{\mathsf T}\eta w
$$

です。任意の $v,w$ に対する等式なので、これは内積保存の行列条件と同値です。

$$
L_{ij}^{\mathsf T}\eta L_{ij}=\eta.
$$

両辺の行列式を取ると、

$$
(\det L_{ij})^2\det\eta=\det\eta.
$$

$\det\eta=-1$ なので $\det L_{ij}=\pm1$、従って $L_{ij}$ は可逆です。

[四脚表示のスピン接続](../AQG5/index.md#def-aqg5-spin-connection) $\omega_i$ は行列値1形式で、内部ベクトルの共変微分は $D_i v_i=dv_i+\omega_i v_i$ です。

例えば $e_j=(dt,dx,dy,dz)^{\mathsf T}$ に一定のブースト行列を掛けても計量は変わりません。ところが行列を点ごとに変えると、その微分を接続に含めない限り、平行移動した測定枠の対応は保たれません。

三つの重複領域で同じ法線ブースト生成行列 $T$（時間・空間の2方向に対応する成分 $T^0{}_1=T^1{}_0=1$、他は零）を使い、角を次のように選びます。

$$
b_{12}=1,\qquad b_{23}=2,\qquad b_{13}=3.
$$

行列指数の積は $\exp(T)\exp(2T)=\exp(3T)$ となり直接の変換と一致します。$b_{13}=4$ とすればその一致を失います。

<a id="prop-aqg24-overlap-frame"></a>

<!-- formal-statement-start -->
> **命題（重複領域での四脚と接続の整合）**
> 固定した滑らかな4次元多様体の開被覆を考える。各領域に滑らかな非退化四脚 $e_i$ とスピン接続 $\omega_i$ があるとする。重複領域上の滑らかなLorentz行列 $L_{ij}$ が、$L_{ii}=I$、$L_{ji}=L_{ij}^{-1}$ と次の条件を満たすとする。

$$
e_i=L_{ij}e_j,\qquad
dL_{ij}+\omega_i L_{ij}-L_{ij}\omega_j=0,
$$

$$
L_{ij}L_{jk}=L_{ik}
$$

> （最後の式は三重重複上の条件）。このとき各領域の計量は一つの滑らかなLorentz計量を定める。内部ベクトル $v_i=L_{ij}v_j$ の共変微分は $D_i v_i=L_{ij}D_j v_j$ を満たす。従って同一の曲線に沿う平行移動も対応する。
<!-- formal-statement-end -->

### 証明の見取り図

計量ではLorentz行列と内部計量の積を整理します。接続では積の微分の余分な項を打ち消します。三重重複の条件は、途中で別の領域を経由しても枠の変換結果が同じになるための条件です。

<!-- proof-start -->
### 証明

重複領域で時空接ベクトル $X,Z$ を取ると、

$$
\begin{aligned}
g_i(X,Z)
&=e_i(X)^{\mathsf T}\eta e_i(Z)\\
&=e_j(X)^{\mathsf T}L_{ij}^{\mathsf T}\eta L_{ij}e_j(Z)\\
&=e_j(X)^{\mathsf T}\eta e_j(Z)=g_j(X,Z).
\end{aligned}
$$

従って各点の計量をその点を含む領域の計量で定めても選び方によりません。各点には計量が滑らかな開近傍があるため、全体でも滑らかです。四脚の非退化性により各点でLorentz符号を持ちます。

積の微分を計算すると、

$$
D_i(L_{ij}v_j)
=L_{ij}dv_j+(dL_{ij}+\omega_i L_{ij})v_j.
$$

接続の整合式から括弧内は $L_{ij}\omega_j$ です。従って

$$
D_i(L_{ij}v_j)=L_{ij}D_jv_j.
$$

曲線の接ベクトルにこの1形式を評価すると、$D_jv_j$ の曲線方向成分が零なら $D_iv_i$ でも零です。逆行列があるので逆向きの対応も成立します。

三重重複では $L_{ij}(L_{jk}v_k)=L_{ik}v_k$ となり、成分の対応は一貫しています。
<!-- proof-end -->

接続の整合式は、右から逆行列を掛けると

$$
\omega_i=L_{ij}\omega_jL_{ij}^{-1}
-dL_{ij}L_{ij}^{-1}
$$

です。曲率もこの規則と整合します。実際、$D_i\alpha=d\alpha+\omega_i\wedge\alpha$ を内部ベクトル値形式 $\alpha$ に作用する共変外微分とします。0形式である $L_{ij}$ については[次数付きLeibniz則](../../../幾何系/GEO/GEO7/index.md#thm-geo7-graded-leibniz)から

$$
D_i(L_{ij}\alpha)
=L_{ij}d\alpha+(dL_{ij}+\omega_i L_{ij})\wedge\alpha
=L_{ij}D_j\alpha
$$

です。$\alpha=D_jv_j$ と取ると

$$
D_i^2(L_{ij}v_j)=L_{ij}D_j^2v_j
$$

です。[四脚形式と時空接続の対応](../AQG5/index.md#prop-aqg5-geometric-identification)で用いた曲率2形式をここでは $F=d\omega+\omega\wedge\omega$（AQG5の $R$ と同じ対象）と書きます。[外微分の二乗は0](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero)と次数付きLeibniz則を使うと、

$$
\begin{aligned}
D^2v
&=d(dv+\omega v)+\omega\wedge(dv+\omega v)\\
&=(d\omega)v-\omega\wedge dv+\omega\wedge dv
  +(\omega\wedge\omega)v\\
&=Fv.
\end{aligned}
$$

この関係を代入すると、任意の $v_j$ に対して

$$
F_iL_{ij}v_j=L_{ij}F_jv_j
$$

となります。$L_{ij}$ は可逆なので、曲率の変換則は

$$
F_i=L_{ij}F_jL_{ij}^{-1}
$$

です。[Plebański作用](../AQG8/index.md#def-aqg8-plebanski-action)の四脚から構成する2形式 $B$ は二つの内部添字を持ちます。

両添字を上にした反対称な成分行列を $C$ とし、第二添字を内部計量で下げた混合添字行列を $B=C\eta$ とします。

例えば $C^{ab}=e^a\wedge e^b$ なら、四脚の変換から

$$
C_i=L_{ij}C_jL_{ij}^{\mathsf T}
$$

です。Lorentz条件を用いると

$$
B_i=C_i\eta
=L_{ij}C_j L_{ij}^{\mathsf T}\eta
=L_{ij}C_j\eta L_{ij}^{-1}.
$$

従って混合添字の行列表現では

$$
B_i=L_{ij}B_jL_{ij}^{-1}
$$

となります。

直接例として平坦な $(t,x)$ 平面のブーストを取り、残りの二方向には恒等行列を作用させます。ここでは $T$ を時間・空間の2次元ブロックに制限して書きます。

$$
T=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad T^2=I_2
$$

なので、指数級数の偶数次・奇数次を分けると $L(x)=\exp(xT)$ の2次元部分は

$$
L(x)=\begin{pmatrix}\cosh x&\sinh x\\
\sinh x&\cosh x\end{pmatrix}.
$$

2次元内部計量を $\eta_2=\operatorname{diag}(-1,1)$ とします。$c=\cosh x,\ s=\sinh x$ と略記すると、内積保存条件を直接確認できます。

$$
L^{\mathsf T}\eta_2L
=\begin{pmatrix}-c^2+s^2&-cs+sc\\-sc+cs&-s^2+c^2\end{pmatrix}
=\eta_2.
$$

$\det L=c^2-s^2=1$ なので $e_i=L e_j$ は非退化四脚です。$\omega_j=0$ とし、各行列成分を $x$ で微分すると $dL=TL\,dx$ です。したがって $\omega_i=-Tdx$ と選べば $dL+\omega_iL=0$ です。$T^{\mathsf T}\eta_2+\eta_2T=0$ なので、この $\omega_i$ はスピン接続の内部計量保存条件も満たします。次に $v_j=(1,0)^{\mathsf T}$ とすると、

$$
v_i=\begin{pmatrix}\cosh x\\\sinh x\end{pmatrix},
\qquad dv_i=Tv_i\,dx,\qquad \omega_i v_i=-Tv_i\,dx.
$$

従って $D_iv_i=0$ となります。もし $\omega_i=0$ と置けば $D_iv_i\ne0$ となり、同じ平行移動の記述ではなくなります。

[AQG23の参照写像](../AQG23/index.md#prop-aqg23-dressed-variation)で定めた測定点も重複領域の同一点に合わせる必要があります。例えばせん断の成分と測定する偏極の成分を同じ枠へ移し、同一の測定支持と面積要素を使えば、その縮約を積分した値は両側で同じです。枠だけ合わせても、測定支持が違えば別の測定になります。

## 2. 切断面で法線の規格化を合わせる

二つの光的境界が共通の空間的な2次元切断面を持つ場合を考えます。角座標の同定写像を $Y:S_+\to S_-$ とします。

$Y$ は滑らかな逆写像を持ち、切断面だけでなくその法線を比較するための局所時空同定も選んだものとします。

$Y^*$ で切断面上のテンソルを $+$ 側へ引き戻します。以下の計算では同定後の共通切断面で比較します。

[AQG20の角の法線ブースト座標](../AQG20/index.md#def-aqg20-normal-boost-coordinate)では、二つの光的法線を互いに逆の倍率で変えました。

切断面に接するベクトルを $X,Z$ とし、光的法線を $\ell,n$、規格化を $g(\ell,n)=-1$ とします。切断面の誘導計量は $q$、$\nabla$ は時空計量のLevi-Civita接続です。

法線方向の第二基本形式は

$$
K^{(\ell)}(X,Z)=g(\nabla_X\ell,Z),\qquad
K^{(n)}(X,Z)=g(\nabla_Xn,Z)
$$

とします。法線接続1形式には [AQG13の交差面の整合条件](../AQG13/index.md#prop-aqg13-corner-matching)と同じ符号

$$
\varpi(X)=-g(n,\nabla_X\ell)
$$

を用います。[AQG11の規格化変換](../AQG11/index.md#prop-aqg11-boost)の法線接続とは符号が逆です。今回は二つの第二基本形式全体も合わせて比較します。

<a id="prop-aqg24-cut-boost-match"></a>

<!-- formal-statement-start -->
> **命題（切断面の法線ブースト整合式）**
> 滑らかなLorentz計量の空間的2次元切断面上で、規格化 $g(\ell,n)=-1$ を満たす光的法線 $\ell,n$ を取る。$\nabla$ はその計量のLevi-Civita接続、$d\gamma$ は切断面上の外微分とする。任意の滑らかな実関数 $\gamma$ に対して $\ell'=e^\gamma\ell$、$n'=e^{-\gamma}n$ とする。誘導計量 $q$、第二基本形式 $K^{(\ell)}(X,Z)=g(\nabla_X\ell,Z)$、$K^{(n)}(X,Z)=g(\nabla_Xn,Z)$、法線接続 $\varpi(X)=-g(n,\nabla_X\ell)$ の変換は次の通りである。

$$
q'=q,\qquad K^{(\ell')}=e^\gamma K^{(\ell)},
$$

$$
K^{(n')}=e^{-\gamma}K^{(n)},\qquad
\varpi'=\varpi+d\gamma.
$$
<!-- formal-statement-end -->

### 証明の見取り図

倍率の微分から生じる項は法線に平行です。第二基本形式では接ベクトルとの内積で消えますが、反対側の法線との内積では消えません。

<!-- proof-start -->
### 証明

法線の内積は $g(\ell',n')=e^\gamma e^{-\gamma}g(\ell,n)=-1$ であり、二本とも光的で切断面に直交します。切断面と計量は変えていないので誘導計量は $q$ のままです。

積の微分から

$$
\nabla_X\ell'=e^\gamma(\nabla_X\ell+X(\gamma)\ell).
$$

$g(\ell,Z)=0$ なので $K^{(\ell')}(X,Z)=e^\gamma K^{(\ell)}(X,Z)$。同様に $\nabla_X n'=e^{-\gamma}(\nabla_Xn-X(\gamma)n)$ で、$g(n,Z)=0$ から $K^{(n')}(X,Z)=e^{-\gamma}K^{(n)}(X,Z)$ です。法線接続については

$$
\begin{aligned}
-g(n',\nabla_X\ell')
&=-g(n,\nabla_X\ell)-X(\gamma)g(n,\ell)\\
&=\varpi(X)+X(\gamma).
\end{aligned}
$$

切断面上の関数 $\gamma$ に対し $X(\gamma)=d\gamma(X)$ です。例えば $X=X^x\partial_x+X^y\partial_y$ なら $X(\gamma)=X^x\partial_x\gamma+X^y\partial_y\gamma$ であり、偏微分ではもう一方の座標を固定します。$X$ は任意なので $\varpi'=\varpi+d\gamma$ です。
<!-- proof-end -->

従って、同定した法線が $\ell_+=e^\gamma Y^*\ell_-$、$n_+=e^{-\gamma}Y^*n_-$ の関係にあるとき、滑らかな同じ幾何を表すための切断面での条件は

$$
q_+=Y^*q_-,\quad
K^{(\ell)}_+=e^\gamma Y^*K^{(\ell)}_-,
$$

$$
K^{(n)}_+=e^{-\gamma}Y^*K^{(n)}_-,\quad
\varpi_+=Y^*\varpi_-+d\gamma.
$$

ここで法線の引き戻しという略記は、先に選んだ局所時空同定の逆微分による比較です。$Y$ が切断面の写像として与えられただけでは法線の比較は定まりません。上の式は、同じ時空幾何を表すなら満たすべき必要条件です。時空同定が計量を保つ場合にはLevi-Civita接続も対応しますが、切断面の計量が一致するだけで時空同定が等長写像になるとは限りません。また、二本の法線の役割を交換する場合は、先に[AQG13の交差面の整合条件](../AQG13/index.md#prop-aqg13-corner-matching)のように法線を交換した上でこの式を使います。

例えば平坦計量

$$
g=-2du\,dv+dx^2+dy^2
$$

の切断面 $u=v=0$ で $\ell=\partial_v,n=\partial_u$ とします。座標成分が一定で接続係数が零なので、誘導計量は $q=dx^2+dy^2$ であり、両第二基本形式と $\varpi$ は零です。

$\gamma=x$ とすると

$$
\ell'=e^x\partial_v,\qquad n'=e^{-x}\partial_u
$$

です。倍率の積は1で、光的性と内積 $-1$ は保たれます。接方向の微分は

$$
\nabla_{\partial_x}\ell'=e^x\partial_v,\quad
\nabla_{\partial_x}n'=-e^{-x}\partial_u,\quad
\nabla_{\partial_y}\ell'=\nabla_{\partial_y}n'=0.
$$

接ベクトルとの内積がすべて零なので、両第二基本形式は零のままです。一方、$\varpi'(\partial_x)=-g(e^{-x}\partial_u,e^x\partial_v)=1$、$\varpi'(\partial_y)=0$ より $\varpi'=dx$ です。面積が同じでも接続を合わせるには角方向のブースト微分を考慮する必要があります。

これらは切断面上の整合式です。一般に有限個の面上の値が一致するだけでは、滑らかな解の存在を保証しません。[AQG13の光的接続制約の逐次積分](../AQG13/index.md#thm-aqg13-connection-ivp)では、自由データと初期値を与えて光線沿いの接続を復元しました。同じ光線上で同じ自由データ、同じ規格化、同じ整合初期値を使う場合、その一意性により両側の復元データが一致します。二枚の特性面上の完全な滑らかなデータが整合し、[Rendallの特性初期値局所存在定理](../AQG14/index.md#thm-aqg14-rendall)の仮定を満たすときには、局所解の一意性（微分同相の自由度を除く）を利用して重複領域の計量を比較できます。光線が交差するところでは別の局所座標を選び直します。

## 3. 逆向きの角電荷と相対ブースト

切断面が内部の仕切りなら、二つの部分領域に誘導される境界の向きは反対です。[面積密度とブーストの角形式](../AQG20/index.md#prop-aqg20-area-boost-form)を各側に適用します。

ここでは同命題と同様、固定したコンパクトな角上の滑らかな許容解族を、適合四脚と法線ブーストに制限します。共通の固定した正の面積基準要素 $d\mu_0$ を用い、各側から引き戻した正の面積要素を $a_\pm d\mu_0$ と書きます。

$p_\pm=a_\pm/\kappa_G$、ブースト角を $\Gamma_R,\Gamma_L$ とすると、内部角からのポテンシャルは

$$
\Theta_S=\int_S(p_+\,\mathbb d\Gamma_R-p_-\,\mathbb d\Gamma_L)d\mu_0.
$$

$p=(p_++p_-)/2$、$\Delta p=p_+-p_-$、$\gamma=\Gamma_R-\Gamma_L$、$\beta=(\Gamma_R+\Gamma_L)/2$ と置きます。ここで $\gamma$ は角の二つの参照枠の差であり、第2節の規格化変更量と同一視するには参照枠の同定が必要です。$p>0$ です。$\Gamma_R=\beta+\gamma/2$、$\Gamma_L=\beta-\gamma/2$ を代入すれば、

$$
\Theta_S=\int_S(p\,\mathbb d\gamma+\Delta p\,\mathbb d\beta)d\mu_0.
$$

$q_+=Y^*q_-$ なら面積要素も等しいため $\Delta p=0$。一致条件を満たす族へポテンシャルを制限すると、この等式が恒等的に成り立ちます。

その族に接する変分では $\mathbb d\Delta p=0$ です。固定した $d\mu_0$ は場の微分を受けません。

滑らかな族とコンパクトな角のもとで積分内を微分し、$\mathbb d^2\gamma=0$ を使うと、

$$
\Theta_{S,\mathrm{match}}=\int_S p\,\mathbb d\gamma\,d\mu_0,
\qquad
\Omega_{S,\mathrm{match}}=\int_S\mathbb dp\wedge\mathbb d\gamma\,d\mu_0.
$$

同時ブーストは $\beta$ だけを変えるので、この角の2形式に対して零方向です。角の相対的な情報まで直ちに零になるわけではありません。これは原論文 v1 (3.63)–(3.64) の構造です。

有限模型で確かめます。面積 $A_\pm>0$ と一定の角 $\Gamma_R,\Gamma_L$ だけを残します。面積一致条件 $A_+=A_-=A$ を課します。

[AQG20の一定ブーストと面積の共役性](../AQG20/index.md#prop-aqg20-area-boost-pair)より、角の2形式は

$$
\Omega=\frac{1}{\kappa_G}\mathbb d A\wedge\mathbb d\gamma
$$

です。同時並進の接ベクトルを $V=\partial_{\Gamma_R}+\partial_{\Gamma_L}$ とすると、

$$
\mathbb d A(V)=0,\qquad \mathbb d\gamma(V)=1-1=0
$$

なので任意の接方向 $W$ に対して $\Omega(V,W)=0$ です。

逆にこの3次元模型で $\Omega(V,W)=0$ が全ての $W$ に対して成り立つとします。$W=\partial_A$ と選べば

$$
0=-\frac{1}{\kappa_G}\mathbb d\gamma(V)
$$

です。次に $W=\partial_{\Gamma_R}$ と選べば

$$
0=\frac{1}{\kappa_G}\mathbb d A(V)
$$

です。従って核は同時並進の1方向だけです。[可換エッジ模型の簡約](../AQG19/index.md#prop-aqg19-finite-quotient)と同じく、その方向で同一視した座標は $(A,\gamma)$ になります。

同じ向きで両側のポテンシャルを足す誤りをすると、面積一致後に $\Theta_S=2A\mathbb d\beta/\kappa_G$ となります。この場合は $\mathbb dA$ が変化できる限り同時ブーストは零方向になりません。電荷の外向きの符号は単なる記号の選択ではありません。完全な重力の簡約ではさらに内部の仕切りである角の埋め込みと残るバルクデータの関係を課すので、この角模型の二変数が独立した内部自由度として必ず残るとは結論しません。

## 4. 角座標の同時変位と相対変位

角の法線のほかに、どの角の点同士を同定するかという情報があります。固定した参照面 $S_0$、二つの切断面 $S_\pm$ を取ります。

参照面からの写像と同定写像を

$$
s:S_0\to S_+,\qquad Y:S_+\to S_-
$$

とし、負側の埋め込みを $s_-=Y\circ s$ とします。ここでは $S_0,S_+,S_-$ は固定した滑らかな面で、写像だけを変分し、すべて滑らかな微分同相とします。

角電荷密度は、接ベクトルを入力すると積分できる密度を返す線形写像として扱います。

[動く参照写像での計量変分](../AQG23/index.md#prop-aqg23-dressed-variation)と同様、滑らかな写像族 $s_\lambda,Y_\lambda$ の変分を $\delta=\partial_\lambda|_{\lambda=0}$ とします。

例えば $\delta Y(y)$ は入力 $y$ を固定して変分した $Y_\lambda(y)$ の接ベクトルです。一方、

$$
ds_x:T_xS_0\to T_{s(x)}S_+
$$

は $\lambda=0$ の写像について入力 $x$ を動かす微分です。

微分同相なので $ds_x$ は可逆で、逆微分は変分の接ベクトルを参照面に戻します。角電荷密度の評価は、その参照面上の接ベクトルに対して行います。

<a id="prop-aqg24-angular-composition"></a>

<!-- formal-statement-start -->
> **命題（角の同定写像の変分分解）**
> 滑らかな面の間の微分同相の滑らかな族 $s:S_0\to S_+$、$Y:S_+\to S_-$ を考える。場の変分を $\delta$ とし、$s_-=Y\circ s$ とする。$x\in S_0$ における逆微分による変位を次で定める。

$$
u(x)=(ds_x)^{-1}\delta s(x),\qquad
w(x)=(ds_x)^{-1}(dY_{s(x)})^{-1}\delta Y(s(x)).
$$

> このとき負側の参照面への変位は

$$
(ds_{-,x})^{-1}\delta s_-(x)=u(x)+w(x).
$$

> 外向きの角電荷密度 $J_+,J_-$ を参照面上の共変ベクトル値密度とし、以下の評価が積分可能である（例えば参照面がコンパクトで密度が滑らかである）と仮定する。両側の角ポテンシャルの評価の和を

$$
\int_{S_0}\bigl(J_+(u)+J_-(u+w)\bigr)
$$

> とすると、これは

$$
\int_{S_0}(J_++J_-)(u)+\int_{S_0}J_-(w)
$$

> である。従って共通変位の係数は外向き電荷密度の和であり、$J_++J_-=0$ の族では相対変位の項だけが残る。
<!-- formal-statement-end -->

### 証明の見取り図

合成の変分には二つの寄与があります。外側の写像そのものを変えた分と、入力位置を変えた分です。逆微分を掛けると同じ参照面のベクトルとして足せるようになります。

<!-- proof-start -->
### 証明

$x$ を固定して合成を変分すると連鎖律により

$$
\delta s_-(x)=\delta Y(s(x))+dY_{s(x)}\delta s(x).
$$

また $ds_{-,x}=dY_{s(x)}ds_x$ です。各微分は可逆なので、その逆は $(ds_x)^{-1}(dY_{s(x)})^{-1}$。これを上式に掛けると、

$$
\begin{aligned}
(ds_{-,x})^{-1}\delta s_-(x)
&=(ds_x)^{-1}(dY_{s(x)})^{-1}\delta Y(s(x))\\
&\quad +(ds_x)^{-1}\delta s(x)\\
&=w(x)+u(x).
\end{aligned}
$$

共変ベクトル値密度は接ベクトルを入力して積分可能な密度を返すため、線形性によって

$$
J_+(u)+J_-(u+w)=(J_++J_-)(u)+J_-(w)
$$

となり、積分して結論を得ます。
<!-- proof-end -->

局所の1次元模型として角ラベル $x\in\mathbb R$ に対し

$$
s(x)=x+b,\qquad Y(y)=y+c
$$

とします。両微分は1なので $u=\delta b,\ w=\delta c$ です。

角電荷を一定の数 $j_+=4,\ j_-=-4$ とした点ごとの評価は

$$
4\delta b-4(\delta b+\delta c)=-4\delta c
$$

です。両側の共通変位の係数は消えますが、相対同定の変化 $\delta c$ は係数を持ちます。

原論文 v1 (3.65)–(3.66) は、これを角の変位に適用し、相対変位の項を合併領域のポテンシャルへ含めています。境界作用の完全変分 $\mathbb d B_S$ が加わっても、[外微分の二乗は0](../../../幾何系/GEO/GEO7/index.md#thm-geo7-d-square-zero)により、その場の外微分は零です。ここで $B_S$ は境界作用に由来する滑らかな場の関数です。

相対同定を含む合併領域のポテンシャルが共通の参照面の選択から独立で、その引き戻しと完全変分だけが残る場合、2形式はその合併領域の2形式の引き戻しになります。実際、合併データを返す滑らかな写像を $\pi$ とし、滑らかな有限次元の許容変分族上で[外微分の自然性](../../../幾何系/GEO/GEO7/index.md#thm-geo7-pullback-commutes-d)と外微分の二乗が零であることを使えば、

$$
\mathbb d(\pi^*\Theta_{\rm union}+\mathbb d B_S)
=\pi^*\mathbb d\Theta_{\rm union}
$$

です。共通参照枠だけを変える接方向 $V$ は $d\pi(V)=0$ なので、任意の $W$ に対してこの2形式の評価は

$$
\mathbb d\Theta_{\rm union}(0,d\pi(W))=0
$$

となります。角ポテンシャルの係数が零であることだけで、任意のバルク項を含む2形式の核を決めることはできません。

## 5. 内部境界の消去と局所再構成

[AQG18の固定Lorentzパラメータの表面電荷](../AQG18/index.md#prop-aqg18-fixed-lorentz-charge)のような電荷は、[境界向き](../../../幾何系/GEO/GEO8/index.md#def-geo8-boundary-orientation)を指定した切断面の積分として表されます。場依存の変位の場合は [AQG23の境界電荷の議論](../AQG23/index.md) で見た電荷変分の全項を合わせる必要があります。切断面上の1個の電荷の数値が一致するだけでなく、許容変分に対して積分する形式そのものが一致することが重要です。

<a id="prop-aqg24-internal-boundary-cancel"></a>

<!-- formal-statement-start -->
> **命題（整合した内部境界積分の相殺）**
> 向き付き二領域の共通境界成分 $S_\pm$ を同定する微分同相 $Y:S_+\to S_-$ が誘導境界の向きを反転するとする。$S_\pm$ 上の滑らかなコンパクト台を持つ最高次微分形式 $\alpha_\pm$ が $Y^*\alpha_-=\alpha_+$ を満たすなら、

$$
\int_{S_+}\alpha_++\int_{S_-}\alpha_-=0.
$$

> 許容変分ごとにこの条件が成立する電荷変分や作用の内部境界項にも同じ相殺が成り立つ。
<!-- formal-statement-end -->

### 証明の見取り図

一方の積分をもう一方の座標へ戻します。向きを反転する写像なので負号が現れ、被積分形式の一致によって消えます。

<!-- proof-start -->
### 証明

まず境界の次元を $m\ge1$ とします。[最高次形式の局所積分の座標不変性](../../../幾何系/GEO/GEO8/index.md#thm-geo8-local-integral-invariance)では、正向きの座標変換の行列式は正でした。

今回は $Y$ が向きを反転するため、両側で正向きの座標を選ぶと、そのJacobian行列式は負になります。最高次形式の引き戻しの係数には符号付き行列式が掛かる一方、通常の変数変換の体積要素にはその絶対値が掛かります。

具体的に、正向き座標 $x$ と $y$ において

$$
y=Y(x),\qquad \alpha_-=h(y)\,dy^1\wedge\cdots\wedge dy^m
$$

とします。[微分形式の引き戻し](../../../幾何系/GEO/GEO7/index.md#def-geo7-pullback-form)から

$$
Y^*\alpha_-=h(Y(x))\det(DY(x))\,dx^1\wedge\cdots\wedge dx^m.
$$

$DY(x)$ は入力座標 $x$ による微分行列です。向きを反転するため、

$$
\det(DY(x))<0,\qquad |\det(DY(x))|=-\det(DY(x)).
$$

従って各座標近傍で負号が生じます。[多様体上の最高次形式の積分](../../../幾何系/GEO/GEO8/index.md#def-geo8-global-form-integral)に従い、1の分割も $Y$ で引き戻して各座標近傍の積分を足すと、

$$
\int_{S_-}\alpha_-=-\int_{S_+}Y^*\alpha_-.
$$

境界の次元が0の場合は、0形式は関数であり、積分は各点の向きの符号を掛けた値の和です。向きを反転する同定は対応する点の符号を逆にするため、同じ等式が成立します。

いずれの場合も仮定を代入すると右辺は $-\int_{S_+}\alpha_+$。従って和が零です。電荷変分の形式は、許容変分を一つ固定すれば同じ積分公式を適用できるため、任意の許容変分について結論が成り立ちます。
<!-- proof-end -->

[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)の1次元の例として、$[0,1]$ と $[1,2]$ に同じ滑らかな関数 $f$ があるとします。

$$
f(0)=2,\quad f(1)=5,\quad f(2)=7.
$$

全微分の積分の和は

$$
(5-2)+(7-5)=7-2=5.
$$

中間点の上端と下端は逆符号です。一方、第2区間の始点の値が6であれば和は $3+1=4$ となり、$7-2$ と一致しません。

原論文 v1 §3.6 では、内部の二つの切断面において、電荷変分に現れる形式

$$
\mathbb d Q_\xi-Q_{\mathbb d\xi}-i_\xi\theta
$$

を一致させることで、電荷変分を外側の境界だけに還元します。ここで $Q_\xi$ は時空変位 $\xi$ に対応する電荷2形式、$\theta$ は作用の変分に現れるポテンシャル3形式です（[Palatiniのシンプレクティックポテンシャル](../AQG16/index.md#prop-aqg16-palatini-potential)）。

$i_\xi$ は[内部積](../../../幾何系/GEO/GEO7/index.md#def-geo7-interior-product)で、3形式の第一引数へ $\xi$ を入れて2形式にします。場依存の変位については $\mathbb d\xi$ の寄与を差し引きます。電荷の積分可能性については[表面電荷の積分可能性の障害](../AQG18/index.md#prop-aqg18-charge-obstruction)と区別します。

作用の境界項についても、同じ境界処方で両側の形式が一致すれば上の命題により内部項が消えます。共通境界以外の外部境界・角はそのまま保持し、角の完全変分は第4節のように扱います。

例えば [AQG23の時間依存の簡約Hamiltonian](../AQG23/index.md#prop-aqg23-moving-reduction) の境界移動補正を考えます。$u$ は光線の媒介変数、$\rho$ は面積半径密度、$f$ は法線の規格化を表す関数です。

$\partial_u$ は角ラベルなど他の座標を固定した偏微分です。端点密度は

$$
\frac{2\partial_u\rho^2-\rho^2\partial_u f}{2\kappa_G}.
$$

共通の媒介と規格化で $\rho,f$ およびその微分が一致し、切断面の移動速度も同じなら、一方の上端と他方の下端の寄与が逆符号で相殺します。これは一般の境界変位の電荷が積分可能であることの証明ではありません。

### 古典編の総合再構成

ここまでの議論を一つの作業にまとめます。

1. 光的切断面で面積と形状を分け、光線沿いの自由データと角の初期値を選びます。[光的面積半径密度の発展式](../AQG10/index.md#prop-aqg10-radius-equation)で面積を復元します。
2. [光的接続制約の逐次積分](../AQG13/index.md#thm-aqg13-connection-ivp)で法線接続と反対側の第二基本形式を復元します。特性面の整合と正則性を確かめ、[特性初期値局所存在](../AQG14/index.md#thm-aqg14-rendall)の範囲で時空を得ます。
3. [簡約2形式の行列反転](../AQG22/index.md#prop-aqg22-matrix-inverse)を有限模型に適用し、変分の生成する変化を括弧で表します。[時間依存の簡約Hamiltonian](../AQG23/index.md#prop-aqg23-moving-reduction)で時間発展と動く参照枠の補正を扱います。
4. 重複領域では四脚と接続を第1節の条件で合わせます。角では第2節の規格化と第3・4節の外向き電荷の整合を課します。第5節の条件を満たす内部境界項が消えれば、外部境界を持つ合併領域の記述が得られます。

この手順は局所解とその整合を前提としています。任意の境界データから大域的に滑らかな真空時空を作れるという主張ではありません。光線の交差、完全な初期データの不一致、異なる時空同定や大域トポロジーは別の問題です。

例えば関数

$$
f_-(x)=0\quad(x\le0),\qquad f_+(x)=x\quad(x\ge0)
$$

は値が $x=0$ で一致しますが、左微分0、右微分1なので滑らかな関数にはなりません。さらに $f_+(x)=x^2$ に替えると一階微分も一致しますが二階微分が一致しません。

電荷の相殺はこのような微分の整合を自動的に保証しないので、重複開集合上の一致と切断面上の条件を混同しないことが大切です。

参照文献：Chandrasekaran, [An algebraic quantization of gravity from the null cone, v1](https://arxiv.org/html/2611.34924v1), §3.6 (3.60)–(3.66) および Appendix B。Donnelly–Freidel の [Local subsystems in gauge theory and gravity](https://arxiv.org/abs/1601.04744) は境界の参照枠と簡約の背景文献です。

## 6. 演習

<a id="ex-aqg24-a01"></a>

### 演習 AQG24-A1：一定ブーストで計量を比較する

- Level: A

2次元部分の四脚を $(dt,dx)$ とし、$e'_0=\cosh b\,dt+\sinh b\,dx$、$e'_1=\sinh b\,dt+\cosh b\,dx$ とする。$b$ は実定数。$-(e'_0)^2+(e'_1)^2$ を展開せよ（積は対称テンソル積の計量表記）。

<!-- solution-start -->
$dt^2$ の係数は $-\cosh^2 b+\sinh^2 b=-1$。$dx^2$ の係数は $-\sinh^2 b+\cosh^2 b=1$、交差項の係数は $-2\cosh b\sinh b+2\sinh b\cosh b=0$。従って $-dt^2+dx^2$ となる。[重複領域での四脚と接続の整合](#prop-aqg24-overlap-frame)の計量一致を成分で確認できた。
<!-- solution-end -->

<a id="ex-aqg24-a02"></a>

### 演習 AQG24-A2：法線接続の変化

- Level: A

切断面上で $\varpi=2dx-dy$、$\gamma=x^2+3y$ とする。新しい法線接続と $K^{(\ell)}=q$ の変換後を求めよ。

<!-- solution-start -->
[切断面の法線ブースト整合式](#prop-aqg24-cut-boost-match)より $d\gamma=2x\,dx+3dy$ を足すので、

$$
\varpi'=(2+2x)dx+2dy,\qquad
K^{(\ell')}=e^{x^2+3y}q.
$$

反対側の法線には逆倍率を使うため内積の規格化は変わらない。
<!-- solution-end -->

<a id="ex-aqg24-a03"></a>

### 演習 AQG24-A3：面積電荷の差

- Level: A

一定の角の模型で $\kappa_G=2$、$A_+=A_-=6$ とする。同時変位 $\delta\Gamma_R=\delta\Gamma_L=3$、次に相対変位 $\delta\Gamma_R=3,\delta\Gamma_L=1$ に対する角ポテンシャルの評価を求めよ。

<!-- solution-start -->
[AQG20の一定ブーストと面積の共役性](../AQG20/index.md#prop-aqg20-area-boost-pair)を向き付きで足すと、評価は $(6/2)(\delta\Gamma_R-\delta\Gamma_L)$。同時変位は $3(3-3)=0$、相対変位は $3(3-1)=6$ である。面積の一致が同時変位の相殺をもたらす。
<!-- solution-end -->

<a id="ex-aqg24-a04"></a>

### 演習 AQG24-A4：端点の符号

- Level: A

区間 $[0,1]$ と $[1,3]$ で同じ関数 $f(x)=x^2+1$ を使う。それぞれの $df$ の積分と和を求めよ。

<!-- solution-start -->
[一般Stokesの定理](../../../幾何系/GEO/GEO8/index.md#thm-geo8-general-stokes)を各コンパクト区間に適用する。$df=2x\,dx$ であるため、

$$
\begin{aligned}
\int_0^1 df&=f(1)-f(0)=2-1=1,\\
\int_1^3 df&=f(3)-f(1)=10-2=8.
\end{aligned}
$$

和は9で、$f(3)-f(0)=10-1=9$ と一致する。中間の $f(1)$ は上端と下端で逆向きに現れる。[整合した内部境界積分の相殺](#prop-aqg24-internal-boundary-cancel)の0次元境界の例である。
<!-- solution-end -->

<a id="ex-aqg24-b01"></a>

### 演習 AQG24-B1：位置依存の枠と平行移動

- Level: B

第1節の生成行列 $T$ に対して $L(x)=\exp(x^2T)$、$\omega_j=0$ とする。整合する $\omega_i$ を求め、$v_j=(0,1)^{\mathsf T}$ の対応する $v_i$ が平行であることを確認せよ。

<!-- solution-start -->
$T$ は定数行列なので指数の微分は $dL=2xTL\,dx$。[重複領域での四脚と接続の整合](#prop-aqg24-overlap-frame)より

$$
\omega_i=-dL L^{-1}=-2xTdx.
$$

$v_i=(\sinh(x^2),\cosh(x^2))^{\mathsf T}$ なので $dv_i=2xT v_i dx$。従って $D_iv_i=dv_i-2xTv_i dx=0$。接続を零に固定した場合には $x\ne0$ でこのベクトルの微分が零にならない。
<!-- solution-end -->

<a id="ex-aqg24-b02"></a>

### 演習 AQG24-B2：面積一致だけで十分か

- Level: B

同定後の二つの切断面で $q_+=q_-=dx^2+dy^2$、$K^{(\ell)}_+=2q_+$、$K^{(\ell)}_-=q_-$、$K^{(n)}_+=K^{(n)}_-=0$、$\varpi_+=dx,\varpi_-=0$ とする。$Y$ を恒等写像として、全ての法線ブースト整合式を満たす $\gamma$ が存在するか判定せよ。

<!-- solution-start -->
[切断面の法線ブースト整合式](#prop-aqg24-cut-boost-match)で第2基本形式の一致には $2q=e^\gamma q$ が必要である。$q(\partial_x,\partial_x)=1$ を評価すれば、

$$
2=e^\gamma,\qquad \gamma=\log 2.
$$

従って角は定数となる。反対側の第二基本形式は零同士なので一致する。一方、法線接続の条件は $dx=0+d(\log2)=0$ となり矛盾する。面積と二つの第二基本形式が整合しても接続の条件が不足している。
<!-- solution-end -->

<a id="ex-aqg24-b03"></a>

### 演習 AQG24-B3：角写像の非自明な微分

- Level: B

一次元の模型で $s(x)=ax+b$、$Y(y)=cy+d$、$a,c>0$ とする。$a,c$ を固定し、$b,d$ を変分する。$u,w$ と負側の変位を求め、$j_+=3,j_-=-3$ の点ごとの角ポテンシャルを計算せよ。

<!-- solution-start -->
[角の同定写像の変分分解](#prop-aqg24-angular-composition)で $ds_x=a$、$dY_{s(x)}=c$、$\delta s=\delta b$、$\delta Y=\delta d$ なので

$$
u=\delta b/a,\qquad w=\delta d/(ac).
$$

実際 $s_-(x)=cax+cb+d$、$\delta s_-=c\delta b+\delta d$、$ds_{-,x}=ca$ なので逆微分を掛けると $\delta b/a+\delta d/(ac)$ となる。角ポテンシャルは $3u-3(u+w)=-3\delta d/(ac)$。共通変位 $\delta b$ の寄与が消える。
<!-- solution-end -->

<a id="ex-aqg24-b04"></a>

### 演習 AQG24-B4：角の2形式の核と括弧

- Level: B

$\kappa_G>0$、$A>0$ とし、面積一致後の3変数 $(A,\Gamma_R,\Gamma_L)$ 上の2形式を $\Omega=\mathbb dA\wedge(\mathbb d\Gamma_R-\mathbb d\Gamma_L)/\kappa_G$ とする。核と、同時並進で同一視した2変数 $(\gamma,A)$ 上での $\{\gamma,A\}$ を求めよ。

<!-- solution-start -->
$V=a\partial_A+b\partial_{\Gamma_R}+c\partial_{\Gamma_L}$ とすると

$$
\Omega(V,W)=\frac{a\,\mathbb d\gamma(W)-(b-c)\mathbb dA(W)}{\kappa_G}.
$$

$W=\partial_{\Gamma_R}$ とすれば $a=0$、$W=\partial_A$ とすれば $b=c$。逆にこれらを代入すれば任意の $W$ に対して零となるため、核は $\partial_{\Gamma_R}+\partial_{\Gamma_L}$ の張る直線。

[可換エッジ模型の簡約](../AQG19/index.md#prop-aqg19-finite-quotient)と同様、商の座標は

$$
\gamma=\Gamma_R-\Gamma_L,\qquad p=A/\kappa_G>0
$$

であり、2形式は $\mathbb dp\wedge\mathbb d\gamma$ である。

[AQG22の簡約2形式の行列反転](../AQG22/index.md#prop-aqg22-matrix-inverse)を適用するため、座標順を $(\gamma,p)$ と固定する。係数行列の第 $(i,j)$ 成分は2形式を第 $i,j$ 座標ベクトルへ評価した値であり、

$$
M=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad M^{-1}=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
$$

となる。$\det M=1$ なので非退化であり、係数は定数なので閉形式である。勾配の列は $\nabla\gamma=(1,0)^{\mathsf T}$、$\nabla p=(0,1)^{\mathsf T}$ なので、

$$
\{\gamma,p\}=(1,0)M^{-1}(0,1)^{\mathsf T}=1,
\qquad \{\gamma,A\}=\kappa_G.
$$
<!-- solution-end -->

<a id="ex-aqg24-c01"></a>

### 演習 AQG24-C1：整合・電荷・再構成を分ける

- Level: C

角の同定後の座標で

$$
q_\pm=dx^2+dy^2,\quad K^{(\ell)}_-=q_-,\quad
K^{(n)}_-=2q_-,\quad \varpi_-=0
$$

とする。$\gamma=x$ のブーストで整合する $+$ 側の三つのテンソルを求めよ。

さらに角の二つの面積密度を共通の基準要素に関して $a_\pm=1$ とし、同時変分 $\delta\Gamma_R=\delta\Gamma_L=h(x,y)$ に対する角ポテンシャル密度を求めよ。

最後に、これらのデータだけで両側の真空時空解が重複開集合で一致すると結論できるか説明せよ。

<!-- solution-start -->
まず [切断面の法線ブースト整合式](#prop-aqg24-cut-boost-match)に $\gamma=x$ を入れる。

$$
K^{(\ell)}_+=e^x q_+,\qquad
K^{(n)}_+=2e^{-x}q_+,\qquad
\varpi_+=dx.
$$

内積の規格化は倍率の積が1なので維持され、誘導計量も不変である。次に [面積密度とブーストの角形式](../AQG20/index.md#prop-aqg20-area-boost-form)を両側に適用すると、向きが逆なので角ポテンシャル密度は

$$
\frac{1}{\kappa_G}(h(x,y)-h(x,y))=0.
$$

これは同時ブーストへの評価が消えることを確認しただけで、光線上での形状データの一致を確認していない。例えば二つの滑らかな関数

$$
f(v)=0,\qquad \tilde f(v)=v^2
$$

は $v=0$ の値と一階微分が一致するが、$v>0$ では一致しない。角で有限個の値を指定するだけでは光線に沿う自由データを決められない。

完全な特性初期データが一致し、[Rendallの特性初期値局所存在定理](../AQG14/index.md#thm-aqg14-rendall)の適用条件を満たして、同一の時空同定を選べる場合に限り、その局所一意性を使うことができる。その上で [重複領域での四脚と接続の整合](#prop-aqg24-overlap-frame)を確認する。与えられた三つのテンソルと電荷だけから真空解の存在や大域的な貼り合わせを結論してはいけない。
<!-- solution-end -->

## 7. まとめと量子編への接続

二つの古典領域は、重複部分の四脚・接続を変換規則に従って合わせ、切断面の幾何と法線の規格化を一致させます。外向き電荷の和が消えると角ポテンシャルの共通参照枠への評価が消えます。合併領域のポテンシャルが第4節の引き戻し条件を満たす場合には、その共通変位は全2形式の零方向になります。相対同定は残るデータとの関係を保って扱います。内部境界の積分の相殺と、滑らかな局所解の構成は異なる論証です。

これで古典編の24講を終えます。次講 AQG25 では Jackiw–Teitelboim 重力と質量なしスカラーを使い、計量が固定曲率であっても重力時計の情報が変化する具体模型を調べます。その後、古典の整合条件を量子状態と振幅の合成へどう移すかを学びます。
