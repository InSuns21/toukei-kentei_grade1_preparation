# DREAM THEATER 拡張Riemann予想：OpenAI証明の数学的再構成 I–X

構成確定日: 2026-12-15 JST
状態: 設計確定・未着手
系列予約ID: ERH（着手時に実在章ID・系列IDを再照合）
講数: **全60講（ERH1–ERH60）**

## 1. 中心問いと到達点

数体のDedekindゼータ関数に臨界線外の零点を仮定すると、なぜFrobenius類別の素数過剰が生じ、テンソルのアデール比較・有限体での読み出し・整数回路の構成が矛盾を導くのか。OpenAIの2026-12-11付原稿（12-12公開、145頁）を、定義・核心証明・例・演習を通じて再構成する。RHPはAlpöge–ClaudeのRH/Dirichlet GRH証明を所有し、ATGは幾何汎関数とアデール比較の一般理論を所有する。ERHはその応用に特有の証明を所有する。

対象は任意の数体の開臨界帯のERH、RH、原始Dirichlet指標のGRH、有限位数Hecke L関数の帯内正則性と零点位置、有限Galois群の複素有限次元表現のArtin L関数の帯内の零点・極の位置。有限個のEuler因子除去の扱いはchallengeに合わせる。Artinの臨界線上の極の排除、一般保型L関数のGRH、自然言語論文の全結果の形式化は主張しない。Appendix Aの短区間の帰結は別に証明責務を持たせる。

## 2. 履修順・canonical ownership

- [RHP全56講](../plans_progress/DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md)の完了をERHの必修前提にしない。RHP1–4の解析的還元等から実在する必要結果を参照し、ERH60で両経路を比較する。既存RHPの五残存責務をERHの形式検証で解消済みにしない。
- ANF（数体・分解群・Frobenius・類体論・アデール）、ANT（ゼータ関数・明示公式・素数定理）、FLD、LA、CA、AG/CYC、必要な有限体・表現論・p進解析を再利用する。ERH1–13はATGと並行履修できる。具体的な最小直接前提・anchorは実装前に実本文、chapter.yaml、knowledge.yamlで確定し、存在しない章を登録しない。特に有限位数Hecke、Artin誘導、Dworkの付値証明に不足する前提は当該講で使用前に補う。
- [ATG1–76](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_GEOMETRY_PLAN.md)のうちTSP/MMX由来の配置汎関数（ATG1–4）、二誤差・移送（ATG7–29の必要結果）、可換コード（ATG31）、アデール比較（ATG33–40）をERH14–18及び後続で使用する。ATG41–76のHodge・周期比較、SCHは必修にしない。ERH16が総虚体から全数体・共通Hへの拡張、ERH17が剰余体のJを担当し、ATG40の一般比較定理とは区別する。ATG31のcut公式はERH24で実際に使用する。未実装のATG/NPCG等が必要な講は先に必要依存を完成させる。
- ERH19–25は証明の契約と読み出しを定め、ERH26–41はUを閉じる。ERH42–45はLの組立てを先に理解し、桁定理の核心はERH46–55で証明する。後続の定理は予告と条件付き使用に限定し、未証明定理を既習として使わない。ERH56はU/L双方の確定後に実施。ERH57–59は56の帰結、ERH60はRHPの比較に必要な章が完成してから総合監査する。

12/19再設計：ERHは12/12公開のfamily 384を固定して全60講を維持する。後発の一般理論[ATX](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_SPECTRAL_HEIGHT_EXTENSION_PLAN.md)はこの版の必須入力ではなく、AHL等で使用する。ERH58は臨界線上の極の排除を担当しない。ERH60の比較対象はRHPの必要章（RHP52・56等）でありAHL完成を要求しない。

## 3. 講義構成

各行は章の中心問い・原典箇所・証明責務。講数は証明粒度に応じ理由付き改訂可。単なる原稿の節の翻訳・要約にしない。

### I 古典的模型と目標（§§1–2）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH1 | 五命題の定義と包含・停止線 | §1・family 384 | Dedekindゼータの解析接続の一意性、臨界帯、Dirichlet/Hecke/Artinの違い。二次体と有理数で因数分解を確かめる。 |
| ERH2 | 一つの整数と全ての素数 | §2.1 | Vandermonde、Smith標準形、Hadamard、Fermat合同による列置換。床関数の損失まで計算。 |
| ERH3 | 有限体上の曲線とStepanov–Bombieri | §§1.2,2.2 | 零点・極の次数、Frobeniusグラフ、重複度の利得。既存AG・CYCの該当結果を用い、曲線の議論を数体に直輸入しない。 |
| ERH4 | 証明の全体像と三つの命題 | §§2–5 | P（素数過剰）・U（算術上界）・L（幾何構成）の論理型、H/Jの違い、仮定と構成の同一性を簡単なモデルで確認。 |

