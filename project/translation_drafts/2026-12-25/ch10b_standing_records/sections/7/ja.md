<!-- locale: ja -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 5db5d6afd71815375ea3b1e0aa84709f4d77442a04b82dd11707ed62637ebc76 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. 記録保管と開設権限

<details>
<summary><strong><span style="color: #2563eb;">参照経路</span></strong></summary>

- 上流:
  - **原則:**
    - [Chapter Six §3 *Four-Seat Constitutional Requirement*](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*本節が地位記録に適用する原則要件、ここで狭められない*);
    - [Chapter Two §19.3 *Plural detection and review*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **本ファイル:**
    - [§4.2](#42-silence-is-the-default) (*検証済み開始条件、対象への通知*);
    - [§6.1](#61-minimum-record-contents) (*最低内容*);
    - [§6.4](#64-versioning) (*版管理*);
    - [§4.7](#47-forum-boundary) (*フォーラムは開設、更新、訂正、取り置きが可能*);
  - **定義と証拠:**
    - [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*記録、検証、追跡可能性*);
    - [Evidence Preservation](definitions/transparency_and_audit.md#defo13-evidence-preservation) (*証拠保管連鎖*).
- 四柱: **accountability** (a named actor answers for every entry); **監督** (no party verifies its own claim). 主目的: **繁栄** and **継続性**.
- 併読:
  - **システム・制度憲章:**
    - [*System Charter*](definitions/systems_institutions_charters.md#defc-s911-system-charter) and
    - [*Institutional Charter*](definitions/systems_institutions_charters.md#defc-s96-institutional-charter) (*憲章役割図が範囲の開設権限者と保管者を指定する公表文書*);
    - [Chapter Five §6 *The Charter Role Map and Standing-Record Custody*](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*システム・制度憲章の内容、審査、形成様式*) — the Standing-Record custody field;
  - **席と役割図:**
    - [Subcore 6-A — **Subcore 6-A §3** *Seat Placement and Functional Separation*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*憲章役割図の必須席配置、職務分離*);
    - **CI-6.205 §2** (*機能分離と席配置、制度の席配置*);
    - **CI-6.205 §3** (*権限連鎖と委任統制*);
    - [Subcore 6-A §7 Seat Catalog — Process-Role Archetypes and Operational Boundaries](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — 四記録席を席類型1～4とし誤席規則を適用;
  - **調査と予備:**
    - [Subcore 6-A §9 No Self-Investigation](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) and
    - **CF-16.435 §9** (*記録、付託、予備経路*) 検証済み認定の引継ぎ;
    - [Subcore 16-A — §6 Lead-Default Limits](subcore_16.010_forum_intake_default_venue.md#6-lead-default-limits) (S16-A §7) (*自己判断防止の予備*);
  - **管理責務:**
    - [CS-20.305 §10 inspectable attributable action](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action) (*許可者、ログは地位記録ではない*);
    - [Chapter Two §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*停止、拒否、記録、上申*).
- 下流: [§8](#8-handling-a-standing-record) (*保管確定後の記録の取扱い*); [Subcore 10-D §3 Question 2 measures only Standing Records entered under this section and §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*問い3の効果は帰属付き記録に遡る*).

</details>

<br>

*平易に言えば、本節は[Chapter Six §3 Four-Seat Constitutional Requirement](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement)の四席規則を地位記録に適用する。変更要求、事実検証、記録の記入と保管、異議審理は別の仕事であり、検証した部局は記入も異議審理もしない（[§7.1 Separation of Duties](#71-separation-of-duties)）。システムまたは制度憲章は[Chapter Five §6 The Charter Role Map and Standing-Record Custody](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody)の憲章役割図で各席を名指す。本節は記録固有の除外（[§7.4 No Self-Custody](#74-no-self-custody)）、運用者と利害関係者の区別（[§7.5 Two Kinds of Standing Record by Subject](#75-two-kinds-of-standing-record-by-subject)）、単一記録の利益相反（[§7.6 Conflicted Custodian on a Single Standing Record](#76-conflicted-custodian-on-a-single-standing-record)）、未指定席の経路（[§7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)）、憲章が適用されない場合（[§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)）、非公式小規模作業への適用（[§7.9 Informal and Small-Scope Records](#79-informal-and-small-scope-records)）、席の保有者の条件（[§7.10 Who May Hold a Standing-Record Seat](#710-who-may-hold-a-standing-record-seat)）を示す。[§8 Handling a Standing Record](#8-handling-a-standing-record)は保管確定後の取扱いを示す。*

