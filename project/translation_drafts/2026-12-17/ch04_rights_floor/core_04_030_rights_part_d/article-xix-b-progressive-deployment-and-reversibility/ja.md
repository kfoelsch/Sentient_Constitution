<!-- locale: ja -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 第XIX-B条：段階的展開と可逆性
<details>
<summary><strong><span style="color: #2563eb;">根拠関係</span></strong></summary>

- 上位原則：第2章
  - [§4 安全](core_02.000_values_principles.md#4-safety-harm-constraint)、
  - [§12.1 中核的トレードオフ原則](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)、および
  - [サブコア8-B §4 全システム認証評価](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)（S8-B §4）を通じた
  - [サブコア8-B §6 権利下限・領域評価](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)。
</details>

<details>
<summary><strong><span style="color: #2563eb;">定義（O · M · A · C）</span></strong></summary>

- [可逆性](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [リスク](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [比例性](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*平易に言えば、重要なシステムは変更を段階的に公開し、各段階を記録し、元に戻す方法を保たなければなりません。小規模なローカルシステムは、参加者への告知、悪い変更の迅速な取り消し、参加者が築いたものを予告なく失わせないことを条件に、一括で頻繁に変更できます。完全な取り消しができない場合、被害を封じ込めるか補償する計画が必要です。*

**クラスA、クラスB、クラスC**のシステムでは、影響範囲を広げる変更、または依存する人を増やす変更は、記録された段階を経て進めなければなりません。各段階には根拠と記録が必要で、**[CS-4.345 — システムのライフサイクル](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)**に従い、可能な限り変更を戻し封じ込める手段を含めます。

- **頻繁な変更（クラスL）：** クラスLシステムは、段階的な展開なしに、毎日でも頻繁に変更を公開できます。ただし、次の条件を満たさなければなりません。
  - 参加者に実質的な影響を与える変更（できること、保有するもの、従う規則や作業規則への変更）について、効力発生時までに知らせる（通常は公開変更履歴で足ります）。
  - 不適切な変更を速やかに取り消すか修正できる。
  - 参加者が得た、または築いた進捗、地位、価値ある品、評判などを、通知と異議申立ての手段なしに奪わない。
  - 影響が限定範囲を超える、または離脱困難な依存を生じさせる変更は、**CS-8.305**（*システム分類機構*）および**サブコア8-A**（*システム分類*）に基づくクラス再評価を引き起こす。審査が終わるまでは、上位クラスの規則に従います。
- **取り消す方法（全クラス）：** システムは、起こし得る被害に比例した被害取消し手段を備えなければなりません。これには次が含まれます。
  - ロールバックすること。
  - 封じ込めること。
  - 完全なロールバックができない場合に、失われたものを復元または補償すること。

  クラスLシステムでは、旧バージョンや復元可能なバックアップを保つだけで足りることがよくあります。
- **リリースにより修復が不可能になり得る場合（全クラス）：** リリースが[不可逆的な害](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm)を生じさせる、または権利下限その他の憲法上の要件の回復を永久に妨げる可能性がある場合、より厳格なリリース前予防措置なしに実施してはなりません。必要性、可逆的な選択肢が機能しない理由、リスクを封じ込める保護措置を示し、リリース前に影響を受ける利害関係者へ理由を書面で開示します。[第2章 §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)（*中核的トレードオフ原則*）および第3章の[可逆性](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility)に従います。