### II 解析的還元 P（§3）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH5 | 正規閉包とHeilbronn指標 | §3.1–3.2 | Artinの誘導・制限、零点次数の指標、Galois上体への零点移行。Aramata–Brauerとの関係。 |
| ERH6 | Frobenius類・局所次数の重み | §3.1 | 軌道安定化群、逆元の向き、局所次数の総和と共役類の元の個数の逆数。非可換群の具体例。 |
| ERH7 | 巡回制限と明示公式 | §3.2 | Hecke対数微分、素数冪、Mellin変換、留数と零点次数の集約。 |
| ERH8 | Gaussian平滑化と零点の選択 | §3.3 | 実部と虚部の競合、切断尾部、一様評価、実零点と非実零点の区別。 |
| ERH9 | 正の過剰を持つ共役類 | §3.3・Proposition 3.4 | 符号、複素共役、全類の和、非自明指標の直交性。零点が相殺される場合を扱う。 |
| ERH10 | 複数の拡大率と共通基本領域 | §3.4 | 対数座標の周期化、選択と乱択の役割、帯の重複・切断・端点。 |
| ERH11 | 正則データと過剰補題 | Theorem 3.1・Definition 3.2・Lemma 3.3 | q固定、m=q^u、a=1/2−δ、ξ=δ/1000、L°・L・高帯の量化と一様性。 |
| ERH12 | 平均化による逆方向 | §3.5 | 重み付き積分と平均、必要十分性の範囲、PNTと平方根尺度の相違。 |
| ERH13 | 主素イデアルと有界高さの桁代表 | §3.6 | 完全分解する主素数qの選択、単数格子、全埋込みの幅、q個の剰余代表。 |

### III 配置テンソルと積公式（§4）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH14 | 中心付きラベルテンソル | §4.1 | 共有ラベル・コピー・配置・原点、表から配列への写像。TSP/ATGの一般理論を再利用。 |
| ERH15 | 幾何汎関数 H と局所汎関数 | §4.2 | 幅Wと対数規格化、直和・積・収縮、非零テンソルの定義域、配置移動。 |
| ERH16 | 全数体に共通のアデール比較 | Theorem 4.2 | ATG40の総虚体比較を制限・有限交叉性・コンパクト性で全数体に移す。局所重み、上限、収束、Hの選択順。 |
| ERH17 | 剰余体上の J の構成 | Lemma 4.3 | 有限素点の極限と剰余体への降下、比較不等式、HとJを同一データで固定。 |
| ERH18 | 同時配置の凸性と方向積分 | §4.5 | 支持関数、幅、Gaussian方向平均、配置の共同凸性。具体的三角配置で検算。 |

### IV 証明の契約と有限読み出し（§§5–6）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH19 | 出力当たりの増分 e(T) | §5.1 | 基準テンソル、追加出力、正規化、低帯費用の差し引き。 |
| ERH20 | 高さ・角度予算と許容族 | §5.2 | 高さの全埋込み評価、周波数と角度積分、mの指数の大小。 |
| ERH21 | 局所タグテスト・仮想スペクトル代数 | Definitions 5.2–5.3 | 多重度、マスク、許容条件、仮想代数と有限テンソルを区別。 |
| ERH22 | 上下界の正確な量化と矛盾 | Theorems 5.5–5.6・§5.4 | 共通H/J/regular data、Uのo(1)とLの正係数A−o(A)、しきい値の順序。証明責務は後続講で閉じる。 |
| ERH23 | コピーによる増分とReveal | §6.1・Lemma 6.1 | 増分の非負性、コピー位置、同じラベルの再使用。 |
| ERH24 | 加法共有・有限読み出し | §6.2・Theorem 6.3 | 全分解にわたる共有、零の基準値、可換コードのcut公式で規格化。 |
| ERH25 | 標数qでの周辺増分と知識則 | §§6.3–6.4 | marginal bound、零増分、Frobeniusでの復元を有限例で検算。 |

