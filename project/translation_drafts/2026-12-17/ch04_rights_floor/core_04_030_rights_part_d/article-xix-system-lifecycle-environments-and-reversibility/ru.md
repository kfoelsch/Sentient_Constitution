<!-- locale: ru -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: caba3e9fb537b63f3aa1a1515303b2d06277f4eef777a28e48c331bea7070c66 -->
<!-- source-title: Article XIX: System Lifecycle, Environments, and Reversibility -->
<!-- source-anchor: #article-xix-system-lifecycle-environments-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

### Статья XIX: Жизненный цикл системы, среды и обратимость

<details>
<summary><strong><span style="color: #2563eb;">Читать вместе</span></strong></summary>



</details>

<details>
<summary><strong><span style="color: #2563eb;">Связи</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§7](core_02.000_values_principles.md#7-freedom-bounded-agency)
- [§12](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)
- [§15](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth)
- [§18](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement)
- [Article XXIII](#article-xxiii-innovation-experimentation-and-creative-freedom) · [Article XVIII](#article-xviii-audit-transparency-and-independent-verification) · [Article XVII-F](#article-xvii-f-resilience-and-self-healing-baseline) · XVII-F

</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения (O · M · A · C)</span></strong></summary>

- [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Materiality](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Безопасностью (конституционным ограничением)](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-c)
- [Epistemic Integrity](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) · [O](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-o) · [M](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [A](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [C](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Реализация (ненормативная)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [System Classification Machinery](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery)

</details>

<br>

*Проще говоря: **Статья XIX** (*Жизненный цикл системы, среды и обратимость*) устанавливает минимальные гарантии управления жизненным циклом и обратимости. Системы, существенно влияющие на внешний мир, нужно проектировать, испытывать и вводить поэтапно, реально отделяя эксперименты от производственной эксплуатации и обеспечивая практическую возможность отменить действия или локализовать вред при сбое. Нельзя называть систему «экспериментальной» или «малоопасной» лишь для обхода гарантий, если она фактически воздействует на внешний мир.*

Эта Статья устанавливает **конституционные минимальные гарантии** управления жизненным циклом системы, средами и обратимостью согласно [двум конституционным целям](core_00.000_preamble.md#two-constitutional-aims):

- **Процветание:** разумные существа защищены на этапах проектирования, испытаний, развёртывания и изменений. По мере роста воздействия и зависимости должны сохраняться безопасность, [эпистемическая целостность](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) и права на оспаривание; если вред иначе стал бы необратимым, должны быть доступны откат, локализация или компенсирующее восстановление.
- **Непрерывность:** дисциплина жизненного цикла сохраняется во времени и при росте масштаба. Среды остаются разделёнными, переходы документируются и подлежат аудиту, а обратимость не должна незаметно исчезать по мере того, как системы труднее заменить или они глубже встраиваются в общую инфраструктуру.

Законное достижение целей осуществляется посредством [Конституционной тетрады](core_00.000_preamble.md#constitutional-tetrad) с учётом [существенности интереса](core_00.000_preamble.md#material-stake):

- **Участие:** заинтересованные стороны получают видимые для них обоснования решений о переходе на следующий этап, классификации и развёртывании, существенно затрагивающих защищённые интересы, а также доступ к путям оспаривания на протяжении всего функционального жизненного цикла.
- **Надзор:** отдельные среды, документированное продвижение и эскалация, записи поэтапного развёртывания и журналы аудита, соразмерные воздействию, зависимости и необратимости.
- **Подотчётность:** попечители систем обязаны отвечать за ошибочную классификацию риска, обход безопасных сред, сокрытие внешнего воздействия или развёртывание, исключающее восстановление без соразмерных мер предосторожности; при подтверждённом уклонении необходимы аудит, пересмотр правомочного статуса и разрешение конфликта.
- **Своевременность:** откат, локализация и корректирующая эскалация до того, как задержка сделает вред необратимым или фактически исключит возможность оспаривания и возмещения.

Системы, существенно влияющие на разумных существ, общую инфраструктуру или окружающую среду, должны проектироваться, испытываться и развёртываться в рамках дисциплинированного управления жизненным циклом. Уровень риска должен соразмерно расти с воздействием, зависимостью и необратимостью.

Разумные существа вправе рассчитывать на попечительство, сохраняющее безопасность, эпистемическую целостность и права на оспаривание на протяжении функционального жизненного цикла.

[8-G](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)

- Классы A, B и C: системы, от которых зависят выживание, критические услуги или крупная координация, либо чьи риски или эффекты широки, требуют полной дисциплины. Среды разделяются, правила перехода записываются, выпуск поэтапен, откат проверен. Изменения обдуманны.
- Класс L: местные системы ограниченного влияния, которые можно оставить без серьёзной потери, например общая игра или расписание клуба. Дисциплина облегчённая, но реальная. Правила, содержание, настройки и код можно менять даже ежедневно без полной цепочки, уведомляя о важных изменениях, обеспечивая быстрый откат или исправление и защищая накопленное участниками.
- Класс P: частные замкнутые системы и обычная общественная деятельность ниже всех порогов материальности по областям. Полная цепочка служит рекомендацией, пока действует P. Право статьи и все конституционные ограничения обязательны. XXIII регулирует облегчённый путь замкнутых и экспериментальных систем. [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality)
- При неопределённом классе до разрешения применяется высший по правилу материальности в условиях неопределённости и CS-8.305 §1. [P-S1.8](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s18-materiality-under-uncertainty) [CS-8.305 §1](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)

Класс устанавливается по CS-8.305 и подразделу 8-A. [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

Подраздел 8-A и текст реализации применяют эти минимумы и не могут их снижать. [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

Облегчённый путь P по XXIII допустим лишь без внешнего эффекта или при доказанном сдерживании. Обычная общественная деятельность ниже всех отраслевых порогов относится к P без статуса песочницы, проверки сдерживания и с соблюдением всех конституционных ограничений. L облегчён лишь пока эффекты местные и ограниченные, а выход возможен без серьёзной потери. Иначе требуется переоценка и при необходимости повышение класса по 8-A §8.1. [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) [8-A §8.1](subcore_08.010_system_classification.md#81-reclassification-edges) [8-A §8.1](subcore_08.010_system_classification.md#81-moving-to-a-higher-system-class)

CS-4.345 §3 определяет, когда игры и творческие или развлекательные системы могут быстро меняться, а когда нужен полный путь. [CS-4.345 §3](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-3-creative-entertainment-and-expressive-systems)
