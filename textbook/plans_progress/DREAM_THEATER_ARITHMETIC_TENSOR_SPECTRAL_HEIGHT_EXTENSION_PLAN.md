# DREAM THEATER 算術テンソル幾何の発展：同時アデール比較と絶対スペクトル高さ

構成確定日: 2026-12-19 JST
状態: 進行中（[ATX系列manifest](../dream-theater-series/ATX.yaml)を正本とする）
系列ID: ATX（初回着手時にID衝突なしを確認）
講数: **全48講（ATX1–48）**

## 1. 目的と責務分担

12/14公開の一般理論2稿を応用系列ごとに複製しないための共通発展系列。既存[ATG76講](../plans_progress/DREAM_THEATER_ARITHMETIC_TENSOR_GEOMETRY_PLAN.md)は12/11版の二誤差・算術移送・アデール比較・Hodge/周期を所有し、講数・章IDを変更しない。ATX1–28は同時アデール比較・読み出し・局所jet計算、ATX29–48は絶対スペクトル高さ・濾過jet体積・独立次数の一般定理を所有する。同じ主張を二重に定理化しない。

入口はATG1–40の必要結果（特に7–16/27–40）、ANFの局所次数・格子、TSP/MMXの一般スペクトル、DIOG23–28のWitt/算術jetおよび必要なLA/AG/CA。ATG41–76・SCHの周期/Hodge応用は必修ではない。ATXとATG後半を並行実装・履修できるよう別系列とする。ATXはABC/VJT/AHL/ERHの応用結果に依存しない。ERH60講の12/11版はATG40からの比較を使い、ATXを一律必修にしない。ABC/VJTの既存計画を無断で依存増加させず、後発の強い定理を実際に用いる際にATXへ参照する。ERHで既習となる一般比較・凸性の重複は着手時にATG/ATXの正本へ参照し、ERH固有の有限読み出し・圧力・桁回路はERHに残す。

[AHL](../plans/DREAM_THEATER_ARTIN_HOLOMORPHY_FROBENIUS_CORRELATIONS_PLAN.md)ではLiu arXiv:2612.28560v1 §4が使うTheorem 8.4、Lemma 6.18(a), 9.6, 9.10をATX37・40–45から参照する。AHLはFrobenius相関への適用と判別式・carry・主項の整合を担当し、ATXの一般定理の再証明をしない。ATX48の全完了をAHL初期講の着手条件にしない。

## 2. 固定資料

- OpenAI, [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026), 162頁。main.texのA–Nを設計基準。
- OpenAI, [Absolute spectral height inequalities on the projective line](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026), 207頁。main.tex §§1–10と主要定理を照合。
- 標準基盤は既存ATG/DIOG PLANの文献（Landsberg、Strassen、Bombieri–Gubler、Neukirch、Hindry–Silverman等）を再利用。新研究定理の正しさを標準書の既成結果から推定しない。今回の確認は原稿のTeX目次・Liuの明示的引用。全証明の独立再計算・形式化範囲の全件同定は未実施。

## 3. 講義構成

