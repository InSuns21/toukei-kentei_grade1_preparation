# DREAM THEATER — 一般化Poincaré予想・微分トポロジー 横断履修ルート（基礎96講＋研究講読34講案）

2026-11-29 分冊。旧ファイルパスを維持するが、これは設計上の依存ルートであり、実装PLAN・進捗の正本ではない。6系列96講の講義ID・講数を維持し、個別PLANの全講に直接前提候補、証明責務、例・演習・図の企画を割り当てた。

## 0. 中心問いと到達点

閉n次元ホモトピー球面が標準球面と同相か、PL同相か、微分同相かを区別する。3次元のHamilton–Perelman証明（別PLANのPCP）を繰り返さず、n>=5と4次元の別次元における位相的証明を学ぶ。これは3次元予想の別証明ではない。

| 対象 | 目標と停止線 |
|---|---|
| n>=6 の滑らかなホモトピー球面 | 二円板貼り合わせへの還元、h-cobordismとAlexander trickから位相同相を再構成。境界球面の微分同相が円板内へ滑らかに延長するとは限らない |
| n=5 | 6次元以上のh-cobordismを5次元の穿孔コボルディズムへ誤適用しない。Smaleのn>=5定理とKervaire–MilnorのTheta_5=0の証明入力を個別に追う |
| n>=5 の一般TOP/PL | 滑らかさを暗黙に仮定せず、Stallings・Zeeman・高次元TOPの結果との関係を区別。一般TOPの全証明は原典定理を引用 |
| n=4 TOP | Freedmanの単連結閉4多様体分類からホモトピー4球面がS^4と同相であることを証明。disk embeddingとCasson handleを研究講読する |
| n=4 DIFF | Donaldson・Seiberg–Witten理論の具体的成果を学ぶ。2026年12月にエキゾチックS^4の存在を主張する論文と二系統のLean証明が公開され、第三者の形式検証報告もある。数学的解釈・随伴論文の検証は区別する。一般のエキゾチック4多様体やexotic R^4の存在だけからエキゾチックS^4の存在は従わない |
| n>=5 DIFF | MilnorのエキゾチックS^7等、滑らかな一般化予想は全次元では成立しない。Theta_nの理論を理解する |

単連結だけではn>=4で球面とならない。CP^2、S^2×S^2を比較し、単連結かつ球面と同じ整数ホモロジー→ホモトピー球面の導出にはHurewicz/Whiteheadを用いる。

