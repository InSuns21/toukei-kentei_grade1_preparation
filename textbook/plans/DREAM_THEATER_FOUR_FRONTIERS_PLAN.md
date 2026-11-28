# DREAM THEATER — FOUR FRONTIERS: RH・BSD・Hodge・Poincaré 統合到達計画

設計確定日: 2026-11-25 JST。監査基準 main: `83966cbce09f7329c24d4e6c4d4c0160b3f8185d`。
状態: 設計済・未実装。2026-11-26改訂: 新規10系列172講（独立ATOP42講と共有発展ETO12講を含む）。既存RHP34講を加えた固有の今後の講義枠206講。既存CATB7の5講は前提として再利用し、新規数には含めない。RMT30講は既存の独立選択科目。講数は以下の中心問い・証明責務を満たす設計値であり、実装時の厳密な数学査読で分割が必要なら変更理由と差分を記録する。15回制などによる水増しはしない。

## 0. 射程と成功条件

- RH/Dirichlet GRH: 11/20 Alpöge–Claude形式証明の認証と自然言語再構成を区別。既存[RHP34講](DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md)・[数論横断ルート](DREAM_THEATER_IWASAWA_AUTOMORPHIC_RH_ROUTE_PLAN.md)を正本とし、研究進展で改版する。一般保型L関数のGRHまで証明されたとはしない。
- BSD: Q上の楕円曲線の階数版・精密版、解析的階数0/1の階数一致とSha有限性を正確な外部定理から導出。Gross–Zagier/Kolyvaginの原論文全証明、全pの精密式、高階数の一般証明は今回の完了条件ではない。
- Hodge: 滑らかな複素射影多様体、有理係数、cycle classの像として定式化。Lefschetz (1,1)と次元3以下の証明を閉じる。一般余次元・整数係数版と混同しない。
- Poincaré: 閉単連結3多様体のS^3との同相を有限時間消滅・手術の位相から証明。長時間幾何化の全証明は別計画。Morgan–Tianの論証を追える粒度が目標。大定理を引用する場合、仮定・結論・適用・原典節・証明責務を明記し、引用だけで全証明の自力再構成を完了扱いしない。

## 1. 既存資産の監査とcanonical owner

全体のmanifestディレクトリ、plan/plan_done/plans_progress、科目別公開目次（基礎・基礎論・解析・幾何・代数）、dependency-graph.md、knowledge-dag.yaml、courses.jsonを確認。下表は対象分野のmanifestと選択したchapter.yamlのlearning objectives/定理を確認した結果であり、全既存章の本文・knowledge.yaml・全stable anchorの独立数理再査読ではない。status=completedは実装済の根拠であって、未検証の一般化を正当化しない。

