# DREAM THEATER — GCO — 算術コホモロジーと双対性（8講）

2026-11-29 分冊・全8講実装完了。進捗は[系列manifest](../dream-theater-series/GCO.yaml)を正本とする。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: ANF9–21、IWA18、CATB7-01〜05。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| GCO1 | 連続Galois加群・複体・制限／余制限（IWA18の既出定義は参照） | IWA18、IWA6/9、CATB7-01/05、ANFのGalois群 | 離散連続加群→非斉次コチェイン→微分の二乗零（低次数を全展開）→H^0,H^1,H^2。IWA18の定義を再利用。開部分群の制限・余制限を剰余類代表で構成し代表非依存と合成を示す。 | C3とZ/9、指数2の部分群で移送を計算。自明作用の指数倍、無限指数への誤用。 |
| GCO2 | inflation–restriction・Hochschild–Serre低次列 | GCO1、CATB7-05 | 閉正規部分群・商の作用、inflation–restrictionをコサイクルの降下で証明。Hochschild–Serre五項列はスペクトル系列の入力を明記しtransgressionの低次式を示す。 | C4→C2の核・像、分裂と非分裂拡大の比較。 |
| GCO3 | Tateコホモロジー・Herbrand商・局所例 | GCO1–2、ANFの局所体 | Tate次数0,-1とノルム、巡回群の周期分解、Herbrand商の短完全列に関する乗法性を証明。有限群と絶対Galois群を区別。 | C2の自明・符号作用、有限加群の商1。 |
| GCO4 | Kummer理論・Brauer群・局所不変写像 | GCO1–3、ANFの局所類体論 | n可逆、Hilbert 90からKummer同型。H²(G,Ksep×)とBrauer群の同定・局所不変写像を正確引用し制限・余制限の規格化を確認。 | 平方類、非分岐巡回代数の不変量、局所次数倍。 |
| GCO5 | 局所Tate双対性の定式化・有限加群のpairing | GCO4、CATB7-05 | 有限加群とCartier双対、cup積のコチェイン式・Leibniz則・局所不変量。非Archimedes局所Tate双対の有限性・完全性は引用し適用を証明。 | μ_nとZ/n、非分岐類と一様化元のpairing。 |
| GCO6 | 大域Poitou–Tate完全列・局所条件・直交補空間 | GCO5、IWA18、ANFの大域類体論 | 有限S・S外非分岐・制限積・Archimedes修正Tate群を定義。Poitou–Tate列を引用し局所直交補と核・像を導出。 | 局所不変量の総和零、局所条件の有限次元行列模型。 |
| GCO7 | Selmer構造の比較・有限性・Euler特性の実例 | GCO6、IWA18-THM-02/06 | Selmer構造の包含・比較完全列・双対条件、有限性を確認。Greenberg–Wiles型公式の仮定を固定し有限群の位数比を導く。 | 局所条件1か所の拡大と双対側の縮小、実素点補正。 |
| GCO8 | Cassels–Tate pairing・非退化性の条件とBSD／RHPへの接続 | GCO5–7、EC9、IWA18 | Shaを再利用しCassels–Tate pairingの入力・局所選択独立性を説明。一般構成と根基が最大可除部分となる定理を引用、主偏極での交代性に必要な条件を確認。 | 有限完全交代pairingの位数平方、非完全pairing、有限性とrankの非同値。 |

#### GCOの段階別到達目標と第1講の執筆仕様

- GCO1–3：群コホモロジーの計算と移送。既存IWA18は連続H¹/H²・Kummer・有限Selmerの正本として維持し、一般次数のコチェイン複体、制限と余制限、Tate群の新しい論証をGCOが所有する。
- GCO4–5：局所体のKummer類・Brauer不変量と双対pairing。絶対Galois群を有限群と取り違えない。局所Tate双対そのものの証明は引用境界。
- GCO6–8：大域局所化列・Selmer構造・Cassels–Tate。局所直交補・有限性・可除部分の条件を分離し、BSD9/10/17–19への入力を閉じる。

