# DREAM THEATER — BSD — 楕円曲線の算術とBSD予想（20講）

2026-11-29 分冊。2026-12-08 BSD1実装着手。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: EC1–11、MF4–8、AFR必要箇所、ANF、IWA18、GCO。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| BSD1 | 弱BSD・精密BSD：Q上の式、周期・regulator・Sha・Tamagawa・torsion | EC5–11、MF4–8、IWA18 | Q上の階数版・精密式、Taylor先頭係数と全因子を規格化。未導入因子は担当講へ予告し証明に使わない。 | rank0の空行列式1、rank1の微分、周期規約。 |
| BSD2 | 正準高さの二次性・双線形化・高さ行列（EC5–6との差分） | BSD1、EC5–6 | 倍加の誤差→極限→二次性・平行四辺形則・偏極。自由部分の正定値性とregulatorの基底不変性。 | rank2整数基底変換、torsion高さ零、部分群指数。 |
| BSD3 | 局所高さ・大域高さの分解と規格化 | BSD2、ANFの付値 | 局所高さの規格化、積公式と大域和、良還元・Archimedes例。存在定理は引用し有限個以外の消失を示す。 | 有理点分母と素点、モデル変更で和が不変。 |
| BSD4 | 最小Weierstrassモデル・Kodaira型・Tate algorithmの例 | EC7–8、ANFの局所体 | 整Weierstrass式・許容変換・Δ,c4,j・最小性、Kodaira記号。Tate algorithmは一般定理引用、p≥5代表例を判定。 | 良・乗法・加法還元、p=2,3への誤用。 |
| BSD5 | Néronモデル・成分群・Tamagawa数 | BSD4 | Néron mapping property・特殊ファイバー・恒等成分、Tamagawa数は成分群のF_q点。存在は引用し乗法例を計算。 | I_nの成分図、Galois固定点数。 |
| BSD6 | Tate曲線・分裂乗法的還元・局所高さの検算 | BSD3–5、ANFの完備体 | Tate一様化を引用、K×/q^Z・j展開・付値と成分群、Bernoulli多項式の局所高さ規格化。 | v(q)=nの商、分裂性、局所高さ。 |
| BSD7 | Néron微分・実周期・複素周期・積分の規格化 | BSD4–5、ECの複素一様化 | Néron微分・モデル変換、実成分数と絶対値積分、複素格子。Manin定数と基本周期を区別。 | 実根1個/3個の周期積分とスケール。 |
| BSD8 | Tate module・Weil pairing・局所Galois表現 | EC7–9、GCO1/4 | E[l^n]の遷移、T_l E、Weil pairingと行列式のcyclotomic character、良還元非分岐定理は引用。 | 2-torsionの作用、Frobenius trace/det。 |
| BSD9 | 有限Selmerの具体計算・2-descentの局所条件 | BSD8、GCO4–7、IWA18-THM-01/02 | 2-descentのKummer像、完全2-torsionの場合の平方類と積条件、有限S・実/p進局所可解性。 | y²=x³−xの候補列挙、Selmer次元とrank上界。 |
| BSD10 | Sha・Cassels–Tate双対・有限性と非退化性を区別 | BSD9、GCO8、IWA18 | Sha[n]とSelmer商、p-primaryと有限性、pairingの根基と可除部分。 | Selmer次元・torsion・Sha[n]、位数平方の条件。 |
| BSD11 | completed L関数・関数等式・root number・解析的階数 | EC8–11、MF4–8 | Euler積・導手・Gamma因子、関数等式（modularity引用）から中心での偶奇を導く。 | 良悪還元の因子、root number=-1と逆命題。 |
| BSD12 | モジュラー曲線X0(N)・Jacobian・Eへの写像とManin定数 | BSD7/11、MFのモジュラー曲線 | X0(N)・cusps・newform微分、J0(N)から最適商への写像は引用、引戻し微分の規格化。 | q展開、写像次数とManin定数。 |
| BSD13 | CM点・環類体・Heegner仮定とCM reciprocity | BSD12、ANFの類体論 | 虚二次体・order・環類体、Heegner仮定と巡回N-isogeny、CM reciprocityの引用。 | 素数分裂判定、CM格子とisogeny図。 |
| BSD14 | Heegner点のtrace・高さ・非零条件 | BSD13、BSD2/7 | Heegner点とtrace、環類体からKへの和、複素共役と符号、torsionと高さ零。 | 類数小のtrace、共役の和差、非零と非torsion。 |
| BSD15 | Rankin L関数と二次捻り・導関数の因子分解 | BSD11/13、AFRのRankin積 | 二次捻りEuler因子・base changeの因子分解、悪素点条件、中心値の積の微分。 | 符号別にL'(E/K,1)を展開。 |
| BSD16 | Gross–Zagier公式：規格化・外部定理・適用 | BSD14–15 | Gross–Zagierの版・Heegner仮定・最適商・規格化を固定して引用、中心導関数非零から非torsionを導く。 | 定数の正値性、高さの係数変換。 |
| BSD17 | Kolyvagin類：補助素数・派生作用素・局所制限 | BSD13–16、GCO4–7 | 補助素数・ノルム関係、群環派生作用素の恒等式を証明、Kummerから降下する条件。 | 巡回群のDとノルム、mod p不変性、悪い素数。 |
| BSD18 | Euler系の関係式・Selmer階数制御・有限性への論理 | BSD17、GCO6–8、BSD9–10 | Kolyvagin Euler系定理の仮定を引用、Selmer制御からrank・Sha有限性への論理、全素数への移行を区別。 | 局所直交条件、長さ評価、p例外。 |
| BSD19 | 解析的階数0／1の定理：補助二次捻りの非消滅を明示し階数とSha有限性を導出 | BSD15–18、BSD11 | rank0/1で補助虚二次体と捻り非消滅定理、rank(K)から±固有空間、Shaの制限・余制限でQへ降下。 | 符号別因子分解、rank表、2-primaryも含む有限性。 |
| BSD20 | 精密BSDのp部分・岩澤理論・例の数値検算・高階数の停止線 | BSD1–19、IWA18–20 | 精密式各因子を結合、既知p部分定理の還元・表現・素数条件を明記。高階数は境界。 | 具体曲線のtorsion・Tamagawa・regulator・周期・L値の検算。 |

