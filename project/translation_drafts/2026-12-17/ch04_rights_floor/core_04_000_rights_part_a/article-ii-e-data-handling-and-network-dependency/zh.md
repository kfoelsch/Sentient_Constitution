<!-- locale: zh -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 第II-E条: 数据处理与网络依赖

<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游：原则：第二章
  - [§4 安全](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 核心权衡原则](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [子核心 8-B §4 全系统认证评估](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) 经由
  - [子核心 8-B §6 权利底线与领域评估](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- 参见： [第XXIV-A条](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*可携带权利*).
- 参见： **[子核心 4-A — 数据类型](subcore_04.010_data_types.md#subcore-4-a-data-types)**, 尤其是 [子核心 4-B §7.2 连续性关键收集与可导出性](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); 系统数据类型记录依下列规定保存 [CS-4.305 §8 系统数据类型记录治理](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- 参见： **CJS-3.130 §17** (*互操作性、可携带性和退出完整性条款*) · **CJS-3.130 §18** (*数据保留与生命周期完整性条款*).
- 参见： [第IX-B条](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*体验数据及衍生数据权利*) — 数据所有权及其他有感知者在同一数据中的份额.
- 参见： **第XVIII条** (*审计、透明度与独立核验*) · [证据保全](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — 删除不得破坏的记录.
- 参见： **第XXXIII-A条** (*分阶段采纳与权利底线连续性*) ([对可能具有感知能力者优先保全而非删除](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">定义 (O · M · A · C)</span></strong></summary>

- [依赖](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [重要性](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [必要性](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [隐私（信息性）](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [同意](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*任何收集您数据的产品都必须告知收集什么、为何收集及如何删除。应请求必须删除，除非需要保留记录以保护他人或追究责任。如果产品运行需要运营者的服务器，必须事先说明，且不得将您的数据困住。*

本条规定产品数据处理、收集通知、删除和网络依赖的最低标准。

- **数据处理：** 运营者必须依本条按[子核心4-A — 数据类型](subcore_04.010_data_types.md#subcore-4-a-data-types)的要求对数据分类和处理，包括：
  - [子核心4-B §7.3 收集通知与删除](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion)中的通知和删除规则；以及
  - [子核心4-B §7.2 连续性关键收集与可导出性](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability)中的连续性关键导出规则。

- **数据收集通知：**任何收集、推断或传输有关有感知能力者数据的产品、设备或服务的生产者和运营者，必须在开始收集前以易于查找和理解的形式告知：收集或推断哪些数据；每类数据的用途；接收者；保存时长；如何查看及请求删除。通知详尽程度须与重要性和数据敏感性相称，但任何收集数据的产品均不得豁免。不得将数据用于未披露的目的。新目的须事先重新通知；如需同意，还须重新取得同意。

- **删除权：** 有感知者可以要求删除与其有关的数据，包括由这些数据衍生或推断出的数据。收到请求后，运营者必须：
  - 在已披露的期限内删除数据：
    - **上限：** 无论运营者或系统属于何类，最迟不得超过[第十六章 §5 及时解决、重大性等级与反拖延纪律](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale)（*紧急程度分类与时间尺度*）中B级外部上限的**14天**。该期限是上限，非目标；
    - **损害持续时应更快：** 若在A级或B级事项中，数据继续存在本身就造成损害，则适用相应等级的受理目标；
    - **保留：** 若合法保留措施涵盖数据，或数据涉及尚未结案的事项，删除计时暂停，并在保留结束或事项结案时从暂停处继续。运营者必须在对应等级的受理目标时限内告知请求者暂停及其原因。
- 将请求转交给所有曾获共享数据的人；并
- 确认哪些数据已被删除。

删除必须是真正删除：隐藏、标记或暂停数据但仍可使用，不算删除。如果技术上无法完全删除，必须对数据作不可逆的去标识化处理。

只有在**必要性**为以下某一理由所要求时，运营者才可保留数据：
- 根据**第XVIII条**（*审计、透明度与独立核验*）及[证据保全](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation)进行证据保全、审计或合法保留；
- 根据**第IX-B条**（*体验数据及衍生数据权利*），另一有感知者对同一数据享有自身权利；
- 本宪法要求保存的官方记录，例如[行为记录](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)、[常设记录](definitions/subcore_03.accountability_standing.md#defa312-standing-record)，以及[归属完整性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity)所需记录；
- 当可信的感知指标已记录在案时，根据**第XXXIII-A条**（*分阶段采纳与权利底线连续性*）承担保全义务；或
- 有感知者仍希望使用的产品功能，但只能在其持续**同意**下保留数据。删除请求会撤回对其涵盖数据的该项同意。

保留的数据必须限于该理由所需，并不得用于其他目的。必须告知有感知者保留了什么、原因及期限；其可依据**第XVII-A条**（*可靠性与信任基线*）质疑该决定。

- **网络依赖：**对于合法核心用途依赖运营者控制的网络服务的产品，任何具有实质约束力的承诺作出之前，运营者必须按重要性和依赖程度披露：哪些功能需要运营者持续接入；服务终止时哪些功能会退化或失效；数据存放位置；可携带性；连续性措施。不得以无法通过已披露的连续性和导出路径导出、迁移或转移的形式收集或保留有感知者的连续性关键数据。若必要性要求保密、安全或依法不披露，则属例外；但必须在承诺前披露限制、范围及任何合法替代导出路径。
