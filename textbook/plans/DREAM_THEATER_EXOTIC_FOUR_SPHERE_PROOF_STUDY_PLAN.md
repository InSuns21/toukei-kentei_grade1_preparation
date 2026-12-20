# DREAM THEATER — E4S — エキゾチック4次元球面・滑らかなPoincaré予想の証明研究講読（34講設計案）

2026-12-13 新規設計・未着手。一般化Poincaréの既存6系列96講に34講を追加する発展ルート。34講は公開資料の命題・証明機構に基づく設計上の見積りであり、原論文・Lean依存グラフの全監査後に必要な分割・統合を行う。仮ID E4S1–34は実装時に再照合する。

## 1. 目的と証拠の区分

閉滑らかなホモトピー4球面の構成、位相同相、非微分同相を別々の証明責務として追う。高次元手術・Freedman分類・古典ゲージ理論は[SURG](../plan_done/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md)、[TOP4D](../plan_done/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md)、[DIFF4D](../plans_progress/DREAM_THEATER_FOUR_MANIFOLD_GAUGE_THEORY_PLAN.md)を再利用し、重複執筆しない。形式数学は[FML](../plan_done/DREAM_THEATER_FORMAL_MATHEMATICS_LEAN_PLAN.md)の5–7を中心に再利用する。

2026-12-13時点: OpenAIの6原稿、別経路のLean証明、Anthropic系の別コード、Sutherlandの検証報告を区別する。MIT資料のページ内更新時刻は2026-12-08 02:12 UTC。両開発のビルド・公理・独立kernel・Comparator等の検証結果が報告され、命題間の同値性の形式化もある。公開版の原稿全体が形式検証されたことを意味しない。未検証の付随主張は条件付き研究講読とし、証明の欠陥が見つかれば明示して設計を修正する。

## 2. 講義案と証明責務

直接前提は候補。既存章の結果・anchorと証明範囲を実装時に照合する。E4S5–16と17–26はE4S1–4の後で並行可能、31–34の形式検証はFMLを前提に先行可。各論文の定理番号と仮定は固定版の全文で確定する。

| ID | 中心問い・内容 | 主要前提候補 | 証明・演習の責務 |
|---|---|---|---|
| E4S1 | 反例を構成するとは何か | TOP4D19, SURG16, DIFF4D20 | 同相・ホモトピー同値・微分同相の量化と否定、基本不変量の再計算 |
| E4S2 | トーラス近傍と充填の境界 | TOP4D4–8, M3T, SURG1 | T²×D²とT³、meridian・longitude・framing、貼付写像の整数行列 |
| E4S3 | 充填後の基本群とホモロジー | E4S2, ATOP, HTOP6 | van KampenとMayer–Vietorisを具体的な貼付模型で適用し、Hurewicz/Whiteheadの条件を確認 |
| E4S4 | 4次元の結び目・切断・相対コボルディズム | E4S2–3, TOP4D5–8 | 結び目補空間、ハンドル双対性、境界相対と閉多様体の識別を分ける |
| E4S5 | Jones多項式とKauffman bracket | M3Tの結び目基礎 | skein関係、Reidemeister move、unknot/Hopf link計算 |
| E4S6 | Khovanov鎖複体とFrobenius代数 | E4S5, CATBの鎖複体 | cube of resolutions、符号、d²=0、次数とEuler標数 |
| E4S7 | Khovanovホモロジーの不変性と曲面写像 | E4S6 | Reidemeisterの鎖同値の代表例、birth/death/saddle、符号と向きの規約 |
| E4S8 | Annular Khovanov・テンソル圏 | E4S7, CAT/CATBの必要箇所 | annular次数、局所生成元、テンソル積と関手性の模型 |
| E4S9 | PGL₂表現・指標多様体・arc group | E4S8, AG/LREPの必要箇所 | 共役・スカラー不変なtrace²/detを計算、座標環とjet/arcの区別 |
| E4S10 | Skein lasagna moduleの定義 | E4S7, TOP4D4 | 標識付き埋込み曲面・局所置換関係・相対境界、B⁴の模型 |
| E4S11 | ハンドル付着とlasagna計算 | E4S10, TOP4D4–5 | 2-handlebodyのcabling表示と基本例、一般公式の出典と仮定 |
| E4S12 | 切断・貼付・sweep・skein width | E4S8–11 | 付随原稿のgluing公式・作用素を固定版で追い、全体の単射と必要部分の単射を区別 |
| E4S13 | Khovanov経路の具体的4球面候補 | E4S3–4, E4S11 | 主原稿のブロック・cap・meridianを復元、基本群・ホモロジーの計算台帳 |
| E4S14 | 指標多様体のtrace整合と独立性 | E4S9,13 | 多項式関係とtraceの非定数性、局所データが閉多様体へ自動延長しない点を検証 |
| E4S15 | 貼付後に独立性が残る論証 | E4S12,14 | vacuum endomorphism、annular表現対応、page estimate、gluingの核心を補題単位で追う |
| E4S16 | Khovanovによる非標準性 | E4S10–15, TOP4D19 | 標準S⁴側の空曲面と候補側の独立な類の比較、原稿の結論・未検証入力を明記 |
| E4S17 | 非可換モノポールの束・方程式 | DIFF4D2–6,11 | 原稿が実際に用いる群・束・スピノル・作用を確定し、通常のU(1) SWとの差とゲージ共変性 |
| E4S18 | 線形化・指数・ゲージ固定 | E4S17, DIFF4D4,6,13 | 変形複体、主記号・指数、可約解と安定化群の計算 |
| E4S19 | コンパクト性・摂動・向き | E4S18, DIFF4D7–8,14–15 | エネルギー制御、bubbling・境界成分・符号、外部解析定理の条件台帳 |
| E4S20 | 境界値・首伸長・貼付 | E4S19, E4S2 | T³上の境界データとgluingの仮定を原典で確定、有限次元模型と解析を区別 |
| E4S21 | 非可換モノポール計数の定義・不変性 | E4S19–20 | 校正・向き・摂動・微分同相不変性の証明責務、古典SW消滅から推論しない |
| E4S22 | モノポール経路のトーラス充填構成 | E4S2–3,21 | OpenAI Leanの充填構成と原稿の共通点を照合、位相的球面判定 |
| E4S23 | 校正された計数と標準球面 | E4S21–22 | 比較に必要な計数値・規格化・非微分同相への推論を個別に追う |
| E4S24 | OpenAIの存在証明の数学的再構成 | E4S22–23, TOP4D19 | Lean定理を依存順に自然言語化し、定理文・仮定・適用を照合 |
| E4S25 | Yamabe汎関数・共形類と不変量 | GA/GPDE, DIFF4D12, E4S17 | 共形変換と尺度、標準球面、曲率評価の導出 |
| E4S26 | 正確なYamabe値の原稿 | E4S23,25 | 上下界と等号の責務を独立に確認、Lean存在証明はこの値を計算しない |
| E4S27 | 多項式モノポール次数と無限族 | E4S21–24 | 原稿の区別不変量・族のパラメータ・相互非微分同相性を別々に検証 |
| E4S28 | 滑らかな2次元結び目と補空間 | E4S4,16 | 無限巡回結び目群と滑らかな非標準性の主張を切り分ける |
| E4S29 | 連結和モノイド・ハンドル障害 | E4S16,27, SURG15–16 | 単位・結合・可換性と逆元、安定化・連結和・無限族の非含意 |
| E4S30 | 穿孔球面・エキゾチック4球体・残る問題 | E4S16,28–29 | 座標球除去・境界S³・埋込み障害を追い、smooth Schoenflies等を自動解決としない |
| E4S31 | 2系統のLean命題・定義の監査 | FML5–7, E4S1 | O/A/Hの量化、Hausdorff・コンパクト・第二可算・同値型・微分構造の比較 |
| E4S32 | 固定版のビルド・公理・kernelの再現 | E4S31, FML5–6 | toolchain/Mathlib/commit固定、sandbox・axiom closure・独立checker・Comparator、ログを保存 |
| E4S33 | Anthropic経路の依存と自然言語化 | E4S31–32, E4S17–23 | 公開コードの実際の定理依存を抽出、OpenAIと共通の数学・異なる補題を区別 |
| E4S34 | 全証明と6原稿の検証境界 | E4S16,24,26–30,32–33 | 定理単位の証拠台帳・相互比較・残余の明示。古典理論との接続、検証の再現報告 |