## 2. 証明契約・依存

精密式因子・局所条件の定義と具体算出、rank 0/1の階数一致・Sha有限性、二次捻りの非消滅の適用を閉じる。Modularity、Gross–Zagier、Kolyvagin、一般Tate algorithm・Néronモデル存在は引用。p部分の既知定理は仮定を個別に区別する。全p・高階数は完了条件外。

GCOと早い実曲線・モデル講は並行可。BSD18/19はGCO双対・局所条件とBSD12–17を確認。

## 3. 文献と割付け

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| BSD | [Silverman, Advanced Topics in the Arithmetic of Elliptic Curves](https://link.springer.com/book/10.1007/978-1-4612-0851-8)、[Wiles, CMI problem description](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)、[Gross–Zagier seminar](https://math.bu.edu/people/svh/GrossZagier.html) | Néron・局所高さ・Heegner点・Euler系を分離。Gross–Zagier/Kolyvaginの厳密な定理を引用し帰結を証明 |

| 担当 | 参照する箇所（実装時に版・節を固定） |
|---|---|
| BSD2–8 / 12–19 | Silverman, Advanced Topics: local heights, arithmetic surfaces, Tate curve, complex multiplication；Gross–Zagier/Kolyvaginは一次定理と非消滅定理を別々に記録 |

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

BSD1の実装に伴い本PLANをplans_progressへ移動し、系列manifestと実装章の公開目次を登録する。後続の章・公開目次・knowledgeの先行登録はしない。

## 2026-12-11 系列完了記録

BSD1–20 の全20講を実装し、系列 manifest の全章を completed、代数系の科目別目次の全20項目を登録。本文の演習は Level A 80、Level B 70、Level C 20、計170題（すべて詳細解答付き）。chapter.yaml / knowledge.yaml の直接前提は全20講で一致し、系列内の前方参照なし。系列内の本文 stable anchor 参照は取得した全20本文で照合した。

既存の数理・読者粒度査読記録：BSD1 [#5294](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5294)、BSD2 [#5300](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5300)、BSD3 [#5304](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5304)、BSD4 [#5314](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5314)、BSD5 [#5325](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5325)、BSD6 [#5329](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5329)、BSD7 [#5339](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5339)、BSD8 [#5354](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5354)、BSD9 [#5360](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5360)、BSD10 [#5374](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5374)、BSD11 [#5384](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5384)、BSD12 [#5395](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5395)、BSD13 [#5402](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5402)、BSD14 [#5413](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5413)、BSD15 [#5423](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5423)、BSD16 [#5431](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5431)、BSD17 [#5450](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5450)、BSD18 [#5452](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5452)、BSD19 [#5462](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5462)。各PRがmergedであり、BSD1–19 の現行本文のblob SHAが対応する追跡監査PRのマージ時本文と一致することを確認した。BSD20の追跡監査・局所修正は本移動PRに記録する。系列完了判定は各講の既存査読証拠と系列内接続・依存・公開目次の照合を組み合わせるもので、別の第三者による全20講の独立再証明ではない。

引用契約は維持する。Gross–Zagier、Kolyvagin等の原論文の完全証明、全素数に対する精密式および高階数の一般証明は本PLANの対象外である。別系列を完了扱いにしない。系列共通ルーターに変更はない。
