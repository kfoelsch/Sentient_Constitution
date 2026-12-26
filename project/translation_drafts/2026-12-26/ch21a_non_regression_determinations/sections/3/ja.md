<!-- locale: ja -->
<!-- source-file-sha256: bde5db681920aaca21d226d9d9b315135c86362917f340e4e5f65be33d66c127 -->
<!-- canonical-section-sha256: 176a1d2f97a6817b851e4f14cf068daa3151f3bcff4a6cc8aa91add6be9164a7 -->
<!-- source-title: 3. Trade-Offs Between Classes -->
<!-- source-anchor: #3-trade-offs-between-classes -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-trade-offs-between-classes"></a>
### 3. クラス間の利害調整
<details>
<summary><strong><span style="color: #2563eb;">参照</span></strong></summary>

- 上流： [第21章第3節 後退禁止の最低基準](core_21.000_non_regression.md#3-non-regression-floor).
- 併読： [少数者](definitions/community_and_fairness.md#defp-i7-minority).

</details>

<br>

*一方の集団を助け他方に負担を課す変更では、原則として少数者を優先し、どの集団も最低基準を下回らせてはならない。*

対象となる一方のクラスの保護を強め他方を弱める変更は、クラスごとに判断する。

- **最低基準を先に：**変更は[第21章第3節 後退禁止の最低基準](core_21.000_non_regression.md#3-non-regression-floor)の保護が各感覚主体に保障する最低基準より、いかなるクラスも下げてはならない。他クラスへの効果にかかわらず、そのクラスにとって実質的な弱体化となる。
- **原則として少数者を優先：**最低基準を上回っていても、別のクラスを強めるため少数クラスの保護を弱める変更は不合格である。少数クラスを強めるため非少数クラスの保護を弱める場合、本規則によっては不合格とならない。
- **少数者とは：**[少数者](definitions/community_and_fairness.md#defp-i7-minority)は市場または機関の力が弱いクラスと定義する。依存の影響を受ける集団、高リスク集団、保護特性で定義され当該事項で不利な集団を含むと推定し、それ以外は小さいクラスとする。名称でなく実際の効果で判断する。
- **原則の例外：**公開決定が少数クラスは保護の核心を維持し実質的に不利にならないと示す場合に限り、原則を外せる。提案者は[第22章第5節 正当化の負担と公開追跡可能性](core_22.000_amendment_ratification.md#5-burden-of-justification-and-public-traceability)が求める正当化で双方のクラスを明示し、**憲法フォーラム**が第4節（*決定者*）に従い判断する。

<a id="4-who-decides"></a>
