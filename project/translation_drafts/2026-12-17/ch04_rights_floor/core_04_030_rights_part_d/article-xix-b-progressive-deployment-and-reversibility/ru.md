<!-- locale: ru -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Статья XIX-B: Поэтапное внедрение и обратимость
<details>
<summary><strong><span style="color: #2563eb;">Связи</span></strong></summary>

- Основание: принципы главы второй
  - [§4 Безопасность](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Основные принципы компромисса](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), и
  - [Субкорпус 8-B §4 Оценка сертификации всей системы](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) через
  - [Субкорпус 8-B §6 Оценки минимального уровня прав и областей](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения (O · M · A · C)</span></strong></summary>

- [Обратимость](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Риск](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Соразмерность](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*Проще говоря: важные системы должны выпускать изменения поэтапно, документировать каждый шаг и сохранять возможность отмены. Небольшие локальные системы могут часто меняться сразу целиком, если участников уведомляют, вредные изменения можно быстро отменить, а накопленные участниками результаты не исчезают без предупреждения. Если полностью отменить изменение нельзя, нужен план ограничения вреда или компенсации.*

Для систем **класса A, класса B и класса C** изменение, расширяющее воздействие системы или усиливающее зависимость от неё, должно проходить зафиксированные этапы. Каждый этап необходимо обосновать и задокументировать, выполнить согласно **[CS-4.345 — Жизненный цикл системы](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** и, где это осуществимо, предусмотреть откат и сдерживание последствий.

- **Частые изменения (класс L):** система класса L может выпускать изменения часто — даже ежедневно — и не обязана внедрять их поэтапно, если:
  - участников уведомляют об изменениях, существенно влияющих на них — на их возможности, имущество или правила игры либо работы — не позднее вступления изменения в силу (обычно достаточно общедоступного журнала изменений);
  - вредное изменение можно быстро отменить или исправить;
  - изменение не лишает участников заработанного или накопленного — например, прогресса, статуса, ценных предметов или репутации — без уведомления и возможности оспорить его; и
  - изменение, способное вывести эффекты системы за установленные границы или создать трудноустранимую зависимость участников от неё, запускает повторную оценку класса по **CS-8.305** (*Механизм классификации систем*) и **Субкорпусу 8-A** (*Классификация систем*). До завершения проверки к изменению применяются правила более высокого класса.
- **Способы исправления (все классы):** системы должны иметь способы устранения вреда, соразмерные возможному ущербу. К ним относятся:
  - откат;
  - сдерживание последствий; и
  - восстановление утраченного или компенсация, когда полный откат невозможен.

  Для системы класса L часто достаточно сохранять прежнюю версию или резервную копию, которую можно восстановить.
- **Если выпуск может сделать исправление невозможным (все классы):** если выпуск может причинить [Необратимый вред](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) или навсегда помешать восстановлению минимального уровня прав либо другого конституционного требования, его нельзя проводить без усиленных предварительных мер — обоснования необходимости, объяснения, почему не подходит обратимый вариант, и описания мер, сдерживающих риск, — а также без раскрытия письменных причин затронутым заинтересованным сторонам до выпуска, согласно [Главе второй §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*Основные принципы компромисса*) и определению [Обратимость](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) в главе третьей.
