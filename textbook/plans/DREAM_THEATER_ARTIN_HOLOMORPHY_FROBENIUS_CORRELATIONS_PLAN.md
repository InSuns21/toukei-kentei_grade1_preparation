# DREAM THEATER Artin正則性とFrobenius相関によるERH

構成確定日: 2026-12-19 JST
状態: 設計済み・未着手
系列予約ID: AHL（初回着手時に実在ID・衝突を確認）
講数: **全24講（AHL1–24）**

## 1. 中心問いと範囲

Dedekindゼータ関数の因数分解ではあるArtin因子の極が別の因子の零点で相殺されうる。Frobenius相関の算術的な不等式から各因子の零点次数の非負性を導き、有限Galois群の非自明既約複素表現のArtin L関数の整関数性とERHへ進む。2026-12-16のLiu原稿の二経路（§§1–8）を主線とし、同日検証公開のAlpöge–Anonymous–Claude形式版と比較する。Liuの残り六部は主定理の証明に不要であり、代表的な応用と限界を講読する。可解像の全分類・A5全92零点対の完全な数値再現・全40節の完全再構成・一般保型L関数やmotivic RHは本24講の対象外。追加の証明講読を行う場合は別の中心問いから計画改訂する。

[RHP](../plans_progress/DREAM_THEATER_RIEMANN_HYPOTHESIS_PROOF_STUDY_PLAN.md)は11月のtheta/保型経路とAdriazolaの研究、[ERH60講](DREAM_THEATER_EXTENDED_RIEMANN_HYPOTHESIS_OPENAI_PLAN.md)はOpenAI family 384のP/U/L経路を所有する。AHLは臨界線上の極の排除を含む別の証明責務を所有する。ERH58の零点・極の位置とArtin正則性を同一視しない。既存ERH全60講はAHLの必修ではない。AHL1–3はANF、ANT、有限群表現の必要章、RHP1–3等と並行・選択履修。AHL4–8は[ATX48講](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_SPECTRAL_HEIGHT_EXTENSION_PLAN.md)の必要な濾過jet比較（特にATX37・40–45）を使用。ATG1–40の必要部分を間接前提とし、ATG41–76/SCHを必修にしない。AHL9–16はAHL8の区間不等式を用いる。AHL17–19では形式版の実際の依存と自然言語稿の適用を別々に確かめる。AHL24ではERH56–58・RHP52/56を比較参照するが他系列の全章完成を要求しない。新しい一般テンソル定理はATXに置き、AHLに重複登録しない。

## 2. 原典・文献

