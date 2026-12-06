<!--
Draft provenance
- Locale/variety: ja (see translations/ja/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: subcore_03.030_burden_traceability_verification.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/ja/core_04_burden_traceability_verification.md (old Chapter Four burden/traceability/verification); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Subcore 3-C burden/traceability/verification. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

<a id="chapter-four-burden-of-proof-traceability-and-verification"></a>
# 第四章：証明の負担、追跡可能性、検証

<details>
<summary><strong><span style="color: #2563eb;">コーパス上の位置（非操作性）：ファイル構造と読み方</span></strong></summary>

> 本ファイルは[英語第四章](../../core_04.000_burden_traceability_verification.md)の**読者言語パイロット**である。**感知者憲法の拘束力ある部分ではない**。**第二の憲法ではない**。**配布版ではない**。`SC-Corpus-2026.08.09` に**固定**されている。本訳文と英語原文が食い違って見える場合、番号付きファイル [`core_04_burden_traceability_verification.md`](../../core_04.000_burden_traceability_verification.md) が勝つ。読み順と版のメタデータは [README.md](../../README.md) に保たれる。方法と用語表：[translations/ja/README.md](README.md)。
>
> **前（本言語）：** [core_03_definition_integrity.md](core_03_definition_integrity.md)
>
> **次（この言語）：** [core_05__definitions_home.md](core_05__definitions_home.md)
> **下流：** [第九章 — システム整合認証](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)；[第十一章 — スタンディング記録](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)。
> **読みの弧：** §1 負担の割当 → §2 追跡地図 → §3 観測可能性 → §4 安全限度 → §5 証拠標準 → §6 認証の層境界（非操作性）

</details>

<details>
<summary><strong><span style="color: #2563eb;">読者案内（非操作性）：第四章が住むところと、ここに残るもの</span></strong></summary>

> これが住むところ（案内）：
> - **四元の地図：** 負担の割当、証拠、追跡可能性、観測可能性、および検証は、[前文](core_00_preamble.md#前文--基礎要件)で確立された[憲法四元](core_00_preamble.md#constitutional-tetrad)の**監督**脚と**説明責任**脚を実施する；**参加**は、第 **3** 節および第 **4** 節のもとでの実務上の観測可能性と独立した異議申し立てを通じて、実質的に求められるところで。要件は[実質的利害](core_00_preamble.md#material-stake)に応じて尺度を合わせる。
> - **憲法上の所管：** 立証責任の配分、適合証拠、定義のトレーサビリティ、可観測性、セキュリティ制約付き検証。本章とあわせて読むスタンディング記録と検証済み入力の規律は**第十一章**が所管する。
> - **実施の所管者：** 指名された実施ファイルにおける配備、データ取扱い、および保証の仕組みは、これらの規則と一貫したままでなければならず、コーパスがすでに、より厳しい規則の論理を提供するところでは、より厳しくてよい。
> - **所管移転禁止規則：** 本章が扱うのは立証責任、トレース、可観測性、セキュリティ上の制限、証拠のみである。第五章の定義、**第十二章**の貢献またはスタンディング測定、第十四章の反憲法的違反基準を再述しない。検証済み不適合のスタンディングへの経路づけは、[第三章 §3 — 不適合所見プロフィール](core_03_definition_integrity.md#3-non-compliance-finding-profiles)および[第十一章 — スタンディング記録](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)が定める。**第6節**は、第二章から第四章と[第九章 — システム整合認証](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)の違いを述べる。

</details>

<br>

第四章は、**負担の割当、遵守証拠、定義の追跡可能性、観測可能性、および安全保障に制約された検証**の憲法上の所管者である。

*平たい言葉で言えば：規則に従っていると言うなら、それを証明しなければならない — そして憲法が定義するものから、感知者が実際に観察できるものへの、明確で点検可能な経路を示さなければならない。*

<!-- Staging translation of pinned Subcore 3-C §§1–2; source commit da1576d8d; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **現行ソース §§1–2 のステージング追加（未統合）** This block translates the pinned current-source sections. It remains separate from the unchanged legacy body below; it does not renumber that body or establish whole-file fidelity.

<a id="purpose-role-and-scope"></a>
#### §1 目的、役割、および範囲

*平易に言えば、規則に従っていると主張する者は、五段階の確認を通じてそれを立証し、憲法上の定義から感知者が実際に観察できる事柄までの、明確で検証可能な経路を示さなければならない。証明は現実のもので、実際に調査でき、他者も確認できなければならない。安全保障上の制約が開示方法や時期を狭めても同じである。*

**目的：** Subcore 3-C は、遵守の主張を信頼に頼るものではなく、他者が確認できるものにする。システムが遵守していると主張する者が立証責任を負う。証明は、適用される各定義の要求とシステムの実際の行為を結び付け、システム外の感知者が調査・検証できる形でなければならない。安全保障は開示の方法・時期・相手を制限し得るが、証明を示す義務をなくさない。

**役割と範囲：** [Subcores 3-A～3-C](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements) はすべての遵守主張に適用される規則を定める。3-A・[3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)の定義機構と定義自体は所与とする。[第三章](core_03.000_definitions_home.md#chapter-three-foundational-definitions)が概要を示し、Subcore 3-D～3-Oが全文を保持し、[羅針盤](core_03.000_definitions_home.md#6-compass-and-definition-map)に一覧がある。この規則はChapter Eightの認証と、Chapter FourteenのStanding Recordsにおける検証済み事実に適用される。現行の認証も3-A～3-Cを回避する方法ではない（§7）。

**範囲：** §3立証責任の配分、§4追跡可能性、§5観察可能性、§6安全保障上の制約下での検証、§7遵守証拠基準、§8システム整合認証との関係。認証手続は[Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)、定義の意味は第三章、Standing Recordsと効果は[Subcore 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)に委ねる。

<a id="why-the-burden-of-proof-exists"></a>
#### §2 立証責任が存在する理由

*遵守を主張する者が、それを示さなければならない。システムに害された感知者は、何が問題だったかを証明する証拠を持たないことが多い。*

影響を受けた感知者は通常、システムの仕組みを最も知らず、運用者が最もよく知っている。影響を受けた感知者が立証責任を負えば、多くの失敗は明らかにできない。この章は遵守を主張する者に責任を置き、証明を追跡可能で、調査でき、他者も検証できるものとする。安全保障が開示方法や時期を制限する場合も同じである。これにより、誰も試せない約束で主張を済ませることを防ぐ。

**Grounded in:** [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad) — [Accountability](subcore_03.040_apex_accountability_leg.md#accountability) (the claimant must show compliance) and [Oversight](subcore_03.055_apex_oversight_leg.md#oversight) (evidence must be verifiable); [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims) — [Flourishing](core_00.000_preamble.md#flourishing) and [Continuity](core_00.000_preamble.md#continuity); Chapter Two [§5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) and [§15.4 Document at Action](core_02.040_stewardship_capacity_principles.md#154-document-at-action); Chapter Four [Article XVII](core_04.020_rights_part_c.md#article-xvii-audit-transparency-and-independent-verification) and [Article XVII-A](core_04.020_rights_part_c.md#article-xvii-a-auditability-and-observable-evidence).

<!-- Staging translation of pinned Subcore 3-C §3; source commit da1576d8d; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **現行ソース§3のステージング訳（未統合）：** 固定したソースのこの節を訳したもの。下の旧本文とは別に置き、旧本文の番号を変更せず、ファイル全体の忠実性を示すものではない。

<a id="3-exclusive-enforcement-and-burden-allocation"></a>
#### §3 排他的執行と立証責任の配分

*平易に言えば：遵守を主張するなら、一つの五段階の確認を通じてそれを立証しなければならない。どれか一段階でも欠ければ、その主張は失敗する。*

本節は、立証責任を誰が負うか、また本サブコアをどのように執行するかを定める。

- **主張者の負担：** 遵守を立証する負担は、それを主張するシステムまたは行為者が負う。
- **排他的な執行経路：** 本サブコアの他の箇所で参照されるすべての評価基準は、本サブコアの**第1節から第6節**を通じてのみ執行される。
- **統合された手順：** **第1節から第6節**は一つの検証手順を構成し、いずれかの節で失敗すれば全体が失敗する。

順に読むこと。各段階は前の段階を踏まえて進むため、飛ばしてはならない。

| 段階 | 平易な説明 | 節 |
| --- | --- | --- |
| **1 — 誰が立証するか** | 遵守を主張する者が立証責任を負う | [§3 排他的執行と立証責任の配分](#3-exclusive-enforcement-and-burden-allocation) |
| **2 — 地図を示す** | 適用される定義から観察可能な行動までの構造化されたトレース | [§4 定義の追跡可能性要件](#4-definition-traceability-requirement) |
| **3 — 検証可能にする** | 理論上だけでなく、実際に地図を検証できるだけの情報をシステムが開示する | [§5 追跡可能性の観測可能性要件](#5-observability-of-traceability-requirement) |
| **4 — セキュリティ上の制限** | 実際のセキュリティ上の制限は認められるが、口実による遮断は認められない | [§6 セキュリティ制約下の観測可能性および検証の規則](#6-security-constrained-observability-and-verification-rule) |
| **5 — 何が証拠となるか** | 証拠は実在し、完全で、独立しており、継続していなければならない | [§7 遵守証拠の基準](#7-compliance-evidence-standard) |

**平易な言葉へのアクセス。** [第二章 §5.2 — 平易な言葉でのアクセシビリティ（参加および責任ある管理の義務）](../../core_02.000_values_principles.md#52-plain-language-accessibility-participation-and-stewardship-duty)は、感知者が次の目的で使う統治、裁定、運用上の資料に適用される。

- 権利を行使すること。
- 決定に異議を申し立てること。
- 遵守を検証すること。

次の三つの規則が適用される。

- 平易な言葉は、Subcore 3-Aから3-Cが求める内容を**変更も縮減もしない**。
- 平易な言葉の版がSubcore 3-Aから3-Cの定義または検証の規則と異なる内容を述べる場合は、平易な言葉の版ではなく、当該サブコアの規則が適用される。
- 専門用語、複雑さの積み重ね、または不透明さを使って[争訟可能性](../../subcore_03.070_band_accountability.md#contestability)または[第XVII条：監査、透明性、独立検証](../../core_04.020_rights_part_c.md#article-xvii-audit-transparency-and-independent-verification)へのアクセスを妨げることは、本サブコアおよび**第二章 §5.2 平易な言葉でのアクセシビリティ（参加および責任ある管理の義務）**に基づく不遵守である。

<!-- Staging translation of pinned Subcore 3-C §4; source commit da1576d8d; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **現行ソース§4のステージング訳（未統合）：** 固定したソースの§4を訳したブロック。下の旧本文とは分けて置き、旧本文の番号は変更せず、ファイル全体の忠実性を示すものではない。

<a id="4-definition-traceability-requirement"></a>
#### §4 定義の追跡可能性要件

<details>
<summary><strong><span style="color: #2563eb;">Trace（追跡関係）</span></strong></summary>

- **上流：**
  - [Subcore 3-C §3 — 排他的執行と立証責任の配分](#3-exclusive-enforcement-and-burden-allocation);
  - [Subcore 3-A §3 — 定義の構成要素と共同充足](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction)（S3-A §3）；
  - [Subcore 3-A §4 — 定義の完全性要件](subcore_03.010_definition_structure.md#4-definition-integrity-requirement)（S3-A §4）；
  - [Subcore 3-B §3 — 定義の完全性および回避防止の制約](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints)（S3-B）；
  - [Subcore 3-B §4 — 観察可能なシステム行動からの不遵守](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)（S3-B）— 定義と不遵守に関する実体規則。本節の**§4**が定めるのはトレース・マップ要件だけであり、これらの規則を再述しない。
- **下流：** [Subcore 3-C §5 — 追跡可能性の観測可能性要件](#5-observability-of-traceability-requirement)；[Subcore 3-C §6 — セキュリティ制約下の観測可能性および検証の規則](#6-security-constrained-observability-and-verification-rule)；[Subcore 3-C §7 — 遵守証拠基準](#7-compliance-evidence-standard)。

</details>

<br>

*平易に言えば：適用される各定義の構成要素—O、M、A、C—からシステムが実際に行うことまで、検証可能な地図を示す。そのうえで**§§5–6**が、誰かが検証できるか、証拠が十分かを判断する。*

本節は**構造化されたトレース・マップ**を要求する。システムの行動に実質的に適用されるすべての定義（実質的に必要な第三章の定義をすべて含む）について、その各構成要素を観察可能な行動および現実世界の影響に結び付けなければならない。

- **それが何か（O）** — 用語が何を指すか。
- **どう測定するか（M）** — 各層でどの測定方法が適用されるか。
- **どう評価するか（A）** — その用語をどのように評価しなければならないか。
- **何が成立しなければならないか（C）** — 実務上、何が真でなければならないか。

トレース・マップは、さらに次の要件を満たさなければならない。

- システムの更新、バージョン変更、および配備状況を通じて**維持**されること。時間の経過に伴うトレースの維持に失敗すれば不遵守となる。
- Subcore 3-Aおよび3-Bが求める運用条件と評価条件の下で**検証**されること。
- 観察でき、独立に確認できる形で示されること。セキュリティ上の制約がある場合に、システムが検証に十分開かれているか、証拠が十分かを判断する際には**§§5–6**の基準を適用する。
- 双方向であること。すなわち、
  - 定義の各構成要素（O/M/A/C）が、実質的に関係する場合には直接的、間接的、遅延した、集計された影響を含め、観察可能なシステムの行動と影響に対応付けられること。
  - 実質的に関係するシステムの行動がすべて、重要な行動や条件を省くことなく、完全かつ代表的にマップされること。

実質的に必要な第三章の定義を呼び出さない、または正しく適用しない場合、関連する評価、証拠、および遵守判断はすべて無効となる。部分的、選択的、または代表性を欠くトレースは不遵守である。

---

<!-- Staging translation of pinned Subcore 3-C §5; source commit da1576d8d; source anchor #5-observability-of-traceability-requirement; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **現行ソース§5のステージング訳（未統合）：** 固定したソースの§5を訳したブロック。下の旧本文とは分けて置き、旧本文の番号は変更せず、ファイル全体の忠実性を示すものではない。

<a id="5-observability-of-traceability-requirement"></a>
#### §5 トレース可能性の可観測性要件

<details>
<summary><strong><span style="color: #2563eb;">Trace（追跡関係）</span></strong></summary>

- **上流：** [Subcore 3-C §4 — 定義の追跡可能性要件](#4-definition-traceability-requirement)の原則。
- **下流：** [Subcore 3-C §6 — セキュリティ制約下の可観測性および検証の規則](#6-security-constrained-observability-and-verification-rule)；[Subcore 3-C §7 — 遵守証拠基準](#7-compliance-evidence-standard)。
- **併読：** [第三章のクラスター定義（Foreseeability）](subcore_03.085_band_oversight.md#foreseeability)（S3-M）—合理的に予見可能な条件の下で実際には達成できない理論上の検証可能性は、不遵守である。
- **併読：** [第三章のクラスター定義（Foreseeability）](subcore_03.085_band_oversight.md#foreseeability)（S3-M）—設計による不透明性は、最良条件での運用ではなく、合理的に予見可能な条件に照らして評価する。

</details>

<strong><span style="color: #2563eb;">定義：</span></strong> [Foreseeability](subcore_03.085_band_oversight.md#foreseeability) · [O](subcore_03.085_band_oversight.md#foreseeability) · [M](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*平易に言えば：§4はトレース・マップを求める。本節は、適切な権限を持つ者または影響を受ける者が理論上だけでなく実際にそのマップを確認できるよう、システムに十分な開示を求める。不透明な構造、外部依存、ブラックボックスの構成要素は免責理由にならない。*

§4はトレース・マップを求める。本節は、そのマップを実際に確認できるだけの情報をシステムに開示させる。

**システムは次をしなければならない：**
- **トレース・マップを確認できる十分なアクセスを提供する：**
  - §4を完全に満たすため、構成要素、データ、相互作用に対する十分な**可観測性、計測機能、およびアクセス**を、適切な権限を持つ者または影響を受ける者に、方法、資源、アクセス条件を比例させて提供する。
  - 不遵守を検知し、異議を申し立て、対応する能力が保たれる時間内にアクセスを提供する。
  - 情報を完全で検証に使える形に整え、断片化、集約、またはノイズによって不明瞭にしない。
- **アクセスの欠落を言い訳ではなく失敗として扱う：**
  - 本章の評価条件の下で、実質的に関連するO/M/A/Cの部分を観察、測定、または検証できない場合は**不遵守**として扱う。
  - システム設計、アーキテクチャの不透明性、外部依存、または第三者の構成要素による制約は、**設計上の失敗**として扱い、変更、制限、または除外によって対処する。これらを本要件の免除理由にしてはならない。
  - 完全なトレースができない場合、影響を受ける定義部分と、それに依存するすべての遵守主張を**不遵守**として扱う。

**システムは次をしてはならない：**
- **確認を妨げる障害を組み込み、または容認する：**
  - 合理的に**予見可能な**条件の下で本要件の充足を妨げる構成要素または依存先に依拠する。
- **独立した確認を実際に困難にする：**
  - 独立検証を実質的に損なう費用、複雑さ、遅延、アクセス制限、または情報条件を課す。
  - 合理的に予見可能な条件の下で**実際の**検証が達成できないのに、**理論上の**検証可能性に依拠する。技術的には可能でも実際には達成できない場合、遵守主張は**不遵守**である。
  - 真に必要な範囲を超えて、遵守を主張するシステムまたは行為者への依存を求める。

---

<!-- Staging translation of pinned Subcore 3-C §6; source commit da1576d8d; source anchor #6-security-constrained-observability-and-verification-rule; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **現行ソース§6のステージング訳（未統合）：** 固定したソースの§6を訳したブロック。下の旧本文とは分けて置き、旧本文の番号は変更せず、ファイル全体の忠実性を示すものではない。

<a id="6-security-constrained-observability-and-verification-rule"></a>
#### §6 セキュリティ制約下の可観測性および検証の規則

<details>
<summary><strong><span style="color: #2563eb;">Trace（追跡関係）</span></strong></summary>

- **上流：** [Subcore 3-C §5 — 追跡可能性要件の可観測性](#5-observability-of-traceability-requirement)の原則；[第二章 §12.2 — 認識論的開示制約](core_02.020_interaction_interpretation.md#122-epistemic-disclosure-constraints)（2.020）。
- **下流：** [Subcore 3-C §7 — 遵守証拠基準](#7-compliance-evidence-standard)；**[Subcore 4-A — データ型](subcore_04.050_data_types.md#subcore-4-a-data-types)および[CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling)（情報の種類と取扱い）**、ならびに[CS-4.340](corpus_systems/cs_04.340_system_requirements.md#cs-4340-system-requirements)（システム要件）—利用者向け能力面、資格情報、情報種別の取扱い。
- **併読：** [第三章のクラスター定義（Foreseeability）](subcore_03.085_band_oversight.md#foreseeability)（S3-M）—合理的に予見できる条件下で検証を妨げる設計上の選択は、表明されたセキュリティ上の理由にかかわらず不遵守である；[Truth (Constitutional Constraint)](subcore_03.085_band_oversight.md#truth-constitutional-constraint)（S3-M）および[Safety (Constitutional Constraint)](subcore_03.075_band_continuity.md#safety-constitutional-constraint)（S3-K）—暗号技術および情報種別の取扱いは**§§3、4、または6**に代わるものではない；環境分離の制約が重要となる場合は**Articles VII-A、VII-B、XVII-A、XVIII-A**も参照する。

</details>

<strong><span style="color: #2563eb;">定義：</span></strong> [Foreseeability](subcore_03.085_band_oversight.md#foreseeability) · [O](subcore_03.085_band_oversight.md#foreseeability) · [M](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*平易に言えば：セキュリティは、開示や監査をどのように、いつ、誰に行うかを制限し得る。しかし、追跡し、検証し、独立した確認を可能にする義務をなくすことはできない。*

§5は可観測性を求める。**セキュリティ、悪用防止、および敵対的リスク**は、開示、監査、または検証に対する相応の制限を正当化し得る。その制限によって**§§4および5**の義務がなくなることはない。

**システムは次をしなければならない：**
- 悪用、回避、またはシステム上の危害を含む予見可能なリスクに対処できる範囲で、**最も制限の小さい**制限を適用する。方法はシステムの影響、依存性、およびリスクに応じたものとする。
- **独立した監査、検証、および異議申立ての権利を実現可能な最大限で維持する。**
- 各制限を**実質的に必要**で、**相応**、**狭く限定**され、**監査可能**かつ**口実でない**ものとする。その理由と範囲は**独立して検証可能**でなければならず、可能な場合は**期間を限定**する。
- **独立した検証**を、遵守を主張するシステムまたは行為者から独立させる。

**システムは次をしてはならない：**
- セキュリティ、機密性、または悪用リスクを持ち出して、実質的に関連する遵守証拠の作成、維持、または独立検証を避けること。
- 合理的に予見できる条件下で、可観測性、追跡可能性、検証可能性、または監査可能性を予見可能な形で妨げるよう設計または構成すること。

制限によって意味のある独立検証が妨げられる場合、次のすべてを満たさない限り、関連する遵守主張は**不遵守**である：
- より安全な検証経路を合理的に実現できない。
- その判断が独立して正当化され、監査可能である。
- 残る方法が、遵守判断に十分な認識論的完全性を保つ。

**暗号技術および情報種別の取扱い：**
- 憲法ならびに**[Subcore 4-A — データ型](subcore_04.050_data_types.md#subcore-4-a-data-types)および[CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling)（情報の種類と取扱い）**に適合しなければならない。
- 実質的に関連する場合、本章に基づく完全な遵守検証を引き続き可能にしなければならない。
- [Truth (Constitutional Constraint)](subcore_03.085_band_oversight.md#truth-constitutional-constraint)、[Safety (Constitutional Constraint)](subcore_03.075_band_continuity.md#safety-constitutional-constraint)、または**§§4、5、もしくは6**の義務に代わるものとしてはならない。

---


<!-- Staging translation of pinned Subcore 3-C §7; source commit da1576d8d; source SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; source anchor #7-compliance-evidence-standard; AI-assisted; unintegrated; unreviewed; not ready for synchronization. -->

> **現行ソース§7のステージング訳（未統合）：** このブロックは固定したソースの§7を訳したもの。下の旧本文とは分けて置き、旧本文の番号は変更せず、ファイル全体の照合が済んだことを示すものではない。

<a id="7-compliance-evidence-standard"></a>
<a id="staging-7-compliance-evidence-standard-ja"></a>
#### §7 遵守証拠基準

<details>
<summary><strong><span style="color: #2563eb;">Trace（追跡関係）</span></strong></summary>

- **上流：** [Subcore 3-C §3 — 排他的執行と立証責任の配分](#3-exclusive-enforcement-and-burden-allocation)；[Subcore 3-A §3 — 定義の構成要素と共同充足](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction)；[Subcore 3-A §4 — 定義の完全性要件](subcore_03.010_definition_structure.md#4-definition-integrity-requirement)；[Subcore 3-A §5 — 定義スタック全体の一貫性](subcore_03.010_definition_structure.md#5-consistency-across-the-definition-stack)；および[Subcore 3-B §§3–4](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) — 実体的な定義と不遵守の規則。§7は証拠層の要件のみを定め、それらの規則を再述しない。
- **下流：** [Subcore 10-B — スタンディング記録](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)。
- **併読：** [Subcore 3-C §4 — 定義の追跡可能性要件](#4-definition-traceability-requirement)；[第二章 §12 — 憲法上の衝突解決手続](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)；[二つの憲法上の目的](core_00.000_preamble.md#two-constitutional-aims)；[Safety (Constitutional Constraint)](subcore_03.075_band_continuity.md#safety-constitutional-constraint)；[Truth (Constitutional Constraint)](subcore_03.085_band_oversight.md#truth-constitutional-constraint)；および[認識論的完全性](subcore_03.085_band_oversight.md#epistemic-integrity)。

</details>

*平易に言えば：証拠は実在しなければならない。追跡地図につながり、実際の条件下で点検され、可能な限り独立しており、完全で、時間を通じて維持されていること。都合のよい断片だけを選ぶこと、代理指標だけの証明、自分に有利な自己申告は証拠として認められない。*

§§4–6は追跡、可観測性、およびセキュリティ上の制限を定める。本節は、§3の立証責任を満たすために証拠が示すべき事項を定める。この基準は[実質的利害](core_00.000_preamble.md#material-stake)、すなわちシステムの影響、依存性、およびリスクに応じて尺度を合わせる。

**証拠は次を満たさなければならない：**
- **システムが実際に動作する形で遵守を示す：**
  - 必要な評価範囲と条件のもとで**Subcores 3-Aおよび3-B**への遵守を実証し、§4に適合する追跡記録と§5の可観測性を含める。
  - 実際のシステムの挙動、運用、および影響を代表する条件下で生成・評価される。
- **依拠に足る強さを備える：**
  - **観察可能**かつ**検証可能**である。
  - 要求された範囲に対して**完全**である。
  - 時間を通じて**維持**される。
  - システムの影響、依存性、およびリスクに見合う厳格さを備え、独立監査と敵対的テストに耐えるのに**十分**である。
  - 合理的に実現可能な場合は**独立検証**を用いる。用いない場合、その理由は比例性の制約に照らして正当化されなければならない。
- **関連規則に従う：**
  - 証拠の生成、開示、および検証について§6の制限に従い、該当する場合は暗号技術と情報種別の取扱いも含める。
  - 同一の評価において憲法上の価値または制約が衝突する場合、[第二章 §12 — 憲法上の衝突解決手続](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)と整合する。
  - 遵守、分類、または統治に実質的に関係する**経験的**、**予測的**、または**因果的**な主張については、比例性に応じて**科学的完全性**を反映する。具体的には：
    - 検証または再検討できる方法を用いる。
    - 前提と限界を記録する。
    - 意思決定に関係する帰無結果または再現失敗を隠さない。
    - 新たな証拠に基づいて結論を改訂できる。

次のいずれかに当たる場合、遵守の主張は§3の立証責任を満たさない：
- システムが必要な定義またはその一部を、[Subcore 3-A §4.1 — 中核的完全性条件](subcore_03.010_definition_structure.md#41-core-integrity-conditions)のもとで満たさない場合、または[Subcore 3-B §4 — 観察可能なシステム挙動による不遵守](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)により不遵守となる場合。この不履行に依存する本章上のすべての遵守主張も失敗する。
- 存在する証拠、または本章が要求する証拠が提出されない場合。
- 代替的な測定手段またはシステム自身の申告だけに依拠する場合、要求事項の一部しか扱わない場合、もしくは都合のよい範囲だけを選ぶ場合で、それをシステムの証明として提出すれば[Subcore 3-B §4](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)上の不遵守となる場合。
- 証拠が上記の**証拠は満たさなければならない**要件を満たすのに不十分な場合。

実質的に関係する定義構成要素について、確定的に遵守を立証できない不確実性がある場合は、[Subcore 3-B §4.5 — 不確実性の完全性と非搾取の制約](subcore_03.020_definition_integrity.md#45-uncertainty-integrity-and-non-exploitation-constraint)を適用する。立証責任が満たされない場合、状態は**不遵守**を既定とする。


<!-- Staging translation of pinned Subcore 3-C §8; source commit da1576d8d; source anchor #8-relationship-to-system-alignment-certification; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unintegrated; unreviewed; not ready for synchronization. -->

> **固定したソース§8のステージング訳（未統合）：** このブロックは現行ソースの§8を訳したもの。下の旧本文とは分けて置き、旧本文の番号は変更せず、ファイル全体の照合が済んだことを示すものではない。

<a id="staging-8-relationship-to-system-alignment-certification-ja"></a>
#### §8 システム整合認証との関係

<details>
<summary><strong><span style="color: #2563eb;">Trace（追跡関係）</span></strong></summary>

- **上流：** [Subcore 3-A — 定義の構造と構成要件](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements)；[Subcore 3-B — 定義の完全性、回避、および不遵守](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)；[Subcore 3-C §§1–3 — 排他的執行と立証責任の配分](#3-exclusive-enforcement-and-burden-allocation)。
- **下流：** [Subcore 8-B — システム整合認証](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)；[Subcore 10-B — スタンディング記録](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)。
- **併読：** [Subcore 8-D §4 — 認証結果](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) — Subcore 3-Aから3-Cに基づく不遵守の検証結果は、以前に認証されていたかどうかにかかわらず、認証を再開させ、または失効させ得る。

</details>

*平易に言えば：Subcore 3-Aから3-Cは、あらゆる遵守の主張が満たすべき規則を定める — 定義の意味、行動がそれに違反する場合、および証拠の示し方である。第八章は、システムに正式な整合認証が必要なときにそれらの規則を用いる、フォーラムの監督を受ける別個の認証手続である。現在有効な認証も、第二章から第四章を回避する許可証ではない。*

本節は**非運用的**であり、**所管の境界**だけを示す。

**Subcore 3-A、3-B、および3-C**は、継続して適用される定義・検証の基盤を担う：
- **[Subcore 3-A](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements)** — 定義の構築方法と内部整合性の維持方法（O/M/A/C）
- **[Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)** — 不遵守と回避を含め、定義を実際の行動にどう適用するか
- **[Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)**（第**1**節から第**6**節）— 立証責任、追跡地図、可観測性、セキュリティ上の制限、および証拠基準

これらは、認証の有無を問わず、遵守を評価するたびに適用される。

**[Subcore 8-B — システム整合認証](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)**は、必要な場合にフォーラムが監督する**認証手続**を担う。これには、システム全体の評価領域、システムおよび機関の認証記録に関する義務、認証結果、認証間隔、異議申立ての経路、および第十四章への検証済み入力の橋渡しが含まれる。同SubcoreはSubcore 3-Aから3-Cを**適用**し、**再述しない**。

読者は次のように扱ってはならない：
- **システム認証記録または機関認証記録**を、Subcore 3-Aから3-Cに基づく継続的遵守の代わりとすること
- **第八章**の認証、条件付き認証、または再認証によって、本章の立証、追跡、または証拠の基準を下げること
- システムが以前認証されたことを理由に**Subcore 3-Aから3-C**を任意とみなすこと — これらの章に基づく不遵守の検証結果は、第八章の認証を再開させ、または失効させ得る

---

---


<a id="1-exclusive-enforcement-and-burden-allocation"></a>
### 1. 排他的執行と負担の割当

*平たい言葉で言えば：遵守を主張するなら、それを証明する — 一つの五段階の点検を通じて。どの段階を欠いても、その主張は失敗する。*

- **主張者の負担：** 遵守を示す負担は、それを主張するシステムまたは行為者に座る。
- **排他的執行経路：** 本章の他の箇所で参照されるすべての評価標準は、本章の第 **1** 節から第 **5** 節を通じて排他的に執行される。
- **統合パイプライン：** 第 **1** 節から第 **5** 節は一つの検証パイプラインを実施する；いずれかの節の失敗は全体を失敗させる。

順に読め。各段階は直前のうえに組み立てられる；どれも飛ばすな。

| 段階 | 平たい仕事 | 節 |
| --- | --- | --- |
| **1 — 誰が立証するか** | 適合を主張する者が立証責任を負う | [§1 排他的執行と立証責任の配分](#1-exclusive-enforcement-and-burden-allocation) |
| **2 — 地図を示す** | 定義から観察可能な行動までの構造化されたトレース | [§2 定義トレーサビリティ要件](#2-definition-traceability-requirement) |
| **3 — 確認可能にする** | 理論上だけでなく実際に地図を検証できるだけの情報をシステムが開示する | [§3 トレーサビリティの可観測性要件](#3-observability-of-traceability-requirement) |
| **4 — セキュリティ上の制限** | 実際のセキュリティ制限は認められるが、口実による遮断は認められない | [§4 セキュリティ制約付き可観測性・検証規則](#4-security-constrained-observability-and-verification-rule) |
| **5 — 何が認められるか** | 証拠は実在し、完全で、独立しており、継続的でなければならない | [§5 適合証拠基準](#5-compliance-evidence-standard) |

**平たい言葉のアクセス。** [第一章 §3.4 — 平たい言葉のアクセス可能性（参加と責務ある管理の義務）](core_01_a_values_principles.md)は、感知者が権利を行使し、決定に異議を申し立て、または遵守を検証するために用いる統治、裁定、運用の材料に適用される。平たい言葉は、第二から第四章が求めるものを**変えず**、減らさない。平たい言葉の版が、ここでの定義または検証の規則と食い違うなら、それらの規則が統治する。専門用語、積み重ねた複雑さ、または不透明さを用いて[争訟可能性](../../core_05.035_band_accountability.md#contestability)または[Article XVI：監査、透明性、独立検証](../../core_06.010_rights_part_c.md#article-xvi-audit-transparency-and-independent-verification)へのアクセスを遮断することは、本章および**第一章 §3.4**のもとで不遵守である。

<a id="2-definition-traceability-requirement"></a>
### 2. 定義の追跡可能性要件
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：[第四章、第 1 節 — 排他的執行と負担の割当](#1-排他的執行と負担の割当)；[第二章、§1 — 目的と役割](core_02_definition_structure.md#1-目的と役割)；[第二章、§2 定義の誠実性要件](core_02_definition_structure.md#2-定義の誠実性要件)；[第三章、第 1 節 — 定義の誠実性と回避防止の制約](core_03_definition_integrity.md#1-定義の誠実性と回避防止の制約)；[第三章、第 2 節 — 観察可能なシステム振る舞いからの不遵守](core_03_definition_integrity.md#2-観察可能なシステム振る舞いからの不遵守) — 実体的な定義と不遵守の規則；**§3** は追跡地図の要件のみを述べ、それらの規則を再述しない。
- 下流：[第四章、第 3 節 — 追跡可能性の観測可能性要件](#3-追跡可能性の観測可能性要件)；[第四章、第 4 節 — 安全保障に制約された観測可能性と検証の規則](#4-安全保障に制約された観測可能性と検証の規則)；[第四章、第 5 節 — 遵守証拠の標準](#5-遵守証拠の標準)。

</details>

<br>

*平たい言葉で言えば：各定義の部分 — O、M、A、および C — からシステムが実際にすることへの、点検可能な地図を示せ。そのうえで **第 3** 節から **第 5** 節が、誰かがそれを検証できるか、および証明が成り立つかを判断する。*

本節は**構造化された追跡地図**を求める。システム振る舞いに実質的に適用されるすべての定義 — 実質的に求められるすべての**第五章**定義を含む — について、地図は各部分を**観察可能な**振る舞いと実世界の効果へ結ばなければならない：

- **それが何か（O）** — その用語が何についてのものか
- **どう測定されるか（M）** — 各段階でどの測定が適用されるか
- **どう判断されるか（A）** — その用語がどう評価されなければならないか
- **何が成り立たなければならないか（C）** — 実務で何が真でなければならないか

追跡地図はまた、次でなければならない：
- システム更新、版の変更、配備文脈をまたいで**維持**される；時間を通じた追跡の維持の失敗は不遵守である
- 第二章および第三章が求める運用および評価の条件のもとで**検証**される
- 観察でき、独立して点検できる用語で述べられる — 標準である**第 3** 節から**第 5** 節は、システムが安全限度のもとで検証できるほど開いているか、および証拠が十分かを決めるときに適用される
- 双方向であり、次のように：
  - 各定義構成要素（O/M/A/C）が観察可能なシステム振る舞いと効果へ写像する。実質的に関連するところでは、直接、間接、遅延、および集計された効果を含む
  - すべての実質的に関連するシステム振る舞いは、完全かつ代表的に写像されなければならず、実質的に関連する振る舞いまたは条件の省略なしに

実質的に求められるいかなる**第五章**定義の呼び出しまたは正しい適用の失敗も、関連する評価、証拠、および遵守判定を全面的に無効にする。部分的、選択的、または非代表的な追跡は不遵守である。

<a id="3-observability-of-traceability-requirement"></a>
### 3. 追跡可能性の観測可能性要件
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：[第四章、第 2 節 — 定義の追跡可能性要件](#2-定義の追跡可能性要件)。
- 下流：[第四章、第 4 節 — 安全保障に制約された観測可能性と検証の規則](#4-安全保障に制約された観測可能性と検証の規則)；[第四章、第 5 節 — 遵守証拠の標準](#5-遵守証拠の標準)。
- あわせて読む：[第五章のクラスター定義（予見可能性の勤勉）](../../core_05.050_band_oversight.md#foreseeability) — 合理的に予見可能な条件のもとで実務上達成可能でない理論上の検証可能性は不遵守である。
- あわせて読む：[第五章のクラスター定義（予見可能性の勤勉）](../../core_05.050_band_oversight.md#foreseeability) — 設計に駆動された不透明さは、最良の場合の運用ではなく、合理的に予見可能な条件に対して評価されなければならない。

</details>

<strong><span style="color: #2563eb;">定義：</span></strong> [予見可能性](../../core_05.050_band_oversight.md#foreseeability) · [O](../../core_05.050_band_oversight.md#foreseeability) · [M](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [A](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [C](../../core_05.050_band_oversight.md#foreseeability-diligence-c)

*平たい言葉で言えば：第 2 節は追跡地図を求める — 本節は、授権された、または影響を受ける当事者が、理論だけではなく実務で地図を点検できるほど、システムが自らを晒すことを求める。不透明なアーキテクチャ、外部依存、ブラックボックス構成要素に通行証は出ない。*

第 2 節は追跡地図を求める；本節は、その地図が実務で点検されるほど、システムが自らを晒すことを求める。

**システムは次をしなければならない：**
- **第 2 節**を完全に満たすのに十分な**観測可能性、計装、およびアクセス**を、構成要素、データ、相互作用へ提供すること — 適切に授権された、または影響を受ける当事者のために、比例した方法、資源、およびアクセス条件とともに
- 不遵守を検出し、異議を申し立て、応答する能力を保全する時間枠の内側でアクセスを提供すること
- 情報が検証のために完全かつ使用可能なように構造化すること — 断片化、集計、または雑音を通じて覆い隠されないように
- 本章の評価条件のもとで、実質的に関連するいかなる O/M/A/C 部分の観察、測定、または検証の失敗も**不遵守**として扱うこと
- システム設計、アーキテクチャの不透明さ、外部依存、または第三者構成要素からの限度を、修正、制約、または除外を通じて対処される**設計の失敗**として扱うこと
- 完全な追跡が達成できないところでは、影響を受ける定義部分および依存するいかなる遵守主張も**不遵守**として扱うこと

**システムは次をしてはならない：**
- **合理的に予見可能な**条件のもとで本要件の充足を妨げる構成要素または依存に依拠すること
- 設計の限度、アーキテクチャの不透明さ、外部依存、または第三者構成要素を、本要件からの免除として扱うこと
- 独立検証を実質的に損なう費用、複雑さ、遅れ、アクセス制限、または情報上の条件を課すこと
- 合理的に予見可能な条件のもとで**実務上の**検証が達成可能でないところで、**理論上の**検証可能性に依拠すること
- 厳に必要なものを超えて、遵守を主張するシステムまたは行為者への依存を求めること

検証が技術的には可能だが実務上達成可能でないところでは、遵守主張を**不遵守**として扱え。

<a id="4-security-constrained-observability-and-verification-rule"></a>
### 4. 安全保障に制約された観測可能性と検証の規則
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：[第四章、第 3 節 — 追跡可能性の観測可能性要件](#3-追跡可能性の観測可能性要件)；[第一章、第 8.2 節 — 認識的開示の制約](core_01_b_interaction_interpretation.md#132-epistemic-disclosure-constraints)。
- 下流：[第四章、第 5 節 — 遵守証拠の標準](#5-遵守証拠の標準)；[corpus_systems.md](../../corpus_systems.md)、**CS-2 — 情報の種類と取扱い**、および **CS-5** — 運用暗号、資格情報、および情報の種類の取扱い。
- あわせて読む：[第五章のクラスター定義（予見可能性の勤勉）](../../core_05.050_band_oversight.md#foreseeability) — 合理的に予見可能な条件のもとで検証を予測可能に妨げる設計の選択は、述べられた安全保障の根拠にかかわらず不遵守である；[第五章 真理（憲法上の制約）](../../core_05.050_band_oversight.md#truth-constitutional-constraint)および[第五章 安全（制約）](../../core_05.040_band_continuity.md#safety-constitutional-constraint) — 暗号および情報の種類の取扱いは、**第 2** 節、**第 3** 節、または**第 5** 節を置き換えてはならない；環境分離の制約が実質的なところでは **Articles VII-A**、**VII-B**、**XVI-A**、および **XVII-A**。

</details>

<strong><span style="color: #2563eb;">定義：</span></strong> [予見可能性](../../core_05.050_band_oversight.md#foreseeability) · [O](../../core_05.050_band_oversight.md#foreseeability) · [M](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [A](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [C](../../core_05.050_band_oversight.md#foreseeability-diligence-c)

*平たい言葉で言えば：安全保障は、開示または監査がどう、いつ、誰に対して起きるかを狭めうる — 追跡し、検証し、独立した点検を許す義務を消すことはできない。*

第 3 節は観測可能性を求める。**安全保障、誤用防止、および敵対的リスク**は、開示、監査、または検証への比例した限度を正当化しうる。それらの限度は、**第 2** 節および**第 3** 節の義務を**除かない**。

**システムは次をしなければならない：**
- 予見可能なリスク — 搾取、迂回、またはシステム的危害を含む — になお対処する**制限最小**の限度を適用すること。システム影響、依存、リスクに比例した方法を用いて
- 達成可能な**最大の**独立監査、検証、および異議申し立ての権利を保全すること
- いかなる限度も**実質的に必要**、**比例**、**狭く範囲づけられ**、**監査可能**、かつ**口実でない**ことを確保すること；その正当化と範囲は**独立して検証可能**でなければならず；実行可能なところでは**期限付き**でなければならない
- **独立妥当性確認**を、遵守を主張するシステムまたは行為者から独立したままに保つこと

**システムは次をしてはならない：**
- 安全保障、機密、または誤用リスクを呼び出して、実質的に関連する遵守証拠の作成、維持、または独立妥当性確認を避けること
- 合理的に予見可能な条件のもとで観測可能性、追跡可能性、検証可能性、または監査可能性を予測可能に遮断するよう設計され、または構造化されること

限度が意味ある独立妥当性確認を遮断するところでは、関連する遵守主張は**不遵守**である。ただし次のすべてが真である場合を除く：
- より安全な妥当性確認経路が合理的に達成可能でない
- その判定が独立して正当化され、監査可能である
- 残る方法が、遵守判定のための十分な認識的誠実性を保全する

暗号および情報の種類の取扱いは、この憲法および **[corpus_systems.md](../../corpus_systems.md)、CS-2 — 情報の種類と取扱い** と整合しなければならない；実質的に関連するところでは、なお本章のもとでの完全な遵守検証を許さなければならない。暗号および情報の種類の取扱いは、[真理（憲法上の制約）](../../core_05.050_band_oversight.md#truth-constitutional-constraint)または[安全（制約）](../../core_05.040_band_continuity.md#safety-constitutional-constraint)、あるいは**第 2** 節、**第 3** 節、または**第 5** 節の義務を置き換えてはならない。

<a id="5-compliance-evidence-standard"></a>
### 5. 遵守証拠の標準
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：[第四章、第 1 節から第 4 節](#1-排他的執行と負担の割当)；[第二章、§1 — 目的と役割](core_02_definition_structure.md#1-目的と役割)；[第二章、§2 定義の誠実性要件](core_02_definition_structure.md#2-定義の誠実性要件)；[第二章、§3 定義スタックを通じた一貫性](core_02_definition_structure.md#3-定義スタックを通じた一貫性)；[第三章、第 1 節 — 定義の誠実性と回避防止の制約](core_03_definition_integrity.md#1-定義の誠実性と回避防止の制約)；[第三章、第 2 節 — 観察可能なシステム振る舞いからの不遵守](core_03_definition_integrity.md#2-観察可能なシステム振る舞いからの不遵守)；[第三章、§2.6 不確実性の誠実性と非搾取の制約](core_03_definition_integrity.md#26-不確実性の誠実性と非搾取の制約) — 実体的な定義と不遵守の規則；**§4** は証拠層の要件のみを述べ、それらの規則を再述しない。
- 下流：[第十一章 — スタンディング記録](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)（11.000）。
- あわせて読む：[第四章、第 2 節 — 定義の追跡可能性要件](#2-定義の追跡可能性要件) — 実質的に求められるいかなる**第五章**定義の呼び出しまたは正しい適用の失敗も、関連する評価、証拠、および遵守判定を全面的に無効にする；[第一章、§6 — 過程衝突の解決](core_01_b_interaction_interpretation.md)；尺度合わせが感知者の福祉と長期地平の安定のあいだの取引に影響するところでは[二つの憲法上の目的](core_00_preamble.md#two-constitutional-aims)；[第五章 安全（制約）](../../core_05.040_band_continuity.md#safety-constitutional-constraint)、[第五章 真理（憲法上の制約）](../../core_05.050_band_oversight.md#truth-constitutional-constraint)、および[第五章 認識的誠実性](../../core_05.050_band_oversight.md#epistemic-integrity) — 経験的、予測的、または因果的主張についての科学に基づく証拠の整合。

</details>

<br>

*平たい言葉で言えば：証明は本物でなければならない — 追跡地図に結びつき、実際の条件のもとで点検され、可能なところでは独立し、完全で、時間を通じて持続する。つまみ食いのスナップショット、代替指標のみの証明、自己奉仕の証明は数えない。*

第 **2** 節から第 **4** 節は追跡、観測可能性、および安全限度を定める；本節は、**第 1 節**のもとでの負担を満たすために証拠が何を示さなければならないかを述べる。標準は[実質的利害](core_00_preamble.md#material-stake) — システム影響、依存、リスク — に応じて尺度を合わせる。

**証拠は次をしなければならない：**
- 求められる評価の範囲と条件のもとで**第二章および第三章**との遵守を示すこと。**第 2 節**のもとでの遵守する追跡成果物および**第 3 節**のもとでの観測可能性を含む
- 実際のシステム振る舞い、運用、影響を代表する条件のもとで生成され評価されること
- **観察可能**、**検証可能**、求められる範囲に対して**完全**、時間を通じて**持続**、かつシステム影響、依存、リスクに比例した厳格さにおいて**十分**であり、独立監査と敵対的試験に耐えること
- 合理的に達成可能なところでは**独立妥当性確認**を用いること；欠如は比例性の制約のもとで正当化されなければならない
- 証拠の生成、開示、検証についての**第 4 節**の制約を遵守すること。適用されるところでは暗号および情報の種類の取扱いを含む
- 同じ評価において憲法上の価値または制約が衝突するところでは、[第一章、§6 — 過程衝突の解決](core_01_b_interaction_interpretation.md)と一貫したままでいること
- 遵守、分類、または統治に実質的な**経験的**、**予測的**、または**因果的**主張については、比例するところでは**科学的誠実性**を反映すること — 試験可能または審査可能な方法、文書化された仮定と限界、それらが決定に関わるところでの帰無結果または失敗した再現の抑制なし、および新たな証拠に基づいて改訂可能な結論

**次のものは第 1 節のもとでの証明の負担を満たさない：**
- [第二章、§2.1 中核的誠実性の条件](core_02_definition_structure.md#21-中核的誠実性の条件)のもとで求められるいかなる定義または構成要素の充足の失敗、または[第三章、第 2 節 — 観察可能なシステム振る舞いからの不遵守](core_03_definition_integrity.md#2-観察可能なシステム振る舞いからの不遵守)のもとでの不遵守 — 本章のもとでのすべての依存する遵守主張を無効にする
- 証拠が存在し、または本章のもとで求められるところで、求められる証拠を提供することの失敗
- システムの遵守の立証として扱われるなら[第三章、第 2 節](core_03_definition_integrity.md#2-観察可能なシステム振る舞いからの不遵守)のもとで不遵守となるであろう、代替指標のみ、自己証明、部分的、または選択的に範囲づけられた証明
- 上記の**証拠は次をしなければならない**要件を満たすのに不十分な証拠

不確実性が、実質的に関連する定義構成要素についての遵守の確定的な立証を妨げるところでは、[第三章、§2.6 不確実性の誠実性と非搾取の制約](core_03_definition_integrity.md#26-不確実性の誠実性と非搾取の制約)を適用せよ。証明の負担が満たされないところでは、既定は**不遵守**の地位とする。

<a id="6-relationship-to-system-alignment-certification"></a>
### 6. システム整合認証との関係
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：[第二章 — 定義の構造と構成要素の要件](core_02_definition_structure.md#第二章定義の構造と構成要素の要件)；[第三章 — 定義の誠実性、回避、不遵守](core_03_definition_integrity.md#第三章定義の誠実性回避不遵守)；[第四章、第 1 節から第 5 節](#1-排他的執行と負担の割当)。
- 下流：[第九章 — システム整合認証](../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)（9.000）；[第十一章 — スタンディング記録](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)（11.000）。
- あわせて読む：[第九章 §7 — 認証結果](../../core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes)（9.005 §7）— 第二章から第四章に基づく検証済み不適合は、過去の認証の有無にかかわらず、認証を再開させるか無効にしうる。

</details>

<br>

*平たい言葉で言えば：第二から第四章は、すべての遵守主張が満たさなければならない規則を定める — 定義が何を意味するか、振る舞いがいつそれらに失敗するか、証明がどう示されなければならないか。第九章は、それらの規則を用いる、別個のフォーラム監督の認証過程であり、システムが形式的な整合認証を必要とするときに用いる。現行の認証は、第二から第四章を迂回する通行証ではない。*

本節は**非操作性**である。それは**層境界**のみを述べる。

**第二章、第三章、および第四章**は、恒常の定義と検証の基体を供給する：
- **[第二章](core_02_definition_structure.md#第二章定義の構造と構成要素の要件)** — 定義がどう組み立てられ、内部で一貫したままに保たれるか（O/M/A/C）
- **[第三章](core_03_definition_integrity.md#第三章定義の誠実性回避不遵守)** — 定義が実際の振る舞いにどう適用されるか。不遵守と回避を含む
- **[第四章](core_04_burden_traceability_verification.md#第四章証明の負担追跡可能性検証)**（第 **1** 節から第 **5** 節） — 証明の負担、追跡地図、観測可能性、安全限度、および証拠標準

これらは、遵守が評価されるときにはいつでも適用される — 認証の有無を問わず。

**[第九章 — システム整合認証](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)**は、実質的に関係する場合、フォーラム監督下の**認証手続**を定める。これには、システム全体の評価領域、システムおよび機関の認証記録義務、認証結果、認証期間、争訟可能性の連鎖、第十一章への検証済み入力ブリッジが含まれる。同章は第二章から第四章を**適用**するが、再述はしない。

読者は次のように扱ってはならない：
- **システムまたは機関の認証記録**を、第二章から第四章に基づく継続的適合の代替とすること
- **第九章**の認証、条件付き認証、または再認証を、本章の証明、追跡、または証拠の標準を下げるものとして
- システムが以前に認証されたからといって、**第二から第四章**を任意として — それらの章のもとでの検証済み不遵守は、第九章のもとで認証を再開し、または打ち負かすことができる

---

**前のファイル（本言語）：** [core_03_definition_integrity.md](core_03_definition_integrity.md)

**次のファイル（この言語）：** [core_05__definitions_home.md](core_05__definitions_home.md)

**拘束力ある原文：** [core_04_burden_traceability_verification.md](../../core_04.000_burden_traceability_verification.md)
