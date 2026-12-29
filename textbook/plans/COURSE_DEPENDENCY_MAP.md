# DREAM THEATER 未着手科目PLAN：分冊結果と直接依存

更新: 2026-11-12  
状態: 設計上のルーティング一覧（本文の完成や公開を意味しない）

## 分割規則

- **異なる中心問い・独立の主要定理・異なる入口を持つ講義は別PLAN**。同じ題材に関わるだけで同じファイルにまとめない。
- **同じ学科目のI〜IV、連続する証明系列は1つのPLANに保持**。例：AG1〜AG3、CM1〜CM2、ML1〜ML2、GR1〜GR46、QFT I〜IV（仮章数可変）、BHI1〜36。
- 元の横断ファイルは過去の参照を壊さない**依存ルート**として残す。そこに個別章の所有権・実装ステータスを二重登録しない。
- この表の矢印は推奨する主線であり、章別の厳密な直接前提は各chapter.yamlで確定する。未実装系列を証明済み扱いしない。

## 講数・セメスターの扱い（2026-10-12）

**15項目の旧シラバスは候補の棚卸しであり、15講・15週は必須でも上限でもない。** I〜IVを同じPLANにまとめる判断は講数ではなく連続する定理・中心問いで行う。章の増減に合わせて仮ID・直接依存・他PLANの参照も変更し、完成判定は証明・例・演習・査読の充足による。計画段階の旧ID末尾の「15」「30」を完了目標としない。

## シミュレーション共通基盤（ソフトウェア依存）

[対話型数値シミュレーション共通基盤](../plans_progress/DREAM_THEATER_INTERACTIVE_SIMULATION_PLATFORM_PLAN.md)はCELEVとMLで利用を開始した**UI・Worker・実験記録の技術正本**で、Phase 1の実装はあるが実端末監査やPhase 2の検証は未完了。Newton時間積分・変分探索はCELEV、損失/学習/確率推論はML、流体CG数値カーネル・shaderはFCGがそれぞれ所有する。基盤のソフトウェア依存と学修上の数学的prerequisite/章statusを混同しない。

## 分冊した系列

