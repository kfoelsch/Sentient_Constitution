<!-- Extracted staging only; AI-assisted, unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/ja__subcore_03.030_burden_traceability_verification.md
Input SHA-256: 2d69d47549d1353e281083bcc3164d2fa071ef34ac1ae2cbe7018638c4676a3e
Source: subcore_03.030_burden_traceability_verification.md; commit da1576d8d; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
-->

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
