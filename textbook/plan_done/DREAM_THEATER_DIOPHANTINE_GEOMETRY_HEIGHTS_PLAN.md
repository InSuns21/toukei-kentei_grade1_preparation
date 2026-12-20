# DREAM THEATER Diophantine幾何・高さ理論 I–IV 計画

構成確定日: 2026-12-15 JST
状態: 全28講の実装・章別追跡監査・系列横断確認を完了（最終CIは移動PRの必須マージ条件）
系列ID: DIOG（[系列manifest](../dream-theater-series/DIOG.yaml)）
講数: **全28講（DIOG1–DIOG28）**

## 中心問い・直接依存・停止線

有理点の分母・素点ごとの近似・幾何学的な複雑さを高さで統合し、なぜ有理点や整数点の有限性が導かれるかを学ぶ。Hindry–SilvermanのPart A–E、Bombieri–Gublerの高さ・近似・abc/Vojta関連章を設計基準とする。既存NT、NDA1–8（特にNDA7のRoth）、ANF2/5/7/9–12/19、AG I–III、EC5–6/9、BSD2–6、CYC、CAを必要箇所だけ再利用。数体の基本積公式はATG5でも使用するため独立に定義を競合させない。ATG5の初等的算術と本系列の一般のWeil高さ機械を分担。Roth・楕円曲線Mordell–Weilの既存証明を繰り返さない。一般Abelian variety、Faltingsの全証明・分解定理等は必要な核心ルートと外部定理の適用を区別する。Witt環とjetの一般基盤はDIOG23–28で所有し、後続ABC/VJTで共有する。

章別の最小直接前提は着手時に確定する。未実装系列を既習の定理と扱わない。全系列の関係は[依存マップ](../plans/COURSE_DEPENDENCY_MAP.md)を参照。

## 確定講義構成

### I 高さの構成（DIOG1–DIOG8）

| ID | 中心問い・証明責務 |
|---|---|
| DIOG1 | 絶対値の規格化と積公式：有理数・二次体の局所次数を計算、ANF/ATG5と同じ規約 |
| DIOG2 | 射影高さ：同次座標・拡大体不変性・積公式、Northcottの有理点例 |
| DIOG3 | Northcottの有限性とKronecker：次数・高さの両方が必要な理由、最小多項式の係数評価 |
| DIOG4 | 多項式の高さ：Mahler測度・係数高さ・結果式の積と上界 |
| DIOG5 | Cartier因子・線束・有理関数による局所Weil関数：零点と極の符号 |
| DIOG6 | Weil高さ機械：加法性・関手性・有界差・ample高さによる有限性 |
| DIOG7 | 正準高さ：反復極限と有界誤差、BSD2–3の楕円曲線からAbelian varietyへ |
| DIOG8 | 格子とArakelov次数：Hermitian格子・共体積・傾き・短いベクトル、正規化 |

### II 有理点・整数点の有限性（DIOG9–DIOG16）

| ID | 中心問い・証明責務 |
|---|---|
| DIOG9 | S整数・S単数：局所条件、有限生成性、単数方程式の具体例 |
| DIOG10 | Thue方程式とRothの適用：有理近似への変換・例外の有限性 |
| DIOG11 | Schmidt部分空間定理：正確な仮定と線形形式積、部分空間の例、証明の核心と外部補題 |
| DIOG12 | S単数方程式の有限性：部分空間定理の適用と退化解の処理 |
| DIOG13 | 曲線の整数点とSiegelの定理：種数・無限遠点、有限写像と近似の論理 |
| DIOG14 | Jacobian・Abelian varietyのMordell–Weil：既存ECの降下を一般化、必要な高さと有限生成性 |
| DIOG15 | Mordell予想とFaltingsの定理：Vojtaの幾何的不等式と高さ証明の核心、外部定理の切り分け |
| DIOG16 | 有効性の階層：存在・計算可能な上界・列挙、Baker法・有効SiegelとRoth/Mordellの差 |

### III Vojtaの辞書と標準幾何（DIOG17–DIOG22）

| ID | 中心問い・証明責務 |
|---|---|
| DIOG17 | 近接関数と計数関数：S内外の局所Weil関数、整数点条件 |
| DIOG18 | 切断計数N^(1)：接触回数と重複度、根判別式と相対different |
| DIOG19 | 標準因子・対数標準因子・big/ample：曲線と射影空間の計算 |
| DIOG20 | Nevanlinnaの第一主要定理：Jensen公式、特性関数と局所計数 |
| DIOG21 | 第二主要定理の三点版と切断計数：対数微分の評価・例外半径と算術辞書 |
| DIOG22 | Vojtaの予想群：有理点・有界次数・例外集合、三標点直線と一般型への特殊化 |

### IV Wittベクトルと算術jet（DIOG23–DIOG28）