- Baiying Liu, [Two alternative proofs of Artin holomorphy and the extended Riemann hypothesis, with applications](https://arxiv.org/abs/2612.28560v1), 2026-12-16, 261頁。Theorem 1.1, Theorem 2.1, Lemma 2.2, §§4–8を主線。原稿自身がLean形式化進行中と記す。全証明の独立再計算は未実施。
- 共通算術入力はOpenAI [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026), Theorem 8.4、Lemma 6.18(a), 9.6, 9.10（Liu §4、文献47）。ATXの一般理論とAHLの適用条件を区別する。
- [Alpöge–Anonymous–Claude可読版](https://github.com/AndrewVSutherland/alpoge-anon-claude)、[Sutherland 2026-12-16検証](https://math.mit.edu/~drew/alpoge-anon-claude/)、[project 14の検証](https://klein.mit.edu/~drew/alpoge-anon-claude/projects/14-l-function-zeros/index.html)。ArtinHolomorphy.Statement、DedekindConjecture.Quotient/Compositum、ExtendedRiemannHypothesis.Statementの証明型を各章で固定SHAと照合する。41主張・448チェックの成功は全プロジェクトの集計であり、Liu原稿の認証ではない。
- Neukirch, Algebraic Number Theory, Ch. VII §§10,12、Serre, Linear Representations of Finite Groups, §§7,10、Martinet, Character theory and Artin L-functions、Montgomery–Vaughan, Multiplicative Number Theory I、Iwaniec–Kowalski, Analytic Number Theoryを標準基盤として既存講義を再利用。Nelson, Artin's holomorphy conjecture via exercises（12/15草案ART 1–9）はLiuの引用箇所を照合する。書籍本文の全件確認は未実施。

## 3. 講義構成

| ID | 原典 | 主題 | 証明責務 |
|---|---|---|---|
| AHL1 | §§1–2 | Artin正則性とERHの違い | 既存ANF/表現論、Euler積、零点次数と極の負次数 |
| AHL2 | §2・Lemma 2.2 | Brauer誘導と任意基礎体への帰還 | 誘導、Aramata–Brauer、端点と関数等式 |
| AHL3 | §2・Theorem 2.1 | Frobenius相関と区間不等式 | 群上のstep関数、P/M、対角項、非負重み |
| AHL4 | §4 | 総虚Galois拡大でのscalar block | 局所次数、二次形式、ATX37/40–45の入力を対応 |
| AHL5 | §4 | 有限素点のcontactと切断carry | Frobeniusの移動、局所体積と基底変換 |
| AHL6 | §4 | 濾過jetの体積比較の適用 | 同一リスト・非零性・全素点・Theorem 8.4の適用 |
| AHL7 | §4 | 持上げの最大値と判別式相殺 | 元の体へ降下、明示対角係数の導出 |
| AHL8 | §4・Theorem 2.1 | 区間不等式の閉包 | 任意幅・高さ・互いに素な半開区間、step関数極限 |
| AHL9 | §5 | 二つの平行移動とGaussian試験 | 明示公式・主導零点・位相の選択 |
| AHL10 | §5 | Dedekind零点の臨界線排除 | 誤差・共役・固定体と極限、任意数体への移行 |
| AHL11 | §6 | 非負指標試験と個々の次数 | 群指標の直交性・正負次数の区別 |
| AHL12 | §6・Lemma 2.2 | 第一証明の正則性と完備L関数 | 全次数の非負性、s=1・ガンマ因子・基礎体変更 |
| AHL13 | §7 | 固定幅のLaplace変換 | 非負関数、Landau型収束境界、積分交換 |
| AHL14 | §7 | 第二証明の臨界線 | 極と収束の矛盾、固定幅が消す零点への対応 |
| AHL15 | §8 | 二位相平均と対数微分の留数 | 他の次数の寄与を除去し個々の極の符号を決定 |
| AHL16 | §8・Cor. 1.2 | 第二証明の正則性とHecke帰結 | 全帯・端点、有限Euler因子 |
| AHL17 | 12/16形式版 project 14 | Alpöge–Anonymous–Claudeの命題照合 | Artin/ERH/Dedekind商・compositumの正確な型と依存 |
| AHL18 | project 14 | 別のFrobenius相関の証明機構 | 公開Leanの定理型・相関上界の入力を追いLiuと同一視しない |
| AHL19 | project 14 | Artin正則性・Dedekind商の帰結 | 部分群固定体・置換指標、非負重複度、compositumの型を別に確認 |
| AHL20 | Liu §§9–13 | 区間判定の逆と有限平均二乗 | 条件付き同値、split primes・二幅、有限Fourier配列の代表例 |
| AHL21 | Liu §§24–30 | Dirichlet係数と行列試験 | 有限次元の符号・固有値条件、未証明算術目標を区別 |
| AHL22 | Liu §§31–34 | A5のArtin因子の零点分離 | 指標表・分岐・明示公式・数値証明書を代表例で再現、全92対の追試は別ゲート |
| AHL23 | Liu §§14–23,35–39 | 正則性と保型性の違い | 可解像の降下の代表例・条件付き主張・比較、全分類は対象外 |
| AHL24 | Liu §40・Appendices A–D、project 14、ERH | 限界と三経路の比較 | 共通入力・独立性・局所大域の仮定、未検証箇所と形式命題を台帳化 |

## 4. 完成条件

- 24講の各主要結果を既存prerequisiteのみで再構成できるようにする。原典・型・公理・独立検証・外部定理・全仮定を別欄で管理。LiuとAlpögeの証明を番号や名称だけで同一視しない。
- §4の区間不等式の体積・contact・carry・判別式を全て検算。ATXで供給済みの一般定理はstable anchorへの使用箇所リンクと仮定の照合を行う。
- 主要な符号の検算：Artin因子の零点次数は正、極の次数は負。正則性を示すには帯内全点と端点、関数等式による左側を確認する。Dedekind商の整関数性とArtin正則性の論理的関係は対象表現を明示する。
- 各講A4/B3/C1以上の詳細解答、区分Cの全主要証明・全演習再計算と別観点再読。未確認の外部入力・数値実験・原稿の証明範囲は明記。独立第三者査読とは称しない。
- 初回着手時にplans_progressへ移動しmanifest初期化、実装章だけ目次へ追加。章/knowledge/DAG/CI・公開導線・横断監査後にplan_doneへ移す。
