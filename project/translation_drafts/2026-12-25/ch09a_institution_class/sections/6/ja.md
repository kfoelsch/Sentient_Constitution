<!-- locale: ja -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. スチュワードとしての分類

<details>
<summary><strong><span style="color: #2563eb;">参照経路</span></strong></summary>

- 上流:
  - **起草と役割:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*二層定義契約（拘束的抽象化＋所管の詳細）*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*役割定義の前文*);
    - [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Stewardship role](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **分類:**
    - [Subcore 8-A §6 Dependency Types (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Subcore 8-A §4 Finding the System Class](subcore_08.010_system_classification.md#4-finding-the-system-class).
- 下流: [§7 Stewardship Criticality Levels](#7-stewardship-criticality-levels); [CS-19.305 §13 Relationship to System Classes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- 併読:
  - [Subcore 8-A §3.3 Survival Timeframes](subcore_08.010_system_classification.md#33-survival-timeframes), [Subcore 8-G §9.1 Failure and Resilience](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience) および [Subcore 8-G §9.2 Continuity](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*依存関係の健全性と開示の用語*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*重要システム管理の水準*).

</details>

<br>

*平易に言えば、スチュワードの地位は実際に運用、復旧または制御するもののシステム分類による。分類AまたはB、あるいはそのDep-A / Dep-B依存先は、重要システムのスチュワードに該当する。分類Cはボトルネックとなった場合に限る。以下の四つの試験はその関係を確認するもので、別の分類制度ではない。*

誰がスチュワードとなるかは[Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward)の役割が定める。本節はその役割を具体化するシステム水準の試験を加える。義務の厳格さは[§7 Stewardship Criticality Levels](#7-stewardship-criticality-levels)が定める。

試験は影響を受けるシステムの[System Classification Record](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record)にある**影響分類**（[Subcore 8-A §4 Finding the System Class](subcore_08.010_system_classification.md#4-finding-the-system-class)）と**依存関係の種類**（[Subcore 8-A §6 Dependency Types (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)）を使う。別のシステム分類尺度を作らない。所有と連鎖の規則は[CS-19.305 §13 Relationship to System Classes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes)にある。

次のいずれかが真なら、組織は**重要システムのスチュワード**である。

- **分類AまたはBのシステムを管理する。** 管理とは運用、統治、復旧または重大な権限の保持をいう。
- **分類AまたはBのDep-AまたはDep-B依存先を管理する。** そのシステムが運用、復旧、統治に不可欠とする集中した構成要素、インフラ層、復旧経路を含む。[Subcore 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency)と[Subcore 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency)を参照。
- **分類Cのシステムまたは依存先を管理し、次の関係指標を少なくとも一つ満たす。** これが「条件付き分類C」の場合である。
  - **ボトルネック：** 通常、分類A・Bに依存する者にとって、または必要な期間内にセンティエントが実際には代替できない分類Cの調整にとって、組織がボトルネックとなる。
  - **同程度の害：** 組織の失敗や撤退が分類Bの失敗と同程度の害を依存者に及ぼし、機能を低下させても中核機能を維持できなくなる場合にも適用する。

これに伴う他の規則は次のとおりである。

- 関係指標を満たさない分類Cの運用者には、[Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)の当該分類の通常義務が適用され、**CS-19.305**（*重要システム管理*）の追加義務は適用されない。
- 分類Cの層が分類A・Bの機能に不可欠になった場合、[Subcore 8-A §5.2 Class B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems)に従いシステムを再分類し、分類AまたはBの推定を適用する。
- 分類LとPだけでは組織はスチュワードにならない。

**関係指標。** いずれか一つで分類A/Bまたは条件付き分類Cの関係を示すに足りる。システム分類の判定を置き換えない。

- 運用、保守または重要な構成要素を独占的または高度に集中して管理する。
- 継続や復旧に必要で、他者が提供できない専門知識、アクセスまたは権限を持つ。
- 必要な期間内に迂回できない介入、上書きまたは復旧経路のボトルネックである。
- その失敗が対象システム分類の部分的失敗に匹敵するシステム水準のリスクを生む。

**すべての供給者ではない。** [Subcore 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency)または[Subcore 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency)の供給者や、範囲が限定され代替可能な他の貢献者は、A/Bの依存連鎖に現れるだけではスチュワードにならない。
