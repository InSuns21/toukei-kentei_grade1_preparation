# DREAM THEATER abc予想・有効不等式・高次元abc 計画

構成確定日: 2026-12-15 JST
状態: 実装進行中（ABC1–2実装、ABC3–36未実装）
系列予約ID: ABC（着手時に実在章IDと再照合）
講数: **全36講（ABC1–ABC36）**

## 中心問い・直接依存・停止線

正の互いに素な整数a,b,cでa+b=cとし、rad(abc)を異なる素因数の積とする。任意のε>0に対してc≤Kε rad(abc)^(1+ε)となる定数の存在、有限例外、有効上界、最小定数の計算を区別する。中心は2026-12-11版OpenAI論文の直接証明（§2–13）と一般化（§14–18）・形式化。DIOG1–4/9–13/17–18/23–28、ANF・EC9・BSD4–6、ATG1–40（特に二誤差・局所汎関数・アデール比較）を選択履修。ABC1–8はATGなしでも開始できる。ABC9–28の直接証明・marked curvesはVJTの結論を前提にしない。ABC29–32の有効最適定数・高次元版はVJTの必要定理を利用する（VJTはABC9–24の有限障害の定理を利用可、ABC29以降に依存しない）。数体版の主張は数体固定/次数有界/根判別式の係数を区別する。IUTおよびAlpöge–Anonymous–Claude版は比較と証拠評価を扱い、全IUT・別証明全体の独習再構成は別PLANの停止線とする。

章別の最小直接前提は着手時に確定する。未実装系列を既習の定理と扱わない。全系列の関係は[依存マップ](../plans/COURSE_DEPENDENCY_MAP.md)を参照。

## 確定講義構成

### I 初等・古典的接続（ABC1–ABC8）

| ID | 中心問い・証明責務 |
|---|---|
| ABC1 | radical・互いに素・quality：1+8=9、3+125=128を手計算し指数と定数を区別 |
| ABC2 | abcの同値な定式化：有限例外、任意ε、定数の量化順とε=0への誤拡張 |
| ABC3 | Mason–Stothers定理：標数0の多項式abc、Wronskianと重根、正標数反例 |
| ABC4 | 関数体FermatとRiemann–Hurwitz：多項式abcの応用、整数版と混同しない |
| ABC5 | Fermat型・Beal型・Fermat–Catalan：abcからの条件付き有限性、指数の範囲と有限性≠不存在 |
| ABC6 | Hall・Pillai・Catalan型方程式：abcによる条件付き評価と既知の独立定理の区別 |
| ABC7 | Frey曲線と判別式・導手：2の素点を分けSzpiro型不等式との関係を導く |
| ABC8 | 数値探索：quality上位例と固定εの最適候補、探索範囲の有限性を証明と区別 |

### II 有限障害・Witt補間（原論文§2–5）（ABC9–ABC17）

| ID | 中心問い・証明責務 |
|---|---|
| ABC9 | 有限障害定理の入出力：整数probe・Witt jet・置換と平行移動の仮定を定式化 |
| ABC10 | 同時消滅条件の個数：Witt変数と通常変数、次数・rankの台帳 |
| ABC11 | 平行移動下の可除性：有限長Witt環の合同と零点条件 |
| ABC12 | base slotの零点評価と標的での非消滅：補助多項式の線形代数 |
| ABC13 | 有限リストの高さ区間・長さと桁座標：整数行列への符号化 |
| ABC14 | probeのノルム釣合い・係数pairing：行列の次元と積公式の準備 |
| ABC15 | 一つのjetの三多項式表示：通常Taylor成分の分離 |
| ABC16 | Witt多項式のpolarization：双対平行移動から線形形式、channel上界 |
| ABC17 | 同時freeness：線形形式の独立性・非零標的・全選択の整合 |

### III packet・輸送・テンソル障害（§6–12）（ABC18–ABC24）

| ID | 中心問い・証明責務 |
|---|---|
| ABC18 | jet packetと中央平行移動：共通座標・elementary move・復号の契約 |
| ABC19 | 制限されない因子での頑健復号：rankと二誤差の推定 |
| ABC20 | リスト間の有理輸送：elementary lineでの次数低下・補間節点変換 |
| ABC21 | 全ラベル共通入力：tensor比較データと二誤差構築、ATGの定理の適用 |
| ABC22 | 配置テンソル・素点選択・剰余体：アデール比較と二行列rank、共有ラベルの凸性 |
| ABC23 | 区別された位置の四点配置：mask付き輸送、最初のprobeの挿入 |
| ABC24 | 一因子・多数位置のテスト：保存量・標的検出・有限障害の矛盾まで閉じる |

### IV 例外区間・marked curves（§13–18）（ABC25–ABC28）

