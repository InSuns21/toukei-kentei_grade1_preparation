# DREAM THEATER — ETO — エタールコホモロジー・有限体ゼータ（共有発展）（12講）

2026-11-29 分冊。設計済・未着手。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: AG3、CATB5、CATB7、GCO1–4、ATOP16–22,28–37,41–42（比較の箇所）。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| ETO1 | エタール射と標準例・Zariskiとの差 | AG3の射・微分、CATB5 | 有限表示・平坦・非分岐から標準エタール表示のJacobian判定へ。開埋込み・有限分離拡大を検証。 | k[t]/(t²-a)の標数・判別式、分岐点、Zariskiとの近傍図。 |
| ETO2 | 有限エタール被覆・幾何的基本群とGalois作用 | ETO1、ANFのGalois理論 | 幾何点・有限被覆・ファイバー関手、Galois圏の分類は引用しSpec kの有限集合対応を証明。基本群完全列の幾何連結条件。 | 有限体の被覆とFrobenius軌道、非幾何連結例。 |
| ETO3 | 小エタールsite・層・構成可能層 | ETO1–2、CATB5 | 小エタールsiteの対象・被覆、層条件・茎、定数と局所定数、構成可能性。幾何点の保守性は引用。 | 分離多項式の根の層、ファイバー積図。 |
| ETO4 | 導来大域切断・有限係数の計算・長完全列 | ETO3、CATB7-01/05、GCO1–2 | 切断の左完全性・入射分解・長完全列。Čech比較の条件、Spec kのGaloisコホモロジーとの同定。 | 有限体のH^0,H^1、Čech微分を計算。 |
| ETO5 | Kummer列・Pic・Brauer・Tate twist | ETO4、GCO4、AG3 | n可逆のKummer層列を局所根で証明、Pic/n・H²(μ_n)・cohomological Brauerのn-torsion。Azumayaとの比較条件、Tate twist。 | P¹のPicとc1、標数pのμ_p反例。 |
| ETO6 | 固有基底変換・滑らかな基底変換の主張と適用条件 | ETO4–5 | 固有基底変換と滑らかな基底変換を係数条件込みで別々に引用、stalkと幾何ファイバーの同定。 | P¹族・開曲線の退化、cartesian square。 |
| ETO7 | 有限体のFrobenius・幾何的／算術的規約 | ETO2/4、ANFの有限体 | 算術Frobeniusと幾何Frobeniusの逆関係、作用の反変性・点数規約。有限体拡大での冪。 | 次数2・3の閉点、μ_lのtwistの符号。 |
| ETO8 | l進系・逆極限・曲線のコホモロジー | ETO5–7、CATB7-05、AG3の曲線 | l≠p、有限係数系・遷移写像、Mittag–Leffler・lim¹消失条件、Z_lからQ_l。曲線H^iとJacobianのTate module同定を引用。 | P¹・楕円曲線のBetti数、逆極限の失敗例。 |
| ETO9 | Poincaré双対性・Künneth・cycle class比較 | ETO8、ATOP34–37/41–42（比較） | 滑らか固有次元dのtrace・twist・双対・Künnethを引用、次数とpairingを導出。非固有H_cを区別。 | P¹×P¹の積とtrace、A¹のHとH_c。 |
| ETO10 | Lefschetz跡公式と点数の導出 | ETO7–9 | 跡公式を仮定付き引用、Frobenius冪の跡から指数母関数、log det恒等式でゼータ有理性を導く。 | P¹のゼータ、楕円曲線の拡大体3個の点数。 |
| ETO11 | 曲線のWeil予想：Jacobian・Frobenius・正値性による証明 | ETO8–10、EC7–8、AG3の曲線 | Jacobian・偏極・Rosati正値性を補題ごとに固定。FrobeniusとVerschiebungの積q、正値性から固有値絶対値√qを導く。正値性自体は原典引用。 | Hasse境界、相反根、点数評価。補題過密なら分講。 |
| ETO12 | 高次元Weil予想の定理とDeligneの証明構造・Tate予想／RHPへの境界 | ETO9–11 | Weil予想4項の区別、Deligne純性の定理・証明構造は引用し跡・双対から帰結を導く。Tate予想やRH/GRHへの非含意。 | P²と曲線積のゼータ、重み・twist。 |

## 2. 証明契約・依存

Kummer、跡公式から点数、曲線Weil予想の標準証明を閉じる。基底変換・跡公式そのもの・一般Deligne純性は引用。ETO11のJacobian/Rosatiの正値性を証明または引用条件を特定。

GCO1–4との境界を切り、BSDの階数0/1の全履修前提にしない。RHP28の比較はETO5/9など必要箇所のみ。

## 3. 文献と割付け

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| エタール | Milne, Lectures on Etale Cohomology / Abelian Varieties（上記公開ノート） | site、有限係数、l進、跡公式、曲線のWeil予想へ。Deligneの一般定理は引用境界 |

| 担当 | 参照する箇所（実装時に版・節を固定） |
|---|---|
| ETO1–5 / 6–12 | Milne, [Lectures on Etale Cohomology](https://www.jmilne.org/math/CourseNotes/) のエタール射・層・基本性質、proper/smooth base change、双対・跡公式。曲線のWeil証明はAbelian Varietiesの偏極・Rosati/Frobeniusも照合 |
| RCG1–8 / RFL1–16 | Topping、Chow–Knopf、Chow–Lu–Ni：comparison、injectivity、convergence、evolution equations、maximum principles、derivative estimates |

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録する。章・manifest・公開目次・DAGの先行登録はしない。
