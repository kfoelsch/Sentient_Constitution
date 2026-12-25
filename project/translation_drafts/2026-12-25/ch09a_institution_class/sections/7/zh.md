<!-- locale: zh -->
<!-- source-file-sha256: 0001dd51af3c357b0519d7ab8810c05abf9dd7ea2016bd9f60feb22237e1f736 -->
<!-- canonical-section-sha256: a686d21444e1130e07582b33ecc13d581031abe1cb4b0ac01f8ffcd8685f7af0 -->
<!-- source-title: 7. Stewardship Criticality Levels -->
<!-- source-anchor: #7-stewardship-criticality-levels -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-stewardship-criticality-levels"></a>
### 7. 管理重要性级别

<details>
<summary><strong><span style="color: #2563eb;">追溯</span></strong></summary>

- 上游: [§6 Classification as Steward](#6-classification-as-steward).
- 结合阅读: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*关键系统管理*).

</details>

<br>

*简言之，CSS-A至CSS-C三个管理级别取决于对管理者的依赖程度及其失败的严重程度。级别决定CS-20.305（*关键系统管理*）中义务的严格程度。*

管理须反映风险、系统影响和依赖程度。级别决定[CS-20.305 — Critical System Stewardship](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship)所规定义务的规模和强度。

- **CSS-A（系统关键）：** 满足以下任一项。
  - 是A类运营、恢复或治理不可替代或几乎不可替代的依赖。
  - 其失败将在规定时间内造成涉及生存的情形或系统崩溃。
- **CSS-B（高度关键）：** 满足以下任一项。
  - 是B类运营、恢复或治理的重大高依赖组件。
  - 其失败将导致广泛、系统性或跨领域中断，但不会立即丧失生存条件。
- **CSS-C（中度关键）：** 管理者运营依[§6 Classification as Steward](#6-classification-as-steward)纳入的C类系统或依赖，且具有显著的协调或依赖影响。
  - **恢复时间：** 在此级别，替代或恢复仍可在**14天**内实现，即[Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale)的B级外部时限。

若同一组织也影响A类或B类，依[CS-20.305 §4 Scaling Obligations](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-4-scaling-obligations)以受影响的最高系统类别为准。不得为规避更高级别而将组织维持在CSS-C。