## 3. 文献・実装ゲート

- [OpenAI 12月4日版の6原稿とLean scope](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/381.md)、[Khovanov主原稿](https://www.alphaxiv.org/abs/2612.exotic-four-spheres-khovanov-homology)。
- [Anthropic系コード](https://github.com/manolesc/ExoticFourSphere/tree/5845c7a2c1838138f1b73a862cb7225736977f77)、[MIT検証資料](https://math.mit.edu/~drew/exotic4sphere/)。FML5–7の手順を適用する。
- Khovanov基礎は Khovanov, A categorification of the Jones polynomial、Bar-Natan, Khovanov's homology for tangles and cobordisms。4次元への拡張は[Morrison–Walker–Wedrich](https://arxiv.org/abs/1907.12194)、[Manolescu–Walker–Wedrich](https://arxiv.org/abs/2206.04616)、[公開講義資料](https://www.math.ucdavis.edu/~egorskiy/Lasagna/)を入口とする。
- 非可換モノポールの古典的背景は[Feehan–Lenessの概説](https://arxiv.org/abs/dg-ga/9709022)、Donaldson–Kronheimer、Morgan、Yamabe問題のLee–Parker概説。2026年の計数を古典的PU(2)モノポールの既成定理と同一視せず、原稿・形式コードの実際の定義に従う。
- 設計段階は概要・公開資料の確認まで。着手前に6原稿の全文とLean依存を棚卸しし、原典の定理番号・版・仮定・結論・既存前提を照合する。未導入の代数幾何、圏論、解析に大きな不足がある場合は補講へ分離し、必要に応じ講数変更。核心証明を未検証の外部入力として隠さない。
- 完了条件は[執筆規約](../DREAM_THEATER_AUTHORING_STANDARD.md)に従い、各講A4/B3/C1以上・詳細解答、数学と読者粒度の別観点査読、実在アンカー・依存・公開目次・CI。全原稿の証明を実際に再構成できない場合は未完了範囲を明記する。形式証明の再現と自然言語の証明査読は別のゲート。
- 設計のみのためplansに置く。初回実装時にplans_progressへ移動しmanifestを登録する。章・DAG・公開目次の先行登録はしない。
