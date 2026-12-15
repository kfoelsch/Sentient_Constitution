# Current English excerpts

Source: subcore_03.010_definition_structure.md

#### 4.3 Construction Constraints
Definitions must be written so that:
- all parts (O, M, A, C) can only be met together under conditions that reflect how the system really behaves and what it really produces
- no part can be met by generalizing, splitting things up, narrowing the evaluation scope, or describing them in a way that leaves out system elements, interactions, or effects that actually matter
- no measure stands in for the result it is meant to capture:
  - a measure that drifts from the real-world result it represents (see [Proxy Divergence](subcore_03.085_band_oversight.md#proxy-divergence)) cannot meet the definition
  - the choice of measures must not shrink what has to be assessed or what has to hold in practice
- no unstated assumptions, hidden dependencies, or left-out conditions change or weaken what must be assessed or what must hold in practice

*In plain terms: a definition doesn't just have to hold together on paper — it has to hold together across the definition stack in the real world. Its parts must line up the same way across normal, degraded, and adversarial operation, over time, across connected systems, in every situation you could reasonably see coming, and under every fair reading of its words.*

Whenever “reasonably foreseeable” appears anywhere in **Subcores 3-A to 3-C**, it means exactly what the [Foreseeability and Reasonably Foreseeable](subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) definitions in Subcore 3-N (part of Def.O2 *Truth and Epistemic Integrity*) say — nothing looser. Each use must point clearly back to those definitions.

A definition's parts must stay consistent across:
- the full range of conditions the system runs under — including normal operation, degraded operation, adversarial pressure, changes over time, and interactions with other systems, wherever those matter
- every reasonably foreseeable condition, as set out in [Reasonably Foreseeable](subcore_03.085_band_oversight.md#reasonably-foreseeable) (Subcore 3-N)
- every reasonable reading the definition's wording and structure allow
