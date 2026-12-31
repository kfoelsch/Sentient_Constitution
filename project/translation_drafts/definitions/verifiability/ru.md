# Def.O1.8 - ru

<!-- AI-assisted draft, unreviewed. Source: definitions/transparency_and_audit.md, definition SHA-256 90169dfea7000601239cc84c5875e5182b09df08ad64a569b6ca3e5fc0ba6c82. -->

<a id="observability"></a>
<a id="verification"></a>
<a id="verification-accessibility"></a>
<a id="verification-feasibility"></a>
<a id="verification-independence"></a>
<a id="verification-proportionality"></a>
<a id="verification-robustness"></a>
<a id="verifiability"></a>

#### Def.O1.8 Проверяемость

<details>
<summary><strong><span style="color: #2563eb;">Трассировка</span></strong></summary>

- Компонент кластера: [Def.O1 Прозрачность, аудитируемость и верификация](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo1-transparency-auditability-and-verification).
- Owner floor: [Article XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility) (*Verification Accessibility*) for practical verification access.
- Читать вместе с: [Аудитируемость](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [Прозрачность](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency), [Оспоримость](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), [Соразмерность](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality), [Осуществимость](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility), [Истина (конституционное ограничение)](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint), and [Противодействующие, масштабированные и эксплуатируемые условия](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).

</details>

<br>

*Простыми словами: outsiders can detect and measure what the system does, and someone independent can actually check those observations in practice — not only what operators see inside, take the operator's word for it, or hold a verification right on paper.*

- **Что это**
  - **В охвате:** Whether system behavior, outputs, and effects can be externally detected, measured, and independently validated for [Аудитируемость](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability). Constitutive conditions:
    - Независимая проверка засчитывается, только если поведение можно обнаружить и измерить извне. В особенности для систем и учреждений классов A, B и C требуется достаточно воспроизводимых внешних наблюдений за определённый период, чтобы применять статистическое управление процессами (SPC) относительно базовых показателей.
    - external detectability before independent validation counts;
    - practical access ([Article XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility); [Осуществимость](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility));
    - Методы должны опираться на доступные внешнему наблюдателю доказательства и исключать опору на внутренние заявления или предположения о намерениях. В особенности для систем и учреждений классов A, B и C требуется достаточно повторных сопоставимых наблюдений, чтобы применять статистическое управление процессами (SPC) относительно базовых показателей.
    - independence from operator self-assertion;
    - proportionate burden under [Соразмерность](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) and [Материальное воздействие](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); and
    - reliability under ordinary stress, misuse, and [Противодействующие, масштабированные и эксплуатируемые условия](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).
  - **Вне охвата:**
    - internal telemetry or operator-facing instrumentation alone; or
    - [Аудитируемость](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) reconstruction duties as such —
    те живут в своих собственных домах; they are not themselves independent external validation.
<a id="observability-a"></a>
<a id="verification-accessibility-a"></a>
<a id="verification-feasibility-a"></a>
<a id="verification-independence-a"></a>
<a id="verification-proportionality-a"></a>
<a id="verification-robustness-a"></a>
<a id="verifiability-a"></a>
- **Как измерять и оценивать**
  - **Первичная мера:** [Семья измерений Надзора](../../../../z_subcore_definitions/subcore_03.apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — *Могут ли сентенты видеть, проверять и опираться на то, что системы представляют?* Используйте её здесь, чтобы спросить,  behavior is externally detectable and measurable for [Аудитируемость](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability).

    **Первичная оценка:** Confirm external detectability under [Аудитируемость](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) and [Разумно предвидимое](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo26-reasonably-foreseeable) operating contexts:
    - обычное;
    - degraded; and
    - adversarial.
  - **Вторичная мера:** [Семья измерений Надзора](../../../../z_subcore_definitions/subcore_03.apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — *Могут ли сентенты видеть, проверять и опираться на то, что системы представляют?* Используйте её здесь, чтобы спросить,  observed behavior can be independently validated by reproducible methods in practice.

    **Вторичная оценка:** Confirm independent validation by methods that:
    - affected and appropriately authorized parties can actually perform ([Article XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility); [Осуществимость](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility));
    - rest on externally detectable evidence — not internal claims or inferred intent;
    - are sized to system impact under [Соразмерность](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) and [Материальное воздействие](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); and
    - remain reliable under ordinary stress, misuse, and [Противодействующие, масштабированные и эксплуатируемые условия](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).
  - **Третичная мера:** [Аудитируемость](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [Материальное воздействие](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact), [Оспоримость](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), and [Истина (конституционное ограничение)](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint) — co-measures that can defeat verification even when methods are nominally documented.

    **Третичная оценка:** When checking the primary and secondary answers, spot verification that fails any constitutive condition above even when a channel exists on paper.
<a id="observability-c"></a>
<a id="verification-accessibility-c"></a>
<a id="verification-feasibility-c"></a>
<a id="verification-independence-c"></a>
<a id="verification-proportionality-c"></a>
<a id="verification-robustness-c"></a>
<a id="verifiability-c"></a>
- **Что должно держаться**
  - **Первичный сбой:**
    - insufficient external detectability that defeats [Аудитируемость](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [Оспоримость](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), or independent validation;
    - unverifiable claims under [Аудитируемость](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [Прозрачность](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency), or [Истина (конституционное ограничение)](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint); or
    - operator self-assertion used as proof of externally detectable, independently validated behavior.
  - **Вторичный сбой:**
    - verification that exists only in theory or only under ideal conditions;
    - verification that affected parties or authorized reviewers cannot practically access or complete;
    - verification that depends on internal assertion;
    - verification whose burden is excessive for low impact, or token for high impact;
    - verification that an independent qualified reviewer cannot reproduce with the required evidence and access; or
    - verification that becomes unreliable under [Разумно предвидимое](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo26-reasonably-foreseeable) operating, degraded, scaled, or adversarial conditions.
  - **Третичный сбой:** a verification channel that exists on paper while [Оспоримость](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) or another constitutive condition is missing in practice.

---

[Предыдущий файл](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md) · [Следующий файл](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md)
