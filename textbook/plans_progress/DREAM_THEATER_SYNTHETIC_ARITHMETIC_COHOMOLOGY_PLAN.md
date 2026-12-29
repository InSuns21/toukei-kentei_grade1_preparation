# DREAM THEATER — 総合的算術コホモロジー I–V（SAC）

構成確定日: 2026-12-29 JST  
状態: 実装進行中（SAC1–4実装、残116講）  
系列ID: SAC（初回着手で予約IDを確定）  
講数: **全120講（SAC1–120）**

## 1. 中心問いと所有範囲

Synthetic arithmetic cohomology（総合的算術コホモロジー）はOpenAIの2026年12月25日付原稿の新構成であり、標準的な既存コホモロジー論の別名ではない。算術軸の切断複体からRiemann–Roch型公式、零点復元、Galois局所化図式、Selmer行列式、周期・高さの相対体積、一般アーベル多様体のL関数の中心の絶対先頭係数へ進む。原稿I–IVの主定理を講読・再構成する。Pの正補間はIに必要な独自入力として扱う。全付録・周辺結果の完全な行単位再証明を講数に暗黙に含めないが、主線に実際に必要な補題は省略しない。

既存 [BSD20講](../plan_done/DREAM_THEATER_BSD_CONJECTURE_PLAN.md)、[GCO](../plan_done/DREAM_THEATER_GALOIS_COHOMOLOGY_DUALITY_PLAN.md)、[ETO](../plan_done/DREAM_THEATER_ETALE_COHOMOLOGY_PLAN.md)、[AG](../plan_done/DREAM_THEATER_ALGEBRAIC_GEOMETRY_I_III_PLAN.md)、[CATB](../plan_done/DREAM_THEATER_CATEGORY_THEORY_SECOND_COURSE_PLAN.md)、[DIOG](../plan_done/DREAM_THEATER_DIOPHANTINE_GEOMETRY_HEIGHTS_PLAN.md)の既習理論を再利用。ANF/ANT/AFR/ATG/ATX/ERH/AHLの共通結果は該当する直接結果のみ。AHLの旧Artin正則性経路とPの正補間の証明は同一視しない。P自体の正則性経路を主線で検査し、AHL全24講の完成を一律に要求しない。

依存: SAC1–16は既存代数・解析・有限表現から開始可能な部分を含む。Pに必要な算術不等式・family386の総合的算術交点理論はSBSD12–17およびATG/ATX/ERHの実際の定理を照合後に使用。SAC17–42→43–70→71–100→101–120。IIの有限証明書の停止とIIIのSha体積には[SBSD1–32](../plans/DREAM_THEATER_STRONG_BSD_PROOF_STUDY_PLAN.md)のfamily386入力を使用。IVで楕円曲線版の結果を実際に必要とする場合はSBSD33–48の該当結果を先に使うが、SBSD49以降に依存してはならない。SAC I–IIIからSBSD33–48へ、SAC IVからSBSD49–72へ一方向に渡す。SACには一般強BSDの符号・単価性の完成証明を重複させない。

## 2. 参照文献

