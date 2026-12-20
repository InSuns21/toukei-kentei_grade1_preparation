# DREAM THEATER Riemann予想・Dirichlet GRH形式証明の数学的再構成（RHP1〜RHP56）

設計初版: 2026-11-23 JST / 文献更新: 2026-12-19 JST（12/13改訂を継承）（11/28までの資料に加え、Liu、Dehaye–Fröhlich、Holtz、RubinsteinとAdriazolaの12/11改訂稿）  
状態: **進行中・全56講（既存52講＋追加4講）**。RHP1〜56の予定講義を実装。進捗の正本は系列manifest。横断責務は残り、PLANはplans_progressに保持。  
系列ID: `RHP`。分類: 代数系／解析系を横断する数学研究講読。  
履修ルート: [岩澤理論・保型表現・RH研究ルート](../plans/DREAM_THEATER_IWASAWA_AUTOMORPHIC_RH_ROUTE_PLAN.md)。

## 1. 独立研究講読が必要な理由

2026年11月20日、Levent AlpögeはClaudeと発見したRH・Dirichlet L関数のGRHのLean形式証明を公開した。11月21日、Lean/Mathlib共同声明はRHの命題と形式証明を認証した。Michael Rubinstein（Waterloo）・Andrew Sutherland（MIT）の第三者検証もRHとDirichlet GRHを含む5つのLean定理の型・標準公理のみへの依存・kernel検査を報告する。一方、Rubinstein主導の解説は11月21日のv1（164頁）から11月22日のv2（265頁）へ拡充したが、主要不等式(M)の証明にはLeanから引用した入力が残り、人間が追える完全な数学的論文にはまだなっていない。v2は(M)を13個の仮定(H0)〜(H12)に還元し、構成対象・レムニスケートの具体例・外部定理の棚卸しを追加した。

11月24日版のJimmie Adriazolaによる287頁の再構成は、論理の骨組みを精密化し、Hecke非退化性・Bessel級数・共体積・Selmer窓の具体的な論証と未証明仮定を開示した。これらを独立の学修単位へ分割し、従来の23講を34講へ改訂する。自然言語論文を独立検証済みとはしない。

既存完成`ANT7/8`・`MF1〜8`・`EC`と、新規`ANF`（数体・類体論）・`IWA`（円分塔）・`AFR`（保型表現）を基盤として使う。`AFR23/24`は**解析的還元／検証状況の短い横断導入**に留め、長大な証明を二講で済ませたことにしない。本PLANは形式的正しさの事実を認めたうえで、数学的機構を**定義・仮定・核心計算・外部入力まで区別して紙上で再構成する**独立の研究講読である。

**定理のスコープ（11月20日公開の原版）:** 認証された定理は`RiemannHypothesis`とDirichlet指標のL関数のGRH（全法・原始／非原始を含む）。一般Hecke L関数、非可換／一般数体のDedekind ζ、全保型L関数のGRHやExtended RHをLeanが直接形式証明したとは主張しない。ただし**Abel数体のDedekind ζのRH**はDirichlet L関数の積分解からの論理的帰結なので、結果の数学的帰結と直接形式化した命題を明確に分ける。

## 2. 文献と検証：エビデンスの階層

| 資料 | 強み・使い方 | 検証状況の扱い |
|---|---|---|
| Levent Alpöge, 4-page `remark.pdf`（2026-11-20） | 発見過程・Stepanovの発想、CM、theta lift、Iwasawa塔の原著者説明 | 証明全文・詳細な補題の提示ではない |
| Lean・Mathlib共同声明（2026-11-21 13:55） | RHの正規Mathlib命題・形式証明の一致、複数kernelによる認証 | **形式的正しさを強く支持** |
| M. Rubinstein独立検証（2026-11-21） | 175,187 module、標準3公理、Lean replay・nanoda、5最終命題 | 形式的検証の再現可能な根拠 |
| A. Sutherland独立検証（2026-11-24 05:25 UTC更新） | 隔離ビルド、exportのバイト一致、nanoda・con-leche、lean4lean、con-ron等、Lean通常／paranoid kernel、Comparator v4.33.0 | v4.36.0のlake comparatorはこの時点で実行中。完了済検査と区別 |
| J. Adriazola, *The Alpöge Proof of the Riemann Hypothesis*（11/24版、287頁） | §2–18の解析的還元・算術的Stepanov法・7条件・theta鎖・Hecke損失・Bessel周期・高さ・twisted placesと最終組立て | §18.7に未閉鎖の内部仮定・外部文献適用が明記される。§17.4.3のK1代替論証はLean未形式化・独立査読待ち |
| *An Arakelov-theoretic perspective on the Alpöge–Claude argument on RH*（11/22付） | §2の平均傾き不等式、§3のCM点・Shimura集合上の評価写像、§4の局所利得・零点評価・算術的Hilbert–Samuel型評価 | 傾き法の補足解説。未証明の部分は概略的な仮定として記載されており、全証明の独立確認ではない |
| M. Rubinstein主導（Claude/Codex/Gemini協力）, *The Alpöge–Claude proof ... for the Riemann zeta function*（v1:164頁、11/21／**v2:265頁、11/22**） | RHへの解析的還元、補助評価(B)/(C)の証明、Part III §§III.10〜III.13の構成対象・13仮定への還元・レムニスケート例・外部結果の一覧 | **v2でも(M)と(H0)〜(H12)は自然言語では全証明されていない**。資料の版と節を固定 |
| R. Zhang, *A Preliminary Note ...*（11/21） | prime powers→保型周期→分母とGalois cohomology→パラメータの論理地図 | AI支援の予備的解説。Leanとの逐語・項目一致を断言しない |
| S. Slijepčević, *Outline ...*（11/21） | window positivity／Hermitian格子／Tate twist群／局所大域の概要 | 著者自身が未理解の部分を明示するアウトライン |
| Y. R. Pei, *A roadmap ...*（11月） | Lean依存の絞り込みとStepanov型設計の仮説的解釈 | 初版は独立検証前に執筆。古い「未検証」記述は日付付き履歴のみ |

一次・準一次資料:
- https://alpo.ge/remark.pdf
- https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- https://mrubinst.github.io/grh-lean-verification/
- https://math.mit.edu/~drew/grh/
- https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf （**学習時の基準版**、2026-11-22、265頁）
- https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf （比較用のv1、2026-11-21、164頁）
- https://www.ihes.fr/~rzhang/files/GRH%20note.pdf
- https://hexagonmath.org/pdf/2611.00812v1
- https://peabrane.github.io/files/pei-2026-claimed-lean-proof-rh-roadmap.pdf
- https://www.claymath.org/millennium/Riemann-Hypothesis/ （11/23時点の公式掲載は`Unsolved`）

参照資料間に食い違いがある場合、日付・Leanの固定版・型付き命題・使用した数学的仮定を先に照合する。原著者の研究経過と、後発解説による仮説的な依存地図を同一視しない。教科書と外部論文の文章・演習は転載しない。

### Rubinstein v2（2026-11-22）の進展と証明責務

- **解析的還元（Parts I–II）:** 重み付き素数冪和の評価に使う主不等式(M)と、適切に選んだ補助素数について成立する補助評価B/Cを区別する。B/CはPart III §§III.1–III.2で引用文献の定理から証明されているが、(M)の全証明はこの論文にはない。
- **構成（§III.10）:** CM拡大体、Hermitian空間・格子、theta kernel、反復写像、重み・レベル・平行移動とラベルのデータを先に定義する。基本補題の証明と、Leanから仮定する実在・整数性・サイズ評価を別欄にする。
- **13仮定への還元（§III.11）:** **(H0)〜(H11)から1つのスケールで(M)を導く**（Theorem M／Corollary M9）。**(H12)は必要な区間の全てのスケールでこれらのデータと適切な補助素数が存在するという一様な供給条件**であり、これらからRHを導く（Corollary M11）。13仮定のいずれもv2では無条件には証明されていない。導出がLeanの命題に依存する(H0),(H1),(H6),(H8),(H10),(H11)、引用される(H7)、未立証の(H2),(H3),(H5),(H9)、一部未立証の(H4)、供給条件(H12)を別々に検証する。
- **モデル例（§III.12）:** レムニスケートのサイズ・整除性の計算は古典的結果から再現可能な**部分構成の例**。これを(M)や全13仮定の証明と誤認しない。
- **外部結果（§III.13）:** Lean開発が「published results」として束ねた**195件の形式的エントリ**を列挙する。重複・未使用枠・弱形式の定理が含まれるため「195個の独立に適用済みの定理」ではない。v2の文献対応は著者自身が記憶に基づく暫定案と記しており、原典と仮定の照合が必要。
- **検証の階層:** Leanの最終定理・使用公理・kernel再検証による形式的検証と、v2の各補題の**自然言語での証明済／条件付き／引用／未立証**を別の記録にする。定理の形式的認証を「v2のすべての論証が紙上で証明された」と読み替えない。


### Adriazola 11/24版：固定版と読み方

参照先は [11/24版のREADME](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/README.md)、[287頁原稿](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/main.pdf)、[STATUS](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/docs/STATUS.md)。参照コミット `aa9c86bf2a7d29b08575641fecea19a2a603e87c`（2026-11-24 16:27:32 UTC）。数学の参照には変更されるmainの頁番号だけでなく、固定コミットのTeXファイル、節名・ラベルを併記する。

- 11/22の66頁・依存グラフの残差0は、766,788宣言を依存同定・既存パッケージ・外部境界に分類した結果であり、自然言語での全証明完了を意味しない。11/23の225頁への増補と同日夕方の訂正では未列挙のGSp4の議論、RegDet、異なる点をまたぐpatching、AdjointLiftingTheorem、未登録の外部理論が指摘された。11/24の287頁版はこの進展を受けて§14の体積・旗・減衰・近軌道評価、§17の基底変換と古典的保型点・コホモロジー一様評価を追加した。
- [依存地図](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/docs/PROOF_DEPENDENCY_MAP.md)と[外部定理一覧](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/docs/EXTERNAL_THEOREMS.md)は11/21時点の状態・旧66頁版の節番号を含む。11/24の現行証明責務にはそのまま転用せず、[§18.7のTeX](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec18_assembly.tex)の `sec:frontier` と本文の実際の仮定を優先。
- §18.7の責務は、鎖／Hecke損失（奇数位置・核の規格化・share・比較レベル・補助素数での余長）、周期／重複度（seesaw・非零性・有理性・pre-trace・kernel expansion・main/loop rows・退化項）、高さ／局所項（Weber値・分岐写像・深いレベルの共体積・局所次数）、twisted places／統合（OneChar・Count・rank-fourの保型性とrigidity・Wach lifting・整数theta比較）、外部定理の規格化である。各責務には以下の講義担当と証明の状況を対応させる。
- [§17.4.3のTeX](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/aa9c86bf2a7d29b08575641fecea19a2a603e87c/manuscript/sec17_twisted.tex)の `tw:effectiveK` は、総虚数体L、d=[L:Q]、D=|Δ_L|、p上の素点集合S、e≥1、奇pならμ_p⊂L、p=2ならμ_4⊂Lのもと、log #H²(G_{L,S},Z_p(e+1))≤exp((2ed)^{C_K}log(2D))（絶対定数C_K、草稿では150）を目指す。Kummer理論から生成元数、偶数次K群との比較・well-rounded retract・セル計数・整数ホモロジーの捩れ・transfer・安定性・Hurewicz核の指数から位数を抑える**代替証明**である。原著者の21段階のLean経路とは別。とくにp=2,3・有限係数からの逆極限・比較定理の仮定・安定範囲・transferの指数・定数の一様性を監査し、代替案の成立やVandiver予想そのものの証明を既定事実にしない。
- Arakelov補足資料（https://hexagonmath.org/pdf/2611.00833v1 、取得表示はv3、本文日付11/22）ではCMアーベル多様体上のtheta関数のjetによる評価、平均傾き不等式、零点評価と算術的Hilbert–Samuel型の定量評価を対比する。個別の仮定をAdriazolaのA1〜A7やRubinsteinのH0〜H12と番号だけで同一視しない。概略的仮定の定数やLeanへの忠実性は別途照合する。


### 2026-11-26更新：Sernau／Anthropicの短縮Lean証明

[公開リポジトリ](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207)（固定コミット `72fead102f663d5c7a407964a13dc0cf9d977207`、2026-11-25 20:38:07 UTC／11-26 05:38:07 JST）。原著者の方法に基づく再実装で、背景理論の再整理に加え、両版には異なる論証も含まれる。**同じ5最終命題の短縮証明であって、一般の保型L関数等へ新たに拡張した結果ではない。** 作成者が報告する機械検証は有力な証拠だが、同版の独立した数学者による通読・査読済みの論文はない。

| 版 | コード行数（READMEの概数） | 検証報告・用途 |
|---|---|---|
| 原Alpöge版 | 約1,737万行 | 既存の独立検証・原論証追跡の正本として保持 |
| [可読版 grh](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/README.md) | 約30万（コメント込み非空43.3万、全47.7万） | build・3公理・nanoda/con-leche/con-ron・Comparator v4.35.0受理を作成者が報告。**各講の形式証明読解の第一候補** |
| [compact版](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/README.md) | 約7.6万（コメント込み非空9.5万、全11.3万） | build・Lean kernel replay・3公理・Comparator受理を作成者が報告。別論証と短縮機構の比較に利用 |

行数は各READMEの報告値であり、Mathlib依存の規模・コメントや空行の算入方式を揃えたベンチマークではない。両版の環境は Lean v4.35.0、Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`。原版の固定環境とは区別する。12コア・24 GBでbuild 1〜2時間（Mathlibキャッシュなしは約85分追加）、Comparatorは64 GB・数時間という作成者の報告を参考にし、受講者の必須環境にはしない。

読解入口は [GUIDE](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md)、[INDEX](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/INDEX.md)、[CONTENTS](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/CONTENTS.md)。可読版は背景のLib 495ファイル（177,492コード行）とNew/Main/Statements 308ファイル（122,410コード行）を分け、LibはNewをimportしない。ただしNewのフォルダ名は厳密な依存階層ではない。実際のimport・定理本文で使用箇所を追う。INDEXの「既知の結果」分類は暫定で、[REFERENCES](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/REFERENCES.md) の228件の確認対象のうち原典箇所まで直接確認66、箇所なし未比較8、二次資料経由35、文献特定のみ119。さらに122ファイルの引用は確認対象外と記載されている。Lean内で証明されていることと、原典の正確な引用・数学的説明が成立することは別である。

#### 3定理による主不等式の読解

可読版の [ShortAndEnough](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean) と [LongForms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean) から [MainInequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) の実際の定理へ接続する。

- A：`Data.span_short_integralRamified_eq_top` と `Data.indexLe_normalizedPoincare`（短い持上げ・小さな指数）。
- B：`Data.enough_forms`（少数の平行移動の像で対象空間のほぼ全体を張る）。
- C：`Data.integral_forms_long`（twistした格子、積公式、行列式の高さを用いた共体積と指数の下界）。
- `New.star_inequality` の実際の型は、admissible data D について `D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5`。A/Bによる上界とCによる下界で主項を相殺する。二乗共体積の対数Vに指数の対数δを2倍して足す理由、次元の補正、Hadamardの評価、誤差の次数を手で再現する。A/B/CはRubinsteinの補助評価(B)/(C)やAdriazolaのTheorem A・A1〜A7と同一命題ではない。
- [OneSidedBound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean) の `Data.primeRemainder_le` では、主不等式を正の m、a、b-placesの個数で割り、f=φ(q₀)·#a-places と #a-places/#b-places≤log b を用いる。誤差の上界は φ(q₀)(log b)^6/m + |R_q₀(x₁)| + log b·|R₁(x₁)|。許容データの存在・補助スケールでの素数定理と片側零点判定を経て `New.grh` に至る。m≈√x が節約を与える理由を確認し、条件付きの不等式から無条件の結果に移る際の量化順を省略しない。

#### 講義別の形式証明読解入口

以下は固定版GUIDE/INDEXとファイルの実在に基づく読解先であり、旧稿の各仮定との同値は着手時に型・論証を照合して確定する（パスは可読版の `grh/src/` 以下）。

| 担当 | 読解入口・追加する学修課題 |
|---|---|
| RHP1–4 | `Statements.lean`、`Main.lean`、New/Reduction/Zeros と OneSidedBound：定義・極・原始化・零点判定の比較 |
| RHP5–12 | New/Reduction/Data、New/Derivatives、New/UpperBound/Kernels・Objects・Seesaw・Divisibility：CMのjet、付値・sharpness、核の整数性、鎖データの型と合成 |
| RHP13–17 | New/UpperBound/ElementaryDivisors、New/Spanning、New/Reduction/ShortAndEnough：非退化性・余長からA、第二モーメント・重複度・Gram行列からBへの実際の接続 |
| RHP18–22 | New/Reduction/Lattices/Heights、TwistedLattice、New/Determinant/Norms・Chain・Exchange・AuxiliaryForms、New/OneLift：積公式、二乗共体積、twist比と高さからCを読む。傾き法との関係は証明してから同一視 |
| RHP23–27 | New/Congruences/GaloisRepresentations・FirstOrder・Selmer・LocalLoss・Lifting、FitTwistsExist：合同と局所大域条件、反円分twistの存在、結晶的拡大の持上げ |
| RHP28–29 | 上記Selmer群評価の実際の依存を追う。Adriazola §17.4.3 K1代替論証が新Leanに採用されたかは未照合なので、形式検証済みに昇格させない。K理論ルートは比較研究として保持 |
| RHP30–32 | New/Reduction/Data/Existence、MainInequality、OneSidedBound：許容データ、A/B/Cと旧A1–A7・H0–H12の仮定・定数・量化の照合。番号による対応を禁止 |
| RHP33–34 | Lib、REFERENCES、INDEX、Statements、Main、Challenge、comparator.json、scripts/PrintAxioms.lean：背景定理と新規結果の区別、原典の照合、三版の最終命題と公理、独立検証の違い |

RHPの証明責務表は原版Lean・可読版・compact版・Rubinstein・Adriazolaの列を区別する。短縮版で論証が変更された場合、原版の未再構成補題を自動的に解決済みとせず、同じ型を証明する別経路か、必要な中間命題自体が変わったかを判定する。可読版のコメントとGUIDEもLean kernelによる検査対象ではないので、実際の型と証明を優先する。


### 2026-11-28更新：Ye Yuの自然言語版・Lean対応表と再検証記録

[公開リポジトリの固定版](https://github.com/sdyy1990/riemann-hypothesis/tree/5edf43ce39c068fec64e0cc122e9cbdcec343b24)（2026-11-27 21:49:23 UTC／11-28 06:49:23 JST）。Ye YuがGeminiを用いて個人として作成したMITライセンスの解説・対応資料で、Googleの公式研究・承認ではない。Sernau可読版を自然言語に写す試みであり、原証明の別個の発見や適用範囲の拡張ではない。

| 資料 | RHPでの用途 |
|---|---|
| [Part 1 英語43頁PDF](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Proof_EN.pdf)・[Markdown正本](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Proof_EN.md) | §§1–7の自然言語による全体導線。A/B/C、主不等式、片側評価のつながりを先に把握 |
| [Part 1 中国語38頁PDF](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Proof_ZH.pdf) | 用語・訳の比較補助 |
| [Part 2 56頁PDF](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Lean4_Correspondence.pdf)・[Markdown正本](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/GRH_Lean4_Correspondence.md) | 数学記号とLean識別子の対応、New 306ファイルと背景Lib 495ファイル（16分野）の索引、検証の参照。対応表は定理型・実際の証明で確認 |
| [AUDIT_NOTES](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/AUDIT_NOTES.md) | 生成・監査セッションの指摘と修正の履歴。専門家による独立した数学査読の代替にしない |
| [README](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/README.md)・[原版con-lecheログ](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/option_a_verify.log)・[可読版ビルドログ](https://github.com/sdyy1990/riemann-hypothesis/blob/5edf43ce39c068fec64e0cc122e9cbdcec343b24/grh_source_verify.log) | 二つの検証経路を区別して再現性を評価 |

頁数は公開READMEの記載による。自然言語版の本文は対応するMarkdownソースで確認。43頁の自己完結性は著者の主張であり、教材の完成条件として無条件に受け入れない。例えばPart 1 Proposition 1.3(b)はガンマ因子自体の零点と極における逆数の零点を混同する書き方がある。通常の有理型ガンマ因子は零点を持たず非正偶整数で極を持つ。RHP1では原始指標の関数等式、非原始指標の有限Euler因子（臨界帯で非零）、ζの極と自明零点、逆ガンマ因子を区別して証明する。これは説明上の問題であり、Lean定理の反証ではない。またTheorems 7.4–7.5はRibet/Taylor–Wilesの分母評価、補助素点によるSelmer長さの減少、Kisin加群の局所評価などを短い段落に圧縮しており、学習者がそのまま全論証を再現できるとはみなさない。

| RHP担当 | Part 1／Part 2の参照・具体的な学修責務 |
|---|---|
| RHP1〜5 | Part 1 §§1–2,4、Part 2 §§2.1–2.2,2.4：原始化・極・Mellin極・二次twistによる分離・Landauの片側判定。Thm 4.2の計算はまず条件付きで示す |
| RHP6〜12 | Part 1 §§3.1–3.2,5.1–5.2、Part 2 §§2.3,2.5：CMデータ、Behrend疎集合、形式群のjet、付値sharpness、seesawの鎖と階数の整合 |
| RHP13〜17 | Part 1 §§5.3–5.4,6、Part 2 §§2.5–2.6：Schur/Pieriと基本因子、第二モーメント、離散系列のギャップ、Petersson展開、Kloosterman/Poisson型大篩、greedyによる被覆を段階的に再現 |
| RHP18〜22 | Part 1 §§3.3,7.1–7.2,7.4、Part 2 §§2.3,2.7：twisted lattice積公式、Gram行列式・指数の2倍、補完基底、鎖行列式の因数分解、false liftの除去と比較作用素・高さ |
| RHP23〜27 | Part 1 §§7.2–7.3（特にThms 7.4–7.5）、Part 2 §2.7：Fitting/Ribet分母評価、Taylor–Wiles補助素数、反円分twist、Stickelberger系、Selmer降下、結晶的拡大とKisin加群。外部定理の仮定・局所長さを明示 |
| RHP28〜29 | K1代替案（Adriazola §17.4.3）は別経路のまま。Yu §7.3に現れる偶成分・補助素数の処理が同じH²評価を必要とするか、実際のLean依存から判定する |
| RHP30〜32 | Part 1 §§3–4,7.4、Part 2 §§2.3–2.4,2.7：許容データ、A/B/Cの組立て、主項相殺、誤差と量化、旧稿のA1〜A7/H0〜H12との比較 |
| RHP33〜34 | Part 2 §§1–4と検証ログ：背景定理・記号・型の照合、機械検証と数学的再構成を区別 |

特にRHP31ではPart 1 Thm 4.2の組立てを可読版の `New.star_inequality` と照合する。短い形式の独立族の個数をn、対象次元をd_Tとし、n≥(1−4/b²)d_T、L=fa(log b)^4、E=fa(log b)^3、I₀=10log(1+2b²)E とする。A/Bから c≤n(M−m rem+L)、δ≤d_T I₀、Cから d_T(M−3L)≤c+2δ を得る。M+L≥0、n≤d_Tを使って n m rem≤d_T(4L+2I₀)。bの下限から d_T≤2n を確認し、8L+4I₀≤fa(log b)^5 を許容データの実際のスケール条件で示す。n>0で除して主不等式を得る。各記号の定義・上界の仮定・定数の比較を省略しない。

#### 機械検証の追加エビデンス（11/28）

- Path A（11/21 04:09–04:48 UTC）：原版exportに対する別実装 `con-leche --compare`、32 CPU・251 GiB、solution 1,468,418宣言／challenge 51,692宣言、14:15.58、peak RSS 44.57 GiB、5命題受理、終了0を公開ログで確認。原版の検証であって短縮版の独立kernel検査ではない。
- Path B（11/27 21:07–21:37 UTC）：Sernau可読版を別作成者がMathlibキャッシュを使いソースから `lake build`（32 CPU、約125 GiB RAM、27:30.70、単一プロセス最大RSS 10.89 GiB、803 .olean）、`PrintAxioms`（5命題に標準3公理のみ）、`leanchecker Main`（8.23秒）を実行し、各終了0と記録。Lean v4.35.0、Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679。ログからcloneした上流のHEAD SHAは確認できないため、固定したSernauコミットとバイト同一と断定しない。これは第三者による再ビルド・Lean kernel replayの報告であり、別実装kernelによる短縮版再検証や自然言語稿の独立査読とは異なる。compact版の再検証でもない。
- 原版、短縮版、Yuの説明・対応表を別の版として記録し、Yuの監査指摘が解消したことをもってAdriazola §18.7の個別責務やK1を自動的に閉じない。原典照合・実際の型・中間計算が必要。RHPは可読版を形式証明の参照、YuのPart 1を全体の読解入口、Part 2を索引、Adriazola/Rubinsteinを詳しい補助資料として使う。講数は34を維持し、執筆時に核心論証が分割を要する場合のみ再設計する。

### 2026-12-13追記：三版の独立検証の完了報告

[Sutherland原版検証](https://math.mit.edu/~drew/grh/) と [短縮版検証](https://math.mit.edu/~drew/shortgrh/) の2026-11-27 17:27 UTC更新を確認。原版のlake comparator（v4.36.0）は11月25日に受理。固定コミット72fead10の可読版・compact版についても隔離ビルド、三公理、別実装kernel（nanoda、con-leche、con-ron、lean4lean）、型照合、paranoid Comparatorの受理を報告。可読版の小メモリ機での中断は検査未完了であり拒絶ではない。両短縮版の型と上位のMathlib定義は原版と一致するが、異なるMathlib版の下位定義を含む形式的同値性は未確認。自然言語稿の個別責務やK1代替案の閉鎖とは別である。RHP34でこの区別を扱う。全講の実装後も横断監査・未照合責務は残るため本PLANはplans_progressに保持する。


### 2026-12-13追加文献調査と設計改訂（34→52講）

RHP1〜34は系列manifest上すべてcompleted。最終章の追跡監査はPR #5603で完了したが、自然言語再構成の横断責務は残る。追加18講は既存講の再録ではなく、実際の証明で用いられる特定の比較・一様性・原典適用を閉じる研究講読である。追加章はplannedとし、既存章のstatusを変更しない。

| 固定資料・確認日 | 追加で得られた証拠と限界 |
|---|---|
| [Rubinsteinの資料ページ](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)（12/13閲覧） | 短縮版解説 v1.5.15（12/11改訂、61頁）、原版解説 v2（12/9改訂、265頁）。短縮版§§1–3、9–10の導出と§14の証明概略を区別。v1.5.15のbefore/after表はRallis・Siegel–Weilの実使用範囲を訂正し、等階数交換、相対捻りの規格化を具体化。A/B/Cの完全な自然言語証明ではない。 |
| [Baiying Liu, arXiv:2611.38136v2](https://arxiv.org/abs/2611.38136v2)（12/1、698頁） | Sernau型の全6部を既存文献に基づく自然言語証明として提示する主資料候補。Part I共通族、II軌道積分、III theta上界、IV Selmer・合同、V下界、VI解析的帰結。著者は訂正への謝辞を記載。全証明の再計算・原典照合・独立査読は未確認。目次・導入の確認を全証明の認証としない。 |
| [Dehaye–Fröhlich, arXiv:2612.04205v1](https://arxiv.org/abs/2612.04205v1)（12/2投稿）と[Hook-RH](https://github.com/DataDotFoundation/Hook-RH/tree/4538757eb0ba0c5b9de6cdaca481639cc2c12858) | 場所ごとの規格化、鎖行列式比、Fock hookとHall代数のGiambelli表示、指数の精密化。論文が参照するcommunity commitはc5a6c91c7753bcd3e11563c6637b538ecf31b89c。部分的・予備的結果であり、x^1000≤x1をx^290≤x1にする実験等を原版・別版の全条件に流用しない。 |
| [Holtz, arXiv:2612.03144](https://arxiv.org/abs/2612.03144)（12/2投稿） | 第四冪標本における重み付き余項の片側平均からRHを得る別の解析的還元。theta鎖の有限素点の符号付き算術評価は導いていない。 |
| [Adriazola固定コミット](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/tree/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb)（12/13取得） | canonical 117頁（11/26）のAppendix Eは同一データの17残存グループ、JustRH 79頁（11/28表記）は未証明入力を明示。旧稿から新稿への移行は版ごとに扱う。Paper 1の12/11版は単一shift・疎meshでの算術仮定からRHを導く。 |
| [Paper 1 Lean固定版](https://github.com/jimjamzola/JustRH-Lean/tree/a2961ca27047a5af607afc42a85296b28f3496ce) | CheckPaper1.leanの13結果、ArithmeticBound.leanのJustRH.arithmetic_rh は OneShiftArithmetic → RiemannHypothesis。標準3公理と独立再ビルドは著者の報告。算術仮定の消去ではない。 |
| [community Lean](https://github.com/leanprover-community/riemann-hypothesis/tree/d2b019fd1a88c07003e3c33d0c2e890bf5d7190e)（12/13取得） | 可読版からの継続整備。README上のsrc/Newとsrc/Lib、GUIDE・INDEX・REFERENCESを索引として使用。Sutherlandが独立認証した72fead10とは別の固定版。最新HEADそのものの独立kernel再検証は未実施。 |
| [Yu固定版](https://github.com/sdyy1990/riemann-hypothesis/tree/f7eec2a1785ecf296dd4dc9653c59ede98cb08f2)（12/13取得） | v1.1 READMEで英語52頁・対応表58頁、31単位のAI監査、人間査読0と明記。参照索引として有用だが数学者査読済みとしない。 |
| [圧縮法 arXiv:2612.13303](https://arxiv.org/abs/2612.13303)（12/8投稿） | 依存グラフに基づく自然言語化・証明の追跡に使う。要約の忠実性の評価を、算術の証明や原典確認の代替にしない。 |

#### 五責務の更新判定と今回の具体的確認

- 鎖とHecke（RHP10–15）：Adriazolaの旧稿とcanonical A_loc、Liu Part I/IIIを分離。RHP30の402の節点幅は合同調整には十分だが原版 szRow_nodeGap_blockLength の第一条件に不足するため本文を修正した。T_O≥x^377なら4T_O²≥4x^754、一方2ceil(x^402)≤2x^402+2。755で第一条件は漸近的に満たせるが他三条件を意味しない。旧稿に対するshare・レベル・テスト系、Aの整数性と短さはRHP35–37で追跡する。
- 周期と重複度（RHP16–17）：canonical BとAppendix Eで同じ正規化写像の二モーメント・F6・F7が重要。旧稿§14の分類重複はSTATUSの訂正を採用。例：三つの項の値を(1,1,1)、二分類を{1,2},{2,3}とすると小計2+2=4で全和3ではない。符号付き和なら重複の補正項を制御する必要がある。RHP38–40で測度・軌道・跡を再構成する。
- 高さと局所項（RHP18–22）：Rubinstein Step14の変更とDehaye–Fröhlichの場所ごとの再帰を採用。固定模型の高さ評価から深いレベルの一様性を推論しない。RHP41–44で格子・塔・組合せ論・補完の定数を分離する。
- twisted places・K1（RHP23–29）：Adriazola現READMEは後続の旧版系原稿§17.4.3が元のコホモロジー論証に戻ったと記す。11/24固定稿のK理論代替案を撤回済み・証明済み・Lean採用済みのいずれとも断定しない。旧稿の一Frobenius評価の非単射性はRHP25でも注意済み。例：(Z/2)^2上の二指標(-1)^a,(-1)^bは元(1,1)で同値-1だが(1,0)で異なる。RHP45–49で重複度込みの評価、階数3/4、Euler系、Wach/Kisin、K理論原典を追う。
- 組立てと外部入力（RHP30–34）：Adriazola Paper 1の式を再計算。Bcal/Q = (2x/δ2)(1/m+m/k)+4nm x^ε/(N_Tδ2)。m≥x^(1/2−ε)、k≥xm、δ2≥x^(−ε)、n/N_T≤2x^(ε/8)、m≤x^(1/2+ε/2)から各項は2x^(1/2+2ε)、2x^ε、8x^(1/2+21ε/8)以下。x^(5ε)を掛けるとO(x^(1/2+8ε))。これは算術仮定付きの帰着であり供給の証明ではない。RHP50–52に統合。
- [Adriazolaの原典台帳](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb/literature/README.md)：主180行中、exact 3、derived 56、repairable 1、not external 10、specialist 12、source not located 98（子行込み381）。合計180を確認。別台帳Rubinstein 195形式エントリと母集団を混ぜない。98未入手の各原典を読んだことにはならない。Allen–Newton–Thorne Thm4.1とP1core、Kato Thm14.2(1)の係数・局所条件、unitary定数項、Taylor–Wiles–Kisin、Harris–Taylorの相互法則・Row0bを優先する。

以上は資料の版・主張範囲と一部具体的推論の照合であり、五責務全部の独立再構成ではない。外部原典の全件閲覧、Liu全698頁の全証明、最新community Lean全体のビルドは未実施。以後の各講の成果物で残責務を実際に閉じる。旧稿の経路が新しい経路で不要と判明した場合も、対応する型・使用箇所と独立な帰結を証明して「当該経路では不採用」と記録し、無条件の定理へ昇格させない。

## 3. 全56講の中心問いと証明責務

初版の1〜5講の解析的出口を保ち、旧6〜23講を再配置・分割する。RHPは系列manifestの章IDを正本とし、実装済み章のIDは改名しない。以下の節番号はAdriazola 11/24固定版、H番号はRubinstein v2である。

**第I部：解析的還元（RHP1〜5）**

| 講 | 中心問い | 再現・証明ゲート |
|---|---|---|
| RHP1 | RH・Dirichlet GRHの正確な零点主張は何か | 原始・非原始指標、極・自明零点・関数等式、Abel数体への帰結と一般数体との差 |
| RHP2 | 零点はどう重み付き素数冪和に現れるか | 対数微分とMellin／Perron型逆変換、収束・留数。ζと非主指標の補正を分離 |
| RHP3 | 片側上界はなぜ零点を排除するか | Landauの符号定理、任意に大きな窓、正係数の非相殺と離散サンプル化（§2,4） |
| RHP4 | (M)と(B)/(C)は何を主張するか | Rubinstein v2 Parts I–IIの量化を固定し、B/Cの証明と(M)の仮定からRHを再導出 |
| RHP5 | 算術的Stepanov法の利得と損失は何か | 二項係数の付値・有限体での消失度のモデル、§3の会計原理の小例。A1〜A7の完全統合はRHP31 |

**第II部：CM・局所利得・theta鎖（RHP6〜12）**

| 講 | 中心問い | 再現・証明ゲート |
|---|---|---|
| RHP6 | 補助CM数体と惰性素数はなぜ必要か | 二次CM体の分解・Frobenius・指標、惰性素数冪の重み付き恒等式 |
| RHP7 | 算術的対象と評価写像をどう組み立てるか | §7、Rubinstein §III.10、Arakelov §3：Hermitian空間・自己双対格子・Shimura集合・重み・レベル・周期の対応。実在の仮定を区別 |
| RHP8 | レムニスケートでどこまで具体計算できるか | Rubinstein §III.12：CM曲線・係数・格子・サイズ・整除性。全(M)の証明ではない |
| RHP9 | 高さ2の形式群は局所消失をどう生むか | §8–9、Lubin–Tate型の対数・CM sigma関数・Frobenius半線形性、奇数シフトと付値の級数。局所一般化の条件 |
| RHP10 | Weil表現とtheta核の整数構造は何か | 核の法則・積分・格子と測度、正規化した核の整数性を仮定する箇所、低ランクのPoisson計算 |
| RHP11 | 奇数位置と反復theta liftは利得をどう蓄積するか | §10–11、奇数位置格子、odd-transfer、step characterと行列式規格化、鎖長mの役割 |
| RHP12 | 局所鎖から周期写像の整除性へ何を移すか | 局所モデル、重みの軌道、gainと列写像、周期の付値を条件付きで合成。格子上の小例 |

**第III部：Hecke損失・Bessel周期・階数（RHP13〜17）**

| 講 | 中心問い | 再現・証明ゲート |
|---|---|---|
| RHP13 | Hecke作用素の非退化性がなぜ余長を支配するか | §12の局所Hecke作用、格子と双対格子、Witt環・軌道とLP/LPprime、標準単項式・分岐則の入口 |
| RHP14 | 非退化性の3つのエンジンは何を評価するか | §12のA/B/C：symbol spaceのrank、twisted Fock形式・等型射影、Smith指数と窓のshare。各補題とテスト系の未証明部分を分離 |
| RHP15 | Heckeの損失から格子の余長へどう進むか | Smith標準形、有限DVR加群の長さ、軌道別の損失と局所から大域の評価。L2/Z1・補助素数の余長条件 |
| RHP16 | Bessel–Poincaré級数は周期写像をどう表すか | §14のunfolding・seesaw・double-step identity、非零pairing、有理性とBesselId。商積分の絶対収束を検算 |
| RHP17 | ほぼ直交性はどのように次元を与えるか | §14のGram行列、pre-trace、重複度、体積・旗・近／遠軌道の計数、main/loop rows・退化項、LinkS→PuNZ→MIstar2→BesselIdという依存順 |

**第IV部：Arakelov傾き・高さ・局所項（RHP18〜22）**

| 講 | 中心問い | 再現・証明ゲート |
|---|---|---|
| RHP18 | Hermitian格子のArakelov次数と傾きは何か | 埋め込みごとの共体積、局所長さ、次数の加法性、Harder–Narasimhanの小例 |
| RHP19 | 平均傾き不等式は素数の利得をどう評価するか | §13とArakelov §2：frame条件、階数比較から積分、Bost型不等式・零点評価の役割。frameの成立とは分ける |
| RHP20 | theta核と周期写像の無限素点の高さはどう抑えるか | §15：写像のnorm・合成、CM周期とChowla–Selberg、Rallis、Weber値・分岐因子の仮定 |
| RHP21 | 深いレベルに一様な共体積評価はなぜ必要か | §15の(I1)〜(I17)、descent・flat twist・格子比較、成分傾き・spread、算術的Hilbert–Samuel型の評価。レベル一様性を独立の証明責務にする |
| RHP22 | 局所次数と補助素点の誤差をどう合算するか | §16、慣性／補助素数／twistedの分離、A5の度数・軌道条件、normや分母の付値。有限素点と無限素点の符号を照合 |

**第V部：合同・保型性・コホモロジー（RHP23〜29）**

| 講 | 中心問い | 再現・証明ゲート |
|---|---|---|
| RHP23 | 固有空間への射影でなぜ整数格子に合同欠陥が生じるか | §17.1,17.5、合同イデアル・上側／下側格子・長さ上界の直接証明、Fittingイデアル・局所比較 |
| RHP24 | Tate twistの局所大域問題とGalois表現はどうつながるか | H¹/H²、制限写像、Tate–Poitou、Selmer・Tate–Shafarevich型群、変形環・局所大域対応を仮定別に導入 |
| RHP25 | 円分塔とSelmer窓は分母をどう制御するか | §17.2–4、Ferrero–Washingtonの適用範囲、±分解・p=2・OneChar/Count・窓上の一様性。弱いVandiver方向の評価と予想そのものを区別 |
| RHP26 | 階数4の例外的Galois表現にはなぜ別の議論が必要か | §17.4.1、GSp4・残余可約の場合・保型性の伝播・rigidity、patchingの点の移動とRegDet・AdjointLiftingTheoremの仮定照合。未解決を通常のGL2で代用しない |
| RHP27 | 基底変換はどう古典的保型点を供給するか | §17.4.2、Hilbertモジュラー形式の局所比較、weight/levelと基底変換の適用条件、rank-twoとrank-fourの区別 |
| RHP28 | H²の位数を生成元数と指数に分けると何が得られるか | §17.4.3 K1代替案の前半、Kummer完全列・Pic/Brauer・類数評価、偶数次K群・étale比較、逆極限と小素数の条件を精査 |
| RHP29 | 整数ホモロジーとK理論から指数をどう制御するか | §17.4.3後半：well-rounded retract・旗のセル計数、Hadamard・transfer・安定ホモロジー・Hurewicz核・絶対定数C_K。代替証明の独立検算と原Lean経路の比較、未照合仮定の隔離 |

**第VI部：統合・原典・形式的検証（RHP30〜34）**

| 講 | 中心問い | 再現・証明ゲート |
|---|---|---|
| RHP30 | 必要な体・素数・重み・節点を窓ごとにどう選ぶか | §5,18.1–3、host field、補助素数・例外零点・合同条件・Selmer窓、Gallagher等の適用範囲と選択順 |
| RHP31 | 7つの会計条件はTheorem Aをどう与えるか | §3,18.4–6、A1〜A7・m≈√xの釣合い、誤差と定数の一様性、Theorem Aからζ/Dirichlet Lの零点排除を条件付きで再導出 |
| RHP32 | Rubinsteinの13仮定とAdriazolaの最終責務はどう対応するか | v2 §III.11のH0〜H11→M、H12→RHと§18.7を対象・結論・量化で対応付ける。対応未確定の辺を明記し、番号の一致で同値としない |
| RHP33 | 外部定理は原典の仮定を本当に満たすか | Rubinstein §III.13の195形式エントリとAdriazolaの外部境界・未登録領域を照合。局所大域対応、Siegel–Weil、測度、Wach/Hodge–Tate、K理論等の原典と適用を監査 |
| RHP34 | 形式証明と人間向けの証明責務をどう照合するか | 原版・可読版・compact版の5最終宣言・3公理・独立kernel・statement matching、§18.7の残件とK1代替論証を版付きで整理し、A/B/Cの依存を比較。条件付き証明と無条件の認証を区別 |

**第VII部：新資料を使った横断再構成（RHP35〜52）**

| 講 | 中心問い・題名 | 直接依存の候補 | 固定資料での入口 | 具体的な証明・確認ゲート |
|---|---|---|---|---|
| RHP35 | 同一許容データと鎖のブロック長 | RHP11, RHP12, RHP30 | Adriazola JustRH Remark 7.1、原版 szRow_nodeGap_blockLength / HCVal、Liu §§4–7 | 節点幅の四条件、量化順・合同・全鎖への波及を追跡。402の反例と755の第一条件、1000の十分条件を区別。 |
| RHP36 | 局所CM jetの利得と鋭い証人 | RHP9, RHP10, RHP12, RHP35 | Liu §§7.4, 7.5・Part III、canonical Appendix E（A_loc） | 一様な下界と達成する証人の違い、split/inert/ramified・標数・積分係数、整数分岐写像を同じデータ上で確認。 |
| RHP37 | Hecke射影・局所分母と短形式の生成 | RHP13, RHP14, RHP15, RHP36 | Liu §§6–7・Part III、Rubinstein outline §12、New.Reduction.ShortAndEnough | 有限型射影、レベル指数、短い基底、Hecke損失・余長を分離してA(a)(b)の型と定数を閉じる。旧稿のshare/Z1を別経路として追跡。 |
| RHP38 | seesawと測度付き周期写像 | RHP10, RHP16, RHP33, RHP37 | Liu §8、Rubinstein §11、canonical F0–F7 | 商測度・安定化群・Petersson内積、同じPoincaré写像への規格化、積分交換・絶対収束を確認。 |
| RHP39 | 有限・無限軌道積分と二つのモーメント | RHP17, RHP38 | Liu §§9–12・Part II、canonical sections/b.tex | 対角と混合モーメントを同一写像で評価、近遠軌道と重複分類、切断から全積分への誤差、F6定数を確認。 |
| RHP40 | 内形式の跡比較と貪欲な次元充填 | RHP17, RHP39 | Liu Part II、canonical B・Appendix E、New.enough_forms | 有限指標・formal degree、単位元と非単位元の跡、次元移送と作用素移送の差、翻訳数と像の次元を証明。 |
| RHP41 | 積公式と捻り付き格子の行列式比 | RHP18, RHP19, RHP40 | Dehaye–Fröhlich §4・Appendix D、Hook-RH、Liu Part V | 各素点の正規化、指数の係数2、補完基底・鎖の行列式比を実際の定義で導く。 |
| RHP42 | 塔の定数項・交換恒等式と収束範囲 | RHP20, RHP33, RHP41 | Rubinstein outline v1.5.15 Step14(a)–(d)、Liu Part V | Tate積分・小さいtheta積分、等階数の強近似、Weilの収束範囲 m>2n、doubling・定数関数のRallis公式、階数2の端点を別々に照合。 |
| RHP43 | Fockのhook数・Hall代数とGiambelli再帰 | RHP14, RHP20, RHP41 | Dehaye–Fröhlich §4・Appendices B,C、Hook-RH | 分割のDurfee階数・腕脚、行列式恒等式、無限素点hook因子と有限素点Schur因子、既知の組合せ論と実使用の対応。 |
| RHP44 | 深いレベルの高さ・補完基底と一様誤差 | RHP21, RHP22, RHP42, RHP43 | Liu Part V、canonical Appendix E（I,G,F,K,Aux）、Hook-RH bounds | Weber値と分岐写像の比較、局所積と格子の同一性、補完の長さ・分母・高さ、レベル依存の定数。改良尺度は固定版の検証範囲に限定。 |
| RHP45 | 指標の分離とSelmer窓の局所条件 | RHP23, RHP24, RHP25, RHP35 | Liu Part IV、JustRH notes、canonical sections/finite.tex | Frobenius一個の評価の非単射性、重複度、±分解・p=2・拡大する捻りの範囲、Euler因子の局所条件を照合。 |
| RHP46 | 可約残余表現・階数3と階数4の保型性 | RHP26, RHP27, RHP45 | Liu Part IV、Adriazola literature S3/S4、Rubinstein Step14(f) | P1core・RegDet・AdjointLiftingTheorem、Galois表現の構成と尖点性、局所大域整合・変形環の仮定を原典ごとに確認。 |
| RHP47 | Euler系・Stickelberger関係と捻りの同時選択 | RHP25, RHP45, RHP46 | Liu Part IV–V、Rubinstein Step14(e)(f)、canonical Appendix E R | Chebotarev素点のℓ冪指標、相対Gaussノルム、局所条件と同一特殊化、分母に導手の費用が入るかを確認。 |
| RHP48 | Kisin・Wach加群と整数theta合同 | RHP23, RHP24, RHP46, RHP47 | Liu Part IV・付録A、canonical sections/finite.tex、Adriazola literature S4 | 周期環・濾過の次数、結晶的持上げの整数比較・合同イデアル、非生成素点を含む全局所項の符号と長さ。 |
| RHP49 | K1の二経路・K理論とエタール比較の原典 | RHP28, RHP29, RHP45, RHP48 | Adriazola 11/24固定稿 §17.4.3 vs 後続原稿、Liu Part IV、原版と可読版 | 旧代替案の安定範囲・Hurewicz核・逆極限・p=2,3・絶対定数を再計算し、実際のコホモロジー経路と区別。未成立なら不採用の根拠を残す。 |
| RHP50 | 素数窓の一シフト判定と疎な標本化 | RHP3, RHP4, RHP30, RHP31, RHP35 | Adriazola Paper 1 (12/11) Thm6.2、Holtz arXiv:2612.03144 | 窓のmeshと単一shiftの量化、7誤差の規格化、片側判定を再現。Holtzの第四冪標本との別経路を比較し、算術入力を証明済みとしない。 |
| RHP51 | 外部定理の適用・測度・定数の総合照合 | RHP33, RHP37, RHP40, RHP44, RHP48, RHP49, RHP50 | Liu v2、Rubinstein v1.5.15、Adriazola literature ledger、community REFERENCES | 原典の定理・版・仮定を実際に読み、適用の二方向橋渡し、Haar/Petersson・mass/formal degree・相互法則、未入手原典の識別。 |
| RHP52 | 全経路の同時性と自然言語証明の完成判定 | RHP34, RHP37, RHP40, RHP44, RHP49, RHP50, RHP51 | Liu §§46–47・全6部、Rubinstein 15 steps、canonical Appendix E、JustRH、arXiv:2612.13303 | 責務ごとの証拠を統合し、同一データ、定数・量化、最終命題まで追跡。原版・可読版・代替経路を混同せず、未証明／不採用／原典未確認を分類。 |

### 12/19追加：一シフト算術経路の残責務（RHP53–56）

| ID | 主題 | 直接依存候補 | 原典 | 証明責務 |
|---|---|---|---|---|
| RHP53 | 正規化格子指数と有理周期写像 | RHP19, RHP38, RHP39, RHP41, RHP51 | JustRH §13 period-index-mean | 整数像の最大部分格子、指数の有限性、複素化とノルム不変、傾きの減少 2log(index)/([F:Q]d)、全方向に均等に損失が分配されるという誤推論を反例で排除 |
| RHP54 | 全区間傾き積分とGram欠損 | RHP39, RHP40, RHP44, RHP53 | JustRH §13 period-full、FullInterval.lean | 区間[s−H,s+U]での計数積分、Cauchy–Schwarz、二次不等式、e=η=0の簡約と半rank鋭い格子例、有限Lean命題の仮定 |
| RHP55 | Paper 2と一シフト算術入力 | RHP35–37, RHP40, RHP44, RHP48–50, RHP53–54 | Adriazola Paper 2、JustRH §18 | Paper 2本文を取得・全定理番号を確定してから着手。周期・高さ・余長・局所利得を同一データに揃え、Paper 1 Hypothesis 6.1の窓・素数対・全mesh点と照合。未証明入力を明記 |
| RHP56 | 一シフト経路の閉包・残責務の再判定 | RHP34, RHP50–55 | JustRH §18、Paper 1/2、canonical、検証記録 | 指数費用を含む誤差予算と量化順を再計算、原版・可読版・独立のPaper 1/2を区別。五責務の未閉鎖・外部原典・認証と自然言語査読を再分類し、ERH/AHLへの比較インターフェースを確定 |

候補の直接依存は着手時に実在するchapter.yaml/knowledge.yamlとcanonical anchorで確定する。章本文・meta・公開目次は各講の実装時に追加する。既存RHP1〜52のIDと公開anchorは維持する。五責務を横断するRHP52では、責務ごとの結果表に参照先と再計算を残し、未確認事項を完了扱いしない。

## 4. 直接依存と導入順

- RHP1〜5: ANT3,5,7,8・CA12・NTの必要結果。RHP3の窓定理の仮定・証明を確定してからRHP31で使用する。
- RHP6〜12: ANF4,9〜13,19,22・ECのCM／形式群の実在する必要結果・AFR8〜22。形式群・CMアーベル多様体・Weil表現・Shimura集合・jetが未習なら定義例と補題から導入する。
- RHP13〜17: ANFのDVR・LAの行列論・AFR13〜22・必要な既存表現論。Wittベクトル・Fock形式・標準単項式・Pieri則・Bessel変換・pre-trace等を暗黙前提にしない。高度な一般定理を引用するなら正確な版・仮定と小模型を与える。
- RHP18〜22: ANF2,5,6・RHP7,12〜17・AGの必要な既出概念。Hermitian格子、Arakelov次数・高さの定義を先に閉じる。§15の一般定理の証明責務をRHP19の傾き不等式だけで消さない。
- RHP23〜29: ANF14〜21、IWA5〜19、AFR14〜22、RHP15。Galois変形・p進Hodge・代数的K理論・群ホモロジー・安定範囲・Hurewiczの不足分は先行講／章内補題で補う。K1代替証明を元のLean証明の必要前提にしない。
- RHP30〜34: RHP1〜29の必要な既証明結果、固定版の文献・Lean宣言・検証ログ。RHP31はA1〜A7の条件付き帰結を示す講であり、未証明条件の解消なしに自然言語全証明を完了としない。
- IWA20とAFR23/24はRHPへの導入・展望であってRHP後続結果を先取りしない。個別のprerequisitesとstable anchorは着手時に実在章・knowledge DAGで確定する。完成済み他系列の追跡監査は本PLAN改訂の範囲外。

## 5. 証明責務表と完了ゲート

### 5.1 11/24固定稿§18.7の責務（追加講義で再照合）

| 責務 | 担当 | 11/24版で残るチェック |
|---|---|---|
| 鎖とHecke | RHP10〜15 | odd-position/normalized kernel、share・レベル比較・テスト系、Z1・補助素数の余長 |
| 周期と重複度 | RHP16〜17 | seesawと非零性・period同定、pre-trace・ラベル、kernel展開・各行と退化項 |
| 高さ・局所項 | RHP18〜22 | Weber値・分岐写像、(I1)〜(I17)と深いレベルの整数構造、一様性 |
| twisted places | RHP23〜29 | OneChar/Count、rank-four保型性・rigidity、Wach lifting、合同欠陥と局所比較、K1代替案 |
| 組立てと外部入力 | RHP30〜34 | 素数定理・例外零点、RallisのPetersson norm、mass/formal degreeの測度、定数・量化・原典一致 |

各講で「固定版の節・定理番号またはTeXラベル／Lean宣言／対象・仮定・結論／依存する定理／実際の証明／原典適用の状況」を対応表に記録する。状態は、紙上で再現・外部定理適用照合済・条件付き導出・引用のみ・未立証・対応不明を分離する。11/22の依存分類の残差0や11/24の原稿の増頁から未立証を自動的に消さない。文献の改版で定理の強さや規格化が変われば実際の使用箇所まで再検算する。

### 5.2 教材品質と形式検証

1. **数学の再構成:** 定義を使用前に導入し、各主要定義の条件を直接例で確認し、仮定・結論と中間式を閉じる。§18.7やK1の未証明入力は明確に残す。主要証明を完了扱いするために「Leanが証明した」を人間向けの証明の代わりにしない。
2. **形式検証:** 原著者14分割アーカイブ、結合tar.gz SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`、Lean v4.33.1、Mathlib 0df444a3、標準公理 propext・Classical.choice・Quot.sound。MIT 11/24更新ではLean通常/paranoid kernel、Comparator v4.33.0、独立kernel・statement matching・sandbox exportの一致を確認済み、v4.36.0のlake comparatorは当時実行中。受講者に17M行の全再ビルドを課さず小規模例を用いる。11/26公開の可読版／compact版は別の環境での実装・検証報告として記録し、11/28追記のYuによる可読版の第三者再ビルド・Lean kernel replay報告を別途記録する。Yuログの上流HEADの厳密な一致は未確認。別途Sutherlandの2026-11-27更新で固定コミットの短縮二版の独立別実装kernelによる再検証完了を確認した。Challengeのsorryは比較用であり、実際の証明の依存閉包に含まれないことを確認する。
3. **K1:** §17.4.3は認証済み元Lean証明とは別経路。引用されるK理論・étale比較・安定性・Hurewiczの原典を実際に照合し、逆極限とp=2,3、定数の絶対性を再計算する。成功するまで代替案を定理として教材に採用しない。原Lean経路と独立の責務表を持つ。
4. **演習:** A4/B3/C1は下限。Mellin・付値・Fock形式・Smith余長・Gram行列・Arakelov次数・合同イデアル・Kummer列・有限アーベルp群の位数・セル境界行列の捩れ・誤差の釣合いなど、各講の主要論証を自力再現できる問題と詳細解答を設計する。既存章の問題を転載しない。
5. **査読:** 新規講義は区分C。全主要証明・全演習の再計算、別観点からの再読、初出語・参照の検証を実施。第三者独立査読をしていないなら称さない。一般Hecke/保型L関数や非Abel数体のGRHへの無条件拡張を避ける。

**2026-12-19 18:58 JST ユーザー承認による完了条件の明確化（RHP限定）:** 第三者による独立査読の取得および外部Leanアーカイブの全再ビルドをPLAN完了の必須条件から除外する。同一担当者による数学的再計算・別観点再読、固定版ソースと原典の照合、実際の仮定供給と未立証部分の解消、対象リポジトリの必要なCIは維持する。「Liu v2の独立再計算」は既存の結論を鵜呑みにせず数学を再構成する意味であり、別の人間やエージェントの査読取得を指さない。過去の監査で第三者査読や再ビルドを未実施と記録した事実は変更せず、それだけを理由にdoneを保留しない。RHP以外の系列・共通規約は変更しない。

## 6. 状態と今後の更新

RHPはRHP1の実装に着手したためplans_progressへ移動。RHP.yamlにRHP1〜56を登録し、本文・メタデータ・査読・CI完了時のみcompletedにする。全講と横断監査完了時にplan_doneへ移す。講数は数学的証明のまとまりを基準に再評価してよく、実装後は既存IDを保護しつつ必要な追加・分割と参照同期を行う。

**12/13時点の52講（既存34講＋追加18講）**。11/28時点では34講を維持したが、新文献から具体的な未照合の中心問いを追加した。Yu自然言語版の原典・型照合、Sernau短縮版の比較査読、Adriazolaの次版、Rubinsteinの次版、専門家の原典照合・K1の検証結果が出れば、§18.7と責務表を版ごとに差分比較し、確かめられた論証だけを確定へ昇格させる。当時の全体講数はANF22+IWA20+AFR24+RHP52=118講。現行はANF22+IWA20+AFR24+RHP56=122講。

### 2026-12-19：最終講義の教材化と残責務

RHP51・52で測度・形式次数・モーメント、環間の比較、固定法の誤差、同一データのA/B/Cの組立て、五責務の到達点を教材化。系列manifestで52講の実装状態を管理する。教材の講義完了と自然言語証明の全責務の解消を区別し、本PLANは引き続き plans_progress に保持する。残る確認事項は、Kato原典の直接照合、PCVB-V15/D-11の環比較と局所仮定、PCVB-V13/Fth-2、PCVB-D-9、GC-1.9、GC-1.0、canonicalの同一許容データでの構成責務、Liu v2全体の独立再計算など。別経路の認証をこれらの解消とみなさない。


### 2026-12-19再設計：保型経路とERH・Artin正則性を分冊

- [Adriazola 12/17固定版](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/tree/5a695b7518e8c81ba9a92c0bb457d55a9b291149)（旧固定版4996191から4コミット進行）、[§13全区間評価](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/JustRH/sec13_period_slopes.tex)、[§18組立て](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/JustRH/sec18_assembly.tex)、[有限不等式のLean・鋭い指数損失例](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/tree/5a695b7518e8c81ba9a92c0bb457d55a9b291149/audit/full_interval_slopes)をRHP53–54で扱う。保持率a=1/2、Gram誤差ゼロなら損失≤U+2ℓで、全指数損失が保持方向に集中しうる。有限不等式のLean検証は点ごとのframe比較を仮定し、theta族・一様尺度・ゼータ零点への適用を証明していない。
- [Paper 1](https://arxiv.org/abs/2612.19682) と [JustRH-Lean固定版](https://github.com/jimjamzola/JustRH-Lean/tree/288e5cf1ae313f04122e1276fb7ada73cf6c1939)：Hypothesis 6.1 ⇒ RH。12/10のNadiminti独立再現336モジュールは条件付き命題の検証。 [Paper 2](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/Paper_2_Automorphic_Periods/Paper_2_Automorphic_Periods.pdf) は12/17公開を確認したが、当初PDF本文は未取得だったが、RHP55着手時に固定版の本文を取得し定理型、未証明入力、章粒度を再確認した。題名から仮定解消を推定しない。
- OpenAIのERHは[別系列ERH60講](../plans/DREAM_THEATER_EXTENDED_RIEMANN_HYPOTHESIS_OPENAI_PLAN.md)（family 384、12/12公開）に委ねる。既存未マージPR #5684の設計を現行mainに統合し、重複するRHP53以降のテンソル応用を作らない。[ATG76講](DREAM_THEATER_ARITHMETIC_TENSOR_GEOMETRY_PLAN.md)の一般理論からERH14–18への選択依存とし、ERHはRHP全56講を必修としない。
- 12/16 Liuの二つのArtin正則性・ERH証明（arXiv:2612.28560v1）とAlpöge–Anonymous–Claudeのproject 14の検証は[AHL24講](../plans/DREAM_THEATER_ARTIN_HOLOMORPHY_FROBENIUS_CORRELATIONS_PLAN.md)に委ねる。共通の12/14一般理論は[ATX48講](../plans/DREAM_THEATER_ARITHMETIC_TENSOR_SPECTRAL_HEIGHT_EXTENSION_PLAN.md)が所有。Artinの帯内の零点・極の位置と全平面での整関数性を区別する。Liu稿のLean形式化は進行中で、別版の独立認証を代用しない。
- RHP56と横断監査が完了した後にのみPLAN doneを判定。ERH/AHLの全講完了をRHPの完了条件にしない。原稿の更新で追加責務が必要なら理由付きで計画改訂する。

### RHP53–54の到達点

固定版JustRH §13の整数像部分格子、正規化指数費用、切断欠損積分、中心化射影、全区間の二次不等式と半階数での鋭い格子例を教材化した。FullInterval.leanの有限セル命題の仮定を区別した。実際の周期族に対する一様なGram条件、指数上界、Paper 2の番号付き結果の照合はRHP55で行い、算術入力の供給は残責務とする。

### RHP55–56の到達点（2026-12-19）

- Paper 2固定版（81頁、Git blob SHA 5b3269fcbef59d182e77d7890bb85e63f9146046）を取得し、本文のテキストとPDF内の番号付き参照先を照合。2.1–2.6、3.1–3.4、4.1–4.4、5.1–5.5、6.1/6.2/6.4、7.1–7.10、例8.1–8.4、A.1–A.4、B.1–B.5を識別（6.3は証明節）。PDFの目視組版確認と外部Leanの再ビルドは未実施。RHP55で単位上限・非圧縮・下端付き移送、符号付き局所行列式、源指数と七項の節点予算を再構成。一般圧縮・双対次数の全証明は対象外。
- RHP56でJustRH §18の粗い係数9、全区間の係数2、分母・指数費用、固定余裕、逆判定、窓と正規化を再計算。Paper 2 Hypothesis 7.9 ⇒ Theorem 7.10 ⇒ Paper 1 Hypothesis 6.1 ⇒ RH の条件付き連鎖と原版・可読版の形式証明を区別。実際のtheta族を供給する仮説7.9は未立証のまま。式(7.35)、(7.48)、補正係数と全条件の同時性が残る。
- 予定56講の教材実装と横断責務を区別する。上記のKato等の原典・環比較・canonical構成・Liu v2独立再計算の残件を閉じていないため、本PLANは plans_progress に保持し、ERH/AHLとは独立に完了判定する。次の予定講義はない。

### 2026-12-19 横断監査第1回：Kato・Allen–Newton–Thorne の原典と係数／環比較

担当：ChatGPT。同一担当の原典読解・数理再計算。第三者独立査読ではない。RHP51 §4–5 を局所改稿し、RHP52 §6–7・RHP56 の条件付き到達点を維持した。Adriazola の外部台帳の main は固定版 5a695b7518e8c81ba9a92c0bb457d55a9b291149 と一致した。原典確認の進展と外部台帳の行の完全解消は別に記録する。

#### PCVB-V4 / PCVB-D-12：Kato

- [Kato, Astérisque 295 (2004), §8.3 pp.181–182、§14.1–14.2 pp.234–235、§14.10(3) p.240](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=119) の本文テキストを直接取得して照合。PDF画像取得は失敗したため組版の目視は未実施。§14.2(1) の定理文を直接確認済みとする（原典の全証明を独立再計算済みとはしない）。
- 係数体 F は Fourier 係数で生成される数体。有限素点 λ 上の完備化 Fλ、整数環 Oλ、G_Q 安定 Oλ 格子 T、有限Abel拡大 K/Q、重さ k≥2 の newform、整数 1≤r≤k−1、2r≠k が対象。離散 Sel(K,T)⊂H¹(K,V/T) の有限性、ほとんどすべての λ での消滅。§14.2(2) の中心捻りの L 値非消滅を(1)へ混入させない。§14.1 は有理 H¹_f の離散係数への像を局所条件とする。無限素点は有理 H¹=0、ℓ 以外の有限素点は最大不分岐拡大への制限の核、ℓ 上は B_crys を係数に加えた H¹ への写像の核。
- 固定アーカイブ [KatoNOfKato.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/KatoEulerSystems/KatoNOfKato.lean) の KatoLitN/KatoN/KatoUseN と [QuotRepMk.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PublishedTheorems/QuotRepMk.lean) の IsSel/Sel/IsLat/coefField/Published.Kato を取得。IsLat は Z_l 有限生成・Q_l span 全体・整数スカラーに閉じる・Galois 安定を要求する。係数体が Fλ と同定されれば整数スカラー条件と有限生成により Oλ 格子となる（Z_l 生成元も Oλ 生成元となる）。標準格子が存在するというだけで指定 T の一致を主張しない。
- 同固定版 [Newform.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/Newform.lean) の Newform.Att/heckePoly は逆 Frobenius の特性多項式を用いる。原典 §14.10(3) の逆算術 Frobenius 規約と一致する方向である。良い素点 q で χ_l(Fr_q)=q とすれば V_f(e)(Fr_q^{-1})=q^{-e} V_f(Fr_q^{-1})、多項式は X²−a_q q^{-e}X+ε(q)q^{k−1−2e}。k=2e+1,r=e なら定数項は ε(q)、1≤e≤2e かつ 2e≠2e+1。これは符号・捻りの整合であり、実際の表現同型・Newform と原典の newform の同値には別の証明が必要。
- [BlochKatoSelmerVanishes.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean) の IsBK と [FiniteCohomology.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PadicHodgeTheory/FiniteCohomology.lean) の finiteCocycles を取得。away は慣性上の余境界、above は Bcr とのテンソル積での余境界、IsSel は有理局所余サイクルからの像を離散余境界まで要求する。原典と条件の型が対応する。局所分解群の選択・共役、アーカイブの Bcr と Fontaine B_crys の同定、連続コホモロジーの比較を完了したとはしない。

有限係数体上の有理消滅への橋（条件付きの再計算）：H¹_f(K,V) が係数体線形空間で、V→V/T の写像が Kato の有限 Sel(K,T) に入るとする。その像は ℓ 可除かつ有限 ℓ-primary 群なので零。任意の c∈Z¹_f と n≥1 について ℓ^{-n}c も局所条件を満たす。離散類が零なので、離散余境界の元を V に持ち上げて v_n∈V を取ると、全 g に対し ℓ^{-n}c(g)−(g v_n−v_n)∈T。よって c(g)−(g(ℓ^n v_n)−ℓ^n v_n)∈ℓ^n T。T は有限生成格子なので有界であり、誤差の sup ノルムは Cℓ^{-n} 以下。有限拡大上の V は完備有限次元、コンパクトな G_K 上の連続写像空間で V→C(G_K,V), v↦(g↦gv−v) の像は有限次元閉部分空間。したがって c は有理余境界である。この議論は V/T の有限性そのものと有理消滅を混同せず、係数と局所比較が成立する場合の橋を閉じる。二次指標 θ が切り出す拡大では θ=1、restriction–corestriction は次数2倍なので標数0の有理係数で制限は単射。局所条件の保存を仮定すれば二つの捻りの消滅を戻せる。

残件：実際の係数体同定・Galois表現の同型、局所周期環の同定・局所条件の輸送、代数閉包係数から有限拡大への連続性を含む降下、別途束ねられた Hecke 射影（IsLamFR2）の成立。Kato の原典定理文・局所条件の取得という作業単位は進展済みだが PCVB-V4/D-12 全体は未閉鎖。

#### PCVB-V15 / PCVB-D-11：原典内の素イデアルの降下

[Allen–Newton–Thorne, Compositio Math. 156 (2020), §3.2 Proposition 3.2、Definition 3.7、§4.1–4.2、Theorem 4.1](https://doi.org/10.1112/S0010437X20007484) を出版社本文で直接照合。P_S は R_S^univ の Frobenius 特性多項式係数で生成される部分環（有限環準同型）、J_S は P_S から指定 Hecke 環への写像の核。普遍 determinant ring と無条件に同一視しない。Proposition 3.2(i) は P_S=(R_S^univ)^(μ_2^d)、(ii) は絶対既約な特殊化における上の素イデアルの推移性とエタール性を与える。

原典内の持ち上げの再計算：p を定理4.1の点、q=p∩P_S とする。任意の Q⊂q に対し、整拡大 P_S→R_S^univ の lying-over と going-up で Q'⊂P'、Q'∩P_S=Q、P'∩P_S=q を得る。Proposition 3.2(ii) により γP'=p となる γ∈μ_2^d がある。γQ'⊂p、(γQ')∩P_S=Q（不変部分環を各 γ が固定）。Theorem 4.1 で J_S R_S^univ⊂γQ'、逆像を取って J_S⊂Q。これで原典の二環の間の指定点下の素イデアル持ち上げを条件付きで閉じた。原版 B から P_S への環・点・核の比較は別に必要であり、B の nilpotence まで得たとはしない。

原典の適用条件を §4.1–4.2 と Theorem 4.1(i)–(vi) に分けて確認：CM拡大の有限素点不分岐、所定のユニタリ群とレベル・残余条件、補助集合 S_a≠∅、各 ℓ 上で局所次数 > n(n−1)/2+1。n=3 では >4、n=4 では >7。残余成分は絶対既約・互いに非同型・共役自己双対の指定規約を満たす。定理4.1 の点は標数 ℓ、商の次元1、J_S R⊂p。R の素点では点の表現が自明で ℓ^N∥q_v−1 なら ℓ^N>n、S(B) では不分岐かつ Frobenius スカラー。残余表現の primitive、ζ_l∉L、指定円分拡大での Schur、残余像に位数ℓの商がないこと、ℓ>3、ℓ∤n も要求。Definition 3.7 の genericity は各 ℓ 上で慣性指標が相異なること、一つの慣性元で指標値が乗法的独立、分数体上絶対既約。相異なる α,α²,α³ は α²(s)α(s)^(-2)=1 なので前者から後者は従わない。

残件：原版の B,J,f と P_S,J_S,q の整合、必要な点の持ち上げと局所条件の全実現。原典の証明は Thorne 2015 の Cor.4.20 の多成分化に委ねる箇所を含むため、PCVB-D-9 の patching 全証明を独立再計算済みとはしない。

#### 残責務の継続順序

| ID | 今回の進展 | 次の成立条件 |
|---|---|---|
| PCVB-V4/D-12 | 原典定理文と局所条件を直接照合、有限係数体の消滅への橋を条件付き再計算 | 係数体・表現・周期環の同定、有限係数降下、射影 |
| PCVB-V15/D-11 | 原典定理と前提を直接照合、原典内部の素イデアル降下を再計算 | 原版 B,J,f との比較、全局所仮定 |
| PCVB-V13/Fth-2 | 外部台帳で依然未閉鎖 | 定数入力の生存線軌道の公式と特別ベクトルの収束評価の原典取得・適用 |
| PCVB-D-9 | ANT 内の patching 参照先を確認 | Thorne 2015 Cor.4.20 と Kisin 経路、実際のモジュール・環・局所変形問題の対応 |
| GC-1.9 / GC-1.0 | 未着手 | Harris–Taylor の相互法則の向き、Row0b の出典と修正案の照合 |
| canonical 同一データ構成 | 未閉鎖 | A_loc、F0–F7、I/R/G/F/K/Aux の存在と同時性 |
| Liu v2 独立再計算 | 未完了 | 全補題の依存・証明の再構成 |
| Paper 2 Hyp.7.9 | 未立証 | 式(7.35)、(7.48)と全条件を満たす同一 theta データ |

全56講 completed を維持する。原典取得・条件付き橋の解消によって自然言語全証明の閉包を宣言せず、横断監査ゲートの未充足のため PLAN は plans_progress に留める。

### 2026-12-19 横断監査第2回：Kato の係数・結晶周期環・有限係数降下

開始 17:55 JST。対象 PCVB-V4/D-12 の前回残件。固定アーカイブ 40e56bab026552e089d7afcfeff08d2defb9c005 の実定義を読み、原典 §14.1–14.2 の前回照合を出発点に論証を再計算した。外部 Lean 再ビルドや独立第三者査読ではない。

#### 1. 係数体と格子

[CoefFieldEq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/CoefFieldEq.lean) の coefF、[QuotRepMk.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PublishedTheorems/QuotRepMk.lean) の coefField/IsLat、[Newform.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/Newform.lean) の a/Att を確認。

古典的な正規化 newform f の数体 F=Q(a_j:j≥1) を同じ Fourier 係数の埋め込み i=ι⁻¹ で Qbar_l に写す。E=Q_l(i(a_j):j≥1) は有限拡大：F は有限次元であるから、増大する有限生成部分体は有限段で止まり、F を生成する有限個の a_j を選べる。E は有限 Q_l 拡大なので完備・閉。i(F)⊂E から閉包⊂E。逆に i(F) の閉包は体（非零点で逆元演算は連続）で、Q_l と全 i(a_j) を含むので E⊂閉包。従って E=F_λ（選択した埋め込みの像として）。coefF f と coefField g の式も同じ f=g.f なら同一。古典的 newform であること自体の証明とは区別する。

IsLat の fg・span・int・stable に対し、有限生成 Z_l 加群 T はコンパクトで閉、Q_l 基底を T から選べるのでその Z_l 線形結合が開な格子をなし T は開。従って V/T は離散で各元は l-primary torsion（任意の v に対し十分大きい m で l^m v∈T）。int は O_E 全元による安定性。有限個の Z_l 生成元は O_E 生成元でもある。O_E は DVR、T は捩れなしなので自由で、E-span が E² であるから階数2。この条件は Kato が要求する格子と一致する。Galois作用の安定性は IsLat.stable が担う。

表現の同型：同じ古典的 newform に対する Kato/Deligne の半単純表現と Newform.Att の半単純表現が逆算術 Frobenius で同じ多項式を持つ場合、有限例外集合外の Frobenius 共役類の稠密性と連続性から全群で跡が一致する。標数0の Brauer–Nesbitt により Qbar_l 上で同型。参考 [Kedlaya, Weil cohomology, §9](https://kskedlaya.org/weil-cohom/chapter-9.html)。同型行列の有限個の成分を係数体に添加すれば同型は有限拡大上で定義される。これは同じ古典的 newform・連続・半単純・Frobenius 規約の仮定の下での同定。Newform の cofinite 固有値条件と Primitive の Petersson 直交条件から古典的 newform を得る論証、および実際の供給経路の照合を残す。KatoLitN/KatoN/KatoLitO/KatoO と Published.Kato の論理型は異なり、存在する V の帰結を条件化した版を無条件の表現存在の供給に読み替えない。

#### 2. Bcr と Fontaine の B_cris：具体的構成までの比較

前回の「抽象周期環との同定」を以下の構成で閉じる。

| 段階 | 固定アーカイブの実定義・検証 |
|---|---|
| Tilt、Ainf、θ | [SpanNatCastLeComap.lean L86–90, L203](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CrystallinePeriods/SpanNatCastLeComap.lean#L86-L90) の PreTilt、WittVector、AinfInv と FontaineTheta |
| 分冪と完備化 | [TruncLogEqOfPowEqZero.lean L171–186](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CrystallinePeriods/TruncLogEqOfPowEqZero.lean#L171-L186) の AinfInv.gamma、acrisZero、Acris |
| 対数と局所化 | [同 L216–280](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CrystallinePeriods/TruncLogEqOfPowEqZero.lean#L216-L280) の logPartial/log/logTeich/periods/Bcris |
| 一つの周期だけを逆にする比較 | [Period.lean L88–156](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CrystallinePeriods/Period.lean#L88-L156) の IsPrimitive.isLocalization_away、Bcris.isLocalization_away_alt、map_t |
| 基礎環と作用 | [InstIsAdicCompleteOCSpanSingletonSetCast.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/AdicCompletionLocal/InstIsAdicCompleteOCSpanSingletonSetCast.lean) の OC=PadicComplexInt、Per.Ainf/Acris/Bcris、σO、σB |
| 抽象データとの結合 | [LocTied.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/AdicCompletionLocal/LocTied.lean) の eB,zB,actB、[ExistsLocalPrimeAinf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsLocalPrimeAinf.lean) の prime/tied/exists_locPrime_tied、[FiniteCohomology.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PadicHodgeTheory/FiniteCohomology.lean) の PP/AIP/tiedP/Bcr/actC |

標準構成の比較資料は [Anschütz, Lectures on the Fargues–Fontaine curve, Definition 4.11, p.25](https://janschuetz.perso.math.cnrs.fr/skripte/vorlesung_the_curve.pdf#page=25)（本文・ページ画像確認）。[O'Desky の定義 PHT.D253](https://andrewodesky.com/rh/lean/Reformulated.AutPerF.BdRPlus/) は対応の索引に使い、同ページの査読未完表示を尊重する。

具体計算：R=O_{C_l}、Ainf=W_l(R^flat)、θ は Fontaine 写像。acrisZero は ker θ の全 x の x^m/m! を Ainf[1/l] 内で添加した代数。ker θ=(ξ) なら x=aξ に対して x^m/m!=a^m ξ^m/m! なので、全 x を添加する定義と ξ だけを用いる標準定義は一致する。逆包含は x=ξ。両者の l-adic 完備化は同じ A_cris。logPartial の k 番目（k=0 始まり）は (-1)^k k! γ_{k+1}([ε]-1)=(-1)^k([ε]-1)^{k+1}/(k+1)。k≥l^n なら l^n が k! を割り、以後の各項は l^n A_cris^0 に属する。各商環 mod l^n で安定するので定義された log は標準 t と同じ対数の l-adic 極限。原始的な別の ε' は ε^a (a∈Z_l^×) で、logTeich_padicPow は t'=at を与える。a は B_cris^+ の単元。従って全原始周期を逆にする局所化と一つの t を逆にする局所化は互いの普遍性で同型である。この比較は単なる文字列一致ではない。Galois作用は O_C から tilt→Witt→分冪→完備化→局所化へ誘導される。分冪の像は σ(x^m/m!)=σ(x)^m/m!、各 mod l^n の写像は一致し、局所化で σ(t)=χ_l(σ)t。よって標準 B_cris の作用を得る。

LocTied.eB は PP.R.B から Per.Bcris への環同型で、zB は Z_l 上の一致、actB は G_Q_l 作用の可換性。任意の q∈Q_l は l^{-m}z と書けるため eB(q)=q が従う（両環で l は可逆）。従って Q_l 線形同型として使える。V⊗_{Q_l}Bcr から V⊗_{Q_l}B_cris へ U=id⊗eB を適用すると、純テンソルで U((ρ(g)⊗σ(g))(v⊗b))=ρ(g)v⊗σ(g)eB(b)=(ρ(g)⊗σ(g))U(v⊗b)。また U(c(g)⊗1)=c(g)⊗1。ゆえに結晶的な余境界の証人は両方向に移せる。これで選択された PP の内部抽象環を標準構成と同定し、その局所余境界条件を比較する数学的橋を閉じた。原典の全 p-adic Hodge 理論の独立再証明や外部 Lean の kernel replay は行っていない。

#### 3. 局所選択・連続コホモロジーと有限係数体への降下

[SeparatedDvrSecondCohomologyMem.lean L42–66](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/ReciprocityTheory/GaloisValuations/SeparatedDvrSecondCohomologyMem.lean#L42-L66) の ReciprocityTheory.Gal.Z1 は連続性と c(gh)=c(g)+ρ(g)c(h) を同時に要求し、B1 は d0 の像、H1 は Z1 をその中の余境界で割る。別名前空間 ReciprocityTheory.Def の局所定数コホモロジーと混同しない。IsLat の開性から離散商の位相も一致する。

(a) 分解群を一つ選ぶ場合と全て選ぶ場合。c(hgh⁻¹)=ρ(h)c(g)+(1−ρ(hgh⁻¹))c(h) は c(hg)+ρ(hg)c(h⁻¹) と c(h⁻¹)=−ρ(h⁻¹)c(h) から従う。慣性群 I 上で c(g)=ρ(g)v−v なら I'=hIh⁻¹ 上の証人は ρ(h)v−c(h)。同じ局所埋め込み τ:K→Qbar_l を延長する j,j' は j'=j∘h⁻¹ と書けるので、decJ の元 (g,σ) を (hgh⁻¹,σ) へ移す。周期環上では作用の第二因子 σ が変わらないため、証人 x は (ρ(h)⊗id)x−c(h)⊗1 へ移せる。IsSelAll の全選択と IsSel/IsBK の存在選択の数学的差はこの共役によって解消する（存在する延長・付値を選ぶ標準の代数閉包/分解群の性質を使用）。無限素点の s²=1 なら c(s)+ρ(s)c(s)=0 なので v=−c(s)/2 に対して ρ(s)v−v=c(s)。ℓ=2 も有理係数では2が可逆。V/T へ写せば無限素点の離散条件を満たす。

(b) decJ の局所群との対応。jΩ は Qbar_l 内の Q 上代数的な元全体（代数閉体 Ω が Q の代数閉包であるため）。Q_l の任意の有限拡大の元 α の最小多項式は標数0で分離的。係数を Q で十分精密に近似すれば、Hensel の根の近似により α の任意に近くに Q 上代数的な根を取れる。従って jΩ は Qbar_l に稠密。付値を保つ大域自己同型はこの稠密埋め込みを介して完備化 C_l に一意に延長し、Q_l を固定するので Qbar_l を保つ。逆に τ(K) を固定する局所自己同型は Q 上代数的な元を保ち jΩ 上へ制限できる。これで decJ の各射影は指定の局所絶対Galois群と大域分解群の同型を与える。局所→大域の制限は有限個の代数的元の固定群を開集合に戻すので連続、コンパクト群から Hausdorff 群への全単射なので逆も連続。ℓ 以外の有限素点でも対応する分解群・慣性群の標準同定を用いる。数学的比較はここまで。固定ソースの位相インスタンスの全等値検査は未実施。

(c) 代数閉包係数の有限降下。E/Q_l 有限上で定義された表現 ρ、コンパクト G、連続 c:G→Qbar_l^d を取る。E の有限拡大は各次数で有限個（Krasner による標準結果、[Davtorsky, Algebraic Number Theory, Local Fields](https://web.ma.utexas.edu/users/gdavtor/notes/alg_nt_notes.pdf#page=36)）。固定代数閉包内の埋め込みも有限なので全有限拡大を E_i と可算列挙できる。H_i={g:c(g)∈E_i^d} は E_i が完備で閉、c が連続なので閉。c(gh) の式と逆元の式、ρ(g)∈GL_d(E) により部分群。全 G を被覆するので Baire の定理によりある H_i は内部を持つ。部分群だから開、コンパクト性から有限指数。左剰余類代表 g_1,…,g_m を取り、その c(g_j) の全成分を E_i へ添加した有限拡大 E_0 を作る。g=g_j h なら c(g)=c(g_j)+ρ(g_j)c(h)∈E_0^d。連続性だけで任意のコンパクト部分集合が有限体に入ると誤推論せず、余サイクルの閉部分群構造を使用した。

(d) 局所証人の降下と基礎体への戻し。Qbar_l の E_0 線形基底に 1 を含め、1 成分を取る E_0 線形写像 r:Qbar_l→E_0 を選ぶ。r|E_0=id。ρ の成分は E にあるため r(ρ(g)v)=ρ(g)r(v)。不分岐証人に r を適用する。結晶条件の証人 x' は代数的テンソル積 Qbar_l^d⊗_{Q_l}B_cris の元で、r⊗id を作用させれば同じ可換性により証人が E_0^d⊗B_cris に降下する。この操作は有限テンソルの等式にのみ用い、r の連続性や無限完備テンソルへの延長を仮定しない。大域 c は既に E_0^d 値で誘導位相について連続。次に E_0 の E 基底 b_1,…,b_s で各座標を展開し、c=Σ b_i c_i と書く。成分射影 E_0→E は有限次元局所体線形写像なので連続。各 c_i は同じ局所条件を満たす E 係数の連続余サイクル。Kato の有限性から前回再計算した有理消滅の橋を E 上で適用すれば c_i(g)=ρ(g)v_i−v_i。よって c(g)=ρ(g)(Σ b_i v_i)−Σ b_i v_i。これで有限拡大への降下・基礎体での消滅から代数閉包係数への移送を閉じた。

(e) 有限位数指標による捻り。指標 φ が有限円分拡大 K/Q で自明なら、両表現の K への制限が同じ。有限拡大への制限で慣性上の余境界および周期環上の余境界が保存される。従って K 上で Kato を適用し、restriction–corestriction の合成が [K:Q] 倍であることから Q 上へ戻せる。標数0なので [K:Q] は可逆。KatoTwoW の二次指標 θ ではこの次数は1または2。KatoUse の KillsMu M は円分体上の自明性として読む場合にこの橋が成立する（実際の Used/KillsMu の全供給条件の追跡は次回）。

#### 4. 判定と未解消の入力

- 同一古典的 newform の係数体と格子の一致、Bcr の具体構成・Galois作用の一致、共役による局所選択の移送、有限係数体降下を数学的に閉じた。RHP51 §5 へ係数体・線形射影と極限の説明を反映した。
- 原典の newform と Lean の Newform/Primitive の比較（特に cofinite 固有値条件と old-space に対する直交性）、同一表現への半単純性・連続性の実供給、KatoUse/KatoTwoW の実際の円分拡大と Used/WitAQ の条件、Hecke 射影 IsLamFR2 の独立の構成は未解消。外部台帳 PCVB-V4/D-12 の行全体を閉じない。
- ここでの数学的同定は既存 Lean の型を読んだことと独立に再ビルドしたことを区別する。定義比較の根拠を記録したが全依存宣言の独立 kernel 検証を行っていない。Kato原典PDFの再取得は今回失敗（前回の定理文照合を参照）。
- 次の実作業：Newform/Primitive の古典的 newform への橋と射影の供給元を特定する。その後 PCVB-V15/D-11・PCVB-D-9 の原版環と patching の比較へ進む。その他の責務の状態は第1回表を維持する。56講 completed、予定講義0、PLANは plans_progress。

### 2026-12-19 横断監査第3回：古典的新形式・有限指標捻り・Hecke射影

対象は第2回で残した Newform/Primitive の数学的比較、KatoUse への適用、および射影の供給経路。参照する Lean 版は引き続き 40e56bab026552e089d7afcfeff08d2defb9c005。PCVB-V4/D-12 全体の解消とは区別する。

#### 1. Newform と Primitive の古典的比較

- [Newform.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/Newform.lean) の HasChar は Γ₀(M) の右下成分 d に χ(d) を作用させる規約。IsEigAt は p∤M の Hecke 作用の q 展開係数条件。Newform.new は真の約数 M' の任意の χ' について、ほとんど全ての素数 p で f と固有値が一致する尖点形式 g が零であることを要求する。
- [CoefFieldEq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LiteratureResults/CoefFieldEq.lean) の Primitive.new は χ' をレベル M に引き上げたものが χ となる場合の dil d g への Petersson 直交条件。pet は SL₂(Z)/Γ₁(M) の剰余類ごとに基本領域で積分する式、dil d g は g(dz)。Primitive.eig は良い素数で固有値の存在、one は a₁=1。
- 文献：[Stein, Modular Forms: A Computational Approach, §9.1–9.2, Theorem 9.4](https://www.wstein.org/books/modform/modform/newforms.html#atkin-lehner-li-theory) の Γ₁(N) と指標別の古典的分解、[Diamond–Im, Modular forms and modular curves, Theorem 6.2.3, Corollary 6.3.1, Remarks 6.3.3–4, pp.62–64](https://www.math.mcgill.ca/darmon/courses/16-17/mf/Diamond-Im.pdf#page=25) の異レベルを含む強重複度1を本文で照合。Diamond–Im のPDF画像取得は失敗。Li (1975), DOI 10.1007/BF01344466 の本文は取得できず、原論文全証明の再計算ではない。

数学的な橋：重さ k≥2、レベル M>0、指標 χ の尖点形式空間を、真の新形式 h の引き上げ h(dz)（h のレベル L|M、d|M/L、指標は χ に引き上がる）の直和に分解する。p∤M なら p∤d。h(dz) の n 番係数は d|n のとき a_{n/d}(h)、それ以外は 0。d∤n なら d∤pn かつ p|n でも d∤n/p。d|n なら q=n/d として、Hecke の二項は a_{pq}(h)+χ_L(p)p^{k-1}a_{q/p}(h)（p∤q では第二項0）。χ_L(p)=χ(p) だから a_p(h)a_q(h) となる。よって引き上げは良い素数で固有値を保存する。

Newform.eig を各直和成分へ射影すると、係数が非零の成分 h(dz) は全て p∤M で a_p(h)=a_p(f)。もし L<M なら h 自身（非零、a₁(h)=1）は Newform.new の低レベル反例となる。従って L=M かつ d=1。強重複度1により該当する正規化新形式は高々1個。f の a₁=1 から係数は1。ゆえに f は古典的正規化新形式であり、old 空間と直交する。Primitive.eig の存在する固有値も n=1 の IsEigAt から a_p(f) と一致する。

逆に Primitive の直交条件は χ 成分の old 空間全体に対する直交だから f は new 空間にある。良い素数での共通固有ベクトル・a₁=1 から全 Hecke に対する正規化新形式になる。真の約数 M' の任意の χ' を持つ g が cofinite 固有値条件を満たすと仮定し、g≠0 なら g の古典的分解からレベル L|M'<M の新形式 h を一つ取れる。有限例外集合（M,M' の素因子も含む）外で a_p(h)=a_p(f)。異レベル・異指標を許す強重複度1に矛盾する。従って g=0。この逆方向では同一レベルの強重複度1だけでは足りない。ペテルソン積分の剰余類表示は通常の商領域積分（中心の有限重複があっても一定の正の倍率）と直交零条件を共有する。q 展開原理と古典的 Hecke 係数公式を使用した数学的比較であり、mathlib の全積分・作用定義を kernel 上で同定したという主張ではない。

#### 2. KatoUse への有限指標捻りの橋

[KatoUse.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean) は ℓ≠2、e≥1、W の連続性、f.Att による Wχ_l^{-e} の付随性、M≥1 と KillsMu M φ を仮定し、Wφ の BlochKatoSelmerVanishes を要求する。[BlochKatoSelmerVanishes.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean) の KillsMu は全 M 乗根を固定する元で φ=1、tw_val はスカラー倍、IsBK は ℓ 外の慣性余境界と ℓ 上の結晶周期環上の余境界。従って K=Q(μ_M) は有限アーベル拡大であり、φ は Gal(K/Q) を経由する有限像の連続指標。M=1 も K=Q としてよい。

前回の係数・局所条件比較と上の newform 比較の下で、古典的付随半単純連続表現 V_f と Wχ_l^{-e} は逆算術 Frobenius の多項式がほとんど全ての素点で一致する。Chebotarev と標数0の Brauer–Nesbitt を適用する際の半単純性は f.Att の IsSSRep および古典的 V_f の半単純性から得る。よって W≅V_f(e)（同型は有限係数拡大に含まれる）。k=2e+1 では r=e が 1≤e≤k−1, 2e≠k を満たす。V_f の係数体で安定格子を選ぶにはコンパクトな表現像の下で標準格子の全移動の和を取り、有限次元局所体で像の有界性からある有界格子内に含まれることを使う。和は整数環の有限生成加群で全空間を張り安定である。第2回の有限性→有理消滅、有限係数への降下・拡大の論証を K に適用できる。

Wφ の任意の有理 Selmer cocycle c の K への制限は W の制限上の Selmer cocycle である（φ|G_K=1、局所条件は制限で保存）。従って制限は余境界。これを大域へ戻す際は、H=G_K 上で c(h)=ρ(h)v−v となる v を引いて c'|H=0 とする。c'(gh)=c'(g) かつ c'(hg)=ρ(h)c'(g)=c'(g(g⁻¹hg))=c'(g) なので c' は有限商 Δ=G_Q/H 上の V^H 値 cocycle。S=Σ_{s∈Δ}c'(s) とおくと Σ_s c'(ts)=S=|Δ|c'(t)+ρ(t)S。従って c'(t)=ρ(t)(−S/|Δ|)−(−S/|Δ|)。標数0だから |Δ| は可逆。これで KatoUse の結論に必要な大域余境界を得る。OrdPoly を仮定する KatoUseN も、同じ強い Published.Kato の数学的入力を使う限り適用範囲内。

注意：上記は原典の定理14.2(1)と古典的付随表現の存在を入力とした数学的な KatoUse 導出である。KatoNOfKato.lean の KatoLitN/KatoN の ∃V, Continuous V ∧ Att ∧ OrdPoly → ... という含意の型だけから、仮定を満たす V の存在を取り出したわけではない。KatoTwoW の Used/WitAQ の供給元、実際の呼出しでの一致、個々の外部定理の kernel 確認は引き続き対象。

#### 3. Hecke射影の実供給本体と整数化の検算

[ExistsAdmissibleHeckeProjectionNonvanishingStatement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsAdmissibleHeckeProjectionNonvanishingStatement.lean) の GlobalTheory.T.exists_admissible_hecke_projection_nonvanishing は、同版の [ExistsAdmissibleHeckeProjectionNonvanishing.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsAdmissibleHeckeProjectionNonvanishing.lean) の GlobalTheory.AdmProj.exists_admissible_hecke_projection_nonvanishing_alt へ委譲する。後者は単なる仮定宣言ではなく証明本体を持つ。入力には admissible 作用素 P、固有値評価 ev(P)=1、分解の射影 π_i・埋込み σ_i と直交関係 π_iσ_j=δ_ij id、P(x)=Σ_iσ_iπ_i(x)、Galois・Hecke 共変条件、有限支持の lam と合同評価がある。これらを Kato の Selmer 消滅だけから得たわけではない。

本体は GlobalTheory.LamChi.exists_pr_isLamFR から pr₀ と係数 κ_i を得て、pr₀(b)=Σ_iκ_iπ_i(1⊗b) の表示で加法・Z_l 線形性・Galois 作用・admitted Hecke 作用との可換性を示す。例えば T が admitted なら π_i(Tx)=ev(T)π_i(x) より pr₀(Tb)=Σ_iκ_i ev(T)π_i(1⊗b)=ev(T)pr₀(b)。次に B_free_finite で B の有限 Z_l 基底 (b_j) を選ぶ。全ての i=0,1 と j に対し |pr₀(b_j)_i|_l≤S=Σ_{j,i}|pr₀(b_j)_i|_l。S≤ℓ^a となる a≥0 を選び pr=ℓ^a pr₀ とすれば、各基底成分の絶対値は ℓ^{-a}|pr₀(b_j)_i|_l≤1。有限個の整数を含む拡大係数環 cf.O を exists_coef_ge_finset で選び、元の係数環と W の行列成分も含める。任意の b∈B は b=Σ_j z_j b_j, z_j∈Z_l と書けるので pr(b)_i=Σ_j z_j pr(b_j)_i∈cf.O。a は基底全体に共通で b に依存しない。共変性はスカラー倍で保たれる。

[IsLamFROfIsLamF.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Foundations/IsLamFROfIsLamF.lean) の IsLamFR は有限支持・固定条件、単位ノルムの per(n) の合同整合、指定された InChi/IsThB に対する誤差合同を要求する。[IsLamFR2.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Foundations/IsLamFR2.lean) は更に diamond 作用の固有条件を追加する。元の誤差 δ=lam(seqN(φ))−per(n)pr₀(b)_1 に対し lam'=ℓ^a lam と pr=ℓ^a pr₀ を同時に採用すると δ'=ℓ^aδ、|δ'|_l=ℓ^{-a}|δ|_l≤|δ|_l。従って既存の合同精度 n−cL を損なわず IsLamFR を移送し、diamond 条件を付加して IsLamFR2 が得られる。lam だけ又は pr だけを整数化してはならない。

ただし theorem 名に nonvanishing が含まれても、結論の IsLamFR2 自体には pr≠0 という命題はない。例えば pr=0, lam=0, per(n)=1 はこの局所的条件を満たし得る。実際の非零性は適用側の非零固有汎関数・入力元・合同精度から示す必要がある。例えば固定 b の適合する φ_n で |lam'(seqN(φ_n))|_l≥η>0 が任意に大きな n に成立し、pr(b)_1=0 とすれば合同の上界 ℓ^{-(n-cL)}→0 と矛盾する。ここではその η を供給したわけではない。

判定：射影定理の wrapper→証明本体、pr₀ の共変性・有限基底での一様整数化・IsLamFR2 へのスカラー移送まで独立に数学を再計算。LamChi.exists_pr_isLamFR 自身の証明・その前提（P,π,σ,lam）の供給と実際の非零入力、B_free_finite 等の全依存は未監査。PCVB-V4/D-12 を閉じない。第2回から進んだのは newform の数学的同定、強い Kato 入力からの有限指標捻り導出、および射影本体の後半。教材の定理・演習・講義 status は変更なし。この監査は同一担当者の再計算と再読であり、第三者独立査読・Lean 再ビルドではない。

次の着手は KatoTwoW / LamChi の入力供給を特定し、PCVB-V15/D-11・PCVB-D-9 の実際の変形環の比較へ進む。PLAN は plans_progress のまま。

### 2026-12-19 横断監査第4回：PCVB-V15/D-11・D-9 の変形環と内部パッチング

対象は固定版 40e56bab026552e089d7afcfeff08d2defb9c005 の実際の P1core / pFromAut / pmodEx。外部台帳は [S4-kato-thorne.md](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/literature/S4-kato-thorne.md) と [Literature_Ledger.tsv](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/literature/Literature_Ledger.tsv) を参照。V15/D-11 は環・仮定の比較が必要、D-9 は pmodEx の直接原典未特定。ここでは原典との比較と、別の内部証明経路の監査を分離する。

#### 1. 外部定理をそのまま適用できる範囲

[Thorne, Automorphy lifting for residually reducible l-adic Galois representations, author manuscript 2014, §4.6 pp.46–48](https://www.dpmms.cam.ac.uk/~jat58/reducible_lifting.pdf#page=47) の定理4.19・系4.20を本文とページ画像で照合。定理4.19は残余表現の絶対既約な二成分への分解、generic point の絶対既約性、局所指標の相異性と局所次数、補助素点の条件、分数体の一致、Taylor–Wiles data と一様に有界な捩れ部分を仮定する。系4.20の忠実平坦降下は、上の環で J の冪が零なら下の環でも同じ冪が零になることを使う。任意の Q⊂p に対し Q を含む側の最小素イデアル q₀⊂Q を選ぶと J⊂q₀⊂Q。これは二成分の場合の定理であり、原版の n=3,4 個の相異なる一次元成分に直接適用できない。

[Kisin 2009, Moduli of finite flat group schemes, and modularity, §3.3, Proposition 3.3.1, Lemma 3.3.4, pp.1157–1159](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n3-p03-p.pdf#page=75) も本文・ページ画像で照合。命題3.3.1は O 上の平坦な完備局所整域 B（次元 d+1、B[1/p] が形式的に滑らか）、非零 M、各 n の R_n と M_n から R と M への全射、変数 y_1,…,y_h による特殊化、有限自由性と群環型 annihilator の包含、B 上 h+j−d 変数の冪級数環からの全射を仮定する。極限の次元計算は h+j+1=(d+1)+(h+j−d)。これと有限性・正則性による忠実射影加群の議論を組み合わせる。原版 pmodEx は任意の f で局所化した環、超フィルター、近似 annihilator の根基包含を扱うため、命題3.3.1と同じ命題ではない。Taylor–Wiles 系統の比較原典として位置づけ、D-9 に対する一対一の外部定理同定は未解消とする。

#### 2. 原版 determinant ring と Allen–Newton–Thorne の表現変形環の比較

[UniversalOrdinaryDeterminantRing.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/WeilGroupCharacters/UniversalOrdinaryDeterminantRing.lean) の Resid は chib の単射性を要求し、Pair は determinant D と順序付き局所指標 ψ、連続性・残余還元・極性・通常性・慣性条件を持つ。B は IsCO の対象環上でこの Pair を表現する普遍環である。Point の値域 A=K[[t]]（K は有限体）、ρ・対称極性形式・局所 flag・慣性条件から IsPt を定義する。NiceI は N1（指標相異・円分捻り回避）、TypeI（指定部分群上の絶対既約性）、N3（指定稠密条件での分離的特性多項式）、N4（円分捻り付き行列可換条件の消滅）の連言。P1core は、NiceI と IsPt の f:B→A について J⊂ker f なら全素イデアル q⊂ker f が J を含むという主張である。

前回の ANT 定理4.1との比較では、点の値域が K[[t]] であるだけで B/ker f の次元が1とはいえない（定数項への特殊化は次元0）。N1 の指標相異だけから一つの慣性元上の値の乗法的独立性も従わない（θ,θ² は相異なっても θ²/(θ)^2=1）。これは NiceI 全体の反例ではなく、個々の仮定を取り違えないための検算。ANT の残余 Schur・primitive 条件、局所次数・局所変形型、genericity、点の次元を原版の実データから示す作業が残る。

B の普遍性を用いて ANT 側の determinant subring P_S へ写すには、P_S が適切な IsCO 対象であり同じ残余・極性・順序付き局所指標・通常性・慣性を備える Pair を持つことが必要。写像 u:B→P_S が得られ、u(J)⊂J_S、p=ker f=u⁻¹(p_S)、任意の q⊂p に対し q_S⊂p_S で u⁻¹(q_S)=q となるものがあれば、ANT の J_S⊂q_S から b∈J ⇒ u(b)∈J_S⊂q_S ⇒ b∈q を導ける。前回の P_S⊂R_S の素イデアル持ち上げに加えて、この B→P_S の移送が必要である。単なる商写像では十分でない。例えば B=k[z], P=k, u(z)=0, J=(z), p=(z), q=(0) では u(J)=0 でも J⊄q。環同型や平坦性を推定しない。

#### 3. pFromAut の内部供給経路を実宣言から追跡

[PfromAut.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/PfromAut.lean) は pFromAut_of に norm, choice, arPl, b1Ar, b2Ar, raw を与える実定理。[TaylorWilesObstructionBound.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/TaylorWilesObstructionBound.lean) の PfromAut は CohP（局所・大域コホモロジーの有限性、局所 Tate 双対、Euler 標数、Greenberg–Wiles、Poitou–Tate、tame local）、n>0、指定素点集合、LocCFT、mod ℓ 円分指標が非自明な元、HasAut B J を入力として P1core と P3core を同時に結論する。HasAut は各 TWPl を備えた TWGrp について、TWAut の存在を要求する。ここで automorphic data が既に供給されたという主張ではない。

[PFromAutOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/PFromAutOf.lean) の chain_of では Norm により各点の係数環を有限単射局所写像 j_i で拡大し、Choice と ArPl から同じ補助素点データを選ぶ。HasAut から A を得る。Pt は固有値条件・B1・B2・determinant/ψ の整合と f_i を持つ。B1 の上界パラメータは n[L⁺:Q]+nq（q=T.q）、B2 は別の obstruction 条件であり、ANT の q−[L⁺:Q]n(n−1)/2 という自由階数公式とは同じ量ではない。[BoundW1Arithmetic.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/BoundW1Arithmetic.lean) と [TaylorWilesObstructionBound.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/TaylorWilesObstructionBound.lean) はそれぞれ b1abs、obstructionBound_of_duality による供給本体を呼ぶ。係数拡大 j'_i∘j_i が単射なので ker(j'_i∘j_i∘f_i)=ker f_i。従って raw の chain 結論を元の点へ戻せる。

P1core の場合、chain_of の長さ h=0 を採る。ker f は整域 K[[t]] への写像の核なので素イデアルである。TypeI の仮定から Det.typeIDisc が与える DiscSt を用い、開始素イデアルを ker f 自身に選ぶ（J⊂ker f）。chain 結論に q⊂ker f と DiscSt の条件を入力し J⊂q を得る。P3core の場合は隣接点をつなぐ各 thick 素イデアル、最初の stable 素イデアルにおける J の包含、終点の stable または thick 条件を使う。P1core を単に既成の ANT 定理の別名とみなさず、この内部経路で導出されていることを確認した。

[Raw.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/Raw.lean) → [RawMain.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/RawMain.lean) の raw_main coreBC は pro-ℓ 商への Resid/Pair/TWAut/Pt の降下と kernel 一致を実行する。[CoreBC.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/CoreBC.lean) では係数拡大・chain_tens と prime の持ち上げ、DiscSt/NonSS の比較を経て core に接続し、最後は素イデアルの contraction で元の J の包含を戻す。これらの全補助定理の内部証明は今回の完了対象ではない。

#### 4. PCVB-D-9 の pmodEx と近似 annihilator の検算

[PatchedSupportCompletions.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchedSupportCompletions.lean) の S5 は Λ,R の Noetherian 局所性、Λ の完備性と有限剰余体、有限個の冪級数変数 y、U≤atTop の ultrafilter、各有限商での最終的な自由性、X と M_N の商の間の両方向写像、近似 annihilator の仮定を要求する。kjIdeal は変数イデアルの k 乗と係数環の極大イデアルの j 乗の和である。S5 の X は Λ 上有限自由である一方、pmodEx 自体は有限生成までを要求する。

[PmodEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PmodEx.lean) の UpperTheory.V.Pa.Core.pmodEx は実証明であり、次の論理を持つ。

1. Λ の有限生成元は作用の整合から R 上の生成元でもある。各有限商での自由性から変数列の QRegAt を得る。M_N が R 上自由であると仮定しない。
2. exists_ultraLimit_pair_of_eventual_quotient_maps から Φ,Ψ と ΦΨ=f id, ΨΦ=f id を得る。S=R[1/f] 上では f が単元なので、Φ の逆は f⁻¹Ψ である。loc_of_pair はこの論理を localized module の条件へ移す。exists_patched_module が MM を、fibEquiv が特殊化の比較を供給する。BB は S の変数イデアルに関する完備化。
3. ii の生成元 r に対し共通の指数 e があり、各精度 j について U-almost all N で a M_N=0 かつ (fr)^e−a∈m_R^j。有限商を比較できる範囲で f^k(fr)^e x=f^k((fr)^e−a)x となるため、この差は対応する近似零条件を満たす。hann が要求する全精度の条件を満たして (fr)^e が MM を消す。BB で f が単元なので f^e r^e x=0 ⇒ r^e x=0。従って r∈rad(Ann_BB MM) の逆像となり、生成元全体を取れば ii⊂(rad(Ann_BB MM))∩R。この包含は ii 自体が MM を消すこと、又は ii=Ann MM を意味しない。

[AnnBc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/AnnBc.lean) の s5 は pmodEx を直接呼び、yPrime・pmDim・pmFib・pmMove・outOfNil で各点の完備化における support の次元・fiber・移動条件を得る。ann_bc の基礎は a∈Ann M なら b⊗m に対し a(b⊗m)=b⊗am=0 であること。テンソル積の全元は有限和なので Ann の像が base-changed module を消す。一般には逆包含や equality を使わない。

[LiftPt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/LiftPt.lean) の core は s4, rrEx, rmapsEx, spoCo, piKer, piSurj から quotient map を構成し、BC.chain_lift と lift_pt で点の kernel を合わせる。s5 へ freeN と eventual quotient maps、A.ex+1 という共通指数、ker/pol/ord/ine/q1/q2 の近似 annihilator を入力する。regular completion の次元は 1+D、変数数 nq の分だけ support 次元が 1+D+nq になる。chainAbs と galOut でこの support を比較し、patchedModule_annihilator_le_comap_iff_ideal_le によって元の ideal J の包含へ戻す。

#### 5. 判定と未確認

- V15/D-11: Thorne の二成分定理は直接適用不可。ANT との B→P_S の Pair・J・点・素イデアル鎖の比較は未証明。代替の内部 pFromAut から P1core への最終論理と主要供給経路を再構成した。HasAut の実際の供給、CohP/LocCFT と各局所条件の実現、Norm/Choice/ArPl・双対性・raw の全依存をなお監査する。
- D-9: Kisin 3.3.1 と原版の pmodEx は別命題。pmodEx の実証明を特定し、局所化による両方向写像の同型化と近似 annihilator の根基包含を再計算。exists_patched_module、ultralimit、有限商比較、QRegAt、s5・chainAbs・galOut の供給をまだ全件再計算していない。直接原典同定と内部全証明完了を宣言しない。
- 査読主体は同一担当者。原典の該当ページ画像・固定版ソースを照合した数学的な部分監査であり、第三者独立査読や Lean の再ビルドではない。RHPの講義本文・status は今回変更せず、PLAN は plans_progress。次は HasAut と各 patching input の実呼出し、KatoTwoW/LamChi の残入力を追い、その後 PCVB-V13/Fth-2 と GC-1.9/1.0 へ進む。

### 2026-12-19 横断監査第5回：KatoTwoW の実入力と LamChi の周期汎関数

開始18:59 JST。固定原版40e56bab026552e089d7afcfeff08d2defb9c005。第2〜4回の数学的比較を入力とし、実際の呼出しと条件の消費を追跡する。

#### 1. KatoTwo と KatoTwoW の二つの捻り

[KatoTwoOfUseN.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/KatoTwoOfUseN.lean) の Used は l_odd、e_pos、quad、imag、θ_ker、θ_sq、level、ord、irr などを持つ。第3回の KatoUse 導出に必要な W の連続性は Used.level.cont、e≥1 は Used.e_pos、ℓ≠2 は Used.l_odd が直接供給する。θ_ker は galOf Q K Ω との等式で、quad は [K:Q]=2、imag は全虚性を与える。標数0の二次体は Galois・アーベルであるため、Kato §14.2(1) の K を実際の K として選べる。θ の円分導手を改めて同定する必要はない。θ|G_K=1 なので (W⊗θ)|G_K=W|G_K。θ_sq だけから K との一致を推測せず θ_ker を使う。

f.Att が与える半単純性と逆算術 Frobenius 多項式を第2・3回の係数・新形式比較へ入力する。k=2e+1、r=e について k≥3、1≤r≤k−1、2r=k−1≠k。自明指標の捻りには K=Q を選び、二次指標の捻りには上記 K を選ぶ。c が W⊗θ の局所条件を満たす余サイクルなら制限後も満たす。K 上で Kato の有限性から有理 Selmer 消滅、有限係数降下を適用する。H=G_K、ρ=W⊗θ、c|H=δv として c'=c−δv を作ると c'|H=0。商 Δ=G_Q/H 上の V^H 値余サイクルとなり、Δ の非自明元 t に対し c'(t)+ρ(t)c'(t)=c'(t²)=0。w=−c'(t)/2 と置くと ρ(t)w−w=c'(t)。よって c=δ(v+w)。この計算は二次拡大への制限の単射性を具体的に再現する。ℓ=2 でも有理係数では2は可逆だが、実際の Used は ℓ≠2 を要求する。

以上から、古典的付随表現の存在・半単純性と原典 Kato §14.2(1)、第2〜3回の比較を用いる数学的導出では Used と f.Att で KatoTwo の結論を得られる。[KatoTwoW.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SphericalDecomposition/KatoTwoW.lean) の KatoTwoW は追加で WitAQ を仮定するため、同じ強い数学的入力からならその追加仮定を使わず結論できる。WitAQ の他の使用箇所まで不要と主張しない。また KatoLitN/KatoN の弱い含意型から表現存在を取り出す論理は採用しない。

#### 2. Used の供給と9次元随伴表現での消費

[UsedOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/UsedOf.lean) の used_of は CohInp、Dat、Marked、IsPt、TypeII、D.IsExt r W、Continuous W、Wfun との行列一致、det W=D.η、D.IsModular ι W から Used を構成する。θ は整数単元指標 D.η の係数拡大、ψ は Dirichlet 指標の Galois 化。θ_ker は D.η_ker、θ_sq は整数単元の平方が1、level と ord は typeII_ord、irr は typeII_irr_cyc から供給する。行列の trace 比較を再計算すると W(g) の跡は θ(g)r(g)₀₀+r(g)₂₂。残余対角成分が Ψ(g)、Ψ(g)⁻¹ と合同なら、その差は θ(g)(r₀₀−Ψ)+(r₂₂−Ψ⁻¹)。|θ|_ℓ=1 と非Archimedes三角不等式により差のノルムは二誤差の最大以下で1未満。これは used_of の red の実際の計算である。

[TypeIIOfBlochKatoLocalPoint.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SphericalDecomposition/TypeIIOfBlochKatoLocalPoint.lean) の typeII_of_blochKato_localPoint は typeII_facts から W, hext, hWc, hW, hWd を得て、同じ D・r・W と hmod を used_of へ供給し、kUse から hB1,hB2（W と W⊗θ の消滅）を得る。実際の消費先は随伴表現の2次元成分であり、Katoから随伴表現全体の消滅が直接出るわけではない。

[ReducibleThreeDim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/ReducibleThreeDim.lean) の pA/sA、pB/sB、pC を照合する。3×3行列 X に対し pA は行・列0,2の角ブロック、pC は中央成分、t=±1 の pB_t=(X₀₁+tX₁₂, X₂₁−tX₁₀)。sB_t(v) の非零候補成分は (0,1)=v₀、(1,0)=−tv₁、(1,2)=tv₀、(2,1)=v₁。pB_t sB_t=2 id、pB_t sB_{−t}=0。二つの符号を平均すると (0,1) は ((X₀₁+X₁₂)+(X₀₁−X₁₂))/2=X₀₁、(1,0) は (−(X₂₁−X₁₀)+(X₂₁+X₁₀))/2=X₁₀。他の二成分も (1,2)=(X₀₁+X₁₂−X₀₁+X₁₂)/2、(2,1)=(X₂₁−X₁₀+X₂₁+X₁₀)/2。従って4+2+2+1=9次元の直和分解であり、sA pA X+(sB_+pB_+ X+sB_-pB_- X)/2+pC X=X。原版は pB_ad/ad_sB で各成分の Galois 共変性を証明する。bk_map は余サイクルと不分岐条件・結晶周期環上の余境界証人を線形写像で移す。hB1,hB2 の余境界証人を x₁,x₂、別入力 hR と非正重み消滅の証人を xA,xC とすると、全体の証人は sA(xA)+(sB_+(x₁)+sB_-(x₂))/2+pC(xC)。線形性・作用との可換性から余境界を取る操作がこの和と可換。Katoの二つの結果がどこに必要かを実呼出しと再計算で確認した。

未確認：typeII_facts、typeII_ord、typeII_irr_cyc、hmod の供給元を全再計算したわけではなく、随伴成分 hR と非正重み消滅は別責務。KatoTwoW の追加仮定 WitAQ の全用途も対象外。Katoの数学的適用の橋と Used の実際の消費は以上で説明できるが、外部台帳の射影を含む PCVB-V4/D-12 全体の完了とはしない。

#### 3. LamChi の実証明と非零性の条件

[ApplyPolyOfStable.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ApplyPolyOfStable.lean) L169–334 の GlobalTheory.LamChi.exists_pr_isLamFR を取得。入力は前回の P, π_i, σ_i, ev に加え、局所三角行列条件 ρ(s)₁₀=0（分解群）、ρ(s)₁₁=1（慣性群）、有限集合 F 固定時の ρ(s)₀₀=χ_ℓ(s)^(w+1)、奇数重み w、有限支持 lam、固定性 FixIc、近似 Hecke 固有条件。結論は pr の表示と IsLamFR であり、pr≠0 ではない。

(1) χ 固有部分 chiPart の Hecke/Galois 不変性を作用の交換関係で得る。exists_period が C_ℓ 値線形汎関数 L、κ_i、per を供給する。ℓ進近似 λ_n(b)=lam(seqN(thN b)) に対し |λ_n(b)−L(b)|≤Cℓ^(−n)。近似固有条件 |λ_n(Tb)−ev(T)λ_n(b)|≤ℓ^(−(n−c₂)) を足し引きして、|L(Tb)−ev(T)L(b)|≤(C+ℓ^c₂+|ev(T)|C)ℓ^(−n)。全ての十分大きな n で成立するので左辺は零。P が admitted generator の多項式で ev(P)=1 のため、積の長さに関する帰納法と線形性で L(Pb)=L(b)。P(b)=Σσ_iπ_i(b) と Lσ_i(v)=per κ_i v₁ から L(b)=per·pr₀(b)₁、pr₀=Σκ_iπ_i。

(2) 慣性上の不変性：ρ(s) の第1行（添字0始まりで行1）は (0,1) なので (ρ(s)v)₁=v₁、π_i の共変性から L(sb)=L(b)。有限支持 lam の固定条件と係数への Galois 作用の比較から、λ_n(b) の各慣性自己同型 τ に対して |τλ_n−λ_n|≤Cℓ^(−n)。ここでは exists_inertiaFixed_near_almostFixed_coefficients の一様な指数損失を使用し、近似不変性だけで厳密固定を仮定しない。exists_fixed_near は ℓ^k C の逆のスケーリング（ℓ^k を掛けて整数化、最後に割る）により任意精度で FixIc の元を得る。

(3) 非零の L(b₀) を y とする枝では、FixIc の z_n を |z_n−y|≤ℓ^(−(n+1))|y| で選ぶ。非Archimedes性より |z_n|=|y|。a=z₀≠0、u=y/a、p_n=z_n/a と置くと |u|=|p_n|=1、|p_n−u|≤ℓ^(−(n+1))。p_n は固定体内の商なので FixIc を満たし、|p_(n+1)−p_n|≤max(ℓ^(−(n+2)),ℓ^(−(n+1)))≤ℓ^(−n)。L(b₀)=per·pr₀(b₀)₁≠0 から pr₀(b₀)₁≠0。t=a/pr₀(b₀)₁ とすれば L(b)=u·t pr₀(b)₁。r=t pr₀(b)₁ に対して |r|=|L(b)|≤C。従って |λ_n(b)−p_n r|≤max(Cℓ^(−n),|r|ℓ^(−n))≤Cℓ^(−n)。C≤ℓ^k を選べば要求合同精度 n−k を得る。L が χ 部分で恒等的に零なら、証明は明示的に t=0、u=1、p_n=1 を選び pr=0 とする。定理名から非零性を読み取れないことが証明本体でも確定した。

(4) [CuspFunctionalValueModPrimePowUniqueOddWeight.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CuspFunctionalValueModPrimePowUniqueOddWeight.lean) の isThB_coeff_cong は同じ Betti class の二つの theta q 展開の係数合同を供給する。異なる選択の q 展開を同一と仮定していない。有限支持 lam は係数有限和なので、一様に有界な係数倍率を考慮して合同評価に使う。第3回の整数化証明に以上の LamChi を接続する。

未確認：exists_period の供給（周期と Lσ_i の関係）、慣性固定元近似の一様指数、実際の P・π_i・σ_i・lam の構成、非零の L(b₀) を保証する実際の下界入力は残る。Kato と異なり IsLamFR 自体では非零性を保証しないので、非零入力の供給を別責務として保持する。

判定：KatoTwo の具体的適用に必要な Used のフィールドと実呼出し、9次元成分の消費、LamChi の証明後半（極限での固有性、慣性固定近似から周期規格化、合同の移送）を数学的に再計算した。既存本文・manifest・章 status は変更しない。第三者査読と外部Lean再ビルドはユーザー承認により完了ゲート外とするが、上記の数学的未解決は維持。次は exists_period と非零汎関数の供給、HasAut・極限加群、Rallis型公式へ進む。

### 2026-12-19 横断監査第6回：周期の構成、一様近似、Hecke射影と非零条件の実供給

固定原版は第5回と同じ。LamChi の残入力を実際の供給定理へ遡る。対象は PLAN の監査記録であり、講義本文・manifest は変更しない。

#### 1. exists_period の極限と周期の構成

[ExistsRestrict.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsRestrict.lean) の exists_limit と exists_period、[ExistsLinearLimitOfCompatibleFamily.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsLinearLimitOfCompatibleFamily.lean) を照合。B 内の b に対し各 n で関係 R(n,b,x) を満たす x_n が存在し、任意の連続する精度の選択の差が |x_(n+1)−x_n|≤Cℓ^(−n) である。m>n のとき望遠和と超距離三角不等式から |x_m−x_n|≤max_{n≤j<m} Cℓ^(−j)=Cℓ^(−n)。さらに x_n の代わりに任意の y∈R(n,b,−) を取っても同じ評価。完備体 C_ℓ に極限 Θ(b) が存在し、全ての選択について |Θ(b)−y|≤Cℓ^(−n)。a∈Z_ℓ の整数近似 a.appr(n) は |a.appr(n)−a|≤ℓ^(−n) で収束する。関係 R の線形結合互換性と積・和の連続性から Θ(ab+a'b')=aΘ(b)+a'Θ(b')。Qbar_ℓ は Z_ℓ から Q_ℓ への局所化と体拡大を通じて平坦なので B の包含をテンソルしても単射。像上の線形写像を補空間を選んで全空間に延長し L を得る。全空間での延長の一意性は要求しない。exists_limit は有限支持 lam の係数一様上界と IsThB の存在・隣接精度の合同・線形結合をこの関係に供給する。

exists_period の F 固定慣性部分群で ρ(s)e₀=χ_ℓ(s)^(w+1)e₀。[MemSpanEigenOfBaseChangeEigenStatement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/MemSpanEigenOfBaseChangeEigenStatement.lean) により σ_i(e₀) は整数固有ベクトルの係数拡大による張る空間に入る。[ThetaKillsFplusDiscreteForm.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ThetaKillsFplusDiscreteForm.lean) は integral_tate_inertia_cyclotomic_twist_torsion、theta 係数の共変性、同じ class の合同から、一様な c に対して ℓ^c φ.coeff(r)≡0 (mod ℓ^n) を得る。w=2e−1 なら w+1=2e>0。必要なレベル下限5は補助乗数5（ℓ=5なら7）で ℓ と互いに素なまま満たす。従って該当する整数固有ベクトルでは |λ_n(b)|≤Cℓ^(c−n)、極限は零。線形性から Lσ_i(e₀)=0。

[LineFunctionalEqPeriodMul.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LineFunctionalEqPeriodMul.lean) の証明本体では y_i=Lσ_i(e₁)、Lσ_i(v)=v₁y_i。全 y_i が零なら κ_i=0、per=1。そうでなければ y_j≠0 を選ぶ。有限支持の係数および σ_i(e₁) の有限個の純テンソル表示に現れる代数的係数を全て添加して有限拡大 E/Q_ℓ を取る。τ∈Gal(Qbar_ℓ/E) に対し共変性を与える s を選ぶと τ(y_i)=ρ(s)₁₁ y_i。τ(y_j)≠0 なので同じ倍率は非零、τ(y_i/y_j)=y_i/y_j。[AxLemma.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/GroundTheory/PAdicHodge/AxLemma.lean) の exists_eq_coe_of_forall_smul_eq（有限拡大の完備性と Ax–Sen–Tate 型固定体比較）から y_i/y_j∈E。Qbar_ℓ の稠密性で |a−y_j|<|y_j| となる a を取り、|a|=|y_j|、per=y_j/a、κ_i=a(y_i/y_j)。よって |per|=1 かつ Lσ_i(v)=per κ_i v₁。共通周期の式は非零の枝だけを仮定する必要はなく零の枝も閉じる。

#### 2. 慣性固定近似における一様定数

[BoundedOrbitHasNearbyFixedPoint.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/BoundedOrbitHasNearbyFixedPoint.lean) の ax_step と ax_lemma を再計算した。部分群 H の有限軌道 T の大きさ n が 2^k<n≤2^(k+1) のとき f(X)=∏_{z∈T}(X−z) は H 不変。q=n−2^k とし Hasse 微分 p=D^[q]f を取ると次数2^k、最高次係数 binom(n,q)。Taylor 展開の該当係数は n−q 個の (x−z) の積の和なので、軌道の変位≤r なら |p(x)|≤r^(2^k)。p の根のうち x に最も近い b を取ると |lc(p)| |b−x|^(2^k)≤|p(x)|（根の積表示）。ℓ進付値について v_ℓ(binomial(n,q))=Σ_{j≥1}(floor(n/ℓ^j)−floor(q/ℓ^j)−floor((n−q)/ℓ^j))≤floor(log_ℓ n) であり、各加数は0又は1、ℓ^j>n なら0。従って |binomial(n,q)|≥1/n。以上から |b−x|≤2^((k+1)/2^k)r。p の根集合は H 不変かつ高々2^k、b の変位も超距離三角不等式と Galois 等長性からこの上界以下。帰納法の倍率 C(k)=2^(4−(2k+4)/2^k) は C(0)=1、C(k+1)/C(k)=2^((k+1)/2^k)、C(k)≤16。初期の軌道は最小多項式の根集合に含まれるので有限。従って任意の H に対し |x−y|≤16r となる H 固定元 y が得られる。

[ExistsInertiaFixedNearAlmostFixedCoefficients.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsInertiaFixedNearAlmostFixedCoefficients.lean) の PerFix.exists_fixed_near は上記を inertiaC に適用する。16≤ℓ^c₁ と選ぶ。|x|≤1、変位≤ℓ^(−k)、k≤c₁ のとき y=0 で要求精度0を満たす。k>c₁ なら |x−y|≤16ℓ^(−k)≤ℓ^(−(k−c₁))≤1、ゆえに |y|≤1。定数は x、k、有限係数体の次数によらない。前回の単位周期 p_n の構成に必要な一様精度損失を、単なる近似不変性ではなくこの証明から供給できる。

#### 3. Hecke射影の具体的な入力

[HeckeProjectorNewformGaloisImage.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/HeckeProjectorNewformGaloisImage.lean) の heckeProj_newform は semisimple_potentials_at_newform_eigensystem → semisimple_tensor_of_semisimple_potentials → galois_representation_of_eigensystem を結合する。実際の呼出しは [AdmissibleFunctionalOfProjection.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/AdmissibleFunctionalOfProjection.lean)。hRho で ρ と三角条件、連続性、hFrob で例外有限集合と Frobenius 条件・既約性、hQuad で χ(d)=±1、hUnif で trace/det の一様近似を供給し hK3 から P,π,σ を取り出す。重み k=2e+1、e≥1、α の ℓ進ノルム1に対し |α²|=1。一方 a=k−1,k−2 は正で |χ(ℓ)ℓ^a|=ℓ^(−a)<1。従って両方の α²≠χ(ℓ)ℓ^a が成り立つ。レベル条件は hN,hMN,hlN で供給。hFin と hUb が有限支持 lam を作り、hEig が近似固有合同を供給して hAdm に渡す。[KatoGlobalAdmissibilityOfAdmissible.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/KatoGlobalAdmissibilityOfAdmissible.lean) で hK3 は上記 Hecke 射影定理に実際に特殊化される。[KatoGlobalUnitLawOfSmoothedClasses.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/KatoGlobalUnitLawOfSmoothedClasses.lean) と [ZetaUr.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/UnramifiedZeta/ZetaUr.lean) がこの系を組み立てる。名前だけではなく呼出しでの供給を確認した。ただし上記三つの semisimple/eigensystem 定理、hFin/hUb/hEig 等の証明本体は全件再計算していない。

#### 4. 非零性は別の実入力である

第5回で見た IsLamFR の零枝は排除されていない。[AdmissibleHeckeAlgebraOfGenerated.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/AdmissibleHeckeAlgebraOfGenerated.lean) の glue2 は hCh から N,χ,θ,α,v,B,cc,c₁,d₁ と MeasMu 等を取得し、hAdm から pr,lam,κA,IsLamFR を取得する。κA≠0 はスカラーの非零性であって pr≠0 という主張ではない。hK4 が Euler 系、hK5 が κ5≠0 と周期合同を供給する。実際の hExpl のスカラーは κ5 κA φ(N) であり、N≥5 なので φ(N)>0、積は非零。φ(N) は Euler のトーシェント。

[SmNzNorm.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/SmNzNorm.lean) の smNz は四項和 S₄=Σ_{i=0}^3 ι(b_i) ψ⁻¹(t_i)t_i^e の非零性を供給する。t_i=N,Nc,Nd,Ncd、w=c^(3−(2e+1))、a=θ(c)、b=(θχ)⁻¹(d)。四係数は c²d²,−wad²,−c²db,wadb。展開して S₄=N^eψ(N)⁻¹ [c²−c^(2−e)aψ(c)⁻¹][d²−d^(e+1)bψ(d)⁻¹]。c,d,N は正かつ ℓ と互いに素なので指標値の逆元が存在する。第一括弧は c^(2−e)[c^e−aψ(c)⁻¹] であり、a と ψ(c) の複素絶対値1および hce の非等式から非零。第二括弧は hdb の非等式に一致する（d≠0 を用いて d^(e+1) を割る）。さらに d₀=ℓ+1、追加四項の係数を −d₀ b_i、引数を d₀ t_i とする。ψ(d₀)=1 なので八項和 S₈=(1−d₀^(e+1))S₄。d₀>1、e≥1 より S₈≠0。任意の捻り ψ' での同じ分配則は (1−d₀ ψ'⁻¹(d₀))Σ b_i ψ'⁻¹(t_i) を与え、hExpl の合同右辺に使われる。

glue2 の終盤では hPin に hMeasMu,hv,各 t_i の ℓ との互いに素性,hSumNe 相当の hsumne,hExpl2 を明示的に渡し hP を得て、平滑化した系と共に結論を組み立てる。この経路で必要な非零条件は具体的な和と測度の入力であり、射影定理名から pr≠0 を仮定するのは誤り。[ExistsHeckeEigenfunctionalDepletedEisensteinNeZe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsHeckeEigenfunctionalDepletedEisensteinNeZe.lean) の eigF_value_ne_zero は正則化した Petersson 型固有汎関数の非零値を与える別の実定理で、TwistedLvalueNeZeroEdge、RankinValuesAtZero、DepletedEisensteinProductValueNeZero を用いる。[ExistsMuModelMeasureOfEigenfunctional.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsMuModelMeasureOfEigenfunctional.lean) の measMu_of_eig は単位固有値、他指標成分の消滅等から測度条件を得る。hCh の全内部供給、hPin の証明本体と hv の解析的非零値、hK4/hK5 の合同・原典対応は残る。特に S₈≠0 だけから L(b₀)≠0 や ZetaUr 全体を結論しない。

判定：exists_period の線形極限・共通周期と慣性固定近似の一様定数、Hecke射影の実入力と平滑化の非零有限和を再計算した。前回残した「pr の単独非零性」を無条件の完了責務にせず、実際に消費される非零条件とその供給元に分解した。PCVB-V4/D-12 全体は部分進展のまま。次は hPin・hCh の具体的非零値経路を必要範囲で追い、HasAut と patching input の供給へ進む。第三者査読および外部 Lean 全再ビルドは第5回で承認済みのとおり完了条件から除外する。


### 2026-12-19 横断監査第7回：HasAut の供給・補助レベルの自由性・極限への移送

固定原版は引き続き 40e56bab026552e089d7afcfeff08d2defb9c005。第4回で確認した pFromAut への HasAut 入力を逆向きに追跡し、有限レベルから pmodEx に渡す写像の主要代数計算を再現する。第6回の SmNzNorm の四項因数分解と八項の追加因子は原版の hfac, hw, hsumne に再照合し一致した。

#### 1. 同一の B,J に対する HasAut の供給

[HidaU.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/HidaU.lean) の HidaUAlt は ∃ J, B.HidaPropsAlt ι J Λ ∧ Pa.HasAut B J であり、二つの結論に現れる J は同じ存在量化の内部にある。[THidaU.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/THidaU.lean) の hida_unitary_of_printed_hida は HypothesesH' P を受け、QData.empty V hS に対する nonempty_unitaryHeckeData から R を、空の補助レベル K に対する exists_hecke_ideal から J と R.IsJ の証人 hJ を得る。環の性質・稠密性・点の性質・twist 条件には全てこの J,hJ を渡す。最後に has_automorphy_of_statement (locP_of P.litN) に level_of_is_j_unitary_hecke_data の J,hJ を渡す。従って別の J に対する保型性を混同していない。locP_of の入力は局所 Bernstein–Zelevinsky 有限性、幾何補題、Tate 双対性からの tame local。[TLevelU.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TLevelU.lean) と [LevelUFast.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/SemisimpleLevels/LevelUFast.lean) の s3 を読むと、有限商に対する射影性、固定部分の有限性、基準レベルとの対応および古典点による検出を実際に供給する経路がある。s3 の上流の全部の証明を再計算したという意味ではない。

[PaLevel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/PaLevel.lean) の LevelAlt は共通の TWBase b と各補助レベルの LevMod A を要求する。ClassicalAlt は全ての古典点で像が零なら元が零という検出性であり、各点の局所大域対応・行列式・作用の整合も要求する。[THasAutOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/THasAutOf.lean) の has_automorphy_of_statement は b を固定し、residue_surjective により各 (j,i) の残余指標の値を O に持ち上げた ut を固定する。各 N で Q.e N から補助素点データを取り出す。Q.v_not と B_w,B_v の対応により w は ℓ 上の素点ではない。q_j=Norm(w_j)>1 は ℓ と互いに素、q_j≡1 mod ℓ^N なので a_j=v_ℓ(q_j−1)≥N。[TLocDataT.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TLocDataT.lean) の locDataT_alt、[LevOpOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LevOpOf.lean) の opOf_alt、[OpTransport.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/NilpotentLevelLowering/OpTransport.lean)、[OpToTW.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/NilpotentLevelLowering/OpToTW.lean) の順で A_N と TWMaps を得る。共通の指数は n! であり N に依存しない。HasAut はこの構成を使って得る実定理であって、任意の変形環が保型的という無条件主張ではない。

#### 2. 局所正規化と有限群のノルム

locDataT_alt の指標計算では ψ_i(x)=q^{i ord(x)} χ_i(x)|x|^{(n−1)/2}（i=0,…,n−1）を用いる。|·|^{(1−n)/2} で捻ると共通因子が消え、ord(a(fr))=1 の規約で α_i=q^iχ_i(a(fr)) となる。α_j≠qα_i の条件は隣接する指標の連結を除く。局所大域対応から得る半単純な同時対角化の場合、A=ρ(fr), B=ρ(τ) に対して固有線 i 上の B の値を β_i とすれば、∏_{k≠i}(A−α_k I)(B−β_i I)=0：固有線 k≠i では前半の積が零、固有線 i では後半が零。固有値の一致だけからこの結論を出してはいけない。原版の good 条件・局所対応と作用の供給を使う箇所である。

[ProjNorm.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/NilpotentLevelLowering/ProjNorm.lean) の projNorm を再計算。有限群 G の群環 Λ[G] 上の有限射影加群 M を自由加群の直和因子として取る。群環元 x=Σ_h x_h h に対して Σ_g g coeff_1(g⁻¹x)=Σ_g x_g g=x。分裂写像を通じて加法写像 φ:M→M が得られ、m=Σ_g ρ(g)φ(ρ(g⁻¹)m)。m が G 不変なら m=N_G(φ(m))。N_G(m)=0 なら Σ_g φ(ρ(g⁻¹)m)=φ(Σ_gρ(g)m)=0、従って m=Σ_g(ρ(g)−1)φ(ρ(g⁻¹)m)。生成元集合 S について (ρ(ab)−1)x=(ρ(a)−1)ρ(b)x+(ρ(b)−1)x、(ρ(a⁻¹)−1)x=−(ρ(a)−1)ρ(a⁻¹)x なので差の像の和は S だけで生成できる。逆に N_G(ρ(g)−1)=0。よってノルム写像は不変部分への全射で、核は生成元の差の像の和。ℓ が |G| を割るため |G| による除算で平均を取る議論は使用不可。この射影性が opOf_alt の tr の全射性と tr_ker を供給する。

#### 3. 有限レベルの自由性と二つの写像

Del=∏_{j,i} Z/ℓ^{a_j}Z について [FreeSummand.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/NilpotentLevelLowering/FreeSummand.lean) は Λ[[Y_{ji}]]/((1+Y_{ji})^{ℓ^{a_j}}−1) と Λ[Del] の同型を使う。各有限巡回因子の生成元 g に Y=g−1 を対応させる。剰余標数 ℓ では関係式は Y^{ℓ^{a_j}}=0、群環は Λ 上有限であり剰余環の極大イデアルは変数全体で生成される一つだけなので局所環。従って有限射影加群の直和因子 N は同環上有限自由。位数の逆元は不要。作用の一致は 1+Y と群生成元の対応から群環全体へ移送する。零加群の場合も許すので階数正をここで主張しない。

opTransport は Q.e N の単射性と Glob.Hom の全射性、コンパクト性・Hausdorff 性から連続逆を得て、表現・係数指標と多項式関係を移送する。OpToTW では二組の変数に対し s は右側の変数、θ は右側を零にし左側を根分解環に写す。ev(U)=ut+X_left、ev(y)=X_right として nilPart の分裂を作り、freePart と二方向写像の合成条件を得る。局所関係式 rel1,rel2 の指数 n! は上記共通指数。これが has_automorphy_of_statement の各 N における TWMaps へ接続する。nilPart の存在証明、古典点検出の全上流、関係式の n! による零化の全証明は未再計算。

#### 4. pmodEx に渡す有限商と超フィルター極限

[EventuallyExistsPatchedModuleQuotientMaps.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/EventuallyExistsPatchedModuleQuotientMaps.lean) の power_maximal_ideal_le_map_power_smul_top：有限 Λ 加群 M と有限剰余体より M/m_Λ^j M は有限集合。対応する B 加群の商 Q も有限で、m_B^e Q の降鎖は停止する。停止点 L=m_B L は有限生成なので Nakayama により L=0、従って m_B^e M⊂m_Λ^j M（作用を B に移送した像）。e は j に依存してよい。p:M→Z が全射かつ ker p⊂KM なら M/KM→Z/KZ は同型：p(x)∈KZ のとき KZ の表示を持ち上げて y∈KM, p(y)=p(x)、x−y∈ker p⊂KM。f−f'∈K なら f,f' の作用は商上で一致。これにより有限商に移した二方向写像の合成を f 倍に保つ。piCong/spCong/foCong による実際の eventual 入力を区別する。

[ExistsUltraLimitPairOfEventualQuotientMaps.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/ExistsUltraLimitPairOfEventualQuotientMaps.lean)：I_j=(y)+m^j とする。各精度 j で写像が存在する添字集合 E_j が非単項超フィルター U に属する。A_j=(∩_{k≤j}E_k)∩{N≥j} とし ν(N)=max{j≤N:N∈A_j}（空なら0）。任意の固定 j について A_j⊂{ν≥j} なので ν→∞ along U。良い添字の有限商写像を選び、それ以外は零写像にして極限へ移す。定数系 X では yX=0 より I_jX=m^jX。X/m^jX が有限なら列の剰余類のうち U が選ぶものは各 j で唯一。これらの互換性は有限交叉性から従い、完備性により x∈X が存在、分離性により一意。よって定数系の ULim は X 自身と同一視できる。Φ:X→ULim M と Ψ:ULim M→X の合成は各精度で f 倍、従って極限でも f 倍。f が零因子でも R[1/f] で f は単元になり、Φ の逆は f⁻¹Ψ である（局所化が零環の場合も形式的には成立する）。

[QuotientRegularAtOfQuotientFreeOverPowerSeries.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/QuotientRegularAtOfQuotientFreeOverPowerSeries.lean) では次数 a の単項式 y^β に対する Σ_{|β|=a} y^β c_β≡0 mod ((y)^{a+1}+m^j)M を、自由な有限商の各座標に移し次数 a の係数を比較する。各 β で c_β の定数項が m^j に入るため c_β∈((y)+m^j)M。これが QRegAt の次数ごとの条件である。[PmodEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PmodEx.lean) の hq はこの定理を hk(a+1,j) に適用し、hXR は X の Λ 生成元が R でも生成することを使う。続いて Φ,Ψ の局所化と exists_patched_module により MM を取り出す。近似消滅条件 (fr)^e−a∈m_R^j, aM_N=0 は任意の精度 j で成り立つので、有限商比較を介した hann により (fr)^e MM=0。f を消去して r^e MM=0、従って ii⊂comap(rad Ann MM)。近似消滅から直ちに Ann 自身への包含を主張してはいけない。

判定：同一 J の HasAut 供給経路、射影加群のノルム、補助レベルの有限自由性、有限商の移送、定数系の極限同定および QRegAt の主要代数計算を確認した。ANT 原典からの直接適用ではなく、原版の内部経路の検証である。PCVB-V15/D-11・D-9 の残りは LevelAlt の上流（古典点検出・局所大域対応・nilPart・一様指数）、exists_patched_module の構成全体・自由性/近似消滅の供給、ArPl/Choice と双対 Selmer 条件、chainAbs/galOut の全前提。Kato の hPin,hCh の解析入力も残る。次回は Rallis の等方線・測度の責務に着手し、残存の内部パッチング責務と区別して記録する。第三者独立査読・外部 Lean 全再ビルドは完了ゲート外。


### 第8回横断監査：等方的theta定数項・錐積分・測度移送（2026-12-19）

PCVB-V13/Fth-2 の原版内部経路を固定版 40e56bab に対して照合。比較台帳 [S2-rallis.md](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/literature/S2-rallis.md) の非等方的公式と等方的な場合の残責務を混同しない。Rallis の直交・斜交群、Wu の尖点入力、Gan–Qiu–Takeda の非等方的定数入力、Yamana の通常の収束範囲はそれぞれ仮定が異なる。以下は原版内部導出の部分再計算であり、一般の等方的定数入力について既存文献から直接全条件が従うという判定ではない。

**1. 次元・収束範囲・評価写像。** [ThetaUniq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ThetaUniq.lean) の GenAniso/GenBig/GenSmall を区別。源の次元 n、標的の次元 d、下段 n₁=n−2, d₁=d−2。Big は 2n=d+2z, z≥min(r,s)+2（上段の符号数 r+1,s+1）。ゆえに d+2min(r+1,s+1)<2n であり、下段も 2n₁−d₁−2min(r,s)=2z−2−2min(r,s)≥2。Small は d+2=2n+2z, z≥2 で d/2=n+z−1≥n+1。通常の等方的収束域とは別に、上段の Φ∈M.So、KFinite と下段の特殊空間への移送を使用する。GenSmall の A₀ の下段公式には e₀(om(1,h)Φ)∈M₁.So という条件がある。任意の Schwartz 関数に対する積分と置換してはならない。

**2. 零軌道・非零等方ベクトル・線補正。** [Kernel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/Kernel.lean) の ctKernel_of は sum0, MeanOK, split_sum を経由する。[ConstantTermRationalUnipotentInvariant.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ConstantTermRationalUnipotentInvariant.lean) の constant_term_anisotropic_integral_zero では q(x,x)≠0（Hermitian ゆえ F に属する）に対し ψ(a)≠1 となる a を取り c=a/q(x,x) として unipotent の移動を構成する。右平行移動による測度不変性から積分 I が I=ψ(a)I を満たし I=0。tA_zero も低次元の非退化性から非自明指標を得て消える。零ベクトルは指標1で、正規化した商体積1の項を残す。Witt の移動 γ(x) を使うと、核の定数項は C₀θ(e₀ωΦ)+C₁Σ_{x∈IsoV} thv_A(γ(x)g)（g,h を固定）。C₀,C₁ は展開・評価の比例定数から非零、HasSum により和を分けられる。

[TwoExp.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/TwoExp.lean) の twoExp_of では capAB 上の指標が自明な成分を抽出する。非退化 pairing、trace と ψ の非自明性により A 側の添字は (ξH.x,0)、B 側は (ξH'.x,0) に制約される。したがって Σ_{ξ∈E}T_A(ξ)=cΣ_{ξ∈E}T_B(ξ)（c≠0、双方 summable）。[GenSmallOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/GenSmallOf.lean) の hlines では非零等方ベクトルへの E× の作用は自由、軌道は等方線。B 側の ξ↦σ(ξ⁻¹) は全単射。各線で零項を引くと
Σ_{ξ≠0}T_A(ξ)−cΣ_{ξ≠0}T_B(ξ)=−T_A(0)+cT_B(0)。
SoEv で T_B(0)=0、従って補正は −T_A(0)。L(g,h)=−Σ_{線}θSum(e_Aω(γ(q.out)g,h)Φ) とする実装の符号が一致する。A₀ は C₁L を含み、A₁=C₁cκ coneI_B。SoZeroA' と SoStab により e₀ の像が下段特殊空間に入る場合のみ L=0 として A₀ の下段公式を得る。この条件を落とした二項公式は採用しない。[GenAnisoOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/GenAnisoOf.lean) の非等方的枝は IsoV が空なので非零等方軌道がない。Big の genBig_of は A 側の錐積分を直接使い Small の線補正を必要としない。

**3. Haar 測度と unfolding。** [UnfParH.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/UnfParH.lean) の parH では unipotent の座標測度は μ_W×μ_A、群の左・右移動を第一座標の加法移動と条件付き中心座標の加法移動に分ける。[UnfMod.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/UnfMod.lean) の modulus 計算で χ(t)|t|^{M+1}=1、M=n₁。合理的格子の不変性とコンパクト部分での有界性を使い、有界な正値乗法指標 φ について φ(t)>1 なら φ(t^k) が非有界、φ(t)≤1 かつ φ(t⁻¹)≤1 なら φ(t)=1。この計算と実フローの absE_flow を合わせる。[Unfold.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/Unfold.lean) の eχ は −(n₁+1)=1−n。Q=fixQ X.J H.x は線の安定化群ではなくベクトルの安定化群。Witt 移動と安定化群から Q\Γ の代表を得る。

[UnfMain.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/UnfMain.lean) の unfold_abs は haar_eq の係数 c と fold の係数 a を正・有限として κ=(a/c).toReal>0 を構成する。非負関数に対する切断・展開・積分等式を |f| に適用し、∫_D Σ_x |f(r_xg)| が有限なら a.e. 絶対総和可能、和は可積分となる。そこで複素関数の integral_tsum と積分の押し出し比較を適用する。[GenAnisoOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/GenAnisoOf.lean) の dom_change は Haar 測度の正比例と有理点不変関数の基本領域独立性による。GenSmall の定数は C₀κ₁ と C₁cκ であり、どちらも非零だが1とは主張しない。[UnfAbs.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/UnfAbs.lean) の切断・fold と Haar 比例の全構成は次の再計算対象。

**4. 錐積分の二規格化。** [ConeLawAB.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ConeLawAB.lean) の LawsA は ν=χ_W⁻¹、ι(l)=l⁻¹、指数 n−1−d₁/2=n−d/2=z。LawsB は ν=χ_W、ι=id、d/2=n+z−1 なので源の測度指数 1−n と合わせ z。標的の指数は A 側 n/2=(d−n)/2+z、B 側 n₁/2=(d−n)/2−z。移動 s は A 側 σ(t)、B 側 σ(t)⁻¹。ノルム制限条件から χ_W(σ(t))=χ_W(t)⁻¹、|σ(t)|=|t|、よって両側とも χ_X(t)/χ_W(t)・|t|^{(d−n)/2} の変換則。[ConeLaw.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ConeLaw.lean) の coneI_law は重み w(l)w(s)=w(ls) と右 Haar 不変性で l↦ls を移す。[ConeCore.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ConeCore.lean) と [ConeUnf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ConeUnf.lean) の LineOK.fin/unf では K-finite 展開 Σ_i c_i(k)J_i(l,g) に対して三重絶対積分を Σ_i||c_i||₁||J_i||₁ で支配する。c_i はコンパクト K 上連続、J_i の可積分性は LineInt 等から供給されるため Fubini が適用できる。条件付き積分の交換ではない。

**5. 特殊空間・可積分性の供給。** [SoKill.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/SoKill.lean) の rank_ne_iff と kill_set：行階数<n は非零の左核の存在と同値。局所定数の指標乗数 m が c と異なる clopen 部分で m−c による除算を行い、コンパクトな支持を有限分割する。指標条件により階数不足の行列のみが残るなら full-rank support 上の評価は零。[FormSwapZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/FormSwapZero.lean) の soEv_of は下段の階数不足から左核 c≠0 を取り、H.x と H.ι c の独立性を使って二つの行条件から上段の非零左核を構成し、移動後の下段特殊性も供給する。[SoZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/SoZero.lean) では評価写像の一意性による e_A と e_X∘e₀ の比例、e_X の消滅を使う。e₀ の下段特殊性はここで必要である。

[TateAbs.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/TateAbs.lean) の Tate.transport は z>1, k>2z+2 の zeta majorant を使用し、k=2z+3, N=k・無限素点数と取れる。有限素点でコンパクト支持を分数イデアルに収め、absE_eq で E の idele norm と一致させる。(1+Σ_v|l_v|)^N≥∏_v(1+|l_v|)^k。[NormPiInfSmul.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/NormPiInfSmul.lean) では有限個の archimedean seminorm と有限成分の支持へ分け、||Σ a_j b_j||≤Σ|a_j| ||b_j|| および (1+Ks)^N≤(1+K)^N(1+s)^N を用いる。[LineInt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/LineInt.lean) の dom_int は有限個の seminorm と積分可能な支配関数を合わせ、SchInt により test function の積分と評価を交換する。[ConeAB.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ConeAB.lean) の coneB_of は SoEv で下段特殊性を得て domSo を適用するので一般の WeilConv を Small へ無条件に使っていない。[WeilConv.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/WeilConv.lean) は SiegelSetUnitary、sqAll/sqSo、latTor/latFull 等に依存する domWeilU, soSemiU, SoDecay, KDecay を別々に供給する。GenSmall では SoDecay と有限体積から ∫_D|θ|≤C_d vol(D) ht(h)^k_d を得る。[ThetaKernelGeneralIdentity.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ThetaKernelGeneralIdentity.lean) の split2_unique は t のノルム>1、二指数 a'/2<a/2 なら変換倍率が異なるので、A+B の値と移動後の値の二元一次方程式から A,B を一意に決める。

**判定。** 原版の等方的二項分解、Small の線補正の符号、二つの錐規格化、測度比例、絶対可積分性を使う位置と特殊空間の供給経路を確認。PCVB-V13/Fth-2 の直接文献比較は未閉鎖。SiegelSetUnitary の原典仮定、sqSo/latFull/soSemiU の全評価、UnfAbs の全測度構成、capAB の全局所比較、SchInt/Tate majorant の全供給および他の呼出し先の適用条件は未再計算。次は GC-1.9/GC-1.0 の局所 Langlands 規格化と Row0b の供給、および上記の未閉鎖責務を別々に追跡する。第三者査読と外部 Lean 全再ビルドは完了ゲート外、数学的再計算・原典照合は維持する。


### 2026-12-19 横断監査第9回：GC-1.9・GC-1.0 の局所対応の限定構成と Row0b

開始20:03 JST。固定版40e56babと外部台帳5a695b75を照合。比較対象は [BLGGT, Potential automorphy and change of weight, arXiv:1010.2561v4, Theorem 2.1.1, pp.33–34](https://arxiv.org/pdf/1010.2561#page=33) と [BLGGT, Local-global compatibility for l=p, II, Theorem 1.1, pp.5–6](https://virtualmath1.stanford.edu/~rltaylor/lg2.pdf#page=5)。両方とも該当ページ画像で仮定と結論を確認した。

#### 1. 完全版と限定版の分離

[LocalLanglandsGL.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/PublishedTheorems/AutomorphicForms₂/LocalLanglandsGL.lean) の Laws は bij, dim, one, eps, twist, central, dual, cusp, langlands, det, prod, supp, sph, sat, depth を要求し、LocalLanglandsGL は IsRec の存在一意性と FieldCompatible をさらに要求する。これに対し [IsRecTOfIsRec.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/IsRecTOfIsRec.lean) の LawsT は dim, one, langlands, cusp の一方向、nu、absCentral、Good に限定した twist/central/dual/inj/depth および TypeLaw。GoodCusp は rank 1、または局所体が Q_g と連続同型で depth-zero の表現の滑らかな指標捻り。Good は全超尖点台が GoodCusp のもの。IsRec から IsRecT を得るには DepthZeroTypeInertia の追加入力が必要。逆向きに IsRecT から完全版を得たとはいえない。

[RecTExists.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean) は artEx、cuspEx、exists_isLExt、extDim/extTw/extDual/extInj/extDepth、typeIff を組み合わせる実証明。[CuspEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/CuspEx.lean) は GoodCusp 上の本来のパラメータ r₀ と、その他の階数≥2の超尖点に対する補助パラメータ (J_n).lpTw(e(x)) を分岐する。J_n は wild を残す補助既約表現であり、真の LLC と同じという主張ではない。[ExponentMulAbsPow.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/ExponentMulAbsPow.lean) で e(x)=log|ω_x(ϖ)|/(n log|ϖ|)。中心指標が ν^s 捻りで ω_x |·|^(ns) になるので e(xν^s)=e(x)+s。det J_n の絶対値1から |det(J_n⊗|·|^e)(w)|=|a(w)|^(ne)=|ω_x(a(w))|。これは absCentral のみを供給する。補助パラメータの像と Good の像の交差を除く junkEx と cuspEx の捻り消去が限定 injectivity に必要。

従って GC-1.9 の完全版に残る epsilon、prod、Satake、全域一意性・体輸送を機械的にこの recT の未立証事項と同一視しない。一方で全168消費箇所の完全版不要性を確認したわけではなく、完全版が別経路で本当に必要な箇所は別途棚卸しする。[RecTUnique.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/RecTUnique.lean) の recTUnique は Good のみに対する一意性。artEx で逆 Artin 写像を同一視し、rank 1 は one、depth-zero は parUniq、捻りで戻し、Langlands segment ごとの一意性で Good 全体に延長する。

#### 2. Frobenius・segment・深さの再計算

逆局所相互写像 a:W_K→K× は ord(a(w))=−deg(w)（deg=1 は算術 Frobenius）。|a(w)|=q^deg(w)。非分岐指標 χ(ϖ)=c に対し χ(a(w))=c^(−deg(w))、よって deg=1 で c⁻¹、deg=−1 で c。ν^s の Weil 側の固有値倍率は q^(s deg(w))。[LocalLanglandsGL.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/PublishedTheorems/AutomorphicForms₂/LocalLanglandsGL.lean) の unrChar_comp/absPow_comp と sat の逆数を照合。Satake の α はこの規約の値であり、一般的な算術 Frobenius 固有値と無条件に同一視しない。

[ExtDim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/ExtDim.lean) の charPol_seg は長さ m の Δ の始点 ρ に対して r(ρ)⊗|·|^((m−1)/2)⊗Sp(m) の Weil 部分の固有値を m 個の倍率 |·|^j、j=0,…,m−1 に並べる。各係数は α_i q^(j deg(w))、行列式は (det rρ(w))^m q^(dimρ·deg(w)·m(m−1)/2)。特性多項式は ∏_{j,i}(X−α_i q^(j deg(w)))、次数 m dimρ。segment 間の直和は多項式の積、次数は和。超尖点台の中心指標積と対応するので Good の場合は det の等式、一般には絶対値の等式を得る。Sp(m) は m≥2 で非零の N を持ち、r(ρ)≠0 なら N⊗id は非零。N=0 の直和では各 segment が長さ1。[CharPolOfInert.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/InertCharpoly/CharPolOfInert.lean) の split は genericity と unlinked Langlands data を使用し、monodromy zero から単項 segment へ落とす。

同ファイル tor_of_fix：tame inertia の生成元 γ の固有値が q−1 乗で1、ρ(γ) 半単純なら A^(q−1)=I。算術 Frobenius F は FAF⁻¹=A^q=A、wild は自明なので F と inertia が可換し全 Weil 像は可換。既約複素表現なら同時固有線が不変で次元1。plainTor_of_tor は上記 split と可換性で rank-one support を得る。mixed_of_tame は Sqf（重根は q−1 乗で1）の実際の強さを使用する。二つの高次元成分が unramified twist で同じなら慣性多項式 p(X)² が全体の多項式を割り、各根が q−1 乗根。上記 tor_of_fix を一方に適用して次元1となり rank≥2 と矛盾。従って単なる相異なる Frobenius 固有値という仮定に読み替えない。dz_of_cusp は真の全域深さ保存を引用する代わりに、tame 既約表現の固定 determinant での有限分類と depth-zero label の有限集合の単射・全射比較を用いる。

#### 3. Depth-zero parameter の構成・一意性

[CentralUnit.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/CentralUnit.lean) の parEx：有限体 K=F_{g^n}、regular θ:K×→C×、慣性からの全射 R を取る。η_j(t)=θ(R(t)^(g^j))、η_{j+n}=η_j、正則性と R の全射で η_j=η_k iff j≡k mod n。算術 Frobenius F による共役は η_j(FtF⁻¹)=η_{j+1}(t)。基底 e_j 上 A(t)e_j=η_j(t)e_j とし F e_j=e_{j−1} (j>0)、F e₀=b e_{n−1} と置けば F A(t) F⁻¹=A(t^g)。det F=(−1)^(n−1)b なので b=(−1)^(n−1)ω(a(F)) と選ぶ。b≠0。慣性多項式は ∏_{j=0}^{n−1}(X−η_j(t))、det は θ(N_{K/F_g}R(t))=θ(R(t)^((g^n−1)/(g−1)))。中心指標の有限体スカラーでの値と一致することを nameCentral・resBase が供給する。F と inertia 上の determinant の一致が Weil 全体へ延長される。各固有線は regular orbit で巡回されるため既約、N=0（nilpotent N の核は Weil 安定、既約なら全空間）。この構成は indEx の代数モデルを再現する。[TypeIff.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/TypeIff.lean) は慣性の持ち上げと整数近似・剰余の非零性から TypeLaw と全射 R での式を往復する。

[TameUniq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/TameUniq.lean) と [ParUniq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/ParUniq.lean)：慣性特性多項式が等しいなら X^(n−1) 係数から Σ_j θ^{g^j}=Σ_j θ'^{g^j}。有限アーベル群の指標直交性により orbit が一致。幾何 Frobenius F⁻¹ では慣性固有線が逆向きの共役で巡回する。各固有線上の基底を一つ選び Frobenius の反復で他の基底を決めると、最後の巡回倍率は determinant が決定し、同じ orbit と determinant を持つ二表現は基底の巡回置換・スケーリングで同型。全 Weil への延長は tame inertia generator, Frobenius と wild 消滅による。parUniq の逆向き（対応する超尖点の一意性）では有限群の character、中心指標一致から detByType を適用する。GoodMap の捻り表示独立性：y₀⊗χ=y₁⊗χ₁ なら y₁=y₀⊗(χχ₁⁻¹)、双方 depth-zero より相対指標 tame。parTw/parUniq でパラメータの一致、χ₁ の再捻りで V₀⊗χ=V₁⊗χ₁。typeEx/nameLaws/indEx/resIndep/有限分類の全証明は未再計算。

#### 4. Row0b の実供給と原典比較

[RowSrc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean) は galoisRepresentations_of_thetaLift tLiftK を使い、[GaloisRepresentationsOfThetaLift.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GaloisRepresentationsOfThetaLift.lean) → [Development.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/Development.lean) の galoisLocalGlobalStrong_of_geometry_lift → galoisLocalGlobal_of_geometry_lift → rest → [GaloisLocalGlobalOfLocalGlobalCompatibility.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/InertCharpoly/GaloisLocalGlobalOfLocalGlobalCompatibility.lean) の galoisLocalGlobal_of_localGlobalCompatibility へ到達する。recT の定義は IsRecT。CoreAll は seedFinOdd_of_geoOne、congFinOdd_of_ex、toCoreK、congPhi_holds、descOffT、limFinOdd_of から構成される。単に外部の Row0b を仮定する証明経路ではない。

[WeightsConjBis.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean) の Row0b/PropsB：連続・半単純 r、away の次元と Tor/N=0 の一致または Q_g,tame,Sqf,N=0 での慣性特性多項式・N=0、weights と共役 weights、above の crystalline および nice。IsQpBig は a=1 または g>16a²。実際の Row0.row0b は Row0 の結論から上記局所体条件を弱める写像である。away の charPol_of_ine は w=F^deg(w)t の分解で deg(w)=0 なら w=t、dim_of_ine は t=1 で特性多項式の次数比較。genericity → guard_tame の入力経路と tor の別経路を確認。

原典 BLGGT Theorem 2.1.1 は regular algebraic cuspidal polarized を仮定し、同一 r について v∤ℓ の F-ss 一致、de Rham と HT 数、共役補数、Iwahori-fixed の v|ℓ の F-ss 一致・半安定、非分岐で crystalline を与える。規格化は rec(π_v⊗|det|^((1−a)/2))。algNorm と一致する指数である。infinitesimal character を Ξ_λ^∨ として z_i=−λ_i+(2i−a−1)/2（順序は多重集合）と表せば (a−1)/2−z_i=λ_i+a−i、BLGGT の HT と一致。共役側の z'=a−1−wt−z から HT'=wt−HT。原版 exists_weights は整数値の持ち上げとこの共役計算を明示する。

LGC II Theorem 1.1 の一般結論は F-ss の monodromy dominance（Shin-regular なら完全一致）。右辺 N=0 の場合、各 inertial class の Jordan block 長はすべて1。優越順の第1部分和から左辺の最大長≤1、従って左辺も N=0。ss 一致と合わせ F-ss 一致を得る。Shin-regular を追加で仮定する必要はないこの枝と、N≠0 の一般枝を区別する。GC-1.0 の既存の引用の修正案をこの意味で支持する。ただしこの外部ルートを実際の Row0b に置換するには IsRecT の任意の rc に対し Tor または tame/Sqf が Good を強制する上の split/guard、完全版 LLC と recT の Good 上の一意性、LocBridge/Wd の規格化、rank 1 局所類体論、PolarizedPair の正確な対応をすべて供給する必要がある。BLGGT の定理一つで Row0b を解消済みとはしない。

判定：GC-1.9 の完全版と限定 recT、TypeLaw の慣性公式と正則軌道による一意性、segment の特性多項式、GC-1.0 の内部 Row0b 供給と外部 BLGGT の適用範囲を区別して確認した。GC-1.9 の epsilon/prod/sph/sat/全域 uniqueness/FieldCompatible の全消費箇所、recT の上流補題、CoreAll の実際の geometry・congruence・theta lift、GC-1.10–13 の period/WD/Artin/有限群の全対応は残る。第三者独立査読と外部Lean全再ビルドは完了ゲート外、数学的再計算と原典比較は維持する。講義status・manifest・共有規約は変更しない。

### 2026-12-19 横断監査第10回：測度比例・格子和・特殊空間の減衰指数

固定版 40e56bab の Rallis 型収束経路を第8回から継続。形式化された個別評価の数学的再計算と、外部の既知定理への全面的な還元を区別する。

#### 1. Haar 比例の構成と正・有限性

[UnfAbs.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/UnfAbs.lean) の haar_eq では P=NH T、G=PK、K はコンパクト。N×H×T の閉埋込みを η、μ_T の密度 χ(t) を付けた積測度を ρ とし、l=η_*ρ、m=mult_*(l×μ_K) とする。N の左移動・H の共役は μ_N を保存し、T の共役による押出しは χ(t) 倍。T 側の左移動による重み χ(t₀⁻¹t)=χ(t₀)⁻¹χ(t) と相殺するので m は左 P 不変。右 K 不変性はコンパクト群の Haar 測度の全質量が正・有限であることから右移動の比例係数が1になることによる。コンパクト C⊂G について gk∈C なら g∈CK⁻¹、η⁻¹(CK⁻¹) はコンパクト、μ_N×μ_H×χμ_T はコンパクト上有限なので m(C)<∞。

[RightOfCompact.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/RightOfCompact.lean) の conv_eq / cross_le / eq_smul は左 P・右 K 不変だけから全 G の左 Haar に比例することを証明する（左 P 不変だけで Haar 一意性を適用していない）。非負可測 b が右 K 不変なら、g=pk に対し J(g)=∫ b(x⁻¹g) dm(x)=∫ b(x⁻¹) dm(x)。左 p 移動と右 k 不変性を用いたもの。非負 f に Tonelli と ν の左不変性を用いると

    ∫ b(g) [∫ f(xg) dm(x)] dν(g)
      = [∫ b(x⁻¹) dm(x)] [∫ f(g) dν(g)].

コンパクト台の非負連続 f,f₀ を取り A=ν(f₀), B=ν(f)。仮に A m(f)<B m(f₀) なら、畳込みの連続性と右 K 不変性により K を含む右 K 不変の相対コンパクト開集合 W 上でも A∫f(xg)dm(x)<B∫f₀(xg)dm(x)。b=1_W で上式を両辺に適用すると積分はともに AB m(W⁻¹) で矛盾する。W の ν 測度は正で、m(W⁻¹) は有限なので厳密不等号の積分が正当化できる。f と f₀ を交換して A m(f)=B m(f₀)。ν(f₀)>0 となる f₀ を選べば c=m(f₀)/ν(f₀)<∞、コンパクト台連続関数で測度を同定し m=cν。m≠0 は積測度の全質量と χ(1)=1、χ の連続性、Haar の全台から得るため c>0。

同じ UnfAbs の fold：Γ_N の可測切断 D_N と l=nn_*μ_N に対し a=l(D_N)。D_N の可算移動が全域を覆い l≠0 なので a>0。N がコンパクト C の Γ_N 移動で覆われる条件から

    a ≤ Σ_δ l(D_N∩δ nn(C))
      = Σ_δ l(δ⁻¹D_N∩nn(C)) = l(nn(C)) <∞.

Q=ι(Γ_H)Γ_N の一意分解と Σ_{q∈Q} β(qx)=1 によって、任意 x で Σ_{γ∈Γ_H}∫ β(nn(p)ι(γ)x)dμ_N(p)=a。H の共役保存性で γ を左へ移し、Γ_N の切断上で和を取る。非負 φ が N,Q 不変なら ∫_H∫_N βφ = a∫_{D_H}φ。unfold の係数 a/c は正・有限。これに第8回の絶対積分を接続する。ここでは Q の一意分解、Γ_N のコンパクト被覆、可測切断が実際に供給されることが条件であり、任意の離散部分群にコンパクト基本領域を仮定していない。

#### 2. 格子和の次元・分母・full-rank への制限

[OneVar.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/OneVar.lean) の oneVar_core：V の実次元 D、離散加法格子 Λ、N>D。半径 ε>0 の格子点中心の球を互いに素に取る。0<c≤1, y∈B(x,ε) なら 1+c||y||≤(1+ε)(1+c||x||)。したがって

    vol(Bε) Σ_{x∈Λ}(1+c||x||)^(-N)
      ≤ (1+ε)^N ∫_V (1+c||y||)^(-N)dy
      = (1+ε)^N c^(-D) ∫_V (1+||z||)^(-N)dz.

最後の積分は N>D で有限（半径2^jの殻の寄与 O(2^{j(D−N)})、単位球は有限）。c=exp(−max(0,l)) で元の exp(−l) を下から抑え、Σ≤K exp(D max(0,l))。離散性のみを用い、格子が V の全次元を張る必要はない。

[LatTor.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/LatTor.lean) と [IntMvPolynomialCoeffAbsSumMulLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/IntMvPolynomialCoeffAbsSumMulLe.lean) の diag_coords：E の次数 D=[E:Q]、n×d 行列の基底変換 ξ=b⁻¹x(b'⁻¹)^T。有限アデール支持のコンパクト性から固定整数 m>0 で mξ_kl が整数環に入る。各実無限素点上の縮尺は exp(−λ_k(s)−λ'_l(t))。行列成分数 nd と N₀=D+1 から N=N₀nd、各成分の oneMaj を掛けて全格子和を上から評価する。ξ への写像は単射。非負級数の積分解で exp(D Σ_{kl}max(0,λ_k+λ'_l))。Witt 重みは ±s_i,0 および ±t_j,0。s,t≥0 に対して四符号の寄与は s+t+max(0,s−t)+max(0,t−s)+0=2max(s,t)。零重みも含めて

    W=posWt(n,d,s,t)=2Σ_ij max(s_i,t_j)+(d−2y)S+(n−2q)T,

S=Σs_i,T=Σt_j、q,y は Witt rank。よって W≤dS+nT。全格子和 ≤K exp(DW)。

[ExistsColsDetNeZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/ExistsColsDetNeZero.lean) の minor_of：V=viol(s,t)=max_{0≤i≤q}(Σ_{j<i}s_j−Σ_{j<i}t_j)≥0（空和を含む）。最大を達成する i に対し full-rank ξ の負重み −s_0,…,−s_{i−1} の行は独立なので、i 本の列 c_a を選んだ小行列 M の det は非零。m^i det M は非零代数的整数、絶対ノルムが非零整数だからある複素埋込み τ で m^i|τ(det M)|≥1。列の相異性と t の降順・非負性により Σ_a λ'_{c_a}(t)≤Σ_{j<i}t_j（i>y なら全正重みの和）。縮尺を含む小行列 M̃ の行列式は

    |det M̃|=exp(Σ_{j<i}s_j−Σ_a λ'_{c_a}(t)) |τ(det M)|
             ≥ m^(−i) exp(V).

一方各成分の絶対値≤K(1+z)、z=sz(変換後行列)≥0、Leibniz 展開から |det M̃|≤i! [K(1+z)]^i。したがって exp(V)≤[n! m K(1+z)]^(n+1)。i=0 は空行列の det=1。[LatFull.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/LatFull.lean) で任意の M≥0 に対し分母指数を N+M(n+1) に増やすと、c=(n!mK)⁻¹ として (1+z)^(-M(n+1))≤c^(-M(n+1)) exp(−MV)。残余の和は LatTor の全格子和で上から抑え、特殊格子和≤K_M exp(DW−MV)。ここで full-rank が決定的であり、通常の Schwartz 空間への流用は不可。

#### 3. Siegel 測度・通常収束範囲・特殊減衰

[SiegelOfCore.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/Reductions/SiegelOfCore.lean) の lintegral_logCone：u_i=exp(s_i), Jacobian=∏u_i、modulus=exp(D ρ₂(n,s))、D=2[F:Q]、ρ₂(n,s)=Σ_{i=0}^{q−1}(n−2i−1)s_i。ゆえに (modulus·∏u_i)^(-1)du=exp(−Dρ₂)ds。c>0 の元の multiplicative cone では u_i≥c^(q−i)、2q≤n より各指数 −D(n−2i−1)−1<−1。各半直線積分は有限なので Siegel 集合の測度は有限。[SiegelAll.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/SiegelAll.lean) の log_mem_Cone の平行移動は定数の指数因子のみ変え、積分の指数を変えない。siegelAll_of は歪 Hermitian を非零スカラーで Hermitian へ移し、Witt 枠と群を同定している。

[DomWeil.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/DomWeil.lean) と [SquareIntegrableWeilRange.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/SquareIntegrableWeilRange.lean)：通常の格子和の平方根は h=1 で exp(Dd S/2)。Haar 密度を掛けた指数の係数 c_i=D(d/2−n+2i+1)。降順錐を x_j=s_{j−1}−s_j (1≤j≤q, s_q=0) に変換、三角 Jacobian の絶対値1。Σ_i c_i s_i=Σ_{j=1}^q x_j Σ_{i<j}c_i、前半和=Dj(d/2−n+j)。全 j で負となる条件は d+2q<2n（q=0 は空積1）。逆側の指数 D(n T−ρ₂(d,t)) の前半和 Dj(n−d+j) も y=0 または n+y<d で負。境界の等号ではこの比較積分が発散するので厳密不等号を維持。これは当該上界の発散であり、theta 積分自体の発散を直ちに証明するものではない。

[SoSemi.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/SoSemi.lean)：qht(g)≤C exp(k₀ S)、full-rank 上の二乗評価 ||θ||²≤p(f)² K exp(DW−MV)。任意の N₁≥0 を固定、M=Dd+2k₀N₁ と選び、S≤T+V および W≤dS+nT を使うと

    (DW−MV)/2+N₁ k₀ S
       ≤ [M(S−V)+Dn T]/2
       ≤ (M+Dn) T/2 ≤ (M+Dn)T.

exp(T)≤A ht(h)^{k₁} を代入し ||θ|| qht(g)^{N₁}≤K' p(f) ht(h)^{k₁(M+Dn)}。平方根・係数2・N₁依存性を検算。[LatSumRedH.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/LatSumRedH.lean) の高さの劣乗法性と逆元不変性で h=1 の格子 majorant に target 側の多項式高さを分離する通常ルートとは別。特殊側は N₁=0 と有限体積で DomSoU、[ThickFrames.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/ThickFrames.lean) の有限純テンソル分解・三角不等式と共通指数化で SoDecay と WeilConv へ接続。

#### 4. 実供給と残責務の切分け

[SiegelSetUnitary.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GlobalProofs/SiegelSetUnitary.lean) の siegelSetUnitary は siegel_of_core siegelCore により内部供給される。siegelCore は exists_kInf、unitary_adelic_iwasawa_compact、exists_compact_iwasawa、unitary_siegel_domain_exists、conj_compact、cusp_form_siegel_bound、cusp_form_rapid_decay を組み合わせる。外部の reduction theory 一語で全入力を埋めた扱いにしない。[WeilConv.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/WeilConv.lean) の sqAll/sqSo は coefSum、coefEq_of、coefBd_of coefReal_of に依存し、sqSo のみ soFin_of、soCut_of、parity_of を追加する。[SqAllC.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/FrameEstimates/SqAllC.lean) の exists_ratEquiv は [E:F]=2 と両側次元2nd、単射→全射で有理点を係数対に移し、theta_mul_le と sq_le_of_coef で係数和を majorant に移す。SoCut の局所 full-rank 消滅、係数の Schwartz seminorm 評価、上記 reduction theory の各供給、SiegelHaar の modulus 計算、Rallis の直接原典比較はなお個別に閉じる必要がある。PCVB-V13/Fth-2 の全部を解消済みとはしない。

判定：第8回の積分展開に対する測度比例の正・有限性、格子和の積分比較、full-rank の小行列式による任意減衰、通常・特殊の収束指数と実供給入口を再計算。第三者独立査読と外部Lean全再ビルドは完了条件外。講義本文・manifest・共有規約に変更なし。

### 2026-12-19 横断監査第11回：同時補助素点・双対Selmerの有限レベル評価・二次障害

固定版40e56babの PatchingModules を第7回から継続する。有限レベルで一様な増加率・障害上界を得ることと、全双対Selmer群が零になることは異なる。後者を仮定または結論として追加しない。記号 A=K[[t]], Q=|K|, A_e=A/(t^e) とし、K は標数ℓの有限体、Q>1。

#### 1. Choice：複数の変形点に共通する有限検出集合

[Choice.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/Choice.lean) は有限個の NP x_i に対して S={σ∈Γ' | 全 i で charpoly(ρ_i(σ)) が分離的} を作り、Det.omDense の稠密性、detection、Det.detFin を順に用いる。[DetFin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DetFin.lean) では DD(A,g) を A⊕A^g⊕A^g⊕A（階数2g+2）と同定。adically continuous な twisted cocycle の A 加群 Zb は Det.matFg により有限生成。各 σ の評価 f_σ(z)=η(tr(z(σ)ρ₁(σ))) は A 線形。B=∩_{σ∈S}ker f_σ とし、Det.finSub は有限 T⊂S の評価が零ならある s≥0 で t^s z∈B を与える。全 σ で t^s f_σ(z)=0、A は整域なので f_σ(z)=0。従って S での検出性が有限 T に移る。有限集合 T_i の和集合 T は全点で検出性を保つ。Det.onePt の各点から得た非零 d_i の積 d=∏d_i は非零かつ全 d_i で割り切れるので、共通 d で係数拡大・固有値分解・階数条件を揃える。別々の補助素点を選んで後から同一視する議論ではない。

#### 2. ArPl：Frobenius の向き、補助素点の同時近似、有限性

[ArPl.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/ArPl.lean) は PhiCond を phiGS から得て、hEx の開正規部分群 H と frat の W_N⊂H を用いる。sg_j の持ち上げ g_j は cycZ(g_j)=1。ρ:G_L→Γ として U_N=ρ⁻¹(W_N)∩ker(cycMod_N) は開部分群。chebFam に g_j⁻¹ と除外集合 S を渡し、相異なる v_{Nj}、上の w_{Nj}、分解群の算術 Frobenius σ_{Nj} を選ぶ。σ_{Nj}g_j∈U_N と cycMod_N(g_j)=1 より cycMod_N(σ_{Nj})=1。円分指標の Frobenius 公式から Norm(w_{Nj})≡1 mod ℓ^N。原版の ph は σ_{Nj}⁻¹ であり、p(ph)sg_j⁻¹=ρ(σ_{Nj})⁻¹ρ(g_j)⁻¹=(ρ(g_j)ρ(σ_{Nj}g_j)ρ(g_j)⁻¹)⁻¹∈W_N。正規性で近似が保存される。算術・幾何 Frobenius を逆に置換しない。tame 生成元 ta と p の kernel に対して kerLe は p(ta)=1、ker p⊂closure(normalClosure(ta)∨PL)、(ta^Norm)⁻¹ph⁻¹ta ph∈PL を供給する。

[HomBound.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/HomBound.lean)：H_N=p⁻¹H なら全射 p により [Γ_N:H_N]=[Γ:H]。連続指標 H_N→Z/ℓ の値を q 個の ta_j と剰余類代表の共役上で記録する。評価が同じ二指標の差は全共役で零、PL と閉包でも零となるので ker p を殺し H に降下する。降下の連続性はコンパクト Hausdorff 商と開核で得る。従って

    |HomL(H_N)| ≤ |HomL(H)| ℓ^(q[Γ:H]).

これは各 N の有限性と明示的上界であって、Selmer 群消滅を主張しない。chebFam、frat、kerLe、hEx の上流の証明は残る。

#### 3. 双対一次コホモロジーと B1 の評価

[DualN.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/EpsilonEtaMatrices/DualN.lean)：m を固定し N を十分大きくする。双対係数表現 rep' で ta の作用は自明。局所条件を満たす cocycle z には ph,ta の双方で同じ余境界元 Y が存在するので z(ta)=0。複素共役 c に対する z(c)=0 の規格化を行い、descend で base の TwZ に写す。ph の表現行列が sg と一致する精度で R=ρ₁(sg) と置くと

    z(sg)R=(RYR⁻¹−Y)R=RY−YR,
    tr(z(sg)R)=0.

η 成分の評価も零。c で規格化した cocycle の集合から検出条件付き TwZ への単射は descend と polZ の G₀ および c での再構成から得る。規格化した余境界から base TwB への全射も確認。Z を局所条件付き cocycle、Z₀={z∈Z|z(c)=0}、B を余境界、B₀={b∈B|b(c)=0} とすると cCount の等式 |Z| |B₀|=|Z₀| |B|。ℓ≠2 の仮定を使用する。検出付き評価から |Z₀|≤Q^C |B₀|、零余境界があるので |B₀|>0、従って |Z|≤Q^C |B|。量化は ∃C ∀m ∀ᶠN であり、一つの N が全 m に通用することは求めていない。

[OneLevel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/EpsilonEtaMatrices/OneLevel.lean) と [W1BoundArithmeticRankTwo.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/EpsilonEtaMatrices/W1BoundArithmeticRankTwo.lean) の B1 で ν=nu(n,x.a,k.g)、d=[L⁺:Q]、∑_v d'_v=∑_v dv_v=d。ℓ 上の局所指数 e_v=m[n(d'_v+1)+ν(1+dv_v)]+C_v、補助素点 j の指数 f_j=mn+C_j、Option.none の指数 c₀ とすると

    c₁+c₂+Σ_v e_v+Σ_j f_j+c₀
      = m(nd+nq)+C + m(n+ν)|L.Vl|+mνd,
    C=c₁+c₂+c₀+Σ_v C_v+Σ_j C_j.

OneLevel の hP が局所側の Q^{m(n+ν)|L.Vl|}、hfixP が実無限素点側の Q^{mνd} を供給する。Greenberg–Wiles と双対側上界を組み合わせ、共通因子 Q^{m(n+ν)|L.Vl|+mνd}>0 を cancel_pow で除く。B1 の指数 nd+nq を再現した。対角・実素点の因子を無断で捨てていない。ここで B1 を一般の tangent 次元の等式と読み替えない。

#### 4. 基準 Selmer 群と補助レベルの増加率

[ImgCard.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/ImgCard.lean) の sel0：基準レベルの SelZ は k.κ の g=k.g 個の生成元と余境界 Bd を用い、truncated locally constant matrix solutions の有限性・有限誤差 C₀ を与える定理へ接続する。各係数は A_e で Q^e 通り、g 個で Q^{ge} 通り。|SelZ|≤|Bd|Q^{ge+C₀} と |Sel||Bd|≤|SelZ| を合わせる。|Bd|≥1 なので |Sel₀|≤Q^{ge+C₀}。truncated solution 定理の内部全証明は未監査。

[ExistsCore.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/ExistsCore.lean) の selN：cocycle の式 z(gh)=z(g)+ρ(g)z(h) から、ρ(u)=1 のとき

    z(u^k)=k z(u),   z(gug⁻¹)=ρ(g)z(u).

前者は帰納法、後者は z(g)+ρ(g)z(g⁻¹)=0 を引く。係数 M は有限で ℓM=0、action と z が同時に自明な開正規核 U を coc_ker で作る。PL の power 条件によってある k で ρ(g^{ℓ^k})=1 なら z(g^{ℓ^{k+1}})=ℓ z(g^{ℓ^k})=0。従って PL⊂U。ta の作用は自明で z(ta) は余境界を変えても不変。tame 関係と Norm≡1 mod ℓ より

    ρ(ph⁻¹)z(ta)=z(ph⁻¹ta ph)
      =z(ta^Norm)=Norm·z(ta)=z(ta).

ph を sg へ近似する精度で、z(ta) は ρ(sg) と可換な odd block 行列。分離固有値をもつ ρ(sg) は K((t)) 上で odd block の可換元を零にする（block ごとの固有値が互いに素）。odd_kill の分母除去で非零 d が得られ、d=unit·t^s と書くと A_e の可換元の各成分は t^s に殺される。|ker(t^s:A_e→A_e)|=Q^{min(s,e)}≤Q^s、成分 n² 個から fix_count の Q^{sn²}。

Sel→∏_j{許容される z(ta_j)} の線形評価の核では全 ta_j で z=0、U の正規性・閉性と kerLe により ker p⊂U。よって基準 G₀ に cocycle が降下する。th_sel で局所条件も戻す。核は基準 Sel の像、像は上記有限集合に含まれるので |Sel_N|≤|Sel₀|Q^{C_N}、C_N は e,m,N に依存しない定数（∑_j の固定上界）。ここまでで Sel の増加率を抑えるが、消滅は結論しない。

#### 5. 局所不変元・双対 Hom・H² の大きさ

[H0LocalCardBoundedOfClsKerLeKer.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/H0LocalCardBoundedOfClsKerLeKer.lean)：各異なる局所指標 ψ_i,ψ_j に対しある g で b_ij=ψ_i(g)/ψ_j(g)−1≠0。有限個の積 d₀≠0。上三角 B,B' について (BZB')_ij=Σ_{a≥i,b≤j} B_ia Z_ab B'_bj。i>j では (a,b)≠(i,j) の項は a−b>i−j。gap が大きい成分から帰納し、(BZB'−Z)_ij=0 を用いて b_ij を掛けるごとに一段消滅させる。d₀^n が全 strictly lower 成分を殺す。d₀^n=unit·t^s なら前節の torsion cardinal で各成分≤Q^s。原版はこの方法で e に依存しない Ch を取る。distinct characters の仮定が必要。[DualBound.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/DualBound.lean) は G' の像の span が t^s を掛けた elementary matrix を含むこと、ε=1 の G' に対して双対 f が左・右作用を交換することから t^s M を殺す。従って f は有限個の低次係数の値で決まり、原版の上界 Q^{Cd} を得る。span 条件自体は NP の入力である。

[OdCount.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/OdCount.lean) の count：D.M は off-diagonal odd block の係数加群。r=a(n−a) と置き N₀=|A_e|^r、|M|=N₀²。複素共役は負転置によって2ブロックを交換し不変元は一方のブロックで決まるので |M^{c}|=N₀。大域 Euler 標数は |H¹|=|H⁰||H²|N₀^d。ℓ 上の局所 Euler 標数は |H¹(Q_v)|=|H⁰(Q_v)||H²(Q_v)|N₀^{dv_v}、ℓ 外は指数0と不分岐局所条件を使う。∑dv_v=d を用いて共通因子を消す。count と hC.ck により

    |H2LocalConditions_e| ≤ |Sel_e| · ∏_{v|ℓ}|H⁰(Q_v)| · |Ck2_e|,
    |Ck2_e| ≤ |Hom_Γ(M,ZMod ℓ(cyc))| ≤ Q^{Cd}.

CardKerRange の有限加群の像・核の評価と CohAx の全供給は別の責務。これに前節までの上界を代入して |H2LocalConditions_e|≤Q^{ge+C₀+C_N+Ch|L.Vl|+Cd}。

#### 6. 二次障害の有限レベル比較と primitive relation

[AmMaps.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/AmMaps.lean)：0≤e≤m で 2 本の完全列

    0→A_(m−e) --t^e→ A_m → A_e→0,
    0→A_e --t^(m−e)→ A_m → A_(m−e)→0

を作る。乗法写像の単射性は t^e a∈(t^m) iff a∈(t^(m−e))、射影の核は対応するイデアル。二本の射影 r と挿入 f の合成 f∘r=t^e。[ObstructionBoundOfDuality.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/ObstructionBoundOfDuality.lean) ではこの合成を H=H2LocalConditions_m に移す。H'=H2LocalConditions_(m−e)、H''=H2LocalConditions_e として exactMid、odLam と大域 H² の onto 条件により ker g⊂im f、cokerBound により |H'/im r|≤|Ck2_e|。R=t^e H⊂im f なので

    |H/R| = |H/im f|·|im f/R|
           ≤ |H''|·|H'/im r|
           ≤ |H''|·|Ck2_e|
           ≤ Q^{ge+C},

C=C₀+C_N+Ch|L.Vl|+2Cd。Cd が二回現れるのは二次余核の評価が二箇所にあるため。全域にわたる短完全列を仮定していない。

[GenTrick.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/GenTrick.lean)：有限 A 加群 H が t^m で殺され、全 0≤e≤m に対し |H/t^eH|≤Q^{ge+C} とする。任意の ξ₁,…,ξ_(g+1)∈H に対し少なくとも一つの c_i が単元で t^C Σ c_i ξ_i=0 を示す。m≤C なら任意の一つに係数1を取ればよい。m>C なら e=C+1。N=Σ Aξ_i、φ:A^(g+1)→N。primitive relation がないと仮定する。φ(d)∈t^eN に対し φ(d)=t^eφ(d₀)。もし v=min_i ord_t d_i<e なら d=t^v d'、d' は primitive。t^vφ(d'−t^(e−v)d₀)=0 で、括弧は e−v≥1 より primitive のまま、v≤C より t^C でも零となり矛盾。従って d∈t^e A^(g+1)、A_e^(g+1)→N/t^eN は単射。有限加群の乗法 t^e の核と余核の濃度が等しいことから

    Q^{(g+1)e} ≤ |N/t^eN| = |N[t^e]|
       ≤ |H[t^e]| = |H/t^eH| ≤ Q^{ge+C}.

e=C+1 と Q>1 に矛盾。これが obstructionBoundOfDuality の genTrick に与える代数的根拠。最後に transl でこの関係を second coboundary として Ψ に戻す。B2 は二次障害の bounded relation であって H²=0 ではない。PfromAut は ArPl、Choice、BoundW1Arithmetic、TaylorWilesObstructionBound を実際に渡して pFromAut_of を適用する。

判定：同時補助素点の選択と規格化、双対 cocycle の trace 検出、有限レベルの増加率、Euler 標数を使う指数の相殺、局所不変元と双対 Hom の一様評価、二次障害の primitive relation を原版経路に沿って再計算した。残るのは detection/Det.matFg、Chebotarev と開核の上流構成、CohP/CohAx、truncated solution、odd dual の span 供給、exactMid/odLam/cokerBound/transl および raw 以降の整合を閉じる作業。Kato の解析的非零性と同一許容データ構成も未解消。PCVB-V15/D-11、D-9 を全面的に解消したとはしない。第三者独立査読・外部 Lean 全再ビルドは完了条件外、同一担当者による再計算・別観点再読は維持。講義本文・manifest・共有規約を変更しない。

### 2026-12-19 横断監査第12回：Kato の解析的非零入力から Pin7 への供給

第6回の hCh/hPin の残責務を固定版40e56babで追跡。非零の Rankin 値、固有汎関数による測度、有限レベルの合同非零、Pin7 を区別して確認する。

#### 1. hCh の実供給、twist と unit root

[OrdinaryEisensteinEigenfunctionalExists.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/OrdinaryEisensteinEigenfunctionalExists.lean) の chapterM_holds は r≥ℓ+7 の素数を選び、N=M_g(M_g N₀r)² へ depleted newform を構成。M_g,N₀,r はいずれも ℓ と互いに素で N≥7。重み k=2e+1、e≥1、χ(−1)=−1。θ(−1)=s=(−1)^eψ(−1)、θχ≠1、θχ⁻¹≠1 を chapterM_theta で得る。hCh の値は単に非零の汎関数を仮定したものではない。unitRoot_split により α+β=χ⁻¹(ℓ)g'(ℓ)、αβ=χ⁻¹(ℓ)ℓ^{2e}。g'(ℓ)=g.a(ℓ)、|ι⁻¹α|_ℓ=1、|ι⁻¹β|_ℓ=ℓ^(−2e)。χ(ℓ) は根 of unity なので α'=χ(ℓ)α のノルムも1、β'=χ(ℓ)β とすれば α'+β'=g.a(ℓ)、α'β'=χ(ℓ)ℓ^{2e}。従って実際の hCh の α' は g の Hecke 多項式を満たす。Atkin–Lehner で固有汎関数を χ⁻¹ 側から χ 側へ移し、hEig.kill と U を同時に取得する。Bezout の行列条件 N x−ℓ(−y)=1 は gcd(N,ℓ)=1 から構成する。

#### 2. Rankin の端点非零性と Euler 因子

[TwistedLvalueNeZeroEdge.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/TwistedLvalueNeZeroEdge.lean) は正規化 b(n)=φ(n)g(n)/n^e を用いる。非分岐 p での Hecke 漸化式は b(p^{r+2})=b(p)b(p^{r+1})−χ(p)φ(p)²b(p^r)。|b(n)|²≤C n は |g(n)|²≤C n^{2e+1} から従う。Rankin mean square の s Σ |g(n)|²/n^{2e+1+s}≤C を 0<s≤1 で利用する。p≡−1 mod NM なら χ(p)=−1、g(p)=χ(p)conj g(p) から Re g(p)=0、φ(p)=±1 より Re b(p)=0。この条件と entire continuation を lseries_ne_zero_re_ge_one_of_positivity に渡し Λ(w)≠0 (w−e≥1)。この非零定理そのものの全証明は別途残る。中心点 e+1/2 での非零を主張していない。

[RankinValuesAtZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/RankinValuesAtZero.lean) は s>0 で unfolded integral を Γ(2e+s)/(4π)^(2e+s) × L(g⊗ψ,e+1+s) × L(g⊗θ,2e+s) とする。e≥1 より e+1,2e≥e+1 なので両端点の非零定理を適用。v₁,v₂ を非零極限、P=Γ(2e)/(4π)^{2e}·v₁v₂≠0。Γ(2e)>0。RankinIntegral_tendsto_at_zero と極限の一意性から Petersson 型値が P、V_ℓ を施した値が θ(ℓ)ℓ^(−2e)P。s=0 への極限交換はその定理の条件で行い、条件付き積分への無根拠な交換ではない。

[ExistsHeckeEigenfunctionalDepletedEisensteinNeZe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsHeckeEigenfunctionalDepletedEisensteinNeZe.lean)：φ=(θχ)ψ を CRT で法 Nℓ の指標とし、θχ≠1 より φ≠1（法 ℓ の座標を1とする）。φ(−1)=−(−1)^e。二つの Eisenstein の重み e と e+1 の和は k、単元上で ψθ·φ⁻¹=χ⁻¹。有限 Fourier 変換の hatφ(0)=0 が格子 Eisenstein の構成に使われる。格子級数と q 展開の比例 κ≠0、P≠0 から Petersson 固有汎関数に現れる因子 κ⁻¹ P ℓ^(−k)(ℓθ(ℓ)−β) の非零が必要。αβ=χ⁻¹(ℓ)ℓ^{2e}、unit α により |β|_ℓ=ℓ^(−2e) と |ℓθ(ℓ)|_ℓ=ℓ⁻¹ が異なる。α≠ℓ^eχ⁻¹(ℓ) もノルムで従う。一方 α≠θ(ℓ) は両方 unit なのでノルムだけでは従わない。HeckeRootsNePrimePowMulRootOfUnity を実際に使用する。[DepletedEisensteinProductValueNeZeroOfRankin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/DepletedEisensteinProductValueNeZeroOfRankin.lean) の good_one では α lam(FF·V_ℓ Bs)=θ(ℓ)lam(FF·Bs)、非零の元の値から後者≠0。depletion 後の係数が零なら (α−ℓ^eχ⁻¹(ℓ))lam(FF·Bs)=0 となり矛盾。good_ne と合わせ val_depleted_ne_zero は α−θ(ℓ) の非零も使用する。

[MuModelProductValueNeZeroOfDepleted.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/MuModelProductValueNeZeroOfDepleted.lean) では Atkin–Lehner の関係 lam'(Xm)=K lam(X)（対応する指標側）と K≠0 を用い、depleted product の非零因子 (α−θ(ℓ))lam(X) に χ⁻¹(ℓ)K/(χ⁻¹(ℓ)α) を掛ける。χ⁻¹(ℓ),α,K は非零なので像も非零。chapterM の v はさらに2/φ(N) を掛けた値で φ(N)>0。以上が glue2 の hv への実供給である。Rankin unfolding、entire continuation、positivity lemma、Hecke root の解析的排除、Atkin–Lehner の比例公式の全内部証明・原典比較は残る。

#### 3. 測度の parity・係数の上界・有限係数体

[ExistsMuModelMeasureOfEigenfunctional.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsMuModelMeasureOfEigenfunctional.lean)：s²=1、θχ(−1)=−s。tw2 N s の有限指標展開の係数は φ(N)⁻¹(1−sν(−1))。ν(−1)=s の項は係数0、ν≠θχ かつ ν(−1)=−s の項はレベルを U_ℓ^r で下げた後 hEig.kill により0、唯一の θχ 項の係数は2/φ(N)。従って適切な parity の test function に対し二つの評価はこの比例で一致する。val_r(a)=α^(−r)Σ_{n<B} c(n)a(ℓ^r n)。U 固有性とレベル降下により val_(r+1)=val_r。test function を高い法に引き戻しても値が変わらない。|ι⁻¹hatθ|≤1 は有限 Fourier 和の超距離三角不等式、tw2 の値も単位球内、α は unit なので一様上界を有限和 Σ_{n<B}|ι⁻¹c(n)| で取る。係数 α、N 次の根、s、有限個の c(n),θ(x) を添加した有限拡大の中で四則演算・有限和が閉じる。これは個々の r で異なる係数体を選ぶこととは異なる。局所代数的 test function に対して同じ parity 射影とレベル安定性を使い、v との差の一様評価を取得する。

[ExistsFiniteExtEisensteinUnitFunctionalMem.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/ExistsFiniteExtEisensteinUnitFunctionalMem.lean) の ν₀ は単元部分の parity 射影を用いる。P_s g(y)=(g(y)+ι⁻¹s·g(−y))/2 は s=±1 より P_s²=P_s、ℓ≠2 なので ||P_sg||∞≤||g||∞。Dirichlet ψ' では P_s の固有倍率 (1+ι⁻¹s·ψ'(−1))/2 が 1 または0。[DistributionApply.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/DistributionApply.lean) の ν₁(g)=κΣ_i β_iν₀(g(t_i·))。t_i は単元なので単元支持を保ち、法の変更と可換。ν₀ の一様上界 C を用い |ν₁(1_x)|≤|κ|Σ_i|β_i|C。κ=ℓ^k≠0 を十分大きい k で選び右辺≤1、有限係数体 E に β_i も添加しその整数環にすべての mass が入る。

#### 4. 有限 Fourier 変換・非零合同・Pin7

[ExistsIntegralPowerSeriesOfBoundedDistribution.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/IntegralPowerSeriesBounds/ExistsIntegralPowerSeriesOfBoundedDistribution.lean) で μ_r(x)=ν₁,r(1_x) と置く。指示関数の pullback は上の法で x に落ちる元の指示関数の和なので μ_r(x)=Σ_{y↦x}μ_(r+1)(y)。AmiceDist.amice により係数が整数環内の L を得る。ζ^{ℓ^r}=1 なら tval(L,ℓ^{3r},ζ) と ν₁,r(ζ^x) の差は |ℓ|_ℓ^{2r} 以下。AmiceDist の係数極限と打切り評価の本体は未監査。

[GaussSumTwistCongrOfMeasure.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/IntegralPowerSeriesBounds/GaussSumTwistCongrOfMeasure.lean)：単元 x について置換 b↦bx で Σ_b ψ'(b)ζ^{bx}=ψ'⁻¹(x)Σ_bψ'(b)ζ^b。ν₁ は単元以外の値を使わず線形。従って Gauss sum × ν₁(ψ'⁻¹) が捻りの Fourier 和に合同、係数のノルム≤1 と超距離三角不等式により多数の項を加えても誤差≤ℓ^(−2r)。[RestrictionToUnitsCongrOfMeasure.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/IntegralPowerSeriesBounds/RestrictionToUnitsCongrOfMeasure.lean)：M=ℓ^r、ξ は原始 M 乗根。Σ_{k=0}^{M−1}ξ^{k(y−x)}=M·1_{x=y} は有限等比級数（x≠y で分母非零）。重み h(x) のノルム≤1 で単元 x 上を和すると S_r=Σ_{x unit}h(x)mass(L,r,ξ,x) は ℓ^rν₁,r(h) と Cg(2r) で合同。ここで mass に 1/M を入れないことが精度2r を保つ。

DistributionApply の riem0 は h(x)=φ(x)x^e、φ=ι⁻¹ψ⁻¹ として T_i=φ(t_i)t_i^e が unit であることを使用。局所合同による character/power の誤差を抑え、N_r=ν₁,r(h) と A=κΣ_iβ_iφ(t_i)t_i^e·ι⁻¹v について |N_r−A|≤C'ℓ^(−r)。第6回の S₈≠0 と v≠0 と κ≠0 より A≠0。final の背理法：r 大で Cg(2r) S_r (ℓ^r N_r)、仮に Cg(n₀+r) S_r 0 なら

    |N_r| ≤ ℓ^(−n₀)+ℓ^(−r),
    |A| ≤ ℓ^(−n₀)+(1+C')ℓ^(−r).

n₀,r₁ を右の各項が |A|/2 未満となるよう選べば r≥r₁ で矛盾。従って ¬Cg(n₀+r) S_r 0。これが単なる power series の形式的非零より強い、Pin7 に実際に消費される一様非零合同。

[LawMono.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/LawMono.lean) の pinOf は hM=meas3 の cO,L,κ,φ,n₀,r₁ と hE の κ₀,vv,m₀,c₀ を取得。両係数環を含む c' を CoefUb で選び hMo で law を拡大する。κ₀/κ≠0、vv(m),α は unit。cg_scale において K=κ₀/κ、N を ℓ^(−N)|K|≤1 と選べば m≥N で |uK(x−y)|≤|K|ℓ^(−2m)≤ℓ^(−m)≤ℓ^(−(m−c₀))。p,s∈{±1} の一致／反対の枝に cg_cases を適用する。m の下限は max(m₀,N,1)。ν の不分岐性と Frobenius での unit ノルム、j の整数性、φ⁻¹ の ψ との一致も別々に渡し Pin7 を構成する。[KatoGlobalUnitLawOfSmoothedClasses.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/KatoGlobalUnitLawOfSmoothedClasses.lean) は章Mの供給、meas3、pinOf を実際に glue2 に渡す。hPin と hCh の入力供給を明示的に追跡できたが、Kato Euler 系と Hodge–Tate law の本体および上記解析的補題をすべて再計算したわけではない。

判定：第6回の未確認だった hCh と hv の内部ルート、MeasMu の有限指標射影、meas3 の非零合同、hPin の証明本体を再計算・照合。PCVB-V4/D-12 の解析的葉と Euler 系/HT law は未閉鎖。第三者独立査読・外部 Lean 全再ビルドは完了条件外。講義本文・manifest・共有規約は不変。

### 2026-12-19 横断監査第13回：端点非零性の正値性証明・Rankin の積分交換・Amice 係数

開始20:42 JST。第12回の解析的葉を固定版40e56babから追跡。ユーザー再確認により第三者独立査読・外部Lean全再ビルドは引き続き完了条件外。以下は同一担当者による再計算と別観点の照合である。

#### 1. 二段漸化式と Hecke 根の排除

[RootsNormLeOfBoundedTwoStepRecurrence.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/RootsNormLeOfBoundedTwoStepRecurrence.lean)：c₀=1、c₁=x+y、c_(r+2)=(x+y)c_(r+1)−xyc_r。差 d_r=c_(r+1)−yc_r は d₀=x、d_(r+1)=x d_r より d_r=x^(r+1)。したがって |c_r|≤CR^r (R≥0) なら |x|^(r+1)≤C(R+|y|)R^r。もし |x|>R なら |x|>0、両辺を |x|^r で割って r→∞ とすると |x|≤0、矛盾。x,y の交換で双方≤R。重根 x=y でもこの導出は割り算 x−y を必要としない。

[HeckeRootsNePrimePowMulRootOfUnity.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/HeckeRootsNePrimePowMulRootOfUnity.lean) の factors_ne_zero：u=χ⁻¹(ℓ)、c_r=u^r g(ℓ^r)。良い素点の Hecke 漸化式と uχ(ℓ)=1 により上記漸化式の x=α,y=β、xy=uℓ^{2e}。Rankin mean square の点ごとの評価 |g(n)|²≤C n^{2e+1} により R=ℓ^{e+1/2}。α が根 of unity なら複素絶対値1、|β|=ℓ^{2e}>R（e≥1）に矛盾。β=ℓζ なら ℓ進ノルムは ℓ⁻¹ だが、|α|_ℓ=1 と積から |β|_ℓ=ℓ^(−2e)、矛盾。α=ℓ^jζ (j≥1) も単位根条件と矛盾。Deligne の鋭い Ramanujan 評価を仮定する必要はない。

#### 2. 局所 Euler 因子の正値性

[TwoStepRecursionLocalEulerFactors.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/TwoStepRecursionLocalEulerFactors.lean) と [LocalPositivityEulerFactorPrime.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LocalPositivityEulerFactorPrime.lean)：b(p^r)=c_r、x+y=b(p)、xy=ω(p)、|ω|=1、|b(n)|²≤Cn。前節から |x|,|y|≤√p。T=p^(−1−s), s>0 では T<1、|x|²T,|y|²T≤p^(−s)<1。c_r=Σ_{i=0}^r x^i y^(r−i)（帰納法）から c_r z^r の絶対値≤(r+1)max(|xz|,|yz|)^r。よって以下の級数は絶対収束する。

    F(z)=Σ_r c_r z^r=1/[(1−xz)(1−yz)].
    V(T)=Σ_r |c_r|²T^r.

後者は c_(r+1)=yc_r+x^(r+1) を二乗展開し、絶対収束の下で和を取る。A=|x|²T、B=|y|²T、D=x conj(y)T、W=F(conj(x)T)=1/[(1−A)(1−conj(D))] と置くと

    V−1=B V + conj(D) W + D conj(W) + A/(1−A).
    (1−B)V=[1+conj(D)/(1−conj(D))+D/(1−D)]/(1−A)
           =(1−|D|²)/[(1−A)|1−D|²].
    V=(1−|xy|²T²)/[(1−A)(1−B)|1−D|²].

|D|²=AB、各分母は非零。重根の場合も同じ式。|xy|=1 より分子1−T²。

[ExpNormProductLeOne.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExpNormProductLeOne.lean)：z=(1,x,y) とし各 |z_i conj(z_j)T|<1。複素対数の原点中心の級数 −log(1−w)=Σ_{n≥1}w^n/n の実部は −log|1−w|。有限の i,j 和を取り

    −Σ_ij log|1−z_i conj(z_j)T|
      = Σ_{n≥1} T^n/n · |Σ_i z_i^n|²
      ≥ T|1+x+y|².

非負項の n=1 を残すため、複素数の順序や対数の分枝の加法性を仮定しない。指数化し9個の因子を列挙すると

    exp(T|1+x+y|²)(1−T)|1−xT|²|1−yT|²
      ·(1−A)(1−B)|1−D|² ≤ 1.

上記 F(T),V(T) の恒等式を代入して

    exp(T|1+b(p)|²) ≤ (1−T)^(-1)|F(T)|² V(T)(1−T²)^(-1).

これは局所正値性の実証明を閉じる計算であり、局所根の絶対値1を仮定したものではない。

#### 3. 大域化・実端点での非零性

[GlobalPositivityIneqMultiplicativeCoeff.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/GlobalPositivityIneqMultiplicativeCoeff.lean)：S(s)=Σ_{n≥1}|b(n)|²/n^{1+s}。絶対収束は 2|b(n)|≤|b(n)|²+1 と ζ(1+s)<∞。Euler 積は multiplicativity と絶対収束により L(1+s) に収束。有限素数積の V_p は smooth numbers 上の非負級数なので≤S(s)。p|M では b(p^r)=0 (r≥1) より F_p=V_p=1。[ProdPrimesBelowInvOneSubOneDivRpowLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ProdPrimesBelowInvOneSubOneDivRpowLe.lean) の ζ(1+s)≤1+1/s は Σ_{n≥2} n^(−1−s)≤∫₁^∞x^(−1−s)dx。[ProdPrimesBelowZetaTwoAddLeTwo.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ProdPrimesBelowZetaTwoAddLeTwo.lean) のもう一方の積は各因子≥1、(1−p^(−2−2s))^(-1)≤(1−p^(-2))^(-1) であり、全整数 n=2,…,K まで増やすと ∏ n²/[(n−1)(n+1)]=2K/(K+1)<2。X を固定し N≥X の有限積を取って N→∞ とすれば

    exp(Σ_{p<X,p∤M}|1+b(p)|²/p^{1+s})
      ≤2(1+1/s)|L(1+s)|² S(s).

[LseriesNeZeroReGeOneOfPositivity.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LseriesNeZeroReGeOneOfPositivity.lean)：w>1 の実点の零は X=0 で左辺1に矛盾。w=1 で Λ(1)=0 と仮定し複素微分可能性から |Λ(1+s)|≤cs (0<s≪1)。sS(s)≤C なら右辺≤2c²(s+1)C≤4c²C。p≡−1 (mod M) なら p∤M（p|M なら p|p+1）かつ Re b(p)=0 なので |1+b(p)|²≥1。exp(u)≥1+u から

    Σ_{p<X,p≡−1 mod M}p^(−1−s)≤4c²C.

X は任意に固定し s↓0 の有限和の連続性を適用、X に独立の上界を得る。[NotSummableInvPrimesCongrNegOne.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/NotSummableInvPrimesCongrNegOne.lean)：算術級数の対数密度 apLogDensity は (t−1)Σ_{p≡−1}log(p)p^(−t)→1/φ(M)>0。もし Σ1/p が収束なら (t−1)log p/p^(t−1)≤1（u≤exp u）より各項を1/pで支配、各固定 p の極限0、優収束で全体も0となり矛盾。従って Λ(1)≠0。t→1 の後に X→∞ を使っており、発散する無限和との無条件の極限交換はない。apLogDensity の上流は別途監査対象。結論は実数 w≥1 に限られ、複素半平面の全点または中心点の非零性へ拡張しない。

#### 4. Rankin 展開・収束・正則化

[RankinConvolutionCoeff.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/RankinConvolutionCoeff.lean) と [RankinDirichletSeriesIdentityHecke.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/RankinDirichletSeriesIdentityHecke.lean)：g(m)g(n)=Σ_{δ|gcd(m,n)}χ(δ)δ^{2e}g(mn/δ²)、b(n)=Σ_{ab=n}ψ(a)a^{e−1}θ(b)。畳み込みの添字 (m,n,δ) から (δ,a=m/δ,b=n/δ) へ全単射、mn=δ²ab。ψ(m)m^{e−1}θ(n)χ(δ)δ^{2e} = χψθ(δ)δ^{3e−1}ψ(a)a^{e−1}θ(b)。Dirichlet 変数 u=2e+s で平方支持部分の指数は δ^{3e−1−2u}=δ^{−(e+1+2s)}。従って L(χψθ,e+1+2s)·L(gb,2e+s)=L(ψg,e+1+s)·L(θg,2e+s)。χψθ は第12回の φ に対応し、因子のキャンセルはこの等式を使用する。s>0 で各積の絶対収束を要求する。

[RankinUnfoldingPeterssonEisensteinLatticeSum.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/RankinUnfoldingPeterssonEisensteinLatticeSum.lean)：h は cusp、b は重み e の modular form、k=2e+1、j=e+1、y=Im τ。|b(n)|≤C d(n)n^{e−1} と Σ d(n)²/n^{1+s}<∞ より Σ|b(n)|²/n^{2e−1+s}<∞。cusp の平均二乗級数 Σ|h(n)|²/n^{2e+1+s}<∞ と Cauchy–Schwarz により Σ|h(n)b(n)|/n^{2e+s}<∞。Ψ=conj(qs h)qs b·y^{k+s}。γ∈Γ₀(L)、J=cτ+d≠0 として y(γτ)=y/|J|²、指標 χ=φε（単元上）、h の変換は ε(d)J^k、b は χ(d)J^e。ゆえに Ψ(γτ)=φ(d)J^{e−k}|J|^(−2s)Ψ(τ)=φ(d)J^(−j)|J|^(−2s)Ψ(τ)。d は法 L,N の単元、ε の絶対値1を使用した。φ≠1 で法 L の指標和が零、latF_kills が成立。原版は regularized lattice sum の絶対収束形→gcd 分解→primitive pair の unfolding→unit strip の積分を用いる。

unit strip の測度 dxdy/y²、x∈[0,1) の Fourier 直交性と h(0)=0 により対角項のみ。各 n≥1 の y 積分は

    ∫₀^∞ exp(−4πny)y^{k+s−2}dy
       = Γ(2e+s)/(4πn)^{2e+s}.

指数 k+s−2=2e+s−1 を確認。絶対積分可能性、primitive pair の商測度・重複度、正則化級数の変換を供給する各定理の本体は残る。この段階で Rankin unfolding 全体を独立に閉じた扱いにしない。

[RankinIntegralTendstoAtZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/RankinIntegralTendstoAtZero.lean)：0≤s≤1 のとき y^s≤y+y⁻¹（y≥1なら≤y、0<y≤1なら≤1≤y⁻¹）。regularized lat に一様な C(y^A+y^(−A)) を取り、|qs b|·C(y^A+y^(−A))(y+y⁻¹) は moderate growth。cusp h とこの関数の Petersson integrability で s に独立な可積分優関数を得る。各 τ で lat_j(s)→lat_j(0)、y^s→1、可測性を確保して優収束を適用。e=1 の j=2 も regularized lat の仮定 j≥2 に入るが、通常の絶対収束する重み>2の Eisenstein 級数に置換しない。ここで必要な moderate growth・integrability の上流は残る。

#### 5. Amice 変換の係数・打切り評価

[NormSubOnePowThreeLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/NormSubOnePowThreeLe.lean) の amice は互換な μ_R(x)∈c.O から a_n(R)=Σ_{x mod ℓ^R}μ_R(x) binom(x.val,n) を定義。整数 binomial と有限和で a_n(R)∈c.O。c.O はコンパクトな有限係数環。同一の hyperfilter（atTop を細分する ultrafilter）に沿って各 n の極限 b_n∈c.O を取り L=Σ b_n X^n。原版は通常の列の極限を証明する方式ではなく、共通 ultrafilter で有限個の係数の極限を同時に取る。

ζ^{ℓ^r}=1、w=ζ−1 とすると |ζ|_ℓ=1、|w|_ℓ≤1。中間 binomial ℓ|binom(ℓ^r,j) (0<j<ℓ^r) は標数ℓで (1+X)^{ℓ^r}=1+X^{ℓ^r} から従う。ζ^{ℓ^r}−1=0 を展開して w^{ℓ^r}=−ℓΣ_{j=1}^{ℓ^r−1}(binom(ℓ^r,j)/ℓ)w^j。従って |w|^{ℓ^r}≤ℓ⁻¹。N=ℓ^{3r} とすると |w|^N≤ℓ^(−ℓ^{2r})≤ℓ^(−2r)（ℓ≥2）。有限 binomial 展開の N 以上の尾は |w|^N 以下。全 x の μ_R(x) 倍を加えても超距離性で同じ上界。R≥r なら ζ^x は mod ℓ^r のみに依存し、μ の整合から Σ_{x mod ℓ^R} μ_R(x)ζ^x=Σ_{x mod ℓ^r} μ_r(x)ζ^x。N は r 固定で有限なので共通 ultrafilter の係数極限をこの不等式に移して Cg(2r) を得る。係数の compactness と互換性を使用し、形式冪級数の無限評価や測度の存在一意性を勝手に追加しない。第12回の AmiceDist.amice の未監査本体をこの計算で再構成した。

判定：Hecke 根の排除、局所正値性・大域実端点非零性、Rankin の畳み込み・重み・収束・正則化への橋、Amice 係数と打切り精度を再計算。AP対数密度・cusp平均二乗・primitive pair unfolding・regularized Eisenstein の上流、Euler系と Hodge–Tate law の本体、外部原典との全対応は残る。PCVB-V4/D-12 を完全解消済みとはしない。PLAN のみを更新し、講義status・manifest・共通規約は不変。

### 横断監査第14回（2026-12-19）：局所コホモロジーの完全性と二次障害の移送

対象は D-9 / V15 / D-11 の第11回残件。固定 Lean 版 40e56bab の実ファイルから CohP → CohAx → B2 の接続を再構成する。以下の係数加群は有限離散、作用は連続、係数写像は線形かつ同変とする。

#### 1. CohAx の供給と H² の右完全性

[cohAxAr, b2Ar](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/TaylorWilesObstructionBound.lean) は arSum・arGlob・arLoc・arGE・arUr・arCk を集約し、基準レベルと各補助レベルに CohAx を供給する。ここで CohP の局所有限性・Tate 双対性・Euler 標数・大域有限性・大域 Euler 標数・Greenberg–Wiles・Poitou–Tate・tame local は前提であって、この集約自体で原典定理が証明されるわけではない。

[ArGlob.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/ArGlob.lean) は有限集合 S に ℓ 上の素点を含め、ℓ≠2 とし、ℓM=0 から同じ加法群・同じ作用を Z/ℓZ 加群に移す。微分の符号・作用が変わらないため H¹,H² と H³ の消滅を移送できる。[CohDimTwoLocalOfLocalFiniteness.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/PublishedTheorems/GaloisCohomology₂/CohDimTwoLocalOfLocalFiniteness.lean) でも同じ作用から dn が一致することを証明している。

[H2RightExactModLOfH3Subsingleton.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/H2RightExactModLOfH3Subsingleton.lean) の核心を再計算する。u:M→M'' を全射、K=ker u とし、2-cocycle c'' を任意の集合切断によって連続 2-cochain c に持ち上げる（有限離散ゆえ切断は連続）。d₂c(g,h,k)=g c(h,k)−c(gh,k)+c(g,hk)−c(g,h)。u d₂c=d₂c''=0 なので d₂c は K 値。d₃d₂=0 は g(h c(k,t))=(gh)c(k,t) と積の結合律を用いた項の対消去で成立する。H³(G,K)=0 から K 値の連続 b により d₂c=d₂b。よって c−b は 2-cocycle で u(c−b)=c''。H² の右完全性を得る。単に全射の切断を cocycle と見なしてはいない。

[CohAxIso.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/CohAxIso.lean) の連続群同型の輸送ではコンパクト・Hausdorff により逆写像も連続。cochain の引戻しと逆引戻しは d と可換なので H¹,H² の同型を得る。局所制限の可換図と円分指標の整合により局所化像と双対不変元も移る。従って各補助レベルの実際の群へ輸送するのが必要であり、基準レベルの有限性だけから一様評価を宣言していない。

#### 2. 局所余核と Poitou–Tate

[CkCastMod.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/CkCastMod.lean) は全射 q:∏_{v∈S}H²(G_v,M)→∏_w H²(G_w,Q_w) を構成する。w→S の単射と分解群の同型、各局所 H² の右完全性により、各 w の持ち上げを対応する v 成分に配置し他の成分を 0 とする。q∘res=loc₂。C= coker(loc₂) への全射を q' とする。[PoitouTateNormalised.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/PublishedTheorems/GaloisCohomology₂/PoitouTateNormalised.lean) の仮定は ℓ≠2 または F が全虚、r>0、原始 ℓ^r 乗根と正規化した局所 invariant、S が ℓ 上の素点を含むこと、円分指標と有限離散表現である。

Poitou–Tate の末尾写像 t に対し ker t=im res⊆ker q'。C の各元 c の持ち上げ s(c) を選び、c↦t(s(c)) とすると、二つの値が一致すれば差が ker t に入り、q' により元も一致する。従って |C|≤|target(t)|。target は Tate 捻り付き双対の H⁰ の線形双対で、有限 Fℓ ベクトル空間の双対は同じ濃度。H⁰ 条件は f(gm)=ε(g)f(m)。ここでは標準的な線形単射 C→target を構成したとは主張しない（切断は集合写像）。Poitou–Tate 自体の証明と局所 invariant の原典規格化は別責務。

#### 3. 非分岐型の局所 cocycle の持ち上げ

[UnrLoc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DegreeCountCohomology/UnrLoc.lean) は分解群の残余指標の積 χ:G_v→(k×)^n と J=I∩ker χ を用いる。|k|=ℓ^f なので有限像の位数は (ℓ^f−1)^n の約数であり ℓ と互いに素、ker χ は開。[UnrBare.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DegreeCountCohomology/UnrBare.lean) の degree_count₂ を再計算する。J が自明に作用する M で Z_J={z∈Z¹(G_v,M):z|J=0} と置く。I/J の位数 d は ℓ と互いに素。I 上の cocycle は I/J に降下し、S_z=Σ_{s∈I/J}z(s) と置けば S_z=d z(t)+tS_z、ゆえに z(t)=t(−S_z/d)−(−S_z/d)。したがって制限 res_I(Z_J) は M の余境界の制限像と一致する。res_I の核は I 上で消える cocycle で、Frobenius の値 m∈M^I によって決まる。実際 z(uφ)=u z(φ)、一方 z(φ(φ⁻¹uφ))=z(φ) なので m は I 不変。I と φ が稠密生成するため一意性を得る。存在は有限 M に対する ZhatFin の有限巡回商構成による。よって |ker res_I|=|M^I|=|ker(d₀|I)|、両写像の像も同じなので |Z_J|=|M|。なお unrBare の公開ラッパーは RootEquality.unrBare を呼ぶ。ここでは同ファイルの抽象証明を再現したが、ラッパー先の全構成は未監査。

[CardKerRangeAlt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/CardKerRangeAlt.lean) は H¹ur=Z_J/d₀M を用い、|H¹ur|=|M|/(|M|/|H⁰|)=|H⁰|。全射 M→M'' の核 K にも同じ議論を適用すると Z_J(M)→Z_J(M'') の核は Z_J(K)、従って像の濃度は |M|/|K|=|M''|=|Z_J(M'')|。有限性より全射。これは cohomology class のみでなく J 上で厳密に 0 となる cocycle の持ち上げである。[OdLam.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/OdLam.lean) の ℓ 上では局所余境界の元を係数全射で持ち上げ、ℓ 外ではこの Z_J 全射を使う。

#### 4. 局所条件付き H² の完全性

[PushforwardPreservesSelmerCocycles.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/PushforwardPreservesSelmerCocycles.lean) の組 (a,b_w) は d₂a=0、π_w res a=d₁b_w を満たす。余境界は (d₁x,π_w res x+y_w)、y_w は J_w 上で余境界となる局所 1-cocycle。通常の大域 H² とこの組の商を同一視しない。

[ExactMid.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/ExactMid.lean) の短完全列 D'→D→D'' は大域および各局所の係数で完全。中間の class [p] が右で 0 なら、g(p)=(dx'',π res x''+y''_w)。x'' は有限離散切断で、y''_w は前節の局所条件を保つ全射で持ち上げる。得られた余境界 b を引くと g(p−b)=0 が cochain レベルで成立。p−b は f の像に入り、各成分の f の単射性と d・π の可換性により逆像も局所条件付き cocycle となる。従って ker H²(g)⊆im H²(f)。逆包含は gf=0。

[CokerBound.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/CokerBound.lean) は右側の (a'',b''_w) を持ち上げる際、大域 H² の右完全性を使い、余境界の持ち上げで a の像を a'' に正確に一致させる。各 b_w は係数の集合切断で持ち上げる。この段階の defect e_w=π_w res a−d₁b_w は右に写して 0、従って左の係数への一意な逆像 c_w がある。d₂e_w=0 と左の単射性から c_w は 2-cocycle。もし [c_w]_w が loc₂ の像なら c_w=π_w res z−d₁x_w と書け、(a,b_w) から (kz,kx_w) を引いて defect が 0 となる。選んだ二つの持ち上げの defect の差が loc₂ の像なら、その差が左からの補正で持ち上がるため、余核の二元は同じ。よって局所条件付き H² の余核の濃度を Ck2 で上から抑える。大域 H² 全射だけで局所条件まで自動的に持ち上がるわけではない。

[OdSESInv.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/OdSESInv.lean) の係数完全列について、奇ブロック行列は同じブロックの成分が 0 の行列なので成分ごとの持ち上げが可能。基底変換 W は W D_ty=D_block W、従って W⁻¹ D_block=D_ty W⁻¹。型の異なるブロックが保たれ、局所上三角条件も成分ごとに扱える。局所商で g(q)=0 のとき、共役した像の下三角成分は 0。上三角かつ奇ブロックの成分だけを持ち上げて共役を戻した m₀ は局所商で 0、g(m−m₀)=0。大域完全性から m−m₀=f(m')、従って局所商の完全性。ℓ 外の π は同型なので直ちに従う。

#### 5. 二次障害から変形条件への移送

[TranslGen.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/TranslGen.lean) では i:M₀→M が同変単射、N_w は安定、ker π_w=i⁻¹(N_w)。連続 1-cochain x_i の d₁x_i が i(M₀) に入り、局所補正 b_iw が cocycle で、x_i|w−b_iw−iτ_iw∈N_w。ξ_i=(i⁻¹d₁x_i,π_w τ_iw) とすれば d₂d₁=0 および N_w の安定性から局所条件付き 2-cocycle。Σ c_i ξ_i=(d₁x₀,π res x₀+y_w) が余境界なら Ψ₀=Σ c_i x_i−ix₀ は cocycle。c₀²=1 から Ψ₀(c₀)=im₀ に対し ρ(c₀)im₀=−im₀。2 が単元なので Ψ=Ψ₀+d₀(i(m₀/2)) は Ψ(c₀)=0。局所補正 y_w の J_w 上の余境界を π_w の全射で持ち上げ、m₀/2 の補正を加えて局所条件も維持する。

[TranslDD.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/TranslDD.lean) の mk2(P,Z) は DD の ε'_j 成分 P_j と η 成分 Z のみを持つ。DD.epM(Y)·mk2(P,Z)=mk2(0,ΣY_jP_j)、逆順は mk2(0,ΣP_jY_j)。したがって基底変換後の η 成分は W⁻¹(Z+Σ[Y_j,P_j])W（符号は原版の wi1·mk2·w1 に対応）。P_j が偶、Y_j が奇なら交換子は奇で、型保存基底変換後の対角成分は 0。[Transl.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ArchimedeanH0Cards/Transl.lean) はこの係数・ブロック構成、ℓ 上の triN、ℓ 外の urLift、複素共役での補正を translGen に渡す。従って二次障害を消去した cocycle を実際の変形条件に移す経路を確認した。

判定：局所条件を保持する完全性、Poitou–Tate による余核評価の使用条件、二次障害の移送を再計算。CohP の外部定理供給の全監査、RootEquality.unrBare の上流、変形環・極限加群との全接続は残る。今回も PLAN の監査証拠を追記するのみ。第三者独立査読と外部 Lean 全再ビルドは除外済み。自己検算と別観点での読み直しを行い、定理の無条件成立や PLAN 完了を宣言しない。

### 横断監査第15回（2026-12-19）：Kato の平滑化と Hodge–Tate 合同の組立て

第12・13回で残した PCVB-V4/D-12 の局所表示・係数合同を追う。固定 Lean 版 40e56bab の [SmoothedZetaClassHodgeTateLawStatement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/SmoothedZetaClassHodgeTateLawStatement.lean) と [SmoothedZetaClassHodgeTateLaw.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SmoothedZetaClasses/SmoothedZetaClassHodgeTateLaw.lean) を照合。実装は K5.top で、[Imports.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SmoothedZetaClasses/Imports.lean) が law_of_inputs に K5.hco と exists_pres_smoothed を渡す。Euler 系の存在を仮定する h4 とこの h5 は別責務である。

#### 1. 同一の入力・固定指数・二種類の局所法則

[IsZetaSystemFixedExponent.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Foundations/IsZetaSystemFixedExponent.lean) では c₀ は r,n の前で固定し、各 r,n で Betti 側の lift bB と整数係数の余境界 b を取る。近似式は Y_r(s,y) ≡ YfB_r(s,y)+ρ_K(s)b(y·cyc(s)⁻¹)−b(y) (mod ℓ^n)。単に Y_r が有限レベルに存在するだけではない。[IsZWc](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Foundations/IsZetaSystemFixedExponent.lean) は同じ c₀ を用いる Y^x の有限和 Y=Σ_x cw(x)Y^x。第15回の h5 はこの Y、ShCoc、有限集合固定による一様合同、係数環への所属、j の valuation 比較、IsLamFR2 を入力とする。

[HtCoLOfEq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Foundations/HtCoLOfEq.lean) の HTCoL は慣性かつ cyc mod ℓ^m=1 の s で ℓ^c Z_m(s,y) ≡ ℓ^c h·lamv(s)+Σ_i o_i(j(s w_i)−j(w_i)) (mod ℓ^m) を要求し、o_i は FixIc かつノルム≤1、w_i も |j(w_i)|≤1。[HTPresNuOfPolys.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Foundations/HTPresNuOfPolys.lean) は一方で慣性固定の整数係数 P_i、P_i(ζ)≠0、KumPres と係数環を要求する。HTLawCsOfCoef は互換な原始根列 ζ_m、レベルごとの同じ多項式データに対する全原始指標の合同を組み合わせる。HTCoL の存在だけから HTLaw や非零性は出ない。

#### 2. 平滑化による局所単元表示

[SmoothedPresOfShCoc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SmoothedPresOfShCoc.lean) を再計算。ρ_K が分解群上で上三角、可逆なので下右成分 ν(s)≠0、慣性上では ν=1。下成分 z_s(y)=Y_m(s,y)_1 は z_{st}(y)=z_s(y)+ν(s)z_t(y cyc(s)⁻¹)。H=I∩ker(cyc mod ℓ^m)、d₀ と ℓ が互いに素として u=d₀ mod ℓ^m。円分指標の慣性上全射を用いて ρ∈I, cyc(ρ)=u, ρζ=ζ^d₀ を選ぶ。s∈H では ν(s)=ν(ρ)=ν(ρ⁻¹)=1。すると
- z_{ρ⁻¹sρ}(1)=z_{ρ⁻¹}(1)+z_{sρ}(u)
- z_{sρ}(u)=z_s(u)+z_ρ(u)
- 0=z_1(1)=z_{ρ⁻¹}(1)+z_ρ(u)

より z_s(u)=z_{ρ⁻¹sρ}(1)。H は ρ の共役で保たれる。係数座標 crd mod ℓ^m を取り、H 上の加法的かつ開部分群で消える座標を Kummer 指標として実現する。元 U_i∈Ω^H×、ℓ^m 乗根 V_i を取ると s(V_i)/V_i=ζ^{a_i(s)}。平滑化した元 W_i=U_i/ρ(U_i) は非零、分解群が valuation を保つので valuation(W_i)=1、共役で H 固定。根 V_i/ρ(V_i) の s による比は ζ^{a_i(s)−d₀a_i(ρ⁻¹sρ)}。従って平滑化係数は d₀ であり d₀⁻¹ ではない。HTPres に必要な P_i(ζ)=W_i は CycIne.exists_poly_of_fixed から供給し、P_i の全係数は A に入り I 固定。有限座標の合同を超距離不等式で合成し、平滑化 Z_s(y)=Y_s(y)_1−d₀Y_s(yu)_1 の表示を得る。単元性は元 U_i に仮定せず比に対して導出した。cw=0 の分岐は Y=0 なので空の表示で処理される。

ここで用いた慣性上の円分全射・KumFix.exists_kumVal・係数座標・CycIne.exists_poly_of_fixed の構成は原版呼出しを確認したが、各定理の証明本体はこの回で全件閉じていない。

#### 3. diamond 平均と係数の精度

[CmValuationNewformCongruence.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CmValuationNewformCongruence.lean) の inChi_avg。Δ=(Z/NZ)×、M=|Δ|>0、χ:Δ→Z_ℓ×、u(δ)=χ(δ)⁻¹。fχ=Σ_δ u(δ)D_δ f。D_d fχ=Σ_δ u(δ)D_{δd}f=χ(d)Σ_γ u(γ)D_γ f。従って fχ は InChi に入る。pr(D_δ f)=χ(δ)pr(f) より pr(fχ)=M pr(f)。ここでは M を ℓ 進単元と仮定しない。[IsLamFR2.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Foundations/IsLamFR2.lean) の diamond 同変性と IsLamFR を両方必要とする。

有限支持 S の λ_i=lam(1_i) に対し |λ_i|≤ℓ^k を一様に選ぶ。ℓ^kλ_i は整数ノルム。さらに |ℓ^v|≤|M| を選ぶと |ℓ^v/M|≤1。fχ の theta 級数の係数合同は各 u(δ) を Z_ℓ の mod ℓ^n の整数代表で近似して加える。各係数が整数ノルムなら誤差≤ℓ^-n、有限和の項数で精度が悪化しない。per(n) は単位ノルム、Cg(n,per(n+1),per(n)) なので任意 n≥m に対し |per(n)−per(m)|≤ℓ^-m（望遠和の最大値）。完備性や極限 per(∞) をこの計算には要求しない。

[Hco.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SmoothedZetaClasses/Hco.lean) は c₁,κ'≠0 を thdiam から取り、c'=c₁+k+v、κ₀=κ'/M≠0 と固定する。対象 m,s,y とは独立に c' を選ぶ。補助量 E=(ℓ^c₀ κ')Σ_δ χ(δ)⁻¹ lam(ℓ^m Qf_δ) のノルムに応じて k_E を選び n=m+k_E+c_L と深くする。これにより n−c_L≥m、|Eℓ^n|≤ℓ^-m。ここで E によって変化するのは近似深さ n で、結論の損失 c' ではない。λ の支持、χ の逆元、固定係数性、整数ノルムが各補正係数に保存されることを確認。

#### 4. 合同 chain の中間式

同ファイル chain の記号を用いる。μ=ℓ^m、ν=ℓ^n、|μ|<1、|v|,|u|,|P|,|C|,|lc|≤1、|p_n|=|p_m|=1。t=a(1+μv)+νu。仮定は |Y−P|,|F−p_nP|,|lcF−lcEt−C|,|p_n−p_m|,|Eν|≤|μ|。まず |1+μv|=1。恒等式
    lcEa(1+μv)=lc(F−p_nP)+lc p_nP−C−(lcF−lcEt−C)−lc u Eν
の各項がノルム≤1 なので |lcEa|≤1。従って
    p_np_m[lcY−lc p_m⁻¹Ea−p_n⁻¹C]
      =p_np_m lc(Y−P)−p_m lc(F−p_nP)
       +p_m(lcF−lcEt−C)+p_m lcEa vμ+p_m lc uEν−lcEa(p_n−p_m).
各項が |μ| 以下、左の前因子は単位ノルム。これで |lcY−lc p_m⁻¹Ea−p_n⁻¹C|≤|μ| を得る。Hco における Y=M·Y_m(s,y)_1、P=M·pr(f)_1、lc=ℓ^(c₁+k)、a=lamv(s) の代入後、ℓ^v/M を掛けても精度が落ちず、c' と κ₀ を含む HTCoL が得られる。E 単独のノルム≤1 を仮定する誤った簡略化を避けた。

#### 5. 指標の移動と Hodge–Tate law の接続

[SumTranslate.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SumTranslate.lean) の law_of_inputs。各 m で γ≡d₀ mod ℓ^m, γ≡1 mod N、β(y)≡y mod ℓ^m, β(y)≡1 mod N を CRT で選ぶ。β(yu⁻¹)γ は同じ代表条件を満たす。Σ_y ψ(y)V(β(y))=R が全代表選択で一定なら、y'=yu により
    Σ_y ψ(y)V(β(y)γ)=ψ(u)⁻¹ Σ_y' ψ(y')V(β(y'u⁻¹)γ)=ψ(u)⁻¹R.
従って平滑化した和は (1−d₀ψ⁻¹(d₀))R。χ(δ⁻¹)=χ(δ)⁻¹ は法 N の単元上で乗法性と周期性から従う。sum_chiVal で δ↔δ⁻¹ の置換、二重和交換、λ の線形性を使い、元の Fourier 和は −N^(2−k)·Gauss(ψ)·ψ⁻¹(N)·lam(up(χ-projection))。k=2e+1≥3、m≥1、ℓ∤Ncd、ψ 原始という条件を維持する。これを sum_translate と有限 x の cw 重み和に適用する。局所表示に同じ平滑化を用いるので、law_of_parts には hco、hpres、localGlue が揃う。得られる右辺は per に対応する単位列 v(m)、κ≠0、Gauss 和、ψ⁻¹(N)、平滑化因子を含む上記 Statement と一致する。−N^(2−k)≠0 は N>0 と標数0による。

判定：h5 の平滑化・局所単元表示・diamond 平均・精度損失の固定化・指標移動の主要計算を再構成。thdiam 内部、sum_unitVal と pieceT_unitSet_muModel_smoothedSb の全展開、localGlue・law_of_parts の内部、Kummer/円分全射/多項式表示の上流、および h4 の Euler 系の実供給は残る。Pin7 の非零性は第12・13回の別経路と合わせる必要がある。第三者独立査読・外部 Lean 全再ビルドは完了条件外。PLAN のみ更新し、講義status・manifest・共通規約は不変。

### 横断監査第16回（2026-12-19）：Kato の有限レベルから整数係数 Euler 系への接続

**対象・固定版。** 第15回で残した h4 の実供給を追う。原版の [ZetaUr](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/UnramifiedZeta/ZetaUr.lean) は `kato_global_unit_law_of_smoothed_classes` に実際に `UpperTheory.Kd.K4.kato_eulerSystem_integrality`、`UpperTheory.V.Z.Kato.K5.smoothedZetaClass_hodgeTateLaw`、Hecke 射影の存在定理を渡す。以下、固定 commit `40e56bab026552e089d7afcfeff08d2defb9c005` の h4 経路を読む。定理名による成立の推測ではなく、量化順序・係数・誤差の接続を再計算する。

#### 1. Betti 格子内部での一様な持ち上げ

- [PushLoc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/PushLoc.lean#L232-L345) の `mlB` は格子 B に対する持ち上げ指数 c_L と飽和損失 c_P を用い、まず c_1=c_L+c_P を固定する。任意の c_0≥c_1 を c_L+j と書けば j≥c_P。二つの近似 a,a' に対する持ち上げ b_1,b_2 は精度 n で一致し、飽和仮定により ℓ^{c_P}(b_1−b_2)=ℓ^n d (d∈B)。従って b−b'=ℓ^j(b_1−b_2)=ℓ^n(ℓ^{j−c_P}d)∈ℓ^n B。ここで格子外の商を取っていない。c_0 は r,n に依存しない。
- `coh_step` は CohB の余境界 b_0 自身も同じ指数で持ち上げ、F'−F_0−(s·b(yκ(s))−b(y))∈ℓ^n B を得る。有限レベルの合同を、点ごとの同値から格子内の余境界付き合同へ移す。ℓ^k の消去 `tf` は Kummer 完備化の ℓ-torsion-free を用いるため、この条件なしには成立しない。
- [Bcompl.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/Bcompl.lean) の完備性：f_k−f_{k+1}=ℓ^k d_k, d_k∈B とする。各 d_k を w+1 個の同次多項式係数で表し、係数ごとに adic 和を取る。有限精度で単元評価による表示が保たれ、Gam 不変性は全評価で等しいことと Hausdorff 性から極限にも残る。t_n=Σ_{j≥0}ℓ^j d_{n+j}∈B なら t_0=Σ_{k<n}ℓ^k d_k+ℓ^n t_n。f_∞=f_0−t_0 と置けば f_n−f_∞=ℓ^n t_n∈ℓ^n B。周囲の加群での収束だけでは不十分で、尾和も B に属することが必要。
- [CauchyFar.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/CauchyFar.lean) の係数復元では u=(j,1), j=0,…,w の値から Vandermonde 行列を使う。行列式は ∏_{0≤i<j≤w}(j−i)≠0。有限個の逆行列係数の分母を ℓ の固定冪で払えば、各精度 n+k の値の合同が係数の合同になる。固定の損失で同次多項式に戻せる。原版の `mlB` は以上と有限レベルの cocycle・push・余境界合同から `ml3` を呼ぶ。`ml3` の同時代表選択の内部および飽和 `pur` の供給は未監査。

#### 2. ShCoc と円分塔の整合性

[IsCompactIntegralCoefficients.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/IsCompactIntegralCoefficients.lean#L86-L212) の `mlOf2` は M=ℓ^{n+r}N²、κ_r(s)=cyc_{ℓ^r}(s)^{-1} を使う。rep(y) の円分像を y とすると h(s,y)=rep(y)^{-1}s rep(y·cyc_M(s)^{-1}) の円分像は y^{-1}cyc_M(s)y cyc_M(s)^{-1}=1。h(st,y)=h(s,y)h(t,y·cyc_M(s)^{-1}) なので、核上の cocycle z から F(s,y)=rep(y)·z(h(s,y)) を作れば F(st,y)=F(s,y)+s·F(t,yκ(s))。π が円分作用と可換なら、各 fiber の y→yκ(s) が全単射となり、push はこの恒等式を保存する。

[Ml.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/Ml.lean) が渡す二つの実定理は `kato_norm_compatible_cyclotomic_tower` と `katoZetaElement_normCompatible_in_lTower`。前者は r 方向の push と余境界合同、後者は n 方向の係数精度と余境界合同であり、同じ方向ではない。原版は `mlB` の結果 Y_B を pr で写す。pr の加法性・ℤ_ℓ 線形性・Galois 同変性により cocycle と push が保たれ、d∈B のとき |pr(ℓ^n d)_i|=ℓ^{-n}|pr(d)_i|≤ℓ^{-n}。従って任意 ε>0 に対し ℓ^{-n}<ε を選んで連続性を得る。値は cf.O 内。ここまでで IsZetaSystemFixedExponent、ShCoc、push 互換性、連続性、整数性という五条件の接続を確認した。

#### 3. tame 素点のノルム関係：係数と添字

[KatoTwistedClassNormCompatibleCyclotomic.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoTwistedClassNormCompatibleCyclotomic.lean#L220-L238) の `KatoClassHeckeEulerFactorRelation` では p∤ℓNcd に対して、CohB の意味で

    p Σ_{a∈(ℤ/p)×} Y_T(s,(a,y))
      ≡ p Y_0(s,y) − T_p Y_0(s,yp^{-1})
          + p^w D_p Y_0(s,yp^{-2}).

w=2e−1。p は ℤ_ℓ の単元であるため、p で割ると係数は 1, −p^{-1}T_p, p^{w−1}D_p となる。これは Betti 側であり、特殊化後の Euler 多項式と無条件に同一視しない。[KatoNormRelationTamePrime.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoNormRelationTamePrime.lean) は tame fiber 和、Hecke 行列の関係、sTopRel/sBridge を介してこの三項を結ぶ。[KatoNormRelationLevelTower.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoNormRelationLevelTower.lean) 末尾の補正は tame 成分の ℓ^{-2(r+n+1)} と reduction の ℓ² の積が ℓ^{-2(r+n)} になること。逆元の存在は p∤ℓ に依存する。twist 塔の r 方向と level 塔の n 方向の補正を混同しない。個々の row 計算、Siegel 単元の分布関係および Eichler–Shimura の一様例外集合の導出は別の残責務。

#### 4. 全成分に共通な指数、局所特殊化と h4

[AdmissibleWeightedDataMonoCoef.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/AdmissibleWeightedDataMonoCoef.lean#L15-L77) の g3 は各 x に `ml` を適用して c_1(x) を得る。有限集合 ℤ/N 上の C=max_x c_1(x) を選び、各 x の閾値以上である同一の C において Y_x を構成する。Y=Σ_x cw(x)Y_x。整数係数環に属する cw と線形性により ShCoc、push、連続性、整数性を保つ。∃C∀x∀r∀n の順序であり、レベル別の指数の存在から一様性を推測したのではない。

[KatoTameRelationProjected.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoTameRelationProjected.lean#L50-L201) では tame 版の閾値 c_1 と cw(x)≠0 の各成分の指数 m(x) を得て、M=max m(x) とする。係数 cw(x)ℓ^{M−m(x)} のノルムは ≤1。各成分の合同をこの係数で掛けて有限和にすれば、超距離三角不等式から同じ精度 r が保たれる。右辺の指数は ℓ^{M−m(x)}ℓ^{m(x)+c_1}=ℓ^{M+c_1} で成分に依存しない。余境界の補正も同じ係数で加える。S' は先に選ばれ、後から各 n,w,ψ_w を量化する。ここで得た共通の k=M+c_1 を用い、`top` は Y'=ℓ^kY、指数 C+k として `isZWc_raise` に渡す。ℓ^k 倍は Cg の精度を悪化させず、整数係数性と push を保つ。さらに `middle_glue2` に twist、Frobenius、局所条件、tame 特殊化の仮定を渡して Sys、IwSys2、SpLink と同じ Y' を得る（[top](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/AdmissibleWeightedDataMonoCoef.lean#L132-L209)）。これが h4 の実引数である。固定指数、有限和、余境界、二方向の塔、射影後のノルム評価の接続を確認したが、`middle_glue2` の内部と各局所特殊化の全証明は未監査。

**判定。** h4 の供給元の特定と、一様指数・格子内の合同・円分塔・tame 係数・有限成分和の整合性を再計算した。未閉鎖：`pur`、`liftH`、`ml3`、各 Siegel 分布・row/Hecke 関係、`middle_glue2`、局所特殊化、原典との完全対応。第15回の Hodge–Tate 側の残責務も維持する。第13–16回の進展は PLAN の監査記録に限り、既存講義と manifest の完成状態は変更しない。第三者独立査読および外部 Lean 全再ビルドはユーザー承認に従い完了条件外。

#### 5. 二方向の合同を同時に整合化する ml3（追加検算）

[AdicEqZeroOfMemAll.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/AdicEqZeroOfMemAll.lean) の `mittagLeffler_algebraic` と `ml3` を特定した。1節で保留した同時代表選択の内部を次のように確認する。

- C_r を cochain、B_r を補正の 0-cochain、d_r を余境界写像とする。P_r は cochain の push、p_r は補正の push。π_r が全射なので各 fiber に一つの代表 τ(x) を選び、b'(τ(x))=b(x)、他を 0 とすれば p_r b'=b。有限 fiber 和の置換 x'→x'κ(s) によって P_r d_{r+1}=d_r p_r。
- N_{r,n} を各値が ℓ^n B に属する cochain の加法部分群とする。精度方向の誤差を F_{r,n+1}−F_{r,n}−d_r b_1∈N_{r,n}、塔方向を P_rF_{r+1,n}−F_{r,n}−d_r b_2∈N_{r,n} と書く。対角上の補正 b_k が決まったら、全射性で p_k b_{k+1}=b_k−b_2−p_k b_1 を解く（b_1 は r=k+1,n=k のもの、b_2 は r=k,n=k）。すると P_k(F_{k+1,k+1}+d_{k+1}b_{k+1})−(F_{k,k}+d_k b_k) は P_k の像の精度誤差と塔方向誤差の和なので N_{k,k} に入る。
- Q_0(r)=F_{r,r}+d_r b_r、Q_{j+1}(r)=P_r Q_j(r+1) と定義。帰納法で Q_{j+1}(r)−Q_j(r)∈N_{r,r+j}。さらに n≤r+j なら Q_j(r)≡F_{r,n}+d_r a (mod N_{r,n})：j=0 は精度方向の合同を有限回加え、j+1 は P_r d_{r+1}=d_r p_r と塔方向の合同を使う。j=n と取って補正 β_{r,n} を選ぶ。G_{r,n}=F_{r,n}+d_rβ_{r,n} とすれば G_{r,n}≡Q_n(r) mod N_{r,n}。従って G_{r,n+1}−G_{r,n}∈N_{r,n} と P_rG_{r+1,n}−G_{r,n}∈N_{r,n} が同時に成立する。対角列を使うことで任意の二次元の代表選択を仮定していない。
- B の ℓ-adic 完備性から Y_r(s,x)=lim_n G_{r,n}(s,x) が存在し、Y_r−G_{r,n}∈N_{r,n}。余境界の cocycle defect は 0、F の defect は N_{r,n}、Galois 作用は ℓ^n B を保存するので、Y の defect は全 n で ℓ^n B に属する。Hausdorff 性（∩_n ℓ^n B=0）により厳密な ShCoc。push の差も同じ議論で 0。連続性は任意の n に対し F_{r,n} と作用 σ が局所合同、κ が局所定数であることから G_{r,n} が局所合同となり、Y との差は精度 n で消えることによる。

したがって ml3 の代数的 Mittag–Leffler 型の対角補正と完備化への移行は今回の確認範囲に追加する。1節・4節に掲げた他の残責務、とりわけ `pur`・`liftH` の実供給と `middle_glue2` の内部は維持する。

### 横断監査第17回（2026-12-19）：Betti格子の飽和・奇数重みの持ち上げ・関数体ノルム

開始21:33 JST。第16回の pur と liftH の残件を固定版40e56babの実装で再計算する。第三者独立査読・外部Lean全再ビルドは承認済みの完了条件外。

#### 1. 飽和損失 pur の固定値

[MemAOfPow.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/MemAOfPow.lean) の pur（第16回PRコメントの検算を正本へ反映）。b(u)=Σ_{i=0}^w u₀^i u₁^(w−i)c_i、c_i∈A、Gam 不変。V_{ti}=t^i (0≤t,i≤w)、D=det V=∏_{0≤i<j≤w}(j−i)≠0。adj(V)V=D I より D c_i=Σ_t adj(V)_{it}b(t,1)。b の全評価が精度 n で零なら D c_i∈ℓ^n Khat。D=ℓ^c u（u は単元、c=v_ℓ(D)）を分解し ℓ^n k_i=ℓ^c c_i を得る。c は w,ℓ のみに依存し、n や b に依存しない。

mem_A_of_pow は ℓ^e k∈A から k∈A を示す。m 任意、精度 m+e で ℓ^e k の類を f∈Un(ℓ^(m+e))、k の類を g∈K× で表示。cls の積→和と核の ℓ^(m+e) 乗表示から g^(ℓ^e)=f t^(ℓ^(m+e))。局所冪単元の積閉性・根降下より g∈Un(ℓ^m)。評価を m へ落として k の ASet 条件を得る。従って k_i∈A。b'(u)=Σ_i u₀^i u₁^(w−i)k_i とすれば ℓ^n b'=ℓ^c b。γ∈Gam に対し ℓ^n(γb'−b')=0、Kummer 完備化の ℓ-torsion-free を各 u で使い b' の不変性を得る。これで b'∈B。A の飽和は周囲の完備加群の飽和から自動で従うのではない。局所冪単元の根降下・Kummer 核・無捩れの上流定理は残す。

#### 2. Hilbert 90 と中央合同行列

[GamMono.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/GamMono.lean) の h90。互いに素な A,R に対し sA+rR=1、P=AR、c=sA−rR、j=−4sr とおく。c²=1+Pj。z=[[c,P],[-Pj²,c(1−Pj)]] の行列式は c²(1−Pj)+P²j²=(1+Pj)(1−Pj)+P²j²=1。z≡−I mod A、z≡I mod R、mod P では cI なので全 γ の交換子 γzγ⁻¹z⁻¹ は Γ(P) に入る。A は WNℓ^v の ℓ-primary 部分、R はその prime-to-ℓ 部分を取る。ℓ^v|A、N|R、W|AR。W は a と有限個の m 乗根代表 U_γ の全レベルを固定するように選ぶ。従って z は Γ(W) 固定体上で slash 作用と可換で、−z∈Γ(ℓ^v)、z∈Γ(N)。

slash を右作用 S_{pq}=S_q S_p とする。InvH から S_p(a)=a U_p^m。S_{pq}(a)=a(U_q S_q U_p)^m なので U_{pq}/(U_q S_q U_p) は m 乗根 of unity。Ω が代数閉、slash が Ω を固定するのでこの比は S_z で固定。t_p=U_p/S_z U_p とすると t_{pq}=t_q S_q(t_p)。U の選択で変わる根 of unity は分子分母で消える。有限個の異なる制限作用 res_p 上で t は well-defined。乗法指標の線形独立性により H(y)=Σ_p t_p res_p(y)≠0 となる y を選ぶ（和は異なる制限作用のみ）。右作用の添字置換から S_q H=t_q⁻¹ H、β=H⁻¹ で S_qβ=t_qβ。従って f=a/(S_z a β^m) は H 固定：S_q(a/S_z a)=(a/S_z a)t_q^m、S_qβ^m=t_q^mβ^m。ここで m 乗根の一貫した選択を仮定しない。

#### 3. 付値の一様指数 eb

[BddOrder.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/BddOrder.lean) の jan：q=e^(2πiz)、j の q 展開の先頭が q⁻¹。高い虚部では |q j−1|≤1/2。G=qj−1 の半径1の円板の Cauchy 評価は |G'|≤1/2。j'(z)=0 と仮定すれば |G'|=2π|qj|≥π>1/2 に矛盾。j が a∈C を取らないと仮定すると (j−a)⁻¹ は正則かつ SL₂(Z) 不変、高い虚部で有界なので不変有界関数の定数性を使い j'=0 に矛盾。基本領域の虚部下限 √3/2、実部絶対値≤1/2、高い虚部では j'≠0。残るコンパクト集合で j' の零点次数は有限上界 E。正則関数の孤立零点性と有限被覆を用いる。j(z)−j(τ) の零点次数は j' の次数+1。Möbius 変換の微分 (cz+d)⁻²≠0 なので次数を保ち、全上半平面で E+1 の上界を得る。

[SlFixPoly.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/SlFixPoly.lean#L337-L520) の eb：上の次数上界を E₀ とし E=E₀!。x≠0 はある有限レベル体 F に属す。F/Ω(j) は有限 Galois（固定体が Ω(j) であることを使用）。W が affine j-line の上の付値で (j−c)⁻¹∉W となる c があれば j(τ)=ε(c) となる τ を取る。W と解析点 τ の付値は Ω(j) に同じ制限を持つので Galois 共役で比較する。σx の解析分子分母の次数を n_A,n_B、j−c の次数を d (1≤d≤E₀) とする。d|E なので m₁−m₂=E(n_A−n_B)/d を非負整数 m₁,m₂ の差で実現。y=(j−c)^(m₁−m₂) は全 SL₂(Z) 固定、x^E/y の解析次数は E(n_A−n_B)−d(m₁−m₂)=0。単元とその逆が付値環に入るため valuation=1。W がすべての (j−c)⁻¹ を含む場合は Ω(j) で自明、有限代数拡大でも自明となり y=1。E は W,x の前で固定する。解析点付値の存在、同じ制限を持つ付値の共役、不変有界関数の定数性等の呼出しは別責務。

#### 4. liftL のノルム降下と格子への極限

[CountSpanEqZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/CountSpanEqZero.lean) の cdAbs：各 affine 素点で f の位数が m の倍数なら (f)=I^m。類群の m' 可除性で [I]=[J]^m'。従って I(x)=J^m' となる x≠0 があり J^(mm')=(f x^m)=(f/h^m)、h=x⁻¹。この補正によって位数が mm' の倍数に上がる。類群そのものの可除性は原典供給を要する。

[RelOfComap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/RelOfComap.lean) の nsAbs：有限 Galois 関数体拡大 K⊂L、定数体は代数閉。Tsen/C1 によるノルム全射から N(g₀)=f を選び g₀=a/b、g=ab^(m−1)=g₀b^m。N(g)=f N(b)^m なので下の全素点の位数は m の倍数。剰余体が定数体に等しいため各素点の inertia degree は1（ramification index が1という主張ではない）。上の同じ下素点を覆う素イデアルは Galois 共役で移せる。P(x)=E^m とするには類群補正が必要で、原版は (x)P=(y)E^m を用いる。e を P→Q の共役とすると (x e(y))P e(E)^m=(y e(x))Q E^m、N(xe(y))=N(ye(x))。全素イデアルの有限積にこの関係を適用し、下の各素点の総出現数が m の倍数なので、選んだ上の代表素点に集めた積が D^m となる。関係から (xg)/(y) の局所位数は m の倍数、N(x)=N(y)。f'=g₀x/y なら N(f')=f、g=g₀ b^m により局所 m 冪単元条件も保持する。Tsen と類群可除性、任意の付値環へのイデアル表示の移送は残す。

[ProdEqNorm.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/ProdEqNorm.lean#L143-L252) の step は H' 正規⊂H、−I∉H で、固定体 F⊂F' の Galois 群を H/H' の作用と照合する。[ExistsOfFixed.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/ExistsOfFixed.lean) の faith は Siegel 単元から作用核が ±H' であることを供給する。−I∉H より H 内で核は H'。剰余類代表 δ_i が全自己同型に一対一対応するので ∏_i S_{δ_i} f'=N(f')=f h^m。ここで h は cdAbs の補正の逆元。faith の根拠となる Siegel 単元の生成・合同判定は未閉鎖。

[EvalSmulCong.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/EvalSmulCong.lean) の trc：H⊂Γ(ℓ^n) なので各 h∈H に対し lam·hu≡lam·u mod ℓ^n、S_h(a)/a は ℓ^n 乗冪ゆえ cls(S_h(a))=cls(a)。よって余剰類の代表変更は trace の合同を保つ。H'⊂H の代表 δ_i、H⊂Gam の代表 γ_j の積 δ_i γ_j が H'⊂Gam の代表となる。積のノルム関係を cls で和に変えると Σ_i cls(S_{δ_i}a')=cls(a)、従って trace の精度 n が保たれる。[NegOneNot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/NegOneNot.lean) の St.next は H'=H∩Γ(ℓ^(n+1)) を取り、m=ℓ^n,m'=ℓ として step を適用。−I∉H は ℓ≠2,n≥1 から従う。再帰で精度 n+k の trace t_k を作り、trc による同次多項式表示と不変性を用いて CauchyFar.lim の固定指数 c で B に持ち上げる。liftL はこの c を n,H の前で選ぶ。

#### 5. liftH の最終符号と分母

[TraceHeckeCongruenceVanish.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/IwahoriReduction/NormProducts/TraceHeckeCongruenceVanish.lean) の liftH。n=0 は mod 1 の零商。n≥1 では h90 により a/(S_z a)=f h^(ℓ^n) を得る。a と S_z a の局所単元表示を g,g' で取り、eb を g/g'/h に適用して y∈Ω(j)×、valuation((g/g'/h)^E/y)=1 とする。すると
    f^E/y^(ℓ^n) = [(a/g^(ℓ^n))/(S_z a/(g')^(ℓ^n))]^E · [((g/g'/h)^E)/y]^(ℓ^n)
の両因子の付値は1。f^E は H 固定で非零、LUnH を満たす。cls(f^E)=E(cls(a)−cls(S_z a))。liftL に入れて B の b が得られる。

A=tr_H(γ,x)(u)、B=tr_H(zγ,x)(u)、C=tr_H(γ,S_z x)(u) と置く。zγ は交換子が H に属するため同じ代表系を与え、trc より A−B≡0。z≡−I mod ℓ^n かつ w が奇数なので B+C≡0。liftL から b−ℓ^c E(A−C)≡0。よって
    b−2ℓ^c E A = [b−ℓ^c E(A−C)]−ℓ^c E(A−B)−ℓ^c E(B+C) ≡0.
2E=ℓ^s u (u 単元) と分解し u⁻¹b∈B を選ぶと u⁻¹b≡ℓ^(c+s)A。固定指数 c+s は n,H,lam,a,x に依存しない。w 偶数では符号が反転せず、この証明をそのまま適用できない。

**判定。** pur の格子飽和、h90、eb の一様次数、liftL のノルムと極限、liftH の奇数重みの符号・固定指数の主要論証を再構成した。第16回の pur/liftH の抽象呼出しは実装本体へ到達したが、Tsen・類群可除性・Siegel単元の生成と分布・解析/付値比較・Kummer 基本定理の供給を全件閉鎖したとはしない。middle_glue2 と局所特殊化を次に追う。PLAN のみ更新、章・manifest・共通規約は変更しない。同一担当者の再計算と別観点の照合である。

### 横断監査第18回（2026-12-19）：Shapiro 系の特殊化・慣性群の非分岐性・一様分母

第16回の `middle_glue2` の供給を固定版40e56babの実ファイルまで追跡し、第17回で得た Betti 格子側の供給との接続を確認する。第三者独立査読・外部Lean全再ビルドは承認済みの完了条件外。

#### 1. 特殊化と極限での cocycle 恒等式

[SpecCauchy.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SpecCauchy.lean)、[SpecApproxCocycle.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SpecApproxCocycle.lean)、[NormSubMulAddLeOfUltrametricReplace.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/NormSubMulAddLeOfUltrametricReplace.lean#L23-L113)。U_r=(Z/ℓ^rZ)×、π:U_(r+1)→U_r、κ_r(s)=cyc_r(s)^−1。η_r(x)=val(x)^−e χ_r(x)。r≥1 で val(x) は ℓ 進単元。r=0 は精度0のみを要求し、mod 1 の代表0を単元とは見なさない。係数環 O_c 内に η_r,Y_r があり、|η_(r+1)(x')−η_r(πx')|≤ℓ^−r、|η_r(x cyc_r(s))−θ(s)η_r(x)|≤ℓ^−r。W(s)=θ(s)ρ(s)。

A_r(s)=Σ_x η_r(x)Y_r(s,x) と置くと、fiber push の恒等式から
A_(r+1)(s)−A_r(s)=Σ_x' [η_(r+1)(x')−η_r(πx')]Y_(r+1)(s,x')。
整数係数と超距離三角不等式で全 s・成分についてノルム≤ℓ^−r。r'≥r に対する差も≤ℓ^−r。有限係数環 O_c のコンパクト性・完備性で y(s)=lim_r A_r(s)∈O_c²、同じ誤差評価が成立する。Qbar_l 自身の完備性は仮定しない。

ShCoc から A_r(st)=A_r(s)+ρ(s)Σ_x η_r(x)Y_r(t,x κ_r(s))。x'=x κ_r(s) と置換し、差は
A_r(st)−A_r(s)−W(s)A_r(t)=ρ(s)Σ_x'[η_r(x' cyc_r(s))−θ(s)η_r(x')]Y_r(t,x')。
全行列成分が整数ノルムなので≤ℓ^−r。極限で y(st)=y(s)+W(s)y(t)。各有限和の連続性と s に一様な近似で y は連続。SpLink は成分1の誤差評価。同時に ρ(s)ρ(t)=ρ(st) を θ(s)θ(t)≠0 から得る。分解群上の下行 ρ(s)_{10}=0、ρ(s)_{11}=ν(s) より (ρ(s)ρ(t))_{11}=ν(s)ν(t)、よって下成分の層は IwSys2 を満たす。

#### 2. 非分岐性を与える無限塔の機構

[UnivNormUnramOfOrderOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/UnivNormUnramOfOrderOf.lean#L199-L343)、[TameShapiroSystemLimitUnramifiedAwayFromL.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/TameShapiroSystemLimitUnramifiedAwayFromL.lean)。q≠ℓ、I 慣性群、J は prime-to-ℓ 型の野生・tame 部分を吸収する部分群、I は J と tame generator γ で位相的に生成される。円分指標は I で自明。Frobenius φ に対し φγφ^−1=γ^N j (j∈J,N=normV q≥2)、φ は J を共役保存する。この局所構造の供給は原典との照合を残す。

各層の J 上 cocycle を平均して余境界化する。有限商の位数 d は ℓ と互いに素なので 1/d は整数ノルム。作用が有限商を通るように開核を選び、その核上の加法的 cocycle は prime-to-ℓ 性で零となることが必要である。原版の exists_open_ker と exists_cob_of_coprime がこの経路を担う。J 上の余境界 v_r,x を引いた γ の残差 a_r(x) を考え、W_o={(ρ(γ)−1)v : v∈V^J} とする。J 上の補正の選択差は V^J に入るため残差の剰余類は well-defined。Frobenius の共役関係と cocycle の等比和から
a_r(x κ_r(φ)) ≡ T a_r(x) mod W_o,
T=ρ(φ)^−1 Σ_(i=0)^(N−1)ρ(γ)^i。
T は W_o を保存する（等比和×(ρ(γ)−1)=ρ(γ)^N−1 と φγφ^−1=γ^N j を使用）。有限次元商上の線形作用 S に対し周期点を固定する共通の正整数 E を取る：S の特性多項式の有限個の根のうち根 of unity の位数の最小公倍数でよい。S^d v=v なら X^d−1 は標数0で重根なしなので周期部分は半単純、S^E v=v。よって a_r の剰余類は x→x κ_r(φ)^E で不変。

Frobenius の円分像 N の有限レベルの位数の ℓ 部分は非有界。仮に ℓ 部分が ℓ^k に有界なら、位数は (ℓ−1)ℓ^k を割り N^((ℓ−1)ℓ^k)−1 が任意の ℓ^r で割れることになり N≥2 に矛盾。tame 版では固定下層を保つ冪 M を使い、u_r^M の位数の ℓ 部分も非有界。有限 fiber 上で u_r^(ME) の巡回軌道を取ると、各軌道和は商空間で o_r 倍の代表値（o_r=order(u_r^(ME))）。代表値の和のノルムは≤1、|o_r| を任意に小さくできる。norm compatibility で同じ下層残差 b がこれらの和に合同だから b は W_o の閉包、有限次元線形部分空間 W_o は閉なので b∈W_o。γ 上でも余境界を調整でき、J と γ の稠密生成・連続性で I 全体で成立する。

通常版の [ShiftedCocycleLimitIntegral.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ShiftedCocycleLimitIntegral.lean#L136-L211) は別の有限生成 O_c 加群による議論を使う。z_r,x=Y_r(−,x)|_I の類を coc/cob に置き、Frob 作用 F[z](s)=W(φ)z(φ^−1 sφ) とする。ShCoc により F[z_r,x]=[z_r,x cyc_r(φ)]、差は W(s)Y_r(φ,x cyc_r(φ))−Y_r(φ,x cyc_r(φ))。同じ fiber 和互換性が成立する。有限生成性および normCompatible_system_frobenius_eq_zero の供給により各層が余境界となる。この二補題の本体は次回追跡し、通常版を tame 版の証明で置換したとはしない。

#### 3. 余境界条件が極限で保存される理由と twist の戻し

tame 版 exists_cob_of_limit は近似補正 v_r の有界性を仮定しない。全 (s,i) の行 a=(W(s)−I)_{i,*} と右辺 f_i(s) の組 (a,f_i(s)) が張る線形部分空間 U⊂Qbar_l³ を考える。各行で f_i(s)−a·v_r→0。有限線形結合でも同じ極限0。もし (0,1)∈U なら定数1→0 の矛盾。よって U を消し (0,1) を消さない線形汎関数 g を取り v_j=−g(e_j,0)/g(0,1) とすれば a·v=f_i(s)。通常版の coboundary_of_padicAlgCl_uniform_approx の呼出しはこの補題と区別する。

[UnramifiedAwayFromLOfTwistedShapiroLimit.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/UnramifiedAwayFromLOfTwistedShapiroLimit.lean)：通常版はまず ρ=θ^−1W に対し y|_I が余境界となることを得る。θ|_I=1 なら W の余境界そのもの。そうでなければ s∈I,θ(s)≠1 を取り、W と ρ の両 cocycle 恒等式を比較すると (1−θ(s)^−1)W(s)y(t)=0 (t∈I)。W(s) 可逆・係数非零ゆえ y(t)=0。従ってこの場合も W の余境界（補正0）。twist の非分岐性を暗黙に仮定しない。

#### 4. tame 系の極限と全悪素点で共通の分母

[TameClassLimitOfNormCompatibleShapiroSystem.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/TameClassLimitOfNormCompatibleShapiroSystem.lean)：a∈Z/ℓ^nZ の添字を固定して A_r(s,a)=Σ_x η_r(x)Yw_r(s,(a,x))。第1節と同じ誤差で Yt(s,a) を得、Yt(st,a)=Yt(s,a)+W(s)Yt(t,a ψ(s))。仮定の Σ_a A_r(s,a)≈P A_r(s)+δ_W b_r を、|P|≤1 により右辺 P y(s)+δ_W b_r に変更しても精度は悪化しない。b_r∈O_c² はコンパクトなので部分列 r_k→∞ と b'∈O_c² を取る。同一部分列を全 s に対して使う。有限和・線形写像の連続性と誤差→0 から Σ_a Yt(s,a)=P y(s)+δ_W b'。b_r 自身が Cauchy であるとは主張しない。

[RatUnramToIntUnram.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/RatUnramToIntUnram.lean)：各 q の慣性上 A_s=W(s)−I の行の張る階数で場合分けする。非零な x∈O_c は x u=ℓ^k となる u∈O_c を持つ（x の整関係から非零定数項 a∈Z_l を x の倍数として得、a の単元部分を除く）。階数2では独立な二行 α,β の行列式 D に適用し、D u=ℓ^m。Cramer の公式で ℓ^m v∈O_c²。階数1では非零行 α の j 成分 α_j を選び α_j u=ℓ^m、t_j=u Y_i(s)、他成分0。全行が α の倍数なので A_t t=ℓ^m Y(t)。階数0なら Y=0 で m=0。m は W,c,I のみに依存し、Y や余境界補正 v に依存しない。

[NormSubMulAddLeOfUltrametricReplace.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/NormSubMulAddLeOfUltrametricReplace.lean#L124-L253) の middle_glue2 は有限集合 S に対し m=max_(q∈S) m_q を固定。tame 系は q≠w,ℓ で ψ,θ が慣性上自明なので第2節で rational coboundary。q∈S は補正に ℓ^(m−m_q) を乗じる。q∉S は W が慣性上恒等のため Yt=0、補正0。y,Yt,b',Y_r の下成分に同じ ℓ^m を掛けるので norm 関係・IwSys2・SpLink は維持。P と u は変更しない。Frob 条件の誤差 Cg n P (u det(W(σ)−1)) もそのまま。最後に [TameOfShCoc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/TameOfShCoc.lean) で Yt(s,ofAdd(−a)) と置き、乗法添字 a ψ(s) を加法添字 a−ψ(s) に変換する。負号は Σ_a の全単射と整合する。

**判定。** middle_glue2 の主経路、特殊化の誤差、tame 側 fiber 軌道による非分岐性、補正の極限、階数別の一様分母を再構成した。通常版の有限生成 O_c コホモロジー加群と Frobenius 消滅補題、局所慣性群構造の供給、Siegel 単元分布からの実入力、Pin7 の最終組立は残る。今回も PLAN のみ更新し講義status、manifest、規約は不変。第16回の抽象呼出しを具体化したもので、全数学的残責務の完了判定ではない。

### 横断監査第19回（2026-12-19）：有限生成慣性コホモロジーと Frobenius 軌道による消滅

第18回の通常版の残責務を固定版40e56babで追跡する。tame 版の Qbar_l 線形商による消滅と通常版の O_c 加群による消滅を混同しない。第三者独立査読・外部Lean全再ビルドは承認済みの完了条件外。

#### 1. 野生慣性の整数余境界

[ExistsIntegralCoboundaryWildInertiaAwayFromL.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsIntegralCoboundaryWildInertiaAwayFromL.lean)。q≠ℓ、P=Wild(B)。整数係数 cocycle z と W から affine 行列
M(s)=[[W(s),z(s)],[0,1]]
を作る。積の右上成分は W(s)z(t)+z(s)=z(st) なので M は P 上の準同型。M(1)=I。連続性と全成分の整数性を使用。

任意の野生慣性元 σ と1の近傍 V に対し σ^m∈V, ℓ∤m を得る。有限指数の固定部分群に入る冪 N を N=ℓ^a m と分ける。剰余標数 q≠ℓ なので ℓ^a は付値環の単元。wild の fixed_of_pow_fixed / mem_of_wild を使い σ^m も同部分群に入れる。この野生慣性の上流補題の原典との照合は残す。

A=I+X、r=max_ij|X_ij|<1。もし X≠0 なら r>0。R_m=A^m−I−mX とすると
R_(m+1)=R_m+R_m X+m X²。
行列積の成分ノルムは積の上界以下（超距離三角不等式）。|m|≤1 なので帰納法で |R_m|_max≤r²。m を ℓ と互いに素、|A^m−I|_max<r に選べば |m X|_max=r なのに max(|A^m−I|_max,|R_m|_max)<r、矛盾。従って M(s) が I に1未満の距離の元は核に入る。Krull 位相で開部分群を含むので核は有限指数。有限像の位数 d が ℓ で割れるなら位数ℓの元を選び、ℓ と互いに素な冪が核に入ることに矛盾。よって d は ℓ 進単元。

S=Σ_{x∈P/ker M}z(x) とおけば左乗法の置換により S=d z(s)+W(s)S。従って v=−d^−1 S∈O_c² で z(s)=W(s)v−v。符号を確認した。有限像は z のみの像ではなく affine 表現の像を取る。これにより野生慣性上で整数余境界を引ける。

第18回の tame 版の J=ineKer ℓ についても、[UnivNormUnramOfOrderOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/UnivNormUnramOfOrderOf.lean#L36-L233) は affine 表現を使う。N_ε={s:|M(s)−I|_max≤ε} は開正規部分群。ε≤|ℓ| のとき M(s)^ℓ−I=(Σ_{j<ℓ}M(s)^j)(M(s)−I) の第一因子は |ℓ| 以下（ℓI+Σ(M(s)^j−I)）。よって s^ℓ∈N_(|ℓ|ε)。商の指数が ℓ と互いに素なら s∈N_(|ℓ|ε)。反復で M(s)=I。prime-to-ℓ の有限商で同じ平均化ができる。この経路は J の全開正規部分群の指数に関する TameQuotient_holds の仮定に依存する。

#### 2. 慣性 cocycle / 整数余境界の有限生成性

[FgInertiaCocyclesModCoboundariesCoefRing.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/FgInertiaCocyclesModCoboundariesCoefRing.lean)。Z=coc W c I は整数値連続 cocycle、B=cob W c I は I 上で Qbar_l² のベクトルによる余境界となる関数の O_c 部分加群。M は Z の quotient map による像。Y⊂Z を P 上零の cocycle の加群とする。第1節の v を引けば任意 z∈Z に同じ類の y∈Y がある。cobound_mem_coc は δv(st)=W(st)v−v=δv(s)+W(s)δv(t) と連続性・整数性を確認する。

[InertiaCocycleEqZeroOfVanishWildTameGenerator.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/InertiaCocycleEqZeroOfVanishWildTameGenerator.lean)：tame generator γ と P が I を位相的に生成。z|_P=0, z(γ)=0 なら積・逆元の cocycle 恒等式で生成部分群上零、連続性で I 上零。従って ev_γ:Y→O_c² について ker ev_γ⊂ker(Y→M)。像 ev_γ(Y) は Noetherian 環 O_c 上の有限自由加群 O_c² の部分加群で有限生成。Y/ker ev_γ≅ev_γ(Y) から M への全射があるので M は有限生成。Y 全体の有限生成性や M の自由性は必要ない。

#### 3. Frobenius 作用の安定指数と norm tower 消滅

[NormCompatibleSystemFrobeniusEqZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/NormCompatibleSystemFrobeniusEqZero.lean) の normCompatible_eq_zero。R=O_c は Noetherian 局所環、ℓ は非単元、M は有限生成 R 加群。F は M を保つ線形作用、c_r(x)∈M は F c_r(x)=c_r(xu_r)（u_r=N mod ℓ^r、N=normV q≥2, ℓ∤N）と norm compatibility を満たす。

G=F^(ℓ−1) とし K_a=ker((G^(ℓ^a)−I)|_M)。a≤b なら K_a⊂K_b（冪の整除）。Noetherian 性で K_a は a₀ 以降一定。U_r の位数は r≥1 で (ℓ−1)ℓ^(r−1)、r=0 で1。従って c_r(x) は G^(ℓ^r) で固定、全 r,x で G^(ℓ^a₀) 固定。ここは M の torsion を許すので固有値の議論ではなく核の昇鎖条件を使う。

下層 r と x を固定、s=max(a₀,r)、E=(ℓ−1)ℓ^s。任意 K≥0 について上層 R' を N^(Eℓ^K)<ℓ^R' かつ R'≥r となるように選ぶ。u_R'^E は下層へ1として移り、下層 x の fiber を置換する。位数 o は ℓ 冪（E が ℓ−1 を含む）であり、(u_R'^E)^(ℓ^K)≠1（2≤N^(Eℓ^K)<ℓ^R'）だから ℓ^K|o。c_R'(g u_R'^E)=F^E c_R'(g)=c_R'(g)。fiber を o 個ずつの巡回軌道に分割して各和 o c_R'(g)∈ℓ^K M。有限和で c_r(x)∈ℓ^K M、K 任意。Krull intersection ∩_K ℓ^K M=0 により c_r(x)=0。M の有限生成性と R の局所性、ℓ 非単元が必要。Qbar_l 上の全空間で「任意の ℓ 冪で割れるから零」とする誤った論証を避けた。

[ShiftedCocycleLimitIntegral.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ShiftedCocycleLimitIntegral.lean#L136-L211) で M を第2節の像、F を φ の共役作用として代入する。I 上で円分指標1、φ 上で N なので
W(φ)Y_r(φ^−1 sφ,x)−Y_r(s,x u_r)=W(s)Y_r(φ,xu_r)−Y_r(φ,xu_r)。
右辺は整数係数余境界。よって上記 F の条件成立。norm compatibility は reduction fiber の和そのもの。全 r,x の類が0となり、Σ_x η_r(x)Y_r(s,x) も Qbar_l² のベクトルによる余境界（η_r∈O_c）。ここで個別層の非分岐性を実際に得る。

#### 4. 通常版の余境界極限の線形代数

[CoboundaryOfPadicAlgClUniformApprox.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CoboundaryOfPadicAlgClUniformApprox.lean) は第18回の tame 版の分離汎関数による証明とは別。有限個 T⊂I を選び、∩_(t∈T) ker(W(t)−I)=∩_(s∈I) ker(W(s)−I) とする。有限次元なので有限交叉のうち最小次元のものを取れば、さらに1元加えても次元は減らず等しい。e:v↦((W(t)−I)v)_(t∈T) に対して im e の線形右逆を全有限次元標的へ延長した L を取る。e L e=e より (W(s)−I)L e(v)=(W(s)−I)v (s∈I)。y の T 上の有限値を Y として v*=L Y。近似 f_r=δv_r、|y−f_r|≤ℓ^−r に対し u_r=L(Y−e v_r)。有限行列の係数絶対値の和から |u_r|_max≤C ℓ^−r。δv*=f_r+δu_r なので
|y(s)_i−δv*(s)_i|≤(1+3C)ℓ^−r。
r→∞ で厳密な余境界。v_r の有界性や Qbar_l の完備性を仮定しない。v* は有限個の値の線形結合として同じ体に属す。通常版 unr_of_limit_spec から第18回の untwist と middle_glue2 への橋が閉じる。

**判定。** 第18回で残した通常版の有限生成性、Frobenius 消滅、極限余境界を実装本体から再構成した。局所構造（野生慣性 fixed_of_pow_fixed、tame generator、TameQuotient_holds）の原典との照合は依然残る。Siegel 単元の分布・生成、局所特殊化の Euler 因子全接続、Pin7 も残る。PLAN のみ更新、講義status・manifest・規約は不変。同一担当者の再計算・別観点照合であって第三者査読ではない。

### 横断監査第20回（2026-12-19）：Siegel 単元の生成体・二方向の分布公式

第17回の生成体と第18–19回の Euler 系への入力を固定版40e56babで追う。第三者独立査読・外部Lean全再ビルドは承認済みの完了条件外。

#### 1. 平滑化 theta の整数周期と収束

[SmoothedSiegelUnitIndexAddIntVector.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SmoothedSiegelUnitIndexAddIntVector.lean)、[CthFacMultipliable.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CthFacMultipliable.lean)。q=e^(2πiτ)、t=e^(2πi(x₀τ+x₁))、τ∈上半平面、0<|q|<1、t≠0。T(q,t)=(1−t)∏_(n≥1)(1−q^n t)(1−q^n/t)。平滑化 c>1, gcd(c,6)=1、cx∉Z² に対し a=(c²−1)/12、b=(c−c²)/2=−binom(c,2) は整数。cth_c(q,t)=q^a(−t)^b T(q,t)^(c²)/T(q,t^c)。cx∉Z² より q^n t^c≠1 (全 n∈Z)：指数が1なら虚部から n+cx₀=0、実部から cx₁∈Z。よって分母の各因子は非零。Σ |q^n t^±c|<∞ なので分母の積も非零。平滑化の各比の因子は u=q^n と置いた有理関数 G(u)（分母は u=0 で1）で G(0)=1、G(u)−1=O(u)。Σ|G(q^n)−1|<∞ から積が収束する。

添字を1つずらすと T(q,qt)=−t^−1 T(q,t)、帰納で T(q,q^k t)=(−t^−1)^k q^(-binom(k,2))T(q,t)。従って t→qt で theta 比の乗数は (−t^−1)^(c²)/[(−t^(-c))^c q^(-binom(c,2))]=q^binom(c,2)（符号 c²−c は偶数）。(−t)^b の乗数 q^b と打ち消す。x₀ の整数移動は ±1 の反復、x₁ の整数移動は t 不変。cx の非整数条件も保たれる。これで添字を mod M で正規化できる。

#### 2. Γ(M) 固定体の生成

[SiegelInvarianceImpliesCongruence.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SiegelInvarianceImpliesCongruence.lean)、[PrincipalCongruenceFunctionMemAdjoinJSiegelUnits.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/PrincipalCongruenceFunctionMemAdjoinJSiegelUnits.lean)。M>0、c≡1 mod M かつ c>1, gcd(c,6)=1（例 c=1+6M）。非零行 x=(a,b) mod M は cx≠0 mod M。Γ(M) の右作用は x/M を整数ベクトルだけ移すため g_c(x/M) は固定される。

0≤a<M とし c=1+kM、k>0。q_M=e^(2πiτ/M) における最小指数 E=expo(c,M,a) を原版の leading coefficient 非零・support 下界の補題で特定する。E の計算は q^A (A=(c²−1)/12) の M A、(−t)^B (B=(c−c²)/2) の aB、分母の負指数を持つ因子からの補正 Σ_(j=1)^(ka)(ca−jM) の和（末尾が0の場合を含む）。floor(ca/M)=ka なので
2E=2MA+a(c−c²)+2ka·ca−Mka(ka+1)
   =2MA+k(2+kM)(a²−Ma)。
従って同じ Siegel 単元なら E(a)=E(a')、k(2+kM)≠0 より (a−a')(a+a'−M)=0。これは第一座標 a'≡±a mod M を導くが、単独では第二座標や二つの符号の一致を保証しない。

全非零行で g_c(xγ/M)=g_c(x/M) を仮定。M=1 は自明。M≥2 で x=(0,1) を取り γ₁₀≡0、x=(1,0) で γ₀₀≡±1。後者の関数等式に S=[[0,−1],[1,0]] の slash を適用すると第一座標 γ₀₁ と0を比較できるので γ₀₁≡0。det γ=1 より γ₁₁≡γ₀₀（±1 は mod M の単元、M が合成数でも成立）。ゆえに γ≡±I mod M。

FM を Γ(M) 固定体、ρ(γ)f=f|γ⁻¹ とすると左作用の準同型。Γ(M) は正規なので作用が FM を保存し、像 G は有限（mod M を通る）。G の固定体は全 SL₂(Z) 固定体で、原版の modularTower_mem_adjoin_j_of_slTwoInt_invariant により Ω(j) に含まれる。L=Ω(j,全非零行の Siegel 単元)⊂FM はこの固定体を含む。L を固定する G の元は上の合同判定で ±Γ(M) の像。−I は τ の変換を変えず関数に自明なので FM 上恒等。Artin 固定体定理で FM/FM^G は有限 Galois、G が全自己同型群、Gal(FM/L)=1 より FM=L。作用の忠実性を SL₂(Z) 自体に要求しない。この生成体の証明を第17回の関数体降下に使う。q 展開と変換公式の供給元（SiegelUnitQExpansionCoefficientsStatement、SmoothedSiegelUnitQExpansionCoeffsIntegral、ModularTowerMemAdjoinJOfSlTwoIntInvariantStatement）の全証明・原典対応は別に残す。

#### 3. 根 of unity 方向と q 方向の分布公式

[SmoothedThetaQProductDistributionRelation.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SmoothedThetaQProductDistributionRelation.lean)、[ProdSmoothedThetaQProductDistribution.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ProdSmoothedThetaQProductDistribution.lean)。m>0、gcd(c,m)=1、ζ は原始 m 乗根。∏_(j=0)^(m−1)(z−tζ^j)=z^m−t^m。z=0,1 から ∏(−tζ^j)=−t^m、∏(1−tζ^j)=1−t^m。ζ^c も原始根なので c 乗の分母にも同じ式を適用できる。各 n の平滑化因子の積は q^m,t^m の因子に一致。有限積と収束する無限積の交換、q^a の m 乗、(−t)^b の積から
∏_j cth_c(q,tζ^j)=cth_c(q^m,t^m)。

第二の公式 ∏_j cth_c(q^m,t q^j)=cth_c(q,t) は単なる第一公式の置換ではない。E(q,u)=∏_(n≥0)(1−q^n u) とすると T(q,u)=E(q,u)E(q,q/u)。有限積で n↦mn+j が 0,…,mN−1 を全単射し、極限で ∏_j E(q^m,q^j u)=E(q,u)。逆数側は j↦m−1−j の置換で ∏_j T(q^m,q^j u)=T(q,u)。分母では cj=mk_j+r_j (0≤r_j<m) と分ける。r_j は全剰余の置換。T(Q,u)=(−u)^k Q^binom(k,2)T(Q,Q^k u) を Q=q^m,u=q^r_j t^c,k=k_j に適用。c は奇数なので (−t^c)^k_j=(−t)^(c k_j)。分母のシフト補正は (−t)^(cΣk_j) q^(Σ(r_j k_j+m binom(k_j,2)))。Σr_j=Σj=m(m−1)/2、Σr_j²=Σj²=m(m−1)(2m−1)/6 から
mΣk_j=(c−1)Σj、
2m Σ(r_j k_j+m binom(k_j,2))=(c²−1)Σj²−m(c−1)Σj。
従って mb+cΣk_j=b、m²a+bΣj+Σ(r_j k_j+m binom(k_j,2))=a（12a=c²−1, 2b=c−c² を代入して検算）。符号・q の指数が完全に相殺し第二公式を得る。分母の非零性は q^n t^c≠1 (n∈Z) から q^(mn+cj)t^c≠1 として全シフトで維持する。

[SgDistribution.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SgDistribution.lean)、[IsAdmissibleSmoothingFactorDividedIndices.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/IsAdmissibleSmoothingFactorDividedIndices.lean)。t_a=e^((2πi/m)((x₀+a)τ+x₁)) とすると t_a^m=t q^a。b 方向の根 of unity 積を先に取り cth_c(q^m,t q^a)、a 方向の第二公式で cth_c(q,t)。従って ∏_(a,b=0)^(m−1)g_c((x+(a,b))/m;τ)=g_c(x;τ)。各分割添字が許容される理由：c(x_i+a_i)/m が二成分で整数なら cx_i=m z_i−ca_i も整数となり矛盾。解析写像 an の単射性で関数体上の等式へ移す。

#### 4. 有限レベルの行と symbol の分布への接続

[SgDist.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/SgDist.lean)、[SgIsog.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/SgIsog.lean)。dn:Row(kM)→Row(M) の x の fiber は各座標 u_i=x_i.val+M j_i (0≤j_i<k) で一意。逆写像 j_i=u_i.val div M、u_i/(kM)=(x_i.val/M+j_i)/k。非零 x なら上の行も非零。第3節の二方向積を fiber の積に変換する。isogeny の方は u₀=k x₀.val、u₁=x₁.val+Mj、第一座標 x₀.val/M を維持し第二座標のみ分割する。t=e^(2πi(x₀τ+x₁/k)) に根 of unity 方向の公式を適用し q^k,t^k を τ'=kτ の値へ同定。slash diag(k,1) の方向を照合した。

[RtRt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/RtRt.lean)、[Square.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/Square.lean)。pDist は下層の Ok x y から全 fiber の Ok を供給し、上層の symbol points の和を SumB で選ぶ。その IsPt の二つの引数は上層単元の積で、第3節により下層の二単元に一致する。Galois 作用には gr(s⁻¹)、行列作用には rt(γ⁻¹) が fiber 間の逆向き全単射を与えるので SumMv で移動後の積を比較する。和として選んだ点と下層で別途選んだ点の一致を仮定せず、Square.cmp の a∈Un(m) を用いた差・coboundary によって Eqv を得る。SymEx.lean の実際の供給は symEx_of secEx pSymb pCoc pRed pLev pDist pIsog pTop。今回は単元分布から pDist の接続を確認した段階であり、symbol point/section の存在・残りの構成や tame Euler 因子全体を同時に閉じたとはしない。

**訂正と判定。** 第19回の cob は係数環上の部分加群だが余境界を与えるベクトルは Qbar_l² に属すればよく、O_c² である必要はない（[MemCoc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/MemCoc.lean)）。野生慣性平均化の補正だけは整数で、有限生成性の証明はその区別を必要とする。該当記述を修正した。Siegel 単元の周期・生成体・二方向分布と有限 fiber の接続の主要計算を再構成した。symbol point/section、Euler 因子全接続、Pin7、上流の変換/q展開および局所・関数体定理の原典対応は残る。PLAN のみ更新、章・manifest・規約は不変。同一担当者による再計算・別観点照合。

### 横断監査第21回（2026-12-19）：symbol point・移動・section・有限レベル cocycle

第20回の Siegel 単元から、固定原版40e56babの point/section の構成へ進む。以下の等式は原版内部の自然言語再計算であり、外部の Kato 定理をそのまま適用したとの判定ではない。

#### 1. 点の存在と安定化群

[IsSymb.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/IsSymb.lean)、[PtEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/PtEx.lean)、[LocallyConstantFinite/FinalTheorems.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/LocallyConstantFinite/FinalTheorems.lean)。K=X.K、L=Kb X、D=Gal(L/K)、m>0、ζ=zt X m。u,v は Y 上の全付値で値1を持つ非零元（IsU）。a^m=u, b^m=v を L で選ぶ（以下埋め込み io を省略）。D 上の Kummer 指数 A(g)=lg(g a,a), B(g)=lg(g b,b) は Z/m 値。P=(a,b,η) の条件は η(h)−η(gh)+η(g)=A(g)B(h)、有限個の代数元で決まる局所定数性、Y 上の慣性に対する消滅である。

etaEx は D 上だけでなく、Ω と j と u,v を固定する群 U で上の余境界式を与える。実供給は etaEx_of (GlobalTheory.K4.thmA_on_open_geo GlobalTheory.KummerCob.thmA) alg integ lcFin。Ω(j) を RatFunc Ω と同定し、Ω(j)(u,v) は有限次拡大なのでその固定群は開。a,b および逆元の Ω[j] 上の整性を integ に渡す。U の元は Ω[j]、従って Ω(j) を固定し、かつ u,v を固定するので開固定群に属する。二つの Kummer 指数の定義は ζ の原始性と指数の一意性から一致する。局所定数性の有限集合は lcFin、慣性消滅は OverY が Ω と j の多項式を付値環に含めることから移送される。ここで開幾何群上の cup product 余境界定理本体の再証明を済ませたとはしない。

γ∈SL₂(Z) が u,v を固定するとき、その slash 自己同型の L への延長 σ は Ω と j も固定し U に属する。h∈D に対して k=σ⁻¹hσ∈D。σ,k,h は U に属し、ζ を固定し a^m,b^m を固定するから A,B は U 上で加法的（[LocallyConstantFinite/KaU.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/LocallyConstantFinite/KaU.lean)）。特に B(k)=B(h)。σk=hσ なので余境界式を (σ,k),(h,σ) に適用して差を取ると
η(k)−η(h)+A(h)B(σ)−A(σ)B(h)=0。
これは dif(P.mv σ 1,P)(h)=0 そのもの。従って Kummer witness θ=1 で Mv(γ,P,P,1) を得る。実装では三つの余境界等式と二つの加法式を線形結合するが、上の二式で同じ恒等式が再現される。点の厳密な固定 P.mv=P は主張しない。

#### 2. 差の Kummer 類、移動の存在と合成

[DifB.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/DifB.lean)、[MvEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/MvEx.lean)、[KumLagr.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/KumLagr.lean)、[KumUn.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/KumUn.lean)。同じ u,v の点 P,Q について r=lg(P.a,Q.a), t=lg(P.b,Q.b) と置くと
d(P,Q)(h)=η_P(h)−η_Q(h)+A(h)t−rB(h)。
根の選択を変えても D 上の A,B は同じ（D が ζ を固定）。二点の余境界式の差が零なので η_P−η_Q は加法的。A,B の加法性と有限決定性、慣性での消滅により d も連続な非分岐指標になる。三点 P,Q,R について根比の指数が加法的だから d(P,R)=d(P,Q)+d(Q,R)。d(P,P)=0。σ∈D の内共役による移動差は第1節と同じ計算で零。一般の admitted (τ,s) と lift σ では χ=cyc(m,s)、各 Kummer 指数と根比の指数は χ 倍、η は χ² 倍なので
d(P.mv σ χ,Q.mv σ χ)(h)=χ²d(P,Q)(σ⁻¹hσ)。

連続加法指標 φ から ζ^φ を有限 Galois 商へ降ろし、Hilbert 90 で θ≠0, hθ=ζ^φ(h)θ を得る。θ^m は D に固定され f∈K×。同じ φ を表す θ,θ' の比は D 固定だから θ'/θ∈K×、よって f'=f k^m。逆に θk を選べば同じ指標を与える。従って Cgr(m,f',f) は f'=f k^m の存在であり、代表元そのものの一致ではない。非分岐性から f∈X.Un m を得る kumUn は有限集合での固定から ultrafilter を使って全 K を固定する自己同型を作り、UnRoot.core に帰着する。UnRoot.core の付値・関数体証明は未再構成。

τ を L に lift して A'=P.mv σ χ を作れば、移動先の任意の Q に対し d(A',Q) の Kummer 類が f を供給する。Q=A' なら f=1、恒等移動でも f=1。別の lift σ₁ と σ₀ の比 σ₀⁻¹σ₁∈D、移動差の内共役消滅と三点の加法性から両 lift の指標は一致する。よって Mv の witness f は m 乗を法として一意。

[MvComp.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/MvComp.lean)：P→Q の witness θ^m=f、Q→R の witness (θ')^m=f'。第二移動 (τ',s',σ') の χ'=cyc(m,s')、k=χ'.val とすると合成 lift σ'σ と根 Θ=(σ'θ)^k θ' を取る。Θ^m=τ'(f)^k f'。h∈D に対し ka(Θ,h)=k ka(σ'θ,h)+ka(θ',h)=χ'^2 ka(θ,σ'⁻¹hσ')+ka(θ',h)。ここで第一の χ' は冪、第二の χ' は Galois 移動の効果。三点差の加法性と移動差の χ'^2 則により合成先の dif に一致する。Pt.mv の合成でも (σ'σ)⁻¹h(σ'σ)=σ⁻¹(σ'⁻¹hσ')σ と χ(s's)=χ'χ なので一致する。従って合成 witness は τ'(f)^k f'。係数を単に χ' 倍とするのは誤り。

#### 3. section の選択と消去

[MvCancel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/MvCancel.lean) に secEx がある（SecEx.lean という別ファイルではない）。slash は右作用で (pγ)δ=p(γδ)。単元対 p=(u,v) の軌道ごとに代表 r(p) と r(p)g(p)=p を選ぶ。逆 slash も単元性を保つので r(p) に第1節の安定化群付き点 P₀ を選べる。第2節の存在により P₀→t(p) の g(p) 移動 witness を1にできる。p'=pγ について r(p')=r(p)、h=g(p)γg(p')⁻¹ は代表を固定。P₀ から h を経て g(p') による移動は witness 1 であり、hg(p')=g(p)γ。別経路 P₀→t(p)→t(p') の第二 witness を f とすると合成 witness は f。合成の一意性から f=k^m。従って第二移動にも witness 1 を選べる。これが IsSec の条件。section は軌道代表と選択に依存し、各点が厳密に等変であるという主張ではない。

#### 4. symbol の選択と cocycle の三条件

[PSymb.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/PSymb.lean)、[WkTopEq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/WkTopEq.lean)、[PCoc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/PCoc.lean)。M>0, c,d>1、c,d は6およびMと互いに素。Ok(x,y) は 2x,2y≠0 を要求する。u_x=sg(c,M,x), v_y=sg(d,M,y) は単元。s による係数 Galois 作用は gr(s) に対応する。そこで t(u_(gr(s⁻¹)x),v_(gr(s⁻¹)y))→t(u_x,v_y) の移動 witness w(s,x,y)∈X.Un m を選ぶ。Ok 外では1を置くだけで条件は課さない。

[ExponentialInjectivity/Imports.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/ExponentialInjectivity/Imports.lean)：x₁=gr(s⁻¹)x、x₂=gr(s'⁻¹)x₁（y も同じ）。(ss')⁻¹=s'⁻¹s⁻¹ なので始点は x₂。先に s'、次に s を作用させると第2節より合成 witness は gal(s)(w(s',x₁,y₁))^cyc(m,s).val · w(s,x,y)。一意性を w(ss',x,y) に適用して Cgr を得る。tw の逆添字と冪はこの計算に由来し、代表元の厳密な積等式ではない。

[MvNear.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/MvNear.lean)：点 P の局所定数性を決める有限集合 B に対し a,b,ζ と全 b∈B の最小多項式の根を含む有限拡大を選ぶ。標数0ゆえ原始元 β を取れ、各対象元は β の多項式で書ける。β の最小多項式とそれらの表示の全係数を固定する τ について、任意の lift を K 上の自己同型で補正して β、従って有限集合を固定する lift σ を得る。ζ を固定するから χ=1 in Z/m。h∈D の h(b) も固定されるため σ⁻¹hσ と h は B 上で一致し η が一致。根も固定するので dif=0、Mv witness 1。有限集合の固定を全 K の固定と取り違えない。

[ExponentialInjectivity/ImportsAlt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/ExponentialInjectivity/ImportsAlt.lean)：s の後の slash γ と、ある slash γ' の後の s は reciprocity (Recip) により、始点の二単元と MvNear の有限集合 S 上で一致する。二つの合成を A,B とすれば B⁻¹A はその集合を固定し、係数作用も恒等。MvNear でその移動 witness は1。従って二経路の witness slash(γ) w(s,x,y) と w(s,rt(x,γ),rt(y,γ)) は同じ合成に対し Cgr。m=1 の場合は Cgr が全ての非零元対で成立し、ZMod.val_one=1 を仮定しない。

[ExponentialInjectivity/GalNear.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/ExponentialInjectivity/GalNear.lean)、[ExponentialInjectivity/ImportsBis.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/ExponentialInjectivity/ImportsBis.lean)：f∈K は Ω(j) 上代数的。最小でなくとも非零多項式 q の根として f を取り、係数を固定する Ω の有限集合を選ぶ（j は整数 q 展開で固定、Ω(j) の演算で有限集合を合併）。q の他の根 b≠f ごとに Hahn 展開の相違する添字を一つ選び、そこでの f の係数も固定させる。exp の単射性から、q の根の中で f だけがその係数を全て持つ。従って s がこの有限集合を固定すれば gal(s)f=f。各 Ok 対についてこの操作を二単元と MvNear の S に適用し、有限集合 Row(M)² 全体で合併する。s,s' が合併上で一致すれば r=s'⁻¹s が固定する。始点の単元も点の移動類も r で固定され、s=s'r の合成 witness は w(s',x,y)。一意性により Cgr(m,w(s,x,y),w(s',x,y))。ここで有限レベルでの局所定数性が実際に得られる。

**判定。** PtEx の安定化式、MvEx/MvComp の差と Kummer witness、secEx の軌道・消去、pSymb/pCoc の等変・cocycle・局所定数の三条件を原版の定義に沿い再計算した。上流の KummerCupProductCoboundaryTheorem、UnRoot.core、Recip、Siegel 単元の全変換・関数体入力、および PtTop・PRed/PLev/PIsog の全接続は別に残る。これらを仮定した内部構成の閉包と、Kato 経路全体の閉包は区別する。PLAN のみ変更、全56講の manifest と講義本文は不変。同一担当者の再計算・別観点照合。第三者独立査読と外部 Lean 全再ビルドは承認済みの完了条件外。

### 横断監査第22回（2026-12-19）：symbol の還元・レベル・isogeny・top 比較

第21回の MvComp/MvEx を用いて同じ symbol 系に各比較法則を供給する段階を再計算した。以下 m,k,M>0、Cgr は K× の m 乗を法とする合同。原版固定コミットは40e56bab。

#### 1. 有限集合上の reciprocity

[Recip.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/Recip.lean)。有限集合 S の各 f に X.level が L_f>0 を与える。M=∏ L_f とすると Γ(M)⊂Γ(L_f) なので S を固定する。ζ_M の Galois 指数を d、逆作用の指数を e とすると de≡1 mod M。γ の成分を a,b,c,h と書き、γ' の剰余行列を [[a,eb],[dc,h]] とすれば行列式 ah−edbc=1 mod M。SL₂(Z)→SL₂(Z/M) の全射によりこれを lift し、X.recip の条件に代入する。これで slashγ∘gal(s) と gal(s)∘slashγ' が S 上で一致する。M=1 では剰余環が自明。任意の f 全体に一つの γ' が通用するという主張ではない。SL₂ の剰余全射の独立再証明と X.recip/X.level の関数体側の供給は別責務。

#### 2. 比較四角形、係数還元とレベル

[Square.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/Square.lean)：同じ単元対を表す点 R,Q とその移動先 R',Q' を取る。恒等移動 R→Q の witness a、R'→Q' の witness a'、(τ,s) に沿う R→R' の witness F、Q→Q' の witness F' を選ぶ。R→R'→Q' の witness は F^val(1) a'、R→Q→Q' は τ(a)^χ.val F'。MvComp と MvEx の一意性で両者は Cgr。m>1 では val(1)=1、従って F≡F' τ(a)^χ.val/a'。m=1 ではどの非零元も1と合同なので同じ結論が成立する。slash では χ=1, F=F'=1 だから a の等変性を得る。a が非分岐単元類に属することは MvEx の存在部から供給する。合同を代表元の等号に強めない。

[CastVal.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/CastVal.lean)、[PRed.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/PRed.lean)：ζ_(km)^k=ζ_m は指数関数表示と埋め込みの単射性から従う。R:Z/(km)→Z/m として、上層の点 (α,β,η) を (α^k,β^k,R∘η) に移す。α^(km)=u より (α^k)^m=u。hα=ζ_(km)^A α を k 乗すれば h(α^k)=ζ_m^R(A) α^k。根比の指数も同様。円分指数は R(χ_(km))=χ_m、R は積・差を保つため cup の余境界式と dif の式が還元され、局所定数性・慣性消滅も保存される。上層移動 witness θ^(km)=f は θ^k によって下層の同じ f を表す。還元した点と独立に選んだ下層点を Square.cmp で比較するので section の選択自体の一致は不要。

[PLev.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/PLev.lean)：up(k,M,x) の成分は k x_i.val を mod kM に取ったもの。0≤k x_i.val<kM なので有理座標は (k x_i.val)/(kM)=x_i.val/M。従って同じ Siegel 単元、同じ m の section の入力になる。gr と up の可換性から Galois 移動の始点・終点も同じで、上層 witness と下層 witness の Cgr は MvEx の一意性で得る。この比較に限り a=1 でよい。係数還元と幾何レベル変更は異なる操作である。

#### 3. isogeny fiber と相対的等変性

[CastEqZeroOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/CastEqZeroOf.lean) が pIsog の実装。D=diag(k,1)。fiber は x'=(kz,b)∈Row(kM)、z mod M=x₀、b mod M=x₁ と表される。第一成分は z の lift に依存せず、第二成分は k 通り。2x'=0 なら kM|2kz と M|2b から M|2z, M|2b、すなわち 2x=0。下層 Ok を上層全点に移す際に非零だけで済ませない。

Dγ=γ'D より γ'₀₀=γ₀₀, γ'₀₁=kγ₀₁, γ₁₀=kγ'₁₀, γ'₁₁=γ₁₁。x'γ の第一成分は k(zγ'₀₀+bγ'₁₀)、第二成分は zγ'₀₁+bγ'₁₁ となる。従って x'γ は xγ' の fiber に入る。逆行列で Dγ⁻¹=γ'⁻¹D なので fiber 間全単射。gr の fiber 全単射も s⁻¹ で逆を得る。第20回の SgIsog は fiber 上の単元積を slashD の単元に同定する。SumB で和の点 R、MvEx で section の slashD 移動 witness 1 を持つ点 Q を選ぶ。SumMv は R の移動 witness を fiber 積にし、Q の移動 witness は可換図式と witness 1 の消去で slashD(w) になる。行列側では Dγ=γ'D を使用する。同じ平方の比較により CobBy と EqvH を得るが、通常の同一行列による Eqv と取り違えない。

#### 4. top field への移送と top law

[UniformizerIntegrality/IsoEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/UniformizerIntegrality/IsoEx.lean)、[UniformizerIntegrality/ChB.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/UniformizerIntegrality/ChB.lean)、[UniformizerIntegrality/ValComapLtOne.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/UniformizerIntegrality/ValComapLtOne.lean)、[UniformizerIntegrality/TopPtOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/UniformizerIntegrality/TopPtOf.lean)、[UniformizerIntegrality/EdgeGeo.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/UniformizerIntegrality/EdgeGeo.lean)、[UniformizerIntegrality/TopPtAlt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/UniformizerIntegrality/TopPtAlt.lean)、[UniformizerIntegrality/TopPt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/UniformizerIntegrality/TopPt.lean)、[PtTop.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/PtTop.lean)。topL はレベル固定体、topF はさらに円分固定条件を満たす部分体。K は Ω(j) 上代数的で Ω(j)⊂topL なので K は topL 上代数的。topBar と Kb の topL 上の代数閉包同型 e を選ぶ。topF を固定する lift σ の共役 cj(σ)=e⁻¹σe は topGal に入り、topL まで固定すれば幾何群に入る。ChB は原始根と根の比を e に通して指数の一意性で一致させる。局所定数性の有限集合は e による像へ移し、付値環の引戻しでは値が1未満である条件を元が0または逆元が付値環に属さないことに読み替える。

幾何群上の cup 余境界式から edgeGeo は (g,h) と (ghg⁻¹,g) の式を差し引いて幾何 edge の消滅を得る。具体的には A,B を加法指標とすると η(ghg⁻¹)−η(h)+A(g)B(h)−A(h)B(g)=0。正規化する σ の共役後の余境界式と元の式の差から edge の h に関する加法性も得られる。ptGam では Γ(M) の lift が topL を固定するのでこの消滅を使い、witness 1 を得る。ptGal では fixMu の元の lift と選択済み topLift の差を幾何群に入れ、幾何 edge の消滅と edge の合成関係により wGen の Kummer witness へ移す。topEta および TopW の存在定理の全内部証明まではここでは再計算しない。

[ExponentialInjectivity/DgPtCgr.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/ExponentialInjectivity/DgPtCgr.lean)、[PowValOne.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/PowValOne.lean)：m=ℓ^n、kM|M'、m|M'。fixMu(M') は μ_M と μ_m を固定するので行の gr は恒等かつ χ_m=1。Γ(M')⊂Γ(kM) であり DγD⁻¹ の成分は整数、γ'∈Γ(M) となる（下左成分は γ₁₀/k、上右は kγ₀₁）。従って slashD(sg) は topF(M') に属する。DgPtCgr の Q と ptTop の P はこの同じ単元対を表す。MvEx で恒等移動 Q→P の a∈Un(m) を選ぶ。両点を固定する (τ,s) で χ=1 のとき、二経路の比較は F a=τ(a)F' h^m。m=1 でも f^val(1)=f·(f⁻¹)^m、m>1 なら補正1、として val(1) の違いを吸収する。

Γ(M') については F=F'=1 なので τ(a)=a(h⁻¹)^m。s∈fixMu(M') については F=slashD(w(s,x,y)), F'=wGen であり、a≠0 から
F=wGen · (gal(s)(a)/a) · h^m
となる。これが top law の補正項の向きである。補正 a は先に点対から選ばれており、各 s ごとに選び直すものではない。各 s の h は存在量化でよい。

#### 5. 同一 symbol 系への組立てと残責務

[SymEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/SymEx.lean)、[SymExOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/SymExOf.lean)：各 n に m=ℓ^n の section t_n を選び、各許容 M について pSymb の w_nM を選ぶ。pCoc、pRed、pLev、pDist、pIsog、pTop はその選択に対して適用する。n+1 の係数還元は ℓ·ℓ^n、下層の Lv 条件は整除と互いに素の条件から従う。法則ごとに別の w を選ぶわけではない。第20・21回と合わせ、この内部構成の各比較インターフェースを再計算した。

**判定。** Symbol の構成と比較の内部接続を進めた。なお Recip の関数体側供給、TopEta/TopW の存在、SumB/SumMv の全内部計算、非分岐 Kummer 類、局所体・関数体定理と原典照合は残責務。Euler 因子への最終接続と Pin7 は未完であり、Kato 経路全体を閉じたとはしない。PLAN のみ更新、講義・manifest・規約は不変。同一担当者による再計算と別観点照合。

### 横断監査第23回（2026-12-19）：symbol の有限和から tame Hecke Euler 因子への接続

第16回で確定した三項の係数を、固定版40e56babの有限行・点の和・Hecke 比較の側から再構成する。局所特殊化後の Euler 因子そのものは区別して残す。

#### 1. symbol point の有限和と移動の積

[PtOfDif.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/PtOfDif.lean)、[KumCongr.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/SymmetricPowerSymbols/KumCongr.lean)。空でない有限集合 A,B と単元 u_i,v_j の各対の点 P_ij を取る。i₀∈A,j₀∈B を固定して α_i=P_i,j₀.a, β_j=P_i₀,j.b と選べば、全 i,j について α_i^m=u_i, β_j^m=v_j。A_i(h)=ka(α_i,h), B_j(h)=ka(β_j,h)、r_ij=lg(P_ij.a,α_i), t_ij=lg(P_ij.b,β_j) と置く。η'_ij=η_ij+A_i t_ij−r_ij B_j とすれば dif(P_ij,(α_i,β_j,η'_ij))=0。根比の補正は加法指標だから余境界は変えず、有限集合による局所定数性と慣性消滅も保つ。ここで全 i,j で同じ根を初めから選んだと仮定しない。

P_sum=(∏_i α_i,∏_j β_j,Σ_iΣ_j η'_ij)。根の m 乗は各単元の積、Kummer 指標は根の積から Σ_i A_i と Σ_j B_j。cup product は (Σ_i A_i(g))(Σ_j B_j(h))=Σ_iΣ_j A_i(g)B_j(h) なので余境界式は各対の式の和。局所定数性を決める集合は有限和のため有限個の和集合でよく、慣性でも和は零。これが SumB の構成である。

SumMv では移動先の添字から元の添字への全単射 e,e' と一つの共通 lift σ を取る。各対で当初選んだ lift は異なっても MvEx の lift 独立性と dif=0 の根調整により同じ σ に換えられる。各移動 witness θ_ij を掛けて Θ=∏_i∏_j θ_ij とすれば Θ^m=∏_i∏_j f_ij。移動先の根比の指数は各 i または j の指数の和、η の差は χ²Σ_iΣ_j η'_ij(σ⁻¹hσ)−Σ_iΣ_j η''_ij(h)。全単射で和を置換し、二つの混合項に積和公式を適用すると dif(P_sum.mv σ χ,Q_sum)(h)=Σ_iΣ_j dif(P'_ij.mv σ χ,Q'_ij)(h)=ka(Θ,h)。従って witness の積が実際に有限和点の移動になる。Σ と ∏ の添字が二重である理由は二つの単元積の cup 積の展開である。

#### 2. tame 行の全 fiber と独立・従属の分解

[ExistsRowsHeckeCompatibleLevelPrimePow.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeckeLevelRows/ExistsRowsHeckeCompatibleLevelPrimePow.lean)：L≥1、M₀=Nℓ^L、p∤ℓN。b=bar(l,L,N,p) は bp≡1 mod M₀。元の整数行 aU,aV に対し xb=rz(M₀,b aU)、yb=rz(M₀,b aV) とすれば p xb=rz(M₀,aU)、p yb=rz(M₀,aV)。差の各成分は (bp−1)a_i の倍数。上層の整数行 aUT,aVT は pb aU+M₀(1,0)、pb aV+M₀(0,1) の形。従って up(p,M₀,xb)+tp(p,M₀,(1,0)) と対応し、分母 pM₀ の有理行の差は整数。下層 Ok は ok_UV、上層 Ok は ok_UVT を供給として用いる。p が単元だから p xb,p yb の Ok から xb,yb も Ok。ℓ≠2 と L≥1 は ok_UV/ok_UVT の仮定であり落とさない。

[ProdPairs.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/ProdPairs.lean)：dn の px の fiber を up(p,M₀,x)+M₀t、t∈F_p² で表す。M₀ t の各成分が0 mod pM₀ なら t=0、逆に dn の核では整数代表が M₀ の倍数だから全射。行対の積 F(t,t') を det≠0 と det=0 に分ける。N≠0 mod p なので一次元部分空間の代表は (0,1) および (1,Nj), j∈F_p で p+1 本。従属かつ (t,t')≠(0,0) なら一方が非零で、その張る直線が一意、同じ直線内の二つの係数も一意。一方 (0,0) は各直線に一度現れるため p+1 回数えられる。全行対の積では一度だけ数える。この差から
    pushB(a)(x,y) · pushL(a)(x,y)
      = pushD(a)(px,py) · a(up x,up y)^p
を得る。点ごとの単元積の厳密等式である。個数の検算は独立対 (p²−1)(p²−p)、従属非零対 (p+1)(p²−1)、零対1、合計 p⁴。p^2 の因子は後の外側 p 倍とこの重複 p から生じる。

#### 3. Xi の tame fiber と直線積

[XiTame.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiTame.lean)：M=NM₀、M'=pM、p∤M。GL₂(Z/M')→GL₂(Z/M) の各 fiber は CRT により GL₂(F_p) と全単射。下左成分が N の倍数の行列 H に対する cD の mod p は diag(N,1) H diag(N,1)⁻¹（上右 N 倍、下左 N⁻¹ 倍）。初期行 t,t' は独立なので、この二行を並べた行列 T は可逆。従って fiber 上で T cD(H) mod p は全 GL₂(F_p) を一度ずつ走る。Cnd は N,ℓ への還元で決まり、det の条件も M への還元で保存。up(z)+tp(t) を cD(H) に右から掛けると、up(z·cD(H mod M)) と tp(t·cD(H mod p)) の和になる。これは整数代表の差に p または M₀ を掛けて pM₀ の倍数にする計算。det⁻¹ および一次形式の整数代表の変更は ℓ^n|M により精度 n で消える。Kummer cls が積を和へ移すので、上層 Xi の fiber 和を下層 Xi(pushB) に置き換えられる。独立行の条件なしにこの全単射は使えない。

[LineCoh.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/LineCoh.lean)：γ_none=I、γ_j=[[0,−1],[1,Nj]] の下行が各直線の代表。D=diag(p,1)、zr_γ(x)=rt(x,γ⁻¹)diag(1,p)。γ の下行を使えば、縦方向 isogeny fiber の行 up(rt(x,γ⁻¹))+tp(0,i) に γ を掛けたものは up(x)+tp(i lin_γ)。従って Eqv と pIsog の比較から各直線の積を slashγ(slashD(w(zr_γ x,zr_γ y))) と補正 a の twisted coboundary で表せる。

Hecke 行列 hP は δ D γ（δ∈SL₂(Z)）と分解される。有限 j では δ=[[0,1],[-1,0]]、hP=[[1,Nj],[0,p]]。none では sgD の成分を a,b,c,d とし N|c、δ=[[a,Nb],[c/N,d]]、det δ=ad−bc=1。adj(hP)=γ⁻¹ diag(1,p) δ⁻¹ なので x adj(hP)=rt(zr_γ(x),δ⁻¹)。δ の等変性によって上の直線積の主項は heF の各因子になる。

補正 A_γ(x,y)=slashγ(a(zr_γ x,zr_γ y)) を全直線で掛ける。γ'γ⁻¹∈Γ₀(p) なら EqvH によって A_γ'≡A_γ。Γ₀(p) の左剰余類は下行の張る直線で分類されるので右作用は代表の置換を誘導する。従って積の補正は Eqv。Galois との交換は各有限レベルに合わせた reciprocity を用い、cyc(p,s) が単元であるため直線の置換を保存し、twisted 冪 χ を全積に分配する。この結果 pushL と heF の Coh は同じ補正の積で与えられる。各 s ごとに補正元を取り直さない。関数体側の reciprocity はなお上流供給。

#### 4. Hecke 項と diamond 項の係数

[XiHecke.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiHecke.lean)：各 h の det=p なので p∤M から H→Hh は GL₂(Z/M) の全単射。D_N=diag(N,1) に対し D_N h=h' D_N なら cD(Hh)=cD(H)h'、h' adj(h')=p I より x cD(Hh)adj(h')=p x cD(H)。det(Hh)=p det(H) なので det(H)⁻¹=p det(Hh)⁻¹。一次形式は (H(hu))₀=((Hh)u)₀、重み w の冪をとっても精度 n の合同を保つ。これが Hecke 和 = p Xi(heF) の外側 p。Cnd の不変性は h₁₀≡0 mod N,ℓ、h₀₀≡1 mod N、h₀₀≠0 mod ℓ を使う。最後の非零は det h=p が mod ℓ で非零であることから従う。slash の移送と Kummer cls の加法性を併用するので、単なる行列の個数計算ではない。

[HeckeMatrixMemGammaZeroInfAndExistsUnitInv.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeckeLevelRows/HeckeMatrixMemGammaZeroInfAndExistsUnitInv.lean)：δ=sgD の a,d は ad≡1 mod N、d≡p mod N。uℓ^L+vN²=1 を用いて ν の整数代表を 1+(a−1)uℓ^L=a+(1−a)vN² と選ぶ。ν≡a mod N²、ν≡1 mod ℓ^L で各素因子と互いに素、従って mod ℓ^L N² の単元。νp≡1 mod N、ν≡1 mod ℓ^n、πν=1（π は mod ℓ^r、L=r+n）。

[XiScal.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiScal.lean) と [KatoNormRelationTamePrime.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoNormRelationTamePrime.lean) の xi_hecke_third_relation：q は p の単元類、μ=νq。μ≡1 mod N、μ≡p mod ℓ^n。行列を μ 倍すると det が μ² 倍、一次形式の w 乗が μ^w 倍、det⁻¹ が μ⁻² 倍になる。従って sXiScal は μ^w Xi(μx,μy;P)≡μ² Xi(x,y;P(zμ⁻²)) を与える。P(z): πz=t(πq)⁻² とすると P(zμ⁻²) は πz=t。sXiAct は δ の作用を ν 倍の行に移すため、
    p² Xi(x,y;t) ≡ p^w δ·Xi(px,py;t(πq)⁻²)
となる。μ の整数代表を p に置換できるのは μ≡p mod ℓ^n と a^j−b^j=(a−b)Σ_{i=0}^{j−1}a^(j−1−i)b^i による（j=0 なら差は零）。円分指標の冪と行列の det の冪を混同しない。

#### 5. CohB での三項組立てと top cocycle の橋渡し

[SXiCoh.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/SXiCoh.lean)：Coh の補正 a を Xi(a) に写し、tw の関係から determinant filter は π(z cyc(s))=t ⇔ πz=t(πcyc(s))⁻¹ となる。よって単元の乗法的補正は Betti 側の加法的余境界に移る。2節の積公式を Xi で加法化し p 倍すると tame の項は p Xi(pushD)+p² Xi(up の symbol)−p Xi(pushL)。pDist,pLev,sLineCoh をそれぞれ適用し、4節の Hecke 項および diamond 項を使うと p Xi(px,py;t)−T_p Xi(px,py;t(πq)⁻¹)+p^w D_p Xi(px,py;t(πq)⁻²)。減算は直線積を左辺から右辺へ移したためである。

[TopRel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/TopRel.lean)：PTop の補正 a と wGen の等式 F=wGen·gal(σ)(a)/a·h^m を cls と trace に写すと tr(F)≡tr(wGen)+σ tr(a)−tr(a)（精度 n）。従って β=−tr(cls(a)) と置けば clsG(σ)≡Xi(w(σ);det=1)+σβ−β。ここで β の負号が必要。β の InvM は sTrM の仮定で供給する。

[Bridge.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/Bridge.lean)：v∈(Z/M)× に τ=repM(v)、τ'=repM(v cyc(s)⁻¹)、σ=τ⁻¹sτ' を置く。cyc(σ)=v⁻¹cyc(s)v cyc(s)⁻¹=1。τσ=sτ' の cocycle 等式から、u(s)≡tw(τ,u(σ))u(τ)/tw(s,u(τ'))。B(v)=Xi(u(τ);det=v)+τβ と置けば、
    shB(z)(s,v) ≡ Xi(u(s);det=v)+s B(v cyc(s)⁻¹)−B(v)。
π の fiber で和をとると v→v cyc(s)⁻¹ が πv=t から πv=t(πcyc(s))⁻¹ への全単射なので、右の補正も fiber 和による一つの余境界になる。したがって三項公式を Y0,YT へ運べる。最後に rdT の第一成分のずれ a→a·e は有限群の全単射。各 v についてただ一つの a が対応するため Σ_a YT(s,(a,y)) は π' の fiber 和に一致。n=0 は mod 1 の CohB で別処理。

**判定。** SumB/SumMv、tame 行の分割・CRT・Hecke および diamond の係数、TopRel/Bridge の符号と余境界を再計算し、第16回の有限レベル三項式の供給を具体化した。残るのは ℓ 方向の level tower の各行計算、XiInv/XiAct/sTrM の内部、Eichler–Shimura と局所特殊化、Pin7 の最終結合、関数体・解析・局所体の上流定理および原典対応。Kato 全体の完了とはしない。PLAN のみ追記、章・manifest・規約変更なし。同一担当者による再計算と別観点照合。

### 横断監査第24回（2026-12-19）：ℓ 方向の行列 fiber と tame 係数塔の整合性

#### 1. 同じ素数での持ち上げ（tame CRT とは異なる）

[XiDist.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiDist.lean#L22-L125) の sc1, sc2, lift_mat。M=NM₀、M'=ℓM、gcd(ℓ,N)=1。下層の成分 s と上層の指定値 t が mod M₀ で整合する場合、j=1,N に対し s'=s+NM₀k とおく。j s'≡t mod ℓM₀ は jNk≡(t−js)/M₀ mod ℓ に帰着する。jN は mod ℓ の単元なので k が一意。下左成分は N|s を仮定し、t が s/N の持ち上げなら s'=Nt とすればよい。N が掛かるため mod ℓNM₀ の s' は t の mod ℓM₀ の類だけで決まる。cD の四成分 (a,Nb,c/N,d) に適用すると、指定された下層行列 H と整合する上層 cD 行列 Z に対し H' が一意に得られる。cD_red は整数代表 v の変更 v→v mod NM₀ に対し (v mod NM₀)/N≡v/N mod M₀ も確認している。

[solve_mat / solve_rows](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiDist.lean#L127-L196)。R=Z/(ℓM₀)、ρ:R→Z/M₀、I=ker ρ とおくと ℓI=0。上層行対を行列 D に並べ、det D≠0 mod ℓ とする。下層の指定 W と上層の目標行対 T は ρ(T)=ρ(D)W を満たす。W の任意の lift W₀ に対し E=T−DW₀ は成分ごとに I に属す。δ det D≡1 mod ℓ となる δ を選び、Z=W₀+δ adj(D)E とおく。ρ(Z)=W、DZ=DW₀+δ det(D)E=DW₀+E=T。二解の差 F は成分が I に属し DF=0 なので F=δ det(D)F=δ adj(D)DF=0。一意性は det D が R 全体で単元との仮定を必要としない。ℓI=0 と mod ℓ での可逆性で足りる。

[fibre / sum_fibre / wt_red](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiDist.lean#L210-L296)。ℓ|M₀ により M と M' の素因子集合が等しい。det H' の還元 det H が単元なら det H' も単元。よって GL₂(Z/M') の還元 fiber と二つの行の dn fiber の直積との全単射が得られる。各行の lift は ℓ² 通り、対では ℓ⁴ 通りであり、tame の GL₂(F_p) 個数を使う箇所ではない。Cnd は N と ℓ への還元で保存、det の filter は red_det で保存。ℓ^n|M₀ から det⁻¹ と第一行の一次形式の係数は mod ℓ^n で一致し、積および w 乗も一致する。従って上層 Xi の各 fiber の重みを下層の重みへ移せる。[sXiDist](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/XiDist.lean#L313-L348) では cls の積→和を二重 fiber に適用して、下層の pushD に接続する。単元の m 乗誤差を落とす精度は n であり、厳密等式へ置き換えない。

#### 2. tame 行の n→n+1 の比較

[KatoNormRelationLevelTower.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoNormRelationLevelTower.lean) の rU,rV,rows_succ。L=r+n、n≥1、M₀=Nℓ^L p、M=NM₀、gcd(p,Nℓ)=gcd(N,ℓ)=1。b_L=bar(l,L,N,p)、t_L=topT(l,L,N) はそれぞれ p の mod Nℓ^L の逆元の代表と ℓ^L の mod N の逆元の代表。整数行は
    U_L=(b_L(N+x.val t_L ℓ^L)p+Nℓ^L,0),
    V_L=(b_L t_L ℓ^L p,b_L Np+Nℓ^L)。
有理行 ixUT,ixVT はこれらを M₀ で割ったもの。整数成分 a に対して a/M₀=(a mod M₀)/M₀+floor(a/M₀) なので toQ と整数差で一致する。mod ℓ では U_L=(N,0), V_L=(0,N)。行対の det は N²≠0 mod ℓ。Ok の 2 倍非零には ℓ≠2 も使う。

t_{L+1}ℓ^{L+1}≡t_Lℓ^L mod Nℓ^L：mod N では両者1、mod ℓ^L では両者0。b_{L+1}p≡b_Lp≡1 mod Nℓ^L。従って U_{L+1},V_{L+1} は U_L,V_L と mod Nℓ^L で一致する。一方 mod p では b を含む項が消え、U_L=(Nℓ^L,0), V_L=(0,Nℓ^L) なので上層の各行は下層の ℓ 倍。CRT で k≡1 mod Nℓ^L、k≡ℓ mod p を選ぶと、mod M₀ で U_{L+1}=kU_L, V_{L+1}=kV_L。k は N,ℓ,p の全てと互いに素なので M=N²ℓ^Lp でも単元 ν を与える。N² まで k≡1 とする必要はない。

#### 3. down の cohomology chain と determinant の補正

同ファイルの down は (i) Xi の係数精度 n+1→n、(ii) law.red と SXiCoh による symbol の係数還元、(iii) sXiDist と上記行の比較による幾何 level の還元、(iv) sXiScal による ν 倍の行から元の行への移送、(v) law.dist と SXiCoh の pushD 比較を合成する。ν≡1 mod N,ℓ^n なので ν^w,ν²≡1 mod ℓ^n。determinant filter P(zν⁻²) は πz=t(πν)²。従って shift は逆二乗でなく正二乗である。cycM の還元と π の合成を sSlD で照合し、各比較が同じ κ(s)=(πcycM(s))⁻¹ の CohB に属することを確認する。n=0 は mod 1 の比較として分離される。

rdH は単元類の mod p と mod ℓ^r への還元の対であり、rdH の上層と下層の合成一致は環準同型の合成から従う。ν の rdH 像は (ℓ,1)。topXi で TopRel/Bridge を適用し、上層の YT の添字補正を下層へ移すと、
    (ℓ^(-2(r+n+1)),1) · rdH(ν)^2 = (ℓ^(-2(r+n)),1)。
ここで ℓ の逆元は mod p の単元群で取る。これが level の比較で生じる determinant の正二乗を相殺する。したがって kato_normRelation_levelTowerの結論 KatoTwistedClassCompatibleModPowers の n 方向の CohB 整合性を得る。r 方向の円分塔の norm relation とは別の命題である。

**判定。** 第23回の残件だった XiDist の有限 fiber の存在・一意性・重み、tame 行の n 方向の合同と determinant shift を再計算した。入力である law.red/dist、sXiScal、TopRel/Bridge、sSlD を同一データへ適用する箇所も照合した。XiInv/XiAct/sTrM の供給の全内部、他の塔の比較、局所特殊化・Eichler–Shimura・Pin7 および関数体・解析・局所体の原典は未完。PLAN の追記のみ、章と manifest は不変。同一担当者による計算と別観点照合。

### 横断監査第25回（2026-12-19）：Xi の不変性・trace の作用と通常版二方向の塔

#### 1. 有限剰余類の trace と InvM

[OrbitSum.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/OrbitSum.lean)、[LiftsWith.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/LiftsWith.lean)。G=GL₂(Z/M)、Γ=Gam(N,ℓ)=Γ₁(N)∩Γ₀(ℓ)、ρ:SL₂(Z)→G とし K=ρ(Γ)。Xi の Cnd と determinant filter を満たす集合 S は右からの K 作用で安定。γ∈Γ なら γ₀₀≡γ₁₁≡1 mod N、γ₁₀≡0 mod N,ℓ。Hγ の第一列は mod N で H の第一列と同じ、mod ℓ で γ₀₀ 倍。Cnd の三条件を保存し det(ργ)=1 だから P も保存する。従って S を互いに素な左剰余類 mK に分け、Xi の和は各 mK の和の和。K が正規部分群である必要はない。

D_N=diag(N,1)、γ'=D_N γD_N⁻¹=[[γ₀₀,Nγ₀₁],[γ₁₀/N,γ₁₁]] は整数行列で det=1。cD(Hργ)=cD(H)γ' mod M₀。Eqv の m 乗補正を slashD_N で移すと FU(H)=slashD_N(a(xcD(H),ycD(H))) は非分岐単元、slashγ(FU(H))≡FU(Hργ) mod (K×)^{ℓ^n}。ここで m は指数と混同しないよう行列 H と書いた。λ(H) を第一行の整数代表とすると λ(H)γ≡λ(Hργ) mod ℓ^n。従って (λ(H)γu)^w と (λ(Hργ)u)^w は mod ℓ^n で等しい。Kummer class の移送との差は
    k^w A−k'^w B=(k^w−k'^w)A+k'^w(A−B)
の二項とも評価で零になる。

kerρ=Γ(M)⊂Γ∩Γ(ℓ^n) なので K の各元から Γ の lift を選ぶと Γ(M) の剰余類代表系 IsTr になる。δ∈Γ(M) では FU(Hρδ)=FU(H) だから InvH を得る。各 orbit sum は固定 det(H)⁻¹ を掛けた trH と CgF で一致する。trc の多項式表示 PolMod と Γ 不変性、および LiftsWith の持ち上げ b を同じ trH へ適用することで InvM の三条件（多項式表示・Γ 不変性・LiftB）を得る。有限和と合同で保存して sXiInv に至る。特に LiftsWith は各 orbit ごとに分母指数を選び直す命題ではなく cL が n,H,代表系,単元より先に固定される。trc/LiftsWith の上流供給の全内部は別責務。

#### 2. diamond 型作用と determinant=1 の trace

[ClsStep.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/ClsStep.lean) の sXiAct。δ∈Γ₀(N)∩Γ₀(ℓ)、ν∈(Z/M)×、ν≡δ₀₀ mod N、ν≡1 mod ℓ^n、P(zν²)↔P(z)。H' =ν⁻¹ Hρ(δ) は G の全単射。第一列は mod N で H'₀=H₀（δ₀₀δ₁₁≡1 により消去可）、mod ℓ で H'₀=δ₀₀H₀（δ₀₀ は mod ℓ の単元）。Cnd は同値、det H=ν²det H' なので P は仮定から同値。d=det H⁻¹、d'=det H'⁻¹ なら d'=ν²d。mod ℓ^n で d'≡d と Hρδ≡H'。従って det⁻¹(λu)^w の重みが一致する。δ'=D_NδD_N⁻¹ によって cD(H)δ'=νcD(H')、したがって元の symbol の行は (νx)cD(H'),(νy)cD(H') となる。Eqv を適用して得る Kummer 合同と重み合同を前節の二項分解で合わせ、全単射で総和すると sXiAct。第23回の diamond 項で必要だった ν の平方による filter 不変性をここで確認した。

[CndIff.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/CndIff.lean) の sXiOne。g の下左成分は N の倍数。h∈SL₂(Z) に対して Cnd(g,h mod M) ↔ g⁻¹h∈Γ を示す。g⁻¹h の下左成分は −g₁₀h₀₀+g₀₀h₁₀、上左は g₁₁h₀₀−g₀₁h₁₀。mod N で g₁₀=0、g₀₀g₁₁=1 だから Cnd の h₁₀=0,h₀₀=g₀₀ と Γ₁(N) の条件が同値（下右=1 は det=1 から従う）。mod ℓ の第三条件は下左=0 の符号反転。det=1 の H は SL₂(Z/M) の元なので還元全射で h を lift し、Cnd により g⁻¹h∈Γ。従って H↔ρ(g)ρ(γ), γ∈Γ/Γ(M) が全単射。重み det⁻¹=1 と λ(h) の合同を使い、Xi の P=(det=1) の和を trM(clsK(slashD_N a)) に同定する。ここでも CgF の合同であって代表元の厳密等式ではない。

#### 3. sTrM の非分岐単元・円分固定群との可換性

[MemGamIff.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/MemGamIff.lean) の sTrM。trM は g を先に作用させ、第一行 λ(g) を重みにした trH と一致する。a の InvH(Γ(M)) は Γ(M) の正規性を使って slash_g(a) に移る。第1節と同じ trc と LiftsWith から InvM を得る。

σ∈fixMu(M) に対し、a が固定される modular level M₁ を選び、原始 M₁M 乗根 ζ と σζ=ζ^i, σ⁻¹ζ=ζ^j を取る。ij≡1 mod M₁M、σ は ζ^{M₁} を固定するので i≡1 mod M、従って j≡1 mod M。h=[[a₀,b₀],[c₀,d₀]] の係数を [[a₀,jb₀],[ic₀,d₀]] に変えると det=a₀d₀−ijb₀c₀=1 mod M₁M。還元全射で γ を lift すれば γ≡h mod M なので δ=γh⁻¹∈Γ(M)。X.recip を適用して galσ slash_{δh}(a)=slash_h galσ(a)。InvH により slashδ(a)=a·k^{ℓ^n}（適切な slash 順序は X.sl_mul で照合）。従って二つの Kummer class は mod ℓ^n で一致する。

ℓ^n|M かつ fixMu(M) なので ℓ-adic 円分指標 χ_ℓ(σ)≡1 mod ℓ^n。u=(u₀,u₁) を (u₀,χ_ℓu₁) に変えたとき一次形式の差は h₀₁(χ_ℓ−1)u₁∈ℓ^nℤ_ℓ。その w 乗の差も ℓ^n の倍数。Kummer class の合同と同時に評価すれば各 trace 項が一致し、有限和で galBσ trM(clsK(a))≡trM(clsK(galσ a))。TopRel が使用した InvM と gal 可換性の内部をここまで具体化した。関数体側の X.recip、SL₂(Z)→SL₂(Z/m) の全射および一様 lift の供給は原典を含め別途残る。

#### 4. 通常版の n 方向と r 方向

[ZetaClassCohomologyCompat.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/ZetaClassCohomologyCompat.lean)、[OneLeLevel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/OneLeLevel.lean)。tame 因子なしの場合、L=r+n、M₀=Nℓ^L、M=N²ℓ^L、U_L=(N+x.val t_Lℓ^L,0), V_L=(t_Lℓ^L,N)。t_L=topT(l,L,N) について第24回の合同がそのまま使え、dn(U_{L+1})=U_L, dn(V_{L+1})=V_L。mod ℓ で det=N²≠0、2N≠0 から Bas,Ok。各整数成分 a の a/M₀ と toQ の差は整数。Hyp の gcd(c,6ℓN)=gcd(d,6ℓN)=1 は Lv を上層でも保証する。

n→n+1 は brg の上層 A を精度 n に落とし、sXiMul で係数還元、SXiCoh law.red、sXiDist で行の幾何還元、SXiCoh law.dist、下層 brg F の逆比較を連結する。π₁=π₀∘red（いずれも mod ℓ^r）により同じ κ_r の CohB。tame 成分の ν² 補正は不要。r→r+1 は n を固定し、上層の brg を redLh で push して下層へ移す。redLh∘redMh_{r+1}=redMh_r∘red により二重 fiber 和を一つの det filter にまとめられる。具体的に各 z は t'=redMh_{r+1}(z) に一度だけ属し、redLh(t')=t の条件は redMh_r(red(z))=t と同値。その和を sXiDist と law.dist に適用し下層 brg の逆へ接続。κ_{r+1} の redLh 像は κ_r なので余境界の push も同じ作用を保つ。両命題とも n=0 は mod 1 で別処理。

#### 5. tame r 方向の push と補正

[KatoNormRelationTwistTower.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoNormRelationTwistTower.lean#L175-L495) の down は n を固定して sXiDist、SXiCoh law.dist、SXiScal を合成する。第24回と同じ L=r+n の行比較を使うが、ここでは CRT で k≡1 mod N²ℓ^L, k≡ℓ mod p を選んでいる。従って mod M の単元 ν の rdH 像は (ℓ,1)、還元された行は ν 倍。ν は mod M₀ でも単元なので、2x,2y≠0 から 2νx,2νy≠0 が従い SXiCoh の Ok を確保する。ν^w,ν²≡1 mod ℓ^n、filter は π(zν⁻²)=t ⇔ πz=t(πν)²。n の係数還元 law.red はこの r 方向には現れない。

π=rdT_{r+1}, f=redL_r, π'=rdH_r∘red とおくと (id×f)π=π'。u=ℓ^(-2(r+1+n))∈(Z/p)×、y=(a,b)。push_push は上層 y'=(a,b') に対する push(π)Y(s,(au,b')) の和を、π'(z)=(au,b) の一重和に変える。各 z が対応する y' は ((πz)₁u⁻¹,(πz)₂) のただ一つであるため重複も脱落もない。円分指標も π' を通して kT_r へ還元する。TopRel/Bridge の上層 CohB、down、下層 CohB の逆を合成し、ν の正二乗を u に掛けると (u,1)rdH_r(ν)²=(ℓ^(-2(r+n)),1)。よって kato_normRelation_twistTower の push_{id×redL} YT_{r+1}≡YT_r を同じ κ=kT_r の余境界合同として得る。これで通常・tame の各 n/r 方向が区別して接続された。

#### 6. TopCoc の有限レベル連続性と余境界

[TopCocG.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/TopCocG.lean) の sTopCocG。TopRel による z(σ)≡Xi(u(σ);det=1)+σβ−β と β∈InvM を用いる。σ∈fixMu(M) なら cycM(σ)=1 なので sXiTw の determinant filter は変わらない。symbol law.coc を sXiMul で加法化すると X_{στ}≡X_σ+σX_τ。補正は (στ)β−β=(σβ−β)+σ(τβ−β) であり z も cocycle になる。InvM は sXiInv と sGalAct の保存から得る。

局所定数性について β は精度 n で PolMod の同次多項式 t と合同。各係数 c_i に対応する単元 f_i について GalCont.fix_fin の有限集合 E_i を取り、円分指標 χ_ℓ≡1 mod ℓ^n を保証する有限集合 E_z と合わせ E=E_z∪⋃E_i とする。E を固定する s では Kummer class c_i の評価が変わらず、u₁→χ_ℓ(s)u₁ による各冪の差も ℓ^n の倍数なので galB_s(t)≡t。β≡t から galB_s(β)≡β。u の law.loc の有限集合 T と E の和集合で σ,τ が一致すれば τ⁻¹σ は E を固定し σβ≡τβ、X_σ≡X_τ は T の条件から従う。従って z(σ)≡z(τ)。有限集合は各 σ,τ の前に一度選ぶ。GalCont の関数体側供給、sGalAct、sXiTw 自体の上流定理の全内部はここでは再計算していない。

**判定。** sXiInv/sXiAct/sXiOne/sTrM の有限和・作用・合同、通常版二塔、tame r 方向の push と TopCoc の内部を再計算し、各 n/r 方向と cocycle の有限レベル供給を具体化した。trc/LiftsWith、GalCont・sGalAct・sXiTw の上流供給、解析・関数体・局所体の原典、Eichler–Shimura の一様例外集合、局所特殊化および Pin7 の全体結合は未完。PLAN のみ更新、章・manifest は不変。同一担当者の再計算と別観点照合。

### 横断監査第26回（2026-12-20）：Eichler–Shimura の一様例外集合と Kummer 根の降下

固定版40e56bab。以下 v は乗法的付値、v(0)=0、v(1)=1 とする。Ω は Q の代数閉包、K=X.K、ℓ は素数、M₀>0、ℓ|M₀。レベル M=M₀ℓ^k と係数 m=ℓ^n は別の変数である。

#### 1. 固定レベルから深いレベルの primitive quotient へ

[ExistsPrimitiveQuotientLevelPrimeTo.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsPrimitiveQuotientLevelPrimeTo.lean) の quot_prim と exists_finset_lev_mem_closure_bddRing。P=M₀ℓ と置き、固定レベル (2P)² の Ω(j) 上の有限 spanning set T を先に選ぶ。各 t∈T の全 Hahn 係数 a_r に対し Tower.bdd は D_t>0 と各 r の e_r≥0 で D_t^{e_r}a_r が Z 上整という条件を供給する。q が ∏D_t の素因子でなければ v(q)<1 でも v(D_t)=1（Bézout の等式 aq+bD_t=1 から両方が非単元なら矛盾）。従って各係数は V に属す。e_r の一様有界性は不要である。

B=レベル (2P)^{k+2} で非零定数倍により全係数が V に入る元の環。積は係数の有限畳み込み、和は二つの定数 c,d の比 c/d または d/c が V に入ることから共通のスカラーを選べる。よって Ω-代数。T と j が B に属すので固定レベル (2P)² の全関数は Frac(B) に入る。さらに m'= (2P)^{k+2} の三つの j translate diag(m',1), diag(1,m'), [[1,1],[0,m']] は level m' であり、上三角行列の Hahn 展開変換で係数は整数と根の積だから B に入る。

この三つを固定する γ∈Γ((2P)²) は JTranslatesLevelAndScalarMod の供給から mod m' でスカラー。γ の対角成分を a,d とすると a≡d, off-diagonal≡0, ad−bc=1 より a²≡1 mod m'。x=a−1=(2P)²y とおけば (2P)^{k+2}|x(x+2) なので (2P)^k|2y(2P²y+1)。P と 2P²y+1 は互いに素、従って P^k|2y。ゆえに 2P^{k+2}|x、特に M₀ℓ^k|x。同じことは d−1 にも従う。これで γ∈Γ(M₀ℓ^k)。ArtinFix.mem_closure_of_fixed に有限指数の作用と上記固定条件を渡し、任意の f∈Lev(M₀ℓ^k) が Frac(B) に属す。単なる q 展開の有限性から全深度の一様性を推測していない。

非零 f=y/z、y,z∈B について、各非零元 h の係数は一つの数体に属し、定数倍で有界。ValMax.exists_max_valuation は最大付値の非零係数 α を与える。h/α は全係数が V に入り一つが値1、すなわち Prim。従って y=αa,z=βb、f=c a/b, c=α/β≠0。S₁=素因子(∏D_t)∪素因子(2P) を先に選べば m' は q と互いに素で M₀ℓ^k|m'。T、X.bdd、三つの j translate、最大係数の数体補題はさらに上流であり本節では入力として区別する。

#### 2. Kronecker 合同の二つの定数補正

[KroneckerCongruenceModularFunctionTowerLevel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/KroneckerCongruenceModularFunctionTowerLevel.lean)。上の f=c a/b について Prim の非零係数は Galois が V を双方向に保存するため値1のまま。Dom X V W の条件で primitive 元とその Galois 像の W-付値は1。q 個の translate の積 N_q は乗法的で定数を q 乗する。レベル変更の積の一致を使うと
    (s(c)/c^q) N_q(f)/s(f) = (N_q(a)/s(a))/(N_q(b)/s(b)).
同様に D=diag(q,1) として
    (s⁻¹(c)^q/c) slash_D(f)/(s⁻¹(f)^q)
      = (slash_D(a)/s⁻¹(a)^q)/(slash_D(b)/s⁻¹(b)^q).
slash は Ω 線形、gal は Ω 係数に s を作用させるのでこの二つの定数は異なる。各分子・分母の比が1と剰余合同であることは nq_sub_gal_small と KroneckerCongruenceFrobeniusDiag を適用する。v(x−1),v(y−1)<1 なら v(y)=1、v(x/y−1)=v(x−y)/v(y)<1。従って補正済みの二比とも1に合同。例外集合は第1節の固定集合であり、c,a,b,m' は後から選ばれる。

#### 3. 固定レベルの全 Kummer 類を含む有限拡大

[ModularTowerUnitsFiniteModPowersAtLevel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ModularTowerUnitsFiniteModPowersAtLevel.lean) の finite_mod_powers。固定 Γ(M₀) は SL₂(Z) の有限指数部分群なので有限生成。f∈Un(ℓ) の meromorphic ℓ 乗根を a/b とすると、Γ(M₀) の各生成元での変換は ℓ 乗根の一つを掛ける（RootRel）。生成元が d 個なら signature は高々 ℓ^d 通り。同じ signature の二元 f,r の根の商は全 Γ(M₀) で不変。これは共通の根の比を相殺する交差積の恒等式と、生成元上の一致が積・逆で保たれることによる。Tower.sat によりその商を level M₀ の g∈K× へ戻し f=r g^ℓ を得る。一般の定理は非零定数 c も許す。meromorphic 根の存在、恒等定理、sat の実供給は別責務。

[GaussValuationUniqueOnLthRootLevelFields.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/GaussValuationUniqueOnLthRootLevelFields.lean)。有限代表 R と level M₀ の有限 spanning set T を選び、K の代数閉包の中で T の像と各 r∈R の全 ℓ 乗根を添加した Ω(j) 上の有限拡大 L_* を取る。j の Hahn 展開の負次数係数が非零なので j は定数でなく、Ω が代数閉だから超越的。T の span から levF(M₀)⊂L_*。f=r g^ℓ c と θ^ℓ=f に対して d^ℓ=c を Ω に選び u=gd≠0 とすれば (θ/u)^ℓ=r。全根を添加したので θ/u∈L_*、u∈L_* より θ∈L_*。従って任意の θ に対する levF(M₀)(θ) は同じ L_* に入る。BertiniNoether.gauss_extension_unique_of_gauss をこの一つの拡大に適用して S_* を選び、二つの Gauss 付値環は S_* 外で L_* 上一致。これが S_* を n,k,U より先に選ぶ根拠。Bertini–Noether の定理自体と有限 span の解析的供給は本節で独立再証明していない。

#### 4. rootF の有限 Galois ℓ 群と付値環の安定性

[RootFFiniteGaloisIsPGroup.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/RootFFiniteGaloisIsPGroup.lean)。F=levF(M₀)、E=rootF(M₀,M₀ℓ^k,ℓ^n,U)。level M の任意の f の Γ(M₀) 軌道は有限で、軌道多項式 ∏_c(T^m−c) の係数は Γ(M₀) 不変、従って F に属す。次数は m·|SL₂(Z/M)| 以下。m=1 の一様次数上限から最大次数を持つ f₀ を選び、任意の f との合成体を標数0の原始元で生成すると最大性により F(f₀,f)=F(f₀)。よって level M 全体は単純有限拡大。f₀ の軌道多項式と U の m 乗根の軌道多項式の積の分解体が E。従って有限 Galois。

τ∈Gal(E/F) は f₀ をある γ∈Γ(M₀) の translate に送るので level M 上では slash_γ に一致。γ=I+M₀A の ℓ 乗は I mod M₀ℓ（中間二項係数は ℓ の倍数、末項 M₀^ℓ は ℓM₀ の倍数）。帰納的に γ^{ℓ^k}∈Γ(M₀ℓ^k)。τ^{ℓ^k} は level M を固定する。根 y^m=slash_δ(U) に対して ρ=τ^{ℓ^k} とすれば ρ(y)/y∈μ_m⊂Ω⊂F（y=0 は直接）。ρ^m(y)=y。全生成元で固定なので τ^{ℓ^{k+n}}=1。有限 Galois 群は ℓ 群。m=1,n=0 の場合もこの議論は成立。

[ValuationSubringGaloisStableOfKummer.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ValuationSubringGaloisStableOfKummer.lean)。D を E の付値環を保存する自己同型の部分群とする。D≠G なら有限 ℓ 群 G の極大真部分群 H⊃D を取る。H は正規・指数 ℓ（nilpotence の normalizer 条件と素数位数商の議論）。固定体 E^H/F は巡回 ℓ 次。μ_ℓ⊂F の Kummer 定理で E^H=F(α), α≠0, α^ℓ∈F。α の根の条件を満たす部分体で付値環の trace が全 τ に対して一致するなら、付値延長の Galois 共役定理により τ のずれを σ∈Gal(E/E^H)=H で補正して τσ∈D にできる。τ∉H を取れば D⊂H から矛盾。ここで H の正規性が必要、任意の部分群で代用できない。

[IsPowOfGaussValuationCongrOneAlmostAllPrimes.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/IsPowOfGaussValuationCongrOneAlmostAllPrimes.lean) は W を代数閉包へ延長し、E に引き戻す。τ を代数閉包へ延長すれば Ω と j を固定するので引戻しも Gauss。θ^ℓ∈F の各根について、rootF_le と mem_modularUnits_of_root_mem_kummer_adjoin が θ^ℓ に対応する f∈Un(ℓ) を供給し、第3節の一様集合 S_* 外で上の trace 条件を得る。従って E の付値環は全 Galois 群で安定。根の局所非分岐性から Un(ℓ) への移送と付値共役定理は別責務。

#### 5. 根の固定と Eichler–Shimura の組立て

同ファイル fix_root。q∉S_*∪{ℓ}、v(q)<1 から gcd(q,m)=1 と Bézout により v(m)=1。y^m=U, v(U−1)<1 なら v(y)=1。∏_{i=0}^{m−1}(y−ζ^i)=y^m−1 より少なくとも一つの i で v(y−ζ^i)<1。τ が付値環を保存し F を固定するため v(τy−ζ^i)<1 も成立し、v(τy−y)<1。τ が U を固定するなら z=τy/y は m 乗根で v(z−1)<1。z≠1 と仮定すると Σz^i=0、各 v(1−z^i)<1 は 1−z^{i+1}=z(1−z^i)−(z−1) から帰納的。従って v(m)=v(Σ(1−z^i))<1 に矛盾。ゆえに τy=y。固定体定理を E∩levF(M) に適用し y∈levF(M)⊂K の像を得る。これが pow_of_gauss_congr_one の大域根降下であり、単なる局所 Hensel 根の存在ではない。

[EichlerShimuraKummerFunctionUniformExceptionalPr.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/EichlerShimuraKummerFunctionUniformExceptionalPr.lean)。S=S₁∪S₂∪primeFactors(M₀) とし S₂=S_*∪{ℓ}。f'=slash_γ f は Γ(M) の正規性から level M、gal(s) の level 保持は reciprocity で Γ(M) の剰余行列を恒等として適用。A=gal_s f, B=gal_{s⁻¹} f', N=N_q f, T=slash_D f' と書く。第2節の定数 c₁,c₂ は v(c₁N/A−1)<1, v(c₂T/B^q−1)<1 なので非零。v(x−1),v(y−1)<1 なら v(x)=1 と xy−1=x(y−1)+(x−1) から v(xy−1)<1。従って U₀=c₁c₂NT/(AB^q) は値1に合同。Un(m) の乗法・逆・slash・gal・定数での閉性から U₀∈Un(m)。lev_heckeProd が NT の level M を供給するので U₀ の level M も確認できる。第5節の根降下で U₀=g₀^m。Ω の代数閉性で b^m=(c₁c₂)⁻¹ を選べば g=bg₀ に対し NT=AB^q g^m。これが一様例外集合を持つ Eichler–Shimura Kummer 関係。S は n,k,f,V,s,γ より先、g は全入力の後に存在する。

**判定。** 一様集合の合併、primitive quotient の固定レベルからの生成、定数補正二式、固定レベル Kummer 類から単一有限拡大、有限 ℓ 群と付値環の安定性、根の固定、最終乗法式を再計算した。上流の Bertini–Noether、有限 span・meromorphic 根・sat、JTranslatesLevelAndScalarMod、Gauss Dom・付値共役、nq/diag の Kronecker 合同、lev_heckeProd、Un の閉性の完全な原典照合は未完。EsOf による Betti 作用と局所 Euler 因子への接続を次に扱う。PLAN のみ追記、講義・manifest・規約は不変。同一担当者の再計算と別観点照合。第三者独立査読・外部 Lean 全再ビルドは承認済みの完了条件外。

### 横断監査第27回（2026-12-20）：Bertini–Noether の例外集合と Betti 上の Eichler–Shimura 関係

固定版40e56bab。第26回の Gauss 付値の一様性と EsOf の接続を掘り下げる。F は Q 上代数的な代数閉体、t は F 上超越的、L/F(t) は有限拡大。係数の付値を v とし、付値環は v≤1 の元である。

#### 1. 特殊化で既約性を保つ有限の証明書

[ExistsMonicIrreducibleIntegralPrimitiveElement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsMonicIrreducibleIntegralPrimitiveElement.lean)。標数0なので L=F(t)(θ) と書ける。θ の monic 最小多項式の係数の分母をまとめた非零多項式 y(t) を用いて ω=y(t)θ とすれば、次数 d の最小多項式は y(t)^d P(X/y(t))∈F[t][X]。ω は整で、F(t)(ω)=L。従って Φ(t,X) は monic 既約、任意の x∈L は Q(t)x=R(t,ω)（Q≠0、R∈F[t][X]）と表示できる。Φ による monic 除法で deg_X R<d にできる。

[MonicFactorCoeffNatDegreeLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/MonicFactorCoeffNatDegreeLe.lean)。D=max_i deg_t Φ_i（零係数の natDegree は0）。単項式 t^k X^i を T^{k+Di}Y^i に移す準同型 subst D を取る。同じ i の係数 t^k は T^{k+Di}Y^i から復元され、異なる i は Y 次数が異なるので相殺されない。Φ の最高 X 次係数は1、i<d では k+Di≤D(i+1)≤Dd。従って deg_T subst(Φ)≤Dd。Φ=AB が monic 因数分解なら subst(A), subst(B)≠0 で次数は加法的。非零 A_i の最高 t 次係数から deg_t A_i+Di≤deg_T subst(A)≤Dd。同じく B の各係数の次数も≤Dd。D=0 もこの評価で扱える。

[ExistsSubringNoMonicFactorisationSpecialisation.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsSubringNoMonicFactorisationSpecialisation.lean)。a,b>0、a+b=d の各組について、monic 因数の未知係数を t 次数 Dd 以下で変数化する。積の係数と Φ の係数との差を有限個の多項式 g_j とする。F 上の共通零点があれば非自明な monic 因数分解を得て既約性に反する。代数閉性と弱 Nullstellensatz で 1=Σ_j h_j g_j の有限証明書を得る。有限個の (a,b) に対する h_j と Φ の全係数を含む部分環 R₀ を固定する。これらは Q 上代数的だから有限個の有理素数の分母を除けば全て V に入る（各係数を非零整数倍で整にし、その整数の素因子を除外）。任意の剰余体への特殊化で証明書の等式1が保たれ、上の次数評価により実在する全 monic 因数が未知係数の範囲に入る。よって剰余多項式 Φ̄ は monic、非自明因数分解なし。単に判別式が非零という条件で既約性を置き換えていない。d=1 では正の因数次数の組は空で問題ない。

#### 2. Gauss 付値環の一致

[GaussExtensionCoeffMemNonunits.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/GaussExtensionCoeffMemNonunits.lean)。V の係数で Φ を持ち上げ Ψ とし、任意の Gauss 付値環 W で t∈W、ω は monic Ψ の根なので ω∈W（整閉性）。deg_X R<d、R の係数は V、少なくとも一係数が単元なら R̄≠0。Ψ̄ は monic 既約なので k(t)[X]（k=V/𝔪）で R̄ と互いに素（Gauss lemma）。Bézout と分母除去により ĀR̄+B̄Ψ̄=c̄(t)≠0。係数を V へ持ち上げ、D=AR+BΨ−c は全係数が 𝔪 に入る。W で t,ω が整だから v_W(D(t,ω))<1。仮に v_W(R(t,ω))<1 なら v_W(A(t,ω)R(t,ω))<1、Ψ(t,ω)=0 より v_W(c(t))<1。しかし c̄≠0 のため c は Gauss 原始多項式で v_W(c(t))=1。矛盾。したがって原始の低次数 R の評価は W の単元である。

[ValuationSubringLeOfResidueIndependent.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ValuationSubringLeOfResidueIndependent.lean)、[GaussExtensionUniqueOfGauss.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/GaussExtensionUniqueOfGauss.lean)。任意の x∈L を Q(t)x=R(t,ω) と表示し、R を Φ で割った余りに置く。余り0なら x=0（t 超越的なので Q(t)≠0）。そうでなければ Q,R 各々の有限個の非零係数の最大付値を選び、非零定数 d₀,c₀ で Q'=d₀Q、R'=c₀R を原始化する。Q'(t)x=(d₀/c₀)R'(t,ω)。両評価は W₁,W₂ で単元だから x∈W_i iff d₀/c₀∈V。特に W₁⊂W₂ と逆包含を得る。この有限例外集合は Φ と証明書に依存し、W_i,V,x には依存しない。第26回で構成した一つの L_* に適用すれば全 ℓ 乗根部分体を一括して扱える。原典比較は別だが、Gauss 付値一意性の内部の有限特殊化証明はここまで再構成した。

#### 3. Betti 格子での有限精度代表と4倍

[EsOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/EsOf.lean)、[OfDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/OfDesc.lean)。b∈BSet(N,w) は同次多項式で b(tu)=t^w b(u)。u≡u' mod ℓ^n なら各単項式の差 (x^a−x'^a)y^b+x'^a(y^b−y'^b) は ℓ^n 倍なので評価合同。b(u)∈A から f の Kummer 代表を取り、M=6ℓNℓ^n、γ∈Γ(M) では γu≡u と Betti 不変性により slash_γ(f)/f=g_γ^{ℓ^n} を得る。

[ExistsLevelPowPrimeFourthPowerDescent.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsLevelPowPrimeFourthPowerDescent.lean)、[ClassInvariantDescentCoprimeLevelModPow.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ClassInvariantDescentCoprimeLevelModPow.lean)、[ExistsLevelMulPowOfInvariantModPow.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsLevelMulPowOfInvariantModPow.lean)。f の level M'' の剰余類ごとに有限個の g_γ を選び、各 level の積 L₀ を取る。M''L₀ | M^{e+1}b₀, gcd(b₀,M)=1 と分離。coprime-level descent で f^4 h^{ℓ^n} を level M^{e+1} に降下させる。補正後も Γ(M) 不変性 mod powers は g_γ^4 slash_γ(h)/h により保つ。M=ℓ^a q₀、ℓ∤q₀ と分解し、H=Γ(Mℓ^{a(e+1)}) の Γ(M^{e+1}) との共通部分による商は各元の q₀^{e+1} 乗が恒等（行列の合同二項展開）。従って商の位数 d_H は ℓ と互いに素。右作用で orbit product P=∏slash_γ(F)=F^{d_H}G^{ℓ^n} が H 不変。u₀ℓ^n+v₀d_H=1 とすると F(F^{-u₀}G^{v₀})^{ℓ^n}=P^{v₀} は H 不変で、ℓ 以外の level を除去できる。coprime-level descent 自体の中心拡大の4倍消去は入力として残す。

結果は k≥n、F=f^4 h'^{ℓ^n}∈Un(ℓ^n)、level 6ℓNℓ^k、Rep F (4b(u))。非分岐性は各局所代表 g に対して F/(g^4h')^{ℓ^n}=(f/g^{ℓ^n})^4 で確認する。4倍は Kummer 類の4倍であり f^4 を f と同一視していない。ℓ 奇数なので4は ℓ^n に対して可逆。

#### 4. Kummer の乗法関係から Betti の加法関係へ

[EsFrob.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/EsFrob.lean)、[SEsT.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/SEsT.lean)、[EsStmt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/EsStmt.lean)、[EsOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/EsOf.lean)。第26回の例外集合を base level 6ℓN に対し一度選ぶ。q は集合外で q≠ℓ、q∤6ℓN、σ は arithmetic Frobenius、χ_ℓ(σ)=q。固定 u=(u₀,u₁) に対し第3節を (u₀,qu₁) に適用し F を選ぶ。M=6ℓNℓ^k。SL₂ の還元全射で γ≡diag(q⁻¹,q) mod M。D=diag(q,1)、A_j=[[1,jM],[0,q]]（0≤j<q）。A_j u と γD u は共に (u₀,qu₁) mod ℓ^n。さらに qγ(u₀,q⁻¹u₁)≡(u₀,qu₁) mod ℓ^n。よって左辺 N_q(F) slash_{γD}(F) の Kummer class は4倍の各 Betti action の和、右辺 gal_σ(F)(gal_{σ⁻¹}slash_γ(F))^q は4倍の galB_σ b と q^{w+1} galB_{σ⁻¹}act_γ b の和に移る。後者の q^w は同次多項式の入力スケーリング、追加の q は Kummer の q 乗から来る。

j↦jM mod q は置換。jM=r+qt と書くと A_j=[[1,t],[0,1]][[1,r],[0,q]]、左の unipotent∈Gam(N,ℓ) は b を固定。γ の下左は0 mod N,ℓ、下右は q mod N なので diamond 代表 sgD と γ の比は Gam に属す。従って act_γ は diamond 作用に一致。SEsT の行列分解と galB/diamond の可換性で左辺は4T_q b、右辺は4(galB_σ b+q^{w+1} D_q galB_{σ⁻¹}b)。4が単元なので全 n の評価で差が0。分離性により
    T_q b = galB_σ b + q^{w+1} D_q galB_{σ⁻¹} b.
BSet の生成元から線形に B 全体へ拡張する。q の例外集合は n,u,b より先に固定、F と γ の選択は後。これが Euler 三項を Betti 上で成立させる SEs の内部接続である。

**判定。** Gauss 付値の有限特殊化証明、係数次数評価、低次数余りの単元性、4倍降下のうち prime-to-ℓ の orbit product 部、EsOf の各行列・指数・評価から極限への移行を再計算した。中心拡大の4倍消去、解析的根・sat、Kummer 代表供給、SL₂ 還元全射・Frobenius/Hecke 可換性の完全な原典照合は引き続き未完。射影後の det/trace と局所特殊化・Pin7 は次の接続。PLAN のみ更新、56講・manifest・規約は不変。同一担当者による計算と別観点照合であり、第三者査読とはしない。

### 横断監査第28回（2026-12-20）：射影 Euler 因子・有限指標特殊化・tame 押し出し

固定版40e56bab。w=2e−1、e≥1、係数環 O=cf.O、ρ=ρ_K=θ⁻¹W、θ=ε_ℓ^(−e)ψ(cyc mod ℓ)。p は tame 素数、ℓ は係数素数。Cg/Cv は成分別ノルムによる精度、CgF は Betti 側の評価合同であり同じ述語ではない。

#### 1. diamond character と射影の非零・零分岐

[DiamChar.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/DiamChar.lean)。Γ₀(N)∩Γ₀(ℓ) の行列 γ の下右成分 mod N は積に関して乗法的。同じ下右成分の二行列 σ,τ に対し τσ⁻¹ は下左0 mod N,ℓ、下右1 mod N、det=1 より上左1 mod N。従って Gam(N,ℓ) に属し、B の元上の作用は同じ。右作用の順序も dc_mul で確認できる。Dirichlet の算術級数定理により各 u∈(Z/N)× に素数 Q(u)>ℓN を選び、射影の diamond 固有値 δ'(Q(u)) を δ(u) とする。pr(b₀)≠0 の b₀∈B を一つ取れば、γ(u)γ(v) と γ(uv) の作用一致、B の安定性から δ(uv)pr(b₀)=δ(u)δ(v)pr(b₀)。非零ベクトルで消去して乗法性、恒等作用から δ(1)=1、δ(u)δ(u⁻¹)=1。従って δ は単元値 character である。pr(B)=0 の場合に固有値の消去を行わない。

[SInteg.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/SInteg.lean)。ψ は Galois character と円分還元の全射から ψ(1)=1、ψ(uv)=ψ(u)ψ(v)。従って ψ(u)^(ℓ−1)=1。原始 (ℓ−1) 乗根を ℤ_ℓ に持ち上げる補題で各 ψ(u)∈O。ε_ℓ は ℤ_ℓ の単元値、θ と θ⁻¹ は O に入り両者のノルム≤1、よって |θ|=1。W の行列成分が O なら ρ の成分も O。θ の乗法性で ρ(st)=ρ(s)ρ(t)。有限自由性または整最小多項式の係数評価により O の元のノルム≤1。IsZetaSystemFixedExponent の精度0の整数 lift と余境界の和に Cv(0) を適用すると |Y_i|≤1 を得る。これは任意精度での整数性を仮定してノルム評価を済ませる議論ではない。

[FrobeniusConjugateInertia.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/FrobeniusConjugateInertia.lean)、[DetChar.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/DetChar.lean)。pr(B) の線形包 U は Galois 同変性と B の安定性で ρ 不変、ρ と W の差は非零 scalar twist なので W 不変。pr(B)≠0 なら hNf.irr（指定部分群上既約）から U=Qbar_ℓ²。第27回の Betti 関係に pr を適用し、a=ι⁻¹(g_N.a(p))、χ=ε_ℓ^(2e)δ∘cls_N として R=ρ(σ) に対し
    (R−aI+χ(σ)R⁻¹)v=0 (v∈pr(B))
を得る。U 全体で零なので R²−aR+χ(σ)I=0。ここでは w+1=2e を使用する。2×2 Cayley–Hamilton との差は (trR−a)R+(χ−detR)I=0。R が非 scalar なら I,R は線形独立なので detR=χ、trR=a。

非 scalar の条件は r₀₁≠0 または r₁₀≠0 または r₀₀≠r₁₁ で開。detρ=χ は閉条件。有限例外外の Frobenius が稠密である入力を用いて非 scalar 全元で等式を得る。既約性により非 scalar 元 s₀ が存在（全元 scalar なら一次元部分空間が不変）。ρ(s)=tI の場合は t≠0、ρ(ss₀) は非 scalar。detρ(ss₀)=χ(ss₀) と s₀ の等式を乗法的に消去して detρ(s)=χ(s)。よって scalar Frobenius でも Cayley–Hamilton との差を可逆な R で消去し trace=a。非 scalar に限って trace を識別したまま終えない。

pr(B)=0 の分岐では固定 Frobenius σ₀ を選び a=trρ(σ₀)、δ=p^(−2e)detρ(σ₀) とする。射影固有値式は両辺0、他の Frobenius に対して W の trace/det の共役・不分岐性と同一の円分値から同じ a,δ。両分岐で a,δ∈O は ρ の成分の整数性、trace/det の有限演算および p が ℓ-adic 単元であることによる。S'=S∪{normV∈S₀}∪{normV|ℓNcd} を選ぶので例外集合は n,ψ_w より先に固定される。

#### 2. 一様指数による tame 三項の射影

[SN2rho.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/SN2rho.lean)。第17回の pur と cL を用い m=cP+cL を固定する。通常/上層 Rel の lift β,β' と補正 b₁,b₂、CohB の補正 B₀ を取り、L(y)∈B を ℓ^cL B₀(y) の精度 n の lift とする。i=inv1(p mod ℓ^r)、κ=cyc_r(s)⁻¹、作用を G_s と略記。差
    E=ℓ^cL[pΣ_t β'(t,y)−ℓ^c₁(pβ(y)−T_pβ(yi)+p^w D_pβ(yi²))]−ℓ^(c₀+c₁)(G_sL(yκ)−L(y))
は B の安定性で B に属し、各 lift の CgF と CohB により CgF(E,0)。pur から ℓ^cP E=ℓ^n E'、E'∈B。pr(E') の整数性により各成分 |pr(ℓ^cP E)|≤ℓ^(−n)。pr に評価合同を直接適用するのではなく、この格子内の等式を経由する。

a,δ の固有値と pr の同変性を代入する。補正
    b(y)=ℓ^m pΣ_t b₂(t,y)−ℓ^(m+c₁)[p b₁(y)−a b₁(yi)+p^wδ b₁(yi²)]+ℓ^(cP+c₀+c₁)pr L(y)
は O²。t↦t cycM(p,s)⁻¹ は置換、yiκ=yκi。従って各補正は同じ ρ(s)b(yκ)−b(y) にまとまる。Rel の誤差は整数係数との積および超距離三角不等式で精度 n を保つ。結論は
    ℓ^m pΣ_t Y'(s,t,y) ≡ ℓ^(m+c₁)[pY(s,y)−aY(s,yi)+p^wδY(s,yi²)]+ρ(s)b(yκ)−b(y)
の Cv(n)。m は p,c₀,c₁,r,n より先に固定されている。

#### 3. 有限指標の重みと特殊化後の Euler 因子

[InvCg.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/InvCg.lean)。r>0、y の整数代表を [y]、η(y)=[y]^(−e)ψ(y mod ℓ) と置く。[y] は ℤ_ℓ の単元。t が τ∈ℤ_ℓ× の mod ℓ^r 像なら [yt]≡[y]τ mod ℓ^r。a₁=[yt]、a₂=[y]τ として a₁^(−e)−a₂^(−e)=(a₂^e−a₁^e)/(a₁^e a₂^e)、分母は単元、分子は a₂−a₁ の倍数。よって η(yt)≡η(y)τ^(−e)ψ(t mod ℓ) の精度 r。η 自体は整数係数でノルム≤1。

任意の F(y) の成分ノルム≤1 なら Σ_y η(y)F(yt⁻¹)=Σ_y η(yt)F(y)。差の各項に上の評価を適用して精度 r。p≡1 mod ℓ より t=p,p² では係数 p^(−e),p^(−2e)。t=cyc_r(s) では θ(s)。前節 n=r の三項式にこの線形汎関数を適用し、V(s,y)=ℓ^mΣ_t Y'(s,t,y)、k=ℓ^(m+c₁)、Spec(Y)=Σ_yη(y)Y(s,y) と置く。p は単元なので p で割ると
    Spec(V) ≡ k(1−a p^(−e−1)+δ p^(w−2e−1))Spec(Y)+W(s)b'−b',
    b'=p⁻¹Σ_yη(y)b(y)∈O².
ここで ρ(s)θ(s)=W(s)、w−2e−1=−2。従って P=eul=1−a p^(−e−1)+δ p^(−2)。r=0 では (Z/1)× の代表が0、e≥1 で Lean の逆元規約により η=0、Spec=0、b'=0 とする別分岐。mod 1 の代表を単元整数と仮定しない。

[InvMemO.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/InvMemO.lean)。n≥1、p−1=ℓ^n j、p≡1 mod ℓ なので θ(σ)=p^(−e)（Frobenius ε_ℓ=p、ψ(1)=1）。tr W=p^(−e)a、det W=δ（detρ=p^(2e)δ）。2×2 では det(W−I)=1−tr W+det W。従って
    P−det(W−I)=(p−1)[a p^(−e−1)−δ p^(−2)(1+p)].
角括弧内は O、j∈ℕ なので |P−det(W−I)|≤ℓ^(−n)。P∈O。一般の p で P と det(W−I) が完全に等しいという主張ではなく、p≡1 mod ℓ^n による合同。sEulCg の unit u=1 を明示的に確認した。

#### 4. tame 指標への押し出しと全成分に共通な指数

[PushPsi.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/PushPsi.lean)。A=(Z/p)×、c:G→A は原始 p 乗根への作用、ψ_w:G→C（C=Multiplicative(Z/ℓ^n)）。KillsMu p により ker c⊂ker ψ_w。c.range の各剰余類代表 a₀ を選び、a に対し c(σ_a)=a⁻¹a₀ として f(a)=ψ_w(σ_a)。a'=a c(s)⁻¹ は同じ剰余類、c(σ_a')=c(σ_a s) なので f(a')=f(a)ψ_w(s)。f が群準同型または全射である必要はなく、この等変性で足りる。Y_w(s,a,y)=Σ_{t:f(t)=a}Y_t(s,t,y) と置く。c(s)⁻¹ による t の置換と f の等変性で cocycle の添字が ψ_w(s) と κ に移り、円分塔の push とは二重和の交換で可換。有限和で連続性と O 値を保つ。各 t はただ一つの fiber に属すので Σ_a Y_w(s,a,y)=Σ_t Y_t(s,t,y)。

[KatoTameRelationProjected.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/EulerFactorBounds/KatoTameRelationProjected.lean)。cw(x)≠0 の成分だけを有限集合 I とし、各 m_x と共通 c₁ から M=max_I m_x、k=M+c₁ を選ぶ。Y_t=Σ_x cw(x)ℓ^M Y'_x、補正 B_r=Σ_x cw(x)ℓ^(M−m_x)b'_{x,r}。各重みのノルム≤1、ℓ^(M−m_x)ℓ^(m_x+c₁)=ℓ^k。よって特殊化の誤差精度 r を失わず、tame push の全 fiber 和は Pℓ^k Spec(Y)+W(s)B_r−B_r に Cv(r)。Y_t の cocycle・push・連続性・整数性も有限線形和で保存し、上の pushPsi を適用する。S' 外の不分岐性は S⊂S' と Nf.unr から別途供給。これで第16回の k の選択から h4 の局所 Euler 入力までを具体化した。

#### 5. 原典の指数比較（限定的照合）

[Kato, Astérisque 295 (2004), Proposition 8.10, 8.12, §13.3, pp.186, 225](https://www.numdam.org/item/AST_2004__295__117_0/) の公開PDF本文テキストで三項の係数と norm map の仮定を照合。原典の重み k_K=2e+1、特殊化指数 r_K=e+1 を形式的に代入すると k_K−1−2r_K=−2、一次項の指数 −r_K=−e−1。原典の §13.3 では Frobenius 多項式に ℓ⁻¹σ_ℓ⁻¹ を代入してこの係数が出る。ここで原典 ℓ は tame prime（本記録 p）であり、原典 p は係数素数（本記録 ℓ）。原典の双対・複素共役の固有値規約、Galois 作用、コホモロジー群、平滑化および同じ許容データへの同定は別の確認を要する。PDFのページ画像取得はエラーとなり目視未実施、本文テキストによる係数比較に限定する。

**判定。** 射影の零/非零分岐、det/trace の稠密性と scalar 分岐、格子内の精度移送、逆元の合同、Euler 因子の指数と det(W−I) 合同、tame 指標 fiber、全成分の固定指数を再計算した。Chebotarev 稠密性、円分全射、原典での同一対象・全仮定の同定、上流の解析/関数体/局所体の残責務、h4・h5 と Pin7 の統合監査は未完。PLAN のみ更新、章・manifest・規約は不変。同一担当者の再計算と別観点照合。外部 Lean 全再ビルド・第三者独立査読は承認済みの完了条件外。

### 横断監査第29回（2026-12-20）：glue2 における同一許容データと Pin7 の統合

固定版40e56babの [AdmissibleHeckeAlgebraOfGenerated.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/AdmissibleHeckeAlgebraOfGenerated.lean) の glue2 本体を、[SmoothedZetaClassHodgeTateLawStatement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/SmoothedZetaClassHodgeTateLawStatement.lean) の hK4/hK5 の量化順序、[KatoGlobalUnitLawOfSmoothedClasses.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/KatoGlobalUnitLawOfSmoothedClasses.lean) の実引数と照合する。個別の存在命題を独立に選び直して結合していないかを重点的に検査する。

#### 1. 一度選ばれる許容データと同一の Y

hSrc の χg,hkill,hatt,hine から hPsi で ψ、hJ で付値と整合する埋め込み j を選ぶ。hCh の N,χ,θ,α,v,B,cc,c₁,d₁ は同じ g,ψ から得る。ε:Ω→ℂ、hTow の X を一度選択。ψ₀=ι⁻¹∘ψ、cw(x)=ι⁻¹(hatθ(x.val)/2)。hHat が cw の非零性と係数の整性を供給し、hCoef で W の行列成分と cw の有限集合を含む係数環 c00 を選ぶ。hAdm が同じ X,W,N,j,χ,α の pr,cf,χd,lam,κA と、加法性・ℤ_ℓ線形性・整数性・Galois/Hecke/diamond/U 作用・IsLamFR を供給する。hGm の gm も以後固定。

hWn の全成分 x について同じ pr,cf,gm,ψ₀,c₁,d₁ を渡す。c₁,d₁ と 6ℓN の互いに素条件、N と ℓ の互いに素条件、hgm の Γ₁(N) 条件を使用する。hK4 の出力は c₀',m,cf',S',Y,y と IsZWc(hZW), ShCoc(hSh), push,連続性,有限集合局所定数性(hYE),整性(hYO),cf⊂cf'、および ℓ^m y,ℓ^m Y の第二成分について Sys,IwSys2,SpLink。

[ChiFix.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/ChiFix.lean) の χ' は gcd(a,N)=1 なら χd(a)、そうでなければ0。χd の単元上での複素指標との一致と埋め込みの単射性から χ'(ab)=χ'(a)χ'(b)、単元上 χ'(a)^φ(N)=1、mod N 周期性を得る。非単元が一つでもあれば積も非単元なので積公式の両辺0。N=0 の単元条件は a=1 の別分岐、glue2 では N≥5。hFR' は単元上の χ' と χd の等式を IsLamFR の入力に代入、hFR2 は hpdiam を同じ等式で移す。lam を取り直さない。

hK5 の呼出しに hK4 と同一の X,pr,N,cw,c₁,d₁,gm,ψ₀,cf,c₀',Y,j と hZW,hSh,hYE,hYO の第二成分を実際に渡している。hK5 の追加条件 AdmissibleHodgeTateZetaClassParams は N≥5、gm の合同条件、α のノルム1、pr の U 固有値式から供給。d₀=ℓ+1 は gcd(d₀,ℓ)=1、d₀≥2、d₀≡1 mod ℓ。したがって hK5 の出力 hHT は新しい任意の Y ではなく Z₀(r,s,u)=Y(r,s,u)_1−d₀Y(r,s,ud₀)_1 の HTLaw。

#### 2. 4項から8項への平滑化・係数・非零モーメント

hK5 が κ5≠0,v5,m₀,c₂ を返す。hRhs が AvgEq/AvgMF を用いて lam の chiProj の有限和を明示式へ移す。b4=smB、t4=smT とし、β=(b4,−d₀b4)、t=(t4,d₀t4) と連結。任意の指標 ψ' の逆指標について、乗法性から
    Σ_{i<8} β_i ψ'⁻¹(t_i)=(1−d₀ψ'⁻¹(d₀)) Σ_{i<4} b4_i ψ'⁻¹(t4_i).
第二ブロックの各項は −d₀ψ'⁻¹(d₀)b4_iψ'⁻¹(t4_i)。[HtLawCongr.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/HtLawCongr.lean) は RHS の等式を m≥max(m₀,1) で代入するので合同精度を変更しない。hExpl の係数 κ5κAφ(N) は3因子とも非零。ここで hRhs の入力は同じ lam,χ',N,c₁,d₁ である。

hSmNz の元の t4_i は ℓ と互いに素、d₀ もそうなので全 t_i が単元。ψ(d₀)=1 と t の第2ブロックから複素数のモーメント
    Σ_{i<8} ι(β_i)ψ⁻¹(t_i)t_i^e=(1−d₀^(e+1)) Σ_{i<4}ι(b4_i)ψ⁻¹(t4_i)t4_i^e.
元の和 S4≠0 は hSmNz、前因子≠0 は d₀>1,e≥1 より従う。この非零性は同じ係数・点の組に対して hPin に渡される。複素数側の非零を ℓ-adic 単元性と混同しない。

[ExplSmul.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/ExplSmul.lean) は hK4 の m で hExpl を拡大：κ↦ℓ^mκ、o_i↦ℓ^mo_i、|ℓ^m|≤1 より Cg の精度を保持、κ≠0 を保持。hMono で cf⊂cf' に移し、ℓ^m smZ(Y_1)=smZ(ℓ^mY_1) を分配則で確認する。よって hExpl2 の Z は hK4 のスケール済み IwSys2 に対する平滑化と同じ。

#### 3. Sys/IwSys2/SpLink を同時に平滑化する検算

[SmNormNat.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/SmNormNat.lean) の smSys は Z=ℓ^mY_1、y₀=ℓ^m y に適用される。a=1−d₀^(e+1)∈cf'.O として y_sm=a y₀、Z_sm(r,s,u)=Z(r,s,u)−d₀Z(r,s,ud₀)。sm_sys は y の cocycle、整数性、非分岐 coboundary、tame の Y,b,t をすべて a 倍し、Euler 因子 P と unit u およびその合同は変更しない。行列作用と a 倍の可換性から各 coboundary は a 倍されたものと一致。sm_iw の積の添字は単元群が可換なので ud₀κ=uκd₀、push の fiber は u'↦u'd₀ により全単射、還元写像は d₀ の像と可換。整数性は差と整数 d₀ 倍で保存する。

r≥max(n,1)、η(u)=[u]^(−e)ψ₀(u mod ℓ) と置く。第28回の逆元差と d₀≡1 mod ℓ から |η(u)−d₀^eη(ud₀)|≤|ℓ|^n。Σ_uη(ud₀)Z(ud₀)=Σ_uη(u)Z(u) を単元置換で得る。F=sp_η(Z)、F_sm=sp_η(Z_sm) とすると
    a(y₀)_1−F_sm=a((y₀)_1−F)+d₀Σ_u(η(u)−d₀^eη(ud₀))Z(ud₀).
右辺第1項は元の SpLink と |a|≤1、第2項は上の η の合同と |Z|≤1, |d₀|=1、非archimedean有限和評価でいずれも精度 n。閾値は max(r₀,n,1)。従って同じ y_sm,Z_sm で SpLink が得られ、hSys/hIw/hSp の3系統が一致する。係数 a が単元であることは不要。

#### 4. Pin7 の引数と最終出力

ν=nuD W e ψ₀ は ρK の (1,1) 成分が非零ならその成分を取る。hDet と hine の determinant/慣性関係を hρ=ε_ℓ^eχg⁻¹W₁₁ へ代入して慣性上 ρK₁₁=1、従って ν=1。Frobenius σ について hFrob の ε_ℓ,W₁₁ のノルム1、χg の有限位数によるノルム1から |ρK₁₁(σ)|=1、非零なので fallback ではない。これらと hExpl2, hMeasMu, hsumne, 全 t の単元条件を同一の hPin に渡す。

[LawMono.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/FrobeniusHodgeTateLaws/LawMono.lean) の pinOf は hM=meas3 の cO,L,κ,φ,n₀,r₁ と hE=hExpl2 の κ₀,vv,m₀,c₀ を取得し、hCoef により cf' と cO を含む c' を選ぶ。第12回の cg_scale と cg_cases により κ₀/κ の精度損失を閾値 N で処理、m≥max(m₀,N,1) で p²=s²=1 なら p=s または p=−s の2分岐。κ₀/κ≠0、φ⁻¹ と ψ₀ の一致、n₀+r の非零合同が Pin7 の実フィールドに入る。hSm は上記同一 Z,y を平滑化し、hMono で Sys と IwSys2 を cf' から c' へ移す。glue2 の最終出力は c',y_sm,S',ν,chiK ψ₀,Z_sm と Sys,IwSys2,SpLink,Pin7。Pin7 の対象 Z_sm が別の存在証明の Z にすり替わっていないことを hPin/hSm の引数および最終タプルから確認した。

**判定。** 固定版の glue2 における hK4/hK5 の同一許容データ、同一 Y の再利用、平滑化の8項展開、非零モーメント、係数環の包含、スケールと特殊化の可換性、Pin7 の同一 Z への結合を再計算・別観点照合した。Kato の全残責務の完了判定ではない。hAdm/hCh の実供給の全葉、hRhs/Meas3 の解析的原典対応、hK4/hK5 の上流残責務、局所体・関数体の外部原典との完全同定は引き続き残す。特にこの同一データは glue2 内部に限り、後続の Liu v2/Hypothesis 7.9 を含む全証明経路の canonical 同一許容データとは区別する。PLANのみ追記、講義・manifest・規約は不変。同一担当者による計算と別観点照合、第三者独立査読・外部 Lean 全再ビルドは承認済みの完了条件外。

### 横断監査第30回（2026-12-20）：中心拡大の2乗消去と4乗の合同レベル降下

第27回で保留した coprime-level descent を固定版40e56babの [Sl2CentralExtensionCommutatorSq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/Sl2CentralExtensionCommutatorSq.lean)、[ExistsHomToKernelSqCentralExtensionSlTwoZMod.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsHomToKernelSqCentralExtensionSlTwoZMod.lean)、[ClassInvariantDescentCoprimeLevelModPow.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ClassInvariantDescentCoprimeLevelModPow.lean) の実証明から再計算する。ℓ は係数素数、m=ℓ^n>0、p は補助素数で p≥5,p≠ℓ。群の核が有限であるとは仮定しない。

#### 1. transfer と素数冪レベルの交換子

全射 π:E→G、K=ker π⊂Z(E)、G 有限とする。g∈G に対し A=π⁻¹(〈g〉)、e∈E を π(e)=g の持ち上げとする。任意の a∈A は e^i k (k∈K,i∈ℤ) と書けるため A は可換、[E:A]=|G|/ord(g)。x∈K∩[E,E] に対し transfer V:E→A は準同型なので V(x)=1。各剰余類を x が固定し、代表での共役は中心性から x のまま。従って V(x)=x^[E:A]、すなわち x^(|G|/ord(g))=1。Lean の transfer_eq_pow の条件 x^i の任意代表による共役が同じこともここで検算した。有限指数が必要であって E 自体の有限性は不要。

G=SL₂(Z/p^a) (a>0) の mod p 還元は全射。核の元は I+pY と書け、(I+p^(j+1)Y)^p≡I mod p^(j+2)。1次項の係数は p、2次以上は p^(2j+2) の倍数で 2j+2≥j+2。帰納的に核の元の p^(a−1) 乗は I。有限核は p 群、位数 p^k。GL₂(F_p) の列選択は (p²−1)(p²−p) 通り、det の F_p^× への全射より |SL₂(F_p)|=p(p−1)(p+1)。従って |G|=p^(k+1)(p−1)(p+1)。

F_p^× の生成元 u から diag(u,u⁻¹) は位数 p−1。F_(p²)^× の生成元 v から ζ=v^(p−1) は位数 p+1、Norm(ζ)=ζ^(p+1)=1。F_p 上の2次元空間への左乗算 L_ζ は det=Norm=1、L_ζ^j=I iff ζ^j=1 なので SL₂(F_p) 内の位数 p+1 の元となる。両者を G に持ち上げると位数はそれぞれ p−1,p+1 の倍数。transfer の結論から ord(x)(p−1)| |G|、ord(x)(p+1)| |G|。x^m=1 より ord(x) は ℓ 冪で p と互いに素なので、整数の整除消去により ord(x)|p+1 および ord(x)|p−1。差2を取れば ord(x)|2、x²=1。a=0 の G は自明、A=E の transfer で x=1。ℓ が奇素数の場合には ord(x)|2 と ord(x)|ℓ^n から x=1 まで言えるが、原版は一般に x²=1 を使う。

#### 2. CRT による一般レベルと核への平方準同型

[ExistsHomToKernelSqCentralExtensionSlTwoZMod.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsHomToKernelSqCentralExtensionSlTwoZMod.lean)。M>0,gcd(M,6ℓ)=1 とする。SL₂(Z/M) は完全群：D=diag(2,2⁻¹)、U(t)=[[1,t],[0,1]] とすれば [D,U(t)]=U(3t)、t=3⁻¹ で T=U(1) は交換子。S=[[0,−1],[1,0]]=T⁻¹(S⁻¹T⁻¹S)T⁻¹（行列積で確認）、交換子部分群の正規性から S も属す。SL₂(Z) の S,T 生成と mod M 全射により全体を得る。M=1 の群は自明。

互いに素な M₁,M₂ について CRT は成分ごとの det=1 と両還元の単射性を保つので G=G₁×G₂。E_i を G_i の逆像、π_i:E_i→G_i とする。y∈E₁,z∈E₂ なら [y,z]∈K⊂Z(E)。固定 z に対する y↦[y,z] は [yy',z]=y[y',z]y⁻¹[y,z]=[y,z][y',z] により中心への準同型。K 上自明なので完全群 G₁ を経由して自明。従って E₁,E₂ は可換し E₁×E₂→E の積写像は全射（第1成分を持ち上げて残差を第2成分へ）。交換子部分群の像も全射。x∈K∩[E,E] を y z (y∈[E₁,E₁],z∈[E₂,E₂]) と分解すると射影の2成分から y,z は各 π_i の核に属す。帰納仮定で y²=z²=1、可換性から x²=1。素数冪と M=1 の基底から任意の M に成立。

G が完全群なので各 e∈E を e=a_e c_e (a_e∈K,c_e∈[E,E]) と分解できる。[E,E] の π 像が [G,G]=G だからである。別分解 e=b d に対し b⁻¹a_e=d c_e⁻¹∈K∩[E,E]、中心性と2乗消去から a_e²=b²。ψ(e)=a_e² は分解によらず K 値。ef=(a_e a_f)(c_e c_f) より ψ(ef)=a_e²a_f²、ψ(x)=x² (x∈K) は分解 x=x·1 から従う。この ψ が次節の semidirect product に渡る。

#### 3. 1-cocycle の降下と2回目の平方

[ClassInvariantDescentCoprimeLevelModPow.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ClassInvariantDescentCoprimeLevelModPow.lean) の exists_cocycle。Q が可換群 A に左作用 φ を持ち、φ_q(f)=f g_q^m、m-torsion 上の作用が自明とする。E={(g,q)∈A⋊Q:φ_q(f)=f g^m}。積 (g,q)(h,r)=(gφ_q(h),qr) が条件を保つのは φ_qφ_r(f)=φ_q(f)φ_q(h)^m=f(gφ_q(h))^m。逆元も同様に φ_q⁻¹ を等式へ適用して条件を保つ。E→Q は g_q の存在で全射、核は {(g,1):g^m=1}、m-torsion の作用が自明なので中心。前節の ψ を適用し、χ(e) を ψ(e) の A 成分と置く。χ は準同型、χ(e)^m=1、χ(g,1)=g²。

C(g,q)=g²χ(g,q)⁻¹ とすると C(ee')=C(e)φ_q(C(e'))（χ(e') は m-torsion なので φ_q 固定）。核で C=1、同じ q を持つ元の差は核なので C は c(q) へ降下。c(qr)=c(q)φ_q(c(r))、φ_q(f²)=f²c(q)^m。ここが1回目の2乗。

exists_invariant の右作用 τ(qr)=τ(r)∘τ(q) に対して φ_q=τ(q⁻¹)。b(q)=c(q⁻¹)² と置くと b(qr)=b(r)τ(r)(b(q))。τ(q)=id ⇒ q²=1 という追加仮定から c(q⁻¹)c(q⁻¹)=c(1)=1、従って b は作用の核で1。[ExistsUnitOfCocycleRightActionCharZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsUnitOfCocycleRightActionCharZero.lean) は F_B(z)=Σ_q b(q)⁻¹τ(q)(z) を作る。τ(r)(b(q)⁻¹)=b(r)b(qr)⁻¹ と右剰余の置換 q↦qr から τ(r)F_B(z)=b(r)F_B(z)。異なる体準同型の線形独立性を用い、恒等作用に対応する係数は作用の核の位数（b=1）で標数0より非零。従ってある z で h=F_B(z)≠0、τ(q)(h)=b(q)h。φ の cocycle 式を q⁻¹ に適用して τ(q)(f²)=f²c(q⁻¹)^m、両辺平方して τ(q)(f⁴)=f⁴b(q)^m。よって τ(q)(f⁴h^(−m))=f⁴h^(−m)。これが2回目の2乗であり、原版が h⁻¹ を返す符号とも一致。作用の忠実性を仮定せず、核で b=1 を確認している。

#### 4. 合同部分群の作用への適用と仮定の供給

[SpecialLinearGroupIntMapZmodSurjective.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/SpecialLinearGroupIntMapZmodSurjective.lean) は [ExistsIsSymplecticBasisToMatrixOffDiagDvd.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsIsSymplecticBasisToMatrixOffDiagDvd.lean) の specialLinearGroup_map_zmod_surjective を呼ぶ。2×2 の場合を具体化する。R=Z/M (M>1)、行列 A=[[a,b],[c,d]]、ad−bc=1。各素因子 p|M で a,c の少なくとも一方は非零なので t_p を a+t_pc≠0 mod p となるよう選べる（a≠0 なら0、a=0 なら1）。CRT で t を選ぶと a'=a+tc は R の単元。左から U(t) を掛け、その後 L((1−c)/a')、U(1−a') を掛けると第1列は順に (a',c),(a',1),(1,1)。さらに L(−1) により (1,0)。det=1 より下右=1、行列は上三角 unipotent U(b')。各 elementary matrix は成分を整数に持ち上げれば det=1、逆積により A が持ち上がる。原版の有限極大スペクトル、単元corner、block分解による一般次元の証明の2次元の場合に対応。M=1 は自明、M=0 は ZMod 0=ℤ。

Ma,Mb>0,6ℓ|Ma,gcd(Ma,Mb)=1 とし f と全補正 g_γ が level MaMb、γ∈Γ(Ma)。上記全射と CRT で q∈SL₂(Z/Mb) を (I,q) mod MaMb に持ち上げる s(q)∈Γ(Ma)。同一還元を持つ2元の差 s(q)γ⁻¹∈Γ(Ma)∩Γ(Mb)=Γ(MaMb) は level field F を固定。よって τ_q=sl(s(q))|F は右作用として定義でき、f の不変性 mod m powers が引き継がれる。m 乗根の1は代数閉な定数体 Ω に属するため Ω 線形な sl により固定。

[JTranslatesLevelAndScalarMod.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/JTranslatesLevelAndScalarMod.lean) の lev_and_scalar。G₁=diag(Mb,1)、G₂=diag(1,Mb)、G₃=[[1,1],[0,Mb]] の j translate は level Mb（従って MaMb）。γ=[[a,b],[c,d]]∈Γ(Mb) なら各 G_i γ G_i⁻¹ の成分は整数、det=1 なので j の不変性から translate を固定。具体的に G₁ では c/Mb、G₂ では b/Mb、G₃ では (b+d−a−c)/Mb が整数。逆に translate を固定すると G_iγ=λ_iσ_iG_i、σ_i∈SL₂(Z),λ_i∈Q^× となる j-stabilizer 入力を使い、det の比較から λ_i²=1。第1、第2の成分から Mb|c,b、第3の上段2成分の差から Mb|(b+d−a−c)。従って mod Mb で γ は scalar aI、a²=1。τ(q)=id なら3 translate を固定するから q²=I。これが3節の作用の核の条件。以上で exists_invariant を適用し、f⁴h^m が Γ(Ma) 不変となる。第27回のその後の prime-to-ℓ orbit product と結合する。

**判定。** 中心拡大の2乗補正、transfer の有限指数、split/non-split torus、CRT による合成、平方 cocycle と非忠実右作用に対する Hilbert 90、2×2 還元全射、j translate の行列成分と最終4乗降下を再計算した。第27回の4乗補正の内部保留を解消する。j-stabilizer の解析的供給、関数体の同定、全外部原典との対応は引き続き残る。Kato 全体・Pin7全経路の完了とは判定しない。PLANのみ追記、講義・manifest・規約は不変。同一担当者による再計算と別観点照合、第三者独立査読と外部Lean全再ビルドは承認済みの完了条件外。

### 横断監査第31回（2026-12-20）：ULim の核と有限生成逆極限の構成

固定版40e56bab。第7回までのパッチング供給の監査を補い、[UltraDefs.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/UltraDefs.lean)、[Imports.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/Imports.lean)、[ULimKer.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ULimKer.lean)、[ULimTrans.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ULimTrans.lean)、[TowerFin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/TowerFin.lean)、[TowerCompl.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/TowerCompl.lean) の本体を再計算する。以下 R は可換環、F は自然数上のフィルターで F≤atTop、M_N は R 加群、I_j は降下するイデアル列。F の順序は F における eventually が atTop の eventually を含む向き。有限生成と有限集合、自由加群と有限生成加群を区別する。

#### 1. ULim の定義と対角精度

uNull は直積 Π_N M_N のうち各 j について F-eventually p_N∈I_jM_N となる列。各固定 j で二つの eventually の共通部分を取れば和について閉じ、スカラー倍も閉じるので部分加群。ULim はこの部分加群で割った商であって通常の逆極限とは別物。商写像 [p] は全射、[p]=0 iff ∀j ∀^F N, p_N∈I_jM_N。I_j⊂I'_j と各 N の R 線形写像 f_N があれば f_N(I_jM_N)⊂I'_jM'_N なので成分写像は商へ降りる。I_j=0 の UProd では eventually p_N=0 が零判定。pure i₀ の場合だけ評価 p↦p_i₀ が直接同型となる。

exists_diag：∀j ∀^F N P(j,N) とする。固定 j について有限集合 {0,…,j} の共通部分を取ると ∀^F N ∀i≤j P(i,N)。ν(N)=max{t≤N:∀i≤t P(i,N)}（空集合のとき0）と定義する。固定 j に対して N≥j と上の有限共通部分が eventually 成立するので ν(N)≥j が eventually 成立。P(0,N) も eventually 成立するので非空の枝で最大元の性質から全 i≤ν(N) の P(i,N) が成り立つ。従って ν→∞ と増加精度での条件が同時に得られる。ν が単調である必要はなく、無限個の eventually を一度に交差させてはいない。

#### 2. 有限生成イデアルとの交換と遷移核

a=(g₁,…,g_t) を固定の有限生成イデアルとする。任意の加群 M で aM の元は Σ_i g_i q_i と書ける。実際、一般の生成項 r x（r=Σ_i g_i b_i）を Σ_i g_i(b_i x) とし、有限和を各 i で集める。ULimKer の結論は
    [p]∈a ULim(F,I,M) ⇔ ∀j ∀^F N, p_N∈(a+I_j)M_N.
順方向は [p]=Σ_i g_i[q_i] の代表を取れば p_N−Σ_i g_i q_{i,N}∈I_jM_N が eventually。逆方向は P(j,N) を右辺の条件に取り、ν(N) の精度で p_N=y_N+z_N、y_N=Σ_i g_i q_{i,N}∈aM_N、z_N∈I_{ν(N)}M_N と分解する（条件が成立しない N では q=0 を選ぶ）。固定 j で ν(N)≥j と分解条件が eventually なので z_N∈I_jM_N。従って [p]=Σ_i g_i[q_i]。生成元が N に依存する無限集合ではこの有限和による証明は使えない。

b⊂a、U_b=ULim(F,b+I_j,M)、U_a=ULim(F,a+I_j,M) とする。代表を変えずに送る q:U_b→U_a は全射。a+(b+I_j)=a+I_j なので q([p])=0 iff [p]∈aU_b。さらに a+(a+I_j)=a+I_j から aU_a=0。これを a=Y^k,b=Y^(k+1)（Y=(y_s)、添字集合有限）で使用すると、遷移 U_(k+1)→U_k の核は Y^k U_(k+1)、Y^k U_k=0。I_j=m^j であり j と k は別の精度。

#### 3. 完備環上の逆極限の有限生成性

TowerFin の仮定は R が a-adically complete、π_k:P_(k+1)→P_k が全射、ker π_k=a^kP_(k+1)、a^kP_k=0、P_1 が有限生成。k=0 では a^0=R より P_0=0。P_1 の r 個の生成元から E=R^r→P_1 を全射とし、E の自由性で順に π_k に沿って持ち上げる。ψ_k:E→P_k が互換になる。各 ψ_(k+1) の像 S は、ψ_k の全射性から P_(k+1)=S+a^kP_(k+1)⊂S+aP_(k+1)（k≥1）。P=S+aP なら P=S+a^iP を i について帰納（aS⊂S）。a^(k+1)P=0 なので S=P。従って全 ψ_k は全射。通常の Nakayama の補題の Jacobson radical 条件を暗黙に追加せず、冪零性で消去している。

K_k=ker ψ_k とおく。互換性で K_(k+1)⊂K_k、a^kE⊂K_k。v∈K_k なら ψ_(k+1)(v)∈a^kP_(k+1)=ψ_(k+1)(a^kE)（全射性による）。従って v=g+h、g∈a^kE,h∈K_(k+1)。ゆえに K_k=a^kE+K_(k+1)（逆包含も明らかな二包含から確認）。M=lim← P_k を互換列の部分加群とし、φ:E→M、v↦(ψ_k(v)) を作る。m=(m_k)∈M に対し ψ_0(s_0)=m_0=0 として s_0=0。ψ_n(s_n)=m_n のとき ψ_(n+1)(t)=m_(n+1) を選ぶと t−s_n∈K_n。上の分解で t−s_n=g+h として s_(n+1)=s_n+g。よって ψ_(n+1)(s_(n+1))=m_(n+1)、s_(n+1)−s_n∈a^nE。n≤m なら差は a^nE に入り Cauchy。有限自由 E は各座標の完備性から precomplete（a^nE は全座標が a^n に属す部分加群）。lim s_n=s を取ると s_n−s∈a^nE⊂K_n、全 n で ψ_n(s)=m_n。φ は全射、M は有限生成。M が自由とはまだ言えない。

#### 4. 逆極限の射影核を正確に同定

q_k:M→P_k は座標射影、q_kφ=ψ_k なので全射。a^kP_k=0 より a^kM⊂ker q_k。逆向きは tf_key を使う。q_k(x)=0、φ(v)=x とすれば v∈K_k。v=w₀ とし w_j∈K_(k+j) を z_j+w_(j+1)、z_j∈a^(k+j)E と分解。v−Σ_{i<j}z_i=w_j。部分和 S_j の差は a^jE に入る（k≥0 から a^(k+i)⊂a^i）。完備性で z を S_j−z∈a^jE となるよう選ぶ。特に S_k∈a^kE と S_k−z∈a^kE より z∈a^kE。各 n について v−z=w_n+(S_n−z)∈K_n（w_n∈K_(k+n)⊂K_n、a^nE⊂K_n）。従って φ(v−z)=0、x=φ(z)∈a^kM。結論 ker q_k=a^kM。全 q_k(x)=0 なら互換列の全成分0なので x=0。特に ∩_k a^kM=0。一般の有限生成加群の完備性を無条件に仮定せず E の具体的な持ち上げで核を確認した。

#### 5. 元の環が完備でない場合

TowerCompl で a は有限生成、A=AdicCompletion_a R、a_A=aA。a^kP_k=0 から P_k は R/a^k 加群、評価 A→R/a^k を通して A 加群。A の元 s について、mod a^(k+1) の代表 r∈R は mod a^k の代表にもなるため π_k(sx)=π_k(rx)=rπ_k(x)=sπ_k(x)。元の R 線形遷移は A 線形でもある。R からのスカラー制限と A の作用の整合は評価の乗法性で従う。任意の A 加群 N について a_A^kN=a^kN（(aA)^k=a^kA、(ra)x=r(ax) による有限和の両包含）。従って核と冪零条件は A 上に移り、P_1 の R 生成元は A 生成元でもある。a の有限生成性から A が a_A-adically complete という Mathlib の AdicCompletion.isAdicComplete_self を使用して4節の定理を適用。得た M は A 上有限生成、R 上の射影核も a^kM と同定できる。R 上での有限生成性は結論に含まれない。

**判定。** ULim の商・零判定、有限精度の対角選択、有限生成イデアルと商の交換、遷移の全射性と核、TowerFin の自由加群からの持ち上げ・Cauchy 列・射影核、TowerCompl のスカラー拡大を再計算し、別観点で量化順・添字・有限性を照合した。AdicCompletion.isAdicComplete_self 等の Mathlib 基礎定理は入力として区別する。次は Patched の局所化・準正則列・近似消滅と同一加群への接続を扱う。Kisin/Thorne 原典との全同定、変形環と自由性の供給は残る。PLANのみ追記、講義・manifest・規約は変更しない。同一担当者の再計算・再読であり、第三者独立査読・外部Lean全再ビルドは承認済みの完了条件外。

### 横断監査第32回（2026-12-20）：局所化したパッチ加群・準正則列・近似消滅

固定版40e56bab。第31回の ULim と逆極限を [Patched.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/Patched.lean) の実構成に接続する。R は可換環、Y=(y_s) は有限生成イデアル、m は精度のイデアル、f∈R、S=R[1/f]、𝔶=YS、BB=AdicCompletion_𝔶 S とする。U_k=ULim(F,Y^k+m^j,M_N)（j を精度の変数とする）。P_k=S⊗_R U_k。記号 Y をイデアルに限定し、原版の localized module の引数 Y は以下 L と記す。

#### 1. テンソル積と遷移の核

第31回から U_(k+1)→U_k は全射、核 Y^kU_(k+1)、Y^kU_k=0。一般に t:X→X' が全射で ker t=aX、aX'=0 なら右完全性により S⊗_R ker t→S⊗_R X→S⊗_R X'→0 が完全。ker(t_S) は左の像。x=Σ_i r_i x_i∈aX (r_i∈a) に対して s⊗x=Σ_i image(r_i)(s⊗x_i)∈aS·(S⊗X)。テンソルの有限和で全ての核がこの部分加群に入る。逆向きは a が X' を零化するから各純テンソル上 image(r)(s⊗x')=s⊗(rx')=0、従って aS も全体を零化する。よって ker(t_S)=(aS)(S⊗X)。平坦性による左端の単射を余分に必要としない（S は実際に局所化なので平坦）。(Y^k)S=(YS)^k により P_(k+1)→P_k は全射、核 𝔶^k P_(k+1)、𝔶^k P_k=0。

g:U_1→L が f に関する局所化写像で L は S 上有限生成なら、局所化の普遍性から P_1≃_S L。第31回の TowerCompl を S,𝔶,P_k に適用して MM と全射 q_k:MM→P_k、ker q_k=𝔶^kMM、∩ker q_k=0、BB 上の有限生成性を得る。q=e₁∘q₁:MM→L（e₁ は上の同型）なので ker q=𝔶MM。これは一度構成した MM に対する結論である。

#### 2. 冪級数の有限商から QRegAt へ

[QRegPS.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/QRegPS.lean) と [MemSpanVariable.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/MemSpanVariable.lean)。Λ を可換環、σ を有限集合、A=Λ[[X_s:s∈σ]]、J=(X_s)、I⊂Λ とする。定数項0の級数 g の非零次数の各モノミアル X^α について α_i>0 の一つの i を選び、その係数を h_i の X^(α−e_i) に配分すれば g=Σ_i X_i h_i。添字集合 σ が有限なので有限和で J に属す。J^(a+1) の元は次数≤a の係数が零（積の Cauchy 和の次数加法性、有限和）。I A の元の各係数は I に属す（係数を Λ/I へ写す環準同型で消える）。

Σ_{|β|=a} X^β c_β ∈ J^(a+1)+IA とする。次数 a の α 係数を取ると、β≤α かつ |β|=|α| なら β=α なので左は c_α の定数項に等しい。右の J^(a+1) 部分は0、IA 部分は I。従って c_α−C(constantCoeff c_α)∈J、C(constantCoeff c_α)∈IA、すなわち c_α∈J+IA。これが QRegAt(A,X,IA,a)。

[QuotientRegularAtOfQuotientFreeOverPowerSeries.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/QuotientRegularAtOfQuotientFreeOverPowerSeries.lean) では s:A→R、y_s=s(X_s)、m=(m_Λ)R、K=Y^(a+1)+m^j とする。M/KM≃(A/(J^(a+1)+m_Λ^j A))^r の加法同型が A 作用と整合するという入力を使う。c_β の像の i 座標を t_(β,i)∈A へ持ち上げる。元の関係式 Σ y^β c_β∈KM を商へ写せば各 i で Σ X^β t_(β,i)∈J^(a+1)+m_Λ^j A。上の係数比較から t_(α,i)∈J+m_Λ^j A。標準基底の逆像 m_i∈M を持ち上げると c_α−Σ_i s(t_(α,i))m_i∈KM。K⊂Y+m^j かつ各 s(t_(α,i))∈Y+m^j なので c_α∈(Y+m^j)M。ここで M 自体の R 自由性は不要、商の A 作用と有限自由性を使う。

#### 3. 準正則性の ULim・局所化・逆極限への移送

[QRegLim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/QRegLim.lean)。a<k とし、U_k 上の関係 Σ_{|β|=a} y^β c_β∈Y^(a+1)U_k を取る。各 c_β の列代表 p_(β,N) を選ぶ。第31回の有限生成イデアルの判定により、各 j で eventually Σ y^β p_(β,N)∈(Y^(a+1)+Y^k+m^j)M_N=(Y^(a+1)+m^j)M_N（a+1≤k）。仮定の QRegAt(M_N,y,m^j,a) と同時に成立する添字集合で p_(α,N)∈(Y+m^j)M_N。Y+Y^k=Y（k≥1）と同じ判定から c_α∈YU_k。よって QRegAt(U_k,y,0,a)。

[QRegScal.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/QRegScal.lean)。局所化 i:M→T⁻¹M について有限個の係数 c'_β の共通分母 s∈T を取って i(c_β)=s c'_β。関係式 Σ y^β c'_β∈K T⁻¹M（K=Y^(a+1)+J）を s 倍して i(z)∈K T⁻¹M, z=Σ y^β c_β。有限和による K T⁻¹M の表示から別の分母 t₀ を払い t₀i(z)=i(w), w∈KM。同じ像の等式から u∈T が存在し u(t₀z−w)=0。t=ut₀ として tz∈KM。QRegAt(M,y,J,a) を t c_β に適用すると t c_α∈(Y+J)M。像を取り ts c'_α∈(Y+J)T⁻¹M、ts は局所化で可逆だから c'_α∈(Y+J)T⁻¹M。i の単射性を仮定して分母を消してはいない。R→S のスカラー拡大に関しても、拡大イデアルの作用 (KS)P=KP と単項式の環準同型による像の一致から QRegAt の表現が等価。従って P_k 上 QRegAt(P_k,image(y),0,a)。

[QRegTower.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/QRegTower.lean)。MM 上の次数 a の関係が 𝔶^(a+1)MM に入るなら q_(a+1) で0になる。P_(a+1) の QRegAt を適用すると各 q_(a+1)(c_α)∈𝔶P_(a+1)。q_(a+1) が全射なので c_α∈𝔶MM+ker q_(a+1)=𝔶MM+𝔶^(a+1)MM=𝔶MM。全 a について成立するので準正則列。さらに S→BB の上のスカラー移送で BB 上の準正則性も同じ MM に成立する。a=0 の場合も k=a+1=1 で処理できる。通常の正則列・非零性・Cohen–Macaulay 性を追加で主張していない。

#### 4. 近似消滅を実消滅へ移す指数の量化

[ULimScal.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ULimScal.lean) の零判定から、r∈R について ∀k ∃e_k ∀j ∀^F N ∀x∈M_N, f^(e_k)r x∈(Y^k+m^j)M_N なら f^(e_k)r が U_k を零化。テンソルに移し f が S で単元なので r が P_k を零化する。q_k(rx)=r q_k(x)=0 が全 k に成立、分離性から rx=0 in MM。e_k は k に依存できるが j より先に選ぶ必要がある。

[ExistsPowMaximalIdealSmulFiniteEqZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/ExistsPowMaximalIdealSmulFiniteEqZero.lean)、[FiniteModuleMaximalIdealAnnihilation.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/FiniteModuleMaximalIdealAnnihilation.lean)。Λ は Noetherian 局所環、有限剰余体、X は Λ 上有限生成、Λ→R の作用が整合、R は局所環。X/(Y+m^j)X は X/m_Λ^jX の商なので有限集合（m_Λ^i/m_Λ^(i+1) の有限生成剰余体ベクトル空間を順に用いる）。有限 R 加群 Q の降鎖 m_R^i Q は停止し L=m_R L となる。L は有限集合なので有限生成、Nakayama（m_R は Jacobson radical）から L=0。従って固定 j について m_R^c Q=0 となる c が存在。有限商の φψ=f id より a∈m_R^c, x∈M_N/(Y+m^j)M_N に対し fa x=φ(aψx)=0。従って f m_R^c M_N⊂(Y+m^j)M_N eventually。

[SmulPowLeOfStep.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/SmulPowLeOfStep.lean)。B=(f)m_R^c とすると B M_N⊂(Y+m^j)M_N から帰納で B^kM_N⊂(Y^k+m^j)M_N： (Y^k+m^j)(Y+m^j)⊂Y^(k+1)+m^j、各イデアル作用が可換。従って各 k,j について f^k m_R^(ck) M_N⊂(Y^k+m^j)M_N。c は j 依存、k 依存も許されるが f の指数は k に固定される。k=0 は Y^0=R で自明。

[PmodEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PmodEx.lean) の hnil：ii=(Gs)、ある e について各 r∈Gs と任意精度 c' で eventually a_N M_N=0, (fr)^e−a_N∈m_R^(c')。固定 k,j に上の ck を c' として選び f^k(fr)^e x=f^k((fr)^e−a_N)x∈(Y^k+m^j)M_N。4節冒頭を r'=(fr)^e に適用（e_k=k）すれば (fr)^e MM=0。S 上の単元 f^e を消去し r^e MM=0、BB の作用とも整合するので r∈comap_R(rad Ann_BB MM)。生成元全部について成り立つから ii⊂comap_R(rad Ann_BB MM)。ii⊂Ann や任意の r に同じ e が成り立つことまでは結論していない。

#### 5. 特殊化 fiber の同定

[YCplMemOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/YCplMemOf.lean) は BB→S/𝔶^n の評価核が 𝔶^n BB であることを有限生成イデアルの完備化定理から得る。従って S/𝔶≃BB/𝔶BB：全射は各評価の代表、単射は s の像の評価が s mod 𝔶 であること。IsYCpl の dense は b∈BB の mod 𝔶^n の代表 s=r/f^k を選んで f^k b−r∈Y^nBB、strict は r の像が Y^nBB に属せば r/1∈Y^nS からある k で f^k r∈Y^n を得る局所化の整除判定。Noetherian 性は R の Noetherian 性から局所化と完備化の定理を利用する。

[FibEquiv.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/FibEquiv.lean) で y_s X=0 なら YX=0。純テンソル b⊗x に対し image(y_s)b⊗x=b⊗y_s x=0 なので YBB と YS が対応テンソルを零化。S⊗X→BB⊗X は S/𝔶≃BB/𝔶BB を通して同型：任意の b の代表 s を選べば b⊗x=s⊗x、代表の差は 𝔶 に入るので逆写像は選択に依存せず、加法性・R バランスも代表の差を同様に消去して従う。q:MM→S⊗X の核は 𝔶MM=𝔶BB·MM。合成 φ:MM→BB⊗X は BB 線形：b≡s mod 𝔶BB とすれば b m−s m∈ker q、対象側も 𝔶BB が零化するので φ(bm)=bφ(m)。全射と核から MM/(YBB)MM≃_BB BB⊗_R X。hqr' と hnil' も同じ MM を使う。これは PMod の fin,qr,fib,nil をまとめて供給する内部構成。

**判定。** Patched の全本体の主要代数計算（遷移核、局所化、QRegAt、完備化、近似消滅、fiber）および PmodEx の接続を第31回と合わせ再構成した。有限商からの二方向写像の具体的供給、X の自由性・変形環の表現可能性、annihilator の生成関係、chainAbs/galOut への接続を次の責務とする。局所化・完備化の基礎定理は入力であり外部原典の完全同定ではない。PLANのみ追記、講義・manifest・規約は不変。同一担当者の再計算と別観点照合、第三者独立査読と外部Lean全再ビルドは承認済みの完了条件外。


### 第33回横断監査（有限レベルの自由性・二方向写像・極限対の供給）

固定ソース版は第31・32回と同じ 40e56bab。今回の範囲は pmodEx に入力する有限レベルの自由商・二方向写像・極限対の供給。環 W.R を R、係数環 abelian₂ O Unit D を Λ、Sinf を A=Λ[[Y_s]]、構造写像 m.s を s、有限レベル MN m N を M_N、基準加群 X0 m を X と書く。Λ は係数環の意味で用い、原コードの Lim T と混同しない。Y は変数生成イデアル、K_{k,j}=Y^k+m_Λ^j A（後項は定数係数からの拡大）。

#### 1. 自由加群の有限商と補助素点の指数

[FreeNQuot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/FreeNQuot.lean)、[FreeModuleQuotient.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/FreeModuleQuotient.lean)。有限レベルで M_N≃(A/I_N)^c が s を通した A 作用と両立する加法同型として与えられる。I_N⊂K とする。成分ごとの A/I_N→A/K を合成した写像 F は全射。各成分が零なら x の像の成分を t_i∈K で持ち上げ、x=Σ_i s(t_i)e_i（e_i は標準基底の逆像）なので x∈K R·M_N。逆は s(K) が F の像を零化し、任意の R 倍は作用の可換性で移せるため K R·M_N⊂ker F。従って M_N/(K R)M_N≃(A/K)^c。階数 c はレベル依存可、c=0 も空和で成立。R 上の自由性を結論しない。

有限レベルの群環関係 I_N=delIdeal の各生成元は (1+Y_s)^(ℓ^a)−1、a≥N。N≥j+k なら a≥j、k≤a−j≤ℓ^(a−j)。展開の次数 t≥k の項は Y_s^k で割れる。1≤t<k の場合、t<ℓ^(a−j) から v_ℓ(t)<a−j。t·binom(ℓ^a,t)=ℓ^a binom(ℓ^a−1,t−1) より v_ℓ(binom(ℓ^a,t))≥a−v_ℓ(t)≥j。従って低次数係数は ℓ^j の倍数。ℓ∈m_Λ は定数係数から O の剰余体へ送ると0になることから従う。各生成元が K_{k,j} に入り I_N⊂K_{k,j}。j=0 または k=0 は K=A。原コード freeN_le は one_add_pow_sub_one_mem を使い、freeN は U_le により eventually N≥j+k を供給、m.specializationMap_comp_universalSection で s の作用を有限レベルの作用と一致させる。以上で第32回の自由商仮定の具体的供給を確認。

#### 2. 固定基準加群と環写像の整合

[RmapsEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/RmapsEx.lean)、[SinfExt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/SinfExt.lean)、[TupNOfRep.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/TupNOfRep.lean)、[TupMap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/TupMap.lean)。Tup は残余条件と連続性を持つ群 determinant law、局所指標、変数 s,U,y を束ねる。RRObj の普遍性を入力として ρ_N:R→R_N と π:R→Spo を構成する。SinfExt は内側の係数変数と外側の Taylor–Wiles 変数について二回の完備局所環への評価を行う。内側の重み変数 cψ(γ)−1 が極大イデアルに属す条件、U の残余条件、外側の変数の条件を使用する。各組の変数の値が一致すれば完備性と普遍性で写像が一致するので、ρ_N∘s=s_N と π∘s=(B→Spo)∘lam∘constantCoeff。後者は特に y_sX=0 を保証する。TupMap は剰余写像の可換性から極大イデアルとその冪を保存して連続性を移す。TupNOfRep の残余指標は Adapted による H 上の自明性を使用する。RRObj そのものの存在は今回証明済みとしない。

[ChiRes.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/ChiRes.lean)、[SpoCo.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/SpoCo.lean)、[SplittingAlgebraNontrivialFreeGenerated.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/SplittingAlgebraNontrivialFreeGenerated.lean)、[PatchedModuleFreeFiniteOverIwasawaAlgebra.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PatchedModuleFreeFiniteOverIwasawaAlgebra.lean)。残余 diagonal representation の determinant は ∏_i(T−u_i)。指定した残余根順序への評価が通常の分裂代数から剰余体への全射を与え、その極大イデアルでの局所因子を選ぶ。根と指定残余代表との差を完備局所環で評価して形式的分裂代数との写像を構成し、逆方向は根の普遍性と局所化、合成は根または変数上の一致で同定する。通常の分裂代数の有限自由基底・有限代数の局所因子の供給は参照定理として残す。Spo が B 上有限自由、基準 M が Λ 上有限自由、Λ 作用が lam 経由なら X=Spo⊗_B M は Spo の B 基底から有限個の M の直和として Λ 上有限自由となる。R 上自由とは言わない。第32回の特殊化基準 X はここで得た同一の X0。

#### 3. 分裂代数の合同を加群商の同型へ移す

[PiCong.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PiCong.lean)、[RrExt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/RrExt.lean)、[LamEqOfKer.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/LamEqOfKer.lean)。精度 e を固定。群 determinant の連続性から選ぶ開正規部分群 V について g_N と g の差が V に入れば各 characteristic polynomial 係数が m_B^e modulo で一致する。LamEqOfKer では群環で g−g' を g(h−1) と表示し、h−1 が determinant kernel に入ることから係数不変性を使う。任意の群環元では有限和を取る。極限の補助素点条件 T.ph_lim と Λ.p_lim により eventually 成立する。分裂多項式 P,P_N の定義係数の差が m_B^e に入るため、形式冪級数環 C における両方の分裂イデアル I,I_N は I+m_B^eC=I_N+m_B^eC を満たす。共通商への π と θ_Nρ_N の合成は RRObj の一意性（determinant law の各係数、指標、s,U,y の一致）で同じ。従って a∈R の像の任意の代表 z,z'∈C の差は I+m_B^eC。共通商が零環なら差の所属は自明。開正規部分群の存在および determinant law の ext 自体は参照入力。

[SpCong.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/SpCong.lean)。B 加群 M と a⊂B、b=m_B^e について bM⊂aM とする。C→S=C/I と C→S'=C/I_N は全射。Q=(S⊗_B M)/a(S⊗M)、Q' も同様。テンソルの右完全性により Q≃(C⊗_B(M/aM))/I(C⊗(M/aM))、Q' は I_N に置換した式。bC は C⊗(M/aM) を零化するから I(C⊗(M/aM))=I_N(C⊗(M/aM))。この等式から同じ代表を送る加法同型 κ:Q→Q' を得る。κ は C 作用を保存し、I+bC は Q,Q' の両方を零化する。従って π(a_R),θ_Nρ_N(a_R) の代表が z,z' で異なっても差が I+bC なら κ(π(a_R)x)=θ_Nρ_N(a_R)κ(x)。これが R 線形性。元の分裂代数そのものの同型を要求していない。

#### 4. 有限商で両合成を固定 f 倍にする

[FoCong.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/FoCong.lean)、[EventuallyExistsPatchedModuleQuotientMaps.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/EventuallyExistsPatchedModuleQuotientMaps.lean)。j を固定し、a=(m_Λ^j)B と置く。M は Λ 上有限生成で剰余体有限、従って M/aM は有限集合。降鎖 m_B^e(M/aM) の停止点に Nakayama を適用してある e で零、すなわち m_B^e M⊂aM。e は j に依存するが N より先に選ぶ。第3節の eventually と N≥j の共通部分で作業する。固定 f=fo W=fEl(1,U)、f_N=fEl(T.Nq N,U) とすると各補助素点ノルムが1 modulo ℓ^N なので多項式評価の合同から f−f_N=ℓ^j c∈R、かつ ρ_N(f_N)=有限レベルの fEl。ここで ℓ^j は s(K_{1,j}) の像に含まれる（定数係数 ℓ∈m_Λ）ので f−f_N∈K_{1,j}R。単に m_R^j の合同では代用しない。

K=K_{1,j}R。π∘s と θ_Nρ_N∘s の constantCoeff 公式より、K の両側への像は a の分裂代数への拡大。R の作用を制限した場合も (K S)X=KX：生成元の S 倍は加群の元に吸収できる。従って第3節の κ が X/KX と有限レベルの根代数加群 Z_N/KZ_N を R 線形同型にする。M_N→M_N/I_y M_N の核は I_y M_N⊂KM_N（y の像が K に入る）。よって商写像 p_bar:M_N/KM_N→(M_N/I_yM_N)/K(M_N/I_yM_N) は全射であり、p(x)∈K·target なら K の係数と target の各元を持ち上げ x−x'∈ker p、x'∈KM_N、従って単射。有限レベルで与えられた φ_N,ψ_N の合成は f_N 倍、作用は θ_N を通して整合。これらを κ,p_bar により商へ移した写像 Φ_j=p_bar^(-1)φ_barκ、Ψ_j=κ^(-1)ψ_bar p_bar の合成を計算すると Φ_jΨ_j=f_N id=f id、Ψ_jΦ_j=f_N id=f id。両方向とも K での合同を使用する。従って固定 j ごとに eventually 存在するが、全レベル・全精度で一律に同型とは言えない。

#### 5. 変動精度商から極限対へ

[UlimQuot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/UlimQuot.lean)、[ExistsUltraLimitPairOfEventualQuotientMaps.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/ExistsUltraLimitPairOfEventualQuotientMaps.lean)、[ULimConst.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ULimConst.lean)、[FinCompl.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/HidaCompleteRings/FinCompl.lean)。第31回の対角選択で ν(N)→∞ along U を取り、第4節の両写像を精度 ν(N) の商に選択（悪い添字は零写像）。列 p_N の像は各商の像の任意の代表で定める。二つの代表の差は (Y+m_Λ^ν(N))M_N、固定 j では eventually ν(N)≥j なので ULim で零。入力を零列相当分だけ変えても、商上の線形性と同じイデアル包含により出力は零列相当。加法とスカラー倍も同じ判定で成立する。両合成は良い添字で f 倍 modulo 精度 ν(N) だから ULim 上 f 倍。

定数列 X に対して X/(Y+m_Λ^j)X=X/m_Λ^j X は有限集合。超フィルターは有限個の剰余類から唯一の類を選ぶ。精度 j+1 の選択類を j に落とすと両方の条件の共通部分が U に入るため j の選択類と一致。Λ 上有限生成の X は完備かつ分離：有限自由加群からの全射で逐次差を m_Λ^j の元へ持ち上げ Cauchy 和を取ることが存在、Noetherian 局所環の Krull intersection が一意性。よって定数系 ULim≃X。得られた Φ:X→U_1, Ψ:U_1→X は ΦΨ=f id, ΨΦ=f id。h:X→L が f-局所化なら hΨ は f-局所化：h(x)=t l なら hΨΦ(x)=ft l、hΨ(u)=hΨ(v) ならある t∈{f^n} で tΨ(u−v)=0、Φ を適用して tf(u−v)=0。従って第32回の Patched/PmodEx の入力が同じ X と U_1 から得られる。分母消去に f の正則元性を仮定しない。

**判定。** 自由有限商、合同分裂代数の加群商、有限レベル双方向合成、変動精度からの極限対を原コードの本体・使用箇所に沿って再計算した。RRObj の存在、分裂代数基底・局所因子、determinant の開正規部分群供給は引き続き入力として区別。次は近似消滅生成元と support の chainAbs/galOut への接続。PLANのみ追記、同一担当者の再計算と別観点再読、独立第三者査読・外部Lean全再ビルドは未実施（完了条件外）。


### 横断監査第34回（2026-12-20）：六種類の近似消滅・台の次元・素イデアル鎖

固定版40e56bab。第31〜33回のパッチ加群 MM、基準加群 X=X0 m、R=W.R、ii=関係式生成イデアル、BB を同一に保つ。今回の範囲は六種類の有限レベル関係から s5 の support データ、chainAbs、LiftPt の core への接続。GalOut の本体を別途深掘りするため、本回でその結論を無条件に確定しない。

#### 1. 有限レベルの近似消滅の共通指数

[PhSees.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PhSees.lean)、[CloseLift.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/CloseLift.lean)。精度 j を固定。dSees から Ph0 内の開正規部分群 V0 を得て、Ph0 が開であることから V0 の像を含まれる側とする Ph 全体の開正規部分群 V を選ぶ。V⊂V0 による商の射影を合成すれば V で一致する群環元は V0 でも一致し、determinant law の lam_i の値が m_R^j modulo で一致する（Sees の定義）。V は j 依存可、N より先。closeLift の仮定 kerπ_N·V=kerπ_o·V と V の正規性を用いる。Close(a,b) の代表 g0,g0' に対して π_o(g)=b なら g0'^(-1)g=k v（k∈kerπ_N,v∈V）。g'=g0 k とおくと π_N(g')=a、g^(-1)g'=v^(-1)k^(-1)(g0'^(-1)g0)k∈V。π_o(k0)=1 の場合も k0=k v と分解して k を選ぶ。従って有限レベルの正確な局所条件を満たす代表へ修正できる。

[PatchedTraceSingleMulSubOneApproxAnnihilated.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PatchedTraceSingleMulSubOneApproxAnnihilated.lean)、[PatchedLamConjTwistApproxAnnihilated.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PatchedLamConjTwistApproxAnnihilated.lean)、[PatchedTraceLocalCharPolyApproxAnnihilated.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PatchedTraceLocalCharPolyApproxAnnihilated.lean)、[EventuallyTraceInertiaCongruenceOfAdapted.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/EventuallyTraceInertiaCongruenceOfAdapted.lean)、[MapRingHomSingleMulCharpolyElement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/MapRingHomSingleMulCharpolyElement.lean)、[MapRingHomSingleMulPartialCharpolyElement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/MapRingHomSingleMulPartialCharpolyElement.lean)。六種類を LiftPt の Rel W の cases と照合した。ker: π_o(k)=1 を k'∈kerπ_N に直す。ρ_N による係数写像と π_N による群環写像を通すと [h]([k']−1) は零、χ_D(0)=T^n（斉次性と D(1)=1）、n≥1 から tr(0)=0。pol: 円分指標 ε の値 mod m_R^j が一致する開正規核を取る（ℓ^j が mod m_R^j で零）。単元の整数冪 1−n を比較して有限レベルの ε へ置換し、複素共役 g'=ct g ct^(-1) と π_N(ct)=c により有限レベルの P 関係を適用、ρ_N(a')=0。負指数を非単元上で扱わない。ord: 各 i∈Fin n の ga_i を有限レベルの φ_v(g_i) の近い持ち上げ gb_i へ直す。群環内の順序付き積 List.ofFn の各因子 [gb_i]−ψ_i(g_i)[1] は V 商で元の因子と等しく、積順を変えず Sees を適用。ρ_N は局所指標を保存するので Ord 関係で零。ine: inertia g∈J_u(w) の持ち上げを同様に直し、Adapted の Ip=Iu と残余指標の compat により有限レベル Ip(w) に入る。従って I 関係で零。q1: Frobenius を T.ph_N に直して q1El の係数 U を ρ_N で移し、有限レベル rel1 を適用。q2: Frobenius と tame 元の両方を直すため ker_lim, ph_lim, ta_lim の有限共通部分を取る。q2El の順序付き積で k=i の因子1と k≠i の因子を分け、ρ_N と群環写像が積・差・単位元を保存することを用いて U,y を有限レベルに移す。rel2 を適用。最後の二種類では ρ_N(a')=0 ではなく (f_N ρ_N(a'))^A.ex が M_N を零化するという仮定を使う。tr と lam の係数・群準同型に関する自然性は各定理の DGmap/comap の使用箇所。dSees の連続 determinant law の供給は残る入力。

[T3Of.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/T3Of.lean)。六種類すべてに a−a'∈m_R^j、ρ_N(a')=0 または (ρ_N(f_N a'))^A.ex M_N=0 が eventually 供給される。FoCong より f−f_N∈m_R^j と ρ_N(f_N) の同定。差 fa−f_Na'=(f−f_N)a+f_N(a−a')∈m_R^j。e=A.ex+1 とすると x^e−y^e=(x−y)Σ_{k=0}^{e−1}x^{e−1−k}y^k により (fa)^e−(f_Na')^e∈m_R^j。b=(f_Na')^e は前者の枝では ρ_N(b)=0（e>0）、後者では余分な1乗を掛けることで b M_N=0。共通指数 e は a,j,N のいずれよりも先に固定可能。ii=span{a:Rel W a} に第32回の hnil を適用し ii⊂comap_R rad Ann_BB MM。A.ex 自体の有限レベル供給は第30回以前の automorphic input であり、ここでは使用仮定として区別する。

#### 2. 素点への完備化と support の特殊化

[YPrime.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/YPrime.lean)、[PrimeApproximation.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/PrimeApproximation.lean)。R→BB の像をバーで記す。Y=(y_s)。IsYCpl の dense: 任意の b∈BB を f^k b−r∈Y^nBB で近似、strict: bar(r)∈Y^nBB ならある k で f^k r∈Y^n、f は BB の単元。J⊂R に対し x∈J BB を有限和で表し、各係数の dense 近似を共通分母 f^k にして f^k x−a∈Y^nBB,a∈J。加法の場合の代表は f^m a+f^k b、係数倍の場合は r a なので J に属す。Y^n⊂J で bar(r)∈J BB なら strict を適用し f^{m+k}r=f^m(f^k r−a)+f^m a∈J。q が prime、f∉q、Y⊂q なら qBB∩R=q。x,z∈BB を n=1 で f^j x≈r, f^k z≈s とすると f^{j+k}xz−rs=(f^j x−r)f^k z+r(f^k z−s)∈YBB。x∈qBB iff r∈q なので xz∈qBB から rs∈q、x または z∈qBB。qBB は proper（縮約が q）かつ prime。P⊂BB prime で YBB⊂P、P∩R⊂q なら同じ近似により P⊂qBB。これが PmMove の包含の入力。

qBB における完備局所環 C を取ると IsCplAt R q C も成立する。dense の確認：C の元 b に対し C 内で s b−a∈m_C^n（a,s∈BB,s∉qBB）、BB 内で f^j s≈s', f^k a≈a' modulo Y^(n+1)。C 内で f^k s' b−f^j a' は f^{j+k}(sb−a) と二つの近似誤差の和、Y^(n+1)C⊂m_C^n。s'∉q なので f^k s'∉q。strict の確認：r∈R の像が m_C^n に入るなら s∉qBB で s r∈q^n BB、f^j s−s'∈Y^(n+1)BB とすれば s'r∈q^n BB。上の back で f^k s'r∈q^n。縮約と完備性・Noetherian 性も YPrime の同じ C から供給される。

[CaSuppBc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaSuppBc.lean)、[PmFib.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PmFib.lean)、[PmMove.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PmMove.lean)。A 上有限生成加群 M と A→C、Q∈Spec C、p=Q∩A について support の基底変換は Q∈Supp_C(C⊗_A M) iff p∈Supp_A M。有限性により support を剰余体とのテンソルの非零性で判定し、k(Q)⊗_C(C⊗_A M)≃k(Q)⊗_{k(p)}(k(p)⊗_A M)。体拡大は忠実平坦なので非零性が同値。任意の環写像について忠実平坦性を仮定していない。さらに Q が y_s の像を含む場合、p での M/YM の support は M の support と等しい（局所化と Nakayama）。第32回の fiber から Ann_C(C⊗_BB MM)⊂Q iff Ann_R X⊂Q∩R。PmMove: Z が support に属し縮約 P=Z∩BB が次の q'BB に含まれるなら、IsCplAt.exists_prime_over で次の完備環の prime Z' を P 上に取る。support は上の同値で移る。縮約は同一の P であり、異なる完備環の prime を文字通り包含比較していない。

#### 3. support の次元 d+r と nil 関係式の商

[LaDimArith.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/LaDimArith.lean)、[PmDimQuot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PmDimQuot.lean)、[CaCmPatch.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaCmPatch.lean)、[CaDepthCat.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDepthCat.lean)、[CaDimFin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDimFin.lean)、[CaEquidim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaEquidim.lean)。係数環 Λ=O[[1+D 個の変数]]、O は完備 DVR。dim Λ=D+2。点の g:Λ→K[[t]] が剰余 O→K 全射、指定変数→t なので極大イデアル mod 二乗で全射、co_surj から全射。Λ/ker g≃K[[t]] は1次元の正則局所環。正則局所環の正則商に関する局所化次元等式と完備化による正則性・次元保存で La の次元 d=D+1。∞/⊥ ではなく有限次元等式に1を加えた形を laDim_arith で消去。r=card(Fin T.q×Fin n)=nq なので support 次元 d+r=1+D+nq。係数環の正則次元を R 自体の正則次元としていない。

[CaCplModfree.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaCplModfree.lean)、[FlatnessPrecompleteProducts.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/FlatnessPrecompleteProducts.lean)。点の完備化 C に対して Λ→C は La を経由（IsCplAt.existsUnique_lift）。B=C⊗_R X と書く。Λ 上の X の平坦性と R→C の平坦性から、任意の Λ 加群単射 f に対して X⊗f、続いて C⊗(X⊗f) が単射、テンソルの結合で B は Λ 上平坦。La 上有限生成の供給では X の有限生成元の像 1⊗x_i の La-span U が C-span 全体を生成し R の作用で閉じる。剰余 U の像 V は有限次元の剰余体ベクトル空間。C の各元を R の分数で近似する dense と、有限次元 V 上での可逆な分母作用が全射（単射な自己写像）となることを使って mod m_La の像を C 作用で閉じ、有限自由 La^s の precomplete 性と対象の分離性で全射へ持ち上げる（finite_of_dense の補助補題）。p La=m_La なので p⊗_Λ B→m_La⊗_La B は全射、乗法との可換図式で前者の乗法が Λ 平坦性より単射なら後者も単射。La 上有限表示（Noetherian）と局所環の自由判定を用いて B は La 上有限自由。一般の任意の基底変換でこの自由性が成り立つとは述べていない。補助の完備化・分離性定理自体は入力。

C⊗_BB MM は C 上有限生成、y の準正則性は完備化の平坦基底変換で保存し y∈m_C。特殊化 (C⊗MM)/Y≃C⊗_R X は La 上有限自由。零加群なら Ann=全環で minimal prime は存在しない。非零なら La の正則パラメータ z_1,…,z_d を選ぶ。y は有限加群・局所 Jacobson 条件の下で準正則列から弱正則列へ移せ、自由 La 加群上の z 列は正則列を保つ。連結 y,z は長さ r+d の正則列。上限は dim Supp(M_C)≤dim Supp(M_C/YM_C)+r≤d+r。後半は有限 La 加群の忠実作用環 C/Ann(M_C/YM_C) が End_La(M_C/YM_C) に単射、後者が La 上有限生成（有限加群からの有限生成 End）、integral な環の素イデアル縮約の狭義単調性による。minimal prime Z over Ann(M_C) は associated prime であるため正則列の長さ≤dim(C/Z)、逆は dim Supp(M_C) の上限。従って各 Z で等式。正則列への変換・次元不等式・associated prime の標準定理は参照入力として残す。

[AnnBc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/AnnBc.lean)、[OutOfNil.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/OutOfNil.lean)。第1節の ii⊂rad Ann は C⊗_BB MM にも保たれる：a^e m=0 なら a^e(c⊗m)=c⊗a^e m=0、テンソル有限和から全体。J_i=ii C_i とすると J_i⊂rad S_i（S_i=Ann_C_i M_C_i）。よって S_i を含む全 prime が J_i も含むので、C_i/J_i に移しても minimal prime の対応が保存され、(C_i/J_i)/(Z/J_i)≃C_i/Z から次元は変わらない。C_i/J_i は J_i⊂m_C_i で局所環、IsCplAt.quotient により R/ii の q_i/ii での完備化。PmFib と PmMove も prime の逆像で持ち上げてから商へ戻す。移った Z' は縮約が Z と一致し元の Z が ii を含むので J_i'⊂Z'。この三性質 dim,fib,move はすべて同じ MM 由来である。

#### 4. chainAbs の帰納と元の J への戻し方

[ChainAbs.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/ChainAbs.lean)、[PatchedSupportCompletions.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchedSupportCompletions.lean)、[LiftPt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/LiftPt.lean)、[PatchedModuleAnnihilatorLeComapIffIdealLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/PatchedModuleAnnihilatorLeComapIffIdealLe.lean)。Rbar=R/ii、各 Cbar_i、Sbar_i を3節のものとする。St は prime の縮約に関して下方閉、Th は bridge の上の条件、hkey は Z minimal-support 次元≥d+r、St(Z∩Rbar)、Q prime で St(Q∩Rbar) または Th(Q) なら Z⊂Q という比較入力。初期 prime p0 が Y を含み q0 以下に縮約され、St(p0) かつ Ann_R X⊂preimage(p0) なら、完備環に p0 上の prime Q を取り fib で Sbar_0⊂Q。帰納不変量 ∃Z prime, Sbar_i⊂Z, St(Z∩Rbar)。bridge E_i は Y を含み q_i,q_{i+1} の両方の下、E_i 上の完備環 prime Q では Th。Sbar_i を含み Z 以下の minimal prime Z0 を選ぶと St は縮約の単調性で保存、次元の下界で hkey を適用して Z0⊂Q。move により次の完備環に同縮約の support prime Z' を選び帰納。終点 p の上の Q では St または Th、同じ minimal prime 比較から Sbar_last⊂Q。fib から Ann_R X⊂preimage(p)。h=0 は初期と終端比較のみで成立。

core では π:R→Spo の全射（PiSurj）と ii⊂kerπ（piKer）から Rbar→Spo を作る。BC.chain_lift と lift_pt により点の prime P_i と bridge E_i を Spo へ持ち上げ、q_i=P_i∩R。q_i は ii,Y を含む、f∉q_i は固有値の相異性を供給する OoPt の条件を使用。La の prime は3節の点と π_s の定数係数公式で同じ。chainAbs に s5 のデータを渡す。比較 hkey は CohLim の K1,K2,K3 と GalOut を使い、Th の供給は NonssT、St の移送は DiscStMap。次元の一致は d+r=1+D+nq=1+D0。最後の Ann_R X⊂P∩R を、X=Spo⊗_B A.b.M と π 全射で Ann_Spo X⊂P に移す。A.b.M は Λ 上有限生成なので B 上も有限生成（作用の整合）。CaSuppBc で Ann_B A.b.M⊂P∩B と同値、A.b.supp の定義で J⊂P∩B。初期点は逆向きの同値を使う。したがって最終結論は元の J の包含であって、パッチ加群の環全体に関する R=T の同型を追加主張しない。

**判定。** 六種類の近似消滅を同一指数に統合する代数計算、YPrime の近似と素点、support fiber・move、次元の上下界、nil 商、chainAbs の帰納と J の比較を再計算した。GalOut の比較入力、CohLim の上流、RRObj の存在、piKer、A.ex の供給と NonssT の詳細は未解決。次はこれらを分離し GalOut の presOut0/presOut1 と URep の実構成を深掘りする。PLANのみ追記。同一担当者の再計算・別観点再読であり、独立第三者査読・外部Lean全再ビルドは未実施（承認済み完了条件外）。

### 横断監査第35回：GalOut の比較本体と行列式 locus（2026-12-20）

対象は固定版40e56babの [GalOut.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/GalOut.lean) の ctx_out から下流。第34回の比較入力を分解する。ここで B=Bh、A=U.AA、N=U.N、g=k.g、d=D0 とし、上流の Ctx・K1/K2/K3 の成立は別責務とする。

#### 1. Laurent への移送と presentation の責務

[SelmerRankBoundLaurent.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/SelmerRankBoundLaurent.lean) の k1F：有限個の Laurent Selmer 元を共通の t^S で積分的な元へ持ち上げる。積分側の係数 c_i による coboundary 関係を分数体に写すと係数 t^S image(c_i) による元の関係となる。独立性から全係数0、t≠0 と係数環の単射性で c_i=0。従って積分側 K1 の個数上界 d が Laurent 側にも成立。[EvenCocyclesLiftLaurent.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/EvenCocyclesLiftLaurent.lean) の k2F は (g+1)×g 個の持ち上げに S を共通化し、K2 の非零係数ベクトルを t^S image(c) に写す。少なくとも一成分が非零、線形性で二次持ち上げの係数等式が保存される。[SelmerSpannedByKappaLaurentAlt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/SelmerSpannedByKappaLaurentAlt.lean) の k3F は t^s0 z の積分持ち上げ z' に K3 を使い t^s' z'−Σ c_j κ_j=dY を得る。分数体上 t^{s'+s0} で割れば元の z の κ-span modulo coboundaries。零ブロック・転置の符号条件はスカラー倍で保存。これらは K1/K2/K3 と selScale 等を仮定した移送であり、Selmer 次元上界自体の証明ではない。

[AlCSmul.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/AlCSmul.lean) の pres：Tp を有限次元の接方向空間、U⊂Tp^g を alC を通した Lifts を満たす部分空間とする。alC の加法・斉次性と Lifts の部分空間性から U は部分空間。Laurent K2 を g+1 個の Tp^g の元へ適用すると非零線形結合が U に入る。Laurent K1 と claim1 から α_i が Tp で独立、すべての座標への単独挿入が U に入るなら e+g²≤d。linAlg は双対の生成元 X_a と g² 本の独立な係数行 c_ij,a、U 上の関係 Σ_jΣ_a c_ij,a X_a(α_j)=0 を供給する。tpDual の持ち上げで X_a を m_B の元 Xb_a に、oo_surj で c を OO の係数 cO に持ち上げる。係数の剰余独立性は OO→F の核=m_OO より保存。任意 b∈m_B に対し評価 α↦α(b) を X の線形結合に分解し係数を OO へ持ち上げれば、差 b−Σ o_a Xb_a は全 Tp 評価で0、hsep より J2=m_OO B+m_B²+ired(N) に属す。従って m_B⊂(Xb)+J2。dualEx の m_j が N を生成し、claim2 と phSep で各 i の Σ_j(Σ_a cO_ij,a Xb_a)m_j∈J2 N。linAlg・claim1/2・tpDual・dualEx・phSep の内部供給は残るが、pres の出力への係数移送と双対の使い方を追跡した。

#### 2. 二つの比較分岐と余接独立性

[PresOut0.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/PresOut0.lean)：N=0 の分岐では ired=0。X_a∈m_B、m_B⊂(X_a)+m_OO B+m_B² を使い OO[[d 変数]]→B が全射（完備局所環の cotangent 生成判定）。源 P は次元 1+d の正則局所整域。Z の逆像に非零 x があれば x は非零因子、dim(B/Z)+1≤dim P=1+d に反して dim(B/Z)≥1+d。従って逆像0、全射性より Z=0、任意 Q に包含。ここで下限は Z の商の次元であり B 全体の次元ではない。

[Ired.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/Ired.lean) の aaCO：A=B⊕N、N·N⊂m_B（B の像）、B→A 単射。b+n の積で N·N の項は m_B に落ちるため m_B⊕N はイデアル。1 は直和性から入らない。b∉m_B なら (b+n)(b−n)=b²−n² は B の単元、従って b+n は単元。よってこのイデアルが非単元全体=m_A。有限代数の完備性・剰余体一致から IsCO。ired(N) の生成元 x y=b の像は x,y∈m_A より m_A² に入る。

[CotangentIndependentOfResidues.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/CotangentIndependentOfResidues.lean) の presOut1：P=OO[[X_1,…,X_d,Y_1,…,Y_g]]、評価 F:P→A は X_a↦Xb_a、Y_j↦m_j。m_A の記述と pres の m_B 生成条件、ired の像⊂m_A² から F は余接空間を生成して全射。J2 N 内の関係を N の生成元で展開して w_ij∈J2 を取り、ζ_ij=Σ_a cO_ij,a Xb_a−w_ij とすると各行 Σ_j ζ_ij m_j=0。F(m_P)=m_A と F((ϖ)+m_P²)⊃image(J2) から w_ij の持ち上げ v_ij∈(ϖ)+m_P² を選ぶ。z_ij=Σ_a cO_ij,a X_a−v_ij と置けば F(z_ij)=image ζ_ij、I=relIdeal(z,Y)⊂ker F。z_ij と Y_j の余接独立性：v_ij=ϖ u_ij+s_ij（s_ij∈m_P²）なので Σ b_ij z_ij+Σ h_j Y_j∈m_P² を余接基底 (ϖ,X_a,Y_j) で比較すると各 a で Σ residue(b_ij)residue(cO_ij,a)=0、各 j で residue(h_j)=0。cO 行の独立性より b_ij も m_P。従って CotInd。特に必要な個数は g²+g、pres の係数独立性と整合する。

行列 ζ の関係に adj(ζ) を左から掛けると detζ m_j=0、N 全体を生成するため detζ∈Ann_B N。Q が Ann_B N を含むなら detζ∈Q。Q が ired を含まない場合、生成元 b=xy∈B のうち b∉Q を選ぶと detζ x=0 より detζ b=0（B→A 単射を使用）、Q の素性から detζ∈Q。A/B は有限整かつ単射なので Q 上の素イデアル Q' を選び F(det z)∈Q'。Z 上の任意の Z' で全 m_j が Z' に入ると N⊂Z'、ired⊂Z となって矛盾。dim P=1+d+g≤dim(B/Z)+g。以上が under_le_of_det_mem の仮定である。

#### 3. 行列式 locus の最小素イデアルを一つにする

[DetLocus.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/DetLocus.lean)、[CaDetChartCot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetChartCot.lean)、[CaDetChartPrime.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetChartPrime.lean)、[CaDetKerPrime.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetKerPrime.lean)、[CaDetKerLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetKerLe.lean)、[CaDetKerIndep.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetKerIndep.lean)、[CaDetField.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetField.lean)、[CaDetMin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetMin.lean)。正則局所環 P、余接独立な g²+g 個の z_ij,m_j、I=(zm)、D=I+(det z) とする。g>0。P[T_j] で chart c は l_c=1,l_j=T_j (j≠c)、J_c=((zl)_i,m_j−l_j m_c (j≠c))。P[T] の m_P の拡大 M0 を含む素点 R で局所化すると、[CaPolyReg.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaPolyReg.lean) により正則・元の余接独立性が保存される（平坦正則 fiber 定理は入力）。chart の生成元の線形関係を余接で比較する。z_ic の係数は a_i l_c=a_i、m_j (j≠c) の係数は b_j なので全 a_i,b_j が極大イデアルに入る。従って chart 生成元は余接独立、[CaCotQuot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaCotQuot.lean) の正則局所商の定理により J_c の局所化は素。CaCotQuot 自身も独立集合を余接基底へ延長、残る s 個の生成元による次元上界と元の次元−個数による下界を比較する。

K_c={f∈P: ∃s∉M0, s f∈J_c} は M0 で局所化した chart 素イデアルの縮約ゆえ素。adj(z)zl=det(z)l と l_c=1 から det z∈K_c。zm=(zl)m_c+Σ_j z_ij(m_j−l_j m_c) なので I⊂K_c。局所環 D' への局所準同型 φ:P→D' と正規化された kernel vector l が chart 条件を満たすとき、評価 ψ:P[T]→D' の極大イデアル逆像 R⊃M0 で局所化する。s f∈J_c,s∉M0 に対し J_c R は素。s の像が J_c R に入るならある t∉R で ts∈J_c⊂M0、M0 の素性に反する。従って f の像が J_c R に入り、t'∉R で t'f∈J_c、ψ(t') は単元ゆえ φ(f)=0。これで K_c⊂kerφ。

chart d の M0 局所化商を D' に取ると各 l_c は単元（1 または変数が M0 に属さない）。l'_j=l_j/l_c で正規化し直すと zl'=0,m_j=l'_j m_c が保たれる。前段により K_c⊂K_d、逆も同様、K は chart に依存しない。D⊂Q なる任意の素イデアル Q に対し F=Frac(P/Q) への写像の核は Q。P→F を局所的な付値環 V⊂F に因子化する。m の像が非零なら m 自身を、零なら det z=0 から非零 kernel vector w を選ぶ。有限個の成分のうち付値（乗法表記）が最大の w_c を取れば w_c≠0,w_j/w_c∈V、l_c=1,zl=0,m_j=l_j m_c。従って K⊂Q。K は D を含むすべての素点に含まれる最小素イデアル。付値環因子化・正則 fiber の一般定理は入力として残す。g=0 なら det(empty)=1 なので D を含む素点は存在しない。

#### 4. 次元による比較

[CaDetDim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetDim.lean)：H=(z_ij−δ_ij m_i)、L=(z_ij,m_j) とすると I+H を含む素点では m_i²=(zm)_i−Σ_j(z_ij−δ_ij m_i)m_j が零、従って全 m_i と z_ij が入る。よって dim P/(I+H)≤dim P/L。余接独立性より dim P/L=dim P−g²−g。H は高々 g² 個の元で生成されるから局所環の次元不等式で dim P/I≤dim P/(I+H)+g²≤dim P−g。[CaDetAdj.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetAdj.lean) と [CaDetLocus.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetLocus.lean)：I⊂Z、ある m_j∉Z なら adj(z)zm=det(z)m から det z∈Z。K⊂Z。もし K⊊Z、P/K は整域なので Z/K の非零元で次元が少なくとも1下がり、dim P/Z+1≤dim P/K≤dim P/I≤dim P−g。一方仮定 dim P≤dim P/Z+g。有限次元なので矛盾。従って Z=K⊂Q（D⊂Q）。g=0 の場合は Q の仮定が矛盾する。[CaDetCore.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDetCore.lean) の under_le_of_det_mem は B 上の Z を整拡大 A に持ち上げ Z' を取り、F:P→A の全射で Z' の逆像を取る。P/F^{-1}Z'≃A/Z'、整拡大の lying-over/going-up/incomparability による dim(A/Z')=dim(B/Z)。I⊂ker F、ある F(m_j)∉Z' から上述比較が適用でき、Z'⊂Q' を全射性で移し縮約すれば Z⊂Q。

#### 5. GalOut への接続と判定

ctx_out は k1F/k2F/k3F→pres を実際に呼び、x.a=n なら U.typeI で N=0、presOut0。他方 x.a≠n なら DiscSt(Z) と discImp から ired(N)⊄Z、Q が DiscSt なら ired(N)⊄Q、NonSS なら U.thick で Ann_B N⊂Q。上の presOut1 に全条件を渡す。外側 galOut は rfEx・s6・ooEx から同一 Ctx を組み、ctx_out へ渡す。

**判定。** Laurent 移送の係数・指数、pres の出力結合、二分岐、余接独立性、行列式の消滅、chart の独立性・素性・縮約、次元差による包含の論証を再計算した。GalOut の比較本体を条件付きで再構成できたが、rfEx/s6/ooEx の Ctx・URep 供給、pres の linAlg/claim1/claim2/tpDual/dualEx/phSep、discImp の内部および CohLim の K1/K2/K3 の供給、RRObj の存在、piKer、A.ex、NonssT は未解決。外部 Lean の形式検証を新たに実施したとの主張ではない。PLANのみ追記し、同一担当者の計算と別観点再読を記録（独立第三者査読・外部Lean全再ビルドなし）。

### 横断監査第36回（2026-12-20）：点の係数環・完備化の普遍性・Cayley–Hamilton 商の基底変換

固定版40e56bab。第35回の GalOut に入る rfEx/ooEx と Hat の供給を検証する。O は完備 DVR、K は有限体、A=K[[t]]、F=Frac(A)、B は IsCO O B、点 f:B→A は O 代数写像、O→K 全射、f(s)=t。q=ker f、Bh は IsCplAt B q Bh。以下係数環の構成と Galois 表現の構成を分離する。

#### 1. IsCplAt の普遍性と剰余写像

[CaCplLift.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaCplLift.lean)：一般の IsCplAt R p C、写像 φ:R→D（D は極大イデアル m_D に関して完備局所環、φ^{-1}(m_D)=p）について、精度 j の像を構成する。dense により x∈C に s∉p,a∈R で sx−a∈m_C^j。g_j:R→D/m_D^j は φ の合成、p^j を零化し p 外の元を単元へ送る。別代表 s'x−a'∈m_C^j なら sa'−s'a∈R の像は s'(sx−a)−s(s'x−a')∈m_C^j。strict からある u∉p で u(sa'−s'a)∈p^j。g_j(u) を消して g_j(s)g_j(a')=g_j(s')g_j(a)。よって ψ_j(x)=g_j(a)/g_j(s) は選択に依存しない。x,y の代表 a/s,b/v から和は (va+sb)/(sv)、積は ab/(sv)：積の誤差 (sx)(vy−b)+b(sx−a) は m_C^j に入る。0,1 の分母は1なので環準同型。j'≥j の近似を j にも使えるため ψ_j は互換。D の完備性で ψ:C→D を得る。R 上で ψ∘i=φ（分母1の近似と分離性）。任意の別の持ち上げ ψ' について m_C^j=p^j C（CaCplMap の map_pow_eq）から ψ'(m_C^j)⊂m_D^j、同じ近似公式により全 j で ψ'=ψ modulo m_D^j、分離性で一致。n=0 の零商も互換性を壊さない。

[RfEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/RfEx.lean)：D=F は体なので m_D=0、φ:B→A→F の核は q（整域 A の分数体への単射）。上の普遍性で rF:Bh→F が得られる。ker rF⊂m_Bh（単元は0へ写らない）、m_Bh=qBh⊂ker rF（生成元は0へ写る）。[FSurj.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/FSurj.lean) は f(s)=t と IsCO の剰余整合から s∈m_B、m_A=(t) の生成元を f(m_B) が含むので完備局所環の全射判定 co_surj を適用し f の全射を得る。[RFSurj.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/RFSurj.lean) では a/b∈F,b≠0 に対し f(a')=a,f(b')=b を選ぶと b' の Bh での像は ker rF=m_Bh に属さず単元。a'(b')^{-1} の像は a/b。従って rF は全射で F≃Bh/m_Bh。この全射は後の行列 span を F 線形に扱うために必要。

#### 2. OO の構成と剰余体の同定

[OoExKer.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/OoExKer.lean)：O の一様化元を ϖ、R0=O[[T]] とする。O→K の核は (ϖ)（全射で K は体）。係数ごとの還元 red:R0→A は全射（各係数の原像を選ぶ）。red(h)=0 iff 各係数 h_i∈(ϖ) iff h=ϖ∑ c_i T^i。従って p0=ker red=(ϖ) は素、ϖ は R0 で非零。f(s)=t より s が単元なら t も単元となり矛盾、s∈m_B。完備局所環の冪級数評価 co_ev により e:R0→B, T↦s、係数は O の構造写像。f∘e と red は係数・T 上で一致、同じ co_ev の一意性から全冪級数で一致（多項式上の一致だけで任意の非連続写像を同定していない）。q の e による縮約は p0。

OO=CplAt(R0,p0) とする。[CaCplDvr.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaCplDvr.lean) の DVR 判定：m_OO=(ϖbar) で m_OO^j=(ϖbar^j)。もし ϖbar^j=0 なら strict(j+1) で u∉p0 かつ uϖ^j∈(ϖ^{j+1})。R0 整域なので ϖ^j を消し u∈p0、矛盾。非零 x∈OO は分離性より x∉m^n となる最小 n≥1 を持ち、x=ϖbar^{n−1}v。v∈m なら x∈m^n なので v は単元。非零 x,y の積は ϖbar の冪×単元で非零。よって整域、非零一様化元による DVR 判定成立。OO は完備 DVR で、T は p0 に属さず単元となる（O[[T]] 全体を DVR としていない）。

R0→B→Bh の m_Bh 逆像が p0 なので第1節で ψ:OO→Bh を構成。[CaCplCo.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaCplCo.lean)：一般に R0→B の q 逆像が p0、R0→B/q が全射なら OO→Bh は局所で剰余全射。まず m_OO=p0 OO の像は m_Bh に入り局所性。x∈Bh に対する近似 sx−a∈m_Bh,s∉q を取り、s,a を mod q で s0,a0∈R0 に直すと s0 x−a0∈m_Bh。s0∉p0 なので OO で単元、x の剰余は ψ(a0/s0) の剰余。Bh の Noetherian 性と完備性は IsCplAt から供給、IsCO OO Bh。今回 R0→B/q の全射は red の全射と f∘e=red から直接従う。

OO の任意の係数還元 a∈A は R0 の c の像で持ち上がり、その Bh での像は e(c) の像に等しい。O の定数および点変数 s も同じ ψ から持ち上がる。a/b∈F に対して red(c)=a,red(d)=b≠0 を選べば d∉p0、ψ(c/d) の rF 像は a/b。従って rF∘ψ は全射、核は局所性と全射性から m_OO。第35回の係数持ち上げ oo_surj に同じ OO と rF を渡せる。冪級数評価・完備化の存在および map_pow_eq の一般定理は入力。

#### 3. Cayley–Hamilton 商と対合

[GensKill.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/GensKill.lean)：点 P の gens は ordinary 関係、inertia 関係、q1、q2 と各 star 像。ordinary/inertia の Kills は pair_kills、q1/q2 は全群元 g に対する tr([g]z)=0 から g_kills_tr を使う。star が Kills を保ち star²=id なので8枝すべてで Kills と集合安定性を得る。[Trinv.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/Trinv.lean) で C0=B[G0]、E0=u.D.CHQuot Z、π:C0→E0、D_E を商の determinant law と書く。Z の Kills と u.cont を入力に d_quotDet が D_E の Cayley–Hamilton 性と D_E.pull π=D.toDet を供給する。群環の群元は B 線形生成族、各 1≤i≤n の lam_i(star[g])=lam_i([g]) は Pair.P。d_star により determinant と CH イデアルの star 安定性を得る。CH と Z の両側イデアルの閉包 chBar も star 安定（star_closure）。π(a)=π(b) iff a−b∈chBar なので star は商の反準同型 st へ降りる。st(π(a)π(b))=π(star b)π(star a)、st²=id は π 全射性。tr=−coeff_{n−1}(χ_DE)（n≥1）は線形、tr(xy)=tr(yx) は d_tr、tr(st x)=tr(x) は pull と特性多項式の不変性。元の GDet と行列式のトレースを無条件同一視せず、d_quotDet/d_star/d_tr の供給を明示する。

[RepQuot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/RepQuot.lean)：f が局所、ρ_x∘h の行列成分は adic 連続、D.map f=GDet.ofRep、gens の行列像は0（rep_gens）。f_rep により E0→Mat_n(A) を構成、群元とスカラーで一致するため群環全体で ρ0π=P.rep。行列像の gens 消滅、f_rep の閉包に対する成立、finE の有限生成と連続性、d_quotDet の本体は別途残責務。

#### 4. 基底変換した Hat の組立て

[ToTMap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/ToTMap.lean)：任意の可換 B 代数 C、E=C⊗_B E0。C[G0]≃C⊗_B B[G0] は [g]c↦c⊗[g]。ι=id⊗π は全射（純テンソルの右因子を持ち上げる）。テンソルの右完全性から ker ι は C⊗kerπ の像、純テンソル c⊗z は c·image(z) なので ker は旧核の像が生成する両側イデアルに含まれ、逆は生成元が零。ここで C の平坦性は不要。determinant law の pull/baseChange は任意の C 代数 S において S⊗_C(C⊗_B E0)≃S⊗_B E0 を使う。s⊗(c⊗z)↦s c⊗z で比較図式が純テンソル上可換、加法で全体へ。従って (D_E.baseChange C).pull ι=(D.map(B→C)).toDet。係数だけの多項式等式ではなく各 S 上で確認している。

[TrinvBaseChange.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/TrinvBaseChange.lean)：st_C(c⊗z)=c⊗st(z)、tr_C(c⊗z)=c·tr(z)。純テンソルの積 (c⊗z)(d⊗w)=cd⊗zw より st_C の反乗法性（cd=dc）、st²、tr_C(xy)=tr_C(yx)、tr_C(st x)=tr_C(x) を両変数の加法で拡張。[HatEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/HatEx.lean) では C=Bh を採用。ρ0 の F への像は B 上で Bh→F=rF と整合（[1]b の像は f(b)I）、テンソルの普遍性から r:E→Mat_n(F), r(c⊗z)=rF(c)ρ0(z)（係数が中心にあるので乗法的）。r(ι[g])=ρ_x(hg) の F 像。E0 の B 有限生成元が E の Bh 生成元。tr_C と determinant の trace は 1⊗z の上で一致、両方の線形性で全体に拡張。

P0=image(E0→E,z↦1⊗z) を B 部分加群として取る。B 有限生成で群元像を含む。finE の adic 連続性から各 j に対し開部分群 V で π[v]−1∈m_B^j E0。π[gv]−π[g]=π[g](π[v]−1)∈m_B^j E0（左乗法は B 線形）。像を取ると ι[gv]−ι[g]∈m_B^j P0。従って有限性・核・det・対合・trace・群元の還元・連続性を同一 E,ι,r,P0 で束ねた Hat。P0 が Bh 上の全 E と同じという主張ではない。

**判定。** 係数環 OO の構成、分母消去と完備化普遍性、rfEx/rF_surj、Cayley–Hamilton 商の対合と基底変換・Hat の組立てを再計算し、別観点で核・単元・線形性・量化を照合。d_quotDet/d_star、finE、pair_kills/g_kills_tr、rep_gens/f_rep、co_ev/co_surj/map_pow_eq の上流は入力として区別する。次は s6 の Hat から直交冪等元、行列ブロック代数、URep と DiscSt の供給へ進む。PLANのみ追記、同一担当者の再計算・別観点再読。独立第三者査読・外部Lean全再ビルドは承認済み完了条件外。

### 横断監査第37回（2026-12-20）：直交冪等元・一般化行列代数・URep と DiscSt

固定版40e56bab。第36回の Hat を使う。以下 B=Bh、F=Frac(K[[t]])、E=Hat.E、r:E→M_n(F)、D=Hat.DE、対合を *、trace を tr と書く。m=m_B、ker(B→F)=m、B→F 全射、E は B 有限生成、B は Noetherian 完備局所環。n≥a≥1。群の表現から来る偶部分行列は二つの対角ブロック（a=n では一つ）。

#### 1. s6 の入力から冪等元を作る

[S6.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/S6.lean)、[EpsEq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/EpsEq.lean)、[HatSt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/HatSt.lean)、[HatChi.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/HatChi.lean)、[HatRange.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/HatRange.lean)。ℓ≠2 より 2 は Z_ℓ の単元、F の像も単元、従って B の 2 は m に属さない。EpsEq は K の標数が ℓ であることを、もし標数 p≠ℓ なら p∈Z_ℓ^× が K で零になる矛盾から得る。Z_ℓ→K[[t]] は ℓ を零化し、各 z の mod ℓ 代表との差が ℓ の倍数なので一致する。h の指標・共役整合と併せ、点表現の偏極式 ρ(g)^tρ(cgc^{-1})=ε(g)^{1−n}I から ρ(g)^t=ε(g)^{1−n}ρ(cg^{-1}c^{-1})。HatSt は群環の生成元上で r(y*)=r(y)^t を確認し線形拡張。HatChi は determinant pull と係数準同型の合成、および群環の行列像の線形性から χ_D(y) mod m=charpoly(r(y))。HatRange：r(E) は B→F 全射により F 線形空間。点の span 条件で各同一ブロック行列単位 E_ij の t^s 倍が群元の A=K[[t]] 線形結合に入り、t≠0 を使い E_ij も r(E) に入る。h の全射から群元を持ち上げ、逆包含は全群元が対角ブロック条件を満たすこと。よって正確に偶部分行列全体。

[IdemNil.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/IdemNil.lean)：r(y)=0 なら χ_D(y) の F での像は X^n。係数差は m。Cayley–Hamilton による χ_D(y)(y)=0 から y^n=(X^n−χ_D(y))(y)∈mE。冪等元 e の rank 判定 [DIdemRank.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DIdemRank.lean)：P(X)=D(1+(X−1)e)。積 (1+(s−1)e)(1+(t−1)e)=1+(st−1)e により任意の係数環で P(st)=P(s)P(t)。二変数係数を比較すると P_i P_j=0 (i≠j)、P_j²=P_j。P(1)=1、B は局所なので少なくとも一つの係数が単元、従ってその係数は1、他は0、P=X^k。1−e に同じ議論を適用し積の determinant は X^n なので k+k'=n（モニック多項式の次数比較）。ゆえ D(1+Xe)=(1+X)^k。r(e)=E_ii なら charpoly=X^{n−1}(X−1) で還元した D(1+Xe)=1+X、モニック次数で k=1。標数によって二項係数が消えても最高次数係数は1なので判定可能。

[IdemLiftComplete.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/IdemLiftComplete.lean)：任意の I-adic 完備 E で (z²−z)^M∈IE とする。P_0=X、P_{k+1}=3P_k²−2P_k³。u=P_k、δ=u²−u とすると P_{k+1}−u=−(2u−1)δ、P_{k+1}²−P_{k+1}=δ²(4δ−3)。これらは一変数の多項式恒等式なので非可換 E でも z への評価で成立する。P_k−X∈(X²−X)B[X]、誤差 P_k²−P_k および後続差 P_{k+j}−P_k は (X²−X)^{2^k} の倍数。I^jE は両側イデアル、2^k≥MN なら (z²−z)^{2^k}E⊂I^N E。k=MN の列で Cauchy、完備性により e を得る。積の誤差は e²−e=(u²−u)+u(e−u)+(e−u)u+(e−u)²−(e−u)、全 I^N E に属し分離性で0。さらに各 N で e≡z+(z²−z)Q(z) mod I^N E。この構成は 2 の可逆性自体を必要としない。

[StCoiLift.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/StCoiLift.lean)：対称な冪等行列の原像 y を 2^{-1}(y+y*) で自己対合化し、既に構成した直交族の和の補元 c=1−Σ e_i で挟み z=c( (y+y*)/2 )c とする。r(z) は新しい E_jj、z*=z、cz=zc=z。r(z²−z)=0 より前段の持ち上げを I=m で適用。近似多項式 X+(X²−X)Q は定数項0、z の多項式なので c 左右乗法と * が固定する。分離性により極限 e_j も固定、r(e_j)=E_jj。旧 e_i は c と両側で直交するので新族も直交。全 i の持ち上げ後、g=1−Σ e_i は冪等、r(g)=0 から g^M∈mE、g=g^{M+1}∈mE、g=g^N∈m^N E。分離性で g=0。従って完全直交族、*固定、rank1。有限 E の adic 完備性は Noetherian 完備環上の有限加群定理による。

#### 2. rank1 corner と正規化された行列単位

[DCorner.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DCorner.lean)：e²=e,D(1+Xe)=1+X のとき C_S(w)=D_S(1−e+ewe) と置く（テンソル内の e を同じ記号で記す）。D_S(1+(b−1)e)=b、積の直接展開から C_S(bw)=bC_S(w)。加法は二つの平方零方向 ε1,ε2 を持つ拡大環で C(ε1 x+ε2 y) の係数を取り、ε1 の射影、ε2 の射影、両者の和への写像の自然性を使う。従って C_S(x+y)=C_S(x)+C_S(y)、C_S(e)=1。u=eue の場合 D(1+Xu)=C(e+Xu)=1+X C(u)、一次係数で C(u)=tr_D(u)。任意の S,s∈S に対して χ_D(e+s u)=X^{n−1}(X−1−s tr_D u)：補元側の determinant は X^{n−1}（D(X(1−e)+e)·X=X^n、X は多項式環の非零因子）、corner 側は線形な C。s²=0 の拡大で CH を e+s u に適用し、右から e を掛けると (e+s u)^{n−1}·s(u−tr_D(u)e)=s(u−tr_D(u)e)=0。平方零拡大の s 成分を取り u=tr_D(u)e。さらに tr_D(e)=1、b e=0 なら b=0。非可換 corner が rank1 となる根拠であり通常の行列の rank1 を仮定していない。

[OBLt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/OBLt.lean)、[UnitsExist.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/UnitsExist.lean)、[SqrtOneAdd.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/SqrtOneAdd.lean)：o(i)=0 (i<a), n−1 (i≥a) は o²=o、o(i) と i は同一ブロック。r(y_i)=E_{o(i),i} の原像から z_i=e_{o(i)}y_i e_i。rank1 corner より z_i* z_i=b_i e_i、z_i z_i*=b'_i e_{o(i)}。tr の巡回性と tr(e_i)=1 で b_i=b'_i、還元した左辺は E_ii なので b_i≡1 mod m。Hensel を X²−b_i、初期値1、導関数2（単元）に適用し α_i²=b_i, α_i≡1 mod m。α_i は単元。x_i=α_i^{-1}z_i（o(i)=i の場合 e_i）とすれば x_i* x_i=e_i、x_i x_i*=e_{o(i)}、r(x_i)=E_{o(i),i}。Henselian 性は B の完備性。[UnitsBasic.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/UnitsBasic.lean)：i≠j なら x_i x_j*=x_i e_i e_j x_j*=0、Σ x_i* x_i=1。任意 y の w_ij=x_i y x_j* は e_{o(i)}E e_{o(j)} に属し、y=Σ_{ij}x_i* w_ij x_j。o(i)=o(j) なら w_ij=tr(w_ij)e_{o(i)}。tr(w_ij) は異なるブロックなら0（tr(e_p w e_q)=tr(e_q e_p w)）。

#### 3. 一ブロック・二ブロックの行列代数

[UnitsOneBlock.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/UnitsOneBlock.lean)、[GrI.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/GrI.lean)：a=n なら全 o(i)=p。φ(y)_ij=tr(w_ij)、逆写像 M↦Σ M_ij x_i* x_j。x_i x_j*=δ_ij e_p と tr(e_p)=1 で両合成が恒等、Σ x_i* x_i=1 を積に挿入して φ(yz)_ij=Σ_k φ(y)_ik φ(z)_kj。φ(y*)=φ(y)^t、trace 保存。AA=B、N=0。

[InvAlg.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/InvAlg.lean)、[ThetaDiag.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ThetaDiag.lean)、[VrRange.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/VrRange.lean)、[VrReduction.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/VrReduction.lean)、[ComplOddPart.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/ComplOddPart.lean)：1≤a<n のとき p=0,q=n−1。L=e_p E e_q は有限 B 加群（射影の像）。β(b,c)=tr(b c*) は対称（対合と tr_* 不変）、β(b,c)d=(bc*)d=b(c*d)=β(c,d)b は両 corner の rank1 と tr の巡回・対合性による。AA=B⊕L、積 (s,b)(t,c)=(st+β(b,c),sc+tb)。偶成分の結合律は双線形性、奇成分の差は β(b,c)d−β(c,d)b=0。対称性から可換、単位(1,0)。B→AA は単射、N=0⊕L と B·1 は直和補。N·N⊂B、さらに b∈L の r(b)=E_pp r(y) E_qq=0（r(E) は対角ブロック）なので r(bc*)=0。tr の還元は行列 trace（hatChi の一次係数）、β(b,c)∈m。従って N·N⊂m_B。これは単に N²=0 という仮定ではない。

θ(w)=(tr w,e_p w e_q+e_p w* e_q)。w∈e_pEe_p または e_qEe_q なら θ(w)=(tr w,0)、w∈e_pEe_q なら θ(w)=(0,w)、w∈e_qEe_p なら θ(w)=(0,w*)。連結する corner u∈e_iEe_j,v∈e_jEe_k で θ(uv)=θ(u)θ(v)：片方が対角なら rank1 によるスカラー倍、p→q→p なら tr(uv)=β(u,v*)、q→p→q なら tr(uv)=β(u*,v)（tr の巡回・対合性）。奇×奇は偶、8通りを対角を含む6通りと交差2通りに分類。φ(y)_ij=θ(w_ij) は積に Σ_k x_k*x_k=1 を挿入して行列乗法を保存、単位・B線形性・対合と転置も保存。trace は Σ tr(w_ii)=tr y。逆は各成分から corner w を復元（同一ブロック s e_{o(i)}、p→q では b、q→p では b*）し Σ x_i* w_ij x_j。x_i x_k*=δ_ik e_{o(i)} を代入して復元が逆になる。従って φ は単射、像は同一ブロック B·1、異ブロック N の全行列。φ(e_i)=E_ii。還元は偶成分の B→F の像と r(y)_ij が一致（同一ブロックでは rank1、異ブロックは零）。AA の B 有限性も L の有限性から従う。

#### 4. URep と DiscSt・NonSS

[DGmaDet.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DGmaDet.lean)：適合 corner の集合と1は乗法に閉じ、Σ e_i y e_j=y より加群生成。対角 corner は b e_i なので D(1+X b e_i)=1+bX と φ の行列式が一致。異なる corner では lam_k(e_i y e_j)=lam_k(e_j e_i y)=lam_k(0)（determinant law の巡回係数定理）。d_ext で determinant law の一致を全係数代数へ拡張する。[GrDet.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/GrDet.lean) はこの定理を使って D.map=GDet.ofRep(vr) を得る。[UrepOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/UrepOf.lean)：vr(g)=φ(ι[g])、群環準同型なので vr(g^{-1}) が逆。群元の Bh span は ι 全射と φ の像の記述でブロック行列全体。対合の式から vr(g)^t vr(cgc^{-1})=ε(g)^{1−n}I。核関係の消滅は旧群環元とスカラー上で一致する写像を通し Hat.ker で零。連続性は有限 B 部分加群 P0 を φ で移して保存。従って s6 は同じ Hat,ep,x,AA,N,vr を束ねる。

[GGram.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/GGram.lean)、[UrepStable.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/UrepStable.lean)、[DiscImp.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/DiscImp.lean)：体上 M_n の trace pairing tr(UV) は非退化（tr(E_ji U)=U_ij）。群元像から n² 個の基底を選べる iff span 全体。その Gram 行列は非退化、逆に二組の n² 個の Gram 行列が可逆なら各線形関係 c^t G=0 から c=0、次元 n² で全体。Q∈Spec B から AA/B の有限整単射により Q' を上に取り、k=κ(Q') へ写す。determinant law の一致から DiscSt は群元像の k-span=M_n(k) と同値。a=n なら全行列単位が像 span に入る。a<n なら N の全元が k で0 のとき異ブロック位置 (0,a) が常に0 なので全体でない。全体ならある y∈N が k で非零、y²=b∈B の像、b∉Q。逆に y,z∈N, yz=b∉Q なら y の k 像が非零、異ブロック E_ij y をスカラー除算し E_ij を得る。同一ブロック E_ij は最初から存在。従って DiscSt iff a=n または ired(N)⊄Q（生成元 b=yz の一つが Q 外）。ここで通常の既約性のみを全行列 span と混同せず、Gram 条件を使用。

[GrSs.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/GrSs.lean)、[AlghomOfUnits.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/AlghomOfUnits.lean)、[GrThick.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ClosureConjugation/GrThick.lean)：s∈Ann_B N が Q 外なら任意の E の元を s 倍すると φ の異ブロックが0、同一ブロック成分は B の係数。φ の単射性で s y=Σ b_ij e_ij（同一ブロックの行列単位原像）。それらの積関係と単位和は φ で検証できる。κ を Q を核とする体とし s を可逆化すると κ⊗_B E は同一ブロック行列単位の κ 線形結合で生成。有限個の非空ブロックの行列環の直積から単位的全射がある（各 M を Σ M_ij e_ij に送る、行列積の縮約と直交性）。よって半単純環の商として半単純。GrThick の quotient_ss では κ[G]/旧関係イデアルへの写像が Hat の核を殺すため κ⊗E から全射（群元純テンソルで全射確認）。従って NonSS と矛盾、Ann_B N⊂Q。これは第35回の ctx_out の Q に対する分岐を供給する。

**判定。** s6 の冪等元・corner rank1・正規化・可換拡大環・ブロック行列表示・URep・DiscSt/NonSS の接続を再計算した。d_ext/d_tr の determinant law の一般定理、Hat の上流、点 NP/OoPt の span/局所条件の供給は残る。次は pres の Selmer 双対・線形代数および CohLim 上流。PLAN のみ追記、同一担当者の再計算と別観点再読、独立第三者査読・外部Lean全再ビルドは完了条件外。

### 横断監査第38回（2026-12-20）：Selmer 双対・二次変形の比較・関係行列の供給

固定版40e56bab。第35回の pres と第37回の URep を接続する。以下 R=Bh、F=Frac(K[[t]])、O=OO、m=m_R、r=rF:R→F、ker r=m、O→F 全射、AA=R⊕N、I=ired(N)⊂m、J=m_O R+m²+I。n は表現の次元、g=k.g、d=D0。Selmer 条件 K1,K2,K3 と点 NP/Kap の仮定自体は入力として残す。

#### 1. 余接双対・奇部分加群の双対

[PrAdd.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/PrAdd.lean)：AA の直和分解 a=b+y は一意（R→AA 単射、R·1∩N=0）。従って pr0,pr1 は加法と R 倍を保存。積の偶成分は bb'+β(y,y')、奇成分は by'+b'y。β(y,y')∈I、I⊂m は URep.mul_mem。J⊂m は O→R の局所性と m²⊂m。ここで N²=0 とはしていない。

[TpDual.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/TpDual.lean)：Tp は r-derivation α:R→F で α(bb')=r(b)α(b')+r(b')α(b)、α(O)=0、α(I)=0。O→F の全射で b=o+x、x∈m と分解できる。W=R/(J+image O) は O 加群としての商（環の商ではない）。m→W は全射、核は J：x=j+o∈m なら j∈J⊂m、o∈image O∩m⊂m_O R⊂J。O→F の核は m_O で W を零化するので W は F 加群。商写像 π は積に対し π(bb')=r(b)π(b')+r(b')π(b)（展開して oo' と xx'∈m² を消去）。特に x∈m なら π(cx)=r(c)π(x)。R の Noetherian 性で m の有限 R 生成元の π 像が W の F 生成元。任意の α∈Tp は J を零化：{b:r(b)=α(b)=0} は Leibniz でイデアル、m_O の像と I、m² の積生成元を含む。α(O)=0 から W に降り、α(ob)=r(o)α(b) で F 線形。逆に W の双対を π と合成すれば Tp。従って Tp≃W*、有限次元、全 α が x∈m を零化する iff x∈J、任意の ξ∈Tp* は有限次元の二重双対同型と m→W の全射からある x∈m の評価 α↦α(x)。

[LaDual.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/LaDual.lean)：La は μ:N→F の加法写像で μ(by)=r(b)μ(y)。N は AA の直和因子なので R 有限生成。La≃(N/mN)*：半線形性で mN を零化し、逆に R/m≃F で F 双対から持ち上がる。N の有限生成元の像が N/mN の F 生成元。従って La 有限次元、全 μ∈La の零評価の核は mN、La* の全元は N の元の評価。原コードでは評価写像の像が F 部分空間（r の全射を使用）で、真部分空間なら双対に非零の消滅汎関数を取ると元の La の非零元が N 全体を零化する矛盾。この議論に N の自由性は不要。

[ExistsSemilinearFunctionalNonzero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/ExistsSemilinearFunctionalNonzero.lean)：Ph は Φ:N→F で O 半線形、Φ(JN)=0。N/JN は O の m_O が零化するので F≃O/m_O ベクトル空間。y∉JN なら非零の剰余類を取る双対汎関数を基底延長で構成、合成 Φ は Ph で Φ(y)≠0。ゆえ全 Φ∈Ph による消滅判定は y∈JN。La の mN と Ph の JN を区別。

#### 2. 二次テスト環 DD と係数の移送

[PhDecDApply.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/PhDecDApply.lean)：Φ∈Ph に対し D_y(b)=Φ(by)−r(b)Φ(y)。b=o+x,b'=o'+x' (x,x'∈m) と分解して Φ(bb'y) を展開、xx'y∈JN の項が0、O 半線形性から D_y(bb')=r(b)D_y(b')+r(b')D_y(b)。D_y(O)=0、I⊂J∩ker r より D_y(I)=0。従って D_y∈Tp。D_{cy}(b)=D_y(bc)−r(b)D_y(c)=r(c)D_y(b)。Tp の基底 α_k (k<e) で D_y=Σ μ_k(y)α_k と展開すると μ_k∈La（座標の線形性）。Φ(by)=r(b)Φ(y)+Σ α_k(b)μ_k(y) を得る。

[TestEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/TestEx.lean)：DD(F,e) は成分 (a,p,q,h)（p,q∈F^e）。積の成分は aa', ap'+a'p, aq'+a'q, ah'+a'h+Σ_k(p_k q'_k+q_k p'_k)。ここで右因子の p',q' は因子の区別で、原コード ep,ep' の区別とは別。augmentation a の核 H は H² が h 成分のみ、H³=0、有限 F 加群。θ(b+y)=(r(b),(μ_k(y)),(α_k(b)),Φ(y)) と定める。偶成分の積 bb'+β(y,y') の β は r,α_k が零化。奇成分 by'+b'y へ μ の半線形性を適用すると p 成分の積公式、α の Leibniz から q 成分、前段の Φ 分解から h 成分の交差和が一致。従って θ は環準同型、O は定数成分に写る。[DefUTest.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/DefUTest.lean)：u(g)=θ(vr(g)) を成分ごとに取り、局所指標にも θ を作用させる。群乗法・偏極・inertia・ordered ordinary product=0 を環写像で移す。[TestVal.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/TestVal.lean) の O・円分指標・点変数・局所指標の定数値、[ClosureIdeal.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/ClosureIdeal.lean) の URep 核の消滅を使用。奇ブロックの p,h と偶ブロックの a,q の所属は prVr、分母の一様有界性は trBnd。[TrBndDen.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/TrBndDen.lean)：有限生成 A=K[[t]] 部分加群の像の有限生成元に共通分母を掛け、DVR で分母=u t^s と分解、単元を消せば t^s で全元が A に入る。trLat の有限格子 P と各 N に対する j'(N) の連続条件を使うので、個々の g ごとに分母を選ぶだけではない。trLat の内部供給は次回以降の残責務。

[DefUSel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/DefUSel.lean)、[AlSel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/AlSel.lean)：u の p または q 成分 U_d(g) は積の一次成分公式 U_d(gh)=ρ(g)U_d(h)+U_d(g)ρ(h) を満たす。Z_d(g)=U_d(g)ρ(g)^{-1} と正規化して Z_d(gh)=Z_d(g)+ρ(g)Z_d(h)ρ(g)^{-1}。偏極式の一次成分を左から (ρ(g)^{-1})^t、右から ρ(cgc^{-1})^{-1} で掛けると Z_d(cgc^{-1})=−Z_d(g)^t。inertia の零、ブロック条件、局所 ordinary 条件（locDual）、分母条件を別々に使用。p 成分は laC∈SelM、q 成分は alC∈SelP。線形性は成分評価と右からの固定 ρ^{-1} の乗法の線形性。

[DefUConj.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/DefUConj.lean)：p-cocycle と目標 z_k の差が dY_k(g)=ρ(g)Y_kρ(g)^{-1}−Y_k の場合、P=1+Σ ε_kY_k、Q=1−Σ ε_kY_k とする（ε_k は p 方向）。ε_k ε_j=0 なので PQ=QP=1、Y_k^t=−Y_k で P^t=Q。u'=PuQ の p 成分は U_p+Y_kρ−ρY_k、正規化で z_k、q 成分は不変。偏極と ordered product は共役で保存、局所指標はそのまま。[RelSub.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/RelSub.lean)、[DefUPush.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/DefUPush.lean)：行列 C=(c_kj) (e×g) で p_old=C p_new、q_new=C^t q_old、a,h 同一という関係を採る。交差和 (Cp)^t q=p^t(C^t q) を有限和の添字交換で確認し DD 積・和・差・リスト積を保存。C の可逆性を要求しない。旧成分と新 p を固定すると新 DD 元は一意。新 p を Kap.ρ1 の一次成分に置き換えた u'' は旧 u' とこの関係を満たし、a,p の切断 TT は Kap.ρ1 と同じなので乗法・偏極・局所積の等式を一意性で比較できる。新 q-cocycle は Σ_k c_kj alC(α_k)。新しい ordinary 指標では旧指標の p=0 を使う。

[DefULift.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/DefULift.lean)：R1(g)=Kap.ρ1(F)(h.p₀g)、u'' と R1 の a,p 成分は一致。II={a=p=0} は平方零イデアル（q,h の積は0）。Z(g)=u''(g)R1(g)^{-1}−1∈M_n(II)。u''=(1+Z)R1、Z(g)Z(h) の共役積も0、群乗法から R1 に関する cocycle。偏極から Z(cgc^{-1})=−Z(g)^t は (1+Z)^{-1}=1−Z を代入。inertia で双方1、局所条件は locLemma（nilpotent augmentation、II²=0、異なる局所指標の剰余、ordinary product の消滅、既存三角化を使用）。q 成分は epC' なので Lifts を得る。[Claim2.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/Claim2.lean)：DualM の μ_k に対する κ の係数 c_kj=μ_k(m_j)、phDec→defUTest→defUConj→defUPush→defULift の合成。α'_j=Σ_k c_kj α_k∈Tp とすれば α'_j(b)=Φ(bm_j)−r(b)Φ(m_j)、Lifts(alC(α'_j))。ここで locDual/locLemma/ρ1Tri 自体の全供給は未監査として残す。

#### 3. Selmer 次元の上界と関係式

[LaInj.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/LaInj.lean)：laC(μ)=dY なら群元上 μ(pr1 vr(g))=ρ(g)Y−Yρ(g)。R 線形 span へ半線形性で拡張。a=n なら N=0。a<n なら異ブロック単位位置 (0,a) に任意の y∈N を置いた行列は span 内、偶射影が零なので右辺0、左の当該成分 μ(y)=0。[ConjConst.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/ConjConst.lean) の alInj は α に対する一つの q 方向だけの DD テストを作り、alC(α)=dY なら vr の像が (1+ε'Y) で定数表現へ共役される（ε'^2=0）。conj_const が全 R スカラーのテスト値を定数に固定することから ε' 係数 α(b)=0。conj_const の trace 生成・ordinary 固有値固定の供給は残責務。

[DualEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/DualEx.lean)：K3 より μ∈La の laC(μ) は κ_j の線形結合 mod BdM、κ の独立性で係数 Cμ_j 一意。係数写像 C:La→F^g は線形、laInj で単射。La* の評価全射から m_j∈N を選び μ(m_j)=Cμ_j。任意 y∈N の評価は C の双対全射から Σ a_j C_j、r(b_j)=a_j を選ぶと全 μ が y−Σ b_j m_j を零化、差は mN。Nakayama（N 有限）から m_j が N を生成、基底とは主張しない。

[FirstOrderLiftConstantPart.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/FirstOrderLiftConstantPart.lean) の claim1：独立な α_i (i<e) で全 j の single_j(alC α_i) が Lifts なら lift1 により定数成分 alC α_i を持つ Sel1 の y_i を取る。追加の g² 元 w_ij は p の j 座標に κ_i（他の一次・定数成分0）。線形結合が coboundary dY のとき定数成分比較で Σ a_i alC α_i=d(Y_a)、alInj と独立性から全 a_i=0。従って Y_a は表現と可換かつ反対称。[InvEv.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/InvEv.lean)：h.p₀ 全射、点の t 冪での span から各 E_ii と可換（F で t を消去）、よって Y_a は対角。標数ℓ≠2 で対角の反対称成分は0。次に各 p_j 成分を比較すると Y_a=0 なので R1 の一次成分との交差項は消え、Σ_i b_ij κ_i=d(Y_pj)、κ の独立性で各 b_ij=0。従って e+g² 個が Bd1 modulo で独立、K1 で e+g²≤d。この +g² は単に変数の個数を加えたのではなく独立な Sel1 の族を構成した結果。

[LiftsSub.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/LiftsSub.lean)：lift の証人 Ψ を F 線形結合すれば SelZ の線形な cocycle、偏極、inertia、局所証人の条件と boundedness、q 成分等式が保たれる。[LinAlg.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/LinAlg.lean)：T=Tp、U⊂T^g を Lifts(alC(α_j)) で定義。K2 から任意 g+1 個の剰余類が従属、dim(T^g/U)≤g。従って U^⊥ の生成族 Φ_i (i<g) を取り（不足は0で補う）、φ_ij(t)=Φ_i(single_j t) とすると Σ_j φ_ij(a_j)=0 (a∈U)。W=∩_j single_j^{-1}(U)、claim1 に W の基底を入れて dim W+g²≤d。S=span{φ_ij}⊂T* の消滅空間は W に含まれる（全 Φ_i が各 single_j t を零化 ⇒ U の二重消滅）。dim T≤dim S+dim W。T* の S に対する補空間 C は dim C≤d−g²。φ_ij 全 g² 個をラベル付きで並べ、残り d−g² 個を C の生成族で補い X_a (a<d) が T* を張る。c_ij は F^d の互いに異なる標準基底ベクトルに取るので独立。φ_ij 自体が独立とは限らないが c の独立性は成立する。g=0 なら W=T、c 空、dim T≤d。[AlCSmul.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/AlCSmul.lean)：X_a を TpDual の評価全射で x_a∈m に、c_ij,a を O→F で持ち上げる。独立性は O/m_O≃F で保存。任意 b∈m の評価を Σ r_a X_a と書き、r_a の O 持ち上げで差が J（Tp の消滅判定）。従って m⊂(x_a)+J。各行 R_i=Σ_j(Σ_a c_ij,a x_a)m_j に対し Φ∈Ph の評価を取る。内側係数 b_j∈m だから r(b_j)=0、claim2 の α'_j で Φ(b_jm_j)=α'_j(b_j)=Σ_a c̄_ij,a X_a(α'_j)。α'∈U なので Σ_j が0。phSep で R_i∈JN。この生成・関係・独立な係数を第35回の presOut0/1 に渡す。

**判定。** Tp/La/Ph の双対と消滅判定、DD の積・共役・係数押し出し、claim1/2 の接続、g² 個の独立族、LinAlg と pres の関係供給を再計算した。locDual/locLemma/ρ1Tri、trLat、conj_const の trace 生成、lift1 と Kap の Selmer 供給、CohLim の K1/K2/K3 は残る。外部文献との完全照合も未完。PLANのみ追記、同一担当者の再計算と別観点再読、第三者独立査読・外部Lean全再ビルドは承認済み完了条件外。

### 横断監査第39回（2026-12-20）：局所ordinary補正・一次変形の持ち上げ・trace格子

固定版40e56bab。第38回の locDual/locLemma/ρ1Tri、lift1、trLat、conj_const の条件付き供給を掘り下げる。F は分数体、R は可換 F 代数、e:R→F は augmentation、I は平方零イデアル。n 次表現の既知の局所旗、相異なる剰余指標、ordered ordinary relation、点の生成条件を入力とする。

#### 1. 順序付き積から固有射影への変換

[TriProdZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/TriProdZero.lean)：上三角行列 M_0,…,M_(n−1) が (M_i)_ii=0 を満たすとする。先頭 m 個の積 P_m の第 j 列は j<m で零という帰納。P_(m+1),ij=Σ_k P_m,ik M_m,kj において j≤m、k<m は帰納仮定、k>j は上三角性、残る k=j=m は対角零。m=n で全積0。各 M_i が冪零とは仮定しない。[OrdExt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/OrdExt.lean) は群元ごとの積関係を群環の各引数へ多重線形拡張する。積の因子順序は変更しない。

[EqLagIff.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/EqLagIff.lean)、[LagCoi.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/LagCoi.lean)、[LagMap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/LagMap.lean)：可換係数環上の（非可換でもよい）代数の元 P が ∏_i(P−a_i)=0、各 a_i−a_j が i≠j で単元とする。L_i(X)=∏_(j≠i)(X−a_j)/(a_i−a_j) と置けば L_i(a_k)=δ_ik、(P−a_i)L_i(P)=0。任意の q について q(X)−q(a_i) は X−a_i で割れるので q(P)L_i(P)=q(a_i)L_i(P)。各 X−a_i は差が単元ゆえ互いに素、1−Σ L_i は全因子で割れ、従って積で割れる。f_i=L_i(P) は和1、f_if_j=δ_ij f_i、Pf_i=a_if_i。環写像で係数・P・単元の逆元を写せば同じ Lagrange 射影、特に法 I での合同が保たれる。

[LagTriangular.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/LagTriangular.lean)：ρ,χ_i を群環写像とし、全引数 y_i について ∏_i(ρ(y_i)−χ_i(y_i))=0。a_i=χ_i(z) が対ごとに単元差を持つ z を固定。b<a に対し第 a 因子だけ y、残り z とし、左から f_a、右から f_b を掛ける。前方 j<a の因子は左側で χ_a(z)−χ_j(z)、後方 j>a は右側で χ_b(z)−χ_j(z) に縮約され、全て単元。消去して f_a(ρ(y)−χ_a(y))f_b=0、直交性で f_aρ(y)f_b=0。同じ操作で a=b=i は f_iρ(y)f_i=χ_i(y)f_i。順序を交換せず下三角成分と対角作用を確定。

#### 2. 平方零変形の局所旗補正

[LocLemma.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/LocLemma.lean)：剰余指標 eψ_(0,i) は対ごとに異なるので相異なるモノイド準同型の線形独立性を使用（Dedekind 型補題を入力）。従って評価ベクトルの F-span は F^n、無限体 F の相異なる n 個の値を目標に有限 F 線形結合 z を選ぶ。ρ_1−ρ_0 と ψ_1−ψ_0 の成分が I に入ること、必要な行列とスカラーが部分代数 E に入ること、基準表現の三角性はこの結合で保存。e(a)≠0 の元は a=e(a)(1+u)、u は冪零なので有限等比級数で逆元を得る。元と係数が E に入るなら逆元も E に入る。従って両表現の z の指標値は対ごとに単元差、Lagrange 射影 f_i,f'_i を E 内で構成し f'_i≡f_i mod I。

Y=1−Σ_i f'_i f_i∈M_n(I)∩E、Y²=0。S=1−Y=Σ_i f'_i f_i とすると Sf_i=f'_i S（両族の直交性）。S^{-1}=1+Y で (1+Y)f'_i(1−Y)=f_i。ρ_1−ρ_0∈M_n(I) と I²=0 により
(1+Y)ρ_1(g)(1−Y)=ρ_1(g)−(ρ_0(g)Y−Yρ_0(g))。
よって補正後の M(g) は旧 f_i に関して下三角成分0、対角作用 ψ_(1,i)。旧局所基底 w で f_i は上三角かつ (f_i)_ii=1（多項式の対角評価）。V の第 i 列を f_i e_i とすると V は上単位三角、det V=1、f_i V=V E_ii。V^{-1} M V の三角性と対角値は前節の corner 関係から従い、V,V^{-1} も上三角で対角1だから元の w 基底でも同じ。ここで基底変換の正則性を明示。差 M−ρ_0 に右から ρ_0(g)^{-1} を掛けると
w^{-1}[(ρ_1ρ_0^{-1}−1)−(ρ_0Yρ_0^{-1}−Y)]w
は上三角、対角に ψ_(0,i)(g) を掛けた値は ψ_(1,i)(g)−ψ_(0,i)(g)。ψ_(0,i) は群指標なので単元。

[DefUSel.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/DefUSel.lean) の locDual：d:R→F が augmentation a に関する導分で d(1)=0 なら r↦a(r)+εd(r) は F[ε]/(ε²) への環写像（Leibniz 展開）。定数項は偶ブロック、ε項は所定の偶または奇ブロックという条件は行列積で閉じる：偶×偶は偶、偶×指定ブロックと指定ブロック×偶は同じ指定ブロック、ε²=0。局所指標スカラーの所属も hdχ で確認。上記 locLemma をこの部分代数に適用し Y の ε係数を取ると、ε成分が所定ブロックで局所下三角消滅を満たす。χ_i(g)=1 の場合は基準も1、対角差0。このため selGen の局所条件が、単なる一次 cocycle の一般論ではなく実際の ordinary relation から従う。

#### 3. 一次持ち上げの局所整合

[OddDiag.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/OddDiag.lean)：w が旧 parity 射影 P と新 parity 射影 Q を Pw=wQ で結ぶなら Qw^{-1}=w^{-1}P。奇行列 Z は同一 parity の成分が0、w^{-1}Zw は新 parity に関して奇、特に対角0。各成分の和でも確認できる。[InverseWeylLiftEqPair.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/InverseWeylLiftEqPair.lean)：ε_j ε_i=0 とし R1(g)=(1+Σ ε_j κ_j(g))ρ(g)、局所 W1=(1−Σ ε_j Y_j)w、Wi1=w^{-1}(1+Σ ε_j Y_j)。κ の cocycle 条件で R1(gh)=R1(g)R1(h)、転置条件で偏極、inertia の消滅で無分岐条件。W1,Wi1 は互いに逆。Wi1 R1 W1 の ε_j 係数は w^{-1}(κ_j−dY_j)ρw で、局所条件により上三角、奇 parity により対角0。従って旧対角指標は変化しない。

[LowerEntriesZeroOfCommutingTriangular.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/LowerEntriesZeroOfCommutingTriangular.lean)：上三角 T(g) の対角 ψ_i(g) が対ごとに異なるとする。T(g)Y−YT(g) の下三角が全 g で0なら Y も上三角。i>j に対し m=n−i+j の昇順に帰納し、(TY)_ij の k<i は T の三角性、k>i は Y_kj の小さい m で消え、(YT)_ij の k>j は T の三角性、k<j は Y_ik の小さい m で消える。残る (ψ_i−ψ_j)Y_ij=0 に分離する g を選び体上で消去。localInvariants_eq_zero は w 基底で dY(g) に T(g) を掛ければこの commutator になることを使用。

[FirstOrderMatrixMemSquareZero.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/FirstOrderMatrixMemSquareZero.lean) の lift1：DD の成分を (a,p,q,h) とし、SM は q=h=0 の部分代数。q_j=1 のみのスカラー e'_j で SM 元を掛けると q 成分は a の j 座標への挿入、h 成分は p_j。従って SM の等式は a と全 e'_j 倍で検出できる。z∈SelP の単一座標挿入それぞれの Lifts 証人 Ψ_j（a=p=0）を取り、q_i(Ψ_j)=δ_ij z とする。y=mk1(z,(h(Ψ_j))_j)∈SM は e'_j y=Ψ_j。R1 と逆も SM に入るので cocycle、転置、inertia の式は定数項で z、e'_j 倍で Ψ_j の条件に還元。分母の有界性は有限成分から従う。

局所では z の証人 Y、Ψ_j の証人 Y_j を選び Q_ji=q_i(Y_j)−δ_ij Y。局所下三角条件の q_i 成分を比較すると dQ_ji の局所下三角が0、前段で w^{-1}Q_ji w は上三角。EY=Σ ε_i Kap.Y_i(v)、corr_j=(1−EY)mk2(Q_j)(1+EY) と補正する。q_i(corr_j)=Q_ji、Wi1 corr_j W1=mk2((w^{-1}Q_ji w)_i) は上三角。局所の R1 と逆の対角指標の積は1なので corr_j の共役差は上三角かつ対角0。従って Y_j−corr_j は局所条件を変えず q_i=δ_ij Y。共通の Y'=mk1(Y,(h(Y_j−corr_j))_j) を組み立てると e'_jY'=Y_j−corr_j。局所下三角と mu 上の対角の消滅を a と e'_j 倍で確認できる。こうして第38回 claim1 の lift1 が供給される。既知の κ_j の局所証人・相異なる指標・SelP 条件自体は入力。

#### 4. trace 格子・完備環への定数性の伝播

[TrLatRange.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/TrLatRange.lean)：A=K[[t]]、点 f:B→A、テスト環 R、H=ker(e)、H^N=0、φ:B→R は θ の制限。φ(b)−f(b)∈H、任意 a∈A の φ と f の同時純係数持ち上げ（oo_A）を使用。B Noetherian より ker f=(g_1,…,g_r)、φ(g_i)∈H。M0=A[φ(g_i)] は有限 A 加群：次数が N 以上のモノミアルは0。各 b を b'=純係数持ち上げ(f(b)) と b−b'=Σ c_i g_i に分ける。各 φ(c_i) を M0 で H^k 精度近似できるなら φ(b) は H^(k+1) 精度で近似できる（誤差に φ(g_i) を掛ける）。k=0 から帰納し k=N で厳密に φ(B)⊂M0。

URep の有限 B 部分加群 P の生成行列の各成分の θ 像の A-span を E とし、θ(P の各成分)⊂M0E。Q=M0+M0E は有限生成、P0=Q∩(A·1+H) は A Noetherian 性で有限生成。[AdjoinNilFinite.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/AdjoinNilFinite.lean)：P0 の各元 a+h は (X−a)^N で消える整元。従って有限個の加群生成元で生成した可換代数 M=A[P0] は有限 A 加群。a または1−a が単元、冪零項の加減は単元性を変えないため局所性も得る。φ(B) と θ(vr(g) の成分) は剰余値が A に属すので P0 に入る。P'=ME は有限で M 倍に閉じ、θ(P 成分) を含む。点 f は局所なので φ(m_B)⊂tM+(H∩M)。積を j+N 回展開すると H 因子≥N なら0、それ以外は t 因子≥j、ゆえ φ(m_B^(j+N))⊂t^jM。[TrBndDen.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/TrBndDen.lean) と合わせ、有限格子の各成分の線形汎関数に一様な t^s 分母を選び、URep.cont の m_B^(j+N)P 差を t^jP' に送る。分母除去後の法 t^j の局所定数性が従う。任意の群元について別々に分母を選ぶだけではない。

[TrConst.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/TrConst.lean)：φ と定数写像 ψ=f が pairVals（determinant係数・局所指標）、補助素点 U,y、点変数 s と O 上で一致すると仮定。点の生成条件 P.gen で任意 b を法 m_B^max(j,j') でこの生成代数の元 a に近似。φ(b−a)∈t^j M（j' は格子の評価）、ψ(b−a)∈t^j A（f の局所性）。差 φ(b)−ψ(b) は全 j で t^j M、有限 A 加群の Krull 交叉定理で0。Bh 上では θ(m_Bh^N)=0（augmentation が m_Bh を零化、H^N=0）。dense の精度 N で sx−a∈m_Bh^N、s∉ker f と近似し、θ(x)=f(a)/f(s) は定数。x∈m_Bh なら augmentation 0 で θ(x)=0。任意 x から rF(x) の OO 持ち上げを引くと m_Bh に入り、θ(x)=rF(x) が従う。

#### 5. 共役で固定される全係数

[ConjConst.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SelmerScaling/ConjConst.lean)：テスト表現が定数表現と共役なら特性多項式一致で determinant係数が固定。局所指標 c_i(g) について定数表現を旧局所基底で上三角にし、ordered product の第 i 対角を評価する。対象 g_i=g とし j≠i に分離する g_j を選べば ψ_i(g_j)−c_j(g_j) は非零剰余を持ち単元。積0から残る ψ_i(g)−c_i(g)=0。補助素点の Frobenius P は相異なる固有値 a_i を持つ。非零固有ベクトル v_i に ∏_j(P−c_j) を作用させると ∏_j(a_i−c_j)v_i=0、v_i の非零座標はテスト環でも単元。j≠i の単元因子を消して c_i=a_i。tame 行列は定数側で1、関係 ∏_(j≠i)(P−c_j)(τ−1−y_i)=0 を v_i に作用させて y_i=0。同じ固定点の s と O は TestVal が固定する。前節の TrConst により θ は Bh 上で定数。第38回の alInj に戻り、ε' 方向の変形が coboundary なら (1+ε'Y) による共役で定数化でき、全係数の ε' 成分 α が零。従って必要な単射を得る。

**判定。** 局所ordinary補正・平方零旗の移送、lift1 の局所証人の補正、有限trace格子の構成と分母制御、定数共役から alInj への係数生成経路を再計算した。ここで用いる点の生成・既存旗・固有値分離、Kap の Selmer 条件と CohLim の K1/K2/K3、群表現の有限生成等は別責務。固定版の内部整合を監査したもので、原論文との全照合や無条件証明を主張しない。PLANのみ追記、同一担当者の再計算と別観点再読、第三者独立査読・外部Lean全再ビルドは承認済み完了条件外。

### 横断監査第40回（2026-12-20）：CohLim の K1/K2/K3・有限レベルの Selmer 条件から極限へ

固定版40e56bab。[CohLim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/CohLim.lean) は T.B1 k D0, T.B2 k, T.ProL, T.Eig x al と点 x・Kap k、Lim T を入力とし、GalOut の K1/K2/K3 を供給する。以下、これらの有限レベル仮定が既に供給された場合の数学的移送を検証する。T.B1/B2 の無条件成立や補助素点・点の存在自体は結論ではない。A=K[[t]], A_m=A/(t^m), K は有限体、Q=|K|>1、g=k.g。

#### 1. 有限商での cocycle の安定性

[SubgroupQuot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/SubgroupQuot.lean)：コンパクト位相群 P が位相的有限生成なら、開部分群 H は有限指数。有限生成稠密部分群 D に対して D∩H も有限指数ゆえ Schreier の定理で有限生成、H の開性から H 内で稠密。連続全射の像も有限生成族の像が稠密生成する。従って Λ.Ph0 および Λ.G.Γ, Λ.G.G₀ の TopFG が供給される。

[AmFin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/AmFin.lean)：A_m の加法群は最初の m 係数への写像により K^m と同型（任意係数列を次数<m の多項式で持ち上げ、核は (t^m)）。従って |A_m|=Q^m、t は冪零。[MapEta.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/MapEta.lean) の DD の成分 (a,p_i,q_i,h) は有限個、還元は成分ごとの環写像で、DD(A_m,g) も有限環、t は冪零。[RhoHom.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/RhoHom.lean)：一次表現 ρ1 の乗法性は前監査の cocycle と ε_i ε_j=0、各成分の adic 連続性は有限和・積・係数写像で保存。t^m=0 の係数環では m 精度の局所定数性が元の局所定数性になる。行列全体の局所定数性は有限成分の同時成立。

[CocFin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/CocFin.lean)：有限環 R 上の局所定数 cocycle z(uv)=z(u)+ρ(u)z(v)ρ(u)^{-1} は z(1)=0、z(u^{-1})=−ρ(u)^{-1}z(u)ρ(u)。二つが有限稠密生成族で一致すれば一致集合は部分群、局所定数性で閉なので全群。従って有限生成族上の値への写像は単射、候補数有限。ρ は固定。同じ有限環 R 上でも、連続性や TopFG を除いて全 cocycle が有限とは主張しない。

[EventuallyFactorThroughTowerIffLimit.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/EventuallyFactorThroughTowerIffLimit.lean)：P=Λ.Ph、P0=Λ.Ph0 上の局所定数 c の右安定化部分群 S={k:∀u,c(uk)=c(u)} は部分群。コンパクト性から c の有限個の開閉ファイバーを得る。各ファイバーに右から掛けても内部に留まる 1 の近傍を選び有限交叉を取ると S は開。P0 は開、S の P への像も開、その normal core V は開正規（有限指数）。全射 π に関し c が π|P0 を経由する iff ker(π|P0)⊂S：十分性は原像を選んだときの独立性、必要性は右不変性。ker π⊂P0 かつ正規なのでこの条件は ker π⊂V と同値。Λ.ker_lim V の eventually 等式 ker π_N∨V=ker π_o∨V で有限レベルと極限の因子化が同値になる。

[EventuallyFactorizationCompatibleWithLocalMaps.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/EventuallyFactorizationCompatibleWithLocalMaps.lean)：コンパクトな有限個のファイバーを右不変にする開正規 V を取り、φ/φu/ph/ta の close 条件（共通原像 u,u' が u^{-1}u'∈V）から両側の因子化の値が一致する。[EventuallyLocallyConstantCompTowerEq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/EventuallyLocallyConstantCompTowerEq.lean) では G0 の左近傍を同様に選び、p_lim の差 a b^{-1}∈V に対して固定表現の値 ρ(a)=ρ(b) を得る。左右の差を混同しない。[LcOfAdic.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/LcOfAdic.lean) の t1 は有限係数で固定作用の全候補 cocycle を P0 上に引き戻し、CocFin で有限とした上で各 eventually 条件の有限交叉を取る。従って N を z に依存させる必要がない。η の整合で π_N,π_o の P0 への制限は全射、c の共役も共通群の元 ct で比較。SelZ のブロック、cocycle、転置、inertia、局所証人の条件は両側の引き戻しの一致から移送され、局所定数性はコンパクトから Hausdorff への連続全射が quotient map であることによる。よって有限レベル・極限の SelZ が共通 P0 上の値として双方向に対応する。

#### 2. K1：有限個数評価から独立族の次元上界

[TaylorWilesFirstConditionAtLimitOfGroupCondition.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/TaylorWilesFirstConditionAtLimitOfGroupCondition.lean)：精度 m を固定し t1 と T.B1 の eventually を交叉。π_o0 全射だから極限 Sel1→P0 上の関数への引き戻しは単射、像は有限側 Sel1 の引き戻し像に含まれる。有限性と |Sel1_o|≤|Sel1_N|。境界 Bd1 は許容行列 Y の dY であり有限係数で Y は有限候補。同じ Y を両側で使用し固定作用が一致するので、今度は |Bd1_N|≤|Bd1_o|。従って |Sel1_o(A_m)|≤|Bd1_o(A_m)| Q^(m D0+C')。指数定数 C' は m に依存しない。m ごとに別の N を選ぶことは許される。

[CoefficientsBoundedOfSelmerBoundary.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/CoefficientsBoundedOfSelmerBoundary.lean) と [ComapPowLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ComapPowLe.lean)：積分 Sel1 の境界を法とする独立族 z_i (i<e) を固定。V は W1 に属し Y^t=−Y の行列、M=A^e×V、M'=M_n(DD(A,g)) は有限 A 加群（A Noetherian）。f_u:M→M' を f_u(c,Y)=Σ c_i z_i(u)−dY(u) とする。Hom_A(M,M') は有限 A 加群（有限表示を用い有限直積への埋込み）、従って全 u の f_u の張る部分加群を有限族 v_1,…,v_r で生成できる。Φ=(v_i)_i と置く。独立性で ker Φ の c 成分は零。Artin–Rees を im Φ⊂(M')^r に適用し、定数 C があり Φ(x)∈t^(m+C)(M')^r なら Φ(x)∈t^m im Φ、よって x∈ker Φ+t^m M（t^m im Φ の元の原像を選んで差を取る）。全 f_u が同じ精度で消えれば Φ にも成立。法 t^m で境界なら、K 線形な係数商の section により許容 Y を A へ持ち上げる。section は加法的なので Y^t=−Y と零成分が保たれ、表現・dY の還元可換性から全 f_u∈t^m M'。従って各 c_i∈(t^(m−C))。m≤C は t^0=1 で自明。

[SelLin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SelLin.lean)：SelZ と Bd は A 部分加群（局所証人を同じ係数で線形結合）。[SelRed.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SelRed.lean)：DD の成分還元が ρ1,w1,wi1 と可換なので SelP/Sel1/Sel2 の全条件を保存。[CoboundaryFirstSubsetSelmerFirst.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/CoboundaryFirstSubsetSelmerFirst.lean)：W1 の乗法・偏極の転置、inertia で ρ1=1、局所証人 Y 自身を使うことで Bd1⊂Sel1。[FirstCohomologyBoundOfBoundaryBound.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/FirstCohomologyBoundOfBoundaryBound.lean)：各 A/(t^(m−C)) の代表を選び、(b,c)↦red_m(Σ c_i z_i)+b を Bd1_m×(A/(t^(m−C)))^e から Sel1_m へ送る。等像なら差が Bd1_m で前段より各係数差は t^(m−C) の倍数。従って剰余係数 c=c'、同じ代表を選んだため b=b'。単射から
|Bd1_m| Q^((m−C)e) ≤ |Sel1_m| ≤ |Bd1_m| Q^(mD0+C')。
Bd1_m は0を含み正の有限個数。Q>1 なので (m−C)e≤mD0+C'。もし e≥D0+1 なら m=C+C D0+C'+1 とすると左下界と右上界の差は少なくとも1で矛盾。従って e≤D0=K1。有限商で独立性が完全に保存されるとは仮定せず、Artin–Rees による一定精度損失を明示した。

#### 3. K2：有限レベルの係数単元と二次局所証人の極限

[TaylorWilesSecondConditionAtLimitOfGroupConditio.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/TaylorWilesSecondConditionAtLimitOfGroupConditio.lean)：各 m の SelP の (g+1)×g 族を t1 で有限側へ移す。同じ N で Sel2 の逆方向 t1 と T.B2 が成立する eventually を取る。有限側の c_i∈A（少なくとも1個が単元）、Ψ_N∈Sel2 の式 q_j(Ψ_N)=t^C Σ_i c_i z_ij を共通群上で引き戻し、π_o0 の全射により極限側 A_m へ移す。C は m に依存しない。[SelmerSecondExistsUltrafilterLimit.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SelmerSecondExistsUltrafilterLimit.lean)：m ごとの Ψ_m を DD 成分ごとの剰余写像の全射で積分係数へ持ち上げ Z_m とする。固定 j で m≥j なら red_j Z_m∈Sel2(A_j)。これは有限集合（CocFin と開部分群の TopFG）。atTop より細かい超フィルター U により有限集合の一つの値を eventually 取る。その代表添字 μ(j) を選び、Ψ の t^d 係数を Z_{μ(d+1)} の同係数とする。固定精度 j で d<j の有限交叉により red_j Ψ=red_j Z_m が全群元について eventually 成立。群元ごと別々の超フィルターを選ばない。

[SelmerSecondClosedUnderLimits.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SelmerSecondClosedUnderLimits.lean)：全 j で red_j Ψ∈Sel2。DD の成分ごとの t 進分離性で parity、cocycle、転置、inertia の式を移す。連続性は red_j Ψ の局所定数性（t の j 乗が零）から積分係数の各 j 精度の局所定数性。局所条件の存在量化には別の議論が必要：各精度 N の局所証人 Y_N を積分係数へ持ち上げ、固定局所点 v ごとに有限行列成分の係数を超フィルターで極限 Y に取る。各精度 j で N≥j と red_j Y_N=red_j Y が同時成立する N が存在。局所補正式は係数還元と可換、N での零成分を j に還元する。全 j の分離性で Y の W2 所属と下三角・指定 inertia 対角の零を得る。精度ごとの任意証人が最初から互換と仮定していない。

[SecondCohomologyBoundOfBoundaryBound.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SecondCohomologyBoundOfBoundaryBound.lean)：各 m の係数 c_m,i も K が有限なので同じ U で係数ごとに極限 c0_i∈A を取る。単元添字 i(m) は有限集合だから一定 i0 が eventually 選ばれる。法 t の極限で c0_i0 の定数項≠0、従って単元。各精度 J で (i) red_J Ψ=red_J Z_m、(ii) 全 i の c_m,i≡c0_i mod t^J、(iii) m≥J を交叉。q_j(Ψ)−t^C Σ c0_i z_ij を Z_m と c_m,i の二つの中間式で分解すると三差がそれぞれ t^J で割れる（有限商の等式は m≥J で J へ還元）。全 J により積分等式。t^C c0_i0≠0 なので非零係数族と一つの Sel2 証人が得られ K2。係数族に必要なのは非零であり、t^C を掛けた後も単元と主張しない。

#### 4. K3：補助 tame 元の消滅から基準群への降下

[OdComm.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/OdComm.lean)：整域 A 上の偶行列 P が相異なる n 個の固有値を持ち、奇行列 Z が P と可換とする。A→分数体→代数閉包へ単射移送すると、P の特性多項式が separable。一般化固有空間の次元は各≤1、その和は全空間。P と可換な行列は各空間を保ち、1 次元上スカラーとして作用するので中心化環は可換。偶ブロック射影 E=diag(1_a,0) は P と可換、よって Z E=E Z。異ブロック成分はこの等式で0、同一ブロック成分は奇条件で0。単射で元の Z=0。

[KerOo.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/KerOo.lean)：K を Λ.ta_j の閉正規生成部分群とする。任意の開正規 O⊂Λ.G.Γ に対し W=K O（sup）、V=π_o^{-1}(W) は開正規。G0 は TopFG の商なので、V と同じ有限指数の開部分群は有限個（有限群への連続準同型が有限、余類作用で有限指数部分群を数える）。ker_lim, ta_lim とこれら有限個の正規部分群への p_lim を交叉して N を選ぶ。ker π_N⊂V となり、π_N(V) は開正規（コンパクト・Hausdorff への商写像）。ta_lim で各 T.ta_N,j が π_N(V) に入る。T.ProL により有限側の基準群への核は tame 元の閉正規生成に含まれるので ker((T.h N).p)⊂π_N(V)。f_N=(T.h N).p∘π_N は全射、ker f_N⊂V なので f_N(V) は V と同じ指数の開正規部分群。x∈ker Λ.h.p を π_o(u)=x と持ち上げると、p_lim を f_N(V) に適用して f_N(u)∈f_N(V)、従って u∈V。x∈W が全 O で成立し、profinite 商の開正規分離性から x∈K。逆包含を必要としない。T.ProL と有限側の核生成条件自体は入力。

[CocKer.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/CocKer.lean)：cocycle z が s⊂ker h.p₀ の各元で零とする。H={u:h.p₀(u)=1,z(u)=0} は cocycle と逆元公式で部分群。通常の共役は z(uku^{-1})=z(u)+ρ(u)z(u^{-1})ρ(u)^{-1}=0 (k∈H)、複素共役は z(c k c^{-1})=−z(k)^t=0。η が±1 の二分岐で H の全群への像は正規。z の零点集合は全 t^m 精度の零ファイバーの交叉で閉、h.p₀ の核も閉。従って s の閉正規生成を含み、ker h.p₀ で z=0。原像 u,u' が同じ基準群元へ写るなら u^{-1}u'∈H で z(u')=z(u)、よって基準群へ降下。[SecondSelmerSpanBoundAtAllLevels.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SecondSelmerSpanBoundAtAllLevels.lean) の sel_iff/bd_iff で adic 連続性は quotient map、局所条件は φ/φu の可換性、cocycle と境界の条件は全射で双方向に移す。

[KoszulThreeOfDet.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/KoszulThreeOfDet.lean)：Λ.ph_j と Λ.ta_j が可換、ρ(ta_j)=1、ρ(ph_j)=ρ(T.sg_j)。cocycle の二通りの積展開を比較して z(ta_j)=ρ(ph_j) z(ta_j)ρ(ph_j)^{-1}。z∈SelM なら奇、ρ(ph_j) は偶、T.Eig で固有値が相異なるから OdComm で z(ta_j)=0。KerOo と CocKer により z は基準群の SelM に降下。Kap.gen の仮定 t^s y−Σ c_j κ_j∈BdM を引き戻し K3。ここで生成は t の冪を掛けた後であり、Kap.gen 自体は仮定のまま。

**判定。** CohLim の K1/K2/K3 への移送を再計算：有限 cocycle の同時安定性、Artin–Rees による独立係数の精度損失、個数の指数比較、超フィルターでの単元添字と局所証人の確保、tame 元の消滅と閉正規核を通じた降下。これで前監査の GalOut に対し CohLim を入力する箇所の内部証明を追跡した。一方、T.B1/B2/ProL/Eig と点 NP/Kap の存在・有限レベル条件の供給、Lim T の構成、RRObj の存在、piKer・A.ex・NonssT、外部原典との対応は残責務。PLANのみ追記、同一担当者の再計算と別観点再読。独立第三者査読・外部Lean全再ビルドは承認済み完了条件外。

### 横断監査第41回（2026-12-20）：RRObj の普遍変形環と有限レベルからの表現可能性

固定版40e56bab。第33・34回の RRObj の存在を供給する。実定理 rrEx は [FiniteOpenHomsToFiniteGroup.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/FiniteOpenHomsToFiniteGroup.lean) にある。O は完備 DVR、剰余体 k は有限、標数 ℓ。P=Λ.Ph0、p=Λ.h.p₀∘πo0 は基準群への連続全射。Tup は determinant law D、局所指標 ψ、s、U、y の組であり、ここで最初から ordinary 関係・パッチ消滅関係を課した変形環ではない。

#### 1. 有限性と一様接空間分離

[FiniteOpenHomsToFiniteGroup.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/FiniteOpenHomsToFiniteGroup.lean)：TopFG の群から有限群 Z への開核準同型は有限稠密生成族上の値で決まる。二つの一致部分群は開核の交叉を含むので開かつ閉、生成族を含めば全群。したがって有限個の候補。開部分群の TopFG は第40回の SubgroupQuot で供給され、PhiCond(P,ℓ) が成立。基準残余指標 χ_i の p による引き戻しは p 全射により相異なり、開核性は連続性で保存。対角行列の determinant law の comap は引き戻し指標の積から得る law と一致（群環準同型がスカラーと群元上で一致するため任意係数代数上で成立）。局所群の PhiCond は T.phiV を使用。

[GammaOneGammaZeroHomogeneousCocyclesFinite.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/GammaOneGammaZeroHomogeneousCocyclesFinite.lean)：Z1(χ,ψ) の a(uv)=χ(u)a(v)+a(u)ψ(v) を考える。H=kerχ∩kerψ は開正規。H 上で a は加法準同型となり、k の有限 F_ℓ 基底の各座標は開核準同型 H→F_ℓ。PhiCond で有限個。有限商 G/H の代表 r の値と H 上の座標を固定すれば g=r h に対して a(g)=χ(r)a(h)+a(r)ψ(h) が一意。従って Z1 は有限、次元の和を h として MultFree の上界を得る。[UnivDetMf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/UnivDetMf.lean) はこの MultFree と有限剰余体に対する [FinE.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/FinE.lean) を使って残余 Cayley–Hamilton 商の有限生成を供給。FinE 内の f_level/f_limit の生成元数評価は残るが、単に残余表現が有限像だから CH 商も有限と推論してはいない。

[ClosureIdeal.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/ClosureIdeal.lean) の u_tan：J=closureIdeal(m_k,Dbar.CH) とし H={g:[g]−1∈J}。CH 商が有限集合なので、各非零類に対し J の定義のある精度・開正規部分群でその類が消えないことを選ぶ。有限交叉した開正規部分群の元の [g]−1 は全非零類と矛盾するため H に属し、H は開。PhiCond で H→F_ℓ の全開核加法準同型の核の交叉に含まれる開正規 U⊂G を選ぶ。任意の ℓ 倍が0の加法群 M は F_ℓ 線形空間。開核 ψ:H→M が U 上で非零なら非零ベクトルを F_ℓ 双対で分離し上の交叉と矛盾。これが frat の一様性。

D を双対数 k[ε]/(ε²) 上の任意の変形とする。D の連続性から個別の開正規 H_D が [h]−1 を Kills に入れる（m²=0）。係数還元 π について J の元を D.toDet.ker の元へ持ち上げる：J⊂span(Dbar.CH, [h]−1 for h∈H_D)（k の極大イデアルは0）、CH の係数変換 g_chmap、CH⊂det kernel と H_D の消滅から各生成元が持ち上がる。全射 π による両側イデアル像は両側イデアルなので全 J へ拡張。H の [h]−1 の det 商での類は π の核の元 e_h で表せる。π の核の積は係数ごと ε²=0 なので e_h e_{h'}=0。従って [hh']−1=([h]−1)+([h']−1)+([h]−1)([h']−1) の商で最後が0、H→det 商の加法群への準同型。ℓ 倍は0、核は H_D∩H を含むので開。frat で U の像が0、すなわち全 D で U が Kills。[UQuot.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/UQuot.lean) の exists_comap_quot：群商写像の群環への拡張は全射、代表選択の加法 section σ に対し x−σ(fx) は各群元差 [g]([h]−1) の有限和。従って核は det kernel に入り d_factor で law が降下。U は全双対数変形に共通なので有限座標 (i,gU), 1≤i≤n で双対数変形を分離できる。個別の H_D を共通と見なしていない。

#### 2. 有限群の determinant law と有限精度の普遍対象

[UPoly.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/UPoly.lean)、[DiffTwoNatural.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DiffTwoNatural.lean)：有限群 H の群環の任意の元は H 個の係数を持つ。自然な次数 n の law は一般係数 X_g 上の値 P(X_g) で決まる。斉次性から次数 n のモノミアルのみ（別変数 b で P(bX)=b^nP(X) の係数比較）。有限個の係数 a_ν を未知数とし、残余係数 ā_ν の O への持ち上げ c_ν を固定、a_ν=c_ν+Z_ν とする。単位の式 P(δ_1)=1、積の式 P((Σ_a X_a Y_(a^{-1}g))_g)=P(X)P(Y) を一般変数で課す。両式の差の全係数で生成したイデアル J は残余 law の恒等式により極大イデアルに含まれる。O[[Z_ν]]/J は非零の IsCO。任意の係数代数 S で D_S(x)=P((x_g)_g) と評価すると積は群環の畳み込み係数公式、単位・自然性・斉次性も成り立つ。任意の変形の係数差は極大イデアル、co_ev で唯一の評価写像を作り J を零化する。逆も係数で一意。u_fin の表現可能性は有限群の場合のもので、無限群を有限個の群元で代数的に生成すると仮定しない。

[UnivDet.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/UnivDet.lean)：σ=Fin n×G/U の有限分離座標、S=O[[X_σ]]、m_S をその極大イデアルとする。D の座標から残余持ち上げを引いた元への評価 F_D:S→A は唯一。Gen(D) は二つの A→k[ε] が全 D 座標で一致すれば同一という性質。分離座標と Gen(D) から F_D の像が相対余接空間を生成：もし生成しなければ相対余接の非零双対を ε 係数とする二つの写像で区別できる。co_span/co_surj により F_D は全射（完備性が必要）。

m_A^(N+1)=0 の二つの変形を取り、個別の開正規核の交叉 K で有限群 G/K の law に降ろす（UQuot）。u_fin の R_f から A,A' への写像 f,f' を取り、B=R_f/(ker f∩ker f') とする。B は非零（1 はどちらの核にも入らない）、m_B^(N+1)=0（両写像が極大イデアルの冪を保存）。有限群の普遍性と商の全射で Gen(E) を満たす共通変形 E を得る。Gen を満たす任意の N レベルの B は S/m_S^(N+1) の商、よって有限で個数に上界。残余体が候補なので空でない。最大個数の A_N を選び、任意 A' と上の共通 B を作ると B→A_N は Gen(A_N) から全射、|B|≤|A_N|（最大性）だから同型。逆を介して A_N→A' を供給。この時点では任意の A' への存在を確立し、最終の一意性は評価写像から得る。

#### 3. 無限精度の組立て

同じ有限変数 S からの全射 F_N:S→A_N、J_N=ker F_N。評価写像の一意性から M≤N なら transition g_NM∘F_N=F_M、J_N⊂J_M。m_S^(N+1)⊂J_N。A_(N+1)/m^(N+1) にも N レベルの普遍性を適用し、商写像∘F_(N+1) が F_N を経由する。x∈J_N なら F_(N+1)x∈m_A_(N+1)^(N+1)、F_(N+1) 全射で y∈m_S^(N+1) を同じ像に持ち上げ、x−y∈J_(N+1)。従って J_N=J_(N+1)+m_S^(N+1)。

J_∞=∩J_N。x∈J_N から x_k∈J_(N+k)、x_k−x_(k+1)∈m_S^(N+k+1) を帰納選択。完備 S で極限 x_∞、各 J_j は開かつ閉（冪を含む）、下降性から x_∞∈J_∞。x−x_∞∈m_S^(N+1)。従って J_N=J_∞+m_S^(N+1)。R=S/J_∞ は非零（J_∞⊂J_0 proper）、IsCO、A_N≃R/m_R^(N+1)。原コードでは φ_N:A_N→R/m_R^N と一段ずらした比較も使用し hρD で N+1 精度を戻す。N=0 は零商、残余体での比較は A_0 を使う。

[AevalNat.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/AevalNat.lean) の u_lim：互換 law D_N の各有限 support s 上の次数 n の多項式の有限係数を完備性で持ち上げ P_s とする。support を広げても評価が同じこと、乗法、単位、斉次性はまず一般係数多項式環上で全精度の一致から示す（係数が分離）。その後任意の A 代数への評価の自然性で移送する。任意の A 代数が I-adic 分離と仮定していない。こうして R 上に D、A_N への還元は D_N、各精度での局所定数性と残余 law が成立。任意の変形 D' の F':S→R' は各 R'/m_R'^(N+1) への写像が F_N を経由するので J_∞ の像が全 m_R'^(N+1) に入り0。R→R' を得て全精度で D'=D.map、分離性と coord_ext で一致。一意性は F' の一意性と S→R の全射。これは形式的な projective limit の存在だけではなく Noetherian な有限変数表示と連続性を保証する。

#### 4. 局所指標・余積・Tup

[UnivLift.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebra/UnivLift.lean)：行列 lift の双対数変形は PhiCond から有限、異なる組ごとに相違する群元を選び有限分離族。有限精度では共通 lift の組立てと Artinian 冪級数商の核の最小性を使用（UnivDet の最大個数法とは区別）。互換 F_N と J_N=J_(N+1)+m_S^(N+1) を構成、上と同じ Cauchy 持ち上げで行列の全成分を作り、全精度比較で単位・乗法・残余・連続性を確保。ここで finite_lift_dualNumber_of_phiCond と有限精度共通 lift の詳細は参照入力。[UniversalDeformationRingLocalCharacters.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/UniversalDeformationRingLocalCharacters.lean)：指標を 1×1 行列 lift と同定（群逆元から単元）。μ 上の固定値 th に対し差 ψ(g)−th(g) の生成イデアルを課す。残余指標が μ 上で固定値と一致する理由：μ の位相的 Abel 化像は ℓ-primary、ある ℓ^m 乗が閉交換子群に入る。両指標はこれを殺し、標数 ℓ の体で x^(ℓ^m)=1 ⇒ (x−1)^(ℓ^m)=0 ⇒ x=1。従って残余体に許容点があり、[UnivCond.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebra/UnivCond.lean) で商イデアルが proper、任意の許容写像が差を零化し唯一に降下する。

[CoCoprod.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/CoCoprod.lean)、[Coprod.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebra/Coprod.lean)：各 IsCO の極大イデアルの有限生成元により O[[X_v]]→B_v の全射を取る。全有限添字の変数を互いに素な名前で合わせた S' と、各核を rename した像の生成イデアル J'=Σ J_v S' を取る。元の核は極大イデアルに入り、rename は定数項を保存するので J' は proper。各 B_v→S'/J' を商の普遍性で構成、任意の B_v→R' の族から全変数の評価を作ると J' を零化し一意。局所指標環と determinant 環のこの余積で R1 を得る。剰余写像が共通 O 上で可換なので環写像による連続性と残余条件も保存。

rrEx の最終段：σ=Unit⊕((Fin q×Fin n)⊕(Fin q×Fin n))、R=R1[[X_σ]]。D,ψ は定数係数の inclusion で移送。s=X_0、U_ji=ut_ji+X_(1,j,i)、y_ji=X_(2,j,i)。各変数は定数項0だから極大イデアル、U−ut も同様。任意の Tup' に対し R1→R' は D',ψ' の普遍性で唯一、各 X の像を s',U'−ut,y' に指定して co_ev。逆に Tup を保存する写像は R1 上の制限が一致し、各変数像が一致するので co_ev の一意性。従って RRObj の存在を供給する。関係 ii の消滅と π の全射はこの普遍性のみから従わず別定理。

**判定。** rrEx の入力から普遍対象まで、有限分離座標・有限群 law の一般係数恒等式・有限個数の最大性・降下核の完備化・局所指標の商・有限余積・1+2qn 個の変数の普遍性を再計算した。FinE の f_level/f_limit、d_factor/d_gext 等の law 一般論、UnivLift の有限精度補題、基準残余データと Lim の供給は未解決として区別。次は piKer（CharpolyElementEqAevalGroupElement）と NonssT。PLANのみ追記、同一担当者の再計算・別観点再読。第三者独立査読・外部Lean全再ビルドは承認済み完了条件外。

### 横断監査第42回（2026-12-20）：determinant law の核と piKer の六関係

固定版40e56bab。第34回の近似消滅とは別に、第41回で構成した RRObj の特殊化写像 π が関係イデアル ii を正確に零化することを確認する。実定理は [CharpolyElementEqAevalGroupElement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/CharpolyElementEqAevalGroupElement.lean) の piKer。R=W.R、S=Spo、p=Λ.h.p₀∘πo0、D_S=u.D.map(B→S) と置く。以下では n≥1、π_maps と Adapted を入力する。

#### 1. determinant law の核は trace の零化を供給する

[DkerOfKills.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DkerOfKills.lean)：E を A 代数、D を次数 n の determinant law とする。Kills(x) は全係数代数 C、h∈C⊗E に対する D_C(1+h(1⊗x))=1。ker D は全 C と y,u,v に対する D_C(y+u(1⊗x)v)=D_C(y)。Kills から後者を示す際、C[t] の全精度 t^(j+1) の商で t は冪零。c=1+ty は有限等比級数で可逆なので
1+t(y+uxv)=c(1+c^(-1)tuxv)。
D の乗法性、d_comm の D(1+ab)=D(1+ba) を使い v を左に移すと第二因子の law 値が1。全 j で D(1+t(y+uxv))≡D(1+ty) mod t^(j+1)。両辺は t の多項式だから係数一致。最高次数 n の係数は斉次性からそれぞれ D(y+uxv), D(y)。従って ker D の条件。逆は y=1,u=h,v=1。加法的な単純挿入不変性（全 y に対して D(y+x)=D(y)）から Kills を導く別経路では 1+(1+th)x=(1+th)((1+th)^(-1)+x) を冪零 t で評価して1、全精度で多項式等式、t=1 と加法挿入不変性で D(1+hx)=1。可逆でない 1+h を無理に逆元化していない。

x∈ker D なら任意 h に対し D(1+t h x)=D(1)=1、展開の λ_i(hx) (1≤i≤n) は0。特に n≥1 で tr_D(hx)=λ_1(hx)=0。[DToDet.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DToDet.lean) は GDet と一般 Det の群環・テンソル同型を経由して χ, λ_i, tr, Kills を一致させる。[DGmap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DGmap.lean) は A[X]→B[X] の自然性から χ_(D.map f)(f_*x)=f_*(χ_D(x))、従って λ_i=(-1)^i coeff_(n-i) と trace の係数変換が可換であることを供給。二つの係数写像の合成も law の自然性で一致する。

#### 2. Cayley–Hamilton 関係の核所属（行列の CH 定理を無条件に流用しない）

[DChKer.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DChKer.lean)：p(T)=χ_D(x) と置く。A[T]⊗E で T は中心的だから p(T)−p(x)=Q(T)(T−x)（各単項式 T^k−x^k の等比和）。任意 y について
T−(x−y p(x))=(1−yQ(T))(T−x)+p(T)y。
A[T]/(p(T)) に還元して determinant law の自然性・乗法性を適用すると χ_D(x−y p(x)) が p(T) のイデアルに入る。両多項式はモニック次数 n、モニック多項式での除法により等しい。ここで係数環を体と仮定しない。基底変換 A→A[T] で y=(T−x)h を選び、上の特性多項式同一性を T に評価すると
D(T−x) D(1+h p(x))=D(T−x)。
D(T−x)=p(T) はモニックなので A[T] の非零因子、消去して D(1+h p(x))=1、T=0 へ評価。任意係数代数への変換でも同じ議論を適用して p(x) の Kills を得る。

ただし CH ideal は一般の生成元の特性多項式評価の係数で生成されるので、一点の評価が Kills だけでは十分でない。chkK は係数代数の全特殊化と全 h についての普遍 Kills 条件。t w が chkK なら t を Laurent 多項式環で逆元化して w の条件を得て、t が非零因子であることによる多項式環→Laurent 環の単射と再評価で元の任意特殊化へ戻す。t が元の係数環で可逆とは仮定しない。w=Σ t^i z_i について t=0 で z_0∈ker D。ker の加法挿入不変性で定数項を取り除き、t の saturation を使い残りを一段ずつ下げて全 z_i∈ker D。多変数では有限 support の各指数より大きい整数 N を選び X_i=t^(N^i) と置換する。指数 Σ α_i N^i の基数 N 展開の一意性により係数の混同なく一変数の場合に還元（support が定数だけなら直接）。従って一般係数の χ 評価の全係数が ker D に入り、両側イデアル CH⊂ker D。

[ChEltOne.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/ChEltOne.lean) と [KMem.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/KMem.lean)：任意係数代数の有限純テンソル和を一般生成元からの評価で書くため、χ(x)(x) は 1⊗CH の係数代数線形 span に属する。特に A⊗E≃E に戻せば元の χ_D(x)(x)∈CH。前段の包含で ker D に入る。これは一般 determinant law に対する主張であって、群元が実際の n×n 行列表示を持つという仮定を追加しない。基底変換・一般係数恒等式の自然性は上の DGmap と DToDet を介して使用する。

#### 3. π_maps から六関係を個別に零化

[CharpolyElementEqAevalGroupElement.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/CharpolyElementEqAevalGroupElement.lean)：push:R[P]→S[G0.G₀] は係数 π と群写像 p の合成。単項式 [g]a↦[p(g)]π(a)、有限和で全体。特性多項式の変数 X の係数写像と群写像が可換、π_maps の determinant law 同一性を適用して
π(λ_i^D(x))=λ_i^(D_S)(push x)。
i=1 で trace。同時に B[G0.G₀] から S[G0.G₀] への係数変換も trace と可換。ii は Rel の六種で生成される可換係数環 R のイデアル。各生成元を検算する。

- ker：πo0(k)=1 なら push([h]([k]−1))=[p(h)](1−1)=0。trace の値も0。
- pol：g'=ct g ct^(-1) の πo0 像は c による共役。ε の両群での一致と係数写像での単元整数冪の保存から、twisted inverse の像は基準群の star([p(g)]) の係数変換そのもの。u.P の λ_i 一致で差は0。
- ord：局所群写像と p の可換性、π(ψ)=基準側 ψ の係数変換により順序付き積 oEl は基準側 oEl の係数変換。非可換積の順序を変更せず u.Ord を適用して trace=0。
- ine：Adapted の hAd.2 で残余 inertia 部分群 r.Ip に当該像が入る。基準側の u.I を使用して tr([p(h)]([g]−1))=0。局所群全体の消滅を仮定しない。
- q1：[SpRoots.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/SpRoots.lean) は splitting algebra の定義イデアルが多項式の係数差で生成されることから ∏_i(X−Sp.u_ji)=map χ_j(X)。π_maps で π(U_ji)=Sp.u_ji、p(ph_j)=T.sg_j。よって ∏([p(ph_j)]−π(U_ji))=χ_(D_S)([T.sg_j])([T.sg_j])。第2節でこれは det kernel、任意左因子 h に第1節を適用して trace=0。群環の中で積自体が零と結論していない。
- q2：partial product に掛かる [ta_j]−1−y_ji は p(ta_j)=1、π(y_ji)=0 で群環内の0。積と trace は0。

以上から ii⊂ker π、従って π は R/ii→S へ唯一に降下する。逆包含は不要で未主張。πb の全射、素イデアルの対応および近似消滅 A.ex は別の定理・入力である。

**判定。** piKer の六関係と必要な CH⊂det kernel、trace の kernel 消滅、係数・群写像の可換性を再計算。DkerOfKills の冪零精度比較と DChKer の saturation・係数抽出を区別して確認した。d_comm 等の引用定理の全内部証明、NonssT の移送、A.ex の上流供給は残責務。PLAN のみ追記。同一担当者による再計算と別観点再読。独立第三者査読・外部Lean全再ビルドは承認済み完了条件外。

### 横断監査第43回（2026-12-20）：NonssT・閉関係イデアルと非半単純性の移送

固定版40e56bab。第42回の πb:R/ii→S=Spo を用い、[NonssT.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/NonssT.lean) の nonssT を再構成する。NonSS I φ Q は、係数写像 φ:R→S と素点 Q に対して、ある体 κ と f:S→κ (ker f=Q) があり、κ[G]/span((fφ)_*I) が半単純でないという存在条件である。特定の剰余体に限定した定義ではない。

#### 1. 共通体・有限次元性・半単純性の降下

[CommonField.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/CommonField.lean)：二つの体への写像 R→κ₁,κ₂ が同じ核 p を持つとする。p は素、両写像は R/p を単射で含むので分数体 F=Frac(R/p) を共有する。κ₁⊗_F κ₂ は非零（体上のベクトル空間のテンソル積、1⊗1≠0）、極大イデアル m を取ると K=(κ₁⊗_F κ₂)/m は体。各 κ_i→K は単位を保存する体の写像なので単射、F の像はテンソルの balancing で一致する。従って元の R 上で二つの合成が一致。[CommonField.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchingBaseChange/CommonField.lean) はこの実定理を利用する。

[NonSSField.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchingBaseChange/NonSSField.lean) の fin_quot：R[G]/span I の有限生成元を群元の像 [g] (g∈s) として取れるという仮定を置く。任意 h∈G に対して [h]−Σ_(g∈s)c_g[g]∈span I、係数写像 R→κ で差の像は span image I に入る（生成元上の包含を両側イデアルの普遍性で拡張）。従って κ 上では [h]=Σ f(c_g)[g]。任意の新係数 a∈κ を掛け、有限和を取れば κ[G]/span image I は同じ有限族で生成。R→κ が全射とは仮定しない。

[GrpQuotBc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchingBaseChange/GrpQuotBc.lean)：体拡大 κ→K、E=κ[G]/span I、E'=K[G]/span(image I) に対して K⊗_κ E≃E'。順写像は a⊗q↦a·g(q)、g は旧群環の係数写像を商へ降ろしたもの。逆は K[G] の [h]a↦a⊗[h] から定める。群元の積と中央係数で乗法性、旧係数の元 x に対して逆写像の係数変換との合成は 1⊗[x]（純テンソルの balancing）。I を零化するので商へ降下。順逆の合成は群元・中央係数および純テンソル上で恒等、加法で全体へ拡張。これは閉包の基底変換ではなく通常の生成両側イデアルの商の同型。

[SsDescend.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchingBaseChange/SsDescend.lean)：有限次元 κ 代数 E は Artinian、Jacobson radical J は J^d=0。T=K⊗_κ E が半単純と仮定。S_a=span_κ{c⊗u:u∈J^a,c∈K} と置くと S_a S_1⊂S_(a+1)（純テンソルの積 (c⊗u)(c'⊗v)=cc'⊗uv、有限和で拡張）、S_d=0。x∈J に対し左イデアル L=T(1⊗x) は S_1 に含まれ、任意 z∈L で z^d=0。半単純 T 上で L の補左イデアル C を選び 1=e+f (e∈L,f∈C)。任意 z∈L について zf=z−ze∈L かつ zf∈C より zf=0、z=ze。特に e=e²、e は冪零なので e=0、従って L=0。1⊗x=0 から体上のテンソル単射で x=0、J=0。Artinian E の半単純性が従う。単なる nilpotent 元が半単純環に存在しないとする議論ではない（行列環には存在する）。また体拡大による半単純性の上昇は主張せず、必要な降下だけを証明する。

nonSS_field：NonSS I φ Q の体 κ,f を取り、新しい素点 Q' の f':S'→Frac(S'/Q') を作る。ker(fφ)=φ^(-1)(Q)、ker(f'φ')=φ'^(-1)(Q') の一致を仮定。上の K と単射 j_i を用いて新証人 j₂f'（核 Q'）を取る。新商が半単純なら同一係数写像 j₁fφ=j₂f'φ' と GrpQuotBc で旧商の K 拡大が半単純、fin_quot と SsDescend で旧商も半単純になり矛盾。従って NonSS が移送される。

#### 2. 群全射による関係イデアルの比較

[NonSSMono.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchingBaseChange/NonSSMono.lean)：p:G'→G 全射、φ:R→S,φ':R'→S、I' の各元が S 係数と p で push したとき span(φ_*I) に入るとする。同じ証人 f:S→κ を使う。係数写像と群写像の可換性は [g]a の像 [p(g)]f(a) の一致と有限和による。p 全射で κ[G']→κ[G] は全射（各群元を持ち上げる）。各新関係の像が旧関係イデアルに属するので、κ[G']/span((fφ')_*I')→κ[G]/span((fφ)_*I) は全射。新商が半単純なら旧商も半単純（半単純環の商）となり矛盾。従って旧 NonSS から新 NonSS へ移す。全射の向きを逆にしない。

#### 3. 閉関係の push と係数拡大

[ChBarPush.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/ChBarPush.lean)：chBar_D Z は全精度 N と開正規 H に対する span(CH_D∪Z∪{a[1]:a∈m^N}∪{[h]−1:h∈H}) の交叉。目標側 H' に対し H=p^(-1)(H') は開正規、局所係数写像 g は m^N を m'^N へ送る。D.map g=D'.comap p なら CH の一般係数生成元も push で対応する。具体的に一般元 w=Σ_j X_j y_j、χ(w)(w) の多項式係数について、係数写像は自然性により χ と評価に可換、群写像は有限和で同じ像の群元の係数を加算するため係数抽出と可換。従って CH の各係数は目標 CH の係数となる。残る三種類 Z、スカラー、群差も各目標生成集合に入る。目標の任意 N,H' で成立するので閉包所属。無条件に閉包と任意の tensor が可換と置かない。

[ClosureBc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchingBaseChange/ClosureBc.lean)：元の完全 Noetherian 局所環 B から Noetherian 局所環 B' への局所写像 g とする。J=span(g_*(chBar_D Z))、E=B[G]/chBar_D Z、E'=B'[G]/J。E→E' の半線形写像 ψ が商の普遍性で存在。FinE の有限生成群元 s と各精度 N での開正規 H の条件を使う。ψ([u]) が s の B' 線形 span に入り、任意の B' 係数の群元もその span に入るので E' は有限 B' 加群（係数写像の全射性不要）。z∈chBar_(D.map g) Z' を取り、Z'⊂J を仮定する。N 固定で FinE による H を選べば E において [h]−1∈m_B^N E。ψ は g 半線形、局所写像なのでその像は m_B'^N E' に入る。CH の像は [GChmap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/GChmap.lean) の生成イデアル係数変換と CH⊂chBar で J に入り、Z' は仮定で零、スカラー m_B'^N も同精度に入る。左右の乗法は B' 線形なのでこれらの両側イデアル生成元の span も m_B'^N E' に入る。従って z の像は全 N で m_B'^N E'、有限加群の Krull intersection で0。よって z∈J。ここで必要なのは一方向の包含であり B' の完備性や平坦性を新たに仮定しない。

#### 4. GensImg の八分岐と nonssT の結合

[GensImg.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AnnihilatorBaseChange/GensImg.lean)：I=augmentationIdealKernel u=chBar_u(pairGens u)、I'=ooKer o=chBar_o(pairGens o∪qGens o)。πb と h.p₀ の push を用いる。star([g]a) は共役逆元と ε の整数冪による係数 twist なので、係数写像の O 上の可換性、群写像の conjugation/ε 保存から star と push が可換。ordinary とその star は ooMaps の局所指標整合で元の pairGens へ移る。inertia とその star は r'.Ip の定義（inertia の像と全残余指標核の交叉）を o.compat と局所群写像で r.Ip へ移す。q1 は第42回の根分解と多項式評価で元の χ_D([sg])([sg]) の係数変換、KMem と DToDetCH で span CH に属し、star 枝も [PairKills.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/PairKills.lean) の starCH で同じ span に入る。q2 は p(ta)=1、πb(y)=0 から0、その star も0。各枝の像は J=span(B→S による I の像) に入る。q1 の trace だけが零という第42回の帰結から群環内のイデアル所属を飛躍して推論していない。

[PairMf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchingBaseChange/PairMf.lean)：IsCO O B の剰余体同型で残余指標の相異性、開核、標数 ℓ と有限性を保存。残余 determinant law の一致は係数変換で対角表示へ移す。第41回の有限 Z1 により MultFree、FinE により任意 Z の CH 商を有限群元 s で生成。代表 y−Σ c_g[g]∈chBar が得られる。基準側の PhiCond は [IsProLOfPL.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PatchingBaseChange/IsProLOfPL.lean)：PL=⊥ なら H 内の任意開正規 N に対し Γ∖N はコンパクトで、PL を定める開正規群の有限族の交叉で N に入る。各 g∈H の ℓ 冪が各群に入る指数の有限和で全てに入るから H は pro-ℓ。T.fin0 と pro-Burnside により H は TopFG、有限余類代表を加え Γ も TopFG、開部分群 G₀ も同様。極限側の PhiCond は Λ.Ph の TopFG と Λ.πo の連続全射で供給。

nonssT 本体：S=Spo、R'=W.R/ii、πb:R'→S、φ:R'→Bh と素点 P⊂S,Q⊂Bh に対して πb^(-1)P=φ^(-1)Q。最初に NonSS I id_B (P∩B) を nonSS_field で NonSS I (B→S) P に移す（PairMf の基準側有限族）。次に ChBarPush で I' を S 上の chBar に移し、GensImg を前提とした ClosureBc で J に入れる。nonSS_mono の群全射 Λ.h.p₀ により NonSS I' πb P。最後に PairMf の極限側有限族と同じ縮約素点条件で nonSS_field を再適用して NonSS I' φ Q。局所性は B→S の整拡大と πb の IsCO 間 O 代数写像で供給（共通剰余体を使い非単元の像が単元なら O の単元の剰余代表との差が矛盾）。この三段階で証人の体が変わり得ることを許している。

**判定。** nonssT の共通体、半単純性の降下、群全射、閉関係の片側包含、八生成元の像、素点間の三段移送を再計算した。FinE の内部有限生成・PairKills の一般 law・pro-Burnside の内部は参照入力として残る。A.ex の供給（有限レベルの rel1/rel2）を次に追う。PLAN のみ追記、同一担当者の再計算・別観点再読。独立第三者査読と外部Lean全再ビルドは承認済み完了条件外。

### 横断監査第44回（2026-12-20）：A.ex の一様指数の実供給（局所固定空間・古典点検出）

対象固定版：40e56bab026552e089d7afcfeff08d2defb9c005。第34回の一様消滅指数 A.ex+1 の前提を遡る。[ThetaCoefficientMapEq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ThetaCoefficientMapEq.lean) の TWAut は ex : ℕ と各 N の TWMaps を同じ ex で要求する。この段階では ex の存在はデータの一部であり、パッチング定理単独からは出ない。実際の供給は [THasAutOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/THasAutOf.lean) の has_automorphy_of_statement。

**1. 局所固定空間の次元上界。** [IwJqInj.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/IwJqInj.lean)：非アルキメデス局所体 k、複素滑らか表現 π、iwC 固定ベクトル v が Jacquet 商で零なら、v は上単冪群の有限個の差 π(u)w−w の線形結合。d_m=diag(x^(−mi))（x は一様化元）で共役すると上三角成分は x^(m(j−i))u_ij、j>i なので有限個の u を十分大きい m で一斉に整数化できる。π(d_m)v は iwC に関する差の部分空間に入る。支配的 d_m の二重剰余類和も同じ部分空間に入り、同時に iwC 固定。コンパクト開群上の平均は標数0で固定空間への射影、その核は差の部分空間なので交わりは零。支配的 Hecke 作用の可逆性 domMul により v=0。従って固定空間から Jacquet 商への自然写像は単射。

[IwJqEmbed.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/IwJqEmbed.lean)：BZ の有限長性と正規化されたトーラス作用 qθ(t)=δ(t)⁻¹ jacB(t)q により、非零一般固有ベクトルは Jacquet 商で指標 χδ の非零一般固有ベクトルとなる。有限長から、そのベクトル x を含まない極大部分表現 N を選ぶ。各 f=ρ(t)−χδ(t)I について f^b x=0、f^(−a)(N) の昇鎖は a で停止。x∈N+im f^(a+b) なら x=y+f^(a+b)z から f^(a+2b)z∈N、停止性で f^(a+b)z∈N、矛盾。極大性より im f^(a+b)⊂N。N を含む極大真部分表現による既約トーラス商の指標 μ は (μ(t)−χδ(t))^m=0 から χδ に等しい。非零固有汎関数、Frobenius reciprocity により π は主系列の部分商。χδ を座標指標 ψ_i に分解し、固定性と単元上 δ=1 で指定単元群上自明性を得る。

[IwJqMult.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/IwJqMult.lean)：幾何補題による Borel–Borel のセル行列は非負整数かつ各行列和1、したがって置換行列。置換数 n!、各層は高々一次元の指標表現（ψ∘w）。Jacquet の完全性と部分商への filtration 移送で Jacquet 次元 ≤ n!。[IwJqLine.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/IwJqLine.lean) は BZ admissibility でコンパクト開固定空間 W が有限次元、W≠0 のとき共通固有指標を選び jqEmbed→jqMult→jqInj を接続する。よって dim_C W≤n!（W=0 も自明）。幾何補題・BZ の外部定理自体はここで証明済みとはしない。

**2. 冪零指数。** [NilKill.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/NilpotentLevelLowering/NilKill.lean) の nilKill_eig：非零トーラス不変有限次元空間から極小非零不変部分空間 S を取る。可換群の各作用の固有空間は全作用で不変なので S 上各作用はスカラー。固定非零 v に作用させればスカラーは乗法的で単元、共通指標 χ を得る。
nilKill_nil：A=act(F)、d=dim W≤M。A^M≠0 なら im A^M は非零トーラス不変で、共通固有ベクトル v=A^M u≠0 がある。F が全ての非零同時一般固有空間の指標で零なら、単項式の積と線形性から Av=F(χ)v=0。u∈ker A^(M+1)。ker A^i の昇鎖は d までに停止し、等号が一度成立すると A の逆像を取って以後も等号だから u∈ker A^M、矛盾。従って A^M=0。M=n! とする理由は局所固定空間の次元上界であり、古典点ごとの不定な冪零指数を取ったのではない。
nilKill_loc：既約 σ から局所表現 π への intertwiner の固定空間像が固定空間を生成する IsoSum/isoFix を用いる。支配的トーラス元では θ は有限二重剰余類和だから intertwiner と可換。一般 t には有限個の v(t_j/t_i) と1の最小値を持つ c∈k^× を選び b_i=c^(n−i) と置くと b,bt は支配的（i<j で c の余分な冪の付値≤1）。θ(b) の可逆性で全 t に拡張。F^n! の零作用は各 intertwiner 像、従って全固定空間で成立。積の局所因子への制限と thetaLoc の整合で大域固定空間へも移る。

**3. Frobenius と tame inertia の部分多項式関係。** [TLocDataT.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TLocDataT.lean)：ψ_i(z)=q^(i ord(z)) χ_i(z)|z|^((n−1)/2)、algNorm の捻りで絶対値因子が相殺。Frobenius の逆元規約から ord(a(fr))=1、inertia では ord=0。α_i=q^i χ_i(x)、β_i=χ_i(δ)。相異なる α と α_i≠q α_j により unlinked を得る（同じ添字でも α_i≠0, q>1）。WD の good 条件、局所大域対応および wdChar の inertia kernel 条件を使うと、tame 関係が表現と各指標の双方で成立する。単に半単純化した行列が可換という仮定は追加しない。
[LLocData.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/LLocData.lean) の rel_of_chars：D=R(fr), N=R(τ), λ_i=c_i(fr), μ_i=c_i(τ)。ND=DN^q、μ_i^(q−1)=1。全群元の特性多項式仮定から tr(D^b N^a)=Σ λ_i^b μ_i^a、CH より (N^(q−1)−I)^n=0。
U=N^(q−1), L=U−I, S=Σ_(s<q)U^s, H=Σ_(s<q)Σ_(r<s)U^r とすると LD=DLS、S=qI+LH、L は S,H と可換。L^(m+2)=0 と仮定し、任意の有限積 P(D)=∏(D−aI) に対し L²P(D)L^m=0 を因子数の帰納で示す（LD=DLS を二度使い S と L を交換）。同じ帰納で LP(D)L^m=P(qD)L^(m+1)：S の LH 項は先の L² の式で消える。P=∏(D−λ_iI) では CH により左辺0。λ_i/q は D の固有値でないため各 qD−λ_i I は可逆、L^(m+1)=0。降下反復で L=0、N^(q−1)=I、ND=DN。これは nilpotent_index_drop_of_relations の再計算。
p_i(X)=∏_(j≠i)(X−λ_j), κ_i=p_i(λ_i)≠0, P_i=p_i(D)。CH と多項式評価より E_i=P_i/κ_i は冪等。上の混合 trace 公式を係数線形に拡張して tr(E_i N^s)=μ_i^s。F_i=(q−1)⁻¹Σ_(s<q−1)(N/μ_i)^s は冪等、NF_i=μ_i F_i、E_i と可換。tr(E_i)=1=tr(E_iF_i)、ゆえ E_i(I−F_i) は trace 0 の複素冪等行列で零（固有値0,1、rank=trace）。従って P_i(N−μ_i I)=0。q1 は全 CH、q2 はこの部分積関係。局所 Langlands の法則、WD good 判定、wdChar の外部由来の照合は残す。

**4. 古典点での検出から一様関係へ。** [LocOkLevelModuleOfThetaData.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LocOkLevelModuleOfThetaData.lean) の level_relation_one_two：局所多項式変数 X_i,Y_i に対し f_j=∏_i∏_(i'≠i)(X_i−X_i')(X_i−q_j X_i')、F=f_j tr([g] qkEl)（k=1,2）を取る。古典点で X_i=α_i,Y_i=β_i−1 と評価。f_j=0 なら F=0、自明でなければ全差の非零により第3節の条件を満たし、群環の [g] を左から掛けても関係行列は零。trace law の係数変換・表現との整合から F=0（n=0 の trace は原証明が既知の零 trace と比較）。局所変数 rename 後、fEl=f_j∏_(k≠j)f_k なので共通指数を取っても零作用を保つ。
[LevRelOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LevRelOf.lean)：各古典点の特殊化写像 g は係数 c=ι∘y.θ に関して半線形。変数 U は q_j^i Θ_j(x_i)、1+y は Θ_j(δ_i) に作用移送。定数・加法・変数との積の帰納で多項式作用全体を移し、nilKill で F^n! の特殊化作用が零。検出仮定 hsep（全古典点で g(m)=0 ⇒ m=0）を作用結果に適用して元の作用が零。個々の特殊化の単射性ではなく全点による分離を用いる。

**5. TWAut への供給。** [LevOpOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LevOpOf.lean) の opOf_alt は level_relation_one_two と twoOf_alt から OpRel ... n.factorial を作る。[OpTransport.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/NilpotentLevelLowering/OpTransport.lean) は同型な群への輸送で指数を保存。[OpToTW.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/NilpotentLevelLowering/OpToTW.lean)：nilPart による部分加群 N と i,pr（pr∘i=id）を用い、i(ev(t)·x)=act1(t)i(x) を多項式帰納で確認するため act1(t)=0⇒ev(t)·x=0。ev は U を ut+X_left、y を X_right へ、s は変数を X_right へ送る。fEl の積、q1/q2 の群環写像、trace の係数変換、冪を保存するので OpRel の rel1/rel2 は同一指数の TWMaps へ移る。θ の右変数零化と分解環への左変数写像は第7回の二写像と整合。
THasAutOf は基準 b,ut を先に固定し、各 N で hb→locDataT_alt→hok→opOf_alt→opTransport→opToTW の順に TWRing と TWMaps ... n.factorial を取得、choose で A_N を選び TWAut.ex=n! を構成する。第34回 T3Of の n!+1 はこれと整合し全補助レベルで一様。N ごとに ex を選んでから上限を取る議論ではない。

検証範囲：指数の実供給・局所次元評価の使用・冪零化・混合 trace による q2・古典点検出・TWMaps への移送を再計算し、別観点で非零分母 q−1,κ_i、標数0、i≠j の条件、写像の方向と N からの独立性を再読。未完了：BZ/幾何補題・局所 Langlands 法則の原典照合、古典点検出 hsep の実供給の全監査、nilPart/isoFix/θ 系の全内部、HasAut 入力を最終許容データから供給する全経路の統合。従って RHP 全体の証明完了とはしない。

### 横断監査第45回（2026-12-20）：s4・Lim の実構成（共通副有限被覆と局所写像の一様極限）

固定版40e56bab026552e089d7afcfeff08d2defb9c005。第40回 CohLim が仮定する Lim T の供給を [SelmerCocyclesLimitAndDescentProperties.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SelmerCocyclesLimitAndDescentProperties.lean) まで遡る。入力は TWGrp T と T.ProL。記号 Γ_N=(T.GN N).Γ、p_N=(T.h N).p、Γ_0=G0.Γ、H=T.H、H_N=p_N⁻¹(H)、ℓ は素数。補助レベル N と基準群の添字0を混同しない。

**1. PL と生成元数。** [PlProps.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/PlProps.lean)：PL(ℓ,H) は H の像が ℓ 群になる Γ の開正規群の交叉。閉正規かつ H に含まれる（H 自身も候補）。[ResNormal.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ResNormal.lean) の proLResOf は H 自身の開正規 ℓ 群商の核の交叉を Γ に含めたもの。H の正規性と連続共役自己同型で不変、閉性も保存。これを含む開正規 U⊂Γ に対し、H∖(U∩H) はコンパクト、交叉で空になる閉核の有限族を取れる。各 h∈H についてその有限族の各商で h^(ℓ^e_i)=1、e=Σ e_i なら全核に入るから h^(ℓ^e)∈U。逆に U でこの条件を満たせば H/(U∩H) は ℓ 群なので proLResOf⊂U。閉正規群はそれを含む開正規群の交叉（閉集合からの分離と開部分群の有限指数、normal core を使用）だから PL=proLResOf。PL=1 iff H は pro-ℓ。ここで H は開正規なので H 自身の開正規群を Γ の開群と見てさらに normal core を取れる。
[ResMap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ResMap.lean)：連続全射 f:G→G' に対し f(proLRes G)=proLRes G'。一方向は有限 ℓ 群商の核の逆像。逆方向は y∈proLRes G' のファイバーと各開正規 ℓ 群商の核 K_i の交叉を取る。f(K_i) は閉正規有限指数（従って開）で ℓ 群商を与えるので各交叉は非空。有限個の K_i の交叉も ℓ 群商の核（ℓ 冪指数の有限和）だから有限交叉性、コンパクト性で同じ x が全核に入り f(x)=y。[PlMap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/PlMap.lean) では制限全射 H_pre→H に適用。[HomlDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/HomlDesc.lean)：HomL の引戻しは制限全射により単射、開核は連続性で保存。

[PhiLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/ClassFieldRamification/PhiLe.lean)・[BurnsideHom.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/ClassFieldRamification/BurnsideHom.lean)：有限 ℓ 群の極大真部分群 M は正規（nilpotent の normalizer condition）、単純商は C_ℓ（Cauchy の定理で位数 ℓ の元、その巡回群の逆像は極大性から全群）。従って真部分群は非自明な C_ℓ 指標の核に含まれる。[ProBurnside.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ProBurnside.lean)：pro-ℓ 群で閉生成部分群が真なら、その外の元を開正規商で分離し、上の有限 ℓ 群指標を引き戻せる。逆に全ての非自明な開核 C_ℓ 指標を検出する生成元候補は稠密生成する。有限指標群 S で |S|≤ℓ^b なら、非自明指標があればそれを検出する g を取り、評価 S→C_ℓ は全射、核は |S|/ℓ≤ℓ^(b−1)。帰納で核の残りを検出する b−1 元を選べば計 b 元。自明なら1で補う。[PlGen.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/PlGen.lean) は |HomL(ℓ,H_N)|≤hb から ℓ^hb 上界を取り、hb 個以下をパディングする（最小生成元数 hb と断定しない）。H_N と有限商の代表元が Γ_N を稠密生成。

**2. 共通被覆。** [SysCover.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SysCover.lean)：有限群 Γ_0/H の全余類代表 r 個と複素共役 c_0 を指定する枠を用意し、さらに hb 個の H_N 生成元枠を加える。[FreeProf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/FreeProf.lean) は通常自由群の副有限完備化 P と稠密生成元 x_i を供給、任意の副有限群への生成元の指定が連続準同型に延長する。各 N で c_N と余類代表の p_N による持ち上げ、H_N の hb 個の生成元を指定。[GenExt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/GenExt.lean)：得られた写像 π_N:P→Γ_N の像はコンパクトで閉、H_N の稠密生成元を含むので H_N 全体を含み、全余類にも当たるので全射。Γ_0/H への合成は P の稠密生成元上で共通、有限商への連続写像だから全域で一致。従って p_Nπ_N(g)(p_Mπ_M(g))⁻¹∈H（全 N,M,g）、同一 ct∈P が全 c_N に写る。ここでは π_N の核が減少列である必要はない。

**3. 極限核。** U は余有限フィルターを含む超フィルター。K_N=ker π_N とし、K={x∈P: 任意の開正規 O に対し U-almost all N で x∈K_NO}。[LimKer.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/LimKer.lean) の key：x∈KO iff U-almost all N で x∈K_NO。右から左はその各 N で k_N∈K_N, k_N⁻¹x∈O を選び、コンパクト性で k_N の U 極限 k を取る。任意の O' で k⁻¹k_N∈O' が eventually 成立し、k∈K_NO' が eventually だから k∈K。また O は閉なので k⁻¹x∈O、x∈KO。左から右は K の定義と O の包含で従う。P/O の有限個の代表ごとに超フィルターの二者択一で所属を安定させ、それらの有限交叉を取ると K_NO=KO が eventually 成立（量化順は各 O の後に全 x）。K=∩_O KO は閉正規。[QuotProf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/QuotProf.lean)：x∉K なら閉性から Ox∩K=∅ となる開正規 O があり、P/K の開閉群像で xK と1を分離。P/K は副有限。

**4. 外向き写像 hp。** [LimOut.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/LimOut.lean)：f_N=p_Nπ_N の値の U 極限を F_0(g) と置く。コンパクト Hausdorff 性と積の連続性で準同型。有限生成元の各値について F_0 と f_N が法開正規 W で一致する N の条件を有限交叉し、そこから f_N,f_M の比較を稠密生成元→全群へ延長（連続有限商の一致集合は閉部分群）。M を U 極限に送って F_0 と f_N の法 W の一致を全群で一様に得る。固定された N の連続性から F_0 は単位元で連続、従って全域連続。x∈K について O=F_0⁻¹(W) を取り、一様一致と x∈K_NO の eventually 条件を同時に満たす N を選ぶ。f_N(K_N)=1, f_N(O)⊂W より f_N(x)∈W、F_0(x)∈W。任意の W で成立し F_0(K)=1。よって hp:P/K→Γ_0 に連続降下。各 f_N が全射、一様一致で F_0(P) は全有限商へ全射なので稠密、コンパクトで閉だから全射。p_lim は法 W での左右差を W の正規性で交換する。modH は全 N,M の既知の合同と、固定 M の法 H の極限合同から全 N で成立する（eventually のみを全 N に拡張したのではない）。

**5. 内向き局所写像。** [Loc_fin.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/Loc_fin.lean)：局所群 Y に対し H_Y=f_0⁻¹(H) は開正規。PhiCond から HomL(ℓ,H_Y) 有限。P_Y=PL(ℓ,H_Y) を取り、PlMap と HomlDesc で H_Y/P_Y は pro-ℓ かつ指標群有限、PlGen により Y/P_Y は TopFG。各 f_N:Y→Γ_N は H_Y を H_N に送り、T.ProL なので P_Y を殺す（各有限 ℓ 群商の核の逆像で確認）。[InLim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/InLim.lean)：π_N の集合論的切断 σ_N を選ぶ（連続・準同型とは仮定しない）。σ_N(f_N(y)) の U 極限 h(y) を選び F(y)=h(y)K。積の二つの代表の π_N 像は一致、任意 O で近傍と核を組み合わせると極限代表の差が K_NO に eventually 属し、K の定義で積が一致。切断依存性も同じ論法。
一様性の要点：各開正規 V⊂P に対し S=K_NV は P/V の有限個の部分群候補から U-almost all N で固定される。商 P/S に落とした σ_N は π_N の核を殺しているから代表独立で連続（コンパクトから Hausdorff への全射は商写像）。合成 Y→P/S は準同型、P_Y を殺す。[FiniteHomOfTopFG.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/FiniteHomOfTopFG.lean) により有限群への開核準同型は有限生成元上の値で決まり有限個。超フィルターで同じ準同型 c:Y→P/S が全 y について eventually 安定。h(y) mod S=c(y) であり、σ_N(f_N(y))⁻¹h(y)∈K_NV から核因子を補正して差が V に入る持ち上げを選べるので Close(π_N,π_o,V,f_N(y),F(y)) が全 y で一様。
連続性：単位元の任意近傍の逆像に含まれる V を取り、c(y)=c(1) の開近傍では σ_N(f_N(y))∈K_NV が eventually。これを k_Nv_N に分解し v_N∈V をコンパクト性で極限 v∈V に送ると h(y)K=vK（前の極限核判定）。従って F(y) は指定近傍に入り連続。点ごとの超フィルター極限を連続と無条件に見なしていない。[CloseMap.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/CloseMap.lean)：基準 Γ_0 の開正規 W の hpπ_o による逆像 V を選び、p_lim と Close と p_N f_N(y)=f_0(y) を合成して hpF(y)f_0(y)⁻¹∈W。全 W で分離し hpF=f_0。φ,φu はこの結果を各局所群に適用し、η=η_0hp の核へ制限して供給。

**6. 補助元の極限と tame 可換化。** [EltLim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/EltLim.lean)・[LimElt.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/LimElt.lean)：ph_N,j と ta_N,j の持ち上げ列をコンパクト P で極限化し、それぞれ a_j,b_j∈P/K を取る。CloseMap と ph_lim（PL=1）、ta_ker から hp(a_j)=sg_j, hp(b_j)=1。[CommLim.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/CommLim.lean)：P/K の任意の開正規 W に対し V=π_o⁻¹W を取り、K_NV=KV=V と ph,ta の Close を同時に満たす N≥[P/K:W] を選ぶ。法 W で有限レベルの tame 関係 a_j⁻¹ b_j a_j=b_j^(Nq_N,j) が成立する。ここで ker π_N⊂V なので写像 Γ_N→(P/K)/W が定まる。ta_N,j は H_N に属し H_N は pro-ℓ、従って b_j mod W の位数は ℓ^c かつ有限群の位数を割る。ℓ^c≤[P/K:W]≤N より c≤N、Nq_N,j≡1 mod ℓ^N だから b_j^(Nq_N,j)=b_j mod W。任意 W で a_jb_j=b_ja_j、分離により全群で可換。実際の補助レベルで ph と ta が可換であると仮定していない。
ct の像 c は π_N(ct)^2=1 が全 N で成立するため c²=1、hp(c)=c_0。η と円分指標 ε は hp との合成。以上から G、h:G→G0、π_o、ct、modH、ker_lim、p_lim、φ_lim、φu_lim、ph、ta、comm、p_ph、p_ta を SelmerCocyclesLimitAndDescentProperties の最後の構造体に供給。局所添字族と補助素点添字族についての eventually_all は有限性に基づく。これで第40回 CohLim が必要とした Lim T の実構成と一様性を確認した。

判定：共通被覆、残余 pro-ℓ 群と Burnside、limKer の有限商比較、内外向き写像の連続性・全射性・一様性、局所写像の整合、tame 可換化を同一担当者で再計算し別観点で再読した。自由群完備化・基礎位相群・有限 p 群の既知定理は入力。TWGrp の算術的構成と PhiCond、ProL、B1/B2/Eig、NP/Kap の同一許容データからの供給はこの回の結論ではない。B1/B2 の内部は既存第4回以降の記録と接続し、未監査の供給箇所を区別する。外部 Lean 全再ビルド・第三者独立査読は承認済み除外。PLAN のみ追記。

### 横断監査第46回（2026-12-20）：pro-ℓ 商への降下と同一補助データの保存

固定版40e56bab。第45回の ProL 入力の供給を、[RawMain.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/RawMain.lean) から逆に追う。ここで最初の TWGrp と点・Selmer 条件の存在は入力であり、商を取ることによる保存を確認する。

**1. 商の構成。** [QuotEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/QuotEx.lean)：H の円分指標が法 ℓ で1なら、任意 k に対し法 ℓ^k の指標の核は開正規で、H の各元の ℓ^k 乗を含む（二項展開で (1+ℓa)^(ℓ^k)≡1 mod ℓ^(k+1)）。PL(H) はこの核すべてに含まれるから ℓ 進分離性で ε(PL)=1。PL⊂H⊂ker η でもある。Γ/PL へ ε,η と局所写像を降ろし、連続性は商写像の普遍性、c²=1 は準同型で保存される。[TwquotEx.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/TwquotEx.lean)：H_N=p_N⁻¹(H) とすると pl_map により p_N(PL(H_N))=PL(H)。g_0,g_N を PL による商写像として h'_N g_N=g_0 p_N を得る。H'=g_0(H) の逆像は H、補助側の H'_N の逆像は H_N。再度 pl_map から PL(H')=PL(H'_N)=1。新しい核の元 g_N(a) には p_N(a)∈PL(H) なので同じ像を持つ b∈PL(H_N) があり、ab⁻¹∈ker p_N、g_N(ab⁻¹)=g_N(a)。したがって旧核の閉正規生成条件から新しい核の tame 生成条件を得る。ph_lim は開正規群の逆像で移送し、HomL の個数は引戻し単射で増えない。同じ q,Nq,sg,ph,ta の商像で Q.grp と ProL を供給する。

**2. 点の表現と cocycle。** [PtUnip.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/PtUnip.lean)：Adapted の残余指標の H 上自明性から charpoly mod m_B=(X−1)^n。点 f:B→K[[t]] の定数項への合成は m_B を殺す。b∈m_B の像が有限体 K で非零なら 1−b^(|K|−1) は単元なのに像0となり矛盾。よって点の charpoly mod t も (X−1)^n。[UnipOf.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/UnipOf.lean)：P=ρ(h) とすると Cayley–Hamilton により (P−I)^n の全成分は (t) に入る。m 乗で (P−I)^(nm)∈M_n((t^m))、標数ℓで P^(ℓ^e)−I=(P−I)^(ℓ^e)、ℓ^e≥nm と取れば法 t^m で1。n=0 は空行列。これが UnipOn であって積分環上の P=I を直接意味しない。

[PlSub.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/PlSub.lean)：K⊃H が開正規、U が K 内の開正規群、H の各元のある ℓ 冪が U に入るとする。有限群 K/U で各元の像の位数 ℓ^a は d=[K:U] を割るので a≤d、同一の指数 ℓ^d が全 H の像を殺す。Γ 内の U の normal core は開正規、H の正規性により全共役にも同じ指数を使える。従って PL(H) はこの core に含まれ U に入る。[CocPl.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/CocPl.lean)：法 I^m の表現と cocycle z を考え、ρ(g)=1 なら z(g^k)=kz(g) を cocycle 式から帰納。UnipOn により h の ℓ^e 乗で表現が1になり、さらに ℓ 乗すれば標数ℓで z も0。両方が自明な元の集合は開正規（積・逆元と共役を cocycle 式で確認）、PlSub により PL(H) を含む。全 m で成立。[NpDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/NpDesc.lean) は t 進分離性から PL(H) 上で ρ=1、各 κ_j=0 を得て商へ降ろす。κ_j の原像選択に依存しないことは原像 a,b の差 a⁻¹b に cocycle 式を適用して従う。

**3. B1/B2 の保存。** [SelDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SelDesc.lean)：A_m=K[[t]]/(t^m) で上の議論を適用すると有限精度で厳密に cocycle が降下する。一次表現 ρ1 の追加部分 E は ε_i ε_j=0 により E²=0。ρ(h^(ℓ^e))=I の時 ρ1=I+E、さらに ℓ 乗で I+ℓE=I。従って DD(A_m,g) 上の Sel1/Sel2 も同じ PL 核を殺す。[BDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/BDesc.lean)：新群への全射による引戻しは単射で、作用と局所証人の整合から SelP/Sel1/Sel2 の条件を比較する。Bd1 は同じ行列 Y の dY で引戻し像が全 Bd1 に一致し個数は等しい。Sel1' の個数は Sel1 以下なので B1 の定数を保存。B2 は g+1 個の入力族を引き戻し、旧 B2 の単元成分を持つ係数と二次証人を得て SelDesc で降ろす。全射性で ε' 成分の等式を新群上で確認し、指数 C は変更しない。[PtDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/PtDesc.lean)：NP.desc, Kap.desc, BDesc を結合し、元の係数環・f・固有値を変えずに Pt を作る。comap_lam の単射性で determinant の maps を確認し、ker f と |K| を保存する。

**4. 変形環と support への接続。** [ResidDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/ResidDesc.lean) は商核上自明な残余指標を降ろし、開核・相異性は商写像と全射で保存する。[PairDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/PairDesc.lean) は pl_chBar による群差の消滅と gdet_desc を用い、ψ を変えず polar・ordinary・inertia を push と全射で移す。[AutDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/AutDesc.lean) は係数環、加群、重み、ut,U,s および ex を維持し、群準同型の可換性で splitting 多項式を一致させ、θ と両加群写像を保存する。[NonssDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/NonssDesc.lean) は群環の全射 p_* について各群元の持ち上げ s を用い、[g]−[s(p(g))]=[s(p(g))]([s(p(g))⁻¹g]−1) を閉関係イデアルに入れる。任意の有限精度・開正規 V で商側 V'=p(V) を取り、CH・ordinary・inertia および群差・スカラー生成元を持ち上げる。これにより push された関係から元側への所属を得る。体 κ に特殊化後もこの生成元比較と核の包含から新商→旧商の全射、旧 NonSS から新 NonSS。DiscSt は DiscStMap で同値。RawMain はこの Resid/Pair/TWAut/Pt と同じ素点・台のデータで core に Q.proL を渡す。

判定：PL 商の生成条件、表現・cocycle の降下、B1/B2 の同じ指数での保存を再計算し別観点で再読した。Resid/Pair/TWAut/NonSS は組立てと関係の方向まで照合したが、pl_chBar・gdet_desc、NP.desc/Kap.desc と局所証人比較の内部全証明、最初の Norm/Choice/ArPl と NP/Kap/B1/B2/Eig の同一許容データ供給は別途残る。PLAN のみ追記。第三者独立査読・外部 Lean 全再ビルドは承認済み除外。

### 横断監査第47回（2026-12-20）：混合標数の PL 消滅・Amitsur 係数・determinant law の商への降下

固定版40e56bab026552e089d7afcfeff08d2defb9c005。第46回の PairDesc と NonssDesc が共通に使用する pl_chBar と、DClosed・GdetDesc の内部を確認する。第42回の CH⊂ker D と第46回の PlSub を入力とする。O は完備 DVR、B は IsCO O B、m=m_B、剰余体の標数 ℓ は素数。群 G.G₀=ker η、H は全群の開正規部分群で H⊂G.G₀、残余指標が H 上自明。

#### 1. 混合標数での有限精度の冪

[ProLUnits.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/ProLUnits.lean)：任意の単位的環 E（非可換可）と両側イデアル J に対し、ℓ·1∈J, x−1∈J とする。y=x^(ℓ^j) と置き、幾何和から y−1∈J。帰納仮定 y−1∈J^(j+1) のもと、
y^ℓ−1=(y−1)Σ_(i=0)^(ℓ−1)y^i,
Σ y^i=ℓ·1+Σ(y^i−1)∈J。
従って y^ℓ−1∈J^(j+2)。j=0 は x−1∈J。x の冪どうしだけを交換するので環 E の可換性は不要。標数ℓとは仮定しない（第46回 UnipOf の標数ℓ計算とは別）。

[PlChBar.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/PlChBar.lean) の exists_prime_power_pow_eq_one：任意 B 代数 E、m^N の中央係数の像が0、p∈B[X]、p(x)=0、p−(X−1)^n の全係数が m に属するとする。K=ker(ev_x:B[X]→E) は可換環 B[X] のイデアル。a∈m ⇒ ev_x(C(a)^N)=0、よって m B[X]⊂√K。p∈K と係数条件から (X−1)^n∈√K、したがって X−1∈√K（n=0 なら 1∈√K, K=B[X]）。ℓ∈m だから J=(ℓ,X−1)⊂√K。例えば ℓ^a,(X−1)^b∈K (a,b≥1) と取れば J^(a+b−1)⊂K、各生成モノミアルの指数和からいずれかの冪で割り切れる。原実装は有限生成イデアルの冪包含を使い J^j⊂K を取得。ProLUnits で X^(ℓ^j)−1∈J^(j+1)⊂J^j⊂K、評価して x^(ℓ^j)=1。E を可換とする必要も、p(x)=0 から x=1 と推論する必要もない。N=0 の商は零環で等式成立。

pl_chBar 本体：任意 N と G.G₀ の開正規 V に対して I_{N,V}=span(CH_D∪Z∪m^N[1]∪{[v]−1:v∈V})、q:B[G.G₀]→E=B[G.G₀]/I_{N,V}。f(h)=q([h]) は乗法準同型（像は単元）、U=ker f は V を含み開正規。h∈H について p_h=χ_D([h]) は剰余体上で (X−1)^n（残余対角表示が I となるため det(XI−I)）。[ChEltOne.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/ChEltOne.lean)・[DToDetCH.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DToDetCH.lean) と第42回の CH の評価係数から p_h(q([h]))=0。m^N の像は0。前段より f(h)^(ℓ^e)=1。第46回 PlSub により PL(H) の元は U に属する。したがって [k]−1∈I_{N,V} が任意 N,V で成立し、[k]−1∈chBar_D Z。ここで e は N,V,h に依存可。全精度で同一指数を選んだという主張ではない。Z は任意の追加関係集合であり、Z の元が Kills であることはこの補題の仮定でない。

#### 2. Amitsur 型の整数係数公式（有限精度で全係数代数に対する消滅を保証）

[DAmitsur.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DAmitsur.lean)：自由非可換語の長さによる加法群 J_a を、長さ≥a の語の整数倍の有限和とする。J_a J_b⊂J_(a+b)、負号で閉じ、a が増えれば包含は減る。amJ_step は d∈J_(N+1) に対し 1+d を非空語 w による因子 (1+c w) の有限順序積 P と比較する。d=u+v で P_u=1+u+e, P_v=1+v+e'（e,e'∈J_(N+2)）なら P_uP_v=1+u+v+e+e'+(u+e)(v+e')。積誤差は J_(2N+2)⊂J_(N+2)。単一語は誤差0、零は空積。amJ_fac の帰納：1+Σ x_i=P+d、P=1+q、q∈J_1,d∈J_(N+1)。amJ_step で P'=1+d+e, e∈J_(N+2) とすると PP'=P+d+e+q(d+e)。新しい誤差 −e−q(d+e)∈J_(N+2)。従って任意 N で次数 N 以下の因子分解。自由 Z 代数で選んだ同じ有限リストを任意環の x_i へ写し、長さ>N の語が全て0なら厳密等式。因子の順序を交換していない。

amF：w の各文字の出現回数ベクトル β(w) を取り、一般係数 t_i の語 w(t_i x_i)=t^β(w)w(x_i)。長さと |β| が一致。D(1+c t^β w)=1+Σ_(i=1)^n c^i t^(iβ) λ_i(w)（整数 c のスカラー冪、d_chi の符号規約は λ_i）。よって形式変数 z_(i,w) を使った各因子は 1+Σ_i c^i t^(iβ) z_(i,w)。係数の重み iβ(w) と t の多重次数が一致する性質は積の畳み込みで保存。固定多重指数 α の係数を取るため N=|α|、次数>N の全モノミアルが生成するイデアルで一般係数環を商にする。この商では長さ>N の語が0なので先の因子分解が適用できる。D の自然性で元の多項式の値と各因子の law の積が商で一致。差に現れる任意のモノミアルは次数>N の生成モノミアルで割り切れるので α の係数は0。従って α 係数は λ_i(w), 1≤i≤n、非空語 w の整数係数多項式で表される。割り算や n! の逆元を用いず、正標数でも有効。係数の次数保証は原実装 amGood_prod の重み付き斉次性に対応。

[ExistsOpenNormalSubgroupKillsOfGroupDetLawIsCont.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/ExistsOpenNormalSubgroupKillsOfGroupDetLawIsCont.lean)：各 λ_i([g]) mod I^N は局所定数。コンパクト G 上の有限個の開閉ファイバーについて、それぞれ右乗法で保つ単位近傍をコンパクト性から選ぶ（各点の積の連続性で開被覆を作り有限交叉）、さらに i=0,…,n の有限交叉を取る。これに含まれる開正規 H_N を選べば全 g と h∈H_N で λ_i([gh])≡λ_i([g]) mod I^N。二つの群元族 g_a,g'_a が H_N 商で一致すれば各非可換語の像も一致し、d_amitsur の全係数が一致。任意の係数代数への一般変数評価で D_N(1+Σ s_a[g_a])=D_N(1+Σ s_a[g'_a])。h∈H_N, u=Σ s_a[g_a] に対し二重の添字族 (g_a h,g_a) と (g_a,g_a)、係数 (s_a,−s_a) を比較すると D_N(1+u([h]−1))=D_N(1)=1。有限精度の λ_i の連続性を全群環元に対する Kills に昇格する核心はこの整数係数公式であり、群元上の trace だけで determinant law を決めたわけではない。

#### 3. 閉関係の Kills

[DClosed.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DClosed.lean)：I-adic Hausdorff な A と連続 law D、全 z∈Z が Kills を満たすとする。y∈closureIdeal(I,Z)。各 N で上節の H_N を取り、y は Z、I^N の中央係数、H_N 群差の生成両側イデアルに属する。法 I^N の law D_N に対し、第42回の Kills⇔det kernel と自然性から Z の像が kernel、中央係数は0、群差は上節で Kills。kernel が両側イデアルなので y の像も Kills。一般係数環 A[t_1,…,t_k] 上の有限群環元 h に対する D(1+hy)−1 の各係数は全 N で I^N に入る。I-adic 分離性により全係数0。任意の A 代数 S では分離性を仮定せず、[DKillsPoly.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DKillsPoly.lean) の一般係数特殊化を使う。具体的に S⊗_A E の任意 h は有限和 Σ s_i⊗e_i（e_i は A 加群生成集合から選べる）。一般係数 t_i⊗e_i の等式を t_i↦s_i で評価すれば D_S(1+h(1⊗y))=1。よって y は Kills。CH⊂ker D を用い Z=CH_D として pl_chBar の Z=∅ の結論を適用すると PL 核の群差が Kills となる。追加 ordinary/inertia 関係を全て Kills と仮定してはいない。

#### 4. 商への自然な law の構成

[DFactor.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/DFactor.lean)：A 代数の全射 f:E→E' と ker f⊂ker D を仮定。任意の可換 A 代数 S について f_S=id⊗f は全射。右完全性で S⊗ker f→S⊗E→S⊗E'→0 は完全（S の平坦性は不要、左端の単射は主張しない）。f_S(x)=f_S(y) なら x−y=Σ s_i⊗k_i, k_i∈ker f。各項を順次加える際 D の kernel 定義を u=s_i⊗1,v=1 で適用すると D_S(y+Σ s_i⊗k_i)=D_S(y)。従って D'_S(z)=D_S(x)（f_S(x)=z）は代表独立。積 x x'、単位1、スカラー倍 sx はそれぞれ像の積・単位・スカラー倍の代表だから乗法性・単位・斉次性を保存。係数代数写像 S→T と f_S,f_T の可換性は純テンソルで一致して全体へ拡張、自然性が従う。任意の別の降下 law は全射 f_S の代表上で同じなので一意。

[GdetDesc.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/GdetDesc.lean)：全射群準同型 p:G→G' に対し群環写像 f:A[G]→A[G'] は各群元を持ち上げて全射。集合論的 section s を選び z=[g]a なら z−s_*(f(z))=[s(p(g))]a([s(p(g))⁻¹g]−1)。右因子は群核の群差なので Kills、すなわち ker D。線形和に拡張し f(z)=0 なら z∈ker D。DFactor を適用。[OfDetToDet.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CommutativeAlgebraHeight/OfDetToDet.lean) の toT と ofT は S[G]≃S⊗_A A[G] を [g]s↦s⊗[g] と純テンソルの係数変換で与え、順逆は単項式と純テンソルで恒等。群写像と toT の可換性を単項式上で確認し、一般の係数代数における comap の一致を得る。PairDesc はこの law を使い、全射と商位相から連続性、残余指標、polar、ordinary、inertia を戻す（第46回）。NonssDesc は同じ pl_chBar の任意 Z 版で旧閉関係の核所属を供給する。

**判定。** 混合標数の冪・根基からの有限冪包含・CH 商での PL 消滅、Amitsur の非可換因子分解の誤差次数・整数係数、連続性から閉関係の消滅、テンソル右完全性を使う商 law の代表独立と自然性を再計算し、別観点で再読。第46回の pl_chBar/gdet_desc/DFactor の残責務をこの範囲で供給した。d_chi の係数一般論と Mathlib の基礎定理は参照入力。次は NP.desc/Kap.desc の局所条件と点の生成、最初の算術データ供給。PLANのみ追記、同一担当者の検算・再読。外部Lean全再ビルド・第三者独立査読は承認済み除外。

### 横断監査第48回（2026-12-20）：NP/Kap の構造・局所証人・有限生成性と Kap の存在

固定版40e56bab。第46回の点・Selmer 降下の内部条件と、第4回以降の Choice に必要な Kap の存在を確認する。[PairedDualFirstOrderDualMatrixSpace.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/PairedDualFirstOrderDualMatrixSpace.lean) で F=G.frame、A=K[[t]]、K 有限体（ℓ 進整数環からの代数写像を持つため標数 ℓ）、n 次元表現 ρ、ブロック分割 a,n−a (1≤a≤n)、Ev は同一ブロックの成分のみ許す行列、Od は異ブロックの成分のみ許す行列。NP は N3/N4 までを構造体の field として含まない（別の述語）。Kap の g は Selmer の自由階数であって n やブロック数ではない。

#### 1. SelZ と Bd、局所補正の意味

SelZ(F,t,ρ,w,wi,V) の六条件：値が指定 A 部分加群 V に属する、成分の全 t-adic 精度で局所定数、z(gh)=z(g)+ρ(g)z(h)ρ(g⁻¹)、z(cgc⁻¹)=−z(g)^T、指定 Iu 上で0、各 v に Y∈V が存在し LocAt を満たす。LocAt は各局所元 h∈Gv(v) について wi_v(z(φ_v h)−dY(φ_v h))w_v の strictly lower 成分が0、h∈μ_v の場合は対角成分も0。dY(g)=ρ(g)Yρ(g⁻¹)−Y。Bd は Y∈V, Y^T=−Y, z=dY という存在条件であり、SelZ の全条件を自動的に含む集合と定義されてはいない。

[SelSub.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/SelSub.lean)：d(Y+Y')=dY+dY', d(cY)=c dY は行列積の分配性と中央 A スカラーから従う。二つの局所証人 Y,Y' に対して z+z' の証人 Y+Y'、cz の証人 cY とする。各成分の補正は足し算・スカラー倍に可換なので下三角と μ 上対角の零条件を保存。その他の五条件は V の部分加群性、局所定数性の有限和、cocycle 式・transpose の線形性、inertia 上の零から閉じる。零の証人は0。Bd の加法・スカラー閉性も Y の反対称性と dY の線形性から従う。この補題は S=SelZ, B=Bd の二つを同じ関数加群 M の部分加群とするが B⊂S は仮定しない。

DD(X,g) の ep_i ep_j=0、ep'_i ep'_j=0、ep_i ep'_j=δ_ij η、η と正次数成分の積0。E_κ(g)=Σ ep_j κ_j(g), E_Y(v)=Σ ep_j Y_jv と置く。E_κ(g)E_κ(h)=E_Y(v)^2=E_κ(g)E_Y(v)=0（係数の ep 同士が零）。ρ1(g)=(1+E_κ(g))ρ(g) は cocycle 式で乗法的：ρ1(g)ρ1(h)=[1+E_κ(g)+ρ(g)E_κ(h)ρ(g)⁻¹]ρ(gh)=ρ1(gh)。w1=(1−E_Y)w、wi1=wi(1+E_Y) なので wi1w1=I=w1wi1。局所元 φ_v h に対して
wi1ρ1 w1 = wi[1+E_κ+E_Y−ρE_Yρ⁻¹]ρw = wi[1+Σ ep_j(κ_j−dY_j)]ρw。
従って元の w⁻¹ρw と wi(κ−dY)w が上三角で、その積も上三角。μ 上では補正の対角0なので対角指標を変えない。w1 の符号が負、wi1 の符号が正であることが必要。これは第39回の局所補正と整合し、全 DD 変形で任意の二次項が零と置くものではない。

#### 2. 商への NP/Kap の保存

[SecondSelmerSpanBoundAtAllLevels.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/SeparableMatrixStability/SecondSelmerSpanBoundAtAllLevels.lean)：p:G.Γ→G'.Γ の全射、η',ε',c',φ',φu' の保存を仮定する。η' p=η なので G₀ の元は G'₀ へ写る。任意 y∈G'₀ の原像 x は η(x)=η'(y)=1 だから p₀:G₀→G'₀ も全射。コンパクト Hausdorff 間の連続全射なので商写像。p₀(cx c⁻¹)=c'p₀(x)c'⁻¹、p₀φ=φ',p₀φu=φu'、円分指標の核 F.G' の membership は引戻しで同値。locConst_iff は全ファイバーの開性を商位相で比較、adicCont_iff は各冪商に適用。

z':G'₀→M を引き戻すと、SelZ の値条件・cocycle・共役条件は p₀ 全射により逆向きも成立。Iu は同じ Ju の φu 像なので局所元を変えず inertia 条件を比較可能。dY(p₀ g) は引き戻した ρ による dY(g) と一致（逆元を保存）。LocAt は全 h∈Gv(v) を同じまま使い、局所写像の可換性で補正行列の各成分が等しい。局所証人 Y は変更不要。従って sel_iff と bd_iff が両方向で成立する。これらは任意の z:G₀→M が降下するとは主張せず、すでに引戻しの形である z' の条件を比較する（任意 cocycle の降下は第46回 CocPl/SelDesc）。

NP.desc：ρ'(p₀ g)=ρ(g) から、同じ K と a、w、ty、ψ を使用。連続性は adicCont_iff、form と blk は全射、span は t^s Z の旧生成表示を p₀ の像へ置換（円分核 membership 保存）、ine は φu の可換性。w_blk,ψ_mu は不変、tri は ρ'(φ'v h)=ρ(φv h)、N1 の捻り指標は ε'φ'=εφ により一致。NP.desc_ρX は任意係数代数 X への行列成分 map と p₀ の合成可換性。Kap.desc：κ'_j(p₀ g)=κ_j(g)、同じ g と Y_jv。mem と loc は sel_iff,locAt_iff、indep は Σ c_jκ'_j が Bd なら引戻して旧 indep で全係数0。gen は新 z'∈SelZ を引き戻して旧 gen の s,c を取得し、t^s z'−Σ c_jκ'_j の Bd 条件を bd_iff で戻す。よって t-saturation の生成条件を保つ。PtDesc の b1/b2, f, eig との接続は第46回。ここで N3/N4 の新たな成立を NP.desc だけから主張しない。

#### 3. 有限 cocycle から有限生成加群

[LocallyConstantCocyclesFiniteOfPhi.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/LocallyConstantCocyclesFiniteOfPhi.lean)：有限加法群 M（ℓM=0）、作用 ρ:G→End M が各 m 上局所定数。H=kerρ=∩_(m∈M){g:ρ(g)m=m} は有限交叉で開正規。G/H は有限。任意 cocycle z は z(1)=0、H 上 z(hh')=z(h)+z(h')。ΦCond の Hom(H,C_ℓ) 有限性から各加法双対 f:M→F_ℓ との合成 fz|H の候補は有限。M は有限 F_ℓ 線形空間、双対は点を分離。よって z|H の候補有限。有限商の代表 r の z(r) と z|H を知れば z(rh)=z(r)+ρ(r)z(h) が全値を決定する。G の TopFG を仮定せず ΦCond を使う。この ΦCond は [PhiSub.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/PhiSub.lean) で開部分群 G₀ へ移る：G₀ の開部分群の G への包含像も開、同型で開核指標が対応する。

[MemPowSmul.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/MemPowSmul.lean) の z1Fg：A=K[[t]]、M は有限自由 A 加群、C は全 adic-continuous cocycle の A 部分加群。各点で t^N M の交叉が0なので C も t-adic separated（C の t^N 倍に属すれば全点で t^N M）。Φ:C→(G→M/tM) の核を考える。z∈kerΦ なら点ごとに z(g)=t w(g) と書ける。M の自由性から t は非零因子、w は一意。cocycle の両辺に t を掛けると z の式に一致するので t を消去して w も cocycle。法 t^N の局所定数性は z の法 t^(N+1) の局所定数性から t を消去（t v∈t^(N+1)M ⇒ v∈t^N M）。従って w∈C、kerΦ=tC。M/tM は有限 K ベクトル空間で ℓ 倍0、還元作用も局所定数。上の有限 cocycle 定理で C/tC は有限。

[nakayama.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/LocalRingsCompletion/nakayama.lean)：分離加群 C の有限な C/tC の生成元を c_1,…,c_r∈C に持ち上げる。任意 z∈C は z−Σ a_0i c_i∈tC なので z=Σ a_0i c_i+t z_1、これを z_1,… に反復。部分和係数 A_Ni=Σ_(j<N)t^j a_ji は A の Cauchy 列で A の完備性により a_i に収束。z−Σ a_i c_i∈t^N C が全 N で成立するため分離性で0。C 自身の完備性は仮定しない（有限自由係数環が完備で十分）。従って C は有限生成、A は Noetherian なので任意部分加群 Z⊂C も有限生成。元の Selmer 条件を満たす z/t が Selmer 条件を保存するとの仮定は不要で、飽和性の証明は全 cocycle 加群 C で行う点が重要。

[AcConst.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/AcConst.lean) の matFg：係数 R は A 上有限自由、M=Mat_n(R) も有限自由（rank n² rank_A R）。作用 g·m=χ(g)ρ(g)mρ(g⁻¹) の乗法性は χ の中央性と ρ の準同型性。各行列成分は χ(g) Σ_(u,v) ρ(g)_iu m_uv ρ(g⁻¹)_vj、逆元写像の連続性と有限和・積の局所定数性で各 t^N 精度に連続。成分ごと t^N の差は行列全体として t^N M の元（各成分の係数をまとめた行列を作る）。z1Fg を適用して所定の部分加群の有限生成を得る。DD(A,g) は rank 2g+2 の有限自由なので第11回 DetFin の twisted cocycle にも適用可能。

#### 4. Kap の存在

[MaxIndep.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/MaxIndep.lean)：S,B⊂M を部分加群、S は有限生成、q:M→M/B。q(S) は DVR 上有限生成で、自由部分 A^g と有限個の t 冪ねじれ巡回加群の直和に分解（DVR の有限生成加群構造定理、既約元は t と同伴）。自由部分の標準基底の原像 κ_j∈S を選ぶ。Σ c_jκ_j∈B なら q(S) の自由成分が (c_j)=0。任意 z∈S に対して q(z)=(v,w) と書き、ねじれ指数の和 N を取れば t^N w=0。t^N q(z)=(t^Nv,0)=Σ t^Nv_j q(κ_j)、従って t^N z−Σ(t^Nv_j)κ_j∈B。q(S) を S/B と置かず、B⊂S を不要にしている。g=0 も空和で成立。
[CharPOfPadic.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/CharPOfPadic.lean) の kapEx：有限体 K の標数 p は素数、p≠ℓ なら p∈Z_ℓ^× が K の0に写り矛盾するので p=ℓ。PhiSub から ΦCond(G₀,ℓ)。SelSub の S,B、matFg (R=A, χ=1) により S.FG、maxIndep (t=X) で g,κ,indep,gen を取得。κ_j∈S から各 v の LocAt の Y_jv を選ぶ。これが Kap の全 field の実供給。B は coboundary のみであり Selmer 商が常に自由という結論ではない。第46回の保存と合わせ、Choice が使う Kap の存在・降下の責務を確認した。

**判定。** NP/Kap 全 field の定義順・局所補正の符号、SelZ/Bd の線形性と引戻し、有限 cocycle の個数、t 消去による飽和、分離性と完備性の使い分け、DVR 自由階数の選択を再計算・別観点再読した。Mathlib の有限生成加群構造定理は入力。残件：Norm の NP 規格化、係数拡大での KapPush/DetPush、Detection の核心、ArPl の算術補助素点と同一許容データ。PLANのみ追記、同一担当者の査読。第三者独立査読・外部Lean全再ビルドは承認済み除外。

### 横断監査第49回：Norm のブロック分解・安定格子・対称形式の規格化（2026-12-20）

固定版40e56bab。第48回の NP/Kap の上流にある norm の core を監査する。対象は [ConjugationDescendsToSubring](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/ConjugationDescendsToSubring.lean)、[BlockForm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/BlockForm.lean)、[LatInt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/LatInt.lean)、[TwoBlock](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/TwoBlock.lean)、[OneBlock](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/OneBlock.lean)、[DualLattice](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/DualLattice.lean)、[AlmostSelfdual](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/AlmostSelfdual.lean)、[SmithZeroOne](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/SmithZeroOne.lean)、[SelfdualRamified](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/SelfdualRamified.lean)、[DiagLocal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/DiagLocal.lean)、[OrthonormalLocal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/OrthonormalLocal.lean)、[FiniteOfGeneratedByOneElement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/FiniteOfGeneratedByOneElement.lean)、[ResSqField](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ResSqField.lean)、[SpanDesc](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/SpanDesc.lean)。以下の A は DVR、F は分数体、π は一様化元とする。場の標数が ℓ であり ℓ≠2 は最後の正規直交化で本質的に使用する。体の拡大前に自己双対格子が必ず存在するとは仮定しない。

#### 1. TypeI / TypeE から表現と極性形式の同時ブロック化

BlockForm の入力は n>0 と TypeI∨TypeE。TypeI では a=n、Q=1、絶対既約性から代数閉包上の全行列 span を得る（irred_iff_span）。TypeE では n=a+b、a,b>0、G′（円分指標の核）上で絶対既約かつ非同型な二成分 r₁,r₂。添字の置換 T により Q を TQ に取り替え、表現を diag(r₁,r₂) とする。各成分の span が全行列という事実だけでは同時 span は全ブロック代数にならない（同じ表現の二コピーでは対角部分に制限される）。逆向きの intertwiner が存在しない条件と、非零 intertwiner が同型になる補題で両向きの非存在を確かめ、density_prod を適用する。これら二つの一般表現論補題の内部証明は別責務として残す。

極性形式の変換は W=(Q⁻¹)ᵀ P Q⁻¹ であり、表現 QρQ⁻¹ と同じ座標で評価する。G′ 上では ε=1、σ(g)=cgc⁻¹ は G′ を保つ対合。Z=W の12ブロックと各成分の極性行列 P₁ について A₁=r₁(g)、R₁=r₁(σg)、S₂=r₂(σg) とおくと A₁ᵀP₁R₁=P₁、A₁ᵀZS₂=Z。従って R₁P₁⁻¹Z=P₁⁻¹(A₁ᵀ)⁻¹Z=P₁⁻¹ZS₂。σ の全射性により P₁⁻¹Z は全 G′ 上の intertwiner、非存在から Z=0。21ブロックも P₂ で同様（W の対称性からも従う）。従って両形式を独立なブロックに分けられる。SpanDesc では体拡大 f:F→F′ に対し同じブロックの行列単位を用いて span の上昇を示し、F 線形な左逆 p:F′→F、p(f(a))=a で各係数を取り出して下降を示す。p を環準同型と誤認しない。

#### 2. 一様分母から安定格子へ

Q,Q⁻¹ の全成分の分母の積 d≠0 を取ると d(Qρ(g)Q⁻¹) の全成分は A に属する（ρ(g) はもとから整）。LatInt では L=Σ_{g,i} A·r(g)e_i を取る。e_i=r(1)e_i なので Aⁿ⊂L、分母条件から L⊂d⁻¹Aⁿ。右側は有限自由、A は Noetherian なので L は有限生成、torsion-free DVR 加群として自由、階数 n。r(h)r(g)e_i=r(hg)e_i より L は安定、h⁻¹ にも同じ議論を使うので制限は可逆。L の基底を列とする Q₀ に対し r(g)Q₀=Q₀r₀(g)、r₀(g)∈GL_n(A)。Q₀ は F 上可逆。積と単位は Q₀ を消去し A→F の単射で確かめる。H₁=Q₀ᵀHQ₀ の対称性、det H₁=(det Q₀)² det H≠0、r₀(g)ᵀH₁r₀(σg)=u(g)H₁ を直接代入で再計算した。

#### 3. 双対格子の差を一段に縮める

B は非退化対称形式、L#={x:B(x,L)⊂A}。基底と B 双対基底から L# も格子、L##=L。任意の二格子には有限生成元の分母を払う共通 π^s が存在する（DualLattice）。r(g) が L を保てば B(r(g)x,z)=u(g) B(x,r(σg)⁻¹z)∈A より L# も安定。最初 L←L∩L# とすることで L⊂L#、π^mL#⊂L をある m≥0 で得る。m≥2 のとき k=m−1、W=L+π^kL#。W⊂L#、B(L,π^kL#)⊂A。また B(π^kL#,π^kL#)⊂A は π^{2k}L#⊂π^mL#⊂L（2k≥m）より従う。ゆえに W⊂W#。反変性から W#⊂L#、従って π^kW#⊂π^kL#⊂W。W も安定格子であり m→m−1 の有限帰納で πY#⊂Y⊂Y# に至る（AlmostSelfdual）。

SmithZeroOne：Z=Y# の A 基底で Y の Smith 係数 a_i を取る。πZ⊂Y より各 a_i|π、π は既約なので a_i は単元または単元倍の π。単元を吸収すると Z の基底 b_i に対し Y の基底 c_i=π^{δ_i}b_i、δ_i∈{0,1}。Q を b_i の列、D=diag(π^{δ_i}) とする。M=QᵀHQD の ij 成分は B(b_i,c_j)∈A。さらに M⁻¹ の k 行を係数とする Σ_i(M⁻¹)_{ki}b_i は c_j との pairing が δ_{kj} なので Z に属し、その b_i 座標は A に属する。従って M∈GL_n(A)。安定性から R,T∈Mat_n(A) に対し r(g)Q=QR、r(g)QD=QDT、ゆえに RD=DT。

#### 4. 二次分岐で整かつ非退化な形式を作る

j₁:A→A′ を t↦s²（A=A′=K[[t]] として変数を区別）とし、E=diag(s^{δ_i})。f₁ は分数体への延長。E²=f₁(D)。新基底 Q′=f₁(Q)E の Gram 行列 H′=E f₁(QᵀHQ) E。旧 H₀=QᵀHQ は対称、M_{ij}=H₀,ij π^{δ_j}。両 δ が1なら H′_{ij}=f₁(M_{ij})、両0なら同じ、δ_i=1,δ_j=0 なら s f₁(M_{ij})、δ_i=0,δ_j=1 なら s f₁(M_{ji})（対称性）。全成分が A′ に属し、det H′=(det E)² f₁(det H₀)=f₁(det M) は単元。新表現 E⁻¹ f₁(R) E の成分は、δ_i=δ_j なら f₁(R_{ij})、δ_i=0,δ_j=1 なら s f₁(R_{ij})、δ_i=1,δ_j=0 なら RD=DT より R_{ij}=πT_{ij} なので s f₁(T_{ij})。g⁻¹ にも適用し GL_n(A′) を得る。行列積と単位は分数体で一致して整環の単射で降下する。これは SelfdualRamified の四成分の場合分けと一致する。

#### 5. 剰余体拡大と Hensel による正規直交化

sqExt の単射性は j₁(f) の 2m 次係数が f の m 次係数であること、局所性は定数項、有限性は f(s)=f_even(s²)+s f_odd(s²) から {1,s} が生成することによる。ResSqField では有限体 K の全 a∈K に対する ∏(X²−a) の分解体 K′ は有限であり全 a の平方根を含む。K→K′ の基底を係数ごとに展開すれば K′[[s]] は K[[s]] 上有限、単射と局所性も係数と定数項で確認。

DiagLocal：対称な単元行列式の行列 H′ の指定行には単元成分 H′_{ij} がある（なければ随伴行列との積の対角 det H′ が極大イデアルに入る）。i≠j の場合 e_i±e_j の値の差は4H′_{ij}、2 が単元なので両方とも非単元にはなれない。単元 pivot a に対して P=[[1,−a⁻¹B],[0,I]] を使うと Pᵀ[[a,B],[Bᵀ,D]]P=diag(a,D−a⁻¹BᵀB)。残りの Schur complement は対称、det は単元。帰納で diag(c_i)（全 c_i∈A′×）。OrthonormalLocal：j₂(c_i) の剰余類は非零平方、持ち上げ a₀ における X²−j₂(c_i) の導関数2a₀は単元。完備局所環の Hensel 性で a_i²=j₂(c_i)、a_i は単元。diag(a_i⁻¹) の合同変換で Gram 行列は I。OneBlock の Q= f₂f₁(Q₀) f₂(P) P₂ は三つの変換の積、TwoBlock はこの構成を各ブロックに適用して直和し、積・転置・det のブロック公式で結合する（空ブロックも空行列として許容）。

#### 6. Norm core への接続

元のブロック化を Q_b とすると総変換 T=f(Q_b⁻¹)Q′、ρ_new(g)=T⁻¹f(ρ(g))T、Tᵀf(P)T=I。Q′ はブロック対角、逆行列も Q′ᵀ f(H) からブロック対角、同じ Ev の共役自己同型なので span は保持される。有限単射局所写像 j=j₂∘j₁ とその分数体拡大 f が存在し、a=n または a+b=n の情報を失わない。ここまでが core の供給。Norm の残り（局所旗の整基底化、連続性、N3/N4、det law、ψ の保存）は次の監査へ渡す。今回は数学的再計算と別観点再読を行い、非零分母・行列の向き・四成分・指数減少を照合した。irred_iff_span/density_prod の内部、Mathlib の格子/Smith/Hensel 基礎定理は入力として明示し、全外部 Lean の再ビルドを行ったとは主張しない。

### 横断監査第50回：Norm の局所旗・指標・検出条件と同時ブロック span（2026-12-20）

固定版40e56bab。第49回の Norm core に続き、[FlagFDiagonalise](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/FlagFDiagonalise.lean)、[ExistsIntegralBlockIwasawaDecomposition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ExistsIntegralBlockIwasawaDecomposition.lean)、[FlagBasis](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/FlagBasis.lean)、[Iwasawa](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsOfValILeOne.lean)、[SpanInt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/SpanInt.lean)、[ConjCont](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ConjCont.lean)、[SolBase](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/SolBase.lean)、[ZlUniq](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ZlUniq.lean)、[ClosedOfComb](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ClosedOfComb.lean)、[ConjugationDescendsToSubring](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/ConjugationDescendsToSubring.lean) の norm 本体を監査する。前回残した [IrredIffSpan](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/IrredIffSpan.lean)、[DensityProd](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/DensityProd.lean)、[IntertwinerIso](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/IntertwinerIso.lean) も補う。

#### 1. 同時 span の一般論

[Burnside](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CyclotomicBounds/ClassNumberBounds/IrreducibleSpans/Burnside.lean) は表現像の積閉性により adjoin と線形 span を同定し、行列と線形自己準同型の同型を介して [BurnsideEnd](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/IntegralCasts/CapelliIdentities/BurnsideEnd.lean) を適用する。代数閉体上の有限次元単純 S 加群 V では End_S(V) がスカラー体であるという Mathlib 補題（Schur）、Jacobson density を V の有限基底に適用し、任意の K 線形自己準同型が S の元と基底上で一致するので S=End_K(V)。零次元も End=0。逆に全行列に安定な非零部分空間は非零座標を行列単位で移して全基底を含む。これらは既存の Mathlib 一般定理を入口とする。体拡大での span 上昇と下降は行列単位の係数と線形左逆（第49回 SpanDesc）または基底行列式の非零性で従う。

IntertwinerIso：V が A_g V=VB_g を満たせば ker V は全 B_g、im V は全 A_g に安定。両 span が全行列なら ker V=0、im V=全空間（V≠0）、逆行列 V′ が得られる。自己 intertwiner は全行列単位と可換なので、E_ii との可換性から非対角成分0、E_ij から全対角成分一致。DensityProd では S=adjoin{(ρ_s(g))_s}、各座標への射影全射。s≠t で ker(pr_t|S)⊂ker(pr_s|S) と仮定すると F 線形・乗法的写像 h:Mat_{d_t}(F)→Mat_{d_s}(F)、h(x_t)=x_s が誘導される。j₀ を固定し、h(E_{j₀j₀})≠0（零なら h(E_{jj₀})=0、Σ_j E_{jj₀}E_{j₀j}=I より h(I)=0、矛盾）。その非零列 v に対し V の j 列を h(E_{jj₀})v と取れば j₀ 列は v、h(B)V=VB は B E_{kj₀}=Σ_j B_{jk}E_{jj₀} より従い、非零 intertwiner に矛盾。よって x_t=0,x_s≠0 の x∈S が存在する。非零成分 c=x_s,ab を選び、p_i,q_i∈S の s 座標を c⁻¹E_{ia},E_{bi} とすると Σ_i p_i x q_i は s 座標 I、t 座標0。全 t≠s について積を取れば s のみ I の e_s が得られ、任意の座標族 Y は Σ_s z_s e_s（z_s の s 座標が Y_s）と表せる。従って同時 span は直積全体。この計算で s,t の次元が等しいとは仮定しない。第49回の TypeE に接続。

#### 2. 旗基底のブロック適合化

局所の旗の仮定を g r(h)g⁻¹=T(h) 上三角、対角 ψ_i(h) と書く。元のブロック射影 e=diag(1_{i<a}) は r(h) と可換、E=g e g⁻¹ は冪等で T(h) と可換。ψ_i が相異なるので i>j について ψ_i(h)≠ψ_j(h) となる h が存在する（全対を同時分離する一つの h は仮定不要）。下三角成分を i−j が大きい順に帰納する。TE の ij 成分で k<i は T_{ik}=0、k>i は E_{kj}=0（既に処理）。ET の ij 成分で k>j は T_{kj}=0、k<j は E_{ik}=0（既に処理）。従って (ψ_i(h)−ψ_j(h))E_{ij}=0、E_{ij}=0。上三角 E の冪等性から対角 e_i∈{0,1}。D=diag(e_i)、U=ED+(I−E)(I−D) は上三角、対角 e_i²+(1−e_i)²=1、EU=ED=UD。ゆえに U は可逆。w₀=g⁻¹U とすると e w₀=w₀D、各列は対応するブロックに属する。w₀⁻¹r(h)w₀=U⁻¹T(h)U は上三角で対角 ψ_i(h) を保持する（上三角積の対角は同じ添字の対角の積）。

#### 3. ブロックを壊さない Iwasawa 分解

任意の g∈GL_n(F) に対する g=k b₀（k∈GL_n(A)、b₀ 上三角）を再計算。第1列に最大の乗法的付値（DVR の加法的付値では最小）を持つ非零 pivot を選び、行交換で先頭に置く。他の成分との比は A に属するため A 上の行 transvection で先頭以外の第1列を0にする。非零 det により残小行列も非零 det、次元帰納で残りを処理。すべての行操作の det は単元、逆操作を集め k とする。n=0 は空行列。

ただし普通の Iwasawa だけでは k のブロック適合性は保証されない。原実装は w₀=k b₀ と c=b₀⁻¹ を取り、c′_{ij}=c_{ij} if ty(i)=ty(j), otherwise 0 とする。c′ は上三角で対角は c と等しいから det c′=det c≠0。行のブロックを bl(i) とすれば (w₀c′)_{ij}=k_{ij} when bl(i)=ty(j)、それ以外0。理由は和の添字 l で w₀,il≠0 なら bl(i)=ty(l)、c′_lj≠0 なら ty(l)=ty(j)。適合する成分では除かれた項が元から0、不適合では全項0。従って w=w₀c′ は A 成分を持ち、det w=det(w₀)det(c′)=det(w₀)det(c)=det k∈A×（A→F の単射）。w∈GL_n(A) であり w⁻¹r(h)w=c′⁻¹(w₀⁻¹r(h)w₀)c′、上三角性と対角を保つ。FlagBasis ではこれを体の等式から整環に降ろす。分数体の基底を単に「整」とみなしていない。

#### 4. 連続性・局所指標・N3/N4

ConjCont：j:A→A′ は局所写像なので j(t)^N∈(t′)^N。T,T⁻¹ の共通分母 c≠0 を取り、c ρ_new(g)_{ij} を旧 ρ(g)_{kl} の j 像の有限線形結合として表す。c の付値 k に対し精度 N+k で旧表現の差を取ると c(ρ_new(g)−ρ_new(h))∈(t′)^{N+k}。c=u t′^k と分解し u を消去すれば差は (t′)^N。従って各成分の adic continuity。SpanInt：F′ 上で Ev の任意整行列 Z は有限線形結合、係数の分母 d を払って dZ が A′-span に入り、d=u t′^s の単元を消去して t′^s Z∈span。これは NP.span の飽和条件であり s=0 の主張ではない。

ZlUniq：有限体 K の標数 p≠ℓ なら p は Z_ℓ の単元で K において0となり矛盾。ℓ=0 の任意係数環への Z_ℓ の二つの写像は a−r(a)∈ℓZ_ℓ（r(a) は 0..ℓ−1 の剰余代表）を殺すため一致する。これで拡大前後の円分指標の係数写像の不一致を排除。ClosedOfComb：旗による指標 ψ(g) は ρ(φ_v(g)) の成分の分数体線形結合。固定分母 d を払うと ψ(g)=1 iff Σ_i c_iρ_i(g)−d=0。各精度で右式の零集合は局所定数写像の閉開ファイバー、分離性から全精度の交わりで閉。従って指標の核は交換子の閉包を含む。μ_v の元 h はアーベル化商の ℓ-primary component に属し、ある ℓ^k 乗が交換子閉包に入る。ψ(h)^{ℓ^k}=1、標数 ℓ で (ψ(h)−1)^{ℓ^k}=0、A は整域なので ψ(h)=1。この μ 条件を N1 から導くのではない。

N3 は G′ に交わる開集合で分離多項式を持つ元の存在であり、相似変換と体拡大が charpoly と分離性を保つことから移る。N4 は全 D0 上の ε(g)ρ(g)Z=Zρ(g) の共通解が0という旧分数体上の条件。SolBase：拡大体を旧体上のベクトル空間とし基底座標 p_i を取る。拡大体上の解 Z の成分を p_i で写すと旧係数が外へ出るため全 D0 上の旧連立方程式を満たす。各 p_i(Z)=0 から Z=0。拡大次数有限を不要とする。新整環の解を T Z T⁻¹ に写せば同じ拡大体方程式の解、したがって0、単射で新整環上も0。twist の係数一致は ZlUniq による。

#### 5. Norm 出力の総点検

j=j₂j₁、f は分数体への延長、T の向きは ρ_new=T⁻¹f(ρ)T、Tᵀf(P)T=I。元旗 g から新分数体旗 f(g)T を取って第2–3節を適用。ψ_new=j_*ψ、N1 の相異と ε twist の非一致は j の単射性・ZlUniq で保存。極性形式・inertia の等式は分数体の相似変換で確認後 A′ に降ろす。指定 Iu⊂旧 r.Ip は norm の入力であって自動的に満たすとはしない。NP の a、ρ、form、cont、span、w、ty、ψ、psiMu、N1 の供給と、別出力 N3、N4、TypeI→a=n を照合。det_of_charpoly は全 g の特性多項式の一致から d_gext の各 λ_i 条件を満たすことで law の等式を得る（第47回の整数係数 Amitsur 経路）。群元の trace の一致だけで一般 determinant law を決めていない。

数学的再計算・別観点再読済み。第49回の Norm core から規格化済み NP への接続を記録した。Jacobson density、Schur、DVR 格子理論等の基礎一般定理は利用する入力。NP.Ext2 による係数拡大後の Kap・Det 検出条件の保存、Choice/ArPl から同一補助データの供給、外部論文の全対応は未完了。外部 Lean 全再ビルド・独立査読は行っていない。

### 横断監査第51回：有限係数拡大・KapPush/DetPush・onePt の固有値分解（2026-12-20）

固定版40e56bab。第48回で得た Kap、第49–50回で得た NP を同じ補助素点候補に対して拡大する経路。対象は [ExtFree](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ExtFree.lean)、[PushSel](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/PushSel.lean)、[CompSel](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/CompSel.lean)、[KapPush](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/KapPush.lean)、[DetPush](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DetPush.lean)、[SplitEx](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/SplitEx.lean)、[CaDvrIc](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDvrIc.lean)、[CaDvrPs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AlgebraTools/CaDvrPs.lean)、[PadicHomUnique](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/PadicHomUnique.lean)（extEx, pushNP）、[ResExt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ResExt.lean)、[ExtTrans](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ExtTrans.lean)、[CharPOfPadicAlt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/CharPOfPadicAlt.lean)（onePt）。A=K[[t]], A′=K′[[t′]]。j:A→A′ は有限単射局所写像。NP.Ext2 は表現・指標・ブロック数に加えて w′=j(w)、ty′=ty を指定する。単なる NP.Ext の条件のみで局所補正が保存されるとはしない。

#### 1. 係数抽出写像と連続性

A′ は有限 torsion-free A 加群（j の単射性、A′ の整域性）なので DVR 上自由。A′≠0 から階数 m>0。基底 b_i と座標 p_i:A′→A を取ると y=Σ_i b_i j(p_i(y))、p_i(j(a)y)=a p_i(y)、p_i(b_j)=δ_ij。p_i は加法的かつ A 線形であり一般に乗法的ではない。j(t)=u(t′)^e（単元 u、e≥1。e=0 なら局所性に反する）。y∈(t′)^{eN}A′ なら y=j(t^N)u^{-N}y₀ なので p_i(y)∈t^N A。精度 N の座標の連続性には新環の精度 eN で十分。PushSel では逆方向 j(t)^N∈(t′)^N を用いる。m と e を同一視せず、有限拡大の次数を勝手に非分岐としない。

#### 2. Selmer 条件と Kap の保存

Z を新環の行列、M を旧環の行列とすると p_i(j(M)Z)=M p_i(Z) は各成分 Σ_k j(M_{ak})Z_{kb} に線形性を適用して得る。p_i(Zj(M))=p_i(Z)M も係数環の可換性による。CompSel はこの両式により cocycle の共役作用、dY(g)、w′⁻¹(z−dY)w′ を旧環に降ろす。Od の零成分、transpose の符号、inertia の零条件は加法性、局所証人は p_i(Y) を用いる。第1節の精度評価で adic continuity。Bd に対しても Yᵀ=−Y が保存される。PushSel は環準同型 j の行列積・逆元・零の保存と局所性から同じ条件を上げる。p_i を環準同型として p_i(Z₁Z₂)=p_i(Z₁)p_i(Z₂) と書いていない。

新基底 κ′_a=j(κ_a)、局所証人 Y′_{av}=j(Y_{av}) を取る。Σ_a c_aκ′_a∈Bd′ なら各 p_i を適用し Σ_a p_i(c_a)κ_a∈Bd、旧 indep から全 i,a で p_i(c_a)=0、従って c_a=0。gen：任意 z′∈Sel′ に対し z_i=p_i(z′)∈Sel、旧 gen より t^{s_i}z_i−Σ_a c_{ia}κ_a∈Bd。N=Σ_i s_i、d_i=u^{-N}b_i j(t^{N−s_i}) と置く。各 y∈A′ に対して
Σ_i d_i j(t^{s_i}p_i(y))=u^{-N}j(t^N)Σ_i b_i j(p_i(y))=(t′)^{eN}y。
従って (t′)^{eN} z′−Σ_a(Σ_i d_i j(c_{ia}))κ′_a∈Bd′（各 Bd 証人を j で上げ、d_i 倍し和を取る）。有限和 N なので N−s_i≥0。g=0 の空和も同じ式。Kap の階数 g が拡大で増えるとの仮定を不要にし、indep/gen/loc 全てを同じ κ′ で供給する。

#### 3. DD と Detects の保存

DD(A,g) の4成分を (a,b,c,d)（b,c∈A^g）とすると積は (aa′,ab′+a′b,ac′+a′c,ad′+a′d+Σ_j(b_jc′_j+c_jb′_j))。J を j の4成分適用、P_i を p_i の4成分適用として、J は環準同型、P_i は加法写像。積の各項に第1節の線形性を適用して P_i(J(x)y)=xP_i(y)、y=Σ_i J(P_i(y))C(b_i)。P_i の eta 成分は p_i(eta(y))。pairedDualFirstOrderDualMatrixSpace の制約はブロックごとの指定成分の零なので双方の写像で保存。g′=g の添字同定を先に行う（異なる DD 次数の混同なし）。

ρ′_1(g)=J(ρ_1(g)) は κ′=jκ と (I+epM κ)ρ の積から従う。epsD′=J(epsD) は ZlUniq と係数環内の ℓ·1=0 の共通係数性を使用。z′∈TwZ′ に対し z_i=P_i(z′) の cocycle、polar 条件は旧係数の行列積・スカラー倍を外へ出して確認。連続性：C(t′)^{eN}=J(C(t)^N)C(u^{-N}) なので精度 eN から精度 N。検出式 ell_i=eta tr(z_iρ_1)=p_i(eta tr(z′ρ′_1))、線形性で0。旧 Detects は各 i について t^{s_i} z_i = dTw(Y_i)、Y_i の指定 DD 空間 membership と −epsD(k,A,F.c)·Y_iᵀ=Y_i を供給する（TwB の定義。dTw(Y)(g)=epsD(k,A,g)·ρ_1(g)Yρ_1(g⁻¹)−Y。ここで任意の Y を反対称と仮定しない）。同じ N=Σ s_i と d_i で Y′=Σ_i d_i J(Y_i) を取ると、DD の上記分解から (t′)^{eN} z′=dTw′(Y′)。空間 membership は部分加群性、transpose 条件は J のスカラー保存と加法性で移る。これで同じ候補集合 S に対して Detects k S→Detects k′ S。検出集合を拡大のたびに別の集合へ取り替えない。

#### 4. 分離特性多項式の整根分解と完備 DVR

各 P_a=charpoly(ρ(sg_a)) は monic、次数 n、分数体で separable。有限個の P_a の積の分解体 L/F を取る。積自身は異なる P_a 間の重複根があり得て separable と断定しない。各根の最小多項式がある separable P_a を割るので L/F は有限分離拡大。A′=integralClosure_A(L) は有限自由 A 加群、分数体 L の完備 DVR、A→A′ は局所写像、剰余体有限（CaDvrIc；有限性、DVR、完備性の一般定理を入力にする）。[IsDiscreteValuationRingIntegralClosure](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/IsDiscreteValuationRingIntegralClosure.lean) は有限環の剰余加群と分離性から有限性を持ち上げ、maximal ideal の冪と旧 maximal ideal の像の共終性で完備性を移す。Krull–Akizuki、有限環局所完備性等の参照補題の内部全再計算は残す。根は monic P_a の根なので整、A′ に入る。分離性から重複なし、次数 n と splitting から根数 n。根の列 al_a:Fin n→A′ は単射、∏_i(X−al_ai)=P_a の写像像を分数体で確認して A′[X] の単射で降ろす。根がすべて単元や剰余体上でも相異なるとはこの段階で主張しない。

#### 5. 等標数完備 DVR の冪級数表示

CaDvrPs：有限剰余体 k′ の位数 q=ℓ^d>1。X^q−X の各剰余根を Hensel で持ち上げ（導関数 −1）、同じ剰余根の二つの持ち上げ x,y の差 z は z^q=z、z∈m なので z(1−z^{q−1})=0、第二因子は単元ゆえ z=0。等標数の Frobenius で根の和・積も根、剰余に一致するので一意性により持ち上げ s:k′→A′ は環準同型。任意一様化元 t′ を指定し有限打切り Σ_{i<N}s(a_i)t′^i を法 m^N で評価する環写像を作る。積は係数畳み込みで N 未満のみ、互換性から完備性で e:k′[[X]]→A′。e(X)=t′、res(e(f))=f(0)。非零 f=X^k v, v(0)≠0 なら e(f)=t′^k e(v)≠0。全射は x₀=x、x_{i+1}=(x_i−s(res x_i))/t′ として x=Σ_{i<N}s(res x_i)t′^i+t′^N x_N、全 N で一致し分離性から e(f)=x。混合標数でこの表示を無条件に使用していない。

PadicHomUnique.extEx は e⁻¹∘j₀ を新係数写像にし、NP を pushNP で作る。form/cont/blk/ine/ψ_mu/w_blk/tri/N1 は j の単射、局所性、ε の係数一致と行列積保存で移る。span は旧整行列単位 E_ab について t^{s_ab}E_ab が span に入ることを使い、j(t)=u(t′)^e から新 E_ab の t′^{e s_ab} 倍を得る。有限個の指数の和を取り新 Ev の全行列を覆う。w と ty の push が含まれるので Ext2 を供給。ExtTrans は有限・単射・局所性の合成、ρ/ψ/w の map_comp、a/ty の等号の推移を確認。

#### 6. onePt の共通剰余体位数

SplitEx→extEx で得た NP x₁ の有限体の位数 ℓ^d、d>0 を固定する。任意 D>0,d|D なら有限体の埋め込み F_{ℓ^d}→F_{ℓ^D} が存在。ResExt は係数ごとの写像（有限体基底により有限、定数項により局所、X の像 X は既約）を供給する。もう一度 extEx、ExtTrans、KapPush、DetPush を順に適用。各根は e₁⁻¹ で x₁ の冪級数環へ戻して新係数写像で押し出す。単射性と多項式 map_prod から同じ sg に対し分離根の列と因数分解を保つ。最終 x₂ の剰余体位数は ℓ^D、Detects は保持、j は有限単射局所。Choice の有限個の点すべてについて d_i の積または公倍数 D≠0 を取れるため共通位数が選べる。ただし Choice の検出集合の存在と、その実際の補助素点への算術的移送は別責務。

数学的再計算と別観点再読：p_i の非乗法性、両向きの精度、指数 eN と単元補正、DD の cross term、分解体の分離性、Hensel 導関数、根の単射と有限体次数の割り切れを点検した。外部 Lean 全再ビルド・独立査読は未実施。次は Detection の全成立、Choice/ArPl の同一データ供給と PFromAutOf への接続、外部文献の照合。

### 横断監査第52回：DetAlg・DetAsm の検出核心と有限検出集合（2026-12-20）

固定版40e56bab。第48–51回の Kap・Norm・有限係数拡大の後、検出の代数的証明に戻る。対象：[FrameWith](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/FrameWith.lean)、[RelMove](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/RelMove.lean)、[RelPair](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/RelPair.lean)、[DTw](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DTw.lean)、[DerEv](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DerEv.lean)、[DTwAlt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DTwAlt.lean)、[Infres](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/Infres.lean)、[Central](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/Central.lean)、[Shapiro](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/Shapiro.lean)、[BlockPrinc](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/BlockPrinc.lean)、[OddPart](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/OddPart.lean)、[EvenPart](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/EvenPart.lean)、[DSigma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DSigma.lean)、[DetAlg](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DetAlg.lean)、[DetAsm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DetAsm.lean)、[W1sMem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/W1sMem.lean)、[EllClosed](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/EllClosed.lean)、[OmDense](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/OmDense.lean)、[DetFin](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/DetFin.lean)、[FinSub](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/FinSub.lean)、[Detection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/Detection.lean)、[Choice](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/Choice.lean)。以下 F は DetFr の係数体（算術 frame と区別）、H=D.G′、R_g=D.r(g)、A_g(Y)=R_g Y R_g⁻¹、χ=D.χF。H は交換子を含むので正規、χ|H=1、c=χ(g₀)≠1、2≠0。Ev は対角ブロック、Od は非対角ブロック、H 上の R_g の線形 span は Ev 全体。κ は通常、λ は χ-twisted の Od cocycle。転置極性は κ(σg)=−κ(g)ᵀ、λ(σg)=sλ(g)ᵀ、s²=1。φ は Ev の二次補正を伴う cocycle。これらを仮定した検出定理であり、任意の Galois 表現についての検出性ではない。

#### 1. 線形関係の移動と二次 trace の分離

H に台を持つ有限線形結合 b について R(b)=Σ_g b_g R_g、D_z(b)=Σ_g b_g z(g)R_g。H 上で χ=1 のため z が cocycle なら D_z(uv)=D_z(u)R(v)+R(u)D_z(v)（群環の積へ双線形に拡張）。R(b)=0 なら D_z(ubv)=R(u)D_z(b)R(v)。KillsRel の ij 成分消滅を仮定し u,v を H に取り、span により同じブロックの任意の i′,j′ に対して E_{ii′} D_z(b) E_{j′j} の ij 成分が0。これは D_z(b)_{i′j′}。RelMove により一成分の消滅を一つの corner 全体に移す。右から掛ける R_g が Ev なので corner への切断は D_z と交換する。

RelPair では K_k(g)=κ_k(g)R_g、L_k(g)=λ_k(g)R_g、Q(g)=φ(g)R_g+Σ_k λ_k(g)κ_k(g)R_g。H 上では φ の乗法式の commutator と λκ の展開を合わせる。a=κ_k(g), b=A_gκ_k(h), u=λ_k(g), v=A_gλ_k(h) とすると (u+v)(a+b)+[a,v]=ua+ub+va+vb+av−va=ua+ub+av+vb。従って Q(gh)=Q(g)R_h+R_gQ(h)+Σ_k(K_k(g)L_k(h)+L_k(g)K_k(h))。順序 λκ を κλ と置換しない。H 上の検出式は tr Q(g)=0、群環へ線形に延長できる。R(b)=R(b′)=0 のとき R(bd_j)=0、K_k(bd_j)=K_k(b)E_{jj}、L も同様（R(d_j)=E_{jj} を span により取る）。同じく d_i を選ぶ。Q((bd_j)(b′d_i)) の trace は R の項が消え、tr(A E_{jj} B E_{ii})=A_ij B_ji より
Σ_k(K_k(b)_ij L_k(b′)_ji+L_k(b)_ij K_k(b′)_ji)=0。
d_i,d_j の台も H なので trace 条件を適用できる。個々の積が0とはしていない。

#### 2. 導分・二種類の指標分離・全群への延長

DTw：全成分で KillsRel が成立すれば R(b)↦D_z(b) は well-defined な線形写像で、Ev の外へは線形に延長できる。H 上の cocycle の式から Ev 上で導分則。DerEv の明示内導分：各ブロックの代表 β(k) を取り u_k=E_{kβ(k)}, v_k=E_{β(k)k}、Σ u_k v_k=I。Y=Σ d(u_k)v_k。i,j が同じブロックなら Y E_ij=d(u_i)v_j、E_ij Y=Σ(d(E_ij u_k)−d(E_ij)u_k)v_k=d(u_i)v_j−d(E_ij)。よって d(E_ij)=[Y,E_ij]、線形性で Ev 全体に延長。D_z(g)=z(g)R_g だから z(g)=Y−A_gY=dTw_1(−Y)(g)。ここで内導分の符号を反転する。

DTwAlt：K 通常、L twisted、H 上 K+L=(A_g−1)Y とする。Z=A_{g₀}Y、g′=g₀⁻¹gg₀∈H。二つの cocycle 則で K(g)−A_{g₀}K(g′)=−(A_g−1)K(g₀)、L(g)−cA_{g₀}L(g′)=−(A_g−1)L(g₀)。さらに A_{g₀}(K(g′)+L(g′))=(A_g−1)Z。前二式から cK(g)+L(g)=(A_g−1)(cZ−cK(g₀)−L(g₀))。K+L の式を引き、Y₁=(c−1)⁻¹(cZ−cK(g₀)−L(g₀)−Y) と置くと K=(A_g−1)Y₁、L=(A_g−1)(Y−Y₁) on H。c≠1 を実際に使用する。

Infres：J=diag(I_a,−I_{n−a})、J²=I、R_g と可換。Od の cocycle の証人を Y′=(Y−JYJ)/2 に変えると H 上の余境界を保持。残差 w=z−dTw_χ(Y′) は Od で H 上0。h∈H に対し hg=g(g⁻¹hg) の二つの展開から A_h w(g)=w(g)。全 Ev と可換な Od 行列は0：E_ii と可換なら i≠j の成分は0、同一ブロック成分は元から0。したがって全 G 上 w=0。Shapiro は一方の corner P の証人を V=PY とし、dTw_χ(V)=Pz、DSigma の dTw_χ(V)(σg)=(dTw_χ(Vᵀ)(g))ᵀ を利用。z(σg)=s z(g)ᵀ なので dTw_χ(sVᵀ)=(P(z(g)ᵀ))ᵀ、二つの corner の和が z。V+sVᵀ は s 転置対称、Od。DSigma では R_{σg}=μ(g)(R_g⁻¹)ᵀ、R_{(σg)⁻¹}=μ(g⁻¹)R_gᵀ、積の scalar は逆行列関係から I に作用して I となり消える。χ(σg)=χ(g) を必要とする。

BlockPrinc.ann：K=Σα_kκ_k,L=Σβ_kλ_k について反対ブロックの一成分で KillsRel なら、RelMove→corner 切断→DTw→DTwAlt→Infres→Shapiro により K=dTw_1(V), V∈Od, Vᵀ=−V、L=dTw_χ(W), W∈Od, sWᵀ=W。Kap.indep から α=0。OddPart は 0<a<n なら i=0,j=a（0始まり）の反対 corner を選ぶ。任意の関係 b′ に対して α_k=L_k(b′)_ji、β_k=K_k(b′)_ji とすると第1節の双線形式から ann の KillsRel が成立、ゆえに全 α_k=0。全 b′ で L_k(b′)_ji=0。ann を α=0、β=e_k に再適用して各 λ_k=dTw_χ(Y_k) を得る。a=n なら Od=0、Y_k=0。空の第二ブロックで j=a を取る誤りを避ける。

#### 3. DetAlg の二次補正と偶部分

C(g)=Σ_k[κ_k(g),A_gY_k]、ψ(g)=φ(g)−χ(g)C(g)。κ(gh)=κ(g)+A_gκ(h)、χ(h)A_hY_k=λ_k(h)+Y_k を C(gh) に代入すると
χ(gh) C(gh)=χ(g)Σ_k[κ_k(g),A_gλ_k(h)]+χ(g)C(g)+χ(gh)A_gC(h)。
φ の乗法式から ψ(gh)=ψ(g)+χ(g)A_gψ(h)。Od·Od⊂Ev なので C,ψ は Ev。転置は積順序を逆にするので [U,V]ᵀ=−[Uᵀ,Vᵀ]、κ(σg)=−κ(g)ᵀ、A_{σg}Y_k=s(A_gY_k)ᵀ より C(σg)=s C(g)ᵀ。よって ψ の極性も s。

H 上 χ=1、λ=A_gY−Y。tr([κ,A_gY]R_g)=tr(κR_gY)−tr(A_gYκR_g)=tr(YκR_g)−tr(A_gYκR_g)=−tr(λκR_g)。この負号により tr(ψR_g)=tr(φR_g)+Σ tr(λκR_g)=0。EvenPart：R(b)=0、M=D_ψ(b)∈Ev とする。任意 h∈H について tr(MR_h)=−tr(R(b)ψ(h)R_h)=0（ψ(gh) の trace 条件）。Ev を張る R_h から全 Ev に対し trace pairing が0。E_{ji} で M_ij を取り出し、同じブロックは0、他ブロックは Ev 条件で0。DTw により H 上余境界、偶射影 (Y+JYJ)/2 で証人を Ev にする。

残差 w は Ev、H 上0。Infres と同じ hg の比較で w(g) は全 Ev と可換。今度は w=0 とはならないが全 R_h と可換なので cocycle は w(gh)=w(g)+χ(g)w(h) に簡約。交換子が H に入り w=0,χ=1 なので w(g₀g)=w(gg₀)。展開すると (c−1)w(g)=(χ(g)−1)w(g₀)。Z=w(g₀)/(c−1) は Ev の証人。偶証人と Z の和 Y に対して (Y+sYᵀ)/2 を取ると DSigma と極性で余境界を保つ。従って φ(g)=dTw_χ(Y₀)(g)+χ(g)C(g)、sY₀ᵀ=Y₀。2≠0 と c−1≠0 が異なる箇所で使われる。

#### 4. DetAsm の分母と DD の証人復元

A=K[[t]]、L=Frac A、i:A→L は単射。clr は有限個の L 元の共通分母 b≠0 を取り、b=u t^N（u 単元）と分解し u⁻¹ 倍することで t^N のみを分母除去に使う。isKap は係数 α_k と証人 Y の全成分を同時に払う。t^Nα_k、t^NY は A へ降り、Od、反対称、cocycle の等式を単射で保存、Kap.indep で t^Nα_k=0、t≠0 より α_k=0。個別分母で関係を変形しない。

W1sMem の空間 W：同一ブロックの DD 成分 (a,ep,ep′,η) は (0,0,0,η)、反対ブロックは (0,0,ep′,0)。従って η と ep′ の全成分が W の元を一意に決め、任意の Ev の Y₀ と Od の Y_k を (0,0,(Y_k)_k,Y₀) で持ち上げられる。z∈TwZ、ρ₁(g)=(I+Σ ε_kκ_k(g))R_g とし、λ_k=ep′_k(z)、φ=η(z) の分数体像を取る。DD の積 ε_i ε′_j=δ_ij η、他の正次数積は0なので ρ₁(g)⁻¹=R_g⁻¹(I−Σ ε_kκ_k(g))。よって Ad_{ρ₁(g)}(z(h)) の ep′ は A_gλ_k(h)、η は A_gφ(h)+Σ[κ_k(g),A_gλ_k(h)]。trace η(z(g)ρ₁(g))=tr(φ(g)R_g)+Σ tr(λ_k(g)κ_k(g)R_g)。この二式が IsTw.ph_mul/ell に一致。s=−i(e(F.c))、F.c²=1 と指標の乗法性で s²=1、TwZ の極性もこの符号になる。DetAsm の hact はこの成分計算を使用。

DetAlg の証人 Y₀,Y_k の全成分に再び clr を適用して同一 t^M で整化。W1sMem で Z=(0,0,t^M Y_k,t^M Y₀) を構成。極性 −e(F.c) Zᵀ=Z は η、ep′ に分け、単射 i で確認する。dTw_{epsD,ρ₁}(Z) の ep′ は t^M dTw_χ(Y_k)、η は t^M(dTw_χ(Y₀)+χC) で、上の成分計算と DetAlg により t^M z に一致。両者とも W に入るので η と ep′ の一致から行列全体が一致。Detects の結論は t^M z が指定極性付き余境界であり、M=0 や z 自身が整係数余境界とは主張しない。DetFr の供給自体は第49–50回の規格化に依存する。

#### 5. 閉集合から有限集合へ

EllClosed：C(t)^N DD の元の η は t^N 倍の η。η は環準同型でないが差の t^N divisibility を保存するので各有限商で局所定数な評価を降ろせる。ρ と κ の adic continuity、DD の epM=Σ C(κ_k)ε_k、有限和積より ρ₁ と tr(zρ₁) も連続（各有限商で局所定数）。ell=η tr(zρ₁)。ell(g)∈∩_N t^N A なら任意 m の係数は N=m+1 で0、従って ell(g)=0。零集合は有限商の閉開な零 fiber の交わりとして閉。Detection：S⊂H、H⊂closure(S)、S で ell=0 なら H で0、DetAsm を適用。位相的稠密性から有限性を直接導いていない。

OmDense：P=charpoly R_g は monic 次数 n。固定次数 n,n の resultant(P,P′) は P′ の実次数を使った resultant と一致（追加因子は P の最高次係数1）。分数体で非零 iff P が分離的。整係数の非零 resultant の最初の非零係数より深い精度 N を取れば、行列の全成分が mod t^N で一致する近傍でも resultant の像が同じ非零。従って分離性の集合は開。各 NP の N3 は H に交わる任意の開集合を分離性の集合とさらに交差させられる条件。有限回の帰納で全 i に対する共通の開条件を満たす点を H 内で取る。分離的な元が一個存在するだけでは N3 を満たさない。

DetFin：Zb は W・極性に制約する前の連続 twisted cocycle 加群。DD は A 上階数2g+2の自由加群。PhiCond を開部分群へ制限し、χ の等標数への像が mod ℓ を経由して局所定数であること、ρ₁ の連続性を確認して matFg を適用する（matFg の内部有限生成証明はこの回では再監査しない）。f_σ(z)=ell_σ(z) は A 線形。FinSub の証明は Zb の有限生成元 v_1,…,v_d を選び h_σ=(f_σ(v_j))_j∈A^d とする。DVR は Noetherian なので有限集合 T の span の集合に極大元がある。任意 σ を T に加えた span が大きくならず h_σ∈span(h_τ:τ∈T)。z=Σ c_j v_j に対し f_σ(z)=Σ c_j h_σ,j、T の評価が0なら全評価0。Zb の基底や独立性は不要。原版 finSub の一般結論 t^N z∈B=∩ ker f_σ を使っても、t^N f_σ(z)=0、A 整域で全評価0となる。ここで B の定義を TwB と混同しない。

Choice：有限個の x_i で共通の S を OmDense により構成、kapEx で各 k_i を選び Detection、DetFin で T_i⊂S。U=∪T_i の列挙 sg:Fin |U|→H は重複なしで同じ全点を使う。Detects は検出集合について上方単調（U 上の消滅⇒T_i 上の消滅）。第51回の onePt で各点の剰余体次数 d_i>0 を得て D=∏d_i>0、d_i|D として全点の剰余体位数を ℓ^D にそろえる。sg の分離特性多項式の整根と検出条件は各拡大で保存。S の分離性は分数体での条件であり剰余体上の単純根を要求しない。これで抽象的な同一有限検出集合の供給を再構成した。

別観点再読：二次 trace の負号、内導分と dTw の符号、二つの corner の添字、c−1 と2の可逆性、空ブロック、有限分母の同時性、η の非乗法性、有限生成と自由性の区別、N3 の全近傍量化を確認。固定版にある w1sAct の宣言本体の所在は単独ファイル名として取得できず、DD の積から該当成分を再計算した。DetFr・matFg・一般の外部定理の全内部証明の再監査、外部 Lean 全再ビルド、第三者独立査読は未実施。次は ArPl の Chebotarev 近似と PFromAutOf の同一算術データへの接続（既存第11回の局所計算を重複させず供給側を確認）。Rallis・局所 Langlands、Kato の残件、Liu v2 と Hypothesis 7.9 の統合は引き続き未完了。PLAN は plans_progress、講義・manifest 不変。


### 横断監査第53回（2026-12-20）：ArPl の算術的補助素点と PFromAutOf の同一データ供給

第11回の構成骨格、第51–52回の係数拡大・検出集合を受け、固定版の [ArPl](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/AutomorphicDetection/ArPl.lean)、[ChebOne](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/ChebOne.lean)、[ChebFam](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/ChebFam.lean)、[PhiGS](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/PhiGS.lean)、[StarSingle](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/StarSingle.lean)、[FrSNormal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/FrSNormal.lean)、[LevUp](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/LevUp.lean)、[PLNormal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/PLNormal.lean)、[HomBound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/HomBound.lean)、[UnipPow](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/UnipPow.lean)、[ConstMap](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/DeterminantPadicFree/ConstMap.lean)、[PFromAutOf](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PatchingModules/ChebotarevFamilies/PFromAutOf.lean) を照合する。以下の結論は各定理の仮定の下での供給であり、外部定理を無条件に証明したとは扱わない。

#### 1. 開正規部分群 H と有限性条件

StarSingle の hEx では H を η=1 の部分群 G₀ 内で全残余指標 χ̄_i が1、かつ ε mod ℓ が1となる元の集合とする。各指標の開核の有限交叉で G₀ 内開、G₀ 自体も開。G₀ による共役では指標は不変。残る共役は c を介する。g∈H に対し残余体上 det(aρ̄(g)−I)=(a−1)^n。ε(g) の剰余が1なので star による指標因子は1となり、極性の等式から (a−1)^n=∏_i(aχ̄_i(cgc⁻¹)⁻¹−1)。a=χ̄_j(cgc⁻¹) を選ぶと右辺の j 因子が0、n>0、体なので a=1。従って H は全 Γ で正規。ここでは残余行列そのものが単位であるとは推論しない。

PhiGS は有限コホモロジーから ΦCond を得る。開部分群 U≤Γ、有限左剰余類集合 X=Γ/U、切断 s:X→Γ を選び u(g,x)=s(x)⁻¹g s(g⁻¹x)∈U と置く。u(gh,x)=u(g,x)u(h,g⁻¹x) は中間の s(g⁻¹x) が消えることで従う。連続指標 λ:U→Fℓ に対し zλ(g)(x)=λ(u(g,x)) は置換加群 Map(X,Fℓ) の1-cocycle。連続性は有限個の剰余類と指標の開核の共役交叉から得る。x₀=U、h∈U に対し g=s(x₀)hs(x₀)⁻¹ は x₀ を固定し、u(g,x₀)=h。従って coboundary の x₀ 成分は0となり、[zλ]=[zμ] なら λ(h)=μ(h)。有限な H¹ への単射から連続指標が有限。GlobalFiniteness（CohP.gf）そのものの供給は別責務。

#### 2. Frattini 近似の正確な量化

W₀=H、W_{N+1}=fr(W_N)、fr(K)=∩_{λ∈HomL(K)}ker λ。共役による前合成は開核を持つ指標を保つので fr(K) は Γ で正規、ΦCond で交叉は有限かつ開。W_N は減少。PLℓ(H) は「各 h∈H に対してある e があり h^{ℓ^e}∈V」となる開正規 V 全体の交叉。この V の族は有限交叉に閉じる（e₁+e₂ を使う）。PLℓ(H)⊂V₀ で V₀ 開正規なら Γ\V₀ のコンパクト性により、この族のある V⊂V₀ が存在し、同じ冪条件が V₀ に移る。よって H の Γ/V₀ での像は有限 ℓ 群。W_N の像が非自明なら位数 ℓ^a (a≥1)、指数 ℓ の正規部分群を経由する非自明な Fℓ 指標が存在。その引戻しの核は開なので W_{N+1} の像は真に小さくなる。有限群内の真の降鎖が停止することから、十分大きい N で W_N⊂V₀。任意の開正規 V₀ への収束ではなく PLℓ(H)⊂V₀ が必要である。

#### 3. Chebotarev の分裂条件と同時選択

L/L⁺ は CM 二次拡大。ChebOne で c(x₀)≠x₀ となる整数 x₀∈O_L を選べる（すべての整数を固定すればその分数体も固定してしまう）。d=c(x₀)−x₀≠0。d を割る素点は有限で、除外すべき L⁺ の有限素点集合の上の素点も有限。これらを除いた絶対次数1の素点 w において O_L/w は素数位数の体で、x₀≡a mod w となる整数 a がある。w 上の付値環 B を固定する L⁺ の Galois 元の L への制限が c なら、x₀−a∈w から c(x₀)−a∈w、差 d∈w となって矛盾。従って分解群は G_L の像に含まれる。単なる「L の素点だから分裂」という推論は不可。ここで絶対次数1 Frobenius の稠密性を入力に、非空開集合 U g 内の σ を選ぶため、共役類だけでなく σg⁻¹∈U が得られる。ChebFam は各 j の選択時に既選の下の素点 v を除外集合に追加する帰納法（q=0 は空族）。同一の w,B,σ を保持する。

ArPl では sg_j∈G₀ の持上げ g_j∈G_L を選ぶ。sg_j の円分指標は ℤℓ× で1である（mod ℓ だけではない）。ρ:G_L→Γ とし U_N=ρ⁻¹(W_N)∩ker(cycMod_N) は開部分群。ChebFam の対象元を g_j⁻¹ とするため、σ_Nj g_j∈U_N。cycMod_N(g_j)=1 より cycMod_N(σ_Nj)=1、算術 Frobenius の円分指標から Nw_Nj≡1 mod ℓ^N。一方 ph は σ_Nj⁻¹ の像なので、p(ph_Nj)sg_j⁻¹=ρ(σ_Nj)⁻¹ρ(g_j)⁻¹=ρ(g_j)(ρ(σ_Nj g_j))⁻¹ρ(g_j)⁻¹∈W_N（正規性）。W_N⊂H と第2節により ph_H と ph_lim を供給する。Frobenius の向きとノルム合同を別々に検算した。

#### 4. レベル拡大・慣性核・一様な指標数

LevUp では Q_N を選んだ v の集合とし S_N=S₀∪Q_N。許容外慣性から生成する閉正規部分群 NS(S_N)⊂NS(S₀) なので商から商への連続全射 p_N が生じる。PLNormal.kerLe では新素点慣性は p_N で消える。tame の pro-ℓ 生成元 τ_j と ineKer の像を用い、C=closure(normalClosure({ta_j})∨PLℓ(p_N⁻¹H)) を作る。ineKer→PL は prokerPL に依存し、生成元と ineKer の閉生成から選ばれた B_j の全慣性像が C に入る。別の B の慣性は付値の共役で移せ、C は閉正規。S_N 外の慣性は新商でも既に1。従って NS(S₀) の像、すなわち ker p_N⊂C。tame の関係は CohP.tame が与える Frobenius と τ の関係から PL での (ta^{Nw})⁻¹ ph⁻¹ ta ph∈PL へ移す。τ の存在や tame の原典をこの式だけで証明したとはしない。

HomBound の N=p⁻¹H は有限指数の正規部分群。Γ_N/N の代表 r を取り、λ∈HomL(N) の値 λ(r ta_j r⁻¹) を全 j,r で記録する。同じ記録を持つ指標の差は N による共役不変性から全 Γ_N 共役で0。差の開核の normal core は N の全 ℓ 乗を含むから PLℓ(N) を含み、閉核は C を含む。差は ker p を殺し H に連続に降下する（コンパクトから Hausdorff への商写像）。記録ごとの代表を選べば、指標を (記録, 降下した差) へ単射に送れる。従って |HomL(N)|≤ℓ^{q[Γ_N:N]}|HomL(H)|=ℓ^{q[Γ:H]}|HomL(H)|。q と指数が N に依存しない。ArPl は同一 VN,v,w,B,σ,τ から TWGrp T と Pl を構成し、T.sg=sg、T.q=q を保つ。局所有限性は phiDec/CohP.lf への依存を残す。

#### 5. 係数拡大後の PL 上自明性

PFromAutOf.chain_of は同一 V₀,r,B,J と全 x_i,f_i に Norm を適用して y_i,j_i、Choice で共通 q,sg と z_i,j'_i,k_i,al_i を選ぶ。次に ArPl を q,sg に適用して T,Pl を得てから HasAut(B,J)(T,Pl) で A を選ぶ。ここを逆にして別の補助素点から A を借りることはできない。

j=j'_i∘j_i とする。ConstMap：旧有限体 K の位数 Q=p^d とすれば j(Ca)^Q=j(Ca)。f=j(Ca)、b=f−C(f(0)) に対して b^Q=b、b(0)=0。b(b^{Q−1}−1)=0 で第2因子は単元、b=0。従って ι=constCoeff∘j∘C:K→K' により j(Ca)=C(ι(a))。さらに局所性で a−C(a(0)) の像は非単元、定数項0なので constCoeff∘j=ι∘constCoeff。GDet.ofRep は係数写像に関して自然、従って z_i の剰余 determinant law は旧残余 law の係数拡大と一致。H 上残余指標が全部1なので特性多項式は (X−1)^n。

UnipPow：M∈Mat_n(K'[[t]]) が剰余でこの特性多項式を持つとする。D=M−I、Cayley–Hamilton により D^n∈Mat_n((t))。従って D^{nm}∈Mat_n((t^m))（行列積の各項が m 個の (t) 因子を含む）。標数 ℓ のため (I+D)^{ℓ^{nm}}−I=D^{ℓ^{nm}}、ℓ^{nm}≥nm から M^{ℓ^{nm}}≡I mod t^m。n=0 は行列成分なし。各 m に対し mod t^m 表現の核を G₀ から Γ に入れ、その normal core を取る。これは開正規（開核の有限指数性）であり、H の正規性から H の全元の ℓ^{nm} 乗が core に入る。PLℓ(H) の定義により PL の元はこの core に入るので全 m で M(g)≡I。∩_m(t^m)=0 より M(g)=I。剰余の特性多項式が (X−1)^n であることを、剰余行列が直接 I であることと混同していない。

#### 6. Pt の入力追跡と元の核への帰還

chain_of の Pt は同じ T 上で z_i,k_i,al_i, eig_i を持つ。B1 は h1(P,T,Pl,z_i,k_i,al_i,hS,hL,hμ,hker_i,N4_i,eig_i,detect_i)、B2 は h2(P,T,Pl,z_i,k_i,al_i,hS,hμ,hker_i,eig_i) から得る。N4 は Choice 後の係数拡大により保存される。Pt の数値パラメータは n[L⁺:ℚ]+nT.q。B1 と B2 の仮定は別であり、一方が他方を自動的に供給するとはしない。O-代数構造を ι_i 経由で定め f'_i=j'_i∘j_i∘f_i とする。ConstMap から O-線形性、determinant law と ψ の整合を旧 IsPt と二段の拡大から得る。単射性により f'_i(b)=0⇔f_i(b)=0、従って ker f'_i=ker f_i。Raw に A、同一 T、残余指標の H 上自明性、ipEq の局所条件、係数・指標の生成部分環による近似、全 Pt と共通剰余体条件を渡す。ChainConcl は核の等式で元の点へ帰る。TypeI は拡大後も保持され、typeIDisc を q⊂ker f'_i に適用する。pFromAut_of は ipEq を介した augmentationIdealKernel の一致と集合和の結合則、singleton NiceI と NiceE chain の場合分け、stableIff/thickNonSS を用いる。Norm/Choice/ArPl/B1/B2/Raw/P の外部供給を無条件化しない。

数学的再計算・別観点再読：指標の共役極性、切断 cocycle の積順、Frattini の PL 条件、絶対次数1と分裂、σ と逆元、ker p の包含方向、指標数の指数、定数項の局所性、ℓ^{nm} の冪評価、同じ T/Pl/A と合成写像の核を照合した。ChebotarevDegreeOne の公表定理からの独立再導出、CohP の gf/lf/tame、prokerPL・ipEq・Raw/B1/B2 の全内部再監査、外部 Lean の全再ビルドと第三者査読は未実施。第53回で ArPl/PFromAutOf の核心的供給経路を再構成したが、全責務を閉じたとはしない。次は Rallis 型公式・局所 Langlands 対応の原典との照合、Kato の残存責務、Liu v2/Hypothesis 7.9 の統合監査。


### 第54回横断監査（2026-12-20）：Rallis型定数項と局所 Langlands の原典適用範囲

固定版40e56babの第8・9回に対する原典照合。文献の定理を引用したことと、原版の全仮定・定数を供給したことを区別する。比較台帳は [S2-rallis.md](https://github.com/jimjamzola/RH-Alpoge-Reconstruction/blob/5a695b7518e8c81ba9a92c0bb457d55a9b291149/literature/S2-rallis.md)。

#### 1. 定数項で消える軌道の条件

[Rallis, On the Howe duality conjecture, Compositio Math. 51 (1984), 333–399, Thm. I.1.1, p.345](https://www.numdam.org/article/CM_1984__51_3_333_0.pdf#page=14) は直交群・斜交群の設定と尖点入力を持つ。[Wu, Irreducibility of Theta Lifting for Unitary Groups, arXiv:1409.0770v1, Prop.3.1, pp.9–11](https://arxiv.org/pdf/1409.0770v1#page=9) のユニタリ群版では Levi の因子が χ₁(det t)|det t|^(dim Y/2)、零切片の小さい theta lift を得る。証明の (3.22) では正の階数の等方軌道で真の放物型の unipotent radical R の商上の尖点形式の積分を零とする。定数入力 f=1 ではこの積分は商の体積であり零ではない。従って Wu の結論だけを GenBig/GenSmall の定数入力へ移すことはできない。非等方ベクトルの中心指標積分による消滅と、等方ベクトルの軌道を尖点性で消す操作は別である。

[Gan–Qiu–Takeda, The regularized Siegel–Weil formula (the second term identity) and the Rallis inner product formula, arXiv:1207.4709v3, Prop.7.2, pp.33–34](https://arxiv.org/pdf/1207.4709v3#page=33) では非等方 V₀ と split W_n の標準モデルで定数入力を扱う。中心 z に対し非零 v₀ のノルムが非零なら ψ(z(v₀,v₀)/2) は非自明な商指標なので積分 I は平行移動により I=ψ(z₀(v₀,v₀)/2)I、従って I=0。零ベクトルの項だけが残る。源積分は Tamagawa 測度を τ(H₀) で割り、unipotent 商は体積1で規格化されている。Prop.7.2 の χ(t)|t|^(m₀/2) は [ThetaUniq.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/ThetaLifts/SmallCones/ThetaUniq.lean#L237-L268) の GenAniso の χ_X(t)|t|^(n/2) と m₀=n で整合する。しかし GenAniso の min r s=0、任意 adapted plane・評価写像 e・測度 M.μ までの移送は別責務。定数 C≠0 を原典の規格化から一律 C=1 としてはならない。

#### 2. 通常収束と正則化の境界

[Yamana, The Siegel–Weil formula for unitary groups, Pacific J. Math. 264 (2013), pp.236–237, Thm.2](https://msp.org/pjm/2013/264-1/pjm-v264-n1-p11-p.pdf#page=3) の split target 次元2N、源次元 m、源の有理 Witt index w では通常の絶対収束範囲は w=0 または m−w>N。GenBig に m=n, 2N=d, 2n=d+2z を入れると N=n−z。源の署名(r+1,s+1)より w≤min(r,s)+1、z≥min(r,s)+2 なので n−w≥n−min(r,s)−1≥N+1。従って split の場合には収束範囲に入る。ただし任意非 split target への拡張はこの比較からは出ない。GenSmall は d+2=2n+2z, z≥2 より N=n+z−1≥n+1。w>0 では n−w>N が不成立であり一般の Schwartz 入力の通常収束は保証されない。原版の特別空間 M.So、SoEv、SoZeroA、CTFub と積分評価が実質的な追加責務。Yamana の正則化を通常積分と等置しない。

GQT Thm.1.3 (pp.6–7) は第二項範囲、尖点表現と小さい theta lift の消滅、局所 zeta 積分・L 値を使用する。Thm.7.1 (p.33) の因子 c_{m,n}τ(H₀)/[E:F] もその定理固有の測度・範囲である。第二項恒等式と Rallis 内積公式を GenSmall の等方錐積分の絶対収束、任意 e の比較、SoEv の消滅の供給と同一視しない。原典本文とページ画像を照合済み。PCVB-V13/Fth-2 は split の収束・零軌道・Levi 指標の比較まで進展し、任意 adapted model の測度比較、等方軌道の展開と特殊空間の大域収束・評価の原典橋渡しは残る。

#### 3. 局所 Langlands：相互写像と depth-zero の符号

[Henniart, Une caractérisation de la correspondance de Langlands locale pour GL(n), BSMF 130 (2002), pp.588–590, §§1.1–1.5](https://www.numdam.org/article/BSMF_2002__130_4_587_0.pdf#page=2) は幾何 Frobenius を一様化元に対応させる。原版 [LocalLanglandsGL.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/PublishedTheorems/AutomorphicForms%E2%82%82/LocalLanglandsGL.lean) の deg を算術 Frobenius で1とすれば ord(a(σ))=−deg σ、|a(σ)|=q^(deg σ)。非分岐指標が一様化元で α なら算術 Frobenius で α⁻¹ となる。従って Satake の逆数と絶対値捻りの指数を別々に照合した。Henniart §1.4 の一意性は階数1,…,n−1 の全 supercuspidal 試験の gamma 因子を用いる。原版 Laws.eps の隣接階数の試験からこの仮定を導くには積公式等の橋渡しが要る（他の Laws と合わせた導出も未確認）。§1.3・1.5 の公表された対応の存在と全 Laws・FieldCompatible の形式化された一意性は区別する。

[Adrian–Roe, On the rectifier of Bushnell and Henniart, arXiv:1307.0469v1, Prop.3.4, Prop.9.4, Thm.9.5](https://arxiv.org/pdf/1307.0469v1) は depth-zero の非分岐拡大 E/F で rectifier が非分岐で一様化元上 (−1)^(n−1) となることを記載する。従って慣性指標は変化しないが Frobenius の巡回積は補正される。巡回基底で F e_j=e_{j+1} (j<n−1), F e_{n−1}=b e₀ と置けば特性多項式は X^n−b、det F=(−1)^(n−1)b。中心指標 ω と同じ determinant を課すなら b=(−1)^(n−1)ω(a(F))。[CentralUnit.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/CentralUnit.lean) の parEx の巡回積と整合する。n=1 の符号は正。Bushnell–Henniart の直接原典 [The essentially tame local Langlands correspondence, III](https://doi.org/10.1112/plms/pdp053) の本文取得はできず、上記の再引用・独立行列計算まで。nameCentral/resBase、有限体指標と cuspidal type の同定、一般 depth preservation、FieldCompatible、全 epsilon 規約の照合は未閉鎖。GC-1.0/1.9 を全面完了とはしない。

別観点再読：源と標的の次元、w の有理 Witt index と署名の区別、零・等方・非等方軌道、普通積分と正則化、Tamagawa と確率測度、Frobenius の向き・巡回行列の符号、引用定理と原版の量化を再確認。Rallis/Wu/GQT/Yamana/Henniart/Adrian–Roe の本文画像を確認した。Kato の残存責務と Liu v2/Hypothesis 7.9 の統合は次の作業とする。PLAN のみ追記し、講義・manifest・規約を変更しない。第三者独立査読・外部 Lean 全再ビルドは承認済み完了条件外だが、数学的残件は維持する。


### 第55回横断監査（2026-12-20）：Kato 経路の Amice 変換と一様合同の供給

第12回 §4 の未監査だった AmiceDist.amice 本体を固定版から取得し、整数性・係数の共通極限・打切り精度を再計算した。対象は [NormSubOnePowThreeLe.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/NormSubOnePowThreeLe.lean) の全定理と [ExistsIntegralPowerSeriesOfBoundedDistribution.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/IntegralPowerSeriesBounds/ExistsIntegralPowerSeriesOfBoundedDistribution.lean)。

#### 1. 分布の整係数化と有限 Fourier 和

係数素数 ℓ、有限係数体 E の整数環 O、Qbar_ℓ 値関数全体上の線形汎関数 ν_R:Fun(Z/ℓ^R,Qbar_ℓ)→Qbar_ℓ を考える。μ_R(x)=ν_R(1_x)∈O (R≥1)。R=0 の唯一の質量は Σ_{x mod ℓ}μ_1(x) とする。還元 π:Z/ℓ^{R+1}→Z/ℓ^R について 1_x∘π=Σ_{π(y)=x}1_y。ν のレベル整合性と線形性から μ_R(x)=Σ_{π(y)=x}μ_{R+1}(y)。R=0 でも定義で成立する。有限レベルで全関数 f=Σ_x f(x)1_x なので ν_R(f)=Σ_x μ_R(x)f(x)。特に ζ^{ℓ^r}=1, R≥r なら ζ^{y.val}=ζ^{π_{R,r}(y).val}（指数差は ℓ^r の倍数）。fiberwise の和を繰り返すと S_R(ζ)=Σ_y μ_R(y)ζ^{y.val}=S_r(ζ)（sum_level）。これは分布の total mass が1という仮定を必要としない。

#### 2. 根の単位性・打切り精度

w=ζ−1。|ζ|^{ℓ^r}=1 より |ζ|=1、超距離三角不等式で |w|≤1。整数 k≥0 と N≥0 に対して B_{k,N}(w)=Σ_{n<N}binom(k,n)w^n。二項定理の有限和と binom(k,n)=0 (n>k) から B_{k,N}−(1+w)^k=−Σ_{N≤n≤k}binom(k,n)w^n。各二項係数の ℓ 進ノルム≤1 なので絶対値≤|w|^N（空和も可）。N=0 なら上界1、w=0 も N>0 なら誤差0。norm_trunc_binomial の N+(k+1) までの和の拡大は同じゼロ項を付ける操作である。

M=ℓ^r, r≥1。ζ^M=1 より w^M=−Σ_{1≤j<M}binom(M,j)w^j。F_ℓ[X] 上 (1+X)^M=1+X^M なので中間二項係数が ℓ で割れる。従って w^M=−ℓw Σ_{1≤j<M}(binom(M,j)/ℓ)w^{j−1}。係数は整数、|w|≤1 より |w|^M≤ℓ^(-1)。r=0 なら ζ=1 で同様の上界は自明。N=ℓ^{3r}=M·ℓ^{2r} に対し |w|^N≤ℓ^{−ℓ^{2r}}≤ℓ^{-2r}（ℓ≥2）。原版の Cg(2r) を得るための十分条件であり、最小打切り次数を主張しない。r≥1, N≥1 の範囲で w=0 でも成立。

#### 3. 全レベルに共通する一つの冪級数

a_{n,R}=Σ_{x mod ℓ^R}μ_R(x)binom(x.val,n)∈O。O は固定有限係数体のコンパクトな整数環。自然数上の同一自由 ultrafilter U（Lean hyperfilter、atTop より細かい）を固定し、各 n で a_{n,R}→b_n∈O along U を選ぶ。異なる n ごとに別の ultrafilter を使わないため、任意の有限個の係数の和・積の極限が同じ U に沿って取れる。L=Σ_{n≥0} b_n T^n∈O[[T]]。原版 tval L N ζ は T=ζ−1 における n<N の有限評価。R≥r について

    Σ_{n<N} a_{n,R} w^n − S_r(ζ)
      = Σ_x μ_R(x) (B_{x.val,N}(w) − ζ^{x.val}).

有限和交換、sum_level、|μ_R(x)|≤1、§2 によって右辺のノルム≤ℓ^{-2r}。R≥r は U で eventual。有限和とノルムの連続性により閉球の不等式を極限へ移し、|tval L N ζ−S_r(ζ)|≤ℓ^{-2r}。ζ と r ごとに L を選び直していない。Qbar_ℓ 全体の完備性は使用せず、有限係数環のコンパクト性のみを使用。ExistsIntegralPowerSeriesOfBoundedDistribution は §1 の分解を最後に用いて S_r(ζ)=ν_r(x↦ζ^{x.val}) に戻す。

#### 4. 標準 Amice 変換との比較と Pin7 への精度

[Rodrigues Jacinto–Williams, An introduction to p-adic L-functions, §2.2, Def.2.10, Thm.2.11, pp.14–15](https://www.ltcc.ac.uk/media/london-taught-course-centre/documents/Number-Theory---Full-Lecture-Notes-2017-18.pdf#page=14) は b_n=∫binom(x,n)dμ を係数とする Amice 変換と Iwasawa algebra との同型を記述する。原版は同型全体ではなく、上記有限レベル近似と一様打切り評価を直接構成している。実際に a_{n,R} が通常の極限を持つことも確認可能：n≥1 で整数多項式 P_n(X)=n!binom(X,n) とすると x'≡x mod ℓ^R から |P_n(x')−P_n(x)|≤ℓ^{-R}。従って |a_{n,R+1}−a_{n,R}|≤ℓ^{v_ℓ(n!)−R}（fiberwise、μ∈O）。超距離三角不等式で S≥R に同じ上界が成り立つため Cauchy。n=0 は total mass が一定。E の完備性により通常極限が存在し、同じ U の極限 b_n に一致。従って標準的な積分係数と整合する。ただし全測度の逆変換は今回の証明に不要。

第12回の Gauss sum・単元制限への接続では各打切り評価の誤差≤ℓ^{-2r}、和の係数ノルム≤1 なので有限和後も同じ上界。有限 Fourier 直交性で ℓ^r N_r を得る段階ではまだ ℓ^r で割らないため精度2r を維持。後の非零判定で初めて ℓ^r で割り、精度 r に落とす。r→∞ の N_r→A≠0 のためには前段の同一 hCh/hAdm/hExpl からの非零モーメントが別途必要で、Amice 変換だけから A≠0 は出ない。

別観点再読：R=0、n=0、w=0、指数 ℓ^{3r} と 3r、分布の有限和、同一 ultrafilter と固定係数環、超距離三角不等式、精度2r→r を確認。教科書原典のページ画像確認済み。Kato 原典 Astérisque 295 の PDF は再取得を試みたが本文画像の取得不可（第1回の本文テキスト照合は維持）。この回で AmiceDist.amice とラッパーの内部証明責務を再構成した。hRhs/Meas3 の残る解析的入力、Kato の表現・周期環・局所条件の同定、hK4/hK5 の上流と canonical 同一データ構成は未閉鎖。PLAN のみ追記、講義・manifest・規約変更なし。

### 第56回横断監査 — Liu v2 の解析的終結と Hypothesis 7.9 の区別（2026-12-20）

対象：[Liu v2（arXiv:2611.38136v2）](https://arxiv.org/abs/2611.38136v2)、[閲覧用PDF](https://arxiv.cnoctave.top/pdf/2611.38136)（表紙の版表示は v2, 1 Dec 2026、698頁）、Propositions 5.1–5.3、§45末尾、§46–47。今回のPDFページ画像照合は該当箇所に限定する。以下の計算は証明を再構成したものであり、698頁全体の独立検算ではない。

**1. Liu の二つの算術評価の接合。** 同じ基礎データ、翻訳後の生成元と階数 D、独立な n 本（(1−4/b²)D≤n≤D）、B=log b を固定する。L=f a B⁴、I₀=10 f a B³ log(1+2b²) と置く。Prop. 5.1 の共通スカラー倍は有理包を変えない。各埋め込みで Gram 行列式に Hadamard を適用して Cov≤n(A−mR+L)、指数評価 Ind≤D I₀ を得る。Prop. 5.2 の比較が同じ n 本に適用できるとき D(A−3L)≤Cov+2Ind。両式から n mR≤(n−D)(A+L)+D(4L+2I₀)。A+L≥0 の構成範囲では第一項を捨てられる。b≥3 なら n≥D/2、1+2b²≤b³ より I₀≤30L。ゆえに mR≤8L+4I₀≤128L≤f a B⁵（B≥128）。A+L の符号条件と B の下限はこの吸収に不可欠であり、任意の実数パラメータへの主張ではない。

§45末尾の非零性：対角モーメント下界 (1−b⁻⁸−5b⁻⁴)d_X>0 から射影像の非零な生成元を選ぶ。比例定数が零なら自明な捻りでの等式と Lemma 17.2 の単射性に反するため、除算の前に非零性が成立する。係数素点と共役素点に同一の補助素数 ξκ を用い、補完ベクトルはその選択前に固定する。s=D−n≤4D/b²、補完の短さ 2x₁²b²、jγ≤b、jZ≤D(b+L−A) を Prop. 23.1 の不等式に代入すると、補完費用は s(2x₁²b²+b)≤D(8x₁²+4/b)≤Db（x₁ の冪に対する b の十分な大きさ）。したがって 0≤c+2δ+D(2b+L−A)≤c+2δ+D(3L−A)（L≥b）。ここで δ は Liu の指数費用の記号であり、Paper 2 の余裕 δ と同一ではない。Prop. 44.2–44.3、17.3節・22.2節・23.1節・38節・41.1.6節・42.1節の全上流証明は別途未閉鎖。

**2. §46 の Mellin 変換と符号。** φ=φ(q₀)、λ(n)=1_{n≡1 (mod q₀)}Λ(n)(1−(n/d))≥0、Fχ(s) を主指標なら (s−1)L(s,χ)、その他なら L(s,χ) とする。D(s)=Σχ(F'_{χχ_d}/F_{χχ_d}−F'_χ/Fχ)。直交性と Euler 積から Σλ(n)n⁻ˢ=(D(s)+1/(s−1))/φ。Re s>1 では λ≤2Λ によって絶対収束し、∫ₙ^∞(1/n−1/x)x⁻ˢ dx=n⁻ˢ/[s(s−1)]。R(x)=Σ_{n≤x}λ(n)(1/n−1/x)−log x/φ−c、c=(D(1)−1)/φ と定めて積分すると、M_R(s)=[D(s)−1−s(D(1)−1)]/[φ s(s−1)]。分子は s=1 で零。ρ≠1 の留数は (Σordρ Fχ−Σordρ Fχχ_d)/[φ ρ(1−ρ)]。実数 β<ρ<1 で捻りが零点を持たず元の族が零点を持つなら正。

R(x)≤x^{β−1} が十分大きい x で成立すると仮定し、h(x)=x^{β−1}−R(x)≥0 の尾部 Mellin 変換を取る。収束横座標 a≤1。式(117) は H(s)=1/(s−β)−M_R(s)−整関数。非負 h の Landau 論法：a を越えて解析的なら b=a+δ での Taylor 展開を b−3δ/2=a−δ/2 まで取る。微分の (log x)^k は余分な冪で支配でき、負方向の展開項は全て非負なので Tonelli により a−δ/2 での積分収束を得て矛盾。a>β の場合、a=1 は除去可能、β<a<1 の零点由来の H の負留数は σ↓a で H(σ)→−∞ となり非負性に矛盾。従って a≤β。|R|≤h+x^{β−1} から Re s>β の絶対 Mellin 収束が従い、捻り零点のない対象矩形内で元の零点は排除される。捻り全体が半平面で零点を持たないと仮定したのではない。

**3. Proposition 46.2 の固定補助素数。** T=√(q₀X)、導手 Q≤q₀X、パリティ j∈{0,1}。θ_a(y)=y^{1/2}Σa(n)(ny)^j exp(−π(ny)²)、a=χ または μχ、J_d=∫_{1/T}^∞(|θχ|+|θμχ|)dy/y。変数 t=π(ny)² により Mellin 因子は Γ_j(s)=π^{−(s+j)/2}Γ((s+j)/2)/2。theta の変換式で Q^{−1/2} にて積分を分割。逆 Euler 積側の切断 Mellin を M(s) とすると K=Γ_j(s)L(s,χ)M(s)−Γ_j(s)²。Re s=1/2 で O(1+J_d²)、Re s=2 の切断誤差は θ_{μχ}(y)≪y^{−1/2} により ∫₀^{1/T}y^{3/2}y^{−1/2}dy/y=1/T。κ=(β−1/2)/8、三線補間の重み λ=(Re s−1/2)/(3/2)≥2(β−1/2)/3。J_d≤T^κ なら指数 2κ(1−λ)−λ≤−5(β−1/2)/12<0。固定矩形上の Γ_j の非零下界に反するので、その矩形内の零点は J_d>T^κ を強制する。

平均評価では d≡7 mod 8 により (2/d)=1、平方剰余相互法則で奇数部分の指標相関に移る。nm の奇数部分が平方となる組は n=2^a k h₁²、m=2^b k h₂²（k 奇数平方自由）と書ける。n≤A,m≤B の個数は √(AB)Σ_{a,b≥0}2^{−(a+b)/2}Σ_{k≤min(A,B)}1/k≪√(AB)log(2min(A,B))。非平方部分は Pólya–Vinogradov により O_η((nm)^{1/2+η})、指数減衰を使う二進分割で θ の二乗和≪X log(2/y)+y^{−2−2η}（1/T≤y≤1）。Cauchy–Schwarz と積分により ΣJ_d≪_{η,q₀}T^{2+η}（y≥1 の尾部も収束）。η=κ/2 として Markov を適用すると悪い素数は O(X^{1−κ/4})、有限個の指標を合併しても同じ。部分和法で悪い素数の逆数和は収束し、指定算術級数中の素数逆数和は発散するので、矩形を固定した後に良い d を一つ選べる。この d は以後の ε・x に依存して取り直さない。theta 変換、三線定理の増大条件、指標和評価、算術級数の素数定理は入力として区別した。

**4. §47 の固定導手での漸近評価。** Prop. 47.1 の関係 R_total/(av)=R_{d,q₀}(x)−R_{d,q₀}(x₁)+(u/v)R_{d,1}(x₁) に f=φ(q₀)u、u/v≤B を入れ、上の mR の上界から R_{d,q₀}(x)≤φ(q₀)B⁶/m+|R_{d,q₀}(x₁)|+B|R_{d,1}(x₁)|。q∈{q₀,1}、固定 q,d の素数定理により S_q(t)=Σ_{n≤t}λ_q(n)=t/φ(q)+E_q(t)、E_q(t)≪_{A,q,d}t/(log t)^{A+1}。d の冪の寄与は O(log t)、q₀ を割る素数は Lemma 4.1 による捻り値 1 で消える。部分積分と s→1 での定数比較から R_{d,q}(y)=−∫_y^∞E_q(t)t⁻²dt≪(log y)^{−A}。log x₁≥x^{ε/12}、A>24/ε で各誤差は O(x⁻²)。m≥√x、B≤2x^ε より R_{d,q₀}(x)≪_{q₀,d,ε}x^{−1/2+6ε}。実数への拡張は隣接整数間の積分 O(x⁻¹) で処理。β−1/2>6ε>0 を選べば十分大きい x で R≤x^{β−1}。§46 に戻して対象矩形の零点を排除する。原始指標への帰着、Re s>0 の有限 Euler 因子、関数等式による反射は別々に扱う。固定 q₀,d を使った誤差評価を変動導手一様評価に読み替えない。

**5. Paper 2 Hypothesis 7.9 との統合境界。** [RHP55 一シフト予算](../volumes/dream_thater/代数系/RHP/RHP55/index.md#thm-rhp55-node-budget)・[RHP56](../volumes/dream_thater/代数系/RHP/RHP56/index.md) および第51回までの固定版比較を再読。Paper 2 の固定版 PDF の再取得は今回失敗したため、この段落は既監査本文との比較であり、新たな原典ページ照合とはしない。Hyp.7.9 は ε を選んだ後、窓より前に J_win,K_mesh,κ,x_*,δ,C₀ と関数群を固定する。任意に大きい Y に対して [Y,Y^{3/2}] を含む窓、一組の q,d、両端を含む全メッシュ点で一シフトずつ実際の theta 族を要求する。Liu の「先に q₀,d を固定し、十分大きい全整数 x」とは量化が異なる。Liu の n/D≥1−4/b² は Paper 2 の観測階数 h/D≥1−Δ（Δ=q_dim η/(1+η)）と形が似るが、同じ格子・射影・因子分解の同定も Δ≤4/b² の供給もしていない。従って一方の階数評価を他方へ無条件に移せない。

七項会計は符号を保って S−𝓜=E₁+(s−μ(C))+E₄。局所利得と無限素点寄与の減算を含む上界 R+D_fil+A_∞+P_f+Q₀−V_∞−Σ_p(l_p+t_p)≤x^{5ε} に加えて δ≤χ、q_dim≤C₀、Δ≤1−δ、D_fil≤(1−δ)H、R≤(1−δ)x^{5ε}、J≤C₀x^{5ε}、max(A_∞,Q₀)≤C₀x^ε が同時に必要。Liu の Cov+2Ind の下界はこれらの符号付き局所利得・補正係数・終端包含 (7.48)・像の利得 (7.35) を直接は与えない。DetAlg/DetAsm の抽象検出と ArPl/PFromAutOf の供給を含む原Lean経路についても、実際の算術データとの対応を個別に確立しなければならない。

**再読・判定。** 留数の符号、非負積分の収束横座標、Γ 因子の 1/2、三線補間の指数、平方組の計数、PNT の固定導手、指数吸収、二経路の量化順を再計算。Liu v2 の算術評価から解析的帰結への接合を部分監査したが、二つの算術評価の全上流証明・Hypothesis 7.9 の実際の theta 族構成・原典再取得は残存。第52–56回は全て PLAN 内の横断監査であり、実装済み56講の状態は変更しない。PLAN の done 移動は禁止（未解消責務あり）。次回は Liu の Prop. 44.2–44.3 から Prop. 5.2 の実際の比較データを一段ずつ追い、Paper 2 の (7.35)/(7.48) と独立に監査する。

### 第57回横断監査 — Liu v2 の混合 Gram 行列・行列式比・終端補完（2026-12-20）

第56回の追跡として [Liu v2](https://arxiv.org/abs/2611.38136v2) の [同版PDF](https://arxiv.cnoctave.top/pdf/2611.38136) pp.32–33, 294–297, 608–623 の該当画像を再確認。以下は §23 の条件付き結論を再証明し、§44 の供給の接合部分を検算した記録。§38・42・43 等の上流入力を独立に全て証明したという意味ではない。

**1. 算術高さの積公式（§23）。** 係数素点 κ=(ℓ,ι) で |ℓ|κ=ℓ⁻¹、κ̄=(ℓ,ι∘conj)。高さ上界 j は単一の乗数 H≠0、α∈ℝ、eℓ≥0 による |σH|≤exp α、|Hfκ|κ≤ℓ^{eℓ}、任意有限 U について α+Σ_{ℓ∈U}eℓ log ℓ≤j を意味する。この j は非負とは限らない。積では H を掛け、α,eℓ を加えるので高さ上界は加算される。定数族 z≠0 が高さ≤j、全 σ∈Aut(ℂ) で |σz|≤exp u とする。h=Hz の全複素共役像が有界なので h は代数的：超越的ならその元を任意に大きい絶対値の超越元へ写す同型を超越基底から延長できる。K=ℚ(h)、d_h=[K:ℚ]、N=N_{K/ℚ}h として log|N|≤d_h(α+u)。局所次数で重み付けして log|N|ℓ=Σ_{λ|ℓ}[K_λ:ℚℓ]log|h|λ≤d_h eℓ log ℓ。全ての数体埋め込みは係数素点の同型へ延長できる（両代数閉体の標数・超越次数が一致）。積公式の有限支え U に対して 0≤d_h(u+α+Σ_U eℓ log ℓ)≤d_h(u+j)。従って u+j≥0。高さの負の主項を、通常の非負な Weil 高さへの置換で失わない。

**2. Proposition 23.1：共役側と同じ捻りを使う理由。** w=(y,z) を V の基底、n=#y,s=#z,D=n+s、Θξ を単射な比較写像とする。正規直交基底 e で w=eP なら Gξ=det Gram(Θξw)=det(P*Gram(Θξe)P)=Zξ det Gram(w)、Zξ=det(Θξ*Θξ)>0。よって G₁/Gξ=Z₁/Zξ。

終端の旧レベルでの類和は安定化群の重みを持たない。実際、定値群の有限安定化群を旧奇素数 p の 1+pM_N(ℤ_p) に共役できれば、非自明な g=I+p^aB（a≥1、B に単元成分あり）に対し p∤m なら min v_p(g^m−I)=a、m=p なら min v_p(g^p−I)=a+1。後者は一次項 p^{a+1}B に対して中間項の付値≥2a+1、末項≥ap>a+1（p≥3）から従う。一般 m では a+v_p(m) となり有限位数に矛盾。principal level の類和と parabolic level の類和の比は指数 [K_par:K_pr] であり、同じレベル指標が二因子で打ち消し合うことが必要。指数を無条件に 1 としない。

輸送行列を a とし T=ρ(a⁻¹)、T#=ρ(aᵗ)。外積テンソルの転置公式 ρ(aᵗ)ᵗJ=Jρ(a) を仮定すれば (T#)ᵗJT=Jρ(a)ρ(a⁻¹)=J。κ̄ の整なベクトルと κ の整なベクトルの混合対を κ で読んだとき、輸送後の座標が整、J が整なら対の値も整。これは同じ形式の共役を使う計算であり、係数同型と複素共役が可換だとは仮定しない。

Uκ,Uκ̄ をそれぞれ y の分母除去行列（同じ ξ=ξκ に有効）、|det Uκ|κ≥ℓ^{−aℓ}、|det Uκ̄|κ̄≥ℓ^{−aℓ}、Σ_U aℓ log ℓ≤δ とする。C₊=diag(Uκ,γI_s)、C₋=diag(Uκ̄,γI_s)、M=Gram(Θξw)。C₋*MC₊ の成分は κ で整なので det の絶対値≤1。det(C₋*MC₊)=overline(det Uκ̄)(γ̄γ)^s Gξ det Uκ。|bar z|κ=|z|κ̄ から |(γ̄γ)^sGξ|κ≤ℓ^{2aℓ}。係数 DVR の Smith 標準形 diag(π^{d_i}) から colength=Σd_i、−log_ℓ|det U|κ=Σd_i/v_O(ℓ)。有限拡大で分子と分母が同じ相対分岐指数倍になる。従って 2δ は二つの行列の指数費用であり、二つの捻りを別々に選ぶ余地ではない。G₁=[(γ̄γ)^sGξ](γ̄γ)^{−s}(Z₁/Zξ) より高さ≤2δ+s jγ+jZ。

無限素点では B を Θ₁w の座標行列、Q を有理正定値計量とし、σ̄=conj∘σ∘conj。σG₁=det((σ̄B)*Q(σB))。各 τ=σ,σ̄ において y の Gram 行列式≤exp c、z_i の二乗ノルム≤exp b_short なら、y の張る空間への直交射影を引いた z の Gram 行列式に Hadamard を適用し Hτ(w)≤exp(c+s b_short)。外積の Cauchy–Schwarz から |σG₁|²≤Hσ(w)Hσ̄(w)≤exp(2c+2s b_short)。積公式を非零 G₁ に適用して 0≤c+2δ+s(b_short+jγ)+jZ。D=0 の空行列式の場合も 1 として式は整合。単射、整数計量、レベル一致、同時分母除去は入力であり、この線形代数部分で供給されるわけではない。

**3. Proposition 44.1–44.2：鎖の determinant 比と負の主項。** 追加素点の有限体の位数を q、g_n=|GL_{r+nt}(F_q)|、g'_t=|GL_t(F_q)| と置く。ブロック上三角群 P_n の非対角自由成分は nrt+binom(n,2)t² 個なので |P_n|=g₀(g'_t)^n q^{nrt+binom(n,2)t²}。δ_w=g₁/g'_t として [G_m:P_m]=q^{−mrt−binom(m,2)t²}δ_w^m g_m/(g₀g₁^m)。GL の積公式から δ_w/q^{r(r+t)}=q^{rt}∏_{h=t+1}^{t+r}(1−q^{−h})。ここへ square の q^{t²binom(m,2)} を掛けると q^{−mrt} が残り、単独リフト全体と共通な因子は c_Q^m となる。

Rallis 作用素の比較では KγK の右 K 剰余類数 mγ=[K:K∩γKγ⁻¹]、正規化した Hecke 作用素のノルム≤mγ。絶対収束する Σγ mγ|u_j(γ)| の尾部を評価して、有限テストでの跡の等式を極限へ移す。有限次元、共通階数 D の下で tr(R_j^s)=tr((R_j^W)^s), s=1,…,D から Newton 恒等式により det の一致。作用素の可換性は不要（積の行列式の乗法性を使う）。この共通因子と c_Q^m を非零な複素等式で相殺してから係数素点へ移すので、q_w^h−1 が ℓ で割れることを排除する必要はない。Wξ=qξ^{−mrt}∏_{i<j}Q_{ij}(ξ) と置けば Z₁/Zξ=Wξ^{−D}∏_j Z_j(1)/Z_j(ξ^j)。跡の共通テストと絶対収束そのもの、(GC1)–(GC3)、非零・単射は上流入力として残す。

各 j の u を単射、Π をその像への直交射影とし Δ_j(ξ)=det(ΠU_j(ξ)|im u)。ΠU_j(ξ) を u で移した行列に u*u を左から掛けると u*U_j(ξ)u。これが ρ_j(ξ)U_j° なら Z_j(ξ^j)Δ_j(ξ)=ρ_j(ξ)^D C'_j。ξ=1 で ρ_j=1 より Z_j(1)/Z_j(ξ^j)=Δ_j(ξ)/Δ_j(1)·ρ_j(ξ)^{−D}。Δ_j(1)≠0 は比較等式から確認する。§38 と §42 の供給する高さ評価を代入すると j ごとの上界は D[3fmbB²+rJ_*+10mx₁+k(6J_*−d_dir)]。J_*=faB³/(mk), L=faB⁴, a=xb より正項を L/m で割った値は 3m²/(xB²)+r/(kB)+10m²x₁/(fxbB⁴)+6/B→0。m²≤4x、r/k≤2、B∼x^ε、log x₁≤x^{ε/6} を用いた。符号付き項 −D k d_dir の m 個の総和は −D A（A=mk d_dir）。同じ係数素点で反射した平方因子の回数は 2·m·k/2=mk。単一の乗数 H=∏_j Δ_j(1)h_j^D を選び、全 κ で共通の高さを評価する。三角項には RT1/RT3 から Dt binom(m,2)x₁ が入り、2m²tx₁≤b の漸近範囲で jZ≤D(b+L−A)。RT1–5 の独立全証明、critical-value 比の同時供給は未閉鎖。

第56回の A+L≥0 の条件も p.32 で確認：S(κτ,τ)≤2κτΣ_{n≤a}Λ(n)/n≤5κτB、固定 d と M≥b²⁰ により log(M/Ω)≥19B。従って log(κτ!)+κτ log(M/Ω)−S(κτ,τ)≥0。正の m,k と L≥0 により A+L≥0 が導かれる。ここで S の定義からの初等上界と固定 d の PNT は使用している。

**4. Proposition 44.3：終端の補完ベクトル。** §44.3.1–6 の供給を次の接合に分けた。有限加法群 B_m=Mat_{n'×n}(O_E/m) で指示関数の Fourier 反転は 1_{S}(X)=|B_m|⁻¹Σχ χ(−S)χ(X)。ℓ∤qξ、[E:ℚ]=2f、qξD₀∈m なら ℓ での分母は D₀^{2fnn'} で除去できる。双対並進について D₀ 倍で整な座標に戻すのは自己双対格子と実際の規格化に依存。Schur の行列係数は整数多項式、全次数 H≤b₀r⁴ なので jet の縮尺変更に (D₀d)^H が必要。n,n'≤2n_m を使った共通 D_jet=D₀^{2f(2n_m)^2}(D₀d)^{b₀r⁴} と分岐の M₀=∏τ(D₀q₁)^{m|Lτ|} を掛け N_path=M₀D_jet^{2m}。qξ を分母除去整数に含めるのでなく、その素因数を局所検査から除いている。すべての共役係数埋め込みと両半鎖で同じ N_path を使う必要がある。

コンパクト既約表現の単位ベクトル w について平均作用素 ∫ρ(k)ww*ρ(k)*dk は Schur の補題でスカラー I、跡は 1（Haar 質量 1）なので I/d_Y。有限類の測度が 1/Iξ、安定化群が自明なら Iξ を掛けた積分は B(v,z)/d_Y。これに TP13 を接合する (114) で β₀=d_YA_*/c₁ は終端指数から独立する。対の双対表現における補外積 J は各列高さ d_i を n−d_i に置換し逆順にする。外積の補行列公式の det g は列数 c=h₁−h_n 個生じ、既存の det(g)^{h_n} を掛けると det(g)^{h₁}、双対の (g⁻¹)ᵗ における指数 −h₁ と一致。空図も det のみとして扱う。Weyl 格子の整数座標比較と Fock 計量の比例 F_∨ᵗG_∨=H_∨ I を入力に C_W=J⁻¹F_∨ᵗ は整数行列、C_WJ_W=H_∨ I。

s₀=H_∨N_path/β₀（β₀≠0）とし、F=(cξ/c₁)Tξ(s₀r₀η)。C_W の第 i 行の転置 v_i を (114) に代入すると H_∨F_i=H_∨N_path Ξξ(δ_x(v_i),η)。標数 0 で H_∨≠0 を約分し F_i=N_pathΞξ(δ_x(v_i),η) が整。H_∨ が ℓ で割れていても先に等式として約分するから成立。β₀=0 なら非退化性で F=0 だが、実際に D>0、r₀ が全射、T₁ が単射なら β₀=0 は矛盾である。

整数生成元は根の単位の Cartesian grid の評価で構成する。各変数次数<l（l>b₀r⁴）の多項式 P(Y)=Σ_a c_aY^a に対して l^{−k₀}Σ_{Y∈μ_l^{k₀}}P(Y)Y^{−a}=c_a（直交性）。すべての grid 評価で消える線形汎関数は全係数で消えるため、Weyl の評価ベクトルが張る空間全体で零。分母 l^{k₀} は複素数上の張りの証明にしか現れず、整数生成元の定義には不要。短い E-基底 Y(g) は O_E 加群全体の基底である必要はなく、g⁻¹Y(g) の整性と E 上の可逆性で足りる。負の行列式指数も det(g)^{−e}det Y(g^e)=det((g^e)⁻¹Y(g^e)) の等式で扱う。

射影 p を有限群 G の採用既約型の中心冪等元から作るなら |G|p の係数は次元×指標値の和で代数整数。全共役で係数絶対値≤Σ採用 dim²≤|G|、係数絶対値の総和≤|G|²。二乗ノルム費用≤|G|⁴。射影後の張りは |G|p の全射性で保持されるが、整性は Lemma 7.3 の翻訳共変性と翻訳・逆翻訳の整性が必要。本文の x⁹⁹+x²⁰²b²≤2x₁²b² の比較により b_short=2x₁²b²。最後に γξ=cξ/c₁ の積 γξγ̄ξ は正の実代数数なので κ と κ̄ の付値が一致する。ℓ∤qξ と RT1 で vκ((γξγ̄ξ)⁻¹)≥−2m²teℓ、RT3 の総和予算を用いて高さ≤2m²tx₁<b。正の実数というだけでは代数性を得られないため、本文のノルム比 U_{ij,k} の代数性を入力として残す。

**判定。** §23 の高さ・混合 Gram の線形代数部分を条件付きで閉鎖。§44 の相殺、負の主項、分母除去の接合、指数、射影費用を追跡したが、§7.4 の真の jet と格子の一致、§38 の RT1–5 と signed critical-value、§42 の圧縮・単射、§43 の TP11/TP13・全射、Weyl 格子比較は未閉鎖。Hyp.7.9 に対する新たな原典入手・証明はない。次回は §38 の同時捻りと signed critical-value の供給から始める。第56回と合わせて同一担当者が別観点で再読。講義と manifest は不変、PLAN は進行中。
