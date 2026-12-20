# DREAM THEATER 量子暗号理論（QCR1–QCR10・全10講）

設計確定: 2026-12-09。状態: 完了（QCR1–10実装・追跡監査・系列横断監査）。横断履修ルート: [現代数理暗号理論](../plans/DREAM_THEATER_MODERN_MATHEMATICAL_CRYPTOGRAPHY_ROUTE_PLAN.md)。

## 中心問い・前提・文献

QINF1–12/16–21（各講の直接必要部分）、MCR2–4/13/19、NT1/2、FFT1–3。量子回路・量子計算量はQCR1で暗号に必要なモデルを導入し、量子計算全般の独立科目の代替にしない。

[Vidick–Wehner, Introduction to Quantum Cryptography](https://www.cambridge.org/highereducation/books/introduction-to-quantum-cryptography/1D3D1FAE02AB40BE3780EBF9E461896B)、[OIST](https://www.oist.jp/course/a232)、[Waterloo QIC710](https://cleve.iqc.uwaterloo.ca/qic710-F24/information-F24/index.html)、[Watrous](https://jhwatrous.github.io/books-and-courses.html)。量子アルゴリズムの脅威と量子通信を使う暗号を区別する。

## 講義構成と証明責務（全10講）

### 量子敵対者・鍵配送・量子暗号の限界（QCR1–QCR10、10講）

| ID・講題 | 到達点・証明責務 |
|---|---|
| QCR1 量子回路・量子敵対者 | unitary circuit・測定・oracle・BQP、古典/量子問い合わせモデル、PQC1の前提を閉じる |
| QCR2 量子Fourier変換とShor | QFT回路・位相推定・周期発見・連分数、因数分解の成功条件と離散対数への接続 |
| QCR3 Grover探索と量子安全性 | 振幅増幅の二次元回転証明、query boundの範囲、ハッシュ探索と衝突の費用を区別 |
| QCR4 BB84と盗聴検出 | 基底選択・sifting・誤り率、intercept-resend小例、認証済み古典通信の必要性 |
| QCR5 量子サイド情報と不確定性 | cq状態・条件付きmin-entropy・guessing probability、相補基底の不確定性と仮定 |
| QCR6 情報整合とprivacy amplification | 誤り訂正の漏洩量・公開通信、量子leftover hash lemmaの条件・代表証明、有限鍵と漸近の違い |
| QCR7 QKDの合成可能安全性 | correctness・secrecyのtrace距離、理想BB84の安全性証明の核心、鍵率・有限標本条件と装置モデル |
| QCR8 エンタングルメント型・device independent QKD | E91/CHSH、Bell相関からの乱数証明の条件、device independent保証の信頼仮定 |
| QCR9 量子暗号の可能性と不可能性 | 量子ビットコミットメントのno-go（精製・局所unitary）、制限モデル、量子OT/認証の境界 |
| QCR10 量子暗号研究の統合査読 | QKDとPQCの脅威・資源・認証・合成を比較、量子乱数/量子署名等の研究方向、具体的安全性主張と装置仮定を検証 |

## 執筆・完了ゲート

- 初回着手で章・系列manifest・公開目次を作成。進捗は [QCR系列manifest](../dream-theater-series/QCR.yaml) を正本とする。全講完了後の横断監査結果は末尾に記録する。
- 各講の主要定義は動機→定義→具体例→反例→定理→証明→演習の順を基本とする。安全性ゲームではセキュリティパラメータ、入力・乱数・敵対者の計算量、oracleの問い合わせ制約、確率空間、advantageの規約、正当性誤差を明記する。帰着は敵対者を実際に構成して分布・成功確率・計算量・損失を検算する。
- 既存の定理は使用箇所で実在stable anchorを参照。前提章の全講必修化を避ける。困難性仮定、証明済み帰着、理想モデル、標準化済み仕様、実装上の仮定を区別する。外部の深い定理（HILL・一般PCP・Regevの全帰着等）を完全証明と称さない。黒箱は正確な定理・仮定・原典・利用範囲と未展開部分を明示し、本講の中心構成の証明を置換しない。
- 各講は最低A4/B3/C1の独自演習と全詳細解答。例：小さな有限群・有限体、ゲームのhybrid、正当性計算、仮定を落とした反例、帰着の再構成。全証明・全演習の再計算、完成稿の別観点再読、初出・リンク・DAG監査を実施する。規格や研究の状態は執筆時に再確認する。
- 教育用計算は小規模な公開・合成データと公開test vectorで正当性を検証する。玩具パラメータ・自作実装は実用安全性を保証しない。実運用は審査済みライブラリを使う。
- chapter.yaml / knowledge.yaml / 本文 / 目次 / manifestを同一PRで更新し、変更区分Cの必須査読とCIを通す。全講完了後に部間の依存・重複・安全性モデル・出典・公開導線を横断監査してplan_doneへ移動する。

## 系列完了時の横断監査（2026-12-20）

- 全10講について chapter.yaml・knowledge.yaml・系列manifest のID、完了状態、前提章の一致を照合。公開目次の10リンクおよび系列内47参照先anchorの実在、56件のformal statement、36件のproof、82題の演習（A4/B3/C1以上）と詳細解答の対応を確認した。
- QCR1–8は個別追跡監査 [#5849](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5849)、[#5866](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5866)、[#5879](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5879)、[#5891](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5891) の統合済み成果を使用。今回QCR9–10の全主要証明5件・全演習16題を再計算し、定義の判定方法、記号の対応、既習結果の使用箇所を補強した。
- 系列の接続：QCR1–3の量子問い合わせ・計算量模型は古典暗号への攻撃の資源評価であり、QCR4–8の量子通信路と認証済み古典通信路を使うQKDとは異なる。QCR5の条件付き最小エントロピー、QCR6の情報整合・秘密性増幅、QCR7の中止を含む合成可能安全性、QCR8の独立試行と装置仮定を順に区別。QCR9の不可能性は精製と局所操作の自由に依存し、理想OTを追加する構成は実現可能性を主張しない。QCR10はこれらの異なる保証を同一視せず、共通実験の誤差と条件付き独立性を検査する。
- 出典については主要教科書・定理の原典・NISTの規格承認情報を確認し、本文が主張する保証の範囲を照合。外部の一般不可能性定理等は引用範囲に留め、実装装置の安全性や現行規格への適合を保証しない。QCR1–8の全証明・全解答の再々計算は既存追跡監査を使用し、今回の横断監査で重複実施していない。
- 系列manifest・横断履修ルート・依存マップ・計画一覧の参照を移動先に統一する。必須CI成功を条件に本完了処理を統合する。
