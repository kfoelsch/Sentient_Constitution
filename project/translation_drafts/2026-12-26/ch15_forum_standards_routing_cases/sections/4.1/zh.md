<!-- locale: zh -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 争议处理顺序

<a id="dispute-sequencing"></a>
已获授权的系统、机构或决策领域内的普通争议分两步处理。

- 首先使用已公布的[利益相关者系统参与](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight)质疑与正当程序路径。
- 在下列情形，本章依**第4节**将事项送至符合主要争点的场所。
  - 结果仍有争议；
  - 路径不存在；
  - 路径遭俘获；或
  - 无法合法提供必要救济。

三项规则防止该顺序成为拖延手段。

- **廉正**、**技术审理领域**、**环境**及**宪法**场所在其领域为主要争点时默认主办。这是正常顺序。
- 未完成的内部程序、“用尽”标签或内部审查未完的主张不得拖延这些主办方、排挤其实质裁决或耗尽**第XXX-C条**（*及时解决与防拖延底线*）的期限。
- 等待若会实质危及权利、证据、独立性或恢复损失的实际途径，直接访问仍须开放。

```mermaid
flowchart TB
  dispute[已获授权系统中的普通争议]
  challengePath[["已公布的利益相关者系统参与质疑路径<br/><br/>本章范围之外"]]
  stillOpen["仍有争议、缺失、被俘获或无法给予救济"]
  route[第十五章按主要利害分流]
  lead["牵头类别：感知主体、技术、机构、环境、廉正或宪法"]
  direct["延误危及权利、证据、独立性或恢复时可直接进入"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
