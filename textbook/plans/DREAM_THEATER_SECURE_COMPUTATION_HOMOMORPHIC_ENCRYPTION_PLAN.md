# DREAM THEATER 秘密計算・完全準同型暗号（MPC1–MPC20・全20講）

設計確定: 2026-12-09。状態: 未着手。横断履修ルート: [現代数理暗号理論](./DREAM_THEATER_MODERN_MATHEMATICAL_CRYPTOGRAPHY_ROUTE_PLAN.md)。

## 中心問い・前提・文献

MCR2–7/13–20/24/26/27/30/37、FLD3・線形代数、ZKP3–5（悪意あるモデル）、PQC9–13（FHE部分だけ）。秘密分散単独のためにPQCやZKP全講を必修にしない。

[Evans–Kolesnikov–Rosulek](https://securecomputation.org/)、[Boneh–Shoup §§22–23](https://toc.cryptobook.us/)、[Stanford CS355](https://cs355.stanford.edu/)、[MIT advanced cryptography catalog](https://catalog.mit.edu/schools/engineering/electrical-engineering-computer-science/)。シミュレーションを先に、MPCとFHEの異なる安全性・性能尺度を分離。

## 講義構成と証明責務（全20講）

### 秘密分散・MPC・FHE・プライバシー（MPC1–MPC20、20講）

| ID・講題 | 到達点・証明責務 |
|---|---|
| MPC1 秘密分散 | 加法分散とShamir閾値分散、Lagrange補間、任意の閾値未満の独立性を証明 |
| MPC2 検証可能秘密分散と閾値暗号 | Feldman型検証の等式と計算量的hidingの限界、閾値復号・署名の構成 |
| MPC3 理想世界・現実世界 | functionality・view・静的/適応的、半正直/悪意ある、シミュレーションの量化順序 |
| MPC4 Oblivious transfer | 1-out-of-2 OTの両側秘匿、公開鍵を用いた限定モデルの構成・証明 |
| MPC5 OT拡張 | 相関行列とPRG、base OTから多数OTへの帰着、悪意あるモデルの追加検査 |
| MPC6 Garbled circuit | wire label・gate table・point-and-permute、回路評価の正当性とprivacyの証明 |
| MPC7 Yao二者計算 | OTとgarblingの合成、双方のviewをシミュレート、出力・abortの境界 |
| MPC8 算術回路とBGW | Shamir加法・乗法の次数増大、degree reduction、受動敵対者の閾値 |
| MPC9 Beaver tripleと前処理 | マスクした差の公開と乗算等式、前処理の独立性、通信量とround |
| MPC10 悪意あるMPCとSPDZ型認証 | 共有MAC・整合性検査、失敗確率、ZKPとの接続、能動安全性の閾値条件 |
| MPC11 合成・UCと公平性 | environmentとsimulator、stand-aloneとUC、setup・公平性・guaranteed outputの不可能性境界 |
| MPC12 PIR・PSIと応用 | 検索・集合積のfunctionality、漏洩と通信、代表的な限定モデルの構成 |
| MPC13 部分準同型暗号 | Paillierの加法準同型の証明、正当性とDCR仮定、可鍛性とCCAの緊張 |
| MPC14 LWE準同型計算 | 加算・乗算・noise growth、復号正当性の不等式と回路深さ |
| MPC15 leveled FHEとGSW | gadget decomposition、行列暗号文の乗算、誤差の伝播、IND-CPAの仮定 |
| MPC16 鍵切替・modulus switching | 鍵変換の等式・誤差上界・rounding、evaluation keyと鍵依存メッセージ仮定 |
| MPC17 bootstrappingとFHE | 復号回路を暗号下で評価する構成、compactness・circular security等の仮定を明記 |
| MPC18 BFV・BGV・CKKS | 整数/近似算術、packing・rescaling・誤差台帳、CKKSの精度と暗号安全性を分離 |
| MPC19 機能暗号・差分プライバシーとの接続 | functional encryptionの構文と限定的構成、DPの隣接関係・ε/δ・合成、暗号秘匿との違い |
| MPC20 秘密計算の統合設計・研究査読 | MPC/FHE/TEE（境界のみ）比較、固定小回路の正当性・誤差・通信・費用の再現、論文の仮定と保証を査読 |

## 執筆・完了ゲート

- 設計のみ、未着手。章IDは予約候補で、着手前に実在ID・DAG・直接prerequisiteの章本文とstable anchorを照合する。章・manifest・公開目次は未作成。初回着手時にPLANをplans_progressへ移し、系列manifestを初期化して参照を同時更新する。
- 各講の主要定義は動機→定義→具体例→反例→定理→証明→演習の順を基本とする。安全性ゲームではセキュリティパラメータ、入力・乱数・敵対者の計算量、oracleの問い合わせ制約、確率空間、advantageの規約、正当性誤差を明記する。帰着は敵対者を実際に構成して分布・成功確率・計算量・損失を検算する。
- 既存の定理は使用箇所で実在stable anchorを参照。前提章の全講必修化を避ける。困難性仮定、証明済み帰着、理想モデル、標準化済み仕様、実装上の仮定を区別する。外部の深い定理（HILL・一般PCP・Regevの全帰着等）を完全証明と称さない。黒箱は正確な定理・仮定・原典・利用範囲と未展開部分を明示し、本講の中心構成の証明を置換しない。
- 各講は最低A4/B3/C1の独自演習と全詳細解答。例：小さな有限群・有限体、ゲームのhybrid、正当性計算、仮定を落とした反例、帰着の再構成。全証明・全演習の再計算、完成稿の別観点再読、初出・リンク・DAG監査を実施する。規格や研究の状態は執筆時に再確認する。
- 教育用計算は小規模な公開・合成データと公開test vectorで正当性を検証する。玩具パラメータ・自作実装は実用安全性を保証しない。実運用は審査済みライブラリを使う。
- chapter.yaml / knowledge.yaml / 本文 / 目次 / manifestを同一PRで更新し、変更区分Cの必須査読とCIを通す。全講完了後に部間の依存・重複・安全性モデル・出典・公開導線を横断監査してplan_doneへ移動する。
