# DREAM THEATER 算術テンソル幾何 I–XI 計画

構成確定日: 2026-12-15 JST
状態: 実装進行中（ATG1–22、次はATG23）
系列ID: ATG（[系列manifest](../dream-theater-series/ATG.yaml)）
講数: **全76講（ATG1–ATG76）**

## 1. 中心問い・到達点

テンソルネットワークの幾何的な情報輸送コストが、代数的数の共役・有限素点での近似を同時に制約するのはなぜか。通常のテンソルrankと幾何的スペクトル汎関数から、二種類の誤差に頑健な下界、跡による数体間の移送、アデール比較、Hodgeフィルトレーションの同時測定へ進む。

計算モデルの定理は既存TSP/VNP/MMX/FFTが所有する。ここではその共通機構と算術への移送を明示し、別の計算量モデル、P vs NP、任意の数体の無条件の比較に主張を拡大しない。12月版の新理論を標準書の既成定理と混同しない。算術テンソル幾何は tensor triangular geometry や物理的テンソル解析の別名ではない。

## 2. 直接依存と責務分担

- TSP4–6/9–16、MMX8–10、VNP2–7、FFT7–13の必要箇所を使用。TSPのrestriction・スペクトル双対性、MMXのEuclid幾何とFFTの頑健性を重複証明しない。MMX11–14の圧縮、VNP16–20のネットワーク、FFT14–19の精度技法はIII部の比較参照。計算量各系列の全講は必修でない。
- ANF2/5/9–12/19の跡・格子・付値・アデール、TRN1–2の整数性、NDAの近似、AG・複素幾何・Hodge理論・CA・FOU・FA・NPCGの必要結果を再利用。高さ・格子の新しい比較はATGが担当。Hodgeフィルトレーションの標準定義・Kähler幾何は既存正本を優先し、不足する変動・混合構造は必要な講で定義例と補題を補う。
- ATG1–32は計算複雑性側の基盤と算術移送。ATG33–76は後続の周期モノドロミーのためのアデール比較。ATGはSCHの結果を前提にしない。SCHの標準超越数論部分はATGと並行履修できる。
- 各講は前講の必要結果に加え該当する外部前提を使用する。厳密な最小prerequisiteとstable anchorは実装前に本文・knowledge.yamlで照合し、未実装の外部依存を発見したら先に解消する。系列IDのみを章IDとして登録しない。

### ERH・Artin正則性・後続一般理論への選択履修（2026-12-19）

- [ERH60講](../plans/DREAM_THEATER_EXTENDED_RIEMANN_HYPOTHESIS_OPENAI_PLAN.md)は12/12公開のfamily 384を所有する。ATG1–4（配置・幾何汎関数）、ATG7–29の必要な二誤差・移送定理、ATG31のcut公式、ATG33–40のアデール比較を選択使用。ATG40ではAC A.1(1)–(3)の総虚体・局所次数の重み・局所汎関数の分布・全λ>0で共通Hを選ぶ量化を閉じる。ERH16–17が任意数体への拡張・剰余体への降下、ERH24がATG31の適用を担当する。P/U/L、Frobeniusの過剰、Dwork合同、圧力・桁回路のERH固有の適用をATGに持ち込まない。
- [ATX48講](../plans/DREAM_THEATER_ARITHMETIC_TENSOR_SPECTRAL_HEIGHT_EXTENSION_PLAN.md)は12/14公開の同時アデール比較と絶対スペクトル高さの一般理論を所有。ATG1–40の必要結果およびDIOGのWitt/算術jet基盤を使用し、ATG41–76と並行履修できる。12/11版のERHには後発ATXを一律必修にしない。ATGの講数・章ID・進捗は変更しない。
- [AHL24講](../plans/DREAM_THEATER_ARTIN_HOLOMORPHY_FROBENIUS_CORRELATIONS_PLAN.md)はFrobenius相関の区間不等式とArtin正則性の証明への適用を所有。ATXの濾過jet体積比較を使用し、ATG41–76/SCHを必修にしない。ATGはERH/AHL/ATXの結果を前提にせず、既存ABC/VJT/SCHの直接依存を無断で増やさない。定理の重複候補は着手時に原稿の仮定・結論を照合し、先行canonical結果への参照で解決する。

## 3. 講義構成

### I 基盤と計算複雑性からの橋（標準理論／ATG §1–4）（ATG1–ATG6）

