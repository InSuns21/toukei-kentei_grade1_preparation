# 未着手の DREAM THEATER 計画

このディレクトリには、設計は済んでいるが計画固有の実装・検証・監査へまだ着手していない DREAM THEATER 系計画書を置く。

## 運用

- 新規 PLAN は、設計だけを追加するならここに置く。同じ作業単位で PLAN 固有の実装まで開始する場合は、最初から `textbook/plans_progress/` に置いてよい。
- 既存章・既存理論がすでに存在することや、それらへ PLAN が言及することだけでは着手扱いにしない。
- PLAN 固有の成果物・検証・監査のいずれかを実際に開始したら、同じ PLAN を `textbook/plans_progress/` へ移す。
- 状態遷移はコピーではなく移動で行い、同じ PLAN を3ディレクトリへ重複配置しない。
- このディレクトリの並び順・ファイル名・更新日時から、次に進める PLAN の優先順位を推測しない。DREAM THEATER の継続作業では `textbook/dream-theater-work.yaml` と series manifest を先に確認する。
- 詳細な状態判定・参照更新・再開規則は `textbook/AGENTS.md` の「PLAN のライフサイクル運用」を正本とする。

## 科目の講数について

**15週・15回は固定ノルマではない。** 各PLANの15項目・週割りは既存の内容候補であり、実際の講数・章IDは証明の長さ、定義の直接例、演習の必要量、独習時の自然な節目に合わせて増減する。1セメスターという表記も科目としてのまとまりを示すだけで、15回へ数合わせしない。既存の完成済み講義を15回に再編しない。詳細な規約は `textbook/AGENTS.md` を参照。

## 横断 PLAN の canonical ownership

複数分野にまたがる理論は、応用 PLAN ごとに重複して育てず、次の正本へ集約する。

