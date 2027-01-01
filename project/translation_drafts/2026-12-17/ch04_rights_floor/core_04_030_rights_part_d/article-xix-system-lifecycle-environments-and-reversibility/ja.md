<!-- locale: ja -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: caba3e9fb537b63f3aa1a1515303b2d06277f4eef777a28e48c331bea7070c66 -->
<!-- source-title: Article XIX: System Lifecycle, Environments, and Reversibility -->
<!-- source-anchor: #article-xix-system-lifecycle-environments-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

### 第XIX条：システムのライフサイクル、環境、可逆性

<details>
<summary><strong><span style="color: #2563eb;">併読</span></strong></summary>



</details>

<details>
<summary><strong><span style="color: #2563eb;">参照経路</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§7](core_02.000_values_principles.md#7-freedom-bounded-agency)
- [§12](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)
- [§15](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth)
- [§18](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement)
- [Article XXIII](#article-xxiii-innovation-experimentation-and-creative-freedom) · [Article XVIII](#article-xviii-audit-transparency-and-independent-verification) · [Article XVII-F](#article-xvii-f-resilience-and-self-healing-baseline) · XVII-F

</details>

<details>
<summary><strong><span style="color: #2563eb;">定義 (O · M · A · C)</span></strong></summary>

- [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Materiality](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [安全（憲法上の制約）](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-c)
- [Epistemic Integrity](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) · [O](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-o) · [M](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [A](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [C](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">実施（非規範的）</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [System Classification Machinery](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery)

</details>

<br>

*平易に言えば、**第XIX条**（*システムのライフサイクル、環境、可逆性*）は、ライフサイクルと可逆性に関する権利最低基準です。外部世界に重大な影響を及ぼすシステムは、実験環境と本番環境を実質的に分離しながら、設計、試験、段階的導入を行い、問題発生時に損害を元に戻すか封じ込める実行可能な方法を備えなければなりません。実際には外部世界に影響しているのに、「実験用」や「低影響」と表示して保護を回避してはなりません。*

本条は、[二つの憲法上の目的](core_00.000_preamble.md#two-constitutional-aims)に基づき、システムのライフサイクル、環境、可逆性に関する**憲法上の最低基準**を定めます。

- **繁栄：**センティエントは設計、試験、導入、変更の全段階で保護されます。影響と依存の増大に応じ、安全、[認識論的完全性](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity)、異議申立ての権利を保ち、放置すれば損害が残る場合にはロールバック、封じ込め、補償的な回復を行います。
- **継続性：**ライフサイクル規律は時間と規模を通じて維持されます。環境を分離し、拡大を記録・監査可能にし、システムが交換困難または共有インフラに深く組み込まれるにつれて可逆性がひそかに失われないようにします。

正当な追求は、[憲法上の四本柱](core_00.000_preamble.md#constitutional-tetrad)を通じて、[実質的利害](core_00.000_preamble.md#material-stake)に応じて行われます。

- **参加：**保護対象の利益に重大な影響を及ぼす拡大、分類、導入の決定について、ステークホルダーに見える説明を求めること。機能上のライフサイクル全体を通じて開かれた異議申立て経路も含みます。
- **監督：**分離可能な環境、文書化された昇格・拡大、段階的導入の記録、影響・依存・不可逆性に応じた監査証跡。
- **説明責任：**システムのスチュワードは、リスクの誤分類、安全環境の迂回、外部影響の隠蔽、比例的予防なしに回復を不可能にする導入について責任を負います。回避が立証された場合、監査、当事者適格審査、紛争解決を行います。
- **適時性：**遅延により被害が不可逆となる、または異議申立て・救済が事実上利用不能になる前に、ロールバック、封じ込め、是正的なエスカレーションを行うこと。

センティエント、共有インフラ、環境に重大な影響を及ぼすシステムは、規律あるライフサイクル統治に基づき設計、試験、導入しなければなりません。リスクは影響、依存、不可逆性に応じて拡大します。

センティエントは、機能上のライフサイクル全体を通じて安全、認識論的完全性、異議申立ての権利を守るスチュワードシップを受ける権利を有します。

[8-G](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)

- A、B、C級。生存、重要サービス、大規模調整が依存するシステムや、リスク・影響が広範なものは完全な規律を要する。環境を分離し、昇格規則を書面化し、段階的に導入し、復元方法を試験する。変更は慎重に行う。
- L級。重大な損失なく離脱できる地域限定の低影響システムで、地域ゲームやクラブの予定表など。軽いが実質的な規律とする。完全な環境連鎖なしに規則、内容、設定、コードを毎日変更できるが、重要な変更を通知し、速やかな復元・修正を可能にし、参加者の蓄積を守る。
- P級。私的で封じ込められたシステムと、分野別実質性の全基準を下回る通常の地域活動。Pの間、完全な連鎖は指針である。本条の権利と全憲法上の制約は拘束力を持つ。封じ込められた実験システムの軽い経路はXXIIIが規律する。 [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality)
- 分類が不確実なら、実質性の不確実性とCS-8.305 §1に従い、確定まで上位級として扱う。 [P-S1.8](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s18-materiality-under-uncertainty) [CS-8.305 §1](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)

分類はCS-8.305と下位中核8-Aに従い定める。 [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

下位中核8-Aと実施文はこの最低基準を実施し、狭めてはならない。 [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

XXIIIによるPの軽い扱いは外部影響がないか、影響が封じ込められると実証された間だけ。分野別の全基準未満の通常地域活動はサンドボックスでなくてもPであり、封じ込め試験を課さず全憲法上の制約に従う。Lは影響が地域内で限定され、重大な損失なく離脱できる間だけ軽い義務となる。そうでなければ8-A §8.1に従い再評価し、必要なら上位級に移す。 [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) [8-A §8.1](subcore_08.010_system_classification.md#81-reclassification-edges) [8-A §8.1](subcore_08.010_system_classification.md#81-moving-to-a-higher-system-class)

CS-4.345 §3はゲームや創造・娯楽システムが迅速な変更を続けられる場合と完全経路が必要な場合を定める。 [CS-4.345 §3](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-3-creative-entertainment-and-expressive-systems)