| ID | 中心問い・証明責務 |
|---|---|
| ATG1 | 多partyテンソルと共有添字：TSP4–6の局所写像でwireと対角を区別し、3頂点例を計算 |
| ATG2 | 平面配置と幾何費用：MMX8–10の半周長・平均幅・正規化を再利用し、三角形と退化配置を比較 |
| ATG3 | スペクトル汎関数の互換性：TSP11–12、MMX9のスケールと自明因子の追加・削除を照合 |
| ATG4 | 幾何的価格と計算量：VNP2–7・MMX8–10・FFT7–13の入力と下界の対象を対比し、算術モデルとの差を確認 |
| ATG5 | 数体の高さ・積公式：ANF2/5/9–12/19を使い、局所次数と分母の寄与を有理数・二次体で計算 |
| ATG6 | 局所近似と跡：dyadic有理数・付値・合同・Euclidノルムの異なる誤差を例示し、跡で同時誤差が生じる理由を導く |

### II 二種類の誤差の下でのスペクトル幾何（ATG §2–8）（ATG7–ATG16）

| ID | 中心問い・証明責務 |
|---|---|
| ATG7 | 二誤差rank下界：flatteningの小行列式の非零合同と整数下界 |
| ATG8 | 特異値による上界とrank安定性：相対誤差、閾値、分母の台帳 |
| ATG9 | modular比較の定義：dyadic近似・精度の尺度・漸近順序のwell-defined性 |
| ATG10 | modularスペクトル点：通常のスペクトル点への制限・和と積・正規化 |
| ATG11 | 測地線延長とEuclid flat：距離テストへの還元と有限配置の選択 |
| ATG12 | wire置換の別々の精度評価：ノルム誤差と合同誤差の合成 |
| ATG13 | 高精度の共有添字下界：コピーとwire costの比較・量化順序 |
| ATG14 | 境界からの下界回復：添字移動、遠方の復号、境界データの保持 |
| ATG15 | 共有添字積の二誤差定理：wireテストと相関・同時テストの評価 |
| ATG16 | 跡に使う二誤差定理：subexponential項数、精度と分母の比、例外条件の照合 |

### III modular flatの存在証明（ATG §9–15）（ATG17–ATG26）

| ID | 中心問い・証明責務 |
|---|---|
| ATG17 | flat次元の帰納と計算の複製：帰納仮定と出力の区別 |
| ATG18 | 置換時の精度伝播：局所置換を積にしたときの誤差・分母上界 |
| ATG19 | 内部wireの圧縮：指定精度とエネルギーの減少 |
| ATG20 | 開区間を保つ再梱包と負荷半減：エネルギーの一様減少・誤差評価 |
| ATG21 | 有界タスクへの分割とレコードの照合・整列：サイズ・精度台帳 |
| ATG22 | 正確な置換呼出しへの還元：local distance testの契約 |
| ATG23 | タグ付き置換のrouting：wire長、切断した和、項分類 |
| ATG24 | データ輸送の正しさと反復圧縮：回数・誤差の累積を評価 |
| ATG25 | controllerとpin区間：入力・rail・加速縮約の整合 |
| ATG26 | 元の因子上の実行と帰納閉包：flat存在からII部の条件を消去 |

### IV 数体間移送と付録（ATG §16–17・付録）（ATG27–ATG32）

| ID | 中心問い・証明責務 |
|---|---|
| ATG27 | 多項式証明書とdyadic近似・跡乗数：非零性と分母を追跡 |
| ATG28 | Archimedes移送：共役の寄与を制御して比較不等式を導く |
| ATG29 | 有限素点移送：パラメータ多様体の枝・補間・合同の同時制御 |
| ATG30 | 行列積の多項式証明書：回路・重み付きrouting・退化による正しい遷移の選択 |
| ATG31 | 可換codeテンソル：Gaussian cut公式・押出しと射影順序 |
| ATG32 | 得点付き外積：列の劣モジュラ性・rank-oneのlogistic則・基底最大値の回復 |

### V アデール比較（AC A.1–A.10）（ATG33–ATG40）

