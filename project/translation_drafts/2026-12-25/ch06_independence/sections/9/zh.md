<!-- locale: zh -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. 行为记录与可归责交接

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游依据:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [实质性约束行为记录](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [可归责行为](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [归责完整性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [记录完整性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- 下游应用: [CS-19.305 §10 可检查的可归责行为](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — 共同席位规则](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*机器可核查的基本表单，支持流程，不构成第二定义*).
- 参阅: [§5 错误席位转交](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*简言之：每项实质性约束行为都有一份行为记录，说明发生了什么、谁担任各席位、作出了什么决定，以及质疑应提交至何处。*

每项实质性约束行为都必须有一份可识别的[实质性约束行为记录](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)（**行为记录**）。行为记录可以纳入一份适用的流程特定正式记录中，也可以由一组可归责且保持完整性的相互关联正式记录组成。如果现有正式记录或关联记录组清楚识别所有必要要素、保留它们之间的链接及版本历史，并可通过授权的正式记录路径访问，则无需另行制作重复文件。

行为记录至少必须标明：

- 稳定的记录标识、当前版本以及实质性创建和变更时间戳；
- 行为、其实质范围、状态及适用权限；
- 发起席位、持有人及权限；
- 核验或授权席位、持有人、适用标准、认定、实质条件或理由，以及认定时间；
- 记录席位、持有人、保管权限及录入的版本；
- 质疑席位或公开发布的质疑路径，以及当前质疑或纠正状态；
- 每项委托、回避、替代、获准合并或紧急偏离；以及
- 重建该行为所需的实质性证据与记录链接、交接、拒绝、条件、未解决异议、时限、被取代版本及纠正信息。

流程可以要求高于此最低标准的内容，例如针对其工作类型设置额外或更严格的字段。但不得遗漏或违背上述任何项目，也不得以无法重构该行为的形式保存记录。

合法的隐私、保密和安全规则决定谁可以查看受保护材料以及如何分享这些材料。当获授权的审查者需要官方记录轨迹来核查、质疑或纠正该行为，或寻求补救时，这些规则绝不能成为抹去官方轨迹或使其无法使用的理由。

日志可以显示谁做了什么，但其本身不能证明行为有效。由采取行动的有感知者或系统创建的日志、签名、模型轨迹、检查清单或证明，其作用有限：

- 这些材料可以提供证据，或链接到行为记录。
- 这些材料不能替代独立审查与决定，也不能替代行为记录本身。
