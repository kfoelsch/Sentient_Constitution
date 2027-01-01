# Def.O1.8 - ja

<!-- AI-assisted draft, unreviewed. Source: definitions/transparency_and_audit.md, definition SHA-256 90169dfea7000601239cc84c5875e5182b09df08ad64a569b6ca3e5fc0ba6c82. -->

<a id="observability"></a>
<a id="verification"></a>
<a id="verification-accessibility"></a>
<a id="verification-feasibility"></a>
<a id="verification-independence"></a>
<a id="verification-proportionality"></a>
<a id="verification-robustness"></a>
<a id="verifiability"></a>

#### Def.O1.8 検証可能性

<details>
<summary><strong><span style="color: #2563eb;">追跡</span></strong></summary>

- クラスター構成要素： [Def.O1 透明性、監査可能性、検証](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo1-transparency-auditability-and-verification).
- オーナーフロア: [条項 XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility) (*検証アクセシビリティ*) 実用的な検証アクセス用。
- あわせて読む： [監査可能性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [透明性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency), [争訟可能性](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), [比例性](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality), [実行可能性](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility), [真理（憲法上の制約）](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint), and [敵対的、拡大、搾取された条件](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).

</details>

<br>

*平たい言葉で言えば： outsiders can detect and measure what the system does, and someone independent can actually check those observations in practice — not only what operators see inside, take the operator's word for it, or hold a verification right on paper.*

- **それが何か**
  - **範囲内：** Whether system behavior, outputs, and effects can be externally detected, measured, and independently validated for [監査可能性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability). Constitutive conditions:
    - 行動を外部から検出し測定できる場合に限り、独立した検証が有効と認められる。特にクラス A、B、C のシステムと機関では、基準値に照らして統計的工程管理（SPC）を行えるよう、時間をかけて、反復可能な外部観測を十分な回数行う必要がある。
    - external detectability before independent validation counts;
    - practical access ([Article XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility); [実行可能性](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility));
    - 検証方法は外部から検出できる証拠に基づくものとし、内部の主張や推測した意図に依存してはならない。特にクラス A、B、C のシステムと機関では、基準値に照らして統計的工程管理（SPC）を行えるよう、比較可能な観測を十分な回数繰り返す必要がある。
    - independence from operator self-assertion;
    - proportionate burden under [比例性](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) and [実質的影響](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); and
    - reliability under ordinary stress, misuse, and [敵対的、拡大、搾取された条件](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).
  - **範囲外：**
    - internal telemetry or operator-facing instrumentation alone; or
    - [監査可能性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) reconstruction duties as such —
    それらは各自の本拠に属する; they are not themselves independent external validation.
<a id="observability-a"></a>
<a id="verification-accessibility-a"></a>
<a id="verification-feasibility-a"></a>
<a id="verification-independence-a"></a>
<a id="verification-proportionality-a"></a>
<a id="verification-robustness-a"></a>
<a id="verifiability-a"></a>
- **測定と評価の仕方**
  - **第一次の測定：** [監督の測定ファミリー](../../../../z_subcore_definitions/subcore_03.apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — *感知者は、システムが表すものを見、検証し、依拠できるか。* ここで問うのに用いよ： behavior is externally detectable and measurable for [監査可能性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability).

    **第一次の評価：** Confirm external detectability under [監査可能性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) and [合理的に予見可能な](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo26-reasonably-foreseeable) operating contexts:
    - 通常；
    - degraded; and
    - adversarial.
  - **第二次の測定：** [監督の測定ファミリー](../../../../z_subcore_definitions/subcore_03.apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — *感知者は、システムが表すものを見、検証し、依拠できるか。* ここで問うのに用いよ： observed behavior can be independently validated by reproducible methods in practice.

    **第二次の評価：** Confirm independent validation by methods that:
    - affected and appropriately authorized parties can actually perform ([Article XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility); [実行可能性](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility));
    - rest on externally detectable evidence — not internal claims or inferred intent;
    - are sized to system impact under [比例性](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) and [実質的影響](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); and
    - remain reliable under ordinary stress, misuse, and [敵対的、拡大、搾取された条件](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).
  - **第三次の測定：** [監査可能性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [実質的影響](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact), [争訟可能性](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), and [真理（憲法上の制約）](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint) — co-measures that can defeat verification even when methods are nominally documented.

    **第三次の評価：** When checking the primary and secondary answers, spot verification that fails any constitutive condition above even when a channel exists on paper.
<a id="observability-c"></a>
<a id="verification-accessibility-c"></a>
<a id="verification-feasibility-c"></a>
<a id="verification-independence-c"></a>
<a id="verification-proportionality-c"></a>
<a id="verification-robustness-c"></a>
<a id="verifiability-c"></a>
- **成り立たねばならないこと**
  - **第一次の失敗：**
    - insufficient external detectability that defeats [監査可能性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [争訟可能性](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), or independent validation;
    - unverifiable claims under [監査可能性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [透明性](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency), or [真理（憲法上の制約）](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint); or
    - operator self-assertion used as proof of externally detectable, independently validated behavior.
  - **第二次の失敗：**
    - verification that exists only in theory or only under ideal conditions;
    - verification that affected parties or authorized reviewers cannot practically access or complete;
    - verification that depends on internal assertion;
    - verification whose burden is excessive for low impact, or token for high impact;
    - verification that an independent qualified reviewer cannot reproduce with the required evidence and access; or
    - verification that becomes unreliable under [合理的に予見可能な](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo26-reasonably-foreseeable) operating, degraded, scaled, or adversarial conditions.
  - **第三次の失敗：** a verification channel that exists on paper while [争訟可能性](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) or another constitutive condition is missing in practice.

---

[前のファイル](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md) · [次のファイル](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md)
