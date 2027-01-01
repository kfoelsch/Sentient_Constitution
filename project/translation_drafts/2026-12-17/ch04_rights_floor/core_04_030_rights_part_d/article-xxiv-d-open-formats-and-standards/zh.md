<!-- locale: zh -->
<!-- source-file-sha256: 30aaee79b095b24cbd057860d84040a195bccddc41fef8d7cb3a85d30ee36501 -->
<!-- canonical-section-sha256: 1214656add031928ceb02b4a24561889a28a36feaf97d0ef1d5a22353ed3e632 -->
<!-- source-title: Article XXIV-D: Open Formats and Standards -->
<!-- source-anchor: #article-xxiv-d-open-formats-and-standards -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 第二十四-D条：开放格式与标准

- 上游原则：[第二章 §15.3 开放愿景](core_02.040_stewardship_capacity_principles.md#153-openness-aspiration)（2.040 §15.3）、[第二章 §7 自由](core_02.000_values_principles.md#7-freedom-bounded-agency)（2.000 §7）以及[§11 市场结构](core_02.010_values_principles_continuity_aim.md#11-market-structure)。
- 配合阅读：[第二十条](#article-xx-comprehensibility-and-complexity-stewardship)；[第二十四-A条](#article-xxiv-a-portability-rights)；[第二十四-B条](#article-xxiv-b-reciprocal-interoperability-boundaries)；[第二十四-C条](#article-xxiv-c-anti-lock-in-rule)；[子核心 4-A](subcore_04.010_data_types.md#subcore-4-a-data-types)及[CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling)；CJS-3.130 §17（互操作性、可移植性与退出完整性条款）。

- [系统性锁定](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-c)
- [依赖](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [比例原则](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

*简单来说：系统应采用开放格式、接口和协议，使任何人都能无需许可或付费地读取并据此构建；只有在开放方案无法满足要求时，才可例外。只要可行，退出路径必须提供开放格式。本条约束系统，不规定个体选择格式的方式；开放格式也不意味着内容开放。*

本条确立系统适用的开放格式底线：

- **优先开放：** 系统应优先采用开放格式、接口和协议。实质影响和依赖程度越高，此要求越强。
- **开放的判定：** 格式、接口或协议符合以下条件时才算开放：
  - 完整规范向公众公开；
  - 任何人都可在无需许可、费用或版税的情况下实现；并且
  - 任何单一方都不能单方面更改；若该方停止支持，其他人可以自由分叉并继续维护。

  有文档但未满足任一条件的格式，就本小条而言属于封闭格式；不过它仍优于没有文档的格式。
- **分层义务：**
  - **退出：** 根据**第二十四-A条**（可移植权）提供的导出和迁移路径，只要开放格式能在不实质损失结构、元数据、关系或保真度的情况下承载数据，就必须至少提供一种开放格式。
  - **互操作性：** 根据**第二十四-B条**（互操作边界）设定的集成边界，默认必须采用开放标准和协议；只有依照本小条获得正当理由时，才可采用封闭方案。
  - **内部及原生格式：** 系统应优先采用开放格式进行存储和原生工作。采用封闭格式时，必须给出理由；实质影响和依赖程度越高，理由要求越严格。
  - **面向公众的数据：** 面向公众发布的数据，包括依照**[子核心 4-A—数据类型](subcore_04.010_data_types.md#subcore-4-a-data-types)**及**[CS-4.305—信息类型与处理](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling)**所列的 O、E、W 类数据，默认必须以开放格式发布。
- **封闭格式的正当理由：** 只有在没有开放替代方案能满足实质要求（例如保真度、性能、安全、安保、可访问性或专门功能）时，才可采用封闭格式、接口或协议。采用时，系统必须：
  - 以可审计的形式记录理由；
  - 仍提供现有最佳的开放导出方式，并披露该导出会损失什么；
  - 充分记录封闭格式以便迁移，或将相关文档交由独立托管方保存；并且
  - 定期审查该选择，并在每次产生实质影响的认证或重新验证时审查，以考虑开放替代方案的发展。

  便利、运营成本节省或既有地位本身不足以证明封闭格式正当。若封闭格式的主要作用是阻止退出或切换，则违反**第二十四-C条**（反锁定规则）。
- **采用过渡：** 在本小条首次适用于某系统时，该系统已投入运行的，默认必须披露迁移计划，并在**一年内**满足互操作性、内部格式和公共数据义务。
  - 采用方可通过[第二十三章](core_22.000_incorporation.md)纳入程序，为不同系统类别设定不同的采用过渡期，并公开说明理由。
  - 只有在特殊情况下，且依照适用的举证责任要求提供有记录、可审查、有时限的理由，系统才可获准延期。
  - 退出义务不适用采用过渡期。
- **范围与限制：**
  - 本小条约束系统。它不规定个体 sentient 自己的作品应使用何种格式，尽管鼓励其优先选择开放格式。只要开放格式满足个体需求，系统不得要求其使用封闭格式。
  - 开放格式不等于开放内容。保密、加密以及子核心 4-A 每种数据类型的处理保护均不受影响。
  - 按照**第二章 §15.3**（开放愿景），开放性不得凌驾于**安全**、**真相**、正当保密或安保约束之上。

**前一文件：** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)

**后一文件：** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)