| ID | 中心問い・証明責務 |
|---|---|
| ATG33 | 局所汎関数とテンソル積不等式：スカラー積公式への還元 |
| ATG34 | 有界blockでのスペクトル比較：規格化した局所差の定義 |
| ATG35 | 高さ評価と平方上の増幅：次数・誤差・高さのスケール |
| ATG36 | 保持点上の比較と写像のlift：不要因子の除去条件 |
| ATG37 | 跡を取る比較：ATGの移送定理の仮定・係数の照合 |
| ATG38 | 局所汎関数の包絡：積不等式と共有ラベルの評価 |
| ATG39 | 連続性・定常性・多重劣調和性：適用する解析定理を明示 |
| ATG40 | Frobeniusノルムと橋不等式：totally imaginaryの仮定、局所重みと主定理 |

### VI テンソル表示の距離（AC B.1–B.10）（ATG41–ATG46）

| ID | 中心問い・証明責務 |
|---|---|
| ATG41 | 正規化対数体積と線形表示：格子・付値・体積の計算例 |
| ATG42 | 格子表示間の距離と非正曲率：距離公理、測地線、双対性 |
| ATG43 | 小さい格子とテンソル積：格子の規格化・双対・積の評価 |
| ATG44 | 一つのregisterで二つのフィルトレーションを表示：交叉次元と区間 |
| ATG45 | 低温極限のGaussian則・mask表現：wireとapartmentの具体計算 |
| ATG46 | 局所汎関数との比較とthermal/cold距離の一致：上下界を閉じる |

### VII 複素補間と輸送エネルギー（AC C.1–C.12）（ATG47–ATG52）

| ID | 中心問い・証明責務 |
|---|---|
| ATG47 | 有理型切断と輸送エネルギー：正則族・arrayの定義と例 |
| ATG48 | 穴のある曲面の境界条件：円板補間と比較原理 |
| ATG49 | 境界円の第一変分と内在的エネルギー：変分・境界項を計算 |
| ATG50 | 閉曲面への移行・貼合せ・反射公式：境界条件を照合 |
| ATG51 | 曲面の安定性と小円板の熱流：近似誤差と不等式 |
| ATG52 | 軌道のエネルギー密度と有理型輸送上界：局所から大域へ |

### VIII 有限測定と実基底変換（AC D/E）（ATG53–ATG60）

| ID | 中心問い・証明責務 |
|---|---|
| ATG53 | 有限群上の測定：安定化、積のテスト、anchor lineの読み取り |
| ATG54 | エントロピーと矢印：温度・shear変位の評価 |
| ATG55 | 積への射影、部分群と商：測定値の保存・変化 |
| ATG56 | 巨視的順序・格子・区間・clippingと純粋性：極限の契約 |
| ATG57 | binary registerの桁と局在化：読み取りから状態を構成 |
| ATG58 | 置換極限による線形作用：grading・slicingと片側評価 |
| ATG59 | defect・回転対称性・Maxwell状態：構成と検証 |
| ATG60 | 巨視的順序と有限制限・輸送エネルギーと整数モノドロミー |

### IX 楕円曲線の二つのHodge直線（AC F.1–F.14）（ATG61–ATG67）

| ID | 中心問い・証明責務 |
|---|---|
| ATG61 | Hodge構造・楕円曲線の二直線：既存複素幾何を照合、正則gateと変位 |
| ATG62 | 温度間の小行列成分の伝送・対角位相の変位上界 |
| ATG63 | 二つの巡回registerの交差と位相テストの下界 |
| ATG64 | 正則円板による達成・回転平均：上下界の一致と仮定 |
| ATG65 | 共役activationのmeet/join：格子演算の具体例 |
| ATG66 | 楕円関数・thetaとcuspのエネルギー：関数の規格化・knot測定 |
| ATG67 | 古典registerへの降下と読み取り・固定モジュラー曲線の熱比較 |

### X 一般Hodgeフィルトレーション（AC G.1–G.10）（ATG68–ATG72）

| ID | 中心問い・証明責務 |
|---|---|
| ATG68 | 隣接Hodge成分と楕円エネルギー：二節点の比較 |
| ATG69 | 対角対の第一変分とsweeping：長さ保存 |
| ATG70 | clamping・双曲熱流・双方向延長：横断性の条件 |
| ATG71 | 逆の複素向き・有限bandのgrid：解像度と誤差 |
| ATG72 | Hodge構造の変動の係数体・二つの旗を分離して読む：比較に渡す条件 |

### XI 算術輸送と横断検証（AC H.1–H.10）（ATG73–ATG76）

