# RHP45 指標の分離とSelmer窓の局所条件

前提：[RHP23 固有射影と合同欠陥](../RHP23/index.md)、[RHP24 Tate twistとGalois表現の局所大域問題](../RHP24/index.md)、[RHP25 円分塔とSelmer窓](../RHP25/index.md)、[RHP35 同一許容データと鎖のブロック長](../RHP35/index.md)。

## 1. 一つの素点で見える情報

[RHP25の二補助素数による付値の総和評価](../RHP25/index.md#prop-rhp25-two-primes)では、指標ごとの長さを跡の差の付値に変換しました。ところが、異なる指標が一つのFrobenius元で同じ値を取ることがあります。跡の差を評価値ごとに一度だけ数えると、元の指標の総費用を過小評価しかねません。

ここでは固定した核を持つ指標の族について重複数を正確に求めます。その後、局所消失条件が係数の種類、複素共役、捻りによってどのように変わるかを計算します。

## 2. 指標の評価と繊維

有限アーベル群 $A$ の指標は群準同型 $A\to\mathbb C^\times$ です。核が $H$ である指標は商群 $A/H$ 上の単射な指標に対応します。有限位数の複素数は1の根なので、単射な指標が存在すれば商群は巡回群になります。

生成元を $g$、その位数を $m$ とすると、指標は $g$ の像で決まります。単射になる像は位数がちょうど $m$ の根です。実際、$g^t$ が1に写るのは $m\mid t$ のときだけです。

以下、$\operatorname{Hom}(A,\mathbb C^\times)$ は群準同型全体、$\operatorname{ord}(a)$ は群の元 $a$ の位数を表します。

一つの元 $q$ で評価すると、指標の族から根の集合への写像が得られます。同じ根に送られる指標を一緒に扱うため、その個数を記録します。$E_q^{-1}(z)$ は $z$ の逆像集合であって、評価写像の逆写像を意味しません。

<a id="def-rhp45-evaluation-fiber"></a>

<!-- formal-statement-start -->
> **定義（指標評価の繊維）**
>
> 有限群 $A$、非空な指標集合 $\mathcal X\subset\operatorname{Hom}(A,\mathbb C^\times)$、$q\in A$ を取る。評価写像とその繊維を

$$
E_q(\psi)=\psi(q)^{-1},\qquad
E_q^{-1}(z)=\{\psi\in\mathcal X:E_q(\psi)=z\}
$$

> と定める。繊維の濃度を評価の重複数とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-rhp45-evaluation-fiber -->
**定義の確認**

$A=\mathbb Z/8\mathbb Z$ を加法群とし、$\zeta=\exp(2\pi i/8)$ とします。指標の候補を

$$
\psi_a(t)=\zeta^{at}\quad(a=1,3,5,7)
$$

と置きます。ここで $t$ は法8の剰余類、$a$ は指標を指定する添字です。$\zeta^8=1$ により代表元によらず、

$$
\psi_a(t+s)=\psi_a(t)\psi_a(s)
$$

なので指標です。核の条件は

$$
\psi_a(t)=1\iff8\mid at\iff8\mid t
$$

です。最後の同値は $\gcd(a,8)=1$ によります。従って各指標の核は零です。

$q=2$ と固定して $a$ を動かすと、

$$
E_2(\psi_a)=\zeta^{-2a}
=\begin{cases}
-i & (a=1,5),\\
i & (a=3,7).
\end{cases}
$$

このため $E_2^{-1}(-i)=\{\psi_1,\psi_5\}$、$E_2^{-1}(i)=\{\psi_3,\psi_7\}$ であり、二つの繊維はいずれも濃度2です。
<!-- definition-example-end -->

<a id="prop-rhp45-fiber-size"></a>

<!-- formal-statement-start -->
> **命題（同一核の指標評価の重複数）**
>
> 有限アーベル群 $A$、部分群 $H$、元 $q\in A$ を取る。核が $H$ である複素指標の集合 $\mathcal X$ は非空とする。
>
> $m=|A/H|$、$d=\operatorname{ord}(qH)$ とする。評価 $E_q$ の像は位数 $d$ の複素根全体であり、各繊維の濃度は

$$
r=\frac{\varphi(m)}{\varphi(d)}
$$

> である。ここで $\varphi(m)$ は法 $m$ の単元の個数であり、$\varphi(1)=1$ とする。
<!-- formal-statement-end -->

### 証明の見取り図

商を巡回群と同一視し、単元の還元写像を調べます。

<!-- proof-start -->
### 証明

核が $H$ の指標一つから $A/H$ は位数 $m$ の巡回群と分かります。生成元 $g$ を固定し、$qH=g^b$ と書きます。位数を調べるには

$$
(g^b)^t=1\iff m\mid bt
$$

を使います。$m$ と $b$ を $\gcd(m,b)$ で割って互いに素な整数にすると、これを満たす最小の正整数は $d=m/\gcd(m,b)$ です。

指標を

$$
\psi_a(g)=\exp(2\pi ia/m),\qquad a\in(\mathbb Z/m)^\times
$$

と表せば、$b=(m/d)b'$、$\gcd(b',d)=1$ より

