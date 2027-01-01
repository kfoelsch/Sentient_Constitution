# Def.C-S10.3 - ja

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 システム的

<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 群の構成要素: [システム的影響と捕捉](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- 併読:
  - [システム的重大性](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [依存](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [リスク](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [連鎖的障害](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [重大性](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*平易に言えば、システムが相互作用し依存し合うことから生じる影響であり、単独の部分の影響ではない。*

- **定義**
  - **範囲内:**
    - **システムの相互作用と依存関係から生じる影響を含み、次のものを含む [依存](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - 二つ以上の構成要素の相互作用;
      - 依存に伴うシステム間の伝播;
      - 構成要素と依存関係の間のフィードバック;
      - 個々には閾値未満の影響の累積.
    - 規則：システムの相互作用と依存関係から生じる影響を評価する。
    - 抗弁不可：単独の影響だけではシステム的相互作用を立証しない。
  - **範囲外:**
    - 相互作用のない単一要素の影響;
    - 依存によるシステム間伝播のない影響.
<a id="systemic-a"></a>
- **測定と評価**
  - **主要尺度：** [継続性の測定群](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *感受性ある存在とシステムは、生態学的に、確実に、障害を越えて存続できるか。*

    **主要評価：次の間の相互作用を追跡する**
    - 構成要素;
    - 依存関係 [依存](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - それらの間のフィードバックループ.

    単独分析が次に関わる重大な相互作用経路を過小評価するとき、追跡を適用する:
    - [重大性](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [リスク](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [システム的重大性](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - 補助尺度：単一要素分析が見逃す相互作用を示す尺度:
    - [システム的重大性](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [依存](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [連鎖的障害](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [重大性](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    二次評価：主要所見の確認では、事案に関連する各尺度を使い、相互作用と伝播の所見を重大性とリスクの審査に組み込む。各部分が単独で正常に見えても審査を止めない。
<a id="systemic-c"></a>
- **満たすべきこと**
  - 一次的失敗：単一要素が閾値を超えないというだけでシステム的パターンを除外すること。これには以下が含まれる:
    - 構成要素ごとに評価し相互作用を評価しないこと;
    - 依存による伝播を評価しないこと;
    - 累積が重大なのに閾値未満の影響を個別にのみ評価すること.
  - 二次的失敗：[システム的重大性](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality)または共同の定義群の規律が相互作用と伝播の評価を求めるのに、単一要素の分析で評価を終えること。

---