| ID | 中心問い・証明責務 |
|---|---|
| ATG73 | 二組の埋込み・有限温度の再中心化・swap実験：Cauchy輸送の較正 |
| ATG74 | rank-two輸送・blockサイズ・同一loopの選択：選択の量化順序 |
| ATG75 | 行列級数の高さ、annulusでの下界伝播、正規化対数体積の比較 |
| ATG76 | 埋込み・位相の同時選択定理：全仮定、証明依存、SCHへのインターフェースと検証台帳 |

## 4. 文献設計

標準書は既存講義の重複を避けるための範囲と順序の基準、一次資料は新理論の証明の正本候補。出版社の公開概要・目次、公開ソースの章節を照合した。未閲覧の有料本文・原論文の全証明を検算済みとはしない。

| 文献 | 採用範囲 |
|---|---|
| Landsberg, [Tensors: Geometry and Applications](https://doi.org/10.1090/gsm/128), Geometry and Complexity Theory | rank、secant、軌道、複雑性。TSP/MMXの再利用範囲を設定 |
| Bürgisser–Clausen–Shokrollahi, [Algebraic Complexity Theory](https://link.springer.com/book/10.1007/978-3-662-03338-8) | 双線形計算・算術モデルの停止線 |
| Wigderson–Zuiddam, [Asymptotic spectra](https://doi.org/10.1090/bull/1880) | 通常スペクトルとmodular比較の区別 |
| Bombieri–Gubler, [Heights in Diophantine Geometry](https://doi.org/10.1017/CBO9780511542879) | 局所次数・高さ・積公式・近似の標準基盤 |
| Peters–Steenbrink, [Mixed Hodge Structures](https://link.springer.com/book/10.1007/978-3-540-77017-6) | フィルトレーション・変動・退化の定義 |
| Huber–Müller-Stach, [Periods and Nori Motives](https://link.springer.com/book/10.1007/978-3-319-50926-6) | 比較同型・周期への出口 |

一次資料（2026-12-11版のディレクトリ、本文の日付は別途記録する）：
- [Euclidean geometry in the asymptotic spectrum of tensors, 11月24日版](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)（既存MMX9–10）
- ATG = [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)：I–IV部、付録。原文の本文日付12月9日。
- AC = [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026)：A–H。
- [family 382の形式化範囲](https://github.com/openai/math/blob/main/lean/docs/382.md) と [研究履歴](https://github.com/openai/math/blob/main/history.md)。後続の[SCH計画](../plans/DREAM_THEATER_SCHANUEL_PERIODS_TRANSCENDENCE_PLAN.md)に周期応用を委ねる。

## 5. 完成・検証条件

- [x] 初回実装時にplans_progressへ移動し、ATG1–76をmanifestに登録。未実装章の目次先行登録なし。
- [ ] 原論文・Leanの版をcommit SHAで固定し、各節の主要定理・補題・使用箇所・仮定・証明責務を章別に台帳化。二誤差の絶対/相対精度、分母、複製数、項数、極限の順序を全て追う。未解決の証明責務は明示し、後続の無条件定理にしない。
- [ ] 具体例（2点/3点共有、dyadic行列のminor、二次体の跡、格子、楕円曲線の二直線）を手で検算。小規模数値実験は証明の代替にしない。
- [ ] 各講で導入順・直接例・核心証明・既習定理の実使用箇所リンク、原則A4/B3/C1以上と全詳細解答。区分Cの全件再計算と別観点再読を記録。
- [ ] comparatorの主張・公理依存・kernel検証・自然言語証明・第三者審査を区別。形式化範囲を超えて合格としない。自身では再ビルド未実施。
- [ ] chapter/knowledge/DAG・索引・KaTeX・CI・公開導線・ATG/SCHの依存照合を完了し、初めてplan_doneへ移す。76講は現行確定数で、証明責務の追加が必要なら理由付き計画改訂で増補する。


## 6. 章別責務台帳

- 固定資料: [ATG §1.1–1.2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)（2026-12-09本文、commit d8a83e95f2784780115951f4e26343f0de305676）。
- ATG1: 共有添字の積、地点別基底、中央の一致選択と切断階数を再計算。TSP4–6・15、MMX8の定義を使用。
- ATG2: 半周長、Gaussian平均幅の平面計算、既存MMX9の平坦空間公式と価格の演算則から厳密制限の必要条件を導出。原稿Theorem 1.1の存在部分を参照し、二誤差部分はATG7以降の責務とする。
- ATG3: Theorem 1.1前半の地点追加時の正規化変換、全系上限、通常の和の項数上界とCorollary 1.2の厳密比較部分。二誤差部分は扱わない。TSP11–12、MMX8–9を再利用。
- ATG4: §1.2の等切断階数例（対角とlittle Coppersmith–Winograd型）、平面での行列積価格、VNP2–7の被覆回路モデル、FFT7–13の四脚価格から回路下界への接続。算術誤差・分母との区別を明示。
- ATG5: ANF19の積公式を局所次数付き規格化に変換し、有理数・実二次体・虚二次体の高さ、演算則と共通分母を計算。標準高さと原稿の二進高さは区別。
- ATG6: 原稿 §1.3 の跡の符号と §5.1 の二進高さ、合同格子とEuclidノルム、非零格子差の下界、乗数と複素共役の寄与を再構成。§2のrank下界・§16の乗数の存在は後続の責務。
- ATG7: 原稿 §2 の単位行列ブロックへの局所化と行多重線形性による非零小行列式の整除下界を証明。
- ATG8: 原稿 §2 の核次元評価、特異値の積による小行列式上界、二誤差切断階数定理を証明し、正の下界の閾値と分母指数を検算。
- ATG9: 原稿 §5.1 の modular 比較の定義、写像の二誤差伝播、丸め・推移律・代表独立性、一般切断階数の単調性（奇数分母での還元と特異値積）を証明。
- ATG10: 原稿 §5.1 の直和・積・地点操作、Strassen前順序、modularスペクトル点と閉性、補助コピーを吸収する双対性、偶数底から二進への移行を証明。TSP10–12を再利用。
- ATG11: 原稿 §5.2 の線分挿入（有限テストの冪増幅、直和による比較、整数縮約と小さい添字束のwire伝送）、完備測地的CAT(0)拡張、立方体頂点からの等長延長、超極限による有限距離テストと直線の存在を証明。全次元の存在を仮定した合同不変価格の選択ではMMX10の構成とmodular単調性の保存を照合。全次元の存在定理は後続の責務。
- ATG12: 原稿 §5.3 のwire置換テンプレート（ブロック化・符号付き二進桁展開・精度に依存しない補正項数）、幅別の低誤差の絶対値評価と高誤差の整除性評価を証明。
- ATG13: 原稿 §6 の端点上のスペクトル上界、部分列から固定ブロック・分母選択子を通じたmodular比較、高精度の共有添字下界を証明。通常体上の平坦価格系の存在と全体上の価格量の導入は後続の適用時に照合する。
- ATG14: 原稿 §7 の一様価格上界、Euclid有限配置の非拡大延長、境界flux、整数添字移動・一致ラベルの整数複製と遠方復号による高精度下界を証明。
- ATG15: 原稿 §8 のwire検査、境界回路の符号付き置換、二誤差選別・エントロピー費用、相関下界と同時平均を証明。通常体の平坦価格系の存在は前講の境界下界とwire検査から導出。
- ATG16: 原稿 §1.3、§8末尾の形状版、コピー当たりの下界、subexponentialな項数の費用、対向座標wireの分母障壁を証明。跡の乗数と各素点の補正構成はATG27以降、modular平坦空間の全次元存在はATG17–26の責務。
- ATG17: 原稿 §9–9.1 の次元帰納の矛盾条件、三価プログラムの補助検査、複製尺度・XOR接続、履歴検証、条件付きサイズ反復を導出。加速定理の構成と等号の抽出はATG19–26の責務。
- ATG18: 原稿 §9.2 の指定指数での置換補題、絶対経路重み、重み付き幅の切捨て順序、分母と倍率指数、桁展開・差の累積を証明。
- ATG19–20: 原稿 §10.1–10.5 の局所置換・六地点の縮小・次数復元・再梱包・半減・二誤差会計を導出。ポートグラフの構成証明、再梱包の局所表と区間保存、補正集中の二乗評価を補足。タスク分割・照合はATG21で扱う。
- ATG21: 固定版原稿 §10.6–10.7（L3643–3856）および参照原稿 compaction.tex、exact.tex L33–96。局所タスク・報告の一意延長・精度とサイズの会計・疎な詰め替え・整列器の長さ拡張を導出。
- ATG22: 固定版原稿 §11–12（L3857–4362）および参照原稿 two.tex、protocol.tex L342–477。パケット検証、正確な置換への還元、局所距離不一致度、局所平坦化、プローブの費用評価を導出。CAT(0)平行集合分解は外部標準定理として使用。
- ATG23以降および原稿全体・Lean comparatorの固定版再構築は未完了。
