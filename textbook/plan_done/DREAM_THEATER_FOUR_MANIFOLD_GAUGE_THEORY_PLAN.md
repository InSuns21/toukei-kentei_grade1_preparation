# DREAM THEATER — DIFF4D — 滑らかな4次元多様体とゲージ理論（20講）

2026-11-29 分冊・詳細設計。全20講実装・系列完了監査（DIFF4D1–20、2026-12-29）。元の[一般化Poincaré横断ルート](../plans/DREAM_THEATER_GENERALIZED_POINCARE_DIFFERENTIAL_TOPOLOGY_PLAN.md)のID・講数を維持する。

## 1. 入口・到達点

入口候補: TOP4D1–8,17–20、GEO/GA、GBG20–30、VAR、関数解析・GPDE、LREP必要部分。

[TOP4D](../plan_done/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md)の交叉形式・分類を必要箇所で参照。DIFF4D1–3は前提が揃えば先行可。GBG27–30のASD等を再利用するが指数定理・Uhlenbeckの全証明が既習とはしない。FLOER全講の履修は要求しない。

## 2. 各講の中心問い・証明責務・演習設計

以下の直接前提は候補。前講全体を機械的に必修にせず実装時に必要結果を確認する。

| 講義ID | 中心問い | 直接前提候補 | 導入順・核心証明・引用境界 | 代表例・演習・図の企画 |
|---|---|---|---|---|
| DIFF4D1 | 4次元Hodge star・自己双対／反自己双対2形式・b2± | TOP4D1,GEO/GA | 向き付き計量4次元でstar²=1、±分解と調和代表からb₂±を導出 | 正規直交基底、CP² |
| DIFF4D2 | spin・Spin^c構造・determinant line・Clifford作用 | DIFF4D1,GBG spin,LREP | Spinᶜの群と行列式線束、Clifford関係とw₂の持上げ条件を定義 | spinと非spin例 |
| DIFF4D3 | Dirac作用素・Weitzenböck公式・指数定理の適用 | DIFF4D2,GA/GPDE | Diracの主記号と楕円性、Weitzenböckの曲率項と指数の規格化を確認。指数定理は引用 | 平坦計量とK3の指数 |
| DIFF4D4 | Sobolev完備化・ゲージ群・slice・既約／可約接続 | DIFF4D3,GBG接続,関数解析 | Sobolev次数とゲージ作用の微分、sliceの楕円条件、安定化群を定義 | U(1)とSU(2)の可約例 |
| DIFF4D5 | ASD方程式・Yang–Millsエネルギーと位相数（GBG27–28再利用） | DIFF4D1,4,GBG27–28 | 曲率±分解とChern–Weilの符号・エネルギー下界、ASD等号条件を導出 | BPSTと自明接続 |
| DIFF4D6 | ASD変形複体・楕円性・仮想次元と指数 | DIFF4D4–5 | d_Aとd_A⁺の合成がASDで零、記号完全性と指数による仮想次元 | SU(2)のkとb₁,b₂⁺計算 |
| DIFF4D7 | Uhlenbeck局所ゲージ・エネルギー集中・bubbling | DIFF4D5–6,GPDE | Uhlenbeck小エネルギーゲージの仮定を引用、bubblingで失うエネルギーと尺度を説明 | 曲率集中列 |
| DIFF4D8 | ASDモジュライのコンパクト化・摂動・向き・gluing境界 | DIFF4D6–7 | コンパクト化のideal instanton、摂動/向き、gluingの適用条件を固定。指数と実次元を区別 | 境界strataの次元 |
| DIFF4D9 | Donaldsonの対角化定理：正確な仮定と証明機構 | DIFF4D8,TOP4D1–3 | Donaldson対角化の対象・定値性・π₁条件を正確引用、モジュライ境界の証明機構を説明 | E₈形式の障害 |
| DIFF4D10 | Donaldson多項式不変量・μ写像・同相と微分同相の区別 | DIFF4D8–9 | μ写像の次数とモジュライの積分、不変性の条件を示す。全構成は引用 | 次数整合と向きの影響 |
| DIFF4D11 | Seiberg–Witten方程式・二次写像・ゲージ共変性 | DIFF4D2–4 | Spinᶜ接続・スピノル・二次写像を規格化しSW方程式のゲージ共変性を計算 | 零スピノルと可約解 |
| DIFF4D12 | SW Weitzenböck評価・スピノル上界・曲率評価 | DIFF4D3,11 | WeitzenböckとSWを代入し最大値原理でスピノル上界、L²曲率評価を導出 | 正負スカラー曲率例 |
| DIFF4D13 | SW変形複体・指数・expected dimension | DIFF4D4,11 | ゲージ微分と線形化を計算し楕円複体、expected dimension=(c₁²−2χ−3σ)/4を指数入力から導く | CP²,K3 |
| DIFF4D14 | SWモジュライのコンパクト性・摂動・正則性 | DIFF4D12–13 | U(1)ゲージ固定・曲率評価・楕円bootstrappingからコンパクト性の機構。摂動横断性の引用条件 | 可約解の出現 |
| DIFF4D15 | SW不変量・向き・cobordism不変性・b2+とwall crossing | DIFF4D14 | 向き付けと0次元符号和/高次積分、b₂⁺>1とb₂⁺=1のchamberの差 | wallを跨ぐ1パラメータ図 |
| DIFF4D16 | 正スカラー曲率とSW消滅・連結和消滅の条件 | DIFF4D12,15 | 正スカラー曲率での消滅を評価から導く。可約解と摂動・連結和消滅の別仮定を区別 | S²×S²とb₂⁺条件 |
| DIFF4D17 | adjunction inequality・埋込み曲面の種数下界 | DIFF4D15,TOP4D1 | adjunction inequalityの基本類・埋込み曲面・自己交叉・種数仮定を固定し下界を計算 | K3上の曲面例 |
| DIFF4D18 | Kähler曲面・K3・blow-upと基本類の例（HOD1等を再利用） | DIFF4D15–17,HOD1,KAH1,CAG | Kähler曲面でのSWと複素幾何、K3基本類、blow-up公式の引用と交叉計算 | 例外曲線の符号 |
| DIFF4D19 | 同相だが非微分同相の4多様体・exotic R^4の構成の位置付け | DIFF4D9–10,15–18,TOP4D18 | 同一形式/KSから同相、異なるSW等から非微分同相の実例を原典で追う。exotic R⁴と閉多様体を区別 | 判定表 |
| DIFF4D20 | 滑らかな4次元Poincaré予想：古典的障害の限界と2026年の反例研究 | DIFF4D19,TOP4D19 | ホモトピー4球面の基本不変量と通常のSW理論の適用条件を計算し、反例の構成と非微分同相の証明責務を分離。新しい非可換モノポール計数・skein lasagna module・二系統のLeanの範囲を最新一次資料で照合する。TOP結論からDIFFを推論しない | 基本不変量の計算、反例の必要条件、主張と検証範囲の対応表 |

