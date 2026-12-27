<!-- locale: ja -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. 制限の設計と執行

*平易に言えば、[§3.2 予防 — 一般的な継続的制限](#32-prevention--general-standing-locks)で制限が必要となった後、本節はその設計と執行を定める。制限の特定、調整、可視性と審査、義務的な特別制限、範囲や手続を変える特別違反規則を扱う。第10章（地位評価）の測定を再開せず、貢献による相殺も認めない。*

制限は次の順序で設計する。

- **制限を特定する：**
  - 何に付随するかを示す（[§4.1 定義と付随事項](#41-definition-and-attachment)）。
  - リスクに必要な範囲を超えない（[§4.2 比例性と調整](#42-proportionality-and-calibration)）。
  - 条件を明示し審査経路を保つ（[§4.3 記録の可視性と上申](#43-record-visibility-and-escalation)）。
- **特別規則を適用する：**
  - 付随範囲を定める特別違反規則を適用する（[§4.4 特別違反規則](#44-special-violation-rules)）。
  - 同じ付随記録事項で義務的特別制限を適用する（[§4.5 特別制限](#45-special-locks)）。
- **暫定停止を区別する：**
  - 暫定停止は制限ではなく、これらと区別する（[§4.6 暫定停止と制限](#46-interim-holds-and-locks)）。

**貢献は制限と相殺されない：**

- **過去の援助：**
  - 過去の援助は検証済みの害を取り消さず、修復の省略や制限経路の開放を認めない。
  - 相殺禁止規則は[副編10-B §4.4 連結された地位記録と相殺禁止の橋渡し](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge)にあり、ここにも適用する。
  - 違反後の援助は[§3.1.2 救済](#312-remedy)に基づく原状回復的返還としてのみ数えられる。
- **貢献の取扱い：**
  - [§3 違反、是正、予防](#3-violation-correction-and-prevention)は貢献が制限を決めないと定める。
  - 貢献がなし得ることは[§3 貢献の帰結](core_11.000_contribution_consequences.md#3-contribution-consequences)と[§4 回復と再評価](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment)に定める。
