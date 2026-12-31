# Def.C-S10.3 - zh

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 系统性

<details>
<summary><strong><span style="color: #2563eb;">追溯</span></strong></summary>

- 组别组成部分: [系统性影响与俘获](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- 配合阅读:
  - [系统性重大性](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [依赖](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [风险](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [级联故障](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [重大性](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*简言之，系统相互作用、相互依赖所产生的影响，而非单独考察一个部分所得的影响。*

- **定义**
  - **范围内:**
    - **涵盖系统互动及依赖关系产生的影响，包括来自 [依赖](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - 两个或更多组成部分的互动;
      - 依赖关系引起的跨系统传播;
      - 组成部分与其依赖关系间的反馈;
      - 各自低于阈值的影响累积.
    - 规则：评估系统互动和依赖关系产生的影响。
    - 不能作为辩解：单独的影响本身不能证明系统互动。
  - **范围外:**
    - 无互动的单一组成部分影响;
    - 无依赖关系所致跨系统传播的影响.
<a id="systemic-a"></a>
- **测量与评估**
  - **主要尺度：** [连续性测量类别](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *感知存在者和系统能否在生态上、可靠地并在故障中持续存在？*

    **主要评估：追踪以下各项间的互动影响**
    - 组成部分;
    - 依赖关系 [依赖](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - 它们之间的反馈回路.

    当孤立分析会低估下列事项的重大互动路径时，应进行追踪:
    - [重大性](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [风险](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [系统性重大性](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - 次要尺度：发现单一组成部分分析会遗漏的互动影响的配套尺度:
    - [系统性重大性](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [依赖](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [级联故障](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [重大性](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    次要评估：核查主要发现时，使用案例中相关的每项尺度，并将互动和传播发现纳入重大性及风险审查。各部分单独看来正常时仍应继续。
<a id="systemic-c"></a>
- **必须满足**
  - 主要失败：仅因单个元素未越过阈值便排除系统模式，包括:
    - 逐部分评估却从不评估互动;
    - 未评估依赖关系引起的传播;
    - 累积具有重大意义时仅孤立评估低于阈值的影响.
  - 次要失败：当[系统性重大性](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality)或共同组别纪律要求评估互动和传播时，以单一元素分析结束评估。

---
