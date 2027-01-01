<!-- locale: ja -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. システムクラスの判定

<details>
<summary><strong><span style="color: #2563eb;">出典</span></strong></summary>

- **主題の参照先:**
  - [§3](#3-how-to-classify-a-system) (*システムの分類方法* — 第三章 (*基礎定義*) 意味を定め、本サブコアが適用する).
  - [§6](#6-dependency-types-dep-ap) (*依存の種類* — 本カタログと二軸をなす).
- **下流:**
  - **各システムクラスの規則:** [§5 システムクラスの試験](#5-the-system-class-tests).
  - **システムクラスに伴う事項:** [§7 各システムクラスの義務](#7-duties-for-each-system-class); [§8 再分類](#8-reclassification).
- **併読:**
  - **定義:**
    - [重大な影響](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [重大性](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [分類に応じた統治](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **実装用語:**
      - [リスク](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [依存](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [連鎖故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [存亡リスク](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [システム的](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [システム的重大性](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [システム分類記録](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **関連節:**
    - [第十六章 §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*審理機関の重大性区分A/B/C/L/P、文字の対応のみ*).
    - [サブコア9-A §6 管理者としての分類](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSSは影響クラスとDep-A / Dep-Bに従い、クラスCは条件付き).

</details>

<br>

*簡単に言えば、これはシステム分類の第2段階である。リスクの結果から始め、各クラスと比較し、該当する最高のものを採る。*

本節は次に従って評価したリスク、影響、依存を用いる： [§3 システムの分類方法](#3-how-to-classify-a-system) そしてシステムの**影響クラス**、すなわち影響の深刻さと構造性、および負う共通の段階的義務を判定する。次の順序で進める：

1. **まずリスクを試験する：** 年間リスク下のLEQUが最低クラスを定める ([§4.1 リスク線](#41-risk-line)).
2. **他の試験を適用する：** クラスAから始め ([§5.1 クラスA](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) クラスPまで下げる ([§5.5 クラスP](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **該当する最高を採る：** 複数のクラスが適合し得る場合、**該当する最高の**分類を適用する。信頼できるリスクが次に及ぶ場合に用いる。
   - **生存に不可欠な** システム
   - **基盤的な** インフラ
   - **大規模な** 存在の福利
4. **不確かな場合：** 解決まで合理的に考えられる最高クラスで統治する ([CS-8.305 §1.2 分類と存亡リスク](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
