# DREAM THEATER 現代暗号理論 I・II・III（MCR1–MCR40・全40講）

設計確定: 2026-12-09。状態: 完了（MCR1–40全講実装、部間横断監査・完了処理。2026-12-19）。横断履修ルート: [現代数理暗号理論](../plans/DREAM_THEATER_MODERN_MATHEMATICAL_CRYPTOGRAPHY_ROUTE_PLAN.md)。

## 中心問い・前提・文献

CPLX1/3/5/11/18/20、INFO1/2、GRP1/2、RNG1–4、FLD3、NT1–3、EC1/2/4/7/8を該当講で選択利用。確率の有限標本空間・条件付き確率・独立性は既存確率講座から直接必要な結果のみ同定する。

Boneh–Shoup [v0.6](https://toc.cryptobook.us/) I–III、[Katz–Lindell 改訂第3版](https://www.routledge.com/Introduction-to-Modern-Cryptography-Revised-Third-Edition/Katz-Lindell/p/book/9781032496795)、[Hoffstein–Pipher–Silverman 第2版](https://link.springer.com/book/10.1007/978-1-4939-1711-2)、[安永憲司](https://www.morikita.co.jp/books/mid/008421)、[東大数理科学研究科2025](https://catalog.he.u-tokyo.ac.jp/detail?code=45901-106&year=2025)。定義・ゲームを先に、数論的方式とプロトコルを後に置き、共通鍵の完全性と認証を独立に検証する。

## 講義構成と証明責務（全40講）

### 数学的基礎・計算量的安全性（MCR1–MCR12、12講）

| ID・講題 | 到達点・証明責務 |
|---|---|
| MCR1 暗号の構文・敵対者・安全性パラメータ | 鍵生成・暗号化・復号の確率的構文、正当性と安全性の分離、古典暗号の有限例 |
| MCR2 完全秘匿性 | Shannonの完全秘匿性の同値条件、OTPの証明、鍵空間下界と再利用反例 |
| MCR3 統計距離・最小エントロピー・抽出 | 全変動距離の識別特徴付け、2-universal hashing と leftover hash lemma（有限版）の証明 |
| MCR4 計算量的識別不可能性とゲーム | PPT・negligible・advantage・hybridの定量評価、最悪時と平均時の区別 |
| MCR5 一方向関数とhard-core bit | 一方向性のゲーム、Goldreich–Levinの復元の核心、OWFの存在はP≠NPを含意するが、逆の含意は未解決であることを区別 |
| MCR6 擬似乱数生成器 | stretch・識別ゲーム・反復拡張のhybrid、OWF→PRGの一般定理はHILLの条件・原典・未展開部分を明示 |
| MCR7 擬似乱数関数 | GGM木構成とhybrid帰着、問い合わせ数による損失 |
| MCR8 擬似乱数置換 | Feistel構成の可逆性、3-round PRPの証明、強PRPとの差と4-round結果 |
| MCR9 ブロック暗号の代数 | AESの有限体・S-box・線形層の小例、規格と理想PRP仮定を区別 |
| MCR10 ストリーム暗号 | PRGからの暗号化、nonceとcounterの構文、再利用時の情報漏洩 |
| MCR11 選択平文攻撃と対称暗号 | IND-CPAゲーム、PRFによるランダム化暗号の安全性帰着 |
| MCR12 暗号利用モード | CBC/CTRの正当性とCPA条件、IV/nonce・パディングの仮定と反例 |

### 共通鍵暗号・認証（MCR13–MCR20、8講）

| ID・講題 | 到達点・証明責務 |
|---|---|
| MCR13 ユニバーサルハッシュと認証 | 衝突確率、多項式ハッシュ、Wegman–Carterの認証界と鍵更新条件 |
| MCR14 メッセージ認証符号 | EUF-CMAとSUF-CMA、PRF-MACの帰着、長さ拡張とdomain separation |
| MCR15 耐衝突ハッシュ | preimage・second preimage・collisionの区別、birthday界、Merkle–Damgård帰着 |
| MCR16 ハッシュの構成と応用 | spongeの吸収・搾出とcapacity、SHA-2/SHA-3の規格構文、Merkle木の包含証明 |
| MCR17 認証付き暗号 | IND-CPA＋暗号文完全性からCCA型秘匿性、Encrypt-then-MACの条件と証明 |
| MCR18 AEADとnonce誤用 | 関連データ、GCMのGF(2^128)演算、ChaCha20-Poly1305、nonce再利用とmisuse-resistant設計の境界 |
| MCR19 鍵導出・エントロピー源 | extract-and-expand、HKDFのモデルと用途別鍵、パスワードの低エントロピーとKDFの区別 |
| MCR20 ランダムオラクルと安全性評価 | オラクル実験、programming、理想モデルと実ハッシュの区別、具体的安全性損失 |

### 公開鍵暗号・署名・プロトコル（MCR21–MCR40、20講）

| ID・講題 | 到達点・証明責務 |
|---|---|
| MCR21 数論アルゴリズムと素数生成 | 二進累乗・拡張Euclid・Miller–Rabinの合成数誤判定界、入力bit長 |
| MCR22 素因数分解とRSA仮定 | 試し割り・Pollard rhoの数学的期待値モデル、篩法の概観、RSA逆算と因数分解の非同値を明示 |
| MCR23 離散対数の計算量 | baby-step giant-step・Pohlig–Hellmanの正当性と費用、generic groupモデルの下界の範囲 |
| MCR24 Diffie–Hellman鍵共有 | DLP/CDH/DDHの含意方向、鍵共有の正当性、未認証通信の中間者反例 |
| MCR25 RSAとtrapdoor permutation | CRTを用いた正当性（非単元含む）、教科書RSAの決定性・乗法性と安全性の限界 |
| MCR26 ElGamal公開鍵暗号 | DDHからIND-CPAへの帰着、群メッセージと乱数条件、再ランダム化の代数 |
| MCR27 KEM・DEMとハイブリッド暗号 | 鍵カプセル化の構文、IND-CCA KEM＋AEADの合成定理と復号失敗の扱い |
| MCR28 選択暗号文安全性 | IND-CCA1/CCA2の区別、復号oracleとchallenge制約、ElGamalの可鍛性反例 |
| MCR29 CCA安全な構成 | Cramer–Shoupの整合性検査と主要hybrid、OAEPの仮定を整理（無条件のRSA安全性としない） |
| MCR30 デジタル署名 | EUF-CMAゲーム、正当性、hash-and-signの条件、強偽造不可能性との差 |
| MCR31 一方向関数からの署名 | Lamport一回署名の帰着、Merkle木署名、状態管理・再利用禁止 |
| MCR32 Schnorr・DSA系署名 | 署名の式と正当性、ROMでのforkingの条件と損失、nonceの重要性。対話証明の一般論はZKP |
| MCR33 楕円曲線暗号 | ECの群則を再利用、ECDH・ECDSAの正当性、点検証・部分群・cofactor・安全性仮定 |
| MCR34 双線形写像とpairing | Weil/Tate pairingの必要な構造・非退化性・双線形性、Miller計算の核心と群選択 |
| MCR35 BLS署名と集約 | pairing等式、CDH系仮定とROM帰着の範囲、rogue-key対策条件 |
| MCR36 IDベース・属性ベース暗号 | IBEの構文と代表pairing構成の正当性、選択IDと適応ID、ABEのアクセス構造と境界 |
| MCR37 コミットメント | hiding/bindingの種別、Pedersenの完全秘匿と計算量的束縛の証明、setup条件 |
| MCR38 認証付き鍵交換 | session・transcript・相互認証・鍵独立性、前方秘匿性、代表署名付きDHの限定モデル証明 |
| MCR39 PKI・TLS 1.3・暗号プロトコル | 証明書の信頼モデル、TLSの鍵scheduleとtranscript、AEADの合成、形式的保証と実環境の区別 |
| MCR40 具体的安全性・実装・統合演習 | bit security・帰着損失・乱数/定数時間/入力検証・鍵管理、規格test vectorと公開玩具例、論文の安全性主張査定 |

## 執筆・完了ゲート

- MCR1から実装を開始。系列manifestを進捗の正本とし、各講の着手前に実在ID・DAG・直接prerequisiteの章本文とstable anchorを照合する。
- 各講の主要定義は動機→定義→具体例→反例→定理→証明→演習の順を基本とする。安全性ゲームではセキュリティパラメータ、入力・乱数・敵対者の計算量、oracleの問い合わせ制約、確率空間、advantageの規約、正当性誤差を明記する。帰着は敵対者を実際に構成して分布・成功確率・計算量・損失を検算する。
- 既存の定理は使用箇所で実在stable anchorを参照。前提章の全講必修化を避ける。困難性仮定、証明済み帰着、理想モデル、標準化済み仕様、実装上の仮定を区別する。外部の深い定理（HILL・一般PCP・Regevの全帰着等）を完全証明と称さない。黒箱は正確な定理・仮定・原典・利用範囲と未展開部分を明示し、本講の中心構成の証明を置換しない。
- 各講は最低A4/B3/C1の独自演習と全詳細解答。例：小さな有限群・有限体、ゲームのhybrid、正当性計算、仮定を落とした反例、帰着の再構成。全証明・全演習の再計算、完成稿の別観点再読、初出・リンク・DAG監査を実施する。規格や研究の状態は執筆時に再確認する。
- 教育用計算は小規模な公開・合成データと公開test vectorで正当性を検証する。玩具パラメータ・自作実装は実用安全性を保証しない。実運用は審査済みライブラリを使う。
- chapter.yaml / knowledge.yaml / 本文 / 目次 / manifestを同一PRで更新し、変更区分Cの必須査読とCIを通す。全講完了後に部間の依存・重複・安全性モデル・出典・公開導線を横断監査してplan_doneへ移動する。

## 系列完了記録（2026-12-19）

- 40/40講の本文・chapter.yaml・knowledge.yaml・系列manifest・公開目次を照合。I（MCR1–12）・II（MCR13–20）・III（MCR21–40）で、実本文のLevel A/B/Cの問題数と詳細解答ブロックを確認（合計363題、全講A4/B3/C1以上、MCR6/12/18/40は10題、MCR33は8題、その他は9題）。全40講のchapter/knowledgeの直接prerequisiteが一致し、系列内に後続章を必修にする辺はない。MCR22の数体・代数的整数は篩法の予告であり、平方合同による因数抽出の証明には使わない。
- 部間接続：Iの識別優位性・PRF/PRP・IND-CPAからIIのMAC/AEAD/KDFへ、IIのnonce非反復秘匿性・完全性をIIIのKEM/DEM合成へ接続。MCR27の同一カプセルへの合法な改変問い合わせとMCR28のCCA2実験の対応を確認。MACのEUF/SUFとMCR30の署名のEUF/SUFは構文とゲームの違いを保ち、耐衝突性をhash-and-signの条件として用いる。MCR24の未認証DHとMCR38の限定認証・鍵秘匿性、MCR19の抽出条件とMCR38の群共有値、MCR39のTLSの用途分離とMCR40の具体的資源界を照合。MCR38の限定定理をTLS全体の保証へ拡張していない。
- 系列内の章間stable anchorの実在を検査。III→I/IIの異なる参照先32件を含め欠落なし。全40講のformal結果・knowledge概念の一覧を照合し、共通の定義と方式固有のゲームを区別。MCR6のHILL一般定理、MCR29のOAEP外部定理、MCR34のペアリング非退化性の外部結果、MCR35の限定登録モデルとMCR36のABE正当性／安全性の境界を確認。古典ROM、標準モデル、理想PRF、具体的実装を同一視しない。
- 出典：各講の参照文献・規格リンクの棚卸しを実施。MCR39とMCR40間でTLSの現行規格RFC 9846（2026年7月、RFC 8446を廃止）に統一。MCR40のRFC 5869 A.1は公開入力からPython標準HMACでPRKとOKMを再現。外部論文の全証明の独立再計算や全書籍本文の再読はこの横断監査の対象ではない。
- MCR40の追跡監査では主要定義1・主要定理2・全10演習を再計算し、局所修正（区分B）。詳細な検算と指摘は完了PR本文に記録。MCR1–39の追跡監査をこの作業で再実施したという意味ではない。系列の横断接続・参照・範囲確認と既存の章完成状態を区別する。
- 公開導線：`textbook/dream-theater-toc/040_計算系/199_modern-cryptography.md` のMCR1–40とmanifestの40件が一致。共通routerと公開目次は変更せず、個別manifestのplan、横断履修ルート、PLAN一覧、依存マップを完了パスに統一する。横断履修ルート106講はMCRの完了だけでは完了扱いにしない。

実施主体：同一担当者による数学的再計算・読者導線の別観点確認および横断監査。第三者による独立査読ではない。