GCO1の最低執筆単位（節順）：
1. IWA18で既習の連続コサイクルを復習し、離散連続Galois加群の各元の開固定群という条件からコチェイン空間を定義する。有限商への因子化は係数値と作用の条件を示す。
2. 非斉次微分の符号・最初の群作用を明示し、次数0/1/2で合成零を展開。一般次数の消去の仕組みと複体のコホモロジーを定義する。IWA18の既出定義を別名で再登録しない。
3. 制限をコチェイン写像として証明。有限指数開部分群の余制限は剰余類代表からの鎖写像またはcoinductionとShapiroの補題から構成し、後者を選ぶ場合はShapiroの必要範囲もこの講で証明する。代表変更で誘導写像が同じになる理由、連続性、余制限と制限の合成が指数倍になることをコホモロジー上で証明する（逆順の合成は一般には指数倍でない）。
4. 例・演習：Aは固定元・微分・1コサイクル・制限の4系統、Bは次数2の合成零・指数倍・代表変更の3系統、Cは具体的有限巡回群の制限/余制限の整合を再構成。自明作用だけで一般式を証明したことにしない。必要な補題が一講に収まらなければ複体と移送を分講し、未登録ID・後続依存を整合させる。

## 2. 証明契約・依存

制限・余制限、低次完全列、Kummer、具体的pairingと局所条件の比較を閉じる。一般Tate/Poitou–Tate、Cassels–Tateの深い構成は正確な外部入力。

IWA18の既出連続H¹/H²・Kummer・Selmerを再定義せず、BSD9/10/17–19およびRHP24–25への入力を担当。

## 3. 文献と割付け

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| 算術 | [Milne, Course Notes](https://www.jmilne.org/math/CourseNotes/)、[Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/index.html)、[MIT 18.783 readings](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/pages/readings/) | Galois双対・Kummer・既存ECと重複しない算術へ |

| 担当 | 参照する箇所（実装時に版・節を固定） |
|---|---|
| GCO1–4 / 5–8 | Milne, Arithmetic Duality Theorems I: Galois cohomology, local/global duality；Cassels–TateはAbelian varietiesに関する該当節を固定 |

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

2026-11-29 完了。GCO1–8 は全講 completed、予定講義の残りなし。系列固有の実装・追跡監査と依存・公開索引確認を完了し、本計画を plan_done に移動する。FOUR FRONTIERS 全体、BSD・ETO・RHP 等の別系列の完了を意味しない。

### 完了時の確認記録

基準 main: `62504c6543db559d58b94874fddf77152466e569`。全8講の本文がそれぞれの追跡監査PRの最終headと同一blobであることを確認。以下のPRは全件マージ済みで、各最終headの教材・Pages・用語・演習・概念の5 workflow がすべて成功。

| 講 | 追跡監査PR | formal statement | Level A/B/C | 詳細解答 |
|---|---|---:|---:|---:|
| GCO1 | [#5069](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5069) | 13 | 4/4/2 | 10 |
| GCO2 | [#5075](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5075) | 8 | 4/4/1 | 9 |
| GCO3 | [#5083](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5083) | 8 | 4/4/1 | 9 |
| GCO4 | [#5093](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5093) | 9 | 4/4/1 | 9 |
| GCO5 | [#5101](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5101) | 7 | 4/4/1 | 9 |
| GCO6 | [#5111](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5111) | 7 | 4/4/1 | 9 |
| GCO7 | [#5115](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5115) | 6 | 4/4/1 | 9 |
| GCO8 | [#5122](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5122) | 5 | 4/4/1 | 9 |
| 計 | 8件 | 63 | 32/32/9 | 73 |

- 全章の chapter.yaml / knowledge.yaml の直接prerequisites 一致、coverage: complete、演習数と実本文の一致を確認。外部直接前提 ANF14/15/20、IWA18、EC9、CATB7-02/05 は完成済み。
- 系列内の異なる章への明示stable anchor参照138箇所は全て実在し、後続章への依存逆転なし。GCO1–3 の余鎖・移送・Tate周期性、GCO4–5 のKummer・Brauer・局所双対、GCO6–8 のPoitou–Tate・Selmer比較・Cassels–Tateと平方性の接続を、各章の主要結果・監査記録で照合。
- 公開目次 `textbook/dream-theater-toc/060_代数系/057_galois-cohomology.md` に全8講が実在パスで順に登録済み。全章の追跡監査でPages assembly成功。今回の移動PRでも検証する。
- 深い算術定理の原典全証明の再証明は当初の引用境界外。既存の章別数学・読者粒度監査の記録を利用した系列完了確認であり、今回新たな全73題の独立再計算や第三者査読、実ブラウザ目視を実施したという意味ではない。図・ラボの追加変更なし。
