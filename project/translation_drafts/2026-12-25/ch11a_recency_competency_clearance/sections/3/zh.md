<!-- locale: zh -->
<!-- source-file-sha256: a65cee7fa5f3886c663598e35f2f2561e5b6ab90cadc4ed5ee58dd8c35b1412f -->
<!-- canonical-section-sha256: 21430df235f14377e105dfac7d5fe3414b3a68a07d208e7a622a2bdf4b3e67fd -->
<!-- source-title: 3. Currentness Calculation -->
<!-- source-anchor: #3-currentness-calculation -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-currentness-calculation"></a>
### 3. 当前性计算

<details>
<summary><strong><span style="color: #2563eb;">追踪</span></strong></summary>

 - 上游：[第十一章 §3.1 时近性与当前性](core_11.000_contribution_consequences.md#31-recency-and-currentness)。
 - 合读：[副编10-E §3 所用地位记录的内容](subcore_10.050_integration_record_processing_order.md#3-contents-of-the-standing-records-used)。

</details>

<br>

*简言之，较早贡献的权重较低，每十年减半，五十年后不再计入许可。整合记录显示每项权重的计算过程。*

除非更具角色专属性的公布规则更严格且符合宪法，当前地位权重采用十年半衰期，按整日计算。

 `当前性权重 = 2^(-天数 / 3652.5)`

整年年龄的示例权重（准确天数可能略有差异）：

 | 年龄（年） | 当前性权重 | |
|---:|---:|
| 0 | 1.000 |
| 5 | 0.707 |
| 10 | 0.500 |
| 15 | 0.354 |
| 20 | 0.250 |
| 25 | 0.177 |
| 30 | 0.125 |
| 35 | 0.088 |
| 40 | 0.063 |
| 45 | 0.044 |
 | 50+ | 无（仅历史记录） |

系统对每项贡献单独加权。50年后，贡献仍留在历史记录中，但不提供当前许可权重。持续或维持的贡献可由当前地位记录证明，无须视为单一旧事件。时近性规则不适用于未解决违规，时间流逝本身不能纠正、补救、取代或解决违规。

贡献或其当前性输入受到质疑时，系统仍须生成并保存自动计算，将质疑送交授权审查，保持结果可查验。质疑不会抹除历史贡献记录。

自动计算的整合记录对每项用作当前性输入的贡献显示以下内容：

 - **来源与年限：**
  - 哪项贡献记录和版本；
  - 所用年限或持续状态依据；
  - 得出的当前性权重；
 - **生成方式：**
  - 权重由自动计算还是质疑审查后产生；
  - 贡献对许可而言是否仅属历史记录；以及
  - 是否有更严格的已公布角色专属规则替代本项贡献默认的十年半衰期，如有，说明规则及版本。
