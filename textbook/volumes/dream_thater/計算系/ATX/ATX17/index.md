# ATX17 scalar pullと任意角度

前講の[単調半径方向profileのプローブ](../ATX16/index.md#thm-atx16-monotone-profile)で、逆半径 $u=1/r$ に関して単調減少な温度を読み出せました。しかし温度がある範囲でだけ上がる窓を作るには、単調性を外さなければなりません。例えば $f(u)=(1-|u-2|)_+$ は $u=2$ で最大になります。$f-u$ は単調減少ですが床0で切れば全て消えます。床を下げ、読み出しの差を保つ区間の内部で乗法の引き戻しを逆にすることが解決策です。

一次資料：[同時アデール比較 G4–G5](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L6454-L6681)。

## 1. 補助床で切断する

[局所極限系](../ATX15/index.md#def-atx15-local-system)の素数を $p$、縦方向を $e$、固定sectorを $I$ とします。$T_a$ は床 $ae$ のtapです。

以下 $\mu$ は[運動量半径と容量測度](../ATX15/index.md#def-atx15-momentum-measure)で導入した測度です。$0<u\le L$ は有限測度、各逆半径の一点は零測度です（[対数密度](../ATX15/index.md#lem-atx15-log-density)）。

$c_b^*$ は床 $b$ でのスカラー $c$ による[床付き引き戻し](../ATX9/index.md#def-atx9-probe-pull)です。

[運動量profile](../ATX16/index.md#def-atx16-profile) $f$ が半径方向で、逆半径についてLipschitz条件を満たすとします。すなわちある $K\ge0$ について $|f(u)-f(v)|\le K|u-v|$ です。$H\ge\sup f$ と $L>0$ を取り、$u>L$ で $f=a$ とします。$c=p^m$ の付値 $k=m\operatorname{val}(p)\ge K$ を選べば $u<v$ に対して

$$
f(v)-kv-(f(u)-ku)\le (K-k)(v-u)\le0.
$$

従って $f-ku$ は単調減少です。$b\le a-kL$ なら $0<u\le L$ で $f-ku\ge a-ku\ge b$ です。

補助床 $b$ を使い、この有限範囲だけを読むことにします。全半径にわたって床 $a>b$ を読み出せば、小半径での測度の発散により有限容量ではなくなるからです。

<a id="def-atx17-truncated-profile"></a>

<!-- formal-statement-start -->
> **定義（切断profileのプローブ）**
>
> 局所極限系のsector $I$、補助床 $b$、幅 $L>0$ を固定する。区間 $0<u\le L$ 上の有界な単調減少関数 $v\ge b$ を、$u>L$ で $b$ に延長して得る関数を $\bar v$ とする。切断profileのプローブを

$$
\langle v\rangle_{b,L}=\mathcal W_b[\bar v]
$$

> とする。右辺は単調半径方向profileのプローブである。
<!-- formal-statement-end -->

<!-- definition-example-start: def-atx17-truncated-profile -->
**定義の確認**。$b=-4,L=4,v=-u$ とします。$-u$ は $0<u\le4$ で $-4$ 以上0以下、単調減少です。$u>4$ で $-4$ とすれば有界可測で単調減少のまま、小半径 $r<1/4$ で床に一致します。[単調profileの定理](../ATX16/index.md#thm-atx16-monotone-profile)が適用でき、容量は $\int_{0<u\le4}(4-u)d\mu$ です。
<!-- definition-example-end -->

## 2. 引き戻しを逆にする

格子の区間 $[P,Q]$ は $P\le U\le Q$ を満たすすべてのプローブ類からなります。区間同型とは両方向に順序を保つ全単射です。ここでは区間の中に単調でないprofileに相当するプローブも存在し得ることが重要です。

<a id="lem-atx17-scalar-interval"></a>

<!-- formal-statement-start -->
> **補題（scalar pullの区間同型）**
>
> 局所極限系で $a\le H,L>0$、非零スカラー $c$ の付値 $k\ge0$、補助床 $b\le a-kL$ とする。切断profileの記号を $\langle\cdot\rangle=\langle\cdot\rangle_{b,L}$ と略す。床 $b$ の引き戻しは長さ差を保つ格子同型

$$
c_b^*:[\langle a\rangle,\langle H\rangle]
\longrightarrow[\langle a-ku\rangle,\langle H-ku\rangle]
$$

> を与える。
<!-- formal-statement-end -->

### 証明の見取り図

端点は既に単調profileです。引き戻しで両端点が同じだけ下がるので、区間全体の長さ差は失われません。既習の区間同型を適用できます。

<!-- proof-start -->
### 証明

四つの切断関数は単調で床以上です。[単調profileの引き戻し](../ATX16/index.md#thm-atx16-monotone-profile)により $c_b^*\langle a\rangle=\langle a-ku\rangle$ となります。$u\le L$ では $a-ku\ge b$、外側では $\max(b,b-ku)=b$ だからです。$H$ についても $H-ku\ge a-ku\ge b$ なので同じ計算です。端点間の長さ差を容量差として計算すると、引き戻し前は

$$
\int_{0<u\le L}[(H-b)-(a-b)]d\mu
=(H-a)\mu\{0<u\le L\},
$$

引き戻し後は

$$
\int_{0<u\le L}[(H-ku-b)-(a-ku-b)]d\mu
=(H-a)\mu\{0<u\le L\}.
$$

[引き戻しの区間同型](../ATX9/index.md#lem-atx9-probe-pull-interval)をこの二端点に適用します。極限でも固定個の操作と長さ差を扱えることは[消失誤差の計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)で保証されます。従って区間全体で同型となり、長さ差も保存します。
<!-- proof-end -->

例えば $a=0,H=1,L=4,k=1,b=-4$ なら、引き戻し後の端点は $-u,1-u$ です。$f=(1-|u-2|)_+$ を使うと $f-u$ は $-u$ と $1-u$ の間にある単調関数です。補題を使えばこの関数に対応するプローブを、左側の区間へ一意に戻せます。

## 3. 非単調な半径方向profile

この逆像を $U$ とし、最後に元の床と結合して $\mathcal W_a[f]=U\vee T_a$ とします。補助床・切断幅・スカラーは自由に選んだので、構成がそれらに依存しないことを確認する必要があります。

<a id="thm-atx17-radial-profile"></a>

<!-- formal-statement-start -->
> **定理（任意の半径方向profileの実現）**
>
> 局所極限系のsector $I$ における床 $a$ の任意の半径方向profile $f$ に対し、単調半径方向の場合を拡張するプローブ $\mathcal W_a[f]$ が存在する。これは以下の性質を持つ。
>
> (1) 容量、欠損は

$$
|\mathcal W_a[f]|_a=\int(f-a)d\mu,
$$

$$
D(\mathcal W_a[g]\mid\mathcal W_a[f])=\int(g-f)_+d\mu.
$$

> (2) 結合と最大下界は点ごとの最大と最小に対応する。部分sectorへの制限は関数の制限、縦方向への平行移動は床と関数の同時平行移動に対応する。
>
> (3) $h\ge a$、非零スカラー $d$ の付値 $j\ge0$ に対し

$$
(d_a^*\mathcal W_a[f])\vee T_h
=\mathcal W_h[h\vee(f-ju)].
$$
<!-- formal-statement-end -->

### 証明の見取り図

Lipschitz関数に対して区間同型の逆像を作ります。端点間の長さ差が保存されるので、途中の点の長さ差も保存されます。その後、積分距離でLipschitz関数を可測関数へ拡張します。

<!-- proof-start -->
### 証明

**逆像の存在と選択からの独立性。** 第1節の $H,L,c,b$ を選ぶと $\langle f-ku\rangle$ は右区間内にあります。[区間同型](#lem-atx17-scalar-interval)で唯一の $U$ を取り、

$$
c_b^*U=\langle f-ku\rangle,\qquad
\mathcal W_a[f]=U\vee T_a
$$

とします。$f$ が単調なら $\langle f\rangle$ が逆像であることを[単調profileの引き戻し](../ATX16/index.md#thm-atx16-monotone-profile)で確認でき、床を $a$ に戻すと既習の構成に一致します。

補助床を別の許容床 $b'\ge b$ に変えると、$U\vee T_{b'}$ は新しい端点の間にあります。引き戻しの床変更は定義から

$$
c_{b'}^*(U\vee T_{b'})=(c_b^*U)\vee T_{b'}
$$

です（両側とも $T_{b'}(x)$ と $U(cx)$ を読む。$T_{b'}(cx)$ は床の供給で得られます）。右辺は単調profileの床変更で新しい $\langle f-ku\rangle_{b',L}$ です。逆像の一意性と $T_{b'}\le T_a$ から最終結果は同じです。

次に $H',L',m'$ をそれぞれ増やし、$k'=m'\operatorname{val}(p)$、共通床 $b\le a-k'L'$ とします。幅 $L'$ での切断を $\langle\cdot\rangle'$ と書くと $U'=U\vee\langle a\rangle'$ は新しい左区間内です。$d=p^{m'-m}$ とすれば [引き戻しの合成と結合保存](../ATX9/index.md#prop-atx9-probe-pull-contraction)で

$$
(p^{m'})_b^*U'
=d_b^*\langle f-ku\rangle\vee\langle a-k'u\rangle'.
$$

第一項は元の幅 $L$ の内部で $f-k'u$、外部で $b$ です。第二項は幅 $L'$ 内で $a-k'u$ です。$L<u\le L'$ では $f=a$ なので、最大は全幅で $f-k'u$ になります。従って右辺は $\langle f-k'u\rangle'$ です。逆像の一意性により $U'$ が新しい逆像であり、$\langle a\rangle'\le T_a$ なので $U'\vee T_a=U\vee T_a$ です。任意の二組の選択は、共通の低い床へ移し、各パラメータの最大へ増やすことで比較できます。

**長さと格子演算。** $P=\langle a\rangle,Q=\langle H\rangle$ とします。$P\le U\le Q$ に対して $T_a$ との結合は[欠損収縮](../ATX9/index.md#cor-atx9-probe-lattice-contraction)により二つの長さ差を増やしません。しかし $P\vee T_a=T_a$、$Q\vee T_a$ は高さ $H$ の単調な一段profileです。従って全長さ差は結合前後とも $(H-a)\mu\{0<u\le L\}$。二つの非負の縮小量の和が0なので各長さ差が保たれます。区間同型を使って

$$
|U\vee T_a|_a
=\ell(U)-\ell(P)
=\int_{0<u\le L}[(f-ku)-(a-ku)]d\mu.
$$

これが容量公式です。共通のパラメータを選んだ二関数 $f,g$ の最大は、右区間での結合に対応します。逆同型と最後の床との結合も結合を保存するので $\mathcal W_a[f\vee g]=\mathcal W_a[f]\vee\mathcal W_a[g]$ です。特に関数の順序がプローブの順序を含意します。最小のプローブは両者の最大下界以下ですが、[モジュラー格子の長さ等式](../ATX9/index.md#prop-atx9-probe-modular-lattice)と容量公式でその容量は最大下界の容量に一致します。比較可能な類で容量差0なら等しいため、最小も保存します。有向欠損は結合容量から第一の容量を引いて $\int(g-f)_+d\mu$ になります。制限・縦移動は端点と逆像の方程式を保つ（[sector制限](../ATX10/index.md#prop-atx10-probe-restriction-contraction)、[極限計算](../ATX11/index.md#prop-atx11-limit-probe-calculus)）ので、逆像の一意性から対応します。

**引き戻しと床変更。** $g=h\vee(f-ju)$ とし、$f,g$ に共通の $c,b,L,H$（$H\ge h$）を選びます。$V=d_b^*U\vee\langle h\rangle$ は $[\langle h\rangle,\langle H\rangle]$ に属します。実際 $d_b^*U\le d_b^*\langle H\rangle\le\langle H\rangle$ です。スカラーの積は可換です。[単調半径方向profileのプローブ](../ATX16/index.md#thm-atx16-monotone-profile)の引き戻しの式を各項に適用すると

$$
c_b^*V=d_b^*\langle f-ku\rangle\vee\langle h-ku\rangle.
$$

幅の内部では右辺の温度は $\max(b,f-ku-ju,h-ku)=g-ku$、外側では $b$。よって $V$ が $g$ の逆像です。床変更の式と $\langle h\rangle\le T_h$ より

$$
\mathcal W_h[g]=V\vee T_h
=(d_b^*U)\vee T_h
=(d_a^*\mathcal W_a[f])\vee T_h.
$$

**可測関数への拡張。** 一般の半径方向profileはある $0<u\le L$ に超過分が支えられます。この範囲での測度は有限かつLebesgue測度に絶対連続です。[容量測度](../ATX15/index.md#def-atx15-momentum-measure)の密度を角度について積分しても絶対連続性は保たれます。高さを有限段に丸め、各段の可測集合を有限個の区間の和で測度誤差任意小に近似します。これは有限Borel測度の正則性により、内側のコンパクト集合を外側の開集合の有限個の区間で覆えば得られます。区間端の跳びは狭い線形ランプで置換し、右端で床に戻せば有界Lipschitz profileです。ランプの誤差は高さの上限と端点近傍の測度の積以下で、絶対連続性で0へ行きます。従って $L^1(\mu)$ 近似列ができます。

既に得た欠損公式の両方向を足すと距離は $\int|f-g|d\mu$。近似列はコーシー列であり、[極限プローブ空間の完備性](../ATX11/index.md#thm-atx11-limit-probe-completeness)により一意の極限を持ちます。二つの近似列を交互に並べてもコーシーなので選択に依存しません。最大・最小と床付き減算は点ごとの絶対差を増やさず、制限・平行移動も積分距離に連続です。対応するプローブ演算の連続性を同定理から適用し、すべての公式を極限へ移せます。単調profileについては前講の格子式近似がLipschitz関数なので以前の構成と一致します。
<!-- proof-end -->

例えば窓 $f=2\mathbf1_{(1,3)}(u)$ を床0で実現でき、容量は $2\mu\{1<u<3\}$ です。付値1の引き戻しでは $(2-u)_+$ が $1<u<3$ に限って残るため、実際の超過範囲は $1<u<2$ になります。床を変えずに逆変換を試すと消えた範囲の情報を戻せないことが分かります。

## 4. 角度も自由にする

角度によって読み出し地点の温度が変わる場合、各小sectorで温度を近似し接合します。ここでの接合は単なる積分の分割ではなく、[プローブの角度接合](../ATX10/index.md#thm-atx10-probe-angular-product)による実際の類の構成です。

<a id="thm-atx17-profile"></a>

<!-- formal-statement-start -->
> **定理（任意角度のprofileのプローブ）**
>
> 局所極限系のsector $I$ における床 $a$ の任意の運動量profile $f$ に対し、半径方向の場合を拡張した $\mathcal W_a[f]\ge T_a$ が存在する。ほとんど至る所の一致で同一視する。任意の同じ床のprofile $f,g$ に対して

$$
|\mathcal W_a[f]|_a=\int(f-a)d\mu,\qquad
D(\mathcal W_a[g]\mid\mathcal W_a[f])=\int(g-f)_+d\mu.
$$

> 結合と最大下界は点ごとの最大と最小に対応し、部分sectorへの制限と縦移動は関数の制限と床を含む平行移動に対応する。$h\ge a$、付値 $k\ge0$ の非零スカラー $c$ に対して

$$
(c_a^*\mathcal W_a[f])\vee T_h
=\mathcal W_h[h\vee(f-k/r)].
$$

> 任意の地点 $B$ と $s>0$ のqueryは

$$
Q_a(B,s)=\mathcal W_a[a\vee(n'\cdot B-s/r)].
$$
<!-- formal-statement-end -->

### 証明の見取り図

有限角度分割で前節の構成を接合し、矩形の単関数で近似します。一般地点のqueryは各小sectorにおける縦queryの上下界で挟みます。

<!-- proof-start -->
### 証明

有限分割の各片 $J$ に半径方向profile $f_J$ を取る。共通の上限温度 $H$ を選べば、[半径方向profileの床変更](#thm-atx17-radial-profile)で全ての $\mathcal W_a[f_J]\le T_H$ です。[角度接合の直積分解](../ATX10/index.md#thm-atx10-probe-angular-product)でこれらを接合できます。分割を細かくしても各制限が一致するので接合の一意性で同じ類です。角度加法性と前節の公式を各片に適用して、容量・欠損・格子演算・床変更・引き戻し・縦移動の式を得ます。

一般の $f$ では超過の台を $I\times(0,L]$ に含めます。この範囲の測度は有限です。角度区間と逆半径区間の積からなる矩形の有限和はBorel集合を生成する代数をなします。有限測度の下でその代数から測度誤差任意小に近似できる集合族は、補集合と可算和に閉じます。可算和ではまず有限和で測度誤差を小さくし、その有限個を個別に近似すればよいからです。従って全Borel集合、さらに完備化した可測集合を近似できます。$f-a$ を高さで有限段に丸め、各段の集合を矩形で近似し、角度の端点を全て使って共通分割を作ると、各角度片で半径方向の関数が得られます。丸め誤差は刻み幅と範囲の測度の積以下、集合近似誤差は各段の高さ差と対称差測度の積の和以下です。よって積分距離で任意に近づけます。

距離公式と[完備性](../ATX11/index.md#thm-atx11-limit-probe-completeness)を使って前節と同じコーシー列の議論を適用します。各有限分割について先に局所極限系で接合を構成しているため、分割数を精度添字に合わせて増やす必要はありません。連続性により公式は一般のprofileに成立します。

最後に $n'$ はコンパクトなsector上で連続です。各角度片 $J$ で $b_J^-=\min_J n'\cdot B$、$b_J^+=\max_J n'\cdot B$ を取ると[queryの演算則](../ATX15/index.md#prop-atx15-query-rules)の地点比較から

$$
Q_a(b_J^-e,s)\le Q_a(B,s)|_J
\le Q_a(b_J^+e,s).
$$

両端は縦queryなので[単調profileの定理](../ATX16/index.md#thm-atx16-monotone-profile)で対応する関数が分かります。接合して全sector上の上下界にします。分割の最大角度幅を0へ近づけると $b_J^\pm$ は $n'\cdot B$ に一様収束します。全ての超過は $0<u\le L$ に含まれるよう $L>\max(0,\sup_I n'\cdot B-a)/s$ を取れます。床との最大は1-Lipschitzなので積分距離は一様誤差とこの有限測度の積以下です。上下界は同じプローブへ収束し、順序の閉性で中央もその類に一致します。
<!-- proof-end -->

例えば $e=(0,1)$、$B=(1,2)$ なら $n'=(t,1)$ に対し地点の温度は $t+2$ です。$t\in[-1,1]$、$s=1,a=0$ なら $f=(t+2-u)_+$。角度を固定しなくても読み出しの容量をこの関数の積分で求められます。

次講では二つの温度関数を単に最大にするのではなく、値の積に供給されるprofileを運動量の分割から決めます。ここでの運動量は前講で導入した半径・方向の座標を指します。

## 演習

<a id="ex-atx17-a01"></a>

### ATX17-A01

- Level: A

**問題**

$a=0,f=(1-|u-2|)_+$ とする。$k=1,L=4,b=-4$ で $f-u$ が単調か、補助床以上かを確認してください。

<!-- solution-start -->
**詳細解答**

$0<u\le1$ では $-u$、$1<u\le2$ では $(u-1)-u=-1$、$2<u\le3$ では $(3-u)-u=3-2u$、$3<u\le4$ では $-u$ です。境界値は順に $-1,-1,-3$ で下がるか一定です。全域で $f-u\ge-u\ge-4$。従って[切断profile](#def-atx17-truncated-profile)の条件を満たします。床0なら全域で $f-u\le0$ となり超過が消えます。
<!-- solution-end -->

<a id="ex-atx17-a02"></a>

### ATX17-A02

- Level: A

**問題**

$a=1,H=4,L=2,k=3$ の区間同型に使える最大の補助床と端点間の容量差を求めてください。

<!-- solution-start -->
**詳細解答**

条件 $b\le a-kL=1-6=-5$ より最大は $-5$。[区間同型](#lem-atx17-scalar-interval)の左端点は幅内で1と4、右端点は $1-3u,4-3u$ です。両差は3なので長さ差は $3\mu\{0<u\le2\}$。
<!-- solution-end -->

<a id="ex-atx17-a03"></a>

### ATX17-A03

- Level: A

**問題**

床0の窓 $f=3\mathbf1_{(1,4)}(u)$ を付値2で引き戻す。新profileと容量を求めてください。

<!-- solution-start -->
**詳細解答**

[半径方向profileの実現](#thm-atx17-radial-profile)より $g=\max(0,f-2u)$。窓内では $3-2u>0$ が $u<3/2$ に相当し、窓外は零です。従って $g=(3-2u)\mathbf1_{(1,3/2)}$、容量は $\int_{1<u<3/2}(3-2u)d\mu$ です。
<!-- solution-end -->

<a id="ex-atx17-a04"></a>

### ATX17-A04

- Level: A

**問題**

$e=(0,1),n'=(t,1),B=(2,1),s=2,a=0$ とする。$t=-1,0,1$ でqueryの超過が正となる $u$ を求めてください。

<!-- solution-start -->
**詳細解答**

[任意角度の定理](#thm-atx17-profile)から $f=(2t+1-2u)_+$。$t=-1$ では切片 $-1$ なので空、$t=0$ では $0<u<1/2$、$t=1$ では $0<u<3/2$ です。いずれも $u>0$ で評価しました。
<!-- solution-end -->

<a id="ex-atx17-b01"></a>

### ATX17-B01

- Level: B

**問題**

$a=0,H=2,L=3,k=2,b=-6$ とし、$f=(2-|2u-3|)_+$ を取る。$f-ku$ の単調性と上下端点との比較を示してください。

<!-- solution-start -->
**詳細解答**

傾きは区分ごとに $0,2,-2,0$ で絶対値は高々2なので $f(v)-f(u)\le2(v-u)$。よって $f-2u$ は単調減少です。また $0\le f\le2$ から $-2u\le f-2u\le2-2u$。$u\le3$ なら $-2u\ge-6$。$u>3$ では $f=0$ なので[区間同型](#lem-atx17-scalar-interval)の逆像を使えます。
<!-- solution-end -->

<a id="ex-atx17-b02"></a>

### ATX17-B02

- Level: B

**問題**

床0で $f=2\mathbf1_{(1,3)},g=3\mathbf1_{(2,4)}$ とする。$m_i=\mu\{i<u<i+1\}$（$i=1,2,3$）として結合容量、最大下界容量、両欠損を求めてください。

<!-- solution-start -->
**詳細解答**

各区間の $(f,g)$ は $(2,0),(2,3),(0,3)$。[任意の半径方向profile](#thm-atx17-radial-profile)により結合容量は $2m_1+3m_2+3m_3$、最大下界は $2m_2$。$D(G\mid F)$ は差の正部分が $0,1,3$ なので $m_2+3m_3$、逆向きは $2m_1$。容量の和は両者とも $2m_1+5m_2+3m_3$ です。
<!-- solution-end -->

<a id="ex-atx17-b03"></a>

### ATX17-B03

- Level: B

**問題**

角度片 $J$ で $n'\cdot B$ の最大と最小の差が $\epsilon$ 以下とする。queryの上下界の距離を評価してください。

<!-- solution-start -->
**詳細解答**

[一般地点のquery](#thm-atx17-profile)の証明で上下のprofileは $a\vee(b^\pm-su)$。最大関数の1-Lipschitz性からその差は $\epsilon$ 以下です。$L>\max(0,b^+-a)/s$ なら $u>L$ で両方が床。従って距離は $\epsilon\mu(J\times(0,L])$ 以下です。角度幅を小さくすると連続性で $\epsilon$ を小さくでき、全sectorにわたる共通 $L$ で合計も0へ行きます。
<!-- solution-end -->

<a id="ex-atx17-c01"></a>

### ATX17-C01

- Level: C

**問題**

二つの角度片 $J_1,J_2$ で床0のprofile $f$ をそれぞれ $3\mathbf1_{(1,3)}$、$2\mathbf1_{(2,4)}$ とする。存在を示し、付値1の引き戻し後、床を1へ上げたprofileと容量を求めてください。また、元の床0での引き戻しと床上昇の順を交換できるか確認してください。

<!-- solution-start -->
**詳細解答**

各片の関数は有界可測で $u>4$ で床に一致します。[任意の半径方向profileの実現](#thm-atx17-radial-profile)を使い、[角度接合](../ATX10/index.md#thm-atx10-probe-angular-product)で全体に接合できます。

[任意角度のprofileのプローブ](#thm-atx17-profile)より変換は $1\vee(f-u)$。$J_1$ の窓内では $3-u>1$ が $1<u<2$ に相当し、超過は $2-u$ です。

$J_2$ の窓内では $2-u<1$ なので超過なし。窓外でも床1です。従って容量は

$$
\int_{J_1\times(1,2)}(2-u)d\mu
$$

です。床上昇を先に行うと $1\vee f$。その床で引き戻すと

$$
1\vee((1\vee f)-u)
=1\vee(1-u)\vee(f-u)
=1\vee(f-u)
$$

となります。最後の等式は $1-u\le1$ から従います。床付き変換であり、無条件の逆演算ではないことに注意してください。
<!-- solution-end -->