| 理論・領域 | canonical PLAN / 資産 |
|---|---|
| 対話型数値シミュレーションのUI・Workerプロトコル・実験記録（CELEV/ML共通） | [DREAM_THEATER_INTERACTIVE_SIMULATION_PLATFORM_PLAN.md](../plans_progress/DREAM_THEATER_INTERACTIVE_SIMULATION_PLATFORM_PLAN.md)（Phase 1 Worker/UI実装・ブラウザ実機検証待ち。数値アルゴリズムはCELEV/ML側の正本） |
| セル・オートマトン（局所更新・離散力学・可逆性・Garden of Eden・普遍計算） | `DREAM_THEATER_CELLULAR_AUTOMATA_SEMESTER_PLAN.md`（独立15週・15章、CELL1〜CELL15・横断監査まで完了。計画は `textbook/plan_done/` に移動済み） |
| 力学系（連続区間の反復・固定点・記号力学・カオス） | `DREAM_THEATER_DYNAMICAL_SYSTEMS_COURSE_PLAN.md`（DYN1–DYN15、`textbook/plans_progress/`でDYN1から実装。CELL3/7とODE4/8–11を重複執筆しない） |
| Hamilton--Jacobi / HJB / 粘性解 / 微分ゲーム / HJI / 確率制御 | `DREAM_THEATER_OPTIMAL_CONTROL_DIFFERENTIAL_GAMES_PLAN.md` |
| 保存則・entropy solution・単調作用素・非線形拡散・blow-up・漸近 | `DREAM_THEATER_NONLINEAR_PDE_PLAN.md` |
| 強連続半群・mild 解の基本導入 | 完了済み `GPDE10` |
| 閉作用素・半群生成論・Hille--Yosida・抽象発展方程式・半線形発展方程式 | `DREAM_THEATER_EVOLUTION_EQUATIONS_SEMIGROUP_PLAN.md` |
| 現代調和解析・最大作用素・補間・特異積分・Littlewood--Paley・restriction | `DREAM_THEATER_HARMONIC_ANALYSIS_PLAN.md` |
| Riesz potential / Riesz transform / Calderón--Zygmund | `DREAM_THEATER_HARMONIC_ANALYSIS_PLAN.md` |
| 幾何解析・Laplace--Beltrami・manifold Sobolev・harmonic map | `DREAM_THEATER_GEOMETRIC_ANALYSIS_PLAN.md` |
| 逆問題・ill-posedness・正則化・tomography・Bayes/PDE 逆問題 | `DREAM_THEATER_INVERSE_PROBLEMS_PLAN.md` |
| 情報幾何・Fisher--Rao 計量・双対接続・双対平坦性・情報射影 | [DREAM_THEATER_INFORMATION_GEOMETRY_PLAN.md](../plan_done/DREAM_THEATER_INFORMATION_GEOMETRY_PLAN.md)（IG1--IG14と横断監査を完了） |
| 機械学習・統計的学習理論・多様体学習・物理学の4つの連続I/II科目への履修ルート | `DREAM_THEATER_MACHINE_LEARNING_STATISTICAL_LEARNING_MANIFOLD_PHYSICS_ROUTE_PLAN.md`（未実装科目は本編に公開しない） |
| 高次元確率・集中不等式・非漸近ランダム行列評価 | `DREAM_THEATER_HIGH_DIMENSIONAL_PROBABILITY_PLAN.md`（HDP：独立科目・講数可変、SLTの数理基盤） |
| スペクトルグラフ理論・Cheeger不等式・random walk・graph Laplacian | `DREAM_THEATER_SPECTRAL_GRAPH_THEORY_PLAN.md`（SGT：独立科目・講数可変、MFLの数理基盤） |
| ランダム行列・Wigner半円則・Marčenko–Pastur法則 | `DREAM_THEATER_RANDOM_MATRIX_THEORY_PLAN.md`（RMT：独立科目・全30講設計、発展分岐） |
| 最適輸送・Wasserstein幾何・測度上の勾配流 | [完了済みOTR全26講PLAN](../plan_done/DREAM_THEATER_OPTIMAL_TRANSPORT_WASSERSTEIN_PLAN.md)（独立発展科目） |
| SDE / Markov generator / Feynman--Kac | 完了済み Encore IV（`STO9` / `STO11`） |
| 多様体上の確率解析 | `DREAM_THEATER_STOCHASTIC_ANALYSIS_II_GEOMETRIC_PLAN.md` |
| 流体力学（静水・渦・層流・境界層・波・乱流・圧縮性・CFD） | [進行中のFLUID全48講PLAN](../plans_progress/DREAM_THEATER_FLUID_MECHANICS_COURSE_PLAN.md)（完成状況は[FLUID系列manifest](../dream-theater-series/FLUID.yaml)を参照。物理方程式と保存則がFCGの正本） |
| 流体コンピュータグラフィックス（CG・GPU表示・水/煙/火） | [DREAM_THEATER_FLUID_COMPUTER_GRAPHICS_COURSE_PLAN.md](../plans_progress/DREAM_THEATER_FLUID_COMPUTER_GRAPHICS_COURSE_PLAN.md)（FCG1着手済み・FCG2〜20未実装。WGLと共通の編集可能なJS/GLSLブラウザラボ、流体数値/描画テストを毎講本文と同じPRで完成。FLUIDからの選択的発展コース） |
| WebGL2・OpenGL系リアルタイムCG／GPUプログラミング | [DREAM_THEATER_WEBGL_OPENGL_GRAPHICS_PROGRAMMING_PLAN.md](../plans_progress/DREAM_THEATER_WEBGL_OPENGL_GRAPHICS_PROGRAMMING_PLAN.md)（WGL1〜20・全20講確定、進行中。座標・shader・陰影・FBO・GPGPUと共通の編集実行ラボを担当。FCGと共有） |
| Navier--Stokes millennium problem への専門ルート | `DREAM_THEATER_NAVIER_STOKES_MILLENNIUM_PLAN.md` |
| 整数論・Diophantine近似・解析的整数論・楕円曲線・モジュラー形式の5科目間の履修ルート | [完了済みの整数論横断ルート](../plan_done/DREAM_THEATER_NUMBER_THEORY_MODULARITY_ROUTE_PLAN.md)（楕円関数は既存 `CA8` / `CA9` を再利用） |
| 代数的整数論・岩澤理論・保型形式と、認証済みRH／Dirichlet GRH形式証明の数学的再構成（現行計122講） | [横断ルート](DREAM_THEATER_IWASAWA_AUTOMORPHIC_RH_ROUTE_PLAN.md)、[ANF22講（完了）](../plan_done/DREAM_THEATER_ALGEBRAIC_NUMBER_THEORY_CLASS_FIELD_THEORY_PLAN.md)、[IWA20講（完了）](../plan_done/DREAM_THEATER_IWASAWA_THEORY_PLAN.md)、[AFR24講（完了）](../plan_done/DREAM_THEATER_AUTOMORPHIC_FORMS_REPRESENTATIONS_PLAN.md)、[RHP56講（52講実装済・4講planned）](../plans_progress/DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md)。Lean/Mathlibおよび独立kernelの11/21〜22認証を前提に、Adriazola 11/24版の§18.7の責務と12/11までの新文献・Lean対応をRHPで分けて検証する。講数は証明論証単位に応じ増減可能。 |
| 円積問題の2科目（古典作図SQC1〜7・Tarski等分解SQC8〜12）の履修ルート | [完了済みの円積問題横断ルート](../plan_done/DREAM_THEATER_CIRCLE_SQUARING_COURSE_PLAN.md)（SQC1–SQC12、独立科目。指数値の超越性の完全証明はTRN） |
| オリガミクス・計算折り紙（ORI1〜30） | [進行中のORI計画](../plans_progress/DREAM_THEATER_ORIGAMICS_MATHEMATICAL_ORIGAMI_PLAN.md)（ORI1完成、ORI2以降とSVG動画は未完了。定規・コンパスの作図不可能性はSQC/FLDを正本とする） |
| 超越数論Ⅰ・Hermiteの $e$ の超越性・Hermite–Lindemann・Lindemann–Weierstrass | `DREAM_THEATER_TRANSCENDENTAL_NUMBER_THEORY_I_PLAN.md`（TRN1–TRN14、独立科目。Liouville定理・Liouville数は整数論ルート `NDA6` が正本） |
| 熱力学・熱力学ポテンシャル | `textbook/plan_done/DREAM_THEATER_THERMODYNAMICS_PLAN.md`（TH1〜TH8 全章・横断監査完了） |
| 平衡統計力学・アンサンブル・Ising | `DREAM_THEATER_STATISTICAL_MECHANICS_PLAN.md`（SM1〜8） |
| スピングラス・SK・Parisi・cavity | `DREAM_THEATER_SPIN_GLASS_PLAN.md`（SG1〜8） |
| ブラックホール熱力学・情報・量子場など12科目PLANへの横断ルート（TH/SMを含む） | `DREAM_THEATER_BLACK_HOLE_THERMODYNAMICS_INFORMATION_ROUTE_PLAN.md`（2026-10-13改訂・17セメスター相当、TH/SMは既存正本） |
| Lie群の表現・相対論的粒子・スピノル | [完了済みLREP全28講PLAN](../plan_done/DREAM_THEATER_LIE_REPRESENTATIONS_SPINORS_PLAN.md)（QFT I／IIIで必要な表現論の独立数学科目） |
| 主束・接続・Chern–Weil・大域的ゲージ幾何 | `DREAM_THEATER_PRINCIPAL_BUNDLES_GAUGE_GEOMETRY_PLAN.md`（GBG：全30講設計確定・未実装。GEO／LIEの停止線外、QFT II／IIIと接続） |
| Euclid場／構成的QFT・対角延長による摂動的くりこみ | [DREAM_THEATER_MATHEMATICAL_QFT_CONSTRUCTION_I_II_PLAN.md](../plan_done/DREAM_THEATER_MATHEMATICAL_QFT_CONSTRUCTION_I_II_PLAN.md)（MQFC1–48：I 30講・II 18講、全48講・横断監査完了。非摂動構成・質量ギャップへの数学的接続と局所摂動的くりこみ。EOMの研究査定と分担） |
| ローレンツ幾何・大域因果構造 | `../plans_progress/DREAM_THEATER_LORENTZIAN_GEOMETRY_CAUSALITY_PLAN.md`（全21講・LORG1完了、LORG2以降進行中） |
| Lorentz多様体上の双曲型PDE | `../plan_done/DREAM_THEATER_LORENTZIAN_HYPERBOLIC_PDE_PLAN.md`（HPDE1〜HPDE24・全24講完了） |
| 超局所解析・Hadamard条件 | `../plans_progress/DREAM_THEATER_MICROLOCAL_HADAMARD_PLAN.md`（MICA1完了・以降進行中） |
| 代数的QFT・モジュラー理論 | [進行中のAQFT全34講PLAN](../plans_progress/DREAM_THEATER_ALGEBRAIC_QFT_MODULAR_PLAN.md)（AQFT1完了、AQFT2–34は未着手。進捗は系列manifest `textbook/dream-theater-series/AQFT.yaml` を参照） |
| THE END OF MATHEMATICS? 14 family・46講の横断接続 | `DREAM_THEATER_END_OF_MATHEMATICS_PLAN.md` |
| 金融の価格付け・最適執行の応用 | [進行中のU3数理ファイナンスPLAN](../plans_progress/DREAM_THEATER_APPLIED_MATHEMATICAL_FINANCE_PLAN.md)（U3-01完成・以降計画中。HJB理論は既存の最適制御PLANを参照） |
| 確率ロボティクス・自己位置推定 | [DREAM_THEATER_APPLIED_PROBABILISTIC_ROBOTICS_PLAN.md](../plans_progress/DREAM_THEATER_APPLIED_PROBABILISTIC_ROBOTICS_PLAN.md)（全28講、U2-01完了・U2-02から実装予定） |
| 無裁定・相対価値・統計的裁定の応用 | [DREAM_THEATER_APPLIED_ARBITRAGE_PLAN.md](DREAM_THEATER_APPLIED_ARBITRAGE_PLAN.md)（U4、全30講の設計確定・未実装。U3のデリバティブ価格付けと役割分担） |
| 量子状態推定の応用 | [DREAM_THEATER_APPLIED_QUANTUM_STATE_ESTIMATION_PLAN.md](DREAM_THEATER_APPLIED_QUANTUM_STATE_ESTIMATION_PLAN.md)（U6-01〜U6-22、全22講・設計確定、未実装） |
| Newton 力学・保存則・振動・中心力・2体問題・剛体 | `DREAM_THEATER_CLASSICAL_MECHANICS_I_PLAN.md` |
| 一般化座標・Lagrangian・Hamiltonian・Poisson 括弧・Hamilton--Jacobi | `DREAM_THEATER_ANALYTICAL_MECHANICS_I_PLAN.md` |
| シンプレクティック幾何・Darboux・Lagrange部分多様体・Moser | `textbook/plan_done/DREAM_THEATER_SYMPLECTIC_GEOMETRY_I_PLAN.md`（SYM1〜8：全章完了） |
| Hamilton作用・幾何学的Noether・運動量写像・Marsden–Weinstein簡約 | `textbook/plan_done/DREAM_THEATER_GEOMETRIC_MECHANICS_I_PLAN.md`（GMECH1〜8：本文・横断監査完了） |
| 変分問題・第二変分・測地線・極小曲面・直接法・Tonelli・minimax・Morse指数 | `../plans_progress/DREAM_THEATER_VARIATIONAL_PROBLEMS_GEOMETRIC_PLAN.md`（VAR1〜12：前提監査・manifest初期化済、各章は未執筆） |
| Liouville 可積分性・Liouville--Arnold・作用角変数・Birkhoff 標準形・KAM | `textbook/plan_done/DREAM_THEATER_INTEGRABLE_SYSTEMS_PERTURBATION_KAM_PLAN.md`（INT1〜8：全章実装・終了確認済み） |
| 三体問題・制限三体問題・Lagrange 点・天体力学上の非可積分性・Hamiltonian chaos | `textbook/plan_done/DREAM_THEATER_CELESTIAL_MECHANICS_THREE_BODY_CHAOS_PLAN.md`（CELE1〜8完了） |
| 変分的n体周期軌道・Chenciner–Montgomery 8の字・舞踏解・実動作するNewton/変分シミュレーション | [DREAM_THEATER_N_BODY_VARIATIONAL_PERIODIC_ORBITS_SIMULATION_PLAN.md](../plans_progress/DREAM_THEATER_N_BODY_VARIATIONAL_PERIODIC_ORBITS_SIMULATION_PLAN.md)（CELEV1完成・CELEV2〜8未着手。Python物理積分+Canvas描画を計画。SVG再生のみは禁止） |
| 一般力学系の不変多様体・分岐・ホモクリニック構造・記号力学・chaos | `DREAM_THEATER_DYNAMICAL_SYSTEMS_COURSE_PLAN.md` |
| Coulomb / Gauss / Maxwell・電磁ポテンシャル・電磁波 | `DREAM_THEATER_ELECTROMAGNETISM_I_PLAN.md` |
| Schrödinger 作用素・変分原理・量子調和振動子・水素原子 | `DREAM_THEATER_MATHEMATICAL_QUANTUM_MECHANICS_PLAN.md` |