### V 対称代数の圧力とプローブ（§§7–8）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH26 | 有限セクターの圧力 | §7.1 | 次数付き対称代数、有限切断、sector comparisonと収束範囲。 |
| ERH27 | 係数・冪・tapの規則 | §§7.2–7.3 | 冪と係数の操作、独立変数への比較、universal increment。 |
| ERH28 | Bose測度と鋭い放射方向評価 | §7.4 | 重み、積分・和交換、尺度変更とsharp radial bound。 |
| ERH29 | Bose圧力公式と押出し | §7.5 | 対称代数の生成関数、extrusion、scalar pressureの規格化。 |
| ERH30 | マスクと分解による読み出し | §7.6・Mask theorem | マスクの可測性・増分・分解、零基準値と費用。 |
| ERH31 | 帯からのFrobenius読み出し | §7.7 | 有限体の冪写像、帯に入る周波数、標数依存性。 |
| ERH32 | 放射プローブと深さ | §8 | probe rules、圧力から増分への変換、有限テンソルとの比較。 |

### VI 算術上界 U（§§9–12）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH33 | Dwork分裂関数と係数付値 | §9・Theorem 9.2の入力 | π_p^(p−1)=−p、係数の付値下界 j(p−1)/p²、収束・整数性・重みを再計算。 |
| ERH34 | Frobeniusタグの証明書 | Definition 9.1・§9.2 | h(z)^p≡z、タグ多重度、局所規格化と全ての許容局所汎関数の評価。 |
| ERH35 | 積のタグ圧力不等式 | Theorem 9.2・§§9.3–9.4 | paired rows、積のタグ加算、任意マスクへの比較、誤差の累積。 |
| ERH36 | 仮想代数から有限証明書への移送 | §10 | 失敗集合と有限cut、反例列・極限代数、積則を保つ条件。 |
| ERH37 | セクター次数とactivation | §11・Theorem 11.2 | 次数とマスク、利得が高さを超える際の圧力増分、定数の符号。 |
| ERH38 | 低センサーと角度費用 | §12.1 | 低帯のタグ・センサー配置と費用、均一な小項の証明。 |
| ERH39 | 高センサーと素数過剰の利用 | §12.2 | 過剰の全拡大率での使用、局所和・無限素点の上界とmのスケール。 |
| ERH40 | 二段階補間による厳密な値の回復 | §12.3 | Vandermonde補間、剰余と実値の復元、Frobenius冪、分母・周波数の費用。 |
| ERH41 | 全深度のタグテストと上界閉包 | §12.4・Theorem 5.5 | 深度・予算の可変範囲、正則データ上でe(T)≤o(1)を再導出。 |

### VII 幾何構成 L の組立て（§§13–14）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH42 | 桁の二つの役割と精度 | §§13.1–13.2 | 全埋込みの代表とF_qでの情報、読出しプロファイル、m冪と桁数。 |
| ERH43 | 桁生成時のH/J増分 | §13.3・Theorem 13.2 | Full digit circuitの契約、増分の独立性、低桁・高桁の差。証明をVIII–IXへ分解。 |
| ERH44 | 差の共有と繰上がりの三角構造 | §§14.1–14.2 | 同じタグの保存、桁の復号順、繰上がりと剰余の非線形性。 |
| ERH45 | 共有項の相殺と組立て評価 | §§14.3–14.4・Proposition 14.3 | 三種の精度、o(nA)・角度予算、A=floor√log mを選び下界を組み立てる。 |

### VIII 反射・フィルタ付き冪（§§15–18）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH46 | 整数格子での方向分割 | §15 | exact split、角度分割誤差、高桁のseed条件。 |
| ERH47 | スペクトル幾何と片側制御 | §§16.1–16.2 | flat、同時評価、controlled vectors、射影と規格化。 |
| ERH48 | 制御された置換の鏡映下界 | Theorem 16.1・§§16.3–16.4 | twist、wire witness、二つのpageのunfold、増分と置換数の対応。 |
| ERH49 | 角度制限された冪とフィルタ回路 | Theorem 17.1・§17 | 角度、パラメータ、filtered gate、seedと初期境界。 |
| ERH50 | フィルタの伝播と深度移送 | §§18.1–18.2 | 差商、深度、近似と極限順序、下界の伝播。 |
| ERH51 | 上側錐の同時飽和と接線局在化 | §§18.2–18.3 | joint saturation、接線への局在化、全方向で使える範囲。 |

