# DREAM THEATER 超越数論 II–IX：シャヌエル予想・周期・奇数ゼータ値 計画

構成確定日: 2026-12-15 JST
状態: 設計確定・未着手
系列予約ID: SCH（着手時に章ID衝突再確認）
講数: **全100講（SCH1–SCH100）**。TRN全14講は既存で別計上。

## 1. 中心問い・到達点

指数値、対数、周期、ゼータ特殊値の多項式関係はどこから生じ、どう排除できるか。古典超越数論、微分代数、周期と混合Hodge構造から、算術テンソル幾何を使う2026年12月版の証明研究へ進む。

Schanuel予想の複素版は、任意の有理一次独立な複素数 z_1,...,z_n について、z_iとexp(z_i)を合わせた体の有理数体上の超越次数がn以上とする主張。奇数ゼータ値の代数的独立性はこの予想単独からの直接の帰結とはしない。両者は周期の算術モノドロミーに関する共通基盤を利用する別の証明系列として学ぶ。MZVは全値が独立という主張ではなく、関係を考慮したHoffman基底とZagier次元を学ぶ。Mumford–Tate、Leopoldt、Gross–Kuz'min、p進Schanuel（弱版・完全版）も対象とする。

## 2. 依存・停止線

- TRN1–14のHermite–Lindemann・Lindemann–Weierstrass、NDA6のLiouville法は再証明しない。FLD/ANF・CA・AG・複素幾何・Hodge・CATB・ETO・IWAの実在する必要結果を使用する。特にANF7/9–14/19、IWA1–6/10–16、ETO2/5/8/9を候補とする。章の実装前に本文・knowledge.yamlで最小直接前提とstable anchorを照合し、不足する微分代数・Tannaka・混合Hodge・motivic MZVを使用前に導入する。
- SCH1–20（古典と周期基盤）はATGの研究結果を前提にしない。SCH21–40（周期の算術軌道・特殊化）は[ATG1–76](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_GEOMETRY_PLAN.md)の該当定理を使用。SCH41–48・49–56・57–64はこの基盤から分岐する。MTは先行するSchanuelやMZVの結論を暗黙に仮定しない。
- SCH65–80はANF/IWA、ATG1–32（特に二誤差・行列積・跡移送）、必要な周期基盤に接続する。SCH81–100はATG33–76とMON・弱p進の必要結果を使用。分岐部分を全講必修にしない。各講は前講の必要結果および上記外部前提を使用するが、厳密なDAGは着手時に確定する。
- Grothendieck周期予想の一般形、一般の混合モチーフの全理論、全L特殊値の代数的独立性、Ax–Schanuelの全一般化、Bakerの定量定数の全最適化、実指数体の決定手続きの全証明は停止線外。関連主張は適用する条件を明示する。
- 原論文の主張、Lean comparatorの正確な定理文、第三者のkernel検査、自然言語証明の独立査読、出版を分離する。形式化で認証された具体的な定理を周辺論文の全主張まで拡張しない。

## 3. 講義構成

### I 古典超越数論からSchanuelへ（標準理論）（SCH1–SCH12）

| ID | 中心問い・証明責務 |
|---|---|
| SCH1 | 超越次数・代数的独立性：係数体拡大、有限集合による判定と反例（TRN14） |
| SCH2 | 指数関数と対数の多価性：有理線形独立性、対数の枝、Lindemann–Weierstrassの射程 |
| SCH3 | Gel’fond–Schneider定理：補助関数の構成、零点と高さの評価の準備 |
| SCH4 | Gel’fond–Schneider定理の証明：外挿、非零性、整数下界と解析上界 |
| SCH5 | Bakerの対数一次形式：線形独立性と代数的係数、補助関数と微分演算子 |
| SCH6 | Bakerの定理の核心：零点評価と外挿、非零一次形式の結論（定量版の条件を区別） |
| SCH7 | Schanuelの定式化と特殊例：eとπ、e^e、複素対数、四指数の帰結を条件付きで導く |
| SCH8 | 六指数定理と四指数予想：行列rank、対数の枝、既知の定理と主張の境界 |
| SCH9 | Kähler微分と導分：超越基底・微分のrank・代数拡大への延長 |
| SCH10 | 微分体と指数微分方程式：定数体、閉形式・対数微分・留数 |
| SCH11 | Ax–Schanuelの微分体版：定数体上の独立性と微分rank、主要証明の再構成 |
| SCH12 | 関数版から数値版への障壁：特殊化と等号、実指数体の決定可能性の条件を照合 |