2026-12-13 研究状況更新: [SURGの第5節](../plan_done/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md#5-4次元への境界と2026年12月の研究更新)に一次資料・形式証明の範囲・高次元との境界を集約し、DIFF4D20に研究への接続を置く。既存6系列96講の構成・ID・依存方向は維持し、[E4S](DREAM_THEATER_EXOTIC_FOUR_SPHERE_PROOF_STUDY_PLAN.md)（研究講読34講設計案）を発展ルートとして追加する。合計130講案（原典・依存監査後に再校正）。位相的Poincaré予想の証明責務はTOP4D19のままとする。

## 1. 既存正本の再利用

| 既存／計画済 | 再利用 | 新系列が所有する残差 |
|---|---|---|
| TOP1–7、GEO1–9 | 位相、多様体、接束、微分形式、de Rham | ATOP（別PLAN）で基本群・特異鎖・双対、HTOPで高次理論 |
| ATOP1–42、M3T1–12（計画済） | van Kampen・CW・特異コホモロジー・Poincare双対、3次元ハンドル体・Dehn手術 | 本PLANで再新設しない。MORSの一般次元ハンドルとTOP4DのKirby計算のみ追加 |
| CATB7-01〜05（既存計画）、CATB8必要箇所 | 複体、導来関手、符号 | HTOP10のフィルトレーション・スペクトル系列、CBOの幾何的鎖複体 |
| VAR11–12（completed） | minimax・Morse指数 | Morse補題、ハンドル付着、MorseホモロジーはMORSが担当 |
| GBG1–30（completed） | 主束・接続・Chern–Weil・特性類・ASD・BPST・spin | DIFF4DはASD/SWの変形複体、モジュライ、指数、4次元不変量。GBG27–30を根拠に指数定理やUhlenbeck compactnessが証明済みとはしない |
| GA1–9、GPDE、関数解析、LREP必要箇所 | 楕円型理論、調和形式、Bochner、表現 | 4次元ゲージ特有のslice、コンパクト性、gluing |
| HOD1、KAH1、CAG | Kähler曲面・Hodge理論・複素曲面 | SWのKähler例へ応用。CYC/HCP全講は必修にしない |
| GW1、FLOER1-01〜05（別計画） | Fredholm、横断性、非コンパクト端、gluingの類似 | 対象が異なる。Lagrange Floerの定理を4次元ASD/SWへ流用しない。全Floer履修は必修にしない |

監査はmainの系列一覧・plans/plans_progress・GBG/VARのmanifest・HMS/FLOER計画および先行PRの設計との照合。全本文・knowledge.yamlの独立再査読ではない。執筆時に各結果の実在するstable anchorと証明範囲を照合し、直接prerequisiteを最小化する。既存IDおよび前回提案10系列と新規6系列の衝突はない（着手時再確認）。

## 2. 教科書・公開講義・原典による校正

| 系列 | 文献 | 設計判断 |
|---|---|---|
| [HTOP](../plan_done/DREAM_THEATER_HIGHER_HOMOTOPY_THEORY_PLAN.md) | [Hatcher, Algebraic Topology Ch.4](https://pi.math.cornell.edu/~hatcher/AT/ATchapters.html)、May, A Concise Course in Algebraic Topology | 相対群→Whitehead/Hurewicz→安定化。全高次ホモトピー群計算は対象外 |
| MORS/CBO | Milnor, Morse Theory; [Lectures on the h-Cobordism Theorem](https://press.princeton.edu/books/paperback/9780691273723/lectures-on-the-h-cobordism-theorem)（Morse関数による完全な証明）、Hirsch, Differential Topology; Smale, Generalized Poincaré's Conjecture in Dimensions Greater Than Four | 横断性からハンドル相殺までを閉じる。Wの次元と境界の次元を分ける |
| [SURG](../plan_done/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md) | [Ranicki, Algebraic and Geometric Surgery](https://academic.oup.com/book/9774)、Wall, Surgery on Compact Manifolds; Kervaire–Milnor, Groups of Homotopy Spheres I | 幾何的手術、normal maps、L理論、構造集合を分離。5次元・Theta_nは個別責務 |
| [TOP4D](../plan_done/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md) | [Gompf–Stipsicz, 4-Manifolds and Kirby Calculus](https://doi.org/10.1090/gsm/020)、[Freedman–Quinn, Topology of 4-Manifolds](https://www.jstor.org/stable/j.ctt7ztz2d)、[Powellのdisk embedding講義資料](https://www.maths.gla.ac.uk/~mpowell/freedmannotes.html)、[Powell–Ray–Teichner, The 4-dimensional disc embedding theorem and dual spheres](https://doi.org/10.1007/s00029-025-01069-y) | finite towerと無限Casson handle、代数的／幾何的双対の区別。現代の証明修正も反映 |
| [DIFF4D](../plans_progress/DREAM_THEATER_FOUR_MANIFOLD_GAUGE_THEORY_PLAN.md) | [Donaldson–Kronheimer, The Geometry of Four-Manifolds](https://academic.oup.com/book/52942)、[Morgan, The Seiberg–Witten Equations and Applications](https://press.princeton.edu/books/paperback/9780691025971/the-seiberg-witten-equations-and-applications-to-the-topology-of)、[Moore, Lectures on Seiberg-Witten Invariants](https://link.springer.com/book/10.1007/978-3-540-40952-6)、[Stipsicz mini-course](https://ttss.math.gatech.edu/stipsicz-mini-course/) | ASDとSWを別の解析系として扱う。SWの具体例で位相分類と微分分類の相違を学ぶ |

公開目次・出版社の内容紹介・講義案内・論文abstractを照合した設計であり、市販書全頁の精読ではない。証明の出典は実装時に版・節・定理番号で確定し、本文・演習の転載はしない。

## 3. 講数確定

| 系列 | 内容 | 講数 | 主な入口 |
|---|---|---:|---|
| [HTOP](../plan_done/DREAM_THEATER_HIGHER_HOMOTOPY_THEORY_PLAN.md) | 高次ホモトピー理論 | 14 | ATOP1–42（独立PLAN、必要箇所のみ）、CATB7必要部分 |
| [MORS](../plan_done/DREAM_THEATER_DIFFERENTIAL_TOPOLOGY_MORSE_PLAN.md) | 微分トポロジー・Morse理論・ハンドル | 14 | GEO1–9、ATOP1–3,10–22,26（必要箇所）、VAR11–12（変分法の既習部分） |
| [CBO](../plan_done/DREAM_THEATER_COBORDISM_THEORY_PLAN.md) | コボルディズムとh/s-cobordism | 12 | MORS、HTOP1–6、ATOP16–22,28–37,42（必要箇所） |
| [SURG](../plan_done/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md) | 高次元手術理論・エキゾチック球面 | 16 | CBO、HTOP7–14、GBG20–24（特性類） |
| [TOP4D](../plan_done/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md) | 4次元位相トポロジーとFreedman理論 | 20 | MORS、ATOP、M3T（Dehn surgery等）、CBOの定理境界、SURG1–4（高次元との比較） |
| [DIFF4D](../plans_progress/DREAM_THEATER_FOUR_MANIFOLD_GAUGE_THEORY_PLAN.md) | 滑らかな4次元多様体とゲージ理論 | 20 | TOP4D1–8,17–20、GEO/GA、GBG20–30、VAR、関数解析・GPDE、LREP必要部分 |
| | **基礎小計** | **96** | ATOP/M3T等の既存計画を除く |
| [E4S](DREAM_THEATER_EXOTIC_FOUR_SPHERE_PROOF_STUDY_PLAN.md) | エキゾチック4次元球面の証明研究講読（発展） | 34（案） | TOP4D19、SURG16、DIFF4Dの必要章、FML5–7等 |
| | **総計** | **130（案）** | 基礎96＋研究34。既存FMLは別計上 |

2026-11-29の基礎系列の計数（以下はE4S追加前の履歴）：暫定80講案から96講へ変更。高次ホモトピー+2、微分トポロジー/Morse+4、手術+2、TOP4D+4、DIFF4D+4。4次元のKirby計算・円板埋め込み、ゲージ理論の解析を一括の紹介講で済ませず、横断性・次元条件・n=5の独立責務を置いた。FOUR FRONTIERS172講と合算268新設講。既存RHP34を含め302、既存CATB7の5講をさらに含め307（先行PLANと同じ計数条件）。


## 5. 依存関係と並行着手

```text
既存TOP/GEO → ATOP（別PLAN） → HTOP1–6 → HTOP7–14
                      └──────→ MORS1–14 → CBO1–12 → SURG1–16
ATOP → M3T（別PLAN） ───────────────→ TOP4D1–20
MORS/CBO/SURGの必要箇所 ───────────────→ TOP4D
GBG/GA/GPDE/LREP + TOP4D基礎 ─────────→ DIFF4D1–20
SURG16 / TOP4D19 / DIFF4D必要章 / FML5–7 → E4S1–34（発展）
```

- MORS1はGEO3等の完成済み前提から着手可能（ATOP全体を待たない）。MORSの交叉・Morse複体はATOPの対応章完成後。HTOP1はATOP2–9,18等の必要前提が揃ってから。次数1のHurewiczはATOP26、高次のHurewiczはHTOP6。M3T11への入力はHTOP6。
- HTOPとMORSは並行可能。CBOの証明はMORS14の次元制約を参照。SURG1–4はCBO全講を待たず、framingとハンドルの必要章から先行できる。SURG12はn=5の証明を既存CBO12から形式的に推論しない。
- TOP4D1–6とDIFF4D1–3は前提が揃った時点で先行できる。TOP4D13–18は高次元手術が4次元で失敗する位置を明記。DIFF4D9/17/19に必要なTOP4D分類、交叉形式は実装済み箇所へリンク。
- M3TのDehn手術とTOP4DのKirby calculus、PCPのRicci手術とSURGの位相的手術を区別する。
- いずれも未完成の章から定理を引用しない。別PLANが未マージの場合は着手時に依存を再確定。

## 横断接続の確認

3次元は[FOUR FRONTIERS横断ルート](../plans_progress/DREAM_THEATER_FOUR_FRONTIERS_PLAN.md)の[PCP](../plan_done/DREAM_THEATER_PERELMAN_POINCARE_PLAN.md)、高次元は[CBO](../plan_done/DREAM_THEATER_COBORDISM_THEORY_PLAN.md)・[SURG](../plan_done/DREAM_THEATER_HIGH_DIMENSIONAL_SURGERY_PLAN.md)、4次元TOPは[TOP4D](../plan_done/DREAM_THEATER_FOUR_MANIFOLD_TOPOLOGY_PLAN.md)、4次元DIFFは[DIFF4D](../plans_progress/DREAM_THEATER_FOUR_MANIFOLD_GAUGE_THEORY_PLAN.md)を正本とする。HTOP6はM3T11に必要。講義開始・完了は個別PLANで判断し、6系列全96講一括完了条件は廃止する。全原典の独立再査読や章実装は今回の対象外。