| ルート | 個別科目PLAN（同一ディレクトリのファイル） | 直接依存の概形 |
|---|---|---|
| 代数的量子重力（全48講完了） | [AQG1〜48](../plan_done/DREAM_THEATER_ALGEBRAIC_QUANTUM_GRAVITY_I_II_PLAN.md) | GR/LORG/HPDE/GBG/GMECH/BHT18の必要章→AQG I（光的制約・境界・簡約）→AQG II（QMOA/AQFT/QFT/BHIの必要章と合流、量子化・貼り合わせ・研究査定）。MQFCは比較参照で全講必修ではない。固定v1の教材は完了、研究上の未確立条件は残る。 |
| 力学と対称性 | [SYM1〜8](../plan_done/DREAM_THEATER_SYMPLECTIC_GEOMETRY_I_PLAN.md)、[GMECH1〜8](../plan_done/DREAM_THEATER_GEOMETRIC_MECHANICS_I_PLAN.md) | AMECH6/7・GEO→SYM、LIE+SYM→GMECH、SYM/AMECH→INT→CELE |
| 剛体力学と連続体への橋 | [RBD1〜16](../plan_done/DREAM_THEATER_RIGID_BODY_DYNAMICS_PLAN.md)、[CTM1〜22](../plan_done/DREAM_THEATER_CONTINUUM_MECHANICS_COURSE_PLAN.md) | MECH4/7/8・AMECH1/2→RBD1〜16（GMECH6〜8は必要箇所だけ参照）、MECH/VC→CTM1〜22。RBD1/3/7の剛体運動・速度場・収支をCTM2/4へ接続。両者は互いに全講必修としない |
| **流体力学（新規設計）** | [FLUID1〜48](../plans_progress/DREAM_THEATER_FLUID_MECHANICS_COURSE_PLAN.md) | CTM5/7/9/10/15〜17の輸送・応力・熱・Newton流体/低ReからFLUID1〜48へ。FLUIDは理想流・渦・粘性・波・乱流・圧縮性・CFDの具体模型。NS1〜8AはNSEの解析、NPDE1〜2は一般保存則の正本。数値実験はPythonと必要に応じWebGL表示（講義同時制作） |
| **流体CG（新規設計）** | [FCG1〜20](../plans_progress/DREAM_THEATER_FLUID_COMPUTER_GRAPHICS_COURSE_PLAN.md) | FLUID4/10/27〜29/45〜48・CTMの直接必要部分 → FCG1〜20。流体の支配方程式の再証明ではなく、粒子/格子の時間更新、GPU表示、水面光学、体積煙・炎、相互作用、GISを一講ごとに実装・検証。共有Worker/UIは別の共通基盤PLANが所有 |
| 変分法・8の字・舞踏解（追加） | [VAR1〜12](../plan_done/DREAM_THEATER_VARIATIONAL_PROBLEMS_GEOMETRIC_PLAN.md)、[CELEV1〜8](../plan_done/DREAM_THEATER_N_BODY_VARIATIONAL_PERIODIC_ORBITS_SIMULATION_PLAN.md) | GPDE3〜5/AMECH→VAR9〜10（存在）・VAR11〜12（臨界点/指数）、CELE2〜3+VAR9〜10→CELEV1〜6→CELEV7〜8。シミュレーションはNewton積分+離散変分探索の2モード |
| 熱とスピングラス | [TH](../plan_done/DREAM_THEATER_THERMODYNAMICS_PLAN.md)、[SM](../plan_done/DREAM_THEATER_STATISTICAL_MECHANICS_PLAN.md)、[SG](../plan_done/DREAM_THEATER_SPIN_GLASS_PLAN.md) | RA/MECH→TH→SM→SG |
| Lorentz時空とQFT数学（既存4科目） | [LORG](../plan_done/DREAM_THEATER_LORENTZIAN_GEOMETRY_CAUSALITY_PLAN.md)、[HPDE](../plan_done/DREAM_THEATER_LORENTZIAN_HYPERBOLIC_PDE_PLAN.md)、[MICA](../plan_done/DREAM_THEATER_MICROLOCAL_HADAMARD_PLAN.md)、[AQFT](../plan_done/DREAM_THEATER_ALGEBRAIC_QFT_MODULAR_PLAN.md) | GEO/SREL→LORG→HPDE→MICA。HPDE+OA/VN/QINF→AQFT |
| 表現論・ゲージ幾何（追加数学PLAN） | [LREP・全28講完了](../plan_done/DREAM_THEATER_LIE_REPRESENTATIONS_SPINORS_PLAN.md)、[GBG・全30講完了](../plan_done/DREAM_THEATER_PRINCIPAL_BUNDLES_GAUGE_GEOMETRY_PLAN.md) | LIE/LA/SREL/QM→LREP→QFT I・IIIの表現論、GEO/LIE→GBG→QFT II・IIIの大域的ゲージ幾何。QFT I/II全講の一律必修ではない |
| 数学的QFT構成（任意発展・全48講完了） | [MQFC1–48](../plan_done/DREAM_THEATER_MATHEMATICAL_QFT_CONSTRUCTION_I_II_PLAN.md) | FOU/GPDE/測度/QFTの必要部分→MQFC1–18（公理・Euclid構成・低次元相互作用）→GBG/LIE等とMQFC19–30（格子・物理ギャップ・Clay問題）。MQFCの前半とMICA/HPDE/QFTの必要部分→MQFC31–48（局所摂動くりこみ）。EOMYM系とは標準理論と研究査定を分担。EOM・QCURV・HOLOの全講必修にはしない |
| ブラックホール・情報 | [INFO](../plan_done/DREAM_THEATER_INFORMATION_THEORY_I_PLAN.md)、[ITD](../plan_done/DREAM_THEATER_INFORMATION_THERMODYNAMICS_I_PLAN.md)、[QINF I〜III](../plan_done/DREAM_THEATER_QUANTUM_INFORMATION_I_PLAN.md)、[SREL](../plan_done/DREAM_THEATER_SPECIAL_RELATIVITY_I_PLAN.md)、[GR I/II](../plan_done/DREAM_THEATER_GENERAL_RELATIVITY_I_II_PLAN.md)、[QFT I〜IV](../plan_done/DREAM_THEATER_QUANTUM_FIELD_THEORY_I_IV_PLAN.md)、[QCURV](../plan_done/DREAM_THEATER_QFT_CURVED_SPACETIME_I_PLAN.md)、[BHT](../plan_done/DREAM_THEATER_BLACK_HOLE_THERMODYNAMICS_I_PLAN.md)、[HOLO](../plan_done/DREAM_THEATER_HOLOGRAPHY_I_PLAN.md)、[BHI I/II](DREAM_THEATER_BLACK_HOLE_INFORMATION_I_II_PLAN.md) | TH+SM+INFO→ITD；SREL→GR/QFT I；QFT I→II→III（標準模型）／IIの必要部分→IV（CFT）；GR+QFT I+HPDE→QCURV→BHT→BHI；GR+QFT IV+QINF II/IIIの必要部分+BHT→HOLO（QINF I〜IIIは一系列内3部） |
| 整数論・modularity | [NT1〜10](../plan_done/DREAM_THEATER_ELEMENTARY_NUMBER_THEORY_PLAN.md)、[NDA](../plan_done/DREAM_THEATER_DIOPHANTINE_APPROXIMATION_PLAN.md)、[ANT](../plan_done/DREAM_THEATER_ANALYTIC_NUMBER_THEORY_PLAN.md)、[EC](../plan_done/DREAM_THEATER_ELLIPTIC_CURVES_PLAN.md)、[MF](../plan_done/DREAM_THEATER_MODULAR_FORMS_PLAN.md) | RNG→NT→NDA/ANT/EC、CA8/9/12+NT→MF、EC+MF→modularity |
| **岩澤理論・保型表現・RH/Dirichlet GRH形式証明の数学的再構成（現行122講）** | [横断ルート](DREAM_THEATER_IWASAWA_AUTOMORPHIC_RH_ROUTE_PLAN.md)、[ANF1〜22](../plan_done/DREAM_THEATER_ALGEBRAIC_NUMBER_THEORY_CLASS_FIELD_THEORY_PLAN.md)、[IWA1〜20](../plan_done/DREAM_THEATER_IWASAWA_THEORY_PLAN.md)、[AFR1〜24](../plan_done/DREAM_THEATER_AUTOMORPHIC_FORMS_REPRESENTATIONS_PLAN.md)、[RHP1〜56](../plans_progress/DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md) | RNG/FLD/NT→ANF→IWA、MF/ANT→AFR1〜7、ANF→AFR8〜22、ANT/AFR/IWA→RHP（解析的還元・CM・theta・Hecke損失・Bessel周期・Arakelov傾き・Galoisコホモロジー・K理論・Lean形式検証）。11/21以降に形式的証明が独立認証済み。RHP講数は数学的証明の自然言語化に合わせて改訂可 |
| 機械学習横断 | [ML I/II](../plan_done/DREAM_THEATER_MACHINE_LEARNING_I_II_PLAN.md)、[SLT I/II](../plan_done/DREAM_THEATER_STATISTICAL_LEARNING_THEORY_I_II_PLAN.md)、[MFL I/II](../plan_done/DREAM_THEATER_MANIFOLD_LEARNING_I_II_PLAN.md)、[PML I/II](DREAM_THEATER_PHYSICS_INFORMED_MACHINE_LEARNING_I_II_PLAN.md) | ML→SLT、HDP→SLT、SGT/GEO→MFL、ML+TH/SM→PML |
| カラビ予想・ミラー | [AG I〜III](../plan_done/DREAM_THEATER_ALGEBRAIC_GEOMETRY_I_III_PLAN.md)、[CM I/II](../plan_done/DREAM_THEATER_COMPLEX_MANIFOLDS_I_II_PLAN.md)、[KAH](../plan_done/DREAM_THEATER_KAHLER_GEOMETRY_PLAN.md)、[HOD](../plan_done/DREAM_THEATER_KAHLER_HODGE_THEORY_PLAN.md)、[CAG](../plan_done/DREAM_THEATER_COMPLEX_ALGEBRAIC_GEOMETRY_PLAN.md)、[CYG](../plan_done/DREAM_THEATER_CALABI_YAU_GEOMETRY_PLAN.md)、[YAU](../plan_done/DREAM_THEATER_YAU_CALABI_CONJECTURE_PLAN.md)、[DEF](../plan_done/DREAM_THEATER_COMPLEX_DEFORMATION_MODULI_PLAN.md)、[MIR I/II](../plan_done/DREAM_THEATER_MIRROR_SYMMETRY_I_II_PLAN.md)、[GW](../plan_done/DREAM_THEATER_GROMOV_WITTEN_GEOMETRY_PLAN.md)、[HM](../plans_progress/DREAM_THEATER_HOMOLOGICAL_MIRROR_SYMMETRY_PLAN.md)、[SYZ](../plans_progress/DREAM_THEATER_SYZ_SPECIAL_LAGRANGIAN_PLAN.md) | AG1→AG3、CM1→CM2→KAH→HOD、AG3+CM2+KAH→CAG→CYG→YAU/DEF、DEF→MIR1、SYM+AG3→GW、GW+MIR1→MIR2、MIR2＋[CATB7〜8＋FLOER（HM前提・接続監査完了）](../plan_done/DREAM_THEATER_HMS_FOUNDATIONS_PLAN.md)→HM |
| 円積問題 | [古典作図SQC1〜7](../plan_done/DREAM_THEATER_CLASSICAL_CONSTRUCTIBILITY_SQUARING_PLAN.md)、[Tarski等分解SQC8〜12](../plan_done/DREAM_THEATER_TARSKI_EQUIDECOMPOSITION_PLAN.md) | FLD5+TRN11→SQC7。SET/MT→SQC8〜12（TRNは不要） |
| オリガミクス・計算折り紙 | [ORI1〜30](../plan_done/DREAM_THEATER_ORIGAMICS_MATHEMATICAL_ORIGAMI_PLAN.md) | 平面幾何→ORI1〜10、SQC/FLDの作図論→ORI11、局所・大域平坦折り→ORI13〜19、計算設計→ORI20〜24、GEO/LAの必要部分→ORI25〜29。動くSVG解説動画は別途制作（ORI1本文は完成） |
| 地下帝国の応用 | [U2・全28講](../plans_progress/DREAM_THEATER_APPLIED_PROBABILISTIC_ROBOTICS_PLAN.md)、[U3](../plans_progress/DREAM_THEATER_APPLIED_MATHEMATICAL_FINANCE_PLAN.md)、[U4](../plans_progress/DREAM_THEATER_APPLIED_ARBITRAGE_PLAN.md)、[U6・全22講](DREAM_THEATER_APPLIED_QUANTUM_STATE_ESTIMATION_PLAN.md) | 確率/状態空間→U2、STO/HJB→U3、OPT/TSA→U4、QM/推定→U6（互いに必修でない） |

