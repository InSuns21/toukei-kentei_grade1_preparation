# QCR9 量子暗号の可能性と不可能性

[QCR7の鍵配送の理想出力との距離](../QCR7/index.md#thm-qcr7-compose)では、二人が協力し、第三者に鍵を知られないことを目指しました。二人のうち一方が不正を行う場合にも、量子通信だけで任意の暗号機能を実現できるのでしょうか。ここでは「隠しておき、後で変更できないようにする」という要求が、量子状態の[精製](../../../応用系/QINF/QINF4/index.md#def-qinf4-purification)と衝突する理由を調べます。すべての系は有限次元です。

## 1. 値を隠すことと値を固定すること

紙にビットを書き、封筒に入れてBobへ渡す操作を考えます。開封前にはBobが値を知れず、Aliceも開封時に値を変えられないことを目指します。量子系では封筒の代わりにBobの受信系を用います。開示の検査には二値の [POVM](../../../応用系/QINF/QINF5/index.md#def-qinf5-povm) を使います。開示するビットを $b\in\{0,1\}$ とし、受理に対応する効果を $V_b$ とします。状態 $\sigma$ の受理確率は

$$
\Pr(\text{受理})=\operatorname{Tr}(V_b\sigma)
$$

です。$I$ を検査対象の全空間の恒等作用素とすると、拒否の効果は $I-V_b$ です。

二値POVMの条件は

$$
0\le V_b\le I
$$

であり、これは受理・拒否の両効果が非負であることを表します。

値を隠すコミット段階と値を宣言する開示段階を持つ手続きをビットコミットメントと呼びます。以下、$|\psi_b\rangle$ は単位ベクトルで、対応する[純粋密度演算子](../../../応用系/QINF/QINF2/index.md#def-qinf2-pure-mixed)は外積 $|\psi_b\rangle\langle\psi_b|$ です。Bobだけに見える状態はAliceの系を消去する[部分トレース](../../../応用系/QINF/QINF3/index.md#def-qinf3-partial-trace)で得ます。開示時に正直な準備を受理できるかを正当性、Bobが開示前の値を知れないかを秘匿性、Aliceが開示値を後から選べないかを束縛性として区別します。

<a id="def-qcr9-commitment"></a>

<!-- formal-statement-start -->
> **定義（純粋状態模型のビットコミットメント）**
>
> コミット段階の終了時にビット $b\in\{0,1\}$ に対応する正規化純粋状態 $|\psi_b\rangle_{AB}$ が得られる二者プロトコルを考える。Aliceは系 $A$、Bobは系 $B$ を保持する。開示時にはAliceが $b$ を宣言して $A$ を渡し、Bobが受理効果 $0\le V_b\le I_{AB}$ で検査する。
>
> 正当性は各 $b$ に対する受理確率が $1-\eta$ 以上であることをいう。ここで $0\le\eta\le1$ とする。Bobのコミット時点の状態を

$$
\rho_b=\operatorname{Tr}_A|\psi_b\rangle\langle\psi_b|
$$

> とする。秘匿性の誤差は [トレース距離](../../../応用系/QINF/QINF11/index.md#def-qinf11-trace-distance) $T(\rho_0,\rho_1)$ とし、完全秘匿性はこの値が0であることをいう。
>
> 固定した一つの不正コミット戦略から開示値 $b$ を選んだ場合の受理確率を $p_b$ とする。すべての不正コミット戦略と二つの開示戦略で

$$
p_0+p_1\le 1+\delta
$$

> が成立するなら、その模型で束縛性誤差は高々 $\delta$ である（$0\le\delta\le1$）。
<!-- formal-statement-end -->

<!-- definition-example-start: def-qcr9-commitment -->
**定義の確認**：$A$ と $B$ は各1量子ビットとします。準備と検査を

$$
|\psi_b\rangle=|0\rangle_A|b\rangle_B,
\qquad V_b=|\psi_b\rangle\langle\psi_b|
$$

とします。計算基底の各ベクトルは単位長なので準備も単位長です。$V_b$ は $|\psi_b\rangle$ 方向への直交射影で、その方向に固有値1、直交補空間に固有値0を持ちます。従って二値POVMの受理効果になり、正直な準備の正当性は

$$
\operatorname{Tr}(V_b|\psi_b\rangle\langle\psi_b|)=\langle\psi_b|V_b|\psi_b\rangle=1
$$

です。[部分トレース](../../../応用系/QINF/QINF3/index.md#def-qinf3-partial-trace)でAlice側の外積のトレースを取ると

$$
\rho_b=\operatorname{Tr}(|0\rangle\langle0|)\,|b\rangle\langle b|=|b\rangle\langle b|.
$$

Bobの計算基底 $(|0\rangle,|1\rangle)$ では差 $\rho_0-\rho_1$ は対角成分 $1,-1$ の自己共役行列です。[有限次元トレースノルム](../../../応用系/QINF/QINF10/index.md#def-qinf10-trace-norm)は自己共役行列の固有値の絶対値の和なので、

$$
T(\rho_0,\rho_1)=\tfrac12(|1|+|-1|)=1.
$$

従って秘匿性誤差は1です。

一方、任意の不正コミット後の全系の状態を $\sigma_{AB}$、そのBob側の縮約状態を $\sigma_B$ とします。開示前のAliceの局所操作は、中止も含めた全結果ではトレースを保存する[量子チャネル](../../../応用系/QINF/QINF7/index.md#def-qinf7-channel)です。局所操作を $\sigma_A\mapsto\sum_i K_i\sigma_AK_i^\dagger$ と表すKraus作用素を $K_i$ とすれば、[Kraus表示とチャネル](../../../応用系/QINF/QINF7/index.md#thm-qinf7-kraus-cptp)より $\sum_i K_i^\dagger K_i=I$ です。$\dagger$ は随伴です。開示値を固定したときもBob上の任意の効果 $W$ の確率は

$$
\begin{aligned}
&\sum_i\operatorname{Tr}[(I\otimes W)(K_i\otimes I)\sigma_{AB}(K_i^\dagger\otimes I)]\\
&=\operatorname{Tr}[(\sum_i K_i^\dagger K_i\otimes W)\sigma_{AB}]\\
&=\operatorname{Tr}[(I\otimes W)\sigma_{AB}].
\end{aligned}
$$

よってBobの周辺状態は変わりません。中止した枝は受理に数えません。$I_A\otimes|b\rangle\langle b|-V_b=(I_A-|0\rangle\langle0|)\otimes|b\rangle\langle b|$ は非負なので、

$$
V_b\le I_A\otimes|b\rangle\langle b|,
\qquad p_b\le\langle b|\sigma_B|b\rangle.
$$

両方を足せば

$$
p_0+p_1\le\operatorname{Tr}\sigma_B=1.
$$

束縛性は完全ですが秘匿性はありません。
<!-- definition-example-end -->

秘匿性は不正なBobに関する要求です。本模型ではコミット段階の終端状態を指定しており、より一般の対話ではBobの不正操作も含めた秘匿性が必要です。束縛性の和は、同じコミットの後に二つの代替開示を考える量であり、同時に二つの測定を行う確率ではありません。

## 2. 精製を保持するAlice

Aliceが乱数を選び、結果を捨てる代わりに補助系に保存すると、Bobの観測する混合状態は変わらず、Aliceはより大きな純粋状態を保持できます。[精製](../../../応用系/QINF/QINF4/index.md#def-qinf4-purification)で学んだ自由度がここで重要になります。

たとえば $|\psi_0\rangle=(|00\rangle+|11\rangle)/\sqrt2$、$|\psi_1\rangle=(|10\rangle+|01\rangle)/\sqrt2$ とします。添字の順序は $A,B$ です。[部分トレース](../../../応用系/QINF/QINF3/index.md#def-qinf3-partial-trace)ではAlice側の異なる基底の外積に対して $\operatorname{Tr}(|0\rangle\langle1|)=0$ となるため交差項が消えます。どちらもBobの状態は $I_B/2$ です。

ビット反転作用素 $X$ は $X|0\rangle=|1\rangle$、$X|1\rangle=|0\rangle$ とするユニタリです。Aliceだけに適用すると

$$
(X\otimes I_B)|\psi_0\rangle
=(|10\rangle+|01\rangle)/\sqrt2=|\psi_1\rangle.
$$

Bobが値を識別できないことが、Aliceの変更を許す構造につながっています。

<a id="thm-qcr9-no-go"></a>

<!-- formal-statement-start -->
> **定理（純粋状態模型における完全秘匿コミットメントの不可能性）**
>
> [純粋状態模型のビットコミットメント](#def-qcr9-commitment)で、Aliceが全補助系を保持し、任意の局所ユニタリを開示前に適用できるとする。完全秘匿性が成立すれば、一つのコミット戦略について

$$
p_0+p_1\ge 2-2\eta
$$

> となる開示戦略が存在する。特に完全正当性の場合、束縛性誤差は1未満にできない。
<!-- formal-statement-end -->

### 証明の見取り図

Bobの二つの状態が同じなら、両者の精製はAlice側のユニタリだけで移り合います。Aliceはまず0の準備を行い、開示時点で変換するかどうかを決めればよいのです。

<!-- proof-start -->
### 証明

完全秘匿性より $\rho_0=\rho_1=\rho$ です。$B$ の正規直交固有基底 $|j\rangle_B$ を取り、正の固有値を $\lambda_1,\ldots,\lambda_s$ とします。二つの純粋状態は同じ $\rho$ の精製です。[同一縮約を持つ精製の等長写像による関係](../../../応用系/QINF/QINF4/index.md#thm-qinf4-isometric-freedom)を、補助系を $A$、対象系を $B$ として適用します。

具体的には $j$ を正の固有値の番号として、$|a_{bj}\rangle_A=(I_A\otimes\langle j|_B)|\psi_b\rangle/\sqrt{\lambda_j}$ と置きます。分母は正です。$i,j$ はBobの固有基底の番号、$b$ はコミット値のまま固定します。部分トレースの[係数による縮約表示](../../../応用系/QINF/QINF3/index.md#eq-qinf3-coefficient-reduction)より、$\langle j|\rho_b|i\rangle=\sqrt{\lambda_i\lambda_j}\langle a_{bi}|a_{bj}\rangle$ です。固有基底では $\langle j|\rho|i\rangle=\lambda_i\mathbf1_{i=j}$（$\mathbf1_{i=j}$ は一致時1、それ以外0）なので

$$
\langle a_{bi}|a_{bj}\rangle
=\frac{\lambda_i\,\mathbf1_{i=j}}{\sqrt{\lambda_i\lambda_j}}
=\mathbf1_{i=j}
$$

となります。零固有値に対応する係数のノルムは0ですから、

$$
|\psi_b\rangle=\sum_{j=1}^s\sqrt{\lambda_j}\,|a_{bj}\rangle_A|j\rangle_B.
$$

二組の正規直交系をそれぞれ $A$ の正規直交基底に拡張し、対応する基底を写す $U$ を作ります。基底を基底へ写すので $U$ はユニタリであり、

$$
(U\otimes I_B)|\psi_0\rangle=|\psi_1\rangle.
$$

Aliceは0のコミットを行います。0を開くなら何もせず、1を開くなら $U$ を適用します。各開示でBobへ渡る状態は正直な準備と一致するので、正当性から各 $p_b\ge1-\eta$ です。加算して結論を得ます。
<!-- proof-end -->

完全秘匿性だけでなく、Bobの状態を近づけるほどAliceが開示を変更しやすくなることも定量化できます。

<a id="thm-qcr9-approximate"></a>

<!-- formal-statement-start -->
> **定理（近似秘匿コミットメントの束縛性下界）**
>
> [純粋状態模型のビットコミットメント](#def-qcr9-commitment)で $T(\rho_0,\rho_1)\le\varepsilon$、$0\le\varepsilon\le1$ とする。Aliceは任意の局所ユニタリを適用でき、必要なら補助系を拡張できるとする。このとき

$$
p_0+p_1\ge 2-2\eta-\sqrt{2\varepsilon-\varepsilon^2}
$$

> となる一つのコミット戦略と二つの開示戦略が存在する。
<!-- formal-statement-end -->

### 証明の見取り図

二つの縮約状態の近さから精製の重なりを評価し、その重なりから検査確率の差を評価します。忠実度の二乗と平方根を混同しないことが重要です。

<!-- proof-start -->
### 証明

補助系が小さい場合はAliceに固定単位ベクトルの追加系をテンソル積し、Alice側の次元を $B$ の次元以上にします。正直な検査は追加系を無視するので受理効果は元の効果と追加系の恒等作用素のテンソル積です。局所変換後、追加系は開示時に捨てても同じ検査確率になります。

[平方根忠実度と二乗忠実度](../../../応用系/QINF/QINF11/index.md#def-qinf11-fidelity)の記法に従い、平方根版を $f\in[0,1]$、二乗版を $F=f^2$ とします。[Fuchs–van de Graaf不等式](../../../応用系/QINF/QINF11/index.md#thm-qinf11-fvdg)の平方根忠実度 $f$ に対する下界より

$$
f(\rho_0,\rho_1)\ge1-T(\rho_0,\rho_1)\ge1-\varepsilon.
$$

[Uhlmannの精製忠実度定理](../../../応用系/QINF/QINF11/index.md#thm-qinf11-uhlmann)で $|\psi_1\rangle$ を固定すると、重なり $f$ を達成する $\rho_0$ の精製 $|\phi\rangle$ が存在します。[精製のユニタリ自由度](../../../応用系/QINF/QINF4/index.md#thm-qinf4-isometric-freedom)から $|\phi\rangle=(U\otimes I_B)|\psi_0\rangle$ となる $U$ を選べます。

[純粋状態のトレース距離](../../../応用系/QINF/QINF11/index.md#prop-qinf11-pure-distance)に代入すると

$$
T(|\phi\rangle\langle\phi|,|\psi_1\rangle\langle\psi_1|)
=\sqrt{1-f^2}
\le\sqrt{2\varepsilon-\varepsilon^2}.
$$

受理効果 $V_1$ による確率差は [トレース距離の測定特徴づけ](../../../応用系/QINF/QINF11/index.md#thm-qinf11-operational-distance) でこの値以下です。従って、0をコミットしてから $U$ を適用する開示1では $p_1\ge1-\eta-\sqrt{2\varepsilon-\varepsilon^2}$、そのままの開示0では $p_0\ge1-\eta$ です。足せば主張を得ます。
<!-- proof-end -->

[束縛性の定義](#def-qcr9-commitment)の上限と照合すると

$$
\delta\ge\max\{0,1-2\eta-\sqrt{2\varepsilon-\varepsilon^2}\}.
$$

たとえば $\varepsilon=0.01,\eta=0$ では根号は $\sqrt{0.0199}\simeq0.1411$ なので、束縛性誤差は少なくとも約0.859です。秘匿性と束縛性をともに小さくすることはできません。ここで証明したのは指定した純粋状態模型での核心です。一般の対話的プロトコルを扱うには、古典乱数や測定を可逆操作に置き換え、通信記録や環境も含めた状態で秘匿性と開示戦略を定式化する必要があります。[Mayers (1997)](https://doi.org/10.1103/PhysRevLett.78.3414) と [Lo–Chau (1997)](https://doi.org/10.1103/PhysRevLett.78.3410) はその一般的な不可能性の原典です。

## 3. 仮定を変更すると何が変わるか

上の証明は、Aliceが開示まで十分な量子記憶を保ち、必要な局所変換を実行できることを使います。これを制限すると、結論をそのまま適用できません。

| 追加する資源・制約 | どの段階が変わるか |
| --- | --- |
| 有界量子記憶 | Aliceが全精製を保持できるとは限らない |
| 雑音のある量子記憶 | 待ち時間を経た記憶が純粋状態のままとは限らない |
| 相対論的な空間分離 | 必要な共同操作や通信が開示期限までにできない場合がある |
| 計算量制限 | ユニタリの存在から効率的実装は従わない |

例として、$n$ 組のBell対のBob側の状態は $2^{-n}I$ で階数 $2^n$ です。[精製補助系の最小次元](../../../応用系/QINF/QINF4/index.md#prop-qinf4-minimal-rank)により、これを純粋状態として保持するAlice側の次元は少なくとも $2^n$。$m<n$ 個の量子ビットだけを保持できるなら次元 $2^m<2^n$ なので、この精製は保持できません。この次元計算は制限が効く仕組みを示すもので、特定のプロトコルの安全性証明ではありません。[Damgård–Fehr–Salvail–Schaffner](https://arxiv.org/abs/quant-ph/0508222) は有界量子記憶模型での構成を与えています。

## 4. 選択的転送と認証の境界

二者計算では、一方が二つの値を提供し、他方が片方だけを取得する機能も欲しくなります。取得者の選択を提供者から隠し、同時に未選択値を取得者から隠すことが要求されます。この機能を選択的転送と呼びます。

<a id="def-qcr9-ot"></a>

<!-- formal-statement-start -->
> **定義（理想1-out-of-2選択的転送）**
>
> 信頼された理想機能に送信者がビット対 $(r_0,r_1)$ を、受信者が選択ビット $c$ を入力する。機能は受信者に $r_c$ だけを返す。送信者には $c$ を知らせず、受信者に未選択値を追加で知らせない。各呼出しで入力と出力は固定され、一度の呼出しで両方を取得することはできない。
<!-- formal-statement-end -->

<!-- definition-example-start: def-qcr9-ot -->
**定義の確認**：入力 $(0,1)$ と選択1なら受信者の出力は1です。送信者への出力は空なので選択0のときとも同じです。受信者の選択と出力が $(1,1)$ の場合、送信者の対は $(0,1)$ と $(1,1)$ のどちらでも同じ応答になります。機能への一度の入力からは $r_0$ は返りません。ただし入力に相関があれば未選択値を推測できる場合があり、機能が追加情報を返さないという条件と区別します。
<!-- definition-example-end -->

選択的転送（oblivious transfer、OT）を理想資源として使うと、コミットメントを構成できます。従って、OTを実現するという主張には、どの追加仮定で不可能性の議論を回避するのかが必要です。以下では理想資源を含む古典プロトコルについて、先ほどの[正当性・秘匿性・束縛性](#def-qcr9-commitment)と同じ誤差の規約を用います。古典記録の秘匿性は記録分布が同一であることによって確認します。ビットの排他的論理和 $u\oplus v$ は $u+v$ を2で割った余りであり、同じビットを二回足すと0になります。

<a id="thm-qcr9-ot-commit"></a>

<!-- formal-statement-start -->
> **定理（理想選択的転送からのコミットメント）**
>
> 独立な [理想選択的転送](#def-qcr9-ot) を $n\ge1$ 回利用できるとする。Aliceは固定したビット $b$ に対し各回で独立公平な $r_i$ を取り、対 $(r_i,r_i\oplus b)$ を入力する。Bobは独立公平な選択 $c_i$ を入力して値 $v_i$ を保持する。
>
> 開示時にAliceがすべての対と $b$ を公開し、Bobは各対の排他的論理和が $b$、選んだ成分が $v_i$ であることを検査する。
>
> この手続きは完全正当性と完全秘匿性を持ち、束縛性誤差は高々 $2^{-n}$ である。理想機能への入力は古典値として固定され、開示候補はBobから追加情報を得ずに生成するとする。
<!-- formal-statement-end -->

### 証明の見取り図

受信者には毎回公平な1ビットしか見えません。一方、異なる値を開くには、毎回少なくとも片方の成分を変える必要があります。

<!-- proof-start -->
### 証明

正直な対の排他的論理和は $r_i\oplus(r_i\oplus b)=b$ で、選択成分は理想機能から受け取った値と一致します。正当性は完全です。Bobが選択を前の出力に依存させても、その回の $r_i$ は独立公平ですから

$$
\Pr(v_i=t\mid c_i,\text{以前の記録},b)=1/2
$$

です。各回の条件付き確率を掛け合わせると、Bobの記録の分布は $b$ に依存せず、秘匿性は完全です。

不正なAliceが入力した対を固定し、開示0と開示1の候補も固定します。候補が正しい排他的論理和を持たないならその開示は拒否されます。両候補が正しい場合、各回で二つの候補の少なくとも一成分が異なります。その成分をBobが選択していれば、同じ受信値 $v_i$ と両候補が一致することはありません。よって両方の候補が受理される事象の確率は、独立公平な選択のもとで高々 $2^{-n}$ です。

Aliceの乱数を固定して候補を作り、二つの仮想開示でBobの選択を共通に取ります。この結合は各開示の受理確率を変えません。受理事象を $F_0,F_1$ とすれば

$$
p_0+p_1=\Pr(F_0\cup F_1)+\Pr(F_0\cap F_1)
\le1+2^{-n}.
$$

入力や候補の乱数で平均しても不等式は保たれます。
<!-- proof-end -->

この構成は理想機能の入力固定と選択の秘匿性を利用しています。量子通信で理想OTを無条件に合成可能な形で実現できると仮定すれば、コミットメントも実現できることになり、一般の二者間不可能性定理と衝突します。単に正直な双方でOTらしい出力を得ることと、理想機能を実現することは異なります。

## 5. 認証は何を守るか

[中止付き鍵配送の正当性と秘密性](../QCR7/index.md#def-qcr7-security)は認証された古典通信を前提にしていました。認証とは、受信者が意図した送信者から来たメッセージを、改変されたものと区別するための機能です。共有秘密による古典メッセージの認証と、未知の量子状態そのものの認証を分けます。

量子状態を認証するには、受信者が受理したときに入力状態（外部の参照系との相関を含む）が保たれることを目指します。例えば計算基底を測定し、その結果を古典認証するだけでは、入力 $(|0\rangle+|1\rangle)/\sqrt2$ は確率半分ずつの混合状態 $I/2$ になり、元の状態を保ちません。実際、元の状態への射影を測ると受理確率は1から $1/2$ に変わります。

一方、計算基底でのビット反転 $X$ と位相反転 $Z$ の行列を、基底への作用から

$$
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}
$$

とします。右から先に作用させる約束で、鍵ビット $a,b$ による暗号化を $P=X^aZ^b$ と書きます。ここでは $b$ はコミット値ではなく位相反転の鍵ビットです。$a,b$ が独立公平なら1量子ビットの平均状態は $I/2$ になります（[演習B03](#qcr9-b03)）。

しかし暗号文に $X$ が作用すると、復号後は位相を除いて入力に $X$ が作用した状態になり、改変を検出する機構がありません。秘密性と認証は別の要求です。

[Barnumらの量子メッセージ認証](https://arxiv.org/abs/quant-ph/0205128)は、共有鍵を用いた量子状態の認証を扱い、量子メッセージ認証が暗号化も必要とすることを示しています。ここではその一般定理の証明までは扱いません。

## 演習

<a id="qcr9-a01"></a>

### QCR9-A01 完全秘匿性

- Level: A

$|\psi_0\rangle=(|00\rangle+|11\rangle)/\sqrt2$ と $|\psi_1\rangle=(|00\rangle-|11\rangle)/\sqrt2$ についてBobの状態と変換を求めてください。

<!-- solution-start -->
**詳細解答**

二つの密度演算子を展開すると

$$
|\psi_b\rangle\langle\psi_b|
=\tfrac12(|00\rangle\langle00|+|11\rangle\langle11|)
+\tfrac{(-1)^b}{2}(|00\rangle\langle11|+|11\rangle\langle00|).
$$

ここで $b=0,1$ は前者・後者の番号です。[部分トレース](../../../応用系/QINF/QINF3/index.md#def-qinf3-partial-trace)でAlice側の交差項は $\langle1|0\rangle=0$ により消えます。どちらも $\rho_B=I/2$ なので[完全秘匿性](#def-qcr9-commitment)が成り立ちます。第5節の位相反転 $Z_A$ はAliceの $|0\rangle$ を保ち $|1\rangle$ の符号を反転するため、前者の第2項だけが負になり後者になります。
<!-- solution-end -->

<a id="qcr9-a02"></a>

### QCR9-A02 受理確率

- Level: A

完全正当性でない場合に $\eta=0.02$、完全秘匿性とします。束縛性誤差の下界を求めてください。

<!-- solution-start -->
**詳細解答**

[完全秘匿コミットメントの不可能性](#thm-qcr9-no-go)により $p_b\ge0.98$ の二戦略があり、和は $1.96$ 以上です。束縛性は $p_0+p_1\le1+\delta$ を要求するので $\delta\ge0.96$ です。
<!-- solution-end -->

<a id="qcr9-a03"></a>

### QCR9-A03 記憶次元

- Level: A

Bobの状態が3量子ビットの完全混合状態のとき、純粋な精製を保持する最小補助次元と量子ビット数を求めてください。

<!-- solution-start -->
**詳細解答**

$I_8/8$ の固有値はすべて $1/8$ なので階数8です。[精製補助系の最小次元](../../../応用系/QINF/QINF4/index.md#prop-qinf4-minimal-rank)から最小次元は8。$2^m\ge8$ の最小整数は $m=3$ です。
<!-- solution-end -->

<a id="qcr9-a04"></a>

### QCR9-A04 選択的転送

- Level: A

$b=1,r=0$ の対と、二つの選択に対する出力を求めてください。さらに $r$ が公平なとき、選択1の出力分布を求めてください。

<!-- solution-start -->
**詳細解答**

対は $(0,0\oplus1)=(0,1)$ です。選択0なら0、選択1なら1。$r$ が公平なら $r\oplus1$ は $r=0$ で1、$r=1$ で0なので各確率 $1/2$。$b=0$ のときも出力は $r$ で公平です。
<!-- solution-end -->

<a id="qcr9-b01"></a>

### QCR9-B01 近似秘匿性

- Level: B

$\varepsilon=0.04,\eta=0.01$ のとき束縛性誤差の下界を求めてください。

<!-- solution-start -->
**詳細解答**

[近似秘匿コミットメントの束縛性下界](#thm-qcr9-approximate)の根号は $\sqrt{0.08-0.0016}=\sqrt{0.0784}=0.28$。開示0の受理確率は $0.99$ 以上、開示1は $0.99-0.28=0.71$ 以上です。和は $1.70$ 以上なので $\delta\ge0.70$ です。
<!-- solution-end -->

<a id="qcr9-b02"></a>

### QCR9-B02 二つの開示候補

- Level: B

理想OTを3回利用し、入力対が毎回 $(0,0)$ であったとします。開示0ではそのまま、開示1では毎回 $(0,1)$ を提示するとき、二つの受理確率を求めてください。

<!-- solution-start -->
**詳細解答**

開示0は全成分が0で受信値も0のため $p_0=1$。開示1の排他的論理和は1ですが、Bobが成分1を選んだ回が一つでもあると受信値0と提示値1が不一致です。全3回で成分0を選ぶ確率は $(1/2)^3=1/8$。従って $p_1=1/8$、和は $1+1/8$ となり [理想OTからの構成](#thm-qcr9-ot-commit) の上界に達します。
<!-- solution-end -->

<a id="qcr9-b03"></a>

### QCR9-B03 暗号化と認証

- Level: B

任意の1量子ビット密度行列を $\rho=\begin{pmatrix}u&v\\\bar v&1-u\end{pmatrix}$ とします。$I,X,Z,XZ$ による共役の平均が $I/2$ であることと、暗号文の $X$ による改変が復号後にも残ることを示してください。

<!-- solution-start -->
**詳細解答**

まず交差項が消えることを確認します。$\bar v$ は $v$ の複素共役で、$\operatorname{diag}(x,y)$ は対角成分が $x,y$ の行列です。

$$
\rho+Z\rho Z=\operatorname{diag}(2u,2(1-u)).
$$

残りの二項の和はこの対角行列を $X$ で共役した $\operatorname{diag}(2(1-u),2u)$。四項の和は $2I$ なので平均は $I/2$ です。

鍵 $P=X^aZ^b$ の逆は随伴 $P^\dagger=Z^bX^a$ です。行列積から $X^2=Z^2=I$、$ZX=-XZ$ なので、暗号化の後に $X$ が作用して復号する場合、

$$
\begin{aligned}
P^\dagger XP
&=Z^b X^a X X^a Z^b\\
&=Z^b X Z^b=(-1)^b X.
\end{aligned}
$$

密度演算子の共役では符号が消えるため、復号後は $X\rho X$ です。例えば $|0\rangle$ は $|1\rangle$ へ変わり、追加の検査がなければ受理されてしまいます。
<!-- solution-end -->

<a id="qcr9-c01"></a>

### QCR9-C01 模型の限界

- Level: C

$|\psi_0\rangle=\sqrt{0.6}|00\rangle+\sqrt{0.4}|11\rangle$、$|\psi_1\rangle=\sqrt{0.4}|00\rangle+\sqrt{0.6}|11\rangle$ とし、各検査は対応する純粋状態への射影とします。秘匿性誤差、何も変換しない開示戦略の受理確率の和を求め、完全秘匿の場合の議論との違いを説明してください。

<!-- solution-start -->
**詳細解答**

[部分トレース](../../../応用系/QINF/QINF3/index.md#def-qinf3-partial-trace)で交差項が消え、係数の絶対値の二乗がBobの計算基底での対角成分になります。

$$
\rho_0=\operatorname{diag}(0.6,0.4),\qquad
\rho_1=\operatorname{diag}(0.4,0.6).
$$

ここで $\operatorname{diag}(u,v)$ は対角成分が $u,v$ の行列です。差の固有値は $0.2,-0.2$ なので[トレース距離](../../../応用系/QINF/QINF11/index.md#def-qinf11-trace-distance)は $(0.2+0.2)/2=0.2$ です。

正直な0を準備すると開示0の受理確率は1です。開示1の射影確率は[射影の測定確率](../../../応用系/QINF/QINF2/index.md#prop-qinf2-trace-born)による内積の絶対値の二乗です。直交する計算基底の交差項が消えるため、内積は $\sqrt{0.6}\sqrt{0.4}+\sqrt{0.4}\sqrt{0.6}$ です。

$$
p_1=|2\sqrt{0.24}|^2=0.96.
$$

従って和は $1.96$ で、束縛性誤差は少なくとも $0.96$ です。

[完全秘匿の場合の不可能性](#thm-qcr9-no-go)と異なりBobの状態が異なるため、Aliceだけの操作で正直な1の状態へ完全に変換することはできません。それでも検査が高い確率で受理する近似変換（ここでは恒等操作）が存在します。

[近似秘匿の下界](#thm-qcr9-approximate)では

$$
\sqrt{2(0.2)-0.2^2}=0.6
$$

なので和の保証は $1.4$ 以上です。一般的な下界はこの具体的検査で得られた値より弱くても矛盾しません。
<!-- solution-end -->
