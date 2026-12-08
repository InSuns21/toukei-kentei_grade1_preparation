# DREAM THEATER 耐量子計算機暗号（PQC1–PQC20・全20講）

設計確定: 2026-12-09。状態: 未着手。横断履修ルート: [現代数理暗号理論](./DREAM_THEATER_MODERN_MATHEMATICAL_CRYPTOGRAPHY_ROUTE_PLAN.md)。

## 中心問い・前提・文献

MCR4–8/15/20/21/27–31/33–34の該当部分、線形代数の基底・内積・Gram–Schmidt・行列式、RNG/FLD/MODの必要結果、HDPの集中評価、FFT1–4（NTT）、EC4/7/8（同種写像分岐）。量子敵対者の詳細はQCR1–3へ接続し、循環させない。

[Hoffstein–Pipher–Silverman](https://link.springer.com/book/10.1007/978-1-4939-1711-2)、[Peikert survey](https://web.eecs.umich.edu/~cpeikert/)、[Boneh–Shoup §17](https://toc.cryptobook.us/)、[NIST PQC project](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post_Quantum_Cryptography-Standardization)、[NIST FIPS公表](https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved/)。幾何→困難性→構成→規格を分離。規格は執筆時の版とerrataを固定する。

## 講義構成と証明責務（全20講）

### 格子・符号・ハッシュ・その他の耐量子方式（PQC1–PQC20、20講）

| ID・講題 | 到達点・証明責務 |
|---|---|
| PQC1 耐量子安全性と仮定の地図 | 量子PPTと古典/量子oracleアクセスの区別、Shor/Groverの影響はQCRと照合、PQCとQKDの区別 |
| PQC2 格子の基底と双対格子 | 格子・基本領域・covolume・双対、整数基底変換の判定を具体例で証明 |
| PQC3 格子の幾何 | Minkowskiの凸体定理（Blichfeldt補題から）、逐次最小値と体積評価 |
| PQC4 SVP・CVP・格子簡約 | 問題の探索・判定・近似版、Gram–Schmidt、Babai近似の条件 |
| PQC5 LLLアルゴリズム | サイズ簡約・Lovász条件・停止と近似保証、整数bit計算量の条件 |
| PQC6 格子問題の困難性と評価 | q-ary格子、BKZ/篩のモデル・見積りの限界、最悪時困難性と実際の分布を区別 |
| PQC7 離散Gaussianと平滑化 | 正規化・Poisson和公式の必要条件・smoothing parameter、tail評価とサンプリング |
| PQC8 SISとハッシュ | SISの定義、短い核ベクトルと衝突の帰着、平均時問題とworst-case結果の仮定 |
| PQC9 LWEの定式化 | search/decision LWE・誤差・modulus・サンプル数、簡単な分布計算とLPNとの違い |
| PQC10 LWEの困難性帰着 | Regev型worst-case→average-caseの対象・量子/古典帰着・近似率、核心補題を分割し原典の外部責務を明示 |
| PQC11 LWE公開鍵暗号 | Regev暗号の正当性と復号誤差上界、decision-LWEからIND-CPA帰着 |
| PQC12 Ring-LWE・Module-LWE | 円分環・canonical embeddingと係数埋込み、ring/module仮定の相違、構造を保つ誤差条件 |
| PQC13 NTRUと多項式演算 | 環上の逆元と短い係数による復号、NTTの条件（FFT参照）、構造化仮定と限界 |
| PQC14 CCA KEMとFujisaki–Okamoto変換 | 再暗号化検査、暗黙的棄却、復号失敗・ROM/QROMの仮定、簡約モデルの証明 |
| PQC15 ML-KEM | FIPS 203の行列・多項式・圧縮・復号誤差、内部PKEとKEMの区別、test vector |
| PQC16 格子署名とML-DSA | SIS/MSIS・rejection sampling・署名検証の式、FIPS 204、分布漏洩防止と帰着条件 |
| PQC17 古典符号理論と復号困難性 | 線形符号・生成/検査行列・Hamming距離・syndrome decoding、最小距離と訂正半径 |
| PQC18 符号ベース暗号 | McEliece/Niederreiterの正当性、Goppa符号の必要構造、HQCの構文と規格化状況の区別 |
| PQC19 ハッシュベース署名とSLH-DSA | WOTS+/FORS/Merkle hypertreeの役割、状態付きと状態なし、FIPS 205の保証範囲 |
| PQC20 多変数・同種写像・移行評価 | MQ問題、同種写像グラフとEC4、破綻した方式と現行候補を区別、FN-DSA等の規格状況・hybrid移行・仮定比較 |

## 執筆・完了ゲート

- 設計のみ、未着手。章IDは予約候補で、着手前に実在ID・DAG・直接prerequisiteの章本文とstable anchorを照合する。章・manifest・公開目次は未作成。初回着手時にPLANをplans_progressへ移し、系列manifestを初期化して参照を同時更新する。
- 各講の主要定義は動機→定義→具体例→反例→定理→証明→演習の順を基本とする。安全性ゲームではセキュリティパラメータ、入力・乱数・敵対者の計算量、oracleの問い合わせ制約、確率空間、advantageの規約、正当性誤差を明記する。帰着は敵対者を実際に構成して分布・成功確率・計算量・損失を検算する。
- 既存の定理は使用箇所で実在stable anchorを参照。前提章の全講必修化を避ける。困難性仮定、証明済み帰着、理想モデル、標準化済み仕様、実装上の仮定を区別する。外部の深い定理（HILL・一般PCP・Regevの全帰着等）を完全証明と称さない。黒箱は正確な定理・仮定・原典・利用範囲と未展開部分を明示し、本講の中心構成の証明を置換しない。
- 各講は最低A4/B3/C1の独自演習と全詳細解答。例：小さな有限群・有限体、ゲームのhybrid、正当性計算、仮定を落とした反例、帰着の再構成。全証明・全演習の再計算、完成稿の別観点再読、初出・リンク・DAG監査を実施する。規格や研究の状態は執筆時に再確認する。
- 教育用計算は小規模な公開・合成データと公開test vectorで正当性を検証する。玩具パラメータ・自作実装は実用安全性を保証しない。実運用は審査済みライブラリを使う。
- chapter.yaml / knowledge.yaml / 本文 / 目次 / manifestを同一PRで更新し、変更区分Cの必須査読とCIを通す。全講完了後に部間の依存・重複・安全性モデル・出典・公開導線を横断監査してplan_doneへ移動する。
