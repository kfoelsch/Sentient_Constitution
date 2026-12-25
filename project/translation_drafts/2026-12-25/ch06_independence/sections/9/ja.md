<!-- locale: ja -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 645f0ce578a4dddf051cf5bc2cf5d264dbdd2a9a0a2ab4fc6b10753f86787091 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. 行為記録と帰属可能な引継ぎ

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">トレース</span></strong></summary>

- 上流:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [重大な拘束力を持つ行為の記録](definitions/governance_architecture.md#defa-s34-materially-binding-act-record);
  - [帰属可能な行為](definitions/accountability_and_redress.md#defa-s12-attributable-action);
  - [帰属の完全性](definitions/accountability_and_redress.md#defa-s13-attribution-integrity);
  - [記録の完全性](definitions/accountability_and_redress.md#defa-s118-record-integrity).
- 下流: [CS-20.305 §10 検査可能で帰属可能な行為](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action); [S6-A §6 — 共通の席規則](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*機械で検証可能な基本形式。プロセスの支援であり、第二の定義ではない*).
- 併読: [§5 誤った席への回付](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*平易に言えば、重大な拘束力を持つ各行為について、何が起きたか、各席を誰が担ったか、何が決定されたか、異議申立て先はどこかを示す行為記録が必要である。*

実質的に拘束力のあるすべての行為には、特定可能な[Materially Binding Act Record](definitions/governance_architecture.md#defa-s34-materially-binding-act-record)（**Act Record**）が必要です。Act Recordは、該当するプロセス固有の単一の公式記録、または帰属可能で完全性を保つ相互リンク済み公式記録一式として記録できます。既存の公式記録またはリンク済み記録一式が必要な全要素を明確に特定し、リンクと版履歴を維持し、認可された公式記録経路から引き続きアクセスできる場合、別個の複製文書は不要です。

行為記録には少なくとも次を記載する：

- 安定した記録識別子、現行版、重要な作成・変更時刻；
- 行為、その重要な範囲、状態および準拠する権限；
- 開始席、担当者および権限；
- 検証・認可席、担当者、適用基準、判断、重要な条件または理由、および判断時刻；
- 記録席、担当者、保管権限および記録された版；
- 異議申立て席または公表された異議申立て経路、ならびに現在の異議または訂正状況；
- すべての権限委譲、忌避、代行、許可された統合または緊急逸脱；および
- 行為を再構築するために必要な重要な証拠・記録リンク、引継ぎ、拒否、条件、未解決の異議、期限、置換済みの版、および訂正。

プロセス固有の記録には、より厳格な項目または分野固有の項目を追加してよい。ただし、この最低限を省略、矛盾させたり、再構成できない状態にしたりしてはならない。適法なプライバシー、秘密保持およびセキュリティ管理は、保護対象の資料へのアクセスまたは開示方法を定めるものであり、認可された検証、異議申立て、訂正または救済に公式な証跡を消去したり利用不能にしたりすることを許すものではない。

ログは誰が何をしたかを示すが、それだけで行為の有効性を証明するものではない。行為を実施したsentientまたはシステムが作成したログ、署名、モデルのトレース、チェックリスト、証明書の役割は限定される。

- これらの資料は証拠となり、または行為記録にリンクできる。
- これらの資料は、独立した審査・決定または公式の行為記録そのものに代わることはできない。
