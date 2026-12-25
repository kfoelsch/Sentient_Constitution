<!-- locale: zh -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 认证顺序

```mermaid
flowchart TB
  subgraph Inst["机构（可未经认证成立和运作）"]
    direction TB
    I1["1. 对机构分类<br/>并列出其系统"]
    I2["2. 评估风险并<br/>规划保障措施"]
    I3["3. 在认证范围内运作<br/>并报告重大变更"]
  end
  subgraph Con["宪法论坛与监督"]
    direction TB
    C1["A. 核实类别和<br/>独立风险评估"]
    C2["B. 评估要求并<br/>核实风险披露"]
    C3["C. 独立论坛审查<br/>与利益相关方异议"]
    C4["D. 记录结果并发布<br/>机构认证记录"]
    C5["E. 审查新增权限或<br/>重大变更"]
    C6["F. 必要时重新启动受影响<br/>系统的认证审查"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|认证范围| I3 --> C5 --> C6
  C4 -.->|未认证：<br/>纠正并重新提交| I2
  C6 -.->|重新启动审查| I2
```

机构的地位、任何获认证权限的范围以及与系统认证的关系，均遵循具体的结果规则。本章不将机构认证作为机构成立或继续运作的前提条件。
