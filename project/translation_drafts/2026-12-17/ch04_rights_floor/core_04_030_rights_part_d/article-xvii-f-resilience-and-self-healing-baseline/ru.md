<!-- locale: ru -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Статья XVII-F: Минимальный уровень устойчивости и самовосстановления

<details>
<summary><strong><span style="color: #2563eb;">Связи</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Реализация (ненормативная)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*Проще говоря: при сбое система обязана обнаружить его, остановить распространение ущерба и восстановиться. Однако «самоисправление» нельзя использовать для сокрытия причин сбоя, незаметного лишения кого-либо прав или отказа выяснить причину поломки. Если система не уверена в результате ремонта, она должна безопасно остановиться, а не гадать.*

Эта Статья устанавливает базовые требования к восстановлению — от обнаружения сбоя до установления и устранения его первопричины:

- **Обязательная способность:** каждая система, подпадающая под эту Статью, должна уметь восстанавливаться после сбоев. Чем сильнее воздействие системы, чем больше зависимость от неё и чем выше риск, тем более надёжным должно быть восстановление. Это следует из [**§10 «Проектирование с устойчивостью и самовосстановлением»**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) **II** и [**«Самовосстановления»](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) **III**.
- **Своевременное обнаружение проблем:** система обязана обнаруживать неисправности, замедления, частичные отказы и нарушения конституционных ограничений достаточно быстро и наглядно, чтобы соблюдать требования к ведению записей по **Статье XVIII-A** (*Проверяемость и наблюдаемые свидетельства*) ([Проверяемость](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). Это относится к самому процессу восстановления, а не только к обычной работе.
- **Локализация ущерба:** восстановление должно ограничивать распространение сбоя. Во время восстановления система не должна:
  - передавать сбой другим частям или системам (см. [Каскадный сбой](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - изменять сохранённые данные, учётные данные, обязательства или настройки, принадлежащие разумным существам, операторам или другим системам **за пределами** области, которую она объявила неисправной и подлежащей ремонту;
    - Единственное исключение — изменение, которое зарегистрировано и позволяет установить его автора согласно **Статье XVIII-A** (*Проверяемость и наблюдаемые свидетельства*) ([Проверяемость]) и, если оно существенно затрагивает других, сопровождается соразмерным уведомлением, разрешением или передачей управления, которую можно оспорить, в соответствии с **Главой шестой**; [XVIII-A](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)
  - расширять собственные полномочия — разрешения, доступ или диапазон допустимых действий — за пределы полномочий, которыми система обладала до сбоя.
- **Безопасная остановка при неопределённости:** если нет уверенности, что автоматический ремонт сработает, система должна безопасно остановиться, изолировать проблему (поместить её в карантин) или упорядоченно передать управление, а не предпринимать ремонт наугад. При прочих равных предпочтение отдаётся варианту, который легче отменить, согласно принципу [Обратимости](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) в **Статье XXI-B** (*Проверяемость, оспаривание и приоритет обратимости*).
- **Запрет сокрытия:** автоматическое восстановление не должно скрывать, стирать или задерживать доказательства, необходимые для выяснения причин сбоя по **Статье XXI** (*Анализ первопричин и адаптивное реагирование*).
  - Каждое действие по восстановлению, каждая попытка восстановления, а также каждая удержанная или заблокированная попытка должны регистрироваться согласно **Статье XVIII-A** (*Проверяемость и наблюдаемые свидетельства*); каждое из них можно оспорить (см. [Возможность оспаривания](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **Сохранение прав в ограниченном режиме:** работая в ограниченном или резервном режиме, система всё равно должна защищать минимальные гарантии прав **IV**. Если она не может этого обеспечить, то должна открыто передать проблему на более высокий уровень, а не незаметно сокращать защиту.
  - Незаметное ослабление минимальных гарантий прав под предлогом «самовосстановления» нарушает эту Конституцию. Такие случаи подпадают под **Статью XVII-C** (*Запрет ложного доверия и вводящей в заблуждение опоры на систему*) и **Статью XXXIII** (*Управление переходом, непрерывность и пересмотр исходных базовых показателей*).
- **Ограничения для автономно действующих систем:** при самовосстановлении высокоавтономной системы применяется **Статья XVII-E** (*Целостность процедур в высокоавтономных системах и при использовании инструментов*).
  - Полномочие на восстановление нельзя использовать для обхода права на оспаривание (см. [Возможность оспаривания](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), возражений по **Статье XVII-A** (*Базовый уровень надёжности и доверия*) или независимой проверки по **Статье XVIII** (*Аудит, прозрачность и независимая проверка*).
- **Обходной путь — не исправление:** если автоматическое восстановление возобновило работу системы, но известный дефект сохраняется, статус системы является предварительным, а не окончательным. Необходимо сохранять:
  - незакрытую обязанность установить первопричину согласно **Статье XXI** (*Анализ первопричин и адаптивное реагирование*);
  - раскрытый срок предполагаемого устранения дефекта согласно **Статье XVIII-A** (*Проверяемость и наблюдаемые свидетельства*).
- **Запрет бесконечной отсрочки:** снижение нагрузки на операторов (см. [Предотвратимое бремя](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) и [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) нельзя использовать для бесконечной отсрочки исправления дефектов, существенно влияющих на безопасность или минимальные гарантии прав.
