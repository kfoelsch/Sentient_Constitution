<!-- locale: ja -->
<!-- source-file-sha256: 30aaee79b095b24cbd057860d84040a195bccddc41fef8d7cb3a85d30ee36501 -->
<!-- canonical-section-sha256: 1214656add031928ceb02b4a24561889a28a36feaf97d0ef1d5a22353ed3e632 -->
<!-- source-title: Article XXIV-D: Open Formats and Standards -->
<!-- source-anchor: #article-xxiv-d-open-formats-and-standards -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XXIV-D：オープン形式と標準

<details>
<summary><strong>トレース</strong></summary>

- 上位原則：[第2章 §15.3 開放性の志向](core_02.040_stewardship_capacity_principles.md#153-openness-aspiration)（2.040 §15.3）、[第2章 §7 自由](core_02.000_values_principles.md#7-freedom-bounded-agency)（2.000 §7）、および[§11 市場構造](core_02.010_values_principles_continuity_aim.md#11-market-structure)。
- 併読事項：
  - [Article XX](#article-xx-comprehensibility-and-complexity-stewardship)（理解可能性と複雑性の管理）；
  - [Article XXIV-A](#article-xxiv-a-portability-rights)（移植可能性の権利）；
  - [Article XXIV-B](#article-xxiv-b-reciprocal-interoperability-boundaries)（相互運用性の相互境界）；
  - [Article XXIV-C](#article-xxiv-c-anti-lock-in-rule)（ロックイン防止規則）；
  - [Subcore 4-A](subcore_04.010_data_types.md#subcore-4-a-data-types)（データ型）および[CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling)（情報の種類と取り扱い）；
  - CJS-3.130 §17（相互運用性、移植可能性、退出の完全性に関する用語）。
</details>

<details>
<summary><strong>定義（O・M・A・C）</strong></summary>

- [システム的ロックイン](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-c)
- [依存](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [比例性](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

<br>

*平易な説明：システムは、誰もが許可や料金なしに読み、基盤として構築できるオープン形式と標準を使うべきです。ただし、要件を満たすオープンな選択肢がない場合は例外です。可能な場合、退出時には必ずオープン形式を利用できなければなりません。この規則はシステムに適用され、個人が自分の成果物にどの形式を選ぶかを指図しません。また、オープン形式は内容を公開することを意味しません。*

本条は、システムに求められるオープン形式の最低基準を定めます。

- **オープン形式の優先：** システムはオープン形式、インターフェース、プロトコルを優先すべきです。重大な影響と依存が大きいほど、この要請は強まります。
- **オープンの要件：** 形式、インターフェース、プロトコルがオープンであるには、次の条件を満たします。
  - 完全な仕様が公開されている。
  - 誰もが許可、料金、ロイヤルティなしに実装できる。
  - 単独の当事者が一方的に変更できない。または、その当事者が支援を取りやめた場合、他者が自由に分岐して維持できる。

  これらの条件を一つでも満たさない文書化済みの形式は、本サブ条項ではクローズド形式です。ただし、文書化されていない形式よりは望ましいものです。
- **各層の義務：**
  - **退出：** **Article XXIV-A**（移植可能性の権利）に基づくエクスポートと移行経路では、構造、メタデータ、関係性、忠実度に重大な損失なくデータを運べるオープン形式がある場合、少なくとも一つのオープン形式を提供しなければなりません。
  - **相互運用性：** **Article XXIV-B**（相互運用性の相互境界）に基づく統合境界では、原則としてオープン標準とプロトコルを使い、本サブ条項の下で正当化される場合に限りクローズドなものを使わなければなりません。
  - **内部形式とネイティブ形式：** システムは保存形式とネイティブな作業形式にオープン形式を優先すべきです。クローズド形式には、重大な影響と依存が大きいほど強い正当化が必要です。
  - **一般向けデータ：** 公開アクセス用に公表するデータ（**[Subcore 4-A — Data Types](subcore_04.010_data_types.md#subcore-4-a-data-types)**および**[CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling)**に定めるType O、Type E、Type Wを含む）は、原則としてオープン形式で公表しなければなりません。
- **正当化されたクローズド形式：** クローズド形式、インターフェース、プロトコルが正当化されるのは、忠実度、性能、安全性、セキュリティ、アクセシビリティ、専門機能などの重大な要件を満たすオープンな代替手段がない場合に限ります。これを使うシステムは、次のことを行わなければなりません。
  - 正当化の根拠を監査可能な形で記録する。
  - 最善の利用可能なオープン形式でのエクスポートも提供し、そのエクスポートで失われるものを開示する。
  - 移行を可能にするだけの詳細をクローズド形式について文書化するか、その文書を独立したエスクローに預ける。
  - オープンな代替手段の進展に応じて定期的に、また重大な影響を持つ認証または再検証のたびに選択を見直す。

  利便性、運用者のコスト削減、既存利用の継続だけではクローズド形式を正当化できません。退出や切替えを妨げることを主な効果とするクローズド形式は、**Article XXIV-C**（ロックイン防止規則）に反します。
- **採用移行：** 本サブ条項が初めて適用される時点ですでに稼働しているシステムは、原則として1年以内に移行計画を開示し、相互運用性、内部形式、公開データに関する義務を満たさなければなりません。
  - 採用者は、[第23章](core_22.000_incorporation.md)への組み込みを通じ、システム区分ごとに異なる採用移行期間を、公表された正当化とともに定めることができます。
  - 例外的事情がある場合、適用される正当化責任の要件に沿った、文書化され、審査可能で、期限のある正当化によってのみ延長を認められます。
  - 退出の義務は採用移行の対象外です。
- **適用範囲と限界：**
  - 本サブ条項はシステムに適用されます。個人が自分の成果物に使う形式を指図しませんが、個人にもオープン形式を優先することを勧めます。オープン形式で要件を満たせる場合、システムは個人にクローズド形式の使用を要求してはなりません。
  - オープン形式は内容の公開を意味しません。機密保持、暗号化、Subcore 4-A（データ型）の各データ型に適用される取り扱い保護は影響を受けません。
  - **第2章 §15.3**（開放性の志向）に従い、開放性は**安全**、**真実**、正当な機密保持、またはセキュリティ上の制約に優先しません。

**Previous file:** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)

**Next file:** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)
