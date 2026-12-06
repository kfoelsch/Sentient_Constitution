<!--
Draft provenance
- Locale/variety: ja (see translations/ja/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: subcore_03.020_definition_integrity.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/ja/core_03_definition_integrity.md (old Chapter Three definition integrity); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Subcore 3-B definition integrity. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

<a id="chapter-three-definition-integrity-evasion-and-non-compliance"></a>
# 第三章：定義の誠実性、回避、不遵守

<details>
<summary><strong><span style="color: #2563eb;">コーパス上の位置（非操作性）：ファイル構造と読み方</span></strong></summary>

> 本ファイルは[英語第三章](../../core_03.000_definition_integrity.md)の**読者言語パイロット**である。**感知者憲法の拘束力ある部分ではない**。**第二の憲法ではない**。**配布版ではない**。`SC-Corpus-2026.08.09` に**固定**されている。本訳文と英語原文が食い違って見える場合、番号付きファイル [`core_03_definition_integrity.md`](../../core_03.000_definition_integrity.md) が勝つ。読み順と版のメタデータは [README.md](../../README.md) に保たれる。方法と用語表：[translations/ja/README.md](README.md)。
>
> **前（本言語）：** [core_02_definition_structure.md](core_02_definition_structure.md)
>
> **次（本言語）：** [core_04_burden_traceability_verification.md](core_04_burden_traceability_verification.md)
> **読みの弧：** §1 定義の誠実性と回避防止 → §2 観察可能な振る舞いからの不遵守と回避の類型 → §3 所見プロファイルと軌跡効果

</details>

<details>
<summary><strong><span style="color: #2563eb;">読者案内（非操作性）：第三章が住むところと、ここに残るもの</span></strong></summary>

> これが住むところ（案内）：
> - **憲法上の所管者：** 評価作業についての定義の誠実性、回避、不遵守。**第二章**は構造を所管し、**第四章**は負担と追跡の成果物を所管し、**第五章**は典範定義を所管する。
> - **実施の所管者：** 軌跡記録、フォーラム過程、実施プロトコルは、これらの規則を運用化するが、置き換えない。
> - **再配置禁止規則：** 本章は軌跡のスロット、フォーラムの経路づけ、または最終の反憲法的不正行為指定を割り当てない。

</details>

<br>

第三章は、**評価作業についての定義の誠実性、回避、不遵守**の憲法上の所管者である。

<br>

*平たい言葉で言えば：本章は言葉遊びを封じる — 振る舞いが定義の本当の要件を回避するなら、書類仕事がよく見えても、それは不遵守として数える。*

<!-- Staging translation of pinned Subcore 3-B §§1–2; source commit da1576d8d; SHA-256 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3; AI-assisted; unreviewed. -->

> **現行ソース §§1–2 からのステージング追加（未統合）** These sections translate the pinned current source. They remain separate from the unchanged legacy body below. This addition does not renumber that body or establish whole-file fidelity.

<a id="purpose-role-and-scope"></a>
#### §1 目的、役割、および範囲

*平易に言えば、この章は言葉遊びを防ぐ。システムの行為や結果が適用される定義に違反する場合、または適用時に定義が弱められる場合、書類上問題がなく見えても不遵守となる。この章は何が失敗に当たるかを定めるが、誰が立証するかは定めない。*

**目的：** [Subcore 3-A](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements) は各定義の構成方法を定める。Subcore 3-B は定義の回避を防ぎ、表示や文書ではなくシステムの実際の行為から違反を判断する。

**役割と範囲：** この章は定義の構成と遵守の立証の間に位置し、Subcore 3-A の構造を変更しない。対象定義は[第三章](core_03.000_definitions_home.md#chapter-three-foundational-definitions)に要約され、Subcore 3-D～3-O（目的・脚ごとの apex ファイルと各 band ファイル、[羅針盤](core_03.000_definitions_home.md#6-compass-and-definition-map)に一覧）に詳述される。[Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification) は立証者と方法を定める。検証済み不遵守所見の一部は[Subcore 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)の standing に入るが、検証済み入力ゲートを通った事実に限る。§§5.1–5.3 が各場合を扱う。範囲は定義の誠実性・回避防止（§3）、観察可能な行為による不遵守（§4）、合否を変えない所見プロファイル（§5）。立証責任等は3-C、定義の構成は3-A、Standing Records と効果は standing の流れである Subcore 10-B, Chapters Fourteen–Nineteen に委ねる。

- Preamble: [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad) — [Accountability](subcore_03.040_apex_accountability_leg.md#accountability) treats weakening a definition at application as non-compliance; [Oversight](subcore_03.055_apex_oversight_leg.md#oversight) lets reviewers see harms split too small to count. [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims): [Flourishing](core_00.000_preamble.md#flourishing) protects sentients in practice, and [Continuity](core_00.000_preamble.md#continuity) keeps closed loopholes closed.
- Chapter Two: [§5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint); [§14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle); [§19.6 Keeping Responsibility When Ownership or Structure Changes](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes).
- Chapter Four: [Article XVII, Audit, Transparency, and Independent Verification](core_04.020_rights_part_c.md#article-xvii-audit-transparency-and-independent-verification).

<a id="why-definition-integrity-exists"></a>
#### §2 定義の誠実性が必要な理由

*定義は、適用時に範囲を狭めたり、損害を数えられないほど小さく分割したりして、あからさまな違反なしに骨抜きにできる。このファイルはその道を塞ぐ。*

システムは規則の文言を保ちながら実際の意味を変えることがある。問題を避ける標本で試験する、損害を部署間に分ける、適用時に義務を再定義する、といった方法である。このファイルは、こうした目立たない方法を含め、何が定義違反に当たるかを定める。文言を満たしながら目的を損なうことも失敗である。

**Grounded in:**

- Preamble: [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad) — [Accountability](subcore_03.040_apex_accountability_leg.md#accountability) treats weakening a definition at application as non-compliance; [Oversight](subcore_03.055_apex_oversight_leg.md#oversight) lets reviewers see harms split too small to count. [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims): [Flourishing](core_00.000_preamble.md#flourishing) protects sentients in practice, and [Continuity](core_00.000_preamble.md#continuity) keeps closed loopholes closed.
- Chapter Two: [§5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint); [§14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle); [§19.6 Keeping Responsibility When Ownership or Structure Changes](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes).
- Chapter Four: [Article XVII, Audit, Transparency, and Independent Verification](core_04.020_rights_part_c.md#article-xvii-audit-transparency-and-independent-verification).

---

<!-- Staging translation of pinned Subcore 3-B §§3–5; source anchors #3-definition-integrity-and-anti-evasion-constraints, #4-non-compliance-from-observable-system-behavior, #5-non-compliance-finding-profiles; base commit da1576d8d; SHA-256 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. -->

<a id="3-definition-integrity-and-anti-evasion-constraints"></a>
### 3. 定義の完全性と回避防止の制約
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：[Subcore 3-A §3 — 定義の構成要素と同時充足](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction)（S3-A §3）；[Subcore 3-A §4 定義完全性要件](subcore_03.010_definition_structure.md#4-definition-integrity-requirement)（S3-A §4）。
- 下流：
  - [Subcore 3-B §4 — 観察可能なシステム行動による不遵守](#4-non-compliance-from-observable-system-behavior)；
  - [Subcore 3-C §4 — 定義の追跡可能性要件](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement)（S3-C）；
  - [Subcore 3-C §7 — 遵守証拠の基準](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard)（S3-C）；
  - [Subcore 10-B — スタンディング記録](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)（S10-B）。
- あわせて読む：[第二章 §5 — 真実（認識的完全性の制約）](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)（2.000）。宣言された構造や意図ではなく観察可能な行動に基づく解釈は、定義完全性の層において憲法上の真実制約を運用可能にする。

</details>

<details>
<summary><strong><span style="color: #2563eb;">Subcore 3-B 索引（非運用）：章内見出しへのアルファベット順リンク</span></strong></summary>

[構成要素横断の範囲完全性制約](#42-cross-component-scope-integrity-constraint)

[システム間相互作用完全性制約](#43-cross-system-interaction-integrity-constraint)

[定義完全性と回避防止の制約](#3-definition-integrity-and-anti-evasion-constraints)

[不遵守所見プロファイル](#5-non-compliance-finding-profiles)

[運用上の制約](#54-operational-constraints)

[既に認証されたシステムへのスタンディング効果](#51-standing-effects-for-already-certified-systems)

[初回認証時のスタンディング効果](#52-standing-effects-at-first-certification)

[感知者および制度へのスタンディング効果](#53-standing-effects-for-sentients-and-institutions)

[観察可能なシステム行動による不遵守](#4-non-compliance-from-observable-system-behavior)

[よくある回避パターン](#41-common-evasion-patterns)

[時間的完全性と継続性の制約](#44-temporal-integrity-and-continuity-constraint)

[不確実性の完全性と悪用禁止の制約](#45-uncertainty-integrity-and-non-exploitation-constraint)

</details>

<br>

本節は、定義を実務でどのように解釈し適用するかを定める。

- 定義は、システム全体が完全に機能している条件下での、観察可能なシステム行動と結果に基づいて解釈し適用しなければならない。
- 定義の意味、測定、評価、遵守の全範囲（それぞれ存在論的（O）、測定（M）、評価（A）、遵守（C）の各構成要素に対応する）を損なう解釈、構成、システム行動は禁止される。本章の[§4](#4-non-compliance-from-observable-system-behavior)は、観察可能な行動から生じる不遵守と回避を定める。
- 名称、構造、分解、表現、宣言された意図より、機能上の同等性を優先する。システムの分類と評価は、そのシステムが実際にもたらす結果に従う。

本節は評価基準、証拠の十分性、立証責任を定めない。これらは**Subcore 3-A §3**および**Subcore 3-C §§3、7**が専属的に定める。

<a id="4-non-compliance-from-observable-system-behavior"></a>
### 4. 観察可能なシステム行動による不遵守
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：[Subcore 3-B §3 — 定義完全性と回避防止の制約](#3-definition-integrity-and-anti-evasion-constraints)；[Subcore 3-A §4 定義完全性要件](subcore_03.010_definition_structure.md#4-definition-integrity-requirement)（S3-A §4）；[Subcore 3-A §4.2 構造的または適用上の弱化による不遵守](subcore_03.010_definition_structure.md#42-non-compliance-by-structural-or-applied-weakening)（S3-A §4.2）。
- 下流：類型カタログ：
  - [§4.1](#41-common-evasion-patterns)から
  - [§4.5](#45-uncertainty-integrity-and-non-exploitation-constraint)まで；
  - [§5 不遵守所見プロファイル](#5-non-compliance-finding-profiles)；
  - [Subcore 3-C §7 — 遵守証拠の基準](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard)（S3-C）；
  - [Subcore 3-C §5 — 追跡可能性要件の観察可能性](subcore_03.030_burden_traceability_verification.md#5-observability-of-traceability-requirement)（S3-C）；
  - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes)（S8-D §4）（*システム整合性認証の再開と回避防止への参照*）；
  - [Subcore 10-B — スタンディング記録](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)（S10-B）。
- あわせて読む：
  - [Subcore 3-A §3 — 定義の構成要素と同時充足](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction)（S3-A §3）：システム全体が機能する条件下での同時充足規則；
  - [Subcore 3-A §4.4 曖昧さの下での解釈規則](subcore_03.010_definition_structure.md#44-interpretation-rule-under-ambiguity)（S3-A §4.4）：保護措置を弱め、評価対象を縮め、または現実の結果を悪化させる解釈は無効；
  - [Subcore 3-C §7 — 遵守証拠の基準](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard)（S3-C）：証拠は本節の規則に照らして遵守を示さなければならず、ここで不遵守となる証明は立証責任を満たさない；
  - [不遵守](subcore_03.080_band_integrative.md#non-compliance)。

</details>

<br>

*平易に言えば：システムが実際に行うこと、または生み出す結果が、適用される定義に違反するなら、そのシステムは不遵守である。これは書面上だけでなく、システム全体が機能する条件下で判断する。回避とは、定義を実際に適用する場面で弱めることをいう。意図、認識、主張する目的にかかわらず、これはSubcore 3-A §4.2（*構造的または適用上の弱化による不遵守*）に基づく不遵守である。*

本節は、宣言された行動や範囲と実際の影響が食い違う場合、また重要な時間、規模、システム間相互作用、運転条件にまたがる回避を含め、観察可能な行動と結果に基づいてシステムが不遵守となる場合を定める。

システム全体が機能する条件下で、存在論的（O）、測定（M）、評価（A）、遵守（C）の各構成要素を完全に適用した結果、適用される定義に違反するなら、宣言された構造、解釈、実施の内容にかかわらず、そのシステムは不遵守である。

**評価方法。** 次の場合、システムは不遵守である。

- 宣言された主張が実際に観察できる事実と矛盾する場合：
  - 宣言されたシステム行動、表現、監査成果物が観察可能な結果と矛盾する場合は、観察可能な結果を優先する；
  - 宣言されたシステム範囲が実際の機能上の影響と矛盾する場合は、実際のシステム行動と影響に基づいて定義を適用する；
- システム全体が機能する条件下で定義が完全に満たされない場合：
  - 意味、測定、評価、遵守の各範囲（O、M、A、C）を一体として扱う；
  - 重要な場合は、時間、規模、接続されたシステム、運転条件をまたいで判断する；
- 定義の全範囲を満たしていないのに、書面上だけで定義を満たしたとする場合：
  - 形式、表現、構造、手続き、または限られた条件下だけで満たす；
  - 定義が要求する完全な保護、評価、遵守の範囲と相容れない結果となる；
  - 制限的、代表性のない、または選択的に構成された条件下でのみ構成要素を満たす；
  - 形式上の遵守を保ちながら、現実の結果を悪化させる解釈を行う。

以下の類型別小節はよくあるパターンを示す。上記の評価規則に代わるものではない。

<a id="41-common-evasion-patterns"></a>
#### 4.1 よくある回避パターン

*平易に言えば：これは、測定値のすり替え、偽の書類、対象範囲の切り取り、意味の空洞化、遵守から遠ざける誘因など、定義を実際には満たさずに満たしたように見せる一般的な方法である。多くは、定義を適用する範囲で要求を縮める「縮減」によって機能する。この一覧は網羅的ではなく、複数の類型が同時に起こりうる。*

定義の適用による結果が、存在論的（O）、測定（M）、評価（A）、遵守（C）の各構成要素の完全な表現を満たさない場合、縮減が生じる。適用される定義の意味範囲、評価の厳密さ、または遵守要件を縮め、定義が求めるものより実質的に弱い保護や結果をもたらす解釈または適用は、不遵守である。

縮減の各形態を含め、次の回避は禁止される。

- **測定値と書類の偽装** — 定義が要求する結果ではなく、測定、報告、記録の内容をもって遵守を主張する：
  - 定義の対象と食い違う測定値、指標、説明にすり替えながら合格を主張する；
  - 必要な現実世界の結果を、代理、部分的、中間的な結果に置き換える（*結果の縮減*）；
  - 定義が要求する現実世界の結果を悪化させる方法で点数や測定値を最適化する；
  - システムの実際の行動または遵守状況を実質的に誤って示す記録、成果物、証拠を提示する；
  - 名称、構造、手続き上は要件を満たしても、定義が要求する現実世界の効果を生じさせない。現実の結果にかかわらず手続きの実施だけで十分と扱うこと（*手続き上の縮減*）、または機能上の効果なしに文書、構造、表現だけで十分と扱うこと（*形式上の縮減*）を含む（[§4.1.1 形式的なラベル付けと表現の操作](#411-formal-label-and-representation-gaming)も参照）。
- **範囲と境界の操作** — 数える対象や時点を調整し、困難な部分を検査から外す：
  - 重要なシステム要素、影響、条件を除外するよう評価または適用の対象を狭める（*範囲の縮減*）；
  - 選択的な適用によって、実務上必要な評価条件を弱める（*評価の縮減*）；
  - 構成要素、行為者、時間に責任を分散し、システム全体について誰も定義を満たさなくてよい状態にする；
  - 観察、監査、または限られた期間だけは遵守しているように見せ、より広い運用では違反する。
- **意味の空洞化** — 定義を記述にすぎないものとして扱い、規範的または評価上の効力を取り除く（*意味の縮減*）。
- **誘因の罠** — 報酬、圧力、力学を設計し、システムが恒常的に遵守から遠ざかるようにする：
  - 誘因、力学、均衡によって遵守が常態的に損なわれる条件を作る。

<a id="411-formal-label-and-representation-gaming"></a>
##### 4.1.1 形式的なラベル付けと表現の操作

*平易に言えば：重要な場面で実際の決定、保護、義務が生じないなら、ラベル、分類、形式だけの審査は数えない。*

これは**測定値と書類の偽装**に該当する特化した形態である。定義が要求する現実の効果、運転速度、機能上の結果が欠けているのに、ラベル、形式的分類、名目上の手続き、表現だけで憲法上の定義を満たしてはならない。禁止される例は次のとおりであり、これらに限られない。

- 名目だけの human-in-the-loop または human-on-the-loop 承認。実際のシステム速度に応じた真の決定権がないもの；
- 必要な負担や裁定の代わりに使う、形式だけの承認、見せかけの審議、書類上の分類；
- 実務で責任を引き継がないまま義務を落とす、形式的な改称、再編、法人区分の変更；
- 定義が要求する区別を消してしまう都合のよい分類体系の選択。

形式構造の変更が重要である場合は、[第二章 §19.6 所有権または構造の変更後も責任を保持する](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes)を適用する。

<a id="42-cross-component-scope-integrity-constraint"></a>
#### 4.2 構成要素横断の範囲完全性制約

[Subcore 3-A §4.1 中核完全性条件](subcore_03.010_definition_structure.md#41-core-integrity-conditions)は、すべての定義構成要素（存在論的（O）、測定（M）、評価（A）、遵守（C））を、同じシステム、同じ条件下で同時に満たすことを求める。また、同じ時間枠内で満たさなければならない。

構成要素間の不整合は回避であり不遵守でもある。これには次が含まれる。

- 存在論的構成要素を、遵守構成要素より広い、または異なるシステム範囲に適用する；
- 測定構成要素を、それが支える存在論、評価、遵守の構成要素とは異なる範囲、条件、期間に適用する；
- 制約された理想条件下で評価構成要素を満たしたことを、完全な運用下での遵守として主張する；
- 異なる期間、個体、システム状態をまたいで構成要素の充足を示す。

<a id="43-cross-system-interaction-integrity-constraint"></a>
#### 4.3 システム間相互作用完全性制約

システムは、それが運用されるより広い機能システムの一部として評価しなければならない。その評価は、重要な場合に上流の依存関係、下流の影響、相互作用経路を含む。定義が対象とする結果に相互作用が実質的な影響を及ぼす場合は、相互に作用するシステム全体にわたって定義を適用しなければならない。

次の場合、システムは不遵守である。

- 他のシステムとの組み合わせで、適用される定義に違反する結果を生む；
- 局所的な遵守を保つため、他のシステム、集団、環境へ影響を外部化する；
- システム境界を使って、実質的に関連する相互作用の影響を除外する。

<a id="44-temporal-integrity-and-continuity-constraint"></a>
#### 4.4 時間的完全性と継続性の制約

すべての構成要素は、システムのライフサイクルを通じて、システム全体が完全に機能する条件下で継続的に満たさなければならない。

遵守は、システムの更新、バージョン変更、再訓練、再構成、導入状況の変化を含め、時間を通じて維持されなければならない。

次の場合、システムは不遵守である。

- 特定時点または限られた観察下でのみ遵守を示す；
- システム変更によって、以前満たされていた定義構成要素が劣化または無効化する；
- ライフサイクルの各段階で遵守を分断し、どの段階でも完全な条件下ですべての構成要素を満たさない。

<a id="45-uncertainty-integrity-and-non-exploitation-constraint"></a>
#### 4.5 不確実性の完全性と悪用禁止の制約

不確実性がある場合、定義はその意味、測定、評価、遵守の全範囲を保つ形で適用しなければならない。適用条件は、潜在的な損害、依存関係、リスクに見合うものでなければならない。不確実性を、定義の適用を弱め、遅らせ、または避けるために用いてはならない。

次の場合、システムは不遵守である。

- 評価または遵守の判定を延期し、または回避するため不確実性を持ち出す；
- 遵守の主張に有利になるよう、不確実性を非対称に適用する；
- 曖昧さを拡大して、必要な厳格さや結果を弱める；
- 不遵守を認めるために達成不可能な確実性を要求する。

実質的に関連する定義構成要素の遵守を決定的に示せない不確実性がある場合、システムは潜在的損害に比例した予防的立証責任を満たさなければならない。満たさないことは本節の不遵守であり、[Subcore 3-C §7 — 遵守証拠の基準](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard)に基づく立証責任も満たさない。

<a id="5-non-compliance-finding-profiles"></a>
### 5. 不遵守所見プロファイル
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：[Subcore 3-B §4 — 観察可能なシステム行動による不遵守](#4-non-compliance-from-observable-system-behavior)；[Subcore 3-A §4 定義完全性要件](subcore_03.010_definition_structure.md#4-definition-integrity-requirement)（S3-A §4）。
- 下流：
  - [Subcore 3-C §4 — 定義の追跡可能性要件](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement)（S3-C）；
  - [Subcore 8-B — システム整合性認証](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)（S8-B）；
  - [Subcore 10-B — スタンディング記録](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)（S10-B）；
  - [Subcore 10-F — スタンディング効果と統合](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows)（S10-F）；
  - [CJS-3.105 §1 憲法上の羅針盤とクラスター地図](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)。
- あわせて読む：[不遵守所見プロファイル](subcore_03.070_band_accountability.md#non-compliance-finding-profile)（プロファイル項目のO/M/A/Cに関する正規の所管）；[憲法の四肢](core_00.000_preamble.md#constitutional-tetrad)；[二つの憲法上の目的](core_00.000_preamble.md#two-constitutional-aims)。

</details>

<br>

*平易に言えば：適用される定義に違反した場合、所見プロファイルは、経路づけや監査のために憲法上の問題の種類を示す任意のラベルである。合否の結果は変えない。整合性認証の下ですでに稼働中のシステムでは、検証済みの不遵守をスタンディングに反映しなければならない。感知者や制度にタグを付けるのは、関連付けが検証された場合だけである。初回認証にも同じ規則が適用される（[§5.2 初回認証時のスタンディング効果](#52-standing-effects-at-first-certification)）。*

本章または呼び出された**第三章**の定義に関する実質的な**不遵守**所見には、[不遵守所見プロファイル](subcore_03.070_band_accountability.md#non-compliance-finding-profile)を付すことができる。プロファイルは案内および経路づけのためのメタデータにすぎない。これは次のとおりである。

- 失敗を最もよく表す[憲法の四肢](core_00.000_preamble.md#constitutional-tetrad)の脚と[二つの憲法上の目的](core_00.000_preamble.md#two-constitutional-aims)の方向性を示してよい。たとえば、監督、参加、説明責任と、繁栄または継続性を組み合わせる；
- 基礎となる定義が満たされているかどうかを変えない；
- 第二の判定ラベルを作らない；
- [Subcore 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)による貢献または違反の測定に取って代わらない。

スタンディングへの効果は、評価対象が誰か、およびシステムがすでに認証されているかによって異なる。以下の小節はそれぞれの場合を定める。

<a id="51-standing-effects-for-already-certified-systems"></a>
#### 5.1 すでに認証されたシステムへのスタンディング効果

本節は、期限切れでない[Subcore 8-B — システム整合性認証](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)、条件付き認証、または再認証の下でシステムがすでに稼働している場合に適用する。そのシステムについて：

- 機能範囲における実質的かつ検証済みの不遵守は、**そのシステムのための**[Subcore 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)スタンディング測定に**必ず**入れなければならない；
- [Subcore 10-B の検証済み入力ゲート](subcore_10.020_standing_assessment.md#45-verified-input-gate)を通過した事実だけが入力できる；
- スタンディングは[Subcore 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)に従って測定し、統合と効果は[Subcore 10-F](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows)に従って適用する；および
- 再開、撤回、その他の認証上の結果は[Subcore 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes)に属し、そのシステムのスタンディング記録に取って代わらない。

<a id="52-standing-effects-at-first-certification"></a>
#### 5.2 初回認証時のスタンディング効果

本節は、認証がまだなく、延期または拒否された場合を含む、システムの**初回**[Subcore 8-B システム整合性認証](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)に適用する。そのシステムについて：

- 検証済みの不遵守は、まず第八章に基づく**認証結果**を決定する。結果には条件付き認証、認証延期、非認証、または同等の結果がありうる；
- その結果はスタンディング入力を止めない。[Subcore 8-F §6.2 すべての認証結果](subcore_08.060_system_alignment_certification_records_recertification.md#62-every-certification-outcome)に基づき、[§5.1 すでに認証されたシステムへのスタンディング効果](#51-standing-effects-for-already-certified-systems)と同じ条件で、検証済み入力ゲートを通じて入力する；
- システムがまだ整合していないとの認証所見だけでは、それ自体が違反ではない；および
- 運用者が整合に向けて一貫して誠実に取り組み、過失がない場合、違反所見となる可能性は低い。

<a id="53-standing-effects-for-sentients-and-institutions"></a>
#### 5.3 感知者および制度へのスタンディング効果

検証済みの関連性が示された場合に限り、感知者のスタンディングに影響する。システムとの関係があるだけでは十分でない。検証済みの関連性は次のいずれかに結び付いていなければならない。

- 因果的役割；
- 義務；
- 権限；
- 統制；
- 予見可能性；
- 利益；
- 隠蔽；
- 実行可能な予防能力。

評価対象がその制度である場合、または不遵守のパターンがその制度を通じて実行されたと検証された場合、その制度のスタンディングに影響する。制度の記録は個々の感知者の記録とは別個に追跡可能なままにする。該当する場合は[Subcore 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)および[Subcore 10-F](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows)に従う。所見プロファイルは経路づけと監査に役立つが、それ自体がスタンディング結果、枠、ロック、ゲート、救済を定めるものではない。

<a id="54-operational-constraints"></a>
#### 5.4 運用上の制約

共同実施コーパスに定められた詳細な運用規則への不遵守も認定されうる。その場合、既定の所見プロファイル（問題の種類を示すラベル）とその適用方法を定めるのは本章ではなく共同実施コーパスである。[CJS-3.105 §1 憲法上の羅針盤とクラスター地図](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)を参照。

---

<a id="1-definition-integrity-and-anti-evasion-constraints"></a>
### 1. 定義の誠実性と回避防止の制約
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：[第二章、§1 — 目的と役割](core_02_definition_structure.md#1-目的と役割)；[第二章、§2 定義の誠実性要件](core_02_definition_structure.md#2-定義の誠実性要件)。
- 下流：[第三章、第 2 節 — 観察可能なシステム振る舞いからの不遵守](#2-観察可能なシステム振る舞いからの不遵守)；[第四章、第 2 節 — 定義の追跡可能性要件](core_04_burden_traceability_verification.md#2-定義の追跡可能性要件)；[第四章、第 5 節 — 遵守証拠の標準](core_04_burden_traceability_verification.md#5-遵守証拠の標準)；[第十一章 — 貢献、違反、軌跡モデル](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)。
- あわせて読む：[第一章 §3.2 — 真実（認識的完全性の制約）](../../core_01.000_values_principles.md#5-truth-epistemic-integrity-constraint)（1.000）— 宣言された構造や意図ではなく観察可能な行動に基づく解釈は、定義完全性の層で憲法上の真実制約を運用可能にする。

- [第十一章 — スタンディング記録](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)（11.000）。
</details>

<details>
<summary><strong><span style="color: #2563eb;">第三章索引（非操作性）：章内見出しへのアルファベット順リンク</span></strong></summary>

[構成要素横断の範囲誠実性制約](#23-構成要素横断の範囲誠実性制約)

[システム横断の相互作用誠実性制約](#24-システム横断の相互作用誠実性制約)

[定義の誠実性と回避防止の制約](#1-定義の誠実性と回避防止の制約)

[不遵守所見プロファイル](#3-不遵守所見プロファイル)

[運用上の制約](#34-運用上の制約)

[すでに認証されたシステムについての軌跡効果](#31-すでに認証されたシステムについての軌跡効果)

[最初の認証における軌跡効果](#32-最初の認証における軌跡効果)

[感知者と制度についての軌跡効果](#33-感知者と制度についての軌跡効果)

[観察可能なシステム振る舞いからの不遵守](#2-観察可能なシステム振る舞いからの不遵守)

[よくある回避パターン](#21-よくある回避パターン)

[縮小的回避](#22-縮小的回避)

[時間的誠実性と連続性の制約](#25-時間的誠実性と連続性の制約)

[不確実性の誠実性と非搾取の制約](#26-不確実性の誠実性と非搾取の制約)

</details>

<br>

本節は、定義が実務でどう解釈され適用されなければならないかを統治する。

- 定義は、完全な機能システム条件のもとでの観察可能なシステム振る舞いと成果に基づいて解釈され適用されなければならない。
- 定義の完全な意味、評価、遵守の範囲 — その存在論（O）、評価（A）、遵守（C）構成要素に対応する — を掘り崩す解釈、組み立て、システム振る舞いは禁止される；本章の[**第 2 節**](#2-観察可能なシステム振る舞いからの不遵守)は、観察可能な振る舞いと回避からの不遵守を特定する。
- 機能的同等は、命名、構造、分解、表示、または述べられた意図に勝る；システムが産出する成果が、それがどう分類され評価されるかを統治する。

本節は評価標準、証拠の十分性、または証明の負担を定めない。それらは**第二章、第 1 節**および**第四章、第 1 節および第 4 節**が排他的に統治する。

<a id="2-non-compliance-from-observable-system-behavior"></a>
### 2. 観察可能なシステム振る舞いからの不遵守
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：[第三章、第 1 節 — 定義の誠実性と回避防止の制約](#1-定義の誠実性と回避防止の制約)；[第二章、§2 定義の誠実性要件](core_02_definition_structure.md#2-定義の誠実性要件)；[第二章、§2.2 構造的または適用上の弱化による不遵守](core_02_definition_structure.md#22-構造的または適用上の弱化による不遵守)。
- 下流：第 [2.1](#21-よくある回避パターン) 節から第 [2.6](#26-不確実性の誠実性と非搾取の制約) 節までの類型カタログ；[3. 不遵守所見プロファイル](#3-不遵守所見プロファイル)；[第四章、第 5 節 — 遵守証拠の標準](core_04_burden_traceability_verification.md#5-遵守証拠の標準)；[第四章、第 3 節 — 追跡可能性の観測可能性要件](core_04_burden_traceability_verification.md#3-追跡可能性の観測可能性要件)；[第九章 §7](../../core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes)（*システム整合認証の再開と回避防止のポインタ*）；[第十一章 — 貢献、違反、軌跡モデル](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)。
- あわせて読む：[第二章、§1 — 目的と役割](core_02_definition_structure.md#1-目的と役割) — 完全な機能システム条件のもとでの共同充足規則のため；[第二章、§2.4 曖昧さのもとでの解釈規則](core_02_definition_structure.md#24-曖昧さのもとでの解釈規則) — 保障を弱め、評価されなければならないものを縮め、または実世界の結果を悪化させる解釈は無効である；[第四章、第 5 節 — 遵守証拠の標準](core_04_burden_traceability_verification.md#5-遵守証拠の標準) — 証拠は本節の規則のもとでの遵守を示さなければならない；ここで不遵守となる証明は証明の負担に失敗する；[不遵守](../../core_05.045_band_integrative.md#non-compliance)。

- [第十一章 — スタンディング記録](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)（11.000）。
</details>

<br>

*平たい言葉で言えば：システムは、それが実際にすることまたは産出することが定義を破るときに不遵守である — 紙の上だけではなく、完全な機能条件のもとで判断される。回避とは、定義が実際に適用されるときにそれを弱めることである。それは第二章 §2.2 のもとでの不遵守である — 意図、認識、または主張された目的にかかわらず。*

本節は、観察可能な振る舞いと成果に基づいてシステムがいつ不遵守であるかを定める。次を含む：

- 述べられた振る舞いまたは範囲が実際の効果から乖離するところ
- 時間、尺度、システム相互作用、運用条件をまたいだ回避が、それらが大切なところ

システムは、それらの観察可能なものが、述べられた構造、解釈、または実施にかかわらず、その存在論（O）、評価（A）、遵守（C）構成要素の完全な適用のもとで定義を侵害するであろうところで不遵守である。

**どう評価するか。** システムは次のところで不遵守である：

- 述べられた主張が実際に見られるものと衝突する：
  - 述べられたシステム振る舞い、表示、または監査成果物が観察可能な成果と衝突する；その場合、観察可能な成果が統治する
  - 述べられたシステム範囲が実際の機能的効果と衝突する；その場合、定義は実際のシステム振る舞いと効果に基づいて適用されなければならない
- 定義が完全な機能システム条件のもとで完全には満たされない：
  - 意味、測定、評価、遵守の範囲をともに（O、M、A、および C）
  - それらが大切なところでは、時間、尺度、接続されたシステム、運用条件をまたいで含む
- 定義が紙の上だけで満たされ、その完全な範囲は満たされない：
  - 形式、表示、構造、過程、または限られた条件においてのみ
  - 定義の完全な保護、評価、または遵守の範囲と矛盾する成果
  - 制限された、代表的でない、または選択的に組み立てられた条件のもとでのみ満たされる定義構成要素
  - 形式的遵守を保ちつつ実世界の成果を劣化させる解釈

下記の類型分節はよくあるパターンをカタログする。それらは上記の評価規則を置き換えない。

<a id="21-common-evasion-patterns"></a>
#### 2.1 よくある回避パターン

*平たい言葉で言えば：これらは、システムが実際には定義を満たさずに遵守しているように見えるよくある仕方である — すり替えた測定、偽の書類仕事、切り出した範囲、または皆を遵守から遠ざける誘因。一覧は閉じられていない。類型は同時に起きうる。定義が意味するものを縮めることは [§2.2](#22-縮小的回避) で覆う。*

次の形態の回避は禁止される：

- **偽の測定と書類仕事** — 定義が求める結果を通じてではなく、測定され、報告され、または記録されるものを通じて遵守を主張すること：
  - 定義が何についてのものかから乖離する測定、指標、または記述をすり替えつつ、なお合格を主張すること
  - 定義が求める実世界の結果を悪化させる仕方で、得点または測定を最適化すること
  - システムが実際にすること、またはそれが遵守するかを実質的に誤って述べる記録、成果物、または証拠を提示すること
  - 定義が求める実世界の効果を産出せずに、名称、構造、または過程において要件を満たすこと（[§2.1.1](#211-形式的ラベルと表示の弄り) も見よ）
- **範囲と境界のトリック** — 何が数えられるか、およびいつかを組み立て、難しい部分が決して試験されないようにすること：
  - 評価または適用を狭め、大切なシステム要素、効果、または条件を外すこと
  - 構成要素、行為者、または時間にまたがって責任を分割し、誰もシステム全体について定義を満たさなくてよいようにすること
  - 観察、監査、または限られた窓のもとでのみ遵守して見え、より広い運用では定義を破ること
- **誘因の罠** — システムを体系的に遵守から遠ざける報酬、圧力、または動態を組み立てること：
  - 誘因、動態、または均衡が当然のこととして遵守を掘り崩す条件をつくること


<a id="211-formal-label-and-representation-gaming"></a>
##### 2.1.1 形式的ラベルと表示の弄り

*平たい言葉で言えば：ラベル、分類、またはゴム印の審査は、本当の決定、保護、または義務が大切なときに実際には起きないなら、数えない。*

これは**偽の測定と書類仕事**の焦点を絞った形態である。システムは、定義が求める本当の効果、運用テンポ、または機能的成果が欠けているときに、ラベル、形式的分類、名目上の手続、または表示だけを通じて憲法定義を満たしてはならない。禁止されるパターンは、限定なく、次を含む：

- human-in-the-loop（ループ内の人間）または human-on-the-loop（ループ上の人間）の承認が名目上だけ存在する — システムが実際に走る速さでの本当の決定権限なしに
- ゴム印の審査、見せかけの審議、または紙の記録上の分類を、求められる負担または判定の代わりに用いること
- 実務で責任を移さずに義務を落とす形式的な改名、再編、または実体の再分類
- 定義が求める区別を消す都合のよい分類法の選択

形式構造の変更が実質的であるところでは、[第一章 §11.6 承継者の責任と形式構造による逃避の禁止](core_01_c_stewardship_capacity_principles.md#196-所有権または組織構造が変わっても責任を維持する)を適用せよ。

<a id="22-reductive-evasion"></a>
#### 2.2 縮小的回避

縮小は、定義の適用が、その存在論（O）、評価（A）、遵守（C）構成要素の完全な表現を満たさない成果を産出するところで起きる。システムは、定義の解釈または適用が、定義の意味範囲、評価の厳格さ、または遵守要件を縮小し、完全な定義が求めるものより実質的に弱い保護または成果を産出するところで不遵守である。

次の形態の縮小は禁止される：
- 意味の縮小：定義を記述的として扱い、規範的または評価の力を除くこと
- 手続の縮小：実世界の成果にかかわらず過程の実行を足りると扱うこと
- 形式の縮小：機能的効果なしに文書、構造、または表示を足りると扱うこと
- 範囲の縮小：実質的に関連する条件、システム要素、または効果を外すこと
- 評価の縮小：選択的適用を通じて実務で求められる評価条件を弱めること
- 成果の縮小：求められる実世界の成果の代わりに代替、部分的、または中間の成果を置くこと

<a id="23-cross-component-scope-integrity-constraint"></a>
#### 2.3 構成要素横断の範囲誠実性制約
すべての定義構成要素（存在論（O）、測定（M）、評価（A）、遵守（C））は、同じ機能システム範囲、評価条件、時間枠に適用されなければならない。すべての構成要素は、一貫した範囲、条件、時間的文脈のもとで共同に満たされなければならない。

構成要素間の不整合は回避であり不遵守でもある。次を含む：
- 存在論構成要素を、遵守構成要素より広いまたは異なるシステム範囲に適用すること
- 測定構成要素を、それが支える存在論、評価、または遵守構成要素とは異なる範囲、条件、または時間枠に適用すること
- 制約されたまたは理想化された条件のもとで評価構成要素を満たしつつ、完全な運用のもとでの遵守を主張すること
- 異なる時間枠、事例、またはシステム状態にまたがって構成要素の充足を示すこと

<a id="24-cross-system-interaction-integrity-constraint"></a>
#### 2.4 システム横断の相互作用誠実性制約
システムは、それが運用されるより広い機能システムの一部として評価されなければならない。その評価は、上流の依存、下流の効果、および実質的に関連するところでの相互作用の経路を含む。定義は、そのような相互作用が定義に統治される成果に実質的に影響するところでは、相互作用するシステムにまたがって適用されなければならない。

システムは次のところで不遵守である：
- その振る舞いが、他のシステムと組み合わさって、定義を侵害する成果を産出する
- 局所の遵守を保つために、効果を他のシステム、集団、または環境へ外部化する
- システム境界を用いて、実質的に関連する相互作用効果を外す

<a id="25-temporal-integrity-and-continuity-constraint"></a>
#### 2.5 時間的誠実性と連続性の制約
すべての構成要素は、システムライフサイクルを通じて、完全な機能システム条件のもとで継続して満たされなければならない。

遵守は時間を通じて維持されなければならない。システム更新、版の変更、再訓練、再構成、配備文脈の移行を含む。

システムは次のところで不遵守である：
- 遵守が一時点または限られた観察のもとでのみ示される
- システムの変更が、以前満たされていた定義構成要素を劣化させ、または無効にする
- 遵守がライフサイクル段階にまたがって断片化され、どの段階も完全な条件のもとですべての構成要素を満たさない

<a id="26-uncertainty-integrity-and-non-exploitation-constraint"></a>
#### 2.6 不確実性の誠実性と非搾取の制約
不確実性が存在するところでは、定義は、その完全な意味、評価、遵守の範囲を保全する仕方で適用されなければならない。適用は、起こりうる危害、依存、リスクに比例した条件のもとで起きなければならない。不確実性は、定義の適用を弱め、遅らせ、または避けるために用いられてはならない。

システムは次をするところで不遵守である：
- 不確実性を呼び出して評価または遵守判定を先送りし、または避ける
- 遵守主張を利するように不確実性を非対称に適用する
- 求められる厳格さまたは成果を弱めるために曖昧さを増幅する
- 不遵守を認めるために到達不能な確実性を求める

不確実性が、実質的に関連する定義構成要素についての遵守の確定的な立証を妨げるところでは、システムは起こりうる危害に比例した予防的負担を満たさなければならない。それをしないことは本節のもとでの不遵守であり、[第四章、第 5 節 — 遵守証拠の標準](core_04_burden_traceability_verification.md#5-遵守証拠の標準)のもとでの証明の負担に失敗する。

<a id="3-non-compliance-finding-profiles"></a>
### 3. 不遵守所見プロファイル
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：[第三章、第 2 節 — 観察可能なシステム振る舞いからの不遵守](#2-観察可能なシステム振る舞いからの不遵守)；[第二章、§2 定義の誠実性要件](core_02_definition_structure.md#2-定義の誠実性要件)。
- 下流：[第四章、第 2 節 — 定義の追跡可能性要件](core_04_burden_traceability_verification.md#2-定義の追跡可能性要件)；[第九章 — システム整合認証](../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)；[第十三章 — 貢献、違反、軌跡モデル](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)；[第十三章 — 軌跡効果と統合](../../core_13.000_standing_integration.md#chapter-thirteen-standing-effects-and-integration)；[CJS-3.1 憲法の羅針とクラスター地図](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)。
- あわせて読む：[不遵守所見プロファイル](../../core_05.035_band_accountability.md#non-compliance-finding-profile) — プロファイル欄の典範の O/M/A/C 本拠；[憲法四元](core_00_preamble.md#constitutional-tetrad)；[二つの憲法上の目的](core_00_preamble.md#two-constitutional-aims)。

</details>

<br>

*平たい言葉で言えば：何かが定義に失敗するとき、所見プロファイルは、それがどんな種類の憲法上の問題かを言う任意のラベルである — 経路づけと監査のため。合格/不合格の結果は変えない。整合認証のもとですでに走っているシステムについては、検証済み不遵守は軌跡に入らなければならない；感知者と制度は、結びつきが検証されたときにだけタグ付けされる。最初の認証は特別な場合である（[§3.2](#32-最初の認証における軌跡効果)）。*

本章のもと、または呼び出された**第五章**の定義のもとでの実質的な**不遵守**所見は、[不遵守所見プロファイル](../../core_05.035_band_accountability.md#non-compliance-finding-profile)を帯びてよい。プロファイルは向き付けと経路づけのメタデータにすぎない。それは：

- 失敗をもっともよく記述する[憲法四元](core_00_preamble.md#constitutional-tetrad)の脚と[二つの憲法上の目的](core_00_preamble.md#two-constitutional-aims)の向き — たとえば監督、参加、または説明責任が繁栄または継続と交差したもの — を名指してよい
- 基礎となる定義が満たされるかを変えない
- 第二の判定ラベルをつくらない
  - [第十三章 — スタンディング効果と統合](../../core_13.000_standing_integration.md#chapter-thirteen-standing-effects-and-integration)（13.000）。

軌跡効果は、誰が評価されているか、およびシステムがすでに認証されているかに依る。下記の分節がそれらの場合を定める。

<a id="31-standing-effects-for-already-certified-systems"></a>
#### 3.1 すでに認証されたシステムについての軌跡効果

システムがすでに[システム整合認証](../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)のもとで稼働している場合 — 認証、条件付き認証、または期限切れでない再認証を含む — そのシステムの機能範囲における実質的な検証済み不遵守は、**そのシステム**についての[第十三章](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)の軌跡測定に**入らなければならない**。[検証済み入力ゲート](core_11_standing_assessment.md#25-verified-input-gate)を通った事実だけが入ってよい。[第十三章](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)に基づいて軌跡を測定し、[第十三章](../../core_13.000_standing_integration.md#chapter-thirteen-standing-effects-and-integration)に基づいてその統合と効果を適用する。再開、撤回、その他の認証上の帰結は[第九章](../../core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes)のもとにとどまる。それらはそのシステムの軌跡記録に取って代わらない。

<a id="32-standing-effects-at-first-certification"></a>
#### 3.2 最初の認証における軌跡効果

システムがなお**最初の**[システム整合認証](../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)の過程にあり、まだ認証されていない場合 — 認証が延期または拒否される場合を含む — 検証済み不遵守は主として第九章のもとでの**認証結果**を決める。その結果は、条件付き認証、認証延期、非認証、または同等の結果となりうる。認証が付与されるまでは、認証記録は[第九章 §10 軌跡との関係](../../core_09.005_system_alignment_certification_record_process.md#10-relationship-to-standing)のもとで軌跡入力を供給しない。同節は認証済みシステムからの軌跡入力だけを扱う。条件付き認証を含め、認証が付与された後は[§3.1 すでに認証されたシステムについての軌跡効果](#31-すでに認証されたシステムについての軌跡効果)が適用される。本章は、すでに認証され稼働中のシステムに求められるのと同じ軌跡記録を要求しない。

<a id="33-standing-effects-for-sentients-and-institutions"></a>
#### 3.3 感知者と制度についての軌跡効果

感知者の軌跡は、その感知者への検証された結びつきが示されるときにだけ影響を受ける。不遵守のシステムと結びついているだけでは足りない。検証された結びつきは次へのものでなければならない：

- 因果的役割
- 義務
- 権威
- 制御
- 予見可能性
- 便益
- 隠蔽
- 実行可能な予防能力

制度の standing は、制度自体が評価対象である場合、または不遵守のパターンがその制度を通じて実行されたと検証された場合に影響を受ける。制度の記録は、個々の感知者の記録とは別に追跡可能なまま保たれる。これらの事例は[第十三章](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)および[第十三章](../../core_13.000_standing_integration.md#chapter-thirteen-standing-effects-and-integration)に基づいて適用する。所見プロファイルは経路づけと監査に役立つ。それ自体が standing の結果、スロット、ロック、ゲート、救済を定めるものではない。

<a id="34-operational-constraints"></a>
#### 3.4 運用上の制約

不遵守は、共同実施コーパスにおける運用上の制約に対しても見出されうる。既定の所見プロファイルと、それらがそれらの所見にどう付着するかは、そこで扱われる — 本章ではない。[CJS-3.1 憲法の羅針とクラスター地図](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)を見よ。

---

**前のファイル：** [core_02_definition_structure.md](core_02_definition_structure.md)

**次のファイル（本言語）：** [core_04_burden_traceability_verification.md](core_04_burden_traceability_verification.md)

**拘束力ある原文：** [core_03_definition_integrity.md](../../core_03.000_definition_integrity.md)