| ID | 中心問い・証明責務 |
|---|---|
| ABC25 | 例外高さ区間の数え上げ：η・dyadic区間・直接abcの有限例外、閾値の意味 |
| ABC26 | 移動する一次因子と数体変更：無限素点のサイズ・因子正規化・根の選択 |
| ABC27 | 単純根のWitt座標と通常Taylor係数：依存方向の消滅、代数座標の消去 |
| ABC28 | 移動因子の局所最小値と曲線：選んだ枝の整数行列・分岐寄与・追加点除去、有限リストの有効選択 |

### V 有効版・一般化・比較監査（ABC29–ABC36）

| ID | 中心問い・証明責務 |
|---|---|
| ABC29 | 三標点直線でのVojta特殊化：DIOG22とVJTの明示定数から整数abcを導く |
| ABC30 | 明示的塔型閾値・厳密cutoff：対数とεの選択、(1,1,2)の比との比較 |
| ABC31 | 最小Kεの達成・有理ε=p/qの正確比較：比のq乗、primitive recursive列挙、効率との違い |
| ABC32 | 数体・高次元abc・四項版の例外超曲面：座標比次数、最小閉例外集合と計算可能性、Lean定義の照合 |
| ABC33 | IUTの問題設定：anabelian幾何・Frobenioid・Θ-link・log-linkの役割、原論文I–IVの主張と適用範囲（概説） |
| ABC34 | IUT III系3.12の論点：Scholze–Stixの反論とMochizukiの応答、両立しない証明評価を比較 |
| ABC35 | Alpöge–Anonymous–Claude版のstatement bridge：配布LeanとFormal Conjecturesの定義、OpenAI版と別証明として比較 |
| ABC36 | ClassicalABC/EffectiveABC/SharpHigherABC/MinimalFourTermExceptionの比較器・kernel・自然言語証明責務の総合照合 |

## 文献と証明資料

出版社の概要・目次、公開講義資料、原論文のTeX章節および外部検証報告を設計根拠とする。未閲覧の有料本文を全文検証済みとはしない。

- Bombieri–Gubler [The abc-conjecture](https://www.cambridge.org/core/books/abs/heights-in-diophantine-geometry/abcconjecture/36B1DD89BAA28334D3A1C63F324A5A9B) と Hindry–Silverman：標準的定式化と応用。
- [The abc conjecture, OpenAI, 2026-12-11](https://github.com/openai/math/tree/main/preprints/The-abc-conjecture-December-11-2026) のTeX §1–18（直接証明・marked curves・有効定数）。
- [family 383形式化範囲](https://github.com/openai/math/blob/main/lean/docs/383.md)、[Sutherlandのabc検査](https://math.mit.edu/~drew/abc/)。2026-12-12 21:39 UTC、commit 0a7d702ba75d：ClassicalABC/EffectiveABC/SharpHigherABCは全検査合格、MinimalFourTermExceptionは型クラス補助証明の項差で二比較器不合格だが他の比較器・kernel合格。論文全体の査読ではない。
- [Mochizukiの原論文と応答](https://www.kurims.kyoto-u.ac.jp/~motizuki/papers-english.html)、[Scholze–Stix, Why abc is still a conjecture](https://www.math.uni-bonn.de/people/scholze/WhyABCisStillaConjecture.pdf)：対立する見解を原資料から分ける。
- [Alpöge–Anonymous–Claudeの外部検証一覧](https://math.mit.edu/~drew/alpoge-anon-claude/) と[配布Leanソース](https://math.mit.edu/~drew/alpoge-anon-claude/source/)：12月7日発表と12月12日受領の証明を区別。個別検査・bridgeを着手時再確認。

## 完成ゲート

- 初回着手時にこのPLANをplans_progressへ移動し、確定講義IDの系列manifestを作成。未実装の章を公開目次へ載せない。
- 各講の直接前提を実在する本文・chapter.yaml・knowledge.yaml・stable anchorから照合。主要定義は使用前に動機・定義・直接例を置き、全非自明条件を検証。主要証明は適用条件・量化・中間式まで再構成する。既存結果は使う箇所から参照。
- 原則A4/B3/C1以上の演習と全詳細解答。区分Cの全件再計算・別観点再読を分離して記録する。数値実験は証明と区別。
- 研究資料は固定commit・原文版・定理番号・Lean statement・依存公理・比較器・各kernel・自然言語査読を区別して台帳化。証明欠落を仮定として明記し、未確認の結果を後続の無条件定理にしない。形式化の全再ビルド・全証明再計算は設計段階では未実施。
- 章別検証・DAG・公開索引・系列横断監査を完了してからplan_doneへ移す。講数は確定設計で、実装中に証明責務が増えれば根拠付きで改訂する。