| ID | 原稿対応 | 中心問い | 証明責務 |
|---|---|---|---|
| ATX1 | 同時比較 A1 | 同時アデール比較と代数閉包 | ATG40の局所次数・同一汎関数の選択を拡張 |
| ATX2 | A2 | 同時配置の凸性 | 支持関数と複数配置の同時評価、ATG39の再利用 |
| ATX3 | A4 | Gauss付値と係数抽出 | 多項式係数とNewton切断 |
| ATX4 | A5 | Newton切断付き高さ不等式 | 非零係数・変形・高さ |
| ATX5 | B1–B3 | tapと有限切断 | 切断・混合・sector・context・増分 |
| ATX6 | B4–B7 | 錐値とエントロピー | 存在・三角変換・算術不等式 |
| ATX7 | C1–C3 | プローブの付着と供給 | seed・cut rule・局所条件 |
| ATX8 | C4–C5 | 長さ・欠損・容量 | 次数制約と欠損下界 |
| ATX9 | C6–C7 | 証人とmodular格子 | pull・準同型での移送 |
| ATX10 | D1–D4 | 角度分解と接合 | 角度加法性・mask・読み出し |
| ATX11 | D5–D6 | 消失誤差と極限計算 | 商と極限の順序・有限モデル |
| ATX12 | E1–E4 | sector指定の回路 | fragment・term・gate・増分 |
| ATX13 | E5–E7 | 移動と整数shadow | tap変換・欠損伝播・誤差 |
| ATX14 | F1–F3 | 付値体の冪と有限環query | 有限環・通常値の復元 |
| ATX15 | F4–F7 | 局所極限とBose測度 | query則・運動量・対数測度 |
| ATX16 | G1–G3 | 運動量profileの格子 | 容量・比較query・単調性 |
| ATX17 | G4–G5 | scalar pullと任意角度 | 区間の逆変換 |
| ATX18 | H1–H3 | profileの積とmonomial定理 | 積・冪・cell・量化 |
| ATX19 | I1–I3 | 有限体の対数円と窓 | 尺度・周期・商 |
| ATX20 | J1–J3 | 多項式tensorのsensor | tentとseed・sensor公式 |
| ATX21 | J4–J5・Jgeometric | sensor安定性と同時増分 | score・floor・幾何値 |
| ATX22 | K1–K4 | 積の読み出し下界 | 調和平均・凸補正・次数 |
| ATX23 | L1–L4 | 線形対称性と次数射影 | 次数・行列式・射影 |
| ATX24 | L5–L6 | 単項式平均と半径 | 極限・厳密な窓増分 |
| ATX25 | M1–M2 | 有限体乗法の欠損 | shareと入力差 |
| ATX26 | N1–N3 | Witt窓の局所jet | DIOG23–28の基盤・重み・桁 |
| ATX27 | N4–N6 | jet probeとFrobenius衝突 | 容量・積則・係数 |
| ATX28 | N7・cost | 複数次数の同時容量 | 積への供給費用・依存監査 |
| ATX29 | 絶対高さ §1–2 | 絶対スペクトル高さの入力 | 射影直線・旗・二層・局所同時テスト |
| ATX30 | §3 | 最適計量と旗の重み | 半質量条件・安定化・最適高さ |
| ATX31 | §4.1–4.3 | 対称冪とpivot付値 | 行測定・角度・cost・overlap |
| ATX32 | §4.4–4.6 | 冪・周波数・窓の比較 | 極限・gate・tensorへの橋 |
| ATX33 | §5.1–5.3 | 無限素点kernelの積公式 | 同時上界・cascade・sensor |
| ATX34 | §5.4–5.6 | 多項式変形とtail除去 | 高さ比較・一様性 |
| ATX35 | §5.7–5.8 | 三角分解と相反kernel | 二つの分解とcontact |
| ATX36 | §6.1–6.4 | 任意次数jetの局所補正 | slot・容量・算術入力 |
| ATX37 | §6.5–6.8 | jet則と局所体積 | Lemma 6.18(a)・contact・prefix共通probe |
| ATX38 | §7.1–7.3 | 乗法gate木の較正 | 有限shadow・飽和 |
| ATX39 | §7.4–7.6 | markerと旗の偏極 | 周期完成・level・同一データ |
| ATX40 | §8.1・Theorem 8.4 | 濾過jetの体積比較の型 | 局所大域・次元・全素点・重み |
| ATX41 | §8.2–8.3 | 短い補助行と中立置換 | 非零性・局所条件 |
| ATX42 | §8.4–8.5 | graph計量と局所体積 | 無限・有限素点の評価 |
| ATX43 | §8.6・Theorem 8.4 | 任意計量と体積比較の閉包 | 重み付きframe・同一濾過・定数 |
| ATX44 | §9.1–9.2 | 対称冪による体積移送 | null profile・Lemma 9.6 |
| ATX45 | §9.3–9.4 | packet lineと共通濾過 | Lemma 9.10・9.11・切断carry・基底変更 |
| ATX46 | §9.5 | 単項式濾過のinterlacing | 絶対高さ主定理・量化 |
| ATX47 | §10.1–10.2・Theorem 10.2 | 代数的旗と独立次数 | 係数体変更・共通次数への特殊化 |
| ATX48 | §10.3–10.5 | 旗質量・埋込み・適用監査 | Lemma 10.3・CM型・AHLへの契約 |

## 4. 完成条件

- 初回着手時にplans_progressへ移しATX1–48をmanifestへ登録。未実装章を公開目次に先行登録しない。
- 各講の最小prerequisite、既存正本のstable anchor、原稿定理番号・条件・Lean宣言を確認。ATG/ERHの既存章と定理が重なる場合は使用箇所参照に置換し、必要なら着手前に講義境界を改訂する。
- 全主要定義の直接例、核心証明、A4/B3/C1以上の詳細解答、区分Cの全主要証明・全演習の再計算と別観点再読。有限例を一様定理の証明にしない。
- AHL入口のTheorem 8.4と上記補題は、局所体積・基底変換・同じ濾過・全素点の定数を閉じたことを独立のゲートとする。未証明入力は明記し下流の無条件定理へ昇格させない。
- chapter/knowledge/DAG・目次・CI・公開導線・応用への依存照合が完了後にplan_doneへ移す。