| ID | 中心問い・証明責務 |
|---|---|
| DIOG23 | p-typical Witt多項式・ghost座標：長さ2・3の和と積を導出 |
| DIOG24 | Witt環の整数係数性と関手性：ghost写像の単射条件とtorsionの注意 |
| DIOG25 | Frobenius・Verschiebung・Teichmüller代表：有限体とZ/p^nの具体例 |
| DIOG26 | p進桁とWitt座標の違い：持ち上げ・合同・carry、切断の整合 |
| DIOG27 | 通常Taylor jet・Hasse微分・算術p-derivation：積則と座標変換の比較 |
| DIOG28 | Witt jetの置換・移動・消滅次数：小さい系の行列計算、後続の補助多項式への入口 |

## 文献と証明資料

出版社の概要・目次、公開講義資料、原論文のTeX章節および外部検証報告を設計根拠とする。未閲覧の有料本文を全文検証済みとはしない。

- [Hindry–Silverman, Diophantine Geometry: An Introduction](https://link.springer.com/book/10.1007/978-1-4612-1210-2) Part A–F：高さ・Mordell–Weil・Roth・Siegel・Faltingsの順序。
- [Bombieri–Gubler, Heights in Diophantine Geometry](https://www.cambridge.org/core/books/heights-in-diophantine-geometry/4117673141D14050628601C428E8748D)：高さ機械、部分空間定理、abc、Nevanlinna、Vojta。
- [Vojta, Diophantine Approximations and Value Distribution Theory](https://link.springer.com/book/10.1007/BFb0072989)：近接・計数・分岐・値分布の辞書。
- [Kedlaya, Witt vectors](https://kskedlaya.org/prismatic/sec_Witt.html)：ghost、Frobenius、Verschiebung。prismatic理論全体は扱わない。

## 完成ゲート

- 初回着手時にこのPLANをplans_progressへ移動し、確定講義IDの系列manifestを作成。未実装の章を公開目次へ載せない。
- 各講の直接前提を実在する本文・chapter.yaml・knowledge.yaml・stable anchorから照合。主要定義は使用前に動機・定義・直接例を置き、全非自明条件を検証。主要証明は適用条件・量化・中間式まで再構成する。既存結果は使う箇所から参照。
- 原則A4/B3/C1以上の演習と全詳細解答。区分Cの全件再計算・別観点再読を分離して記録する。数値実験は証明と区別。
- 研究資料は固定commit・原文版・定理番号・Lean statement・依存公理・比較器・各kernel・自然言語査読を区別して台帳化。証明欠落を仮定として明記し、未確認の結果を後続の無条件定理にしない。形式化の全再ビルド・全証明再計算は設計段階では未実施。
- 章別検証・DAG・公開索引・系列横断監査を完了してからplan_doneへ移す。講数は確定設計で、実装中に証明責務が増えれば根拠付きで改訂する。

## 系列完了記録（2026-12-20 JST）

- 全28講の実本文、chapter.yaml、knowledge.yaml、系列manifest、科目別目次を照合。全章 completed、coverage complete、章ID・直接前提の不一致なし。内部前提はすべて先行章。DIOG13→14のリンクは次講予告であり、knowledgeのforward_referencesで明示済み。DIOG1の射影高さも予告。
- 演習は A112/B86/C28、計226題と詳細解答226件。DIOG21のみB5、他はA4/B3/C1。章別metadataと本文の数が一致。
- 章別追跡監査のマージ済み記録（各PR本文の再計算・初出・参照・残件を利用）: DIOG1–2 #5810、3–4 #5811、5–6 #5812、7–8 #5823、9–10 #5832、11–12 #5846、13–14 #5869、15–16 #5882、17–18 #5890、19–20 #5904、21–22 #5916、23–24 #5928、25–26 #5935。27–28はこの移動PRで全主要証明・全16解答を再計算し、定義と記法の導入・行列の係数表示・合同精度を補強。
- 接続: DIOG1–2はANF19の積公式とATG5の底2の重み規格化を共有。DIOG6の高さ機械からDIOG7・14–15の有限性およびDIOG17の局所分解へ接続。DIOG8のRHP18への参照は格子・次数・傾きの既習定義と底変換に限り、研究定理への依存ではない。DIOG17–22では切断計数と複素解析の対応を扱い、DIOG22のVojta不等式は明示的な仮定として用いる。DIOG23–28は環・体・二項定理から独立に始まり、ghost・関手性・整数剰余類・Hasse微分からWitt jetまで順に接続。ABC/VJTの未実装定理を入力にしない。
- 範囲: 既存26講の全証明を今回再度解き直したという意味ではなく、各講のマージ済み追跡監査記録と最新系列の構成を照合した。Faltings等の外部入力の原証明全体、研究資料のLean全再ビルド、Vojta予想の新証明の独立査定は本標準基盤の完成条件外。第三者独立査読・実ブラウザの個別目視は実施していない。CIによるDAG・索引・表示組み立ての合格を移動PRの必須条件とする。