$$
E_q(\psi_a)=\exp(-2\pi iab'/d).
$$

$d=1$ なら全ての値は1なので結論は直ちに成り立ちます。$d>1$ のとき、単元の還元

$$
(\mathbb Z/m)^\times\longrightarrow(\mathbb Z/d)^\times
$$

は全射です。実際、$d$ と互いに素な整数 $u$ を選び、$d$ を割らないが $m$ を割る各素数 $p$ に対して

$$
a\equiv1\pmod p,\qquad a\equiv u\pmod d
$$

と指定します。実際、これらの素数の積を $P$（該当する素数がなければ1）とすると $\gcd(d,P)=1$ です。従って整数 $h,k$ を選んで

$$
dh+Pk=1
$$

とできます。

$$
a=uPk+dh
$$

と置けば、法 $d$ で $a\equiv u$、法 $P$ で $a\equiv1$ です。

従って $d$ を割る素数も、$m$ を割るが $d$ を割らない素数も $a$ を割らず、$a$ は法 $m$ の単元です。

還元は群準同型なので各繊維は核の剰余類です。従ってその大きさは $\varphi(m)/\varphi(d)$。$-b'$ の乗算は法 $d$ の単元の置換なので、像は全ての原始 $d$ 乗根となります。
<!-- proof-end -->

例えば $m=12,d=3$ では $\varphi(12)=4,\varphi(3)=2$ で $r=2$ です。評価が単射であるために $d=m$ は十分ですが必要ではありません。$m=6,d=3$ では両方の $\varphi$ が2です。

## 3. 重複を残した付値会計

固定稿 [sec17_twisted.tex の PropGK](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/manuscript/sec17_twisted.tex) は、指標の法を $N$、群を $A=(\mathbb Z/N\mathbb Z)^\times$ とする上の計算を使用します。

虚二次体 $K$ の判別式を $d_K$ とし、補助素数 $p$ とその上の素点 $w$ を取ります。固定稿の条件は

$$
p\ge7,\quad p\nmid Nd_K,\quad \ell\ne2,p
$$

です。ここで $\ell$ は係数素数です。

$q=\operatorname{N}w$ を素点のノルムとします。評価ではその法 $N$ の剰余類を群の元とします。以下の $q^{-e}$ は剰余類の逆元ではなく正整数 $q$ の負冪です。

正整数 $e\ge1$ とし、円分指標を $\chi$、有限位数指標を $\psi$ とします。両者が $w$ で不分岐であるとし、[Tate twist](../RHP24/index.md#def-rhp24-tate-twist) のFrobeniusの規約に従います。

算術Frobeniusで $\chi=q$、指標の値は $\psi(q)$ です。$z=E_q(\psi)=\psi(q)^{-1}$ と置き、幾何Frobeniusでは逆元を取ると、

$$
\Psi=\chi^e\psi,\qquad
\Psi(\mathrm{Frob}_{\mathrm{geom}})=q^{-e}z,\qquad
\Psi^{-1}(\mathrm{Frob}_{\mathrm{geom}})=q^ez^{-1}
$$

となります。従って三成分 $\Psi,1,\Psi^{-1}$ の跡は

$$
t(z)=q^{-e}z+1+q^ez^{-1}.
$$

複素埋め込みで $|z|=1$ なら[逆三角不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-reverse-triangle-inequality)により、

$$
|t(z)|\ge |q^ez^{-1}|-|1+q^{-e}z|
\ge q^e-1-q^{-e}
\ge7-1-1/7>3.
$$

比較先の階数3の固有値が複素絶対値1を持つと仮定すれば、その跡の絶対値は3以下であり差は非零になります。純性からその絶対値1を得る算術的責務は跡の絶対値の比較とは別です。

OneChar は指標別の長さを有限集合の跡の差で上から抑える入力、Count は評価値ごとに選ぶ有限集合の積を一つの非零整数で支配する入力です。次の命題は、この二入力の量化を保ったまま重複を処理します。固定稿の Count は、各評価値に対して許容表現の互いに非同型な有限集合を任意に選んでも同じ整数が使えるという仮定です。OneChar は RHP25 の「跡の差と整数による制御」（[二補助素数による付値の総和評価](../RHP25/index.md#prop-rhp25-two-primes) の直前）で列挙した generic position にある指標について、跡の差が非零であるときに適用されます。

[固定稿の証明](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/manuscript/sec17_twisted.tex#L320-L370) では軌道全体への適用に generic position の保存を使います。指標 $\psi$ の位数を $m$、$\gcd(a,m)=1$ とすると、$\psi^a$ の位数と核は $\psi$ のものと一致します。

$\ell$ 成分 $\psi_{(\ell)}$ とそれを除いた $\psi^\circ$ にも同じ冪を取るので、両者の位数と核も保存されます。特に

$$
\psi_{(\ell)}^2=1,\qquad
\ker(\chi\bmod\ell)\cap\ker\psi^\circ
$$

のうち、前者の成立と後者の部分群は保存されます。

符号の条件については $\psi(-1)=1$ なら冪も1です。$\psi(-1)=-1$ なら $m$ が偶数で $a$ は奇数なので符号も保存されます。他の条件は指標の冪に依存しません。

従って一つの指標が generic position にあれば同じ核の指標全体が条件を満たします。

次の抽象命題はこれらの適用条件が満たされた後の付値計算です。

<a id="prop-rhp45-multiplicity-budget"></a>

<!-- formal-statement-start -->
> **命題（重複度を含む付値予算）**
>
> 有限非空集合 $\mathcal X$ と全射 $E:\mathcal X\to Z$ を取り、全繊維の濃度を $r$ とする。
>
> 各 $\psi\in\mathcal X$ に有限集合 $X_\psi$ と非負量 $L_\psi$ があるとする。素数 $\ell$ に対し、$\mathbb Q_\ell$ の付値を延長した体で非零元 $\Delta(z,\rho)$ を取る（$z\in Z$、$\rho\in\bigcup_{E(\psi)=z}X_\psi$）。$v_\ell(\ell)=1$ と規格化し、

$$
L_\psi\le2\sum_{\rho\in X_\psi}v_\ell(\Delta(E(\psi),\rho))
$$

> と仮定する。さらに一つの非零整数 $M$ が、各 $z$ につき任意に選んだ指標 $\psi_z$（$E(\psi_z)=z$）の族に対して

$$
\sum_z\sum_{\rho\in X_{\psi_z}}v_\ell(\Delta(z,\rho))\le v_\ell(M)
$$

> を満たすとする。このとき

$$
\sum_\psi L_\psi\le2v_\ell(M^r)
$$

> である。
<!-- formal-statement-end -->

### 証明の見取り図

繊維を横断する選択を $r$ 回作り、同じ整数の付値を足します。

<!-- proof-start -->
### 証明

各繊維を $\psi_{z,1},\ldots,\psi_{z,r}$ と番号付けします。固定した $j$ に対して仮定を適用すると

$$
\sum_{z\in Z}L_{\psi_{z,j}}
\le2\sum_{z\in Z}\sum_{\rho\in X_{\psi_{z,j}}}v_\ell(\Delta(z,\rho))
\le2v_\ell(M).
$$

$j=1,\ldots,r$ について加えると左辺は全指標をちょうど一度数えます。右辺は $2r v_\ell(M)=2v_\ell(M^r)$ です。整数 $M$ が選択 $j$ に依存しないことを使いました。
<!-- proof-end -->

固定稿では $L_\psi$ は係数環の分岐指数で割った長さです。[RHP25の局所消失群の係数拡大と正規化長さ](../RHP25/index.md#prop-rhp25-coeff-length)と合わせ、定数 $c>0$ と指数 $A>0$ を固定します（ここで $A$ は指数で、第2節の群ではありません）。

Count の高さの仮定

$$
\log|M|\le c|Z|(N(e+1))^A\log p
$$

から、

$$
\log|M^r|\le c|\mathcal X|(N(e+1))^A\log p
$$

を得ます。ここでは $\log|M^r|=r\log|M|$ と $r|Z|=|\mathcal X|$ を使いました。重複度を払っても、指標の個数に比例する元の尺度に収まります。一方 $M$ を選択ごとに取り替えることしかできないなら、共通整数の高さを別に評価する必要があります。

## 4. 局所消失の判定と係数の違い

Selmer窓では、各素点で許されるコホモロジー類を指定します。[RHP24のTate twistの局所消失群](../RHP24/index.md#def-rhp24-sha-twist)のように、全局所制限が零である条件と、慣性への制限だけが零である不分岐条件を区別します。

$K$ を $\mathbb Q_\ell$ の有限拡大とし、その整数環である離散付値環 $\mathcal O$、一様化元 $\pi$（極大イデアルの生成元）を取ります。

$v_\pi(\pi)=1$ と規格化した付値を $v_\pi$ とします。分岐指数を $h=v_\pi(\ell)$ とすれば $v_\ell=v_\pi/h$ です。

正整数 $n$ に対する有限係数と可除係数をそれぞれ

$$
T_n=\mathcal O/\pi^n\mathcal O,\qquad D=K/\mathcal O
$$

とします。同じFrobenius作用でも商は異なります。可除係数とは、任意の非零 $b\in\mathcal O$ について $b$ 倍写像が全射となる係数です。例えば $x+\mathcal O$ の原像は $x/b+\mathcal O$ です。

<a id="prop-rhp45-local-quotients"></a>

<!-- formal-statement-start -->
> **命題（有限係数と可除係数の局所商）**
>
> $\mathcal O$ を有限拡大 $K/\mathbb Q_\ell$ の整数環、$\pi$ を一様化元とする。$a\in\mathcal O^\times$、$a\ne1$ とし、$s=v_\pi(a-1)$ と置く。
>
> $n\ge1$、$T_n=\mathcal O/\pi^n\mathcal O$ に対して

$$
\operatorname{length}_{\mathcal O}(T_n/(a-1)T_n)=\min(n,s).
$$

> 一方、可除係数については

$$
(K/\mathcal O)/(a-1)(K/\mathcal O)=0
$$

> である。
<!-- formal-statement-end -->

### 証明の見取り図

$a-1$ を一様化元の冪と単元の積に分解し、各係数で乗法の像を求めます。

<!-- proof-start -->
### 証明

$a-1=u\pi^s$ ($u$ は単元) と書けます。$T_n$ 上で $u$ は可逆なので$(a-1)T_n=(\pi^s\mathcal O+\pi^n\mathcal O)/\pi^n\mathcal O$ です。従って

$$
T_n/(a-1)T_n
\simeq\mathcal O/(\pi^n,\pi^s)
=\mathcal O/\pi^{\min(n,s)}\mathcal O.
$$

最後の等号は指数の小さい方の冪イデアルが他方を含むためです。冪の間の各商 $\pi^j\mathcal O/\pi^{j+1}\mathcal O$ は剰余体と同型で長さ1であり、総長さは $\min(n,s)$ となります。可除係数では $a-1\ne0$ なので、各 $x+\mathcal O$ は $(a-1)(x/(a-1)+\mathcal O)$ と書け、商は零です。
<!-- proof-end -->

両係数を離散位相で扱い、慣性群が自明に作用して算術Frobeniusが $a$ 倍で作用する不分岐の場合、両係数は連続なねじれ加群です。[射有限巡回群の第1コホモロジー](../RHP24/index.md#prop-rhp24-procyclic)を適用すると上の商が不分岐局所類を計算します。

例えば $\ell=5,a=26,n=3$ では $s=2$、有限係数の長さは2ですが、可除係数では零です。

Euler因子 $1-a$ の付値は有限係数側の費用を表す一方、非零であれば可除係数側の不分岐類を消せます。$a=1$ なら両者とも商は元の係数のままです。

捻りが慣性上非自明な場合にも注意が必要です。固定稿の局所議論は $\psi$ の位数が $\ell$ と互いに素であるとき、慣性元の値 $\zeta\ne1$ が $1-\zeta$ を単元にすることを使います。位数 $m$ が $\ell$ と互いに素なら

$$
0=1+\zeta+\cdots+\zeta^{m-1}.
$$

もし $\zeta\equiv1$ が剰余体で成立すれば右辺は $m$ に還元され、非零となり矛盾します。従って $1-\zeta$ は単元です。

慣性元が係数全体に $\zeta$ 倍として作用する場合、固定元 $x$ は $(1-\zeta)x=0$ を満たします。$1-\zeta$ は単元なので $x=0$ です。

$\ell$ 冪位数の捻りではこの論法を使えません。

## 5. 共役の符号と捻りの範囲

複素共役 $c$ は $c^2=1$ を満たします。$2$ が可逆なら $P_\pm=(1\pm c)/2$ により正負の部分へ分けられます。実際、

$$
P_\pm^2=\frac{1\pm2c+c^2}{4}=P_\pm,\qquad
P_+P_-=\frac{1-c^2}{4}=0,\qquad P_++P_-=1.
$$

さらに $cP_\pm=\pm P_\pm$ なので像は対応する符号の固有加群です。逆に $cx=\pm x$ なら $P_\pm x=x$ となります。しかし2進整数環では $1/2$ を掛けられません。

例えば $\mathbb Z_2^2$ で $c(x,y)=(y,x)$ とすると、正負の固有加群はそれぞれ

$$
\mathbb Z_2(1,1),\qquad \mathbb Z_2(1,-1)
$$

です。両者の和の各座標は同じ偶奇を持つので $(1,0)$ を含みません。逆に同じ偶奇なら係数 $(x+y)/2,(x-y)/2$ がともに2進整数となるので和に属します。

指数は2です。これは [RHP25の局所消失群の指標分解](../RHP25/index.md#thm-rhp25-character-selmer) の可逆性条件が必要な理由です。

[canonical finite.tex の捻り多項式](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/canonical/sections/finite.tex) はこれとは別の、$\ell$ 冪位数の動く捻りを扱います。

係数素点、許容長さ $\beta_i$、有限係数の切断 $M_0>\beta_i+1$、十分大きな剰余体、補助素点での慣性条件を設定し、同じ捻り $\psi$ の指定された有限個の冪について長さを抑える多項式を要求します。

$\ell$ 冪位数の根の $1-\zeta$ は一般に単元ではありません。固定した $\ell$ と $j$ だけを調べることと、$j=1,\ldots,m$ 全体で同時に局所条件を保つことを区別します。

## 6. 窓へ入れる前に揃えるもの

[RHP35の共通閾値による条件の結合](../RHP35/index.md#prop-rhp35-uniform-conjunction)を使うには、同じ候補に対する各条件の成立を要します。例えば二つの指標 $\psi_1,\psi_2$ に対して二条件の可否がそれぞれ （真、偽）、（偽、真） なら、個別の存在から同時成立は得られません。

| 入力 | 今回計算した部分 | 適用時に必要な部分 |
|---|---|---|
| OneChar・Count | 同一核の繊維数、共通整数の冪、跡の絶対値比較 | 実際の表現の純性、個数、高さ、変形環の長さ |
| 局所条件 | 不分岐商、慣性の単元差、2進符号の反例 | 実際の係数・局所型・Euler因子との同定 |
| 同時捻り | 量化と有限係数の切断の区別 | 共通の補助素点・多項式・捻りの供給 |

Liu v2 Part IV の自然言語再構成と canonical の多項式経路は、この三列の入力の型を照合して比較する必要があります。次講では OneChar の保型性入力を、階数3と階数4に分けます。

## 7. 演習

<a id="ex-rhp45-a1"></a>

### RHP45-A1 繊維の計算

- Level: A

$m=12$、$q=g^4$ とする。評価値と各重複数を求めよ。

<!-- solution-start -->
**詳細解答**

[同一核の指標評価の重複数](#prop-rhp45-fiber-size)に従い $d=12/\gcd(12,4)=3$。単元は $1,5,7,11$。法3では $1,2,1,2$ なので評価値は $\exp(-2\pi i/3)$ と $\exp(-4\pi i/3)$、各2回です。
<!-- solution-end -->

<a id="ex-rhp45-a2"></a>

### RHP45-A2 単射の判定

- Level: A

$m=10,d=5$ のとき一評価で指標を分離できるか。

<!-- solution-start -->
**詳細解答**

[同一核の指標評価の重複数](#prop-rhp45-fiber-size)により $\varphi(10)=4,\varphi(5)=4$。各繊維の大きさは1なので単射です。$d=m$ を要求する必要はありません。
<!-- solution-end -->

<a id="ex-rhp45-a3"></a>

### RHP45-A3 有限係数の長さ

- Level: A

$K=\mathbb Q_3$、$\mathcal O=\mathbb Z_3$、$a=10,n=4$ の有限係数商と可除係数商を求めよ。

<!-- solution-start -->
**詳細解答**

$a-1=9=3^2$ なので [有限係数と可除係数の局所商](#prop-rhp45-local-quotients) により $\min(4,2)=2$、有限係数商は $\mathbb Z_3/9\mathbb Z_3$、長さ2です。可除係数では $x+\mathbb Z_3$ の原像が $x/9+\mathbb Z_3$ なので商は零です。
<!-- solution-end -->

<a id="ex-rhp45-a4"></a>

### RHP45-A4 跡の非零差

- Level: A

$q=7,e=2,|z|=1$ のとき $|t(z)|$ の下界と、絶対値3以下の跡との差の下界を求めよ。

<!-- solution-start -->
**詳細解答**

[逆三角不等式](../../../基礎科目/F0/F0-00E2/index.md#thm-f0-00e2-reverse-triangle-inequality)から $|t(z)|\ge49-1-1/49=48-1/49$。さらに $|t(z)-u|\ge |t(z)|-|u|\ge45-1/49>0$ です。
<!-- solution-end -->

<a id="ex-rhp45-b1"></a>

### RHP45-B1 評価値の重複予算

- Level: B

$m=15,d=3$、$v_5(M)=3$ とし、重複度を含む付値予算の仮定を満たすとする。重複を含む長さ総和の上界を求めよ。

<!-- solution-start -->
**詳細解答**

[同一核の指標評価の重複数](#prop-rhp45-fiber-size) により $\varphi(15)=8,\varphi(3)=2$ なので $r=4$。[重複度を含む付値予算](#prop-rhp45-multiplicity-budget)により $2v_5(M^4)=2\cdot4\cdot3=24$ です。重複を無視した場合の上界6はこの仮定からは保証できません。ここで得た上界24は6の4倍です。
<!-- solution-end -->

<a id="ex-rhp45-b2"></a>

### RHP45-B2 2進の固有加群

- Level: B

$\mathbb Z_2^2$ の交換作用について、$(3,1)$ と $(2,1)$ が正負固有加群の和に入るか判定せよ。

<!-- solution-start -->
**詳細解答**

$(3,1)=2(1,1)+(1,-1)$ です。$(2,1)$ では係数が $3/2,1/2$ となり、いずれも $\mathbb Z_2$ に入りません。二座標の偶奇が異なるので別の整数係数表示もありません。
<!-- solution-end -->

<a id="ex-rhp45-b3"></a>

### RHP45-B3 慣性の単元条件

- Level: B

$\ell=5$ とし、$\zeta$ を位数5の根、$\mathcal O$ をそれを含む有限拡大の整数環とする。剰余体における $\zeta$ の値を求め、$1-\zeta$ が単元か判定せよ。

<!-- solution-start -->
**詳細解答**

標数5の剰余体では $X^5-1=(X-1)^5$ です。従って $\bar\zeta=1$、$1-\zeta$ は極大イデアルに入ります。位数が係数素数と互いに素の場合の議論は使えません。
<!-- solution-end -->

<a id="ex-rhp45-b4"></a>

### RHP45-B4 同時性の条件

- Level: B

候補 $a,b,c$ に対し第一条件の許容集合が $\{a,b\}$、第二が $\{b,c\}$、第三が $\{a,c\}$ とする。二条件ずつの成立と全条件の成立を比較せよ。

<!-- solution-start -->
**詳細解答**

二条件ずつの共通部分は $\{b\},\{c\},\{a\}$ と全て非空です。しかし三条件の共通部分は $\{b\}\cap\{a,c\}=\varnothing$ です。各ペアの供給を同時捻りの供給と同一視できません。
<!-- solution-end -->

<a id="ex-rhp45-c1"></a>

### RHP45-C1 窓の統合

- Level: C

$m=20,d=5$、$\ell=3$、共通整数 $M=3^4\cdot5$ とする。OneChar・Count の仮定を満たすとき全指標の正規化長さの上界を求めよ。

さらに $\mathcal O=\mathbb Z_3$ で局所作用 $a=28$ と切断 $n=2,4$ の局所商の長さを比較し、可除係数の結果だけで有限切断の評価を代用できるか述べよ。

<!-- solution-start -->
**詳細解答**

[同一核の指標評価の重複数](#prop-rhp45-fiber-size) により $\varphi(20)=8,\varphi(5)=4$ なので $r=2$ です。[重複度を含む付値予算](#prop-rhp45-multiplicity-budget) に従い、各繊維から一つずつ指標を選ぶ操作を二回行うと上界は

$$
2v_3(M^2)=2\cdot8=16
$$

です。

$a-1=27=3^3$ なので [有限係数と可除係数の局所商](#prop-rhp45-local-quotients)により $n=2$ で長さ2、$n=4$ で長さ3です。可除係数では27倍が全射なので商は零です。

従って可除係数の消失から有限切断の長さ零は導けません。実際の窓では係数と局所条件を一致させる必要があります。
<!-- solution-end -->

## 8. 次講へ

次は指標ごとの長さ評価を支える変形環と保型性を、残余表現の階数に注意して調べます。
