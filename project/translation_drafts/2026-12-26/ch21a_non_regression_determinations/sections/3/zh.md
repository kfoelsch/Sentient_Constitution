<!-- locale: zh -->
<!-- source-file-sha256: bde5db681920aaca21d226d9d9b315135c86362917f340e4e5f65be33d66c127 -->
<!-- canonical-section-sha256: 176a1d2f97a6817b851e4f14cf068daa3151f3bcff4a6cc8aa91add6be9164a7 -->
<!-- source-title: 3. Trade-Offs Between Classes -->
<!-- source-anchor: #3-trade-offs-between-classes -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-trade-offs-between-classes"></a>
### 3. 类别间权衡
<details>
<summary><strong><span style="color: #2563eb;">脉络</span></strong></summary>

- 上游： [第二十一章第3节不倒退底线](core_21.000_non_regression.md#3-non-regression-floor).
- 参阅： [少数群体](definitions/community_and_fairness.md#defp-i7-minority).

</details>

<br>

*变更惠及一群体却损及另一群体时，默认优先少数群体，任何群体不得低于最低标准。*

加强一类保护却削弱另一类的变更须逐类判断：

- **最低标准优先：**变更绝不得使任何类别低于[第二十一章第3节不倒退底线](core_21.000_non_regression.md#3-non-regression-floor)的保护对每一有感知主体保证的最低标准。无论对其他类别有何影响，这对该类别都是实质削弱。
- **默认优先少数：**在最低标准之上，若为加强另一类而削弱少数类别的保护，变更即不合格。若为加强少数类别而削弱非少数类别的保护，则不因本规则而不合格。
- **谁是少数：**[少数群体](definitions/community_and_fairness.md#defp-i7-minority)将其定义为市场或机构权力较小的类别，推定包括受依赖影响、高风险以及由受保护特征界定且在此事中处于不利的群体，否则为人数较少的一类。依据实际效果而非标签判断。
- **推翻默认：**仅当公开裁定显示少数类别保留保护核心且未实质变得更不利时，方可排除默认规则。提案人须在[第二十二章第5节论证责任与公开可追溯性](core_22.000_amendment_ratification.md#5-burden-of-justification-and-public-traceability)要求的论证中列明双方类别，由**宪法论坛**依第4节（*谁来决定*）裁定。

<a id="4-who-decides"></a>
