<!-- Current-source integration draft; AI-assisted, unreviewed, not ready for synchronization.
Source: subcore_03.010_definition_structure.md SHA-256: 82b22b97f8ea0c20b7be38249887a3ef2328c9f313fd7c13705f9028f918fc89
Historical input: project/translation_drafts/2026-12-15/group_b_extracted/ja__subcore_03.010_definition_structure.md
Sections 1–4.1 carried forward pending comparison; §§4.2–4.4 and §5 prose updated. Navigation and trace require review.
-->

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

> このファイルは、[Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions) に付属する [subcore](../../../../subcore_03.080_band_integrative.md#subcore) ファイルであり、同章と同じ効力を持つ **Sentient Constitution** の一部です。番号付き `core_*` ファイルと他の subcore を一つの文書として読む場合に限り拘束力を持ちます。2026-11-20 までは独立した章でした。このファイルは **Subcore 3-A**、すなわち定義の構造と構成要素の整合（O/M/A/C）を扱います。**Subcore 3-B** — 定義の完全性、回避、非遵守 — は [`subcore_03.020_definition_integrity.md`](../../../../subcore_03.020_definition_integrity.md) にあります。章番号と相互参照は統合後の本文に合わせています。読み順、拘束文書と補助文書の区別、コーパスの版情報は [README.md](../../../../README.md) で管理します。
>
> **上流：** このファイルが付属する章である [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions)。
> **下流：** [Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance); [Subcore 3-C](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)。

</details>

<details>
<summary><strong><span style="color: #2563eb;">読者向け案内（非運用）：定義スタックと Subcore 3-A の位置</span></strong></summary>

> **Chapter Three とその subcore** は憲法上の定義スタックを構成し、**[CJS](../../../../corpus_joint_structure.md)** はそれを適用する運用上の定義を担います。
> - **Subcore 3-A（このファイル）** — O/M/A/C の定義構造と構成要素の整合：すべての定義は、**存在論（O）**（それが何であるか）、**評価義務に織り込まれた測定（M）登録簿**（どのように測定・評価すべきか）、および**遵守（C）**（何が満たされるべきか）を結びつけます（[§3 定義の構成要素と同時充足](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction); [§4 定義の完全性要件](../../../../subcore_03.010_definition_structure.md#4-definition-integrity-requirement)）。
> - **Subcore 3-B** — 定義の完全性、回避、非遵守（[Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)）。
> - **Subcore 3-C** — 立証責任、定義の追跡可能性、観察可能性、セキュリティ制約下の検証、検証へのアクセス可能性（[立証責任、追跡可能性、検証](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)）。
> - **第3章とサブコア3-Dから3-O** — 測定、評価、遵守に共通する語彙。各目的と脚に一つの頂点ファイル（[サブコア3-D](../../../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg)から3-I）、各帯域に一つのファイル（[サブコア3-K](../../../../subcore_03.070_band_accountability.md#subcore-3-k-accountability-definitions)から3-J）がある。読み順と地図は [Chapter Three compass](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map).
> - **CJS** — 実装横断の用語に関する運用上の定義（[CJS-3.105](../../../../corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-operational-cluster-library-odef) 運用クラスターライブラリー）。Chapter Three の正規の定義の所在を適用し、再定義してはなりません。**CS**、**CI**、**CF** の領域別分類体系とプロトコルにも同じ規則が適用されます。
>
> 追加の案内：
> - **反移設規則：** 定義の範囲を超える手続きの流れ、執行の仕組み、分類体系をこの章に取り込んではなりません。

</details>

<br>

Subcore 3-A は、**定義の構造と構成要素の整合**を担う憲法上の所在です。

<a id="1-purpose-role-and-scope"></a>
### 1. 目的、役割、範囲
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [Preamble §1 The Model](../../../../core_00.000_preamble.md#the-model);
  - [Chapter Two §1 Purpose, Role, and Scope](../../../../core_02.000_values_principles.md#1-purpose-role-and-scope) (2.000 §1) (*values and constraints this definition stack serves*);
  - [Chapter Two §14.2 Definitional Layer and Required Disciplines](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines) (2.030 §14.2) (*Chapter Three and its subcore govern the meaning, evaluation, and satisfaction conditions of every term*).
- Tetrad leg(s): **oversight**, **accountability** (definitions must be assessable and enforceable on observable behavior). Primary aim(s): **Flourishing** and **Continuity**. [material stake](../../../../core_00.000_preamble.md#material-stake) scaling applies chapter-wide.
- Downstream:
  - within this Subcore:
    - [§3.2 Measurement Components](#32-measurement-components-m--how-it-must-be-measured) and
    - [§3.3 Assessment Components](#33-assessment-components-a--how-it-must-be-assessed) (*Measurement (M) register interwoven with the assessment duty; O/M/A/C entry shape used by Chapter Three's definitions*);
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement);
  - in the rest of the definition stack:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Chapter Three Compass and Definition Map](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000).
- Read with:
  - [Chapter One — constitutional owner register](../../../../core_01.000_constitutional_map.md#6-principles-definitions-and-rights) and
  - [Authority Stack and Internal Hierarchy](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy);
  - [Constitutional Constraint](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) — later enforcement, governance, implementation, measurement, audit, and classification mechanics must comply.

</details>

**目的:** サブコア3-Aは、すべての憲法上の定義の構成方法を定める。定義は、用語が何であるか（O）、どう測定するか（M）と評価するか（A）、実際に何が成立すべきか（C）を述べなければならない。四つの部分は整合し、実際に稼働するシステム全体についてすべて満たされなければならない。

**役割:** 3-Aは定義体系の第一層である。後続の執行、統治、実装、測定、監査、分類の仕組みは、ここで定める[憲法上の制約](../../../../subcore_03.080_band_integrative.md#constitutional-constraint)に従う。第2章は価値と制約、3-Bは適用定義の不履行、3-Cは遵守の立証者と方法を定める。[第3章](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions)は定義の概観であり、完全な定義は3-Dから3-Oに、各目的と各脚の頂点ファイルおよび各帯のファイルとして収められる。[第3章のコンパス](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map)に一覧がある。

**範囲:** 本サブコアは四種類の構成要素、各役割と同時充足（第3節、3.1～3.4）、定義の完全性要件（第4節）、体系全体の整合性（第5節）を扱う。定義の不履行の判断は3-B、立証責任・追跡・検証は3-C、正式な定義自体は第3章が担う。

### 2. 定義に固定された構造が必要な理由

*平易に言えば：都合に合わせて何にでも意味を変えられる言葉は、誰も守りません。このファイルは、憲法のあらゆる用語を実際に起きていることに照らして確認できるようにします。*

規則の強さは、使われる言葉の強さに左右されます。*safety* や *fair treatment* のような用語が目標を示しても、どう測定するか、実際に何が真でなければならないかを示さなければ、誰でも自分は満たしていると主張できます。このファイルはすべての定義に同じ四つの部分（用語が何であるか、どう測定するか、どう評価するか、何が満たされるべきか）を持たせ、現実に稼働するシステムについて四つすべてを満たすよう求めます。これによって、sentient はシステムが引き受けた言葉に照らして責任を問えます。

**根拠：**

- Preamble：
  - [Constitutional Tetrad](../../../../core_00.000_preamble.md#constitutional-tetrad)：このファイルが担う脚：
    - [Accountability](../../../../subcore_03.040_apex_accountability_leg.md#accountability)：決定は、それが用いる条件の各部分について説明責任を負います；
    - [Oversight](../../../../subcore_03.055_apex_oversight_leg.md#oversight)：すべての用語を実際に起きていることに照らして確認できます；
  - [Two Constitutional Aims](../../../../core_00.000_preamble.md#two-constitutional-aims)：このファイルが支える二つの目的：
    - [Flourishing](../../../../core_00.000_preamble.md#flourishing)：都合に合わせて意味を変えられない用語は sentients を守ります；
    - [Continuity](../../../../core_00.000_preamble.md#continuity)：固定した構造は、本文が成長しても定義の堅牢さを保ちます；
- Chapter Two の原則：
  - [§5 Truth (Epistemic Integrity Constraint)](../../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 Constitutional No-Bypass Principle](../../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
  - [§14.2 定義の層と必要な規律](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines);
- Chapter Four の条項：
  - [Article XVIII](../../../../core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Audit, Transparency, and Independent Verification*);
  - [Article XX-A](../../../../core_04.030_rights_part_d.md#article-xx-a-proportional-comprehensibility-right) (*Proportional Comprehensibility Right*)。

<a id="3-definition-components-and-joint-satisfaction"></a>
### 3. 定義の構成要素と同時充足

*平易に言えば：あらゆる憲法上の定義は結びついた部分からできています。用語が何であるか（O）、どう測定・評価されるべきか（評価に織り込まれた測定登録簿、M/A）、実際に何が満たされるべきか（C）です。各部分は整合していなければなりません。一つを満たして別の部分を回避しても、充足したことにはなりません。執行、統治、測定の運用は後続の章で扱い、ここで定める内容に従わなければなりません。*

すべての憲法上の定義は、それぞれ一つの役割を持つ結びついた部分から構成しなければ**なりません**。

- **存在論（O）** — 用語が何を対象とするか。
- **測定（M）** — 各層でどの測定を適用するか。測定の割り当ては評価を適切な証拠へ導きますが、合否の結果は定めません。
- **評価（A）** — 用語をどのように評価するか。Subcore 3-D から 3-O の各定義項目では、**測定（M）**登録簿を**評価（A）**の構成要素に織り込みます。[§3.3 Assessment Components](#33-assessment-components-a--how-it-must-be-assessed) を参照。
- **遵守（C）** — 実際に何が真でなければならないか。

これらの部分は各定義の中で整合していなければ**なりません**。定義の範囲を超える執行、統治、実装、測定の運用、監査、分類の仕組みは後続の章で扱い、ここで定める [Constitutional Constraints](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) に従わなければ**なりません**。

適用される定義は、sentients、機械、場所にまたがるシステムを含め、実際に稼働するシステム全体について満たされなければ**なりません**。O、M、A、C は同じ評価範囲と同じ試験条件で同時に合格しなければ**なりません**。システムの一部を切り離す、対象範囲を狭める、別の部分を弱めることで一部だけを合格させても、充足したことにはなりません。

<a id="31-ontological-components-o--what-it-is"></a>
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

サブコア3-Dから3-Oの各定義項目は、この節で示す存在論的構成要素の形式でOの要件を満たさなければなりません。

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

サブコア3-Dから3-Oの各定義項目は、この節で示す測定構成要素の形式でMの要件を満たさなければなりません。

<a id="33-assessment-components-a--how-it-must-be-assessed"></a>

#### 3.3 評価構成要素（A）— どのように評価すべきか
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [Subcore 3-A opening](#subcore-3-a-definition-structure-and-component-requirements)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — A component role within O/M/A/C decomposition.
- Downstream: [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B); [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C) — exclusive enforcement pathway for evaluation requirements defined in Subcores 3-A and 3-B; [Subcore 3-C, section 7 — Compliance Evidence Standard](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C) — evidence sufficiency for that enforcement.
- Read with: [Chapter Three §3 Independent Definitions](../../../../core_03.000_definitions_home.md#3-independent-definitions) (3.000) — applicable definitions that govern assessment scope and conditions; assessment requirements apply consistently with every applicable Chapter Three definition within its admission scope.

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

サブコア3-Dから3-Oの各定義項目は、この節で示す評価構成要素の形式でAの要件を満たさなければなりません。

評価規則を適用するとき、判断は主張や書類だけではなく、十分な実証的証拠に基づかなければなりません。また、用語が適用されるあらゆる場面で同じ規則を適用しなければなりません。

<a id="34-compliance-components-c--what-must-be-true-in-practice"></a>
#### 3.4 遵守構成要素（C）— 実際に何が真でなければならないか

*平易に言えば：C の部分は「実際に何が満たされるべきか、いつこの用語への違反となるか」という一つの問いに答えます。システムの自己申告、書類、意図ではなく、観察できる行動と効果に基づいて、現実世界で満たすべき条件と違反を示します。*

遵守の部分（C）は、用語を満たすために現実世界で満たされなければならない条件を述べます。システム自身の主張、書類、表明された意図ではなく、観察可能な行動と効果に基づかなければなりません。

Chapter Three の個別用語定義では、C は **What must hold** という見出しの下に記載します。フィールドは次のとおりです。

- **Primary failure：** 主たる層で用語に違反するとき。例えば、主要な測定が空疎、追跡不能、またはシステムの実態と矛盾しているとき。
- **Secondary failure：** *(該当する場合)* 二次の層で用語に違反するとき。例えば、主たる確認は安定していても、依存システムの破綻や接続システムとの相互作用など、より広い要因が用語の目的を損なうとき。
- **Tertiary failure：** *(該当する場合)* 三次の層で用語に違反するとき。例えば、代理指標やメトリクスだけで十分と扱うとき、または判明している乖離を無視し、是正しないとき。

すべての定義が三つすべての違反層を記載するわけではありません。主たる違反だけを定める用語もあれば、層に応じた違反条件が必要なときに二次・三次の違反を加える用語もあります。

違反の層と測定の層は一対一で対応する必要はありません。定義は、その層の測定を定めずに二次または三次の違反を定めることができます。その違反は定義が明示する測定に基づいて評価され、測定層がないことによって違反の範囲が狭まることはありません。

すべての層で C の部分は次を満たさなければなりません。

- 観察可能で執行可能な結果を述べること。
- 定義を満たす時点と違反する時点を示すこと。
- ラベル、形式的分類、表明された目的だけではなく、実際の行動と効果に結びついていること。

意図的に C の部分へ入れないものがあります。

- 用語が何を対象とするか。これは O に記載します。
- 適用する測定や評価の進め方。これは M と A に記載します。

サブコア3-Dから3-Oの各定義項目は、この節で示す遵守構成要素の形式でCの要件を満たさなければなりません。

<a id="4-definition-integrity-requirement"></a>
### 4. 定義の完全性要件
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — O/M/A/C component structure and whole-system joint-satisfaction rule.
- Downstream:
  - within this Subcore:
    - [§4.4 Interpretation Rule under Ambiguity](#44-interpretation-rule-under-ambiguity);
    - [§5 Consistency across the Definition Stack](#5-consistency-across-the-definition-stack);
  - in Subcores 3-B and 3-C:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Subcore 3-C, section 7 — Compliance Evidence Standard](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C).
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — operative meaning for every “reasonably foreseeable” in Subcores 3-A to 3-C.

</details>

<br>

*平易に言えば：定義を正しく構築するだけでは不十分で、適用時にも完全性を保たなければなりません。定義を部分ごとに満たす、解釈で弱める、適用範囲を切り取るなどして攻略してはなりません。測定値を最適化する一方で、それが表す結果を悪化させることも含みます。文言に複数の読み方がある場合は、保護範囲全体を保つ読み方を選びます。*

<a id="41-core-integrity-conditions"></a>
#### 4.1 完全性の中核条件
適用時に、各定義は一体性を保たなければなりません。[§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) が求める結びついた部分は、次の条件を満たさなければなりません。

- 互いに整合していること。
- すべてを同時に満たすこと。一つか二つだけ満たしても不十分です。
- 同一のシステム、同一の条件で満たすこと。一つの部分を狭い範囲で合格させ、別の部分を別の範囲で合格させることはできません。

一つでも満たさなければ、その定義は満たされていません。

<a id="42-non-compliance-by-structural-or-applied-weakening"></a>
<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 定義を弱めれば、その定義は満たされない

本節は、定義をどのように構成し、読むかについての規則である。システムが実際に定義を満たさなかったか、またどのような回避のパターンを算入するかは、[サブコア3-B §3 定義の完全性と回避防止の制約](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints)および[§4 観察可能なシステム行動から判断する不遵守](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)が定める。

定義の構成、解釈、適用の仕方によって、一つの部分を満たしながら次のいずれかが可能になる場合、その定義は満たされていない。
- 別の部分を弱め、迂回し、またはそれと矛盾する
- システム全体の稼働時に、定義の完全な意味、評価、現実世界での要件を満たさない結果を生む
- 一部だけ、選ばれた事例だけ、または特定の条件下だけで合格させる。そうした合格は、定義が実際に要求する条件では成り立たない

<a id="43-construction-constraints"></a>
#### 4.3 定義の構成上の制約
定義は次のように記述しなければなりません。

- すべての部分（O、M、A、C）が、システムの実際の行動と実際の成果を反映する条件下でのみ同時に満たされること。
- 一般化、分割、評価範囲の縮小、または重要なシステム要素・相互作用・効果を除外する記述によって、一つの部分だけを満たせないこと。
- 測定は、それが捉えるべき結果に代わるものではない。
  - 実世界の結果から乖離する測定（[代理指標の乖離](../../../../subcore_03.085_band_oversight.md#proxy-divergence)参照）では定義を満たせない
  - 測定の選択によって、評価すべきことや実際に満たすべきことを狭めてはならない
- 明示されていない前提、隠れた依存関係、除外された条件によって、評価すべきことや実際に満たすべきことが変わったり弱められたりしないこと。


<a id="44-interpretation-rule-under-ambiguity"></a>
#### 4.4 曖昧さの下での解釈規則
定義に複数の合理的な読み方がある場合、第2章§14.3が求めるとおり、その意味を完全に保つ読み方を用いる。すなわち、[最大限の保護効果](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect)をもたらす読み方であり、[抽象的な厳格さ](../../../../subcore_03.080_band_integrative.md#abstract-strictness)による読み方ではない。その読み方が定義の適用を規律し、評価の厳密さと現実世界の要件を保たなければならない。
適用により次のいずれかが生じる定義には欠陥がある。
- 定義が自己矛盾する。
- 明示された範囲が実際に対象とすべき範囲に足りない。
- 必須の別の部分を省略したまま、一部分だけを満たす。
欠陥のある定義は、システムが正常に見え、まだ問題が起きていなくても、それ自体でこのサブコアに不適合である。
欠陥のある定義を適合の認定の根拠にしてはならない。定義の欠陥を評価の回避や延期の理由にしてもならない。正式な定義の置かれた箇所で修正されるまで、文言と目的が許す最大限の保護効果を持つ読み方と、他のすべての適用可能な定義に従って評価する。
文言と構造が許す別の合理的な読み方と比べ、保護を弱め、確認範囲を狭め、又は必要な現実の成果を引き下げる読み方は認められない。

<a id="5-consistency-across-the-definition-stack"></a>
### 5. 定義スタック全体の整合性
<!-- Trace and definition links use English labels pending localization. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction).
- Downstream: [Subcore 3-B, section 4 — Non-Compliance from Observable System Behavior](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B); [Subcore 3-C, section 4 — Definition Traceability Requirement](../../../../subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement) (S3-C); Subcore 3-C sections **4**, **3**, **5**, and **6** where “reasonably foreseeable” appears without an inline Chapter Three pointer.
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — the rule for every “reasonably foreseeable” in Subcores 3-A to 3-C. The term itself is defined at [Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) in Subcore 3-N.

</details>


<strong><span style="color: #2563eb;">定義:</span></strong> [Foreseeability](../../../../subcore_03.085_band_oversight.md#foreseeability) · [O](../../../../subcore_03.085_band_oversight.md#foreseeability) · [M](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*平たく言えば、定義は紙の上だけでなく、現実の定義体系全体で整合していなければなりません。通常時、機能が低下した時、敵対的な圧力がある時、時間の経過、他のシステムとの相互作用、合理的に予見できるすべての状況、文言のあらゆる合理的な解釈にわたり、各部分は同じように整合する必要があります。*

サブコア3-Aから3-Cのどこに「合理的に予見可能」とあっても、サブコア3-Nの[予見可能性と合理的に予見可能](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable)の定義（Def.O2 真実と認識上の整合性の一部）と同じ意味であり、緩めてはならない。各用例はその定義を明示的に参照する。
定義の各部分は、次のすべてにわたり一貫していなければなりません。
- 重要な場合に、通常運用、劣化した運用、敵対的圧力、時間による変化、他システムとの相互作用を含む全運用条件;
- すべての [合理的に予見可能な](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) 条件;
- 定義の文言と構造が許すあらゆる合理的な読み方.

---

**Previous file:** [core_03.000_definitions_home.md](../../../../core_03.000_definitions_home.md)

**Next file:** [subcore_03.020_definition_integrity.md](../../../../subcore_03.020_definition_integrity.md)
