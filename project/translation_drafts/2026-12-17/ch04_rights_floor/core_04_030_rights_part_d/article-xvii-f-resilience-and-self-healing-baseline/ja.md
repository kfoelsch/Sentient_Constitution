<!-- locale: ja -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 第XVII-F条：レジリエンスと自己修復の基準

<details>
<summary><strong><span style="color: #2563eb;">参照経路</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">定義 (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">実施（非規範的）</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*平易に言えば、問題が起きたとき、システムはそれを検知し、損害の拡大を止め、回復しなければなりません。しかし「自己修復」を、問題の隠蔽、誰かの権利のひそかな剥奪、故障原因の調査の省略に使ってはなりません。修復の成功を確信できない場合は、推測で修復を試みるのではなく、安全に停止するべきです。*

本条は、検知から根本原因の解明までの回復基準を定めます。

- **要件：**本条の対象となるすべてのシステムは障害から回復できなければなりません。システムの影響、他者の依存、リスクが大きいほど、より強い回復能力が求められます。これは**II**の[**§10 レジリエンスと自己修復の設計**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)および**III**の[**自己修復**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing)に従います。
- **問題を適時に検知する：**システムは、故障、性能低下、部分的な停止、憲法上の限界違反を十分な速さと可視性をもって検知し、**第XVIII-A条**（*監査可能性と観察可能な証拠*）の記録基準を満たさなければなりません（[監査可能性](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)）。通常運転だけでなく、回復プロセス自体にも適用されます。
- **損害を封じ込める：**回復によって障害の拡大を制限しなければなりません。回復中、システムは以下をしてはなりません。
  - 障害を他の部分やシステムへ伝播させる（[連鎖的な障害](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure)参照）。
  - 故障し修理中と宣言した範囲**外**にあるセンティエント、運用者、他のシステムに属する保存データ、認証情報、義務、設定を変更する。
    - 唯一の例外は、第XVIII-A条（*監査可能性と観察可能な証拠*）に基づき記録され変更者まで追跡でき、他者に重大な影響がある場合は、第六章と整合する、相応の通知、許可、または異議申立て可能な引継ぎを伴う変更です。 [XVIII-A](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)
  - 障害前に有していた範囲を超えて、自らの権限（許可、アクセス、実行できる行為の範囲）を拡大する。
- **不確実なら安全側に停止：**自動修復が機能するか明らかでない場合、推測に基づく修復を試みず、安全に停止し、問題を隔離（検疫）するか、秩序立てて制御を引き渡さなければなりません。他の選択肢が同等であれば、**第XXI-B条**（*監査可能性、異議申立て、可逆性の優先*）の[可逆性](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility)の選好に従い、最も容易に元に戻せる手段を選びます。
- **隠蔽しない：**自動回復によって**第XXI条**（*根本原因分析と適応的対応*）に基づく故障原因調査に必要な証拠を隠し、消去し、遅らせてはなりません。
  - すべての回復措置、回復の試み、保留または阻止された回復の試み自体を**第XVIII-A条**に基づき記録し、各事項に異議申立てができなければなりません（[異議申立て可能性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)参照）。
- **縮退モードでも権利を保護する：**システムが縮退モードやバックアップモードで稼働しているときも、**IV**の権利最低基準を保護しなければなりません。それができない場合は、保護をひそかに削るのではなく、問題を明示してエスカレーションする必要があります。
  - 「自己修復」を理由に権利最低基準の保護をひそかに弱めることは、本憲法への違反です。そのような事案には、**第XVII-C条**（*偽りの信頼と誤解を招く依存の禁止*）（偽りの信頼の禁止）および**第XXXIII条**（*移行統治、継続性、基準の再設定*）（移行統治）が適用されます。
- **自律的に行動するシステムの限界：**高自律システムが自己修復する場合は、**第XVII-E条**（*高自律システムとツール媒介プロセスの完全性*）が適用されます。
  - 回復権限を、誰かの異議申立て権（[異議申立て可能性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)参照）、**第XVII-A条**に基づく異議申立て、または**第XVIII条**（*監査、透明性、独立検証*）に基づく独立検証を回避するために使用してはなりません。
- **回避策は修正ではない：**自動回復でシステムが再稼働しても既知の欠陥が残る場合、システムの状態は最終ではなく暫定です。以下を継続しなければなりません。
  - **第XXI条**（*根本原因分析と適応的対応*）に基づく根本原因の特定義務。
  - **第XVIII-A条**（*監査可能性と観察可能な証拠*）に基づく、欠陥修正の見込み時期の開示。
- **無期限の遅延は禁止：**運用者の作業負担の軽減（[回避可能な負担](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden)および[II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)参照）を、安全または権利最低基準に重大な影響を及ぼす欠陥の修正を無期限に先送りする理由にしてはなりません。
