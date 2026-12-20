# DREAM THEATER 現代数理暗号理論：横断履修ルート（全106講）

2026-12-09 設計確定。MCRは完了、QCRは進行中。各系列の進捗は個別PLAN・manifestを参照。学部後半から修士課程・博士初期の研究講読へ。安全性の定義・帰着・数学的構成・具体的評価を自力で再現する。既存章は新規講数に計上しない。各独立科目が本文・証明・演習を所有し、本PLANは履修接続と総合到達判定を担当する。

| 系列 | 正本PLAN | 新規講数 | ID |
|---|---|---:|---|
| MCR | [現代暗号理論 I・II・III](../plan_done/DREAM_THEATER_MODERN_CRYPTOGRAPHY_I_III_PLAN.md) | 40 | MCR1–MCR40 |
| PQC | [耐量子計算機暗号](../plans_progress/DREAM_THEATER_POST_QUANTUM_CRYPTOGRAPHY_PLAN.md) | 20 | PQC1–PQC20 |
| ZKP | [ゼロ知識証明・証明システム](DREAM_THEATER_ZERO_KNOWLEDGE_PROOF_SYSTEMS_PLAN.md) | 16 | ZKP1–ZKP16 |
| MPC | [秘密計算・完全準同型暗号](DREAM_THEATER_SECURE_COMPUTATION_HOMOMORPHIC_ENCRYPTION_PLAN.md) | 20 | MPC1–MPC20 |
| QCR | [量子暗号理論](../plans_progress/DREAM_THEATER_QUANTUM_CRYPTOGRAPHY_PLAN.md) | 10 | QCR1–QCR10 |
| 合計 | 5系列・7部 | 106 | |

MCR I/II/III は12+8+20講。PQC20、ZKP16、MPC20、QCR10。講数は現行設計で確定し、執筆時に非自明な証明責務が増える場合のみ理由を記録し再設計する。

## 参照文献と設計判断

- [Boneh–Shoup v0.6 (2023)](https://toc.cryptobook.us/): 共通鍵・公開鍵・protocolの三段構成。安全性・認証・鍵交換・閾値/MPCを基幹と発展へ配分。
- [Katz–Lindell 改訂3版 (2025)](https://www.routledge.com/Introduction-to-Modern-Cryptography-Revised-Third-Edition/Katz-Lindell/p/book/9781032496795): ゲーム・仮定・帰着を先に置き、構成を後にする。 [Hoffstein–Pipher–Silverman 第2版](https://link.springer.com/book/10.1007/978-1-4939-1711-2): 数論・楕円曲線・格子の計算と正当性を補強。
- 高木剛『現代暗号理論』（岩波、2024）、安永憲司『[暗号理論入門](https://www.morikita.co.jp/books/mid/008421)』（2024）、國廣ほか『暗号の理論と技術』（講談社、2024）。[東大数理科学研究科2025の公開シラバス](https://catalog.he.u-tokyo.ac.jp/detail?code=45901-106&year=2025) と[電通大2026](https://kyoumu.office.uec.ac.jp/syllabus/2026/33/33_25132224.html)を参照し、国内の証明可能安全性・数理的導入との整合を確認。
- [Stanford CS255](https://cs255.stanford.edu/syllabus.html)、[CS355](https://cs355.stanford.edu/)、[MIT大学院科目](https://catalog.mit.edu/schools/engineering/electrical-engineering-computer-science/)を範囲比較に使用。基礎だけでは不足するZK、格子、MPC/FHEを独立科目へ。
- [Peikert (2016)](https://web.eecs.umich.edu/~cpeikert/)、[NIST PQC](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post_Quantum_Cryptography-Standardization): 格子の幾何・worst-case帰着・実際の標準を別講にする。FIPS 203/204/205は2024-08-13公表、その他の候補や規格は執筆時に更新。
- [Thaler](https://people.cs.georgetown.edu/jthaler/ProofsArgsAndZK.html)、[Evans–Kolesnikov–Rosulek](https://securecomputation.org/)、[Vidick–Wehner](https://www.cambridge.org/highereducation/books/introduction-to-quantum-cryptography/1D3D1FAE02AB40BE3780EBF9E461896B)、[OIST量子暗号](https://www.oist.jp/course/a232) に基づき発展3系列の到達水準を定める。
- 公開目次・著者/出版社説明・公開シラバスを比較した設計であり、全書の全証明を独立検算したものではない。原典の節・定理番号と版は各章着手時に固定する。図・問題・証明の転載はしない。

## 既存正本と履修DAG

既存完了PLANと系列manifestの確認に基づく候補。直接の章・knowledge anchorの確認は初回着手時の責務であり、現時点で依存監査完了とはしない。

- 抽象代数 GRP/RNG/MOD/FLD、NT1–3、INFO1–2、確率・線形代数、CPLX1/3/5/11/18/20 → MCR1–20。
- MCR1–20 と NT、EC1/2/4/7/8 の必要部分 → MCR21–40。ECの群則・点数理論を再証明しない。
- MCRの該当講＋HDP、FFT1–4、代数・線形代数 → PQC。PQC1は量子敵対者の定義を局所的に確認し、QCR1–3の該当結果を再利用する。QCRの他講は必修とせず、QCRからPQCへの逆方向の依存はない。
- MCR4/15/20/34/37＋CPLX/FLD/FFT → ZKP。ZKP14で符号距離が必要ならPQC17または独立の有限体多項式補題を用いる。PQC全講の履修を強制しない。
- MCRの該当講 → MPC1–9、ZKP3–5 → MPC10–12、PQC9–13 → MPC14–18。MPC13の部分準同型は格子の前でも可。MPC19–20で統合。
- QINF1–12/16–21、NT/FFT、MCR2–4/13/19 → QCR。QCRからPQCへの逆方向の必修依存は作らない。
- CPLXは一般計算量、INFOは古典情報理論、ECは楕円曲線、QINFは量子状態・チャネル・誤り訂正、FFTは一般有限Fourier変換、ACOMPは算術回路の正本のまま。暗号特有の構文・仮定・帰着は新系列の正本。

## 修了判定と停止線

学部後半: MCR1–12の定義と例・反例・帰着を再構成。修士基幹: MCR40までにIND-CPA/CCA、EUF-CMA、認証付き暗号、KEM・AKEの安全性を区別し代表構成を証明。大学院発展: PQCのLWE暗号と格子署名、ZKPのsimulation・extraction・sum-check、MPCのideal/realとFHEのnoise budget、QCRの鍵配送安全性を再現し、代表論文の仮定と損失を比較する。

一般の暗号学の全未解決問題、全候補方式の完全証明、iOの一般構成、万能なUC定理、全量子計算理論、実務運用・侵入検証、規格適合認証までは必修としない。必要な場合は研究分岐として原典と成立条件を示す。耐量子性を無条件安全性と同一視しない。106講の完了は全学習目標・各系列の査読と本ルート横断監査が閉じた時点とする。

## 状態管理

5つの個別PLANと本ルートは設計のみでplansに置く。個別系列の着手時に当該PLANを移動しmanifestと本ルート/依存マップの直接参照を更新する。ルート固有の統合監査開始時に本ルートをplans_progressへ移す。全系列と統合監査・索引更新完了後にplan_doneへ移す。共通routerは変更しない。設計時点では本文・章メタデータ・系列manifest・公開目次に未実装講義を登録しない。