| 必要項目 | 既存正本候補 | 残差と担当 |
|---|---|---|
| ζ、Dirichlet L、素数定理、明示公式 | CA12、ANT1–8（8完了） | RHP既存34。再新設なし |
| 数体・局所体・類体論 | ANF1–22（22完了） | GCOは双対・高次コホモロジーに限定 |
| 古典・局所大域保型理論 | MF1–8（8完了）、AFR1–24（24完了） | RHP・BSDの応用のみ。一般Langlandsは停止線 |
| 楕円曲線・降下・L因子 | EC1–11（11完了） | BSDは高さの精密化、Néronモデル、Heegner点。EC11のModularityは外部引用 |
| 岩澤・Selmer | IWA1–20（20完了）、IWA18-THM-01/02/06 | Kummer/Selmer完全列は既出。GCOは双対性拡張、BSDは具体計算・応用 |
| 可換代数・層・スキーム | AG1-01〜12、AG2-01〜12、AG3-01〜14（38完了） | AG3-13は孤立交点の局所長まで、一般交叉理論はCYC |
| 圏論・site・導来 | CAT1–4、CATB1–5（完了）、CATB7-01〜05（planned） | 新設しない。CATB7の実装済み部分のみ依存可能 |
| 基本群・特異ホモロジー・整数格子 | TOP1–7（一般位相）、GEO9（de Rham） | 公開目次に独立代数的トポロジーなし。ATOP |
| 複素多様体・Dolbeault・束 | CM1-01〜10、CM2-01〜11（21完了） | 新設なし |
| GAGA・Chow定理・Picard | CAG1-01〜14（14完了） | CYC/HCPはcycle class・指数完全列に集中 |
| Kähler幾何・Chern類 | KAH1-01〜16（16完了）、GBG20–24 | CYCではChow群側のChern類と比較 |
| Hodge分解・Hard Lefschetz・純Hodge | HOD1-01〜16（16完了）、GA6-THM-03/04 | HOD1-11-THM-01、HOD1-13-THM-03、HOD1-15の有理類を参照。HCPは(1,1)、サイクル、既知ケース |
| 変形・周期写像 | DEF1-12/13、CYG1/MIR（関連） | HCPの変動は既出定義を再掲しない。MIR/Floerは必修にしない |
| Riemann幾何・比較 | GEO12–19、NPCG1–12 | CAT(0)比較と曲率付き滑らかなコンパクト性を区別。RCG |
| 幾何解析・Sobolev・熱核 | GA1–9（9完了）、GA6/7、GPDE、EVOL1–6、NPDE4–7 | 変動計量の準線形系、曲率評価はRFL/PCP |
| 変分・極小曲面 | VAR4–12、GMTの必要部分 | sweepout/minimax幅はPCP。一般GMT全履修は不要 |
| 3次元位相・手術・Ricci flow | GEO/GA/VAR等の前提 | M3T/RFL/PCPで独立所有 |
| エタール・有限体コホモロジー | EC7–8、AG3、ANF、CATB5 | ETO12。一般Deligne証明は停止線、RHの形式証明の前提と一律にしない |

ANT+ANF+EC+MF+AFR+IWA+AG+CM+CAG+KAH1+HOD1+GA=207 completed chapters（12系列のみの重複なし集計）。他の既存科目を加算した総数ではない。比較の新規172講は「差分の設計」なので、207を全て必修にするわけではない。既存結果へのリンクは執筆時にchapter.yaml/knowledge.yaml/index.mdの実在アンカーを確認する。

