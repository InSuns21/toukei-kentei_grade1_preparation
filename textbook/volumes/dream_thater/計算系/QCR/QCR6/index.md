# QCR6 情報整合とprivacy amplification

基底照合の後、AliceとBobの列には誤りが残り得ます。さらに [量子条件付き最小エントロピー](../QCR5/index.md#def-qcr5-min) が正でも、その列をそのまま鍵として使えるとは限りません。本講は二つの処理を分けます。まず公開通信で列の不一致を減らし、次に短い列へ写してEveの情報との相関を減らします。いずれも認証済みの公開通信を仮定し、公開値はEveが全て知るとします。

全ての系は正の有限次元、対数の底は2です。[トレース距離](../../../応用系/QINF/QINF11/index.md#def-qinf11-trace-distance)を $T$、[有限次元トレースノルム](../../../応用系/QINF/QINF10/index.md#def-qinf10-trace-norm)を $\|\cdot\|_1$ と書きます。

$$
T(\rho,\sigma)=\|\rho-\sigma\|_1/2.
$$

$A\le B$ は $B-A$ が半正定値であること、$I_E$ は系 $E$ の恒等作用素、$\dagger$ は随伴を表します。

## 1. 情報整合：不一致を直すための公開通信

例えば2ビット列の不一致を調べたいなら、パリティ（2を法とする和）を伝えると、不一致が奇数個か偶数個かを調べられます。位置までは分かりません。しかし伝えた値はEveにも分かります。そこで公開した全メッセージを一つの古典変数 $C$ として記録します。

Aliceの値 $X=x$ と記録 $C=c$ の組を古典ラベルとすれば、[古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state) を使えます。$(x,c)$ の確率を $p(x,c)$、その条件下のEveの密度演算子を $\rho_E^{x,c}$ とし、非正規化ブロックを $A_{x,c}=p(x,c)\rho_E^{x,c}$ と書きます。確率0の組ではブロックを0とします。

<a id="def-qcr6-reconcile"></a>

<!-- formal-statement-start -->
> **定義（情報整合の公開記録）**
>
> Aliceの有限値の列 $X$、Bobの有限値の列 $Y$ とEveの量子系 $E$ を考える。情報整合は認証済み公開通信を使い、Bobが推定列 $\widehat X$ を得る処理である。公開記録 $C$ は全公開メッセージを含む有限値の古典レジスタとする。処理後の正規化された状態で $X,C,E$ の周辺状態を

$$
\rho_{XCE}=\sum_{x,c}|x,c\rangle\langle x,c|\otimes A_{x,c}
$$

> と書く。各 $A_{x,c}$ は非負でトレースの総和は1である。訂正誤り確率は $\Pr(\widehat X\ne X)$ とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-qcr6-reconcile -->
**定義の確認**：$X$ を公平な2ビット列、$Y$ を高々1ビットだけ異なる列とし、Aliceが列全体を送るとします。Bobは受け取った列をそのまま $\widehat X$ とするので誤り確率は0です。

公開記録は $C=X$ とします。Eveの条件付き状態が常に $\rho_E$ なら、各入力は確率 $1/4$ で、同時確率と非正規化ブロックは次のようになります。

$$
p(x,c)=
\begin{cases}
1/4 & (c=x),\\
0 & (c\ne x),
\end{cases}
\qquad A_{x,c}=p(x,c)\rho_E.
$$

非零の4ブロックは非負で各トレースが $1/4$、総トレースは1です。確実に一致しても秘密性は全て失われます。
<!-- definition-example-end -->

より短く整合する例として、3ビット列で誤りが高々1箇所なら、Aliceが $x_1+x_3,\ x_2+x_3$ の2ビットを公開します。Bobが自分の列から計算した値との差は、誤りなしなら00、1番目なら10、2番目なら01、3番目なら11です。差が異なるので誤り位置を直せます。誤りが2箇所の場合は異なる誤り配置の差が一致し得るため、この保証はありません。

<a id="thm-qcr6-leakage"></a>

<!-- formal-statement-start -->
> **定理（有限公開記録の最小エントロピー損失）**
>
> 有限の [古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state) $\rho_{XCE}$ を考える。$X,C$ はともに古典レジスタで、$E$ は量子系とし、古典記録 $C$ が高々 $L\ge1$ 個の値を取るとする。公開前の比較対象を $X,E$ の周辺状態とすると

$$
H_{\min}(X|EC)\ge H_{\min}(X|E)-\log_2 L.
$$

> 条件付き最小エントロピーは [量子条件付き最小エントロピー](../QCR5/index.md#def-qcr5-min) の意味である。
<!-- formal-statement-end -->

### 証明の見取り図

公開値ごとに選べる測定を、公開値を知らない場合には全候補について平均した測定にします。実際の公開値に対応する項が必ず残るため、成功率の増加は候補数倍以下です。

<!-- proof-start -->
### 証明

$C$ の値の集合を $\mathcal C$、その個数を $L_0\le L$ とします。公開後のEveの測定は $C=c$ ごとの [POVM](../../../応用系/QINF/QINF5/index.md#def-qinf5-povm) $(M_x^c)_x$ と表せます。

実際、$CE$ 上で回答 $x$ を表す測定効果を $N_x$ と置き、次の圧縮を考えます。

$$
M_x^c=(\langle c|\otimes I_E)N_x(|c\rangle\otimes I_E).
$$

任意の $v$ に対して

$$
\langle v|M_x^c|v\rangle=\langle c,v|N_x|c,v\rangle\ge0
$$

であり、$\sum_xN_x=I_{CE}$ から $\sum_xM_x^c=I_E$ です。

[量子情報付き推測確率](../QCR5/index.md#def-qcr5-guess) の目的関数は

$$
\sum_x\operatorname{Tr}\left[N_x
\left(\sum_c|c\rangle\langle c|\otimes A_{x,c}\right)\right]
=\sum_{x,c}\operatorname{Tr}(M_x^c A_{x,c})
$$

となるので非対角部分は寄与しません。逆に $N_x=\sum_c |c\rangle\langle c|\otimes M_x^c$ とすれば、各ブロックの非負性と完全性から $CE$ 上の測定を構成できます。

公開前のブロックは $A_x=\sum_c A_{x,c}$ です。平均測定

$$
\overline M_x=\frac1{L_0}\sum_c M_x^c
$$

は非負で $\sum_x\overline M_x=I_E$ です。その成功率は

$$
\sum_x\operatorname{Tr}(\overline M_x A_x)
=\frac1{L_0}\sum_{x,c,d}
\operatorname{Tr}(M_x^c A_{x,d}).
$$

各項は非負です。$c=d$ の項だけを残すと、右辺は $\frac1{L_0}\sum_{x,c}\operatorname{Tr}(M_x^c A_{x,c})$ 以上です。公開後の最適測定を選べば

$$
p_{\rm g}(X|E)\ge p_{\rm g}(X|EC)/L_0.
$$

[最小エントロピーの推測確率表示](../QCR5/index.md#thm-qcr5-guess) を用いて負の対数を取ると結論が従います。
<!-- proof-end -->

固定長 $r$ ビットの全記録なら $L\le2^r$ なので失う量は高々 $r$ ビットです。可変長なら長さも情報を含みます。例えば長さ0から $r$ までの全列を許せば候補は $2^{r+1}-1$ 個で、単に最大長だけを引くことは一般に正しくありません。中止や受理のフラグも公開記録に含めます。

この定理は同じ全体状態の周辺状態との比較です。途中でEveの量子系に新しい信号が届く場合や、受理した試行だけを正規化する場合には、その追加の情報や条件付けを別途扱う必要があります。

## 2. 短い鍵に変換する

[MCR3の2-universal ハッシュ族](../../MCR/MCR3/index.md#def-mcr3-two-universal) では、異なる入力の衝突確率が出力集合の逆数以下になるよう写像を抽選しました。

例えば長さ $n$ の2進列に、各成分が独立公平な $\ell\times n$ のランダム行列を掛けます（演算は2を法とします）。異なる入力の差 $v$ には $v_i=1$ となる座標 $i$ があり、行の他の成分を固定しても第 $i$ 成分を変えると内積が反転します。

従って各行との積は公平ビットで、独立な $\ell$ 行が全て0になる確率は $2^{-\ell}$ です。

短い鍵を作るときは、写像を選ぶ乱数（種）を公開しても出力がEveにとって一様に近くなることを要求します。近さは [トレース距離](../../../応用系/QINF/QINF11/index.md#def-qinf11-trace-distance) で測ります。

<a id="def-qcr6-amplification"></a>

<!-- formal-statement-start -->
> **定義（秘密性増幅）**
>
> 有限の [古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state) $\rho_{XE}$ と、有限非空な種の集合 $\mathcal F$ で添字付けした写像 $h_f:\mathcal X\to\{0,1\}^{\ell}$ を取る。種 $F$ は一様で $XE$ と独立に選ぶ。鍵 $K=h_F(X)$ を出力する処理を秘密性増幅（privacy amplification）とする。理想鍵状態を $\tau_K=2^{-\ell}I_K$ とし、秘密性の距離を

$$
\delta=\frac12\|\rho_{KFE}-\tau_K\otimes\rho_{FE}\|_1
$$

> とする。$\ell$ は非負整数である。
<!-- formal-statement-end -->

<!-- definition-example-start: def-qcr6-amplification -->
**定義の確認**：$X$ が一様な2ビット列でEveから独立とし、$h_f(x)=x_1+f$（2を法とする）、$F$ は独立公平ビットとします。各 $f$ を固定しても出力0と1は等確率で、$\rho_{KFE}=\tau_K\otimes\rho_{FE}$、距離は0です。この例は秘密性の定義を確認するもので、異なる2入力の先頭ビットが同じなら常に衝突するため2-universal 条件は満たしません。
<!-- definition-example-end -->

この距離は種を捨てて評価するのではありません。Eveが種を読んだ後に測定を選ぶ場合も含む評価です。[トレース距離の測定特徴づけ](../../../応用系/QINF/QINF11/index.md#thm-qinf11-operational-distance) により任意の二値判定の確率差が高々 $\delta$ となります。

## 3. 量子メモリがある場合の抽出

ここからは $E$ が古典的な記録ではなく、互いに非可換な条件付き量子状態を持つ場合も扱います。古典版の衝突確率に相当するものを行列の二乗のトレースで作ることが鍵になります。

<a id="thm-qcr6-leftover"></a>

<!-- formal-statement-start -->
> **定理（量子情報付き leftover hash lemma）**
>
> 有限の正規化された [古典量子状態](../../../応用系/QINF/QINF21/index.md#def-qinf21-cq-state) $\rho_{XE}$ と、一様な独立の種を用いる [秘密性増幅](#def-qcr6-amplification) を考える。写像族は [2-universal ハッシュ族](../../MCR/MCR3/index.md#def-mcr3-two-universal) であるとする。$k=H_{\min}(X|E)$ とすれば

$$
\delta\le \frac12\sqrt{2^{\ell-k}}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

最小エントロピーを実現する行列を使って、各量子ブロックの二乗和を抑えます。種について平均したとき、異なる入力の交差項は2-universal 条件によって非正の係数を持ちます。最後に二乗和から [有限次元トレースノルム](../../../応用系/QINF/QINF10/index.md#def-qinf10-trace-norm) へ移ります。

<!-- proof-start -->
### 証明

$m=2^{-k}$、$M=2^\ell$ と書きます。[条件付き最小エントロピーの定義](../QCR5/index.md#def-qcr5-min) から密度演算子 $\sigma$ が存在して全ての $x$ で $A_x\le m\sigma$ です。

$\sigma$ の核に属する $v$ について $0\le\langle v|A_x|v\rangle\le0$ なので $\sqrt{A_x}v=0$、従って $A_xv=0$。全ブロックは $\sigma$ の台（正の固有値の空間）に載ります。以下の逆べきはこの台に制限します。

$\sigma$ の台上で正の固有値を $s_a$、対応する正規直交固有ベクトルを $|a\rangle$ とします。実数 $r$ に対し

$$
\sigma^r=\sum_a s_a^r|a\rangle\langle a|
$$

とし、以下の恒等作用素もこの台上のものです。$T_x=\sigma^{-1/4}A_x\sigma^{-1/4}$ と置きます。任意の $v$ に対して

$$
\langle v|T_x|v\rangle
=\langle \sigma^{-1/4}v|A_x|\sigma^{-1/4}v\rangle\ge0
$$

なので非負です。トレースの巡回性と $\sigma^{-1/2}A_x\sigma^{-1/2}\le mI$ より

$$
\operatorname{Tr}T_x^2
=\operatorname{Tr}(A_x\sigma^{-1/2}A_x\sigma^{-1/2})
\le m\operatorname{Tr}A_x.
$$

最後は非負作用素 $A_x$ と $mI-\sigma^{-1/2}A_x\sigma^{-1/2}$ の積のトレースが非負であることです。全ての $x$ で足すと $\sum_x\operatorname{Tr}T_x^2\le m$ になります。

種 $f$ を固定し、出力 $j\in\{0,1\}^\ell$ の非正規化ブロックと理想との差を

$$
D_{f,j}=\sum_{x:h_f(x)=j}A_x-\frac{\rho_E}{M}
$$

とします。$\mathbf1_{h_f(x)=j}$ は条件が真なら1、偽なら0となる指示関数です。$B_{f,j}=\sigma^{-1/4}D_{f,j}\sigma^{-1/4}$ とおくと

$$
B_{f,j}=\sum_x
\left(\mathbf1_{h_f(x)=j}-\frac1M\right)T_x.
$$

自己共役 $D_{f,j}$ の符号作用素 $U$ を、正固有空間で $+1$、負で $-1$、核で0とします。すると $\|D_{f,j}\|_1=\operatorname{Tr}(UD_{f,j})$。[有限次元トレースノルム](../../../応用系/QINF/QINF10/index.md#def-qinf10-trace-norm) の固有値表示です。

$D_{f,j}=\sigma^{1/4}B_{f,j}\sigma^{1/4}$ なので、トレースの巡回性から

$$
\operatorname{Tr}(UD_{f,j})
=\operatorname{Tr}[(\sigma^{1/4}U\sigma^{1/4})B_{f,j}]
$$

です。両因子は自己共役です。行列成分に[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)を適用すると

$$
\|D_{f,j}\|_1^2
\le\operatorname{Tr}[(\sigma^{1/4}U\sigma^{1/4})^2]
\operatorname{Tr}B_{f,j}^2.
$$

$\sigma$ の固有値を $s_a$ とすると第一因子は $\sum_{a,b}\sqrt{s_as_b}|U_{ab}|^2$ です。$\sqrt{s_as_b}\le(s_a+s_b)/2$ と $U^\dagger U=UU^\dagger\le I$ により各行・各列の絶対値二乗和は1以下です。よって第一因子は

$$
\sum_{a,b}\frac{s_a+s_b}{2}|U_{ab}|^2
\le\sum_a s_a=1.
$$

従って $\|D_{f,j}\|_1\le\sqrt{\operatorname{Tr}B_{f,j}^2}$ です。

次に二乗和を展開します。$\mathbb E_F$ と $\Pr_F$ は入力を固定し、独立一様な種 $F$ だけについて平均・確率を取る記号です。固定した $x,y$ について $j$ の係数の積を足すと

$$
\sum_j(\mathbf1_{h_f(x)=j}-1/M)
(\mathbf1_{h_f(y)=j}-1/M)
=\mathbf1_{h_f(x)=h_f(y)}-1/M.
$$

これは二つの一次の和が各1、定数項の和が $1/M$ であるためです。従って

$$
\mathbb E_F\sum_j\operatorname{Tr}B_{F,j}^2
=\sum_{x,y}
(\Pr_F[h_F(x)=h_F(y)]-1/M)
\operatorname{Tr}(T_xT_y).
$$

$x=y$ の係数は $1-1/M$、$x\ne y$ の係数は2-universal 条件から非正です。$\operatorname{Tr}(T_xT_y)\ge0$ なので後者を除いて上界を得ます。

$$
\mathbb E_F\sum_j\operatorname{Tr}B_{F,j}^2
\le(1-1/M)\sum_x\operatorname{Tr}T_x^2
\le m.
$$

種は独立一様なので、鍵と種の直交ブロックごとの差の [有限次元トレースノルム](../../../応用系/QINF/QINF10/index.md#def-qinf10-trace-norm) は $\mathbb E_F\sum_j\|D_{F,j}\|_1$ です（ブロックごとに固有値を集めます）。出力と種についてそれぞれ[Cauchy–Schwarz不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-cauchy-schwarz)を適用し、

$$
2\delta\le\mathbb E_F\sum_j
\sqrt{\operatorname{Tr}B_{F,j}^2}
\le\sqrt{M\,\mathbb E_F\sum_j\operatorname{Tr}B_{F,j}^2}
\le\sqrt{Mm}.
$$

最後に $M=2^\ell,m=2^{-k}$ を代入します。
<!-- proof-end -->

古典状態の場合もこの結果に含まれます。Eveが入力を全て知るなら $k=0$ であり、正の鍵長について有用な上界は得られません。逆に $k=100$、鍵長 $\ell=80$ なら $\delta\le 2^{-11}$。目標 $\varepsilon>0$ に対しては

$$
\ell\le k-2\log_2(1/(2\varepsilon))
$$

と選べばよいことが分かります（右辺が負なら、この上界から正の鍵長は保証されません）。

## 4. 近似状態と有限鍵

有限標本では、誤り検査から得た推定値が真の状態を正確に特徴づけるとは限りません。少しだけ近い状態で大きな最小エントロピーが保証できる場合、実状態での距離も評価できます。ここでは正規化状態同士のトレース距離による直接の評価を示します。

<a id="thm-qcr6-smoothing"></a>

<!-- formal-statement-start -->
> **定理（近似状態からの有限鍵評価）**
>
> 同じ有限レジスタ $XE$ 上の正規化古典量子状態 $\rho,\widetilde\rho$ が $T(\rho,\widetilde\rho)\le\eta$ を満たすとする。$\widetilde\rho$ の [量子条件付き最小エントロピー](../QCR5/index.md#def-qcr5-min) $H_{\min}(X|E)_{\widetilde\rho}$ が $k$ ビット以上であるとする。両者に同じ独立一様な種と2-universal ハッシュを適用すると、実状態 $\rho$ の秘密性の距離は

$$
\delta_\rho\le2\eta+\frac12\sqrt{2^{\ell-k}}.
$$
<!-- formal-statement-end -->

### 証明の見取り図

実際の出力を近似状態の出力に取り替え、そこから近似状態の理想鍵、最後に実状態の理想鍵へ移ります。両端の差は同じ処理を施しても増えません。

<!-- proof-start -->
### 証明

ハッシュと独立種の追加は両状態に対して同一の量子チャネルです。古典ブロックを読み取り、独立乱数を付け、決定的な写像で出力ラベルを書き換える操作だからです。具体的に、入力ラベル $x$ を読み取って鍵と種のラベル $(h_f(x),f)$ を出力する作用素を

$$
V_{f,x}=\frac{|h_f(x),f\rangle\langle x|\otimes I_E}{\sqrt{|\mathcal F|}}
$$

と置くと、出力は $\sum_{f,x}V_{f,x}\rho V_{f,x}^\dagger$ です。各作用素について

$$
V_{f,x}^\dagger V_{f,x}=|x\rangle\langle x|\otimes I_E/|\mathcal F|
$$

なので総和は $I_{XE}$ となります。[Kraus表示からの完全正値性とトレース保存条件](../../../応用系/QINF/QINF7/index.md#thm-qinf7-kraus-cptp) により、この写像は量子チャネルです。

[トレース距離のデータ処理不等式](../../../応用系/QINF/QINF11/index.md#thm-qinf11-trace-contractivity) により出力状態の距離は $\eta$ 以下です。さらに鍵を部分トレースしても距離は $\eta$ 以下で、一様鍵を付けても増えません。実際、$M=2^\ell$ とし、差 $V$ の固有値を $v_i$ とすると、$\tau_K\otimes V$ の固有値は $v_i/M$ が各 $M$ 個ずつ現れます。

$$
\|\tau_K\otimes V\|_1
=\sum_i M|v_i/M|=\sum_i|v_i|=\|V\|_1.
$$

三角不等式を使うと

$$
\begin{aligned}
\delta_\rho
&\le T(\rho_{KFE},\widetilde\rho_{KFE})\\
&\quad+T(\widetilde\rho_{KFE},\tau_K\otimes\widetilde\rho_{FE})\\
&\quad+T(\tau_K\otimes\widetilde\rho_{FE},\tau_K\otimes\rho_{FE}).
\end{aligned}
$$

第一・第三項は $\eta$ 以下、第二項は [量子情報付き leftover hash lemma](#thm-qcr6-leftover) により $\frac12\sqrt{2^{\ell-k}}$ 以下です。和を取って主張を得ます。
<!-- proof-end -->

より一般の平滑化最小エントロピーは、距離で定めた近傍の状態にわたって最小エントロピーを最大化する考え方です。精製距離や非正規化状態を用いる標準的な定式化では距離の定義と誤差係数を合わせて使う必要があります。[Tomamichelらの量子ハッシュ補題](https://arxiv.org/abs/1002.2436) を参照できます。

例えば公開前の下界が $k_0=200$、全公開記録が40ビットなら、[公開記録の損失](#thm-qcr6-leakage) により $k\ge160$。80ビットの鍵ならハッシュの距離は $2^{-41}$ 以下です。ここで $k_0$ 自体が有限標本の評価によるなら、その失敗確率や状態間の距離を別途加える必要があります。

漸近的な議論では独立同分布の仮定などの下で、長さ $n$ 当たりの平滑化エントロピーが極限のエントロピー率に近づく定理を使えます。しかし有限の $n$ ではこの極限をそのまま鍵長に代入することはできません。誤り訂正の失敗確率、標本検査の誤差、公開通信、抽出誤差を別々に計上します。次講では中止を含むプロトコル全体について、鍵の一致と秘密性を組み合わせます。

## 演習

<a id="qcr6-a01"></a>
### QCR6-A01 公開パリティ
- Level: A

Aliceの列が101、Bobの列が100である。Aliceが3ビットの排他的論理和を送るとBobは何を知るか。記録の値の個数による漏洩量を評価せよ。

<!-- solution-start -->
**詳細解答**

Aliceの和は $1+0+1=0$（2を法とする）、Bobの和は $1+0+0=1$ なので不一致を検出できます。パリティだけではどの位置かは特定できません。記録は0または1で、[公開記録の損失](#thm-qcr6-leakage) により損失は高々 $\log_2 2=1$ ビットです。
<!-- solution-end -->

<a id="qcr6-a02"></a>
### QCR6-A02 公開記録の個数
- Level: A

古典量子状態の条件付き最小エントロピーが40ビットであり、公開記録が固定長12ビットである。公開後の下界を求めよ。

<!-- solution-start -->
**詳細解答**

記録の値は高々 $2^{12}$ 通りです。[公開記録の損失](#thm-qcr6-leakage) へ $L=2^{12}$ を代入すると $H_{\min}(X|EC)\ge40-\log_2(2^{12})=28$ ビットです。
<!-- solution-end -->

<a id="qcr6-a03"></a>
### QCR6-A03 鍵長の決定
- Level: A

公開後の最小エントロピー下界が $k=80$、目標距離が $2^{-11}$ とする。量子ハッシュ補題による最大の整数鍵長を求めよ。

<!-- solution-start -->
**詳細解答**

[量子情報付き leftover hash lemma](#thm-qcr6-leftover) より、保証された上界を目標以下にするには $\frac12 2^{(\ell-80)/2}\le2^{-11}$ とします。両辺の底2の対数を取ると $-1+(\ell-80)/2\le-11$、従って $\ell\le60$。最大は60ビットです。
<!-- solution-end -->

<a id="qcr6-a04"></a>
### QCR6-A04 線形ハッシュの衝突
- Level: A

入力を2ビット列とし、独立公平な二ビット $a,b$ を選び $h_{a,b}(x)=ax_1+bx_2$（演算は2を法とする）とする。異なる入力に対する衝突確率を求めよ。

<!-- solution-start -->
**詳細解答**

異なる入力の差は $(1,0),(0,1),(1,1)$ のいずれかです。衝突条件は順に $a=0,b=0,a=b$。4個の種のうちどの条件も2個で成立するので確率は $1/2$。[2-universal ハッシュ族](../../MCR/MCR3/index.md#def-mcr3-two-universal) の条件を満たします。
<!-- solution-end -->

<a id="qcr6-b01"></a>
### QCR6-B01 3ビット誤り訂正
- Level: B

Aliceの3ビット列とBobの列の不一致が高々一箇所とする。行列 $H=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$ を2を法とする行列として、Aliceが $HX$ を送り、Bobが $HY$ を計算するとする。訂正規則を作り、記録が与える漏洩上界を求めよ。

<!-- solution-start -->
**詳細解答**

差 $e=X-Y=X+Y$ は $000,100,010,001$ のいずれかです。$HX-HY=He$ はそれぞれ $00,10,01,11$ となり相異なります。Bobはこの表で $e$ を一意に選び、$Y+e=X$ に直せます。公開値は2ビットなので [公開記録の損失](#thm-qcr6-leakage) は高々2ビットです。不一致が二箇所なら例えば $110$ の像は11で $001$ と一致し、保証が壊れます。
<!-- solution-end -->

<a id="qcr6-b02"></a>
### QCR6-B02 独立した種の必要性
- Level: B

[A04のハッシュ族](#qcr6-a04) を使う。入力 $X$ が一様な2ビット列で、種を入力の関数として $(a,b)=(x_2,x_1)$ と選ぶ場合、出力と理想的な公平ビットの距離を求めよ。

<!-- solution-start -->
**詳細解答**

$ax_1+bx_2=x_2x_1+x_1x_2=0$（2を法とする）なので出力は常に0です。公平ビットとの [統計距離](../../MCR/MCR3/index.md#def-mcr3-statistical-distance) は $(|1-1/2|+|0-1/2|)/2=1/2$。種を固定して各対の衝突確率を評価する議論は、種と入力が独立でなければ使えません。
<!-- solution-end -->

<a id="qcr6-b03"></a>
### QCR6-B03 重み付き二乗和
- Level: B

$E$ の状態が $\sigma=I_2/2$ であり、ブロックが $A_0=\operatorname{diag}(3/8,1/8), A_1=\operatorname{diag}(1/8,3/8)$ とする。$T_x=\sigma^{-1/4}A_x\sigma^{-1/4}$ として $\sum_x\operatorname{Tr}T_x^2$ を求め、$2^{-H_{\min}}$ と比較せよ。

<!-- solution-start -->
**詳細解答**

$\sigma^{-1/4}=2^{1/4}I_2$ より $T_x=\sqrt2 A_x$。各 $A_x$ の二乗のトレースは $(9+1)/64=5/32$ で、二つの $T_x$ の二乗和は $2(2\cdot5/32)=5/8$ です。[推測確率表示](../QCR5/index.md#thm-qcr5-guess) と [QCR5のB02](../QCR5/index.md#qcr5-b02) から $2^{-H_{\min}}=3/4$。従って $5/8\le3/4$ となり補題の評価と一致します。
<!-- solution-end -->

<a id="qcr6-c01"></a>
### QCR6-C01 有限鍵の収支
- Level: C

基底照合後のAliceの1000ビット列 $X$、Bobの列 $Y$、Eveの系 $E$ の正規化された同時状態を考える。実同時状態からトレース距離 $10^{-5}$ 以内の正規化古典量子状態があり、その $XE$ 周辺状態で条件付き最小エントロピーの下界が700ビットであるとする。両同時状態に、必要な独立乱数も含めて同じ公開通信処理を行う。ここでは両状態ともEveの量子メモリには作用せず、公開記録を追加する。中止による選別は行わない。

公開記録は高々 $2^{180}$ 通り、目標ハッシュ距離は $2^{-21}$、独立の種を選ぶ。

公開後の近似状態の下界、抽出できる鍵長、実状態の距離上界を求め、Bobの訂正誤り確率が $10^{-4}$ のとき何が残るか述べよ。

<!-- solution-start -->
**詳細解答**

[公開記録の損失](#thm-qcr6-leakage) から近似状態の公開後の最小エントロピーは $700-180=520$ ビット以上です。独立の種を使う [量子情報付き leftover hash lemma](#thm-qcr6-leftover) の条件は $2^{(\ell-520)/2-1}\le2^{-21}$ なので $\ell\le480$。480ビットを選びます。

同一処理の [トレース距離のデータ処理不等式](../../../応用系/QINF/QINF11/index.md#thm-qinf11-trace-contractivity) によって近似状態との差は増えません。[近似状態からの有限鍵評価](#thm-qcr6-smoothing) で実状態の距離は $2\cdot10^{-5}+2^{-21}\simeq2.048\times10^{-5}$ 以下です。Bobの不一致確率はハッシュ処理で増加しませんが、秘密性の距離とは異なる正当性の誤差として残ります。両者を合成する安全性の定式化は次講で扱います。
<!-- solution-end -->

