# DREAM THEATER — M3T — 3次元多様体論（12講）

2026-11-29 分冊。設計済・未着手。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: ATOP、GEO1–9。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| M3T1 | 滑らかな閉3多様体・三角形分割・PL／smooth境界 | ATOP10–12、GEO1–3 | 閉滑らか3多様体、三角形分割・頂点link。MoiseのPL/smooth関係は引用、境界と閉を区別。 | 四面体境界、solid torus、頂点link図。 |
| M3T2 | handlebody・Heegaard分解・基本群の表示 | M3T1、ATOP7–9 | handlebodyと自由群、Heegaard分解の存在入力、van Kampenで貼付曲線から群表示。 | S³・S²×S¹、meridian/longitude図。 |
| M3T3 | 連結和・分離2球面・prime／irreducibleの違い | M3T2、ATOP7/34–37 | 連結和と分離球、van Kampenで自由積、primeとirreducibleを区別。 | S²×S¹の非分離球、切断図。 |
| M3T4 | sphere theorem・loop theoremの正確な適用（外部定理） | M3T3、ATOPの基本群 | sphere theorem・loop theoremを向き付け・境界条件付きで引用。π2からessential sphere、圧縮円板への論理。 | handlebodyの圧縮円板、S²×S¹の球。 |
| M3T5 | prime分解・有限性・一意性の証明の骨格 | M3T3–4 | Kneser有限性・Milnor一意性を明示し正規曲面の複雑度・交差除去の核心を説明。深い補題は原典指定。 | 球の切断・cap順序、自由積だけで一意性を証明しない。 |
| M3T6 | Dehn surgery・solid torus・lens spaceの計算 | M3T2/5 | 境界トーラスの斜率・Dehn filling・SL2(Z)貼付、lens spaceの基本群とH1。 | L(p,q)の群、meridianの像、手術図。 |
| M3T7 | 被覆・球面空間形・有限群作用 | M3T6、ATOP9 | 自由有限群作用・球面空間形、被覆群と位相。丸い球の等長作用、一般分類は引用。 | 巡回群作用、RP³、単連結なら群自明。 |
| M3T8 | 3次元の八幾何と幾何構造の例 | M3T7、GEOの曲率 | Thurston八幾何の模型・等長作用・コンパクト商、局所幾何と大域位相。幾何化を前提にしない。 | 球、双曲、S²×R、Nil/Solの模型。 |
| M3T9 | compressible／incompressible torusとJSJの位置付け | M3T4/6/8 | 圧縮可能トーラス・π1単射、JSJ定理の仮定を引用。有限消滅と長時間幾何化の境界。 | solid torusとT³のトーラス、切断図。 |
| M3T10 | 首の切断・球でcap・連結和の逆操作 | M3T3/5 | S²の管状近傍を切断しcap。分離時の連結和と非分離時のS²×S¹因子を向き付け条件下で復元。 | 首を切る図、自由積とZ因子。 |
| M3T11 | 単連結・H2・pi2とS2掃引族への位相的準備 | M3T1/3/4、ATOPのホモロジー・双対、HTOP6（未実装） | 単連結閉向き付き3多様体のH2=0を双対性から示し、HTOP6のHurewiczでπ2≅H2、2連結からπ3≅H3を導く。非自明な掃引族の入口。 | S³のπ2とπ3の違い、掃引族と懸垂の図。 |
| M3T12 | 手術後消滅から初期多様体の連結和を復元し単連結で結論 | M3T7/10–11 | 有限手術とdiscardの逆操作。許された成分の分類を入力とする条件付き位相補題として証明しPCPへの循環を作らない。 | 球面空間形・S²×S¹の自由積、単連結なら各因子S³。 |

## 2. 証明契約・依存

3次元多様体の分解・手術の位相とPCPに必要な単連結性保存、掃引族のホモトピー入力を閉じる。Moise・sphere/loop theoremの引用条件を記録。

ATOPの早い章から先行可能。M3T11では[HTOP6](DREAM_THEATER_HIGHER_HOMOTOPY_THEORY_PLAN.md)の高次Hurewicz（2連結時のπ₃≅H₃）が必要。ATOP26の次数1とは別。PCP24–30の位相入力。

## 3. 文献と割付け

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| 位相 | [Hatcher, Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) Ch.1–3、[Notes on Basic 3-Manifold Topology](https://pi.math.cornell.edu/~hatcher/3M/3Mdownloads.html) | 基本群→鎖→双対、3次元分解の独立科目。高次ホモトピー全般は対象外 |

| 担当 | 参照する箇所（実装時に版・節を固定） |
|---|---|
| RCG1–8 / RFL1–16 | Topping、Chow–Knopf、Chow–Lu–Ni：comparison、injectivity、convergence、evolution equations、maximum principles、derivative estimates |
| M3T1–12 | Hatcher, Notes on Basic 3-Manifold Topology：prime decomposition、compression、surgery；Moiseとsphere/loop theoremは別途引用 |

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録する。章・manifest・公開目次・DAGの先行登録はしない。
