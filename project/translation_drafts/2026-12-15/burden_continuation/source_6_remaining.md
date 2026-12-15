# English source excerpt

*In plain terms: security can narrow how, when, and to whom disclosure or audit happens — it cannot erase the duty to trace, verify, and allow independent checking.*

Section 5 requires observability. **Security, misuse-prevention, and adversarial risk** may justify proportionate limits on disclosure, audit, or verification. Those limits do **not** remove the duties in **sections 4** and **5**.

- apply the **least-restrictive** limit that still addresses foreseeable risk, including exploitation, circumvention, or systemic harm, using methods proportionate to system impact, dependency, and risk
- preserve the **maximum achievable** independent audit, verification, and challenge rights
- keep **independent validation** independent of the system or actor asserting compliance

**Systems must not:**
- invoke security, confidentiality, or misuse risk to avoid creating, maintaining, or independently validating materially relevant compliance evidence
- be designed or structured to predictably block observability, traceability, verifiability, or auditability under reasonably foreseeable conditions

Where a limit blocks meaningful independent validation, the associated compliance claims are **non-compliant** unless all of the following are true:
- no safer validation pathway is reasonably achievable
- that determination is independently justified and auditable
- the remaining method preserves sufficient epistemic integrity for compliance determination

Cryptography and information-type handling:

- must align with the Constitution and **[Subcore 4-A — Data Types](subcore_04.070_data_types.md#subcore-4-a-data-types) and [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Information types and handling*)**;
- must still permit full compliance verification under this Subcore, where materially relevant; and
- must not replace [Truth (Constitutional Constraint)](subcore_03.085_band_oversight.md#truth-constitutional-constraint) or [Safety (Constitutional Constraint)](subcore_03.075_band_continuity_2.md#safety-constitutional-constraint), or the duties in **sections 4**, **5**, or **6**.
