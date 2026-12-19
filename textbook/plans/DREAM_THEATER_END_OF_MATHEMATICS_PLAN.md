# DREAM THEATER THE END OF MATHEMATICS? 計画

作成日: 2026-10-07
旧構成確定日: 2026-11-09（5 family・12講）
前回構成確定日: 2026-11-18（8 family・25講）
構成再確定日: 2026-11-19（9 family・31講：268/Haldane–Tasakiを正式採択）
前回構成確定日: 2026-11-24（12 family・39講：Euler/無外力NS/RH・GRHを採択）
前回構成確定日: 2026-11-24（13 family・42講：VP/VNP採択）
現行構成確定日: 2026-11-25（14 family・46講：107 行列乗算指数採択）
状態: planned（講義設計確定・EOM固有の章本文は未着手）

## 0. 目的と研究上の留保

2026年の数学・理論計算機科学・数理物理の研究主張を、基礎科目から原論文へつなぐ**研究読解科目**として扱う。対象は以下の **14 research family（13群の研究講読＋RH/GRHの横断導入）** とする。268 は OpenAI/math のカタログ上の結果群であり、田崎晴明の研究は別著者の関連論文として同じ教材 family に接続する（田崎論文を268の公式構成論文とはしない）。

- **074**: 3次元 Kakeya 最大作用素・4次元 Kakeya 集合の次元（従来）
- **079**: 全次元の波動方程式の local smoothing と Kakeya・restriction 等への帰結（追加）
- **017**: $\pi$ の無理数度（従来）
- **004**: 有理数体上の Hilbert 第10問題（従来）
- **376**: 外力付き Navier–Stokes 流の計算普遍性（従来）
- **221**: 希釈スピングラスの Mézard–Parisi 公式（従来）
- **268/Haldane–Tasaki**: スピン1 Haldaneギャップ（周期鎖・境界場付き開放鎖）と田崎晴明のSPT指標・無限鎖の並進不変基底状態の一意性（2026-11-19採択）
- **378**: 指数時間仮説（ETH）への反証と厳密な #SAT 算法（追加）
- **YM/QCD**: 4次元 pure Yang–Mills 存在構成・QCD・ゲージ場とフェルミオンを含む模型（追加、公開資料と検証範囲を分離）

- **Euler-BU**: 3次元周期非圧縮 Euler の無外力有限時間特異点（Alpöge–Buckmaster–Coiculescu）
- **NS-BU**: 3次元非圧縮 Navier–Stokes の無外力有限時間特異点（Alpöge–Buckmaster、数値証明書未公開）
- **RH/GRH**: Alpöge–Claude のRH・Dirichlet GRH形式証明と独立認証。詳細は [RHP研究講読](DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md) が担う。

- **VP/VNP**: Claude (Anthropic) の任意の体上の算術回路下界・VP/VNP分離・border complexity分離の主張。詳細は [VP/VNP横断ルート（99講）](DREAM_THEATER_VP_VNP_ROUTE_PLAN.md) と [VNP研究講読（24講）](../plan_done/DREAM_THEATER_VP_VNP_PROOF_STUDY_PLAN.md) が所有。

- **107/MMX**: OpenAI 2026-11-24の正方行列乗算指数 $\omega_F=9/4$（任意の体）の主張。上限と下限、有限サイズのrank・border rank、長方形指数の形式化範囲を分ける。詳細は [MMX研究講読（32講）](../plan_done/DREAM_THEATER_MATRIX_MULTIPLICATION_EXPONENT_PROOF_STUDY_PLAN.md) が所有し、VP/VNPの既存基礎5系列75講を共有する。107はLean scopeの番号であり、MMXは教材の予約系列ID。

Euler-BU、NS-BU、RH/GRH、VP/VNPは本PLAN内の便宜的な群名で、OpenAI/mathの数値IDではない。376の計算普遍性、9月の外力付き特異点、11月の無外力特異点を別の命題として扱う。

