<!-- locale: zh -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. 依赖类型（Dep-A–P）

<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游: [子核心8-B 系统一致性认证评估](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- 参照阅读: [系统分类记录](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*简而言之，系统等级说明利害程度，依赖类型说明他方依赖程度及替代难度。两者都要记录。*

每个系统获得以下一种或多种依赖类型：

| 依赖类型 | 他方如何依赖 | 能否替代？ |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — 绝对依赖** | 失去它会立即或几乎立即丧失生存条件 | 否：在**生存相关**时间内没有可行后备、冗余或替代 |
| <a id="dep-b-operational-dependency"></a>**Dep-B — 运行依赖** | 他们需要它才能**正常**运作 | 能，在生存相关时间内 |
| <a id="dep-c-broad-dependency"></a>**Dep-C — 广泛依赖** | 它实质性影响参与者或系统间的协调、互动或结果，或更大群体、组织或系统对其有**广泛且持久**的依赖 | 替代可能困难，但没有它仍可保持核心功能 |
| <a id="dep-l-limited-dependency"></a>**Dep-L — 有限依赖** | 他们仅在**有限**情境中依赖它 | 能，所需时间和努力合理且无系统性影响 |
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — 无实质外部依赖** | 私人单位或自愿参与者以外无人依赖 | 无需替代 |

按以下方式确定并记录依赖类型：

- **采用发现的最强依赖：** 考察正常、劣化和对抗条件。包括依赖链、系统共同作用及多个系统累积产生的依赖。
- **与系统等级并列记录：** [系统分类记录](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) 必须写明两者。字母常相同，但一个结论不能替代另一个。例如极大型制造商仅凭风险可属A类，而买方仅为Dep-L依赖。
- **用途：** 依赖类型有助于确定谁是关键系统管理者（[子核心9-A §6 作为管理者的分类](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)）以及组件是否可承担较轻义务（[CS-8.305 §7 分类治理、披露与质疑](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
