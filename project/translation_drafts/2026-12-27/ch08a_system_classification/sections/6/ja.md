<!-- locale: ja -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. 依存の種類（Dep-A–P）

<details>
<summary><strong><span style="color: #2563eb;">出典</span></strong></summary>

- 上流: [サブコア8-B システム整合認証評価](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- 併読: [システム分類記録](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*簡単に言えば、システムクラスは重大性を、依存の種類は他者がどれほど頼り、代替がどれほど難しいかを示す。両方を記録する。*

各システムに次の依存種類を一つ以上付ける。

| 依存の種類 | 他者の依存の仕方 | 代替できるか |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — 絶対的依存** | 失うと直ちに、またはほぼ直ちに生存条件を失う | 不可：**生存に関わる**時間内に実用的な予備、冗長性、代替がない |
| <a id="dep-b-operational-dependency"></a>**Dep-B — 運用上の依存** | **通常どおり**機能するために必要とする | 可、生存に関わる時間内 |
| <a id="dep-c-broad-dependency"></a>**Dep-C — 広範な依存** | 参加者やシステム間の調整、相互作用、結果を実質的に左右するか、より大きな集団、組織、システムが**広範かつ持続的**に依存する | 代替は難しくても、なくても中核機能を維持できる |
| <a id="dep-l-limited-dependency"></a>**Dep-L — 限定的依存** | **限定された**状況でのみ依存する | 可、合理的な時間と労力でシステム的影響なく可能 |
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — 実質的な外部依存なし** | 私的単位または自発的参加者の外では誰も依存しない | 代替は不要 |

依存の種類を次のように判定し記録する。

- **最も強い依存を用いる：** 通常、劣化、対抗的条件を見る。依存連鎖、システムの共同作用、多数のシステムによる累積も含める。
- **システムクラスと並べて記録する：** [システム分類記録](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) には両方を記す。文字はよく一致するが、一方が他方に代わることはない。例えば巨大な製造業者はリスクだけでクラスAでも、購入者の依存はDep-Lに留まり得る。
- **用途：** 依存の種類は重要システム管理責任者の判断に役立つ（[サブコア9-A §6 管理者としての分類](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)）および構成要素に軽い義務を課せるか（[CS-8.305 §7 分類の統治、開示、異議](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
