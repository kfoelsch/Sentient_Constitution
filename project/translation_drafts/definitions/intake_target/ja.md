# Def.C-I24 · 受付目標

AI による未レビューの翻訳草案。英語原文: `definitions/timing_and_urgency.md#intake-target`、SHA-256 `f70436a11fc481afd0221fe1f372225c44cb6f3df732ddcb2d709a6d3c3c5cf7`。英語本文を優先する。

<details>
<summary>来歴</summary>
- 正規の所管: [第十六章 §5 適時解決、重要度階層、遅延防止規律](../core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline)。数値は[サブコア16-B §3](../subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds)に定める。
- クラスター構成要素: なし。
- [重要度階層](materiality_and_scrutiny.md#defc-i27-materiality-tier)および[階層期間](timing_and_urgency.md#defc-i41-tier-window)と併読する。
</details>

*平易に言えば、受付目標は重要度階層の最初の期限である。その期限までに案件を受理確認して受け付け、証拠保全を始め、迅速な審査を開始する。*

- **対象:** 事案の重要度階層における、審理機関へのアクセスと受付確認の段階目標。証拠保全はこの期間内に開始し、**迅速な審査**は対応する階層の受付目標までに始める。
- **規則:** 重要度階層の目標をアクセスと受付確認に適用し、この期間内に証拠保全を開始する。
- **抗弁にならない:** 受付目標は統合的な解決期限に取って代わらない。
- **対象外:** 後続段階の目標、階層全体の解決期限、および[サブコア16-B §3](../subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds)の数値。それらは各自の定義に属する。
- **依存:** [重要度階層](materiality_and_scrutiny.md#defc-i27-materiality-tier)。規則は[第十六章 §5](../core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline)にある。本項は第3章の意味のみを示す。
<a id="intake-target-a"></a>
- **測定:** [継続性測定ファミリー](apex_continuity_aim.md#measuring-continuity-preamble-measurement-family)により、(1) 受付確認と証拠保全が階層目標内に始まるか、(2) 迅速な審査が遅くとも同目標までに始まるかを評価する。
<a id="intake-target-c"></a>
- **主な失敗:** 自動化や選別が受付目標を延長すること、または遅延防止規律が求める審査なしに目標を超過すること。