- P: OpenAI, [Artin holomorphy and positive interpolation](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026). 原稿日付2026-12-25。
- I: OpenAI, [Synthetic arithmetic cohomology I. Construction and Riemann–Roch](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026). 原稿日付2026-12-25。
- II: OpenAI, [Synthetic arithmetic cohomology II. Comparison to Galois cohomology](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026). 原稿日付2026-12-25。
- III: OpenAI, [Synthetic arithmetic cohomology III. Periods, heights and regulators](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026). 原稿日付2026-12-25。
- IV: OpenAI, [Synthetic arithmetic cohomology IV. L-functions of abelian varieties](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026). 原稿日付2026-12-25。
- [Weibel, An Introduction to Homological Algebra](https://www.cambridge.org/core/books/abs/an-introduction-to-homological-algebra/introduction/683AF2D969CC199B713CBB07696F61CC)（複体・導来関手・スペクトル系列）。Hartshorne, Algebraic Geometry, III/Vおよび Fulton, Intersection Theory（切断、交点、Riemann–Roch）はSAC1–3/17–42の古典的比較基盤。[Brosnan, Riemann–Roch for surfaces](https://www.math.umd.edu/~pbrosnan/notes/Surfaces/sect0017.html) も参照。
- [Milne, Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/index.html)、Neukirch–Schmidt–Wingberg, Cohomology of Number Fields、[Nekovář, Selmer complexes](https://www.numdam.org/item/AST_2006__310__R1_0/)（SAC43–70、GCOの再利用）。
- [Milne, Abelian Varieties](https://www.jmilne.org/math/CourseNotes/av.html)、[Bosch–Lütkebohmert–Raynaud, Néron Models](https://link.springer.com/book/10.1007/978-3-642-51438-8)、Silverman, Advanced Topics in the Arithmetic of Elliptic Curves、Hindry–Silverman, Diophantine Geometry（SAC71–120、標準高さ・双対・局所測度）。
- Serre, Linear Representations of Finite Groups、Iwaniec–Kowalski, Analytic Number Theory（SAC4–16/101–120、Artin/解析基盤）。標準書は新理論自体の出典ではない。文献本文の全件査読は未実施。

## 3. 講義構成（120講）

### 基盤・正補間（SAC1–16、16講）

原典: P、I序論

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SAC1 | 曲線・曲面のRiemann–Rochから算術版へ | P¹の因子とEuler標数を計算し、類比と定義を区別 |
| SAC2 | Koszul複体と交点の長さ | 二評価写像の交点・Tor・四項差分を有限環で計算 |
| SAC3 | 導来複体・長さ・行列式線 | 有限自由複体のconeと長完全列・符号を確認 |
| SAC4 | 有限Galois層の表現とFourier行列 | 群環の既約分解と指標直交、作用の左右 |
| SAC5 | 完備Artin L関数と零点の重複度 | 極・自明零点・完備化の規約を比較 |
| SAC6 | 算術的Frobenius相関と既存下界 | ATG/ATX/ERH/AHLの実際の共通入力とPの別経路を区別 |
| SAC7 | 半直線上の滑らかな試験関数 | Fourier–Laplace変換の支持・導関数・指数減衰 |
| SAC8 | Artin零点におけるjet | 位数mの零点でm個の導関数を照合する有限例 |
| SAC9 | 正値補間の有限次元モデル | 線形制約と正錐、有限モーメント問題 |
| SAC10 | 正値補間の解析的評価 | 支持制約・ノルム・無限個の条件を有限条件と混同しない |
| SAC11 | 重複度と全既約表現での同時補間 | 行列要素の制約・実構造 |
| SAC12 | 半直線支持と指数減衰の両立 | 極限で支持・滑らかさ・指定jetを保持する根拠 |
| SAC13 | Artin正則性への適用 | 零点次数・極の排除、対象表現を明記 |
| SAC14 | 有限像L関数のRHへの適用 | 正則性との区別、臨界線と端点 |
| SAC15 | 基礎体変更と補間定理の使用条件 | Q上のGalois層と一般数体の主張を区別 |
| SAC16 | 正補間の証明接続監査 | Pの核心を定理台帳に閉じIへ入力、AHL経路の再執筆はしない |

### I 構成・Riemann–Roch（SAC17–42、26講）

原典: I

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SAC17 | 算術軸とchart系 | 形式的積と実在schemeを混同せず構成データを列挙 |
| SAC18 | 制限写像と貼り合わせ | chartの合成・整合性を有限例で検査 |
| SAC19 | 一軸の極幅と算術切断 | 幅の規約・無限素点を明記 |
| SAC20 | 二軸の長方形とテンソル積 | 基底・次数・調整幅の計算 |
| SAC21 | 対角と平行移動 | グラフ類比から評価写像を作る |
| SAC22 | 符号付き対角重複度 | 正負のtwistと有効条件 |
| SAC23 | 極条件と消滅条件 | 有限段階での線形条件を明示 |
| SAC24 | 評価写像の整数モデル | 整数係数・合同・核と余核 |
| SAC25 | 有限素点の局所交点 | 長さと付値を計算 |
| SAC26 | 無限素点の規格化 | 有限長さとの比較に用いる実量の区別 |
| SAC27 | 有向系と有限Galois段階 | 遷移写像、直極限に必要な仮定 |
| SAC28 | 切断複体の定義 | 各次数・微分・d²=0 |
| SAC29 | twist変更の関手性 | 写像・合成・自然性 |
| SAC30 | 短完全列から長完全列 | coneと四項差分の具体計算 |
| SAC31 | 一軸の基礎Euler標数 | 幅と補正項の境界 |
| SAC32 | 二軸の交点と対角エネルギー | 零点ごとの平方和と有限性の根拠 |
| SAC33 | 二軸Riemann–Roch公式 | 幅の積からエネルギーを引く式の核心 |
| SAC34 | 零幅の消滅定理 | H⁰・H²の消滅とH¹の長さ |
| SAC35 | 正補間による試験因子の設計 | 零点を事前に使わない構成を追う |
| SAC36 | 零点の存在検出 | 測定可能な長さから零点位置へ |
| SAC37 | 零点重複度の復元 | 異なる重複度を識別する差分 |
| SAC38 | 有限Galois層の全既約成分 | 指標分離と復元の一意性 |
| SAC39 | 三軸以上のエネルギー行列 | 対角幅と非対角の平方根 |
| SAC40 | 森の場合の行列式 | 葉除去と符号の帰納 |
| SAC41 | 閉路がある場合の限界 | 森の仮定を落とした例、一般公式を捏造しない |
| SAC42 | I総合：構成・復元の再現 | 小規模な人工データと原稿定理の対応、IIの前提確定 |

### II Galois比較・Selmer（SAC43–70、28講）

原典: II

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SAC43 | 大域局所Galois複体の再利用 | GCO/ETOから連続cochainと局所化へ |
| SAC44 | コンパクト台複体のfiber | 次数ずれ・局所項・微分の符号 |
| SAC45 | 実素点と2-primary係数 | 通常cochainとTate修正の差を例示 |
| SAC46 | 有限係数加群の算術切断 | 作用と係数の遷移 |
| SAC47 | 補助有限係数の設計 | 埋込みと核・余核 |
| SAC48 | 係数素数ごとの円分層 | 有限層選択と分岐条件 |
| SAC49 | 二変数のLaurent展開 | 負次数・極幅・切断を計算 |
| SAC50 | 大域Laurent写像 | 大域条件を局所展開へ送る |
| SAC51 | 局所Laurent写像 | 分解群の作用と自然性 |
| SAC52 | 局所化図式の比較 | 可換性とhomotopyを区別 |
| SAC53 | 導来圏の図式の同型 | 対象ごとの擬同型だけでは足りない理由 |
| SAC54 | 比較写像の核・余核 | 有限段階の障害群 |
| SAC55 | 比較定理の成立 | 係数・Galois層・極幅の全仮定 |
| SAC56 | アーベル多様体のp^m捩れ | Tate moduleとKummer列 |
| SAC57 | 局所Kummer像 | A(K_v)/p^mとH¹の写像 |
| SAC58 | 局所拡大加群による消去 | 像を正確に零化する構成と逆包含 |
| SAC59 | Selmer条件のfiber | strict条件と通常条件の差 |
| SAC60 | 有限Selmer比較 | 各点のKummer類を追跡 |
| SAC61 | p^mからp^{m+1}への遷移 | 自然写像と指数・核の検算 |
| SAC62 | 与えられた点のspan判定 | Mordell–Weil自由部・飽和と指数 |
| SAC63 | 連続二段の商位数証明書 | 停止判定の証明と必要条件 |
| SAC64 | Sha有限性から停止へ | SBSDのfamily386外部入力を明示 |
| SAC65 | 数値証明書の最小例 | rank上界・下界とShaの取り違えを防ぐ |
| SAC66 | 整数Selmer複体 | 有限係数から格子への移行条件 |
| SAC67 | 局所行列式の比較 | 基底・単位・付値の変換 |
| SAC68 | coneコホモロジーと欠損 | 交代長さ和の符号 |
| SAC69 | 局所行列式の積公式 | 全素点の有限性と無限項 |
| SAC70 | II総合：有限証明書と整数比較 | IIIの入力を定理単位で確定 |

### III 周期・高さ・regulator（SAC71–100、30講）

原典: III

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SAC71 | アーベル多様体のBSD体積 | 双対・torsion・Sha・Tamagawaを標準形へ |
| SAC72 | 幾何的isogenyと基礎体上isogeny | Galois降下とHomの違い |
| SAC73 | 等rank条件と相対体積 | 商の次数消去を式で確認 |
| SAC74 | 双対多様体とPoincaré束 | 高さペアリングの両変数 |
| SAC75 | Néron周期と実成分 | 微分形式の変換と積分 |
| SAC76 | 複素周期と格子 | ループ積分・基底変更 |
| SAC77 | 有理点への経路 | 経路依存性と周期格子 |
| SAC78 | 分裂トーラスによる拡大 | 拡大のデータとLie代数 |
| SAC79 | 拡大上の不変微分 | 引戻し・分解・座標変換 |
| SAC80 | ループと経路の周期行列 | 行列のサイズとblockを構成 |
| SAC81 | 高さの行列表示 | 経路・双対とのpairingを照合 |
| SAC82 | regulatorの絶対行列式 | rank0の空行列式、基底変更 |
| SAC83 | 周期と高さのblock行列式 | Schur補行列の条件と例 |
| SAC84 | 有理基底の選択 | ループ・経路の共通基底と変更行列 |
| SAC85 | 有限素点の整数格子 | p進付値とindex |
| SAC86 | 局所Néronモデルと成分群 | 有限体点のTamagawa因子 |
| SAC87 | strict Selmer行列式 | IIの比較結果で局所項を同定 |
| SAC88 | Kummer点類と局所基底 | 同一点の大域・局所の追跡 |
| SAC89 | torsionの寄与 | Aと双対それぞれの分母 |
| SAC90 | Shaの寄与 | 有限性の外部入力、位数と長さ |
| SAC91 | 有限素点の積の組立て | 積公式で有理基底依存を消す |
| SAC92 | 無限素点の行列式 | 周期・高さ・測度規格化 |
| SAC93 | 二つの幾何的isogeny類の比較 | 同rank・幾何的isogenyの条件を検証 |
| SAC94 | 相対体積公式の核心 | 局所・大域の全因子を同時に照合 |
| SAC95 | 389A1と二次捻りの構成 | 曲線方程式、-2と-1の捻り |
| SAC96 | rank 2/0/1の検算 | 証明済み入力または独立降下、データと証明を区別 |
| SAC97 | 二つのアーベル曲面の比較 | E×E0とE1²、幾何的同型とQ上Hom |
| SAC98 | 相対regulatorと周期の数値例 | 精度・誤差・規約を保存 |
| SAC99 | 相対体積の再計算 | 全因子・絶対値・符号を独立照合 |
| SAC100 | III総合：相対公式の適用範囲 | 絶対定数が未決定であることを示しSBSDへ |

### IV アーベル多様体のL関数（SAC101–120、20講）

原典: IV

| 章ID | 中心問い | 証明・検算責務 |
|---|---|---|
| SAC101 | 一般数体の有限Euler因子 | 幾何Frobenius・惰性不変量・悪素点 |
| SAC102 | 絶対収束域から中心へ | Re s>3/2とRe s>1を区別 |
| SAC103 | s依存の算術複体 | 局所Laurentデータと微分 |
| SAC104 | 極を許す素点の追加 | Euler因子を除く操作との照合 |
| SAC105 | 対数行列式とEuler積 | 符号・枝・微分を追う |
| SAC106 | 局所展開と大域切断の障害 | 中心近傍のコホモロジー |
| SAC107 | 中心での退化とrank | 零点次数・行列の階数の橋渡し |
| SAC108 | 中心の先頭行列式 | 零固有値を除く操作と極限 |
| SAC109 | 局所体積とBSD因子 | IIIから数体へ規格化を拡張 |
| SAC110 | 解析接続の経路と到達枝 | 枝ごとの主張を単価接続と区別 |
| SAC111 | 到達枝の中心への正則延長 | 原稿の評価・極限を検査 |
| SAC112 | 絶対値の相対比較 | 体積比と残存定数 |
| SAC113 | 単純幾何的isogeny類のGalois軌道 | 半単純分解と軌道定数 |
| SAC114 | 相対公式だけでは決まらない定数 | 絶対単純曲面の例 |
| SAC115 | 全素点のLie座標 | 局所座標と大域有理構造の対応 |
| SAC116 | 単一の算術コホモロジー同型 | 同時実現・存在・可逆性の核心 |
| SAC117 | 行列式の積公式 | 各軌道定数が消える論証 |
| SAC118 | 一般rankと絶対先頭係数 | IVの定理を原稿の仮定で再構成 |
| SAC119 | 積・isogeny・基礎体変更の検算 | 周期規格化とEuler因子を追う |
| SAC120 | IV総合：符号・単価性の残課題 | SBSD一般版に渡す命題と未主張事項 |

## 証拠と完了条件

- [family 387](https://github.com/openai/math/blob/main/CONTENTS.md#family-387) は原稿日付12月25日、公開12月27日。原典のREADME・序論（TeX）を確認した設計であり、全本文の独立再証明・全節照合は未実施。初回着手で下記の原典commit・原稿版・主定理の対応を固定した。各章で補助命題・適用条件を追加照合する。訂正があれば旧版と分離する。
- [family386外部検証（Sutherland）](https://math.mit.edu/~drew/openai-bsd/) と [family387外部検証（Rubinstein）](https://www.math.uwaterloo.ca/~mrubinst/openai_bsd/) を分離。2026-12-29 08:27 UTCの後者は18,108モジュールのcompileと11/11のLean --compare、con-ron/con-leche比較を報告するが、公式Comparator・全kernel replay等は進行中。形式命題の数学的意味の同定と自然言語証明の全件再計算は別ゲート。公理は実際のchallengeごとに調べ、集計を別の定理に流用しない。
- 既存章の主要結果は使用箇所から実在stable anchorへ参照。直接前提をchapter.yaml/knowledge.yamlに必要最小限で確定。未実装研究結果を既習と扱わない。新概念は動機・定義・直接例・使用順を査読し、核心証明は原典の論証を自力再現できるまで分割して記述する。外部定理は版・仮定・結論・適用箇所を明示する。未解決の核心ギャップを単なる引用で隠さない。
- 各講A4/B3/C1以上・全詳細解答、区分C全主要証明・全演習の再計算と別観点再読。原典の主張、既知定理、引用、条件付き帰結、独立検算を区別する。定義や主要計算は例で直接確認。数値一致と厳密証明を分離する。
- 初回実装時にPLANをplans_progressへ移動し系列manifestを初期化。未実装章の公開目次やknowledgeを先行登録しない。全講・系列内証明接続・横断依存・参照・公開・CIの確認後のみplan_doneへ移す。講数は設計確定値であり、証明が閉じない場合は根拠を記録して正式に計画改訂する。

## 初回着手時の原典と依存対応（2026-12-29）

原典の固定commit: [0364b3e06d1c3b91010358658966a9ae79491f15](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15)。P・I・II・III・IVの全5原稿の LaTeX ソースをこのcommitで照合し、版は2026-12-25。以下の番号は同版の節内共通カウンタを用いる。古典計算と原稿の主張の区別を維持する。原典全体の独立再証明を済ませたことを意味しない。

| 区間 | 固定版の主な対応 | 主要依存 |
|---|---|---|
| SAC1–2 | I §1.1–1.3、Theorem 1.3、Corollary 13.10（いずれも予告として区別） | AG2-07, AG3-08/10/11/13, CYC1/5/7/9, CATB7-01/05, ATOP29 の該当結果 |
| SAC3–16 | P Theorem 1.1（Artin正則性・RH）、Theorem 1.3（半直線正補間） | 有限表現・解析、Pの実際の算術入力を逐次確認 |
| SAC17–42 | I Theorem 2.8（Synthetic Riemann–Roch）、Theorem 13.1（star）、Corollary 13.10、Theorem 13.17（forest） | SAC1–16、P、必要なSBSD・ATG/ATX/ERH入力 |
| SAC43–70 | II Theorem 1.5（derived localization and compact comparison）、Theorem 1.7（recovery from lengths） | I・GCO/ETO・SBSDの直接入力 |
| SAC71–100 | III Theorem 1.1（relative central volume）、Theorem 1.2（exact decomposition） | II、Néron・周期・高さ、必要なSha有限性 |
| SAC101–120 | IV Theorems 1.2, 1.3（相対・絶対比較）、1.4–1.6（Euler積、Lie座標、対数微分） | I–III、必要な楕円曲線版SBSD33–48のみ |

SAC1–4 は古典幾何・加群・有限自由複体・有限群Fourier行列の基盤。原稿独自の算術複体・正補間の証明は未着手。次講 SAC5（完備Artin L関数と零点の重複度）。残116講。系列 manifest を現在地の正本とする。
