<!-- locale: ru -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 00a019eaedaa5b0e4c9cf6019412c29ea0114822ea6f8a5f58217e957d11cc0f -->
<!-- source-title: Article XXI-B: Auditability, Challenge, and Reversibility Preference -->
<!-- source-anchor: #article-xxi-b-auditability-challenge-and-reversibility-preference -->
<!-- translation-status: AI-assisted, unreviewed -->
#### Статья XXI-B: Возможность аудита, оспаривание и предпочтение обратимости
<details>
<summary><strong><span style="color: #2563eb;">Связи</span></strong></summary>

- Основания: Принципы: Глава вторая
  - [§4 Безопасность](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Основные принципы разрешения компромиссов](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), а также
  - [Подядро 8-B §4 Оценка сертификации всей системы](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) через
  - [Подядро 8-B §6 Оценки минимального уровня прав и отдельных областей](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения (O · M · A · C)</span></strong></summary>

- [Обратимость](definitions/safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/safety_resilience_emergency.md#reversibility-constitutional-c)
- [Риск](definitions/safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/safety_resilience_emergency.md#risk-a) · [A](definitions/safety_resilience_emergency.md#risk-a) · [C](definitions/safety_resilience_emergency.md#risk-c)
- [Возможность аудита](definitions/transparency_and_audit.md#defo11-auditability) · [O](definitions/transparency_and_audit.md#defo11-auditability) · [M](definitions/transparency_and_audit.md#auditability-a) · [A](definitions/transparency_and_audit.md#auditability-a) · [C](definitions/transparency_and_audit.md#auditability-c)

</details>

<br>

*Проще говоря: если вы не уверены, выбирайте решение, которое можно отменить. Неопределенность нельзя использовать как повод приостанавливать защиту или делать вид, что постоянные меры гарантированно верны.*

Эта Статья устанавливает предпочтение обратимых решений и защиту от задержек и преувеличенных утверждений:

- **Предпочтение обратимости:** Если причины неясны или доказательства остаются неполными, предпочтение следует отдавать:
  - решениям, которые можно отменить и которые не лишают навсегда лучших вариантов в будущем;
  - более тщательному мониторингу, ведению журналов и наблюдению за происходящим, пока причина остается неясной;
  - временным, ограниченным мерам на случай непредвиденных обстоятельств с четко установленным сроком окончания — до принятия постоянных мер.
- **Запрет задержек и преувеличенных утверждений:** Неопределенность нельзя использовать для оправдания:
  - предотвратимой задержки соразмерных защитных действий;
  - завышенной уверенности в постоянных мерах.

<a id="article-xix-sandboxed-innovation-experimentation-and-creative-freedom"></a>
