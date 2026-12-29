# PQC15 ML-KEM

前講の[暗黙的棄却を用いるFO型KEM](../PQC14/index.md#def-pqc14-fo-kem)では、平文から暗号化乱数を作り直すことで選択暗号文への対策を構成しました。ここではその考えを具体的な格子上の計算と結び付けます。目標は、鍵と暗号文の長さを自分で算出し、受信者がなぜ同じ鍵を復元できるのか、どの誤差が復元を妨げるのかを説明することです。

対象は2024年8月13日公表の [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) です。2025年11月17日の公表ページには将来の修正予定が記載されています。実装時には同ページの正誤表も参照してください。本講は数学的な係数表示による導出であり、実運用には検証済みのライブラリを使います。

## 1. 256個の係数を一つの元として扱う

[PQC12の2冪円分環とその有限剰余環](../PQC12/index.md#def-pqc12-cyclotomic) に $n=256,q=3329$ を代入します。

$$
R_q=(\mathbb Z/q\mathbb Z)[X]/(X^{256}+1).
$$

ここで $\mathbb Z_q=\mathbb Z/q\mathbb Z$ と書き、$X$ は多項式の不定元です。係数の通常代表元は $0,\ldots,q-1$、中心代表元は $-(q-1)/2,\ldots,(q-1)/2$ のうち同じ剰余類に属する唯一の整数です。小さい誤差の大きさには後者を使います。

元は次数255以下の多項式で表します。例えば $X^{255}X=-1$ です。積の係数は[負巡回乗算の係数行列](../PQC12/index.md#thm-pqc12-multiplication)で求められます。

正整数 $k$ は秘密ベクトルの多項式の個数であり、方式ごとに定まります。鍵生成時には独立一様な32バイトの種を取り、パラメータ $k$ を表す1バイトと連結してSHA3-512で64バイトに展開します。前半32バイトが行列の種 $\rho$、後半が秘密と誤差の抽出用の種です。公開行列 $A\in R_q^{k\times k}$ は $\rho$ から決定的に展開します。実際の規格は[数論変換（NTT）](../../FFT/FFT4/index.md#def-fft4-ntt) した表示で行列を直接抽出します。3329は256で割った余りが1ですが512で割った余りが257なので、全ての512次の根をこの有限体の中で使うことはできません。ML-KEMでは二次因子ごとの積を使うNTTを採用します。規格のNTT表示では変換された多項式を $\widehat f$ のように表します。$f$ は逆変換で戻した係数表示です。係数表示での積と同じ環の積を計算するため、本講では帽子を外した係数表示で議論します。

秘密や誤差の各係数は、独立な一様ビット $B_i,B_i'$ の差の和 $\sum_{i=1}^\eta(B_i-B_i')$ でモデル化される中心二項分布から抽出します。各差は $-1,0,1$ を確率 $1/4,1/2,1/4$ で取り、平均0、分散 $1/2$ です。独立な $\eta$ 個の和の分散は $\eta/2$、絶対値は高々 $\eta$ です。規格では種とSHAKEによる疑似乱数展開からこれらの係数を生成します。

以下の $d_u,d_v$ は暗号文の各係数に使うビット数で、$\eta_1,\eta_2$ はそれぞれ鍵・一時秘密、および暗号化誤差の抽出に使うパラメータです。

| 方式 | $k$ | $\eta_1$ | $\eta_2$ | $d_u$ | $d_v$ |
| --- | --- | --- | --- | --- | --- |
| ML-KEM-512 | 2 | 3 | 2 | 10 | 4 |
| ML-KEM-768 | 3 | 2 | 2 | 10 | 4 |
| ML-KEM-1024 | 4 | 2 | 2 | 11 | 5 |

## 2. 係数を短い整数で送る

3329通りの係数をそのまま送るには12ビット必要です。ところが復号には厳密な係数の一致でなく、誤差が小さいことだけが必要です。そこで円周上の位置を粗い目盛りで表し、受信側で近い点へ復元します。送信値への写像を $C_d$（圧縮）、受信値から環への写像を $D_d$（伸長）と書きます。$d$ は送るビット数です。

<a id="def-pqc15-compression"></a>

<!-- formal-statement-start -->
> **定義（圧縮と伸長の係数写像）**
>
> $q=3329$、整数 $1\le d<12$ とし、丸め $\lfloor x\rceil$ は最も近い整数（同距離なら上側）とする。$a\in\mathbb Z_q$ の代表元を $0\le a<q$ に取って

$$
C_d(a)=\left\lfloor\frac{2^d a}{q}\right\rceil\bmod 2^d,
$$

> とする。$0\le b<2^d$ に対して

$$
D_d(b)=\left\lfloor\frac{qb}{2^d}\right\rceil\bmod q
$$

> とする。多項式およびベクトルでは各係数に適用する。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc15-compression -->
**定義の確認**：$a=1000,d=4$ なら $16a/3329=16000/3329$ は4.8に近いので $C_4(1000)=5$。$D_4(5)=\lfloor16645/16\rceil=1040$ です。4ビットの値を送って40だけ違う値を復元しました。

$a=3328,d=4$ なら丸めた値は16なので $C_4(3328)=0$、$D_4(0)=0$ です。通常の整数差は大きいのに、剰余環では1だけ離れています。
<!-- definition-example-end -->

この巻き戻りを考慮し、円周距離を $\operatorname{dist}_q(a,b)=\min_{j\in\mathbb Z}|a-b+jq|$ と定めます。

<a id="thm-pqc15-rounding"></a>

<!-- formal-statement-start -->
> **定理（圧縮誤差の円周距離上界）**
>
> [圧縮と伸長の係数写像](#def-pqc15-compression) に対し、任意の $a$ について

$$
\operatorname{dist}_q(a,D_d(C_d(a)))\le \frac{q}{2^{d+1}}+\frac12.
$$
<!-- formal-statement-end -->

### 証明の見取り図

圧縮の丸めと伸長の丸めの2回を分けて評価します。

<!-- proof-start -->
### 証明

$b_*=\lfloor2^da/q\rceil$ と置くと $|b_*-2^da/q|\le1/2$ です。両辺に $q/2^d$ を掛けて

$$
\left|\frac{qb_*}{2^d}-a\right|\le\frac{q}{2^{d+1}}.
$$

$w_*=\lfloor qb_*/2^d\rceil$ とすれば $|w_*-qb_*/2^d|\le1/2$ です。三角不等式より

$$
|w_*-a|\le\frac{q}{2^{d+1}}+\frac12.
$$

$b_*$ と $C_d(a)$ の差は $2^d$ の整数倍なので、対応する伸長値の差は $q$ の整数倍です。従って $w_*\bmod q=D_d(C_d(a))$ であり、円周距離は $|w_*-a|$ 以下です。
<!-- proof-end -->

$d=10$ の場合上界は約2.126で、距離は整数なので高々2です。$d=4$ なら約104.532で高々104です。後者の方が大きな圧縮誤差を許しています。

## 3. 内部暗号の構成

[PQC12の係数剰余環上のModule-LWE標本](../PQC12/index.md#def-pqc12-mlwe) は、公開行列と秘密ベクトルの積に小さい誤差を足したものです。これを公開鍵に使います。32バイトの平文 $m$ は256ビットの列です。第 $i$ ビットを $m_i\in\{0,1\}$（$0\le i<256$）として、[伸長写像](#def-pqc15-compression) を係数ごとに適用します。

$$
D_1(m)=\sum_{i=0}^{255}D_1(m_i)X^i.
$$

ビット0は0、ビット1は $\lfloor3329/2\rceil=1665$ になります。

ベクトルは列として扱い、$T$ は転置です。例えば $As$ の第 $i$ 多項式は $\sum_{j=1}^k A_{ij}s_j$、$s^Tu$ は $\sum_{i=1}^k s_i u_i$ という環の元です。多項式どうしの積は [負巡回乗算](../PQC12/index.md#thm-pqc12-multiplication) で計算します。

<a id="def-pqc15-pke"></a>

<!-- formal-statement-start -->
> **定義（ML-KEMの内部公開鍵暗号）**
>
> 上の $R_q,k,\eta_1,\eta_2,d_u,d_v$ を用いる。鍵生成で $s,e\in R_q^k$ を中心二項分布のパラメータ $\eta_1$ で生成し、公開行列 $A$ に対して $t=As+e$ とする。公開情報は $(t,\rho)$、秘密情報は $s$ である。
>
> 暗号化では32バイトの乱数種から $y\in R_q^k$ を $\eta_1$、$e_1\in R_q^k,e_2\in R_q$ を $\eta_2$ で抽出する。係数表示で

$$
u=A^Ty+e_1,\qquad v=t^Ty+e_2+D_1(m).
$$

> 送信する情報は $(C_{d_u}(u),C_{d_v}(v))$ を符号化したバイト列である。復号側は伸長値 $\widetilde u,\widetilde v$ を求め、

$$
m'=C_1(\widetilde v-s^T\widetilde u)
$$

> の256ビットを返す。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc15-pke -->
**定義の確認**：演算を追うため定数多項式だけの玩具例を取ります。環の元が定数なら負巡回乗算は通常の整数の積を法 $q$ で取ることに一致します。$k=2$ として

$$
A=\begin{pmatrix}2&1\\0&3\end{pmatrix},
\quad s=(1,-1)^T,\quad e=(0,1)^T
$$

を選びます。各秘密・誤差係数は許容範囲内です。定義の鍵生成式は

$$
As=(2-1,0-3)^T=(1,-3)^T,
\quad t=As+e=(1,-2)^T
$$

です。$y=(1,1)^T,e_1=(0,0)^T,e_2=1$、ビット1とすれば、

$$
u=A^Ty+e_1=(2,1+3)^T=(2,4)^T,
$$

$$
v=t^Ty+e_2+D_1(1)=1-2+1+1665=1665.
$$

$d_u=10,d_v=4$ で圧縮すると、$C_{10}(2)=1,C_{10}(4)=1,C_4(1665)=8$。伸長後は $\widetilde u=(3,3)^T,\widetilde v=1665$。従って $\widetilde v-s^T\widetilde u=1665-(3-3)=1665$、$C_1(1665)=1$ で元のビットが得られました。残り255係数の平文を0とすることで多項式の式としても確認できます。固定行列・固定乱数の例は規格の鍵生成テストではありません。
<!-- definition-example-end -->

<a id="thm-pqc15-noise"></a>

<!-- formal-statement-start -->
> **定理（ML-KEM復号の残差恒等式）**
>
> [ML-KEMの内部公開鍵暗号](#def-pqc15-pke) について $\Delta_u=\widetilde u-u,\Delta_v=\widetilde v-v$ とすると、環の中で

$$
\widetilde v-s^T\widetilde u
=D_1(m)+e^Ty+e_2-s^Te_1+\Delta_v-s^T\Delta_u.
$$

> 右辺の $D_1(m)$ 以外の和を $N$ とし、各係数の中心代表元の絶対値が831以下なら、全ビットが正しく復号される。
<!-- formal-statement-end -->

### 証明の見取り図

大きな公開行列を含む項は相殺され、短い多項式と圧縮誤差の積だけが残ります。

<!-- proof-start -->
### 証明

$t=As+e$ を $v$ に代入すると

$$
v=(As)^Ty+e^Ty+e_2+D_1(m).
$$

$R_q$ は可換なので $(As)^Ty=s^TA^Ty$ です。実際、左辺の行列項は $\sum_i\sum_j A_{ij}s_jy_i$ であり、右辺は $\sum_j\sum_i s_j A_{ij}y_i$ で一致します。

$$
s^T\widetilde u=s^TA^Ty+s^Te_1+s^T\Delta_u.
$$

$v+\Delta_v$ からこれを引くと主張の恒等式が得られます。

ビット0の場合、代表元が $[-831,831]$ にあると $|2N/q|\le1662/3329<1/2$ なので $C_1(N)=0$ です。負の代表元を使っても $q$ を足すと丸め前の値が2増えるだけなので、最後の剰余は同じです。

ビット1の場合は $1665-831=834$ から $1665+831=2496$ の範囲にあり、

$$
\frac12<\frac{2\cdot834}{3329}\le\frac{2(1665+N)}{3329}
\le\frac{2\cdot2496}{3329}<\frac32.
$$

よって丸めは1になります。各係数でこの議論を適用すれば全ビットが復元されます。
<!-- proof-end -->

先ほどの例では $e^Ty=1,e_2=1,s^Te_1=0,\Delta_v=0,\Delta_u=(1,-1)^T$ なので $N=1+1-2=0$ です。

最悪値と平均値を区別しましょう。[負巡回積の係数誤差上界](../PQC12/index.md#thm-pqc12-error) は各係数の絶対値がそれぞれ $a,b$ 以下なら積の係数が $256ab$ 以下と教えます。整数係数に持ち上げてこの定理を適用し、法 $q$ の中心代表元に戻しても絶対値は増えません。例えば ML-KEM-768 の $e^Ty$ だけでも上界は $3\cdot256\cdot2\cdot2=3072$ です。これは831を超えるため、粗い最悪値評価では正当性を保証できません。実際には誤差の分布を使います。

係数の中心代表元を $N_i$ とし、正直な鍵・乱数・平文の下での確率を取ると、

$$
\Pr(m'\ne m)\le\sum_{i=0}^{255}\Pr(|N_i|>831).
$$

各係数の独立性を仮定せず、失敗事象が右辺の和事象に含まれることを使いました。圧縮誤差は入力と関係するため、独立な雑音と無条件に置き換えてはいけません。規格の失敗率評価はこの粗い上界とは別の分布解析に基づきます。

## 4. 共通鍵を生成する外側の構成

内部暗号K-PKEは独立した公開鍵暗号として利用することを規格が認めているわけではありません。外側で [暗黙的棄却を用いるFO型KEM](../PQC14/index.md#def-pqc14-fo-kem) と同様に再暗号化検査を行います。

カプセル化鍵（公開鍵）を $ek$、解除鍵（秘密鍵）を $dk$ と書きます。添字 $\mathrm{PKE}$ は内部暗号の鍵を区別するためのものです。$E(ek,m;r)$ は公開鍵・平文・固定された乱数種による決定的な内部暗号化、$D(dk,c)$ は秘密鍵と暗号文から平文を得る内部復号です。

$H$ はSHA3-256、$G$ はSHA3-512の出力を32バイトずつに分けた関数、$J$ はSHAKE256の32バイト出力を表します。$\Vert$ はバイト列の連結です。

<a id="def-pqc15-kem"></a>

<!-- formal-statement-start -->
> **定義（ML-KEMの鍵カプセル化構成）**
>
> [内部公開鍵暗号](#def-pqc15-pke) の鍵を $(ek_{\rm PKE},dk_{\rm PKE})$ とし、独立な32バイトの秘密種 $z$ を生成する。カプセル化鍵は $ek=ek_{\rm PKE}$、解除鍵は

$$
dk=dk_{\rm PKE}\Vert ek\Vert H(ek)\Vert z
$$

> である。カプセル化で一様な32バイト $m$ を生成し

$$
(K,r)=G(m\Vert H(ek)),\quad c=E(ek,m;r)
$$

> とする。解除側は $m'=D(dk_{\rm PKE},c)$ とし、保存された $h=H(ek)$ を使って $(K',r')=G(m'\Vert h)$、$c'=E(ek,m';r')$ を計算する。$c=c'$ なら $K'$、そうでなければ $J(z\Vert c)$ を返す。$E,D$ は規格の内部暗号であり、ここでは外側の入力検査を通過した正常な長さ・形式の入力を対象とする。
<!-- formal-statement-end -->

<!-- definition-example-start: def-pqc15-kem -->
**定義の確認**：公開の試験データで、32バイトの $m$ と800バイトの $ek$ から $H(ek)$ を求めると、次節の通り32バイトの $K,r$ が得られます。復号結果が同じ $m$ なら、解除側でもこの二つが同じになり、決定的な $E$ が同じ $c$ を再現します。一方、再暗号化が不一致なら、別の32バイト値 $J(z\Vert c)$ を選びます。元の鍵候補や失敗記号を返す構成ではありません。
<!-- definition-example-end -->

<a id="thm-pqc15-correctness"></a>

<!-- formal-statement-start -->
> **定理（ML-KEMの条件付き鍵一致）**
>
> 正しく生成された鍵について、[ML-KEMの鍵カプセル化構成](#def-pqc15-kem) の内部復号が元の $m$ を返せば、解除で得る共有鍵はカプセル化で得た $K$ と一致する。従って鍵不一致確率は内部復号の失敗確率以下である。
<!-- formal-statement-end -->

### 証明の見取り図

元の平文と公開鍵のハッシュが同じなら、ハッシュによる鍵と乱数の導出も同じです。

<!-- proof-start -->
### 証明

$m'=m,h=H(ek)$ なら $G(m'\Vert h)=G(m\Vert H(ek))$ です。出力を同じ位置で二分するので $(K',r')=(K,r)$。内部暗号の暗号化は乱数種まで固定すると決定的です。従って $c'=E(ek,m;r)=c$ となり解除は $K'=K$ を返します。

この含意の対偶により、鍵不一致事象は内部復号失敗事象に含まれます。両辺の確率を取れば上界が従います。
<!-- proof-end -->

[FO型KEMの古典ROM安全性](../PQC14/index.md#thm-pqc14-fo-rom) は完全正当性を仮定した簡約モデルでした。ここでは復号失敗があり、さらに量子敵対者の問い合わせを考えるため、その定理を直接適用できません。Module-LWEに関する困難性仮定、ハッシュの理想化、失敗の扱いを含む別の安全性解析が必要です。規格の採用を数学的な無条件安全性と混同しません。

## 5. バイト長と試験ベクトル

256係数を各12ビットで表すと $256\cdot12/8=384$ バイト。$ek$ はNTT表示の $t$ が $k$ 個と $\rho$ の32バイトなので $384k+32$。$dk$ はさらに秘密ベクトル $384k$ とハッシュ・秘密種各32バイトを持つので $768k+96$ です。

暗号文は $u$ が $k$ 多項式、$v$ が1多項式なので $32(kd_u+d_v)$ バイトです。

| 方式 | $ek$ | $dk$ | $c$ | $K$ |
| --- | ---: | ---: | ---: | ---: |
| ML-KEM-512 | 800 | 1632 | 768 | 32 |
| ML-KEM-768 | 1184 | 2400 | 1088 | 32 |
| ML-KEM-1024 | 1568 | 3168 | 1568 | 32 |

例えばML-KEM-1024では $32(4\cdot11+5)=1568$ となります。鍵の長さは規格の安全性カテゴリそのものではありません。

試験ベクトルは、指定された入力に対する既知の期待出力です。[NIST ACVPの公開試験データ](https://github.com/usnistgov/ACVP-Server/tree/c719d09ba78c58c8a2083f0967c23fafb2e088bc/gen-val/json-files/ML-KEM-encapDecap-FIPS203) の tgId=1, tcId=1 はML-KEM-512のカプセル化です。prompt.jsonの $ek,m$ を16進文字列からバイト列へ変換し、次の部分検査を行えます。

```python
import hashlib

# prompt.json の testGroups[0]["tests"][0] を test とする
ek = bytes.fromhex(test["ek"])
m = bytes.fromhex(test["m"])
assert len(ek) == 800 and len(m) == 32
h = hashlib.sha3_256(ek).digest()
g = hashlib.sha3_512(m + h).digest()
K, r = g[:32], g[32:]
assert K.hex() == (
    "750762fff91f75f35af36cda90e5a77d"
    "1f2c93b3f82135f4279eef169b234270"
)
```

中間値 $h$ は次の16進値です。

```text
6d53482c70673ff3e54891b504e4e394ca7def747c9e240bd11eeed414e33ceb
```

さらに同じ試験データのカプセル化全体を、OpenSSL 3.5.5の試験用乱数指定で再現できます。固定された $m$ は公開試験専用です。通常の通信では独立な新しい乱数を使います。

```python
import json
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

def test_case(filename):
    data = json.loads(Path(filename).read_text())
    group = next(g for g in data["testGroups"] if g["tgId"] == 1)
    return next(t for t in group["tests"] if t["tcId"] == 1)

test = test_case("prompt.json")
expected = test_case("expectedResults.json")
ek = bytes.fromhex(test["ek"])
m = bytes.fromhex(test["m"])

# DERのタグ・長さ・値を連結する。
def tlv(tag, data):
    n = len(data)
    if n < 128:
        length = bytes([n])
    else:
        size = (n.bit_length() + 7) // 8
        length = bytes([128 + size]) + n.to_bytes(size, "big")
    return bytes([tag]) + length + data

# ML-KEM-512のアルゴリズムOIDを付けた公開鍵。
oid = bytes.fromhex("0609608648016503040401")
spki = tlv(0x30, tlv(0x30, oid) + tlv(0x03, b"\x00" + ek))
with TemporaryDirectory() as folder:
    p = Path(folder)
    (p / "ek.der").write_bytes(spki)
    subprocess.run([
        "openssl", "pkeyutl", "-encap", "-pubin",
        "-inkey", str(p / "ek.der"), "-keyform", "DER",
        "-pkeyopt", "hexikme:" + m.hex(),
        "-out", str(p / "c.bin"), "-secret", str(p / "k.bin"),
    ], check=True)
    c = (p / "c.bin").read_bytes()
    K = (p / "k.bin").read_bytes()
    assert c == bytes.fromhex(expected["c"])
    assert K == bytes.fromhex(expected["k"])
    print(len(c), len(K), hashlib.sha256(c).hexdigest())
```

この試験では暗号文768バイト、共有鍵32バイトが期待値と全バイト一致し、暗号文のSHA-256は次の値です。

```text
9673a71995ec98196a92ff86bdce1c280610908467693644eb274fc2eef91ee9
```

この一つの試験はカプセル化の確認です。規格への全面的な適合性の検査には、他のパラメータ、解除、鍵生成、異常入力、符号化も検査する必要があります。

## 演習

<a id="pqc15-a01"></a>
### PQC15-A01 中心二項分布
- Level: A

パラメータ3の中心二項分布の係数の平均、分散、値域を求めよ。

<!-- solution-start -->
**詳細解答**

各差は平均0、二乗の期待値は $1/4+1/4=1/2$ です。3個の独立な差の和なので平均0、分散 $3/2$。最小値は $-3$、最大値は3で、中間の整数もビットの選び方で実現します。
<!-- solution-end -->

<a id="pqc15-a02"></a>
### PQC15-A02 係数の圧縮
- Level: A

$q=3329,d=4,a=2000$ について圧縮・伸長・距離を求めよ。

<!-- solution-start -->
**詳細解答**

[圧縮と伸長の係数写像](#def-pqc15-compression) より $32000/3329$ は9.61に近く、$C_4(2000)=10$。$D_4(10)=\lfloor33290/16\rceil=2081$。距離は81であり、104以下です。
<!-- solution-end -->

<a id="pqc15-a03"></a>
### PQC15-A03 公開鍵と暗号文の長さ
- Level: A

ML-KEM-768のカプセル化鍵と暗号文の長さを導け。

<!-- solution-start -->
**詳細解答**

$k=3,d_u=10,d_v=4$。公開鍵は12ビット係数の多項式3個と32バイトの種なので $3\cdot384+32=1184$ バイト。暗号文は $32(3\cdot10+4)=1088$ バイトです。
<!-- solution-end -->

<a id="pqc15-a04"></a>
### PQC15-A04 ビットの判定
- Level: A

$C_1(800),C_1(900),C_1(3000)$ を求めよ。

<!-- solution-start -->
**詳細解答**

[圧縮と伸長の係数写像](#def-pqc15-compression) より丸め前はそれぞれ $1600/3329<1/2$、$1800/3329>1/2$ かつ $<3/2$、$6000/3329>3/2$ かつ $<2$。丸め値は0,1,2で、2を法とする剰余は0,1,0です。
<!-- solution-end -->

<a id="pqc15-b01"></a>
### PQC15-B01 圧縮誤差の整数上界
- Level: B

$d=11,5$ の円周距離上界を整数で求めよ。

<!-- solution-start -->
**詳細解答**

[圧縮誤差の円周距離上界](#thm-pqc15-rounding) により $d=11$ なら $3329/4096+1/2=1.3127\ldots$ なので高々1。$d=5$ なら $3329/64+1/2=52.515625$ なので高々52です。
<!-- solution-end -->

<a id="pqc15-b02"></a>
### PQC15-B02 残差の具体計算
- Level: B

定数多項式で $k=2,A=\begin{pmatrix}1&2\\3&1\end{pmatrix},s=(1,0)^T,e=(1,-1)^T,y=(0,1)^T,e_1=(1,0)^T,e_2=0$、ビット0とする。$d_u=10,d_v=4$ で復号せよ。

<!-- solution-start -->
**詳細解答**

[内部公開鍵暗号](#def-pqc15-pke) の鍵生成式と暗号化式に代入します。

$$
As=(1,3)^T,\quad t=As+e=(2,2)^T,
$$

$$
u=A^Ty+e_1=(3,1)^T+(1,0)^T=(4,1)^T,
\quad v=t^Ty+e_2+D_1(0)=2.
$$

[圧縮と伸長の係数写像](#def-pqc15-compression) より $C_{10}(4)=1,C_{10}(1)=0,C_4(2)=0$ です。$D_{10}(1)=3,D_{10}(0)=D_4(0)=0$ なので伸長値は $\widetilde u=(3,0)^T,\widetilde v=0$。復号の入力は $0-(1,0)(3,0)^T=-3$ で $C_1(-3\bmod3329)=0$ です。

別の計算でも確認します。$\Delta_u=(-1,-1)^T,\Delta_v=-2$ なので、[ML-KEM復号の残差恒等式](#thm-pqc15-noise) に代入すると

$$
N=(-1)+0-1-2+1=-3.
$$

ここで $e^Ty=-1$、$s^Te_1=1$、$s^T\Delta_u=-1$ であり、直接計算と一致します。
<!-- solution-end -->

<a id="pqc15-b03"></a>
### PQC15-B03 失敗確率の評価
- Level: B

各係数の誤差の中心代表元の絶対値が831を超える確率が高々 $2^{-150}$ であると仮定する。内部復号と鍵不一致の確率を評価せよ。

<!-- solution-start -->
**詳細解答**

[残差恒等式](#thm-pqc15-noise) の十分条件から復号失敗は256個の事象の和に含まれます。和事象の確率は各事象の確率の和以下なので $256\cdot2^{-150}=2^{-142}$ 以下です。[条件付き鍵一致](#thm-pqc15-correctness) により鍵不一致も $2^{-142}$ 以下。これは仮定した尾確率からの計算であり、規格の実際の尾確率ではありません。
<!-- solution-end -->

<a id="pqc15-c01"></a>
### PQC15-C01 圧縮と正当性の設計
- Level: C

中心代表元の係数絶対値が $|e^Ty+e_2-s^Te_1|\le700$、$|s^T\Delta_u|\le30$ と仮定する。$d_v=4,5$ で十分条件を満たすか。満たさない場合は失敗を断定できるか。さらに $c'\ne c$ のときの解除結果を答えよ。

<!-- solution-start -->
**詳細解答**

各係数で三角不等式を適用します。[圧縮誤差の円周距離上界](#thm-pqc15-rounding) から $d_v=4$ の誤差は104以下、$d_v=5$ は52以下です。[残差恒等式](#thm-pqc15-noise) の残差の中心代表元は各和の整数代表元以下の絶対値を持ちます。従って上界はそれぞれ $700+30+104=834$ と $700+30+52=782$。前者は831を超えるのでこの評価だけでは保証できず、実際の符号相殺などにより成功する可能性があります。後者は831以下なので正しい復号が保証されます。[鍵カプセル化構成](#def-pqc15-kem) では再暗号化が不一致なら $J(z\Vert c)$ を返します。
<!-- solution-end -->

## 参考文献

- NIST, [FIPS 203 (2024)](https://doi.org/10.6028/NIST.FIPS.203), Sections 4–8.
- NIST, [ACVP ML-KEM JSON specification](https://pages.nist.gov/ACVP/draft-celi-acvp-ml-kem.html).

次講では鍵カプセル化から署名へ進みます。