## QFT科目増補（2026-10-13）

旧QFT I（自由場・摂動）／II（CFT）の2科目では、LSZ・QEDの計算・ループ・くりこみ群・非可換ゲージ・標準模型が後続PLANに無いまま欠けるため、**I〜IVの4科目相当**とした。III＝標準模型、IV＝旧IIのCFTで、IIIはHOLO／QCURVの必修ではない。旧QFT1〜30は未実装仮IDであり、正式章数は内容で決定する。数学面の追加監査ではLIEの一般表現論／主束を停止線の外とすることを確認し、[LREP・全28講完了](../plan_done/DREAM_THEATER_LIE_REPRESENTATIONS_SPINORS_PLAN.md)と[GBG・全30講完了](../plan_done/DREAM_THEATER_PRINCIPAL_BUNDLES_GAUGE_GEOMETRY_PLAN.md)を新規独立PLANとした。Wightman／OSと対角延長くりこみは[MQFC](../plan_done/DREAM_THEATER_MATHEMATICAL_QFT_CONSTRUCTION_I_II_PLAN.md)の任意発展ルートが所有し、MICA・AQFTとは責務を分ける。

## 仮章ID衝突の解消

- 複素多様体論のCM1〜CM2を維持する。連続体力学PLAN内の旧仮ID CM1〜CM8は**CTM1〜CTM8**に改名する。公開済み章の改名ではない。
- 章IDは計画段階の仮名であり、着手前に実在章・概念DAG・routingとの衝突を再監査する。

