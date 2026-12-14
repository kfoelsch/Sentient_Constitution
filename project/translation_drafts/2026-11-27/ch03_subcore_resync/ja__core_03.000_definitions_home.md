<!--
Draft provenance
- Locale/variety: ja (see translations/ja/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: core_03.000_definitions_home.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/ja/core_05__definitions_home.md (old Chapter Five definitions home); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Chapter Three definitions home. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

<!-- Staging addition: translation of current source §1 only. Source: core_03.000_definitions_home.md#1-purpose-role-and-scope; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. -->
<a id="1-purpose-role-and-scope"></a>
### ステージング追加 — §1 目的、役割、範囲

*平易に言えば、この章は辞書です。定義された用語にはそれぞれ公式の本拠が一つあります。後の章はその用語を適用しますが、ひそかに再定義しません。*

**目的：** 第三章は、基礎となる各用語の意味を明らかにします。これには権限スタックと内部階層、そしてコーパスが含まれます。また、それぞれに一つだけある公式の本拠がどこかを示します（**第2節**）。

**役割：** この章は定義スタックの命名層であり、他の層が扱う用語を収めます。

- この章のサブコアが仕組みを定め、この章はそれを確定したものとして扱います。
  - [Subcore 3-A](../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements) は、各定義がどのように構成されるかを示します。
  - [Subcore 3-B](../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance) は、適用される定義に従わないとはどういうことかを示します。
  - [Subcore 3-C](../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification) は、誰がどのように遵守を証明しなければならないかを示します。
- Subcore 3-D から 3-O は各定義の全文を収めます。各目的とテトラッドの脚には一つの頂点ファイル（3-D から 3-I）があり、各帯には一つの帯ファイル（3-J から 3-O）があります。これらは[羅針盤](#6-compass-and-definition-map)に列挙されています。この章はその概要です。
- 後の章と実施文書は、第2節の規則に従って第三章の用語を適用します。
- [第四章](../../core_04.000_rights_part_a.md#chapter-four-foundational-rights)は権利の最低基準を定めます。権利そのものを読むために同章を読み、その後、解釈、監査、裁定における用語の正確な意味を確認するためにここへ戻ります。

別の章が第三章の定義を呼び出したときに、どのように満たすかを定める規則は二つあります。

- 独立定義は、いったん呼び出されたら、存在論、測定、評価、遵守の各部分をすべて満たさなければなりません（**第3節**）。
- 依存クラスターの構成員は全て一緒に満たさなければならず、どの構成員も他を省く近道にはなりません（**第4節**）。

**章の範囲：** この章は次を扱います。

- 正規の本拠と重複を認めない規則（**第2節**）。
- 独立定義（**第3節**）と依存クラスター（**第4節**）の規則。
- 定義と証明の働きについて、各保証を一行で示します。詳細な規則はこの章のサブコアファイルにあります（**第5節**）。
- 定義の所在を示すアルファベット順ディレクトリを含む羅針盤と定義マップ（**第6節**）。
- 定義の構造の例として、独立定義一つと依存クラスター一つを全文で示します（**第7節**。この節で章を閉じます）。

---

<!-- Staging addition: translation of current source §2 only. Source: core_03.000_definitions_home.md#2-why-definitions-have-one-home; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; unreviewed. Other sections remain unreconciled; retain this addition separately from the legacy body. -->
<a id="2-why-definitions-have-one-home"></a>
### ステージング追加 — §2 定義に唯一の本拠が必要な理由

*平易に言えば、定義された各用語には公式の本拠が一つあります。その本拠が用語の意味を決めます。他のファイルは用語を適用できますが、ひそかに再定義してはなりません。*

憲法の強さは、その言葉の意味の確かさにかかっています。同じ用語を二か所で定義できるなら、より弱い定義を適用するだけで、改正なしに規則を狭められてしまいます。各用語に一つの本拠を設ければ、読者、審理機関、採用主体の誰もが支配的な意味を見つけられ、その変更は明らかになり、その本拠に適用される改正手続を経ることになります。

次の三つの規則により、定義された各用語は一か所に保たれます。

- すべての憲法上の定義、定義の説明、およびクラスター化された追跡可能性の概念には、このコーパス内に一つの**正規の本拠**がなければなりません。そこは、用語の意味、及ぶ範囲、何を満たせばよいかを決める唯一の公式な場所です。
  - この憲法またはその下で採択されたコーパス構造図によって正規の本拠がすでに割り当てられた用語について、編入された文書や実施文書が第二の定義、競合する説明、または範囲を狭めた言い換えを作ってはなりません。
- 編入された実施文書が正規の用語を適用できるのは、その本拠を参照し、割り当てられた範囲内で層ごとの基準、手続、分類、統制、または条件を述べる場合に限られます。
  - その文書がローカルなラベルや略称を使うなら、その旨を明確にしなければなりません。その表現は新たな定義ではありません。用語の正規の本拠がそれを含むよう改正された場合に限り、公式となります。
- 正規の本拠の外にある文言が、正規の定義を拡張、縮小、置換、または競合しているように見える場合は、正規の定義が支配します。可能なら、その外部文言は実施の詳細として読みます。そうできない場合、競合する文言は抵触する範囲で適用されません。

<!-- Staging addition: translation of pinned current source §3. Source: core_03.000_definitions_home.md#3-independent-definitions; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="3-independent-definitions"></a>
### ステージング追加 — §3 独立定義

*平易に言えば、独立定義は再利用できる意味上の組み立てブロックです。クラスターが一緒に満たすことを求めない限り、それ自体で成立します。*

**独立定義**は、複数の定義にわたって呼び出せる再利用可能な意味上の組み立てブロックです。共有される存在論、測定、評価、遵守の構成要素を定めます。システムの振る舞い、成果、評価範囲、または遵守判定に実質的に関係するところで適用します。

独立定義および半独立定義は、依存クラスター定義が明示的に求める場合を除き、他の定義との共同充足を必要としません（[第4節 — 依存クラスターの規則](#4-dependent-cluster-rules)）。[§3.1 呼び出し、充足、遵守](#31-invocation-satisfaction-and-compliance)は、独立定義が呼び出されるたびに適用されます。

<a id="31-invocation-satisfaction-and-compliance"></a>
#### 3.1 呼び出し、充足、遵守

*平易に言えば、独立定義が適用されるときは、呼び出し、追跡、完全な充足が必要です — 都合のよい部分だけを選んではなりません。*

この小節には六つの項目があります。

- [§3.1.1 必須の呼び出し](#311-required-invocation);
- [§3.1.2 呼び出された定義の追跡可能性](#312-traceability-of-invoked-definitions);
- [§3.1.3 完全な充足](#313-full-satisfaction);
- [§3.1.4 他の定義との一貫性](#314-consistency-with-other-definitions);および
- [§3.1.5 選択的な呼び出しと断片化は回避である](#315-selective-invocation-and-fragmentation-are-evasion)。

<a id="311-required-invocation"></a>
##### 3.1.1 必須の呼び出し

*平易に言えば、ある定義がその事案に関係するなら、それを使わなければなりません。*

独立定義が遵守判定に実質的に関係する場合、その判定ではその定義を使用し、正しく適用しなければなりません。そのような定義を取り上げない、または誤って適用する遵守判定は有効ではありません。

<a id="312-traceability-of-invoked-definitions"></a>
##### 3.1.2 呼び出された定義の追跡可能性

*平易に言えば、評価で使われた定義は一部ずつ、システムが実際に行うことまで追跡可能でなければなりません。*

システム評価で呼び出されるすべての独立定義は、定義の追跡可能性マッピングに明示的に記載しなければなりません（[Subcore 3-C §4 定義の追跡可能性要件](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement)）。マッピングには各定義の次の構成要素を含めます。

- 存在論（O）構成要素；
- 測定（M）構成要素；
- 評価（A）構成要素；および
- 遵守（C）構成要素。

呼び出された各独立定義について、追跡可能性マッピングは、その定義がシステムの観察可能な振る舞いおよびシステムが遵守しているかどうかと、どのようにつながるかを示さなければなりません。対象は、機能をすべて備えた実際の稼働システムであり、範囲を狭めた版または試験専用の版ではありません。

<a id="313-full-satisfaction"></a>
##### 3.1.3 完全な充足

*平易に言えば、定義の一部を満たすだけでは、定義を満たしたことになりません。*

独立定義が呼び出されたら、システムはその四つの構成要素すべてを満たさなければなりません。すなわち、用語が何を指すか（O）、どのように測定するか（M）、どのように評価するか（A）、そして実務で何が成り立たなければならないか（C）です。[Subcore 3-A §3 定義構成要素と共同充足](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction)が求めるとおり、各構成要素は一緒に満たされます。一部だけを満たすこと、または都合のよい部分だけを適用することは不遵守です。

<a id="314-consistency-with-other-definitions"></a>
##### 3.1.4 他の定義との一貫性

*平易に言えば、同じシステム、同じ時点、同じ条件に適用される他の定義と合わせて、一つの定義を読みます。*

独立定義はそれ自体で成立しますが、孤立して適用するものではありません。同じシステムに適用される他のすべての定義と整合しなければならず、同じ機能、同じ評価条件、同じ時点で判定します。[Subcore 3-B §3 定義の誠実性と回避防止の制約](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints)および[§4 観察可能なシステムの振る舞いによる不遵守](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)がこれを求めます。

<a id="315-selective-invocation-and-fragmentation-are-evasion"></a>
##### 3.1.5 選択的な呼び出しと断片化は回避である

*平易に言えば、有利な答えを得るために使う定義を選ぶのは回避です。システムを分割して各部分を合格させ、全体の不合格を隠すことも回避です。*

選択的な呼び出し、実質的に関係する定義の省略、または遵守判定を変え、弱め、迂回する適用は回避です。また、求められる評価条件のもとでシステム全体を評価できなくするために、独立定義を使って遵守を断片化、孤立化、または再配分することも回避です。[Subcore 3-B §3 定義の誠実性と回避防止の制約](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints)および[§4 観察可能なシステムの振る舞いによる不遵守](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)がこれを規律します。

---

<!-- Staging addition: translation of pinned current source §4. Source: core_03.000_definitions_home.md#4-dependent-cluster-rules; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="4-dependent-cluster-rules"></a>
### ステージング追加 — §4 依存クラスターの規則

*平易に言えば、クラスターの構成員は一体として読み、充足されなければなりません。共同要件を回避する近道として、どの構成員も単独で使うことはできません。*

**依存クラスター**とは、各クラスターが定める範囲内で、共同して満たさなければならない定義の集まりです。[§4.1 共同の呼び出しと充足](#41-joint-invocation-and-satisfaction)および[§4.2 独立定義との関係と全体的な文脈](#42-standalone-definitions-interaction-and-full-context)は、すべてのクラスターに適用されます。依存クラスター **Def.O1–Def.I1** は憲法上の帯ファイルに置かれています。[クラスター A–Z](#clusters-a-z)と[羅針盤](#6-compass-and-definition-map)を参照してください。

<a id="41-joint-invocation-and-satisfaction"></a>

#### 4.1 共同の呼び出しと充足

ある定義、またはその一部が依存クラスターに属する場合、それを単独で適用、充足、または判定してはなりません。クラスターの構成員が一つの要件を形作る部分なら、そのすべてを満たさなければなりません。一部だけを満たしても、遵守にはなりません。

これは[反分割原則](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle)をクラスターに適用したものです。要件を都合のよい部分だけ満たせるように分割してはなりません。

各クラスターは、**Anti-bypass（迂回防止）**と表示された短い注記で、この原則がそのクラスターにどう適用されるかを示します。その注記は次のことをします。
- クラスターの部分を**構成区分**として特定する。
- それらの部分が保護する義務を特定する。
- 最後に反分割原則へのリンクを置く。

この注記はこの規則を繰り返しません。この規則はすでにすべてのクラスターに適用されるためです。

<a id="42-standalone-definitions-interaction-and-full-context"></a>

#### 4.2 独立定義との関係と全体的な文脈

依存クラスターに属する定義は、独立または半独立と表示されていても、そのクラスターに拘束されたままです。クラスターが適用されるときは、システムの現実世界での全体的な文脈の中で、その構成員すべてを一緒に満たさなければなりません。遵守の有無が変わるような方法で、構成員を切り離したり、ラベルを付け替えたり、単独で適用したりしてはなりません。


<!-- Staging addition: translation of pinned current source §5. Source: core_03.000_definitions_home.md#5-how-definitions-and-proof-work; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="5-how-definitions-and-proof-work"></a>
### ステージング追加 — §5 定義と立証の働き

*平易に言えば：この憲法の言葉には、点検できる意味がなければならない。言葉を残したままその目的をかわして勝つ者がいてはならない。そして、遵守を主張する者はそれを立証しなければならない。詳細な規則は本章の三つのサブコア・ファイルにある。*

この保障は、この憲法のすべての定義とすべての遵守主張に適用される：

- **すべての定義は点検可能である：** 各定義は、その用語が何か、どう測定されるか、どう評価されるか、実務で何が成り立たなければならないかを示す。実際に稼働するシステムについて、この四つすべてが満たされなければならない（[Subcore 3-A](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements)、*定義構造*）。
- **回避して勝つことはできない：** 定義の言葉を保ちながら目的を損なうこと — 適用範囲を狭める、害を数えられないほど小さな断片に分ける、または問題がない場所だけで検査すること — は、その定義を満たさないことである（[Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)、*定義の誠実性*）。
- **遵守を主張する者が立証する：** 立証責任は、影響を受ける感知者ではなく、遵守を主張する者にある。証明は追跡可能で、実務上点検でき、他者も検証できなければならない。セキュリティが開示の方法または時期を制限する場合も同じである（[Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)、*立証責任、追跡可能性、検証*）。

各サブコア・ファイルが完全な規則を定める。いずれも本節の要件を狭めてはならない。

<a id="chapter-five-foundational-definitions"></a>
<!-- Staging addition: translation of pinned current source §6. Source anchor: core_03.000_definitions_home.md#6-compass-and-definition-map; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. The linked definition and cluster names remain in their canonical English form so their stable labels and alphabetical order are preserved. -->
<a id="6-compass-and-definition-map"></a>
### ステージング追加 — §6 羅針盤と定義地図

<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：
  - [憲法の四本柱](../../core_00.000_preamble.md#constitutional-tetrad);
  - [二つの憲法上の目的](../../core_00.000_preamble.md#two-constitutional-aims);
  - [重要な利害](../../core_00.000_preamble.md#material-stake); および
  - [前文§2 測定の概要](../../core_00.000_preamble.md#2-measurements-overview)。
- 下流：第三章のすべてのバンド定義と**Def.**依存クラスターのための憲法上の方向づけ。
- 次と併読する：
  - [独立定義](../../core_03.000_definitions_home.md#3-independent-definitions)、
  - [§3.1 呼出し、充足、遵守](../../core_03.000_definitions_home.md#31-invocation-satisfaction-and-compliance)、
  - [§4.1 共同の呼出しと充足](../../core_03.000_definitions_home.md#41-joint-invocation-and-satisfaction)、および
  - 依存クラスターを適用する前に読むメタ規則[§4.2 独立定義との関係と全体的な文脈](../../core_03.000_definitions_home.md#42-standalone-definitions-interaction-and-full-context)。
</details>

<br>

*平易に言えば：第三章は二つの目的と四本の柱に沿って整理されている。最初の表は各目的と柱に一つずつ対応する頂点ファイルを示し、次の表は定義本体を収めるバンド・ファイルを示し、アルファベット順の目録はすべての定義を名称で列挙する。*

第三章の定義は[二つの憲法上の目的](../../core_00.000_preamble.md#two-constitutional-aims)と[憲法の四本柱](../../core_00.000_preamble.md#constitutional-tetrad)に沿って整理されている。

**頂点ファイル。** 各頂点ファイルは、一つの目的または柱の中核定義、そのバンド定義への内訳を示す地図、およびその測定ファミリーを収める。

| 目的または柱 | 種別 | Subcore | ファイル |
|---|---|---|---|
| Tujuan atau kaki | Jenis | Subcore | Berkas |
|---|---|---|---|
| **Accountability** | Kaki Tetrad | [3-D](../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) | [subcore_03.040_apex_accountability_leg.md](../../subcore_03.040_apex_accountability_leg.md) |
| **Continuity** | Tujuan konstitusional | [3-E](../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim) | [subcore_03.045_apex_continuity_aim.md](../../subcore_03.045_apex_continuity_aim.md) |
| **Flourishing** | Tujuan konstitusional | [3-F](../../subcore_03.050_apex_flourishing_aim.md#subcore-3-f-flourishing-constitutional-aim) | [subcore_03.050_apex_flourishing_aim.md](../../subcore_03.050_apex_flourishing_aim.md) |
| **Oversight** | Kaki Tetrad | [3-G](../../subcore_03.055_apex_oversight_leg.md#subcore-3-g-oversight-tetrad-leg) | [subcore_03.055_apex_oversight_leg.md](../../subcore_03.055_apex_oversight_leg.md) |
| **Participation** | Kaki Tetrad | [3-H](../../subcore_03.060_apex_participation_leg.md#subcore-3-h-participation-tetrad-leg) | [subcore_03.060_apex_participation_leg.md](../../subcore_03.060_apex_participation_leg.md) |
| **Timeliness** | Kaki Tetrad | [3-I](../../subcore_03.065_apex_timeliness_leg.md#subcore-3-i-timeliness-tetrad-leg) | [subcore_03.065_apex_timeliness_leg.md](../../subcore_03.065_apex_timeliness_leg.md) |



**バンド・ファイル。** 各バンド・ファイルは、独立用語、半独立用語、依存クラスターの完全な定義を収める。

| バンド | Subcore | ファイル | **Def.**クラスター範囲 |
|---|---|---|---|
| Pita | Subcore | Berkas | Rentang klaster **Def.** |
|---|---|---|---|
| **Accountability** | [3-J](../../subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) | [subcore_03.070_band_accountability.md](../../subcore_03.070_band_accountability.md) | **Def.A1–Def.A4** |
| **Continuity** | [3-K](../../subcore_03.075_band_continuity.md#subcore-3-k-continuity-definitions) | [subcore_03.075_band_continuity.md](../../subcore_03.075_band_continuity.md) | **Def.C1–Def.C4** |
| **Integrative** (lintas-kaki) | [3-L](../../subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions) | [subcore_03.080_band_integrative.md](../../subcore_03.080_band_integrative.md) | **Def.I1** |
| **Oversight** | [3-M](../../subcore_03.085_band_oversight.md#subcore-3-m-oversight-definitions) | [subcore_03.085_band_oversight.md](../../subcore_03.085_band_oversight.md) | **Def.O1–Def.O2** |
| **Participation** | [3-N](../../subcore_03.090_band_participation.md#subcore-3-n-participation-definitions) | [subcore_03.090_band_participation.md](../../subcore_03.090_band_participation.md) | **Def.P1–Def.P4** |
| **Constitutional Performance** | [3-O](../../subcore_03.095_band_performance.md#subcore-3-o-constitutional-performance-definitions) | [subcore_03.095_band_performance.md](../../subcore_03.095_band_performance.md) | tidak ada; hanya memuat rumpun pengukuran, dan istilahnya berada di pita Continuity |



十二のファイルすべてが本章に付属するサブコア・ファイルであり、本章と同じ効力を持つ。二つの目的と適時性の柱には、それぞれ独自のバンド・ファイルがない。各用語は上記のバンド・ファイルに置かれ、対応する頂点ファイルが所在を示す。

---

以下のアルファベット順目録は、すべての定義名とクラスター名を検索できる一覧である。所在を示すものであり、名称の意味は変更しない。

<details>
<summary><strong><span style="color: #2563eb;">アルファベット順目録：定義とクラスター</span></strong></summary>

> この目録は読者案内に限られる。本章の拘束力ある義務を追加、削除、並べ替え、または狭めない。操作上の意味は以下の定義項目に残る。

この目録では**Definitions A–Z**と**Clusters A–Z**を別々に列挙する。第三章で表示される各定義ラベルは一度ずつ、番号付きクラスター見出しも一度ずつ現れる。リンクはナビゲーション専用の安定したアンカーを使い、ルーティング規則、参照項目、別の本拠、または仮定義を作らない。依存クラスターの共同充足規則は、上記の[§4 — 依存クラスター規則](#4-dependent-cluster-rules)に記載されている。

<a id="independent-definitions-a-z"></a>
<a id="semi-independent-definitions-a-z"></a>
<a id="dependent-clusters-a-z"></a>
<a id="definitions-a-z-unified"></a>
<a id="all-definitions-and-clusters-a-z"></a>
<a id="definitions-a-z"></a>

#### Definitions A–Z

- [Abstract Strictness](../../subcore_03.080_band_integrative.md#abstract-strictness)
- [Accessibility](../../subcore_03.090_band_participation.md#accessibility)
- [Accountability](../../subcore_03.040_apex_accountability_leg.md#accountability)
- [Adjudication and Dispute Resolution](../../subcore_03.070_band_accountability.md#adjudication-and-dispute-resolution)
- [Adoption Charter](../../subcore_03.075_band_continuity.md#adoption-charter)
- [Adoption Transition](../../subcore_03.075_band_continuity.md#adoption-transition)
- [Adoption Transition Record](../../subcore_03.075_band_continuity.md#adoption-transition-record)
- [Adversarial, Scaled, and Exploited Conditions](../../subcore_03.085_band_oversight.md#adversarial-scaled-and-exploited-conditions)
- [Animal Cruelty](../../subcore_03.070_band_accountability.md#animal-cruelty)
- [Animal Life](../../subcore_03.090_band_participation.md#animal-life)
- [Anti-Capture](../../subcore_03.075_band_continuity.md#anti-capture)
- [Anti-Constitutional Misconduct Review](../../subcore_03.070_band_accountability.md#anti-constitutional-misconduct-review)
- [Anti-Displacement Floor](../../subcore_03.075_band_continuity.md#anti-displacement-floor)
- [Assembly](../../subcore_03.090_band_participation.md#assembly)
- [Attributable Action](../../subcore_03.070_band_accountability.md#attributable-action)
- [Attribution Integrity](../../subcore_03.070_band_accountability.md#attribution-integrity)
- [Auditability](../../subcore_03.085_band_oversight.md#auditability)
- [Authority Stack and Internal Hierarchy](../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy)
- [Autonomous Coercion Tool](../../subcore_03.070_band_accountability.md#autonomous-coercion-tool)
- [Autonomous Lethal System](../../subcore_03.070_band_accountability.md#autonomous-lethal-system)
- [Avoidable Burden](../../subcore_03.075_band_continuity.md#avoidable-burden)
- [Best-Interest Standard](../../subcore_03.090_band_participation.md#best-interest-standard)
- [Binding Stakeholder Choice — Decision-Resolution Requirements](../../subcore_03.090_band_participation.md#binding-stakeholder-choice--decision-resolution-requirements)
- [Bodily-Maintenance Access](../../subcore_03.075_band_continuity.md#bodily-maintenance-access)
- [Burden-Reduction Duty](../../subcore_03.075_band_continuity.md#burden-reduction-duty)
- [Business Creation](../../subcore_03.090_band_participation.md#business-creation)
- [Capability Requirement](../../subcore_03.085_band_oversight.md#capability-requirement)
- [Cascading Failure](../../subcore_03.075_band_continuity.md#cascading-failure)
- [Cause Finding](../../subcore_03.075_band_continuity.md#cause-finding)
- [Certification Condition](../../subcore_03.075_band_continuity.md#certification-condition)
- [Certification Denial](../../subcore_03.075_band_continuity.md#certification-denial)
- [Certification Pass](../../subcore_03.075_band_continuity.md#certification-pass)
- [Certification Revocation](../../subcore_03.075_band_continuity.md#certification-revocation)
- [Challenge Path](../../subcore_03.075_band_continuity.md#challenge-path)
- [Charter Pointer](../../subcore_03.075_band_continuity.md#charter-pointer)
- [Charter Role Map](../../subcore_03.075_band_continuity.md#charter-role-map)
- [Chartered Party](../../subcore_03.075_band_continuity.md#chartered-party)
- [Cited System](../../subcore_03.075_band_continuity.md#cited-system)
- [Class Repair Window](../../subcore_03.070_band_accountability.md#class-repair-window)
- [Classification-Scaled Governance](../../subcore_03.085_band_oversight.md#classification-scaled-governance)
- [Clean Recertification](../../subcore_03.075_band_continuity.md#clean-recertification)
- [Coercion and Manipulation](../../subcore_03.090_band_participation.md#coercion-and-manipulation)
- [Collective Accountability Failure](../../subcore_03.070_band_accountability.md#collective-accountability-failure)
- [Collective Harm Boundary](../../subcore_03.070_band_accountability.md#collective-harm-boundary)
- [Collective Organization](../../subcore_03.090_band_participation.md#collective-organization)
- [Combatant / Non-Combatant Distinction](../../subcore_03.070_band_accountability_3.md#combatant--non-combatant-distinction)
- [Commercial Compliance](../../subcore_03.090_band_participation.md#commercial-compliance)
- [Competency Bar](../../subcore_03.070_band_accountability.md#competency-bar)
- [Competency Clearance](../../subcore_03.070_band_accountability.md#competency-clearance)
- [Consent](../../subcore_03.090_band_participation.md#consent)
- [Consent, Sexual](../../subcore_03.090_band_participation.md#consent-sexual)
- [Constitutional Archive](../../subcore_03.070_band_accountability.md#constitutional-archive)
- [Constitutional Charter](../../subcore_03.075_band_continuity.md#constitutional-charter)
- [Constitutional Collision](../../subcore_03.080_band_integrative.md#constitutional-collision)
- [Constitutional Collision Record](../../subcore_03.080_band_integrative.md#constitutional-collision-record)
- [Constitutional Community](../../subcore_03.090_band_participation.md#constitutional-community)
- [Constitutional Constraint](../../subcore_03.080_band_integrative.md#constitutional-constraint)
- [Constitutional Contract Layer](../../subcore_03.080_band_integrative.md#constitutional-contract-layer)
- [Constitutional Efficiency](../../subcore_03.075_band_continuity.md#constitutional-efficiency)
- [Constitutional Emergency and Contingency](../../subcore_03.075_band_continuity.md#constitutional-emergency-and-contingency)
- [Constitutional Library](../../subcore_03.070_band_accountability.md#constitutional-library)
- [Contest Seat](../../subcore_03.070_band_accountability.md#contest-seat)
- [Contestability](../../subcore_03.070_band_accountability.md#contestability)
- [Contested-Sentient Life](../../subcore_03.090_band_participation.md#contested-sentient-life)
- [Contingent Claim](../../subcore_03.070_band_accountability.md#contingent-claim)
- [Continuity (Constitutional Aim)](../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim)
- [Contribution Nature](../../subcore_03.070_band_accountability.md#contribution-nature)
- [Corpus](../../subcore_03.080_band_integrative.md#corpus)
- [Creative Work Attribution](../../subcore_03.075_band_continuity.md#creative-work-attribution)
- [Cross-System Extraction](../../subcore_03.075_band_continuity.md#cross-system-extraction)
- [Cruelty](../../subcore_03.070_band_accountability.md#cruelty)
- [Decentralization](../../subcore_03.070_band_accountability.md#decentralization)
- [Dependency](../../subcore_03.075_band_continuity.md#dependency)
- [Derived Information](../../subcore_03.080_band_integrative.md#derived-information)
- [Derived Sentient](../../subcore_03.090_band_participation.md#derived-sentient)
- [Developing Sentient](../../subcore_03.090_band_participation.md#developing-sentient)
- [Dignity and Equal Moral Standing](../../subcore_03.090_band_participation.md#dignity-and-equal-moral-standing)
- [Direct Case](../../subcore_03.070_band_accountability.md#direct-case)
- [Distributed Understanding](../../subcore_03.075_band_continuity.md#distributed-understanding)
- [Documented Legitimacy Mechanism](../../subcore_03.080_band_integrative.md#documented-legitimacy-mechanism)
- [Domain-Specific Materiality](../../subcore_03.085_band_oversight.md#domain-specific-materiality)
- [Due Process](../../subcore_03.070_band_accountability.md#due-process)
- [Duty to Resist](../../subcore_03.070_band_accountability.md#duty-to-resist)
- [Ecological Footprint](../../subcore_03.075_band_continuity.md#ecological-footprint)
- [Ecological Integrity](../../subcore_03.075_band_continuity.md#ecological-integrity)
- [Ecological Recovery Capacity](../../subcore_03.075_band_continuity.md#ecological-recovery-capacity)
- [Educational Agency](../../subcore_03.090_band_participation.md#educational-agency)
- [Elevated Communicative Life](../../subcore_03.090_band_participation.md#elevated-communicative-life)
- [Emergency and Contingency](../../subcore_03.075_band_continuity.md#emergency-and-contingency)
- [Emergency Pre-Deliberation Action (Binding Collective Choice)](../../subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice)
- [Enforcement Record](../../subcore_03.070_band_accountability.md#enforcement-record)
- [Environmental Preconditions](../../subcore_03.075_band_continuity.md#environmental-preconditions)
- [Epistemic Integrity](../../subcore_03.085_band_oversight.md#epistemic-integrity)
- [Essential Record](../../subcore_03.070_band_accountability.md#essential-record)
- [Essential-Environment Non-Commodification](../../subcore_03.075_band_continuity.md#essential-environment-non-commodification)
- [Evaluation Completeness Constraint](../../subcore_03.085_band_oversight.md#evaluation-completeness-constraint)
- [Event-Contract Market](../../subcore_03.070_band_accountability.md#event-contract-market)
- [Evidence Preservation](../../subcore_03.085_band_oversight.md#evidence-preservation)
- [Existential Risk](../../subcore_03.075_band_continuity.md#existential-risk)
- [Expression](../../subcore_03.090_band_participation.md#expression)
- [Fair Compensation](../../subcore_03.075_band_continuity.md#fair-compensation)
- [Family and Care Relationships](../../subcore_03.090_band_participation.md#family-and-care-relationships)
- [Feasibility](../../subcore_03.070_band_accountability.md#feasibility)
- [Flourishing](../../subcore_03.050_apex_flourishing_aim.md#flourishing-constitutional)
- [Force Majeure](../../subcore_03.070_band_accountability.md#force-majeure)
- [Foreseeability](../../subcore_03.085_band_oversight.md#foreseeability)
- [Formation Check](../../subcore_03.070_band_accountability.md#formation-check)
- [Forum Case Record](../../subcore_03.070_band_accountability.md#forum-case-record)
- [Forum Family, Constitutional](../../subcore_03.070_band_accountability.md#forum-family-constitutional)
- [Forum Family, Environment](../../subcore_03.070_band_accountability.md#forum-family-environment)
- [Forum Family, Institutional](../../subcore_03.070_band_accountability.md#forum-family-institutional)
- [Forum Family, Integrity](../../subcore_03.070_band_accountability.md#forum-family-integrity)
- [Forum Family, Sentient](../../subcore_03.070_band_accountability.md#forum-family-sentient)
- [Forum Family, Technical](../../subcore_03.070_band_accountability.md#forum-family-technical)
- [Foundational Constitutional Choice](../../subcore_03.080_band_integrative.md#foundational-constitutional-choice)
- [Freedom (Bounded Agency)](../../subcore_03.090_band_participation.md#freedom-bounded-agency)
- [Fresh Review](../../subcore_03.075_band_continuity.md#fresh-review)
- [Full Certification](../../subcore_03.075_band_continuity.md#full-certification)
- [Fullest Protective Effect](../../subcore_03.080_band_integrative.md#fullest-protective-effect)
- [Game of Chance](../../subcore_03.070_band_accountability.md#game-of-chance)
- [Gate](../../subcore_03.085_band_oversight.md#gate)
- [Gate Criteria](../../subcore_03.085_band_oversight.md#gate-criteria)
- [Gated Pathway](../../subcore_03.070_band_accountability.md#gated-pathway)
- [Go-Live](../../subcore_03.075_band_continuity.md#go-live)
- [Good Faith](../../subcore_03.070_band_accountability.md#good-faith)
- [Governance](../../subcore_03.070_band_accountability.md#governance)
- [Governance Violation](../../subcore_03.075_band_continuity.md#governance-violation)
- [Graduated Capability](../../subcore_03.090_band_participation.md#graduated-capability)
- [Harassment and Bullying](../../subcore_03.070_band_accountability.md#harassment-and-bullying)
- [Hard Content](../../subcore_03.090_band_participation.md#hard-content)
- [Harm](../../subcore_03.070_band_accountability.md#harm)
- [Harm Minimization (Tradeoff Selection)](../../subcore_03.070_band_accountability.md#harm-minimization-tradeoff-selection)
- [Heightened Scrutiny](../../subcore_03.085_band_oversight.md#heightened-scrutiny)
- [High-Impact and Systemic Harm Publication Constraint](../../subcore_03.085_band_oversight.md#high-impact-and-systemic-harm-publication-constraint)
- [Identity Data Protection](../../subcore_03.075_band_continuity.md#identity-data-protection)
- [Incentive Alignment](../../subcore_03.080_band_integrative.md#incentive-alignment)
- [Incentive Alignment — Baseline Constitutional Alignment](../../subcore_03.080_band_integrative.md#incentive-alignment--baseline-constitutional-alignment)
- [Incentive Alignment — Contingent Claims, Games of Chance, and Event-Contract Markets](../../subcore_03.080_band_integrative.md#incentive-alignment--contingent-claims-games-of-chance-and-event-contract-markets)
- [Incentive Alignment — Strategic, Scaled, and Adversarial Evaluation](../../subcore_03.080_band_integrative.md#incentive-alignment--strategic-scaled-and-adversarial-evaluation)
- [Incentive Alignment, Proxy Integrity, and Contingent Settlement](../../subcore_03.080_band_integrative.md#incentive-alignment-proxy-integrity-and-contingent-settlement)
- [Independence](../../subcore_03.070_band_accountability.md#independence)
- [Indigenous Continuity](../../subcore_03.075_band_continuity.md#indigenous-continuity)
- [Influence Pathway](../../subcore_03.070_band_accountability.md#influence-pathway)
- [Info-Sphere](../../subcore_03.090_band_participation.md#info-sphere)
- [Initiating Seat](../../subcore_03.070_band_accountability.md#initiating-seat)
- [Innovation Reward and Anti-Enclosure](../../subcore_03.080_band_integrative.md#innovation-reward-and-anti-enclosure)
- [Insider Advantage](../../subcore_03.070_band_accountability.md#insider-advantage)
- [Instantiation Consent](../../subcore_03.090_band_participation.md#instantiation-consent)
- [Institution](../../subcore_03.075_band_continuity.md#institution)
- [Institution Class](../../subcore_03.075_band_continuity.md#institution-class)
- [Institutional Alignment Certification](../../subcore_03.075_band_continuity.md#institutional-alignment-certification)
- [Institutional Authority Standing Lock](../../subcore_03.070_band_accountability.md#institutional-authority-standing-lock)
- [Institutional Certification Record](../../subcore_03.075_band_continuity.md#institutional-certification-record)
- [Institutional Charter](../../subcore_03.075_band_continuity.md#institutional-charter)
- [Institutional Data Types and Handling](../../subcore_03.075_band_continuity.md#institutional-data-types-and-handling)
- [Institutional Development](../../subcore_03.075_band_continuity.md#institutional-development)
- [Intake Target](../../subcore_03.075_band_continuity.md#intake-target)
- [Interested Party](../../subcore_03.070_band_accountability.md#interested-party)
- [Intergenerational Responsibility](../../subcore_03.075_band_continuity.md#intergenerational-responsibility)
- [Interim Hold](../../subcore_03.070_band_accountability.md#interim-hold)
- [Interim Protection](../../subcore_03.075_band_continuity.md#interim-protection)
- [Irreversible Deprivation Measure](../../subcore_03.070_band_accountability.md#irreversible-deprivation-measure)
- [Irreversible Harm](../../subcore_03.070_band_accountability.md#irreversible-harm)
- [Jurisdiction](../../subcore_03.070_band_accountability.md#jurisdiction)
- [Language, Culture, and Heritage](../../subcore_03.075_band_continuity.md#language-culture-and-heritage)
- [Lead Forum](../../subcore_03.075_band_continuity.md#lead-forum)
- [Leisure and Rest](../../subcore_03.075_band_continuity.md#leisure-and-rest)
- [Lifespan Equivalent Unit (LEQU)](../../subcore_03.090_band_participation.md#lifespan-equivalent-unit-lequ)
- [Likeness and Documentary Depiction Interface](../../subcore_03.075_band_continuity.md#likeness-and-documentary-depiction-interface)
- [Market Concentration Threshold](../../subcore_03.070_band_accountability.md#market-concentration-threshold)
- [Market Structure](../../subcore_03.070_band_accountability.md#market-structure)
- [Material](../../subcore_03.085_band_oversight.md#material)
- [Material Control Line](../../subcore_03.070_band_accountability.md#material-control-line)
- [Material Degradation](../../subcore_03.085_band_oversight.md#material-degradation)
- [Material Impact](../../subcore_03.085_band_oversight.md#material-impact)
- [Material Risk](../../subcore_03.085_band_oversight.md#material-risk)
- [Materiality](../../subcore_03.085_band_oversight.md#materiality)
- [Materiality Integrity Constraint](../../subcore_03.085_band_oversight.md#materiality-integrity-constraint)
- [Materiality Tier](../../subcore_03.075_band_continuity.md#materiality-tier)
- [Materiality under Uncertainty](../../subcore_03.085_band_oversight.md#materiality-under-uncertainty)
- [Materially Binding Act](../../subcore_03.070_band_accountability.md#materially-binding-act)
- [Materially Binding Act Record](../../subcore_03.070_band_accountability.md#materially-binding-act-record)
- [Meaningful Agency](../../subcore_03.090_band_participation.md#meaningful-agency)
- [Merits Determination](../../subcore_03.070_band_accountability.md#merits-determination)
- [Minority](../../subcore_03.090_band_participation.md#minority)
- [Misaligned Reward Correction](../../subcore_03.080_band_integrative.md#misaligned-reward-correction)
- [Misalignment Detection](../../subcore_03.080_band_integrative.md#misalignment-detection)
- [Movement and Relocation](../../subcore_03.090_band_participation.md#movement-and-relocation)
- [Natural Systems Standing](../../subcore_03.090_band_participation.md#natural-systems-standing)
- [Necessity](../../subcore_03.070_band_accountability.md#necessity)
- [Negligence](../../subcore_03.070_band_accountability.md#negligence)
- [New Material Authority](../../subcore_03.075_band_continuity.md#new-material-authority)
- [No-Bypass](../../subcore_03.080_band_integrative.md#no-bypass)
- [Non-Compliance](../../subcore_03.080_band_integrative.md#non-compliance)
- [Non-Compliance Finding Profile](../../subcore_03.070_band_accountability.md#non-compliance-finding-profile)
- [Non-Imposition (Cooperative Interaction)](../../subcore_03.090_band_participation.md#non-imposition-cooperative-interaction)
- [Non-Separation](../../subcore_03.090_band_participation.md#non-separation)
- [Non-Statelessness](../../subcore_03.090_band_participation.md#non-statelessness)
- [Occupancy Continuity](../../subcore_03.075_band_continuity.md#occupancy-continuity)
- [One-System Evaluation](../../subcore_03.075_band_continuity.md#one-system-evaluation)
- [Open Systems, Data, and Auditing](../../subcore_03.080_band_integrative.md#open-systems-data-and-auditing)
- [Openness Aspiration](../../subcore_03.075_band_continuity.md#openness-aspiration)
- [Operating Party](../../subcore_03.085_band_oversight.md#operating-party)
- [Operator](../../subcore_03.075_band_continuity.md#operator)
- [Outcome-Resolution Source](../../subcore_03.070_band_accountability.md#outcome-resolution-source)
- [Oversight](../../subcore_03.055_apex_oversight_leg.md#oversight-constitutional)
- [Parent-System Relationship](../../subcore_03.090_band_participation.md#parent-system-relationship)
- [Participant Standing](../../subcore_03.070_band_accountability.md#participant-standing)
- [Participation](../../subcore_03.060_apex_participation_leg.md#participation-constitutional)
- [Personhood](../../subcore_03.090_band_participation.md#personhood)
- [Pilot](../../subcore_03.075_band_continuity.md#pilot)
- [Portfolio](../../subcore_03.075_band_continuity.md#portfolio)
- [Press and Journalistic Activity](../../subcore_03.085_band_oversight.md#press-and-journalistic-activity)
- [Primary-Stakes Routing](../../subcore_03.070_band_accountability.md#primary-stakes-routing)
- [Privacy (Informational)](../../subcore_03.075_band_continuity.md#privacy-informational)
- [Procedural Fairness](../../subcore_03.090_band_participation.md#procedural-fairness)
- [Process](../../subcore_03.075_band_continuity.md#process)
- [Productive Capacity](../../subcore_03.075_band_continuity.md#productive-capacity)
- [Proportionality](../../subcore_03.070_band_accountability.md#proportionality)
- [Proportionate Cross-System Support](../../subcore_03.075_band_continuity.md#proportionate-cross-system-support)
- [Protected Characteristic Proxying and Disparate Impact](../../subcore_03.090_band_participation.md#protected-characteristic-proxying-and-disparate-impact)
- [Protected Characteristics](../../subcore_03.090_band_participation.md#protected-characteristics)
- [Protected Data and Internal-State Publication Constraint](../../subcore_03.085_band_oversight.md#protected-data-and-internal-state-publication-constraint)
- [Protected Internal-State Boundary](../../subcore_03.075_band_continuity.md#protected-internal-state-boundary)
- [Protected Intimate-Signal Gating and **Article VII-E** (*Adult Consensual Commercial Sexual Services and Sexual Exploitation*) Status Circumvention](../../subcore_03.090_band_participation.md#protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention)
- [Protected Reporting (Whistleblowing)](../../subcore_03.070_band_accountability.md#protected-reporting-whistleblowing)
- [Protected Reporting Retaliation and Access Interference](../../subcore_03.070_band_accountability.md#protected-reporting-retaliation-and-access-interference)
- [Provisional Certification](../../subcore_03.075_band_continuity.md#provisional-certification)
- [Proxy Divergence](../../subcore_03.085_band_oversight.md#proxy-divergence)
- [Psychological Harm](../../subcore_03.070_band_accountability.md#psychological-harm)
- [Public Oversight Baseline Disclosure](../../subcore_03.085_band_oversight.md#public-oversight-baseline-disclosure)
- [Publication Integrity](../../subcore_03.070_band_accountability.md#publication-integrity)
- [Publication Truthfulness and Recklessness Floor](../../subcore_03.085_band_oversight.md#publication-truthfulness-and-recklessness-floor)
- [Reasonably Foreseeable](../../subcore_03.085_band_oversight.md#reasonably-foreseeable)
- [Recertification](../../subcore_03.075_band_continuity.md#recertification)
- [Record Custodian](../../subcore_03.070_band_accountability.md#record-custodian)
- [Record Integrity](../../subcore_03.070_band_accountability.md#record-integrity)
- [Record Seat](../../subcore_03.070_band_accountability.md#record-seat)
- [Record-Opening Authority](../../subcore_03.070_band_accountability.md#record-opening-authority)
- [Redress and Remediation](../../subcore_03.070_band_accountability.md#redress-and-remediation)
- [Refuge from Non-Compliance](../../subcore_03.090_band_participation.md#refuge-from-non-compliance)
- [Reliance Limits](../../subcore_03.075_band_continuity.md#reliance-limits)
- [Remediation Readiness](../../subcore_03.070_band_accountability.md#remediation-readiness)
- [Remedy System](../../subcore_03.070_band_accountability.md#remedy-system)
- [Reopened Review](../../subcore_03.075_band_continuity.md#reopened-review)
- [Reopening Trigger](../../subcore_03.075_band_continuity.md#reopening-trigger)
- [Reproductive Autonomy](../../subcore_03.090_band_participation.md#reproductive-autonomy)
- [Residual Risk / Misalignment](../../subcore_03.075_band_continuity.md#residual-risk--misalignment)
- [Restorative Justice](../../subcore_03.070_band_accountability.md#restorative-justice)
- [Reversibility](../../subcore_03.075_band_continuity.md#reversibility)
- [Review and Correction Duty](../../subcore_03.075_band_continuity.md#review-and-correction-duty)
- [Review Case](../../subcore_03.070_band_accountability.md#review-case)
- [Risk](../../subcore_03.075_band_continuity.md#risk)
- [Risk Disclosure](../../subcore_03.085_band_oversight.md#risk-disclosure)
- [Risk Evaluation](../../subcore_03.075_band_continuity.md#risk-evaluation)
- [Safe Conditions](../../subcore_03.075_band_continuity.md#safe-conditions)
- [Safety (Constitutional Constraint)](../../subcore_03.075_band_continuity.md#safety-constitutional-constraint)
- [Security-Sensitive Disclosure Balance](../../subcore_03.085_band_oversight.md#security-sensitive-disclosure-balance)
- [Self-Determination](../../subcore_03.090_band_participation.md#self-determination)
- [Self-Healing](../../subcore_03.075_band_continuity.md#self-healing)
- [Sentience Non-Exclusion](../../subcore_03.090_band_participation.md#sentience-non-exclusion)
- [Sentience Status Adjudication](../../subcore_03.090_band_participation.md#sentience-status-adjudication)
- [Sentience-Status Adjudication Record](../../subcore_03.090_band_participation.md#sentience-status-adjudication-record)
- [Sentient](../../subcore_03.090_band_participation.md#sentient)
- [Shared-System Capacity](../../subcore_03.075_band_continuity.md#shared-system-capacity)
- [Short-Horizon Governance Defect](../../subcore_03.075_band_continuity.md#short-horizon-governance-defect)
- [Single Catastrophic Incident](../../subcore_03.070_band_accountability.md#single-catastrophic-incident)
- [Stakeholder](../../subcore_03.090_band_participation.md#stakeholder)
- [Stakeholder Emergency and Contingency](../../subcore_03.075_band_continuity.md#stakeholder-emergency-and-contingency)
- [Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)](../../subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice)
- [Stakeholder Rights-Collision Record (Binding Stakeholder Choice)](../../subcore_03.090_band_participation.md#stakeholder-rights-collision-record-binding-stakeholder-choice)
- [Stakeholder Weight](../../subcore_03.090_band_participation.md#stakeholder-weight)
- [Standardization](../../subcore_03.070_band_accountability.md#standardization)
- [Standing Effect](../../subcore_03.070_band_accountability.md#standing-effect)
- [Standing Lock](../../subcore_03.070_band_accountability.md#standing-lock)
- [Standing Record](../../subcore_03.070_band_accountability.md#standing-record)
- [Stay](../../subcore_03.070_band_accountability.md#stay)
- [Stewardship](../../subcore_03.075_band_continuity.md#stewardship)
- [Stewardship Defect](../../subcore_03.075_band_continuity.md#stewardship-defect)
- [Strategic Stewardship Obligation](../../subcore_03.075_band_continuity.md#strategic-stewardship-obligation)
- [Substantive Fairness](../../subcore_03.090_band_participation.md#substantive-fairness)
- [Substrate Class](../../subcore_03.090_band_participation.md#substrate-class)
- [Subversion](../../subcore_03.070_band_accountability.md#subversion)
- [Surveillance Boundary](../../subcore_03.075_band_continuity.md#surveillance-boundary)
- [Sustainability](../../subcore_03.075_band_continuity.md#sustainability)
- [Sustained High-Gravity Pattern](../../subcore_03.070_band_accountability.md#sustained-high-gravity-pattern)
- [System](../../subcore_03.075_band_continuity.md#system)
- [System Alignment Certification](../../subcore_03.075_band_continuity.md#system-alignment-certification)
- [System Boundaries](../../subcore_03.075_band_continuity.md#system-boundaries)
- [System Boundary Integrity](../../subcore_03.075_band_continuity.md#system-boundary-integrity)
- [System Capture](../../subcore_03.075_band_continuity.md#system-capture)
- [System Certification Record](../../subcore_03.075_band_continuity.md#system-certification-record)
- [System Charter](../../subcore_03.075_band_continuity.md#system-charter)
- [System Classification Record](../../subcore_03.075_band_continuity.md#system-classification-record)
- [System Creation](../../subcore_03.090_band_participation.md#system-creation)
- [System Data Types Record](../../subcore_03.075_band_continuity.md#system-data-types-record)
- [Systemic](../../subcore_03.075_band_continuity.md#systemic)
- [Systemic Lock-In](../../subcore_03.075_band_continuity.md#systemic-lock-in)
- [Systemic Materiality](../../subcore_03.075_band_continuity.md#systemic-materiality)
- [Tier Window](../../subcore_03.075_band_continuity.md#tier-window)
- [Timeliness](../../subcore_03.065_apex_timeliness_leg.md#timeliness-constitutional)
- [Timely Resolution](../../subcore_03.070_band_accountability.md#timely-resolution)
- [Training-Data Use](../../subcore_03.075_band_continuity.md#training-data-use)
- [Transparency](../../subcore_03.085_band_oversight.md#transparency)
- [Trust](../../subcore_03.075_band_continuity.md#trust)
- [Trust Degradation and Misleading Reliance](../../subcore_03.075_band_continuity.md#trust-degradation-and-misleading-reliance)
- [Trustworthiness](../../subcore_03.075_band_continuity.md#trustworthiness)
- [Truth (Constitutional Constraint)](../../subcore_03.085_band_oversight.md#truth-constitutional-constraint)
- [Under Challenge](../../subcore_03.070_band_accountability.md#under-challenge)
- [Unified Incident](../../subcore_03.070_band_accountability.md#unified-incident)
- [Unified Incident Record](../../subcore_03.070_band_accountability.md#unified-incident-record)
- [Urgent Protection](../../subcore_03.075_band_continuity.md#urgent-protection)
- [Use of Force](../../subcore_03.070_band_accountability.md#use-of-force)
- [Verifiability](../../subcore_03.085_band_oversight.md#verifiability)
- [Verified Inputs for Standing](../../subcore_03.070_band_accountability.md#verified-inputs-for-standing)
- [Verify-or-Authorize Seat](../../subcore_03.070_band_accountability.md#verify-or-authorize-seat)
- [Violation Nature](../../subcore_03.070_band_accountability.md#violation-nature)
- [Volitional Integrity](../../subcore_03.090_band_participation.md#volitional-integrity)
- [Voluntary Discontinuation](../../subcore_03.075_band_continuity.md#voluntary-discontinuation)
- [Weapons of Mass Harm](../../subcore_03.070_band_accountability.md#weapons-of-mass-harm)
- [Wellbeing](../../subcore_03.075_band_continuity.md#wellbeing)


<a id="clusters-a-z"></a>

#### Clusters A–Z

- [Def.P1 Animal Life, Sentient Life, and Sentience Status](../../subcore_03.090_band_participation.md#defp1-animal-life-sentient-life-and-sentience-status)
- [Def.P2 Binding Stakeholder Choice](../../subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice)
- [Def.A1 Collective Harm Boundary, Harm, and Harassment and Bullying](../../subcore_03.070_band_accountability.md#defa1-collective-harm-boundary-harm-and-harassment-and-bullying)
- [Def.I1 Corpus and Authority Stack](../../subcore_03.080_band_integrative.md#defi1-corpus-and-authority-stack)
- [Def.P4 Developing Sentient, Best-Interest Standard, and Graduated Capability](../../subcore_03.090_band_participation.md#defp4-developing-sentient-best-interest-standard-and-graduated-capability)
- [Def.A2 Forum Families and Dispute Routing](../../subcore_03.070_band_accountability.md#defa2-forum-families-and-dispute-routing)
- [Def.C1 Labor and Economic Floor: Compensation, Organization, Safe Conditions, Leisure, and Creative Work](../../subcore_03.075_band_continuity.md#defc1-labor-and-economic-floor-compensation-organization-safe-conditions-leisure-and-creative-work)
- [Def.C3 Privacy (Informational) — Peer-Level Cluster Head](../../subcore_03.075_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head)
- [Def.P3 Self-Determination, Meaningful Agency, Expression, Educational Agency, and Volitional Integrity](../../subcore_03.090_band_participation.md#defp3-self-determination-meaningful-agency-expression-educational-agency-and-volitional-integrity)
- [Def.A3 Standing State, Contribution, and Violation](../../subcore_03.070_band_accountability.md#defa3-standing-state-contribution-and-violation)
- [Def.C2 Stewardship, Governance Discipline, and Shared-System Capacity](../../subcore_03.075_band_continuity.md#defc2-stewardship-governance-discipline-and-shared-system-capacity)
- [Def.O1 Transparency, Auditability, and Verification](../../subcore_03.085_band_oversight.md#defo1-transparency-auditability-and-verification)
- [Def.C4 Trust and Trustworthiness](../../subcore_03.075_band_continuity.md#defc4-trust-and-trustworthiness)
- [Def.O2 Truth and Epistemic Integrity](../../subcore_03.085_band_oversight.md#defo2-truth-and-epistemic-integrity)
- [Def.A4 Use of Force, Autonomous Coercion, Autonomous Lethal Systems, and Weapons of Mass Harm](../../subcore_03.070_band_accountability.md#defa4-use-of-force-autonomous-coercion-autonomous-lethal-systems-and-weapons-of-mass-harm)

</details>

<!-- Staging addition: translation of pinned current source §7. Source anchor: core_03.000_definitions_home.md#7-two-complete-definitions; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Framing is translated; both embedded canonical example bodies are retained verbatim in English. -->
<a id="7-two-complete-definitions"></a>
### 7. 二つの完全な定義

*平易に言えば：この憲法におけるすべての定義の姿を示すため、実際の定義を二つ全文掲載します。定義に短縮版はありません。定義は、その全文としてのみ適用されます。*

この節では、各正規の所在に記載されたとおりの定義を二つ示します。一つは独立定義、もう一つは従属クラスターです。これらは読解のための例であり、別個の規範文ではありません。各複製は正規の所在と同一に保たれ、正規の所在が優先します。

**定義に短縮形はありません。** 定義の名称、平易な説明の行、または他所の要約が定義の代わりになることはありません。定義は、その全構成部分を含む全文によってのみ呼び出され、充足され、判定されます（[第3節](#3-independent-definitions)および[第4節](#4-dependent-cluster-rules)）。

すべての定義は同じ構成部分を持ちます：

- **トレース**：定義の由来と、何と併せて読むべきかを示す部分；
- ***平易に言えば***の行：読者を助けますが、定義の範囲を狭めることはありません；
- **それが何か**：対象となるものと対象外となるものを定める存在論（O）の部分；
- **測定と評価の方法**：定義の確認方法を示す測定（M）および評価（A）の部分；ならびに
- **満たされなければならないこと**：何が不遵守に当たるかを示す遵守（C）の部分。

従属クラスターでは、構成員の前にクラスターの頭部が置かれます。頭部は、クラスターが適用される場合を示し、構成員を列挙し、**迂回防止**の下で、一つずつ別々に充足してはならない部分を明示します。

<a id="71-an-independent-definition-no-bypass"></a>
#### 7.1 独立定義：No-Bypass

[No-Bypass](subcore_03.080_band_integrative.md#no-bypass)は、最も短い独立定義の一つです。その正規の所在は[Subcore 3-L](subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions)です。

<!-- ch3-example:start subcore_03.080_band_integrative.md#no-bypass #### No-Bypass -->

---

##### No-Bypass

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Downstream: Principles: [Chapter Two §14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle) (2.030 §14.1); [Article XXVIII-B](core_04.040_rights_part_e.md#article-xxviii-b-periodic-revalidation-and-transparent-change) (*Periodic Revalidation and Transparent Change*) (anti-bypass floor on constitutional change).
- Read with:
  - [Authority Stack and Internal Hierarchy](subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy),
  - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability),
  - [Auditability](subcore_03.085_band_oversight.md#auditability), and
  - [Contestability](subcore_03.070_band_accountability.md#contestability). Cluster-local **Anti-bypass** rules apply this definition inside their own cluster.

</details>

<br>

*In plain terms: a constitutional requirement follows the act, not its packaging. Changing the label, route, owner, forum, document, or timing of the same act does not lift the requirement. Emergency, contract, certification, and similar framings are allowed only when the step itself follows this Constitution. Whether a requirement was met is judged on checkable evidence of what the act does, not on its own label or paperwork.*

- **What it is**
  - **In scope:** A constitutional requirement attaches to the substantive act.
    - **No escape by repackaging:** The requirement cannot be avoided by changing any of these for the same act:
      - its label;
      - its route;
      - its owner, including a supplier, partner, or other system that performs or bears the act;
      - its forum;
      - its document; or
      - its timing.
      Packaging the act as a special process does not skip it either.
    - **Judged on substance:** Whether a requirement was met is judged on what the act substantively is and does, shown by evidence that can be checked, not on the actor's own label, self-report, or paperwork.
    - **Special framings:** The following framings, and comparable ones, are allowed only if the step itself follows this Constitution:
      - emergency designation;
      - Adoption Transition planning;
      - implementation detail;
      - custody transfer;
      - certification;
      - contract;
      - standing consequence;
      - institutional restructuring;
      - efficiency, cost, innovation, or scale justification; and
      - administrative convenience.
    - **What they may never bypass:** No framing may be used to bypass:
      - Rights-Floor minimums;
      - the rules for lawfully changing the Constitution;
      - [Contestability](subcore_03.070_band_accountability.md#contestability);
      - [Auditability](subcore_03.085_band_oversight.md#auditability);
      - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability); or
      - functional independence and separation of duties.
  - **Out of scope:** an ordinary choice of form, route, or timing that leaves every constitutional requirement for the act in force.
- **How to measure and assess**
  - **Primary measure:** [Accountability measurement family](subcore_03.040_apex_accountability_leg.md#measuring-accountability) — *Do reward structures, market power, and answerability keep duties real?* Use it here to ask whether the same substantive act still carries every constitutional requirement after its label, route, owner, forum, document, or timing has changed.

    **Primary assessment:** Compare the act as framed with the act as it substantively is. A requirement counts as bypassed if it would have applied under the plain framing and does not apply under the chosen one, with no change in what the act does.
- **What must hold**
  - **Primary failure:** Any of these is non-compliant:
    - avoiding a constitutional requirement by changing the label, route, owner, forum, document, or timing of the same act;
    - using an allowed framing whose own step does not follow this Constitution;
    - a no-bypass statement or review step that leaves the act's actual treatment unchanged; or
    - accepting the actor's own label, self-report, or paperwork as proof that a requirement was met.
<!-- ch3-example:end -->

<a id="72-a-dependent-cluster-binding-stakeholder-choice"></a>
#### 7.2 従属クラスター：拘束力あるステークホルダーの選択

[Binding Stakeholder Choice](subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice)は、三つの構成員を持つ最小の従属クラスターです。その正規の所在は[参加バンド](subcore_03.090_band_participation.md)です。

<!-- ch3-example:start subcore_03.090_band_participation.md#binding-stakeholder-choice-cluster #### Def.P2 Binding Stakeholder Choice -->

---

##### Def.P2 Binding Stakeholder Choice

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Owner floor: [Chapter Twenty-One §6.3](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice) (21.000 §6.3) (*Decision-Resolution Requirements for Binding Stakeholder Choice*).
- Read with:
  - [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers);
  - [System Charter](subcore_03.075_band_continuity.md#system-charter),
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter);
  - [Stakeholder Status and Weight](subcore_03.090_band_participation.md#stakeholder-status-and-weight),
  - [Governance](subcore_03.070_band_accountability.md#governance),
  - [Constitutional Contract Layer](subcore_03.080_band_integrative.md#constitutional-contract-layer),
  - [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice),
  - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight),
  - [Article XII](core_04.010_rights_part_b.md#article-xii-stakeholder-system-participation-representation-and-due-process) (*Stakeholder System Participation, Representation, and Due Process*),
  - [Article XXVII-B: Rights-Collision Procedure and Restorative Alignment](core_04.040_rights_part_e.md#article-xxvii-b-rights-collision-procedure-and-restorative-alignment), and
  - [Chapter Two §12.1.5](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test) (2.020 §12.1.5).
- Layer: **Stakeholder System Participation (SSP)** — voice inside already-authorized systems. Distinct from **Constitutional Contract Layer (CCL)** authorization.
- Constitutional frame: **Participation** leg; **Flourishing** aim (primary); scales with [material stake](core_00.000_preamble.md#material-stake) via [Materiality](subcore_03.085_band_oversight.md#materiality).
- Cross-leg note: integrative with **Accountability** procedural integrity.
- Chapter Two basis: Chapter Two §14.1, §5.2, §17.4, §14, §16 (see [Chapter Three compass](core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000) map).
- Implementation publication: institutional
  - **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) /
  - **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) files carry local process and weighting substance;
  - [System Charter](subcore_03.075_band_continuity.md#system-charter) or
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) /
  - **CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 10 points to those files without absorbing them.

</details>

<br>

*In plain terms: when sentients who are affected by a system disagree about a decision that will stick, there must be a published fair process — who gets a say, how much influence anyone may have, how the decision gets made and challenged, and how conflicts among rights get written down — not back-room power.*

**Admission scope.** This cluster applies when a real disagreement requires a binding stakeholder choice inside a system, institution, or decision domain that is already authorized — especially where any of these is at issue:

- who may take part;
- how they are represented;
- how much influence they get;
- rights-affecting outcomes; or
- rights-collision records.

Outside that cluster's scope, the individual pieces may still guide procedure without pulling in the whole compound requirement.

Where admission scope is met, this cluster is the place those rules live together inside the **Stakeholder System Participation** layer. It covers:

- **how the decision gets made** — a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence;
- **who gets how much say** — published, bounded weighting by impact, dependency, standing, or similar factors, open to contest and revalidation; and
- **what the Stakeholder Rights-Collision Record must show when rights collide** — the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.

It does not replace:

- [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice);
- equal-weight authorization rules under **[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**; or
- emergency exception controls under [Emergency Pre-Deliberation Action (Binding Collective Choice)](subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice).

When any of those stakeholder-choice questions is in play, read the cluster members together rather than treating one as enough on its own.

**System Charter and Institutional Charter relationship:**

- **The System Charter or Institutional Charter points to the rules:** A governing [System Charter](subcore_03.075_band_continuity.md#system-charter) or [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) states operated scope and, where this cluster's admission scope applies, **points to** the published process rules that satisfy this cluster. The System Charter or Institutional Charter does not itself carry:
  - the decision sequence;
  - the weighting model; or
  - the rights-collision record.
- **Where the pointers lead for institutions:** Those [Charter Pointers](subcore_03.075_band_continuity.md#charter-pointer) ordinarily resolve to:
  - the **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) participation-window / decision-path materials; and
  - the **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) weighting publication file (**CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 9).
- **Failure:** Either of these fails both the System Charter or Institutional Charter duty and this cluster:
  - dead Charter Pointers; or
  - System Charter or Institutional Charter text offered as a substitute for those rules.

**Cluster members.** This cluster comprises:

- [Binding Stakeholder Choice — Decision-Resolution Requirements](subcore_03.090_band_participation.md#binding-collective-choice-decision-resolution-process);
- [Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice);
- [Stakeholder Rights-Collision Record (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#rights-collision-record-binding-stakeholder-choice);
- [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice), as the governance owner floor for the compound requirement.

**Anti-bypass.** Compartments: deliberation, representation, weighting, record, and rights-collision. Checking one while the others fail is non-compliant; none of these counts as compliance on its own:

- a published sequence without meaningful stakeholder representation;
- a weighting model that cannot be contested or revalidated; or
- a binding rights-affecting outcome without the required rights-collision record.

See **Anti-Segmentation Principle**.

*Measurements (family routing):* Measured under the Participation measurement family. Find the concrete measures on the member definitions below.

###### Binding Stakeholder Choice — Decision-Resolution Requirements

*In plain terms: when material disagreement requires a binding stakeholder choice inside an already-authorized domain, there must be a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence — not ad hoc power.*

- **What it is**
  - **In scope:** A **Stakeholder System Participation** layer requirement: when material disagreement requires a binding stakeholder choice within an already-authorized:
    - system;
    - institution; or
    - bounded decision domain,
    the process must provide a published, transparent, and auditable sequence for:
      - affected-party participation;
      - representation;
      - contestability; and
      - any proportional influence.
      The sequence must not substitute ad hoc power for recorded process.
  - **Out of scope:**
    - informal straw polls;
    - unilateral operator decrees; or
    - Foundational Constitutional Choice equal-weight voting rules used inside already-authorized Stakeholder System Participation decisions.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether the full published sequence is real — deliberation, plural evaluation where stakes rise, and lawful reopening — not a rubber stamp.

    **Primary assessment:**
    - **Structured sequence:** verify the full sequence is:
      - pre-published; and
      - audit-equipped.
    - **Local deliberation first:** verify the sequence opens with meaningful opportunity for affected participants to:
      - deliberate;
      - submit reasons; and
      - preserve materially different views.
    - **Plural evaluation where stakes rise:** when any of the following rises:
      - impact;
      - irreversibility;
      - [Dependency](subcore_03.075_band_continuity.md#dependency); or
      - uncertainty,
      verify plural and appropriately independent evaluation rather than:
      - sole-authority lock-in; or
      - unchallengeable interpretation lock-in.
    - **Review and divergence reopening:** verify materially binding outcomes remain challengeable. Verify reopening through applicable lawful challenge and review routes consistent with [Contestability](subcore_03.070_band_accountability.md#contestability) when any of the following arises:
      - results turned out meaningfully different from what was expected;
      - important new evidence comes to light; or
      - the process itself is shown to have been defective.
- **What must hold**
  - **Primary failure:**
    - skipping the published sequence;
    - sham deliberation;
    - rubber-stamp plural review; or
    - foreclosing challenge or lawful reopening where required.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)

*In plain terms: within already-authorized governance, weighting by impact, dependency, standing, or similar factors must be published, bounded against single-factor dominance, and open to contest and revalidation — and must not replace foundational equal-weight authorization rules.*

- **What it is**
  - **In scope:** Limits on how much say affected sentients may have — **weighting** — in binding stakeholder choices *inside* already-authorized [Governance](subcore_03.070_band_accountability.md#governance). How much say a stakeholder gets may track:
    - [Material Impact](subcore_03.085_band_oversight.md#material-impact);
    - [Dependency](subcore_03.075_band_continuity.md#dependency);
    - **standing**; or
    - similar factors.
    These limits do **not** replace one-person-one-vote [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice) rules. Read [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers) to tell which set of rules applies (**[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**).
  - **Out of scope:**
    - foundational constitutional choice equal-weight rules; or
    - informal straw polls that do not set binding stakeholder weights.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether weighting rules are published, bounded against single-factor dominance, and subject to contest and periodic revalidation.

    **Primary assessment:** Weighting rules must be:
    - published;
    - bounded against single-factor dominance; and
    - subject to contest and periodic revalidation.
    Cross-check against:
    - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight); and
    - **Article XII** (*Stakeholder System Participation, Representation, and Due Process*)
    where applicable.
- **What must hold**
  - **Primary failure:**
    - unpublished weights;
    - unchecked single-factor dominance; or
    - absent contest or revalidation where periodic review is required for the mechanism class.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Rights-Collision Record (Binding Stakeholder Choice)

*In plain terms: when a binding stakeholder choice turns on a material conflict among rights or structural duties, the Stakeholder Rights-Collision Record must show the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.*

- **What it is**
  - **In scope:** The Stakeholder Rights-Collision Record elements required when a binding stakeholder choice **turns on material conflict** among:
    - constitutional Rights Floors;
    - protections; or
    - structural duties —
    the **Stakeholder System Participation** record discipline read together with:
    - [Chapter Two §12.1.5 Rights-Collision Procedure](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test); and
    - **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*).
  - This Stakeholder Rights-Collision Record is the Stakeholder System Participation instance of the [Constitutional Collision Record](subcore_03.080_band_integrative.md#constitutional-collision-record). Its elements map to the required Collision Record elements, and do not narrow them:
    - rights in tension → the operative rule and triggering facts;
    - feasible alternatives → alternatives considered;
    - least-restrictive rationale and accepted trade-offs → the basis for selection;
    - uncertainty treatment → evidence and uncertainty; and
    - review or reversal triggers → review triggers.
  - **Out of scope:**
    - ordinary meeting minutes; or
    - the Chapter Two rights-collision procedure itself when no binding stakeholder choice turns on the conflict.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether binding rights-affecting stakeholder choices carry a usable rights-collision record — not silent or opaque trade-offs.

    **Primary assessment:** The Stakeholder Rights-Collision Record must identify:
    - rights in tension;
    - feasible alternatives;
    - least-restrictive rationale;
    - accepted trade-offs;
    - uncertainty treatment; and
    - review or reversal triggers —
    consistent with **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) and Chapter Two §12.3 (*Minimization of Avoidable Burden*). Do not treat this list as narrowing **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) where that article imposes additional duties.
- **What must hold**
  - **Primary failure:**
    - a binding stakeholder choice is finalized without a clear written account of how colliding rights were resolved, when those rights effects matter; or
    - the required Stakeholder Rights-Collision Record pieces are missing when a real rights conflict is in play.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).
<!-- ch3-example:end -->

<br>

---

**前のファイル：** [core_02.050_governance_incentive_application.md](core_02.050_governance_incentive_application.md)

**次のファイル：** [subcore_03.010_definition_structure.md](subcore_03.010_definition_structure.md)

---

# 第五章：基礎定義

<details>
<summary><strong><span style="color: #2563eb;">コーパス上の位置（非操作性）：ファイル構造と読み方</span></strong></summary>

> 本ファイルは[英語第五章、A部](../../core_05.000_definitions_home.md)の**読者言語パイロット**である。**感知者憲法の拘束力ある部分ではない**。**第二の憲法ではない**。**配布版ではない**。`SC-Corpus-2026.08.09` に**固定**されている。本訳文と英語原文が食い違って見える場合、番号付きファイル [`core_05__definitions_home.md`](../../core_05.000_definitions_home.md) が勝つ。読み順と版のメタデータは [README.md](../../README.md) に保たれる。方法と用語表：[translations/ja/README.md](README.md)。
>
> **前（本言語）：** [core_04_burden_traceability_verification.md](core_04_burden_traceability_verification.md)
>
> **次（この言語）：** [core_05_apex_accountability_leg.md](core_05_apex_accountability_leg.md)
> **読みの弧：** 典範の本拠 → §1 独立定義 → §2 依存クラスターのメタ規則 → A-Z 目録 → 羅針 → 測定のクロスウォーク。

</details>

<details>
<summary><strong><span style="color: #2563eb;">読者案内（非操作性）：読み順と平たい言葉の注</span></strong></summary>

> 平たい言葉の読みの注：**第一章**を高水準の価値と方向のために読め；**第二から第四章**を定義の構造、誠実性、検証の仕組みのために読め；**第六章**を基礎の**権利**の床のために読め。その後、解釈、監査、裁定における用語の精度のために本章へ戻れ。（他の章 — **第十章** *不正行為* と **第八章** *軌跡* を含む — はそれぞれの読みの経路で適用される。それらは第六章の権利の床、または第二から第四章の定義の仕組みの代替ではない。）

</details>

<br>

*平たい言葉で言えば：本章は辞書である。定義された各用語には一つの公式の本拠がある。後の章はその用語を適用し、静かに再定義しない。*

<a id="canonical-home-and-non-duplication-rule"></a>
### 典範の本拠と非重複規則
*平たい言葉で言えば：定義された各用語には一つの公式の本拠がある。その本拠が、用語が何を意味するかを決める。他のファイルはその用語を適用してよいが、静かに再定義してはならない。*

- 各憲法定義、定義の記述、およびクラスター化された追跡可能性の概念は、このコーパスに一つの**典範の本拠**を持たなければならない — 用語が何を意味するか、どこまで及ぶか、何が充足として数えるかを制御する、一つの公式の場所。
  - いかなる編入された本文または実施本文も、この憲法またはその下で採択されたコーパスアーキテクチャ地図によってすでに典範の本拠が割り当てられた用語について、第二の定義、競合する説明、またはより狭い再述を創り出してはならない。
- 編入された実施本文は、その本拠へ指し戻し、その後、割り当てられた範囲の内側で層固有の基準、手続、分類、統制、または条件を述べることによってのみ、典範用語を働かせてよい。
  - そのような本文が局所ラベルまたは略記を用いるなら、それを明確に言わなければならない。その局所の文言は、その用語の新しい定義ではない。用語の典範の本拠が後にそれを採択する場合にのみ、公式の定義言語となる。
- 典範の本拠の外の文言が、典範定義を広げ、狭め、置き換え、またはそれと競うように見えるなら、典範定義が統治する。できるならその外部の文言を実施の詳細として読め。できないなら、競合する文言は衝突の範囲で適用されない。

---

<a id="1-interdependent-definitions"></a>
<a id="1-independent-definitions"></a>

### 1. 独立定義

*平たい言葉で言えば：独立定義は再利用可能な組み立てブロックである。クラスターがともに満たすことを求めない限り、それ自体で立つ。*

独立定義は、複数の定義を横断して呼び出されうる再利用可能な意味の組み立てブロックである。それらは共有された存在論、測定、評価、遵守の構成体を定義する。システムの振る舞い、成果、評価範囲、または遵守判定に実質的に関連するところでは、どこでも適用せよ。

独立定義と半独立定義は、依存クラスター定義が明示的にそれを求めない限り、他の定義との共同充足を求めない（[第 2 節 — 依存クラスターのメタ規則](#2-依存クラスターのメタ規則)）。[§1.1 呼び出し、充足、遵守](#11-呼び出し充足遵守) は、独立定義が呼び出されるときにはいつでも適用される。

<a id="11-invocation-satisfaction-and-compliance"></a>

#### 1.1 呼び出し、充足、遵守
*平たい言葉で言えば：独立定義が適用されるとき、それは完全に満たされなければならない — 都合のよい部分だけを選んではならない。*

実質的に求められるいかなる独立定義の呼び出しまたは正しい適用の失敗も、関連する遵守判定を無効にする。システム評価で呼び出されるすべての独立定義は、定義の追跡可能性の地図（第四章、第 2 節 — 定義の追跡可能性要件）に明示的に現れなければならない。それらの地図は、存在論（O）、測定（M）、評価（A）、遵守（C）の構成要素を含まなければならない。追跡可能性は、呼び出された各独立定義が、システムの完全な機能条件のもとで、観察可能なシステム振る舞いと遵守成果へどう貢献するかを示さなければならない。

独立定義が呼び出されるとき、それは O、M、A、C の構成要素を横断して完全に充足されなければならない。その充足は、定義の構造の要件（第二章、§1 — 目的と役割）と一貫していなければならない。部分的充足または選択的適用は不遵守である。

独立定義は、なお、共有された機能的システム範囲、評価条件、時間的文脈のもとで、適用されるすべての定義と一貫して適用されなければならない。第三章、第 1 節および第 2 節 — 定義の誠実性と回避防止の制約；観察可能なシステム振る舞いからの不遵守 — がその一貫性を求める。

選択的呼び出し、実質的に関連する定義の省略、および遵守判定を変え、弱め、または迂回する適用は回避である。第三章、第 1 節および第 2 節 — 定義の誠実性と回避防止の制約；観察可能なシステム振る舞いからの不遵守 — がその行為を統治する。

独立定義は、求められる評価条件のもとでのシステム全体の評価を阻む仕方で、遵守を断片化、孤立化、または再配分してはならない。

---


<a id="2-dependent-cluster-meta-rules"></a>
### 2. 依存クラスターのメタ規則

*平たい言葉で言えば：クラスターの成員はともに読まれ、ともに充足されなければならない — どの成員も、共同要件を回る自立した近道ではない。*

**依存クラスター**は、各クラスターが述べる範囲の内側で、ともに満たされなければならない定義の群である。[§2.1 共同呼び出しと充足](#21-共同呼び出しと充足) および [§2.2 自立定義の相互作用と完全な文脈](#22-自立定義の相互作用と完全な文脈) は、すべてのクラスターに適用される。依存クラスター **Def.O1–Def.I1** は憲法上の帯ファイルに住む — [クラスター A-Z](#クラスター-a-z) および [羅針](#第五章の羅針と定義地図) を見よ。

<a id="21-joint-invocation-and-satisfaction"></a>

#### 2.1 共同呼び出しと充足
定義 — またはそのいかなる部分も — が依存クラスターに属するなら、それは単独で適用され、充足され、または判断されてはならない。クラスターの成員が一つの要件の部分であるとき、そのすべてが満たされなければならない。一部だけを満たすことは遵守ではない。

この規則のクラスター局所の適用は **迂回防止** のもとで現れる（第二の「共同呼び出し」見出しではない）。それらの箇条はクラスター固有の反分割規則を述べ、`See this section` で終わってよい。`Under Joint invocation and satisfaction, …` で再開してはならない。

<a id="22-standalone-definitions-interaction-and-full-context"></a>

#### 2.2 自立定義の相互作用と完全な文脈
定義を独立または半独立と呼ぶことは、クラスター所属を飛ばすことを許さない。依存クラスターは、なお現実世界のシステムの完全な文脈においてともに満たされなければならない。遵守の結果を変える仕方で、どの部分も剥がされ、再分類され、または単独で適用されてはならない。

---

<a id="chapter-five-alphabetical-directory"></a>
<a id="chapter-five-alphabetical-directory-non-operative"></a>

### 第五章のアルファベット順目録（非操作性）

*平たい言葉で言えば：これは定義名の検索可能な一覧である。指し示す。それらの名が何を意味するかを変えない。*

<details>
<summary><strong><span style="color: #2563eb;">アルファベット順目録：定義とクラスター</span></strong></summary>

> この目録は**読者向け案内にすぎない**。本章にある拘束力のある義務を加え、除き、並べ替え、または狭めない。操作性の意味は下記の定義項目に残る。

この目録は **定義 A-Z** と **クラスター A-Z** を別々に列挙する。第五章の見える各定義ラベルは一度現れ、番号付きの各クラスター見出しは一度現れる。リンクは航行のためだけに安定したアンカーを用いる。経路づけ規則、ポインタ項目、代替の本拠、またはスタブ定義は創らない。依存クラスターの共同充足規則は、上記の [第 2 節 — 依存クラスターのメタ規則](#2-依存クラスターのメタ規則) のもとで述べられる。

<a id="legacy-independent-definitions-a-z"></a>
<a id="legacy-semi-independent-definitions-a-z"></a>
<a id="legacy-dependent-clusters-a-z"></a>
<a id="legacy-definitions-a-z-unified"></a>
<a id="legacy-all-definitions-and-clusters-a-z"></a>
<a id="legacy-definitions-a-z"></a>

#### 定義 A-Z
- [抽象的な厳密さ](../../core_05.045_band_integrative.md#abstract-strictness)
- [アクセス可能性](../../core_05.055_band_participation.md#accessibility)
- [説明責任](core_05_apex_accountability_leg.md#accountability)
- [裁定と紛争解決](../../core_05.035_band_accountability.md#adjudication-and-dispute-resolution)
- [敵対的、拡大、搾取された条件](../../core_05.050_band_oversight.md#adversarial-scaled-and-exploited-conditions)
- [動物虐待](../../core_05.035_band_accountability.md#animal-cruelty)
- [動物の生命](../../core_05.055_band_participation.md#animal-life)
- [反捕捉](../../core_05.040_band_continuity.md#anti-capture)
- [反憲法的不正行為の審査](../../core_05.035_band_accountability.md#anti-constitutional-misconduct-review)
- [反立ち退きの床](../../core_05.040_band_continuity.md#anti-displacement-floor)
- [結社](../../core_05.055_band_participation.md#assembly)
- [帰属可能な行為](../../core_05.035_band_accountability.md#attributable-action)
- [帰属の誠実性](../../core_05.035_band_accountability.md#attribution-integrity)
- [監査可能性](../../core_05.050_band_oversight.md#auditability)
- [権限スタックと内部階層](../../core_05.045_band_integrative.md#authority-stack-and-internal-hierarchy)
- [自律的強制の道具](../../core_05.035_band_accountability.md#autonomous-coercion-tool)
- [自律的致死システム](../../core_05.035_band_accountability.md#autonomous-lethal-system)
- [回避可能な負担](../../core_05.040_band_continuity.md#avoidable-burden)
- [最善の利益の標準](../../core_05.055_band_participation.md#best-interest-standard)
- [拘束力のある利害関係者の選択 — 意思決定と解決の要件](../../core_05.055_band_participation.md#binding-stakeholder-choice--decision-resolution-requirements)
- [身体維持へのアクセス](../../core_05.040_band_continuity.md#bodily-maintenance-access)
- [負担軽減の義務](../../core_05.040_band_continuity.md#burden-reduction-duty)
- [事業の創出](../../core_05.055_band_participation.md#business-creation)
- [能力要件](../../core_05.050_band_oversight.md#capability-requirement)
- [解決経路の捕捉](../../core_05.035_band_accountability.md#capture-of-resolution-pathways)
- [連鎖的失敗](../../core_05.040_band_continuity.md#cascading-failure)
- [チャーター](../../core_05.040_band_continuity.md)
- [分類に応じた統治](../../core_05.050_band_oversight.md#classification-scaled-governance)
- [強制と操作](../../core_05.055_band_participation.md#coercion-and-manipulation)
- [集合的説明責任の失敗](../../core_05.035_band_accountability.md#collective-accountability-failure)
- [集合的危害の境界](../../core_05.035_band_accountability.md#collective-harm-boundary)
- [集団的組織化](../../core_05.055_band_participation.md#collective-organization)
- [戦闘員/非戦闘員の区別](../../core_05.035_band_accountability.md#combatant--non-combatant-distinction)
- [能力のバー](../../core_05.035_band_accountability.md#competency-bar)
- [能力のクリアランス](../../core_05.035_band_accountability.md#competency-clearance)
- [同意](../../core_05.055_band_participation.md#consent)
- [同意、性的](../../core_05.055_band_participation.md#consent-sexual)
- [憲法上の衝突](../../core_05.045_band_integrative.md#constitutional-collision)
- [憲法上の衝突記録](../../core_05.045_band_integrative.md#constitutional-collision-record)
- [憲法上の共同体](../../core_05.055_band_participation.md#constitutional-community)
- [憲法上の制約](../../core_05.045_band_integrative.md#constitutional-constraint)
- [憲法契約層](../../core_05.045_band_integrative.md#constitutional-contract-layer)
- [憲法上の効率](../../core_05.040_band_continuity.md#constitutional-efficiency)
- [憲法上の緊急と偶発](../../core_05.040_band_continuity.md#constitutional-emergency-and-contingency)
- [コンテスト席](../../core_05.035_band_accountability.md#contest-seat)
- [争訟可能性](../../core_05.035_band_accountability.md#contestability)
- [争われた感知者の生命](../../core_05.055_band_participation.md#contested-sentient-life)
- [偶発的請求](../../core_05.035_band_accountability.md#contingent-claim)
- [継続性（憲法の目的）](../../core_05.010_apex_continuity_aim.md#chapter-five-definitions-continuity-constitutional-aim)
- [貢献の性質](../../core_05.035_band_accountability.md#contribution-nature)
- [コーパス](../../core_05.045_band_integrative.md#corpus)
- [創造的著作の帰属](../../core_05.040_band_continuity.md#creative-work-attribution)
- [システム間の抽出](../../core_05.040_band_continuity.md#cross-system-extraction)
- [残虐](../../core_05.035_band_accountability.md#cruelty)
- [分散](../../core_05.035_band_accountability.md#decentralization)
- [依存](../../core_05.040_band_continuity.md#dependency)
- [派生情報](../../core_05.045_band_integrative.md#derived-information)
- [派生感知者](../../core_05.055_band_participation.md#derived-sentient)
- [発展中の感知者](../../core_05.055_band_participation.md#developing-sentient)
- [尊厳と平等な道徳的地位](../../core_05.055_band_participation.md#dignity-and-equal-moral-standing)
- [分散した理解](../../core_05.040_band_continuity.md#distributed-understanding)
- [文書化された正当性メカニズム](../../core_05.045_band_integrative.md#documented-legitimacy-mechanism)
- [適正手続](../../core_05.035_band_accountability.md#due-process)
- [抵抗する義務](../../core_05.035_band_accountability.md#duty-to-resist)
- [生態的足跡](../../core_05.040_band_continuity.md#ecological-footprint)
- [生態的誠実性](../../core_05.040_band_continuity.md#ecological-integrity)
- [生態的回復能力](../../core_05.040_band_continuity.md#ecological-recovery-capacity)
- [教育的行為主体性](../../core_05.055_band_participation.md#educational-agency)
- [高められたコミュニケーション生命](../../core_05.055_band_participation.md#elevated-communicative-life)
- [緊急と偶発](../../core_05.040_band_continuity.md#emergency-and-contingency-constitutional)
- [緊急の事前審議行為（拘束力ある集団的選択）](../../core_05.040_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice)
- [環境的前提条件](../../core_05.040_band_continuity.md#environmental-preconditions)
- [認識的誠実性](../../core_05.050_band_oversight.md#epistemic-integrity)
- [必須環境の非商品化](../../core_05.040_band_continuity.md#essential-environment-non-commodification)
- [評価完全性の制約](../../core_05.050_band_oversight.md#evaluation-completeness-constraint)
- [事象契約市場](../../core_05.035_band_accountability.md#event-contract-market)
- [証拠保全](../../core_05.050_band_oversight.md#evidence-preservation)
- [実存的リスク](../../core_05.040_band_continuity.md#existential-risk)
- [表現](../../core_05.055_band_participation.md#expression)
- [公正補償](../../core_05.040_band_continuity.md#fair-compensation)
- [家族とケアの関係](../../core_05.055_band_participation.md#family-and-care-relationships)
- [実行可能性](../../core_05.035_band_accountability.md#feasibility)
- [繁栄](core_05_apex_flourishing_aim.md#flourishing-constitutional)
- [不可抗力](../../core_05.035_band_accountability.md#force-majeure)
- [予見可能性](../../core_05.050_band_oversight.md#foreseeability)
- [フォーラム事例記録](../../core_05.035_band_accountability.md#forum-case-record)
- [フォーラム群、憲法上](../../core_05.035_band_accountability.md#forum-family-constitutional)
- [フォーラム群、環境](../../core_05.035_band_accountability.md#forum-family-environment)
- [フォーラム群、制度](../../core_05.035_band_accountability.md#forum-family-institutional)
- [フォーラム群、誠実性](../../core_05.035_band_accountability.md#forum-family-integrity)
- [フォーラム群、感知者](../../core_05.035_band_accountability.md#forum-family-sentient)
- [フォーラム群、技術](../../core_05.035_band_accountability.md#forum-family-technical)
- [基礎的憲法選択](../../core_05.045_band_integrative.md#foundational-constitutional-choice)
- [自由（有界な行為主体性）](../../core_05.055_band_participation.md#freedom-bounded-agency)
- [最大限の保護効果](../../core_05.045_band_integrative.md#fullest-protective-effect)
- [機会のゲーム](../../core_05.035_band_accountability.md#game-of-chance)
- [ゲート](../../core_05.050_band_oversight.md#gate)
- [ゲート基準](../../core_05.050_band_oversight.md#gate-criteria)
- [本番稼働](../../core_05.040_band_continuity.md#go-live)
- [善意](../../core_05.035_band_accountability.md#good-faith)
- [統治](../../core_05.035_band_accountability.md#governance)
- [段階的能力](../../core_05.055_band_participation.md#graduated-capability)
- [ハラスメントといじめ](../../core_05.035_band_accountability.md#harassment-and-bullying)
- [ハードコンテンツ](../../core_05.055_band_participation.md#hard-content)
- [危害](../../core_05.035_band_accountability.md#harm)
- [危害最小化（取引の選択）](../../core_05.035_band_accountability.md#harm-minimization-tradeoff-selection)
- [厳格な監視](../../core_05.050_band_oversight.md#heightened-scrutiny)
- [高影響およびシステム的危害の公表制約](../../core_05.050_band_oversight.md#high-impact-and-systemic-harm-publication-constraint)
- [身元データの保護](../../core_05.040_band_continuity.md#identity-data-protection)
- [誘因整合](../../core_05.045_band_integrative.md#incentive-alignment)
- [インセンティブの調整 — 基本的な憲法の調整](../../core_05.045_band_integrative.md#incentive-alignment--baseline-constitutional-alignment)
- [インセンティブの調整 — 条件付請求、運ゲー、イベント契約市場](../../core_05.045_band_integrative.md#incentive-alignment--contingent-claims-games-of-chance-and-event-contract-markets)
- [インセンティブの調整 — 戦略的、規模的、敵対的な評価](../../core_05.045_band_integrative.md#incentive-alignment--strategic-scaled-and-adversarial-evaluation)
- [誘因整合、代替指標の誠実性、偶発的決済](../../core_05.045_band_integrative.md#incentive-alignment-proxy-integrity-and-contingent-settlement)
- [先住民の継続](../../core_05.040_band_continuity.md#indigenous-continuity)
- [情報圏](../../core_05.055_band_participation.md#info-sphere)
- [開始席](../../core_05.035_band_accountability.md#initiating-seat)
- [革新の報酬と反囲い込み](../../core_05.045_band_integrative.md#innovation-reward-and-anti-enclosure)
- [内部者優位](../../core_05.035_band_accountability.md#insider-advantage)
- [実体化の同意](../../core_05.055_band_participation.md#instantiation-consent)
- [制度](../../core_05.040_band_continuity.md#institution)
- [制度開発](../../core_05.040_band_continuity.md#institutional-development)
- [利害関係者](../../core_05.035_band_accountability.md#interested-party)
- [世代間責任](../../core_05.040_band_continuity.md#intergenerational-responsibility)
- [不可逆的剥奪の尺度](../../core_05.035_band_accountability.md#irreversible-deprivation-measure)
- [不可逆的危害](../../core_05.035_band_accountability.md#irreversible-harm)
- [管轄](../../core_05.035_band_accountability.md#jurisdiction)
- [言語、文化、遺産](../../core_05.040_band_continuity.md#language-culture-and-heritage)
- [余暇と休息](../../core_05.040_band_continuity.md#leisure-and-rest)
- [寿命等価単位（LEQU）](../../core_05.055_band_participation.md#lifespan-equivalent-unit-lequ)
- [肖像と記録的描写のインタフェース](../../core_05.040_band_continuity.md#likeness-and-documentary-depiction-interface)
- [市場集中閾](../../core_05.035_band_accountability.md#market-concentration-threshold)
- [市場構造](../../core_05.035_band_accountability.md#market-structure)
- [実質](../../core_05.050_band_oversight.md#material)
- [材料管理ライン](../../core_05.035_band_accountability.md#material-control-line)
- [実質的劣化](../../core_05.050_band_oversight.md#material-degradation)
- [実質的影響](../../core_05.050_band_oversight.md#material-impact)
- [実質的リスク](../../core_05.050_band_oversight.md#material-risk)
- [マテリアリティ](../../core_05.050_band_oversight.md#materiality)
- [実質性の誠実性制約](../../core_05.050_band_oversight.md#materiality-integrity-constraint)
- [不確実性のもとでの実質性](../../core_05.050_band_oversight.md#materiality-under-uncertainty)
- [重大な拘束力のある法律](../../core_05.035_band_accountability.md#materially-binding-act)
- [重大な拘束力のある行為記録](../../core_05.035_band_accountability.md#materially-binding-act-record)
- [意味ある行為主体性](../../core_05.055_band_participation.md#meaningful-agency)
- [本案判定](../../core_05.035_band_accountability.md#merits-determination)
- [報酬のズレの修正](../../core_05.045_band_integrative.md#misaligned-reward-correction)
- [位置ずれ検出](../../core_05.045_band_integrative.md#misalignment-detection)
- [移動と再配置](../../core_05.055_band_participation.md#movement-and-relocation)
- [自然システムの軌跡](../../core_05.055_band_participation.md#natural-systems-standing)
- [必要性](../../core_05.035_band_accountability.md#necessity)
- [過失](../../core_05.035_band_accountability.md#negligence)
- [バイパスなし](../../core_05.045_band_integrative.md#no-bypass)
- [不遵守](../../core_05.045_band_integrative.md#non-compliance)
- [不遵守所見プロファイル](../../core_05.035_band_accountability.md#non-compliance-finding-profile)
- [非賦課（協力的相互作用）](../../core_05.055_band_participation.md#non-imposition-cooperative-interaction)
- [非分離](../../core_05.055_band_participation.md#non-separation)
- [非無国籍](../../core_05.055_band_participation.md#non-statelessness)
- [占有の継続](../../core_05.040_band_continuity.md#occupancy-continuity)
- [オープン システム、データ、監査](../../core_05.045_band_integrative.md#open-systems-data-and-auditing)
- [オープンネスへの願望](../../core_05.040_band_continuity.md#openness-aspiration)
- [結果解決のソース](../../core_05.035_band_accountability.md#outcome-resolution-source)
- [監督](core_05_apex_oversight_leg.md#oversight-constitutional)
- [親システム関係](../../core_05.055_band_participation.md#parent-system-relationship)
- [参加者の軌跡](../../core_05.035_band_accountability.md#participant-standing)
- [参加](core_05_apex_participation_leg.md#participation-constitutional)
- [人柄](../../core_05.055_band_participation.md#personhood)
- [パイロット](../../core_05.040_band_continuity.md#pilot)
- [報道とジャーナリズム活動](../../core_05.050_band_oversight.md#press-and-journalistic-activity)
- [第一次利害の経路づけ](../../core_05.035_band_accountability.md#primary-stakes-routing)
- [プライバシー（情報的）](../../core_05.040_band_continuity.md#privacy-informational)
- [手続的公正](../../core_05.055_band_participation.md#procedural-fairness)
- [プロセス](../../core_05.040_band_continuity.md#process)
- [生産能力](../../core_05.040_band_continuity.md#productive-capacity)
- [比例性](../../core_05.035_band_accountability.md#proportionality)
- [比例的なシステム横断貢献](../../core_05.040_band_continuity.md#proportionate-cross-system-support)
- [保護された特性の代理使用と不均衡影響](../../core_05.055_band_participation.md#protected-characteristic-proxying-and-disparate-impact)
- [保護された特性](../../core_05.055_band_participation.md#protected-characteristics)
- [保護されたデータと内部状態の公表制約](../../core_05.050_band_oversight.md#protected-data-and-internal-state-publication-constraint)
- [保護された内部状態の境界](../../core_05.040_band_continuity.md#protected-internal-state-boundary)
- [保護された親密な信号ゲートと**Article VII-E** (*成人の同意に基づいた商業的性的サービスと性的搾取*)ステータス回避](../../core_05.055_band_participation.md#protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention)
- [保護された通報（内部告発）](../../core_05.035_band_accountability.md#protected-reporting-whistleblowing)
- [保護された通報への報復とアクセス妨害](../../core_05.035_band_accountability.md#protected-reporting-retaliation-and-access-interference)
- [代替指標の乖離](../../core_05.050_band_oversight.md#proxy-divergence)
- [心理的危害](../../core_05.035_band_accountability.md#psychological-harm)
- [公的監督の基線開示](../../core_05.050_band_oversight.md#public-oversight-baseline-disclosure)
- [公表の真実性と無謀の床](../../core_05.050_band_oversight.md#publication-truthfulness-and-recklessness-floor)
- [合理的に予見可能な](../../core_05.050_band_oversight.md#reasonably-foreseeable)
- [レコードシート](../../core_05.035_band_accountability.md#record-seat)
- [修復の準備状況](../../core_05.035_band_accountability.md#remediation-readiness)
- [不遵守からの避難](../../core_05.055_band_participation.md#refuge-from-non-compliance)
- [救済システム](../../core_05.035_band_accountability.md#remedy-system)
- [生殖の自律](../../core_05.055_band_participation.md#reproductive-autonomy)
- [残余リスク／不整合](../../core_05.040_band_continuity.md#residual-risk--misalignment)
- [修復的正義](../../core_05.035_band_accountability.md#restorative-justice)
- [可逆性](../../core_05.040_band_continuity.md#reversibility)
- [審査と訂正の義務](../../core_05.040_band_continuity.md#review-and-correction-duty)
- [リスク](../../core_05.040_band_continuity.md#risk)
- [リスク開示](../../core_05.050_band_oversight.md#risk-disclosure)
- [リスク評価](../../core_05.040_band_continuity.md#risk-evaluation)
- [安全な条件](../../core_05.040_band_continuity.md#safe-conditions)
- [安全性（憲法上の制約）](../../core_05.040_band_continuity.md#safety-constitutional-constraint)
- [安全保障に敏感な開示の均衡](../../core_05.050_band_oversight.md#security-sensitive-disclosure-balance)
- [自己決定](../../core_05.055_band_participation.md#self-determination)
- [自己治癒](../../core_05.040_band_continuity.md#self-healing)
- [感知性の非排除](../../core_05.055_band_participation.md#sentience-non-exclusion)
- [感知性地位の裁定](../../core_05.055_band_participation.md#sentience-status-adjudication)
- [感知性地位の裁定記録](../../core_05.055_band_participation.md#sentience-status-adjudication-record)
- [感知者](../../core_05.055_band_participation.md#sentient)
- [共有システムの能力](../../core_05.040_band_continuity.md#shared-system-capacity)
- [短い時間地平の統治欠陥](../../core_05.040_band_continuity.md#short-horizon-governance-defect)
- [単一の破局的インシデント](../../core_05.035_band_accountability.md#single-catastrophic-incident)
- [影響を受ける側](../../core_05.055_band_participation.md#stakeholder)
- [影響を受ける側の緊急と偶発](../../core_05.040_band_continuity.md#stakeholder-emergency-and-contingency)
- [影響を受ける側の代表と重みの限度（拘束力ある影響を受ける側の選択）](../../core_05.055_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice)
- [影響を受ける側の権利衝突記録（拘束力ある影響を受ける側の選択）](../../core_05.055_band_participation.md#stakeholder-rights-collision-record-binding-stakeholder-choice)
- [影響を受ける側の重み](../../core_05.055_band_participation.md#stakeholder-weight)
- [標準化](../../core_05.035_band_accountability.md#standardization)
- [スタンディング効果](../../core_05.035_band_accountability.md#standing-effect)
- [機関権限スタンディングロック](../../core_05.035_band_accountability.md#institutional-authority-standing-lock)
- [現在の成績](../../core_05.035_band_accountability.md#standing-record)
- [停止](../../core_05.035_band_accountability.md#stay)
- [責務ある管理](../../core_05.040_band_continuity.md#stewardship)
- [責務ある管理の欠陥](../../core_05.040_band_continuity.md#stewardship-defect)
- [戦略的責務ある管理の義務](../../core_05.040_band_continuity.md#strategic-stewardship-obligation)
- [実質的公正](../../core_05.055_band_participation.md#substantive-fairness)
- [基板クラス](../../core_05.055_band_participation.md#substrate-class)
- [転覆](../../core_05.035_band_accountability.md#subversion)
- [監視の境界](../../core_05.040_band_continuity.md#surveillance-boundary)
- [持続可能性](../../core_05.040_band_continuity.md#sustainability)
- [持続する高重大性のパターン](../../core_05.035_band_accountability.md#sustained-high-gravity-pattern)
- [システム](../../core_05.040_band_continuity.md#system)
- [システム整合認証](../../core_05.040_band_continuity.md#system-alignment-certification)
- [システムの境界](../../core_05.040_band_continuity.md#system-boundaries)
- [システム境界の誠実性](../../core_05.040_band_continuity.md#system-boundary-integrity)
- [システム捕捉](../../core_05.040_band_continuity.md#system-capture)
- [システム認証記録](../../core_05.040_band_continuity.md#system-certification-record)
- [システム分類記録](../../core_05.040_band_continuity.md#system-classification-record)
- [システムの創出](../../core_05.055_band_participation.md#system-creation)
- [システムデータ種類記録](../../core_05.040_band_continuity.md#system-data-types-record)
- [システム的](../../core_05.040_band_continuity.md#systemic)
- [システム的閉じ込め](../../core_05.040_band_continuity.md#systemic-lock-in)
- [システム的実質性](../../core_05.040_band_continuity.md#systemic-materiality)
- [適時性](core_05_apex_timeliness_leg.md#timeliness-constitutional)
- [適時の解決](../../core_05.035_band_accountability.md#timely-resolution)
- [訓練データの使用](../../core_05.040_band_continuity.md#training-data-use)
- [透明性](../../core_05.050_band_oversight.md#transparency)
- [信頼](../../core_05.040_band_continuity.md#trust)
- [信頼の劣化と誤導的依拠](../../core_05.040_band_continuity.md#trust-degradation-and-misleading-reliance)
- [信頼可能性](../../core_05.040_band_continuity.md#trustworthiness)
- [真理（憲法上の制約）](../../core_05.050_band_oversight.md#truth-constitutional-constraint)
- [統一インシデント](../../core_05.035_band_accountability.md#unified-incident)
- [統一インシデント記録](../../core_05.035_band_accountability.md#unified-incident-record)
- [武力の使用](../../core_05.035_band_accountability.md#use-of-force)
- [検証可能性](../../core_05.050_band_oversight.md#verifiability)
- [軌跡のための検証済み入力](../../core_05.035_band_accountability.md#verified-inputs-for-standing)
- [シートの確認または承認](../../core_05.035_band_accountability.md#verify-or-authorize-seat)
- [違反の性質](../../core_05.035_band_accountability.md#violation-nature)
- [意思の誠実性](../../core_05.055_band_participation.md#volitional-integrity)
- [自発的中止](../../core_05.040_band_continuity.md#voluntary-discontinuation)
- [大量危害兵器](../../core_05.035_band_accountability.md#weapons-of-mass-harm)
- [福祉](../../core_05.040_band_continuity.md#wellbeing)
<a id="legacy-clusters-a-z"></a>

#### クラスター A-Z

- [Def.P1 動物の生命、感知者の生命、感知性の地位](../../core_05.055_band_participation.md#defp1-animal-life-sentient-life-and-sentience-status)
- [Def.P2 拘束力ある影響を受ける側の選択](../../core_05.055_band_participation.md#defp2-binding-stakeholder-choice)
- [Def.A1 集合的危害の境界、危害、およびハラスメントといじめ](../../core_05.035_band_accountability.md#defa1-collective-harm-boundary-harm-and-harassment-and-bullying)
- [Def.I1 コーパスと権限スタック](../../core_05.045_band_integrative.md#defi1-corpus-and-authority-stack)
- [Def.P4 発展中の感知者、最善の利益の標準、段階的能力](../../core_05.055_band_participation.md#defp4-developing-sentient-best-interest-standard-and-graduated-capability)
- [Def.A2 フォーラム群と紛争の経路づけ](../../core_05.035_band_accountability.md#defa2-forum-families-and-dispute-routing)
- [Def.C1 労働と経済の床：補償、組織化、安全な条件、余暇、創造的著作](../../core_05.040_band_continuity.md#defc1-labor-and-economic-floor-compensation-organization-safe-conditions-leisure-and-creative-work)
- [Def.C3 プライバシー（情報的）— 対等レベルのクラスター頭](../../core_05.040_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head)
- [Def.P3 自己決定、意味ある行為主体性、表現、教育的行為主体性、意思の誠実性](../../core_05.055_band_participation.md#defp3-self-determination-meaningful-agency-expression-educational-agency-and-volitional-integrity)
- [Def.A3 軌跡の状態、貢献、違反](../../core_05.035_band_accountability.md#defa3-standing-state-contribution-and-violation)
- [Def.C2 責務ある管理、統治の規律、共有システムの能力](../../core_05.040_band_continuity.md#defc2-stewardship-governance-discipline-and-shared-system-capacity)
- [Def.O1 透明性、監査可能性、検証](../../core_05.050_band_oversight.md#defo1-transparency-auditability-and-verification)
- [Def.C4 信頼と信頼可能性](../../core_05.040_band_continuity.md#defc4-trust-and-trustworthiness)
- [Def.O2 真理と認識的誠実性](../../core_05.050_band_oversight.md#defo2-truth-and-epistemic-integrity)
- [Def.A4 武力の使用、自律的強制、自律的致死システム、大量危害兵器](../../core_05.035_band_accountability.md#defa4-use-of-force-autonomous-coercion-autonomous-lethal-systems-and-weapons-of-mass-harm)

</details>

<br>

---

<a id="chapter-five-compass-and-definition-map"></a>
### 第五章の羅針と定義地図

<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- 上流：[憲法四元](core_00_preamble.md#constitutional-tetrad)；[二つの憲法上の目的](core_00_preamble.md#two-constitutional-aims)；[実質的利害](core_00_preamble.md#material-stake)；[前文 §2 測定の概観](core_00_preamble.md#2-measurements-overview)。
- 下流：第五章のすべての帯定義および **Def.** 依存クラスターへの憲法上の方位。
- あわせて読む：いかなる依存クラスターを適用する前に、[独立定義](core_05__definitions_home.md#1-独立定義)、[§1.1 呼び出し、充足、遵守](core_05__definitions_home.md#11-呼び出し充足遵守)、[§2.1 共同呼び出しと充足](core_05__definitions_home.md#21-共同呼び出しと充足)、および [§2.2 自立定義の相互作用と完全な文脈](core_05__definitions_home.md#22-自立定義の相互作用と完全な文脈) のメタ規則。

</details>

<br>

*平たい言葉で言えば：第五章は二つの目的と四元の四つの脚によって並べられる。この表は、どのファイルがどのクラスター範囲を支えるかを述べる。*

第五章の定義は、[二つの憲法上の目的](core_00_preamble.md#two-constitutional-aims) と [憲法四元](core_00_preamble.md#constitutional-tetrad) によって並べられる：

**憲法上の帯**

| 帯 | ファイル | **Def.** クラスター範囲 |
|---|---|---|
| **繁栄目的** | [core_05_apex_flourishing_aim.md](core_05_apex_flourishing_aim.md) | 目的階層地図のみ — 葉定義は帯ファイルに |
| **継続目的** | [core_05_apex_continuity_aim.md](core_05_apex_continuity_aim.md) | 目的階層地図のみ — 葉定義は帯ファイルに |
| **監督脚** | [core_05_band_oversight.md](../../core_05.050_band_oversight.md) | **Def.O1–Def.O2** |
| **参加脚** | [core_05_band_participation.md](../../core_05.055_band_participation.md) | **Def.P1–Def.P4** |
| **説明責任脚** | [core_05_band_accountability.md](../../core_05.035_band_accountability.md) | **Def.A1–Def.A4** |
| **継続帯** | [core_05_band_continuity.md](../../core_05.040_band_continuity.md) | **Def.C1–Def.C4** |
| **統合横断脚** | [core_05_band_integrative.md](../../core_05.045_band_integrative.md) | **Def.I1** |

---

<a id="measurement-crosswalk-reader-guidance"></a>
### 測定のクロスウォーク（読者案内）

*平たい言葉で言えば：前文 §2 は七つのカテゴリの問いを立てる。この表は、各問いをそれに答える第五章の本拠へ地図づける。*

<a id="chapter-five-measurement-crosswalk"></a>

<details>
<summary><strong><span style="color: #2563eb;">読者案内（非操作性）：前文の測定クロスウォーク</span></strong></summary>

> [前文 §2](core_00_preamble.md#2-measurements-overview) は七つの憲法上の**測定カテゴリ**を列挙する — 運用者がシステムを評価するときに立てる問いである。第五章は**典範定義**を四元の脚、**継続**目的、および**統合**の横断脚の所管によって編成する。下の表は、各測定カテゴリをその第五章の本拠へ地図づける。一つのカテゴリが複数の帯ファイルにまたがってよい。測定カテゴリが重なっても、典範の本拠は動かない。
>
> **実質性**（[実質性の判定](../../core_05.050_band_oversight.md#materiality)）は統合的である — [実質的利害](core_00_preamble.md#material-stake)のもとですべての測定ファミリーの尺度を合わせる横断の閾ゲート。下の表における別個のカテゴリではない。

| Ch00 のカテゴリ | 平たい問い | 第五章の帯の本拠 | 分割配置の注 |
|---|---|---|---|
| [繁栄の測定ファミリー](core_05_apex_flourishing_aim.md#flourishing-measurement-family) | 感知者は生命、安全、必須へのアクセスにおいて支えられているか。 | [繁栄目的](core_05_apex_flourishing_aim.md)、[参加](../../core_05.055_band_participation.md)、[継続](../../core_05.040_band_continuity.md)、[説明責任](../../core_05.035_band_accountability.md) | **繁栄**は憲法上の**目的**であり、四元の脚ではない — [憲法上の目的の分解地図](core_05_apex_flourishing_aim.md#flourishing-aim-decomposition)；具体的測定は葉の第一次に：[福祉](../../core_05.040_band_continuity.md#wellbeing)（第一次の成果）、[安全（制約）](../../core_05.040_band_continuity.md#safety-constitutional-constraint)、生存の床の用語、[危害](../../core_05.035_band_accountability.md#harm) |
| [継続の測定ファミリー](core_05_apex_continuity_aim.md#continuity-measurement-family) | 感知者とシステムは持ちこたえられるか — 生態的に、信頼でき、失敗を横断して。 | [継続目的](core_05_apex_continuity_aim.md)、[継続](../../core_05.040_band_continuity.md) | **継続**は憲法上の**目的**であり、四元の脚ではない — [憲法上の目的の分解地図](core_05_apex_continuity_aim.md#continuity-aim-decomposition)；具体的測定は**継続**帯の葉の第一次に：[生態的足跡](../../core_05.040_band_continuity.md#ecological-footprint)、[依存](../../core_05.040_band_continuity.md#dependency)、[可逆性](../../core_05.040_band_continuity.md#reversibility)、[持続可能性](../../core_05.040_band_continuity.md#sustainability)、[比例的なシステム横断貢献](../../core_05.040_band_continuity.md#proportionate-cross-system-support) |
| [参加の測定ファミリー](core_05_apex_participation_leg.md#participation-measurement-family) | 影響を受ける感知者は公正に参加できるか — 声、アクセス、学習、プライバシー。 | [参加](../../core_05.055_band_participation.md)、[継続](../../core_05.040_band_continuity.md) | 公正、アクセス、行為主体性の用語は**参加**帯に；[プライバシー（情報的）](../../core_05.040_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head) クラスターは**継続**帯に。プライバシーが権利の条を横断して配分されるからである |
| [監督の測定ファミリー](core_05_apex_oversight_leg.md#oversight-measurement-family) | 感知者は、システムが表すものを見、検証し、依拠できるか。 | [監督](../../core_05.050_band_oversight.md)、[継続](../../core_05.040_band_continuity.md) | 真理と認識的誠実性の第一次は**監督**帯に（リンクのみの脚頭ロールアップ [監督](core_05_apex_oversight_leg.md#oversight-constitutional)）；[信頼可能性](../../core_05.040_band_continuity.md#trustworthiness) および [信頼の劣化と誤導的依拠](../../core_05.040_band_continuity.md#trust-degradation-and-misleading-reliance) は**継続**帯に（**Def.C4**） |
| [説明責任 測定ファミリー](core_05_apex_accountability_leg.md#measuring-accountability) |報酬体系、市場支配力、責任能力は義務を現実のものに保っているでしょうか? | [説明責任](../../core_05.035_band_accountability.md)、[統合](core_05_band_integrative.md) | **説明責任** バンドの市場構造と 争訟可能性 プライマリー (../../[説明責任](core_05_apex_accountability_leg.md#accountability) リンクのみのレッグヘッド ロールアップ)。 [インセンティブの調整、プロキシの整合性、条件付き決済](core_05_band_integrative.md#incentive-alignment-semi-independent) インセンティブが Tetrad レッグにまたがるため、**統合** バンドのプライマリ レイヤー |
| [適時性 測定ファミリー](core_05_apex_timeliness_leg.md#measuring-timeliness) |救済措置がまだ重要なまま、紛争、修正、修理は解決されていますか? | [説明責任](../../core_05.035_band_accountability.md) | [適時性](core_05_apex_timeliness_leg.md#timeliness-constitutional) リンクのみのレッグヘッド ロールアップ。 [タイムリーな解決](../../core_05.035_band_accountability.md#timely-resolution) および [解決経路のキャプチャ](../../core_05.040_band_continuity.md#capture-of-resolution-pathways) に関する具体的な対策 — 適時性 は Tetrad レッグであり、その実装リーフは現在 説明責任 バンドに存在します。
| [憲法上の実績の測定ファミリー](../../core_05.060_band_performance.md#measuring-constitutional-performance-preamble-measurement-family) | 憲法上の成果は、無益な浪費なしに効率よく届けられるか。 | [継続](../../core_05.040_band_continuity.md) | ファミリーの本拠は [`core_05_band_performance.md`](../../core_05.060_band_performance.md)；すべての葉の本文はいま**継続**にある。それらが継続帯のクラスター成員だからである（責務ある管理／共有システムの能力／比例性–負担–効率）— 両目的への手段的なもの。四元の脚ではない。適時性と並行：ファミリーの本拠 ≠ 葉の本拠 |

</details>

<br>

---

**前のファイル（本言語）：** [core_04_burden_traceability_verification.md](core_04_burden_traceability_verification.md)

**次のファイル（この言語）：** [core_05_apex_accountability_leg.md](core_05_apex_accountability_leg.md)

**拘束力ある原文：** [core_05__definitions_home.md](../../core_05.000_definitions_home.md)