新 PLAN を追加する際は、まず既存の canonical owner に吸収できないか確認する。応用側で同じ定義・定理・証明系列を再構築する必要がある場合だけ、新しい正本を作る。逆に、中心問い・前提・証明機構が独立した数学分野として成立する場合は、応用 umbrella に抱え込まず科目別 PLAN へ分離する。

**個別科目と横断ルートの一覧は [科目PLAN依存マップ](COURSE_DEPENDENCY_MAP.md) を参照。** 独立した科目は個別PLANに執筆内容を所有させ、既存の複合ファイルは必要に応じてルートとして保持する。

旧来の「GPDE 後続を一つの大PLANへまとめる」umbrella 型の運用は採らない。PDE の後続であっても、中心問い・前提・証明機構が異なる場合は上表の科目別 PLAN へ分離する。


### VP/VNP（2026-11-24追加）

[横断履修ルート](DREAM_THEATER_VP_VNP_ROUTE_PLAN.md)（新規99講、GCT着手済み）。個別の正本は以下の6系列。EOMへの横断3講は別計上。FMLはLVT第I・II部（既存14講）を共通基盤とする数学研究向け発展7講。LVT第III〜VI部は必修ではない。

- [GCT 組合せグラフ理論・計数計算量・16講](../plans_progress/DREAM_THEATER_GRAPH_COUNTING_COMPLEXITY_PLAN.md)
- [ACOMP 代数的計算複雑性理論 I・II・24講](../plan_done/DREAM_THEATER_ALGEBRAIC_COMPLEXITY_I_II_PLAN.md)
- [TSP テンソル理論・漸近スペクトル・16講（完了）](../plan_done/DREAM_THEATER_TENSOR_ASYMPTOTIC_SPECTRUM_PLAN.md)
- [NPCG 距離幾何学・非正曲率空間・12講](DREAM_THEATER_NONPOSITIVE_CURVATURE_METRIC_GEOMETRY_PLAN.md)
- [FML 形式数学・Lean 4・7講](../plan_done/DREAM_THEATER_FORMAL_MATHEMATICS_LEAN_PLAN.md)
- [VNP VP ≠ VNP 証明研究講読・24講（完了）](../plan_done/DREAM_THEATER_VP_VNP_PROOF_STUDY_PLAN.md)