### II 周期・混合Hodge・多重ゼータの標準基盤（SCH13–SCH20）

| ID | 中心問い・証明責務 |
|---|---|
| SCH13 | Betti/de Rham比較：積分対、周期行列、基底変換（AG・複素幾何の既習結果） |
| SCH14 | 相対コホモロジーと経路積分：境界、対数、Tate周期、楕円曲線の周期 |
| SCH15 | 純粋・混合Hodge構造：重みとHodgeフィルトレーション、拡大の具体例 |
| SCH16 | 変動Hodge構造・Gauss–Manin接続：モノドロミー、特異点、制限と退化 |
| SCH17 | Tannaka双対性・比較torsor・周期予想：テンソル関係、群作用、次元の意味 |
| SCH18 | 多重ゼータ値と反復積分：収束条件、shuffle/stuffle、低重みの恒等式 |
| SCH19 | Apéryのζ(3)無理性：漸化式・整数性・誤差、Ball–Rivoal型結果との違い |
| SCH20 | 混合Tateモチーフとmotivic MZV：BrownのHoffman生成/基底定理、周期写像の単射性の未解決部分 |

### III 周期のモノドロミーと算術軌道（MON §1–14）（SCH21–SCH40）

| ID | 中心問い・証明責務 |
|---|---|
| SCH21 | 主定理の対象：滑らかな準射影多様体・相対周期・2進モノドロミー群と比較定理 |
| SCH22 | fixed line testと算術軌道：周期行列の多項式関係を軌道上に延長する条件 |
| SCH23 | 独立座標と代数的枝：指定点近傍の構成・近似の二尺度 |
| SCH24 | polydisk一様下界と算術交叉：高さテストに共通点を選ぶ |
| SCH25 | 小高さへの質量集中とsheetの選別：測度・数え上げ・高さ |
| SCH26 | Kummer平行移動の指数：根の塔、Galois作用、有限指数の評価 |
| SCH27 | 二尺度での算術return：一つの被覆の二sheet |
| SCH28 | 指定輸送を持つ共役点：return補題の仮定と結論 |
| SCH29 | 格子上の二フィルトレーション：有限群・剰余・サイズとflag state |
| SCH30 | 共役点の横断旗の比較：ATG33–76の適用条件 |
| SCH31 | 算術軌道spanの有理性と指数：格子・群作用の照合 |
| SCH32 | 平均消滅次数：零点・次数・周期関係からの評価 |
| SCH33 | cuspの混合コホモロジーと超平面切断：自己準同型の検出 |
| SCH34 | 微分演算子と生成定理：比較定理を円板上の特殊化へ還元 |
| SCH35 | 二旗の尺度分離：grid分割・計算規則・混合構造の抽出 |
| SCH36 | 横断旗の補間と極限フィルトレーション：測地線補間から剰余を回復 |
| SCH37 | 境界の算術準備：級数の高さ・連続性・円板有界性・seed較正 |
| SCH38 | Fourier windowによる中心の回復：二円上の条件付けと対数体積 |
| SCH39 | 二素点のFourier window比較：共通入力・算術テンソル・集中 |
| SCH40 | 同時特殊化と主定理：測定の指定、埋込み・位相選択、軌道次元と非CM楕円曲線の周期 |