## 分割しなかったもの

- 単一の問いで構成される科目（GMT・HA・INV・IG・高次元確率・RMT・OTR・変分問題・可積分系・三体問題等）はそれぞれ現行PLANを維持。
- AG I〜III、複素多様体 I/II、MIR I/IIなどの連続科目は分冊しない。
- EOMは定理の正本を所有する単一数学科目ではなく、各研究論点を別系列の正本へ結び付ける**編集的横断PLAN**なので科目別シラバスに見せかけて分割しない。地下帝国と各横断ルートは、個別科目の進捗と分けて保守する。

各個別科目の全講の正式分担と依存は各リンク先を参照。完了済み過去のPLANは履歴として保存し、書き換えない。


## VP/VNP横断履修ルート（2026-11-24：99講設計確定）

| 科目・講数 | 依存と正本 |
| --- | --- |
| [GCT 16講](../plans_progress/DREAM_THEATER_GRAPH_COUNTING_COMPLEXITY_PLAN.md) | COMB1–18、CPLX1–11・18–21、CMP1–8、SGT1–3（必要箇所のみ） |
| [ACOMP 24講](../plans_progress/DREAM_THEATER_ALGEBRAIC_COMPLEXITY_I_II_PLAN.md) | CPLX1–11・18–21、COMB1–3、AG1-01〜04、GCT1–13（後半のみ）、既存環・体・線形代数 |
| [TSP 16講](../plan_done/DREAM_THEATER_TENSOR_ASYMPTOTIC_SPECTRUM_PLAN.md) | 既存LA、AG1-01〜09・AG2-01〜03、COMB、ACOMP1–4（TSP後半はACOMP21–22） |
| [NPCG 12講](../plan_done/DREAM_THEATER_NONPOSITIVE_CURVATURE_METRIC_GEOMETRY_PLAN.md) | 既存MT・TOP・LA（内積）、GEOの曲率の入口、GCT14、SGT1–3（後半のみ） |
| [FML 7講](../plan_done/DREAM_THEATER_FORMAL_MATHEMATICS_LEAN_PLAN.md) | [LVT第I・II部（14講）](../plans_progress/DREAM_THEATER_LEAN4_SOFTWARE_TESTING_FORMAL_VERIFICATION_PLAN.md) → FML。LA・基礎代数・MT/TOP・ACOMPの対応箇所を参照。LVT第III〜VI部は必修でない。 |
| [VNP 24講](../plan_done/DREAM_THEATER_VP_VNP_PROOF_STUDY_PLAN.md) | GCT1–16、ACOMP1–24、TSP1–16、NPCG1–12、FML1–7の対応箇所（下表の順で選択履修） |

