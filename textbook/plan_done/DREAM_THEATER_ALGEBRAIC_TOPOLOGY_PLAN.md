# DREAM THEATER 位相幾何学 I–III（ATOP1–42・全42講）

設計更新日: 2026-11-26 JST。監査基準main: `111583831c971156ba58eb51613d690fdd39875e`。状態: 完了（2026-11-29 JST）。
ATOPはFour Frontiersの前提補講から大学標準の独立科目へ変更する。元の14講は未実装なので番号を再設計し、後続2計画を同時に更新する。前案36講から42講に確定。I 12講、II 15講、III 15講。全42講に必要な図の企画を割り当て、計85の図題（パネルではなく教育的な観察対象）。枚数の水増しを強制せず、数学的な意味を保てる場合は統合可。図の制作・査読は講義実装時に行う。

## 1. 教科書による校正と設計判断

| 基準書・公開テキスト | 採用範囲・判断 |
|---|---|
| [松本幸夫『トポロジー入門』岩波書店（新装版書誌・目次）](https://www.hanmoto.com/bd/isbn/9784000063456) | 初学者の図形的直観、写像のホモトピー、空間の工作・閉曲面の基本群。先に具体的商模型を示す |
| [小宮克弘『位相幾何入門』裳華房](https://www.shokabo.co.jp/mybooks/ISBN978-4-7853-1528-3.htm)・[加藤十吉『位相幾何学』裳華房](https://www.shokabo.co.jp/mybooks/ISBN978-4-7853-1404-0.htm) | 単体分割・閉曲面・ホモロジーを具体的に計算し、抽象的特異鎖だけから始めない |
| [服部晶夫『位相幾何学』岩波書店（書誌・目次）](https://www.hanmoto.com/bd/isbn/9784000078085) | 基本群、ホモロジー、CW複体、後続理論への順序 |
| [Munkres, Topology, 2nd ed. (Pearson)](https://www.pearson.com/en-us/subject-catalog/p/Munkres-Topology-Classic-Version-2nd-Edition/P200000006299) | Part II：基本群、被覆空間、平面の分離定理、曲面分類。既存TOPがPart Iの大半を担うため再執筆しない |
| [Munkres, Elements of Algebraic Topology（出版社目次）](https://www.routledge.com/Elements-of-Algebraic-Topology/Munkres-Krantz-Parks/p/book/9781032765549) | 単体ホモロジー→細分・単体近似→特異ホモロジー比較→普遍係数・Künneth・多様体の双対性 |
| [Hatcher, Algebraic Topology（著者公開テキスト・各章）](https://pi.math.cornell.edu/~hatcher/AT/ATchapters.html) | Ch.0–1：ホモトピー・基本群・CW、Ch.2：特異/胞体ホモロジー、写像度・応用、Ch.3：係数・積・双対性。Ch.4の高次群はHTOPが所有 |
| [学習院大学 位相幾何入門 シラバス](https://www-cc.gakushuin.ac.jp/~s226510b/syllabus/kougi2007/syllabus/0543027500100.html) | 基本群・曲面を入門段階に置く大学科目としての校正 |

公開目次・出版社の解説、著者公開テキストの章構成、大学シラバスを用いた設計。市販書全頁・全証明の精査を済ませたという意味ではない。実装時には引用する証明の版・節・仮定を照合し、本文・図・演習は独自作成する。Jordan–BrouwerとSchoenflies、次元不変性と領域不変性、ホモロジー球面とホモトピー球面の違いを明示する。

36講草案から、(a) 鎖ホモトピー・切除・比較定理、(b) UCT/Künnethの係数、(c) Alexander双対性からJordan曲線と領域不変性への証明、(d) 古典的固定点応用を独立した証明単位に分けて42講にする。既存章を数合わせで再講義しない。

## 2. 既存資産・前提の境界

| 既存正本（mainの目次・chapter.yaml確認） | 再利用する事項 | ATOPの残差 |
|---|---|---|
| TOP1–7、TOP5A、F0位相関係 | 連続・商・分離・連結・コンパクト、局所コンパクト | 位相不変量と具体的図形の商。Iの初回はこの知識だけで着手可能 |
| FIX1（DEF-01〜03、PROP-01、LEM-01、THM-01、COR-01） | 標準単体、面、重心細分、Sperner、Brouwer定理と凸集合版 | ATOP10/15で抽象複体・鎖・単体近似、ATOP24でホモロジーによる別証明のみ。Spernerは再証明しない |
| MOD2（PID・Smith標準形・有限生成Abel群）、抽象代数 | 境界行列の整数計算、群表示の代数 | ATOP7で基本群の表示への幾何的適用、ATOP14で具体鎖の商 |
| GEO1–9、特にGEO9-THM-01〜05 | 滑らかな多様体、向き・Stokes、de Rham複体・Poincaré補題・ホモトピー公式 | ATOP34–37で位相的向きと双対性、ATOP41で特異比較。GEO9を繰り返さない |
| CATB7-01〜05（計画済） | 鎖複体・鎖ホモトピー・Extの一般代数 | 既存計画が完了した時点で利用。I・IIの幾何的鎖の初等定義・計算は独立。ATOP29のTor不足分のみ所有 |
| SGT等のグラフ理論 | グラフの語彙 | ATOP8は幾何学的実現・全域木縮約・基本群 |
| HTOP・MORS・M3T（別PLAN） | 将来の高次群・微分・3次元 | ATOPの証明に後続HTOPを逆輸入しない。高次Hurewicz/Whitehead・fibration・Morse・3次元手術は後続 |

全既存本文・knowledge.yamlの再査読ではない。各講開始時に直接依存する実在の定義・定理・stable anchorを確認する。Iは一般位相と初等群論が主前提で、微分幾何GEO全講・CATB7全講を一律必修としない。IIはIの該当講、MOD2、必要箇所のFIX1。IIIはII、CATB7-05（ATOP29以降で必要な箇所）、GEO8/9（ATOP41等）に分ける。

## 3. 正式シラバス・図の制作計画

各図題は本文中の観察・検算とセットで実装する。図を理解するために未定義の専門語を先取りしない。比較図はラベル、矢印、向き、対応点を固定する。以下の図題間のセミコロンは独立した観察対象を表す。各章の主証明が後続を使う場合は先行して補題を証明するか、記述を明示的な予告／証明保留にする。

### 位相幾何学 I — 図形のトポロジー・基本群・曲面（12講）

| 講義 | 中心問い・題名 | 数学的証明責務・既存境界 | 必要な図の企画（独自SVG） |
|---|---|---|---|
| ATOP1 | 図形を位相的に見る：同相・商・局所模型 | TOP2/3/4、GEO1の必要箇所。コンパクトからHausdorffへの連続全単射を再利用し、円・円板・円筒・トーラスの商模型を検証。埋込み・同相・ホモトピー同値の違いを予告 | 円と多角形の対応；正方形の辺同一視から円筒とトーラス（辺ラベル・矢印対応） |
| ATOP2 | ホモトピー：写像を連続的に変形する | 相対ホモトピー、連結なパラメータ区間、写像合成との両立、ホモトピー同値の同値関係。直線ホモトピーの定義域条件 | 曲線の変形の3時点と固定端点；ホモトピーの正方形の四辺 |
| ATOP3 | レトラクト・変形レトラクト・可縮性 | レトラクション、強変形レトラクト、ホモトピー同値を構成。穴あき平面と円、円環と円、凸集合。可縮性と単連結性を混同しない | 円環の動径変形；円板と円周の包含（非レトラクト性は後で証明） |
| ATOP4 | 道・ループ・基本群 | 道の連結・再パラメータ化、道ホモトピー、結合則・単位・逆元を明示的ホモトピーで証明。基点変更と共役、誘導準同型 | 連結した道のパラメータ区間；道の逆走と縮約の正方形 |
| ATOP5 | 被覆空間・道とホモトピーの持上げ | 均等被覆近傍、Lebesgue数の補助、持上げの存在一意性を区間分割と貼り合わせで証明 | 均等被覆近傍と各シート；正方形を細分した持上げの順序 |
| ATOP6 | 円周の基本群と巻き数 | 実直線から円への被覆、持上げの端点差と整数、全射・単射・群演算を証明。巻き数の向き | 螺旋状の持上げと整数端点；正負・零の巻き数 |
| ATOP7 | van Kampen定理と群の表示 | 自由積・関係式、弧状連結な交わりを持つ開被覆に対する定理、道・ホモトピーの細分から普遍性を証明 | 二開集合の交わりと基点；ループを部分路に分割し関係を消去 |
| ATOP8 | グラフと自由群 | 有限連結グラフを一次元CW模型として扱う。全域木の縮約、花束、自由群の生成元と階数。SGTの行列理論と区別 | 全域木と非木辺；木の縮約前後と自由生成元 |
| ATOP9 | 被覆空間の分類と普遍被覆 | 局所弧状連結・半局所単連結、部分群と連結被覆、基点付き／なし（共役）、deck変換の条件と指数。道類から構成 | 円の有限被覆とシート番号；八の字の普遍被覆の有限部分と境界の省略表示 |
| ATOP10 | 単体複体と三角形分割 | FIX1の標準単体・面・重心細分は再利用。抽象単体複体・幾何学的実現・リンク・三角形分割の定義、曲面の局所モデルを検証。一般位相曲面の三角形分割可能性は出典を示して引用 | 三角形集合の交わりが面になる例と反例；頂点リンクが円／区間になる局所模型 |
| ATOP11 | コンパクト曲面の分類定理 | 連結閉曲面を三角形分割から多角形表示へ、辺対の変形と標準語への還元を証明。境界付き曲面は円板で塞いで境界成分数を管理。向き・Euler標数の不変性と標準形の一意性の後半はATOP14/22で閉じる | トーラスとKleinの壺の辺矢印；辺の切断・貼り直しで標準語へ至る連続図；向き付け不可能な帯 |
| ATOP12 | 曲面の基本群と具体的分類 | 連結和、標準語から群表示。球面・トーラス・種数g・実射影平面・Kleinの壺の計算、閉単連結曲面が球面であることを群の表示と可換化から結論（ATOP11の存在部分を使用、Euler標数の一意性はATOP14へ） | 種数2の八辺形の貼り合わせ；連結和の円板除去と境界同一視 |

### 位相幾何学 II — ホモロジー・写像度・古典定理（15講）

| 講義 | 中心問い・題名 | 数学的証明責務・既存境界 | 必要な図の企画（独自SVG） |
|---|---|---|---|
| ATOP13 | 向き付き単体と単体鎖複体 | 順序と符号、境界作用素、二重境界の相殺を添字で証明。単体写像の退化した像は零となる条件 | 向き付き三角形の境界；四面体の二重境界の符号相殺 |
| ATOP14 | 単体ホモロジーと計算 | サイクル・境界・商、有限自由加群のSmith標準形（MOD2）を利用。円・球面・トーラスの三角形分割の境界行列と計算。Euler標数の鎖レベル恒等式、同相不変性の完成はATOP21/22へ | 三角形を埋める場合と穴のままの場合；トーラスの三角形分割と辺の同一視 |
| ATOP15 | 細分と単体近似 | FIX1の重心細分のメッシュ縮小を参照。細分鎖写像と鎖ホモトピーの構成、star条件と単体近似定理（有限複体）。同相でなくホモトピー近似であることを区別 | 重心細分の頂点と面対応；star条件と近似写像の辺対応 |
| ATOP16 | 特異鎖・特異ホモロジーと関手性 | 特異単体、自由鎖群、境界、誘導鎖写像、H0と道連結成分。有限支持と全特異単体の集合を区別 | 曲がった特異三角形と面；異なる二成分の0鎖と1鎖 |
| ATOP17 | 鎖ホモトピーとホモトピー不変性 | プリズム作用素の符号を一般次元で検証、dP+Pd=f1-f0、可縮性から被約ホモロジー | 三角柱の単体分割と向き；ホモトピー前後の境界差 |
| ATOP18 | 相対ホモロジーと長完全列 | 対の鎖商、境界準同型の代表元による定義、選択独立性・完全性・自然性。円板と境界 | 円板内の相対鎖と境界円；境界準同型の持上げ図式 |
| ATOP19 | 切除定理 | small chains、重心細分とLebesgue数、鎖ホモトピーから切除。閉包が内部に入る仮定を反例と比較 | 切除集合の閉包と内部；開被覆に従属する細分鎖 |
| ATOP20 | Mayer–Vietoris完全列 | small chainsの短完全列から境界写像を構成、球面の半球を少し広げた開被覆と円・トーラスの計算 | 球面の重なる半球と赤道帯；サイクルを二つの鎖に分解し境界を取り出す図 |
| ATOP21 | 単体ホモロジーと特異ホモロジーの比較 | 自然鎖写像、有限複体の骨格帰納・切除・長完全列から同型。単体分割依存性を解消 | 単体を特異単体として読む対応；骨格の付着と比較可換図式 |
| ATOP22 | CW複体・胞体ホモロジー | 骨格、付着写像、相対群、胞体境界の写像度は球面の誘導準同型として先に定義しATOP23で精密化。球面・トーラス・実射影空間の整数鎖、Euler標数の位相不変性とATOP11の分類一意性を閉じる | CW骨格の順次付着；トーラスと実射影平面の一胞体模型 |
| ATOP23 | 球面の写像度 | 球面ホモロジーから整数を定義、合成・ホモトピー不変性、局所度の加法性を切除で導出。反射・対蹠写像の符号、滑らかな正則値での計算はGEO3参照 | 円周の巻き数と球面の逆像；向き保存／反転の局所度 |
| ATOP24 | 非レトラクション・Brouwer・毛玉の定理 | 円板から境界へのレトラクション不存在、固定点なしから動径レトラクションを構成。Brouwerの主定理・Sperner証明はFIX1を正本とし、別証明のみ所有。偶数次元球面で非零接ベクトル場から恒等と対蹠のホモトピーを作る矛盾 | 不動点なしの写像から境界に伸ばす半直線；接ベクトルを使う球面上のホモトピー |
| ATOP25 | 局所ホモロジーと次元不変性 | 点を除いた対の相対群を切除で計算。内部点と境界点の比較、Euclid開集合の次元不変性。領域不変性とは区別 | 点の小球と穿孔小球；半空間の境界点と内部点 |
| ATOP26 | H1と基本群の可換化 | 道から特異1サイクル、三角形の関係、逆写像の構成からH1≅π1の可換化。曲面・グラフの計算を相互検算。高次HurewiczはHTOP6 | 三角形の辺と道の積の関係；トーラスの生成ループと可換化 |
| ATOP27 | Lefschetz不動点定理 | 有限多面体の自己写像、単体近似とtraceの交代和、鎖／ホモロジーtraceの一致、固定点なしなら距離の正の下限を利用し、十分細かい細分と単体近似・細分鎖写像の合成で対角係数が零となることを示す。Lefschetz数非零は十分条件である反例も | 固定点から離れた細分単体の像；円周上の回転と反射の対比 |

### 位相幾何学 III — コホモロジー・双対性・多様体への応用（15講）

| 講義 | 中心問い・題名 | 数学的証明責務・既存境界 | 必要な図の企画（独自SVG） |
|---|---|---|---|
| ATOP28 | コチェインと特異コホモロジー | 双対複体と余境界、係数群、反変性・相対長完全列。体係数と整数係数の相違 | 鎖とコチェインの評価の矢印；相対長完全列の境界写像 |
| ATOP29 | 普遍係数定理・ExtとTor | CATB7-05の完成とMOD2を確認。自由分解からホモロジー版とコホモロジー版の短完全列、分裂の非自然性、有限巡回群でExt/Torを計算。足りないTor基礎は本講で所有 | 自由分解の二行図式；実射影空間の整数係数とmod 2係数の鎖比較 |
| ATOP30 | 積空間とKünneth公式 | 外積鎖とEilenberg–Zilberのshuffle/Alexander–Whitney写像・鎖ホモトピーの責務、PID上のホモロジーKünneth短完全列、コホモロジー版の有限型等の仮定。Torの次数を検算 | 正方形の二つのshuffle三角形；積鎖の次数と符号対応 |
| ATOP31 | cup積とコホモロジー環 | Alexander–Whitneyの前面・後面、Leibniz則、自然性、結合律、次数付き可換性の鎖レベル根拠 | 単体の前面と後面；cup積の評価と符号 |
| ATOP32 | 環の計算：トーラス・射影空間 | トーラスの外積環、実射影空間のmod 2切断多項式環を胞体対角または幾何的交叉で証明（後続のPoincaré双対性を循環利用しない）。複素射影空間の環はここでは胞体群まで、環はATOP42で閉じる | トーラスの二方向生成元；射影空間のセルと対角写像の低次模型 |
| ATOP33 | Borsuk–Ulam定理 | 対蹠写像から射影空間への降下とH1生成元の引き戻し、cup冪の矛盾。n=0,1の別処理、ハムサンドイッチへの応用の仮定 | 球面の対蹠点と射影商；平面の二領域を切る直線 |
| ATOP34 | 局所向き・向き付け・基本類 | 局所ホモロジーの生成元と整合性、向きの局所系、連結閉多様体の整数／mod 2基本類の存在一意性を局所から貼り合わせて証明 | 多様体の重なる座標球と向き；Möbius帯の向き反転の一周 |
| ATOP35 | cap積と鎖レベルの双対写像 | 前面評価と後面鎖の符号、境界公式、相対cap積、自然性。cupとの評価関係 | 向き付き単体のcapで残る面；双対セルとの局所対応 |
| ATOP36 | Poincaré双対性 | 閉向き付きn多様体のcap基本類による同型、局所計算とMayer–Vietorisから証明。非コンパクト向き付き多様体のコンパクト支持コホモロジーと通常ホモロジーの同型も局所からの貼り合わせ・直極限で証明し、通常コホモロジーと混同しない。mod 2版 | 三角形分割と双対セル；トーラスの1サイクルと双対コサイクル |
| ATOP37 | 境界付き多様体とPoincaré–Lefschetz双対性 | 相対基本類、境界の誘導向き、相対と絶対の二同型、長完全列との符号。円板・円筒の例、コンパクト支持との接続 | 円筒の二境界の誘導向き；絶対鎖／相対鎖と双対セル |
| ATOP38 | Alexander双対性 | 球面内の非空真部分コンパクト集合、一般形はČechコホモロジーと特異との比較条件を明記。開補集合のコンパクト支持双対性（ATOP36）と近傍の直極限・相対完全列から導き、局所可縮なコンパクト集合に必要な形を証明。補集合の被約次数と端点ケース | 球面上の円とその補集合；細い近傍の取り方と逆向き包含 |
| ATOP39 | Jordan曲線・Jordan–Brouwer分離定理 | 任意の位相的埋込みの球面の補集合の二成分をAlexander双対性から導出。各成分の共通境界を証明（境界点の近傍から小さな開パッチを除いた埋込み球面の残部は閉球、補集合連結との矛盾）。Jordan–Schoenfliesの円板同相は別定理であり推論しない | 単純閉曲線の内外と共通境界；自己交叉曲線が仮定を失う例 |
| ATOP40 | Brouwerの領域不変性 | 連続単射の局所閉球への制限、境界球面の補集合二成分と閉球像の補集合の連結性から像が開になることを証明。n=1は単調性、n=0は自明。次元不変性との相互関係 | 閉球と境界球面の像；無限遠点を含む外部成分と内部像 |
| ATOP41 | de Rham比較定理 | GEO9の複体・Poincaré補題・ホモトピー公式を再利用。滑らかな特異鎖・通常鎖の比較、積分とStokes、局所比較と貼り合わせでコンパクト滑らか多様体の同型を証明。一般の非コンパクトは局所有限被覆/層の論証を明示、wedge/cupの比較も条件を区別 | 円周の1形式と基本1サイクルの積分；良い被覆の重なりと比較図式 |
| ATOP42 | 交叉形式・双対性の総合演習 | PDによる交叉数、符号、曲面の交叉行列、複素射影空間の横断的な超平面の交叉から環（与えられた横断的部分多様体の局所基本類とcupの一致を証明し、一般位置への摂動定理は後続MORSに委ねる）。4多様体の中間次数交叉形式、整数格子と有理化。CYCやTOP4Dへ | トーラスの二曲線の符号付き交点；CP²の二超平面の横断交叉 |

## 4. 図の作図契約と検証

- [DREAM THEATER執筆規約 §4.1.1](../DREAM_THEATER_AUTHORING_STANDARD.md)・[SVG品質ガイド](../DREAM_THEATER_SVG_QUALITY_GUIDE.md)を正本とする。各図題の学習者の問い・数学的な不変条件・対応する定義や証明ステップ・誤読しやすい反例を作図前に記録する。
- **辺同一視・多角形・商**：同じ文字と対応矢印の両方で貼り合わせを示す。トーラス、Kleinの壺、実射影平面を同じ辺の向きにしない。切断・貼り直しは対応の連続性と逆操作を記録。三次元中の絵にKleinの壺の自己交差が見える場合、抽象商の交点ではないと明示。
- **ホモトピー・被覆**：始点・終点・固定する部分、パラメータの方向を明記。持上げの初期条件、シートの交わらなさ、基底の同じ近傍との対応を示す。無限被覆は有限部分のみの模式図と明示。
- **単体・鎖・符号**：頂点順序、誘導境界の向き、基底・境界行列を一致させる。重心細分の個数、プリズムの単体分解、shuffleの符号を式から再計算。切除とMVの領域は開集合の仮定を満たす図を選ぶ。
- **写像度・双対性**：向きの規約、局所符号と合計次数、cup/capの前面後面と次数、双対セル・交叉の対応を検算。一般の多様体を3次元に埋め込めるかのように描かない。Jordan/Schoenflies、領域不変性は図だけで証明したとしない。
- **資産仕様**：章固有の図は `<chapter>/assets/<意味ある名前>.svg` に自作原典。viewBox、xmlns、data-layout-lint="strict"、title、desc、意味を伝えるMarkdown alt、本文中の直前直後の読み方。線種・矢印・記号を併用し色のみに依存しない。外部資産・スクリプト・foreignObject・装飾的な重複図を避ける。
- **検査**：`npm run validate:svg-layout:changed -- --base <sha>` と `npm run validate:svg-quality:changed -- --base <sha>`、Pagesリンク検証。通常幅と幅360px程度、モノクロ、必要なら原寸SVGを実レンダリングで確認。境界・矢印・ラベルの切れや重なり、数学的に必要な交差、同一視・向き・添字を独立再計算。自動検証だけで視覚査読完了としない。
- **図の数は目的で管理**：85図題は企画上の観察対象であって85個のファイルを固定ノルマにしない。対応する本文の証明・例・演習が全図題を満たすことを章の査読記録で示す。教育的に統合できる図は統合、複雑な変形の中間段階は追加してよい。実装を伴う対話型ラボは必須にしない。静止図で意味が完結すること。

## 5. 到達点と証明の停止線

- I：基本群・被覆空間分類・van Kampen・コンパクト曲面の分類の構成を追える。曲面分類の一意性はIIでEuler標数の不変性を閉じるまで明示的な証明責務として残す。全位相曲面の三角形分割可能性は原典引用可。有限三角形分割の存在を図から当然としない。
- II：単体／特異／胞体ホモロジーを比較定理込みで扱い、写像度・Brouwerの別証明・毛玉・Lefschetz定理・次元不変性を閉じる。Lefschetzは有限多面体に範囲を固定、一般ANRは引用境界。
- III：UCT・Künneth・cup/cap・PoincaréおよびPoincaré–Lefschetz双対性・Borsuk–Ulam・Jordan/Brouwer領域不変性・de Rham比較の標準的核心証明を閉じる。一般コンパクト集合のAlexander双対性でČechの構成を全展開しない場合でも、局所可縮集合・任意の埋込み球面に使う必要な比較と定理の論理鎖は明示し、核心を省略しない。高次ホモトピー理論、一般スペクトル系列、結び目理論全般、微分トポロジーの横断性、一般Schoenflies問題は対象外。
- 各講A4/B3/C1以上、全問詳細解答（42講の形式的下限A168/B126/C42、計336題）。既存正本の参照・formal statement・証明粒度・用語の先行導入・図の品質・CI・独立数理/読者粒度査読を全て満たす。講数が証明責務を満たせない場合は理由を残して変更する。

## 6. 後続科目との対応（直接前提は必要箇所のみ）

| 後続 | 新ATOPで必要な候補 |
|---|---|
| M3T1–10 | ATOP1–12（曲面・基本群・被覆）、ATOP22（CW）、ATOP34–37（向き・双対の必要箇所）。M3T11のπ2≅H2はATOP26のH1版ではなくHTOP6 |
| HTOP1–14 | ATOP2–9,16–22,26（特に相対ホモロジーとCW）、後半はATOP28–37必要箇所。ATOP26は次数1のみ、HTOP6が高次Hurewiczを所有 |
| MORS | ATOP1–3,10–22,26の必要箇所、交叉・向きはATOP34–37/42。MORS1はGEO3から先行可能 |
| CBO/SURG | ATOP16–22,26,28–37,42とHTOP/MORSの該当講 |
| CYC/HCP | ATOP28–37,41–42、必要に応じATOP10–22 |
| ETO | ATOP16–22,28–37,41–42の比較箇所（エタールの独自証明はETO） |
| TOP4D/DIFF4D | ATOP34–37,42、M3Tの手術関連、MORSのハンドル関連 |
| PCP | M3T/RCG/RFL経由。ATOPの高度な全講を必修にしない |

旧14講の対応（未実装IDの置換）: 1→2–4、2→5–6/9、3→7–8、4→10/22、5→16–17、6→18–19、7→20、8→14/22、9→28–29、10→30、11→31–32/35、12→25/34、13→36–37/42、14→41/26（次数2以上はHTOP6）。旧番号を新番号と同義に扱わない。

## 7. 実装・状態管理

独立PLANはATOP1の実装開始時に plans_progress/ へ移動し、ATOP1–42の全講を実装した。I 12講、II 15講、III 15講の3科目、同一ATOP系列の通し番号を維持する。Four Frontiersの集計にはATOP42を一度だけ含め、他の9系列130講との計172講。一般化Poincaré計画96講は変更なし、計268新設講。既存RHP34を含め302、既存CATB7の5を含め307（設計基準時点）。全42講と図題・横断査読・公開・CIを確認し、本PLANを plan_done/ へ移動する。系列の進捗正本は [ATOP.yaml](../dream-theater-series/ATOP.yaml)。次の予定講義なし。後続系列の未着手講は別PLANの責務である。

## 8. 完了時の横断監査記録（2026-11-29 JST）

基準 main: `425f9f7a8e360d7afc3407bef0d5a3df4ba44ccd`。ATOP42追跡監査 [#5087](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5087) は head `80b8c698545bae9af1346e01d3df5a62f4350ef2` の教材・用語・概念・演習・Pages組立の5件が成功後、`f8880478952971fad4b7c964e65066309fa8c2f6` としてマージ済み。系列の42章、chapter.yaml 42件、knowledge.yaml 42件、manifestのcompleted 42件、科目別目次12/15/15件を照合した。全42講の実本文の演習見出しとsolution-startを数え、A169/B157/C44の370題（下限336題）、解答370件、各講A4/B3/C1以上を確認した。

- 横断確認は既存各章の数学再計算・読者粒度追跡監査のマージ済みPRを根拠とする。ATOP1–41は監査PR最終headの本文blobとmainを照合、40章が一致、ATOP18のみ次講予告1文のリンク化・言い換えで数理本文不変。ATOP42は今回の全件再計算、修正版、最終CIを参照。ここで他41章の全証明を新たに再計算したわけではない。
- ATOP11が後続へ残した分類の一意性・Euler標数の不変性はATOP21/22で閉じる。ATOP26の次数1は高次Hurewiczと区別。ATOP32の複素射影空間は偶数胞体による加法群まで、環の生成・評価をATOP42が担当。ATOP36の開多様体のコンパクト支持双対性→ATOP38の近傍Čech群とAlexander双対性→ATOP39の分離・共通境界→ATOP40の領域不変性は使用条件とリンクを照合。ATOP41の積分比較はGEO9の微分形式・Poincaré補題を再利用し、通常/滑らかな鎖、非コンパクト、積の比較を扱う。後続の横断性・高次ホモトピー・Schoenfliesを一般化していない。
- 図題85件は下表で対応を棚卸し。SVGは45点、27章に章固有の資産あり。各制作PRにある実レンダリングの確認記録と、そのPR最終headのassetsのblob SHAを基準mainの資産と比較し、45点全て一致。幅約360pxと通常幅（章によって240/480pxまたは320/640px等）、モノクロ・非色依存・ラベル配置の既存査読記録を再利用する。今回の担当が45点を再レンダリングしたという意味ではない。ATOP36の既存双対辺図の再利用を含む。
- 図題の代替判定：SVGがない15章を欠番と数えるのではなく、§4の観察目的に従って、対象の対応・符号・座標・変形・境界を本文の構成、計算式、表、文字模式図、既存図および演習で追えるかを判断した。下表は85の企画対象への対応であり、新規SVG85枚の制作・視覚査読を意味しない。幾何的な挙動は具体座標やパラメータ・反例、鎖の図式は写像の表示式で追跡する。数合わせの図の追加は行わない。
- 実施主体：個別の作成・追跡査読と今回の系列照合はいずれもChatGPTの作業記録。第三者独立査読ではない。実公開ブラウザの全ページ目視は実施していない。公開はPagesワークフローと公開後smokeの実行結果、リンク・目次はCIの検証により判定する。完了移動PRのCI・公開確認は当該PRの記録を参照。

| 講義 | A/B/C | 図題の観察対象と実装対応（第3節と同順） | 数理追跡監査 | SVG実描画記録 |
|---|---:|---|---|---|
| [ATOP1](../volumes/dream_thater/幾何系/ATOP/ATOP1/index.md) | 4/3/1 | radial-circle-diamond.svg の動径対応；square-gluings.svg の円筒・トーラスの辺対応 | [#4740](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4740) | [#4734](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4734) |
| [ATOP2](../volumes/dream_thater/幾何系/ATOP/ATOP2/index.md) | 4/3/1 | curves.svg の固定端点と3時点；square.svg の四辺とホモトピー変数 | [#4744](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4744) | [#4742](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4742) |
| [ATOP3](../volumes/dream_thater/幾何系/ATOP/ATOP3/index.md) | 5/4/1 | annulus.svg の動径収縮；disk-boundary.svg の包含 | [#4757](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4757) | [#4747](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4747) |
| [ATOP4](../volumes/dream_thater/幾何系/ATOP/ATOP4/index.md) | 4/4/1 | concatenation.svg の時間区間；backtracking.svg の往復時間と縮約 | [#4762](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4762) | [#4761](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4761) |
| [ATOP5](../volumes/dream_thater/幾何系/ATOP/ATOP5/index.md) | 4/4/1 | sheets.svg の均等被覆；grid.svg の正方形細分・持上げ順 | [#4776](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4776) | [#4766](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4766) |
| [ATOP6](../volumes/dream_thater/幾何系/ATOP/ATOP6/index.md) | 4/3/1 | helix.svg の端点差；winding.svg の正・負・零の曲線 | [#4778](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4778) | [#4777](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4777) |
| [ATOP7](../volumes/dream_thater/幾何系/ATOP/ATOP7/index.md) | 4/3/1 | cover.svg の重なり・基点・補助道；grid.svg と道の分割・相殺の証明 | [#4791](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4791) | [#4785](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4785) |
| [ATOP8](../volumes/dream_thater/幾何系/ATOP/ATOP8/index.md) | 4/4/1 | tree-collapse.svg に非木辺と縮約前後を統合 | [#4798](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4798) | [#4793](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4793) |
| [ATOP9](../volumes/dream_thater/幾何系/ATOP/ATOP9/index.md) | 4/4/1 | 有限被覆の右剰余類とA2/A3のシート・端点計算；第6節の長さ2の隣接表・文字模式図（省略端を明記） | [#4806](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4806) | 新規SVGなし（左欄の対応） |
| [ATOP10](../volumes/dream_thater/幾何系/ATOP/ATOP10/index.md) | 4/4/1 | common-face.svg の面条件と反例；vertex-links.svg の円・区間リンク | [#4811](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4811) | [#4809](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4809) |
| [ATOP11](../volumes/dream_thater/幾何系/ATOP/ATOP11/index.md) | 4/4/2 | paired-squares.svg の辺矢印；cut.svg の切断と接着；mobius.svg の向き反転 | [#4822](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4822) | [#4817](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4817) |
| [ATOP12](../volumes/dream_thater/幾何系/ATOP/ATOP12/index.md) | 4/4/1 | 第4節・A1 の八辺形の頂点同一視の列挙；第3節・A4 の円板除去、環状近傍、境界同相の放射延長（ATOP11の切断図を先に学習） | [#4827](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4827) | 新規SVGなし（左欄の対応） |
| [ATOP13](../volumes/dream_thater/幾何系/ATOP/ATOP13/index.md) | 4/4/1 | triangle-boundary.svg の三辺の符号；tetrahedron-cancellation.svg の二重境界相殺 | [#4835](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4835) | [#4829](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4829) |
| [ATOP14](../volumes/dream_thater/幾何系/ATOP/ATOP14/index.md) | 4/4/1 | triangle.svg の面の有無；torus.svg の対辺同一視と境界行列 | [#4843](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4843) | [#4838](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4838) |
| [ATOP15](../volumes/dream_thater/幾何系/ATOP/ATOP15/index.md) | 4/5/1 | subdivision.svg の面・中点・重心；approximation.svg と第4節の開スター条件・頂点像の選択 | [#4852](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4852) | [#4850](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4850) |
| [ATOP16](../volumes/dream_thater/幾何系/ATOP/ATOP16/index.md) | 4/4/1 | singular-triangle.svg の面写像；path-components.svg の点と道の境界 | [#4860](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4860) | [#4857](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4857) |
| [ATOP17](../volumes/dream_thater/幾何系/ATOP/ATOP17/index.md) | 4/4/1 | prism.svg の頂点順序と分割対角線；プリズム作用素の境界公式の上下端の差 | [#4869](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4869) | [#4864](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4864) |
| [ATOP18](../volumes/dream_thater/幾何系/ATOP/ATOP18/index.md) | 4/4/1 | 第6節の円板と境界円の対；第3・4節の代表鎖の持上げ・境界と長完全列の表示式 | [#4876](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4876) | 新規SVGなし（左欄の対応） |
| [ATOP19](../volumes/dream_thater/幾何系/ATOP/ATOP19/index.md) | 4/4/1 | excision-interval.svg の閉包と内部；第2・4節の定義域の細分と開被覆への従属 | [#4886](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4886) | [#4879](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4879) |
| [ATOP20](../volumes/dream_thater/幾何系/ATOP/ATOP20/index.md) | 4/4/1 | 第4節の高さ座標による広げた半球・赤道帯；第1・2節の鎖の和と共通部分の境界（表示式） | [#4895](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4895) | 新規SVGなし（左欄の対応） |
| [ATOP21](../volumes/dream_thater/幾何系/ATOP/ATOP21/index.md) | 4/3/1 | 第1節の辺の連続写像 t↦(1−t)a+tb；skeleton-collar.svg と第4・5節の相対群・比較 | [#4905](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4905) | [#4899](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4899) |
| [ATOP22](../volumes/dream_thater/幾何系/ATOP/ATOP22/index.md) | 4/3/1 | 第1節の点→円周→円板の付着例；第4・5節の境界語・射影空間の胞体境界計算 | [#4913](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4913) | 新規SVGなし（左欄の対応） |
| [ATOP23](../volumes/dream_thater/幾何系/ATOP/ATOP23/index.md) | 4/3/1 | 第6節の円周の持上げと巻き数、第4節の逆像点ごとの局所群；第5節・A4/B2の局所座標と微分の符号 | [#4920](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4920) | 新規SVGなし（左欄の対応） |
| [ATOP24](../volumes/dream_thater/幾何系/ATOP/ATOP24/index.md) | 4/3/1 | 第2節・A2/B1の半直線と境界交点の二根の選択；第4節の単位接ベクトルを使った球面上の半周ホモトピーとB3 | [#4927](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4927) | 新規SVGなし（左欄の対応） |
| [ATOP25](../volumes/dream_thater/幾何系/ATOP/ATOP25/index.md) | 4/3/1 | 第3節の穿孔球の動径変形・局所群の比較表；第4節・B2の内点と境界点の局所群・穿孔半空間の収縮 | [#4936](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4936) | 新規SVGなし（左欄の対応） |
| [ATOP26](../volumes/dream_thater/幾何系/ATOP/ATOP26/index.md) | 4/3/1 | 第1・2節・A1/A3の三角形の辺と道の連結の鎖関係；第5節のトーラスの境界語・指数和・胞体計算 | [#4940](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4940) | 新規SVGなし（左欄の対応） |
| [ATOP27](../volumes/dream_thater/幾何系/ATOP/ATOP27/index.md) | 4/3/1 | 第4節・B2の細分と像の対角係数の消失；第5節・A3の円周の回転・反射のLefschetz数 | [#4948](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4948) | 新規SVGなし（左欄の対応） |
| [ATOP28](../volumes/dream_thater/幾何系/ATOP/ATOP28/index.md) | 4/4/1 | 第1・3節の鎖の評価と引戻し；第4節・B3の相対完全列・端点交換 | [#4959](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4959) | 新規SVGなし（左欄の対応） |
| [ATOP29](../volumes/dream_thater/幾何系/ATOP/ATOP29/index.md) | 4/4/1 | 第2–5節の自由分解の短完全列・表示式；第6節の実射影平面の整数・mod 2係数の表 | [#4961](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4961) | 新規SVGなし（左欄の対応） |
| [ATOP30](../volumes/dream_thater/幾何系/ATOP/ATOP30/index.md) | 4/4/1 | shuffle-square.svg の二つのshuffle；第2・3節の積の境界符号・語の転倒数 | [#4977](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4977) | [#4972](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4972) |
| [ATOP31](../volumes/dream_thater/幾何系/ATOP/ATOP31/index.md) | 4/4/2 | 第1節の前面後面の頂点列とA1の三角形評価；第2・4節・A3/B3の符号 | [#4984](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4984) | 新規SVGなし（左欄の対応） |
| [ATOP32](../volumes/dream_thater/幾何系/ATOP/ATOP32/index.md) | 4/4/1 | 第1節のトーラスの二生成元と積；第2–4節の胞体境界・座標符号で分割した射影サイクルと前後面の対角成分 | [#4995](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/4995) | 新規SVGなし（左欄の対応） |
| [ATOP33](../volumes/dream_thater/幾何系/ATOP/ATOP33/index.md) | 4/4/1 | 第2節の対蹠同変写像の射影商と持上げ；第5節・B3の超平面による二領域の等分（座標例・式） | [#5002](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5002) | 新規SVGなし（左欄の対応） |
| [ATOP34](../volumes/dream_thater/幾何系/ATOP/ATOP34/index.md) | 4/4/1 | overlap-orientations.svg の共通小球；mobius-orientation.svg の一周の反転 | [#5010](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5010) | [#5009](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5009) |
| [ATOP35](../volumes/dream_thater/幾何系/ATOP/ATOP35/index.md) | 4/4/1 | cap-face.svg の残る面；dual-edge.svg の局所双対辺 | [#5022](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5022) | [#5016](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5016) |
| [ATOP36](../volumes/dream_thater/幾何系/ATOP/ATOP36/index.md) | 4/4/1 | ATOP35のdual-edge.svg再利用；torus-dual.svg のサイクルと双対コサイクル | [#5027](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5027) | [#5025](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5025) |
| [ATOP37](../volumes/dream_thater/幾何系/ATOP/ATOP37/index.md) | 4/4/1 | cylinder.svg の上下境界と相対線分；第4節の円板・円筒の絶対/相対群と双対写像の検算 | [#5038](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5038) | [#5030](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5030) |
| [ATOP38](../volumes/dream_thater/幾何系/ATOP/ATOP38/index.md) | 4/4/1 | equator-neighborhoods.svg に二つの補集合と環状近傍の逆包含を統合 | [#5043](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5043) | [#5037](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5037) |
| [ATOP39](../volumes/dream_thater/幾何系/ATOP/ATOP39/index.md) | 4/3/1 | separation.svg の内外と共通境界；接点を共有する二円周（単射を失う例）と補集合の成分 | [#5048](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5048) | [#5047](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5047) |
| [ATOP40](../volumes/dream_thater/幾何系/ATOP/ATOP40/index.md) | 4/4/1 | ball-image.svg の閉球と境界の像・外部；証明で無限遠点を含む外側成分を特定 | [#5061](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5061) | [#5053](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5053) |
| [ATOP41](../volumes/dream_thater/幾何系/ATOP/ATOP41/index.md) | 4/4/1 | circle-integral.svg の角度形式の評価；comparison.svg の開被覆と積分写像 | [#5079](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5079) | [#5066](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5066) |
| [ATOP42](../volumes/dream_thater/幾何系/ATOP/ATOP42/index.md) | 4/4/1 | torus.svg の順序付き接基底と符号；cp.svg の独立な複素座標条件と一点交叉 | [#5087](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5087) | [#5080](https://github.com/InSuns21/toukei-kentei_grade1_preparation/pull/5080) |
