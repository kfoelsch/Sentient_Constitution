<!-- locale: ja -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 第II-E条： データ取扱いとネットワーク依存

<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：第二章
  - [§4 安全](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 中核的トレードオフ原則](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [サブコア 8-B §4 システム全体の認証評価](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) を通じて
  - [サブコア 8-B §6 権利の下限と領域の評価](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- 併せて読む： [第XXIV-A条](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*ポータビリティの権利*).
- 併せて読む： **[サブコア 4-A — データの種類](subcore_04.010_data_types.md#subcore-4-a-data-types)**, 特に [サブコア 4-B §7.2 継続性に不可欠な収集とエクスポート可能性](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); システムデータ型記録は次に従って維持される [CS-4.305 §8 システムデータ型記録の管理](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- 併せて読む： **CJS-3.130 §17** (*相互運用性、ポータビリティおよび退出の完全性の条件*) · **CJS-3.130 §18** (*データ保持とライフサイクルの完全性の条件*).
- 併せて読む： [第IX-B条](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*経験データと派生データの権利*) — データ所有権と同じデータにおける他のセンティエントの持分.
- 併せて読む： **第XVIII条** (*監査、透明性および独立検証*) · [証拠保全](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — 削除によって無効にしてはならない記録.
- 併せて読む： **第XXXIII-A条** (*段階的採用と権利の下限の継続性*) ([感覚能力の可能性がある者について削除より保全を優先すること](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">定義 (O · M · A · C)</span></strong></summary>

- [依存](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [重要性](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [必要性](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [プライバシー（情報上）](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [同意](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*あなたのデータを収集する製品は、何を、なぜ収集し、どう削除できるかを知らせなければならない。依頼があれば削除する。ただし他者の保護や責任の明確化に記録が必要な場合を除く。製品が動作に運用者のサーバーを必要とする場合は、事前に明示し、データを囲い込んではならない。*

本条は製品データの取扱い、収集通知、削除およびネットワーク依存の最低基準を定める。

- **データの取扱い：** 運用者は、本条に従い、[サブコア4-A — データの種類](subcore_04.010_data_types.md#subcore-4-a-data-types)が求めるとおりにデータを分類し、取り扱わなければならない。これには以下を含む。
  - [サブコア4-B §7.3 収集通知と削除](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion)の通知および削除の規則。ならびに
  - [サブコア4-B §7.2 継続性に不可欠な収集とエクスポート可能性](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability)の継続性に不可欠なエクスポートの規則。

- **データ収集通知：**感覚ある存在に関するデータを収集・推定・送信する製品、機器、サービスの製造者および運用者は、収集開始前に、見つけやすく理解しやすい形で次を知らせなければならない。収集・推定するデータ、各種類の目的、受領者、保存期間、閲覧方法と削除請求方法。通知の詳しさは重要性とデータの機微性に応じるが、データ収集製品に例外はない。開示されていない目的にデータを使ってはならない。新しい目的には事前の新たな通知が必要であり、同意が必要な場合は新たな同意も必要である。

- **削除権：** センティエントは、自らに関するデータと、そのデータから派生または推定されたデータを含め、削除を求めることができる。請求を受けた運営者は、次を行わなければならない。
  - 通知済みの期間内にデータを削除する。
    - **上限：** 運用者やシステムの分類にかかわらず、[第十六章 §5 適時の解決、重要性の階層および遅延防止規律](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale)（*緊急度分類と時間尺度*）の階層Bの外限である**14日**以内とする。この期間は上限であり、目標ではない。
    - **害が続く場合はより迅速に：** 階層AまたはBの案件でデータが存在し続けること自体が害を生む場合、対応する階層の受付目標を適用する。
    - **保全措置：** 合法的な保全措置がデータを対象とする場合、またはデータが未解決の案件に関係する場合、削除の時計は停止し、措置の終了または案件の終結時に停止した時点から再開する。運用者は対応する階層の受付目標内に、停止とその理由を請求者に知らせなければならない。
- データを共有したすべての相手に請求を伝達する。
- 何を削除したか確認する。

削除は実質的でなければならない。データを隠す、フラグ付けする、または停止しても利用可能なままなら、削除ではない。完全削除が技術的に不可能な場合、データを不可逆的に非識別化しなければならない。

運営者は、**必要性**により次のいずれかの理由が求める場合に限り、データを保持できる。
- **第XVIII条**（*監査、透明性、独立検証*）および[証拠保全](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation)に基づく証拠保全、監査、または適法な保全措置。
- **第IX-B条**（*経験・派生データの権利*）に基づく、同じデータに対する別のセンティエント自身の権利。
- この憲法が保存を求める公式記録。たとえば[行為記録](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)、[継続記録](definitions/subcore_03.accountability_standing.md#defa312-standing-record)、および[帰属の完全性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity)に必要な記録。
- 信頼できる感覚性の指標が記録にある場合の、**第XXXIII-A条**（*段階的採用と権利床の継続性*）に基づく保存義務。
- センティエントが引き続き望む製品機能。ただし、継続的な**同意**がある場合に限り保持できる。削除請求は対象データに関する同意を撤回する。

保持データは、その理由が必要とする範囲に限り、他の目的に使用してはならない。何を、なぜ、いつまで保持したかをセンティエントに知らせなければならず、センティエントは**第XVII-A条**（*信頼性・信頼の基準線*）に基づき判断に異議を申し立てることができる。

- **ネットワーク依存：**合法的な中核利用が運用者管理のネットワークサービスに依存する製品では、重要な拘束力ある約束の前に、重要性と依存度に応じて次を開示しなければならない。継続的な運用者アクセスが必要な機能、サービス終了時に劣化または停止する機能、データの所在、移行可能性、継続措置。継続上重要なセンティエントのデータを、開示済み経路でエクスポート・移行・転送できない形式で収集または保持してはならない。必要性により秘密保持、安全、または適法な非開示が必要な場合は例外となる。その場合、制限と範囲、および適法な代替エクスポート経路を約束前に開示する。
