<!-- locale: ja -->
<!-- source-file-sha256: 0001dd51af3c357b0519d7ab8810c05abf9dd7ea2016bd9f60feb22237e1f736 -->
<!-- canonical-section-sha256: a686d21444e1130e07582b33ecc13d581031abe1cb4b0ac01f8ffcd8685f7af0 -->
<!-- source-title: 7. Stewardship Criticality Levels -->
<!-- source-anchor: #7-stewardship-criticality-levels -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-stewardship-criticality-levels"></a>
### 7. スチュワードシップの重要度水準

<details>
<summary><strong><span style="color: #2563eb;">参照経路</span></strong></summary>

- 上流: [§6 Classification as Steward](#6-classification-as-steward).
- 併読: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*重要システム管理*).

</details>

<br>

*平易に言えば、CSS-AからCSS-Cまでの三水準は、スチュワードへの依存度とその失敗の深刻さで決まる。水準はCS-20.305（*重要システム管理*）の義務の厳格さを定める。*

管理はリスク、システムへの影響、依存関係を反映しなければならない。水準は[CS-20.305 — Critical System Stewardship](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship)の義務の規模と強度を定める。

- **CSS-A（システムに不可欠）：** 次のいずれかを満たす。
  - 分類Aの運用、復旧または統治において代替不能またはほぼ代替不能な依存先である。
  - その失敗が必要な期間内に生存に関わる状態またはシステム崩壊を引き起こす。
- **CSS-B（高重要度）：** 次のいずれかを満たす。
  - 分類Bの運用、復旧または統治にとって重大で依存度の高い構成要素である。
  - その失敗は直ちに生存条件を失わせることなく、広範な、システム全体の、または領域横断的な混乱を起こす。
- **CSS-C（中重要度）：** [§6 Classification as Steward](#6-classification-as-steward)の条件付き分類Cに該当するシステムまたは依存先を運用し、重大な調整または依存への影響がある。
  - **復旧時間：** この水準では代替または復旧が**14日**以内に可能である。これは[Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale)の階層Bの上限である。

同じ組織が分類AまたはBにも影響する場合、[CS-20.305 §4 Scaling Obligations](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-4-scaling-obligations)に従い影響を受ける最高のシステム分類を適用する。高い水準を避けるために組織をCSS-Cに留めてはならない。
