<!-- locale: zh -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 弱化使定义失效

本节规定定义的构建和解读方式。系统在实践中是否未满足定义、哪些规避模式应计入，由[Subcore 3-B §3 定义完整性与防规避约束](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints)和[第4节 从可观察系统行为认定不合规](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)规定。

如果定义的构建、解读或适用允许一部分得到满足，同时
- 削弱、绕开或与另一部分冲突；
- 在整个系统运行时产生不符合定义完整含义、评估及现实要求的结果；
- 仅允许部分通过、仅在选定案例或特定条件下通过，而这些结果无法在定义实际要求的条件下成立，

则该定义未得到满足。
