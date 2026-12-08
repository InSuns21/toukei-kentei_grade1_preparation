# DREAM THEATER ゼロ知識証明・証明システム（ZKP1–ZKP16・全16講）

設計確定: 2026-12-09。状態: 未着手。横断履修ルート: [現代数理暗号理論](./DREAM_THEATER_MODERN_MATHEMATICAL_CRYPTOGRAPHY_ROUTE_PLAN.md)。

## 中心問い・前提・文献

CPLX3/7/14/18/20、MCR3–7/15/16/20/30/34/37、有限体FLD3、FFT1–4（多項式評価）、必要時ACOMPの算術回路。pairingが必要な講はMCR34を必須にする。

[Thaler, Proofs, Arguments, and Zero-Knowledge](https://people.cs.georgetown.edu/jthaler/ProofsArgsAndZK.html)、[Stanford CS355](https://cs355.stanford.edu/)、[Boneh–Shoup §§18–20](https://toc.cryptobook.us/)。対話・シミュレータ・抽出器を区別してから算術化と簡潔性へ進む。

## 講義構成と証明責務（全16講）

### 対話型証明からSNARK・STARK（ZKP1–ZKP16、16講）

| ID・講題 | 到達点・証明責務 |
|---|---|
| ZKP1 対話型証明とargument | 完全性・健全性・統計/計算量的健全性、量化順序とround、簡単な対話例 |
| ZKP2 ゼロ知識とシミュレーション | 完全/統計/計算量的ZK、honest verifierと悪意ある検証者、graph isomorphismの証明 |
| ZKP3 知識証明とΣプロトコル | special soundness・special HVZK、Schnorrの抽出とシミュレーションを再導出（署名はMCR32） |
| ZKP4 一般NPのゼロ知識 | 3-coloringのコミットメント型構成、健全性・シミュレーション・反復の条件 |
| ZKP5 Fiat–Shamir変換とNIZK | ROM/CRSの差、challenge導出、抽出・シミュレーション条件、一般の標準モデルと混同しない |
| ZKP6 有限体多項式と算術化 | Schwartz–Zippel、Boolean回路から算術制約、有限体と整数のrange条件 |
| ZKP7 多重線形拡張とsum-check | 多重線形補間、sum-checkの完全性・健全性、次数・round誤差 |
| ZKP8 GKRプロトコル | 層状算術回路、wiring predicate、sum-checkの再帰と検証者費用 |
| ZKP9 PCP・IOPと近接性 | oracle proofの構文、query/誤差と近接性、PCP定理は外部責務を明示し小さな検査を構成 |
| ZKP10 多項式コミットメント | binding/hiding/evaluation proof、KZGのpairing検証と仮定・trusted setup |
| ZKP11 内積argumentとBulletproofs | 内積の半分割・folding、range proofの制約、検証費用とsetupの差 |
| ZKP12 R1CS・QAPとSNARK | 制約行列から多項式の割切り条件、SNARKの定義・知識健全性と簡潔性 |
| ZKP13 pairingベースSNARK | Groth16型の検証等式と完全性、代数的/知識仮定の証明責務とsetupの境界 |
| ZKP14 低次数検査とFRI | Reed–Solomon評価・距離（PQC17または本講の補題）、folding、soundnessのモデルと誤差 |
| ZKP15 STARKと透明な証明 | AIR/trace、composition polynomial、Merkle commitmentとFRI、hash/ROM/耐量子性の留保 |
| ZKP16 再帰・folding・研究論文講読 | 再帰証明・incremental verifiable computation・Nova型foldingの核心等式、ZK/簡潔性/証明者費用の比較と証明監査 |

## 執筆・完了ゲート

- 設計のみ、未着手。章IDは予約候補で、着手前に実在ID・DAG・直接prerequisiteの章本文とstable anchorを照合する。章・manifest・公開目次は未作成。初回着手時にPLANをplans_progressへ移し、系列manifestを初期化して参照を同時更新する。
- 各講の主要定義は動機→定義→具体例→反例→定理→証明→演習の順を基本とする。安全性ゲームではセキュリティパラメータ、入力・乱数・敵対者の計算量、oracleの問い合わせ制約、確率空間、advantageの規約、正当性誤差を明記する。帰着は敵対者を実際に構成して分布・成功確率・計算量・損失を検算する。
- 既存の定理は使用箇所で実在stable anchorを参照。前提章の全講必修化を避ける。困難性仮定、証明済み帰着、理想モデル、標準化済み仕様、実装上の仮定を区別する。外部の深い定理（HILL・一般PCP・Regevの全帰着等）を完全証明と称さない。黒箱は正確な定理・仮定・原典・利用範囲と未展開部分を明示し、本講の中心構成の証明を置換しない。
- 各講は最低A4/B3/C1の独自演習と全詳細解答。例：小さな有限群・有限体、ゲームのhybrid、正当性計算、仮定を落とした反例、帰着の再構成。全証明・全演習の再計算、完成稿の別観点再読、初出・リンク・DAG監査を実施する。規格や研究の状態は執筆時に再確認する。
- 教育用計算は小規模な公開・合成データと公開test vectorで正当性を検証する。玩具パラメータ・自作実装は実用安全性を保証しない。実運用は審査済みライブラリを使う。
- chapter.yaml / knowledge.yaml / 本文 / 目次 / manifestを同一PRで更新し、変更区分Cの必須査読とCIを通す。全講完了後に部間の依存・重複・安全性モデル・出典・公開導線を横断監査してplan_doneへ移動する。