### IX 高桁回路（§§19–20）

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH52 | 角変位による順序付き因数分解 | §§19.1–19.2 | 多重度、偏極、傾き窓、ordered factorizationと一スロット相殺。 |
| ERH53 | ビット積の恒等式と窓回路 | §§19.3–19.4 | bit identity、window circuits、有限体での具体計算と符号。 |
| ERH54 | 角度時計と高桁の整数回路 | §§20.1–20.4・Theorem 20.1 | 時計、二進低信号、補正項、整数実現、全埋込みの評価。 |
| ERH55 | タグ比較・速度・補正の増分保存 | §§20.5–20.7 | 二計算の比較、速度と多重度、補正除去とpadding、桁定理への戻り。 |

### X 結論と適用範囲

| ID | 主題 | 原稿対応 | 証明・学習責務 |
|---|---|---|---|
| ERH56 | 同一データによるERHの閉包 | §20最終節・Theorems 5.5–5.6 | P/U/Lの全依存と共通H/J、Δ>0とA→∞、正規閉包から任意数体に戻す。 |
| ERH57 | RH・原始Dirichlet GRH・Hecke L関数 | §1の帰結・family 384 | 有理数・円分体、類体論と有限位数Hecke、原始性、有限Euler因子除去、正則性。 |
| ERH58 | Artin L関数の零点と極 | §1の帰結・HeckeArtin challenge | Brauer誘導の整数係数と有理型接続、臨界帯外ではなく帯内の臨界線外の除外。Artin正則性予想は別。 |
| ERH59 | 短区間のChebotarev型帰結 | Appendix A | Mellin変換・零点数・判別式と次数依存、degree-one素点、hの条件。family 384の五命題との検証範囲を区別。 |
| ERH60 | 二つの証明・形式命題・全責務の総合監査 | 全20節・Appendix A・RHP・family 384 | P/U/LとRHPのA/B/Cの対応と非同一性、章別原文/Lean/外部定理、仮定・定数・非形式化結果の台帳、残課題を分類。 |

## 4. 原典と文献

一次資料の固定版は 0a7d702ba75db81ba09de7600adeefcd637588c1。原稿のLaTeX目次・主要定理・正則データ・積公式・最終上界と下界を設計時に確認。全証明を独立再計算したわけではない。