### 有限Fourier変換の計算量（2026-11-28追加）

[FFT 全36講・有限Fourier変換／高速アルゴリズム／計算量の最適対数指数](../plans_progress/DREAM_THEATER_FINITE_FOURIER_TRANSFORM_COMPLEXITY_PLAN.md)（FFT1実装、FFT2–36予定）。ACOMP/TSP/HDPとMMX8–10の共通理論を再利用し、古典FFT・rank/supportの頑健下界・予測と厳密修復・任意体の多項式乗算・全長の上界を担当する。EOMとの横断比較はFFT36で扱い、EOMの現行講数は変更しない。

### 現代数理暗号理論（2026-12-09追加）

[横断履修ルート（106講、5系列7部）](DREAM_THEATER_MODERN_MATHEMATICAL_CRYPTOGRAPHY_ROUTE_PLAN.md)。設計確定。MCR・PQC・QCRは完了。各系列の進捗は個別PLAN・manifestを参照。共通鍵・公開鍵・署名・暗号プロトコルはMCR、格子・耐量子方式はPQC、ゼロ知識・簡潔証明はZKP、秘密計算・FHEはMPC、量子暗号はQCRが正本を担当する。既存数学の所有権は変更しない。

| MCR | [現代暗号理論 I・II・III](../plan_done/DREAM_THEATER_MODERN_CRYPTOGRAPHY_I_III_PLAN.md) | 40 | MCR1–MCR40 |
| PQC | [耐量子計算機暗号](../plan_done/DREAM_THEATER_POST_QUANTUM_CRYPTOGRAPHY_PLAN.md) | 20 | PQC1–PQC20 |
| ZKP | [ゼロ知識証明・証明システム](DREAM_THEATER_ZERO_KNOWLEDGE_PROOF_SYSTEMS_PLAN.md) | 16 | ZKP1–ZKP16 |
| MPC | [秘密計算・完全準同型暗号](DREAM_THEATER_SECURE_COMPUTATION_HOMOMORPHIC_ENCRYPTION_PLAN.md) | 20 | MPC1–MPC20 |
| QCR | [量子暗号理論](../plan_done/DREAM_THEATER_QUANTUM_CRYPTOGRAPHY_PLAN.md) | 10 | QCR1–QCR10 |

