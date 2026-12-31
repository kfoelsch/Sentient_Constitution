<!-- locale: ja -->
<!-- source-file-sha256: 6cb8f8dddc6ac7e990564b14b443487af3d736dd69a61c1f05da45344415d567 -->
<!-- canonical-section-sha256: 529111712a0d4f2a17102e13468d5b4f411f91459ba86d977ca87571399945aa -->
<!-- source-title: 2. Why Institutional Alignment Certification Exists -->
<!-- source-anchor: #2-why-institutional-alignment-certification-exists -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="2-why-institutional-alignment-certification-exists"></a>

### 2. 機関整合性認証が存在する理由

<details>
<summary><strong><span style="color: #2563eb;">参照経路</span></strong></summary>

- 上流: [Subcore 8-B §2 Why System Alignment Certification Exists](subcore_08.020_system_alignment_certification_evaluation.md#2-why-system-alignment-certification-exists); [Chapter Five §3 When System and Institutional Charters Are Required](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required).
- 併読: **Article XIII-B** (*機関の設立と事業創出*); [Subcore 9-D §4.1 Go-Live for an Institution](subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#41-go-live-for-an-institution).

</details>

<br>

機関整合性認証とシステム整合性認証は、リンクで結ばれた二つの認証である。関係は**リンクによる構成**であり、包含ではない。図の矢印はシステム認証記録から、それを引用する各機関認証記録へ向かう。機関に属さないシステムには矢印がなく、必要もない。システムを運用しない機関には機関認証記録だけがある。

```mermaid
%%{init: {"flowchart": {"rankSpacing": 50, "nodeSpacing": 40, "padding": 12}}}%%
flowchart TB
    S1["副編8-B（本ファイル外）<br/>システム認証記録<br/>システム 1<br/><br/>システムに属し、リンクで引用、複写なし"]
    S2["副編8-B（本ファイル外）<br/>システム認証記録<br/>システム 2<br/><br/>システムに属し、リンクで引用、複写なし"]
    I1["副編9-F §3<br/>&nbsp;&nbsp;機関認証記録&nbsp;&nbsp;<br/>機関 A<br/><br/>システム1と2をリンクと版で引用し、機関の責任のみ追加"]
    I2["副編9-F §3<br/>&nbsp;&nbsp;機関認証記録&nbsp;&nbsp;<br/>機関 B<br/><br/>システム2を同じリンクで引用し、複写や再決定なし"]
    S1 -.-> I1
    S2 -.-> I1
    S2 -.-> I2
    style S1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style S2 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I1 fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I2 fill:#1e293b,stroke:#2563eb,color:#ffffff
```

リンクによる構成には二つの側面があり、まず機関側から説明する。

機関側では：

- **機関認証記録はシステムの記録を引用し、再評価しない：** システム認証記録をリンクで引用し、その版を示す。本ファイルはシステム評価や分類をやり直さず、結果、状態、認証条件も変更しない。
- **機関の認証によってシステムの状態は引き上げられない：** 「未認証」のシステムは、機関の状態にかかわらず「未認証」のままである。認証を受けたシステムも、機関についての認定から保護されない。
- **機関に関する事実は一度だけ認定する：** [Subcore 8-B §4.1 Governance, Incentive, and Contestability Discipline](subcore_08.020_system_alignment_certification_evaluation.md#41-governance-incentive-and-contestability-discipline) が運営者の統治とインセンティブを問う場合、運営者について最新の機関認証記録があれば、その事実をリンクで提示できる。それらの事実が当該システムにとって十分かどうかは、システムのフォーラムが決める。同じ機関の事実について、理由をシステム認証記録に示さず、異なる認定をしてはならない。

システム側では：

- **システム認証記録はシステムに属する：** [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)に基づくシステム自身の認証記録である。
- **複数の機関が同じ記録を引用できる：** [Chapter Five §3 When System and Institutional Charters Are Required](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required)に従い、一つのシステムを複数の機関が運用、管理または重大に制御し得る。各機関は同じ記録を引用する。
- **システムは機関に属する必要はない：** 単独のセンティエントは機関ではないため、所属機関のないシステムもある。機関のないシステムは[Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)だけで認証され、本ファイルを必要としない。機関に属する場合も同じ手続で認証される。本ファイルは機関用の別記録を加えるもので、システム認証の一段階ではない。

**根拠：**

- 前文
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad)：本ファイルが担う要素
    - [Participation](definitions/subcore_03.apex_participation_leg.md#participation)：機関の影響を受ける者は、その評価で懸念を提起できる。
    - [Accountability](definitions/subcore_03.apex_accountability_leg.md#accountability)：機関は実際に何を決定し、何を保有しているかによって評価される。
    - [Oversight](definitions/subcore_03.apex_oversight_leg.md#oversight)：分類が高いほど、審査の独立性も高くなる。
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims)：本ファイルが資する二つの目的
    - [Flourishing](core_00.000_preamble.md#flourishing)：その決定が影響を受ける知覚主体に資する機関だけが認証される。
    - [Continuity](core_00.000_preamble.md#continuity)：評価は共有システムを脅かす前に弱点を発見する。
- 第二章の原則
  - [§7.2 Assembly, Collective Organization, and Institutional Formation](core_02.000_values_principles.md#72-assembly-collective-organization-and-institutional-formation)；
  - [§17.1 Governance as Authorized Structure](core_02.050_governance_incentive_application.md#171-governance-as-authorized-structure)；
  - [§19.1.4 Role-Depth and Material-Responsibility Pathways](core_02.050_governance_incentive_application.md#1914-role-depth-and-material-responsibility-pathways)；
  - [§19.6 Keeping Responsibility When Ownership or Structure Changes](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes)；
- 第四章の条文
  - [Article XIII-B](core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation) (*機関の設立と事業の創出*)；
  - [Article XIII-C](core_04.020_rights_part_c.md#article-xiii-c-recertification-for-new-material-authority)（*新たな重大な権限の再認証*）
  - [Article XV-A](core_04.020_rights_part_c.md#article-xv-a-non-capture-structure)（*支配防止構造*）
  - [Article XVIII](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification)（*監査、透明性および独立検証*）

