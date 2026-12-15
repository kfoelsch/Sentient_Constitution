<!-- Extracted staging only; AI-assisted, unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/ja__subcore_03.010_definition_structure.md
Input SHA-256: 73a762aa02934efb8e88c0eed15aad314cfd8e23dba80c28974bbe1190f2be64
Source: subcore_03.010_definition_structure.md; commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
-->

<!-- Staging addition: translation of pinned current source §§1–5. Source: subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements; base commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Markdown link destinations are retained from the pinned source for later destination-aware reconciliation. -->
<a id="subcore-3-a-definition-structure-and-component-requirements"></a>
# SUBCORE 3-A：定義の構造と構成要件

<details>
<summary><strong><span style="color: #2563eb;">コーパス内の位置づけ（非運用）：ファイル構成と読み方</span></strong></summary>

> このファイルは、[Chapter Three](core_03.000_definitions_home.md#chapter-three-foundational-definitions) に付属する [subcore](subcore_03.080_band_integrative.md#subcore) ファイルであり、同章と同じ効力を持つ **Sentient Constitution** の一部です。番号付き `core_*` ファイルと他の subcore を一つの文書として読む場合に限り拘束力を持ちます。2026-11-20 までは独立した章でした。このファイルは **Subcore 3-A**、すなわち定義の構造と構成要素の整合（O/M/A/C）を扱います。**Subcore 3-B** — 定義の完全性、回避、非遵守 — は [`subcore_03.020_definition_integrity.md`](subcore_03.020_definition_integrity.md) にあります。章番号と相互参照は統合後の本文に合わせています。読み順、拘束文書と補助文書の区別、コーパスの版情報は [README.md](README.md) で管理します。
>
> **上流：** このファイルが付属する章である [Chapter Three](core_03.000_definitions_home.md#chapter-three-foundational-definitions)。
> **下流：** [Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance); [Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)。

</details>

<details>
<summary><strong><span style="color: #2563eb;">読者向け案内（非運用）：定義スタックと Subcore 3-A の位置</span></strong></summary>

> **Chapter Three とその subcore** は憲法上の定義スタックを構成し、**[CJS](corpus_joint_structure.md)** はそれを適用する運用上の定義を担います。
> - **Subcore 3-A（このファイル）** — O/M/A/C の定義構造と構成要素の整合：すべての定義は、**存在論（O）**（それが何であるか）、**評価義務に織り込まれた測定（M）登録簿**（どのように測定・評価すべきか）、および**遵守（C）**（何が満たされるべきか）を結びつけます（[§3 定義の構成要素と同時充足](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction); [§4 定義の完全性要件](subcore_03.010_definition_structure.md#4-definition-integrity-requirement)）。
> - **Subcore 3-B** — 定義の完全性、回避、非遵守（[Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)）。
> - **Subcore 3-C** — 立証責任、定義の追跡可能性、観察可能性、セキュリティ制約下の検証、検証へのアクセス可能性（[立証責任、追跡可能性、検証](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)）。
> - **Chapter Three** — 測定、評価、遵守に共通する語彙（独立定義、グループ定義、パッケージ定義は、五つの Tetrad band ファイルと憲法上の目的ファイルの各 §§1–3 にあります：[Flourishing aim](subcore_03.050_apex_flourishing_aim.md)、[Oversight](subcore_03.085_band_oversight.md)、[Participation](subcore_03.090_band_participation.md)、[Accountability](subcore_03.070_band_accountability.md)、[Continuity](subcore_03.075_band_continuity.md)、[Integrative](subcore_03.080_band_integrative.md)。読み順と地図は [Chapter Three Part A](core_03.000_definitions_home.md#6-compass-and-definition-map) にあります。
> - **CJS** — 実装横断の用語に関する運用上の定義（[CJS-3.105](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-operational-cluster-library-odef) 運用クラスターライブラリー）。Chapter Three の正規の定義の所在を適用し、再定義してはなりません。**CS**、**CI**、**CF** の領域別分類体系とプロトコルにも同じ規則が適用されます。
>
> 追加の案内：
> - **反移設規則：** 定義の範囲を超える手続きの流れ、執行の仕組み、分類体系をこの章に取り込んではなりません。

</details>

<br>

Subcore 3-A は、**定義の構造と構成要素の整合**を担う憲法上の所在です。

### 1. 目的、役割、範囲
<details>
<summary><strong><span style="color: #2563eb;">トレース</span></strong></summary>

- 上流：
  - [Preamble §1 The Model](core_00.000_preamble.md#the-model);
  - [Chapter Two §1 Purpose, Role, and Scope](core_02.000_values_principles.md#1-purpose-role-and-scope) (2.000 §1) (*この定義スタックが支える価値と制約*).
- 上流：[Subcore 3-A 冒頭](#subcore-3-a-definition-structure-and-component-requirements) — O/M/A/C への分解と内部整合の要件。
- Tetrad の脚：**oversight**、**accountability**（定義は観察可能な行動に基づいて評価・執行できなければなりません）。主な目的：**Flourishing** と **Continuity**。[material stake](core_00.000_preamble.md#material-stake) に応じた拡大適用は章全体に適用されます。
- 下流：
  - [§3.2 Measurement Components](#32-measurement-components-m--how-it-must-be-measured) および
  - [§3.3 Assessment Components](#33-assessment-components-a--how-it-must-be-assessed)（評価義務に織り込まれた測定（M）登録簿、および本章における O/M/A/C の記載形式）；
  - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement);
  - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
  - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
  - [Chapter Three Compass and Definition Map](core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000).
- 併読：
  - [Chapter One — constitutional owner register](core_01.000_constitutional_map.md#6-principles-definitions-and-rights) および
  - [Authority Stack and Internal Hierarchy](subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy);
  - [Constitutional Constraint](subcore_03.080_band_integrative.md#constitutional-constraint) — 後続の執行、統治、実装、測定、監査、分類の仕組みはこれに従わなければなりません；
  - [CJS-3.105 §1 Constitutional compass and cluster map](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) — 運用上の定義は適用されますが、Chapter Three の正規の定義の所在を再定義してはなりません。

</details>

<br>

*平易に言えば：Chapter Three とその subcore は憲法上の定義スタックです。Subcore 3-A が構築し、Subcore 3-B が健全性を保ち、Subcore 3-C が検証し、Chapter Three が名称を定めます。Subcore 3-A は各定義を結びついた部分から構成します。用語が何であるか（O）、どう測定・評価されるべきか（評価に織り込まれた測定登録簿、M/A）、そして実際に何が満たされるべきか（C）です。実装横断の運用上の定義は joint-structure 系列（[CJS-3.105 §1 constitutional compass and cluster map](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)）にあり、Chapter Three の用語を適用するもので、再定義はしません。*

**目的：** Subcore 3-A は、あらゆる憲法上の定義をどのように構築するかを定めます。定義は単なる名称ではありません。用語が何であるか（存在論、O）、どのように測定されるか（測定、M）、どのように評価されるか（評価、A）、そして実際に何が真でなければならないか（遵守、C）を示さなければなりません。四つの部分は互いに整合し、現実に稼働しているシステム全体についてすべて満たされなければなりません。

**役割：** Subcore 3-A は定義スタックの第一層です。

- [Chapter Two](core_02.000_values_principles.md#chapter-02-part-a-purpose-and-the-flourishing-aim) は、定義が支える価値と制約を示します。
- [Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance) は、適用される定義を実際に満たさないとはどういうことかを示します。
- [Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification) は、誰がどのように遵守を立証しなければならないかを示します。
- [Chapter Three](core_03.000_definitions_home.md#chapter-three-foundational-definitions) は正規の定義の概要です。Subcores 3-D～3-O は、ここで定めた形式で各定義の全文を収めます。目的と脚ごとに一つの apex ファイル（[Subcore 3-D](subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) から 3-I）、band ごとに一つのファイル（[Subcore 3-J](subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) から 3-O）があり、[Chapter Three compass](core_03.000_definitions_home.md#6-compass-and-definition-map) に一覧されています。
- 後続の執行、統治、実装、測定、監査、分類の仕組みは、ここで定める [Constitutional Constraint](subcore_03.080_band_integrative.md#constitutional-constraint) に従わなければなりません。

**章の範囲：** この章は次を扱います。

- 四種類の構成要素、それぞれの役割、四つすべてを同時に満たす規則（**§3**、**§3.1**～**§3.4**を含む）。
- 定義の完全性要件（**§4**）。
- 定義スタック全体の整合性（**§5**）。

この章は次を扱いません。

- 適用される定義を満たさないことの意味は Subcore 3-B に委ねます。
- 立証責任、追跡可能性、検証は Subcore 3-C に委ねます。
- 正規の定義そのものは Chapter Three に委ねます。

### 2. 定義に固定された構造が必要な理由

*平易に言えば：都合に合わせて何にでも意味を変えられる言葉は、誰も守りません。このファイルは、憲法のあらゆる用語を実際に起きていることに照らして確認できるようにします。*

規則の強さは、使われる言葉の強さに左右されます。*safety* や *fair treatment* のような用語が目標を示しても、どう測定するか、実際に何が真でなければならないかを示さなければ、誰でも自分は満たしていると主張できます。このファイルはすべての定義に同じ四つの部分（用語が何であるか、どう測定するか、どう評価するか、何が満たされるべきか）を持たせ、現実に稼働するシステムについて四つすべてを満たすよう求めます。これによって、sentient はシステムが引き受けた言葉に照らして責任を問えます。

**根拠：**

- Preamble：
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad)：このファイルが担う脚：
    - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability)：決定は、それが用いる条件の各部分について説明責任を負います；
    - [Oversight](subcore_03.055_apex_oversight_leg.md#oversight)：すべての用語を実際に起きていることに照らして確認できます；
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims)：このファイルが支える二つの目的：
    - [Flourishing](core_00.000_preamble.md#flourishing)：都合に合わせて意味を変えられない用語は sentients を守ります；
    - [Continuity](core_00.000_preamble.md#continuity)：固定した構造は、本文が成長しても定義の堅牢さを保ちます；
- Chapter Two の原則：
  - [§5 Truth (Epistemic Integrity Constraint)](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
- Chapter Four の条項：
  - [Article XVII](core_04.020_rights_part_c.md#article-xvii-audit-transparency-and-independent-verification) (*Audit, Transparency, and Independent Verification*);
  - [Article XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-proportional-comprehensibility-right) (*Proportional Comprehensibility Right*)。

### 3. 定義の構成要素と同時充足

*平易に言えば：あらゆる憲法上の定義は結びついた部分からできています。用語が何であるか（O）、どう測定・評価されるべきか（評価に織り込まれた測定登録簿、M/A）、実際に何が満たされるべきか（C）です。各部分は整合していなければなりません。一つを満たして別の部分を回避しても、充足したことにはなりません。執行、統治、測定の運用は後続の章で扱い、ここで定める内容に従わなければなりません。*

すべての憲法上の定義は、それぞれ一つの役割を持つ結びついた部分から構成しなければ**なりません**。

- **存在論（O）** — 用語が何を対象とするか。
- **測定（M）** — 各層でどの測定を適用するか。測定の割り当ては評価を適切な証拠へ導きますが、合否の結果は定めません。
- **評価（A）** — 用語をどのように評価するか。Chapter Three の末端定義では、**測定（M）**登録簿を**評価（A）**の構成要素に織り込みます。[§3.3 Assessment Components](#33-assessment-components-a--how-it-must-be-assessed) を参照。
- **遵守（C）** — 実際に何が真でなければならないか。

これらの部分は各定義の中で整合していなければ**なりません**。定義の範囲を超える執行、統治、実装、測定の運用、監査、分類の仕組みは後続の章で扱い、ここで定める [Constitutional Constraints](subcore_03.080_band_integrative.md#constitutional-constraint) に従わなければ**なりません**。

適用される定義は、sentients、機械、場所にまたがるシステムを含め、実際に稼働するシステム全体について満たされなければ**なりません**。O、M、A、C は同じ評価範囲と同じ試験条件で同時に合格しなければ**なりません**。システムの一部を切り離す、対象範囲を狭める、別の部分を弱めることで一部だけを合格させても、充足したことにはなりません。

#### 3.1 存在論的構成要素（O）— 何であるか

*平易に言えば：O の部分は「この用語は何についてのものか」という一つの問いに答えます。対象を名づけ、その境界を引きます。測定や評価の方法、合否の基準は示しません。それらは後の部分で扱います。*

存在論の部分（O）は、用語が何を対象とするかを説明します。用語の測定・評価方法や合否基準を記載してはなりません。それらは測定（M）、評価（A）、遵守（C）の各部分で扱います。また、システムの実際の働きと一致しなければなりません。名称、公式分類、管轄、掲げられた目的だけでは、実際の行動や効果と異なる場合に用語の範囲を確定できません。

定義において O の部分は、ラベル付きフィールドの短いリストで記載します。各フィールドは平易な問いに答えます。

- **範囲内：** 用語が実際に対象とするもの。システムの実際の構成要素、それらの連携方法、依存関係、この用語に関係する効果を記載します。
- **範囲外：** 用語が対象としないもの。隣接概念、兄弟関係にある定義の所在、対象外の通常事例を記載します。空疎なラベル、書類上の代替物、その他の非遵守な枠組みはここに記載しません。それらは C の **Primary failure** で扱います。
- **依存対象：** *(該当する場合のみ)* この用語が前提とする、すでに定義された別のもの。例えば、すでに整っていると仮定する上限、最低基準、目標です。それが存在して初めて用語が意味を持つ場合、ここに記載します。

意図的に O の部分へ入れないものがあります。

- 用語が何に影響するか、またはどの大きなグループに属するか。これは定義の相互参照に記載します。
- 用語の測定・評価方法。これは M と A に記載します。
- 用語を満たす、または違反する条件。これは C に記載し、実際の効果がないのに充足を主張するラベルや書類も含みます。

Chapter Three の末端定義は、この節で示す存在論的構成要素の形式を用いて、O の要件を満たさなければなりません。

<a id="32-measurement-components-m--how-it-must-be-measured"></a>

#### 3.2 測定構成要素（M）— どのように測定すべきか

*平易に言えば：M の部分は「この用語を判断するために何を見るべきか」という一つの問いに答えます。適用する測定を示します。合否は決めません。それは後の部分で扱います。*

測定の部分（M）は、各層で用語にどの測定を適用するかを示します。評価を適切な証拠へ導きます。合否基準を示してはなりません。それは遵守（C）の部分に限られます。

Chapter Three の末端定義では、M は読者向け見出し **How to measure and assess** の下で評価（A）に織り込まれます。各層では、まず測定を記し、その直下の行に対応する評価を記載します。各フィールドは次のとおりです。

- **Primary measure：** まず確認する主要な事項。この用語をこの文脈で評価するとき、最初にたどる証拠の経路です。
- **Secondary measure：** *(該当する場合)* 主たる測定と併せて含めなければならない追加の測定で、任意の追加項目ではありません。問題を狭い証拠だけに隠せないよう評価範囲を広げます。
- **Tertiary measure：** *(該当する場合)* 測定そのものの完全性を確かめる検査です。特に数値、ラベル、自己申告、形式的分類が実際の結果の代わりに使われるおそれがある場合に用います。

すべての定義に三つの層が必要なわけではありません。主たる測定だけを定める用語もあれば、より広く、または深く確認する必要に応じて二次・三次測定を加える用語もあります。

意図的に M の部分へ入れないものがあります。

- 用語を満たす、または違反する条件。これは C に記載します。
- 用語が何を対象とするか。これは O に記載します。
- 単独での評価義務の全体。これは A に記載します（ただし各測定は直下の行で対応する評価と対になります）。

Chapter Three の末端定義は、この節で示す測定構成要素の形式を用いて、M の要件を満たさなければなりません。

<a id="33-assessment-components-a--how-it-must-be-assessed"></a>

#### 3.3 評価構成要素（A）— どのように評価すべきか
<details>
<summary><strong><span style="color: #2563eb;">トレース</span></strong></summary>

- 上流：原則：[Subcore 3-A 冒頭](#subcore-3-a-definition-structure-and-component-requirements); [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — O/M/A/C 分解における A 構成要素の役割。
- 下流：[Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B); [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C) — Subcores 3-A、3-B が定める評価要件の排他的な執行経路；[Subcore 3-C, section 7 — Compliance Evidence Standard](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C) — その執行に必要な証拠の十分性。
- 併読：[Chapter Three Independent Definitions](core_03.000_definitions_home.md#3-interdependent-definitions) (3.000) — 評価の範囲と条件を定める適用定義。評価要件は、適用範囲内の Chapter Three の定義すべてと一貫して適用されます。

</details>

<br>

*平易に言えば：A の部分は「この用語をどう判断すべきか」という一つの問いに答えます。評価者が確認すべき事項、条件、不確実性の扱いを示します。合否は決めません。それは後の部分で扱います。*

評価の部分（A）は、定義をどのように評価すべきかを示します。合否基準を示してはなりません。それは遵守（C）の部分だけで扱います。

Chapter Three の個別用語定義では、測定（M）と評価（A）を **How to measure and assess** という一つの節にまとめます。

その節では各層を一組として記載し、測定を先に置き、その測定に対する評価を直下の行に記載します。評価のフィールドは次のとおりです。

- **Primary assessment：** 主たる測定の判断方法。評価者が最初に評価すべき事項と、その評価が実質的にどこまで到達すべきか（ラベルや書類だけでない実質）。
- **Secondary assessment：** *(該当する場合)* 二次測定の判断方法。主たる測定に問題が見えなくても、より広い証拠が重要なときに含めるべき事項。
- **Tertiary assessment：** *(該当する場合)* 三次測定の判断方法。代理指標、メトリクス、形式的分類が実際の結果を追跡し続けているかを確認します。

すべての層で A の部分は次を明示しなければなりません。

- 何を評価すべきか。
- どの条件で評価しなければならないか。
- 重要な場合に不確実性をどう扱うか。

意図的に A の部分へ入れないものがあります。

- 用語を満たす、または違反する条件。これは C に記載します。
- 用語が何を対象とするか。これは O に記載します。
- 各層に適用する測定だけを単独で示すこと。これは M に記載します（ただし各測定は直下の行で評価と対になります）。

Chapter Three の末端定義は、この節で示す評価構成要素の形式を用いて、A の要件を満たさなければなりません。

評価規則を適用するとき、判断は主張や書類だけではなく、十分な実証的証拠に基づかなければなりません。また、用語が適用されるあらゆる場面で同じ規則を適用しなければなりません。

#### 3.4 遵守構成要素（C）— 実際に何が真でなければならないか

*平易に言えば：C の部分は「実際に何が満たされるべきか、いつこの用語への違反となるか」という一つの問いに答えます。システムの自己申告、書類、意図ではなく、観察できる行動と効果に基づいて、現実世界で満たすべき条件と違反を示します。*

遵守の部分（C）は、用語を満たすために現実世界で満たされなければならない条件を述べます。システム自身の主張、書類、表明された意図ではなく、観察可能な行動と効果に基づかなければなりません。

Chapter Three の個別用語定義では、C は **What must hold** という見出しの下に記載します。フィールドは次のとおりです。

- **Primary failure：** 主たる層で用語に違反するとき。例えば、主要な測定が空疎、追跡不能、またはシステムの実態と矛盾しているとき。
- **Secondary failure：** *(該当する場合)* 二次の層で用語に違反するとき。例えば、主たる確認は安定していても、依存システムの破綻や接続システムとの相互作用など、より広い要因が用語の目的を損なうとき。
- **Tertiary failure：** *(該当する場合)* 三次の層で用語に違反するとき。例えば、代理指標やメトリクスだけで十分と扱うとき、または判明している乖離を無視し、是正しないとき。

すべての定義が三つすべての違反層を記載するわけではありません。主たる違反だけを定める用語もあれば、層に応じた違反条件が必要なときに二次・三次の違反を加える用語もあります。

すべての層で C の部分は次を満たさなければなりません。

- 観察可能で執行可能な結果を述べること。
- 定義を満たす時点と違反する時点を示すこと。
- ラベル、形式的分類、表明された目的だけではなく、実際の行動と効果に結びついていること。

意図的に C の部分へ入れないものがあります。

- 用語が何を対象とするか。これは O に記載します。
- 適用する測定や評価の進め方。これは M と A に記載します。

Chapter Three の末端定義は、この節で示す遵守構成要素の形式を用いて、C の要件を満たさなければなりません。

### 4. 定義の完全性要件
<details>
<summary><strong><span style="color: #2563eb;">トレース</span></strong></summary>

- 上流：[§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — O/M/A/C の構造と全体を同時に満たす規則。
- 下流：
  - [§4.4 Interpretation Rule under Ambiguity](#44-interpretation-rule-under-ambiguity);
  - [§5 Consistency across the Definition Stack](#5-consistency-across-the-definition-stack);
  - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
  - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
  - [Subcore 3-C, section 7 — Compliance Evidence Standard](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C)。
- 併読：[Chapter Three Clustered Definitions (Foreseeability)](subcore_03.085_band_oversight.md#foreseeability) (S3-M) — Subcores 3-A～3-C におけるあらゆる “reasonably foreseeable” の運用上の意味。

</details>

<br>

*平易に言えば：定義を正しく構築するだけでは不十分で、適用時にも完全性を保たなければなりません。定義を部分ごとに満たす、解釈で弱める、適用範囲を切り取るなどして攻略してはなりません。測定値を最適化する一方で、それが表す結果を悪化させることも含みます。文言に複数の読み方がある場合は、保護範囲全体を保つ読み方を選びます。*

#### 4.1 完全性の中核条件
適用時に、各定義は一体性を保たなければなりません。[§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) が求める結びついた部分は、次の条件を満たさなければなりません。

- 互いに整合していること。
- すべてを同時に満たすこと。一つか二つだけ満たしても不十分です。
- 同一のシステム、同一の条件で満たすこと。一つの部分を狭い範囲で合格させ、別の部分を別の範囲で合格させることはできません。

一つでも満たさなければ、その定義は満たされていません。

#### 4.2 構造上または適用上の弱体化による非遵守
構築、解釈、適用の方法により、一つの部分を満たす一方で次のいずれかが生じる場合、その定義は満たされません。

- 別の部分を損なう、回避する、または矛盾する。
- システム全体が稼働するとき、定義の完全な意味、評価、現実世界の要件を満たさない結果を生む。
- 定義が実際に求める条件の下では成立しない部分的な合格、選択された事例だけの合格、特定の条件だけの合格を可能にする。

#### 4.3 定義の構成上の制約
定義は次のように記述しなければなりません。

- すべての部分（O、M、A、C）が、システムの実際の行動と実際の成果を反映する条件下でのみ同時に満たされること。
- 一般化、分割、評価範囲の縮小、または重要なシステム要素・相互作用・効果を除外する記述によって、一つの部分だけを満たせないこと。
- 測定が、それによって捉えるべき結果の代わりにならないこと。実世界の結果から乖離した測定（[Proxy Divergence](subcore_03.085_band_oversight.md#proxy-divergence) を参照）は定義を満たせません。また測定の選択によって評価対象や実際に満たすべき条件を縮小してはなりません。
- 明示されていない前提、隠れた依存関係、除外された条件によって、評価すべきことや実際に満たすべきことが変わったり弱められたりしないこと。

#### 4.4 曖昧な場合の解釈規則
定義を合理的に複数の方法で読める場合は、その完全な意味を保つ読み方を用います。その読み方が定義の適用を支配します。また評価の厳密さと現実世界の要件を保たなければなりません。

次のいずれかが生じる場合、その定義を用いてシステムの遵守を判断できません。

- 定義が自己矛盾する。
- 定義が対象とすると述べる範囲が、実際に対象とすべき範囲より狭い。
- 定義の一部に合格する一方で、別の必須部分が飛ばされる。

壊れた定義は、それ自体が非遵守です。システムが問題なく動いているように見える場合や、まだ問題が起きていない場合も同じです。

文言と構造が許す別の読み方に比べ、保護措置を弱める、確認範囲を狭める、または必要な現実世界の成果を引き下げる合理的な読み方は認められません。

### 5. 定義スタック全体の整合性
<details>
<summary><strong><span style="color: #2563eb;">トレース</span></strong></summary>

- 上流：[§4 Definition Integrity Requirement](#4-definition-integrity-requirement); [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction)。
- 下流：[Subcore 3-B, section 4 — Non-Compliance from Observable System Behavior](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B); [Subcore 3-C, section 4 — Definition Traceability Requirement](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement) (S3-C); “reasonably foreseeable” がインラインの Chapter Three 参照なしで使われる Subcore 3-C の §§4、3、5、6。
- 併読：[Chapter Three Clustered Definitions (Foreseeability)](subcore_03.085_band_oversight.md#foreseeability) (S3-M) — Subcores 3-A～3-C におけるあらゆる “reasonably foreseeable” の規則。同用語は Chapter Three の [Reasonably Foreseeable](subcore_03.085_band_oversight.md#reasonably-foreseeable) で定義されています。

</details>

<strong><span style="color: #2563eb;">定義：</span></strong> [Foreseeability](subcore_03.085_band_oversight.md#foreseeability) · [O](subcore_03.085_band_oversight.md#foreseeability) · [M](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*平易に言えば：定義は紙の上で一体性を保つだけでなく、現実世界の定義スタック全体でも一貫していなければなりません。通常運用、劣化運用、敵対的運用を通じ、時間の経過、接続されたシステム間、合理的に予見できるあらゆる状況、文言の公正な解釈のすべてにおいて、各部分が同じように整合しなければなりません。*

**Subcores 3-A～3-C** のどこかに “reasonably foreseeable” が現れる場合、Chapter Three §3 — Dependent clusters（Truth and Epistemic Integrity cluster; Foreseeability）の Foreseeability 定義とまったく同じ意味を持ち、より緩い意味を持ちません。各箇所はその定義を明確に参照しなければなりません。

定義の各部分は次の点で一貫性を保たなければなりません。

- システムが運用される全条件（通常運用、劣化運用、敵対的圧力、時間の経過による変化、他のシステムとの相互作用を含み、関係する範囲で）。
- Chapter Three §3 — Dependent clusters（Truth and Epistemic Integrity cluster; Foreseeability）が定める、合理的に予見可能なすべての条件（Foreseeability）。
- 定義の文言と構造が許すあらゆる合理的な読み方。