### IV 複素Schanuel予想の証明研究（SC §1–7）（SCH41–SCH48）

| ID | 中心問い・証明責務 |
|---|---|
| SCH41 | 指数グラフ上の微分独立性：dz−d(exp z)/exp z、rankと目標の比較 |
| SCH42 | 留数論証とアフィン群：群の作用・微分のrank |
| SCH43 | loopとmarked path：周期と端点のKummer作用 |
| SCH44 | 多項式上の平行移動・fixed line test：代数的端点の場合を導く |
| SCH45 | 枝の算術モノドロミー群への像：fine/coarse sheetと近似関係 |
| SCH46 | 部分群と像のgermの交叉：jetと消滅次数フィルトレーション |
| SCH47 | 平均消滅次数の算術上界：横断旗と共役点、次元の不等式 |
| SCH48 | 元の点での部分群包含と主定理：Schanuelの結論、e・π・四指数・対数、Leanとの照合 |

### V 奇数ゼータ値と多重ゼータ値（MZV §1–5・付録）（SCH49–SCH56）

| ID | 中心問い・証明責務 |
|---|---|
| SCH49 | 多重ゼータの比較torsor：周期行列係数としての表示とπのTate因子 |
| SCH50 | 通常端点と接端点：経路を滑らかなアフィンコホモロジーに実現 |
| SCH51 | 相対コホモロジー・境界のsuspension：異なる端点と実現の整合 |
| SCH52 | 有限係数のcochain diagramとp進化：Betti/étaleテンソル比較 |
| SCH53 | 拡大類と冪単根基：2進実現が拡大を検出する条件 |
| SCH54 | 拡大類から2進Galois像の稠密性へ：生成と群作用 |
| SCH55 | 周期写像の単射性：MONの軌道定理と仮定を照合 |
| SCH56 | πと奇数ζ値の同時代数的独立性、Hoffman基底・Zagier次元公式、重み間の関係とLean照合 |

### VI Mumford–Tate予想・1モチーフ（MT §1–5）（SCH57–SCH64）

| ID | 中心問い・証明責務 |
|---|---|
| SCH57 | アーベル多様体のHodgeテンソル・Mumford–Tate群・ℓ進モノドロミー群の定義とCM例 |
| SCH58 | 自己準同型の基底のGalois軌道：軌道spanから群を回復 |
| SCH59 | normalizer criterion：正規性から全素数での等号への還元 |
| SCH60 | Hecke点とlevel構造：共役、Hodge円による分離、isogeny次数の上界 |
| SCH61 | Hodge円の変動と面積・cuspでの切断・エネルギーの指数減衰 |
| SCH62 | 重複度上界とjetの同時補間：次数・点数・高さ |
| SCH63 | 補間行列式：局所Taylor評価、共役点、積公式、isotropy条件の除去 |
| SCH64 | 主定理とTate類・周期・整数Galois像、1モチーフの重みと特殊化：主張の範囲と証拠台帳 |

### VII 弱いp進Schanuelとレギュレータ（LG §1–16）（SCH65–SCH80）

| ID | 中心問い・証明責務 |
|---|---|
| SCH65 | p進指数・対数の定義域と核：p=2の違い、ANF/IWAを再利用 |
| SCH66 | 弱いp進Schanuelの定式化：代数的端点と一般のp進指数の違い |
| SCH67 | 単数とp単数の対数写像：Leopoldt、Gross–Kuz’minをrankで定式化 |
| SCH68 | 除法点のGalois作用、Taylor変数、Vandermondeと制限 |
| SCH69 | 二つの補間評価への還元：代数的独立性と独立性測度 |
| SCH70 | 行列積でbinary wordをコピー：複素・有限素点の算術障壁 |
| SCH71 | 反復block行列積の幾何費用：routingと傾き・切片、二誤差下界 |
| SCH72 | 跡で局所モデルを結合：乗数、複素素点の分離、丸め |
| SCH73 | 指標操作の代数行列化：jet基底、補間変数との結合と周波数移動 |
| SCH74 | Fourier labelの桁：巡回平行移動、混合差分、近似とrank評価 |
| SCH75 | 有理部分空間への制限と反復block：coset・局在化・誤差・組立て |
| SCH76 | Kummer理論で指標基底を構成：小値・節点分離・共役と平均化 |
| SCH77 | p上の素点での補間：微分方向の修正、根の分離、局所近似、高さ |
| SCH78 | 二補間評価の合成と弱い定理：対数の多項式関係、四指数・行列係数 |
| SCH79 | Leopoldt/Gross–Kuz’minの導出：行列式の特殊化・単数rank・Gross零点位数 |
| SCH80 | 強いLeopoldtと部分体レギュレータ：余因子・小行列式・Artin L関数、条件と主張の区別 |

