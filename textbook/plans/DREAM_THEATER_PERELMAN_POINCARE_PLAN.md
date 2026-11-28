# DREAM THEATER — PCP — PerelmanのRicciフローとPoincaré予想（30講）

2026-11-29 分冊。設計済・未着手。 元の[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の講義ID・講数を維持する。

## 1. 中心問い・前提とシラバス

入口: RFL、M3T、VAR、GA、RCG。実際の直接prerequisiteは章ごとに最小化する。

| 講 | 中心問い・題名 | 直接前提候補 | 導入順・主要証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| PCP1 | 共役熱方程式・測度の保存・後退時間 | RFL2–3/6 | 後退時間τ、共役熱方程式∂tu=−Δu+Ru、積分保存、u=(4πτ)^{-n/2}e^{-f}からfの式。 | 平坦熱核、丸い球の一様密度。 |
| PCP2 | F汎関数の第一変分と単調性 | PCP1、VARの変分 | Fの変分を部分積分し測度固定のgradientと単調式を導く。 | Einstein例、Hess項と微分同相。 |
| PCP3 | Wエントロピー・規格化・単調性の全計算 | PCP1–2、RFL3 | Wの規格化・τ'=-1・fの発展、Bochnerと部分積分から平方積分の単調式を全展開。等号shrinker。 | Gaussian・球のW、係数。過密なら分講。 |
| PCP4 | mu／nu汎関数・下界・スケール不変性 | PCP3、GAのSobolev | μのinfimumとν、尺度不変性・単調性、固定初期計量での有限時間τ範囲の下界。 | 定数試験関数、μとWを区別。 |
| PCP5 | 閉多様体の局所非崩壊 I：テスト関数と対数Sobolev | PCP4、RCG4/6 | 曲率上界球のcutoff・L²正規化、体積比小ならWが負に発散する評価。 | 勾配・entropy・体積比の尺度別評価。 |
| PCP6 | 局所非崩壊 II：局所化・曲率上界・背理法 | PCP5 | 有限時間閉フローのκ非崩壊を背理法で証明、空間曲率上界版と放物近傍版の仮定を区別。 | 下界不等式、初期計量と時間上限。 |
| PCP7 | L長さ・第一変分・L測地線 | PCP1、RFL2/3、RCG2 | L長さ・τ=0端点と再パラメータ化、変動計量の第一変分・Euler–Lagrange。 | Euclidでl=d²/(4τ)、端点項・曲線図。 |
| PCP8 | L長さの第二変分とreduced distance不等式 | PCP7、RCG3 | L第二変分・L-Jacobi場・cut locus、lの微分不等式とbarrier/distributionへの延長。 | 平坦lの勾配・Laplacian、非微分可能点。 |
| PCP9 | reduced volume単調性とrigidity | PCP8 | reduced volumeの密度とJacobian、微分不等式から単調性、積分境界・非コンパクト条件と等号。 | Gaussian積分1、時間の向き、lとfの差。 |
| PCP10 | point picking・parabolic rescaling・特異点極限 | PCP6/9、RFL10/13–14 | point picking・放物拡大、局所曲率上界・非崩壊・単射半径からpointed極限、ancient性の時間条件。 | 球・円柱の拡大と時間軸。 |
| PCP11 | 3次元kappa解の定義・pinching・非崩壊 | PCP10、RFL16 | 3次元κ解の完備・ancient・有界非負曲率・正スカラー・全尺度非崩壊、pinchingからの継承。 | 球・円柱、平坦除外。 |
| PCP12 | kappa解の曲率比較・Harnack・局所微分評価 | PCP11、RFL12/16 | 距離に応じた曲率比較・Harnack・局所微分評価の依存を原典で固定。 | ∇R/R^{3/2}と∂tR/R²の尺度不変性。 |
| PCP13 | 非コンパクトkappa解の漸近縮小解・体積比 | PCP9/11–12 | 遠い過去の基点選択・非崩壊・コンパクト性、等号から漸近shrinker、非コンパクトκ解の漸近体積比零。 | 円柱の体積成長、極限存在と一意性。 |
| PCP14 | kappa解の標準近傍：neck／cap／compact | PCP12–13、RFL15 | ε-neck・cap・compact近傍と曲率規格化・微分制御、分類/構造補題を分離し標準近傍の帰結。 | 円柱とcapの断面、ε-closeの条件。 |
| PCP15 | 標準近傍定理 I：反証列・blow-up極限 | PCP10–14 | 標準近傍定理の反証列・最初の悪点・point picking・κ極限の局所曲率制御、循環排除。 | 時間と曲率の台帳、極限との矛盾。 |
| PCP16 | 標準近傍定理 II：スケールと時間の一様性 | PCP15 | εとr(T)の量化、局所曲率比較・時間一様性、極限近傍から有限段への移送。 | 閾値表、点別rと一様r。 |
| PCP17 | 標準解・capモデルの構成と存続 | PCP14–16、RFL6/12 | 非コンパクト標準cap計量、回転対称性・曲率、標準解の存在・寿命・局所比較の入力。 | warped productの断面曲率、cap接合図。 |
| PCP18 | 手術パラメータ：epsilon、r、delta、hと切断曲率 | PCP16–17、RFL10 | ε,r,δ,h,Dの階層・cutoff curvature、δ-neck選択補題と尺度・時間依存。 | h≪r、h^{-2}とD h^{-2}。 |
| PCP19 | strong neckの同定・切断・cap貼付と曲率制御 | PCP18、M3T10 | strong δ-neckの時空間条件、切断・cap貼付・計量補間とpinching評価を原典補題で追う。 | 切断前後図、warped関数と曲率符号。 |
| PCP20 | 手術後の標準近傍と短時間局所制御 | PCP17/19 | 手術直後の標準近傍、標準解との比較、影響範囲の局所時空間評価。 | cap中心からの距離・時間尺度。 |
| PCP21 | 手術付き非崩壊定理：L曲線と手術障害 | PCP9/18–20 | admissible L曲線と手術境界、手術接近曲線のL下界、非崩壊の帰納。滑らかフローのWを無条件使用しない。 | 時空間図、回避曲線と閾値。 |
| PCP22 | 帰納的手術フロー存在：パラメータ選択と局所有限性 | PCP19–21、PCP15–16 | 手術フロー存在の帰納、区間別パラメータ選択・非循環性・局所有限性の論証。 | 区間ごとの依存図、量化順。 |
| PCP23 | 体積減少・discardされる成分・有限時間の手術数 | PCP22、M3T7/10 | 体積発展・手術で失う体積下界、有限時間区間でh下界を確保し手術数有限を導く。 | 体積不等式、h→0の危険。 |
| PCP24 | 極小曲面／minimax幅の定義と正値性 | PCP22、M3T11、VARの極小曲面 | 球面掃引族・非自明なπ3類、幅の定義と正値性、minimax存在・正則性の入力を固定。 | S³緯度球掃引、零幅の障害。 |
| PCP25 | 球面積の変分・Gauss–Bonnet・幅の微分不等式 | PCP24、RFL2/7 | 極小球の面積変分・Gauss方程式・Gauss–Bonnet、dA/dt≤−4π−R_min A/2。幅の上Dini導関数への移行と多重度。 | 丸いS³で係数、面積とenergyの差。 |
| PCP26 | 手術を跨ぐ幅の制御・掃引族の変形 | PCP19/24–25、M3T10 | 手術時の掃引族移送・cap内変形・面積/energy増分、消滅しない成分への非自明な掃引類の移送と幅上界を示す。Colding–Minicozziの幅ルートで使う手術仕様とPCP19の仕様の整合を原典で確認し、不足補題は独立して証明する。 | 首を跨ぐ球面族、手術前後の上界。 |
| PCP27 | 有限時間消滅：微分不等式の積分と位相条件 | PCP23/25–26 | R_min≥−3/(2(t+C))型評価、積分因子(t+C)^(-3/4)から有限時間矛盾。手術時補正・位相条件を確認。 | 積分発散とDini不等式の適用。 |
| PCP28 | 消滅した成分の位相分類・連結和復元 | PCP22–23/27、M3T7/10/12 | discard成分の位相分類・標準近傍の貼合せ、球面空間形・S²×S¹等の許容因子を向き付け条件下で列挙。 | neck-cap接続グラフ、連結和復元図。 |
| PCP29 | Poincaré予想の完全な論理鎖と依存監査 | PCP27–28、M3T12 | 閉単連結→手術→有限消滅→連結和→自由積→自明群の球面空間形を論証。 | RP³・S²×S¹・ホモロジー球面との区別。 |
| PCP30 | 幾何化の長時間側との区別・総合証明・典型的循環の排除 | PCP1–29 | 補助定理・引用・仮定・規格化・手術時刻を台帳で総点検、長時間幾何化の境界を明示。 | 欠落仮定を補う総合証明、別の消滅ルートとの比較。 |

## 2. 証明契約・依存

W単調性、非崩壊、L長さ・reduced volume、κ解・標準近傍、手術構成、幅不等式・有限時間消滅と位相結論の依存鎖を閉じる。標準近傍・手術存在・minimaxの核心を既知で省略しない。長時間幾何化は対象外。

解析部分はM3T全講を待たずに進める。PCP24–30ではM3T11–12等の完成を確認。消滅の幅ルートと最小円板ルートを混ぜない。

## 3. 文献と割付け

| 分野 | 標準書・公開講義・一次資料 | 採用方針 |
|---|---|---|
| Poincaré | [Morgan–Tian, Ricci Flow and the Poincaré Conjecture](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/)、[Kleiner–Lott, Notes on Perelman’s Papers](https://math.berkeley.edu/~lott/ricciflow/perelman)、[Bamler graduate course](https://math.berkeley.edu/~rbamler/rfclass.html) | 非崩壊→kappa解→標準近傍→手術→消滅。消滅はColding–Minicozziの幅ルートを主軸、Morgan–Tian第4部は最小円板ルートの比較（訂正も照合） |

既掲文献を講義単位の担当に割り当てる。公開目次・著者ページを基準にした設計であり、全証明を精査済みという意味ではない。PCP1–23の解析・手術はMorgan–Tianを主軸とする。PCP24–27の有限時間消滅は既存シラバスの球面掃引・幅に合わせ、[Colding–Minicozzi 2005](https://arxiv.org/abs/math/0308090)（JAMS 18, 561–569）と[2008](https://arxiv.org/abs/0707.0108)を主軸とする。閉単連結3多様体の各手術後成分も単連結となる位相補題（M3T10/12）を先に使い、非自明な掃引類の存続と手術時の幅の制御を別途証明する。滑らかな時間区間の幅不等式のみから手術付き消滅は結論しない。Morgan–Tian第4部の最小円板・曲線短縮によるルートは比較とし、引用する場合は[2015年の第19.2節訂正](https://arxiv.org/abs/1512.00699)も照合する。幅の証明と円板の証明を混ぜない。

| 担当 | 参照する箇所（実装時に版・節を固定） |
|---|---|
| RCG1–8 / RFL1–16 | Topping、Chow–Knopf、Chow–Lu–Ni：comparison、injectivity、convergence、evolution equations、maximum principles、derivative estimates |
| PCP1–16 / 17–23 / 24–30 | Morgan–Tian, [Ricci Flow and the Poincaré Conjecture](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/) 第1–2部の幾何・非崩壊・極限、第3部の手術、第4部の位相と別ルートの比較；消滅の主証明はColding–Minicozzi 2005/2008；[Kleiner–Lott](https://math.berkeley.edu/~lott/ricciflow/perelman) は比較用 |

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録する。章・manifest・公開目次・DAGの先行登録はしない。