## 2. 文献校正と設計判断

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| 位相 | [Hatcher, Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) Ch.1–3、[Notes on Basic 3-Manifold Topology](https://pi.math.cornell.edu/~hatcher/3M/3Mdownloads.html) | 基本群→鎖→双対、3次元分解の独立科目。高次ホモトピー全般は対象外 |
| 算術 | [Milne, Course Notes](https://www.jmilne.org/math/CourseNotes/)、[Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/index.html)、[MIT 18.783 readings](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/pages/readings/) | Galois双対・Kummer・既存ECと重複しない算術へ |
| BSD | [Silverman, Advanced Topics in the Arithmetic of Elliptic Curves](https://link.springer.com/book/10.1007/978-1-4612-0851-8)、[Wiles, CMI problem description](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)、[Gross–Zagier seminar](https://math.bu.edu/people/svh/GrossZagier.html) | Néron・局所高さ・Heegner点・Euler系を分離。Gross–Zagier/Kolyvaginの厳密な定理を引用し帰結を証明 |
| エタール | Milne, Lectures on Etale Cohomology / Abelian Varieties（上記公開ノート） | site、有限係数、l進、跡公式、曲線のWeil予想へ。Deligneの一般定理は引用境界 |
| Hodge | Claire Voisin, Hodge Theory and Complex Algebraic Geometry I, II（[大学講義シラバス](https://math.illinois.edu/resources/syllabus-math-514)、[Cambridge I目次](https://www.cambridge.org/core/books/abs/hodge-theory-and-complex-algebraic-geometry-i/contents/30F15472C7CC34C4C61E0CF7533F94FC)）、[Deligne, CMI](https://www.claymath.org/millennium/hodge-conjecture/) | Kähler/Hodgeの既存講を維持しcycle classと既知例へ |
| 交叉 | [Fulton, Intersection Theory](https://link.springer.com/book/10.1007/978-1-4612-1700-8) | Chow群・proper/flat/Gysin・対角交叉。全21章の翻案をしない |
| Ricci | [Topping, Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/)、[Chow–Knopf](https://doi.org/10.1090/surv/110)、[Chow–Lu–Ni](https://doi.org/10.1090/gsm/077) | DeTurck、最大値原理、pinching、Shi、Hamilton compactnessを先に整備 |
| Poincaré | [Morgan–Tian, Ricci Flow and the Poincaré Conjecture](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/)、[Kleiner–Lott, Notes on Perelman’s Papers](https://math.berkeley.edu/~lott/ricciflow/perelman)、[Bamler graduate course](https://math.berkeley.edu/~rbamler/rfclass.html) | 非崩壊→kappa解→標準近傍→手術→消滅。Morgan–Tian第4部を有限時間消滅の基準 |
| RH | [Lean/Mathlib共同声明](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)、[Rubinstein作業稿・検証](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)、[MIT検証](https://math.mit.edu/~drew/grh/) | 既存RHPの版管理を継続。一般教科書は基礎、最新研究資料は証明責務の出典 |

今回は公開目次・講義案内・公式問題記述と関連資料の範囲を比較した。市販書全頁の精査や原論文全証明の再現を済ませたという意味ではない。各講の執筆時に該当節・版・定理番号と証明条件を固定し、原文や演習を転載しない。

## 3. 新規系列・講数（設計確定）

| 系列 | 内容 | 講数 | 直接の入口候補 |
|---|---|---:|---|
| ATOP | [位相幾何学 I–III（独立PLAN）](../plans_progress/DREAM_THEATER_ALGEBRAIC_TOPOLOGY_PLAN.md) | 42 | TOP1–7、抽象代数、FIX1、MOD2、CATB7/GEO（必要箇所） |
| GCO | 算術コホモロジーと双対性 | 8 | ANF9–21、IWA18、CATB7-01〜05 |
| ETO | エタールコホモロジー・有限体ゼータ（共有発展） | 12 | AG3、CATB5、CATB7、GCO1–4、ATOP16–22,28–37,41–42（比較の箇所） |
| BSD | 楕円曲線の算術とBSD予想 | 20 | EC1–11、MF4–8、AFR必要箇所、ANF、IWA18、GCO |
| CYC | 交叉理論と代数的サイクル | 12 | AG2–3、CAG、ATOP28–37,41–42、GBG20–24 |
| HCP | Hodge予想と発展Hodge理論 | 12 | HOD1、CAG1-05〜10、CYC、ATOP、DEF1-12〜13（変動のみ） |
| RCG | Riemann幾何・幾何解析のコンパクト性 | 8 | GEO12–19、GA1–7、VAR4–8、GPDE、NPCGは必要箇所のみ |
| M3T | 3次元多様体論 | 12 | ATOP、GEO1–9 |
| RFL | HamiltonのRicciフロー | 16 | RCG、GA、EVOL、GPDE、NPDE4–7 |
| PCP | PerelmanのRicciフローとPoincaré予想 | 30 | RFL、M3T、VAR、GA、RCG |
| | **新設合計** | **172** | 共有発展ETO12を含む |

### 計数の区分

- 新設必修本線160講（ATOP42 + GCO8 + BSD20 + CYC12 + HCP12 + RCG8 + M3T12 + RFL16 + PCP30）と共有発展ETO12講＝172講。
- 既存の未実装RHP34を含め206講。CATB7の既存planned 5を含めた残作業は211講（この5講が未実装の基準コミットにおいて）。CATB8の2講、RMT30、一般Langlands/モチーフ、全幾何化は別枠。
- 系列IDは現行manifest一覧と衝突なし。実際の章ID・パスは初回実装時に再チェック。講番号の一意性と件数はこの表、下の9系列のシラバス、独立ATOP PLANで一致させる。

## 4. 正式シラバス：各講の中心問い・証明責務

各行は独立の主要学習目標・証明責務を持つ。外部引用と本文で証明すべき結果を区別し、単一の講が過密であれば規約に従い分割理由を残す。

### ATOP — 位相幾何学 I–III（42講、独立PLAN）

2026-11-26改訂：旧14講を未実装の段階で大学標準の独立科目へ再編。全42講の題名・証明責務・85図題と旧ID対応、実装状態の正本は[独立ATOP PLAN](../plans_progress/DREAM_THEATER_ALGEBRAIC_TOPOLOGY_PLAN.md)。本横断PLANの講数に一度だけ含める。I ATOP1–12（図形・基本群・曲面）、II ATOP13–27（ホモロジー・写像度・応用）、III ATOP28–42（コホモロジー・双対性・多様体）。独立PLANとして状態管理し、本文実装時に他の9系列を同時着手扱いしない。

### GCO — 算術コホモロジーと双対性（8講）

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

### ETO — エタールコホモロジー・有限体ゼータ（共有発展）（12講）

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

### BSD — 楕円曲線の算術とBSD予想（20講）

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

### CYC — 交叉理論と代数的サイクル（12講）

入口: AG2–3、CAG、ATOP28–37,41–42、GBG20–24。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| CYC1 | サイクル群・次元／余次元・有理同値・Chow群 | AG2–3 | cycle、関数のdivisor（非正規なら長さ）、有理同値、Chow群、次元添字と余次元。 | P¹の二点差、A¹/P¹のCH0、重複度。 |
| CYC2 | 主因子とCH^1・Picの同一視・滑らかさの必要性 | CYC1、AG3、CAG | Cartier/Weil因子、線束対応、滑らかな整多様体のCH¹≅Picを証明。 | P¹のO(d)、特異曲面、局所方程式の遷移。 |
| CYC3 | 固有pushforward・平坦pullback・次数と射影公式 | CYC1–2 | 固有pushforwardの体拡大次数と次元落ち、平坦pullbackの相対次元・長さ、有理同値との両立。因子版射影公式。 | P¹の有限写像、非支配成分、ファイバー多重度。 |
| CYC4 | 局所化完全列とホモトピー不変性の主張・計算 | CYC3 | 局所化完全列をcycleの閉包で証明、ベクトル束のホモトピー不変性の証明入力を特定。 | A^n/P^nの開閉分解、CHの帰納計算。 |
| CYC5 | Cartier因子との交叉・AG3-13の局所長から一般構成 | CYC2–4、AG3-13 | Cartier因子の交叉を線束で定義、包含される成分も扱い有理同値・射影公式を証明。 | 接線と横断の局所長、自己交叉。 |
| CYC6 | ベクトル束・射影束公式・ChowのChern類 | CYC5、GBG20–24 | 射影束公式の生成元・関係式、線/商の符号規約、Chern類と分裂原理からWhitney和。 | O(a)⊕O(b)のChern多項式、P¹束のpushforward。 |
| CYC7 | 正則埋込み・法束・正規錐 | CYC3/6、AGの正則列 | 正則埋込み・I/I²、associated gradedから法錐、正則列なら法束との同型。 | 座標部分空間、非正則例、錐と束の図。 |
| CYC8 | 変形による法錐とGysin写像の構成 | CYC4/7 | blow-upで変形空間を構成、一般ファイバーX・特殊ファイバー法錐、specializationと逆ベクトル束pullbackでrefined Gysin。 | A²の原点、零切断の自己交叉、変形図。 |
| CYC9 | 対角埋込みによる滑らかな多様体の交叉積・余次元 | CYC6/8 | 対角正則埋込み・外積とGysinで交叉積、結合・可換・単位は整合補題を明示して証明。 | P²の直線²、P¹×P¹、非横断の補正。 |
| CYC10 | 複素サイクルの基本類・Gysin・cycle class写像と積の整合性 | CYC9、ATOP34–37/41–42、CAG | 複素向き・基本類・双対、特異部分の基本類、有理同値の消失とGysin/積の整合。 | P²の曲線次数、積、余次元2p。 |
| CYC11 | 代数的／ホモロジー的／数値的同値と対応の合成 | CYC9–10 | 有理→ホモロジー→数値同値、対応の積とpushforwardで合成、対角の恒等性。逆含意は主張しない。 | 曲線の次数0因子、P¹の対応合成。 |
| CYC12 | 射影空間・積・曲面・blow-upのChowとコホモロジー比較 | CYC4/6/9–11 | 射影空間・積の環、滑らかな中心のblow-up公式の仮定と証明入力、例外因子の自己交叉。 | Bl_p P²のH,E交叉行列とP¹×P¹。 |

### HCP — Hodge予想と発展Hodge理論（12講）

入口: HOD1、CAG1-05〜10、CYC、ATOP、DEF1-12〜13（変動のみ）。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| HCP1 | 有理Hodge類・Tate twist・予想の同値定式化 | HOD1-11/13/15、CYC10 | 純Hodge構造・Tate twist・有理Hodge類、cycle classが(p,p)型の理由、予想の全射形。 | 曲線・P¹×P¹のdiamond、有理構造。 |
| HCP2 | 指数完全列・Picard群・第一Chern類 | HCP1、CAGのGAGA、CMの層 | 指数列の局所対数から完全性、H¹(O×)→H²(Z)とc1規格化。 | P¹の遷移関数z^d、2πi、層と大域全射の差。 |
| HCP3 | Lefschetz (1,1)定理：指数列・Hodge分解・GAGAで閉じる | HCP2、HOD1、CAG | H²(Z)→H²(O)が(0,2)射影と対応、共役性から整数(1,1)類、GAGAで代数的線束。 | torsionを含む整数類、有理類の分母払い。 |
| HCP4 | Hard Lefschetzで複素次元3以下の全余次元を証明 | HCP3、HOD1-13、CYC9–10 | Hard Lefschetzで次元3のH²→H⁴、Q同型・型移動・超平面類の積から証明、端次数も確認。 | 次元4の中間次数では届かない理由。 |
| HCP5 | 曲線の積・射影空間・曲面の例と具体cycle class | HCP4、CYC12 | Künnethとcycle classで射影空間・曲面・曲線積、H¹⊗H¹はJacobian間Hom対応を条件付き引用。 | 対角・水平垂直因子、楕円曲線積。 |
| HCP6 | K3曲面のPicard格子・有理(1,1)とHodge数の区別 | HCP3/5、HOD1 | K3のHodge数・H²格子、Néron–Severi群、Picard数とh¹¹を区別。格子符号は定理明示。 | 偏極の平方、Picard数1と高Picard数。 |
| HCP7 | 中間Jacobian・Abel–Jacobi写像と積分の周期 | HCP1、CYC10–11 | homologically trivial cycleの境界鎖と周期差、filtrationから中間JacobianとAbel–Jacobiを構成。 | 曲線の点差と経路積分、鎖変更で周期差。 |
| HCP8 | Griffiths群・通常関数・有理同値より弱い不変量 | HCP7、CYC11 | Griffiths群（ホモロジー/代数同値）と有理同値、Abel–Jacobiは代数同値で一般に零ではない。通常関数と水平性の入力。 | 曲線の次数0因子、族の周期変化。 |
| HCP9 | 混合Hodge構造：重み・開曲線の具体例 | HCP1、ATOPの対の長完全列 | 重み・Hodge filtration、開曲線の留数列から重み1/2。一般存在は引用。 | P¹からr点、穿孔楕円曲線の次元。 |
| HCP10 | Hodge構造の変動・Hodge locus・Cattani–Deligne–Kaplanの適用境界 | HCP9、DEF1-12/13 | 局所系・Gauss–Manin・周期写像・Griffiths横断性、Hodge locusとCattani–Deligne–Kaplanを仮定付き引用。 | 楕円曲線の周期、固定類と可変filtrationの図。 |
| HCP11 | 整数Hodge予想の反例・torsionと有理係数の違い | HCP3/10、ATOPの整数係数 | 整数版と有理版、Atiyah–Hirzebruch型torsion障害を原典引用しQ化で消えることを示す。 | torsion群のQ化、整数反例は有理反例でない。 |
| HCP12 | 次元4の中間次数・既知例・Tate予想／モチーフとの接点と未解決性 | HCP4–11 | 次元4のprimitive中間次数、既知例の仮定と未解決、Tate/モチーフとの接点は定式化のみ。 | Lefschetz分解の次数、既知と未知部分。 |

### RCG — Riemann幾何・幾何解析のコンパクト性（8講）

入口: GEO12–19、GA1–7、VAR4–8、GPDE、NPCGは必要箇所のみ。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 内容・証明責務 |
|---|---|
| RCG1 | 曲率テンソル・Ricci・断面曲率の規約と次元3の恒等式 |
| RCG2 | 測地線・距離関数・cut locusの障害とHessian比較 |
| RCG3 | Jacobi場とRiccati方程式・Laplace比較 |
| RCG4 | Bishop–Gromov体積比較・スケールと下限 |
| RCG5 | 単射半径・共役半径・Cheeger型下界の証明責務 |
| RCG6 | 局所Sobolev・等周・調和座標と正則性 |
| RCG7 | pointed Cheeger–Gromov収束・幾何的コンパクト性 |
| RCG8 | スケール変換・曲率導関数・pointed極限の例 |

### M3T — 3次元多様体論（12講）

入口: ATOP、GEO1–9。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 内容・証明責務 |
|---|---|
| M3T1 | 滑らかな閉3多様体・三角形分割・PL／smooth境界 |
| M3T2 | handlebody・Heegaard分解・基本群の表示 |
| M3T3 | 連結和・分離2球面・prime／irreducibleの違い |
| M3T4 | sphere theorem・loop theoremの正確な適用（外部定理） |
| M3T5 | prime分解・有限性・一意性の証明の骨格 |
| M3T6 | Dehn surgery・solid torus・lens spaceの計算 |
| M3T7 | 被覆・球面空間形・有限群作用 |
| M3T8 | 3次元の八幾何と幾何構造の例 |
| M3T9 | compressible／incompressible torusとJSJの位置付け |
| M3T10 | 首の切断・球でcap・連結和の逆操作 |
| M3T11 | 単連結・H2・pi2とS2掃引族への位相的準備 |
| M3T12 | 手術後消滅から初期多様体の連結和を復元し単連結で結論 |

### RFL — HamiltonのRicciフロー（16講）

入口: RCG、GA、EVOL、GPDE、NPDE4–7。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 内容・証明責務 |
|---|---|
| RFL1 | Ricciフロー・定曲率空間・積計量・スケール |
| RFL2 | 逆計量・体積要素・接続の変分 |
| RFL3 | 曲率テンソル・Ricci・スカラー曲率の発展 |
| RFL4 | 微分同相不変性と弱放物性 |
| RFL5 | DeTurck trick・strict parabolicity |
| RFL6 | 短時間存在と一意性：準線形放物系の入力と復元 |
| RFL7 | スカラー最大値原理・曲率下限 |
| RFL8 | テンソル最大値原理・不変凸錐 |
| RFL9 | 3次元曲率作用素とHamilton–Ivey pinching I |
| RFL10 | Hamilton–Ivey pinching II：ODE barrier・例外領域 |
| RFL11 | Shi導関数評価 I：局所化とBernstein法 |
| RFL12 | Shi導関数評価 II：高階帰納・完全性 |
| RFL13 | 延長条件と有限時間特異点・point picking |
| RFL14 | Hamiltonコンパクト性定理：時空間極限と単射半径 |
| RFL15 | Ricci soliton・自己相似解・丸い球と円柱 |
| RFL16 | Hamilton Harnack評価の主張・非負曲率・ancient解への接続 |

### PCP — PerelmanのRicciフローとPoincaré予想（30講）

入口: RFL、M3T、VAR、GA、RCG。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 内容・証明責務 |
|---|---|
| PCP1 | 共役熱方程式・測度の保存・後退時間 |
| PCP2 | F汎関数の第一変分と単調性 |
| PCP3 | Wエントロピー・規格化・単調性の全計算 |
| PCP4 | mu／nu汎関数・下界・スケール不変性 |
| PCP5 | 閉多様体の局所非崩壊 I：テスト関数と対数Sobolev |
| PCP6 | 局所非崩壊 II：局所化・曲率上界・背理法 |
| PCP7 | L長さ・第一変分・L測地線 |
| PCP8 | L長さの第二変分とreduced distance不等式 |
| PCP9 | reduced volume単調性とrigidity |
| PCP10 | point picking・parabolic rescaling・特異点極限 |
| PCP11 | 3次元kappa解の定義・pinching・非崩壊 |
| PCP12 | kappa解の曲率比較・Harnack・局所微分評価 |
| PCP13 | 非コンパクトkappa解の漸近縮小解・体積比 |
| PCP14 | kappa解の標準近傍：neck／cap／compact |
| PCP15 | 標準近傍定理 I：反証列・blow-up極限 |
| PCP16 | 標準近傍定理 II：スケールと時間の一様性 |
| PCP17 | 標準解・capモデルの構成と存続 |
| PCP18 | 手術パラメータ：epsilon、r、delta、hと切断曲率 |
| PCP19 | strong neckの同定・切断・cap貼付と曲率制御 |
| PCP20 | 手術後の標準近傍と短時間局所制御 |
| PCP21 | 手術付き非崩壊定理：L曲線と手術障害 |
| PCP22 | 帰納的手術フロー存在：パラメータ選択と局所有限性 |
| PCP23 | 体積減少・discardされる成分・有限時間の手術数 |
| PCP24 | 極小曲面／minimax幅の定義と正値性 |
| PCP25 | 球面積の変分・Gauss–Bonnet・幅の微分不等式 |
| PCP26 | 手術を跨ぐ幅の制御・掃引族の変形 |
| PCP27 | 有限時間消滅：微分不等式の積分と位相条件 |
| PCP28 | 消滅した成分の位相分類・連結和復元 |
| PCP29 | Poincaré予想の完全な論理鎖と依存監査 |
| PCP30 | 幾何化の長時間側との区別・総合証明・典型的循環の排除 |

## 5. 依存順と独立着手可能性

```text
TOP → ATOP1–12 → ATOP13–27 → ATOP28–42 → CYC → HCP
                    ↘ M3T ──────────────────┐
GEO/GA/GPDE/VAR → RCG → RFL → PCP1–23 ───────┼→ PCP24–30
                                              ┘
ANF/EC/IWA18/CATB7 → GCO → BSD
AG3/CATB5/CATB7/GCO1–4 → ETO (比較はATOP該当章)
ANT/ANF/MF/EC/AFR/IWA → RHP（既存34）
```

- ATOP1（以後は必要前提が揃い次第）, RCG1, BSD1–7は必要な完成前提から先行着手できる。ATOP29でExt/Torを使う際はCATB7-05の完成を確認し、Torが不足するならATOP29で必要な分解・Torの定義と計算を所有する。GCO1–4とETO1–3は独立する範囲を切り、まだ存在しない章からの逆参照を禁止。
- M3Tの早い講はATOP1–12の該当講で着手可。M3T11のπ2≅H2にはHTOP6を参照し、ATOP26の次数1と混同しない。PCPの解析部分はM3T全講を待たなくてよい。消滅の結論だけM3T11–12を必須とする。RFL6の準線形放物系は既存半線形EVOL6と同一視せず、局所存在定理の具体的仮定と証明責務を別記。
- GCOとBSDの早い実曲線・モデル講を並行実施可。BSD18/19はGCOの双対・局所条件とBSD12–17を必要とする。ETOはBSD階数0/1定理の必須全履修にしない。
- RHP1–23は既存planの着手順維持。RHP24–25ではGCO1–7を補強参照、RHP28ではETO5/9等を必要に応じ参照。ただしこれらを根拠に高ランク局所大域対応や未解決の研究補題を証明済み扱いしない。RHPの今の34講を止めず、既存の直接前提・条件付き研究講読の境界を保持。実際に依存する章が完成した時点でRHP planの直接参照を最小差分で追記。
- HCP9–10の周期写像はDEF1-12/13へリンク。HCP4の低次元証明はHCP9以降を必要としない。HCP12のモチーフ・Tate予想の一般理論は発展先で、全講義化は本planの外。

## 6. 証明契約・完了ゲート

| 対象 | 必ず本文またはcanonical dependencyで閉じる内容 | 引用・停止線 |
|---|---|---|
| ATOP | van Kampen、切除、Mayer–Vietoris、係数・積・双対・de Rham比較の主要論証 | 一般の高次ホモトピー理論、全スペクトル系列 |
| GCO/ETO | 制限・余制限、低次完全列、具体的pairing、Kummer、跡公式から点数、曲線のWeil予想の標準証明（Jacobianの正値性を含む） | 一般Tate/Poitou–Tate、基底変換・跡公式そのもの・一般Deligne純性の深い証明は明示引用。曲線の正値性に必要なJacobian／Rosatiの補題をETO11内で証明または引用条件を特定 |
| BSD | 全ての精密式因子の定義・具体算出、局所条件、rank 0/1の階数一致・Sha有限性への論理、二次捻りの非消滅入力の適用 | Modularity、Gross–Zagier一般式、Kolyvagin Euler系定理、非消滅定理、一般Tate algorithm・Néronモデル存在の全証明は引用。p部分の既知定理の仮定を個別に区別 |
| CYC/HCP | Chowの基本演算・滑らかな交叉積の構成、cycle classの型、指数列から(1,1)、Hard Lefschetzによるdim<=3 | Fultonの全一般性、混合Hodgeの一般存在、Hodge locus、整数反例の原論文全証明は引用。HCP12で未解決を明示 |
| RCG/RFL | 比較・単射半径評価の役割、幾何コンパクト性、DeTurck、曲率発展、最大値、pinching、Shi、Hamilton compactnessの核心 | 一般の準線形放物系は条件を確認した既存定理として引用可。引用と完全な論証の境界を明記 |
| PCP | W単調性、非崩壊、L長さ・reduced volume、kappa解・標準近傍、手術構成と非崩壊、幅の不等式・有限時間消滅・位相結論の依存鎖 | 標準近傍・手術付き存在・minimaxの核心を「既知」で省略しない。Morgan–Tian該当節を補助定理ごとに割付け、必要なら講数増加。幾何化の長時間解析は別。完了時に外部入力の一覧と再構成済み範囲を監査 |
| RHP | 現行RHP PLANの証明責務表を維持 | Lean認証済と人間可読証明の未再構成箇所を区別 |

各新講はA4/B3/C1以上、全問詳細解答、本文・chapter.yaml・knowledge.yaml・実在するstable anchor、読者粒度査読、独立数理査読、必要な公開索引・CIを満たす。講数の形式的最低演習数は172×8=1376題（A688/B516/C172、追加は必要に応じて）。定理引用は対象・仮定・結論・適用箇所・原典節と、どこを証明したかを記録する。数値実験（BSDの有理点・局所因子・L値、Hodge数、Ricciの定曲率モデル）は証明の代用にしない。

## 7. 状態管理・次作業

本作業は設計のみなので plans/ に置き、既存planを移動せず、未実装章・系列manifest・公開目次・global knowledge DAGを先行登録しない。初回実装時に系列manifestを作る。ATOP単独の着手では独立PLANのみをplans_progressへ移動し、本横断planと一般化Poincaré planの直接リンクを更新する。他の9系列の初回実装時に本横断planをplans_progressへ移動し、直接参照するmanifestと独立ATOP PLANへの相対リンクを同時更新。既存RHP/数論planは独立に維持し、重複章やID変更は作らない。新規10系列全講（ATOPは独立PLANで完成判定）と横断証明責務・索引・CI完了後だけdoneへ移動する。

優先順: ATOP1、RCG1、BSD1を独立先行 → GCO（CATB7の必要講完了後）→ CYC/HCP、M3T/RFL/PCP、BSD後半 → ETO共有発展を並行。RHPの研究講読は現在の34講の正本に従う。

監査残差: 既存全章の本文/knowledge.yamlと全依存辺の機械的閉包検査は未実施。対象新講着手時に直接前提の定義・定理・証明を再確認し、既存不足・重複を発見したら講数変更を記録する。本計画は教材の設計値を確定したもので、既存数学全体の再査読完了を宣言するものではない。