### 算術テンソル幾何・超越数論（2026-12-15追加）

ATG・SCHの2系列・全176講（ATG進行中、SCH設計済み・未着手）。TSP/VNP/MMX/FFTの幾何的スペクトル理論・TRNの古典超越数論は既存正本を再利用する。ATGは二誤差下界・数体間移送・アデール比較とHodgeフィルトレーションを、SCHは古典超越数論の発展・周期モノドロミー・複素/p進Schanuel・奇数ゼータ値・Mumford–Tate・Leopoldt/Gross–Kuz'minの証明研究を所有する。

| 系列 | PLAN | 講数 |
|---|---|---:|
| ATG | [算術テンソル幾何](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_GEOMETRY_PLAN.md) | 76 |
| SCH | [超越数論 II–IX：シャヌエル予想・周期・奇数ゼータ値](DREAM_THEATER_SCHANUEL_PERIODS_TRANSCENDENCE_PLAN.md) | 100 |

SCH1–20はATGと並行履修可能。周期研究部分はATGの必要結果に接続する。ATGの進捗は[系列manifest](../dream-theater-series/ATG.yaml)を参照。SCHの本文・manifestは初回着手時に作成する。

### abc予想・Diophantine幾何（2026-12-15追加）

新規4系列・全144講（設計確定、DIOGは全28講完了）。標準高さ機械・Witt jetの共通基盤はDIOG、直接abc・最適定数・高次元版はABC、切断高さ不等式と強Bombieri–LangはVJT、混合Shimura多様体のunlikely intersectionsはZP。ATG・SCHおよび既存整数論の正本を再利用する。

