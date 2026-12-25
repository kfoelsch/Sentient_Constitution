<!-- locale: zh -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 认证顺序

```mermaid
flowchart TB
  subgraph Sys["系统与运营者"]
    direction TB
    S1["1. 分类系统<br/>并提交证据"]
    S2["2. 评估风险并<br/>规划保障措施"]
    S3["3. 完成通知和<br/>上线前提条件"]
    S4["4. 运行、监测并<br/>应对事件"]
  end
  subgraph Con["宪法论坛与监督"]
    direction TB
    C1["A. 核实类别及<br/>独立风险评估"]
    C2["B. 评估各领域并<br/>核实风险披露"]
    C3["C. 独立论坛审查及<br/>利益相关方异议"]
    C4["D. 作出处置并发布<br/>认证条件"]
    C5["E. 核实前提条件并<br/>发布认证记录"]
    C6["F. 审理质疑、<br/>重新认证或重审"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["第十章：地位记录<br/>（仅限经核实的输入）"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|已认证| S3 --> C5 --> S4 --> C6
  C4 -.->|未认证：<br/>暂停上线并纠正| S2
  C6 -.->|重新认证或重审| S2
  C5 -.->|仅限经核实的输入| ST
```

依适用标准，处置结果可以是完全认证、临时认证或不予认证。上线前要求的认证条件必须完成并经独立核实。论坛程序、结果及上线规则见[第8-D分章](subcore_08.040_system_alignment_certification_forum_process_outcomes.md)。