### VIII 完全版p進Schanuel（PS §1–14・総合監査）（SCH81–SCH100）

| ID | 中心問い・証明責務 |
|---|---|
| SCH81 | p進指数グラフと主定理：収束円板、超越次数、等号と固定多様体上の次元 |
| SCH82 | 有理部分空間・閉形式・微分rankの最小化：単純零点と完備拡大 |
| SCH83 | 等号と指数導分：補助座標・陰関数の体・固定多様体の有理平面 |
| SCH84 | 最小関係での一様接触：超曲面・交叉jetの上界 |
| SCH85 | 長さと方程式系：共通点とarcのjet・同時実現への還元 |
| SCH86 | arcでの除法、核と定数項、短い桁区間上の補間 |
| SCH87 | 代数的近似：独立座標・解析切断、Gaussノルム下界と垂直因子 |
| SCH88 | sheet上の共役の数え上げ、Kummer平行移動、埋込みと評価grid |
| SCH89 | 有限素点での解空間の測定：局所汎関数、格子表示の距離と温度 |
| SCH90 | support・anchor・商・shear・完全列：長さの計算と特殊化 |
| SCH91 | 二素点の解長比較：半径、行列、対数体積の一致と係数回復 |
| SCH92 | 増分・距離への変換と同時選択：極限と特殊化 |
| SCH93 | 二尺度のmarkerとflag、Tate直線とpolylog拡大、Taylor輸送 |
| SCH94 | 有限register上の算術frame：根の平均、分母消去、許容置換・特殊化の正確性 |
| SCH95 | 有理係数級数：桁補間、複素中心・有限素点、原点除法 |
| SCH96 | polylogによるTaylor係数指定と補助対数による分母制御 |
| SCH97 | 同時実現定理：展開中心、通常列のrank、二つのTaylor方程式、共通入力 |
| SCH98 | 素点2でのbase-fiveラベル：二素点Fourier変換、制御・有限band、二向きgrid |
| SCH99 | 同時実現のパラメータ選択：指数範囲・誤差・埋込み・位相、主定理へ閉じる |
| SCH100 | family 382総合検証：複素/弱p進/完全p進、周期・MZV・MTの依存、statement・公理・kernel・未確認範囲 |

## 4. 文献設計

出版社の公開概要・目次、公開講義資料および原論文のソース章節を比較して構成を確定。未閲覧の有料本文や全証明の検算は未実施。

