<!-- locale: zh -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 609319ae70a6f1a55135abe4414ba55fb047a91d2a26e9229849a5eeb34d82d0 -->
<!-- source-title: 3.2 Classification Dimensions -->
<!-- source-anchor: #32-classification-dimensions -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="32-classification-dimensions"></a>
#### 3.2 分类维度

*简而言之，应根据系统的实际运行情况，综合评估风险、影响和依赖，包括依赖链、相互作用和规模效应。*

对每个具有重大影响的系统，都应在真实且可预见的运行条件下综合以下因素进行分类，不能只看实验室中的最佳情形。

- **风险**——故障、误用或劣化造成的伤害，包括
  - **如何发生**
    - 发生的**可能性**有多大
    - 发生得有多**快**
  - **有多严重**
    - 有多**严重**
    - 是否可以**逆转**
  - **影响何时出现**
    - **即时**、**延迟**、**累积**和**不可逆**的影响
- **影响**——对感知者、环境和其他系统影响的广度、规模与严重程度
  - 产生涌现结果的**相互作用**影响
- **依赖**——其他方面在多大程度上依赖系统，以及是否存在可行替代方案
  - 上游和下游的**依赖链**
- 规模上的**综合**影响（实际和可预见的），包括许多类似系统产生累积影响并实质性改变条件的情况

这些标签在**本子核心**中适用[第三章 基础定义](core_03.000_definitions_home.md#chapter-three-foundational-definitions)的独立定义（*风险*、*重大影响*、*依赖*，包括适用时的不可逆性）。

按以下方式得出认定。

- **反映每项重大变化**，无论其来自
  - 上述任何因素
  - [§3.5 时间与系统性影响](#35-temporal-and-systemic-effects)，例如阈值效应
  - [§3.6 对抗性与战略动态](#36-adversarial-and-strategic-dynamics)
- 后续条件变化时，依照[§8 重新分类](#8-reclassification)**重新分类**
