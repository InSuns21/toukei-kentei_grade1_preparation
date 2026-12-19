# DREAM THEATER — FOUR FRONTIERS: RH・BSD・Hodge・Poincaré 横断履修ルート

2026-11-29 分冊。既存リンク互換のため旧ファイルパスを維持するが、これは設計上の依存ルートであり、実装PLAN・進捗の正本ではない。各系列の証明責務と状態管理は下表の独立PLANへ移管した。ATOP42を含む172講、既存RHP34を含む206講の設計枠は維持。

## 0. 射程と成功条件

- RH/Dirichlet GRH: 11/20 Alpöge–Claude形式証明の認証と自然言語再構成を区別。既存[RHP34講](../plans/DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md)・[数論横断ルート](../plans/DREAM_THEATER_IWASAWA_AUTOMORPHIC_RH_ROUTE_PLAN.md)を正本とし、研究進展で改版する。一般保型L関数のGRHまで証明されたとはしない。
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
| 圏論・site・導来 | CAT1–4、CATB1–5（完了）、CATB7-01〜05（2026-11-29確認: 全5講completed） | 新設しない。CATB7の完成を確認済み。必要な定義・定理のみ参照 |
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
| [BSD](../plan_done/DREAM_THEATER_BSD_CONJECTURE_PLAN.md) | [Silverman, Advanced Topics in the Arithmetic of Elliptic Curves](https://link.springer.com/book/10.1007/978-1-4612-0851-8)、[Wiles, CMI problem description](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)、[Gross–Zagier seminar](https://math.bu.edu/people/svh/GrossZagier.html) | Néron・局所高さ・Heegner点・Euler系を分離。Gross–Zagier/Kolyvaginの厳密な定理を引用し帰結を証明 |
| エタール | Milne, Lectures on Etale Cohomology / Abelian Varieties（上記公開ノート） | site、有限係数、l進、跡公式、曲線のWeil予想へ。Deligneの一般定理は引用境界 |
| Hodge | Claire Voisin, Hodge Theory and Complex Algebraic Geometry I, II（[大学講義シラバス](https://math.illinois.edu/resources/syllabus-math-514)、[Cambridge I目次](https://www.cambridge.org/core/books/abs/hodge-theory-and-complex-algebraic-geometry-i/contents/30F15472C7CC34C4C61E0CF7533F94FC)）、[Deligne, CMI](https://www.claymath.org/millennium/hodge-conjecture/) | Kähler/Hodgeの既存講を維持しcycle classと既知例へ |
| 交叉 | [Fulton, Intersection Theory](https://link.springer.com/book/10.1007/978-1-4612-1700-8) | Chow群・proper/flat/Gysin・対角交叉。全21章の翻案をしない |
| Ricci | [Topping, Lectures on the Ricci Flow](https://warwick.ac.uk/fac/sci/maths/people/staff/peter_topping/rfnotes/)、[Chow–Knopf](https://doi.org/10.1090/surv/110)、[Chow–Lu–Ni](https://doi.org/10.1090/gsm/077) | DeTurck、最大値原理、pinching、Shi、Hamilton compactnessを先に整備 |
| Poincaré | [Morgan–Tian, Ricci Flow and the Poincaré Conjecture](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/)、[Kleiner–Lott, Notes on Perelman’s Papers](https://math.berkeley.edu/~lott/ricciflow/perelman)、[Bamler graduate course](https://math.berkeley.edu/~rbamler/rfclass.html) | 非崩壊→kappa解→標準近傍→手術→消滅。消滅はColding–Minicozziの幅ルートを主軸、Morgan–Tian第4部は最小円板ルートの比較（訂正も照合） |
| RH | [Lean/Mathlib共同声明](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)、[Rubinstein作業稿・検証](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)、[MIT検証](https://math.mit.edu/~drew/grh/) | 既存RHPの版管理を継続。一般教科書は基礎、最新研究資料は証明責務の出典 |

今回は公開目次・講義案内・公式問題記述と関連資料の範囲を比較した。市販書全頁の精査や原論文全証明の再現を済ませたという意味ではない。各講の執筆時に該当節・版・定理番号と証明条件を固定し、原文や演習を転載しない。

## 3. 新規系列・講数（設計確定）

| 系列 | 内容 | 講数 | 直接の入口候補 |
|---|---|---:|---|
| ATOP | [位相幾何学 I–III（独立PLAN）](../plan_done/DREAM_THEATER_ALGEBRAIC_TOPOLOGY_PLAN.md) | 42 | TOP1–7、抽象代数、FIX1、MOD2、CATB7/GEO（必要箇所） |
| [GCO](../plan_done/DREAM_THEATER_GALOIS_COHOMOLOGY_DUALITY_PLAN.md) | 算術コホモロジーと双対性 | 8 | ANF9–21、IWA18、CATB7-01〜05 |
| [ETO](../plan_done/DREAM_THEATER_ETALE_COHOMOLOGY_PLAN.md) | エタールコホモロジー・有限体ゼータ（共有発展） | 12 | AG3、CATB5、CATB7、GCO1–4、ATOP16–22,28–37,41–42（比較の箇所） |
| [BSD](../plan_done/DREAM_THEATER_BSD_CONJECTURE_PLAN.md) | 楕円曲線の算術とBSD予想 | 20 | EC1–11、MF4–8、AFR必要箇所、ANF、IWA18、GCO |
| [CYC](../plan_done/DREAM_THEATER_INTERSECTION_THEORY_PLAN.md) | 交叉理論と代数的サイクル | 12 | AG2–3、CAG、ATOP28–37,41–42、GBG20–24 |
| [HCP](../plan_done/DREAM_THEATER_HODGE_CONJECTURE_PLAN.md) | Hodge予想と発展Hodge理論 | 12 | HOD1、CAG1-05〜10、CYC、ATOP、DEF1-12〜13（変動のみ） |
| [RCG](../plan_done/DREAM_THEATER_RIEMANNIAN_GEOMETRIC_COMPACTNESS_PLAN.md) | Riemann幾何・幾何解析のコンパクト性 | 8 | GEO12–19、GA1–7、VAR4–8、GPDE、NPCGは必要箇所のみ |
| [M3T](../plan_done/DREAM_THEATER_THREE_MANIFOLD_TOPOLOGY_PLAN.md) | 3次元多様体論 | 12 | ATOP、GEO1–9 |
| [RFL](../plan_done/DREAM_THEATER_HAMILTON_RICCI_FLOW_PLAN.md) | HamiltonのRicciフロー | 16 | RCG、GA、EVOL、GPDE、NPDE4–7 |
| [PCP](../plan_done/DREAM_THEATER_PERELMAN_POINCARE_PLAN.md) | PerelmanのRicciフローとPoincaré予想 | 30 | RFL、M3T、VAR、GA、RCG |
| | **新設合計** | **172** | 共有発展ETO12を含む |

### 計数の区分

- 新設必修本線160講（ATOP42 + GCO8 + BSD20 + CYC12 + HCP12 + RCG8 + M3T12 + RFL16 + PCP30）と共有発展ETO12講＝172講。
- 既存の未実装RHP34を含め206講。旧基準コミットではCATB7の既存planned 5を含め残作業211講だったが、2026-11-29のmanifestでは全5講completed。206講は当初設計枠であり現在の残講数ではない（ATOPも進捗済み）。CATB8の2講、RMT30、一般Langlands/モチーフ、全幾何化は別枠。
- 系列IDは現行manifest一覧と衝突なし。実際の章ID・パスは初回実装時に再チェック。講番号の一意性と件数はこの表、下の9系列のシラバス、独立ATOP PLANで一致させる。未実装系列のmanifestは初回実装時に登録する。講義ID指定時は対応する個別PLANを開く。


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

- ATOPは独立PLANのmanifestに従う。GCO1、RCG1、BSD1–7は必要な完成前提の本文・定理を照合した後に先行着手できる。ATOP29でExt/Torを使う際はCATB7-05の完成を確認し、Torが不足するならATOP29で必要な分解・Torの定義と計算を所有する。GCO1–4とETO1–3は独立する範囲を切り、まだ存在しない章からの逆参照を禁止。
- M3Tの早い講はATOP1–12の該当講で着手可。M3T11ではπ2≅H2に加え、2連結の場合のπ3≅H3が掃引族に必要。[一般化Poincaré PLAN](../plans/DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)の[HTOP6](../plan_done/DREAM_THEATER_HIGHER_HOMOTOPY_THEORY_PLAN.md)が高次Hurewiczの正本であり、実装・追跡監査は完了済み。M3T11ではその本文と適用条件を照合済み（ATOP26の次数1と混同しない）。代替で先行する必要が生じた場合は両PLANで証明責務を整理し、無断で重複実装しない。PCPの解析部分はM3T全講を待たなくてよい。消滅の結論だけM3T11–12を必須とする。RFL6の準線形放物系は既存半線形EVOL6と同一視せず、局所存在定理の具体的仮定と証明責務を別記。
- GCOとBSDの早い実曲線・モデル講を並行実施可。BSD18/19はGCOの双対・局所条件とBSD12–17を必要とする。ETOはBSD階数0/1定理の必須全履修にしない。
- RHP1–23は既存planの着手順維持。RHP24–25ではGCO1–7を補強参照、RHP28ではETO5/9等を必要に応じ参照。ただしこれらを根拠に高ランク局所大域対応や未解決の研究補題を証明済み扱いしない。RHPの今の34講を止めず、既存の直接前提・条件付き研究講読の境界を保持。実際に依存する章が完成した時点でRHP planの直接参照を最小差分で追記。
- HCP9–10の周期写像はDEF1-12/13へリンク。HCP4の低次元証明はHCP9以降を必要としない。HCP12のモチーフ・Tate予想の一般理論は発展先で、全講義化は本planの外。

## 横断接続の確認

各系列が実際に利用する結果の仮定・出典・安定アンカーを着手時に照合する。未実装の系列・章は先行登録しない。完了・次講・監査残件は個別PLANとmanifestで判定し、旧横断PLANの全172講一括完了条件は廃止する。既存RHPの設計は変更しない。
