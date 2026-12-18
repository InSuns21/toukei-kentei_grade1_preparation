# AQG26 JT量子化・貼り合わせの反例

[AQG25の固定角のdilatonモードと時計運動量の変化](../AQG25/index.md#prop-aqg25-clock-momentum-shift)では、両角のdilatonと物質場を固定しても時計 $U>0$ の共役運動量 $p_U$ が残りました。時計を一定範囲内に制限すると、波動関数の変数の範囲も有限になります。しかし、その範囲内で変えられる波動関数の数まで有限になるのでしょうか。

本講では [Chandrasekaran, arXiv:2611.34924v1, §2.2](https://arxiv.org/abs/2611.34924v1) の比較模型を再構成します。角の電荷を固定し、時計と物質の自由度が分離する表現を採用します。状態の貼り合わせを内積として計算し、有限幅から有限次元性を導く推論が失敗する機構を示します。

## 1. 光線の物質データと時計の分離

[前講の境界ポテンシャルと時計運動量の計算](../AQG25/index.md#prop-aqg25-clock-momentum-shift)を踏まえ、一次作用から得た境界ポテンシャルを、左・右光線と中央の初期切断面に分けます。左右光線はそれぞれ切断面から角に向かって $v\in[\epsilon,1]$ でラベルを付け、$\varphi_i(v)$（$i=L,R$）をその上の実スカラー場とします。$v=2|\lambda|/w$ なので、幅を変えてもラベルの区間は変わりません。中央の切断面は固定ラベル $x$ で表し、物質の初期値と共役運動量密度を $\varphi_0(x),\pi_\varphi(x)$ とします。光線と切断面の接続点では物質値と枠を一致させます。

物質項 $-(*d\varphi)\delta\varphi$ を評価します。$\delta$ は時空微分 $d$ とは異なり、解の族での微分です。向きを $d\tau\wedge d\sigma$ とし、計量の体積形式を $\epsilon_g=L^2\sec^2\sigma\,d\tau\wedge d\sigma$ とします。1形式 $\alpha,\beta$ に対するHodge作用素の条件は $\alpha\wedge *\beta=g^{-1}(\alpha,\beta)\epsilon_g$ です。座標余枠の逆計量成分は $g^{\tau\tau}=-\cos^2\sigma/L^2$、$g^{\sigma\sigma}=\cos^2\sigma/L^2$、$g^{\tau\sigma}=0$ です。例えば $*d\tau=A\,d\tau+B\,d\sigma$ と書くと、$\alpha=d\tau$ の条件は $B=-1$、$\alpha=d\sigma$ の条件は $A=0$ を与えます。同じ二条件を $*d\sigma$ に課すと $A=-1,B=0$ となるので

$$
*d\tau=-d\sigma,\qquad *d\sigma=-d\tau
$$

です。右光線では $d\tau=d\sigma$ なので $-*d\varphi=(\partial_\tau\varphi+\partial_\sigma\varphi)d\sigma=d\varphi$。左光線では $d\tau=-d\sigma$ なので $-*d\varphi=-d\varphi$ です。積分曲線は左角から右角へ向かうので、左光線の積分方向は $v$ の減少方向です。従って左右とも $\int_\epsilon^1\partial_v\varphi_i\,\delta\varphi_i\,dv$ となります。中央切断面では $-*d\varphi=\partial_\tau\varphi\,d\sigma$ なので、固定ラベルで $\pi_\varphi\,dx=\partial_\tau\varphi\,d\sigma$ と表せます（切断面は $\tau$ 一定）。

角の向きを含めたブースト変数を $\Gamma_i$、電荷を $K_i=\Phi(S_i)$ とします。$p_U$ は前講の時計運動量で、$\delta U$ の係数です。$\hbar>0$ は量子化で用いるPlanck定数を $2\pi$ で割った定数です。光線上のプライムは固定した光線ラベル $v$ に関する微分、$\varphi_i'=d\varphi_i/dv$ を表します。論文の式(2.7)の簡約表示を

$$
\Theta=p_U\delta U+\sum_{i=L,R}
\int_\epsilon^1\varphi_i'\delta\varphi_i\,dv
+\int_{\Sigma_0}\pi_\varphi\delta\varphi_0\,dx
+\sum_{i=L,R}K_i\delta\Gamma_i
$$

と取ります。前講では $p_U$ の差を具体的に計算しました。ここではこの表示を採用するセクターに限定し、接続条件を保って変分します。$\delta$ は解の族での微分です。$\Omega=\delta\Theta$ を取ると、固定 $K_i$ で角の項 $\delta K_i\wedge\delta\Gamma_i$ が消えます。時計の項は $\delta p_U\wedge\delta U$ であり、物質の項には $U,p_U$ の微分がありません。角電荷固定と物質データ固定は別の制限です。

[AQG22の固定背景の平滑化括弧](../AQG22/index.md#prop-aqg22-smeared-brackets)と同じく、関数で平均化した観測量のHamiltonベクトルを求めます。ただしここでは電流を扱い、AQG22の端点条件を流用せず、接続点を動かさない変分で直接計算します。$C_c^\infty(I)$ は開区間 $I$ の内部にコンパクトな台を持つ滑らかな関数の空間です。

内部に支持を持つ滑らかな実関数 $f$ で物質の微分を平均化した量を

$$
j_i(f)=\int_\epsilon^1 f(v)\varphi_i'(v)\,dv
$$

とします。点での値を直接括弧に入れる代わりに、この積分を使えば端点での変分を避けて計算できます。

観測量 $F$ の変分 $\delta F[Z]$ は変分 $Z$ に沿う方向微分です。Hamiltonベクトル $X_F$ は、[AQG22の2形式の反転](../AQG22/index.md#prop-aqg22-matrix-inverse)と同じ符号で、全ての許容変分 $Z$ に対して

$$
\Omega(X_F,Z)=-\delta F[Z]
$$

を満たすベクトルです。括弧は $\{F,G\}=\delta F[X_G]=X_GF$ です。

$\iota_{X_F}\Omega$ は2形式の第一引数に $X_F$ を入れた1形式を表します。$\delta_{ij}$ は $i=j$ なら1、それ以外なら0のKroneckerのデルタで、解空間の微分 $\delta$ とは別の記号です。

<a id="prop-aqg26-jt-current-bracket"></a>

<!-- formal-statement-start -->
> **命題（JT光線電流の括弧）**
> 光線の物質2形式 $\Omega_i=\int_\epsilon^1\delta\varphi_i'\wedge\delta\varphi_i\,dv$ と、$\Omega(X_F,Z)=-\delta F[Z]$（全ての許容変分 $Z$）、$\{F,G\}=\delta F[X_G]$ の規約を使う。$f,g$ は開区間 $(\epsilon,1)$ にコンパクトな支持を持つ滑らかな実関数とする。このとき

$$
\{j_i(f),j_j(g)\}=\frac{\delta_{ij}}2\int_\epsilon^1 f g'\,dv.
$$
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

光線 $i$ での2形式を変分 $X,Z$ に評価すると

$$
\Omega_i(X,Z)=\int_\epsilon^1(X'Z-Z'X)\,dv.
$$

$f$ の支持が内部にあるので $X=f/2$ と置いても端点の接続条件を変えません。部分積分の境界項 $[fZ]_\epsilon^1$ は零なので

$$
\Omega_i(f/2,Z)
=\tfrac12\int_\epsilon^1(f'Z-fZ')\,dv
=-\int_\epsilon^1 fZ'\,dv.
$$

一方、$j_i(f)$ の定義を $\varphi_i+\eta Z$ に代入して実パラメータ $\eta$ で微分すると $\delta j_i(f)[Z]=\int_\epsilon^1 fZ'\,dv$ です。従って $\Omega_i(f/2,Z)=-\delta j_i(f)[Z]$ となり、$X_{j_i(f)}=f/2$ がHamiltonベクトルの条件を満たします。他の光線、時計、中央切断面には作用しません。よって $X_{j_j(g)}j_i(f)=\delta_{ij}\int f g'/2$ です。部分積分により $\int f g'=-\int f'g$ なので反対称性も確かめられます。
<!-- proof-end -->

例えば $g=(v-v_0)f$、$f$ は零でない内部支持関数とすると $\int f g'=\int f^2+\int(v-v_0)ff'=\tfrac12\int f^2$。従って同じ光線の括弧は $\tfrac14\int f^2>0$ です。異なる光線なら零です。

量子化ではこの括弧を $i\hbar$ 倍した交換関係を課します。これは [QM8の共通不変領域上の正準交換関係](../../../解析系/QM/QM8/index.md#def-qm8-ccr-common-domain)と同じく、非有界作用素の積を共通定義域で考える条件です。ここでは論文が選ぶ物質の表現を仮定し、無限自由度に対する表現の一意性は仮定しません。

物質の一つの定数方向 $\delta\varphi_i=\delta\varphi_0=\delta q$ にポテンシャルを評価すると、その共役係数は

$$
p_q=\int_{\Sigma_0}\pi_\varphi\,dx
+\sum_{i=L,R}[\varphi_i(1)-\varphi_i(\epsilon)].
$$

光線と切断面の端点で値が整合するため、一様な定数方向は三つではなく一つです。独立な正準対を選んだGaussian表現の物質空間を $\mathcal H_\varphi$ とします。以下で必要なのは、これが零でないHilbert空間であることと、時計の変数と独立に選ばれていることです。

## 2. 時計の量子化と有限区間への制限

時計の測定値は正なので、時計の波動関数は $L^2((0,\infty),dU)$ で表します。$L^2$ の元は平方可積分関数をほとんど至る所の一致で同一視したものです。時計の値を測る作用素は $U$ を掛ける作用素です。正の半直線では、負の側へ平行移動する操作は全域で可逆ではありません。そのため、全実線の運動量をそのまま自己共役作用素として仮定しません。

角電荷を固定した表現で、時計と物質の積を

$$
\mathcal H_\Sigma=L^2((0,\infty),dU)\otimes\mathcal H_\varphi
$$

とします。複素内積は第一引数で共役線形、第二引数で線形とします。積状態 $h\otimes\xi$ と $k\otimes\eta$ の内積は $\langle h,k\rangle\langle\xi,\eta\rangle$ とし、有限和を完備化します。これは論文の式(2.13)の表現選択であり、ここから全てのJT境界条件で同じ表現が成立するとは結論しません。

有界作用素 $P$ が $P^2=P$ かつ $P^*=P$ を満たすとき直交射影です。$P^*$ は内積に関する随伴です。時計の上限を $\ell>0$ とし、$U\in(0,\ell)$ だけを許す操作を考えます。指示関数 $\mathbf1_{(0,\ell)}(U)$ は区間内で1、区間外で0です。これは波動関数を有限個の係数に置き換える操作ではなく、区間外を零にする操作です。

<a id="prop-aqg26-clock-projection"></a>

<!-- formal-statement-start -->
> **命題（時計区間の射影と状態空間）**
> 上記の積Hilbert空間で $P_\ell$ を時計変数に指示関数 $\mathbf1_{(0,\ell)}$ を掛ける作用素とする。$P_\ell$ は直交射影で、その像は

$$
\mathcal H_\ell\simeq L^2((0,\ell),dU)\otimes\mathcal H_\varphi
$$

> である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

積状態に対して $\|P_\ell(h\otimes\xi)\|^2=\int_0^\ell|h|^2\,dU\,\|\xi\|^2\leq\|h\otimes\xi\|^2$ です。有限和の物質ベクトルが張る部分空間の正規直交基底を $e_1,\ldots,e_d$ とし、有限和を $a=\sum_{j=1}^d h_j\otimes e_j$ と書き直します。積内積の定義と $\langle e_j,e_k\rangle=\delta_{jk}$ から

$$
\|P_\ell a\|^2=\sum_{j=1}^d\int_0^\ell |h_j|^2\,dU
\leq\sum_{j=1}^d\int_0^\infty |h_j|^2\,dU=\|a\|^2.
$$

従って完備化に有界に延長します。指示関数は実数値なので内積の左右どちらに掛けても同じであり、二乗しても変わりません。稠密な有限和上で確かめたこれらの等式は有界性によって全空間へ延長されます。従って $P_\ell^*=P_\ell$、$P_\ell^2=P_\ell$ です。区間内の関数を零延長すれば等長に像へ写り、逆に像の関数は区間外で零なので制限写像で元に戻ります。
<!-- proof-end -->

例えば $h(U)=\mathbf1_{(0,2\ell)}(U)/\sqrt{2\ell}$ は規格化されています。射影後のノルム二乗は $\ell/(2\ell)=1/2$。射影後の状態を規格化するにはさらに $\sqrt2$ を掛けます。確率が $1/2$ であることと、残る状態空間の次元は別の量です。

## 3. 時計確率が同じ直交状態

時計の確率分布は波動関数の絶対値から計算します。積状態を物質空間に値を取る関数 $U\mapsto h(U)\xi$ と同一視します。その時計確率密度は物質空間のノルム二乗 $\|h(U)\xi\|_\varphi^2$ です。位相を変更しても分布は変わりません。そこで同じ確率分布を持ち、互いの内積が零になる状態を構成します。

<a id="thm-aqg26-phase-orthogonal"></a>

<!-- formal-statement-start -->
> **定理（有限時計区間の同一確率直交族）**
> $\ell>0$、$h\in C_c^\infty((0,\ell))$、$\int_0^\ell|h|^2\,dU=1$ とし、$\xi\in\mathcal H_\varphi$ を単位ベクトルとする。$F(U)=\int_0^U|h(v)|^2\,dv$ と置く。各整数 $n$ に対して

$$
\Psi_n(U)=h(U)e^{2\pi i nF(U)}\xi
$$

> と定めると、全ての $\Psi_n$ の時計確率分布と物質状態は同じで、$\langle\Psi_m,\Psi_n\rangle=\delta_{mn}$（$m=n$ で1、それ以外で0）である。従って $\mathcal H_\ell$ は無限次元である。
<!-- formal-statement-end -->

### 証明の見取り図

位相の絶対値は1です。内積には位相差だけが残ります。$F'=|h|^2$ を使って積分を直接計算します。$h$ が零の区間があっても逆関数を作る必要はありません。

<!-- proof-start -->
### 証明

全ての $n$ で $\|\Psi_n(U)\|_\varphi^2=|h(U)|^2$、$\|\xi\|=1$ なので規格化されます。$k=n-m$ とすると

$$
\langle\Psi_m,\Psi_n\rangle
=\int_0^\ell F'(U)e^{2\pi i kF(U)}\,dU.
$$

$k=0$ なら $F(\ell)-F(0)=1$。$k\ne0$ なら連鎖律から

$$
\frac{d}{dU}\frac{e^{2\pi i kF(U)}}{2\pi i k}
=F'(U)e^{2\pi i kF(U)}.
$$

従って内積は $(e^{2\pi i k}-1)/(2\pi i k)=0$ です。有限次元 $d$ の内積空間では非零の直交ベクトルは高々 $d$ 個です。実際、線形結合が零なら各ベクトルとの内積を取って全係数が零になり、直交族は線形独立です。任意の有限個数の $\Psi_n$ が線形独立なので空間は無限次元です。
<!-- proof-end -->

より簡単な直接例は $h=1/\sqrt{\ell}$（区間内のみ）です。この場合は $F(U)=U/\ell$、$\Psi_n=\ell^{-1/2}e^{2\pi i nU/\ell}\xi$。滑らかなコンパクト支持という仮定は端点での微分を扱う次節のために使います。この直接例の零延長をそのまま次節の微分作用素へ入れてはいけません。

## 4. 位相を区別する観測と定義域

正の変数の伸縮 $U\mapsto e^tU$ は全半直線を保ちます。時計Hilbert空間で

$$
(V_t h)(U)=e^{t/2}h(e^tU)
$$

とすると、$v=e^tU$ の変数変換によりノルムを保存し、二つの実パラメータ $t,s$ で伸縮を合成すると

$$
(V_tV_s h)(U)=e^{(t+s)/2}h(e^{t+s}U)
$$

となるので $V_tV_s=V_{t+s}$、$V_0=I$、$V_t^{-1}=V_{-t}$ です。強連続とは各 $h$ について $\|V_t h-h\|_2\to0$ となることです。まず $h\in C_c^\infty((0,\infty))$ なら、$|t|\leq1$ で $V_t h$ の台は共通の有限区間に入り、絶対値は一様に有界です。点ごとに $V_t h\to h$ なので[Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)でノルム収束します。一般の $h$ を同じテスト関数空間の $h_0$ で近似し、

$$
\|V_t h-h\|_2\leq2\|h-h_0\|_2+\|V_t h_0-h_0\|_2
$$

と評価すると稠密性から全空間で強連続です。群性によって任意の $t$ でも連続になります。[QM7のStoneの定理](../../../解析系/QM/QM7/index.md#thm-qm7-stone)を群 $t\mapsto V_{-t}$ に適用すると $V_{-t}=e^{-itD/\hbar}$ です。すなわち $V_t=e^{itD/\hbar}$ と書く自己共役生成作用素はテスト関数上で

$$
Dh=-i\hbar(Uh'+\tfrac12 h)
$$

です。ここで $h'=dh/dU$ であり、$V_t h$ の $t$ 微分は $U$ を固定します。連鎖律から

$$
\left.\partial_t(V_t h)(U)\right|_{t=0}
=h(U)/2+Uh'(U).
$$

差商は $t$ が0に近い範囲で共通コンパクト台を持ち、$h$ と $h'$ の有界性から一様に有界です。[Lebesgueの優収束定理](../../../解析系/F0/F0-00D2B/index.md#thm-f0-00d2b-01)によりこの点ごとの微分は $L^2$ の強微分でもあります。[Stoneの定理](../../../解析系/QM/QM7/index.md#thm-qm7-stone)の生成作用素の関係を適用でき、テスト関数が $D$ の定義域に属することも分かります。

$1/2$ はノルム保存因子 $e^{t/2}$ の微分から生じます。$D$ は全半直線での伸縮の生成作用素です。有限区間への射影は一般に伸縮と可換ではありません。

<a id="prop-aqg26-dilation-phase"></a>

<!-- formal-statement-start -->
> **命題（位相直交族の伸縮生成作用素の期待値）**
> [有限時計区間の同一確率直交族](#thm-aqg26-phase-orthogonal)の滑らかな $h$ と $\Psi_n$ を全半直線へ零延長し、$D=-i\hbar(U\partial_U+1/2)$ を時計部分に作用させる。このとき

$$
\langle\Psi_n,D\Psi_n\rangle-
\langle\Psi_0,D\Psi_0\rangle
=2\pi n\hbar\int_0^\ell U|h(U)|^4\,dU.
$$

> 積分は正で有限なので、異なる $n$ は異なる期待値を持つ。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

$h$ は区間内部にコンパクトな支持を持つので、零延長後も滑らかで $D$ の定義域に属します。$D$ の積の微分を評価すると

$$
D(he^{2\pi inF})
=e^{2\pi inF}Dh+2\pi n\hbar U F'h e^{2\pi inF}.
$$

$\Psi_n$ との内積では位相が相殺され、第一項は $n=0$ の期待値に等しく、第二項は $2\pi n\hbar\int U F'|h|^2$ となります。$F'=|h|^2$ を代入して結論です。$h$ は連続で非零の点を持つのでその近傍で $U|h|^4>0$、コンパクト支持で有界なので積分は有限です。
<!-- proof-end -->

この期待値は全空間の生成作用素を使って計算しています。$P_\ell DP_\ell$ が有限区間上で自己共役であることは主張していません。時計の値と物質状態が同じでも、時計の共役方向に情報が残っていることが分かります。

## 5. 貼り合わせと有限トレースの失敗

[AQG24の整合した内部境界積分の相殺](../AQG24/index.md#prop-aqg24-internal-boundary-cancel)と同様に、JTの二つの空間区間を接合する角では外向きの向きが逆になります。この接合の式では、両側のブーストを共通の法線枠で比較するため、向きを含めた第1節の角変数とは区別して $\gamma_R=\Gamma_R,\ \gamma_L=-\Gamma_L$ と書きます。角のdilatonを一致させて $K_L=K_R=K$ とすると、二つの角の寄与は $K\delta\gamma_R-K\delta\gamma_L$ です。共通ブースト $\delta\gamma_R=\delta\gamma_L$ では零ですが、相対角 $\gamma_R-\gamma_L$ の変分は残ります。これは空間的接合の条件であって、時計波動関数の位相を一つに固定する条件ではありません。

時間方向の接合では、一方の境界状態を他方の境界状態と内積で合わせます。二状態 $a,b$ のテンソル積の有限和近似に現れる物質ベクトル全体は可算個です。その閉線形包は可分なので、そこで有限または可算の正規直交基底 $(e_j)$ を取れます。物質空間全体の可分性は必要ありません。境界の状態を $a(U)=\sum_j a_j(U)e_j$、$b(U)=\sum_j b_j(U)e_j$ と書けば

$$
\langle a,P_\ell b\rangle
=\sum_j\int_0^\ell\overline{a_j(U)}b_j(U)\,dU.
$$

有限和から始め、各状態のノルムの二乗が $\sum_j\|a_j\|_2^2$、$\sum_j\|b_j\|_2^2$ であることを用います。各積分の絶対値は $\|a_j\|_2\|b_j\|_2$ 以下、その和は Cauchy–Schwarzの不等式で $\|a\|\|b\|$ 以下なので、級数の絶対収束を確認できます。[同一確率直交族](#thm-aqg26-phase-orthogonal)では物質の内積が1、時計の内積が $\delta_{mn}$ となります。個々の内積が有限であることは、全ての対角要素を足すトレースが有限であることを意味しません。

[QINF2の密度演算子](../../../応用系/QINF/QINF2/index.md#def-qinf2-ensemble-density)で用いた正値条件は、有限次元では全てのベクトルに対する二次形式の非負性でした。ここでは同じ条件を無限次元の有界自己共役作用素 $W$ に課します。すなわち全ての $z$ について

$$
\langle z,Wz\rangle\geq0
$$

が成立する正作用素を扱います。有限次元の場合と異なり、トレースの有限性や規格化は仮定しません。そのトレースは有限正規直交族 $(z_j)$ に対して

$$
\operatorname{Tr}W=\sup_{(z_j)}\sum_j\langle z_j,Wz_j\rangle
$$

と定めます。上限は無限大でも構いません。

等長線形写像 $A$ とは、全ての状態 $z$ で $\|Az\|=\|z\|$ を満たす写像です。固定角電荷の半回転を重み $b=\exp[-\pi(K_L+K_R)/\hbar]$ として扱い、その後の時間発展 $A$ が等長であるという論文の条件付き計算を再現します。準備写像を $C=bA$、時間反転との接合を $W=C^*C$ とします。

<a id="thm-aqg26-gluing-trace"></a>

<!-- formal-statement-start -->
> **定理（固定角重みの貼り合わせトレースの発散）**
> $K_L,K_R$ を有限実数、$\hbar>0$ とする。$A$ は $\mathcal H_\ell$ から別のHilbert空間への等長線形写像とする。準備写像とその貼り合わせを

$$
C=\exp[-\pi(K_L+K_R)/\hbar]A,\qquad W=C^*C
$$

> と置く。このとき $W$ は $\mathcal H_\ell$ 上の正作用素であり、

$$
\operatorname{Tr}W=\infty
$$

> である。
<!-- formal-statement-end -->

<!-- proof-start -->
### 証明

等長性を $x+y$ と $x-y$ に適用し、ノルム二乗の差を展開すると

$$
4\operatorname{Re}\langle Ax,Ay\rangle
=4\operatorname{Re}\langle x,y\rangle
$$

です。さらに $y$ を $iy$ に取り替えて同じ等式を用いると虚部も一致します。従って $\langle Ax,Ay\rangle=\langle x,y\rangle$ です。随伴の定義により $A^*A=I$（$I$ は恒等作用素）となります。また $\langle z,C^*Cz\rangle=\|Cz\|^2\geq0$ で正作用素です。重みは実数なので

$$
W=e^{-2\pi(K_L+K_R)/\hbar}I.
$$

係数を $\rho>0$ とします。[同一確率直交族](#thm-aqg26-phase-orthogonal)の任意の $N$ 個を正規直交族に取ると

$$
\sum_{n=1}^{N}\langle\Psi_n,W\Psi_n\rangle=N\rho.
$$

$N$ に上限がないのでトレースの上限は無限大です。$\rho$ はどれほど小さくても正ですから、$W$ に有限の正の定数を掛けてもトレースを1にすることはできません。
<!-- proof-end -->

例えば $\rho=1/100$ でも、1万個の直交状態の寄与だけで100です。重みが小さいことは無限個の同じ重みの総和を収束させません。反対に、各状態の重みが異なる正作用素では有限トレースを持つ場合があります。

## 6. 何が反例になっているか

有界作用素全体の代数を $\mathcal B(\mathcal H_\ell)$ と記すと、これは無限次元Hilbert空間上の完全作用素代数（Type Iの無限次元の例）です。中心（代数の全要素と可換な要素の集合）はスカラー倍の恒等作用素だけです。

実際、単位ベクトル $e$ への階数1射影を $P_e z=e\langle e,z\rangle$ とします。中心の作用素 $T$ は $P_e$ と可換であり、$Te=TP_ee=P_eTe=e\langle e,Te\rangle$ なので $Te$ は $e$ に平行です。独立な単位ベクトル $e,f$ に対応する固有値を $\alpha,\beta$ とします。$e+f$ も固有ベクトルなので、ある $\gamma$ に対し

$$
T(e+f)=\alpha e+\beta f=\gamma(e+f)
$$

が成立します。線形独立性により三つの固有値は一致します。よって中心の作用素はスカラー倍の恒等作用素です。

論文はこの全代数が時計と物質の観測量から生成されることを主張します（付録C.3）。生成性の詳細は後続の表現・因子の構成で検討します。本講の無限次元性とトレース発散の証明は、その生成性を仮定せず成立します。

四次元真空重力では [AQG10の真空でのせん断と時計の積分表示](../AQG10/index.md#thm-aqg10-clock-integral)により、せん断が面積と時計の関係を変化させます。JTでは時計の制限が物質部分の制限に直結せず、時計自身にも位相自由度が残ります。この違いは四次元の議論で別の仮定や証明が必要となる理由です。四次元の有限次元性そのものは、これらの古典的関係だけからは導けません。

## 7. 演習

<a id="ex-aqg26-a01"></a>
### 演習 AQG26-A1：電流の反対称性
- Level: A
- 問題: $f,g\in C_c^\infty((\epsilon,1))$ とし、[JT光線電流の括弧](#prop-aqg26-jt-current-bracket)の右辺が反対称であることを示せ。

<!-- solution-start -->
**詳細解答。** $(fg)'=f'g+fg'$ を積分すると境界値は零なので $\int fg'=-\int f'g=-\int gf'$ です。従って同じ光線では括弧を交換すると符号が変わり、異なる光線では両方零です。特に $\{j_i(f),j_i(f)\}=\frac14[f^2]_\epsilon^1=0$。
<!-- solution-end -->

<a id="ex-aqg26-a02"></a>
### 演習 AQG26-A2：区間射影の確率
- Level: A
- 問題: $h(U)=\sqrt{2}e^{-U}$、$U>0$ とする。ノルムと、上限 $\ell=\log 2$ への射影後のノルム二乗を求めよ。

<!-- solution-start -->
**詳細解答。** [時計区間の射影](#prop-aqg26-clock-projection)を用います。全区間の積分は $\int_0^\infty2e^{-2U}\,dU=[-e^{-2U}]_0^\infty=1$。射影後は $[-e^{-2U}]_0^{\log2}=1-1/4=3/4$ です。規格化した射影後の状態は $2P_\ell h/\sqrt3$ です。
<!-- solution-end -->

<a id="ex-aqg26-a03"></a>
### 演習 AQG26-A3：有限区間の位相
- Level: A
- 問題: $h(U)=1/\sqrt\ell$ を区間 $(0,\ell)$ 上で取り、位相 $e^{2\pi i nU/\ell}$ を掛けた状態の $n=0,2$ の内積を求めよ。

<!-- solution-start -->
**詳細解答。** 内積は $\ell^{-1}\int_0^\ell e^{4\pi iU/\ell}dU=(e^{4\pi i}-1)/(4\pi i)=0$ です。各状態のノルム二乗は $\ell^{-1}\int_0^\ell1\,dU=1$。時計の確率密度はともに $1/\ell$ です。
<!-- solution-end -->

<a id="ex-aqg26-a04"></a>
### 演習 AQG26-A4：角の向き
- Level: A
- 問題: 第5節と同じ向きの規約で、角の寄与が $K_R\delta\gamma_R-K_L\delta\gamma_L$ であるとき、$K_R=K_L=3$ とする。共通変分 $(2,2)$ と相対変分 $(2,-1)$（順序は右、左）への評価を求めよ。

<!-- solution-start -->
**詳細解答。** 共通変分では $3\cdot2-3\cdot2=0$。相対変分では $3\cdot2-3(-1)=9$。同じ電荷を課すと消えるのは共通方向であって、全ての角の変分ではありません。
<!-- solution-end -->

<a id="ex-aqg26-b01"></a>
### 演習 AQG26-B1：伸縮の生成作用素
- Level: B
- 問題: $V_t h=e^{t/2}h(e^tU)$ がノルムを保存することと、滑らかなコンパクト支持関数上で $(\hbar/i)\partial_t V_t|_{t=0}=D$ となることを示せ。

<!-- solution-start -->
**詳細解答。** $\|V_t h\|^2=\int_0^\infty e^t|h(e^tU)|^2\,dU$。$v=e^tU$、$dv=e^t dU$ と置くと $\|h\|^2$ です。微分すると $\partial_t V_t h=\frac12e^{t/2}h(e^tU)+e^{t/2}e^tUh'(e^tU)$。$t=0$ で $h/2+Uh'$。$\hbar/i=-i\hbar$ を掛けると $D$ です。
<!-- solution-end -->

<a id="ex-aqg26-b02"></a>
### 演習 AQG26-B2：確率と相対位相
- Level: B
- 問題: [同一確率直交族](#thm-aqg26-phase-orthogonal)で $\chi=(\Psi_0+\Psi_1)/\sqrt2$ を作る。時計の確率密度とノルムを求めよ。

<!-- solution-start -->
**詳細解答。** 時計部分は $h(1+e^{2\pi iF})/\sqrt2$ です。絶対値二乗は $|h|^2(2+2\cos(2\pi F))/2=|h|^2(1+\cos(2\pi F))$。ノルム二乗は $1+\int_0^\ell F'\cos(2\pi F)\,dU=1+[\sin(2\pi F)/(2\pi)]_0^\ell=1$。各状態単独の時計分布は同じでも、その重ね合わせの分布には相対位相が現れます。
<!-- solution-end -->

<a id="ex-aqg26-b03"></a>
### 演習 AQG26-B3：収束する重みとの比較
- Level: B
- 問題: 正規直交基底 $(z_n)_{n\ge1}$ 上で $Wz_n=2^{-n}z_n$ とする。トレースを求め、一定重みの作用素と比較せよ。

<!-- solution-start -->
**詳細解答。** 各重みは正で $\sum_{n=1}^N2^{-n}=1-2^{-N}$。任意の有限正規直交族 $(v_j)$ について

$$
\sum_j\langle v_j,Wv_j\rangle
=\sum_n2^{-n}\sum_j|\langle z_n,v_j\rangle|^2
\leq\sum_n2^{-n}=1.
$$

最後は、固定した $n$ について $z_n$ を有限族 $(v_j)$ の張る空間へ直交射影したベクトルのノルム二乗が

$$
\sum_j|\langle z_n,v_j\rangle|^2\leq\|z_n\|^2=1
$$

となることを用いました。基底の先頭 $N$ 個を取ると上限に近付くのでトレースは1です。一定重み $\rho>0$ では先頭 $N$ 個だけで $N\rho$ となり、収束しません。無限次元であることだけから全ての正作用素のトレースが発散するとは言えません。
<!-- solution-end -->

<a id="ex-aqg26-c01"></a>
### 演習 AQG26-C1：有限幅でも有限状態数とは限らない
- Level: C
- 問題: $\ell,\hbar>0$、有限の角電荷 $K_L,K_R$、固定した物質単位ベクトル $\xi$ を取る。任意の $N\ge1$ に対して、同じ時計分布で互いに直交する $N$ 状態を作れ。その状態を伸縮生成作用素の期待値で区別できること、等長な時間発展と固定角重みを用いた貼り合わせトレースが発散することを示せ。

<!-- solution-start -->
**詳細解答。** 零でない滑らかな実関数 $h_0$ を $(\ell/4,3\ell/4)$ 内にコンパクトに支持させ、$h=h_0/\|h_0\|_2$ とします。$F(U)=\int_0^U|h(v)|^2\,dv$、$\Psi_n=he^{2\pi inF}\xi$、$1\le n\le N$ とすれば、区間外で零なので全て時計射影の像です。密度は $|h|^2$。内積は [同一確率直交族](#thm-aqg26-phase-orthogonal)の計算通り、$m\ne n$ では $[e^{2\pi i(n-m)F}/(2\pi i(n-m))]_0^\ell=0$、$m=n$ では1です。

[伸縮生成作用素の期待値](#prop-aqg26-dilation-phase)により、二状態の期待値の差は

$$
2\pi(n-m)\hbar J,\qquad J=\int_0^\ell U|h(U)|^4\,dU>0
$$

です。従って異なる整数は異なる期待値になります。

最後に [固定角重みの貼り合わせ](#thm-aqg26-gluing-trace)を適用し、$C=e^{-\pi(K_L+K_R)/\hbar}A$ と置きます。等長性 $A^*A=I$ から

$$
W=C^*C=e^{-2\pi(K_L+K_R)/\hbar}I
$$

を得ます。この $N$ 状態の対角和は

$$
N e^{-2\pi(K_L+K_R)/\hbar}
$$

です。$N$ は任意で係数は一定の正数なので上限は無限大です。

有限時計幅・固定角電荷・固定物質状態の三条件を全て満たしていますが、時計位相の制限は置いていない点が反例の機構です。
<!-- solution-end -->

次講では、状態空間を先に一つ選ぶのではなく、作用の源変形を通じて観測量同士の関係を指定する方法を学びます。