[横断ルート](DREAM_THEATER_VP_VNP_ROUTE_PLAN.md) → [EOMのVP/VNP横断3講](DREAM_THEATER_END_OF_MATHEMATICS_PLAN.md)（EOM全46講・14 family）。既存CPLX/COMB/AG/SGT/LVT等の正本を重複させない。GCTは着手済み、各系列の進捗はmanifestを参照する。研究claimの数学的独立検証済みとはしない。

## 有限Fourier変換の計算量（2026-11-28：36講設計確定）

| 科目 | 直接前提と担当範囲 |
|---|---|
| [FFT1–36](../plans_progress/DREAM_THEATER_FINITE_FOURIER_TRANSFORM_COMPLEXITY_PLAN.md)（進行中） | 基礎線形代数・群環体、ACOMP1–5/21–22、TSP対応章 → FFT1–6。MMX8–10・TSP → FFT7–13（頑健下界）。HDP1 → FFT14–19（予測・厳密修復）→ FFT20–23（固定素数radix）→ FFT24–27（同期）→ FFT28–32（多項式乗算）→ FFT33–34（全長・上下界合成）。FFT23/34・FML5–7 → FFT35–36（実験・証拠監査）。MMX/VNP全講は必修にしない。 |

EOM107・EOM0とは証拠評価で接続するが、数学的証明の正本はFFT。整数乗算 on tapes の別論文や一般GPU性能の主張を本系列の定理と同一視しない。


