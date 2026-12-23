<!-- locale: ja -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: 4b29e77e34425fca46ed92267bcb8353c9c9c98b783213dd74b8d6f864a342cb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 第XX-B条：複雑性監査とモジュール化の要件
<details>
<summary><strong><span style="color: #2563eb;">トレース</span></strong></summary>

- 上位原則：第2章
  - [§4 安全](core_02.000_values_principles.md#4-safety-harm-constraint)、
  - [サブコア8-B §4 全システム認証評価](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)（S8-B §4）を経て
  - [サブコア8-B §6 権利の最低基準および領域別評価](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)、ならびに
  - [第2章 §17.5 モジュール型アーキテクチャと依存関係の規律](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline)（2.050 §17.5）および
  - [第2章 §20 統合的適用](core_02.050_governance_incentive_application.md#20-integrated-application)（2.050 §20）。
</details>

<details>
<summary><strong><span style="color: #2563eb;">定義（O · M · A · C）</span></strong></summary>

- [監査可能性](definitions/transparency_and_audit.md#defo11-auditability) · [O](definitions/transparency_and_audit.md#defo11-auditability) · [M](definitions/transparency_and_audit.md#auditability-a) · [A](definitions/transparency_and_audit.md#auditability-a) · [C](definitions/transparency_and_audit.md#auditability-c)
- [依存関係](definitions/efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/efficiency_capacity_dependency.md#dependency-a) · [A](definitions/efficiency_capacity_dependency.md#dependency-a) · [C](definitions/efficiency_capacity_dependency.md#dependency-c)
- [システム境界の完全性](definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/systems_institutions_charters.md#system-boundary-integrity-c)
</details>

<strong><span style="color: #2563eb;">実装：</span></strong> [理解可能性と複雑性の管理](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship)。

*平易に言えば、複雑さを技術的、組織的、契約的、手続的な壁として使い、監査、異議申立て、訂正を妨げてはなりません。*

本条は、複雑性監査、モジュール化、階層化の防止、プロトコル整合性に関する最低基準を定めます。

- **複雑性監査とモジュール化：**重要システムは、次の項目を独立して評価できなければなりません。
  - 複雑さ;
  - 依存関係の結合;
  - 故障モード;
  - 責任または観測可能性の引継ぎが行われる境界。
- **モジュール型アーキテクチャ：**重要システムは、構成要素、それぞれの責任、構成要素間の依存関係を独立して特定し、検査できるように**しなければなりません**。依存関係はインターフェースで明示し、機能上必要な範囲を超えてはならず、監査対象と同じ境界に対応付ける必要があります。責任と観測可能性は、すべての内部境界を越えて保たれなければなりません。責任を隠したり、システム全体の監査を妨げたりするモジュール構造は、次項の反階層化規則に反し、本要件を満たしません。
- **反階層化：**技術的、組織的、契約的、または手続的な階層化によって、監査、異議申立て、訂正を妨げるために複雑さを用いてはなりません。これは、[第2章 §5.2.4（*複雑さによる妨害の規律*）](core_02.000_values_principles.md#524-complexity-as-defeat-discipline)にある原則レベルの規律を権利の最低基準として定めるものです。
- **プロトコル整合性：**評価は次の内容と整合しなければなりません。
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship)（*理解可能性と複雑性の管理*）— *理解可能性と複雑性の管理***;
  - 採択済みの提示およびアーキテクチャ実装要件。

  CS-4.315（*理解可能性と複雑性の管理*）と組み込まれた実装要件が衝突する場合は、[最大限の保護効果](definitions/interpretation_and_compliance.md#defi-i8-fullest-protective-effect)をもたらす適用要件が優先されます。