| 系列 | PLAN | 講数 | 章ID |
|---|---|---:|---|
| DIOG | [Diophantine幾何・高さ理論](../plan_done/DREAM_THEATER_DIOPHANTINE_GEOMETRY_HEIGHTS_PLAN.md) | 28 | DIOG1–28 |
| ABC | [abc予想・有効不等式・高次元abc](../plans_progress/DREAM_THEATER_ABC_CONJECTURE_PROOF_STUDY_PLAN.md)（進行中） | 36 | ABC1–36 |
| VJT | [Vojta予想・強Bombieri–Lang](DREAM_THEATER_VOJTA_BOMBIERI_LANG_PLAN.md) | 44 | VJT1–44 |
| ZP | [混合Shimura多様体・有効Zilber–Pink](DREAM_THEATER_ZILBER_PINK_MIXED_SHIMURA_PLAN.md) | 36 | ZP1–36 |

ABC1–28の直接証明はVJTの結論に依存せず、ABC29–32の有効版はVJTの必要定理を利用する。IUTとAlpöge版は比較・証拠査定であり別証明全体の再構成は範囲外。family 383の外部検証には未合格・未完の項目があり、各PLANで区別する。


### 算術テンソル幾何の発展とERH・Artin正則性（2026-12-19）

| 系列 | PLAN | 講数 | 責務・着手条件 |
|---|---|---:|---|
| ERH | [OpenAI ERH証明](DREAM_THEATER_EXTENDED_RIEMANN_HYPOTHESIS_OPENAI_PLAN.md) | 60 | family 384のP/U/L。ERH1–13は数論基盤、ERH14以降はATG1–40の必要部分。ATG後半を必修にしない |
| ATX | [同時アデール比較・絶対スペクトル高さ](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_SPECTRAL_HEIGHT_EXTENSION_PLAN.md) | 48 | 12/14版の一般理論。ATG1–40・DIOG23–28の必要部分から分岐し、応用系列に依存しない |
| AHL | [Artin正則性とFrobenius相関](DREAM_THEATER_ARTIN_HOLOMORPHY_FROBENIUS_CORRELATIONS_PLAN.md) | 24 | Liuの二経路と12/16検証の別形式版、ATXの濾過jet体積比較を応用 |

