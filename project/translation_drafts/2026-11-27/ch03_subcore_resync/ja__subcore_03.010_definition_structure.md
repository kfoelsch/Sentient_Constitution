<!--
Draft provenance
- Locale/variety: ja (see translations/ja/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: subcore_03.010_definition_structure.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/ja/core_02_definition_structure.md (old Chapter Two definition structure); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Subcore 3-A definition structure. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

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

<a id="chapter-two-definition-structure-and-component-requirements"></a>
# 第二章：定義の構造と構成要素の要件

<details>
<summary><strong><span style="color: #2563eb;">コーパス上の位置（非操作性）：ファイル構造と読み方</span></strong></summary>

> 本ファイルは[英語第二章](../../core_02.000_definition_structure.md)の**読者言語パイロット**である。**感知者憲法の拘束力ある部分ではない**。**第二の憲法ではない**。**配布版ではない**。`SC-Corpus-2026.08.09` に**固定**されている。本訳文と英語原文が食い違って見える場合、番号付きファイル [`core_02_definition_structure.md`](../../core_02.000_definition_structure.md) が勝つ。読み順と版のメタデータは [README.md](../../README.md) に保たれる。方法と用語表：[translations/ja/README.md](README.md)。
>
> **前（本言語）：** [core_01_c_stewardship_capacity_principles.md](core_01_c_stewardship_capacity_principles.md)
>
> **次（本言語）：** [core_03_definition_integrity.md](core_03_definition_integrity.md)
> **読みの弧：** §1 目的と役割（O/M/A/C）→ §2 定義の誠実性要件 → **§3 定義スタックを通じた一貫性**。

</details>

<details>
<summary><strong><span style="color: #2563eb;">読者案内（非操作性）：定義スタックと第二章の位置</span></strong></summary>

> **第二から第五章**は憲法上の定義スタックをなす。[**CJS**](../../corpus_joint_structure.md) はそれを適用する運用定義を運ぶ：
> - **第二章（本ファイル）** — O/M/A/C の定義構造と構成要素の整合：すべての定義は、**存在論（O）**（それが何か）、**評価（A）**義務と織り合わせられた**測定（M）**登録（どう測定され評価されなければならないか）、および**遵守（C）**（何が成り立たなければならないか）を結ぶ（[§1 目的と役割](core_02_definition_structure.md#1-目的と役割)；[§2 定義の誠実性要件](core_02_definition_structure.md#2-定義の誠実性要件)）。
> - **第三章** — 定義の誠実性、回避、不遵守（[第三章](core_03_definition_integrity.md#第三章定義の誠実性回避不遵守)）。
> - **第四章** — 証明の負担、定義の追跡可能性、観測可能性、安全限度のもとでの検証、検証のアクセス可能性（[第四章 — 証明の負担、追跡可能性、検証](../../core_04.000_burden_traceability_verification.md#chapter-four-burden-of-proof-traceability-and-verification)）。
> - **第五章** — 測定、評価、遵守のための共有語彙（五つの四元帯ファイルと憲法上の目的ファイルを通じた第 1–3 節の独立、グループ、パッケージの定義：[繁栄目的](core_05_apex_flourishing_aim.md)、[監督](../../core_05.050_band_oversight.md)、[参加](../../core_05.055_band_participation.md)、[説明責任](../../core_05.035_band_accountability.md)、[継続](../../core_05.040_band_continuity.md)、[統合](../../core_05.045_band_integrative.md)）；読み順と地図は [A部](core_05__definitions_home.md#第五章の羅針と定義地図)。
> - **CJS** — 実施横断用語の運用定義（[CJS-5.105](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) 運用クラスターライブラリ）；第五章の典範の本拠を適用する — 再定義しない。**CS**、**CI**、**CF** における領域分類とプロトコルも同じ規則に従う。
>
> さらなる案内：
> - **再配置禁止規則：** 手続的ワークフロー、執行の仕組み、定義的範囲を超える分類スキーマは、本章に吸収してはならない。

</details>

<br>

第二章は、**定義の構造と構成要素の整合**の憲法上の所管者である。

*平たく言えば、第2章から第5章は、憲法上の定義の構造を成します。第2章で組み立て、第3章で完全性を保ち、第4章で検証し、第5章で名称を定めます。第2章では、各定義を相互に結び付いた部分から構成します。すなわち、用語が何を指すか（O）、どのように測定・評価されるべきか（評価と一体化した測定レジスター、M/A）、そして実際に何が成立していなければならないか（C）です。実装をまたぐ運用上の定義は共同構造ファミリーに置かれています（[CJS-5.105 §1 憲法上の羅針盤とクラスター図](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)）。それらは第5章の用語を適用するものであり、再定義するものではありません。*

<br>


<a id="1-purpose-and-role"></a>
### 1. 目的と役割
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：[前文 §1 モデル](core_00_preamble.md#the-model) — [憲法四元](core_00_preamble.md#constitutional-tetrad)、[二つの憲法上の目的](core_00_preamble.md#two-constitutional-aims)、[実質的利害](core_00_preamble.md#material-stake)による尺度合わせは、各節の追跡を通じて全章に適用される；[第一章 §1 目的と役割](core_01_a_values_principles.md#1-purpose-and-role)（*この定義スタックが仕える価値と制約*）。
- 上流：[第二章の冒頭](#第二章定義の構造と構成要素の要件) — O/M/A/C の分解と内部整合の要件。
- 四元の脚：**監督**、**説明責任**（定義は、観察可能な振る舞いに対して評価可能かつ執行可能でなければならない）。第一次の目的：**繁栄**と**継続**。[実質的利害](core_00_preamble.md#material-stake)による尺度合わせは全章に適用される。
- 下流：[§1.2 測定構成要素](#12-measurement-components)および [§1.3 評価構成要素](#13-assessment-components)（*評価義務と織り合わせられた測定（M）登録；本章における O/M/A/C の入口の形*）；[§2 定義の誠実性要件](#2-定義の誠実性要件)；[第三章、第 1 節 — 定義の誠実性と回避防止の制約](core_03_definition_integrity.md#1-定義の誠実性と回避防止の制約)；[第四章、第 1 節 — 排他的執行と負担の割当](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation)；[第五章の羅針と定義地図](core_05__definitions_home.md#第五章の羅針と定義地図)。
- あわせて読む：[前文 — 積極的所管登録](core_00_preamble.md#4-原則定義権利)および [権限スタックと内部階層](../../core_05.045_band_integrative.md#authority-stack-and-internal-hierarchy)；[憲法上の制約](../../core_05.045_band_integrative.md#constitutional-constraint) — 後の執行、統治、実施、測定、監査、分類の仕組みは遵守しなければならない；[CJS-5.105 §1 憲法の羅針とクラスター地図](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) — 運用定義は第五章の典範の本拠を適用し、再定義してはならない。

</details>

<br>

平たく言えば、これは第2章の職務記述書である。定義構造の第一層を担う。すべての憲法上の定義は、相互に結び付いた部分から成る。すなわち、用語が何を指すか（O）、どのように測定・評価するか（評価に織り込まれた測定レジスター、M/A）、実務上何が成立しなければならないか（C）であり、これらの部分は整合していなければならない。一つを満たしながら別の部分を回避しても適合とはならない。執行、ガバナンス、測定運用は後続の章で扱われ、この章が定める内容に従わなければならない。

すべての憲法上の定義は、相互に結び付いた部分から構築しなければならず、各部分の役割は一つに限る。
- **存在論（O）** — その用語が何についてのものか。
- **測定（M）** — 各層でどの測定項目が適用されるか。測定のルーティングは評価を適切な証拠へ導くが、合否の結果は定めない。
- **評価（A）** — その用語がどう評価されなければならないか。第五章の葉定義では、**測定（M）**登録は**評価（A）**構成要素に織り込まれる。[§1.3 評価構成要素](#13-assessment-components)を見よ。
- **遵守（C）** — 実務で何が真でなければならないか。

それらの部分は、各定義の内側で一貫したままでいなければならない。執行、統治、実施、測定の運用、監査、定義的範囲を超える分類の仕組みは後の章に属する；それらは、ここで確立された[憲法上の制約](../../core_05.045_band_integrative.md#constitutional-constraint)を遵守しなければならない。

各定義は、センティエント、機械、場所にまたがるシステムも含め、実際に稼働するシステム全体について満たされなければならない。O、M、A、Cの各部分は、同じ評価範囲および同じ試験条件で、すべて一体として合格しなければならない。システムの一部を切り離す、何を数えるかを狭める、または別の部分を弱めることで一部分だけに合格しても、合格とはならない。

<a id="11-ontological-components-o--what-it-is"></a>
<a id="11-ontological-components-o-what-it-is"></a>
#### 1.1 存在論的構成要素（O）— それが何か

*平たい言葉で言えば：O の部分は一つの単純な問いに答える — **この用語は何についてのものか？** それは対象を名指し、縁を引く。用語をどう測定し、どう判断するかを述べず、何が合格または不合格として数えるかも述べない。それらは後に来る。*

存在論の部分（O）は、その用語が何についてのものかを述べる。用語をどう測定し評価するかを述べてはならず、何が合格または不合格として数えるかを述べてもならない — それらは測定（M）、評価（A）、遵守（C）の部分に住む。それはまた、システムが実際に働く仕方と一致しなければならない：名前、公式のカテゴリ、管轄、または述べられた目的は、実際の振る舞いや実際の効果が別のことを言うときに、用語が何を覆うかを決着しない。

定義において、O の部分はラベル付きフィールドの短いリストとして書かれる。各フィールドは平たい問いに答える：

- **範囲内：** その用語が*実際に*覆うもの。システムの実際の部分、それらがどうともに働くか、何に依拠するか、この用語にとって実際に大切な効果を列挙する。
- **範囲外：** その用語が*覆わない*もの。隣接する概念、兄弟の本拠、または事項の外の通常の事例を名指せ — 空洞なラベル、紙の代替物、その他の不遵守の枠づけではない。それらは C（**第一次の失敗**）に属する。
- **依存するもの：** *（適用されるときにだけ用いる）* この用語がその上に組み立てられる、*他の*すでに定義されたもの — たとえば、すでに置かれていると仮定する限度、最低の床、または目標。その他のものが存在するときにだけ用語が意味をなすなら、ここで名指す。

意図して O の部分に**入らない**ものがある：

- その用語が*流れ込む*先、またはそれが*その内側に座る*より大きな群 — それは定義の相互参照に属し、ここではない；
- 用語がどう測定され評価されるか — それは M と A に属する；
- 何が用語を満たすことまたは破ることとして数えるか — それは C に属する。実際の効果なしに充足を主張するラベルや書類仕事を含む。

第五章の葉定義は、本節に述べられた存在論構成要素の形を用いて、それらの O 要件を運ばなければならない。

<a id="12-measurement-components"></a>
<a id="12-measurement-components-m--how-it-must-be-measured"></a>
<a id="12-measurement-components-m-how-it-must-be-measured"></a>
#### 1.2 測定構成要素（M）— どう測定されなければならないか

*平たい言葉で言えば：M の部分は一つの単純な問いに答える — **この用語を判断するために何を見るべきか？** それは適用される測定を名指す。用語が合格するか不合格するかは述べない。それは後に来る。*

測定部分（M）は、各層で用語にどの測定指標が適用されるかを示す。評価を適切な証拠へ導く。合格または不合格の基準を定めてはならず、それはコンプライアンス部分（C）のみが扱う。

第5章の末端定義では、測定（M）は読者向け見出し **測定と評価の方法** の下で評価部分（A）に組み込まれている。各層はまず測定項目を示し、その直下の行に対応する評価を記す。各フィールドの役割は次のとおりである。

- **第一次の測定：** 最初に見るべき主なもの — この文脈でこの用語について評価者が追うべき最初の証拠の筋道。
- **第二次の測定：** *（適用されるときに用いる）* 第一次とともに含めなければならない追加の測定 — 任意の追加物ではない。点検を広げ、問題が狭い証拠の切れ端の後ろに隠れられないようにする。
- **第三次の測定：** *（適用されるときに用いる）* 測定そのものへの誠実性点検 — とくに数、ラベル、自己報告、または形式的カテゴリが、実際の成果の代わりに立ちうるところ。

すべての定義が三つの段階を必要とするわけではない。第一次の測定だけを宣言する用語もある。より広いまたはより深い点検が必要なときに、第二次または第三次の測定を加える用語もある。

意図して M の部分に**入らない**ものがある：

- 何が用語を満たすことまたは破ることとして数えるか — それは C に属する；
- その用語が何についてのものか — それは O に属する；
- それ自体としての完全な評価義務 — それは A に属する（ただし各測定は、その下の行の評価と対になる）。

第五章の葉定義は、本節に述べられた測定構成要素の形を用いて、それらの M 要件を運ばなければならない。

<a id="13-assessment-components"></a>
<a id="13-assessment-components-a--how-it-must-be-assessed"></a>
<a id="13-assessment-components-a-how-it-must-be-assessed"></a>
#### 1.3 評価構成要素（A）— どう評価されなければならないか
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：[第二章の冒頭](#第二章定義の構造と構成要素の要件)；[§1 目的と役割](#1-目的と役割) — O/M/A/C 分解の内側での A 構成要素の役割。
- 下流：[第三章、第 1 節 — 定義の誠実性と回避防止の制約](core_03_definition_integrity.md#1-定義の誠実性と回避防止の制約)；[第四章、第 1 節 — 排他的執行と負担の割当](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation) — 第二・第三章で定義された評価要件についての排他的執行の指名された経路；[第四章、第 5 節 — 遵守証拠の標準](../../core_04.000_burden_traceability_verification.md#5-compliance-evidence-standard) — その執行についての証拠の十分性。
- あわせて読む：[第五章の独立定義](core_05__definitions_home.md#1-interdependent-definitions) — 評価の範囲と条件を統治する適用可能な定義；評価要件は、その入場範囲の内側で、適用されるすべての第五章定義と一貫して適用される。

</details>

<br>

*平たい言葉で言えば：A の部分は一つの単純な問いに答える — **この用語はどう判断されなければならないか？** それは評価者が何を見なければならないか、どの条件のもとでか、不確かさをどう扱うかを述べる。用語が合格するか不合格するかは述べない。それは後に来る。*

評価部分（A）は、定義をどのように評価すべきかを示す。合格または不合格の基準を定めてはならず、それはコンプライアンス部分（C）のみが扱う。

第5章の個別用語定義では、測定（M）と評価（A）は**測定と評価の方法**という一つの節にまとめて示される。

その節の内側で、各段階は対である：測定が先に来て、その測定についての評価はすぐ下の行に座る。評価のフィールドは次のとおりである：

- **一次評価：**主たる測定指標をどのように判断するか — 評価者が最初に評価すべきこと、およびその確認が実際にどこまで届くべきか（ラベルや書類だけでなく実質まで）。
- **二次評価：**（*該当する場合に使用*）二次測定指標をどのように評価するか — 主たる測定指標に問題がないように見えても、より広い証拠が重要な場合に何を含めるべきか。
- **三次評価：**（*該当する場合に使用*）三次測定指標をどのように評価するか — 代理指標、メトリクス、または正式なカテゴリーが、実際の成果を今も反映しているかを確認する。

すべての段階を通じて、A の部分は次をしなければならない：

- 何が評価されなければならないかを述べる；
- 評価がどの条件のもとで起きなければならないかを述べる；
- 大切なところでは不確かさをどう扱うかを述べる。

意図して A の部分に**入らない**ものがある：

- 何が用語を満たすことまたは破ることとして数えるか — それは C に属する；
- その用語が何についてのものか — それは O に属する；
- 各段階でどの測定がそれ自体として適用されるか — それは M に属する（ただし各測定は、その下の行の評価と対になる）。

第五章の葉定義は、本節に述べられた評価構成要素の形を用いて、それらの A 要件を運ばなければならない。

これらの評価規則が試験にかけられるとき、判断は十分な実際の証拠に依らなければならない — 主張や書類仕事だけではない — そして同じ規則は、その用語が適用されるどこでも適用されなければならない。

<a id="14-compliance-components-c--what-must-be-true-in-practice"></a>
<a id="14-compliance-components-c-what-must-be-true-in-practice"></a>
#### 1.4 遵守構成要素（C）— 実務で何が真でなければならないか

*平たい言葉で言えば：C の部分は一つの単純な問いに答える — **実際に何が成り立たなければならず、いつこの用語は破られたか？** それは満たされなければならない実世界の条件と、数える失敗を述べる — システムが自らについて主張することではなく、振る舞いと効果に見られるものに基づく。*

コンプライアンス部分（C）は、用語が満たされたとみなされるために現実に成立しなければならない条件を示す。システム自身の主張、書類、または表明された意図ではなく、観察可能な行動と影響に基づかなければならない。

第5章の個別用語定義では、コンプライアンス部分（C）は**何が満たされなければならないか**という見出しの下に置かれる。各項目は次のように機能する：

- **一次的な違反：**主層で用語が侵害される場合。たとえば、主要な測定指標が実質を欠く、追跡不能である、またはシステムの実際の動作と矛盾する場合。
- **二次的な違反：**（*該当する場合に使用*）副次層で用語が侵害される場合。たとえば、一次確認は安定しているように見えても、より広い要因が用語を損なう場合であり、依存先のシステムや相互作用する接続システムの障害などがある。
- **第三次の失敗：** *（適用されるときに用いる）* 第三次の段階で用語が破られるとき — たとえば代替指標または計量がそれだけで足りると扱われるとき、または既知の乖離が無視され、または未訂正のまま残されるとき。

すべての定義が三つの失敗層を列挙するわけではない。主要な失敗だけを示す用語もあれば、層に対応した違反条件が必要な場合に、副次的または第三次の失敗を追加する用語もある。

すべての段階を通じて、C の部分は次をしなければならない：

- 観察でき執行できる成果を述べる；
- 定義がいつ満たされ、いつ侵害されるかを述べる；
- ラベル、形式的カテゴリ、または述べられた目的だけではなく、実際の振る舞いと効果に結びついたままでいる。

意図して C の部分に**入らない**ものがある：

- その用語が何についてのものか — それは O に属する；
- どの測定が適用されるか、または評価がどう走らなければならないか — それは M と A に属する。

第五章の葉定義は、本節に述べられた遵守構成要素の形を用いて、それらの C 要件を運ばなければならない。

<a id="2-definition-integrity-requirement"></a>
### 2. 定義の誠実性要件
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：[§1 目的と役割](#1-目的と役割) — O/M/A/C 構成要素構造とシステム全体の共同充足規則。
- 下流：[§2.4 曖昧さのもとでの解釈規則](#24-曖昧さのもとでの解釈規則)；[§3 定義スタックを通じた一貫性](#3-定義スタックを通じた一貫性)；[第三章、第 1 節 — 定義の誠実性と回避防止の制約](core_03_definition_integrity.md#1-定義の誠実性と回避防止の制約)；[第四章、第 1 節 — 排他的執行と負担の割当](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation)；[第四章、第 5 節 — 遵守証拠の標準](../../core_04.000_burden_traceability_verification.md#5-compliance-evidence-standard)。
- あわせて読む：[第五章のクラスター定義（予見可能性の勤勉）](../../core_05.050_band_oversight.md#foreseeability) — 第二から第四章におけるすべての「合理的に予見可能な」の操作性の意味。

</details>

<br>

*平たい言葉で言えば：定義を正しく組み立てるだけでは足りない — 適用されるときに損なわれずにいなければならない。定義は断片ごとに満たされ、解釈によって弱められ、範囲の切り出しによって弄られてはならない — それが表す成果が劣化しているあいだに測定を最適化することを含む。文言が複数の読みを許すところでは、保護範囲を完全に保全する読みを選べ。*

<a id="21-core-integrity-conditions"></a>
#### 2.1 中核的誠実性の条件
すべての定義は、適用されるときにまとまって成り立たなければならない。[§1 目的と役割](#1-目的と役割)が求める連関した部分は、次でなければならない：
- なお互いに一致する
- すべてがともに満たされる；一つまたは二つを満たすだけでは足りない
- 同じシステムのうえで、同じ条件のもとで満たされる — 狭い切れ端で一部分を通し、別の切れ端で他の部分を通すことはできない

どの部分の失敗も、定義が満たされていないことを意味する。

<a id="22-non-compliance-by-structural-or-applied-weakening"></a>
#### 2.2 構造的または適用上の弱化による不遵守
定義は、それが組み立てられ、読まれ、または適用される仕方が、一部分を満たしつつ次を許すなら、満たされない：
- 他の部分を掘り崩し、迂回し、または衝突すること
- システム全体が走っているときに、定義の完全な意味、評価、実世界の要件を満たさない結果を生じること
- 一部分だけ、選ばれた事例だけ、またはある条件のもとだけで通すことを許すこと — 定義が実際に求める条件のもとでは成り立たない合格

<a id="23-construction-constraints"></a>
#### 2.3 組み立ての制約
定義は、次のように書かれなければならない：
- すべての部分（O、M、A、C）は、システムの実際の動作と実際に生み出すものを反映する条件の下でのみ、同時に満たされる。
- いかなる部分も、一般化し、物事を分割し、範囲を狭め、または実際に大切なシステム要素、相互作用、効果を外す記述によって満たされてはならない
- 測定指標は、それが捉えるべき結果の代わりにはならない。表すはずの現実の結果から乖離した測定指標（[代理指標の乖離](../../core_05.050_band_oversight.md#proxy-divergence)を参照）は定義を満たせず、測定指標の選択によって評価すべき内容や実務上満たすべき内容を狭めてはならない。
- 明示されていない前提、隠れた依存関係、または省略された条件によって、評価すべき内容や実務上満たすべき内容が変更されたり弱められたりしてはならない。

<a id="24-interpretation-rule-under-ambiguity"></a>
#### 2.4 曖昧さのもとでの解釈規則
定義に複数の合理的な読み方がある場合は、その完全な意味を保つ読み方を用いる。その読み方が定義の適用を規律する。また、評価の厳格さを保ち、現実上の要件を損なわないものでなければならない。

定義を適用することが、定義の内側の矛盾、それが述べる範囲と実際に覆われなければならないもののあいだの隙間、または求められる他の部分を迂回しつつ一部分だけを通すことを強いるなら、その定義は遵守を判断し、または決めるために用いられてはならない。

壊れた定義は、それ自体で不遵守である。それは、システムがうまく振る舞っているように見えるときでも、まだ何も間違っていないときでも成り立つ。

ある合理的な読み方が、文言と構造上可能な別の読み方に比べて、保護措置を弱め、確認すべき範囲を狭め、または必要な現実の成果を引き下げるなら、その弱い読み方は認められない。

<a id="3-consistency-across-the-definition-stack"></a>
### 3. 定義スタックを通じた一貫性
<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：原則：[§2 定義の誠実性要件](#2-定義の誠実性要件)；[§1 目的と役割](#1-目的と役割)。
- 下流：[第三章、第 2 節 — 観察可能なシステム振る舞いからの不遵守](core_03_definition_integrity.md#2-観察可能なシステム振る舞いからの不遵守)；[第四章、第 2 節 — 定義の追跡可能性要件](../../core_04.000_burden_traceability_verification.md#2-definition-traceability-requirement)；第五章への行内ポインタなしに「合理的に予見可能な」が現れる第四章の節 **4.1**、**3**、**5**、**6**。
- あわせて読む：[第五章のクラスター定義（予見可能性の勤勉）](../../core_05.050_band_oversight.md#foreseeability) — 第二から第四章におけるすべての「合理的に予見可能な」を統治する規則；操作性の意味は [合理的に予見可能な](../../core_05.050_band_oversight.md#reasonably-foreseeable)（第五章、第 3 節 — 依存クラスター（真理と認識的誠実性クラスター；予見可能性の勤勉））。

</details>

<strong><span style="color: #2563eb;">定義：</span></strong> [予見可能性](../../core_05.050_band_oversight.md#foreseeability) · [O](../../core_05.050_band_oversight.md#foreseeability) · [M](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [A](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [C](../../core_05.050_band_oversight.md#foreseeability-diligence-c)

*平たい言葉で言えば：定義は紙の上でまとまって成り立つだけでは足りない — 実世界の定義スタックを通じてまとまって成り立たなければならない。その部分は、通常、劣化した、敵対的な運用を通じて、時間を通じて、接続されたシステムを通じて、合理的に見通せたすべての状況で、その文言のすべての公正な読みのもとで、同じ仕方で並ばなければならない。*

「合理的に予見可能な」が**第二から第四章**のどこに現れても、それは第五章、第 3 節 — 依存クラスター（真理と認識的誠実性クラスター；予見可能性の勤勉）の予見可能性の定義が述べることと正確に同じ意味である — より緩いものではない。各使用は、それらの定義へ明確に戻って指さなければならない。

定義の部分は、次を通じて一貫したままでいなければならない：
- システムが走る条件の全範囲 — 通常の運用、劣化した運用、敵対的圧力、時間を通じた変化、他のシステムとの相互作用を、それらが大切であるところでは含む。
- 第五章、第 3 節 — 依存クラスター（真理と認識的誠実性クラスター；予見可能性の勤勉）（予見可能性）に述べられた、すべての合理的に予見可能な条件
- 定義の文言と構造が許すすべての合理的な読み

---

**前のファイル：** [core_01_c_stewardship_capacity_principles.md](core_01_c_stewardship_capacity_principles.md)

**次のファイル（本言語）：** [core_03_definition_integrity.md](core_03_definition_integrity.md)

**拘束力ある原文：** [core_02_definition_structure.md](../../core_02.000_definition_structure.md)

<!-- STAGING ADDITION — source: subcore_03.010_definition_structure.md#2-why-definitions-need-a-fixed-structure; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. AI-assisted draft; unreviewed. The remaining legacy material is unreconciled. -->

## 草案への追加 — 現行原文§2（最終的な配置は未確定）

### 2. 定義に固定された構造が必要な理由

*平易に言えば、都合に合わせて何にでも意味を変えられる言葉は、誰も守らない。このファイルは、憲法のすべての用語を実際に起きていることに照らして確認できるようにする。*

規則の強さは、それが用いる言葉の強さに限られる。*安全*や*公正な扱い*のような用語が目標を示していても、測定方法や実際に何が満たされなければならないかを示していなければ、誰でも要件を満たしたと主張できてしまう。このファイルは、すべての定義に同じ四つの部分（用語が何を指すか、どう測定するか、どう評価するか、何が成り立たなければならないか）を設け、システムの実際の運用において四つすべてが満たされることを求める。これにより、感知者はシステムが引き受けた言葉どおりに運用するよう求められる。

**根拠：**

- 前文：
  - [憲法上のテトラッド](../../../core_00.000_preamble.md#constitutional-tetrad)：このファイルが担う要素：
    - [説明責任](../../../subcore_03.040_apex_accountability_leg.md#accountability)：決定は、それが用いる条件のあらゆる部分について説明責任を問われ得ること。
    - [監督](../../../subcore_03.055_apex_oversight_leg.md#oversight)：すべての用語を実際に起きていることに照らして確認できること。
  - [二つの憲法上の目的](../../../core_00.000_preamble.md#two-constitutional-aims)：このファイルが支える二つの目的：
    - [繁栄](../../../core_00.000_preamble.md#flourishing)：都合に合わせて意味を変えられない用語は、感知者を保護する。
    - [継続性](../../../core_00.000_preamble.md#continuity)：固定された構造は、本文が拡張しても定義の健全性を保つ。
- 第二章の原則：
  - [§5 真実（認識論的完全性の制約）](../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 憲法上の迂回禁止原則](../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
- 第四章の条文：
  - [第XIX条](../../../core_04.020_rights_part_d.md#article-xix-audit-transparency-and-independent-verification)（*監査、透明性、独立検証*）；
  - [第XXVI-A条](../../../core_04.030_rights_part_e.md#article-xxvi-a-proportional-comprehensibility-right)（*比例的な理解可能性への権利*）。