| 標準書・先行資料 | 採用範囲 |
|---|---|
| A. Baker, [Transcendental Number Theory](https://doi.org/10.1017/CBO9780511565977) | 対数一次形式、超越論の歴史・方法、代数的独立性 |
| M. Ram Murty / P. Rath, [Transcendental Numbers](https://link.springer.com/book/10.1007/978-1-4939-0832-5) | Gel'fond–Schneider、Baker、Schanuel、周期とMZVの橋 |
| M. Waldschmidt, [Transcendence of periods: the state of the art](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/TranscendencePeriods.pdf) | 既知結果と古典予想の位置、特殊値の独立性 |
| J. Ax, [On Schanuel's conjectures](https://annals.math.princeton.edu/1971/93-2/p03) | 微分体上の定理と数値版の区別 |
| Huber–Müller-Stach, [Periods and Nori Motives](https://link.springer.com/book/10.1007/978-3-319-50926-6) | Betti/de Rham、比較同型、周期予想とMZV例 |
| Peters–Steenbrink, [Mixed Hodge Structures](https://link.springer.com/book/10.1007/978-3-540-77017-6) | 重み・Hodgeフィルトレーションと退化 |
| J. Zhao, [Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values](https://digitalcommons.georgiasouthern.edu/math-sci-facpubs/339/) | 反復積分・MZV・関係式 |
| F. Brown, [Mixed Tate motives over Z](https://annals.math.princeton.edu/2012/175-2/p10) | motivic Hoffman基底と数値MZVの生成を独立性から分ける |
| Bombieri–Gubler, [Heights in Diophantine Geometry](https://doi.org/10.1017/CBO9780511542879) | 高さ・積公式と算術近似 |

一次資料（OpenAI, 2026-12-11版、参照先は版のディレクトリ。実装時にcommit固定）：
- MON = [Monodromy and algebraic relations among periods](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)
- SC = [Schanuel's conjecture](https://github.com/openai/math/tree/main/preprints/Schanuels-conjecture-December-11-2026)
- MZV = [Algebraic independence of odd zeta values](https://github.com/openai/math/tree/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026)
- MT = [The Mumford–Tate conjecture for abelian varieties](https://github.com/openai/math/tree/main/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026)
- LG = [The conjectures of Leopoldt and Gross–Kuz'min](https://github.com/openai/math/tree/main/preprints/The-conjectures-of-Leopoldt-and-Gross-Kuzmin-December-11-2026)
- PS = [The p-adic Schanuel conjecture](https://github.com/openai/math/tree/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026)
- ATG側の2編を合わせてfamily 382の8編。[Leanの形式化範囲とcomparator一覧](https://github.com/openai/math/blob/main/lean/docs/382.md)、[Sutherlandの外部検査（複素）](https://math.mit.edu/~drew/schanuel/)、[同（p進・ゼータ値・周期）](https://math.mit.edu/~drew/leopoldt/)を参照。2026-12-12の外部検査結果を起点に、着手時に個別定理の検証状態を再取得。全編の人間による独立査読済みとはしない。

## 5. 証明・完成ゲート

- [ ] 初回実装時にplans_progressへ移動し、SCH1–100をmanifestへ登録。未執筆章を公開しない。
- [ ] 原典の主要定理・補題を章ごとに台帳化し、証明を全件棚卸し。特にMONの同時特殊化、MZVの数値周期写像、MTの正規化群判定、LGの二補間評価、PSの同時実現を中間計算まで閉じる。未確認の補題を無条件定理として通さず、自然言語の欠落は対応Leanを追うか残責務として明記する。
- [ ] 既知の結果から条件付き帰結を演習で導く。例：z=(1,iπ)でexp(iπ)=-1を使いeとπの独立性；ζ(2)=π²/6と奇数ζの対比；低重みのshuffle/stuffleとHoffman語の数え上げ；局所単数のlogとregulator。数値探索は証明と区別。
- [ ] 各講で主要定義の導入順・具体例・反例・使用箇所リンク、原則A4/B3/C1以上と詳細解答。区分Cの全件再計算と別観点再読、数学的証拠の記録を実施。
- [ ] comparatorの対象定理、定義、statement matching、axioms、kernelの外部検査、専門家による自然言語査読を別欄で管理。対象外の論文結果に形式認証を付けない。自身のLean再ビルドは未実施。
- [ ] chapter/knowledge/DAG・索引・KaTeX・CI・公開導線・ATG/SCH横断依存の照合をすべて完了後にplan_doneへ移す。講数100は確定設計であり、証明責務の発見時は理由付き改訂で増補可。