3系列132講を設計済み。ATXは着手済みで[系列manifest](../dream-theater-series/ATX.yaml)を正本とする。ERH・AHLは初回着手時にmanifestを初期化する。RHP56講は保型経路の正本、ATG76講は変更せず、ERH/AHLの全講をRHPの必修にしない。ATXはSCHやABC/VJTの既存依存を自動的に増やさない。

### 総合的算術コホモロジー・強BSD（2026-12-29）

OpenAI Math family 387（12月25日付、27日公開）の証明研究として2系列・計192講を設計確定。既存BSD20講・GCO・ETO・ATG等の所有権を維持する。

| 系列 | PLAN | 講数 |
|---|---|---:|
| SBSD | [強BSD予想・同変BSDの証明研究](DREAM_THEATER_STRONG_BSD_PROOF_STUDY_PLAN.md) | 72 |

SBSD1–32はfamily386の弱BSD・Sha有限性・対称冪評価の必要入力を扱う。SAC I–IIIからSBSD33–48、SAC IVからSBSD49–72へ接続する。Pの正補間はSACが所有し、旧AHL経路を重複執筆しない。SAC は[進行中](../plans_progress/DREAM_THEATER_SYNTHETIC_ARITHMETIC_COHOMOLOGY_PLAN.md)で系列manifestを作成済み。SBSD は未着手でmanifestは初回着手時に作成。形式検証の進捗と原稿の証明査読は別管理する。