- [ERH原稿（PDF・LaTeX）](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026)、[main.tex](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex)。
- [family 384形式化範囲](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md)、[ExtendedRiemannHypothesis challenge](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean)、[HeckeArtin challenge](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/HeckeArtin.lean)。解答入口 OAI.NumberTheory.ExtendedRiemannHypothesis.FormalConjectures。各講で原文ラベル・Lean定理名・依存公理を台帳に結ぶ。family 382の形式化範囲と混同しない。
- [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) と [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026) は一般理論の原典。後者 Section A1 Theorem A.1(1)–(3) がERH Theorem 4.2の入力。
- [Rubinstein監修の講読ガイド v1.1（12/14）](https://www.math.uwaterloo.ca/~mrubinst/openai_erh/)：P/U/L・整数模型・局所付値・補間・桁の可視化。AI補助の講読草案であり原典の代替ではない。
- [Sutherland（MIT）](https://math.mit.edu/~drew/erh/) と [Rubinstein（Waterloo）](https://mrubinst.github.io/openai-erh-lean-check/) の12/12独立検証。前者はLean v4.34.1、Mathlib d13f23b7、1081依存module・199784行、後者1083module（計数対象の違いを混同しない）。両challengeの五定理を標準3公理の依存・comparator・独立checker等で検証。Rubinsteinは命題の意味も人手で確認したと報告。教材担当者による再ビルド、自然言語証明全件の人手査読は未実施。
- 原稿§1.1はAlpögeの12/7追加発表、Axiom Math・Liuの総実体/CM体に関する研究、OpenAIのQuasi-RHを記載する。先取権を主張せず、RHPの既存11月証明の対象と12月追加発表を区別。12/16のSutherland検証は[別プロジェクト14](https://math.mit.edu/~drew/alpoge-anon-claude/projects/14-l-function-zeros/)のArtin正則性・Dedekind商・ERHの命題を含む。これら及びLiu arXiv:2612.28560のFrobenius相関による二経路は別の[AHL計画](DREAM_THEATER_ARTIN_HOLOMORPHY_FROBENIUS_CORRELATIONS_PLAN.md)に委ねる。

標準文献（既存canonical講義の補強と原典の引用定理の確認に用いる。未閲覧の書籍本文を検証済みとしない）：

| 文献 | 使用範囲 |
|---|---|
| Neukirch, Algebraic Number Theory, Ch. VII §5; Marcus, Number Fields, Ch. VII | Dedekindゼータ・類体論・局所次数 |
| Davenport, Multiplicative Number Theory, 3rd ed.; Iwaniec–Kowalski, Analytic Number Theory | Euler積、明示公式、零点数、平滑化 |
| Lagarias–Odlyzko, Effective versions of the Chebotarev density theorem, §§4,9 | 巡回制限、短区間の基礎と差異 |
| Serre, Linear Representations of Finite Groups | 指標の誘導・制限・Brauer誘導 |
| Stepanov (1969); Bombieri, Counting points on curves over finite fields (1974) | 重複度・有限体曲線の原型 |
| Dwork, On the rationality of the zeta function of an algebraic variety (1960); Koblitz, p-adic Numbers, p-adic Analysis, and Zeta-Functions | 分裂関数・係数付値・p進収束 |
| Strassen, The asymptotic spectrum of tensors (1988); Landsberg, Tensors: Geometry and Applications | 幾何汎関数の既習部分と適用条件 |
| Bombieri–Gubler, Heights in Diophantine Geometry | 積公式・高さ・数体拡大での規格化 |

## 5. 証明責務の入口と検算

- 正則データ：a=1/2−δ、ξ=δ/1000、m=q^u ≍ X^a。指数の検算として (2+50ξ)a=1−2δ+25ξ−50ξδ<1、同様に60ξの場合も<1。これは角度費用の尺度整合を示すだけで、個々の費用評価の証明ではない。
- Frobenius類：|G|=d、η=h^{-1}、Cの大きさ|C|。指定元への共役の割合は|Z_G(η)|/d=1/|C|（該当類の場合）。類の密度|C|/dとの積は1/d。Lemma 3.3の主項(log q)/d、重み d_p log p、d_p=(p−1)/p²、過剰m^{-1+ξ}の対応をERH6/11/39で追う。固定qと移動するp、逆元、分岐除外を落とさない。
- アデール比較：非零整数テンソルの有限素点不足分の重み付き和が無限素点の対数ノルムで抑えられる。局所上限を評価するには全許容汎関数を抑える必要がある。Hは数体・λ・Tの前に固定し、Jは同じHと主素イデアルに関連するものを固定する。ATG40からの全数体拡張と収束はERH16–17で証明する。
- U/L：Uのe(T)≤o(1)は過剰ありの任意許容族、Lのe(T)≥(Δ log q/100)A−o(A)は過剰を仮定しない構成。Δ=(1/2)∫_2^3(1+t²)^{-3/2}dt=(3/√10−2/√5)/2>0、A=floor√log m→∞。同じデータで両式を比較して初めて矛盾。ERH41/55/56で誤差と量化を閉じる。
- 形式化の検証と原稿の補題単位の数学的再構成は別作業とする。有限Euler因子の零点・極、s=1と自明零点、Artinの臨界線上の極、Appendix Aの未形式化範囲を混同しない。

## 6. 完成条件

- [ ] 初回実装時にplans_progressへ移動しERH1–60のmanifestを初期化。公開目次には実装・査読済み章だけ登録。ATG・RHP・SCHの状態は個別に管理。
- [ ] 原文の全20節・Appendix A、主要定理・補題・引用定理の仮定・使用箇所・Leanとの対応を章別台帳化し、特にPの帯選択、Uの局所/大域評価・補間、Lの桁・鏡映・回路・誤差を同一データで再計算。
- [ ] 各講に動機、定義の直接例、核心証明、既習結果の実使用箇所リンク、原則A4/B3/C1以上の演習と詳細解答。区分Cの全件再計算と別観点再読を実施。
- [ ] 全5命題のchallengeと本文の意味、外部原典・規格化・公理依存を照合。未入手原典、未証明補題、未形式化帰結は明示して完了扱いしない。
- [ ] RHPとATGの必要結果・比較、章/knowledge/DAG・公開目次・KaTeX・CI・公開導線まで検証後にplan_doneへ移す。講義数は学習上必要な責務の追加・統合に応じて変更できる。
