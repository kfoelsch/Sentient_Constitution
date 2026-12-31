<!-- locale: zh -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 6a4328fcc3cf4480f6006d74a796281ddd7c9678a7fb0d3cd8a72152541692af -->
<!-- source-title: 5.2 Class B: Critical, High-Dependency, Systemically Significant Systems -->
<!-- source-anchor: #52-class-b-critical-high-dependency-systemically-significant-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="52-class-b-critical-high-dependency-systemically-significant-systems"></a>
#### 5.2 B类：关键、高依赖、具有系统重要性的系统

*简言之，依赖方无法在缺少该系统时维持核心功能，但系统失效不会立即导致生存丧失，且仍可在与生存相关的时间内替代。义务依然严格并须持续验证。若灾难还需要另一次独立故障且独立保障措施能及时阻止，增加生存性危险的系统也归此类。*

B类通常是社会、国家或多个领域所依赖的基础设施、控制或路由层或访问网关层。 它们可控制关键基础设施或基本服务的访问，但无法独立决定生存关键资源是否可用。 故障可能级联，但仍可在生存相关时间内控制或恢复，未缓解或合并的故障则可能升级为生存关键影响。 即使无人依赖，系统也可仅因风险而归入B类。

**B类 — 阈值** (任一路径达到至少B类)
- **风险路径:** 每年处于风险中的LEQU达到以下B类区间 [§4.1 风险线](#41-risk-line)
- **生存性风险路径：** 无论结果多么不可能，系统都实质性地促成**可信的**[生存性风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk)（环境压力参见[§4.1 风险线](#41-risk-line)）。仅当每条此类因果路径均满足以下全部条件时，系统才保持B类且不属A类。
  - **需要另一次故障:** 该结果还需要至少一次独立于系统且不会由系统自身故障引发的故障
  - **独立保障措施能够阻止:** 已证明运营方控制范围之外的保障措施能在伤害不可逆之前阻止结果。若该措施丧失或无法再证明有效，系统属A类
  - **合并评估:** 将共同控制或可能因同一原因失效的系统视为一体评估时，两点仍成立
  - **由运营方证明:** 运营方承担证明全部事项的责任，存在疑问时系统属A类
- **依赖路径** (全部须成立):
  - 依赖方**正常**运作所必需
  - 故障本身**不会**造成生存条件**立即**丧失
  - 应急时即使造成重大中断、降级或成本，也可在生存相关时限内缓解、绕过、恢复或替代
  - 依赖方没有它就**无法**维持**核心功能**（即使降级运行）

B类系统的典型模式:

- **其作用:**
  - 使生存关键或其他基础设施级系统得以运行、提供中介或支持，但不构成故障即可独立导致有感知生命立即丧失的时间关键路径
  - 在正常条件下对关键系统的有效运行、协调或可访问性**具有运行必要性**
- **其故障:**
  - 故障通过依赖链**间接传播**
  - 依赖方即使降级或低效运行也**无法**维持核心功能，包括依赖方系统范围内的运行退化，扰乱多个系统或领域的协调、功能或可靠性

**不属B类的情形:**

- 风险结果低于B类，依赖方可在降级或替代配置下继续，系统未实质促成可信的 [生存性风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) → **C**
- 无替代的生存关键路径，或可信的[生存性风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk)中满足[§5.1 A类](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)生存性风险路径者 → **A**
