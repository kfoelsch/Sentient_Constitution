# Subcore 3-A §4.2 — pt draft

AI-assisted, unreviewed. Historical drafts preserved. Not ready for synchronization.

Source: subcore_03.010_definition_structure.md#42-weakening-defeats-a-definition

SHA-256: 82b22b97f8ea0c20b7be38249887a3ef2328c9f313fd7c13705f9028f918fc89

## English source

This section is a rule about how definitions are built and read. Whether a system has failed a definition in practice, and which evasion patterns count, is set by [Subcore 3-B §3 Definition Integrity and Anti-Evasion Constraints](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) and [§4 Non-Compliance from Observable System Behavior](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior).

A definition is not met if the way it is built, read, or applied lets one part be satisfied while:
- undercutting, sidestepping, or clashing with another part
- producing results that would not meet the definition's full meaning, assessment, and real-world requirements when the whole system is running
- allowing it to pass only in part, only for selected cases, or only under certain conditions — passes that would not hold up under the conditions the definition actually requires

#### 4.3 Construction Constraints
Definitions must be written so that:
- all parts (O, M, A, C) can only be met together under conditions that reflect how the system really behaves and what it really produces
- no part can be met by generalizing, splitting things up, narrowing the evaluation scope, or describing them in a way that leaves out system elements, interactions, or effects that actually matter
- no measure stands in for the result it is meant to capture:
  - a measure that drifts from the real-world result it represents (see [Proxy Divergence](subcore_03.085_band_oversight.md#proxy-divergence)) cannot meet the definition
  - the choice of measures must not shrink what has to be assessed or what has to hold in practice
- no unstated assumptions, hidden dependencies, or left-out conditions change or weaken what must be assessed or what must hold in practice

#### 4.4 Interpretation Rule under Ambiguity
When a definition can be read in more than one reasonable way, use the reading that keeps its full meaning, as [Chapter Two §14.3 Ambiguity Resolution](core_02.030_constitutional_interpretation.md#143-ambiguity-resolution) requires: the reading with the [Fullest Protective Effect](subcore_03.080_band_integrative.md#fullest-protective-effect), never one reached by [Abstract Strictness](subcore_03.080_band_integrative.md#abstract-strictness). That reading governs how the definition is applied. The reading must also keep assessment rigorous, and it must keep the real-world requirements intact.

A definition is broken if applying it leads to any of these problems:

- the definition contradicts itself;
- what the definition says it covers falls short of what actually needs to be covered; or
- the system passes one part of the definition while another required part is skipped.

A broken definition is non-compliant with this Subcore on its own. That holds even when the system looks like it is behaving fine and even when nothing has gone wrong yet.

A broken definition never supports a finding that a system complies, and a defect in a definition is never a ground for avoiding or delaying assessment. Until the definition is repaired at its canonical home, assess the system under the reading of that definition with the [Fullest Protective Effect](subcore_03.080_band_integrative.md#fullest-protective-effect) that its wording and purpose allow, together with every other applicable definition.

If one reasonable reading would weaken safeguards, narrow what must be checked, or lower the required real-world results compared with another reading the wording and structure allow, that weaker reading is not allowed.

### 5. Consistency across the Definition Stack
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction).
- Downstream: [Subcore 3-B, section 4 — Non-Compliance from Observable System Behavior](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B); [Subcore 3-C, section 4 — Definition Traceability Requirement](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement) (S3-C); Subcore 3-C sections **4**, **3**, **5**, and **6** where “reasonably foreseeable” appears without an inline Chapter Three pointer.
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — the rule for every “reasonably foreseeable” in Subcores 3-A to 3-C. The term itself is defined at [Reasonably Foreseeable](subcore_03.085_band_oversight.md#reasonably-foreseeable) in Subcore 3-N.

</details>

<strong><span style="color: #2563eb;">Definition:</span></strong> [Foreseeability](subcore_03.085_band_oversight.md#foreseeability) · [O](subcore_03.085_band_oversight.md#foreseeability) · [M](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*In plain terms: a definition doesn't just have to hold together on paper — it has to hold together across the definition stack in the real world. Its parts must line up the same way across normal, degraded, and adversarial operation, over time, across connected systems, in every situation you could reasonably see coming, and under every fair reading of its words.*

Whenever “reasonably foreseeable” appears anywhere in **Subcores 3-A to 3-C**, it means exactly what the [Foreseeability and Reasonably Foreseeable](subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) definitions in Subcore 3-N (part of Def.O2 *Truth and Epistemic Integrity*) say — nothing looser. Each use must point clearly back to those definitions.

A definition's parts must stay consistent across:
- the full range of conditions the system runs under — including normal operation, degraded operation, adversarial pressure, changes over time, and interactions with other systems, wherever those matter
- every reasonably foreseeable condition, as set out in [Reasonably Foreseeable](subcore_03.085_band_oversight.md#reasonably-foreseeable) (Subcore 3-N)
- every reasonable reading the definition's wording and structure allow

---

**Previous file:** [core_03.000_definitions_home.md](core_03.000_definitions_home.md)

**Next file:** [subcore_03.020_definition_integrity.md](subcore_03.020_definition_integrity.md)

## Draft translation

#### 4.2 Enfraquecer uma definição impede seu cumprimento

Esta seção estabelece uma regra sobre como as definições são construídas e lidas. Se um sistema deixou de cumprir uma definição na prática e quais padrões de evasão contam são questões regidas pelo [Subnúcleo 3-B §3 Integridade da Definição e Restrições à Evasão](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) e pelo [§4 Não Conformidade a Partir do Comportamento Observável do Sistema](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior).

Uma definição não é cumprida se a forma como é construída, lida ou aplicada permite satisfazer uma parte enquanto:
- enfraquece, contorna ou entra em conflito com outra parte
- produz resultados que não atenderiam ao significado completo, à avaliação e aos requisitos no mundo real da definição quando todo o sistema está em funcionamento
- permite aprovação apenas parcial, em casos selecionados ou sob certas condições — aprovações que não se sustentariam nas condições efetivamente exigidas pela definição