## FOUR FRONTIERS・一般化Poincaréの分冊（2026-11-29）

旧2ファイルはリンク互換の横断ルートとして保持し、進捗・各講の証明責務を個別PLANへ集約する。

| 横断ルート | 独立PLAN | 主要依存 |
|---|---|---|
| [FOUR FRONTIERS](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)（172講） | [ATOP42](../plan_done/DREAM_THEATER_ALGEBRAIC_TOPOLOGY_PLAN.md)、[GCO8](../plans_progress/DREAM_THEATER_GALOIS_COHOMOLOGY_DUALITY_PLAN.md)、[ETO12](../plans_progress/DREAM_THEATER_ETALE_COHOMOLOGY_PLAN.md)、[BSD20](DREAM_THEATER_BSD_CONJECTURE_PLAN.md)、[CYC12](../plans_progress/DREAM_THEATER_INTERSECTION_THEORY_PLAN.md)、[HCP12](../plan_done/DREAM_THEATER_HODGE_CONJECTURE_PLAN.md)、[RCG8](../plan_done/DREAM_THEATER_RIEMANNIAN_GEOMETRIC_COMPACTNESS_PLAN.md)、[M3T12](../plan_done/DREAM_THEATER_THREE_MANIFOLD_TOPOLOGY_PLAN.md)、[RFL16](DREAM_THEATER_HAMILTON_RICCI_FLOW_PLAN.md)、[PCP30](../plans_progress/DREAM_THEATER_PERELMAN_POINCARE_PLAN.md) | ATOP→CYC→HCP、GCO→BSD、GCO→ETO、RCG→RFL→PCP、ATOP→M3T→PCP。RHP34は別PLAN。 |
| [一般化Poincaré](DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)（基礎96講＋研究34講案） | [HTOP14](../plan_done/DREAM_THEATER_HIGHER_HOMOTOPY_THEORY_PLAN.md)、[MORS14](../plan_done/DREAM_THEATER_DIFFERENTIAL_TOPOLOGY_MORSE_PLAN.md)、[CBO12](../plan_done/DREAM_THEATER_COBORDISM_THEORY_PLAN.md)、[SURG16](DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md)、[TOP4D20](../plan_done/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md)、[DIFF4D20](../plans_progress/DREAM_THEATER_FOUR_MANIFOLD_GAUGE_THEORY_PLAN.md)、[E4S](DREAM_THEATER_EXOTIC_FOUR_SPHERE_PROOF_STUDY_PLAN.md) 34講案 | ATOP→HTOP、GEO→MORS、HTOP/MORS→CBO→SURG、MORS/M3T→TOP4D→DIFF4D。HTOP6→M3T11。SURG16・TOP4D19・DIFF4D必要章・FML5–7→E4S（発展）。 |

講数は新設設計枠268講（ATOPを一度だけ計上）、既存RHP34込み302講。現在の残講数とは区別する。各系列の実装・監査・完了状態は独立。

## 現代数理暗号理論（2026-12-09：106講設計確定）

[横断履修ルート](DREAM_THEATER_MODERN_MATHEMATICAL_CRYPTOGRAPHY_ROUTE_PLAN.md)。既存CPLX/INFO/NT/EC/抽象代数/QINF/FFTを再利用する。全系列未着手。

