<!-- AI-assisted current-source integration. Partial, unreviewed, not ready for synchronization.
Source: subcore_03.030_burden_traceability_verification.md SHA-256 045dae62b1a771cf9cbbd82535bc65a0fd7cb14e92d0d05ac60dae9f8b80e8e1
Historical input: project/translation_drafts/2026-12-15/group_b_extracted/ja__subcore_03.030_burden_traceability_verification.md
Current English navigation and Trace widgets await localization. -->

<!-- English source navigation; localization pending. -->
<a id="subcore-3-c-burden-of-proof-traceability-and-verification"></a>
# SUBCORE 3-C: BURDEN OF PROOF, TRACEABILITY, AND VERIFICATION
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution**: a [subcore](../../../../subcore_03.080_band_integrative.md#subcore) file attached to [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions), with the same force as that chapter, binding only together with the core and the rest of the subcore, read as one text. Until 2026-11-20 it was a chapter of its own. It contains **Subcore 3-C**: burden of proof, definition traceability, observability, verification under security limits, and verification accessibility.
>
> **Upstream:** [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions); [Subcores 3-A and 3-B — Definition mechanics](../../../../subcore_03.010_definition_structure.md).
> **Downstream:** [Subcore 8-B — System Alignment Certification](../../../../subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation); [Subcore 9-B — Institutional Alignment Certification](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#subcore-9-b-institutional-alignment-certification--evaluation); [Subcore 10-B — Standing Records](../../../../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Reader guidance (non-operative): where Subcore 3-C lives and what stays here</span></strong></summary>

> Where this lives (navigation):
> - **Tetrad map:** Burden allocation, evidence, traceability, observability, and verification implement the [Constitutional Tetrad](../../../../core_00.000_preamble.md#constitutional-tetrad) **oversight** and **accountability** legs established in [Preamble](../../../../core_00.000_preamble.md#preamble--foundational-requirements); **participation** where materially required through practical observability and independent challenge under sections **4** and **5**. Requirements scale with [material stake](../../../../core_00.000_preamble.md#material-stake).
> - **Constitutional owner:** burden allocation, compliance evidence, definition traceability, observability, and security-constrained verification. **[Chapter Ten](../../../../core_10.000_standing_assessment.md#chapter-ten-standing-assessment)** owns Standing Records and the verified-input gate read with this Subcore.
> - **Implementation owner:** deployment, data-handling, and assurance mechanics in designated implementation files must remain consistent with these rules and may be stricter where the corpus already provides a [Fullest Protective Effect](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect) rule.
> - **Anti-relocation rule:** this Subcore governs burden, trace, observability, security limits, and evidence only. It does not restate Chapter Three definitions, **Subcore 10-D** contribution or standing measurement, or Chapter Fourteen anti-constitutional-misconduct criteria. Verified non-compliance routing to standing is governed by [Subcore 3-B §5 — Non-Compliance Findings, Violation Findings, and Standing](../../../../subcore_03.020_definition_integrity.md#5-non-compliance-findings-violation-findings-and-standing) and [Subcore 10-B — Standing Records](../../../../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened). **Section 3** states why System Alignment Certification and Institutional Alignment Certification do not lift the burden of proof.

</details>

<br>

Subcore 3-C is the constitutional owner of **burden allocation, compliance evidence, definition traceability, observability, and security-constrained verification**.



<a id="purpose-role-and-scope"></a>
#### §1 目的、役割、および範囲

*平易に言えば、規則に従っていると主張する者は、五段階の確認を通じてそれを立証し、憲法上の定義から感知者が実際に観察できる事柄までの、明確で検証可能な経路を示さなければならない。証明は現実のもので、実際に調査でき、他者も確認できなければならない。安全保障上の制約が開示方法や時期を狭めても同じである。*

**目的：** Subcore 3-C は、遵守の主張を信頼に頼るものではなく、他者が確認できるものにする。システムが遵守していると主張する者が立証責任を負う。証明は、適用される各定義の要求とシステムの実際の行為を結び付け、システム外の感知者が調査・検証できる形でなければならない。安全保障は開示の方法・時期・相手を制限し得るが、証明を示す義務をなくさない。

<!-- Role paragraph carried forward; Chapter Eight/Nine and 10-B require review. -->

**Subcore の範囲:** 本 Subcore は次を扱う。

- **誰が証明し、証拠をどう対応づけるか:** 認証が負担を免除しない理由を含む負担の配分（**第3節**）と追跡可能性（**第4節**）。
- **証拠をどう確認可能にするか:** 観測可能性（**第5節**）とセキュリティ制約下の検証（**第6節**）。
- **証拠が何を示すべきか:** 遵守の証拠基準（**第7節**）。

認証手続とその認証記録は、システムについては [8-B](../../../../subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) と [8-F](../../../../subcore_08.060_system_alignment_certification_records_recertification.md#subcore-8-f-system-alignment-certification--records-recertification-challenge-and-standing)、機関については [9-B](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#subcore-9-b-institutional-alignment-certification--evaluation) と [9-F](../../../../subcore_09.060_institutional_alignment_certification_records_recertification.md#subcore-9-f-institutional-alignment-certification--records-recertification-challenge-and-standing) に委ねる。定義の意味は第3章に、Standing Records とその影響は [10-B](../../../../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) に委ねる。

<a id="why-the-burden-of-proof-exists"></a>
#### §2 立証責任が存在する理由

*遵守を主張する者が、それを示さなければならない。システムに害された感知者は、何が問題だったかを証明する証拠を持たないことが多い。*

影響を受けた感知者は通常、システムの仕組みを最も知らず、運用者が最もよく知っている。影響を受けた感知者が立証責任を負えば、多くの失敗は明らかにできない。この章は遵守を主張する者に責任を置き、証明を追跡可能で、調査でき、他者も検証できるものとする。安全保障が開示方法や時期を制限する場合も同じである。これにより、誰も試せない約束で主張を済ませることを防ぐ。

**Grounded in:** [Constitutional Tetrad](../../../../core_00.000_preamble.md#constitutional-tetrad) — [Accountability](../../../../subcore_03.040_apex_accountability_leg.md#accountability) (the claimant must show compliance) and [Oversight](../../../../subcore_03.055_apex_oversight_leg.md#oversight) (evidence must be verifiable); [Two Constitutional Aims](../../../../core_00.000_preamble.md#two-constitutional-aims) — [Flourishing](../../../../core_00.000_preamble.md#flourishing) and [Continuity](../../../../core_00.000_preamble.md#continuity); Chapter Two [§5 Truth](../../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) and [§15.4 Document at Action](../../../../core_02.040_stewardship_capacity_principles.md#154-document-at-action); Chapter Four [Article XVIII](../../../../core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) and [Article XVIIII-A](../../../../core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence).



<a id="3-exclusive-enforcement-and-burden-allocation"></a>

<a id="3-exclusive-enforcement-and-burden-allocation"></a>
#### §3 排他的執行と立証責任の配分

*平易に言えば：遵守を主張するなら、一つの五段階の確認を通じてそれを立証しなければならない。どれか一段階でも欠ければ、その主張は失敗する。*

本節は、立証責任を誰が負うか、また本サブコアをどのように執行するかを定める。

- **専属的な執行経路:** このサブコアの他の箇所で参照されるすべての評価基準は、このサブコアの**第1節から第7節**を通じてのみ執行される。
- **統合された検証手順:** **第1節から第7節**は一つの検証手順を構成する。どの節であれ、そこでの不適合は手順全体の不成立を意味する。
- **認証は立証責任を免除しない:** 第八章のシステム整合性認証と第九章の機関整合性認証は、サブコア3-Aから3-Cを適用する。これらに取って代わるものではない。
  - システム認証記録または機関認証記録は、適合性を評価するたびに**第3節から第7節**を満たすことの代わりにはならない。
  - 認証、条件付き認証、再認証によって、このサブコアの立証、追跡、証拠の基準が引き下げられることはない。
  - サブコア3-Aから3-Cに基づく不適合が検証されれば、それ自体で認証の再審査が開始される。これはサブコア[8-F §4.2](../../../../subcore_08.060_system_alignment_certification_records_recertification.md#42-reopening-triggers)および[9-F §4.2](../../../../subcore_09.060_institutional_alignment_certification_records_recertification.md#42-reopening-triggers)の再審査開始事由に当たり、システムや機関が認証を保持していた期間を問わない。

順に読むこと。各段階は前の段階を踏まえて進むため、飛ばしてはならない。

| 段階 | 平易な説明 | 節 |
| --- | --- | --- |
| **1 — 誰が立証するか** | 遵守を主張する者が立証責任を負う | [§3 排他的執行と立証責任の配分](#3-exclusive-enforcement-and-burden-allocation) |
| **2 — 地図を示す** | 適用される定義から観察可能な行動までの構造化されたトレース | [§4 定義の追跡可能性要件](#4-definition-traceability-requirement) |
| **3 — 検証可能にする** | 理論上だけでなく、実際に地図を検証できるだけの情報をシステムが開示する | [§5 追跡可能性の観測可能性要件](#5-observability-of-traceability-requirement) |
| **4 — セキュリティ上の制限** | 実際のセキュリティ上の制限は認められるが、口実による遮断は認められない | [§6 セキュリティ制約下の観測可能性および検証の規則](#6-security-constrained-observability-and-verification-rule) |
| **5 — 何が証拠となるか** | 証拠は実在し、完全で、独立しており、継続していなければならない | [§7 遵守証拠の基準](#7-compliance-evidence-standard) |

**平易な言葉へのアクセス。** [第二章 §5.2 — 平易な言葉でのアクセシビリティ（参加および責任ある管理の義務）](../../core_02.000_values_principles.md#52-plain-language-accessibility-participation-and-stewardship-duty)は、感知者が次の目的で使う統治、裁定、運用上の資料に適用される。

- 権利を行使すること。
- 決定に異議を申し立てること。
- 遵守を検証すること。

次の三つの規則が適用される。

- 平易な言葉は、Subcore 3-Aから3-Cが求める内容を**変更も縮減もしない**。
- 平易な言葉の版がSubcore 3-Aから3-Cの定義または検証の規則と異なる内容を述べる場合は、平易な言葉の版ではなく、当該サブコアの規則が適用される。
- 専門用語、複雑さの積み重ね、または不透明さを使って[争訟可能性](../../subcore_03.070_band_accountability.md#contestability)または[第XVII条：監査、透明性、独立検証](../../core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification)へのアクセスを妨げることは、本サブコアおよび**第二章 §5.2 平易な言葉でのアクセシビリティ（参加および責任ある管理の義務）**に基づく不遵守である。



<a id="4-definition-traceability-requirement"></a>

<a id="4-definition-traceability-requirement"></a>
#### §4 定義の追跡可能性要件

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](#3-exclusive-enforcement-and-burden-allocation);
  - Subcore 3-A:
    - [Subcore 3-A, §3 — Definition Components and Joint Satisfaction](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction) (S3-A §3);
    - [Subcore 3-A, §4 Definition Integrity Requirement](../../../../subcore_03.010_definition_structure.md#4-definition-integrity-requirement) (S3-A §4);
  - Subcore 3-B:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-B, section 4 — Non-Compliance from Observable System Behavior](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B) — substantive definition and non-compliance rules; **§4** states the trace-map requirement only and does not restate those rules.
- Downstream:
  - [Subcore 3-C, section 5 — Observability of Traceability Requirement](#5-observability-of-traceability-requirement)
  - [Subcore 3-C, section 6 — Security-Constrained Observability and Verification Rule](#6-security-constrained-observability-and-verification-rule)
  - [Subcore 3-C, section 7 — Compliance Evidence Standard](#7-compliance-evidence-standard)

</details>

<br>

*平易に言えば：適用される各定義の構成要素—O、M、A、C—からシステムが実際に行うことまで、検証可能な地図を示す。そのうえで**§§5–6**が、誰かが検証できるか、証拠が十分かを判断する。*

本節は**構造化されたトレース・マップ**を要求する。システムの行動に実質的に適用されるすべての定義（実質的に必要な第三章の定義をすべて含む）について、その各構成要素を観察可能な行動および現実世界の影響に結び付けなければならない。

- **それが何か（O）** — 用語が何を指すか。
- **どう測定するか（M）** — 各層でどの測定方法が適用されるか。
- **どう評価するか（A）** — その用語をどのように評価しなければならないか。
- **何が成立しなければならないか（C）** — 実務上、何が真でなければならないか。

トレース・マップは、さらに次の要件を満たさなければならない。

- システムの更新、バージョン変更、および配備状況を通じて**維持**されること。時間の経過に伴うトレースの維持に失敗すれば不遵守となる。
- Subcore 3-Aおよび3-Bが求める運用条件と評価条件の下で**検証**されること。
- 観察でき、独立に確認できる形で示されること。セキュリティ上の制約がある場合に、システムが検証に十分開かれているか、証拠が十分かを判断する際には**§§5–6**の基準を適用する。
- 双方向であること。すなわち、
  - 定義の各構成要素（O/M/A/C）が、実質的に関係する場合には直接的、間接的、遅延した、集計された影響を含め、観察可能なシステムの行動と影響に対応付けられること。
  - 実質的に関係するシステムの行動がすべて、重要な行動や条件を省くことなく、完全かつ代表的にマップされること。

実質的に必要な第三章の定義を呼び出さない、または正しく適用しない場合、関連する評価、証拠、および遵守判断はすべて無効となる。部分的、選択的、または代表性を欠くトレースは不遵守である。


<a id="5-observability-of-traceability-requirement"></a>

<a id="5-observability-of-traceability-requirement"></a>
#### §5 トレース可能性の可観測性要件

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 3-C, section 4 — Definition Traceability Requirement](#4-definition-traceability-requirement).
- Downstream:
  - [Subcore 3-C, section 6 — Security-Constrained Observability and Verification Rule](#6-security-constrained-observability-and-verification-rule)
  - [Subcore 3-C, section 7 — Compliance Evidence Standard](#7-compliance-evidence-standard)
- Read with:
  - [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — theoretical verifiability that is not practically achievable under reasonably foreseeable conditions is non-compliant, and design-driven opacity must be evaluated against reasonably foreseeable conditions, not best-case operation;
  - [Chapter Five §5 What System and Institutional Charters Must State](../../../../core_05.000_charters.md#5-what-system-and-institutional-charters-must-state) (5.000 §5) — the published scope observability starts from.

</details>

<strong><span style="color: #2563eb;">定義：</span></strong> [Foreseeability](../../../../subcore_03.085_band_oversight.md#foreseeability) · [O](../../../../subcore_03.085_band_oversight.md#foreseeability) · [M](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*平易に言えば：§4はトレース・マップを求める。本節は、適切な権限を持つ者または影響を受ける者が理論上だけでなく実際にそのマップを確認できるよう、システムに十分な開示を求める。不透明な構造、外部依存、ブラックボックスの構成要素は免責理由にならない。*

§4はトレース・マップを求める。本節は、そのマップを実際に確認できるだけの情報をシステムに開示させる。



**システム憲章または機関憲章を出発点とする。** システムが提供すべき観測可能性は公開された主張を出発点とするが、それに限定されない。
- **システム憲章:** アクセスは憲章が示す範囲内のすべての活動と重要な依存関係、および参照先のシステムデータ型記録に及ばなければならない（[第5章§5.1](../../../../core_05.000_charters.md#51-what-a-system-charter-states)の項目3、5、13）。
- **機関憲章:** 機関自身が明示した項目と、機関憲章が包含するすべてのシステム憲章にアクセスできなければならない（[第5章§5.3](../../../../core_05.000_charters.md#53-what-an-institutional-charter-adds)）。
- **憲章役割マップの席:** マップに指定された検証または承認の席と異議申立ての席の保持者は、追跡マップを確認できるべき権限ある当事者に含まれる（[第5章§6.1](../../../../core_05.000_charters.md#61-what-the-seats-are-and-why-they-exist)）。
- **文案による縮小の禁止:** 憲章の範囲を狭く書いても観測すべき範囲は狭まらない。観測可能性はシステムの実際の行為とそれに依存するものに従う（[第5章§9.2](../../../../core_05.000_charters.md#92-no-quiet-widening-of-scope)）。

**システムは次を行わなければならない。**
- 適切な権限を持つ当事者または影響を受ける当事者が第4節を完全に満たせるよう、構成要素、データ、相互作用について十分な観測可能性、計測設備、アクセスを、釣り合いの取れた方法、資源、条件で提供する。
- 不適合の検出、異議申立て、対応が可能な期間内にアクセスを提供する。
- 分断、集約、雑音で隠さず、検証に使える完全な情報を構成する。
- 評価条件下で実質的に関連するO/M/A/Cのいずれかを観測、測定、検証できない場合は不適合と扱う。
- 設計、不透明な構造、外部依存、第三者部品による限界を設計上の欠陥と扱い、変更、制約、除外で対処する。要件の免除にはしない。
- 完全な追跡ができない場合、影響を受ける定義部分と依存する適合性主張を不適合と扱う。

**システムは次をしてはならない。**
- 合理的に予見可能な条件でこの要件の充足を妨げる構成要素や依存関係に頼る。
- 費用、複雑さ、遅延、アクセス制限、情報条件によって独立検証を実質的に損なう。
- 合理的に予見可能な条件で実際の検証ができないのに理論上の検証可能性に頼る。技術的には可能でも実際にはできない場合、その適合性主張は不適合である。
- 必要最小限を超えて、適合性を主張するシステムまたは主体への依存を要求する。

<a id="6-security-constrained-observability-and-verification-rule"></a>
#### §6 セキュリティ制約下の可観測性および検証の規則

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 3-C, section 5 — Observability of Traceability Requirement](#5-observability-of-traceability-requirement); [Chapter Two, section 12.2 — Epistemic Disclosure Constraints](../../../../core_02.020_interaction_interpretation.md#122-epistemic-disclosure-constraints) (2.020).
- Downstream: [Subcore 3-C, section 7 — Compliance Evidence Standard](#7-compliance-evidence-standard); [Subcore 4-A — Data Types](../../../../subcore_04.070_data_types.md#subcore-4-a-data-types) — information-type handling.
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — design choices that predictably prevent verification under reasonably foreseeable conditions are non-compliant regardless of stated security rationale; [Subcore 3-N — Truth (Constitutional Constraint)](../../../../subcore_03.085_band_oversight.md#truth-constitutional-constraint) (S3-N) and [Subcore 3-L — Safety (Constitutional Constraint)](../../../../subcore_03.075_band_continuity_2.md#safety-constitutional-constraint) (S3-L2) — cryptographic and information-type handling must not replace **sections 3**, **4**, or **6**; **Articles VII-A** (*Self-Ownership of Body*), **VII-B** (*Self-Ownership of Mind*), **XVIII-A** (*Auditability and Observable Evidence*), and **XIX-A** (*Lifecycle Governance and Environment Separation*) where environment-separation constraints are material.

</details>

<strong><span style="color: #2563eb;">定義：</span></strong> [Foreseeability](../../../../subcore_03.085_band_oversight.md#foreseeability) · [O](../../../../subcore_03.085_band_oversight.md#foreseeability) · [M](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*平易に言えば：セキュリティは、開示や監査をどのように、いつ、誰に行うかを制限し得る。しかし、追跡し、検証し、独立した確認を可能にする義務をなくすことはできない。*

§5は可観測性を求める。**セキュリティ、悪用防止、および敵対的リスク**は、開示、監査、または検証に対する相応の制限を正当化し得る。その制限によって**§§4および5**の義務がなくなることはない。

**システムは次をしなければならない：**
- 悪用、回避、またはシステム上の危害を含む予見可能なリスクに対処できる範囲で、**最も制限の小さい**制限を適用する。方法はシステムの影響、依存性、およびリスクに応じたものとする。
- **独立した監査、検証、および異議申立ての権利を実現可能な最大限で維持する。**
- 各制限を**実質的に必要**で、**相応**、**狭く限定**され、**監査可能**かつ**口実でない**ものとする。その理由と範囲は**独立して検証可能**でなければならず、可能な場合は**期間を限定**する。
- **独立した検証**を、遵守を主張するシステムまたは行為者から独立させる。

**システムは次をしてはならない：**
- セキュリティ、機密性、または悪用リスクを持ち出して、実質的に関連する遵守証拠の作成、維持、または独立検証を避けること。
- 合理的に予見できる条件下で、可観測性、追跡可能性、検証可能性、または監査可能性を予見可能な形で妨げるよう設計または構成すること。

制限によって意味のある独立検証が妨げられる場合、次のすべてを満たさない限り、関連する遵守主張は**不遵守**である：
- より安全な検証経路を合理的に実現できない。
- その判断が独立して正当化され、監査可能である。
- 残る方法が、遵守判断に十分な認識論的完全性を保つ。

**暗号技術および情報種別の取扱い：**
- 憲法ならびに**[Subcore 4-A — データ型](../../../../subcore_04.070_data_types.md#subcore-4-a-data-types)および[CS-4.305](../../../../corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling)（情報の種類と取扱い）**に適合しなければならない。
- 実質的に関連する場合、本章に基づく完全な遵守検証を引き続き可能にしなければならない。
- [Truth (Constitutional Constraint)](../../../../subcore_03.085_band_oversight.md#truth-constitutional-constraint)、[Safety (Constitutional Constraint)](../../../../subcore_03.075_band_continuity_2.md#safety-constitutional-constraint)、または**§§4、5、もしくは6**の義務に代わるものとしてはならない。


<a id="7-compliance-evidence-standard"></a>
<a id="staging-7-compliance-evidence-standard-ja"></a>

<a id="7-compliance-evidence-standard"></a>
#### §7 遵守証拠基準

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions) and its subcore;
  - Subcore 3-A:
    - [Subcore 3-A, §3 — Definition Components and Joint Satisfaction](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction) (S3-A §3);
    - [Subcore 3-A, §4 Definition Integrity Requirement](../../../../subcore_03.010_definition_structure.md#4-definition-integrity-requirement) (S3-A §4);
    - [Subcore 3-A, §5 Consistency across the Definition Stack](../../../../subcore_03.010_definition_structure.md#5-consistency-across-the-definition-stack) (S3-A §5);
  - Subcore 3-B:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-B, section 4 — Non-Compliance from Observable System Behavior](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B);
    - [Subcore 3-B, §4.5 Uncertainty Integrity and Non-Exploitation Constraint](../../../../subcore_03.020_definition_integrity.md#45-uncertainty-integrity-and-non-exploitation-constraint) (S3-B §4.5) — substantive definition and non-compliance rules; **§7** states evidence-layer requirements only and does not restate those rules.
- Downstream: [Subcore 10-B — Standing Records](../../../../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) (S10-B).
- Read with:
  - [Subcore 3-C, section 4 — Definition Traceability Requirement](#4-definition-traceability-requirement) — failure to invoke or correctly apply any materially required **Chapter Three** definition invalidates the associated evaluation, evidence, and compliance determination in full;
  - [Chapter Two, §12 — Constitutional Collision Resolution Process](../../../../core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process) (2.020 §12);
  - [Two Constitutional Aims](../../../../core_00.000_preamble.md#two-constitutional-aims) where scaling affects tradeoffs between sentient wellbeing and long-horizon stability;
  - for science-informed evidence alignment on empirical, predictive, or causal claims:
    - [Subcore 3-L — Safety (Constitutional Constraint)](../../../../subcore_03.075_band_continuity_2.md#safety-constitutional-constraint) (S3-L2);
    - [Subcore 3-N — Truth (Constitutional Constraint)](../../../../subcore_03.085_band_oversight.md#truth-constitutional-constraint) (S3-N); and
    - [Subcore 3-N — Epistemic Integrity](../../../../subcore_03.085_band_oversight.md#epistemic-integrity) (S3-N).

</details>

*平易に言えば：証拠は実在しなければならない。追跡地図につながり、実際の条件下で点検され、可能な限り独立しており、完全で、時間を通じて維持されていること。都合のよい断片だけを選ぶこと、代理指標だけの証明、自分に有利な自己申告は証拠として認められない。*

§§4–6は追跡、可観測性、およびセキュリティ上の制限を定める。本節は、§3の立証責任を満たすために証拠が示すべき事項を定める。この基準は[実質的利害](../../../../core_00.000_preamble.md#material-stake)、すなわちシステムの影響、依存性、およびリスクに応じて尺度を合わせる。

**証拠は次を満たさなければならない：**
- **システムが実際に動作する形で遵守を示す：**
  - 必要な評価範囲と条件のもとで**Subcores 3-Aおよび3-B**への遵守を実証し、§4に適合する追跡記録と§5の可観測性を含める。
  - 実際のシステムの挙動、運用、および影響を代表する条件下で生成・評価される。
- **依拠に足る強さを備える：**
  - **観察可能**かつ**検証可能**である。
  - 要求された範囲に対して**完全**である。
  - 時間を通じて**維持**される。
  - システムの影響、依存性、およびリスクに見合う厳格さを備え、独立監査と敵対的テストに耐えるのに**十分**である。
  - 合理的に実現可能な場合は**独立検証**を用いる。用いない場合、その理由は比例性の制約に照らして正当化されなければならない。
- **関連規則に従う：**
  - 証拠の生成、開示、および検証について§6の制限に従い、該当する場合は暗号技術と情報種別の取扱いも含める。
  - 同一の評価において憲法上の価値または制約が衝突する場合、[第二章 §12 — 憲法上の衝突解決手続](../../../../core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)と整合する。
  - 遵守、分類、または統治に実質的に関係する**経験的**、**予測的**、または**因果的**な主張については、比例性に応じて**科学的完全性**を反映する。具体的には：
    - 検証または再検討できる方法を用いる。
    - 前提と限界を記録する。
    - 意思決定に関係する帰無結果または再現失敗を隠さない。
    - 新たな証拠に基づいて結論を改訂できる。

次のいずれかに当たる場合、遵守の主張は§3の立証責任を満たさない：
- システムが必要な定義またはその一部を、[Subcore 3-A §4.1 — 中核的完全性条件](../../../../subcore_03.010_definition_structure.md#41-core-integrity-conditions)のもとで満たさない場合、または[Subcore 3-B §4 — 観察可能なシステム挙動による不遵守](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)により不遵守となる場合。この不履行に依存する本章上のすべての遵守主張も失敗する。
- 存在する証拠、または本章が要求する証拠が提出されない場合。
- 代替的な測定手段またはシステム自身の申告だけに依拠する場合、要求事項の一部しか扱わない場合、もしくは都合のよい範囲だけを選ぶ場合で、それをシステムの証明として提出すれば[Subcore 3-B §4](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)上の不遵守となる場合。
- 証拠が上記の**証拠は満たさなければならない**要件を満たすのに不十分な場合。

実質的に関係する定義構成要素について、確定的に遵守を立証できない不確実性がある場合は、[Subcore 3-B §4.5 — 不確実性の完全性と非搾取の制約](../../../../subcore_03.020_definition_integrity.md#45-uncertainty-integrity-and-non-exploitation-constraint)を適用する。立証責任が満たされない場合、状態は**不遵守**を既定とする。