## 3. 証明契約

| 系列 | 本文・canonical dependencyで閉じる核心 | 外部定理として許容する明確な停止線 |
|---|---|---|
| DIFF4D | ASD/SW方程式、ゲージ変換・変形複体、指数公式の適用、SW Weitzenböckと評価、正スカラー曲率消滅、具体例の判定 | 指数定理、Uhlenbeck compactnessの全証明、ASD gluing、Donaldsonの対角化全証明、SW不変量の全解析的構成・adjunction一般は外部定理を明記。証明の機構を示す。新しい反例の全証明や随伴論文を本系列で自力証明済みとしない |

## 4. 標準文献と設計校正

| 系列 | 文献 | 設計判断 |
|---|---|---|
| DIFF4D | [Donaldson–Kronheimer, The Geometry of Four-Manifolds](https://academic.oup.com/book/52942)、[Morgan, The Seiberg–Witten Equations and Applications](https://press.princeton.edu/books/paperback/9780691025971/the-seiberg-witten-equations-and-applications-to-the-topology-of)、[Moore, Lectures on Seiberg-Witten Invariants](https://link.springer.com/book/10.1007/978-3-540-40952-6)、[Stipsicz mini-course](https://ttss.math.gatech.edu/stipsicz-mini-course/) | ASDとSWを別の解析系として扱う。SWの具体例で位相分類と微分分類の相違を学ぶ |

標準書の構成・公開講義の範囲を踏まえ、上表の担当を固定する。

## 5. DIFF4D20の2026年12月研究接続

2026-12-13 改訂。[SURGの研究更新](../plan_done/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md#5-4次元への境界と2026年12月の研究更新)を資料台帳として共有する。20講の構成・IDは維持する。

- 閉滑らかなホモトピー4球面Xについて、ホモトピー不変性からb1=b2=b2+=0、Euler標数2、signature 0、H²(X;Z)=0を導く。Spin^c構造のc1=0と通常のSW期待次元−1の計算をDIFF4D13から再現する。b2+>1を必要とする不変性・消滅定理を無条件に流用しない。これらの数値だけで標準球面との微分同相も非微分同相も決まらない。
- OpenAIのトーラス充填と非可換モノポール計数によるLean存在証明は、通常のU(1) Seiberg–Witten不変量とは区別する。対象の構成、ホモトピー球面の判定、微分同相で保存される障害、標準球面との比較を別々の証明責務として整理する。Anthropic系の形式証明は同一の論文の形式化として扱わず、定理文・仮定・使用する不変量を比較する。
- Khovanovホモロジー側のアプローチは、[Morrison–Walker–Wedrichの基礎論文](https://arxiv.org/abs/1907.12194)と[4次元ハンドル分解に関するManolescu–Walker–Wedrichの論文](https://www.sciencedirect.com/science/article/pii/S0001870823002141)を入口とする。定義・不変性・具体計算の証明責務を列挙し、ゲージ理論の証明と混同しない。
- 本講は既存理論で再現可能な計算と新手法への見取り図までを必修とする。非可換モノポールの解析的構成、量子トポロジーの基礎、原論文全証明の数学的再構成およびLean依存監査は、独立した研究講読 [E4S](../plans/DREAM_THEATER_EXOTIC_FOUR_SPHERE_PROOF_STUDY_PLAN.md)（34講設計案）に委ねる。未確認の新定理を既存章の証明に使わない。

## 完成判定と執筆時の検証

- 実装時に直接前提の本文・chapter.yaml・knowledge.yaml・実在アンカーを照合し、未完成結果を使わない。定義の導入順・直接例・核心証明・適用条件を確認し、必要なら講数を増減し理由を記録する。
- 外部入力は対象・仮定・結論・出典（版・節・定理番号）・適用箇所を明示し、自力証明と区別する。文献の公開目次・概要を基にした設計であり全原典の証明査読は未完了。
- 各講はLevel A 4、B 3、C 1以上、全問詳細解答。実装と数理・読者粒度査読、必要な図の表示確認、公開目次、knowledge、CIを同時に整合させる。[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)を正本とする。
- 本系列の全講と系列内の証明・依存・公開監査が完了した時だけplan_doneへ移動する。横断ルートの別系列の完成を一律の条件にしないが、実際の直接依存・接続定理は確認する。

## 状態管理

初回実装時に本PLANをplans_progressへ移し、本系列のmanifestと実装章の索引を登録する。章・manifest・公開目次・DAGの先行登録はしない。


## 系列完了記録（2026-12-29）

- DIFF4D1–20 の本文・chapter.yaml・knowledge.yaml（計60ファイル）、章ID、前提の一致、公開科目目次の20項目、各章A4/B3/C1（全160題・詳細解答160件）を照合した。全20講のmanifest statusはcompleted。
- 1–18講は追跡監査のマージ済みPR #5905, #5921, #5937, #5951, #5959, #5967, #5975, #5984, #6000（各2講）を再利用し、各章の現行本文blobが当該監査のマージ時と一致することを確認した。19–20講は本変更のPRに再計算・査読記録を残す。同一担当者による査読であり独立第三者査読ではない。
- 証明契約の外部入力の範囲は維持する。E4Sの原論文全証明・Lean依存監査は別計画であり、本系列の完了で代替しない。
- 本PLANの移動とmanifest・既知の直接参照の更新を同一変更に含め、CI成功をマージ条件とする。