| MCR | [現代暗号理論 I・II・III](../plan_done/DREAM_THEATER_MODERN_CRYPTOGRAPHY_I_III_PLAN.md) | 40 | MCR1–MCR40 |
| PQC | [耐量子計算機暗号](../plan_done/DREAM_THEATER_POST_QUANTUM_CRYPTOGRAPHY_PLAN.md) | 20 | PQC1–PQC20 |
| ZKP | [ゼロ知識証明・証明システム](DREAM_THEATER_ZERO_KNOWLEDGE_PROOF_SYSTEMS_PLAN.md) | 16 | ZKP1–ZKP16 |
| MPC | [秘密計算・完全準同型暗号](DREAM_THEATER_SECURE_COMPUTATION_HOMOMORPHIC_ENCRYPTION_PLAN.md) | 20 | MPC1–MPC20 |
| QCR | [量子暗号理論](../plan_done/DREAM_THEATER_QUANTUM_CRYPTOGRAPHY_PLAN.md) | 10 | QCR1–QCR10 |

MCR→PQC・ZKP・MPC・QCR。PQC9–13→MPC14–18、ZKP3–5→MPC10–12。QINF→QCR、EC→MCR/PQC。詳細な選択的前提は各PLANを参照。

## 算術テンソル幾何・超越数論（2026-12-15：176講設計確定）

| 系列 | 個別PLAN | 直接依存の概形 |
|---|---|---|
| ATG 76講 | [ATG1–76](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_GEOMETRY_PLAN.md) | TSP4–6/9–16、MMX8–10、VNP2–7、FFT7–13、ANF2/5/9–12/19、TRN1–2等 → ATG1–32（二誤差・算術移送）→ ATG33–76（アデール比較・Hodge測定）。標準Hodge・複素幾何・解析の必要章を後半で使用 |
| SCH 100講 | [SCH1–100](DREAM_THEATER_SCHANUEL_PERIODS_TRANSCENDENCE_PLAN.md) | TRN・NDA・AG・CATB・ETO等 → SCH1–20（古典・周期基盤）。ATG33–76＋SCH11–20 → SCH21–40（周期軌道）→ SCH41–48（複素Schanuel）、49–56（MZV）、57–64（Mumford–Tate）。ANF/IWA＋ATG1–32＋必要な周期基盤 → SCH65–80（弱p進・regulator）。ATG33–76＋周期・弱p進の必要結果 → SCH81–100（完全p進・総合監査） |

既存TRN14講は新規数に含まない。新理論の形式検証と自然言語の全証明の独立査読を区別し、章別の直接依存は着手時に確定する。2系列は未着手であり、公開目次や進行中manifestに先行登録しない。

## abc予想・Diophantine幾何（2026-12-15：144講設計確定）

| 系列 | 個別PLAN | 直接依存の概形 |
|---|---|---|
| DIOG 全28講完了 | [DIOG1–28](../plan_done/DREAM_THEATER_DIOPHANTINE_GEOMETRY_HEIGHTS_PLAN.md) | NT/NDA/ANF/AG/EC/BSD/CYC/CAの必要結果→高さ・有限性→Vojta辞書・Witt jet。ATG5の基本算術を共有し、研究定理には依存しない |
| ABC 36講 | [ABC1–36](../plans_progress/DREAM_THEATER_ABC_CONJECTURE_PROOF_STUDY_PLAN.md) | NT・EC9・BSD4–6・DIOG必要章→ABC1–8。DIOG23–28＋ATG1–40の必要結果→ABC9–24（有限障害）→ABC25–28（直接abc・marked curves）。VJTの必要定理＋ABC1–28→ABC29–32（有効版・高次元）、33–36（比較・監査） |
| VJT 44講 | [VJT1–44](DREAM_THEATER_VOJTA_BOMBIERI_LANG_PLAN.md) | DIOG17–28、AG/CYC/ANF、ATG7–16/27–40、ABC9–24の必要結果→VJT（切断高さ・一般型・有限性・有効化）。ABC29以降を前提にしない |
| ZP 36講 | [ZP1–36](DREAM_THEATER_ZILBER_PINK_MIXED_SHIMURA_PLAN.md) | AG/MF/AFR/ETO/CATB・DIOG必要章→ZP1–12。ATG33–76＋SCH13–17/21–40の必要結果→ZP13–36（有限精度周期比較・optimum列挙）。ABC/VJTの結論は必修でない |

