<!-- locale: ja -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 弱体化は定義を無効にする

本節は定義の構築と解釈に関する規則である。実際にシステムが定義を満たさなかったか、どの回避パターンを数えるかは、[Subcore 3-B §3 定義の完全性と回避防止の制約](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints)と[§4 観察可能なシステム行動からの不遵守](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)が定める。

構築、解釈、適用の仕方が、一部を満たしながら次のことを許す場合、定義は満たされない。
- 他の部分を弱め、迂回し、または矛盾する。
- システム全体の稼働時に、定義の完全な意味、評価、現実上の要件を満たさない結果を生む。
- 一部、選ばれた事例、特定条件だけで合格を認める。その合格は定義が実際に求める条件では維持できない。