2026-11-18に追加した3件の起点は [OpenAI の2026年10月26日発表](https://openai.com/index/building-scientific-understanding-with-academic-communities/) と [関連記事](https://finance.biggo.com/news/9dcf4c0c-13a2-40b6-8870-10c6c38e8b49)。**「3件＝研究テーマ3群」であり、「3講追加」ではない。** 079 は 074 と数学的帰結が重なるが、074 の3D/4D幾何的議論と 079 の波動方程式・調和解析からの多次元的含意は異なる中心問いとして扱い、説明・演習を重複させない。

result family は成果群識別子であって講数ではない。268 は OpenAI の Haldane gap 群のIDであり、田崎氏の2025/2026年の論文にこのIDを割り当てない。078/079 等のカタログ番号は論文・formalization catalogue の版と照合する。YM/QCD はこの PLAN 独自の便宜的な群名であり、OpenAI/math に数値 ID があると主張しない。計画上の章IDは仮予約し、着手時に実在 ID・索引・manifest との衝突を検査する。

原論文全体の独立完全証明と、教材で再構成できる主要補題・計算と、原論文へ依存関係を残す箇所を厳密に区別する。論文、Lean kernel 検証、statement と自然言語との一致、独立専門家の判断、査読・出版、Clay等の公式認定は別々の証拠である。**数学上の未検証 claim を他章の無条件な既知定理にしない。**

とくにYM/QCDでは2026年11月10日の [Yang–Mills group の第一評価](https://github.com/yang-mills-group/YM) が、2026年10月28日提出の pure Yang–Mills の Wightman 型存在構成を肯定的に評価した一方、**無限体積極限の一意性および正の質量ギャップは示していない**。同グループが審査した pure YM と、QCD・統一模型の非公開または別審査の主張を混ぜない。評価はその提出版と日付に限定する。11月24日確認時点で同グループの一覧には OpenAI の11月4日提出版と Alpöge–Sussman の11月15日提出版が掲載されるが、どちらも審査中（work in progress）である。EOMYMでは3提出版を別の記録にし、新たな肯定的評価が公開されるまで10月28日版の査定を外挿しない。

## 1. 講義数の再確定：全46講

**全46講とする（従来42講 + 行列乗算横断4講）。** 従来第1–41講のIDと順序は維持し、107/MMXの4講を総括の前に置く。RH/GRHの詳細研究講読23講、VP/VNP横断ルート99講、MMX研究講読32講は別PLANであり46講には含めない。MMXとEOMの今回の純増は36講で、共有基礎75講は重複加算しない。 旧25講の8講の橋渡し（079A/B、378A/B、YMA/B/C、QCDA）を維持し、新たに268A/B/Eの3講へ有限スピン・転送作用素・作用素代数/SPTの基礎橋渡しを埋め込む。268C/Dと268の3講は研究論文の異なる証明責務に対応する。講数は証明のまとまりと未習概念の量から決め、1講1論文・15週の時間割には従わない。EOM0 と EOM6、従来の章ID・中心問いを保つ。

| 講 | 予定章ID | 中心問い・到達目標 | prerequisite / 接続 |
| --- | --- | --- | --- |
| 1 | **EOM0** | 問題・予想・主張・形式化・独立検証・出版をどう区別するか。14 family の証拠台帳。 | CMP、数学的証明の基礎 |
| 2 | **EOM074A** | Kakeya set を tube 最大作用素へ翻訳し、方向分離・体積・次元・ノルム指数を計算。 | MT8、HA11、GMT1–8・GMT31–36 |
| 3 | **EOM074B** | 3D Kakeya maximal の評価と多重尺度補題の入力・出力。 | EOM074A |
| 4 | **EOM074** | 4D Kakeya の Hausdorff 次元4への幾何的入力。 | EOM074B、GMT35–36 |
| 5 | **EOM079A** | **追加前提①** 半波作用素・位相関数・Fourier積分作用素を波動方程式から構成。 | HA8–11、HPDE1–2、QFT3 |
| 6 | **EOM079B** | **追加前提②** 空間時間 $L^p$、Sobolev 微分損失、wave packet・局所平滑化の臨界指数。 | EOM079A、GMT32–36 |
| 7 | **EOM079C** | local smoothing 論文の補助PDE・多重尺度の証明機構と、実際に閉じられる主要補題。 | EOM079B |
| 8 | **EOM079** | $n\ge2$ の local smoothing、Kakeya・Bochner–Riesz・restriction 等の厳密な帰結と Lean scope。 | EOM079C、EOM074 |
| 9 | **EOM017** | $\mu(\pi)=2$ の量化、Roth の射程、Flint–Hills と Lean の検証範囲。 | NDA5–8、NT7 |
| 10 | **EOM004A** | $\mathrm{H10}(\mathbb Z)$ と $\mathrm{H10}(\mathbb Q)$、整数の存在的定義可能性を分ける。 | NT9–10、CMP4–6、EC |
| 11 | **EOM004** | 有理数上の非決定可能性主張の算術補題・楕円曲線・帰着の依存構造。 | EOM004A、EC関連章 |
| 12 | **EOM376A** | 有限命令を体積保存の滑らかな流れへ符号化する。 | CMP1–6、CELL1–2、NS1–2 |
| 13 | **EOM376** | 外力付き流れの停止検出・初期値・解クラス・形式化の範囲。 | EOM376A、NS3–8 |
| 14 | **EOM221A** | 希釈模型の cavity 再帰・圧力・階層的試行汎関数。 | TH、SM、SG1–8 |
| 15 | **EOM221** | Panchenko–Talagrand型模型の上下界・比較と極限変分式。 | EOM221A |
| 16 | **EOM268A** | **追加前提⑨** スピン1行列・テンソル積・最近接反強磁性Heisenberg Hamiltonian・ギャップを定義し、AKLTの可解例とLSM型障害を比較。 | 線形代数、量子論・SMの対応正本（着手時に照合） |
| 17 | **EOM268B** | **追加前提⑩** Gibbs作用素・転送作用素・有限サイズスペクトル評価と田崎氏の連続時間/離散時間の解析的ギャップ基準。 | EOM268A、解析・作用素論の対応正本 |
| 18 | **EOM268C** | 偶数長周期 $S=1$ Heisenberg鎖の一様正ギャップ：解析的推論・有限計算証明書の入出力と独立再実行の範囲。 | EOM268B、数値線形代数・誤差評価 |
| 19 | **EOM268D** | 奇数長・端点場付き開放鎖（論文の $h=3/5$）のギャップと境界選択状態。周期鎖との前提・結論の差。 | EOM268B–C |
| 20 | **EOM268E** | **追加前提⑪** 田崎氏の条件付きSPT結論とtwist指数・Ogata指数の $U(1)\rtimes\mathbb Z_2$ 対称下の同値性。 | EOM268A、EOM268D、AQFT/作用素代数の対応正本 |
| 21 | **EOM268** | 田崎氏の無限鎖・小さい $|D|$ の $J$–$D$ 模型：並進不変基底状態の一意性、局所極限、ギャップ/SPTとの接続と証拠評価。 | EOM268C–E、熱力学極限・局所観測量 |
| 22 | **EOM378A** | **追加前提③** NP完全性から fine-grained complexity へ：ETH/SETH、変数数・節数、sparsification、帰着の量的条件。 | CMP1–8、計算量の既習定義（該当正本を着手時に照合） |
| 23 | **EOM378B** | **追加前提④** #SAT・正確計数・多項式補間・疎な parity テストを小模型で計算。 | EOM378A、基礎代数学・線形代数 |
| 24 | **EOM378** | $2^{o(n)}$ 算法の計算量台帳、ETHの反証、Leanで検証した弱い指数と原論文の強い指数を分離。 | EOM378B |
| 25 | **EOMYMA** | **追加前提⑤** コンパクトLie群・Haar測度・Wilson格子接続・plaquette・有限格子のゲージ不変性。 | QFT28–30・46、LIE系、測度論 |
| 26 | **EOMYMB** | **追加前提⑥** Euclid Schwinger関数、反射陽性、Osterwalder–Schrader再構成と Wightman 公理。 | EOMYMA、QFT19–20、AQFT1–12 |
| 27 | **EOMYMC** | **追加前提⑦** 格子間隔→0・体積→∞の二極限、Balaban型多重尺度くりこみとコンパクト性。 | EOMYMB、QFT25–26・42 |
| 28 | **EOMYM** | pure 4D Yang–Mills 存在構成の査定：Wightman・観測量・独立評価と質量ギャップ未解決。 | EOMYMC、AQFT関連章 |
| 29 | **EOMQCDA** | **追加前提⑧** 格子フェルミオン、Grassmann積分、行列式、ゲージ異常と表現の条件。 | EOMYMB、QFT7–8・19・39–41 |
| 30 | **EOMQCD** | QCD・ゲージ場/フェルミオン統一模型の存在主張と pure YM との差、公開証拠・残る未検証箇所。 | EOMQCDA、EOMYM、QFT35–42 |
| 31 | **EOMEULERA** | 線形背景流上の平面波・移動座標系・波数と振幅の発展・増幅機構（原論文§2）。 | NS1/2/7、Fourier解析、ODE |
| 32 | **EOMEULERB** | Lagrange座標の局在波、発散零補正、両端条件付き線形逆問題とHölder評価（§§3–4）。 | EOMEULERA、GPDE3/7、FAの対応正本 |
| 33 | **EOMEULERC** | 位相平均・振動補正、有限次数展開、Fourier切断、尺度間の誤差・増幅の両立（§§5–7）。 | EOMEULERB、HA/FOUの対応正本 |
| 34 | **EOMEULER** | 近似解列の収束・有限時間への集積・中心渦度の下界、Theorem 1.1と終端正則性・Lean対応（§8、付随ノート）。 | EOMEULERC、NS5/7 |
| 35 | **EOMNSBUA** | 無外力NSの後退自己相似変数、離散自己相似（回転込み周期）の非零profile、残差と線形化。 | NS1–8、NPDE4/6 |
| 36 | **EOMNSBUB** | 有限近似profile・coercivity・誤差閉包、区間演算と証明書の設計（§7、Appendix B）。 | EOMNSBUA、数値解析・関数解析の対応正本 |
| 37 | **EOMNSBU** | 証明書条件から弱profile、正則化、全空間・周期領域のbreakdownへ。9月の外力付き結果との違い、未公開数値入力の射程。 | EOMNSBUB、NS5–8A、EOMEULER（比較のみ） |
| 38 | **EOMRH** | RH/Dirichlet GRHの命題・独立kernel認証・自然言語再構成の差、標準公理・statement matchingを小規模Lean例で比較。 | EOM0、ANT7/8の対応正本。RHPへの導入でありRHP全講を前提にしない |
| 39 | **EOMVPA** | 算術回路とBoolean回路、VP/VNPと#P、permanent/HCの標数差、exact/border下界の量化を比較。 | EOM0、ACOMP6–12・21–24、VNP1・22–23 |
| 40 | **EOMVPB** | price・CAT(0)・flat/contractingの二経路が証明する内容を比較し、代表的中間式と証明台帳を読解。 | EOMVPA、VNP2–21（詳細証明は正本参照） |
| 41 | **EOMVP** | 5主要Lean定理のstatementと検証範囲、紙面のみで完結しない箇所、ETH・P vs NPへの非含意を監査。 | EOMVPB、VNP22–24、FML5–7、EOM378 |
| 42 | **EOM107A** | 高校・大学初年から行列積、Strassenの7積、指数のinfimum、上限の歴史と9/4の意味へ。指数と実測速度を区別する。 | EOM0、MMX1–7、ACOMP/TSP対応章 |
| 43 | **EOM107B** | 行列積テンソル、漸近スペクトル、Euclidとtripodのprice、球面テンソルと同期の論理を代表計算で比較。 | EOM107A、MMX8–14・19–23、NPCG対応章 |
| 44 | **EOM107C** | 独立リストの重複判定下界と反復network圧縮の矛盾、有限体への特殊化、算術回路下界の量化を追う。 | EOM107B、MMX15–18・24–30 |
| 45 | **EOM107** | 正方・長方形の論文とLean scope、tight tensor予想、実用・AI研究への非含意、独立検証の証拠台帳。 | EOM107C、MMX30–32、FML5–7、EOMVP（比較のみ） |
| 46 | **EOM6** | 定理生成・形式化・独立検証・理論構築・教育の役割分担を14 family で総括。 | EOM0 と全14 family |

内訳：**導入1 + Kakeya(074)3 + local smoothing(079)4 + $\pi$1 + H10(Q)2 + NS計算普遍性2 + スピングラス2 + Haldane–Tasaki(268)6 + ETH3 + YM/QCD6 + Euler-BU4 + NS-BU3 + RH/GRH横断1 + VP/VNP横断3 + 107/MMX横断4 + 総括1 = 46講**。

従来の橋渡し11講（079A/B・378A/B・YMA/B/C・QCDA・268A/B/E）と新規Euler/NSの前段5講（EOMEULERA–C・EOMNSBUA/B）は、既存の HA/GMT/HPDE、CMP、QFT/AQFT・SM等の学習内容と、専門的な研究原論文の間にある未導入概念を埋めるためのもの。未修の全科目をEOMへ再掲するのではなく、各講で必要な直接例・主要中間式と、到達可能な正本リンクに絞る。特に079と074の重複したKakeya基礎、EOMYMとEOMQCDの共通格子構成を二度証明しない。

## 2. 現在の依存関係と着手可否（2026-11-25再設計）

既存8 familyに関する GitHub の系列 manifest は2026-11-18に再確認した。268系の既存canonical接続は執筆前に章本文・manifestの語義まで追加照合する。**GMT1–36、HA1–11、CMP1–8、QFT1–64、AQFT1–34 は completed**。従来の「GMT2–36進行中・074は続講待ち」は旧スナップショットであり、現在の前提充足判定に使わない。既存正本で実際にどの命題まで証明したかは執筆時に章本文・knowledge.yaml・stable anchor を点検する。

| family | 既存 canonical 前提と追加橋渡し | 判定 |
| --- | --- | --- |
| 074 | MT8、HA11、GMT1–8・31–36 | **既存前提の講義は完成**。研究固有補題の再構成が必要 |
| 079 | HA8–11、GMT32–36、HPDE1–2 → EOM079A–C | **橋渡し3講が必要**。局所平滑化の証明に未履修のFIO・新規補助PDEがある |
| 017 | NT7、NDA1–8 | 既存前提から着手可能 |
| 004 | NT9–10、CMP1–8、EC1–11 | 既存前提から着手可能（原論文固有の算術補題を別途確認） |
| 376 | NS1–8A、CMP1–8、CELL1–15 | 既存前提から着手可能 |
| 221 | TH1–8、SM1–8、SG1–8 | 既存前提から着手可能 |
| **268/Haldane–Tasaki** | 有限次元量子論・QFT/SM/作用素論・AQFTの既存正本 → EOM268A/B/E（概念橋渡し）→ EOM268C/D/268（論文読解） | **11月19日に正式採択**。量子スピン鎖・SPTの専門概念と計算機援用評価の独立再実行は未完了であり、別途proof ledgerが必要 |
| 378 | CMP1–8（計算可能性）→ EOM378A–B | **橋渡し2講が必要**。CMP修了をfine-grained complexity修了と取り違えない |
| YM/QCD | QFT1–64、AQFT1–34 + LIE等 → EOMYMA–C、EOMQCDA | **橋渡し4講が必要**。摂動QFT・自由場AQFTから非摂動4D構成を飛躍させない |
| Euler-BU | 現行NS1–8A・NPDE1–7はcompleted。NS/FOU/GPDEの既出結果 → EOMEULERA–C → EOMEULER | 新規の波の増幅・endpoint inverse・多重尺度展開は橋渡しが必要。原論文とLeanの対応は著者報告、独立再検証は別途 |
| NS-BU | NS5–8A、NPDE4/6 → EOMNSBUA/B → EOMNSBU | 基礎は着手可能。原論文の数値証明書と区間演算が未公開で無条件の主張の確定は不可 |
| RH/GRH | ANT7/8 → EOMRH → RHPへの参照（詳細は独立PLANのANF/IWA/AFR等） | 横断導入はRHP全講の完成待ちにしない。実装時にANT正本を確認 |
| VP/VNP | GCT・ACOMP・TSP・NPCG、LVT第I・II部 → FML（7講） → VNP研究講読 → EOMVPA/B/VP | 既存CPLX・COMB・AGは再利用。新規正本99講はplanned（既存LVT共通14講は別計上）。対応章完成・anchor確認後にEOMを執筆する。 |
| 107/MMX | GCT・ACOMP・TSP・NPCG・FMLの既存計75講（選択履修）→ MMX1–32 → EOM107A/B/C/107 | **新規研究講読32講・横断4講が必要**。VNP全24講を必修にせず、類似のprice/圧縮は別著者の証明として照合する。対応章完成後に横断講を執筆。 |

**実装推奨順**：EOM0 → 074系 → 079A–079 → 017/004/376/221（各独立）→ 268A–268 → 378A–378 → YMA–YM・QCDA–QCD → EOMEULERA–EOMEULER → EOMNSBUA–EOMNSBU → EOMRH → EOMVPA–EOMVP → EOM107A–EOM107 → EOM6。上の表の順序は学修の依存を表示するもので、別々のfamilyは独立に着手してよい。YM/QCD の論文が非公開・検証中の場合でも**基礎橋渡しは執筆可能**。未公開の主定理を教材として既証明扱いにしない。

**PLAN状態**：EOM固有の本文・検証・監査は未着手のため引き続き plans に置き、今回の変更では EOM.yaml を作成しない。最初の実装を始めた作業単位で plans_progress に移し、EOM系列manifest（全46講・plannedから開始）と path を整合させる。全章・公開導線・検証が揃ってから plan_done に移す。

## 3. 各 family の正確な論点と証明責務

### 3.1 074 Kakeya

- 古典的 Kakeya set conjecture、Lebesgue測度0の Besicovitch 集合、Minkowski 次元、Hausdorff 次元、最大作用素予想を分離する。
- 3次元の原論文の主張は、適切な正規化をした半径 $\delta$ の unit-tube maximal operator の $L^3(\mathbb R^3)\to L^3(S^2)$ ノルムの $O_\varepsilon(\delta^{-\varepsilon})$ 型評価。方向測度・正規化・定数依存を原論文と照合する。
- 4次元の原論文の主張は、各方向の単位線分を含む集合 $K\subset\mathbb R^4$ の Hausdorff 次元が4というもの。3次元最大評価からの論理的帰結と4次元固有の幾何的入力を別々に追う。
- MT8、GMT1–8・GMT31–36、HA11 に canonical owner を置く。tube体積・交差数・方向数・wave-packet の中間計算は再構成する。「多重尺度法で示す」の一言で重要補題を飛ばさない。
- 研究論文全体の独立完全証明を無条件の1講の達成要件とせず、未確認の補題は証明依存台帳で明記する。

### 3.2 017 $\pi$ の無理数度

- $\mu(\alpha)$ の定義において $p/q$ の範囲、$q>0$、近似不等式と「無限個」の量化を明示する。下界の一般論と上界の新規性を分ける。
- 2026年の主張は $\mu(\pi)=2$。任意の $\varepsilon>0$ について、十分大きな分母 $q$ のすべての近似が $|\pi-p/q|\ge q^{-2-\varepsilon}$ を満たす、という上界側の主張を正確に読解する。
- Roth の定理を超越数 $\pi$ に直接適用しない。NDA5–8 の連分数・近似指数・計量的議論と論文固有の仕組みを切り分ける。
- Flint–Hills 級数 $\sum_{n\ge1}1/(n^3\sin^2 n)$ の収束は解析的な帰結として整理し、Lean comparator が選択した theorem の範囲と混同しない。

### 3.3 004 Hilbert第10問題 over $\mathbb Q$

- 入力は変数個数 $n$ も可変な整数係数多項式 $f\in\mathbb Z[X_1,\ldots,X_n]$。$\mathbb Q^n$ に零点があるかを決めるアルゴリズムの不存在が原論文の主張である。
- $\mathrm{H10}(\mathbb Z)$ の非決定可能性、$\mathrm{H10}(\mathbb Q)$ の非決定可能性、$\mathbb Z\subset\mathbb Q$ の存在的定義可能性を同一視しない。整数の存在的定義があれば帰着できることは**十分条件**であり、逆は自動的に出ない。
- 有理数解の列挙、決定と認識、分母の非零性、帰着の方向を主要計算と演習で検証する。
- 2026年原論文の reduction、parity、height、elliptic curves、primes に関する主要補題を入出力ごとに検査する。NT10 と EC の入口だけで全高度算術が既習と主張しない。必要な新概念は導入・出典・証明射程を記す。

### 3.4 376 外力付き Navier–Stokes と計算可能性

- 対象は**外力付き**非圧縮流であり、無外力3次元 Navier–Stokes ミレニアム問題の解決を主張しない。NS8A の特異点構成とも別の問いである。
- 有限の Turing 機械と入力から、滑らかな速度場・外力を有効に記述し、固定粒子の到達や速度場の観測が停止に同値になる構成を追う。
- 領域（トーラス・全空間等）、初期値、粘性 $\nu$、外力のコンパクト支持・減衰・周期性、検出領域、解の一意性クラスを**各原論文・各 theorem ごとに**揃え、別論文の仮定を合成しない。
- 計算機から有限命令、体積保存写像から発散零速度場、軌道から停止判定への帰着を追い、$f=\partial_tu+(u\cdot\nabla)u-\nu\Delta u+\nabla p$ の残差を具体的に計算する。
- Lean は固定粒子、速度場、急減衰外力、box routing など comparator の対象 theorem のみを形式化済みと記す。

### 3.5 221 Mézard–Parisi

- 対象は原論文が仮定する **Panchenko–Talagrand class の希釈・偶数 arity Ising 模型**であり、すべての希釈模型・ランダムCSPへ無条件に広げない。
- 偶数 arity、相互作用密度、独立性・因子分解・可積分性・正値性を、極限圧力と階層的 trial functional の変分等式の仮定として明示する。
- SG7–8 の因子木 BP、Poisson 分枝、RS/1RSB の再帰から、低次階層の trial functional を直接計算する。
- 原論文の tree、upper bound、cavity、perturbation、decorrelation、comparison、reduction を証明の入出力として整理し、上界と下界が合う箇所を特定する。
- dense Sherrington–Kirkpatrick 模型の Parisi 公式と、希釈模型の Mézard–Parisi 公式を区別する。Lean は指定された模型・条件の範囲で照合する。

### 3.6 079 Euclid波動方程式の局所平滑化

- 既存 074 の Kakeya 幾何と異なり、出発点は半波作用素 $e^{it\sqrt{-\Delta}}f$ の**時間平均 $L^p$ ノルム評価**。半波の Fourier 表示、定常位相、Fourier 積分作用素、wave packet の方向・位置・周波数を EOM079A–B で直接構成する。
- [079 公式 Lean scope](https://github.com/openai/math/blob/main/lean/docs/079.md) の主張は、$n\ge2$、$2\le p<\infty$、Schwartz 初期値 $f$、任意の $\varepsilon>0$ に対し $[1,2]$ の半波の $L^p$ を $W^{s,p}$ で評価し、$s=\max(0,(n-1)/2-n/p)+\varepsilon$ とする（$p=2$ は $s=0$ 可）。実際の定数・関数空間・低周波・端点を paper と比較する。
- EOM079B で通常の固定時刻評価と平均時間評価を具体的な波束で比較し、次元・指数・$\delta$ の符号を計算する。EOM079C で原論文固有の**補助PDE**の定義・どの誤差項を制御するか・多重尺度の核心を中間式付きで解剖する。原論文全証明を再構成できない段階では補題の入力・出力・未証明部分を台帳に残す。
- EOM079 では local smoothing → Kakeya maximal/全次元Hausdorff次元 → restriction・Bochner–Riesz・square function の各含意を別の命題とし、論文とComparator双方の**指数・strict range・端点**を照合する。Kakeya full dimension の帰結は 074 の3D/4Dの別証明を置き換えたという宣言ではない。077等の別 catalog IDを類推で追加しない。
- 局所平滑化の証明と、それから得られるすべての解析的帰結が同じ形式化済みであると無条件に主張しない。Lean の theorem名・範囲・対照する自然言語文を固定して検証台帳に記録する。

### 3.7 378 ETH の反証・#SAT

- ETH（固定 $k=3$ の SAT に $2^{o(n)}$ 時間算法がないという仮説）と SETH、NP完全性、$P$ vs $NP$、#SAT の正確計数を定義から区別する。$n$ は変数数、$m$ は節数、$L$ は符号化ビット長である。ETHを反証しても**多項式時間算法や $P=NP$ は従わない**。
- EOM378A は sparsification・定量的帰着で、$n$ の増加・節密度・指数定数を手計算する。多項式時間帰着だけでは $2^{o(n)}$ を他の問題へ移植できないことを反例で扱う。EOM378B は #SAT、疎な parity 制約、局所補間の小例で exact counting の整数演算とビット計算量を追う。
- [原論文](https://github.com/openai/math/tree/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026) の主張は固定 $k\ge2$ のCNF exact counting を決定的・多項式空間で行い、一般 $m$ の時間を $(n+m)^{O_k(1)}2^{O_k(n\log\log n/\sqrt{\log n})}$、$m\le Dn$ の場合を $(n+m)^{O_{k,D}(1)}2^{O_{k,D}(n/\sqrt{\log n})}$ とする。定数の $k,D$ 依存を落とさない。
- [378 公式 Lean scope](https://github.com/openai/math/blob/main/lean/docs/378.md) で検証したのは、canonical encoding の長さ $L$ に対する $(L+1)^{O_k(1)}2^{O_k(n(\log\log n)^2/\sqrt{\log n})}$ 時間・多項式使用テープ領域の定理。**原論文のより鋭い指数や副次的帰結をすべてLean検証済みとしない**。両方の指数が $o(n)$ となる理由を極限から証明する。
- 2026年10月の OpenAI の発表・Anthropic の別算法公表と、第三者の人間による吟味・再実装・査読の完了を区別する。関連する回路下界は paper 由来の外部既知結果の仮定を明記し、原論文から自動的には出さない。

### 3.8 YM/QCD 4次元構成的量子場理論

標準理論の体系的な発展ルートは[MQFC全48講（I 30講・II 18講）](../plan_done/DREAM_THEATER_MATHEMATICAL_QFT_CONSTRUCTION_I_II_PLAN.md)を正本とする。EOMYMA↔MQFC19–23、EOMYMB↔MQFC3–12/22–23、EOMYMC↔MQFC13/25–29、EOMYM↔MQFC12/26/29–30、EOMQCDA/QCD↔MQFC44–48を対応づける。EOM268の有限サイズギャップ・一様下界とはMQFC12/25–26で論証の型を比較するが、スピン鎖の定理を4D YMへ移植しない。EOMは現行46講を維持し、MQFC全講を必修化しない。MQFC全48講の完成により、実在する定理・anchorを用いて標準理論の重複証明を避ける。存在・極限一意性・物理スペクトルの正のギャップは引き続き別の証明責務とする。

MQFCからの使用候補（EOM執筆時に各定理の仮定を再照合し、必要なものだけを使用する）：EOMYMA は [Wilson loopの不変性](../volumes/dream_thater/物理系/MQFC/MQFC19/index.md#thm-mqfc19-wilson-invariance)、EOMYMB は [OS再構成の十分条件](../volumes/dream_thater/物理系/MQFC/MQFC10/index.md#thm-mqfc10-os-reconstruction)、EOMYMC は [相関階層の共通部分列抽出](../volumes/dream_thater/物理系/MQFC/MQFC29/index.md#thm-mqfc29-hierarchy)、EOMYM は [一時刻のギャップ判定](../volumes/dream_thater/物理系/MQFC/MQFC30/index.md#thm-mqfc30-one-time-gap)、EOMQCDA/QCD は [異常と反項の障害](../volumes/dream_thater/物理系/MQFC/MQFC46/index.md#thm-mqfc46-obstruction)、EOM268系 は [一様ギャップの極限保存](../volumes/dream_thater/物理系/MQFC/MQFC26/index.md#thm-mqfc26-limit-gap)。MQFC48の[形式漸近係数とギャップの反例](../volumes/dream_thater/物理系/MQFC/MQFC48/index.md#prop-mqfc48-flat-gap)も比較に使う。

- **問題を四段階に分ける**：(1) 有限格子上の確率測度とゲージ不変観測量、(2) 格子間隔 $a\downarrow0$・無限体積の極限の存在、(3) Schwinger / Osterwalder–Schrader 公理から Wightman 場の再構成、(4) Hamiltonian の正の質量ギャップ。**(1)–(3) を主張しても (4) は従わない**。
- EOMYMA ではコンパクト単純 Lie 群 $G$、リンク変数 $U_e\in G$、plaquette $U_\square$、Wilson作用、Haar積分、局所ゲージ変換下の不変性を有限格子で直接計算する。正負符号・正規化・格子間隔・境界条件を示す。
- EOMYMB では Euclid相関関数、反射陽性の不等式、OS再構成とWightman公理の対応を自由スカラー場の有限例から導く。形式的Wick回転だけを公理証明と呼ばない。
- EOMYMC では Balaban に由来する構成的くりこみの発想、スケール分割・ゲージ固定・局所作用・一様評価・tightness / 極限抽出を学ぶ。超高難度の未展開補題を「標準的」として省略せず、具体的な再現可能例と外部原論文依存を分ける。
- EOMYM は [Clay の公式問題](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) と [2026-11-10 Yang–Mills group assessment](https://github.com/yang-mills-group/YM/blob/main/README.md) を比較する。同グループは10月28日提出版について4D Wilson格子から Wightman 公理を満たす相対論的場の構成を肯定的に評価したが、**無限体積極限の一意性・mass gap・Clayの問題全体の解決は評価していない**。同グループの Comparator・Lean の対象外事項や形式化の追加公理も確認する。
- EOMQCDA は非可換群のフェルミオン表現、Grassmann積分、fermion determinant、chirality と anomaly cancellation の有限模型を手で確かめ、pure YMにフェルミオンを加える際の新しい難しさを示す。EOMQCD は QCD と unified completion に関する OpenAI 発表を**pure YM の肯定的査定の延長として認定しない**。対応する公開原資料・別審査・正式な模型定義がない場合は未検証の研究目標として扱い、結論を証明済みとせず入出力と未解決箇所を示す。
- 教科書段階の確立した事実、研究 group の特定版評価、完全未公開の AI 主張の証拠水準を分離し、mass gap と confinement を同じ命題としない。

### 3.9 268/Haldane–Tasaki 量子スピン鎖のギャップ・SPT・一意性

- **有限鎖の対象**：スピン1の $3\times3$ 行列、$H_L=\sum_{j=1}^{L}\boldsymbol S_j\cdot\boldsymbol S_{j+1}$（周期鎖では $\boldsymbol S_{L+1}=\boldsymbol S_1$）、基底エネルギー $E_0(L)$ と次の異なる固有値 $E_1(L)$ の差 $\Delta_L$ を先に定義する。[周期鎖論文](https://github.com/openai/math/tree/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026) の **$S=1$、偶数長周期鎖の一様正ギャップ**と、AKLT模型の厳密に証明されたギャップは別定理である。全整数スピン・全境界条件の予想を一挙に解決したと読み替えない。
- **解析的証明と有限計算の分業**：EOM268B–C は transfer/thermal estimate、有限サイズの入力不等式、正の一様ギャップへの推論を **入力 → 中間不等式 → 定数 → 結論** の順に分解する。[周期鎖の再計算スクリプト](https://github.com/openai/math/tree/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/verification) は有限証明書の再計算が可能と説明されているが、本PLANでは**実行・独立検証済みと主張しない**。保持証明書の照合と独立再実行、解析的推論の点検は別の証拠欄とする。
- **開放鎖の別主張**：EOM268D は [境界場付き開放鎖の論文](https://github.com/openai/math/tree/main/preprints/A-boundary-field-gap-for-the-spin-one-Heisenberg-chain-September-24-2026) にある奇数長・端点磁場 $h=3/5$ の模型・一様ギャップ・境界選択状態を扱う。符号、境界場の方向、鎖長の偶奇、有限計算の範囲を周期鎖と混ぜず原論文の定理ごとに固定する。
- **SPTと条件付き定理**：EOM268E は田崎氏の [2025年PRL](https://doi.org/10.1103/PhysRevLett.134.076602) のギャップ等を仮定した非自明SPTの結論と、[twist指数・Ogata指数の同値性（arXiv:2609.34119）](https://arxiv.org/abs/2609.34119) を分離する。$U(1)\rtimes\mathbb Z_2$ の対称性、純粋・局所一意・ギャップ付き状態、局所twistと半鎖回転の定義域・誤差評価を定義してから定理文を述べる。異なる論文を組み合わせる場合は仮定を一点ずつ照合する。
- **無限鎖の射程**：EOM268 では田崎氏の [arXiv:2610.34330](https://arxiv.org/abs/2610.34330) がOpenAIの**解析機構と数値入力に依存して**主張する、無限 $S=1$ Heisenberg鎖と十分小さい $|D|$ の $J$–$D$ 模型における**並進不変基底状態の一意性**、周期鎖・端点場付き開放鎖の局所極限とその収束を追う。すべての非並進不変基底状態の一意性には拡張しない。
- **独立な読解の評価**：田崎氏の [2026-10-18解説](https://haltasaki.github.io/writings/AI/OpenAI_Haldane.html) は解析部分を連続時間版・離散時間版で解説する一方、計算機援用評価は独立には確認していないと明記する。数学者の読解・演算証明書・Lean kernel・査読付き出版は別々の証拠である。
- **完成時の証明責務**：小さな $L$ の行列・スペクトルを直接計算し、AKLTを具体例として示し、周期鎖と開放鎖の定理の仮定・不等式・量化・境界条件を同一表で照合する。計算機の補題を教材内で再現できなければ残る依存を記録し、SPT指数と無限鎖の一意性を自明な帰結としない。

### 3.10 Euler-BU：無外力の周期Euler方程式

- [原論文 arXiv:2611.26772](https://arxiv.org/abs/2611.26772) Theorem 1.1 は三次元トーラス上の奇な滑らかな発散零初期値からの最大古典解が有限時刻までに破綻し、速度勾配と渦度の時間積分が発散するという存在主張。全空間版、NSの粘性付き問題、弱解の非一意性とは異なる。Remark 1.2の原点以外の終端正則性は付随ノートの別証明である。
- Aでは線形背景流の波数・振幅ODEを代入から導き、横波条件と増幅を具体的行列で確認する。BではLagrange座標の変形勾配、局在・発散補正、線形化Eulerのendpoint問題、coercivityとHölder逆作用素を導入。両端条件で初期データを選ぶ機構を単なる初期値問題と混同しない。
- Cでは平均成分と振動成分の補正、有限展開・切断誤差・次の波の起動条件を同じ尺度台帳に載せ、収束する誤差列と増幅する渦度を区別する。最終講ではTheorem 7.1からPropositions 8.1/8.2、Corollary 8.3への推論を追い、コンパクトな時間区間での滑らかな収束、有限の集積時刻、渦度の時間積分発散の三つを別々に証明する。
- [著者のLeanリポジトリ](https://github.com/mcoiculescu/EulerBlowupPublic) は arXiv版の定理・引用関係を spine.json で対応づけ、標準3公理のみと報告する。凍結11月18日版とarXiv版の§2の変更、終端正則性の別形式化、BKM判定を使う紙面と渦度下界を直接使うLeanの相違を確認する。著者の報告を独立kernel再実行済みとはしない。[Taoの11月23日解説](https://terrytao.wordpress.com/2026/11/23/finite-time-singularity-formation-for-the-three-dimensional-euler-equations/)を波の増幅と多重尺度の補助読本とし、全文査読の代替にしない。

### 3.11 NS-BU：無外力Navier–Stokesと数値証明書

- [11月20日版の論文・Lean README](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md) は非零の回転込み周期的な自己相似profileの存在から、全空間の滑らかなコンパクト支持初期値での有界エネルギー大域滑らか解の不存在、周期初期値での大域滑らか周期解の不存在を得る条件付き形式定理を記載する。紙面の粘性1と任意の正粘性への換算、profileの減衰・微分・圧力の追加仮定、紙面の発散率・profileへの収束が形式statementにないことを照合する。
- AはNS6の尺度変換から後退自己相似変数を直接導き、時間周期性・回転・非零性、空間無限遠の境界条件、残差と線形化を具体例で確認する。Eulerの非粘性増幅をそのまま粘性付き方程式へ移せない理由を散逸項から示す。
- Bでは近似解の残差、線形作用素のcoercivity、非線形誤差の閉包と不動点の適用条件、区間演算の外向き丸め・有限セルごとの誤差上界を小模型で再現する。Appendix Bの15条件と7種のデータを個別に照合する。Theorem 7.1の紙面の滑らかな近接profileと形式化の弱profileを区別し、その後の正則化または直接breakdown経路を追う。
- [公開リポジトリ](https://github.com/tristanbuckmaster/navier-stokes) には約2270ファイルのLeanコードと79頁の論文があるが、論文のhashが指す証明書本体および128-bit Arb/FLINT区間演算による条件確認は収録されていない。11月20日のセル条件修正（重み、定数の零許容、調和成分の制限）を含む版は公開時未再ビルドと明記されている。よって Appendix B の条件充足を無条件に認定せず、証明書入手・hash照合・区間演算再実行・patched版ビルド・statement matchingをそれぞれゲートにする。
- NS8/8Aの9月の外力付きbreakdown、EOM376の停止問題帰着、今回の無外力breakdownを、領域、初期値、外力、粘性、解クラス、主張と証拠の表で対照する。Clay公式問題のA/B（無外力の大域滑らかさ）に対する反例の主張であることと、Clayの制度的認定を分ける。公開証明書がない間も条件付き推論と橋渡しの教材は設計可能だが、証明書の実在確認を省いて無条件の完成を宣言しない。

### 3.12 RH/GRH：形式証明の認証と数学的再構成

- [Lean FRO・Mathlib共同声明（11月21日）](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) はMathlib標準RH命題との一致・全体のコンパイル・複数kernelによる検査を認証した。[MIT Sutherlandの検証（11月23日23:45 UTC）](https://math.mit.edu/~drew/grh/) では5主要定理の標準3公理への依存、独立sandbox buildと同一export、複数kernel、lean4lean、およびcon-leche/con-ronの5定理のstatement比較が報告されている。別版lake comparatorの実行はその時点で継続中。共同声明のRHと独立検証のDirichlet GRHの範囲を区別する。
- [Rubinsteinの解説一覧](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) の11月22日v2は265頁で、主不等式(M)を13仮定へ還元するが、それらの無条件の証明は掲載していない。形式認証が自然言語による全補題の再構成を意味するわけではない。
- EOMRHは零点主張の正確な量化、標準RHとDirichlet GRHの差、仮定の追加で別命題になる例、Leanの公理・statement照合の小実験を中心にする。全Hecke・保型L関数へのGRHを直接証明したとしない。証明の算術機構と13仮定の詳細は[RHP全23講](DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md)を正本とし、EOMの完成条件に未実装RHP全講の完成を要求しない。Clayの認定は別欄に置く。
- [Taoの11月20日概観](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)に挙げられた三成果を同じ証拠台帳で比較する。原著者の数学的主張、著者の形式化、第三者の検証、自然言語の理解、査読・制度的認定のどの段階にあるかを講義時点で固定する。

### 3.13 VP/VNP：代数的計算複雑性理論とAIによる証明発見

- [Claude 2026-11-23 v1](https://hexagonmath.org/2611.00954v1) と [Lean artifact](https://github.com/anthropics/formal-math/tree/main/vp-vnp) を一次資料とする。全標数共通の正定数 c、標数ごとの閾値 m₀、任意の体のゲート数下界を正確に量化する。標数2ではpermanent=determinantでありHCを用いる。下界は超多項式・準多項式型で、指数下界やP≠NPではない。
- EOMVPAでは定義と下界の意味、EOMVPBではpriceからCAT(0)、flat/contracting分岐と両下界の結合、EOMVPではexact/border・全標数・5 theoremのstatement matchingとP vs NPの非含意を扱う。flatとcontractingは排他的と証明されていない。詳しい補題・演習は[VNP24講](../plan_done/DREAM_THEATER_VP_VNP_PROOF_STUDY_PLAN.md) と [99講ルート](DREAM_THEATER_VP_VNP_ROUTE_PLAN.md) を正本にし重複しない。
- 原論文はH.2(d,e)、I.1、J.3、N.4の完全な正しさについてLeanに依存する旨を明記。READMEは公開時点で数学者の確認がないと記載。著者報告の形式化・比較器の設定、独立再ビルド、数学者の検証、出版は別欄にする。本PLAN設計では再ビルド未実施。EOM378のETH反証の主張とVP/VNPおよびP/NPは別命題。

### 3.14 107/MMX：行列乗算指数の確定とテンソル幾何学

- 原論文の主張は任意の体上の形式的算術回路で $\omega_F=9/4$。上界（10月2日版と任意標数への拡張）と下界（11月24日版）を分離し、任意の $\varepsilon>0$ で $O_{F,\varepsilon}(n^{9/4+\varepsilon})$ と厳密な $O(n^{9/4})$ の存在を混同しない。
- EOM107Aでは2×2行列積と7積の恒等式を計算し、通常法の$n^3$、再帰指数$\log_2 7$、理論上限/下限を同じモデルで比較する。古典的な二次の定数倍rank下界は指数が2を超えることを意味しない。
- EOM107B–Cでは独立した3辺と共有ラベルのpriceを計算し、Euclidの比2とtripodの臨界比$6/(8/3)$の差を確認する。これだけで下界を証明したことにはならない。球面テンソル、同期、sorting/lookup、arity集中と圧縮、独立リスト下界の依存をMMXで追う。論文のbit tensor network下界を通常RAMの重複判定下界と混同しない。
- MMXでは同日版のEuclidean geometry・Circuit lower boundsの関連補題を明示して再構成する。VNPの既存基礎を共有するが、AnthropicのVP/VNP論文とOpenAIの関連論文を同一証明としない。既存TSP等を重複講義しない。
- EOM107は有限サイズの非スカラー乗算/除算ゲート下界$\lceil n^{9/4}/2\rceil$、幾何的border rank下界$n^{9/4}$、漸近rankの等式、tight tensor予想への反例を区別する。原論文の長方形の帰結 $1/2\le\alpha_F\le2/3$ とLean scope 107のより強い $\alpha_F=1/2$・長方形指数公式は別に照合する。論文の除算ありモデルとLeanの除算なしモデルを分ける。
- 著者の形式化公開は独立検証完了とは別。Lean再実行・全公理監査・専門家による独立検証は本設計では未実施。定数、メモリ、数値安定性、GPU実測、一般のbit complexity、P vs NP、RSIをこの定理から直接結論しない。

### 関連研究の独立発展ルート：代数的量子重力

2026-11-25 UTC提出の [arXiv:2611.34924v1](https://arxiv.org/abs/2611.34924v1) は [AQG I・II（全48講）](../plan_done/DREAM_THEATER_ALGEBRAIC_QUANTUM_GRAVITY_I_II_PLAN.md) で光的境界の古典理論から研究上の主張まで体系的に扱う。量子重力の非摂動的構成とMQFC/EOMYMのYang–Mills構成を区別する。EOMの46講には追加せず、独立検証未完了の研究として参照する。

## 4. EOM各章の統一フォーマットと検証状態

各講は次を基本形とする。family の前段講と後段講で不要に重複させない。

1. 既存 canonical 講義でできること、残る問い、必要な新しい道具。
2. 主要定義を通常文で先に導入し、その条件を直接例で確認する。formal statement の使用語を後出しにしない。
3. 原論文の版・定理番号・基準日を固定した exact statement（仮定・量化・結論）。
4. 主要補題ごとの **入力 → 中間式・証明機構 → 結論 → 利用先** の proof ledger。既出結果を使う箇所から実在 stable anchor へリンクする。
5. **announced claim / manuscript・proof artifact / Lean 形式化と対象 theorem / 独立人間査読 / 査読付き出版 / 賞・制度的認定** の6軸を、出典・確認日・未確認事項とともに記録する。
6. 研究の骨格だけで済ませた箇所と、本文・詳細解答で出発点から証明した範囲を明示する。
7. 理由付き例外がなければ Level A 4題・B 3題・C 1題以上。定義、仮定の効き方、誤った推論への反例、計算、statement 読解を練習する。題数の水増しはしない。
8. なぜその主張から別の大問題の解決は導けないか、どの仮定を落とせないかを明示する。

同一担当者の別観点再読を第三者独立査読と呼ばない。AIによる生成、Lean kernel の検証、数学者の独立再検討、査読誌への掲載、賞の認定は異なる証拠である。原論文に疑義が残れば**未確認**とし、後続章の前提には無条件で採用しない。

## 5. 校正した参照資料

標準書は教育上の前提と章割りの確認に用い、2026年の claim は研究原論文・形式化 catalogue を一次資料とする。文献内容を転載しない。

### 標準教科書

- Andrew J. Majda and Andrea L. Bertozzi, *Vorticity and Incompressible Flow* (Cambridge University Press, 2002): Eulerの渦度・Lagrange座標・局所存在と特異点判定の入口。EOMEULERA/Bの準備。
- Pierre-Gilles Lemarié-Rieusset, *The Navier–Stokes Problem in the 21st Century* (CRC Press, 2016): 弱解・臨界空間・正則性・自己相似性の既知部分。EOMNSBUAの準備。
- Ramon E. Moore, R. Baker Kearfott and Michael J. Cloud, *Introduction to Interval Analysis* (SIAM, 2009): 区間包含・丸め・検証付き数値計算の小例。EOMNSBUBで証明書と近似値を区別するための入口。

- Pertti Mattila, [Geometry of Sets and Measures in Euclidean Spaces](https://www.cambridge.org/core/books/geometry-of-sets-and-measures-in-euclidean-spaces/3E3DDE579ABAEEC863B8964D68DCC72F): Hausdorff測度、energy、射影、rectifiability。GMT科目の入口と停止線。
- Pertti Mattila, [Fourier Analysis and Hausdorff Dimension](https://www.cambridge.org/core/books/fourier-analysis-and-hausdorff-dimension/78A25BED2C6E4F9B911971305DC928B0): Fourier、energy、次元・射影の連結。
- Yuri Matiyasevich, [Hilbert's 10th Problem](https://mitpress.mit.edu/9780262132954/hilberts-10th-problem/): 整数上の非決定可能性。$\mathbb Q$ 上の新主張とは分離。
- Michael Sipser, [Introduction to the Theory of Computation](https://math.mit.edu/~sipser/book/): Turing機械、停止問題、帰着（CMP正本）。
- Dmitry Panchenko, [The Sherrington–Kirkpatrick Model](https://link.springer.com/book/10.1007/978-1-4614-6289-7): dense模型との比較。
- Marc Mézard and Andrea Montanari, [Information, Physics, and Computation](https://academic.oup.com/book/6337): cavity、BP、1RSB。
- Christopher D. Sogge, [Fourier Integrals in Classical Analysis, 2nd ed.](https://www.cambridge.org/core/books/fourier-integrals-in-classical-analysis/B6564D013B4F3C1897BCC052096EE462): 半波作用素、Fourier積分作用素、local smoothing（とくに第4・8章）。079A–Cで導入する中間命題の教科書基準。
- Elias M. Stein, [Harmonic Analysis: Real-Variable Methods, Orthogonality, and Oscillatory Integrals](https://press.princeton.edu/books/hardcover/9780691032160/harmonic-analysis): 振動積分・Fourier積分作用素・曲率と最大作用素の接続。HA11/GMT36の後段を補う。
- Sanjeev Arora and Boaz Barak, [Computational Complexity: A Modern Approach](https://www.cambridge.org/core/books/abs/computational-complexity/about-this-book/2CBF20D317C390A2D465CBD75E557B49): 計算量クラス、NP完全性、帰着とアルゴリズムの時間解析。CMPの計算可能性から378へ移るための標準書。
- Marek Cygan et al., [Parameterized Algorithms](https://link.springer.com/book/10.1007/978-3-319-21275-3): ETH型の条件付き下界、sparsification、パラメータ付き・細粒度の帰着。378Aの停止線。
- István Montvay and Gernot Münster, [Quantum Fields on a Lattice](https://www.cambridge.org/core/books/quantum-fields-on-a-lattice/4401A88CD232B0AEF1409BF6B260883A): 有限格子の gauge fields、Wilson作用、格子QCD。EOMYMA/QCDA の直接例。
- Hal Tasaki, [Physics and Mathematics of Quantum Many-Body Systems](https://haltasaki.github.io/books/pmqmbs/index.html): 有限量子スピン鎖・Haldane/AKLT現象・熱力学極限・SPTへの橋渡し。EOM268A/Eの標準書であり2026年の証明の検証書ではない。
- James Glimm and Arthur Jaffe, [Quantum Physics: A Functional Integral Point of View](https://link.springer.com/book/10.1007/978-1-4612-4728-9): 構成的量子場理論、反射陽性、極限と相関関数。EOMYMB/C の基礎（4D YM の完成証明書と混同しない）。
- Arthur Jaffe and Edward Witten, [Yang–Mills Existence and Mass Gap: Official Problem Description](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf): 存在と正の質量ギャップの同時要請、証拠水準の比較。

- 107/MMXの標準書は[MMX計画第5節](../plan_done/DREAM_THEATER_MATRIX_MULTIPLICATION_EXPONENT_PROOF_STUDY_PLAN.md#5-市販教科書公開テキストによる校正基準)に集約。Bürgisser–Clausen–Shokrollahi、Landsberg、Wigderson–Zuiddam、Bridson–Haefliger、Knuthの公開目次・テキストを章割りの基準にした。新規定理の証拠は2026年一次資料に分ける。

### 2026年原資料

- Euler-BU: [arXiv原論文](https://arxiv.org/abs/2611.26772)、[著者のLean・spine対応](https://github.com/mcoiculescu/EulerBlowupPublic)、[Tao 11月23日解説](https://terrytao.wordpress.com/2026/11/23/finite-time-singularity-formation-for-the-three-dimensional-euler-equations/)。
- NS-BU: [11月20日論文・Lean・検証範囲](https://github.com/tristanbuckmaster/navier-stokes)、[形式statementと原論文の対応](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md)。
- RH/GRH: [原著者の告知](https://alpo.ge/remark.pdf)、[Lean/Mathlib共同声明](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)、[Waterloo解説・検証](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)、[MIT独立検証](https://math.mit.edu/~drew/grh/)、[Clay公式問題](https://www.claymath.org/millennium/Riemann-Hypothesis/)。

- OpenAI, [mathematics release / catalogue / verification history](https://github.com/openai/math): familyとmanuscriptの区別、Lean artefact、更新履歴。公開元も未形式化成果に問題があり得ると明記する。
- 074: [3D Kakeya maximal](https://github.com/openai/math/tree/main/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026) / [4D Hausdorff dimension](https://github.com/openai/math/tree/main/preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026)。
- 017: [無理数度原論文](https://github.com/openai/math/tree/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026) / [Lean scope](https://github.com/openai/math/blob/main/lean/docs/017.md)。
- 004: [Hilbert's tenth problem over the rational numbers](https://github.com/openai/math/tree/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026)。
- 376: [Lean scope と関連 manuscript](https://github.com/openai/math/blob/main/lean/docs/376.md)。
- 268/Haldane–Tasaki: [偶数長周期スピン1 Haldane gap論文](https://github.com/openai/math/tree/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026) / [境界場付き開放鎖ギャップ論文](https://github.com/openai/math/tree/main/preprints/A-boundary-field-gap-for-the-spin-one-Heisenberg-chain-September-24-2026) / [周期鎖のfinite verification手順](https://github.com/openai/math/blob/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/verification/computations/README.md) / [田崎氏の2026-10-18解析的解説](https://haltasaki.github.io/writings/AI/OpenAI_Haldane.html) / [田崎氏の2025年条件付きSPT定理（PRL）](https://doi.org/10.1103/PhysRevLett.134.076602) / [指数同値性（2026-09、arXiv:2609.34119）](https://arxiv.org/abs/2609.34119) / [並進不変基底状態の一意性（2026-10、arXiv:2610.34330）](https://arxiv.org/abs/2610.34330)。
- 221: [Mézard–Parisi 原論文](https://github.com/openai/math/tree/main/preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026) / [Lean scope](https://github.com/openai/math/blob/main/lean/docs/221.md)。
- 079: [local smoothing 原論文](https://github.com/openai/math/tree/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026) / [Lean scope](https://github.com/openai/math/blob/main/lean/docs/079.md) / [2026-10-26 release history](https://github.com/openai/math/blob/main/history.md)。074の2026年9月論文とは別。
- 378: [ETH反証 原論文](https://github.com/openai/math/tree/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026) / [Lean scope](https://github.com/openai/math/blob/main/lean/docs/378.md) / [10月26日公式説明](https://openai.com/index/building-scientific-understanding-with-academic-communities/)。
- YM/QCD: [OpenAI 10月26日発表](https://openai.com/index/building-scientific-understanding-with-academic-communities/) / [Yang–Mills group 現行資料](https://github.com/yang-mills-group/YM)（10月28日提出版に対する11月10日付 first assessment、改訂提出版は別扱い） / [Clay 公式問題](https://www.claymath.org/millennium/yang-mills-the-maths-gap/)。QCDと統一模型はpure YM査定から外挿しない。

追加3群とYM再照合の資料確認基準日は **2026-11-24 JST**（既存群の前回確認は2026-11-19、従来5 familyの記述の起点は2026-11-09、追加3件の前回構成は2026-11-18）。この一覧は全14 family の査読付き出版・証明完了認定ではない。Yang–Mills group の2026-11-10 assessment は明示した版の**限定的な独立評価**であり、他の family やQCDの検証完了を意味しない。本文執筆時は原論文・提出版のSHA・対象 theorem と形式化・評価範囲を再点検する。

- VP/VNP: [Claude v1](https://hexagonmath.org/2611.00954v1) / [paper・Lean](https://github.com/anthropics/formal-math/tree/main/vp-vnp) / [Statement](https://github.com/anthropics/formal-math/blob/main/vp-vnp/Statement.lean) / [Comparator](https://github.com/anthropics/formal-math/blob/main/vp-vnp/comparator.json)。標準書は[関連6系列](DREAM_THEATER_VP_VNP_ROUTE_PLAN.md)に集約。

- 107/MMX: [11月24日下界論文](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026) / [同日Euclidean geometry](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) / [同日Circuit lower bounds](https://github.com/openai/math/tree/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026) / [Lean scope 107](https://github.com/openai/math/blob/main/lean/docs/107.md) / [形式化](https://github.com/openai/math/blob/main/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean)。2026-11-25に主論文のLaTeX構成・導入・下界の論理・帰結・参考文献、関連論文の構成とLean statementを確認。独立再ビルド・全証明監査は未実施。

## 6. 完成条件

- [ ] EOM107A/B/C/107の4講はMMX32講の正本を参照し、指数のinfimum、上界/下界、price、独立リスト下界、全体への特殊化、rankの種類、正方論文と長方形Lean scopeの差、実用上の停止線を検査する。

- [ ] EOMVPA/B/VPの3講はVNP系列の対応正本を参照し、算術回路下界とBoolean回路、特性2、形式的近似、Lean依存箇所、未検証範囲を区別する。

- [ ] EOM manifest に**46講**を順序・ID・prerequisite付きで登録し、実際に完成した章のみ completed とする。
- [ ] 各章の本文・chapter.yaml・knowledge.yaml と prerequisite・stable anchor が対応する。
- [ ] 全主要定義、主定理、核心の中間補題、演習と詳細解答が独習者に再構成可能な粒度にある。
- [ ] **14 family** で主張・証明 artifact・形式化・独立査読・出版・賞を混同せず、基準日と未確認事項を示す。
- [ ] 079A–B・378A–B・YMA–C・QCDA・268A/B/E の**橋渡し11講**で不足する基礎概念を導入し、QFT/AQFT・CMP・HA/GMT・SM等の既存成果は参照・重複抑制する。
- [ ] 079 と074のKakeya重複を解消し、restriction・Bochner–Riesz 等の指数・端点の差を原論文/Leanで照合する。
- [ ] 268A–E・268 の6講で周期鎖と境界場付き開放鎖のギャップ、田崎氏の条件付きSPT/指数同値性、無限鎖の**並進不変**一意性を区別し、証明書の再計算・解析的証明・第三者検証の証拠台帳を付ける。
- [ ] 378 の原論文とLeanで異なる時間指数を照合し、ETH反証とP vs NPを混同しない。
- [ ] 4D pure YMの存在・無限体積極限の一意性・正の質量ギャップ・QCD/統一模型を分離し、2026-11-10 assessmentを過大評価しない。
- [ ] GMT からの canonical prerequisite を満たし、Kakeya の集合版・次元版・最大作用素版とlocal smoothingの論理的帰結を混同しない。
- [ ] 今回確定した14 family の外へEOMを無制限に増やさず、独立した基礎科目は正規PLANで扱う。
- [ ] Euler-BUの4講で波の増幅、endpoint問題、残差・多重尺度、極限と特異点を分離し、紙面とLeanの対応・差を記録する。
- [ ] NS-BUの3講でprofileからbreakdownへの条件付き推論を追い、数値証明書本体・区間演算・patched版ビルドの確認状況を分ける。未公開入力を既証明扱いしない。
- [ ] RH/GRHの横断1講で形式認証と自然言語証明の射程を比較し、RHPへの導線を維持する。RHPの23講を重複実装しない。
- [ ] DREAM THEATER の変更区分別査読、concept / knowledge / exercise / KaTeX / formal statement / Pages link 検証と公開導線を完了する。
- [ ] 未実装章を公開目次へ先行登録せず、PLAN を重複配置しない。

**講義設計の確定、研究成果の数学的検証完了、教材本文の完成は別の状態である。**

## 7. 268/Haldane–Tasaki の採択根拠と実装順序（2026-11-19）

**採択状態: planned / 正式採択。** EOM268A–E・EOM268の **6講**を第16–21講に追加し、全9 family・31講とした。第268群はOpenAIの2つのギャップ論文のカタログIDであり、田崎氏の論文はこの科目で接続して扱う**別著者・別論文**である。科目の正式採択は各主張の独立検証完了を意味しない。

| 設計上の柱 | 参照する研究資料 | 講義上の責務 |
| --- | --- | --- |
| 基礎から周期ギャップまで | [The periodic spin-one Haldane gap](https://github.com/openai/math/tree/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026)、[田崎氏の解析的解説](https://haltasaki.github.io/writings/AI/OpenAI_Haldane.html) | EOM268A–Cで有限スピン鎖、解析的転送機構、計算証明書・一様下界を順に学ぶ |
| 境界場によるギャップとSPT | [A boundary-field gap](https://github.com/openai/math/tree/main/preprints/A-boundary-field-gap-for-the-spin-one-Heisenberg-chain-September-24-2026)、[2025年PRL](https://doi.org/10.1103/PhysRevLett.134.076602)、[2026年指数同値性](https://arxiv.org/abs/2609.34119) | EOM268D–Eで奇数長開放鎖と境界条件、条件付きSPT結果、twist/Ogataの対応を分けて扱う |
| 無限鎖の一意性・安定性 | [2026年の無限鎖論文](https://arxiv.org/abs/2610.34330) | EOM268で並進不変性、局所極限、$J$–$D$摂動の仮定を証明責務として検査 |

### 7.1 順序と接続方針

EOM268Aの線形代数・量子スピン行列の直接計算を出発点とし、268Bで有限温度・転送作用素の議論を導入する。268Cの**偶数長周期鎖**と268Dの**奇数長端点場付き開放鎖**は同じ結果の言い換えではない。268EでSPT指数の定義・対称性・局所一意性を導入してから田崎氏の2025年および2026年の定理を比較する。最後の268は無限鎖・異方性を扱い、未確認の数値的仮定への依存を保持する。

- 既存QFT/SM/SG/AQFT等の正本は**名称だけで履修済みと判定せず**、系列manifestと本文のtheorem/knowledgeを着手時に突き合わせる。EOM268A/B/Eの専門語がその利用位置より前に導入されていないなら、直接の例・補題・演習として橋渡しする。
- 計算機援用部分は [周期鎖 verification](https://github.com/openai/math/blob/main/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/verification/computations/README.md) と [境界場論文 verification](https://github.com/openai/math/tree/main/preprints/A-boundary-field-gap-for-the-spin-one-Heisenberg-chain-September-24-2026/verification) のスクリプト・証明書・入出力・実行環境を記録する。**本PLAN更新では再実行していない**ので実行済み・独立検証済みの欄は空欄とし、本文執筆の査読単位で検証する。
- 田崎氏は [2026-10-18のノート](https://haltasaki.github.io/writings/AI/OpenAI_Haldane.html) で解析的議論を二方式で読解したが、計算機援用評価の独立再検証は行っていないと述べている。SPT指標の非自明性と無限鎖の並進不変一意性を、数値的入力なしの独立証明へ勝手に格上げしない。

### 7.2 着手・完成の判定

今回行うのは**PLANへの正式採択・章割り・前提設計**までである。EOMの章本文・章別chapter.yaml/knowledge.yaml・manifest・公開導線は未着手として扱い、最初の実装単位で plans_progress に移してEOM系列を当時の31講で登録する設計だった（現行は第1節の46講を登録する）。講義内では定理・証明の全依存、有限計算の再現条件、場合分けされた基底状態の一意性の量化を検査する。原論文の評価に疑義が残る場合は明記し、教材で無条件の既知定理にしない。

この採択時点の資料確認基準日: **2026-11-19**。268はOpenAIカタログの結果IDであり、講数ではない。