DIOGは初回実装に着手済み。ABC・VJT・ZPはそれぞれの計画状態に従う。DIOGとABCの初等部分・ZPの標準幾何は並行履修可。実装時に章単位の最小前提を確定し循環を検査。公開目次には実装済み章のみを載せる。


## ERH・Artin正則性と共通テンソル理論（2026-12-19）

| 系列 | 正本 | 主な依存と分岐 |
|---|---|---|
| RHP 56講 | [RHP](../plans_progress/DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md) | RHP1–52完了、53–56は周期写像・指数・全区間傾き・一シフト経路。ERH/AHLを前提にしない |
| ERH 60講 | [ERH](DREAM_THEATER_EXTENDED_RIEMANN_HYPOTHESIS_OPENAI_PLAN.md) | ANF/ANT・有限群表現→ERH1–13、ATG1–4/7–29/31/33–40の必要結果→ERH14–60。RHPの必要結果を選択参照 |
| ATX 48講 | [ATX](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_SPECTRAL_HEIGHT_EXTENSION_PLAN.md) | ATG1–40・DIOG23–28等→ATX1–28→ATX29–48。ATG41–76/SCHと並行可、応用系列に依存しない |
| AHL 24講 | [AHL](DREAM_THEATER_ARTIN_HOLOMORPHY_FROBENIUS_CORRELATIONS_PLAN.md) | ANF/ANT・有限群表現→AHL1–3、ATX37/40–45の必要結果→AHL4–8→AHL9–16。別形式版と応用は17–24、ERH/RHP比較は必要章のみ |

旧ATG76講は維持。ERH16–17は任意数体への拡張と剰余体への降下、ATXは後発の同時比較・濾過jet一般理論、AHLはFrobenius相関に固有の応用を担当する。ERH60のfamily 384とAHLのArtin正則性を混同しない。新規3系列は計132講。章単位の実装状態は各manifestで別管理し、既存講数に二重計上しない。

## 総合的算術コホモロジー・強BSD（2026-12-29：192講設計確定）

| 系列 | PLAN | 前提と接続 |
|---|---|---|
| SAC 120講 | [SAC1–120](../plans_progress/DREAM_THEATER_SYNTHETIC_ARITHMETIC_COHOMOLOGY_PLAN.md) | AG/CYC/CATB/GCO/ETO/ANF/ANT・ATG/ATX/ERH等の必要結果＋SBSD12–17の算術交点入力→SAC1–16（基盤・正補間）→17–42（構成・RR）→43–70（Galois/Selmer、SBSDのSha有限性を必要箇所で使用）→71–100（相対体積）→101–120（L関数、絶対係数）。 |
| SBSD 72講 | [SBSD1–72](DREAM_THEATER_STRONG_BSD_PROOF_STUDY_PLAN.md) | BSD/EC/AG/ANF/GCO/ETO/IWA/AFR/DIOG・ATG/ATX/ERHの必要結果→SBSD1–32（family386入力）→SAC1–100を利用するSBSD33–48（Q上強BSD）→SAC101–120を利用するSBSD49–58（一般BSD）→59–70（Artin捻り）→71–72（監査）。 |

SAC I–IIIはSBSD33以降の強BSDを前提としない。SAC IVが楕円曲線版を必要とする場合もSBSD33–48のみ参照し、一般版SBSD49以降への逆依存は禁止。実装時に原典の直接定理・章単位依存を固定する。全系列を一律必修としない。既存BSD20講は変更しない。SACは初回実装で公開目次・manifestを更新済み。SBSDは初回実装時に更新する。
